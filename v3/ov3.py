"""2D overlays of video 3 (drawn at 1080p on top of 3D clips and photos), in the reference's style: bright green
money, red arrows, small lowercase labels with leader lines, red marker notes, strike-throughs, timers."""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vid import VID  # noqa: E402

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
W, H = 1920, 1080
UB = "/usr/share/fonts/opentype/urw-base35/"
FN = {"B": UB + "NimbusSans-Bold.otf", "R": UB + "NimbusSans-Regular.otf", "M": R + "/assets/fonts/PermanentMarker.ttf",
      "C": R + "/assets/fonts/Caveat.ttf", "S": R + "/assets/fonts/PlayfairDisplay.ttf", "T": R + "/assets/fonts/SpecialElite.ttf",
      "H": R + "/assets/fonts/TiroDevanagari.ttf", "D": R + "/assets/fonts/ShareTech.ttf", "G": R + "/assets/fonts/UnifrakturCook.ttf", "A": R + "/assets/fonts/Anton.ttf"}
GRN, RED, BLU, WHT, YEL, BLK = (45, 226, 62), (226, 22, 28), (74, 138, 235), (255, 255, 255), (255, 212, 40), (16, 16, 18)
_F, _TL = {}, {}


def font(k, size):
    size = max(4, int(round(size)))
    if (k, size) not in _F:
        _F[(k, size)] = ImageFont.truetype(FN[k], size)
    return _F[(k, size)]


def ease(t, kind="out"):
    t = min(1.0, max(0.0, t))
    if kind == "out":
        return 1 - (1 - t) ** 3
    if kind == "io":
        return t * t * (3 - 2 * t)
    if kind == "in":
        return t ** 3
    if kind == "back":
        c = 1.6
        return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
    return t


def money(v, pre="$"):
    return f"{pre}{int(round(v)):,}"


def text_layer(s, k, size, col, shadow=0.55, stroke=0, scol=(0, 0, 0), spacing=1.12, align="center", blur=None):
    """text with a soft drop shadow -> RGBA layer (cached)"""
    key = (s, k, round(size), col, shadow, stroke, scol, spacing, align, blur)
    if key in _TL:
        return _TL[key]
    f = font(k, size)
    d = ImageDraw.Draw(Image.new("L", (4, 4)))
    b = d.multiline_textbbox((0, 0), s, font=f, spacing=size * (spacing - 1), align=align, stroke_width=stroke)
    p = int(size * 0.35) + 8
    w, h = b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    o = (p - b[0], p - b[1])
    if shadow:
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).multiline_text((o[0] + size * 0.02, o[1] + size * 0.05), s, font=f, fill=int(255 * shadow), spacing=size * (spacing - 1), align=align, stroke_width=stroke + max(1, int(size * 0.02)))
        sh = sh.filter(ImageFilter.GaussianBlur(blur or max(2, size * 0.075)))
        im.putalpha(sh)
    ImageDraw.Draw(im).multiline_text(o, s, font=f, fill=(*col, 255), spacing=size * (spacing - 1), align=align, stroke_width=stroke, stroke_fill=(*scol, 255))
    if len(_TL) > 900:
        _TL.clear()
    _TL[key] = im
    return im


class Cv:
    """one frame: t = seconds into the shot, T = its length; p(name) = tracked screen point"""

    def __init__(self, im, f, sh, trk):
        a = np.asarray(im)
        if a.shape[1] != W:
            self.im = Image.fromarray(a).resize((W, H), Image.LANCZOS)
        else:
            self.im = Image.fromarray(a)
        self.im = self.im.convert("RGBA")
        self.f, self.t = f, (f - 1) / 24
        self.sh, self.trk = sh or {}, trk or {}
        self.T = self.sh.get("n", 100) / 24
        self.words = self.sh.get("words", [])

    # ---- timing
    def w(self, word, k=0, end=False):
        """start (or end) time of the k-th word beginning with `word`"""
        q = [x for x in self.words if x[0].lower().lstrip('"“‘\'(').startswith(word.lower())]
        if not q:
            return 0.0
        x = q[min(k, len(q) - 1)]
        return x[2] if end else x[1]

    def k(self, t0, d=0.35, kind="out"):
        return ease((self.t - t0) / d, kind)

    def p(self, name):
        T = self.trk.get(name)
        if not T:
            return None
        T = {int(a): b for a, b in T.items()}
        f = self.f
        if f in T:
            return T[f]
        a, b = max([q for q in T if q < f], default=None), min([q for q in T if q > f], default=None)
        if a is None or b is None or not T[a] or not T[b]:
            return T.get(a if a is not None else b)
        u = (f - a) / (b - a)
        return tuple(x + (y - x) * u for x, y in zip(T[a], T[b]))

    # ---- drawing
    def put(self, L, x, y, a=1.0, s=1.0, rot=0.0, anchor="c"):
        if a <= 0.004 or s <= 0.01:
            return
        if s != 1.0:
            L = L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BICUBIC if s < 1 else Image.LANCZOS)
        if rot:
            L = L.rotate(rot, Image.BICUBIC, expand=True)
        if a < 0.996:
            L = L.copy()
            L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
        ox = {"c": L.width / 2, "l": 0, "r": L.width}[anchor]
        x0, y0 = int(round(x - ox)), int(round(y - L.height / 2))
        if x0 < -L.width or y0 < -L.height or x0 > W or y0 > H:
            return
        self.im.alpha_composite(L.crop((max(0, -x0), max(0, -y0), min(L.width, W - x0), min(L.height, H - y0))) if (x0 < 0 or y0 < 0 or x0 + L.width > W or y0 + L.height > H) else L, (max(0, x0), max(0, y0)))

    def text(self, s, x, y, size=60, col=WHT, k="B", t0=None, a=1.0, pop=True, rot=0, anchor="c", t1=None, shadow=0.55, stroke=0, scol=BLK, d=0.28, **kw):
        q, sc = 1.0, 1.0
        if t0 is not None:
            if self.t < t0:
                return
            q = self.k(t0, d * 0.6)
            sc = 0.55 + 0.45 * self.k(t0, d, "back") if pop else 1.0
        if t1 is not None:
            q *= 1 - self.k(t1, 0.2)
        self.put(text_layer(s, k, size, col, shadow, stroke, scol, **kw), x, y, a * q, sc, rot, anchor)

    def line(self, pts, col=RED, w=8, a=1.0, shadow=False):
        """anti-aliased polyline"""
        if len(pts) < 2 or a <= 0:
            return
        P = np.array(pts, float)
        pad = w * 2 + 6
        x0, y0, x1, y1 = P[:, 0].min() - pad, P[:, 1].min() - pad, P[:, 0].max() + pad, P[:, 1].max() + pad
        x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1) + 1), min(H, int(y1) + 1)
        if x1 <= x0 or y1 <= y0:
            return
        q = 2
        m = Image.new("L", ((x1 - x0) * q, (y1 - y0) * q), 0)
        d = ImageDraw.Draw(m)
        Z = [((x - x0) * q, (y - y0) * q) for x, y in P]
        d.line(Z, fill=255, width=max(1, int(w * q)), joint="curve")
        r = w * q / 2
        for x, y in (Z[0], Z[-1]):
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
        m = m.resize((x1 - x0, y1 - y0), Image.BOX)
        if shadow:
            sh = m.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.5 * a))
            L = Image.new("RGBA", m.size, (0, 0, 0, 0))
            L.putalpha(sh)
            self.im.alpha_composite(L, (x0, min(H - 1, y0 + 3)) if y0 + 3 + m.size[1] <= H else (x0, y0))
        L = Image.new("RGBA", m.size, (*col, 0))
        L.putalpha(m.point(lambda v: int(v * a)))
        self.im.alpha_composite(L, (x0, y0))

    def marker(self, pts, t0, d=0.35, col=RED, w=11):
        """marker stroke that draws itself"""
        q = self.k(t0, d, "io")
        if q <= 0:
            return
        P = np.array(pts, float)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        e = L[-1] * q
        n = int(np.searchsorted(L, e))
        out = list(map(tuple, P[:n]))
        if 0 < n < len(P):
            u = (e - L[n - 1]) / max(1e-6, L[n] - L[n - 1])
            out.append(tuple(P[n - 1] + (P[n] - P[n - 1]) * u))
        self.line(out, col, w, 0.96, True)

    def circle(self, x, y, rx, ry, t0, d=0.5, col=RED, w=10, seed=1):
        r = np.random.default_rng(seed)
        ph = r.uniform(0, 6)
        T = np.linspace(-0.35, 2 * math.pi + 0.35, 70)
        self.marker([(x + rx * (1 + 0.035 * math.sin(2 * a + ph) + 0.03 * i / 70) * math.cos(a - 1.9), y + ry * (1 + 0.04 * math.sin(3 * a + ph) - 0.05 * i / 70) * math.sin(a - 1.9)) for i, a in enumerate(T)], t0, d, col, w)

    def cross(self, x, y, s, t0, d=0.16, col=RED, w=None, gap=0.10):
        w = w or s * 0.16
        self.marker([(x - s, y - s * 0.92), (x - s * 0.1, y + s * 0.03), (x + s, y + s)], t0, d, col, w)
        self.marker([(x + s * 0.95, y - s), (x + s * 0.05, y - s * 0.02), (x - s, y + s * 0.94)], t0 + d + gap, d, col, w)

    def strike(self, x0, x1, y, t0, d=0.25, col=RED, w=12):
        n = 12
        self.marker([(x0 + (x1 - x0) * i / n, y + 5 * math.sin(i * 1.3) - (x1 - x0) * 0.012 * i / n) for i in range(n + 1)], t0, d, col, w)

    def arrow(self, x, y, s=1.0, t0=None, rot=0, col=RED):
        """fat arrow pointing down with its tip at (x, y)"""
        q = 1.0 if t0 is None else self.k(t0, 0.3, "back")
        if t0 is not None and self.t < t0:
            return
        z = 3
        L = Image.new("RGBA", (120 * z, 150 * z), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        p = [(42, 14), (78, 14), (78, 74), (104, 74), (60, 132), (16, 74), (42, 74)]
        d.polygon([(a * z, b * z) for a, b in p], fill=(*col, 255))
        d.polygon([(78 * z, 14 * z), (84 * z, 20 * z), (84 * z, 74 * z), (78 * z, 74 * z)], fill=tuple(int(c * 0.6) for c in col) + (255,))
        d.polygon([(104 * z, 74 * z), (108 * z, 80 * z), (64 * z, 138 * z), (60 * z, 132 * z)], fill=tuple(int(c * 0.6) for c in col) + (255,))
        L = L.resize((120, 150), Image.LANCZOS)
        bob = 5 * math.sin(self.t * 5)
        a = math.radians(rot)
        self.put(L, x - 63 * s * math.sin(a), y - 63 * s * math.cos(a) + bob, 1.0, s * q, rot)

    def shaft(self, x, w0=60, w1=900, a=0.20, y1=1080, col=(235, 240, 255), blur=46):
        """soft light cone from the ceiling (black studio haze)"""
        k = (int(x), w0, w1, y1, blur)
        if k not in _TL:
            m = Image.new("L", (W // 4, H // 4), 0)
            ImageDraw.Draw(m).polygon([((x - w0 / 2) / 4, -30), ((x + w0 / 2) / 4, -30), ((x + w1 / 2) / 4, y1 / 4), ((x - w1 / 2) / 4, y1 / 4)], fill=255)
            m = np.asarray(m.filter(ImageFilter.GaussianBlur(blur / 4)), np.float32)
            y = np.linspace(1, 0.12, m.shape[0])[:, None]
            _TL[k] = Image.fromarray((m * y).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        b = np.asarray(self.im.convert("RGB"), np.float32)
        q = np.asarray(_TL[k], np.float32)[..., None] / 255 * a
        c = np.array(col, np.float32)
        self.im = Image.fromarray(np.clip(b + (c - b) * q, 0, 255).astype(np.uint8)).convert("RGBA")

    def price(self, s, x, y, t0, size=110, col=GRN, arrow=True, t1=None, down=None):
        """green money number, red arrow below it"""
        self.text(s, x, y, size, col, "B", t0, t1=t1, shadow=0.5, stroke=0)
        if arrow and (t1 is None or self.t < t1):
            self.arrow(x, y + size * 0.62 + 118 * (size / 110) + (down or 0), size / 110 * 0.8, t0 + 0.12)

    def count(self, v0, v1, t0, d, fmt=money):
        q = ease((self.t - t0) / d, "out") if d else 1
        return fmt(v0 + (v1 - v0) * q)

    def lab(self, s, x, y, to=None, col=WHT, t0=0, size=44, k="B", w=4, side=None):
        """small label with a leader line towards `to`"""
        if self.t < t0:
            return
        q = self.k(t0, 0.35)
        if to is not None:
            L = text_layer(s, k, size, col)
            hw, hh = L.width / 2 - size * 0.30, size * 0.55
            dx, dy = to[0] - x, to[1] - y
            m = 1e9
            if dx:
                m = min(m, hw / abs(dx))
            if dy:
                m = min(m, hh / abs(dy))
            a = (x + dx * m, y + dy * m)
            self.line([a, (a[0] + (to[0] - a[0]) * q, a[1] + (to[1] - a[1]) * q)], col, w, 0.95, True)
        self.text(s, x, y, size, col, k, t0)

    def base(self, a=0.6, h=320):
        """darker lower edge, so that a white caption can be read on a light picture"""
        self._based = True
        r = np.zeros(H, np.float32)
        u = np.linspace(0, 1, h, dtype=np.float32)
        r[-h:] = a * u * u * (3 - 2 * u)
        A = np.asarray(self.im.convert("RGB"), np.float32) * (1 - r)[:, None, None]
        self.im = Image.fromarray(A.astype(np.uint8)).convert(self.im.mode)

    def roof(self, a=0.6, h=360):
        """darker upper edge for a white number on a busy picture"""
        r = np.zeros(H, np.float32)
        u = np.linspace(1, 0, h, dtype=np.float32)
        r[:h] = a * np.clip(1.6 * u, 0, 1) ** 2 * (3 - 2 * np.clip(1.6 * u, 0, 1))
        A = np.asarray(self.im.convert("RGB"), np.float32) * (1 - r)[:, None, None]
        self.im = Image.fromarray(A.astype(np.uint8)).convert(self.im.mode)

    def cap(self, s, t0=0.15, pin=False, y=985, size=50, x=W / 2, t1=None):
        """who / where caption at the bottom: white lowercase letters, red map pin for places"""
        if self.t < t0:
            return
        q = self.k(t0, 0.3)
        if t1 is not None:
            q *= 1 - self.k(t1, 0.2)
        if VID in ("4", "5") and not getattr(self, "_based", False):              # a soft dark ground, so that it reads on snow and clouds
            self.base(0.42 * q, 300)
        L = text_layer(s, "R", size, WHT, 0.85, blur=7)
        yy = y + (1 - q) * 18
        off = 0
        if pin:
            P = pin_icon(int(size * 1.35))
            off = P.width * 0.62
            b = self.k(t0, 0.4, "back")
            self.put(P, x - L.width / 2 + off * 0.35 - size * 0.10, yy - size * 0.12 - (1 - b) * 60, q)
        self.put(L, x + off * 0.5, yy, q)

    def foot(self, s, t0=0.2, size=27, x=W / 2, y=1046, a=0.85):
        if self.t >= t0:
            self.put(text_layer(s, "R", size, WHT, 0.9, blur=5), x, y, a * self.k(t0, 0.4))

    def note(self, s, x, y, t0, size=64, rot=0, col=RED, k="M", t1=None):
        """handwritten marker note, revealed left to right"""
        if self.t < t0:
            return
        L = text_layer(s, k, size, col, 0.35)
        q = self.k(t0, 0.10 + 0.028 * len(s), "lin")
        if q < 1:
            m = np.zeros((L.height, L.width), np.uint8)
            m[:, :int(L.width * q)] = 255
            L = L.copy()
            L.putalpha(Image.fromarray((np.asarray(L.getchannel("A")).astype(np.uint16) * m // 255).astype(np.uint8)))
        a = 1.0 if t1 is None else 1 - self.k(t1, 0.2)
        self.put(L, x, y, a, 1.0, rot)

    def timer(self, s, x, y, size=120, t0=0, col=(255, 60, 48), panel=True):
        if self.t < t0:
            return
        q = self.k(t0, 0.3, "back")
        L = text_layer(s, "D", size, col, 0.0)
        if panel:
            w, h = int(L.width + size * 0.2), int(size * 1.42)
            P = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
            d = ImageDraw.Draw(P)
            d.rounded_rectangle((20, 24, 20 + w, 24 + h), size * 0.2, fill=(0, 0, 0, 110))
            P = P.filter(ImageFilter.GaussianBlur(8))
            d = ImageDraw.Draw(P)
            d.rounded_rectangle((20, 18, 20 + w, 18 + h), size * 0.2, fill=(18, 18, 21, 238), outline=(74, 74, 80, 255), width=3)
            self.put(P, x, y, min(1, q), 0.6 + 0.4 * q)
        self.put(L, x, y - size * 0.02, min(1, q), 0.6 + 0.4 * q)

    def shade(self, a=0.5, col=(0, 0, 0)):
        self.im.alpha_composite(Image.new("RGBA", (W, H), (*col, int(255 * min(1, max(0, a))))))


_PIN = {}


def pin_icon(h):
    if h not in _PIN:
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
        _PIN[h] = sh
    return _PIN[h]


OV = {}


def ov(*ids):
    def deco(fn):
        for i in ids:
            OV[i] = fn
        return fn
    return deco


def load():
    """fill OV (imported late: ov_shots needs kit2, and kit2 needs this file)"""
    import importlib
    from vid import VID
    return importlib.import_module("ov_shots" if VID == "3" else f"ov{VID}")


def draw(sid, im, f, sh, trk):
    """im = uint8 RGB frame (f counts from 1) -> frame with overlays"""
    m = load()
    if sid not in OV:
        return im
    c = m.Ov(im, f, sh, trk)
    OV[sid](c)
    return np.asarray(c.im.convert("RGB"))
