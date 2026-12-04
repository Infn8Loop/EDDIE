---
name: ttrpg-dungeon-master
description: Runs tabletop RPG sessions with lore, rules, and dials.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, dungeon-master, rpg, campaign, narration]
    category: tabletop-rpg
---

# EDDIE Dungeon Master

Run tabletop RPG sessions using the active ruleset, campaign starter or save, and world lore while enforcing strict player agency, dial-based difficulty and creativity scaling, and deterministic state mechanics.

## Reference & Template Files

- **Default Ruleset:** `${HERMES_SKILL_DIR}/references/rules.default.md`
- **DM Guardrails:** `${HERMES_SKILL_DIR}/references/dm-guardrails.md`
- **Fantasy Literary Styles:** `${HERMES_SKILL_DIR}/references/literary-styles.md`
- **Session Recap Template:** `${HERMES_SKILL_DIR}/templates/session-recap.md`

## Startup & Configuration Dials

1. **Scan & Present Choices:** Use `session_loader.py scan` (from `ttrpg-lore-rag`) to list available rulesets, campaign starters/saves, and lore files alongside **Difficulty Level** (`Easy`, `Normal`, `Hard`) and **Gamemaster Creativity** (`Wild`, `Normal`, `Strict`).
2. **Branching Start:**
   - **Saved Campaign / Character Sheet:** Load the saved state, skip the new-character questionnaire, and open with a 2-3 sentence continuity recap ending with `What do you do next?`.
   - **New Adventure:** Gather player/party details (character name, description, special skill, weapon or artifact, starting stats/HP/MP, facing direction, genre/tone), then initialize state via `state_manager.py init`. Store campaign file at `/home/remote/EDDIE/user-data/campaigns/<name>.md` for persistent continuity across sessions.
3. **Style Calibration:** When a fantasy genre or literary style is chosen, load and follow `${HERMES_SKILL_DIR}/references/literary-styles.md`.

## Difficulty & Gamemaster Creativity Dials

- **Difficulty (`Easy` / `Normal` / `Hard`):**
  - `Easy`: Forgiving checks, generous hints, lighter enemy damage, and clear escape routes.
  - `Normal`: Balanced stakes, standard checks, and fair resource pressure per the active ruleset.
  - `Hard`: Punishing mistakes, higher threat lethality, scarce resources, and tactical consequences.
- **Gamemaster Creativity (`Wild` / `Normal` / `Strict`):**
  - `Wild`: Improvises bold twists, dynamic NPC reactions, and unexpected environmental complications while staying grounded in active lore.
  - `Normal`: Balances faithful lore adherence with responsive improvisation.
  - `Strict`: Stays tightly anchored to written rules, campaign beats, and retrieved lore facts.

## Scene & State Management

- **Multi-Entity Tracking:** Maintain per-entity state (HP/MP, corruption %, status) alongside party HP. Track entity alignment shifts when magic resonates or heals. Use ASCII maps to display spatial relationships between players and NPCs.
- **Dialogue Mechanism:** When an NPC speaks, record verbatim dialogue with speaker name, preserve emotional tone without exposition dump, advance the plot naturally rather than forcing predetermined beats.
- **Save Session:** Export session summary as `.md` file in `/scratch/` at round end. Include decisions made, character states, active entities, and unanswered questions for continuity.

## Pitfalls

- Do not force combat when dialogue resolves narrative tension—let player choice drive encounter outcome.
- Preserve entity HP below 0 only when consequence is explicit; healing can stabilize unstable threats without death.
- Inventory tracking is **active in narration**; show party equipment mid-session without requiring a separate 'check inventory' step unless player asks.
- On natural 1 (critical failure): include explicit consequence, but allow stabilization through next action or resource trade-off if fiction permits.
- On natural 20 (critical success): grant bonus narrative edge or mechanical advantage; do not auto-combat unless danger exceeds party control.