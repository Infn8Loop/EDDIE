chmod +x ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/render_map.py

python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/render_map.py --json '{
  "title": "Flooded Narthex",
  "width": 12,
  "height": 8,
  "facing": "N",
  "player_pos": {"x": 5, "y": 6},
  "doors": [{"x": 5, "y": 7, "locked": false}, {"x": 11, "y": 3, "locked": true}],
  "entities": [{"x": 3, "y": 2, "type": "npc", "symbol": "M"}],
  "legend": {"@": "Party", "M": "Maren", "+": "Gate", "L": "Vault"}
}'

python3 ~/EDDIE/scripts/validate_skills.py