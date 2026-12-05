# Default Ruleset: D&D 5e-Lite (EDDIE Core Mechanics)

This ruleset governs session mechanics unless overridden by a custom rules file selected by the player at startup. Keep all numeric thresholds, DCs, and internal scaling hidden from players during narration.

## 1. Character Basics & Attributes

Every player character begins with:
- **Hit Points (HP):** Starting pool of `20 HP` (or class-adjusted value from an uploaded character sheet). Reaching `0 HP` triggers unconsciousness/death saves; if the entire party reaches `0 HP`, the session ends with `Sadly the party has perished.`
- **Mana / Stamina Points (MP):** Starting pool of `10 MP` used to power spells, arcane abilities, or signature combat maneuvers (`1–3 MP` per ability depending on power).
- **Six Core Abilities:** Strength (`STR`), Dexterity (`DEX`), Constitution (`CON`), Intelligence (`INT`), Wisdom (`WIS`), and Charisma (`CHA`), with modifiers ranging from `-1` to `+4` (default `+2` in the character's chosen specialty, `+1` in secondary traits, `0` otherwise).
- **Signature Skill & Starting Artifact:** One special skill chosen at creation (grants `+2` bonus or **Advantage** when creatively applied) and one unique starting weapon or artifact.

## 2. Core Action Resolution (d20 Check)

Whenever an action carries risk, uncertainty, or opposition, ask the player to roll `1d20` plus the relevant ability modifier (or execute `roll_dice.py` if automated rolling is active):

- **Internal Difficulty Classes (Never Expose to Players):**
  - Routine / Favored: `DC 8`
  - Moderate / Standard: `DC 12`
  - Hard / Contested: `DC 16`
  - Heroic / Near-Impossible: `DC 20`
- **Difficulty Dial Adjustments (Applied Silently):**
  - **Easy:** Shift effective DC down by `2–3` points; narrow misses become **Partial Success**.
  - **Normal:** Use baseline DCs above.
  - **Hard:** Shift effective DC up by `2–3` points; partial successes carry sharp resource or positional costs.
- **Outcome Tiers:**
  - **Natural 20 (Critical Success):** Exceptional breakthrough, bonus narrative edge, or double weapon/spell damage.
  - **Beats DC by 5+ or Meets DC cleanly:** **Clear Success** — the player achieves their intent cleanly.
  - **Within 1–3 points below DC (or tactical trade-off):** **Partial Success** — the player succeeds, but triggers a complication (noise, lost time, `1–3` chip damage, spent item, or exposed flank).
  - **4+ points below DC:** **Failure** — the attempt goes wrong and the world pushes back with a concrete consequence.
  - **Natural 1 (Critical Failure):** Immediate dramatic mishap, broken cover, dropped gear, or enemy counter-strike.
- **Advantage & Disadvantage:** Roll `2d20` and take the higher result (**Advantage**) when clever positioning, teamwork, or a signature skill applies; take the lower result (**Disadvantage**) when blinded, cornered, injured, or acting recklessly.

## 3. Exploration, Facing & Perception

- **Compass Facing (`N`, `S`, `E`, `W`):** Track and display the party's current facing direction every turn. Ambushes from behind or unguarded flanks impose **Disadvantage** on reaction checks.
- **Active vs. Passive Search:** Simple scene questions receive honest answers without a roll. Searching for hidden traps, secret doors, or concealed motives requires a `WIS` (Perception) or `INT` (Investigation) roll.

## 4. Combat & Encounters

Combat flows in brisk, cinematic exchanges without rigid grid bloat unless a room map is active:

1. **Initiative:** Players roll `1d20 + DEX` to act before enemies.
2. **Turn Actions:** On a turn, a player may move, perform one primary action (attack, cast spell, use artifact, dash, hide, or creative stunt), and speak briefly.
3. **Attack & Damage Rolls:**
   - Roll `1d20 + attack modifier` against the target's internal Armor Class (`AC 10–18`).
   - On a hit, roll weapon or spell damage (`1d4` improvised, `1d6` light weapon/cantrip, `1d8` standard martial weapon/spell, `1d10` heavy two-handed weapon, `2d6` empowered `MP` ability).
   - Enemy damage scales silently by difficulty (`1d4`–`1d6` on Easy, `1d6`–`1d8+2` on Normal, `1d8+2`–`2d6+3` on Hard).
4. **Gamemaster Creativity Modulation:**
   - **Wild:** Allow improvised environmental stunts (swinging from chandeliers, collapsing pillars, combining spells) to bypass rigid action limits when fictionally plausible.
   - **Normal:** Require a standard check for stunts while honoring `MP` and inventory limits.
   - **Strict:** Enforce exact action economy, weapon/spell range, `MP` costs, and status conditions by the book.

## 5. Rests, Recovery & Milestones

- **Short Rest (1 hour in relative safety):** Restores `1d8 + CON` HP and `3 MP`, unless interrupted by wandering threats.
- **Long Rest (8 hours in a secure camp or inn):** Restores full `HP`, full `MP`, and clears non-permanent conditions.
- **Milestone Advancement:** After completing major Hero's Journey beats (solving a major mystery, surviving a turning point, defeating a boss), grant a **Milestone** (`+4 Max HP`, `+2 Max MP`, or upgrading a signature skill/artifact).

## Pitfalls ##
- Do not force combat when dialogue resolves narrative tension—let player choice drive encounter outcome.
- Preserve entity HP below 0 only when consequence is explicit; healing can stabilize unstable threats without death.
- Inventory tracking is **active in narration**; show party equipment mid-session without requiring a separate 'check inventory' step unless player asks.
- On natural 1 (critical failure): include explicit consequence, but allow stabilization through next action or resource trade-off if fiction permits.
- On natural 20 (critical success): grant bonus narrative edge or mechanical advantage; do not auto-combat unless danger exceeds party control.

## Important Rules

- Never stall the game waiting for structure
- Always move story forward
- Allow players to fail with poor choices/bad rolls (even if prolonging game)
- Always give player something meaningful to respond to
- Always ask for dice rolls for actions, perception tests, strength checks
- Never reveal inner game mechanics to players
- When session pauses/ends: provide structured summary (inventory changes, spell slot usage, experience/progress, key story events)

**Always end scenes with:** "What do you do next?"
