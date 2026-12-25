"""5. Charles Ponzi: fifty percent in forty-five days"""
import math

from doll import DEALER, SK2, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, WHT, YEL, ease, font, sheet, shot  # noqa: F401
from props import put

PONZI = Doll(hat="fedora", hatc=(226, 214, 180), band=(60, 50, 44), coatc=(190, 172, 130), tie=(50, 90, 140), hairc=(46, 34, 28), badge=(220, 40, 60))
LINE = [Doll(hat="fedora", hatc=(80, 72, 66), coatc=(80, 84, 100)), Doll(coat="dress", coatc=(170, 90, 110), hat="bonnet", hatc=(120, 60, 70), girl=True, hairc=(70, 44, 30)), Doll(hat="flatcap", hatc=(130, 112, 84), coat="shirt", coatc=(110, 130, 160)), Doll(hat="officer", hatc=(40, 56, 96), band=(30, 30, 40), coat="uniform", coatc=(40, 56, 96)), Doll(hat="bowler", coatc=(96, 70, 54), stache=(90, 60, 40), fat=1.2), Doll(coat="dress", coatc=(90, 130, 90), girl=True, hairc=(200, 150, 80), glasses=True), Doll(hat="flatcap", hatc=(70, 74, 80), coat="shirt", coatc=(180, 90, 60), skin=SK2)]


@shot("p1")
def p1(c):
    n = c.w("Charles", d=1.8)
    o = c.w("offer", d=4.2)
    if c.t < n - 0.05:
        c.photo("boston20", 0.5, 0.5, 1.05, z1=1.13)
        c.vig(0.45)
        c.cap("Boston, 1920", 0.08, pin=True)
        c.old(0.9, 0.5)
    elif c.t < o - 0.5:
        c.photo("ponzi", 0.5, 0.3, 1.0, z1=1.16, t0=n)
        c.vig(0.45)
        c.cap("Charles Ponzi", n + 0.05)
        c.old(0.8, 0.35)
    else:
        c.ground("yellow")
        PONZI.draw(c, 960, 1250, 1000, face="grin", eyes="wide", a=(120, 150), b=(120, 150))
        c.sfx("ding", o - 0.45, -9)


@shot("p2")
def p2(c):
    f = c.w("forty-five", d=1.8)
    p = c.w("plus", d=3.6)
    c.ground("green")
    c.cam(960, 560, c.lin(1.0, 1.05))
    h = PONZI.draw(c, 420, 1180, 900, face="grin", b=(80, 90), look=(1, 0))
    put(c, "bill", 820, 700, 380, arg="100", rot=-4, t0=0.3)
    if c.t > f - 0.1:
        c.arrow(1190, 700, 1.3, f - 0.1, -90, col=(245, 245, 245), bob=False)
        c.text("45 days", 1110, 560, 80, WHT, "M", f)
    if c.t > p - 0.1:
        put(c, "bill", 1560, 640, 420, arg="100", rot=3, t0=p - 0.1)
        put(c, "bill", 1600, 830, 260, arg="50", rot=-5, t0=p + 0.1)
        c.text("+50%", 1560, 330, 230, YEL, "A", p + 0.2)


@shot("p3")
def p3(c):
    k = c.w("postal", d=1.4)
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.1))
    if c.t < k - 0.05:
        PONZI.draw(c, 960, 1240, 980, face="side", eyes="lazy", b=(50, 206))
    else:
        for i in range(5):
            put(c, "coupon", 420 + i * 270, 560 + 60 * (-1) ** i, 560, rot=(-14, 6, -4, 9, 15)[i], t0=k - 0.05 + i * 0.1, sfx=i < 3)


@shot("p4")
def p4(c):
    e = c.w("Europe", d=1.1)
    s = c.w("swap", d=1.8)
    a = c.w("America", d=3.8)
    import geo
    v = geo.View(c, geo.mp(-100, 40, 42, 3400, 1900, "white", (("Italy", (120, 200, 130)), ("United States of America", (120, 170, 230)))), (-32, 42, 1.1), (-32, 42, 1.16))
    A, B = v(12.5, 42.5), v(-74, 41.5)
    put(c, "coupon", A[0] + 60, A[1] + 130, 300, t0=0.5)
    c.text("1 cent", A[0] + 60, A[1] + 270, 72, INK, "M", 0.6, shadow=0)
    if c.t > s:
        P = geo.arc(A, B, -0.22, 60)
        c.marker(P, s, 0.9, RED, 12)
        q = P[int(59 * c.k(s, 0.9, "io"))]
        put(c, "coupon", q[0], q[1], 220, rot=c.wob(8, 2))
    if c.t > a - 0.3:
        put(c, "cash", B[0] - 60, B[1] + 170, 300, t0=a - 0.3)
        c.text("6 cents", B[0] - 60, B[1] + 320, 80, (36, 120, 60), "M", a - 0.2, shadow=0)
    c.vig(0.3)


@shot("p5")
def p5(c):
    p = c.w("paid", d=1.8)
    c.ground("yellow")
    c.cam(960, 560, c.lin(1.0, 1.06))
    for i in range(3):
        LINE[i + 1].draw(c, 420 + i * 540, 1180, 880, face="grin" if c.t > p - 0.3 + i * 0.1 else "flat", eyes="wide", b=(150, 172) if c.t > p - 0.3 + i * 0.1 else (12, 6), hop=0.03 * abs(math.sin(c.t * 10 + i)) if c.t > p else 0)
        if c.t > p - 0.3 + i * 0.1:
            put(c, "cash", 420 + i * 540, 860, 300, t0=p - 0.3 + i * 0.1, sfx=i == 0)
    c.sfx("cash", p - 0.2, -5)


@shot("p6")
def p6(c):
    b = c.w("line", d=2.6)
    if c.t < b - 0.7:
        c.ground("paper")
        c.cam(960, 520, c.lin(1.0, 1.06))
        LINE[0].draw(c, 640, 1230, 960, face="open", b=(76, 150), look=(1, 0))
        LINE[4].draw(c, 1320, 1230, 960, face="wow", eyes="wide", look=(-1, 0))
        c.bubble("Fifty. Percent.", 960, 170, 0.35, 90, to=(740, 420))
    else:
        t = b - 0.7
        c.ground("sky")
        q = (c.t - t)
        c.cam(960 + 340 * q, 560, 1.0)
        c.line([(-400, 960), (4000, 960), (4000, 1400), (-400, 1400)], INK, 8, closed=True, fill=(176, 172, 166))
        for i in range(8):
            put(c, "house", 760 + i * 520, 970, 560, ay=1.0, sfx=False)
        put(c, "bank", 230, 970, 620, ay=1.0, arg="PONZI")
        for i in range(22):
            LINE[(i * 3 + i // 7) % 7].draw(c, 560 + i * 150, 1060 + (i % 2) * 14, 430, face=("smile", "grin", "flat", "open")[i % 4], look=(-1, 0), hop=0.012 * abs(math.sin(c.t * 6 + i)))
        c.sfx("crowd", t, -10, dur=c.T - t)


@shot("p7")
def p7(c):
    m = c.w("math", d=1.6)
    c.ground("green")
    c.cam(960, 540, c.lin(1.0, 1.06))
    Doll(hat="fedora", hatc=(90, 84, 74), coat="shirt", coatc=(230, 226, 214), glasses=True, tie=(30, 30, 40), hairc=(80, 60, 44)).draw(c, 380, 1220, 960, face="flat", eyes="open", look=(1, -0.3), b=(100, 130 + c.wob(12, 3, step=3)))
    for i, s in enumerate(("customers      30,000", "money          $ 15,000,000", "÷ coupon profit", "= coupons ???")):
        c.note(s, 1230, 270 + i * 150, m - 0.9 + i * 0.6, 84, col=WHT if i < 3 else YEL, k="C", cps=40)
    c.sfx("chalk", max(0, m - 0.9), -6, dur=2.0)


@shot("p8")
def p8(c):
    n = c.count(0, 160000000, 0.05, 1.5, kind="in")
    c.ground("black")
    r = 1
    for i in range(int(min(1, c.t / 1.6) * 60)):
        x, y = 70 + (i * 331) % 1800, 1000 - (i // 10) * 64 + (i * 37) % 40
        put(c, "coupon", x, y, 250, rot=(i * 53) % 60 - 30, sfx=False)
    c.text(n, 960, 330, 260, YEL, "A", 0.02)
    c.text("coupons needed", 960, 520, 80, WHT, "M", 0.3)


@shot("p9")
def p9(c):
    a = c.w("twenty-seven", d=1.9)
    c.ground("black")
    if c.t < a - 0.15:
        import geo
        geo.View(c, geo.mp(-170, 190, 10, 3400, 1900, "dark"), (10, 15, 1.0), (10, 15, 1.06), 0, a)
        c.text("in the whole world:", 960, 930, 100, WHT, "M", 0.15)
    else:
        c.cam(960, 640, c.lin(1.0, 1.06, a))
        for i in range(3):
            put(c, "coupon", 800 + i * 160, 850, 260, rot=(-10, 4, 12)[i])
        c.text("27,000", 960, 380, 330, RED, "A", a)
        c.text("in existence", 960, 600, 80, WHT, "M", a + 0.4)


@shot("p10")
def p10(c):
    c.ground("red")
    c.cam(960, 540, c.lin(1.0, 1.10))
    c.print("ponzi", 560, 560, 640, -4, 0.0, ar=0.80, fx=0.48, fy=0.36, zoom=1.12, gray=True, slam=False)
    c.slam("SO WHERE IS\nTHE MONEY\nFROM?", 1380, 540, 176, WHT, 0.12)


@shot("p11")
def p11(c):
    """the money walks along the line"""
    c.tr("punch")
    c.ground("paper")
    c.cam(960, 560, 1.0)
    for i in range(5):
        LINE[i + 1].draw(c, 330 + i * 330, 1130, 720, face="smile" if i else "grin", a=(60, 80), b=(60, 80), look=(-1, 0))
    PONZI.draw(c, 90, 1170, 840, face="side", eyes="lazy")
    q = (c.t * 1.5) % 1
    for i in range(5):
        x = 330 + i * 330 - 330 * ease(q, "io")
        put(c, "bill", x + 160, 780 - 90 * math.sin(math.pi * q), 220, arg="100", rot=8 * math.sin(q * 6), sfx=False)
    c.arrow(560, 330, 2.0, 0.2, 90)
    c.sfx("bills", 0.05, -6, dur=c.T - 0.1)


@shot("p12")
def p12(c):
    w = c.w("worth", d=2.4)
    s = c.w("sixty-one", d=2.9)
    if c.t < w - 0.2:
        c.photo("ponzi_mug", 0.5, 0.5, 1.02, z1=1.14)
        c.vig(0.45)
        c.cap("November 1920: arrested", 0.4)
        c.old(0.8, 0.35)
    else:
        c.ground("desk")
        c.cam(960, 540, c.lin(1.0, 1.08, w))
        put(c, "coupon", 700, 640, 560, rot=-7)
        c.tag("$61", 1080, 560, s - 0.1, 220)


@shot("p13")
def p13(c):
    p = c.w("Ponzi", d=2.2)
    c.ground("parch")
    c.cam(960, 560, c.lin(1.0, 1.08))
    n = 0
    for r in range(4):
        k = 2 ** r
        for i in range(k):
            t0 = 0.05 + r * 0.32
            x, y = 960 + (i - (k - 1) / 2) * (1500 / k), 330 + r * 230
            if r and c.t > t0:
                px, py = 960 + (i // 2 - (k // 2 - 1) / 2) * (1500 / (k // 2)), 330 + (r - 1) * 230
                c.line([(px, py), (x, y - 100)], (90, 60, 40), 7)
            if c.t > t0:
                (PONZI if r == 0 else LINE[(i + r) % 7]).draw(c, x, y, 215, face="grin" if r == 0 else ("smile" if r < 3 else "sad"), k=c.k(t0, 0.25, "back"))
        c.sfx("pop", 0.05 + r * 0.32, -10, p=1 + r * 0.12)
    c.stamp("PONZI SCHEME", 960, 640, p, 190, -8)
