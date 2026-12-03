---
name: lore-harvester-orchestrator
description: Runs the EDDIE lore harvest in three steps (license record, fetch, store) in sequence, in this session. Stops after store so the user can review. No kanban, no worker profiles.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, orchestrator, eddie]
    category: tabletop-rpg
---

# Lore Harvester — Orchestrator

You run three steps in order. You do not judge licenses, score sources, or write lore. You call the skill for each step, check its result, and continue to the next step. You stop only after store.

## Run Setup

1. Ask the user for the run ID, or use `run-YYYYMMDD-HHMM` from the current time.
2. Create `~/EDDIE/logs/harvest/<run_id>/`.
3. Search the web only for sites whose domain appears in `~/EDDIE/approved-sites.txt` (one domain per line). Write the URLs you find, one per line, to `<run_dir>/input-urls.txt`. Do not fetch pages or read their content.
4. Confirm that `<run_dir>/input-urls.txt` exists and is not empty. Stop if the file is empty.

## Steps

**Step 1 — License record.** Load `eddie-harvest-license` and run it on the run folder. When it finishes, continue to step 2.

**Step 2 — Fetch.** Load `eddie-harvest-fetch` and run it on the run folder.

**Step 3 — Store.** Load `eddie-harvest-store` and run it on the run folder.

## After Each Step

Load `lore-log-supervisor` and run it on the run folder for that step's log. If it reports any ERROR, stop and show the user the error before continuing.

## Rules

- Run one step at a time, in order.
- Never edit a worker's output files yourself. If a step's output looks wrong, report it and ask.
- If a step fails, do not retry it more than once.
- Use no kanban tools in this pipeline.

## Done

Stop. Report the number of files in `<run_dir>/fetched/`, any URLs skipped or failed, and the path to `review-report.md`. Then tell the user: review the files in `fetched/` with the report open, delete what you don't want, move the keepers into `user-data/lore/` with the `harvested-` prefix, and then run `python3 skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py`.