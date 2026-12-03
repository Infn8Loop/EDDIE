#!/bin/bash

echo "---- Stopping Hermes Gateway ----"
hermes gateway stop

echo "---- Stopping Ollama models ----"
ollama stop qwen3.5:4b
ollama stop nomic-embed-text

echo "---- Restarting Ollama ----"
sudo systemctl daemon-reload
sudo systemctl restart ollama

echo "---- Setting Hermes to Default Profile ----"
hermes profile use default
echo "Writing EDDIE config to ~/.hermes/config.yaml"
cp config.yaml ~/.hermes/config.yaml
echo "---- Registering skills tap ----"
hermes skills tap add /home/remote/EDDIE/skills/tabletop-rpg/

echo "---- Enabling kanban tools ----"
hermes tools enable kanban

echo "----- Starting Hermes Orchestrator -----"
printf "Make sure to prompt it:\nBegin a lore harvest run using the lore-harvester-orchestrator skill.\n"
printf "Press [Enter] to continue..."
read -r _

ollama launch hermes
