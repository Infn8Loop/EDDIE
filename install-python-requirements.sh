# 1. Install Python dependencies natively via Ubuntu apt (no pip required)
sudo apt-get update && sudo apt-get install -y python3-numpy python3-yaml python3-requests python3-pypdf

# 2. Overwrite session_loader.py cleanly
cat << 'EOF' > /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py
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
EOF
chmod +x /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py

# 3. Overwrite ttrpg-state-engine/SKILL.md cleanly
cat << 'EOF' > /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/SKILL.md
---
name: ttrpg-state-engine
description: Handles dice rolls, campaign state, and ASCII maps.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, dice, state, ascii-map, mechanics]
    category: tabletop-rpg
---

# TTRPG State Engine

Use deterministic Python scripts for dice rolls, campaign state persistence, multi-player round action tracking, and Discord-safe ASCII maps. Never guess arithmetic, invent roll totals, or freehand unvalidated grids when these scripts are available.

## Available Scripts

- **Dice Roller:** `${HERMES_SKILL_DIR}/scripts/roll_dice.py`
- **State & Round Manager:** `${HERMES_SKILL_DIR}/scripts/state_manager.py`
- **ASCII Map Renderer:** `${HERMES_SKILL_DIR}/scripts/render_map.py`
- **Templates:** `${HERMES_SKILL_DIR}/templates/character.json` and `${HERMES_SKILL_DIR}/templates/world_state.json`

## Core Rules

1. **Always Roll via Script:** When an action requires a dice roll or automated check, invoke `${HERMES_SKILL_DIR}/scripts/roll_dice.py` (with `--advantage` or `--disadvantage` when applicable) and use the returned JSON values rather than mental math.
2. **Track Campaign State & Dials:** Use `${HERMES_SKILL_DIR}/scripts/state_manager.py` to initialize campaigns (`init`), read public vs. secret GM state (`get-public` / `get-gm`), update `difficulty` (`easy`, `normal`, `hard`) and `gamemaster_creativity` (`wild`, `normal`, `strict`) via `set-dials`, update character sheets (`update-character`), update scene/facing/secrets (`update-world`), and generate pause/close summaries (`export-recap`).
3. **Flexible Group & Party-Leader Action Recording:**
   - When players declare actions in group chat or a party leader declares actions on behalf of party members, record each character's action with `${HERMES_SKILL_DIR}/scripts/state_manager.py record-action --player <target> --by <speaker> --action "<text>"`.
   - Inspect `ready_to_advance` and `missing_players` in the returned JSON. If `ready_to_advance` is `false` and the round has not been explicitly ended or forced by the party/leader, ask the remaining `missing_players` what they do before calling `advance-round`.
   - Once ready or when advancing the round, call `advance-round` (or `advance-round --force` when ending/forcing a round) to retrieve recorded actions and increment `round_number`.
4. **Discord-Safe ASCII Maps:** Whenever rendering a room or tactical map, pass a structured JSON payload to `${HERMES_SKILL_DIR}/scripts/render_map.py` and wrap its output inside a triple-backtick code block. Keep maps compact (`<= 48` characters wide) so mobile Discord clients never wrap lines.
5. **Keep GM Secrets Private:** Never include `gm_secrets` or internal mechanics in player-facing messages.
EOF

# 4. Overwrite ttrpg-lore-rag/SKILL.md cleanly
cat << 'EOF' > /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/SKILL.md
---
name: ttrpg-lore-rag
description: Loads rules, campaigns, and local vector lore sessions.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, rag, ollama, campaign-loader]
    category: tabletop-rpg
    config:
      - key: ttrpg.rules_dir
        default: "~/EDDIE/user-data/rules"
        description: "Directory containing custom TTRPG rules files."
      - key: ttrpg.campaigns_dir
        default: "~/EDDIE/user-data/campaigns"
        description: "Directory containing campaign starters and session saves."
      - key: ttrpg.lore_dir
        default: "~/EDDIE/user-data/lore"
        description: "Directory containing world lore Markdown, text, or PDF files."
---

# TTRPG Session Loader & Local Lore RAG

Use this skill at campaign startup to present available rulesets, campaigns, and lore archives, and during gameplay to retrieve grounded world facts from user-supplied lore files via local Ollama embeddings.

## Available Scripts

- **Session Scanner & Loader:** `${HERMES_SKILL_DIR}/scripts/session_loader.py`
- **Lore Vector Indexer:** `${HERMES_SKILL_DIR}/scripts/ingest_lore.py`
- **Lore Vector Search:** `${HERMES_SKILL_DIR}/scripts/query_lore.py`

## Workflow

1. **Scan Available Files at Startup:**
   - Run `python3 ${HERMES_SKILL_DIR}/scripts/session_loader.py scan` (passing `--rules-dir`, `--campaigns-dir`, and `--lore-dir` if configured) to discover all rulesets, campaign starters/saves, and lore files.
   - Present the numbered options alongside **Difficulty Level** (`Easy`, `Normal`, `Hard`) and **Gamemaster Creativity** (`Wild`, `Normal`, `Strict`).
2. **Load Selected Session Files:**
   - Once the player selects their options, run:
     `python3 ${HERMES_SKILL_DIR}/scripts/session_loader.py load --rules <choice> --campaign <choice> --lore <choices> --difficulty <level> --creativity <mode>`
   - If any selected lore file reports `"mode": "vector_rag"`, ensure its chunks are indexed by running:
     `python3 ${HERMES_SKILL_DIR}/scripts/ingest_lore.py --files <selected_lore_files>`
3. **Query Lore Dynamically During Play:**
   - Whenever factions, locations, historical events, magic/tech rules, or named figures enter a scene, query the active lore files before improvising:
     `python3 ${HERMES_SKILL_DIR}/scripts/query_lore.py "<specific lookup query>" --files <active_lore_files> --top-k 4`
   - Blend retrieved facts naturally into narration without quoting raw chunk headers or metadata.
EOF