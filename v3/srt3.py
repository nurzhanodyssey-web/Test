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
SENT, cur = [], []
for i, w in enumerate(W):                                                  # sentences (or pieces between long pauses)
    if cur and (w[1] - cur[-1][2] > 0.9 or re.search(r'[.!?]["”’\']?$', cur[-1][0])):
        SENT.append(cur)
        cur = []
    cur.append(w)
SENT.append(cur)
txt = lambda c: " ".join(x[0] for x in c)  # noqa: E731


def fits(t):
    return max(map(len, lines(t).split("\n"))) <= 42


def split(S_):
    """best cuts of one sentence: full captions, at commas and pauses, no single words left over"""
    n = len(S_)
    best = [(0.0, -1)] + [(1e9, -1)] * n
    for e in range(1, n + 1):
        for a in range(e):
            t = txt(S_[a:e])
            if len(t) > 84 or not fits(t):
                continue
            c = best[a][0] + 1.0 + ((max(0, 40 - len(t)) / 20) ** 2 if n > e or a else 0)
            if e < n:
                c += 0 if re.search(r"[,:;]$", S_[e - 1][0]) else 0.9 - min(0.6, 2 * max(0, S_[e][1] - S_[e - 1][2]))
            if c < best[e][0]:
                best[e] = (c, a)
    o, e = [], n
    while e > 0:
        o.append(S_[best[e][1]:e])
        e = best[e][1]
    return o[::-1]


def lines(t):
    if len(t) <= 42:
        return t
    ws = t.split()
    k = min(range(1, len(ws)), key=lambda q: abs(len(" ".join(ws[:q])) - len(" ".join(ws[q:]))))
    return " ".join(ws[:k]) + "\n" + " ".join(ws[k:])


C = []
for S_ in SENT:
    for c in split(S_):
        # short sentences right after each other share a caption
        if C and len(txt(C[-1])) + len(txt(c)) < 60 and c[0][1] - C[-1][-1][2] < 0.45 and len(txt(c)) < 26 and re.search(r'[.!?]["”’\']?$', C[-1][-1][0]):
            C[-1] = C[-1] + c
        else:
            C.append(c)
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
