#!/bin/bash
# полный рендер: очередь кусков по 24 кадра, 4 процесса по 1 потоку; готовые кадры пропускаются
cd "$(dirname "$0")"; export W=720 H=1280 SPP=3 TH=1
python3 - "$@" <<'PY' | xargs -P4 -L1 python3 render.py run >> log_run.txt 2>&1
import sys; from meta import *
order=[m[0] for m in M]; order=sys.argv[1:] or order[1:]+['roul']
for n in order:
    a,b=frames(n); N=b-a
    for f in range(0,N,24): print(n,f,min(N,f+24))
PY
echo ALLDONE >> log_run.txt
