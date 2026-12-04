#!/bin/bash

echo "--- backing up the current previou hermes config to config.yaml.current.bak"
cp ~/.hermes/config.yaml config.yaml.current.bak

echo "---- Stopping Hermes Gateway ----"
hermes gateway stop

#commenting this out for now... shouldn't be needed. 
# echo "---- Stopping Ollama models ----"
# ollama stop
# ollama stop nomic-embed-text

echo "---- Restarting Ollama ----"
# sudo systemctl daemon-reload # uncomment this if you need to reload ollama systemd config
sudo systemctl restart ollama

# shouldn't need to do this, but just in case.
echo "---- Setting Hermes to Default Profile ----"
hermes profile use default

# uncomment this when you need to load a known-good configuration 
# at some point, update this to use a newer config. 
# echo "Writing EDDIE config to ~/.hermes/config.yaml"
# cp config.yaml ~/.hermes/config.yaml

# echo "---- Registering skills tap ----" # this should also already be setup, not needed
# hermes skills tap add /home/remote/EDDIE/skills/tabletop-rpg/


# echo "---- Enabling kanban tools ----" # this should already be enabled
# hermes tools enable kanban

echo "----- Starting Hermes Gateway -----"
printf "Press [Enter] to continue..."
read -r _
hermes gateway restart
echo "--- Starting Hermes Dashboard -----"
printf "Press [Enter] to continue..."
reat -r _
hermes dashboard

# commenting this out for now just using the gateway
# ollama launch hermes
