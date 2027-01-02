"""The gold piece of 1933"""
from x6 import *  # noqa: F401,F403
from x6 import S, T, Quaternion, Vector, bpy, box, bright, cyl, ease, emit6, empty, fly, goldm, hide, ink, k6, key, kit3, light, link, mat6, math, mesh, np, number, popin, popout, pour, pr4, random, scene, setup, sphere, text, track, tube, vis  # noqa: F401
from p6 import arc6, dust, eagle, island, letters, perform, say, torus  # noqa: F401
import k5
import pr
import pr2
import x6


def plinth6(x, y, h, r=0.62, mat=None):
    cyl(r, h, (x, y, h / 2), mat or mat6("Plinth", (0.96, 0.965, 0.97), 0.35, 0.5, coat=0.3), n=64, bevel=0.03)


def press(x, y, hits, N, s=1.0):
    """coining press: the upper die comes down at the frames `hits`; the coin lies at z = 0.92"""
    e = empty((x, y, 0), "Press")
    e.scale = (s,) * 3
    g, d, st = mat6("PrG", (0.16, 0.36, 0.34), 0.35, 0.5, coat=0.6), mat6("PrD", (0.10, 0.11, 0.13), 0.45, 0.5), kit3.steel()
    box((1.3, 1.1, 0.78), (0, 0, 0.39), g, 0.05, parent=e)
    box((1.5, 1.3, 0.12), (0, 0, 0.06), d, 0.02, parent=e)
    cyl(0.36, 0.12, (0, 0, 0.84), st, parent=e, n=48, bevel=0.015)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(0.07, 1.25, (sx * 0.50, sy * 0.40, 1.40), st, parent=e, n=24)
    box((1.36, 1.14, 0.55), (0, 0, 2.15), g, 0.06, parent=e)
    box((0.8, 0.03, 0.26), (0, -0.585, 2.16), goldm(), 0.02, parent=e)
    say("U.S. MINT", (0, -0.602, 2.10), 0.115, ink(), depth=0.008, parent=e)
    fw = empty((0, 0, 2.95), "Fly", e)
    torus(0.52, 0.065, (0, 0, 0), mat6("PrR", (0.78, 0.12, 0.10), 0.35, 0.5, coat=0.6), (90, 0, 0), fw)
    for a in (0, 60, 120):
        box((1.0, 0.05, 0.06), (0, 0, 0), st, 0.01, (0, a, 0), fw)
    box((0.22, 0.4, 0.6), (0, 0, 2.66), g, 0.03, parent=e)
    x6.curves(fw, "rotation_euler", [0, N + 2], [(0, 0, 0), (0, math.radians(7.5) * (N + 2), 0)])
    ram = empty((0, 0, 0), "Ram", e)
    cyl(0.16, 0.9, (0, 0, 1.88), st, parent=ram, n=32)
    cyl(0.34, 0.26, (0, 0, 1.40), d, parent=ram, n=48, bevel=0.02)
    cyl(0.31, 0.05, (0, 0, 1.255), st, parent=ram, n=48)
    top = 0.34
    F = np.arange(0, N + 3)
    z = np.full(len(F), top)
    for h_ in hits:
        for i, f in enumerate(F):
            if h_ - 5 <= f <= h_:
                z[i] = min(z[i], top * (1 - ((f - h_ + 5) / 5) ** 2.2))
            elif h_ < f <= h_ + 8:
                z[i] = min(z[i], top * ease((f - h_ - 1) / 7, "s"))
    x6.curves(ram, "location", F, [(0, 0, q - top + 0.06) for q in z - 0.0])
    return e


def flatcoin():
    """source of the instances: a simple gold piece that lies on its back, radius 1"""
    src = S.get("flat6")
    if src is None:
        src = eagle(1.0, (0, 0, -90), n=72, disp=False, name="FlatSrc")
        src.data.transform(__import__("mathutils").Matrix.Rotation(math.radians(-90), 4, "X"))
        src.hide_render = True
        S["flat6"] = src
    return src


def coinrow(x0, x1, y, z, r, v, N, d=0.62, f0=-1e6, name="Row"):
    """gold pieces lying on a belt, moving by v per frame from x0 to x1"""
    src = flatcoin()
    out = []
    n = int((x1 - x0) / d) + 1
    for i in range(n):
        o = link(bpy.data.objects.new(name, src.data))
        o.scale = (r,) * 3
        o.rotation_euler.z = (i * 2.4 + y) % 6.28
        L_ = n * d
        P, hid = [], []
        for f in range(0, N + 3):
            q = (i * d + v * f) % L_
            P.append((x0 + q, y, z + 0.065 * r))
            hid.append(q > x1 - x0)
        x6.curves(o, "location", list(range(0, N + 3)), P)
        seq = [(0, hid[0], "CONSTANT")] + [(f, hid[f], "CONSTANT") for f in range(1, N + 3) if hid[f] != hid[f - 1]]
        key(o, "hide_render", seq)
        out.append(o)
    return out


def case6(loc, w=1.7, d=0.9, h=1.1, base=0.95):
    """museum showcase"""
    from p6 import glass6
    e = empty(loc, "Case")
    wd = pr.wood("CaseW", (0.24, 0.11, 0.06), (0.36, 0.19, 0.10))
    box((w, d, base), (0, 0, base / 2), wd, 0.03, parent=e)
    box((w + 0.12, d + 0.12, 0.08), (0, 0, 0.04), wd, 0.02, parent=e)
    box((w - 0.06, d - 0.06, 0.03), (0, 0, base + 0.005), mat6("Velvet", (0.10, 0.16, 0.42), 0.95, 0.1), 0.01, parent=e)
    g = box((w, d, h), (0, 0, base + h / 2), glass6(), 0.01, parent=e)
    g.visible_shadow = False
    for z in (base, base + h):
        for s_ in (-1, 1):
            box((w + 0.03, 0.035, 0.035), (0, s_ * d / 2, z), goldm(), 0.008, parent=e)
            box((0.035, d + 0.03, 0.035), (s_ * w / 2, 0, z), goldm(), 0.008, parent=e)
    for a in (-1, 1):
        for b in (-1, 1):
            box((0.03, 0.03, h), (a * w / 2, b * d / 2, base + h / 2), goldm(), 0.006, parent=e)
    return e


def ladle(loc, r=1.35, h=1.5):
    """melting pot, glowing gold inside up to z = h - 0.25"""
    e = empty(loc, "Pot")
    dk, bd = kit3.noise_mat("PotI", (0.13, 0.13, 0.15), (0.24, 0.23, 0.24), 6, 0.6, 0.4, 0.4, 8, dist=0.02), mat6("PotB", (0.45, 0.47, 0.52), 0.35, 0.5, coat=0.3)
    kit3.lathe([(0.0, 0.0), (r * 0.72, 0.0), (r * 0.86, 0.10), (r, h * 0.9), (r * 1.05, h), (r * 0.94, h), (r * 0.90, h * 0.9), (r * 0.76, 0.16), (0.0, 0.16)], (0, 0, 0), dk, (0, 0, 0), e, 72, "Pot", False, auto=True)
    for z in (0.35, 1.0):
        torus(r * (0.90 + 0.07 * z), 0.045, (0, 0, z), bd, (0, 0, 0), e)
    return e


@scene("c1")
def c1(N):
    from p6 import bloodbag, ivstand, usflag, belt6, scroll6, glass6  # noqa: F401
    setup(N, bounces=(6, 3, 4, 8, 20))
    bright(sun=(48, 0, -36), energy=2.7)
    money, y33, mint, half, worth, then, off, order, keep, two, melt, did, exc, some, out = T("golden money"), T("1933"), T("The US Mint"), T("half"), T("worth"), T("Then"), T("off gold"), T("the order"), T("Keep"), T("two"), T("Melt"), T("And they did"), T("Except"), T("somebody"), T("out of the building")
    src = flatcoin()
    k1, k2, k3, k4 = round(mint - 5), round(then - 4), round(keep - 4), round(exc - 4)
    # ---- golden blood, golden money
    @x6.part(None, k1)
    def _():
        plinth6(-1.25, 0, 0.55)
        plinth6(1.25, 0, 0.55)
        bag = bloodbag((-1.25, 0, 1.95), 1.22, N, [(1, -1.0)], tag="c1")
        track(bag, lambda f: dict(rot=(0, 1.5 * math.sin(f * 0.07) + 11 * math.exp(-f / 20) * math.cos(f * 0.27), 10 + 8 * math.sin(f * 0.04) - 46 * math.exp(-f / 11)), loc=(-1.25, 0, 1.98 + 0.03 * math.sin(f * 0.08))))
        c = eagle(0.66, (1.25, 0, 1.24))
        f0 = money - 14
        tl = lambda f: 1 - ease((f - f0 - 9) / 42, "out")                            # noqa: E731

        def cm(f):
            u = (f - f0) / 9
            z = 4.2 * (1 - min(1, max(0, u)) ** 2) if u < 1 else 0.22 * abs(math.sin((f - f0 - 9) * 0.30)) * math.exp(-(f - f0 - 9) / 9)
            return dict(loc=(1.25, 0, 1.215 + z), rot=(0, 0, -14 - 900 * tl(f) if f < f0 + 51 else -14 + 5 * math.sin((f - f0 - 51) * 0.05)))
        track(c, cm)
        hide(c, f0 - 1)
        dust((1.25, 0, 0.55), f0 + 9, 14, 0.7, 0.16)
        o = say("1933", (1.28, -1.35, 0.0), 0.62, ink(), depth=0.16)
        popin(o, y33 - 3)
        fly(1, k1, [
            (1, (-3.0, -1.7, 1.15), (-1.25, 0, 1.62), 38, 2.4, 6),
            (20, (-1.95, -2.6, 1.55), (-1.15, 0, 1.45), 36, 2.7, 6),
            (money - 16, (-1.0, -3.0, 1.55), (-0.75, 0, 1.38), 35, 3.0, 7),
            (money + 8, (0.3, -4.2, 1.55), (0.35, 0, 1.22), 33, 4.2, 8),
            (y33 - 4, (1.0, -5.1, 1.45), (1.05, 0, 0.80), 32, 4.9, 9),
            (k1, (1.55, -4.7, 1.35), (1.24, 0, 0.78), 33, 4.2, 9),
        ], smooth=5, full=[(f0 - 1, f0 + 46)], shakes=((f0 + 9, 0.02, 10),))
    # ---- the mint
    @x6.part(k1, k2)
    def _():
        Y, v = 40.0, 0.056
        for i in range(4):
            y = Y + 2.3 * i
            per = 11
            press(0, y, list(range(k1 + 6 + 3 * i, k2 + 20, per)), N)
            belt6(0.72, 9.0, y, 0.86, 0.72, N, v)
            coinrow(0.30, 8.95, y, 0.865, 0.29, v, N, v * per)
            box((0.5, 0.7, 0.04), (0.50, y, 0.845), kit3.steel(), 0.01)
        from p6 import cone
        h = cone(src, (10.6, Y + 3.2, 0), 2.5, 2.0, 2600, 0.29, 3, flat=0.42)
        key(h, "scale", [(k1, (0.86, 0.94, 0.62), "LINEAR"), (k2, (1, 1, 1.05))])
        F = list(range(round(half) - 14, round(half) + 22, 2))
        at = (4.6, Y - 1.75, 0.17)
        for i, f in enumerate(F):
            vv = int(445500 * ease((i + 0.5) / len(F), "out"))
            o = number(f"{vv:,}", at, 0.92, ink())
            x6.vis(o, f, f + 2)
        o = number("445,500", at, 0.92, goldm())
        f = F[-1] + 2
        key(o, "scale", [(f, (1.2,) * 3, "BACK_OUT"), (f + 9, (1, 1, 1))])
        hide(o, f)
        o = say("$20 each", (4.6, Y - 2.75, 0), 0.50, ink(), depth=0.12)
        popin(o, worth + 2)
        fly(k1, k2, [
            (k1, (0.95, Y - 1.75, 1.42), (0.02, Y, 1.05), 32, 1.9, 5),
            (k1 + 22, (1.7, Y - 2.6, 1.62), (0.45, Y, 1.02), 30, 2.8, 6),
            (half - 4, (4.1, Y - 6.2, 2.9), (3.6, Y + 0.6, 0.95), 28, 5.8, 9),
            (worth, (4.9, Y - 7.4, 3.5), (4.5, Y + 0.8, 0.75), 28, 6.6, 10),
            (k2, (5.6, Y - 7.8, 4.0), (4.9, Y + 0.8, 0.7), 28, 7, 10),
        ], smooth=5, seed=2, full=[(k1, k1 + 20)], shakes=[(k1 + 6, 0.012, 7), (k1 + 17, 0.010, 7)])
    # ---- America comes off its gold
    @x6.part(k2, k3)
    def _():
        Y = 90.0
        from p6 import cone
        cone(src, (0, Y, 0), 2.2, 1.0, 1500, 0.25, 8, pw=0.5, flat=0.40)
        rings = [r_ for r_ in pr2.country_polys(["United States of America"]) if -126 < np.mean([p[0] for p in r_]) < -66 and 24 < np.mean([p[1] for p in r_]) < 50]
        big = max(rings, key=len)
        k_, c_ = 0.088, math.cos(math.radians(38))
        P = pr2._thin([((x + 96) * c_ * k_, (y - 38) * k_) for x, y in big[:-1]], 0.035)
        us = empty((0, Y, 1.0), "USA")
        if sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))) < 0:
            P = P[::-1]
        kit3.extrude(P, 0.34, (0, 0, 0), mat6("UsaB", (0.12, 0.26, 0.56), 0.4, 0.4, coat=0.4), (0, 0, 0), us, 0.03)
        usflag((0.5, 0.2, 0.34), 1.5, 1.05, N, us)
        up, dn = off - 12, order - 12
        X = -3.7

        def um(f):
            a = ease((f - up) / 16, "s")
            b = ease((f - up - 12) / 18, "s")
            c = min(1, max(0, (f - dn + 9) / 9)) ** 2
            return dict(loc=(X * b, Y - 0.5 * b, 1.02 + 1.5 * a + 0.03 * math.sin(f * 0.3) * a * (1 - c) - 2.42 * c), rot=(14 * (1 - b) * 0.4 + 6 * math.sin(f * 0.16) * a * (1 - c), 5 * math.sin(f * 0.13) * a * (1 - c), 0))
        track(us, um)
        dust((X, Y - 0.5, 0), dn, 30, 2.4, 0.34)
        pz = k5.suit("Pres", (0.12, 0.13, 0.17), dict(nose=0.5, jaw=0.6, chin=0.5, cheeks=0.3, brow=0.3, smile=0.3), texd="suit_grey", hair=(0.62, 0.61, 0.60))
        perform(pz, N, [(0, "77_02", 4.0, 1, 62)], (-4.7, Y - 2.25, 0), lambda f: ((um(f)["loc"][0], um(f)["loc"][1], um(f)["loc"][2] + 0.2), 0.85),
                R=[(1, "down"), (up - 6, "down"), (up + 6, "pointup"), (dn - 12, "pointup"), (dn - 1, "low"), (dn + 14, "down")], L=[(1, "down"), (up - 6, "down"), (up + 5, "hips")])
        sc = scroll6((2.55, Y - 2.6, 0), 2.1, 2.7, "ORDER", 7, sub="1933")
        f = order + 8
        track(sc, lambda q: dict(loc=(2.55, Y - 2.6, 3.12 + 4.5 * (1 - min(1, max(0, (q - f + 11) / 11)) ** 1.6) + (0.10 * abs(math.sin((q - f) * 0.35)) * math.exp(-(q - f) / 7) if q > f else 0)), rot=(2.0 * math.sin(q * 0.1), 0, -6)))
        hide(sc, f - 12)
        fly(k2, k3, [
            (k2, (-3.2, Y - 6.6, 4.3), (-1.5, Y - 0.4, 0.95), 29, 7.2, 9),
            (up + 4, (-1.7, Y - 7.6, 4.4), (-1.4, Y - 0.4, 1.30), 29, 8, 9),
            (dn + 4, (-0.7, Y - 8.4, 3.9), (-0.9, Y - 0.8, 1.15), 29, 8, 9),
            (f + 2, (0.9, Y - 8.4, 2.5), (0.7, Y - 1.2, 1.55), 31, 6.6, 9),
            (k3, (1.9, Y - 7.3, 1.95), (1.7, Y - 1.6, 1.65), 32, 5.0, 9),
        ], smooth=5, seed=3, full=[(up, dn + 8), (f - 11, f + 8)], shakes=((dn, 0.05, 14), (f, 0.02, 9)))
    # ---- two stay, the rest is melted
    @x6.part(k3, k4)
    def _():
        Y = 140.0
        cs = case6((-3.6, Y, 0))
        say("MUSEUM", (-3.6, Y - 0.47, 0.42), 0.22, goldm(), depth=0.02)
        for i, x in enumerate((-4.0, -3.2)):
            c = eagle(0.33, (x, Y, 1.36), n=120, rings=40)
            f = two - 4 + 8 * i
            p0, p1 = Vector((0.2, Y - 0.6, 2.6)), Vector((x, Y + 0.05, 1.33))
            A = arc6(p0, p1, 1.5)
            track(c, lambda q, A=A, f=f: dict(loc=tuple(A(min(1, max(0, (q - f + 18) / 18)))), rot=(-8, 0, 720 * (1 - min(1, max(0, (q - f + 18) / 18))) + 8 * math.sin(q * 0.05))))
            hide(c, f - 18)
            box((0.34, 0.16, 0.05), (x, Y + 0.05, 1.0), goldm(), 0.015)
        pot = ladle((2.6, Y + 0.3, 0), 1.45, 1.6)
        from p6 import flowmat  # noqa: F401
        gm = s_molten()
        lv = empty((0, 0, 0), "Level", pot)
        cyl(1.34, 0.06, (0, 0, 0), gm, parent=lv, n=72)
        key(lv, "location", [(k3, (0, 0, 0.75), "LINEAR"), (melt, (0, 0, 0.85), "LINEAR"), (did + 20, (0, 0, 1.40))])
        lt = light("POINT", (2.6, Y + 0.3, 2.0), 320, 0.5, (1.0, 0.55, 0.15))
        ch = empty((4.6, Y + 1.0, 4.1), "Chute")
        ch.rotation_euler = (0, math.radians(-28), math.radians(20))
        box((3.4, 0.9, 0.06), (0.6, 0, 0), kit3.steel(), 0.02, parent=ch)
        for s_ in (-1, 1):
            box((3.4, 0.05, 0.34), (0.6, s_ * 0.45, 0.14), kit3.steel(), 0.015, parent=ch)

        stream6(src, 640, melt - 42, did + 18, N, Y)
        for i in range(7):
            b = pr.gold_bar((-0.9 - 0.0 * i, Y - 1.9, 0.0), 0, 3.4, None, goldm())
            row, col = (0, i) if i < 4 else (1, i - 4)
            b.location = (-2.5 + 1.0 * col + 0.5 * row, Y - 1.25, 0.155 * row)
            b.rotation_euler.z = math.radians(0)
            popin(b, did - 2 + 3 * i, 3.4, 7)
        fly(k3, k4, [
            (k3, (-4.3, Y - 3.4, 1.9), (-3.6, Y, 1.35), 33, 3.4, 7),
            (two + 12, (-3.2, Y - 3.9, 1.95), (-3.3, Y, 1.35), 33, 3.9, 7),
            (melt + 4, (0.9, Y - 7.0, 3.5), (1.9, Y + 0.2, 1.75), 30, 7, 9),
            (did, (0.6, Y - 6.9, 3.3), (1.2, Y - 0.3, 1.35), 30, 6.6, 9),
            (k4, (0.1, Y - 6.2, 2.7), (0.9, Y - 0.5, 1.15), 30, 5.6, 9),
        ], smooth=4.5, seed=4, full=[(two - 20, two + 14), (melt - 6, k4)])
    # ---- and about twenty walk out
    @x6.part(k4, None)
    def _():
        Y = 190.0
        pr2.bank((0, Y + 2.2, 0), 0, 1.0, "U.S. MINT")
        th = k5.suit("Thief", (0.20, 0.19, 0.18), dict(nose=0.8, jaw=0.2, chin=0.4, cheeks=-0.3, smile=1.1, brow=0.6), "fedora", (0.30, 0.24, 0.17), texd="suit_brown", hair=(0.10, 0.07, 0.05))
        sp = 0.98 / 30
        px = lambda f: -1.3 + sp * (f - k4)                                          # noqa: E731
        yt = Y - 2.75
        fh = some + 18
        perform(th, N, [(0, "120_11", 1.6, 1.0, 90)], lambda f: (px(f), yt, 0), lambda f: ((px(f) + 2, yt - 6, 1.5), 0.6) if 30 < (f - k4) % 90 < 70 else ((px(f) + 5, yt, 1.6), 0.3),
                L=[(1, ((0.06, 0.30, 1.10), 1.0, (-0.6, 0.5, 0.2), (0.0, -0.4, 1.0)))], R=[(1, ((0.10, 0.34, 1.16), 1.0, (-0.6, 0.5, 0.2), (0.0, -0.8, 0.5))), (some - 6, ((0.10, 0.34, 1.16), 1.0, (-0.6, 0.5, 0.2), (0.0, -0.8, 0.5))), (some + 8, "lips"), (some + 36, "lips"), (some + 48, ((0.10, 0.34, 1.16), 1.0, (-0.6, 0.5, 0.2), (0.0, -0.8, 0.5)))])
        bg = sackg(0.44)
        track(bg, lambda f: dict(loc=(px(f) + 0.36, yt, 0.93 + 0.018 * math.sin(f * 0.42)), rot=(0, 4 * math.sin(f * 0.21), 6)))
        drop = [exc + 24, exc + 47, some + 4, some + 30, some + 52]
        for i, f in enumerate(drop):
            c = eagle(0.075, (0, 0, 0), n=72, rings=24, name="Drop")
            xx, yy = px(f) + 0.36, yt - 0.30

            def dm(q, f=f, xx=xx, yy=yy, i=i):
                t = (q - f) / 30
                z = 1.22 + 0.9 * t - 4.9 * t * t
                if z > 0.012:
                    return dict(loc=(xx + 0.25 * t, yy - 0.5 * t, z), rot=(t * 600, 0, t * 300))
                t1 = (0.9 + math.sqrt(0.81 + 4 * 4.9 * 1.208)) / 9.8
                u = t - t1
                w = min(1, u / 0.9)
                x1, y1 = xx + 0.25 * t1, yy - 0.5 * t1
                return dict(loc=(x1 + 0.35 * w * (2 - w) * 0.8, y1 - 0.5 * w * (2 - w) * 0.6, max(0.012, 0.075 * (1 - max(0, (u - 0.6) / 0.35)) ** 0.6 if u < 0.95 else 0.012)), rot=(90 * min(1, max(0, (u - 0.55) / 0.4)) * 1.0, 700 * w * (2 - w), 40 * i))
            track(c, dm)
            hide(c, f)
        gd = k5.navy("Guard", 1, False)
        k5.hat(gd, "peaked", (0.07, 0.09, 0.17))
        perform(gd, N, [(0, "77_02", 7.0, 1, 24)], (-2.35, Y - 1.35, 0), lambda f: ((-9, Y - 7, 2.3), 0.95), R=[(1, "hips")], L=[(1, "down")])
        o = number("~20", (3.15, Y - 2.2, 0), 1.25, goldm())
        popin(o, T("twenty", k=1) - 3)
        fly(k4, N + 1, [
            (k4, (-1.9, Y - 7.4, 1.5), (-0.8, yt, 1.35), 30, 4.9, 8),
            (some, (1.1, Y - 8.0, 1.5), (1.1, yt, 1.22), 30, 5.2, 8),
            (out, (2.7, Y - 7.0, 1.4), (2.2, yt, 1.15), 32, 4.3, 7),
            (N, (3.9, Y - 6.2, 1.35), (px(N) - 0.1, yt, 1.12), 34, 3.5, 7),
        ], smooth=5, seed=5, full=True)


def s_molten():
    m = bpy.data.materials.get("Molten")
    if m:
        return m
    m = bpy.data.materials.new("Molten")
    m.use_nodes = True
    nt = m.node_tree
    N_, L_ = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    nz, cr = N_("ShaderNodeTexNoise"), N_("ShaderNodeValToRGB")
    nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 2.2, 5
    nz.inputs["Distortion"].default_value = 1.6
    for f, w in ((0, 0.0), (1000, 12.0)):
        nz.inputs["W"].default_value = w
        nz.inputs["W"].keyframe_insert("default_value", frame=f)
    kit3.linear(nt)
    tc = N_("ShaderNodeTexCoord")
    L_(tc.outputs["Object"], nz.inputs["Vector"])
    e = cr.color_ramp.elements
    from x6 import srgb
    e[0].position, e[0].color = 0.36, (*srgb((0.98, 0.30, 0.03)), 1)
    e[1].position, e[1].color = 0.62, (*srgb((1.0, 0.86, 0.35)), 1)
    L_(nz.outputs["Fac"], cr.inputs[0])
    L_(cr.outputs[0], b.inputs["Emission Color"])
    L_(cr.outputs[0], b.inputs["Base Color"])
    b.inputs["Emission Strength"].default_value = 2.0
    b.inputs["Roughness"].default_value = 0.25
    return m


def stream6(src, n, f0, f1, N, Y, r=0.17):
    """gold pieces slide down the chute and fall into the pot; each one is its own short path, no heap is needed"""
    g = np.random.default_rng(6)
    out = []
    a, yw = math.radians(28), math.radians(20)
    ax = Vector((math.cos(yw) * math.cos(a), math.sin(yw) * math.cos(a), math.sin(a)))
    top, lip = Vector((4.6, Y + 1.0, 4.1)) + ax * 2.3, Vector((4.6, Y + 1.0, 4.1)) - ax * 1.1
    sd = Vector((-math.sin(yw), math.cos(yw), 0))
    for i in range(n // 3):
        b = f0 + (f1 - f0) * (i + g.uniform(0, 1)) / (n // 3)
        o = link(bpy.data.objects.new("Str", src.data))
        rr = r * g.uniform(0.9, 1.05)
        o.scale = (rr,) * 3
        q, h, sp, sg = g.uniform(-0.32, 0.32), g.uniform(0.05, 0.28), g.uniform(-14, 14), g.uniform(-30, 30)
        T1 = 40.0
        vl = (lip - top) / T1 * 1.25                                             # speed at the lip, m per frame
        F, P, R_ = [], [], []
        for f in range(int(b), int(b) + 84):
            t = max(0.0, f - b)
            if t < T1:
                u = (t / T1) ** 1.25
                p = top + (lip - top) * u + sd * q + Vector((0, 0, h))
                rt = (0, -28, 20 + sg * t / T1 * 3)
            else:
                w = t - T1
                p = lip + vl * w + sd * q * (1 - 0.02 * w) + Vector((0, 0, h - 0.5 * 9.8 / 900 * w * w))
                rt = (sp * w, -28 + sp * 0.7 * w, 20 + sg * 3)
            F.append(f)
            P.append(tuple(p))
            R_.append(tuple(math.radians(x) for x in rt))
            if p.z < 0.9:
                break
        x6.curves(o, "location", F, P)
        x6.curves(o, "rotation_euler", F, R_)
        hide(o, F[0], F[-1])
        out.append(o)
    return out


def sackg(s=0.4):
    """cloth sack, open at the top, full of gold pieces"""
    e = empty((0, 0, 0), "Sack6")
    m = kit3.noise_mat("SackC", (0.62, 0.50, 0.33), (0.76, 0.64, 0.45), 20, 0.95, 0.1, 0.8, 8, dist=0.01)
    prof = [(0.0, -0.34), (0.20, -0.335), (0.31, -0.24), (0.34, -0.08), (0.29, 0.10), (0.205, 0.22), (0.19, 0.26), (0.235, 0.33), (0.215, 0.335), (0.17, 0.25)]
    o = kit3.lathe([(r, z) for r, z in prof], (0, 0, 0), m, (0, 0, 0), e, 56, "SackB", True)
    torus(0.200, 0.016, (0, 0, 0.235), mat6("SackR", (0.45, 0.30, 0.16), 0.9), (0, 0, 0), e)
    say("$", (0, -0.335, -0.16), 0.24, ink(), depth=0.012, parent=e)
    g = np.random.default_rng(2)
    for i in range(9):
        a = i * 2.4
        q = 0.11 * math.sqrt(i / 9)
        c = eagle(0.088, (q * math.cos(a), q * math.sin(a), 0.335 + g.uniform(-0.02, 0.05)), e, n=60, rings=14, name="InS")
        c.rotation_euler = (g.uniform(-0.9, 0.9), g.uniform(-0.6, 0.6), g.uniform(0, 6))
    e.scale = (s / 0.44 * 0.62,) * 3
    return e


# ------------------------------------------------------------------ hunted
def pyramid(x, y, h, rz=0, col=((0.80, 0.62, 0.36), (0.93, 0.78, 0.52))):
    m = kit3.noise_mat("Pyr", col[0], col[1], 1.4, 0.9, 0.2, 0.5, 5, dist=0.03)
    V, F, n = [], [], 16
    for i in range(n + 1):
        t = i / n
        for dz in ((0,) if i == 0 else (0, 1)):                                  # courses
            w = h * 0.80 * (1 - (i - dz) / n) if dz == 0 or i == 0 else h * 0.80 * (1 - (i - 1) / n)
            w = h * 0.80 * (1 - (i if dz == 0 else i - 1) / n)
            z = h * t
            k = len(V)
            V += [(-w, -w, z), (w, -w, z), (w, w, z), (-w, w, z)]
    R_ = len(V) // 4
    # order of the rings: outer edge of the step, then inner edge
    Q = [0]
    for i in range(1, n + 1):
        a = 1 + 2 * (i - 1)
        Q += [a + 1, a]
    for a, b in zip(Q[:-1], Q[1:]):
        for j in range(4):
            F.append((4 * a + j, 4 * a + (j + 1) % 4, 4 * b + (j + 1) % 4, 4 * b + j))
    o = mesh("Pyramid", V, F, m, smooth=False)
    o.location = (x, y, 0)
    o.rotation_euler.z = math.radians(rz)
    return o, R_


def towers(P, seed=1, lit=0.25):
    """blocks of a city: P = [(x, y, w, d, h, steps)]; windows from a grid in the material"""
    g = random.Random(seed)
    cols = [(0.62, 0.67, 0.75), (0.74, 0.76, 0.79), (0.55, 0.60, 0.68), (0.80, 0.74, 0.66), (0.69, 0.60, 0.54)]
    wn, lt = mat6("TwW", (0.22, 0.30, 0.42), 0.12, 0.6, coat=0.6), emit6("TwL", (1.0, 0.86, 0.55), 1.1)
    for x, y, w, d, h, st in P:
        m = mat6(f"Tw{g.randrange(5)}", cols[g.randrange(5)], 0.6, 0.3)
        z = 0
        for k in range(st):
            hh = h * (0.62 if k == 0 and st > 1 else (0.38 / max(1, st - 1) if st > 1 else 1))
            q = 1 - 0.20 * k
            box((w * q, d * q, hh), (x, y, z + hh / 2), m, 0.03)
            V, F, mi = [], [], []
            nx, nz = max(2, int(w * q / 0.62)), max(1, int(hh / 0.72))
            for i in range(nx):
                for j in range(nz):
                    cx, cz = x - w * q / 2 + (i + 0.5) * w * q / nx, z + (j + 0.5) * hh / nz
                    a = len(V)
                    V += [(cx - 0.17, y - d * q / 2 - 0.012, cz - 0.22), (cx + 0.17, y - d * q / 2 - 0.012, cz - 0.22), (cx + 0.17, y - d * q / 2 - 0.012, cz + 0.22), (cx - 0.17, y - d * q / 2 - 0.012, cz + 0.22)]
                    F.append((a, a + 1, a + 2, a + 3))
                    mi.append(1 if g.random() < lit else 0)
            o = mesh("Win", V, F, wn, smooth=False)
            o.data.materials.append(lt)
            o.data.polygons.foreach_set("material_index", np.array(mi, np.int32))
            z += hh
        if st > 2:
            cyl(0.07, h * 0.20, (x, y, z + h * 0.10), kit3.steel(), n=12)


def paddle(txt, parent=None):
    e = empty((0, 0, 0), "Paddle", parent)
    cyl(0.014, 0.34, (0, 0, 0.10), pr.wood("PadW", (0.42, 0.25, 0.13), (0.60, 0.39, 0.21)), parent=e, n=12)
    cyl(0.16, 0.018, (0, 0, 0.40), mat6("PadF", (0.97, 0.97, 0.95), 0.5), (90, 0, 0), e, 48, bevel=0.005)
    torus(0.155, 0.011, (0, 0, 0.40), mat6("PadR", (0.75, 0.10, 0.12), 0.4, 0.5, coat=0.4), (90, 0, 0), e, 48, 8)
    for s_ in (-1, 1):
        say(txt, (0, s_ * 0.011, 0.335), 0.13, ink(), rot=(90, 0, 0 if s_ < 0 else 180), depth=0.004, parent=e)
    return e


@scene("c2")
def c2(N):
    from p6 import fez, moustache, paperbag, runner, flag6
    setup(N, bounces=(6, 2, 4, 8, 20))
    bright(sun=(48, 0, -36), energy=2.7)
    src = flatcoin()  # noqa: F841
    one, kng, y96, pret, grab, hotel, ny, today, exact, y21, paid, mill = T("One made"), T("the king"), T("In 1996"), T("pretended"), T("and grabbed"), T("in a fancy"), T("New"), T("And today"), T("exactly"), T("In 2021"), T("paid"), T("nineteen")
    k1, k2, k3, k4 = round(one - 4), round(y96 - 4), round(today - 4), round(y21 - 4)

    @x6.part(None, k1)
    def _():
        v, r = 0.112, 0.52
        c = eagle(r, (0, 0, r))
        cx = lambda f: v * f + 0.25 * math.sin(f * 0.05)                         # noqa: E731
        track(c, lambda f: dict(loc=(cx(f), 0.35 * math.sin(f * 0.045), r + 0.10 * abs(math.sin(f * 0.17))), rot=(7 * math.sin(f * 0.09), math.degrees(cx(f) / r), 6 * math.cos(f * 0.045))))
        for i, (dx, y) in enumerate(((-1.75, 0.35), (-2.6, -0.75), (-3.1, 1.15), (-4.3, 0.1))):
            a = k5.suit(f"Ag{i}", (0.05, 0.05, 0.06), dict(nose=0.3 * i - 0.2, jaw=0.5, chin=0.5, cheeks=0.2 * (i % 2), brow=0.6), "fedora", (0.12, 0.12, 0.14), texd="suit_black", hair=(0.10, 0.07, 0.05))
            go = lambda f, dx=dx, y=y, i=i: (cx(f) + dx + 0.18 * math.sin(f * 0.06 + i), y, 0)   # noqa: E731
            runner(a, k1 + 2, go, 90, 0.23 * i, lambda f: ((cx(f) + 1, 0, 0.5), 0.5), **(dict(R=[(1, ((0.10, 0.62, 1.02), 0.9, (0.0, 1.0, -0.3), (0.0, 0.2, -1.0)))]) if i in (0, 2) else {}))
        say("SECRET SERVICE", (4.4, 2.6, 1.95), 0.74, ink(), depth=0.16)
        fly(1, k1, [
            (1, (cx(1) + 2.1, -3.3, 0.62), (cx(1) - 0.6, 0, 0.95), 29, 3.9, 7),
            (k1 * 0.45, (cx(k1 * 0.45) + 1.2, -5.0, 1.25), (cx(k1 * 0.45) - 1.0, 0, 1.0), 29, 5.0, 8),
            (k1, (cx(k1) - 0.4, -4.9, 1.5), (cx(k1) - 0.6, 0, 0.95), 29, 4.9, 8),
        ], smooth=4, full=True, shakes=())

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        Y = 50.0
        sand = kit3.noise_mat("Sand6", (0.90, 0.74, 0.48), (0.97, 0.85, 0.62), 2.2, 0.95, 0.1, 0.5, 6, dist=0.05)
        g = np.random.default_rng(3)  # noqa: F841
        V, F, n, m = [(0, 0, 0.16)], [], 110, 26
        for i in range(1, m + 1):
            for j in range(n):
                a, q = 2 * math.pi * j / n, i / m
                rr = 11.5 * (1 + 0.05 * math.sin(3 * a + 1) + 0.03 * math.sin(7 * a))
                z = 0.16 + 0.07 * math.sin(q * 16 + 2 * math.sin(3 * a)) * q - 0.16 * max(0, (q - 0.86) / 0.14) ** 2 - 0.08 * max(0, (q - 0.86) / 0.14)
                V.append((rr * q * math.cos(a), rr * q * 0.72 * math.sin(a), z))
        F += [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]
        F += [(1 + (i - 1) * n + j, 1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i - 1) * n + (j + 1) % n) for i in range(1, m) for j in range(n)]
        mesh("Dune", V, F, sand, (1.5, Y + 2.8, 0))
        for x, y, h, q in ((-2.9, 6.4, 3.9, 8), (2.1, 7.4, 5.0, -5), (6.6, 6.2, 3.0, 12)):
            o, _r = pyramid(x, Y + y, h, q)
            o.location.z = 0.05
        pr.palm((-4.9, Y + 2.6, 0.1), 0.62, 2, 0.5)
        pr.palm((5.6, Y + 2.4, 0.1), 0.55, 5, 0.4)
        kg = k5.suit("Farouk", (0.90, 0.88, 0.82), dict(nose=0.4, cheeks=1.1, jaw=0.5, chin=-0.1, smile=1.0), texd="suit_cream", hair=(0.06, 0.045, 0.035), beard="moustache", belly=1.0, skin="tan")
        fez(kg)
        hx = 1.35
        f = kng + 4
        r = 0.30
        hand = Vector((hx - 0.60, Y - 0.52, 1.43 + r))
        f1 = f - 16
        xs = lambda q: -6.5 + 6.1 * min(1, max(0, (q - k1 + 6) / (f1 - k1 + 6)))  # noqa: E731
        A = arc6((xs(f1), Y - 0.9, 0.2 + r), tuple(hand), 0.9)

        def coin_at(q):
            if q < f1:
                return (xs(q), Y - 0.9 + 0.1 * math.sin(q * 0.2), 0.22 + r + 0.10 * abs(math.sin(q * 0.25)))
            p = A(min(1, (q - f1) / 16))
            return (p.x, p.y, p.z + (0.02 * math.sin(q * 0.15) if q > f else 0))
        perform(kg, N, [(0, "77_02", 6.0, 1, -12)], (hx, Y - 0.2, 0.2), lambda q: (coin_at(q), 0.8),
                R=[(1, "low"), (f - 12, "low"), (f - 2, ((0.50, 0.32, 1.20), 1.0, (0.75, 0.6, 0.1), (0.0, 0.2, 1.0)))], L=[(1, "hips"), (f + 4, "hips"), (f + 16, "shrug")])
        c = eagle(r)
        track(c, lambda q: dict(loc=coin_at(q), rot=(0, math.degrees(xs(q) / r) if q < f1 else math.degrees(xs(f1) / r) % 360 * (1 - ease((q - f1) / 16, "s")), 0 if q < f1 else 720 * ease((q - f1) / 30, "out") + 10 * math.sin((q - f) * 0.06))))
        for i, (x, y, s_) in enumerate(((2.9, 0.5, 0.75), (-0.5, 1.2, 0.5))):    # he collected everything
            from p6 import cone
            cone(src, (x, Y + y, 0.15), s_, s_ * 0.75, int(420 * s_), 0.10, 4 + i, flat=0.45)
        k5.crownprop(0.9).location = (2.9, Y + 0.5, 0.70)
        idx = lambda u, w: 1 if (((u - 0.44) * 1.55) ** 2 + (w - 0.5) ** 2 < 0.30 ** 2 and ((u - 0.52) * 1.55) ** 2 + (w - 0.5) ** 2 > 0.25 ** 2) else 0   # noqa: E731
        flag6((-3.0, Y + 1.7, 0.1), 3.3, 1.6, 1.02, idx, [mat6("EgG", (0.02, 0.40, 0.16), 0.8), mat6("SwW", (0.97, 0.97, 0.97), 0.8)], N, n=44)
        o = say("EGYPT", (-2.3, Y + 0.35, 0.17), 0.66, ink(), depth=0.14)
        popin(o, T("Egypt") - 3)
        fly(k1, k2, [
            (k1, (-4.4, Y - 6.3, 1.5), (-3.4, Y + 0.5, 1.15), 30, 6.0, 9),
            (f - 6, (-0.2, Y - 6.5, 1.8), (0.1, Y + 0.8, 1.45), 30, 6.0, 9),
            (k2, (0.35, Y - 6.2, 1.9), (0.0, Y + 0.6, 1.42), 30, 5.8, 9),
        ], smooth=5, seed=2, full=[(k1, f + 16)])

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        Y, Z = 120.0, 12.0
        # the building under the room
        towers([(0, Y + 1.0, 7.4, 5.4, Z - 0.15, 1)], 3, 0.35)
        cr, wl = mat6("HtC", (0.60, 0.10, 0.13), 0.95, 0.1), mat6("HtW", (0.93, 0.87, 0.74), 0.7, 0.2)
        box((7.6, 5.6, 0.2), (0, Y + 1.0, Z - 0.1), mat6("HtF", (0.80, 0.76, 0.68), 0.5), 0.03)
        box((5.4, 3.7, 0.03), (0, Y + 0.8, Z + 0.012), cr, 0.01)
        for x0, x1 in ((-3.8, -2.45), (-1.15, 1.15), (2.45, 3.8)):
            box((x1 - x0, 0.14, 3.2), ((x0 + x1) / 2, Y + 3.7, Z + 1.6), wl, 0.01)
        for x in (-1.8, 1.8):
            box((1.3, 0.14, 0.75), (x, Y + 3.7, Z + 0.375), wl, 0.0)
            box((1.3, 0.14, 0.55), (x, Y + 3.7, Z + 2.925), wl, 0.0)
            box((0.05, 0.10, 1.9), (x, Y + 3.66, Z + 1.7), goldm(), 0.01)
            for s_ in (-1, 1):
                box((0.36, 0.10, 2.5), (x + s_ * 0.80, Y + 3.55, Z + 1.55), mat6("Curt", (0.50, 0.07, 0.10), 0.9, 0.1), 0.04)
        box((0.14, 5.4, 3.2), (-3.75, Y + 1.0, Z + 1.6), wl, 0.01)
        box((0.14, 5.4, 3.2), (3.75, Y + 1.0, Z + 1.6), wl, 0.01)
        box((7.7, 0.18, 0.22), (0, Y + 3.68, Z + 3.25), goldm(), 0.03)
        pr2.chandelier((0, Y + 1.2, Z + 3.05), 0.9)
        t = k5.table5((0, Y + 0.25, Z), 0.62, 0.74)  # noqa: F841
        c = eagle(0.115, n=100, rings=36)
        cs = k5.case5((0.0, Y + 0.45, Z + 0.74), 0, None, (0.12, 0.10, 0.10), 0.8, open_=lambda q: 100)  # noqa: F841
        sl = k5.suit("Seller", (0.36, 0.33, 0.28), dict(nose=0.5, cheeks=0.6, chin=0.1, jaw=0.1, smile=0.7), texd="suit_tweed", hair=(0.55, 0.54, 0.52), hair_style="receding")
        by = k5.suit("Buyer", (0.10, 0.12, 0.20), dict(nose=0.2, jaw=0.7, chin=0.6, brow=0.6), texd="suit_navy", hair=(0.12, 0.08, 0.05))
        g0 = grab + 3
        perform(sl, N, [(0, "77_02", 3.0, 1, -62)], (1.28, Y + 0.15, Z), lambda f: ((-1.2, Y - 0.1, Z + 1.55), 0.8), R=[(1, "give"), (pret + 20, "give"), (pret + 32, "down"), (g0 + 2, "down"), (g0 + 12, "up")], L=[(1, "down"), (g0 + 2, "down"), (g0 + 12, "up")])
        mo = moustache(by)
        perform(by, N, [(0, "77_02", 8.0, 1, 62)], (-1.28, Y + 0.10, Z), lambda f: ((1.2, Y + 0.1, Z + 1.55), 0.8) if f < pret or f > pret + 34 else ((0.3, Y - 7, Z + 1.5), 0.9),
                L=[(1, "down"), (pret + 2, "down"), (pret + 12, "chin"), (pret + 34, "chin"), (g0 - 8, "down")], R=[(1, "down"), (g0 - 10, "down"), (g0, ((0.10, 1.02, 0.98), 1.0, (0.0, 1.0, -0.2), (0.0, 0.0, -1.0))), (g0 + 8, ((0.10, 1.02, 0.98), 1.0, (0.0, 1.0, -0.2), (0.0, 0.0, -1.0))), (g0 + 20, "up")])
        for o in mo:
            x6.vis(o, None, round(g0 + 4))
        fm = empty((0, 0, 0), "FlyM")
        for sx in (-1, 1):
            for i in range(9):
                q = i / 8
                s = sphere(1.0, (sx * (0.006 + 0.062 * q), 0.0, -0.010 * math.sin(q * 3.0) + 0.060 * max(0, q - 0.55) ** 1.2), mat6("Mou(0.05, 0.035, 0.025)", (0.05, 0.035, 0.025), 0.7, 0.3), fm, 12)
                s.scale = (0.012, 0.010, 0.0125 - 0.009 * q)
        f = round(g0 + 4)
        track(fm, lambda q: dict(loc=(-1.10 + 0.020 * (q - f), Y - 0.02 - 0.035 * (q - f), Z + 1.55 + 0.055 * (q - f) - 0.0032 * (q - f) ** 2), rot=(12 * (q - f), 9 * (q - f), 30), scale=1.5))
        hide(fm, f, f + 40)
        track(c, lambda q: dict(loc=(0.0, Y + 0.20, Z + 0.90 + 0.006 * math.sin(q * 0.1)), rot=(-12, 0, 8 * math.sin(q * 0.05))) if q < g0 else dict(loc=tuple(Vector((0.0, Y + 0.20, Z + 0.90)).lerp(Vector((-1.02, Y - 0.16, Z + 2.05)), ease((q - g0 - 6) / 14, "s"))), rot=(-12, 0, 360 * ease((q - g0 - 6) / 20, "s"))))
        bdg = empty((0, 0, 0), "Badge")                                         # the badge comes out
        kit3.extrude([(0.16 * (1 if i % 2 == 0 else 0.66) * math.cos(math.radians(90 + 36 * i)), 0.16 * (1 if i % 2 == 0 else 0.66) * math.sin(math.radians(90 + 36 * i))) for i in range(10)], 0.02, (0, 0.01, 0), goldm(), (90, 0, 0), bdg, 0.004)
        cyl(0.075, 0.03, (0, -0.01, 0), mat6("BdB", (0.08, 0.16, 0.45), 0.4, 0.5, coat=0.5), (90, 0, 0), bdg, 32)
        say("USA", (0, -0.03, -0.022), 0.045, goldm(), depth=0.006, parent=bdg)
        bdg.location = (-0.62, Y - 0.75, Z + 1.52)
        popin(bdg, g0 + 14, 1.5)
        # more agents behind the sofa
        box((2.3, 0.75, 0.42), (0.0, Y + 2.55, Z + 0.25), mat6("SofaG", (0.10, 0.34, 0.28), 0.8, 0.2), 0.10)
        box((2.3, 0.26, 0.62), (0.0, Y + 2.88, Z + 0.66), mat6("SofaG", (0.10, 0.34, 0.28), 0.8, 0.2), 0.10)
        for s_ in (-1, 1):
            box((0.28, 0.78, 0.62), (s_ * 1.15, Y + 2.55, Z + 0.34), mat6("SofaG", (0.10, 0.34, 0.28), 0.8, 0.2), 0.10)
        for i, x in enumerate((-0.55, 0.55)):
            a = k5.suit(f"Ag{i}", (0.05, 0.05, 0.06), dict(nose=0.3 * i, jaw=0.5, chin=0.5, brow=0.6), texd="suit_black", hair=((0.10, 0.07, 0.05), (0.42, 0.28, 0.14))[i])
            z = lambda q, i=i: Z - 1.25 * (1 - ease((q - g0 - 5 - 4 * i) / 9, "out"))   # noqa: E731
            perform(a, N, [(0, "77_02", 4.0 + 3 * i, 1, 10 - 20 * i)], lambda q, x=x, z=z: (x, Y + 3.27, z(q)), (1.2, Y, Z + 1.5), R=[(1, "point")], L=[(1, "down")])
            x6.hideP(a, g0 + 4)
        o = number("1996", (0, Y + 3.45, Z + 1.75), 0.52, ink())
        popin(o, y96 - 3)
        popout(o, pret + 4)
        # the street side
        say("HOTEL", (0, Y - 1.86, Z - 1.9), 1.35, emit6("HotS", (1.0, 0.20, 0.12), 1.6), depth=0.16)
        g = random.Random(7)
        B = []
        for i in range(46):
            x, y = g.uniform(-42, 42), Y + g.uniform(6, 46)
            if abs(x) < 7.5 and y < Y + 12:
                x += 14 if x > 0 else -14
            B.append((x, y, g.uniform(3.2, 5.6), g.uniform(3, 5), g.uniform(6, 15.5) * (0.8 + 0.5 * (y - Y) / 46), g.choice((1, 1, 2, 3))))
        B += [(-12.5, Y + 13, 5.6, 5.0, 25, 4), (15.5, Y + 15, 5.0, 4.6, 21, 3), (-7.9, Y - 0.5, 4.4, 4.6, 7.5, 1), (8.2, Y + 0.2, 4.8, 4.6, 9.4, 2), (-14, Y + 1, 5.0, 4.6, 9.8, 1), (14.4, Y + 0.6, 4.6, 4.6, 6.4, 1)]
        towers(B, 9, 0.18)
        fly(k2, k3, [
            (k2, (0.5, Y - 4.0, Z + 1.75), (0.0, Y + 0.5, Z + 1.12), 30, 4.2, 6),
            (pret + 6, (0.1, Y - 3.5, Z + 1.60), (-0.25, Y + 0.3, Z + 1.28), 32, 3.6, 6),
            (g0 + 12, (-0.1, Y - 4.3, Z + 1.75), (-0.1, Y + 0.5, Z + 1.30), 30, 4.3, 7),
            (hotel + 14, (0.6, Y - 9.5, Z + 1.9), (0.0, Y + 1, Z + 0.7), 30, 9.5, 10),
            (ny + 4, (2.6, Y - 24, Z + 4.0), (0.3, Y + 3, Z - 1.6), 29, 25, 16),
            (k3, (3.6, Y - 28, Z + 4.8), (0.3, Y + 3, Z - 1.8), 29, 29, 16),
        ], smooth=5, seed=3, full=[(g0 - 3, g0 + 26), (hotel, ny + 6)])

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        Y = 220.0
        d = 0.66
        P = [((i - 27) * d + 0.33 * (j % 2), (j - 5) * d * 0.9) for j in range(40) for i in range(55)]
        P = [p for p in P if math.hypot(p[0], p[1]) > 0.3]
        R_ = [math.hypot(p[0], p[1]) for p in P]
        bands = [0, 1.6, 2.8, 4.2, 6, 8.2, 11, 15, 99]
        for b in range(len(bands) - 1):
            Q = [(x, y, 0.06) for (x, y), r in zip(P, R_) if bands[b] <= r < bands[b + 1]]
            o = x6.scatter(src, Q, np.full(len(Q), 0.29), None, "Sea", b)
            o.location = (0, Y, 0)
            f = exact - 20 + 2.4 * (len(bands) - 2 - b)
            key(o, "location", [(f, (0, Y, 0), "QUAD_IN"), (f + 9, (0, Y, -0.30))])
            hide(o, None, f + 9)
        c = eagle(0.29, (0, Y, 0))
        f = exact - 4
        track(c, lambda q: dict(loc=(0, Y, 0.06 + 1.45 * ease((q - f) / 20, "out") + 0.03 * math.sin(q * 0.08) * (q > f)), rot=(-90 * (1 - ease((q - f) / 16, "out")), 0, 720 * ease((q - f) / 34, "out") + 8 * math.sin(q * 0.05)), scale=1 + 1.35 * ease((q - f) / 22, "out")))
        pl = cyl(0.66, 0.72, (0, Y, 0.36), mat6("Plinth", (0.96, 0.965, 0.97), 0.35, 0.5, coat=0.3), n=64, bevel=0.03)
        track(pl, lambda q: dict(loc=(0, Y, 0.36 - 0.80 * (1 - ease((q - f - 2) / 16, "out")))))
        hide(pl, f)
        o = number("1", (1.35, Y - 0.1, 0), 1.9, goldm())
        popin(o, exact + 4)
        tk = k5.tickmark((-1.25, Y - 0.55, 1.15), 0.42)
        popin(tk, T("legal") - 2, 1.0)
        o = number("445,500", (0, Y - 3.4, 0.18), 1.0, ink())
        popin(o, T("half") - 6)
        popout(o, exact - 16)
        fly(k3, k4, [
            (k3, (-2.6, Y - 7.0, 2.2), (0.4, Y + 1.0, 0.1), 29, 6.5, 9),
            (exact - 18, (-0.4, Y - 8.4, 3.9), (0, Y - 0.2, 0.35), 29, 8.5, 10),
            (exact + 14, (0.3, Y - 5.8, 2.1), (0.05, Y, 1.10), 31, 5.8, 9),
            (k4, (0.7, Y - 5.0, 1.75), (0.1, Y, 1.12), 32, 5.0, 8),
        ], smooth=5, seed=5)

    @x6.part(k4, None)
    def _():                                                                    # noqa: F811
        Y = 270.0
        box((4.2, 3.0, 0.34), (-2.6, Y + 0.6, 0.17), pr.wood("StageW", (0.34, 0.18, 0.10), (0.48, 0.28, 0.16)), 0.03)
        ld = empty((-2.0, Y + 0.2, 0.34), "Lectern")
        wd = pr.wood("CaseW", (0.24, 0.11, 0.06), (0.36, 0.19, 0.10))
        box((0.34, 0.66, 1.0), (0, 0, 0.5), wd, 0.03, parent=ld)
        box((0.52, 0.80, 0.05), (0.02, 0, 1.03), wd, 0.015, (0, 10, 0), ld)
        cyl(0.16, 0.02, (0.175, 0, 0.62), goldm(), (0, 90, 0), ld, 40)
        cyl(0.075, 0.03, (0.06, 0.18, 1.07), wd, parent=ld, n=28)
        au = k5.suit("Auct", (0.05, 0.05, 0.06), dict(nose=0.8, cheeks=-0.3, chin=0.3, long=0.4, smile=0.8), texd="suit_black", hair=(0.40, 0.39, 0.38), hair_style="receding", glasses=True)
        bang = mill + 6
        up_ = ((0.20, 0.40, 1.62), 1.0, (-0.2, 0.6, 0.7), (-1.0, 0.0, 0.1))
        dn_ = ((0.16, 0.52, 1.16), 1.0, (-0.1, 1.0, -0.1), (-1.0, 0.0, 0.0))
        rs = [(1, "point"), (paid, "point"), (bang - 14, up_), (bang - 4, up_), (bang, dn_), (bang + 7, up_), (bang + 11, dn_), (bang + 40, dn_)]
        perform(au, N, [(0, "77_02", 2.0, 1, 84)], (-2.55, Y + 0.2, 0.34), (2.0, Y + 0.3, 1.4), L=rs, R=[(1, "table")])
        fn = k5.hand("L", (-2.55, Y + 0.2), 84, rs, 0.34)
        gv = empty((0, 0, 0), "Gavel")
        cyl(0.013, 0.34, (0, 0.10, 0), wd, (90, 0, 0), gv, 14)
        kit3.lathe([(0.0, -0.10), (0.050, -0.10), (0.058, -0.08), (0.050, -0.055), (0.050, 0.055), (0.058, 0.08), (0.050, 0.10), (0.0, 0.10)], (0, -0.11, 0), wd, (0, 0, 0), gv, 30, "GvH", True)

        def gm(q):
            p = fn(q)[0]
            h = min(1, max(0, (p[2] - 1.5) / 0.46))
            return dict(loc=(p[0] + 0.06, p[1], p[2] + 0.05), rot=(0, 0, 90)) if h is None else dict(loc=(p[0] + 0.10, p[1] + 0.0, p[2] + 0.045), rot=(0, -62 * h, 90))
        track(gv, gm)
        hide(gv, bang - 20)
        bu = k5.suit("Some", (0.10, 0.10, 0.12), None, texd="suit_black")
        paperbag(bu)
        f = paid - 8
        perform(bu, N, [(0, "77_02", 5.0, 1, -52)], (0.55, Y - 0.35, 0), lambda q: ((-2.2, Y + 0.2, 1.9), 0.7) if q < bang + 10 else ((1.2, Y - 7, 1.55), 0.8), R=[(1, "down"), (f, "down"), (f + 9, "up")], L=[(1, "down"), (bang + 6, "down"), (bang + 18, "shrug")])
        fb = k5.hand("R", (0.55, Y - 0.35), -52, [(1, "down"), (f, "down"), (f + 9, "up")])
        pd = paddle("?")
        track(pd, lambda q: dict(loc=(fb(q)[0][0], fb(q)[0][1], fb(q)[0][2] - 0.02), rot=(0, 4 * math.sin(q * 0.3) * (q < bang), 14)))
        hide(pd, f + 4)
        for i, (k, x, y, rz) in enumerate(((0, 1.7, 0.55, -70), (1, 2.5, -0.25, -66), (4, 2.9, 0.95, -72), (5, 3.7, 0.25, -70), (7, 1.35, 1.55, -74), (8, 4.3, 1.1, -70), (3, 3.6, 1.9, -74), (2, 2.4, 2.0, -74))):
            o = link(bpy.data.objects.new(f"Bid{i}", k6.person(k).data))
            o.location, o.rotation_euler = (x, Y + y, 0), (0, 0, math.radians(rz))
            ps = paddle(str((12, 48, 7, 31, 90, 5, 66, 23)[i]))
            p0 = y21 + 6 + 9 * ((i * 5) % 8)
            z = lambda q, p0=p0: 1.32 + 0.66 * ease((q - p0) / 7, "out") * (1 - ease((q - paid - 2 * (p0 % 7)) / 8, "s"))   # noqa: E731
            track(ps, lambda q, x=x, y=y, z=z: dict(loc=(x - 0.28, Y + y - 0.30, z(q)), rot=(0, 3 * math.sin(q * 0.2 + x), 10)))
            hide(ps, p0, paid + 24)
        F = list(range(round(y21) + 10, round(bang) - 3, 3))
        at = (-0.6, Y + 3.3, 3.2)
        for i, q in enumerate(F):
            u = (i + 1) / len(F)
            vv = round((0.5e6 + (18.9e6 - 0.5e6) * u ** 1.15) / 1e5) * 1e5
            o = number(f"${int(vv):,}", at, 0.92, ink())
            x6.vis(o, q, q + 3)
        o = number("$18,900,000", at, 0.92, goldm())
        q = F[-1] + 3
        key(o, "scale", [(q, (1.25,) * 3, "BACK_OUT"), (q + 9, (1, 1, 1))])
        hide(o, q)
        o = say("2021", (-3.45, Y - 0.45, 0.36), 0.62, ink(), depth=0.14)
        popin(o, y21 + 4)
        popout(o, paid + 8)
        fly(k4, N + 1, [
            (k4, (-1.9, Y - 7.4, 2.1), (-1.3, Y + 0.8, 1.55), 30, 7.4, 9),
            (paid, (-0.1, Y - 7.0, 2.0), (-0.5, Y + 0.6, 1.72), 30, 6.8, 9),
            (bang - 2, (-0.4, Y - 6.2, 1.95), (-0.55, Y + 0.5, 1.75), 31, 6.0, 9),
            (N, (0.5, Y - 5.2, 1.8), (-0.15, Y + 0.3, 1.65), 32, 4.9, 8),
        ], smooth=5, seed=6, shakes=((bang, 0.02, 7),))


@scene("c3")
def c3(N):
    from p6 import pizzabox
    setup(N, bounces=(6, 2, 4, 8, 20))
    bright(sun=(48, 0, -36), energy=2.7)
    bucks, buy, pz, no = T("twenty bucks"), T("You could buy"), T("pizza"), T("Please")
    he = pr4.hero("Hero")
    hx, cx = -0.72, 0.78
    hold = ((0.10, 0.50, 1.10), 1.0, (-0.1, 0.5, 0.85), (-0.9, 0.2, 0.2))
    perform(he, N, [(0, "77_02", 4.0, 1, 40)], (hx, 0, 0), lambda f: ((-0.3, -0.5, 1.32), 0.8) if f < buy - 4 else (((cx, 0, 1.55), 0.85) if f < no + 2 else ((0.2, -5, 1.6), 0.9)),
            R=[(1, hold), (buy + 4, hold), (buy + 16, "give"), (no - 2, "give"), (no + 8, "chest")], L=[(1, "down"), (no - 2, "down"), (no + 9, "chest")])
    fn = k5.hand("R", (hx, 0), 40, [(1, hold), (buy + 4, hold), (buy + 16, "give"), (no - 2, "give"), (no + 8, "chest")])
    r = 0.135
    c = eagle(r, n=140, rings=50)

    def cm(q):
        p, _, d, _n = fn(q)
        return dict(loc=(p[0] + d[0] * 0.13 + 0.03, p[1] + d[1] * 0.13 - 0.05, p[2] + d[2] * 0.06 + r + 0.05), rot=(-6, 0, 14 + 26 * math.sin(q * 0.10) * (q < buy) + 360 * ease((q - bucks + 6) / 26, "s")))
    track(c, cm)
    hide(c, None, no + 7)
    o = say("$20", (-2.15, 0.9, 0.0), 1.0, ink(), depth=0.16)
    popin(o, bucks - 2)
    co = pr4.guy("Courier", "suit", dict(nose=0.3, cheeks=0.5, smile=1.3, chin=0.2), top=("short", (0.84, 0.12, 0.10)), pants=(0.16, 0.18, 0.24), hair=(0.42, 0.28, 0.14), hair_style="short", fingers=0.4)
    k5.hat(co, "peaked", (0.84, 0.12, 0.10), None)
    f = buy - 2
    px = lambda q: cx + 3.6 * (1 - ease((q - f + 18) / 24, "out"))                # noqa: E731
    lo = ((0.17, 0.40, 1.04), 1.0, (-0.2, 1.0, 0.0), (0, 0, 1.0))
    perform(co, N, [(0, "104_19", 1.5, 1.15, -62), (f + 4, "77_02", 5.0, 1, -46)], lambda q: (px(q), 0.0, 0), lambda q: ((hx, 0, 1.55), 0.85) if q < no + 4 else ((0, -5, 1.6), 0.8), R=[(1, lo)], L=[(1, lo)])
    hide_ = f - 20
    x6.hideP(co, hide_)
    e, lid = pizzabox((0, 0, 0), 0.20)
    track(e, lambda q: dict(loc=(px(q) - 0.36, -0.30, 1.075 + 0.006 * math.sin(q * 0.3)), rot=(0, 0, 0), scale=0.20))
    key(lid, "rotation_euler", [(pz - 4, (0, 0, 0), "BACK_OUT"), (pz + 8, (math.radians(-104), 0, 0))])
    hide(e, hide_)
    # "Please don't."
    for i, (x, y, fc) in enumerate(((-1.95, 0.75, 30), (-0.35, 1.25, 4), (1.42, 1.2, -12), (2.35, 0.5, -34))):
        a = k5.suit(f"Ag{i}", (0.05, 0.05, 0.06), dict(nose=0.3 * i - 0.2, jaw=0.5, chin=0.5, cheeks=0.2 * (i % 2), brow=0.7), "fedora", (0.12, 0.12, 0.14), texd="suit_black", hair=(0.10, 0.07, 0.05))
        z = lambda q, i=i: -2.0 * (1 - ease((q - no + 7 - 2 * i) / 10, "out"))    # noqa: E731
        stop = ((0.20, 0.52, 1.52), 1.0, (0.0, 0.10, 1.0), (0.0, 1.0, 0.0))
        perform(a, N, [(0, "77_02", 2.0 + 2.3 * i, 1, fc)], lambda q, x=x, y=y, z=z: (x, y, z(q)), (0.0, -0.4, 1.35), R=[(1, stop)], L=[(1, stop if i in (1, 2) else "down")])
        x6.hideP(a, no - 8 + 2 * i)
    fly(1, N + 1, [
        (1, (-0.50, -1.75, 1.62), (-0.50, -0.1, 1.42), 38, 1.6, 5),
        (bucks + 10, (-0.50, -2.5, 1.66), (-0.70, 0, 1.35), 36, 2.4, 6),
        (buy + 6, (0.0, -4.0, 1.75), (0.05, 0, 1.22), 34, 4.0, 8),
        (pz + 10, (0.15, -3.4, 2.25), (0.12, 0, 1.20), 34, 3.5, 7),
        (no + 6, (0.1, -4.7, 1.70), (0.08, 0.1, 1.20), 33, 4.8, 9),
        (N, (0.05, -4.2, 1.62), (0.06, 0.1, 1.25), 33, 4.3, 9),
    ], smooth=4, full=[(buy - 22, buy + 8), (no - 9, no + 14)])
