chmod +x ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py \
         ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py \
         ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/query_lore.py

# 1. Test session_loader.py scan & load
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py scan
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py load \
  --rules "rules.default.md" --campaign "the_holy_grail.md" --lore "shattered-reach.md" \
  --difficulty hard --creativity wild

# 2. Index and query sample lore via Ollama (requires: ollama pull nomic-embed-text)
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/ingest_lore.py
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/query_lore.py "What is the Salt-Curse?"

# 3. Validate skill frontmatter & paths
python3 ~/EDDIE/scripts/validate_skills.py