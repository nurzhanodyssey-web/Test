"""4. The Turk: the chess machine with a man inside"""
import math

import geo
from doll import SK, SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, font, shot  # noqa: F401
from props import GOLD, put
from s_hook import TURK

KEMP = Doll(coat="jacket", coatc=(60, 90, 84), hair="wig", hairc=(226, 222, 212), shirt=(222, 196, 130), pants=(226, 220, 200), tie=(250, 250, 250))
EMPRESS = Doll(coat="gown", coatc=(90, 120, 190), hat="crown", girl=True, hair="wig", hairc=(230, 224, 214), fat=1.2)
NAP = Doll(coat="uniform", coatc=(34, 54, 110), hat="bicorne", hatc=(30, 30, 36), pants=(240, 238, 228), hairc=(70, 48, 34))
FRANK = Doll(coat="jacket", coatc=(120, 86, 60), hair="long", hairc=(190, 184, 176), glasses=True, shirt=(210, 200, 170), tie=(250, 250, 250), fat=1.15)
MASTER = Doll(coat="shirt", coatc=(246, 246, 240), hairc=(100, 62, 36), pants=(110, 90, 70), stache=(100, 62, 36))


def machine(c, x, y, w=900, o=None, face="flat", eyes="open", look=(0, 0), b=(20, 60), a=(20, 60), tilt=0):
    """the Turk behind his box; (x, y) = middle of the floor line. Returns the Turk's hand positions"""
    h = TURK.draw(c, x, y - w * 0.50, w * 0.56, face=face, eyes=eyes, look=look, a=a, b=b, tilt=tilt)
    put(c, "cabinet", x, y, w, ay=1.0, arg=o, sfx=False)
    return h


@shot("t1")
def t1(c):
    r = c.w("rolls", d=2.6)
    e = c.w("empress", d=4.8)
    if c.t < r - 0.6:
        c.photo("schon", 0.5, 0.45, 1.05, z1=1.14, sat=0.6)
        c.vig(0.45)
        c.cap("Vienna, 1770", 0.08, pin=True)
        c.old(0.4, 0.45)
    else:
        t = r - 0.6
        c.ground("red")
        c.cam(960, 560, c.lin(1.0, 1.05, t))
        q = c.k(t, 1.5, "out")
        x = -500 + 1180 * q
        KEMP.draw(c, x - 520, 1020, 700, walk=2.4 if q < 0.97 else None, a=(20, 40), b=(80, 90), face="grin")
        put(c, "cabinet", x, 1040, 800, ay=1.0)
        c.sfx("roll", t, -8, dur=1.4)
        EMPRESS.draw(c, 1580, 1060, 830, face="smile" if c.t < e else "wow", eyes="open" if c.t < e else "wide", look=(-1, 0.3))


@shot("t2")
def t2(c):
    m = c.w("mechanical", d=1.4)
    b = c.w("chessboard", d=3.4)
    c.ground("red")
    c.cam(960, 560, c.lin(1.0, 1.12))
    q = c.k(m - 0.2, 0.45, "bounce")
    if c.t > m - 0.2:
        TURK.draw(c, 960, 690 - 900 * (1 - q), 470, face="flat", eyes="open", a=(20, 60), b=(20, 60))
        c.sfx("thud", m + 0.05, -5)
    put(c, "cabinet", 960, 1070, 820, ay=1.0)
    if c.t > b - 0.1:
        put(c, "board", 960, 545, 300, t0=b - 0.1, how="drop", ky=0.30)
        c.arrow(1140, 520, 1.0, b + 0.2, 70)


@shot("t3")
def t3(c):
    o = c.w("doors", d=1.1)
    n = c.w("Nothing", d=1.8)
    c.ground("red")
    c.cam(960, 560 if c.t < n else 560 + 180 * c.k(n, 0.35), c.lin(1.0, 1.0) if c.t < n else c.lin(1.0, 1.8, n, n + 0.35, "out"))
    machine(c, 960, 1070, 820, 1 if c.t > o else None)
    c.sfx("creak", o - 0.1, -6)
    if c.t > n:
        for i, (x, y, r, s) in enumerate(((700, 740, 170, 1), (800, 850, 130, -1.3), (980, 720, 150, 1.1), (1090, 830, 170, -1), (1220, 720, 140, 1.4))):
            put(c, "gear", x, y, r, rot=s * c.t * 90, sfx=False)
        c.sfx("gears", n, -8, dur=c.T - n)


@shot("t4")
def t4(c):
    k = c.w("key", d=1.3)
    c.ground("red")
    c.cam(960, 590, c.lin(1.0, 1.08))
    machine(c, 800, 1070, 820, eyes="closed" if c.t < c.T - 0.35 else "wide")
    h = KEMP.draw(c, 1520, 1080, 760, flip=True, face="grin", b=(80, 90))
    put(c, "key", 1260, 800, 300, rot=c.t * 420, ky=math.cos(c.t * 7) * 0.5 + 0.6)
    c.sfx("ratchet", 0.2, -4, dur=c.T - 0.4)


@shot("t5")
def t5(c):
    w = c.w("winning", d=2)
    c.ground("green")
    c.cam(960, 560, c.lin(1.0, 1.04))
    q = c.wob(1, 1.1, step=3)
    h = machine(c, 960, 1090, 830, look=(0.5 * q, 0.8), b=(40 + 20 * q, 70 + 20 * q), eyes="open")
    n = int((c.t - 0.2) / 0.36)
    for i in range(6):
        x = 610 + i * 140
        dead = c.t > w - 0.2 + i * 0.07
        put(c, "pawn", x, 566, 74, ay=1.0, rot=82 if dead else 0, sfx=False)
        if dead:
            c.sfx("click", w - 0.2 + i * 0.07, -12)
    for i in range(5):
        c.sfx("click", 0.25 + i * 0.3, -10, pan=-0.4 + i * 0.2)
    c.slam("CHECKMATE", 960, 140, 190, YEL, w)


@shot("t6")
def t6(c):
    a = c.w("toured", d=1.7)
    e = c.w("eighty", d=3.0)
    if c.t < a - 0.1:
        c.photo("turk2", 0.5, 0.4, 1.0, z1=1.12, t1=a)
        c.vig(0.45)
        c.slam("THE TURK", 960, 890, 190, WHT, c.w("Turk", d=1.0))
        c.old(0.5)
    else:
        m = geo.mp(-100, 40, 42, 3400, 1900, "sepia")
        v = geo.View(c, m, (-30, 44, 1.08), (-30, 44, 1.14), a)
        S = [(16.4, 48.2), (2.35, 48.9), (-0.1, 51.5), (4.9, 52.4), (12.4, 51.3), (-74, 40.7), (-71, 42.4), (-75.2, 39.9)]
        P = [v(*p) for p in S]
        for i in range(len(P) - 1):
            c.marker(geo.arc(P[i], P[i + 1], 0.2 if i != 4 else -0.18), a + i * 0.26, 0.26, RED, 9)
        for i, p in enumerate(P):
            if c.t > a + i * 0.26:
                c.line([(p[0] - 1, p[1]), (p[0] + 1, p[1])], INK, 26)
                c.line([(p[0] - 1, p[1]), (p[0] + 1, p[1])], WHT, 14)
        c.text(c.count(0, 84, a, e - a + 0.6) + " years on tour", 960, 960, 130, INK, "A", a + 0.05, shadow=0)


@shot("t7")
def t7(c):
    b = c.w("Benjamin", d=1.0)
    if c.t < b + 0.5:
        c.photo("franklin", 0.5, 0.3, 1.0, z1=1.15)
        c.vig(0.45)
        c.cap("Benjamin Franklin", b)
    else:
        c.ground("green")
        h = FRANK.draw(c, 960, 1210, 960, face="angry", eyes="lazy")
        c.stamp("LOST", 1390, 480, b + 0.6, 220, -10)


@shot("t8")
def t8(c):
    n = c.w("Napoleon", d=0.8)
    ch = c.w("cheated", d=2.6)
    if c.t < ch - 0.55:
        c.photo("napoleon", 0.52, 0.185, 1.25, z1=1.45)
        c.vig(0.4)
        c.cap("Napoleon Bonaparte", n)
    else:
        t = ch - 0.55
        c.ground("blue")
        c.cam(960, 420, c.lin(1.1, 1.3, t))
        h = NAP.draw(c, 960, 1240, 980, face="side", eyes="lazy", look=(1 if c.t > ch else -1, 0), b=(58, 20 + 40 * c.k(ch, 0.25)))
        put(c, "king", h["b"][0] + 10, h["b"][1] - 10, 120, rot=20)
        c.sfx("sneak", t, -8)


def duel(c, zoom=(1.0, 1.05), f1="flat", f2="side", e2="open", b2=(30, 60), a1=(20, 60), look=(1, 0.4), board=True):
    c.ground("blue")
    c.cam(960, 560, c.lin(*zoom))
    h = TURK.draw(c, 480, 1140, 900, face=f1, eyes="open", look=look, b=a1, a=(14, 10))
    g = NAP.draw(c, 1440, 1140, 860, face=f2, eyes=e2, look=(-1, 0.4), a=b2, b=(14, 10))
    c.line([(640, 860), (1280, 860), (1280, 910), (640, 910)], INK, 8, closed=True, fill=(150, 96, 56))
    for x in (690, 1230):
        c.line([(x, 914), (x, 1200)], INK, 34)
        c.line([(x, 914), (x, 1200)], (120, 76, 46), 20)
    return h, g


@shot("t9")
def t9(c):
    p = c.w("put", d=1.5)
    q = c.k(p - 0.1, 0.5, "io")
    h, g = duel(c, a1=(62, 76 - 14 * math.sin(math.pi * q)), f2="grin" if c.t < p else "flat", e2="lazy")
    x = 1130 - 260 * q
    put(c, "king", x, 860 - 120 * math.sin(math.pi * q), 110, ay=1.0)
    for x in (720, 800, 1210):
        put(c, "pawn", x, 860, 60, ay=1.0)
    c.text("1", 960, 220, 260, WHT, "A", 0.02)
    c.sfx("click", p + 0.4, -4)


@shot("t10")
def t10(c):
    p = c.w("took", d=1.4)
    c.tr("left")
    q = c.k(p, 0.4, "io")
    h, g = duel(c, a1=(62, 76 + 50 * q), f2="wow" if c.t > p + 0.1 else "grin", e2="wide" if c.t > p + 0.1 else "lazy", f1="flat")
    if q < 0.02:
        put(c, "king", 1100, 860, 110, ay=1.0)
    else:
        put(c, "king", h["b"][0] + 6, h["b"][1] - 40 + 60, 110, ay=1.0, rot=-20 * q)
    for x in (720, 800, 1210):
        put(c, "pawn", x, 860, 60, ay=1.0)
    c.text("2", 960, 220, 260, WHT, "A", 0.02)
    c.bubble("Hey!", 1650, 180, p + 0.35, 84, to=(1500, 330))


@shot("t11")
def t11(c):
    s = c.w("swept", d=1.4)
    c.tr("left")
    u = c.t - s
    k = c.k(s, 0.16, "io")
    h, g = duel(c, a1=(40 + 60 * k, 60 + 36 * k), f1="angry", f2="wow" if u > 0 else "grin", e2="wide" if u > 0 else "lazy")
    c.text("3", 960, 220, 260, WHT, "A", 0.02)
    for i, (n, x, w) in enumerate((("king", 1100, 110), ("pawn", 720, 60), ("pawn", 800, 60), ("pawn", 900, 60), ("king", 1000, 100), ("pawn", 1210, 60))):
        if u < 0.05:
            put(c, n, x, 860, w, ay=1.0)
        else:
            v = u - 0.05
            put(c, n, x + (500 + 160 * i) * v, 800 - (700 + 110 * (i % 3)) * v + 1500 * v * v, w, rot=(400 + 90 * i) * v, sfx=False)
    c.sfx("crash", s + 0.05, -3)
    c.shake(s + 0.05, 20)


@shot("t12")
def t12(c):
    m = c.w("There", d=1.8)
    if c.t < m:
        c.ground("black")
        c.cam(960, 560, c.lin(1.0, 1.06, 0, m))
        machine(c, 960, 1070, 820)
        c.text("HOW?", 420, 330, 200, WHT, "A", c.w("how", d=0.4), rot=-8)
        c.vig(0.6)
    else:
        z = c.lin(1.0, 1.22, m)
        q = c.lin(0.0, 1.0, m)
        c.photo("turk3", 0.5, 0.62, 1.0, fx1=0.56, fy1=0.66, z1=1.22, t0=m)
        c.vig(0.4)
        c.arrow(960 + (0.615 - 0.5 - 0.06 * q) * 1920 * z, 540 + (0.55 - 0.62 - 0.04 * q) * 1749 * z, 1.5, m + 0.35)
        c.cap("drawing from 1789", m + 0.1)
        c.old(0.4)


@shot("t13")
def t13(c):
    """cut through the box: the seat slides from one side to the other"""
    o1 = c.w("one", d=2.0)
    o2 = c.w("slid", d=3.4)
    c.ground("blue")
    c.cam(960, 600, c.lin(1.0, 1.06))
    x0, x1, y0, y1 = 260, 1660, 330, 980
    c.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], INK, 14, closed=True, fill=(62, 46, 40))
    c.line([(x0 + 30, y1 - 70), (x1 - 30, y1 - 70)], (170, 180, 190), 18)
    q = c.k(o2 - 0.15, 0.55, "io") if c.t > o1 else 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, (c.t - 0.7) / 0.7))) if c.t < 1.4 else 1 - c.k(1.4, 0.4, "io")
    x = 620 + 680 * q
    MASTER.draw(c, x, y1 - 96, 540, face="wow" if 0.02 < q < 0.98 else "smile", eyes="open", look=(1 if q < 0.5 else -1, 0), a=(30, 90), b=(30, 90))
    put(c, "stool", x, y1 - 150, 330)
    if o1 - 0.1 < c.t:                                                   # left door opens: nothing but gears, he is on the right
        d = c.k(o2 + 0.1, 0.25)
        for i, (gx, gy, r) in enumerate(((420, 520, 190), (570, 660, 170), (430, 800, 180))):
            if d > 0:
                put(c, "gear", gx, gy, r * d, rot=c.t * 80 * (-1) ** i, sfx=False)
    for k, (dx, op) in enumerate(((x0, c.k(o2 + 0.1, 0.3)), (960, 0.0))):
        w = 700 * (1 - 0.86 * op)
        if c.t > o1 - 0.3 and k == 0 or c.t > o1 - 0.3:
            c.line([(dx, y0), (dx + w, y0), (dx + w, y1), (dx, y1)], INK, 10, 0.55 if op < 0.5 else 1, closed=True, fill=(176, 116, 68))
    c.text("side view", 960, 200, 70, WHT, "M", 0.1, shadow=0)
    c.sfx("slide", o2 - 0.15, -4)


@shot("t14")
def t14(c):
    g = c.w("guy", d=2.6)
    i = c.w("intelligence", d=1.4)
    c.ground("black" if c.t < g - 0.2 else "yellow")
    c.cam(960, 560, c.lin(1.0, 1.1))
    if c.t < g - 0.2:
        machine(c, 960, 1080, 660)
        c.text("ARTIFICIAL INTELLIGENCE", 960, 190, 140, (90, 220, 255), "D", i - 0.5)
        c.vig(0.5)
    else:
        h = MASTER.draw(c, 960, 1000, 680, face="smile", b=(130, 160 + c.wob(14, 2.4, step=3)))
        put(c, "cabinet", 960, 1150, 820, ay=1.0)
        c.text("A guy in a box", 960, 170, 150, INK, "M", g, shadow=0)
