#!/bin/bash
# render the in-between frames of the stretches in <project>/parts.json in full:  VID=5 v3/parts3.sh id ...
cd "$(dirname "$0")/.."
for i in "$@"; do
  if python3 v3/r3.py "${i}__p" > "renders$VID/log_${i}__p.txt" 2>&1; then echo "$(date +%T) $i parts ok"; else echo "$(date +%T) $i parts FAILED"; fi
done
echo "parts done"
