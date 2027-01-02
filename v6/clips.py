"""stick-figure contact sheet of mocap clips:  python3 v6/clips.py out.jpg clip[@t0[:t1]] ...   (one row per clip, 16 poses, seen from the front-right)"""
import os, sys
import cv2
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../v3"))
import bvh
rows = []
for a in sys.argv[2:]:
    clip, _, r = a.partition("@")
    D = bvh.load(clip)
    n = len(D["R"]); T = (n - 1) * D["dt"]
    t0, _, t1 = r.partition(":")
    t0 = float(t0 or 0); t1 = min(T - D["dt"], float(t1 or T))
    im = np.full((190, 16 * 118, 3), 255, np.uint8)
    for k, t in enumerate(np.linspace(t0, t1, 16)):
        i = int(np.clip(1 + t / D["dt"], 1, n - 1))
        P = np.array(bvh.fk(D, i)); J0 = np.array(bvh.fk(D, 1))
        h = J0[:, 2].max() - J0[:, 2].min()
        fl = min(np.array(bvh.fk(D, j))[:, 2].min() for j in range(1, n, max(1, n // 40)))
        q = P - [P[0, 0], P[0, 1], fl]
        c, s = np.cos(0.6), np.sin(0.6)
        x, z = q[:, 0] * c - q[:, 1] * s, q[:, 2]
        X = (k * 118 + 59 + x / h * 120).astype(int); Z = (172 - z / h * 120).astype(int)
        for j, p in enumerate(D["parent"]):
            if p >= 0:
                nm = D["names"][j]
                cv2.line(im, (X[j], Z[j]), (X[p], Z[p]), (40, 40, 220) if "Right" in nm else (200, 90, 20) if "Left" in nm else (30, 30, 30), 2, cv2.LINE_AA)
        cv2.putText(im, f"{t:.1f}", (k * 118 + 4, 186), 0, 0.4, (0, 0, 0), 1, cv2.LINE_AA)
    cv2.putText(im, f"{clip} {T:.1f}s", (4, 14), 0, 0.5, (0, 0, 200), 1, cv2.LINE_AA)
    rows.append(im)
cv2.imwrite(sys.argv[1], np.vstack(rows), [1, 85])
