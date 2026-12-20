"""2D shots: hook, Fabergé egg, Tybee bomb."""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

from d2lib import (BLUE, CREAM, GOLD, GREEN, GREY, H, INK, RED, W, WHITE, back, big_number, bubble, clamp, counter,
                   dark_bg, ease, fade, fmt_money, font, framed_photo, grain, ico_bomb, ico_calendar, ico_coin,
                   ico_cross, ico_drive, ico_egg, ico_fire, ico_house, ico_key, ico_password, ico_person, ico_phone,
                   inout, ken_burns, label, lerp, load_photo, lower_third, paper_bg, paste, pin_label, pop, prog,
                   shake_xy, sparkle, stamp, text_layer)


def _bg(S, key="bg", tint=(34, 28, 46)):
    if key not in S:
        S[key] = dark_bg(tint)
    return S[key].copy()


# ------------------------------------------------------------------ hook
def btc8000(t, T, S):
    img = _bg(S)
    if "drv" not in S:
        S["drv"] = ico_drive(360)
        S["coin"] = ico_coin(90)
        rnd = random.Random(2)
        S["coins"] = [(rnd.uniform(-1, 1), rnd.uniform(0.6, 1.4), rnd.uniform(0, 0.5)) for _ in range(40)]
    dx, dy = shake_xy(t, 0.15, 0.3, 10)
    paste(img, S["drv"], W / 2 + dx, 470 + dy, back(prog(t, 0, 0.4)))
    for vx, vy, d in S["coins"]:
        k = prog(t, 0.2 + d, 1.4)
        if k <= 0:
            continue
        x = W / 2 + vx * 700 * k
        y = 470 - vy * 900 * k + 1200 * k * k
        paste(img, S["coin"], x, y, 1.0, 1.0 - k * 0.3, rot=k * 400 * vx)
    v = counter(t, 0.3, T - 0.8, 8000)
    big_number(img, f"{int(v):,} BTC", W / 2, 860, 150, GOLD, back(prog(t, 0.3, 0.4)))
    return grain(img, t)


def pricechart(t, T, S):
    img = _bg(S, tint=(20, 26, 40))
    d = ImageDraw.Draw(img)
    x0, x1, y0, y1 = 220, 1700, 880, 200
    for k in range(6):
        y = lerp(y0, y1, k / 5)
        d.line((x0, y, x1, y), fill=(60, 66, 84), width=2)
    years = list(range(2013, 2026))
    for i, yr in enumerate(years):
        if i % 2 == 0:
            label(img, str(yr), lerp(x0, x1, i / 12), y0 + 50, 30, (160, 165, 180))
    # log-ish price path: 2013 ~ $100 -> 2025 peak $126k
    pts = [(0, 0.02), (1, 0.08), (2, 0.05), (3, 0.06), (4, 0.25), (5, 0.18), (6, 0.15), (7, 0.2), (8, 0.62), (9, 0.33),
           (10, 0.45), (11, 0.72), (12, 1.0)]
    k = inout(prog(t, 0.2, T * 0.75))
    n = k * 12
    poly = []
    for i in range(len(pts) - 1):
        if i > n:
            break
        a, b = pts[i], pts[i + 1]
        for s in range(11):
            u = s / 10
            if i + u > n:
                break
            poly.append((lerp(x0, x1, (a[0] + (b[0] - a[0]) * u) / 12), lerp(y0, y1, a[1] + (b[1] - a[1]) * u)))
    if len(poly) > 1:
        d.line(poly, fill=GREEN, width=10, joint="curve")
        ex, ey = poly[-1]
        d.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=WHITE)
    a = fade(t, 0.1) * (1 - fade(t, S["wt"]("few", default=1.8)))
    label(img, "2013: nobody cared", 420, 760, 46, (200, 200, 210), a)
    if k > 0.98:
        e = back(prog(t, 0.2 + T * 0.75, 0.4))
        paste(img, text_layer("PEAK: $126,000", 60, "ExtraBold", GOLD), x1 - 120, y1 - 70, e)
        paste(img, text_layer("8,000 BTC = $1,000,000,000", 70, "Anton", WHITE), 720, 120, e)
    return grain(img, t)


def notclose(t, T, S):
    img = _bg(S, tint=(18, 18, 26))
    d = ImageDraw.Draw(img)
    pan = inout(prog(t, 0.3, T - 0.6)) * 1400
    for i in range(12):
        h = 120 * (1.45 ** i)
        x = 300 + i * 130
        top = 1000 - h + pan
        col = GREEN if i else GOLD
        d.rectangle((x, max(-10, top), x + 110, 1000 + pan), fill=col)
    paste(img, ico_drive(100), 355, 1000 - 120 + pan - 70, 1.0)
    paste(img, text_layer("$1B", 46, "Anton", WHITE), 355, 1000 - 120 + pan - 150, 1.0)
    q = text_layer("?", 260, "Anton", WHITE)
    paste(img, q, 1500, 300, pop(t, T * 0.55))
    paste(img, text_layer("not even close", 72, "ExtraBold", WHITE), W / 2, 140, fade(t, 0.2))
    return grain(img, t)


def lostthings(t, T, S):
    img = _bg(S, tint=(30, 30, 44))
    wt = S["wt"]
    if "icons" not in S:
        S["icons"] = [("keys", ico_key(260), wt("Keys", default=1.0)), ("phones", ico_phone(260), wt("Phones", default=1.8)),
                      ("passwords", ico_password(200), wt("Passwords", default=2.6)), ("entire rooms", ico_house(260), wt("rooms", default=3.6)),
                      ("a nuclear bomb", ico_bomb(180), wt("nuclear", default=5.0))]
    xs = [W * 0.14, W * 0.32, W * 0.5, W * 0.68, W * 0.86]
    for (nm, ic, t0), x in zip(S["icons"], xs):
        if t0 is None:
            continue
        s = pop(t, t0 - 0.05)
        y = 470 + 12 * math.sin(t * 2 + x)
        paste(img, ic, x, y, s)
        paste(img, text_layer(nm, 40, "Bold", GOLD if nm == "a nuclear bomb" else WHITE), x, 680, s)
        if nm == "a nuclear bomb" and t > t0:
            dx, dy = shake_xy(t, t0, 0.4, 14)
            img = img.transform(img.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))
    paste(img, text_layer("we lose things all the time", 66, "ExtraBold", WHITE), W / 2, 190, fade(t, 0.1))
    return grain(img, t)


# ------------------------------------------------------------------ egg
def pricetag(t, T, S):
    img = _bg(S, tint=(40, 30, 24))
    d = ImageDraw.Draw(img)
    # swinging price tag
    sw = 14 * math.sin(t * 3.2) * math.exp(-t * 0.6)
    tag = Image.new("RGBA", (520, 260))
    td = ImageDraw.Draw(tag)
    td.rounded_rectangle((20, 20, 500, 240), 40, fill=(250, 245, 230), outline=(120, 90, 50), width=6)
    td.ellipse((50, 115, 80, 145), fill=(40, 30, 24))
    td.text((290, 130), "$14,000", font=font(110, "Anton"), fill=INK, anchor="mm")
    paste(img, tag, 640, 420, back(prog(t, 0, 0.4)), rot=sw)
    d.line((640 - 200, 40, 640 - 200 + 10 * sw, 300), fill=(200, 190, 170), width=4)
    # crucible: the egg dangles over a melting pot
    tm = S["wt"]("melt", default=2.5)
    pot = Image.new("RGBA", (360, 300))
    pd_ = ImageDraw.Draw(pot)
    pd_.polygon([(20, 60), (340, 60), (290, 290), (70, 290)], fill=(70, 70, 76))
    pd_.ellipse((20, 30, 340, 95), fill=(255, 150, 40))
    paste(img, pot, 1350, 700, pop(t, tm - 0.4))
    paste(img, ico_fire(220), 1350, 900, pop(t, tm - 0.3), alpha=0.95)
    ey = lerp(250, 520, ease(prog(t, tm, 1.2)))
    paste(img, ico_egg(180), 1350, ey, pop(t, tm - 0.2))
    paste(img, text_layer("melt it down?", 56, "ExtraBold", GOLD), 1350, 380, fade(t, tm))
    return grain(img, t)


def search(t, T, S):
    img = _bg(S, tint=(230, 232, 238))
    img = Image.new("RGB", (W, H), (240, 242, 246))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((260, 120, 1660, 960), 30, fill=WHITE, outline=(210, 212, 220), width=3)
    d.rectangle((260, 120, 1660, 190), fill=(225, 228, 236))
    for k, c in enumerate(((240, 90, 80), (245, 190, 60), (80, 200, 110))):
        d.ellipse((300 + k * 40, 142, 324 + k * 40, 166), fill=c)
    d.rounded_rectangle((420, 300, 1500, 400), 50, fill=WHITE, outline=(190, 195, 205), width=4)
    q = "vacheron constantin egg"
    n = int(len(q) * prog(t, 0.3, 1.6))
    d.text((480, 350), q[:n] + ("|" if int(t * 3) % 2 else ""), font=font(48, "Medium"), fill=INK, anchor="lm")
    d.ellipse((1420, 322, 1470, 372), outline=(120, 125, 135), width=6)
    tr = 2.2
    if t > tr:
        for k, (title, sub) in enumerate((("Lost Fabergé egg: Third Imperial Easter Egg", "missing since the 1920s"),
                                         ("Imperial Easter Eggs — the tsar's treasures", "worth millions"))):
            a = fade(t, tr + 0.25 * k)
            y = 500 + k * 170
            d.text((440, y), title, font=font(46, "Bold"), fill=(26, 70, 200) if a > 0.5 else (240, 242, 246), anchor="lm")
            d.text((440, y + 55), sub, font=font(34, "Regular"), fill=(90, 95, 105) if a > 0.5 else (240, 242, 246), anchor="lm")
    return img


def _romanov_fallback():
    im = paper_bg((70, 58, 44))
    d = ImageDraw.Draw(im)
    for k in range(7):  # sepia family silhouettes
        x = 420 + k * 180
        h = 300 + (k % 3) * 60
        d.ellipse((x - 50, 700 - h - 100, x + 50, 700 - h), fill=(40, 32, 24))
        d.rounded_rectangle((x - 75, 700 - h, x + 75, 900), 40, fill=(40, 32, 24))
    return im


def romanovs(t, T, S):
    if "ph" not in S:
        p = load_photo("Russian_Imperial_Family_1913.jpg")
        S["ph"] = p
        S["fb"] = None if p else _romanov_fallback()
        S["egg"] = ico_egg(150)
    if S["ph"] is not None:
        img = ken_burns(S["ph"], t, T, 1.05, 1.2, (0.5, 0.45), (0.5, 0.4))
        img = Image.blend(img, Image.new("RGB", (W, H), (40, 28, 16)), 0.25)
    else:
        img = S["fb"].copy()
    paste(img, text_layer("the romanovs", 64, "ExtraBold"), 360, 140, fade(t, 0.3))
    yr = int(counter(t, 0.4, T * 0.5, 1916, 1885, 1))
    big_number(img, str(yr), 1620, 150, 120, GOLD, pop(t, 0.3))
    # eggs appear in a row along the bottom: one per Easter
    n = int(clamp(prog(t, 0.6, T * 0.6)) * 12)
    for k in range(n):
        paste(img, S["egg"], 160 + k * 145, 940, 0.75)
    tg = S["wt"]("Gold", default=None)
    if tg is not None:
        for k, w_ in enumerate(("gold", "diamonds", "tiny surprises")):
            label(img, w_, 1500, 360 + k * 90, 50, GOLD, fade(t, tg + 0.45 * k), "c", "ExtraBold")
    return grain(img, t)


def revolution(t, T, S):
    img = _bg(S, "bgr", tint=(70, 16, 16))
    big_number(img, "1917", W / 2, 170, 170, WHITE, pop(t, 0.0))
    if "egg" not in S:
        S["egg"] = ico_egg(150)
        S["out"] = ico_egg(150, outline=True)
        S["tag"] = text_layer("SOLD", 34, "Anton", GOLD)
    ts = S["wt"]("sold", default=2.0)
    tv = S["wt"]("vanished", default=4.0)
    for k in range(10):
        x, y = 290 + (k % 5) * 335, 500 + (k // 5) * 260
        if k in (2, 7, 9) and t > tv:
            a = 1 - fade(t, tv + 0.15 * (k % 3), 0.4)
            paste(img, S["egg"], x, y, 1.0, a)
            paste(img, S["out"], x, y, 1.0, 1 - a)
            paste(img, text_layer("?", 60, "Anton", WHITE), x, y, 1 - a)
        elif k in (0, 4, 5, 8) and t > ts:
            k2 = prog(t, ts + 0.2 * (k % 4), 0.8)
            paste(img, S["egg"], x + 600 * ease(k2) * (1 if k % 2 else -1), y - 200 * ease(k2), 1.0, 1 - k2)
            paste(img, S["tag"], x, y - 100, pop(t, ts + 0.2 * (k % 4)), 1 - k2)
        else:
            paste(img, S["egg"], x, y, 1.0)
    return grain(img, t)


def egg33m(t, T, S):
    img = _bg(S, "bg3", tint=(16, 14, 22))
    d = ImageDraw.Draw(img, "RGBA")
    for k in range(10):  # spotlight cone
        a = 22 - k * 2
        d.polygon([(W / 2 - 60 - k * 30, 0), (W / 2 + 60 + k * 30, 0), (W / 2 + 330 - k * 10, 820), (W / 2 - 330 + k * 10, 820)], fill=(255, 240, 200, a))
    img = img.filter(ImageFilter.GaussianBlur(1)) if t < 0 else img
    if "egg" not in S:
        S["egg"] = ico_egg(380)
    paste(img, S["egg"], W / 2, 520 + 10 * math.sin(t * 2), back(prog(t, 0, 0.4)))
    for k in range(8):
        a = (t * 0.7 + k / 8) % 1
        sparkle(ImageDraw.Draw(img, "RGBA"), W / 2 + 260 * math.cos(k * 0.8 + t), 520 + 200 * math.sin(k * 1.3 + t), 16 + 10 * a, 1 - a)
    te = S["wt"]("Estimated", default=3.0)
    if t < te:
        yrs = int(counter(t, 0.3, te - 0.5, 2012, 1922, 1))
        label(img, f"missing: 1922 → {yrs}", W / 2, 920, 60, WHITE, fade(t, 0.2), "c", "ExtraBold")
    else:
        v = counter(t, te + 0.3, 1.4, 33_000_000)
        big_number(img, fmt_money(v), W / 2, 920, 150, GOLD, pop(t, te))
    return grain(img, t)


def egggrid(t, T, S):
    img = _bg(S, "bg4", tint=(26, 22, 34))
    if "egg" not in S:
        S["egg"] = ico_egg(110)
        S["out"] = ico_egg(110, outline=True)
    tm = S["wt"]("six", default=2.0)
    missing = {3, 11, 19, 27, 36, 44}
    for k in range(50):
        x, y = 240 + (k % 10) * 160, 300 + (k // 10) * 140
        s = pop(t, 0.02 * k, 0.25)
        if k in missing and t > tm:
            a = fade(t, tm + 0.1 * sorted(missing).index(k), 0.25)
            paste(img, S["egg"], x, y, s, 1 - a)
            paste(img, S["out"], x, y, s, a)
            if a > 0.5:
                ImageDraw.Draw(img).ellipse((x - 66, y - 66, x + 66, y + 66), outline=RED, width=6)
        else:
            paste(img, S["egg"], x, y, s)
    label(img, "50 imperial eggs", W / 2, 150, 64, WHITE, fade(t, 0.2), "c", "ExtraBold")
    if t > tm:
        label(img, "6 still missing", W / 2, 1010, 64, RED, fade(t, tm + 0.4), "c", "ExtraBold")
    return grain(img, t)


# ------------------------------------------------------------------ bomb
def notdollars(t, T, S):
    img = _bg(S, "bgn", tint=(20, 24, 40))
    big_number(img, "$", W / 2, 460, 420, GREEN, back(prog(t, 0, 0.4)))
    paste(img, ico_cross(420), W / 2, 460, pop(t, 0.7))
    label(img, "not measured in dollars", W / 2, 860, 64, WHITE, fade(t, 0.5), "c", "ExtraBold")
    return grain(img, t)


def _b47_fallback():
    img = dark_bg((14, 20, 44))
    d = ImageDraw.Draw(img)
    rnd = random.Random(3)
    for _ in range(200):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.7)
        d.ellipse((x, y, x + 3, y + 3), fill=(230, 230, 255))
    return img


def b47photo(t, T, S):
    if "ph" not in S:
        S["ph"] = load_photo("Strategic_Air_Command_B-47_Stratojets_-_020903-o-9999r-001.jpg")
        S["fb"] = None if S["ph"] else _b47_fallback()
        S["jet"] = ico_bomb(200)
    if S["ph"] is not None:
        img = ken_burns(S["ph"], t, T, 1.05, 1.22)
        img = Image.blend(img, Image.new("RGB", (W, H), (10, 15, 35)), 0.2)
    else:
        img = S["fb"].copy()
        x = lerp(-300, W + 300, t / T)
        jet = Image.new("RGBA", (500, 300))
        jd = ImageDraw.Draw(jet)
        jd.rounded_rectangle((40, 130, 460, 170), 20, fill=(170, 175, 185))
        jd.polygon([(200, 150), (300, 150), (150, 20), (120, 20)], fill=(150, 155, 165))
        jd.polygon([(200, 150), (300, 150), (150, 280), (120, 280)], fill=(150, 155, 165))
        jd.polygon([(60, 140), (90, 140), (40, 70)], fill=(150, 155, 165))
        paste(img, jet, x, 420)
    label(img, "february 1958", 300, 120, 60, WHITE, fade(t, 0.2), "l", "ExtraBold")
    pin_label(img, "b-47 bomber", 980, 470, 1300, 300, prog(t, 0.8, 1.0))
    pin_label(img, "night training flight over georgia, usa", 1100, 760, 1000, 900, prog(t, 2.0, 1.0), size=40)
    return grain(img, t)


def hbomb(t, T, S):
    img = Image.new("RGB", (W, H), (18, 50, 110))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill=(40, 80, 150), width=1)
    for y in range(0, H, 60):
        d.line((0, y, W, y), fill=(40, 80, 150), width=1)
    bomb = S.setdefault("b", ico_bomb(500))
    paste(img, bomb, W / 2, 480, back(prog(t, 0, 0.4)))
    d.line((520, 650, 1400, 650), fill=WHITE, width=3)
    label(img, "mark 15 hydrogen bomb", W / 2, 720, 54, WHITE, fade(t, 0.4), "c", "ExtraBold")
    label(img, "3.4 m long", 1500, 480, 40, (200, 220, 255), fade(t, 0.8))
    tw = S["wt"]("crash", default=1.5)
    if t > tw:
        stripes = Image.new("RGBA", (W, 120))
        sd = ImageDraw.Draw(stripes)
        for x in range(-200, W + 200, 80):
            sd.polygon([(x, 0), (x + 40, 0), (x - 40, 120), (x - 80, 120)], fill=(250, 200, 30, 255))
        paste(img, stripes, W / 2 - (t * 120) % 80, 1010, 1.0, fade(t, tw))
        label(img, "don't crash with it on board", W / 2, 880, 64, (250, 200, 30), fade(t, tw), "c", "ExtraBold")
    return grain(img, t)


def bombsink(t, T, S):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):  # sea gradient with mud at the bottom
        k = y / H
        d.line((0, y, W, y), fill=(int(40 - 30 * k), int(110 - 80 * k), int(160 - 110 * k)))
    d.polygon([(0, 900), (400, 870), (900, 910), (1400, 880), (W, 900), (W, H), (0, H)], fill=(70, 55, 40))
    b = S.setdefault("b", ico_bomb(240).rotate(-80, expand=True))
    y = lerp(-150, 900, ease(prog(t, 0.0, T * 0.7)))
    paste(img, b, W / 2 + 40 * math.sin(t * 2), y)
    rnd = random.Random(int(t * 4))
    for k in range(12):
        bx = W / 2 + rnd.uniform(-80, 80)
        by = y - 200 - ((t * 300 + k * 90) % 600)
        d.ellipse((bx - 8, by - 8, bx + 8, by + 8), outline=(200, 230, 255), width=3)
    if t > T * 0.7:
        d.polygon([(W / 2 - 200, 900), (W / 2 + 200, 900), (W / 2 + 120, 870), (W / 2 - 120, 870)], fill=(70, 55, 40))
    big_number(img, "7,600 lbs", W / 2 + 480, 300, 140, WHITE, pop(t, 0.2))
    label(img, "(3,450 kg)", W / 2 + 480, 420, 46, (200, 220, 240), fade(t, 0.5))
    return grain(img, t)


def lostdoc(t, T, S):
    img = _bg(S, "bgd", tint=(30, 28, 26))
    paper = Image.new("RGBA", (1000, 900), (246, 240, 225, 255))
    pd_ = ImageDraw.Draw(paper)
    lines = ["U.S. AIR FORCE", "", "SUBJECT: MARK 15 WEAPON", "LOCATION: WASSAW SOUND,", "NEAR TYBEE ISLAND, GA", "",
             "SEARCH ENDED:", "APRIL 16, 1958", "", "STATUS:"]
    ft = font(46, "Bold")
    n = prog(t, 0.2, T * 0.55) * len(lines)
    for k, ln in enumerate(lines):
        if k < n:
            pd_.text((80, 70 + k * 72), ln, font=ft, fill=(40, 40, 50))
    paste(img, paper, W / 2, H / 2 + 20, back(prog(t, 0, 0.4)), rot=-2)
    tl_ = S["wt"]("irretrievably", default=T * 0.6)
    stamp(img, "IRRETRIEVABLY LOST", W / 2 + 80, 840, t, tl_, RED, 92, -8)
    return grain(img, t)


def sonar(t, T, S):
    img = Image.new("RGB", (W, H), (4, 20, 12))
    d = ImageDraw.Draw(img)
    cx, cy, r = W / 2, H / 2 + 20, 440
    for k in range(1, 5):
        d.ellipse((cx - r * k / 4, cy - r * k / 4, cx + r * k / 4, cy + r * k / 4), outline=(30, 120, 60), width=3)
    d.line((cx - r, cy, cx + r, cy), fill=(30, 120, 60), width=2)
    d.line((cx, cy - r, cx, cy + r), fill=(30, 120, 60), width=2)
    a = t * 3.2
    for k in range(30):
        aa = a - k * 0.02
        d.line((cx, cy, cx + r * math.cos(aa), cy + r * math.sin(aa)), fill=(40, int(220 - 6 * k), 90), width=6)
    rnd = random.Random(4)
    for k in range(7):
        ang, rr = rnd.uniform(0, math.tau), rnd.uniform(80, r - 20)
        lit = ((a - ang) % math.tau) < 1.2
        if lit:
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(120, 255, 150))
    yr = int(counter(t, 0.2, T - 0.5, 2004, 1958, 1))
    big_number(img, str(yr), 300, 160, 110, (120, 255, 150), 1.0)
    label(img, "search after search...", W - 380, 160, 48, (150, 255, 180), fade(t, 0.3), "c", "ExtraBold")
    label(img, "nothing", W - 380, 940, 70, (150, 255, 180), fade(t, T * 0.6), "c", "Anton")
    return img


SHOTS = {"btc8000": btc8000, "pricechart": pricechart, "notclose": notclose, "lostthings": lostthings,
         "pricetag": pricetag, "search": search, "romanovs": romanovs, "revolution": revolution, "egg33m": egg33m,
         "egggrid": egggrid, "notdollars": notdollars, "b47photo": b47photo, "hbomb": hbomb, "bombsink": bombsink,
         "lostdoc": lostdoc, "sonar": sonar}
