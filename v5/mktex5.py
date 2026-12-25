"""textures of the 3D scenes of video 5 (own drawings): suits -> assets/tex3/top_*.png, papers and pictures -> assets/tex5/*.png"""
import os
import random
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v5", f"{R}/v3"]
import outfits as O  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402

T = f"{R}/assets/tex5/"
FT = f"{R}/assets/fonts/"
INK = (34, 30, 28)


def font(n, s):
    return ImageFont.truetype(FT + n + ".ttf", s)


def pap(w, h, col=(236, 226, 200), seed=1, dirt=8):
    r = random.Random(seed)
    im = Image.new("RGB", (w, h), col)
    s = Image.new("L", (w // 24 + 2, h // 24 + 2))
    s.putdata([r.randrange(120, 136) for _ in range(s.width * s.height)])
    s = s.resize((w, h), Image.BICUBIC)
    px = Image.merge("RGB", [s.point(lambda v, c=c: max(0, min(255, c + (v - 128) * dirt // 8))) for c in col])
    return px


def ctext(d, x, y, s, f, col=INK, a="mm"):
    d.text((x, y), s, font=f, fill=col, anchor=a)


def lines(d, x0, y0, x1, y1, step=15, col=(88, 82, 76), w=3, seed=1):
    r = random.Random(seed)
    y = y0
    while y < y1:
        d.line([(x0, y), (x1 if r.random() > 0.12 else x0 + (x1 - x0) * r.uniform(0.4, 0.8), y)], fill=col, width=w)
        y += step


def news(name, title="EXTRA!", head="BIG NEWS", pic=None, size=250):
    im = pap(1000, 1400, (232, 224, 204), 3)
    d = ImageDraw.Draw(im)
    ctext(d, 500, 105, title, font("PlayfairDisplay", 170))
    for y in (205, 216):
        d.line([(50, y), (950, y)], fill=INK, width=4)
    L = head.split("\n")
    for k, t in enumerate(L):
        f = font("Anton", size)
        while d.textlength(t, font=f) > 900:
            f = font("Anton", f.size - 6)
        ctext(d, 500, 330 + k * size * 1.12, t, f)
    y = 330 + len(L) * size * 1.12 - size * 0.35
    if pic:
        p = pic((620, 440))
        im.paste(p, (330, int(y)))
        d.rectangle((330, int(y), 950, int(y) + 440), outline=INK, width=4)
        lines(d, 50, int(y) + 6, 305, int(y) + 440, seed=2)
        y += 470
    for k in range(3):
        lines(d, 50 + 306 * k, int(y), 338 + 306 * k, 1350, seed=4 + k)
    im.save(T + name)


def tower(sz):
    im = Image.new("RGB", sz, (206, 200, 184))
    d = ImageDraw.Draw(im)
    w, h = sz
    c, b = w / 2, h - 22
    for s in (-1, 1):
        d.polygon([(c + s * 130, b), (c + s * 92, b), (c + s * 34, b - 160), (c + s * 9, b - 370), (c, b - 400), (c, b - 190), (c + s * 14, b - 160), (c + s * 62, b - 60)], fill=INK)
    d.rectangle((c - 78, b - 128, c + 78, b - 112), fill=INK)
    d.rectangle((c - 44, b - 214, c + 44, b - 202), fill=INK)
    return im


def shipp(sz):
    im = Image.new("RGB", sz, (196, 198, 196))
    d = ImageDraw.Draw(im)
    w, h = sz
    d.rectangle((0, h * 0.72, w, h), fill=(120, 126, 130))
    d.polygon([(60, h * 0.60), (w - 40, h * 0.56), (w - 110, h * 0.76), (110, h * 0.76)], fill=INK)
    d.rectangle((230, h * 0.40, 400, h * 0.60), fill=INK)
    d.rectangle((290, h * 0.22, 330, h * 0.45), fill=INK)
    d.line([(430, h * 0.16), (430, h * 0.6)], fill=INK, width=6)
    return im


def face(sz):
    im = Image.new("RGB", sz, (200, 194, 180))
    d = ImageDraw.Draw(im)
    w, h = sz
    c = w / 2
    d.ellipse((c - 85, 70, c + 85, 300), fill=(120, 112, 104))
    d.polygon([(c - 200, h), (c - 130, 330), (c + 130, 330), (c + 200, h)], fill=INK)
    d.rectangle((c - 98, 60, c + 98, 118), fill=INK)
    d.rectangle((c - 130, 108, c + 130, 124), fill=INK)
    return im


def moonman(sz):
    im = Image.new("RGB", sz, (206, 200, 184))
    d = ImageDraw.Draw(im)
    w, h = sz
    c = w / 2
    d.arc((c - 330, h - 120, c + 330, h + 420), 180, 360, fill=INK, width=6)
    for s in (-1, 1):
        d.polygon([(c, 190), (c + s * 90, 90), (c + s * 210, 120), (c + s * 240, 230), (c + s * 180, 200), (c + s * 140, 250), (c + s * 90, 210), (c + s * 40, 270)], fill=INK)
        d.line([(c + s * 14, 300), (c + s * 22, 380)], fill=INK, width=14)
    d.ellipse((c - 28, 110, c + 28, 172), fill=INK)
    d.rounded_rectangle((c - 26, 168, c + 26, 310), 16, fill=INK)
    return im


def doc(name, title="", body=22, col=(240, 234, 214), stamp=None, sz=(900, 1240), seal=False, hand=False, seed=1):
    im = pap(*sz, col, seed)
    d = ImageDraw.Draw(im)
    w, h = sz
    y = 150
    for t in title.split("\n"):
        f = font("Caveat" if hand else "SpecialElite", 92)
        while d.textlength(t, font=f) > w - 160:
            f = font("Caveat" if hand else "SpecialElite", f.size - 4)
        ctext(d, w / 2, y, t, f)
        y += 105
    r = random.Random(seed)
    for k in range(body):
        yy = y + 20 + k * (h - y - 230) / body
        x1 = w - 100 if k % 6 < 5 else w * r.uniform(0.4, 0.8)
        if hand:
            P = [(x, yy + r.uniform(-9, 9)) for x in range(100, int(x1), 14)]
            d.line(P, fill=(40, 40, 70), width=4)
        else:
            x = 100
            while x < x1:
                q = r.uniform(26, 110)
                d.line([(x, yy), (min(x1, x + q), yy)], fill=(80, 74, 70), width=9)
                x += q + 16
    if stamp:
        s = Image.new("RGBA", (760, 220), (0, 0, 0, 0))
        q = ImageDraw.Draw(s)
        q.rounded_rectangle((12, 12, 748, 208), 18, outline=(190, 20, 24, 235), width=14)
        f = font("Anton", 140)
        while q.textlength(stamp, font=f) > 690:
            f = font("Anton", f.size - 4)
        q.text((380, 108), stamp, font=f, fill=(190, 20, 24, 235), anchor="mm")
        s = s.rotate(12, expand=True, resample=Image.BICUBIC)
        im.paste(s, (int(w / 2 - s.width / 2), int(h * 0.46)), s)
    if seal:
        d.ellipse((w - 270, h - 260, w - 110, h - 100), fill=(158, 22, 28))
        d.ellipse((w - 245, h - 235, w - 135, h - 125), outline=(120, 12, 18), width=7)
    im.save(T + name)


def book(name):
    """open medical book"""
    im = pap(1600, 1060, (240, 235, 220), 5)
    d = ImageDraw.Draw(im)
    for k, x in enumerate((60, 860)):
        ctext(d, x + 340, 70, ("SURGERY", "CHAPTER 1")[k], font("PlayfairDisplay", 64))
        lines(d, x, 140 if k else 560, x + 680, 1000, 22, seed=k + 2)
    d.rectangle((60, 130, 740, 530), outline=INK, width=4)
    c = (400, 330)
    d.ellipse((c[0] - 46, 150, c[0] + 46, 252), outline=INK, width=7)
    d.line([(400, 252), (400, 430)], fill=INK, width=8)
    for a, b in (((400, 285), (270, 350)), ((400, 285), (530, 350)), ((400, 430), (330, 520)), ((400, 430), (470, 520))):
        d.line([a, b], fill=INK, width=7)
    d.ellipse((408, 296, 440, 332), fill=(190, 30, 34))
    d.line([(440, 314), (620, 230)], fill=(190, 30, 34), width=5)
    ctext(d, 660, 215, "heart", font("Caveat", 60), (190, 30, 34))
    d.line([(800, 0), (800, 1060)], fill=(170, 162, 146), width=8)
    im.save(T + name)


def chess(name):
    im = Image.new("RGB", (800, 800), (92, 52, 28))
    d = ImageDraw.Draw(im)
    for i in range(8):
        for j in range(8):
            d.rectangle((40 + 90 * i, 40 + 90 * j, 130 + 90 * i, 130 + 90 * j), fill=(238, 222, 190) if (i + j) % 2 == 0 else (92, 52, 32))
    im.save(T + name)


def coupon(name):
    im = pap(1000, 620, (222, 232, 214), 7)
    d = ImageDraw.Draw(im)
    d.rectangle((24, 24, 976, 596), outline=(50, 96, 70), width=10)
    d.rectangle((44, 44, 956, 576), outline=(50, 96, 70), width=3)
    ctext(d, 500, 130, "REPLY COUPON", font("PlayfairDisplay", 96), (40, 84, 60))
    ctext(d, 500, 225, "good for one stamp", font("Caveat", 70), (40, 84, 60))
    lines(d, 90, 320, 560, 520, 34, (90, 130, 105), 4)
    d.ellipse((640, 290, 880, 530), outline=(150, 40, 40), width=8)
    ctext(d, 760, 410, "1920", font("SpecialElite", 80), (150, 40, 40))
    im.save(T + name)


def calendar(name, month="AUGUST", day=None):
    im = Image.new("RGB", (900, 1000), (248, 246, 240))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 900, 210), fill=(196, 34, 36))
    ctext(d, 450, 105, month, font("Anton", 130), (250, 248, 240))
    if day:
        ctext(d, 450, 590, day, font("Anton", 620), (34, 34, 38))
    else:
        for i in range(31):
            x, y = 105 + 115 * (i % 7), 300 + 135 * (i // 7)
            ctext(d, x, y, str(i + 1), font("Inter", 62), (50, 50, 56))
            d.line([(x - 40, y - 36), (x + 40, y + 36)], fill=(196, 34, 36), width=9)
            d.line([(x + 40, y - 36), (x - 40, y + 36)], fill=(196, 34, 36), width=9)
    im.save(T + name)


def suits():
    O.suit("suit_cream", (206, 194, 164), (246, 244, 238), (30, 44, 96))
    O.suit("suit_tweed", (112, 92, 66), (238, 234, 222), (70, 44, 30))
    O.suit("suit_brown", (84, 58, 42), (238, 234, 222), (150, 112, 40))
    O.suit("suit_blue", (44, 62, 104), (240, 242, 246), (150, 28, 34))
    O.suit("suit_lab", (238, 240, 240), (214, 224, 236), (46, 70, 120), lapel=(228, 231, 232))
    im, d = O.new((26, 32, 58))
    dark = (14, 18, 36)
    O.poly(d, [(-0.060, 1.58), (0.060, 1.58), (0.0, 1.300)], (240, 242, 246))
    O.poly(d, [(-0.011, 1.440), (0.011, 1.440), (0.018, 1.33), (0.0, 1.300), (-0.018, 1.33)], (12, 12, 16))
    O.poly(d, [(0.060, 1.56), (0.128, 1.405), (0.092, 1.395), (0.108, 1.365), (0.0, 1.285), (0.0, 1.300)], (32, 40, 70), True)
    O.line(d, [(0.128, 1.405), (0.092, 1.395), (0.108, 1.365), (0.0, 1.285)], dark, 6, True)
    O.line(d, [(0.010, 1.285), (0.020, 0.80)], dark, 6)
    for z in (1.25, 1.17, 1.09, 1.01):
        for s in (-1, 1):
            O.dot(d, s * 0.050, z, 0.0105, (120, 92, 30))
            O.dot(d, s * 0.050, z, 0.0080, (232, 196, 92))
    O.fabric(im, 4).save(f"{O.OUT}/top_suit_navy.png")


def flat(name, sid, t, crop=None, size=None):
    """a frame of a 2D scene as a picture on a wall or a screen"""
    import numpy as np
    import render5
    im = Image.fromarray(np.asarray(render5.frame(sid, int(t * 24)))[..., :3].astype("uint8"))
    if crop:
        im = im.crop(crop)
    if size:
        im = im.resize(size, Image.LANCZOS)
    im.save(T + name)
    print(name, im.size)


if __name__ == "__main__":
    a = sys.argv[1:] or ["suits", "papers"]
    if "suits" in a:
        suits()
    if "papers" in a:
        news("news.png", "EXTRA!", "RUSTY TOWER:\nWHO WILL PAY?", tower, 150)
        news("news_navy.png", "EXTRA!", "HERO SURGEON\nSAVES CREW", shipp, 160)
        news("news_cyr.png", "EXTRA!", "DR. CYR IS\nA HERO", face, 170)
        news("news_boston.png", "EXTRA!", "WHERE IS\nTHE MONEY?", None, 230)
        news("news_back.png", "", "", None, 100)
        news("news_sun.png", "THE SUN", "LIFE ON\nTHE MOON!", moonman, 230)
        doc("contract.png", "BILL OF SALE\none tower", 12, seal=True)
        doc("secret.png", "PERSONAL AND\nMOST SECRET", 14, stamp="TOP SECRET")
        doc("letter.png", "My darling Bill", 16, hand=True, seed=4)
        doc("deed.png", "LAND IN POYAIS\n100 acres", 10, (238, 224, 184), seal=True, seed=6)
        doc("scroll.png", "CONSTANTINVS", 18, (232, 212, 166), seal=True, hand=True, seed=8)
        doc("page.png", "", 26, seed=9)
        book("medbook.png")
        chess("chess.png")
        coupon("coupon.png")
        calendar("cal_aug.png")
        calendar("cal_apr1.png", "APRIL", "1")
    if "tv" in a:
        flat("tv_host.png", "s1", 2.9, (300, 0, 1620, 921), (860, 600))
    if "phone" in a:                                                       # parts of the phone screen: running text and the foot with and without the tick
        im = Image.open(T + "terms.png").convert("RGB")
        w, h = im.size
        k = h / 560
        b = im.crop((int(14 * k), int(84 * k), int(252 * k), int(438 * k)))
        b = b.point(lambda v: int(255 * (v / 255) ** 2.6))                 # darker letters: the screen glows
        b.save(T + "ph_body.png")
        f = im.crop((int(14 * k), int(441 * k), int(252 * k), int(536 * k)))
        f.save(T + "ph_foot1.png")
        d = ImageDraw.Draw(f)
        d.rounded_rectangle((3 * k, 10 * k, 30 * k, 37 * k), 4 * k, fill=(252, 252, 253), outline=(120, 124, 132), width=int(1.6 * k))
        d.rectangle((6 * k, 47 * k, 233 * k, 92 * k), fill=(172, 176, 184))
        from PIL import ImageFont
        import glob
        g = glob.glob(R + "/assets/fonts/*Inter*Bold*") + glob.glob(R + "/assets/fonts/*old*.ttf") + glob.glob("/usr/share/fonts/**/*Bold.ttf", recursive=True)
        fo = ImageFont.truetype(g[0], int(23 * k))
        d.text((119 * k, 70 * k), "AGREE", (250, 250, 250), fo, "mm")
        f.save(T + "ph_foot0.png")
