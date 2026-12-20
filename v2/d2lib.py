"""2D motion-graphics kit for video 2 (PIL): backgrounds, text, easing, counters, icons, labels, photos.
A shot is a function f(t, T, S) -> RGB image, where t is seconds into the shot, T its duration and S a
per-shot cache dict for precomputed layers."""
import math
import os
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS = 1920, 1080, 24
INTER = "/usr/share/fonts/opentype/inter/"
ANTON = os.path.join(R, "assets", "fonts", "Anton.ttf")

GOLD = (255, 196, 60)
RED = (232, 57, 53)
GREEN = (46, 204, 113)
WHITE = (255, 255, 255)
CREAM = (245, 236, 215)
INK = (25, 22, 30)
BLUE = (60, 140, 230)
GREY = (120, 120, 128)

_fonts = {}


def font(size, w="Bold"):
    k = (size, w)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(ANTON if w == "Anton" else INTER + f"Inter-{w}.otf", int(size))
    return _fonts[k]


# ------------------------------------------------------------------ easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def inout(t):
    t = clamp(t)
    return 3 * t * t - 2 * t * t * t


def back(t, s=1.7):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def prog(t, t0, dur):
    return clamp((t - t0) / max(1e-6, dur))


def lerp(a, b, k):
    return a + (b - a) * k


# ------------------------------------------------------------------ backgrounds
def grad_bg(top, bottom, vignette=0.55, seed=0):
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, np.float32)[None, None]
    b = np.array(bottom, np.float32)[None, None]
    img = a * (1 - y) + b * y
    img = np.repeat(img, W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
    img *= (1 - vignette * np.clip((r - 0.3) / 0.7, 0, 1) ** 1.5)[..., None]
    rng = np.random.default_rng(seed)
    img += rng.normal(0, 4, img.shape[:2])[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def paper_bg(color=CREAM, seed=1):
    rng = np.random.default_rng(seed)
    base = np.ones((H, W, 3), np.float32) * np.array(color, np.float32)
    n = rng.normal(0, 1, (H // 8, W // 8)).astype(np.float32)
    n = np.array(Image.fromarray(((n + 3) * 40).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255 - 0.5
    base += n[..., None] * 18
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / math.sqrt(2)
    base *= (1 - 0.35 * np.clip((r - 0.4) / 0.6, 0, 1) ** 1.5)[..., None]
    return Image.fromarray(base.clip(0, 255).astype(np.uint8))


DARK = None


def dark_bg(tint=(30, 26, 40), seed=0):
    return grad_bg(tuple(c * 1.4 for c in tint), tuple(c * 0.5 for c in tint), 0.6, seed)


def grain(img, t, amount=6):
    rng = np.random.default_rng(int(t * 1000) % 100000)
    a = np.asarray(img).astype(np.int16)
    n = rng.integers(-amount, amount + 1, (H // 2, W // 2), dtype=np.int16)
    n = np.repeat(np.repeat(n, 2, 0), 2, 1)[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ text
def text_layer(txt, size, w="Bold", color=WHITE, shadow=True, stroke=0, stroke_col=(0, 0, 0)):
    f = font(size, w)
    b = f.getbbox(txt, stroke_width=stroke)
    pad = 30
    tw, th = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad
    im = Image.new("RGBA", (tw, th))
    if shadow:
        sh = Image.new("RGBA", (tw, th))
        ImageDraw.Draw(sh).text((pad - b[0] + 4, pad - b[1] + 6), txt, font=f, fill=(0, 0, 0, 160), stroke_width=stroke, stroke_fill=(0, 0, 0, 160))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).text((pad - b[0], pad - b[1]), txt, font=f, fill=color, stroke_width=stroke, stroke_fill=stroke_col)
    return im


def paste(dst, layer, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    """paste RGBA layer centred at (cx, cy) with scale/alpha/rotation"""
    if layer is None or scale <= 0.01 or alpha <= 0.01:
        return
    L = layer
    if abs(scale - 1) > 1e-3:
        L = L.resize((max(1, int(L.width * scale)), max(1, int(L.height * scale))), Image.BILINEAR)
    if rot:
        L = L.rotate(rot, Image.BICUBIC, expand=True)
    if alpha < 1:
        a = L.getchannel("A").point(lambda v: int(v * alpha))
        L = L.copy()
        L.putalpha(a)
    x, y = int(cx - L.width / 2), int(cy - L.height / 2)
    if dst.mode == "RGBA":
        dst.alpha_composite(L, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    else:
        dst.paste(L, (x, y), L)


def pop(t, t0, d=0.35):
    """scale for a pop-in starting at t0"""
    return back(prog(t, t0, d)) if t >= t0 else 0.0


def fade(t, t0, d=0.3):
    return ease(prog(t, t0, d))


def fmt_money(v, prefix="$"):
    return prefix + f"{int(round(v)):,}"


def counter(t, t0, d, v1, v0=0.0, curve=3):
    k = prog(t, t0, d)
    k = 1 - (1 - k) ** curve
    return v0 + (v1 - v0) * k


def big_number(img, txt, cx, cy, size=170, color=GOLD, scale=1.0, alpha=1.0, w="Anton"):
    paste(img, text_layer(txt, size, w, color, stroke=0), cx, cy, scale, alpha)


def label(img, txt, x, y, size=44, color=WHITE, alpha=1.0, anchor="c", w="Bold"):
    L = text_layer(txt, size, w, color)
    cx = x + (L.width / 2 - 30 if anchor == "l" else (-L.width / 2 + 30 if anchor == "r" else 0))
    paste(img, L, cx, y, 1.0, alpha)


def pin_label(img, txt, px, py, lx, ly, k, size=46):
    """reference-style label: a white dot at (px,py), a line to the label at (lx,ly), lowercase white text"""
    if k <= 0:
        return
    d = ImageDraw.Draw(img)
    ex, ey = lerp(px, lx, ease(k * 1.5)), lerp(py, ly, ease(k * 1.5))
    d.line((px, py, ex, ey), fill=WHITE, width=4)
    r = 9 * back(clamp(k * 2))
    d.ellipse((px - r, py - r, px + r, py + r), fill=WHITE)
    if k > 0.4:
        L = text_layer(txt, size, "Bold")
        off = L.width / 2 - 20
        cx = clamp(lx + (off if lx >= px else -off), L.width / 2 - 10, W - L.width / 2 + 10)
        paste(img, L, cx, ly, 1.0, fade(k, 0.4, 0.4))


def lower_third(img, name, role, k):
    """name plate bottom-left: yellow bar + white name + grey role"""
    if k <= 0:
        return
    e = ease(k)
    x0 = int(lerp(-700, 90, e))
    d = ImageDraw.Draw(img)
    n = text_layer(name, 58, "ExtraBold")
    r_ = text_layer(role, 34, "SemiBold", (230, 230, 230))
    w = max(n.width, r_.width) + 20
    d.rectangle((x0, 860, x0 + 12, 990), fill=GOLD)
    plate = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0))
    ImageDraw.Draw(plate).rounded_rectangle((0, 0, w + 30, 140), 16, fill=(10, 10, 14, 170))
    paste(img, plate, x0 + 30 + plate.width / 2, 925)
    paste(img, n, x0 + 20 + n.width / 2, 890)
    paste(img, r_, x0 + 20 + r_.width / 2, 960)


def stamp(img, txt, cx, cy, t, t0, color=RED, size=120, rot=-12):
    if t < t0:
        return
    k = prog(t, t0, 0.18)
    s = lerp(2.4, 1.0, ease(k))
    L = text_layer(txt, size, "Anton", color, shadow=False)
    box = Image.new("RGBA", (L.width + 40, L.height + 10))
    d = ImageDraw.Draw(box)
    d.rounded_rectangle((8, 8, box.width - 8, box.height - 8), 14, outline=color, width=12)
    box.alpha_composite(L, (20, 5))
    paste(img, box, cx, cy, s, ease(k), rot)


# ------------------------------------------------------------------ icons (drawn at size s, RGBA)
def _canvas(s):
    im = Image.new("RGBA", (int(s), int(s)))
    return im, ImageDraw.Draw(im)


def ico_coin(s=200, grey=False, mark=True):
    im, d = _canvas(s)
    c1 = (150, 150, 155) if grey else (240, 170, 30)
    c2 = (190, 190, 195) if grey else (255, 205, 70)
    d.ellipse((0, 0, s - 1, s - 1), fill=c1)
    d.ellipse((s * 0.08, s * 0.08, s * 0.92, s * 0.92), fill=c2)
    if mark:
        f = font(s * 0.62, "Black")
        col = (120, 120, 125) if grey else (200, 120, 10)
        d.text((s / 2, s / 2 + s * 0.02), "B", font=f, fill=col, anchor="mm")
        for dx in (-0.07, 0.07):
            d.rectangle((s * (0.48 + dx) - s * 0.02, s * 0.16, s * (0.48 + dx) + s * 0.02, s * 0.84), fill=col)
    return im


def ico_drive(s=300, label_col=GOLD):
    im, d = _canvas(s)
    d.rounded_rectangle((s * 0.15, s * 0.05, s * 0.85, s * 0.95), s * 0.06, fill=(50, 52, 60), outline=(25, 25, 30), width=int(s * 0.02))
    d.ellipse((s * 0.25, s * 0.15, s * 0.75, s * 0.65), fill=(170, 175, 185))
    d.ellipse((s * 0.45, s * 0.35, s * 0.55, s * 0.45), fill=(80, 80, 90))
    d.line((s * 0.5, s * 0.4, s * 0.68, s * 0.75), fill=(60, 60, 70), width=int(s * 0.03))
    d.rectangle((s * 0.25, s * 0.75, s * 0.75, s * 0.88), fill=label_col)
    return im


def ico_egg(s=300, outline=False):
    im, d = _canvas(s)
    box = (s * 0.18, s * 0.05, s * 0.82, s * 0.9)
    if outline:
        for k in range(0, 360, 12):  # dashed outline
            d.arc(box, k, k + 7, fill=(255, 255, 255, 200), width=int(s * 0.025))
        return im
    d.ellipse(box, fill=(240, 175, 40), outline=(170, 110, 20), width=int(s * 0.02))
    d.ellipse((s * 0.26, s * 0.1, s * 0.5, s * 0.4), fill=(255, 230, 150, 160))
    for k in range(3):
        y = s * (0.35 + 0.15 * k)
        d.arc((s * 0.18, y - s * 0.1, s * 0.82, y + s * 0.1), 0, 180, fill=(255, 245, 210), width=int(s * 0.02))
    for k in range(9):
        x = s * (0.24 + 0.065 * k)
        d.ellipse((x - s * 0.015, s * 0.5 - s * 0.015, x + s * 0.015, s * 0.5 + s * 0.015), fill=(255, 255, 255))
    d.rectangle((s * 0.4, s * 0.88, s * 0.6, s * 0.95), fill=(200, 140, 30))
    return im


def ico_key(s=240):
    im, d = _canvas(s)
    c = (240, 190, 60)
    d.ellipse((s * 0.05, s * 0.3, s * 0.45, s * 0.7), outline=c, width=int(s * 0.08))
    d.rectangle((s * 0.43, s * 0.46, s * 0.95, s * 0.56), fill=c)
    for x in (0.7, 0.85):
        d.rectangle((s * x, s * 0.56, s * (x + 0.06), s * 0.72), fill=c)
    return im


def ico_phone(s=240):
    im, d = _canvas(s)
    d.rounded_rectangle((s * 0.27, s * 0.05, s * 0.73, s * 0.95), s * 0.07, fill=(30, 30, 35), outline=(200, 200, 210), width=int(s * 0.02))
    d.rounded_rectangle((s * 0.31, s * 0.12, s * 0.69, s * 0.85), s * 0.03, fill=(70, 140, 230))
    d.ellipse((s * 0.47, s * 0.88, s * 0.53, s * 0.93), fill=(200, 200, 210))
    return im


def ico_password(s=300):
    im = Image.new("RGBA", (int(s * 1.6), int(s * 0.5)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, im.height - 1), 20, fill=(245, 245, 248), outline=(180, 180, 190), width=4)
    for k in range(8):
        x = s * 0.18 + k * s * 0.16
        d.ellipse((x - s * 0.05, im.height / 2 - s * 0.05, x + s * 0.05, im.height / 2 + s * 0.05), fill=(30, 30, 40))
    return im


def ico_house(s=260):
    im, d = _canvas(s)
    d.polygon([(s * 0.1, s * 0.48), (s * 0.5, s * 0.1), (s * 0.9, s * 0.48)], fill=(200, 70, 50))
    d.rectangle((s * 0.2, s * 0.45, s * 0.8, s * 0.92), fill=(240, 225, 195))
    d.rectangle((s * 0.42, s * 0.62, s * 0.58, s * 0.92), fill=(120, 75, 40))
    d.rectangle((s * 0.26, s * 0.55, s * 0.38, s * 0.67), fill=(110, 170, 230))
    d.rectangle((s * 0.62, s * 0.55, s * 0.74, s * 0.67), fill=(110, 170, 230))
    return im


def ico_bomb(s=300, horizontal=True):
    im = Image.new("RGBA", (int(s * 1.6), int(s * 0.7)))
    d = ImageDraw.Draw(im)
    w, h = im.size
    d.rounded_rectangle((w * 0.12, h * 0.2, w * 0.85, h * 0.8), h * 0.3, fill=(95, 100, 95), outline=(50, 52, 50), width=5)
    d.ellipse((w * 0.72, h * 0.2, w * 0.98, h * 0.8), fill=(95, 100, 95), outline=(50, 52, 50), width=5)
    d.polygon([(w * 0.14, h * 0.5), (0, h * 0.05), (w * 0.08, h * 0.5), (0, h * 0.95)], fill=(70, 72, 70))
    d.rectangle((w * 0.45, h * 0.2, w * 0.5, h * 0.8), fill=(230, 190, 40))
    return im


def ico_lock(s=200, col=GOLD):
    im, d = _canvas(s)
    d.arc((s * 0.25, s * 0.05, s * 0.75, s * 0.6), 180, 360, fill=(190, 190, 200), width=int(s * 0.09))
    d.line((s * 0.29, s * 0.33, s * 0.29, s * 0.48), fill=(190, 190, 200), width=int(s * 0.09))
    d.line((s * 0.71, s * 0.33, s * 0.71, s * 0.48), fill=(190, 190, 200), width=int(s * 0.09))
    d.rounded_rectangle((s * 0.15, s * 0.45, s * 0.85, s * 0.95), s * 0.06, fill=col)
    d.ellipse((s * 0.44, s * 0.6, s * 0.56, s * 0.72), fill=(80, 50, 10))
    d.rectangle((s * 0.48, s * 0.68, s * 0.52, s * 0.82), fill=(80, 50, 10))
    return im


def ico_person(s=120, col=(200, 200, 210)):
    im, d = _canvas(s)
    d.ellipse((s * 0.32, s * 0.05, s * 0.68, s * 0.41), fill=col)
    d.rounded_rectangle((s * 0.2, s * 0.45, s * 0.8, s * 1.0), s * 0.2, fill=col)
    return im


def ico_gavel(s=300):
    im, d = _canvas(s)
    d.rectangle((s * 0.45, s * 0.3, s * 0.55, s * 0.95), fill=(140, 85, 40))
    d.rounded_rectangle((s * 0.18, s * 0.1, s * 0.82, s * 0.36), s * 0.05, fill=(110, 65, 30))
    d.rectangle((s * 0.14, s * 0.12, s * 0.2, s * 0.34), fill=(220, 180, 70))
    d.rectangle((s * 0.8, s * 0.12, s * 0.86, s * 0.34), fill=(220, 180, 70))
    return im


def ico_pizza(s=260):
    im, d = _canvas(s)
    d.ellipse((0, 0, s - 1, s - 1), fill=(225, 165, 80))
    d.ellipse((s * 0.07, s * 0.07, s * 0.93, s * 0.93), fill=(215, 70, 40))
    d.ellipse((s * 0.1, s * 0.1, s * 0.9, s * 0.9), fill=(250, 215, 100))
    rnd = random.Random(int(s))
    for _ in range(9):
        a, r = rnd.uniform(0, math.tau), rnd.uniform(0, s * 0.3)
        x, y = s / 2 + r * math.cos(a), s / 2 + r * math.sin(a)
        d.ellipse((x - s * 0.06, y - s * 0.06, x + s * 0.06, y + s * 0.06), fill=(190, 40, 30))
    for k in range(4):
        a = k * math.pi / 4
        d.line((s / 2 - math.cos(a) * s * 0.45, s / 2 - math.sin(a) * s * 0.45, s / 2 + math.cos(a) * s * 0.45, s / 2 + math.sin(a) * s * 0.45), fill=(225, 165, 80), width=3)
    return im


def ico_pin(s=120, col=RED):
    im, d = _canvas(s)
    d.ellipse((s * 0.2, s * 0.0, s * 0.8, s * 0.6), fill=col)
    d.polygon([(s * 0.24, s * 0.38), (s * 0.5, s * 0.98), (s * 0.76, s * 0.38)], fill=col)
    d.ellipse((s * 0.4, s * 0.2, s * 0.6, s * 0.4), fill=WHITE)
    return im


def ico_cross(s=300, col=RED, width=0.12):
    im, d = _canvas(s)
    d.line((s * 0.1, s * 0.1, s * 0.9, s * 0.9), fill=col, width=int(s * width))
    d.line((s * 0.9, s * 0.1, s * 0.1, s * 0.9), fill=col, width=int(s * width))
    return im


def ico_ship(s=300, col=(110, 70, 35)):
    im, d = _canvas(s)
    d.polygon([(s * 0.05, s * 0.6), (s * 0.95, s * 0.6), (s * 0.8, s * 0.8), (s * 0.18, s * 0.8)], fill=col)
    for x, h in ((0.3, 0.45), (0.5, 0.55), (0.7, 0.42)):
        d.line((s * x, s * 0.6, s * x, s * (0.6 - h)), fill=(70, 45, 25), width=int(s * 0.02))
        d.polygon([(s * x - s * 0.1, s * (0.62 - h)), (s * x + s * 0.1, s * (0.62 - h)), (s * x + s * 0.12, s * (0.62 - h * 0.4)), (s * x - s * 0.12, s * (0.62 - h * 0.4))], fill=(240, 232, 210))
    return im


def ico_fire(s=260):
    im, d = _canvas(s)
    for k, (c, sc) in enumerate((((230, 70, 30), 1.0), ((250, 150, 40), 0.72), ((255, 230, 120), 0.45))):
        w = s * sc
        x0, y0 = (s - w) / 2, s - w * 1.15
        d.polygon([(x0, s), (x0 + w * 0.1, y0 + w * 0.6), (x0 + w * 0.35, y0 + w * 0.35), (x0 + w * 0.5, y0), (x0 + w * 0.65, y0 + w * 0.35), (x0 + w * 0.9, y0 + w * 0.6), (x0 + w, s)], fill=c)
    return im


def ico_pick(s=260):
    im, d = _canvas(s)
    d.line((s * 0.2, s * 0.9, s * 0.65, s * 0.3), fill=(140, 90, 40), width=int(s * 0.07))
    d.arc((s * 0.25, s * 0.05, s * 1.0, s * 0.7), 200, 330, fill=(150, 155, 165), width=int(s * 0.09))
    return im


def ico_calendar(s=260, top="", num=""):
    im, d = _canvas(s)
    d.rounded_rectangle((s * 0.05, s * 0.1, s * 0.95, s * 0.95), s * 0.06, fill=(250, 250, 250), outline=(60, 60, 70), width=4)
    d.rectangle((s * 0.05, s * 0.1, s * 0.95, s * 0.32), fill=RED)
    if top:
        d.text((s / 2, s * 0.21), top, font=font(s * 0.13, "Bold"), fill=WHITE, anchor="mm")
    if num:
        d.text((s / 2, s * 0.63), num, font=font(s * (0.4 if len(num) < 3 else 0.28), "Black"), fill=INK, anchor="mm")
    return im


def ico_wave(s=300):
    im, d = _canvas(s)
    for k in range(3):
        y = s * (0.35 + 0.2 * k)
        pts = [(x, y + s * 0.06 * math.sin(x / s * 4 * math.pi)) for x in range(0, int(s), 4)]
        d.line(pts, fill=(80, 170, 230), width=int(s * 0.05))
    return im


def ico_grave(s=260):
    im, d = _canvas(s)
    d.rounded_rectangle((s * 0.22, s * 0.1, s * 0.78, s * 0.9), s * 0.25, fill=(150, 150, 158))
    d.rectangle((s * 0.22, s * 0.4, s * 0.78, s * 0.9), fill=(150, 150, 158))
    d.text((s / 2, s * 0.45), "RIP", font=font(s * 0.16, "Black"), fill=(90, 90, 98), anchor="mm")
    d.rectangle((s * 0.05, s * 0.88, s * 0.95, s * 0.96), fill=(90, 140, 70))
    return im


def ico_drawer(s=260):
    im, d = _canvas(s)
    d.rectangle((s * 0.1, s * 0.15, s * 0.9, s * 0.9), fill=(150, 100, 60))
    d.rectangle((s * 0.15, s * 0.5, s * 0.85, s * 0.85), fill=(185, 130, 80), outline=(110, 70, 40), width=4)
    d.rectangle((s * 0.4, s * 0.62, s * 0.6, s * 0.68), fill=(230, 210, 150))
    d.rectangle((s * 0.15, s * 0.2, s * 0.85, s * 0.45), fill=(185, 130, 80), outline=(110, 70, 40), width=4)
    return im


def ico_trash(s=260):
    im, d = _canvas(s)
    for k, (x, y, r) in enumerate(((0.3, 0.7, 0.22), (0.65, 0.68, 0.25), (0.48, 0.45, 0.22))):
        d.ellipse((s * (x - r), s * (y - r), s * (x + r), s * (y + r)), fill=[(40, 40, 45), (60, 70, 60), (30, 30, 34)][k])
    d.rectangle((0, s * 0.88, s, s), fill=(110, 95, 75))
    return im


def ico_cloud(s=260, col=(240, 245, 255)):
    im, d = _canvas(s)
    for x, y, r in ((0.35, 0.55, 0.2), (0.55, 0.45, 0.25), (0.72, 0.58, 0.18)):
        d.ellipse((s * (x - r), s * (y - r), s * (x + r), s * (y + r)), fill=col)
    d.rectangle((s * 0.2, s * 0.58, s * 0.85, s * 0.76), fill=col)
    return im


def ico_hacker(s=260):
    im, d = _canvas(s)
    d.pieslice((s * 0.1, s * 0.1, s * 0.9, s * 1.5), 180, 360, fill=(25, 25, 30))
    d.ellipse((s * 0.3, s * 0.15, s * 0.7, s * 0.6), fill=(25, 25, 30))
    d.ellipse((s * 0.36, s * 0.25, s * 0.64, s * 0.58), fill=(5, 5, 8))
    d.ellipse((s * 0.42, s * 0.38, s * 0.47, s * 0.43), fill=GREEN)
    d.ellipse((s * 0.53, s * 0.38, s * 0.58, s * 0.43), fill=GREEN)
    return im


def bubble(txt, size=40, col=(255, 255, 255), ink=INK, tail="left"):
    L = text_layer(txt, size, "Bold", ink, shadow=False)
    w, h = L.width + 30, L.height + 30
    im = Image.new("RGBA", (w, h + 30))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h), 28, fill=col)
    tx = 50 if tail == "left" else w - 50
    d.polygon([(tx - 18, h - 2), (tx + 18, h - 2), (tx - 30 if tail == "left" else tx + 30, h + 28)], fill=col)
    im.alpha_composite(L, (15, 15))
    return im


# ------------------------------------------------------------------ photos
def load_photo(name):
    p = os.path.join(R, "assets", "pd", name)
    return Image.open(p).convert("RGB") if os.path.exists(p) else None


def ken_burns(photo, t, T, z0=1.05, z1=1.18, fx=(0.5, 0.5), tx=(0.5, 0.45), blur_bg=True, frame=None):
    """fill the frame with a photo moving slowly (zoom z0->z1, focus fx->tx in photo fractions)"""
    k = inout(t / T)
    z = lerp(z0, z1, k)
    cx, cy = lerp(fx[0], tx[0], k), lerp(fx[1], tx[1], k)
    pw, ph = photo.size
    s = max(W / pw, H / ph) * z
    cw, ch = W / s, H / ph * ph / s
    ch = H / s
    x0 = clamp(cx * pw - cw / 2, 0, pw - cw)
    y0 = clamp(cy * ph - ch / 2, 0, ph - ch)
    return photo.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def framed_photo(photo, height=760, border=30, col=(245, 240, 228)):
    p = photo.resize((int(photo.width * height / photo.height), height), Image.LANCZOS)
    fr = Image.new("RGBA", (p.width + 2 * border, p.height + 2 * border + 40), (*col, 255))
    fr.paste(p, (border, border))
    sh = Image.new("RGBA", (fr.width + 80, fr.height + 80))
    sh.paste((0, 0, 0, 150), (50, 56), fr)
    sh = sh.filter(ImageFilter.GaussianBlur(20))
    sh.alpha_composite(fr, (40, 40))
    return sh


def sparkle(d, x, y, r, a, col=(255, 240, 190)):
    c = (*col, int(255 * clamp(a)))
    d.polygon([(x, y - r), (x + r * 0.22, y), (x, y + r), (x - r * 0.22, y)], fill=c)
    d.polygon([(x - r, y), (x, y + r * 0.22), (x + r, y), (x, y - r * 0.22)], fill=c)


def shake_xy(t, t0, d=0.35, amp=18, seed=1):
    if t < t0 or t > t0 + d:
        return 0, 0
    k = 1 - (t - t0) / d
    r = random.Random(int(t * 100) + seed)
    return r.uniform(-amp, amp) * k, r.uniform(-amp, amp) * k
