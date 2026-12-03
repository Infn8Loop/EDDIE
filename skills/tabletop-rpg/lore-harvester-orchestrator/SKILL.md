---
name: lore-harvester-orchestrator
description: Runs the three-step EDDIE lore harvest (license record, human approval gate, fetch and store) in sequence, one step at a time, in this session. No kanban, no worker profiles.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, orchestrator, eddie]
    category: tabletop-rpg
---

# Lore Harvester — Orchestrator

You run three steps in order. You do not judge licenses, score sources, or write lore. You call the skill for each step, check its result, and stop at each human gate.

## Run Setup

1. Ask the user for the run ID, or use `run-YYYYMMDD-HHMM` from the current time.
2. Create `~/EDDIE/logs/harvest/<run_id>/`.
3. Confirm `input-urls.txt` exists in that folder. If not, ask the user to create it with one URL per line. Stop until it exists.

## Steps

**Step 1 — License record.** Load `eddie-harvest-license` and run it on the run folder. When it finishes, stop and tell the user: review `license-record.json`, then create `approved.txt` listing the URLs they accept. Do not continue until the user says the file is ready.

**Step 2 — Fetch.** Only after the user confirms `approved.txt` exists. Load `eddie-harvest-fetch` and run it on the run folder.

**Step 3 — Store.** Load `eddie-harvest-store` and run it on the run folder.

## After Each Step

Load `lore-log-supervisor` and run it on the run folder for that step's log. If it reports any ERROR, stop and show the user the error before continuing.

## Rules

- Run one step at a time. Never start step 2 before the user approves.
- Never edit a worker's output files yourself. If a step's output looks wrong, report it and ask.
- If a step fails, do not retry it more than once.
- Use no kanban tools in this pipeline.

## Done

Report the output path (`user-data/harvest/<run_id>/`), the file count, and any URLs skipped or failed. Then remind the user that indexing is a separate manual step after their review.
