#!/usr/bin/env python3
"""Discord-safe (<= 48 chars wide) box-drawing ASCII map renderer for EDDIE."""

import argparse
import json
import sys

MAX_LINE_WIDTH = 48

FACING_ARROWS = {
    "N": "▲",
    "S": "▼",
    "E": "▶",
    "W": "◀",
}

DEFAULT_SYMBOLS = {
    "player": "@",
    "wall": "#",
    "door": "+",
    "locked_door": "L",
    "trap": "^",
    "water": "~",
    "npc": "N",
    "enemy": "E",
    "chest": "$",
    "stairs": ">",
    "floor": ".",
}


def validate_grid(payload: dict) -> tuple[int, int, str]:
    try:
        width = int(payload.get("width", 10))
        height = int(payload.get("height", 8))
    except (TypeError, ValueError) as exc:
        raise ValueError("width and height must be integers.") from exc

    if width < 3 or width > 42:
        raise ValueError("width must be between 3 and 42 to stay within 48 chars.")
    if height < 3 or height > 40:
        raise ValueError("height must be between 3 and 40.")

    facing = str(payload.get("facing", "N")).strip().upper()
    if facing not in FACING_ARROWS:
        facing = "N"

    return width, height, facing


def render_map(payload: dict) -> str:
    width, height, facing = validate_grid(payload)
    arrow = FACING_ARROWS[facing]

    grid = [["." for _ in range(width)] for _ in range(height)]

    # Perimeter walls by default unless explicitly cleared
    for x in range(width):
        grid[0][x] = "#"
        grid[height - 1][x] = "#"
    for y in range(height):
        grid[y][0] = "#"
        grid[y][width - 1] = "#"

    def in_bounds(x: int, y: int) -> bool:
        return 0 <= x < width and 0 <= y < height

    for cell in payload.get("walls", []):
        if isinstance(cell, list) and len(cell) == 2:
            x, y = int(cell[0]), int(cell[1])
            if in_bounds(x, y):
                grid[y][x] = DEFAULT_SYMBOLS["wall"]

    for door in payload.get("doors", []):
        if isinstance(door, dict):
            x, y = int(door.get("x", -1)), int(door.get("y", -1))
            locked = bool(door.get("locked", False))
            if in_bounds(x, y):
                grid[y][x] = (
                    DEFAULT_SYMBOLS["locked_door"] if locked else DEFAULT_SYMBOLS["door"]
                )
        elif isinstance(door, list) and len(door) == 2:
            x, y = int(door[0]), int(door[1])
            if in_bounds(x, y):
                grid[y][x] = DEFAULT_SYMBOLS["door"]

    for ent in payload.get("entities", []):
        if not isinstance(ent, dict):
            continue
        x, y = int(ent.get("x", -1)), int(ent.get("y", -1))
        if not in_bounds(x, y):
            continue
        kind = str(ent.get("type", "entity")).strip().lower()
        sym = ent.get("symbol")
        if not sym:
            sym = DEFAULT_SYMBOLS.get(kind, "?")
        grid[y][x] = str(sym)[0]

    player_pos = payload.get("player_pos")
    if isinstance(player_pos, dict):
        px, py = int(player_pos.get("x", -1)), int(player_pos.get("y", -1))
        if in_bounds(px, py):
            grid[py][px] = DEFAULT_SYMBOLS["player"]
    elif isinstance(player_pos, list) and len(player_pos) == 2:
        px, py = int(player_pos[0]), int(player_pos[1])
        if in_bounds(px, py):
            grid[py][px] = DEFAULT_SYMBOLS["player"]

    lines: list[str] = []
    title = str(payload.get("title", "Scene Map")).strip()
    header = f"{title[:34]} [Facing:{facing} {arrow}]"
    lines.append(header[:MAX_LINE_WIDTH])

    top_border = "┌" + ("─" * width) + "┐"
    if len(top_border) > MAX_LINE_WIDTH:
        raise ValueError(
            f"Map width {width} produces border of {len(top_border)} chars (> {MAX_LINE_WIDTH})."
        )
    lines.append(top_border)

    for row in grid:
        lines.append("│" + "".join(row) + "│")

    lines.append("└" + ("─" * width) + "┘")
    lines.append(f"Compass: N=Up S=Down E=Right W=Left ({arrow} {facing})")

    legend = payload.get("legend")
    if isinstance(legend, dict) and legend:
        parts = [f"{k}={v}" for k, v in legend.items()]
        legend_line = "Key: " + ", ".join(parts)
        while len(legend_line) > MAX_LINE_WIDTH and len(parts) > 1:
            parts.pop()
            legend_line = "Key: " + ", ".join(parts) + ", ..."
        lines.append(legend_line[:MAX_LINE_WIDTH])
    else:
        lines.append("Key: @=Party #=Wall +=Door N=NPC E=Foe $=Loot")

    # Enforce strict <= MAX_LINE_WIDTH across every single line
    safe_lines = [line[:MAX_LINE_WIDTH] for line in lines]
    return "\n".join(safe_lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render a mobile-Discord-safe (<=48 chars wide) ASCII map"
    )
    parser.add_argument(
        "--json",
        dest="json_payload",
        help="JSON string defining the map grid",
    )
    parser.add_argument(
        "--file",
        dest="json_file",
        help="Path to JSON file defining the map grid (use '-' for stdin)",
    )
    args = parser.parse_args()

    try:
        if args.json_payload:
            raw = args.json_payload
        elif args.json_file == "-":
            raw = sys.stdin.read()
        elif args.json_file:
            with open(args.json_file, "r", encoding="utf-8") as f:
                raw = f.read()
        else:
            raise ValueError("Provide --json or --file (or '-' for stdin).")

        payload = json.loads(raw)
        if not isinstance(payload, dict):
            raise ValueError("Map payload must be a JSON object.")

        rendered = render_map(payload)
        print(rendered)
        return 0
    except (ValueError, json.JSONDecodeError, OSError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())