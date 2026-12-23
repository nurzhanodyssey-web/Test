"""Subtitles for video 3 -> renders3/final.srt (max. two lines of 42 characters, times taken from the spoken words)"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import re

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
TL = json.load(open(f"{R}/{PROJ}/timeline.json"))


def ts(x):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


W = [(w, a + s["f0"] / 24, b + s["f0"] / 24) for s in TL for w, a, b in s["words"]]
C, cur = [], []
for i, w in enumerate(W):
    if cur:
        n = len(" ".join(x[0] for x in cur)) + 1 + len(w[0])
        gap = w[1] - cur[-1][2]
        if n > 64 or gap > 0.9 or (re.search(r'[.!?]["”’\']?$', cur[-1][0]) and (n > 26 or gap > 0.45)) or (re.search(r"[,:;]$", cur[-1][0]) and n > 46):
            C.append(cur)
            cur = []
    cur.append(w)
C.append(cur)


def lines(t):
    if len(t) <= 42:
        return t
    ws = t.split()
    k = min(range(1, len(ws)), key=lambda q: abs(len(" ".join(ws[:q])) - len(" ".join(ws[q:]))))
    return " ".join(ws[:k]) + "\n" + " ".join(ws[k:])


out = f"{R}/{REN}/final.srt"
with open(out, "w") as f:
    for i, c in enumerate(C, 1):
        a, b = c[0][1], c[-1][2] + 0.25
        if i < len(C):
            b = min(b, C[i][0][1] - 0.02) if C[i][0][1] - b > -0.27 else b
        b = max(b, a + 0.7)
        if i < len(C):
            b = min(b, C[i][0][1] - 0.02)
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{lines(' '.join(x[0] for x in c))}\n\n")
print(out, len(C), "captions; longest line", max(len(x) for c in C for x in lines(" ".join(y[0] for y in c)).split("\n")))
