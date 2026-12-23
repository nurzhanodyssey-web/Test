"""more things of video 4: ships, sea, bear, hospital, tickets, tv camera, train, satellite, earth, ladder items."""
from pr4 import *  # noqa: F401,F403
from pr4 import _mat, _n2


# ------------------------------------------------------------------ sea and ships (liner: 27 units long = 1 : 10)
def sea(col=(0.05, 0.20, 0.30), deep=(0.02, 0.09, 0.16), size=600, scale=0.35, bump=0.9, rough=0.12, loc=(0, 0, 0), name="Sea4"):
    m = water(name, col, deep, rough, bump, scale, 0.012)
    bp = next(n for n in m.node_tree.nodes if n.type == "BUMP")
    bp.inputs["Distance"].default_value = 0.35
    return card(size, size, m, loc, (0, 0, 0))


def hullshape(L_, B, D, sheer=0.10, n=26, fore=0.16, aft=0.13):
    """rings from bow (-y) to stern: [(half breadth fn)]; z = 0 is the water line, D = freeboard, draught 0.45 D"""
    out = []
    for i in range(n + 1):
        t = i / n
        y = -L_ / 2 + L_ * t
        if t < fore:
            w = (t / fore) ** 0.62
        elif t > 1 - aft:
            w = max(0.0, 1 - ((t - 1 + aft) / aft) ** 2.4) ** 0.6 * 0.97 + 0.03
        else:
            w = 1.0
        sh = sheer * D * (2 * t - 1) ** 2 * (1.5 if t < 0.5 else 1.0)
        out.append((y, max(0.012, w) * B / 2, D + sh))
    return out


def liner(loc=(0, 0, 0), rz=0, s=1.0, parent=None, kind="olympic", name="", lights=0.0, smoke=False, boats=True, hole=False):
    """four-funnel liner, bow towards -y"""
    r = root(loc, rz, s, parent, "Liner")
    hosp = kind == "britannic"
    hullc = M("HullW", (0.93, 0.93, 0.92), 0.45, 0.4) if hosp else M("HullB", (0.035, 0.035, 0.04), 0.4, 0.45, coat=0.3)
    red = M("HullR", (0.42, 0.07, 0.05), 0.55)
    wh = M("SupW", (0.94, 0.93, 0.90), 0.5, 0.35)
    L_, B, D = 27.0, 2.8, 1.35
    P = hullshape(L_, B, D)

    def rings(z0f, z1f, k0, k1):
        R_ = []
        for y, w, top in P:
            a, b = z0f(top), z1f(top)
            R_.append([(-w * k1, y, b), (-w * k0, y, a), (w * k0, y, a), (w * k1, y, b)])
        return R_
    loft(rings(lambda t: 0.0, lambda t: t, 0.93, 1.0), hullc, parent=r, name="Hull")
    loft(rings(lambda t: -0.6, lambda t: 0.0, 0.55, 0.935), red, parent=r, name="HullLow")
    V, F = [], []
    for sx in (-1, 1):                                                      # white strake along the top edge
        i0 = len(V)
        for y, w, top in P:
            V += [(sx * (w * 1.004 + 0.004), y, top - 0.16), (sx * (w * 1.004 + 0.004), y, top + 0.015)]
        for i in range(len(P) - 1):
            a = i0 + 2 * i
            F.append((a, a + 2, a + 3, a + 1))
    mesh("Strake", V, F, wh, parent=r)
    if hosp:
        V, F = [], []
        for sx in (-1, 1):
            i0 = len(V)
            for y, w, top in P:
                V += [(sx * (w * 0.985 + 0.012), y, top * 0.60), (sx * (w * 0.985 + 0.016), y, top * 0.72)]
            for i in range(len(P) - 1):
                a = i0 + 2 * i
                F.append((a, a + 2, a + 3, a + 1))
        mesh("Green", V, F, M("GreenS", (0.05, 0.42, 0.20), 0.5), parent=r)
        rd = M("RedX", (0.80, 0.06, 0.07), 0.5)
        for sx in (-1, 1):
            for y in (-7.4, 0.4, 7.6):
                for w_, h_ in ((0.24, 0.80), (0.80, 0.24)):
                    box((0.03, w_, h_), (sx * 1.415, y, 0.80), rd, 0.0, parent=r)
    # deck and superstructure
    deck = M("Deck4", (0.62, 0.47, 0.32), 0.7)
    mesh("DeckF", [(sx * w * 0.985, y, top - 0.02) for y, w, top in P for sx in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], deck, parent=r)
    z = D
    win = EM("WinLit", (1.0, 0.80, 0.45), 3.2 * lights) if lights else M("WinDk", (0.10, 0.12, 0.15), 0.2, 0.5)
    for k, (y0, y1, w, h) in enumerate(((-7.6, 8.4, 2.45, 0.34), (-7.0, 7.8, 2.35, 0.32), (-6.6, 6.9, 2.15, 0.30))):
        box((w, y1 - y0, h), (0, (y0 + y1) / 2, z + h / 2), wh, 0.02, parent=r)
        box((w + 0.16, y1 - y0 + 0.2, 0.03), (0, (y0 + y1) / 2, z + h), deck, 0.0, parent=r)
        n = int((y1 - y0) / 0.24)
        V, F = [], []
        for sx in (-1, 1):
            for i in range(n):
                y = y0 + 0.12 + 0.24 * i
                a = len(V)
                xx = sx * (w / 2 + 0.006)
                V += [(xx, y - 0.055, z + 0.10), (xx, y + 0.055, z + 0.10), (xx, y + 0.055, z + 0.24), (xx, y - 0.055, z + 0.24)]
                F.append((a, a + 1, a + 2, a + 3))
        mesh("Wins", V, F, win, parent=r, smooth=False)
        z += h
    V, F = [], []                                                           # portholes
    for sx in (-1, 1):
        for row, zz in enumerate((0.42, 0.72, 1.0)):
            for i in range(70):
                y = -11.6 + 0.335 * i
                w = float(np.interp(y, [p[0] for p in P], [p[1] for p in P]))
                a = len(V)
                xx = sx * (w * (0.93 + 0.07 * zz / D) + 0.010)
                for q in range(6):
                    V.append((xx, y + 0.045 * math.cos(q * math.pi / 3), zz + 0.045 * math.sin(q * math.pi / 3)))
                F.append(tuple(range(a, a + 6)))
    mesh("Ports", V, F, win if lights else M("PortB", (0.62, 0.55, 0.38) if not hosp else (0.15, 0.17, 0.2), 0.3), parent=r, smooth=False)
    box((2.5, 0.7, 0.36), (0, -6.6, z + 0.14), wh, 0.03, parent=r)          # bridge
    box((2.3, 0.05, 0.14), (0, -6.97, z + 0.18), win, 0.0, parent=r)
    fc = M("Funnel", (0.80, 0.56, 0.27), 0.45, 0.4, coat=0.2)
    bk = M("FunB", (0.03, 0.03, 0.035), 0.5)
    for k, y in enumerate((-4.7, -1.5, 1.7, 4.9)):
        e = empty((0, y, z - 0.05), "Funnel", r)
        e.rotation_euler.x = math.radians(-9)
        cyl(0.36, 1.75, (0, 0, 0.87), fc, parent=e, n=40)
        cyl(0.365, 0.42, (0, 0, 1.92), bk, parent=e, n=40)
        e.scale = (0.80, 1.12, 1)
        for sx in (-1, 1):
            tube([(sx * 0.3, 0, 1.7), (sx * 1.35, 0.4, 0.0)], 0.008, bk, e, 5)
        if smoke and k < 3:
            S.setdefault("funnels", []).append((r, (0, y + 0.35, z + 2.2)))
    ms = M("Mast", (0.50, 0.35, 0.20), 0.6)
    for y, h in ((-9.4, 5.0), (9.6, 4.6)):
        tube([(0, y, D), (0, y + 0.45, D + h)], 0.045, ms, r, 8, rs=[0.045, 0.022])
    tube([(0, -8.98, D + 4.9), (0, 0, D + 4.2), (0, 10.0, D + 4.5)], 0.007, bk, r, 4)
    tube([(0, -13.2, D + 0.35), (0, -8.98, D + 4.9)], 0.007, bk, r, 4)
    if boats:
        bm = M("BoatW", (0.90, 0.88, 0.84), 0.5)
        for sx in (-1, 1):
            for y in (-5.6, -4.8, -4.0, -3.2, 3.6, 4.4, 5.2, 6.0):
                sphere(0.30, (sx * 1.18, y, z + 0.16), bm, r, 14, 0.38, 1.05, 0.42)
    if name:
        for sx in (-1, 1):
            y = -11.6
            w = float(np.interp(y, [p[0] for p in P], [p[1] for p in P]))
            w2 = float(np.interp(y + 1.2, [p[0] for p in P], [p[1] for p in P]))
            a = math.degrees(math.atan2(w2 - w, 1.2))
            t = text(name, (sx * ((w + w2) / 2 + 0.075), y + 0.55, D - 0.20 if hosp else D - 0.50), 0.42, M("NameG", (0.90, 0.70, 0.28), 0.3, 0.5, metal=0.6) if not hosp else bk, (90, 0, (90 - a) if sx > 0 else (-90 + a)), parent=r, ext=0.012)
    if hole:
        rnd = random.Random(3)
        V = [(1.43, 8.3 + 0.75 * math.cos(a) * rnd.uniform(0.7, 1.2), 0.55 + 0.62 * math.sin(a) * rnd.uniform(0.7, 1.2)) for a in np.linspace(0, 6.283, 15, endpoint=False)]
        mesh("Hole", V, [tuple(range(15))], M("HoleB", (0.0, 0.0, 0.0), 1.0, 0.0), parent=r, smooth=False)
    return r


def funnel_smoke(col=(0.35, 0.34, 0.34), size=0.55, vel=(0, 1.4, 0.9), rate=0.35, life=60, alpha=0.6, s=1.0, move=None):
    """smoke from the funnels of all liners built with smoke=True"""
    bpy.context.view_layer.update()
    for q, (r, p) in enumerate(S.get("funnels", [])):
        w = r.matrix_world @ Vector(p)
        plume(tuple(w), tuple(v * s for v in vel), rate, size * s, life, -40, None, col, 2.4, 11 + q, 0.12 * s, alpha, src=(lambda b, r=r, p=p: move(b, r, p)) if move else None)


def wake(parent, L_=27.0, B=2.8, n=26, seed=1, s=1.0):
    """white foam along the hull and behind"""
    rnd = random.Random(seed)
    for sx in (-1, 1):
        for k in range(n):
            t = k / n
            o = sprite(f"puff{rnd.randint(0, 3)}.png", 1.5, 0.9, (0, 0, 0), (0.95, 0.97, 1.0), 0.5 * (1 - 0.4 * t), parent, "Foam", rnd.uniform(0, 360))
            S["sprites"].remove(o)
            o.rotation_euler = (0, 0, rnd.uniform(0, 6.28))
            o.location = (sx * (0.35 + 1.5 * t ** 0.6 + 0.6 * t), -L_ / 2 + 0.4 + (L_ + 3) * t, 0.03 + 0.001 * k)


def cruiser(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    """grey warship of 1890, ram bow towards -y"""
    r = root(loc, rz, s, parent, "Cruiser")
    g, dk = M("GreyS", (0.48, 0.50, 0.53), 0.5, 0.4), M("GreyD", (0.20, 0.21, 0.23), 0.5)
    P = hullshape(12.0, 1.9, 0.95, 0.12, 22, 0.22, 0.2)
    loft([[(-w, y, t), (-w * 0.95, y, 0), (-w * 0.5, y, -0.4), (w * 0.5, y, -0.4), (w * 0.95, y, 0), (w, y, t)] for y, w, t in P], g, parent=r, name="Hull")
    mesh("DeckC", [(sx * w * 0.97, y, t - 0.02) for y, w, t in P for sx in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], M("Deck4", (0.62, 0.47, 0.32), 0.7), parent=r)
    box((1.1, 4.6, 0.42), (0, 0.2, 1.12), g, 0.03, parent=r)
    box((1.2, 0.8, 0.55), (0, -2.0, 1.45), g, 0.03, parent=r)
    for y in (-0.7, 1.0):
        cyl(0.27, 1.5, (0, y, 2.0), M("FunC", (0.80, 0.70, 0.45), 0.5), parent=r, n=30)
        cyl(0.275, 0.25, (0, y, 2.72), dk, parent=r, n=30)
    for y in (-3.7, 3.7):
        cyl(0.42, 0.34, (0, y, 1.15), g, parent=r, n=28, bevel=0.04)
        d = -1 if y < 0 else 1
        tube([(0, y + d * 0.3, 1.2), (0, y + d * 1.5, 1.28)], 0.075, dk, r, 12)
    for y, h in ((-1.6, 3.6), (2.6, 3.2)):
        tube([(0, y, 1.3), (0, y + 0.1, 1.3 + h)], 0.04, dk, r, 8, rs=[0.04, 0.02])
    for sx in (-1, 1):
        for y in (-1.6, -0.2, 1.2, 2.4):
            tube([(sx * 0.7, y, 1.05), (sx * 1.15, y - 0.1, 1.08)], 0.045, dk, r, 8)
    return r


def iceberg(loc=(0, 0, 0), s=1.0, seed=1, parent=None, col=((0.62, 0.78, 0.88), (0.93, 0.97, 1.0))):
    from human import noise3
    n, k = 60, 26
    V, F = [], []
    pk = [(0.0, 0.0, 1.0), (0.42, 0.12, 0.62), (-0.40, -0.05, 0.48)]
    for i in range(k + 1):
        for j in range(n):
            a, q = 2 * math.pi * j / n, 1 - i / k
            V.append((q * math.cos(a), 0.72 * q * math.sin(a), 0))
    V = np.array(V)
    h = np.zeros(len(V))
    for px, py, ph in pk:
        d = np.sqrt((V[:, 0] - px) ** 2 + ((V[:, 1] - py) / 0.72) ** 2)
        h = np.maximum(h, ph * np.clip(1 - (d / 0.72) ** 1.15, 0, 1))
    r = np.sqrt(V[:, 0] ** 2 + (V[:, 1] / 0.72) ** 2)
    N_ = _n2(V[:, 0] * 5 + 9, V[:, 1] * 5 + 9, seed)
    N2 = _n2(V[:, 0] * 14 + 3, V[:, 1] * 14 + 7, seed + 3)
    h = h * (0.72 + 0.56 * N_) + 0.10 * N2 * np.clip((1 - r) * 4, 0, 1) + 0.20 * np.clip((1 - r) * 5, 0, 1) - 0.25 * (r > 0.985)
    V[:, 0] *= 1 + 0.18 * (N2 - 0.5)
    V[:, 1] *= 1 + 0.18 * (N_ - 0.5)
    V[:, 2] = h
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    m = _mat("Ice4", lambda: noise_mat("Ice4", col[0], col[1], 2.5, 0.35, 0.6, 0.5, 9, dist=0.03, coat=0.3))
    o = mesh("Berg", V * s, F, m, loc, smooth=False, parent=parent)
    return o


def rowboat(loc=(0, 0, 0), rz=0, s=1.0, parent=None, num="16", col=(0.90, 0.88, 0.84)):
    """ship's lifeboat, 9 m long, bow towards -y"""
    r = root(loc, rz, s, parent, "Rowboat")
    m, w = M("BoatW", col, 0.55, 0.3), wood("BoatWd", (0.38, 0.22, 0.12), (0.55, 0.35, 0.20))
    rings, inn = [], []
    for i in range(23):
        t = i / 22
        y = -4.4 + 8.8 * t
        q = max(0.02, 1 - abs(2 * t - 1) ** 2.6) ** 0.62
        zt, zb = 0.95 + 0.32 * (2 * t - 1) ** 2, 0.02 + 0.22 * abs(2 * t - 1) ** 5
        A = []
        for k in range(9):
            a = math.pi * k / 8
            A.append((-1.28 * q * math.cos(a) * (1.0 if 0 < k < 8 else 1.02), y, zt - (zt - zb) * math.sin(a) ** 0.75))
        rings.append(A)
        inn.append([(x * 0.93, y_ * 0.985, z + (0.06 if 0 < k < 8 else 0)) for k, (x, y_, z) in enumerate(A)])
    loft(rings, m, parent=r, cap=False, closed=False, name="BoatO")
    loft(inn, w, parent=r, cap=False, closed=False, name="BoatI")
    for sx in (0, 8):
        tube([rings[i][sx] for i in range(23)], 0.05, w, r, 8)
    for y in (-2.9, -1.5, 0.0, 1.5, 2.9):
        q = max(0.02, 1 - abs(y / 4.4) ** 2.6) ** 0.62
        box((2.46 * q, 0.30, 0.05), (0, y, 0.68), w, 0.01, parent=r)
    if num:
        for sx in (-1, 1):
            text(num, (sx * 1.02, -3.30, 0.72), 0.36, M("Blk", (0.03, 0.03, 0.035), 0.6), (84, 0, sx * 90 - sx * 28), parent=r)
    return r


def propeller(loc=(0, 0, 0), r_=3.0, parent=None):
    """three-bladed bronze propeller, axis along y"""
    e = empty(loc, "Prop", parent)
    m = _mat("Bronze4", lambda: noise_mat("Bronze4", (0.42, 0.28, 0.12), (0.70, 0.50, 0.24), 3, 0.32, 0.5, 0.1, 30, metal=0.9, dist=0.004))
    lathe([(0.02, -0.75), (0.30, -0.62), (0.48, -0.2), (0.50, 0.5)], (0, 0, 0), m, (-90, 0, 0), e, 32)
    for k in range(3):
        a0 = 2 * math.pi * k / 3
        V, F = [], []
        nu, nv = 8, 9
        for i in range(nv + 1):
            t = i / nv
            q = 0.40 + (r_ - 0.40) * t
            w = r_ * 0.30 * math.sin(math.pi * min(1, 0.18 + 0.82 * t)) ** 0.7 + 0.02
            pit = math.radians(58 - 34 * t)
            for j in range(nu + 1):
                u = 2 * j / nu - 1
                x, y = u * w * math.cos(pit), u * w * math.sin(pit)
                V.append((q * math.sin(a0) + x * math.cos(a0), y, q * math.cos(a0) - x * math.sin(a0)))
        for i in range(nv):
            for j in range(nu):
                b = i * (nu + 1) + j
                F.append((b, b + 1, b + nu + 2, b + nu + 1))
        mesh("Blade", V, F, m, parent=e, sub=1, solid=0.09)
    return e


# ------------------------------------------------------------------ animals
def bear(loc=(0, 0, 0), rz=0, s=1.0, parent=None, pose="stand", arms=0.0):
    """brown bear: balls melted together, faces -y; stand = on its hind legs (2.3 m)"""
    r = root(loc, rz, s, parent, "Bear")
    B = []
    if pose == "stand":
        B += [((0, 0.05, 0.78), (0.50, 0.44, 0.52)), ((0, 0.02, 1.18), (0.47, 0.40, 0.48)), ((0, -0.02, 1.52), (0.41, 0.34, 0.34)), ((0, -0.06, 1.78), (0.27, 0.25, 0.24))]
        hd = (0, -0.12, 2.04)
        for sx in (-1, 1):
            B += [((sx * 0.27, 0.02, 0.42), (0.23, 0.25, 0.36)), ((sx * 0.28, 0.0, 0.14), (0.17, 0.20, 0.17)), ((sx * 0.29, -0.16, 0.08), (0.16, 0.22, 0.09))]
            a = arms
            B += [((sx * 0.40, -0.10, 1.50), (0.20, 0.20, 0.24)), ((sx * (0.50 + 0.12 * a), -0.26, 1.32 + 0.42 * a), (0.15, 0.17, 0.22)), ((sx * (0.50 + 0.18 * a), -0.42, 1.18 + 0.80 * a), (0.13, 0.15, 0.17)), ((sx * (0.49 + 0.20 * a), -0.52, 1.06 + 1.08 * a), (0.14, 0.13, 0.12))]
    else:
        B += [((0, 0.35, 0.86), (0.44, 0.55, 0.44)), ((0, -0.25, 0.92), (0.42, 0.52, 0.44)), ((0, -0.62, 1.08), (0.36, 0.34, 0.36)), ((0, -0.88, 1.10), (0.26, 0.26, 0.26))]
        hd = (0, -1.12, 1.16)
        for sx in (-1, 1):
            for y in (-0.52, 0.62):
                B += [((sx * 0.25, y, 0.60), (0.20, 0.22, 0.30)), ((sx * 0.26, y - 0.02, 0.28), (0.14, 0.16, 0.24)), ((sx * 0.26, y - 0.10, 0.08), (0.15, 0.20, 0.09))]
    hx, hy, hz = hd
    B += [(hd, (0.235, 0.235, 0.215)), ((0, hy - 0.20, hz - 0.065), (0.115, 0.18, 0.095))]
    for sx in (-1, 1):
        B += [((sx * 0.175, hy + 0.03, hz + 0.185), (0.075, 0.045, 0.075)), ((sx * 0.13, hy - 0.05, hz - 0.05), (0.12, 0.13, 0.11))]
    V, F = [], []
    for c, q in B:
        me = bpy.data.meshes.new("t")
        import bmesh
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
        b = len(V)
        bm.verts.ensure_lookup_table()
        V += [(c[0] + v.co.x * q[0], c[1] + v.co.y * q[1], c[2] + v.co.z * q[2]) for v in bm.verts]
        F += [tuple(b + v.index for v in f.verts) for f in bm.faces]
        bm.free()
        bpy.data.meshes.remove(me)
    fur = _mat("Fur", lambda: noise_mat("Fur", (0.17, 0.10, 0.06), (0.36, 0.22, 0.12), 16, 0.95, 0.12, 1.0, 38, dist=0.03))
    o = mesh("BearB", V, F, fur, parent=r)
    rm = o.modifiers.new("Rem", "REMESH")
    rm.mode, rm.voxel_size, rm.use_smooth_shade = "VOXEL", 0.028, True
    sm = o.modifiers.new("Sm", "SMOOTH")
    sm.factor, sm.iterations = 0.5, 9
    tx = bpy.data.textures.new("FurT", "CLOUDS")
    tx.noise_scale, tx.noise_depth = 0.05, 2
    dp = o.modifiers.new("Dp", "DISPLACE")
    dp.texture, dp.strength, dp.mid_level = tx, 0.035, 0.5
    lt, bk = M("Muz", (0.55, 0.40, 0.26), 0.8), M("NoseB", (0.02, 0.02, 0.022), 0.18, 0.5, coat=0.6)
    sphere(0.105, (0, hy - 0.235, hz - 0.075), lt, r, 24, 0.92, 1.15, 0.78)
    sphere(0.043, (0, hy - 0.355, hz - 0.035), bk, r, 18, 1.25, 0.8, 0.85)
    tube([(0, hy - 0.352, hz - 0.07), (0, hy - 0.345, hz - 0.115)], 0.006, bk, r, 6)
    tube([(-0.05, hy - 0.315, hz - 0.135), (0, hy - 0.342, hz - 0.118), (0.05, hy - 0.315, hz - 0.135)], 0.006, bk, r, 6)
    for sx in (-1, 1):
        sphere(0.027, (sx * 0.088, hy - 0.205, hz + 0.055), bk, r, 16)
        sphere(0.008, (sx * 0.080, hy - 0.231, hz + 0.066), EM("EyeG", (1, 1, 1), 1.0), r, 10)
        sphere(0.042, (sx * 0.175, hy - 0.005, hz + 0.185), M("EarI", (0.40, 0.26, 0.18), 0.9), r, 14, 0.9, 0.5, 0.9)
    return r


# ------------------------------------------------------------------ hospital
def hospital(w=7, d=5, parent=None, wall=(0.80, 0.88, 0.86)):
    """light ward, back wall at y = d/2"""
    r = root((0, 0, 0), 0, 1, parent, "Ward")
    wl, wn = M("WardW", wall, 0.8), M("WardN", (0.36, 0.58, 0.56), 0.6)
    box((w, 0.1, 3.0), (0, d / 2, 1.5), wl, 0, parent=r)
    box((w, 0.12, 0.10), (0, d / 2 - 0.02, 1.05), wn, 0, parent=r)
    box((0.1, d, 3.0), (-w / 2, 0, 1.5), wl, 0, parent=r)
    box((w + 6, d + 8, 0.1), (0, -3, -0.05), M("WardF", (0.72, 0.78, 0.76), 0.25, 0.4, coat=0.4), 0, parent=r)
    fm = M("WinF", (0.95, 0.95, 0.94), 0.5)
    box((1.7, 0.14, 1.5), (1.7, d / 2 - 0.01, 1.85), fm, 0.02, parent=r)
    for sx in (-0.4, 0.4):
        box((0.72, 0.16, 1.32), (1.7 + sx, d / 2 - 0.012, 1.85), EM("Sky4", (0.80, 0.90, 1.0), 1.6), 0, parent=r)
    return r


def bed(loc=(0, 0, 0), rz=0, parent=None, up=0, blanket=(0.45, 0.66, 0.80), upto=0.18, body=0.22):
    """hospital bed, head end at +y; up = backrest angle"""
    r = root(loc, rz, 1, parent, "Bed")
    st, wh = ST(0.3), M("Sheet", (0.95, 0.96, 0.97), 0.9)
    box((0.95, 2.05, 0.06), (0, 0, 0.50), st, 0.02, parent=r)
    box((0.92, 1.22, 0.16), (0, -0.40, 0.61), wh, 0.06, parent=r, seg=4)
    b = empty((0, 0.20, 0.55), "Rest", r)
    b.rotation_euler.x = math.radians(up)
    box((0.92, 0.84, 0.16), (0, 0.42, 0.06), wh, 0.06, parent=b, seg=4)
    box((0.60, 0.36, 0.13), (0, 0.60, 0.17), wh, 0.06, parent=b, seg=5)
    if blanket:
        V, F = [], []
        n, k = 22, 26
        for i in range(k + 1):
            for j in range(n + 1):
                x, y = -0.56 + 1.12 * j / n, -1.02 + (1.02 + upto) * i / k
                hump = body * (1 + 0.5 * max(0, y) / 0.5) * math.exp(-(x / 0.24) ** 2) * (1 if y > -0.9 else 0.8)
                z = 0.70 + max(0, y - 0.20) * math.tan(math.radians(up)) * 0.75 + hump + 0.012 * math.sin(x * 21 + y * 9) + 0.01 * math.sin(y * 17)
                if abs(x) > 0.46:
                    z -= (abs(x) - 0.46) * 3.2
                V.append((x, y, z))
        for i in range(k):
            for j in range(n):
                F.append((i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j))
        mesh("Blanket", V, F, cloth_mat("Blk4", blanket, folds=0.4), parent=r, sub=1, solid=0.02)
    for y in (-1.05, 1.05):
        for sx in (-1, 1):
            cyl(0.022, 0.62, (sx * 0.44, y, 0.72), st, parent=r, n=12)
            cyl(0.05, 0.03, (sx * 0.42, y * 0.92, 0.05), M("Dark", (0.06, 0.06, 0.07), 0.6), (0, 90, 0), r, 18)
            cyl(0.018, 0.44, (sx * 0.42, y * 0.92, 0.28), st, parent=r, n=10)
        box((0.88, 0.03, 0.30), (0, y, 0.86), M("BedP", (0.85, 0.82, 0.72), 0.4), 0.02, parent=r)
    return r


def ecg(loc=(0, 0, 0), rz=0, parent=None, beats=None, s=1.0):
    """monitor on a stand; beats(f) -> 1 while the heart works"""
    r = root(loc, rz, s, parent, "Ecg")
    box((0.50, 0.30, 0.40), (0, 0, 1.38), M("EcgB", (0.84, 0.85, 0.83), 0.4), 0.03, parent=r)
    box((0.40, 0.02, 0.28), (0, -0.152, 1.40), M("EcgS", (0.01, 0.03, 0.025), 0.15, 0.5, coat=1), 0.006, parent=r)
    cyl(0.02, 1.2, (0, 0.02, 0.6), ST(), parent=r, n=12)
    for a in range(5):
        tube([(0, 0.02, 0.10), (0.26 * math.cos(a * 1.257), 0.02 + 0.26 * math.sin(a * 1.257), 0.04)], 0.016, ST(), r, 8)
    g = EM("EcgG", (0.15, 1.0, 0.40), 5)
    x = np.linspace(-0.185, 0.185, 90)

    def pulse(u):
        u = u % 1.0
        return 0.09 * math.exp(-((u - 0.45) / 0.022) ** 2) - 0.035 * math.exp(-((u - 0.50) / 0.02) ** 2) + 0.018 * math.exp(-((u - 0.70) / 0.05) ** 2)
    L1 = tube([(a, -0.166, 1.39 + pulse((a + 0.185) / 0.185)) for a in x], 0.0035, g, r, 5)
    L2 = tube([(-0.185, -0.166, 1.39), (0.185, -0.166, 1.39)], 0.0035, g, r, 5)
    return r, L1, L2


# ------------------------------------------------------------------ paper, luck and television
def pic(w, h, name, loc=(0, 0, 0), rot=(90, 0, 0), parent=None, bend=0.0, thick=0.0, rough=0.5):
    """a card with a picture from assets/tex4"""
    m = _mat("P4" + name, lambda: img_mat("P4" + name, os.path.join(R, "assets", "tex4", name), rough))
    o = card(w, h, m, loc, rot, parent, "Pic", bend, 12 if bend else 1)
    if thick:
        q = o.modifiers.new("So", "SOLIDIFY")
        q.thickness = thick
    return o


def tickets(loc, n=30, rz=0, parent=None, seed=1, name="ticket.png", w=0.16, h=0.32):
    """pile of lottery tickets"""
    r = root(loc, rz, 1, parent, "Tk")
    rnd = random.Random(seed)
    m = _mat("P4" + name, lambda: img_mat("P4" + name, os.path.join(R, "assets", "tex4", name), 0.5))
    V, F, uv = [], [], []
    for k in range(n):
        a = rnd.uniform(-0.12, 0.12)
        x, y, z = rnd.uniform(-0.008, 0.008), rnd.uniform(-0.008, 0.008), 0.0025 * k
        c, s_ = math.cos(a), math.sin(a)
        i = len(V)
        for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            px, py = u * w / 2, v * h / 2
            V.append((x + c * px - s_ * py, y + s_ * px + c * py, z))
        F.append((i, i + 1, i + 2, i + 3))
        uv += [(0, 0), (1, 0), (1, 1), (0, 1)]
    o = mesh("Tickets", V, F, m, parent=r, smooth=False, uv=uv)
    if n > 6:
        box((w * 0.985, h * 0.985, 0.0025 * n), (0, 0, 0.00125 * n - 0.002), M("TkS", (0.93, 0.91, 0.84), 0.8), 0, parent=r)
    return r


def tvcam(loc=(0, 0, 0), rz=0, parent=None, h=1.45):
    """nineties television camera on a tripod, lens towards -y"""
    r = root(loc, rz, 1, parent, "TvCam")
    d, g = M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), M("CamG", (0.26, 0.27, 0.30), 0.4)
    box((0.17, 0.48, 0.24), (0, 0, h + 0.16), d, 0.02, parent=r)
    box((0.13, 0.20, 0.13), (0.0, 0.30, h + 0.13), g, 0.02, parent=r)
    cyl(0.075, 0.26, (0, -0.36, h + 0.17), d, (90, 0, 0), r, 32)
    cyl(0.095, 0.10, (0, -0.52, h + 0.17), g, (90, 0, 0), r, 32)
    cyl(0.074, 0.02, (0, -0.572, h + 0.17), M("LensG", (0.05, 0.08, 0.16), 0.04, 0.8, coat=1), (90, 0, 0), r, 32)
    box((0.10, 0.16, 0.08), (-0.16, -0.04, h + 0.28), d, 0.015, parent=r)
    tube([(0.0, -0.18, h + 0.29), (0.0, -0.16, h + 0.40), (0.0, 0.14, h + 0.40), (0, 0.16, h + 0.29)], 0.014, d, r, 8)
    sphere(0.018, (0.05, -0.245, h + 0.27), EM("RecL", (1, 0.05, 0.04), 9), r, 12)
    cyl(0.05, 0.10, (0, 0, h), g, parent=r, n=20)
    for a in (90, 210, 330):
        x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        tube([(0.04 * x, 0.04 * y, h - 0.02), (0.55 * x, 0.55 * y, 0.02)], 0.020, d, r, 10)
    tube([(0, 0.2, h + 0.05), (-0.05, 0.62, h - 0.12)], 0.012, d, r, 8)
    return r


def giftbow(loc=(0, 0, 0), s=1.0, parent=None, col=(0.85, 0.05, 0.08)):
    e = empty(loc, "Bow", parent)
    e.scale = (s,) * 3
    m = M("Satin", col, 0.3, 0.5, coat=0.4)
    for sx in (-1, 1):
        for a, k in ((0, 1.0), (32, 0.86), (-30, 0.86)):
            P = []
            for t in np.linspace(0, 1, 15):
                u = 2 * math.pi * t
                P.append((sx * 0.36 * k * math.sin(u / 2) ** 1.2, 0.0, 0.15 * k * math.sin(u)))
            q = empty((0, 0, 0.06), "L", e)
            q.rotation_euler = (0, math.radians(sx * a), 0)
            V, F = [], []
            for p in P:
                V += [(p[0], -0.10, p[2]), (p[0], 0.10, p[2])]
            for i in range(len(P) - 1):
                F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
            mesh("Loop", V, F, m, parent=q, solid=0.012, sub=1)
    sphere(0.085, (0, 0, 0.06), m, e, 20)
    return e


def giftcar(loc=(0, 0, 0), rz=0, s=1.0, col=(0.05, 0.28, 0.70), parent=None):
    r = car(loc, rz, s, col, False, False, parent)
    st = M("Satin", (0.85, 0.05, 0.08), 0.3, 0.5, coat=0.4)
    tube([(0.93, 0.25, 0.30), (0.95, 0.25, 0.90), (0.68, 0.25, 1.40), (0, 0.25, 1.46), (-0.68, 0.25, 1.40), (-0.95, 0.25, 0.90), (-0.93, 0.25, 0.30)], 0.045, st, r, 8)
    tube([(0, -2.25, 0.60), (0, -1.75, 0.86), (0, -0.98, 0.99), (0, -0.25, 1.40), (0, 0.9, 1.42), (0, 1.62, 1.0), (0, 2.2, 0.92)], 0.040, st, r, 8)
    giftbow((0, 0.2, 1.48), 1.7, r)
    return r


def confetti(loc, f0, n=140, seed=1, up=5.5, r=1.6, life=80):
    """paper bits thrown into the air: 7 groups that move together"""
    rnd = random.Random(seed)
    cols = [(0.95, 0.20, 0.22), (0.98, 0.78, 0.12), (0.18, 0.55, 0.95), (0.25, 0.78, 0.35), (0.95, 0.45, 0.75), (1, 1, 1)]
    for k in range(n):
        m = EM(f"Cf{k % 6}", cols[k % 6], 0.85)
        o = card(0.055, 0.035, m, loc, (0, 0, 0), None, "Conf")
        o.visible_shadow = False
        a, q = rnd.uniform(0, 6.283), rnd.uniform(0.2, 1.0) * r
        vz, sp, ph = up * rnd.uniform(0.55, 1.0), rnd.uniform(3, 9), rnd.uniform(0, 6)

        def pos(f, a=a, q=q, vz=vz, ph=ph):
            t = max(0.0, (f - f0) / 24)
            z = loc[2] + vz * t - 4.2 * t * t if t < vz / 8.4 else loc[2] + vz * vz / 16.8 - 0.95 * (t - vz / 8.4)
            return loc[0] + math.cos(a) * q * (1 - math.exp(-2.6 * t)) * 1.5 + 0.10 * math.sin(3 * t + ph), loc[1] + math.sin(a) * q * (1 - math.exp(-2.6 * t)) * 1.2, max(0.012, z)
        e = min(S["N"] + 2, f0 + life + 40)
        anim(o, "location", pos, max(1, f0), e, 2)
        anim(o, "rotation_euler", lambda f, sp=sp, ph=ph: (sp * f / 24 + ph, 0.7 * sp * f / 24, ph), max(1, f0), e, 2)
        show(o, f0)


def blackboard(loc=(0, 0, 0), rz=0, w=3.2, h=1.5, img=None, parent=None):
    r = root(loc, rz, 1, parent, "Board")
    fr_ = wood("BdW", (0.36, 0.22, 0.12), (0.52, 0.34, 0.20))
    box((w + 0.14, 0.05, h + 0.14), (0, 0.03, 1.65), fr_, 0.01, parent=r)
    if img:
        pic(w, h, img, (0, -0.002, 1.65), parent=r, rough=0.9)
    else:
        box((w, 0.02, h), (0, 0, 1.65), M("BdG", (0.07, 0.17, 0.13), 0.9), 0, parent=r)
    box((w, 0.10, 0.03), (0, -0.04, 1.65 - h / 2 - 0.05), fr_, 0.005, parent=r)
    return r


# ------------------------------------------------------------------ coffin, lantern, pan
def coffin3(loc=(0, 0, 0), rz=0, s=1.0, parent=None, lid=True):
    """six-sided wooden coffin, head end at -x; returns (root, lid empty)"""
    r = root(loc, rz, s, parent, "Coffin")
    m = _mat("CofW", lambda: noise_mat("CofW", (0.30, 0.17, 0.09), (0.46, 0.28, 0.15), 5, 0.5, bump=0.3, coat=0.2))
    H_ = [(-1.0, -0.19), (-0.52, -0.35), (1.0, -0.22), (1.0, 0.22), (-0.52, 0.35), (-1.0, 0.19)]
    k_ = [(x * 0.95, y * 0.90) for x, y in H_]
    V = [(x, y, 0) for x, y in H_] + [(x * 1.02, y * 1.05, 0.44) for x, y in H_] + [(x, y, 0.44) for x, y in k_] + [(x, y, 0.05) for x, y in k_]
    F = [(5, 4, 3, 2, 1, 0)] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)] + [(6 + i, 6 + (i + 1) % 6, 12 + (i + 1) % 6, 12 + i) for i in range(6)] + [(12 + i, 12 + (i + 1) % 6, 18 + (i + 1) % 6, 18 + i) for i in range(6)] + [tuple(range(18, 24))]
    mesh("CofB", V, F, m, parent=r, smooth=False, bevel=0.008)
    mesh("Lin", [(x * 0.93, y * 0.88, 0.16) for x, y in H_], [tuple(range(6))], M("Linen", (0.93, 0.91, 0.86), 0.9), parent=r, smooth=False)
    g = M("Brass4", (0.80, 0.62, 0.28), 0.3, 0.5, metal=0.9)
    for sy in (-1, 1):
        for x in (-0.2, 0.35, 0.82):
            y = sy * (np.interp(x, [-0.52, 1.0], [0.35, 0.22]) + 0.03)
            tube([(x - 0.08, y, 0.27), (x - 0.07, y + sy * 0.04, 0.22), (x + 0.07, y + sy * 0.04, 0.22), (x + 0.08, y, 0.27)], 0.012, g, r, 8)
    e = empty((0, 0, 0.44), "Lid", r)
    if lid:
        a, b = [(x * 1.05, y * 1.12) for x, y in H_], [(x * 0.88, y * 0.72) for x, y in H_]
        V = [(x, y, 0) for x, y in a] + [(x, y, 0.045) for x, y in a] + [(x, y, 0.10) for x, y in b]
        F = [(5, 4, 3, 2, 1, 0)] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)] + [(6 + i, 6 + (i + 1) % 6, 12 + (i + 1) % 6, 12 + i) for i in range(6)] + [tuple(range(12, 18))]
        mesh("CofL", V, F, m, parent=e, smooth=False, bevel=0.008)
        box((0.66, 0.05, 0.014), (-0.12, 0, 0.106), g, 0.004, parent=e)
        box((0.05, 0.26, 0.014), (-0.28, 0, 0.106), g, 0.004, parent=e)
    return r, e


def warmpan(loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
    """brass bed warmer: long handle and a lidded pan"""
    e = empty(loc, "WPan", parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (s,) * 3
    g = M("Brass4", (0.80, 0.62, 0.28), 0.3, 0.5, metal=0.9)
    lathe([(0.01, -0.045), (0.12, -0.045), (0.16, -0.02), (0.165, 0.02), (0.15, 0.035), (0.10, 0.052), (0.01, 0.060)], (0, 0, 0), g, (90, 0, 0), e, 48)
    for k in range(12):
        a = 2 * math.pi * k / 12
        sphere(0.008, (0.10 * math.cos(a), -0.056, 0.10 * math.sin(a)), M("Dark", (0.06, 0.06, 0.07), 0.6), e, 8)
    cyl(0.014, 0.12, (0, 0, 0.21), g, parent=e, n=14)
    cyl(0.018, 0.80, (0, 0, 0.66), wood("PanW", (0.24, 0.13, 0.07), (0.38, 0.22, 0.12)), parent=e, n=14)
    sphere(0.028, (0, 0, 1.08), g, e, 14)
    return e


def lantern(loc=(0, 0, 0), s=1.0, parent=None, power=60):
    e = empty(loc, "Lant", parent)
    e.scale = (s,) * 3
    d = M("Dark", (0.06, 0.06, 0.07), 0.6)
    cyl(0.07, 0.02, (0, 0, -0.10), d, parent=e, n=20)
    cyl(0.045, 0.16, (0, 0, 0), EM("LantG", (1.0, 0.72, 0.32), 9), parent=e, n=20)
    lathe([(0.075, 0.09), (0.03, 0.15), (0.01, 0.16)], (0, 0, 0), d, (0, 0, 0), e, 20)
    for a in range(4):
        x, y = 0.065 * math.cos(a * math.pi / 2), 0.065 * math.sin(a * math.pi / 2)
        tube([(x, y, -0.1), (x, y, 0.1)], 0.005, d, e, 6)
    tube([(-0.05, 0, 0.13), (-0.04, 0, 0.21), (0.04, 0, 0.21), (0.05, 0, 0.13)], 0.005, d, e, 6)
    if power:
        L_ = light("POINT", (0, 0, 0), power, 0.05, (1.0, 0.70, 0.36))
        L_.parent = e
    return e


# ------------------------------------------------------------------ train
def train(loc=(0, 0, 0), rz=0, s=1.0, parent=None, cars=2, lit=0.0, N=None, speed=0.0):
    """steam engine with coaches, front towards -y; returns the root"""
    r = root(loc, rz, s, parent, "Train")
    bk, rd, br = M("LocoB", (0.05, 0.055, 0.06), 0.35, 0.5, coat=0.5), M("LocoR", (0.55, 0.06, 0.05), 0.4), M("Brass4", (0.80, 0.62, 0.28), 0.3, 0.5, metal=0.9)
    cyl(0.78, 4.6, (0, -1.6, 2.0), bk, (90, 0, 0), r, 48)
    cyl(0.80, 0.10, (0, -3.95, 2.0), M("SmokeB", (0.13, 0.13, 0.14), 0.5), (90, 0, 0), r, 48, bevel=0.02)
    cyl(0.12, 0.08, (0, -4.02, 2.0), br, (90, 0, 0), r, 24)
    for y in (-3.0, -1.8, -0.6, 0.5):
        cyl(0.795, 0.06, (0, y, 2.0), br, (90, 0, 0), r, 48)
    lathe([(0.20, 0), (0.17, 0.5), (0.24, 0.62), (0.25, 0.70)], (0, -3.3, 2.70), bk, (0, 0, 0), r, 30)
    sphere(0.30, (0, -1.7, 2.78), br, r, 28, 1, 1, 0.9)
    box((1.9, 1.7, 1.75), (0, 1.55, 2.45), bk, 0.04, parent=r)
    box((2.2, 2.0, 0.10), (0, 1.5, 3.36), bk, 0.04, parent=r)
    for sx in (-1, 1):
        box((0.02, 0.7, 0.6), (sx * 0.96, 1.5, 2.75), EM("TrW", (1.0, 0.78, 0.45), 2.5 * lit) if lit else M("WinDk", (0.10, 0.12, 0.15), 0.2, 0.5), 0.0, parent=r)
        box((0.22, 4.9, 0.10), (sx * 0.95, -1.3, 1.36), rd, 0.02, parent=r)
        cyl(0.24, 0.9, (sx * 0.85, -3.2, 0.85), bk, (90, 0, 0), r, 24)
    sphere(0.15, (0, -4.05, 3.02), EM("HeadL", (1.0, 0.90, 0.65), 9), r, 20)
    box((2.0, 0.16, 0.34), (0, -4.35, 0.95), rd, 0.03, parent=r)
    WH = []

    def whl(x, y, q, col=rd):
        e = empty((x, y, q), "W", r)
        cyl(q, 0.12, (0, 0, 0), bk, (0, 90, 0), e, 40)
        cyl(q * 0.80, 0.14, (0, 0, 0), col, (0, 90, 0), e, 40)
        cyl(q * 0.62, 0.16, (0, 0, 0), bk, (0, 90, 0), e, 40)
        for k in range(6):
            a = math.pi * k / 6
            box((0.17, 0.05, q * 1.5), (0, 0, 0), col, 0.0, (math.degrees(a), 0, 0), e)
        cyl(q * 0.18, 0.2, (0, 0, 0), br, (0, 90, 0), e, 20)
        WH.append((e, q))
    for sx in (-1, 1):
        for y in (-1.9, -0.4, 1.1):
            whl(sx * 0.80, y, 0.66)
        for y in (-3.5, 2.3):
            whl(sx * 0.80, y, 0.36)
        box((0.05, 3.3, 0.10), (sx * 0.93, -0.5, 0.60), ST(), 0.01, parent=r)
    y = 3.0
    for c in range(cars):
        e = empty((0, y, 0), "Coach", r)
        col = M("Coach", (0.36, 0.13, 0.10), 0.35, 0.5, coat=0.5)
        box((2.1, 7.6, 1.75), (0, 4.0, 2.05), col, 0.05, parent=e)
        box((2.14, 7.64, 0.10), (0, 4.0, 1.98), M("Cream4", (0.86, 0.78, 0.60), 0.5), 0.01, parent=e)
        box((2.2, 7.8, 0.22), (0, 4.0, 3.02), M("RoofC", (0.28, 0.28, 0.30), 0.6), 0.09, parent=e)
        for sx in (-1, 1):
            for k in range(8):
                box((0.04, 0.62, 0.66), (sx * 1.045, 0.86 + 0.9 * k, 2.42), EM("TrW", (1.0, 0.78, 0.45), 2.5 * lit) if lit else M("WinDk", (0.10, 0.12, 0.15), 0.2, 0.5), 0.01, parent=e)
            for yy in (0.9, 1.7, 6.3, 7.1):
                q = 0.36
                w = empty((sx * 0.80, yy, q), "W", e)
                cyl(q, 0.12, (0, 0, 0), bk, (0, 90, 0), w, 32)
                cyl(q * 0.7, 0.14, (0, 0, 0), M("GreyD", (0.20, 0.21, 0.23), 0.5), (0, 90, 0), w, 24)
                WH.append((w, q))
        y += 8.1
    if speed:
        for w, q in WH:
            anim(w, "rotation_euler", lambda f, q=q: (speed * f / 24 / q / s, 0, 0), 1, None)
    return r


def rails(y0, y1, x=0.0, z=0.0, gauge=1.5, snow=False):
    st, sl = ST(0.3), M("Sleep", (0.24, 0.17, 0.12), 0.9)
    box((gauge + 2.2, y1 - y0, 0.16), (x, (y0 + y1) / 2, z - 0.05), _mat("Ballast", lambda: noise_mat("Ballast", (0.36, 0.34, 0.32), (0.58, 0.56, 0.52), 9, 0.95, 0.1, 1.0, 16, dist=0.05)), 0.02)
    for sx in (-1, 1):
        box((0.08, y1 - y0, 0.13), (x + sx * gauge / 2, (y0 + y1) / 2, z + 0.12), st, 0.01)
    V, F = [], []
    for y in np.arange(y0, y1, 0.75):
        i = len(V)
        for a, b, c in ((-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)):
            V.append((x + a * 1.25, y + b * 0.13, z + 0.02 + 0.06 * c))
        F += [(i + 4, i + 5, i + 6, i + 7), (i, i + 1, i + 5, i + 4), (i + 1, i + 2, i + 6, i + 5), (i + 2, i + 3, i + 7, i + 6), (i + 3, i, i + 4, i + 7)]
    mesh("Sleepers", V, F, sl, smooth=False)


# ------------------------------------------------------------------ space
def earth(loc=(0, 0, 0), r=1.0, rot=(0, 0, 0), parent=None, clouds=True):
    e = empty(loc, "Earth", parent)
    e.rotation_euler = [math.radians(a) for a in rot]

    def ball(q, mat, n=96):
        V, F, uv = [], [], []
        for i in range(n // 2 + 1):
            for j in range(n + 1):
                th, ph = math.pi * i / (n // 2), 2 * math.pi * j / n - math.pi
                V.append((q * math.sin(th) * math.sin(ph) * 1.0, -q * math.sin(th) * math.cos(ph), q * math.cos(th)))
                uv.append((j / n, 1 - i / (n // 2)))
        for i in range(n // 2):
            for j in range(n):
                a = i * (n + 1) + j
                F.append((a, a + n + 1, a + n + 2, a + 1))
        return mesh("Ball", V, F, mat, parent=e, uv=uv)
    ball(r, _mat("EarthT", lambda: img_mat("EarthT", os.path.join(R, "assets", "tex4", "earth.jpg"), 0.45)))
    if clouds:
        c = ball(r * 1.012, _mat("CloudT", lambda: img_mat("CloudT", os.path.join(R, "assets", "tex4", "clouds.png"), 0.9, alpha=True)))
        c.visible_shadow = False
    return e


def stars(n=500, R_=300, seed=1, s=0.45):
    rnd = random.Random(seed)
    m = EM("Star", (0.9, 0.94, 1.0), 2.4)
    V, F = [], []
    for k in range(n):
        d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized()
        a = d.orthogonal().normalized()
        b = d.cross(a)
        q = s * rnd.uniform(0.3, 1.2) ** 2
        c = d * R_
        i = len(V)
        V += [tuple(c + a * q), tuple(c + b * q), tuple(c - a * q), tuple(c - b * q)]
        F.append((i, i + 1, i + 2, i + 3))
    return mesh("Stars", V, F, m, smooth=False)


def satellite(loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
    e = empty(loc, "Sat", parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (s,) * 3
    f = _mat("Foil", lambda: noise_mat("Foil", (0.70, 0.48, 0.14), (0.96, 0.76, 0.32), 14, 0.25, 0.6, 0.9, 22, metal=0.95, dist=0.02))
    box((0.8, 0.8, 1.3), (0, 0, 0), f, 0.03, parent=e)
    cyl(0.28, 1.2, (0, 0, -1.2), M("Dark", (0.06, 0.06, 0.07), 0.6), parent=e, n=36)
    cyl(0.30, 0.08, (0, 0, -1.82), ST(), parent=e, n=36)
    cyl(0.25, 0.02, (0, 0, -1.86), M("LensG", (0.05, 0.08, 0.16), 0.04, 0.8, coat=1), parent=e, n=36)
    pn = M("Solar", (0.04, 0.08, 0.30), 0.2, 0.6, coat=1)
    for sx in (-1, 1):
        tube([(sx * 0.4, 0, 0), (sx * 0.8, 0, 0)], 0.04, ST(), e, 8)
        for k in range(3):
            box((0.92, 0.03, 1.05), (sx * (1.30 + 0.97 * k), 0, 0), pn, 0.0, parent=e)
            for q in range(1, 4):
                box((0.92, 0.036, 0.012), (sx * (1.30 + 0.97 * k), 0, -0.525 + 0.2625 * q), ST(), 0, parent=e)
                box((0.012, 0.036, 1.05), (sx * (1.30 + 0.97 * k) - 0.46 + 0.23 * q, 0, 0), ST(), 0, parent=e)
    lathe([(0.02, 0), (0.25, 0.05), (0.42, 0.16)], (0, 0, 0.72), M("DishW", (0.90, 0.90, 0.88), 0.4), (0, 0, 0), e, 36)
    return e


def rock(loc=(0, 0, 0), r=1.0, seed=1, parent=None, mat=None, amp=0.45):
    """lumpy asteroid"""
    n = 72
    V, F = [], []
    for i in range(n // 2 + 1):
        for j in range(n):
            th, ph = math.pi * i / (n // 2), 2 * math.pi * j / n
            V.append((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)))
    P = np.array(V)
    q = np.zeros(len(P))
    for o, a in ((1.3, 1.0), (2.7, 0.5), (6.0, 0.22), (13, 0.10)):
        q += a * (_n2(P[:, 0] * o + 9 + P[:, 2] * o * 0.6, P[:, 1] * o + 5 - P[:, 2] * o * 0.7, seed + int(o * 10)) - 0.5)
    P = P * (1 + amp * q)[:, None] * r
    for i in range(n // 2):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    return mesh("Rock", P, F, mat or _mat("RockA", lambda: noise_mat("RockA", (0.16, 0.13, 0.11), (0.38, 0.32, 0.27), 3, 0.95, 0.15, 1.0, 8, dist=0.08)), loc, parent=parent)
