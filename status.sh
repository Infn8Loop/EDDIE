#!/bin/bash
echo "getting Ollama status"
echo "running Ollama ps"
ollama ps
echo "getting nvidia GPU status"
echo "running nvidia-smi"
nvidia-smi
echo "getting top 5 CPU tasks"
echo "running ps -eo pid,ppid,cmd,%mem,%cpu --sort=-%cpu | head -n 6"
ps -eo pid,ppid,cmd,%mem,%cpu --sort=-%cpu | head -n 6

