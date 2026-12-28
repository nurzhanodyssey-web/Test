"""the picture in the two O of the logo: green steps that go on from the left lens into the right one"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 2000, 1000
y = np.linspace(0, 1, H)[:, None, None]
im = Image.fromarray(np.broadcast_to(np.array([20, 105, 255]) * (1 - y) + np.array([196, 240, 255]) * y, (H, W, 3)).astype("uint8").copy())
d = ImageDraw.Draw(im)
n = 8
for i in range(n):
    x0, x1, t = W * i / n, W * (i + 1) / n, H * (.86 - .62 * i / (n - 1))
    d.rectangle((x0, t, x1, H), fill=(38, 196, 62)); d.rectangle((x0, t, x1, t + 40), fill=(160, 255, 140)); d.rectangle((x1 - 20, t + 40, x1, H), fill=(18, 128, 44))
im = im.filter(ImageFilter.GaussianBlur(1.5))
g = Image.new("L", (W, H), 0); q = ImageDraw.Draw(g)
for a in (0, W // 2):
    q.polygon([(a + 330, 0), (a + 520, 0), (a + 170, H), (a - 20, H)], fill=120); q.polygon([(a + 580, 0), (a + 640, 0), (a + 290, H), (a + 230, H)], fill=95)
im.paste((255, 255, 255), (0, 0), g.filter(ImageFilter.GaussianBlur(6)))
im.save(f"{R}/brand/src/lens2.png")
