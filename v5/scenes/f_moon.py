"""The great Moon hoax of 1835: New York, the giant telescope, the animals of the Moon."""
from k5 import *
from k5 import _mat
import importlib.util as _iu


def _sib(f):
    sp = _iu.spec_from_file_location(f, _os_path(f))
    m = _iu.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def _os_path(f):
    import os
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), f + ".py")


def newyork(N, dusk=False, **k):
    day(N, (52, 0, -34) if not dusk else (68, 0, 40), 2.5, (0.44, 0.64, 0.90), (0.96, 0.93, 0.86), 0.62)
    street5("york", 5.8, -4, 38, (2, 3), "eave", 9, 0.0, **k)
    clouds5(6, 120, 32, 200, 5, 26, 0.85)
    from pr2 import lamp_post as lp
    for y in (2, 12, 22):
        lp((-4.6, y, 0.14), None, 0.9)


def yorker(k, name=None, **kw):
    L = _sib("c_macgregor").londoner
    if k % 3 == 2:
        return CA.dame(name or f"Yd{k}", ((0.52, 0.22, 0.24), (0.24, 0.36, 0.46), (0.46, 0.40, 0.20))[k // 3 % 3], ((0.58, 0.28, 0.30), (0.30, 0.42, 0.52), (0.52, 0.46, 0.26))[k // 3 % 3], None, None, ((0.30, 0.16, 0.08), (0.12, 0.08, 0.05), (0.52, 0.32, 0.14))[k // 3 % 3], cap=False, seed=100 + k)
    return L(k + 30, name or f"Yk{k}", **kw)


@sc("o1")
def o1(N):
    """a newsboy runs up the street and shouts"""
    newyork(N)
    f1 = fr("august")
    B = guy("Boy", "worker", dict(nose=-0.3, jaw=-0.5, cheeks=0.7, smile=1.2), top=("long", (0.62, 0.44, 0.26)), pants=(0.30, 0.26, 0.22), hat="flatcap", hair=(0.40, 0.22, 0.10), hair_style="fluffy", scale=0.80)
    act(B, N, (0.1, 1.0), 0, [(1, "up")], [(1, "waist")], look=lambda f: ((1.5 * math.sin(f * 0.1), -5, 1.5), 0.9), start=3)
    n = news((0, 0, 0), 0.40, 0.56, "news_sun.png")
    held(n, "R", (0.1, 1.0), 0, "up", (0.0, -0.05, 0.20), lambda f: (0, 7 * math.sin(f * 0.35), 0), z=-0.30)
    e = empty((0, 0, 0), "J")
    B.ob.parent = e
    n.parent = e
    anim(e, "location", lambda f: (0, 0, 0.07 * abs(math.sin(f * 0.26))), 1, None)
    ms = [stander(yorker(k), 0, start=2 + k, R=("down", "waist", "hips")[k % 3]) for k in range(5)]
    crowd5(ms, [(-2.6, 3.0, 40), (-1.9, 5.5, 20), (2.4, 3.2, -40), (1.7, 6.0, -20), (3.0, 7.4, -60), (-3.2, 8, 60), (0.2, 10, 0)], 3)
    st_ = root((0.95, 1.1, 0), 8)
    for i in range(12):
        box((0.44, 0.30, 0.045), (0.006 * (i % 3), 0, 0.03 + 0.048 * i), M(f"Nst{i % 2}", (0.86, 0.83, 0.74) if i % 2 else (0.78, 0.75, 0.66), 0.95), 0.004, parent=st_)
    card(0.29, 0.42, tex("news_sun.png", 0.9), (0, 0, 0.032 + 0.048 * 11 + 0.026), (0, 0, 90), st_)
    cam([(1, (-1.2, -4.0, 1.2), (0.0, 3, 1.55)), (N, (-0.3, -2.4, 1.35), (0.15, 3, 1.45))], 28, "s")


@sc("o2")
def o2(N):
    """the press: sheet after sheet lands on the pile"""
    inside(N, 0.45, (1.0, 0.92, 0.80))
    room(6, 6, 3.0, M("WallPr", (0.38, 0.27, 0.20), 0.85, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.4)
    light("AREA", (-1.4, -1.8, 2.7), 120, 1.0, (1.0, 0.90, 0.72), (0, 0.2, 0.8))
    light("AREA", (2.0, 0.6, 2.2), 45, 1.0, (0.80, 0.90, 1.0), (0, 0.2, 0.8))
    desk((0, 0.2, 0), 0, 1.9, 0.95, 0.74)
    ir = M("PrsI", (0.13, 0.14, 0.16), 0.4, 0.5, coat=0.3)
    for sx in (-1, 1):                                                       # iron hand press
        box((0.10, 0.14, 1.15), (sx * 0.52, 0.42, 1.32), ir, 0.02)
    box((1.24, 0.18, 0.16), (0, 0.42, 1.94), ir, 0.04)
    sphere(0.10, (0, 0.42, 2.06), G(), None, 20)
    pl = empty((0, 0, 0), "Pl")
    box((0.86, 0.62, 0.07), (0, 0.24, 0), ir, 0.015, parent=pl)
    cyl(0.07, 0.6, (0, 0.42, 0.30), ST(), parent=pl, n=24)
    T = 9
    anim(pl, "location", lambda f: (0, 0, 1.42 - 0.40 * max(0, math.sin(2 * math.pi * f / T)) ** 2), 1, None)
    for i in range(16):
        q = empty((0, 0, 0), "Sh")
        card(0.52, 0.72, tex("news_sun.png", 0.9), (0, 0, 0), (0, 0, 0), q)
        t = -44 + T * i
        rz = random.Random(i).uniform(-7, 7)
        k = lambda f, t=t: ease(min(1, max(0, (f - t) / 7)), "s")  # noqa: E731
        anim(q, "location", lambda f, k=k, i=i: (0.0, 0.24 - 0.62 * k(f), 0.99 - (0.99 - 0.750 - 0.004 * i) * k(f) + 0.14 * math.sin(math.pi * k(f))), 1, None)
        anim(q, "rotation_euler", lambda f, k=k, rz=rz: (0.25 * math.sin(math.pi * k(f)), 0, math.radians(rz) * k(f)), 1, None)
        show(q, max(1, t))
    cam([(1, (0.9, -1.8, 1.9), (0.0, 0.1, 0.98)), (N, (0.15, -1.25, 1.75), (0.0, -0.15, 0.80))], 30, "s")


def telescope(loc=(0, 0, 0), s=1.0, el=40, rz=0):
    """gigantic brass telescope on a wooden cradle; muzzle towards -y raised by el; returns the pivot"""
    e = root(loc, rz, s, None, "Tele")
    wd = wood("TelW", (0.36, 0.22, 0.12), (0.52, 0.34, 0.20), 0.6, 0.1)
    for sx in (-1, 1):
        for y in (-0.9, 0.9):
            tube([(sx * 1.0, y * 1.4, 0), (sx * 0.62, 0, 2.3)], 0.09, wd, e, 8)
        tube([(sx * 1.0, -1.26, 0.35), (sx * 1.0, 1.26, 0.35)], 0.07, wd, e, 8)
        cyl(0.16, 0.10, (sx * 0.60, 0, 2.3), G(), (0, 90, 0), e, 24)
    tube([(-1.0, -1.2, 0.3), (1.0, -1.2, 0.3)], 0.07, wd, e, 8)
    tube([(-1.0, 1.2, 0.3), (1.0, 1.2, 0.3)], 0.07, wd, e, 8)
    p = empty((0, 0, 2.3), "Piv", e)
    p.rotation_euler.x = -math.radians(el)
    br = M("BrsT", (0.78, 0.55, 0.22), 0.30, metal=1.0)
    lt = M("LthT", (0.22, 0.30, 0.28), 0.5, coat=0.3)
    lathe([(0.10, 2.6), (0.13, 2.6), (0.13, 2.2), (0.20, 2.15), (0.20, 1.3), (0.24, 1.25)], (0, 0, 0), br, (90, 0, 0), p, 40, cap=False) if False else None
    for r0, r1, y0, y1, m in ((0.13, 0.13, 2.7, 2.2, br), (0.22, 0.24, 2.2, 1.2, lt), (0.30, 0.34, 1.2, -0.4, lt), (0.42, 0.50, -0.4, -2.6, lt)):
        V, F, n = [], [], 40
        for y, r in ((y0, r0), (y1, r1)):
            for j in range(n):
                a = 2 * math.pi * j / n
                V.append((r * math.cos(a), y, r * math.sin(a)))
        F = [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)] + [list(range(n))]
        mesh("Tb", V, F, m, parent=p)
        for y, r in ((y0, r0), (y1, r1)):
            cyl(r + 0.035, 0.10, (0, y, 0), br, (90, 0, 0), p, 40, bevel=0.01)
    cyl(0.47, 0.03, (0, -2.66, 0), M("LnsT", (0.30, 0.52, 0.72), 0.05, 0.9, coat=1.0), (90, 0, 0), p, 40)
    sphere(0.10, (0, 2.78, 0), M("Dark", (0.06, 0.06, 0.07), 0.6), p, 16)
    return e, p


def astronomer(name="Hersch", **k):
    return CA.gent(name, (38, 42, 62), (120, 96, 60), (0.30, 0.28, 0.26), wig=False, hat=None, trim=(120, 104, 74), hair=(0.74, 0.73, 0.70), hs="fluffy", seed=66, look=dict(nose=1.2, chin=0.5, cheeks=0.3, brow=0.8, smile=k.pop("smile", 0.8)), **k)


def moonsky(loc, r, lit=1.1):
    m = _mat("MoonS", lambda: img_mat("MoonS", _os.path.join(_R, "assets", "tex3", "moon.png"), 0.95, 0.05, lit)) if _os.path.exists(_os.path.join(_R, "assets", "tex3", "moon.png")) else noise_mat("MoonN", (0.62, 0.62, 0.60), (0.92, 0.91, 0.86), 2.2 / r * 3, 0.95, 0.05, 1.0, 5 / r * 3, dist=0.05 * r, detail=9)
    return sphere(r, loc, m, None, 64)


def craters(r, seed=1, n=26, rmin=0.06, rmax=0.22):
    """moon ball with real pits, unit radius scaled by r"""
    rd = random.Random(seed)
    C = []
    for _ in range(n):
        v = np.array([rd.gauss(0, 1) for _ in range(3)])
        C.append((v / np.linalg.norm(v), rd.uniform(rmin, rmax)))
    nu, nv = 128, 64
    V = []
    for i in range(nv + 1):
        t = math.pi * i / nv
        for j in range(nu):
            p = 2 * math.pi * j / nu
            d = np.array((math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t)))
            h = 1.0
            for c, q in C:
                a = math.acos(max(-1, min(1, float(d @ c)))) / q
                if a < 1.5:
                    h += q * (0.16 * (a * a - 1) if a < 1 else 0.10 * math.exp(-((a - 1.05) / 0.14) ** 2))
            V.append(tuple(d * h * r))
    F = [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)]
    return V, F


def moonball(loc, r, seed=1, em=0.0):
    V, F = craters(r, seed)
    m = _mat("MoonG", lambda: noise_mat("MoonG", (0.66, 0.65, 0.61), (0.90, 0.88, 0.82), 1.4, 0.95, 0.05, 0.5, 9, detail=9))
    if em:
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Emission Color"].default_value = (0.80, 0.80, 0.74, 1)
        b.inputs["Emission Strength"].default_value = em
    return mesh("MoonB", V, F, m, loc, True)


@sc("o3")
def o3(N):
    """a telescope bigger than a house, the astronomer at its eye end, an ant beside it"""
    night5(N, 0.30, (0.04, 0.07, 0.20), (0.16, 0.22, 0.40), 1.4, (56, 0, -34))
    stars_()
    gr = _mat("HillN", lambda: noise_mat("HillN", (0.14, 0.24, 0.16), (0.24, 0.36, 0.22), 0.8, 0.95, 0.1, 0.8, 16))
    lathe([(26, 0), (14, 1.2), (8, 1.9), (4, 2.0), (0, 2.0)], (0, 8, -2.0), gr, (0, 0, 0), None, 64)
    card(300, 300, gr, (0, 60, -2.1), (0, 0, 0))
    e, p = telescope((0, 8, 0), 2.5, 32, 38)
    f1 = fr("gigantic") - 6
    anim(e, "scale", lambda f: (2.5 * (0.35 + 0.65 * ease(min(1, max(0, (f - f1 + 6) / 14)), "back")),) * 3, 1, None)
    moonball((-24, 60, 30), 7.0, 3, 0.55)
    P = astronomer()
    act(P, N, (-2.1, 3.2), 25, [(1, "waist"), (f1, "present")], "down", look=lambda f: ((-6, -8, 2 + 5 * S2(f, f1, f1 + 10)), 0.8), start=4)
    light("SPOT", (-6, -6, 7), 900, 1.2, (1.0, 0.86, 0.62), (0, 7, 3), 50, 0.7)
    cam([(1, (-3.4, -4.0, 1.4), (-1.4, 6, 2.6)), (N, (-4.6, -9.5, 1.2), (-0.6, 8, 4.6))], 26, "s")


def stars_(n=420):
    from pr5 import stars
    return stars(n, 260, 4, 0.55)


@sc("o4")
def o4(N):
    """through the eyepiece: the Moon jumps closer, green spots appear"""
    night5(N, 0.30, (0.02, 0.03, 0.08), (0.02, 0.03, 0.08), 2.6, (58, 0, -40))
    stars_()
    b = moonball((0, 12, 0), 3.0, 5)
    anim(b, "rotation_euler", lambda f: (0.1, 0, 0.4 + 0.004 * f), 1, None)
    f1 = fr("life") - 3
    gm = _mat("MTree", lambda: noise_mat("MTree", (0.12, 0.46, 0.22), (0.30, 0.70, 0.30), 6, 0.9, 0.1, 0.8, 9))
    r = random.Random(3)
    for k in range(64):
        a, h = r.uniform(-2.9, -0.25), r.uniform(-0.9, 0.9)
        d = np.array((math.cos(a) * math.cos(h), math.sin(a) * math.cos(h), math.sin(h)))
        q = empty(tuple(np.array((0, 12, 0)) + d * 2.98), "Tr")
        q.rotation_mode = "QUATERNION"
        q.rotation_quaternion = Vector(tuple(d)).to_track_quat("Z", "Y")
        s = r.uniform(0.7, 1.3)
        cyl(0.025, 0.2, (0, 0, 0.1), M("Stk5", (0.46, 0.30, 0.18), 0.8), parent=q, n=8)
        sphere(0.13 * s, (0, 0, 0.26), gm, q, 14, 1, 1, 1.2)
        pop(q, f1 + int(r.uniform(0, 12)), 7)
    n, V = 72, []                                                            # dark tube of the telescope round the picture
    for y, rr in ((1.0, 0.74), (1.0, 4.0)):
        V += [(rr * math.cos(2 * math.pi * j / n), y, rr * math.sin(2 * math.pi * j / n)) for j in range(n)]
    mesh("Eye", V, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], EM("Blk0", (0.0, 0.0, 0.0), 0.0))
    lathe([(0.42, 0.98), (0.44, 0.94)], (0, 0, 0), G(), (0, 0, 0), None, 64, cap=False) if False else None
    k = lambda f: ease(min(1, max(0, (f - 6) / 10)), "s")  # noqa: E731
    cam([(1, (0, 0, 0), (0, 12, 0), 24), (6, (0, 0, 0), (0, 12, 0), 24), (16, (0, 0, 0), (0.1, 12, 0), 44), (N, (0, 0, 0), (0.1, 12, 0.1), 50)], 24, "s") if False else cam([(1, (0, -0.9, 0), (0, 12, 0)), (N, (0, -0.7, 0), (0, 12, 0))], 24, "s")
    anim(b, "scale", lambda f: (0.55 + 0.95 * k(f),) * 3, 1, None)
    for o in [o for o in bpy.data.objects if o.name.startswith("Tr") and o.type == "EMPTY"]:
        o.parent = b
        o.location = tuple(np.array(o.location) - np.array((0, 12, 0)))


def lunar(N, forest=True):
    """a fairy moonscape: pale dust, craters, violet sky, Earth up there, blue trees"""
    reset(N)
    world((0.10, 0.07, 0.26), (0.46, 0.32, 0.60), 0.62, (0.78, 0.76, 1.0))
    s = light("SUN", (0, 0, 10), 2.5, 2.0, (1.0, 0.92, 0.84))
    s.rotation_euler = tuple(math.radians(a) for a in (52, 0, -36))
    S["look_vig"] = 0.36
    stars_(300)
    r = random.Random(8)
    C = [(r.uniform(-16, 16), r.uniform(3, 34), r.uniform(0.8, 2.6)) for _ in range(26)]
    C = [c for c in C if not (abs(c[0]) < 2.5 + c[2] and c[1] < 6 + c[2])]
    nx, ny = 150, 130
    V = []
    for j in range(ny):
        y = -8 + 60 * (j / (ny - 1)) ** 1.4
        for i in range(nx):
            x = (-26 + 52 * i / (nx - 1)) * (0.6 + 0.02 * max(0, y + 8))
            z = 0.10 * math.sin(x * 0.7 + 1) * math.sin(y * 0.5) + max(0, y - 18) * 0.05 + 0.9 * max(0, math.sin(x * 0.16 + 2)) * max(0, y - 20) * 0.10
            for cx, cy, q in C:
                a = math.hypot(x - cx, y - cy) / q
                if a < 1.6:
                    z += q * (0.20 * (a * a - 1) if a < 1 else 0.16 * math.exp(-((a - 1.05) / 0.18) ** 2))
            V.append((x, y, z))
    F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    mesh("Dust", V, F, _mat("Dust", lambda: noise_mat("Dust", (0.70, 0.66, 0.72), (0.88, 0.84, 0.86), 0.9, 0.95, 0.05, 0.5, 20, detail=9)))
    from pr5 import earth
    earth((-13, 48, 19), 3.6, (0.3, 0, 0.6))
    if forest:
        tr = _mat("MWd", lambda: noise_mat("MWd", (0.52, 0.36, 0.48), (0.70, 0.52, 0.62), 5))
        L = [_mat(f"MLf{k}", lambda k=k: noise_mat(f"MLf{k}", *(((0.10, 0.50, 0.46), (0.24, 0.74, 0.64)), ((0.52, 0.22, 0.58), (0.76, 0.40, 0.78)), ((0.86, 0.44, 0.50), (0.98, 0.64, 0.62)))[k], 2.2, 0.9, 0.1, 0.8, 6, dist=0.1)) for k in range(3)]
        for k in range(26):
            x = r.choice((-1, 1)) * r.uniform(3.6, 14)
            y = r.uniform(7, 24)
            s = r.uniform(0.8, 1.5)
            h = r.uniform(2.6, 4.4) * s
            tube([(x, y, -0.3), (x + 0.3 * s, y, h * 0.5), (x, y, h)], 0.16 * s, tr, None, 10, rs=[0.22 * s, 0.14 * s, 0.09 * s])
            m = L[r.randrange(3)]
            if k % 3:
                lathe([(0.0, 0.95), (0.6, 0.86), (1.15, 0.52), (1.45, 0.04), (1.40, -0.04), (0.9, 0.14), (0.0, 0.24)], (x, y, h - 0.1), m, (r.uniform(-8, 8), r.uniform(-8, 8), 0), None, 32).scale = (s, s, s)
            else:
                for q in range(4):
                    sphere(0.55 * s, (x + 0.5 * s * math.cos(q * 1.6), y + 0.4 * s * math.sin(q * 1.6), h + 0.3 * s * (q % 2)), m, None, 16)
        fl = [M(f"MFl{k}", c, 0.6) for k, c in enumerate(((0.98, 0.78, 0.30), (0.92, 0.42, 0.62), (0.40, 0.84, 0.90)))]
        for k in range(60):
            x, y = r.uniform(-7, 7), r.uniform(0.5, 9)
            sphere(r.uniform(0.04, 0.10), (x, y, r.uniform(0.02, 0.12)), fl[k % 3], None, 10)


def goat(loc=(0, 0, 0), rz=0, s=1.0, N=None, ph=0.0, trot=True):
    """blue goat with one horn, muzzle towards -y"""
    e = root(loc, rz, s, None, "Goat")
    b = _mat("GtB", lambda: noise_mat("GtB", (0.16, 0.34, 0.80), (0.34, 0.54, 0.96), 7, 0.9, 0.1, 0.8, 60, dist=0.01))
    d, w = M("GtD", (0.10, 0.16, 0.36), 0.7), M("GtW", (0.94, 0.94, 0.96), 0.8)
    q = empty((0, 0, 0), "Bd", e)
    sphere(0.30, (0, 0.02, 0.80), b, q, 32, 0.92, 1.55, 0.95)
    sphere(0.20, (0, -0.42, 0.93), b, q, 24, 0.85, 1.0, 1.15)
    n = empty((0, -0.52, 1.02), "Nk", q)
    tube([(0, 0.05, -0.05), (0, -0.10, 0.18), (0, -0.16, 0.34)], 0.12, b, n, 16, rs=[0.17, 0.13, 0.11])
    sphere(0.145, (0, -0.20, 0.42), b, n, 24, 0.85, 1.05, 0.95)
    sphere(0.090, (0, -0.35, 0.36), M("GtM", (0.62, 0.74, 0.98), 0.8), n, 20, 0.95, 1.25, 0.85)
    for sx in (-1, 1):
        sphere(0.036, (sx * 0.085, -0.29, 0.475), w, n, 16)
        sphere(0.020, (sx * 0.093, -0.318, 0.478), M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1), n, 12)
        sphere(0.06, (sx * 0.19, -0.14, 0.45), b, n, 14, 1.7, 0.6, 0.5)
        sphere(0.013, (sx * 0.035, -0.455, 0.385), d, n, 8)
    tube([(0, -0.22, 0.53), (0, -0.20, 0.70), (0, -0.13, 0.88)], 0.04, M("HornG", (0.98, 0.82, 0.42), 0.3, coat=0.6), n, 16, rs=[0.045, 0.030, 0.006])
    for k in range(5):
        sphere(0.030 - 0.004 * k, (0, -0.27 - 0.004 * k, 0.26 - 0.038 * k), w, n, 10)
    sphere(0.08, (0, 0.50, 0.98), w, q, 14, 0.8, 1.3, 1.1)
    for k, (sx, y) in enumerate(((-1, -0.30), (1, -0.30), (-1, 0.32), (1, 0.32))):
        h = empty((sx * 0.15, y, 0.70), "Lg", q)
        tube([(0, 0, 0), (0, 0.02, -0.34), (0, 0, -0.62)], 0.05, b, h, 12, rs=[0.085, 0.045, 0.038])
        cyl(0.050, 0.09, (0, 0, -0.655), d, parent=h, n=16, r2=0.042) if "r2" in cyl.__code__.co_varnames else cyl(0.048, 0.09, (0, 0, -0.655), d, parent=h, n=16)
        if trot:
            p0 = ph + (0 if k in (0, 3) else math.pi)
            anim(h, "rotation_euler", lambda f, p0=p0: (0.42 * math.sin(f * 0.42 + p0), 0, 0), 1, None)
    anim(q, "location", lambda f: (0, 0, (0.035 * abs(math.sin(f * 0.42 + ph))) if trot else 0), 1, None)
    anim(n, "rotation_euler", lambda f: (0.10 * math.sin(f * 0.21 + ph), 0, 0.22 * math.sin(f * 0.09 + ph)), 1, None)
    return e


def beaver(loc=(0, 0, 0), rz=0, s=1.0, ph=0.0, stick=False):
    """beaver on two legs, face towards -y, about 1 high"""
    e = root(loc, rz, s, None, "Beav")
    b = _mat("BvB", lambda: noise_mat("BvB", (0.34, 0.19, 0.10), (0.54, 0.33, 0.18), 7, 0.92, 0.1, 0.9, 60, dist=0.012))
    lt, d = M("BvL", (0.76, 0.56, 0.36), 0.9), M("BvD", (0.16, 0.10, 0.07), 0.7)
    q = empty((0, 0, 0), "Bd", e)
    sphere(0.30, (0, 0, 0.42), b, q, 32, 1.0, 0.92, 1.22)
    sphere(0.235, (0, -0.075, 0.40), lt, q, 28, 0.95, 0.92, 1.18)
    n = empty((0, -0.02, 0.74), "Hd", q)
    sphere(0.215, (0, 0, 0.10), b, n, 28, 1.02, 0.98, 0.95)
    sphere(0.115, (0, -0.165, 0.055), lt, n, 22, 1.25, 0.9, 0.85)
    sphere(0.042, (0, -0.265, 0.105), M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1), n, 16, 1.25, 0.8, 0.85)
    for sx in (-1, 1):
        box((0.036, 0.018, 0.075), (sx * 0.0195, -0.258, -0.030), M("TthW", (0.98, 0.95, 0.86), 0.3), 0.006, parent=n)
        sphere(0.040, (sx * 0.085, -0.170, 0.175), M("GtW", (0.94, 0.94, 0.96), 0.8), n, 16)
        sphere(0.022, (sx * 0.090, -0.200, 0.178), M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1), n, 12)
        sphere(0.055, (sx * 0.165, 0.02, 0.27), b, n, 14, 1, 0.6, 1)
        h = empty((sx * 0.13, -0.02, 0.16), "Ft", q)
        sphere(0.085, (0, 0, -0.02), b, h, 16, 1, 1, 1.2)
        sphere(0.085, (0, -0.08, -0.12), d, h, 16, 0.95, 1.6, 0.45)
        anim(h, "rotation_euler", lambda f, sx=sx: (0.5 * math.sin(f * 0.40 + ph + (0 if sx > 0 else math.pi)), 0, 0), 1, None)
        a = empty((sx * 0.25, -0.04, 0.58), "Am", q)
        tube([(0, 0, 0), (sx * 0.05, -0.09, -0.13), (sx * 0.01, -0.21, -0.13)], 0.05, b, a, 12, rs=[0.065, 0.052, 0.045])
        sphere(0.05, (sx * 0.0, -0.23, -0.13), d, a, 12)
        anim(a, "rotation_euler", lambda f, sx=sx: (0.25 * math.sin(f * 0.40 + ph + (math.pi if sx > 0 else 0)), 0, 0), 1, None)
    t = empty((0, 0.24, 0.20), "Tl", q)
    sphere(0.17, (0, 0.24, -0.06), d, t, 20, 0.85, 1.75, 0.22)
    anim(t, "rotation_euler", lambda f: (0.20 * math.sin(f * 0.40 + ph), 0, 0.15 * math.sin(f * 0.2 + ph)), 1, None)
    anim(q, "rotation_euler", lambda f: (0, 0.09 * math.sin(f * 0.40 + ph), 0), 1, None)
    if stick:
        tube([(-0.42, -0.26, 0.47), (0.42, -0.24, 0.45)], 0.035, wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), q, 10)
    return e


def hut(loc, rz=0, s=1.0, seed=1):
    e = root(loc, rz, s, None, "Hut")
    w = wood("HutS", (0.40, 0.26, 0.16), (0.60, 0.43, 0.28), 0.85, 0)
    r = random.Random(seed)
    sphere(1.0, (0, 0, 0.0), M("HutM", (0.40, 0.29, 0.20), 0.95), e, 28, 1.0, 1.0, 1.05)
    for k in range(70):
        a, h = r.uniform(0, 6.28), r.uniform(0.02, 1.15)
        c = np.array((math.cos(a) * math.cos(h), math.sin(a) * math.cos(h), 1.05 * math.sin(h))) * 1.0
        t = np.array((-math.sin(a), math.cos(a), r.uniform(-0.7, 0.7))) * 0.5
        tube([tuple(c - t * 0.6), tuple(c * 1.05), tuple(c + t * 0.6)], 0.045, w, e, 6)
    box((0.44, 0.10, 0.62), (0, -1.0, 0.31), M("Dark", (0.06, 0.06, 0.07), 0.6), 0.08, parent=e, seg=4)
    tube([(-0.26, -1.02, 0), (-0.26, -1.0, 0.55), (0, -0.98, 0.76), (0.26, -1.0, 0.55), (0.26, -1.02, 0)], 0.05, w, e, 8)
    c_ = _mat("ChB", lambda: stone_mat("ChB", (0.70, 0.36, 0.28), (0.60, 0.29, 0.22), (0.14, 0.07)))
    box((0.26, 0.26, 0.80), (0.42, 0.25, 1.08), c_, 0.01, parent=e)
    box((0.33, 0.33, 0.07), (0.42, 0.25, 1.48), M("ChT", (0.52, 0.48, 0.44), 0.8), 0.01, parent=e)
    x, y, z = loc
    a = math.radians(rz)
    plume((x + s * (0.42 * math.cos(a) - 0.25 * math.sin(a)), y + s * (0.42 * math.sin(a) + 0.25 * math.cos(a)), z + s * 1.55), (0.004, 0, 0.022), 0.18, 0.16 * s, 60, -50, None, (0.92, 0.90, 0.95), 2.6, seed, 0.15, 0.55)
    return e


@sc("o5")
def o5(N):
    """glide through the forest of the Moon; then something blue moves"""
    lunar(N)
    f1 = fr("animals") - 6
    g = goat((3.4, 5.0, 0), 90, 1.0, N, 0)
    anim(g, "location", lambda f: (4.6 - 0.075 * max(0, f - f1 + 6), 5.0, 0), 1, None)
    g.rotation_euler.z = math.radians(-90)
    cam([(1, (-2.6, -4.0, 2.0), (0.6, 9, 2.4)), (N, (0.2, -0.8, 1.35), (0.9, 9, 1.8))], 25, "s")


@sc("o6")
def o6(N):
    """blue goats, one looks straight into the lens"""
    lunar(N)
    goat((0.0, 0.2, 0), 6, 1.15, N, 0, False)
    for k, (x, y, a) in enumerate(((-2.2, 2.4, -50), (2.1, 2.9, 40), (3.0, 5.0, -80))):
        e = goat((x, y, 0), a, 1.0, N, 1.7 * k)
        an = math.radians(a)
        anim(e, "location", lambda f, x=x, y=y, an=an: (x + 0.016 * f * math.sin(an), y - 0.016 * f * math.cos(an), 0), 1, None)
    cam([(1, (1.1, -3.4, 1.35), (0, 0.6, 1.05)), (N, (0.3, -2.35, 1.40), (0, 0.4, 1.18))], 29, "s", dof=5)


@sc("o7")
def o7(N):
    """beaver village: two legs, little huts, smoking chimneys"""
    lunar(N)
    hut((-2.0, 3.6, 0), 18, 1.15, 1)
    hut((1.9, 4.2, 0), -16, 1.25, 2)
    hut((0.1, 7.2, 0), 0, 1.3, 3)
    for k, (x0, y, d, s) in enumerate(((-3.4, 1.0, 1, 1.0), (-4.5, 1.25, 1, 0.8), (-5.3, 0.95, 1, 0.66), (3.4, 2.4, -1, 1.0))):
        b = beaver((x0, y, 0.02), 90 * d, s, 0.9 * k, k == 0)
        anim(b, "location", lambda f, x0=x0, y=y, d=d: (x0 + 0.034 * d * f, y, 0.02 + 0.02 * abs(math.sin(f * 0.4))), 1, None)
    cam([(1, (0.4, -3.6, 1.05), (-0.3, 3, 0.95)), (N, (0.6, -2.7, 1.15), (0.1, 3, 1.02))], 28, "s")


def batman(k, scale=0.9):
    """furry person of the Moon with leather wings; returns (person, empty that carries both)"""
    c = ((0.50, 0.30, 0.18), (0.42, 0.24, 0.15), (0.58, 0.38, 0.22))[k % 3]
    p = guy(f"Bat{k}", "suit", dict(nose=0.2, cheeks=0.8, smile=0.8, brow=0.6), top=("long", c), pants=c, skin="tan", hair=(0.30, 0.16, 0.08), hair_style="fluffy", beard="full" if k % 2 else None, fingers=0.3, scale=scale, shoes=(c, c))
    return p


def wings(e, at, z, ph, s=1.0, rate=0.42):
    m = M("WngM", (0.62, 0.36, 0.30), 0.55, coat=0.2)
    bn = M("WngB", (0.40, 0.20, 0.15), 0.6)
    for sx in (-1, 1):
        h = empty((at[0] + sx * 0.05, at[1] + 0.13, z), "Wg", e)
        P = [(0, 0, 0.05), (0.42, 0.03, 0.40), (0.95, 0.06, 0.52), (1.42, 0.10, 0.30), (1.30, 0.08, -0.22), (0.96, 0.06, 0.02), (0.80, 0.05, -0.36), (0.55, 0.03, -0.04), (0.34, 0.02, -0.42), (0.05, 0, -0.18)]
        V = [(sx * x * s, y * s, z_ * s) for x, y, z_ in P] + [(sx * 0.60 * s, 0.02, 0.14 * s)]
        mesh("Wg", V, [(i, (i + 1) % 10, 10) for i in range(10)], m, parent=h, smooth=False, solid=0.012)
        for a, b in ((0, 1), (1, 2), (2, 3), (2, 4), (2, 6), (1, 8)):
            tube([V[a], V[b]], 0.018 * s, bn, h, 8)
        anim(h, "rotation_euler", lambda f, sx=sx: (0, -sx * 0.62 * math.sin(f * rate + ph), sx * 0.22 * math.cos(f * rate + ph)), 1, None)


@sc("o8")
def o8(N):
    """people with wings glide over the trees and land"""
    lunar(N)
    f1 = fr("people") - 4
    for k, (x, y, z, a) in enumerate(((0.0, 1.6, 0.55, 0), (-2.3, 4.2, 1.7, 24), (2.4, 4.6, 2.1, -22))):
        p = batman(k)
        act(p, N, (0, 0), 0, [(1, "present"), (f1 + 30, "up" if k == 0 else "present")], "present", look=lambda f: ((0, -5, 1.2), 0.9), start=3 + 3 * k)
        e = empty((0, 0, 0), "Fly")
        p.ob.parent = e
        wings(e, (0, 0), 1.24, 1.3 * k, 1.05)
        q = lambda f, k=k: ease(min(1, max(0, (f - f1 + 6 - 5 * k) / 26)), "s")  # noqa: E731
        anim(e, "location", lambda f, x=x, y=y, z=z, q=q, k=k: (x + 1.6 * (1 - q(f)) * (1 if k % 2 else -1), y + 3.0 * (1 - q(f)), z + 6.5 * (1 - q(f)) + 0.13 * math.sin(f * 0.42 + 1.3 * k + 1.6)), 1, None)
        e.rotation_euler.z = math.radians(a)
    cam([(1, (0.4, -4.4, 1.0), (0, 4, 3.1)), (f1 + 12, (0.2, -3.8, 1.1), (0, 3, 2.6)), (N, (0.0, -2.9, 1.35), (0, 3, 1.95))], 26, "s")


@sc("o9")
def o9(N):
    """the street goes mad: papers, hats, everybody jumps"""
    newyork(N)
    ms = [stander(yorker(k, f"Ju{k}", smile=1.4) if k % 3 != 2 else yorker(k, f"Ju{k}"), 0, start=2 + k, R="up", L=("up", "hold", "up", "chest")[k % 4], look=(0, -3, 3.2)) for k in range(6)]
    r = random.Random(4)
    spots = [(-2.6 + 0.9 * i + r.uniform(-0.15, 0.15), 0.6 + 1.2 * j + 0.4 * (i % 2), r.uniform(-30, 30)) for j in range(4) for i in range(7)]
    crowd5(ms, spots, 6, jig=0.22)
    for k in range(34):
        x, y, z0, ph, vz = r.uniform(-3, 3), r.uniform(-0.5, 5), r.uniform(0.6, 2.4), r.uniform(0, 6), r.uniform(0.07, 0.12)
        q = empty((0, 0, 0), "Np")
        card(0.36, 0.50, tex("news_sun.png", 0.9), (0, 0, 0), (90, 0, 0), q, "P", 0.06, 6)
        anim(q, "location", lambda f, x=x, y=y, z0=z0, vz=vz, ph=ph: (x + 0.15 * math.sin(f * 0.13 + ph), y, z0 + vz * f - 0.0013 * f * f), 1, None)
        anim(q, "rotation_euler", lambda f, ph=ph: (0.7 * math.sin(f * 0.15 + ph), 0.6 * math.sin(f * 0.19 + ph), ph * 0.3 + 0.05 * f), 1, None)
    cam([(1, (-0.6, -3.9, 2.0), (0, 2.6, 1.75)), (N, (0.4, -3.1, 2.3), (0, 2.6, 1.80))], 26, "s")
    shake(1, N, 0.015)


@sc("o11")
def o11(N):
    """the forgotten telescope: the Sun climbs into it, a beam, smoke, fire, a black ruin"""
    f1, f2 = fr("pointing") - 8, fr("burned") - 4
    day(N, (38, 0, -8), 2.6, (0.36, 0.60, 0.92), (0.98, 0.92, 0.80), 0.60)
    gr = _mat("HillD", lambda: noise_mat("HillD", (0.36, 0.48, 0.22), (0.54, 0.62, 0.30), 0.8, 0.95, 0.1, 0.8, 16))
    lathe([(26, 0), (14, 1.2), (8, 1.9), (4, 2.0), (0, 2.0)], (0, 8, -2.0), gr, (0, 0, 0), None, 64)
    card(300, 300, gr, (0, 60, -2.1), (0, 0, 0))
    clouds5(6, 140, 30, 240, 3, 30, 0.85)
    w = _mat("ObsW", lambda: noise_mat("ObsW", (0.84, 0.80, 0.70), (0.93, 0.89, 0.80), 3))
    dk = M("Char", (0.05, 0.045, 0.045), 0.95)
    ob = empty((2.6, 9.4, 0), "Obs")                                         # round house with a dome, the telescope sticks out of it
    lathe([(2.5, 0), (2.5, 2.6), (2.62, 2.65), (2.62, 2.85)], (0, 0, 0), w, (0, 0, 0), ob, 56, cap=False)
    a_ = [(2.5 * math.cos(t), 2.85 + 2.5 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 14)]
    lathe(a_, (0, 0, 0), M("DomeC", (0.26, 0.48, 0.44), 0.4, metal=0.5), (0, 0, 0), ob, 56, cap=False)
    box((0.9, 0.2, 1.7), (-1.3, -2.12, 0.85), M("DrO", (0.36, 0.22, 0.13), 0.7), 0.02, (0, 0, -31), ob)
    e, p = telescope((0.6, 7.6, -0.6), 1.55, 22, 18)
    sun = sphere(2.6, (0, 0, 0), EM("SunE", (1.0, 0.80, 0.30), 7.0), None, 40)
    S["look_bloom"], S["look_bloom_th"] = 0.5, 0.9
    k = lambda f: S2(f, 4, f1 + 14)  # noqa: E731
    mz = np.array((0.6, 7.6, -0.6 + 2.3 * 1.55))
    a, el = math.radians(18), math.radians(34)
    dr = np.array((math.sin(a) * math.cos(el), -math.cos(a) * math.cos(el), math.sin(el)))
    muz = mz + dr * 2.66 * 1.55
    eye = mz - dr * 2.78 * 1.55
    S1 = np.array((-13.0, 44.0, 17.0))
    anim(sun, "location", lambda f: (lerp((-22, 60, 2), tuple(S1), k(f))), 1, None)
    e.rotation_euler.z = math.radians(200.5)                              # it looks away from us, towards the Sun
    a2, el = math.radians(200.5), math.radians(22)
    dr2 = np.array((math.sin(a2) * math.cos(el), -math.cos(a2) * math.cos(el), math.sin(el)))
    muz2, eye2 = mz + dr2 * 2.66 * 1.55, mz - dr2 * 2.78 * 1.55
    bm = _beam("BeamO")
    b1 = _rod(tuple(muz2), tuple(S1), 0.60, 1.9, bm)
    tgt = np.array((2.0, 7.0, 0.8))
    b2 = _rod(tuple(eye2), tuple(tgt), 0.16, 0.10, _beam("BeamF", (1.0, 0.75, 0.25), 5.0, 0.8))
    show(b1, f1 + 8)
    show(b2, f1 + 14)
    t3 = f1 + 20
    fire = [((2.0 + 0.5 * math.sin(i * 2.4), 6.9 + 0.12 * i, 0.4 + 0.35 * (i % 4)), t3 + 6 * i) for i in range(4)] + [((2.6 + 1.7 * math.cos(i * 1.1), 9.2 + 1.3 * math.sin(i * 1.1), 2.7 + 0.5 * (i % 3)), f2 - 6 + 3 * i) for i in range(7)]
    for i, (q, t) in enumerate(fire):
        flame5(q, 0.75 if i < 4 else 1.35, i, t, N)
    plume((2.4, 9.0, 3.4), (0.012, 0, 0.055), 0.55, 0.9, 70, t3 + 8, None, (0.22, 0.20, 0.20), 2.8, 4, 0.7, 0.75)
    l_ = light("POINT", (1.6, 5.6, 2.2), 0, 0.8, (1.0, 0.46, 0.14))
    anim(l_.data, "energy", lambda f: 0 if f < t3 else 520 * S2(f, t3, t3 + 24) * (1 + 0.25 * math.sin(f * 1.3) * math.sin(f * 0.7)), 1, None)
    f3 = f2 + 34
    if f3 < N - 14:                                                          # the end: a black shell, a thread of smoke
        for o in list(ob.children):
            show(o, None, f3)
        for i in range(17):
            t = 2 * math.pi * i / 17
            if i not in (3, 4, 11):
                h = 0.5 + 1.5 * random.Random(i).random()
                box((0.95, 0.24, h), (2.6 + 2.45 * math.cos(t), 9.4 + 2.45 * math.sin(t), h / 2), dk, 0.03, (0, 0, math.degrees(t) + 90))
                show(bpy.context.scene.objects[-1], f3 + 1)
        for o in [o for o in bpy.data.objects if o.name.startswith("Flm")]:
            show(o, None, f3)
        show(b1, f1 + 8, f3)
        show(b2, f1 + 14, f3)
    P = astronomer("As2", smile=-0.8)
    act(P, N, (-1.5, 1.9), 170, [(1, "down"), (f2, "head")], [(1, "down"), (f2, "head")], look=(1.6, 8, 2.4), start=5)
    showP(P, f2 - 10)
    cam([(1, (-3.4, -5.6, 1.6), (-0.6, 10, 3.9)), (f1 + 10, (-2.6, -5.0, 1.5), (0.2, 10, 3.5)), (f2 - 4, (-1.4, -3.6, 1.6), (1.0, 9, 2.5)), (N, (-1.0, -3.2, 1.7), (0.9, 9, 2.4))], 25, "s")


def _beam(name, col=(1.0, 0.90, 0.50), s=2.0, a=0.30):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o, mx, tr, em = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "Emission"))
    em.inputs[0].default_value, em.inputs[1].default_value = (*srgb(col), 1), s
    mx.inputs[0].default_value = a
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    return m


def _rod(a, b, r0, r1, m):
    o = tube([a, b], 1.0, m, None, 24, rs=[r0, r1])
    o.visible_shadow = False
    return o


def flame5(loc, s, seed, f0, N):
    """licking flame of three glowing shells"""
    e = root(loc, 0, s, None, f"Flm{seed}")
    for k, (r, h, c, p) in enumerate(((0.42, 1.25, (1.0, 0.30, 0.05), 3.0), (0.30, 0.95, (1.0, 0.58, 0.10), 5.0), (0.17, 0.60, (1.0, 0.88, 0.45), 8.0))):
        o = lathe([(0.0, 0.0), (r * 0.75, 0.05), (r, 0.22 * h), (r * 0.82, 0.45 * h), (r * 0.42, 0.74 * h), (0.0, h)], (0, -0.10 * k, 0), EM(f"FlmE{k}", c, p), (0, 0, 0), e, 18)
        anim(o, "scale", lambda f, k=k: (1 + 0.16 * math.sin(f * 0.9 + seed + k), 1, 1 + 0.26 * math.sin(f * 1.15 + 2 * seed + k)), 1, None)
        anim(o, "rotation_euler", lambda f, k=k: (0, 0.16 * math.sin(f * 0.7 + seed + 0.6 * k), 0), 1, None)
        o.name = f"Flm{seed}_{k}"
        show(o, f0)
    anim(e, "scale", lambda f: (s * max(0.02, S2(f, f0, f0 + 16)),) * 3, 1, None)
    return e


@sc("o14")
def o14(N):
    """under Table Mountain an old man laughs until he has to hold his belly"""
    day(N, (48, 0, -40), 2.8, (0.24, 0.56, 0.92), (0.88, 0.94, 0.98), 0.62)
    town.ground(((0.44, 0.50, 0.22), (0.64, 0.62, 0.32)), "Veld", 80, 0.7)
    rk = noise_mat("TblM", (0.40, 0.42, 0.50), (0.58, 0.58, 0.62), 0.10, 0.95, 0.1, 1.0, 0.5, detail=10, dist=1.5)
    town.hill([-90, -52, -40, -36, 24, 29, 40, 62, 90], [6, 13, 20, 29, 30, 27, 15, 9, 5], 110, rk, seed=6)
    town.hill([-90, -40, 0, 50, 90], [5, 9, 6, 10, 5], 80, noise_mat("Ft5", (0.30, 0.42, 0.24), (0.44, 0.54, 0.30), 0.2, detail=8), seed=8)
    clouds5(5, 100, 33, 120, 3, 18, 0.9)
    f1 = fr("laughed") - 4
    P = astronomer("Her3", smile=1.6, belly=0.4)
    h1_ = [(1, "hold"), (f1, "waist")]
    sh = lambda f: 0.0 if f < f1 else 0.022 * abs(math.sin((f - f1) * 0.55))  # noqa: E731
    act(P, N, (0, 0), 0, h1_, [(1, "down"), (f1, "waist")], look=lambda f: (lerp((-0.2, -0.7, 1.15), (0.3, -4, 2.4 + 0.25 * math.sin(f * 0.55)), S2(f, f1, f1 + 8)), 0.95), start=5)
    e = empty((0, 0, 0), "Lgh")
    P.ob.parent = e
    anim(e, "location", lambda f: (0, 0, sh(f)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.05 * S2(f, f1, f1 + 6) * (1 + 0.6 * math.sin((f - f1) * 0.55)), 0, 0), 1, None)
    n = news((0, 0, 0), 0.36, 0.50, "news_sun.png")
    held(n, "R", (0, 0), 0, h1_, lambda f: (0.10, -0.08, 0.12 - 1.3 * S2(f, f1, f1 + 14)), lambda f: (-10 - 70 * S2(f, f1, f1 + 14), 0, 12))
    t, p = telescope((1.9, 2.6, 0), 0.72, 38, 28)
    wd = noise_mat("Bark5", (0.26, 0.18, 0.11), (0.40, 0.29, 0.19), 5)
    gm = _mat("Leaf5", lambda: noise_mat("Leaf5", (0.20, 0.40, 0.12), (0.42, 0.62, 0.22), 2.4, 0.9, 0.1, 1.0, 6, dist=0.2))
    blob_tree(-3.2, 6.0, 1.2, gm, wd, 3)
    blob_tree(5.4, 9.0, 1.3, gm, wd, 4)
    cam([(1, (-0.8, -3.0, 1.55), (0.2, 1, 1.55)), (N, (-0.2, -2.1, 1.5), (0.1, 1, 1.50))], 28, "s")


SCENES = SC
