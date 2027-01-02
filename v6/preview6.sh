#!/bin/bash
# small rough frames (every 2nd) to check the motion before the long render -> renders6/pv
cd "$(dirname "$0")/.." || exit 1
export PCT=30 SPP=2 THR=2 OUT=pv
mkdir -p renders6/log; rm -rf renders6/pv
go() { python3 -u v6/r6.py "$@" 2>&1 | grep --line-buffered -aE "^[0-9]+ [0-9]|built|Error|Trace|line " ; }
( go s1 run 1 300 2 ) > renders6/log/pa.txt &
( go s2 run 1 150 2; go s3 run 1 122 2; go s1 run 299 1 -2 ) > renders6/log/pb.txt &
wait
