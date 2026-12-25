"""Video 5, opening: the claim in the first second, then a cut on every idea"""
import math

import geo
from doll import CAPONE, DEALER, LUSTIG, MACG, SK2, Doll, curve  # noqa: F401
from flat import BLK, BLU, GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put

TURK = Doll(coat="robe", coatc=(196, 48, 44), hat="turban", hatc=(250, 250, 250), stache=(40, 30, 26), skin=SK2)
FUHRER = Doll(coat="uniform", coatc=(118, 100, 74), hair="side", hairc=(40, 30, 28), hat=None, stache=None)
MARTIN = Doll(coat="uniform", coatc=(92, 90, 60), hat="officer", hatc=(98, 96, 66), band=(70, 68, 48))


def idcard(d, z, im):
    w, h = 760, 480
    d.rectangle((14 * z, 14 * z, (w - 14) * z, (h - 14) * z), outline=(60, 70, 60), width=3 * z)
    d.text((40 * z, 40 * z), "NAVAL IDENTITY CARD", font=font("S", 38 * z), fill=(40, 48, 44))
    d.line((40 * z, 92 * z, 720 * z, 92 * z), fill=(60, 70, 60), width=3 * z)
    d.rectangle((44 * z, 120 * z, 300 * z, 440 * z), fill=(178, 182, 172))
    d.ellipse((116 * z, 170 * z, 228 * z, 300 * z), fill=(46, 48, 50))                 # nobody's face: only a shape
    d.pieslice((66 * z, 310 * z, 278 * z, 570 * z), 180, 360, fill=(46, 48, 50))
    d.rectangle((30 * z, 441 * z, 310 * z, 466 * z), fill=(226, 224, 206))
    for i, (a, b) in enumerate((("Surname", "MARTIN"), ("Names", "William"), ("Rank", "Captain (Acting Major)"), ("Ship", "H.Q. Combined Operations"))):
        d.text((330 * z, (122 + i * 76) * z), a, font=font("SI", 22 * z), fill=(96, 100, 96))
        d.text((330 * z, (146 + i * 76) * z), b, font=font("T", (30 if i > 1 else 36) * z), fill=(30, 34, 60))


def card():
    return sheet("idcard", 760, 480, idcard, (226, 224, 206), 0.02, 0.5)


def crossbg(c, col="paper", sp=0.02):
    c.ground(col)
    c.cam(960, 540, c.lin(1.0, 1.0 + sp * c.T * 1.6))


@shot("h1")
def h1(c):
    s = c.w("sold", d=1.4)
    c.ground("paper")
    c.cam(960, 540, c.lin(1.0, 1.10))
    c.slam("1925", 1360, 330, 380, INK, 0.0, shadow=0.0)
    c.cut("lustig", 600, 1110, 960, rot=c.wob(0.8, 0.9, step=2))
    c.stamp("SOLD", 1360, 700, s, 230, -8)
    c.shake(s + 0.12, 20)
    c.old(0.6, 0.30)


@shot("h2")
def h2(c):
    c.tr("punch")
    c.photo("eiffel", 0.5, 0.42, 1.12, fy1=0.36, z1=1.25, sat=0.25)
    c.vig(0.5)
    c.old(0.9, 0.7)
    c.tag("FOR SALE", 1040, 430, 0.18, 118)


@shot("h3")
def h3(c):
    n = c.w("own", d=0.6)
    c.ground("sky")
    c.cam(960, 560, c.lin(1.14, 1.04, kind="out"))
    put(c, "eiffel", 1350, 1100, 580, ay=1.0)
    h = LUSTIG.draw(c, 735, 1060, 720, a=(12, 8), b=(84, 96) if c.t < n else (60, 150), face="grin", eyes="open", look=(1, -0.3), tilt=4)
    c.text("the owner", 372, 235, 80, INK, "M", 0.06, shadow=0)
    c.arrow(560, 385, 0.9, 0.1, -48, col=(40, 40, 46))
    c.cross(372, 235, 125, n, 0.10)
    c.bubble("Shhh.", 1000, 190, n + 0.45, 70, to=(h["mouth"][0] + 40, h["mouth"][1]))


@shot("h4")
def h4(c):
    s = c.w("country", d=1.2)
    m = geo.mp(-112, -52, 14, 3000, 1700, "sepia")
    v = geo.View(c, m, (-80, 17, 1.25), (-84, 15.6, 2.1), 0, c.T)
    c.cut("macg", 520, 1120, 900, rot=c.wob(0.7, 0.9, step=2))
    x, y = v(-84.6, 15.4)
    c.circle(x, y, 190, 120, s - 0.5, 0.3, w=12)
    c.stamp("SOLD", x + 60, y + 10, s, 170, -8)
    c.shake(s + 0.12, 16)


@shot("h5")
def h5(c):
    c.tr("glitch")
    m = geo.mp(-112, -52, 14, 3000, 1700, "sepia")
    v = geo.View(c, m, (-84.6, 15.4, 2.6), (-84.6, 15.4, 3.0))
    x, y = v(-84.6, 15.4)
    e = c.w("exist", d=0.5)
    c.text("POYAIS", x, y, 150, INK, "S", shadow=0, a=1 - c.k(e, 0.12))
    c.text("???", x, y, 330, RED, "A", e + 0.08)


@shot("h6")
def h6(c):
    c.photo("turk1", 0.5, 0.42, 1.0, z1=1.22, fy1=0.36)
    c.vig(0.55)
    e = c.w("eighty", d=2.2)
    if c.t > e - 0.5:
        c.roof(0.75, 420)
        c.text(c.count(0, 84, e - 0.4, 0.9) + " years", 960, 150, 170, YEL, "A", e - 0.45)
    c.cap("chess robot, 1770", 0.2)
    c.old(0.6)


@shot("h7")
def h7(c):
    c.tr("punch")
    o = c.w("robot", d=0.8)
    c.ground("red")
    c.cam(960, 600, c.lin(1.08, 1.18))
    if c.t > o:
        Doll(hair="short", coat="jacket", coatc=(60, 80, 110), hairc=(90, 60, 40)).draw(c, 960, 1130, 620, face="wow", eyes="wide", a=(150, 175), b=(150, 175))
    TURK.draw(c, 960, 560, 430, face="flat", eyes="open")
    put(c, "cabinet", 960, 850, 1040, arg=None if c.t < o else 1)
    if c.t > o:
        h = Doll(hair="short", coat="jacket", coatc=(60, 80, 110), hairc=(90, 60, 40)).draw(c, 740, 1040, 430 * c.k(o, 0.2, "back"), face="wow", eyes="wide", a=(24, 10), b=(120, 170))
        c.arrow(h["head"][0] + 190, h["head"][1] - 10, 1.0, o + 0.12, 68)


@shot("h8")
def h8(c):
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.08))
    a = c.w("Adolf", d=1.2)
    c.sheet(card(), 610, 560, 1.2, -5, t0=0.02, frm=(-300, 200))
    if c.t > a - 0.1:
        q = c.k(a - 0.1, 0.22, "out")
        P = lambda x0, y0, x1, y1: [(1430 + (x - 1430) * (1.5 - 0.5 * q) + (540 - y) * 0.07, 545 + (y - 545) * (1.5 - 0.5 * q) + (x - 1430) * 0.07) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]  # noqa: E731
        c.line(P(1150, 180, 1710, 910), WHT, 4, 1, 0.6, closed=True, fill=(250, 250, 248))
        c.line(P(1184, 214, 1676, 800), INK, 3, closed=True, fill=(150, 56, 46))
        g = FUHRER.draw(c, 1412, 882, 620, face="wow" if c.t > a + 0.3 else "flat", eyes="wide", tilt=4, look=(-1, 0.3))
        m = g["mouth"]
        c.line([(m[0] - 15, m[1] - 44), (m[0] + 15, m[1] - 44), (m[0] + 12, m[1] - 25), (m[0] - 12, m[1] - 25)], (40, 30, 28), 4, closed=True, fill=(40, 30, 28))
        c.line(P(1150, 802, 1710, 910), None, 0, 1, closed=True, fill=(250, 250, 248))
        c.line(P(1184, 798, 1676, 800), INK, 3)
        c.text("Berlin", 1408, 856, 78, (50, 50, 70), "C", a - 0.1, rot=4, shadow=0)
        c.sfx("print", a - 0.1, -3)
        c.marker([(1000, 470), (1070, 430), (1150, 450), (1200, 480)], a + 0.18, 0.2, RED, 13)
        c.arrow(1206, 486, 0.9, a + 0.34, -62)


@shot("h9")
def h9(c):
    c.tr("left")
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.10))
    b = c.w("believed", d=0.5)
    n = c.wob(7, 1.6, step=3) if c.t > b else 0
    h = FUHRER.draw(c, 960, 1240, 1060, a=(38, -120), b=(38, -120), face="wow" if c.t > b else "flat", eyes="wide", look=(0, 0.8), tilt=n)
    c.line([(h["mouth"][0] - 24, h["mouth"][1] - 62), (h["mouth"][0] + 24, h["mouth"][1] - 62), (h["mouth"][0] + 20, h["mouth"][1] - 34), (h["mouth"][0] - 20, h["mouth"][1] - 34)], (40, 30, 28), 6, closed=True, fill=(40, 30, 28))
    put(c, "letter", 960, 830, 430, rot=c.wob(1.5, 1.6, step=3), arg="Top Secret")
    c.bubble("Makes sense.", 1480, 260, c.w("every", d=1.0), 74, to=(1130, 340))


@shot("h10")
def h10(c):
    c.tr("red")
    c.ground("black")
    d = c.w("dead", d=1.0)
    c.cam(960, 540, c.lin(1.05, 1.16))
    c.sheet(card(), 960, 540, 1.5, -3)
    c.shade(0.35)
    c.stamp("ALREADY DEAD", 960, 560, d, 170, -9)
    c.shake(d + 0.12, 22)


@shot("h11")
def h11(c):
    """three liars crossed out, then the chart that goes up to a question mark"""
    b = c.w("biggest", d=1.7)
    if c.t < b:
        c.ground("white")
        for i, (n, x, t0) in enumerate((("lustig", 380, 0.0), ("macg", 960, 0.16), ("turkman", 1540, 0.32))):
            if n == "turkman":
                TURK.draw(c, x, 960, 760, face="flat")
            else:
                c.cut(n, x, 960, 760)
            c.cross(x, 560, 190, 0.35 + i * 0.22, 0.09)
    else:
        c.ground("parch")
        c.cam(960, 540, c.lin(1.25, 1.0, b, b + 0.5, "out"))
        c.marker([(150, 960), (1800, 960)], b - 0.3, 0.2, (90, 60, 40), 8, cue="q")
        hh = (110, 180, 240, 330, 420)
        for i, y in enumerate(hh):
            c.line([(230 + i * 240, 960), (230 + i * 240, 960 - y)], (90, 60, 40), 120)
        q = c.k(b + 0.12, 0.35, "out5")
        c.line([(1580, 960), (1580, 960 - 760 * q)], RED, 170)
        c.text("?", 1580, 560, 330, WHT, "A", b + 0.35)
        for i, (n, x) in enumerate((("L", 230), ("M", 470))):
            pass
        c.text("BIGGEST LIE", 760, 250, 170, RED, "A", c.w("lie", d=b + 0.4), shadow=0)


@shot("h12")
def h12(c):
    """a black shape in front of a light; the camera creeps closer"""
    k = c.w("know", d=1.6)
    c.fill((8, 8, 12))
    c.cam(960, 470, c.lin(1.0, 1.55, kind="in"))
    import numpy as np
    from flat import H, W
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = np.exp(-(((xx - 960) / 620) ** 2 + ((yy - 470) / 470) ** 2))[..., None]
    c.im += g * np.array([0.72, 0.10, 0.08], np.float32) * (0.9 + 0.1 * math.sin(c.t * 9))
    s = 1.0
    p = [(960 + 520 * s, 1300), (960 + 440 * s, 960), (960 + 330 * s, 850), (960 + 140 * s, 790), (960 + 128 * s, 700), (960 + 196 * s, 570), (960 + 214 * s, 420), (960 + 150 * s, 270)]
    c.line(curve(p + [(960, 215)] + [(1920 - x, y) for x, y in p[::-1]]), (0, 0, 0), 6, closed=True, fill=(0, 0, 0))
    bl = (c.t % 1.9) > 1.8
    for x in (890, 1030):
        c.line([(x - 26, 470), (x + 26, 470)], WHT, 4 if bl else 26)
    c.text("?", 960, 660, 200, WHT, "A", k)
    c.hud()
    c.vig(0.7)
