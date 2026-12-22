"""2D shots, part 3: Baghdad, Bybit, Marcos and Suharto."""
import functools
import math
import random

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from kit2 import *  # noqa: F401,F403
import kit2
from d2_a import fly, mask, slam
from d2_b import bubble, geo, night

INK = (30, 34, 44)


def face(c, name, x, y, t0, h=620, label=None, lcol=INK, lt=None, frm="up", lsize=60, t1=None, wob=1.0, dy=0):
    """portrait cut-out (cut straight at the bottom) with a small lowercase name above the head"""
    im = cutout(name, h, 0)
    c.hop(im, x, y, t0, 1.0, 0, 0.5, frm, (10, 14, 14, 0.40), wob, 1.0, t1)
    if label:
        c.tag(label, x, y - h - 44 + dy, lcol, (t0 + 0.2) if lt is None else lt, lsize, "B", 1.0, t1, 0.0)


@d2("iq_bagh")
def _(c):
    T1 = c.w("2003") + 0.15
    z, q = kit2.sat(c, "baghdad", [(-0.35, 9500, 12, -14), (T1, 23, 0, 0), (c.T + 0.6, 17, 0, 0)])
    A = c.arr()
    l_ = A.mean(-1, keepdims=True)
    c.set((A * 0.75 + l_ * 0.25) * np.array([0.92, 0.88, 0.78], np.float32))
    c.vig(0.60, 0.55)
    k = c.k(0.25, 0.6, "io")
    r = 420 - 250 * k + 4 * math.sin(c.t * 5)
    col = (255, 255, 255)
    for a in range(4):
        b = math.radians(90 * a)
        c.line([(960 + (r + 60) * math.cos(b), 520 + (r + 60) * math.sin(b)), (960 + (r - 60) * math.cos(b), 520 + (r - 60) * math.sin(b))], col, 5, 0.9 * k)
    P = [(960 + r * math.cos(math.radians(a)), 520 + r * math.sin(math.radians(a))) for a in range(0, 361, 6)]
    c.line(P, col, 4, 0.85 * k)
    c.text("march 2003", W / 2, 130, 104, WHT, "B", c.w("March") - 0.05)
    c.cap("baghdad, iraq", 0.12, True)


@d2("iq_map")
def _(c):
    c.mcam([(-0.3, 48, 28, 78), (1.0, 44.6, 32.4, 31), (c.w("Saddam") - 0.2, 45.0, 32.2, 28.5), (c.w("Saddam") + 0.6, 49.6, 32.2, 29), (c.T + 0.5, 49.8, 32.2, 27.6)])
    g = c.k(0.15, 0.6, "io")
    c.map({"Iraq": (MG, min(1, g * 2))}, grow={"Iraq": (44.4, 33.3, 9 * g)})
    c.spell("iraq", c.ll(42.2, 34.4), c.ll(45.3, 31.3), 1.15 * c.M[2], 0.45, 0.02, dt=0.06)
    x, y = c.ll(44.40, 33.33)
    c.pin(x, y, 0.55, 84)
    c.tag("baghdad", x + 118, y - 52, (190, 0, 6), 0.75, 50, "B", sh=0.0)
    tb = c.w("bombs") - 0.25
    r = random.Random(3)
    for i, (ox, oy) in enumerate(((-1010, 210), (-620, 560), (-150, 640), (330, 610), (700, 470), (-930, -160))):
        t0 = tb + 0.10 * i
        q = c.k(t0, 0.55, "out")
        if q <= 0:
            continue
        d = 0.52 + 0.05 * r.random()
        px, py = x + ox * (1.5 - (1.5 - d) * q), y + oy * (1.5 - (1.5 - d) * q) + 5 * math.sin(c.t * 4 + i)
        c.lay(sprite("missile", 420), px, py, 0.50, math.degrees(math.atan2(oy, -ox)) - 90, min(1, q * 2), (0.5, 0.0), (14, 24, 12, 0.32))
    s = max(0, 172800 - int(41260 * ease((c.t - 0.2) / 3.2, "lin")) - int(c.t * 60) % 60)
    c.timer(f"{s // 3600:02d}:{s // 60 % 60:02d}:{s % 60:02d}", W / 2, 118, 120, 0.12)
    ts = c.w("Saddam") - 0.12
    if c.t > ts:
        t2 = c.w("son") - 0.15
        face(c, "saddam", 1500, 1112, ts, 640, "saddam hussein", INK)
        if c.t > t2:
            q = c.k(t2, 0.45, "back")
            s_ = _sil(520)
            c.lay(s_, 1060, 1112 + (1 - q) * 300, 1.0, 0.8 * math.sin(c.t * 2), min(1, q * 1.5), (0.5, 1.0), (10, 14, 14, 0.4))
            c.tag("his son qusay", 1060, 1112 - 520 - 40, INK, t2 + 0.12, 56, "B", sh=0.0)
    c.vig(0.30, 0.70)


@functools.lru_cache(4)
def _sil(h, name="suit", part=0.42):
    s = sprite(name)
    s = s.crop((0, 0, s.width, int(s.height * part)))
    s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
    B = Image.new("RGBA", s.size, (26, 26, 32, 0))
    B.putalpha(s.getchannel("A"))
    return B


@functools.lru_cache(4)
def _note():
    w, h = 620, 430
    im = kit2.paper(w, h, (252, 247, 226), 31, 0.8, 0.10).convert("RGBA")
    d = ImageDraw.Draw(im)
    for y in range(110, h - 20, 62):
        d.line((30, y, w - 30, y), fill=(176, 198, 224), width=3)
    d.text((w / 2, 170), "from: dad", font=font("M", 118), fill=(28, 44, 130), anchor="mm")
    d.text((w / 2, 318), "(saddam)", font=font("C", 84), fill=(28, 44, 130), anchor="mm")
    return im


@d2("iq_bank")
def _(c):
    S = c.pic("cbi1", [(-0.2, 1.05, 0.48, 0.42), (c.T + 0.5, 1.30, 0.52, 0.30)], 0.95, 1.0, 1.04, kind=lambda u: u)
    night(c, S, [(0.475, 0.14 + 0.055 * i, 0.500, 0.165 + 0.055 * i, 0.8) for i in (0, 2, 3)] + [(0.505, 0.20, 0.52, 0.225, 0.6)])
    c.vig(0.50, 0.58)
    (x, y), (x1, y1) = S(0.497, 0.255), S(0.560, 0.480)
    c.circle(x, y, x1 - x, y1 - y, c.w("Bank") - 0.05, 0.45, RED, 13, 3)
    t = c.w("four") - 0.12
    c.timer("4:00 AM", 420, 190, 150, t, (90, 235, 120))
    tn = c.w("note") - 0.18
    if c.t > tn:
        q = c.k(tn, 0.5, "back")
        c.lay(_note(), 1390 + (1 - q) * 800, 620, 1.02, -7 + 20 * (1 - q) + 1.2 * math.sin(c.t * 2), 1, (0.5, 0.5), (16, 22, 20, 0.55))
    c.cap("central bank of iraq, baghdad", c.w("Central") - 0.05, True)


@d2("iq_quarter")
def _(c):
    kit2.lightbg(c, 0.62)
    t = c.w("quarter") - 0.02
    b = sprite("brick")
    u = c.k(t + 0.28, 0.75, "io")
    for i in (0, 1, 2, 3):
        q = c.k(0.0 + 0.05 * i, 0.32, "back")
        x, y = 384 + i * 330, 640
        if i == 3:
            x += 190 * u
            y -= 100 * u + 10 * math.sin(c.t * 3) * u
        c.lay(b, x, y + (1 - q) * 60, 0.60 * q, 0, 1, (0.5, 0.5), (0, 26 + 40 * u * (i == 3), 18 + 14 * u * (i == 3), 0.40 - 0.12 * u * (i == 3)))
    if c.t > t + 0.2:
        x = 384 + 990 + 190 * u
        c.text("25%", x + 10, 262 + 10 * math.sin(c.t * 3) * u, 190, RED, "B", t + 0.42, shadow=0.0)
    c.text("iraq's reserves", 384 + 330, 900, 78, INK, "R", c.w("country's") - 0.1, shadow=0.0)
    m = c.k(c.w("country's") - 0.1, 0.35, "io")
    if m > 0:                                                         # bracket under the three that stay
        x0, x1 = 714 - 480 * m, 714 + 480 * m
        c.line([(x0, 806), (x0, 830), (x1, 830), (x1, 806)], INK, 6)


@functools.lru_cache(1)
def _wallet():
    """dark wallet window (invented)"""
    z = 2
    w, h = 1240, 700
    L = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w * z - 1, h * z - 1), 38 * z, fill=(22, 25, 33, 255), outline=(62, 68, 84, 255), width=3 * z)
    d.rounded_rectangle((0, 0, w * z - 1, 96 * z), 38 * z, fill=(33, 37, 48, 255))
    d.rectangle((0, 60 * z, w * z, 96 * z), fill=(33, 37, 48, 255))
    for i, col in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse(((36 + 44 * i) * z, 34 * z, (62 + 44 * i) * z, 60 * z), fill=(*col, 255))
    d.text((w / 2 * z, 48 * z), "exchange cold wallet", font=font("R", 42 * z), fill=(190, 198, 214, 255), anchor="mm")
    d.text((70 * z, 150 * z), "balance", font=font("R", 44 * z), fill=(128, 138, 158, 255))
    d.text((70 * z, 470 * z), "withdrawal", font=font("R", 44 * z), fill=(128, 138, 158, 255))
    d.rounded_rectangle((70 * z, 545 * z, (w - 70) * z, 590 * z), 22 * z, fill=(44, 49, 62, 255))
    return L.resize((w, h), Image.LANCZOS)


@d2("nk_rem")
def _(c):
    t1, t2 = c.w("In") - 0.10, c.w("hackers") - 0.28
    if c.t < t1:
        c.mcam([(-0.3, 127.2, 39.4, 20), (t1 + 0.4, 127.2, 39.7, 15.5)])
        c.map({"North Korea": MR})
        x, y = c.ll(127.0, 40.0)
        b = kit2._bounce((c.t - 0.0) / 0.45)
        wink = math.sin(math.pi * min(1, max(0, (c.t - 0.62) / 0.30)))
        mask(c, x, y - (1 - b) * 620 + 6, 470, 1.0, (0, 0), 4 * math.sin(c.t * 5), 1.0, wink)
        c.tag("north korea", x + 6, c.ll(127, 43.35)[1], (190, 0, 6), 0.1, 70, "B", sh=0.0)
        c.vig(0.30, 0.70)
        return
    if c.t < t2:
        c.pic("pyong2", [(t1, 1.08, 0.50, 0.58), (t2 + 0.4, 1.20, 0.56, 0.62)], 1.0, 0.92, 1.06, tint=(0.96, 0.98, 1.06), kind=lambda u: u)
        c.vig(0.52, 0.58)
        c.text("february 2025", W / 2, 170, 120, WHT, "B", c.w("February") - 0.05)
        c.cap("pyongyang, north korea", t1 + 0.12, True)
        return
    A = np.zeros((H, W, 3), np.float32)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    A[:] = np.array([12, 14, 20], np.float32) + np.exp(-(((x - 960) / 900) ** 2 + ((y - 520) / 520) ** 2))[..., None] * np.array([22, 30, 46], np.float32)
    c.set(A)
    q = c.k(t2, 0.4, "back")
    z = 1.0 + 0.05 * (c.t - t2)
    X, Y = 960, 520 + (1 - q) * 160
    c.lay(_wallet(), X, Y, z, 0, min(1, q * 1.6), (0.5, 0.5), (0, 26, 30, 0.6))
    u = min(1.0, max(0.0, (c.t - c.w("broke") + 0.05) / (c.T - c.w("broke") - 0.35)))
    u = ease(u, "io")
    v = 401347 * (1 - u)
    x0, y0 = X - 620 * z, Y - 350 * z
    if q > 0.5:
        col = (255, 255, 255) if u <= 0 else (255, 120, 110)
        c.text(f"{int(v):,} ETH", x0 + 60 * z, y0 + 288 * z, 150 * z, col, "B", None, 1, False, 0, "l", shadow=0.0)
        c.text(f"≈ ${v * 3650 / 1e9:.2f} billion", x0 + 66 * z, y0 + 408 * z, 58 * z, (150, 160, 182), "R", None, 1, False, 0, "l", shadow=0.0)
        if u > 0:
            c.rect(x0 + 70 * z, y0 + 545 * z, x0 + (70 + max(46, 1100 * u)) * z, y0 + 590 * z, (232, 34, 38), 1, 22 * z)
            c.text("to: unknown" if u < 0.999 else "sent", x0 + (1170) * z, y0 + 494 * z, 44 * z, (232, 70, 64), "R", None, 1, False, 0, "r", shadow=0.0)
    if c.t > c.w("Bybit") - 0.1:
        c.text("bybit", x0 + 1165 * z, y0 + 174 * z, 84 * z, (255, 255, 255), "B", c.w("Bybit") - 0.08, anchor="r", shadow=0.0)
    c.vig(0.40, 0.66)
    c.cap("february 21, 2025", c.w("crypto") - 0.05, False, 985)


@d2("bb_chart")
def _(c):
    kit2.lightbg(c, 0.55, (238, 241, 246), (255, 255, 255))
    c.text("biggest crypto thefts", W / 2, 118, 84, (20, 22, 28), "B", 0.0, shadow=0.0, pop=False)
    D_ = [("mt. gox", "2014", 0.47), ("coincheck", "2018", 0.53), ("poly network", "2021", 0.61), ("ronin", "2022", 0.62), ("bybit", "2025", 1.46)]
    y0, k = 850, 390
    for i, v in enumerate((0, 0.5, 1.0, 1.5)):
        y = y0 - v * k
        c.line([(250, y), (1720, y)], (206, 212, 222) if v else (120, 128, 142), 3)
        c.text(f"${v:.1f}b" if v else "0", 226, y, 42, (130, 138, 152), "R", anchor="r", shadow=0.0)
    for i, (n, yr, v) in enumerate(D_):
        x = 390 + i * 290
        last = i == 4
        t0 = 0.08 + 0.09 * i if not last else c.w("theft") - 0.20
        q = c.k(t0, 0.45 if not last else 0.75, "back" if not last else "io")
        if q > 0:
            y = y0 - v * k * q
            c.rect(x - 92, y, x + 92, y0, (232, 30, 34) if last else (150, 160, 178), 1, 6, 0.18)
            c.text(f"${v * min(1, q):.2f}b" if last else f"${v:.2f}b", x, y - 40, 76 if last else 50, (232, 30, 34) if last else (110, 120, 138), "B", None if last else t0 + 0.12, shadow=0.0)
        a = 1 if not last else c.k(t0, 0.2)
        c.text(n, x, y0 + 44, 50, (20, 22, 28), "B" if last else "R", None, a, shadow=0.0)
        c.text(yr, x, y0 + 98, 38, (130, 138, 152), "R", None, a, shadow=0.0)
    c.text("value reported at the time of the theft", W / 2, 1032, 30, (130, 138, 152), "R", 0.1, shadow=0.0, pop=False)


@d2("bb_2b")
def _(c):
    tn = c.w("North") - 0.25
    c.mcam([(-0.3, 40, 25, 300), (tn, 60, 27, 250), (tn + 1.3, 122, 36.5, 92), (c.T + 0.5, 123, 36.8, 84)])
    g = c.k(tn, 0.5, "io")
    c.map({"North Korea": (MR, min(1, g * 2))}, grow={"North Korea": (127, 40, 9 * g)})
    x, y = c.ll(127.0, 40.0)
    r = random.Random(12)
    src = [(-74, 40.7), (-122, 37.8), (-0.1, 51.5), (8.5, 47.4), (55.3, 25.2), (103.8, 1.35), (114.2, 22.3), (139.7, 35.7), (151.2, -33.9), (-46.6, -23.5), (28, 41), (77.2, 28.6), (100.5, 13.7), (37.6, 55.7), (18.4, -33.9), (-79.4, 43.7)]
    hit = 0
    n = 40
    for i in range(n):
        s = src[(i * 7) % len(src)]
        t0 = tn + 0.10 + 0.062 * i
        P = arc(c.ll(*s), (x, y - 20), 0.22 if i % 2 else -0.16, 40)
        a = P[0]
        P = np.array([[max(-160, min(W + 160, p[0])), p[1]] for p in P])
        im = _ecoin()
        if fly(im, c, P, t0, 0.95, 0.95 + 0.3 * r.random(), 0.46, 0, 300 * (1 if i % 2 else -1)):
            hit += 1
    kp = 0.0
    for i in range(n):
        q = (c.t - (tn + 0.10 + 0.062 * i + 0.95)) / 0.18
        if 0 < q < 1:
            kp = max(kp, math.sin(math.pi * q))
    if c.t > tn + 0.3:
        b = kit2._bounce((c.t - tn - 0.3) / 0.42)
        mask(c, x, y - (1 - b) * 600 - 4, 250, 1.0, (-0.6 if math.sin(c.t * 5) > 0 else 0.6, 0), 3 * math.sin(c.t * 4), 1 + 0.08 * kp)
    tw = c.w("over") - 0.15
    if c.t > tw:
        c.text(c.count(0, 2.0e9, tw, 1.35), 640, 800, 170, (0, 158, 60), "B", tw, shadow=0.0)
        c.text("stolen in one year", 640, 916, 62, INK, "R", tw + 0.2, shadow=0.0)
    c.vig(0.30, 0.70)


@functools.lru_cache(1)
def _ecoin():
    s = sprite("coin")
    return s.resize((130, int(130 * s.height / s.width)), Image.LANCZOS)


def reign(c, y0, y1, n, t0, x=960, y=930, w=980, unit="years", col=RED):
    """bar that fills from the first to the last year in power"""
    if c.t < t0:
        return
    q, a = c.k(t0, 1.0, "io"), c.k(t0, 0.2)
    c.rect(x - w / 2 - 34, y - 104, x + w / 2 + 34, y + 72, (255, 255, 255), 0.94 * a, 24, 0.28)
    c.rect(x - w / 2, y - 16, x + w / 2, y + 16, (216, 221, 230), a, 16)
    c.rect(x - w / 2, y - 16, x - w / 2 + max(32, w * q), y + 16, col, a, 16)
    c.text(str(y0), x - w / 2, y + 44, 42, INK, "R", None, a, False, 0, "l", shadow=0.0)
    c.text(str(y1), x + w / 2, y + 44, 42, INK, "R", None, a * c.k(t0 + 0.8, 0.2), False, 0, "r", shadow=0.0)
    c.text(f"{int(round(n * q))} {unit} in power", x, y - 58, 62, INK, "B", None, a, False, shadow=0.0)


@d2("marcos")
def _(c):
    tf = c.w("fled") - 0.20
    c.mcam([(-0.3, 128, 14, 76), (1.35, 126.4, 12.6, 33), (tf, 126.2, 12.6, 31), (tf + 1.15, 163, 13, 104), (c.T + 0.6, 163, 12, 99)])
    g = c.k(c.w("president") - 0.3, 0.6, "io")
    c.map({"Philippines": (MG, min(1, g * 2)), "United States of America": (MB, c.k(tf + 0.4, 0.4))}, grow={"Philippines": (122, 13, 14 * g)})
    f = 1 - c.k(tf, 0.25)
    if f > 0:
        c.spell("philippines", c.ll(121.6, 17.6), c.ll(125.0, 7.6), 0.98 * c.M[2], c.w("Philippines") - 0.35, 0.045, dt=0.035, al=f)
        c.text("1986", 330, 190, 170, RED, "B", c.w("1986") - 0.05, f, shadow=0.0)
    tm = c.w("Ferdinand") - 0.12
    im = cutout("marcos", 700)
    u = c.k(tf, 0.9, "io")
    A, B = (120.98, 14.6), (202.14, 21.3)
    P = arc(c.ll(*A), c.ll(*B), 0.14, 60)
    if c.t > tm and u < 1:
        q = c.k(tm, 0.5, "back")
        x, y, s = 1390, 1112 + (1 - q) * 460, 1.0
        x, y, s = x + (P[0][0] - x) * u, y + (P[0][1] + 60 - y) * u, s + (0.24 - s) * u
        c.lay(im, x, y, s, 0.8 * math.sin(c.t * 2.2), min(1, q * 1.5), (0.5, 1.0), (10, 14, 14, 0.4))
        c.tag("ferdinand marcos", 1390, 1112 - 744, INK, tm + 0.22, 64, "B", f, sh=0.0)
    if c.t > tf + 0.55:
        e = c.k(tf + 0.75, 1.35, "io")
        k = c.dash(P, 0, 1, RED, 7, 24, 16, 1, e)
        i = min(len(P) - 2, int(e * (len(P) - 1)))
        d = np.array(P[i + 1]) - np.array(P[i])
        if u >= 1:
            c.lay(im, k[0], k[1] - 26, 0.24, 0.6 * math.sin(c.t * 5), 1, (0.5, 1.0), (4, 6, 6, 0.4))
        c.lay(sprite("plane"), k[0], k[1] + 10, 0.60 * c.k(tf + 0.55, 0.3, "back"), math.degrees(math.atan2(-d[1], d[0])) - 10, 1, (0.5, 0.5), (10, 22, 10, 0.30))
        c.tag("manila", *(np.array(c.ll(*A)) + (0, 46)), INK, tf + 0.7, 48, "B", sh=0.0)
        c.tag("hawaii", *(np.array(c.ll(*B)) + (0, 60)), INK, tf + 1.2, 48, "B", sh=0.0)
    c.vig(0.28, 0.72)
    reign(c, 1965, 1986, 20, c.w("twenty") - 0.15)


@d2("palace")
def _(c):
    c.pic("palace", [(-0.2, 1.03, 0.50, 0.50), (c.T + 0.5, 1.13, 0.50, 0.52)], 1.10, 1.02, 1.05, kind=lambda u: u)
    c.vig(0.50, 0.58)
    c.cap("malacañang palace, manila", c.w("palace") - 0.7, True)


@functools.lru_cache(2)
def _row(n, h=250):
    w = 1180
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(255, 255, 255, 255), outline=(206, 212, 222, 255), width=3)
    d.text((104, h / 2), str(n), font=font("B", 150), fill=(226, 22, 28, 255) if n == 1 else (120, 128, 142, 255), anchor="mm")
    return L


@d2("suharto")
def _(c):
    t1 = c.w("Suharto") - 0.14
    if c.t < t1:
        kit2.lightbg(c, 0.6)
        c.text("money allegedly taken by a leader", W / 2, 150, 74, INK, "B", 0.05, shadow=0.0, pop=False)
        z = 1 + 0.02 * c.t
        for n, y, t0 in ((2, 740, 0.12), (1, 440, c.w("number") - 0.25)):
            q = c.k(t0, 0.4, "back")
            if q <= 0:
                continue
            c.lay(_row(n), W / 2 + (1 - q) * 500 * (1 if n == 1 else -1), y, z, 0, min(1, q * 1.5), (0.5, 0.5), (0, 14, 16, 0.25))
            if n == 2:
                f = cutout("marcos", 230)
                c.lay(f, W / 2 - 300, y + 124, z, 0, min(1, q), (0.5, 1.0))
                c.text("ferdinand marcos", W / 2 - 150, y, 76, INK, "R", None, min(1, q), False, 0, "l", shadow=0.0)
            else:
                f = _sil(230)
                c.lay(f, W / 2 - 300, y + 124, z, 0, min(1, q), (0.5, 1.0))
                c.text("???", W / 2 - 150, y, 110, RED, "B", None, min(1, q), False, 0, "l", shadow=0.0)
        c.text("source: transparency international, 2004", W / 2, 1000, 32, (130, 138, 152), "R", 0.2, shadow=0.0, pop=False)
        return
    c.mcam([(t1 - 0.2, 121, -2, 78), (t1 + 1.1, 117.5, -4.2, 55), (c.T + 0.6, 117.5, -4.4, 51)])
    g = c.k(c.w("Indonesia") - 0.55, 0.6, "io")
    c.map({"Indonesia": (MG, min(1, g * 2))}, grow={"Indonesia": (107, -6, 40 * g)})
    c.spell("indonesia", c.ll(101.6, 0.2), c.ll(118.5, -3.6), 1.6 * c.M[2], c.w("Indonesia") - 0.2, -0.03, dt=0.04)
    face(c, "suharto", 1520, 1112, t1 + 0.02, 720, "suharto", INK, c.w("Suharto") + 0.02, "up", 68)
    c.vig(0.28, 0.72)
    reign(c, 1967, 1998, 31, c.w("thirty") - 0.15, 640, 930, 860)
