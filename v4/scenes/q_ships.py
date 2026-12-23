"""Violet Jessop and the three sisters."""
from lad4 import *
from lad4 import _mat

VIO = dict(top=(0.09, 0.10, 0.14), skirt=(0.09, 0.10, 0.14), hair=(0.28, 0.14, 0.07), hairdo="bun", z1=0.30, stock=(0.05, 0.05, 0.07), look=dict(cheeks=0.4, nose=-0.6))


def violet(hat="maid", **k):
    return lady("Violet", **dict(dict(VIO, hat=hat), **k))


def ocean(N, sky=((0.36, 0.58, 0.86), (0.86, 0.92, 0.97)), amb=0.9, sun=(54, 0, -46), e=3.0, suncol=(1.0, 0.94, 0.84), col=(0.05, 0.22, 0.32), deep=(0.02, 0.10, 0.18), scale=0.32, clouds=True):
    reset(N)
    world(sky[0], sky[1], amb, (0.74, 0.84, 1.0))
    s = light("SUN", (0, 0, 20), e, 1.2, suncol)
    s.rotation_euler = tuple(math.radians(a) for a in sun)
    sea(col, deep, 900, scale)
    if clouds:
        puffs(16, (-260, 260, 170, 330), 42, 30, (1.0, 0.99, 0.98), 7)
    S["look_vig"], S["look_bloom"] = 0.34, 0.25


def jp_lad(N):
    """five steps, five narrow escapes; Violet's step is next"""
    f1, f2 = fr("violet"), fr("career")
    lad4(N, "ship", grow={"ship": f1 - 30})
    x0, z0 = X4["ship"], H4["ship"]
    P = violet()
    P.mocap("77_02", 1, N + 2, start=6.0, face=8, at=(x0 + 0.62, -0.78), z=z0, look=lambda f: ((x0 + 1.0, -5.0, z0 + 1.6), 0.7),
            ik={"R": lambda f: ((x0 + 0.20 + 0.09 * math.sin(f * 0.5), -1.02, z0 + 1.62), S2(f, f1 + 2, f1 + 14) * (1 - S2(f, f2 + 6, f2 + 18)), (0.12 * math.sin(f * 0.5), -0.1, 1.0), (0.1, -1.0, 0.1))})
    P.curl(0.1, "R")
    showP(P, f1 - 14)
    track("vio", (x0 + 0.62, -0.78, z0 + 1.95))
    cam([(1, (3.5, -20.0, 5.2), (9.0, 0, 2.6)), (f1 - 22, (13.5, -14.5, 6.0), (17.5, 0, 4.4)), (f1 + 16, (x0 + 0.1, -6.4, z0 + 1.7), (x0 + 0.2, 0, z0 + 1.0)), (N, (x0 + 0.7, -5.2, z0 + 1.6), (x0 + 0.28, 0, z0 + 1.08))], 32, "s")


def jp_oly(N):
    """1911: the Olympic meets a warship"""
    ocean(N)
    hit = fr("crashed") + 8
    e = empty((0, 0, 0), "Oly")
    liner((0, 0, 0), 90, 1.0, e, "olympic", "OLYMPIC")
    ws = empty((0, 0, 0), "Wk", e)
    ws.rotation_euler.z = math.radians(90)
    wake(ws, 27, 2.8, 30, 2)
    v = 0.050
    slow = lambda f: v * (f if f < hit else hit + 10 * (1 - math.exp(-(f - hit) / 10)))  # noqa: E731
    rock = lambda f: 0.030 * math.exp(-max(0, f - hit) / 16) * math.sin((f - hit) * 0.5) * (f > hit)  # noqa: E731
    anim(e, "location", lambda f: (-2.6 + slow(f), 0, 0.03 * math.sin(f * 0.07)), 1, None)
    anim(e, "rotation_euler", lambda f: (rock(f), 0, 0), 1, None)
    w = empty((0, 0, 0), "War")
    cruiser((0, 0, 0), 0, 1.0, w)
    a0 = math.radians(196)
    d = lambda f: max(0.0, (hit - f)) * 0.052  # noqa: E731
    P0 = (-8.0, -7.15)
    dr = (-math.sin(a0) * -1, 0)  # noqa: F841
    ux, uy = math.sin(a0), -math.cos(a0)                                    # way the bow points (bow = -y turned by a0)
    anim(w, "location", lambda f: (P0[0] - ux * d(f) + v * (min(f, hit) - hit) * 0 + (slow(f) - slow(hit)) * 0.9 - ux * 0.25 * S2(f, hit + 6, hit + 40), P0[1] - uy * d(f) - uy * 0.25 * S2(f, hit + 6, hit + 40), 0.03 * math.sin(f * 0.09 + 1)), 1, None)
    anim(w, "rotation_euler", lambda f: (0, 0.02 * math.exp(-max(0, f - hit) / 12) * math.sin((f - hit) * 0.6) * (f > hit), a0 + 0.10 * S2(f, hit, hit + 40)), 1, None)
    wk = empty((0, 0, 0), "Wk2", w)
    wake(wk, 12, 1.9, 16, 5)
    burst((-8.1, -1.6, 0.8), hit, 26, 1.7, 0.32, 34, (0.96, 0.98, 1.0), 3, 0.9, alpha=0.8)
    burst((-8.1, -1.5, 0.7), hit, 14, 1.0, 0.22, 26, (0.34, 0.33, 0.33), 5, 0.6, alpha=0.7)
    S["funnels"] = [(e, (-4.7 + 3.2 * k, 0, 0)) for k in range(4)]
    for k in range(3):
        x = 4.7 - 3.2 * k
        plume((0, 0, 0), (-1.3, 0.2, 0.9), 0.30, 0.55, 70, -60, None, (0.42, 0.41, 0.42), 2.6, 11 + k, 0.10, 0.55, src=lambda b, x=x: (-2.6 + slow(max(1, b)) + x - 0.35 + (0 if b > 0 else 0), 0, 4.75))
    track("oly", e, (3.0, 0, 5.0))
    track("war", w, (0, 0, 3.6))
    cam([(1, (10.0, -23.0, 4.6), (0.8, 0, 1.9)), (int(hit * 0.62), (1.0, -23.0, 5.6), (-2.6, -1, 1.7)), (N, (-13.5, -17.5, 5.0), (-7.0, -2.2, 1.2))], 32, "s")
    shake(hit, 18, 0.10)


def dusk(N):
    ocean(N, ((0.10, 0.14, 0.34), (0.96, 0.62, 0.40)), 0.62, (72, 0, 118), 2.6, (1.0, 0.70, 0.46), (0.05, 0.13, 0.24), (0.02, 0.05, 0.12), 0.30, False)
    rnd = random.Random(3)
    puffs(18, (-280, 280, 190, 340), 40, 26, (0.98, 0.74, 0.62), 9, alpha=0.85)


def jp_tit(N):
    """sunset, brand new ship; the name comes at the very end"""
    dusk(N)
    f2 = fr("titanic")
    e = empty((0, 0, 0), "Tit")
    liner((0, 0, 0), 62, 1.0, e, "olympic", "TITANIC", lights=1.0)
    wk = empty((0, 0, 0), "Wk", e)
    wk.rotation_euler.z = math.radians(62)
    wake(wk, 27, 2.8, 30, 2)
    ux, uy = math.sin(math.radians(62)), -math.cos(math.radians(62))
    v = 0.030
    anim(e, "location", lambda f: (ux * v * f, uy * v * f, 0.03 * math.sin(f * 0.06)), 1, None)
    for k in range(3):
        y = -4.7 + 3.2 * k
        plume((0, 0, 0), (-1.0, 0.7, 0.8), 0.24, 0.55, 80, -70, None, (0.52, 0.42, 0.44), 2.6, 11 + k, 0.10, 0.55, src=lambda b, y=y: (ux * (v * max(1, b) - y - 0.35), uy * (v * max(1, b) - y - 0.35), 4.75))
    bow = lambda f: (ux * (11.6 + v * f), uy * (11.6 + v * f))  # noqa: E731
    bx, by = bow(N)
    track("bow", e, (ux * 10.8 - 0.4, uy * 10.8 - 1.2, 1.0))
    cam([(1, (-17.0, -23.0, 7.5), (-1.0, 0, 1.6)), (int(N * 0.45), (5.0, -25.0, 4.6), (1.5, -0.5, 1.7)), (f2 - 22, (17.5, -17.5, 2.4), (5.5, -2.0, 1.9)), (N, (bx + 0.6, by - 7.0, 1.30), (bx - 1.2, by + 0.6, 1.25))], 32, "s", drift=0.004)


def night(N, amb=0.30):
    ocean(N, ((0.010, 0.018, 0.055), (0.05, 0.08, 0.16)), amb, (60, 0, -30), 0.35, (0.62, 0.74, 1.0), (0.012, 0.03, 0.06), (0.004, 0.012, 0.03), 0.22, False)
    stars(420, 420, 2, 0.75)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.45, 0.45, 0.7


def jp_ice(N):
    """out of the dark: the iceberg"""
    night(N, 0.34)
    ux, uy = math.sin(math.radians(58)), -math.cos(math.radians(58))
    e = empty((0, 0, 0), "Tit")
    liner((0, 0, 0), 58, 1.0, e, "olympic", "TITANIC", lights=1.0)
    anim(e, "location", lambda f: (ux * 0.07 * f - 6.0, uy * 0.07 * f + 3.0, 0), 1, None)
    iceberg((10.2, -2.6, -0.3), 6.2, 3)
    iceberg((20.5, 9, -0.3), 3.0, 5)
    light("AREA", (4.0, -14.0, 9.0), 1500, 6.0, (0.62, 0.76, 1.0), (9.5, -2.0, 1.0))
    light("AREA", (18.0, 8.0, 9.0), 1300, 6.0, (0.55, 0.70, 1.0), (10, -2, 1.0))
    cam([(1, (12.0, -21.0, 2.2), (5.6, 0, 2.2)), (N, (11.3, -17.6, 2.0), (6.2, 0, 2.2))], 32, "l", drift=0.004)


def jp_baby(N):
    """lifeboat sixteen; an officer hands her a baby"""
    night(N, 0.40)
    f1, f2 = fr("officer"), fr("baby")
    r = rowboat((0, 0, -0.32), 74, 1.0)
    anim(r, "location", lambda f: (0, 0, -0.32 + 0.03 * math.sin(f * 0.10)), 1, None)
    anim(r, "rotation_euler", lambda f: (0.012 * math.sin(f * 0.08), 0.016 * math.sin(f * 0.10 + 1), math.radians(74)), 1, None)
    far = liner((-26, 62, -0.9), 118, 1.6, None, "olympic", lights=1.4)
    far.rotation_euler.x = math.radians(0)
    far.rotation_euler = (math.radians(4), 0, math.radians(118))
    warm = light("POINT", (0.4, -0.4, 2.0), 46, 0.25, (1.0, 0.70, 0.36))
    lantern((-1.35, -0.25, 1.05), 1.3, None, 40)
    light("AREA", (2.0, -5.0, 3.4), 110, 2.2, (0.60, 0.74, 1.0), (0, 0, 1.0))
    P = violet(None, kind="long", top=(0.20, 0.14, 0.12)) if False else violet(None)
    give = lambda f: S2(f, f2 - 16, f2 + 8)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=6.0, face=-52, at=(0.62, -0.05), z=-0.10, look=lambda f: (lerp((-0.7, 0.1, 1.45), (0.22, -0.30, 1.12), give(f)), 0.9),
            ik={"R": lambda f: (lerp((0.30, -0.36, 0.95), (0.28, -0.32, 1.06), give(f)), 0.4 + 0.6 * give(f), (0.4, -0.3, 0.2), (0.2, 0.8, 0.5)), "L": lambda f: (lerp((0.60, -0.42, 0.95), (0.44, -0.36, 1.12), give(f)), 0.4 + 0.6 * give(f), (-0.8, 0.0, 0.15), (0.0, 0.7, 0.6))})
    O = guy("Off", "suit", dict(chin=0.6, jaw=0.4, nose=0.3), top=("jacket", (0.05, 0.07, 0.13)), hair=(0.16, 0.10, 0.06), beard="moustache", skin="light")
    _capofficer(O)
    O.mocap("77_02", 1, N + 2, start=3.0, face=60, at=(-0.62, 0.10), z=-0.06, look=lambda f: ((0.3, -0.2, 1.3), 0.9),
            ik={"R": lambda f: (lerp(lerp((-0.62, -0.30, 1.02), (-0.24, -0.38, 1.12), S2(f, f1 - 6, f2 - 14)), (-0.40, -0.36, 0.90), S2(f, f2 + 6, f2 + 22)), 1.0, (0.9, 0.0, 0.1), (0.0, 0.3, 0.9)), "L": lambda f: (lerp(lerp((-0.30, -0.12, 1.04), (0.02, -0.18, 1.12), S2(f, f1 - 6, f2 - 14)), (-0.34, 0.05, 0.92), S2(f, f2 + 6, f2 + 22)), 1.0, (0.8, -0.4, 0.1), (0.1, -0.2, 0.9))})
    b = empty((0, 0, 0), "Baby")
    cl = cloth_mat("Swad", (0.92, 0.90, 0.84), folds=0.4)
    sphere(0.115, (0, 0, 0), cl, b, 32, 1.9, 0.95, 0.92)
    sphere(0.10, (0.11, 0, 0.012), cl, b, 28, 1.05, 1.0, 1.0)
    sphere(0.066, (0.135, -0.042, 0.022), M("BabyS", (0.90, 0.66, 0.54), 0.6), b, 24, 1.0, 0.95, 1.05)
    for sy in (-0.026, 0.026):
        sphere(0.006, (0.135 + sy, -0.106, 0.034), M("Dark", (0.06, 0.06, 0.07), 0.6), b, 8)
    A, B = (-0.24, -0.34, 1.20), (0.36, -0.36, 1.19)
    anim(b, "location", lambda f: lerp(lerp((-0.52, -0.22, 1.10), A, S2(f, f1 - 6, f2 - 14)), B, S2(f, f2 - 14, f2 + 8)), 1, None)
    anim(b, "rotation_euler", lambda f: (0.1 * math.sin(f * 0.12), -0.18, 0.15 + 0.06 * math.sin(f * 0.14)), 1, None)
    F_ = folk(5, 7, "old") if False else None  # noqa: F841
    track("vio", (0.62, -0.05, 1.70))
    cam([(1, (3.6, -6.0, 1.9), (0.3, 0, 1.0)), (f1, (1.4, -4.5, 1.8), (0.08, 0, 1.12)), (N, (0.35, -3.0, 1.62), (0.02, 0, 1.22))], 32, "s", drift=0.012)


def _capofficer(P):
    """peaked cap of a ship's officer"""
    from cast import V3
    c, _e = P.hc()
    m = cloth_mat("OffCap", (0.05, 0.07, 0.13), folds=0.05)
    P.spin([(0.099, 0.058), (0.101, 0.082), (0.122, 0.112), (0.118, 0.122), (0.06, 0.130), (0.004, 0.131)], "head", [m], c + V3(0, 0.012, 0.004), 56, 1.0, 1.14, name="ocap")
    P.spin([(0.1005, 0.060), (0.1015, 0.079)], "head", [M("OffBand", (0.03, 0.03, 0.03), 0.4)], c + V3(0, 0.012, 0.004), 56, 1.02, 1.16, name="oband")
    P.blobs([(c + V3(0, -0.112, 0.066), (0.072, 0.040, 0.006), 0)], "head", M("Peak", (0.02, 0.02, 0.022), 0.15, 0.5, coat=0.8), "opeak", 20)
    P.blobs([(c + V3(0, -0.112, 0.088), (0.014, 0.008, 0.014), 0)], "head", G(), "obadge", 12)


def jp_brit(N):
    """1916: the white sister and the mine"""
    ocean(N, ((0.22, 0.50, 0.84), (0.84, 0.92, 0.98)), 0.95, (48, 0, -30), 3.2, (1.0, 0.95, 0.86), (0.04, 0.30, 0.42), (0.02, 0.14, 0.26))
    f1 = fr("britannic")
    hit = fr("mine") + 6
    e = empty((0, 0, 0), "Bri")
    r = liner((0, 0, 0), 90, 1.0, e, "britannic", "BRITANNIC")  # noqa: F841
    wk = empty((0, 0, 0), "Wk", e)
    wk.rotation_euler.z = math.radians(90)
    wake(wk, 27, 2.8, 30, 2)
    v = 0.045
    P_ = lambda f: -5.0 + v * (f if f < hit else hit + 12 * (1 - math.exp(-(f - hit) / 12)))  # noqa: E731
    k = lambda f: max(0, f - hit)  # noqa: E731
    anim(e, "location", lambda f: (P_(f), 0, 0.12 * math.exp(-k(f) / 10) * math.sin(k(f) * 0.5)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.03 * math.exp(-k(f) / 14) * math.sin(k(f) * 0.42), 0.030 * S2(f, hit + 2, hit + 26), 0), 1, None)
    for q in range(3):
        x = 4.7 - 3.2 * q
        plume((0, 0, 0), (-1.2, 0.2, 0.9), 0.26, 0.55, 70, -60, None, (0.50, 0.49, 0.50), 2.6, 11 + q, 0.10, 0.5, src=lambda b, x=x: (P_(max(1, b)) + x - 0.35, 0, 4.75))
    mx = P_(hit) + 8.6
    m = empty((mx, -1.75, -0.12), "Mine")                                   # the mine, half under water
    sphere(0.42, (0, 0, 0), M("MineB", (0.10, 0.10, 0.11), 0.55, 0.4), m, 32)
    for a in range(8):
        for b in (0.2, 0.9):
            q = Vector((math.cos(a * 0.785) * math.cos(b), math.sin(a * 0.785) * math.cos(b), math.sin(b)))
            cyl(0.05, 0.14, tuple(q * 0.46), M("MineH", (0.35, 0.10, 0.08), 0.5), tuple(math.degrees(v_) for v_ in q.to_track_quat("Z", "Y").to_euler()), m, 12)
    anim(m, "location", lambda f: (mx, -1.75, -0.10 + 0.05 * math.sin(f * 0.13)), 1, None)
    show(m, None, hit)
    for o in m.children:
        show(o, None, hit)
    burst((mx, -1.7, 0.5), hit, 30, 2.2, 0.55, 44, (0.95, 0.98, 1.0), 3, 2.2, alpha=0.95)
    burst((mx, -1.7, 0.3), hit, 12, 1.0, 0.35, 12, (1.0, 0.66, 0.30), 5, 1.2, alpha=0.95)
    plume((mx, -1.6, 0.8), (-0.6, 0, 1.4), 0.9, 0.55, 40, hit + 4, None, (0.26, 0.26, 0.28), 2.4, 9, 0.5, 0.75)
    L_ = light("POINT", (mx, -3.0, 1.2), 0, 0.5, (1.0, 0.66, 0.32))
    anim(L_.data, "energy", lambda f: 9000 * math.exp(-(f - hit) / 4) if f >= hit else 0)
    track("ship", e, (0, 0, 5.6))
    track("mine", m, (0, 0, 0.7))
    cam([(1, (-12.0, -24.0, 5.0), (-4.2, 0, 1.6)), (f1, (0.0, -24.5, 5.2), (-0.8, 0, 1.6)), (hit - 4, (mx + 2.0, -15.0, 3.2), (mx - 2.6, 0, 1.2)), (N, (mx + 2.4, -14.0, 3.3), (mx - 2.8, 0, 1.4))], 32, "s")
    shake(hit, 20, 0.12)


def jp_prop(N):
    """under the stern: the propellers pull the lifeboat in; she jumps"""
    ocean(N, ((0.26, 0.50, 0.80), (0.82, 0.90, 0.97)), 0.85, (50, 0, 36), 2.8, (1.0, 0.95, 0.86), (0.04, 0.26, 0.36), (0.02, 0.12, 0.22), clouds=False)
    f1, f2, f3, f4 = fr("propellers"), fr("jumped"), fr("hit"), fr("dragged")
    hullm = M("HullW", (0.93, 0.93, 0.92), 0.45, 0.4)
    red = M("HullR", (0.42, 0.07, 0.05), 0.55)
    R_ = []
    for i in range(15):                                                    # overhanging stern coming in from the right
        t = i / 14
        x = 3.6 + 26 * t
        w = 5.2 * min(1.0, 0.10 + 1.05 * t ** 0.55)
        z0 = 7.6 - 7.2 * min(1.0, t * 2.4) ** 0.8
        R_.append([(x, 9 - w, 15.0), (x, 9 - w * 0.94, 9.5), (x, 9 - w * 0.55, z0 + 1.2), (x, 9 - 0.4, z0), (x, 9 + 0.4, z0), (x, 9 + w * 0.55, z0 + 1.2), (x, 9 + w * 0.94, 9.5), (x, 9 + w, 15.0)])
    loft(R_, hullm, name="Stern", sub=1)
    box((0.7, 0.5, 9.0), (5.4, 9.0, 3.2), red, 0.12)                       # rudder
    E = []
    for y in (4.6, 13.4):
        p = propeller((6.2, y, 1.2), 3.7)
        p.rotation_euler.z = math.radians(-90)
        q = empty((0, 0, 0), "P", None)
        E.append(p)
        cyl(0.5, 9.0, (10.9, y, 1.2), red, (0, 90, 0), n=28)
        box((5.0, 0.5, 5.0), (12.5, y + (1.6 if y < 9 else -1.6), 3.4), red, 0.2, (28 if y < 9 else -28, 0, 0))
    for k, p in enumerate(E):
        p.rotation_mode = "ZYX"
        anim(p, "rotation_euler", lambda f, k=k: (0, 0.30 * f * (1 if k else -1) * (1 - 0.0), math.radians(-90)), 1, None)
    for y in (4.6, 13.4):
        plume((5.4, y, 0.5), (-3.2, -0.4, 2.0), 1.6, 0.55, 26, -20, None, (0.96, 0.98, 1.0), 2.0, int(y), 1.1, 0.75)
        plume((4.0, y, 0.1), (-4.5, 0, 0.25), 1.4, 0.9, 34, -30, None, (0.95, 0.98, 1.0), 2.0, int(y) + 3, 0.9, 0.6)
    jump = f2 + 4
    go = lambda f: S2(f, -30, f3 + 26)  # noqa: E731
    bx = lambda f: -6.8 + 7.4 * go(f)  # noqa: E731
    r = rowboat((0, 0, 0), 0, 1.0, None, "", (0.93, 0.92, 0.88))
    anim(r, "location", lambda f: (bx(f), 2.6 + 1.2 * go(f), -0.30 + 0.10 * math.sin(f * 0.17)), 1, None)
    anim(r, "rotation_euler", lambda f: (0.05 * math.sin(f * 0.17), 0.05 * math.sin(f * 0.13 + 1), math.radians(78 + 10 * math.sin(f * 0.04))), 1, None)
    hands = folk(5, 5) if False else None  # noqa: F841
    P = violet(None, fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=2.0, face=-24, at=(0, 0), inplace=True, look=lambda f: ((6.0, 4.0, 1.5), 0.8 * (1 - S2(f, f2 - 6, f2 + 2))),
            ik={"R": lambda f: (lerp((-0.36, -0.30, 1.10), (-0.42, -0.25, 1.95), S2(f, f2 - 6, jump + 2)), S2(f, f1 - 10, f1), (-0.2, -0.2, 0.9), (0.2, -0.9, 0.2)), "L": lambda f: (lerp((0.36, -0.30, 1.10), (0.42, -0.25, 1.95), S2(f, f2 - 6, jump + 2)), S2(f, f1 - 10, f1), (0.2, -0.2, 0.9), (-0.2, -0.9, 0.2))})
    ob = P.ob
    q = empty((0, 0, 0), "PV")
    ob.parent = q
    land = jump + 17
    up = f4 + 4

    def pos(f):
        t = (f - jump) / (land - jump)
        b0 = (bx(min(f, jump)) - 1.4, 2.0 + 1.2 * go(min(f, jump)), 0.32 + 0.10 * math.sin(min(f, jump) * 0.17))
        if t <= 0:
            return b0
        e_ = (b0[0] - 2.2, b0[1] - 2.0, -1.5)
        if t < 1:
            return (b0[0] + (e_[0] - b0[0]) * t, b0[1] + (e_[1] - b0[1]) * t, b0[2] + 1.15 * 4 * t * (1 - t) * 0.8 + (e_[2] - b0[2]) * t * t)
        k = f - land
        dive = -2.6 + 1.32 * S2(f, up - 6, up + 16)
        return (e_[0] - 0.02 * k, e_[1] - 0.012 * k, (e_[2] + (dive - e_[2]) * S2(f, land, land + 7)) + 0.05 * math.sin(f * 0.2) * (f > up))
    anim(q, "location", pos, 1, None)
    anim(q, "rotation_euler", lambda f: (0.25 * S2(f, jump, land) * (1 - S2(f, up - 8, up + 4)), -0.35 * S2(f, jump, land) * (1 - S2(f, up - 8, up + 4)), 0), 1, None)
    ex = pos(land)
    burst((ex[0], ex[1], 0.05), land - 2, 26, 1.3, 0.30, 26, (0.95, 0.98, 1.0), 3, 1.6, alpha=0.9)
    burst((pos(up)[0], pos(up)[1], 0.02), up, 14, 0.8, 0.20, 24, (0.95, 0.98, 1.0), 6, 0.8, alpha=0.8)
    # the rescuing boat with an oar reaching out
    r2 = rowboat((0, 0, 0), 0, 1.0, None, "", (0.93, 0.92, 0.88))
    px = pos(N)
    anim(r2, "location", lambda f: (px[0] - 1.6 - 9.0 * (1 - S2(f, f3 - 10, up + 6)), px[1] + 1.55, -0.30 + 0.06 * math.sin(f * 0.15)), 1, None)
    r2.rotation_euler.z = math.radians(90)
    D = guy("Sail", "suit", dict(jaw=0.7, nose=0.4), top=("long", (0.10, 0.14, 0.26)), hair=(0.3, 0.2, 0.1), beard="full")
    D.mocap("77_02", 1, N + 2, start=4.0, face=-8, at=(0, 0), inplace=True, look=lambda f: ((0.0, -1.4, 0.7), 0.8),
            ik={"R": lambda f: ((-0.22, -0.62, 0.95), S2(f, up, up + 12), (0.1, -0.9, -0.2), (0.3, 0.1, -0.9)), "L": lambda f: ((0.22, -0.62, 0.95), S2(f, up, up + 12), (-0.1, -0.9, -0.2), (-0.3, 0.1, -0.9))})
    qe = empty((0, 0, 0), "DV")
    D.ob.parent = qe
    anim(qe, "location", lambda f: (px[0] - 0.02 - 9.0 * (1 - S2(f, f3 - 10, up + 6)), px[1] + 0.98, 0.05 - 0.12 * S2(f, up, up + 12)), 1, None)
    anim(qe, "rotation_euler", lambda f: (0.32 * S2(f, up, up + 12), 0, 0), 1, None)
    cam([(1, (-7.5, -11.5, 4.2), (0.5, 4.0, 2.4)), (f1, (-5.0, -10.0, 3.3), (1.6, 4.0, 2.4)), (land, (-5.6, -7.6, 2.4), (-1.6, 2.4, 1.0)), (N, (px[0] + 0.9, px[1] - 4.6, 1.7), (px[0] + 0.05, px[1], 0.75))], 30, "s", drift=0.006)


def jp_three(N):
    """three ships on three blocks, three crosses, and she reports for work again"""
    ladder(N)
    f1, f2 = fr("three", 1), fr("then")
    K = [("olympic", -3.4), ("olympic", 0.0), ("britannic", 3.4)]
    for q, (k, x) in enumerate(K):
        b, t = column(x, 0.9, 1.2, 2.9, 1.5, None, 2 + 5 * q, dur=18)
        liner((0, 0, 0.12), 90, 0.098, t, k, boats=False)
        track(f"s{q}", (x, 1.2, 1.75))
    P = violet()
    P.mocap("104_19", 1, N + 2, start=0.5, face=90, at=(-4.6, -1.15), speed=0.95, look=lambda f: ((3.0, -2.0, 1.6), 0.4))
    x, y, z = P.ob.location
    sp = 0
    e = empty((0, 0, 0), "Go")
    P.ob.parent = e
    anim(e, "location", lambda f: (-40 if f < f2 - 24 else -1.10 * (f2 - 10) / 24 * 1.0 + 1.6, 0, 0), 1, None)
    s = empty((0, 0, 0), "Suit")
    box((0.42, 0.15, 0.30), (0, 0, -0.19), M("Case4", (0.42, 0.22, 0.10), 0.5), 0.02, parent=s)
    tube([(-0.07, 0, -0.04), (-0.06, 0, 0.0), (0.06, 0, 0.0), (0.07, 0, -0.04)], 0.010, M("Dark", (0.06, 0.06, 0.07), 0.6), s, 8)
    P.grip(s, "R", (0.030, 0.085, 0.0), (0, 0, 0))
    P.curl(0.85, "R")
    s.matrix_parent_inverse = s.matrix_parent_inverse
    cam([(1, (-0.5, -9.6, 2.4), (0, 0, 1.25)), (f2 - 10, (0.0, -8.8, 2.3), (0, 0, 1.25)), (N, (0.5, -8.0, 2.1), (0.25, 0, 1.15))], 32, "s")


def jp_train(N):
    """she steps aboard; everybody else gets off - and there is a train"""
    reset(N)
    world((0.36, 0.58, 0.86), (0.88, 0.93, 0.97), 0.9, (0.78, 0.86, 1.0))
    s = light("SUN", (0, 0, 20), 2.8, 1.5, (1.0, 0.94, 0.84))
    s.rotation_euler = (math.radians(50), 0, math.radians(-40))
    f1, f2 = fr("woman"), fr("take")
    box((60, 26, 0.3), (0, -6, -0.15), _mat("Quay", lambda: noise_mat("Quay", (0.46, 0.44, 0.42), (0.62, 0.60, 0.57), 2, 0.9, 0.15, 0.5, 20, dist=0.02)), 0)
    m = sea((0.05, 0.24, 0.34), (0.02, 0.10, 0.18), 300, 0.5, 0.8, 0.1, (0, 157.2, -1.6))  # noqa: F841
    # the side of a liner as a wall behind, gangway up to a door
    bk, wh = M("HullB", (0.035, 0.035, 0.04), 0.4, 0.45, coat=0.3), M("SupW", (0.94, 0.93, 0.90), 0.5, 0.35)
    box((60, 1.0, 9.0), (0, 9.6, 3.4), bk, 0)
    box((60, 1.1, 2.6), (0, 9.6, 9.2), wh, 0)
    box((60, 1.04, 0.10), (0, 9.58, 7.9), M("Funnel", (0.80, 0.56, 0.27), 0.45, 0.4, coat=0.2), 0)
    V, F = [], []
    for row, zz in enumerate((2.2, 4.0, 5.8)):
        for i in range(44):
            a = len(V)
            for q in range(14):
                V.append((-26 + 1.2 * i + 0.20 * math.cos(q * math.pi / 7), 9.08, zz + 0.20 * math.sin(q * math.pi / 7)))
            F.append(tuple(range(a, a + 14)))
    mesh("Ports", V, F, EM("WinLit2", (1.0, 0.82, 0.50), 1.0), smooth=False)
    box((1.3, 0.1, 2.2), (-3.4, 9.07, 3.3), M("DoorD", (0.02, 0.02, 0.02), 0.8), 0)
    w = wood("Gang", (0.42, 0.28, 0.16), (0.58, 0.42, 0.27))
    g = empty((-3.4, 5.5, 1.1), "Gang")
    g.rotation_euler.x = math.atan2(2.2, 7.0)
    box((1.4, 7.6, 0.08), (0, 0, 0), w, 0.01, parent=g)
    for sx in (-1, 1):
        box((0.06, 7.6, 0.06), (sx * 0.68, 0, 0.95), w, 0.01, parent=g)
        for k in range(6):
            box((0.05, 0.05, 0.95), (sx * 0.68, -3.6 + 1.44 * k, 0.48), w, 0.0, parent=g)
    # people with suitcases: they walk in, see her, turn on their heel
    P = violet()
    P.mocap("104_19", 1, N + 2, start=0.4, face=168, at=(-3.0, 1.2), speed=0.62, look=lambda f: ((-3.4, 9, 3.0), 0.3))
    case(P)
    from q_roy import turnaway  # noqa: F401
    C = [("suit", (0.30, 0.20, 0.12), (0.24, 0.14, 0.08), None), ("suit", (0.20, 0.26, 0.38), (0.10, 0.08, 0.07), "moustache"), ("suit", (0.32, 0.34, 0.32), (0.46, 0.44, 0.42), "full")]
    for k, (o_, c_, h_, b_) in enumerate(C):
        Q = guy(f"Pas{k}", o_, dict(nose=0.3 * k, cheeks=0.5 - 0.4 * k, jaw=0.3 * k), top=("jacket", c_), hair=h_, beard=b_)
        # walking away from the ship towards the lens and the station on the right
        Q.mocap("104_19", 1, N + 2, start=0.2 + 0.5 * k, face=(34, 52, 20)[k], at=((-1.6, 0.3, -0.6)[k], (3.0, 4.1, 5.0)[k]), speed=1.12 + 0.05 * k, look=lambda f, k=k: ((-3.0, 2.0 + 0.05 * f, 1.6), 0.9 * (1 - S2(f, 26 + 8 * k, 40 + 8 * k))))
        case(Q)
    t = train((9.0, -0.8, 0.0), 0, 0.62, None, 2, 0.0, N, 0)
    anim(t, "location", lambda f: (6.7, 1.6 + 9.0 * (1 - S2(f, -18, f2 + 6)), 0.0), 1, None)
    plume((6.7, -0.4, 2.2), (0.4, 1.6, 1.8), 0.7, 0.42, 34, -20, None, (0.95, 0.96, 0.97), 2.6, 9, 0.35, 0.8, src=lambda b: (6.7, 1.6 + 9.0 * (1 - S2(b, -18, f2 + 6)) - 2.05, 2.25))
    rails(-6, 26, 6.7, 0.0, 0.94)
    track("train", (6.7, 0.0, 3.3))
    cam([(1, (-1.2, -7.2, 1.9), (-1.7, 3.0, 1.75)), (f2 - 6, (0.2, -7.0, 1.9), (0.9, 3.0, 1.7)), (N, (1.0, -6.8, 1.9), (2.6, 3.0, 1.65))], 28, "s")


def case(P, col=(0.42, 0.22, 0.10)):
    s = empty((0, 0, 0), "Suitc")
    box((0.15, 0.42, 0.30), (0, 0, -0.19), M("Case4", col, 0.5), 0.02, parent=s)
    tube([(0, -0.07, -0.04), (0, -0.06, 0.0), (0, 0.06, 0.0), (0, 0.07, -0.04)], 0.010, M("Dark", (0.06, 0.06, 0.07), 0.6), s, 8)
    P.grip(s, "R", (0.030, 0.085, 0.0), (90, 0, 0))
    P.curl(0.85, "R")
    return s


SCENES = {k: globals()[k] for k in ("jp_lad", "jp_oly", "jp_tit", "jp_ice", "jp_baby", "jp_brit", "jp_prop", "jp_three", "jp_train")}
