#!/usr/bin/env python3
"""Multi-file session startup scanner and loader for EDDIE."""

import argparse
import json
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[3]
DEFAULT_RULES_PATH = (
    REPO_ROOT
    / "skills"
    / "tabletop-rpg"
    / "ttrpg-dungeon-master"
    / "references"
    / "rules.default.md"
)
DEFAULT_USER_DATA = REPO_ROOT / "user-data"

SUPPORTED_EXTS = {".md", ".txt", ".pdf", ".json"}
SHORT_LORE_WORD_THRESHOLD = 900


def read_text_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise RuntimeError(
                f"pypdf is required to read '{path.name}'. Install python3-pypdf."
            ) from exc
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(pages).strip()
    return path.read_text(encoding="utf-8").strip()


def scan_directory(directory: Path, allowed_exts: set[str]) -> list[Path]:
    if not directory.exists() or not directory.is_dir():
        return []
    files = [
        p
        for p in directory.iterdir()
        if p.is_file()
        and not p.name.startswith(".")
        and p.suffix.lower() in allowed_exts
    ]
    return sorted(files, key=lambda p: p.name.lower())


def detect_campaign_type(path: Path) -> str:
    if path.suffix.lower() == ".json":
        return "session_save"
    text = read_text_file(path)
    lower = text.lower()
    if "## session recap" in lower or '"round_state"' in lower or "## party status" in lower:
        return "session_save"
    return "campaign_starter"


def build_scan_menu(rules_dir: Path, campaigns_dir: Path, lore_dir: Path) -> dict:
    rules_entries = []
    if DEFAULT_RULES_PATH.exists():
        rules_entries.append(
            {
                "index": 1,
                "name": DEFAULT_RULES_PATH.name,
                "path": str(DEFAULT_RULES_PATH),
                "source": "built-in",
            }
        )

    for path in scan_directory(rules_dir, {".md", ".txt"}):
        if path.resolve() == DEFAULT_RULES_PATH.resolve():
            continue
        rules_entries.append(
            {
                "index": len(rules_entries) + 1,
                "name": path.name,
                "path": str(path),
                "source": "user-data",
            }
        )

    campaign_entries = []
    for idx, path in enumerate(scan_directory(campaigns_dir, SUPPORTED_EXTS), start=1):
        campaign_entries.append(
            {
                "index": idx,
                "name": path.name,
                "path": str(path),
                "type": detect_campaign_type(path),
            }
        )

    lore_entries = []
    for idx, path in enumerate(scan_directory(lore_dir, {".md", ".txt", ".pdf"}), start=1):
        word_count = len(read_text_file(path).split())
        lore_entries.append(
            {
                "index": idx,
                "name": path.name,
                "path": str(path),
                "words": word_count,
                "mode": "direct_inline" if word_count <= SHORT_LORE_WORD_THRESHOLD else "vector_rag",
            }
        )

    return {
        "difficulty_options": ["easy", "normal", "hard"],
        "creativity_options": ["wild", "normal", "strict"],
        "rulesets": rules_entries,
        "campaigns": campaign_entries,
        "lore_files": lore_entries,
    }


def resolve_selection(selection: str, items: list[dict], label: str) -> dict:
    sel = selection.strip()
    if sel.isdigit():
        idx = int(sel)
        for item in items:
            if item["index"] == idx:
                return item
    sel_lower = sel.lower()
    for item in items:
        if item["name"].lower() == sel_lower or Path(item["name"]).stem.lower() == sel_lower:
            return item
    candidate = Path(sel).expanduser()
    if candidate.exists() and candidate.is_file():
        return {
            "index": 0,
            "name": candidate.name,
            "path": str(candidate.resolve()),
            "source": "explicit_path",
        }
    raise FileNotFoundError(f"Could not resolve {label} selection '{selection}'.")


def cmd_scan(args: argparse.Namespace) -> dict:
    return build_scan_menu(
        Path(args.rules_dir).expanduser(),
        Path(args.campaigns_dir).expanduser(),
        Path(args.lore_dir).expanduser(),
    )


def cmd_load(args: argparse.Namespace) -> dict:
    menu = build_scan_menu(
        Path(args.rules_dir).expanduser(),
        Path(args.campaigns_dir).expanduser(),
        Path(args.lore_dir).expanduser(),
    )

    rules_sel = args.rules or "rules.default.md"
    rules_item = resolve_selection(rules_sel, menu["rulesets"], "ruleset")
    rules_text = read_text_file(Path(rules_item["path"]))

    campaign_payload = None
    if args.campaign and args.campaign.strip().lower() not in {"none", "new", "custom"}:
        camp_item = resolve_selection(args.campaign, menu["campaigns"], "campaign")
        camp_path = Path(camp_item["path"])
        campaign_payload = {
            "name": camp_item["name"],
            "path": camp_item["path"],
            "type": detect_campaign_type(camp_path),
            "content": read_text_file(camp_path),
        }

    loaded_lore = []
    if args.lore and args.lore.strip().lower() not in {"none", ""}:
        raw_items = [part.strip() for part in args.lore.split(",") if part.strip()]
        for raw in raw_items:
            lore_item = resolve_selection(raw, menu["lore_files"], "lore file")
            lore_path = Path(lore_item["path"])
            text = read_text_file(lore_path)
            word_count = len(text.split())
            is_short = word_count <= SHORT_LORE_WORD_THRESHOLD
            loaded_lore.append(
                {
                    "name": lore_item["name"],
                    "path": lore_item["path"],
                    "words": word_count,
                    "mode": "direct_inline" if is_short else "vector_rag",
                    "inline_content": text if is_short else None,
                }
            )

    return {
        "session_config": {
            "difficulty": args.difficulty,
            "gamemaster_creativity": args.creativity,
            "active_rules_file": rules_item["name"],
            "active_campaign_file": campaign_payload["name"] if campaign_payload else "",
            "active_lore_files": [item["name"] for item in loaded_lore],
        },
        "rules": {
            "name": rules_item["name"],
            "content": rules_text,
        },
        "campaign": campaign_payload,
        "lore": loaded_lore,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="EDDIE Session Scanner & Loader")
    parser.add_argument(
        "--rules-dir",
        default=str(DEFAULT_USER_DATA / "rules"),
        help="Directory containing custom rules files",
    )
    parser.add_argument(
        "--campaigns-dir",
        default=str(DEFAULT_USER_DATA / "campaigns"),
        help="Directory containing campaign starters and saves",
    )
    parser.add_argument(
        "--lore-dir",
        default=str(DEFAULT_USER_DATA / "lore"),
        help="Directory containing world lore files",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="Scan available rules, campaigns, and lore files")
    p_scan.set_defaults(func=cmd_scan)

    p_load = sub.add_parser("load", help="Load selected rules, campaign, and lore payload")
    p_load.add_argument("--rules", default="rules.default.md", help="Ruleset index or filename")
    p_load.add_argument("--campaign", default="none", help="Campaign index, filename, or 'none'")
    p_load.add_argument("--lore", default="none", help="Comma-separated lore indices/filenames, or 'none'")
    p_load.add_argument("--difficulty", choices=["easy", "normal", "hard"], default="normal")
    p_load.add_argument("--creativity", choices=["wild", "normal", "strict"], default="normal")
    p_load.set_defaults(func=cmd_load)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        result = args.func(args)
        print(json.dumps(result, indent=2))
        return 0
    except (FileNotFoundError, RuntimeError, ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
