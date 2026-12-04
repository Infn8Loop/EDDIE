---
name: ttrpg-campaign-generator
description: Generates one genre-styled EDDIE campaign starter.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, campaign, generator, eddie]
    category: tabletop-rpg
---

# EDDIE Campaign Generator

You write one campaign starter then stop. You do not run a game session, generate lore, search the web, or edit any existing file.

## Paths

- **Style reference (read only):** `/home/remote/EDDIE/skills/tabletop-rpg/ttrpg-dungeon-master/references/literary-styles.md`
- **Campaign output folder:** `/home/remote/EDDIE/user-data/campaigns/`

Write only the one new file described below. Do not overwrite, rename, or edit any file that already exists.

## Step 1 — Choose a genre and style

1. Read the style reference. It has ten numbered sections, from High / Epic Fantasy to Science Fantasy / Dying Earth.
2. If the user named a genre, use the matching section. Otherwise, list the files in the campaign folder and pick a section whose genre none of them already uses.
3. Tell the user which section you chose in one line, then continue without waiting.
4. From that section, use its story tropes, sentence rhythm and diction, sensory focus, and DM narration rules throughout the campaign starter.

## Step 2 — Write the campaign starter

Choose a short kebab-case slug for the campaign, for example `the-ember-crown`. Check that `<slug>.md` in the campaign folder does not exist. If it exists, choose a different slug.

Write `/home/remote/EDDIE/user-data/campaigns/<slug>.md` in this structure, using these headings exactly:

```markdown
# Campaign Starter: <Title>

- **Recommended Genre:** <section name from the style reference>
- **Default Tone:** <three to six words>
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

## Step 3 — Check the file

1. Read the campaign file back.
2. Confirm the Read-Aloud Opening ends with "What do you do next?".
3. Count the words in the file and confirm it is inside the 700-to-1,200-word limit. If not, edit only the file you just wrote.

## Done

Stop processing. Report to the user:

- the chosen genre and style section
- the one file path and word count
- one sentence summarizing the campaign premise