"""Charles Ponzi, Boston 1920: the street, the office, the coupons."""
from k5 import *
from k5 import _mat


def bostonian(k, name=None, **kw):
    n = name or f"Bo{k}"
    r = random.Random(k)
    if k % 3 == 2:
        c = ((0.56, 0.30, 0.34), (0.30, 0.42, 0.50), (0.58, 0.50, 0.34))[k // 3 % 3]
        return lady(n, c, tuple(x * 0.85 for x in c), ((0.24, 0.12, 0.06), (0.10, 0.07, 0.05), (0.50, 0.32, 0.14))[k // 3 % 3], z1=0.30, look=dict(nose=-0.3, nosew=-0.5, jaw=-0.6, lips=0.8, cheeks=0.4, smile=kw.get("smile", 0.8)))
    t = ("suit_tweed", "suit_brown", "suit_grey", "suit_blue")[k % 4]
    return suit(n, ((0.30, 0.25, 0.18), (0.24, 0.17, 0.12), (0.30, 0.31, 0.33), (0.13, 0.18, 0.30))[k % 4], dict(nose=0.3 + 0.3 * (k % 4), cheeks=0.3 * (k % 3), jaw=0.4 * (k % 2), smile=kw.get("smile", 0.8)),
                ("fedora", "boater", "bowler")[k % 3 if k % 5 else 0], ((0.34, 0.26, 0.18), (0.84, 0.72, 0.46), (0.11, 0.10, 0.10))[k % 3], texd=t, belly=0.25 * (k % 4), hair=((0.14, 0.09, 0.05), (0.40, 0.38, 0.36), (0.30, 0.17, 0.08))[k % 3], seed=k)


def boston(N, dusk=False, **k):
    day(N, (52, 0, -34) if not dusk else (68, 0, 40), 2.6, (0.42, 0.62, 0.88), (0.94, 0.92, 0.88), 0.62)
    street5("boston", 5.8, -4, 38, (3, 4), "eave", 5, 0.0, **k)
    clouds5(6, 120, 34, 200, 3, 26, 0.85)
    from pr2 import lamp_post as lp
    for y in (2, 12, 22):
        lp((4.6, y, 0.14), None, 0.95)


def freeze(n=8, seed=0, poses=("down", "waist", "hips", "chest")):
    return [stander(bostonian(k, f"Fb{k}"), 0, start=2 + 1.3 * k, R=poses[k % len(poses)]) for k in range(seed, seed + n)]


@sc("p1")
def p1(N):
    """Ponzi on a crate: come closer, ladies and gentlemen"""
    boston(N)
    f1 = fr("same")
    P = ponzi()
    act(P, N, (0, 2.2), 0, [(1, "hips"), (18, "present"), (f1, "up"), (f1 + 24, "present")], [(1, "down"), (18, "present"), (f1 + 24, "chest")], look=lambda f: ((2.2 * math.sin(f * 0.05), -3, 1.5), 0.95), start=4, z=0.55)
    trunk = box((1.1, 0.8, 0.55), (0, 2.2, 0.275), wood("CrW", (0.44, 0.30, 0.18), (0.62, 0.45, 0.29), 0.8, 0), 0.01)
    text("OFFER!", (0, 1.785, 0.16), 0.26, M("CrT", (0.16, 0.10, 0.06), 0.8))
    ms = freeze(6)
    crowd5(ms, [(-1.7, 0.6, 150), (-0.75, 0.1, 168), (0.45, -0.05, 184), (1.5, 0.5, 205), (-2.5, 1.7, 118), (2.5, 1.8, 240), (-1.3, -0.9, 160), (1.1, -0.9, 195), (0.1, -1.0, 180)], 5, jig=0.03)
    cam([(1, (2.4, -4.6, 2.2), (0, 2.0, 1.5)), (N, (0.4, -2.4, 1.95), (0, 2.1, 1.72))], 27, "s")


def poffice(N):
    inside(N, 0.52, (1.0, 0.94, 0.86))
    room(7.2, 7, 3.2, M("WallP", (0.72, 0.60, 0.40), 0.8, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.4)
    light("AREA", (-1.8, -2.8, 3.0), 150, 1.6, (1.0, 0.92, 0.78), (0, 0.6, 1.1))
    light("AREA", (2.6, -1.6, 2.6), 55, 1.4, (0.82, 0.90, 1.0), (0, 0.6, 1.1))
    desk((0, 0.8, 0), 0, 2.2, 0.85, 0.78)
    box((1.6, 0.06, 1.5), (-1.7, 3.56, 1.85), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.02)
    box((1.44, 0.08, 1.34), (-1.7, 3.54, 1.85), EM("Morn", (0.72, 0.88, 1.0), 1.3), 0)
    for q in (-0.24, 0.24):
        box((0.04, 0.10, 1.34), (-1.7 + q, 3.53, 1.85), M("FrW", (0.95, 0.94, 0.90), 0.6), 0)
    box((0.9, 0.5, 1.5), (2.4, 3.2, 0.75), M("CabG", (0.24, 0.36, 0.30), 0.5), 0.02)
    for z in (0.3, 0.72, 1.14):
        box((0.78, 0.03, 0.34), (2.4, 2.94, z), M("CabG2", (0.32, 0.46, 0.39), 0.5), 0.01)
        box((0.16, 0.03, 0.03), (2.4, 2.91, z), G(), 0.008)


@sc("p2")
def p2(N):
    """a pile goes over the desk, the calendar drops 45 leaves, a pile and a half comes back"""
    poffice(N)
    f1, f2 = fr("forty"), fr("plus") - 6
    P = ponzi()
    act(P, N, (0, 1.75), 0, [(1, "give"), (14, "waist"), (f2, "present")], [(1, "waist"), (f1, "pointup"), (f2, "present")], look=lambda f: ((0.5 * math.sin(f * 0.07), -3, 1.55), 0.95), start=4)
    s = empty((0, 0, 0), "S1")
    n = 0
    for i in range(3):
        for j in range(4):
            for k in range(2):
                bundle((-0.09 + 0.18 * k, -0.12 + 0.08 * j, 0.0142 * i), 0, 1.1, s)
    q = lambda f: S2(f, 2, 14)  # noqa: E731
    w = lambda f: S2(f, f2, f2 + 12)  # noqa: E731
    anim(s, "location", lambda f: (-0.45, 0.35 + 0.65 * q(f) - 0.60 * w(f), 0.785), 1, None)
    x = empty((0, 0, 0), "S2")
    for i in range(3):
        for j in range(2):
            for k in range(2):
                bundle((-0.09 + 0.18 * k, -0.04 + 0.08 * j, 0.0142 * i), 0, 1.1, x)
    anim(x, "location", lambda f: (-0.45, 0.40, 0.785 + 0.045 + 0.7 * (1 - ease(min(1, max(0, (f - f2 - 8) / 8)), "s"))), 1, None)
    show(x, f2 + 8)
    t = text("+50%", (0, 0, 0), 0.30, M("GrnT", (0.05, 0.42, 0.16), 0.5), ext=0.02)
    t.location = (0.02, 0.42, 0.80)
    pop(t, f2 + 12, 8)
    c = empty((0.62, 0.72, 1.10), "Cal")                                    # desk calendar: 45 leaves fly off
    c.rotation_euler = (math.radians(-12), 0, math.radians(-14))
    box((0.46, 0.05, 0.54), (0, 0.04, -0.02), M("CalB", (0.30, 0.18, 0.10), 0.6), 0.01, parent=c)
    box((0.42, 0.02, 0.48), (0, 0.008, 0), M("CalW", (0.96, 0.95, 0.92), 0.9), 0.004, parent=c)
    box((0.42, 0.024, 0.11), (0, 0.006, 0.185), M("CalR", (0.77, 0.13, 0.14), 0.8), 0.004, parent=c)
    M_ = M("CalI", (0.13, 0.13, 0.15), 0.8)
    st = [(1, "1")] + [(f1 + int(3.2 * i), str(v)) for i, v in enumerate((9, 18, 27, 36, 45))]
    for i, (fa, v) in enumerate(st):
        o = text(v, (0, -0.006, -0.17), 0.29, M_, parent=c, ext=0.001)
        show(o, None if i == 0 else fa, st[i + 1][0] - 1 if i + 1 < len(st) else None)
    for i in range(5):
        h = empty((0, -0.012, 0.12), "Lf", c)
        box((0.42, 0.002, 0.36), (0, 0, -0.18), M("CalW", (0.96, 0.95, 0.92), 0.9), 0, parent=h)
        t0 = st[i + 1][0] - 1
        anim(h, "rotation_euler", lambda f, t0=t0: (-2.2 * S2(f, t0, t0 + 6), 0, 0.4 * S2(f, t0, t0 + 8)), 1, None)
        anim(h, "location", lambda f, t0=t0: (0.25 * S2(f, t0, t0 + 9), -0.012 - 0.4 * S2(f, t0, t0 + 8), 0.12 - 1.4 * S2(f, t0 + 3, t0 + 14)), 1, None)
        show(h, t0, t0 + 14)
    cam([(1, (-0.2, -2.3, 1.75), (0, 1.1, 1.18)), (f1, (0.5, -1.7, 1.55), (0.15, 1.1, 1.18)), (f2, (0.1, -1.6, 1.62), (0, 1.0, 1.08)), (N, (0.0, -1.3, 1.55), (-0.02, 0.9, 1.05))], 29, "s")


@sc("p5")
def p5(N):
    """the first ones really get their money: they dance with it"""
    boston(N)
    f1 = fr("really") - 6
    r = random.Random(2)
    for k, (x, y, a) in enumerate(((-1.1, 0.7, 14), (0.0, 0.2, 0), (1.15, 0.8, -16))):
        p = bostonian((3, 2, 1)[k], f"Hp{k}", smile=1.5)
        s = empty((0, 0, 0), "Fan")
        for i in range(6):
            q = empty((0, 0, 0), "F", s)
            q.rotation_euler.y = math.radians(-32 + 13 * i)
            card(0.075, 0.175, note_mat(), (0, -0.0015 * i, 0.10), (90, 0, 0), q)
        g = [(1, "hold"), (f1 + 4 * k, "up"), (f1 + 4 * k + 18, "hold"), (f1 + 4 * k + 30, "up")]
        jz = lambda f, k=k: 0.10 * abs(math.sin(max(0, f - f1 - 4 * k) * 0.28))  # noqa: E731
        act(p, N, (x, y), a, g, [(1, "down"), (f1 + 4 * k, "up")], look=lambda f, x=x: ((x * 0.5, -5, 1.8), 0.9), start=3 + 2 * k)
        held(s, "R", (x, y), a, g, (0.0, -0.05, 0.03), (-6, 0, 0))
        e = empty((0, 0, 0), "Jmp")
        p.ob.parent = e
        s.parent = e
        anim(e, "location", lambda f, jz=jz: (0, 0, jz(f)), 1, None)
    for k in range(26):
        x, y, z0, v, ph = r.uniform(-2.4, 2.4), r.uniform(-0.8, 2.2), r.uniform(2.6, 5.2), r.uniform(0.022, 0.034), r.uniform(0, 6)
        q = card(0.156, 0.066, note_mat(), (0, 0, 0), (0, 0, 0), None, "Nt", 0.012, 5)
        anim(q, "location", lambda f, x=x, y=y, z0=z0, v=v, ph=ph: (x + 0.12 * math.sin(f * 0.12 + ph), y, max(0.02, z0 + 1.2 * (f < f1) * (1 - f / f1) - v * f)), 1, None)
        anim(q, "rotation_euler", lambda f, ph=ph: (0.9 * math.sin(f * 0.14 + ph), 0.8 * math.cos(f * 0.11 + ph), ph + f * 0.03), 1, None)
    cam([(1, (-0.6, -3.7, 1.35), (0, 1.0, 1.45)), (N, (0.3, -2.9, 1.45), (0, 1.0, 1.48))], 28, "s")


def queue_line(ms, pts, step=0.62, seed=3, jig=0.015):
    P = [np.array(p, float) for p in pts]
    out, r = [], random.Random(seed)
    for a, b in zip(P, P[1:]):
        L_ = np.linalg.norm(b - a)
        an = math.degrees(math.atan2((a - b)[0], -(a - b)[1]))
        for i in range(int(L_ / step)):
            p = a + (b - a) * (i * step / L_)
            out.append((p[0] + r.uniform(-0.06, 0.06), p[1] + r.uniform(-0.06, 0.06), an))
    return crowd5(ms, out, seed, jig=jig)


@sc("p6")
def p6(N):
    """from the office door the line runs down the street and round the corner"""
    boston(N, right=True)
    ms = freeze(9)
    queue_line(ms, [(3.6, 0.8), (3.2, 9), (3.0, 22), (-2.6, 25.5), (-3.6, 14), (-3.4, 6.5)], 0.70)
    sign5("PONZI & CO.", (4.75, 0.4, 0), -52, 1.6, 0.42, (0.93, 0.90, 0.80), (0.10, 0.14, 0.36), 0.27, 2.1)
    P = ponzi()
    act(P, N, (3.35, -0.25), -20, [(1, "present"), (30, "chest"), (50, "present")], "down", look=lambda f: ((2.0, 6, 1.6), 0.7) if f < N * 0.45 else ((0, -6, 2.4), 0.9), start=4)
    cam([(1, (2.1, -3.0, 1.65), (3.0, 2.4, 1.45)), (int(N * 0.35), (1.7, -3.4, 2.6), (2.2, 5, 1.2)), (N, (0.2, -7.2, 8.2), (0.4, 9.5, 0.4))], 27, "s")


def coupons(n, spread, h, seed=1, loc=(0, 0, 0), size=0.30):
    """heap of coupons: a cone covered with little papers"""
    r = random.Random(seed)
    m = tex("coupon.png", 0.9)
    V, F, UV = [], [], []
    for k in range(n):
        u = math.sqrt(r.random())
        a = r.uniform(0, 6.283)
        rad = spread * u
        z = h * (1 - u) ** 1.12 + 0.02
        s = size * r.uniform(0.85, 1.15)
        nx, ny, nz = math.cos(a) * h, math.sin(a) * h, spread
        l_ = math.sqrt(nx * nx + ny * ny + nz * nz)
        n_ = np.array((nx / l_ + r.uniform(-0.35, 0.35), ny / l_ + r.uniform(-0.35, 0.35), nz / l_))
        n_ /= np.linalg.norm(n_)
        t = np.cross(n_, (r.uniform(-1, 1), r.uniform(-1, 1), 0.3))
        t /= np.linalg.norm(t)
        b = np.cross(n_, t)
        c = np.array((rad * math.cos(a), rad * math.sin(a), z)) + n_ * r.uniform(0, 0.05)
        i = len(V)
        for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            V.append(tuple(c + t * x * s * 0.5 + b * y * s * 0.31))
        F.append((i, i + 1, i + 2, i + 3))
        UV += [(0, 0), (1, 0), (1, 1), (0, 1)]
    e = root(loc, 0, 1, None, "Heap")
    lathe([(spread * (1 - t), h * t ** 1.12 * 0.985) for t in np.linspace(0, 1, 12)], (0, 0, -0.01), M("CpU", (0.62, 0.70, 0.58), 0.95), (0, 0, 0), e, 48, cap=False)
    mesh("Cps", V, F, m, smooth=False, parent=e, uv=UV)
    return e


@sc("p8")
def p8(N):
    """a mountain of coupons grows behind him until he is a dwarf"""
    boston(N, end=False, right=False, left=False)
    e = coupons(9000, 26, 21, 2, (2, 40, 0), 1.5)
    f1 = fr("hundred") - 6
    anim(e, "scale", lambda f: (1, 1, max(0.02, ease(min(1, max(0, (f - f1 + 4) / 26)), "back"))), 1, None)
    P = ponzi()
    act(P, N, (-0.75, 0.6), 160, [(1, "hips"), (f1 + 14, "head")], [(1, "hips")], look=lambda f: ((2, 30, 2 + 16 * S2(f, f1, f1 + 22)), 0.95), start=5)
    t = text("160,000,000", (1.6, 11.5, 0.5), 1.9, M("NumR", (0.86, 0.06, 0.07), 0.4, coat=0.4), ext=0.2)
    pop(t, f1 + 10, 9)
    cam([(1, (0.4, -3.6, 1.1), (0.6, 20, 5.0)), (N, (0.2, -4.8, 1.0), (0.8, 20, 7.6))], 25, "s")
    shake(f1, 26, 0.03)


@sc("p9")
def p9(N):
    """next to the mountain: what there was in the whole world"""
    boston(N, end=False, right=False, left=False)
    coupons(9000, 26, 21, 2, (9, 44, 0), 1.5)
    f1 = fr("twenty") - 6
    p = coupons(70, 0.42, 0.17, 5, (0.40, 0.20, 0), 0.15)
    pop(p, f1, 9)
    P = ponzi()
    act(P, N, (-0.62, 0.55), 24, [(1, "down"), (f1 + 6, "low"), (f1 + 30, "shrug")], [(1, "down"), (f1 + 6, "point"), (f1 + 30, "shrug")], look=lambda f: (lerp((0.4, 0.2, 0.2), (0.1, -5, 1.5), S2(f, f1 + 26, f1 + 38)), 0.95), start=7)
    s = sign5("27,000", (0.86, 0.45, 0), -14, 0.62, 0.24, (0.97, 0.95, 0.88), (0.86, 0.06, 0.07), 0.17, 0.30)
    pop(s, f1 + 6, 8)
    cam([(1, (0.9, -4.4, 1.5), (1.4, 10, 3.0)), (f1, (0.4, -3.2, 1.35), (0.3, 4, 1.1)), (N, (0.2, -2.7, 1.30), (0.05, 2, 0.95))], 27, "s")


@sc("p11")
def p11(N):
    """bundles hop from hand to hand, from the back of the line to the front"""
    boston(N)
    n = 7
    xs = [-2.7 + 0.90 * k for k in range(n)]
    ps = []
    for k, x in enumerate(xs):
        p = bostonian((1, 2, 4, 5, 7, 8, 6)[k], f"Ln{k}", smile=0.9)
        act(p, N, (x, 1.0), -66, [(1, ((0.22, 0.34, 1.12), 1.0, (-0.2, 0.9, 0.2), (0.0, -0.2, 1.0)))], [(1, ((0.22, 0.34, 1.12), 1.0, (-0.2, 0.9, 0.2), (0.0, -0.2, 1.0)))], look=lambda f, x=x: ((x - 1.5, 0.3, 1.2), 0.8), start=2 + 1.5 * k)
    for j in range(5):
        b = empty((0, 0, 0), "Bd")
        for i in range(5):
            bundle((0, 0, 0.0185 * i), 0, 1.7, b)
        t0 = -14 + 12 * j

        def fn(f, t0=t0):
            u = (f - t0) / 9.0
            i = math.floor(u)
            w = ease(min(1, (u - i) / 0.8), "s")
            x = 3.1 - 0.90 * (i + w)
            return (x - 0.32, 0.76, 1.14 + 0.20 * math.sin(math.pi * w))
        anim(b, "location", fn, 1, None)
        anim(b, "rotation_euler", lambda f, t0=t0: (0, 0, 0.4 * math.sin((f - t0) * 0.35)), 1, None)
        show(b, max(1, t0))
    cam([(1, (1.8, -2.9, 1.55), (0.7, 1.0, 1.28)), (N, (-1.4, -2.7, 1.55), (-0.8, 1.0, 1.28))], 28, "s")


SCENES = SC
