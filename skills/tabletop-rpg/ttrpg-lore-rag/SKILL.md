---
name: ttrpg-lore-rag
description: Loads rules, campaigns, and local vector lore sessions.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, rag, ollama, campaign-loader]
    category: tabletop-rpg
    config:
      - key: ttrpg.rules_dir
        default: "~/EDDIE/user-data/rules"
        description: "Directory containing custom TTRPG rules files."
      - key: ttrpg.campaigns_dir
        default: "~/EDDIE/user-data/campaigns"
        description: "Directory containing campaign starters and session saves."
      - key: ttrpg.lore_dir
        default: "~/EDDIE/user-data/lore"
        description: "Directory containing world lore Markdown, text, or PDF files."
---

# TTRPG Session Loader & Local Lore RAG

Use this skill at campaign startup to present available rulesets, campaigns, and lore archives, and during gameplay to retrieve grounded world facts from user-supplied lore files via local Ollama embeddings.

## Available Scripts

- **Session Scanner & Loader:** `${HERMES_SKILL_DIR}/scripts/session_loader.py`
- **Lore Vector Indexer:** `${HERMES_SKILL_DIR}/scripts/ingest_lore.py`
- **Lore Vector Search:** `${HERMES_SKILL_DIR}/scripts/query_lore.py`

## Workflow

1. **Scan Available Files at Startup:**
   - Run `python3 ${HERMES_SKILL_DIR}/scripts/session_loader.py scan` (passing `--rules-dir`, `--campaigns-dir`, and `--lore-dir` if configured) to discover all rulesets, campaign starters/saves, and lore files.
   - Present the numbered options alongside **Difficulty Level** (`Easy`, `Normal`, `Hard`) and **Gamemaster Creativity** (`Wild`, `Normal`, `Strict`).
2. **Load Selected Session Files:**
   - Once the player selects their options, run:
     `python3 ${HERMES_SKILL_DIR}/scripts/session_loader.py load --rules <choice> --campaign <choice> --lore <choices> --difficulty <level> --creativity <mode>`
   - If any selected lore file reports `"mode": "vector_rag"`, ensure its chunks are indexed by running:
     `${HERMES_SKILL_DIR}/scripts/ingest_lore.py --files <selected_lore_files>`
   - **Pitfall:** Some lore files use non-UTF-8 encodings (Windows-1252, cp65001, latin-1). The ingest script tries `utf-8`, `utf-8-sig`, `cp65001`, then `latin-1` before failing. Files that fail UTF-8 scan may still be readable with these encodings.
3. **Query Lore Dynamically During Play:**
   - Whenever factions, locations, historical events, magic/tech rules, or named figures enter a scene, query the active lore files before improvising:
     `python3 ${HERMES_SKILL_DIR}/scripts/query_lore.py "<specific lookup query>" --files <active_lore_files> --top-k 4`
   - Blend retrieved facts naturally into narration without quoting raw chunk headers or metadata.
