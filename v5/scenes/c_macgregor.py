"""Gregor MacGregor and the country that never was: London, the dream, the quay, the empty beach."""
from k5 import *
from k5 import _mat


def londoner(k, name=None, **kw):
    n = name or f"Lon{k}"
    r = random.Random(k)
    C = [((52, 60, 78), (150, 130, 96)), ((84, 58, 40), (190, 176, 146)), ((44, 74, 60), (170, 150, 110)), ((74, 48, 78), (200, 186, 156)), ((38, 40, 46), (120, 112, 104))][k % 5]
    p = CA.gent(n, *C, (0.78, 0.72, 0.60), wig=False, hat=None, trim=(120, 104, 74), hair=((0.20, 0.12, 0.07), (0.46, 0.44, 0.42), (0.32, 0.20, 0.10))[k % 3], hs=("fluffy", "short")[k % 2], seed=40 + k, belly=0.2 * (k % 4), look=dict(nose=0.4 * (k % 4), cheeks=0.3 * (k % 3), jaw=0.3 * (k % 2), smile=kw.pop("smile", 0.8)))
    if k % 2 == 0:
        hat(p, "tophat", ((0.09, 0.09, 0.10), (0.30, 0.20, 0.13), (0.22, 0.24, 0.30))[k % 3], (0.04, 0.04, 0.05))
    return p


def london(N, dusk=False, **k):
    day(N, (54, 0, -36) if not dusk else (68, 0, 40), 2.3, (0.52, 0.66, 0.84), (0.92, 0.90, 0.84), 0.62)
    street5("london", 5.6, -4, 40, (2, 3), "step", 7, 0.0, **k)
    clouds5(6, 120, 30, 200, 7, 26, 0.8)
    for sx in (-1, 1):
        for y in (3, 13, 23):
            from pr2 import lamp_post as lp
            lp((sx * 4.4, y, 0.14), None, 0.9)


def tracked(P, N, go):
    """walk twice: first to learn the path of the hips, then with the hands bound to it. go(ik) starts the walk"""
    go(None)
    T = []
    for f in range(1, N + 3):
        bpy.context.scene.frame_set(f)
        w = P.bone_world("root")
        T.append((w.x, w.y))
    return lambda f: T[min(len(T) - 1, max(0, int(f) - 1))]


@sc("m2")
def m2(N):
    """London: the soldier in the red coat strides up the street, hats come off"""
    london(N)
    f1 = fr("MacGregor")
    P = macg()
    walk(P, N, (-0.5, 6.4), 0, 0.92, 1.5, look=lambda f: ((0.2, -9, 1.75), 0.9))
    ms = []
    for k in range(5):
        p = londoner(k)
        side = 1 if k % 2 else -1
        x, y = side * (1.75 + 0.18 * k), 5.6 - 1.7 * k
        act(p, N, (x, y), -side * 62, [(1, "down"), (18 + 16 * k, "chest")], "down", look=lambda f, y=y: ((-0.2, 6.4 - 0.043 * f, 1.6), 0.95), start=2 + 1.3 * k)
    CA2 = [stander(londoner(k, f"Fz{k}"), 0, start=2 + k) for k in (5, 7, 9)]
    crowd5(CA2, [(-3.4, 9, 30), (3.2, 12, -40), (-2.8, 16, 120), (2.4, 19, 200), (-3.6, 22, 60), (0.8, 25, 10)], 3)
    cam([(1, (0.5, -4.4, 1.0), (0.0, 7, 1.9)), (N, (0.0, -0.9, 1.45), (0.0, 7, 1.62))], 28, "s")


@sc("m3")
def m3(N):
    """a crown lands on his head"""
    london(N, left=True)
    f1 = fr("prince")
    P = macg(hatted=True)
    act(P, N, (0, 0), 0, [(1, "waist"), (f1 + 6, "present")], [(1, "waist"), (f1 + 6, "present")], look=lambda f: ((0.0, -6, 1.7 + 0.5 * (1 - S2(f, f1 - 2, f1 + 6)) * S2(f, 1, 6)), 0.95), start=5)
    bpy.context.scene.frame_set(f1)
    c, eL = P.hc()
    for o in P.parts:
        if any(k in o.name for k in ("crown", "pearl", "gems")):
            show(o, f1)
    h = P.bone_world("head")
    q = crownprop()
    x, y, z = h.x, h.y, 1.735
    anim(q, "location", lambda f: (x, y + 0.01, z + 1.2 * max(0, 1 - ((f - 1) / max(1, f1 - 1)) ** 2)), 1, None)
    anim(q, "rotation_euler", lambda f: (0.15 * math.sin(f * 0.5) * (f < f1 - 3), 0.1 * math.sin(f * 0.4) * (f < f1 - 3), 0), 1, None)
    show(q, None, f1)
    for k in range(4):
        sparkle((x - 0.13 + 0.09 * k, y - 0.14, z + 0.10 + 0.04 * (k % 2)), 0.10, f1 + 1 + 3 * k, 12, N)
    cam([(1, (0.0, -2.5, 1.62), (0, 0, 1.62)), (N, (0.0, -1.8, 1.55), (0, 0, 1.52))], 30, "s", dof=4)


def dream(N, corn=False, river=False, city=False, f=(1, 1, 1)):
    """the island of the brochure: a model that puts itself together"""
    day(N, (48, 0, -40), 2.8, (0.30, 0.66, 0.95), (0.80, 0.95, 1.0), 0.7)
    w = _mat("DSea", lambda: noise_mat("DSea", (0.06, 0.52, 0.66), (0.20, 0.70, 0.78), 0.8, 0.30, 0.3, 0.25, 3, dist=0.02))
    card(80, 80, w, (0, 10, -0.06), (0, 0, 0))
    gr = _mat("DGr", lambda: noise_mat("DGr", (0.24, 0.52, 0.14), (0.44, 0.68, 0.24), 3, 0.9, 0.1, 0.8, 18, dist=0.02))
    sd = M("DSand", (0.94, 0.84, 0.60), 0.9)
    r = random.Random(5)

    def blob(k, h0, h1, m, seed):
        rr = random.Random(seed)
        A = [rr.uniform(0.92, 1.08) for _ in range(9)]
        q = lambda a: np.interp(a / (2 * math.pi) * 9 % 9, range(10), A + [A[0]])  # noqa: E731
        n = 72
        V = [(3.0 * k * z[1] * q(2 * math.pi * j / n) * math.cos(2 * math.pi * j / n), 2.0 * k * z[1] * q(2 * math.pi * j / n) * math.sin(2 * math.pi * j / n), z[0]) for z in ((h0, 1.03), (h1 - 0.03, 1.0), (h1, 0.985)) for j in range(n)]
        F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(2) for j in range(n)] + [list(range(2 * n, 3 * n))]
        mesh("Isl", V, F, m)
    blob(1.10, -0.1, 0.04, sd, 5)
    blob(1.0, 0.0, 0.16, gr, 5)
    wd = noise_mat("DWd", (0.40, 0.28, 0.18), (0.58, 0.43, 0.29), 6)
    pl = noise_mat("DPl", (0.12, 0.38, 0.10), (0.30, 0.58, 0.18), 6)
    for k in range(16):
        a = r.uniform(-0.25, 3.4)
        q = r.uniform(0.82, 0.95)
        e = root((3.0 * q * math.cos(a), 2.0 * q * math.sin(a), 0.14), 0, 0.11)
        n0 = set(bpy.data.objects)
        palm4(0, 0, 1.0, wd, pl, r.uniform(-1, 1), k)
        for o in set(bpy.data.objects) - n0:
            o.parent = e
    for x, y, s in ((-1.4, 1.35, 0.9), (-0.6, 1.5, 1.2), (0.5, 1.5, 1.0), (1.4, 1.2, 0.8)):
        lathe([(0.62 * s, 0), (0.40 * s, 0.30 * s), (0.18 * s, 0.62 * s), (0.0, 0.80 * s)], (x, y, 0.12), _mat("DMt", lambda: noise_mat("DMt", (0.36, 0.44, 0.40), (0.52, 0.58, 0.48), 5, 0.9, 0.1, 1.0, 9, dist=0.05)), (0, 0, 0), None, 18)
        lathe([(0.21 * s, 0.57 * s), (0.10 * s, 0.70 * s), (0.0, 0.81 * s)], (x, y, 0.125), M("DSn", (0.97, 0.98, 1.0), 0.6), (0, 0, 0), None, 18)
    clouds5(6, 26, 7, 44, 3, 7, 0.95)
    return gr


@sc("m5")
def m5(N):
    """three harvests: three fields of corn shoot up one after another"""
    dream(N)
    st, cb = M("Stk", (0.30, 0.58, 0.16), 0.7), M("Cob5", (0.98, 0.76, 0.10), 0.4, coat=0.3)
    A = (2, max(8, N // 3), max(14, 2 * N // 3))
    for k, x in enumerate((-1.45, 0.0, 1.45)):
        e = root((x, -0.35, 0.16), 0)
        box((1.15, 1.15, 0.03), (0, 0, 0.01), M("Soil", (0.36, 0.22, 0.13), 0.95), 0.01, parent=e)
        V, F = [], []
        g = root((0, 0, 0.02), 0, 1, e)
        for i in range(6):
            for j in range(6):
                u, v = -0.46 + 0.184 * i, -0.46 + 0.184 * j
                tube([(u, v, 0), (u, v, 0.44)], 0.011, st, g, 6)
                for q in range(3):
                    a = 2.1 * q + i + j * 1.7
                    mesh("Lf", [(u, v, 0.10 + 0.1 * q), (u + 0.06 * math.cos(a) - 0.012 * math.sin(a), v + 0.06 * math.sin(a) + 0.012 * math.cos(a), 0.19 + 0.1 * q), (u + 0.13 * math.cos(a), v + 0.13 * math.sin(a), 0.14 + 0.1 * q), (u + 0.06 * math.cos(a) + 0.012 * math.sin(a), v + 0.06 * math.sin(a) - 0.012 * math.cos(a), 0.19 + 0.1 * q)], [(0, 1, 2, 3)], st, parent=g, smooth=False)
                sphere(0.028, (u + 0.012, v - 0.018, 0.33), cb, g, 10, 1, 1, 2.3)
        anim(g, "scale", lambda f, t=A[k]: (1, 1, max(0.001, ease(min(1, max(0, (f - t) / 9)), "back"))), 1, None)
        n = root((x, -1.12, 0.17), 0)
        cyl(0.17, 0.04, (0, 0, 0.17), M("Tk", (0.86, 0.08, 0.10), 0.4, coat=0.4), (90, 0, 0), n, 32, bevel=0.01)
        text(str(k + 1), (0, -0.022, 0.085), 0.24, M("White", (0.95, 0.95, 0.93), 0.5), parent=n)
        pop(n, A[k] + 3, 8)
    cam([(1, (-1.4, -4.2, 2.3), (-0.5, 0, 0.35)), (N, (0.6, -4.0, 2.0), (0.2, 0, 0.35))], 30, "s")


@sc("m6")
def m6(N):
    """a river that glitters with gold"""
    dream(N)
    P = [(-1.2, 1.35, 0.34), (-0.8, 0.9, 0.19), (-0.1, 0.55, 0.175), (0.4, 0.05, 0.172), (0.15, -0.5, 0.170), (-0.25, -0.95, 0.170), (0.0, -1.45, 0.170), (0.1, -1.93, 0.170)]
    t = np.linspace(0, 1, 60)
    X = [np.interp(t, np.linspace(0, 1, len(P)), [p[k] for p in P]) for k in range(3)]
    for q in range(3):
        X = [np.convolve(np.pad(x, 4, "edge"), np.ones(9) / 9, "valid") for x in X]
    V, F = [], []
    for i in range(60):
        w = 0.11 + 0.17 * t[i]
        V += [(X[0][i] - w, X[1][i], X[2][i] + 0.012), (X[0][i] + w, X[1][i], X[2][i] + 0.012)]
    F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(59)]
    mesh("Riv", V, F, M("RivW", (0.16, 0.56, 0.78), 0.08, 0.7))
    r = random.Random(7)
    for k in range(70):
        u, x0, s, sp = r.random(), r.uniform(-0.8, 0.8), r.uniform(0.022, 0.050), r.uniform(0.0035, 0.006)
        o = rock((0, 0, 0), s, k, None, G(), 0.5)

        def go(f, u=u, x0=x0, sp=sp):
            q = (u + sp * f) % 1.0
            i = q * 59
            w = 0.09 + 0.15 * q
            return (np.interp(i, range(60), X[0]) + x0 * w, np.interp(i, range(60), X[1]), np.interp(i, range(60), X[2]) + 0.02)
        anim(o, "location", go, 1, None)
        anim(o, "rotation_euler", lambda f, u=u: (f * 0.12 + u * 6, f * 0.09, u * 6), 1, None)
    for k in range(7):
        sparkle((r.uniform(-0.3, 0.4), r.uniform(-1.4, 0.2), 0.30), 0.16, 2 + 4 * k, 12, N)
    cam([(1, (0.9, -3.4, 1.25), (0.1, -0.4, 0.22)), (N, (0.2, -2.9, 0.95), (0.05, -0.3, 0.24))], 30, "s")


@sc("m7")
def m7(N):
    """cathedral, palace, opera pop out of the green"""
    dream(N)
    cl = {}
    for k, (w, x, kd, s, lb) in enumerate((("cathedral", -1.55, "cathedral", 1.05, "CATHEDRAL"), ("palace", 0.0, "palace", 1.18, "ROYAL PALACE"), ("opera", 1.60, "opera", 1.12, "OPERA"))):
        t = max(2, fr(w) - 4)
        e = temple(kd, None, (x, -0.10, 0.16), s)
        pop(e, t, 10, s)
        burst((x, -0.4, 0.2), t, 12, 0.9, 0.16, 22, seed=k, up=0.3, alpha=0.8)
        q = sign5(lb, (x, -1.02, 0.15), 0, 0.88 if k == 1 else 0.72, 0.17, (0.98, 0.95, 0.86), (0.62, 0.08, 0.10), 0.105, 0.10)
        pop(q, t + 5, 8)
    cam([(1, (-1.7, -4.1, 1.55), (-1.0, 0, 0.55)), (fr("palace"), (-0.2, -4.3, 1.5), (-0.1, 0, 0.55)), (N, (0.5, -4.4, 1.6), (0.25, 0, 0.55))], 30, "s")


def landoffice(N):
    inside(N, 0.50, (1.0, 0.94, 0.86))
    room(7.4, 7, 3.3, M("WallL", (0.38, 0.52, 0.46), 0.8, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), M("CeilL", (0.62, 0.62, 0.56), 0.9, 0.05), None, -3.4)
    light("AREA", (-1.8, -2.8, 3.0), 150, 1.6, (1.0, 0.92, 0.78), (0, 0.6, 1.1))
    light("AREA", (2.6, -1.6, 2.6), 60, 1.4, (0.86, 0.92, 1.0), (0, 0.6, 1.1))
    desk((0, 0.9, 0), 0, 2.3, 0.85, 0.80)
    e = sign5("LAND IN POYAIS", (0, 3.40, 0), 0, 2.9, 0.62, (0.96, 0.92, 0.80), (0.12, 0.30, 0.22), 0.36, 0)
    e.location.z = 2.35
    frame(1.0, 1.25, (-2.3, 3.42, 1.60), 0, T5 + "/deed.png")
    flagpole((2.5, 3.2, 0), 2.7, 1.2, None, (0.94, 0.94, 0.92), cross=(0.10, 0.44, 0.26))


@sc("m11")
def m11(N):
    """everybody wants a piece of paradise"""
    landoffice(N)
    P = macg(hatted=True)
    act(P, N, (0, 1.75), 0, [(1, "present"), (N // 2, "give")], [(1, "low")], look=lambda f: ((0.9 * math.sin(f * 0.09), -0.5, 1.5), 0.95), start=4)
    for k in range(4):
        x, y = (-1.75, -0.85, 0.80, 1.65)[k], (-0.05 if k % 2 else -0.35)
        p = londoner(k, smile=1.0)
        side = "up" if k % 2 else "point"
        act(p, N, (x, y), 180 - 14 * (1.5 - k), [(1, "down"), (4 + 7 * k, side)], [(1, "waist")], look=(0, 1.75, 1.6), start=2 + 2 * k)
    cam([(1, (1.1, -3.2, 2.05), (0, 1.0, 1.42)), (N, (0.1, -2.5, 1.85), (0, 1.1, 1.45))], 27, "s")


@sc("m12")
def m12(N):
    """gold coins one way, paper the other"""
    inside(N, 0.5, (1.0, 0.94, 0.86))
    card(5, 5, wood("LoD", (0.30, 0.17, 0.09), (0.46, 0.28, 0.15), 0.8, 0.0), (0, 0, 0), (0, 0, 0))
    light("AREA", (-1.0, -1.2, 2.2), 60, 1.0, (1.0, 0.92, 0.78), (0, 0, 0))
    light("AREA", (1.4, 0.8, 1.6), 20, 0.8, (0.8, 0.9, 1.0), (0, 0, 0))
    f1 = fr("swapped")
    a = empty((0, 0, 0), "Au")
    r = random.Random(3)
    for k, (x, y, n) in enumerate(((-0.10, -0.06, 9), (0.06, -0.10, 7), (-0.02, 0.08, 11), (0.14, 0.05, 5))):
        for i in range(n):
            cyl(0.062, 0.0125, (x + r.uniform(-0.004, 0.004), y + r.uniform(-0.004, 0.004), 0.007 + 0.0128 * i), G(), parent=a, n=36, bevel=0.0025)
    b = empty((0, 0, 0), "Pp")
    pn = _mat("PoyN", lambda: M("PoyN", (0.88, 0.84, 0.70), 0.9))
    for k in range(9):
        q = empty((r.uniform(-0.05, 0.05), r.uniform(-0.03, 0.03), 0.004 + 0.003 * k), "Nt", b)
        q.rotation_euler.z = r.uniform(-0.35, 0.35)
        box((0.40, 0.20, 0.0015), (0, 0, 0), pn, 0, parent=q)
        box((0.375, 0.175, 0.0018), (0, 0, 0), M("PoyB", (0.20, 0.42, 0.34), 0.9), 0, parent=q)
        box((0.36, 0.16, 0.0021), (0, 0, 0), pn, 0, parent=q)
        text("ONE DOLLAR", (0, 0.010, 0.0015), 0.044, M("PoyB", (0.20, 0.42, 0.34), 0.9), (0, 0, 0), parent=q, ext=0.0002)
        text("POYAIS", (0, -0.052, 0.0015), 0.044, M("PoyR", (0.60, 0.12, 0.12), 0.9), (0, 0, 0), parent=q, ext=0.0002)
    k = lambda f: S2(f, f1 + 2, f1 + 20)  # noqa: E731
    anim(a, "location", lambda f: (-0.46 + 0.92 * k(f), 0.12 + 0.10 * math.sin(math.pi * k(f)), 0), 1, None)
    anim(b, "location", lambda f: (0.46 - 0.92 * k(f), -0.10 - 0.12 * math.sin(math.pi * k(f)), 0), 1, None)
    for side, col, o, sg in (("L", (0.55, 0.42, 0.30), a, -1), ("R", (0.66, 0.10, 0.12), b, 1)):
        h = empty((0, 0, 0), "Slv", o)
        box((0.10, 0.62, 0.09), (sg * 0.02, 0.52 * (1 if side == "R" else -1) * -1, 0.09), M(f"Slv{side}", col, 0.85), 0.04, parent=h, seg=4) if False else None
    cam([(1, (0.12, -1.35, 1.25), (0, 0.0, 0.02)), (N, (-0.05, -1.10, 1.10), (0, 0.02, 0.04))], 34, "s")


def settler(k, name=None, smile=0.7):
    p = londoner(k + 20, name or f"Set{k}", smile=smile)
    return p


def quay(N, f0=0):
    day(N, (56, 0, 34), 2.4, (0.48, 0.66, 0.86), (0.95, 0.90, 0.82), 0.62)
    sea((0.10, 0.34, 0.42), (0.05, 0.18, 0.26), 900, 0.30, 0.7, 0.14, (0, 0, -1.6))
    st_ = _mat("Quay5", lambda: stone_mat("Quay5", (0.52, 0.48, 0.42), (0.42, 0.39, 0.35), (0.9, 0.5)))
    box((60, 7.6, 2.4), (0, -0.6, -1.2), st_, 0.05)
    for x in (-5.2, -1.6, 2.4, 6.2):
        lathe([(0.16, 0), (0.14, 0.30), (0.22, 0.42), (0.18, 0.50), (0.0, 0.52)], (x, 2.75, 0), M("Bol", (0.13, 0.13, 0.15), 0.4, coat=0.3), (0, 0, 0), None, 24)
    clouds5(7, 180, 36, 330, 8, 46, 0.85)


def trunk5(loc, rz=0, s=1.0, col=(0.42, 0.26, 0.15), parent=None):
    e = root(loc, rz, s, parent, "Trunk")
    m = wood(f"Trk{col}", tuple(c * 0.8 for c in col), tuple(min(1, c * 1.25) for c in col), 0.6, 0.1)
    box((0.80, 0.46, 0.42), (0, 0, 0.21), m, 0.02, parent=e)
    box((0.82, 0.48, 0.10), (0, 0, 0.46), m, 0.04, parent=e)
    for x in (-0.28, 0.28):
        box((0.05, 0.49, 0.54), (x, 0, 0.26), M("Dark", (0.06, 0.06, 0.07), 0.6), 0.006, parent=e)
    box((0.09, 0.02, 0.10), (0, -0.24, 0.36), G(), 0.004, parent=e)
    return e


@sc("m13")
def m13(N):
    """families with trunks on the quay, the ship waits"""
    quay(N)
    sailship((1.5, 13.0, -2.4), 78, 0.52, flag=((0.94, 0.94, 0.92), (0.10, 0.44, 0.26)))
    ms = [stander(settler(k), 0, start=2 + k, R=("down", "waist", "chest", "hold")[k % 4]) for k in range(4)]
    ld = [frz_lady(k) for k in range(3)]
    spots = [(-2.6, 0.9, 150), (-1.9, 0.3, 200), (-0.9, 1.3, 170), (0.1, 0.6, 190), (0.9, 1.5, 160), (1.8, 0.5, 210), (2.8, 1.2, 170), (-3.6, 1.6, 140), (3.8, 0.4, 200)]
    crowd5(ms + ld, spots, 5, jig=0.02)
    r = random.Random(2)
    for k in range(7):
        trunk5((-3.1 + 1.05 * k, -0.35 + r.uniform(-0.2, 0.2), 0), r.uniform(-25, 25), r.uniform(0.8, 1.05), ((0.42, 0.26, 0.15), (0.30, 0.34, 0.26), (0.46, 0.20, 0.14))[k % 3])
    cam([(1, (-2.2, -5.4, 2.4), (0.0, 6, 2.6)), (N, (0.6, -5.0, 2.0), (0.4, 6, 2.7))], 26, "s")


def frz_lady(k):
    p = lady(f"Ld{k}", ((0.46, 0.20, 0.22), (0.24, 0.32, 0.46), (0.40, 0.36, 0.22))[k % 3], ((0.40, 0.17, 0.19), (0.20, 0.27, 0.40), (0.34, 0.30, 0.18))[k % 3], ((0.22, 0.12, 0.06), (0.10, 0.07, 0.05), (0.50, 0.32, 0.14))[k % 3], kind="jacket", z1=0.12, hairdo="bob")
    return stander(p, 0, "waist", "waist", start=3 + 2 * k)


@sc("m14")
def m14(N):
    """the ship sails off, hands wave from the quay"""
    quay(N)
    e = sailship((-3.0, 24.0, -2.2), 128, 0.62, flag=((0.94, 0.94, 0.92), (0.10, 0.44, 0.26)))
    anim(e, "location", lambda f: (-3.0 + 0.058 * f, 24 + 0.050 * f, -2.2 + 0.10 * math.sin(f * 0.07)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.012 * math.sin(f * 0.06), 0.02 * math.sin(f * 0.05), math.radians(128)), 1, None)
    for k, (x, y) in enumerate(((-1.5, 1.4), (-0.3, 1.8), (0.9, 1.3))):
        p = settler(k)
        act(p, N, (x, y), 180, [(1, "up")], "down", look=(0, 24, 3), start=2 + 2 * k)
        fn = hand("R", (x, y), 180, "up")
        P0 = p
        P0.mocap("77_02", 1, N + 2, start=2 + 2 * k, face=180, at=(x, y), inplace=True, look=lambda f: ((0, 24, 3), 0.8),
                 ik={"R": lambda f, fn=fn, k=k: ((lambda q: ((q[0][0] + 0.13 * math.sin(f * 0.5 + k), q[0][1], q[0][2]), q[1], q[2], q[3]))(fn(f)))})
    cam([(1, (0.2, -3.6, 1.7), (0.2, 14, 3.3)), (N, (0.6, -2.8, 1.85), (1.2, 14, 3.2))], 27, "s")


def beach5(N, grey=0.0, jng=True, water_=True):
    """an empty tropical shore: sea in the back when looking to +y, jungle at -y ... turned round by the camera"""
    a = 1 - grey
    if grey > 0.5:
        reset(N)
        world((0.24, 0.29, 0.34), (0.44, 0.49, 0.52), 0.50, (0.72, 0.82, 0.95))
        s = light("SUN", (0, 0, 10), 0.7, 6.0, (0.80, 0.88, 1.0))
        s.rotation_euler = tuple(math.radians(q) for q in (40, 0, 30))
        S["look_vig"] = 0.5
    else:
        day(N, (44, 0, 36), 2.7, (0.36, 0.64, 0.90), (0.90, 0.94, 0.93), 0.62)
    c0, c1 = ((0.80, 0.70, 0.50), (0.93, 0.84, 0.64)) if grey < 0.5 else ((0.46, 0.43, 0.37), (0.56, 0.53, 0.46))
    town.ground((c0, c1), "Sand5", 60, 0.8)
    if water_:
        m = town.water((0.14, 0.58, 0.62) if grey < 0.5 else (0.26, 0.34, 0.38), -200, -5.5, 0.03)
    if jng:
        jungle((-20, 20), (7, 17), 70, 3)
        hill_ = [(-60, 3), (-30, 9), (-8, 12), (12, 16), (34, 10), (60, 4)]
        town.hill([h[0] for h in hill_], [h[1] for h in hill_], 60, noise_mat("HillJ", (0.16, 0.34, 0.20) if grey < 0.5 else (0.20, 0.28, 0.24), (0.28, 0.46, 0.26) if grey < 0.5 else (0.28, 0.36, 0.30), 0.3, detail=8), seed=4)


@sc("m15")
def m15(N):
    """a handful of people and their trunks on a huge empty beach"""
    beach5(N)
    ms = [stander(settler(k, smile=-0.4), 0, start=2 + k, R=("down", "head", "hips")[k % 3]) for k in range(3)] + [frz_lady(1)]
    crowd5(ms, [(-1.6, 1.2, 170), (-0.7, 0.6, 200), (0.4, 1.0, 160), (1.3, 0.4, 190), (2.1, 1.3, 150)], 4)
    r = random.Random(6)
    for k in range(4):
        trunk5((-2.4 + 1.5 * k, -0.4 + r.uniform(-0.3, 0.3), 0), r.uniform(-40, 40), 0.9, ((0.42, 0.26, 0.15), (0.30, 0.34, 0.26))[k % 2])
    clouds5(5, 90, 26, 150, 5, 20, 0.9)
    cam([(1, (0.0, -9.5, 5.2), (0, 5, 1.6)), (N, (0.0, -6.2, 2.6), (0, 5, 1.9))], 27, "s")


@sc("m16")
def m16(N):
    """the promised city as a ghost that goes out building by building; what stays is jungle"""
    beach5(N)
    gm = bpy.data.materials.new("Ghost")
    gm.use_nodes = True
    nt = gm.node_tree
    nt.nodes.clear()
    o, mx, tr, em, fz = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "Emission", "Fresnel"))
    em.inputs[0].default_value, em.inputs[1].default_value = (0.55, 0.86, 1.0, 1), 1.3
    fz.inputs[0].default_value = 1.35
    ad = nt.nodes.new("ShaderNodeMath")
    ad.inputs[1].default_value = 0.16
    nt.links.new(fz.outputs[0], ad.inputs[0])
    nt.links.new(ad.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    w1, w2, w3 = fr("palace"), fr("opera"), fr("poyais")
    for kd, x, s, t in (("palace", 0.0, 4.6, w1 + 5), ("opera", 4.6, 3.6, w2 + 5), ("cathedral", -4.3, 3.6, w3 + 5)):
        e = temple(kd, None, (x, 4.4, 0), s, gm)
        anim(e, "scale", lambda f, s=s, t=t: (s * (1 + 0.10 * S2(f, t - 4, t)), s, max(0.001, s * (1 - S2(f, t - 1, t + 5) ** 2))), 1, None)
        show(e, None, t + 6)
        burst((x, 4.0, 0.6), t, 14, 2.4, 0.5, 20, seed=int(x * 3) + 20, up=0.4, alpha=0.5)
    P = settler(1, smile=-0.6)
    f4 = fr("just")
    act(P, N, (-0.9, -0.6), 180, [(1, "down"), (f4, "head")], "down", look=(0, 6, 2.0), start=5)
    Q = settler(2, smile=-0.6)
    act(Q, N, (0.8, -0.3), 180, [(1, "down"), (w3, "shrug")], [(1, "down"), (w3, "shrug")], look=(0, 6, 2.0), start=8)
    clouds5(5, 90, 26, 150, 5, 20, 0.9)
    cam([(1, (0.0, -5.4, 1.75), (0, 4, 1.95)), (N, (0.0, -4.3, 1.55), (0, 4, 2.0))], 25, "s")


@sc("m17")
def m17(N):
    """rain, a poor shelter, a lantern"""
    beach5(N, 1.0)
    cv = _mat("Canv", lambda: noise_mat("Canv", (0.52, 0.48, 0.38), (0.64, 0.59, 0.47), 5, 0.95))
    for x, y, rz, s in ((-1.5, 2.6, 14, 1.0), (1.9, 3.4, -18, 1.15)):
        e = root((x, y, 0), rz, s)
        mesh("Tent", [(-1.3, -1.0, 0), (0, -1.0, 1.55), (1.3, -1.0, 0), (-1.3, 1.2, 0), (0, 1.2, 1.55), (1.3, 1.2, 0)], [(0, 1, 4, 3), (1, 2, 5, 4)], cv, parent=e, solid=0.02)
        tube([(0, -1.0, 0), (0, -1.0, 1.7)], 0.03, wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), e, 8)
    l_ = lantern((-1.5, 1.35, 0.02), 1.0, None, 30)
    P = settler(3, smile=-0.8)
    sit(P, N, (0.35, 1.6), 20, 0.42, 5, look=lambda f: ((0.0, 0.2, 0.3), 0.8), hands=((0.1, 1.2, 0.60), (0.5, 1.25, 0.60)))
    trunk5((0.35, 1.72, 0), 20, 0.86)
    trunk5((2.6, 1.0, 0), -30, 0.8, (0.30, 0.34, 0.26))
    rain((-5, 5, -1.0, 7), 6, 380, 3, None, 0.5, 0.75)
    f1 = fr("fever")
    for o in bpy.data.lights:
        if o.type == "POINT":
            e0 = o.energy
            anim(o, "energy", lambda f, e0=e0: e0 * (1 - 0.92 * S2(f, f1, f1 + 14)) * (1 + 0.1 * math.sin(f * 0.9)), 1, None)
    cam([(1, (0.6, -4.2, 1.6), (0, 2.4, 0.95)), (N, (0.2, -3.2, 1.35), (0, 2.4, 0.85))], 28, "s")


@sc("m18")
def m18(N):
    """grey sea, a few hats and trunks left on the sand"""
    beach5(N, 1.0, False, False)
    m = town.water((0.24, 0.32, 0.37), 6, 400, 0.02)
    w = M("HatS", (0.60, 0.50, 0.32), 0.9)
    r = random.Random(4)
    for k, (x, y) in enumerate(((-1.3, 0.4), (0.1, 1.3), (1.5, 0.2), (2.6, 2.0), (-2.7, 1.9))):
        c = (0.10, 0.10, 0.11) if k % 2 else (0.56, 0.44, 0.27)
        lathe([(p[0] * 1.4, max(0.0, (p[1] - 0.045) * 1.4)) for p in HATS["tophat" if k % 2 else "straw"]], (x, y, 0.0), M(f"Felt{c}", c, 0.92), (r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(0, 90)), None, 48)
    trunk5((-0.5, 2.4, -0.05), 24, 0.95)
    trunk5((1.0, 3.0, -0.10), -40, 0.85, (0.30, 0.34, 0.26))
    clouds5(6, 200, 34, 300, 5, 60, 0.4)
    cam([(1, (0.2, -3.8, 1.25), (0.1, 6, 0.75)), (N, (0.2, -2.9, 1.05), (0.1, 6, 0.78))], 27, "s")


@sc("m19")
def m19(N):
    """back in London the survivors stand up for him"""
    london(N, True)
    f1 = fr("defended") - 6
    P = macg()
    act(P, N, (0, 1.35), 0, "chest", "down", look=lambda f: ((0.8 * math.sin(f * 0.07), -6, 1.9), 0.9), start=4)
    s = sign5("HE IS A GOOD MAN", (0, 0.22, 0), 0, 1.75, 0.36, (0.95, 0.91, 0.80), (0.62, 0.08, 0.10), 0.19, 0)
    for sx in (-1, 1):
        cyl(0.018, 2.0, (sx * 0.80, 0.03, -0.80), wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), parent=s, n=12)
    anim(s, "location", lambda f: (0, 0.22, 1.86 - 1.9 * (1 - ease(min(1, max(0, (f - f1) / 9)), "back"))), 1, None)
    for k, (x, y, a) in enumerate(((-1.15, 0.45, 14), (1.15, 0.45, -14))):
        p = settler(k + 1, smile=-0.3)
        act(p, N, (x, y), a, [(1, "down"), (f1 + 2, "hold" if k else "chest")], [(1, "down"), (f1 + 2, "chest" if k else "hold")], look=lambda f, x=x: ((x * 0.4, -5, 1.6), 0.9), start=3 + 3 * k)
    cam([(1, (1.5, -4.4, 1.5), (0, 0.8, 1.45)), (N, (0.2, -3.4, 1.55), (0, 0.8, 1.50))], 27, "s")


SCENES = SC
