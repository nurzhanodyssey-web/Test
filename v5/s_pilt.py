"""8. Piltdown man: forty-one years"""
import math

import geo
from doll import SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put

SCI = [Doll(coat="suit", coatc=(70, 64, 60), hat="bowler", hatc=(50, 44, 44), stache=(120, 100, 84), glasses=True), Doll(coat="suit", coatc=(90, 90, 104), hair="bald", hairc=(200, 196, 190), beard=(226, 222, 214)), Doll(coat="suit", coatc=(66, 80, 72), hat="top", hatc=(44, 42, 46), stache=(70, 50, 40)), Doll(coat="suit", coatc=(110, 84, 60), glasses=True, hairc=(150, 100, 60), beard=(150, 100, 60))]
DAWS = Doll(coat="suit", coatc=(96, 84, 64), hair="bald", hairc=(110, 84, 64), stache=(110, 80, 56), tie=(60, 80, 60), fat=1.1)


@shot("k1")
def k1(c):
    d = c.w("digs", d=3.0)
    n = c.w("near", d=4.7)
    l = c.w("lawyer", d=1.7)
    if c.t < l - 0.1:
        c.ground("parch")
        c.slam("1912", 960, 420, 380, INK, 0.0, shadow=0)
        c.text("England", 960, 720, 130, INK, "SI", 0.25, shadow=0)
    elif c.t < d - 0.05:
        c.photo("dawson", 0.5, 0.45, 1.0, z1=1.14, t0=l - 0.1, sat=0.3)
        c.vig(0.45)
        c.cap("Charles Dawson, lawyer", c.w("Charles", d=2.2))
        c.old(0.6, 0.3)
    elif c.t < n - 0.05:                                                 # he digs
        c.ground("sky")
        c.line([(-200, 700), (2120, 700), (2120, 1400), (-200, 1400)], INK, 8, closed=True, fill=(150, 110, 74))
        c.line([(-200, 690), (2120, 690)], (110, 180, 90), 36)
        q = c.wob(1, 1.5, step=3)
        h = DAWS.draw(c, 640, 1060, 760, face="flat", a=(40, 90 + 26 * q), b=(30, 70 + 26 * q), look=(0.6, 1), tilt=6)
        x, y = h["b"]
        c.line([(x - 90, y - 190), (x + 120, y + 170)], INK, 26)
        c.line([(x - 90, y - 190), (x + 120, y + 170)], (190, 140, 80), 14)
        c.line([(x + 90, y + 150), (x + 180, y + 130), (x + 210, y + 260), (x + 130, y + 270)], INK, 8, closed=True, fill=(150, 160, 170))
        put(c, "skull", 1230, 960 - 170 * c.k(d + 0.5, 0.5, "back"), 330, rot=-14, sfx=False)
        c.sfx("dig", d + 0.1, -5)
        c.sfx("pop", d + 0.55, -6)
        c.line([(1010, 940), (1480, 940), (1600, 1200), (900, 1200)], INK, 8, closed=True, fill=(150, 110, 74))
    else:
        v = geo.View(c, geo.mp(-14, 16, 52, 3000, 1700, "sepia"), (-1, 53, 1.6), (0.05, 51.2, 3.0), n, c.T - 0.3)
        x, y = v(0.05, 50.97)
        c.arrow(x, y - 10, 1.2, n + 0.5)
        c.text("Piltdown", x + 40, y + 70, 100, INK, "S", c.w("Piltdown", d=6), shadow=0)


@shot("k2")
def k2(c):
    j = c.w("jaw", d=1.5)
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.06))
    y = 380
    put(c, "skull", 960, y, 560, t0=0.02, arg=0)
    c.lab("human", 420, 330, (720, 360), WHT, 0.4, 100, "M", 8)
    if c.t > j - 0.1:
        q = c.k(j - 0.1, 0.35, "out5")
        put(c, "jaw", 960, 640 + 500 * (1 - q), 430)
        c.lab("ape", 1520, 700, (1170, 660), YEL, j + 0.2, 100, "M", 8)
        c.sfx("click", j + 0.15, -4)


@shot("k3")
def k3(c):
    c.tr("flash")
    c.photo("pilt_prof", 0.5, 0.4, 1.0, z1=1.14, sat=0.4)
    c.vig(0.4)
    c.slam("THE MISSING LINK!", 960, 900, 180, WHT, 0.0, rot=-3)
    c.old(0.6, 0.2)


@shot("k4")
def k4(c):
    e = c.w("English", d=3.0)
    c.ground("parch")
    c.cam(960, 560, c.lin(1.0, 1.06))
    x = 960
    from doll import Doll as D
    m = D(coat="shirt", coatc=(150, 110, 70), skin=SK2, hair="long", hairc=(80, 54, 38), beard=(80, 54, 38), hat="top" if c.t > e else None, hatc=(40, 38, 44), pants=(150, 110, 70))
    h = m.draw(c, x, 1130, 800, face="flat" if c.t < e else "smile", eyes="open" if c.t < e else "lazy", b=(60, 150) if c.t > e else (20, 10))
    if c.t > e:
        put(c, "flag_uk", 1530, 520, 520, t0=e, rot=5)
        c.bubble("Tea?", 480, 330, e + 0.15, 120, to=(h["mouth"][0] - 40, h["mouth"][1]))


@shot("k5")
def k5(c):
    b = c.w("believable", d=1.8)
    c.ground("red")
    c.cam(960, 560, c.lin(1.0, 1.08))
    n = c.wob(9, 1.7, step=3) if c.t > 0.6 else 0
    for i, d in enumerate(SCI):
        d.draw(c, 270 + i * 460, 1310, 900, face="smile", eyes="closed" if c.t > b else "lazy", tilt=n * (1 if i % 2 else -1), a=(24, -120))
    c.text("naturally.", 960, 128, 104, WHT, "M", b)


@shot("k6")
def k6(c):
    c.photo("pilt_paint", 0.5, 0.45, 1.0, z1=1.15)
    c.vig(0.45)
    h = c.w("scientific", d=0.8)
    for i in range(7):
        t0 = h - 0.2 + i * 0.13
        if c.t > t0:
            q = c.k(t0, 0.3, "out5")
            put(c, "letter", 250 + i * 236, 860 + (1 - q) * 500 + (i % 2) * 50, 250, rot=(-14, 8, -5, 11, -9, 5, 13)[i], arg="Piltdown", sfx=i % 2 == 0)
    c.old(0.4)


@shot("k7")
def k7(c):
    s = c.w("somebody", d=1.4)
    t = c.w("teeth", d=4.2)
    if c.t < s - 0.1:
        c.ground("parch")
        c.slam("1953", 960, 520, 420, INK, 0.0, shadow=0)
    else:
        c.ground("blue")
        q = c.k(s + 0.4, 1.8, "io")
        c.cam(960, 560 + 100 * q, 1.0 + 0.35 * q)
        put(c, "jaw", 960, 780, 900)
        gx, gy = 1500 - 460 * q, 420 + 320 * q
        put(c, "glass", gx + 60, gy + 60, 420, sfx=False)
        if c.t > t:
            c.bubble("...hm.", 1420, 450, t, 110, to=(1280, 560))


@shot("k8")
def k8(c):
    f = c.w("filed", d=0.6)
    c.tr("punch")
    c.photo("pilt_jaw", 0.5, 0.4, 1.0, z1=1.1, sat=0.3) if False else c.ground("red")
    c.cam(960, 540, c.lin(1.05, 1.15))
    put(c, "jaw", 960, 700, 1150)
    put(c, "file", 960 + c.wob(130, 3.4), 560, 900, rot=-4)
    c.sfx("filing", 0.05, -4, dur=c.T - 0.1)


@shot("k9")
def k9(c):
    f = c.w("few", d=1.2)
    c.ground("black")
    c.cam(960, 540, c.lin(1.0, 1.08))
    c.cut("pilt_skull", 560, 1000, 800, gray=False)
    y = c.lin(500000, 600, f - 0.6, f + 0.4, "out5")
    c.text(f"{y:,.0f}", 1360, 440, 260, YEL if c.t > f + 0.3 else WHT, "A", 0.02, shadow=0.5)
    c.text("years old", 1360, 640, 90, WHT, "M", 0.1)
    c.sfx("spin", f - 0.6, -7)


@shot("k10")
def k10(c):
    o = c.w("orangutan", d=1.4)
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.06))
    if c.t > o - 0.1:
        q = c.k(o - 0.1, 0.4, "back")
        put(c, "orang", 960, 1130 + 700 * (1 - q), 880, ay=1.0)
        c.bubble("That's mine.", 1530, 250, o + 0.35, 92, to=(1130, 560))
        c.sfx("monkey", o + 0.1, -5)
    else:
        put(c, "jaw", 960, 560, 900)
        c.text("?", 960, 260, 260, WHT, "A", 0.1)


@shot("k11")
def k11(c):
    w = c.w("who", d=2.4)
    d = c.w("Dawson", d=4.4)
    if c.t < w - 0.4:
        c.ground("parch")
        c.slam("2016", 960, 520, 420, INK, 0.0, shadow=0)
    elif c.t < d - 0.15:
        c.photo("pilt_paint", 0.5, 0.4, 1.0, z1=1.05, t0=w - 0.4, dim=0.25)
        c.vig(0.4)
        i = int((c.t - w + 0.4) / 0.24)                                    # a red ring jumps from face to face
        x, y = ((334, 313), (601, 380), (785, 647), (1152, 300), (1353, 280), (1152, 714), (1670, 647), (307, 547))[(i * 5 + 2) % 8]
        c.line([(x + 120 * math.cos(a / 6), y + 140 * math.sin(a / 6)) for a in range(38)], RED, 13, 1, 0.5, closed=True)
        for k in range(12):
            c.sfx("tick", w - 0.4 + k * 0.24, -8) if w - 0.4 + k * 0.24 < d - 0.2 else None
    else:
        c.photo("dawson", 0.47, 0.45, 1.25, z1=1.32, t0=d - 0.15, sat=0.35)
        c.circle(955, 485, 300, 350, d - 0.1, 0.3, RED, 16)
        c.vig(0.5)
        c.stamp("IT WAS HIM", 960, 905, d + 0.15, 170, -5)
        c.shake(d + 0.27, 16)


@shot("k12")
def k12(c):
    o = c.w("one", d=1.7)
    c.ground("night")
    c.cam(960, 560, c.lin(1.0, 1.08))
    c.line([(-200, 860), (2120, 860), (2120, 1400), (-200, 1400)], INK, 8, closed=True, fill=(50, 70, 60))
    put(c, "tomb", 960, 940, 460, ay=1.0)
    c.text("1916", 960, 720, 90, (90, 88, 80), "S", shadow=0)
    c.text("exactly 100 years too late", 960, 210, 110, WHT, "M", o)
    c.vig(0.5)
