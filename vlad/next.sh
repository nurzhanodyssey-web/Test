#!/bin/bash
cd "$(dirname "$0")"; mkdir -p parts; [ -f parts/next ] || echo 0 > parts/next
S=$(cat parts/next); [ "$S" -ge 2335 ] && { echo ALLDONE; exit 0; }
OUT=$(printf "parts/p%04d.mp4" $S)
R=$(node render3d.js $S 2335 $OUT ${1:-275} | grep DONE); echo $R
E=$(echo $R | awk '{print $3}'); echo $E > parts/next
