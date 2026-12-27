"""the picture in the glasses of the avatar: green steps going up into a bright sky (left half = left lens, right half = right lens)"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1600, 560
y = np.linspace(0, 1, H)[:, None, None]
sky = np.array([28, 120, 255]) * (1 - y) + np.array([190, 236, 255]) * y
im = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).astype("uint8").copy())
d = ImageDraw.Draw(im)
n = 9
for i in range(n):                                                       # one staircase that runs through both lenses
    x0, x1 = W * i / n, W * (i + 1) / n
    t = H * (0.80 - 0.62 * i / (n - 1))
    d.rectangle((x0, t, x1, H), fill=(38, 190, 60))
    d.rectangle((x0, t, x1, t + 26), fill=(150, 255, 130))
    d.rectangle((x1 - 14, t + 26, x1, H), fill=(20, 130, 44))
im = im.filter(ImageFilter.GaussianBlur(1.2))
g = Image.new("L", (W, H), 0)                                            # soft window light
q = ImageDraw.Draw(g)
for a in (0, W // 2):
    q.polygon([(a + 150, 0), (a + 290, 0), (a + 130, H), (a - 10, H)], fill=120)
    q.polygon([(a + 330, 0), (a + 372, 0), (a + 212, H), (a + 170, H)], fill=90)
im.paste((255, 255, 255), (0, 0), g.filter(ImageFilter.GaussianBlur(5)))
im.save(f"{R}/brand/src/lens.png")
