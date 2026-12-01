#!/usr/bin/env python3
"""Deterministic polyhedral dice roller for EDDIE."""

import argparse
import json
import random
import re
import sys

DICE_RE = re.compile(r"^\s*(\d*)d(\d+)\s*([+-]\s*\d+)?\s*$", re.IGNORECASE)


def parse_expression(expr: str) -> tuple[int, int, int]:
    match = DICE_RE.match(expr)
    if not match:
        raise ValueError(
            f"Invalid dice expression '{expr}'. Expected format like '1d20+4' or '2d6-1'."
        )
    count = int(match.group(1)) if match.group(1) else 1
    sides = int(match.group(2))
    mod_str = match.group(3)
    modifier = int(mod_str.replace(" ", "")) if mod_str else 0

    if count < 1 or count > 100:
        raise ValueError("Dice count must be between 1 and 100.")
    if sides < 2 or sides > 1000:
        raise ValueError("Dice sides must be between 2 and 1000.")
    return count, sides, modifier


def roll_dice(expr: str, advantage: bool = False, disadvantage: bool = False) -> dict:
    if advantage and disadvantage:
        advantage = False
        disadvantage = False

    count, sides, modifier = parse_expression(expr)
    mode = "normal"

    if (advantage or disadvantage) and count == 1 and sides == 20:
        r1 = random.randint(1, sides)
        r2 = random.randint(1, sides)
        all_rolls = [r1, r2]
        chosen = max(r1, r2) if advantage else min(r1, r2)
        kept_rolls = [chosen]
        mode = "advantage" if advantage else "disadvantage"
    else:
        all_rolls = [random.randint(1, sides) for _ in range(count)]
        kept_rolls = list(all_rolls)
        if advantage or disadvantage:
            mode = "ignored_non_d20"

    subtotal = sum(kept_rolls)
    total = subtotal + modifier

    is_d20 = count == 1 and sides == 20
    nat_20 = is_d20 and kept_rolls[0] == 20
    nat_1 = is_d20 and kept_rolls[0] == 1

    return {
        "expression": expr.strip(),
        "mode": mode,
        "all_rolls": all_rolls,
        "kept_rolls": kept_rolls,
        "modifier": modifier,
        "total": total,
        "natural_20": nat_20,
        "natural_1": nat_1,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="EDDIE deterministic dice roller")
    parser.add_argument("expression", help="Dice expression (e.g., 1d20+4, 2d6-1)")
    parser.add_argument(
        "--advantage", action="store_true", help="Roll 2d20 and keep the highest"
    )
    parser.add_argument(
        "--disadvantage", action="store_true", help="Roll 2d20 and keep the lowest"
    )
    args = parser.parse_args()

    try:
        result = roll_dice(
            args.expression, advantage=args.advantage, disadvantage=args.disadvantage
        )
        print(json.dumps(result, indent=2))
        return 0
    except ValueError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())