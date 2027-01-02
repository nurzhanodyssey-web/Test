"""Screen of the phone in scene r3: a made-up dating profile with our own 3D rhino (no brand of a real app)"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 900, 1925


def F(s, w=700):
    f = ImageFont.truetype(f"{R}/assets/fonts/Inter.ttf", s)
    try:
        f.set_variation_by_axes([14 if s < 20 else 32, w])
    except Exception:
        pass
    return f


im = Image.new("RGB", (W, H), (250, 250, 252))
d = ImageDraw.Draw(im)
d.text((70, 42), "9:41", fill=(30, 30, 34), font=F(44))
d.rounded_rectangle((770, 50, 836, 84), 9, outline=(30, 30, 34), width=4)
d.rectangle((778, 58, 820, 76), fill=(30, 30, 34))
ph = Image.open(f"{R}/assets/tex6/sudan.png").convert("RGB")
x0, y0, w, h = 40, 130, W - 80, 1400
k = max(w / ph.width, h / ph.height)
ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
cx = int(os.environ.get("CX", (ph.width - w) // 2))
ph = ph.crop((cx, (ph.height - h) // 2, cx + w, (ph.height - h) // 2 + h)).filter(ImageFilter.UnsharpMask(3, 60, 2))
sh = Image.new("L", (1, h), 0)
for y in range(h):
    sh.putpixel((0, y), int(215 * max(0, (y / h - 0.60) / 0.40) ** 1.1))
ph = Image.composite(Image.new("RGB", (w, h), (10, 8, 10)), ph, sh.resize((w, h)))
mk = Image.new("L", (w, h), 0)
ImageDraw.Draw(mk).rounded_rectangle((0, 0, w - 1, h - 1), 46, fill=255)
im.paste(ph, (x0, y0), mk)
for i in range(4):                                                             # the little bars of a profile with several pictures
    d.rounded_rectangle((72 + i * 192, 158, 72 + i * 192 + 176, 168), 5, fill=(255, 255, 255) if i == 0 else (190, 185, 180))
d.text((86, 1232), "Sudan, 43", fill="white", font=F(118, 800))
d.ellipse((716, 1266, 790, 1340), fill=(58, 150, 245))
d.line([(734, 1304), (748, 1320), (773, 1286)], fill="white", width=11, joint="curve")
d.text((90, 1374), "Last of his kind", fill=(240, 238, 235), font=F(58, 500))
for x, r, c, t in ((220, 92, (244, 84, 92), "x"), (450, 70, (70, 160, 245), "s"), (680, 92, (52, 196, 120), "h")):
    y = 1706
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse((x - r, y - r + 10, x + r, y + r + 10), fill=70)
    im.paste(Image.new("RGB", (W, H), (150, 150, 160)), (0, 0), g.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.ellipse((x - r, y - r, x + r, y + r), fill="white")
    q = r * 0.42
    if t == "x":
        d.line([(x - q, y - q), (x + q, y + q)], fill=c, width=22)
        d.line([(x - q, y + q), (x + q, y - q)], fill=c, width=22)
    elif t == "s":
        import math
        P = [(x + (q if i % 2 else 2.2 * q) * 0.62 * math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else 1.05), y - (q if i % 2 else 2.2 * q) * 0.62 * math.cos(i * math.pi / 5)) for i in range(10)]
        d.polygon(P, fill=c)
    else:
        a = r * 0.30
        d.ellipse((x - 2 * a, y - 1.5 * a, x + 0.06 * a, y + 0.55 * a), fill=c)
        d.ellipse((x - 0.06 * a, y - 1.5 * a, x + 2 * a, y + 0.55 * a), fill=c)
        d.rectangle((x - 0.6 * a, y - 0.4 * a, x + 0.6 * a, y + 0.5 * a), fill=c)
        d.polygon([(x - 1.82 * a, y + 0.12 * a), (x + 1.82 * a, y + 0.12 * a), (x, y + 2.0 * a)], fill=c)
d.rounded_rectangle((300, 1886, 600, 1896), 5, fill=(40, 40, 44))
im.save(f"{R}/assets/tex6/profile.png")
