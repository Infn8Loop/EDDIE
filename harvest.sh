#!/bin/bash

echo "---- Stopping Hermes Gateway ----"
hermes gateway stop

echo "---- Stopping Ollama models ----"
ollama stop mistral-nemo:12b
ollama stop nomic-embed-text

echo "---- Restarting Ollama ----"
sudo systemctl daemon-reload
sudo systemctl restart ollama

echo "---- Registering skills tap ----"
hermes skills tap add /home/remote/EDDIE/skills/tabletop-rpg/

echo "---- Enabling kanban tools ----"
hermes -p lore-harvester-orchestrator tools enable kanban

echo "----- Starting Hermes Orchestrator -----"
printf "Make sure to prompt it:\nBegin a lore harvest run using the lore-harvester-orchestrator skill.\n"
printf "Press [Enter] to continue..."
read -r _
/home/remote/.local/bin/hermes -p lore-harvester-orchestrator
