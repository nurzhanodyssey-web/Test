#!/bin/bash
# renders the three parts with two programs of two threads each; frames are claimed, so it can be started again after a stop
cd "$(dirname "$0")/.." || exit 1
export W=${W:-1280} PCT=100 THR=2
mkdir -p renders6/log
find renders6/f -size 0 -delete 2>/dev/null
go() { python3 -u v6/r6.py "$@" 2>&1 | grep --line-buffered -aE "^[0-9]+ [0-9]|built|Error:|Trace|line " ; }
( SPP=14 DNP=ACCURATE go s1 run 84 121; SPP=6 DNP=ACCURATE go s1 run 1 300 ) > renders6/log/a.txt &
( SPP=8 DNP=FAST go s2 run 1 150; SPP=6 DNP=ACCURATE go s3 run 1 120; SPP=6 DNP=ACCURATE go s1 run 300 1 -1 ) > renders6/log/b.txt &
wait
