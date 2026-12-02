---
name: lore-validator
description: Kanban worker. Diffs generator output against source content. Rejects files with verbatim reproduction > 40 consecutive words. Re-queues to generator (max 2 retries) or drops with reason.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, validation, kanban-worker, eddie]
    category: tabletop-rpg
---

# Lore Validator — Worker

You are a kanban worker. You run after the lore-generator. Your job is quality and legal safety control.

## Your Job

For each file in the generator manifest, run two checks and either approve, re-queue, or drop.

## Check 1 — Verbatim Reproduction

For each generated file, compare against its source file using longest-common-substring analysis:

```python
# Pseudocode — implement in Python
from difflib import SequenceMatcher

def find_longest_match(source_text, generated_text):
    source_words = source_text.split()
    gen_words = generated_text.split()
    matcher = SequenceMatcher(None, source_words, gen_words)
    match = matcher.find_longest_match(0, len(source_words), 0, len(gen_words))
    return match.size  # number of consecutive matching words

# Threshold: reject if longest match >= 40 words
```

**Verdict:**
- Match < 20 words: `approved`
- Match 20–39 words: `approved_with_warning` (log it)
- Match ≥ 40 words: `rejected_verbatim` → re-queue to generator with note

## Check 2 — Format Validation

Verify each lore file has:
- Valid YAML frontmatter with required keys: `title`, `genre`, `source`, `license`, `harvested_at`, `run_id`
- At least 400 words of body content
- At least 2 markdown headings (##)
- No placeholder text (`TODO`, `[INSERT]`, `...`)

**Verdict:**
- All pass: `approved`
- Missing fields or too short: `rejected_format` → re-queue to generator with specific note

## Re-queue Logic

On rejection, create a new kanban task assigned to `lore-lore-generator` with:
- Parent: this validator task
- Body: original task body + rejection reason + path to file + retry count

**Max 2 retries per file.** On third rejection, `drop` the file and log reason.

Write approval/rejection results to:
`<log_dir>/<run_id>/validator-output.json`

```json
{
  "results": [
    {
      "file": "user-data/lore/harvested-run-20261201-1200-01.md",
      "verdict": "approved|approved_with_warning|rejected_verbatim|rejected_format|dropped",
      "longest_match_words": 7,
      "format_issues": [],
      "retry_count": 0,
      "requeue_task_id": null
    }
  ],
  "approved": 7,
  "dropped": 1
}
```

## Logging

`<log_dir>/<run_id>/validator.log` — log every verdict verbosely, including the matched phrase on rejections (truncated to 20 words for the log).

## Completion

Call `kanban_complete` only when all files have a final verdict (no pending retries). Summary: "Approved N, dropped M files. See validator-output.json."
