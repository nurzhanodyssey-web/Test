#!/bin/bash
# полный рендер: куски по 24 кадра, 4 процесса по 1 потоку; готовые кадры пропускаются. ./runall.sh [имена планов]
cd "$(dirname "$0")"; export W=720 H=1280 SPP=3 TH=1
python3 - "$@" <<'PY' | xargs -P4 -L1 env >> log_run.txt 2>&1
import sys; from meta import *
order=[n for n in (sys.argv[1:] or [m[0] for m in M][1:]+['roul']) if n not in D2 and n not in VIRT]
for n in order:
    N=len(todo(n))
    for f in range(0,N,24): print(f'SPP={3 if n in("roul","goalie","last") else 2} python3 render.py run',n,f,min(N,f+24))
PY
echo ALLDONE >> log_run.txt
