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

1. Read `/home/remote/EDDIE/skills/tabletop-rpg/ttrpg-dungeon-master/references/literary-styles.md`; load it via the `ttrpg-dungeon-master` skill's `references/literary-styles.md` reference.
2. If the user named a genre, use the matching section. Otherwise, choose one of the ten sections at random using an actual random draw (for example, `python3 -c "import random; print(random.randint(1,10))"`); do not choose by intuition or inspect existing campaigns to make this choice.
3. Tell the user which section you chose in one line, then continue without waiting.
4. Apply its story tropes, sentence rhythm and diction, sensory focus, and DM narration rules throughout the campaign starter.

## Step 2 — Write the campaign starter

Choose a short kebab-case slug for the campaign, for example `the-ember-crown`. Check that `<slug>.md` in the campaign folder does not exist. If it exists, choose another slug and check that candidate.

Draft the complete campaign in one pass, then write `/home/remote/EDDIE/user-data/campaigns/<slug>.md` using these headings. Check the candidate slug is unused before writing; if filesystem tools are available, verify the saved file and its required headings, opening ending, forbidden save headings, and word count after writing. Never overwrite an existing campaign.

```markdown
# Campaign Starter: <Title>

- **Recommended Genre:** <section name from the style reference>
- **Default Tone:** <three to six words>
- **Starting Location:** <place name>
- **Starting Facing:** `<N, E, S, or W>`

## Public Premise & Opening Hook

<One or two paragraphs the players may hear. Establish the Ordinary World and Call to Adventure.>

## Read-Aloud Opening

<One paragraph of plain spoken narration for the first turn. No Markdown, symbols, or parenthetical notes. State that party HP is full and which direction the party faces. End with exactly: What do you do next?>

## Key Public NPCs

- **<Name>:** <role, look, what they want, one quirk>
<Three or four NPCs. One of them is the Mentor.>

## GM Secrets & Hidden Plot Threads (Do Not Reveal Directly)

### Hero's Journey Beats

1. **Ordinary World & Call:** <the party's starting situation and the event that demands action>
2. **Hesitation & Mentor:** <why they might refuse, and who helps them take the first step>
3. **Threshold & Tests:** <the point of no return and two or three encounters, each with a location and check or choice>
4. **Approach:** <how the party reaches the central danger>
5. **Ordeal:** <the central confrontation and a meaningful way to win without combat>
6. **Reward & Road Back:** <what success gains, its cost, and the consequence that follows>
7. **Final Test:** <a last challenge that shows how the party has changed>
8. **Return:** <what changes in the world if the party succeeds>

### Hidden Truths

- <Two or three secrets that explain the plot, written for the GM only>

### Opening Locations & Hazards

1. **<Location>:** <description, hazard, and a check such as `DC 13 WIS`>
2. **<Location>:** <description, hazard, and a check>
3. **<Location>:** <description, hazard, and a check>
```

Rules for the campaign file:

- Aim for 700–1,000 words and never exceed 1,200 words.
- Keep player-facing sections free of secrets. Put every twist in the GM Secrets section.
- Do not use the headings `Session Recap` or `Party Status`. The session loader treats files with those headings as save files, not starters.
- Use invented names and places only. Do not copy text, names, or settings from published books, games, or films.
- Keep each beat concise; avoid repeating details already covered in the public sections or hazards list.

## Step 3 — Check the file

Before saving, do one brief check of the draft: confirm the required sections are present, the Read-Aloud Opening ends exactly with "What do you do next?", player-facing sections do not reveal GM secrets, and the word count is 700–1,200. Revise once only if a check fails, then save the completed file. Do not reread or revise a draft that passes.

## Done

Stop processing. Report to the user:

- the chosen genre and style section
- the one file path and approximate word count
- one sentence summarizing the campaign premise