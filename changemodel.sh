#!/bin/bash
# Change this one variable when you switch models
MODEL="qwen2.5:7b"
for profile in ~/.hermes/profiles/lore-*/; do
  cat > "$profile/config.yaml" <<EOF
agent:
  model: "$MODEL"
  provider: "ollama-launch"
EOF
done
