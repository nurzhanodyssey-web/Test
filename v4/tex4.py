"""drawn textures of video 4 -> assets/tex4   (python3 v4/tex4.py [name ...])"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3"))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

from tex3 import R, F, T, paper, stamp  # noqa: E402,F401

O = R + "/assets/tex4/"


def shamrock(d, x, y, s, col, n=4):
    for k in range(n):
        a = math.radians((45 if n == 4 else 0) + 360 / n * k)
        P = []
        for u in np.linspace(0, 2 * math.pi, 40):
            hx, hy = 16 * math.sin(u) ** 3 / 17 * s, (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u) + 17) / 17 * s
            P.append((x + hx * math.cos(a) + hy * math.sin(a), y - (-hx * math.sin(a) + hy * math.cos(a))))
        d.polygon(P, fill=col)
    d.line([(x, y), (x + s * 0.25, y + s * 1.3), (x + s * 0.6, y + s * 2.1)], fill=col, width=max(3, int(s * 0.16)))


def earth():
    im = Image.open(R + "/assets/geo/blue_marble.jpg").convert("RGB").resize((4096, 2048), Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255
    a = np.clip(a * 1.35 + 0.02, 0, 1) ** 0.86
    Image.fromarray((a * 255).astype("uint8")).save(O + "earth.jpg", quality=92)


def clouds():
    rng = np.random.default_rng(4)
    W, H = 2048, 1024
    t = np.zeros((H, W), np.float32)
    for k, a in ((6, 1.0), (12, 0.6), (26, 0.36), (54, 0.2), (110, 0.12)):
        g = rng.random((k // 2 + 1, k)).astype(np.float32)
        g = np.concatenate([g, g[:, :1]], 1)
        t += a * np.asarray(Image.fromarray(g).resize((W, H), Image.BICUBIC))
    y, x = np.mgrid[0:H, 0:W]
    sh = (28 * np.sin(y / 60) + 18 * np.sin(y / 23 + 1)).astype(int)
    t = t[y, (x + sh) % W]
    t = (t - t.min()) / (t.max() - t.min())
    band = 0.10 * np.cos((y / H - 0.5) * math.pi * 6) + 0.05
    q = np.clip((t + band - 0.52) / 0.24, 0, 1)
    L = np.dstack([np.full((H, W, 3), 255, np.uint8), (q * 235).astype(np.uint8)])
    Image.fromarray(L, "RGBA").save(O + "clouds.png")


def ticket():
    im = paper(480, 960, (250, 246, 236), 3)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 480, 190), fill=(200, 24, 40))
    T(d, "LUCKY", 240, 62, "A", 84, (255, 236, 120))
    T(d, "7s", 240, 142, "A", 72, (255, 255, 255))
    for i in range(3):
        for j in range(3):
            x, y = 90 + 150 * j, 290 + 150 * i
            d.rounded_rectangle((x - 62, y - 62, x + 62, y + 62), 18, fill=(196, 199, 206), outline=(120, 122, 130), width=5)
            T(d, "$", x, y, "B", 72, (150, 153, 160))
    d.rectangle((40, 720, 440, 790), fill=(255, 214, 60))
    T(d, "SCRATCH & WIN", 240, 755, "B", 42, (120, 20, 20))
    for k in range(46):
        x = 60 + k * 8
        if random.Random(k).random() < 0.6:
            d.rectangle((x, 830, x + 5, 910), fill=(20, 20, 20))
    im.save(O + "ticket.png")


def carico(d, x, y, s, col=(20, 90, 200)):
    d.rounded_rectangle((x - s, y - 0.10 * s, x + s, y + 0.38 * s), int(0.16 * s), fill=col)
    d.polygon([(x - 0.62 * s, y - 0.08 * s), (x - 0.36 * s, y - 0.50 * s), (x + 0.34 * s, y - 0.50 * s), (x + 0.66 * s, y - 0.08 * s)], fill=col)
    d.polygon([(x - 0.46 * s, y - 0.10 * s), (x - 0.28 * s, y - 0.40 * s), (x - 0.03 * s, y - 0.40 * s), (x - 0.03 * s, y - 0.10 * s)], fill=(210, 232, 250))
    d.polygon([(x + 0.04 * s, y - 0.10 * s), (x + 0.04 * s, y - 0.40 * s), (x + 0.28 * s, y - 0.40 * s), (x + 0.48 * s, y - 0.10 * s)], fill=(210, 232, 250))
    for q in (-0.55, 0.55):
        d.ellipse((x + q * s - 0.24 * s, y + 0.18 * s, x + q * s + 0.24 * s, y + 0.66 * s), fill=(25, 25, 28))
        d.ellipse((x + q * s - 0.11 * s, y + 0.31 * s, x + q * s + 0.11 * s, y + 0.53 * s), fill=(200, 200, 205))


def scratch(name, kind):
    """scratch card as it looks under the silver"""
    im = paper(1400, 900, (252, 247, 232), 5)
    d = ImageDraw.Draw(im)
    g = (30, 120, 56) if kind == "car" else (178, 26, 34)
    d.rectangle((0, 0, 1400, 210), fill=g)
    T(d, "SCRATCH TO WIN", 640, 108, "A", 130, (255, 236, 120))
    shamrock(d, 1240, 90, 46, (255, 236, 120))
    T(d, "Match three and win!", 700, 268, "B", 54, (60, 60, 66))
    for k in range(3):
        x = 270 + 430 * k
        d.rounded_rectangle((x - 185, 330, x + 185, 700), 34, fill=(255, 255, 255), outline=(170, 150, 90), width=8)
        if kind == "car":
            carico(d, x, 505, 140)
            T(d, "CAR", x, 652, "B", 56, (20, 60, 140))
        else:
            T(d, "$250,000", x, 515, "A", 82, (20, 110, 50))
    T(d, "No. 0077 1998", 220, 810, "T", 44, (90, 90, 96))
    for k in range(80):
        if random.Random(k + 9).random() < 0.55:
            d.rectangle((760 + k * 7, 770, 764 + k * 7, 850), fill=(20, 20, 20))
    im.save(O + name)


def board():
    im = Image.new("RGB", (1920, 900), (24, 52, 40))
    a = np.asarray(im, np.float32) + np.random.default_rng(2).normal(0, 3, (900, 1920, 1))
    b = np.asarray(Image.fromarray((np.random.default_rng(3).random((12, 26)) * 255).astype("uint8")).resize((1920, 900), Image.BICUBIC), np.float32)[..., None]
    im = Image.fromarray((a + (b / 255 - 0.4) * 16).clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    w = (232, 236, 228)
    for s, x, y, z in (("P(win) = 1 - (1 - p)", 420, 120, 86), ("n", 795, 80, 56), ("odds", 1500, 110, 78), ("prizes left?", 1530, 210, 74), ("price x n < prize", 440, 500, 84), ("n = 80,000", 1420, 640, 130), ("E[x] > 0  !!!", 420, 700, 104)):
        T(d, s, x, y, "C", z * 1.25, w)
    d.line((90, 330, 760, 330), fill=w, width=5)
    d.ellipse((1110, 540, 1740, 740), outline=(250, 214, 90), width=8)
    d.line((960, 430, 960, 830), fill=w, width=4)
    d.line((1050, 420, 1050, 480), fill=w, width=5)
    P = [(1050 + 9 * i, 480 - 1.4 * i - 60 * math.exp(-((i - 45) / 14) ** 2)) for i in range(80)]
    d.line(P, fill=w, width=5)
    im.filter(ImageFilter.GaussianBlur(0.8)).save(O + "board.png")


def diploma():
    im = paper(1100, 800, (250, 245, 228), 8)
    d = ImageDraw.Draw(im)
    d.rectangle((40, 40, 1060, 760), outline=(140, 24, 30), width=12)
    d.rectangle((62, 62, 1038, 738), outline=(190, 160, 80), width=4)
    T(d, "Doctor of Philosophy", 550, 250, "S", 78, (40, 30, 30))
    T(d, "Stanford, 1976", 550, 380, "S", 92, (140, 24, 30))
    T(d, "Joan R. Ginther", 550, 520, "C", 100, (30, 40, 110))
    d.ellipse((860, 580, 990, 710), fill=(190, 40, 40))
    im.save(O + "diploma.png")


def sign(name, lines, w=1200, h=520, bg=(86, 58, 34), col=(246, 226, 150), k="S"):
    im = paper(w, h, bg, 4, 14)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((18, 18, w - 18, h - 18), 30, outline=col, width=10)
    for s, y, z in lines:
        T(d, s, w / 2, y, k, z, col)
    im.save(O + name)


def warmap(name, red):
    """big wall screen: the world in green lines; or the alarm"""
    import json
    W, H = 2048, 1024
    im = Image.new("RGB", (W, H), (3, 16, 12) if not red else (30, 2, 3))
    d = ImageDraw.Draw(im)
    c = (40, 210, 120) if not red else (255, 70, 50)
    for k in range(0, W, 128):
        d.line((k, 0, k, H), fill=tuple(int(q * 0.16) for q in c), width=2)
    for k in range(0, H, 128):
        d.line((0, k, W, k), fill=tuple(int(q * 0.16) for q in c), width=2)
    J = json.load(open(R + "/assets/geo/ne_50m_countries.geojson"))
    for f in J["features"]:
        g = f["geometry"]
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            r = poly[0]
            if len(r) < 24:
                continue
            P = [((x + 180) / 360 * W, (86 - y) / 150 * H) for x, y in r]
            d.polygon(P, fill=tuple(int(q * 0.20) for q in c))
            d.line(P + P[:1], fill=c, width=2)
    if red:
        T(d, "ПУСК", W / 2, 420, "B", 330, (255, 225, 205))
        T(d, "LAUNCH", W / 2, 690, "B", 150, (255, 160, 130))
    im = im.filter(ImageFilter.GaussianBlur(1.0))
    im.save(O + name)


def main(a):
    J = dict(war=lambda: (warmap("war_green.png", False), warmap("war_red.png", True)), earth=earth, clouds=clouds, ticket=ticket, scar=lambda: scratch("scratch_car.png", "car"), sfifty=lambda: scratch("scratch_250.png", "250"), board=board, diploma=diploma,
             park=lambda: sign("park.png", [("SHENANDOAH", 190, 150), ("NATIONAL PARK", 360, 104)]),
             ward=lambda: sign("depart.png", [("DEPARTURES", 150, 120)], 1200, 300, (20, 24, 34), (255, 206, 60), "B"))
    for k in a or J:
        J[k]()
        print(k)


if __name__ == "__main__":
    main(sys.argv[1:])
