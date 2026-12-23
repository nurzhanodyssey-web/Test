"""Half-Hangit Maggie, painted: the coffin in the opening and six scenes; then the ancestors of the finale"""
from kitp import *  # noqa: F401,F403
from p_dexter import casket

PALE = (1.35, 1.32, 1.25)


def fright(name, x, y, t0, d, height=560, delay=0.0, **kw):
    return runner(name, x, y, t0, d, 760, height, delay, **kw)


def rise(cx, cy, s, t0, wave=1.4):
    """Maggie sits up in the coffin"""
    m = bust("maggie", cx - 20 * s, cy - 238 * s / 1.12, 570 * s / 1.12, rot=seq([(t0, -84), (t0 + 0.38, 7, "o"), (t0 + 0.62, 0)]), nod=add(idle(1.2), seq([(t0 + 0.55, 0), (t0 + 0.95, 14), (t0 + 1.35, 14), (t0 + 1.7, -8)])),
             armL=seq([(t0, 0), (t0 + wave, 0), (t0 + wave + 0.3, -120, "back"), (9e9, -120)]), foreL=lambda t: -10 + (16 * math.sin(13 * t) if t > t0 + wave + 0.2 else 0), vis=lambda t: t >= t0)
    m.clip = cy - 235 * s / 1.12
    return m


def flylid(cx, cy, s, t0, kn, shift=None, dirn=1):
    fl = lambda t: max(0, t - t0)  # noqa: E731
    sh = shift or (lambda t: 0)
    return prop("coffin_lid", lambda t: cx + kn(t) * 0.5 + sh(t) + dirn * 520 * fl(t), cy, rot=lambda t: kn(t) * 0.10 + sh(t) * 0.05 + dirn * 210 * fl(t), scale=s, lift=lambda t: 1150 * fl(t) - 1500 * fl(t) ** 2 + abs(kn(t)) * 0.8 + abs(sh(t)) * 0.12, shadow=0)


@p("in_fun")
def _():
    w = wt("in_fun")
    tl = w("woke") - 0.08
    kn = lambda t: 4 * math.sin(60 * t) * ease((t - tl + 0.5) / 0.3) * (t < tl)  # noqa: E731
    cx, cy, s = 960, 965, 1.12
    b, f = casket(cx, cy, s, kn)
    n = [fright("mourner1", 420, 965, tl + 0.12, -1, 600), fright("mourner2", 1430, 940, tl + 0.10, 1, 550, 0.05), fright("minister", 1640, 985, tl + 0.18, 1, 600, 0.02), fright("neighbor1", 230, 930, tl + 0.2, -1, 560)]
    cam = Cam(x=960, y=seq([(0, 640), (tl, 640), (tl + 0.5, 610), (99, 640)]), zoom=seq([(0, 1.16), (tl, 1.25), (tl + 0.5, 1.12), (99, 1.24)]))
    return scene("in_fun", pal("road") + n + [b, rise(cx, cy, s, tl + 0.14, 0.9), f, flylid(cx, cy, s, tl, kn)], cam)


@p("mg_1724")
def _():
    w = wt("mg_1724")
    ts, th, tc = w("sentenced"), w("hanged"), w("crowd")
    jud = figure("judge", 500, 950, 590, armL=seq([(ts - 0.3, -8), (ts + 0.1, -98, "back"), (th - 0.2, -92), (th + 0.3, -60)]), foreL=seq([(ts - 0.3, -10), (ts + 0.1, 6)]), nod=add(idle(1.4), seq([(ts, 0), (ts + 0.2, 5), (ts + 0.5, 0)])), torso=idle(0.5, 0.8))
    q = ts + 0.35
    mag = figure("maggie", 1000, 965, 555, flip=True, armL=add(seq([(q, -8), (q + 0.35, -46, "o"), (9, -40)]), idle(2, 1.3)), foreL=seq([(q, 0), (q + 0.4, -52)]), armR=seq([(q, 6), (q + 0.4, 22)]),
                 nod=lambda t: idle(1.2)(t) + (13 * math.sin(2 * math.pi * 1.7 * (t - q)) * ease((t - q) / 0.2) * (1 - ease((t - q - 1.3) / 0.3)) if t > q else 0))
    grd = figure("guard", 1235, 955, 590, flip=True, armL=add(-6, idle(1.2, 0.9)), nod=idle(1.3, 0.8, 0.4))
    gal = prop("gallows", 1530, 915, scale=0.92, z=0.88, width=380, cast=(0.5, 0.12))
    up = lambda k: (lambda t: 420 * (ease((t - th - 0.05 - 0.1 * k) / 0.5, "o") - 1) + 14 * abs(math.sin(5 * t + 2 * k)))  # noqa: E731
    fg = dim(*[figure(nm, x, 1500, 760, flip=fl, z=1.3, lift=up(k), nod=idle(3, 1.2, k * 0.2), armL=lambda t, k=k: (-150 + 12 * math.sin(7 * t + k)) if k % 2 else -8) for k, (nm, x, fl) in enumerate((("neighbor2", 330, False), ("mourner1", 720, False), ("girl", 1090, True), ("neighbor1", 1420, True), ("miner2", 1760, True)))])
    cam = Cam(x=seq([(0, 940), (2.5, 960), (th - 0.2, 940), (th + 0.9, 1240), (99, 1290)]), y=seq([(0, 95), (0.45, 95), (2.2, 540), (ts, 585), (th - 0.2, 590), (th + 0.9, 520), (99, 500)]), zoom=seq([(0, 1.05), (2.2, 1.02), (th - 0.2, 1.13), (th + 0.9, 1.20), (99, 1.26)]))
    n = DUR["mg_1724"] / 24
    return scene("mg_1724", pal("edin") + [gal, jud, grd, mag] + fg, cam, vig(0.28, dark=lambda t: 0.92 * ease((t - n + 0.42) / 0.4)), over_=[Title("1724", "in edinburgh", 0.35, 2.3, y=270), Title("", "Maggie Dickson", ts - 1.05, ts + 1.2, y=120, size=150)])


def wagon(X, y, s=1.0):
    st = 0.5 * 311 * s                                               # the axle
    a = prop("cart", X, y, scale=s, lift=lambda t: 3.5 * abs(math.sin(X(t) / 23)), rot=lambda t: 0.5 * math.sin(X(t) / 31), width=300)
    r = 0.434 * 311 * s
    w_ = prop("wheel", X, lambda t: y - r + 20 * s, scale=s, rot=lambda t: math.degrees(X(t) / r), shadow=0)
    return a, w_


@p("mg_road")
def _():
    w = wt("mg_road")
    X = lambda t: 520 + 190 * t  # noqa: E731
    c, wh = wagon(X, 965, 1.12)
    m1 = walk("mourner1", lambda t: X(t) + 640, 960, 590, armL=lambda t: 12, armR=lambda t: 34, foreR=lambda t: 0, foreL=lambda t: 0, torso=9, step=135)
    m2 = walk("mourner2", lambda t: X(t) - 420, 965, 545, armL=lambda t: -40, foreL=lambda t: -112, nod=lambda t: 8 + idle(2, 1.2)(t), hold=[held("mourner2", "hanky", k=0.9)], lift=lambda t: 7 * abs(math.sin(X(t) / 48)))
    mn = walk("minister", lambda t: X(t) - 620, 985, 590, armL=lambda t: -46, foreL=lambda t: -70, step=135)
    birds = pil(60, 30, lambda d, q, im: (d.line((4 * q, 6 * q, 28 * q, 22 * q), fill=(40, 40, 48, 255), width=5 * q), d.line((28 * q, 22 * q, 56 * q, 6 * q), fill=(40, 40, 48, 255), width=5 * q)))
    sw = Swarm(birds, 5, lambda k, t: (400 + 170 * k + 60 * t, 240 + 34 * math.sin(k * 2.1), 6 * math.sin(6 * t + k), 0.8 + 0.25 * math.sin(9 * t + k)), z=0.3)
    cam = Cam(x=lambda t: 760 + 150 * t, y=seq([(0, 560), (99, 590)]), zoom=seq([(0, 1.05), (99, 1.14)]))
    return scene("mg_road", pal("road") + [sw, mn, m2, c, wh, m1], cam, vig(0.30, (0.94, 0.96, 1.0), 0.86))


DUSK = (1.06, 0.92, 0.80)


@p("mg_inn")
def _():
    w = wt("mg_inn")
    ti, tl = w("inn"), w("long")
    c, wh = wagon(lambda t: 520, 950, 1.0)
    dr = lambda d: (lambda t: ease((t - ti - d) / 0.35) * (1 - ease((t - ti - d - 0.95) / 0.35)) + ease((t - tl - 0.1 - d) / 0.35))  # noqa: E731
    sway = lambda t: 5 * math.sin(2.6 * t) * ease((t - tl) / 0.5)  # noqa: E731

    def drinker(nm, x, y, h, fl, d, **kw):
        k = dr(d)
        return walk(nm, seq([(0, x - 420), (ti + 0.1, x)]), y, h, flip=fl, armL=lambda t: -30 - 42 * k(t), foreL=lambda t: -62 - 66 * k(t), nod=lambda t: idle(1.4, 1, d)(t) - 15 * k(t), torso=lambda t: sway(t + d) - 4 * k(t),
                    hold=[held(nm, "mug", k=1.35, rot=lambda t: 86 + 80 * k(t) - 0 * t, vis=lambda t: t > ti - 0.5)], **kw)
    m1 = drinker("mourner1", 1130, 960, 590, False, 0.0)
    mn = drinker("minister", 1480, 985, 595, False, 0.22)
    m2 = drinker("mourner2", 1310, 925, 540, False, 0.4)
    cam = Cam(x=seq([(0, 860), (ti, 1080), (99, 1130)]), y=seq([(0, 560), (99, 600)]), zoom=seq([(0, 1.08), (ti + 0.4, 1.22), (99, 1.30)]))
    return scene("mg_inn", pal("moor") + [c, wh, m2, m1, mn], cam, vig(0.34, DUSK), over_=[Title("", "still in the coffin", ti + 0.25, tl - 0.1, x=960, y=110, size=120)])


@p("mg_knock")
def _():
    w = wt("mg_knock")
    tk, tl, ts, tr = w("knock"), w("lid"), w("sits"), w("mourners")
    K = (tk - 0.02, tk + 0.24, tk + 0.72, tk + 0.95)
    kn = lambda t: sum(5.0 * math.exp(-(t - k) * 9) * math.sin(70 * (t - k)) for k in K if t >= k) + 3.0 * math.sin(55 * t) * ease((t - tl) / 0.1) * (1 - ease((t - ts + 0.1) / 0.1))  # noqa: E731
    sh = lambda t: 46 * ease((t - tl - 0.05) / 0.35) + 20 * ease((t - tl - 0.7) / 0.3) if t < ts else 66  # noqa: E731
    cx, cy, s = 960, 965, 1.12
    b, f = casket(cx, cy, s, kn)
    lid = flylid(cx, cy, s, ts - 0.12, kn, sh, -1)
    j = lambda q: (lambda t: 14 * hop(t, tk + q, 1, 0.3, 1) * 1.6)  # noqa: E731
    look = lambda t: 6 * ease((t - tk) / 0.3)  # noqa: E731

    def mk(nm, x, y, h, d, dl):
        r = fright(nm, x, y, ts + 0.75 + dl, d, h)
        l0, n0 = r.lift, None
        r.lift = lambda t: l0(t) + j(dl)(t)
        return r
    n = [mk("mourner1", 1500, 975, 600, 1, 0.05), mk("mourner2", 420, 950, 545, -1, 0.0), mk("minister", 1690, 995, 600, 1, 0.12)]
    mug = Swarm("mug", 1, lambda k, t: (1465, 690 + 1500 * max(0, t - ts - 0.8) ** 2, 300 * max(0, t - ts - 0.8), 1.3) if ts + 0.8 < t < ts + 1.45 else None)
    sit = rise(cx, cy, s, ts, 1.1)
    grp = n[1:2] + [b, sit, f, lid] + n[:1] + n[2:] + [mug]
    for q in n + [sit]:
        q.light = const(PALE)
    kk = [Card(words("KNOCK", z, (255, 236, 190), 9), x, y, k, k + 0.42, rot=r, screen=False, d=0.12) for z, x, y, k, r in ((96, 760, 560, K[0], -8), (110, 1180, 520, K[1], 7), (96, 800, 540, K[2], -5), (118, 1170, 500, K[3], 9))]
    cam = Cam(x=seq([(0, 1060), (tk, 960), (99, 970)]), y=seq([(0, 520), (tk, 610), (ts, 640), (ts + 0.6, 610), (99, 610)]), zoom=seq([(0, 1.03), (tk, 1.22), (tl + 0.5, 1.36), (ts + 0.5, 1.18), (99, 1.22)]))
    return scene("mg_knock", pal("moor") + grp, cam, vig(0.30), over_=[Title("", "later that day", 0.1, tk - 0.35, y=120, size=140, col=((0.95, 0.75, 0.70), (1, 1, 1)))] + kk, night_=(1.0, 960, 720))


def parch(lines, w=640, h=430):
    """law paper: [(text, ticked)]"""
    def fn(d, q, im):
        r = np.random.default_rng(2)
        P = []
        for k in range(40):
            P.append(((14 + (w - 28) * k / 39) * q, (16 + r.uniform(-4, 4)) * q))
        for k in range(26):
            P.append(((w - 14 + r.uniform(-5, 5)) * q, (16 + (h - 32) * k / 25) * q))
        for k in range(40):
            P.append(((w - 14 - (w - 28) * k / 39) * q, (h - 16 + r.uniform(-5, 5)) * q))
        for k in range(26):
            P.append(((14 + r.uniform(-5, 5)) * q, (h - 16 - (h - 32) * k / 25) * q))
        d.polygon(P, fill=(238, 220, 176, 255), outline=(112, 80, 44, 255), width=5 * q)
        d.text((w * q / 2, 72 * q), "THE LAW", font=ImageFont.truetype(SERIF, 52 * q), fill=(74, 40, 24, 255), anchor="mm")
        d.line((70 * q, 112 * q, (w - 70) * q, 112 * q), fill=(112, 80, 44, 255), width=3 * q)
        for k, (a, ok) in enumerate(lines):
            y = 175 + 78 * k
            d.rectangle((66 * q, (y - 22) * q, 110 * q, (y + 22) * q), outline=(74, 40, 24, 255), width=5 * q)
            d.text((136 * q, y * q), a, font=ImageFont.truetype(SERIF, 42 * q), fill=(74, 40, 24, 255), anchor="lm")
            if ok == 1:
                d.line(((72 * q, (y - 2) * q), (86 * q, (y + 16) * q), (120 * q, (y - 34) * q)), fill=(30, 130, 54, 255), width=11 * q, joint="curve")
            elif ok == 2:
                d.text((88 * q, y * q), "?", font=ImageFont.truetype(FONT, 56 * q), fill=(196, 28, 30, 255), anchor="mm")
    return pil(w, h, fn)


@p("mg_law")
def _():
    w = wt("mg_law")
    tp, t1, t2, tn, tw = w("problem"), w("sentenced"), w("hanged"), w("nobody"), w("twice")
    A = [("sentenced to hang", 0), ("hanged", 0), ("dead", 0)]
    im = [parch(A), parch([(A[0][0], 1)] + A[1:]), parch([(A[0][0], 1), (A[1][0], 1), A[2]]), parch([(A[0][0], 1), (A[1][0], 1), (A[2][0], 2)])]
    ts = [t1 - 0.45, t1 + 0.25, t2 + 0.2, t2 + 0.95, tn + 0.1]
    cd = []
    for k in range(4):
        c = Card(im[k], 1370, 215, ts[k], ts[k + 1], rot=2, screen=False, d=0.4 if k == 0 else 0.001, kind="back" if k == 0 else "o", scale=lambda t: 0.80)
        cd.append(c)
    scr = lambda t: ease((t - tp + 0.15) / 0.4) * (1 - ease((t - t1 + 0.1) / 0.3)) + ease((t - t2 - 0.9) / 0.3) * (1 - ease((t - tn - 0.05) / 0.3))  # scratches his head  # noqa: E731
    thr = lambda t: ease((t - tn - 0.25) / 0.3, "back")  # noqa: E731
    jud = figure("judge", 610, 880, 600, armL=lambda t: -10 - 118 * scr(t) - 96 * thr(t) - 50 * (1 - scr(t)) * (1 - thr(t)) * (0.5 + 0.5 * math.sin(3 * t)) * ease((t - t1) / 0.3), foreL=lambda t: -14 - (96 + 9 * math.sin(22 * t)) * scr(t) - 20 * thr(t), armR=lambda t: 8 + 100 * thr(t), foreR=lambda t: 20 * thr(t),
                 nod=lambda t: idle(1.4)(t) + 7 * scr(t) - 4 * thr(t), shadow=0)
    desk = prop("jdesk", 600, 965, scale=1.02, width=380)
    pap = Swarm(pil(60, 80, lambda d, q, m: (d.rectangle((3 * q, 3 * q, 57 * q, 77 * q), fill=(246, 238, 216, 255), outline=(120, 96, 66, 255), width=2 * q), [d.line((12 * q, (18 + 11 * k) * q, 48 * q, (18 + 11 * k) * q), fill=(130, 112, 90, 255), width=2 * q) for k in range(5)])), 22,
                lambda k, t: None if t < tn + 0.3 else (610 + (k - 10.5) * 62 * (1 - math.exp(-2.4 * (t - tn - 0.3))), 560 - 560 * (1 + 0.3 * math.sin(k * 2.7)) * (1 - math.exp(-3 * (t - tn - 0.3))) + 260 * max(0, t - tn - 0.55) ** 1.3 + 0 * k, 50 * math.sin(3 * t + k), 0.9))
    hp = lambda t: ease((t - tn - 0.9) / 0.35, "back")  # noqa: E731
    sg = lambda t: ease((t - tp) / 0.3) * (1 - ease((t - t1) / 0.4))  # noqa: E731
    mag = figure("maggie", 1080, 970, 560, flip=True, armL=lambda t: -10 - 26 * sg(t) - 128 * hp(t), foreL=lambda t: -10 - 66 * sg(t) - 10 * hp(t), armR=lambda t: 8 + 26 * sg(t) + 124 * hp(t), foreR=lambda t: 66 * sg(t) + 10 * hp(t), nod=lambda t: idle(1.4, 1, 0.3)(t) - 4 * hp(t), lift=lambda t: 44 * abs(math.sin(7.5 * t)) * hp(t))
    grd = figure("guard", 1660, 985, 600, flip=True, nod=lambda t: idle(1.3, 0.8, 0.4)(t) + 7 * ease((t - tw) / 0.4), armL=lambda t: -8 - 124 * ease((t - tw) / 0.35), foreL=lambda t: -8 - 104 * ease((t - tw) / 0.35))
    cam = Cam(x=seq([(0, 640), (tp + 0.2, 760), (t1, 960), (tn, 960), (tn + 0.7, 900), (99, 930)]), y=seq([(0, 520), (tp + 0.2, 500), (t1 - 0.3, 490), (tn, 500), (99, 560)]), zoom=seq([(0, 1.30), (tp, 1.26), (t1, 1.10), (tn, 1.12), (tn + 0.7, 1.13), (99, 1.20)]))
    return scene("mg_law", pal("court") + [jud, desk, mag, grd, pap], cam, vig(0.32, (1.03, 0.99, 0.93)), over_=cd)


@p("mg_home")
def _():
    w = wt("mg_home")
    ty = w("lived")
    X = lambda t: 520 + 215 * t  # noqa: E731
    mag = walk("maggie", X, 965, 570, armR=lambda t: 128, foreR=lambda t: 40, armL=lambda t: -10 + 26 * math.sin(X(t) / 48), foreL=-14, nod=lambda t: -4 + 4 * math.sin(X(t) / 48), torso=lambda t: 2.0 * math.sin(X(t) / 48), lift=lambda t: 15 * abs(math.sin(X(t) / 48)),
               hold=[], hand="foreR")
    b = prop("bundle", lambda t: X(t) + 46, 745, scale=1.05, rot=lambda t: -42 + 2.4 * math.sin(X(t) / 48), lift=lambda t: 15 * abs(math.sin(X(t) / 48)), shadow=0)
    N = Num(lambda t: str(1724 + int(round(40 * ease((t - ty) / 1.15)))), "still very much alive", ty - 0.35, 99, y=150, size=150)
    cam = Cam(x=lambda t: 760 + 170 * t, y=seq([(0, 580), (99, 560)]), zoom=seq([(0, 1.12), (99, 1.06)]))
    return scene("mg_home", pal("road") + [b, mag], cam, vig(0.24, (1.05, 1.02, 0.95)), over_=[N])


@p("mg_pub")
def _():
    w = wt("mg_pub")
    tp, to, th = w("pub"), w("overlooks"), w("hanged")
    gal = prop("gallows", 430, 900, scale=0.80, z=0.86, width=330, cast=(0.5, 0.12))
    sg = prop("pubsign", 1365, 955, scale=0.95, width=60, cast=(0.5, 0.12))
    ch = lambda t: ease((t - tp - 0.1) / 0.4, "back")  # noqa: E731
    cl = lambda t: 6 * math.sin(5 * t)  # noqa: E731
    H_ = figure("hero", 1745, 975, 590, flip=True, armL=lambda t: -14 - 40 * ch(t) + 0.4 * cl(t), foreL=lambda t: -24 - 26 * ch(t), armR=lambda t: 6, nod=idle(1.5), hold=[held("hero", "mug", k=1.4, rot=lambda t: 124 - 0 * t)])
    gh = lambda t: ease((t - th + 0.35) / 0.5)  # noqa: E731
    M_ = figure("maggie", 975, 955, 555, armL=lambda t: -14 - 60 * gh(t) - 0.4 * cl(t), foreL=lambda t: -24 - 30 * gh(t), nod=idle(2, 1.1, 0.3), lift=lambda t: 30 + 16 * math.sin(2.4 * t), alpha=lambda t: 0.62 * gh(t), hold=[held("maggie", "mug", k=1.4, rot=124)], shadow=0)
    M_.light = const((1.0, 1.25, 1.45))
    M_.vis = lambda t: t > th - 0.35
    pg = pil(64, 48, lambda d, q, im: (d.ellipse((10 * q, 16 * q, 48 * q, 38 * q), fill=(116, 122, 136, 255)), d.ellipse((38 * q, 5 * q, 56 * q, 23 * q), fill=(84, 98, 110, 255)), d.polygon([(54 * q, 12 * q), (63 * q, 15 * q), (54 * q, 18 * q)], fill=(210, 160, 80, 255)), d.polygon([(14 * q, 20 * q), (0, 32 * q), (18 * q, 32 * q)], fill=(84, 90, 104, 255)), d.line((26 * q, 36 * q, 26 * q, 46 * q), fill=(200, 90, 80, 255), width=3 * q), d.line((34 * q, 36 * q, 34 * q, 46 * q), fill=(200, 90, 80, 255), width=3 * q)))
    pig = Swarm(pg, 6, lambda k, t: (300 + 95 * k + 40 * math.sin(0.7 * t + k), 965 + 16 * (k % 3) - 9 * abs(math.sin(7 * t + k * 2)), 10 * math.sin(7 * t + 2 * k), 0.95))
    cam = Cam(x=seq([(0, 1300), (to, 1260), (to + 0.9, 900), (th - 0.2, 930), (th + 0.4, 1240), (99, 1260)]), y=seq([(0, 330), (0.9, 520), (to, 560), (99, 580)]), zoom=seq([(0, 1.18), (to, 1.24), (to + 0.9, 1.05), (99, 1.16)]))
    return scene("mg_pub", pal("edin") + [gal, pig, sg, M_, H_], cam, over_=[Title("Today", "grassmarket, edinburgh", 0.2, to - 0.15, x=500, y=150, size=122)])


# ---------------------------------------------------------------------- finale
def slide(L, t0, t1, first=False, last=False, d=0.42):
    """this world comes in from the right at t0 and leaves to the left at t1"""
    dx = lambda t: (0 if first else 2100 * (1 - ease((t - t0 + d / 2) / d))) - (0 if last else 2100 * ease((t - t1 + d / 2) / d))  # noqa: E731
    for l in L:
        l.dx = dx
        l.vis = lambda t: (first or t > t0 - d / 2) and (last or t < t1 + d / 2)
    return dx


@p("tp_surv")
def _():
    w = wt("tp_surv")
    a, b, c, d = w("plague") - 0.12, w("wars") - 0.12, w("winters") - 0.12, w("bears") - 0.12
    L0, L1, L2, L3, L4 = pal("road"), pal("edin"), pal("road"), pal("snow"), pal("moor")
    slide(L0, 0, a, first=True)
    s1, s2, s3, s4 = slide(L1, a, b), slide(L2, b, c), slide(L3, c, d), slide(L4, d, 99, last=True)
    q = lambda t0, t1, e=0.2: (lambda t: ease((t - t0) / e) * (1 - ease((t - t1) / e)))  # noqa: E731
    pl, wa, wi, be = q(a + 0.25, b), q(b + 0.05, c), q(c + 0.05, d), q(d + 0.32, 99)
    X = lambda t: 900 - 1500 * max(0, t - d - 0.62) ** 2 / (max(0, t - d - 0.62) + 0.35)  # noqa: E731
    run_ = lambda t: ease((t - d - 0.55) / 0.15)  # noqa: E731
    ph = lambda t: 2 * math.pi * 2.6 * t  # noqa: E731
    P_ = figure("peasant", X, 965, 590, legL=lambda t: 30 * run_(t) * math.sin(ph(t)), legR=lambda t: -30 * run_(t) * math.sin(ph(t)), torso=lambda t: -9 * pl(t) - 5 * wa(t) + 5 * wi(t) + 1.6 * math.sin(34 * t) * wi(t) - 9 * run_(t),
                armL=lambda t: -8 - 60 * pl(t) - 74 * wa(t) - 62 * wi(t) - 130 * be(t) + 10 * math.sin(17 * t) * be(t), foreL=lambda t: -8 - 92 * pl(t) - 40 * wa(t) - 100 * wi(t) - 20 * be(t), armR=lambda t: 6 - 40 * wi(t) + 124 * be(t), foreR=lambda t: -86 * wi(t) + 20 * be(t),
                nod=lambda t: idle(1.4)(t) - 5 * pl(t) + 8 * wa(t) + 5 * wi(t) - 8 * be(t), lift=lambda t: 5 * abs(math.sin(24 * t)) * wi(t) + hop(t, d + 0.3, 1, 0.35, 90) + 14 * run_(t) * abs(math.sin(ph(t))),
                hold=[held("peasant", "shield", k=1.15, vis=lambda t: b - 0.05 < t < c + 0.05)])
    D = figure("doctor", lambda t: 1330 + s1(t) - 75 * (t - a), 975, 610, flip=True, armL=lambda t: -78 + 6 * math.sin(6 * t), foreL=-10, lift=lambda t: 10 + 8 * math.sin(4 * t))
    D.vis = lambda t: a - 0.3 < t < b + 0.3
    ar = np.random.default_rng(4).uniform(0, 1, (30, 3))

    def arr(k, t):
        t0 = b - 0.1 + 0.052 * k
        if k > (c - b) / 0.052 or t < t0:
            return None
        u = t - t0
        hit = k % 5 == 1 and k < 16
        x1 = 1100 + 30 * ((k * 7) % 5 - 2) if hit else 1120 + 720 * ar[k, 0]
        y1 = 380 + 34 * ((k * 3) % 5 - 2) if hit else 950 + 50 * ar[k, 1]
        T1 = 0.42
        if u > T1:
            if t > c + 0.25:
                return None
            u = T1
        f = u / T1
        x0, y0 = x1 + 900, y1 - 620
        return (x0 + (x1 - x0) * f + s2(max(t, b + 0.3)) * (0 if hit else 1) + (0 if t < c - 0.1 else (s2(t) if hit else 0)), y0 + (y1 - y0) * f, 180 - 34 - 0 * u, 0.85)
    arrows = Swarm("arrow", 30, arr)
    fl = Swarm(pil(20, 20, lambda dd, qq, im: dd.ellipse((3 * qq, 3 * qq, 17 * qq, 17 * qq), fill=(255, 255, 255, 235))), 150, lambda k, t: None if not (c - 0.1 < t < d + 0.15) else ((k * 137.5) % 2000 - 60 + 60 * math.sin(2 * t + k) - 260 * ((t * 0.7 + k * 0.071) % 1), (((t * (0.42 + 0.2 * (k % 3))) + k * 0.0713) % 1) * 1160 - 40, 0, 0.5 + 0.35 * (k % 4)))
    B = prop("bearp", lambda t: 1290 + s4(t), 960, scale=1.06, lift=lambda t: 640 * ease((t - d - 0.16) / 0.3, "back") - 640 if t < d + 0.6 else 22 * abs(math.sin(9 * t)), rot=lambda t: 5 * math.sin(9 * t), width=200)
    B.clip = 965
    B.vis = lambda t: t > d
    cam = Cam(x=960, y=seq([(0, 585), (99, 585)]), zoom=lambda t: 1.10 + 0.012 * t)
    v = vig(0.28)

    def gr(im, t):
        k = pl(t)
        g = im.mean(2, keepdims=True)
        im = im * (1 - 0.75 * k) + 0.75 * k * (g * 0.5 + im * 0.5) * np.array([0.60, 0.74, 0.50], np.float32)
        k = wa(t)
        im = im * (1 - k) + k * im * np.array([1.05, 0.80, 0.66], np.float32)
        return v(im, t)
    tt = [Title("", s, x + 0.1, y - 0.1, y=125, size=180, col=((1, 1, 1), (1, 1, 1))) for s, x, y in (("the plague", a, b), ("the wars", b, c), ("the winters", c, d), ("the bears", d, 99))]
    return scene("tp_surv", L0 + L1 + L2 + L3 + L4 + [B, D, P_, arrows, fl], cam, gr, over_=tt)


@p("tp_meet")
def _():
    w = wt("tp_meet")
    tm, tr = w("meet"), w("right")
    X1 = seq([(0, 120), (tr - 0.05, 800)])
    X2 = seq([(0, 1840), (tr - 0.05, 1090)])
    k = lambda t: ease((t - tr - 0.05) / 0.4, "back")  # noqa: E731
    a = walk("peasant", X1, 965, 590, armL=lambda t: -8 + 16 * math.sin(X1(t) / 46) * (1 - k(t)) - 56 * k(t), foreL=lambda t: -10 - 16 * k(t), torso=lambda t: 4 * k(t))
    g = walk("girl", X2, 965, 550, flip=True, armL=lambda t: -8 + 12 * math.sin(X2(t) / 46) * (1 - k(t)) - 52 * k(t), foreL=lambda t: -10 - 18 * k(t), torso=lambda t: 3 * k(t), lift=lambda t: 8 * abs(math.sin(X2(t) / 46)) * (1 - k(t)), nod=lambda t: idle(1.5)(t) + 5 * k(t))
    h = Card(pic("props", "heart"), 945, lambda t: 330 - 14 * math.sin(3 * t), tr + 0.2, 99, screen=False, d=0.4, scale=lambda t: 0.34 * (1 + 0.09 * abs(math.sin(6.5 * t))))
    hs = Swarm("heart", 12, lambda k_, t: None if t < tr + 0.35 + 0.08 * k_ else (945 + (k_ - 5.5) * 42 + 24 * math.sin(3 * t + k_), 420 - 190 * (t - tr - 0.35 - 0.08 * k_), 12 * math.sin(3 * t + k_), 0.15 + 0.05 * (k_ % 3), max(0, 1 - 0.7 * (t - tr - 0.35 - 0.08 * k_))))
    dg = walk("captain", lambda t: 1300 + 165 * t, 895, 500)
    lady = walk("mourner2", lambda t: 640 - 150 * t, 900, 470, flip=True)
    cam = Cam(x=960, y=seq([(0, 590), (99, 575)]), zoom=seq([(0, 1.05), (tr, 1.14), (99, 1.26)]))
    return scene("tp_meet", pal("road") + [lady, dg, a, g, hs], cam, vig(0.24, (1.06, 1.01, 0.94)), over_=[h])


@p("tp_ice")
def _():
    fl_ = [prop("logs", 980, 985, scale=1.0, width=190)]
    for k, (dx, s) in enumerate(((-46, 0.72), (44, 0.66), (0, 1.0))):
        fl_.append(prop("flame", 980 + dx, 965, scale=lambda t, s=s, k=k: s * 0.62 * (1 + 0.12 * math.sin(17 * t + 2 * k)), rot=lambda t, k=k: 5 * math.sin(11 * t + 1.7 * k), shadow=0))
    c1 = figure("caveman", 560, 965, 590, armL=lambda t: -62 + 4 * math.sin(3 * t), foreL=-24, armR=20, nod=idle(1.6, 1.2), torso=lambda t: 4 + 1.0 * math.sin(30 * t) * 0.5, hold=[held("caveman", "spear", side="R", rot=-32, k=0.92)], hand="foreR")
    c2 = figure("cavewoman", 1400, 968, 560, flip=True, armL=lambda t: -64 + 4 * math.sin(3.3 * t + 1), foreL=-26, armR=lambda t: 0, nod=idle(1.6, 1.2, 0.4), torso=lambda t: 4 + 0.5 * math.sin(31 * t))
    mm = [prop("mammoth", lambda t, x=x: x + 58 * t, y, scale=s, z=0.62, lift=lambda t, x=x: 4 * abs(math.sin(3.2 * t + x)), rot=lambda t, x=x: 1.1 * math.sin(3.2 * t + x), width=420, cast=(0.4, 0.10)) for x, y, s in ((-20, 770, 0.40), (820, 792, 0.52), (1500, 768, 0.30))]
    for q in mm:
        q.light = const((1.20, 1.28, 1.42))
    sn = Swarm(pil(20, 20, lambda d, q, im: d.ellipse((3 * q, 3 * q, 17 * q, 17 * q), fill=(255, 255, 255, 235))), 170, lambda k, t: ((k * 137.5) % 2050 - 60 + 50 * math.sin(2 * t + k) - 200 * ((t * 0.6 + k * 0.071) % 1), (((t * (0.34 + 0.16 * (k % 3))) + k * 0.0713) % 1) * 1180 - 50, 0, 0.45 + 0.35 * (k % 4)))
    v = vig(0.34, (0.92, 0.97, 1.06))

    def gr(im, t):
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        q = np.exp(-(((x - 985) / 420) ** 2 + ((y - 800) / 260) ** 2))[..., None] * (0.9 + 0.1 * math.sin(13 * t) * math.sin(7 * t))
        return v(im * (0.86 + 0.0 * t) + im * q * np.array([0.50, 0.30, 0.08], np.float32), t)
    cam = Cam(x=seq([(0, 900), (99, 960)]), y=seq([(0, 560), (99, 590)]), zoom=lambda t: 1.06 + 0.045 * t)
    return scene("tp_ice", pal("snow") + mm + [c1, c2] + fl_ + [sn], cam, gr, over_=[Title("", "20,000 years ago", 0.25, 99, y=120, size=160)])


if __name__ == "__main__":
    main(sys.argv)
