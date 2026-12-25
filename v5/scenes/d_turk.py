"""The Turk, a chess machine with a man inside: the palace of 1770, Napoleon, the cutaway."""
from k5 import *
from k5 import _mat

W, H0, H1, D = 1.70, 0.34, 1.16, 0.86                                       # cabinet: width, underside, top, depth


def hall(N, amb=0.45):
    inside(N, amb, (1.0, 0.94, 0.86))
    fl = _mat("HallF", lambda: checker("HallF", (0.92, 0.89, 0.82), (0.32, 0.36, 0.44), 0.9, 0.14))
    box((18, 16, 0.1), (0, 2, -0.05), fl, 0)
    wl, g = M("WallH", (0.92, 0.88, 0.78), 0.8, 0.15), G()
    panel_wall(16, 5.2, (0, 7.6, 0), 0, None, 8, wl, g)
    panel_wall(14, 5.2, (-7.4, 1.4, 0), 90, None, 7, wl, g)
    panel_wall(14, 5.2, (7.4, 1.4, 0), -90, None, 7, wl, g)
    for x in (-4.6, 4.6):
        n = 40
        V = [(x + 1.1 * (i / n - 0.5) * 1.6, 7.42 + 0.06 * math.sin(i * 1.7), z) for i in range(n + 1) for z in (0.1, 4.4)]
        mesh("Curt", V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M("CurtB", (0.14, 0.24, 0.48), 0.85))
    chandelier((0, 2.4, 4.0), 1.7)
    light("AREA", (0, 1.0, 4.2), 330, 2.4, (1.0, 0.84, 0.60), (0, 1.4, 0.6))
    light("AREA", (-3.2, -4.2, 3.4), 170, 2.0, (1.0, 0.92, 0.80), (0, 0.6, 1.2))
    light("AREA", (4.2, -2.6, 2.6), 60, 2.0, (0.74, 0.84, 1.0), (0, 0.6, 1.2))
    S["look_bloom"], S["look_bloom_th"] = 0.35, 0.8


PROF = dict(P=[(0.0, 0), (0.024, 0), (0.025, 0.006), (0.014, 0.018), (0.009, 0.036), (0.015, 0.040), (0.009, 0.043), (0.014, 0.053), (0.010, 0.064), (0, 0.068)],
            R=[(0.0, 0), (0.027, 0), (0.028, 0.008), (0.018, 0.022), (0.016, 0.054), (0.023, 0.058), (0.023, 0.078), (0.014, 0.078), (0.014, 0.070), (0, 0.070)],
            K=[(0.0, 0), (0.029, 0), (0.030, 0.008), (0.018, 0.022), (0.012, 0.062), (0.021, 0.070), (0.013, 0.074), (0.021, 0.098), (0.006, 0.106), (0.006, 0.122), (0, 0.124)])
START = [(i, j, ("R", "P", "P", "K", "K", "P", "P", "R")[i] if j in (0, 7) else "P", j > 3) for j in (0, 1, 6, 7) for i in range(8)]
MID = [(0, 0, "R", 0), (4, 0, "K", 0), (7, 0, "R", 0), (0, 1, "P", 0), (1, 2, "P", 0), (4, 3, "P", 0), (6, 1, "P", 0), (2, 4, "P", 1), (3, 5, "P", 1), (5, 6, "P", 1), (6, 6, "P", 1), (3, 7, "R", 1), (6, 7, "K", 1), (0, 5, "P", 1)]


def board5(parent=None, z=H1, y=-0.02, s=0.62, men=MID, skip=()):
    """chessboard with loose pieces; returns {(i, j): object}, sq(i, j) -> place in the parent's frame"""
    e = empty((0, y, z), "Bd", parent)
    box((s + 0.06, s + 0.06, 0.035), (0, 0, 0.017), wood("BdW", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 0.35, 0.4), 0.006, parent=e)
    card(s, s, tex("chess.png", 0.35), (0, 0, 0.0362), (0, 0, 0), e, "Sq")
    c = s / 8.89
    lt, dk = M("PcW", (0.93, 0.87, 0.74), 0.3, coat=0.5), M("PcB", (0.36, 0.07, 0.06), 0.3, coat=0.5)
    sq = lambda i, j: ((i - 3.5) * c, (j - 3.5) * c, 0.037)  # noqa: E731
    P = {}
    for i, j, k, d in men:
        if (i, j) in skip:
            continue
        P[(i, j)] = lathe(PROF[k], sq(i, j), dk if d else lt, (0, 0, 0), e, 22)
    return e, P, sq


def cabinet(loc=(0, 0, 0), rz=0, doors=None, gears=True, front=True, back=True, N=None):
    """walnut chest on castors; doors = [fn(f)] * 3, opening angle in degrees"""
    e = root(loc, rz, 1, None, "Cab")
    w = _mat("Waln", lambda: wood("Waln", (0.27, 0.14, 0.07), (0.46, 0.27, 0.14), 0.35, 0.35))
    g = G()
    box((W + 0.10, D + 0.10, 0.05), (0, 0, H1 - 0.025), w, 0.012, parent=e)
    box((W, D, 0.04), (0, 0, H0 + 0.02), w, 0.008, parent=e)
    box((W + 0.04, D + 0.04, 0.10), (0, 0, H0 - 0.05), w, 0.015, parent=e)
    for sx in (-1, 1):
        box((0.035, D - 0.01, H1 - H0 - 0.04), (sx * (W / 2 - 0.018), 0, (H0 + H1) / 2 - 0.01), w, 0.004, parent=e)
        for sy in (-1, 1):
            cyl(0.028, 0.16, (sx * (W / 2 - 0.1), sy * (D / 2 - 0.1), H0 - 0.17), g, parent=e, n=14)
            cyl(0.085, 0.045, (sx * (W / 2 - 0.1), sy * (D / 2 - 0.1), 0.085), g, (0, 90, 0), e, 26, bevel=0.008)
    if back:
        box((W, 0.03, H1 - H0), (0, D / 2 - 0.015, (H0 + H1) / 2), M("CabIn", (0.20, 0.12, 0.07), 0.9), 0.003, parent=e)
    lw = W / 3
    ds = []
    if front:
        for k in range(3):
            x0 = -W / 2 + lw * k
            h = empty((x0 + (0 if k < 2 else lw), -D / 2, H0 + 0.04), f"Door{k}", e)
            sg = 1 if k < 2 else -1
            box((lw - 0.012, 0.028, H1 - H0 - 0.10), (sg * lw / 2, 0, (H1 - H0 - 0.10) / 2 + 0.005), w, 0.006, parent=h)
            box((lw - 0.13, 0.012, H1 - H0 - 0.24), (sg * lw / 2, -0.016, (H1 - H0 - 0.10) / 2 + 0.005), M("WalL", (0.56, 0.36, 0.19), 0.35, coat=0.4), 0.006, parent=h)
            sphere(0.018, (sg * (lw - 0.05), -0.035, 0.36), g, h, 16)
            if doors and doors[k]:
                anim(h, "rotation_euler", lambda f, fn=doors[k], sg=sg: (0, 0, -sg * math.radians(fn(f))), 1, None)
            ds.append(h)
        for k in (1, 2):
            box((0.03, 0.03, H1 - H0), (-W / 2 + lw * k, -D / 2 + 0.03, (H0 + H1) / 2), w, 0.003, parent=e)
    if gears:
        r = random.Random(3)
        for k, (x, z, R_, n) in enumerate(((-0.62, 0.64, 0.15, 18), (-0.42, 0.86, 0.10, 13), (-0.66, 0.93, 0.085, 11), (-0.38, 0.60, 0.075, 10), (-0.55, 0.80, 0.06, 9))):
            q = empty((x, -D / 2 + 0.12 + 0.04 * (k % 2), z), "Gear", e)
            pts = []
            for i in range(n * 4):
                a = 2 * math.pi * i / (n * 4)
                rr = R_ * (1.0 if i % 4 in (1, 2) else 0.84)
                pts.append((rr * math.cos(a), rr * math.sin(a)))
            extrude(pts, 0.022, (0, 0.011, 0), g if k % 2 else M("Brz2", (0.70, 0.44, 0.20), 0.3, metal=1.0), (90, 0, 0), q, 0.003)
            cyl(R_ * 0.18, 0.05, (0, 0, 0), ST(), (90, 0, 0), q, 14)
            anim(q, "rotation_euler", lambda f, d=(1 if k % 2 else -1), n=n: (0, d * f * 0.9 / n, 0), 1, None)
        cyl(0.09, 0.34, (-0.55, 0.06, 0.55), g, (0, 90, 0), e, 28)
    return e, ds


def turk_at(e, N, seq=None, look=None, pipe=False):
    """the figure behind the chest (turned to us), its left arm plays"""
    T = turk()
    rz = e.rotation_euler.z if hasattr(e, "rotation_euler") else 0
    x, y = e.location.x, e.location.y
    c, s = math.cos(rz), math.sin(rz)
    at = (x - s * 0.60, y + c * 0.60)
    P = T
    w = lambda p: (x + c * p[0] - s * p[1], y + s * p[0] + c * p[1], p[2])  # noqa: E731
    seq = seq or [(1, (0.30, 0.02, 1.30))]

    def left(f):
        i = 0
        while i + 1 < len(seq) and f >= seq[i + 1][0]:
            i += 1
        p = seq[i][1]
        if i + 1 < len(seq):
            d = min(12, seq[i + 1][0] - seq[i][0])
            k = S2(f, seq[i + 1][0] - d, seq[i + 1][0])
            q = seq[i + 1][1]
            p = lerp(p, q, k)
            p = (p[0], p[1], p[2] + 0.10 * math.sin(math.pi * k))
        return w(p), 1.0, (0.0, -0.9, -0.45), (0, 0, -1.0)
    T.mocap("77_02", 1, N + 2, start=6, speed=0.02, face=math.degrees(rz), at=at, z=0.24, inplace=True, look=look or (lambda f: ((*w((0.0, -0.5, 1.1))[:2], 1.1), 0.8)),
            ik={"L": left, "R": lambda f: (w((-0.52, 0.10, 1.24)), 1.0, (0.1, -1.0, 0.0), (0, 0, -1.0))})
    return T


def inventor(name="Kemp", **k):
    return CA.gent(name, (62, 44, 92), (206, 182, 128), (0.30, 0.24, 0.42), wig=True, hat=None, trim=(214, 176, 90), seed=61, look=dict(nose=1.1, chin=0.5, cheeks=-0.2, smile=0.9), **k)


def courtiers(n=4):
    C = [((150, 60, 70), (230, 214, 180)), ((60, 96, 110), (224, 200, 150)), ((190, 160, 100), (120, 60, 60)), ((70, 84, 60), (220, 210, 180))]
    out = []
    for k in range(n):
        if k % 2:
            out.append(CA.dame(f"Cd{k}", ((0.62, 0.40, 0.56), (0.36, 0.52, 0.62))[k // 2 % 2], ((0.72, 0.52, 0.66), (0.44, 0.60, 0.70))[k // 2 % 2], None, None, (0.86, 0.84, 0.79), cap=False, seed=70 + k))
        else:
            out.append(CA.gent(f"Cg{k}", *C[k], (0.80, 0.74, 0.62), wig=True, hat=None, seed=70 + k, belly=0.3 * k / 2, look=dict(nose=0.6 + 0.3 * k, cheeks=0.5, smile=0.4)))
    return out


def throne(loc, rz=0):
    e = root(loc, rz, 1, None, "Thr")
    r, g = M("ThrR", (0.60, 0.06, 0.10), 0.85), G()
    box((2.4, 1.9, 0.18), (0, 0, 0.09), M("ThrS", (0.62, 0.08, 0.12), 0.9), 0.02, parent=e)
    box((0.80, 0.72, 0.12), (0, 0, 0.60), r, 0.04, parent=e)
    box((0.86, 0.14, 1.40), (0, 0.36, 1.22), g, 0.05, parent=e)
    box((0.70, 0.06, 1.16), (0, 0.27, 1.22), r, 0.05, parent=e)
    for sx in (-1, 1):
        box((0.09, 0.70, 0.09), (sx * 0.42, -0.02, 0.88), g, 0.03, parent=e)
        for sy in (-1, 1):
            box((0.09, 0.09, 0.72 if sy < 0 else 0.6), (sx * 0.42, sy * 0.30, 0.50), g, 0.02, parent=e)
        sphere(0.08, (sx * 0.40, 0.36, 2.0), g, e, 20)
    lathe([(0.14, 0), (0.18, 0.06), (0.10, 0.12), (0.0, 0.16)], (0, 0.36, 1.92), g, (0, 0, 0), e, 28)
    return e


def empress(N, at, face, look):
    p = CA.dame("Empr", (0.20, 0.26, 0.56), (0.24, 0.32, 0.64), None, None, (0.86, 0.84, 0.79), cap=False, seed=80, belly=0.5, look=dict(nose=0.3, cheeks=1.0, jaw=0.3, chin=0.4, smile=0.3))
    crown(p, h=0.06)
    act(p, N, at, face, "waist", "waist", look=look, start=4, z=0.18)
    return p


@sc("t1")
def t1(N):
    """he rolls the chest across the hall to the throne"""
    hall(N)
    f1 = fr("rolls")
    x = lambda f: -3.6 + 3.1 * S2(f, 6, N - 18)  # noqa: E731
    e, ds = cabinet((0, 1.6, 0), 0, gears=False)
    anim(e, "location", lambda f: (x(f), 1.6, 0), 1, None)
    K = inventor()
    walk(K, N, (0, 1.6), 90, 0.62, 1.6, look=lambda f: ((x(f) + 6, 1.8, 1.7), 0.8))
    T = []
    for f in range(1, N + 3):
        bpy.context.scene.frame_set(f)
        q = K.bone_world("root")
        T.append(q.x)
    pr_ = lambda s: (lambda f: ((x(f) - W / 2 - 0.02, 1.6 + (0.26 if s == "L" else -0.26), 1.02), 1.0, (0.4, 0, 0.9), (1.0, 0, 0)))  # noqa: E731
    h = empty((0, 0, 0), "Push")
    walk(K, N, (0, 1.6), 90, 0.62, 1.6, look=lambda f: ((T[min(len(T) - 1, int(f) - 1)] + 4, 1.8, 1.5), 0.8),
         ik={s: (lambda f, s=s: ((T[min(len(T) - 1, max(0, int(f) - 1))] + 0.42, 1.6 + (0.24 if s == "L" else -0.24), 1.04), 1.0, (0.4, 0, 0.9), (1.0, 0, 0))) for s in "LR"})
    K.ob.parent = h
    anim(h, "location", lambda f: (x(f) - W / 2 - 0.44 - T[min(len(T) - 1, max(0, int(f) - 1))], 0, 0), 1, None)
    throne((3.0, 3.2, 0), -32)
    empress(N, (2.85, 2.95), -38, lambda f: ((x(f), 1.6, 1.2), 0.9))
    Cs = [stander(p, 0, start=2 + k, R=("waist", "down", "hips", "waist")[k], L="waist") for k, p in enumerate(courtiers(4))]
    crowd5(Cs, [(-4.6, 4.6, 30), (-3.4, 5.2, 14), (-2.0, 5.4, 6), (-0.6, 5.6, 0), (0.9, 5.5, -10), (4.9, 4.4, -40), (5.3, 3.2, -60)], 2)
    cam([(1, (-2.6, -3.0, 2.2), (-2.4, 2.4, 1.05)), (N, (1.5, -2.8, 1.75), (1.2, 2.4, 1.10))], 25, "s")


@sc("t2")
def t2(N):
    """the figure in the turban, the board"""
    hall(N)
    e, _ = cabinet((0, 1.2, 0), 0, gears=False)
    board5(e, men=START)
    turk_at(e, N, look=lambda f: ((0.4 * math.sin(f * 0.05), -4, 1.5), 0.9))
    cam([(1, (-1.5, -1.9, 2.3), (0, 1.5, 1.5)), (int(N * 0.55), (0.9, -1.4, 1.9), (0, 1.6, 1.6)), (N, (0.35, -0.55, 1.75), (0, 1.6, 1.50))], 28, "s")


@sc("t3")
def t3(N):
    """doors open: gears"""
    hall(N)
    f1 = fr("opens") - 3
    e, _ = cabinet((0, 1.2, 0), 0, doors=[lambda f: 112 * S2(f, f1, f1 + 12), None, None])
    board5(e, men=START)
    turk_at(e, N)
    light("POINT", (-0.55, 0.5, 1.0), 7, 0.1, (1.0, 0.80, 0.50))
    K = inventor()
    act(K, N, (-1.75, 0.65), 40, "waist", [(1, "down"), (f1, "present")], look=lambda f: (lerp((-0.5, 0.8, 0.9), (0, -5, 1.6), S2(f, f1 + 22, f1 + 34)), 0.9), start=4)
    cam([(1, (0.5, -2.9, 1.65), (-0.2, 1.2, 1.15)), (f1 + 8, (0.1, -2.4, 1.40), (-0.3, 1.1, 1.0)), (N, (-0.25, -0.95, 1.00), (-0.52, 0.8, 0.80))], 28, "s")


@sc("t4")
def t4(N):
    """a big key turns in the side of the chest"""
    hall(N)
    e, _ = cabinet((0, 1.2, 0), 0, gears=False)
    board5(e, men=START)
    turk_at(e, N)
    k = empty((-W / 2 - 0.02, 1.2, 0.80), "Key")
    g = G()
    tube([(0, 0, 0), (-0.20, 0, 0)], 0.018, g, k, 14)
    for sy in (-1, 1):
        lathe([(0.052, -0.012), (0.072, -0.012), (0.072, 0.012), (0.052, 0.012), (0.052, -0.012)], (-0.23, sy * 0.062, 0), g, (0, 90, 0), k, 32, cap=False)
    rt = lambda f: 1.35 * (f // 12 + ease(min(1, (f % 12) / 8), "s"))  # noqa: E731
    anim(k, "rotation_euler", lambda f: (-rt(f), 0, 0), 1, None)
    K = inventor()
    act(K, N, (-1.55, 1.15), 82, [(1, ((0.0, 0.46, 0.86), 1.0, (0.0, 1.0, 0.1), (0.6, 0, -0.8)))], "waist", look=(-0.95, 1.2, 0.85), start=4)
    cam([(1, (-1.6, -1.35, 1.35), (-0.95, 1.2, 0.95)), (N, (-1.35, -0.75, 1.15), (-0.92, 1.2, 0.88))], 32, "s")


def opponent(kind="count"):
    if kind == "nap":
        t = CA.gent("Nap", (30, 40, 78), (236, 232, 220), (0.93, 0.91, 0.86), wig=False, hat=None, trim=(222, 184, 84), hair=(0.12, 0.08, 0.05), hs="short", seed=90, belly=0.5, look=dict(nose=0.7, chin=0.8, cheeks=0.5, jaw=0.2, brow=0.6, btilt=0.7), stock=(0.94, 0.93, 0.90))
        return bicorne(t)
    return courtiers(3)[2]


def play(N, seq, opp=None, face=180, oseq="waist", olook=None, men=MID, skip=()):
    e, _ = cabinet((0, 1.2, 0), 0, gears=False)
    b, P, sq = board5(e, men=men, skip=skip)
    T = turk_at(e, N, seq)
    return e, b, P, sq, T


def carry(o, sq, a, b, f0, f1, lift=0.12):
    """a piece goes from place a to place b between f0 and f1"""
    def fn(f):
        k = S2(f, f0, f1)
        p = lerp(a, b, k)
        return (p[0], p[1], p[2] + lift * math.sin(math.pi * k))
    anim(o, "location", fn, 1, None)


@sc("t5")
def t5(N):
    """the arm lifts a pawn and sets it down; the count throws up his hands"""
    hall(N)
    f1, f2 = 10, fr("winning") - 4
    e, b, P, sq, T = play(N, [(1, (0.34, 0.10, 1.32)), (f1, (0.10, 0.10, 1.31)), (f1 + 16, (0.10, -0.05, 1.31)), (f1 + 30, (0.34, 0.12, 1.32))])
    carry(P[(5, 6)], sq, sq(5, 6), sq(5, 3), f1, f1 + 16)
    O = courtiers(3)[2] if False else CA.gent("Cnt", (66, 100, 112), (226, 204, 156), (0.80, 0.74, 0.62), wig=True, hat=None, seed=77, belly=0.6, look=dict(nose=1.1, cheeks=0.9, smile=-0.6, btilt=-0.6))
    act(O, N, (0.95, 0.15), 138, [(1, "waist"), (f2, "head")], [(1, "chin"), (f2, "head")], look=lambda f: ((0.0, 1.2, 1.2 + 0.4 * S2(f, f2, f2 + 8)), 0.9), start=5)
    cam([(1, (-1.4, -1.9, 1.95), (0.1, 1.1, 1.35)), (N, (-0.9, -1.35, 1.75), (0.2, 1.1, 1.40))], 28, "s")


def napo(N, seq, acts, look, start=5):
    hall(N)
    e, b, P, sq, T = play(N, seq)
    O = opponent("nap")
    act(O, N, (0.86, 0.10), 142, *acts, look=look, start=start)
    return e, b, P, sq, T, O


NP = ((0.05, 0.62, 1.24), 1.0, (-0.35, 0.9, -0.35), (0.0, -0.2, -1.0))        # his hand over the board


@sc("t9")
def t9(N):
    """he moves a pawn where it may not go; the machine puts it back"""
    f1 = fr("machine") - 4
    e, b, P, sq, T, O = napo(N, [(1, (0.34, 0.12, 1.34)), (f1, (0.13, -0.16, 1.31)), (f1 + 15, (0.10, -0.24, 1.31)), (f1 + 28, (0.34, 0.12, 1.33))],
                             ([(1, NP), (18, "waist")], "waist"), lambda f: ((0.0, 1.2, 1.2), 0.9))
    a, c, d = sq(6, 1), sq(6, 4), sq(6, 1)

    def fn(f):
        if f < f1 - 2:
            k = S2(f, 2, 13)
            p = lerp(a, c, k)
        else:
            k = S2(f, f1, f1 + 14)
            p = lerp(c, d, k)
        return (p[0], p[1], p[2] + 0.10 * math.sin(math.pi * k))
    anim(P[(6, 1)], "location", fn, 1, None)
    cam([(1, (-0.9, -0.9, 2.05), (0.15, 1.1, 1.22)), (N, (-0.6, -0.55, 1.95), (0.15, 1.15, 1.25))], 30, "s")


@sc("t10")
def t10(N):
    """second time: the piece is taken off the board"""
    f1 = fr("took") - 5
    e, b, P, sq, T, O = napo(N, [(1, (0.34, 0.12, 1.34)), (f1, (0.13, -0.04, 1.31)), (f1 + 18, (0.52, 0.10, 1.31))],
                             ([(1, NP), (18, "waist"), (f1 + 8, "hips")], [(1, "waist"), (f1 + 8, "hips")]), lambda f: ((0.1, 1.2 + 0.2 * S2(f, f1 + 14, f1 + 22), 1.2 + 0.6 * S2(f, f1 + 14, f1 + 22)), 0.9), 7)
    a, c = sq(6, 1), sq(6, 4)

    def fn(f):
        if f < f1:
            k = S2(f, 2, 13)
            p = lerp(a, c, k)
            z = 0.10 * math.sin(math.pi * k)
        else:
            k = S2(f, f1, f1 + 16)
            p = lerp(c, (0.50, 0.02, 0.0), k)
            z = 0.12 * math.sin(math.pi * k)
        return (p[0], p[1], p[2] + z)
    anim(P[(6, 1)], "location", fn, 1, None)
    cam([(1, (-0.5, -1.3, 1.80), (0.20, 1.1, 1.30)), (N, (-0.25, -0.95, 1.72), (0.22, 1.1, 1.36))], 30, "s")


@sc("t11")
def t11(N):
    """third time: everything flies"""
    f1 = fr("swept") - 3
    e, b, P, sq, T, O = napo(N, [(1, (0.34, 0.12, 1.34)), (f1 - 8, (0.46, 0.02, 1.27)), (f1 + 3, (-0.10, -0.10, 1.27)), (f1 + 7, (-0.46, 0.0, 1.30))],
                             ([(1, NP), (16, "waist"), (f1 + 4, "up")], [(1, "waist"), (f1 + 4, "up")]), lambda f: ((-0.3 * S2(f, f1, f1 + 8), 1.2, 1.2 + 0.2 * S2(f, f1, f1 + 8)), 0.9), 9)
    r = random.Random(4)
    for (i, j), o in P.items():
        a = sq(i, j)
        t0 = f1 + (0.32 - a[0]) * 9 - 2
        vx, vy, vz = -r.uniform(0.035, 0.085), -r.uniform(-0.01, 0.055), r.uniform(0.035, 0.075)
        sp = (r.uniform(-0.5, 0.5), r.uniform(-0.5, 0.5), r.uniform(-0.3, 0.3))

        def fn(f, a=a, t0=t0, v=(vx, vy, vz)):
            t = max(0, f - t0)
            z = a[2] + v[2] * t - 0.0042 * t * t
            return (a[0] + v[0] * t, a[1] + v[1] * t, max(-1.17, z))
        anim(o, "location", fn, 1, None)
        anim(o, "rotation_euler", lambda f, t0=t0, sp=sp: tuple(q * max(0, f - t0) for q in sp), 1, None)
    q = lambda f: S2(f, f1, f1 + 26)  # noqa: E731
    anim(b, "rotation_euler", lambda f: (0, 0, 0.35 * S2(f, f1, f1 + 8)), 1, None)
    cam([(1, (-1.0, -1.7, 1.75), (0.0, 1.1, 1.30)), (f1, (-0.9, -1.5, 1.68), (0.0, 1.1, 1.30)), (N, (-0.5, -2.0, 1.60), (0.05, 1.1, 1.35))], 28, "s")
    shake(f1 + 1, 9, 0.05)


def insider(name="Mst", **k):
    """the chess master, folded into the chest"""
    return guy(name, "worker", dict(nose=0.9, cheeks=0.2, smile=k.pop("smile", 0.7)), top=("long", (0.90, 0.87, 0.78)), pants=(0.36, 0.28, 0.20), hat=None, hair=(0.24, 0.14, 0.07), hair_style="fluffy", beard="moustache", fingers=0.4, scale=0.68, **k)


def ghostwood():
    """half see-through wood"""
    m = bpy.data.materials.new("DoorG")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o, mx, tr, df = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "BsdfDiffuse"))
    df.inputs[0].default_value = (0.42, 0.20, 0.07, 1)
    mx.inputs[0].default_value = 0.34
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(df.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    return m


@sc("t13")
def t13(N):
    """the chest cut open: he slides to and fro on his seat behind the doors that open"""
    hall(N, 0.30)
    a, b_ = fr("one") - 6, fr("slid") - 2
    e, _ = cabinet((0, 1.2, 0), 0, gears=False, front=False)
    board5(e, men=MID)
    turk_at(e, N)
    s = empty((0, 0, 0), "Slide")
    a = fr("one") - 2
    X = lambda f: -0.34 + 0.10 * math.sin(max(0, min(1, (f - 14) / 26)) * 2 * math.pi) + 0.70 * S2(f, a + 2, a + 16)  # noqa: E731
    P = insider()
    seated(P, N, (0, 1.26), 0, 0.33, 4, look=lambda f: ((0.5 * math.sin(f * 0.08), -2, 0.95), 0.9), hands=((-0.15, 1.00, 0.66), (0.15, 1.00, 0.66)), parent=s)
    anim(s, "location", lambda f: (X(f), 0, 0), 1, None)
    box((0.42, 0.34, 0.05), (0, 1.22, 0.45), M("SeatR", (0.72, 0.10, 0.12), 0.8), 0.02, parent=s)
    for y in (1.10, 1.32):
        box((W - 0.1, 0.02, 0.02), (0, y, 0.405), ST(), 0.003)
    lw = W / 2
    for sx, fn in ((-1, lambda f: 1 - S2(f, a, a + 14)), (1, lambda f: 1.0)):
        h = empty((sx * W / 2, 1.2 - D / 2, H0 + 0.04), "Dh")
        w = _mat("Waln", lambda: wood("Waln", (0.27, 0.14, 0.07), (0.46, 0.27, 0.14), 0.35, 0.35))
        gl = _mat("DoorG", ghostwood)
        hh = H1 - H0 - 0.10
        for b in (((lw - 0.012, 0.028, 0.06), (-sx * lw / 2, 0, 0.035)), ((lw - 0.012, 0.028, 0.06), (-sx * lw / 2, 0, hh - 0.025)), ((0.06, 0.028, hh), (-sx * 0.036, 0, hh / 2 + 0.005)), ((0.06, 0.028, hh), (-sx * (lw - 0.036), 0, hh / 2 + 0.005))):
            box(b[0], b[1], w, 0.004, parent=h)
        box((lw - 0.13, 0.008, hh - 0.12), (-sx * lw / 2, 0, hh / 2 + 0.005), gl, 0, parent=h)
        anim(h, "rotation_euler", lambda f, sx=sx, fn=fn: (0, 0, sx * math.radians(118) * (1 - fn(f))), 1, None)
    box((W + 0.02, 0.03, 0.13), (0, 1.2 - D / 2 - 0.02, H0 - 0.045), _mat("Waln", lambda: wood("Waln", (0.27, 0.14, 0.07), (0.46, 0.27, 0.14), 0.35, 0.35)), 0.005)
    c = candle5((0.0, 1.50, H0 + 0.04), 0.10, None, 10)
    light("SPOT", (0, -1.6, 1.3), 60, 0.3, (1.0, 0.86, 0.62), (0, 1.2, 0.72), 40, 0.7)
    cam([(1, (0.0, -2.3, 1.25), (0, 1.2, 0.95)), (N, (0.0, -1.95, 1.05), (0, 1.2, 0.86))], 29, "s")


@sc("t14")
def t14(N):
    """a guy in a box waves at us"""
    hall(N)
    f1 = fr("just") - 4
    dr = lambda f: 118 * ease(min(1, max(0, (f - f1) / 9)), "s")  # noqa: E731
    e, ds = cabinet((0, 1.2, 0), 0, gears=False, front=False)
    board5(e, men=MID)
    turk_at(e, N, look=lambda f: (lerp((0, -4, 1.7), (0.0, 0.7, 0.9), S2(f, f1 + 10, f1 + 20)), 0.9))
    lw = W / 2
    w = _mat("Waln", lambda: wood("Waln", (0.27, 0.14, 0.07), (0.46, 0.27, 0.14), 0.35, 0.35))
    for sx in (-1, 1):
        h = empty((sx * W / 2, 1.2 - D / 2, H0 + 0.04), "Dh")
        box((lw - 0.012, 0.028, H1 - H0 - 0.10), (-sx * lw / 2, 0, (H1 - H0 - 0.10) / 2 + 0.005), w, 0.006, parent=h)
        box((lw - 0.20, 0.012, H1 - H0 - 0.24), (-sx * lw / 2, -0.016, (H1 - H0 - 0.10) / 2 + 0.005), M("WalL", (0.56, 0.36, 0.19), 0.35, coat=0.4), 0.006, parent=h)
        sphere(0.018, (-sx * (lw - 0.05), -0.035, 0.36), G(), h, 16)
        anim(h, "rotation_euler", lambda f, sx=sx: (0, 0, sx * math.radians(dr(f))), 1, None)
    P = insider(smile=1.4)
    P.mocap("77_02", 1, 2, face=0)
    seated(P, N, (0, 1.26), 0, 0.33, 4, look=lambda f: ((0.0, -5, 1.2), 1.0), hands=((-0.30, 1.02, 0.92), (0.15, 1.00, 0.66)))
    box((0.42, 0.34, 0.05), (0, 1.22, 0.45), M("SeatR", (0.72, 0.10, 0.12), 0.8), 0.02)
    light("SPOT", (0, -1.6, 1.3), 90, 0.3, (1.0, 0.88, 0.66), (0, 1.2, 0.74), 40, 0.7)
    cam([(1, (0.0, -2.4, 1.55), (0, 1.3, 1.25)), (f1, (0.0, -2.2, 1.45), (0, 1.3, 1.18)), (N, (0.0, -1.0, 0.98), (0, 1.2, 0.80))], 29, "s")


@sc("h6")
def h6(N):
    """the machine plays, a crowd stares"""
    hall(N, 0.36)
    f1 = fr("chess") - 10
    e, b, P, sq, T = play(N, [(1, (0.34, 0.10, 1.32)), (f1, (0.10, 0.10, 1.31)), (f1 + 16, (0.10, -0.05, 1.31)), (f1 + 30, (0.34, 0.12, 1.32))])
    carry(P[(5, 6)], sq, sq(5, 6), sq(5, 3), f1, f1 + 16)
    Cs = [stander(p, 0, start=2 + k, R=("chin", "waist", "head", "chest")[k], L="waist") for k, p in enumerate(courtiers(4))]
    crowd5(Cs, [(-2.0, 2.6, 30), (-1.3, 3.2, 14), (1.4, 3.1, -12), (2.1, 2.5, -30), (-2.8, 3.4, 30), (2.9, 3.4, -30), (0.7, 3.8, -6), (-0.6, 3.9, 6)], 2)
    cam([(1, (0.7, -1.9, 1.35), (0, 1.5, 1.45)), (N, (-0.25, -0.75, 1.85), (0.02, 1.4, 1.45))], 28, "s")


@sc("h7")
def h7(N):
    """the door flies open: a man in the box"""
    t14(N)


SCENES = SC
