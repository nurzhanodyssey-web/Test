"""2D kit of video 3: photos with slow camera, flat vector maps, cut-outs, documents, satellite zooms.
Everything is placed with sub-pixel accuracy, so slow moves stay smooth."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import functools
import json
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import ov3
from ov3 import BLK, BLU, GRN, H, R, RED, W, WHT, YEL, Cv, ease, font, pin_icon, text_layer  # noqa: F401

PH = f"{R}/{PROJ}/photos"
SEA, LAND = (187, 229, 254), (255, 255, 255)
MG, MB, MR, MO = (0, 204, 0), (0, 160, 255), (245, 10, 16), (255, 190, 0)        # map colours: green, blue, red, gold


def sm(t):
    """very smooth 0..1 (quintic)"""
    t = min(1.0, max(0.0, t))
    return t * t * t * (t * (6 * t - 15) + 10)


def path(t, K, kind=sm):
    """keyframes [(time, v1, v2, ...)] -> tuple; eased between keys"""
    if t <= K[0][0]:
        return tuple(K[0][1:])
    for a, b in zip(K, K[1:]):
        if t <= b[0]:
            u = kind((t - a[0]) / max(1e-6, b[0] - a[0]))
            return tuple(x + (y - x) * u for x, y in zip(a[1:], b[1:]))
    return tuple(K[-1][1:])


# ------------------------------------------------------------------ pictures
@functools.lru_cache(40)
def photo(name, minw=2300, sharp=0.55, denoise=True):
    """photo as uint8 RGB, enlarged and gently sharpened once"""
    for e in (".jpg", ".png", ".jpeg"):
        if os.path.exists(f"{PH}/{name}{e}"):
            im = cv2.imread(f"{PH}/{name}{e}", cv2.IMREAD_COLOR)
            break
    else:
        raise FileNotFoundError(name)
    h, w = im.shape[:2]
    if max(h, w) > 4200:
        k = 4200 / max(h, w)
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        h, w = im.shape[:2]
    if w < minw:
        k = minw / w
        if denoise and k > 1.6:
            im = cv2.bilateralFilter(im, 5, 14, 2.2)
        im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_LANCZOS4)
        if sharp:
            f = im.astype(np.float32)
            b = cv2.GaussianBlur(f, (0, 0), 0.9 * k)
            d = f - b
            d = np.sign(d) * np.maximum(np.abs(d) - 1.2, 0)
            im = np.clip(f + d * sharp * 1.5, 0, 255).astype(np.uint8)
    return im[..., ::-1].copy()


@functools.lru_cache(120)
def cutout(name, h=None, outline=0):
    """RGBA cut-out from photos/cut/<name>.png (uint8), optional height"""
    im = Image.open(f"{PH}/cut/{name}.png").convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox())
    if h:
        im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
    if outline:
        a = np.asarray(im.getchannel("A"))
        p = outline + 2
        a = np.pad(a, p)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * outline + 1,) * 2)
        o = cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 0.8)
        B = Image.new("RGBA", (im.width + 2 * p, im.height + 2 * p), (255, 255, 255, 0))
        B.putalpha(Image.fromarray(o))
        B.alpha_composite(im, (p, p))
        im = B
    return im


@functools.lru_cache(300)
def _pre(key):
    """premultiplied float layer of a registered PIL picture"""
    im = _REG[key]
    a = np.asarray(im, np.float32)
    al = a[..., 3:] / 255
    return np.dstack([a[..., :3] * al, a[..., 3]])


_REG = {}


def reg(im):
    k = id(im)
    _REG[k] = im                                                    # keeps the picture alive, so the id stays unique
    return k


class D(Cv):
    """frame painter; self.A = float32 RGB frame while we work in numpy, self.im = PIL RGBA for text"""

    def __init__(self, f, sh, col=(0, 0, 0)):
        super().__init__(np.zeros((H, W, 3), np.uint8), f, sh, {})
        self.fill(col)
        self.M = None

    # ---- frame access
    def arr(self):
        return np.asarray(self.im.convert("RGB"), np.float32)

    def set(self, a):
        self.im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

    def fill(self, col):
        self.im = Image.new("RGBA", (W, H), (*col, 255))

    # ---- layers with sub-pixel placement
    def lay(self, im, x, y, s=1.0, rot=0.0, a=1.0, anchor=(0.5, 0.5), shadow=None, sx=1.0):
        """im = PIL RGBA; its anchor point goes to (x, y); shadow=(dx, dy, blur, opacity)"""
        if a <= 0.003 or s <= 0.004:
            return
        if shadow:
            S_, p_ = _shadow(im, round(shadow[2] / max(0.05, s)))
            self.lay(S_, x + shadow[0], y + shadow[1], s, rot, a * shadow[3], ((anchor[0] * im.width + p_) / S_.width, (anchor[1] * im.height + p_) / S_.height), sx=sx)
        src = im
        k = s
        while k < 0.5 and min(src.size) > 8:                         # mip levels against shimmering
            src = _half(src)
            k *= 2
        P = _pre(reg(src))
        h, w = P.shape[:2]
        c, n = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        ax, ay = anchor[0] * w, anchor[1] * h
        M = np.array([[c * k * sx, n * k, x - c * k * sx * ax - n * k * ay], [-n * k * sx, c * k, y + n * k * sx * ax - c * k * ay]], np.float64)
        q = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], float) @ M.T
        x0, y0 = max(0, math.floor(q[:, 0].min()) - 1), max(0, math.floor(q[:, 1].min()) - 1)
        x1, y1 = min(W, math.ceil(q[:, 0].max()) + 1), min(H, math.ceil(q[:, 1].max()) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        M[:, 2] -= (x0, y0)
        M[:, 2] += (M[:, 0] + M[:, 1]) * 0.5 - 0.5                    # pixel centres
        L = cv2.warpAffine(P, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR if k <= 1.02 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        L = np.clip(L, 0, 255)
        box = (x0, y0, x1, y1)
        B = np.asarray(self.im.crop(box).convert("RGB"), np.float32)
        O = L[..., :3] * a + B * (1 - L[..., 3:] / 255 * a)
        self.im.paste(Image.fromarray(np.clip(O, 0, 255).astype(np.uint8)), box)

    def pic(self, name, K, sat=1.0, exp=1.0, con=1.0, tint=None, blur=0.0, a=1.0, kind=sm, box=None, minw=2300, flip=False):
        """full-screen photo; K = [(time, zoom, u, v)] zoom 1 = covers the frame, (u, v) = picture point in the centre"""
        im = photo(name, minw) if isinstance(name, str) else name
        if flip:
            im = _flip(name, minw)
        h, w = im.shape[:2]
        z, u, v = path(self.t, K, kind)
        bw, bh = (W, H) if box is None else (box[2] - box[0], box[3] - box[1])
        k = max(bw / w, bh / h) * z
        hw, hh = bw / 2 / k / w, bh / 2 / k / h
        u, v = min(1 - hw, max(hw, u)), min(1 - hh, max(hh, v))
        src = im
        if k < 0.5:
            src = _halfa(name, minw, flip) if isinstance(name, str) else cv2.pyrDown(im)
            k *= w / src.shape[1]
            h, w = src.shape[:2]
        M = np.array([[k, 0, bw / 2 - k * u * w + 0.5 * k - 0.5], [0, k, bh / 2 - k * v * h + 0.5 * k - 0.5]])
        o = cv2.warpAffine(src, M, (bw, bh), flags=cv2.INTER_LINEAR if k <= 1.02 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        if blur:
            o = cv2.GaussianBlur(o, (0, 0), blur)
        o = grade(o, sat, exp, con, tint)
        if box is not None or a < 0.997:
            B = self.arr()
            x0, y0, x1, y1 = box or (0, 0, W, H)
            B[y0:y1, x0:x1] += (o - B[y0:y1, x0:x1]) * a
            o = B
        self.set(o)
        return lambda pu, pv: ((pu - u) * w * k + bw / 2 + (box[0] if box else 0), (pv - v) * h * k + bh / 2 + (box[1] if box else 0))

    def vig(self, a=0.55, r=0.62, p=2.6, col=(0, 0, 0)):
        """soft oval vignette of the reference"""
        key = (round(r, 3), round(p, 3))
        if key not in _VIG:
            y, x = np.mgrid[0:H, 0:W].astype(np.float32)
            q = ((np.abs(x / W * 2 - 1)) ** p + (np.abs(y / H * 2 - 1)) ** p) ** (1 / p)
            v = np.clip((q - r) / (1.22 - r), 0, 1)
            _VIG[key] = (v * v * (3 - 2 * v))[..., None]
        A = self.arr()
        self.set(A + (np.array(col, np.float32) - A) * _VIG[key] * a)

    # ---- flat map
    def cam(self, lon, lat, w):
        """map camera: centre and width in degrees of longitude"""
        self.M = (lon, merc(lat), W / w)

    def mcam(self, K):
        """[(time, lon, lat, width)] smooth flight, width in the log domain"""
        lon, lat, lw = path(self.t, [(k[0], k[1], k[2], math.log(k[3])) for k in K])
        self.cam(lon, lat, math.exp(lw))

    def ll(self, lon, lat):
        x0, y0, k = self.M
        return ((lon - x0) * k + W / 2, H / 2 - (merc(lat) - y0) * k)

    def map(self, cols=None, sea=SEA, land=LAND, shade=0.16, grow=None, borders=0.55):
        """cols = {country: colour | (colour, alpha)}; grow = {country: (lon, lat, 0..1)} colour spreads from a point"""
        x0, y0, k = self.M
        C = countries()
        q = 2
        big = np.zeros((H * q, W * q), np.uint8)
        xa, xb = x0 - W / 2 / k - 0.5, x0 + W / 2 / k + 0.5
        ya, yb = y0 - H / 2 / k - 0.5, y0 + H / 2 / k + 0.5
        cols = cols or {}
        todo, allp = [], []

        def px(P, off):
            return np.round(np.stack([((P[:, 0] + off - x0) * k + W / 2) * q, (H / 2 - (P[:, 1] - y0) * k) * q], 1) * 16).astype(np.int32)
        for n, rings in C.items():
            for ext, holes, bb in rings:
                for off in (0, 360, -360):
                    if bb[1] + off < xa or bb[0] + off > xb or bb[3] < ya or bb[2] > yb:
                        continue
                    p = px(ext, off)
                    cv2.fillPoly(big, [p], 255, cv2.LINE_8, 4)
                    allp.append(p)
                    if n in cols:
                        todo.append((n, [p] + [px(h_, off) for h_ in holes]))
        m = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
        out = np.empty((H, W, 3), np.float32)
        out[:] = sea
        if shade:
            s = max(6.0, min(26.0, 0.55 * k))
            small = cv2.resize(m[..., 0], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
            g = cv2.resize(cv2.GaussianBlur(small, (0, 0), s / 4), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
            out *= 1 - shade * np.clip(g * 1.5, 0, 1) * np.array([1.0, 0.66, 0.30], np.float32)
        out += (np.array(land, np.float32) - out) * m
        if borders and k > 6:
            b3 = np.zeros((H, W), np.uint8)
            for p in allp:
                cv2.polylines(b3, [p // 2], True, 255, 2, cv2.LINE_AA, 4)
            e = b3.astype(np.float32)[..., None] / 255 * borders * min(1.0, (k - 6) / 14) * np.clip((m - 0.98) * 50, 0, 1)
            out += (np.array((186, 200, 216), np.float32) - out) * e
        by = {}
        for n, ps in todo:
            by.setdefault(n, []).append(ps)
        for n, L in by.items():
            v = cols[n]
            col, al = v if isinstance(v[0], (tuple, list)) else (v, 1.0)
            if al <= 0.003:
                continue
            b2 = np.zeros((H * q, W * q), np.uint8)
            for ps in L:
                cv2.fillPoly(b2, ps, 255, cv2.LINE_8, 4)
            mm = cv2.resize(b2, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
            if grow and n in grow:
                gx, gy = self.ll(grow[n][0], grow[n][1])
                rr = grow[n][2]
                yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
                mm *= np.clip((rr * k - np.hypot(xx - gx, yy - gy)) / 5 + 0.5, 0, 1)
            out += (np.array(col, np.float32) - out) * (mm * al)[..., None]
        self.set(out)

    def outline(self, name, col, w=4, a=1.0):
        for ext, _, bb in countries()[name]:
            if (bb[1] - bb[0]) * self.M[2] < 14:
                continue
            P = [((x - self.M[0]) * self.M[2] + W / 2, H / 2 - (y - self.M[1]) * self.M[2]) for x, y in ext]
            self.line(P + P[:1], col, w, a)

    def spell(self, s, a, b, size, t0=0.0, bend=0.0, col=BLK, k="R", dt=0.035, t1=None, al=1.0, upright=True):
        """letters spread along the way from a to b (screen points), the reference's country names"""
        n = len(s)
        a, b = np.array(a, float), np.array(b, float)
        d = b - a
        nrm = np.array([-d[1], d[0]])
        for i, ch in enumerate(s):
            t = t0 + dt * i
            if self.t < t or ch == " ":
                continue
            u = i / max(1, n - 1)
            p = a + d * u + nrm * bend * 4 * u * (1 - u)
            q = self.k(t, 0.25, "back")
            o = al * min(1, self.k(t, 0.12)) * (1 if t1 is None else 1 - self.k(t1, 0.2))
            self.lay(glyph(ch, k, size, col), p[0], p[1], 0.5 + 0.5 * q, 0 if upright else -math.degrees(math.atan2(d[1], d[0])), o)

    def tag(self, s, x, y, col=WHT, t0=0.0, size=44, k="R", a=1.0, t1=None, sh=0.75):
        """small lowercase label (white on photos, coloured on maps)"""
        if self.t < t0:
            return
        q = self.k(t0, 0.28)
        if t1 is not None:
            q *= 1 - self.k(t1, 0.2)
        self.lay(text_layer(s, k, size, col, sh, blur=6), x, y + (1 - q) * 14, a=q * a)

    def pin(self, x, y, t0, h=92, a=1.0):
        """red map pin that drops onto (x, y)"""
        if self.t < t0:
            return
        q = self.k(t0, 0.45)
        b = _bounce((self.t - t0) / 0.55)
        P = pin_icon(int(h))
        self.lay(P, x, y - (1 - b) * 260, 1.0, 0, min(1, q * 2) * a, anchor=(0.5, 1 - 8 / P.height))

    def hop(self, im, x, y, t0, s=1.0, rot=0.0, d=0.5, frm="up", shadow=(8, 12, 12, 0.35), wob=1.0, a=1.0, t1=None, anchor=(0.5, 1.0)):
        """cut-out that jumps in and then keeps breathing a little"""
        if self.t < t0:
            return
        q = self.k(t0, d, "back")
        dy = (1 - q) * im.height * s * 0.55 if frm == "up" else 0
        dx = (1 - q) * 700 * (-1 if frm == "left" else 1 if frm == "right" else 0)
        w = wob * 0.7 * math.sin((self.t - t0) * 2.3 + x * 0.01)
        o = min(1, self.k(t0, 0.16) * 1.0)
        if t1 is not None:
            o *= 1 - self.k(t1, 0.2)
        self.lay(im, x + dx, y + dy, s * ((0.72 + 0.28 * q) if frm == "pop" else 1.0), rot + w, a * o, anchor, shadow)

    def dash(self, P, t0, d, col=RED, w=7, on=26, off=18, a=1.0, upto=None):
        """dashed line that draws itself along the points P"""
        q = self.k(t0, d, "io") if upto is None else upto
        if q <= 0:
            return P[0]
        P = np.array(P, float)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        e = L[-1] * q

        def at(s):
            i = min(len(P) - 2, max(0, int(np.searchsorted(L, s)) - 1))
            u = (s - L[i]) / max(1e-6, L[i + 1] - L[i])
            return tuple(P[i] + (P[i + 1] - P[i]) * u)
        s = 0.0
        q_ = 2
        m = Image.new("L", (W * q_, H * q_), 0)
        dr = ImageDraw.Draw(m)
        while s < e:
            f = min(e, s + on)
            pts = [at(s + (f - s) * j / 6) for j in range(7)]
            dr.line([(x * q_, y * q_) for x, y in pts], fill=255, width=int(w * q_), joint="curve")
            s += on + off
        m = m.resize((W, H), Image.BOX)
        sh = m.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.35 * a))
        Z = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        Z.putalpha(sh)
        self.im.alpha_composite(Z)
        Z = Image.new("RGBA", (W, H), (*col, 0))
        Z.putalpha(m.point(lambda v: int(v * a)))
        self.im.alpha_composite(Z)
        return at(e)

    def rect(self, x0, y0, x1, y1, col, a=1.0, r=0, shadow=0.0, out=None, ow=0):
        z = 2
        p = 24 if shadow else 4
        X0, Y0, w, h = int(math.floor(x0)) - p, int(math.floor(y0)) - p, int(math.ceil(x1 - x0)) + 2 * p + 1, int(math.ceil(y1 - y0)) + 2 * p + 1
        if w < 2 or h < 2:
            return
        m = Image.new("L", (w * z, h * z), 0)
        ImageDraw.Draw(m).rounded_rectangle(((x0 - X0) * z, (y0 - Y0) * z, (x1 - X0) * z, (y1 - Y0) * z), r * z, fill=255)
        m = m.resize((w, h), Image.BOX)
        if shadow:
            self.put(_solid(m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * shadow)), (0, 0, 0)), X0 + w / 2, Y0 + h / 2 + 7, a)
        if out:
            self.put(_solid(m, out), X0 + w / 2, Y0 + h / 2, a)
            return self.rect(x0 + ow, y0 + ow, x1 - ow, y1 - ow, col, a, max(0, r - ow))
        self.put(_solid(m, col), X0 + w / 2, Y0 + h / 2, a)


_VIG, _FL = {}, {}


def _solid(m, col):
    L = Image.new("RGBA", m.size, (*col, 0))
    L.putalpha(m)
    return L


def _bounce(t):
    t = min(1.0, max(0.0, t))
    if t < 0.55:
        return (t / 0.55) ** 2
    u = (t - 0.55) / 0.45
    return 1 - 0.10 * 4 * u * (1 - u) * (1 - u * 0.5)


def _flip(name, minw):
    if (name, minw) not in _FL:
        _FL[(name, minw)] = photo(name, minw)[:, ::-1].copy()
    return _FL[(name, minw)]


@functools.lru_cache(20)
def _halfa(name, minw, flip):
    im = photo(name, minw)
    return cv2.pyrDown(im[:, ::-1].copy() if flip else im)


_HF = {}


def _half(im):
    k = id(im)
    if k not in _HF:
        a = np.asarray(im, np.float32)
        p = np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]])
        p = cv2.resize(p, (max(1, im.width // 2), max(1, im.height // 2)), interpolation=cv2.INTER_AREA)
        p[..., :3] = p[..., :3] / np.maximum(p[..., 3:], 1e-3) * 255
        _HF[k] = (im, Image.fromarray(np.clip(p, 0, 255).astype(np.uint8), "RGBA"))
    return _HF[k][1]


_SH = {}


def _shadow(im, blur):
    """(soft black copy, padding)"""
    k = (id(im), blur)
    if k not in _SH:
        p = int(blur * 2.5) + 2
        a = Image.new("L", (im.width + 2 * p, im.height + 2 * p), 0)
        a.paste(im.getchannel("A"), (p, p))
        _SH[k] = (im, _solid(a.filter(ImageFilter.GaussianBlur(blur)), (0, 0, 0)), p)
    return _SH[k][1:]


@functools.lru_cache(600)
def glyph(ch, k, size, col, shadow=0.0):
    return text_layer(ch, k, size, col, shadow)


def grade(o, sat=1.0, exp=1.0, con=1.0, tint=None):
    if exp != 1.0:
        o = o * exp
    if sat != 1.0:
        g = (o @ np.array([0.30, 0.59, 0.11], np.float32))[..., None]
        o = g + (o - g) * sat
    if con != 1.0:
        o = (o - 118) * con + 118
    if tint is not None:
        o = o * np.array(tint, np.float32)
    return o


# ------------------------------------------------------------------ map data
def merc(lat):
    lat = max(-84.0, min(84.0, lat))
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


@functools.lru_cache(1)
def countries():
    """{name: [(exterior (n, 2) lon / mercator y, holes, bbox)]}"""
    J = json.load(open(f"{R}/assets/geo/ne_50m_countries.geojson"))
    out = {}

    def cv_(r):
        a = np.array(r, float)[:, :2]
        a[:, 1] = np.degrees(np.log(np.tan(np.pi / 4 + np.radians(np.clip(a[:, 1], -84, 84)) / 2)))
        return a
    for f in J["features"]:
        p = f["properties"]
        n = p.get("ADMIN") or p.get("admin") or p.get("NAME")
        if n == "Antarctica":
            continue
        g = f["geometry"]
        L = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        o = []
        for poly in L:
            e = cv_(poly[0])
            o.append((e, [cv_(h) for h in poly[1:]], (e[:, 0].min(), e[:, 0].max(), e[:, 1].min(), e[:, 1].max())))
        out[n] = o
    return out


def arc(a, b, bend=0.22, n=60):
    """curved way between two screen points"""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    c = (a + b) / 2 + np.array([d[1], -d[0]]) * bend * (1 if d[0] >= 0 else -1)
    u = np.linspace(0, 1, n)[:, None]
    return ((1 - u) ** 2 * a + 2 * u * (1 - u) * c + u * u * b)


# ------------------------------------------------------------------ paper
@functools.lru_cache(12)
def paper(w, h, col=(246, 241, 228), seed=1, fib=1.0, edge=0.10):
    """paper sheet texture (PIL RGB)"""
    r = np.random.default_rng(seed)
    a = np.zeros((h, w), np.float32)
    for s, k in ((3, 1.0), (12, 1.6), (60, 2.6), (240, 3.2)):
        n = r.normal(size=(h // s + 3, w // s + 3)).astype(np.float32)
        a += cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC) * k
    a += r.normal(size=(h, w)).astype(np.float32) * 1.6 * fib
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    e = np.minimum(np.minimum(x, w - 1 - x) / w, np.minimum(y, h - 1 - y) / h)
    d = 1 - edge * np.exp(-e * 16)
    im = (np.array(col, np.float32) + a[..., None] * 1.25) * d[..., None]
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ registry
SHOTS = {}


def d2(*ids):
    def deco(fn):
        for i in ids:
            SHOTS[i] = fn
        return fn
    return deco


# ------------------------------------------------------------------ more helpers
UB = "/usr/share/fonts/opentype/urw-base35/"
ov3.FN.update(N=UB + "NimbusRoman-Regular.otf", NB=UB + "NimbusRoman-Bold.otf", NI=UB + "NimbusRoman-Italic.otf", BI=UB + "NimbusSans-BoldItalic.otf")


@functools.lru_cache(200)
def sprite(name, h=None):
    """3D prop rendered by sprites.py (PIL RGBA)"""
    im = Image.open(f"{R}/assets/sprites3/{name}.png").convert("RGBA")
    if h:
        im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
    return im


_ZM = {}


def sat(c, name, K, tilt=True, blur=True, shift=None, expo=1.0):
    """satellite flight; K = [(time, height km[, dlat, dlon])] (start offset, shrinks with the height), tilt grows on the way down. returns the camera used"""
    import sat as S
    if name not in _ZM:
        _ZM.clear()
        _ZM[name] = S.Zoom(name)
    z = _ZM[name]

    def at(t):
        q = path(t, [(k[0], math.log(k[1]), *(k[2:] if len(k) > 2 else (0.0, 0.0))) for k in K])
        d = math.exp(q[0])
        if len(K[0]) > 2:                                             # the side step melts away on the way down
            g = min(1.0, d / K[0][1]) * (1 - min(1.0, max(0.0, (math.log(K[0][1]) - q[0]) / (math.log(K[0][1]) - math.log(K[1][1])))) ** 1.5)
            q = (q[0], K[0][2] * g, K[0][3] * g)
        u = min(1.0, max(0.0, (math.log(2600) - q[0]) / (math.log(2600) - math.log(22))))
        return d, (30 * u ** 1.5 if tilt else 0.0), q[1], q[2]
    q0, q1 = at(c.t), at(c.t + 0.5 / 24)
    A = z.frame(q0[0], q0[1], dla=q0[2], dlo=q0[3])
    n = 1
    if blur:                                                           # shutter blur: the picture is moved along its own motion
        r = q0[0] / RE_ * 57.3 * 0.12
        G = [(z.la + q0[2] + a_, z.lo + q0[3] + b_) for a_, b_ in ((r, 0), (-r * 0.6, r), (-r * 0.6, -r))]
        P0 = [z.project(g[0], g[1], q0[0], q0[1], dla=q0[2], dlo=q0[3]) for g in G]
        P1 = [z.project(g[0], g[1], q1[0], q1[1], dla=q1[2], dlo=q1[3]) for g in G]
        if all(P0) and all(P1):
            M = cv2.getAffineTransform(np.float32(P0), np.float32(P1))
            I = np.array([[1, 0, 0], [0, 1, 0]], np.float64)
            v = max(math.hypot(*(M[:, :2] @ np.array(k_, float) + M[:, 2] - k_)) for k_ in ((0, 0), (W, 0), (0, H), (W, H)))
            n = int(min(36, max(1, v / 2.4)))
    if n > 1:
        A = cv2.GaussianBlur(A, (0, 0), 0.9)                              # no moire between the sub-frames
        acc = np.zeros((H, W, 3), np.float32)
        for i in range(n):
            acc += cv2.warpAffine(A, I + (M - I) * (i / (n - 1)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        A = acc / n
    c.set(A.astype(np.float32) * expo)
    return z, q0


RE_ = 6371.0


def lightbg(c, a=0.62, top=(214, 226, 240), bot=(250, 251, 253)):
    """white studio with dark oval corners"""
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    A = np.repeat(np.array(top, np.float32) + (np.array(bot, np.float32) - np.array(top, np.float32)) * np.clip(y * 1.7, 0, 1), W, 1)
    c.set(A)
    c.vig(a, 0.66, 2.4, (70, 78, 92))


def halftone(im, cell=7, ink=(28, 26, 24), pap=(236, 230, 214)):
    """newspaper print of a PIL picture"""
    g = np.asarray(im.convert("L"), np.float32) / 255
    g = np.clip((g - 0.04) * 1.12, 0, 1) ** 0.85
    h, w = g.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(45)
    u, v = (x * math.cos(a) + y * math.sin(a)) / cell, (-x * math.sin(a) + y * math.cos(a)) / cell
    s = (np.cos(2 * math.pi * u) + np.cos(2 * math.pi * v)) / 4 + 0.5
    m = np.clip((g - (0.06 + 0.86 * s)) * 5 + 0.5, 0, 1)[..., None]
    return Image.fromarray((np.array(ink, np.float32) * (1 - m) + np.array(pap, np.float32) * m).astype(np.uint8))


@functools.lru_cache(8)
def mask_icon(h=420):
    """black ski mask with white eyes (without pupils), PIL RGBA"""
    z = 3
    w = int(h * 0.80)
    L = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    X, Y = w * z, h * z
    d.rounded_rectangle((X * 0.04, Y * 0.02, X * 0.96, Y * 0.97), X * 0.42, fill=(24, 24, 28, 255))
    d.rounded_rectangle((X * 0.13, Y * 0.72, X * 0.87, Y * 0.99), X * 0.16, fill=(24, 24, 28, 255))
    for k in range(9):
        x = X * (0.12 + 0.095 * k)
        d.line([(x, Y * (0.10 + 0.012 * (k - 4) ** 2 * 0.6)), (x, Y * 0.93)], fill=(40, 40, 46, 255), width=int(X * 0.012))
    d.rounded_rectangle((X * 0.15, Y * 0.36, X * 0.85, Y * 0.53), Y * 0.085, fill=(214, 164, 132, 255))
    for x in (0.32, 0.68):
        d.ellipse((X * (x - 0.125), Y * 0.36, X * (x + 0.125), Y * 0.53), fill=(255, 255, 255, 255))
    d.rounded_rectangle((X * 0.36, Y * 0.70, X * 0.64, Y * 0.77), Y * 0.035, fill=(176, 88, 84, 255))
    return L.resize((w, h), Image.LANCZOS)


def mask(c, x, y, h, a=1.0, look=(0, 0), rot=0.0, s=1.0, blink=0.0):
    im = mask_icon(420)
    k = h / 420 * s
    c.lay(im, x, y, k, rot, a, (0.5, 0.5), (0, 10, 10, 0.4))
    w = im.width * k
    an = math.radians(rot)
    for i, ex in enumerate((0.32, 0.68)):
        dx, dy = (ex - 0.5) * w, (0.445 - 0.5) * 420 * k
        cx, cy = x + dx * math.cos(an) + dy * math.sin(an), y - dx * math.sin(an) + dy * math.cos(an)
        bl = blink if i else 0.0                                       # a wink
        if bl < 0.75:
            c.lay(_dot(), cx + look[0] * w * 0.05, cy + look[1] * w * 0.03, w * 0.052 / 50, 0, a)
        if bl > 0.02:
            c.lay(_lid(), cx, cy, k * 420 / 420, rot, a * min(1, bl * 1.6))


@functools.lru_cache(1)
def _lid():
    z = 4
    w, h = int(420 * 0.80 * 0.27), int(420 * 0.185)
    L = Image.new("RGBA", (w * z, h * z), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.ellipse((0, 0, w * z - 1, h * z - 1), fill=(214, 164, 132, 255))
    d.arc((w * z * 0.12, -h * z * 0.15, w * z * 0.88, h * z * 0.72), 20, 160, fill=(40, 26, 22, 255), width=5 * z)
    return L.resize((w, h), Image.LANCZOS)


@functools.lru_cache(4)
def _dot(col=(12, 12, 14)):
    L = Image.new("RGBA", (440, 440), (0, 0, 0, 0))
    ImageDraw.Draw(L).ellipse((20, 20, 420, 420), fill=(*col, 255))
    return L.resize((110, 110), Image.LANCZOS)
