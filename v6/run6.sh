#!/bin/bash
# renders the three parts with two programs of two threads each; frames are claimed, so it can be started again after a stop
cd "$(dirname "$0")/.." || exit 1
export W=${W:-1280} PCT=100 SPP=${SPP:-8} THR=2
find renders6/f -size 0 -delete 2>/dev/null
go() { python3 -u v6/r6.py "$@" 2>&1 | grep --line-buffered -aE "^[0-9]+ [0-9]|built|Error|Trace|line " ; }
( go s1 run 1 300 4; go s1 run 1 300 1 ) > renders6/log/a.txt &
( go s2 run 1 150 4; go s3 run 1 120 4; go s2 run 1 150 1; go s3 run 1 120 1; go s1 run 300 1 -1 ) > renders6/log/b.txt &
wait
