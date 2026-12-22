"""Hatton Garden, Easter 2015."""
from lad import *
from pr2 import _mat
from s_hook import _studio, lerp

DARKC = lambda: _mat("ConcD", lambda: noise_mat("ConcD", (0.26, 0.26, 0.26), (0.40, 0.39, 0.38), 2.0, 0.9, 0.15, 0.4, 26, dist=0.012))  # noqa: E731
FLOORC = lambda: _mat("FlC", lambda: noise_mat("FlC", (0.20, 0.20, 0.205), (0.30, 0.30, 0.30), 1.6, 0.42, 0.3, 0.2, 30, dist=0.006, coat=0.25))  # noqa: E731


def dark(N, amb=0.10, col=(0.55, 0.66, 0.95), vig=0.55, bloom=0.4, exp=1.15):
    sc = reset(N)
    world((0.012, 0.013, 0.018), (0.012, 0.013, 0.018), amb, col, 1.0)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"], S["look_exp"] = vig, bloom, 0.8, exp
    return sc


def lamp(loc, w=1.1, power=70, col=(0.85, 0.93, 1.0), em=7, rz=0, flick=None):
    """fluorescent tube on the ceiling"""
    e = root(loc, rz)
    box((w + 0.1, 0.16, 0.05), (0, 0, 0.05), M("LmpB", (0.75, 0.76, 0.78), 0.5), 0.01, parent=e)
    m = emit("Tube", col, em) if flick else EM("TubeE", col, em)
    box((w, 0.05, 0.04), (0, 0, 0), m, 0.015, parent=e)
    L_ = light("AREA", (loc[0], loc[1], loc[2] - 0.06), power, w, col, None, size_y=0.15)
    L_.rotation_euler.z = math.radians(rz)
    if flick:
        s = m.node_tree.nodes["Emission"].inputs[1]
        anim(L_.data, "energy", lambda f: power * flick(f))
        anim(s, "default_value", lambda f: em * flick(f))
    return e


def zeros(N):
    lad(N, "choc", ["choc", "toilet", "boxes"], ("toilet", 5), dur=22)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=6.0, face=48, at=(-0.55, -0.5), z=HT["choc"], look=lambda f: ((5, 0, 0.8 + 1.6 * ease((f - 5) / 22)), 0.95))
    P.blink([33])
    track("top", S["lad"]["toilet"][1], (0, 0, 1.7))
    cam([(1, (1.6, -8.6, 2.0), (2.5, 0, 1.25)), (N, (2.6, -8.0, 2.3), (3.3, 0, 1.6))], 34, "s")


def hg_sneak(N):
    dark(N, 0.07)
    w, h = 2.7, 2.6
    box((w + 0.4, 18, 0.2), (0, 3, -0.1), FLOORC(), 0)
    for sx in (-1, 1):
        box((0.2, 18, h), (sx * (w / 2 + 0.1), 3, h / 2), DARKC(), 0)
        box((0.02, 18, 0.9), (sx * (w / 2 - 0.005), 3, 0.45), M("PaintB", (0.16, 0.22, 0.24), 0.5), 0)
    box((w + 0.4, 18, 0.2), (0, 3, h + 0.1), DARKC(), 0)
    box((w, 0.2, h), (0, 10.5, h / 2), DARKC(), 0)
    for x, r_, c in ((-1.05, 0.07, (0.62, 0.10, 0.08)), (-0.86, 0.045, (0.55, 0.56, 0.58)), (1.08, 0.055, (0.60, 0.50, 0.18)), (0.94, 0.03, (0.55, 0.56, 0.58))):
        cyl(r_, 18, (x, 3, h - 0.16), M(f"Pipe{c}", c, 0.35, coat=0.3), (90, 0, 0), n=16)
        for y in range(-4, 12, 3):
            cyl(r_ * 1.35, 0.06, (x, y, h - 0.16), M(f"Pipe{c}", c, 0.35, coat=0.3), (90, 0, 0), n=16)
    for y in (0.5, 5.0, 9.4):
        lamp((0, y, h - 0.06), 0.9, 16 if y < 9 else 30, (0.70, 1.0, 0.80), 4 if y < 9 else 6, 90)
    box((1.0, 0.06, 2.05), (0, 10.38, 1.02), M("DoorG", (0.24, 0.30, 0.33), 0.4), 0.01)
    for i, (x, y, st, sp, kw) in enumerate(((-0.42, 1.7, 0.6, 0.030, {}), (0.48, 2.7, 2.2, 0.029, {"skin": "tan"}), (-0.30, 4.0, 4.0, 0.030, {"belly": 0.7, "scale": 0.97}))):
        P = Person(f"T{i}", "thief", fingers=0.75, **kw)
        side = "R" if i != 1 else "L"
        sx = -1 if side == "R" else 1
        aim_ = lambda f, i=i: (0.7 * math.sin(f / 12 + i * 2.1), -1, 0.10 * math.sin(f / 9 + i))  # noqa: E731
        P.mocap("104_35", 1, N + 2, start=st, face=0, at=(x, y), inplace=True, speed=0.9,
                look=lambda f, i=i, x=x, y=y: ((x + 3 * aim_(f)[0], y - 6, 1.35), 0.7),
                ik={side: lambda f, i=i, x=x, y=y, sx=sx: ((x + sx * 0.20, y - 0.40, 1.24), 1.0, (aim_(f)[0] * 0.35, -1.0, -0.13 + aim_(f)[2]), (-sx, 0, 0))})
        anim(P.ob, "location", lambda f, P=P, x=x, y=y, sp=sp: (x, y - sp * f, P.ob.location.z))
        e = empty((0, 0, 0), "TorchG")
        m = M("TorchM", (0.05, 0.05, 0.055), 0.4, 0.5, 0.4)
        cyl(0.017, 0.17, (0, 0, 0), m, (90, 0, 0), e, 18)
        cyl(0.028, 0.05, (0, 0.10, 0), m, (90, 0, 0), e, 18)
        cyl(0.024, 0.004, (0, 0.127, 0), EM("TorchL", (1.0, 0.93, 0.78), 60), (90, 0, 0), e, 18)
        L_ = light("SPOT", (0, 0.14, 0), 520, 0.03, (1.0, 0.93, 0.78), None, 40, 0.5)
        L_.parent = e
        L_.rotation_euler = (math.radians(90), 0, 0)
        P.grip(e, side, (0.03, 0.10, 0.0), (0, 0, 0))
    light("AREA", (0, -5.2, 2.2), 26, 1.6, (0.6, 0.75, 1.0), (0, 2, 1.2))
    S["look_exp"] = 1.35
    cam([(1, (0.55, -3.2, 1.45), (0.05, 2, 1.15)), (N, (0.35, -5.0, 1.55), (0.05, 2, 1.10))], 27, "s")


def hg_vault(N):
    dark(N, 0.16, (0.7, 0.8, 1.0))
    box((22, 9, 0.2), (3, -3, -0.1), FLOORC(), 0)
    box((22, 0.5, 4.2), (3, 0.38, 2.1), DARKC(), 0)
    vd = vault_door((0, 0.02, 1.42), 0, 1.15)
    L1 = light("SPOT", (-0.6, -4.2, 4.6), 900, 0.3, (1, 0.96, 0.9), (0, 0, 1.4), 40, 0.7)
    L2 = light("SPOT", (4.4, -4.0, 4.6), 0, 0.3, (1, 0.93, 0.82), (3.6, 0, 1.3), 34, 0.7)
    anim(L1.data, "energy", lambda f: 1100 * (1 - 0.75 * ease((f - 26) / 12, "s")))
    anim(L2.data, "energy", lambda f: 1300 * ease((f - 24) / 12, "s"))
    light("AREA", (1.5, -5.5, 3.5), 60, 3.0, (0.6, 0.75, 1.0), (1.5, 0, 1.3))
    ch = EM("Chalk", (0.97, 0.97, 0.92), 0.8)
    pts = []
    for k in range(3):
        for a in np.linspace(0, 2 * math.pi, 40, endpoint=False):
            x, z = (k - 1) * 0.30 + 0.21 * math.cos(a), 0.21 * math.sin(a)
            if all(abs(j - k) != 1 or math.hypot(x - (j - 1) * 0.30, z) > 0.205 for j in range(3)):
                pts.append((x, z))
    for i, (x, z) in enumerate(pts):
        if i % 3 < 2:
            o = box((0.03, 0.006, 0.014), (3.55 + x, 0.122, 1.32 + z), ch, 0, (0, -math.degrees(math.atan2(z, x - round(x / 0.3) * 0.3)) + 90, 0))
            show(o, 22 + int(i * 0.18))
    P = Person("W", "worker", skin="light", hair="grey", belly=0.8, fingers=0.4)
    P.mocap("77_02", 1, N + 2, start=2.0, face=128, at=(4.62, -0.62), look=lambda f: ((3.5, 0.1, 1.35), 0.95),
            ik={"L": lambda f: ((4.02, -0.10, 1.38 + 0.03 * math.sin(f / 3)), 1.0, (-0.7, 0.55, 0.15), (0.2, 0.9, 0.1))})
    drill_rig((2.2, -1.5, 0), -28)
    track("door", (0, -0.1, 1.42))
    cam([(1, (0.35, -4.6, 1.6), (0.0, 0, 1.38)), (18, (0.45, -4.3, 1.55), (0.1, 0, 1.38)), (N, (3.2, -3.7, 1.5), (3.62, 0, 1.30))], 30, "s")


def hg_drill(N):
    dark(N, 0.22, (0.75, 0.84, 1.0), exp=1.1)
    x0 = 0.02
    cc = _mat("ConcS", lambda: noise_mat("ConcS", (0.44, 0.43, 0.41), (0.66, 0.64, 0.60), 14, 0.95, 0.1, 0.8, 30, dist=0.02, lo=0.42, hi=0.6))
    box((6, 0.5, 3.0), (x0 + 3, 0.25, 1.5), DARKC(), 0)
    box((0.012, 0.5, 3.0), (x0 - 0.004, 0.25, 1.5), cc, 0)
    st = _mat("Rust", lambda: flat_mat("Rust", (0.45, 0.24, 0.14), 0.7, 0.4, metal=0.6))
    for z in np.arange(0.2, 3.0, 0.32):
        for y in (0.10, 0.40):
            cyl(0.013, 0.03, (x0 - 0.012, y, z), st, (0, 90, 0), n=12)
    box((12, 5, 0.2), (3.0, -2.5, -0.1), FLOORC(), 0)
    box((12, 5, 0.2), (3.0, 3.0, -0.1), checker("VaF", (0.55, 0.56, 0.58), (0.40, 0.41, 0.44), 0.6, 0.25, 0), 0)
    deposit_wall((3.6, 2.3, 0.10), 12, 16, 0.30, 0.17, None, -90, {(3, 5): 100, (8, 9): 80})
    box((0.3, 9, 3.4), (4.4, -2.2, 1.7), DARKC(), 0)
    box((6, 0.3, 3.4), (3, 4.4, 1.7), DARKC(), 0)
    lamp((1.6, -1.9, 2.75), 1.1, 120, (1.0, 0.93, 0.80), 7)
    lamp((1.6, 2.2, 2.75), 1.1, 90, (0.80, 0.90, 1.0), 7)
    light("AREA", (-3.8, 0.2, 2.6), 90, 2.4, (0.95, 0.97, 1.0), (0, 0.2, 1.3))
    d = drill_rig((0, -0.86, 0), 0)
    hd, bt = bpy.data.objects[d["head"]], bpy.data.objects[d["bit"]]
    yb = lambda f: -0.02 + 0.64 * ease((f - 6) / 74, "lin")  # noqa: E731
    jit = lambda f: 0.004 * math.sin(f * 2.7) * (f < 82)  # noqa: E731
    anim(hd, "location", lambda f: (jit(f), yb(f) + 0.0, 1.42 + 0.003 * math.sin(f * 3.1)))
    anim(bt, "rotation_euler", lambda f: (0, f * 0.9, 0))
    # hole that grows with the bit on the cut face
    hl = box((0.014, 1.0, 0.262), (x0 - 0.012, 0, 1.42), M("HoleD", (0.05, 0.05, 0.05), 0.9), 0, origin="c")
    anim(hl, "scale", lambda f: (1, max(1e-3, min(0.5, yb(f) - 0.735 + 0.86 + 0.0)), 1))
    tipy = lambda f: -0.86 + yb(f) + 0.74  # noqa: E731
    anim(hl, "scale", lambda f: (1, max(1e-3, min(0.5, tipy(f))), 1))
    anim(hl, "location", lambda f: (x0 - 0.012, max(0.0, min(0.5, tipy(f))) / 2, 1.42))
    plume((0, 0, 0), (-0.5, -0.7, 0.35), 0.9, 0.16, 26, 12, 84, (0.70, 0.68, 0.64), 2.6, 3, 0.35, 0.6, lambda f: (-0.10, max(-0.05, min(0.5, tipy(f)) - 0.02), 1.42))
    # the core pops out on the vault side
    cr = cyl(0.115, 0.30, (0, 0.64, 1.42), cc, (90, 0, 0), n=36)
    b0 = 80
    anim(cr, "location", lambda f: (0.0, 0.40 + 0.55 * max(0, f - b0) / 12, max(0.115, 1.42 - 4.9 * (max(0, f - b0) / 24) ** 2)))
    show(cr, b0)
    P = Person("W", "worker", skin="light", hair="grey", belly=0.8, beard="full", fingers=0.75)
    P.mocap("77_02", 1, N + 2, start=2.0, face=176, at=(0.16, -1.88), look=lambda f: ((0.0, 0.0, 1.30), 0.9), inplace=True,
            ik={"L": lambda f: ((-0.10 + jit(f), -1.50, 1.44), 1.0, (0.10, 1.0, 0.05), (0.95, -0.1, -0.1)),
                "R": lambda f: ((0.13 + jit(f), -1.36, 1.55), 1.0, (-0.30, 0.90, -0.15), (-0.1, -0.1, -0.95))})
    anim(P.ob, "location", lambda f: (0.16, -1.88 + yb(f), P.ob.location.z))
    track("w0", (x0 - 0.01, 0.0, 2.05))
    track("w1", (x0 - 0.01, 0.5, 2.05))
    cam([(1, (-3.7, -1.5, 1.75), (0.1, -0.45, 1.28)), (N, (-3.3, 0.25, 1.72), (0.1, 0.12, 1.32))], 34, "s")


def _wall_hole(outline, w, h, t, mat, inner, loc=(0, 0, 0), z0=0.0):
    """wall slab w x h x t (facing -y) with an opening; outline = points (x, z) around (0, zc), counter-clockwise"""
    n = len(outline)
    cx, cz = sum(p[0] for p in outline) / n, sum(p[1] for p in outline) / n
    V, F, I = [], [], []
    out = []
    for x, z in outline:
        a = math.atan2(z - cz, x - cx)
        dx, dz = math.cos(a), math.sin(a)
        k = min((w / 2 - cx * (1 if dx > 0 else -1)) / abs(dx) if abs(dx) > 1e-6 else 1e9, ((h - cz) if dz > 0 else (cz - z0)) / abs(dz) if abs(dz) > 1e-6 else 1e9)
        out.append((cx + dx * k, cz + dz * k))
    for y in (0, t):
        V += [(x, y, z) for x, z in outline] + [(x, y, z) for x, z in out]
    for j in range(n):
        q = (j + 1) % n
        F += [(j, n + j, n + q, q), (2 * n + j, 2 * n + q, 3 * n + q, 3 * n + j), (j, q, 2 * n + q, 2 * n + j)]
        I += [0, 0, 1]
    return mesh("WallH", V, F, None, loc, False, None, mats=[mat, inner], idx=I)


def hg_crawl(N):
    dark(N, 0.10, exp=1.2)
    cc = _mat("ConcS", lambda: noise_mat("ConcS", (0.44, 0.43, 0.41), (0.66, 0.64, 0.60), 14, 0.95, 0.1, 0.8, 30, dist=0.02, lo=0.42, hi=0.6))
    # three overlapping drill holes, sill just above the floor
    ol = []
    r_, dx, zc = 0.40, 0.42, 0.42
    for a in np.linspace(0, 2 * math.pi, 120, endpoint=False):
        # ray cast from the centre to the union of three circles
        c, s_ = math.cos(a), math.sin(a)
        best = 0
        for k in (-1, 0, 1):
            b = c * k * dx
            disc = b * b - (k * dx) ** 2 + r_ * r_
            if disc >= 0:
                best = max(best, b + math.sqrt(disc))
        ol.append((best * c, zc + best * s_))
    _wall_hole(ol, 9.0, 3.2, 0.5, DARKC(), cc, (0, 0, 0))
    box((9, 7, 0.2), (0, -3.5, -0.1), checker("VaF", (0.55, 0.56, 0.58), (0.40, 0.41, 0.44), 0.6, 0.25, 0), 0)
    box((9, 5, 0.2), (0, 3.0, -0.1), FLOORC(), 0)
    light("SPOT", (-1.6, 3.2, 2.6), 420, 0.5, (1.0, 0.86, 0.62), (0, 0.4, 0.2), 60, 0.6)
    light("SPOT", (0.9, -3.4, 2.7), 420, 0.3, (0.92, 0.96, 1.0), (0, 0, 0.45), 40, 0.8)
    light("AREA", (-2.6, -3.2, 2.9), 100, 1.6, (0.66, 0.80, 1.0), (0, -0.5, 0.3))
    light("AREA", (2.8, -2.4, 2.6), 60, 1.4, (0.85, 0.92, 1.0), (0, -0.5, 0.3))
    deposit_wall((-3.05, -1.1, 0.05), 6, 12, 0.36, 0.2, None, 62)
    deposit_wall((3.05, -1.1, 0.05), 6, 12, 0.36, 0.2, None, -62)
    P = Person("T", "thief", fingers=0.25)
    P.mocap("111_03", 1, N + 2, start=2.0, speed=1.5, face=0, at=(0.0, 0.42), look=lambda f: ((0.1, -4, 0.75), 0.8))
    rnd = random.Random(3)
    for k in range(22):
        s = rnd.uniform(0.03, 0.10)
        box((s, s * 0.8, s * 0.7), (rnd.uniform(-1.0, 1.0), rnd.uniform(-0.75, -0.05), s * 0.3), cc, s * 0.2, (rnd.uniform(0, 40), rnd.uniform(0, 40), rnd.uniform(0, 180)))
    plume((0, -0.1, 0.3), (0, -0.5, 0.25), 0.25, 0.5, 40, 1, None, (0.62, 0.60, 0.58), 1.8, 8, 0.4, 0.12)
    cam([(1, (0.95, -3.9, 0.95), (0, 0, 0.62)), (N, (0.65, -3.4, 0.85), (0, -0.2, 0.55))], 30, "s")


def hg_boxes(N):
    dark(N, 0.16, (0.8, 0.88, 1.0))
    nx, nz = 16, 9
    ids = [(i, j) for i in range(nx) for j in range(nz)]
    rnd = random.Random(12)
    rnd.shuffle(ids)
    deposit_wall((0, 0, 0.12), nx, nz, 0.34, 0.24, None, 0)
    for k, ij in enumerate(ids[:73]):
        f0 = 4 + (k / 73) ** 0.75 * 34
        an = rnd.uniform(75, 118)
        e = S["doors"][ij]
        anim(e, "rotation_euler", lambda f: (0, 0, -math.radians(an) * ease((f - f0) / 9, "back")), max(1, int(f0) - 1), int(f0) + 10)
    box((12, 9, 0.2), (0, -4, -0.1), checker("VaF", (0.55, 0.56, 0.58), (0.40, 0.41, 0.44), 0.6, 0.18, 0), 0)
    box((12, 0.3, 3.4), (0, 0.65, 1.7), DARKC(), 0)
    lamp((-1.6, -1.7, 3.0), 1.3, 130, (0.92, 0.96, 1.0), 7)
    lamp((1.6, -1.7, 3.0), 1.3, 130, (0.92, 0.96, 1.0), 7)
    light("AREA", (0, -5.0, 2.8), 120, 3.0, (0.9, 0.95, 1.0), (0, 0, 1.1))
    for i in range(16):
        s = rnd.uniform(0.9, 1.4)
        a = (rnd.uniform(-2.4, 2.4), rnd.uniform(-1.1, -0.35), 0.0)
        if i % 4 == 0:
            diamond((a[0], a[1], 0.03), 0.05, (40, 0, rnd.uniform(0, 360)), None, i)
        else:
            box((0.30, 0.42, 0.10), (a[0], a[1], 0.05), ST(0.35), 0.01, (0, 0, rnd.uniform(0, 180))) if i % 4 == 1 else bundle(a, rnd.uniform(0, 180), s)
    for sx, clip, st in ((-1, "79_25", 1.0), (1, "77_26", 2.0)):
        P = Person(f"T{sx}", "thief", fingers=0.3)
        P.mocap("77_02", 1, N + 2, start=3.0 + sx, face=180 + 14 * sx, at=(sx * 1.45, -0.72), look=lambda f, sx=sx: ((sx * 1.2, 0, 1.25 + 0.2 * math.sin(f / 9)), 0.9),
                ik={"R": lambda f, sx=sx: ((sx * 1.45 + 0.20, -0.22 - 0.10 * math.sin(f / 4.5), 1.28 + 0.05 * math.sin(f / 7)), 1.0, (0, 1, 0.1), (-0.8, 0, -0.5)),
                    "L": lambda f, sx=sx: ((sx * 1.45 - 0.22, -0.20 + 0.10 * math.sin(f / 4.5), 1.16), 1.0, (0, 1, 0.1), (0.8, 0, -0.5))})
    cash_bag((-0.1, -1.0, 0), 1.35, None, 2)
    cam([(1, (0.5, -6.0, 1.7), (0.0, 0, 1.25)), (N, (0.0, -5.0, 1.6), (0, 0, 1.2))], 31, "s")


def hg_gems(N):
    _studio(N, (0, 0, 0.35), 1500, 380)
    light("AREA", (0, -4.2, 2.8), 150, 2.6, (1, 0.96, 0.9), (0, 0, 0.4))
    cyl(1.25, 0.08, (0, 0, 0.04), M("Turn", (0.05, 0.05, 0.055), 0.25, coat=0.5), bevel=0.015, n=72)
    b = cash_bag((0, 0.10, 0.08), 2.6, None, 0)
    b.rotation_euler.z = math.radians(6)
    rnd = random.Random(4)
    top = 0.96

    def drop(o, f0, x, y, z, rest, spin=1.0, life=13):
        r0 = [rnd.uniform(-3, 3) * spin for _ in range(3)]

        def loc(f):
            t = max(0, f - f0) / life
            if t < 1:
                return (x * 1.0, y, z + 2.3 * (1 - t * t))
            u = (f - f0 - life) / 24
            return (x, y, z + max(0, 0.5 * u - 4.9 * u * u) * 0.35)
        anim(o, "location", loc, max(1, f0 - 1), min(N + 2, f0 + life + 6))
        anim(o, "rotation_euler", lambda f: tuple(a + b_ * max(0, 1 - max(0, f - f0) / life) for a, b_ in zip(rest, r0)), max(1, f0 - 1), min(N + 2, f0 + life + 2))
        show(o, f0)
    # jewels on "jewels", bars on "gold", bundles on "cash"
    cols = ((0.9, 0.95, 1.0), (0.95, 0.10, 0.20), (0.10, 0.65, 0.30), (0.15, 0.30, 0.95), (0.9, 0.95, 1.0))
    for k in range(34):
        a, d = rnd.uniform(0, 6.283), rnd.uniform(0.0, 1.0) ** 0.5
        s = rnd.uniform(0.05, 0.12)
        out = k % 3 == 0
        p = (d * 0.42 * math.cos(a), 0.10 + d * 0.16 * math.sin(a), top + 0.02 * (k % 5)) if not out else (rnd.uniform(0.75, 1.1) * math.cos(a), rnd.uniform(0.6, 0.95) * -abs(math.sin(a)), 0.08 + s * 0.6)
        o = diamond((0, 0, 0), s, (0, 0, 0), None, k, cols[k % 5])
        drop(o, 38 + int(k * 0.62), *p, (math.radians(rnd.choice((-42, 42))), 0, rnd.uniform(0, 6)))
    for k in range(9):
        o = gold_bar((0, 0, 0), 0, 1.55)
        x, y = ((-0.80, -0.55), (-0.38, -0.70), (0.10, -0.74), (0.58, -0.66), (0.92, -0.42), (-0.60, -0.60), (-0.12, -0.72), (0.36, -0.70), (0.12, -0.72))[k]
        z = 0.08 + (0 if k < 5 else (0.075 if k < 8 else 0.15))
        drop(o, 58 + k * 2, x, y, z, (0, 0, rnd.uniform(-0.35, 0.35)), 0.3, 11)
    for k in range(20):
        a, d = rnd.uniform(0, 6.283), rnd.uniform(0, 1) ** 0.5
        o = bundle((0, 0, 0), 0, 2.0)
        drop(o, 72 + int(k * 0.8), d * 0.45 * math.cos(a), 0.10 + d * 0.17 * math.sin(a), top + 0.03 + 0.012 * k, (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 6)), 0.6, 12)
    sparkle((0.2, -0.75, 0.32), 0.25, 82, 14)
    sparkle((-0.55, -0.70, 0.25), 0.2, 92, 14)
    track("bag", (0, 0, 1.7))
    cam([(1, (0.5, -4.7, 1.9), (0, 0.0, 0.80)), (N, (-0.5, -4.0, 1.55), (0, 0, 0.74))], 38, "s")


def _lineup(N):
    reset(N)
    world((0.5, 0.5, 0.5), (0.5, 0.5, 0.5), 0.30, (0.95, 0.97, 1.0), 1.0)
    wl = M("LuW", (0.80, 0.80, 0.77), 0.9, 0.1)
    box((9, 0.1, 3.2), (0, 0.60, 1.6), wl, 0)
    box((9, 5, 0.1), (0, -1.9, -0.05), M("LuF", (0.42, 0.42, 0.43), 0.35, coat=0.2), 0)
    ln = M("LuL", (0.10, 0.10, 0.11), 0.8)
    for k in range(9):
        z = 0.80 + 0.15 * k
        box((9, 0.006, 0.010 if k % 2 else 0.018), (0, 0.546, z), ln, 0)
        if k % 2 == 0:
            for x in (-2.55, 2.55):
                text(str(int(round(z * 39.37 / 12 * 1))) + "'" + str(int(round(z * 39.37)) % 12) + '"', (x, 0.540, z + 0.02), 0.095, ln, ext=0.001)
    light("AREA", (0, -3.2, 3.6), 260, 3.2, (1.0, 0.97, 0.92), (0, 0.2, 1.2))
    light("AREA", (-3.4, -1.5, 2.8), 70, 1.4, (0.85, 0.92, 1.0), (0, 0.2, 1.2))
    S["look_vig"], S["look_sat"], S["look_con"] = 0.55, 0.92, 1.05


def _cane(P, x, y, f=None):
    w = wood("Cane", (0.20, 0.11, 0.06), (0.34, 0.20, 0.11), 0.35, 0.5)
    pts = [(0, 0, 0), (0, 0, 0.80)] + [(0.0, -0.05 + 0.05 * math.cos(a), 0.80 + 0.05 * math.sin(a)) for a in np.linspace(0.3, math.pi, 8)]
    tube(pts, 0.012, w, None, 10, loc=(x, y, 0))


def _gang(N, only=None):
    G4 = [("Old1", "cardigan", -1.55, dict(hair="grey", hair_style="receding", belly=0.9, scale=0.95), "77_02", 3.0),
          ("Old2", "suit", -0.52, dict(hair="grey", hair_style="short", glasses=True, beard="full", scale=0.99), "77_02", 9.0),
          ("Old3", "cardigan", 0.52, dict(hair="grey", hair_style="receding", glasses=True, scale=0.93, top=("jacket", (0.24, 0.30, 0.36)), pants=(0.36, 0.33, 0.28)), "77_02", 15.0),
          ("Old4", "gardener", 1.55, dict(hair="darkgrey", hair_style="short", beard="moustache", belly=0.6, hat="flatcap", top=("long", (0.30, 0.20, 0.17)), pants=(0.22, 0.22, 0.25)), "77_02", 21.0)]
    out = []
    for k, (nm, of, x, kw, clip, st) in enumerate(G4):
        if only is not None and k != only:
            continue
        P = Person(nm, of, fingers=0.35, **kw)
        ik = None
        if k == 2:
            ik = {"R": lambda f, x=x: ((x - 0.235, -0.30, 0.90), 1.0, (0.35, -0.75, -0.45), (0.2, -0.2, -0.95))}
            _cane(P, x - 0.19, -0.42)
        P.mocap(clip, 1, N + 2, start=st, face=(-6, 5, -4, 8)[k], at=(x, 0.0), look=lambda f, x=x, k=k: ((x * 0.6 + 0.5 * math.sin(f / 20 + k * 1.9), -4, 1.55 - 0.1 * (k == 2)), 0.8), ik=ik)
        P.blink([17 + 13 * k, 60 + 7 * k])
        out.append(P)
        track(f"h{k}", (x, 0.0, 1.95))
    return out


def hg_pens(N):
    _lineup(N)
    _gang(N)
    cam([(1, (-1.5, -4.0, 1.5), (-1.1, 0, 1.18)), (N, (0.7, -4.5, 1.5), (0.15, 0, 1.12))], 33, "s")


def hg_76(N):
    _lineup(N)
    _gang(N)
    cam([(1, (0.55, -3.5, 1.5), (0.52, 0, 1.25)), (N, (0.62, -1.75, 1.58), (0.52, 0, 1.47))], 36, "s")


def hg_caught(N):
    _studio(N, (0, 0, 0.05), 420, 120)
    box((9, 7, 0.06), (0, 0.5, -0.004), _mat("TblM", lambda: noise_mat("TblM", (0.30, 0.30, 0.32), (0.40, 0.40, 0.42), 8, 0.42, 0.5, 0.1, 60, metal=0.3)), 0.02)
    c = handcuffs((0, 0, 0), 5.2, (0, 0, 0))
    f0 = 17
    imp = f0 + 8

    def loc(f):
        if f < imp:
            t = max(0, (f - f0)) / (imp - f0)
            return (0.02, 0, 0.052 + 1.7 * (1 - t * t))
        u = (f - imp) / 24
        h = max(0, 1.15 * u - 4.9 * u * u)
        return (0.02, 0, 0.052 + h)
    anim(c, "location", loc)
    anim(c, "rotation_euler", lambda f: (math.radians(26 * max(0, 1 - max(0, f - f0) / (imp - f0))) + 0.10 * math.exp(-max(0, f - imp) / 4) * math.sin((f - imp) * 1.3) * (f >= imp), math.radians(-12 * max(0, 1 - max(0, f - f0) / (imp - f0))), math.radians(-24 + 6 * min(1, f / imp))))
    show(c, f0 - 2)
    light("SPOT", (0.5, 1.1, 3.0), 260, 0.5, (0.86, 0.92, 1.0), (0, 0.05, 0), 46, 0.6)
    for k, (x, cl) in enumerate(((-2.0, (1, 0.05, 0.03)), (2.0, (0.05, 0.18, 1.0)))):
        L_ = light("AREA", (x, 1.4, 1.5), 0, 1.0, cl, (0, 0, 0))
        anim(L_.data, "energy", lambda f: 520 * (0.5 + 0.5 * math.cos(2 * math.pi * f / 16 + math.pi * k)) ** 2)
    cam([(1, (0.35, -2.1, 1.9), (0, 0, 0.06)), (N, (0.0, -1.75, 1.6), (0, 0, 0.05))], 38, "s")
    shake(imp, 10, 0.02)


def hg_loot(N):
    lad(N, "toilet", ["choc", "toilet", "boxes"], ("boxes", 3), dur=24)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=12.0, face=42, at=(X["toilet"] - 0.75, -0.55), z=HT["toilet"], look=lambda f: ((10, 0, 2.6 + 0.6 * ease((f - 3) / 24)), 0.95))
    P.blink([40])
    track("box", S["lad"]["boxes"][1], (0, 0, 2.2))
    cam([(1, (6.0, -9.0, 2.5), (7.2, 0, 1.8)), (N, (7.2, -8.4, 2.9), (8.3, 0, 2.25))], 33, "s")


SCENES = {"zeros": zeros, "hg_sneak": hg_sneak, "hg_vault": hg_vault, "hg_drill": hg_drill, "hg_crawl": hg_crawl, "hg_boxes": hg_boxes, "hg_gems": hg_gems,
          "hg_pens": hg_pens, "hg_76": hg_76, "hg_caught": hg_caught, "hg_loot": hg_loot}
