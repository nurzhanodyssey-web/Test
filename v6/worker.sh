#!/bin/bash
# renders the scenes listed in renders6/queue.txt ("<scene> <pass>", one per line), frame by frame; several workers may run side by side
cd "$(dirname "$0")/.." || exit 1
export PCT=100 W=1280 SPP=${SPP:-4} DNP=FAST THR=2
mkdir -p renders6/log; w=$1
while true; do
  did=0
  while read -r s p rest; do
    [ -z "$s" ] && continue
    k="renders6/log/$s.$p.done"; [ -e "$k" ] && continue
    did=1
    nice -n 10 python3 -u v6/r7.py "$s" run "$p" $rest 2>&1 | grep --line-buffered -aE "^[a-z0-9]+ [0-9]+ [0-9]|built|Error|Trace|line |done" | grep --line-buffered -v WARN >> "renders6/log/w$w.txt"
    touch "$k"
  done < renders6/queue.txt
  [ -e renders6/STOP ] && exit 0
  [ $did = 0 ] && sleep 20
done
