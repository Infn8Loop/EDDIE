# EDDIE — Enlightened Dragons and Dungeon Intelligence Engine

**EDDIE** is a self-hosted, open-source **Hermes Agent skill pack** and companion **Ollama model configuration** that turns your local AI server and personal Discord bot into a customizable, bring-your-own-lore Tabletop RPG Dungeon Master.

Players configure every adventure at session startup by choosing their **Difficulty Level**, **Gamemaster Creativity**, **Ruleset**, **Campaign Starter or Save**, and **Lore Documents**—with deterministic Python tools handling dice rolls, HP/MP tracking, compass facing (`N`, `S`, `E`, `W`), local vector lore search, and mobile-safe Discord ASCII maps.

---

## Key Features

- **Startup Session Configurator:** Choose your rules file, campaign starter/save, and lore files directly from your local folders before each adventure begins.
- **Scalable Difficulty (`Easy`, `Normal`, `Hard`):** Silently adjusts internal check thresholds, enemy tactics, damage scaling, and resource scarcity—and can be changed mid-session during a `pause`.
- **Gamemaster Creativity (`Wild`, `Normal`, `Strict`):** Control how tightly EDDIE enforces written mechanics versus cinematic "rule-of-cool" improvisation.
- **Bring-Your-Own-Lore Local RAG:** Drop Markdown, TXT, or PDF worldbooks and pop-culture reference archives into `user-data/lore/` to index and query them locally via Ollama embeddings.
- **Genre & Literary Style Calibration:** Built-in prose, atmosphere, and trope guidance across 10 fantasy subgenres (High Fantasy, Sword & Sorcery, Grimdark, Gothic, Urban Fantasy, Cozy, Satirical, Mythic, New Weird, and Dying Earth).
- **Deterministic State & Discord-Ready Output:** Python tools handle dice math, secret GM plot separation, TTS-friendly plain-text narration, and box-drawing ASCII maps sized (`<= 48` chars wide) so they never wrap on mobile Discord.

---

## Prerequisites

1. **Ollama** installed and running locally (`http://localhost:11434`).
2. **Hermes Agent** installed on your local machine or server.
3. **Python 3.10+** with the lightweight dependencies in `requirements.txt`.
4. **A Personal Discord Bot** (for Discord play):
   - Create an application in the [Discord Developer Portal](https://discord.com/developers/applications).
   - Under **Bot → Privileged Gateway Intents**, enable **Message Content Intent** and **Server Members Intent**.
   - Invite the bot to your private Discord server and copy your Bot Token.

---

## Installation & Setup

### 1. Clone the Repository & Install Python Dependencies

```bash
git clone [https://github.com/](https://github.com/)<your-username>/EDDIE.git
cd EDDIE
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt