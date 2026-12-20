"""2D shots: Howells and pizza, San José, Mt. Gox, finale."""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

from d2lib import (CREAM, GOLD, GREEN, H, INK, RED, W, WHITE, back, big_number, bubble, clamp, counter, ease, fade,
                   fmt_money, font, grain, ico_calendar, ico_coin, ico_cross, ico_drawer, ico_drive, ico_gavel,
                   ico_grave, ico_hacker, ico_house, ico_key, ico_lock, ico_password, ico_person, ico_pin, ico_pizza,
                   ico_ship, ico_trash, ico_wave, inout, label, lerp, lower_third, paper_bg, paste, pin_label, pop,
                   prog, shake_xy, sparkle, stamp, text_layer)
from d2_a import _bg


def _card(w, h, col=(250, 244, 230), r=30):
    c = Image.new("RGBA", (w, h))
    ImageDraw.Draw(c).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=col)
    return c


# ------------------------------------------------------------------ howells
def wales(t, T, S):
    img = paper_bg((200, 215, 190), seed=7)
    d = ImageDraw.Draw(img)
    # simple Wales blob
    pts = [(760, 180), (980, 150), (1080, 260), (1010, 380), (1120, 470), (1160, 640), (1060, 820), (880, 900),
           (720, 860), (640, 720), (700, 600), (600, 520), (660, 380)]
    k = ease(prog(t, 0, 0.6))
    cx, cy = 880, 520
    d.polygon([(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts], fill=(120, 170, 110), outline=(60, 100, 60))
    paste(img, ico_pin(110), 1050, 720, pop(t, 0.4))
    label(img, "newport", 1050, 800, 44, INK, fade(t, 0.5), "c", "ExtraBold")
    tj = S["wt"]("James", default=1.0)
    lower_third(img, "james howells", "threw out a hard drive with 8,000 btc", prog(t, tj, 0.5))
    paste(img, ico_drive(160), 1500, 380, pop(t, tj + 0.8), rot=10 * math.sin(t * 3))
    return grain(img, t)


def plan(t, T, S):
    img = _bg(S, "bgpl", tint=(24, 30, 26))
    paste(img, ico_person(260, (230, 190, 120)), 450, 560, pop(t, 0))
    paste(img, ico_house(300), 1470, 520, pop(t, 0.2))
    label(img, "newport city council", 1470, 740, 44, WHITE, fade(t, 0.3), "c", "ExtraBold")
    paste(img, bubble("dig it up — we split the money!", 46), 780, 300, pop(t, 0.5))
    tm = S["wt"]("share", default=1.5)
    k = prog(t, tm, 0.9)
    if k > 0:
        for i in range(6):
            u = clamp(k * 1.3 - i * 0.06)
            x = lerp(520, 1400, ease(u))
            y = lerp(560, 520, u) - 180 * math.sin(math.pi * u)
            paste(img, S.setdefault("c", ico_coin(90)), x, y, 1.0, 1 if u < 1 else 0)
        big_number(img, "10% share", W / 2, 900, 110, GOLD, pop(t, tm + 0.3))
    return grain(img, t)


def cityno(t, T, S):
    img = _bg(S, "bgcn", tint=(30, 22, 22))
    paste(img, ico_house(300), W / 2, 420, 1.0)
    tn = S["wt"]("no", default=0.6)
    stamp(img, "NO", W / 2, 430, t, tn, RED, 220, -10)
    td = S["wt"]("dangerous", default=1.8)
    if t > td - 0.3:
        card = _card(1000, 150, (255, 220, 60))
        dd = ImageDraw.Draw(card)
        dd.text((500, 75), "⚠  ENVIRONMENTAL RISK", font=font(64, "Black"), fill=INK, anchor="mm")
        paste(img, card, W / 2, 860, back(prog(t, td - 0.3, 0.4)))
    return grain(img, t)


def court2(t, T, S):
    img = _bg(S, "bgc2", tint=(40, 30, 24))
    g = S.setdefault("g", ico_gavel(360))
    t25 = S["wt"]("2025", default=2.4)
    paste(img, ico_calendar(260, "", "2025"), 1450, 320, pop(t, t25 - 0.2))
    ts = S["wt"]("throws", default=3.2)
    ang = lerp(40, -10, ease(prog(t, ts - 0.4, 0.4)))
    dx, dy = shake_xy(t, ts, 0.3, 18)
    paste(img, g, 560 + dx, 480 + dy, 1.0, rot=ang)
    card = _card(820, 300)
    dd = ImageDraw.Draw(card)
    dd.text((410, 80), "howells v. newport", font=font(56, "ExtraBold"), fill=INK, anchor="mm")
    dd.text((410, 170), "high court", font=font(40, "SemiBold"), fill=(110, 100, 90), anchor="mm")
    paste(img, card, 1350, 720, back(prog(t, 0.2, 0.4)), rot=-2)
    stamp(img, "CASE DISMISSED", 1350, 760, t, ts + 0.1, RED, 90, -8)
    return grain(img, t)


def buyland(t, T, S):
    img = _bg(S, "bgbl", tint=(26, 30, 22))
    d = ImageDraw.Draw(img)
    d.polygon([(300, 820), (700, 420), (1200, 380), (1650, 820)], fill=(95, 85, 60))
    for i in range(14):
        rnd = random.Random(i)
        paste(img, ico_trash(110), rnd.randint(520, 1450), rnd.randint(560, 790), 1.0)
    sign = _card(560, 240, (245, 245, 240))
    sd = ImageDraw.Draw(sign)
    sd.text((280, 80), "SOLD?", font=font(90, "Anton"), fill=RED, anchor="mm")
    sd.text((280, 180), "to: james howells", font=font(38, "Bold"), fill=INK, anchor="mm")
    paste(img, sign, 960, 260, back(prog(t, 0.3, 0.45)), rot=lerp(-12, 4, ease(prog(t, 0.3, 0.6))))
    label(img, "he even offered to buy the landfill", W / 2, 960, 56, WHITE, fade(t, 0.1), "c", "ExtraBold")
    return grain(img, t)


def pizzabuy(t, T, S):
    img = paper_bg((250, 236, 205), seed=9)
    p = S.setdefault("p", ico_pizza(330))
    tl = S["wt"]("Laszlo", default=0.8)
    lower_third(img, "laszlo hanyecz", "may 22, 2010 · florida", prog(t, tl, 0.5))
    tt = S["wt"]("ten", default=2.0)
    v = counter(t, tt, 1.2, 10000)
    big_number(img, f"{int(v):,} BTC", 520, 360, 140, (220, 140, 20), pop(t, tt))
    label(img, "=", 960, 380, 120, INK, fade(t, tt + 0.4), "c", "Black")
    tp = S["wt"]("pizzas", default=3.2)
    for k in range(2):
        paste(img, p, 1330 + k * 330, 380, pop(t, tp - 0.3 + 0.15 * k), rot=t * 20 * (1 if k else -1))
    return grain(img, t)


def receipt(t, T, S):
    img = _bg(S, "bgrc", tint=(32, 26, 20))
    if "r" not in S:
        r = Image.new("RGBA", (620, 860), (250, 250, 245, 255))
        rd = ImageDraw.Draw(r)
        for x in range(0, 620, 31):
            rd.polygon([(x, 860), (x + 15, 838), (x + 31, 860)], fill=(0, 0, 0, 0))
        rd.text((310, 70), "RECEIPT", font=font(64, "Black"), fill=INK, anchor="mm")
        rd.text((310, 130), "22 / 05 / 2010", font=font(36, "SemiBold"), fill=(110, 110, 110), anchor="mm")
        rows = [("pizza #1", "5,000 btc"), ("pizza #2", "5,000 btc"), ("", ""), ("TOTAL", "10,000 btc")]
        for k, (a, b) in enumerate(rows):
            rd.text((50, 240 + k * 80), a, font=font(44, "Bold"), fill=INK)
            rd.text((570, 240 + k * 80), b, font=font(44, "Bold"), fill=INK, anchor="ra")
        rd.line((50, 540, 570, 540), fill=INK, width=3)
        rd.text((310, 640), "thank you!", font=font(48, "SemiBold"), fill=INK, anchor="mm")
        S["r"] = r
    k = ease(prog(t, 0.1, 1.2))
    r = S["r"].crop((0, 0, 620, max(1, int(860 * k))))
    paste(img, r, 560, 150 + r.height / 2, 1.0)
    tf = S["wt"]("first", default=1.0)
    label(img, "the first real purchase", 1350, 380, 62, WHITE, fade(t, tf), "c", "ExtraBold")
    label(img, "ever made with bitcoin", 1350, 460, 62, GOLD, fade(t, tf + 0.3), "c", "ExtraBold")
    paste(img, ico_coin(160), 1350, 680, pop(t, tf + 0.5), rot=8 * math.sin(t * 4))
    return grain(img, t)


def dinner(t, T, S):
    img = _bg(S, "bgdn", tint=(30, 20, 14))
    d = ImageDraw.Draw(img)
    d.ellipse((560, 520, 1360, 840), fill=(240, 240, 235), outline=(200, 200, 195), width=8)
    p = S.setdefault("p", ico_pizza(420))
    te = S["wt"]("eat", default=T * 0.75)
    pz = p.copy()
    if t > te:  # bites taken
        pd_ = ImageDraw.Draw(pz)
        n = int(clamp(prog(t, te, 1.0)) * 4)
        for k in range(n):
            a = -0.6 + k * 0.5
            pd_.ellipse((210 + 200 * math.cos(a) - 70, 210 + 200 * math.sin(a) - 70, 210 + 200 * math.cos(a) + 70, 210 + 200 * math.sin(a) + 70), fill=(0, 0, 0, 0))
    paste(img, pz, 960, 640, back(prog(t, 0, 0.4)), 1.0)
    v = counter(t, 0.3, 1.6, 1_000_000_000)
    big_number(img, fmt_money(v), W / 2, 220, 150, GOLD, 1.0)
    label(img, "the billion-dollar dinner", W / 2, 360, 56, WHITE, fade(t, 1.0), "c", "ExtraBold")
    if t > te:
        label(img, "at least he got to eat it", W / 2, 990, 50, CREAM, fade(t, te), "c", "Bold")
    return grain(img, t)


# ------------------------------------------------------------------ san josé
def _sea_map(S):
    if "map" not in S:
        img = paper_bg((225, 205, 160), seed=11)
        d = ImageDraw.Draw(img)
        d.rectangle((0, 0, W, H), fill=(110, 160, 190))
        d.polygon([(0, 0), (900, 0), (980, 160), (760, 330), (620, 420), (0, 480)], fill=(205, 185, 140))  # central america
        d.polygon([(700, 1080), (900, 760), (1250, 650), (1650, 700), (1920, 760), (1920, 1080)], fill=(205, 185, 140))  # S america
        img = img.filter(ImageFilter.GaussianBlur(1.2))
        S["map"] = img
    return S["map"].copy()


def galleon(t, T, S):
    img = _sea_map(S)
    d = ImageDraw.Draw(img)
    a, b = (880, 720), (1110, 610)
    paste(img, ico_pin(80), a[0], a[1] - 34, 1.0)
    label(img, "panama", a[0] - 30, a[1] + 40, 40, INK, 1.0, "c", "ExtraBold")
    paste(img, ico_pin(80, GOLD), b[0], b[1] - 34, pop(t, 2))
    label(img, "cartagena", b[0] + 30, b[1] - 110, 40, INK, fade(t, 2), "c", "ExtraBold")
    k = ease(prog(t, 0.6, 4.0))
    x, y = lerp(a[0], 1500, k), lerp(a[1], 380, k)
    for i in range(int(k * 40)):
        u = i / 40
        d.ellipse((lerp(a[0], 1500, u) - 4, lerp(a[1], 380, u) - 4, lerp(a[0], 1500, u) + 4, lerp(a[1], 380, u) + 4), fill=(255, 255, 255))
    paste(img, S.setdefault("sh", ico_ship(170)), x, y - 40 + 6 * math.sin(t * 3), 1.0, rot=4 * math.sin(t * 2))
    big_number(img, "JUNE 1708", 330, 130, 110, INK, pop(t, 0))
    label(img, "san josé — spanish galleon", 330, 230, 40, INK, fade(t, 0.4), "c", "ExtraBold")
    tg = S["wt"]("gold", default=5.0)
    cargo = [("gold", GOLD), ("silver", (210, 214, 222)), ("emeralds", (60, 190, 110))]
    for k2, (nm, col) in enumerate(cargo):
        t0 = (S["wt"](["gold", "silver", "emeralds"][k2], default=tg + k2 * 0.6))
        x0 = 1250 + k2 * 220
        d.ellipse((x0 - 60, 840, x0 + 60, 960), fill=col) if t > t0 else None
        label(img, nm, x0, 1010, 38, INK, fade(t, t0), "c", "ExtraBold")
    tw = S["wt"]("war", default=T * 0.8)
    if t > tw:
        paste(img, bubble("to pay for a war in europe", 44), 1450, 200, pop(t, tw))
    return grain(img, t)


def years(t, T, S):
    img = _bg(S, "bgyr", tint=(10, 26, 40))
    yr = int(counter(t, 0.2, T * 0.8, 2015, 1708, 1))
    big_number(img, str(yr), W / 2, 420, 260, WHITE, 1.0)
    label(img, "300 years. nobody finds it.", W / 2, 700, 64, (170, 210, 235), fade(t, 0.4), "c", "ExtraBold")
    w = S.setdefault("w", ico_wave(260))
    for k in range(7):
        paste(img, w, (k * 300 + t * 160) % (W + 300) - 150, 920, 1.0, 0.5)
    return grain(img, t)


def found(t, T, S):
    img = _bg(S, "bgfd", tint=(14, 30, 40))
    d = ImageDraw.Draw(img)
    # Colombia flag stripes
    fl = Image.new("RGBA", (420, 280))
    fd = ImageDraw.Draw(fl)
    fd.rectangle((0, 0, 420, 140), fill=(252, 209, 22))
    fd.rectangle((0, 140, 420, 210), fill=(0, 56, 147))
    fd.rectangle((0, 210, 420, 280), fill=(206, 17, 38))
    paste(img, fl, 450, 420, back(prog(t, 0.1, 0.4)), rot=3 * math.sin(t * 3))
    big_number(img, "2015", 450, 700, 120, WHITE, pop(t, 0.1))
    tw = S["wt"]("found", default=2.0)
    paste(img, bubble('"we found it!"', 80, GOLD, INK), 1300, 420, pop(t, tw - 0.2))
    label(img, "colombia announces", 1300, 650, 54, WHITE, fade(t, 1.0), "c", "ExtraBold")
    if t > tw:
        for i in range(10):
            a = (t * 0.7 + i / 10) % 1
            sparkle(d, 1300 + 420 * math.cos(i * 2.1), 420 + 220 * math.sin(i * 1.3), 12 + 14 * a, 1 - a)
    return grain(img, t)


def claims(t, T, S):
    img = _bg(S, "bgcl", tint=(24, 24, 32))
    if "flags" not in S:
        fs = []
        f1 = Image.new("RGBA", (300, 200)); d1 = ImageDraw.Draw(f1)
        d1.rectangle((0, 0, 300, 100), fill=(252, 209, 22)); d1.rectangle((0, 100, 300, 150), fill=(0, 56, 147)); d1.rectangle((0, 150, 300, 200), fill=(206, 17, 38))
        f2 = Image.new("RGBA", (300, 200)); d2 = ImageDraw.Draw(f2)
        d2.rectangle((0, 0, 300, 200), fill=(170, 21, 27)); d2.rectangle((0, 50, 300, 150), fill=(241, 191, 0))
        f3 = Image.new("RGBA", (300, 200)); d3 = ImageDraw.Draw(f3)
        for k in range(7):
            d3.rectangle((0, k * 29, 300, k * 29 + 14), fill=(178, 34, 52))
        d3.rectangle((0, 0, 130, 100), fill=(60, 59, 110))
        S["flags"] = [(f1, "colombia", "Colombia"), (f2, "spain", "Spain"), (f3, "u.s. company", "American")]
    paste(img, S.setdefault("sh", ico_ship(300, (130, 90, 40))), W / 2, 330, 1.0, 1.0, rot=3 * math.sin(t * 2))
    big_number(img, "MINE!", W / 2, 120, 90, RED, pop(t, S["wt"]("instantly", default=0.3)))
    for k, (f, nm, w) in enumerate(S["flags"]):
        t0 = S["wt"](w, default=1.5 + k * 1.5)
        x = 420 + k * 540
        dx, dy = shake_xy(t, t0, 0.3, 10, seed=k)
        paste(img, f, x + dx, 720 + dy, back(prog(t, t0 - 0.1, 0.4)), rot=(-6 + 6 * k))
        label(img, nm, x, 890, 52, WHITE, fade(t, t0), "c", "ExtraBold")
        if t > t0:
            d = ImageDraw.Draw(img)
            d.line((x, 600, W / 2, 440), fill=(255, 255, 255), width=3)
    return grain(img, t)


def stuck(t, T, S):
    img = _bg(S, "bgst", tint=(26, 22, 20))
    paste(img, S.setdefault("sh", ico_ship(420, (130, 90, 40))), W / 2, 380, 1.0)
    d = ImageDraw.Draw(img)
    tl = S["wt"]("lost", default=2.5)
    label(img, "the richest shipwreck on earth", W / 2, 120, 64, GOLD, fade(t, 0.1), "c", "ExtraBold")
    if t > tl:
        label(img, "no longer lost.", W / 2, 680, 60, WHITE, fade(t, tl), "c", "ExtraBold")
    ts = S["wt"]("stuck", default=T * 0.7)
    k = ease(prog(t, ts - 0.2, 0.5))
    for i in range(7):  # prison bars close in
        x = W / 2 - 360 + i * 120
        d.rectangle((x - 10, 180, x + 10, 180 + 420 * k), fill=(80, 80, 90))
    if k > 0:
        d.rectangle((W / 2 - 380, 170, W / 2 + 380, 190), fill=(80, 80, 90))
    paste(img, ico_gavel(220), 1500, 500, pop(t, ts), rot=-15)
    stamp(img, "STUCK IN COURT", W / 2, 850, t, ts + 0.2, RED, 120, -5)
    return grain(img, t)


# ------------------------------------------------------------------ mt gox
def tokyo(t, T, S):
    img = _bg(S, "bgtk", tint=(30, 14, 36))
    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(4)
    for i in range(22):  # skyline
        x = i * 90 + rnd.randint(-10, 10)
        h = rnd.randint(200, 560)
        d.rectangle((x, 1000 - h * ease(prog(t, i * 0.03, 0.5)), x + 80, 1000), fill=(20, 14, 34))
        for wy in range(int(1000 - h * ease(prog(t, i * 0.03, 0.5))) + 20, 990, 40):
            if rnd.random() < 0.4:
                d.rectangle((x + 15, wy, x + 30, wy + 14), fill=(255, 210, 120, 200))
    d.ellipse((1450, 120, 1650, 320), fill=(230, 60, 70))
    big_number(img, "FEBRUARY 2014", W / 2, 160, 110, WHITE, pop(t, 0))
    label(img, "tokyo", W / 2, 270, 56, (255, 180, 190), fade(t, 0.4), "c", "ExtraBold")
    tg = S["wt"]("Gox", default=2.5)
    card = _card(900, 220, (250, 250, 250))
    cd = ImageDraw.Draw(card)
    cd.text((450, 85), "MT. GOX", font=font(100, "Anton"), fill=INK, anchor="mm")
    cd.text((450, 175), "#1 bitcoin exchange in the world", font=font(36, "Bold"), fill=(120, 120, 120), anchor="mm")
    paste(img, card, W / 2, 560, back(prog(t, tg - 0.2, 0.4)))
    return grain(img, t)


def cards(t, T, S):
    img = _bg(S, "bgcd", tint=(20, 26, 40))
    if "c" not in S:
        cs = []
        for k, col in enumerate([(200, 60, 50), (60, 110, 200), (60, 160, 90), (230, 200, 80), (120, 80, 160)]):
            c = _card(260, 360, (30, 30, 36), 18)
            cd = ImageDraw.Draw(c)
            cd.rounded_rectangle((14, 14, 246, 346), 14, fill=col)
            cd.rectangle((30, 60, 230, 200), fill=(240, 235, 220))
            cd.ellipse((100, 100, 160, 160), fill=col)
            cd.rectangle((30, 220, 230, 320), fill=(235, 228, 210))
            cs.append(c)
        S["c"] = cs
    for k, c in enumerate(S["c"]):
        ang = (k - 2) * 12
        k2 = back(prog(t, 0.2 + k * 0.1, 0.4))
        paste(img, c, W / 2 + (k - 2) * 150 * k2, 520 + abs(k - 2) * 25, k2, rot=-ang)
    label(img, "it started as a site for trading", W / 2, 130, 56, WHITE, fade(t, 0.2), "c", "ExtraBold")
    tn = S["wt"]("name", default=T * 0.7)
    if t > tn - 0.4:
        d = ImageDraw.Draw(img)
        y = 900
        x0 = W / 2 - 560
        segs = [("M", GOLD), ("agic: ", WHITE), ("T", GOLD), ("he ", WHITE), ("G", GOLD), ("athering ", WHITE), ("O", GOLD), ("nline ", WHITE), ("E", GOLD), ("x", WHITE), ("change", WHITE)]
        f = font(64, "ExtraBold")
        total = sum(d.textlength(s, font=f) for s, _ in segs)
        x = W / 2 - total / 2
        a = fade(t, tn - 0.4)
        for s, col in segs:
            d.text((x, y), s, font=f, fill=tuple(int(c * a) for c in col), anchor="lm")
            x += d.textlength(s, font=f)
        big_number(img, "= MT. GOX", W / 2, 1010, 70, GOLD, pop(t, tn))
    else:
        big_number(img, "MAGIC: THE GATHERING", W / 2, 900, 90, GOLD, pop(t, 0.6))
    return grain(img, t)


def drained(t, T, S):
    img = _bg(S, "bgdd", tint=(30, 12, 16))
    d = ImageDraw.Draw(img)
    # a tank of coins draining away
    bx0, by0, bx1, by1 = 300, 260, 860, 900
    d.rectangle((bx0, by0, bx1, by1), outline=WHITE, width=8)
    tl = 0.3
    lvl = 1 - 0.95 * ease(prog(t, 1.0, T * 0.8))
    d.rectangle((bx0 + 8, by1 - (by1 - by0 - 16) * lvl, bx1 - 8, by1 - 8), fill=(220, 170, 40))
    for i in range(6):  # leaking coins
        u = (t * 1.2 + i / 6) % 1
        if t > 1.0:
            paste(img, S.setdefault("c", ico_coin(50)), 880 + u * 300, by1 - 40 + 200 * u * u, 1.0, 1 - u)
    paste(img, ico_hacker(220), 1350, 820, pop(t, S["wt"]("Hackers", default=3.5)))
    v = counter(t, 0.3, 1.8, 850000)
    big_number(img, f"{int(v):,} BTC", 1350, 300, 120, RED, 1.0)
    label(img, "missing", 1350, 410, 60, WHITE, fade(t, 0.8), "c", "ExtraBold")
    tn = S["wt"]("Nobody", default=T * 0.85)
    if t > tn:
        label(img, "for years. nobody noticed.", 1350, 520, 50, CREAM, fade(t, tn), "c", "Bold")
    return grain(img, t)


def arrest(t, T, S):
    img = _bg(S, "bgar", tint=(18, 20, 30))
    d = ImageDraw.Draw(img, "RGBA")
    ta = S["wt"]("arrested", default=2.0)
    flash = 0.5 + 0.5 * math.sin(t * 14)
    if t > ta:
        d.rectangle((0, 0, W / 2, H), fill=(230, 40, 40, int(40 * flash)))
        d.rectangle((W / 2, 0, W, H), fill=(40, 80, 230, int(40 * (1 - flash))))
    paste(img, ico_person(300, (220, 200, 170)), 520, 480, pop(t, 0.2))
    label(img, "the ceo", 520, 700, 50, WHITE, fade(t, 0.4), "c", "ExtraBold")
    stamp(img, "ARRESTED", 520, 330, t, ta, RED, 110, -8)
    tw = S["wt"]("wait", default=T * 0.6)
    yr = int(counter(t, tw, 1.6, 2024, 2014, 1))
    paste(img, ico_calendar(260, "", str(yr if t > tw else 2014)), 1400, 420, pop(t, tw - 0.3))
    if t > tw:
        big_number(img, "10 YEARS", 1400, 700, 110, GOLD, pop(t, tw + 0.3))
        label(img, "to get part of their money back", 1400, 800, 42, WHITE, fade(t, tw + 0.5))
    return grain(img, t)


def gox107(t, T, S):
    img = _bg(S, "bg107", tint=(30, 24, 10))
    label(img, "850,000 BTC at the peak", W / 2, 260, 64, WHITE, fade(t, 0.2), "c", "ExtraBold")
    tb = S["wt"]("hundred", n=2, default=T * 0.55)
    v = counter(t, max(0.5, tb - 1.0), 1.8, 107_000_000_000)
    big_number(img, fmt_money(v), W / 2, 540, 180, GOLD, 1.0)
    d = ImageDraw.Draw(img)
    for i in range(14):
        a = (t * 0.6 + i / 14) % 1
        sparkle(d, W / 2 + 820 * math.cos(i * 2.4), 540 + 260 * math.sin(i * 1.7), 10 + 14 * a, (1 - a) * fade(t, 1.0))
    return grain(img, t)


# ------------------------------------------------------------------ finale
def coingrid(t, T, S):
    img = _bg(S, "bgcg", tint=(20, 20, 28))
    if "c" not in S:
        S["c"] = ico_coin(46)
        S["g"] = ico_coin(46, grey=True)
    cols, rows = 30, 14
    tl = S["wt"]("lost", default=T * 0.6)
    n_lost = int(clamp(prog(t, tl - 0.3, 1.2)) * cols * rows * 0.18)
    rnd = random.Random(5)
    order = list(range(cols * rows))
    rnd.shuffle(order)
    lost = set(order[:n_lost])
    for k in range(cols * rows):
        x, y = 150 + (k % cols) * 56, 230 + (k // cols) * 56
        if prog(t, (k % cols) * 0.02, 0.2) <= 0:
            continue
        paste(img, S["g"] if k in lost else S["c"], x, y, 1.0, 0.35 if k in lost else 1.0)
    label(img, "3 — 4 million bitcoin", W / 2, 110, 70, GOLD, fade(t, 0.3), "c", "ExtraBold")
    if t > tl:
        stamp(img, "LOST FOREVER", W / 2, 1030, t, tl, RED, 64, -2)
    return grain(img, t)


def reasons(t, T, S):
    img = _bg(S, "bgrs", tint=(24, 22, 30))
    items = [(ico_password(220), "passwords", "Forgotten"), (ico_grave(220), "owners who died", "died"),
             (ico_drawer(220), "drawers", "drawers"), (ico_trash(220), "landfills", "landfills"), (ico_wave(220), "the sea floor", "sea")]
    if "it" not in S:
        S["it"] = items
    for k, (ic, txt, w) in enumerate(S["it"]):
        t0 = S["wt"](w, default=0.2 + k * 1.2)
        x = 240 + k * 360
        c = _card(320, 420, (245, 238, 222), 26)
        c.alpha_composite(ic, (50, 50))
        ImageDraw.Draw(c).text((160, 340), txt, font=font(34, "ExtraBold"), fill=INK, anchor="mm")
        paste(img, c, x, 540 + 14 * math.sin(t * 2 + k), back(prog(t, t0 - 0.15, 0.4)), rot=(-3 + 1.5 * k))
    return grain(img, t)


def onein6(t, T, S):
    img = _bg(S, "bg16", tint=(20, 20, 28))
    c, g = S.setdefault("c", ico_coin(220)), S.setdefault("g", ico_coin(220, grey=True))
    for k in range(6):
        x = 260 + k * 280
        lost = k == 5 and t > 1.2
        paste(img, g if lost else c, x, 480, pop(t, 0.1 + k * 0.1), 0.5 if lost else 1.0)
        if lost:
            paste(img, ico_cross(220), x, 480, pop(t, 1.2))
    big_number(img, "1 IN 6", W / 2, 820, 170, RED, pop(t, 1.3))
    label(img, "of all bitcoin that will ever exist", W / 2, 960, 50, WHITE, fade(t, 1.6), "c", "Bold")
    return grain(img, t)


def glass(t, T, S):
    img = _bg(S, "bggl", tint=(14, 22, 34))
    d = ImageDraw.Draw(img, "RGBA")
    if "rows" not in S:
        rnd = random.Random(8)
        S["rows"] = ["1" + "".join(rnd.choice("abcdefghijkmnpqrstuvwxyz123456789ABCDEFGHJKLMNPQRSTUVWXYZ") for _ in range(26)) for _ in range(30)]
        S["amt"] = [f"{rnd.randint(1, 80000):,}.{rnd.randint(0, 99):02d} btc" for _ in range(30)]
    off = (t * 70) % 60
    f = font(34, "SemiBold")
    for k in range(18):
        y = 120 + k * 60 - off
        d.text((360, y), S["rows"][k % 30], font=f, fill=(140, 190, 230, 160))
        d.text((1560, y), S["amt"][k % 30], font=f, fill=(240, 200, 90, 180), anchor="ra")
    # glass pane
    tv = S["wt"]("see", default=1.5)
    k = ease(prog(t, tv - 0.3, 0.6))
    if k > 0:
        d.rectangle((300, 80, 1620, 1000), fill=(200, 230, 255, int(40 * k)), outline=(220, 240, 255, int(200 * k)), width=6)
        d.line((380, 160, 560, 80), fill=(255, 255, 255, int(120 * k)), width=8)
        d.line((420, 220, 640, 100), fill=(255, 255, 255, int(70 * k)), width=5)
    tvis = S["wt"]("Visible", default=T * 0.6)
    tt = S["wt"]("Touchable", default=T * 0.8)
    plate = _card(1100, 260, (10, 14, 22, ))
    if t > tvis - 0.2:
        paste(img, plate, W / 2, 540, fade(t, tvis - 0.2) * 0.9)
        label(img, "visible to everyone.", W / 2, 490, 70, WHITE, fade(t, tvis), "c", "ExtraBold")
    if t > tt:
        label(img, "touchable by no one.", W / 2, 590, 70, RED, fade(t, tt), "c", "ExtraBold")
        paste(img, ico_lock(110, RED), 1560, 540, pop(t, tt + 0.2))
    return grain(img, t)


def later(t, T, S):
    img = paper_bg((245, 238, 220), seed=12)
    d = ImageDraw.Draw(img)
    tq = S["wt"]("I'll", default=1.8)
    txt = '"I\'ll sort it out later."'
    tq = min(tq, 1.4)
    n = int(clamp(prog(t, tq, 1.0)) * len(txt))
    f = font(96, "ExtraBold")
    w = d.textlength(txt, font=f)
    d.text((W / 2 - w / 2, 480), txt[:n], font=f, fill=INK, anchor="lm")
    if n < len(txt) and int(t * 3) % 2 == 0 and t > tq:
        d.rectangle((W / 2 - w / 2 + d.textlength(txt[:n], font=f) + 6, 430, W / 2 - w / 2 + d.textlength(txt[:n], font=f) + 14, 530), fill=INK)
    label(img, "it was lost to a thought we all have", W / 2, 300, 54, (120, 100, 80), fade(t, 0.2), "c", "Bold")
    if n == len(txt):
        k = ease(prog(t, tq + 1.1, 0.5))
        d.line((W / 2 + w / 2 - 260, 560, W / 2 + w / 2 - 260 + 230 * k, 560), fill=RED, width=10)
    return grain(img, t)


def three(t, T, S):
    img = _bg(S, "bg3", tint=(24, 24, 30))
    items = [(ico_drive(220), "the backup", "backup"), (ico_password(220), "the password", "password"), (ico_drawer(220), "the drive in the drawer", "drawer")]
    for k, (ic, txt, w) in enumerate(items):
        t0 = S["wt"](w, default=0.2 + k * 1.2)
        x = 400 + k * 560
        paste(img, ic, x, 480, pop(t, t0 - 0.2))
        label(img, txt, x, 700, 48, WHITE if k < 2 else GOLD, fade(t, t0), "c", "ExtraBold")
    return grain(img, t)


def notgold(t, T, S):
    img = _bg(S, "bgng", tint=(12, 12, 16))
    tg, tb = S["wt"]("gold", default=2.2), S["wt"]("bitcoin", default=3.0)
    label(img, "the most expensive thing you can lose", W / 2, 260, 64, WHITE, fade(t, 0.1), "c", "ExtraBold")
    label(img, "isn't", W / 2, 360, 56, (180, 180, 190), fade(t, 1.6), "c", "Bold")
    d = ImageDraw.Draw(img)
    for k, (txt, t0, col) in enumerate([("GOLD", tg, GOLD), ("BITCOIN", tb, (247, 147, 26))]):
        x = W / 2 - 330 + k * 660
        big_number(img, txt, x, 600, 160, col, pop(t, t0 - 0.1))
        if t > t0 + 0.3:
            kk = ease(prog(t, t0 + 0.3, 0.3))
            d.line((x - 220, 640, x - 220 + 440 * kk, 560), fill=RED, width=16)
    return grain(img, t)


SHOTS = {"wales": wales, "plan": plan, "cityno": cityno, "court2": court2, "buyland": buyland, "pizzabuy": pizzabuy,
         "receipt": receipt, "dinner": dinner, "galleon": galleon, "years": years, "found": found, "claims": claims,
         "stuck": stuck, "tokyo": tokyo, "cards": cards, "drained": drained, "arrest": arrest, "gox107": gox107,
         "coingrid": coingrid, "reasons": reasons, "onein6": onein6, "glass": glass, "later": later, "three": three,
         "notgold": notgold}
