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
