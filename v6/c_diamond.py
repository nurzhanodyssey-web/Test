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
    o = number("100,000,000", (0, -3.3, 0), 0.92)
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
