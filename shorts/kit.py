"""drawing helpers for the vertical shorts (1080x1920, 24 fps)"""
import functools
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1080, 1920, int(os.environ.get("SFPS", 24))                     # video 6 has 30 pictures a second
F = {"A": f"{R}/assets/fonts/Anton.ttf", "M": f"{R}/assets/fonts/PermanentMarker.ttf", "T": f"{R}/assets/fonts/ShareTech.ttf",
     "B": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "S": "/usr/share/fonts/opentype/inter/Inter-Bold.otf"}
WHT, INK, YEL, RED, GRN, GOLD = (255, 255, 255), (16, 16, 20), (255, 214, 10), (226, 32, 38), (20, 190, 84), (255, 196, 60)


@functools.lru_cache(200)
def font(k, s):
    return ImageFont.truetype(F[k], int(s))


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    return 1 - (1 - clamp(x)) ** 3


def io(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def back(x, s=1.5):
    x = clamp(x) - 1
    return x * x * ((s + 1) * x + s) + 1


def lerp(a, b, k):
    return a + (b - a) * k


@functools.lru_cache(4000)
def text(txt, k="B", size=64, col=WHT, stroke=0, scol=(0, 0, 0), shadow=0.55, sh=8):
    """tight RGBA text layer with an outline and a soft shadow"""
    f = font(k, size)
    b = f.getbbox(txt, stroke_width=stroke)
    p = 26
    im = Image.new("RGBA", (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p), (0, 0, 0, 0))
    o = (p - b[0], p - b[1])
    if shadow:
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).text((o[0] + 2, o[1] + 6), txt, font=f, fill=int(255 * shadow), stroke_width=stroke)
        m = m.filter(ImageFilter.GaussianBlur(sh))
        im.putalpha(m)
    ImageDraw.Draw(im).text(o, txt, font=f, fill=col, stroke_width=stroke, stroke_fill=scol)
    return im


@functools.lru_cache(500)
def box(txt, k="A", size=76, col=INK, bg=WHT, px=30, py=16, r=18):
    """text on a rounded plate"""
    f = font(k, size)
    b = f.getbbox(txt)
    asc = f.getbbox("HX0$")
    w, h = b[2] - b[0] + 2 * px, asc[3] - asc[1] + 2 * py
    im = Image.new("RGBA", (w + 24, h + 28), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((12, 16, 12 + w, 16 + h), r, fill=110)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(7)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((12, 10, 12 + w, 10 + h), r, fill=bg)
    d.text((12 + px - b[0], 10 + py - asc[1]), txt, font=f, fill=col)
    return im


@functools.lru_cache(100)
def stampim(txt, size=150, col=RED):
    t = text(txt, "A", size, col, shadow=0)
    im = Image.new("RGBA", (t.width + 30, t.height + 10), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((8, 8, im.width - 9, im.height - 9), 20, outline=col, width=13)
    im.alpha_composite(t, (15, 5))
    return im


@functools.lru_cache(20)
def pinim(s=110):
    k = 4
    im = Image.new("RGBA", (s * k, int(s * 1.35) * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, r = s * k / 2, s * k * 0.36
    d.polygon([(c - r * 0.86, c + r * 0.5), (c + r * 0.86, c + r * 0.5), (c, s * k * 1.28)], fill=RED)
    d.ellipse((c - r, c - r, c + r, c + r), fill=RED)
    d.ellipse((c - r * 0.4, c - r * 0.4, c + r * 0.4, c + r * 0.4), fill=WHT)
    return im.resize((s, int(s * 1.35)), Image.LANCZOS)


@functools.lru_cache(300)
def clockim(txt, size=150):
    f = font("T", size)
    b = f.getbbox("0" * len(txt))
    w, h = b[2] - b[0] + 90, b[3] - b[1] + 70
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=(14, 14, 18, 240), outline=(70, 70, 78), width=3)
    d.text((w / 2, h / 2 + 4), txt, font=f, fill=(255, 58, 48), anchor="mm")
    return im


def put(A, im, cx, cy, sc=1.0, a=1.0, rot=0.0):
    """blend an RGBA picture (centre cx, cy) into the uint8 RGB frame A"""
    if sc <= 0.02 or a <= 0.01:
        return
    if abs(sc - 1) > 1e-3:
        im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.BICUBIC)
    if rot:
        im = im.rotate(rot, Image.BICUBIC, expand=True)
    x, y = round(cx - im.width / 2), round(cy - im.height / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(A.shape[1], x + im.width), min(A.shape[0], y + im.height)
    if x1 <= x0 or y1 <= y0:
        return
    p = np.asarray(im)[y0 - y:y1 - y, x0 - x:x1 - x]
    k = p[..., 3:].astype(np.float32) * (a / 255)
    q = A[y0:y1, x0:x1]
    q[:] = (q * (1 - k) + p[..., :3] * k + 0.5).astype(np.uint8)


# ------------------------------------------------------------------ picture into the 9:16 frame
def sharp(im, k=0.55, s=1.5):
    b = cv2.GaussianBlur(im, (0, 0), s)
    return cv2.addWeighted(im, 1 + k, b, -k, 0)


def window(f, cx, cw, yc=880):
    """1920x1080 frame -> 1080x1920.  cw = part of the width that is shown (0.3164 = full height).
    A wider window leaves room above and below: the picture is mirrored there, strongly blurred, with a soft edge."""
    h0, w0 = f.shape[:2]
    cw = max(cw, 0.31641)
    cx = clamp(cx, cw / 2, 1 - cw / 2)
    pw = cw * w0
    s = W / pw
    ph = h0 * s
    M = np.array([[s, 0, -(cx * w0 - pw / 2) * s], [0, s, 0]], np.float32)
    if ph >= H - 1.5:
        M[1, 2] = (H - ph) / 2
        return sharp(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE))
    y0 = clamp(yc - ph / 2, 0, H - ph)
    M[1, 2] = y0
    im = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
    y = np.arange(H, dtype=np.float32)
    bl = cv2.resize(cv2.GaussianBlur(cv2.resize(im, (W // 12, H // 12), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    ln = []                                                           # the colours of the outer rows run on, softly
    for a, b in ((y0 + 6, y0 + 66), (y0 + ph - 66, y0 + ph - 6)):
        r = im[int(max(0, a)):int(min(H, b))].astype(np.float32).mean(0)[None]
        ln.append(cv2.GaussianBlur(r, (0, 0), 70, borderType=cv2.BORDER_REPLICATE)[0])
    u = np.clip((y - y0) / ph, 0, 1)[:, None, None]
    far = np.maximum(y0 - y, y - y0 - ph)[:, None, None]
    ed = ln[0][None] * (u < 0.5) + ln[1][None] * (u >= 0.5)
    bl = (ed * 0.82 + bl * 0.18) * (1 - 0.16 * np.clip(far / 420, 0, 1))
    fe = 46.0
    k = np.clip((y - y0 - 2) / fe, 0, 1) * np.clip((y0 + ph - 2 - y) / fe, 0, 1) if y0 > 2 else np.clip((y0 + ph - 2 - y) / fe, 0, 1)
    k = (k * k * (3 - 2 * k))[:, None, None]
    im = sharp(im, 0.4 if s > 1 else 0.25, 1.2)
    return (im * k + bl * (1 - k) * 0.97 + 0.5).astype(np.uint8)


def photo(path, z0, z1, p0, p1, k, W_=W, H_=H):
    """slow move over a photo: zoom z (1 = cover), centre p (0..1), k = 0..1"""
    f = _img(path)
    h, w = f.shape[:2]
    c = max(W_ / w, H_ / h)
    s = c * lerp(z0, z1, k)
    cx, cy = lerp(p0[0], p1[0], k) * w, lerp(p0[1], p1[1], k) * h
    cx = clamp(cx, W_ / 2 / s, w - W_ / 2 / s)
    cy = clamp(cy, H_ / 2 / s, h - H_ / 2 / s)
    M = np.array([[s, 0, W_ / 2 - cx * s], [0, s, H_ / 2 - cy * s]], np.float32)
    return sharp(cv2.warpAffine(f, M, (W_, H_), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE), 0.5, 1.8)


@functools.lru_cache(12)
def _img(path):
    f = cv2.imread(path if path.startswith("/") else f"{R}/{path}")[..., ::-1]
    if max(f.shape[:2]) < 1600:                                       # small photo: clean the JPEG blocks before the enlargement
        f = cv2.bilateralFilter(f.copy(), 5, 14, 3)
    return f.copy()


@functools.lru_cache(8)
def vign(k=0.45, a=0.55):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2)) / math.sqrt(2)
    return (1 - k * np.clip((r - a) / (1 - a), 0, 1) ** 1.6)[..., None]
