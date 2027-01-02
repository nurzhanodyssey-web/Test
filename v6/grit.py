"""Finds leftover render noise (dense salt and pepper inside fast moving things) in finished frames:  python3 v6/grit.py b1 d2 ...
Edges give a strong but thin answer of the noise filter, grit a dense one: so the local median of the answer is looked at."""
import os
import sys

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = np.array([[1, -2, 1], [-2, 4, -2], [1, -2, 1]], np.float32) / 6


def gritmap(x, win=11):
    """0..255 map of dense noise of an 8-bit picture"""
    g = cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).astype(np.float32)
    n = np.clip(np.abs(cv2.filter2D(g, cv2.CV_32F, K)) * 4, 0, 255).astype(np.uint8)
    return cv2.medianBlur(n, win).astype(np.float32) / 4


def score(x, th=3.0):
    """-> share of the picture with grit in per mille, loudest spot"""
    m = gritmap(x)
    return float((m > th).mean() * 1000), float(m.max())


if __name__ == "__main__":
    for s in sys.argv[1:]:
        d = f"{R}/renders6/g/{s}"
        q = []
        for f in sorted(os.listdir(d)):
            if f.endswith(".png") and f[:4].isdigit() and os.path.getsize(f"{d}/{f}") > 1000:
                a, b = score(cv2.imread(f"{d}/{f}"))
                q.append((a, b, int(f[:4])))
        q.sort(reverse=True)
        print(s, len(q), "frames; worst (frame: per mille, peak):", "  ".join(f"{f}: {a:.1f}, {b:.0f}" for a, b, f in q[:24]))
