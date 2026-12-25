"""3. Gregor MacGregor: the prince of a country that did not exist"""
import math

import geo
from doll import MACG, SK, SK2, Doll  # noqa: F401
from flat import BLU, GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put
from s_demara import sea

SETT = [Doll(coat="jacket", coatc=(70, 90, 70), hat="top", hatc=(50, 44, 44), shirt=(214, 190, 140)), Doll(coat="dress", coatc=(150, 80, 90), hat="bonnet", hatc=(236, 222, 190), girl=True, hairc=(150, 90, 50)), Doll(coat="jacket", coatc=(110, 80, 60), hat="flatcap", hatc=(90, 80, 66), shirt=(200, 200, 190), stache=(110, 70, 40)), Doll(coat="dress", coatc=(80, 120, 150), hat="bonnet", hatc=(250, 240, 220), girl=True, hairc=(60, 40, 30)), Doll(coat="jacket", coatc=(60, 66, 100), hat="top", hatc=(90, 70, 56), beard=(170, 110, 60)), Doll(coat="shirt", coatc=(196, 176, 130), hairc=(180, 110, 50))]
POY = (-84.9, 15.75)                                                       # Black River, Mosquito Coast


def cam_map():
    return geo.mp(-112, -52, 14, 3000, 1700, "sepia")


def dollar(d, z, im):
    w, h = 900, 420
    d.rectangle((16 * z, 16 * z, (w - 16) * z, (h - 16) * z), outline=(50, 60, 54), width=4 * z)
    d.text((w / 2 * z, 70 * z), "BANK OF POYAIS", font=font("S", 58 * z), fill=(40, 46, 44), anchor="mm")
    d.text((w / 2 * z, 160 * z), "One HARD Dollar", font=font("SI", 62 * z), fill=(40, 46, 44), anchor="mm")
    for x in (120, 780):
        d.ellipse(((x - 66) * z, 214 * z, (x + 66) * z, 346 * z), outline=(50, 60, 54), width=4 * z)
        d.text((x * z, 282 * z), "1", font=font("S", 92 * z), fill=(40, 46, 44), anchor="mm")
    d.rectangle(((450 - 70) * z, 270 * z, (450 + 70) * z, 290 * z), fill=(60, 140, 80))
    d.rectangle(((450 - 10) * z, 214 * z, (450 + 10) * z, 346 * z), fill=(60, 140, 80))
    d.text((w / 2 * z, 376 * z), "ask for it in the capital, if you find it", font=font("SI", 26 * z), fill=(90, 96, 90), anchor="mm")


@shot("m1")
def m1(c):
    """he draws his country himself: the Paint window"""
    k = c.w("country", d=1.5)
    c.ground("blue")
    c.cam(960, 540, c.lin(1.0, 1.05))
    x0, y0, x1, y1 = 190, 90, 1730, 1000
    c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], INK, 10, closed=True, fill=(236, 236, 240))
    c.line([(x0, y0), (x1, y0), (x1, y0 + 70), (x0, y0 + 70)], INK, 6, closed=True, fill=(40, 90, 190))
    c.text("new_country.bmp", x0 + 30, y0 + 35, 40, WHT, "B", anchor="l", shadow=0)
    for i, cc in enumerate(((220, 60, 60), (240, 190, 50), (60, 160, 80))):
        c.line([(x1 - 170 + i * 56, y0 + 35), (x1 - 169 + i * 56, y0 + 35)], cc, 34)
    c.line([(x0 + 30, y0 + 100), (x1 - 30, y0 + 100), (x1 - 30, y1 - 30), (x0 + 30, y1 - 30)], INK, 4, closed=True, fill=WHT)
    from doll import curve
    P = curve([(700, 380), (900, 330), (1100, 360), (1330, 340), (1400, 520), (1300, 680), (1330, 800), (1100, 850), (900, 800), (720, 830), (620, 640), (660, 500)])
    n = int(len(P) * c.k(0.1, 1.2, "io"))
    if c.t > 1.35:
        c.line(P, (40, 130, 70), 12, closed=True, fill=(140, 210, 130))
        c.sfx("pop", 1.35, -8)
    elif n > 1:
        c.line(P[:n], (40, 130, 70), 12)
    c.sfx("scribble", 0.1, -8, dur=1.2)
    x, y = P[min(max(n, 1), len(P)) - 1] if c.t < 1.35 else (1240, 700)
    put(c, "pen", x + 78, y - 130, 200, sfx=False)
    c.text("MY COUNTRY", 1010, 590, 96, INK, "M", k, shadow=0)


@shot("m2")
def m2(c):
    m = c.w("MacGregor", d=1.8)
    s = c.w("South", d=5)
    if c.t < m - 0.05:
        c.photo("london22", 0.5, 0.5, 1.05, z1=1.14)
        c.vig(0.45)
        c.cap("London, 1822", 0.08, pin=True)
        c.old(0.6, 0.35)
    elif c.t < s - 0.7:
        c.photo("macg", 0.5, 0.24, 1.0, z1=1.18, t0=m, fy1=0.28)
        c.vig(0.45)
        c.cap("Gregor MacGregor, soldier", m + 0.05)
        c.old(0.5, 0.2)
    else:
        t = s - 0.7
        mm = geo.mp(-110, 30, 32, 3200, 1800, "sepia")
        v = geo.View(c, mm, (-40, 34, 1.02), (-40, 34, 1.08), t)
        a, b = v(-67, 9), v(-1, 52)
        c.marker(geo.arc(a, b, -0.22), t + 0.05, 0.9, RED, 12)
        P = geo.arc(a, b, -0.22, 100)
        q = P[int(99 * c.k(t + 0.05, 0.9, "io"))]
        MACG.draw(c, q[0], q[1] + 20, 300, face="grin", b=(150, 170), hop=0.03 * abs(math.sin(c.t * 9)))


@shot("m3")
def m3(c):
    p = c.w("prince", d=0.8)
    c.ground("red")
    c.cam(960, 430, c.lin(1.0, 1.1))
    c.sfx("fanfare", p, -6)
    h = MACG.w(hat="crown" if c.t > p else "bicorne").draw(c, 960, 1240, 980, face="grin", a=(40, -60), b=(150, 174) if c.t > p else (12, 6), eyes="open")
    if c.t > p:
        c.text("PRINCE OF POYAIS", 960, 980, 130, YEL, "S", p + 0.1)


@shot("m4")
def m4(c):
    p = c.w("paradise", d=0.4)
    v = geo.View(c, cam_map(), (-80, 18, 1.2), (*POY, 3.1), 0, 1.6)
    x, y = v(*POY)
    if c.t > 1.0:
        put(c, "flag_p", x + 110, y - 90, 260, t0=1.0, how="drop")
        c.text("POYAIS", x, y + 110, 110, (30, 110, 60), "S", 1.3, shadow=0)
    put(c, "sun", 1630, 230, 330, t0=1.7, rot=c.t * 20)
    c.vig(0.3)


@shot("m5")
def m5(c):
    c.tr("up")
    c.ground("yellow")
    h = c.w("harvests", d=0.3)
    for i in range(3):
        put(c, "corn", 480 + i * 480, 640, 330, t0=0.02 + i * 0.22, how="slide", rot=(-8, 0, 8)[i])
    c.slam("× 3", 960, 160, 210, INK, h + 0.3, shadow=0)


@shot("m6")
def m6(c):
    c.tr("up")
    c.ground("sky")
    p = [(x, 560 + 26 * math.sin(x / 130 + c.t * 3)) for x in range(-100, 2040, 30)]
    c.line(p + [(2100, 1200), (-100, 1200)], INK, 8, closed=True, fill=(80, 160, 224))
    for i in range(9):
        x = (i * 263 + c.t * 420) % 2300 - 180
        put(c, "nugget", x, 720 + (i % 3) * 120 + 18 * math.sin(c.t * 5 + i), 170, rot=c.t * 60 + i * 40, sfx=False)
    c.slam("GOLD!", 960, 250, 280, YEL, c.w("Gold", d=0.05), stroke=8, scol=INK)


@shot("m7")
def m7(c):
    """a pop-up town"""
    a, b, o = c.w("cathedral", d=1.6), c.w("palace", d=2.8), c.w("opera", d=4)
    c.ground("sky")
    c.cam(960, 600, c.lin(1.12, 1.0, kind="out"))
    c.line([(-200, 900), (2120, 900), (2120, 1400), (-200, 1400)], INK, 8, closed=True, fill=(120, 190, 100))
    for i, x in enumerate((90, 640, 1290, 1840)):
        put(c, "house", x, 930, 300, ay=1.0, t0=0.05 + i * 0.12, how="slide", sfx=i == 0)
    put(c, "church", 330, 960, 460, ay=1.0, t0=a - 0.1, how="slide")
    put(c, "palace", 960, 970, 820, ay=1.0, t0=b - 0.1, how="slide")
    put(c, "opera", 1620, 965, 560, ay=1.0, t0=o - 0.1, how="slide")
    c.text("the capital: St. Joseph", 1100, 190, 92, INK, "S", 0.1, shadow=0)


@shot("m8")
def m8(c):
    c.tr("punch")
    c.ground("blue")
    put(c, "flag_p", 1000, 560, 1150, rot=c.wob(1.6, 1.2))


@shot("m9")
def m9(c):
    c.tr("punch")
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.08))
    c.print("poyais_note", 960, 560, 1340, -3, 0.0, border=10)


@shot("m10")
def m10(c):
    n = c.w("three", d=1.4)
    c.tr("punch")
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.05))
    put(c, "book", 620, 570, 720, rot=-5, arg=("SKETCH OF", "POYAIS", (150, 60, 50)))
    c.text(c.count(0, 355, n - 0.2, 0.9), 1400, 430, 330, YEL, "A", n - 0.2)
    c.text("pages about nothing", 1400, 670, 80, WHT, "M", n + 0.7)


@shot("m11")
def m11(c):
    b = c.w("bought", d=1.4)
    c.ground("paper")
    c.cam(960, 560, c.lin(1.0, 1.05))
    for i, d in enumerate(SETT):
        d.draw(c, 170 + i * 316, 1180, 760, face="grin" if i % 2 else "open", eyes="wide", a=(150 + c.wob(12, 2, i, 3), 175) if i % 2 else (12, 6), b=(150 + c.wob(12, 2, i + 1, 3), 175))
    if c.t > b:
        for i in range(4):
            put(c, "scroll", 290 + i * 440, 300, 210, t0=b + i * 0.12, how="drop", rot=(-8, 5, -4, 9)[i])


@shot("m12")
def m12(c):
    p = c.w("Poyais", d=1.6)
    c.ground("green")
    c.cam(960, 560, c.lin(1.0, 1.05))
    h = SETT[0].draw(c, 420, 1210, 900, face="smile", b=(80, 88), look=(1, 0))
    g = MACG.draw(c, 1500, 1210, 900, face="grin", eyes="lazy", a=(80, 88), look=(-1, 0))
    q = c.k(p - 0.5, 0.6, "io")
    put(c, "coin", 700 + 520 * q, 700 - 120 * math.sin(math.pi * q), 220, arg="£")
    c.sheet(sheet("pdollar", 900, 420, dollar, (226, 220, 190), 0.03), 1220 - 520 * q, 560 - 170 * math.sin(math.pi * q), 0.5, -6 + 12 * q)
    c.text("a great deal!", 960, 190, 100, WHT, "M", p + 0.2)


@shot("m13")
def m13(c):
    n = c.count(0, 250, c.w("two", d=0.4), 1.2)
    c.ground("paper")
    for r in range(3):
        for i in range(9):
            d = SETT[(i * 2 + r) % 6]
            t0 = 0.02 * (i + r * 9)
            if c.t > t0:
                d.draw(c, 120 + i * 215 + (r % 2) * 90, 740 + r * 190, 420, face=("smile", "grin", "open")[(i + r) % 3], hop=0.02 * abs(math.sin(c.t * 7 + i)))
    c.text(n + " people", 960, 150, 170, RED, "A", 0.3, shadow=0)


@shot("m14")
def m14(c):
    s = c.w("sailed", d=1.9)
    if c.t < s - 0.35:
        c.ground("desk")
        c.cam(960, 540, c.lin(1.0, 1.06))
        put(c, "suitcase", 960, 740, 900)
        for i, (n, x) in enumerate((("book", 700), ("hat_top", 960), ("key", 1200), ("ring", 860))):
            t0 = 0.05 + i * 0.28
            if c.t > t0:
                q = c.k(t0, 0.35, "in")
                if q < 1:
                    put(c, n, x, -100 + 600 * q, 260, rot=40 * q, sfx=False)
                c.sfx("pop", t0 + 0.33, -12)
    else:
        t = s - 0.35
        c.photo("leith", 0.5, 0.5, 1.02, z1=1.1, t0=t, sat=0.8)
        c.vig(0.35)
        put(c, "sail", 500 + 330 * (c.t - t), 620 + c.wob(12, 0.5), 720, rot=c.wob(2, 0.4))


@shot("m15")
def m15(c):
    b = c.w("empty", d=1.2)
    c.tr("tear")
    c.photo("coast", 0.5, 0.55, 1.05, z1=1.14)
    c.vig(0.4)
    for i, d in enumerate((SETT[0], SETT[1], SETT[4])):
        d.draw(c, 520 + i * 230, 1090, 520, face="flat", eyes="open", look=(c.wob(1, 0.6, i, 5), 0))
    c.text("...", 760, 430, 200, WHT, "A", b)


@shot("m16")
def m16(c):
    """the town goes, piece by piece"""
    a, b, p, j = c.w("palace", d=0.4), c.w("opera", d=1.2), c.w("Poyais", d=1.9), c.w("jungle", d=3)
    if c.t < j - 0.1:
        c.ground("sky")
        c.cam(960, 600, 1.0)
        c.line([(-200, 900), (2120, 900), (2120, 1400), (-200, 1400)], INK, 8, closed=True, fill=(120, 190, 100))
        for n, x, w, t0 in (("palace", 520, 780, a), ("opera", 1370, 640, b), ("flag_p", 960, 330, p)):
            u = c.t - t0 - 0.12
            if u < 0:
                put(c, n, x, 960, w, ay=1.0)
            else:
                put(c, n, x, 960 + 2600 * u * u, w, ay=1.0, rot=70 * u)
            c.cross(x, 760 if n != "flag_p" else 820, 150, t0, 0.07)
    else:
        c.photo("jungle_ship", 0.5, 0.5, 1.2, z1=1.05, t0=j - 0.1, sat=0.8, kind="out")
        c.vig(0.6)


@shot("m17")
def m17(c):
    f = c.w("fever", d=1.8)
    c.photo("jungle_pier", 0.5, 0.45, 1.05, z1=1.15, sat=0.25, dim=0.45)
    import numpy as np
    r = np.random.default_rng(5)
    for i in range(90):
        x, y = r.uniform(-200, 2000), (r.uniform(0, 1200) + c.t * 2600) % 1300 - 100
        c.line([(x, y), (x - 16, y + 74)], (190, 210, 230), 3, 0.6)
    put(c, "tent", 960, 850, 780)
    c.sfx("rain", 0.0, -8, dur=c.T)
    if c.t > f:
        c.shade(0.35 * c.k(f, 0.4), (60, 0, 0))
    c.vig(0.7)


@shot("m18")
def m18(c):
    c.fill((14, 16, 22))
    c.ground("night")
    c.cam(960, 540, c.lin(1.0, 1.05))
    sea(c, 760, (24, 42, 70), 7)
    put(c, "rowboat", 960, 760 + c.wob(6, 0.4), 420, rot=c.wob(2, 0.35))
    sea(c, 800, (20, 36, 62), 7)
    c.vig(0.7)


@shot("m19")
def m19(c):
    d = c.w("defended", d=3)
    s = c.w("Some", d=1.8)
    c.ground("parch")
    c.cam(960, 520, c.lin(1.0, 1.1))
    for i, k in enumerate((0, 2, 4)):
        SETT[k].draw(c, 420 + i * 540, 1220, 860, face="sad" if c.t < d else "angry", a=(12, 6) if c.t < d else (150, 172), b=(12, 6), eyes="open")
    c.text("the strangest part", 960, 140, 90, INK, "SI", 0.2, shadow=0, t1=s)
    if c.t > d:
        c.bubble("He's a GOOD prince!", 960, 200, d, 92, to=(960, 440))


@shot("m20")
def m20(c):
    b = c.w("big", d=2.9)
    c.ground("black")
    k = c.lin(0.4, 1.0, 0.3, b, "io")
    c.text("LIE", 960, 480, 700 * k + 60, RED, "A", 0.02, pop=False, shadow=0.8)
    for i in range(6):
        SETT[i].draw(c, 210 + i * 300, 1100, 330, face="flat", eyes="wide", look=(0.4 if i < 3 else -0.4, -1))
    c.vig(0.5)


@shot("m21")
def m21(c):
    p = c.w("Paris", d=1.6)
    a = c.w("again", d=3)
    v = geo.View(c, geo.mp(-14, 16, 49, 3000, 1700, "sepia"), (0.5, 50.6, 1.7), (1.3, 50.4, 2.0), 0.4, p + 0.3)
    A, B = v(-0.1, 51.5), v(2.35, 48.86)
    c.text("London", A[0] - 190, A[1], 72, INK, "S", shadow=0)
    c.text("Paris", B[0] + 170, B[1] + 20, 72, INK, "S", p, shadow=0)
    c.marker(geo.arc(A, B, 0.25), 0.7, p - 0.6, RED, 13)
    P = geo.arc(A, B, 0.25, 60)
    q = P[int(59 * c.k(0.7, p - 0.6, "io"))]
    MACG.draw(c, q[0], q[1] + 14, 330, face="grin", walk=2.6 if c.t < p else None, b=(150, 172) if c.t > p else (12, 6))
    c.bubble("Poyais, anyone?", 1500, 300, a - 0.3, 80, to=(q[0] + 50, q[1] - 200))
