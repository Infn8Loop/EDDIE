chmod +x ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/roll_dice.py \
         ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py

# 1. Test dice roller
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/roll_dice.py "1d20+4" --advantage

# 2. Initialize a 3-player party in /tmp/eddie-state-test
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py \
  --campaign-dir /tmp/eddie-state-test init \
  --difficulty hard --creativity wild \
  --location "Drowned Causeway" --facing N \
  --players-json '[
    {"player_id": "u_alice", "name": "Kael", "hp": 22, "max_hp": 22, "special_skill": "Shield Wall"},
    {"player_id": "u_bob", "name": "Lyra", "hp": 18, "max_hp": 18, "special_skill": "Shadowstep"},
    {"player_id": "u_carol", "name": "Vesper", "hp": 16, "max_hp": 16, "special_skill": "Runic Ward"}
  ]'

# 3. Record action #1 (Alice for Kael) -> ready_to_advance: false, missing: ["Lyra", "Vesper"]
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py \
  --campaign-dir /tmp/eddie-state-test record-action \
  --player "Kael" --by "u_alice" --action "Raise shield and wade toward the iron portcullis."

# 4. Record action #2 (Bob for Lyra) -> ready_to_advance: false, missing: ["Vesper"]
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py \
  --campaign-dir /tmp/eddie-state-test record-action \
  --player "Lyra" --by "u_bob" --action "Search the wet stonework around the archway for traps."

# 5. Record action #3 (e.g., party leader Alice or Carol for Vesper) -> ready_to_advance: true
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py \
  --campaign-dir /tmp/eddie-state-test record-action \
  --player "Vesper" --by "u_carol" --action "Whisper a ward over the lantern light to pierce the mist."

# 6. Advance round -> returns all 3 actions, clears queue, increments round_number to 2
python3 ~/EDDIE/skills/tabletop-rpg/ttrpg-state-engine/scripts/state_manager.py \
  --campaign-dir /tmp/eddie-state-test advance-round