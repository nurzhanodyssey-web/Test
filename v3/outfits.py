"""front/back outfit textures for v3/human.py: left half of the image = front, right half = back.
u = (x / 1.3 + 0.5) / 2, v = (z - 0.75) / 0.85 (metres in the rest pose)."""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tex3")
W, H = 2600, 1700            # 1300 px per metre * 1.3 m / 2 halves, 2000 px per metre vertically
S = 1000 / 1.0


def X(x):
    return (x / 1.3 + 0.5) * W / 2


def Z(z):
    return H - (z - 0.75) / 0.85 * H


def new(col):
    im = Image.new("RGB", (W, H), col)
    return im, ImageDraw.Draw(im)


def poly(d, pts, col, mirror=False):
    d.polygon([(X(x), Z(z)) for x, z in pts], fill=col)
    if mirror:
        d.polygon([(X(-x), Z(z)) for x, z in pts], fill=col)


def line(d, pts, col, w, mirror=False):
    d.line([(X(x), Z(z)) for x, z in pts], fill=col, width=w, joint="curve")
    if mirror:
        d.line([(X(-x), Z(z)) for x, z in pts], fill=col, width=w, joint="curve")


def dot(d, x, z, r, col):
    d.ellipse((X(x) - r * 1000, Z(z) - r * 2000, X(x) + r * 1000, Z(z) + r * 2000), fill=col)


def fabric(im, amt=5, seed=1):
    import numpy as np
    a = np.asarray(im).astype(np.int16)
    n = np.random.default_rng(seed).integers(-amt, amt + 1, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def suit(name="suit", cloth=(34, 38, 54), shirt=(238, 240, 244), tie=(150, 22, 30), lapel=None):
    im, d = new(cloth)
    dark = tuple(int(c * 0.62) for c in cloth)
    lap = lapel or tuple(min(255, int(c * 1.22)) for c in cloth)
    neck = 1.50
    poly(d, [(-0.085, neck + 0.08), (0.085, neck + 0.08), (0.0, 1.155)], shirt)                 # shirt V
    line(d, [(0.0, 1.44), (0.0, 1.17)], (215, 218, 224), 4)
    poly(d, [(-0.017, 1.462), (0.017, 1.462), (0.011, 1.430), (-0.011, 1.430)], tuple(int(c * 0.8) for c in tie))
    poly(d, [(-0.010, 1.432), (0.010, 1.432), (0.026, 1.215), (0.0, 1.165), (-0.026, 1.215)], tie)
    for k in range(9):
        z = 1.41 - 0.028 * k
        line(d, [(-0.02, z), (0.02, z + 0.012)], tuple(min(255, int(c * 1.35)) for c in tie), 5)
    poly(d, [(0.030, neck + 0.02), (0.075, neck + 0.05), (0.052, 1.415)], shirt, True)            # collar tips
    line(d, [(0.030, neck), (0.052, 1.415), (0.078, neck + 0.03)], (200, 203, 210), 4, True)
    poly(d, [(0.082, neck + 0.06), (0.135, 1.405), (0.098, 1.395), (0.118, 1.355), (0.004, 1.150), (0.0, 1.165)], lap, True)  # lapels
    line(d, [(0.135, 1.405), (0.098, 1.395), (0.118, 1.355), (0.004, 1.150)], dark, 7, True)
    line(d, [(0.082, neck + 0.05), (0.0, 1.158)], dark, 6, True)
    line(d, [(0.004, 1.152), (0.012, 0.80)], dark, 7)
    for z in (1.10, 1.00):
        dot(d, 0.018, z, 0.0085, (18, 18, 22))
        dot(d, 0.018, z, 0.0045, (60, 60, 66))
    line(d, [(0.075, 1.02), (0.16, 1.012)], dark, 9, True)
    line(d, [(0.085, 1.300), (0.150, 1.312)], dark, 8)
    poly(d, [(0.092, 1.302), (0.142, 1.312), (0.128, 1.336), (0.116, 1.316), (0.104, 1.332)], (242, 242, 246))  # pocket square
    # back seam
    line(d, [(1.3, 1.5), (1.3, 0.8)], dark, 5)
    fabric(im, 4).save(f"{OUT}/top_{name}.png")


def police(name="police", cloth=(30, 36, 62), patch="POLICE"):
    im, d = new(cloth)
    dark, lite = tuple(int(c * 0.55) for c in cloth), tuple(min(255, int(c * 1.3)) for c in cloth)
    line(d, [(0, 1.5), (0, 0.8)], dark, 16)
    line(d, [(0.012, 1.5), (0.012, 0.8)], lite, 4)
    for k in range(6):
        dot(d, 0.0, 1.40 - 0.075 * k, 0.006, (205, 180, 90))
    poly(d, [(-0.013, 1.47), (0.013, 1.47), (0.008, 1.44), (-0.008, 1.44)], (12, 12, 16))
    poly(d, [(-0.008, 1.442), (0.008, 1.442), (0.022, 1.16), (0, 1.13), (-0.022, 1.16)], (14, 14, 18))   # tie
    for s in (-1, 1):
        poly(d, [(s * 0.055, 1.325), (s * 0.135, 1.325), (s * 0.135, 1.225), (s * 0.095, 1.21), (s * 0.055, 1.225)], tuple(int(c * 0.86) for c in cloth))
        line(d, [(s * 0.055, 1.325), (s * 0.135, 1.325), (s * 0.135, 1.225), (s * 0.095, 1.21), (s * 0.055, 1.225), (s * 0.055, 1.325)], dark, 5)
        poly(d, [(s * 0.055, 1.325), (s * 0.135, 1.325), (s * 0.135, 1.298), (s * 0.095, 1.285), (s * 0.055, 1.298)], lite)
        dot(d, s * 0.095, 1.298, 0.005, (210, 185, 95))
    # badge (star) on the chest
    cx, cz = 0.095, 1.365
    pts = []
    for k in range(14):
        a, r = math.pi * k / 7, 0.021 if k % 2 == 0 else 0.0135
        pts.append((cx + r * math.sin(a), cz + r * math.cos(a) * 1.05))
    poly(d, pts, (228, 188, 84))
    dot(d, cx, cz, 0.009, (250, 226, 150))
    d.rectangle((X(-0.13), Z(1.352), X(-0.07), Z(1.340)), fill=(226, 190, 90))
    # duty belt
    d.rectangle((0, Z(0.975), W, Z(0.925)), fill=(12, 12, 14))
    d.rectangle((X(-0.026), Z(0.978), X(0.026), Z(0.922)), fill=(200, 170, 85))
    if patch:
        f = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf", 100)
        t = Image.new("RGBA", (520, 130))
        ImageDraw.Draw(t).text((260, 65), patch, font=f, fill=(240, 240, 240), anchor="mm")
        t = t.resize((int(t.width * 0.5), t.height)).transpose(Image.FLIP_LEFT_RIGHT)
        # back half is mirrored in u, so flip the word there
        im.paste(t, (int(W * 0.75 - t.width / 2), int(Z(1.33))), t)
    fabric(im, 4).save(f"{OUT}/top_{name}.png")


def guard(name="guard"):
    im, d = new((205, 212, 224))
    line(d, [(0, 1.5), (0, 0.8)], (160, 168, 182), 9)
    for k in range(6):
        dot(d, 0.0, 1.40 - 0.075 * k, 0.005, (120, 126, 140))
    poly(d, [(-0.013, 1.47), (0.013, 1.47), (0.008, 1.44), (-0.008, 1.44)], (24, 28, 52))
    poly(d, [(-0.008, 1.442), (0.008, 1.442), (0.022, 1.16), (0, 1.13), (-0.022, 1.16)], (30, 35, 66))
    for s in (-1, 1):
        line(d, [(s * 0.055, 1.325), (s * 0.135, 1.325), (s * 0.135, 1.225), (s * 0.095, 1.21), (s * 0.055, 1.225), (s * 0.055, 1.325)], (160, 168, 182), 5)
    d.rectangle((X(0.068), Z(1.365), X(0.125), Z(1.345)), fill=(40, 46, 80))
    d.rectangle((0, Z(0.975), W, Z(0.935)), fill=(20, 20, 24))
    d.rectangle((X(-0.024), Z(0.978), X(0.024), Z(0.932)), fill=(190, 190, 196))
    fabric(im, 4).save(f"{OUT}/top_{name}.png")


def worker(name="worker"):
    im, d = new((238, 118, 20))
    for z in (1.02, 1.17):
        d.rectangle((0, Z(z + 0.030), W, Z(z - 0.030)), fill=(214, 236, 60))
        d.rectangle((0, Z(z + 0.018), W, Z(z - 0.018)), fill=(222, 226, 230))
    for s in (-1, 1):
        for off in (0, 1.3):
            for w, c in ((0.030, (214, 236, 60)), (0.018, (222, 226, 230))):
                poly(d, [(s * 0.105 - w + off, 1.52), (s * 0.105 + w + off, 1.52), (s * 0.105 + w + off, 1.17), (s * 0.105 - w + off, 1.17)], c)
    line(d, [(0, 1.5), (0, 0.8)], (150, 70, 10), 9)
    fabric(im, 5).save(f"{OUT}/top_{name}.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    suit()
    suit("suit_grey", (72, 74, 80), tie=(28, 40, 92))
    suit("suit_black", (18, 18, 21), tie=(16, 16, 18))
    police()
    guard()
    worker()
    print(os.listdir(OUT))
