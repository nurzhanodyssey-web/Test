"""Vesna Vulovic. Quiet and respectful."""
from lad4 import *
from lad4 import _mat
from pr4 import _n2
from q_hook import skyworld, drift_clouds, _horizon, _mt, snowslope, lying_tail

NAVY = (0.10, 0.18, 0.42)
BLOND = (0.62, 0.46, 0.25)


def vesna(hat="pill", **k):
    return lady("Vesna", **dict(dict(top=NAVY, skirt=NAVY, hair=BLOND, hat=hat, long=0.105, look=dict(cheeks=0.35)), **k))


def vs_back(N):
    """back at the plane, now from below and calmer; date"""
    skyworld(N, sun=(56, 0, 40), e=2.9)
    r, a, b = airliner((0, 0, 0), 0, 1.0)
    _mt(-330, 60)
    _horizon()
    drift_clouds(40, (-330, 330, -380, 330), -62, 34, (0, 0.55, 0), 14)
    drift_clouds(4, (-30, -12, -30, 30), -7, 4.0, (0, 1.6, 0), 11, alpha=0.75)
    anim(r, "location", lambda f: (0, 0, 0.35 * math.sin(f / 26)), 1, None)
    anim(r, "rotation_euler", lambda f: (0, math.radians(2.0 * math.sin(f / 40)), 0), 1, None)
    cam([(1, (-26, -34, -3.0), (0, -4, 0.6)), (N, (-21, -24, 4.5), (0, -5.0, 0.4))], 32, "s", drift=0.004)


def _cabin(N):
    """tail end of the cabin, camera looks aft (+y)"""
    reset(N)
    world((0.70, 0.74, 0.80), (0.86, 0.86, 0.86), 0.35)
    R_, n = 1.62, 40
    wl = M("CabW", (0.80, 0.78, 0.72), 0.6)
    V, F = [], []
    ys = np.linspace(-3.5, 5.0, 12)
    for y in ys:
        for j in range(n + 1):
            a = math.radians(-128 + 256 * j / n)
            V.append((R_ * math.sin(a), y, 1.05 + R_ * math.cos(a)))
    for i in range(len(ys) - 1):
        for j in range(n):
            F.append((i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j))
    mesh("Cabin", V, F, wl)
    box((3.2, 9, 0.06), (0, 0.8, -0.03), M("CabF", (0.22, 0.27, 0.38), 0.95), 0)
    mesh("AftW", [(R_ * math.sin(math.radians(-128 + 256 * j / n)), 4.2, 1.05 + R_ * math.cos(math.radians(-128 + 256 * j / n))) for j in range(n + 1)], [tuple(range(n + 1))], M("CabA", (0.70, 0.66, 0.58), 0.7), smooth=False)
    box((0.78, 0.05, 1.9), (0, 4.16, 0.95), M("DoorA", (0.58, 0.54, 0.47), 0.5), 0.03)
    for sx in (-1, 1):
        for y in np.arange(-2.6, 3.9, 0.95):
            box((0.05, 0.30, 0.40), (sx * 1.585, y, 1.35), EM("CabWin", (0.78, 0.88, 1.0), 2.4), 0.02)
        box((0.42, 7.6, 0.26), (sx * 1.02, 0.6, 2.08), M("Bins", (0.88, 0.86, 0.80), 0.45), 0.08)
        for y in (-2.3, -1.4):
            _seat((sx * 0.98, y, 0))
            _seat((sx * 0.52, y, 0)) if False else None
    light("AREA", (0, -1.6, 2.35), 42, 1.2, (1.0, 0.95, 0.86), (0, 1.2, 0.8))
    light("AREA", (0, 2.6, 2.35), 34, 1.0, (1.0, 0.95, 0.86), (0, 2.6, 0.0))


def _seat(loc):
    e = root(loc, 0, 1)
    m = M("SeatB", (0.16, 0.24, 0.44), 0.85)
    box((0.86, 0.46, 0.14), (0, 0, 0.42), m, 0.05, parent=e)
    box((0.86, 0.14, 0.74), (0, 0.22, 0.80), m, 0.06, (-10, 0, 0), e)
    box((0.80, 0.30, 0.36), (0, 0, 0.18), M("CamG", (0.26, 0.27, 0.30), 0.4), 0.02, parent=e)


def foodcart(loc=(0, 0, 0), rz=0, parent=None):
    e = root(loc, rz, 1, parent, "Cart")
    al = M("Alu", (0.74, 0.76, 0.79), 0.32, 0.5, metal=0.75)
    box((0.34, 0.80, 0.94), (0, 0, 0.55), al, 0.02, parent=e)
    box((0.36, 0.82, 0.03), (0, 0, 1.03), M("CamG", (0.26, 0.27, 0.30), 0.4), 0.01, parent=e)
    for sy in (-1, 1):
        box((0.29, 0.012, 0.84), (0, sy * 0.402, 0.55), M("AluD", (0.62, 0.64, 0.68), 0.35, 0.5, metal=0.7), 0.01, parent=e)
        box((0.20, 0.03, 0.03), (0, sy * 0.415, 0.90), M("LatchR", (0.78, 0.10, 0.08), 0.5), 0.006, parent=e)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(0.045, 0.03, (sx * 0.13, sy * 0.32, 0.045), M("Dark", (0.06, 0.06, 0.07), 0.6), (0, 90, 0), e, 18)
    for k in range(5):
        cyl(0.028, 0.09, (-0.10 + 0.05 * (k % 3), -0.25 + 0.12 * k, 1.09), M("Cup", (0.93, 0.92, 0.88), 0.5), parent=e, n=16, r2=0.034)
    return e


def vs_cart(N):
    """the cart rolls back and holds her in the tail"""
    _cabin(N)
    f1 = fr("pinned")
    P = vesna()
    P.mocap("77_02", 1, N + 2, start=4.0, face=6, at=(0.12, 3.35), look=lambda f: ((0.1, -2.0, 1.3), 0.8),
            ik={"R": lambda f: ((-0.12, 2.86, 1.10), S2(f, f1 - 4, f1 + 6), (0.1, -0.9, 0.1), (0.0, 0.0, -1.0)), "L": lambda f: ((0.34, 2.86, 1.10), S2(f, f1 - 4, f1 + 6), (-0.1, -0.9, 0.1), (0.0, 0.0, -1.0))})
    P.curl(0.35)
    P.blink([14, 44, 70])
    x, y, z = P.ob.location
    anim(P.ob, "location", lambda f: (x, y + 0.24 * S2(f, f1, f1 + 6), z), 1, None)
    c = foodcart()
    t0 = f1 - 22
    q = lambda f: 0 if f < t0 else 1 if f > f1 + 2 else ((f - t0) / (f1 + 2 - t0)) ** 2  # noqa: E731
    anim(c, "location", lambda f: (0.12, -0.9 + 3.42 * q(f) - 0.05 * math.sin(math.pi * min(1, max(0, (f - f1 - 2) / 6))), 0.012 * abs(math.sin(f * 1.7)) * (0 < q(f) < 1)), 1, None)
    e = empty((0, 0, 0), "Shk")  # noqa: F841
    light("AREA", (0.1, 1.0, 1.9), 26, 0.7, (1.0, 0.96, 0.9), (0.1, 3.4, 1.3))
    cam([(1, (-0.55, -1.75, 1.62), (0.10, 3.2, 1.05)), (N, (-0.30, 0.20, 1.52), (0.12, 3.4, 1.12))], 27, "s", drift=0.014)
    shake(f1 + 2, 14, 0.035)
    shake(6, 40, 0.012, 9)


def vs_slope(N):
    """the tail slides down through the pines and comes to rest"""
    zf = snowslope(N, seed=12)
    r = root((0, 0, 0), 0, 1.0)
    e = empty((0, -12, 0), "T", r)
    plane_tail(e)
    from pr4 import _torn
    _torn(8, e, -0.9, 3, 1.69)
    stop = 52
    q = lambda f: 1 - max(0.0, 1 - f / stop) ** 2.4  # noqa: E731

    def pos(f):
        y = 46 - 37.0 * q(f)
        return (6.0 - 5.5 * q(f), y, zf(0, y) + 1.15 + 1.1 * math.exp(-f / 9.0) + 0.12 * abs(math.sin(f * 0.5)) * (1 - q(f)))
    anim(r, "location", pos, 1, None)
    anim(r, "rotation_euler", lambda f: (math.radians(9 - 14 * q(f)), math.radians(-10 + 22 * q(f)), math.radians(8 + 30 * q(f))), 1, None)
    plume((0, 0, 0), (0.0, 1.2, 1.5), 2.2, 0.75, 34, -4, stop, (0.95, 0.97, 1.0), 2.6, 4, 1.3, 0.8, src=lambda b: tuple(np.array(pos(max(1, b))) + (0, -1.0, -1.0)))
    for s, sd in ((-1, 5), (1, 7)):
        plume((0, 0, 0), (s * 1.8, 0.5, 1.1), 1.2, 0.55, 28, -4, stop, (0.95, 0.97, 1.0), 2.4, sd, 0.8, 0.8, src=lambda b, s=s: tuple(np.array(pos(max(1, b))) + (s * 1.5, -0.5, -1.1)))
    rnd = random.Random(6)
    for k in range(20):                                                     # snow walls pushed aside
        a, d = rnd.uniform(0, 6.283), rnd.uniform(3.0, 6.0)
        x, y = 0.5 + math.cos(a) * d, 9 + math.sin(a) * d
        o = sphere(rnd.uniform(0.35, 0.9), (x, y, zf(x, y) - 0.25), SNOWM(), None, 16, 1.4, 1.2, 0.55)
        anim(o, "scale", lambda f, o=o, y=y: (1.4 * S2(f, 24, stop) + 1e-3, 1.2 * S2(f, 24, stop) + 1e-3, 0.55 * S2(f, 24, stop) + 1e-3), 1, None)
    snowfall((-9, 9, -9, 9), 9, 220, 2, 0.05, 0.028)
    cam([(1, (4.5, -13.5, 4.6), (4.5, 22, 5.0)), (30, (4.2, -13.2, 4.2), (1.5, 11, 3.4)), (N, (3.4, -11.6, 3.6), (0.2, 7, 2.6))], 32, "s")
    shake(4, 46, 0.09)


def vs_man(N):
    """dusk; a man with a lantern climbs up to the wreck and kneels down"""
    zf = snowslope(N, seed=8)
    wd = [n for n in bpy.data.worlds]  # noqa: F841
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN":
            o.data.energy, o.data.color = 0.55, (0.62, 0.72, 1.0)
    world((0.16, 0.22, 0.38), (0.42, 0.48, 0.62), 0.42, (0.62, 0.72, 1.0))
    lying_tail(zf)
    f1, f2 = fr("medic"), fr("kept")
    H = guy("Bruno", "suit", dict(nose=0.8, jaw=0.3, chin=0.3, cheeks=0.2), top=("jacket", (0.23, 0.20, 0.15)), pants=(0.16, 0.15, 0.13), hair=(0.35, 0.32, 0.30), hat="beanie" if False else None, beard="full", belly=0.3, skin="light")
    go = 92
    P0, P1 = (-5.2, -4.2), (-1.35, 3.8)
    dx, dy = P1[0] - P0[0], P1[1] - P0[1]
    L_ = math.hypot(dx, dy)
    ux, uy = dx / L_, dy / L_
    S["lan"] = lambda f: (0.36 * uy + 0.24 * ux, -0.36 * ux + 0.24 * uy, 1.14 + 0.02 * math.sin(f * 0.4))
    H.mocap("104_19", 1, N + 2, start=0.3, face=math.degrees(math.atan2(P1[0] - P0[0], -(P1[1] - P0[1]))), at=(0, 0), inplace=True, speed=0.72, look=lambda f: ((0.2, 5.6, 2.0), 0.7),
            ik={"R": lambda f: (S["lan"](f), 1.0, (0.1, 0.25, -0.9), (-0.8, 0.1, 0.0))})
    Q = guy("BrunoQ", "suit", dict(nose=0.8, jaw=0.3, chin=0.3, cheeks=0.2), top=("jacket", (0.23, 0.20, 0.15)), belly=0.3)
    fa = math.degrees(math.atan2(P1[0] - P0[0], -(P1[1] - P0[1])))
    tx, ty = 0.25 - P1[0] - 0.62, 4.15 - P1[1]
    Q.mocap("22_21", 1, N + 2, start=0.3, face=fa - 40, at=(0, 0), inplace=True, look=lambda f: ((tx - 0.2, ty, 0.35), 1.0),
            ik={"R": lambda f: ((tx - 0.02, ty - 0.12, 0.44 + 0.008 * math.sin(f * 0.25)), 1.0, (0.8, 0.3, -0.5), (0, 0, -1)), "L": lambda f: ((tx - 0.05, ty + 0.16, 0.44 + 0.008 * math.sin(f * 0.25 + 1)), 1.0, (0.8, 0.0, -0.5), (0, 0, -1))})
    q = empty((0, 0, 0), "HV")
    H.ob.parent = q
    a = lambda f: min(1.0, f / go) - 0.06 * math.sin(math.pi * min(1.0, f / go)) * 0  # noqa: E731

    def pos(f):
        x, y = P0[0] + (P1[0] - P0[0]) * a(f), P0[1] + (P1[1] - P0[1]) * a(f)
        return (x, y, zf(x, y) + 0.02)
    anim(q, "location", pos, 1, None)
    ld = lantern((0, 0, 0), 1.7, None, 420)
    from q_roy import hold
    hold(H, go - 6, 8)
    blend(H, Q, go - 4, go + 16)
    gd = np.array(pos(go)) + (0.55, -0.95, 0)
    gd[2] = zf(gd[0], gd[1])
    anim(ld, "location", lambda f: tuple((np.array(pos(f)) + np.array(S["lan"](f)) + (0, 0, -0.42)) * (1 - S2(f, go - 4, go + 10)) + gd * S2(f, go - 4, go + 10)), 1, None)
    # Vesna, only her blue sleeve and hand under a blanket by the opening
    bl = cloth_mat("BlkW", (0.46, 0.16, 0.14), folds=0.5)
    x, y = 0.25, 4.15
    sphere(0.36, (x + 0.42, y, zf(x, y) + 0.19), bl, None, 30, 1.9, 0.86, 0.66)
    P = vesna(None)
    P.mocap("77_02", 1, N + 2, start=2.0, face=0, at=(0, 0))
    for fc in list(fcurves(P.ob)):
        if fc.data_path in ("location", "rotation_euler", "rotation_quaternion"):
            fc.mute = True
    P.ob.rotation_mode = "XYZ"
    P.ob.rotation_euler = (math.radians(-84), 0, math.radians(82))
    P.ob.location = (x + 0.95, y + 0.02, zf(x, y) + 0.10)
    snowfall((-9, 9, -9, 9), 9, 220, 2, 0.05, 0.028)
    S["look_bloom"] = 0.35
    cam([(1, (3.6, -9.6, 3.0), (-1.8, 2.0, 2.0)), (go, (2.0, -5.2, 2.7), (-0.6, 3.8, 1.55)), (N, (1.5, -2.2, 2.2), (-0.35, 4.0, 1.0))], 32, "s")


def vs_walk(N):
    """first steps along the rail"""
    reset(N)
    world((0.72, 0.82, 0.90), (0.92, 0.95, 0.97), 0.55)
    hospital(9, 4)
    light("AREA", (1.7, 1.2, 2.2), 120, 1.8, (0.92, 0.96, 1.0), (0, -0.5, 0.8))
    light("AREA", (-1.5, -2.8, 2.9), 80, 2.5, (1.0, 0.96, 0.90), (0, 0, 0.8))
    for y in (0.45, -0.75):
        tube([(-3.4, y, 0.92), (3.4, y, 0.92)], 0.024, ST(), None, 12)
        for x in (-3.2, 0.0, 3.2):
            cyl(0.02, 0.92, (x, y, 0.46), ST(), n=12)
    P = vesna(None, top=(0.86, 0.80, 0.84), skirt=(0.52, 0.30, 0.38), kind="long")
    P.mocap("104_19", 1, N + 2, start=0.3, face=90, at=(-0.95, -0.15), speed=0.62, look=lambda f: ((3.5, -1.8, 1.6), 0.6))
    vx = 0.0
    x0 = P.ob.location.x
    P.blink([18, 40])
    N_ = lady("Nurse", (0.80, 0.90, 0.95), (0.80, 0.90, 0.95), (0.35, 0.18, 0.08), "bun", hat="nurse", shoes=((0.92, 0.92, 0.93), (0.80, 0.80, 0.82)))
    N_.mocap("77_02", 1, N + 2, start=3.0, face=-62, at=(2.0, 0.12), look=lambda f: ((-0.3 + 0.03 * f, -0.15, 1.5), 0.9),
             ik={"R": lambda f: ((1.55, -0.25, 1.12 + 0.03 * math.sin(f * 0.3)), 0.9, (-0.8, -0.2, 0.2), (0.0, 0.1, 1.0)), "L": lambda f: ((1.62, 0.15, 1.16 + 0.03 * math.sin(f * 0.3)), 0.9, (-0.8, 0.0, 0.2), (0.0, -0.1, 1.0))})
    cam([(1, (0.5, -4.7, 1.55), (0.0, 0, 1.08)), (N, (0.9, -4.1, 1.5), (0.55, 0, 1.12))], 32, "s")


def vs_desk(N):
    """a desk, papers, and a little aeroplane in her hand"""
    reset(N)
    world((0.42, 0.62, 0.90), (0.90, 0.94, 0.98), 0.62)
    box((12, 10, 0.1), (0, -1, -0.05), checker("ShopF2", (0.82, 0.80, 0.74), (0.66, 0.64, 0.58), 0.8), 0)
    W_ = M("OfW", (0.78, 0.74, 0.62), 0.85)
    for x, w in ((-3.6, 4.8), (3.6, 4.8)):
        box((w, 0.12, 3.4), (x, 2.0, 1.7), W_, 0)
    box((2.4, 0.12, 0.9), (0, 2.0, 0.45), W_, 0)
    box((2.4, 0.12, 0.6), (0, 2.0, 3.1), W_, 0)
    fm = M("WinF", (0.95, 0.95, 0.94), 0.5)
    for x in (-1.2, 0.0, 1.2):
        box((0.07, 0.14, 1.95), (x, 1.98, 1.85), fm, 0.01)
    for z in (0.92, 2.80):
        box((2.5, 0.16, 0.07), (0, 1.97, z), fm, 0.01)
    # apron outside with a plane that rolls past
    box((160, 90, 0.1), (0, 52, -1.6), M("Apron", (0.50, 0.52, 0.53), 0.9), 0)
    r, a, b = airliner((0, 0, 0), 0, 0.62)
    r.rotation_euler.z = math.radians(-90)
    anim(r, "location", lambda f: (-26 + 0.13 * f, 34, 1.9), 1, None)
    s = light("SUN", (0, 0, 20), 2.6, 1.2, (1.0, 0.94, 0.84))
    s.rotation_euler = (math.radians(52), 0, math.radians(140))
    f1 = fr("airline")
    desk((0, 0, 0), 180, 1.9, 0.8)
    rnd = random.Random(3)
    for k in range(9):
        paper((-0.62 + rnd.uniform(-0.02, 0.02), 0.05 + rnd.uniform(-0.02, 0.02), 0.745 + 0.004 * k), rot=(0, 0, rnd.uniform(-6, 6)))
    paper((0.12, -0.10, 0.743), rot=(0, 0, 4))
    ph = root((0.66, 0.05, 0.74), -14)
    box((0.22, 0.20, 0.08), (0, 0, 0.04), M("PhoneR", (0.70, 0.08, 0.07), 0.3, coat=0.6), 0.03, parent=ph)
    tube([(-0.12, 0.02, 0.12), (-0.07, 0.02, 0.135), (0.07, 0.02, 0.135), (0.12, 0.02, 0.12)], 0.022, M("PhoneR", (0.70, 0.08, 0.07), 0.3, coat=0.6), ph, 12)
    P = vesna()
    fly = lambda f: S2(f, 8, 30) * (1 - S2(f, f1 + 14, f1 + 34))  # noqa: E731

    def pl(f):
        return (0.42 + (0.21 + 0.07 * math.sin(f * 0.085)) * fly(f), -0.10 + 0.06 * math.cos(f * 0.085) * fly(f), 0.86 + 0.24 * fly(f) + 0.04 * math.sin(f * 0.17) * fly(f))
    chair((0, 0.62, 0), 0)
    P.mocap("77_02", 1, N + 2, start=5.0, face=0, at=(0, 0.52), z=-0.30, look=lambda f: (lerp((0.1, -0.2, 0.75), pl(f), 0.3 + 0.7 * fly(f)), 0.95),
            ik={"L": lambda f: (tuple(np.array(pl(f)) + (0.02, 0.10, -0.08)), 1.0, (-0.1, -0.5, 0.8), (-0.8, -0.3, 0.0)), "R": lambda f: ((-0.22, 0.04, 0.80), 1.0, (0.3, -0.9, -0.1), (0.0, 0.0, -1.0))})
    P.curl(0.55, "L")
    P.blink([26, 60, 92])
    t = empty((0, 0, 0), "Toy")
    airliner((0, 0.25, 0), 0, 0.017, t)
    anim(t, "location", pl, 1, None)
    anim(t, "rotation_euler", lambda f: (0.10 * math.sin(f * 0.17), 0.25 * math.sin(f * 0.085 + 1.5) * fly(f), math.radians(62) + 0.25 * math.sin(f * 0.085)), 1, None)
    light("AREA", (-1.6, -2.6, 2.7), 85, 1.8, (1.0, 0.95, 0.86), (0, 0.3, 1.0))
    light("AREA", (2.4, -0.8, 2.4), 34, 1.4, (0.80, 0.90, 1.0), (0, 0.3, 1.0))
    cam([(1, (0.6, -3.0, 1.50), (0.08, 0.4, 1.10)), (N, (0.15, -2.35, 1.40), (0.08, 0.4, 1.13))], 31, "s")


def vs_high(N):
    """how high is that? the camera climbs up a pole past the highest mountain on Earth"""
    skyworld(N, sun=(54, 0, -48), e=3.0)
    k = 0.02                                                               # 1 m of picture = 50 m of world: 10,160 m = 203
    H = 10160 * k
    f1, f2 = fr("sixty") + 6, fr("record")
    # Everest 8,849 m
    n = 150
    g = np.linspace(-1, 1, n)
    X_, Y_ = np.meshgrid(g, g)
    d = np.sqrt((X_ * 1.0) ** 2 + (Y_ * 1.0) ** 2)
    a = np.arctan2(Y_, X_)
    q = np.clip(1 - d, 0, 1)
    rid = 0.45 + (np.clip(1 - q, 0, 1) ** 0.5) * (-0.45 + 1.0) * np.abs(np.sin(a * 2.5 + 1.4 + 2.2 * _n2(X_ * 3, Y_ * 3, 4)))
    Z_ = q ** 1.35 * (0.80 + 0.28 * rid) + 0.10 * q * (_n2(X_ * 9, Y_ * 9, 7) - 0.5) * 2 + 0.05 * q * (_n2(X_ * 24, Y_ * 24, 9) - 0.5)
    Z_ = Z_ / Z_.max() * 8849 * k
    mesh("Everest", np.stack([X_.ravel() * 150 + 96, Y_.ravel() * 150 + 120, Z_.ravel()], 1), [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)], _bigrock())
    i = int(np.argmax(Z_))
    track("eve", (X_.ravel()[i] * 150 + 96, Y_.ravel()[i] * 150 + 120, 8849 * k))
    terrain(40, 160, 900, 150, 70, 9, None, -26, 1.0, 0.0075, None, 1.5)
    # the measuring pole
    wh, rd = M("PoleW", (0.94, 0.94, 0.93), 0.5), M("PoleR", (0.84, 0.10, 0.08), 0.5)
    for q_ in range(0, 21):
        z0, z1 = 500 * k * q_, min(H, 500 * k * (q_ + 1))
        if z1 > z0:
            cyl(1.1, z1 - z0, (0, 0, (z0 + z1) / 2), rd if q_ % 2 else wh, n=28)
    cyl(2.6, 0.5, (0, 0, H + 0.2), G(), n=48)
    track("top", (0, 0, H + 0.4))
    e = root((0.0, 0, H + 3.4), 60, 0.36)
    airliner((0, 0, 0), 0, 1.0, e)
    for z, m, s in ((60, 9, 12), (105, 9, 14), (150, 8, 12)):
        puffs(m, (-150, 170, 30, 200), z, s, (1.0, 0.99, 0.98), int(z), None, alpha=0.9)
    Zf = lambda f: 10160 * k * S2(f, 2, f1)  # noqa: E731
    S["alt"] = lambda f: 10160 * S2(f, 2, f1)
    KK = [(f, (-20 + 10 * S2(f, 2, f1), -46 - 4 * S2(f, f1, N), Zf(f) + 6.0), (13 + 9 * S2(f, 2, f1), 0, Zf(f) + 1.0 - 9 * S2(f, f1 - 26, f1 + 10))) for f in range(1, N, 4)] + [(N, (-9, -51, H + 7.5), (22, 0, H - 8.5))]
    cam(KK, 30, "l", drift=0.003)


def _bigrock():
    return snowrock(0.50, 0.74)


def vs_quote(N):
    """years later, at a window with snow; her words go over the picture"""
    reset(N)
    world((0.50, 0.60, 0.76), (0.86, 0.90, 0.96), 0.35)
    box((9, 7, 0.1), (0, 0, -0.05), wood("OffF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.35, 0.3), 0)
    wl = M("Room4", (0.38, 0.34, 0.36), 0.85)
    box((3.2, 0.12, 3.2), (-2.9, 1.2, 1.6), wl, 0)
    box((3.4, 0.12, 3.2), (3.0, 1.2, 1.6), wl, 0)
    box((2.6, 0.12, 0.8), (0, 1.2, 0.4), wl, 0)
    box((2.6, 0.12, 0.6), (0, 1.2, 2.9), wl, 0)
    fm = M("WinF", (0.95, 0.95, 0.94), 0.5)
    for x in (-1.3, 0.0, 1.3):
        box((0.07, 0.12, 1.85), (x, 1.17, 1.70), fm, 0.01)
    for z in (0.80, 2.60):
        box((2.7, 0.18, 0.07), (0, 1.14, z), fm, 0.01)
    card(40, 24, EM("SkyW", (0.70, 0.80, 0.93), 1.0), (0, 24, 6), (90, 0, 0))
    P_ = [(-3.2, 7.5, -1.4, 0.7), (-1.2, 9.0, -1.6, 0.8), (2.2, 7.0, -1.5, 0.75), (3.8, 9.5, -1.4, 0.9), (0.8, 12, -1.6, 1.0), (-5, 12, -1.5, 1.0)]
    pines(P_, True, 5)
    box((40, 30, 0.2), (0, 17, -1.6), SNOWM(), 0)
    snowfall((-3, 3, 1.6, 5), 4, 190, 2, 0.018, 0.017)
    light("AREA", (0.1, 1.05, 1.75), 60, 1.8, (0.76, 0.87, 1.0), (-0.4, -1.0, 1.4))
    light("AREA", (-2.4, -2.2, 2.2), 26, 1.0, (1.0, 0.78, 0.52), (-0.4, 0.2, 1.4))
    P = vesna(None, top=(0.36, 0.40, 0.50), skirt=(0.18, 0.18, 0.22), hair=(0.74, 0.70, 0.64), kind="long", long=0.075, look=dict(cheeks=0.5, jaw=0.1))
    f1 = fr("i")
    P.mocap("77_02", 1, N + 2, start=7.0, face=112, at=(-0.62, 0.25), speed=0.6, look=lambda f: (lerp((1.2, 4.0, 1.5), (0.6, -3.0, 1.55), S2(f, f1, f1 + 22) * (1 - S2(f, N - 34, N - 12))), 0.9),
            ik={"R": lambda f: ((-0.30, 0.10, 1.12), 0.9, (0.5, 0.6, 0.3), (-0.4, 0.2, 0.8)), "L": lambda f: ((-0.28, 0.30, 1.06), 0.9, (0.3, -0.8, 0.2), (-0.6, 0.1, 0.7))})
    P.curl(0.3)
    P.blink([20, 52, 90, 112])
    cam([(1, (0.7, -3.3, 1.55), (0.25, 0, 1.45)), (N, (0.3, -2.7, 1.55), (0.15, 0, 1.48))], 33, "s", drift=0.008)


SCENES = {k: globals()[k] for k in ("vs_back", "vs_cart", "vs_slope", "vs_man", "vs_walk", "vs_desk", "vs_high", "vs_quote")}
