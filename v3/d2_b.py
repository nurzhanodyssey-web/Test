"""2D shots, part 2: Antwerp, Boston, Bangladesh Bank."""
import functools
import math
import os
import random

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from kit2 import *  # noqa: F401,F403
import kit2
from d2_a import fly, slam, star


def has(name):
    return os.path.exists(f"{kit2.PH}/{name}.jpg")


def geo(c, a, b, bend=0.18, n=60):
    """bent way between two (lon, lat) points on the current map"""
    return arc(c.ll(*a), c.ll(*b), bend, n)


# ------------------------------------------------------------------ Antwerp
@d2("antw_map")
def _(c):
    c.mcam([(-0.3, -20, 24, 128), (0.55, -14, 27, 112), (2.05, 4.75, 50.75, 11.5), (c.T + 0.5, 4.75, 50.75, 9.8)])
    t = c.w("Antwerp") + 0.25
    g = c.k(t, 0.5, "io")
    c.map({"Belgium": (MG, min(1, g * 2)), "Brazil": (MG, 1 - c.k(0.6, 0.5))}, grow={"Belgium": (4.4, 51.0, 3.5 * g)})
    A, B = (-38.53, -3.73), (4.40, 51.22)
    P = geo(c, A, B, 0.16)
    u = c.k(0.05, 1.85, "io")
    if u < 1:
        c.pin(*c.ll(*A), -1, 74, 1 - c.k(0.9, 0.3))
    e = c.dash(P, 0, 1, RED, 7, 26, 18, 1 - c.k(1.85, 0.25), u)
    if 0 < u < 0.999:
        i = min(len(P) - 2, int(u * (len(P) - 1)))
        d = np.array(P[i + 1], float) - np.array(P[i], float)
        c.lay(sprite("plane"), e[0], e[1], 0.62 + 0.25 * u, math.degrees(math.atan2(-d[1], d[0])) - 10, 1 - c.k(1.78, 0.18), (0.5, 0.5), (14, 26, 12, 0.30))
    if c.t > t + 0.2:
        c.spell("belgium", c.ll(3.65, 50.62), c.ll(5.85, 50.30), 0.42 * c.M[2] * 0.95, t + 0.25, -0.02, dt=0.04)
        x, y = c.ll(*B)
        c.pin(x, y, c.w("Belgium") - 0.25, 100)
        c.tag("antwerp", x + 4, y - 132, (190, 0, 6), c.w("Belgium") - 0.02, 62, "B", sh=0.0)
    c.vig(0.28, 0.72)


@d2("antw_photo")
def _(c):
    c.pic("antwerp", [(-0.2, 1.10, 0.52, 0.42), (c.T + 0.5, 1.24, 0.60, 0.44)], 1.10, 1.08, 1.04, kind=lambda u: u)
    c.vig(0.60, 0.55)
    t = c.w("diamond") - 0.15
    q = c.k(t, 0.5, "back")
    if c.t > t:
        x, y = W / 2 - 40, 400 + 12 * math.sin(c.t * 2.6)
        c.lay(sprite("dia"), x, y, 0.95 * q, -14 + 11 * (c.t - t), 1, (0.5, 0.5), (0, 30, 30, 0.6))
        for i, (a, b, d_) in enumerate(((-210, -70, 0.35), (200, 60, 0.75), (20, -130, 1.15), (-120, 80, 1.6))):
            u = (c.t - t - d_) / 0.6
            if 0 < u < 1:
                star(c, x + a, y + b, 150 * math.sin(math.pi * u))
    c.cap("antwerp, belgium", 0.12, True)


# ------------------------------------------------------------------ Boston
@functools.lru_cache(2)
def _shamrock():
    z = 4
    L = Image.new("RGBA", (200 * z, 220 * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)

    def heart(cx, cy, r, ang, col):
        P = []
        for i in range(60):
            t = 2 * math.pi * i / 60
            x, y = 16 * math.sin(t) ** 3, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
            y -= 17
            a = math.radians(ang)
            x, y = x * r / 17, y * r / 17
            P.append(((cx + x * math.cos(a) - y * math.sin(a)) * z, (cy + x * math.sin(a) + y * math.cos(a)) * z))
        d.polygon(P, fill=(*col, 255))
    d.line([(100 * z, 104 * z), (104 * z, 150 * z), (122 * z, 196 * z)], fill=(0, 110, 30, 255), width=11 * z, joint="curve")
    for a in (0, -118, 118):
        heart(100, 104, 44, a, (0, 158, 50))
    for a in (0, -118, 118):
        b = math.radians(a - 90)
        d.line([(100 * z, 104 * z), ((100 + 52 * math.cos(b)) * z, (104 + 52 * math.sin(b)) * z)], fill=(0, 118, 34, 255), width=3 * z)
    return L.resize((200, 220), Image.LANCZOS)


@d2("boston")
def _(c):
    c.pic("boston", [(-0.2, 1.06, 0.47, 0.56), (c.T + 0.5, 1.20, 0.62, 0.55)], 1.05, 1.10, 1.05, kind=lambda u: u)
    t = c.w("Saint") - 0.06
    g = c.k(t, 0.7, "io")
    if g > 0:                                                          # the city turns green for the feast
        A = c.arr()
        l_ = A.mean(-1, keepdims=True)
        G_ = np.concatenate([l_ * 0.30, l_ * 1.38, l_ * 0.52], -1) + np.array([0, 10, 4], np.float32)
        x = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
        m = np.clip((g * 1.5 - x) / 0.35, 0, 1)
        c.set(A + (G_ - A) * m * 0.92)
    c.vig(0.45, 0.62)
    if g > 0:
        r = random.Random(5)
        for i in range(26):
            x0, v, s, p, z = r.uniform(-60, W + 60), r.uniform(280, 470), r.uniform(0.20, 0.55), r.uniform(0, 6), r.uniform(-0.1, 1.5)
            y = -140 + v * (c.t - t - z * 0.45)
            if -150 < y < H + 150 and c.t > t:
                c.lay(_shamrock(), x0 + 36 * math.sin(c.t * 1.7 + p), y, s, 40 * math.sin(c.t * 1.3 + p * 2), 0.96, sx=0.55 + 0.45 * abs(math.cos(c.t * 2.0 + p)))
    c.text("1990", W / 2, 190, 170, WHT, "B", c.w("1990") - 0.05)
    c.cap("boston, massachusetts", 0.12, True)


def bubble(c, s, x, y, t0, size=64, tail=(-60, 120), col=(255, 255, 255), ink=(20, 20, 22), t1=None, k="R", pad=36):
    """speech bubble: centre (x, y), tail tip relative to the centre"""
    if c.t < t0:
        return
    q = c.k(t0, 0.32, "back")
    a = 1.0 if t1 is None else 1 - c.k(t1, 0.18)
    im, ax, ay = _bub(s, size, tail, col, ink, k, pad)
    c.lay(im, x + tail[0], y + tail[1], q, 0, min(1, q * 1.4) * a, (ax, ay), (8, 12, 12, 0.35))


@functools.lru_cache(60)
def _bub(s, size, tail, col, ink, k, pad):
    f = font(k, size)
    d = ImageDraw.Draw(Image.new("L", (4, 4)))
    b = d.multiline_textbbox((0, 0), s, font=f, spacing=size * 0.16, align="center")
    w, h = int(math.ceil(b[2] - b[0])) + 2 * pad + 20, int(math.ceil(b[3] - b[1])) + 2 * pad
    P = int(max(abs(tail[0]), abs(tail[1]))) + 20
    z = 2
    L = Image.new("L", ((w + 2 * P) * z, (h + 2 * P) * z), 0)
    d = ImageDraw.Draw(L)
    cx, cy = P + w / 2, P + h / 2
    d.rounded_rectangle((P * z, P * z, (P + w) * z, (P + h) * z), min(h * 0.45, 70) * z, fill=255)
    n = math.hypot(*tail) or 1
    ex, ey = tail[0] / n, tail[1] / n
    bx, by = cx + ex * w * 0.18, cy + ey * h * 0.22
    d.polygon([((bx - ey * 34) * z, (by + ex * 34) * z), ((bx + ey * 34) * z, (by - ex * 34) * z), ((cx + tail[0]) * z, (cy + tail[1]) * z)], fill=255)
    L = L.resize((w + 2 * P, h + 2 * P), Image.LANCZOS)
    im = Image.new("RGBA", L.size, (*col, 0))
    im.putalpha(L)
    ImageDraw.Draw(im).multiline_text((cx - (b[2] - b[0]) / 2 - b[0], cy - (b[3] - b[1]) / 2 - b[1]), s, font=f, fill=(*ink, 255), spacing=size * 0.16, align="center")
    return im, (cx + tail[0]) / im.width, (cy + tail[1]) / im.height


def night(c, S=None, lamps=(), k=1.0):
    """day photo -> night: dark blue grade, a few warm windows"""
    A = c.arr() / 255
    l_ = A.mean(-1, keepdims=True)
    N_ = (l_ * 0.35 + A * 0.65) ** 1.35 * np.array([0.30, 0.42, 0.72], np.float32)
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    N_ *= 0.72 + 0.35 * y
    if lamps:
        G_ = np.zeros((H // 4, W // 4), np.float32)
        I_ = np.zeros((H, W), np.float32)
        for (x0, y0, x1, y1, b) in lamps:
            a, d = S(x0, y0), S(x1, y1)
            cv2.rectangle(I_, (int(a[0]), int(a[1])), (int(d[0]), int(d[1])), b, -1)
            cv2.circle(G_, (int((a[0] + d[0]) / 8), int((a[1] + d[1]) / 8)), int(max(2, (d[0] - a[0]) / 5)), b, -1)
        I_ = cv2.GaussianBlur(I_, (0, 0), 1.6)[..., None]
        G_ = cv2.resize(cv2.GaussianBlur(G_, (0, 0), 26), (W, H))[..., None]
        w_ = np.array([1.0, 0.74, 0.36], np.float32)
        N_ = N_ + I_ * w_ * (0.35 + 1.1 * l_) + G_ * w_ * 1.6
    c.set((A + (N_ - A) * k) * 255)


@d2("gardner")
def _(c):
    S = c.pic("gardner", [(-0.2, 1.02, 0.50, 0.50), (c.T + 0.5, 1.17, 0.45, 0.56)], 0.95, 1.0, 1.02, kind=lambda u: u)
    night(c, S, [(0.372, 0.415, 0.402, 0.555, 0.85), (0.475, 0.40, 0.502, 0.53, 0.75), (0.575, 0.395, 0.592, 0.52, 0.55), (0.265, 0.78, 0.335, 0.86, 0.9)])
    c.vig(0.50, 0.58)
    t = c.w("and", 0) - 0.05
    if c.t > t:
        q = c.k(t, 0.55, "out")
        c.lay(sprite("cops"), 1500 + (1 - q) * 640, 1105, 1.15, 0, 1, (0.5, 1.0), (-20, 16, 22, 0.55))
        bubble(c, "police!\nwe got a call.", 800, 330, c.w("responding") - 0.12, 78, (400, 60))
    c.note("nobody called", 700, 640, c.w("disturbance") - 0.42, 108, 4)
    c.cap("isabella stewart gardner museum", c.w("Isabella") + 0.05, True, t1=None)


# ------------------------------------------------------------------ thirteen works
WORKS = [  # name, picture, frame w, h, x, y (centre on the wall, in wall pixels)
    ("rembrandt", "storm", 470, 590, 1500, 600), ("vermeer", "vconcert", 420, 470, 880, 560), ("rembrandt", "lady_gent", 400, 500, 2090, 580),
    ("manet", "tortoni", 250, 190, 430, 330), ("flinck", None, 380, 290, 2660, 420), ("rembrandt", None, 130, 150, 1186, 330),
    ("degas", None, 240, 170, 420, 610), ("degas", None, 230, 170, 420, 860), ("degas", None, 220, 160, 730, 920), ("degas", None, 220, 160, 1010, 920), ("degas", None, 220, 160, 2620, 730),
    ("bronze eagle", None, 170, 200, 1850, 980), ("chinese vase", None, 170, 230, 2280, 990)]


@functools.lru_cache(1)
def _green():
    """green silk wall"""
    r = np.random.default_rng(8)
    w, h = 3100, 1300
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    p = np.sin(x / 38) * np.sin(y / 52) + 0.6 * np.sin(x / 19 + 1.2) * np.sin(y / 26 + 0.4)
    p = 1 / (1 + np.exp(-p * 5))
    a = 0.80 + 0.10 * p + r.normal(size=(h, w)).astype(np.float32) * 0.016 + 0.02 * np.sin(y * 1.4)
    b = np.array([46, 82, 62], np.float32)
    A = a[..., None] * b
    A[1130:] = np.array([52, 34, 24], np.float32) * (0.9 + 0.1 * np.sin(y[1130:] / 9))[..., None]
    A[1118:1134] = (110, 78, 48)
    g = np.exp(-(((x - w / 2) / 1500) ** 2 + ((y - 430) / 620) ** 2))[..., None]
    return A * (0.55 + 0.75 * g)


@functools.lru_cache(1)
def _wall13():
    """list of (PIL RGBA framed work, x, y)"""
    O = []
    r = np.random.default_rng(2)
    for nm, pc, w, h, x, y in WORKS:
        fr = max(16, int(min(w, h) * 0.085))
        L = Image.new("RGBA", (w + 2 * fr, h + 2 * fr), (0, 0, 0, 255))
        g = np.zeros((h + 2 * fr, w + 2 * fr, 3), np.float32)
        yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]].astype(np.float32)
        e = np.minimum(np.minimum(xx, g.shape[1] - 1 - xx), np.minimum(yy, g.shape[0] - 1 - yy)) / fr
        pr_ = 0.55 + 0.45 * np.sin(np.clip(e, 0, 1) * 9.0) * np.where(yy < xx, 1, 0.8)
        g[:] = np.array([196, 152, 74], np.float32)
        g *= (0.45 + 0.6 * pr_ + r.normal(size=e.shape).astype(np.float32) * 0.03)[..., None]
        L.paste(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)), (0, 0))
        f = {"storm": f"{kit2.R}/assets/pd/storm.jpg"}.get(pc, f"{kit2.PH}/{pc}.jpg")
        if pc and os.path.exists(f):
            im = Image.open(f).convert("RGB")
            k = max(w / im.width, h / im.height)
            im = im.resize((math.ceil(im.width * k), math.ceil(im.height * k)), Image.LANCZOS)
            im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
        else:
            q = cv2.resize(r.normal(size=(12, 12)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
            im = Image.fromarray(np.clip(np.array([44, 38, 32], np.float32) + q[..., None] * 5, 0, 255).astype(np.uint8))
            d = ImageDraw.Draw(im)
            z = min(46, int(w * 0.92 / max(4, len(nm)) * 1.9))
            d.text((w / 2, h / 2), nm, font=font("R", z), fill=(222, 212, 196), anchor="mm")
        L.paste(im, (fr, fr))
        ImageDraw.Draw(L).rectangle((fr, fr, fr + w - 1, fr + h - 1), outline=(24, 16, 10), width=3)
        O.append((L, x, y))
    return O


@d2("bo_13")
def _(c):
    tv, tr, tn = c.w("Vermeer") - 0.35, c.w("Rembrandt") - 0.40, c.w("thirteen") - 0.25
    K = [(-0.2, 1560, 640, 2950), (tv - 0.15, 1540, 632, 2700), (tv + 0.75, 890, 566, 980), (tr, 880, 566, 930), (tr + 0.85, 1500, 612, 1120), (c.T + 0.8, 1500, 590, 1010)]
    x, y, lw = kit2.path(c.t, [(k[0], k[1], k[2], math.log(k[3])) for k in K])
    k = W / math.exp(lw)
    bg = _green()
    M = np.array([[k, 0, W / 2 - k * x], [0, k, H / 2 - k * y]])
    c.set(cv2.warpAffine(bg, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    order = [0, 1, 2, 3, 4, 6, 5, 7, 10, 8, 11, 9, 12]
    n = 0
    L = _wall13()
    for j, i in enumerate(order):
        t0 = tn + 0.045 * j
        if c.t < t0:
            continue
        n += 1
        q = c.k(t0, 0.26, "back")
        im, px, py = L[i]
        X, Y = (px - x) * k + W / 2, (py - y) * k + H / 2
        c.lay(im, X, Y, k * (1.25 - 0.25 * q), 0, min(1, q * 1.5), (0.5, 0.5), (6 * k, 14 * k, 14 * k + 2, 0.6))
    c.vig(0.60, 0.55)
    if c.t < tv + 0.15:
        a = 1 - c.k(tv - 0.1, 0.25)
        c.text(str(n) if n else "0", W / 2, 150, 210, WHT, "B", tn - 0.02, a, False, shadow=0.8)
    c.cap("the concert, vermeer", c.w("Vermeer") - 0.02, False, 985, 54, t1=tr + 0.12)
    c.cap("the storm on the sea of galilee, rembrandt", c.w("Rembrandt") + 0.12, False, 985, 54)


# ------------------------------------------------------------------ evidence board
@functools.lru_cache(1)
def _cork():
    r = np.random.default_rng(6)
    h, w = 1300, 2300
    a = np.zeros((h, w), np.float32)
    for s, g in ((2, 0.10), (5, 0.10), (14, 0.05), (60, 0.04)):
        a += cv2.resize(r.normal(size=(h // s + 2, w // s + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * g
    sp = (cv2.resize(r.random((h // 6, w // 6)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) > 0.93)
    A = np.array([190, 142, 92], np.float32) * (1 + a * 0.55)[..., None]
    A[sp] *= 0.72
    return np.clip(A, 0, 255).astype(np.uint8)


@functools.lru_cache(20)
def polaroid(name, w=430, h=330, cap="", tilt=0, crop=None, bw=False):
    im = Image.new("RGBA", (w + 44, h + (104 if cap else 44)), (250, 248, 242, 255))
    if name.startswith("sil"):
        p = Image.new("RGB", (w, h), (206, 208, 212))
        s = sprite("cops")
        half = s.crop((0, 0, s.width // 2 - 4, s.height)) if name == "sil0" else s.crop((s.width // 2 + 2, 0, s.width, s.height))
        half = half.crop((0, 0, half.width, int(half.height * 0.46)))
        k = h * 0.98 / half.height
        half = half.resize((int(half.width * k), int(half.height * k)), Image.LANCZOS)
        B = Image.new("RGBA", half.size, (18, 18, 22, 0))
        B.putalpha(half.getchannel("A"))
        p.paste(B, ((w - half.width) // 2, h - half.height), B)
    else:
        q = kit2.photo(name, 900) if not name.startswith("/") else np.asarray(Image.open(name).convert("RGB"))
        q = Image.fromarray(q)
        if crop:
            q = q.crop((int(crop[0] * q.width), int(crop[1] * q.height), int(crop[2] * q.width), int(crop[3] * q.height)))
        k = max(w / q.width, h / q.height)
        q = q.resize((math.ceil(q.width * k), math.ceil(q.height * k)), Image.LANCZOS)
        p = q.crop(((q.width - w) // 2, (q.height - h) // 2, (q.width - w) // 2 + w, (q.height - h) // 2 + h))
        if bw:
            p = p.convert("L").convert("RGB")
    im.paste(p, (22, 22))
    if cap:
        ImageDraw.Draw(im).text((im.width / 2, h + 60), cap, font=font("C", 60), fill=(30, 30, 40, 255), anchor="mm")
    return im


def tack(c, x, y, r=17, col=(214, 24, 26)):
    c.lay(kit2._dot((0, 0, 0)), x + 7, y + 11, r / 48, 0, 0.35)
    c.lay(kit2._dot(col), x, y, r / 50)
    c.lay(kit2._dot((255, 255, 255)), x - r * 0.3, y - r * 0.35, r / 50 * 0.32, 0, 0.75)


@d2("bo_fbi")
def _(c):
    t = c.t
    z, u, v = kit2.path(t, [(-0.2, 1.0, 960, 500), (c.w("Nobody") - 0.2, 1.05, 960, 510), (c.w("Nobody") + 0.55, 1.16, 960, 620), (c.T + 0.4, 1.20, 960, 625)])
    c.pic(_cork(), [(0, 1.02 * z, 0.5 + (u - 960) / 2300, 0.5 + (v - 540) / 1300)])

    def S(x, y):
        return (x - u) * z + W / 2, (y - v) * z + H / 2
    items = [("gardner", 400, 290, "the museum", -4, 330, 250, None), (f"{kit2.R}/assets/pd/storm.jpg", 330, 400, "rembrandt", 3, 960, 262, None),
             ("vconcert", 340, 370, "vermeer", 5, 1590, 260, None), ("sil0", 330, 320, "???", 3, 640, 790, None), ("sil1", 330, 320, "???", -4, 1290, 800, None)]
    if os.path.exists(f"{kit2.PH}/suspects.jpg"):
        items[3] = ("suspects", 330, 320, "???", 3, 640, 790, (0.0, 0.0, 0.5, 1.0))
        items[4] = ("suspects", 330, 320, "???", -4, 1290, 800, (0.5, 0.0, 1.0, 1.0))
    P = []
    for i, (n, w, h, cp, r, x, y, cr) in enumerate(items):
        t0 = 0.02 + 0.10 * i if i < 3 else 0.35 + 0.12 * (i - 3)
        q = c.k(t0, 0.35, "out")
        X, Y = S(x, y)
        if q > 0:
            c.lay(polaroid(n, w, h, cp, crop=cr), X, Y, z * (1.4 - 0.4 * q), r + (1 - q) * 14, min(1, q * 1.5), (0.5, 0.5), (10, 14, 12, 0.45))
        P.append(S(x, y - h / 2 - 36))
    for i, (a, b) in enumerate(((0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4))):       # red string
        A_, B_ = np.array(P[a]), np.array(P[b])
        q = c.k(0.55 + 0.14 * i, 0.30, "io")
        if q > 0:
            Q = [tuple(A_ + (B_ - A_) * q * j / 14 + np.array([0, 22 * z * 4 * (j / 14) * (1 - j / 14)])) for j in range(15)]
            c.line(Q, (190, 16, 20), 6, 1, True)
    for i, (X, Y) in enumerate(P):
        if c.t > (0.3 if i < 3 else 0.75):
            tack(c, X, Y, 16 * z)
    tn = c.w("Nobody") - 0.05
    for i, k in enumerate((3, 4)):
        X, Y = S(items[k][5], items[k][6] - 40)
        c.text("?", X, Y, 260 * z, RED, "B", tn + 0.16 * i, shadow=0.5)
    slam(c, "0 ARRESTS", *S(966, 745), 128, c.w("charged") - 0.12, -8)
    c.vig(0.55, 0.55)


# ------------------------------------------------------------------ Bangladesh Bank
@d2("bd_dhaka")
def _(c):
    S = c.pic("bbank", [(-0.2, 1.04, 0.44, 0.56), (c.T + 0.5, 1.22, 0.53, 0.38)], 1.10, 1.05, 1.03)
    c.vig(0.45, 0.60)
    a, b = S(0.375, -0.02), S(0.585, 0.50)
    c.circle((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2, (b[1] - a[1]) / 2, c.w("central") - 0.1, 0.5, RED, 12, 2)
    c.cap("bangladesh bank, dhaka", 0.15, True)


@functools.lru_cache(1)
def _env():
    z = 3
    L = Image.new("RGBA", (200 * z, 140 * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, 200 * z - 1, 140 * z - 1), 10 * z, fill=(246, 240, 226, 255), outline=(170, 158, 134, 255), width=3 * z)
    d.line([(4 * z, 134 * z), (78 * z, 66 * z)], fill=(190, 178, 154, 255), width=3 * z)
    d.line([(196 * z, 134 * z), (122 * z, 66 * z)], fill=(190, 178, 154, 255), width=3 * z)
    d.polygon([(4 * z, 6 * z), (196 * z, 6 * z), (100 * z, 84 * z)], fill=(255, 250, 238, 255), outline=(180, 168, 144, 255))
    d.line([(4 * z, 6 * z), (100 * z, 84 * z), (196 * z, 6 * z)], fill=(180, 168, 144, 255), width=3 * z, joint="curve")
    d.ellipse((84 * z, 62 * z, 116 * z, 94 * z), fill=(196, 24, 28, 255))
    d.text((100 * z, 78 * z), "$", font=font("B", 26 * z), fill=(255, 255, 255, 255), anchor="mm")
    return L.resize((200, 140), Image.LANCZOS)


@functools.lru_cache(4)
def _cal(day):
    z = 2
    w, h = 330, 330
    L = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w * z - 1, h * z - 1), 30 * z, fill=(255, 255, 255, 255))
    d.rounded_rectangle((0, 0, w * z - 1, 110 * z), 30 * z, fill=(222, 26, 30, 255))
    d.rectangle((0, 70 * z, w * z, 110 * z), fill=(222, 26, 30, 255))
    d.text((w / 2 * z, 56 * z), "february 2016", font=font("B", 38 * z), fill=(255, 255, 255, 255), anchor="mm")
    d.text((w / 2 * z, 206 * z), day[1], font=font("B", 150 * z), fill=(24, 24, 28, 255), anchor="mm")
    d.text((w / 2 * z, 294 * z), day[0], font=font("B", 40 * z), fill=(222, 26, 30, 255) if day[0] == "friday" else (90, 92, 100, 255), anchor="mm")
    return L.resize((w, h), Image.LANCZOS)


@d2("bd_map")
def _(c):
    tp = c.w("Federal") - 0.12
    if c.t < tp:
        ts = c.w("they") - 0.05
        c.mcam([(-0.2, 90.3, 23.6, 15), (ts - 0.35, 90.3, 23.7, 13), (ts + 0.95, 8, 36, 205), (tp + 0.6, 6, 36, 198)])
        g = c.k(0.02, 0.5, "io")
        u = c.k(ts + 0.45, 0.4)
        c.map({"Bangladesh": (MG, min(1, g * 2)), "United States of America": (MB, u)}, grow={"Bangladesh": (90.4, 23.7, 7 * g)})
        x, y = c.ll(90.41, 23.72)
        f = 1 - c.k(ts, 0.25)
        if f > 0:
            c.spell("bangladesh", c.ll(88.75, 24.9), c.ll(91.35, 24.35), 0.38 * c.M[2] * 0.9, 0.10, -0.03, dt=0.03, al=f)
            c.pin(x, y, -1, 92, f)
            c.tag("dhaka", x - 112, y - 34, (190, 0, 6), 0.05, 58, "B", a=f, sh=0.0)
            tw = c.w("weekend") - 0.35
            q, fl = c.k(c.w("Thursday") - 0.25, 0.4, "back"), c.k(tw, 0.36, "io")
            d_ = _cal(("thursday", "4")) if fl < 0.5 else _cal(("friday", "5"))
            xc = max(1650, x + 650)
            c.lay(d_, xc, 500, 1.18 * q, 3, f, (0.5, 0.5), (10, 18, 16, 0.4), sx=max(0.03, abs(math.cos(math.pi * fl))))
            c.text("weekend", xc, 772, 72, RED, "B", tw + 0.32, f, shadow=0.0)
        A, B = (90.41, 23.72), (-74.0, 40.7)
        P = arc(c.ll(*A), c.ll(*B), 0.20, 60)
        t0 = c.w("send") - 0.10
        q = c.k(t0, 0.5, "io")
        c.dash(P, 0, 1, (120, 130, 150), 5, 14, 14, 0.8, q)
        n = 0
        for i in range(35):
            e = (c.t - t0 - 0.02 - 0.036 * i) / 0.95
            if e > 0:
                n += 1
            if 0 < e < 1:
                w_ = ease(e, "io")
                j = min(len(P) - 2, int(w_ * (len(P) - 1)))
                p = np.array(P[j]) + (np.array(P[j + 1]) - np.array(P[j])) * (w_ * (len(P) - 1) - j)
                c.lay(_env(), p[0], p[1] + 10 * math.sin(i * 2.4), 0.52 + 0.16 * math.sin(math.pi * e), 8 * math.sin(i * 1.7 + c.t * 4), min(1, e * 8, (1 - e) * 8), (0.5, 0.5), (4, 8, 6, 0.35))
        if c.t > ts + 0.4:
            a = c.k(ts + 0.5, 0.25)
            for (lo, la), nm, dx in ((A, "dhaka", 0), (B, "new york", 0)):
                X, Y = c.ll(lo, la)
                c.pin(X, Y, ts + 0.4, 78, a)
                c.tag(nm, X + dx, Y + 38, (30, 40, 60), ts + 0.6, 46, "B", sh=0.0)
        if n:
            c.text(str(n), W / 2 + 60, 800, 220, RED, "B", None, shadow=0.0)
            c.text("payment orders", W / 2 + 60, 938, 66, (40, 46, 60), "R", c.w("payment") - 0.1, shadow=0.0)
        c.vig(0.28, 0.72)
        return
    S = c.pic("frbny2", [(tp, 1.03, 0.42, 0.60), (c.T + 0.5, 1.15, 0.44, 0.50)], 1.02, 1.0, 1.05, kind=lambda u: u)
    c.vig(0.50, 0.58)
    c.cap("federal reserve bank of new york", tp + 0.08, True)


@functools.lru_cache(1)
def _order():
    """payment order form (invented)"""
    w, h = 1700, 1250
    im = kit2.paper(w, h, (248, 247, 242), 21, 0.5, 0.05).copy()
    d = ImageDraw.Draw(im)
    ink = (34, 36, 44)
    d.rectangle((60, 60, w - 60, h - 60), outline=(120, 126, 140), width=4)
    d.text((110, 100), "PAYMENT ORDER", font=font("B", 84), fill=ink)
    d.text((w - 110, 116), "5 of 35", font=font("R", 62), fill=(120, 126, 140), anchor="ra")
    d.line((60, 226, w - 60, 226), fill=(120, 126, 140), width=4)
    B = {}
    for i, (a, b) in enumerate((("FROM", "Bangladesh Bank, Dhaka"), ("PAY THROUGH", "Federal Reserve Bank of New York"), ("AMOUNT", "USD 20,000,000.00"), ("PAY TO", "Shalika Fandation"), ("COUNTRY", "Sri Lanka"))):
        y = 262 + i * 178
        d.text((110, y), a, font=font("B", 38), fill=(140, 146, 160))
        d.text((110, y + 50), b, font=font("T", 84), fill=ink)
        if i < 4:
            d.line((60, y + 164, w - 60, y + 164), fill=(200, 204, 212), width=3)
        if i == 3:
            f = font("T", 84)
            x0 = 110 + d.textlength("Shalika ", font=f)
            B["fan"] = (x0, y + 50, x0 + d.textlength("Fandation", font=f), y + 134)
    return np.asarray(im), B


@d2("bd_typo")
def _(c):
    pg, B = _order()
    h, w = pg.shape[:2]
    fx, fy = (B["fan"][0] + B["fan"][2]) / 2, (B["fan"][1] + B["fan"][3]) / 2
    x, y, lw = kit2.path(c.t, [(-0.2, 850, 560, math.log(2150)), (c.w("fandation") - 0.15, 830, 600, math.log(1950)), (c.w("fandation") + 0.55, fx + 60, fy - 10, math.log(1080)), (c.w("suspicious") - 0.4, fx + 70, fy - 14, math.log(1000)), (c.w("suspicious") + 0.25, 860, 640, math.log(1900)), (c.T + 0.5, 860, 640, math.log(1850))])
    k = W / math.exp(lw)
    M = np.array([[k, 0, W / 2 - k * x], [0, k, H / 2 - k * y]])
    bg = np.zeros((H, W, 3), np.float32) + np.array([66, 74, 92], np.float32)
    o = cv2.warpAffine(pg, M, (W, H), flags=cv2.INTER_LINEAR if k <= 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    m = cv2.warpAffine(np.full((h, w), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    s = cv2.GaussianBlur(m, (0, 0), 16)
    s = np.roll(np.roll(s, 16, 0), 10, 1)
    bg *= (1 - 0.55 * s)[..., None]
    c.set(bg + (o - bg) * m[..., None])

    def S(a, b):
        return (a - x) * k + W / 2, (b - y) * k + H / 2
    a, b = S(B["fan"][0], B["fan"][1]), S(B["fan"][2], B["fan"][3])
    c.circle((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 4 * k, (b[0] - a[0]) / 2 + 40 * k, 74 * k, c.w("fandation") - 0.02, 0.5, RED, 12 * k ** 0.5, 5)
    q = S(B["fan"][0] + 40, B["fan"][1])
    if c.t > c.w("foundation") - 0.1:
        c.note("foundation", S(fx + 306, 0)[0], S(0, fy - 128)[1], c.w("foundation") - 0.06, 84 * k if k < 1.4 else 92 * k, 3)
        p0, p1 = S(B["fan"][2] - 10, fy - 70), S(fx + 160, fy - 100)
        c.marker([p0, ((p0[0] + p1[0]) / 2 + 12, p1[1] + 8), p1], c.w("foundation") + 0.35, 0.25, RED, 8)
    if c.t > c.w("suspicious") - 0.15:
        slam(c, "HOLD ON", *S(1240, 520), 190, c.w("suspicious") + 0.02, -10)
    c.vig(0.50, 0.58)


@d2("bd_fbi")
def _(c):
    t1, t2 = c.w("traced") - 0.12, c.w("North") - 0.10
    if c.t < t1:
        c.pic("fbihq", [(-0.2, 1.04, 0.50, 0.42), (t1 + 0.5, 1.16, 0.50, 0.36)], 0.95, 0.98, 1.04, kind=lambda u: u)
        c.vig(0.50, 0.58)
        c.cap("fbi headquarters, washington, d.c.", 0.08, True)
        return
    if c.t < t2:
        c.mcam([(t1 - 0.2, 104, 20, 92), (t1 + 0.85, 109, 22, 78), (t2 - 0.35, 125.8, 37.6, 34), (t2 + 0.3, 126, 37.8, 30)])
        g = c.k(c.w("hackers") - 0.3, 0.5, "io")
        c.map({"Bangladesh": (MG, 1.0), "North Korea": (MR, min(1, 2 * g))}, grow={"North Korea": (127, 40, 9 * g)})
        way = [(90.41, 23.72), (79.9, 7.0), (121.0, 14.6), (113.55, 22.2), (125.75, 39.02)]
        Q = []
        for i in range(len(way) - 1):
            Q += [tuple(p) for p in arc(c.ll(*way[i]), c.ll(*way[i + 1]), (0.12, -0.16, 0.18, -0.14)[i], 26)][(1 if i else 0):]
        e = c.dash(Q, t1 + 0.05, 1.35, RED, 8, 24, 14)
        for i, p in enumerate(way[:-1]):
            if c.t > t1 + 0.05 + 1.2 * i / 4:
                c.lay(kit2._dot((226, 22, 28)), *c.ll(*p), 0.26 * c.k(t1 + 0.05 + 1.2 * i / 4, 0.3, "back"))
        x, y = c.ll(126.6, 39.6)
        hk = sprite("hacker")
        hk = _hkcrop()
        c.hop(hk, x + 10, y + 120, c.w("hackers") - 0.05, 0.62, 0, 0.45, "pop", anchor=(0.5, 1.0))
        c.vig(0.28, 0.72)
        return
    c.pic("kimsq", [(t2, 1.05, 0.56, 0.34), (c.T + 0.5, 1.16, 0.54, 0.32)], 1.02, 1.0, 1.04, kind=lambda u: u)
    c.vig(0.50, 0.58)
    c.cap("pyongyang, north korea", t2 + 0.06, True)


@functools.lru_cache(1)
def _hkcrop():
    s = sprite("hacker")
    return s.crop((0, 0, s.width, int(s.height * 0.645)))
