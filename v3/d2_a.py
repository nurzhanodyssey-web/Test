"""2D shots, part 1: hook, the beach, the golden toilet, Hatton Garden, Fortaleza."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import functools
import math
import os
import random

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from kit2 import *  # noqa: F401,F403
import kit2  # noqa: F401


def fly(im, c, P, t0, d, s0, s1, r0=0, r1=0, a=1.0):
    """sprite moving along points P"""
    u = (c.t - t0) / d
    if u <= 0 or u >= 1:
        return u >= 1
    e = ease(u, "io")
    q = e * (len(P) - 1)
    i = min(len(P) - 2, int(q))
    x, y = P[i] + (P[i + 1] - P[i]) * (q - i)
    c.lay(im, x, y, s0 + (s1 - s0) * e, r0 + (r1 - r0) * e, a * min(1, u * 8, (1 - u) * 10), (0.5, 0.5), (6, 10, 8, 0.35))
    return False


@d2("h_nk")
def _(c):
    c.mcam([(-0.4, 104, 30, 105), (1.05, 127.3, 40.0, 21), (c.T + 0.5, 127.3, 40.05, 17.5)])
    g = c.k(0.10, 0.7, "io")
    c.map({"North Korea": (MR, min(1, g * 2))}, grow={"North Korea": (127.0, 40.0, 9 * g)})
    x, y = c.ll(127.0, 40.15)
    c.tag("north korea", x + 10, c.ll(127, 43.6)[1], (190, 0, 6), 0.45, 58, "B", sh=0.0)
    tr = c.w("robs") - 0.12
    n = 11
    hit = 0.0
    for i in range(n):
        a = 2 * math.pi * (i * 0.381 % 1)
        p0 = (x + 1250 * math.cos(a), y + 820 * math.sin(a))
        t0 = tr + 0.30 + 0.115 * i
        fly(sprite("bundle", 120), c, arc(p0, (x, y - 10), 0.20), t0, 0.62, 1.25, 0.42, 40 * math.sin(i * 2.1), 220)
        q = (c.t - t0 - 0.60) / 0.22
        if 0 < q < 1:
            hit = max(hit, math.sin(math.pi * q))
    if c.t > tr:
        b = kit2._bounce((c.t - tr) / 0.42)
        lk = math.sin((c.t - tr) * 6.0)
        mask(c, x, y - (1 - b) * 700 + 8, 400, 1.0, (1.0 if lk > 0 else -1.0, 0.2), 2.5 * math.sin(c.t * 3), 1 + 0.07 * hit)
    c.vig(0.30, 0.70)


# ------------------------------------------------------------------ the dictionary
WORDS_ = [
    ("loom", "/luːm/", "noun", "a machine for making cloth by weaving threads together."),
    ("loon", "/luːn/", "noun", "a large diving bird with a loud, strange cry."),
    ("loop", "/luːp/", "noun", "a line that curves round and crosses itself; anything that ends where it began."),
    ("loophole", "/ˈluːphəʊl/", "noun", "a gap in a law that lets people avoid it without breaking it."),
    ("loose", "/luːs/", "adjective", "not tight; not fixed in place; free."),
    ("loot", "/luːt/", "noun", "goods taken by force, especially in a war; money or valuables that have been stolen."),
    ("lop", "/lɒp/", "verb", "to cut off, as a branch from a tree."),
    ("lope", "/ləʊp/", "verb", "to run with long, easy steps."),
    ("lord", "/lɔːd/", "noun", "a man of high rank; a master or ruler."),
    ("lose", "/luːz/", "verb", "to no longer have something; to fail to keep it."),
    ("lost", "/lɒst/", "adjective", "unable to find the way; that cannot be found."),
    ("lot", "/lɒt/", "noun", "a large number or amount; an item sold at an auction."),
]
ORIG = ("origin", "late 18th century: from the Hindi word ", "lūṭ", ", “to rob, to plunder”. It came home with the soldiers of the East India Company.")


@functools.lru_cache(2)
def dictionary():
    """page picture and the places of the interesting words {name: (x0, y0, x1, y1)}"""
    w, h = 3300, 2300
    im = kit2.paper(w, h, (247, 242, 229), 5, 0.7, 0.12).copy()
    d = ImageDraw.Draw(im)
    ink = (34, 30, 28)
    B = {}
    fdj = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    from PIL import ImageFont
    ph = ImageFont.truetype(fdj, 46)
    d.text((170, 90), "loom", font=font("NB", 66), fill=ink)
    d.text((w - 170, 90), "lot", font=font("NB", 66), fill=ink, anchor="ra")
    d.text((w / 2, 96), "742", font=font("N", 56), fill=ink, anchor="ma")
    d.line((160, 190, w - 160, 190), fill=ink, width=5)
    d.line((w / 2, 230, w / 2, h - 90), fill=(150, 142, 130), width=3)

    def wrap(s, f, x, x0, x1, y, lh, fill=ink):
        for wd in s.split(" "):
            ww = d.textlength(wd + " ", font=f)
            if x + ww > x1 and x > x0:
                x, y = x0, y + lh
            d.text((x, y), wd, font=f, fill=fill, anchor="ls")
            x += ww
        return x, y
    cols = [WORDS_[:5], WORDS_[5:]]
    for ci, L in enumerate(cols):
        x0, x1 = 170 + ci * (w / 2), w / 2 - 70 + ci * (w / 2 - 60)
        y = 330
        for wd, pr_, pos, df in L:
            f = font("NB", 84)
            d.text((x0, y), wd, font=f, fill=ink, anchor="ls")
            xx = x0 + d.textlength(wd, font=f)
            if wd == "loot":
                B["loot"] = (x0 - 8, y - 72, xx + 8, y + 16)
            d.text((xx + 30, y), pr_, font=ph, fill=(90, 84, 78), anchor="ls")
            x2 = xx + 30 + d.textlength(pr_, font=ph)
            if wd == "loot":
                B["ipa"] = (xx + 22, y - 54, x2 + 8, y + 16)
            d.text((x2 + 26, y), pos, font=font("NI", 60), fill=(70, 64, 60), anchor="ls")
            y += 78
            yy = y
            _, y = wrap(df, font("N", 62), x0 + 40, x0 + 40, x1, y, 74)
            if wd == "loot":
                B["def"] = (x0 + 34, yy - 52, x1, y + 16)
                y += 86
                B["orig0"] = (x0 + 30, y - 56)
                d.text((x0 + 40, y), "ORIGIN", font=font("B", 40), fill=(150, 30, 28), anchor="ls")
                x, y = wrap(ORIG[1].strip(), font("N", 62), x0 + 230, x0 + 40, x1, y, 74)
                xa = x
                d.text((x, y), "lūṭ", font=ImageFont.truetype(fdj.replace("Serif.ttf", "Serif-Bold.ttf"), 54), fill=ink, anchor="ls")
                x += 108
                B["lut"] = (xa - 6, y - 56, x - 6, y + 16)
                x, y = wrap(ORIG[3].strip(" ,").strip(), font("N", 62), x + 8, x0 + 40, x1, y, 74)
                B["orig1"] = (x1, y + 16)
            y += 128
    return np.asarray(im), B


def page_view(c, K):
    """page seen at K = [(t, centre x, centre y, page pixels across the frame)]; returns page -> screen"""
    pg, B = dictionary()
    x, y, w = kit2.path(c.t, [(k[0], k[1], k[2], math.log(k[3])) for k in K])
    k = W / math.exp(w)
    M = np.array([[k, 0, W / 2 - k * x], [0, k, H / 2 - k * y]])
    src, m = pg, k
    if k < 0.6:
        src = _pg2()
        M = np.array([[2 * k, 0, W / 2 - k * x], [0, 2 * k, H / 2 - k * y]])
    o = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(58, 44, 36))
    c.set(o)
    return (lambda a, b: ((a - x) * k + W / 2, (b - y) * k + H / 2)), k, B


@functools.lru_cache(1)
def _pg2():
    return cv2.pyrDown(dictionary()[0])


@d2("h_word")
def _(c):
    pg, B = dictionary()
    lx, ly = B["loot"][0], B["loot"][1]
    S, k, B = page_view(c, [(-0.3, 1750, 1000, 2900), (1.75, lx + 560, ly + 190, 1480), (c.T + 0.6, lx + 545, ly + 175, 1370)])
    L = [B["loot"][:2] + B["ipa"][2:], (B["orig0"][0], B["orig0"][1], B["orig1"][0] - 16, B["orig0"][1] + 71)]
    L += [(B["orig0"][0], B["orig0"][1] + 74 * i, B["orig1"][0] - (16 if i == 1 else 420), B["orig0"][1] + 71 + 74 * i) for i in (1, 2)]
    for q in L:                                                        # censored: the punch line comes at the end of the video
        a, b = S(q[0], q[1]), S(q[2], q[3])
        c.rect(a[0] - 4, a[1], b[0] + 4, b[1] - 1, (14, 14, 16), r=3)
    t = c.w("word") - 0.12
    x, y = S((B["loot"][0] + B["loot"][2]) / 2, B["loot"][1])
    c.arrow(x, y - 14, 1.15, c.w("new") - 0.05)
    c.note("wait for it...", S(B["ipa"][2], 0)[0] + 230, y - 105, t, 92, 4)
    c.vig(0.62, 0.52)


# ------------------------------------------------------------------ the beach
@d2("jam_map")
def _(c):
    T1 = c.w("beach") + 0.15
    z, q = kit2.sat(c, "jamaica", [(-0.25, 15000, 6, 12), (T1, 21, 0, 0), (c.T + 0.8, 16.5, 0, 0)])
    c.vig(0.45, 0.62)
    c.text("2008", W / 2, 120, 92, WHT, "B", c.w("2008") - 0.05, t1=c.w("beach") - 0.1)
    p = z.project(18.4885, -77.5880, q[0], q[1], dla=q[2], dlo=q[3])
    if p and c.t > c.w("noticed") - 0.1:
        c.pin(p[0], p[1], c.w("noticed") + 0.05, 84)
    if p:
        c.circle(p[0] + 8, p[1] + 2, 215, 92, c.w("missing") - 0.08, 0.45, RED, 11, 3)
        c.note("beach was here", p[0] + 430, p[1] - 170, c.w("missing") + 0.16, 92, 4)
    c.cap("coral spring, jamaica", c.w("Jamaica") + 0.05, True)


@functools.lru_cache(1)
def _billboard():
    z = 2
    w, h = 760, 470
    L = Image.new("RGBA", (w * z, (h + 330) * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x in (150, w - 190):
        d.rectangle((x * z, 380 * z, (x + 34) * z, (h + 330) * z), fill=(120, 84, 52, 255))
        d.rectangle(((x + 24) * z, 380 * z, (x + 34) * z, (h + 330) * z), fill=(92, 62, 38, 255))
    d.rectangle((0, 0, w * z, h * z), fill=(98, 66, 40, 255))
    g = np.zeros((h * z - 36 * z, w * z - 36 * z, 3), np.float32)
    y = np.linspace(0, 1, g.shape[0])[:, None, None]
    g[:] = np.array((22, 120, 190)) * (1 - y) + np.array((250, 206, 120)) * y
    L.paste(Image.fromarray(g.astype(np.uint8)), (18 * z, 18 * z))
    d.ellipse((550 * z, 40 * z, 680 * z, 170 * z), fill=(255, 240, 170, 255))
    for i, (x, hh) in enumerate(((60, 200), (180, 270), (320, 340), (470, 250), (590, 190))):
        d.rectangle((x * z, (h - 60 - hh * 0.62) * z, (x + 118) * z, (h - 60) * z), fill=(250, 250, 252, 255))
        for a in range(4):
            for b in range(int(hh * 0.62 / 30)):
                d.rectangle(((x + 12 + a * 26) * z, (h - 74 - b * 28 - 14) * z, (x + 28 + a * 26) * z, (h - 74 - b * 28) * z), fill=(96, 160, 200, 255))
    d.rectangle((18 * z, (h - 62) * z, (w - 18) * z, (h - 18) * z), fill=(240, 214, 160, 255))
    d.text((w / 2 * z, 74 * z), "COMING SOON", font=font("B", 40 * z), fill=(255, 255, 255, 255), anchor="mm")
    d.text((w / 2 * z, 140 * z), "LUXURY RESORT", font=font("A", 82 * z), fill=(255, 255, 255, 255), anchor="mm", stroke_width=3 * z, stroke_fill=(14, 60, 104, 255))
    return L.resize((w, h + 330), Image.LANCZOS)


@d2("resort")
def _(c):
    S = c.pic("beach", [(-0.2, 1.02, 0.50, 0.50), (c.T + 0.4, 1.16, 0.56, 0.60)], 1.10, 1.02, 1.04)
    x, y = S(0.60, 0.80)
    t = c.w("luxury") - 0.16
    if c.t > t:
        b = kit2._bounce((c.t - t) / 0.5)
        c.lay(_billboard(), x, y - (1 - b) * 900 + 60, 0.80, 0, 1, (0.5, 1.0), (16, 20, 16, 0.38))
    c.note("sand not included", x - 625, y + 6, c.w("resort") + 0.12, 92, -3)
    c.vig(0.42, 0.62)
    c.cap("trelawny, jamaica", 0.2, True)


@d2("cz_map")
def _(c):
    c.mcam([(-0.2, -28, 34, 120), (1.65, 15.6, 49.9, 21), (c.T + 0.5, 15.5, 49.9, 18.5)])
    t = c.w("Czech") - 0.25
    g = c.k(t, 0.5, "io")
    c.map({"Czechia": (MB, min(1, g * 2))}, grow={"Czechia": (15.4, 49.8, 6 * g)})
    a, b = c.ll(12.95, 49.95), c.ll(18.15, 49.55)
    c.spell("czech republic", a, b, 0.66 * c.M[2], t + 0.12, -0.012, dt=0.028)
    c.text("2012", W / 2, 116, 92, (30, 60, 110), "B", 0.35, shadow=0.0)
    x, y = c.ll(12.75, 50.13)
    c.pin(x, y, c.w("Republic") + 0.1, 96)
    c.tag("a steel bridge", x - 10, y - 128, (190, 0, 6), c.w("Republic") + 0.32, 50, "B", sh=0.0)
    c.vig(0.28, 0.72)


# ------------------------------------------------------------------ the golden toilet
def _blen(c, t):
    return kit2.path(t, [(-0.2, 1.0, 0.50, 0.52), (4.6, 1.20, 0.66, 0.46)], lambda u: u)


@d2("blenheim")
def _(c):
    z = _blen(c, c.t)
    c.pic("blenheim", [(0, *z)], 1.06, 1.02, 1.03)
    c.vig(0.42, 0.62)
    c.cap("blenheim palace, england", 0.12, True)


@d2("churchill")
def _(c):
    z = _blen(c, c.t + 45 / 24)
    b = c.k(0.05, 0.6, "io")
    c.pic("blenheim", [(0, *z)], 1.06 - 0.4 * b, 1.02 - 0.24 * b, 1.03, blur=5 * b)
    c.vig(0.42 + 0.2 * b, 0.62)
    t = c.w("birthplace") - 0.18
    im = cutout("churchill", 1010)
    q = c.k(t, 0.55, "out")
    if c.t > t:
        c.lay(im, 1545, 1125 + (1 - q) * 760, 0.97 + 0.03 * (c.t - t) / 2, 0, 1, (0.5, 1.0), (22, 16, 26, 0.55))
    c.lab("born here in 1874", 430, 560, (985, 410), WHT, c.w("Winston") + 0.2, 62, "R", 5)
    c.text("winston churchill", 1500, 985, 66, WHT, "R", c.w("Winston") - 0.05)


@functools.lru_cache(1)
def _poster():
    w, h = 1100, 1480
    im = kit2.paper(w, h, (244, 238, 220), 9, 1.0, 0.16).convert("RGBA")
    d = ImageDraw.Draw(im)
    ink = (30, 26, 24)
    d.text((w / 2, 150), "MISSING", font=font("A", 250), fill=(188, 20, 24), anchor="mm")
    d.rectangle((150, 300, w - 150, 960), fill=(214, 206, 188), outline=ink, width=6)
    t = sprite("toilet", 610)
    from kit2 import _shadow
    s, p = _shadow(t, 16)
    im.alpha_composite(s, (int(w / 2 - t.width / 2) - p + 14, 322 - p + 16))
    im.alpha_composite(t, (int(w / 2 - t.width / 2), 322))
    for y, s_, k, z in ((1035, "GOLD TOILET", "B", 100), (1130, "18-carat  ·  fully working", "R", 58), (1212, "Answers to the name “America”", "R", 58), (1294, "Last seen: Blenheim Palace,", "R", 50), (1356, "14 September 2019", "R", 50)):
        d.text((w / 2, y), s_, font=font(k, z), fill=ink, anchor="mm")
    n = 9
    for i in range(n):
        x = i * w / n
        d.line((x, 1408, x, h), fill=(120, 112, 98), width=3)
    d.line((0, 1408, w, 1408), fill=(150, 142, 126), width=2)
    return im


@functools.lru_cache(1)
def _wall():
    """painted brick wall (float RGB)"""
    r = np.random.default_rng(4)
    w, h = 2300, 1300
    a = np.zeros((h, w), np.float32) + 0.60
    bh, bw = 78, 236
    for j in range(h // bh + 1):
        o = (j % 2) * bw // 2
        for i in range(-1, w // bw + 1):
            x0, y0 = max(0, i * bw + o + 5), j * bh + 5
            a[y0:y0 + bh - 10, x0:max(0, i * bw + o + bw - 5)] = 0.76 + r.normal() * 0.030
    n = cv2.resize(r.normal(size=(h // 5, w // 5)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * 0.018
    a = cv2.GaussianBlur(a, (0, 0), 1.6) + n + r.normal(size=(h, w)).astype(np.float32) * 0.010
    sh = a - np.roll(np.roll(cv2.GaussianBlur(a, (0, 0), 3), 4, 0), 4, 1)
    a = a + sh * 0.9
    return np.clip(a[..., None] * np.array([196, 206, 220], np.float32) * 1.10, 0, 255).astype(np.uint8)


def stamp(s, size, col=(206, 18, 22), k="A"):
    f = font(k, size)
    d = ImageDraw.Draw(Image.new("L", (4, 4)))
    b = d.textbbox((0, 0), s, font=f)
    p = int(size * 0.32)
    m = Image.new("L", (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((8, 8, m.width - 9, m.height - 9), size * 0.12, outline=255, width=int(size * 0.075))
    d.text((p - b[0], p - b[1]), s, font=f, fill=255)
    r = np.random.default_rng(3)
    n = cv2.resize(r.normal(size=(m.height // 6 + 2, m.width // 6 + 2)).astype(np.float32), m.size, interpolation=cv2.INTER_CUBIC)
    n2 = r.random((m.height, m.width))
    a = np.asarray(m, np.float32) * np.clip(1.15 - 0.30 * (n > 0.9) - 0.35 * (n2 > 0.965), 0, 1) * 0.94
    L = Image.new("RGBA", m.size, (*col, 0))
    L.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))
    return L


_ST = {}


def slam(c, s, x, y, size, t0, rot=-10, col=(206, 18, 22), k="A"):
    """rubber stamp hitting the page"""
    if c.t < t0:
        return
    if (s, size, col, k) not in _ST:
        _ST[(s, size, col, k)] = stamp(s, size, col, k)
    q = min(1, (c.t - t0) / 0.13)
    c.lay(_ST[(s, size, col, k)], x, y, 1.9 - 0.9 * q * q, rot, min(1, q * 1.6))


@d2("t_gone")
def _(c):
    z = 1 + 0.05 * c.t
    c.pic(_wall(), [(0, 1.0, 0.5, 0.5), (c.T, 1.06, 0.5, 0.5)], kind=lambda u: u)
    t = c.w("found") - 0.10
    hit = max(0, 1 - abs(c.t - t - 0.14) / 0.10) if c.t > t else 0
    c.lay(_poster(), W / 2, H / 2 + 40 - 8 * c.t, 0.83 * z * (1 - 0.012 * hit), 2.4 + 0.5 * math.sin(c.t), 1, (0.5, 0.44), (18, 24, 22, 0.5))
    slam(c, "NEVER FOUND", W / 2 + 10, 640, 178, t, -11)
    c.vig(0.55, 0.55)


# ------------------------------------------------------------------ Hatton Garden
@d2("london")
def _(c):
    cut = c.w("London") - 0.14
    if c.t < cut:
        z, q = kit2.sat(c, "london", [(-0.35, 11000, 4, -22), (cut + 0.15, 30, 0, 0)])
        c.vig(0.45, 0.62)
        c.text("easter weekend", W / 2, 116, 72, WHT, "R", 0.12)
        c.text("2015", W / 2, 216, 104, WHT, "B", c.w("2015") - 0.06)
        return
    c.pic("london", [(cut, 1.04, 0.50, 0.62), (c.T + 0.5, 1.16, 0.60, 0.66)], 1.05, 1.06, 1.03, kind=lambda u: u)
    c.vig(0.40, 0.62)
    c.cap("london, england", c.w("London"), True)


@d2("hg_street")
def _(c):
    c.fill((8, 8, 10))
    P = [("hatton1", 0.50, 0.50), ("hatton3", 0.50, 0.50), ("hatton2", 0.48, 0.56)]
    for i, (n, u, v) in enumerate(P):
        q = c.k(0.02 + 0.13 * i, 0.6, "out")
        x0 = i * 640 + 4
        dy = int(round((1 - q) * 1080)) * (1 if i % 2 == 0 else -1)
        L = c.im
        c.fill((8, 8, 10))
        c.pic(n, [(0, 1.02, u, v), (c.T, 1.13, u, v - 0.03)], 1.05, 1.03, 1.04, box=(x0, 0, x0 + 632, 1080), kind=lambda k: k, minw=1300)
        s = c.im.crop((x0, 0, x0 + 632, 1080))
        L.paste(s, (x0, dy))
        c.im = L
    t = c.w("diamond") - 0.1
    if c.t > t:
        q = c.k(t, 0.45, "back")
        c.lay(sprite("dia", 420), W / 2, 330 + 10 * math.sin(c.t * 3), 0.62 * q, -8 + 10 * (c.t - t), 1, (0.5, 0.5), (0, 24, 24, 0.55))
        for i, (a, b, d_) in enumerate(((-230, -120, 0.25), (250, 40, 0.42), (40, -170, 0.6))):
            u = (c.t - t - d_) / 0.55
            if 0 < u < 1:
                star(c, W / 2 + a * 0.7, 330 + b * 0.7, 120 * math.sin(math.pi * u))
    c.vig(0.50, 0.60)
    c.cap("hatton garden, london", c.w("Hatton") + 0.05, True)


@functools.lru_cache(1)
def _star():
    z = 400
    y, x = np.mgrid[-1:1:z * 1j, -1:1:z * 1j].astype(np.float32)
    a = np.exp(-(np.abs(x) * 26 + np.abs(y) * 2.6)) + np.exp(-(np.abs(y) * 26 + np.abs(x) * 2.6)) + 0.9 * np.exp(-(x * x + y * y) * 90)
    a *= np.clip(1 - np.hypot(x, y), 0, 1)
    L = Image.new("RGBA", (z, z), (255, 255, 255, 0))
    L.putalpha(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)))
    return L


def star(c, x, y, r):
    c.lay(_star(), x, y, r / 200, 10)


@functools.lru_cache(1)
def _news():
    """front page of an invented newspaper"""
    w, h = 1900, 2300
    im = kit2.paper(w, h, (236, 230, 214), 12, 1.2, 0.10).copy()
    d = ImageDraw.Draw(im)
    ink = (28, 26, 24)
    d.text((w / 2, 150), "The Morning Paper", font=font("G", 210), fill=ink, anchor="mm")
    d.line((80, 268, w - 80, 268), fill=ink, width=6)
    d.text((90, 300), "LONDON", font=font("N", 44), fill=ink, anchor="lm")
    d.text((w / 2, 300), "MAY 2015", font=font("N", 44), fill=ink, anchor="mm")
    d.text((w - 90, 300), "PRICE: ONE PENSION", font=font("N", 44), fill=ink, anchor="rm")
    d.line((80, 332, w - 80, 332), fill=ink, width=6)
    d.text((w / 2, 440), "MEET THE", font=font("NB", 120), fill=ink, anchor="mm")
    d.text((w / 2, 618), "DIAMOND WHEEZERS", font=font("A", 224), fill=ink, anchor="mm")
    d.text((w / 2, 780), "Gang of pensioners emptied 73 safe deposit boxes over Easter", font=font("NI", 62), fill=ink, anchor="mm")
    pic = None
    for sid, f in (("hg_pens", 60), ("hg_76", 30), ("hg_sneak", 40)):
        p = f"{kit2.R}/{REN}/b/{sid}.mp4"
        if os.path.exists(p):
            v = cv2.VideoCapture(p)
            v.set(cv2.CAP_PROP_POS_FRAMES, f)
            ok, fr = v.read()
            if ok:
                pic = Image.fromarray(fr[..., ::-1])
                break
    if pic is None:
        pic = Image.fromarray(kit2.photo("hatton2", 1300)).crop((0, 300, 1300, 1031))
    pw, ph_ = 1180, 700
    pic = pic.resize((int(ph_ * pic.width / pic.height), ph_), Image.LANCZOS)
    pic = pic.crop(((pic.width - pw) // 2, 0, (pic.width + pw) // 2, ph_))
    im.paste(kit2.halftone(pic, 6), (90, 860))
    d.rectangle((90, 860, 90 + pw, 860 + ph_), outline=ink, width=4)
    r = random.Random(3)

    def col(x0, x1, y0, y1):
        y = y0
        while y < y1:
            e = x1 if r.random() > 0.12 else x0 + (x1 - x0) * r.uniform(0.3, 0.8)
            x = x0
            while x < e - 10:
                ww = r.uniform(18, 74)
                d.rectangle((x, y, min(e, x + ww), y + 9), fill=(96, 91, 84))
                x += ww + 12
            y += 23
    col(1310, 1560, 862, 1560)
    col(1590, 1815, 862, 1560)
    d.text((90, 1650), "“WE JUST WANTED TO", font=font("NB", 76), fill=ink)
    d.text((90, 1730), "RETIRE IN PEACE”", font=font("NB", 76), fill=ink)
    for i in range(4):
        col(90 + i * 435, 90 + i * 435 + 400, 1850 if i < 2 else 1640, 2230)
    return im.convert("RGBA")


@d2("hg_paper")
def _(c):
    c.fill((22, 20, 22))
    A = c.arr()
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    a = np.arctan2(y - H / 2, x - W / 2)
    r = 0.5 + 0.5 * np.sin(a * 14 + c.t * 1.2)
    c.set(A + (r[..., None] * 0.55 + 0.2) * np.array((150, 24, 26), np.float32) * (1 - np.clip(np.hypot(x - W / 2, y - H / 2) / 1500, 0, 0.7))[..., None])
    n = _news()
    q = ease(c.t / 0.62, "out")
    s = 0.03 + 0.69 * q + 0.055 * max(0, c.t - 0.6)
    rot = (1 - q) * 900 - 3 + 1.2 * c.t
    k = 8 if q < 0.90 else 4 if q < 0.985 else 1
    if k > 1:                                                          # spin blur
        acc = 0
        base = c.im.copy()
        for i in range(k):
            q2 = ease((c.t + i * 0.030 / k) / 0.62, "out")
            c.im = base.copy()
            c.lay(n, W / 2, H / 2 + 190 * q2, 0.03 + 0.69 * q2, (1 - q2) * 900 - 3, 1, (0.5, 0.5), (10, 18, 26, 0.6))
            acc = acc + c.arr()
        c.set(acc / k)
    else:
        c.lay(n, W / 2, H / 2 + 190, s, rot, 1, (0.5, 0.36), (10, 18, 26, 0.6))
    if c.t > c.w("Diamond") - 0.1:
        an = math.radians(rot)

        def S(px, py):
            dx, dy = (px - n.width * 0.5) * s, (py - n.height * 0.36) * s
            return (W / 2 + dx * math.cos(an) + dy * math.sin(an), H / 2 + 190 - dx * math.sin(an) + dy * math.cos(an))
        pts = [S(180 + (1720 - 180) * i / 10, 760 + 6 * math.sin(i)) for i in range(11)]
        c.marker(pts, c.w("Diamond") - 0.08, 0.55, RED, 15)
    c.vig(0.45, 0.60)


# ------------------------------------------------------------------ Fortaleza
@d2("fort_map")
def _(c):
    T1 = c.w("Brazil") - 0.05
    z, q = kit2.sat(c, "fortaleza", [(-0.3, 14500, 48, 30), (T1, 26, 0, 0), (c.T + 0.6, 19, 0, 0)])
    c.vig(0.45, 0.62)
    c.text("2005", W / 2, 120, 92, WHT, "B", c.w("2005") - 0.05, t1=c.w("Brazil") + 0.1)
    p = z.project(-3.7275, -38.5270, q[0], q[1], dla=q[2], dlo=q[3])
    if p:
        c.pin(p[0], p[1], c.w("Fortaleza") + 0.02, 92)
    c.cap("fortaleza, brazil", c.w("Fortaleza") + 0.08, True)


@d2("fort_pol")
def _(c):
    kit2.lightbg(c, 0.66)
    b = sprite("brick", 250)
    tn, tm = c.w("never") - 0.08, c.w("Most") - 0.05
    n = 0
    for j in range(3):
        for i in range(5):
            x, y = 430 + i * 265, 330 + j * 215
            q = c.k(0.02 + 0.02 * n, 0.35, "back")
            rec = n in (0, 1)
            u = 0 if rec else min(1, max(0, (c.t - tm - 0.045 * (n - 2)) / 0.42))
            if u < 1 and q > 0:
                c.lay(b, x, y - 420 * u * u, 0.86 * q, 10 * u * (1 if n % 2 else -1), 1 - u, (0.5, 0.5), (0, 16, 14, 0.35))
            if u > 0:
                _ghost(c, x, y, min(1, u * 1.4))
            n += 1
    tc = c.w("caught") - 0.05
    if c.t > tc:
        c.lay(sprite("cuffs"), 560, 330, 1.15 * c.k(tc, 0.3, "back"), -6, 1, (0.5, 0.5), (0, 10, 8, 0.5))
        c.text("found", 562, 176, 76, (0, 150, 40), "B", tc + 0.10, shadow=0.0)
    c.text("still missing", 1090, 905, 104, RED, "B", tn, shadow=0.0)


@functools.lru_cache(1)
def _ghostim():
    b = sprite("brick", 250)
    a = np.asarray(b.getchannel("A"))
    k = cv2.morphologyEx((a > 128).astype(np.uint8) * 255, cv2.MORPH_GRADIENT, np.ones((7, 7)))
    y, x = np.mgrid[0:b.height, 0:b.width]
    k = k * ((np.arctan2(y - b.height / 2, x - b.width / 2) * 14 / math.pi % 1) < 0.62)
    k = cv2.GaussianBlur(k.astype(np.uint8), (0, 0), 0.8)
    L = Image.new("RGBA", b.size, (150, 158, 170, 0))
    L.putalpha(Image.fromarray(k))
    return L


def _ghost(c, x, y, a):
    c.lay(_ghostim(), x, y, 0.86, 0, a)
    c.text("?", x, y + 2, 92, (150, 158, 170), "B", None, a, shadow=0.0)
