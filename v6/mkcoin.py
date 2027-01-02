"""relief of our own gold piece: obverse = woman with a torch in front of sun rays (taken from our 3D figure), reverse = flying bird over the sun
python3 v6/mkcoin.py  -> assets/tex6/coin_a.png, coin_b.png (height, 16 bit)"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p6 import *  # noqa: F401,F403
from p6 import bpy, kit3, math, mesh, np, perform, pr4, Vector, x6  # noqa: F401
import cv2
from PIL import Image, ImageDraw, ImageFont
from mathutils.bvhtree import BVHTree

Q = 1024
OUT = os.path.join(x6.R, "assets", "tex6")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def figure():
    """depth picture of the woman, 0..1, height of the figure = picture"""
    x6.setup(4)
    p = pr4.lady("Lib", (0.8, 0.8, 0.8), (0.8, 0.8, 0.8), (0.3, 0.2, 0.1), "bun", "long")
    perform(p, 4, [(0, "77_02", 3.0, 1, 12)], (0, 0, 0), lambda f: ((-3, -8, 1.9), 0.9), R=[(1, ((0.30, 0.16, 1.92), 1.0, (0.1, 0.1, 1.0), (-1.0, 0.2, 0.0)))], L=[(1, ((0.34, 0.34, 1.22), 1.0, (0.5, 0.8, 0.3), (-0.4, 0.2, 1.0)))])
    dg = bpy.context.evaluated_depsgraph_get()
    V, F = [], []
    hand = [None, None]

    def add(me, M):
        i = len(V)
        V.extend([tuple(M @ v.co) for v in me.vertices])
        F.extend([tuple(a + i for a in q.vertices) for q in me.polygons])
    for o in p.parts:
        if o.hide_render or o.type != "MESH":
            continue
        e = o.evaluated_get(dg)
        add(e.to_mesh(), e.matrix_world)
    for i, b in enumerate(("wrist.R", "wrist.L")):
        hand[i] = p.ob.matrix_world @ p.ob.pose.bones[b].tail
    # gown with folds, one leg forward
    W, G, m, n = [], [], 60, 180
    for i in range(m + 1):
        t = i / m
        z = 1.20 - 1.12 * t
        for j in range(n):
            a = 2 * math.pi * j / n
            r = 0.150 + 0.05 * math.sin(min(1, t * 2.2) * math.pi / 2) + 0.10 * t ** 1.5
            fo = 1 + (0.03 + 0.09 * t) * math.sin(a * 17 + 1.6 * math.sin(a * 3) + 2.2 * t)
            leg = 0.07 * math.exp(-((a - 4.45) / 0.33) ** 2) * math.sin(math.pi * min(1, t * 1.25)) ** 1.0
            W.append((r * fo * math.cos(a) + 0.16 * t ** 2 * (math.cos(a) > 0) * math.cos(a), (r * 0.80 * fo + leg) * math.sin(a), z))
    for i in range(m):
        for j in range(n):
            G.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    k = len(V)
    V.extend(W)
    F.extend([tuple(a + k for a in g) for g in G])
    # torch and branch
    def blob(c, r, s=(1, 1, 1), nn=14):
        k = len(V)
        for i in range(nn + 1):
            for j in range(nn * 2):
                a, b = math.pi * i / nn, math.pi * j / nn
                V.append((c[0] + r * s[0] * math.sin(a) * math.cos(b), c[1] + r * s[1] * math.sin(a) * math.sin(b), c[2] + r * s[2] * math.cos(a)))
        for i in range(nn):
            for j in range(nn * 2):
                F.append((k + i * nn * 2 + j, k + i * nn * 2 + (j + 1) % (nn * 2), k + (i + 1) * nn * 2 + (j + 1) % (nn * 2), k + (i + 1) * nn * 2 + j))
    h = hand[0]
    for q in range(16):
        blob((h.x, h.y - 0.02, h.z - 0.10 + 0.022 * q), 0.018 + 0.0012 * q)
    for dx, dz, r, s in ((0, 0.33, 0.055, (0.8, 0.6, 1.9)), (0.03, 0.30, 0.040, (0.8, 0.6, 1.6)), (-0.03, 0.29, 0.040, (0.8, 0.6, 1.5))):
        blob((h.x + dx, h.y - 0.03, h.z + dz), r, s)
    h = hand[1]
    for q in range(9):
        c = (h.x + 0.030 * q, h.y - 0.03, h.z - 0.04 + 0.028 * q)
        blob(c, 0.010)
        for s_ in (1, -1):
            blob((c[0] + 0.022 * s_, c[1] - 0.01, c[2] + 0.035 * s_), 0.030, (0.45, 0.4, 1.0))
    T = BVHTree.FromPolygons(V, F)
    n = 720
    D = np.full((n, n), np.nan)
    for i in range(n):
        z = 2.34 - 2.34 * i / n
        for j in range(n):
            x = (j / n - 0.5) * 2.34 + 0.05
            hit = T.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0)))
            if hit[0] is not None:
                D[i, j] = -hit[0].y
    on = ~np.isnan(D)
    lo, hi = np.percentile(D[on], 2), np.percentile(D[on], 99.5)
    D = np.where(on, np.clip((D - lo) / (hi - lo), 0, 1) ** 0.9, 0)
    return D, on


def arc(im, s, r, mid, step, size, up=True):
    """letters on a circle; mid and step in degrees (0 = top, clockwise)"""
    f = ImageFont.truetype(FONT, size)
    for i, c in enumerate(s):
        a = mid + (i - (len(s) - 1) / 2) * (step if up else -step)
        t = Image.new("L", (size * 2, size * 2), 0)
        ImageDraw.Draw(t).text((size, size), c, 255, f, anchor="mm")
        t = t.rotate(-a if up else 180 - a, Image.BICUBIC)
        x, y = Q / 2 + r * Q / 2 * math.sin(math.radians(a)), Q / 2 - r * Q / 2 * math.cos(math.radians(a))
        im.paste(255, (int(x - size), int(y - size)), t)


def rays(cx, cy, n, r0=0.0, r1=2.0):
    y, x = np.mgrid[0:Q, 0:Q] / (Q / 2) - 1
    a, r = np.arctan2(y - cy, x - cx), np.hypot(x - cx, y - cy)
    w = 0.5 + 0.5 * np.cos(a * n)
    ln = 0.72 + 0.28 * np.cos(a * n * 0.5 + 0.6)
    return np.clip(w * 1.6 - 0.35, 0, 1) * np.clip((r - r0) / 0.04, 0, 1) * np.clip((r1 * ln - r) / 0.25, 0, 1)


def soft(a, s):
    return cv2.GaussianBlur(np.asarray(a, np.float32), (0, 0), s)


def finish(h, name):
    y, x = np.mgrid[0:Q, 0:Q] / (Q / 2) - 1
    r = np.hypot(x, y)
    field = 0.10 * np.clip(r / 0.93, 0, 1) ** 2                                  # slightly hollow field
    h = np.clip(0.16 + field + h, 0, 1)
    h = np.where(r > 0.935, 0.16 + 0.10 + 0.55 * np.clip((r - 0.935) / 0.02, 0, 1), h)
    cv2.imwrite(f"{OUT}/{name}.png", (soft(h, 0.9) * 65535).clip(0, 65535).astype(np.uint16))


def star(d, cx, cy, r, a0=-90):
    d.polygon([(cx + (r if i % 2 == 0 else r * 0.42) * math.cos(math.radians(a0 + 36 * i)), cy + (r if i % 2 == 0 else r * 0.42) * math.sin(math.radians(a0 + 36 * i))) for i in range(10)], 255)


def front():
    D, on = figure()
    k = int(Q * 0.865)
    D, M_ = cv2.resize(D, (k, k)), cv2.resize(on.astype(np.float32), (k, k))
    H, W = np.zeros((Q, Q), np.float32), np.zeros((Q, Q), np.float32)
    o, oy = (Q - k) // 2, int(Q * 0.070)
    H[oy:oy + k, o:o + k], W[oy:oy + k, o:o + k] = D, M_
    T_ = Image.new("L", (Q, Q), 0)
    arc(T_, "LIBERTY", 0.77, 0, 15.5, 92)
    d = ImageDraw.Draw(T_)
    d.text((Q * 0.775, Q * 0.655), "1933", 255, ImageFont.truetype(FONT, 78), anchor="mm")
    for i in range(46):
        a = math.radians(360 * (i + 0.5) / 46)
        star(d, Q / 2 + 0.895 * Q / 2 * math.sin(a), Q / 2 - 0.895 * Q / 2 * math.cos(a), 15, math.degrees(a) - 90)
    txt = soft(np.asarray(T_, np.float32) / 255, 1.2)
    edge = soft(W, 2.0)
    h = 0.07 * rays(0.0, 0.62, 30, 0.15, 1.9) * (1 - edge)
    h = np.maximum(h, 0.17 * txt * (1 - edge)) + edge * (0.10 + 0.50 * soft(H, 0.8))
    y, x = np.mgrid[0:Q, 0:Q] / (Q / 2) - 1
    rock = np.clip((y - 0.70 - 0.05 * np.sin(x * 9) - 0.03 * np.sin(x * 23 + 1)) / 0.05, 0, 1) * np.clip((0.55 - np.abs(x)) / 0.1, 0, 1) * (np.hypot(x, y) < 0.86)
    h = np.maximum(h, 0.20 * soft(rock, 4) + 0.03 * soft(np.random.default_rng(1).normal(size=(Q, Q)), 6) * 20 * rock * (1 - edge))
    finish(h, "coin_a")


def back():
    H = np.zeros((Q, Q), np.float32)
    y, x = np.mgrid[0:Q, 0:Q] / (Q / 2) - 1
    H = 0.07 * rays(0.0, 0.72, 34, 0.30, 1.9)
    sun = np.clip(0.34 - np.hypot(x, y - 0.72), 0, 1)
    H = np.maximum(H, 0.16 * np.sqrt(np.clip(sun / 0.34, 0, 1)) * (np.hypot(x, y) < 0.87))

    def feather(cx, cy, ang, L_, w, base, top):
        """one feather lies over those before it"""
        nonlocal H
        c, s = math.cos(ang), math.sin(ang)
        u, v = (x - cx) * c + (y - cy) * s, -(x - cx) * s + (y - cy) * c
        t = np.clip(u / L_, 0, 1)
        hw = w * np.sqrt(np.clip(1 - np.clip((t - 0.62) / 0.38, 0, 1) ** 2, 0, 1)) * (0.75 + 0.25 * t)
        on = (u > 0) & (u < L_) & (np.abs(v) < hw)
        q = base + top * (1 - (np.abs(v) / (hw + 1e-6)) ** 2) ** 0.6 - 0.05 * (np.abs(v) < w * 0.10)
        H = np.where(on, q, H)
    # flying to the left; far wing, near wing, tail, body, head
    for base, ox, oy, col in ((0.10, -0.10, -0.12, 1), (0.20, 0.10, -0.06, 1)):
        for row, (n_, L_, w, b) in enumerate(((13, 0.55, 0.040, 0.0), (11, 0.38, 0.036, 0.07), (9, 0.23, 0.032, 0.13))):
            for i in range(n_):
                t = i / (n_ - 1)
                a = math.radians(-122 + 128 * t) if base > 0.15 else math.radians(-150 + 70 * t)
                feather(ox - 0.16 + 0.34 * t, oy + 0.03 * math.sin(t * 3), a, L_ * (1 - 0.30 * abs(t - 0.35)), w, base + b, 0.07)
    for i in range(7):
        feather(0.30, 0.10, math.radians(-8 + 9 * i), 0.42, 0.045, 0.14 + 0.004 * i, 0.07)
    c, s = math.cos(0.20), math.sin(0.20)
    u, v = (x - 0.05) * c + (y - 0.02) * s, -(x - 0.05) * s + (y - 0.02) * c
    e = 1 - (u / 0.40) ** 2 - (v / (0.135 * (1 - 0.25 * u / 0.4))) ** 2
    H = np.where(e > 0, np.maximum(H, 0.30 + 0.24 * np.sqrt(np.clip(e, 0, 1)) + 0.016 * np.sin(u * 95 + 9 * np.cos(v * 60)) * (e > 0.1)), H)
    hx, hy = -0.37, -0.105
    e = 1 - ((x - hx) / 0.105) ** 2 - ((y - hy) / 0.082) ** 2
    H = np.where(e > 0, np.maximum(H, 0.32 + 0.20 * np.sqrt(np.clip(e, 0, 1))), H)
    bk = (x < hx - 0.075) & (x > hx - 0.20) & (np.abs(y - hy - 0.012 - 0.9 * np.clip(hx - 0.12 - x, 0, 1) ** 1.2) < 0.040 * np.clip((x - hx + 0.20) / 0.125, 0, 1) ** 0.6)
    H = np.where(bk, 0.40, H)
    H = np.where(np.hypot(x - hx + 0.045, y - hy + 0.018) < 0.013, 0.22, H)
    T_ = Image.new("L", (Q, Q), 0)
    arc(T_, "UNITED STATES OF AMERICA", 0.845, 0, 9.0, 64)
    txt = soft(np.asarray(T_, np.float32) / 255, 1.2)
    bird = soft(H > 0.19, 2)
    N_ = Image.new("L", (Q, Q), 0)
    ImageDraw.Draw(N_).text((Q * 0.5, Q * 0.828), "$20", 255, ImageFont.truetype(FONT, 124), anchor="mm")
    num = soft(np.asarray(N_, np.float32) / 255, 1.2)
    H = np.maximum(soft(H, 1.2), 0.17 * txt * (1 - np.clip(bird, 0, 1)) + 0.0)
    finish(np.maximum(H, num * 0.27), "coin_b")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    back()
    front()
    a, b = (cv2.imread(f"{OUT}/coin_{k}.png", -1).astype(np.float32) / 65535 for k in "ab")
    sh = lambda h: np.clip(0.5 + 9 * (np.roll(h, 2, 0) - np.roll(h, -2, 0) + np.roll(h, 2, 1) - np.roll(h, -2, 1)), 0, 1)   # noqa: E731
    cv2.imwrite(f"{x6.R}/renders6/sheets/coin.jpg", (np.hstack([sh(-a), sh(-b)]) * 255).astype(np.uint8))
