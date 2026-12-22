"""Hook, first 34 seconds."""
from lad import *
from pr2 import _mat


def lerp(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def choc(N):
    ladder(N)
    P = Person("Man", "tshirt", fingers=0.5)
    c = root((0, 0, 0), 0, 1, None, "Hold")
    chocolate((0, 0, 0), 0, 1.25, c)

    def rh(f):
        a, b, d = (-0.16, -0.36, 1.26), (-0.34, -0.10, 1.02), (-0.20, 0.13, 0.98)
        k1, k2 = ease((f - 34) / 9, "s"), ease((f - 42) / 9, "s")
        p = lerp(lerp(a, b, k1), d, k2)
        fd = lerp(lerp((0.45, -0.45, 0.6), (0.1, -0.6, -0.3), k1), (0.55, 0.25, -0.65), k2)
        pn = lerp(lerp((0.35, 0.9, 0.2), (0.9, 0.3, 0.1), k1), (0.2, 0.9, -0.1), k2)
        return p, 1.0, fd, pn
    look = lambda f: ((lerp(lerp((0.1, -3, 1.15), (3.0, -2.0, 1.6), ease((f - 26) / 9, "s")), (-3.0, -2.2, 1.6), ease((f - 44) / 10, "s"))), 0.85)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=1.0, face=0, at=(0, 0), ik={"R": rh}, look=look)
    P.blink([24, 60])
    P.grip(c, "R", (0.030, 0.115, 0.0), (90, 0, 90))
    b, t = column(1.15, 0.07, 0.0, 0.62, 0.62)
    track("slab", (1.15, 0, 0.07))
    cam([(1, (0.75, -4.6, 1.5), (0.50, 0, 0.86)), (N, (0.30, -3.9, 1.45), (0.46, 0, 0.88))], 38, "s")


def push1b(N):
    ladder(N)
    s, v = 2.6, 0.16
    x0 = 0.0
    fx = lambda f: x0 + v * (f - 1) / 24  # noqa: E731
    P = Person("Man", "tshirt", fingers=0.08)
    hand = lambda sy: (lambda f: ((fx(f) - 0.085, sy * 0.24, 1.30), 1.0, (0.10, -0.12 * sy, 1.0), (1, 0, 0)))  # noqa: E731
    P.mocap("81_10", 1, N + 2, start=5.0, face=90, at=(-0.86, 0.02), ik={"R": hand(-1), "L": hand(1)}, inplace=True)
    anim(P.ob, "location", lambda f: (fx(f) - 0.86, 0.02, P.ob.location.z))
    b = box((s, s, s), (0, 0, 0), flat_mat("Gr", GREEN, 0.5, 0.25), 0.0, origin="b")
    anim(b, "location", lambda f: (fx(f) + s / 2, 0, 0))
    track("cube", b, (0, -0.0, s))
    cam([(1, (-0.8, -10.5, 2.5), (0.6, 0, 1.45)), (N, (-1.8, -8.8, 2.2), (0.8, 0, 1.4))], 40, "s")


def tower64(N):
    ladder(N, energy=2.2)
    b, t = column(0, 420, 0, 7, 7)
    P = man("77_02", N, 2.0, 200, (-1.9, -5.4), look=None) if False else Person("Man", "tshirt")
    P.mocap("77_02", 1, N + 2, start=2.0, face=192, at=(-1.4, -5.6), look=lambda f: ((0.5, 0, 14), min(1, f / 26)))
    for z, n, s in ((40, 14, 5.0), (76, 16, 7), (125, 18, 11), (190, 20, 17), (270, 18, 24)):
        puffs(n, (-60, 60, 8, 60), z, s, None, int(z))
        puffs(4, (-44, -12, -8, 4), z, s * 0.8, None, int(z) + 1)
        puffs(4, (12, 44, -8, 4), z, s * 0.8, None, int(z) + 2)
    cam([(1, (-3.0, -11.0, 1.1), (-0.6, 0, 3.3)), (int(N * 0.36), (-3.6, -12.5, 2.2), (-0.4, 0, 9.5)), (N, (-8.5, -21, 60), (0, 0, 112))], 24, "s")


def statue(N, name="", at=None):
    ladder(N, sun=(50, 0, -48))
    bz = _bronze()
    P = Person("St", "suit", hair_style="short")
    P.mocap("77_02", 1, 2, start=2.0, face=8, at=(0, 0), z=2.62,
            ik={"R": lambda f: ((-0.26, -0.34, 3.78), 1.0, (0.2, -0.9, 0.35), (0.3, 0.3, 0.9)), "L": lambda f: ((0.30, -0.02, 3.62), 1.0, (-0.55, -0.4, -0.7), (-0.8, 0.5, 0.2))}, look=lambda f: ((-3.0, -9, 5.4), 0.8))
    bronze(P, bz)
    sword((0.36, 0.06, 3.50), bz)
    pedestal((0, 0, 0), 2.6, 1.35, plaque="")
    for x, y, s in ((-7, 9, 1.3), (8, 10, 1.5), (13, 14, 1.6), (-13, 13, 1.4)):
        tree_round((x, y, 0), s, int(abs(x)))
    cam([(1, (-1.9, -5.4, 0.9), (0, 0, 2.95)), (N, (1.0, -5.1, 1.15), (0, 0, 3.15))], 30, "s")


def _bronze():
    return _mat("Bronze", lambda: noise_mat("Bronze", (0.20, 0.14, 0.085), (0.42, 0.29, 0.16), 3.2, 0.36, 0.5, 0.15, 40, metal=0.92, dist=0.004))


def bronze(P, m):
    for o in P.parts:
        if any(k in o.name for k in ("strands", "lash")):
            o.hide_render = True
        for i in range(len(o.data.materials)):
            o.data.materials[i] = m


def sword(loc, m, rot=(18, 10, 0)):
    e = empty(loc, "Sword")
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    cyl(0.017, 0.86, (0, 0, -0.45), m, parent=e, n=12, r2=0.024)
    cyl(0.016, 0.13, (0, 0, 0.06), m, parent=e, n=12)
    sphere(0.028, (0, 0, 0.14), m, e, 12)
    tube([(0.0, -0.05, 0.12), (0.0, -0.07, 0.05), (0, -0.05, -0.01), (0, 0.05, -0.01)], 0.007, m, e, 8)


def row(N):
    ladder(N)
    keys = ["choc", "toilet", "boxes", "cash", "dia", "frame", "keyb", "truck", "coin", "shoe"]
    for i, k in enumerate(keys):
        item(k, empty((3.2 + i * 3.3, 0.6, 0), k))
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("104_19", 1, N + 2, start=0.4, face=90, at=(0.2, -0.9), look=lambda f: ((3.2 + f * 0.05, 0.6, 0.9), 0.55))
    cam([(1, (-1.6, -5.6, 1.7), (1.9, 0.2, 1.0)), (N, (11.5, -8.4, 2.6), (15.5, 0.6, 0.9))], 30, "s")


def stairs(N):
    ladder(N, sun=(48, 0, -34))
    for i, k in enumerate(ORDER):
        f0 = 4 + i * 5.2
        b, t = column(X[k], HT[k] if k != "keyb" else 5.3, 0, CW, CW, LAB[k] if i < 4 else None, int(f0), dur=26, lab_h=labh(k))
        if k == "koh":
            q = text("?", (0, 0.1, 0.1), 2.6, G(), ext=0.12, parent=t)
        else:
            it = item(k, t)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("143_25", 1, N + 2, start=0.4, face=20, at=(-2.1, -0.5), look=lambda f: ((20, -4, 6), ease((f - 60) / 24, "s") * 0.9))
    cam([(1, (0.5, -8.5, 2.0), (1.4, 0, 1.2)), (int(N * 0.42), (9, -20, 4.2), (13, 0, 3.0)), (N, (17.5, -45, 11.5), (25.2, 0, 6.0))], 31, "s")


def _studio(N, tgt=(0, 0, 0.6), key=900, rim=500, col=(1, 0.97, 0.92), rough=0.35):
    studio(N, rough=rough)
    light("SPOT", (0.6, -2.2, 5.2), key, 0.35, col, tgt, 34, 0.8)
    light("AREA", (-3.2, 2.2, 2.6), rim, 1.4, (0.62, 0.78, 1.0), tgt)
    light("AREA", (3.4, 1.8, 2.2), rim * 0.7, 1.2, (1.0, 0.85, 0.65), tgt)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.55, 0.35, 0.75


def h_toilet(N):
    _studio(N, (0, 0, 0.55), 1300, 420)
    t = toilet((0, 0, 0.12), 0, 1.5, fine=True)
    cyl(0.72, 0.12, (0, 0.1, 0.06), M("Turn", (0.05, 0.05, 0.055), 0.25, coat=0.5), bevel=0.02, n=72)
    anim(t, "rotation_euler", lambda f: (0, 0, math.radians(-38 + 62 * f / N)))
    light("AREA", (0, -4.5, 3.0), 160, 3.0, (1, 0.95, 0.85), (0, 0, 0.6))
    cam([(1, (0.25, -4.6, 1.75), (0, 0.05, 0.72)), (N, (0.0, -3.9, 1.6), (0, 0.05, 0.75))], 40, "s")


def h_cop(N):
    _studio(N, (0, 0, 1.4), 1500, 260)
    P = Person("Cop", "police", hair="black", beard="moustache", fingers=0.04)

    def rh(f):
        k = ease((f - 7) / 9, "back") if f > 7 else 0.0
        return lerp((-0.30, -0.02, 0.95), (-0.245, -0.205, 1.655), k), 1.0, lerp((0.0, -0.1, -1.0), (0.80, 0.22, 0.42), k), lerp((0.9, 0.2, 0.0), (0.25, -0.45, -0.85), k), lerp((-0.3, 0.8, -0.4), (-1.0, -0.15, -0.25), k)
    P.mocap("77_02", 1, N + 2, start=3.0, face=-16, at=(0, 0), look=lambda f: ((-0.3, -4, 1.62), 0.9),
            ik={"R": rh})
    P.blink([26])
    light("AREA", (0.9, -3.6, 1.7), 70, 1.6, (1.0, 0.95, 0.9), (0, 0, 1.5))
    for k, (x, c) in enumerate(((-2.8, (1, 0.05, 0.03)), (2.8, (0.05, 0.18, 1.0)))):
        L_ = light("AREA", (x, 0.5, 1.8), 0, 1.0, c, (0, 0, 1.4))
        anim(L_.data, "energy", lambda f: 900 * (0.5 + 0.5 * math.cos(2 * math.pi * f / 16 + math.pi * k)) ** 2)
    cam([(1, (-0.25, -3.1, 1.62), (0, 0, 1.45)), (N, (-0.12, -2.5, 1.62), (0, 0, 1.53))], 42, "s")


def h_sandw(N):
    _studio(N, (0, 0, 0.35), 440, 230)
    e = root((0, 0, 0.02), 0, 1, None, "SwR")
    sandwich((0, 0, 0.02), 0, 7.5, True, e)
    cyl(0.78, 0.05, (0, 0, 0.0), M("Plate", (0.93, 0.93, 0.92), 0.15, coat=0.8), parent=e, bevel=0.02, n=72)
    anim(e, "rotation_euler", lambda f: (0, 0, math.radians(-152 + 52 * f / N)))
    tag_yellow("7", (0.98, -0.55, 0), 3.6, -14)
    cam([(1, (0.1, -3.6, 1.55), (0.12, 0, 0.26)), (N, (0.05, -2.95, 1.25), (0.10, 0, 0.27))], 42, "s")


def h_top(N):
    ladder(N, energy=2.2)
    column(0, 62, 0, 5.4, 5.4)
    for i, (x, h) in enumerate(((-7.5, 44), (-15, 33), (-22.5, 24))):
        column(x, h, 0, 5.4, 5.4)
    q = text("?", (0, 0, 62.15), 6.4, G(), ext=0.35)
    light("POINT", (0, -3.5, 66), 5200, 0.6, (1, 0.78, 0.35))
    puffs(34, (-75, 75, 6, 75), 52, 7.0, None, 5)
    puffs(6, (-34, -8.5, -9, 4), 51, 4.2, None, 6)
    puffs(6, (8.5, 34, -9, 4), 52, 4.2, None, 7)
    cam([(1, (-7, -26, 27), (-2, 0, 36)), (N, (-5.4, -21, 67.5), (0, 0, 64.6))], 28, "s")


SCENES = {"choc": choc, "push1b": push1b, "tower64": tower64, "statue": statue, "row": row, "stairs": stairs,
          "h_toilet": h_toilet, "h_cop": h_cop, "h_sandw": h_sandw, "h_top": h_top}
