# Install dependencies for the active Python environment (or activate your venv first)
python3 -m pip install --break-system-packages -r /home/remote/EDDIE/requirements.txt

# Verify session_loader.py compiles and scans cleanly
python3 -m py_compile /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py
python3 /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-lore-rag/scripts/session_loader.py scan

# Re-run skill validator
python3 /home/remote/EDDIE/scripts/validate_skills.py