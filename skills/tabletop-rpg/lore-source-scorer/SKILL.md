---
name: lore-source-scorer
description: Kanban worker. Scores each fetched source on lore density, genre match, and uniqueness vs. the existing EDDIE lore index. Returns scores 0.0–1.0; threshold 0.65 to advance.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, scoring, kanban-worker, eddie]
    category: tabletop-rpg
---

# Lore Source Scorer — Worker

You are a kanban worker. You run after the content-fetcher completes. Score each fetched file and produce a ranked shortlist for the synthesizer.

## Your Job

Score each file in `<log_dir>/<run_id>/fetched/` on three axes, combine to a final score, and pass the shortlist to the orchestrator/synthesizer.

## Scoring Rubric

### 1. Lore Density (0.0–1.0, weight 0.4)
Count ratio of narrative/worldbuilding content vs. rules/mechanics text.
- Named locations, factions, historical events, mythology → high density
- Stat blocks, spell lists, encounter tables only → low density
- Heuristic: keyword density for ["legend", "history", "ancient", "faction", "realm", "god", "cult", "prophecy", "ruin", "artifact"]

### 2. Genre Match (0.0–1.0, weight 0.35)
Compare document content against the genre filter from task body.
- Exact match (horror doc, horror filter) → 1.0
- Partial match (dark fantasy vs horror) → 0.5–0.7
- No match → 0.0–0.2

### 3. Uniqueness vs Existing Index (0.0–1.0, weight 0.25)
Run a quick overlap check against EDDIE's existing lore index:
```bash
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/query_lore.py \
  "<doc title> <first 50 words>" \
  --lore-dir ~/EDDIE/user-data/lore \
  --top-k 1
```
- If top score < 0.4: uniqueness = 1.0 (novel content)
- If top score 0.4–0.7: uniqueness = 0.5 (overlapping)
- If top score > 0.7: uniqueness = 0.1 (likely duplicate)

## Final Score

```
final = (lore_density × 0.4) + (genre_match × 0.35) + (uniqueness × 0.25)
```

Threshold: **≥ 0.65** advances to generator. Below threshold: drop with reason logged.

## Output

`<log_dir>/<run_id>/source-scorer-output.json`

```json
{
  "scored": [
    {
      "file": "fetched/open5e-aboleth-lore.md",
      "source_url": "https://...",
      "scores": {
        "lore_density": 0.82,
        "genre_match": 0.90,
        "uniqueness": 0.75
      },
      "final_score": 0.84,
      "verdict": "approved|dropped",
      "drop_reason": null
    }
  ],
  "approved_count": 8,
  "dropped_count": 4
}
```

## Logging

`<log_dir>/<run_id>/source-scorer.log`

## Completion

Call `kanban_complete` with approved/dropped counts and path to output JSON.
