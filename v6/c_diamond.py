"""Diamonds are not rare: a truck, a hundred million carats, an advertising board"""
from x6 import *  # noqa: F401,F403
from x6 import EM, INK, M, S, Quaternion, T, Vector, act, anim, box, bpy, bright, cyl, emit6, empty, fly, goldm, hide, ink, k6, key, kit3, light, link, mat6, math, np, number, popin, pour, pr4, random, scene, setup, sphere, track, vis  # noqa: F401
from p6 import brilliant, cone, fire, say, tipkeys, tipper
import x6


@scene("d1")
def d1(N):
    setup(N, bounces=(12, 2, 4, 12, 16))
    bright()
    news, year, hund, tons, every, rare, agency = T("bad news"), T("Every year"), T("hundred million"), T("twenty tons"), T("Every single year"), T("Diamonds aren't"), T("They just")
    cut = round(agency - 4)
    # ---- the hero admires his diamond
    p = pr4.hero()
    D = Vector((-0.135, -0.40, 1.50))
    hs = lambda f: 1 - ease((f - year - 2) / 12, "s")                          # noqa: F405,E731
    act(p, N, (0, 0), 0, look=lambda f: ((tuple(D), 0.9) if f < news + 6 else ((0.5, 3.0, 2.9), 0.9 * ease((f - news - 6) / 10, "s")) if f < year + 26 else ((0.4 * math.sin(f * 0.05), -6, 1.3 + 0.5 * math.sin(f * 0.031)), 0.7)), start=3.0)   # noqa: F405
    p.mocap("77_02", 1, N + 2, start=3.0, face=0, at=(0, 0), inplace=True,
            look=lambda f: ((tuple(D), 0.95) if f < news + 4 else ((1.2, 3.0, 2.6), 0.95) if f < year + 30 else ((0.5 * math.sin(f * 0.05), -6, 1.35 + 0.5 * math.sin(f * 0.031)), 0.7)),
            ik={"R": lambda f: ((D.x - 0.030, D.y + 0.070, D.z - 0.165), hs(f), (0.25, -0.15, 0.95), (0.2, -1.0, -0.1)), "L": lambda f: ((0.20, -0.20, 1.12), 0.0)})
    p.curl(0.75, "R", 0.6)
    p.blink([18, 60, 96, 190, 262, 330, 371])
    g = brilliant(0.050, tuple(D))
    g.rotation_mode = "QUATERNION"

    def gem(f):
        u = f / 30
        q = Quaternion((1, 0, 0), math.radians(56 + 6 * math.sin(u * 1.7))) @ Quaternion((0, 0, 1), 0.9 * u)
        d = max(0.0, (f - year - 2) / 30)
        return (D.x - 0.1 * d, D.y - 0.4 * d, D.z - 4.9 * d * d), q
    fs = list(range(0, round(year) + 20))
    x6.curves(g, "location", fs, [gem(f)[0] for f in fs])
    x6.curves(g, "rotation_quaternion", fs, [tuple(gem(f)[1]) for f in fs])
    hide(g, None, year + 18)
    fire(tuple(D), 0.62)
    for dx, dy, dz, e in ((-0.3, -0.25, 0.35, 1.6), (0.35, 0.0, 0.25, 1.2)):
        q = light("AREA", (D.x + dx, D.y + dy, D.z + dz), e, 0.12, (1, 1, 1), tuple(D))
        q.visible_camera = False
    # ---- the truck backs up behind him and tips
    TY, TS = 1.15, 1.45
    t, bed, gate = tipper((0, 0, 0), 180, TS)
    back = lambda f: TY + 5.3 * TS + 15 * (1 - ease((f - 16) / (year - 30), "io"))             # noqa: F405,E731
    track(t, lambda f: dict(loc=(0.0, back(f), 0.0)))
    f0 = round(year - 8)
    tipkeys(bed, gate, [(1, 0), (f0 - 14, 0), (f0 + 34, 46), (N, 46)], N)
    src = brilliant(0.135, (0, 0, -40), clear=False)

    def em(k, u, r):
        return (r.normal(0, 0.62), TY + r.uniform(0.0, 0.5), 1.85 + r.uniform(-0.1, 1.0)), (r.normal(0, 0.35), -2.3 + r.normal(0, 0.45), 0.2)
    pour(src, 2100, 0.108, f0, round(tons + 6), em, N, obstacles=((0, 0, 0.20, 1.50), (0, TY + 1.9, 1.7, 3.0)), seed=4, stick=0.35, cache="d1_main", name="Main")
    grow = lambda o, a, b: track(o, lambda f: dict(scale=(0.55 + 0.45 * ease((f - a) / (b - a), "s"),) * 2 + (max(0.02, ease((f - a) / (b - a), "s")),)))   # noqa: F405,E731
    c0 = cone(src, (0, 0.05, 0), 2.55, 1.66, 1500, 0.10, 3)
    grow(c0, f0 + 14, tons + 14)
    hide(c0, f0 + 14)
    # the other years
    small = None
    for i, x in enumerate((-15.0, -7.5, 7.5, 15.0)):
        q, b2, g2 = tipper((x, TY + 5.3 * TS + 0.0, 0), 180, TS, ((0.90, 0.30, 0.16), (0.16, 0.42, 0.72), (0.20, 0.56, 0.36), (0.93, 0.93, 0.92))[i])
        tipkeys(b2, g2, [(1, 0), (every - 26, 0), (every + 8, 46), (N, 46)], N)
        hide(q, tons - 10)
        if small is None:
            small = pour(src, 1000, 0.108, round(every - 8), round(every + 48), em, N, obstacles=((0, TY + 1.9, 1.7, 3.0),), seed=9, stick=0.35, cache="d1_small", name="Small")
            small.location.x = x
        else:
            o = bpy.data.objects.new("Small", small.data)
            link(o)
            md = o.modifiers.new("Inst", "NODES")
            md.node_group = small.modifiers[0].node_group
            o.location.x = x
        o = cone(src, (x, 0.25, 0), 2.3, 1.45, 900, 0.10, 11 + i)
        grow(o, every + 2, every + 56)
        hide(o, every + 2)
    for i, x in enumerate((-15.0, -7.5, 0.0, 7.5, 15.0)):
        o = say(str(2022 + i), (x, -3.4, 0), 0.95, goldm() if i == 4 else ink())
        popin(o, every - 6 + 3 * abs(i - 2) if i != 2 else every - 8)
    o = number("100,000,000", (0, -3.3, 0.17), 0.92)
    popin(o, hund - 3, dur=11)
    c = say("CARATS", (2.3, -3.9, 0), 0.42, goldm())
    popin(c, T("carats") - 4)
    for z in (o, c):
        hide(z, hund - 4, tons - 5)
    o = number("20 TONS", (0, -3.5, 0), 1.25, goldm())
    popin(o, tons - 5, dur=11)
    hide(o, tons - 6, every - 8)
    # ---- the board
    X = 70.0
    board(X, cut, N)
    fly(1, cut, [
        (1, (D.x - 0.02, D.y - 0.155, D.z + 0.02), tuple(D), 50, 0.155, 9),
        (20, (D.x - 0.05, D.y - 0.24, D.z + 0.03), (D.x + 0.01, D.y, D.z), 46, 0.24, 9),
        (news - 4, (-0.42, -1.25, 1.60), (-0.02, -0.1, 1.56), 38, 0.98, 4.5),
        (news + 22, (-1.0, -2.9, 1.72), (0.0, 1.0, 1.60), 30, 3.0, 5),
        (year + 4, (-1.9, -5.4, 2.0), (0, 2.0, 1.9), 27, 6.0, 8),
        (hund + 8, (-1.5, -9.6, 2.5), (0, 1.0, 1.75), 27, 8.5, 10),
        (tons - 2, (0.9, -9.9, 2.6), (0, 1.0, 1.75), 27, 8.5, 10),
        (every - 4, (3.2, -12.6, 5.0), (0, 2.0, 1.9), 26, 12, 11),
        (every + 34, (2.2, -19.0, 9.6), (0, 1.5, 1.2), 26, 19, 11),
        (rare - 2, (0.4, -6.5, 2.7), (0, 0, 1.35), 32, 6.6, 7),
        (rare + 20, (-0.15, -3.0, 1.72), (0, 0, 1.55), 38, 2.9, 4.5),
        (cut, (-0.2, -2.6, 1.68), (0, 0, 1.56), 39, 2.5, 4),
    ], smooth=4.5, shakes=((f0 + 8, 0.02, 30),), full=[(news - 6, year + 6), (every + 30, rare + 14)])
    fly(cut, N + 1, [
        (cut, (X - 5.6, -8.6, 1.0), (X, 0, 5.0), 24, 10, 10),
        (cut + 34, (X - 2.8, -10.2, 1.9), (X, 0, 4.7), 26, 10.5, 10),
        (cut + 56, (X + 1.6, -6.2, 3.4), (X + 2.2, 0, 3.6), 30, 6.4, 9),
        (N, (X + 2.9, -2.35, 2.62), (X + 2.95, 0, 2.60), 34, 2.4, 9),
    ], smooth=6, seed=1)


def board(X, f0, N):
    """a big advertising board: SO RARE* and, very small, *not really"""
    dk = mat6("BrdFrame", (0.10, 0.10, 0.12), 0.4, 0.5)
    pn = mat6("BrdPanel", (0.035, 0.040, 0.075), 0.35, 0.5, coat=0.4)
    for x in (-3.1, 3.1):
        cyl(0.20, 2.2, (X + x, 0.35, 0), dk, n=32, origin="b")
    box((11.0, 0.36, 5.6), (X, 0.2, 5.0), dk, 0.06)
    box((10.5, 0.10, 5.1), (X, 0.0, 5.0), pn, 0.03)
    wh = emit6("BrdWhite", (1.0, 0.98, 0.94), 1.05)
    say("SO RARE", (X + 1.55, -0.07, 4.55), 1.15, wh, depth=0.05)
    say("*", (X + 4.75, -0.07, 4.95), 1.25, emit6("BrdGold", (1.0, 0.74, 0.20), 1.3), depth=0.05)
    say("*not really", (X + 2.95, -0.07, 2.56), 0.11, wh, depth=0.05)
    g = brilliant(1.25, (X - 3.35, -0.95, 5.15))
    track(g, lambda f: dict(rot=(58 + 4 * math.sin(f * 0.05), 0, f * 1.9)))
    fire((X - 3.35, -0.95, 5.15), 15)
    light("AREA", (X - 5.5, -4.0, 8.5), 500, 1.2, (1, 1, 1), (X - 3.35, -0.9, 5.1)).visible_camera = False
    b1, b2 = emit6("BulbA", (1.0, 0.80, 0.42), 5), emit6("BulbB", (1.0, 0.80, 0.42), 1.2)
    P = [(-5.35 + 10.7 * i / 20, 7.66) for i in range(21)] + [(5.35, 7.66 - 5.32 * i / 10) for i in range(1, 11)] + [(5.35 - 10.7 * i / 20, 2.34) for i in range(1, 21)] + [(-5.35, 2.34 + 5.32 * i / 10) for i in range(1, 10)]
    for i, (x, z) in enumerate(P):                                             # running lights
        for m, on in ((b1, 0), (b2, 1)):
            o = sphere(0.085, (X + x, -0.03, z), m, seg=16)
            o.visible_shadow = False
            key(o, "hide_render", [(f0 - 1 + 4 * k, bool(((i + k) % 3 == 0) == bool(on)), "CONSTANT") for k in range((N - f0) // 4 + 2)])
    for x in (-3.8, 0, 3.8):
        tube_ = cyl(0.03, 1.3, (X + x, -0.55, 8.0), dk, (78, 0, 0), n=12)
        box((0.5, 0.22, 0.16), (X + x, -1.15, 8.14), dk, 0.04, (-30, 0, 0))
        q = light("SPOT", (X + x, -1.15, 8.05), 260, 0.1, (1.0, 0.93, 0.80), (X + x, 0, 4.6), 80, 0.8)
        del tube_, q


@scene("d2")
def d2(N):
    import s3
    from p6 import dust, hopseg, path, pebble, perform, stairs
    setup(N)
    bright(sun=(48, 0, -30), energy=2.6)
    very, next_, rules, fewer, first, than = T("Because"), T("And next"), T("The rules"), T("The fewer"), T("First step"), T("Fewer than")
    gravel = T("gravel")
    cut = round(rules - 5)
    X0, H0, X4, H4 = s3.X(0), s3.H[0], s3.X(4), s3.H[4]
    L = [fewer + 9 * i for i in range(5)]
    stairs(N, lit={i: L[i] for i in range(1, 4)} | {0: than - 2})
    # ---- the hero and the stone that stays on the floor
    jump = round(first + 2)
    A, B = (-0.95, -2.35, 0.0), (X0 - 0.35, -1.35, H0)
    P = pr4.hero()
    D = (-0.55, -3.45, 0.0)
    way = path([(0, A), (jump, A), (jump + 15, B, "hop", 1.15)])

    def lk(f):
        if f < very - 8:
            return ((D[0], D[1], 0.1), 0.9) if f < 78 else ((-1.7, -6.5, 1.5), 0.8)
        if f < cut:
            return (X4, 0, H4 + 1), 0.9
        if f < L[4] + 14:
            k = min(4, max(0, (f - L[0] + 6) / 9))
            i = int(k)
            a, b = s3.X(i), s3.X(min(4, i + 1))
            return (a + (b - a) * (k - i), -2, 1.3 + s3.H[i] * 0.8), 0.9
        if f < jump + 17:
            return (X0, -2, 2.6), 0.8
        return (X0 + 0.2, -7.5, 3.0), 0.8
    perform(P, N, [(0, "77_02", 3.0, 1, 6), (cut, "77_02", 6.0, 1, 62), hopseg(jump, 74), (jump + 27, "77_02", 2.0, 1, 4)], way, lk,
            R=[(1, "down"), (18, "low"), (70, "down"), (jump + 34, "down"), (jump + 50, "hips")], L=[(1, "down"), (82, "down"), (96, "hips"), (cut - 20, "hips"), (cut + 1, "down"), (jump + 34, "down"), (jump + 50, "hips")])
    R_ = 0.24
    g = brilliant(R_)
    fire((D[0], D[1], R_), 2.4, False)
    lie = Quaternion((1, 0, 0), math.radians(118))                             # lies on its crown edge like a real loose stone
    q0 = Quaternion((0.3, 0.9, 0.2), 1.9)
    b1, b2, b3, b4 = 11, 25, 34, 40

    def stone(f):
        z0 = R_ * 0.60
        if f < b1:
            u = f / b1
            z = z0 + 2.9 * (1 - u * u)
        elif f < b2:
            u = (f - b1) / (b2 - b1)
            z = z0 + 4 * 0.62 * u * (1 - u)
        elif f < b3:
            u = (f - b2) / (b3 - b2)
            z = z0 + 4 * 0.22 * u * (1 - u)
        elif f < b4:
            u = (f - b3) / (b4 - b3)
            z = z0 + 4 * 0.06 * u * (1 - u)
        else:
            z = z0
        k = ease(min(1, f / b4), "out")                                       # noqa: F405
        return (D[0] - 0.55 * (1 - k), D[1] + 0.5 * (1 - k), z), (Quaternion((0, 0, 1), 0.35 * (1 - k) * 9) @ q0.slerp(lie, k))
    g.rotation_mode = "QUATERNION"
    fs = list(range(0, N + 3))
    x6.curves(g, "location", fs, [stone(f)[0] for f in fs])
    x6.curves(g, "rotation_quaternion", fs, [tuple(stone(f)[1]) for f in fs])
    dust((D[0] - 0.2, D[1] + 0.2, 0), b1, 14, 0.45, 0.16, 3)
    # ---- the same stone next to the secret
    G = Vector((X4 - 1.25, -1.05, H4))
    top = brilliant(0.42, (0, 0, 0))
    fire((G.x, G.y, G.z + 0.3), 4.2, False)
    l0 = round(next_ + 20)
    gr = round(gravel + 3)

    def fall(f):
        u = min(1, max(0, (f - l0 + 11) / 11))
        z = 0.26 + 4.0 * (1 - u * u)
        for a, b, h in ((l0, l0 + 11, 0.30), (l0 + 11, l0 + 17, 0.07)):
            if a <= f < b:
                v = (f - a) / (b - a)
                z = 0.26 + 4 * h * v * (1 - v)
        return dict(loc=(G.x, G.y, G.z + z), rot=(62 + 30 * (1 - u), 8, 20 + 60 * (1 - min(1, max(0, (f - l0 + 11) / 28)))))
    track(top, fall)
    hide(top, l0 - 11, gr)
    for i, (dx, dy, r) in enumerate(((0, 0, 0.26), (0.36, -0.10, 0.11), (-0.30, -0.16, 0.13), (0.10, -0.38, 0.09), (-0.12, 0.30, 0.10), (0.42, 0.22, 0.07), (-0.45, 0.12, 0.06), (0.22, -0.28, 0.05), (-0.18, -0.36, 0.06))):
        o = pebble((G.x, G.y, G.z + r * 0.62), r, 5 + i)
        o.rotation_euler = (0.1 * i, 0.07 * i, i * 2.1)
        if i:
            key(o, "location", [(gr - 1, (G.x, G.y, G.z + 0.2), "QUAD_OUT"), (gr + 4, (G.x + dx * 0.6, G.y + dy * 0.6, G.z + 0.35), "QUAD_IN"), (gr + 9, (G.x + dx, G.y + dy, G.z + r * 0.6))])
        hide(o, gr)
    dust(tuple(G), gr - 1, 20, 0.6, 0.30, 7)
    fly(1, cut, [
        (1, (-1.50, -4.55, 0.22), (-0.70, -3.3, 0.55), 30, 1.35, 5),
        (26, (-1.55, -4.95, 0.30), (-0.62, -3.3, 0.40), 32, 1.75, 5),
        (62, (-2.3, -6.6, 1.05), (-0.60, -2.6, 0.85), 31, 4.0, 5),
        (94, (-2.6, -7.2, 1.5), (-0.35, -2.4, 1.15), 30, 4.9, 6),
        (very + 4, (-2.2, -7.6, 2.2), (1.8, -1.0, 2.6), 28, 7, 8),
        (very + 34, (5.6, -10.5, 7.6), (10.5, 0, 6.6), 27, 12, 9),
        (very + 62, (X4 - 4.2, -10.2, H4 + 1.6), (X4 - 0.8, 0, H4 - 0.4), 29, 10.5, 8),
        (very + 92, (X4 - 2.2, -6.4, H4 + 1.5), (X4, -0.2, H4 + 0.72), 33, 6.4, 6),
        (next_ + 6, (X4 + 0.1, -6.0, H4 + 1.25), (X4 - 0.35, -0.3, H4 + 0.72), 33, 5.8, 6),
        (gravel - 8, (X4 - 0.55, -4.9, H4 + 1.05), (X4 - 0.62, -0.5, H4 + 0.60), 34, 4.2, 5),
        (cut, (X4 - 1.0, -3.7, H4 + 0.75), (X4 - 0.95, -0.8, H4 + 0.40), 36, 2.7, 4.5),
    ], smooth=4.5, shakes=((l0, 0.03, 12),), full=[(1, 16), (very + 2, very + 70), (l0 - 11, l0 + 8), (gr - 2, gr + 8)])
    fly(cut, N + 1, [
        (cut, (4.5, -27.0, 6.2), (9.8, 0, 6.4), 27, 27, 11),
        (L[0], (5.8, -25.6, 6.6), (10.0, 0, 6.7), 27, 26, 11),
        (L[4] + 4, (8.0, -24.0, 7.4), (10.6, 0, 7.3), 27, 25, 11),
        (first - 8, (1.9, -14.0, 3.9), (2.0, -1, 2.5), 28, 12.6, 9),
        (first + 18, (0.3, -8.9, 2.9), (1.95, -1, 2.0), 29, 7.8, 7),
        (than + 6, (0.9, -7.7, 2.45), (2.0, -1.4, 1.92), 30, 6.1, 6),
        (N, (1.4, -7.3, 2.40), (2.0, -1.4, 1.80), 30, 5.7, 6),
    ], smooth=5, seed=2, shakes=((jump + 15, 0.05, 12),), full=[(L[4] + 8, jump + 18)])
    dust((B[0], B[1], B[2]), jump + 14, 18, 0.7, 0.20, 4)
