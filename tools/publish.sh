#!/usr/bin/env bash
# Builds the place with Rojo and uploads it to Roblox through Open Cloud (no Studio needed).
# Usage: UNIVERSE_ID=... PLACE_ID=... tools/publish.sh [Saved|Published]
# The API key goes in the x-api-key header. In the Claude cloud session the network proxy
# injects the saved key, so the value below is only a placeholder; elsewhere set ROBLOX_API_KEY.
set -euo pipefail
cd "$(dirname "$0")/.."
UNIVERSE_ID="${UNIVERSE_ID:-10792044032}"
PLACE_ID="${PLACE_ID:-99568551777247}"
VERSION_TYPE="${1:-Published}"
ROJO="${ROJO:-rojo}"
mkdir -p build
"$ROJO" build -o build/CleanTheRobot.rbxlx
curl -sS --fail-with-body -X POST \
  "https://apis.roblox.com/universes/v1/${UNIVERSE_ID}/places/${PLACE_ID}/versions?versionType=${VERSION_TYPE}" \
  -H "x-api-key: ${ROBLOX_API_KEY:-placeholder}" \
  -H "Content-Type: application/xml" \
  --data-binary @build/CleanTheRobot.rbxlx
echo
