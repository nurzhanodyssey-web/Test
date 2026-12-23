"""Roy Sullivan, the ranger who was struck seven times."""
from lad4 import *
from lad4 import _mat
from q_hook import meadow, woods

SK = dict(dark=0.24)


def roy(hat=True, **k):
    P = ranger("Roy", **k)
    if hat:
        rangerhat(P)
    return P


def zap(p, f, seed=1, z0=5.4, dx=0.4, pw=1500, smoke=True):
    bolt((p[0] + dx, p[1] + 0.9, z0), p, f, 6, seed, 0.04, 3, pw)
    if smoke:
        burst((p[0], p[1] - 0.05, p[2]), f + 1, 8, 0.5, 0.13, 30, (0.30, 0.30, 0.32), 8 + seed, 1.4, alpha=0.7)


def rs_meet(N):
    """Shenandoah, 1942"""
    meadow(N, True)
    woods(58, 4)
    f1 = fr("struck")
    f2 = fr("survived")
    P = roy()
    s = root((2.0, 1.4, 0), -12)
    for x in (-0.95, 0.95):
        box((0.12, 0.12, 1.75), (x, 0.06, 0.87), wood("SgP", (0.24, 0.14, 0.08), (0.38, 0.24, 0.14)), 0.01, parent=s)
    pic(2.2, 0.953, "park.png", (0, -0.03, 1.32), (90, 0, 0), s, 0, 0.05)
    P.mocap("77_02", 1, N + 2, start=2.0, face=10, at=(-0.35, 0), look=lambda f: ((-0.1, -3.0, 1.7 + 4.0 * S2(f, f1 - 24, f1 - 8) * (1 - S2(f, f1 + 8, f1 + 18))), 0.8),
            ik={"R": lambda f: ((-0.92, -0.16, 1.28), max(0, 1 - max(0, f - f1) / 16) * (f >= f1), (-0.6, -0.2, 0.6), (0.2, -0.9, 0.2)),
                "L": lambda f: (lerp((0.24, -0.16, 1.28), (0.06, -0.42, 1.42), S2(f, f2 - 6, f2 + 4)), max(max(0, 1 - max(0, f - f1) / 16) * (f >= f1), S2(f, f2 - 6, f2 + 4)), lerp((0.6, -0.2, 0.6), (-0.1, -0.2, 1.0), S2(f, f2 - 6, f2 + 4)), lerp((-0.2, -0.9, 0.2), (-0.9, -0.2, 0.0), S2(f, f2 - 6, f2 + 4)))})
    thumb(P, "L", f2 - 6)
    P.blink([20, 60, f1 + 10, f1 + 14, f2 + 6])
    e = storm((-0.2, 1.4, 5.0), 1.7, 3, 22, 0.22)
    anim(e, "location", lambda f: (-0.2 - 7.0 * (1 - S2(f, 40, f1 - 6)), 1.4, 5.0), 1, None)
    x, y, z = P.ob.location
    anim(P.ob, "location", lambda f: (x, y, z + (0.10 * math.sin(math.pi * (f - f1) / 7) if f1 <= f <= f1 + 7 else 0)), 1, None)
    zap((-0.35, 0, 1.98), f1, 5)
    track("roy", (-0.35, 0, 1.0))
    cam([(1, (1.5, -6.6, 1.6), (0.55, 0, 1.45)), (f1 - 14, (0.7, -6.0, 1.5), (0.35, 0, 1.85)), (N, (0.1, -4.1, 1.45), (-0.05, 0, 1.52))], 31, "s")
    shake(f1, 8, 0.03)


def thumb(P, side, f0):
    """fist with the thumb up from f0 on"""
    P.curl(0.95, side)


def rs_seven(N):
    """same man, seven strikes, a counter runs"""
    meadow(N, True)
    woods(50, 9)
    P = roy()
    T_ = [fr("again") - 2, fr("again", 1) - 2]
    a, b = T_[1] + 14, N - 8
    H = [6] + T_ + [int(a + (b - a) * k / 3) for k in range(4)]
    S["hits"] = H
    F_ = lambda f: max([0] + [1 - (f - h) / 9 for h in H if h <= f < h + 9])  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=5.0, face=6, at=(0, 0), look=lambda f: ((0.1, -3.0, 2.2), 0.6),
            ik={"R": lambda f: ((-0.60, -0.16, 1.30), F_(f), (-0.6, -0.2, 0.6), (0.2, -0.9, 0.2)), "L": lambda f: ((0.60, -0.16, 1.30), F_(f), (0.6, -0.2, 0.6), (-0.2, -0.9, 0.2))})
    x, y, z = P.ob.location
    anim(P.ob, "location", lambda f: (x, y, z + sum(0.09 * math.sin(math.pi * (f - h) / 6) for h in H if h <= f <= h + 6)), 1, None)
    storm((0, 1.4, 5.0), 1.9, 3, 26, 0.22)
    storm((-4.2, 5.0, 6.6), 2.2, 6, 18, 0.30)
    storm((4.4, 5.0, 6.6), 2.2, 8, 18, 0.30)
    for k, h in enumerate(H):
        zap((0, 0, 1.98), h, 20 + k, dx=(-0.8, 0.7, -0.4, 0.9, -0.6, 0.5, 0.0)[k], pw=1000, smoke=k in (0, 2, 4, 6))
    track("roy", (0, 0, 2.0))
    cam([(1, (0.6, -6.2, 1.4), (0, 0, 2.05)), (N, (0.1, -4.8, 1.35), (0, 0, 1.85))], 30, "s")


def rs_hair(N):
    """hair on fire, water bucket"""
    meadow(N, True)
    woods(40, 12)
    P = roy(False, hair=(0.10, 0.07, 0.05), hair_style="fluffy")
    P.mocap("49_02", 1, N + 2, start=1.2, face=4, at=(0, 0), inplace=True, look=lambda f: ((0.0, -3.0, 1.8), 0.6),
            ik={"R": lambda f: ((-0.27 + 0.03 * math.sin(f * 0.8), -0.33, 1.49 + 0.06 * math.sin(f * 0.8)), 1.0, (0.25, 0.15, 0.95), (-0.5, 0.3, -0.9)), "L": lambda f: ((0.27 + 0.03 * math.sin(f * 0.8 + 2.4), -0.33, 1.49 + 0.06 * math.sin(f * 0.8 + 2.4)), 1.0, (-0.25, 0.15, 0.95), (0.5, 0.3, -0.9))})
    P.curl(0.15)
    e = empty((0, 0, 0), "Fire")
    P.attach(e, "head", (0, 0.03, 0.0), (0, 0, 0))
    hd = empty((0, 0, 0), "FireW")
    sc = bpy.context.scene

    def top(f):
        sc.frame_set(int(max(1, f)))
        return tuple(e.matrix_world.translation)
    TT = [top(f) for f in range(1, N + 3)]
    src = lambda b: tuple(np.array(TT[int(min(len(TT) - 1, max(0, b)))]) - (0, 0, 0.13))  # noqa: E731
    plume((0, 0, 1.86), (0.05, 0.1, 1.5), 2.2, 0.115, 13, -6, None, (1.0, 0.50, 0.10), 0.35, 3, 0.35, 1.0, src=lambda b: src(b))
    plume((0, 0, 1.84), (0.0, 0.1, 1.1), 2.0, 0.085, 10, -6, None, (1.0, 0.85, 0.35), 0.3, 5, 0.25, 1.0, src=lambda b: src(b))
    plume((0, 0, 2.05), (0.1, 0.2, 1.2), 0.7, 0.12, 34, -6, None, (0.22, 0.22, 0.24), 2.4, 7, 0.3, 0.6, src=lambda b: tuple(np.array(src(b)) + (0, 0, 0.35)))
    L_ = light("POINT", (0, -0.35, 2.35), 60, 0.2, (1.0, 0.55, 0.18))
    anim(L_.data, "energy", lambda f: 60 + 26 * noise1(f * 0.6, 3))
    S["look_bloom"], S["look_bloom_th"] = 0.35, 0.75
    cam([(1, (0.5, -3.9, 1.65), (0, 0, 1.62)), (N, (0.1, -3.1, 1.62), (0, 0, 1.72))], 32, "s")


def rs_cloud(N):
    """the cloud follows the car, stops when it stops, and looks innocent"""
    meadow(N, False)
    woods(70, 21, (-60, 60), (9, 55), 0.0)
    box((400, 5.4, 0.04), (0, 0.4, 0.02), _mat("Asph", lambda: noise_mat("Asph", (0.10, 0.10, 0.11), (0.17, 0.17, 0.18), 30, 0.95, 0.1, 0.4, 60)), 0)
    for k in range(-40, 60):
        box((1.7, 0.10, 0.012), (4.0 * k, 0.4, 0.046), M("LineY", (0.92, 0.80, 0.30), 0.7), 0)
    f1 = fr("he", 2)
    v = 7.2 / 24
    stop = f1 + 16

    def X(f):
        a = 16.0
        if f <= stop - a:
            return v * f
        t = min(1.0, (f - stop + a) / a)
        return v * (stop - a) + v * a * (t - t * t / 2)
    e = empty((0, 0, 0), "Go")
    c = car((0, -0.55, 0.04), 90, 1.0, (0.16, 0.36, 0.22), True, False, e)
    spin_wheels(c, [(1, 0), (N, 0)]) if False else None
    anim(e, "location", lambda f: (X(f), 0, 0), 1, None)
    anim(e, "rotation_euler", lambda f: (0, 0.012 * math.sin(f * 0.9) + 0.035 * math.exp(-((f - stop) / 5) ** 2), 0), 1, None)
    s = storm((0, 0, 0), 0.95, 5, 20, 0.26, flat=0.42)
    lag = lambda f: X(max(1, f - 7)) - 0.25 + 0.35 * math.exp(-((f - stop - 8) / 6) ** 2)  # noqa: E731
    anim(s, "location", lambda f: (lag(f), -0.3, 3.05 + 0.10 * math.sin(f * 0.22)), 1, None)
    r_ = empty((0, 0, 0), "RainE")
    rain((-0.85, 0.85, -0.75, 0.25), 2.6, 46, 3, r_, 0.30, 0.42)
    anim(r_, "location", lambda f: (lag(f), 0, 0), 1, None)
    h = f1 - 34
    for q, hh in enumerate((26, h)):
        P0 = bolt((X(hh) - 0.4, -0.3, 2.9), (X(hh) - 2.6 + 0.6 * q, -0.4, 0.05), hh, 4, 31 + q, 0.022, 2, 260)  # noqa: F841
    plume((0, -1.2, 0.12), (-0.8, 0, 0.35), 0.8, 0.16, 22, 1, stop, (0.62, 0.58, 0.52), 2.2, 9, 0.3, 0.5, src=lambda b: (X(b) - 1.9, -1.2, 0.12))
    track("cloud", s, (0, 0, 0.9))
    cam([(1, (X(1) + 3.4, -8.6, 1.7), (X(1) + 0.9, 0, 1.75))] + [(f, (X(f) + 3.4 - 3.0 * S2(f, 1, stop + 6), -8.6 + 1.2 * S2(f, 1, stop + 20), 1.7), (X(f) + 0.9 - 0.9 * S2(f, 1, stop), 0, 1.75)) for f in range(4, N, 3)] + [(N, (X(N) + 0.4, -7.3, 1.7), (X(N), 0, 1.8))], 31, "l", drift=0.004)


def rs_boss(N):
    """two men on a path; far away a flash; one of them has somewhere to be"""
    meadow(N, True)
    woods(56, 31, gap=2.0)
    f1, f2, f3 = fr("lightning"), fr("boss", 1), fr("see")
    box((60, 1.9, 0.03), (0, 0, 0.012), _mat("Path", lambda: noise_mat("Path", (0.38, 0.29, 0.19), (0.52, 0.41, 0.28), 5, 0.95, 0.1, 0.8, 22, dist=0.03)), 0)
    v = 0.62
    P = roy()
    P.mocap("104_19", 1, N + 2, start=0.3, face=90, at=(-1.2, -0.35), speed=v, look=lambda f: ((3.5, -1.2, 1.7), 0.6 * (1 - S2(f, f1, f1 + 8)) + 0.0))
    hold(P, f1 + 14, 10)
    B = guy("Boss", "suit", dict(jaw=0.9, cheeks=0.9, chin=0.6, nose=0.3), top=("short", (0.60, 0.54, 0.38)), pants=(0.22, 0.24, 0.16), hair=(0.40, 0.38, 0.36), beard="moustache", belly=0.8, skin="light")
    rangerhat(B)
    B.mocap("104_19", 1, N + 2, start=1.4, face=90, at=(-2.95, 0.35), speed=v, look=lambda f: ((3.5, -1.2, 1.7), 0.5))
    S["boss"] = (P, B)
    turnaway(B, f1 + 12, f2 + 2, f3 + 4, N)
    storm((9.5, 34, 13), 6.0, 5, 22, 0.24)
    for h, sd in ((f1 + 1, 3), (f1 + 15, 4)):
        bolt((9.0, 32, 13), (8.0 + sd * 0.3, 32, 5.5), h, 5, sd, 0.16, 3, 0)
        L_ = light("POINT", (8.0, 20, 14), 0, 3, (0.75, 0.86, 1.0))
        anim(L_.data, "energy", lambda f, h=h: 26000 * math.exp(-(f - h) / 3) if f >= h else 0)
    cam([(1, (0.9, -6.2, 1.6), (-0.9, 0, 1.45)), (f1, (1.3, -6.0, 1.6), (-0.1, 0, 1.5)), (N, (0.9, -5.2, 1.6), (0.25, 0, 1.45))], 30, "s")


def hold(P, f0, soft=10):
    """freeze a walking person from f0 on (the time runs out softly)"""
    ob = P.ob
    act = [c for c in fcurves(ob)]
    N = S["N"] + 2
    tm = lambda f: f if f < f0 else f0 + soft * (1 - math.exp(-(f - f0) / soft))  # noqa: E731
    for c in act:
        v = [c.evaluate(tm(f)) for f in range(1, N + 1)]
        c.keyframe_points.clear()
        c.keyframe_points.add(N)
        co = np.empty(2 * N, np.float32)
        co[0::2], co[1::2] = np.arange(1, N + 1), v
        c.keyframe_points.foreach_set("co", co)
        for k in c.keyframe_points:
            k.interpolation = "LINEAR"
        c.update()


def turnaway(P, stop, turn, go, N, k=1.75):
    """walks, stops at `stop`, turns round at `turn`, hurries off to the left from `go` on"""
    ob = P.ob
    fc = list(fcurves(ob))
    n = N + 2
    dt = 26                                                                 # length of one full step cycle at this speed (frames)

    def tm(f):
        if f < stop:
            return f
        a = stop + 8 * (1 - math.exp(-(f - stop) / 8))
        if f < turn:
            return a
        return a + max(0, f - turn) * k
    par = empty((0, 0, 0), "Turn")
    for c in fc:
        v = [c.evaluate(tm(f)) for f in range(1, n + 1)]
        c.keyframe_points.clear()
        c.keyframe_points.add(n)
        co = np.empty(2 * n, np.float32)
        co[0::2], co[1::2] = np.arange(1, n + 1), v
        c.keyframe_points.foreach_set("co", co)
        c.update()
    # after the turn the way walked is mirrored about the turning point
    bpy.context.scene.frame_set(int(turn))
    bpy.context.view_layer.update()
    bx, by = tuple(ob.matrix_world @ ob.pose.bones["root"].head)[:2]
    ob.parent = par
    A = lambda f: math.pi * S2(f, turn, turn + 13)  # noqa: E731
    anim(par, "rotation_euler", lambda f: (0, 0, A(f)), 1, None)
    anim(par, "location", lambda f: (bx - bx * math.cos(A(f)) + by * math.sin(A(f)), by - bx * math.sin(A(f)) - by * math.cos(A(f)), 0), 1, None)


def rs_fish(N):
    """a calm lake, a rod - and number seven"""
    meadow(N, True)
    woods(60, 41, (-40, 40), (16, 55), 0.0)
    f1 = fr("hit")
    m = sea((0.10, 0.24, 0.28), (0.04, 0.12, 0.16), 60, 0.8, 0.5, 0.06, (0, 0, -40), "Lake")
    wm = m.data.materials[0]
    mud = _mat("Mud", lambda: noise_mat("Mud", (0.20, 0.15, 0.09), (0.34, 0.27, 0.17), 4, 0.95, 0.1, 0.8, 18, dist=0.03))
    for z, g, mt in ((0.10, 1.05, mud), (0.13, 1.0, wm)):
        A = np.linspace(0, 2 * math.pi, 90, endpoint=False)
        W_ = 1 + 0.10 * np.sin(3 * A + 1) + 0.06 * np.sin(5 * A)
        mesh("LakeM", [(12.4 + 11.6 * g * w * math.cos(a), 6.4 + 7.6 * g * w * math.sin(a), z) for a, w in zip(A, W_)], [tuple(range(90))], mt, smooth=False)
    bank_ = mound((-1.0, 0.0, -0.1), 3.4, 2.6, 0.45, "dirt", None, 3, 0) if False else None  # noqa: F841
    box((3.9, 1.1, 0.10), (2.05, 0.0, 0.30), wood("Pier", (0.32, 0.22, 0.14), (0.48, 0.35, 0.23)), 0.01)
    for x in (0.4, 1.4, 2.6, 3.8):
        for sy in (-1, 1):
            cyl(0.06, 0.7, (x, 0.45 * sy, 0.12), wood("Pier", (0.32, 0.22, 0.14), (0.48, 0.35, 0.23)), n=14)
    P = roy()
    P.mocap("77_02", 1, N + 2, start=8.0, face=66, at=(1.3, 0), z=0.35, look=lambda f: ((6.0, -1.0, 0.6 + 5 * S2(f, f1 + 2, f1 + 8)), 0.7),
            ik={"R": lambda f: ((1.72, -0.26 - 0.30 * Fz(f), 1.48 + 0.18 * Fz(f)), 1.0, (0.75, -0.2, 0.4), (0.1, 0.7, -0.3)), "L": lambda f: ((1.95, -0.02 + 0.45 * Fz(f), 1.52 + 0.28 * Fz(f)), 1.0, (0.75, 0.1, 0.4), (0.0, -0.8, 0.1))})
    P.curl(0.85)
    rod = empty((1.80, -0.16, 1.50), "Rod")
    tube([(-0.35, 0, -0.14), (0.5, 0, 0.30), (1.5, 0, 0.92), (2.4, 0, 1.38)], 0.012, wood("RodW", (0.42, 0.26, 0.12), (0.58, 0.38, 0.20)), rod, 8, rs=[0.019, 0.016, 0.012, 0.009])
    tube([(2.4, 0, 1.38), (2.9, 0, 0.3), (3.1, 0, -1.42)], 0.0035, EM("FLine", (0.9, 0.92, 0.95), 0.8), rod, 4)
    sphere(0.07, (3.1, 0, -1.36), M("Bob", (0.88, 0.10, 0.08), 0.3), rod, 16)
    storm((1.9, 1.4, 5.2), 1.8, 3, 24, 0.22)
    zap((1.3, 0, 2.33), f1, 5, z0=5.2)
    cam([(1, (3.4, -7.0, 2.1), (2.9, 0, 1.70)), (N, (3.0, -5.9, 2.0), (2.5, 0, 1.80))], 31, "s")
    shake(f1, 8, 0.03)


def Fz(f):
    f1 = fr("hit")
    return max(0, 1 - (f - f1) / 12) if f >= f1 else 0.0


def rs_bear(N):
    """the bear wants the fish; Roy has a stick and no patience left"""
    meadow(N, False)
    woods(60, 51, gap=3.0)
    f1, f2 = fr("met"), fr("hit") - 3
    c = car((-5.2, 5.4, 0), 60, 1.0, (0.16, 0.36, 0.22), True, False)  # noqa: F841
    G_ = empty((1.45, 0.05, 0), "BG")
    b = bear((0, 0, 0), -78, 1.0, G_, "stand", 0.75)
    hit = f2 + 13
    a0, a1 = max(1, f1 - 40), f1 + 8                                        # he waddles out of the wood on his hind legs
    come = lambda f: S2(f, a0, a1)  # noqa: E731
    fall = lambda f: S2(f, hit + 3, hit + 20)  # noqa: E731
    mv = lambda f: S2(f, a0, a0 + 6) * (1 - S2(f, a1 - 6, a1 + 2)) + S2(f, hit + 6, hit + 12)  # noqa: E731
    anim(b, "location", lambda f: (4.6 * (1 - come(f)) + 1.5 * fall(f), 0.9 * (1 - come(f)), 0.05 * abs(math.sin(f * 0.36)) * mv(f)), 1, None)
    anim(b, "rotation_euler", lambda f: (math.radians(6 * math.sin(f / 9)) * S2(f, a1, a1 + 10) - 0.16 * math.exp(-max(0, f - hit) / 7) * (f >= hit) - 0.10 * fall(f), 0.10 * math.sin(f * 0.36) * mv(f), math.radians(-78 - 150 * fall(f))), 1, None)
    P = roy(False)
    sw = lambda f: S2(f, f2, f2 + 7) * (1 - S2(f, hit - 5, hit))  # noqa: E731
    dn = lambda f: S2(f, hit - 5, hit) * (1 - S2(f, hit + 8, hit + 24))  # noqa: E731

    def hand(f):
        a = lerp((-0.12, -0.42, 1.08), (-0.52, -0.10, 1.92), sw(f))
        return lerp(a, (0.30, -0.20, 1.62), dn(f))
    P.mocap("77_02", 1, N + 2, start=5.0, face=68, at=(-0.45, 0), look=lambda f: ((1.4, 0, 1.9), 0.8 * S2(f, f1 - 8, f1 + 4)),
            ik={"R": lambda f: (hand(f), 1.0, lerp(lerp((0.3, -0.5, -0.5), (-0.3, 0.1, 0.9), sw(f)), (0.9, 0.1, 0.0), dn(f)), lerp((0.0, 0.7, -0.5), (0.6, -0.6, 0.0), max(sw(f), dn(f))))})
    P.curl(0.9, "R")
    st = empty((0, 0, 0), "Stick")
    tube([(0, 0, -0.12), (0.015, 0, 0.35), (-0.01, 0.01, 0.72), (0.03, 0, 1.0)], 0.022, wood("StickW", (0.26, 0.16, 0.09), (0.42, 0.28, 0.17)), st, 10, rs=[0.020, 0.024, 0.026, 0.018])
    P.grip(st, "R", (0.035, 0.085, 0.0), (10, 0, 0))
    burst((1.25, -0.1, 1.98), hit, 9, 0.5, 0.10, 16, (0.98, 0.94, 0.80), 3, 0.6, alpha=0.9)
    track("bear", b, (0, -0.3, 2.35))
    cam([(1, (-0.6, -5.6, 1.6), (-0.25, 0, 1.25)), (f1, (0.2, -5.9, 1.6), (0.45, 0, 1.3)), (N, (0.6, -5.0, 1.6), (0.55, 0, 1.35))], 31, "s")
    shake(hit, 8, 0.03)


def rs_guin(N):
    """lucky or unlucky? our man takes one careful step away"""
    x0, z0 = X4["bolt"], H4["bolt"]
    f1, f2 = fr("honestly"), fr("good")
    lad4(N, "plane", hide=("bolt", "plane"))
    P = roy()
    P.mocap("77_02", 1, N + 2, start=9.0, face=4, at=(x0 + 0.30, -0.35), z=z0, look=lambda f: ((x0 + 0.1, -4.0, z0 + 1.6 + 0.3 * S2(f, f2, f2 + 9)), 0.7))
    P.blink([26, 70, 128])
    H_ = hero()
    H_.mocap("77_02", 1, N + 2, start=3.0, face=14, at=(x0 - 0.42, -0.35), z=z0, look=lambda f: (lerp((x0 + 0.3, -0.35, z0 + 1.7), (x0 - 0.2, -4.0, z0 + 1.6), 1 - S2(f, f1 - 16, f1 - 4) * (1 - S2(f, f2 - 6, f2 + 4))), 0.85))
    x, y, z = H_.ob.location
    st = lambda f: S2(f, f1 + 4, f1 + 16) * 0.24 + S2(f, f1 + 22, f1 + 34) * 0.22  # noqa: E731
    anim(H_.ob, "location", lambda f: (x - st(f), y, z + 0.025 * abs(math.sin(math.pi * st(f) / 0.23))), 1, None)
    s = storm((x0 + 0.30, 0.0, z0 + 2.75), 0.62, 5, 18, 0.26, flat=0.40)
    anim(s, "location", lambda f: (x0 + 0.30, -0.1, z0 + 2.72 + 0.04 * math.sin(f * 0.16) + 1.6 * (1 - S2(f, 1, 26))), 1, None)
    bolt((x0 + 0.1, -0.15, z0 + 2.6), (x0 + 0.30, -0.35, z0 + 1.98), f2 + 14, 4, 6, 0.018, 2, 160)
    track("roy", (x0 + 0.3, -0.35, z0 + 2.0))
    cam([(1, (x0 + 0.2, -6.8, z0 + 1.5), (x0 + 0.05, 0, z0 + 1.35)), (N, (x0 - 0.1, -4.9, z0 + 1.5), (x0 - 0.04, 0, z0 + 1.55))], 32, "s")


SCENES = {k: globals()[k] for k in ("rs_meet", "rs_seven", "rs_hair", "rs_cloud", "rs_boss", "rs_fish", "rs_bear", "rs_guin")}
