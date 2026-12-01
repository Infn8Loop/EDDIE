# Changelog - EDDIE (Enlightened Dragons and Dungeon Intelligence Engine)

> Self-hosted Hermes Agent skill pack + Ollama model config for customizable Tabletop RPG dungeon master bots

---

## 2026-11-30 | Initial Release v1.0.0

### Core Features
- **Startup Session Configurator**: Choose rules file, campaign starter/save, and lore files directly from local folders before each adventure begins
- **Scalable Difficulty Levels** (`Easy`/`Normal`/`Hard`): Silently adjusts internal check thresholds (DCs 8/12/16), enemy tactics, damage scaling, resource scarcity - can be changed mid-session via `pause` command
- **Gamemaster Creativity Settings** (`Wild`/`Normal`/`Strict`): Controls enforcement of written mechanics vs cinematic "rule-of-cool" improvisation
- **Bring-Your-Own-Lore Local RAG**: Drop Markdown, TXT, or PDF worldbooks and pop-culture references into `/user-data/lore/` for local Ollama embedding queries
- **Genre & Literary Style Calibration**: Built-in prose/atmosphere guidance across 10 subgenres (High Fantasy, Sword & Sorcery, Grimdark, Gothic, Urban Fantasy, Cozy, Satirical, Mythic, New Weird, Dying Earth)
- **Deterministic State Management**: Python tools handle d20 math, HP/MP tracking, compass facing (N/S/E/W), vector lore search, and mobile-safe Discord ASCII maps (≤48 chars wide)

### Default Ruleset: D&D 5e-Lite
**Character Basics**:
- HP: Starting pool of 20 HP (or class-adjusted); reaching 0 triggers unconsciousness/death saves
- MP: Starting pool of 10 MP for spells, arcane abilities, combat maneuvers (1-3 MP per ability)
- Six Core Abilities: STR/DEX/CON/INT/WIS/CHA with modifiers (-1 to +4, default +2 in specialty, +1 secondary, 0 other)
- Signature Skill & Starting Artifact

**Core Action Resolution (d20 Check)**:
- Internal DCs (never exposed to players): Routine DC 8, Moderate DC 12, Hard DC 16, Heroic DC 20
- Difficulty Dial Adjustments: Easy (-2 to -3 effective DC), Normal (baseline), Hard (+2 to +3 effective DC)
- Outcome Tiers: Natural 20 (Critical Success), Beats DC by 5+/meets cleanly (Clear Success), Within 1-3 points (Partial Success with complication), 4+ below DC (Failure), Natural 1 (Critical Failure)
- Advantage/Disadvantage: Roll 2d20 for positioning/teamwork (Advantage) or blinded/injured states (Disadvantage)

**Combat & Exploration**:
- Compass Facing tracked every turn; ambushes from behind impose Disadvantage
- Initiative: 1d20 + DEX
- Attack: 1d20 + attack modifier vs AC 10-18; damage scales by difficulty (1d4 Easy, 1d6+2 Normal, 1d8+3 Hard)
- Short Rest (1h): 1d8 + CON HP, 3 MP
- Long Rest (8h): Full HP/MP recovery

### Tech Stack
- **Engine**: Hermes Agent skill framework
- **LLM Provider**: Ollama (default: `qwen3.5:4b`, ~3.3GB)
- **Python Tools**: Deterministic state engine, dice roll calculator, vector searcher
- **Output Format**: TTS-friendly plain text + ASCII maps for mobile Discord compatibility

### Prerequisites
1. Ollama installed and running at `http://localhost:11434`
2. Hermes Agent installed on local machine
3. Python 3.10+ with dependencies from `requirements.txt`
4. Personal Discord Bot configured (Message Content + Server Members Intents)

### Directory Structure
```
/home/remote/EDDIE/
├── skills/                  # Installed skill modules
│   ├── tabletop-rpg/       # Core TTRPG skills
│   │   ├── ttrpg-state-engine/  # World state management
│   │   └── ttrpg-dungeon-master/  # Narration engine
│   ├── .gitkeep            # Placeholder directories
├── campaigns/              # Adventure seeds/saves
│   ├── the_holy_grail.md
│   └── sunken-reliquary.md
├── user-data/              # External mount (NOT in repo)
│   ├── rules/             # Custom rules files
│   ├── campaigns/         # Personal archives
│   └── lore/              # PDF/TXT/MD for local RAG
├── scripts/                # Validation helpers
├── README.md               # Full feature documentation
├── default-rules.md        # D&D 5e-Lite baseline rules
└── config.example.yaml     # Hermes + Ollama configuration template
```

### Installation & Setup
```bash
git clone https://github.com/your-username/EDDIE.git
cd EDDIE
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Mount user-data directory as configured in ~/.hermes/config.yaml
# Start Hermes Agent with EDDIE skills loaded
```

---

## Development Notes
- **Skill Architecture**: Nested skill structure allows modular expansion (state engine separate from DM engine)
- **External Data Mount**: User data persists outside git repository via `/home/remote/EDDIE/user-data/` directory
- **Mobile Optimization**: ASCII maps capped at 48 characters to prevent Discord mobile wrapping
- **Deterministic Rollers**: Python tools ensure consistent dice outcomes for replayability

---

*This changelog documents the initial stable release. Future updates will include skill improvements, new campaign templates, and expanded lore capabilities.*
