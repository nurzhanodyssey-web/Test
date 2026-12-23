"""Tsutomu Yamaguchi. No jokes, no wounds: light, silence and one man."""
from lad4 import *
from lad4 import _mat
from pr4 import _n2


def yama(coat=True, **k):
    P = guy("Yama", "suit", dict(nose=-0.5, cheeks=0.4, jaw=-0.1), top=("jacket", (0.30, 0.29, 0.25)) if coat else ("short", (0.88, 0.87, 0.82)), pants=(0.22, 0.21, 0.18), hair=(0.03, 0.03, 0.035), glasses="round" if k.pop("gl", True) else False, skin="light", **k)
    return P


def jhouse(loc, rz=0, w=4.0, d=3.6, h=2.6, seed=1, parent=None):
    """wooden town house with a tiled hip roof"""
    e = root(loc, rz, 1, parent, "JH")
    wd, pl = wood("JWood", (0.20, 0.13, 0.08), (0.34, 0.23, 0.15), 0.7, 0.0), M("JPl", (0.80, 0.76, 0.66), 0.9)
    rf = _mat("JRoof", lambda: noise_mat("JRoof", (0.16, 0.18, 0.21), (0.27, 0.30, 0.34), 9, 0.6, 0.3, 0.7, 30, dist=0.02))
    box((w, d, h), (0, 0, h / 2), pl, 0, parent=e)
    for x in np.linspace(-w / 2, w / 2, 6):
        box((0.10, 0.10, h), (x, -d / 2, h / 2), wd, 0, parent=e)
    for z in (0.05, h * 0.42, h * 0.80):
        box((w, 0.08, 0.10), (0, -d / 2 - 0.01, z), wd, 0, parent=e)
    box((w * 0.34, 0.05, h * 0.74), (0.06 * w, -d / 2 - 0.02, h * 0.40), M("Shoji", (0.94, 0.91, 0.82), 0.8), 0, parent=e)
    for k in range(5):
        box((0.035, 0.07, h * 0.74), (0.06 * w - w * 0.17 + w * 0.085 * k, -d / 2 - 0.03, h * 0.40), wd, 0, parent=e)
    o = 0.55
    a, b = w / 2 + o, d / 2 + o
    V = [(-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h), (-a * 0.45, 0, h + 1.25), (a * 0.45, 0, h + 1.25)]
    mesh("JR", V, [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (3, 2, 1, 0)], rf, parent=e, smooth=False, bevel=0.03)
    cyl(0.13, a * 0.9, (0, 0, h + 1.27), rf, (0, 90, 0), e, 14)
    return e


def jhills(y0=120, h=30, seed=3, col=((0.24, 0.40, 0.28), (0.42, 0.56, 0.42)), name="HillJ", depth=110, z0=-1.0):
    """soft green ridges in the distance; they rise from the ground, no gap in front"""
    nx, ny = 150, 60
    X_, Y_ = np.meshgrid(np.linspace(-260, 260, nx), np.linspace(0, 1, ny))
    r = _n2(X_ * 0.012 + 5, Y_ * 0.8, seed) * 0.75 + _n2(X_ * 0.035, Y_ * 2.5 + 3, seed + 4) * 0.25
    t = np.clip(Y_ * 1.5, 0, 1)
    Z_ = h * (t * t * (3 - 2 * t)) * (0.35 + 1.0 * r) + 1.6 * t * (_n2(X_ * 0.14, Y_ * 12, seed + 7) - 0.5) + z0
    m = _mat(name, lambda: noise_mat(name, col[0], col[1], 0.25, 0.95, 0.05, 0.5, 6, dist=0.4))
    mesh(name, np.stack([X_.ravel(), y0 + Y_.ravel() * depth, Z_.ravel()], 1), [(i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j) for i in range(ny - 1) for j in range(nx - 1)], m)


def street(N, sky, hor, sunrot=(56, 0, -50), e=2.6, col=(1.0, 0.90, 0.74)):
    reset(N)
    world(sky, hor, 0.8, (0.80, 0.86, 1.0))
    s = light("SUN", (0, 0, 20), e, 1.2, col)
    s.rotation_euler = tuple(math.radians(a) for a in sunrot)
    box((200, 200, 0.1), (0, 60, -0.05), _mat("DirtJ", lambda: noise_mat("DirtJ", (0.50, 0.43, 0.33), (0.66, 0.58, 0.46), 0.9, 0.95, 0.1, 0.5, 14, dist=0.03)), 0)
    for k in range(7):
        jhouse((-5.4 - 0.3 * (k % 2), 1.5 + 5.4 * k, 0), 90, 4.6, 3.6, 2.7 + 0.5 * (k % 3 == 1), k)
        jhouse((5.4 + 0.3 * (k % 2), -0.5 + 5.4 * k, 0), -90, 4.6, 3.6, 2.7 + 0.5 * (k % 3 == 0), k + 9)
    for k in range(6):                                                      # poles and wires
        x, y = 2.9, -2 + 9 * k
        cyl(0.09, 6.2, (x, y, 3.1), wood("PoleJ", (0.24, 0.17, 0.11), (0.36, 0.27, 0.18)), n=12)
        box((1.3, 0.08, 0.10), (x, y, 5.7), wood("PoleJ", (0.24, 0.17, 0.11), (0.36, 0.27, 0.18)), 0)
        for sx in (-0.55, 0.55):
            tube([(x + sx, y + 9 * t, 5.78 - 0.9 * t * (1 - t)) for t in np.linspace(0, 1, 8)], 0.012, M("Dark", (0.06, 0.06, 0.07), 0.6), None, 5)
    jhills(110, 34)


def jcase(P, side="R"):
    s = empty((0, 0, 0), "Suitc")
    box((0.13, 0.40, 0.28), (0, 0, -0.18), M("Case5", (0.32, 0.18, 0.09), 0.5), 0.02, parent=s)
    tube([(0, -0.07, -0.04), (0, -0.06, 0.0), (0, 0.06, 0.0), (0, 0.07, -0.04)], 0.010, M("Dark", (0.06, 0.06, 0.07), 0.6), s, 8)
    P.grip(s, side, (0.030, 0.085, 0.0), (90, 0, 0))
    P.curl(0.85, side)
    return s


def ym_man(N):
    """a clear summer morning; an engineer walks to work"""
    street(N, (0.34, 0.58, 0.90), (0.94, 0.92, 0.84))
    f1 = fr("august")
    P = yama()
    P.mocap("104_19", 1, N + 2, start=0.3, face=0, at=(0, 3.2), speed=0.80, look=lambda f: ((-0.6, -12, 1.6), 0.4))
    jcase(P)
    P.blink([30, 80, 118])
    v = 1.0 / 24
    puffs(7, (-90, 90, 150, 220), 42, 16, (1.0, 0.99, 0.97), 5)
    track("yama", (0, 0, 1.8))
    cam([(1, (1.5, -5.4, 1.5), (0.0, 3.0, 1.5)), (N, (0.8, -5.9, 1.45), (0.0, 0.0, 1.5))], 34, "l", drift=0.006)


def ym_flash(N):
    """far over the city a light; he drops flat; white"""
    street(N, (0.34, 0.58, 0.90), (0.94, 0.92, 0.84))
    f1 = fr("explodes") if fr("explodes") != int(N * 0.5) else 31
    P = yama()
    P.mocap("104_19", 1, N + 2, start=0.3, face=168, at=(-0.2, 0.0), speed=0.62, look=lambda f: ((1.0, 40, 9.0), 0.7 * S2(f, f1 - 18, f1 - 6)),
            ik={"R": lambda f: ((0.02, 0.62 + 0.0, 1.66), S2(f, f1, f1 + 7), (-0.6, 0.2, 0.7), (0.2, -0.95, 0.0))})
    from q_roy import hold
    hold(P, f1 - 2, 6)
    gone = f1 + 16                                                          # inside the white: he and the houses are gone from the picture
    showP(P, None, gone)
    sc = jcase(P, "L")
    for o in sc.children:
        show(o, None, gone)
    for e in [o for o in bpy.data.objects if o.name.startswith("JH") and o.type == "EMPTY"]:
        for o in e.children:
            show(o, None, gone)
    g = empty((0, 0, 0), "After")
    wd, wb = wood("JWood", (0.20, 0.13, 0.08), (0.34, 0.23, 0.15), 0.7, 0.0), M("Char", (0.09, 0.08, 0.075), 0.95)
    rnd = random.Random(4)
    for k in range(120):
        sx = rnd.choice((-1, 1))
        x, y = sx * rnd.uniform(2.6, 11), rnd.uniform(-1.5, 40)
        up = rnd.random() < 0.34
        L_ = rnd.uniform(1.2, 3.4)
        if up:
            box((0.12, 0.12, L_), (x, y, L_ / 2 - 0.1), rnd.choice((wd, wb)), 0.01, (rnd.uniform(-16, 16), rnd.uniform(-16, 16), rnd.uniform(0, 90)), g)
        else:
            box((L_, 0.12, 0.10), (x, y, rnd.uniform(0.08, 0.6)), rnd.choice((wd, wb)), 0.01, (rnd.uniform(-10, 10), rnd.uniform(-24, 24), rnd.uniform(0, 180)), g)
    for k in range(40):
        sx = rnd.choice((-1, 1))
        o = sphere(rnd.uniform(0.6, 1.6), (sx * rnd.uniform(4, 11), rnd.uniform(0, 40), 0), _mat("Rubb", lambda: noise_mat("Rubb", (0.20, 0.19, 0.18), (0.42, 0.40, 0.37), 5, 0.95, 0.05, 1.2, 9, dist=0.1)), g, 18, 1.5, 1.2, rnd.uniform(0.25, 0.5))
    c2 = root((0.35, -0.9, 0.09), 38, 1, g)                                 # only his case is left on the road
    q = empty((0, 0, 0), "c", c2)
    q.rotation_euler = (math.radians(0), math.radians(90), 0)
    box((0.15, 0.46, 0.32), (0, 0, 0), M("Case5", (0.32, 0.18, 0.09), 0.5), 0.02, parent=q)
    tube([(0, -0.07, 0.16), (0, -0.06, 0.20), (0, 0.06, 0.20), (0, 0.07, 0.16)], 0.010, M("Dark", (0.06, 0.06, 0.07), 0.6), q, 8)
    for o in list(g.children) + list(q.children):
        show(o, gone)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN":
            anim(o.data, "energy", lambda f: 2.6 if f < gone else 0.45, 1, None)
    L_ = light("SUN", (0, 60, 30), 0, 2.0, (1.0, 0.97, 0.92))
    L_.rotation_euler = (math.radians(-66), 0, 0)
    fl = lambda f: 0 if f < f1 else (min(1.0, (f - f1 + 1) / 5) ** 2 if f < gone else 0)  # noqa: E731
    anim(L_.data, "energy", lambda f: 70 * fl(f), 1, None)
    s = sphere(9, (6, 190, 58), EM("Fireball", (1.0, 0.97, 0.90), 60), None, 40)
    show(s, f1, gone)
    anim(s, "scale", lambda f: (0.4 + 7.0 * S2(f, f1, gone),) * 3, 1, None)
    S["white"] = f1
    S["look_bloom"], S["look_bloom_th"] = 0.55, 0.7
    dst = puffs(26, (-22, 22, 8, 46), 2.4, 5.0, (0.46, 0.40, 0.34), 4, None, alpha=0.85)
    dst2 = puffs(26, (-60, 60, 60, 100), 14, 16.0, (0.40, 0.36, 0.32), 6, None, alpha=0.95)
    for d_ in (dst, dst2):
        for o in (d_ if isinstance(d_, (list, tuple)) else [d_] + list(d_.children)):
            if o.type == "MESH":
                show(o, gone)
    n0 = set(bpy.data.objects)
    snowfall((-6, 6, -5, 9), 6, 160, 5, 0.022, 0.020)                      # ash
    for o in set(bpy.data.objects) - n0:
        if o.type == "MESH":
            o.data.materials.clear()
            o.data.materials.append(M("Ash", (0.30, 0.29, 0.28), 0.95))
            show(o, gone)
    cam([(1, (1.9, -6.8, 1.7), (0.2, 6.0, 2.1)), (f1, (1.6, -6.2, 1.65), (0.2, 6.0, 2.0)), (gone, (1.4, -5.8, 1.6), (0.2, 5.0, 1.7)), (N, (0.9, -4.4, 1.35), (0.15, 3.0, 0.9))], 30, "s", drift=0.006)


def P_(f, dx):
    return (-0.2 + dx, 0.10 + 0.02 * f * 0.6, 1.72)


def ym_train(N):
    """a train at dusk, warm windows, one tired man behind the glass"""
    reset(N)
    world((0.16, 0.22, 0.42), (0.86, 0.60, 0.46), 0.55, (0.70, 0.74, 1.0))
    s = light("SUN", (0, 0, 20), 1.3, 2.0, (1.0, 0.68, 0.46))
    s.rotation_euler = (math.radians(74), 0, math.radians(60))
    box((400, 300, 0.1), (0, 60, -0.12), noise_mat("RiceF", (0.22, 0.32, 0.16), (0.38, 0.45, 0.24), 0.6, 0.95, 0.1, 0.5, 8), 0)
    jhills(130, 34, 6, ((0.16, 0.22, 0.30), (0.26, 0.31, 0.40)), "HillJ2")
    g = empty((0, 2.2, 0), "RG")
    before = set(bpy.data.objects)
    rails(-90, 90)
    for o in set(bpy.data.objects) - before:
        if o.parent is None:
            o.parent = g
    g.rotation_euler.z = math.radians(90)
    f1 = fr("home")
    e = empty((0, 0, 0), "Tr")
    t = train((0, 2.2, 0.18), 90, 1.0, e, 3, 0.40, N, 0)  # noqa: F841
    X = lambda f: -4.4 + 0.115 * (f - 1)  # noqa: E731
    anim(e, "location", lambda f: (X(f), 0, 0.006 * math.sin(f * 1.3)), 1, None)
    for w in [o for o in bpy.data.objects if o.name.startswith("W") and o.type == "EMPTY" and o.parent]:
        q = 0.66 if abs(w.location.z - 0.66) < 0.01 else 0.36
        anim(w, "rotation_euler", lambda f, q=q: (0.115 * f / q, 0, 0), 1, None)
    plume((0, 0, 0), (-1.5, 0.2, 1.5), 0.8, 0.55, 46, -40, None, (0.80, 0.68, 0.66), 2.6, 9, 0.3, 0.75, src=lambda b: (X(b) + 3.3, 2.2, 3.7))
    # one window seen close: he sits inside the first coach
    P = yama(True)
    P.mocap("77_02", 1, 2, start=5.0, face=52, at=(0, 0), look=lambda f: ((3.0, -2.0, 1.35), 0.9))
    ms = frozen(P)
    drop(P)
    import bmesh
    wx = -(3.0 + 0.86 + 0.9 * 2)
    q = empty((0, 0, 0), "PV")
    for me in ms:
        b = bmesh.new()
        b.from_mesh(me)
        bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(0, 0, 1.22), plane_no=(0, 0, 1), clear_inner=True)
        b.to_mesh(me)
        b.free()
        o = bpy.data.objects.new("pas", me)
        link(o)
        o.parent = q
    q.scale = (0.98, 0.10, 0.98)
    anim(q, "location", lambda f: (X(f) + wx - 0.05, 2.2 - 1.045 - 0.03, 2.285 - 1.22 * 0.98 + 0.004 * math.sin(f * 1.3)), 1, None)
    cam([(1, (X(1) + 1.5, -9.5, 2.0), (X(1) + 0.4, 2, 2.0))] + [(f, (X(f) + 1.5 + (wx + 0.2 - 1.5) * S2(f, 10, N - 6), -9.5 + 7.2 * S2(f, 10, N - 6), 2.0 + 0.55 * S2(f, 10, N - 6)), (X(f) + 0.4 + (wx - 0.4) * S2(f, 10, N - 6), 2, 2.0 + 0.58 * S2(f, 10, N - 6))) for f in range(4, N, 4)] + [(N, (X(N) + wx + 0.2, -2.3, 2.55), (X(N) + wx, 2, 2.58))], 32, "l", drift=0.003)


def ym_boss(N):
    """Nagasaki, an office; he tells; the window goes white"""
    reset(N)
    world((0.42, 0.62, 0.90), (0.92, 0.94, 0.96), 0.50)
    box((12, 10, 0.1), (0, -1, -0.05), wood("OffF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.35, 0.3), 0)
    W_ = M("OfJ", (0.70, 0.66, 0.54), 0.85)
    for x in (-3.9, 3.9):
        box((4.8, 0.12, 3.4), (x, 2.0, 1.7), W_, 0)
    box((3.0, 0.12, 0.9), (0, 2.0, 0.45), W_, 0)
    box((3.0, 0.12, 0.6), (0, 2.0, 3.1), W_, 0)
    wd = wood("JWood", (0.20, 0.13, 0.08), (0.34, 0.23, 0.15), 0.7, 0.0)
    for x in (-1.5, -0.5, 0.5, 1.5):
        box((0.07, 0.14, 1.95), (x, 1.98, 1.85), wd, 0.01)
    for z in (0.92, 1.86, 2.80):
        box((3.1, 0.16, 0.06), (0, 1.97, z), wd, 0.01)
    jhills(150, 28, 9, z0=-4.0)
    box((300, 200, 0.1), (0, 104, -3.4), M("RoofsG", (0.46, 0.44, 0.36), 0.95), 0)
    for k in range(32):
        jhouse((-17 + 4.9 * (k % 8), 14 + 6.5 * (k // 8) + 1.2 * (k % 3), -2.7), 8 * (k % 3) - 6, 4.2, 3.6, 2.6, k)
    f1, f2, f3 = fr("one"), fr("whole"), fr("room") + 10
    desk((0.75, 0.15, 0), 180, 1.7, 0.8)
    rnd = random.Random(3)
    for k in range(6):
        paper((0.35 + rnd.uniform(-0.02, 0.02), 0.15, 0.745 + 0.004 * k), rot=(0, 0, rnd.uniform(-6, 6)))
    paper((0.95, 0.0, 0.743), w=0.5, h=0.36, rot=(0, 0, 6))
    B = guy("Kaich", "suit", dict(jaw=0.5, cheeks=0.8, nose=-0.2), top=("jacket", (0.14, 0.15, 0.19)), hair=(0.20, 0.20, 0.21), hair_style="receding", beard="moustache", belly=0.5, skin="light")
    B.mocap("18_09", 1, N + 2, start=3.0, face=-52, at=(1.25, 0.95), look=lambda f: (lerp((-0.75, -0.15, 1.6), (0.2, 6.0, 2.6), S2(f, f3 - 2, f3 + 6)), 0.8))
    P = yama()
    arms = lambda f: S2(f, f2 - 12, f2 + 2) * (1 - S2(f, f2 + 24, f2 + 40))  # noqa: E731
    P.mocap("18_08", 1, N + 2, start=5.0, face=58, at=(-0.75, -0.15), look=lambda f: (lerp((1.25, 0.95, 1.62), (0.4, 6.0, 2.4), S2(f, f3 - 2, f3 + 6)), 0.85),
            ik={"R": lambda f: ((-0.62, -0.66, 1.30 + 0.12 * arms(f)), arms(f), (0.4, -0.4, 0.7), (0.3, 0.6, 0.4)), "L": lambda f: ((-0.32, 0.30, 1.32 + 0.12 * arms(f)), arms(f), (0.4, 0.5, 0.7), (0.3, -0.6, 0.4))})
    bandage(P)
    P.blink([30, 90, 150])
    light("AREA", (-1.8, -2.8, 2.8), 95, 1.8, (1.0, 0.94, 0.84), (0, 0.3, 1.2))
    light("AREA", (2.6, -1.4, 2.5), 45, 1.4, (0.80, 0.90, 1.0), (0, 0.3, 1.2))
    L_ = light("AREA", (0, 2.4, 1.9), 0, 3.0, (1.0, 0.98, 0.95), (0, -1.0, 1.0))
    anim(L_.data, "energy", lambda f: 9000 * min(1, max(0, (f - f3) / 5)) ** 2)
    c = card(60, 30, EM("Glare", (1.0, 0.99, 0.96), 30), (0, 12.2, 6), (90, 0, 0))
    show(c, f3 + 1)
    S["white"] = f3
    S["look_bloom"], S["look_bloom_th"] = 0.55, 0.75
    cam([(1, (0.3, -5.2, 1.6), (0.15, 0.4, 1.3)), (f3, (0.15, -3.9, 1.55), (0.12, 0.4, 1.42)), (N, (0.15, -3.8, 1.55), (0.12, 0.4, 1.42))], 31, "s", drift=0.008)


def bandage(P):
    """clean white bandage round the forehead and the left forearm"""
    from cast import V3
    c, eL = P.hc()
    m = cloth_mat("Band4", (0.93, 0.92, 0.88), folds=0.2)
    P.spin([(0.094, 0.048), (0.0965, 0.064), (0.0955, 0.082)], "head", [m], c + V3(0, 0.006, 0.0), 64, 1.0, 1.24, name="bandage")


SCENES = {k: globals()[k] for k in ("ym_man", "ym_flash", "ym_train", "ym_boss")}
