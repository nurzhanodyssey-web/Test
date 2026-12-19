#!/bin/bash
# worker.sh START END TAG — рендерит кадры [START,END) кусками в parts/TAG_xxxx.mp4
cd "$(dirname "$0")"; mkdir -p parts
S=$1; E=$2; T=$3
while [ $S -lt $E ]; do
  OUT=$(printf "parts/%s_%04d.mp4" $T $S)
  R=$(node render3d.js $S $E $OUT 600 ep.html 2>/dev/null | grep DONE)
  N=$(echo $R | awk '{print $3}'); [ -z "$N" ] && { echo "FAIL $S"; exit 1; }
  echo "$T $S-$N"; S=$N
done
echo "$T ALLDONE"
