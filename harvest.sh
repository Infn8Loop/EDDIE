#!/bin/bash
hermes gateway start   # in one terminal, leave it running
echo "Begin a lore harvest run using the lore-harvester-orchestrator skill."
hermes -p lore-harvester-orchestrator   # in another
