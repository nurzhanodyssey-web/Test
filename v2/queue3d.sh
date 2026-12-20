#!/bin/bash
# Render every 3D shot that has a scene and no clip yet, in timeline order; loops until none left.
cd "$(dirname "$0")/.."
while true; do
  did=0
  for sid in $(python3 -c "import json;print(' '.join(s['id'] for s in json.load(open('project2/timeline.json')) if s['kind']=='B'))"); do
    [ -f renders2/b/$sid.mp4 ] && continue
    [ -f renders2/skip_$sid ] && continue
    grep -q "\"$sid\"" v2/scenes/s_*.py 2>/dev/null || continue
    echo "start $sid $(date +%T)"
    python3 v2/r3d.py $sid > renders2/log_$sid.txt 2>&1 && echo "ok $sid $(date +%T)" || { echo "FAIL $sid"; touch renders2/skip_$sid; }
    did=1
  done
  [ $did = 0 ] && { [ -f renders2/STOP ] && exit 0; sleep 60; }
done
