"""The drawn jokes: felt pens on paper, every line shivers a little.   python3 v6/draw6.py v1|h3 [still out.jpg f f ...]"""
import json
import math
import os
import random
import sys

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = {s["id"]: s for s in json.load(open(f"{R}/project6/timeline.json"))}
W, H, Q = 1920, 1080, 2                                                          # Q = drawn this much larger, then reduced
INK = (0.10, 0.09, 0.12)
RED, ORANGE, YEL, BLUE, GREEN = (0.90, 0.16, 0.17), (0.98, 0.62, 0.12), (1.0, 0.82, 0.22), (0.20, 0.52, 0.90), (0.38, 0.68, 0.28)
SKIN, PALE = (0.98, 0.79, 0.66), (0.80, 0.88, 0.84)
g0 = np.random.default_rng(5)


def _tex():
    n = g0.random((H * Q // 2, W * Q // 2)).astype(np.float32)
    k = np.zeros((61, 61), np.float32)
    for i in range(61):
        k[int(30 + (i - 30) * 0.62), i] = 1                                      # strokes of the pen run slanting
    h = cv2.filter2D(n, -1, k / k.sum())
    h = (h - h.mean()) / h.std()
    k2 = cv2.GaussianBlur(g0.random((H * Q // 2, W * Q // 2)).astype(np.float32), (0, 0), 1.2)
    k2 = (k2 - k2.mean()) / k2.std()
    big = cv2.resize(g0.random((9, 16)).astype(np.float32), (W * Q // 2, H * Q // 2), interpolation=cv2.INTER_CUBIC)
    up = lambda a: cv2.resize(a, (W * Q, H * Q), interpolation=cv2.INTER_LINEAR)   # noqa: E731
    return up(np.clip(h, -2.5, 2.5)), up(np.clip(k2, -2.5, 2.5)), up(big)


HATCH, GRAIN, BIG = _tex()


def paper(col=(0.975, 0.96, 0.92), k=0.012):
    return np.stack([np.clip(c * (1 + k * GRAIN + 0.03 * (BIG - 0.5)), 0, 1) for c in col[::-1]], -1).astype(np.float32)


def spl(P, closed=False, n=10):
    """smooth curve through the points"""
    P = np.asarray(P, float)
    m = len(P)
    if m < 3:
        u = np.linspace(0, 1, n * 2)[:, None]
        return P[0] * (1 - u) + P[-1] * u
    out = []
    for i in range(m if closed else m - 1):
        a, b, c, d = (P[(i + k) % m] if closed else P[min(m - 1, max(0, i + k))] for k in (-1, 0, 1, 2))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed:
        out.append(P[-1:])
    return np.concatenate(out)


def poly(P, closed=True, n=12):
    """straight sides, many points (so that the line can shiver)"""
    P = np.asarray(P, float)
    m = len(P)
    out = [P[i] + (P[(i + 1) % m] - P[i]) * np.linspace(0, 1, n, endpoint=False)[:, None] for i in range(m if closed else m - 1)]
    return np.concatenate(out + ([] if closed else [P[-1:]]))


def oval(x, y, rx, ry=None, rot=0, n=48, a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, n, endpoint=a1 - a0 < 360))
    X = np.stack([rx * np.cos(t), (ry or rx) * np.sin(t)], 1)
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return X @ np.array([[c, s], [-s, c]]) + (x, y)


class Sheet:
    def __init__(s, bg, boil=0):
        s.c = bg.copy()
        s.b, s.k, s.M = boil, 0, [np.eye(3)]

    def push(s, dx=0, dy=0, rot=0, sx=1.0, sy=None, at=(0, 0)):
        c, d = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        sy = sx if sy is None else sy
        A = np.array([[c * sx, -d * sy, at[0] + dx], [d * sx, c * sy, at[1] + dy], [0, 0, 1]]) @ np.array([[1, 0, -at[0]], [0, 1, -at[1]], [0, 0, 1]])
        s.M.append(s.M[-1] @ A)
        return s

    def pop(s):
        s.M.pop()

    def tr(s, P, amp=1.5):
        P = np.asarray(P, float)
        s.k += 1
        g = random.Random(s.k * 7919 + s.b * 104729)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        D = np.zeros_like(P)
        for f in (0.011, 0.027, 0.055):
            for a in (0, 1):
                D[:, a] += amp * (0.9 if f < 0.02 else 0.55) * np.sin(L * f + g.uniform(0, 6.28))
        P = P + D
        M = s.M[-1]
        return (np.c_[P, np.ones(len(P))] @ M.T)[:, :2] * Q

    def _roi(s, P, pad):
        x0, y0 = np.floor(P.min(0) - pad).astype(int)
        x1, y1 = np.ceil(P.max(0) + pad).astype(int)
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W * Q, x1), min(H * Q, y1)
        return (x0, y0, x1, y1) if x1 > x0 + 1 and y1 > y0 + 1 else None

    def fill(s, P, col, k=0.055, a=0.97, off=(3, 2), amp=1.5, holes=()):
        X = s.tr(P, amp) + np.array(off) * Q * 0.5
        r = s._roi(X, 4)
        if r is None:
            return
        x0, y0, x1, y1 = r
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        cv2.fillPoly(m, [np.round((X - (x0, y0)) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        for h in holes:
            cv2.fillPoly(m, [np.round((s.tr(h, amp) - (x0, y0)) * 16).astype(np.int32)], 0, cv2.LINE_AA, 4)
        h, gr = HATCH[y0:y1, x0:x1], GRAIN[y0:y1, x0:x1]
        al = (m.astype(np.float32) / 255) * np.clip(a + 0.05 * h, 0, 1)
        T = np.stack([c * (1 - k * h - 0.015 * gr) for c in col[::-1]], -1)
        d = s.c[y0:y1, x0:x1]
        d += (np.clip(T, 0, 1) - d) * al[..., None]

    def line(s, P, w=7, col=INK, amp=1.5, taper=False, closed=False):
        P = np.asarray(P, float)
        if closed:
            P = np.concatenate([P, P[:2]])
        X = s.tr(P, amp)
        sc = math.sqrt(abs(np.linalg.det(s.M[-1][:2, :2])))
        w = w * Q * sc
        r = s._roi(X, w + 4)
        if r is None:
            return
        x0, y0, x1, y1 = r
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        g = random.Random(s.k * 31 + s.b)
        ph = g.uniform(0, 6.28), g.uniform(0, 6.28)
        n = len(X)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(X, axis=0).T))])
        Y = X - (x0, y0)
        for i in range(n - 1):
            t = w * (1 + 0.16 * math.sin(L[i] * 0.017 + ph[0]) + 0.10 * math.sin(L[i] * 0.041 + ph[1]))
            if taper:
                t *= 0.35 + 0.65 * math.sin(math.pi * min(1, max(0, (i + 0.5) / (n - 1))))
            t = max(1.5, t)
            a, b = (tuple(int(round(v * 16)) for v in Y[j]) for j in (i, i + 1))
            cv2.line(m, a, b, 255, max(1, int(round(t))), cv2.LINE_AA, 4)
            cv2.circle(m, b, int(round(t / 2 * 16)), 255, -1, cv2.LINE_AA, 4)
        al = (m.astype(np.float32) / 255) * np.clip(0.95 + 0.045 * GRAIN[y0:y1, x0:x1], 0, 1)
        d = s.c[y0:y1, x0:x1]
        d += (np.array(col[::-1], np.float32) - d) * al[..., None]

    def shape(s, P, col, w=7, lc=INK, k=0.055, amp=1.5, **kw):
        s.fill(P, col, k, amp=amp, **kw)
        s.k -= 1
        s.line(P, w, lc, amp, closed=True)

    def text(s, t, x, y, size, col=INK, font="PermanentMarker", rot=0, mid=True):
        from PIL import Image, ImageDraw, ImageFont
        M = s.M[-1]
        sc = math.sqrt(abs(np.linalg.det(M[:2, :2])))
        f = ImageFont.truetype(f"{R}/assets/fonts/{font}.ttf", max(4, int(size * sc * Q)))
        b = f.getbbox(t)
        im = Image.new("L", (b[2] - b[0] + 40, b[3] - b[1] + 40), 0)
        ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), t, 255, f)
        a = np.array(im)
        g = random.Random(s.b * 13 + len(t))
        r0 = rot + math.degrees(math.atan2(M[1, 0], M[0, 0])) + g.uniform(-0.5, 0.5)
        h, w = a.shape
        D = int(math.hypot(h, w)) + 4
        A = cv2.getRotationMatrix2D((w / 2, h / 2), -r0, 1)
        A[:, 2] += (D / 2 - w / 2, D / 2 - h / 2)
        a = cv2.warpAffine(a, A, (D, D), flags=cv2.INTER_LINEAR)
        px, py = (M @ (x, y, 1))[:2] * Q
        px, py = int(px - D / 2 + g.uniform(-1, 1)), int(py - D / 2 + g.uniform(-1, 1))
        x0, y0, x1, y1 = max(0, px), max(0, py), min(W * Q, px + D), min(H * Q, py + D)
        if x1 <= x0 or y1 <= y0:
            return
        al = a[y0 - py:y1 - py, x0 - px:x1 - px].astype(np.float32) / 255 * np.clip(0.95 + 0.05 * GRAIN[y0:y1, x0:x1], 0, 1)
        d = s.c[y0:y1, x0:x1]
        d += (np.array(col[::-1], np.float32) - d) * al[..., None]

    def out(s):
        return cv2.resize(np.clip(s.c * 255, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA)


def ez(u, k="io"):
    u = min(1.0, max(0.0, u))
    if k == "out":
        return 1 - (1 - u) ** 3
    if k == "back":
        return 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2
    return u * u * (3 - 2 * u)


def star(x, y, r, rot=0):
    return poly([(x + (r if i % 2 == 0 else r * 0.45) * math.sin(math.radians(rot + 36 * i)), y - (r if i % 2 == 0 else r * 0.45) * math.cos(math.radians(rot + 36 * i))) for i in range(10)], n=5)


def eye(s, x, y, r, look=(0, 0), blink=0.0, lid=None, white=(1, 1, 1)):
    if blink > 0.7:
        s.line(oval(x, y, r, r * 0.25, a0=10, a1=170, n=14), 6)
        return
    s.shape(oval(x, y, r, r * 1.1), white, 6)
    s.fill(oval(x + look[0] * r * 0.42, y + look[1] * r * 0.45, r * 0.42, r * 0.46), INK, 0.0, off=(0, 0))
    s.fill(oval(x + look[0] * r * 0.42 + r * 0.14, y + look[1] * r * 0.45 - r * 0.16, r * 0.13), (1, 1, 1), 0.0, off=(0, 0))


def limb(s, P, w, col):
    """thick arm or leg with an outline"""
    X = spl(P, n=12)
    s.line(X, w + 11, INK, 1.2)
    s.k -= 1
    s.line(X, w, col, 1.2)


def hand(s, x, y, r=24, col=SKIN):
    s.shape(oval(x, y, r, r * 0.95), col, 6)


def hero(s, x, y, k=1.0, arms=None, mouth="smile", look=(0, 0), blink=0, legs=True, rot=0, brow=0.0, bust=False):
    """our man in the yellow hoodie, feet at (x, y), about 560 * k high"""
    s.push(rot=rot, sx=k, at=(x, y))
    if legs:
        for d in (-1, 1):
            limb(s, [(x + d * 34, y - 170), (x + d * 38, y - 90), (x + d * 40, y - 20)], 40, (0.20, 0.25, 0.40))
            s.shape(oval(x + d * 52, y - 10, 40, 21), (0.96, 0.96, 0.96), 7)
    arms = arms or (((-76, -330), (-120, -250), (-100, -180)), ((76, -330), (120, -250), (100, -180)))
    for P in arms:
        limb(s, [(x + a, y + b) for a, b in P], 42, ORANGE)
        hand(s, x + P[-1][0], y + P[-1][1], 25)
    if bust:
        s.shape(poly([(x - 90, y - 330), (x - 92, y - bust), (x + 92, y - bust), (x + 90, y - 330), (x + 40, y - 372), (x - 40, y - 372)]), ORANGE, 8)
    else:
        s.shape(spl([(x - 84, y - 340), (x - 96, y - 240), (x - 88, y - 150), (x, y - 142), (x + 88, y - 150), (x + 96, y - 240), (x + 84, y - 340), (x + 40, y - 372), (x - 40, y - 372)], True), ORANGE, 8)
        s.line(spl([(x - 50, y - 225), (x - 40, y - 180), (x + 40, y - 180), (x + 50, y - 225)], n=8), 5)
        s.line([(x - 50, y - 225), (x + 50, y - 225)], 5)
    s.shape(spl([(x - 74, y - 360), (x - 60, y - 326), (x, y - 312), (x + 60, y - 326), (x + 74, y - 360), (x, y - 392)], True), (0.90, 0.52, 0.08), 7)
    for d in (-1, 1):
        if not bust:
            s.line([(x + d * 18, y - 322), (x + d * 21, y - 268)], 5, (0.99, 0.98, 0.95))
    hx, hy = x, y - 460
    for d in (-1, 1):
        s.shape(oval(hx + d * 94, hy + 10, 18, 24), SKIN, 6)
    s.shape(spl([(hx - 92, hy - 20), (hx - 84, hy + 52), (hx - 34, hy + 96), (hx + 34, hy + 96), (hx + 84, hy + 52), (hx + 92, hy - 20), (hx + 60, hy - 84), (hx - 60, hy - 84)], True), SKIN, 8)
    s.shape(spl([(hx - 98, hy - 14), (hx - 106, hy - 74), (hx - 60, hy - 128), (hx + 10, hy - 140), (hx + 84, hy - 112), (hx + 106, hy - 56), (hx + 96, hy - 12), (hx + 74, hy - 58), (hx + 30, hy - 50), (hx - 16, hy - 68), (hx - 62, hy - 46)], True), (0.16, 0.13, 0.13), 7)
    for d in (-1, 1):
        ex = hx + d * 40
        s.shape(oval(ex, hy + 8, 33, 33), (1, 1, 1), 9)
        if blink > 0.7:
            s.line([(ex - 16, hy + 8), (ex + 16, hy + 8)], 6)
        else:
            s.fill(oval(ex + look[0] * 13, hy + 8 + look[1] * 13, 10, 11), INK, 0, off=(0, 0))
        s.line([(ex - 22, hy - 42 - brow * 8 * d), (ex + 22, hy - 42 + brow * 8 * d)], 8, (0.16, 0.13, 0.13))
    s.line([(hx - 8, hy + 4), (hx + 8, hy + 4)], 8)
    s.line(spl([(hx - 4, hy + 30), (hx + 8, hy + 42), (hx - 6, hy + 46)], n=6), 5)
    if mouth == "smile":
        s.line(oval(hx, hy + 58, 26, 14, a0=10, a1=170, n=16), 7)
    elif mouth == "flat":
        s.line([(hx - 20, hy + 70), (hx + 22, hy + 66)], 7)
    elif mouth == "sad":
        s.line(oval(hx, hy + 80, 24, 14, a0=190, a1=350, n=16), 7)
    else:
        s.shape(oval(hx, hy + 68, 20, 9 + 13 * (mouth if isinstance(mouth, (int, float)) else 1)), (0.55, 0.12, 0.14), 6)
    s.pop()


# ------------------------------------------------------------------ v1: to a vampire Thomas is a five-star restaurant
def v1(f, s, w):
    five = w("five-star")
    pan = ez((f - w("Thomas") + 7) / 13)
    jolt = 7 * math.exp(-max(0, f - five) / 4) * math.sin(f * 2.2) * (f >= five)
    s.push(dx=-330 * pan + 330 - 90 * pan + jolt, dy=34 * pan, sx=1.14 - 0.12 * pan + 0.0004 * f, at=(960, 620))
    # wall paper, floor, curtain
    for i in range(-6, 30):
        s.fill([(i * 120 - 20, -200), (i * 120 + 34, -200), (i * 120 + 34, 800), (i * 120 - 20, 800)], (0.40, 0.15, 0.24), 0.06, 0.55, amp=0.8)
    s.fill([(-700, 800), (3200, 800), (3200, 1500), (-700, 1500)], (0.36, 0.20, 0.15), 0.08, amp=0.8)
    s.line(poly([(-700, 800), (3200, 800)], False, 60), 8)
    # the restaurant called Thomas
    tx, ty = 1500, 985
    up = ez((f - w("Thomas") + 6) / 9, "back")
    s.push(dy=900 * (1 - up))
    s.shape(poly([(tx - 260, 330), (tx + 260, 330), (tx + 260, ty + 12), (tx - 260, ty + 12)]), (0.97, 0.90, 0.74), 9)
    s.shape(poly([(tx - 150, 480), (tx + 150, 480), (tx + 150, ty + 10), (tx - 150, ty + 10)]), (0.30, 0.16, 0.20), 8)
    for d in (-1, 1):
        s.line([(tx + d * 205, 560), (tx + d * 205, 640)], 7)
        s.shape(spl([(tx + d * 205 - 26, 640), (tx + d * 205, 612), (tx + d * 205 + 26, 640), (tx + d * 205 + 18, 690), (tx + d * 205 - 18, 690)], True), YEL, 6)
    bob = 5 * math.sin(f * 0.45)
    x, y = tx, ty + bob * 0.3
    for d in (-1, 1):
        limb(s, [(x + d * 30, y - 130), (x + d * 32, y - 20)], 34, (0.28, 0.32, 0.46))
        s.shape(oval(x + d * 44, y - 8, 34, 18), (0.96, 0.96, 0.96), 6)
    wv = 18 * math.sin(f * 0.6)
    limb(s, [(x - 62, y - 272), (x - 112, y - 262), (x - 122 + wv * 0.4, y - 360)], 32, BLUE)
    hand(s, x - 122 + wv * 0.5, y - 375, 23)
    limb(s, [(x + 62, y - 272), (x + 92, y - 205), (x + 60, y - 160)], 32, BLUE)
    hand(s, x + 56, y - 155, 22)
    s.shape(spl([(x - 62, y - 290), (x - 72, y - 200), (x - 64, y - 118), (x + 64, y - 118), (x + 72, y - 200), (x + 62, y - 290), (x, y - 306)], True), BLUE, 7)
    hx, hy = x, y - 388 + bob
    for d in (-1, 1):
        s.shape(oval(hx + d * 86, hy + 8, 16, 22), SKIN, 6)
    s.shape(oval(hx, hy, 86, 84), SKIN, 8)
    s.shape(spl([(hx - 90, hy - 6), (hx - 92, hy - 66), (hx - 40, hy - 108), (hx + 30, hy - 106), (hx + 88, hy - 64), (hx + 90, hy - 4), (hx + 62, hy - 42), (hx + 10, hy - 36), (hx - 40, hy - 48)], True), (0.45, 0.27, 0.14), 7)
    bl = 1 if f % 47 in (20, 21, 22) else 0
    for d in (-1, 1):
        eye(s, hx + d * 32, hy + 6, 19, (-0.5, 0.0), bl)
        s.fill(oval(hx + d * 54, hy + 38, 16, 10), (0.98, 0.60, 0.55), 0.03, 0.55)
    s.line(oval(hx, hy + 34, 30, 20, a0=8, a1=172, n=16), 7)
    # sign round his neck
    s.line([(x - 30, y - 300), (x - 62, y - 236)], 5)
    s.line([(x + 30, y - 300), (x + 62, y - 236)], 5)
    s.shape(poly([(x - 78, y - 238), (x + 78, y - 238), (x + 78, y - 166), (x - 78, y - 166)]), (0.99, 0.98, 0.94), 6)
    s.text("OPEN", x, y - 202, 52, RED)
    # awning and name
    n = 8
    for i in range(n):
        a, b = tx - 300 + 600 * i / n, tx - 300 + 600 * (i + 1) / n
        ta, tb = tx - 255 + 510 * i / n, tx - 255 + 510 * (i + 1) / n
        s.shape(np.concatenate([poly([(ta, 330), (tb, 330), (b, 452)], False, 8), oval((a + b) / 2, 452, (b - a) / 2, 30, a0=0, a1=180, n=12), poly([(a, 452), (ta, 330)], False, 8)]), (RED, (0.99, 0.98, 0.94))[i % 2], 7)
    s.shape(poly([(tx - 245, 196), (tx + 245, 196), (tx + 245, 318), (tx - 245, 318)]), (0.15, 0.13, 0.18), 8)
    s.text("THOMAS", tx, 257, 104, YEL)
    for i in range(5):
        u = ez((f - five + 4 - 3.4 * i) / 7, "back")
        if u > 0.12:
            s.shape(star(tx - 232 + 116 * i, 108 + 5 * math.sin(f * 0.25 + i), 58 * u, 8 * math.sin(f * 0.2 + i)), YEL, 7)
    s.pop()
    # the guest
    vx, vy = 560, 830
    hap = f >= five - 2
    lick = math.sin(f * 0.5)
    k = 8 * abs(math.sin(f * 0.42)) if f < w("Thomas") - 4 else 0
    s.shape(spl([(vx - 250, vy + 120), (vx - 236, vy - 120), (vx - 150, vy - 236), (vx + 150, vy - 236), (vx + 236, vy - 120), (vx + 250, vy + 120)], True), (0.14, 0.12, 0.17), 9)
    for d in (-1, 1):
        s.shape(spl([(vx + d * 40, vy - 190), (vx + d * 196, vy - 372), (vx + d * 210, vy - 230), (vx + d * 120, vy - 160)], True), (0.72, 0.08, 0.12), 8)
    s.shape(spl([(vx - 92, vy - 214), (vx - 104, vy + 60), (vx + 104, vy + 60), (vx + 92, vy - 214)], True), (0.97, 0.97, 0.96), 7)
    hx, hy = vx + 10 * (1 if hap else 0), vy - 352 - k * 0.5 - (6 * abs(math.sin(f * 0.5)) if hap else 0)
    for d in (-1, 1):
        s.shape(spl([(hx + d * 92, hy + 20), (hx + d * 148, hy - 40), (hx + d * 100, hy - 26)], True), PALE, 7)
    s.shape(spl([(hx - 102, hy - 30), (hx - 90, hy + 60), (hx - 30, hy + 124), (hx + 30, hy + 124), (hx + 90, hy + 60), (hx + 102, hy - 30), (hx + 60, hy - 100), (hx - 60, hy - 100)], True), PALE, 8)
    s.shape(spl([(hx - 106, hy - 10), (hx - 112, hy - 82), (hx - 50, hy - 138), (hx + 50, hy - 138), (hx + 112, hy - 82), (hx + 106, hy - 10), (hx + 84, hy - 66), (hx + 36, hy - 78), (hx, hy - 22), (hx - 36, hy - 78), (hx - 84, hy - 66)], True), (0.12, 0.11, 0.14), 7)
    for d in (-1, 1):
        if hap:
            s.shape(star(hx + d * 42, hy + 16, 36 + 4 * lick, 6 * lick), YEL, 6)
        else:
            eye(s, hx + d * 42, hy + 14, 26, (0.55, -0.1) if f > w("Thomas") - 12 else (0.0, 0.3), 0)
        s.line([(hx + d * 16, hy - 20 + (0 if hap else 8)), (hx + d * 70, hy - 36)], 10)
    o = 1.0 if hap else 0.45 + 0.25 * lick
    s.shape(np.concatenate([oval(hx, hy + 72, 46, 30 * o + 6, a0=0, a1=180, n=20), poly([(hx - 46, hy + 72), (hx + 46, hy + 72)], False, 8)]), (0.50, 0.08, 0.12), 6)
    for d in (-1, 1):
        s.shape(poly([(hx + d * 30, hy + 72), (hx + d * 14, hy + 72), (hx + d * 22, hy + 96)], n=4), (1, 1, 1), 4)
    if hap:
        dz = (f * 5) % 60
        s.shape(spl([(hx + 34, hy + 96), (hx + 42, hy + 112 + dz * 0.4), (hx + 34, hy + 122 + dz * 0.4), (hx + 26, hy + 112 + dz * 0.4)], True, 6), (0.55, 0.80, 0.98), 4)
    s.shape(spl([(hx - 66, hy + 116), (hx, hy + 140), (hx + 66, hy + 116), (hx + 56, hy + 240), (hx, hy + 282), (hx - 56, hy + 240)], True), (1, 1, 1), 7)   # napkin
    for a in range(3):
        s.line([(hx - 46 + a * 42, hy + 148), (hx - 40 + a * 38, hy + 232)], 4, RED)
    # table, plate, candle, fork and knife
    s.shape(spl([(vx - 400, vy + 46), (vx, vy + 14), (vx + 400, vy + 46), (vx + 392, vy + 82), (vx, vy + 112), (vx - 392, vy + 82)], True), (0.99, 0.98, 0.95), 8)
    s.shape(spl([(vx - 396, vy + 70), (vx - 380, vy + 420), (vx + 380, vy + 420), (vx + 396, vy + 70), (vx + 200, vy + 108), (vx, vy + 114), (vx - 200, vy + 108)], True), (0.99, 0.98, 0.95), 8)
    for i in range(7):
        q = vx - 330 + i * 110
        s.line([(q, vy + 120), (q + 6 * (i - 3), vy + 400)], 4, (0.72, 0.70, 0.74))
    s.shape(oval(vx, vy + 58, 120, 26), (0.88, 0.93, 0.98), 7)
    s.line(oval(vx, vy + 56, 82, 16), 4, (0.55, 0.62, 0.72), closed=True)
    cx = vx + 268
    s.shape(poly([(cx - 17, vy - 70), (cx + 17, vy - 70), (cx + 17, vy + 50), (cx - 17, vy + 50)]), (0.99, 0.96, 0.86), 6)
    fl = 1 + 0.16 * math.sin(f * 1.7)
    s.fill(oval(cx, vy - 108, 62 * fl, 70 * fl), (1.0, 0.72, 0.25), 0.0, 0.30)
    s.shape(spl([(cx, vy - 156 * 1 - 8 * fl), (cx + 20, vy - 104), (cx, vy - 78), (cx - 20, vy - 104)], True), (1.0, 0.70, 0.15), 5)
    for d, t in ((-1, "fork"), (1, "knife")):
        q, z = vx + d * 196, vy + 10 - k * 5 - (34 if hap else 0)
        limb(s, [(vx + d * 150, vy - 120), (vx + d * 232, vy - 40), (q, z + 30)], 46, (0.14, 0.12, 0.17))
        st = (0.80, 0.84, 0.90)
        if t == "fork":
            s.line([(q, z + 50), (q, z - 120)], 15)
            s.k -= 1
            s.line([(q, z + 50), (q, z - 120)], 6, st)
            for w_, c_ in ((17, INK), (7, st)):
                for a in (-19, 0, 19):
                    s.line([(q + a, z - 116), (q + a, z - 182)], w_, c_, 0.3)
                s.line([(q - 19, z - 116), (q + 19, z - 116)], w_ + 2, c_, 0.3)
        else:
            s.shape(spl([(q - 9, z + 50), (q - 9, z - 60), (q - 12, z - 176), (q + 12, z - 150), (q + 11, z - 60), (q + 9, z + 50)], True, 6), st, 6)
        hand(s, q, z + 18, 30, PALE)
    s.pop()


# ------------------------------------------------------------------ h3: cheese
CH, CHD = (1.0, 0.80, 0.26), (0.90, 0.62, 0.14)


def wedge(s, x, y, k=1.0, face=True, look=(0, 0), crown=False):
    s.push(sx=k, at=(x, y))
    s.shape(poly([(x - 170, y), (x - 170, y - 120), (x + 190, y - 120), (x + 190, y)]), CH, 9)
    s.shape(poly([(x - 170, y - 120), (x + 60, y - 215), (x + 190, y - 120)]), (1.0, 0.88, 0.46), 9)
    for a, b, r in ((-122, -28, 20), (-92, -88, 14), (118, -82, 24), (150, -26, 14), (30, -150, 15), (80, -24, 15)):
        s.shape(oval(x + a, y + b, r, r * 0.9), CHD, 6)
    if face:
        for d in (-1, 1):
            eye(s, x + 10 + d * 34, y - 78, 22, look)
        s.line(oval(x + 10, y - 44, 26, 15, a0=8, a1=172, n=14), 7)
    if crown:
        c = (x + 52, y - 212)
        s.shape(poly([(c[0] - 50, c[1] + 12), (c[0] - 58, c[1] - 52), (c[0] - 26, c[1] - 22), (c[0], c[1] - 66), (c[0] + 26, c[1] - 22), (c[0] + 58, c[1] - 52), (c[0] + 50, c[1] + 12)], n=6), YEL, 7)
    s.pop()


def h3(f, s, w):
    tech, but = w("Technically,") - 4, w("But") - 4
    if f < tech:
        # okay, okay
        for i in range(18):
            a = 2 * math.pi * i / 18 + 0.03 * math.sin(f * 0.1)
            if i % 2:
                s.fill([(960, 640), (960 + 1700 * math.cos(a), 640 + 1700 * math.sin(a)), (960 + 1700 * math.cos(a + 0.35), 640 + 1700 * math.sin(a + 0.35))], (0.98, 0.86, 0.60), 0.04, 0.8, amp=0.5)
        u = ez((f - 1) / 9, "back")
        s.push(sx=1.42 + 0.003 * f, at=(960, 1120), dy=0)
        hu = 10 * math.sin(f * 0.35)
        hero(s, 960, 1180 - 40 * u, 1.0, (((-78, -330), (-150, -262), (-178, -350 - 60 * u + hu)), ((78, -330), (150, -262), (178, -350 - 60 * u + hu))), "flat", (0.1, -0.85), 1 if f % 40 in (17, 18, 19) else 0, brow=-0.6)
        s.pop()
        return
    if f < but:
        t = f - tech
        cam = 1 + 0.0010 * t
        s.push(sx=cam, at=(960, 560))
        g = random.Random(3)
        for i in range(90):
            x, y, r = g.uniform(-60, 1980), g.uniform(-60, 1140), g.uniform(2, 6)
            tw = 1 + 0.5 * math.sin(f * 0.3 + i)
            s.line([(x - r * tw, y), (x + r * tw, y)], 3.4, (0.95, 0.95, 0.90), 0.5)
            s.line([(x, y - r * tw), (x, y + r * tw)], 3.4, (0.95, 0.95, 0.90), 0.5)
        WH = (0.97, 0.96, 0.92)
        # the Earth with its treasure
        ex, ey, er = 960, 1130, 560
        s.shape(oval(ex, ey, er, er, n=90), (0.25, 0.55, 0.90), 10)
        for P in (((-420, -250), (-330, -400), (-170, -430), (-130, -300), (-230, -220), (-300, -90)), ((60, -470), (220, -430), (330, -300), (250, -170), (120, -230), (40, -360)), ((-120, -80), (40, -140), (160, -40), (60, 90), (-90, 40))):
            s.shape(spl([(ex + a, ey + b) for a, b in P], True), GREEN, 7)
        hp = -26 * abs(math.sin(t * 0.24)) * math.exp(-t / 30)
        tr = w("cheese,") - tech - 8
        u = ez((t - tr) / 9, "back") if t > tr else 0
        pl = [(260, 300, 120, (0.86, 0.46, 0.28)), (1660, 260, 145, (0.72, 0.52, 0.84)), (1740, 760, 95, (0.60, 0.80, 0.86)), (170, 740, 100, (0.92, 0.78, 0.50))]
        for i, (x, y, r, c) in enumerate(pl):
            y += 8 * math.sin(f * 0.08 + i * 2)
            s.shape(oval(x, y, r, r), c, 8)
            if i == 1:
                s.line(oval(x, y, r * 1.6, r * 0.34, -16, a0=-24, a1=204, n=40), 8, (0.94, 0.86, 0.66))
            s.fill(oval(x - r * 0.35, y - r * 0.3, r * 0.22, r * 0.16), tuple(k * 0.82 for k in c), 0.02)
            s.fill(oval(x + r * 0.3, y + r * 0.36, r * 0.28, r * 0.18), tuple(k * 0.82 for k in c), 0.02)
            v = ez((t - tr - 10 - 5 * i) / 7, "back")
            if v > 0:
                s.push(sx=v, at=(x, y))
                s.push(sx=0.44, at=(x, y))
                wedge(s, x - 10, y + 90, 1.0, False)
                s.pop()
                for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
                    s.line([(x + a[0] * r * 0.72, y + a[1] * r * 0.72), (x + b[0] * r * 0.72, y + b[1] * r * 0.72)], 20, RED, 2)
                s.pop()
        if u > 0:
            s.push(sx=u, at=(960, 590))
            for i in range(14):
                a = math.pi * (0.92 + 1.16 * (i + 0.5 + 0.35 * math.sin(t * 0.12)) / 14)
                s.line([(960 + 300 * math.cos(a), 430 + 260 * math.sin(a)), (960 + 380 * math.cos(a), 430 + 330 * math.sin(a))], 9, YEL)
            wedge(s, 950, 590 + hp, 1.45, True, (0.5 * math.sin(t * 0.15), 0.0), True)
            s.pop()
        del WH
        s.pop()
        return
    # the house of cheese, on a hot day
    t = f - but
    tot = TL["h3"]["n"] - but
    m = ez((t - 20) / 30)                                                       # how soft it is
    col = ez((t - (w("cheese.") - but - 2)) / 9)                             # and then it gives up
    s.push(sx=1.04 + 0.0009 * t, at=(960, 700))
    s.fill(poly([(-300, -300), (2300, -300), (2300, 1400), (-300, 1400)]), (0.66, 0.87, 0.97), 0.03, 0.85)
    for i, (x, y, k) in enumerate(((330, 190, 1.0), (1210, 130, 0.8))):
        x += 0.6 * t
        s.shape(spl([(x - 130 * k, y + 30 * k), (x - 90 * k, y - 40 * k), (x - 20 * k, y - 70 * k), (x + 50 * k, y - 46 * k), (x + 120 * k, y - 10 * k), (x + 120 * k, y + 34 * k), (x, y + 46 * k)], True), (1, 1, 1), 7)
    sx, sy = 1630, 210                                                          # the sun enjoys it
    for i in range(12):
        a = 2 * math.pi * i / 12 + t * 0.035
        s.line([(sx + 150 * math.cos(a), sy + 150 * math.sin(a)), (sx + (205 + 14 * math.sin(t * 0.5 + i)) * math.cos(a), sy + (205 + 14 * math.sin(t * 0.5 + i)) * math.sin(a))], 14, (1.0, 0.66, 0.12))
    s.shape(oval(sx, sy, 125, 125), YEL, 9)
    for d in (-1, 1):
        eye(s, sx + d * 38, sy - 14, 22, (-0.7, 0.7))
    s.line(oval(sx, sy + 26, 46, 30, a0=8, a1=172, n=18), 8)
    s.shape(spl([(-300, 860), (300, 800), (960, 830), (1600, 800), (2300, 860), (2300, 1500), (-300, 1500)], True), (0.52, 0.78, 0.34), 9)
    for i in range(40):
        g = random.Random(i)
        x, y = g.uniform(-60, 1980), g.uniform(880, 1080)
        s.line(spl([(x - 9, y), (x - 13, y - 22)], n=5), 4, (0.30, 0.56, 0.20))
        s.line(spl([(x, y), (x + 2, y - 28)], n=5), 4, (0.30, 0.56, 0.20))
    hx, hy = 860, 960
    sag = 1 - 0.10 * m - 0.80 * col

    def melt(P, n=10):
        """points of the house -> where they are when it is soft"""
        P = poly(P, n=n)
        x, y = P[:, 0] - hx, hy - P[:, 1]
        u = y / 620
        x2 = x * (1 + 0.10 * m * (1 - u) + 0.95 * col * (1 - 0.3 * u)) + 26 * m * np.sin(u * 3.2 + t * 0.05) * (1 - col)
        y2 = y * sag - 26 * m * np.cos(x / 300 * 1.5) * u * (1 - col) + 12 * m * np.sin(x * 0.03 + 1) * u
        return np.stack([hx + x2, hy - y2], 1)
    a = ez((t + 1) / 8, "back") if col < 0.62 else 0.0
    s.push(sy=max(a, 1e-3), sx=1, at=(hx, hy if a else 4000))
    s.shape(melt([(hx - 300, hy), (hx - 300, hy - 340), (hx + 300, hy - 340), (hx + 300, hy)], 16), CH, 10)
    s.shape(melt([(hx - 372, hy - 322), (hx, hy - 610), (hx + 372, hy - 322)], 16), (1.0, 0.68, 0.16), 10)
    for p, q, r in ((-238, 70, 32), (-246, 250, 22), (244, 270, 26), (232, 70, 20), (-60, 300, 16), (-120, 420, 24), (110, 400, 30), (10, 512, 20)):
        c = melt([(hx + p, hy - q), (hx + p + 1, hy - q)], 1)[0]
        s.shape(oval(c[0], c[1], r * (1 + 0.5 * col), r * (1 - 0.1 * m - 0.55 * col)), CHD, 7)
    if col < 0.35:
        s.shape(melt([(hx - 200, hy), (hx - 200, hy - 210), (hx - 80, hy - 210), (hx - 80, hy)], 10), (0.62, 0.36, 0.16), 8)
        s.shape(melt([(hx + 20, hy - 110), (hx + 20, hy - 272), (hx + 210, hy - 272), (hx + 210, hy - 110)], 10), (0.42, 0.66, 0.86), 8)
        wy = hy - 110 + 20 * m
        # he looks out of the window
        s.push(sx=0.60, at=(hx + 115, wy))
        look = (0.0, 0.2) if m < 0.3 else (0.5 * math.sin(t * 0.5), -0.8)
        x0, y0 = hx + 115, wy + 335
        HH = s.M[-1]
        del HH
        hero(s, x0, y0, 1.0, (((-76, -330), (-128, -338), (-150, -345)), ((76, -330), (128, -338), (150, -345))), "smile" if m < 0.3 else "sad", look, 0, False, bust=328)
        s.pop()
        s.line(melt([(hx + 8, hy - 110), (hx + 222, hy - 110)], 10)[:10], 12)
    for i in range(9):                                                          # drops run down the edge of the roof
        p = -330 + 82 * i
        L_ = (16 + 15 * ((i * 7) % 5)) * m * (0.6 + 0.4 * math.sin(t * 0.12 + i)) * (1 - col) * 2.0
        if L_ > 6:
            b = melt([(hx + p, hy - 326), (hx + p + 1, hy - 326)], 1)[0]
            s.shape(spl([(b[0] - 17, b[1] - 6), (b[0] - 12, b[1] + L_ * 0.6), (b[0], b[1] + L_ + 12), (b[0] + 12, b[1] + L_ * 0.6), (b[0] + 17, b[1] - 6)], True, 6), (1.0, 0.68, 0.16), 6)
    s.pop()
    if col > 0.3:                                                               # only his head is left above the puddle
        v = ez((col - 0.3) / 0.5, "back")
        s.push(sx=0.86, at=(hx + 60, hy - 60))
        s.push(dy=190 * (1 - v))
        hero(s, hx + 60, hy + 265, 1.0, (((-70, -330), (-150, -330), (-190, -360)), ((70, -330), (150, -330), (190, -360))), "sad", (0.0, 0.2) if t < 62 else (0.9, 0.3), 1 if f % 30 in (10, 11, 12) else 0, False, rot=-5, bust=300)
        cx, cy = hx + 60 + 20, hy + 265 - 560                                   # the roof is his hat now
        wb = 6 * math.sin(t * 0.3)
        s.shape(spl([(cx - 236, cy + 62 + wb), (cx - 120, cy - 34), (cx - 12, cy - 168), (cx + 20, cy - 172), (cx + 130, cy - 30), (cx + 226, cy + 78 - wb), (cx + 120, cy + 30), (cx, cy + 12), (cx - 120, cy + 24)], True), (1.0, 0.68, 0.16), 9)
        for p, q, rr in ((-70, -18, 20), (44, -62, 24), (118, 6, 15)):
            s.shape(oval(cx + p, cy + q, rr, rr * 0.9), CHD, 6)
        for p, l in ((-196, 40), (-96, 26), (176, 46)):
            z = l + 12 * math.sin(t * 0.14 + p)
            s.shape(spl([(cx + p - 13, cy + 42 - abs(p) * 0.06), (cx + p - 9, cy + 42 + z * 0.6), (cx + p, cy + 48 + z), (cx + p + 9, cy + 42 + z * 0.6), (cx + p + 13, cy + 42 - abs(p) * 0.06)], True, 6), (1.0, 0.68, 0.16), 6)
        s.pop()
        s.pop()
        X = [(hx - 540 * v, hy + 4), (hx - 400 * v, hy - 40 * v), (hx - 270 * v, hy - 58 * v), (hx - 110, hy - 92 * v), (hx + 130, hy - 84 * v), (hx + 300 * v, hy - 46 * v), (hx + 440 * v, hy - 50 * v), (hx + 560 * v, hy + 6), (hx + 500 * v, hy + 48), (hx + 380 * v, hy + 40), (hx + 250 * v, hy + 88), (hx + 90, hy + 70), (hx - 60, hy + 96), (hx - 230 * v, hy + 62), (hx - 350 * v, hy + 84), (hx - 480 * v, hy + 50)]
        s.shape(spl(X, True), CH, 10)
        for p, q, r in ((-330, 4, 28), (-150, 34, 22), (40, 20, 30), (260, 30, 24), (420, 4, 20)):
            s.shape(oval(hx + p * v, hy + q, r * 1.25, r * 0.55), CHD, 6)
        s.fill(oval(hx - 232 * v, hy - 34, 44, 12), (1.0, 0.93, 0.62), 0.0, 0.9)
    # a mouse came with a fork
    mu = ez((t - 24) / 12, "back")
    if mu > 0:
        mx, my = 1430 - 30 * col, 1010 + 200 * (1 - mu)
        by = -7 * abs(math.sin(t * 0.4))
        G = (0.70, 0.70, 0.74)
        s.line(spl([(mx + 60, my - 20), (mx + 130, my - 6), (mx + 150, my - 70), (mx + 190, my - 62)], n=8), 9, (0.90, 0.62, 0.64))
        s.shape(spl([(mx - 62, my), (mx - 66, my - 90), (mx, my - 140), (mx + 66, my - 90), (mx + 62, my)], True), G, 8)
        s.shape(oval(mx, my - 50, 36, 44), (0.95, 0.92, 0.90), 5)
        for d in (-1, 1):
            s.shape(oval(mx + d * 62, my - 226 + by, 40, 42), G, 8)
            s.fill(oval(mx + d * 62, my - 224 + by, 24, 26), (0.97, 0.72, 0.74), 0.02)
        s.shape(oval(mx, my - 168 + by, 68, 60), G, 8)
        for d in (-1, 1):
            eye(s, mx + d * 24, my - 180 + by, 16, (-0.8, 0.1))
            for a in (-8, 4, 16):
                s.line([(mx + d * 24, my - 146 + by), (mx + d * 84, my - 150 + a + by)], 3)
        s.fill(oval(mx - 4, my - 150 + by, 12, 9), (0.95, 0.40, 0.46), 0, off=(0, 0))
        s.line(oval(mx - 2, my - 136 + by, 17, 11, a0=5, a1=175, n=12), 5)
        q, z = mx - 92, my - 70 + by * 2
        s.line([(q, z + 60), (q, z - 92)], 13)
        s.k -= 1
        s.line([(q, z + 60), (q, z - 92)], 5, (0.82, 0.86, 0.92))
        for a_ in (-14, 0, 14):
            s.line([(q + a_, z - 90), (q + a_, z - 138)], 7)
        s.line([(q - 14, z - 90), (q + 14, z - 90)], 8)
        limb(s, [(mx - 50, my - 84), (mx - 74, my - 60), (q, z + 4)], 20, G)
        hand(s, q, z + 4, 16, G)
    del tot
    s.pop()


SC = dict(v1=(v1, (0.52, 0.20, 0.30)), h3=(h3, None))
STEP, BOIL = 2, 4                                                               # new drawing every 2nd frame, new shiver every 4th


def frame(k, f):
    words = TL[k]["words"]

    def w(t, n=0):
        c = [a for x, a, _ in words if x == t]
        if n < len(c):
            return c[n]
        return [a for x, a, _ in words if x.strip(".,?!").lower() == t.strip(".,?!").lower()][n]
    f2 = f - (f - 1) % STEP
    fn, bg = SC[k]
    if k == "h3":
        bg = (0.975, 0.93, 0.80) if f2 < w("Technically,") - 4 else (0.11, 0.12, 0.27) if f2 < w("But") - 4 else (0.975, 0.96, 0.92)
    s = Sheet(paper(bg, 0.016), f2 // BOIL)
    fn(f2, s, w)
    return s.out()


if __name__ == "__main__":
    k = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "still":
        C = []
        for f in map(int, sys.argv[4:]):
            im = cv2.resize(frame(k, f), (960, 540), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f"{k} {f}", (8, 24), 0, 0.8, (255, 0, 255), 2)
            C.append(im)
        while len(C) % 2:
            C.append(np.zeros_like(C[0]))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(C[i:i + 2]) for i in range(0, len(C), 2)]), [1, 88])
    else:
        d = f"{R}/renders6/g/{k}"
        os.makedirs(d, exist_ok=True)
        for f in range(1, TL[k]["n"] + 1):
            p = f"{d}/{f:04d}.jpg"
            if os.path.exists(p):
                continue
            if (f - 1) % STEP:
                os.link(f"{d}/{f - 1:04d}.jpg", p)
            else:
                cv2.imwrite(p, frame(k, f), [1, 95])
