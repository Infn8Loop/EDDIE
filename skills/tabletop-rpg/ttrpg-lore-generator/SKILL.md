---
name: ttrpg-lore-generator
description: Generates one genre-styled EDDIE lore document.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, campaign, lore, generator, eddie]
    category: tabletop-rpg
---

# EDDIE Lore Generator

You write one lore document then stop. You do not run a game session, index lore, search the web, or edit any existing file.

## Paths

- **Style reference (read only):** `/home/remote/EDDIE/skills/tabletop-rpg/ttrpg-dungeon-master/references/literary-styles.md`
- **Lore output folder:** `/home/remote/EDDIE/user-data/lore/`

Write only the one new file described below. Do not overwrite, rename, or edit any file that already exists.

## Step 1 — Choose a genre and style

1. Read the style reference. It has ten numbered sections, from High / Epic Fantasy to Science Fantasy / Dying Earth.
2. If the user named a genre, use the matching section. Otherwise, list the lore folder and pick a section whose genre is not already represented by existing lore files.
3. Tell the user which section you chose in one line, then continue without waiting.
4. From that section, use its story tropes, sentence rhythm and diction, sensory focus, and DM narration rules throughout the lore document.

## Step 2 — Write the lore file

Write a lore document of 500 words or more in `/home/remote/EDDIE/user-data/lore/<slug>-lore.md` using the chosen genre and style. The file should have this structure:

```markdown
# Lore: <Title>

- **Recommended Genre:** <section name from the style reference>

## Overview

<Two or three paragraphs establishing the place, people, history, or current crisis.>

## Enemies

- **<Name>:** <role, motivations, capabilities, and relation to the setting>

## NPCs

- **<Name>:** <role, appearance, goals, and a revealing quirk>

## Encounters

- **<Encounter Name>:** <location, participant, choice or danger, and possible outcome>

### Unexpected Twist

<One secret or reversal that changes how the setting is understood.>
```

Choose a short kebab-case slug for the lore, for example `the-ember-crown`. Check that `<slug>-lore.md` in the lore folder does not exist. If it exists, choose a different slug.

Rules for the lore file:

- Keep it between 400 and 800 words.
- Use invented names and places only. Do not copy text, names, or settings from published books, games, or films.
- Keep GM secrets and twists clearly separate from public setting facts.

## Step 3 — Check the file

1. Read the file back.
2. Confirm the document uses the exact headings in the template.
3. Count the words in the file and confirm it is inside the 400-to-800-word limit. If not, edit only the file you just wrote.

## Done

Stop processing. Report to the user:

- the chosen genre and style section
- the one file path and word count
- one sentence summarizing the lore
