"""6. The Great Moon Hoax, 1835"""
import math

from doll import SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, shot  # noqa: F401
from props import put
from s_ponzi import LINE  # noqa: F401

HERS = Doll(coat="jacket", coatc=(70, 60, 80), hair="long", hairc=(196, 192, 186), shirt=(190, 170, 130), tie=(250, 250, 250))
NY = [Doll(coat="jacket", coatc=(60, 70, 96), hat="top", hatc=(48, 44, 50), shirt=(210, 190, 140)), Doll(coat="dress", coatc=(170, 96, 80), hat="bonnet", hatc=(246, 232, 200), girl=True, hairc=(110, 70, 40)), Doll(coat="jacket", coatc=(96, 70, 52), hat="top", hatc=(96, 76, 60), stache=(96, 64, 40), shirt=(180, 200, 190)), Doll(coat="shirt", coatc=(140, 160, 180), hat="flatcap", hatc=(110, 90, 66), hairc=(190, 120, 60)), Doll(coat="jacket", coatc=(70, 96, 80), hat="top", hatc=(44, 44, 50), beard=(130, 80, 50))]
HAWK = Doll(coat="shirt", coatc=(196, 170, 120), hat="flatcap", hatc=(90, 76, 60), hairc=(150, 90, 50), pants=(90, 80, 74))


def ground_moon(c, y=800):
    c.ground("night")
    p = [(x, y + 36 * math.sin(x / 260 + 1) + 16 * math.sin(x / 90)) for x in range(-200, 2160, 24)]
    c.line(p + [(2160, 1500), (-200, 1500)], INK, 9, closed=True, fill=(214, 210, 192))
    for x, yy, r in ((250, 930, 90), (760, 1000, 60), (1330, 920, 110), (1700, 1010, 60)):
        c.line([(x + r * math.cos(a / 5), yy + r * 0.32 * math.sin(a / 5)) for a in range(32)], (150, 146, 132), 6, closed=True, fill=(188, 184, 166))
    # Earth in the sky
    c.line([(1620 + 92 * math.cos(a / 8), 200 + 92 * math.sin(a / 8)) for a in range(51)], INK, 8, closed=True, fill=(70, 150, 226))
    c.line(curve([(1570, 160), (1620, 130), (1660, 170), (1630, 230), (1590, 220)]), INK, 4, closed=True, fill=(96, 180, 96))


def tree(c, x, y, h, t0=None):
    k = 1.0 if t0 is None else c.k(t0, 0.3, "back")
    if k <= 0:
        return
    c.line([(x, y), (x, y - h * 0.45 * k)], INK, 34)
    c.line([(x, y), (x, y - h * 0.45 * k)], (150, 110, 80), 18)
    c.line([(x + h * 0.30 * k * math.cos(a / 6) * (1 + 0.10 * math.sin(a * 1.3)), y - h * 0.62 * k + h * 0.36 * k * math.sin(a / 6)) for a in range(38)], INK, 9, closed=True, fill=(150, 90, 190))


@shot("o1")
def o1(c):
    c.photo("broadway", 0.5, 0.5, 1.05, z1=1.16)
    c.vig(0.4)
    c.cap("New York, August 1835", 0.08, pin=True)
    c.old(0.5, 0.2)


@shot("o2")
def o2(c):
    c.tr("punch")
    c.ground("paper")
    c.cam(960, 560, c.lin(1.0, 1.06))
    h = HAWK.draw(c, 700, 1170, 860, face="open" if int(c.t * 6) % 2 else "wow", b=(150, 172), a=(40, -20))
    put(c, "newspaper", h["b"][0] + 40, h["b"][1] - 120, 330, rot=c.wob(6, 2, step=3) + 6, arg=("The Sun", "NEWS FROM\nTHE MOON", "moon"))
    put(c, "newspaper", 1400, 560, 660, rot=5, arg=("The Sun", "GREAT\nDISCOVERIES", "moon"), t0=c.w("incredible", d=0.9), how="slide")


@shot("o3")
def o3(c):
    g = c.w("gigantic", d=2.1)
    if c.t < g - 0.05:
        c.photo("herschel", 0.5, 0.35, 1.0, z1=1.14, t1=g)
        c.vig(0.45)
        c.cap("Sir John Herschel, astronomer", 0.3)
        c.old(0.5, 0.2)
    else:
        c.ground("night")
        q = c.k(g, 0.45, "out5")
        put(c, "telescope", 1080, 620, 300 + 1250 * q)
        HERS.draw(c, 330, 1090, 300, face="wow", eyes="wide", look=(1, -0.6))
        c.sfx("grow", g, -6)


@shot("o4")
def o4(c):
    l = c.w("life", d=0.8)
    c.tr("pull")
    c.ground("night")
    put(c, "moon", 960, 540, 760 + 90 * c.t, rot=-4 + 3 * c.t)
    if c.t > l:
        q = c.k(l, 0.25, "back")
        c.bubble("hi", 1220, 230, l, 110, to=(1080, 400))
        for x in (900, 1010):
            c.line([(x, 520 - 1), (x, 520 + 1)], INK, 74 * q)
            c.line([(x, 520 - 1), (x, 520 + 1)], WHT, 58 * q)
            c.line([(x + 6, 524), (x + 6, 526)], INK, 26 * q)


@shot("o5")
def o5(c):
    a = c.w("animals", d=2)
    ground_moon(c)
    f = c.w("forests", d=0.9)
    for i in range(9):
        tree(c, 110 + i * 215, 840 + (i % 3) * 60, 380 + (i * 47) % 160, f - 0.45 + i * 0.07)
    c.sfx("pop", f - 0.4, -8)
    if c.t > a - 0.1:
        for i, x in enumerate((420, 930, 1500)):
            y = 900 + 30 * i
            for s in (-1, 1):
                c.line([(x + s * 34, y - 160 - 1), (x + s * 34, y - 160 + 1)], WHT, 44)
                c.line([(x + s * 34 + 5, y - 160), (x + s * 34 + 5, y - 158)], INK, 20)
        c.sfx("pop", a - 0.1, -6)


@shot("o6")
def o6(c):
    h = c.w("horn", d=1.4)
    ground_moon(c, 780)
    c.cam(960, 600, c.lin(1.0, 1.08))
    for i, (x, w) in enumerate(((430, 420), (1500, 460), (960, 760))):
        put(c, "goat", x + 20 * c.t, 960 + (i == 2) * 60 - 40 * abs(math.sin(c.t * 6 + i)), w, ay=1.0, flip=i == 1)
    c.arrow(1300, 300, 1.2, h - 0.15, 55)


@shot("o7")
def o7(c):
    t = c.w("huts", d=2.6)
    ch = c.w("chimneys", d=3.2)
    ground_moon(c, 760)
    c.cam(960, 600, c.lin(1.0, 1.05))
    if c.t > t - 0.35:
        put(c, "hut", 1420, 1010, 760, ay=1.0, t0=t - 0.35, how="slide")
    for i, x in enumerate((330, 760)):
        u = c.t * 2.2 + i * 0.5
        put(c, "beaver", x + 40 * c.t, 1010 + 20 * i - 26 * abs(math.sin(u * math.pi)), 340, rot=8 * math.sin(u * math.pi), ay=1.0)
    if c.t > ch - 0.1:
        for k in range(5):
            q = ((c.t - ch) * 0.8 + k / 5) % 1
            x, y, r = 1535 + 60 * q + 14 * math.sin(q * 9 + k), 420 - 230 * q, 26 + 50 * q
            c.line([(x + r * math.cos(a / 4), y + r * math.sin(a / 4)) for a in range(26)], None, 0, 0.8 * (1 - q), closed=True, fill=(236, 236, 240))
        c.arrow(1430, 420, 1.0, ch, -80)


@shot("o8")
def o8(c):
    p = c.w("people", d=1.3)
    w = c.w("wings", d=2.1)
    b = c.w("bats", d=2.9)
    if c.t < p - 0.05:
        ground_moon(c)
        c.slam("DAY 4", 960, 420, 330, WHT, c.w("four", d=0.7) - 0.2)
    elif c.t < w - 0.1:
        c.photo("moon_day4", 0.5, 0.5, 1.02, z1=1.12, t0=p)
        c.vig(0.35)
    else:
        ground_moon(c, 860)
        for i, (x, y, k) in enumerate(((420, 330, 480), (1500, 380, 520), (960, 560, 860))):
            f = int(c.t * 8 + i) % 2
            put(c, "batman_m", x + 30 * math.sin(c.t * 2 + i), y + 40 * math.sin(c.t * 5 + i * 2), k, arg=f, sfx=False)
        c.sfx("flap", w, -6, dur=c.T - w)


@shot("o9")
def o9(c):
    c.tr("left")
    c.ground("yellow")
    c.cam(960, 560, c.lin(1.0, 1.08))
    for i in range(5):
        NY[i].draw(c, 200 + i * 380, 1200, 900, face="wow", eyes="wide", a=(150, 175) if i % 2 else (100, 178), b=(150, 175), hop=0.04 * abs(math.sin(c.t * 11 + i * 2)))
        put(c, "newspaper", 200 + i * 380, 210 + 40 * (i % 2), 200, rot=c.wob(9, 3, i, 2), arg=("The Sun", "MOON!!", "moon"), sfx=False)


@shot("o10")
def o10(c):
    b = c.w("best-selling", d=1.9)
    c.ground("paper")
    n = int(26 * c.k(0.1, 1.8, "io"))
    for i in range(n):
        put(c, "newspaper", 470 + ((i * 37) % 40 - 20), 1000 - i * 26, 520, rot=((i * 53) % 9 - 4), ky=0.32, arg=("The Sun", "MOON", "moon"), sfx=False)
    c.sfx("bills", 0.1, -8, dur=1.7)
    c.text("19,360", 1330, 420, 280, INK, "A", 0.9, shadow=0)
    c.text("copies a day", 1330, 610, 80, INK, "M", 1.1, shadow=0)
    if c.t > b:
        c.stamp("No. 1 ON EARTH", 1330, 820, b, 120, -6)


@shot("o11")
def o11(c):
    s = c.w("Somebody", d=2.4)
    p = c.w("pointing", d=5)
    b = c.w("burned", d=6.4)
    if c.t < s - 0.05:
        c.photo("moon_animals", 0.5, 0.5, 1.02, z1=1.12, t1=s)
        c.vig(0.35)
        c.old(0.4)
    else:
        c.ground("sky")
        put(c, "sun", 1560, 250, 470, rot=c.t * 14)
        c.line([(-200, 880), (2120, 880), (2120, 1400), (-200, 1400)], INK, 8, closed=True, fill=(130, 190, 110))
        put(c, "telescope", 760, 900, 760, ay=1.0)
        put(c, "house", 330, 960, 460, ay=1.0)
        h = HERS.draw(c, 1500, 1050, 460, face="closed" if False else "flat", eyes="closed", tilt=10)
        c.text("Z z z", 1660, 540 - 20 * math.sin(c.t * 3), 70, INK, "M", shadow=0)
        if c.t > p - 0.1:                                                # the ray comes back through the glass
            q = c.k(p, 0.5)
            a, m = (1440, 330), (900, 640)
            c.line([(a[0] - 40, a[1] - 20), (m[0] + 30, m[1] - 40), (m[0] - 20, m[1] + 40), (a[0] + 20, a[1] + 60)], None, 0, 0.55 * q, closed=True, fill=(255, 236, 120))
            c.sfx("sizzle", p, -8, dur=max(0.3, b - p))
        if c.t > b - 0.2:
            for i in range(16):
                q = (c.t * 1.6 + i * 0.37) % 1
                x = 190 + (i * 97) % 300 + (380 if i % 4 == 0 else 0)
                y = 940 - 330 * q - (i % 3) * 60
                r = 80 * (1 - q) + 12
                c.line(curve([(x - r * 0.6, y + r), (x - r * 0.7, y), (x, y - r * 1.4), (x + r * 0.7, y), (x + r * 0.6, y + r)], 5), INK, 5, closed=True, fill=((255, 170, 40), (240, 90, 30), (255, 214, 70))[i % 3])
            c.sfx("fire", b - 0.2, -4, dur=c.T - b + 0.2)


@shot("o12")
def o12(c):
    c.tr("punch")
    c.ground("red")
    c.cam(960, 430, c.lin(1.1, 1.18))
    Doll(coat="jacket", coatc=(60, 60, 70), hat=None, glasses=True, hairc=(90, 60, 44), shirt=(190, 170, 120)).draw(c, 960, 1260, 1000, face="side", eyes="lazy", a=(30, -120), b=(70, 160))
    c.bubble("What a shame.", 1400, 220, 0.15, 80, to=(1120, 380))


@shot("o13")
def o13(c):
    import geo
    n = c.w("idea", d=3.2)
    v = geo.View(c, geo.mp(-90, 70, 5, 3200, 1800, "sepia"), (-20, 5, 1.0), (18, -28, 2.0), 0.1, 2.0)
    x, y = v(18.5, -33.9)
    c.arrow(x, y - 16, 1.2, 1.5)
    c.text("Cape Town", x + 300, y + 20, 80, INK, "S", 1.6, shadow=0)
    if c.t > n - 0.9:
        h = HERS.draw(c, 470, 1220, 940, face="flat", eyes="open", b=(40, -30))
        c.bubble("What Moon people?", 900, 170, n - 0.6, 84, to=(560, 330))


@shot("o14")
def o14(c):
    l = c.w("laughed", d=1.9)
    c.ground("green")
    s = c.wob(3, 6, step=2) if c.t > l - 0.2 else 0
    c.cam(960, 420, c.lin(1.0, 1.12))
    HERS.draw(c, 960, 1240 + abs(s) * 5, 980, face="flat" if c.t < l - 0.2 else "open", eyes="wide" if c.t < l - 0.2 else "closed", tilt=s * 2, a=(12, 6) if c.t < l else (30, -110), b=(12, 6))
    if c.t > l - 0.2:
        for i, (x, y, z) in enumerate(((450, 260, 130), (1480, 330, 160), (1380, 620, 110), (420, 560, 100))):
            c.text("HA", x, y, z, YEL, "M", l - 0.2 + i * 0.13, rot=(-12, 10, -6, 8)[i])
