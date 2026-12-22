"""Small thefts: the beach, the bridge."""
from lad import *
from pr2 import _mat

TX = os.path.join(R, "assets", "tex3") + "/"


def _hf(name, w, d, fn, mat, parent, n=70, z=0.0, base=None):
    """height field centred at the origin; base = skirt depth"""
    V, F = [], []
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = -w / 2 + w * i / n, -d / 2 + d * j / n
            V.append((x, y, fn(x, y)))
    for i in range(n):
        for j in range(n):
            a = i * (n + 1) + j
            F.append((a, a + n + 1, a + n + 2, a + 1))
    if base is not None:
        edge = [i * (n + 1) for i in range(n + 1)] + [n * (n + 1) + j for j in range(1, n + 1)] + [i * (n + 1) + n for i in range(n - 1, -1, -1)] + [j for j in range(n - 1, 0, -1)]
        b0 = len(V)
        V += [(V[e][0], V[e][1], base) for e in edge]
        m = len(edge)
        for k in range(m):
            F.append((edge[k], edge[(k + 1) % m], b0 + (k + 1) % m, b0 + k)[::-1])
    o = mesh(name, V, F, mat, (0, 0, z), True, parent)
    o.data.set_sharp_from_angle(angle=math.radians(50))
    return o


def beach(parent, W_=9.0, D=7.0, people=True):
    """beach diorama; returns the sand object (scale z to remove the sand)"""
    n1 = lambda x, y, s, p: math.sin(x * s + p) * math.sin(y * s * 1.13 + p * 1.7)  # noqa: E731
    sand = _mat("BSand", lambda: noise_mat("BSand", (0.93, 0.85, 0.70), (0.99, 0.94, 0.83), 5, 0.95, 0.1, 0.5, 60, dist=0.012))
    rock = _mat("BRock", lambda: noise_mat("BRock", (0.23, 0.19, 0.16), (0.42, 0.35, 0.29), 2.4, 0.95, 0.1, 1.0, 9, dist=0.08))
    shore = lambda x, y: ease((y + 1.4 + 0.35 * math.sin(x * 0.8)) / 2.6, "s")  # noqa: E731
    hs = lambda x, y: 0.10 + 0.50 * shore(x, y) + 0.030 * n1(x, y, 2.1, 1) * shore(x, y) + 0.012 * n1(x, y, 6.0, 2)  # noqa: E731
    hr = lambda x, y: 0.03 + 0.16 * shore(x, y) + (0.05 * n1(x, y, 1.7, 3) + 0.035 * n1(x, y, 4.3, 5)) * (0.15 + 0.85 * shore(x, y))  # noqa: E731
    _hf("Rock", W_ - 0.06, D - 0.06, hr, rock, parent, 60, 0, 0.0)
    s = _hf("Sand", W_, D, hs, sand, parent, 80, 0, 0.0)
    wt = water("SeaW", (0.10, 0.62, 0.66), (0.05, 0.45, 0.56), 0.06, 0.35, 2.4)
    box((W_ - 0.02, D * 0.42, 0.30), (0, -D / 2 + D * 0.21 + 0.01, 0.15), wt, 0.02, parent=parent)
    fm = M("Foam", (0.97, 0.99, 1.0), 0.9, 0.1)
    for k, off in enumerate((0.0, 0.42)):
        pts = [(x, -0.62 - off - 0.33 * math.sin(x * 0.8) + 0.05 * math.sin(x * 3.1 + k), 0.305) for x in np.linspace(-W_ / 2 + 0.05, W_ / 2 - 0.05, 60)]
        o = tube(pts, 0.045 - 0.018 * k, fm, parent, 6)
        o.scale.z = 0.35
        o.location.z = 0.305 * 0.65
        anim(o, "location", lambda f: (0, 0.07 * math.sin(f / 11 + k), 0.198))
    for x, y, q, sd in ((-3.5, 2.5, 0.86, 1), (-2.6, 2.9, 1.0, 2), (3.6, 2.6, 0.95, 5)):
        palm((x, y, 0.15), q, sd, 0.42, parent)
    if people:
        u = root((1.2, 1.0, 0.56), 0, 1, parent, "Umb")
        cyl(0.03, 2.0, (0, 0, 0.95), M("White", (0.95, 0.95, 0.95), 0.5), parent=u, n=12)
        r_, w_ = M("UmR", (0.86, 0.10, 0.10), 0.7), M("UmW", (0.96, 0.95, 0.92), 0.7)
        V, F, I = [], [], []
        for k in range(16):
            for q in range(5):
                for a in (2 * math.pi * k / 16, 2 * math.pi * (k + 1) / 16):
                    t = q / 4
                    V.append((1.15 * math.sin(t * 1.35) * math.cos(a), 1.15 * math.sin(t * 1.35) * math.sin(a), 1.98 - 0.42 * (1 - math.cos(t * 1.35)) * 1.2))
            b = k * 10
            for q in range(4):
                F.append((b + 2 * q, b + 2 * q + 1, b + 2 * q + 3, b + 2 * q + 2))
                I.append(k % 2)
        c = mesh("Canopy", V, F, None, parent=u, mats=[r_, w_], idx=I)
        c.rotation_euler.x = math.radians(9)
        for sx in (-0.75, 0.75):
            L = root((1.2 + sx, 0.75, 0.60), 0, 1, parent, "Lounger")
            box((0.62, 1.25, 0.05), (0, 0, 0.22), w_, 0.012, parent=L)
            box((0.62, 0.75, 0.05), (0, 0.86, 0.42), w_, 0.012, (32, 0, 0), L)
            for a in (-0.26, 0.26):
                for b in (-0.5, 0.5):
                    box((0.04, 0.04, 0.24), (a, b, 0.11), w_, 0.004, parent=L)
            box((0.50, 0.95, 0.03), (0, 0.05, 0.255), M("Towel", (0.10, 0.45, 0.75) if sx < 0 else (0.95, 0.62, 0.12), 0.95), 0.008, parent=L)
        sphere(0.17, (-0.6, 0.35, 0.68), M("Ball", (0.95, 0.75, 0.10), 0.4), parent)
    return s


def beach_a(N):
    ladder(N)
    f0 = 37
    e = empty((2.6, 1.6, 0), "Patch")
    beach(e)
    anim(e, "scale", lambda f: (max(1e-3, ease((f - f0) / 13, "back")),) * 3, 1, f0 + 14)
    show(e, f0)
    burst((2.6, 1.6, 0.1), f0 + 2, 26, 6.5, 0.9, 26, (0.96, 0.92, 0.84), 3, 0.25)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("18_08", 1, N + 2, start=2.0, face=10, at=(-3.6, -1.6), look=lambda f: ((2.6, 0.5, 0.8), ease((f - f0 + 2) / 8, "s") * 0.95))
    P.blink([18])
    cam([(1, (-2.7, -6.2, 1.7), (-2.3, 0, 1.15)), (int(f0 - 4), (-2.4, -6.6, 1.8), (-1.6, 0, 1.15)), (N, (-1.2, -11.6, 4.3), (0.9, 0.9, 0.75))], 33, "s")


def beach_b(N):
    ladder(N)
    e = empty((0, 0, 0), "Patch")
    s = beach(e)
    anim(s, "scale", lambda f: (1, 1, 1 - 0.90 * ease((f - 10) / (N - 22), "s")))
    for o in e.children:
        if o.name.startswith(("Umb", "Lounger", "Sph")):
            z = o.location.z
            anim(o, "location", lambda f: (o.location.x, o.location.y, z - 0.40 * ease((f - 10) / (N - 22), "s")))
            if o.name.startswith("Umb"):
                anim(o, "rotation_euler", lambda f: (0, math.radians(16) * ease((f - 50) / 30, "s"), 0))
    v = 5.2 / 24
    for k, (x0, y) in enumerate(((1.0, 5.4), (-9.5, 5.4), (-20.0, 5.4), (-30.5, 5.4))):
        t = dump_truck((0, 0, 0), 90, 0.86, ((0.92, 0.55, 0.08), (0.16, 0.36, 0.66), (0.86, 0.14, 0.10), (0.92, 0.55, 0.08))[k])
        px = lambda f: x0 + v * (f - 1) + 0.0  # noqa: E731
        anim(t, "location", lambda f: (px(f), y, 0))
        spin_wheels(t, lambda f: -v * f)
        plume((0, 0, 0), (-0.6, 0, 0.35), 0.22, 0.55, 26, 1, None, (0.93, 0.87, 0.74), 1.6, 11 + k, 0.2, 0.55, lambda b: (px(b) - 4.6, y, 0.35))
    track("sand", (0, 0.4, 0.6))
    cam([(1, (-1.8, -10.6, 3.4), (0.2, 0.8, 0.8)), (N, (3.4, -12.6, 4.4), (1.6, 1.6, 0.9))], 32, "s")


def _bank_block(x0, x1, y0, y1, h, parent=None):
    g = _mat("GrassB", lambda: noise_mat("GrassB", (0.20, 0.40, 0.11), (0.42, 0.62, 0.22), 6, 0.95, 0.1, 0.6, 60, dist=0.03))
    d = _mat("SoilB", lambda: noise_mat("SoilB", (0.33, 0.23, 0.15), (0.48, 0.35, 0.24), 3, 0.95, 0.1, 0.8, 16, dist=0.05))
    box((x1 - x0, y1 - y0, h - 0.12), ((x0 + x1) / 2, (y0 + y1) / 2, (h - 0.12) / 2), d, 0.06, parent=parent)
    box((x1 - x0 + 0.05, y1 - y0 + 0.05, 0.16), ((x0 + x1) / 2, (y0 + y1) / 2, h - 0.08), g, 0.06, parent=parent)


def _gorge():
    _bank_block(-13, -4.0, -3.4, 6, 1.3)
    _bank_block(4.0, 17, -3.4, 6, 1.3)
    box((8.4, 9.4, 0.30), (0, 1.3, 0.15), water("RivW", (0.24, 0.50, 0.55), (0.12, 0.33, 0.40), 0.08, 0.5, 1.2, 0.05), 0.02)
    for i, (x, y, s) in enumerate(((-9.6, 4.6, 0.9), (-6.6, 5.0, 0.75), (-11.6, 3.4, 0.8), (15.4, 4.9, 0.9), (13.0, 5.2, 0.7))):
        tree_round((x, y, 1.3), s, i + 2)


def bridge(N):
    ladder(N)
    _gorge()
    B = truss_bridge(9.0, 2.2, 1.6)
    up = lambda f: ease((f - 48) / 72, "s")  # noqa: E731
    cr = crane((9.4, 3.4, 1.3), 180, 0.95, 13.5, 62)
    bpy.context.view_layer.update()
    bo, tp = bpy.data.objects[cr["boom"]], bpy.data.objects[cr["tip"]]
    tr = bpy.data.objects[cr["turret"]]
    # boom tip above the bridge
    hook = empty((0, 0, 0), "Hook")
    tr.rotation_euler.z = math.radians(18)
    bpy.context.view_layer.update()
    tpw = tp.matrix_world.translation.copy()
    bx, by = tpw.x, tpw.y

    def pos(f):
        k = up(f)
        sw = 0.10 * math.sin(f / 9) * k
        return (0 + (bx - 0) * ease((f - 40) / 60, "s") + sw, 0.6 + (by - 0.6) * ease((f - 40) / 60, "s"), 1.42 + 4.3 * k)
    anim(B, "location", pos)
    anim(B, "rotation_euler", lambda f: (math.radians(1.5 * math.sin(f / 8)) * up(f), math.radians(2.2 * math.sin(f / 11 + 1)) * up(f), math.radians(14 * up(f))))
    y_ = M("CraneY", (0.95, 0.70, 0.08), 0.45, coat=0.2)
    sl = M("Dark", (0.06, 0.06, 0.07), 0.6)
    H = empty((0, 0, 3.6), "HookE", B)
    box((0.35, 0.25, 0.5), (0, 0, 0.1), y_, 0.05, parent=H)
    tube([(0, 0, -0.15), (0, 0, -0.32), (0.10, 0, -0.42), (0.17, 0, -0.32)], 0.035, ST(), H, 10)
    for sx in (-1, 1):
        for sy in (-1, 1):
            tube([(0, 0, 3.25), (sx * 3.2, sy * 1.1, 1.65)], 0.022, sl, B, 6)
    cb = cyl(0.02, 1.0, (0, 0, 0), sl, n=8, origin="b", name="Cable")
    bpy.context.view_layer.update()

    def cable(f):
        x, y, z = pos(f)
        a, b = Vector((x, y, z + 3.95)), tpw
        return a, b
    anim(cb, "location", lambda f: tuple(cable(f)[0]))
    anim(cb, "scale", lambda f: (1, 1, (cable(f)[1] - cable(f)[0]).length))
    anim(cb, "rotation_euler", lambda f: tuple((cable(f)[1] - cable(f)[0]).to_track_quat("Z", "Y").to_euler()))
    P = Person("W1", "worker", fingers=0.3)
    P.mocap("13_27", 1, N + 2, start=1.0, face=60, at=(-5.6, -1.6), z=1.3, look=lambda f: ((pos(f)[0], pos(f)[1], pos(f)[2] + 1), 0.8))
    Q = Person("W2", "worker", skin="tan", hair="black", beard="moustache", belly=0.8, fingers=0.3)
    Q.mocap("104_19", 1, N + 2, start=0.2, face=-90, at=(8.2, -2.2), z=1.3, look=lambda f: ((pos(f)[0], pos(f)[1], pos(f)[2] + 1), 0.5))
    burst((-4.2, 0.6, 1.4), 48, 12, 1.6, 0.4, 28, (0.55, 0.45, 0.36), 1)
    burst((4.2, 0.6, 1.4), 48, 12, 1.6, 0.4, 28, (0.55, 0.45, 0.36), 2)
    track("br", B, (0, 0, 0.8))
    cam([(1, (-7.2, -13.5, 3.1), (0.2, 0, 2.5)), (N, (-3.0, -17.5, 4.4), (1.8, 0, 4.6))], 30, "s")


def papers(N):
    ladder(N)
    W1 = Person("W1", "worker", skin="tan", hair="black", beard="moustache", belly=0.8, fingers=0.25)
    k = lambda f: ease((f - 30) / 14, "s")  # noqa: E731
    pp = paper((0, 0, 0), 0.27, 0.38, (0, 0, 0), TX + "permit.png")
    hand = lambda f: (-0.60 + 0.20 * k(f), -0.24, 1.02 + 0.26 * k(f))  # noqa: E731
    W1.mocap("77_02", 1, N + 2, start=1.0, face=72, at=(-0.86, 0.05), look=lambda f: ((0.75, 0, 1.62), 0.9),
             ik={"R": lambda f: (hand(f), 1.0, (0.86, -0.22, 0.42 * k(f)), (0.05, 0.75, -0.6))})
    pe = empty((0, 0, 0), "PE")
    pp.parent = pe
    anim(pe, "location", lambda f: (hand(f)[0] + 0.245, hand(f)[1] - 0.070, hand(f)[2] + 0.03 + 0.11 * k(f)))
    pp.rotation_euler = (math.radians(80), 0, math.radians(14))
    P = Person("Cop", "police", hair="brown", fingers=0.3)
    P.mocap("77_02", 1, N + 2, start=5.0, face=-74, at=(0.92, 0.0), look=lambda f: ((-0.95, 0, 1.62) if f < 40 else (hand(f)[0] + 0.2, -0.2, 1.36), 0.95),
            ik={"R": lambda f: ((0.52, -0.16, 1.10), ease((f - 44) / 14, "s"), (-0.8, -0.2, 0.3), (0, 0.5, 0.85)), "L": lambda f: ((0.86, -0.30, 1.00), 1.0, (0.5, 0.6, -0.5), (0.2, 0.9, 0.1))})
    P.blink([20, 70])
    W1.blink([34, 82])
    for x, y in ((-2.6, 1.6), (-1.3, 2.2), (0.6, 2.4), (2.4, 1.9)):
        cone((x, y, 0), 1.25)
    t = dump_truck((-5.4, 5.6, 0), 62, 0.9, (0.92, 0.55, 0.08), None)
    b = truss_bridge(6.4, 2.0, 1.3)
    b.location, b.rotation_euler = (4.6, 7.5, 0.7), (0, 0, math.radians(-8))
    track("paper", pe)
    cam([(1, (0.15, -3.9, 1.55), (0.0, 0, 1.25)), (int(N * 0.55), (0.0, -3.3, 1.5), (-0.05, 0, 1.28)), (N, (-0.14, -1.72, 1.42), (-0.13, 0, 1.39))], 36, "s")


def carryon(N):
    ladder(N)
    P = Person("Cop", "police", hair="brown", fingers=0.12)
    wv = lambda f: math.sin(f * 0.62)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=5.0, face=26, at=(-1.35, -0.9), look=lambda f: ((3.5 + f * 0.05, 3, 1.8), 0.9),
            ik={"R": lambda f: ((-1.62 + 0.20 * wv(f), -1.32 - 0.05 * wv(f), 1.42 + 0.04 * wv(f)), 1.0, (0.5 + 0.5 * wv(f), -0.55, 0.45), (0.8, 0.6, 0.0))})
    P.blink([22])
    v = 3.0 / 24
    t = dump_truck((0, 0, 0), 90, 0.95, (0.92, 0.55, 0.08), None)
    b = truss_bridge(5.6, 1.7, 1.1, t)
    b.rotation_euler.z = math.radians(90)
    b.location = (0, 3.0, 1.55)
    anim(t, "location", lambda f: (0.4 + v * f, 3.2, 0))
    spin_wheels(t, lambda f: -v * f)
    plume((0, 0, 0), (-0.8, 0, 0.5), 0.5, 0.34, 22, 1, None, (0.55, 0.55, 0.57), 1.8, 4, 0.2, 0.6, lambda f: (0.4 + v * f - 4.9, 2.4, 0.6))
    for x in (-4.0, -2.7, 5.4, 7.2):
        cone((x, 1.2, 0), 1.25)
    cam([(1, (-0.9, -5.0, 1.65), (0.15, 0.6, 1.25)), (N, (-0.6, -4.7, 1.65), (0.55, 0.6, 1.25))], 32, "s")


def notbad(N):
    L = lad(N, "choc", ["choc", "toilet"])
    e = empty((-5.2, 1.4, 0), "MiniB")
    e.scale = (0.42,) * 3
    beach(e, people=True)
    b = truss_bridge(4.4, 1.2, 0.85, None, (-10.0, 0.8, 0.25))
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("18_09" if False else "18_08", 1, N + 2, start=5.0, face=10, at=(-0.72, -0.62), z=HT["choc"], look=lambda f: ((5.0, 0, 0.9), ease((f - 66) / 14, "s") * 0.95))
    P.blink([30, 90])
    t0 = S["lad"]["toilet"][2]
    for k, (p, f0) in enumerate((((4.75, -0.75, 1.45), 112), ((5.12, -0.98, 0.80), 122), ((4.9, -0.8, 0.62), 130))):
        sparkle(p, 0.42 - 0.08 * k, f0, 16)
    L_ = light("SPOT", (5, -4.5, 5.0), 0, 0.3, (1, 0.80, 0.42), (5, 0, 0.6), 36, 0.8)
    anim(L_.data, "energy", lambda f: 2300 * ease((f - 100) / 22, "s"))
    cam([(1, (-4.6, -6.6, 2.1), (-3.6, 0, 0.9)), (40, (-1.2, -5.4, 1.75), (-0.6, 0, 1.05)), (78, (-0.6, -5.2, 1.7), (0.1, 0, 1.05)), (N, (4.1, -4.4, 1.45), (4.75, 0, 0.72))], 33, "s")


def _hotel(loc, floors=6, bays=5, col=(0.95, 0.93, 0.88), roof=(0.20, 0.55, 0.62), seed=1, sign=True):
    """generic beach hotel: white slabs, balconies, glass doors, a neutral HOTEL sign"""
    r = root(loc, 0, 1, None, "Hotel")
    bw, fh, d = 0.92, 0.62, 2.2
    w = bays * bw + 0.3
    h = floors * fh + 0.95
    wall = flat_mat(f"Hw{seed}", col, 0.8, 0.12)
    white = flat_mat("HotW", (0.96, 0.96, 0.95), 0.7, 0.15)
    glass = M("HotG", (0.10, 0.22, 0.30), 0.08, 0.6, coat=0.9)
    rail = M("HotR", (0.55, 0.74, 0.80), 0.15, 0.5, coat=0.6)
    acc = flat_mat(f"Ha{seed}", roof, 0.6, 0.2)
    rnd = random.Random(seed)
    box((w, d, h), (0, 0, h / 2), wall, 0.03, parent=r)
    box((w + 0.24, d + 0.24, 0.14), (0, 0, h + 0.07), acc, 0.02, parent=r)
    for f in range(floors):
        z = 0.95 + f * fh
        box((w + 0.02, 0.46, 0.07), (0, -d / 2 - 0.22, z), white, 0.01, parent=r)
        box((w - 0.06, 0.03, 0.22), (0, -d / 2 - 0.43, z + 0.15), rail, 0.0, parent=r)
        for b in range(bays):
            x = (b - (bays - 1) / 2) * bw
            box((bw * 0.60, 0.05, fh * 0.70), (x, -d / 2 - 0.02, z + fh * 0.40), glass, 0.0, parent=r)
            box((0.05, 0.42, fh), (x + bw / 2, -d / 2 - 0.21, z + fh / 2), white, 0.0, parent=r)
            if rnd.random() < 0.5:
                box((bw * 0.20, 0.03, fh * 0.70), (x + bw * rnd.choice((-0.2, 0.2)), -d / 2 - 0.05, z + fh * 0.40), flat_mat("HotC", (0.93, 0.88, 0.76), 0.9), 0.0, parent=r)
        box((0.05, 0.42, fh), (-w / 2 + 0.03, -d / 2 - 0.21, z + fh / 2), white, 0.0, parent=r)
    for k in range(3):                                                 # lobby
        box((w * 0.27, 0.05, 0.66), ((k - 1) * w * 0.30, -d / 2 - 0.02, 0.40), glass, 0.0, parent=r)
    box((w * 0.44, 1.0, 0.09), (0, -d / 2 - 0.5, 0.86), acc, 0.02, parent=r)
    for sx in (-1, 1):
        cyl(0.045, 0.86, (sx * w * 0.20, -d / 2 - 0.92, 0.0), white, parent=r, n=16, origin="b")
    if sign:
        text("HOTEL", (0, -d / 2 + 0.1, h + 0.18), 0.62, acc, parent=r, ext=0.05)
    return r


def hotels(N):
    ladder(N)
    X = (-6.4, 0.0, 6.4)
    H_ = [_hotel((X[0], 1.6, 0), 6, 5, (0.96, 0.90, 0.80), (0.86, 0.42, 0.16), 1), _hotel((X[1], 2.0, 0), 8, 5, (0.95, 0.95, 0.94), (0.12, 0.50, 0.60), 2), _hotel((X[2], 1.6, 0), 5, 5, (0.97, 0.86, 0.80), (0.72, 0.16, 0.26), 3)]
    f1 = 1
    for k, h in enumerate(H_):
        f0 = f1 + 3 * k
        anim(h, "scale", lambda f, f0=f0: (1, 1, max(1e-3, ease((f - f0 + 6) / 14, "back"))), 1, f0 + 12)
    for k, (x, y, s_) in enumerate(((-3.35, 0.2, 0.62), (-3.0, 1.2, 0.80), (3.1, 0.3, 0.66), (3.45, 1.4, 0.82), (-9.6, 0.6, 0.72), (9.6, 0.5, 0.72))):
        palm((x, y, 0), s_, k + 3, 0.35)
    # a fresh pile of sand behind a tarp, next to the middle hotel
    mound((-1.2, -2.35, -0.02), 1.55, 1.05, 0.95, "sand", None, 8, 16)
    tarp = _mat("TarpB", lambda: noise_mat("TarpB", (0.05, 0.22, 0.52), (0.10, 0.34, 0.70), 3, 0.42, 0.4, 0.35, 7, dist=0.03))
    nx, ny = 34, 26
    V, F = [], []
    rnd = random.Random(4)
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    for j in range(ny + 1):
        for i in range(nx + 1):
            u, v = i / nx * 2 - 1, j / ny * 2 - 1
            x, y = -0.72 + 1.15 * u, -2.30 + 1.10 * v
            q = max(0.0, 1 - ((x + 1.2) / 1.62) ** 2 - ((y + 2.35) / 1.12) ** 2)
            z = 0.97 * (1 - (1 - q) ** 1.25) + 0.05
            z += 0.030 * math.sin(7 * u + ph[0] + 3 * v) + 0.022 * math.sin(11 * v + ph[1] - 4 * u) + 0.02 * math.sin(17 * u + ph[2])
            V.append((x + 0.02 * math.sin(9 * v + ph[3]), y, max(0.015, z)))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            F.append((a, a + 1, a + nx + 2, a + nx + 1))
    mesh("Tarp", V, F, tarp)
    for k, x in enumerate(X):
        track(f"h{k}", (x, 1.4, (4.95, 6.2, 4.3)[k]))
    track("sand", (-0.9, -2.4, 0.9))
    cam([(1, (-1.6, -15.2, 4.4), (-0.5, 0.6, 2.5)), (N, (1.5, -13.8, 3.9), (0.35, 0.6, 2.45))], 30, "s")


SCENES = {"hotels": hotels, "beach_a": beach_a, "beach_b": beach_b, "bridge": bridge, "papers": papers, "carryon": carryon, "notbad": notbad}
