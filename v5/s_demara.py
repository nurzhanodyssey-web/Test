"""2. Ferdinand Demara: the doctor who wasn't"""
import math

import geo
from doll import CAPT, DEMARA, SAILOR, SK2, Doll  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put

SOLD = [Doll(hat="helmet", hatc=(92, 100, 72), coat="shirt", coatc=(112, 118, 86)), Doll(hat="helmet", hatc=(84, 92, 66), coat="shirt", coatc=(104, 110, 80), skin=SK2), Doll(hair="short", hairc=(30, 26, 26), coat="shirt", coatc=(120, 124, 92))]
DOC = DEMARA.w(hat="surgeon", coat="lab", coatc=(120, 190, 180), mask=True, tie=None, shirt=(120, 190, 180))
SCHOOL = Doll(coat="shirt", coatc=(200, 70, 60), hairc=(60, 40, 28), hat="flatcap", hatc=(80, 90, 120), fat=1.15)


def sea(c, y=760, col=(62, 118, 170), amp=9):
    """two rows of paper waves"""
    for k, (dy, cc) in enumerate(((0, col), (90, tuple(int(v * 0.8) for v in col)))):
        p = [(x, y + dy + amp * math.sin(x / 74 + c.t * 2.2 * (1 if k else -1) + k)) for x in range(-200, 2160, 24)]
        c.line(p + [(2160, 1500), (-200, 1500)], INK, 6, closed=True, fill=cc)


@shot("d1")
def d1(c):
    c.tr("left")
    m = geo.mp(108, 148, 37, 3000, 1700, "white", (("South Korea", (96, 170, 220)), ("North Korea", (226, 110, 96))))
    v = geo.View(c, m, (127, 37.5, 1.4), (127.4, 37.6, 2.5))
    x, y = v(127.4, 37.9)
    c.slam("1951", 420, 250, 300, INK, 0.0, shadow=0)
    c.text("Korea", x + 330, y - 40, 80, INK, "S", 0.25, shadow=0)
    c.circle(x, y, 210, 290, c.w("Korean", d=1.3), 0.35, w=13)
    c.vig(0.3)


@shot("d2")
def d2(c):
    p = c.w("picks", d=1.0)
    if c.t < p:
        c.photo("haida", 0.5, 0.5, 1.05, z1=1.14, sat=0.1)
        c.vig(0.5)
        c.cap("HMCS Haida, sister ship of HMCS Cayuga", 0.05, size=42)
        c.old(1.0, 0.45)
    else:
        c.ground("sky")
        c.cam(960, 560, c.lin(1.0, 1.08, p))
        bob = c.wob(10, 0.45)
        put(c, "warship", 520, 640 + bob, 1500)
        q = c.k(p, 1.5, "out")
        x = 1980 - 560 * q
        for i, s in enumerate(SOLD * 2):
            s.draw(c, x - 210 + i * 84, 860 - bob, 270, face=("sick", "sad", "flat")[i % 3], eyes=("closed", "open", "sad")[i % 3], tilt=(-10, 8, 0)[i % 3])
        put(c, "rowboat", x, 850 - bob, 620)
        sea(c, 880)
        for i in range(2):
            x0 = x - 160 + i * 200
            c.line([(x0 - 20, 640 - bob), (x0 + 20, 640 - bob)], RED, 14)
            c.line([(x0, 620 - bob), (x0, 660 - bob)], RED, 14)


@shot("d3")
def d3(c):
    n = c.w("right", d=1.6)
    c.tr("red")
    c.ground("red")
    c.cam(960, 560, c.lin(1.0, 1.1))
    for i in range(3):
        x = 330 + i * 640
        put(c, "bed", x, 840, 560)
        s = SOLD[i].w(hat=None)
        s.draw(c, x + 215, 762, 430, rot=-90, face="sick", eyes="closed")
    c.slam("RIGHT NOW", 960, 250, 260, WHT, n)


@shot("d4")
def d4(c):
    d = c.w("doctor", d=1.6)
    if c.t < d:                                                          # everybody turns their head
        c.ground("sky")
        c.cam(960, 420, c.lin(1.0, 1.05))
        l = -1 if c.t < 0.45 else 1
        for i in range(5):
            (CAPT.w(hat="officer", hatc=(246, 246, 246), band=(26, 34, 64), hairc=(120, 80, 50)) if i == 2 else SAILOR.w(hairc=((60, 40, 28), (150, 100, 50), (30, 24, 24), (120, 60, 30), (90, 70, 50))[i])).draw(c, 160 + i * 400, 1200 + (i % 2) * 40, 900, eyes="wide", look=(l, 0), face="flat" if l < 0 else "wow", tilt=7 * l)
        c.sfx("whoosh", 0.42, -8)
    else:
        c.ground("paper")
        c.cam(960, 480, c.lin(1.2, 1.3, d))
        c.cut("demara", 780, 1130, 980, gray=True)
        c.lab("Dr. Joseph Cyr", 1370, 330, (1010, 420), INK, d + 0.1, 72, "M", 7)
        c.old(0.6, 0.2)


@shot("d5")
def d5(c):
    j = c.w("isn't", d=1.9)
    c.ground("paper")
    c.cam(960, 480, c.lin(1.3, 1.42))
    c.cut("demara", 780, 1130, 980, gray=True)
    c.lab("Dr. Joseph Cyr", 1370, 330, (1010, 420), INK, -1, 72, "M", 7)
    c.strike(1090, 1650, 336, j + 0.25, 0.2, RED, 16)
    c.text("?", 1370, 570, 260, RED, "A", j + 0.5, shadow=0)
    c.old(0.6, 0.2)


@shot("d6")
def d6(c):
    d = c.w("doctor", d=1.0)
    c.tr("punch")
    c.ground("red")
    c.cam(960, 420, c.lin(1.05, 1.2))
    DOC.w(mask=None).draw(c, 960, 1330, 1090, eyes="wide", look=(c.wob(1, 1.2, step=3), 0), face="grin")
    c.stamp("NOT A DOCTOR", 960, 700, d - 0.1, 200, -8, WHT)


@shot("d7")
def d7(c):
    f = c.w("dropped", d=2.4)
    if c.t < f:
        n = c.w("Ferdinand", d=0.6)
        c.ground("red")
        c.cam(960, 540, c.lin(1.0, 1.10, 0, f))
        c.cut("demara", 620, 1140, 1010, rot=c.wob(0.5, 0.8, step=2), gray=True)
        c.text("FERDINAND\nDEMARA", 1380, 480, 190, WHT, "A", n, rot=-3)
    else:
        c.ground("green")
        c.cam(960, 560, c.lin(1.0, 1.06, f))
        c.text("SCHOOL", 420, 300, 120, WHT, "M", f, shadow=0)
        put(c, "bank", 420, 700, 640, arg="SCHOOL")
        q = (c.t - f)
        SCHOOL.draw(c, 860 + 420 * q, 1010, 560, walk=3.2, face="grin", a=(60, 150), b=(60, 150))
        c.bubble("Bye!", 1000 + 420 * q, 330, f + 0.35, 90, to=(880 + 420 * q, 560))
        c.text("age 16", 1500, 200, 100, YEL, "M", c.w("sixteen", d=3.5), shadow=0)


@shot("d8")
def d8(c):
    o = c.w("opens", d=1.7)
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.08))
    if c.t < o:
        c.line([(560, 60), (1360, 60), (1360, 1200), (560, 1200)], INK, 14, closed=True, fill=(150, 160, 172))
        c.line([(620, 120), (1300, 120), (1300, 1200), (620, 1200)], INK, 9, closed=True, fill=(176, 186, 196))
        c.text("DOCTOR'S CABIN", 960, 230, 70, INK, "T", shadow=0)
        c.line([(1238 + 14 * math.cos(a / 3), 660 + 14 * math.sin(a / 3)) for a in range(20)], INK, 20)
        q = c.k(0.0, 0.9, "io")
        DEMARA.draw(c, 200 + 700 * q, 1150, 760, walk=2.4, face="sick", eyes="wide", look=(1, 0))
    else:
        put(c, "book", 620, 560, 740, rot=-3, arg=("GENERAL", "SURGERY", (150, 40, 44)), t0=o, how="slide")
        c.note("chapter 1:", 1430, 330, o + 0.3, 96, col=YEL)
        c.note("where is the heart?", 1430, 480, o + 0.55, 66, col=YEL, cps=40)


@shot("d9")
def d9(c):
    """pages fly, eyes run along the lines"""
    c.ground("blue")
    c.cam(960, 500, c.lin(1.05, 1.2))
    for i in range(7):
        q = ((c.t * 1.7 + i / 7) % 1)
        put(c, "letter", 960 + (-1) ** i * (150 + 900 * q), 760 - 700 * q + 500 * q * q, 210, rot=360 * q * (-1) ** i, sfx=False)
    DEMARA.w(hat=None).draw(c, 960, 1300, 1000, a=(44, -110), b=(44, -110), face="wow", eyes="wide", look=(math.sin(c.t * 24), 0.7))
    put(c, "book", 960, 900, 470, arg=("GENERAL", "SURGERY", (150, 40, 44)), rot=c.wob(2, 5, step=2))
    c.sfx("pages", 0.05, -6, dur=c.T - 0.1)


@shot("d10")
def d10(c):
    o = c.w("operates", d=1.7)
    c.ground("green" if c.t < o else "black")
    c.cam(960, 460, c.lin(1.0, 1.1) if c.t < o else c.lin(1.1, 1.22, o))
    if c.t < o:
        h = DOC.draw(c, 960, 1240, 1000, face="flat", eyes="wide", a=(24, 178), b=(24, 178))
    else:
        c.spot(960, 420, 620, 0.9, 0.6)
        h = DOC.draw(c, 960, 1290, 1060, face="flat", eyes="open", look=(0, 0.9), a=(20, 20), b=(70, 150))
        put(c, "scalpel", h["b"][0] + 20, h["b"][1] - 60, 330, rot=-64)
        c.sfx("shing", o, -8)


@shot("d11")
def d11(c):
    c.ground("paper")
    q = c.t * 1200
    c.cam(960, 540, 1.0)
    for i in range(5):
        x = 2100 + i * 620 - q
        if -400 < x < 2300:
            put(c, "bed", x, 820, 540)
            ok = x < 900
            SOLD[i % 3].w(hat=None).draw(c, x + 205, 742, 400, rot=-90, face="smile" if ok else "sick", eyes="open" if ok else "closed")
            if ok:
                put(c, "check", x + 60, 520, 170)
    h = DOC.draw(c, 960, 640, 560, face="flat", eyes="open", look=(0.4, 0.8), a=(30, 30), b=(60 + c.wob(20, 4, step=2), 20))


@shot("d12")
def d12(c):
    b = c.w("bullet", d=1.4)
    h_ = c.w("heart", d=3.0)
    c.ground("red")
    c.cam(960, 560, c.lin(1.05, 1.2))
    k = 1 + 0.05 * max(0, math.sin(c.t * 9.0)) ** 3
    put(c, "heart", 960, 600, 820 * k)
    q = c.k(h_ - 0.1, 0.5, "io")
    put(c, "bullet", 1300 + 260 * q, 470 - 330 * q, 230, rot=158 + 50 * q)
    if c.t > b:
        c.arrow(1290, 380, 1.1, b, 0) if q < 0.05 else None
    if q > 0.05:
        c.line([(1330 + 260 * q, 440 - 330 * q), (1700, -40)], (190, 200, 210), 14)
        c.line([(1360 + 260 * q, 470 - 330 * q), (1740, -20)], (190, 200, 210), 14)
    c.sfx("heart", 0.1, -6, dur=c.T - 0.2)


@shot("d13")
def d13(c):
    c.tr("flash")
    c.ground("yellow")
    n = c.w("nobody", d=0.4)
    c.cam(960, 540, c.lin(1.0, 1.06))
    for i in range(4):
        SOLD[i % 3].w(hat=None).draw(c, 270 + i * 460, 1100, 720, face="grin", b=(150, 176), a=(150, 176), hop=0.03 * abs(math.sin(c.t * 9 + i)))
    c.slam("0 DEAD", 960, 190, 240, INK, n - 0.1, shadow=0)


@shot("d14")
def d14(c):
    n = c.w("newspapers", d=3)
    s = c.w("story", d=2)
    if c.t < s - 0.1:
        c.ground("blue")
        c.cam(960, 540, c.lin(1.0, 1.08, 0, s))
        c.cut("demara", 960, 1140, 1000, rot=c.wob(0.6, 0.9, step=2), gray=True)
        put(c, "coin", 1200, 850, 190, t0=0.55, arg="1")
        c.cap("the navy is very proud", 0.25)
    else:
        c.ground("desk")
        for i, (x, y, r) in enumerate(((560, 560, -9), (1360, 560, 8), (960, 560, -1))):
            t0 = s - 0.1 + i * 0.32
            put(c, "newspaper", x, y, 640, rot=r + 500 * (1 - c.k(t0, 0.35)), k=0.3 + 0.7 * c.k(t0, 0.35), t0=t0, sfx=False, arg=("EXTRA!", ("HERO DOCTOR\nSAVES ALL", "MIRACLE\nAT SEA", "SHIP'S SURGEON\nIS A HERO")[i], ("face", "ship", "face")[i]))
            c.sfx("whoosh", t0, -9)


@shot("d15")
def d15(c):
    r = c.w("found", d=1.7)
    c.ground("paper")
    c.cam(960, 520, c.lin(1.0, 1.12))
    CYR = Doll(coat="lab", coatc=(244, 246, 248), glasses=True, hairc=(120, 110, 104), stache=None, tie=(40, 90, 60))
    h = CYR.draw(c, 780, 1240, 980, a=(50, -104), b=(50, -104), face="flat" if c.t < r else "wow", eyes="open" if c.t < r else "wide", look=(0, 0.8) if c.t < r + 0.7 else (0, 0))
    put(c, "newspaper", 780, 900, 520, arg=("EXTRA!", "DR. JOSEPH CYR\nIS A HERO", "ship"), rot=c.wob(1, 8) if c.t > r else 0)
    c.lab("the real Dr. Cyr", 1400, 210, (980, 330), INK, 0.4, 66, "M", 7)
    c.bubble("I'm in Korea??", 1430, 520, r + 0.75, 84, to=(h["mouth"][0] + 50, h["mouth"][1]))


@shot("d16")
def d16(c):
    m = c.w("monk", d=1.8)
    t = c.w("college", d=2.6)
    c.tr("left")
    if c.t < m - 0.05:
        c.ground("parch")
        DEMARA.draw(c, 960, 1130, 860, face="side", eyes="lazy")
        c.text("before that...", 960, 150, 100, INK, "SI", 0.0, shadow=0)
    elif c.t < t - 0.1:
        c.photo("abbey", 0.5, 0.5, 1.05, z1=1.12, t0=m, sat=0.4, dim=0.25)
        Doll(coat="monk", coatc=(120, 86, 58), hair="monk", hairc=(60, 40, 28), fat=1.2).draw(c, 960, 1130, 860, face="smile", eyes="closed", a=(44, -140), b=(44, -140))
        c.slam("MONK", 420, 300, 200, WHT, m)
    else:
        c.ground("green")
        Doll(coat="suit", coatc=(120, 90, 60), glasses=True, hairc=(60, 40, 28), fat=1.2, tie=(40, 80, 60)).draw(c, 960, 1130, 860, face="open", b=(120, 150))
        c.slam("TEACHER", 460, 300, 200, WHT, t)
        c.note("E = mc² (maybe)", 1500, 260, t + 0.15, 76, cps=45, col=WHT)


@shot("d17")
def d17(c):
    p = c.w("prison", d=1.9)
    c.ground("black")
    c.cam(960, 540, c.lin(1.0, 1.08))
    put(c, "prison", 960, 560, 1300)
    Doll(coat="suit", coatc=(70, 74, 86), hat="fedora", hatc=(60, 60, 66), hairc=(60, 40, 28), fat=1.2, tie=(120, 30, 30)).draw(c, 1420, 1130, 780, face="side", eyes="lazy", b=(12, 6), a=(60, 60))
    put(c, "key", 1090, 860, 260, rot=c.wob(9, 1.8) + 80)
    c.text("PRISON BOSS", 620, 190, 130, WHT, "A", p - 0.2)
    c.note("he was good at it, too", 560, 985, p - 0.1, 66, col=YEL, cps=70)


@shot("d18")
def d18(c):
    r = c.w("Rascality", d=2.6)
    p = c.w("Pure", d=3.5)
    if c.t < r - 0.05:
        c.photo("demara3", 0.5, 0.36, 1.0, z1=1.12, sat=0, t1=r)
        c.vig(0.5)
        c.bubble("But... why?", 480, 240, 0.5, 80, to=(80, 700))
        c.old(0.8, 0.3)
    else:
        c.photo("demara3", 0.5, 0.34, 1.5, z1=1.7, sat=0, t0=r, dim=0.5)
        c.vig(0.6)
        c.slam("RASCALITY.", 960, 420, 250, WHT, r)
        c.slam("PURE RASCALITY.", 960, 700, 250, YEL, p)
        c.old(0.8, 0.0)
