---
name: eddie-harvest-store
description: Copies a run's fetched files and license record into user-data/harvest/<run_id>/ with a manifest. Does not score, validate, or ingest anything.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, storage, eddie]
    category: tabletop-rpg
---

# EDDIE Harvest — Store

You move files. You do not judge them.

## Input

`<run_dir>/fetched/*.md`, `<run_dir>/license-record.json`, `<run_dir>/approved.txt`.

## Steps

1. Create `user-data/harvest/<run_id>/`. Never write into `user-data/lore/`. Lore is only indexed by a human after review.
2. Copy every file from `fetched/` into that folder unchanged.
3. Copy `license-record.json` and `approved.txt` into that folder unchanged.
4. Write `manifest.json` in that folder:

```json
{
  "run_id": "run-20261202-1900",
  "files": [
    {"file": "some-page.md", "source_url": "https://...", "word_count": 1842}
  ],
  "stored_at": "<ISO timestamp>"
}
```

Build the manifest from the frontmatter of each file. Do not summarize or edit page text.

## Done

Report the destination path and the file count. Then tell the user the next step is their own review, and that indexing is a separate manual command: `python3 skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py`.
