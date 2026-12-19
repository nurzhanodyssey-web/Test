#!/bin/bash
# Final-quality render of shots A..B, each encoded to a clip right away (frames then deleted).
cd "$(dirname "$0")/.."
for n in $(seq $1 $2); do
  [ -z "$FORCE" ] && [ -f renders/clips/$(printf %03d $n).mp4 ] && continue
  rm -f renders/shots/$(printf %03d $n).png  # a half-rendered animation folder is resumed, not wiped
  python3 blender/render.py $n > renders/log_$n.txt 2>&1 || { echo "shot $n FAILED"; continue; }
  rm -f renders/clips/$(printf %03d $n).mp4
  python3 tools/edit.py clip $n >/dev/null && rm -rf renders/shots/$(printf %03d $n)
  echo "shot $n done $(date +%T)"
done
