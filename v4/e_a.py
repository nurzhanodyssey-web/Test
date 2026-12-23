"""Flat shots of video 4: notes, maps, screens and papers."""
import functools
import math
import random

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from kit2 import *  # noqa: F401,F403
import kit2
from d2_a import slam, star  # noqa: F401
from ov3 import font

INK = (30, 34, 44)
R_ = (214, 26, 32)
G_ = (0, 150, 62)
MF = lambda v: f"${v / 1e6:.1f} million"  # noqa: E731


def yy_xx():
    return np.mgrid[0:H, 0:W].astype(np.float32)


# ------------------------------------------------------------------ the number to remember
@functools.lru_cache(2)
def sticky():
    w, h = 900, 640
    P = paper(w, h, (255, 226, 92), 5, 0.7, 0.05).convert("RGBA")
    d = ImageDraw.Draw(P)
    d.text((w / 2, 128), "struck by lightning", font=font("R", 62), fill=(70, 56, 20), anchor="mm")
    d.text((w / 2, 312), "1 in 15,000", font=font("B", 148), fill=(24, 22, 26), anchor="mm")
    d.text((w / 2, 486), "once in a lifetime", font=font("R", 56), fill=(110, 90, 36), anchor="mm")
    m = Image.new("L", (w, h), 255)
    md = ImageDraw.Draw(m)
    md.polygon([(w, h), (w - 120, h), (w, h - 104)], fill=0)
    P.putalpha(m)
    d = ImageDraw.Draw(P)
    d.polygon([(w - 120, h - 1), (w - 1, h - 104), (w - 108, h - 96)], fill=(214, 180, 54, 255))
    return P


def pinhead(c, x, y, s=1.0):
    z = 3
    r = int(44 * s)
    im = Image.new("RGBA", (r * 2 * z, r * 2 * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, r * 2 * z - 1, r * 2 * z - 1), fill=(178, 14, 20, 255))
    d.ellipse((r * z * 0.26, r * z * 0.18, r * z * 1.46, r * z * 1.38), fill=(232, 44, 48, 255))
    d.ellipse((r * z * 0.46, r * z * 0.36, r * z * 0.86, r * z * 0.72), fill=(255, 190, 186, 255))
    c.lay(im.resize((r * 2, r * 2), Image.BOX), x, y, 1, 0, 1, (0.5, 0.5), (8, 14, 10, 0.4))


@d2("cl_rem")
def _(c):
    kit2.lightbg(c, 0.55)
    t1, t2 = c.w("number"), c.w("later")
    q = c.k(0.02, 0.4, "back")
    g = c.k(t2 - 0.25, 0.75, "io")
    x, y = 960 + g * 620, 540 - g * 330 - (1 - q) * 700
    s = (1.04 + 0.03 * c.t) * (1 - 0.62 * g)
    c.lay(sticky(), x, y, s, -3 + 9 * g + 0.8 * math.sin(2 * c.t), 1, (0.5, 0.5), (14, 26, 22, 0.42))
    if g < 0.02:
        c.circle(960, 530, 470, 130, t1 - 0.12, 0.5, R_, 13)
    if c.t > 0.3:
        pinhead(c, x + 3 * s, y - 280 * s, max(0.55, s))
    if g > 0.02:
        c.text("we'll need it later", 880, 600, 110, INK, "B", t2 - 0.12, shadow=0.0)


def bolt_icon(c, x, y, s, a=1.0, col=(255, 206, 40)):
    if s < 3:                                                            # the pop-in starts from nothing
        return
    P = [(0.12, -1.0), (-0.42, 0.12), (-0.06, 0.12), (-0.22, 1.0), (0.46, -0.22), (0.08, -0.22), (0.34, -1.0)]
    z = 3
    n = int(s * 1.3)
    im = Image.new("RGBA", (n * 2, n * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p = [(n + u * s, n + v * s) for u, v in P]
    d.polygon(p, fill=(*col, 255), outline=(40, 32, 10, 255), width=max(3, int(s * 0.035)))
    c.lay(im, x, y, 1.0, 0, a, (0.5, 0.5), (8, 16, 14, 0.4))


@d2("rs_rem")
def _(c):
    kit2.lightbg(c, 0.55)
    t0, t1 = c.w("remember"), c.w("One")
    q = c.k(t0 - 0.12, 0.55, "back")
    x, y = 1580 - 620 * q, 210 + 330 * q
    s = 0.40 + 0.66 * q + 0.02 * c.t
    rot = 7 - 10 * q + 0.8 * math.sin(2 * c.t)
    c.lay(sticky(), x, y, s, rot, c.k(0.0, 0.15), (0.5, 0.5), (14, 26, 22, 0.42))
    pinhead(c, x + 3 * s, y - 280 * s, max(0.55, s))
    for k, (bx, d_) in enumerate(((285, 0.12), (1640, 0.26))):
        b = c.k(c.w("lightning") + d_ - 0.12, 0.3, "back")
        if b > 0:
            bolt_icon(c, bx, 520 - (1 - b) * 240, 230 * (0.7 + 0.3 * b), min(1, b * 2))
    f = math.exp(-((c.t - c.w("lightning") - 0.10) / 0.09) ** 2)
    if f > 0.02:
        c.shade(0.75 * f, (255, 255, 255))
    if q > 0.98:
        c.circle(960, 530, 480, 135, t1 - 0.05, 0.5, R_, 13)


# ------------------------------------------------------------------ the heart that stopped
def beat(u):
    """one heart beat, u = 0..1"""
    g = lambda m, s, a: a * math.exp(-((u - m) / s) ** 2)  # noqa: E731
    return g(0.18, 0.030, 0.16) + g(0.285, 0.010, -0.16) + g(0.32, 0.013, 1.0) + g(0.355, 0.012, -0.30) + g(0.56, 0.045, 0.26)


@d2("bl_ecg")
def _(c):
    y, x = yy_xx()
    A = np.empty((H, W, 3), np.float32)
    A[:] = (5, 14, 12)
    A += np.exp(-(((x - 960) / 1000) ** 2 + ((y - 520) / 560) ** 2))[..., None] * np.array([4, 20, 15], np.float32)
    g = ((x % 60 < 1.6) | (y % 60 < 1.6)).astype(np.float32) * 0.5 + ((x % 300 < 2.4) | (y % 300 < 2.4)).astype(np.float32) * 0.5
    A += g[..., None] * np.array([6, 38, 28], np.float32)
    ts, tm, td = c.w("stopped"), c.w("fourteen"), c.w("clinically")
    v, y0, xh = 560.0, 560, 1500
    P = 0.72

    def sig(t):
        if t > ts + 0.10:
            return 0.0
        return beat((t % P) / P) * (1 if t < ts - 0.42 else 0.55)
    X = np.arange(0, xh, 2.0)
    Y = np.array([y0 - 250 * sig(c.t - (xh - q) / v) for q in X])
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).line([(float(a), float(b)) for a, b in zip(X, Y)], fill=255, width=9, joint="curve")
    flat = c.t > ts + 0.10
    col = np.array((255, 62, 54) if flat else (60, 255, 150), np.float32)
    f = np.clip((x - 40) / 900, 0.05, 1)[..., None]
    for bl, k in ((0, 1.0), (7, 0.9), (26, 0.8)):
        L = np.asarray(m if not bl else m.filter(ImageFilter.GaussianBlur(bl)), np.float32)[..., None] / 255
        A += L * col * k * f
    r = np.hypot(x - xh, y - Y[-1])
    A += (np.exp(-(r / 13) ** 2) * 1.2 + np.exp(-(r / 60) ** 2) * 0.45)[..., None] * (col * 0.6 + 100)
    c.set(np.clip(A, 0, 255))
    hr = 0 if flat else 84
    pc = (255, 74, 64) if flat else (70, 255, 160)
    c.text("heart rate", 1880, 120, 46, (150, 178, 170), "R", None, 1, False, 0, "r", shadow=0.0)
    c.text(str(hr), 1880, 238, 190, pc, "B", None, 1 if not flat or math.sin(c.t * 9) > -0.3 else 0.35, False, 0, "r", shadow=0.0)
    if c.t < tm - 0.35:
        c.text("late 1990s", 90, 150, 104, WHT, "B", 0.1, anchor="l", shadow=0.0, t1=tm - 0.55)
    else:
        u = min(1.0, max(0.0, (c.t - tm + 0.3) / 1.25))
        q = int(14 * 60 * (1 - (1 - u) ** 1.7)) + (int((c.t - tm - 0.95) * 24) if u >= 1 else 0)
        c.timer(f"{q // 60:02d}:{q % 60:02d}", 960, 268, 190, tm - 0.35)
    if c.t > td - 0.08:
        c.text("clinically dead", 960, 850, 150, (255, 255, 255), "B", td - 0.08)
    c.vig(0.45, 0.70)


# ------------------------------------------------------------------ Texas
TX = [(-103.04, 36.50), (-100.00, 36.50), (-100.00, 34.56), (-99.2, 34.33), (-98.6, 34.16), (-98.1, 34.13), (-97.6, 33.90), (-97.1, 33.80), (-96.6, 33.87), (-96.0, 33.72), (-95.3, 33.90), (-94.5, 33.65), (-94.04, 33.55), (-94.04, 31.99), (-93.82, 31.6), (-93.55, 31.18), (-93.70, 30.6), (-93.72, 30.05), (-93.84, 29.71),
      (-94.4, 29.60), (-94.78, 29.33), (-95.3, 28.92), (-96.1, 28.50), (-96.8, 28.15), (-97.2, 27.65), (-97.38, 27.1), (-97.35, 26.4), (-97.15, 25.96), (-97.6, 25.90), (-98.2, 26.06), (-99.1, 26.40), (-99.45, 27.03), (-99.52, 27.55), (-100.1, 28.15), (-100.5, 28.75), (-101.0, 29.38), (-101.4, 29.77), (-102.3, 29.88), (-102.7, 29.68), (-103.15, 28.98), (-103.9, 29.28), (-104.5, 29.65), (-104.9, 30.58), (-105.6, 31.08), (-106.45, 31.76), (-106.62, 32.00), (-103.06, 32.00)]


def scratch(w, h, txt, yr):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=(255, 252, 240, 255), outline=(170, 30, 34, 255), width=9)
    d.rounded_rectangle((0, 0, w - 1, 92), 22, fill=(206, 30, 36, 255))
    d.rectangle((0, 60, w - 1, 92), fill=(206, 30, 36, 255))
    d.text((w / 2, 46), yr, font=font("B", 62), fill=(255, 255, 255), anchor="mm")
    d.text((w / 2, 92 + (h - 92) / 2), txt, font=font("B", 74), fill=(0, 140, 56), anchor="mm")
    return im


@d2("jo_tx")
def _(c):
    tf, tp, tx, tm, tw = c.w("four"), c.w("prizes"), c.w("Texas"), c.w("more"), c.w("twenty")
    c.mcam([(-0.3, -97, 39, 62), (0.9, -99.5, 33.2, 31), (tf + 0.1, -99.9, 32.6, 30), (tf + 0.9, -99.9, 32.5, 36), (c.T + 0.5, -99.7, 32.5, 33.5)])
    c.map({"United States of America": (236, 224, 200)})
    P = [c.ll(a, b) for a, b in TX]
    q = c.k(0.5, 0.6)
    m = Image.new("L", (W * 2, H * 2), 0)
    ImageDraw.Draw(m).polygon([(a * 2, b * 2) for a, b in P], fill=255)
    m = m.resize((W, H), Image.BOX)
    Z = Image.new("RGBA", (W, H), (222, 62, 48, 255))
    Z.putalpha(m.point(lambda v: int(v * 0.92 * q)))
    c.im.alpha_composite(Z)
    c.line(P + P[:1], (130, 20, 20), 5, q)
    c.text("1993 – 2010", 960, 118, 118, INK, "B", 0.15, shadow=0.0, t1=tm - 0.05)
    a, b = c.ll(-99.0, 31.4), None
    c.text("TEXAS", a[0], a[1] + 10, 92, (255, 240, 226), "B", 0.75, shadow=0.0, t1=tf - 0.1)
    D_ = [("1993", "$5.4M", 330, 330), ("2006", "$2M", 1590, 330), ("2008", "$3M", 330, 770), ("2010", "$10M", 1590, 770)]
    for k, (yr, v, X, Y) in enumerate(D_):
        t = tf - 0.08 + 0.36 * k
        if c.t < t:
            continue
        u = c.k(t, 0.4, "back")
        g = c.ll(-99.4, 31.2)
        c.lay(scratch(360, 250, v, yr), g[0] + (X - g[0]) * u, g[1] + (Y - g[1]) * u, 0.4 + 0.62 * u, (-5, 4, 4, -5)[k] + 0.9 * math.sin(2 * c.t + k), min(1, u * 2), (0.5, 0.5), (10, 18, 16, 0.4))
    if c.t > tm - 0.1:
        v = 20.4e6 * ease((c.t - tm) / max(0.6, tw + 0.35 - tm), "out")
        c.rect(960 - 430, 96, 960 + 430, 270, (18, 20, 26), 0.92 * c.k(tm - 0.1, 0.2), 24, 0.3)
        c.text(MF(v), 960, 184, 122, (70, 235, 120), "B", tm - 0.1, shadow=0.0)
    c.foot("prizes as reported by the Texas press", 0.4)


@d2("jo_home")
def _(c):
    A = np.empty((H, W, 3), np.float32)
    A[:] = (34, 70, 58)
    r = np.random.default_rng(3)
    for s, k in ((40, 5.0), (160, 8.0), (420, 9.0)):
        n = r.normal(size=(H // s + 3, W // s + 3)).astype(np.float32)
        A += cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * k
    c.set(np.clip(A, 0, 255))
    ch = (244, 246, 238)
    for k, (t, x, y, s, rot) in enumerate((("63 x 10 = 630", 330, 170, 66, 4), ("store 1:  3 000", 1580, 200, 62, -5), ("store 2:  5 000", 1610, 290, 62, -5), ("where? when?", 340, 900, 70, -4), ("unclaimed: 1 !", 1560, 880, 78, 5), ("63 weeks?", 960, 120, 58, 1))):
        c.note(t, x, y, 0.02 + 0.10 * k, s, rot, (176, 206, 192))
    for k in range(17):
        x = 700 + 34 * (k % 5) + 230 * (k // 5)
        if c.t > 0.2 + 0.03 * k:
            c.line([(x, 960), (x + 6, 1020)] if k % 5 < 4 else [(x - 150, 1010), (x - 10, 968)], (176, 206, 192), 6, 0.9)
    t1, t2 = c.w("luck"), c.w("homework")
    c.text("LUCK", 960, 420, 250, ch, "B", c.w("maybe") - 0.05, shadow=0.0)
    c.marker([(650, 470), (960, 415), (1275, 372)], t1 + 0.18, 0.25, (240, 70, 60), 26)
    c.text("HOMEWORK", 960, 700, 210, (255, 224, 96), "B", t2 - 0.08, shadow=0.0)
    c.marker([(420, 838), (960, 822), (1500, 842)], t2 + 0.25, 0.3, (255, 224, 96), 14)
    c.vig(0.45, 0.66)


# ------------------------------------------------------------------ Vesna
@functools.lru_cache(4)
def crew(stage):
    w, h = 1080, 1240
    P = paper(w, h, (238, 230, 208), 9, 1.0, 0.12).convert("RGBA")
    d = ImageDraw.Draw(P)
    d.text((w / 2, 118), "CREW LIST", font=font("NB", 104), fill=(30, 30, 40), anchor="mm")
    d.text((w / 2, 206), "26 january 1972", font=font("N", 54), fill=(90, 84, 80), anchor="mm")
    d.line((80, 262, w - 80, 262), fill=(60, 56, 56), width=5)
    for k in range(6):
        y = 350 + 132 * k
        d.line((80, y + 58, w - 80, y + 58), fill=(170, 160, 140), width=3)
        if k != 3:
            r = random.Random(k)
            d.rounded_rectangle((110, y - 24, 110 + r.randint(330, 520), y + 24), 6, fill=(74, 70, 70))
            d.rounded_rectangle((760, y - 18, 760 + r.randint(130, 210), y + 18), 6, fill=(150, 142, 128))
        else:
            d.text((110, y), "Vesna", font=font("NB", 84), fill=(30, 30, 40), anchor="lm")
            if stage == 0:
                d.text((370, y), "N.", font=font("NB", 84), fill=(30, 30, 40), anchor="lm")
            d.text((760, y), "stewardess", font=font("N", 54), fill=(90, 84, 80), anchor="lm")
    return P


@d2("vs_list")
def _(c):
    A = np.empty((H, W, 3), np.float32)
    A[:] = (92, 66, 48)
    r = np.random.default_rng(8)
    n = cv2.resize(r.normal(size=(H // 3, 9)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 3), (W, H)) + cv2.resize(r.normal(size=(60, 4)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 1.6
    c.set(np.clip(A * (1 + 0.05 * n[..., None]), 0, 255))
    c.vig(0.60, 0.60)
    tn, tm, ta = c.w("supposed"), c.w("mixed"), c.w("another")
    z = 1.0 + 0.05 * c.t / c.T + 0.20 * c.k(tn - 0.3, 1.0, "io")
    q = c.k(0.0, 0.5, "back")
    X, Y = 720, 520 + (1 - q) * 500 - 130 * (z - 1)
    c.lay(crew(0), X, Y, 0.80 * z, -1.6, 1, (0.5, 0.5), (18, 30, 26, 0.5))
    s = 0.80 * z
    ly = Y + (350 + 132 * 3 - 620) * s
    lx = X - 540 * s
    c.circle(lx + 350 * s, ly + 6, 330 * s, 74 * s, c.w("Vesna") + 0.05, 0.45, R_, 10)
    c.lay(photo_card(), 1500, 560 + (1 - c.k(0.35, 0.5, "back")) * 700, 1.0, 4 + 0.8 * math.sin(1.8 * c.t), 1, (0.5, 0.5), (14, 24, 22, 0.5))
    c.text("not on the list", 1606, 150, 68, WHT, "B", tn - 0.05, shadow=0.8, t1=tm - 0.1)
    if c.t > tm - 0.1:
        c.text("Vesna = Vesna ?", 1612, 150, 66, WHT, "B", tm - 0.1, shadow=0.8)
    if c.t > ta - 0.2:
        c.marker([(lx + 360 * s, ly + 22), (lx + 470 * s, ly - 16)], ta - 0.2, 0.15, R_, 13)
        c.note("Vulovic", lx + 560 * s, ly - 74 * s, ta - 0.05, 104 * s, 4)


@functools.lru_cache(1)
def photo_card():
    """drawn stewardess, no real portrait"""
    w, h = 520, 640
    P = Image.new("RGBA", (w * 2, h * 2), (250, 248, 242, 255))
    d = ImageDraw.Draw(P)
    q = 2
    d.rectangle((34 * q, 34 * q, (w - 34) * q, 520 * q), fill=(158, 194, 216, 255))
    d.pieslice((110 * q, 380 * q, 410 * q, 760 * q), 180, 360, fill=(34, 60, 124, 255))
    d.rectangle((226 * q, 330 * q, 294 * q, 412 * q), fill=(226, 178, 148, 255))
    d.polygon([(200 * q, 402 * q), (260 * q, 470 * q), (320 * q, 402 * q), (294 * q, 384 * q), (226 * q, 384 * q)], fill=(250, 250, 250, 255))
    d.ellipse((150 * q, 122 * q, 370 * q, 396 * q), fill=(204, 160, 84, 255))
    d.ellipse((178 * q, 160 * q, 342 * q, 366 * q), fill=(240, 198, 168, 255))
    d.pieslice((166 * q, 128 * q, 354 * q, 290 * q), 180, 360, fill=(214, 172, 94, 255))
    d.rounded_rectangle((188 * q, 92 * q, 338 * q, 152 * q), 18 * q, fill=(34, 60, 124, 255))
    d.ellipse((250 * q, 104 * q, 276 * q, 130 * q), fill=(236, 200, 92, 255))
    for x in (224, 296):
        d.ellipse(((x - 11) * q, 252 * q, (x + 11) * q, 274 * q), fill=(44, 40, 46, 255))
        d.arc(((x - 24) * q, 222 * q, (x + 24) * q, 256 * q), 200, 340, fill=(150, 108, 56, 255), width=5 * q)
    d.arc((226 * q, 286 * q, 294 * q, 332 * q), 20, 160, fill=(190, 52, 60, 255), width=7 * q)
    d.rectangle((34 * q, 520 * q, (w - 34) * q, 522 * q), fill=(250, 248, 242, 255))
    d.rectangle((0, 520 * q, w * q, h * q), fill=(250, 248, 242, 255))
    d.text((w * q / 2, 564 * q), "Vesna Vulović, 22", font=font("B", 44 * q), fill=(30, 32, 40), anchor="mm")
    d.text((w * q / 2, 608 * q), "stewardess", font=font("R", 32 * q), fill=(120, 116, 112), anchor="mm")
    return P.resize((w, h), Image.LANCZOS)


def plane_icon(s, col=(30, 40, 70)):
    P = [(1.0, 0), (0.86, -0.09), (0.30, -0.10), (-0.12, -0.80), (-0.30, -0.80), (-0.10, -0.10), (-0.66, -0.09), (-0.84, -0.32), (-0.96, -0.32), (-0.88, 0)]
    P = P + [(x, -y) for x, y in P[::-1]]
    n = int(s * 1.1) * 2
    im = Image.new("RGBA", (n * 2, n * 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(n + x * s * 2, n + y * s * 2) for x, y in P], fill=(*col, 255))
    return im.resize((n, n), Image.LANCZOS)


@d2("vs_map")
def _(c):
    te, tk = c.w("explosion"), c.w("everyone")
    boom = (14.45, 50.85)
    A0, B0 = (12.65, 55.62), (15.97, 45.74)
    c.mcam([(-0.3, 14.0, 52.0, 25), (te, 15.4, 50.6, 17), (tk, 16.6, 49.2, 15.5), (c.T + 0.5, 16.8, 49.0, 15)])
    g = c.k(0.12, 0.5)
    c.map({"Czechia": ((222, 62, 48), 0.92 * g), "Slovakia": ((222, 62, 48), 0.92 * g)})
    a, b, m = c.ll(*A0), c.ll(*B0), c.ll(*boom)
    c.dash([a, m], 0.0, 1, (40, 60, 120), 8, upto=min(1, max(0, (c.t + 0.4) / (te + 0.4))))
    x, y = c.ll(16.75, 49.35)
    c.text("CZECHOSLOVAKIA", x, y, 68, (255, 240, 226), "B", 0.25, shadow=0.0)
    c.tag("copenhagen", a[0] + 180, a[1] + 6, INK, 0.05, 50, "B", sh=0.0)
    if c.t < te:
        u = min(1, max(0, (c.t + 0.4) / (te + 0.4)))
        ang = -math.degrees(math.atan2(m[1] - a[1], m[0] - a[0]))
        c.lay(plane_icon(64), a[0] + (m[0] - a[0]) * u, a[1] + (m[1] - a[1]) * u, 1.0, ang, 1, (0.5, 0.5), (6, 12, 8, 0.35))
    else:
        q = c.k(te, 0.25, "back")
        for col, r0, r1 in (((214, 40, 20), 150, 78), ((255, 158, 30), 108, 56), ((255, 240, 170), 62, 34)):
            n = 12
            P = [(m[0] + (r0 if j % 2 == 0 else r1) * q * (1 + 0.05 * math.sin(17 * c.t + 3 * j)) * math.cos(math.pi * j / n), m[1] + (r0 if j % 2 == 0 else r1) * q * (1 + 0.05 * math.sin(17 * c.t + 3 * j)) * math.sin(math.pi * j / n)) for j in range(2 * n)]
            Z = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            ImageDraw.Draw(Z).polygon([(a_ * 2, b_ * 2) for a_, b_ in P], fill=(*col, 255))
            c.im.alpha_composite(Z.resize((W, H), Image.BOX))
    c.text("january 26, 1972", 1300, 100, 88, INK, "B", 0.2, shadow=0.0, t1=tk - 0.1)
    if c.t > tk - 0.15:                                                       # 28 people on board
        q = c.k(tk - 0.15, 0.4, "back")
        c.rect(230, 700 + 420 * (1 - q), 1690, 1010 + 420 * (1 - q), (18, 20, 28), 0.94, 26, 0.35)
        for k in range(28):
            X, Y = 330 + 97 * (k % 14), 790 + 130 * (k // 14) + 420 * (1 - q)
            on = k == 17
            t = c.w("board") - 0.1 + 0.030 * ((k * 11) % 28)
            v = 0 if on else c.k(t, 0.15)
            col = tuple(int(a_ + (b_ - a_) * v) for a_, b_ in zip((248, 236, 200), (66, 68, 78)))
            if on and c.t > c.w("killed") - 0.05:
                col = (70, 235, 120)
            c.rect(X - 15, Y - 46, X + 15, Y - 16, col, 1, 15)
            c.rect(X - 24, Y - 12, X + 24, Y + 40, col, 1, 13)
        if c.t > c.w("killed") - 0.05:
            c.arrow(330 + 97 * 3, 790 + 130 - 60, 0.62, c.w("killed") - 0.05)


# ------------------------------------------------------------------ Yamaguchi
HI, NA = (132.455, 34.385), (129.877, 32.75)


@d2("ym_map")
def _(c):
    tn, tl, tb, th = c.w("Nagasaki"), c.w("last"), c.w("business"), c.w("Hiroshima")
    c.mcam([(-0.3, 137, 37.0, 38), (1.0, 134.5, 35.4, 26), (tn, 131.2, 33.6, 9.6), (th - 0.2, 131.2, 33.75, 8.8), (c.T + 0.5, 131.3, 33.8, 8.3)])
    c.map({"Japan": (240, 226, 198)})
    a, b = c.ll(*NA), c.ll(*HI)
    if c.t > tn - 0.2:
        c.pin(a[0], a[1], tn - 0.15, 120)
        c.text("NAGASAKI", a[0] + 24, a[1] + 66, 76, INK, "B", tn, shadow=0.0)
        c.tag("home", a[0] + 24, a[1] + 128, (110, 112, 122), tn + 0.15, 54, "R", sh=0.0)
    if c.t > tl - 0.5:
        e = c.dash(arc(a, b, -0.20), tl - 0.5, 1.3, R_, 9)
        if c.t < th:
            c.lay(suitcase(), e[0], e[1] - 40, 1.0, 5 * math.sin(9 * c.t), 1, (0.5, 0.5), (5, 10, 8, 0.4))
    if c.t > th - 0.2:
        c.pin(b[0], b[1], th - 0.15, 120)
        c.text("HIROSHIMA", b[0] + 330, b[1] - 74, 88, INK, "B", th, shadow=0.0)
    c.text("Tsutomu Yamaguchi", 960, 108, 104, INK, "B", 0.12, shadow=0.0, t1=tl - 0.2)
    c.tag("ship engineer, 29", 960, 196, (110, 112, 122), 0.3, 60, "R", 1.0, tl - 0.2, 0.0)
    if c.t > tl - 0.1:
        q = c.k(tl - 0.1, 0.4, "back")
        X, Y = 360, 300 - (1 - q) * 400
        c.rect(X - 190, Y - 210, X + 190, Y + 210, (252, 250, 244), 1, 16, 0.4)
        c.rect(X - 190, Y - 210, X + 190, Y - 110, R_, 1, 16)
        c.rect(X - 190, Y - 140, X + 190, Y - 110, R_, 1, 0)
        c.text("august", X, Y - 160, 66, WHT, "B", None, shadow=0.0)
        c.text("6", X, Y + 26, 230, INK, "B", None, shadow=0.0)
        c.text("1945", X, Y + 166, 54, (120, 122, 130), "R", None, shadow=0.0)
    c.vig(0.25, 0.74)


@functools.lru_cache(1)
def suitcase():
    im = Image.new("RGBA", (220, 200), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc((76, 12, 144, 80), 180, 360, fill=(70, 40, 22, 255), width=12)
    d.rounded_rectangle((14, 46, 206, 186), 18, fill=(150, 88, 46, 255), outline=(70, 40, 22, 255), width=7)
    for x in (56, 152):
        d.rectangle((x, 48, x + 14, 184), fill=(96, 54, 28, 255))
    return im.resize((132, 120), Image.LANCZOS)


def dark(c, top=(26, 27, 33), bot=(10, 10, 13), glow=(38, 34, 34)):
    y, x = yy_xx()
    A = np.array(top, np.float32) + (np.array(bot, np.float32) - np.array(top, np.float32)) * (y / H)[..., None]
    A = A + np.exp(-(((x - 960) / 820) ** 2 + ((y - 500) / 480) ** 2))[..., None] * np.array(glow, np.float32)
    c.set(np.clip(A, 0, 255))


def ash(c, n=70, seed=4, col=(190, 184, 178)):
    r = np.random.default_rng(seed)
    B = r.uniform(0, 1, (n, 5))
    z = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(z)
    for a, b, s, v, p in B:
        y = ((b + c.t * (0.03 + 0.05 * v)) % 1.1) * H * 1.02 - 30
        x = a * W + 40 * math.sin(c.t * (0.5 + p) + 9 * p)
        q = 2 + 5 * s
        d.ellipse((x - q, y - q * 0.7, x + q, y + q * 0.7), fill=(*col, int(70 + 100 * v)))
    c.im.alpha_composite(z.filter(ImageFilter.GaussianBlur(1.6)))


@d2("ym_said")
def _(c):
    dark(c)
    ash(c)
    L = [["I", "thought", "the"], ["mushroom", "cloud"], ["had", "followed", "me"], ["from", "Hiroshima."]]
    W_ = c.words
    k, y = 0, 215
    c.text("“", 330, 270, 330, (208, 40, 40), "NB", 0.05, shadow=0.0)
    for r in L:
        F_ = font("NB", 138)
        ws = [F_.getlength(w) for w in r]
        x = 960 - (sum(ws) + 38 * (len(r) - 1)) / 2
        for w, l in zip(r, ws):
            q = c.k(W_[k][1] - 0.05, 0.18)
            if q > 0:
                Z = Image.new("RGBA", (int(l) + 60, 240), (0, 0, 0, 0))
                ImageDraw.Draw(Z).text((30, 170), w, font=F_, fill=(*((255, 212, 120) if w in ("mushroom", "cloud", "Hiroshima.") else (240, 236, 228)), 255), anchor="ls")
                c.put(Z, x + l / 2, y + (1 - q) * 12, q)
            x += l + 38
            k += 1
        y += 170
    c.text("Tsutomu Yamaguchi", 960, 925, 60, (196, 190, 184), "R", c.w("he") - 0.1, shadow=0.0)
    c.vig(0.45, 0.66)


@functools.lru_cache(1)
def cert():
    w, h = 1240, 860
    P = paper(w, h, (244, 236, 216), 12, 0.8, 0.10).convert("RGBA")
    d = ImageDraw.Draw(P)
    for q, k in ((26, 9), (46, 3)):
        d.rectangle((q, q, w - q, h - q), outline=(128, 98, 52), width=k)
    d.text((w / 2, 138), "OFFICIAL RECOGNITION", font=font("NB", 78), fill=(44, 38, 40), anchor="mm")
    d.text((w / 2, 220), "japan, 2009", font=font("N", 54), fill=(120, 100, 76), anchor="mm")
    d.text((w / 2, 352), "Tsutomu Yamaguchi", font=font("NB", 104), fill=(44, 38, 40), anchor="mm")
    d.line((230, 420, w - 230, 420), fill=(128, 98, 52), width=3)
    d.text((w / 2, 486), "survivor of", font=font("N", 60), fill=(90, 78, 66), anchor="mm")
    return P


@d2("ym_2009")
def _(c):
    A = np.empty((H, W, 3), np.float32)
    A[:] = (56, 62, 76)
    c.set(A)
    c.vig(0.62, 0.58)
    t9, tr, tb, tl = c.w("2009"), c.w("recognized"), c.w("both"), c.w("lived")
    z = 1.02 + 0.05 * c.t / c.T
    g = c.k(tl - 0.35, 0.6, "io")
    q = c.k(t9 - 0.25, 0.55, "back")
    if c.t < t9 - 0.1:
        c.text("he survived again", 960, 520, 150, WHT, "B", 0.12, shadow=0.0, t1=t9 - 0.25)
    X, Y = 960, 520 + (1 - q) * 1000 - 40 * g
    if q > 0:
        c.lay(cert(), X, Y, z, -1.2, 1 - 0.0 * g, (0.5, 0.5), (18, 34, 30, 0.5))
    for k, (n, dx) in enumerate((("HIROSHIMA", -270), ("NAGASAKI", 270))):
        t = c.w("survivor") - 0.1 + 0.28 * k
        c.text(n, X + dx * z, Y + 156 * z, 84 * z, R_, "NB", t, rot=1.2, shadow=0.0)
        if c.t > t + 0.2:
            c.text("august 6" if k == 0 else "august 9", X + dx * z, Y + 226 * z, 46 * z, (90, 78, 66), "N", t + 0.2, rot=1.2, shadow=0.0)
    if c.t > tr:
        s = c.k(tr, 0.16)
        r = 118 * z * (2.0 - s)
        x, y = X + 430 * z, Y + 330 * z
        P = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(0, 6.3, 60)]
        c.line(P, R_, 13, 0.85 * s)
        c.line([(x + 0.80 * (p[0] - x), y + 0.80 * (p[1] - y)) for p in P], R_, 4, 0.85 * s)
        c.text("2009", x, y, 72 * z, R_, "B", None, 0.9 * s, False, 9, shadow=0.0)
    if g > 0:
        c.shade(0.90 * g, (12, 12, 16))
        c.text("93", 960, 470, 420, WHT, "B", c.w("ninety") - 0.55, shadow=0.0)
        c.text("years old", 960, 740, 90, (220, 214, 206), "R", c.w("ninety") - 0.4, shadow=0.0)


# ------------------------------------------------------------------ Petrov
@d2("pt_scr")
def _(c):
    y, x = yy_xx()
    ta, tm, t2, t5 = c.w("launched"), c.w("missile"), c.w("another"), c.w("five")
    al = c.t > ta - 0.1
    c.mcam([(-0.3, -34, 47, 196), (c.T + 0.5, -32, 48, 178)])
    c.map({"United States of America": ((255, 255, 255), 1.0)}, (0, 0, 0), (96, 96, 96), 0.0, None, 0.9)
    G = c.arr().mean(-1) / 255
    e = cv2.GaussianBlur(np.abs(cv2.Laplacian(G, cv2.CV_32F, ksize=3)), (0, 0), 1.2)
    p = min(1.0, max(0.0, (c.t - ta + 0.1) / 0.3))
    col = np.array((40, 255, 130), np.float32) * (1 - p) + np.array((255, 62, 44), np.float32) * p
    B = np.zeros((H, W, 3), np.float32) + np.array((3, 14, 9), np.float32) * (1 - p) + np.array((22, 4, 4), np.float32) * p
    usa = np.clip((G - 0.7) * 5, 0, 1)
    B += (G * 0.16 + np.clip(e * 1.6, 0, 1) * 0.75)[..., None] * col + (usa * (0.28 + 0.14 * math.sin(c.t * 9) * p))[..., None] * col
    c.set(np.clip(B, 0, 255))
    n = 1 if c.t < t2 else 2 if c.t < t5 else 5
    S0 = [(-111, 47.5), (-101, 48.3), (-104.8, 41.1), (-93.5, 38.7), (-97, 47.9)]
    T0 = [(37.6, 55.7), (30.3, 59.9), (44, 56.3), (50, 53.2), (39.7, 47.2)]
    ts = [tm - 0.15, t2 - 0.05, t5 - 0.05, t5 + 0.12, t5 + 0.29]
    for k in range(5):
        if c.t < ts[k]:
            continue
        a, b = c.ll(*S0[k]), c.ll(*T0[k])
        P = arc(a, b, 0.24 + 0.05 * (k % 3))
        u = min(0.80, 0.30 * (c.t - ts[k]) + 0.12 * ease((c.t - ts[k]) / 0.4, "out"))
        i = max(1, int(u * (len(P) - 1)))
        tip = P[i]
        c.line([tuple(q) for q in P[:i + 1]], (255, 236, 200), 7, 0.95)
        c.dash(P, 0, 1, (255, 120, 90), 4, 14, 14, 0.55, 1.0)
        d = P[i] - P[i - 1]
        ang = math.atan2(d[1], d[0])
        tri = [(tip[0] + 26 * math.cos(ang + w), tip[1] + 26 * math.sin(ang + w)) for w in (0, 2.5, -2.5)]
        c.line(tri + tri[:1], (255, 255, 240), 11)
        r = 16 + 60 * ((c.t * 1.4 + 0.3 * k) % 1)
        c.line([(a[0] + r * math.cos(w), a[1] + r * math.sin(w)) for w in np.linspace(0, 6.3, 36)], (255, 200, 170), 4, 1 - (r - 16) / 60)
    if al:
        on = math.sin(c.t * 10) > -0.45
        if on:
            c.rect(500, 74, 1420, 236, (206, 24, 26), 0.95, 12)
            c.text("ПУСК  /  LAUNCH", 960, 156, 112, WHT, "B", None, shadow=0.0)
        s = f"{n}"
        c.text("missile" if n == 1 else "missiles", 1770, 1000, 54, (255, 170, 150), "R", tm - 0.1, shadow=0.0)
        c.text(s, 1770, 860, 240, (255, 226, 210), "D", (ts[0], t2, t5)[(n > 1) + (n > 2)] - 0.02, shadow=0.0)
    else:
        c.text("OKO  •  early warning satellites", 960, 1000, 60, (90, 255, 170), "R", 0.05, shadow=0.0)
    A = c.arr()
    A = A * (0.90 + 0.10 * np.sin(y * math.pi / 2.0))[..., None] + cv2.GaussianBlur(A, (0, 0), 14) * 0.45
    A *= 1 + 0.035 * math.sin(c.t * 40)
    band = np.exp(-(((y - (c.t * 420) % (H + 300) + 150) / 70) ** 2))[..., None]
    c.set(np.clip(A * (1 + 0.14 * band), 0, 255))
    c.vig(0.62, 0.62)


@functools.lru_cache(1)
def form():
    w, h = 980, 1240
    P = paper(w, h, (232, 226, 206), 15, 1.0, 0.12).convert("RGBA")
    d = ImageDraw.Draw(P)
    d.text((w / 2, 104), "ЖУРНАЛ ДЕЖУРСТВА", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 62), fill=(40, 40, 48), anchor="mm")
    d.text((w / 2, 178), "duty log  ·  26 september 1983", font=font("N", 46), fill=(110, 100, 90), anchor="mm")
    for k in range(13):
        y = 270 + 70 * k
        d.line((70, y, w - 70, y), fill=(150, 140, 122), width=3)
    for q in (70, 260, w - 70):
        d.line((q, 270, q, 270 + 70 * 12), fill=(150, 140, 122), width=3)
    r = random.Random(2)
    for k in range(3):
        d.text((92, 306 + 70 * k), ("23:40", "23:55", "00:10")[k], font=font("N", 48), fill=(44, 58, 120), anchor="lm")
        x = 290
        while x < 780:
            l = r.randint(40, 110)
            d.line([(x + q, 306 + 70 * k + 7 * math.sin(q * 0.35 + k)) for q in range(0, l, 4)], fill=(44, 58, 120), width=5)
            x += l + 24
    return P


@functools.lru_cache(1)
def medal():
    z = 2
    im = Image.new("RGBA", (460 * z, 620 * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(110 * z, 10 * z), (350 * z, 10 * z), (290 * z, 250 * z), (170 * z, 250 * z)], fill=(196, 30, 34, 255))
    d.polygon([(200 * z, 10 * z), (260 * z, 10 * z), (245 * z, 250 * z), (215 * z, 250 * z)], fill=(240, 200, 90, 255))
    d.ellipse((70 * z, 240 * z, 390 * z, 560 * z), fill=(224, 170, 58, 255), outline=(150, 104, 24, 255), width=9 * z)
    d.ellipse((104 * z, 274 * z, 356 * z, 526 * z), fill=(244, 198, 88, 255))
    P = [(230 + (110 if k % 2 == 0 else 44) * math.sin(k * math.pi / 5), 402 - (110 if k % 2 == 0 else 44) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.polygon([(x * z, y * z) for x, y in P], fill=(190, 128, 30, 255))
    return im.resize((460, 620), Image.LANCZOS)


@d2("pt_rew")
def _(c):
    A = np.empty((H, W, 3), np.float32)
    A[:] = (74, 82, 76)
    c.set(A)
    c.vig(0.62, 0.58)
    tr, tt, tp = c.w("reward"), c.w("trouble"), c.w("paperwork")
    g = c.k(tt - 0.35, 0.55, "io")
    if g < 1:
        q = c.k(0.05, 0.45, "back")
        c.lay(medal(), 960 - 1300 * g, 540 - (1 - q) * 700, 1.05, 4 * math.sin(2.4 * c.t), 1, (0.5, 0.5), (14, 26, 22, 0.45))
        if g <= 0.01:
            c.cross(960, 560, 300, tr - 0.02, 0.2, (232, 34, 38), 44)
    if g > 0:
        z = 0.84 + 0.05 * c.k(tp - 0.2, 0.8, "io")
        c.lay(form(), 960 + 1500 * (1 - g), 560, z, 2.0, 1, (0.5, 0.5), (18, 32, 28, 0.5))
        if g > 0.98:
            t = tp - 0.05
            c.circle(985, 700, 380, 215, t - 0.35, 0.45, R_, 12)
            if c.t > t:
                s = c.k(t, 0.16)
                c.text("NOT FILLED IN", 985, 700, 100 * (1.6 - 0.6 * s), R_, "B", None, 0.95 * s, False, 9, shadow=0.0)


