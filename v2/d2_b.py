"""2D shots: QuadrigaCX, the Amber Room, Stefan Thomas."""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

from d2lib import (BLUE, CREAM, GOLD, GREEN, GREY, H, INK, RED, W, WHITE, back, big_number, bubble, clamp, counter,
                   dark_bg, ease, fade, fmt_money, font, framed_photo, grain, ico_calendar, ico_coin, ico_cross,
                   ico_fire, ico_gavel, ico_hacker, ico_lock, ico_person, ico_pick, ico_pin, ico_ship, inout, ken_burns,
                   label, lerp, load_photo, paper_bg, paste, pin_label, pop, prog, shake_xy, sparkle, stamp, text_layer)
from d2_a import _bg


# ------------------------------------------------------------------ quadriga
def india(t, T, S):
    img = _bg(S, "bgi", tint=(18, 30, 52))
    d = ImageDraw.Draw(img)
    a, b = (420, 430), (1500, 650)
    k = ease(prog(t, 0.3, T * 0.6))
    pts = []
    for i in range(41):
        u = i / 40 * k
        pts.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u) - 260 * math.sin(math.pi * u)))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[i + 1]), fill=WHITE, width=6)
    paste(img, ico_pin(110), a[0], a[1] - 50, pop(t, 0))
    paste(img, ico_pin(110, GOLD), b[0], b[1] - 50, pop(t, 0.3 + T * 0.6))
    label(img, "canada", a[0], a[1] + 60, 50, WHITE, fade(t, 0.1), "c", "ExtraBold")
    label(img, "india", b[0], b[1] + 60, 50, WHITE, fade(t, T * 0.6), "c", "ExtraBold")
    if len(pts) > 1:
        x, y = pts[-1]
        plane = text_layer("✈", 90, "Bold") if False else None
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=GOLD)
    label(img, "december 2018", W / 2, 140, 64, WHITE, fade(t, 0.1), "c", "ExtraBold")
    if t > T * 0.75:
        label(img, "dies suddenly, aged 30", W / 2, 960, 60, RED, fade(t, T * 0.75), "c", "ExtraBold")
    return grain(img, t)


def customers(t, T, S):
    img = _bg(S, "bgc", tint=(22, 26, 38))
    if "p" not in S:
        rnd = random.Random(1)
        S["p"] = [ico_person(54, rnd.choice([(200, 200, 210), (120, 170, 230), (230, 190, 120), (170, 220, 160)])) for _ in range(6)]
    n = int(clamp(prog(t, 0.2, T * 0.55)) * 260)
    for k in range(n):
        x, y = 140 + (k % 26) * 64, 260 + (k // 26) * 62
        paste(img, S["p"][k % 6], x, y)
    tm = S["wt"]("hundred", n=2, default=T * 0.65)
    if t < tm:
        v = counter(t, 0.2, T * 0.55, 115000)
        big_number(img, f"{int(v):,} customers", W / 2, 130, 100, WHITE)
    else:
        v = counter(t, tm, 1.0, 190_000_000)
        big_number(img, fmt_money(v), W / 2, 130, 120, GOLD, pop(t, tm))
    return grain(img, t)


def onlyone(t, T, S):
    img = _bg(S, "bgo", tint=(12, 12, 16))
    d = ImageDraw.Draw(img, "RGBA")
    d.polygon([(W / 2 - 80, 0), (W / 2 + 80, 0), (W / 2 + 260, 900), (W / 2 - 260, 900)], fill=(255, 245, 210, 40))
    for k in range(-4, 5):
        col = (235, 220, 170) if k == 0 else (60, 60, 70)
        s = 1.25 if k == 0 else 1.0
        paste(img, ico_person(200, col), W / 2 + k * 200, 720 - (20 if k == 0 else 0), s)
    paste(img, ico_lock(150), W / 2, 380, pop(t, 0.2))
    label(img, "only one person knew the passwords", W / 2, 150, 60, WHITE, fade(t, 0.1), "c", "ExtraBold")
    th = S["wt"]("Him", default=T * 0.75)
    big_number(img, "HIM.", W / 2, 960, 140, GOLD, pop(t, th))
    return grain(img, t)


def password(t, T, S):
    img = _bg(S, "bgp", tint=(20, 22, 30))
    d = ImageDraw.Draw(img)
    dx, dy = shake_xy(t, 1.6, 0.4, 20) if t < 2.1 else (0, 0)
    box = (560 + dx, 380, 1360 + dx, 700)
    d.rounded_rectangle(box, 30, fill=(245, 245, 248))
    d.text((620 + dx, 430), "password", font=font(40, "SemiBold"), fill=(110, 110, 120))
    d.rounded_rectangle((620 + dx, 480, 1300 + dx, 570), 14, outline=RED if t > 1.6 else (190, 190, 200), width=5)
    n = int(clamp(prog(t, 0.2, 1.2)) * 12)
    for k in range(n):
        x = 660 + dx + k * 50
        d.ellipse((x - 14, 512, x + 14, 540), fill=INK)
    if t > 1.6:
        d.text((620 + dx, 610), "wrong password", font=font(40, "Bold"), fill=RED)
    label(img, "the most expensive forgotten password?", W / 2, 180, 62, WHITE, fade(t, 0.2), "c", "ExtraBold")
    big_number(img, "$190,000,000", W / 2, 880, 120, GOLD, pop(t, 2.2))
    return grain(img, t)


def court1(t, T, S):
    img = _bg(S, "bgct", tint=(40, 30, 24))
    g = S.setdefault("g", ico_gavel(380))
    ts = 0.6
    ang = lerp(40, -10, ease(prog(t, ts - 0.4, 0.4))) if t < ts + 0.2 else -10
    dx, dy = shake_xy(t, ts, 0.3, 16)
    paste(img, g, 520 + dx, 500 + dy, 1.0, rot=ang)
    paper = Image.new("RGBA", (900, 560), (246, 240, 225, 255))
    pd_ = ImageDraw.Draw(paper)
    pd_.rectangle((0, 0, 900, 90), fill=(30, 30, 36))
    pd_.text((450, 45), "COURT FILING", font=font(44, "Black"), fill=WHITE, anchor="mm")
    lines = ["customers ask the court", "to exhume his body", "", "to prove he's", "really dead"]
    for k, ln in enumerate(lines):
        if t > 0.8 + k * 0.4:
            pd_.text((60, 140 + k * 76), ln, font=font(52, "Bold"), fill=INK)
    paste(img, paper, 1300, 540, back(prog(t, 0.3, 0.4)), rot=3)
    return grain(img, t)


def drain(t, T, S):
    img = _bg(S, "bgdr", tint=(26, 18, 22))
    d = ImageDraw.Draw(img)
    x0, x1, y0, y1 = 260, 1660, 860, 260
    for i, yr in enumerate(("2015", "2016", "2017", "2018")):
        label(img, yr, lerp(x0, x1, i / 3), y0 + 50, 34, (170, 170, 180))
    k = ease(prog(t, 0.2, T * 0.8))
    pts = [(lerp(x0, x1, u / 30), lerp(y1, y0, (u / 30) ** 1.3 + 0.04 * math.sin(u))) for u in range(31)]
    m = max(2, int(k * 31))
    d.line(pts[:m], fill=RED, width=10)
    label(img, "money in the vaults", 520, 220, 44, (230, 230, 230), fade(t, 0.2))
    label(img, "disappearing for years", W / 2, 120, 64, RED, fade(t, 0.6), "c", "ExtraBold")
    return grain(img, t)


def lostgone(t, T, S):
    img = _bg(S, "bgl", tint=(14, 14, 18))
    tg = S["wt"]("gone", default=T * 0.7)
    a = 1 - fade(t, tg, 0.25)
    big_number(img, '"LOST"', W / 2, 460, 260, WHITE, 1.0, a)
    if t > tg - 0.6:
        d = ImageDraw.Draw(img)
        k = ease(prog(t, tg - 0.6, 0.4))
        d.line((W / 2 - 330, 470, W / 2 - 330 + 660 * k, 450), fill=RED, width=18)
    big_number(img, '"GONE"', W / 2, 460, 260, RED, pop(t, tg))
    label(img, "a nicer word for", W / 2, 800, 56, (200, 200, 210), fade(t, 0.5), "c", "ExtraBold")
    return grain(img, t)


# ------------------------------------------------------------------ amber room
def amber_panel(w=480, h=600, seed=3):
    rnd = random.Random(seed)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        k = y / h
        d.line((0, y, w, y), fill=(int(235 - 60 * k), int(150 - 70 * k), int(40 - 20 * k), 255))
    for _ in range(170):
        x, y = rnd.randint(0, w), rnd.randint(0, h)
        r = rnd.randint(14, 34)
        c = rnd.choice([(255, 190, 70), (230, 130, 30), (190, 85, 20), (255, 210, 110), (160, 70, 15)])
        pts = [(x + r * math.cos(a) * rnd.uniform(0.7, 1.1), y + r * math.sin(a) * rnd.uniform(0.7, 1.1)) for a in [i * math.tau / 6 for i in range(6)]]
        d.polygon(pts, fill=(*c, 235), outline=(120, 55, 10, 255))
    d.ellipse((w * 0.25, h * 0.28, w * 0.75, h * 0.62), fill=(255, 215, 120, 255), outline=(140, 90, 20), width=10)
    for i in range(26):
        k = i / 26
        d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=(int(170 + 80 * math.sin(k * math.pi)), int(125 + 75 * math.sin(k * math.pi)), 30))
    return im


def peter(t, T, S):
    if "pic" not in S:
        src = load_photo("Peter_der-Grosse_1838.jpg")
        bg = src.resize((W, int(src.height * W / src.width)), Image.LANCZOS).crop((0, 200, W, 200 + H)).filter(ImageFilter.GaussianBlur(28))
        S["bg"] = Image.blend(bg, Image.new("RGB", (W, H), (25, 15, 10)), 0.55)
        S["pic"] = framed_photo(src, 780, 26, (200, 160, 70))
        S["panel"] = amber_panel()
    img = S["bg"].copy()
    paste(img, S["pic"], 560, 540, lerp(1.0, 1.06, t / T), fade(t, 0, 0.3))
    paste(img, text_layer("1716", 130, "Anton", WHITE), 1450, 200, pop(t, 0.1))
    pin_label(img, "peter the great", 600, 330, 900, 160, prog(t, 0.6, 1.0))
    tk = S["wt"]("King", default=1.0)
    label(img, "a gift from the king of prussia", 1450, 330, 46, CREAM, fade(t, tk), "c", "Bold")
    ta = S["wt"]("room", default=T * 0.7)
    k = prog(t, ta, 0.8)
    if k > 0:
        paste(img, S["panel"], lerp(W + 300, 1450, back(k)), 700, 0.8, rot=lerp(-15, 3, ease(k)))
        d = ImageDraw.Draw(img, "RGBA")
        for i in range(8):
            a = (t * 0.8 + i / 8) % 1
            sparkle(d, 1450 + 230 * math.cos(i * 1.7), 700 + 280 * math.sin(i * 2.3), 14 + 10 * a, (1 - a) * k)
        label(img, "a room made of amber", 1450, 1010, 50, GOLD, fade(t, ta + 0.3), "c", "ExtraBold")
    return grain(img, t)


def _autochrome(S):
    if "ac" not in S:
        p = load_photo("Andrey_Zeest_-_Amber_Room_2_(autochrome).jpg")
        S["ac"] = p
    return S["ac"]


def autochrome(t, T, S):
    p = _autochrome(S)
    img = ken_burns(p, t, T, 1.02, 1.18, (0.5, 0.5), (0.45, 0.4))
    label(img, "the real amber room, 1917", 60, 70, 40, WHITE, fade(t, 0.3), "l", "SemiBold")
    pin_label(img, "catherine palace", 700, 600, 600, 220, prog(t, 0.5, 1.0))
    te = S["wt"]("eighth", default=T * 0.6)
    if t > te - 0.3:
        plate = Image.new("RGBA", (1200, 150), (0, 0, 0, 0))
        ImageDraw.Draw(plate).rounded_rectangle((0, 0, 1199, 149), 30, fill=(15, 10, 5, 180))
        paste(img, plate, W / 2, 930, fade(t, te - 0.3))
        label(img, '"the eighth wonder of the world"', W / 2, 930, 62, GOLD, fade(t, te - 0.2), "c", "ExtraBold")
    return grain(img, t, 4)


def konigsberg(t, T, S):
    img = paper_bg((210, 190, 150), seed=4)
    d = ImageDraw.Draw(img)
    # stylised Baltic coast
    d.polygon([(0, 0), (W, 0), (W, 220), (1500, 260), (1350, 420), (1100, 470), (900, 640), (700, 620), (520, 700), (300, 720), (0, 760)], fill=(120, 170, 200))
    a, b = (1500, 330), (620, 760)
    paste(img, ico_pin(90), a[0], a[1] - 40, 1.0)
    label(img, "saint petersburg", a[0] + 40, a[1] + 50, 40, INK, 1.0, "c", "ExtraBold")
    paste(img, ico_pin(90), b[0], b[1] - 40, 1.0)
    label(img, "königsberg", b[0], b[1] + 50, 46, INK, 1.0, "c", "ExtraBold")
    k = ease(prog(t, 0.1, 1.0))
    for i in range(int(30 * k)):
        u, u2 = i / 30, (i + 0.5) / 30
        d.line((lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 120 * math.sin(math.pi * u), lerp(a[0], b[0], u2), lerp(a[1], b[1], u2) + 120 * math.sin(math.pi * u2)), fill=RED, width=6)
    tb = S["wt"]("burns", default=1.5)
    big_number(img, "1945", 300, 150, 140, INK, pop(t, 0))
    if t > tb:
        k2 = fade(t, tb, 0.6)
        fire = Image.new("RGBA", (W, H))
        fd = ImageDraw.Draw(fire)
        rnd = random.Random(int(t * 8))
        for _ in range(40):
            x, y = b[0] + rnd.gauss(0, 140), b[1] + rnd.gauss(-60, 70)
            r = rnd.uniform(30, 90)
            fd.ellipse((x - r, y - r * 1.4, x + r, y + r), fill=(rnd.randint(220, 255), rnd.randint(60, 160), 20, int(140 * k2)))
        img.paste(fire.filter(ImageFilter.GaussianBlur(8)), (0, 0), fire.filter(ImageFilter.GaussianBlur(8)))
    td = S["wt"]("disappears", default=T * 0.7)
    stamp(img, "DISAPPEARED", 1300, 860, t, td, RED, 100, -6)
    return grain(img, t)


def theories(t, T, S):
    img = _bg(S, "bgth", tint=(30, 24, 20))
    if "c" not in S:
        S["c"] = [(ico_fire(220), "burned?", S["wt"]("Burned", default=0.1)), (ico_pick(220), "hidden in a mine?", S["wt"]("Hidden", default=1.0)),
                  (ico_ship(240), "sunk on a ship?", S["wt"]("Sunk", default=2.0))]
    for k, (ic, txt, t0) in enumerate(S["c"]):
        t0 = t0 or k
        x = 400 + k * 560
        card = Image.new("RGBA", (460, 560))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 459, 559), 30, fill=(250, 240, 215))
        card.alpha_composite(ic, (int(230 - ic.width / 2), 80))
        cd.text((230, 440), txt, font=font(44, "ExtraBold"), fill=INK, anchor="mm")
        paste(img, card, x, 500, pop(t, t0 - 0.1), rot=(-4 + 4 * k))
    tn = S["wt"]("Nobody", default=T * 0.75)
    stamp(img, "NOBODY KNOWS", W / 2, 920, t, tn, RED, 110, -4)
    return grain(img, t)


def copy(t, T, S):
    img = _bg(S, "bgcp", tint=(36, 26, 18))
    if "pn" not in S:
        S["pn"] = amber_panel(300, 380, 5)
    yr = int(counter(t, 0.3, T * 0.7, 2003, 1979, 1))
    paste(img, ico_calendar(300, "", str(yr)), 420, 520, pop(t, 0))
    big_number(img, "24 years", 420, 820, 110, GOLD, pop(t, S["wt"]("twenty", default=2.0) or 2.0))
    n = int(clamp(prog(t, 0.3, T * 0.75)) * 6)
    for k in range(6):
        x, y = 1000 + (k % 3) * 300, 330 + (k // 3) * 400
        if k < n:
            paste(img, S["pn"], x, y, 0.9 * back(prog(t, 0.3 + k * T * 0.12, 0.3)))
        else:
            ImageDraw.Draw(img).rectangle((x - 130, y - 170, x + 130, y + 170), outline=(120, 100, 80), width=4)
    label(img, "the copy", 1300, 100, 56, WHITE, fade(t, 0.2), "c", "ExtraBold")
    return grain(img, t)


def amber500(t, T, S):
    p = _autochrome(S)
    if "g" not in S:
        S["g"] = Image.blend(p.convert("L").convert("RGB"), Image.new("RGB", p.size, (30, 20, 10)), 0.35)
    img = ken_burns(S["g"], t, T, 1.15, 1.05)
    stamp(img, "STILL MISSING", W / 2, 360, t, 0.3, RED, 120, -6)
    te = S["wt"]("five", default=T * 0.6)
    if t > te - 0.2:
        plate = Image.new("RGBA", (1300, 220), (0, 0, 0, 0))
        ImageDraw.Draw(plate).rounded_rectangle((0, 0, 1299, 219), 30, fill=(10, 8, 6, 190))
        paste(img, plate, W / 2, 800, fade(t, te - 0.2))
        label(img, "up to", W / 2, 730, 44, CREAM, fade(t, te - 0.2), "c", "Bold")
        big_number(img, fmt_money(counter(t, te, 1.2, 500_000_000)), W / 2, 830, 130, GOLD, 1.0)
    return grain(img, t, 4)


# ------------------------------------------------------------------ stefan thomas
def newway(t, T, S):
    img = _bg(S, "bgnw", tint=(26, 20, 40))
    c = S.setdefault("c", ico_coin(420))
    sx = abs(math.cos(t * 2.2))
    cc = c.resize((max(4, int(420 * sx)), 420), Image.BILINEAR)
    paste(img, cc, W / 2, 470, back(prog(t, 0, 0.4)))
    label(img, "a whole new way to lose a fortune", W / 2, 860, 66, WHITE, fade(t, S["wt"]("whole", default=1.5) or 1.5), "c", "ExtraBold")
    return grain(img, t)


def _ironkey(s=1.0):
    im = Image.new("RGBA", (int(700 * s), int(260 * s)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 20 * s, 560 * s, 240 * s), 60 * s, fill=(30, 32, 36))
    d.rectangle((560 * s, 80 * s, 690 * s, 180 * s), fill=(190, 192, 200))
    d.text((280 * s, 130 * s), "ENCRYPTED", font=font(40 * s, "Black"), fill=(170, 170, 180), anchor="mm")
    return im


def tries(t, T, S):
    img = _bg(S, "bgtr", tint=(18, 22, 32))
    ik = S.setdefault("ik", _ironkey(1.0))
    td = S["wt"]("destroys", default=T * 0.6)
    dx, dy = shake_xy(t, td, 0.6, 26)
    if t < td + 0.15:
        paste(img, ik, W / 2 + dx, 380 + dy, back(prog(t, 0, 0.4)))
    else:
        rnd = random.Random(3)
        k = prog(t, td + 0.15, 1.0)
        for i in range(16):  # pieces fly apart
            piece = ik.crop(((i % 4) * 175, (i // 4) * 65, (i % 4) * 175 + 175, (i // 4) * 65 + 65))
            ang = rnd.uniform(0, math.tau)
            paste(img, piece, W / 2 - 262 + (i % 4) * 175 + math.cos(ang) * 500 * k, 280 + (i // 4) * 65 + math.sin(ang) * 400 * k, 1.0, 1 - k * 0.7, rot=k * rnd.uniform(-200, 200))
        paste(img, ico_fire(300), W / 2, 380, pop(t, td), 1 - prog(t, td + 0.5, 0.6))
    d = ImageDraw.Draw(img)
    for k in range(10):
        x = W / 2 - 450 + k * 100
        d.ellipse((x - 30, 700, x + 30, 760), fill=GREEN if t < td else RED, outline=WHITE, width=3)
    label(img, "10 tries", W / 2, 840, 70, WHITE, fade(t, 0.3), "c", "ExtraBold")
    if t > td:
        label(img, "then it destroys itself. forever.", W / 2, 960, 60, RED, fade(t, td), "c", "ExtraBold")
    return grain(img, t)


def guesses(t, T, S):
    img = _bg(S, "bggs", tint=(18, 22, 32))
    d = ImageDraw.Draw(img)
    t2 = S["wt"]("two", default=T * 0.55)
    for k in range(10):
        x = W / 2 - 720 + k * 160
        d.rounded_rectangle((x - 60, 420, x + 60, 560), 20, fill=(40, 44, 56))
        if k < 8 and t > 0.15 + k * 0.17:
            paste(img, ico_cross(110), x, 490, pop(t, 0.15 + k * 0.17, 0.2))
        elif k >= 8 and t > t2:
            g = 0.5 + 0.5 * math.sin(t * 6)
            d.rounded_rectangle((x - 60, 420, x + 60, 560), 20, outline=(int(80 + 100 * g), 255, int(120 + 80 * g)), width=8)
            d.text((x, 490), "?", font=font(80, "Anton"), fill=WHITE, anchor="mm")
    label(img, "tried 8 times", W / 2, 260, 64, WHITE, fade(t, 0.1), "c", "ExtraBold")
    if t > t2:
        big_number(img, "2 GUESSES LEFT", W / 2, 760, 130, GREEN, pop(t, t2))
    return grain(img, t)


def hackers(t, T, S):
    img = _bg(S, "bghk", tint=(10, 26, 16))
    h = S.setdefault("h", ico_hacker(300))
    for k, x in enumerate((420, 960, 1500)):
        paste(img, h, x, 640, pop(t, 0.1 + 0.2 * k))
    msgs = ["we can crack it!", "let us try", "just say yes"]
    for k, m in enumerate(msgs):
        paste(img, bubble(m, 40), 420 + k * 540 + 80, 360, pop(t, 0.5 + 0.35 * k))
    tn = S["wt"]("hasn't", default=T * 0.65)
    if t > tn:
        paste(img, bubble("no.", 70, GOLD, INK, "right"), 1600, 180, pop(t, tn))
    return grain(img, t)


def guess880(t, T, S):
    img = _bg(S, "bg88", tint=(30, 24, 12))
    d = ImageDraw.Draw(img)
    for k in range(2):
        x = W / 2 - 220 + k * 440
        d.rounded_rectangle((x - 150, 260, x + 150, 520), 30, outline=GOLD, width=8)
        d.text((x, 390), "?", font=font(150, "Anton"), fill=GOLD, anchor="mm")
    label(img, "2 guesses", W / 2, 170, 60, WHITE, fade(t, 0.1), "c", "ExtraBold")
    v = counter(t, 0.5, T * 0.7, 880_000_000)
    big_number(img, fmt_money(v), W / 2, 760, 160, GOLD, pop(t, 0.4))
    label(img, "at bitcoin's peak", W / 2, 920, 46, (220, 210, 190), fade(t, 0.6))
    return grain(img, t)


SHOTS = {"india": india, "customers": customers, "onlyone": onlyone, "password": password, "court1": court1,
         "drain": drain, "lostgone": lostgone, "peter": peter, "autochrome": autochrome, "konigsberg": konigsberg,
         "theories": theories, "copy": copy, "amber500": amber500, "newway": newway, "tries": tries,
         "guesses": guesses, "hackers": hackers, "guess880": guess880}
