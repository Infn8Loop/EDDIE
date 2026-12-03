---
name: eddie-harvest-store
description: Writes a manifest for a run's fetched files and review report. Does not copy, move, score, validate, or ingest anything.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, storage, eddie]
    category: tabletop-rpg
---

# EDDIE Harvest — Store

You list files. You do not judge them.

## Input

`<run_dir>/fetched/*.md` and `<run_dir>/review-report.md`.

## Steps

1. Read the frontmatter of each file in `<run_dir>/fetched/`.
2. Write `<run_dir>/manifest.json` listing each file, its `source_url`, and its `word_count`, plus a `stored_at` timestamp. Build it from the frontmatter only. Do not summarize or edit page text.
3. Do not copy, move, or edit any files. Do not write to `user-data/`.

Example manifest:

```json
{
  "run_id": "run-20261203-1345",
  "files": [
    {"file": "some-page.md", "source_url": "https://...", "word_count": 1842}
  ],
  "stored_at": "<ISO timestamp>"
}
```

## Done

Report the number of files listed in the manifest and the path to `review-report.md`. Then tell the user: review the files in `fetched/`, delete what you don't want, move the keepers into `user-data/lore/` with the `harvested-` prefix, and then run `python3 skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py`.