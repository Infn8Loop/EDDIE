#!/bin/bash
echo "---- Restarting Ollama ----"
echo "Running: sudo systemctl daemon-reload"
sudo systemctl daemon-reload
echo "Running: sudo systemctl restart ollama"
sudo systemctl restart ollama
echo "----- Restarting Hermes -----"
printf "Press [Enter] to continue..."
read -r _
/home/remote/.local/bin/hermes
