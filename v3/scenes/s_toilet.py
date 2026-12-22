"""The golden toilet of Blenheim Palace."""
from lad import *
from pr2 import _mat
from s_hook import _studio
from s_small import TX


def spray(loc, f0=1, k=1.0, start=1, floor=None, foam=True):
    """fountain from a broken pipe (simulated sprite sequence) plus foam on the floor. start = first sequence frame"""
    fl = floor or (lambda f: 0.0)
    N = S["N"]
    p = (loc[0], loc[1] - 0.62 * k, loc[2] + 0.70 * k + 0.24 * k)     # a bit in front, so the landing drops are not cut by the floor
    o = seq_card("fount", 3.6 * k, 2.1 * k, p, f0 - start + 1, (0.92, 0.96, 1.0), 0.95)
    if f0 > 1:
        show(o, f0)
    if floor:
        anim(o, "location", lambda f: (p[0], p[1], p[2] + fl(f)))
    rnd = random.Random(3)
    for q in range(int((N - f0) / 3.0) if foam else 0):
        b = f0 + 8 * (f0 > 1) + q * 3.0
        a = rnd.uniform(0, 6.283)
        r0 = rnd.uniform(0.15, 0.75) * k
        o = card(0.9 * k, 0.9 * k, _foam(), (0, 0, 0), (0, 0, rnd.uniform(0, 360)), None, "Foam")
        i0, i1 = max(1, int(b)), min(N + 2, int(b + 30))
        if i1 <= i0:
            continue
        anim(o, "location", lambda f: (loc[0] + math.cos(a) * (r0 + 0.02 * (f - b)), loc[1] + math.sin(a) * (r0 + 0.02 * (f - b)), fl(f) + 0.006 + 0.0012 * (q % 9)), i0, i1)
        anim(o, "scale", lambda f: (0.4 + 1.5 * (f - b) / 30,) * 3, i0, i1)
        anim(o, "color", lambda f: (0.8, 0.86, 0.9, 0.55 * (1 - (f - b) / 30) * min(1, (f - b) / 4 + 0.1)), i0, i1)
        o.visible_shadow = False
        show(o, i0 if i0 > 1 else None, i1 if i1 < N else None)


def _foam():
    return _mat("FoamM", lambda: sprite("foam.png", 0.01, 0.01, (0, 0, -50)).data.materials[0])


def t_ladder(N):
    lad(N, "choc", ["choc", "toilet", "boxes"])
    x = X["toilet"]
    dim([(14, 1), (44, 0.0)], (x, 0, 0.6), 7.5, 3600, 24, (0.2, -2.4))
    for k, (p, f0) in enumerate((((x - 0.3, -0.75, 1.42), 60), ((x + 0.12, -0.98, 0.80), 92), ((x - 0.05, -0.8, 0.62), 118), ((x - 0.3, -0.75, 1.42), 134))):
        sparkle(p, 0.40, f0, 16)
    S["look_bloom"], S["look_bloom_th"] = 0.3, 0.8
    cam([(1, (x + 1.6, -7.4, 1.9), (x + 0.2, 0, 0.9)), (46, (x + 0.7, -5.4, 1.55), (x, 0, 0.75)), (N, (x - 1.5, -3.6, 1.35), (x, 0, 0.72))], 36, "s")


def palace(N, warm=1.0, night=False, hole=False, plq=True):
    """small oak-panelled room with a chequered floor"""
    reset(N)
    world((0.10, 0.08, 0.06), (0.10, 0.08, 0.06), 0.10 if not night else 0.05, (1.0, 0.86, 0.68), 1.0)
    fl = checker("PalF", (0.86, 0.83, 0.76), (0.16, 0.13, 0.12), 0.55, 0.14)
    if hole:
        for (sx, sy, x, y) in ((7, 4.2, 0, 2.5), (7, 3.6, 0, -2.2), (3.05, 0.8, -1.975, 0.0), (3.05, 0.8, 1.975, 0.0)):
            o = box((sx, sy, 0.2), (x, y, -0.1), fl, 0)
        m = _mat("SoilB", lambda: noise_mat("SoilB", (0.16, 0.11, 0.07), (0.30, 0.22, 0.15), 6, 0.95, 0.1, 0.8, 16, dist=0.05))
        box((1.2, 1.2, 0.1), (0, 0, -0.55), m, 0)
        rnd = random.Random(2)
        for k in range(26):
            a = 2 * math.pi * k / 26
            c = (0.47 + rnd.uniform(-0.05, 0.10))
            o = box((rnd.uniform(0.08, 0.2), rnd.uniform(0.06, 0.14), rnd.uniform(0.02, 0.07)), (c * math.cos(a), c * math.sin(a), rnd.uniform(0.0, 0.04)), fl, 0.006, (rnd.uniform(-20, 20), rnd.uniform(-20, 20), rnd.uniform(0, 180)))
        cu = _mat("Copper", lambda: flat_mat("Copper", (0.80, 0.45, 0.28), 0.3, 0.5, metal=1.0))
        tube([(0, 0.05, -0.55), (0, 0.05, -0.15), (0.03, 0.02, 0.02)], 0.045, cu, None, 14)
        tube([(0.18, 0.1, -0.55), (0.18, 0.1, -0.02)], 0.022, cu, None, 12)
    else:
        box((7, 8, 0.2), (0, 0.4, -0.1), fl, 0)
    panel_wall(7.0, 3.6, (0, 4.4, 0), 0, n=5)
    panel_wall(8.0, 3.6, (-3.5, 0.4, 0), 90, n=6)
    panel_wall(8.0, 3.6, (3.5, 0.4, 0), -90, n=6, skip=(2, 3) if not night else ())
    box((7.4, 8.4, 0.1), (0, 0.4, 3.7), M("Ceil", (0.86, 0.82, 0.74), 0.9), 0)
    if not night:   # tall window on the right
        w = root((3.5, 0.4, 0), -90)
        fr = M("FrW", (0.93, 0.92, 0.88), 0.5)
        box((2.66, 0.1, 0.8), (0, 0.05, 0.4), wood("Oak", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 0.35, 0.35), 0, parent=w)
        box((2.66, 0.04, 2.8), (0, 0.10, 2.2), EM("WinSky", (0.93, 0.96, 1.0), 3.2), 0, parent=w)
        for q in range(5):
            box((0.05, 0.06, 2.8), (-1.33 + 2.66 * q / 4, 0.05, 2.2), fr, 0.005, parent=w)
        for q in range(4):
            box((2.66, 0.06, 0.05), (0, 0.05, 0.85 + 0.9 * q), fr, 0.005, parent=w)
        light("AREA", (3.2, 0.4, 2.2), 330 * warm, 2.4, (0.95, 0.97, 1.0), (0, 0.2, 0.5), size_y=2.6)
    if plq:
        card(0.72, 0.45, img_mat("PlaqueT", TX + "plaque.png", 0.35, 0.5), (-1.42, 4.32, 1.62))
        box((0.78, 0.03, 0.51), (-1.42, 4.345, 1.62), G(), 0.01)
    c = chandelier((0, 1.6, 2.75), 1.0)
    light("POINT", (0, 1.6, 2.85), 210 * warm, 0.35, (1.0, 0.74, 0.42))
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.5, 0.25, 0.85


def t_room(N):
    palace(N)
    t = toilet((0, 0.9, 0), 0, 1.0)
    light("SPOT", (0.3, -1.2, 3.4), 260, 0.2, (1, 0.95, 0.85), (0, 0.9, 0.4), 34, 0.7)
    track("toilet", (0, 0.9, 1.0))
    track("plq", (-1.42, 4.3, 1.62))
    sparkle((0.1, 0.45, 0.80), 0.22, 26, 16)
    sparkle((-0.12, 0.6, 0.45), 0.18, 70, 16)
    cam([(1, (0.9, -3.0, 1.75), (-0.10, 1.4, 0.98)), (N, (0.15, -1.75, 1.35), (-0.05, 1.2, 0.80))], 27, "s")


def t_queue(N):
    reset(N)
    world((0.10, 0.08, 0.06), (0.10, 0.08, 0.06), 0.16, (1.0, 0.88, 0.72), 1.0)
    box((14, 6, 0.2), (0, 0.4, -0.1), checker("PalF", (0.86, 0.83, 0.76), (0.16, 0.13, 0.12), 0.55, 0.14), 0)
    panel_wall(6.4, 3.6, (-3.9, 2.0, 0), 0, n=5)
    panel_wall(4.8, 3.6, (4.1, 2.0, 0), 0, n=4)
    box((1.0, 0.1, 0.6), (0.5, 2.05, 3.3), wood("Oak", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 0.35, 0.35), 0)
    box((2.6, 0.2, 0.7), (0.5, 2.15, 3.25), wood("Oak", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 0.35, 0.35), 0)
    d = palace_door((0.5, 1.98, 0), 0, 1.5, 2.7)
    box((14, 6, 0.1), (0, 0.4, 3.75), M("Ceil", (0.86, 0.82, 0.74), 0.9), 0)
    # gold light behind the door as it opens
    op = lambda f: ease((f - 50) / 22, "s")  # noqa: E731
    lf = bpy.data.objects[d["l"]]
    anim(lf, "rotation_euler", lambda f: (0, 0, math.radians(72) * op(f)))
    box((3, 0.1, 3), (0.5, 4.6, 1.5), M("RoomB", (0.55, 0.40, 0.22), 0.8), 0)
    box((3, 3, 0.1), (0.5, 3.4, -0.06), checker("PalF"), 0)
    toilet((0.12, 3.35, 0), 12, 1.0)
    light("POINT", (0.2, 2.8, 2.3), 240, 0.3, (1.0, 0.78, 0.42))
    card(0.62, 0.37, img_mat("SignWC", TX + "sign_wc.png", 0.4, 0.4), (1.78, 1.93, 1.62))
    light("AREA", (-1.5, -3.2, 3.3), 330, 3.0, (1.0, 0.90, 0.76), (0, 1.0, 1.0))
    light("AREA", (3.4, -1.0, 3.4), 130, 2.0, (1.0, 0.86, 0.68), (0.5, 1.0, 1.0))
    A = Person("V1", "tourist", hair="blond", fingers=0.3)
    A.mocap("40_10", 1, N + 2, start=1.5, face=150, at=(0.35, 0.75), look=lambda f: ((0.4, 3, 1.4), 0.7))
    B = Person("Man", "tshirt", fingers=0.3)
    B.mocap("40_11", 1, N + 2, start=1.0, face=100, at=(-0.95, 0.72), look=lambda f: ((0.6, 1.4, 1.6), 0.7))
    C = Person("V3", "cardigan", hair="grey", glasses=True, belly=0.6, fingers=0.3)
    C.mocap("77_02", 1, N + 2, start=8.0, face=84, at=(-2.10, 0.72), look=lambda f: ((0.6, 1.0, 1.6), 0.6))
    D = Person("V4", "hoodie", skin="brown", hair="black", fingers=0.3, hood=None) if False else Person("V4", "gardener", skin="brown", hair="black", fingers=0.3, hat=None, top=("short", (0.16, 0.34, 0.62)))
    D.mocap("18_08", 1, N + 2, start=9.0, face=90, at=(-3.25, 0.75))
    for q in range(5):
        x = -3.9 + q * 1.15
        lathe([(0.15, 0), (0.15, 0.03), (0.03, 0.05), (0.022, 0.95), (0.045, 0.98), (0.001, 1.02)], (x, 0.05, 0), G(), (0, 0, 0), None, 24)
        if q < 4:
            tube([(x, 0.05, 0.88), (x + 0.29, 0.05, 0.74), (x + 0.575, 0.05, 0.69), (x + 0.86, 0.05, 0.74), (x + 1.15, 0.05, 0.88)], 0.028, M("Rope", (0.55, 0.05, 0.08), 0.8), None, 10)
    track("door", (0.5, 1.9, 2.95))
    S["look_vig"] = 0.5
    cam([(1, (-1.6, -4.2, 1.75), (-0.9, 1.2, 1.35)), (N, (0.1, -3.2, 1.65), (-0.05, 1.4, 1.38))], 28, "s")


def _night(N, amb=0.10, moon=0.55, col=(0.42, 0.55, 0.85), ground=True, sky=((0.03, 0.05, 0.11), (0.09, 0.13, 0.22))):
    sc = reset(N)
    world(sky[0], sky[1], amb, col, 1.0)
    s = light("SUN", (0, 0, 20), moon, 2.0, (0.62, 0.75, 1.0))
    s.rotation_euler = (math.radians(48), 0, math.radians(35))
    S["sun"], S["sun0"] = s, moon
    S["look_vig"], S["look_bloom"], S["look_bloom_th"], S["look_exp"] = 0.55, 0.5, 0.8, 1.15
    return sc


def gravel(size=80, name="Gravel", a=(0.30, 0.27, 0.23), b=(0.44, 0.40, 0.34), z=0.0):
    box((size, size, 0.1), (0, 0, z - 0.05), _mat(name, lambda: noise_mat(name, a, b, 5, 0.95, 0.1, 0.6, 60, dist=0.01)), 0)


def t_crash(N):
    _night(N)
    gravel()
    for sx in (-1, 1):
        box((12, 0.6, 2.4), (sx * 9.2, 0, 1.2), stone("WallP", (0.46, 0.42, 0.34), (0.60, 0.55, 0.45)), 0.02)
        box((12, 0.8, 0.15), (sx * 9.2, 0, 2.45), stone("WallP", (0.46, 0.42, 0.34), (0.60, 0.55, 0.45)), 0.02)
    g = iron_gate((0, 0, 0), 0, 4.6, 2.9)
    hit = 38
    yc = lambda f: 2.35 + (hit - f) * 0.55 if f < hit else 2.35 - (f - hit) * 0.30  # noqa: E731
    c = car((0.15, 0, 0), 0, 1.0, (0.10, 0.12, 0.16))
    anim(c, "location", lambda f: (0.15 + 0.02 * max(0, f - hit), yc(f), 0.05 * math.exp(-max(0, f - hit) / 5) * abs(math.sin((f - hit) * 1.1)) * (f >= hit)))
    anim(c, "rotation_euler", lambda f: (math.radians(1.6) * math.exp(-max(0, f - hit) / 6) * math.sin((f - hit) * 0.9) * (f >= hit), 0, math.radians(0.10 * max(0, f - hit))))
    spin_wheels(c, lambda f: yc(f))
    c2 = car((0, 0, 0), 0, 1.0, (0.50, 0.07, 0.07))
    anim(c2, "location", lambda f: (1.0 - 0.3 * ease((f - 40) / 40), yc(f) + 8.4, 0))
    for (o, x0) in ((c, 0.58), (c, -0.58), (c2, 0.58), (c2, -0.58)):
        L_ = light("SPOT", (x0, -2.3, 0.7), 1500, 0.06, (1.0, 0.93, 0.78), None, 58, 0.6)
        L_.parent = o
        L_.rotation_euler = (math.radians(86), 0, math.radians(180))
    rnd = random.Random(1)
    for side, k in (("l", -1), ("r", 1)):
        L = bpy.data.objects[g[side]]
        x0 = L.location.x
        av = k * 132

        def loc(f, x0=x0, k=k):
            t = max(0, (f - hit) / 24)
            return (x0 + k * 0.35 * t, -2.6 * min(t, 0.75) * (1 if k > 0 else 1.25), max(0.06, 0.0 + 1.6 * t - 4.9 * t * t) if t > 0 else 0.0)

        def rot(f, av=av, k=k):
            t = max(0, (f - hit) / 24)
            q = 1 - math.exp(-t * 4.2)
            return (math.radians(-78 * ease((t - 0.10) / 0.55, "in") if t > 0.1 else 0), math.radians(k * 8 * q), math.radians(av * q * 0.55))
        anim(L, "location", loc)
        anim(L, "rotation_euler", rot)
    ir = M("Iron", (0.05, 0.05, 0.055), 0.45, 0.5, 0.6)
    for q in range(16):
        v = Vector((rnd.uniform(-2.6, 2.6), rnd.uniform(-6.5, -2.0), rnd.uniform(1.2, 4.2)))
        p0 = Vector((rnd.uniform(-1.4, 1.4), 0, rnd.uniform(0.6, 2.4)))
        o = cyl(0.02, rnd.uniform(0.25, 0.8), (0, 0, 0), ir, n=8)
        w = [rnd.uniform(-9, 9) for _ in range(3)]
        anim(o, "location", lambda f: tuple(p0 + v * max(0, (f - hit) / 24) - Vector((0, 0, 4.9 * max(0, (f - hit) / 24) ** 2))) if (p0.z + v.z * max(0, (f - hit) / 24) - 4.9 * max(0, (f - hit) / 24) ** 2) > 0.02 else (p0.x + v.x * 0.9, p0.y + v.y * 0.9, 0.02), hit - 1, N + 2)
        anim(o, "rotation_euler", lambda f: tuple(a * max(0, (f - hit) / 24) for a in w), hit - 1, min(N + 2, hit + 26))
        show(o, hit)
    burst((0, 0, 0.7), hit, 34, 3.6, 0.8, 40, (0.42, 0.42, 0.46), 2, 0.6, alpha=0.6)
    for x, y, s in ((-9, 12, 1.0), (-14, 16, 1.2), (10, 13, 1.1), (15, 17, 1.2), (-4.5, 19, 1.2), (6, 20, 1.3), (1, 24, 1.3)):
        pine((x, y, 0), s * 0.95, int(x + 30))
    cam([(1, (-2.7, -6.6, 1.15), (0.2, 0.5, 1.35)), (N, (-2.2, -6.0, 1.0), (0.2, 0.0, 1.05))], 26, "s")
    shake(hit, 22, 0.085)


def t_rip(N):
    palace(N, 0.55, True, True, False)
    light("AREA", (-2.6, -3.0, 3.2), 120, 1.6, (0.55, 0.70, 1.0), (0, 0, 0.8))
    go = 34
    walk = lambda f: -max(0, f - go) * 0.026 * min(1, max(0, f - go) / 10)  # noqa: E731
    e = empty((0, 0, 0), "TR")
    toilet((0, 0, 0), 0, 1.0, None, e)
    lift = lambda f: 0.17 + 0.07 * abs(math.sin(f * 0.55)) * (f < 13) + 0.33 * ease((f - 12) / 9, "back")  # noqa: E731
    bob = lambda f: 0.018 * math.sin((f - go) * 0.52) * min(1, max(0, (f - go) / 6))  # noqa: E731
    tw = lambda f: math.radians(5.0 * math.sin(f * 1.05) * (f < 14) + 1.3 * math.sin(f * 0.27))  # noqa: E731
    anim(e, "location", lambda f: (0.02 * math.sin(f * 1.05) * (f < 14), walk(f) + 0.05, lift(f) + bob(f)))
    anim(e, "rotation_euler", lambda f: (math.radians(-3 * ease((f - 12) / 9, "s")), tw(f), 0))
    for sx, nm, st in ((-1, "T1", 1.0), (1, "T2", 1.55)):
        P = Person(nm, "thief", fingers=0.5, scale=1.0 if sx < 0 else 0.97)
        fr, bk = ("L", "R") if sx > 0 else ("R", "L")      # hand nearer to the camera / to the tank
        z = lambda f: 0.66 + lift(f) + bob(f)  # noqa: E731
        ikf = lambda f, sx=sx: ((sx * 0.235, -0.13, z(f) - 0.33), ease((f - 0) / 1, "s"), (-sx * 0.75, -0.55, -0.25), (-sx * 0.35, 0.35, 0.85))  # noqa: E731
        ikb = lambda f, sx=sx: ((sx * 0.262, 0.30, z(f) - 0.10), 1.0, (-sx * 0.30, 0.75, 0.10), (-sx * 0.95, -0.2, 0.15))  # noqa: E731
        P.mocap("104_35", 1, N + 2, start=st, face=-sx * 52, at=(sx * 0.60, 0.02), inplace=True, speed=1.0, ik={fr: ikf, bk: ikb},
                look=lambda f, sx=sx: ((sx * 0.05, -0.9 if f > go else 0.0, 0.75), 0.75), lean=0.0)
        anim(P.ob, "location", lambda f, P=P, x=sx * 0.60: (x, 0.02 + walk(f), P.ob.location.z))
    burst((0, 0, 0.05), 13, 20, 1.1, 0.35, 30, (0.62, 0.58, 0.52), 4, 0.7)
    spray((0.02, 0.05, 0.0), 14, 0.62)
    S["look_exp"] = 1.2
    cam([(1, (1.0, -3.3, 1.25), (0, 0, 0.80)), (N, (0.45, -4.5, 1.35), (0, -0.7, 0.92))], 28, "s")


def t_flood(N):
    palace(N, 0.8, True, True, False)
    light("AREA", (-2.6, -3.0, 3.2), 150, 1.6, (0.6, 0.74, 1.0), (0, 0, 0.8))
    w = water("FlW", (0.42, 0.55, 0.60), (0.20, 0.30, 0.34), 0.04, 0.9, 1.5, 0.05)
    o = box((6.9, 7.9, 0.1), (0, 0.4, -0.12), w, 0)
    lv = lambda f: -0.06 + 0.36 * ease((f - 6) / (N - 6), "lin") ** 1.0  # noqa: E731
    anim(o, "location", lambda f: (0, 0.4, -0.05 + (lv(f) if f > 0 else 0)))
    spray((0, 0.05, -0.05), 1, 1.12, 34, lv)
    rnd = random.Random(3)
    for q in range(5):
        x, y = rnd.uniform(-1.8, 1.8), rnd.uniform(-1.6, -0.3)
        pp = paper((0, 0, 0), 0.21, 0.297, (0, 0, 0))
        anim(pp, "location", lambda f: (x + 0.10 * math.sin(f / 22 + q), y - 0.004 * f, max(0.012, lv(f) + 0.012 + 0.008 * math.sin(f / 5 + q))))
        anim(pp, "rotation_euler", lambda f: (0.05 * math.sin(f / 6 + q), 0.05 * math.cos(f / 7 + q), rnd.random() * 0 + q + f * 0.006))
    c = police_hat((0, 0, 0), 30, 1.0) if False else None
    S["look_exp"] = 1.2
    track("hole", (0, 0, 0.5))
    cam([(1, (0.9, -4.0, 1.7), (0, 0.4, 0.75)), (N, (-0.6, -3.5, 1.25), (0, 0.5, 0.80))], 27, "s")


def t_bars(N):
    _studio(N, (0, 0, 0.5), 1500, 520)
    light("AREA", (0, -4.5, 3.0), 170, 3.0, (1, 0.95, 0.85), (0, 0, 0.6))
    cyl(1.35, 0.10, (0, 0.05, 0.05), M("Turn", (0.05, 0.05, 0.055), 0.25, coat=0.5), bevel=0.02, n=72)
    c0 = 30
    T = toilet((0, 0, 0.10), 28, 1.5)
    show(T, None, c0 + 6)
    anim(T, "rotation_euler", lambda f: (0, 0, math.radians(28 + 0.25 * f)))
    hot = EM("Cut", (1.0, 0.45, 0.10), 26)
    for q, (z, f0) in enumerate(((0.95, 16), (0.62, 20), (0.36, 24))):
        r = box((1.9, 1.9, 0.012), (0, 0.1, z), hot, 0)
        anim(r, "scale", lambda f: (max(1e-3, math.sin(math.pi * min(1, max(0, (f - f0) / 13)))),) * 2 + (1,), max(1, f0 - 1), f0 + 15)
        show(r, f0, f0 + 14)
    rnd = random.Random(5)
    k = 0
    pos = []
    for lay, (nx, ny) in enumerate(((5, 5), (4, 4), (3, 3), (2, 2), (1, 1))):
        for i in range(nx):
            for j in range(ny):
                pos.append(((i - (nx - 1) / 2) * 0.375, (j - (ny - 1) / 2) * 0.150 + 0.05, 0.10 + lay * 0.0675))
    for k, p in enumerate(pos):
        b = gold_bar((0, 0, 0), 0, 1.45)
        q0 = Vector((rnd.uniform(-0.45, 0.45), rnd.uniform(-0.35, 0.55), rnd.uniform(0.2, 1.2)))
        q1 = q0 * 1.0 + Vector((q0.x * 1.4, (q0.y - 0.1) * 1.2, 0.75 + rnd.uniform(0, 0.4)))
        r0 = [rnd.uniform(-3, 3) for _ in range(3)]
        f1 = c0 + 4
        f2 = c0 + 24 + int(k * 0.22)

        def loc(f):
            a, c = ease((f - f1) / 12, "out"), ease((f - f1 - 9) / (f2 - f1 - 9), "s")
            m_ = q0 + (q1 - q0) * a
            return tuple(m_ + (Vector(p) - m_) * c)

        def rot(f):
            c = ease((f - f1 - 9) / (f2 - f1 - 9), "s")
            return tuple(a * (1 - c) for a in r0)
        anim(b, "location", loc, f1 - 1, min(N + 2, f2 + 1))
        anim(b, "rotation_euler", rot, f1 - 1, min(N + 2, f2 + 1))
        show(b, f1)
    fl = light("POINT", (0, -1.2, 1.1), 0, 0.3, (1, 0.7, 0.3))
    anim(fl.data, "energy", lambda f: 1500 * math.exp(-max(0, f - c0 - 3) / 6) * (f >= c0 + 3))
    burst((0, 0, 0.7), c0 + 3, 16, 1.8, 0.4, 22, (1.0, 0.82, 0.5), 5, 0.6, alpha=0.35)
    sparkle((0.3, -0.35, 0.42), 0.35, 60, 12)
    cam([(1, (0.3, -4.7, 1.75), (0, 0.05, 0.78)), (N, (-0.4, -3.7, 1.35), (0, 0.05, 0.40))], 38, "s")


def t_ring(N):
    _studio(N, (0, 0, 0.3), 700, 260)
    gm = _mat("RingG", lambda: gold("RingG", 0.10))
    k = 1.0
    prof = [(0.260, -0.075), (0.264, -0.082), (0.285, -0.080), (0.300, -0.05), (0.305, 0.0), (0.300, 0.05), (0.285, 0.080), (0.264, 0.082), (0.260, 0.075), (0.257, 0.0), (0.260, -0.075)]
    e = empty((0, 0, 0.305), "RingE")
    lathe(prof, (0, 0, 0), gm, (90, 0, 0), e, 120, "Ring", False)
    anim(e, "rotation_euler", lambda f: (0, 0, math.radians(-34 * (1 - ease(f / 88, "s")))))
    vel = _mat("RVel", lambda: noise_mat("RVel", (0.10, 0.02, 0.05), (0.17, 0.03, 0.08), 6, 0.95, 0.1, 0.2, 80))
    bx = empty((0, 0, 0), "BoxE")
    for sy in (-1, 1):
        o = cyl(0.13, 1.5, (0, sy * 0.155, -0.035), vel, (0, 90, 0), bx, 40)
    box((1.9, 1.2, 0.10), (0, 0, -0.12), vel, 0.03, parent=bx)
    light("AREA", (-1.4, -1.6, 1.6), 60, 0.8, (1, 0.96, 0.9), (0, 0, 0.3))
    light("AREA", (1.6, 0.8, 1.3), 60, 0.7, (0.75, 0.86, 1.0), (0, 0, 0.3))
    # the toilet far behind, seen through the ring
    tl = toilet((0, 7.4, -0.42), 24, 1.55)
    show(tl, 58)
    sp = light("SPOT", (0.9, 4.2, 4.2), 0, 0.3, (1, 0.96, 0.88), (0, 7.4, 0.2), 30, 0.8)
    anim(sp.data, "energy", lambda f: 2300 * ease((f - 70) / 20, "s"))
    ar = light("AREA", (-2.6, 5.0, 2.2), 0, 1.6, (0.72, 0.84, 1.0), (0, 7.4, 0.2))
    anim(ar.data, "energy", lambda f: 420 * ease((f - 70) / 20, "s"))
    af = light("AREA", (0.6, 3.4, 1.4), 0, 2.2, (1, 0.93, 0.8), (0, 7.4, 0.2))
    anim(af.data, "energy", lambda f: 260 * ease((f - 70) / 20, "s"))
    S["floor"].location.z = -0.43
    nt = S["floor"].data.materials[0].node_tree
    mr = next(q for q in nt.nodes if q.type == "MAP_RANGE")
    mr.inputs[1].default_value, mr.inputs[2].default_value = 9.0, 17.0
    sparkle((0.20, -0.09, 0.54), 0.16, 40, 14)
    sparkle((0.10, 6.7, 0.55), 0.24, 104, 16)
    cam([(1, (0.55, -2.3, 0.75), (0.02, 0, 0.30)), (62, (0.12, -1.75, 0.42), (0.0, 0, 0.30)), (N, (0.0, -0.80, 0.345), (0, 2.0, 0.305))], 50, "s")


SCENES = {"t_ladder": t_ladder, "t_room": t_room, "t_queue": t_queue, "t_crash": t_crash, "t_rip": t_rip, "t_flood": t_flood, "t_bars": t_bars, "t_ring": t_ring}
