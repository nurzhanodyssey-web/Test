"""python3 v3/strip.py out.jpg id id ...  -> one row of 8 frames per finished clip (3D clips with their overlays)"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ov3  # noqa: E402

SH = {s["id"]: s for s in json.load(open(f"{R}/{PROJ}/timeline.json"))}
K, TW, TH = 8, 300, 169
rows = []
for sid in sys.argv[2:]:
    p = f"{R}/{REN}/b/{sid}.mp4"
    d3 = os.path.exists(p)
    if not d3:
        p = f"{R}/{REN}/d/{sid}.mp4"
    if not os.path.exists(p):
        continue
    trk = json.load(open(p[:-3] + "json")) if d3 and os.path.exists(p[:-3] + "json") else {}
    n = SH[sid]["n"]
    F = [max(1, round(1 + (n - 1) * (i + 0.35) / K)) for i in range(K)]
    c, row, f = cv2.VideoCapture(p), [], 0
    while f < max(F):
        ok = c.grab()
        f += 1
        if not ok:
            break
        if f in F:
            im = c.retrieve()[1][:, :, ::-1]
            if d3:
                im = ov3.draw(sid, im, f, SH[sid], trk)
            im = cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy()
            cv2.putText(im, f"{sid} {f}" if not row else str(f), (4, 13), 0, 0.42, (255, 0, 255), 1, cv2.LINE_AA)
            row.append(im)
    while len(row) < K:
        row.append(np.zeros((TH, TW, 3), np.uint8))
    rows.append(np.hstack(row))
cv2.imwrite(sys.argv[1], np.vstack(rows), [1, 86])
