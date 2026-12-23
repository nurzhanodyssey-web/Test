"""The top step: you."""
from lad4 import *
from lad4 import _mat
from q_hook import _veiled, meadow, tufts, ridges, woods
from q_roy import turnaway, hold


def _you(loc, s=1.0, parent=None):
    e = empty(loc, "You", parent)
    e.scale = (s,) * 3
    text("YOU", (0, 0.12, 0.05), 1.15, G(), ext=0.10, parent=e)
    return e


def tp_who(N):
    """up along all the steps to the one with the cloth"""
    lad4(N, "button", energy=2.3)
    column(X4["you"], H4["you"], 0, CW4, CW4)
    e, o = _veiled((X4["you"], 0, H4["you"]))
    e.scale = (1.15,) * 3
    x, z = X4["you"], H4["you"]
    puffs(9, (-20, 90, 22, 60), 9, 5.0, None, 3, alpha=0.9)
    f2 = fr("ladder")
    cam([(1, (13, -17, 5.6), (17, 0, 3.4)), (int(N * 0.52), (39, -13.5, 11.2), (43, 0, 9.4)), (N, (x - 1.2, -6.6, z + 1.9), (x + 0.0, 0, z + 1.1))], 32, "s", drift=0.004)


def tp_you(N):
    """the cloth flies off: YOU"""
    ladder(N, energy=2.3)
    column(0, 12.6, 0, CW4, CW4)
    e, o = _veiled((0, 0, 12.6))
    e.scale = (1.15,) * 3
    f0 = 3
    q = lambda f: max(0.0, (f - f0) / 19.0)  # noqa: E731
    anim(e, "location", lambda f: (1.6 * q(f) ** 2, 0.5 * q(f), 12.6 + 5.6 * q(f) ** 1.7), 1, None)
    anim(e, "scale", lambda f: (1.15 * (1 - 0.35 * min(1, q(f))), 1.15 * (1 - 0.2 * min(1, q(f))), 1.15 * (1 + 0.7 * min(1.2, q(f)))), 1, None)
    anim(e, "rotation_euler", lambda f: (0, 0.5 * min(1.5, q(f)) ** 1.5, 0.5 * q(f)), 1, None)
    show(e.children[0], None, f0 + 26)
    y = _you((0, 0, 12.6))
    anim(y, "scale", lambda f: (0.55 + 0.90 * ease((f - f0 - 2) / 14, "back") if f > f0 + 2 else 0.55,) * 3, 1, None)
    track("you", (0, 0, 14.0))
    confetti((0, 0.2, 13.2), f0 + 8, 110, 7, 4.5)
    light("AREA", (-2.4, -3.4, 15.6), 120, 1.6, (1.0, 0.95, 0.86), (0, 0, 13.2))
    puffs(9, (-40, 40, 22, 60), 9, 5.0, None, 3, alpha=0.9)
    cam([(1, (-1.2, -6.6, 14.5), (0, 0, 13.7)), (N, (0.3, -5.0, 13.8), (0, 0, 13.5))], 32, "s", drift=0.005)


def _crowd(ms, spots, parent, seed=1, s=1.0):
    rnd = random.Random(seed)
    for x, y, z in spots:
        stand(ms[rnd.randrange(len(ms))], (x, y, z), rnd.uniform(-14, 14), s * rnd.uniform(0.95, 1.04), parent)


def tp_tree(N):
    """2 - 4 - 8 - and then thousands"""
    ladder(N, sun=(44, 0, -30))
    P = hero()
    F = [fr("two"), fr("four"), fr("eight"), fr("go")]
    P.mocap("77_02", 1, N + 2, start=3.0, face=0, at=(0, -1.6), look=lambda f: (lerp((0, -9, 1.9), (0.7, 6, 3.0), S2(f, 20, 30) * (1 - S2(f, 44, 54)) * 0.0), 0.5))
    P.blink([24, 70, 130])
    ms = folk(10, 21)
    gm = M("Green", (0.10, 0.62, 0.16), 0.5)
    D = 1.55
    rows = 22
    for r in range(rows):
        n = 2 ** (r + 1) if r < 5 else min(64, 32 + 6 * (r - 4))
        gap = max(0.86, 1.25 - 0.09 * r)
        h = 0.55 * (r + 1) + 0.03 * r * r
        y = 0.4 + D * r
        w = max(2.6, n * gap + 0.6)
        t0 = F[r] - 5 if r < 3 else F[3] - 2 + 3.2 * (r - 3)
        e = empty((0, 0, 0), f"Row{r}")
        o = box((w, D, h + 0.02), (0, y, h / 2), gm, 0.02, parent=e)  # noqa: F841
        _crowd(ms, [((i - (n - 1) / 2) * gap, y, h) for i in range(n)], e, r + 3)
        anim(e, "location", lambda f, t0=t0, h=h: (0, 0, -(h + 2.4) * (1 - ease(min(1, max(0, (f - t0) / 17)), "back"))), 1, None)
        for c in [e] + list(e.children):
            for q in ([c] if c.type == "MESH" else list(c.children)):
                show(q, max(1, int(t0)))
        if r < 3:
            track(f"r{r}", (n * gap / 2 + 0.5, y, h + 1.0))
    track("top", (0, 0.4 + D * 21, 28))
    cam([(1, (0.4, -7.0, 1.9), (0, 0, 1.55)), (F[1], (0.5, -8.4, 2.6), (0, 0, 2.0)), (F[2] + 14, (0.8, -11.5, 4.0), (0, 1.5, 2.9)), (F[3], (0.8, -12.2, 4.4), (0, 1.8, 3.0)), (N, (2.0, -32.0, 17.0), (0, 9.0, 5.6))], 32, "s")


def sauropod(loc=(0, 0, 0), rz=0, s=1.0, look=0.0, N=60, seed=1):
    """long-necked dinosaur, 11 units long, looks along +x"""
    e = root(loc, rz, s, None, "Dino")
    m = _mat("DinoS", lambda: noise_mat("DinoS", (0.20, 0.23, 0.15), (0.36, 0.36, 0.24), 3, 0.8, 0.25, 0.9, 22, dist=0.05))
    P = [(-7.6, 0, 1.4), (-6.0, 0.2, 1.7), (-4.4, 0.15, 2.3), (-2.9, 0, 2.9), (-1.6, 0, 3.2), (0.0, 0, 3.3), (1.4, 0, 3.3), (2.4, 0, 3.7), (3.1, 0, 4.7), (3.6, 0, 5.9), (4.1, 0, 7.0), (4.7, 0, 7.8)]
    rs = [0.03, 0.14, 0.34, 0.68, 1.12, 1.30, 1.15, 0.76, 0.50, 0.38, 0.30, 0.25]
    tube(P, 1, m, e, 22, rs=rs)
    h = empty((4.7, 0, 7.8), "Head", e)
    sphere(0.36, (0.18, 0, 0.10), m, h, 26, 1.35, 0.85, 0.85)
    sphere(0.24, (0.62, 0, -0.02), m, h, 22, 1.3, 0.95, 0.72)
    for sy in (-1, 1):
        sphere(0.055, (0.30, sy * 0.27, 0.22), M("EyeD", (0.02, 0.02, 0.02), 0.15, coat=1.0), h, 14)
    for x, y, k in ((-1.7, 0.62, 0), (-1.5, -0.62, 1), (1.2, 0.58, 1), (1.4, -0.58, 0)):
        dx = 0.18 * (1 if k else -1)
        tube([(x, y, 2.7), (x + dx * 0.4, y * 1.12, 1.5), (x + dx, y * 1.12, 0.2), (x + dx, y * 1.12, 0.0)], 1, m, e, 16, rs=[0.62, 0.42, 0.33, 0.37])
        for q in (-1, 0, 1):
            sphere(0.08, (x + dx + 0.30, y * 1.12 + 0.14 * q, 0.06), M("Claw", (0.55, 0.50, 0.40), 0.5), e, 10)
    h.rotation_mode = "XYZ"
    anim(h, "rotation_euler", lambda f: (0, -0.15 - look * S2(f, 6, 26) + 0.03 * math.sin(f * 0.15 + seed), 0.10 * math.sin(f * 0.07 + seed)), 1, None)
    return e


def fern(loc, s=1.0, seed=1):
    m = _mat("Fern", lambda: noise_mat("Fern", (0.08, 0.26, 0.09), (0.20, 0.42, 0.14), 6, 0.7, 0.2))
    rnd = random.Random(seed)
    e = root(loc, rnd.uniform(0, 360), s)
    V, F = [], []
    for k in range(11):
        a = 2 * math.pi * k / 11 + rnd.uniform(-0.2, 0.2)
        L_ = rnd.uniform(0.9, 1.4)
        b = len(V)
        for i in range(9):
            t = i / 8
            r, z, w = L_ * t, 0.95 * math.sin(t * 2.3) * L_ * 0.7, 0.15 * math.sin(math.pi * min(1, t * 0.94 + 0.06)) ** 0.7
            for sg in (-1, 0, 1):
                V.append((r * math.cos(a) - sg * w * math.sin(a), r * math.sin(a) + sg * w * math.cos(a), z - 0.05 * abs(sg)))
        for i in range(8):
            for j in range(2):
                F.append((b + i * 3 + j, b + i * 3 + j + 1, b + i * 3 + j + 4, b + i * 3 + j + 3))
    mesh("FernM", V, F, m, parent=e)
    return e


def treefern(loc, s=1.0, seed=1):
    rnd = random.Random(seed)
    e = root(loc, rnd.uniform(0, 360), s)
    H = rnd.uniform(3.2, 5.0)
    tube([(0, 0, 0), (0.1, 0, H * 0.5), (0.0, 0.1, H)], 1, wood("TrFe", (0.18, 0.12, 0.08), (0.30, 0.21, 0.14), 0.9, 0.0), e, 12, rs=[0.24, 0.17, 0.15])
    for k in range(2):
        f = fern((0, 0, 0), 2.0 - 0.5 * k, seed + k)
        f.parent = e
        f.location = (0, 0, H - 0.1 + 0.2 * k)
    return e


def tp_ast(N):
    """two long-necks look up; a burning rock crosses the evening sky"""
    meadow(N, True)
    world((0.20, 0.26, 0.46), (0.98, 0.62, 0.34), 0.62, (0.80, 0.80, 1.0))
    S["sun"].data.energy, S["sun"].data.color = 1.6, (1.0, 0.66, 0.40)
    S["sun"].rotation_euler = (math.radians(70), 0, math.radians(-58))
    sauropod((-6.2, 13.0, 0), 4, 0.98, 0.35, N, 1)
    sauropod((-13.5, 22.0, 0), 10, 0.62, 0.35, N, 3)
    rnd = random.Random(4)
    for k in range(26):
        x, y = rnd.uniform(-13, 14), rnd.uniform(1.5, 16)
        if abs(x + 5) < 6 and 10 < y < 16:
            continue
        fern((x, y, 0.05), rnd.uniform(0.6, 1.2), k)
    for k, (x, y, q) in enumerate(((8.5, 16, 1.0), (12, 22, 1.2), (-17, 14, 1.1), (5.8, 27, 1.0), (15, 14, 0.9), (-10, 34, 1.3))):
        treefern((x, y, 0), q, k + 5)
    A, B = np.array([33.0, 95.0, 58.0]), np.array([1.0, 125.0, 21.0])
    q = lambda f: f / N  # noqa: E731
    pos = lambda f: tuple(A + (B - A) * q(f))  # noqa: E731
    a = rock((0, 0, 0), 2.1, 4, None, EM("RockHot", (1.0, 0.42, 0.12), 6))
    anim(a, "location", pos, 1, None)
    g = sphere(2.6, (0, 0, 0), EM("Fireb", (1.0, 0.74, 0.40), 9), None, 32)
    anim(g, "location", lambda f: tuple(np.array(pos(f)) + (B - A) / np.linalg.norm(B - A) * 0.9), 1, None)
    d = (A - B) / np.linalg.norm(A - B)
    for k, (c, em, L_, r0) in enumerate((((1.0, 0.80, 0.50), 8, 15, 2.1), ((1.0, 0.50, 0.18), 3.6, 30, 2.7))):
        P = [d * L_ * t for t in np.linspace(0, 1, 14)]
        t_ = tube([tuple(p) for p in P], 1, EM(f"Tail{k}", c, em), None, 18, rs=[max(0.02, r0 * (1 - t) ** 1.2) for t in np.linspace(0, 1, 14)])
        anim(t_, "location", pos, 1, None)
    plume((0, 0, 0), tuple(d * 3), 2.4, 1.5, 60, -40, None, (0.55, 0.40, 0.36), 2.6, 6, 0, 0.8, src=lambda b: tuple(np.array(pos(b)) + d * 9))
    L_ = light("POINT", (20, 60, 40), 0, 6, (1.0, 0.60, 0.30))
    anim(L_, "location", lambda f: tuple(np.array(pos(f)) * (0.55, 0.5, 0.8)), 1, None)
    anim(L_.data, "energy", lambda f: 60000 * (0.5 + 0.5 * q(f)), 1, None)
    S["look_bloom"], S["look_bloom_th"] = 0.55, 0.65
    cam([(1, (1.8, -9.5, 1.7), (0.2, 14, 5.6)), (N, (0.4, -7.6, 1.6), (-1.0, 14, 5.4))], 30, "s", drift=0.004)


def tp_cell(N):
    """a warm shallow sea; round drops of life; one of them becomes two"""
    reset(N)
    world((0.02, 0.20, 0.26), (0.01, 0.07, 0.12), 0.9, (0.6, 0.95, 1.0))
    f1, f2 = fr("living"), fr("three")

    def cellmat(name, c, em, a):
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        o, mx, tr, e, lw, cr = [nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "Emission", "LayerWeight", "ValToRGB")]
        lw.inputs["Blend"].default_value = 0.45
        cr.color_ramp.elements[0].position, cr.color_ramp.elements[0].color = 0.0, (a, a, a, 1)
        cr.color_ramp.elements[1].position, cr.color_ramp.elements[1].color = 0.92, (0.95, 0.95, 0.95, 1)
        e.inputs["Color"].default_value, e.inputs["Strength"].default_value = (*c, 1), em
        nt.links.new(lw.outputs["Facing"], cr.inputs["Fac"])
        nt.links.new(cr.outputs["Color"], mx.inputs["Fac"])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(e.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], o.inputs["Surface"])
        return m
    ga = cellmat("CellA", (0.30, 0.95, 0.70), 0.75, 0.10)
    gb = cellmat("CellB", (0.35, 0.75, 1.0), 0.45, 0.06)
    nu = cellmat("Nuc", (1.0, 0.82, 0.35), 1.7, 0.55)
    dot = cellmat("Dots", (0.75, 1.0, 0.75), 1.0, 0.5)
    # the main one divides: two joined balls whose distance grows (surface of revolution, new shape every 2nd frame)
    n, mrow = 64, 72

    def shape(d):
        """two soft balls that flow into each other (closed form of a two-point field)"""
        q, lc = 0.62, 1.0 / 0.62 ** 2
        fld = lambda x: q * q * (np.log(np.exp(-((x - d / 2) / q) ** 2) + np.exp(-((x + d / 2) / q) ** 2)) + lc)  # noqa: E731
        t = np.linspace(d / 2, d / 2 + 1.5, 600)
        L_ = t[np.nonzero(fld(t) > 0)[0][-1]]
        xs = -L_ * np.cos(np.linspace(0, math.pi, mrow))
        return xs, np.sqrt(np.maximum(fld(xs), 1e-6)), 1.0
    D_ = lambda f: 2.55 * S2(f, f1 - 6, N - 10)  # noqa: E731
    prev = None  # noqa: F841
    e = empty((0, 0, 0), "Main")
    for f in range(1, N + 1, 2):
        xs, rr, r = shape(D_(f))
        V = [(x, q * math.cos(a) * (1 + 0.012 * math.sin(3 * a + f * 0.11)), q * math.sin(a) * (1 + 0.015 * math.sin(2 * a + f * 0.09))) for x, q in zip(xs, rr) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(mrow - 1) for j in range(n)]
        o = mesh("Cell", V, F, ga, parent=e)
        show(o, f, f + 2)
    rnd = random.Random(5)
    for sg in (-1, 1):
        q = sphere(0.30, (0, 0, 0), nu, e, 30)
        anim(q, "location", lambda f, sg=sg: (sg * (0.05 + D_(f) / 2) if D_(f) > 0 else sg * 0.05, 0.02 * math.sin(f * 0.1), 0.03 * math.sin(f * 0.13)), 1, None)
        for k in range(16):
            a, b, c = rnd.uniform(0, 6.28), rnd.uniform(-1, 1), rnd.uniform(0.40, 0.72)
            p = (c * math.cos(a) * math.sqrt(1 - b * b), c * math.sin(a) * math.sqrt(1 - b * b), c * b)
            s_ = sphere(rnd.uniform(0.02, 0.055), (0, 0, 0), dot, e, 10)
            anim(s_, "location", lambda f, sg=sg, p=p, k=k: (sg * D_(f) / 2 + 0.92 * p[0], 0.92 * p[1] + 0.03 * math.sin(f * 0.08 + k), 0.92 * p[2] + 0.03 * math.cos(f * 0.07 + k)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.1 * math.sin(f * 0.03), -0.18 + 0.0016 * f, 0.10), 1, None)
    for k in range(34):
        x, y, z = rnd.uniform(-9, 9), rnd.uniform(1.8, 16), rnd.uniform(-5, 5)
        r = rnd.uniform(0.18, 0.75)
        c = empty((x, y, z), "C")
        sphere(r, (0, 0, 0), gb if k % 3 else ga, c, 26, 1, 1, rnd.uniform(0.8, 1.1))
        sphere(r * 0.32, (r * 0.1, 0, r * 0.1), nu, c, 16)
        anim(c, "location", lambda f, x=x, y=y, z=z, k=k: (x + 0.25 * math.sin(f * 0.02 + k), y, z + 0.004 * f + 0.15 * math.sin(f * 0.03 + 2 * k)), 1, None)
    for k in range(120):
        sphere(rnd.uniform(0.008, 0.03), (rnd.uniform(-4, 4), rnd.uniform(-3, 8), rnd.uniform(-2.4, 2.4)), dot, None, 6)
    S["look_bloom"], S["look_bloom_th"] = 0.55, 0.45
    cam([(1, (0.4, -3.4, 0.25), (0, 0, 0)), (f1, (0.3, -4.8, 0.3), (0, 0, 0)), (N, (-0.2, -7.0, 0.4), (0, 0, 0))], 32, "s", drift=0.01)


def _ancestors(seed=5):
    """ten looks from today back to the furs"""
    out = []
    K = [("lady", (0.70, 0.18, 0.20), (0.15, 0.16, 0.22), (0.22, 0.12, 0.06), "bob"), ("guy", "jacket", (0.24, 0.26, 0.32), (0.20, 0.20, 0.22), None), ("lady", (0.86, 0.80, 0.70), (0.42, 0.30, 0.24), (0.42, 0.28, 0.14), "bun"),
         ("guy", "long", (0.46, 0.36, 0.22), (0.26, 0.20, 0.14), "full"), ("lady", (0.24, 0.36, 0.30), (0.24, 0.36, 0.30), (0.10, 0.07, 0.05), "bun"), ("guy", "long", (0.52, 0.20, 0.14), (0.30, 0.26, 0.20), "moustache"),
         ("lady", (0.48, 0.40, 0.30), (0.40, 0.32, 0.22), (0.30, 0.18, 0.09), "bob"), ("guy", "short", (0.40, 0.28, 0.17), (0.26, 0.18, 0.11), "full")]
    for k, q in enumerate(K):
        if q[0] == "lady":
            p = lady(f"An{k}", q[1], q[2], q[3], q[4], "long" if k else "jacket", skin=("light", "tan", "brown")[k % 3], z1=0.50 if k == 0 else 0.24, stock=(0.2, 0.15, 0.12) if k else (0.72, 0.52, 0.42))
        else:
            p = guy(f"An{k}", "suit", dict(nose=0.3 * k % 1.0, jaw=0.5, cheeks=0.2 * k % 0.8), top=(q[1], q[2]), pants=q[3], beard=q[4], hair=((0.12, 0.08, 0.05), (0.32, 0.2, 0.1))[k % 2], hair_style="fluffy" if k > 4 else "short", skin=("light", "tan", "brown")[k % 3], fingers=0.4)
        p.mocap("77_02", 1, 2, start=2 + 2.1 * k, face=0, at=(0, 0),
                ik={"R": lambda f: ((-0.30, -0.30, 1.02), 1.0, (0.2, -0.9, 0.0), (0.0, 0.0, 1.0)), "L": lambda f: ((0.30, 0.18, 1.02), 1.0, (0.0, 0.6, -0.2), (0.0, 0.0, 1.0))})
        out.append(frozen(p))
        drop(p)
    return out


def _chain(N, n=46, ms=None):
    """hero in front, his line behind him on a green strip that runs into the haze; golden thread in every hand"""
    X = lambda y: 1.25 * math.sin(y * 0.16) * min(1, y / 8)  # noqa: E731
    gm = M("Green", (0.10, 0.62, 0.16), 0.5)
    V = []
    ys = np.linspace(-1.3, 1.45 * n + 4, 160)
    for y in ys:
        for sx, z in ((-0.95, 0.0), (-0.95, 0.16), (0.95, 0.16), (0.95, 0.0)):
            V.append((X(max(0, y)) + sx, y, z))
    F = [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) for i in range(len(ys) - 1) for j in range(3)] + [(0, 3, 2, 1)]
    mesh("Strip", V, F, gm, smooth=False)
    ms = ms or _ancestors()
    P = [(X(1.45 * k), 1.45 * k) for k in range(n + 1)]
    cp = []
    for k in range(1, n + 1):
        i = k - 1 if k < 9 else (6, 5, 7, 4, 6, 3, 7)[k % 7]
        cp.append(stand(ms[i], (P[k][0], P[k][1], 0.16), 0))
    T_ = []
    for k in range(0, n + 1):
        T_ += [(P[k][0] - 0.30, P[k][1] - 0.36, 1.20), (P[k][0] - 0.05, P[k][1] + 0.40, 1.02)]
    T_ = T_[1:] if False else T_
    return P, cp, T_


def _thread(T_, m, r=0.020):
    C = []
    for i in range(len(T_) - 1):
        for t in np.linspace(0, 1, 5, endpoint=False):
            a, b = np.array(T_[i]), np.array(T_[i + 1])
            p = a + (b - a) * (t * t * (3 - 2 * t))
            p[2] -= 0.05 * math.sin(math.pi * t) * (i % 2)
            C.append(tuple(p))
    return tube(C, r, m, None, 10), C


def tp_line(N):
    """the golden thread runs from the deep past into his hand"""
    ladder(N, sun=(46, 0, -34))
    P, cp, T_ = _chain(N)
    f1, f2 = fr("never"), fr("not")
    o, C = _thread(T_, G())
    H = hero()
    H.mocap("77_02", 1, N + 2, start=5.0, face=0, at=(0, 0), z=0.16, look=lambda f: (lerp((1.5, 3.0, 1.6), (0.2, -8, 1.8), S2(f, f2 - 8, f2 + 6)), 0.85),
            ik={"R": lambda f: ((-0.30, -0.36, 1.18), 1.0, (0.2, -0.9, 0.0), (0.0, 0.0, 1.0)), "L": lambda f: ((-0.03, 0.10, 1.06), 0.0, (0.0, 0.6, -0.2), (0.0, 0.0, 1.0))})
    H.curl(0.8, "R")
    H.blink([30, 80, 112])
    C = np.array(C)[::-1]
    cs = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))])
    g = sphere(0.075, (0, 0, 0), EM("Spark", (1.0, 0.86, 0.42), 14), None, 20)

    def pos(f):
        t = min(1.0, max(0.0, (f - 4) / (f2 - 4)))
        q = cs[-1] * (1 - (1 - t) ** 1.5)
        return tuple(np.interp(q, cs, C[:, j]) for j in range(3))
    anim(g, "location", pos, 1, None)
    L_ = light("POINT", (0, 0, 0), 60, 0.3, (1.0, 0.80, 0.40))
    anim(L_, "location", lambda f: tuple(np.array(pos(f)) + (0, -0.2, 0.25)), 1, None)
    anim(g, "scale", lambda f: (1 + 0.6 * math.exp(-((f - f2) / 5) ** 2),) * 3, 1, None)
    S["look_bloom"], S["look_bloom_th"] = 0.45, 0.8
    # the camera flies back along the line of people to him
    def at(y):
        return 1.25 * math.sin(y * 0.16) * min(1, max(0, y) / 8)
    K = []
    for f in range(1, N + 1, 6):
        q = S2(f, 1, f2 - 4)
        y = 40 * (1 - q)
        K.append((f, (at(y) + 3.4 - 1.5 * q, y - 5.6 + 1.1 * q, 2.9 - 1.0 * q), (at(y) + 0.1, y + 2.0 - 1.3 * q, 1.35)))
    K.append((N, (1.9, -4.4, 1.85), (0.1, 0.6, 1.32)))
    cam(K, 31, "l", drift=0.004)


def tp_less(N):
    """one of them had a little less luck: everyone after goes out like a row of lamps. his glasses stay"""
    ladder(N, sun=(46, 0, -34))
    P, cp, T_ = _chain(N, 30)
    f1, f2, f3 = fr("single"), fr("less"), fr("here")
    k0 = 9
    T0 = f1 + 4
    tk = lambda k: T0 if k == k0 else f2 + (k0 - 1 - k) * (f3 - f2 - 6) / (k0 - 1)  # noqa: E731
    for k in range(1, k0 + 1):
        t = int(tk(k))
        e = cp[k - 1]
        for q in e.children:
            show(q, None, t + 5)
        anim(e, "scale", lambda f, t=t: (max(0.02, 1 - S2(f, t, t + 5)),) * 2 + (1 + 0.25 * S2(f, t, t + 3) - 1.2 * S2(f, t + 2, t + 5),), 1, None)
        burst((P[k][0], P[k][1], 1.0), t + 2, 10, 0.6, 0.30, 18, (0.90, 0.91, 0.94), k, 0.3, alpha=0.75)
    seg = [_thread(T_[2 * k: 2 * k + 3], G())[0] for k in range(0, k0 + 1)]
    _thread(T_[2 * (k0 + 1):], G())
    for k, o in enumerate(seg):
        show(o, None, int(tk(k) if 0 < k <= k0 else f3 if k == 0 else T0) + 2)
    H = hero()
    f4 = f3 + 1
    H.mocap("77_02", 1, N + 2, start=5.0, face=0, at=(0, 0), z=0.16, look=lambda f: (lerp((0.3, -8, 1.8), (1.0, 3.0, 1.5), S2(f, T0, T0 + 8) * (1 - S2(f, f3 - 16, f3 - 6))), 0.9),
            ik={"R": lambda f: ((-0.30, -0.36, 1.18), 1.0, (0.2, -0.9, 0.0), (0.0, 0.0, 1.0))})
    H.curl(0.8, "R")
    H.blink([12, 50, f3 - 8])
    for o in H.parts:
        if not o.hide_render:
            show(o, None, f4 + 3)
    burst((0, 0, 1.0), f4 + 1, 22, 0.8, 0.34, 26, (0.90, 0.91, 0.94), 3, 0.35, alpha=0.85)
    # his glasses hang in the air for a moment and drop
    g = glasses3()
    t0 = f4 + 4
    z0 = 1.78
    fall = lambda f: 0 if f < t0 + 3 else min(1.0, ((f - t0 - 3) / 9.0) ** 2)  # noqa: E731
    anim(g, "location", lambda f: (0, -0.12, z0 - (z0 - 0.20) * fall(f) + (0.10 * abs(math.sin((f - t0 - 12) * 0.5)) * math.exp(-(f - t0 - 12) / 4) if f > t0 + 12 else 0)), 1, None)
    anim(g, "rotation_euler", lambda f: (0.9 * fall(f), 0.12 * math.sin(f * 0.6) * fall(f), 0.3 * fall(f)), 1, None)
    for o in g.children:
        show(o, f4 + 2)
    cam([(1, (1.9, -4.4, 1.85), (0.3, 1.6, 1.32)), (f2, (2.4, -4.6, 2.2), (0.4, 2.6, 1.25)), (N, (0.75, -2.7, 1.55), (0.0, 0.2, 1.05))], 31, "s", drift=0.004)


def glasses3(s=1.0):
    e = empty((0, 0, 0), "Gl")
    m = M("GlF", (0.02, 0.02, 0.025), 0.25, 0.5, coat=0.6)
    for sx in (-1, 1):
        tube([(sx * 0.036 + 0.028 * math.cos(a), 0, 0.024 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)], 0.0036, m, e, 8, True)
        tube([(sx * 0.064, 0, 0.006), (sx * 0.072, 0.03, 0.006), (sx * 0.072, 0.11, 0.004), (sx * 0.070, 0.135, -0.016)], 0.0030, m, e, 8)
    tube([(-0.009, 0, 0.004), (0, -0.003, 0.008), (0.009, 0, 0.004)], 0.0032, m, e, 8)
    e.scale = (s * 1.05,) * 3
    return e


def tp_all(N):
    """the man who won twice, the woman who fell - and higher up, you"""
    ladder(N, sun=(46, 0, -36))
    f1, f2 = fr("man"), fr("woman")
    b, t = column(0, 1.3, 0, 3.6, 2.6)
    giftcar((0.55, 0.35, 0), 58, 0.50, parent=t)
    from q_small import bill
    B = bill()
    B.mocap("77_02", 1, N + 2, start=3.0, face=10, at=(-1.10, -0.55), z=1.3, look=lambda f: ((2.0, -9, 3.0), 0.7),
            ik={"R": lambda f: ((-1.38, -0.78, 3.05 + 0.04 * math.sin(f * 0.5)), S2(f, f1 + 2, f1 + 14), (0.0, -0.1, 1.0), (0.3, -0.9, 0.1))})
    b, t = column(6.2, 3.4, 0, 3.6, 2.6)
    e = root((0.35, 0.35, 0.30), -52, 0.17, t, "Tl")
    plane_tail(empty((0, -13.6, 0), "In", e))
    from q_vesna import vesna
    V_ = vesna()
    V_.mocap("77_02", 1, N + 2, start=5.0, face=14, at=(4.95, -0.65), z=3.4, look=lambda f: ((5.5, -9, 4.2), 0.7))
    b, t = column(12.4, 6.0, 0, 3.0, 2.6)
    _you((0, 0, 0), 0.95, t)
    puffs(6, (-20, 40, 22, 60), 8, 5.0, None, 3, alpha=0.9)
    cam([(1, (6.0, -19.0, 5.6), (6.6, 0, 3.9)), (f1 + 4, (-0.6, -7.2, 3.0), (0.0, 0, 2.2)), (f1 + 22, (0.0, -6.9, 3.0), (0.2, 0, 2.2)), (f2 + 12, (5.6, -7.0, 5.0), (6.1, 0, 4.35)), (N, (6.0, -6.4, 5.0), (6.2, 0, 4.4))], 32, "s", drift=0.004)


def tp_watch(N):
    """he points at you"""
    ladder(N, energy=2.3)
    column(0, 12.6, 0, 3.4, CW4)
    _you((0.62, 0.35, 12.6), 0.95)
    P = hero()
    f1 = fr("one")
    P.mocap("77_02", 1, N + 2, start=6.0, face=0, at=(-1.12, -0.45), z=12.6, look=lambda f: ((0.05, -9, 14.5), 1.0),
            ik={"R": lambda f: ((-1.24, -1.06, 14.02), S2(f, f1 - 8, f1 + 4), (0.22, -1.0, 0.03), (0.2, 0.1, -1.0))})
    P.curl(0.95, "R")
    for b in ("finger2-1.R", "finger2-2.R", "finger2-3.R"):                 # the pointing finger stays straight
        P.ob.pose.bones[b].rotation_mode = "QUATERNION"
        P.ob.pose.bones[b].rotation_quaternion = (1, 0, 0, 0)
    P.blink([14, 44])
    light("AREA", (-2.4, -4.0, 15.6), 100, 1.6, (1.0, 0.95, 0.86), (0, 0, 13.8))
    puffs(9, (-40, 40, 22, 60), 9, 5.0, None, 3, alpha=0.9)
    cam([(1, (0.5, -5.4, 14.4), (-0.1, 0, 13.75)), (N, (0.05, -4.3, 14.25), (-0.15, 0, 13.75))], 32, "s", drift=0.006)


def en_clov(N):
    """a whole meadow of three-leaf clovers"""
    meadow(N)
    ridges()
    woods(26, 12, x=46, y=(22, 46), gap=2.4) if False else woods(40, 31, gap=2.4)
    f1, f2 = fr("worry"), fr("rarer")
    rnd = random.Random(8)
    base = clover((0, 0, -50), 1.0, leaves=3, fine=False)
    kids = [(o.data, o.matrix_local.copy()) for o in base.children]
    for k in range(420):
        x, y = rnd.uniform(-4.5, 4.5), rnd.uniform(-3.6, 5.5)
        s = rnd.uniform(0.13, 0.24)
        e = empty((x, y, 0.0), "cv")
        e.scale = (s,) * 3
        e.rotation_euler = (rnd.uniform(-0.9, -0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 6.28))
        for me, ml in kids:
            o = bpy.data.objects.new("c", me)
            link(o)
            o.parent = e
            o.matrix_local = ml
    P = hero()
    sh = lambda f: S2(f, f1 - 4, f1 + 6) * (1 - S2(f, f1 + 24, f1 + 36))  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=4.0, face=12, at=(0, 0), look=lambda f: (lerp((-0.10, -0.60, 1.30), (0.9, -8, 1.75), S2(f, f1 - 8, f1 + 4)), 0.95),
            ik={"R": lambda f: ((-0.20 - 0.22 * sh(f), -0.42 + 0.06 * sh(f), 1.24 - 0.06 * sh(f)), 1.0, (0.35 - 0.6 * sh(f), -0.35, 0.85 - 0.3 * sh(f)), (0.2, 0.5, 0.6)), "L": lambda f: ((0.50, -0.30, 1.16), sh(f), (0.5, -0.4, 0.4), (0.0, 0.3, 0.9))})
    c = clover((0, 0, 0), 0.155, leaves=3)
    P.grip(c, "R", (0.028, 0.055, 0.0), (-90, -90, 0))
    P.curl(0.6, "R")
    P.blink([18, 50, 84, 112])
    light("AREA", (-2.0, -3.4, 2.8), 70, 1.6, (1.0, 0.96, 0.88), (0, 0, 1.4))
    cam([(1, (0.25, -2.5, 1.55), (-0.02, 0, 1.42)), (f1 - 6, (0.35, -2.9, 1.55), (0.0, 0, 1.38)), (N, (0.75, -4.3, 1.75), (0.10, 0, 1.22))], 33, "s", drift=0.006)


def en_roy(N):
    """out walking with Roy; thunder; see you later. then a quiet sky for the end screen"""
    meadow(N, True)
    woods(56, 31, gap=2.0)
    f1, f2 = fr("thunder"), fr("i", 1) if fr("i", 1) > 90 else 121
    box((60, 1.9, 0.03), (0, 0, 0.012), _mat("Path", lambda: noise_mat("Path", (0.38, 0.29, 0.19), (0.52, 0.41, 0.28), 5, 0.95, 0.1, 0.8, 22, dist=0.03)), 0)
    v = 0.62
    R_ = ranger()
    rangerhat(R_)
    R_.mocap("104_19", 1, N + 2, start=1.4, face=90, at=(-2.0, 0.45), speed=v, look=lambda f: (lerp((3.5, -1.2, 1.7), (-9, 0, 1.6), S2(f, f2 + 18, f2 + 34)), 0.6))
    hold(R_, f1 + 4, 10)
    P = hero()
    P.mocap("104_19", 1, N + 2, start=0.3, face=90, at=(-2.6, -0.40), speed=v, look=lambda f: ((3.5, -1.2, 1.8), 0.5 * (1 - S2(f, f1, f1 + 6))))
    turnaway(P, f1 + 3, f2 - 4, f2 + 4, N, 2.3)
    # his private cloud follows Roy
    st = storm((0, 0, 0), 1.0, 5, 16, 0.24)
    root_ = st if hasattr(st, "location") else st[0]
    vx = 0.0
    anim(root_, "location", lambda f: (-1.4 + 0.0265 * min(f, f1 + 8), 0.45, 3.55 + 1.5 * (1 - S2(f, f1 - 40, f1))), 1, None)
    for h, sd in ((f1, 3), (f2 + 46, 6)):
        L_ = light("POINT", (1.8, -0.4, 3.4), 0, 0.6, (0.75, 0.86, 1.0))
        anim(L_.data, "energy", lambda f, h=h: 900 * math.exp(-(f - h) / 3) * (1 if (f - h) % 5 < 3 else 0.35) if f >= h else 0, 1, None)
    S["f2"] = f2
    e0 = N - 178
    cam([(1, (0.7, -6.4, 1.7), (-0.9, 0, 1.6)), (f1, (1.6, -6.0, 1.7), (0.6, 0, 1.75)), (e0, (1.5, -5.8, 1.8), (0.9, 0, 1.95)), (e0 + 60, (2.4, -9.6, 2.4), (2.1, 6, 3.30)), (N, (2.4, -9.9, 2.45), (2.1, 6, 3.42))], 30, "s")


SCENES = {k: globals()[k] for k in ("tp_who", "tp_you", "tp_tree", "tp_ast", "tp_cell", "tp_line", "tp_less", "tp_all", "tp_watch", "en_clov", "en_roy")}
