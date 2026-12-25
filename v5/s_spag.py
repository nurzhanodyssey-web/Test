"""7. The spaghetti harvest, 1957"""
import math

from doll import SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, W, H, ease, shot  # noqa: F401
from props import put

HOST = Doll(coat="suit", coatc=(60, 62, 72), tie=(120, 40, 40), hairc=(90, 80, 74), fat=1.1)
PICK = [Doll(coat="dress", coatc=(170, 60, 70), girl=True, hairc=(120, 80, 40), apron=(246, 246, 240)), Doll(coat="shirt", coatc=(240, 236, 220), pants=(90, 80, 60), hat="flatcap", hatc=(110, 90, 60), stache=(110, 80, 50)), Doll(coat="dress", coatc=(70, 110, 160), girl=True, hairc=(60, 40, 30), apron=(246, 246, 240)), Doll(coat="shirt", coatc=(200, 180, 130), pants=(80, 90, 110), hairc=(150, 110, 60))]
FAM = [Doll(coat="shirt", coatc=(120, 90, 70), glasses=True, hairc=(80, 60, 50), fat=1.15), Doll(coat="dress", coatc=(180, 140, 90), girl=True, hairc=(130, 80, 40)), Doll(coat="tee", coatc=(90, 140, 190), hairc=(170, 110, 60)), Doll(coat="dress", coatc=(200, 100, 130), girl=True, hairc=(90, 60, 40))]


def screen(c, x0, y0, x1, y1, a=0.10):
    """old television look on a part of the frame: grey, lines, soft corners"""
    d = c.im[y0:y1, x0:x1]
    g = d @ np.array([0.3, 0.59, 0.11], np.float32)
    g = np.clip((g - 0.5) * 1.12 + 0.5, 0, 1) * (1 - a * ((np.arange(y1 - y0) // 3) % 2)[:, None])
    yy, xx = np.mgrid[-1:1:(y1 - y0) * 1j, -1:1:(x1 - x0) * 1j].astype(np.float32)
    g = g * (1 - 0.55 * np.clip(xx ** 4 * 0.8 + yy ** 4 * 0.8, 0, 1)) + 0.03 * math.sin(c.t * 30)
    c.im[y0:y1, x0:x1] = np.clip(g, 0, 1)[..., None] * np.array([0.96, 1.0, 1.02], np.float32)


import numpy as np  # noqa: E402


def meadow(c):
    c.ground("sky")
    for k, (y, col) in enumerate(((560, (120, 140, 160)), (640, (110, 170, 110)))):
        p = [(x, y + (110 if k == 0 else 34) * math.sin(x / (190 if k == 0 else 330) + k)) for x in range(-200, 2160, 40)]
        if k == 0:
            p = [(-200, 620), (120, 300), (330, 500), (620, 210), (900, 520), (1180, 260), (1500, 540), (1760, 300), (2160, 600)]
        c.line(p + [(2160, 1500), (-200, 1500)], INK, 8, closed=True, fill=col)
        if k == 0:
            for q in ([(620, 210), (560, 270), (610, 262), (650, 290), (690, 268)], [(1180, 260), (1126, 316), (1172, 306), (1210, 330), (1244, 308)], [(120, 300), (76, 348), (118, 342), (160, 342)]):
                c.line(q, INK, 5, closed=True, fill=WHT)


def tvset(c, k=1.0):
    """frame of the television around the picture"""
    c.line([(-60, -60), (1980, -60), (1980, 1140), (-60, 1140)], None, 0, 1, closed=True, fill=(130, 82, 50)) if False else None


@shot("s1")
def s1(c):
    a = c.w("most", d=2.2)
    if c.t < a - 0.1:
        c.ground("yellow")
        c.cam(960, 540, c.lin(1.0, 1.05))
        # page of a wall calendar
        c.line([(610, 160), (1310, 160), (1310, 960), (610, 960)], INK, 12, closed=True, fill=(250, 248, 240))
        c.line([(610, 160), (1310, 160), (1310, 360), (610, 360)], INK, 12, closed=True, fill=(206, 40, 40))
        c.text("APRIL", 960, 262, 150, WHT, "A", shadow=0)
        c.text("1", 960, 640, 470, INK, "A", 0.02, shadow=0)
        c.text("1957", 1120, 890, 80, INK, "S", c.w("1957", d=1.0), shadow=0)
        c.circle(960, 640, 190, 240, 0.5, 0.35)
    else:
        c.ground("black")
        c.cam(960, 540, c.lin(1.0, 1.08, a))
        c.line([(430, 60), (1490, 60), (1490, 1300), (430, 1300)], None, 0, 1, closed=True, fill=(70, 74, 84))
        HOST.draw(c, 960, 1340, 1060, face="flat", eyes="lazy", a=(30, -80), b=(30, -80))
        c.hud()
        screen(c, 0, 0, W, H, 0.12)
        c.cap("the most serious man on television", a + 0.1)


@shot("s2")
def s2(c):
    import geo
    v = geo.View(c, geo.mp(-14, 30, 48, 3200, 1800, "sepia", (("Switzerland", (226, 60, 56)),)), (4, 48, 1.0), (8.4, 46.6, 2.9), 0, 1.4)
    x, y = v(8.6, 46.1)
    c.text("+", *v(8.2, 46.85), 210, WHT, "B", 0.9, shadow=0)
    c.text("Switzerland, Ticino", x, y + 250, 80, INK, "S", 1.1, shadow=0)
    c.arrow(v(9.4, 46.3)[0] + 130, v(9.4, 46.3)[1], 1.1, 1.0, 80)


@shot("s3")
def s3(c):
    f = c.w("family", d=1.3)
    meadow(c)
    put(c, "sun", 1560, 190, 260, rot=c.t * 12)
    put(c, "house", 1500, 900, 560, ay=1.0)
    for i, d in enumerate(PICK):
        d.draw(c, 260 + i * 250, 1060, 560, face="smile" if c.t < f else "grin", hop=0.02 * abs(math.sin(c.t * 6 + i)))


def orchard(c, pick=True):
    meadow(c)
    for i, (x, w) in enumerate(((300, 700), (1650, 720), (960, 900))):
        put(c, "spagtree", x, 1010 + 30 * (i == 2), w, ay=1.0, sfx=False)


@shot("s4")
def s4(c):
    e = c.w("excellent", d=1.5)
    k = c.w("picking", d=2.6)
    c.tr("punch")
    orchard(c)
    c.cam(960, 560, c.lin(1.0, 1.1))
    for i, (d, x) in enumerate(((PICK[0], 620), (PICK[1], 1300), (PICK[2], 190))):
        h = d.draw(c, x, 1110, 560, face="grin", look=(0, -0.8), b=(150, 172 + c.wob(10, 1.6, i, 3)), a=(60, 80))
        put(c, "spag", h["b"][0], h["b"][1] + 10, 90, rot=c.wob(6, 1.6, i, 3), sfx=False)
        put(c, "spag", h["a"][0], h["a"][1] + 30, 80, rot=90, sfx=False)


@shot("s5")
def s5(c):
    c.tr("punch")
    c.ground("sky")
    c.cam(960, 420, c.lin(1.1, 1.3))
    put(c, "spagtree", 960, 1500, 1700, ay=1.0)
    c.arrow(1330, 560, 2.0, 0.15, 60)


@shot("s6")
def s6(c):
    n = c.count(0, 8000000, 0.1, 1.2)
    c.ground("night")
    r = np.random.default_rng(3)
    for i in range(8):
        for j in range(4):
            x, y = 130 + i * 240, 420 + j * 200
            c.line([(x - 90, y - 70), (x + 90, y - 70), (x + 90, y + 90), (x - 90, y + 90)], INK, 8, closed=True, fill=(60, 54, 66))
            on = c.t > 0.05 + 0.03 * ((i * 5 + j * 3) % 32)
            c.line([(x - 50, y - 36), (x + 50, y - 36), (x + 50, y + 50), (x - 50, y + 50)], INK, 6, closed=True, fill=((150, 200, 250) if (i + j + int(c.t * 7)) % 5 else (210, 230, 250)) if on else (30, 30, 40))
    c.roof(0.85, 330)
    c.text(n + " viewers", 960, 160, 170, YEL, "A", 0.05)


@shot("s7")
def s7(c):
    e = c.w("exotic", d=2.8)
    k = c.w("can", d=4)
    c.ground("green")
    c.cam(960, 560, c.lin(1.0, 1.05))
    if c.t < k - 0.8:
        c.line([(-100, 900), (2020, 900), (2020, 1300), (-100, 1300)], INK, 9, closed=True, fill=(180, 120, 70))
        for i, x in enumerate((420, 1500)):
            FAM[i].draw(c, x, 1330, 980, face="flat" if c.t < 1.6 else "sick", eyes="wide", look=(1 if i == 0 else -1, 0.8))
        put(c, "spag", 960, 760, 200)
        c.text("???", 960, 330, 230, WHT, "A", 1.4, t1=e)
        c.text("exotic!", 960, 330, 170, YEL, "M", e, rot=-6)
    else:
        c.ground("yellow")
        put(c, "tin", 960, 580, 640, t0=k - 0.8, how="drop", arg=("SPAGHETTI", "IN SAUCE") if False else ("PASTA", "in a can"))


@shot("s8")
def s8(c):
    p = c.w("phones", d=1.4)
    c.ground("red")
    r = c.t > p - 0.1
    for i in range(6):
        x, y = 330 + (i % 3) * 630, 330 + (i // 3) * 470
        sh = c.wob(9, 13, i) if c.t > p - 0.1 + 0.12 * i else 0
        put(c, "oldphone", x, y - abs(sh) * 1.5, 440, rot=sh, sfx=False)
        if sh:
            for s in (-1, 1):
                c.line([(x + s * 250, y - 120), (x + s * 290, y - 160)], WHT, 12)
                c.line([(x + s * 262, y - 60), (x + s * 312, y - 70)], WHT, 12)
    c.sfx("phone", p - 0.1, -4, dur=c.T - p + 0.1)


@shot("s9")
def s9(c):
    c.tr("left")
    c.ground("blue")
    c.cam(960, 500, c.lin(1.0, 1.1))
    h = FAM[0].draw(c, 560, 1230, 960, face="open" if int(c.t * 7) % 2 else "flat", eyes="open", look=(0.7, 0), b=(56, 206))
    put(c, "oldphone", 1300, 890, 480)
    c.bubble("Where can I buy\na spaghetti tree?", 1300, 330, 0.1, 86, to=(h["mouth"][0] + 30, h["mouth"][1]))


@shot("s10")
def s10(c):
    a = c.w("helpful", d=1.4)
    c.tr("right")
    c.ground("green")
    c.cam(960, 500, c.lin(1.0, 1.1))
    h = Doll(coat="dress", coatc=(90, 90, 130), girl=True, hairc=(70, 44, 34), glasses=True).draw(c, 1300, 1230, 960, face="smile", eyes="closed" if c.t > a else "open", a=(56, 206))
    c.bubble("One moment, sir.", 620, 330, a - 0.3, 92, to=(h["mouth"][0] - 40, h["mouth"][1]))


@shot("s11")
def s11(c):
    p, i, h = c.w("sprig", d=0.6), c.w("tin", d=1.8), c.w("hope", d=3.4)
    c.ground("paper")
    c.cam(960, 560, c.lin(1.0, 1.05))
    put(c, "tin", 1060, 1030, 400, ay=1.0, t0=0.02, how="slide")
    q = c.k(i, 0.4, "in")
    if c.t > p - 0.1 and c.t < h:
        put(c, "spag", 1060, 200 + 330 * q, 120, sfx=False)
        c.sfx("plop", i + 0.38, -4)
    if c.t >= h - 0.02:                                                   # and it grows
        g = c.k(h, 1.0, "back")
        put(c, "spagtree", 1060, 600, 520 * g, ay=1.0)
        c.sfx("grow", h, -6)
        c.sfx("sparkle", h + 0.4, -8)
    put(c, "tin", 1060, 1030, 400, ay=1.0) if c.t > 0.4 else None
    for k, (s, x, y, t0) in enumerate((("1. sprig", 420, 330, p), ("2. sauce", 420, 520, i), ("3. hope", 420, 710, h))):
        c.note(s, x, y, t0, 110, col=INK)


@shot("s13")
def s13(c):
    y = c.w("forty-one", d=1.0)
    c.tr("red")
    c.ground("black")
    c.cam(960, 540, c.lin(1.0, 1.1))
    c.text("YOU COULD.", 960, 300, 170, WHT, "A", 0.02, t1=y - 0.1)
    c.slam("41 YEARS", 960, 540, 400, RED, y)
