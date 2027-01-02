#!/bin/bash
# waits for finished scenes: safety copy + graded 1080p clip for each of them
cd "$(dirname "$0")/.." || exit 1
mkdir -p renders6/c
while [ ! -e renders6/STOP ]; do
  for k in renders6/log/*.done; do
    s=$(basename "$k" .done); s=${s%%.*}
    [ -e "renders6/c/$s.mkv" ] && [ "renders6/c/$s.mkv" -nt "$k" ] && continue
    pgrep -f "r7.py $s run" > /dev/null && continue                            # the other worker still has a frame of it in hand
    v6/keep.sh
    nice -n 15 python3 v6/cut7.py clip "$s" 2>&1 | tail -3
  done
  sleep 30
done
