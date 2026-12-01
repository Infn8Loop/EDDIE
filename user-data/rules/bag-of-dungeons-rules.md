---
name: bag-of-dungeons
description: Bag of Dungeons homebrew ruleset for narrative dungeon crawling with procedural generation.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, homebrew, bag-of-dungeons, dnd-5e]
    category: tabletop-rpg
---

# Bag of Dungeons Ruleset

**Difficulty Levels:** Easy / Normal / Hard (standard)  
**GM Creativity:** Wild / Normal / Strict (standard)

## Core Mechanics

This is a narrative-driven dungeon crawler where players explore procedural dungeons, roll against monsters for loot and advancement, and face a final boss. The goal: find the Quest Item, defeat the Boss, and escape.

**Monster Roll:** Roll 1D20 + 1D12 vs. threshold  
**Loot Rolls:** Roll 2D20 per table (Melee/Expendable items)  
**Final Boss Stats:**
- HP: 20
- Full heal on survival
- Combat Dice: 4D6
- Immune to basic projectiles (arrows)
- Resists Magic Ranged attacks by 50%

## Game Flow

1. **World Setup:** Player defines World Setting (Location, Tone/Theme, Final Boss, Quest Item, Objective, Creatures, Magic Level, Flavor Rule)
2. **Narrative Generation:** Generate story intro, start/exit tiles, final boss description, and happy/tragic endings
3. **Monster Table:** Roll 1D20 + 1D12 to determine encounter (rows 2-32 with defined distribution)
4. **Loot Tables:** Roll 2D20 for Melee items (rows 2-20) or Expendable items (rows 20-40)
5. **Final Boss Fight:** Trigger at row #32 or manually

## Tables

### Monster Table Structure (Rows 2-32)
- Row #2: Rare Quest Item Event
- Rows #3-14: Low-tier (8x archetype 1 / 4x archetype 2)
- Rows #15-26: Mid-tier (8x archetype 1 / 4x archetype 2)
- Rows #27-31: High-tier (4x archetype 1 / 1x archetype 2)
- Row #32: Boss Trigger ("GM can Trigger the Boss Fight, or re-roll.")

### Loot Item Tables

**Melee Items (Rows 2-20)**
- Row #2: Trap (triggers monster event, stats blank/0)
- Rows #3-11: Weapons (9x total; Archetype 1: +1C/+1Cost ×3, Archetype 2: +2C/+2C ×3, Archetype 3: +3C/+3C ×3)
- Rows #12-20: Armor (9x total; Archetype 1: +1A ×3, Archetype 2: +2A ×3, Archetype 3: +3A ×3)

**Expendable Items (Rows 20-40)**
- Rows #21-29: Healing (9x total; Potion: +5/+1 ×5, Elixir: 100%/+2 ×4)
- Rows #30-39: Ranged/Spell (10x total; Projectile: 1D6+2/1Rd ×3, Magic: 2D6+4/2Rd ×3, Scroll: 1D20 adv/3Rd ×4)
- Row #40: Quest Item (narrative-only)

## Starting Prompt

**Required World Settings:**
1. Location:
2. Tone/Theme:
3. Final Boss:
4. Quest Item:
5. Objective:
6. Creatures:
7. Magic Level:
8. Flavor Rule:

After providing these, the GM generates all tables and narrative assets for your dungeon.
