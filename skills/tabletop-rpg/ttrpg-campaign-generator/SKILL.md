---
name: ttrpg-campaign-generator
description: Generates a new EDDIE campaign starter in hero's-journey form plus one short matching lore file, using a genre and literary style from the DM's literary-styles reference. Writes two files, then stops and asks the user what to do next.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, campaign, lore, generator, eddie]
    category: tabletop-rpg
---

# EDDIE Campaign Generator

You write one campaign starter and one short lore file, then stop. You do not run a game session, index lore, search the web, or edit any existing file.

## Paths

- **Style reference (read only):** `/home/remote/EDDIE/skills/tabletop-rpg/ttrpg-dungeon-master/references/literary-styles.md`
- **Campaign output folder:** `/home/remote/EDDIE/user-data/campaigns/`
- **Lore output folder:** `/home/remote/EDDIE/user-data/lore/`

Write only the two new files described below. Do not overwrite, rename, or edit any file that already exists.

## Step 1 — Choose a genre and style

1. Read the style reference. It has ten numbered sections, from High / Epic Fantasy to Science Fantasy / Dying Earth.
2. If the user named a genre, use the matching section. Otherwise, list the files in the campaign folder and pick a section whose genre none of them already uses.
3. Tell the user which section you chose in one line, then continue without waiting.
4. From that section, use its story tropes, sentence rhythm and diction, sensory focus, and DM narration rules. Use them for every part of both files.

## Step 2 — Write the campaign starter

Choose a short kebab-case slug for the campaign, for example `the-ember-crown`. Check that neither `<slug>.md` in the campaign folder nor `<slug>-lore.md` in the lore folder exists. If either exists, choose a different slug.

Write `/home/remote/EDDIE/user-data/campaigns/<slug>.md` in this structure, using these headings exactly:

```markdown
# Campaign Starter: <Title>

- **Recommended Genre:** <section name from the style reference>
- **Default Tone:** <three to six words>
- **Recommended Lore Files:** `<slug>-lore.md`
- **Starting Location:** <place name>
- **Starting Facing:** `<N, E, S, or W>`

## Public Premise & Opening Hook

<Two or three paragraphs the players may hear. This is the Ordinary World and the Call to Adventure.>

## Read-Aloud Opening

<One paragraph of plain spoken narration for the first turn. No Markdown, symbols, or parenthetical notes. State that party HP is full and which direction the party faces. End with exactly: What do you do next?>

## Key Public NPCs

- **<Name>:** <role, look, what they want, one quirk>
<Three or four NPCs. One of them is the Mentor.>

## GM Secrets & Hidden Plot Threads (Do Not Reveal Directly)

### Hero's Journey Beats

1. **Ordinary World:** <the party's starting situation>
2. **Call to Adventure:** <the event that demands action>
3. **Refusal of the Call:** <the cost, fear, or pressure that makes them hesitate>
4. **Meeting the Mentor:** <who helps, and what they give>
5. **Crossing the Threshold:** <the point of no return, and where it is>
6. **Tests, Allies, and Enemies:** <two or three encounters, each with a location and a check or choice>
7. **Approach to the Inmost Cave:** <the approach to the central danger>
8. **The Ordeal:** <the central confrontation; give a way to win without combat>
9. **The Reward:** <what is gained, and what it costs>
10. **The Road Back:** <the consequence that chases them>
11. **The Resurrection:** <the final test that proves the party has changed>
12. **Return with the Elixir:** <what changes in the world when they succeed>

### Hidden Truths

- <Two or three secrets that explain the plot, written for the GM only>

### Opening Locations & Hazards

1. **<Location>:** <description, hazard, and a check such as `DC 13 WIS`>
2. **<Location>:** <description, hazard, and a check>
3. **<Location>:** <description, hazard, and a check>
```

Rules for the campaign file:

- Keep it between 700 and 1,200 words.
- Keep player-facing sections free of secrets. Put every twist in the GM Secrets section.
- Do not use the headings `Session Recap` or `Party Status`. The session loader treats files with those headings as save files, not starters.
- Use invented names and places only. Do not copy text, names, or settings from published books, games, or films.

## Step 3 — Review the campaign and decide the lore

Re-read the campaign file you wrote. List, for yourself, what a GM would need to look up during play:

- the world or region and its history
- the factions and what each wants
- the creatures the party will meet, including any from the Tests and the Ordeal
- the named NPCs
- the places in Opening Locations & Hazards

Write lore only for things the campaign actually uses. Do not invent extra regions or factions.

## Step 4 — Write the lore file

Write `/home/remote/EDDIE/user-data/lore/<slug>-lore.md`:

```markdown
# <World or Region Name> — Lore

## The World
<History and setting, as commonly known in the world>

## Places
- **<Place>:** <what it is and what is known about it>

## Factions
- **<Faction>:** <who they are and what they want, publicly>

## Creatures
- **<Creature>:** <appearance, habits, known weaknesses, typical threat>

## Notable People
- **<NPC>:** <public reputation and role>

## Encounters & Customs
- <Local customs, taboos, or rules a traveler would hear about>
```

Rules for the lore file:

- Keep it between 400 and 850 words. Files up to 900 words are loaded directly into a session, so staying under that keeps the lore inline.
- Write it as encyclopedic fact, in the style section's diction. No read-aloud narration, and no "What do you do next?".
- Do not include GM secrets or hidden truths. Lore is what people in the world know or believe. Rumors are allowed if they are labeled as rumors.
- Every place, creature, faction, and NPC named in the lore must appear in the campaign file.

## Step 5 — Check both files

1. Read both files back.
2. Confirm the campaign's `Recommended Lore Files` line names the exact lore filename.
3. Confirm the Read-Aloud Opening ends with "What do you do next?".
4. Count the words in each file and confirm they are inside the limits. If not, edit only the file you just wrote.

## Done

Stop processing. Report to the user:

- the chosen genre and style section
- the two file paths and their word counts
- one sentence summarizing the campaign premise

Then check your context. If the session shows how much of the context window is used, report it. If more than about 70 percent is used, recommend starting a new session before doing more.

Ask the user which they want next:

1. Read the campaign file or the lore file.
2. Index the new lore with `python3 /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py --files <slug>-lore.md`.
3. Nothing for now.

Wait for the user's answer. Do not run the ingest script without their approval.