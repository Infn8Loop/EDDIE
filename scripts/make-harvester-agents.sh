for profile in \
  lore-harvester-orchestrator \
  lore-link-farmer \
  lore-license-checker \
  lore-content-fetcher \
  lore-source-scorer \
  lore-lore-generator \
  lore-validator \
  lore-log-supervisor \
  lore-refinement-agent; do
  mkdir -p ~/.hermes/profiles/$profile
  cat > ~/.hermes/profiles/$profile/config.yaml <<'EOF'
agent:
  model: "mistral-nemo:12b"
EOF
done
for profile in \
  lore-harvester-orchestrator lore-link-farmer lore-license-checker \
  lore-content-fetcher lore-source-scorer lore-lore-generator \
  lore-validator lore-log-supervisor lore-refinement-agent; do
  echo "--- $profile ---" && cat ~/.hermes/profiles/$profile/config.yaml
done
