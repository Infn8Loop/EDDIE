#!/usr/bin/env python3
"""File-locked campaign state and multi-player round-action manager for EDDIE."""

import argparse
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = SCRIPT_DIR.parent / "templates"


def load_template(filename: str) -> dict:
    with (TEMPLATES_DIR / filename).open("r", encoding="utf-8") as f:
        return json.load(f)


def deep_merge(target: dict, updates: dict) -> dict:
    for key, value in updates.items():
        if isinstance(value, dict) and isinstance(target.get(key), dict):
            deep_merge(target[key], value)
        else:
            target[key] = value
    return target


@contextmanager
def locked_campaign(campaign_dir: Path, initialize: bool = False):
    campaign_dir.mkdir(parents=True, exist_ok=True)
    lock_path = campaign_dir / ".state.lock"
    world_path = campaign_dir / "world_state.json"
    party_path = campaign_dir / "party.json"

    with lock_path.open("w", encoding="utf-8") as lock_file:
        fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            if initialize or not world_path.exists():
                world = load_template("world_state.json")
            else:
                with world_path.open("r", encoding="utf-8") as f:
                    world = json.load(f)

            if initialize or not party_path.exists():
                party = {}
            else:
                with party_path.open("r", encoding="utf-8") as f:
                    party = json.load(f)

            state = {"world": world, "party": party}
            yield state

            with world_path.open("w", encoding="utf-8") as f:
                json.dump(state["world"], f, indent=2)
                f.write("\n")
            with party_path.open("w", encoding="utf-8") as f:
                json.dump(state["party"], f, indent=2)
                f.write("\n")
        finally:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)


def resolve_character_key(party: dict, target: str) -> str:
    target_norm = target.strip().lower()
    if target in party:
        return target
    for key, char in party.items():
        if key.lower() == target_norm:
            return key
        if char.get("player_id", "").lower() == target_norm:
            return key
        if char.get("name", "").lower() == target_norm:
            return key
    raise KeyError(f"Character or player '{target}' not found in active party.")


def compute_round_status(world: dict, party: dict) -> dict:
    round_state = world["round_state"]
    recorded = round_state.get("recorded_actions", {})

    active_keys = [
        key
        for key, char in party.items()
        if char.get("active", True) and char.get("hp", 0) > 0
    ]
    recorded_players = [
        party[k].get("name") or k for k in active_keys if k in recorded
    ]
    missing_players = [
        party[k].get("name") or k for k in active_keys if k not in recorded
    ]

    ready = len(active_keys) > 0 and len(missing_players) == 0
    round_state["ready_to_advance"] = ready

    return {
        "round_number": round_state["round_number"],
        "ready_to_advance": ready,
        "recorded_players": recorded_players,
        "missing_players": missing_players,
        "recorded_actions": recorded,
    }


def cmd_init(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir), initialize=True) as state:
        world = state["world"]
        party = state["party"]

        if args.difficulty:
            world["session_config"]["difficulty"] = args.difficulty
        if args.creativity:
            world["session_config"]["gamemaster_creativity"] = args.creativity
        if args.rules:
            world["session_config"]["active_rules_file"] = args.rules
        if args.campaign:
            world["session_config"]["active_campaign_file"] = args.campaign
        if args.lore:
            world["session_config"]["active_lore_files"] = [
                item.strip() for item in args.lore.split(",") if item.strip()
            ]
        if args.genre:
            world["session_config"]["genre"] = args.genre
        if args.location:
            world["public_scene"]["location"] = args.location
        if args.facing:
            world["public_scene"]["facing"] = args.facing.upper()

        if args.players_json:
            players = json.loads(args.players_json)
            if not isinstance(players, list):
                raise ValueError("--players-json must be a JSON array of character objects.")
            base_char = load_template("character.json")
            for idx, item in enumerate(players, start=1):
                char = deepcopy(base_char)
                deep_merge(char, item)
                key = (
                    char.get("name")
                    or char.get("player_id")
                    or f"player_{idx}"
                ).strip()
                if not char["name"]:
                    char["name"] = key
                if not char["player_id"]:
                    char["player_id"] = key
                party[key] = char

        return {
            "status": "initialized",
            "campaign_dir": str(Path(args.campaign_dir).resolve()),
            "session_config": world["session_config"],
            "public_scene": world["public_scene"],
            "party": party,
        }


def cmd_get_public(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        party = state["party"]
        round_status = compute_round_status(world, party)
        return {
            "session_config": world["session_config"],
            "public_scene": world["public_scene"],
            "party": party,
            "round_status": round_status,
        }


def cmd_get_gm(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        party = state["party"]
        round_status = compute_round_status(world, party)
        return {
            "session_config": world["session_config"],
            "public_scene": world["public_scene"],
            "gm_secrets": world["gm_secrets"],
            "party": party,
            "round_status": round_status,
        }


def cmd_set_dials(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        cfg = state["world"]["session_config"]
        if args.difficulty:
            cfg["difficulty"] = args.difficulty
        if args.creativity:
            cfg["gamemaster_creativity"] = args.creativity
        return {"status": "updated", "session_config": cfg}


def cmd_update_character(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        party = state["party"]
        patch = json.loads(args.data)
        if not isinstance(patch, dict):
            raise ValueError("--data must be a JSON object.")

        if args.create:
            char = load_template("character.json")
            deep_merge(char, patch)
            key = (char.get("name") or args.player).strip()
            if not char["name"]:
                char["name"] = key
            if not char["player_id"]:
                char["player_id"] = args.player
            party[key] = char
        else:
            key = resolve_character_key(party, args.player)
            deep_merge(party[key], patch)

        round_status = compute_round_status(state["world"], party)
        return {
            "status": "character_updated",
            "character": party[key],
            "round_status": round_status,
        }


def cmd_update_world(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        patch = json.loads(args.data)
        if not isinstance(patch, dict):
            raise ValueError("--data must be a JSON object.")
        deep_merge(world, patch)
        return {
            "status": "world_updated",
            "public_scene": world["public_scene"],
            "gm_secrets": world["gm_secrets"],
        }


def cmd_record_action(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        party = state["party"]
        key = resolve_character_key(party, args.player)
        char = party[key]

        dice_payload = json.loads(args.roll) if args.roll else None
        world["round_state"]["recorded_actions"][key] = {
            "character_name": char.get("name", key),
            "recorded_by": args.by,
            "action_text": args.action,
            "dice_roll": dice_payload,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        return compute_round_status(world, party)


def cmd_advance_round(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        party = state["party"]
        status = compute_round_status(world, party)

        if not status["ready_to_advance"] and not args.force:
            return {
                "status": "blocked",
                "reason": "Missing actions from active party members. Prompt missing_players or pass --force.",
                **status,
            }

        resolved_round = world["round_state"]["round_number"]
        resolved_actions = deepcopy(world["round_state"]["recorded_actions"])
        skipped_players = list(status["missing_players"])

        world["round_state"]["recorded_actions"] = {}
        world["round_state"]["ready_to_advance"] = False
        world["round_state"]["round_number"] = resolved_round + 1

        return {
            "status": "advanced",
            "resolved_round": resolved_round,
            "next_round": world["round_state"]["round_number"],
            "resolved_actions": resolved_actions,
            "skipped_players": skipped_players,
        }


def cmd_export_recap(args: argparse.Namespace) -> dict:
    with locked_campaign(Path(args.campaign_dir)) as state:
        world = state["world"]
        party = state["party"]
        return {
            "exported_at": datetime.now(timezone.utc).isoformat(),
            "session_config": world["session_config"],
            "round_number": world["round_state"]["round_number"],
            "public_scene": world["public_scene"],
            "party_summary": [
                {
                    "name": c.get("name"),
                    "player_id": c.get("player_id"),
                    "hp": f"{c.get('hp')}/{c.get('max_hp')}",
                    "mp": f"{c.get('mp')}/{c.get('max_mp')}",
                    "conditions": c.get("conditions", []),
                    "inventory": c.get("inventory", []),
                    "spell_slots": c.get("spell_slots", {}),
                    "milestone_xp": c.get("milestone_xp", 0),
                }
                for c in party.values()
            ],
        }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="EDDIE Campaign State Manager")
    parser.add_argument(
        "--campaign-dir",
        required=True,
        help="Path to the active campaign save directory",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a new campaign state")
    p_init.add_argument("--difficulty", choices=["easy", "normal", "hard"])
    p_init.add_argument("--creativity", choices=["wild", "normal", "strict"])
    p_init.add_argument("--rules", help="Active ruleset filename")
    p_init.add_argument("--campaign", help="Active campaign filename")
    p_init.add_argument("--lore", help="Comma-separated lore filenames")
    p_init.add_argument("--genre", help="Selected genre")
    p_init.add_argument("--location", help="Starting location")
    p_init.add_argument("--facing", choices=["N", "S", "E", "W", "n", "s", "e", "w"])
    p_init.add_argument("--players-json", help="JSON array of initial characters")
    p_init.set_defaults(func=cmd_init)

    p_pub = sub.add_parser("get-public", help="Read public scene, party, and round status")
    p_pub.set_defaults(func=cmd_get_public)

    p_gm = sub.add_parser("get-gm", help="Read full state including GM secrets")
    p_gm.set_defaults(func=cmd_get_gm)

    p_dials = sub.add_parser("set-dials", help="Update difficulty or GM creativity")
    p_dials.add_argument("--difficulty", choices=["easy", "normal", "hard"])
    p_dials.add_argument("--creativity", choices=["wild", "normal", "strict"])
    p_dials.set_defaults(func=cmd_set_dials)

    p_char = sub.add_parser("update-character", help="Create or update a character")
    p_char.add_argument("--player", required=True, help="Character name or player_id")
    p_char.add_argument("--data", required=True, help="JSON object of fields to merge")
    p_char.add_argument("--create", action="store_true", help="Create new character entry")
    p_char.set_defaults(func=cmd_update_character)

    p_world = sub.add_parser("update-world", help="Merge JSON patch into world_state")
    p_world.add_argument("--data", required=True, help="JSON object to merge into world_state")
    p_world.set_defaults(func=cmd_update_world)

    p_rec = sub.add_parser("record-action", help="Record an action for a player/character")
    p_rec.add_argument("--player", required=True, help="Target character name or player_id")
    p_rec.add_argument("--by", required=True, help="Speaker player_id (supports party leader)")
    p_rec.add_argument("--action", required=True, help="Declared action text")
    p_rec.add_argument("--roll", help="Optional JSON output from roll_dice.py")
    p_rec.set_defaults(func=cmd_record_action)

    p_adv = sub.add_parser("advance-round", help="Finalize round once all actions are recorded")
    p_adv.add_argument("--force", action="store_true", help="Force round advance even if players are missing")
    p_adv.set_defaults(func=cmd_advance_round)

    p_exp = sub.add_parser("export-recap", help="Export pause/session-close summary JSON")
    p_exp.set_defaults(func=cmd_export_recap)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        output = args.func(args)
        print(json.dumps(output, indent=2))
        return 0
    except (KeyError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())