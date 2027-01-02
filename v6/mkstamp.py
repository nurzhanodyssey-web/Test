"""Our own drawing of the British Guiana 1c magenta of 1856 (old public-domain design, redrawn), cut to eight corners and worn"""
import math
import os
import random

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1400, 1180
g = random.Random(5)
N = np.random.default_rng(5)


def F(s, n="PlayfairDisplay", w=None):
    f = ImageFont.truetype(f"{R}/assets/fonts/{n}.ttf", s)
    if w:
        try:
            f.set_variation_by_axes([w])
        except Exception:
            pass
    return f


def cloud(o, amp):
    a = np.zeros((H, W), np.float32)
    for k in range(o):
        n = 4 * 2 ** k
        b = Image.fromarray((N.random((n, n + 1)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        a += (np.asarray(b, np.float32) / 255 - 0.5) * amp / 1.6 ** k
    return a


base = np.ones((H, W, 3), np.float32) * np.array([150, 44, 84], np.float32)
c = cloud(7, 1.0)[..., None]
base += c * np.array([46, 34, 38])
d = cloud(5, 1.0)[..., None]
base += np.clip(d - 0.12, 0, 1) * np.array([70, 90, 80])                        # rubbed places
base += N.normal(0, 7, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
ink = Image.new("L", (W, H), 0)
q = ImageDraw.Draw(ink)
B = (170, 130, W - 170, H - 130)
q.rectangle(B, outline=255, width=13)
q.rectangle((B[0] + 92, B[1] + 92, B[2] - 92, B[3] - 92), outline=255, width=9)


def word(s, cx, cy, size, rot=0, n="PlayfairDisplay", w=800, sp=0):
    f = F(size, n, w)
    t = Image.new("L", (1400, 260), 0)
    dd = ImageDraw.Draw(t)
    x = 20
    for ch in s:
        dd.text((x, 40), ch, fill=255, font=f)
        x += dd.textlength(ch, font=f) + sp
    t = t.crop(t.getbbox()).rotate(rot, expand=True, resample=Image.BICUBIC)
    ink.paste(255, (int(cx - t.width / 2), int(cy - t.height / 2)), t)


cx, cy = W / 2, H / 2
word("BRITISH", B[0] + 46, cy, 92, 90, w=900, sp=22)
word("GUIANA", B[2] - 46, cy, 92, -90, w=900, sp=30)
word("POSTAGE", cx, B[1] + 46, 88, w=900, sp=34)
word("ONE CENT", cx, B[3] - 46, 88, w=900, sp=30)
word("DAMUS PETIMUS", cx, cy - 285, 64, w=900, sp=14)
word("QUE VICISSIM", cx, cy + 290, 64, w=900, sp=14)
# the little ship
K = 1.42
sx, sy = cx, cy + 112
P_ = lambda x, y: (sx + K * x, sy + K * y)                                     # noqa: E731
q.polygon([P_(-235, -26), P_(250, -42), P_(196, 42), P_(-190, 42)], fill=255)
for m, h in ((-130, 190), (20, 232), (150, 178)):
    q.line([P_(m, -30), P_(m + 6, -30 - h)], fill=255, width=14)
    for w_, y0, y1 in ((66, 0.30, 0.60), (52, 0.62, 0.84), (36, 0.86, 1.0)):
        a, b = -30 - h * y0, -30 - h * y1
        q.polygon([P_(m - w_, a), P_(m + w_ * 0.9, a), P_(m + w_ * 0.74, b), P_(m - w_ * 0.78, b)], outline=255, width=9)
        for z in range(1, 4):
            y = a + (b - a) * z / 4
            q.line([P_(m - w_ * 0.84, y), P_(m + w_ * 0.76, y)], fill=255, width=5)
q.line([P_(245, -42), P_(296, -72)], fill=255, width=12)
for k in range(4):
    y = 58 + 13 * k
    q.line([P_(-300 + 20 * k + i * 26, y + 5 * math.sin(i * 1.3 + k)) for i in range(int((600 - 40 * k) / 26))], fill=255, width=6)
ink = ink.filter(ImageFilter.GaussianBlur(1.1))
wear = np.clip(0.92 + cloud(7, 1.3) + N.normal(0, 0.10, (H, W)), 0.12, 1)
k = (np.asarray(ink, np.float32) / 255 * wear)[..., None] * 0.93
a = np.asarray(im, np.float32) * (1 - k) + np.array([28, 10, 18]) * k
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
# initials of the clerk across it
t = Image.new("L", (900, 420), 0)
ImageDraw.Draw(t).text((60, 30), "E.D.W.", fill=255, font=F(250, "Caveat", 600))
t = t.rotate(14, expand=True, resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(1))
p = Image.new("L", (W, H), 0)
p.paste(t, (230, 150))
# the black postmark
pm = Image.new("L", (W, H), 0)
z = ImageDraw.Draw(pm)
z.ellipse((690, 40, 1270, 620), outline=255, width=12)
z.ellipse((800, 150, 1160, 510), outline=255, width=8)
pm = np.asarray(pm.filter(ImageFilter.GaussianBlur(2)), np.float32) / 255 * np.clip(0.45 + cloud(6, 1.6), 0, 1)
k = np.maximum(np.asarray(p, np.float32) / 255 * 0.50, pm * 0.42)[..., None]
a = np.asarray(im, np.float32) * (1 - k) + np.array([24, 14, 24]) * k
im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
im.save(f"{R}/assets/tex6/stamp.png")
