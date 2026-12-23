"""Hook of video 4: one long fall, then the ladder."""
from lad4 import *
from lad4 import _mat


def skyworld(N, dusk=False, amb=0.85, sun=(58, 0, -52), e=3.2):
    sc = reset(N)
    world((0.22, 0.46, 0.82), (0.86, 0.90, 0.95), amb, (0.72, 0.82, 1.0))
    s = light("SUN", (0, 0, 20), e, 1.2, (1.0, 0.90, 0.76))
    s.rotation_euler = tuple(math.radians(a) for a in sun)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.35, 0.30, 0.82
    return sc


def drift_clouds(n, area, z, size, v, seed=1, span=None, alpha=0.95, col=(1.0, 0.975, 0.95)):
    """clouds that all slide by v per frame; span = (axis, lo, hi) wraps around"""
    e = empty((0, 0, 0), "CL")
    puffs(n, area, z, size, col, seed, e, alpha=alpha)
    anim(e, "location", lambda f: tuple(a * (f - 1) for a in v), 1, None)
    return e


def hk_sky(N):
    skyworld(N)
    T_ = fr("breaks") + 4
    r, a, b = airliner((0, 0, 0), 0, 1.0)
    mt = _mt(-330, 60)
    drift_clouds(46, (-330, 330, -380, 330), -62, 34, (0, 0.55, 0), 4)
    _horizon()
    drift_clouds(5, (-34, -16, -40, 30), -9, 4.0, (0, 2.0, 0), 11, alpha=0.75)
    k = lambda f: max(0.0, (f - T_) / 24)  # noqa: E731
    anim(b, "location", lambda f: (1.0 * k(f) ** 2, 4.2 * k(f) + 5.5 * k(f) ** 2, 0.2 * k(f) - 3.6 * k(f) ** 2), 1, None)
    anim(b, "rotation_euler", lambda f: (0.35 * k(f) ** 1.5, 0.30 * k(f) ** 1.6, 0.42 * k(f) ** 1.5), 1, None)
    anim(a, "location", lambda f: (-0.5 * k(f) ** 2, -1.6 * k(f) ** 2, -1.7 * k(f) ** 2), 1, None)
    anim(a, "rotation_euler", lambda f: (0.12 * k(f) ** 1.6, -0.16 * k(f) ** 1.6, -0.05 * k(f) ** 1.6), 1, None)
    anim(r, "location", lambda f: (0, 0, 0.35 * math.sin(f / 26)), 1, None)
    for ob, y, d in ((a, 8, 1), (b, 8, -1)):                               # the torn edges only show after the break
        e = empty((0, 0, 0), "TE", ob)
        _tornring(e, y, d)
        for o in e.children:
            show(o, T_)
    burst((0, 8, 0.2), T_, 26, 7.5, 1.7, 40, (0.93, 0.92, 0.91), 3, 0.7, alpha=0.8)
    burst((0, 8, 0.2), T_, 8, 3.0, 1.2, 9, (1.0, 0.72, 0.38), 5, 0.7, alpha=0.95)
    L_ = light("POINT", (3.5, 6.5, 2.5), 0, 0.6, (1.0, 0.66, 0.32))
    anim(L_.data, "energy", lambda f: 42000 * math.exp(-(f - T_) / 4.0) if f >= T_ else 0)
    plume((0, 9, 0.2), (0, 26, 1.0), 0.7, 1.5, 30, T_, None, (0.85, 0.84, 0.84), 2.0, 5, 0.8, 0.5)
    cam([(1, (30, -40, 9.5), (0, -1.0, 0.0)), (int(T_ * 0.62), (37, -8, 8.0), (0, 2.0, 0.0)), (T_, (33, 8, 6.4), (0, 6.5, -0.4)), (N, (29, 19, 4.5), (0.5, 12.0, -2.0))], 34, "s", drift=0.004)
    shake(T_, 22, 0.32)


def _horizon(z=-48, r=(380, 620), n=46, s=52, seed=5):
    """far sea of clouds that hides the edge of the mountains"""
    rnd = random.Random(seed)
    for k in range(n):
        a = 2 * math.pi * k / n
        d = rnd.uniform(*r)
        x, y = d * math.cos(a), d * math.sin(a)
        puffs(1, (x, x, y, y), z, s, (0.95, 0.96, 0.98), seed * 100 + k)


def _tornring(e, y, d):
    from pr4 import _torn
    _torn(y, e, d * 0.8, 4 + d, 1.69)


def _mt(z, amp, size=1500, seed=3, n=170):
    return terrain(0, 150, size, n, amp * 3.2, seed, None, z, 1.0, 0.0052, None, 1.5)


def hk_fall(N):
    """beside the falling tail, down through the clouds"""
    skyworld(N, sun=(50, 0, -40))
    r = root((0, 0, 0), 0, 1)
    e = empty((0, -12.5, 0), "Piv", r)
    plane_tail(e)
    from pr4 import _torn
    _torn(8, e, -0.9, 3, 1.69)
    e.location = (0, 0, 0)
    q = empty((0, 0, 0), "Spin")
    r.parent = q
    r.location = (0, -12.0, 0)
    anim(q, "rotation_euler", lambda f: (math.radians(26 + 0.16 * f + 5 * math.sin(f / 23)), math.radians(-14 + 9 * math.sin(f / 31)), math.radians(-28 + 0.62 * f)), 1, None)
    _mt(-330, 60)
    _horizon(-95, (420, 640), 46, 60)
    v = 1.15
    drift_clouds(38, (-300, 300, -60, 380), -95, 30, (0, 0, 0.32), 4)
    for sd, x0, x1, y0, y1, s in ((21, -40, 40, 22, 60, 9), (22, -26, -9, -4, 14, 4.2), (23, 10, 28, -2, 18, 4.6)):
        for z in range(-10, int(-N * v) - 40, -46):
            e2 = drift_clouds(4 if sd > 21 else 6, (x0, x1, y0, y1), z - 30, s, (0, 0, v), sd * 31 - z, alpha=0.86)
    plume((0, -4, 1.5), (0, 0, 24), 0.5, 0.9, 26, -20, None, (0.93, 0.93, 0.95), 1.8, 5, 1.6, 0.34)
    track("tail", (0, 0, 0))
    cam([(1, (6.5, -25.5, 8.0), (0.5, 0, 0.2)), (N, (-7.5, -22.5, 10.5), (0.3, 0, -0.6))], 32, "s", drift=0.006)


def hk_down(N):
    """looking straight down: the mountains come up through a hole in the clouds"""
    skyworld(N, sun=(52, 0, -30), e=3.4)
    terrain(0, 0, 900, 230, 120, 5, None, -60, 1.0, 0.0062, None, 1.6)
    rnd = random.Random(4)
    P = []
    while len(P) < 3200:
        x, y = rnd.gauss(0, 95), rnd.gauss(12, 85)
        P.append((x, y))
    zf = _zat()
    pines([(x, y, zf(x, y) - 0.4, rnd.uniform(0.8, 1.3)) for x, y in P], True, 3)
    z0, z1 = 430, 120
    for k, (n, z, s, a) in enumerate(((22, 330, 20, 0.95), (16, 262, 13, 0.9), (9, 205, 8, 0.75))):
        for q in range(n):
            an, d = 2 * math.pi * q / n + rnd.uniform(-0.2, 0.2), rnd.uniform(0.7, 1.9) * s * 3.2
            puffs(1, (d * math.cos(an), d * math.cos(an), d * math.sin(an), d * math.sin(an)), z, s, (1.0, 0.99, 0.98), k * 100 + q, None, alpha=a)
    cam([(1, (0, -46, z0), (0, 6, 0)), (N, (3, -26, z1), (0, 10, 0))], 30, "i", drift=0.0, roll=0.0)
    c = S["cam"]
    c["free"] = 1


def _zat(cx=0, cy=0, seed=5, size=900, n=230, amp=150, z=-60):
    o = next(q for q in bpy.data.objects if q.name.startswith("Terrain"))
    from mathutils.bvhtree import BVHTree
    t = BVHTree.FromPolygons([v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    return lambda x, y: (t.ray_cast(Vector((x, y, 5000)), Vector((0, 0, -1)))[0] or Vector((0, 0, 0))).z


def snowslope(N, broken=True, evening=0.0, seed=8):
    """clearing on a snowy slope with pines, the tail lies in it"""
    sc = reset(N)
    world((0.56, 0.68, 0.84), (0.90, 0.92, 0.96), 0.80, (0.74, 0.84, 1.0))
    s = light("SUN", (0, 0, 20), 2.3, 2.0, (1.0, 0.92, 0.82))
    s.rotation_euler = (math.radians(58), 0, math.radians(-38))
    S["look_vig"], S["look_bloom"] = 0.38, 0.25
    k = 0.16
    g = np.linspace(-60, 60, 130)
    X_, Y_ = np.meshgrid(g, g + 25)
    Z_ = k * (Y_ - 0) + 1.2 * (_n2(X_ * 0.09 + 5, Y_ * 0.09, 3) - 0.5) + 0.35 * (_n2(X_ * 0.35, Y_ * 0.35 + 3, 9) - 0.5)
    V = np.stack([X_.ravel(), Y_.ravel(), Z_.ravel()], 1)
    n = 130
    mesh("Slope", V, [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)], SNOWM())
    zf = lambda x, y: float(np.interp(0, [0], [0])) + k * y  # noqa: E731
    rnd = random.Random(seed)
    P = []
    while len(P) < 95:
        x, y = rnd.uniform(-48, 48), rnd.uniform(-4, 70)
        if (abs(x) < 9 + 0.06 * abs(y) and y < 32) or (abs(x) < 16 and y < 3):
            continue
        P.append((x, y, zf(x, y) - 0.3, rnd.uniform(0.8, 1.5)))
    pines(P, True, seed)
    return zf


from pr5 import _n2  # noqa: E402


def lying_tail(zf, at=(0.5, 9.0), rz=38, tilt=(-5, 12)):
    r = root((at[0], at[1], zf(*at) + 1.15), rz, 1.0)
    r.rotation_euler = (math.radians(tilt[0]), math.radians(tilt[1]), math.radians(rz))
    e = empty((0, -12, 0), "T", r)
    plane_tail(e)
    from pr4 import _torn
    _torn(8, e, -0.9, 3, 1.69)
    rnd = random.Random(6)
    for q in range(26):                                                     # snow thrown up around it
        a, d = rnd.uniform(0, 6.283), rnd.uniform(3.0, 7.0)
        x, y = at[0] + math.cos(a) * d, at[1] + math.sin(a) * d
        sphere(rnd.uniform(0.35, 1.1), (x, y, zf(x, y) - 0.25), SNOWM(), None, 18, 1.4, 1.2, 0.55)
    return r


def hk_live(N):
    zf = snowslope(N)
    lying_tail(zf)
    snowfall((-9, 9, -9, 9), 9, 260, 2, 0.05, 0.028)
    L_ = light("POINT", (0.4, 4.4, zf(0, 5) + 1.4), 260, 0.4, (1.0, 0.72, 0.40))
    cam([(1, (4.5, -13.5, 3.9), (0, 7, 2.6)), (N, (3.6, -12.3, 3.6), (0, 7, 2.6))], 34, "l", drift=0.004)


def hk_coin(N):
    """the coin of luck: clover on one side, black cat on the other"""
    studio(N, (0.05, 0.055, 0.075), rough=0.28)
    light("SPOT", (0.8, -3.2, 5.4), 1500, 0.45, (1, 0.95, 0.86), (0, 0, 1.15), 38, 0.8)
    light("AREA", (-3.6, 1.6, 2.8), 520, 1.6, (0.55, 0.72, 1.0), (0, 0, 1.1))
    light("AREA", (3.4, 1.8, 2.4), 420, 1.4, (1.0, 0.80, 0.55), (0, 0, 1.1))
    light("AREA", (0, -5.5, 2.4), 130, 3.0, (1, 0.96, 0.9), (0, 0, 1.1))
    c = luckcoin((0, 0, 1.12), 1.0)
    t1, t2 = fr("or"), fr("unluckiest")

    def ang(f):
        a = -1.0 * (1 - S2(f, 1, 26)) * 2.0 + 0.12 * math.sin(f / 17)      # settles on the clover
        b = math.pi * S2(f, t1 - 2, t2 + 8)
        return a + b
    anim(c, "rotation_euler", lambda f: (0, 0.05 * math.sin(f / 21), ang(f)), 1, None)
    anim(c, "location", lambda f: (0, 0, 1.14 + 0.05 * math.sin(f / 15) + 0.10 * math.sin(math.pi * S2(f, t1 - 2, t2 + 8))), 1, None)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.55, 0.35, 0.75
    cam([(1, (0.5, -5.6, 1.5), (0, 0, 1.12)), (N, (-0.2, -4.5, 1.35), (0, 0, 1.12))], 42, "s")


def in_lad(N):
    """the steps rise one after the other while our man walks towards them"""
    ladder(N, sun=(48, 0, -34))
    for i, k in enumerate(ORD):
        b, t = column(X4[k], H4[k], 0, CW4, CW4, None, int(3 + i * 6.4), dur=30)
        item4(k, t)
    P = hero()
    P.mocap("143_25", 1, N + 2, start=0.4, face=20, at=(-2.1, -0.5), look=lambda f: ((20, -4, 6), S2(f, 40, 70) * 0.9))
    cam([(1, (-0.6, -8.0, 1.9), (0.4, 0, 1.25)), (int(N * 0.40), (8, -18, 4.0), (10.5, 0, 2.6)), (N, (18.5, -46, 12.5), (25.0, 0, 6.2))], 31, "s")


def in_car(N):
    """he died; then he won a car"""
    ladder(N)
    f1 = fr("then") - 2
    bed((-1.35, 0.5, 0), 22, up=52)
    P = guy("Bill", "suit", dict(jaw=0.7, cheeks=0.8, nose=0.6, chin=0.4), top=("short", (0.72, 0.84, 0.90)), hair=(0.30, 0.22, 0.14), hair_style="receding", beard="moustache", belly=0.5, skin="light")
    P.mocap("77_02", 1, N + 2, start=3.0, face=16, at=(0.15, -0.55),
            ik={"R": lambda f: ((-0.18, -0.72, 1.92 + 0.05 * math.sin(f * 0.7)), S2(f, f1 + 8, f1 + 18), (0.0, -0.1, 1.0), (0.3, -0.9, 0.1)),
                "L": lambda f: ((0.52, -0.72, 1.92 + 0.05 * math.sin(f * 0.7 + 1)), S2(f, f1 + 8, f1 + 18), (0.0, -0.1, 1.0), (-0.3, -0.9, 0.1))},
            look=lambda f: ((2.4, -1.2, 1.4), 0.8 * S2(f, f1, f1 + 10)))
    c = giftcar((2.7, 0.6, 0), 38, 0.86)
    z = lambda f: 0 if f > f1 + 12 else 5.0 * (1 - ((f - f1) / 12) ** 2) if f >= f1 else 5.0  # noqa: E731
    anim(c, "location", lambda f: (2.7, 0.6, z(f) + 0.10 * math.exp(-(f - f1 - 12) / 5) * abs(math.sin((f - f1 - 12) * 0.5)) * (f > f1 + 12)), 1, None)
    confetti((2.6, 0.2, 0.8), f1 + 13, 90, 4)
    burst((2.7, 0.6, 0.1), f1 + 12, 14, 2.4, 0.35, 22, (0.93, 0.93, 0.95), 2, 0.25, alpha=0.5)
    cam([(1, (-0.6, -6.6, 1.75), (-0.35, 0, 1.0)), (f1, (-0.1, -6.8, 1.75), (0.35, 0, 1.0)), (N, (0.7, -7.0, 1.8), (1.0, 0, 1.0))], 34, "s")
    shake(f1 + 12, 12, 0.05)


def meadow(N, evening=False, dark=0.0, fog=None):
    """green hills with a few trees"""
    reset(N)
    sky, hor = ((0.40, 0.50, 0.64), (0.78, 0.80, 0.80)) if evening else ((0.42, 0.62, 0.88), (0.88, 0.93, 0.97))
    world(sky, hor, 0.80 if evening else 0.90, (0.78, 0.86, 1.0))
    s = light("SUN", (0, 0, 20), 2.0 if evening else 2.7, 1.8, (1.0, 0.93, 0.80))
    s.rotation_euler = (math.radians(50), 0, math.radians(-42))
    S.update(sun=s, sun0=2.0 if evening else 2.7)
    n = 120
    g = np.linspace(-70, 70, n)
    X_, Y_ = np.meshgrid(g, g + 45)
    Z_ = 9.5 * np.clip((Y_ - 16) / 60, 0, 1.4) ** 1.5 * (0.4 + 1.2 * _n2(X_ * 0.045 + 3, Y_ * 0.045, 6)) + 0.10 * (_n2(X_ * 0.6, Y_ * 0.6, 3) - 0.5)
    mesh("Hills", np.stack([X_.ravel(), Y_.ravel(), Z_.ravel()], 1), [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)],
         noise_mat("Grass4", (0.20, 0.33, 0.11), (0.42, 0.52, 0.22), 1.2, 0.95, 0.1, 0.8, 14, dist=0.05))
    ridges(evening)
    tufts()
    S["look_vig"] = 0.30
    return lambda x, y: 0.0


def ridges(evening=False):
    """blue mountain ranges behind the hills"""
    for k, (y, h, amp, c) in enumerate(((95, 14, 9, (0.24, 0.36, 0.42)), (130, 24, 13, (0.36, 0.49, 0.58)), (170, 36, 16, (0.50, 0.62, 0.72)))):
        x = np.linspace(-190, 190, 160)
        z = h + amp * (_n2(x * 0.020 + 7 * k, x * 0 + k, 11 + k) - 0.5) * 2 + 0.35 * amp * (_n2(x * 0.08, x * 0 + 3 * k, 5 + k) - 0.5)
        V = [(a, y, -4) for a in x] + [(a, y, b) for a, b in zip(x, z)]
        n = len(x)
        o = mesh("Ridge", V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], EM(f"Ridge{k}{evening}", tuple(q * (0.86 if evening else 1.05) for q in c), 1.0), smooth=False)
        o.visible_shadow = False


def tufts(n=900, seed=3):
    """grass blades near the camera"""
    rnd = random.Random(seed)
    V, F = [], []
    for k in range(9):
        a, h = rnd.uniform(0, 6.283), rnd.uniform(0.10, 0.24)
        x, y = 0.05 * math.cos(a), 0.05 * math.sin(a)
        i = len(V)
        w = 0.009
        V += [(x - w * math.sin(a), y + w * math.cos(a), 0), (x + w * math.sin(a), y - w * math.cos(a), 0), (x * 2.0 + 0.004, y * 2.0, h * 0.6), (x * 3.6, y * 3.6, h)]
        F += [(i, i + 1, i + 2), (i, i + 2, i + 3)]
    ms = []
    for k, c in enumerate(((0.24, 0.42, 0.12), (0.36, 0.52, 0.18), (0.48, 0.56, 0.24))):
        o = mesh("Tuft", V, F, M(f"Tuft{k}", c, 0.9, 0.1), (0, 0, -30), smooth=False)
        ms.append(o.data)
    for k in range(n):
        y = -7 + 26 * rnd.random() ** 1.3
        o = bpy.data.objects.new("tuft", ms[k % 3])
        link(o)
        s = rnd.uniform(0.45, 1.1)
        o.location, o.rotation_euler, o.scale = (rnd.uniform(-1, 1) * (3.0 + 0.62 * (y + 8)), y, 0), (0, 0, rnd.uniform(0, 6.28)), (s, s, s * rnd.uniform(0.7, 1.2))


def woods(n=46, seed=2, x=(-46, 46), y=(11, 60), gap=5.0, rnds=0.4):
    from mathutils.bvhtree import BVHTree
    o = next(q for q in bpy.data.objects if q.name.startswith("Hills"))
    t = BVHTree.FromPolygons([v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    rnd = random.Random(seed)
    P = []
    while len(P) < n:
        a, b = rnd.uniform(*x), rnd.uniform(*y)
        if abs(a) < gap and b < 24:
            continue
        h = t.ray_cast(Vector((a, b, 500)), Vector((0, 0, -1)))[0]
        if h:
            P.append((a, b, h.z - 0.3, rnd.uniform(0.55, 1.1)))
    pines(P, False, seed)


def in_rng(N):
    """the ranger who could not stop getting hit"""
    meadow(N, True)
    woods()
    P = ranger("Roy")
    rangerhat(P)
    H = [int(N * 0.40), int(N * 0.66)]

    def j(f):
        return sum(0.10 * math.sin(math.pi * min(1, (f - h) / 7)) for h in H if h <= f <= h + 7)
    P.mocap("77_02", 1, N + 2, start=4.0, face=8, at=(0, 0), look=lambda f: ((0.3, -2.0, 7.0), 0.7 * S2(f, 8, 24)),
            ik={"R": lambda f: ((-0.55, -0.22, 1.35), max([0] + [1 - (f - h) / 14 for h in H if h <= f < h + 14]), (-0.6, -0.2, 0.6), (0.2, -0.9, 0.2)),
                "L": lambda f: ((0.55, -0.22, 1.35), max([0] + [1 - (f - h) / 14 for h in H if h <= f < h + 14]), (0.6, -0.2, 0.6), (-0.2, -0.9, 0.2))})
    x, y, z = P.ob.location
    anim(P.ob, "location", lambda f: (x, y, z + j(f)), 1, None)
    storm((0, 1.5, 5.3), 1.7, 3, 22, 0.22)
    storm((-5, 7, 8.3), 2.6, 5, 18, 0.30)
    storm((5.5, 8, 8.6), 2.6, 7, 18, 0.30)
    for q, h in enumerate(H):
        bolt((0.3 - 0.5 * q, 0.9, 5.1), (0, 0.0, 1.98), h, 5, 5 + q, 0.045, 3, 1500)
        burst((0, -0.1, 1.95), h + 1, 7, 0.55, 0.13, 26, (0.30, 0.30, 0.32), 8 + q, 1.4, alpha=0.7)
    cam([(1, (1.0, -8.0, 1.5), (0.05, 0, 2.45)), (N, (0.2, -5.6, 1.35), (0, 0, 2.0))], 29, "s")
    shake(H[0], 8, 0.03)


def in_top(N):
    """above the clouds: the last step and something under a cloth"""
    ladder(N, energy=2.3)
    column(0, 60, 0, 3.0, 3.0)
    _veiled((0, 0, 60))
    for z, n, s, sd in ((50, 26, 7, 3), (44, 26, 12, 5), (56, 5, 2.2, 8)):
        puffs(n, (-60, 60, 7, 70) if s > 3 else (-9, 9, 3, 7), z, s, None, sd)
    puffs(5, (-16, -5, -3, 2), 53, 2.6, None, 4)
    puffs(5, (5, 16, -3, 2), 52, 2.8, None, 6)
    cam([(1, (-2.6, -12.0, 53.5), (0, 0, 58.6)), (N, (0.6, -8.4, 61.6), (0, 0, 61.0))], 34, "s")


def _veiled(loc, parent=None):
    """red cloth over something as tall as a person"""
    e = empty(loc, "Veil", parent)
    V, F = [], []
    n, k = 120, 30
    for i in range(k + 1):
        t = i / k
        for j in range(n):
            a = 2 * math.pi * j / n
            if t < 0.22:
                q = t / 0.22
                w, d, z = 0.50 * q ** 0.8, 0.13 + 0.11 * q, 1.96 - 0.05 * q ** 3
                d = 0.24 * q ** 0.8
            else:
                q = (t - 0.22) / 0.78
                w, d, z = 0.50 + 0.16 * q ** 1.4, 0.24 + 0.24 * q, 1.91 - 1.90 * q
            f = 1 + (0.10 * math.sin(a * 11 + 1.5 * math.sin(a * 2)) + 0.05 * math.sin(a * 23 + 1)) * max(0, (t - 0.18)) * 1.2
            V.append((w * f * math.sin(a), -d * f * math.cos(a), max(0.012, z)))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    o = mesh("Cloth", V, F, cloth_mat("VeilC", (0.72, 0.05, 0.08), folds=0.25), parent=e, sub=1, solid=0.01)
    return e, o


from human import cloth_mat  # noqa: E402

SCENES = {k: globals()[k] for k in ("hk_sky", "hk_fall", "hk_down", "hk_live", "hk_coin", "in_lad", "in_car", "in_rng", "in_top")}
