"""flat cards of the long videos, drawn again for the vertical frame:  python3 shorts/cards.py [id ...] [--sheet out.jpg]"""
import json
import math
import os
import random
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from kit import FPS, GOLD, GRN, H, INK, R, RED, W, WHT, YEL, back, box, clamp, clockim, ease, font, io, lerp, photo, pinim, put, sharp, stampim, text, vign, window

sys.path.insert(0, f"{R}/v2")
CARDS = {}
LAND, HDD = "covers/photos/landfill.jpg", "covers/photos/hdd.jpg"


def card(v, sid):
    def deco(f):
        CARDS[sid] = (v, f)
        return f
    return deco


class Sh:
    """time helpers of one shot"""

    def __init__(s, v, sid):
        P = f"{R}/project{v}"
        s.sh = next(x for x in json.load(open(f"{P}/timeline.json")) if x["id"] == sid)
        s.t0, s.t1 = s.sh["t0"], s.sh["t1"]
        s.n = round((s.t1 - s.t0) * FPS)
        s.T = s.t1 - s.t0
        s.words = [(re.sub(r"[^\w']", "", x["word"].lower()), x["start"] - s.t0) for x in json.load(open(f"{P}/words.json")) if s.t0 - 0.05 <= x["start"] < s.t1 - 0.02]

    def w(s, q, d=None):
        for x, t in s.words:
            if x.startswith(q.lower()):
                return t
        if d is None:
            raise KeyError(q)
        return d


def bg(top, bot, seed=0):
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    A = np.repeat(np.array(top, np.float32) * (1 - y) + np.array(bot, np.float32) * y, W, axis=1)
    A = A * vign(0.55, 0.35) + np.random.default_rng(seed).normal(0, 1.6, (H, W, 1)).astype(np.float32)
    return np.clip(A, 0, 255).astype(np.uint8)


_C = {}


def cbg(k, *a):
    if k not in _C:
        _C[k] = bg(*a)
    return _C[k].copy()


def pop(t, t0, d=0.32):
    return back((t - t0) / d) if t >= t0 else 0.0


def land(s, t, off=0.0, dark=1.0, grey=0.0):
    k = clamp((t + off) / 12)
    A = photo(LAND, 1.0, 1.22, (0.44, 0.5), (0.52, 0.5), k).astype(np.float32)
    if grey:
        g = A.mean(2, keepdims=True)
        A = A * (1 - grey) + g * grey
    return np.clip(A * dark * vign(0.5, 0.45), 0, 255).astype(np.uint8)


def bubble(lines, size=66, col=INK, bgc=WHT, tail=0.25):
    fs = font("B", size)
    w = max(int(fs.getlength(x)) for x in lines) + 90
    lh = int(size * 1.28)
    h = lh * len(lines) + 60
    im = Image.new("RGBA", (w + 30, h + 80), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((15, 20, 15 + w, 20 + h), 44, fill=120)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((15, 10, 15 + w, 10 + h), 44, fill=bgc)
    x = 15 + w * tail
    d.polygon([(x, h + 4), (x + 60, h + 4), (x - 8, h + 66)], fill=bgc)
    for i, q in enumerate(lines):
        d.text((15 + w / 2, 10 + 30 + lh * (i + 0.5)), q, font=fs, fill=col, anchor="mm")
    return im


# ------------------------------------------------------------------ video 2: the hard drive
@card(2, "btc8000")
def _(s, t):
    A = photo(HDD, 1.0, 1.14, (0.55, 0.5), (0.6, 0.5), io(t / s.T))
    A = np.clip(A * vign(0.6, 0.35) * 0.92, 0, 255).astype(np.uint8)
    k = 1 - (1 - clamp((t - s.w("eight") + 0.1) / 0.9)) ** 3
    if t > s.w("eight") - 0.1:
        put(A, text(f"{int(8000 * k):,} BTC", "A", 230, GOLD, 10), W / 2, 420, 0.7 + 0.3 * pop(t, s.w("eight") - 0.1))
    return A


@card(2, "pricechart")
def _(s, t):
    A = cbg("pc", (16, 26, 46), (6, 9, 18))
    im = Image.fromarray(A)
    d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 90, 960, 1120, 430
    for k in range(6):
        y = lerp(y0, y1, k / 5)
        d.line((x0, y, x1, y), fill=(44, 56, 82), width=3)
    P = [(0, .02), (1, .07), (2, .04), (3, .06), (4, .22), (5, .14), (6, .13), (7, .22), (8, .55), (9, .28), (10, .4), (11, .76), (12, 1.0)]
    k = io((t - 0.1) / (s.T * 0.80)) * 12
    L = []
    for u in np.arange(0, k + 1e-6, 0.08):
        i = min(11, int(u))
        L.append((lerp(x0, x1, u / 12), lerp(y0, y1, lerp(P[i][1], P[i + 1][1], u - i))))
    if len(L) > 1:
        g = Image.new("RGB", (W, H))
        ImageDraw.Draw(g).line(L, fill=(20, 150, 80), width=30, joint="curve")
        g = g.resize((W // 6, H // 6)).filter(ImageFilter.GaussianBlur(4)).resize((W, H))
        im = Image.fromarray(np.clip(np.asarray(im, np.int16) + np.asarray(g, np.int16), 0, 255).astype(np.uint8))
        d = ImageDraw.Draw(im)
        d.line(L, fill=(60, 236, 130), width=15, joint="curve")
        x, y = L[-1]
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=WHT)
    A = np.array(im)
    for q, yr in ((0, "2013"), (4, "2017"), (8, "2021"), (12, "2025")):
        put(A, text(yr, "S", 42, (150, 164, 196), shadow=0), lerp(x0, x1, q / 12) + (20 if q == 0 else -20 if q == 12 else 0), y0 + 52)
    tf = s.w("few")
    if t < tf + 0.3:
        put(A, text("nobody cared", "M", 100, (255, 255, 255), 0), 370, 560, pop(t, s.w("nobody") - 0.05), 1 - clamp((t - tf) / 0.3), 5)
    if k > 11.7:
        q = pop(t, 0.1 + s.T * 0.76)
        put(A, text("1 BTC = $126,000", "A", 128, GOLD, 8), W / 2, 300, q)
    return A


@card(2, "plan")
def _(s, t):
    A = land(s, t)
    put(A, bubble(["let me dig it up,", "we split the money!"], 72), W / 2, 560, pop(t, 0.12))
    put(A, box("TO: NEWPORT CITY COUNCIL", "A", 62, INK, YEL), W / 2, 330, 1, ease(t / 0.3))
    return A


@card(2, "cityno")
def _(s, t):
    A = land(s, t, 3.6, 0.55, 0.55)
    tn = s.w("no")
    if t > tn - 0.05:
        q = ease((t - tn + 0.05) / 0.16)
        put(A, stampim("NO", 430), W / 2, 640, lerp(2.0, 1, q), q, 10)
    td = s.w("dangerous")
    if t > td - 0.1:
        put(A, box("ENVIRONMENTAL RISK", "A", 84, INK, YEL), W / 2, 1020, pop(t, td - 0.1))
    return A


def _doc():
    if "doc" not in _C:
        w, h = 820, 900
        im = Image.new("RGBA", (w, h), (250, 245, 232, 255))
        d = ImageDraw.Draw(im)
        d.text((w / 2, 110), "HIGH COURT", font=font("A", 96), fill=INK, anchor="mm")
        d.line((90, 190, w - 90, 190), fill=(60, 56, 52), width=5)
        d.text((w / 2, 280), "Howells", font=font("B", 78), fill=INK, anchor="mm")
        d.text((w / 2, 355), "vs", font=font("S", 48), fill=(120, 112, 104), anchor="mm")
        d.text((w / 2, 430), "Newport City Council", font=font("B", 64), fill=INK, anchor="mm")
        for i in range(6):
            d.rounded_rectangle((100, 530 + i * 54, w - (100 if i < 5 else 380), 548 + i * 54), 9, fill=(206, 199, 184))
        _C["doc"] = im
    return _C["doc"]


@card(2, "court2")
def _(s, t):
    A = cbg("c2", (74, 48, 32), (22, 14, 10), 3)
    q = ease(t / 0.4)
    put(A, _doc(), W / 2, 760 + 500 * (1 - q), 0.98 + 0.03 * t / s.T, q, -2.5)
    t25 = s.w("in", s.w("2025", 1.5)) if not any(x == "2025" for x, _ in s.words) else s.w("2025")
    put(A, box("2025", "A", 120, WHT, RED), 830, 330, pop(t, t25), 1, 6)
    ts = s.w("throws")
    if t > ts:
        k = ease((t - ts) / 0.16)
        put(A, stampim("CASE DISMISSED", 134), W / 2, 960, lerp(2.0, 1, k), k, 9)
    return A


def _ad():
    if "ad" not in _C:
        w, h = 760, 640
        im = Image.new("RGBA", (w, h), (255, 246, 196, 255))
        d = ImageDraw.Draw(im)
        d.rectangle((18, 18, w - 19, h - 19), outline=INK, width=6)
        d.text((w / 2, 130), "WANTED", font=font("A", 170), fill=RED, anchor="mm")
        d.text((w / 2, 320), "1 used landfill", font=font("B", 82), fill=INK, anchor="mm")
        d.text((w / 2, 420), "(trash included)", font=font("S", 58), fill=(80, 74, 60), anchor="mm")
        d.text((w / 2, 540), "call: James Howells", font=font("S", 52), fill=INK, anchor="mm")
        _C["ad"] = im
    return _C["ad"]


@card(2, "buyland")
def _(s, t):
    A = land(s, t, 7.0, 0.92)
    k = back((t - 0.15) / 0.4)
    put(A, _ad(), W / 2, 640, k, clamp(t / 0.2), lerp(-14, 4, ease((t - 0.15) / 0.5)))
    return A


# ------------------------------------------------------------------ video 2: two guesses left
def _usb():
    if "usb" not in _C:
        w, h = 330, 760
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        x = np.linspace(0, 1, w, dtype=np.float32)
        body = np.zeros((h, w, 4), np.uint8)
        sh = 0.34 + 0.5 * np.exp(-((x - 0.28) / 0.16) ** 2) + 0.16 * np.exp(-((x - 0.8) / 0.1) ** 2)
        for c, v in enumerate((92, 98, 112)):
            body[..., c] = np.clip(v * sh * 1.35, 0, 255)[None]
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rounded_rectangle((10, 190, w - 11, h - 6), 60, fill=255)
        body[..., 3] = np.asarray(m)
        im.alpha_composite(Image.fromarray(body))
        met = np.zeros((h, w, 4), np.uint8)
        for c, v in enumerate((214, 218, 226)):
            met[..., c] = np.clip(v * (0.62 + 0.5 * np.exp(-((x - 0.4) / 0.14) ** 2)), 0, 255)[None]
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rectangle((78, 12, w - 79, 192), fill=255)
        met[..., 3] = np.asarray(m)
        im.alpha_composite(Image.fromarray(met))
        d = ImageDraw.Draw(im)
        d.rectangle((108, 52, 148, 92), fill=(60, 62, 70))
        d.rectangle((w - 149, 52, w - 109, 92), fill=(60, 62, 70))
        t = Image.new("RGBA", (460, 90), (0, 0, 0, 0))
        ImageDraw.Draw(t).text((230, 45), "ENCRYPTED", font=font("A", 74), fill=(232, 236, 244), anchor="mm")
        im.alpha_composite(t.rotate(90, expand=True), (w // 2 - 45, 250))
        _C["usb"] = im
    return _C["usb"]


def lamps(A, y, col, n=10, on=10, r=34):
    im = Image.fromarray(A)
    d = ImageDraw.Draw(im)
    for k in range(n):
        x = W / 2 - (n - 1) * 45 + k * 90
        c = col if k < on else (44, 50, 66)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline=WHT, width=4)
    A[:] = np.asarray(im)


@card(2, "tries")
def _(s, t):
    A = cbg("tr", (28, 36, 58), (8, 10, 18), 4)
    td = s.w("destroys") - 0.02
    u, dt = _usb(), t - td
    if dt < 0.1:
        a = 0 if dt < -0.5 else 10 * (dt + 0.5) / 0.6
        put(A, u, W / 2 + a * math.sin(t * 90), 740, pop(t, 0.0, 0.4), 1, 6 * math.sin(t * 1.6))
    else:
        k = clamp((dt - 0.1) / 1.0)
        r = random.Random(3)
        cx, cy = W / 2, 740
        for i in range(24):
            c, q = i % 4, i // 4
            p = u.crop((c * 82, q * 126, c * 82 + 82, q * 126 + 126))
            an, sp = r.uniform(0, math.tau), r.uniform(300, 900)
            e = 1 - (1 - k) ** 2
            put(A, p, cx - 124 + c * 82 + math.cos(an) * sp * e, cy - 316 + q * 126 + math.sin(an) * sp * e + 500 * k * k, 1, 1 - k ** 3, r.uniform(-300, 300) * k)
        y, x = np.ogrid[0:H, 0:W]
        g = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * (120 + 520 * k) ** 2)).astype(np.float32))[..., None] * (1 - k) ** 1.4
        A = np.clip(A + g * np.array([330, 190, 70], np.float32), 0, 255).astype(np.uint8)
    lamps(A, 1175, GRN if dt < 0 else RED, on=10 if dt >= 0 else min(10, int((t - 0.3) / 0.07)))
    tt = s.w("ten") - 0.05
    if dt < 0:
        put(A, text("10 TRIES", "A", 170, WHT, 8), W / 2, 225, pop(t, tt))
    else:
        put(A, text("SELF-DESTRUCTS", "A", 150, (255, 72, 60), 8), W / 2, 225, pop(t, td))
        tf = s.w("forever") - 0.05
        put(A, stampim("GONE", 330), W / 2, 740, lerp(1.9, 1, ease((t - tf) / 0.16)), ease((t - tf) / 0.16), 8)
    return A


@card(2, "guesses")
def _(s, t):
    A = cbg("tr", (28, 36, 58), (8, 10, 18), 4)
    t2, t8 = s.w("two") - 0.05, s.w("eight")
    im = Image.fromarray(A)
    d = ImageDraw.Draw(im)
    for k in range(10):
        c, r = k % 5, k // 5
        x, y = W / 2 - 380 + c * 190, 560 + r * 200
        d.rounded_rectangle((x - 80, y - 80, x + 80, y + 80), 26, fill=(44, 52, 74), outline=(74, 84, 112), width=4)
        tk = 0.1 + k * (t8 + 0.1) / 8
        if k < 8 and t > tk:
            q = 56 * back((t - tk) / 0.2)
            for a, b in ((1, 1), (1, -1)):
                d.line((x - q * a, y - q * b, x + q * a, y + q * b), fill=(255, 62, 56), width=24)
        elif k >= 8 and t > t2:
            g = 0.5 + 0.5 * math.sin(t * 7)
            d.rounded_rectangle((x - 80, y - 80, x + 80, y + 80), 26, outline=(int(90 + 90 * g), 255, int(130 + 60 * g)), width=11)
            d.text((x, y - 4), "?", font=font("A", 120), fill=WHT, anchor="mm")
    A = np.array(im)
    put(A, text("8 TRIES USED", "A", 130, WHT, 8), W / 2, 330, pop(t, 0.1))
    if t > t2:
        put(A, text("2 GUESSES LEFT", "A", 160, (74, 250, 140), 8), W / 2, 990, pop(t, t2))
    return A


@card(2, "hackers")
def _(s, t):
    A = cbg("hk", (10, 40, 24), (3, 10, 7), 5)
    im = Image.fromarray(A)
    d = ImageDraw.Draw(im)
    for c in range(22):                                                # code rain
        r = random.Random(c)
        y0 = (r.uniform(0, 1) * 2400 + t * r.uniform(260, 520)) % 2500 - 300
        for i in range(16):
            y = y0 - i * 46
            if -50 < y < H:
                v = max(0, 1 - i / 15)
                d.text((25 + c * 49, y), chr(33 + (r.randint(0, 90) + int(t * 9) * (i % 3 == 0) + i * 7) % 90), font=font("T", 44), fill=(int(20 + 30 * v), int(50 + 105 * v), int(34 + 50 * v)))
    A = np.array(im)
    if "hki" not in _C:
        import d2lib
        _C["hki"] = d2lib.ico_hacker(1000).resize((340, 340), Image.LANCZOS)
    for k, m in enumerate((["we can crack it"], ["let us try"], ["just say yes"])):
        y = 480 + k * 300
        put(A, _C["hki"], 220, y, pop(t, 0.05 + 0.22 * k))
        put(A, bubble(m, 66, tail=0.06), 670, y - 40, pop(t, 0.3 + 0.3 * k))
    tn = s.w("hasn't") - 0.05
    if t > tn:
        put(A, box("NOT YET", "A", 210, INK, YEL), W / 2, 760, pop(t, tn), 1, 5)
    return A


@card(2, "guess880")
def _(s, t):
    A = cbg("g8", (58, 42, 14), (14, 9, 4), 6)
    im = Image.fromarray(A)
    d = ImageDraw.Draw(im)
    for k in range(2):
        x = W / 2 - 190 + k * 380
        d.rounded_rectangle((x - 150, 430, x + 150, 760), 40, fill=(40, 28, 8), outline=GOLD, width=12)
        d.text((x, 590), "?", font=font("A", 240), fill=GOLD, anchor="mm")
    A = np.array(im)
    put(A, text("2 GUESSES", "A", 130, WHT, 8), W / 2, 320, pop(t, 0.05))
    tc = s.w("those", 1.0)
    k = 1 - (1 - clamp((t - tc) / (s.T - tc - 0.9))) ** 3
    if t > tc:
        put(A, text(f"${int(round(880_000_000 * k)):,}", "A", 176, GOLD, 9), W / 2, 930, 0.8 + 0.2 * pop(t, tc))
        put(A, text("at bitcoin's peak", "S", 56, (236, 222, 190)), W / 2, 1075, 1, ease((t - tc) / 0.4))
    return A


# ------------------------------------------------------------------ video 3
def _k2():
    os.environ.setdefault("VID", "3")
    sys.path.insert(0, f"{R}/v3")
    import kit2
    return kit2


@card(3, "blenheim")
def _(s, t):
    k = t / 4.2
    im = cv2.bilateralFilter(cv2.imread(f"{R}/project3/photos/blenheim.jpg")[..., ::-1].copy(), 5, 12, 3) if "bl" not in _C else _C["bl"]
    _C["bl"] = im
    A = window(im, lerp(0.56, 0.70, io(k)), lerp(0.56, 0.48, k), 800)
    A = np.clip(A * vign(0.4, 0.5), 0, 255).astype(np.uint8)
    q = ease((t - 0.12) / 0.3)
    put(A, pinim(80), 150, 330 + 30 * (1 - q), 1, q)
    put(A, text("Blenheim Palace, England", "B", 60, WHT, 3), 590, 330, 1, q)
    return A


@card(3, "churchill")
def _(s, t):
    A = np.clip(cv2.GaussianBlur(window(_C["bl"] if "bl" in _C else cv2.imread(f"{R}/project3/photos/blenheim.jpg")[..., ::-1].copy(), 0.66, 0.50, 800), (0, 0), 9) * 0.72, 0, 255).astype(np.uint8)
    tw = s.w("birthplace") - 0.2
    im = _k2().cutout("churchill", 1230)
    q = ease((t - tw) / 0.5)
    put(A, im, W / 2 + 10, H - 615 + 60 + (1 - q) * 1300)
    put(A, box("born here in 1874", "B", 64, INK, WHT), W / 2, 380, pop(t, s.w("winston") + 0.1))
    return A


@card(3, "fort_pol")
def _(s, t):
    K = _k2()
    import d2_a  # noqa: F401  (its ghost sprite)
    A = np.full((H, W, 3), 244, np.float32) * vign(0.32, 0.45) * np.array([0.965, 0.98, 1.0], np.float32)
    A = np.clip(A, 0, 255).astype(np.uint8)
    b, g = K.sprite("brick", 250), d2_a._ghostim()
    tn, tm = s.w("never") - 0.08, s.w("most") - 0.05
    n = 0
    for j in range(5):
        for i in range(3):
            x, y = 230 + i * 300, 470 + j * 190
            q = back((t - 0.02 - 0.02 * n) / 0.35)
            u = 0 if n < 2 else clamp((t - tm - 0.04 * (n - 2)) / 0.42)
            if u < 1 and t > 0.02 + 0.02 * n:
                put(A, b, x, y - 420 * u * u, 1.0 * q, 1 - u, -10 * u)
            if u > 0:
                put(A, g, x, y, 1.0, clamp(u * 1.4))
                put(A, text("?", "B", 100, (150, 158, 170), shadow=0), x, y, 1, clamp(u * 1.4))
            n += 1
    tc = s.w("caught") - 0.05
    if t > tc:
        put(A, K.sprite("cuffs"), 380, 470, 1.3 * pop(t, tc), 1, 6)
        put(A, text("found", "B", 86, (0, 150, 40), shadow=0), 380, 300, pop(t, tc + 0.1))
    if t > tn:
        put(A, stampim("STILL MISSING", 170), W / 2, 860, lerp(1.8, 1, ease((t - tn) / 0.16)), ease((t - tn) / 0.16), 8)
    return A


# ------------------------------------------------------------------ video 4: the heart that stopped
def beat(u):
    g = lambda m, q, a: a * math.exp(-((u - m) / q) ** 2)  # noqa: E731
    return g(0.18, 0.030, 0.16) + g(0.285, 0.010, -0.16) + g(0.32, 0.013, 1.0) + g(0.355, 0.012, -0.30) + g(0.56, 0.045, 0.26)


@card(4, "bl_ecg")
def _(s, t):
    if "ecg" not in _C:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        B = np.zeros((H, W, 3), np.float32) + np.array([5, 14, 12], np.float32)
        B += np.exp(-(((x - 540) / 800) ** 2 + ((y - 800) / 900) ** 2))[..., None] * np.array([4, 22, 16], np.float32)
        g = ((x % 60 < 1.8) | (y % 60 < 1.8)) * 0.5 + ((x % 300 < 3) | (y % 300 < 3)) * 0.5
        _C["ecg"] = (B + g[..., None].astype(np.float32) * np.array([6, 40, 30], np.float32), y, x)
    A, y, x = _C["ecg"]
    A = A.copy()
    ts, tm, td = s.w("stopped"), s.w("fourteen"), s.w("clinically")
    v, yb, xh, P = 470.0, 930, 860, 0.72
    sig = lambda q: 0.0 if q > ts + 0.10 else beat((q % P) / P) * (1 if q < ts - 0.42 else 0.55)  # noqa: E731
    X = np.arange(0, xh, 2.0)
    Y = np.array([yb - 330 * sig(t - (xh - q) / v) for q in X])
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).line([(float(a), float(b)) for a, b in zip(X, Y)], fill=255, width=13, joint="curve")
    flat = t > ts + 0.10
    col = np.array((255, 62, 54) if flat else (60, 255, 150), np.float32)
    f = np.clip((x - 20) / 600, 0.05, 1)[..., None]
    M = np.asarray(m, np.float32) / 255
    for q, k in ((0, 1.0), (9, 0.9), (30, 0.8)):
        L = M if not q else cv2.GaussianBlur(M, (0, 0), q)
        A += L[..., None] * col * k * f
    r = np.hypot(x - xh, y - Y[-1])
    A += (np.exp(-(r / 17) ** 2) * 1.2 + np.exp(-(r / 70) ** 2) * 0.45)[..., None] * (col * 0.6 + 100)
    A = np.clip(A * vign(0.4, 0.6), 0, 255).astype(np.uint8)
    pc = (255, 74, 64) if flat else (70, 255, 160)
    if t < tm - 0.35:
        put(A, text("0" if flat else "84", "B", 250, pc, shadow=0), W / 2, 340, 1, 1 if not flat or math.sin(t * 9) > -0.3 else 0.4)
        put(A, text("heart rate", "S", 56, (150, 190, 176), shadow=0), W / 2, 500)
    else:
        u = clamp((t - tm + 0.3) / 1.25)
        q = int(14 * 60 * (1 - (1 - u) ** 1.7)) + (int((t - tm - 0.95) * 24) if u >= 1 else 0)
        put(A, clockim(f"{q // 60:02d}:{q % 60:02d}", 260), W / 2, 420, pop(t, tm - 0.35))
        put(A, text("no heartbeat", "S", 60, (255, 120, 110), shadow=0), W / 2, 610, 1, ease((t - tm) / 0.3))
    return A


def render(sid):
    v, f = CARDS[sid]
    s = Sh(v, sid)
    out = f"{R}/renders_shorts/cards/{sid}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12",
                          "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "1", out + ".t.mp4"], stdin=subprocess.PIPE)
    for i in range(s.n):
        p.stdin.write(np.ascontiguousarray(f(s, i / FPS)).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(out + ".t.mp4", out)
    return sid, s.n


def still(a):
    sid, q = a
    v, f = CARDS[sid]
    s = Sh(v, sid)
    if sid == "churchill":
        CARDS["blenheim"][1](Sh(3, "blenheim"), 0)
    im = cv2.resize(f(s, q * s.T), (300, 533), interpolation=cv2.INTER_AREA)
    return cv2.putText(np.ascontiguousarray(im), f"{sid} {q}", (6, 16), 0, 0.5, (255, 0, 255), 1, cv2.LINE_AA)


if __name__ == "__main__":
    cv2.setNumThreads(1)
    a = sys.argv[1:]
    sh = a[a.index("--sheet") + 1] if "--sheet" in a else None
    ids = [x for x in a if x in CARDS] or list(CARDS)
    with ProcessPoolExecutor(4) as ex:
        if sh:
            L = list(ex.map(still, [(i, q) for i in ids for q in (0.12, 0.5, 0.95)]))
            while len(L) % 9:
                L.append(np.zeros_like(L[0]))
            cv2.imwrite(sh, np.vstack([np.hstack(L[i:i + 9]) for i in range(0, len(L), 9)])[..., ::-1], [1, 88])
        else:
            for r in ex.map(render, ids):
                print(*r, flush=True)
