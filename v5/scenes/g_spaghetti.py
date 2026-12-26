"""The spaghetti harvest, 1957: a living room, a farm in Switzerland, the telephones, the tin."""
from k5 import *
from k5 import _mat
import os as _os

PASTA = (0.97, 0.86, 0.56)


def swiss(N):
    day(N, (48, 0, -38), 2.8, (0.26, 0.58, 0.94), (0.88, 0.95, 1.0), 0.64)
    town.ground(((0.28, 0.52, 0.16), (0.50, 0.70, 0.26)), "Alm", 90, 0.8)
    sn = snowrock(0.42, 0.62)
    terrain(0, 210, 420, 170, 92, 5, sn, -9.0, 1.0, 0.011, lambda x, y, h: h * np.clip((y - 78) / 70, 0, 1) ** 1.3, 1.6)
    town.hill([-90, -50, -20, 0, 20, 52, 90], [6, 9, 4, 2.5, 4, 9, 7], 74, noise_mat("AlmH", (0.20, 0.42, 0.18), (0.36, 0.58, 0.26), 0.2, detail=8), seed=8)
    clouds5(6, 150, 42, 240, 6, 26, 0.9)


def chalet(loc, rz=0, s=1.0):
    e = root(loc, rz, s, None, "Chalet")
    w = _mat("ChW5", lambda: board_mat("ChW5", (0.56, 0.34, 0.18), 0.24))
    wh = M("Plst", (0.94, 0.92, 0.86), 0.85)
    box((5.2, 4.4, 1.9), (0, 0, 0.95), wh, 0.02, parent=e)
    box((5.3, 4.5, 2.0), (0, 0, 2.85), w, 0.02, parent=e)
    mesh("ChG", [(-2.65, -2.25, 3.85), (2.65, -2.25, 3.85), (0, -2.25, 5.35), (-2.65, 2.25, 3.85), (2.65, 2.25, 3.85), (0, 2.25, 5.35)], [(0, 1, 2), (3, 5, 4)], w, parent=e)
    for sx in (-1, 1):
        o = box((3.5, 6.0, 0.16), (sx * 1.62, -0.2, 4.55), _mat("ChR", lambda: stone_mat("ChR", (0.44, 0.24, 0.18), (0.34, 0.19, 0.14), (0.4, 0.2))), 0.02, (0, sx * 29.5, 0), e)
    box((5.6, 0.9, 0.10), (0, -2.7, 1.95), w, 0.01, parent=e)
    for k in range(15):
        box((0.10, 0.05, 0.62), (-2.6 + 5.2 * k / 14, -3.1, 2.3), w, 0.01, parent=e)
    box((5.6, 0.08, 0.08), (0, -3.1, 2.64), w, 0.01, parent=e)
    r = random.Random(3)
    for k in range(34):
        sphere(r.uniform(0.07, 0.13), (-2.5 + 5.0 * k / 33, -3.2 + r.uniform(-0.05, 0.05), 2.68 + r.uniform(0, 0.10)), M(f"Gera{k % 3}", ((0.88, 0.08, 0.12), (0.95, 0.30, 0.40), (0.20, 0.48, 0.16))[k % 3], 0.7), e, 10)
    for x in (-1.5, 1.5):
        for z in (1.0, 3.0):
            box((0.95, 0.08, 0.95), (x, -2.26, z), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.01, parent=e)
            box((0.80, 0.10, 0.80), (x, -2.26, z), M("Gls5", (0.16, 0.19, 0.24), 0.10, 0.6), 0, parent=e)
            box((0.04, 0.12, 0.80), (x, -2.27, z), M("FrW", (0.95, 0.94, 0.90), 0.6), 0, parent=e)
            for sx in (-1, 1):
                box((0.30, 0.07, 0.95), (x + sx * 0.64, -2.28, z), M("ShR", (0.72, 0.10, 0.12), 0.6), 0.01, parent=e)
    box((0.9, 0.1, 1.7), (0, -2.24, 0.85), w, 0.02, parent=e)
    return e


def pasta_tree(loc, s=1.0, seed=1, n=130, N=None, L_=1.0, pick=0, parent=None, rad=0.0125):
    """tree with bundles of long noodles; they swing in the wind"""
    r = random.Random(seed)
    e = root(loc, 0, s, parent, "PTree")
    wd = _mat("Bark5", lambda: noise_mat("Bark5", (0.26, 0.18, 0.11), (0.40, 0.29, 0.19), 5))
    gm = _mat("Leaf5", lambda: noise_mat("Leaf5", (0.20, 0.40, 0.12), (0.42, 0.62, 0.22), 2.4, 0.9, 0.1, 1.0, 6, dist=0.2))
    ps = M("Pasta", PASTA, 0.45, coat=0.25)
    tube([(0, 0, -0.1), (0.05, 0, 0.8), (0, 0, 1.7), (0.02, 0, 2.6)], 0.17, wd, e, 12, rs=[0.22, 0.17, 0.14, 0.08])
    tips = []
    for k in range(9):
        a = 2 * math.pi * k / 9 + r.uniform(-0.2, 0.2)
        z0, l_ = r.uniform(1.5, 2.3), r.uniform(1.0, 1.55)
        p = [(0, 0, z0), (0.5 * l_ * math.cos(a), 0.5 * l_ * math.sin(a), z0 + 0.45), (l_ * math.cos(a), l_ * math.sin(a), z0 + 0.55)]
        tube(p, 0.06, wd, e, 8, rs=[0.08, 0.055, 0.03])
        tips.append((p, a))
    for k in range(30):
        a, d, z = r.uniform(0, 6.28), r.uniform(0.0, 1.35), r.uniform(2.5, 3.2)
        sphere(r.uniform(0.34, 0.56), (d * math.cos(a), d * math.sin(a), z), gm, e, 14, 1, 1, 0.72)
    for q in range(4):                                                      # four groups of noodles, each with its own swing
        g = empty((0, 0, 2.55), "Nd", e)
        V, F = [], []
        for k in range(n // 4):
            a, d = r.uniform(0, 6.28), 1.62 * math.sqrt(r.uniform(0.05, 1))
            x, y, z = d * math.cos(a), d * math.sin(a), r.uniform(-0.10, 0.16)
            for j in range(3):
                l_ = L_ * r.uniform(0.75, 1.15)
                bx, by = r.uniform(-0.05, 0.05), r.uniform(-0.05, 0.05)
                pts = [(x + bx, y + by, z), (x + bx * 1.8, y + by * 1.8, z - 0.35 * l_), (x + bx * 1.4 + 0.02, y + by * 1.4, z - 0.72 * l_), (x + bx * 2.2, y + by * 2, z - l_)]
                b = len(V)
                pts = crv(pts, 3)
                for p in pts:
                    for t in range(5):
                        an = 2 * math.pi * t / 5
                        V.append((p[0] + rad * math.cos(an), p[1] + rad * math.sin(an), p[2]))
                for i in range(len(pts) - 1):
                    for t in range(5):
                        F.append((b + i * 5 + t, b + i * 5 + (t + 1) % 5, b + i * 5 + 5 + (t + 1) % 5, b + i * 5 + 5 + t))
        mesh("Ndl", V, F, ps, parent=g)
        anim(g, "rotation_euler", lambda f, q=q: (0.035 * math.sin(f * 0.10 + q * 1.4 + seed), 0.045 * math.sin(f * 0.085 + q + seed), 0), 1, None)
    return e


def swissman(k=0, **kw):
    p = guy(f"Sw{k}", "worker", dict(nose=0.8 + 0.3 * k, cheeks=0.9, jaw=0.4, smile=1.3), top=("long", ((0.93, 0.92, 0.88), (0.44, 0.56, 0.70))[k % 2]), pants=(0.36, 0.26, 0.18), hat=None, hair=((0.42, 0.26, 0.12), (0.62, 0.60, 0.57))[k % 2], beard="moustache" if k % 2 == 0 else "full", belly=0.4, **kw)
    return hat(p, "fedora", (0.24, 0.34, 0.20), (0.62, 0.16, 0.14))


def swisslady(k=0, scale=1.0):
    p = CA.dame(f"Sl{k}", (0.94, 0.92, 0.88), ((0.74, 0.14, 0.18), (0.20, 0.36, 0.58))[k % 2], (0.92, 0.90, 0.84), None, ((0.62, 0.42, 0.18), (0.34, 0.18, 0.08))[k % 2], cap=False, seed=120 + k, look=dict(nose=-0.5, nosew=-0.6, jaw=-0.7, lips=0.9, cheeks=0.6, smile=1.2))
    return p


def armful(loc=(0, 0, 0), parent=None, n=36, L_=0.75, seed=1, droop=0.42):
    """noodles draped over an arm or a basket edge"""
    r = random.Random(seed)
    e = empty(loc, "Arm", parent)
    ps = M("Pasta", PASTA, 0.45, coat=0.25)
    V, F = [], []
    for k in range(n):
        x = r.uniform(-0.16, 0.16)
        l_ = droop * r.uniform(0.75, 1.2)
        P = [(x, -0.07 - 0.01 * r.random(), -l_), (x + 0.01, -0.06, -0.10), (x, 0.0, 0.02 + 0.03 * r.random()), (x, 0.06, -0.10), (x + 0.01, 0.07 + 0.01 * r.random(), -l_ * r.uniform(0.7, 1.1))]
        b = len(V)
        for p in P:
            for t in range(5):
                an = 2 * math.pi * t / 5
                V.append((p[0] + 0.0085 * math.cos(an), p[1] + 0.0085 * math.sin(an), p[2]))
        for i in range(4):
            for t in range(5):
                F.append((b + i * 5 + t, b + i * 5 + (t + 1) % 5, b + i * 5 + 5 + (t + 1) % 5, b + i * 5 + 5 + t))
    mesh("Ndl", V, F, ps, parent=e, sub=1)
    return e


def basket(loc, s=1.0, full=True, parent=None):
    e = root(loc, 0, s, parent, "Bsk")
    m = _mat("Wick", lambda: noise_mat("Wick", (0.50, 0.34, 0.18), (0.74, 0.55, 0.32), 14, 0.9, 0.1, 1.0, 26, dist=0.02))
    lathe([(0.0, 0.01), (0.26, 0.01), (0.33, 0.18), (0.36, 0.32), (0.385, 0.33), (0.385, 0.36), (0.34, 0.36), (0.31, 0.18), (0.24, 0.04), (0.0, 0.04)], (0, 0, 0), m, (0, 0, 0), e, 44)
    tube([(-0.36, 0, 0.34), (-0.26, 0, 0.62), (0, 0, 0.74), (0.26, 0, 0.62), (0.36, 0, 0.34)], 0.022, m, e, 10)
    if full:
        for k in range(5):
            a = armful((0.20 * math.cos(k * 1.25), 0.20 * math.sin(k * 1.25), 0.42), e, 22, 0.6, k, 0.28)
            a.rotation_euler.z = k * 1.25 + 1.57
    return e


TVSEQ = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), "renders5", "tv", "%04d.png")


@sc("s1h")
def s1h(N):
    """what the family sees: a very serious man at a desk, a globe, a curtain (made grey afterwards)"""
    inside(N, 0.30)
    c = M("TvCur", (0.42, 0.42, 0.44), 0.9)
    box((6, 0.1, 4), (0, 1.75, 2), c, 0)
    for k in range(34):
        cyl(0.075, 4, (-2.5 + 0.15 * k, 1.62, 2), c, n=16)
    desk((0, 0.05, 0), 0, 2.4, 0.9, 0.80, M("TvDk", (0.16, 0.15, 0.15), 0.4))
    P = suit("Host", (0.10, 0.10, 0.11), dict(nose=0.7, jaw=1.0, cheeks=0.5, chin=0.5, brow=0.9, smile=-0.6), texd="suit_black", hair=(0.10, 0.08, 0.07), glasses=True)
    act(P, N, (0, 0.86), 0, "table", [(1, "table"), (int(N * 0.42), "pointup"), (int(N * 0.72), "table")], look=lambda f: ((0.10 * math.sin(f * 0.10), -4, 1.52 + 0.10 * math.sin(f * 0.45) * math.sin(f * 0.11)), 0.95), start=4)
    for k in range(4):
        box((0.30, 0.42, 0.008), (-0.02 + 0.01 * k, 0.02, 0.806 + 0.009 * k), M("PgW", (0.94, 0.91, 0.83), 0.9), 0.001, (0, 0, 3 * k - 4))
    earth((0.62, 0.10, 1.03), 0.17, (0, 23, -30))
    cyl(0.09, 0.05, (0.62, 0.10, 0.825), M("TvDk", (0.16, 0.15, 0.15), 0.4), n=30)
    tube([(-0.62, -0.02, 0.80), (-0.60, -0.02, 0.98), (-0.54, 0.02, 1.08)], 0.012, ST(), None, 8)
    lathe([(0, 0), (0.035, 0.01), (0.038, 0.12), (0.02, 0.15), (0, 0.155)], (-0.53, 0.03, 1.07), ST(0.4), (0, 25, 0), None, 24)
    light("AREA", (-1.8, -2.4, 2.8), 130, 1.0, (1, 1, 1), (0, 0.8, 1.3))
    light("SPOT", (1.8, 0.2, 3.4), 220, 0.3, (1, 1, 1), (0, 0.9, 1.4), 40, 0.6)
    cam([(1, (0.03, -2.05, 1.44), (0.03, 0.8, 1.36)), (N, (0.03, -1.85, 1.44), (0.03, 0.8, 1.37))], 44, "s")


@sc("s1")
def s1(N):
    """1957: the family in front of the set, the respected host on the screen"""
    inside(N, 0.40, (1.0, 0.92, 0.82))
    room(6.4, 7, 3.9, M("WallS5", (0.36, 0.50, 0.46), 0.85, 0.1), wood("KitF", (0.52, 0.34, 0.20), (0.66, 0.46, 0.29), 0.5, 0.2), None, None, -4.2)
    cyl(1.9, 0.02, (0, -0.2, 0.012), M("RugS", (0.66, 0.24, 0.18), 0.95), n=64)
    light("AREA", (-2.2, -3.0, 2.6), 90, 1.4, (1.0, 0.88, 0.68), (0, 0.4, 0.8))
    light("AREA", (0, 1.3, 1.3), 24, 0.7, (0.66, 0.80, 1.0), (0, -1.5, 0.8))
    tv = root((0, 2.05, 0), 0)
    wd = wood("TvW", (0.34, 0.18, 0.09), (0.50, 0.30, 0.16), 0.3, 0.5)
    box((1.30, 0.62, 0.95), (0, 0, 0.90), wd, 0.05, parent=tv)
    for sx in (-1, 1):
        for sy in (-1, 1):
            tube([(sx * 0.5, sy * 0.2, 0.44), (sx * 0.6, sy * 0.26, 0)], 0.028, wd, tv, 10, rs=[0.035, 0.018])
    box((0.98, 0.04, 0.72), (-0.10, -0.31, 0.95), M("TvF", (0.86, 0.82, 0.70), 0.5), 0.06, parent=tv, seg=5)
    q = empty((-0.10, -0.335, 0.95), "Scr", tv)
    m = img_mat("TvSeq", TVSEQ % 1, 0.2, 0.15, 0.9)                          # the host is a 3D scene of its own ("s1h", tools: v5/tvhost5.sh)
    t = next(n for n in m.node_tree.nodes if n.type == "TEX_IMAGE")
    t.image.source = "SEQUENCE"
    t.image_user.frame_duration, t.image_user.frame_start, t.image_user.use_auto_refresh = N, 1, True
    card(0.86, 0.60, m, (0, -0.012, 0), (90, 0, 0), q)
    for z in (0.72, 0.60):
        cyl(0.035, 0.05, (0.52, -0.32, z + 0.40), G(), (90, 0, 0), tv, 20)
    for sx in (-1, 1):
        tube([(0, 0, 1.38), (sx * 0.42, 0, 1.98)], 0.008, ST(), tv, 6)
    cl = root((1.42, 2.44, 1.72), 0)
    card(0.50, 0.66, tex("cal_apr1.png", 0.9), (0, 0, 0), (90, 0, 0), cl)
    so = M("Sofa", (0.22, 0.36, 0.52), 0.85)
    box((2.5, 0.80, 0.32), (0, -1.55, 0.32), so, 0.08, parent=None, seg=4)
    box((2.5, 0.24, 0.62), (0, -1.98, 0.62), so, 0.10, parent=None, seg=4)
    for sx in (-1, 1):
        box((0.26, 0.86, 0.56), (sx * 1.32, -1.58, 0.40), so, 0.10, parent=None, seg=4)
    F_ = [suit("Fa5", (0.30, 0.31, 0.33), dict(nose=0.8, cheeks=0.5), texd="suit_grey", hair=(0.24, 0.14, 0.07)), lady("Mo5", (0.74, 0.26, 0.28), (0.74, 0.26, 0.28), (0.50, 0.30, 0.12)), guy("Ki5", "worker", dict(nose=-0.4, jaw=-0.6, cheeks=0.8), top=("long", (0.86, 0.66, 0.22)), pants=(0.24, 0.28, 0.42), hat=None, hair=(0.44, 0.26, 0.12), hair_style="fluffy", scale=0.76)]
    for k, p in enumerate(F_):
        seated(p, N, ((-0.78, -1.52), (0.80, -1.52), (0.02, -1.50))[k][:2], 180, (0.03, 0.03, 0.17)[k], 3 + 3 * k, look=lambda f: ((-0.1, 2.0, 0.98), 0.95), hands=None)
    cam([(1, (0.9, -3.5, 1.95), (-0.05, 1.4, 0.95)), (N, (0.0, -1.15, 1.28), (-0.10, 2.0, 0.96))], 28, "s")


@sc("s2")
def s2(N):
    """sweep down to the farm in the Alps"""
    swiss(N)
    chalet((-4.6, 15, 0), 14, 1.0)
    for k, (x, y) in enumerate(((2.0, 8), (5.6, 10), (3.6, 13.5), (7.6, 15.5), (0.6, 12.5), (-0.8, 18), (4.2, 18.5))):
        pasta_tree((x, y, 0), 1.0 + 0.08 * (k % 3), k, 110, N)
    cam([(1, (-1.5, -6.0, 7.2), (0.5, 14, 4.6)), (N, (0.4, -1.5, 2.2), (1.0, 14, 2.8))], 26, "s")


@sc("s3")
def s3(N):
    """a happy family under the tree"""
    swiss(N)
    chalet((-4.4, 11, 0), 20, 0.9)
    pasta_tree((2.0, 3.2, 0), 1.15, 3, 170, N)
    pasta_tree((5.4, 7, 0), 1.0, 5, 110, N)
    f1 = fr("happy") - 8
    A = swissman(0)
    act(A, N, (-0.55, 0.9), 10, [(1, "hips"), (f1, "up")], "down", look=lambda f: ((0.3, -5, 1.6), 0.9), start=3)
    B = swisslady(0)
    act(B, N, (0.35, 0.8), -6, [(1, "waist")], [(1, "waist"), (f1, "up")], look=lambda f: ((-0.1, -5, 1.6), 0.9), start=5)
    C = guy("Kd5", "worker", dict(nose=-0.4, jaw=-0.6, cheeks=0.8, smile=1.5), top=("long", (0.86, 0.32, 0.26)), pants=(0.36, 0.26, 0.18), hat=None, hair=(0.62, 0.42, 0.18), hair_style="fluffy", scale=0.72)
    act(C, N, (-0.10, 0.15), 0, [(1, "up")], [(1, "down"), (f1, "up")], look=lambda f: ((0, -5, 1.2), 0.9), start=7, z=0.0)
    e = empty((0, 0, 0), "J")
    C.ob.parent = e
    anim(e, "location", lambda f: (0, 0, 0.09 * abs(math.sin(f * 0.25)) * (f > f1)), 1, None)
    basket((0.95, 0.15, 0), 1.0)
    cam([(1, (0.5, -4.1, 1.3), (0.3, 2, 1.55)), (N, (0.2, -3.0, 1.35), (0.2, 2, 1.50))], 28, "s")


@sc("s4")
def s4(N):
    """they pull the long noodles from the branches and lay them into baskets"""
    swiss(N)
    pasta_tree((0.0, 1.5, 0), 1.05, 3, 190, N, 1.05)
    pasta_tree((3.8, 5.0, 0), 1.0, 5, 120, N)
    pasta_tree((-3.8, 5.4, 0), 1.0, 6, 120, N)
    chalet((-3.4, 15, 0), 14, 0.9)
    f1 = fr("picking") - 6
    B = swisslady(0)
    pk = ((0.12, 0.46, 1.72), 1.0, (0.0, 0.5, 0.86), (-0.9, 0.0, 0.2))
    seq = [(1, pk), (20, "give"), (40, pk), (60, "give"), (80, pk)]
    act(B, N, (-0.95, 0.35), 152, seq, [(1, "give")], look=lambda f: ((-0.4, 1.2, 1.75), 0.9), start=5)
    armful((0, 0, 0), None, 30, 0.7, 4, 0.40)
    q = bpy.data.objects["Arm"]
    fn = hand("L", (-0.95, 0.35), 152, "give")
    anim(q, "location", lambda f: tuple(a + b for a, b in zip(fn(f)[0], (0.0, 0.03, 0.05))), 1, None)
    A = swissman(0)
    act(A, N, (1.05, 0.30), 208, [(1, "give")], [(1, pk), (14, "give"), (34, pk), (54, "give"), (74, pk)], look=lambda f: ((0.5, 1.2, 1.75), 0.9), start=3)
    w = armful((0, 0, 0), None, 34, 0.7, 5, 0.42)
    fn2 = hand("R", (1.05, 0.30), 208, "give")
    anim(w, "location", lambda f: tuple(a + b for a, b in zip(fn2(f)[0], (0.0, 0.03, 0.05))), 1, None)
    basket((-0.10, 0.0, 0), 1.1)
    cam([(1, (0.4, -3.4, 1.55), (0.0, 1.0, 1.60)), (N, (-0.2, -2.5, 1.5), (0.0, 1.0, 1.55))], 28, "s")


@sc("s5")
def s5(N):
    """close: noodles hang from a branch"""
    swiss(N)
    pasta_tree((0.0, 1.0, 0), 1.0, 3, 620, N, 1.0, rad=0.0072)
    cam([(1, (0.2, -2.6, 1.35), (0, 1, 2.0)), (N, (0.1, -1.7, 1.5), (0, 1, 2.0))], 30, "s", dof=5)


def bakelite(loc, rz=0, s=1.0, col=(0.06, 0.06, 0.065), ring=None, N=None):
    """old telephone; ring = fn(f) -> 0/1"""
    e, h = redphone(loc, rz)
    m = M(f"Bake{col}", col, 0.22, coat=0.8)
    for o in list(e.children) + list(h.children):
        if getattr(o, "data", None) and o.data.materials and o.data.materials[0].name.startswith("PhoneR"):
            o.data.materials[0] = m
    for o in e.children:
        if o.data and o.data.materials and o.data.materials[0].name.startswith("Dial"):
            for k in range(10):
                a = math.radians(-60 + 30 * k)
                cyl(0.0085, 0.004, (0.040 * math.cos(a), 0.040 * math.sin(a), 0.0105), m, parent=o, n=12)
            cyl(0.020, 0.005, (0, 0, 0.0105), m, parent=o, n=20)
    e.scale = (s,) * 3
    if ring:
        x, y, z = loc
        anim(h, "location", lambda f: (0, 0.03, 0.11 + (0.030 * abs(math.sin(f * 1.7)) if ring(f) else 0)), 1, None)
        anim(h, "rotation_euler", lambda f: (0, (0.16 * math.sin(f * 1.7)) if ring(f) else 0, 0), 1, None)
        anim(e, "rotation_euler", lambda f: (0, 0, math.radians(rz) + (0.05 * math.sin(f * 2.3) if ring(f) else 0)), 1, None)
        for sx in (-1, 1):
            for k in range(2):
                a = tube(crv([(sx * (0.13 + 0.03 * k), 0, 0.20 - 0.01 * k), (sx * (0.152 + 0.034 * k), 0, 0.235), (sx * (0.13 + 0.03 * k), 0, 0.27 + 0.01 * k)], 6), 0.0045, EM("RngE", (1.0, 0.80, 0.24), 2.4), e, 6)
                anim(a, "scale", lambda f, k=k: (1,) * 3 if ring(f) and (f // 3) % 3 > k else (0.001,) * 3, 1, None)
    return e, h


@sc("s8")
def s8(N):
    """a desk full of telephones, all of them ring at once"""
    inside(N, 0.46, (1.0, 0.93, 0.84))
    room(8, 7, 3.0, M("WallB5", (0.52, 0.46, 0.36), 0.85, 0.1), None, None, None, -3.4)
    light("AREA", (-1.8, -2.6, 2.9), 150, 1.4, (1.0, 0.90, 0.72), (0, 0.4, 0.8))
    light("AREA", (2.4, -1.4, 2.4), 50, 1.4, (0.78, 0.88, 1.0), (0, 0.4, 0.8))
    desk((0, 0.5, 0), 0, 3.0, 1.2, 0.76)
    f1 = fr("phones") - 6
    k = 0
    for j, y in enumerate((0.15, 0.50, 0.85)):
        for i in range(5):
            t = f1 + 2 * ((k * 7) % 15)
            bakelite((-1.04 + 0.52 * i + (0.12 if j == 1 else 0), y, 0.76), random.Random(k).uniform(-14, 14), 1.35, ((0.06, 0.06, 0.065), (0.70, 0.08, 0.07), (0.88, 0.84, 0.74))[(i + 2 * j) % 3], lambda f, t=t: f >= t)
            k += 1
    cam([(1, (-0.8, -1.9, 1.85), (0, 0.45, 0.86)), (N, (0.3, -1.35, 1.55), (0, 0.45, 0.88))], 29, "s")
    shake(f1, N, 0.012)


@sc("s9")
def s9(N):
    """a lady on the line dreams of the tree"""
    inside(N, 0.52, (1.0, 0.94, 0.88))
    room(6, 6, 4.0, M("WallPk", (0.88, 0.66, 0.62), 0.85, 0.1), wood("KitF", (0.52, 0.34, 0.20), (0.66, 0.46, 0.29), 0.5, 0.2), None, None, -3.2)
    light("AREA", (-1.8, -2.4, 2.7), 130, 1.4, (1.0, 0.92, 0.80), (0, 0.4, 1.2))
    light("AREA", (2.2, -1.6, 2.0), 40, 1.4, (0.80, 0.90, 1.0), (0, 0.4, 1.2))
    P = lady("Clr", (0.20, 0.44, 0.50), (0.18, 0.40, 0.46), (0.52, 0.30, 0.12), look=dict(nose=-0.3, nosew=-0.5, jaw=-0.6, lips=0.9, cheeks=0.5, smile=0.9))
    f1 = fr("spaghetti") - 6
    ear = ((0.135, 0.075, 1.50), 1.0, (-0.10, 0.15, 1.0), (-1.0, 0.0, 0.0))
    act(P, N, (-0.55, 0.3), 12, [(1, ear)], [(1, "waist"), (f1, "pointup")], look=lambda f: (lerp((0.2, -5, 1.5), (0.9, -1.6, 2.1), S2(f, f1, f1 + 10)), 0.9), start=5)
    hs = empty((0, 0, 0), "Rcv")
    m = M("Bake(0.06, 0.06, 0.065)", (0.06, 0.06, 0.065), 0.22, coat=0.8)
    tube([(0, -0.045, -0.095), (0, 0.008, -0.07), (0, 0.012, 0.06), (0, -0.030, 0.090)], 0.017, m, hs, 12)
    cyl(0.028, 0.03, (0, -0.055, -0.10), m, (90, 0, 0), hs, 18)
    cyl(0.028, 0.03, (-0.0, -0.040, 0.095), m, (90, 0, 0), hs, 18)
    held(hs, "R", (-0.55, 0.3), 12, ear, (0.02, -0.055, 0.075), (0, 0, 66))
    b = root((0.66, 1.15, 0.80), 0, 0.46)
    n0 = set(bpy.data.objects)
    pasta_tree((0, 0, 0), 1.0, 3, 120, N, 1.0, parent=b)
    for k, (x, z, r_) in enumerate(((0.0, 1.55, 0.92),)):
        o = sphere(r_ * 1.0, (0.72, 1.75, 1.55), M("ThkW", (0.97, 0.98, 1.0), 0.95), None, 40, 1.05, 0.12, 0.95)
        pop(o, f1 - 2, 9)
        for q in range(9):
            a = 2 * math.pi * q / 9
            u = sphere(0.36, (0.72 + 0.90 * math.cos(a), 1.76, 1.55 + 0.80 * math.sin(a)), M("ThkW", (0.97, 0.98, 1.0), 0.95), None, 24, 1, 0.25, 1)
            pop(u, f1 - 2 + q // 2, 9)
    for k, (x, z, r_) in enumerate(((-0.30, 1.80, 0.055), (-0.18, 1.84, 0.085))):
        pop(sphere(r_, (x, 0.75, z), M("ThkW", (0.97, 0.98, 1.0), 0.95), None, 20), f1 - 6 + 2 * k, 7)
    pop(b, f1 - 1, 8)
    cam([(1, (-0.3, -2.6, 1.55), (-0.45, 0.4, 1.45)), (f1, (0.05, -2.4, 1.55), (-0.1, 0.5, 1.48)), (N, (0.2, -2.3, 1.55), (0.12, 0.6, 1.50))], 28, "s")


@sc("s10")
def s10(N):
    """a very serious gentleman answers"""
    inside(N, 0.46, (1.0, 0.93, 0.84))
    room(6, 6, 2.9, M("WallB5", (0.52, 0.46, 0.36), 0.85, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.2)
    light("AREA", (-1.8, -2.4, 2.7), 130, 1.4, (1.0, 0.90, 0.74), (0, 0.4, 1.2))
    light("AREA", (2.2, -1.6, 2.0), 45, 1.4, (0.76, 0.88, 1.0), (0, 0.4, 1.2))
    desk((0, 0.1, 0), 0, 1.9, 0.85, 0.76)
    chair((0, 1.0, 0), 0)
    P = suit("Bbc", (0.10, 0.11, 0.15), dict(nose=1.3, chin=0.9, cheeks=-0.2, long=0.5, jaw=0.2, brow=0.6, btilt=0.2), hair=(0.40, 0.38, 0.36), hair_style="receding", beard="moustache", glasses=True)
    ear = ((0.135, 0.075, 1.50), 1.0, (-0.10, 0.15, 1.0), (-1.0, 0.0, 0.0))
    f1 = fr("helpful") - 6
    sit(P, N, (0, 0.92), 0, 0.46, 5, look=lambda f: (lerp((0.3, -2, 1.0), (0.0, -5, 1.35), S2(f, f1, f1 + 9)), 0.9), hands=((-0.17, 0.80, 1.06), (0.30, 0.30, 0.76)))
    hs = empty((-0.165, 0.745, 1.13), "Rcv")
    hs.rotation_euler.z = math.radians(66)
    m = M("Bake(0.06, 0.06, 0.065)", (0.06, 0.06, 0.065), 0.22, coat=0.8)
    tube([(0, -0.045, -0.095), (0, 0.008, -0.07), (0, 0.012, 0.06), (0, -0.030, 0.090)], 0.017, m, hs, 12)
    cyl(0.028, 0.03, (0, -0.055, -0.10), m, (90, 0, 0), hs, 18)
    cyl(0.028, 0.03, (0, -0.040, 0.095), m, (90, 0, 0), hs, 18)
    bakelite((-0.55, 0.15, 0.76), 14, 1.2)[1].scale = (0.001,) * 3
    s = sign5("INFORMATION", (0.42, -0.18, 0.76), -4, 0.58, 0.13, (0.16, 0.12, 0.09), (0.95, 0.82, 0.42), 0.085, 0)
    cam([(1, (0.5, -2.1, 1.42), (0, 0.6, 1.05)), (N, (0.1, -1.36, 1.42), (0.03, 0.6, 1.01))], 29, "s")


@sc("s11")
def s11(N):
    """the sprig goes into the tin; it stands there and droops"""
    inside(N, 0.55, (1.0, 0.95, 0.88))
    room(6, 6, 2.9, M("WallK", (0.90, 0.80, 0.56), 0.8, 0.1), None, None, None, -3.0)
    light("AREA", (-1.4, -1.8, 2.4), 90, 1.0, (1.0, 0.93, 0.80), (0, 0, 0.9))
    light("AREA", (1.8, -1.0, 1.8), 30, 1.0, (0.80, 0.90, 1.0), (0, 0, 0.9))
    box((3.4, 1.4, 0.06), (0, 0.2, 0.73), wood("KtT", (0.56, 0.38, 0.22), (0.72, 0.52, 0.32), 0.6, 0.1), 0.01)
    f1, f2 = fr("tin"), fr("hope")
    t = empty((0, 0, 0.76), "Tin")
    lathe([(0.0, 0.006), (0.148, 0.006), (0.158, 0.0), (0.158, 0.016), (0.150, 0.022), (0.150, 0.34), (0.158, 0.350), (0.158, 0.364), (0.146, 0.364), (0.146, 0.30)], (0, 0, 0), ST(0.22), (0, 0, 0), t, 64, cap=False)
    lathe([(0.1515, 0.045), (0.1515, 0.318)], (0, 0, 0), M("TinR", (0.80, 0.08, 0.07), 0.4, coat=0.4), (0, 0, 0), t, 64, cap=False)
    lathe([(0.1525, 0.14), (0.1525, 0.235)], (0, 0, 0), M("TinW", (0.95, 0.92, 0.82), 0.5), (0, 0, 0), t, 64, cap=False)
    n = 9
    s_ = "TOMATO SAUCE"
    for i, ch in enumerate(s_):
        a = math.radians(-90 + (i - (len(s_) - 1) / 2) * 8.4)
        if ch != " ":
            text(ch, (0.1545 * math.cos(a), 0.1545 * math.sin(a), 0.172), 0.038, M("TinR", (0.80, 0.08, 0.07), 0.4, coat=0.4), (90, 0, math.degrees(a) + 90), parent=t, ext=0.0008)
    card_ = lathe([(0.0, 0.318), (0.144, 0.318)], (0, 0, 0), M("Sce", (0.76, 0.10, 0.04), 0.15, coat=0.9), (0, 0, 0), t, 48, cap=False)
    ps = M("Pasta", PASTA, 0.45, coat=0.25)
    g = M("Lf11", (0.26, 0.56, 0.18), 0.6)
    b = empty((0, 0, 0), "Spr")
    tube([(0, 0, 0), (0.01, 0, 0.16), (0, 0, 0.36)], 0.010, M("Stm", (0.42, 0.30, 0.17), 0.8), b, 8)
    r = random.Random(4)
    for k in range(9):
        a, z = r.uniform(0, 6.28), 0.18 + 0.022 * k
        mesh("Lf", [(0, 0, z), (0.05 * math.cos(a) - 0.018 * math.sin(a), 0.05 * math.sin(a) + 0.018 * math.cos(a), z + 0.035), (0.11 * math.cos(a), 0.11 * math.sin(a), z + 0.02), (0.05 * math.cos(a) + 0.018 * math.sin(a), 0.05 * math.sin(a) - 0.018 * math.cos(a), z + 0.035)], [(0, 1, 2, 3)], g, parent=b, smooth=False, solid=0.002)
    for k in range(12):
        a, z, l_ = r.uniform(0, 6.28), r.uniform(0.24, 0.36), r.uniform(0.26, 0.42)
        q = empty((0, 0, z), "Nq", b)
        c, s0 = math.cos(a), math.sin(a)
        tube(crv([(0, 0, 0), (0.05 * c, 0.05 * s0, 0.05), (0.12 * c, 0.12 * s0, 0.03), (0.165 * c, 0.165 * s0, -0.10), (0.175 * c, 0.175 * s0, -l_ * 0.72)], 6), 0.0075, ps, q, 8)
        anim(q, "rotation_euler", lambda f, k=k: (0.07 * math.sin(f * 0.16 + k), 0.07 * math.cos(f * 0.14 + k), 0), 1, None)
    k_ = lambda f: S2(f, f1 - 14, f1 + 6)  # noqa: E731
    anim(b, "location", lambda f: (0.40 * (1 - k_(f)), 0, 1.02 + 0.16 * (1 - k_(f)) + 0.42 * math.sin(math.pi * k_(f)) * (1 - 0.4 * k_(f)) + 0.02 * math.sin(f * 0.15) * (1 - k_(f))), 1, None)
    anim(b, "rotation_euler", lambda f: (0, 0.35 * (1 - k_(f)) + 0.16 * S2(f, f2, f2 + 16), 0.4 * (1 - k_(f))), 1, None)
    cam([(1, (0.45, -1.75, 1.35), (0.16, 0, 1.12)), (f1, (0.25, -1.85, 1.30), (0.03, 0, 1.04)), (N, (-0.05, -1.88, 1.16), (0, 0, 0.93))], 32, "s", dof=6)


SCENES = SC
