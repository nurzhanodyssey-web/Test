"""The biggest lie: terms and conditions"""
import math

from PIL import Image, ImageDraw

import geo
from doll import LUSTIG, MACG, SK, SK2, SK3, Doll, curve  # noqa: F401
from flat import GRN, INK, RED, W, WHT, YEL, Sp, ease, font, prem, sheet, shot  # noqa: F401
from props import put
from s_hook import card

BLUE = (40, 120, 240)
STU = [Doll(coat="tee", coatc=(226, 90, 70), hairc=(70, 44, 30)), Doll(coat="tee", coatc=(80, 150, 210), girl=True, hairc=(200, 150, 80), pants=(70, 80, 110)), Doll(coat="tee", coatc=(90, 170, 110), glasses=True, hairc=(30, 26, 26), skin=SK2), Doll(coat="tee", coatc=(240, 190, 70), girl=True, hairc=(40, 28, 24), skin=SK3, pants=(60, 66, 90)), Doll(coat="tee", coatc=(150, 100, 190), hat="flatcap", hatc=(60, 64, 80), hairc=(120, 80, 50)), Doll(coat="tee", coatc=(110, 120, 130), hairc=(180, 110, 60), beard=(180, 110, 60))]
LEGAL = ("By using this service you accept all of these terms, including the parts that nobody has ever read. ", "We may change them at any time, at night, without telling you. ", "Section 14.3 replaces section 9.1 except where section 22 says otherwise. ", "You give us the right to store, copy, translate, sing and whisper your data. ", "In case of doubt we are right. In case of no doubt we are also right. ")


_T = {}


def terms(w=640, n=74, hot=None):
    """a very long column of small print (sprite, 2 px per design px)"""
    k = (w, n, hot)
    if k not in _T:
        z = 2
        f, b = font("I", 25 * z), font("IB", 30 * z)
        im = Image.new("RGBA", (w * z, (n * 38 + 40) * z), (252, 252, 254, 255))
        d = ImageDraw.Draw(im)
        words = (" ".join(LEGAL) * 40).split()
        y, i, s = 10, 0, 1
        hy = None
        for r in range(n):
            if r % 13 == 0:
                d.text((8 * z, (y + 2) * z), f"{s}. Section {s}", font=b, fill=(24, 24, 30, 255))
                s += 1
                y += 38
                continue
            if hot and r in (hot, hot + 1):
                t = ("2.3.1  By signing up you agree to give us", "your first-born child as payment.")[r - hot]
                hy = y if r == hot else hy
                d.text((8 * z, y * z), t, font=f, fill=(24, 24, 30, 255))
                y += 38
                continue
            t = ""
            while i < len(words) and d.textlength(t + " " + words[i], font=f) < (w - 20) * z:
                t = (t + " " + words[i]).strip()
                i += 1
            d.text((8 * z, y * z), t, font=f, fill=(110, 112, 122, 255))
            y += 38
        S = Sp(prem(im))
        S.hy = hy
        _T[k] = S
    return _T[k]


def phone(c, x, y, h, scroll=0.0, btn=True, checked=False, thumb=None, title="Terms and Conditions", pressed=False, hot=None):
    """a phone with the terms on it; h = its height; scroll = design px. Returns f(u, v): point of the 460x900 phone -> stage"""
    k = h / 900
    put(c, "phone", x, y, 460 * k, sfx=False)
    at = lambda u, v: (x + (u - 230) * k, y + (v - 450) * k)
    c.text(title, *at(230, 112), 31 * k, INK, "IB", shadow=0, pop=False)
    c.line([at(52, 140), at(408, 140)], (214, 214, 220), 2 * k)
    # the window with the text
    x0, y0 = at(50, 146)
    x1, y1 = at(410, 690 if btn else 846)
    M = c.M
    p0, p1 = M @ [x0, y0, 1], M @ [x1, y1, 1]
    X0, Y0, X1, Y1 = [int(round(v)) for v in (p0[0], p0[1], p1[0], p1[1])]
    X0c, Y0c, X1c, Y1c = max(0, X0), max(0, Y0), min(c.im.shape[1], X1), min(c.im.shape[0], Y1)
    if X1c > X0c and Y1c > Y0c:
        S = terms(hot=hot)
        s = (X1 - X0) / S.w
        from flat import Sc, T
        win = c.im[Y0c:Y1c, X0c:X1c]
        S.draw(win, T(X0 - X0c, Y0 - Y0c - scroll * 2 * s) @ Sc(s), 1.0, False)
    if btn:
        c.line([at(52, 700), at(408, 700)], (214, 214, 220), 2 * k)
        bx, by = at(72, 734)
        r = 17 * k
        c.line([(bx - r, by - r), (bx + r, by - r), (bx + r, by + r), (bx - r, by + r)], BLUE if checked else (150, 152, 160), 4 * k, closed=True, fill=BLUE if checked else WHT)
        if checked:
            c.line([(bx - r * 0.55, by), (bx - r * 0.1, by + r * 0.5), (bx + r * 0.65, by - r * 0.5)], WHT, 6 * k)
        c.text("I have read and agree", at(104, 734)[0], at(104, 734)[1], 25 * k, INK, "I", shadow=0, pop=False, anchor="l")
        a, b = at(58, 772), at(402, 836)
        c.line([a, (b[0], a[1]), b, (a[0], b[1])], None, 0, closed=True, fill=(20, 90, 200) if pressed else BLUE if checked else (176, 200, 240))
        c.text("AGREE", (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 36 * k, WHT, "IB", shadow=0, pop=False)
    return at


def thumbprint(c, x, y, s=1.0, down=0.0):
    """a thumb that comes from below, tip at (x, y)"""
    y = y + 26 * (1 - down)
    p = curve([(x - 60 * s, y + 20 * s), (x - 44 * s, y - 34 * s), (x, y - 56 * s), (x + 44 * s, y - 34 * s), (x + 62 * s, y + 20 * s), (x + 86 * s, y + 260 * s), (x + 190 * s, y + 620 * s), (x - 60 * s, y + 620 * s), (x - 70 * s, y + 260 * s)])
    c.line(p, WHT, 22, 1, 0.4, closed=True)
    c.line(p, INK, 9, closed=True, fill=SK)
    c.line(curve([(x - 34 * s, y - 4 * s), (x, y - 40 * s), (x + 34 * s, y - 4 * s), (x + 26 * s, y + 34 * s), (x - 26 * s, y + 34 * s)]), INK, 5, closed=True, fill=(255, 232, 214))


@shot("z3")
def z3(c):
    a = c.w("agree", d=1.4)
    c.ground("white")
    c.cam(960, 540, c.lin(1.0, 1.0) if c.t < a - 0.3 else c.lin(1.0, 1.10, a - 0.3, a + 0.4, "io"))
    q = c.t > a
    phone(c, 1240, 560, 1000, scroll=min(1700, 40 + 900 * c.t), checked=q)
    if c.t > a - 0.45:
        k = c.k(a - 0.45, 0.4, "out")
        put(c, "hand", 1136 + 260 * (1 - k), 985 + 300 * (1 - k), 150)
        c.sfx("click", a, -2)
    c.text("THE BIGGEST LIE", 580, 420, 120, RED, "A", c.w("terms", d=2.2), shadow=0)
    c.text("EVER TOLD", 580, 580, 160, RED, "A", c.w("conditions", d=2.6), shadow=0)


@shot("z4")
def z4(c):
    f = c.w("fake", d=2.2)
    m = c.w("more", d=4.2)
    if c.t < f - 0.2:
        c.ground("green")
        c.cam(960, 520, c.lin(1.0, 1.06))
        for i, d in enumerate((Doll(coat="suit", coatc=(70, 84, 110), glasses=True, hairc=(60, 44, 36)), Doll(coat="suit", coatc=(110, 80, 90), girl=True, hairc=(110, 70, 40)))):
            d.draw(c, 640 + i * 640, 1210, 920, face="smile")
        c.text("two researchers, 2016", 960, 130, 90, WHT, "M", 0.2)
    elif c.t < m - 0.1:
        c.ground("white")
        c.cam(960, 540, c.lin(1.0, 1.06, f))
        put(c, "phone", 960, 560, 511)
        c.text("NameDrop", 960, 380, 76, BLUE, "IB", f, shadow=0)
        c.text("the network\nthat isn't", 960, 520, 40, (110, 112, 122), "I", f + 0.2, shadow=0)
        put(c, "button", 960, 800, 330, arg=("Sign up", BLUE), t0=f + 0.4)
        c.stamp("FAKE", 1420, 420, f + 0.7, 200, -12)
    else:
        c.ground("sky")
        n = c.count(0, 543, m, 1.0)
        for r in range(2):
            for i in range(8):
                d = STU[(i * 2 + r) % 6]
                h = d.draw(c, 120 + i * 240 + (r % 2) * 110, 860 + r * 250, 560, face="flat", eyes="open", look=(0, 1), a=(12, 6), b=(44, 150))
                x, y = h["b"]
                c.line([(x - 26, y - 56), (x + 18, y - 56), (x + 18, y + 20), (x - 26, y + 20)], INK, 8, closed=True, fill=(150, 200, 250))
        c.roof(0.4, 300)
        c.text(n + " students", 960, 150, 170, WHT, "A", m)


@shot("z5")
def z5(c):
    """down the endless column"""
    c.ground("white")
    c.cam(960, 560, c.lin(1.3, 1.45))
    phone(c, 960, 560, 1000, scroll=60 + 1520 * ease(c.t / c.T, "in") ** 0.7, btn=False, hot=46)
    c.sfx("scroll", 0.0, -6, dur=c.T)


@shot("z6")
def z6(c):
    f = c.w("first-born", d=0.9)
    c.ground("white")
    q = c.k(0.0, 0.3, "out")
    S = terms(hot=46)
    s0 = S.hy - 250
    c.cam(960, 450, 1.45 + 0.55 * q)
    at = phone(c, 960, 560, 1000, scroll=s0, btn=False, hot=46)
    for i in range(2):                                                   # highlighter
        k = c.k(f - 0.4 + i * 0.2, 0.25)
        x0, y0 = at(54, 146 + (250 + i * 38 + 15) * 360 / 640)
        x1, _ = at(54 + (300 if i == 0 else 238) * k, 0)
        if k > 0:
            c.line([(x0, y0), (x1, y0)], (255, 226, 40), 21, 0.45)
    c.sfx("marker", f - 0.4, -4, dur=0.5)
    c.hud()
    put(c, "baby", 1590, 1090, 460, ay=1.0, t0=f, how="slide")


@shot("z7")
def z7(c):
    n = c.w("notice", d=1.9)
    c.ground("red")
    c.cam(960, 540, c.lin(1.0, 1.08))
    c.text(c.count(0, 98, 0.05, 0.8) + "%", 960, 440, 560, WHT, "A", 0.02)
    c.text("didn't notice", 960, 850, 130, WHT, "M", n - 0.4)


@shot("z8")
def z8(c):
    a = c.w("agree", d=0.7)
    c.tr("punch")
    c.ground("white")
    c.cam(960, 640, c.lin(1.3, 1.4))
    put(c, "button", 960, 620, 900 * (0.94 if c.t > a else 1), arg=("AGREE", (20, 90, 200) if c.t > a else BLUE))
    k = c.k(a - 0.3, 0.3, "in")
    put(c, "hand", 1110 + 200 * (1 - k), 820 + 260 * (1 - k), 300)
    c.sfx("click", a, 0)


@shot("z9")
def z9(c):
    c.tr("left")
    c.ground("paper")
    c.cam(960, 540, c.lin(1.0, 1.06))
    from s_lustig import govletter
    c.cut("lustig", 520, 1110, 900)
    S = sheet("gov", 620, 800, govletter, (248, 244, 232), 0.015)
    for i in range(3):
        c.sheet(S, 1290 + i * 90, 560 + i * 24, 0.92, -6 + i * 6, t0=c.w("fake", d=0.6) - 0.1 + i * 0.1, frm=(500, 0))


@shot("z10")
def z10(c):
    from s_mac import POY, cam_map
    c.tr("left")
    v = geo.View(c, cam_map(), (-80, 17, 1.6), (-81, 16.4, 1.8))
    x, y = v(*POY)
    c.cut("macg", 1480, 1120, 880)
    put(c, "flag_p", x + 90, y - 80, 260, t0=c.w("country", d=1.4) - 0.2, how="drop")


@shot("z11")
def z11(c):
    c.tr("left")
    c.photo("seraph", 0.5, 0.5, 1.05, z1=1.14, sat=0)
    c.vig(0.45)
    c.sheet(card(), 480, 760, 0.85, -7, t0=c.w("submarine", d=1.0) - 0.2, frm=(-600, 0))
    c.old(0.8, 0.25)


@shot("z12")
def z12(c):
    o = c.w("one", d=1.2)
    c.tr("left")
    c.ground("white")
    c.cam(960, 700, c.lin(1.25, 1.35))
    q = c.k(o - 0.35, 0.3, "in") if c.t < o + 0.1 else 1
    phone(c, 960, 560, 1000, scroll=300, checked=c.t > o, pressed=o < c.t < o + 0.25)
    thumbprint(c, 1000, 880 + 420 * (1 - q), 1.0, 1.0 if c.t > o else 0.2)
    c.sfx("click", o, 0)


@shot("z13")
def z13(c):
    """the lie count goes up all over the planet"""
    b = c.w("Billions", d=0.1)
    s = c.w("single", d=2.8)
    v = geo.View(c, geo.mp(-170, 190, 12, 3400, 1900, "dark"), (12, 18, 1.0), (12, 18, 1.08))
    import numpy as np
    r = np.random.default_rng(8)
    C = [(-74, 40), (-99, 19), (-46, -23), (-58, -34), (0, 51), (2, 48), (13, 52), (37, 55), (31, 30), (3, 6), (36, -1), (28, -26), (55, 25), (77, 28), (72, 19), (88, 22), (100, 13), (106, -6), (121, 14), (116, 39), (121, 31), (139, 35), (151, -33), (-118, 34), (-87, 41), (76, 43), (44, 33), (-3, 40), (12, 41), (24, 60)]
    for i in range(110):
        lo, la = C[i % 30]
        lo, la = lo + r.normal(0, 6), la + r.normal(0, 4)
        t0 = 0.05 + i * 0.03
        if c.t > t0:
            x, y = v(lo, la)
            k = c.k(t0, 0.25, "back")
            q = 20 * k
            c.line([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], None, 0, closed=True, fill=BLUE)
            c.line([(x - q * 0.55, y), (x - q * 0.1, y + q * 0.5), (x + q * 0.65, y - q * 0.5)], WHT, 6 * k)
    for i in range(12):
        c.sfx("click", 0.1 + i * 0.25, -8, pan=(-1) ** i * 0.5, p=1 + (i % 4) * 0.08)
    c.base(0.7, 330)
    c.text("every single day", 960, 940, 140, YEL, "M", s - 0.5)


@shot("z15")
def z15(c):
    c.ground("yellow")
    c.cam(960, 480, c.lin(1.0, 1.1))
    c.text("one more thing...", 960, 540, 190, INK, "M", 0.05, shadow=0)


@shot("z16")
def z16(c):
    s = c.w("subscribe", d=2.9)
    c.ground("white")
    c.cam(960, 640, c.lin(1.15, 1.3))
    on = c.t > s
    p = c.k(s - 0.02, 0.16, "back") if on else 1
    put(c, "button", 960, 600, 900 * (0.92 + 0.08 * p), arg=("SUBSCRIBED", (110, 112, 120)) if on else ("SUBSCRIBE", (226, 22, 28)))
    if c.t > s - 0.5:
        k = c.k(s - 0.5, 0.45, "io")
        put(c, "hand", 1120 + 330 * (1 - k), 800 + 280 * (1 - k), 270)
    c.sfx("click", s, 0)
    c.sfx("ding", s + 0.06, -6)


@shot("z17")
def z17(c):
    """section 47: he has read this far, so he has agreed"""
    t = c.w("terms", d=0.7)
    c.ground("desk")
    c.cam(960, 540, c.lin(1.0, 1.05))

    def last(d, z, im):
        d.text((70 * z, 60 * z), "47. Subscribing", font=font("IB", 58 * z), fill=(24, 24, 30))
        for i, s in enumerate(("Anyone who watches this video", "to the end is subscribed.", "No refunds.")):
            d.text((70 * z, (180 + i * 84) * z), s, font=font("I", 54 * z), fill=(60, 60, 70))
        d.text((70 * z, 470 * z), "signed: you", font=font("C", 86 * z), fill=(30, 50, 150))
    c.sheet(sheet("last", 1000, 640, last, (252, 252, 252), 0.008), 960, 540, 1.25, -2, t0=0.0, frm=(0, 700))
    c.circle(780, 800, 300, 90, t + 0.3, 0.4, w=12)
