"""2D shots, part 4: the Koh-i-Noor, India, the ending."""
import functools
import math
import os
import random

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from kit2 import *  # noqa: F401,F403
import kit2
from d2_a import dictionary, fly, page_view, slam, star
from d2_b import bubble, has, tack  # noqa: F401
from d2_c import INK, _sil, face  # noqa: F401

DRED = (196, 16, 22)


@functools.lru_cache(8)
def royal(name, h=None):
    """3D bust from v3/royal3.py (cut to its outline) or None"""
    p = os.path.join(kit2.R, "assets", "royal3", f"{name}.png")
    if not os.path.exists(p):
        return None
    q = Image.open(p).convert("RGBA")
    q = q.crop(q.getchannel("A").point(lambda v: 255 * (v > 40)).getbbox())
    x = np.asarray(q, np.float32) / 255                                                   # calmer highlights
    k = 1.32 if name == "clive" else 1.10
    x = np.dstack([x[..., :3] ** k * (0.93 if name == "clive" else 0.98), x[..., 3:]])
    q = Image.fromarray((x * 255 + 0.5).astype(np.uint8), "RGBA")
    return q if h is None else q.resize((round(q.width * h / q.height), h), Image.LANCZOS)


@functools.lru_cache(40)
def medal(name, d=300, crop=(0.1, 0.0, 0.9, 1.0), ring=(212, 166, 70), alt="suit"):
    """round portrait with a gold ring; crop = (x0, y0, x1, y1) of the picture"""
    z = 2
    D_ = d * z
    L = Image.new("RGBA", (D_, D_), (0, 0, 0, 0))
    if has(name):
        q = Image.fromarray(kit2.photo(name, 1000))
        q = q.crop((int(crop[0] * q.width), int(crop[1] * q.height), int(crop[2] * q.width), int(crop[3] * q.height)))
        k = D_ / min(q.size)
        q = q.resize((math.ceil(q.width * k), math.ceil(q.height * k)), Image.LANCZOS)
        q = q.crop(((q.width - D_) // 2, 0, (q.width - D_) // 2 + D_, D_))
    elif royal(name) is not None:
        q = Image.new("RGB", (D_, D_), (222, 214, 196))
        s = royal(name)
        s = s.crop((0, 0, s.width, int(s.height * 0.64)))
        k = D_ * 0.93 / s.height
        s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
        a = np.asarray(s.getchannel("A"), np.float32)[: int(s.height * 0.45)]
        cx = float((a.sum(0) * np.arange(a.shape[1])).sum() / a.sum())                    # the face goes to the middle
        q.paste(s, (round(D_ / 2 - cx), D_ - s.height), s)
    else:
        q = Image.new("RGB", (D_, D_), (206, 210, 218))
        s = _sil(int(D_ * 0.82), alt)
        q.paste(s, ((D_ - s.width) // 2, D_ - s.height), s)
    m = Image.new("L", (D_, D_), 0)
    ImageDraw.Draw(m).ellipse((8, 8, D_ - 9, D_ - 9), fill=255)
    L.paste(q, (0, 0), m)
    dr = ImageDraw.Draw(L)
    w = int(D_ * 0.034)
    dr.ellipse((4, 4, D_ - 5, D_ - 5), outline=(*[int(c * 0.55) for c in ring], 255), width=w + 4)
    dr.ellipse((6, 6, D_ - 7, D_ - 7), outline=(*ring, 255), width=w)
    return L.resize((d, d), Image.LANCZOS)


@functools.lru_cache(2)
def swords(d=200):
    z = 4
    L = Image.new("RGBA", (d * z, d * z), (0, 0, 0, 0))
    for s in (1, -1):
        S_ = Image.new("RGBA", L.size, (0, 0, 0, 0))
        r = ImageDraw.Draw(S_)
        c, w = d * z / 2, d * z * 0.030
        r.polygon([(c - w, d * z * 0.14), (c, d * z * 0.03), (c + w, d * z * 0.14), (c + w, d * z * 0.74), (c - w, d * z * 0.74)], fill=(226, 230, 238, 255))
        r.polygon([(c, d * z * 0.03), (c + w, d * z * 0.14), (c + w, d * z * 0.74), (c, d * z * 0.74)], fill=(158, 166, 180, 255))
        r.rounded_rectangle((c - w * 4.6, d * z * 0.735, c + w * 4.6, d * z * 0.775), w * 0.6, fill=(196, 146, 52, 255))
        r.rounded_rectangle((c - w * 0.9, d * z * 0.77, c + w * 0.9, d * z * 0.92), w * 0.5, fill=(92, 56, 34, 255))
        r.ellipse((c - w * 1.5, d * z * 0.905, c + w * 1.5, d * z * 0.96), fill=(196, 146, 52, 255))
        L.alpha_composite(S_.rotate(45 * s, Image.BICUBIC))
    return L.resize((d, d), Image.LANCZOS)


@d2("koh_map")
def _(c):
    c.mcam([(-0.3, 74, 22, 72), (1.6, 67.6, 30.4, 47), (c.w("war") - 0.6, 67.4, 30.6, 45.5), (c.T + 0.5, 67.2, 30.8, 43)])
    st = [("Indian", "India", (77.6, 27.8), "shah jahan", "1600s", "shahjahan", (0.12, 0.0, 0.88, 0.8), MO), ("Persian", "Iran", (58.6, 34.4), "nader shah", "1739", "nader", (0.1, 0.02, 0.9, 0.8), (150, 90, 220)),
          ("Afghan", "Afghanistan", (66.0, 33.9), "ahmad shah", "1747", "ahmadshah", (0.2, 0.05, 0.8, 0.7), MG), ("Sikh", "Pakistan", (74.3, 31.5), "ranjit singh", "1813", "ranjit", (0.1, 0.02, 0.9, 0.8), MB)]
    T = [c.w(w) - 0.22 for w, *_ in st]
    cols, grow = {}, {}
    for (w, n, p, *_), t in zip(st, T):
        g = c.k(t, 0.6, "io")
        cl = _[-1]
        fade = 1.0
        later = [x for x in T if x > t]
        if later:
            fade = 1 - 0.62 * c.k(later[0], 0.5, "io")
        cols[n] = (cl, min(1, g * 2) * fade)
        grow[n] = (p[0], p[1], 26 * g)
    c.map(cols, grow=grow)
    P = [c.ll(*s[2]) for s in st]
    # way of the stone
    for i in range(3):
        if c.t > T[i + 1] - 0.35:
            c.dash(arc(P[i], P[i + 1], (0.28, -0.42, 0.30)[i], 50), T[i + 1] - 0.35, 0.5, (90, 96, 110), 5, 16, 14, 0.8)
    off = ((250, 120), (-190, -40), (-70, -250), (290, -130))
    for i, ((w, n, p, nm, yr, pic, cr, cl), t) in enumerate(zip(st, T)):
        q = c.k(t + 0.08, 0.42, "back")
        if q <= 0:
            continue
        x, y = P[i][0] + off[i][0], P[i][1] + off[i][1]
        c.lay(medal(pic, 240, cr), x, y, q, 0.8 * math.sin(c.t * 2 + i), min(1, q * 1.5), (0.5, 0.5), (8, 12, 12, 0.4))
        c.tag(nm, x, y + 146, INK, t + 0.25, 46, "B", sh=0.0)
        c.tag(yr, x, y + 192, (110, 118, 134), t + 0.32, 38, "R", sh=0.0)
    # the diamond
    k = sum(c.t > t for t in T) - 1
    e = [ease((c.t - (t - 0.35)) / 0.5, "io") for t in T]
    pos = np.array(P[0], float)
    for i in range(3):
        if e[i + 1] > 0:
            Q = arc(P[i], P[i + 1], (0.28, -0.42, 0.30)[i], 50)
            v = e[i + 1] * 49
            j = min(48, int(v))
            pos = np.array(Q[j]) + (np.array(Q[j + 1]) - np.array(Q[j])) * (v - j)
    hop = max([math.sin(math.pi * x) for x in e[1:]])
    q = c.k(0.1, 0.4, "back")
    c.lay(sprite("dia"), pos[0], pos[1] - 26 * hop, (0.30 + 0.07 * hop) * q, 10 * math.sin(c.t * 3), 1, (0.5, 0.5), (0, 12 + 20 * hop, 10, 0.5))
    if k >= 0:
        u = (c.t - T[k] - 0.2) / 0.5
        if 0 < u < 1:
            star(c, pos[0] + 30, pos[1] - 30, 120 * math.sin(math.pi * u))
    tw = c.w("somebody") - 0.05
    for i in range(3):
        t = tw + 0.20 * i
        if c.t > t:
            Q = arc(P[i], P[i + 1], (0.28, -0.42, 0.30)[i], 50)[(20, 25, 36)[i]]
            q = c.k(t, 0.3, "back")
            c.lay(swords(), Q[0], Q[1], 0.95 * q, 14 * math.exp(-3 * (c.t - t)) * math.sin(22 * (c.t - t)), 1, (0.5, 0.5), (4, 8, 8, 0.45))
    c.vig(0.28, 0.72)


SIKH = [(69.9, 31.0), (70.2, 32.3), (70.0, 33.6), (71.3, 34.5), (72.5, 35.1), (74.0, 35.7), (75.6, 36.6), (77.8, 35.6), (79.4, 34.0), (79.2, 32.6), (78.0, 32.6), (76.6, 32.0), (75.9, 31.1), (74.4, 30.5), (73.2, 29.9), (71.9, 29.2), (70.9, 28.6), (70.0, 29.4)]


def blob(c, P, col, a=1.0, out=None, w=5):
    """filled smooth area on the map (lon, lat points)"""
    n = len(P)
    Q = []
    for i in range(n):                                                   # Catmull-Rom
        p0, p1, p2, p3 = (np.array(P[(i + j) % n], float) for j in (-1, 0, 1, 2))
        for u in np.linspace(0, 1, 8, endpoint=False):
            Q.append(0.5 * (2 * p1 + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3))
    S = [c.ll(*q) for q in Q]
    m = Image.new("L", (W * 2, H * 2), 0)
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in S], fill=255)
    m = np.asarray(m.resize((W, H), Image.BOX), np.float32)[..., None] / 255 * a
    A = c.arr()
    c.set(A + (np.array(col, np.float32) - A) * m)
    if out:
        c.line(S + S[:1], out, w, a)
    return m


@d2("duleep")
def _(c):
    t1 = c.w("ten") - 0.32
    if c.t < t1:
        c.mcam([(-0.3, 78, 27, 48), (1.3, 74.6, 31.2, 23), (t1 + 0.4, 74.6, 31.4, 20.5)])
        r = c.k(c.w("Britain") - 0.25, 1.35, "io")
        c.map({"India": ((236, 120, 120), 1.0), "Pakistan": ((236, 120, 120), 0.0)}, borders=0.0)
        blob(c, SIKH, MO, c.k(0.15, 0.4), (170, 110, 0), 5)
        if r > 0:                                                      # red sweeps in from the south-east
            A = c.arr()
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            gx, gy = c.ll(80.5, 27.0)
            m = np.clip((r * 22 * c.M[2] - np.hypot(xx - gx, yy - gy)) / 6 + 0.5, 0, 1)
            land = ((np.abs(A - np.array(LAND, np.float32)).sum(-1) < 20) | (A[..., 0] > 200)).astype(np.float32)
            m = (m * cv2.GaussianBlur(land, (0, 0), 0.8))[..., None]
            c.set(A + (np.array((226, 40, 44), np.float32) - A) * m * 0.88)
        c.spell("sikh empire", c.ll(70.7, 32.7), c.ll(77.6, 33.4), 0.95 * c.M[2], 0.45, 0.02, dt=0.03, col=(60, 34, 0) if r < 0.6 else (255, 235, 220))
        tb = c.w("Britain") - 0.05
        c.text("britain", *(np.array(c.ll(80.9, 27.4)) + (0, 40)), 78, (255, 255, 255), "B", tb, shadow=0.35)
        if c.t > c.w("defeated") - 0.1:
            t = c.w("defeated") - 0.1
            q = c.k(t, 0.3, "back")
            x, y = c.ll(76.0, 31.2)
            c.lay(swords(), x, y, 1.7 * q, 12 * math.exp(-2.5 * (c.t - t)) * math.sin(20 * (c.t - t)), 1, (0.5, 0.5), (6, 10, 10, 0.5))
        c.text("1849", 330, 190, 170, RED if r < 0.5 else (255, 255, 255), "B", c.w("1849") - 0.05, shadow=0.0 if r < 0.5 else 0.35)
        c.vig(0.30, 0.70)
        return
    n = "duleep_l" if has("duleep_l") else "duleep_w" if has("duleep_w") else "duleep_m" if has("duleep_m") else None
    if n:
        K = {"duleep_l": [(t1, 1.05, 0.5, 0.36), (c.T + 0.5, 1.30, 0.5, 0.28)], "duleep_w": [(t1, 1.05, 0.5, 0.30), (c.T + 0.5, 1.28, 0.5, 0.22)], "duleep_m": [(t1, 1.05, 0.5, 0.40), (c.T + 0.5, 1.25, 0.5, 0.36)]}[n]
        c.pic(n, [(t1, 1.25, 0.5, 0.4)], 0.5, 0.35, 1.0, blur=26)
        im = kit2.photo(n)
        ar = im.shape[1] / im.shape[0]
        if ar < 1.2:
            w = int(1080 * max(0.78, ar))
            x0 = (W - w) // 2
            c.pic(n, K, 1.04, 1.0, 1.04, box=(x0, 0, x0 + w, H), kind=lambda u: u, minw=1500)
        else:
            c.pic(n, K, 1.04, 1.0, 1.04, kind=lambda u: u)
    else:
        c.pic("lahore1", [(t1, 1.05, 0.5, 0.5), (c.T + 0.4, 1.2, 0.5, 0.45)], 0.8, 0.7)
        q = c.k(t1 + 0.04, 0.5, "back")
        c.lay(royal("duleep", 860), 900, 1100 + 160 * (1 - q), 1 + 0.035 * (c.t - t1), 0, min(1, q * 2), (0.5, 1.0), (22, 26, 26, 0.5))
    c.vig(0.55, 0.55)
    c.base(0.62, 300)
    c.cap("maharaja duleep singh, age 10", t1 + 0.06, False, 985, 56)
    ts = c.w("sign") - 0.12
    if c.t > ts:
        q = c.k(ts, 0.45, "back")
        x, y = 1500, 700 + (1 - q) * 500
        c.lay(_signpaper(), x, y, 1.0, -5 + 10 * (1 - q), min(1, q * 1.5), (0.5, 0.5), (14, 20, 18, 0.5))
        P = [(-150, 62), (-128, 18), (-104, 66), (-84, 40), (-62, 64), (-40, 26), (-22, 66), (0, 44), (22, 62), (44, 8), (66, 66), (92, 40), (120, 58), (160, 34)]
        a = math.radians(-5)
        c.marker([(x + p[0] * math.cos(a) + p[1] * math.sin(a), y + 70 - p[0] * math.sin(a) + p[1] * math.cos(a)) for p in P], ts + 0.35, 0.55, (24, 40, 130), 9)


@functools.lru_cache(1)
def _signpaper():
    w, h = 520, 430
    im = kit2.paper(w, h, (246, 236, 208), 17, 1.2, 0.22).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((w / 2, 66), "TREATY", font=font("NB", 74), fill=(44, 32, 22), anchor="mm")
    for i in range(5):
        d.line((56, 128 + 26 * i, w - 56 - (120 if i == 4 else 0), 128 + 26 * i), fill=(150, 132, 104), width=5)
    d.line((90, 352, w - 90, 352), fill=(44, 32, 22), width=4)
    d.text((w / 2, 386), "the maharajah", font=font("NI", 40), fill=(44, 32, 22), anchor="mm")
    return im


TREATY = ["I.  His Highness the Maharajah Dulleep Sing shall resign for himself, his heirs, and his successors, all right, title, and claim to the sovereignty of the Punjab, or to any sovereign power whatever.",
          "II.  All the property of the State, of whatever description and wheresoever found, shall be confiscated to the Honorable East India Company, in part payment of the debt due by the State of Lahore to the British Government, and of the expenses of the war.",
          "III.  The gem called the Koh-i-Noor, which was taken from Shah Sooja-ool-Moolk by Maharajah Runjeet Sing, shall be surrendered by the Maharajah of Lahore to the Queen of England.",
          "IV.  His Highness Dulleep Sing shall receive from the Honorable East India Company, for the support of himself, his relatives, and the servants of the State, a pension of not less than four, and not exceeding five, lakhs of Company's rupees per annum."]


@functools.lru_cache(1)
def _treaty():
    w, h = 2300, 2100
    im = kit2.paper(w, h, (243, 232, 203), 41, 1.3, 0.24).copy()
    d = ImageDraw.Draw(im)
    ink = (52, 38, 26)
    d.text((w / 2, 170), "Terms granted to the Maharajah Dulleep Sing", font=font("NB", 92), fill=ink, anchor="mm")
    d.text((w / 2, 280), "Lahore, 29th March 1849", font=font("NI", 72), fill=ink, anchor="mm")
    d.line((w / 2 - 240, 350, w / 2 + 240, 350), fill=ink, width=4)
    f = font("N", 74)
    y, L = 470, []
    for i, p in enumerate(TREATY):
        x, ln = 190, []
        cur = ""
        for wd in p.split(" "):
            t = (cur + " " + wd) if cur else wd
            if d.textlength(t, font=f) > w - 380:
                ln.append(cur)
                cur = wd
            else:
                cur = t
        ln.append(cur)
        for s in ln:
            d.text((x, y), s, font=f, fill=ink, anchor="ls")
            if i == 2:
                L.append((x, y, x + d.textlength(s, font=f), s))
            y += 94
        y += 50
    return np.asarray(im), L


@d2("treaty")
def _(c):
    pg, L = _treaty()
    h, w = pg.shape[:2]
    yc = (L[0][1] + L[-1][1]) / 2 - 20
    K = [(-0.2, 1150, 860, 2500), (c.w("said") + 0.1, 1150, yc + 10, 2080), (c.w("Queen") - 0.4, 1150, yc + 10, 2020), (c.T + 0.5, 1150, yc + 20, 1960)]
    x, y, lw = kit2.path(c.t, [(k[0], k[1], k[2], math.log(k[3])) for k in K])
    k = W / math.exp(lw)
    M = np.array([[k, 0, W / 2 - k * x], [0, k, H / 2 - k * y]])
    P = pg.astype(np.float32)
    P = pg
    o = cv2.warpAffine(P, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(62, 42, 28))

    def S(a, b):
        return (a - x) * k + W / 2, (b - y) * k + H / 2
    A = o.astype(np.float32)
    hl = np.ones((H, W, 3), np.float32)                                 # yellow highlighter, line by line
    for i, (x0, yy, x1, s) in enumerate(L):
        q = c.k(c.w("line") + 0.28 + 0.34 * i, 0.36, "io")
        if q <= 0:
            continue
        a, b = S(x0 - 14, yy - 62), S(x0 + (x1 - x0 + 14) * q, yy + 22)
        m = np.zeros((H, W), np.uint8)
        cv2.rectangle(m, (int(a[0] * 1), int(a[1])), (int(b[0]), int(b[1])), 255, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32)[..., None] / 255
        hl *= 1 - m * (1 - np.array([1.0, 0.92, 0.28], np.float32))
    c.set(A * hl)
    f = font("N", 74)
    d = ImageDraw.Draw(Image.new("L", (4, 4)))

    def word(line, s):                                                 # place of a phrase inside a line
        x0, yy, x1, t = L[line]
        i = t.index(s)
        return x0 + d.textlength(t[:i], font=f), yy, x0 + d.textlength(t[:i + len(s)], font=f)
    for s, t, wd in (("surrendered", c.w("surrendered") - 0.06, 9), ("Queen of England", c.w("Queen") - 0.04, 9)):
        for i, ln in enumerate(L):
            if s in ln[3]:
                a = word(i, s)
                p, q = S(a[0], a[1] + 24), S(a[2], a[1] + 24)
                c.marker([(p[0] + (q[0] - p[0]) * j / 9, p[1] + 4 * math.sin(j * 1.4)) for j in range(10)], t, 0.3, RED, wd)
                break
    c.vig(0.55, 0.55)
    c.base(0.80, 380)
    tq = c.w("Queen") - 0.10
    if c.t > tq and has("victoria"):
        q = c.k(tq, 0.5, "back")
        c.lay(medal("victoria", 430, (0.16, 0.02, 0.84, 0.66)), 1580, 760 + (1 - q) * 520, 0.90, 0, 1, (0.5, 0.5), (12, 18, 18, 0.5))
        c.tag("queen victoria", 1580, 992, (255, 255, 255), tq + 0.25, 54, "B", sh=0.9)
    c.shade(0.0)
    c.cap("treaty of lahore, 1849", 0.15, False, 985, 58, 760)


@d2("tower")
def _(c):
    S = c.pic("tower2", [(-0.2, 1.04, 0.50, 0.46), (c.T + 0.5, 1.24, 0.52, 0.42)], 1.10, 1.0, 1.06)
    c.vig(0.50, 0.58)
    t = c.w("crown") - 0.18
    if c.t > t:
        x, y = S(0.52, 0.30)
        q = c.k(t, 0.5, "back")
        b = 12 * math.sin((c.t - t) * 2.4)
        c.lay(sprite("crown"), x, y - 80 + b + (1 - q) * 160, 0.86 * q, 0, 1, (0.5, 0.5), (0, 40, 34, 0.6))
        u = (c.t - t - 0.35) / 0.6
        if 0 < u < 1:
            star(c, x + 4, y - 60 + b, 190 * math.sin(math.pi * u))
        c.lab("koh-i-noor", x + 470, y - 170, (x + 40, y - 52), WHT, c.w("Tower") - 0.35, 60, "R", 5)
    c.cap("tower of london", c.w("Tower") - 0.06, True)


@d2("asks")
def _(c):
    c.mcam([(-0.3, 74, 24, 60), (1.2, 73, 27, 53), (c.w("Iran") - 0.3, 69, 28.5, 52), (c.T + 0.5, 68, 28.8, 50)])
    st = [("India", MO, (79.0, 22.5), "india", (73.6, 24.6), (81.6, 18.4), 2.1), ("Pakistan", MB, (69.3, 30.0), "pakistan", (63.8, 28.0), (72.6, 32.2), 1.25), ("Afghanistan", MG, (66.0, 33.8), "afghanistan", (62.0, 32.6), (69.6, 35.4), 1.05), ("Iran", (150, 90, 220), (54.5, 32.6), "iran", (49.6, 34.4), (57.6, 29.6), 1.9)]
    cols, grow = {}, {}
    for n, cl, p, *_ in st:
        g = c.k(c.w(n) - 0.14, 0.5, "io")
        cols[n], grow[n] = (cl, min(1, 2 * g)), (*p, 22 * g)
    c.map(cols, grow=grow)
    for n, cl, p, s, a, b, z in st:
        c.spell(s, c.ll(*a), c.ll(*b), z * c.M[2], c.w(n) - 0.05, 0.0, dt=0.025, col=(20, 20, 24))
    q = c.k(0.1, 0.4, "back")
    x, y = 1610, 250
    c.lay(sprite("dia"), x, y + 8 * math.sin(c.t * 2.5), 0.50 * q, 8 * math.sin(c.t * 1.6), 1, (0.5, 0.5), (0, 20, 18, 0.45))
    for n, cl, p, s, dx, dy, tl in (("India", 0, (79.5, 20.5), "ours!", 300, 60, (-190, -40)), ("Pakistan", 0, (69.0, 29.2), "ours!", -190, 200, (120, -130)), ("Afghanistan", 0, (66.0, 34.6), "ours!", 40, -190, (-30, 130)), ("Iran", 0, (53.0, 33.6), "ours!", -30, -200, (30, 130))):
        X, Y = c.ll(*p)
        bubble(c, s, X + dx, Y + dy, c.w(n) + 0.10, 62, tl, pad=26, k="B")
    c.vig(0.28, 0.72)


@d2("no")
def _(c):
    c.mcam([(-0.3, 8, 45, 70), (1.15, -2.0, 54.6, 25), (c.T + 0.5, -2.0, 54.6, 23.5)])
    g = c.k(0.2, 0.6, "io")
    c.map({"United Kingdom": (MR, min(1, g * 2))}, grow={"United Kingdom": (-1.5, 52.5, 14 * g)})
    t = c.w("no", 0) - 0.06
    x, y = c.ll(-1.5, 52.6)
    q = c.k(0.75, 0.4, "back")
    c.lay(sprite("crown"), x + 10, y - 250 + (1 - q) * 60, 0.50 * q, 4 * math.sin(c.t * 2), 1, (0.5, 0.5), (0, 16, 14, 0.4))
    if c.t > t:
        hit = math.exp(-9 * (c.t - t)) * math.sin(50 * (c.t - t)) * 10
        s = 1 + 0.9 * (1 - c.k(t, 0.14))
        c.put(text_layer("no.", "B", 470, (255, 255, 255), 0.5, 26, MR), W / 2 + 430 + hit, 640, min(1, c.k(t, 0.08)), s)
    c.vig(0.32, 0.70)


# ------------------------------------------------------------------ India
@d2("eic")
def _(c):
    t2, t3 = c.w("East") - 0.45, c.w("British") - 0.25
    c.mcam([(-0.3, 80, 18, 72), (1.6, 78.0, 19.2, 55), (c.T + 0.5, 78.0, 19.2, 51)])
    g = c.k(t2, 1.9, "io")
    b = c.k(t3, 0.6, "io")
    cl = tuple(int(x + (y - x) * b) for x, y in zip((240, 92, 40), (206, 16, 28)))
    c.map({n: (cl, min(1, g * 5)) for n in ("India", "Pakistan", "Bangladesh")}, grow={n: (88.36, 22.57, 24 * g) for n in ("India", "Pakistan", "Bangladesh")})
    n = 190 * c.k(c.w("almost") - 0.1, 0.9, "io")
    if c.t > c.w("almost") - 0.1:
        c.text(str(int(round(n))), 262, 210, 210, RED, "B", c.w("almost") - 0.1, shadow=0.0)
        c.text("years", 262, 340, 76, INK, "R", c.w("almost"), shadow=0.0)
    # ship comes in from the south-west
    P = arc((-260, 1010), c.ll(86.9, 19.6), -0.18, 60)
    u = c.k(0.35, 2.3, "io")
    j = min(58, int(u * 59))
    p = np.array(P[j]) + (np.array(P[j + 1]) - np.array(P[j])) * (u * 59 - j)
    c.lay(sprite("ship"), p[0], p[1] + 5 * math.sin(c.t * 3), 0.46, 2.0 * math.sin(c.t * 2.2), 1 - c.k(t3 + 0.2, 0.4), (0.5, 0.9), (10, 14, 12, 0.35))
    c.spell("india", c.ll(75.4, 25.6), c.ll(78.9, 15.0), 2.2 * c.M[2], c.w("India", 1) - 0.12, 0.0, dt=0.05, col=(255, 255, 255))
    # timeline
    a = c.k(t2 + 0.1, 0.25)
    if a > 0:
        x0, x1, y = 420, 1500, 930
        c.rect(x0 - 46, y - 116, x1 + 46, y + 78, (255, 255, 255), 0.95 * a, 24, 0.28)
        c.rect(x0, y - 16, x1, y + 16, (216, 221, 230), a, 16)
        xm = x0 + (x1 - x0) * (1858 - 1757) / 190
        q1, q2 = c.k(t2 + 0.15, 1.1, "io"), c.k(t3, 0.9, "io")
        c.rect(x0, y - 16, x0 + max(32, (xm - x0) * q1), y + 16, (240, 92, 40), a, 16)
        if q2 > 0:
            c.rect(xm, y - 16, xm + max(32, (x1 - xm) * q2), y + 16, (206, 16, 28), a, 16)
        c.text("east india company", (x0 + xm) / 2, y - 62, 50, (206, 70, 24), "B", None, a, shadow=0.0)
        c.text("british government", (xm + x1) / 2, y - 62, 50, (206, 16, 28), "B", t3 + 0.05, shadow=0.0)
        c.text("1757", x0, y + 48, 42, INK, "R", None, a, False, 0, "l", shadow=0.0)
        c.text("1858", xm, y + 48, 42, INK, "R", None, a * q1, False, shadow=0.0)
        c.text("1947", x1, y + 48, 42, INK, "R", None, c.k(t3 + 0.7, 0.2), False, 0, "r", shadow=0.0)
    c.vig(0.28, 0.72)


@functools.lru_cache(3)
def _gcoin(d=96):
    z = 4
    L = Image.new("RGBA", (d * z, d * z), (0, 0, 0, 0))
    r = ImageDraw.Draw(L)
    r.ellipse((0, 0, d * z - 1, d * z - 1), fill=(176, 122, 22, 255))
    r.ellipse((3 * z, 1 * z, (d - 1) * z, (d - 4) * z), fill=(244, 190, 56, 255))
    r.ellipse((11 * z, 9 * z, (d - 9) * z, (d - 12) * z), fill=(226, 166, 36, 255), outline=(255, 222, 120, 255), width=3 * z)
    r.text((d * z / 2 + z, d * z / 2 - z), "£", font=font("NB", 56 * z), fill=(255, 236, 160, 255), anchor="mm")
    return L.resize((d, d), Image.LANCZOS)


@d2("loop")
def _(c):
    kit2.lightbg(c, 0.55, (226, 234, 243), (252, 253, 255))
    t1, t2, t3 = c.w("taxed") - 0.15, c.w("used") - 0.15, c.w("sold") - 0.35
    sh = c.k(t3 - 0.1, 0.8, "io") * 330                                  # everything steps left to make room for the ship
    F, B = (440 - sh * 0.60, 930), (1480 - sh * 1.42, 930)
    fm, bs = sprite("farmer"), sprite("boss")
    c.hop(fm, F[0], F[1], -1, 0.80, 0, anchor=(0.5, 1.0), shadow=(10, 12, 14, 0.30))
    c.hop(bs, B[0], B[1], -1, 0.84, 0, anchor=(0.5, 1.0), shadow=(10, 12, 14, 0.30))
    c.tag("indian farmers", F[0], F[1] + 48, INK, 0.05, 56, "B", sh=0.0)
    c.tag("the company", B[0], B[1] + 48, INK, 0.12, 56, "B", sh=0.0)
    A_, Z_ = (F[0] + 130, 430), (B[0] - 130, 430)
    up, lo = arc(A_, Z_, 0.24, 50), arc((B[0] - 130, 672), (F[0] + 130, 672), 0.0, 50)
    go = arc((F[0] + 130, 842), (B[0] - 130, 842), 0.0, 50)
    X = (F[0] + B[0]) / 2
    # 1: tax
    for i in range(13):
        fly(_gcoin(), c, up, t1 + 0.10 * i, 0.75, 0.80, 0.80, 0, -300)
    c.text("1. tax", X, 168, 88, (206, 16, 28), "B", t1 + 0.05, shadow=0.0)
    # 2: the same coins pay for the goods
    for i in range(13):
        fly(_gcoin(), c, lo, t2 + 0.55 + 0.10 * i, 0.75, 0.80, 0.80, 0, 300)
    c.text("with the same money", X, 588, 54, (190, 134, 20), "B", c.w("same") - 0.05, shadow=0.0)
    G_ = ("crate", "bale", "sack", "barrel")
    for i in range(8):
        im = sprite(G_[i % 4])
        fly(im, c, go, c.w("buy") - 0.25 + 0.20 * i, 0.95, 150 / im.height, 150 / im.height, 0, 0)
    c.text("2. buy", X, 506, 88, (0, 130, 60), "B", c.w("used") - 0.02, shadow=0.0)
    # 3: the ship leaves with the goods
    if c.t > t3:
        q, e = c.k(t3, 0.8, "out"), c.k(c.w("around") - 0.1, 1.1, "in")
        x, y = 1560 + (1 - q) * 760 + 800 * e, 900 + 6 * math.sin(c.t * 3)
        sx = 0.98
        for i, (n, dx, dy) in enumerate((("crate", -120, -196), ("bale", -30, -190), ("sack", 60, -196), ("crate", 128, -204))):
            im = sprite(n)
            k = c.k(t3 + 0.45 + 0.10 * i, 0.3, "back")
            if k > 0:
                c.lay(im, x + dx * sx, y + dy, 92 / im.height * k, 0, 1, (0.5, 0.9))
        c.lay(sprite("ship"), x, y, sx, 1.6 * math.sin(c.t * 2.4), 1, (0.5, 1.0), (10, 16, 14, 0.3))
        c.text("3. sell", 1520, 168, 88, (30, 90, 200), "B", c.w("sold") - 0.05, shadow=0.0)
        for i in range(9):
            t = c.w("goods", 1) + 0.13 * i
            u = (c.t - t) / 0.8
            if 0 < u < 1:
                c.text("£", 1300 + 58 * i, 520 - 230 * ease(u), 120, (0, 158, 60), "B", None, min(1, u * 6, (1 - u) * 4), False, shadow=0.0)


@d2("free")
def _(c):
    kit2.lightbg(c, 0.6)
    L = (("crate", 560, 0.98), ("bale", 1330, 0.95), ("barrel", 930, 0.96), ("sack", 760, 0.84), ("crate", 1120, 0.80))
    for i, (n, x, s) in enumerate(L):
        im = sprite(n)
        q = c.k(0.02 + 0.07 * i, 0.35, "back")
        c.lay(im, x, 880 + (40 if i > 2 else 0), 400 / im.height * s * q, 0, 1, (0.5, 1.0), (10, 18, 18, 0.35))
    t = c.w("free") - 0.10
    x, y = 960, 280
    c.text("price: £££", x, y, 150, INK, "B", 0.30, shadow=0.0)
    c.strike(x - 380, x + 380, y + 6, c.w("basically") - 0.05, 0.25, RED, 18)
    if c.t > t:
        slam(c, "FREE", x + 20, 560, 330, t, -9)


@functools.lru_cache(1)
def _ledger():
    w, h = 1500, 3300
    im = kit2.paper(w, h, (250, 247, 236), 51, 0.6, 0.06).copy()
    d = ImageDraw.Draw(im)
    for y in range(210, h, 88):
        d.line((40, y, w - 40, y), fill=(178, 200, 226), width=3)
    for x in (430, 980):
        d.line((x, 40, x, h), fill=(228, 150, 150), width=4)
    f, r = font("C", 92), random.Random(6)
    for x, s in ((235, "year"), (705, "taken"), (1240, "+ interest")):
        d.text((x, 150), s, font=font("C", 96), fill=(170, 30, 30), anchor="mm")
    y = 292
    for yr in range(1765, 1901, 4):
        d.text((235, y - 34), str(yr), font=f, fill=(30, 44, 120), anchor="mm")
        for x0, x1 in ((500, 900), (1050, 1420)):                       # figures as handwriting, not readable on purpose
            P, x = [], x0
            while x < x1 - 40:
                a = r.uniform(14, 26)
                P += [(x + a * 0.9 * math.sin(t * 6.28) + t * 16, y - 34 - a * math.cos(t * 6.28)) for t in np.linspace(0, r.uniform(0.7, 1.1), 9)]
                x += r.uniform(34, 50)
            d.line(P, fill=(30, 44, 120), width=5, joint="curve")
        y += 88
    return np.asarray(im)


@d2("patn")
def _(c):
    pg = _ledger()
    h, w = pg.shape[:2]
    c.fill((74, 54, 40))
    y, z = kit2.path(c.t, [(-0.2, 430, 1.0), (c.w("tried") - 0.1, 620, 1.02), (c.w("all") + 0.5, 2700, 1.06), (c.T + 0.6, 2740, 1.07)])
    k = 0.92 * z
    M = np.array([[k, 0, 690 - k * w / 2], [0, k, H / 2 - k * y]])
    a = math.radians(-2.2)
    R_ = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    t_ = R_ @ (M[:, 2] - (690, 540)) + (690, 540)
    M = np.hstack([R_ @ M[:, :2], t_[:, None]])
    o = cv2.warpAffine(pg, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    m = cv2.warpAffine(np.full((h, w), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
    s = np.roll(np.roll(cv2.GaussianBlur(m, (0, 0), 18), 18, 0), 14, 1)
    A = c.arr() * (1 - 0.55 * s)[..., None]
    c.set(A + (o - A) * m[..., None])
    c.vig(0.45, 0.60)
    c.text("utsa patnaik", 1665, 330, 62, WHT, "B", c.w("Utsa") - 0.05)
    c.text("prabhat patnaik", 1665, 420, 62, WHT, "B", c.w("Prabhat") - 0.05)
    c.text("economists", 1665, 506, 46, (226, 214, 196), "R", c.w("Economists") + 0.05)
    if c.t > c.w("all") - 0.1:
        c.note("= ?", 1665, 760, c.w("all") - 0.08, 230, 4)


@d2("histo")
def _(c):
    kit2.lightbg(c, 0.62)
    A, B = sprite("boss"), sprite("suit")
    c.hop(A, 400, 1130, 0.0, 1.28, 0, 0.45, "left", (10, 12, 16, 0.35), 1.6, anchor=(0.5, 1.0))
    c.hop(B, 1520, 1130, 0.06, 1.28, 0, 0.45, "right", (10, 12, 16, 0.35), 1.6, anchor=(0.5, 1.0))
    bubble(c, "too high!", 836, 200, c.w("argue") - 0.15, 88, (-265, 90), k="B")
    bubble(c, "too low!", 1098, 400, c.w("about") + 0.05, 88, (240, -60), k="B")
    c.text("?", 960, 740 + 10 * math.sin(c.t * 4), 380, RED, "B", c.w("number") - 0.12, shadow=0.0)
    c.cap("historians", 0.1, False, 1000, 58)


def _goods(c, tc):
    """everything made on earth in 1750 as 32 piles of goods: a quarter of them is India's"""
    kit2.lightbg(c, 0.55, (240, 243, 247), (255, 255, 255))
    t, ty = c.w("quarter") - 0.12, c.w("1750")
    q = c.k(t, 0.42, "back")
    zo = 1 + 0.018 * c.t                                                    # tiny push-in
    dx, dy = 172 * zo, 178 * zo
    x0, y0 = W / 2 - 3.5 * dx, 612 - 1.5 * dy
    if c.t > t:
        e = c.k(t, 0.32, "out")
        a, b = x0 - 0.56 * dx - 26, x0 + 1.56 * dx - 8
        c.rect(a, y0 - 0.62 * dy, a + (b - a) * e, y0 + 3.66 * dy, (255, 190, 0), 0.95, 26, 0.25)
    N = ("bale", "crate", "sack", "barrel")
    for r in range(4):
        for k in range(8):
            t0 = 0.10 + 0.075 * k + 0.05 * r
            b = c.k(t0, 0.42, "back")
            if c.t < t0:
                continue
            im = sprite(N[(k + 2 * r + r // 2) % 4])
            mine = k < 2
            s = 142 * zo / im.height * (1 + (0.10 if mine else -0.10) * q) * (0.4 + 0.6 * b)
            hop = 14 * math.sin(math.pi * min(1, max(0, (c.t - t - 0.05 * r - 0.04 * k) / 0.34))) if mine else 0
            x = x0 + k * dx + (14 * q if not mine else -12 * q)
            c.lay(im, x, y0 + r * dy - hop - (1 - min(1, b)) * 60, s, 0, min(1, b * 1.6) * (1 if mine else 1 - 0.66 * min(1, q)), (0.5, 0.5), (6, 11, 11, 0.32 if mine else 0.32 * (1 - min(1, q))))
    c.text("everything made on earth in 1750", W / 2, 118, 84, (18, 20, 26), "B", 0.06, shadow=0.0, pop=False)
    if c.t > t:
        c.text("india", x0 + 2.05 * dx + 40, 560, 150, (214, 120, 0), "B", c.w("quarter") + 0.05, anchor="l", shadow=0.0)
        c.text("25%", x0 + 2.05 * dx + 34, 740, 300, (214, 120, 0), "B", t + 0.05, anchor="l", shadow=0.0)


@d2("chart25")
def _(c):
    tc = c.w("By") - 0.66
    if c.t < tc:
        _goods(c, tc)
        return
    kit2.lightbg(c, 0.42, (240, 243, 247), (255, 255, 255))
    X0, X1, Y0, Y1 = 250, 1490, 880, 290
    YR = [1750, 1800, 1830, 1860, 1880, 1900]
    IN, UK = [24.5, 19.7, 17.6, 8.6, 2.8, 1.7], [1.9, 4.3, 9.5, 19.9, 22.9, 18.5]

    def S(yr, v):
        return X0 + (yr - 1750) / 150 * (X1 - X0), Y0 + (Y1 - Y0) * v / 25

    def curve(V):
        P = []
        n = len(YR)
        m = [0.0] * n                                                  # monotone cubic
        dl = [(V[i + 1] - V[i]) / (YR[i + 1] - YR[i]) for i in range(n - 1)]
        for i in range(1, n - 1):
            m[i] = 0 if dl[i - 1] * dl[i] <= 0 else 2 * dl[i - 1] * dl[i] / (dl[i - 1] + dl[i])
        m[0], m[-1] = dl[0], dl[-1]
        for i in range(n - 1):
            h_ = YR[i + 1] - YR[i]
            for j in range(24):
                t = j / 24
                a, b, c_, d_ = 2 * t ** 3 - 3 * t * t + 1, t ** 3 - 2 * t * t + t, -2 * t ** 3 + 3 * t * t, t ** 3 - t * t
                P.append(S(YR[i] + h_ * t, a * V[i] + b * h_ * m[i] + c_ * V[i + 1] + d_ * h_ * m[i + 1]))
        return P + [S(YR[-1], V[-1])]
    c.text("share of world manufacturing", W / 2, 116, 80, (18, 20, 26), "B", tc - 0.2, shadow=0.0, pop=False)
    for v in (0, 5, 10, 15, 20, 25):
        y = S(1750, v)[1]
        c.line([(X0, y), (X1, y)], (210, 216, 226) if v else (120, 128, 142), 3)
        c.text(f"{v}%", X0 - 26, y, 42, (130, 138, 152), "R", anchor="r", shadow=0.0)
    for yr in (1750, 1800, 1850, 1900):
        c.text(str(yr), S(yr, 0)[0], Y0 + 48, 46, (130, 138, 152), "R", shadow=0.0)
    p0 = S(1750, 24.5)
    c.lay(kit2._dot((226, 22, 28)), *p0, 0.36 * c.k(tc, 0.3, "back"))
    c.text("24.5%", p0[0] + 44, p0[1] - 52, 92, RED, "B", tc + 0.04, anchor="l", shadow=0.0)
    ts = c.w("By") - 0.30
    u = c.k(ts, c.w("made", 1) + 0.15 - ts, "io")
    if u > 0:
        for V, col, nm, dy, k_ in ((UK, (60, 120, 220), "britain", -48, 0), (IN, (226, 22, 28), "india", 0, 1)):
            P = curve(V)
            L = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])])
            xe = X0 + (X1 - X0) * u
            Q = [p for p in P if p[0] <= xe]
            if len(Q) < len(P) and Q:
                a, b = Q[-1], P[len(Q)]
                f = (xe - a[0]) / max(1e-6, b[0] - a[0])
                Q.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            if len(Q) > 1:
                c.line(Q, col, 12 if k_ else 8, 1.0 if k_ else 0.9, bool(k_))
            c.lay(kit2._dot(col), *Q[-1], 0.32 if k_ else 0.24)
            if u < 1 or not k_:
                c.text(nm, Q[-1][0] + 26, Q[-1][1] + dy - (20 if k_ else 0), 58, col, "B", None, min(1, u * 6), False, 0, "l", shadow=0.0)
    t2 = c.w("two") - 0.12
    if c.t > t2:
        p1 = S(1900, 1.7)
        s = 1 + 0.06 * math.sin((c.t - t2) * 4)
        c.text("2%", p1[0] + 36, p1[1] - 40, 190 * s, RED, "B", t2, anchor="l", shadow=0.0)
        c.text("india", p1[0] + 92, p1[1] + 70, 58, RED, "B", t2 + 0.05, anchor="l", shadow=0.0)
    c.text("data: paul bairoch, 1982", W / 2, 1026, 32, (130, 138, 152), "R", tc, shadow=0.0, pop=False)


@d2("country")
def _(c):
    c.mcam([(-0.4, 80, 21, 46), (c.T + 0.5, 80, 21.6, 37)])
    c.map({"India": MO}, (12, 15, 24), (30, 34, 46), 0.0, borders=0.25)
    A = c.arr()
    q = c.k(0.02, 0.30, "io")
    g = np.clip((A[..., 0] - A[..., 2] - 60) / 120, 0, 1)
    bl = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 14), (W, H))[..., None]
    A = A * (1 - g[..., None] * (1 - q)) + g[..., None] * (1 - q) * np.array([30, 34, 46], np.float32)
    A = A + bl * (1 - g[..., None]) * q * np.array([255, 170, 30], np.float32) * (0.75 + 0.2 * math.sin(c.t * 6))
    c.set(A)
    c.spell("india", c.ll(76.0, 25.6), c.ll(78.4, 13.2), 2.3 * c.M[2], c.w("country") - 0.10, 0.0, dt=0.04, col=(60, 34, 0), k="B")
    c.vig(0.60, 0.55)


@d2("clive")
def _(c):
    t1, t2 = c.w("bronze") - 0.55, c.w("outside") - 0.15
    if c.t < t1:
        if has("clive"):
            im = kit2.photo("clive")
            c.pic("clive", [(0, 1.2, 0.5, 0.4)], 0.5, 0.32, 1.0, blur=26)
            w = int(max(860, 1080 * im.shape[1] / im.shape[0]))
            x0 = (W - w) // 2
            c.pic("clive", [(-0.2, 1.03, 0.5, 0.36), (t1 + 0.5, 1.22, 0.5, 0.26)], 1.05, 1.02, 1.04, box=(x0, 0, x0 + w, H), kind=lambda u: u, minw=1500)
        else:
            c.pic("kolkata", [(-0.2, 1.05, 0.5, 0.5), (t1 + 0.4, 1.2, 0.5, 0.5)], 0.7, 0.7, 1.0)
            c.lay(royal("clive", 900), 990, 1110, 1.02 + 0.045 * c.t, 0, 1, (0.5, 1.0), (22, 26, 26, 0.5))
        c.vig(0.55, 0.55)
        c.base(0.66, 330)
        c.cap("robert clive, 1725–1774", 0.12, False, 985, 58)
        return
    if c.t < t2:
        S = c.pic("clive1", [(t1 - 0.1, 1.02, 0.46, 0.66), (t1 + 0.25, 1.02, 0.46, 0.63), (t1 + 1.55, 1.0, 0.5, 0.19), (t2 + 0.4, 1.0, 0.5, 0.181)], 1.05, 1.10, 1.04, minw=1900)
        c.vig(0.45, 0.60)
        x, y = S(0.40, 0.17)
        c.lab("bronze statue", x - 470, y - 90, (x, y), WHT, c.w("statue") + 0.18, 66, "B", 6)
        c.cap("king charles street, london", c.w("London") - 0.3, True)
        return
    c.pic("fco", [(t2, 1.05, 0.50, 0.42), (c.T + 0.5, 1.20, 0.58, 0.36)], 1.05, 1.05, 1.05, kind=lambda u: u)
    c.vig(0.50, 0.58)
    c.cap("foreign office, london", t2 + 0.06, True)


# ------------------------------------------------------------------ the word
@d2("loot1")
def _(c):
    pg, B = dictionary()
    lx, ly = B["loot"][0], B["loot"][1]
    t = c.w("Loot") - 0.10
    S, k, B = page_view(c, [(-0.3, lx + 545, ly + 175, 1370), (t - 0.15, lx + 480, ly + 160, 1220), (t + 0.45, lx + 330, ly + 100, 860), (c.T + 0.6, lx + 330, ly + 100, 820)])
    q = c.k(t, 0.32, "io")
    a, b = S(B["loot"][0], B["loot"][1]), S(B["ipa"][2], B["ipa"][3])
    x1 = b[0] + 4 + (a[0] - 8 - b[0]) * q
    if q < 1:
        c.rect(a[0] - 4, a[1], x1, b[1] - 1, (14, 14, 16), r=3)
    L = [(B["orig0"][0], B["orig0"][1], B["orig1"][0] - 16, B["orig0"][1] + 71)]
    L += [(B["orig0"][0], B["orig0"][1] + 74 * i, B["orig1"][0] - (16 if i == 1 else 420), B["orig0"][1] + 71 + 74 * i) for i in (1, 2)]
    for p in L:
        a, b = S(p[0], p[1]), S(p[2], p[3])
        c.rect(a[0] - 4, a[1], b[0] + 4, b[1] - 1, (14, 14, 16), r=3)
    a, b = S(B["loot"][0], B["loot"][1]), S(B["loot"][2], B["loot"][3])
    c.circle((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2 + 46, (b[1] - a[1]) / 2 + 26, t + 0.34, 0.45, RED, 14, 4)
    c.vig(0.62, 0.52)


@d2("loot2")
def _(c):
    pg, B = dictionary()
    lx, ly = B["loot"][0], B["loot"][1]
    t = c.w("Hindi") - 0.10
    S, k, B = page_view(c, [(-0.3, lx + 330, ly + 100, 820), (0.75, lx + 640, B["orig0"][1] + 40, 1560), (c.T + 0.5, lx + 640, B["orig0"][1] + 40, 1500)])
    q = c.k(c.w("comes") - 0.25, 0.45, "io")
    L = [(B["orig0"][0], B["orig0"][1], B["orig1"][0] - 16, B["orig0"][1] + 71)]
    L += [(B["orig0"][0], B["orig0"][1] + 74 * i, B["orig1"][0] - (16 if i == 1 else 420), B["orig0"][1] + 71 + 74 * i) for i in (1, 2)]
    for i, p in enumerate(L):
        e = c.k(c.w("It", 1) - 0.12 + 0.10 * i, 0.32, "io")
        a, b = S(p[0], p[1]), S(p[2], p[3])
        if e < 1:
            c.rect(a[0] - 4 + (b[0] - a[0] + 8) * e, a[1], b[0] + 4, b[1] - 1, (14, 14, 16), r=3)
    a, b = S(B["loot"][0], B["loot"][1]), S(B["loot"][2], B["loot"][3])
    c.circle((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2 + 46 * k / 2.3, (b[1] - a[1]) / 2 + 26 * k / 2.3, -1, 0.45, RED, 12, 4)
    a, b = S(B["lut"][0], B["lut"][1]), S(B["lut"][2], B["lut"][3])
    c.circle((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (b[0] - a[0]) / 2 + 26, (b[1] - a[1]) / 2 + 16, t - 0.05, 0.35, RED, 10, 6)
    if c.t > t:
        c.vig(0.62, 0.52)
        q = c.k(t, 0.25)
        c.im = c.im.filter(ImageFilter.GaussianBlur(1 + 13 * q))
        c.shade(0.66 * q)
        q = c.k(t, 0.35, "back")
        c.put(text_layer("लूट", "H", 470, (255, 212, 40), 0.7), W / 2, 500 + (1 - q) * 80, min(1, q), 0.6 + 0.4 * q)
        c.cap("hindi: to rob, to plunder", t + 0.12, False, 930, 64)
        return
    c.vig(0.62, 0.52)
