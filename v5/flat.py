"""Flat 2D collage engine of video 5: old pictures, cut-out figures with a white scissor edge, maps, papers, marker drawings, hard cuts.

A shot is a function that draws ONE frame on the context `c` (class F): c.t = seconds into the shot, c.T = its length,
c.w("word"[, k]) = second at which the word is spoken. Coordinates are px of the 1920x1080 frame, c.cam(...) moves everything
that is drawn after it. Every drawing call with a start time `t0` also reports itself, so the sounds are placed from the same code."""
import functools
import json
import math
import os
import sys

import cv2
import numba
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
W, H = 1920, 1080
FPS = 24
PH = os.environ.get("PH", f"{R}/project5/photos")
UB = "/usr/share/fonts/opentype/urw-base35/"
FN = {"B": UB + "NimbusSans-Bold.otf", "R": UB + "NimbusSans-Regular.otf", "M": R + "/assets/fonts/PermanentMarker.ttf", "C": R + "/assets/fonts/Caveat.ttf",
      "S": UB + "C059-Bold.otf", "SR": UB + "C059-Roman.otf", "SI": UB + "C059-Italic.otf", "T": R + "/assets/fonts/SpecialElite.ttf", "D": R + "/assets/fonts/ShareTech.ttf", "G": R + "/assets/fonts/UnifrakturCook.ttf",
      "A": R + "/assets/fonts/Anton.ttf", "P": R + "/assets/fonts/PlayfairDisplay.ttf", "I": "/usr/share/fonts/opentype/inter/Inter-Medium.otf", "IB": "/usr/share/fonts/opentype/inter/Inter-Bold.otf"}
GRN, RED, BLU, WHT, YEL, BLK, INK = (45, 226, 62), (226, 22, 28), (58, 122, 232), (255, 255, 255), (255, 212, 40), (16, 16, 18), (28, 26, 30)


# ------------------------------------------------------------------ fast pixels
@numba.njit(cache=True, fastmath=True, nogil=True)
def _over(d, s, a):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            p = s[y, x, 3]
            if p <= 0.002:
                continue
            q = 1 - p * a
            for c in range(3):
                d[y, x, c] = d[y, x, c] * q + s[y, x, c] * a


@numba.njit(cache=True, fastmath=True, nogil=True)
def _mask(d, m, r, g, b, a):
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            p = m[y, x] * a
            if p <= 0.002:
                continue
            d[y, x, 0] += (r - d[y, x, 0]) * p
            d[y, x, 1] += (g - d[y, x, 1]) * p
            d[y, x, 2] += (b - d[y, x, 2]) * p


def ease(t, kind="out"):
    t = min(1.0, max(0.0, t))
    if kind == "out":
        return 1 - (1 - t) ** 3
    if kind == "out5":
        return 1 - (1 - t) ** 5
    if kind == "io":
        return t * t * (3 - 2 * t)
    if kind == "in":
        return t ** 3
    if kind == "back":
        c = 1.7
        return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
    if kind == "bounce":
        if t < 0.55:
            return (t / 0.55) ** 2
        if t < 0.82:
            return 1 - 0.13 * (1 - ((t - 0.685) / 0.135) ** 2)
        return 1 - 0.035 * (1 - ((t - 0.91) / 0.09) ** 2)
    return t


def T(x, y):
    return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], float)


def Rz(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)


def Sc(sx, sy=None):
    return np.array([[sx, 0, 0], [0, sx if sy is None else sy, 0], [0, 0, 1]], float)


class Sp:
    """picture (float RGBA, premultiplied) with smaller copies"""
    def __init__(self, im):
        self.lv = [im]
        self.h, self.w = im.shape[:2]
        self.op = bool(im[::7, ::7, 3].min() > 0.999)

    def level(self, k):
        while len(self.lv) <= k:
            a = self.lv[-1]
            self.lv.append(cv2.resize(a, (max(1, a.shape[1] // 2), max(1, a.shape[0] // 2)), interpolation=cv2.INTER_AREA))
        return self.lv[k]

    def draw(self, dst, M, a=1.0, border=False):
        """M: 3x3, sprite px -> frame px"""
        if a <= 0.003:
            return
        P = M @ np.array([[0, self.w, 0, self.w], [0, 0, self.h, self.h], [1, 1, 1, 1]], float)
        x0, x1, y0, y1 = max(0, math.floor(P[0].min()) - 1), min(dst.shape[1], math.ceil(P[0].max()) + 1), max(0, math.floor(P[1].min()) - 1), min(dst.shape[0], math.ceil(P[1].max()) + 1)
        if border:
            x0, y0, x1, y1 = 0, 0, dst.shape[1], dst.shape[0]
        if x1 <= x0 or y1 <= y0:
            return
        s = math.sqrt(abs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]))
        if s < 1e-3:
            return
        k = 0
        while s < 0.7 and k < 6 and min(self.w, self.h) >> (k + 1) > 3:
            s *= 2
            k += 1
        im = self.level(k)
        fx, fy = self.w / im.shape[1], self.h / im.shape[0]
        A = (T(-x0, -y0) @ M @ np.array([[fx, 0, (fx - 1) / 2], [0, fy, (fy - 1) / 2], [0, 0, 1]], float))[:2]
        o = cv2.warpAffine(im, A, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR if s < 1.35 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE if border else cv2.BORDER_CONSTANT)
        _over(dst[y0:y1, x0:x1], o, a)


def prem(im):
    """PIL picture or uint8 array -> premultiplied float RGBA"""
    a = np.asarray(im.convert("RGBA") if isinstance(im, Image.Image) else im, np.float32) / 255
    if a.shape[2] == 3:
        a = np.dstack([a, np.ones(a.shape[:2], np.float32)])
    a = a.copy()
    a[..., :3] *= a[..., 3:]
    return a


# ------------------------------------------------------------------ pictures
def path(n):
    for e in ("", ".png", ".jpg", ".webp", ".jpeg"):
        for d in (PH, f"{R}/v5/art", f"{R}/assets/tex5"):
            if os.path.isfile(f"{d}/{n}{e}"):
                return f"{d}/{n}{e}"
    raise FileNotFoundError(n)


@functools.lru_cache(64)
def pic(n, mx=2600):
    """photo by name (kept at most mx px); a grey board with the name while it is not there yet"""
    try:
        im = cv2.imread(path(n), cv2.IMREAD_UNCHANGED)
    except FileNotFoundError:
        im = np.full((900, 1600, 3), 128, np.uint8)
        cv2.putText(im, n, (90, 480), 0, 4, (200, 60, 200), 10)
        print("MISSING", n)
    if im.dtype == np.uint16:
        im = (im >> 8).astype(np.uint8)
    if im.ndim == 2:
        im = np.dstack([im] * 3)
    if max(im.shape[:2]) > mx:
        k = mx / max(im.shape[:2])
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    im = im[..., [2, 1, 0, 3]] if im.shape[2] == 4 else im[..., ::-1]
    return Sp(prem(np.ascontiguousarray(im)))


def edge(a, e=9, sh=(8, 14), blur=11, k=0.42, col=(1, 1, 1)):
    """white scissor edge and a soft shadow around a cut-out (premultiplied float RGBA)"""
    p = int(e + blur * 2.2 + max(abs(sh[0]), abs(sh[1])) + 4)
    a = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_CONSTANT)
    m = a[..., 3]
    if e:
        d = cv2.distanceTransform((m < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        w = np.clip(e + 0.5 - d, 0, 1)
        w = np.clip(cv2.GaussianBlur(w, (0, 0), 1.6) * 2.6 - 0.8, 0, 1)
        w = np.maximum(w, m)
    else:
        w = m
    s = cv2.GaussianBlur(np.roll(w, (sh[1], sh[0]), (0, 1)), (0, 0), blur) * k
    o = np.zeros_like(a)
    o[..., 3] = s
    lay = np.dstack([w * col[0], w * col[1], w * col[2], w]).astype(np.float32)
    o = lay + o * (1 - w[..., None])
    o = a + o * (1 - m[..., None])
    return o.astype(np.float32), p


@functools.lru_cache(64)
def cutout(n, h=900, e=9, box=None, shadow=0.42, gray=False, flip=False, col=(1, 1, 1)):
    """figure photos/cut/<n>.png scaled to h px, with edge and shadow -> (Sp, padding)"""
    try:
        im = cv2.imread(path(f"cut/{n}"), cv2.IMREAD_UNCHANGED)
    except FileNotFoundError:
        im = np.zeros((1000, 640, 4), np.uint8)
        cv2.ellipse(im, (320, 500), (300, 480), 0, 0, 360, (128, 128, 128, 255), -1)
        cv2.putText(im, n, (60, 500), 0, 2.2, (200, 60, 200, 255), 8)
        print("MISSING cut", n)
    if box:
        hh, ww = im.shape[:2]
        im = im[int(box[1] * hh):int(box[3] * hh), int(box[0] * ww):int(box[2] * ww)]
    ys, xs = np.where(im[..., 3] > 40)
    im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = h / im.shape[0]
    a = prem(im[..., [2, 1, 0, 3]])
    a = np.clip(cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC), 0, 1)
    a[..., :3] = np.minimum(a[..., :3], a[..., 3:])
    if gray:
        a[..., :3] = a[..., :3].mean(2, keepdims=True)
    if flip:
        a = a[:, ::-1].copy()
    o, p = edge(a, e, k=shadow, col=col)
    return Sp(o), p


# ------------------------------------------------------------------ text
@functools.lru_cache(256)
def font(k, size):
    return ImageFont.truetype(FN[k], max(4, int(size)))


@functools.lru_cache(300)
def tlayer(s, k, size, col, shadow=0.55, stroke=0, scol=(0, 0, 0), spacing=1.12, align="center", blur=None, box=None, track=0):
    """text with a soft drop shadow (box = colour of a solid label strip behind it)"""
    f = font(k, size)
    if track:
        ww = sum(f.getlength(ch) + track for ch in s)
        b = (0, f.getbbox(s)[1], ww, f.getbbox(s)[3])
    else:
        b = ImageDraw.Draw(Image.new("L", (4, 4))).multiline_textbbox((0, 0), s, font=f, spacing=size * (spacing - 1), align=align, stroke_width=stroke)
    p = int(size * 0.35) + 8
    im = Image.new("RGBA", (int(b[2] - b[0] + 2 * p), int(b[3] - b[1] + 2 * p)), (0, 0, 0, 0))
    o = (p - b[0], p - b[1])

    def put(d, xy, fill, sw):
        if track:
            x = xy[0]
            for ch in s:
                d.text((x, xy[1]), ch, font=f, fill=fill, stroke_width=sw, stroke_fill=(*scol, 255) if isinstance(fill, tuple) else fill)
                x += f.getlength(ch) + track
        else:
            kw = dict(stroke_fill=(*scol, 255)) if isinstance(fill, tuple) else {}
            d.multiline_text(xy, s, font=f, fill=fill, spacing=size * (spacing - 1), align=align, stroke_width=sw, **kw)
    if box:
        q = int(size * 0.16)
        g = int(size * 0.26)
        bx = (p - g, p - q, im.width - p + g, im.height - p + q)
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rectangle((bx[0] + 3, bx[1] + 6, bx[2] + 3, bx[3] + 6), fill=120)
        im.putalpha(sh.filter(ImageFilter.GaussianBlur(5)))
        ImageDraw.Draw(im).rectangle(bx, fill=(*box, 255))
    elif shadow:
        sh = Image.new("L", im.size, 0)
        put(ImageDraw.Draw(sh), (o[0] + size * 0.02, o[1] + size * 0.05), int(255 * min(1, shadow)), stroke + max(1, int(size * 0.02)))
        im.putalpha(sh.filter(ImageFilter.GaussianBlur(blur or max(2, size * 0.075))))
    put(ImageDraw.Draw(im), o, (*col, 255), stroke)
    return Sp(prem(im))


# ------------------------------------------------------------------ papers and backgrounds (made in code)
def noise(w, h, s, seed=0):
    r = np.random.default_rng(seed)
    return cv2.resize(r.standard_normal((max(2, int(h / s)), max(2, int(w / s)))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)


def vigk(w, h, k, p=2.0):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return 1 - k * np.clip(np.hypot((x / w - 0.5) * 1.55, (y / h - 0.5) * 1.35), 0, 1.2) ** p


@functools.lru_cache(12)
def ground(kind, seed=0):
    """full-frame backgrounds, a bit larger than the frame"""
    w, h = 2304, 1296
    if kind == "white":                                            # the bright studio of the reference
        a = np.ones((h, w, 3), np.float32) * vigk(w, h, 0.42, 3.2)[..., None]
        a = a * np.array([0.985, 0.985, 0.99], np.float32) + noise(w, h, 1.0, 1)[..., None] * 0.004
    elif kind == "black":
        a = np.ones((h, w, 3), np.float32) * np.array([0.135, 0.135, 0.15], np.float32) * vigk(w, h, 0.95, 1.4)[..., None]
        a += noise(w, h, 1.0, 2)[..., None] * 0.006
    elif kind == "parch":                                          # old parchment
        n = noise(w, h, 210, 3) * 0.05 + noise(w, h, 60, 4) * 0.028 + noise(w, h, 12, 5) * 0.014 + noise(w, h, 1.2, 6) * 0.016
        a = np.array([0.845, 0.722, 0.485], np.float32) * (1 + n[..., None])
        st = np.clip(noise(w, h, 150, 7) - 0.9, 0, 1) * 0.16
        a = a * (1 - st[..., None] * np.array([0.6, 0.9, 1.3], np.float32)) * vigk(w, h, 0.62, 2.2)[..., None]
    elif kind == "paper":                                          # light old paper
        n = noise(w, h, 160, 13) * 0.022 + noise(w, h, 9, 14) * 0.010 + noise(w, h, 1.1, 15) * 0.016
        a = np.array([0.925, 0.895, 0.825], np.float32) * (1 + n[..., None]) * vigk(w, h, 0.30, 2.4)[..., None]
    elif kind == "desk":                                           # dark wooden table
        y = np.arange(h, dtype=np.float32)[:, None]
        g = noise(w, h, 1, 21)
        g = cv2.GaussianBlur(g, (0, 0), sigmaX=60, sigmaY=0.9) * 6
        ring = np.sin((y / 34 + noise(w, h, 420, 22) * 2.2) * 2) * 0.10
        a = np.array([0.335, 0.205, 0.125], np.float32) * (1 + g[..., None] * 0.55 + ring[..., None])
        pl = (np.abs(((y + 40) % 324) - 162) > 159).astype(np.float32)
        a = a * (1 - 0.62 * cv2.GaussianBlur(np.repeat(pl, w, 1), (0, 0), 1.6)[..., None]) * vigk(w, h, 0.62, 2.0)[..., None]
    elif kind == "blue":                                           # blueprint
        a = np.array([0.085, 0.235, 0.47], np.float32) * (1 + noise(w, h, 90, 31)[..., None] * 0.05 + noise(w, h, 1.2, 32)[..., None] * 0.03)
        for s, k in ((36, 0.05), (180, 0.10)):
            a[::s] += k
            a[:, ::s] += k
        a = a * vigk(w, h, 0.55, 2.0)[..., None]
    elif kind == "red":
        a = np.array([0.62, 0.05, 0.06], np.float32) * vigk(w, h, 0.75, 1.8)[..., None] * (1 + noise(w, h, 1.2, 41)[..., None] * 0.02)
    elif kind == "green":
        a = np.array([0.10, 0.33, 0.22], np.float32) * vigk(w, h, 0.72, 1.8)[..., None] * (1 + noise(w, h, 1.2, 42)[..., None] * 0.05)
    elif kind == "yellow":
        a = np.array([0.985, 0.80, 0.20], np.float32) * vigk(w, h, 0.34, 2.4)[..., None] * (1 + noise(w, h, 1.2, 43)[..., None] * 0.012)
    elif kind == "sky":
        y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
        a = (1 - y) * np.array([0.30, 0.56, 0.86], np.float32) + y * np.array([0.80, 0.90, 0.95], np.float32)
        a = np.repeat(a, w, 1)
    elif kind == "night":
        y = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
        a = np.repeat((1 - y) * np.array([0.015, 0.022, 0.06], np.float32) + y * np.array([0.05, 0.075, 0.16], np.float32), w, 1)
        r = np.random.default_rng(5)
        for _ in range(520):
            x, yy, b = r.integers(2, w - 2), r.integers(2, h - 2), r.uniform(0.15, 0.95) ** 2
            a[yy, x] += b
            a[yy, x + 1] += b * 0.4
            a[yy + 1, x] += b * 0.4
    elif kind == "cork":
        n = noise(w, h, 3, 51) * 0.10 + noise(w, h, 7, 52) * 0.07 + noise(w, h, 1.4, 53) * 0.06
        a = np.array([0.70, 0.50, 0.31], np.float32) * (1 + n[..., None]) * vigk(w, h, 0.45, 2.0)[..., None]
    else:
        raise KeyError(kind)
    return Sp(prem((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)))


_SH = {}


def sheet(key, w, h, fn, col=(250, 246, 236), rough=0.012, sh=0.45, e=0, z=2, rad=0):
    """a piece of paper drawn once by fn(ImageDraw, z) at z times the size -> (Sp, padding)"""
    k = (key, w, h, col, e)
    if k not in _SH:
        im = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if col is not None:
            d.rounded_rectangle((0, 0, w * z - 1, h * z - 1), rad * z, fill=(*col, 255))
        fn(d, z, im)
        a = prem(im)
        if rough:
            n = noise(w * z, h * z, 40 * z, len(str(key))) * rough + noise(w * z, h * z, 1.5 * z, 9) * rough * 0.8
            a[..., :3] = np.clip(a[..., :3] * (1 + n[..., None]), 0, 1)
            a[..., :3] = np.minimum(a[..., :3], a[..., 3:])
        a = cv2.resize(a, (int(w * z * 0.75), int(h * z * 0.75)), interpolation=cv2.INTER_AREA) if z > 1 else a
        o, p = edge(a, e, sh=(8, 15), blur=14, k=sh)
        s = Sp(o)
        s.k = 1 / (z * 0.75) if z > 1 else 1.0                       # sprite px -> design px
        s.pad = p
        if len(_SH) > 60:
            _SH.clear()
        _SH[k] = s
    return _SH[k]


# ------------------------------------------------------------------ the frame
TL, BY = [], {}


def load_tl():
    global TL
    TL = json.load(open(f"{R}/project5/timeline.json"))
    BY.update({s["id"]: s for s in TL})
    return TL


class F:
    """one frame of a shot"""
    def __init__(self, sh, t, log=None):
        self.sh, self.t, self.T = sh, t, sh["n"] / FPS
        self.f = int(round(t * FPS))
        self.words = sh.get("words", [])
        self.im = np.zeros((H, W, 3), np.float32)
        self.M = np.eye(3)
        self._z = (np.eye(3), W / 2, H / 2, 1.0, 0.0)
        self.log = log
        self.post = []

    # ---- time
    def w(self, word, k=0, end=False, d=None):
        q = [x for x in self.words if x[0].lower().lstrip('"“‘\'(').startswith(word.lower())]
        if not q:
            if d is None:
                raise KeyError(f"{self.sh['id']}: no word {word!r} in {self.sh.get('vo')!r}")
            return d
        x = q[min(k, len(q) - 1)]
        return max(0.0, x[2] if end else x[1])

    def k(self, t0, d=0.35, kind="out"):
        return ease((self.t - t0) / d, kind) if d > 0 else float(self.t >= t0)

    def lin(self, a, b, t0=0.0, t1=None, kind="lin"):
        t1 = self.T if t1 is None else t1
        return a + (b - a) * ease((self.t - t0) / max(1e-6, t1 - t0), kind)

    def wob(self, a=1.0, hz=1.0, ph=0.0, step=0):
        """gentle swing; step = frames a pose is held (stop motion on twos, threes)"""
        t = self.t if not step else math.floor(self.t * FPS / step) * step / FPS
        return a * math.sin(2 * math.pi * hz * t + ph)

    def cue(self, what, t0, s="", x=None, **k):
        if self.log is not None and t0 is not None:
            self.log[(what, round(float(t0), 3), str(s)[:40], None if x is None else int(x))] = k

    def sfx(self, name, t0=0.0, db=0.0, pan=0.0, p=1.0, dur=None, seed=1):
        if self.log is not None:
            self.log[("sfx", round(float(t0), 3), name, int(round(pan * 100)))] = dict(db=db, p=p, dur=dur, seed=seed)

    # ---- camera
    def cam(self, x=W / 2, y=H / 2, zoom=1.0, rot=0.0):
        """point (x, y) of the stage goes to the middle of the frame"""
        self._z = (None, x, y, zoom, rot)
        self.M = self.at(1.0)

    def at(self, z):
        """camera matrix for a layer at depth z (1 = stage, < 1 further away, > 1 closer)"""
        _, x, y, zoom, rot = self._z
        zz = 1 + (zoom - 1) * z if zoom >= 1 else zoom ** z
        return T(W / 2, H / 2) @ Rz(rot) @ Sc(zz) @ T(-(W / 2 + (x - W / 2) * z), -(H / 2 + (y - H / 2) * z))

    def hud(self):
        """from here on the camera does not move the drawing"""
        self.cam()

    # ---- pictures
    def ground(self, kind, z=0.5, seed=0):
        g = ground(kind, seed)
        g.draw(self.im, self.at(z) @ T(W / 2, H / 2) @ T(-g.w / 2, -g.h / 2), 1.0, True)

    def fill(self, col, a=1.0):
        c = np.array(col, np.float32) / 255
        self.im = self.im * (1 - a) + c * a if a < 1 else np.broadcast_to(c, (H, W, 3)).copy()

    def photo(self, n, fx=0.5, fy=0.5, z=1.0, fx1=None, fy1=None, z1=None, kind="lin", t0=0.0, t1=None, rot=0.0, rot1=None, a=1.0, dim=0.0, sat=1.0, blur=0.0, tint=None, flip=False, ev=0.0):
        """picture that fills the frame; (fx, fy) = point of it in the middle, z = zoom over 'just fills'; moves to (fx1, fy1, z1)"""
        s = pic(n) if isinstance(n, str) else n
        q = ease((self.t - t0) / max(1e-6, (self.T if t1 is None else t1) - t0), kind)
        z1, fx1, fy1, rot1 = z if z1 is None else z1, fx if fx1 is None else fx1, fy if fy1 is None else fy1, rot if rot1 is None else rot1
        zz = z * (z1 / z) ** q
        X, Y, ro = fx + (fx1 - fx) * q, fy + (fy1 - fy) * q, rot + (rot1 - rot) * q
        k = max(W / s.w, H / s.h) * zz
        X, Y = min(max(X * s.w, W / 2 / k), s.w - W / 2 / k), min(max(Y * s.h, H / 2 / k), s.h - H / 2 / k)
        lay = self.im if a >= 0.999 and not (dim or sat != 1 or blur or tint or ev) else np.zeros((H, W, 3), np.float32)
        s.draw(lay, self.M @ T(W / 2, H / 2) @ Rz(ro) @ Sc(-k if flip else k, k) @ T(-X, -Y), 1.0, s.op)
        if lay is not self.im:
            if blur:
                lay = cv2.resize(cv2.GaussianBlur(cv2.resize(lay, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), blur / 4), (W, H), interpolation=cv2.INTER_LINEAR)
            if sat != 1:
                g = (lay @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
                lay = g + (lay - g) * sat
            if tint is not None:
                lay = lay * np.array(tint, np.float32)
            if ev:
                lay = lay * 2 ** ev
            if dim:
                lay = lay * (1 - dim)
            self.im = np.clip(lay, 0, 1) if a >= 0.999 else self.im * (1 - a) + np.clip(lay, 0, 1) * a
        self.im = np.ascontiguousarray(self.im, np.float32)

    def put(self, s, x, y, k=1.0, rot=0.0, a=1.0, ax=0.5, ay=0.5, flip=False, z=1.0, ky=None):
        """sprite with its anchor (ax, ay as fractions) at (x, y)"""
        s.draw(self.im, self.at(z) @ T(x, y) @ Rz(rot) @ Sc(-k if flip else k, k if ky is None else ky) @ T(-s.w * ax, -s.h * ay), a)

    def cut(self, n, x, y, h=700, rot=0.0, a=1.0, flip=False, e=9, z=1.0, k=1.0, ay=1.0, gray=False, box=None, shadow=0.42, sy=1.0, res=None, col=(1, 1, 1)):
        """cut-out figure standing on (x, y); h = its height in px, k = extra scale, rot around its feet"""
        r = res or (900 if h > 420 else 480)
        s, p = cutout(n, r, max(2, int(e * r / max(h, 1) * 0.9)) if e else 0, box, shadow, gray, False, col)
        q = h / r * k
        yy = p + (s.h - 2 * p) * ay
        s.draw(self.im, self.at(z) @ T(x, y) @ Rz(rot) @ Sc(-q if flip else q, q * sy) @ T(-s.w / 2, -yy), a)

    def print(self, n, x, y, w=620, rot=0.0, t0=0.0, border=16, ar=None, a=1.0, k=1.0, fx=0.5, fy=0.5, zoom=1.0, cap=None, slam=True, gray=False):
        """photo print with a white border thrown on the table"""
        self.cue("print", t0, n, x)
        if self.t < t0:
            return
        s = print_(n, int(w), border, ar, fx, fy, zoom, cap, gray)
        q = self.k(t0, 0.22, "out") if slam else 1.0
        self.put(s, x, y + (1 - q) * 60, s.k * k * (1.32 - 0.32 * q), rot + (1 - q) * 7, a * min(1, q * 2.2))

    def sheet(self, s, x, y, k=1.0, rot=0.0, a=1.0, t0=None, frm=None, ax=0.5, ay=0.5):
        """paper made with sheet(); frm = (dx, dy) it slides in from"""
        q = 1.0
        if t0 is not None:
            self.cue("sheet", t0, "", x)
            if self.t < t0:
                return
            q = self.k(t0, 0.32, "out5")
        dx, dy = frm or (0, 0)
        self.put(s, x + dx * (1 - q), y + dy * (1 - q), s.k * k, rot + (1 - q) * (6 if frm else 0), a, ax, ay)

    # ---- text
    def text(self, s, x, y, size=60, col=WHT, k="B", t0=None, a=1.0, pop=True, rot=0, anchor="c", t1=None, shadow=0.55, stroke=0, scol=BLK, d=0.22, cue="text", **kw):
        q, sc = 1.0, 1.0
        if t0 is not None:
            self.cue(cue, t0, s, x, size=size)
            if self.t < t0:
                return
            q = self.k(t0, d * 0.5)
            sc = 0.55 + 0.45 * self.k(t0, d, "back") if pop else 1.0
        if t1 is not None:
            q *= 1 - self.k(t1, 0.12)
        L = tlayer(s, k, int(round(size)), tuple(col), shadow, stroke, tuple(scol), **kw)
        self.put(L, x, y, sc, rot, a * q, {"c": 0.5, "l": 0.0, "r": 1.0}[anchor])

    def slam(self, s, x, y, size=150, col=WHT, t0=0.0, k="A", rot=0, stroke=0, scol=BLK, shadow=0.6, t1=None, **kw):
        """big word that hits the screen"""
        self.cue("slam", t0, s, x, size=size)
        if self.t < t0 or (t1 is not None and self.t >= t1):
            return
        q = self.k(t0, 0.16, "in")
        L = tlayer(s, k, int(size), tuple(col), shadow, stroke, tuple(scol), **kw)
        u = self.t - t0
        j = max(0, 1 - (u - 0.16) / 0.18) if u > 0.16 else 0
        self.put(L, x + self.wob(5 * j, 17), y + self.wob(6 * j, 21, 1), 2.6 - 1.6 * q, rot, min(1, q * 1.6 + 0.1))

    def note(self, s, x, y, t0, size=64, rot=0, col=RED, k="M", t1=None, cps=26):
        """handwritten note, written left to right"""
        self.cue("note", t0, s, x, d=len(s) / cps)
        if self.t < t0:
            return
        L = tlayer(s, k, int(size), tuple(col), 0.35)
        q = min(1, (self.t - t0) * cps / max(1, len(s)))
        if q < 1:
            a = L.lv[0].copy()
            a[:, int(L.w * q):] = 0
            L = Sp(a)
        self.put(L, x, y, 1.0, rot, 1.0 if t1 is None else 1 - self.k(t1, 0.12))

    def cap(self, s, t0=0.10, pin=False, y=988, size=48, x=W / 2, t1=None):
        """who / where caption: white lowercase letters low in the frame, red map pin for places"""
        self.cue("cap", t0, s, x)
        if self.t < t0 or (t1 is not None and self.t > t1 + 0.2):
            return
        q = self.k(t0, 0.18) * (1 if t1 is None else 1 - self.k(t1, 0.15))
        self.base(0.55 * q, 300)
        L = tlayer(s, "R", int(size), WHT, 0.95, blur=6)
        off = 0
        if pin:
            P = pin_(int(size * 1.35))
            off = P.w * 0.62
            b = self.k(t0, 0.3, "back")
            self.put(P, x - L.w / 2 + off * 0.35 - size * 0.10, y - size * 0.12 - (1 - b) * 60, 1.0, 0, q)
        self.put(L, x + off * 0.5, y, 1.0, 0, q)

    def foot(self, s, t0=0.2, size=25, x=W / 2, y=1050, a=0.8):
        if self.t >= t0:
            self.put(tlayer(s, "R", int(size), WHT, 0.9, blur=5), x, y, 1.0, 0, a * self.k(t0, 0.3))

    def base(self, a=0.6, h=320):
        u = np.linspace(0, 1, h, dtype=np.float32)
        self.im[-h:] *= (1 - a * u * u * (3 - 2 * u))[:, None, None]

    def roof(self, a=0.6, h=320):
        u = np.linspace(1, 0, h, dtype=np.float32)
        self.im[:h] *= (1 - a * u * u * (3 - 2 * u))[:, None, None]

    def count(self, v0, v1, t0, d, fmt="{:,.0f}", kind="out"):
        self.cue("count", t0, fmt, d=d)
        return fmt.format(v0 + (v1 - v0) * ease((self.t - t0) / d, kind))

    # ---- marker drawings
    def line(self, pts, col=RED, w=8, a=1.0, shadow=0.0, closed=False, fill=None, z=1.0):
        P = np.asarray(pts, float)
        if len(P) < 2 or a <= 0.003:
            return
        M = self.at(z)
        P = P @ M[:2, :2].T + M[:2, 2]
        w = w * math.sqrt(abs(np.linalg.det(M[:2, :2])))
        pad = w + 14
        x0, y0, x1, y1 = max(0, int(P[:, 0].min() - pad)), max(0, int(P[:, 1].min() - pad)), min(W, int(P[:, 0].max() + pad) + 1), min(H, int(P[:, 1].max() + pad) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        q = 2 if (x1 - x0) * (y1 - y0) < 900000 else 1
        Q = [np.round((P - (x0, y0)) * 16 * q).astype(np.int32)]
        D = self.im[y0:y1, x0:x1]

        def mk(th, f=False):
            m = np.zeros(((y1 - y0) * q, (x1 - x0) * q), np.uint8)
            if f:
                cv2.fillPoly(m, Q, 255, cv2.LINE_AA, 4)
            else:
                cv2.polylines(m, Q, closed, 255, max(1, int(round(th * q))), cv2.LINE_AA, 4)
            m = m.astype(np.float32) / 255
            return cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA) if q > 1 else m
        if fill is not None:
            _mask(D, mk(0, True), *[v / 255 for v in fill], a)
        if w > 0.2 and col is not None:
            m = mk(w)
            if shadow:
                _mask(D, np.roll(cv2.GaussianBlur(m, (0, 0), 4), 4, 0), 0.0, 0.0, 0.0, shadow * a)
            _mask(D, m, *[v / 255 for v in col], a)

    def marker(self, pts, t0, d=0.35, col=RED, w=11, a=0.97, shadow=0.45, cue="marker", kind="io"):
        """marker stroke that draws itself"""
        P = np.asarray(pts, float)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        self.cue(cue, t0, f"{L[-1]:.0f}", P[:, 0].mean(), d=d)
        q = self.k(t0, d, kind)
        if q <= 0 or self.t < t0:
            return
        e = L[-1] * q
        n = int(np.searchsorted(L, e))
        o = P[:max(1, n)]
        if 0 < n < len(P):
            u = (e - L[n - 1]) / max(1e-6, L[n] - L[n - 1])
            o = np.vstack([o, P[n - 1] + (P[n] - P[n - 1]) * u])
        self.line(o, col, w, a, shadow)

    def circle(self, x, y, rx, ry, t0, d=0.4, col=RED, w=10, seed=1):
        ph = np.random.default_rng(seed).uniform(0, 6)
        A = np.linspace(-0.35, 2 * math.pi + 0.35, 70)
        self.marker([(x + rx * (1 + 0.035 * math.sin(2 * a + ph) + 0.03 * i / 70) * math.cos(a - 1.9), y + ry * (1 + 0.04 * math.sin(3 * a + ph) - 0.05 * i / 70) * math.sin(a - 1.9)) for i, a in enumerate(A)], t0, d, col, w)

    def cross(self, x, y, s, t0, d=0.12, col=RED, w=None, gap=0.06):
        w = w or s * 0.16
        self.marker([(x - s, y - s * 0.92), (x - s * 0.1, y + s * 0.03), (x + s, y + s)], t0, d, col, w, cue="cross")
        self.marker([(x + s * 0.95, y - s), (x + s * 0.05, y - s * 0.02), (x - s, y + s * 0.94)], t0 + d + gap, d, col, w, cue="cross")

    def strike(self, x0, x1, y, t0, d=0.2, col=RED, w=12):
        self.marker([(x0 + (x1 - x0) * i / 12, y + 5 * math.sin(i * 1.3) - (x1 - x0) * 0.012 * i / 12) for i in range(13)], t0, d, col, w)

    def arrow(self, x, y, s=1.0, t0=None, rot=0, col=RED, bob=True):
        """fat red arrow of the reference, tip at (x, y); rot 0 = points down"""
        if t0 is not None:
            self.cue("arrow", t0, "", x)
            if self.t < t0:
                return
        q = 1.0 if t0 is None else self.k(t0, 0.24, "back")
        A = arrow_(tuple(col))
        a = math.radians(rot)
        o = self.wob(6, 1.1) if bob else 0
        self.put(A, x + (o - 6) * math.sin(-a), y + (o - 6) * math.cos(a), s * q / 2, rot, 1.0, 0.5, 0.935)

    def lab(self, s, x, y, to=None, col=WHT, t0=0, size=42, k="B", w=4, t1=None):
        """small label with a leader line towards `to`"""
        self.cue("lab", t0, s, x)
        if self.t < t0 or (t1 is not None and self.t > t1):
            return
        q = self.k(t0, 0.25)
        if to is not None:
            L = tlayer(s, k, int(size), tuple(col))
            hw, hh = L.w / 2 - size * 0.30, size * 0.60
            dx, dy = to[0] - x, to[1] - y
            m = min(hw / abs(dx) if dx else 9e9, hh / abs(dy) if dy else 9e9)
            a = (x + dx * m, y + dy * m)
            self.line([a, (a[0] + (to[0] - a[0]) * q, a[1] + (to[1] - a[1]) * q)], col, w, 0.95, 0.5)
        self.text(s, x, y, size, col, k, t0, cue=None or "labt")

    def stamp(self, s, x, y, t0, size=110, rot=-12, col=RED, k="A"):
        """rubber stamp that slams on the picture"""
        self.cue("stamp", t0, s, x)
        if self.t < t0:
            return
        q = self.k(t0, 0.13, "in")
        S = stamp_(s, int(size), tuple(col), k)
        self.put(S, x, y, S.k * (2.1 - 1.1 * q), rot, min(1, q * 1.2) * 0.94)

    def bubble(self, s, x, y, t0, size=46, to=None, t1=None, k="B", col=INK, bg=(255, 255, 255), w=None):
        """speech bubble; to = point the tail shows to"""
        self.cue("bubble", t0, s, x)
        if self.t < t0 or (t1 is not None and self.t > t1):
            return
        q = self.k(t0, 0.22, "back")
        S = bubble_(s, int(size), k, tuple(col), tuple(bg), None if to is None else (int(to[0] - x), int(to[1] - y)))
        self.put(S, x, y, S.k * q, 0, min(1, q * 1.5), S.ax, S.ay)

    def tag(self, s, x, y, t0, size=60, col=RED, rot=-4):
        """price tag with a string"""
        self.cue("tag", t0, s, x)
        if self.t < t0:
            return
        q = self.k(t0, 0.3, "back")
        S = tag_(s, int(size), tuple(col))
        self.put(S, x, y, S.k * q, rot + 7 * math.exp(-(self.t - t0) * 3) * math.sin((self.t - t0) * 11), 1.0, 0.07, 0.5)

    def timer(self, s, x, y, size=120, t0=0.0, col=(255, 60, 48)):
        self.cue("timer", t0, "", x)
        if self.t < t0:
            return
        q = self.k(t0, 0.25, "back")
        L = tlayer(s, "D", int(size), tuple(col), 0.0)
        w, h = L.w / 2 + size * 0.05, size * 0.70
        c = [(x + (w - r) * cx + r * math.cos(a), y + (h - r) * cy + r * math.sin(a)) for r in (size * 0.2,) for cx, cy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in np.radians(np.linspace(a0, a0 + 90, 8))]
        self.line(c, (74, 74, 80), 4, min(1, q), 0.6, True, (18, 18, 21))
        self.put(L, x, y, 0.6 + 0.4 * q, 0, min(1, q))

    # ---- whole-frame looks and transitions
    def vig(self, k=0.35):
        self.im *= _vig(k)

    def shade(self, a=0.5, col=(0, 0, 0)):
        self.im = self.im * (1 - a) + np.array(col, np.float32) / 255 * a

    def spot(self, x, y, r=420, a=0.75, soft=0.5):
        """everything but a round spot goes dark"""
        M = self.M
        p = M @ np.array([x, y, 1])
        yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
        d = np.hypot(xx - p[0], (yy - p[1]) * 1.05) / (r * M[0, 0])
        m = cv2.resize(np.clip((d - 1 + soft) / soft, 0, 1) ** 1.3, (W, H), interpolation=cv2.INTER_LINEAR)
        self.im *= (1 - a * m)[..., None]

    def old(self, k=1.0, sepia=0.0, scratch=True):
        """old film: grain, a little flicker, dust and a scratch"""
        r = np.random.default_rng(self.f // 2 + 77 * (hash(self.sh["id"]) % 97 if False else len(self.sh["id"])))
        g = _grain(self.f % 6)
        self.im = np.clip(self.im + g * 0.05 * k, 0, 1) * (1 + r.uniform(-0.025, 0.025) * k)
        if sepia:
            l = (self.im @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
            self.im = self.im * (1 - sepia) + l * np.array([1.06, 0.98, 0.82], np.float32) * sepia
        if scratch:
            for _ in range(int(r.integers(0, 4))):
                x, y, a = r.uniform(0, W), r.uniform(0, H), r.uniform(0, 6)
                n = r.integers(3, 8)
                P = np.cumsum(np.vstack([[x, y], np.column_stack([np.cos(a + r.normal(0, 0.8, n)), np.sin(a + r.normal(0, 0.8, n))]) * r.uniform(2, 9)]), 0)
                M, self.M = self._z, None
                self._z = (None, W / 2, H / 2, 1.0, 0.0)
                self.line(P, (12, 12, 12) if r.random() < 0.7 else (240, 240, 235), r.uniform(1, 3), 0.5 * k)
                self._z = M
                self.M = self.at(1.0)
        self.im = np.ascontiguousarray(self.im, np.float32)

    def shake(self, t0, a=14, d=0.35):
        """hit: the finished frame shakes"""
        u = (self.t - t0) / d
        if 0 <= u < 1:
            r = np.random.default_rng(self.f)
            q = a * (1 - u) ** 2
            self.post.append(("shift", r.uniform(-q, q), r.uniform(-q, q)))

    def tr(self, kind, d=None):
        """how the shot comes in after the hard cut"""
        self.cue("tr", 0.0, kind)
        t = self.t
        if kind == "punch":
            u = 1 - ease(t / (d or 0.22), "out")
            if u > 0.004:
                self.post.append(("zoom", 1 + 0.16 * u))
        elif kind == "pull":
            u = 1 - ease(t / (d or 0.25), "out")
            if u > 0.004:
                self.post.append(("zoom", 1 + 0.45 * u))
                self.post.append(("zblur", 0.10 * u))
        elif kind in ("left", "right", "up", "down"):
            u = 1 - ease(t / (d or 0.21), "out")
            if u > 0.01:
                sx, sy = dict(left=(1, 0), right=(-1, 0), up=(0, 1), down=(0, -1))[kind]
                self.post.append(("whip", sx * u * 0.85, sy * u * 0.85))
        elif kind == "flash":
            a = max(0, 1 - t / (d or 0.20))
            if a > 0:
                self.post.append(("white", a ** 1.5))
        elif kind == "red":
            if t < 0.085:
                self.post.append(("red", 1.0))
        elif kind == "glitch":
            u = 1 - t / (d or 0.25)
            if u > 0:
                self.post.append(("glitch", u))
        elif kind == "dark":
            a = max(0, 1 - t / (d or 0.4))
            self.post.append(("black", a))
        elif kind == "tear":                                        # torn paper opens over the last picture
            u = ease(t / (d or 0.30), "io")
            if u < 1:
                self.post.append(("tear", u))

    def out(self, prev=None):
        """uint8 frame with the queued whole-frame effects; prev() = last frame of the shot before"""
        im = np.ascontiguousarray(self.im, np.float32)
        for e in self.post:
            k = e[0]
            if k == "shift":
                im = cv2.warpAffine(im, np.float32([[1.03, 0, -0.015 * W + e[1]], [0, 1.03, -0.015 * H + e[2]]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            elif k == "zoom":
                im = cv2.warpAffine(im, np.float32([[e[1], 0, (1 - e[1]) * W / 2], [0, e[1], (1 - e[1]) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR)
            elif k == "zblur":
                o = im.copy()
                for i in range(1, 5):
                    z = 1 + e[1] * i / 4
                    o += cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR)
                im = o / 5
            elif k == "whip":
                dx, dy = e[1] * W, e[2] * H
                im = cv2.warpAffine(im, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
                n = int(max(abs(dx), abs(dy)) * 0.22) | 1
                if n > 2:
                    im = cv2.blur(im, (n, 1) if dx else (1, n))
            elif k == "white":
                im = im + (1 - im) * e[1]
            elif k == "black":
                im = im * (1 - e[1])
            elif k == "red":
                l = 1 - (im @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
                im = np.clip(l * np.array([1.0, 0.10, 0.10], np.float32) + np.array([0.12, 0, 0], np.float32), 0, 1)
            elif k == "glitch":
                r = np.random.default_rng(self.f * 13 + 5)
                im = im.copy()
                for _ in range(int(3 + 12 * e[1])):
                    y, h, dx = int(r.integers(0, H - 60)), int(r.integers(8, 90)), int(r.normal(0, 130 * e[1]))
                    im[y:y + h] = np.roll(im[y:y + h], dx, 1)
                s = int(16 * e[1]) + 1
                im = np.dstack([np.roll(im[..., 0], s, 1), im[..., 1], np.roll(im[..., 2], -s, 1)])
            elif k == "tear" and prev is not None:
                p = prev()
                y = np.arange(H, dtype=np.float32)
                n = np.interp(y, np.arange(0, H + 40, 18), np.random.default_rng(4).normal(0, 15, len(np.arange(0, H + 40, 18)))) + (y - H / 2) * 0.12
                g = e[1] ** 1.6 * W * 0.62
                x = np.arange(W, dtype=np.float32)[None]
                m = np.abs(x - W / 2 - n[:, None]) - g
                a = np.clip(m, 0, 1)[..., None]
                q = np.clip(m - 13 + noise(W, H, 7, 3) * 4, 0, 1)[..., None]
                sh = np.clip(1 - np.clip(-m, 0, 60) / 60, 0, 1)[..., None] * (1 - a) * 0.5
                L = np.zeros_like(p)
                c = int(g)
                L[:, :W // 2 + 200] = np.roll(p, -c // 3, 1)[:, :W // 2 + 200]
                Q = np.roll(p, c // 3, 1)
                pp = np.where((x - W / 2 - n[:, None])[..., None] < 0, np.roll(p, -(c // 3), 1), Q)
                im = im * (1 - sh)
                im = im * (1 - a) + a * (np.array([0.97, 0.96, 0.93], np.float32) * (1 - q) + pp * q)
        return (np.clip(im, 0, 1) * 255 + 0.5).astype(np.uint8)


@functools.lru_cache(8)
def _vig(k):
    return vigk(W, H, k, 2.4)[..., None]


@functools.lru_cache(8)
def _grain(i):
    r = np.random.default_rng(100 + i)
    g = cv2.GaussianBlur(r.standard_normal((H, W)).astype(np.float32), (0, 0), 0.8) * 1.9
    return np.repeat(g[..., None], 3, 2)


# ------------------------------------------------------------------ little drawn things
@functools.lru_cache(8)
def arrow_(col):
    z = 4
    L = Image.new("RGBA", (120 * z, 150 * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    dk = tuple(int(c * 0.6) for c in col) + (255,)
    d.polygon([(a * z, b * z) for a, b in [(42, 14), (78, 14), (78, 74), (104, 74), (60, 132), (16, 74), (42, 74)]], fill=(*col, 255))
    d.polygon([(78 * z, 14 * z), (84 * z, 20 * z), (84 * z, 74 * z), (78 * z, 74 * z)], fill=dk)
    d.polygon([(104 * z, 74 * z), (108 * z, 80 * z), (64 * z, 138 * z), (60 * z, 132 * z)], fill=dk)
    return Sp(prem(L.resize((240, 300), Image.LANCZOS)))


@functools.lru_cache(8)
def pin_(h):
    z = 4
    w = int(h * 0.72)
    L = Image.new("RGBA", ((w + 16) * z, (h + 16) * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    r = w / 2 * z
    cx, cy = (w / 2 + 8) * z, 8 * z + r
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*RED, 255))
    d.polygon([(cx - r * 0.93, cy + r * 0.38), (cx + r * 0.93, cy + r * 0.38), (cx, (h + 8) * z)], fill=(*RED, 255))
    d.ellipse((cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42), fill=(255, 255, 255, 255))
    L = L.resize((w + 16, h + 16), Image.LANCZOS)
    sh = Image.new("RGBA", L.size, (0, 0, 0, 0))
    sh.putalpha(L.getchannel("A").filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.6)))
    sh.alpha_composite(L)
    return Sp(prem(sh))


@functools.lru_cache(48)
def print_(n, w, border, ar, fx, fy, zoom, cap, gray):
    s = pic(n)
    k = 1.5
    ww = int((w - 2 * border) * k)
    hh = int(ww / (ar or s.w / s.h))
    q = max(ww / s.w, hh / s.h) * zoom
    X, Y = min(max(fx * s.w, ww / 2 / q), s.w - ww / 2 / q), min(max(fy * s.h, hh / 2 / q), s.h - hh / 2 / q)
    a = np.zeros((hh, ww, 3), np.float32)
    s.draw(a, T(ww / 2, hh / 2) @ Sc(q) @ T(-X, -Y), 1.0, True)
    if gray:
        a[:] = (a @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    b = int(border * k)
    bot = int(b * (4.0 if cap else 1))
    o = np.full((hh + b + bot, ww + 2 * b, 3), 0.965, np.float32)
    o[b:b + hh, b:b + ww] = a
    im = Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8)).convert("RGBA")
    if cap:
        f = font("C", int(bot * 0.62))
        ImageDraw.Draw(im).text((im.width / 2, b + hh + bot * 0.47), cap, font=f, fill=(40, 40, 48, 255), anchor="mm")
    e, p = edge(prem(im), 0, sh=(9, 18), blur=17, k=0.55)
    S = Sp(e)
    S.k = 1 / k
    return S


@functools.lru_cache(32)
def stamp_(s, size, col, k):
    z = 1.5
    f = font(k, int(size * z))
    b = f.getbbox(s)
    p = int(size * z * 0.30)
    L = Image.new("L", (b[2] - b[0] + 4 * p, b[3] - b[1] + 4 * p), 0)
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((p * 0.7, p * 0.7, L.width - p * 0.7, L.height - p * 0.7), p * 0.6, outline=255, width=max(3, int(size * z * 0.075)))
    d.text((2 * p - b[0], 2 * p - b[1]), s, font=f, fill=255)
    m = np.asarray(L, np.float32) / 255
    n = noise(L.width, L.height, 3, 8) * 0.5 + noise(L.width, L.height, 26, 9) * 0.6
    m = m * np.clip(1.18 - np.clip(n - 0.55, 0, 1) * 1.5, 0, 1)
    c = np.array(col, np.float32) / 255
    S = Sp(np.dstack([m * c[0], m * c[1], m * c[2], m]).astype(np.float32))
    S.k = 1 / z
    return S


@functools.lru_cache(32)
def bubble_(s, size, k, col, bg, to):
    z = 2
    f = font(k, size * z)
    d0 = ImageDraw.Draw(Image.new("L", (4, 4)))
    b = d0.multiline_textbbox((0, 0), s, font=f, spacing=size * z * 0.18, align="center")
    tw, th = b[2] - b[0], b[3] - b[1]
    px, py = int(size * z * 0.62), int(size * z * 0.52)
    tx, ty = (to[0] * z, to[1] * z) if to else (0, 0)
    w, h = tw + 2 * px, th + 2 * py
    m = 30 * z
    x0, y0 = min(-w / 2, tx) - m, min(-h / 2, ty) - m
    x1, y1 = max(w / 2, tx) + m, max(h / 2, ty) + m
    im = Image.new("RGBA", (int(x1 - x0), int(y1 - y0)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lw = max(3, int(size * z * 0.075))

    def shape(g, c):
        if to:
            n = math.hypot(tx, ty) or 1
            ux, uy = tx / n, ty / n
            bw = min(w, h) * 0.20
            q = [(-uy * bw, ux * bw), (tx - ux * 8, ty - uy * 8), (uy * bw, -ux * bw)]
            if g:
                d.line([(a - x0, bb - y0) for a, bb in (q[0], q[1], q[2])], fill=c, width=int(2 * g), joint="curve")
            d.polygon([(a - x0, bb - y0) for a, bb in q], fill=c)
        d.rounded_rectangle((-w / 2 - g - x0, -h / 2 - g - y0, w / 2 + g - x0, h / 2 + g - y0), min(h / 2, size * z * 0.75), fill=c)
    shape(lw, (*INK, 255))
    shape(0, (*bg, 255))
    d.multiline_text((-b[0] - tw / 2 - x0, -b[1] - th / 2 - y0), s, font=f, fill=(*col, 255), spacing=size * z * 0.18, align="center")
    a, p = edge(prem(im), 0, sh=(6, 10), blur=10, k=0.35)
    S = Sp(a)
    S.k = 1 / z
    S.ax, S.ay = (p - x0) / S.w, (p - y0) / S.h
    return S


@functools.lru_cache(16)
def tag_(s, size, col):
    z = 2
    f = font("B", size * z)
    b = f.getbbox(s)
    h = int(size * z * 1.55)
    w = int(b[2] - b[0] + size * z * 1.7)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = h * 0.36
    d.polygon([(0, h / 2), (c, 0), (w - 12, 0), (w, 12), (w, h - 12), (w - 12, h), (c, h)], fill=(*col, 255))
    d.ellipse((c * 0.55, h / 2 - h * 0.10, c * 0.55 + h * 0.20, h / 2 + h * 0.10), fill=(255, 255, 255, 255))
    d.text((c + (w - c) / 2, h / 2), s, font=f, fill=(255, 255, 255, 255), anchor="mm")
    a, p = edge(prem(im), 0, sh=(6, 12), blur=10, k=0.45)
    S = Sp(a)
    S.k = 1 / z
    return S


# ------------------------------------------------------------------ registry
SH = {}


def shot(*ids):
    def d(fn):
        for i in ids:
            SH[i] = fn
        return fn
    return d
