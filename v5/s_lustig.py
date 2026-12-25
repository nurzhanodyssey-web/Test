"""1. Victor Lustig: the man who sold the Eiffel Tower"""
import math

from doll import CAPONE, DEALER, LUSTIG, Doll
from flat import BLK, GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put


def govletter(d, z, im):
    w, h = 620, 800
    d.text((w / 2 * z, 84 * z), "RÉPUBLIQUE FRANÇAISE", font=font("S", 38 * z), fill=(30, 40, 80), anchor="mm")
    d.line((90 * z, 124 * z, 530 * z, 124 * z), fill=(30, 40, 80), width=3 * z)
    d.text((w / 2 * z, 160 * z), "Ministry of Posts and Telegraphs", font=font("SI", 29 * z), fill=(30, 40, 80), anchor="mm")
    d.text((60 * z, 240 * z), "Dear Sir,", font=font("SR", 30 * z), fill=(40, 40, 46))
    for i in range(9):
        d.line((60 * z, (308 + i * 38) * z, (560 - (i % 3) * 40 - (i == 8) * 240) * z, (308 + i * 38) * z), fill=(150, 146, 140), width=9 * z)
    d.text((60 * z, 662 * z), "V. Lustig", font=font("C", 62 * z), fill=(30, 40, 120))
    d.text((60 * z, 726 * z), "Deputy Director General", font=font("SI", 24 * z), fill=(70, 70, 76))


@shot("l1")
def l1(c):
    r = c.w("rusty", d=3)
    c.photo("paris20", 0.5, 0.5, 1.02, z1=1.12, sat=0.1)
    c.vig(0.5)
    c.cap("Paris, 1925", 0.1, pin=True)
    if c.t > r - 0.25:
        c.arrow(1180, 330, 1.2, r - 0.2, 62)
        c.note("rust!", 1390, 240, r - 0.1, 96)
    c.old(1.0, 0.6)


@shot("l2")
def l2(c):
    """a tiny man with a tiny brush"""
    c.ground("sky")
    c.cam(1080, 330, 1.35)
    put(c, "eiffel", 960, 1500, 1500, ay=1.0)
    h = Doll(coat="tee", coatc=(240, 240, 236), pants=(70, 90, 140), hat="flatcap", hatc=(200, 60, 50)).draw(c, 1210, 520, 270, a=(20, 10), b=(120 + c.wob(26, 3.2, step=3), 150), face="sad", flip=True)
    x, y = h["b"]
    c.line([(x, y), (x - 46, y - 24)], (110, 70, 40), 9)
    c.line([(x - 46, y - 24), (x - 66, y - 34)], (200, 60, 40), 22)
    c.bubble("2 months left...", 1400, 190, 0.45, 40, to=h["mouth"])


@shot("l3")
def l3(c):
    """calendar runs through the years; 1909 circled"""
    t20 = c.w("twenty", d=2.4)
    c.ground("parch")
    c.cam(960, 540, c.lin(1.0, 1.08))
    put(c, "eiffel", 400, 1020, 470, ay=1.0)
    c.marker([(760, 640), (1710, 640)], 0.05, 0.4, (90, 60, 40), 10)
    for i, (y, x) in enumerate(((1889, 810), (1909, 1230), (1925, 1620))):
        t0 = (0.25, t20, t20 + 0.75)[i]
        if c.t >= t0:
            c.line([(x, 610), (x, 670)], (90, 60, 40), 10)
        c.text(str(y), x, 540, 92, INK, "S", t0, shadow=0)
    c.text("built", 810, 740, 58, INK, "SI", 0.45, shadow=0)
    c.text("supposed\nto go", 1230, 770, 58, RED, "SI", t20 + 0.1, shadow=0)
    c.text("still\nstanding", 1620, 770, 58, INK, "SI", t20 + 0.85, shadow=0)
    c.circle(1230, 540, 150, 72, t20 + 0.15, 0.3)


@shot("l4")
def l4(c):
    v = c.w("Victor", d=1.0)
    n = c.w("newspaper", d=3.2)
    if c.t < v + 1.35:
        c.ground("paper")
        c.photo("lustig_mug", 0.5, 0.5, 1.02, z1=1.14)
        c.vig(0.5)
        c.cap("Victor Lustig, con man", v - 0.1)
        c.old(0.7, 0.35)
    else:
        t = v + 1.35
        c.ground("green")
        c.cam(960, 540, c.lin(1.12, 1.0, t, t + 0.4, "out"))
        LUSTIG.draw(c, 960, 1180, 930, a=(58, -100), b=(58, -100), eyes="open", look=(c.wob(0.8, 0.9, step=3), 0.8), face="flat")
        put(c, "newspaper", 960, 860, 560, rot=c.wob(0.8, 0.7, step=3), arg=("Le Journal", "EIFFEL TOWER:\nTOO EXPENSIVE?"))


@shot("l5")
def l5(c):
    """the idea: eyes, grin, light"""
    i = c.w("idea", d=0.9)
    on = c.t > i
    c.ground("yellow" if on else "black")
    c.cam(960, 420, c.lin(1.15, 1.35))
    LUSTIG.draw(c, 960, 1360, 1150, face="grin" if on else "flat", eyes="wide" if on else "open", look=(0, -0.7), a=(10, 6), b=(10, 6) if not on else (150, 178))
    if on:
        for k in range(10):
            a = k * math.pi / 5 + 0.3
            r0, r1 = 620, 720 + 40 * (k % 2)
            q = c.k(i, 0.15)
            c.line([(960 + r0 * math.cos(a), 430 + r0 * 0.62 * math.sin(a)), (960 + (r0 + (r1 - r0) * q) * math.cos(a), 430 + (r0 + (r1 - r0) * q) * 0.62 * math.sin(a))], INK, 16)
    c.sfx("ding", i, -8)


@shot("l6")
def l6(c):
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.08))
    S = sheet("gov", 620, 800, govletter, (248, 244, 232), 0.015)
    for k, (x, r) in enumerate(((560, -9), (1010, 3), (1420, 9))):
        c.sheet(S, x, 560 + 20 * k, 0.98, r, t0=0.04 + k * 0.28, frm=(0, -900))
    c.stamp("FAKE", 1010, 560, c.w("fake", d=0.6), 190, -14)


@shot("l7")
def l7(c):
    h_ = c.w("luxury", d=2.2)
    s = c.w("tells", d=3.6)
    if c.t < h_ - 0.05:                                                  # they come in one after another
        c.ground("paper")
        for i, d in enumerate(DEALER):
            t0 = 0.05 + i * 0.24
            if c.t > t0:
                q = c.k(t0, 0.3, "out5")
                d.draw(c, 230 + i * 365 + (1 - q) * 400, 1040, 700, face=("smile", "side", "flat", "smile", "grin")[i], walk=2.2 if q < 0.95 else None, hop=0.0)
                c.sfx("pop", t0, -14)
        c.lab("scrap metal", 960, 130, None, INK, 0.5, 92, "M")
    elif c.t < s - 0.05:
        c.photo("crillon", 0.5, 0.5, 1.05, z1=1.18, sat=0.15, t0=h_)
        c.vig(0.5)
        c.cap("Hôtel de Crillon", h_, pin=True)
        c.old(0.9, 0.55)
    else:                                                                # heads together
        c.ground("black")
        c.cam(960, 620, c.lin(1.05, 1.22, s))
        for i, (d, x) in enumerate(zip(DEALER, (170, 520, 1400, 1750))):
            d.draw(c, x, 1330 + (i in (1, 2)) * 40, 980, face="wow", eyes="wide", look=(1 if x < 960 else -1, 0), tilt=9 if x < 960 else -9)
        LUSTIG.draw(c, 960, 1300, 960, face="open" if int(c.t * 7) % 2 else "side", look=(c.wob(1, 0.8, step=4), 0), a=(24, -120), b=(24, -120))
        c.vig(0.7)


@shot("l8")
def l8(c):
    d = c.w("down", d=1.0)
    c.tr("punch")
    c.ground("sky")
    k = c.k(d, 0.55, "in")
    c.cam(960, 540, 1.0)
    put(c, "eiffel", 960 + 120 * k, 1120, 720, rot=78 * k, ay=1.0)
    c.shake(d + 0.5, 30, 0.5)
    c.text("COMING DOWN", 960, 170, 150, RED, "A", d - 0.35, stroke=6, scol=WHT, shadow=0.2)


@shot("l9")
def l9(c):
    n = c.count(0, 7000, 0.05, 0.9)
    s = c.w("sold", d=2.0)
    c.ground("paper")
    c.cam(960, 560, c.lin(1.0, 1.06))
    put(c, "scrap", 960, 1030, 1500, ay=1.0)
    c.text(n + " TONS", 960, 230, 230, INK, "A", 0.02, shadow=0)
    c.text("7,300 to be exact, they say", 960, 372, 40, INK, "SI", 99, shadow=0)
    if c.t > s:
        for i, d in enumerate(DEALER[:4]):
            d.draw(c, 260 + i * 466, 1290, 760, face="open", eyes="wide", b=(150 + c.wob(16, 2.2, i, step=3), 174), a=(12, 6))
        for i, (t, x) in enumerate((("$20,000!", 420), ("$50,000!", 980), ("$70,000!", 1500))):
            c.bubble(t, x, 470 + (i % 2) * 60, s + 0.15 + i * 0.32, 66, to=(x - 40, 640))


@shot("l10")
def l10(c):
    w = c.w("word", d=1.5)
    c.ground("black")
    c.cam(960, 480, c.lin(1.0, 1.35, kind="in"))
    h = LUSTIG.draw(c, 960, 1290, 1090, face="side", eyes="lazy", look=(0, 0), a=(12, 6), b=(52, 206) if c.t > w - 0.4 else (12, 6))
    c.vig(0.75)
    c.hud()
    c.text("not a word", 960, 950, 110, WHT, "M", w)


@shot("l11")
def l11(c):
    p = c.w("pays", d=0.8)
    c.ground("yellow")
    c.cam(960, 540, c.lin(1.0, 1.08))
    h = DEALER[0].draw(c, 660, 1120, 840, face="grin", eyes="wide", b=(84, 92), look=(1, 0))
    g = LUSTIG.draw(c, 1420, 1120, 860, face="grin", a=(80, 90), look=(-1, 0))
    q = c.k(p, 0.35, "io")
    put(c, "bag", h["b"][0] + (g["a"][0] - h["b"][0]) * (0.25 + 0.6 * q), h["b"][1] - 40 - 160 * math.sin(math.pi * q), 330, rot=10 * math.sin(q * 6))
    c.sfx("cash", p + 0.25, -6)


@shot("l12")
def l12(c):
    b = c.w("bribe", d=2.0)
    w = c.w("win", d=4.2)
    c.ground("green")
    c.cam(960, 640, c.lin(1.0, 1.12))
    h = DEALER[0].draw(c, 560, 1210, 940, face="side", eyes="lazy", look=(1, 0), b=(70, 84 + c.wob(5, 1.5, step=3)))
    g = LUSTIG.draw(c, 1420, 1210, 950, face="wow" if c.t < b + 0.7 else "grin", eyes="wide", look=(-1, 0.6), a=(10, 6) if c.t < b + 1.0 else (76, 86))
    q = c.k(b + 0.9, 0.4, "io")
    put(c, "envelope", h["b"][0] + 60 + q * (g["a"][0] - h["b"][0] - 90), h["b"][1] - 10, 330, rot=-6 + 10 * q, t0=b - 0.1)
    c.note("a bribe", 960, 250, b, 120)
    if c.t > b + 0.4:
        c.arrow(960, 560, 1.0, b + 0.4)
    c.bubble("Oh, I couldn't...", 1330, 170, b + 0.55, 56, to=g["mouth"], t1=w)


@shot("l13")
def l13(c):
    e = c.w("embarrassed", d=3.4)
    if c.t < e - 0.45:                                                   # with a tiny lonely piece of paper under the tower
        c.photo("eiffel", 0.5, 0.45, 1.0, z1=1.1, sat=0.2)
        c.vig(0.45)
        c.old(0.9, 0.6)
        h = DEALER[0].draw(c, 960, 1180, 640, face="wow" if c.t > 1.4 else "flat", eyes="wide", look=(0, -1), a=(20, 10), b=(56, -60))
        put(c, "letter", h["b"][0] - 10, h["b"][1] - 30, 150, rot=8)
        c.bubble("Where do I pick it up?", 480, 330, 1.2, 56, to=(900, 700))
    else:
        c.ground("red")
        c.cam(960, 540, c.lin(1.0, 1.08, e))
        h = DEALER[0].draw(c, 760, 1210, 940, face="sick", eyes="closed" if c.t > e + 0.9 else "side", look=(1, 0.5), a=(12, 6), b=(26, -14))
        put(c, "oldphone", 1390, 760, 520, rot=c.wob(1.0, 9) if c.t < e + 0.8 else 0)
        c.cross(1390, 760, 200, c.w("police", d=5) - 0.35, 0.10)
        c.note("so embarrassing...", 960, 150, e + 0.1, 92, col=WHT)


@shot("l14")
def l14(c):
    g = c.w("again", d=2.4)
    c.tr("flash")
    c.ground("sky")
    c.cam(960, 540, c.lin(1.0, 1.06))
    put(c, "eiffel", 1200, 1110, 640, ay=1.0)
    LUSTIG.draw(c, 560 - 500 * (1 - c.k(0.0, 0.5)), 1080, 780, face="grin", walk=2 if c.t < 0.5 else None, b=(76, 88), a=(12, 6))
    c.tag("FOR SALE", 1020, 520, 0.7, 92)
    c.stamp("AGAIN", 1330, 760, g, 210, -10)


@shot("l15")
def l15(c):
    f = c.w("fifty", d=2.4)
    a = c.w("Al", d=4)
    c.ground("paper")
    c.cam(960, 540, c.lin(1.0, 1.08))
    if c.t < f:
        LUSTIG.draw(c, 960, 1120, 860, face="side", eyes="lazy", walk=1.6)
        put(c, "suitcase", 1190, 900, 300, rot=c.wob(4, 1.6))
        c.cap("America, a few years later", 0.05)
    else:
        c.text("$50,000", 1340, 250, 230, (36, 120, 60), "A", f, shadow=0)
        c.cut("capone", 600, 1110, 930, rot=c.wob(0.6, 0.8, step=2)) if c.t > a - 0.25 else LUSTIG.draw(c, 600, 1140, 900, face="grin", b=(84, 92))
        put(c, "cash", 1340, 720, 620, t0=f + 0.12, how="drop")
        if c.t > a - 0.25:
            c.cap("Al Capone, gangster", a - 0.2)


@shot("l16")
def l16(c):
    m = c.w("waited", d=1.6)
    g = c.w("gave", d=2.8)
    c.ground("parch")
    c.cam(960, 540, c.lin(1.0, 1.05))
    op = c.t < 0.9 or c.t > g - 0.1
    x, y, s = 960, 590, 330                                               # the safe
    c.line([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], INK, 12, closed=True, fill=(96, 106, 122))
    c.line([(x - s + 56, y - s + 56), (x + s - 56, y - s + 56), (x + s - 56, y + s - 56), (x - s + 56, y + s - 56)], INK, 9, closed=True, fill=(40, 42, 50) if op else (124, 134, 150))
    if op:
        q = c.k(0.1, 0.5, "out") if c.t < 1 else 1 - c.k(g, 0.4, "io")
        put(c, "cash", x + (1 - q) * 900, y + 60, 400)
    else:
        c.line([(x + 78 * math.cos(a / 8 * math.pi), y + 78 * math.sin(a / 8 * math.pi)) for a in range(17)], INK, 9, fill=(196, 200, 206))
        for k in range(3):
            a = k * math.pi / 3 + 0.4
            c.line([(x - 120 * math.cos(a), y - 120 * math.sin(a)), (x + 120 * math.cos(a), y + 120 * math.sin(a))], INK, 16)
    if m - 0.1 < c.t < g:
        d = int(c.lin(1, 60, m, g - 0.1))
        c.text(f"day {d}", 1560, 420, 130, RED, "M", m, shadow=0)
        for k in range(min(12, d // 5)):
            u = 1430 + (k % 6) * 44
            c.line([(u, 560 + (k // 6) * 110), (u + 8, 640 + (k // 6) * 110)], INK, 9)
        c.sfx("tick", m, -10, dur=g - m)
    if c.t > g:
        c.text("all of it.", 1560, 480, 110, RED, "M", g + 0.3, shadow=0)


@shot("l17")
def l17(c):
    d = c.w("deal", d=1.1)
    c.ground("blue")
    c.cam(960, 440, c.lin(1.05, 1.16))
    h = LUSTIG.draw(c, 800, 1290, 1060, face="sad", eyes="wide", look=(0.6, -0.2), a=(40, 150), b=(40, 150))
    c.bubble("Sorry. The deal\nfell through.", 1430, 260, 0.12, 74, to=h["mouth"])


@shot("l18")
def l18(c):
    f = c.w("five", d=3.4)
    c.ground("paper")
    c.cam(960, 520, c.lin(1.0, 1.1))
    h = CAPONE.draw(c, 780, 1230, 980, face="sad" if c.t < f - 0.3 else "smile", eyes="wide", look=(0.6, 0), a=(20, -130) if c.t < f - 0.2 else (12, 6), b=(12, 6) if c.t < f - 0.2 else (84, 94))
    if c.t < f - 0.2:
        for s in (-1, 1):
            q = (c.t * 0.9 + (s > 0) * 0.4) % 1
            c.line([(h["head"][0] + s * 62, h["head"][1] + 30 + 190 * q), (h["head"][0] + s * 62, h["head"][1] + 48 + 190 * q)], (90, 170, 240), 20)
        put(c, "heart", 1330, 420, 300 * (1 + 0.06 * abs(c.wob(1, 1.4))), t0=0.6)
        c.note("so honest!", 1360, 660, 0.8, 100)
    else:
        put(c, "cash", 1370, 600, 420, t0=f - 0.1)
        c.text("$5,000", 1400, 300, 220, (36, 120, 60), "A", f, shadow=0)


@shot("l19")
def l19(c):
    p = c.w("plan", d=0.6)
    c.tr("punch")
    c.photo("lustig_mug", 0.72, 0.42, 1.7, fx1=0.73, fy1=0.36, z1=2.9, kind="io")
    c.vig(0.6)
    c.old(0.8, 0.35)
    c.slam("THE PLAN", 960, 900, 230, RED, p, rot=-5, stroke=5, scol=WHT)
