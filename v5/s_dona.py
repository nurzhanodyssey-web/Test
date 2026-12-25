"""10. The Donation of Constantine"""
import math

import geo
from doll import SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put

POPE = Doll(coat="robe", coatc=(250, 246, 236), hat="mitre", beard=(230, 228, 222))
EMP = Doll(coat="robe", coatc=(130, 40, 120), hat="wreath", hairc=(150, 110, 70), skin=(246, 206, 170))
KINGS = [Doll(coat="robe", coatc=(60, 90, 160), hat="crown", beard=(120, 80, 50)), Doll(coat="robe", coatc=(150, 50, 50), hat="crown", beard=(200, 190, 180)), Doll(coat="robe", coatc=(70, 120, 80), hat="crown", stache=(90, 60, 40))]
VALLA = Doll(coat="robe", coatc=(120, 30, 40), hat="flatcap", hatc=(120, 30, 40), hairc=(90, 70, 60))


@shot("n1")
def n1(c):
    p = c.w("popes", d=1.6)
    d = c.w("document", d=3.2)
    if c.t < p - 0.1:
        c.photo("fr_vault", 0.5, 0.5, 1.05, z1=1.14, t1=p, sat=0.9)
        c.vig(0.45)
        c.cap("painted in Rome, 1246", 0.2)
    else:
        c.ground("red")
        c.cam(960, 520, c.lin(1.0, 1.08, p))
        h = POPE.draw(c, 960, 1330, 900, face="smile", eyes="lazy", a=(20, 10), b=(100, 160))
        if c.t > d - 0.8:
            put(c, "scroll", h["b"][0] + 20, h["b"][1] - 40, 330, rot=c.wob(4, 0.9, step=3) + 6, t0=d - 0.8)
            c.sfx("choir", d - 0.6, -8)


@shot("n2")
def n2(c):
    k = c.w("Constantine", d=2.1)
    c.photo("colossus", 0.5, 0.35, 1.05, z1=1.2, sat=0.75)
    c.vig(0.45)
    c.cap("Emperor Constantine, 4th century", k - 0.4)


@shot("n3")
def n3(c):
    u = c.w("cured", d=1.5)
    if c.t < u - 0.1:
        c.photo("fr_lep", 0.5, 0.62, 1.15, z1=1.35, fx1=0.42, t1=u, sat=0.95)
        c.vig(0.4)
        c.arrow(690, 330, 1.2, 0.4)
    else:
        c.photo("fr_baptism", 0.5, 0.5, 1.02, z1=1.14, t0=u - 0.1, ev=0.35)
        c.vig(0.4)
        c.text("clean!", 1500, 260, 130, WHT, "M", u + 0.4, rot=-8)
        c.sfx("sparkle", u, -8)


@shot("n4")
def n4(c):
    """the map is given away piece by piece"""
    r, i, w = c.w("Rome", d=2.0), c.w("Italy", d=2.7), c.w("whole", d=3.7)
    c.tr("punch")
    if c.t < r - 0.5:
        c.photo("fr_crown", 0.5, 0.45, 1.0, z1=1.12, t1=r, ev=0.2)
        c.vig(0.4)
        c.cap("the emperor says thank you", 0.2)
        return
    west = ("France", "Spain", "Portugal", "United Kingdom", "Switzerland", "Belgium", "Netherlands", "Luxembourg", "Austria", "Slovenia", "Croatia", "Bosnia and Herz.", "Morocco", "Algeria", "Tunisia", "Hungary", "Malta", "Andorra")
    f = ()
    if c.t > i:
        f += (("Italy", (206, 52, 48)),)
    if c.t > w:
        f += tuple((n, (206, 52, 48)) for n in west)
    v = geo.View(c, geo.mp(-24, 52, 41, 3400, 1900, "sepia", f), (12.5, 42, 2.2), (12, 41, 1.0), i + 0.2, w + 0.3)
    x, y = v(12.5, 41.9)
    c.circle(x, y, 90, 70, r, 0.25, w=12)
    c.text("Rome", x + 190, y + 10, 90, INK if c.t < w else WHT, "S", r, shadow=0)
    if c.t > w:
        c.text("yours.", 1560, 880, 130, RED, "M", w + 0.5, shadow=0, rot=-5)
    c.sfx("thud", i, -4)
    c.sfx("thud", w, -2)


@shot("n5")
def n5(c):
    """a restaurant bill"""
    t = c.w("tip", d=1.4)
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.08))

    def bill(d, z, im):
        w, h = 640, 880
        d.text((w / 2 * z, 90 * z), "Trattoria Roma", font=font("SI", 62 * z), fill=(40, 40, 46), anchor="mm")
        d.line((50 * z, 150 * z, 590 * z, 150 * z), fill=(40, 40, 46), width=3 * z)
        for i, (a, b) in enumerate((("1 miracle", "0.00"), ("1 baptism", "0.00"), ("water", "0.00"))):
            d.text((60 * z, (200 + i * 74) * z), a, font=font("T", 42 * z), fill=(60, 60, 66))
            d.text((580 * z, (200 + i * 74) * z), b, font=font("T", 42 * z), fill=(60, 60, 66), anchor="ra")
        d.line((50 * z, 450 * z, 590 * z, 450 * z), fill=(40, 40, 46), width=3 * z)
        d.text((60 * z, 500 * z), "tip:", font=font("T", 60 * z), fill=(40, 40, 46))
    c.sheet(sheet("bill", 640, 880, bill, (250, 248, 240), 0.012), 960, 560, 1.12, -3, t0=0.02, frm=(0, 900))
    c.note("half of Europe", 965, 800, t - 0.15, 84, col=(30, 50, 150), rot=-6, cps=34)
    c.sfx("scribble", t - 0.15, -4, dur=0.5)


@shot("n6")
def n6(c):
    w = c.w("waved", d=1.4)
    c.ground("parch")
    c.cam(960, 560, c.lin(1.0, 1.05))
    h = POPE.draw(c, 430, 1250, 880, face="open" if c.t > w else "flat", eyes="open", look=(1, 0), b=(110 + c.wob(16, 2.4, step=2), 150 + c.wob(20, 2.4, step=2)) if c.t > w - 0.2 else (40, 60))
    put(c, "scroll", h["b"][0] + 30, h["b"][1] - 60, 260, rot=c.wob(16, 2.4, step=2) + 10)
    for i, k in enumerate(KINGS):
        s = c.k(w + 0.1 + i * 0.1, 0.4, "io")
        k.draw(c, 1060 + i * 300, 1130 + 150 * s, 760, face="flat" if s < 0.5 else "sad", eyes="open" if s < 0.5 else "closed", tilt=10 * s)


@shot("n7")
def n7(c):
    l = c.w("Lorenzo", d=2.4)
    t = c.w("something", d=3.8)
    if c.t < l - 0.5:
        c.ground("parch")
        c.slam("1440", 960, 520, 420, INK, c.w("1440", d=0.4), shadow=0)
    elif c.t < t - 0.1:
        c.photo("valla", 0.5, 0.34, 1.0, z1=1.18, t0=l - 0.5)
        c.vig(0.4)
        c.cap("Lorenzo Valla, scholar", l)
        c.old(0.4, 0.2)
    else:
        c.fill((8, 6, 6))
        c.cam(960, 470, c.lin(1.05, 1.25, t))
        VALLA.draw(c, 960, 1280, 1040, face="side", eyes="lazy")
        put(c, "pen", 1340, 700, 330, rot=c.wob(3, 1))
        c.spot(960, 430, 560, 0.85, 0.7)
        c.sfx("thunder", t, -5)


@shot("n8")
def n8(c):
    g = c.w("grammar", d=0.8)
    c.tr("red")
    c.ground("desk")
    c.cam(960, 540, c.lin(1.1, 1.22))
    put(c, "scroll", 960, 560, 700)
    c.text("ABC", 1560, 300, 130, WHT, "M", 99)
    c.stamp("GRAMMAR?", 960, 520, g - 0.05, 200, -10)
    c.shake(g + 0.08, 20)


LAT = ("Constantinus imperator", "concedimus papae Romam", "et omnes provincias", "cum satrapis nostris", "in perpetuum. Vale.")


def latin(d, z, im):
    for i, s in enumerate(LAT):
        d.text((70 * z, (80 + i * 128) * z), s, font=font("G", 74 * z), fill=(70, 44, 26))


@shot("n9")
def n9(c):
    w = c.w("wrong", d=0.9)
    q = c.w("century", d=2.8)
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.06))
    c.sheet(sheet("latin", 1060, 760, latin, (238, 214, 160), 0.03), 960, 550, 1.18, -1)
    X0 = 960 - 530 * 1.18
    for i, (row, a, b) in enumerate(((0, 70, 780), (1, 70, 560), (3, 180, 520), (4, 70, 480))):
        y = 550 - 380 * 1.18 + (80 + row * 128 + 66) * 1.18
        c.strike(X0 + a * 1.18, X0 + b * 1.18, y - 30, w - 0.35 + i * 0.22, 0.16, RED, 11)
    c.note("satraps? in Rome??", 1320, 818, w + 0.7, 54, cps=40)
    c.stamp("F", 1480, 380, q, 330, -12)


@shot("n10")
def n10(c):
    n = c.w("Napoleon", d=1.5)
    s = c.w("sent", d=2.9)

    def nap(d, z, im):
        d.text((70 * z, 70 * z), "Waterloo, 1815", font=font("SI", 40 * z), fill=(60, 50, 40))
        d.text((70 * z, 160 * z), "My dear Josephine,", font=font("C", 76 * z), fill=(40, 34, 60))
        d.text((70 * z, 270 * z), "today did not go well.", font=font("C", 76 * z), fill=(40, 34, 60))
        d.text((70 * z, 380 * z), "Kisses, Napoleon", font=font("C", 76 * z), fill=(40, 34, 60))
    c.ground("desk")
    q = c.k(s - 0.1, 0.4, "io")
    c.cam(960, 540 + 200 * q, 1.0 + 0.5 * q)
    c.sheet(sheet("nap", 900, 660, nap, (244, 230, 192), 0.03), 960, 550, 1.3, -2, t0=0.02, frm=(0, 900))
    c.text("Sent from my iPhone", 690, 850, 58, (120, 120, 126), "I", s, shadow=0, rot=-2, cue="msg")


@shot("n11")
def n11(c):
    f = c.w("four", d=1.3)
    c.ground("parch")
    c.cam(960, 560, c.lin(1.0, 1.05))
    c.marker([(240, 620), (1720, 620)], 0.05, 0.6, (90, 60, 40), 10)
    for x, y, s, t0 in ((420, 337, "the emperor dies", 0.3), (1420, 750, "the letter is written", f)):
        if c.t > t0:
            c.line([(x, 586), (x, 654)], (90, 60, 40), 10)
        c.text(str(y) if y == 337 else "~750", x, 730, 100, INK, "S", t0, shadow=0)
        c.text(s, x, 840, 60, INK if y == 337 else RED, "SI", t0 + 0.05, shadow=0)
    EMP.draw(c, 420, 580, 400, face="flat" if c.t < 0.8 else "sad", eyes="open" if c.t < 1.0 else "closed")
    if c.t > f - 0.1:
        Doll(coat="monk", coatc=(110, 80, 56), hair="monk").draw(c, 1420, 580, 400, face="side", eyes="lazy", b=(50, 90), look=(-1, 0))
        put(c, "pen", 1560, 420, 130, rot=c.wob(9, 3))
    c.text("400 years", 920, 540, 110, RED, "M", f + 0.5, shadow=0)
