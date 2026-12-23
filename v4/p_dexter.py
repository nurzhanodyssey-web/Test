"""Timothy Dexter, painted: nine little scenes"""
from kitp import *  # noqa: F401,F403


def homework(d, q, im):
    d.rectangle((4 * q, 4 * q, 176 * q, 226 * q), fill=(247, 240, 222, 255), outline=(60, 48, 40, 255), width=4 * q)
    f = ImageFont.truetype(SERIF, 25 * q)
    d.text((90 * q, 32 * q), "Homework", font=f, fill=(50, 40, 36, 255), anchor="mm")
    for k in range(6):
        d.line((22 * q, (66 + 24 * k) * q, (158 - 34 * (k % 3 == 2)) * q, (66 + 24 * k + (k % 2) * 2) * q), fill=(120, 112, 104, 255), width=3 * q)
    d.text((124 * q, 164 * q), "F", font=ImageFont.truetype(SERIF, 92 * q), fill=(206, 26, 30, 255), anchor="mm")
    d.ellipse((78 * q, 112 * q, 170 * q, 214 * q), outline=(206, 26, 30, 255), width=5 * q)


@p("dx_meet")
def _():
    w = wt("dx_meet")
    X = seq([(0.35, -220), (w("meet") + 0.05, 840, "lin")])
    X = lambda t, a=0.35, b=w("meet") + 0.15: -220 + 1060 * (1 - (1 - min(1, max(0, (t - a) / (b - a)))) ** 1.35)  # noqa: E731
    tm, th = w("meet"), w("homework")
    wave = lambda t: ease((t - tm) / 0.35, "back") * (1 - ease((t - tm - 2.6) / 0.5))  # noqa: E731
    dx = walk("dexter", X, 960, 590, armL=lambda t: -4 - 128 * wave(t) - 78 * (1 - ease((t - th - 0.1) / 0.3)) * ease((t - 0.2) / 0.3), foreL=lambda t: -30 * (1 - ease((t - th - 0.1) / 0.3)) + wave(t) * (-14 + 17 * math.sin(11 * t)),
              nod=lambda t: idle(1.2)(t) + 9 * math.exp(-((t - tm - 0.5) / 0.22) ** 2), torso=lambda t: 7 * math.exp(-((t - tm - 0.5) / 0.25) ** 2))
    hw = pil(180, 230, homework)

    def fly(t):
        u = max(0, t - th - 0.12)
        return X(min(t, th + 0.12)) + 185 - 560 * u, 640 - 620 * u + 900 * u * u, -8 - 420 * u, 0.62
    sw = Swarm(hw, 1, lambda k, t: fly(t) if fly(t)[1] < 1300 else None)
    n1 = walk("neighbor1", lambda t: 1480 + 46 * t, 905, 520, amp=16)
    n2 = walk("neighbor2", lambda t: 1700 - 60 * t, 1000, 580, flip=True)
    m = walk("girl", lambda t: 420 - 40 * t, 890, 500, flip=True)
    cam = Cam(x=seq([(0, 900), (2.6, 960), (9, 960)]), y=seq([(0, 160), (0.25, 160), (1.7, 560), (9, 575)]), zoom=seq([(0, 1.02), (1.7, 1.03), (3.0, 1.07), (9, 1.12)]))
    return scene("dx_meet", pal("port") + [m, n1, dx, sw, n2], cam, over_=[Title("Timothy Dexter", "merchant from massachusetts", tm - 0.05, w("america") - 0.05, y=135, size=124), Title("1780s", "newburyport, massachusetts", w("america") + 0.05, 99, y=135, size=136)])


@p("dx_old")
def _():
    w = wt("dx_old")
    ts, td, tl = w("savings"), w("dollars"), w("everyone")
    give = lambda t: ease((t - ts) / 0.45) * (1 - ease((t - ts - 1.0) / 0.5))  # noqa: E731
    proud = lambda t: ease((t - td - 0.5) / 0.5)  # noqa: E731
    D = figure("dexter", 640, 965, 585, armL=lambda t: -8 - 74 * give(t) - 30 * proud(t), foreL=lambda t: -10 - 20 * give(t) - 60 * proud(t), armR=lambda t: 5 + 32 * proud(t), foreR=lambda t: -58 * proud(t), nod=lambda t: idle(1.3)(t) - 5 * proud(t), torso=lambda t: 5 * give(t) - 3 * proud(t))
    u = lambda t: min(1, max(0, (t - ts - 0.15) / 0.6))  # noqa: E731
    sk = prop("sack", lambda t: 770 + 285 * u(t), 965, scale=lambda t: 1.0 - 0.3 * ease((t - ts - 0.75) / 0.2), lift=lambda t: 760 * u(t) * (1 - u(t)), rot=lambda t: -12 * math.sin(math.pi * u(t)))
    sk.vis = lambda t: t < ts + 0.95
    bl = prop("bills", 1060, 985, scale=lambda t: 0.001 + 1.12 * ease((t - ts - 0.75) / 0.4, "back"), width=280)
    bl.vis = lambda t: t > ts + 0.75
    sg = prop("old", 1140, 925, scale=1.05, rot=idle(0.5, 0.7), width=60)
    ch = lambda t: ease((t - tl) / 0.3)  # noqa: E731
    n1 = figure("neighbor1", 1470, 950, 580, flip=True, armL=lambda t: -8 - 78 * ch(t) + 3 * math.sin(30 * t) * ch(t), foreL=lambda t: -8, armR=lambda t: 5, lift=lambda t: 9 * ch(t) * abs(math.sin(16.3 * t)), **laugh(tl))
    n2 = figure("neighbor2", 1730, 990, 600, flip=True, armL=lambda t: -8 - 32 * ch(t), foreL=lambda t: -8 - 92 * ch(t), armR=lambda t: 5 + 26 * ch(t), foreR=lambda t: -70 * ch(t), lift=lambda t: 10 * ch(t) * abs(math.sin(14.8 * t + 1)), **laugh(tl + 0.12, sp=4.6))
    fl = Swarm("bill", 11, lambda k, t: None if t < ts + 0.8 + 0.12 * k else (900 + 420 * ((k * 0.37) % 1) + 60 * math.sin(2.2 * t + k), 1010 - min(300, 260 * (t - ts - 0.8 - 0.12 * k)) * (1.4 - 0.1 * (k % 4)) + 34 * max(0, t - ts - 1.8 - 0.12 * k) ** 2 * 6, 24 * math.sin(3.1 * t + k * 2), 0.62) if 1010 + 200 * max(0, t - ts - 2.6 - 0.12 * k) < 1500 else None)
    ha = [Card(words("HA", s, (255, 255, 255), 9, rot=0), x, y, tl + dt, tl + dt + 0.75, rot=r, screen=False, d=0.2) for s, x, y, dt, r in ((92, 1395, 330, 0.02, -12), (118, 1590, 270, 0.22, 6), (84, 1790, 330, 0.42, 14), (104, 1470, 250, 0.62, -6))]
    cam = Cam(x=seq([(0, 800), (ts, 860), (tl - 0.3, 960), (tl + 0.5, 1110), (99, 1130)]), y=seq([(0, 600), (tl, 600), (99, 590)]), zoom=seq([(0, 1.16), (ts + 1.5, 1.10), (99, 1.20)]))
    boy = Title("", "no school, no plan", 0.15, ts - 0.1, y=120, size=124)
    return scene("dx_old", pal("port") + [sg, D, bl, sk, fl, n1, n2], cam, over_=[boy] + ha)


@p("dx_rich")
def _():
    w = wt("dx_rich")
    te, tr = w("exchange"), w("rich")
    up = lambda t: ease((t - tr + 0.25) / 0.3, "back")  # noqa: E731
    D = figure("dexter", 700, 965, 590, armL=lambda t: -12 - 128 * up(t) + 7 * up(t) * math.sin(12 * t), foreL=lambda t: -14 * up(t), armR=lambda t: 6 + 128 * up(t) - 7 * up(t) * math.sin(12 * t + 1), foreR=lambda t: 14 * up(t), nod=lambda t: idle(1.3)(t) - 8 * up(t), lift=lambda t: 60 * abs(math.sin(math.pi * 1.6 * (t - tr))) * up(t))
    bl = prop("bills", 1050, 985, scale=1.14, width=280, rot=lambda t: 3 * math.sin(40 * t) * ease((t - te + 0.05) / 0.1))
    bl.vis = lambda t: t < te + 0.28
    co = prop("coins", 1050, 990, scale=lambda t: 0.6 + 1.05 * ease((t - te - 0.2) / 0.5, "back") + 0.10 * ease((t - tr) / 1.0), width=330)
    co.vis = lambda t: t >= te + 0.2
    f1 = fountain("onecoin", 90, 1050, 820, te + 0.2, 4.2, 1150, 520, seed=2, s=1.0, floor=992)
    sh = lambda t: ease((t - te - 0.35) / 0.2, "o")  # noqa: E731
    n1 = figure("neighbor1", 1480, 950, 580, flip=True, armL=lambda t: -8 - 112 * sh(t), foreL=lambda t: -38 * sh(t), armR=lambda t: 5 + 112 * sh(t), foreR=lambda t: 38 * sh(t), lift=lambda t: hop(t, te + 0.3, 1, 0.45, 85), nod=lambda t: idle(1.2)(t) - 11 * sh(t))
    n2 = figure("neighbor2", 1735, 990, 600, flip=True, armL=lambda t: -8 - 42 * sh(t), foreL=lambda t: -8 - 118 * sh(t), armR=lambda t: 5 + 40 * sh(t), foreR=lambda t: -118 * sh(t), lift=lambda t: hop(t, te + 0.38, 1, 0.45, 70), nod=lambda t: idle(1.2)(t) + 8 * sh(t))
    st = Card(stamp("EXCHANGED", 104), 1050, 600, te - 0.1, te + 0.62, rot=-9, screen=False, kind="stamp")
    of = figure("captain", 1240, 930, 575, flip=True, armL=lambda t: -8 - 84 * ease((t - 0.35) / 0.4), nod=idle(1.2))
    cam = Cam(x=seq([(0, 1040), (te, 1040), (tr, 960), (99, 940)]), y=seq([(0, 640), (te, 640), (99, 590)]), zoom=seq([(0, 1.22), (te, 1.26), (tr + 0.2, 1.08), (99, 1.12)]))
    return scene("dx_rich", pal("port") + [of, D, bl, co, f1, n1, n2], cam, over_=[st])


def icon_warm(d, q, im, cx, cy):
    paste(im, "bedwarmer", cx - 105 * q, cy, 250 * q, 28)
    f = ImageFont.truetype(FONT, 100 * q)
    d.text((cx + 8 * q, cy), "+", font=f, fill=(40, 34, 30, 255), anchor="mm")
    sx, sy = cx + 128 * q, cy
    for k in range(12):
        a = math.pi * k / 6
        d.line((sx + 62 * q * math.cos(a), sy + 62 * q * math.sin(a), sx + 92 * q * math.cos(a), sy + 92 * q * math.sin(a)), fill=(244, 158, 28, 255), width=10 * q)
    d.ellipse((sx - 52 * q, sy - 52 * q, sx + 52 * q, sy + 52 * q), fill=(250, 186, 44, 255), outline=(224, 130, 20, 255), width=6 * q)


@p("dx_whis")
def _():
    w = wt("dx_whis")
    tj, tt = w("jealous"), w("terrible")
    ln = lambda t: ease((t - 0.3) / 0.5) * (1 - ease((t - tj - 0.9) / 0.4))  # noqa: E731
    tk = lambda t: ease((t - tj - 1.0) / 0.4)  # noqa: E731
    n1 = figure("neighbor1", 1130, 955, 590, flip=False, torso=lambda t: 9 * ln(t), armL=lambda t: -6 - 40 * ln(t), foreL=lambda t: -8 - 112 * ln(t), nod=lambda t: idle(1.5, 1.6)(t) + 5 * ln(t))
    n2 = figure("neighbor2", 1400, 975, 600, flip=True, torso=lambda t: 8 * ln(t), armL=lambda t: -8 - 72 * tk(t) + 6 * math.sin(9 * t) * tk(t), foreL=lambda t: -10 - 30 * tk(t), nod=lambda t: idle(1.5, 1.4, 0.4)(t) + 5 * ln(t) + 3 * math.sin(9 * t) * tk(t))
    ear = lambda t: ease((t - tj - 0.2) / 0.4) * (1 - ease((t - tt - 0.35) / 0.3))  # noqa: E731
    yes = lambda t: ease((t - tt - 0.35) / 0.35, "back")  # noqa: E731
    D = figure("dexter", 560, 965, 590, torso=lambda t: 9 * ear(t), armL=lambda t: -8 - 60 * ear(t) - 118 * yes(t), foreL=lambda t: -8 - 128 * ear(t) - 34 * yes(t), nod=lambda t: idle(1.2)(t) + 4 * ear(t) + 6 * math.sin(10 * t) * yes(t), lift=lambda t: 26 * abs(math.sin(9 * t)) * yes(t))
    bb = Card(bubble(440, 300, icon_warm, (0.30, 1)), 1262, 214, tj + 0.75, 99, screen=False, d=0.4, wob=1.2, scale=0.84)
    cam = Cam(x=seq([(0, 1180), (tj + 0.6, 1160), (tj + 1.5, 960), (99, 940)]), y=seq([(0, 640), (tj + 1.0, 548), (99, 545)]), zoom=seq([(0, 1.34), (tj + 0.4, 1.36), (tj + 1.5, 1.05), (99, 1.08)]))
    return scene("dx_whis", pal("port") + [D, n2, n1], cam, over_=[bb])


@p("dx_warm")
def _():
    w = wt("dx_warm")
    ts, ti, tl = w("so"), w("islands"), w("ladles")
    sw_ = lambda t: 1 - ease((t - ti + 0.3) / 0.4)  # noqa: E731
    D = walk("dexter", lambda t: 480 + 60 * ease((t - ts) / 0.8), 965, 585, armL=lambda t: -10 - 70 * ease((t - ts) / 0.4) * (1 - ease((t - ti) / 0.5)) - 120 * ease((t - tl - 0.8) / 0.35, "back"), foreL=lambda t: -12, nod=add(idle(1.4), lambda t: -5 * ease((t - tl - 0.8) / 0.3)), lift=lambda t: 40 * abs(math.sin(8 * t)) * ease((t - tl - 0.8) / 0.2))
    cr = prop("crate_warm", 800, 985, scale=1.0, width=200)
    dip = seq([(ti + 0.1, 0), (ti + 0.6, 1), (tl + 0.15, 1), (tl + 0.75, 0.0)])                # 1 = down in the barrel
    has = lambda t: t > ti - 0.35  # noqa: E731
    fan = lambda t: sw_(t) * (1 - ease((t - ts - 0.8) / 0.5))  # noqa: E731
    up = lambda t: ease((t - tl - 0.35) / 0.5, "back")  # noqa: E731
    M_ = walk("merchant", seq([(ti - 1.0, 1330), (ti - 0.3, 1270)]), 960, 575, flip=True, armL=lambda t: -8 - (74 + 12 * math.sin(17 * t)) * fan(t) - (52 - 14 * dip(t)) * ease((t - ti + 0.4) / 0.35) - 30 * up(t),
              foreL=lambda t: -10 - 66 * fan(t) - 18 * ease((t - ti + 0.4) / 0.35) - 24 * up(t), armR=lambda t: 6 + 10 * fan(t), nod=add(idle(1.4), lambda t: -7 * fan(t)), torso=lambda t: 9 * dip(t) - 3 * fan(t),
              hold=[held("merchant", "bedwarmer", rot=lambda t: 150 + 28 * dip(t) - 60 * up(t), k=0.92, vis=has)])
    bk = prop("molasses", 1000, 1000, scale=1.12, width=130)
    g = lambda t: tl + 0.35  # noqa: E731
    r = np.random.default_rng(3)
    a = r.uniform(0, 1, (26, 3))
    dr = pil(26, 40, lambda d, q, im: (d.ellipse((4 * q, 14 * q, 22 * q, 36 * q), fill=(44, 18, 8, 255)), d.polygon([(13 * q, 2 * q), (6 * q, 20 * q), (20 * q, 20 * q)], fill=(44, 18, 8, 255))))

    def drip(k, t):
        t0 = tl + 0.45 + k * 0.075
        u = t - t0
        if u < 0 or u > 0.5:
            return None
        return (1010 + 60 * a[k, 0], 560 + 40 * a[k, 1] + 900 * u * u + 120 * u, 0, 0.8 + 0.5 * a[k, 2])
    swt = Swarm(pil(20, 30, lambda d, q, im: (d.ellipse((3 * q, 10 * q, 17 * q, 28 * q), fill=(120, 190, 235, 255)), d.polygon([(10 * q, 1 * q), (4 * q, 15 * q), (16 * q, 15 * q)], fill=(120, 190, 235, 255)))), 14,
                lambda k, t: None if fan(t) < 0.5 or (t * 1.5 + k * 0.37) % 1 > 0.55 else (1330 + (-1) ** k * (60 + 130 * ((t * 1.5 + k * 0.37) % 1)), 430 - 90 * math.sin(math.pi * ((t * 1.5 + k * 0.37) % 1) * 1.6) + 40 * (k % 3), 20 * (-1) ** k, 1.0))
    cn = fountain("onecoin", 60, 780, 700, tl + 0.5, 99 if DUR["dx_warm"] / 24 < tl else DUR["dx_warm"] / 24, 900, 330, seed=5, floor=1000)
    girl = walk("girl", lambda t: 1660 - 30 * t, 930, 520, flip=True, hold=[held("girl", "bedwarmer", rot=160, k=0.9, vis=lambda t: t > tl - 0.2)], armL=lambda t: -10 - 50 * ease((t - tl + 0.1) / 0.4))
    sun = Card(pil(420, 420, lambda d, q, im: ([d.line((210 * q + 130 * q * math.cos(math.pi * k / 7), 210 * q + 130 * q * math.sin(math.pi * k / 7), 210 * q + 195 * q * math.cos(math.pi * k / 7), 210 * q + 195 * q * math.sin(math.pi * k / 7)), fill=(255, 206, 70, 235), width=16 * q) for k in range(14)], d.ellipse((100 * q, 100 * q, 320 * q, 320 * q), fill=(255, 224, 110, 255), outline=(252, 186, 60, 255), width=10 * q))), 1560, 170, 0, 99, kind="fade", rot=lambda t: 8 * t)
    cam = Cam(x=seq([(0, 1130), (ts, 1000), (ti, 940), (tl, 1010), (99, 980)]), y=seq([(0, 520), (ts, 560), (tl, 610), (99, 600)]), zoom=seq([(0, 1.05), (ts, 1.07), (ti + 0.4, 1.16), (tl + 0.6, 1.24), (99, 1.20)]))
    L = pal("isle")

    class Sun:
        def draw(self, out, t, c):
            sun.x = const(1560 - (c.x(t) - 960) * 0.1)
            sun.draw(out, t, c)
    return scene("dx_warm", [L[0], Sun()] + L[1:] + [girl, D, M_, bk, cr, Swarm(dr, 26, drip), swt, cn], cam, vig(0.24, (1.05, 1.02, 0.94)), over_=[Title("", "in the caribbean", 0.1, ts - 0.1, y=130, size=150)])


@p("dx_coal")
def _():
    w = wt("dx_coal")
    tn, ta, ts = w("newcastle"), w("arrived") if any(x[0].startswith("arrived") for x in TL["dx_coal"]["words"]) else w("ship"), w("strike")
    th = w("ship")
    L = pal("port")
    X = lambda t: 2250 - 1130 * ease((t - th + 0.9) / 2.6)  # noqa: E731
    shp = prop("ship", X, 742, scale=0.118, rot=lambda t: 1.4 * math.sin(1.7 * t), z=0.55, shadow=0, flip=True)
    shp.light = const((0.80, 0.80, 0.82))
    heap = [prop("coal", 330, 960, scale=1.25, width=330), prop("coal", 1660, 985, scale=1.15, width=300, flip=True)]
    heap2 = prop("coal", 800, 900, scale=0.8, width=230)
    sg = prop("newcastle", 1050, 905, scale=0.98, rot=idle(0.4, 0.6), width=60)
    st = lambda t: ease((t - ts + 0.55) / 0.35)  # noqa: E731
    sh = lambda t: 13 * math.sin(11 * t) * st(t)  # noqa: E731

    def mn(name, x, y, h, sign, flip, d):
        k = lambda t: ease((t - ts + 0.6 - d) / 0.35, "back")  # noqa: E731
        return figure(name, x, y, h, flip=flip, armL=lambda t: -8 - 104 * k(t) + 8 * math.sin(11 * t + d * 9) * k(t), foreL=lambda t: -8 - 58 * k(t), armR=lambda t: 5 + 16 * k(t), nod=add(idle(1.3, 0.8, d), lambda t: -4 * k(t)), lift=lambda t: 24 * k(t) * abs(math.sin(8 * t + d * 7)),
                      hold=[held(name, sign, rot=lambda t: 166 + 8 * math.sin(11 * t + d * 9), k=0.74, mirror=flip, grip=150, vis=lambda t: t > ts - 0.62 + d)])
    m1 = mn("miner1", 620, 960, 580, "strike", False, 0.0)
    m2 = mn("miner2", 1330, 975, 590, "nopay", True, 0.16)
    glad = lambda t: ease((t - ts - 0.25) / 0.3, "back")  # noqa: E731
    D = walk("dexter", lambda t: 2140 - 430 * ease((t - ts + 1.35) / 1.25), 1000, 600, flip=True, armL=lambda t: -8 - 128 * glad(t), armR=lambda t: 5 + 110 * glad(t), lift=lambda t: 26 * abs(math.sin(8 * t)) * glad(t))
    cam = Cam(x=seq([(0, 960), (tn, 960), (th, 1000), (ts, 1018), (99, 1018)]), y=seq([(0, 590), (tn + 0.6, 570), (th + 0.5, 560), (ts, 545), (99, 540)]), zoom=seq([(0, 1.20), (tn, 1.18), (th + 0.4, 1.06), (ts - 0.2, 1.03), (99, 1.05)]))
    smoke = lambda im, t: im * 0.86 + np.array([0.52, 0.52, 0.54], np.float32) * 0.10  # noqa: E731
    v = vig(0.36, (0.90, 0.93, 0.98), 0.62)
    return scene("dx_coal", L[:4] + [shp] + L[4:] + [heap2, sg] + heap + [m1, m2, D], cam, lambda im, t: v(smoke(im, t), t), over_=[Title("Newcastle", "england", w("the"), th - 0.1, y=150, size=130)])


@p("dx_cats")
def _():
    w = wt("dx_cats")
    tw, tr, ts = w("warehouses"), w("rats"), w("sold")
    g = lambda k: 0.10 + 0.16 * k  # noqa: E731
    go = [tr + 0.05, tr + 0.18, tr + 0.32]
    cats, run = [], []
    for k, (c, x, y, s) in enumerate((("g", 570, 690, 1.35), ("w", 735, 676, 1.2), ("k", 895, 688, 1.3))):
        q = prop("cat_sit_" + c, x, y, scale=s, lift=lambda t, k=k: 210 * ease((t - g(k)) / 0.4, "back") - 210 + 24 * abs(math.sin(5 * t + 2 * k)) * (1 if t > tw else 0.35), rot=idle(3, 1.2, k * 0.3), shadow=0)
        q.vis = lambda t, k=k: t < go[k]
        q.clip = 930
        cats.append(q)
        u = lambda t, k=k: max(0, t - go[k])  # noqa: E731
        r = prop("cat_run_" + c, lambda t, x=x, u=u: x + 40 + 980 * u(t) + 300 * u(t) ** 2, 985 + 22 * k - 20, scale=1.35, lift=lambda t, u=u: 290 * (1 - u(t) / 0.56) + 640 * (u(t) / 0.56) * (1 - u(t) / 0.56) if u(t) < 0.56 else 46 * abs(math.sin(9 * u(t))), rot=lambda t, u=u: (-16 if u(t) < 0.28 else 14 if u(t) < 0.56 else 7 * math.cos(18 * u(t))), width=140)
        r.vis = lambda t, k=k: t >= go[k]
        run.append(r)
    cr = prop("crate", 730, 960, scale=1.75, width=290, rot=lambda t: 1.1 * math.sin(20 * t) * (1 - ease((t - tr) / 0.3)))
    rats = [prop("rat", lambda t, k=k: 2060 - 1050 * ease((t - tw - 0.15 - 0.12 * k) / 1.0) + (1500 * max(0, t - tr - 0.12 - 0.05 * k) ** 1.2), 930 + 34 * k, scale=1.35, lift=lambda t, k=k: 12 * abs(math.sin(20 * t + k)), width=70, cast=(0.4, 0.1)) for k in range(4)]
    for k, r in enumerate(rats):
        r.flip = True
        r0 = r.draw

        def dr(out, t, cam, r=r, r0=r0):
            r.flip = t < tr + 0.10                                              # they turn round when they see the cats
            r0(out, t, cam)
        r.draw = dr
    h = lambda t: ease((t - ts + 0.05) / 0.3, "back")  # noqa: E731
    D = figure("dexter", 280, 965, 590, armL=lambda t: -10 - 66 * (1 - ease((t - 0.9) / 0.4)) - 124 * h(t), foreL=lambda t: -8, armR=lambda t: 5 + 110 * h(t), lift=lambda t: 40 * abs(math.sin(8 * t)) * h(t), nod=idle(1.4))
    M_ = figure("merchant", 1480, 955, 575, flip=True, armL=lambda t: -8 - 110 * ease((t - tw - 0.4) / 0.2) * (1 - ease((t - tr - 0.9) / 0.4)) - 60 * h(t), foreL=lambda t: -30 * ease((t - tw - 0.4) / 0.2) * (1 - ease((t - tr - 0.9) / 0.4)), armR=lambda t: 5 + 110 * ease((t - tw - 0.4) / 0.2) * (1 - ease((t - tr - 0.9) / 0.4)),
                lift=lambda t: 34 * abs(math.sin(10 * t)) * ease((t - tw - 0.4) / 0.2) * (1 - ease((t - tr - 0.9) / 0.4)), nod=idle(1.4, 1, 0.4))
    s1 = prop("cats_sign", 1110, 930, scale=1.05, rot=idle(0.6, 0.7), width=60)
    st = Card(stamp("SOLD OUT", 104), 1110, 590, ts, 99, rot=-10, screen=False, kind="stamp")
    cn = fountain("onecoin", 70, 730, 760, ts + 0.1, ts + 1.6, 1050, 430, seed=8, floor=1000)
    cam = Cam(x=seq([(0, 720), (tw, 900), (ts, 900), (99, 880)]), y=seq([(0, 620), (99, 600)]), zoom=seq([(0, 1.24), (tw, 1.12), (99, 1.16)]))
    return scene("dx_cats", pal("isle") + [s1, M_, D] + cats + [cr] + rats + run + [cn], cam, vig(0.24, (1.04, 1.01, 0.95)), over_=[st])


def crowd(back=True):
    r = np.random.default_rng(6)
    names = ["neighbor1", "girl", "miner2", "captain", "mourner2", "peasant", "miner1", "wife", "merchant", "neighbor2"]
    out = []
    for row, (y, h, z, n) in enumerate(((800, 330, 0.72, 17), (842, 400, 0.80, 13), (890, 480, 0.90, 9))):
        for k in range(n):
            x = 960 + (k - (n - 1) / 2) * (1900 / n) + r.uniform(-24, 24)
            if row == 2 and 520 < x < 1400:
                continue
            nm = names[(k * 3 + row * 4) % len(names)]
            f = figure(nm, x, y + r.uniform(-8, 8), h, flip=x > 960, nod=lambda t, q=r.uniform(0, 1): 9 + idle(1.6, 1, q)(t), torso=idle(0.6, 0.7, r.uniform(0, 1)), z=z)
            f.light = const(((0.80, 0.80, 0.84), (0.86, 0.86, 0.90), (0.94, 0.94, 0.96))[row])
            out.append(f)
    return out


def casket(x, y, s=1.1, kick=None):
    kn = kick or (lambda t: 0)
    b = prop("coffin_back", lambda t: x + kn(t) * 0.5, y, rot=lambda t: kn(t) * 0.1, scale=s, cast=(0.5, 0.2), width=310)
    f = prop("coffin_front", lambda t: x + kn(t) * 0.5, y, rot=lambda t: kn(t) * 0.1, scale=s, shadow=0)
    return b, f


@p("dx_fun")
def _():
    w = wt("dx_fun")
    tj, tt = w("just"), w("three")
    b, f = casket(960, 950, 1.05)
    lid = prop("coffin_lid", 960, 950, scale=1.05, shadow=0)
    mn = figure("minister", 1330, 945, 575, flip=True, armL=lambda t: -44 + 5 * math.sin(3 * t), foreL=lambda t: -60, armR=8, nod=lambda t: 6 + idle(1.3)(t))
    wf = figure("wife", 610, 945, 550, armL=lambda t: -10, nod=idle(1.6, 0.8))
    pk = lambda t: ease((t - tj + 0.1) / 0.5, "back") * (1 - 0 * t)  # noqa: E731
    look = seq([(tj + 0.5, 0), (tj + 0.9, -7), (tt - 0.1, 6), (99, 6)])
    D = figure("dexter", 210, 1310, 600, lift=lambda t: 250 * pk(t), armL=lambda t: -62, foreL=lambda t: -92, nod=look, torso=look, hold=[held("dexter", "spyglass", rot=lambda t: 180 - 26, k=1.05)], shadow=0, z=1.12)
    bar = [prop("barrel", 130, 1085, scale=1.35, z=1.12, width=160), prop("barrel", 330, 1100, scale=1.35, z=1.12, width=160)]
    N = Num(lambda t: f"{int(round(3000 * ease((t - tt + 0.3) / 1.1, 'o'))):,}", "people came", tt - 0.3, 99, y=150, size=150)
    cam = Cam(x=seq([(0, 980), (tj, 960), (tt - 0.2, 900), (99, 940)]), y=seq([(0, 610), (tj, 610), (tt, 590), (99, 560)]), zoom=seq([(0, 1.34), (tj - 0.2, 1.24), (tt + 0.2, 1.05), (99, 1.03)]))
    return scene("dx_fun", pal("port") + crowd() + [wf, mn, b, f, lid, D] + bar, cam, vig(0.30, (0.95, 0.97, 1.0), 0.86), over_=[N])


@p("dx_wife")
def _():
    w = wt("dx_wife")
    ta, tb = w("angry"), w("wife")
    b, f = casket(1180, 960, 1.18)
    lid = prop("coffin_lid", 1180, 960, scale=1.18, shadow=0)
    rl = seq([(0.1, 0), (0.45, -9), (0.95, -9), (1.3, 6), (2.0, 2)])
    dab = lambda t: ease((t - tb) / 0.3) * (1 - ease((t - tb - 1.1) / 0.3))  # noqa: E731
    wf = figure("wife", 700, 975, 610, nod=lambda t: rl(t) + 4 * dab(t), armL=lambda t: -10 - 52 * dab(t), foreL=lambda t: -16 - 118 * dab(t) + 5 * math.sin(16 * t) * dab(t), armR=6, foreR=lambda t: -8, hold=[held("wife", "hanky", k=0.95, rot=lambda t: 70 * dab(t))])
    up = lambda t: ease((t - ta + 0.12) / 0.35, "back")  # noqa: E731
    D = bust("dexter", 1240, 720, 600, flip=True, rot=lambda t: 4 + 3 * math.sin(20 * t) * up(t), armL=lambda t: -96 + 8 * math.sin(19 * t), foreL=lambda t: -4, armR=lambda t: 100 + 10 * math.sin(17 * t), foreR=lambda t: 30, nod=lambda t: 5 * math.sin(21 * t))
    D.lift = lambda t: 400 * up(t) - 400
    D.clip = 700
    D.vis = lambda t: t > ta - 0.12
    n = [figure(a, x, y, h, flip=fl, nod=add(idle(1.4, 1, x / 900), 5), lift=lambda t, x=x: hop(t, ta + 0.05, 1, 0.4, 60)) for a, x, y, h, fl in (("mourner2", 330, 905, 490, False), ("neighbor2", 1600, 910, 520, True), ("minister", 1790, 960, 570, True), ("girl", 180, 930, 510, False), ("captain", 480, 880, 470, False))]
    bb = Card(bubble(470, 190, lambda d, q, im, cx, cy: (d.text((cx, cy), "CRY MORE!", font=ImageFont.truetype(FONT, 72 * q), fill=(196, 28, 30, 255), anchor="mm")), (0.62, 1)), 1090, 236, ta + 0.25, 99, screen=False, d=0.3, wob=1.5)
    cam = Cam(x=seq([(0, 800), (ta - 0.1, 830), (ta + 0.4, 960), (99, 940)]), y=seq([(0, 640), (ta, 590), (ta + 0.45, 545), (99, 540)]), zoom=seq([(0, 1.36), (ta - 0.1, 1.34), (ta + 0.45, 1.07), (99, 1.11)]))
    return scene("dx_wife", pal("port") + n + [wf, b, D, f, lid], cam, vig(0.30, (0.96, 0.97, 1.0), 0.9), over_=[bb])


if __name__ == "__main__":
    main(sys.argv)
