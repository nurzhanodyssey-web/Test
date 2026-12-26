"""9. Operation Mincemeat, 1943. A real dead man: no jokes about him, he is only shown as a shape"""
import math

import geo
from doll import CAPT, SAILOR, SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, W, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put
from s_demara import sea
from s_hook import FUHRER, card

BRIT = [Doll(coat="uniform", coatc=(38, 50, 92), hat="officer", hatc=(246, 246, 246), band=(26, 34, 64), stache=(110, 80, 60)), Doll(coat="uniform", coatc=(84, 96, 118), hat="officer", hatc=(84, 96, 118), band=(60, 70, 90), stache=(70, 50, 40), glasses=True)]
CHUR = Doll(coat="suit", coatc=(40, 40, 48), hair="bald", hairc=(200, 190, 180), hat="bowler", hatc=(34, 32, 38), tie=(40, 50, 100), fat=1.35)
FISH = Doll(coat="shirt", coatc=(180, 90, 60), hat="flatcap", hatc=(90, 80, 70), skin=SK2, stache=(50, 40, 34), pants=(80, 90, 110))
MED = (("Italy", (226, 196, 150)), ("Greece", (226, 196, 150)))


def med(c, a, b=None, t0=0.0, t1=None):
    return geo.View(c, geo.mp(-14, 34, 41, 3400, 1900, "sepia", (("Italy", (214, 168, 120)), ("Greece", (150, 190, 160)), ("Spain", (232, 206, 140)))), a, b, t0, t1)


def shape(c, x, y, h, a=1.0, col=(40, 42, 46), cap=False):
    """a man as a plain dark paper shape"""
    k = h / 900
    p = [(0, -900), (92, -850), (108, -740), (60, -640), (70, -600), (190, -560), (220, -430), (214, -180), (150, -170), (140, 0), (20, 0), (0, -190)]
    q = curve([(x + u * k, y + v * k) for u, v in p] + [(x - u * k, y + v * k) for u, v in p[::-1][1:-1]], 6)
    c.line(q, WHT, 14, a, 0.3, closed=True)
    c.line(q, None, 0, a, closed=True, fill=col)
    if cap:
        c.line(curve([(x - 130 * k, y - 850 * k), (x, y - 960 * k), (x + 130 * k, y - 850 * k), (x, y - 830 * k)], 6), WHT, 10, a, closed=True, fill=(60, 62, 60))


@shot("c1")
def c1(c):
    s = c.w("Sicily", d=2.8)
    e = c.w("everyone", d=3.8)
    v = med(c, (12, 42, 1.0), (14, 37.8, 1.9), 0.5, 2.6)
    c.slam("1943", 960, 300, 340, INK, 0.0, shadow=0, t1=1.0)
    x, y = v(14.2, 37.5)
    A = v(10, 34.5)
    c.marker(geo.arc(A, (x - 40, y + 40), 0.2), s - 0.5, 0.45, RED, 20)
    c.arrow(x - 20, y + 20, 1.4, s - 0.05, -150)
    c.text("Sicily", x + 230, y - 10, 100, INK, "S", s, shadow=0)
    if c.t > e - 0.1:
        for i in range(7):                                               # eyes everywhere on the map
            u, w = ((300, 260), (760, 180), (1300, 240), (1640, 420), (1560, 830), (420, 760), (1020, 330))[i]
            q = c.k(e - 0.1 + i * 0.06, 0.2, "back")
            for d in (-1, 1):
                c.line([(u + d * 34 * q, w - 1), (u + d * 34 * q, w + 1)], INK, 74 * q)
                c.line([(u + d * 34 * q, w - 1), (u + d * 34 * q, w + 1)], WHT, 60 * q)
                n = math.hypot(x - u, y - w)
                c.line([(u + d * 34 * q + 14 * (x - u) / n, w + 14 * (y - w) / n), (u + d * 34 * q + 14 * (x - u) / n + 1, w + 14 * (y - w) / n)], INK, 26 * q)
        c.sfx("pop", e - 0.1, -6)


@shot("c2")
def c2(c):
    h = c.w("Hitler", d=2.0)
    o = c.w("other", d=2.9)
    if c.t < h - 0.6:
        c.photo("warroom", 0.5, 0.5, 1.05, z1=1.15, t1=h, sat=0.4)
        c.vig(0.5)
        c.cap("London, a secret room", 0.1, pin=True)
        c.old(0.5, 0.3)
    else:
        c.ground("green")
        c.cam(960, 440, c.lin(1.0, 1.08, h))
        l = -1 if c.t < o else 1
        g = FUHRER.draw(c, 960, 1240, 980, face="flat" if c.t < o else "wow", eyes="wide", look=(l, 0), tilt=6 * l)
        m = g["mouth"]
        c.line([(m[0] - 22, m[1] - 58), (m[0] + 22, m[1] - 58), (m[0] + 18, m[1] - 32), (m[0] - 18, m[1] - 32)], (40, 30, 28), 6, closed=True, fill=(40, 30, 28))
        c.text("Sicily", 330, 520, 120, WHT, "S", h - 0.5)
        c.text("Greece", 1590, 520, 120, WHT, "S", o - 0.4)
        c.arrow(1590, 440, 1.3, o - 0.2)
        c.sfx("whoosh", o, -7)


@shot("c3")
def c3(c):
    """quiet: a shape gets a uniform, then a life"""
    d = c.w("dress", d=2.2)
    v = c.w("invent", d=4.0)
    c.ground("desk")
    c.cam(960, 560, c.lin(1.0, 1.05))
    x = 960 if c.t < v else 960 - 420 * c.k(v, 0.4, "io")
    shape(c, x, 1040, 900, cap=c.t > d + 0.6)
    if c.t > d:                                                          # a coat drawn over the shape
        q = c.k(d + 0.1, 0.4)
        p = [(-150, -590), (150, -590), (218, -440), (212, -190), (-212, -190), (-218, -440)]
        c.line([(x + a, 1040 + b) for a, b in p], WHT, 8, q, closed=True, fill=(90, 90, 64))
        for i in range(4):
            c.line([(x, 1040 - 520 + i * 84), (x + 1, 1040 - 520 + i * 84)], (240, 204, 80), 24, q)
        c.sfx("cloth", d + 0.1, -8)
    if c.t > v:
        for i, (s, yy) in enumerate((("a name?", 260), ("a job?", 420), ("a girlfriend?", 580), ("debts?", 740))):
            c.note(s, 1330, yy, v + 0.2 + i * 0.38, 100, col=YEL, cps=40)


@shot("c4")
def c4(c):
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.08))
    c.sheet(card(), 960, 540, 1.55, -3, t0=0.02, frm=(0, 900))
    n = c.w("William", d=1.0)
    c.circle(1010, 455, 165, 135, n, 0.35, w=13)


@shot("c5")
def c5(c):
    f = c.w("fiancée", d=0.9)
    c.tr("left")
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.06))
    g = Doll(coat="dress", coatc=(210, 220, 236), girl=True, hairc=(120, 80, 46))
    c.line([(600, 90), (1320, 90), (1320, 1000), (600, 1000)], WHT, 4, 1, 0.6, closed=True, fill=(250, 250, 248))
    c.line([(636, 126), (1284, 126), (1284, 860), (636, 860)], INK, 3, closed=True, fill=(180, 206, 214))
    g.draw(c, 960, 858, 640, face="smile", b=(130, 160))
    c.line([(600, 862), (1320, 862), (1320, 1000), (600, 1000)], None, 0, 1, closed=True, fill=(250, 250, 248))
    c.line([(636, 860), (1284, 860)], INK, 3)
    c.text("Pam, 1943", 960, 930, 84, (50, 50, 70), "C", f - 0.2, shadow=0)
    put(c, "heart", 1410, 250, 190, t0=f)


@shot("c6")
def c6(c):
    t = c.w("Theatre", d=0.95)
    c.tr("left")
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.06))
    put(c, "letter", 560, 560, 560, rot=-8, arg="My darling Bill,", t0=0.02, how="slide")
    put(c, "heart", 760, 830, 150, t0=0.3, sfx=False)
    put(c, "ticket", 1360, 430, 620, rot=7, t0=t)
    put(c, "ticket", 1400, 660, 620, rot=13, t0=t + 0.14)


@shot("c7")
def c7(c):
    a = c.w("angry", d=0.6)
    b = c.w("bank", d=1.9)

    def bank(d, z, im):
        w, h = 700, 860
        d.text((w / 2 * z, 90 * z), "THE BANK", font=font("S", 64 * z), fill=(40, 40, 46), anchor="mm")
        d.line((60 * z, 146 * z, 640 * z, 146 * z), fill=(40, 40, 46), width=3 * z)
        d.text((60 * z, 200 * z), "Dear Major Martin,", font=font("SR", 34 * z), fill=(40, 40, 46))
        d.text((60 * z, 262 * z), "you owe us", font=font("SR", 34 * z), fill=(40, 40, 46))
        d.text((w / 2 * z, 420 * z), "£79", font=font("S", 190 * z), fill=(190, 24, 28), anchor="mm")
        for i in range(5):
            d.line((60 * z, (570 + i * 40) * z, (640 - (i == 4) * 260) * z, (570 + i * 40) * z), fill=(160, 156, 150), width=9 * z)
        d.text((60 * z, 780 * z), "Not kindly, the manager", font=font("SI", 30 * z), fill=(70, 70, 76))
    c.tr("left")
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.1))
    c.sheet(sheet("bank", 700, 860, bank, (248, 244, 232), 0.015), 960, 560, 1.1, 3, t0=0.02, frm=(900, 0))
    c.stamp("PAY NOW", 1180, 800, a + 0.3, 130, -14)


@shot("c8")
def c8(c):
    t = c.w("top", d=1.2)
    g = c.w("Greece", d=3.6)
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.06))
    if c.t < t - 0.1:
        put(c, "briefcase", 960, 580, 980, t0=0.02, how="slide")
    elif c.t < g - 0.45:
        put(c, "letter", 960, 570, 740, arg="To the General", t0=t - 0.1, how="slide")
        c.stamp("TOP SECRET", 960, 520, t + 0.25, 200, -10)
        c.shake(t + 0.37, 14)
    else:
        v = med(c, (18, 39, 2.0), (22, 38.6, 2.5), g - 0.45)
        x, y = v(22.3, 39)
        c.circle(x, y, 230, 250, g - 0.3, 0.3, w=14)
        c.text("the real target", x - 60, y - 340, 90, RED, "M", g, shadow=0)


@shot("c9")
def c9(c):
    s = c.w("Spain", d=2.4)
    c.ground("blue")
    if c.t < s - 0.75:
        c.photo("seraph", 0.5, 0.5, 1.05, z1=1.14, t1=s, sat=0)
        c.vig(0.45)
        c.cap("HMS Seraph", 0.15)
        c.old(1.0, 0.25)
    else:
        v = med(c, (-3, 38, 1.9), (-6.9, 37.2, 2.8), s - 0.75, c.T)
        x, y = v(-6.95, 36.6)
        put(c, "sub", x - 160, y + 60 + c.wob(6, 0.6), 330)
        c.arrow(*v(-6.95, 37.2), 1.2, s)
        c.text("Huelva", v(-6.2, 37.35)[0] + 190, v(-6.2, 37.35)[1] - 60, 90, INK, "S", s + 0.1, shadow=0)


@shot("c10")
def c10(c):
    c.tr("dark", 0.2)
    c.photo("huelva2", 0.5, 0.5, 1.05, z1=1.12)
    put(c, "rowboat", 960, 800 + c.wob(6, 0.5), 620)
    FISH.draw(c, 900, 790 + c.wob(6, 0.5), 420, face="wow", eyes="wide", look=(1, 0.8), b=(80, 90))
    c.vig(0.4)


@shot("c11")
def c11(c):
    """the papers climb from hand to hand"""
    h_ = c.w("Hitler", d=4)
    c.ground("parch")
    c.cam(960, 560, c.lin(1.0, 1.04))
    P = [(230, 1010), (640, 850), (1050, 690), (1500, 560)]
    M = [FISH, Doll(coat="suit", coatc=(50, 50, 58), hat="fedora", hatc=(50, 48, 54), glasses=True), Doll(coat="uniform", coatc=(96, 106, 96), hat="officer", hatc=(96, 106, 96), band=(50, 56, 50)), FUHRER]
    seg = max(0.3, (h_ - 0.4) / 3)
    for i, (p, d) in enumerate(zip(P, M)):
        c.line([(p[0] - 200, p[1]), (p[0] + 210, p[1]), (p[0] + 210, 1300), (p[0] - 200, 1300)], INK, 8, closed=True, fill=((200, 170, 120), (186, 154, 104), (172, 138, 90), (158, 122, 78))[i])
        g = d.draw(c, p[0], p[1], 470, face="flat" if c.t < i * seg + 0.3 else "wow", eyes="wide" if c.t > i * seg + 0.3 else "open", look=(0, 0.6))
        if i == 3:
            m = g["mouth"]
            c.line([(m[0] - 10, m[1] - 28), (m[0] + 10, m[1] - 28), (m[0] + 8, m[1] - 16), (m[0] - 8, m[1] - 16)], (40, 30, 28), 4, closed=True, fill=(40, 30, 28))
    k = min(2, int(c.t / seg))
    q = c.k(k * seg, seg * 0.85, "io")
    a, b = P[k], P[k + 1]
    put(c, "letter", a[0] + (b[0] - a[0]) * q, a[1] - 230 + (b[1] - a[1]) * q - 190 * math.sin(math.pi * q), 170, rot=360 * q * 0, arg="Top Secret", sfx=False)
    for i in range(3):
        c.sfx("whoosh", i * seg, -9, p=1 + i * 0.1)


@shot("c12")
def c12(c):
    g = c.w("Greece", d=2.4)
    v = med(c, (12, 45, 1.15), (15, 43, 1.35))
    A, B = v(6, 47.5), v(22, 39.6)
    P = geo.arc(A, B, -0.2, 80)
    c.marker(P, 0.2, max(0.4, g - 0.3), RED, 14)
    for i in range(6):
        q = min(1, max(0, (c.t - 0.2) / max(0.4, g - 0.3) - i * 0.10))
        p = P[int(79 * ease(q, "io"))]
        if q > 0:
            put(c, "tank", p[0], p[1] - 24, 190, rot=c.wob(2, 5, i, 2), sfx=False)
    c.text("Greece", B[0] + 230, B[1], 100, INK, "S", g, shadow=0)
    S = v(14.2, 37.5)
    c.text("Sicily", S[0] - 40, S[1] + 90, 80, INK, "S", shadow=0)
    c.sfx("tanks", 0.2, -5, dur=c.T - 0.3)


@shot("c13")
def c13(c):
    m = c.w("Mincemeat", d=2.2)
    r = c.w("rod", d=3.3)
    if c.t < m - 0.1:
        c.photo("churchill5", 0.5, 0.35, 1.0, z1=1.12, t1=m, sat=0)
        c.vig(0.45)
        c.cap("Winston Churchill, London", 0.3)
        c.old(0.6, 0.25)
    else:
        c.ground("paper")
        c.cam(960, 540, c.lin(1.0, 1.05, m))
        c.line([(260, 180), (1660, 180), (1660, 900), (260, 900)], (90, 80, 60), 5, 1, 0.4, closed=True, fill=(240, 226, 180))
        c.text("TELEGRAM", 960, 280, 90, (90, 80, 60), "T", shadow=0)
        c.text("MINCEMEAT SWALLOWED", 960, 470, 104, INK, "T", m, shadow=0, pop=False)
        c.text("ROD, LINE AND SINKER.", 960, 640, 104, INK, "T", r, shadow=0, pop=False)
        c.sfx("type", m, -5, dur=1.0)
        c.sfx("type", r, -5, dur=0.9)
        put(c, "fish", 1480, 800, 330, t0=r + 0.5, rot=-10)


@shot("c14")
def c14(c):
    n = c.w("hundred", d=0.8)
    if c.t < c.T * 0.6:
        c.photo("husky", 0.5, 0.5, 1.02, z1=1.14, sat=0)
        c.vig(0.4)
        c.text(c.count(0, 160000, n, 1.0), 960, 220, 260, WHT, "A", n)
        c.old(1.0, 0.25)
    else:
        t = c.T * 0.6
        v = med(c, (14, 37, 2.2), (14.4, 37.2, 2.7), t)
        for i in range(9):
            q = c.k(t + i * 0.05, 0.6, "out")
            a, b = v(11.5 + i * 0.55, 34.6), v(13.4 + i * 0.22, 36.9 + 0.05 * (i % 3))
            put(c, "warship", a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, 190, sfx=False)
        x, y = v(14.2, 37.6)
        c.text("Sicily", x, y - 30, 120, INK, "S", shadow=0)


@shot("c15")
def c15(c):
    f = c.w("fewer", d=0.6)
    c.ground("paper")
    c.cam(960, 560, c.lin(1.0, 1.06))
    ST = Doll(coat="uniform", coatc=(104, 112, 104), hat="helmet", hatc=(84, 90, 84))
    for i in range(8):
        if i in (2, 5):
            ST.draw(c, 190 + i * 220, 1050, 620, face="wow", eyes="wide", look=(1 if i == 2 else -1, 0))
        else:
            x = 190 + i * 220
            c.line(curve([(x - 80, 1050), (x - 88, 700), (x - 60, 480), (x + 60, 480), (x + 88, 700), (x + 80, 1050)], 5), (150, 144, 130), 6, 0.6, closed=True)
            c.text("?", x, 780, 130, (150, 144, 130), "A", shadow=0)
    c.text("where is everybody?", 960, 200, 110, INK, "M", f, shadow=0)


@shot("c16")
def c16(c):
    c.photo("husky2", 0.5, 0.5, 1.02, z1=1.12, sat=0, dim=0.15)
    c.vig(0.5)
    c.old(0.9, 0.2)


@shot("c17")
def c17(c):
    g = c.w("Glyndwr", d=4.6)
    r = c.w("real", d=3.2)
    c.photo("martin_grave", 0.5, 0.45, 1.0, z1=1.35, kind="io", sat=0.85)
    c.vig(0.45)
    c.cap("Huelva, Spain", 0.2, pin=True, t1=r)
    if c.t > g - 0.1:
        c.base(0.8, 420)
        c.text("Glyndwr Michael", 960, 900, 150, WHT, "S", g, pop=False, d=0.8)
        c.text("1909 – 1943", 960, 1010, 70, (220, 220, 214), "SR", g + 0.4, pop=False, d=0.8)
