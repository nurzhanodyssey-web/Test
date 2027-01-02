#!/bin/bash
# test stills:  v6/st6.sh <scene> <name> f f f ...   -> renders6/sheets/<name>.jpg   (PCT, SPP; frames split over two programs)
cd "$(dirname "$0")/.." || exit 1
export PCT=${PCT:-45} SPP=${SPP:-4} THR=${THR:-2}
s=$1; n=$2; shift 2; mkdir -p renders6/sheets
a=(); b=(); i=0; for f in "$@"; do if [ $((i % 2)) = 0 ]; then a+=("$f"); else b+=("$f"); fi; i=$((i+1)); done
go() { o=$1; shift; timeout ${TMO:-280} python3 v6/r7.py "$s" still "$o" "$@" 2>&1 | grep -aE "^[0-9]+ [0-9]|built|Error|Trace|line |File" | grep -v frozen | tail -12; }
go renders6/sheets/$n.a.jpg "${a[@]}" & [ ${#b[@]} -gt 0 ] && go renders6/sheets/$n.b.jpg "${b[@]}" & wait
python3 - $n ${#a[@]} ${#b[@]} "$@" <<'P'
import sys, cv2, numpy as np
n, na, nb = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
def cut(p, k):
    im = cv2.imread(p); c = 2 if k < 5 else 3; r = -(-k // c); h, w = im.shape[0] // r, im.shape[1] // c
    return [im[i // c * h:(i // c + 1) * h, i % c * w:(i % c + 1) * w] for i in range(k)]
A, B = cut(f"renders6/sheets/{n}.a.jpg", na), cut(f"renders6/sheets/{n}.b.jpg", nb) if nb else []
C = [x for i in range(na) for x in (A[i], *( [B[i]] if i < nb else []))]
c = 3
while len(C) % c: C.append(np.zeros_like(C[0]))
cv2.imwrite(f"renders6/sheets/{n}.jpg", np.vstack([np.hstack(C[i:i + c]) for i in range(0, len(C), c)]), [1, 88])
P
rm -f renders6/sheets/$n.a.jpg renders6/sheets/$n.b.jpg
