"""Fortaleza, Brazil, 2005."""
from lad import *
from pr2 import _mat
from s_hook import lerp
from s_hatton import dark, lamp, DARKC, FLOORC

SOIL = lambda: _mat("SoilB", lambda: noise_mat("SoilB", (0.30, 0.20, 0.125), (0.47, 0.33, 0.22), 1.6, 0.95, 0.1, 0.9, 12, dist=0.06))  # noqa: E731
ASPH = lambda: _mat("Asph", lambda: noise_mat("Asph", (0.20, 0.20, 0.21), (0.27, 0.27, 0.28), 5, 0.9, 0.15, 0.4, 70, dist=0.01))  # noqa: E731
SIDE = lambda: _mat("SideW", lambda: noise_mat("SideW", (0.66, 0.64, 0.60), (0.78, 0.76, 0.71), 3, 0.9, 0.1, 0.2, 40, dist=0.006))  # noqa: E731


def dig(N):
    ladder(N)
    pit = _mat("Pit", lambda: noise_mat("Pit", (0.13, 0.085, 0.05), (0.27, 0.18, 0.11), 5, 0.98, 0.05, 1.0, 22, dist=0.05))
    lathe([(0.02, 0.006), (0.95, 0.006), (1.02, 0.0)], (0, 0, 0), pit, n=48, cap=False)
    rnd = random.Random(2)
    for k in range(15):
        a = 2 * math.pi * k / 15 + rnd.uniform(-0.1, 0.1)
        fr = math.sin(a) < -0.35
        q = rnd.uniform(0.30, 0.42)
        mound((1.16 * math.cos(a), 1.12 * math.sin(a), -0.02), q * 1.25, q * 1.1, (0.13 if fr else 0.26) * rnd.uniform(0.8, 1.25), "dirt", None, k, 4)
    mound((2.15, 0.75, -0.02), 1.15, 1.0, 0.82, "dirt", None, 40, 26)
    P = Person("Man", "tshirt", fingers=0.75)
    f0 = 50                                                        # "They dig."
    # shovel driven by a key-framed swing; both hands hold it
    per = 34.0

    def sw(f):
        """phase of the digging cycle -> (blade position, handle direction)"""
        t = ((f + 6) % per) / per
        A = ((0.10, -0.50, -0.30), (0.12, 0.28, 1.0))               # blade in the soil
        B = ((0.22, -0.52, 0.30), (-0.62, 0.42, 0.72))              # lifted
        C = ((0.86, 0.10, 0.80), (-0.92, 0.05, 0.36))               # thrown to the heap
        K = [(0.0, A), (0.18, A), (0.42, B), (0.60, C), (0.70, C), (1.0, A)]
        for (a, u), (b, v) in zip(K, K[1:]):
            if t <= b:
                k = ease((t - a) / (b - a), "s")
                return lerp(u[0], v[0], k), Vector(lerp(u[1], v[1], k)).normalized()
        return A[0], Vector(A[1]).normalized()
    sh = shovel((0, 0, 0), (0, 0, 0), 1.0)
    sh.rotation_mode = "QUATERNION"

    def rotq(f):
        p, d = sw(f)
        return d.to_track_quat("Z", "Y")
    anim(sh, "location", lambda f: sw(f)[0])
    anim(sh, "rotation_quaternion", lambda f: tuple(rotq(f)))
    hR = lambda f: (tuple(Vector(sw(f)[0]) + sw(f)[1] * 1.26), 1.0, None, None)  # noqa: E731
    hL = lambda f: (tuple(Vector(sw(f)[0]) + sw(f)[1] * 0.74), 1.0, None, None)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=2.0, face=28, at=(-0.30, 0.02), z=-0.72, ik={"R": hR, "L": hL}, look=lambda f: ((-0.5, -5, 1.0) if f < 46 else sw(f)[0], 0.75), inplace=True)
    P.blink([20])
    # flying dirt
    for c in range(4):
        b0 = int(c * per + per * 0.60 - 6)
        if b0 < 1 or b0 > N:
            continue
        for k in range(26):
            o = sphere(rnd.uniform(0.018, 0.05), (0, 0, 0), pit, None, 8, sz=0.8)
            v = Vector((rnd.uniform(1.2, 2.3), rnd.uniform(-0.3, 0.8), rnd.uniform(0.6, 1.9)))
            p0 = Vector((0.90, 0.10, 0.85)) + Vector((rnd.uniform(-0.1, 0.1), rnd.uniform(-0.1, 0.1), 0))

            def loc(f):
                t = max(0, f - b0) / 24
                q = p0 + v * t - Vector((0, 0, 4.9 * t * t))
                return (q.x, q.y, max(0.25, q.z))
            anim(o, "location", loc, max(1, b0 - 1), min(N + 2, b0 + 20))
            show(o, b0 if b0 > 1 else None, b0 + 18)
    cam([(1, (0.6, -4.6, 1.75), (0.25, 0, 0.62)), (N, (-0.5, -4.0, 1.7), (0.25, 0, 0.58))], 32, "s")


def shop(loc=(0, 0, 0), rz=0, rolls=True, parent=None, sign=True):
    """small landscaping shop front, faces -y; about 5.6 m wide"""
    r = root(loc, rz, 1, parent, "Shop")
    wl = _mat("ShopW", lambda: noise_mat("ShopW", (0.88, 0.84, 0.72), (0.95, 0.91, 0.80), 1.4, 0.9, 0.1, 0.15, 30))
    gr, wh, dk = M("ShG", (0.10, 0.46, 0.20), 0.6), M("ShWh", (0.95, 0.95, 0.92), 0.7), M("Dark", (0.06, 0.06, 0.07), 0.6)
    box((5.6, 4.0, 3.3), (0, 2.0, 1.65), wl, 0.02, parent=r)
    box((5.8, 0.25, 0.35), (0, 0.0, 3.42), wh, 0.02, parent=r)
    gl = M("WinD", (0.16, 0.22, 0.28), 0.1, 0.6, coat=0.8)
    box((2.5, 0.06, 1.55), (-1.25, -0.02, 1.35), wh, 0.01, parent=r)
    box((2.34, 0.07, 1.40), (-1.25, -0.035, 1.35), gl, 0, parent=r)
    box((1.05, 0.06, 2.2), (1.25, -0.02, 1.10), wh, 0.01, parent=r)
    box((0.90, 0.07, 2.1), (1.25, -0.035, 1.05), gr, 0.01, parent=r)
    box((0.60, 0.075, 0.9), (1.25, -0.036, 1.45), gl, 0, parent=r)
    sphere(0.035, (0.92, -0.10, 1.02), G(), r, 14)
    # striped awning
    n = 14
    for k in range(n):
        x = -2.7 + 5.4 * (k + 0.5) / n
        m = gr if k % 2 else wh
        a = box((5.4 / n, 1.15, 0.03), (x, -0.52, 2.35), m, 0, (18, 0, 0), r)
        cyl(5.4 / n / 2, 0.03, (x, -1.065, 2.17), m, (90, 0, 0), r, 20)
    if sign:
        box((5.2, 0.10, 0.72), (0, -0.08, 2.98), gr, 0.02, parent=r)
        text("GRAMA SINTÉTICA", (0, -0.14, 2.84), 0.43, wh, ext=0.012, parent=r)
    if rolls:
        for k, (x, y, q) in enumerate(((-1.9, -1.25, 8), (-0.95, -1.35, -6), (-1.45, -0.75, 3))):
            grass_roll((x, y, 0.0 if k < 2 else 0.0), q, 0.24, 0.85, r, 0.55 if k < 2 else 0)
        for x in (2.25, 2.75):
            lathe([(0.16, 0), (0.21, 0.34), (0.19, 0.34), (0.17, 0.30)], (x - 0.05, -0.7, 0), M("Pot", (0.62, 0.30, 0.18), 0.8), (0, 0, 0), r, 24)
            tree_round((x - 0.05, -0.7, 0.05), 0.20, int(x * 4), r)
    return r


def _gardener(N, at, face, clip="77_02", st=2.0, **k):
    P = Person("Gard", "gardener", skin="brown", hair="black", beard="moustache", belly=0.5, fingers=0.25)
    P.mocap(clip, 1, N + 2, start=st, face=face, at=at, **k)
    return P


def fort_shop(N):
    ladder(N)
    shop((0, 0, 0))
    box((9.5, 4.6, 0.05), (0, -1.2, 0.0), SIDE(), 0.01)
    box((3.4, 1.9, 0.06), (0.2, -2.75, 0.035), _mat("Turf", lambda: noise_mat("Turf", (0.12, 0.38, 0.08), (0.36, 0.66, 0.18), 40, 0.95, 0.1, 1.0, 90, dist=0.03)), 0.02)
    palm((-4.0, 0.4, 0), 1.5, 3, 0.5)
    palm((4.1, 0.9, 0), 1.3, 6, 0.4)
    wv = lambda f: math.sin(f * 0.60)  # noqa: E731
    _gardener(N, (1.55, -1.75), -14, look=lambda f: ((0.4, -8, 1.6), 0.9),
              ik={"R": lambda f: ((1.28 + 0.13 * wv(f), -2.02, 1.62 + 0.03 * wv(f)), ease((f - 6) / 10, "s"), (0.35 * wv(f), -0.1, 1.0), (0, -1, 0))})
    track("sign", (0, -0.1, 3.0))
    track("grass", (-1.2, -1.6, 0.35))
    cam([(1, (-2.6, -10.0, 2.1), (0.0, 0, 1.75)), (N, (-1.2, -7.4, 1.85), (0.1, 0, 1.65))], 31, "s")


COLS = ((0.95, 0.72, 0.30), (0.42, 0.72, 0.78), (0.93, 0.55, 0.50), (0.62, 0.78, 0.48), (0.90, 0.86, 0.74), (0.60, 0.58, 0.82))


def street(x0=-26, x1=30, y0=-6.6, shop_x=0):
    box((x1 - x0, 6.0, 0.08), ((x0 + x1) / 2, y0, 0.0), ASPH(), 0)
    for x in np.arange(x0 + 1, x1, 3.0):
        box((1.5, 0.12, 0.01), (x, y0, 0.046), M("Line", (0.93, 0.92, 0.86), 0.8), 0)
    box((x1 - x0, 3.6, 0.20), ((x0 + x1) / 2, y0 + 4.8, 0.0), SIDE(), 0.02)
    box((x1 - x0, 1.6, 0.20), ((x0 + x1) / 2, y0 - 3.8, 0.0), SIDE(), 0.02)


def fort_truck(N):
    ladder(N)
    street()
    shop((0, 0, 0.1), rolls=True)
    k = 0
    for x, w, h, fl in ((-6.6, 5.2, 3.2, False), (-13.2, 5.6, 5.6, True), (6.6, 5.4, 5.4, True), (12.8, 5.2, 3.2, False), (19.2, 5.4, 5.8, True), (25.6, 5.4, 3.2, False)):
        house((x, 2.0, 0.1), 0, w, 4.0, h, COLS[k % 6], (0.66, 0.32, 0.20), fl, 0, None, k, 2 if h > 4 else 1)
        k += 1
    palm((-3.6, -1.6, 0.1), 1.35, 2, 0.4)
    palm((3.75, -1.5, 0.1), 1.2, 5, 0.5)
    v = 3.6 / 24
    for q, x0 in enumerate((-2.5, -17.5)):
        t = dump_truck((0, 0, 0), 90, 0.80, (0.88, 0.20, 0.12) if q == 0 else (0.20, 0.42, 0.70), "dirt")
        px = lambda f, x0=x0: x0 + v * f  # noqa: E731
        anim(t, "location", lambda f, px=px: (px(f), -5.2, 0.04))
        spin_wheels(t, lambda f: -v * f)
        plume((0, 0, 0), (-0.7, 0, 0.3), 0.25, 0.5, 26, 1, None, (0.62, 0.52, 0.42), 1.8, 14 + q, 0.25, 0.45, lambda b, px=px: (px(b) - 3.8, -5.2, 0.4))
    A = Person("N1", "tourist", skin="brown", hair="black", top=("short", (0.95, 0.80, 0.22)), fingers=0.3)
    A.mocap("77_02", 1, N + 2, start=1.0, face=205, at=(-1.2, -9.9), z=0.1, look=lambda f: ((-2.5 + v * f + 0.8, -5.2, 1.3), 0.95))
    sr = lambda f: ease((f - 92) / 7, "s") * (1 - ease((f - 112) / 8, "s"))  # noqa: E731
    B = Person("N2", "cardigan", skin="tan", hair="grey", belly=0.7, fingers=0.15)
    B.mocap("77_02", 1, N + 2, start=10.0, face=165, at=(0.15, -10.0), z=0.1, look=lambda f: ((-2.5 + v * f + 0.8, -5.2, 1.3) if f < 88 else (-1.4, -9.2, 1.6), 0.95),
            ik={"R": lambda f: ((0.55, -9.72, 1.18), sr(f), (0.7, 0.5, 0.4), (0.1, 0.2, 1)), "L": lambda f: ((-0.25, -9.70, 1.18), sr(f), (-0.7, 0.5, 0.4), (-0.1, 0.2, 1))})
    track("dirt", (0, -5.2, 2.9))
    cam([(1, (-2.2, -13.2, 2.0), (-0.9, -5, 1.55)), (N, (1.6, -13.4, 2.1), (1.4, -5, 1.55))], 28, "s")


def fort_nograss(N):
    dark(N, 0.42, (1.0, 0.95, 0.86), 0.5, 0.25, 1.05)
    wl = _mat("ShopW", lambda: noise_mat("ShopW", (0.80, 0.77, 0.66), (0.90, 0.86, 0.76), 1.4, 0.9, 0.1, 0.15, 30))
    fl = checker("TileF", (0.78, 0.74, 0.66), (0.66, 0.62, 0.55), 0.5, 0.35, 0)
    r_ = 0.75
    for sx, sy, x, y in ((7.4, 3.0, 0, 3.3), (7.4, 3.4, 0, -2.45), (2.95, 2.55, -2.225, 0.525), (2.95, 2.55, 2.225, 0.525)):
        box((sx, sy, 0.2), (x, y, -0.1), fl, 0)
    sl = SOIL()
    for sx, sy, x, y in ((1.7, 0.2, 0, 1.75), (1.7, 0.2, 0, -0.70), (0.2, 2.5, -0.72, 0.5), (0.2, 2.5, 0.72, 0.5)):
        box((sx, sy, 3.0), (x, y, -1.52), sl, 0)
    box((7.4, 0.1, 3.3), (0, 4.3, 1.65), wl, 0)
    for sx in (-1, 1):
        box((0.1, 8.6, 3.3), (sx * 3.7, 0.2, 1.65), wl, 0)
    # empty racks
    wd = wood("Rack", (0.42, 0.28, 0.16), (0.60, 0.42, 0.26), 0.6, 0.1)
    for x in (-2.35, 0.0, 2.35):
        e = root((x, 4.0, 0), 0)
        for z in (0.15, 0.85, 1.55, 2.25):
            box((1.8, 0.45, 0.05), (0, 0, z), wd, 0.008, parent=e)
        for a in (-0.9, 0.9):
            box((0.06, 0.45, 2.3), (a, 0, 1.15), wd, 0.008, parent=e)
        box((0.95, 0.03, 0.24), (0, -0.245, 1.70), M("ShG", (0.10, 0.46, 0.20), 0.6), 0.01, parent=e)
        text("GRASS", (0, -0.265, 1.64), 0.17, M("ShWh", (0.95, 0.95, 0.92), 0.7), ext=0.002, parent=e)
    light("POINT", (0, 0.5, -1.5), 60, 0.15, (1.0, 0.70, 0.35))
    lamp((0, -0.6, 3.2), 1.2, 150, (1.0, 0.95, 0.86), 6)
    light("AREA", (0, -4.4, 2.6), 90, 3.0, (0.95, 0.97, 1.0), (0, 1, 0.8))
    mound((-2.35, 1.5, 0), 1.15, 1.15, 0.85, "dirt", None, 4, 24)
    mound((2.35, 1.2, 0), 1.0, 1.1, 0.72, "dirt", None, 7, 24)
    s1 = shovel((2.05, 0.75, 0.42), (16, -8, 20), 1.0)
    lx = (-0.23, 0.23)
    for x in lx:                                                   # ladder out of the hole
        cyl(0.025, 3.6, (x, 1.44, -0.35), wd, (-7, 0, 0), n=12)
    for k in range(9):
        z = -1.9 + 0.38 * k
        cyl(0.018, 0.48, (0, 1.44 + 0.123 * (z + 0.35), z), wd, (0, 90, 0), n=10)
    b = root((-1.0, -0.9, 0), 0)
    lathe([(0.15, 0), (0.19, 0.32), (0.175, 0.32), (0.15, 0.03)], (-1.35, -0.25, 0), ST(0.4), n=28)
    cam([(1, (0.7, -4.6, 1.8), (0.0, 2.2, 1.15)), (34, (0.5, -4.0, 1.85), (0, 2.4, 1.2)), (N, (0.25, -2.5, 2.0), (0, 1.0, 0.45))], 28, "s")
    track("rack", (0, 3.75, 2.25))
    track("hole", (0, 0.6, 0.1))


def tunnel_props(x0, x1, y, zf, zc, step=2.0, lit=3.0, power=26, parent=None, duct=True, lights=True):
    """timber frames, string lights and an air duct along x"""
    wd = wood("Prop", (0.40, 0.27, 0.15), (0.58, 0.41, 0.25), 0.8, 0.05)
    for x in np.arange(x0 + 0.5, x1, step):
        for yy in (y - 0.62, y + 0.62):
            box((0.12, 0.12, zc - zf), (x, yy, (zf + zc) / 2), wd, 0.01, parent=parent)
        box((0.14, 1.42, 0.12), (x, y, zc - 0.06), wd, 0.01, parent=parent)
    if duct:
        dm = _mat("Duct", lambda: flat_mat("Duct", (0.80, 0.82, 0.85), 0.35, 0.5, metal=0.85))
        cyl(0.17, x1 - x0, ((x0 + x1) / 2, y + 0.34, zc - 0.28), dm, (0, 90, 0), parent, 20)
        for x in np.arange(x0, x1, 0.55):
            cyl(0.178, 0.03, (x, y + 0.34, zc - 0.28), dm, (0, 90, 0), parent, 20)
    if lights:
        pts = []
        for i, x in enumerate(np.arange(x0 + 0.5, x1, step)):
            pts += [(x, y - 0.18, zc - 0.14), (x + step / 2, y - 0.18, zc - 0.30)]
        tube(pts, 0.012, M("Dark", (0.06, 0.06, 0.07), 0.6), parent, 6)
        for i, x in enumerate(np.arange(x0 + 0.5 + step / 2, x1, step)):
            sphere(0.055, (x, y - 0.18, zc - 0.37), EM("Bulb", (1.0, 0.82, 0.50), 14), parent, 14)
            if i % 2 == 0:
                light("POINT", (x, y - 0.25, zc - 0.45), power, 0.08, (1.0, 0.76, 0.42))


def _section(N):
    """street cut open: shop on the left, bank on the right, tunnel between"""
    ladder(N, sun=(40, 0, -30))
    s, y0, y1 = SOIL(), -1.2, 9.0
    ym, yd = (y0 + y1) / 2, y1 - y0
    zt, zb, zc = -1.45, -3.35, -4.3                                 # tunnel ceiling, floor; bottom of the block
    up = -zc
    E = empty((0, 0, up), "Sec")                                    # lifted so that the block stands on the grid
    box((40, yd, zb - zc), (4, ym, (zb + zc) / 2), s, 0.03, parent=E)
    box((22.0, yd, -zt - 0.02), (3.5, ym, zt / 2 - 0.01), s, 0.03, parent=E)       # above the tunnel, between shaft and vault
    box((6.8, yd, -zb), (-12.6, ym, zb / 2), s, 0.03, parent=E)                   # left of the shaft
    box((1.9, yd - 2.0, -zb), (-8.4, ym + 1.0, zb / 2), s, 0, parent=E)            # behind the shaft
    box((23.5, yd - 2.0, zt - zb), (3.0, ym + 1.0, (zt + zb) / 2), s, 0, parent=E)   # behind the tunnel
    box((2.6, yd, -zb), (22.7, ym, zb / 2), s, 0.03, parent=E)
    box((40, yd, 0.06), (4, ym, 0.0), SIDE(), 0.0, parent=E)
    box((40, 3.4, 0.03), (4, 1.0, 0.035), ASPH(), 0.0, parent=E)
    for x in np.arange(-15, 23, 2.6):
        box((1.2, 0.10, 0.01), (x, 1.0, 0.054), M("Line", (0.93, 0.92, 0.86), 0.8), 0, parent=E)
    shop((-10.2, 4.0, 0.03), rolls=True, parent=E)
    for k, (x, w, h, fl) in enumerate(((-3.6, 5.2, 3.2, False), (2.8, 5.4, 5.6, True), (9.2, 5.2, 3.2, False))):
        house((x, 6.0, 0.03), 0, w, 4.0, h, COLS[k + 1], (0.66, 0.32, 0.20), fl, 0, E, k, 2 if h > 4 else 1)
    bank((17.6, 6.4, 0.03), 0, 0.84, "BANCO CENTRAL", E)
    # vault under the bank: x 14.5 .. 21.4
    cc = stone("VaultC", (0.56, 0.56, 0.58), (0.68, 0.68, 0.70))
    vf, vc = zb + 0.95, -0.22
    vh = vc - vf
    box((7.1, yd - 0.1, 0.22), (17.95, ym + 0.05, vc + 0.10), cc, 0.01, parent=E)
    box((5.4, yd - 0.1, 0.24), (18.8, ym + 0.05, vf - 0.12), cc, 0.01, parent=E)
    box((0.22, yd - 0.1, vh), (14.5, ym + 0.05, (vf + vc) / 2), cc, 0.01, parent=E)
    box((0.22, yd - 0.1, vh), (21.4, ym + 0.05, (vf + vc) / 2), cc, 0.01, parent=E)
    box((7.0, 0.2, vh), (17.95, 2.4, (vf + vc) / 2), cc, 0.01, parent=E)
    box((5.3, yd - 0.1, vf - zb - 0.24), (18.85, ym + 0.05, (vf - 0.24 + zb) / 2), s, 0.02, parent=E)
    for x, y in ((17.2, 0.1), (18.6, 0.2), (20.2, 0.0), (17.9, 1.5), (19.5, 1.5)):
        p = empty((x, y, vf), "Pal", E)
        pallet((0, 0, 0), 6, p)
        cash_block((1.12, 0.93, 0.85), (0, 0, 0.147), 6, p)
    light("AREA", (17.9, -0.6, up + vc - 0.1), 110, 2.2, (1.0, 0.95, 0.85), (18.4, 1.0, up + vf))
    wd = wood("Rack", (0.42, 0.28, 0.16), (0.60, 0.42, 0.26), 0.6, 0.1)
    for a in (-0.22, 0.22):
        cyl(0.03, -zb, (-8.5 + a, 0.2, zb / 2), wd, n=12, parent=E)
    for k in range(8):
        cyl(0.02, 0.46, (-8.5, 0.2, zb + 0.35 + 0.4 * k), wd, (0, 90, 0), n=8, parent=E)
    wp = wood("Prop", (0.40, 0.27, 0.15), (0.58, 0.41, 0.25), 0.8, 0.05)
    pts = []
    for x in np.arange(-7.1, 14.0, 2.0):
        box((0.13, 0.13, zt - zb), (x, 0.70, (zt + zb) / 2), wp, 0.01, parent=E)
        box((0.15, 1.9, 0.12), (x, -0.25, zt - 0.06), wp, 0.01, parent=E)
        pts += [(x, -0.35, zt - 0.12), (x + 1.0, -0.35, zt - 0.28)]
        sphere(0.06, (x + 1.0, -0.35, zt - 0.35), EM("Bulb", (1.0, 0.82, 0.50), 16), E, 14)
        light("POINT", (x + 1.0, -0.30, up + zt - 0.46), 26, 0.10, (1.0, 0.76, 0.42))
    tube(pts, 0.014, M("Dark", (0.06, 0.06, 0.07), 0.6), E, 6)
    dm = _mat("Duct", lambda: flat_mat("Duct", (0.80, 0.82, 0.85), 0.35, 0.5, metal=0.85))
    cyl(0.18, 21.0, (3.2, 0.42, zt - 0.36), dm, (0, 90, 0), E, 24)
    for x in np.arange(-7.2, 13.6, 0.55):
        cyl(0.188, 0.03, (x, 0.42, zt - 0.36), dm, (0, 90, 0), E, 24)
    return E, up + zb, up


def fort_cut(N):
    E, fz, up = _section(N)
    c = car((0, 1.75, up + 0.05), 90, 0.9, (0.75, 0.12, 0.10))
    anim(c, "location", lambda f: (-9 + 0.13 * f, 1.75, up + 0.06))
    spin_wheels(c, lambda f: -0.13 * f)
    c2 = car((0, 0.25, up + 0.05), -90, 0.9, (0.85, 0.86, 0.88))
    anim(c2, "location", lambda f: (18 - 0.12 * f, 0.25, up + 0.06))
    spin_wheels(c2, lambda f: -0.12 * f)
    W1 = Person("W1", "gardener", skin="brown", hair="black", fingers=0.75, hat="cap")
    x1 = 11.6
    sh = shovel((0, 0, 0), (0, 0, 0), 0.95)
    sh.rotation_mode = "QUATERNION"

    def sw(f):
        t = 0.5 - 0.5 * math.cos(f * 2 * math.pi / 24)
        return Vector((x1 + 0.85 - 0.45 * t, -0.35, fz + 0.62 + 0.05 * t)), Vector((-1.0, 0.05, 0.42 + 0.12 * t)).normalized()
    anim(sh, "location", lambda f: tuple(sw(f)[0]))
    anim(sh, "rotation_quaternion", lambda f: tuple(sw(f)[1].to_track_quat("Z", "Y")))
    W1.mocap("77_02", 1, N + 2, start=2.0, face=80, at=(x1 - 0.55, -0.32), z=fz, scale=1) if False else W1.mocap("77_02", 1, N + 2, start=2.0, face=80, at=(x1 - 0.62, -0.32), z=fz, inplace=True,
             ik={"R": lambda f: (tuple(sw(f)[0] + sw(f)[1] * 1.22), 1.0, None, None), "L": lambda f: (tuple(sw(f)[0] + sw(f)[1] * 0.72), 1.0, None, None)}, look=lambda f: (tuple(sw(f)[0]), 0.7))
    mound((x1 + 1.55, -0.25, fz - 0.05), 0.95, 0.9, 1.15, "dirt", None, 3, 20)
    box((0.9, 1.6, 1.9), (x1 + 2.55, 0.0, fz + 0.95), SOIL(), 0.2)
    for k, (x0, v, st) in enumerate(((-3.0, 0.030, 1.0), (3.4, 0.032, 3.0))):
        P = Person(f"C{k}", "gardener", skin=("tan", "brown")[k], hair="black", fingers=0.6, top=("short", ((0.62, 0.62, 0.60), (0.24, 0.34, 0.52))[k]))
        P.mocap("104_35", 1, N + 2, start=st, face=-90, at=(x0, -0.42), z=fz, inplace=True,
                ik={"R": lambda f, x0=x0: ((x0 - 0.34, -0.18, fz + 0.96), 1.0, (-0.9, -0.1, -0.1), (0, -0.6, 0.8)), "L": lambda f, x0=x0: ((x0 - 0.34, -0.66, fz + 0.96), 1.0, (-0.9, 0.1, -0.1), (0, 0.6, 0.8))})
        b = root((0, 0, 0), 0, 1, None, "Tub")
        lathe([(0.20, 0), (0.25, 0.26), (0.235, 0.26), (0.20, 0.03)], (0, 0, 0), M("TubB", (0.10, 0.30, 0.62), 0.5), (0, 0, 0), b, 28)
        mound((0, 0, 0.20), 0.23, 0.23, 0.13, "dirt", b, k + 5, 0)
        anim(P.ob, "location", lambda f, P=P, x0=x0, v=v: (x0 - v * f, -0.42, P.ob.location.z))
        anim(b, "location", lambda f, x0=x0, v=v: (x0 - v * f - 0.50, -0.42, fz + 0.90))
    track("t0", (-7.4, -1.2, up - 1.2))
    track("t1", (14.2, -1.2, up - 1.2))
    for k, x in enumerate(np.arange(-8.0, 15.0, 1.0)):
        track(f"d{k}", (float(x), 0.42 - 0.18, up - 1.81))
        track(f"b{k}", (float(x), -0.35, up - 1.80))
    cam([(1, (-8.4, -10.6, 4.9), (-7.4, 0, 3.15)), (int(N * 0.86), (9.8, -11.2, 4.3), (10.0, 0, 3.0)), (N, (11.2, -11.4, 4.3), (11.4, 0, 3.0))], 30, "s")


def _vault_room(N, hole=True):
    dark(N, 0.20, (0.85, 0.92, 1.0), 0.5, 0.3, 1.1)
    cc = stone("VaultC", (0.52, 0.52, 0.54), (0.66, 0.66, 0.68))
    fl = FLOORC()
    for sx, sy, x, y in ((12, 5, 0, 3.1), (12, 5, 0, -3.1), (5.4, 1.2, -3.3, 0), (5.4, 1.2, 3.3, 0)):
        box((sx, sy, 0.25), (x, y, -0.125), fl, 0)
    box((12, 0.2, 3.4), (0, 5.2, 1.7), cc, 0)
    for sx in (-1, 1):
        box((0.2, 11, 3.4), (sx * 5.6, 0, 1.7), cc, 0)
    lamp((-2.2, 1.0, 3.2), 1.6, 170, (0.90, 0.96, 1.0), 6)
    lamp((2.2, 1.0, 3.2), 1.6, 170, (0.90, 0.96, 1.0), 6)
    light("AREA", (0, -4.8, 3.0), 120, 3.0, (0.95, 0.97, 1.0), (0, 0.5, 0.6))
    rnd = random.Random(6)
    k = 0
    for x in (-4.4, -3.0, 3.0, 4.4, -1.5, 0.0, 1.5):
        for y in (4.2, 2.8, 1.4):
            if abs(x) < 2.5 and y < 3.5:
                continue
            p = empty((x, y, 0), "Pal")
            pallet((0, 0, 0), rnd.uniform(-5, 5), p)
            cash_block((1.12, 0.93, 0.95 + 0.35 * (k % 3)), (0, 0, 0.147), rnd.uniform(-5, 5), p)
            k += 1
    return fl


def fort_vault(N):
    fl = _vault_room(N)
    b0 = 34
    rnd = random.Random(9)
    # floor plate of shards that bursts
    pts = [(0, 0)] + [(0.33 * math.cos(a) * rnd.uniform(0.8, 1.2), 0.33 * math.sin(a) * rnd.uniform(0.8, 1.2)) for a in np.linspace(0, 2 * math.pi, 7, endpoint=False)]
    ring = [(0.62 * max(-1, min(1, 1.35 * math.cos(a))), 0.62 * max(-1, min(1, 1.35 * math.sin(a)))) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
    tri = [(0, j + 1, (j + 1) % 7 + 1) for j in range(7)]
    P2 = pts + ring
    for j in range(7):
        a, b = j + 1, (j + 1) % 7 + 1
        r0, r1, r2 = 8 + 2 * j, 8 + (2 * j + 1) % 14, 8 + (2 * j + 2) % 14
        tri += [(a, r0, r1), (a, r1, b), (b, r1, r2)]
    for t in tri:
        c = (sum(P2[q][0] for q in t) / 3, sum(P2[q][1] for q in t) / 3)
        pg = [(P2[q][0] - c[0], P2[q][1] - c[1]) for q in t]
        ar = sum(pg[i][0] * pg[(i + 1) % 3][1] - pg[(i + 1) % 3][0] * pg[i][1] for i in range(3))
        if ar < 0:
            pg = pg[::-1]
        o = extrude(pg, 0.16, (c[0], c[1], -0.16), fl)
        d = Vector((c[0], c[1], 0))
        v = d * rnd.uniform(1.6, 3.4) + Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(1.8, 4.0)))
        w = [rnd.uniform(-7, 7) for _ in range(3)]
        T = 2 * v.z / 9.8 * 24
        land = Vector((c[0], c[1], 0)) + v * (T / 24)
        far = max(1.0, 0.85 / max(0.05, math.hypot(land.x, land.y)))
        v.x *= far
        v.y *= far

        def loc(f):
            if f < b0:
                k = 0.012 * (math.sin(f * 2.2) * 0.5 + 0.5) * (f > 12) * (1 + 2 * (f > 24))
                return (c[0], c[1], -0.16 + k)
            u = min(f - b0, T) / 24
            return (c[0] + v.x * u, c[1] + v.y * u, max(-0.10, -0.16 + v.z * u - 4.9 * u * u + 0.12 * min(1, (f - b0) / T)))
        anim(o, "location", loc)
        anim(o, "rotation_euler", lambda f: tuple(q * max(0, min(f - b0, T)) / 24 * (1 if i < 2 else 1) for i, q in enumerate(w)))
    burst((0, 0, 0.1), b0, 30, 2.6, 0.55, 38, (0.70, 0.68, 0.64), 5, 0.9, alpha=0.6)
    light("POINT", (-0.42, 0.50, -0.75), 26, 0.25, (1.0, 0.72, 0.38))    # behind him, not between his legs
    light("POINT", (0.46, 0.48, -0.75), 20, 0.25, (1.0, 0.72, 0.38))
    cyl(0.98, 1.6, (0, 0, -1.05), SOIL(), n=40, cap=False)
    P = Person("T", "worker", skin="tan", hair="black", beard="moustache", fingers=0.3, top=("long", (0.10, 0.10, 0.11)))
    up = lambda f: -1.95 + 1.12 * ease((f - b0 - 10) / 30, "s")  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=1.0, face=0, at=(0, 0.02), inplace=True, look=lambda f: ((3.0 * math.sin((f - 66) / 11), -2.0, 1.1), ease((f - 62) / 10, "s")),
            ik={"R": lambda f: ((-0.56, -0.30, 0.91), ease((f - b0 - 22) / 12, "s"), (-0.3, -1, 0.0), (0, 0, -1)), "L": lambda f: ((0.56, -0.30, 0.91), ease((f - b0 - 26) / 12, "s"), (0.3, -1, 0.0), (0, 0, -1))})
    zz = P.ob.location.z
    anim(P.ob, "location", lambda f: (0, 0.02, zz + up(f)))
    hl = light("SPOT", (0, 0, 0), 260, 0.03, (1.0, 0.95, 0.85), None, 50, 0.6)
    P.attach(hl, "head", (0, 0.24, 0.10), (90, 0, 0))
    show(hl, b0 + 8)
    track("hole", (0, 0, 0.9))
    cam([(1, (1.9, -4.6, 1.7), (0, 0.4, 0.55)), (b0, (1.6, -4.1, 1.5), (0, 0.3, 0.45)), (N, (-0.9, -3.5, 1.25), (0, 0.4, 0.62))], 29, "s")
    shake(b0, 16, 0.05)


def fort_cash(N):
    dark(N, 0.05, (1.0, 0.8, 0.6), 0.6, 0.45, 1.15)
    s = SOIL()
    # tunnel along y with rough walls
    rings = []
    rnd = np.random.default_rng(3)
    ph = rnd.uniform(0, 6.28, 6)
    for i, y in enumerate(np.linspace(-7, 22, 70)):
        ring = []
        for j in range(40):
            a = 2 * math.pi * j / 40
            q = 1 + 0.05 * math.sin(3 * a + ph[0] + y * 1.3) + 0.04 * math.sin(5 * a + ph[1] - y * 2.1) + 0.03 * math.sin(9 * a + y * 3.7)
            x, z = 1.22 * abs(math.cos(a)) ** 0.7 * (1 if math.cos(a) > 0 else -1) * q, 0.98 + 1.10 * abs(math.sin(a)) ** 0.7 * (1 if math.sin(a) > 0 else -1) * q
            ring.append((x + 0.12 * math.sin(y * 0.23), y, max(0.0, z)))
        rings.append(ring)
    loft(rings, s, cap=False)
    box((3, 32, 0.05), (0, 7, 0.0), s, 0)
    wd = wood("Prop", (0.40, 0.27, 0.15), (0.58, 0.41, 0.25), 0.8, 0.05)
    pts = []
    for i, y in enumerate(np.arange(-3.0, 21, 2.2)):
        for x in (-1.02, 1.02):
            box((0.12, 0.12, 1.98), (x, y, 0.99), wd, 0.01)
        box((2.2, 0.13, 0.13), (0, y, 1.96), wd, 0.01)
        pts += [(0.45, y, 1.86), (0.45, y + 1.1, 1.70)]
        sphere(0.055, (0.45, y + 1.1, 1.63), EM("Bulb", (1.0, 0.82, 0.50), 14), None, 14)
        light("POINT", (0.38, y + 1.1, 1.52), 30, 0.08, (1.0, 0.76, 0.42))
    tube(pts, 0.012, M("Dark", (0.06, 0.06, 0.07), 0.6), None, 6)
    dm = _mat("Duct", lambda: flat_mat("Duct", (0.80, 0.82, 0.85), 0.35, 0.5, metal=0.85))
    cyl(0.17, 30, (-0.62, 8, 1.66), dm, (90, 0, 0), None, 20)
    for y in np.arange(-6, 22, 0.55):
        cyl(0.178, 0.03, (-0.62, y, 1.66), dm, (90, 0, 0), None, 20)
    for k, (x, y0, v, st, kw) in enumerate(((-0.22, 0.6, 0.030, 1.0, dict(skin="brown")), (0.30, 3.3, 0.030, 2.6, dict(skin="tan", beard="moustache")), (-0.20, 6.2, 0.030, 4.4, dict(skin="brown", belly=0.6)), (0.25, 9.4, 0.030, 3.4, {}))):
        P = Person(f"T{k}", "gardener", hair="black", fingers=0.5, hat="cap" if k != 1 else None, top=("short", ((0.20, 0.34, 0.50), (0.60, 0.58, 0.54), (0.18, 0.42, 0.22), (0.45, 0.18, 0.16))[k]), scale=0.97, **kw)
        P.mocap("104_35", 1, N + 2, start=st, face=0, at=(x, y0), inplace=True, look=lambda f, x=x: ((x, -8, 1.1), 0.5),
                ik={"R": lambda f, x=x, y0=y0: ((x - 0.30, y0 - 0.33, 0.92), 1.0, (0.35, -0.9, 0.1), (0.2, 0.1, 1)), "L": lambda f, x=x, y0=y0: ((x + 0.30, y0 - 0.33, 0.92), 1.0, (-0.35, -0.9, 0.1), (-0.2, 0.1, 1))})
        b = empty((0, 0, 0), "Load")
        cash_block((0.62, 0.40, 0.36), (0, 0, 0), 0, b)
        anim(P.ob, "location", lambda f, P=P, x=x, y0=y0, v=v: (x, y0 - v * f, P.ob.location.z))
        anim(b, "location", lambda f, x=x, y0=y0, v=v: (x, y0 - v * f - 0.42, 0.93 + 0.012 * math.sin(f * 0.5 + k)))
    rn = random.Random(4)
    for q in range(16):
        bundle((rn.uniform(-0.8, 0.8), rn.uniform(-3.5, 3), 0.03), rn.uniform(0, 180), 1.1)
    track("load", (0.0, 0.0, 1.2))
    cam([(1, (0.42, -4.0, 1.30), (0, 3, 1.02)), (N, (0.10, -6.0, 1.36), (0, 3, 1.02))], 26, "s")


def fort_70(N):
    lad(N, "boxes", ["toilet", "boxes", "cash"], ("cash", 2), dur=22)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=16.0, face=40, at=(X["boxes"] - 0.95, -0.72), z=HT["boxes"], look=lambda f: ((15, 0, 3.4), 0.95))
    track("top", S["lad"]["cash"][1], (0, 0, 2.1))
    cam([(1, (11.2, -10.2, 3.3), (12.2, 0, 2.6)), (N, (12.4, -9.4, 3.6), (13.2, 0, 3.0))], 33, "s")


SCENES = {"dig": dig, "fort_shop": fort_shop, "fort_truck": fort_truck, "fort_nograss": fort_nograss, "fort_cut": fort_cut, "fort_vault": fort_vault,
          "fort_cash": fort_cash, "fort_70": fort_70}
