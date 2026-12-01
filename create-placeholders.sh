# Create placeholder literary-styles.md now so validate_skills.py checks the path before you generate the full 10-genre version
cat << 'EOF' > /home/remote/EDDIE/skills/tabletop-rpg/ttrpg-dungeon-master/references/literary-styles.md
# Fantasy Literary Styles & Tropes Guide

Load subgenre tone, pacing, and TTS-ready sample turns for the active campaign genre.
EOF

python3 /home/remote/EDDIE/scripts/validate_skills.py
