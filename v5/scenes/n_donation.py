"""The Donation of Constantine: a chapel, an emperor who gives away half of Europe, kings, a scholar with a candle."""
from k5 import *
from k5 import _mat


def cone5(p0, p1, r0, r1, m):
    o = tube([p0, p1], 1.0, m, None, 32, rs=[r0, r1])
    o.visible_shadow = False
    return o


def glow(name, col, s, a):
    m = bpy.data.materials.get(name)
    if m:
        return m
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


def chapel(N, amb=0.30, depth=9.0, windows=True):
    """stone hall: two rows of round columns with arches, coloured windows, candles"""
    inside(N, amb, (1.0, 0.90, 0.78))
    st = _mat("ChpS", lambda: stone_mat("ChpS", (0.62, 0.56, 0.46), (0.52, 0.46, 0.37), (0.80, 0.36), 0.7, 0.4))
    pl = noise_mat("ChpP", (0.66, 0.60, 0.49), (0.80, 0.74, 0.62), 1.4, 0.8, 0.2, 0.2, 9)
    room(11, depth, 6.4, st, checker("ChpF", (0.70, 0.64, 0.54), (0.40, 0.26, 0.20), 0.75, 0.25, 0), pl, None, -4.0)
    yb = depth - 4.0
    for sx in (-1, 1):
        ys = [-0.6 + 2.3 * i for i in range(3)]
        for y in ys:
            x = sx * 3.3
            box((0.72, 0.72, 0.22), (x, y, 0.11), pl, 0.03)
            lathe([(0.33, 0.22), (0.35, 0.30), (0.29, 0.38), (0.26, 0.45), (0.25, 3.0), (0.28, 3.1), (0.40, 3.35), (0.42, 3.45)], (x, y, 0), pl, (0, 0, 0), None, 32)
            box((0.90, 0.90, 0.16), (x, y, 3.52), pl, 0.03)
        for a, b in zip(ys, ys[1:]):
            m_ = (a + b) / 2
            r = (b - a) / 2
            tube([(sx * 3.3, m_ + r * math.cos(t), 3.6 + r * math.sin(t)) for t in np.linspace(0, math.pi, 15)], 0.17, pl, None, 10)
    if windows:
        cs = ((0.16, 0.34, 0.86), (0.86, 0.16, 0.14), (0.96, 0.72, 0.18), (0.18, 0.60, 0.34))
        for i, x in enumerate((-2.0, 0.0, 2.0)):
            r = random.Random(i)
            w, h = 0.52, 2.0
            for a in range(4):
                for b in range(9):
                    px, pz = -w + 2 * w * (a + 0.5) / 4, 2.5 + (h + w) * (b + 0.5) / 9
                    if pz > 2.5 + h and math.hypot(px, pz - 2.5 - h) > w:
                        continue
                    c = cs[r.randrange(4)]
                    box((2 * w / 4 - 0.025, 0.03, (h + w) / 9 - 0.025), (x + px, yb - 0.04, pz), EM(f"Gls{c}", c, 2.2), 0)
            P = [(x - w - 0.06, yb - 0.05, 2.45), (x - w - 0.06, yb - 0.05, 2.5 + h)] + [(x - (w + 0.06) * math.cos(t), yb - 0.05, 2.5 + h + (w + 0.06) * math.sin(t)) for t in np.linspace(0, math.pi, 13)] + [(x + w + 0.06, yb - 0.05, 2.45)]
            tube(P, 0.075, pl, None, 8, closed=True)
    light("AREA", (0, -2.0, 5.6), 260, 2.4, (1.0, 0.90, 0.72), (0, 1.0, 1.0))
    light("AREA", (0, yb - 0.6, 3.6), 130, 1.8, (0.80, 0.84, 1.0), (0, 0, 0.9))
    for sx in (-1, 1):
        for y in (0.6, 2.8):
            e = root((sx * 2.45, y, 0), 0)
            lathe([(0.17, 0), (0.18, 0.04), (0.04, 0.10), (0.03, 1.10), (0.07, 1.16), (0.09, 1.20), (0.0, 1.20)], (0, 0, 0), G(), (0, 0, 0), e, 24)
            candle5((sx * 2.45, y, 1.20), 0.30, None, 9, N)


def scroll5(parent=None, loc=(0, 0, 0), w=0.42, h=0.58, img="scroll.png", bend=0.03):
    """open parchment between two rollers, front towards -y"""
    e = empty(loc, "Scrl", parent)
    card(w, h, tex(img, 0.9), (0, 0, 0), (90, 0, 0), e, "Pg", bend, 8)
    card(w, h, tex("news_back.png", 0.9), (0, 0.004, 0), (90, 0, 180), e, "PgB", -bend, 8)
    wd = wood("RolW", (0.30, 0.15, 0.07), (0.46, 0.26, 0.13), 0.35, 0.4)
    for sz in (-1, 1):
        cyl(0.024, w + 0.02, (0, 0, sz * h / 2), M("Prch", (0.90, 0.80, 0.58), 0.9), (0, 90, 0), e, 18)
        for sx in (-1, 1):
            cyl(0.014, 0.09, (sx * (w / 2 + 0.05), 0, sz * h / 2), wd, (0, 90, 0), e, 14)
            sphere(0.022, (sx * (w / 2 + 0.10), 0, sz * h / 2), G(), e, 12)
    return e


def constantine(name="Const"):
    p = king(name, (0.40, 0.10, 0.44), (0.32, 0.20, 0.11), None)
    return p


@sc("n1")
def n1(N):
    """the precious paper on a red cushion in a beam of light, the pope next to it"""
    chapel(N, 0.24)
    pd = M("RedV", (0.62, 0.05, 0.08), 0.9)
    mb = noise_mat("MrbG", (0.70, 0.69, 0.66), (0.86, 0.85, 0.81), 1.2, 0.5, 0.3, 0.1, 9, coat=0.2)
    lathe([(0.52, 0), (0.54, 0.10), (0.40, 0.16), (0.34, 0.24), (0.32, 0.84), (0.42, 0.94), (0.46, 0.98), (0.46, 1.04), (0, 1.04)], (0, 1.2, 0), mb, (0, 0, 0), None, 40)
    sphere(0.40, (0, 1.2, 1.07), pd, None, 32, 1.0, 0.9, 0.26)
    for sx in (-1, 1):
        for sy in (-1, 1):
            sphere(0.045, (sx * 0.30, 1.2 + sy * 0.26, 1.07), G(), None, 12)
    e = scroll5(None, (0, 0, 0), 0.50, 0.68)
    anim(e, "location", lambda f: (0, 1.12, 1.62 + 0.03 * math.sin(f * 0.09)), 1, None)
    anim(e, "rotation_euler", lambda f: (-0.10, 0, 0.22 * math.sin(f * 0.05)), 1, None)
    cone5((0, 1.2, 6.2), (0, 1.2, 1.0), 0.35, 0.95, glow("GlwN", (1.0, 0.90, 0.62), 1.0, 0.055))
    light("SPOT", (0, 0.2, 6.0), 900, 0.2, (1.0, 0.88, 0.62), (0, 1.2, 1.2), 24, 0.7)
    P = pope()
    act(P, N, (-1.15, 1.35), 40, [(1, "waist")], [(1, "waist"), (18, "present")], look=lambda f: ((0.0, 1.1, 1.65), 0.9), start=4)
    K = king("Kg0", (0.14, 0.26, 0.52), (0.46, 0.28, 0.12))
    act(K, N, (1.25, 1.55), -46, [(1, "waist")], [(1, "chest")], look=lambda f: ((0.0, 1.1, 1.65), 0.9), start=7)
    for k in range(3):
        sparkle((0.32 * math.cos(2.2 * k), 0.95, 1.65 + 0.25 * math.sin(2.2 * k)), 0.16, 14 + 22 * k, 16)
    cam([(1, (0.9, -4.6, 1.5), (0, 1.2, 1.9)), (N, (0.0, -1.35, 1.62), (0, 1.2, 1.60))], 28, "s")


WEST = ["Spain", "Portugal", "France", "United Kingdom", "Switzerland", "Belgium", "Luxembourg", "Austria", "Slovenia", "Croatia", "Morocco", "Algeria", "Tunisia", "Bosnia and Herzegovina"]
EAST = ["Germany", "Netherlands", "Denmark", "Poland", "Czech Republic", "Czechia", "Slovakia", "Hungary", "Romania", "Bulgaria", "Republic of Serbia", "Serbia", "Montenegro", "Kosovo", "Albania", "North Macedonia", "Macedonia", "Greece", "Turkey", "Libya", "Egypt", "Ireland", "Ukraine", "Moldova"]


@sc("n4")
def n4(N):
    """the emperor points at the map on the floor: Rome, Italy, the whole west turns papal gold"""
    f1, f2, f3 = fr("rome") - 2, fr("italy") - 2, fr("whole") - 2
    chapel(N, 0.30)
    k, lo, la = 0.098, 11.0, 44.0
    c = math.cos(math.radians(la))
    y0 = 0.0
    from j5 import clip
    card(4.7, 3.0, _mat("MpSea2", lambda: noise_mat("MpSea2", (0.10, 0.26, 0.42), (0.16, 0.36, 0.54), 3, 0.4, 0.3, 0.1, 9)), (0, y0, 0.052), (0, 0, 0))
    box((4.9, 3.2, 0.10), (0, y0, 0.0), G(), 0.02)
    n0 = set(bpy.data.objects)
    gy = noise_mat("GryL", (0.56, 0.53, 0.47), (0.68, 0.65, 0.58), 4, 0.8, 0.1, 0.3, 16)
    relief(WEST + EAST + ["Italy"], lo, la, k, 0.035, gy, None, (0, y0, 0.05), 0.5)
    n1_ = set(bpy.data.objects)
    gd = M("PapG", (0.98, 0.72, 0.16), 0.35, coat=0.4)
    a = relief(["Italy"], lo, la, k, 0.075, gd, None, (0, y0, 0.05), 0.10)
    n2_ = set(bpy.data.objects)
    b = relief(WEST, lo, la, k, 0.070, gd, None, (0, y0, 0.05), 0.4)
    clip(set(bpy.data.objects) - n0, 2.32, 1.47)
    up = lambda f, t: ease(min(1, max(0, (f - t) / 9)), "back")  # noqa: E731
    anim(a, "location", lambda f: (0, y0, -0.06 + 0.11 * up(f, f2)), 1, None)
    L = sorted((o for o in set(bpy.data.objects) - n2_ if o.type == "MESH" and len(o.data.vertices)), key=lambda o: math.hypot(o.data.vertices[0].co.x - 0.1, o.data.vertices[0].co.y + 0.3))
    for i, o in enumerate(L):
        t = f3 + min(26, 2 * i)
        anim(o, "location", lambda f, t=t: (0, 0, -0.11 + 0.11 * up(f, t)), 1, None)
    rm = empty(((12.5 - lo) * c * k, y0 + (41.9 - la) * k, 0.10), "RomeP")
    lathe([(0.0, 0.0), (0.012, 0.0), (0.012, 0.16), (0.05, 0.20), (0.058, 0.26), (0.0, 0.32)], (0, 0, 0), M("PinR", (0.86, 0.06, 0.06), 0.3, coat=0.5), (0, 0, 0), rm, 20)
    x, y, z = rm.location
    anim(rm, "location", lambda f: (x, y, z + 0.8 * (1 - ease(min(1, max(0, (f - f1 + 5) / 8)), "in")) + 0.03 * S2(f, f2, f2 + 8)), 1, None)
    show(rm, max(1, f1 - 5))
    for o in rm.children:
        show(o, max(1, f1 - 5))
    t_ = text("ROME", (x + 0.14, y - 0.02, z + 0.24), 0.15, M("LblW", (0.95, 0.93, 0.88), 0.5), (55, 0, 0), ext=0.006, align="LEFT")
    pop(t_, f1 + 4, 7)
    A = constantine()
    pd_ = ((0.36, 0.56, 1.02), 1.0, (0.3, 0.9, -0.5), (0, 0, -1))
    act(A, N, (-1.15, 1.95), 8, [(1, "chest"), (f1, pd_), (f3 + 4, "present")], [(1, "down"), (f3 + 6, "present")], look=lambda f: (lerp((0.9, 1.6, 1.6), (0.1, 0.0, 0.1), S2(f, f1 - 12, f1 - 2)), 0.9), start=4)
    B = pope()
    act(B, N, (1.10, 1.95), -10, [(1, "waist"), (f3 + 10, "chest")], [(1, "waist"), (f3 + 10, "present")], look=lambda f: (lerp((-1.1, 1.6, 1.6), (0.1, 0.0, 0.1), S2(f, f1 - 4, f1 + 6)), 0.9), start=8)
    light("AREA", (0, -1.6, 4.2), 120, 1.6, (1.0, 0.92, 0.78), (0, 0.2, 0))
    cam([(1, (0.3, -2.9, 2.2), (0, 1.6, 1.30)), (f1, (0.2, -2.3, 2.2), (0.05, 0.8, 0.80)), (f2 + 8, (0.1, -2.1, 2.3), (0.05, 0.5, 0.58)), (N, (0, -3.3, 3.2), (0, 0.8, 0.70))], 27, "s")


@sc("n6")
def n6(N):
    """he waves the paper; three kings step back with their hands up"""
    chapel(N, 0.30)
    f1 = fr("waved") - 4
    sd = ((0.36, 0.46, 1.62), 1.0, (0.1, 0.3, 0.95), (-0.5, 0.8, 0.1))
    P = pope()
    act(P, N, (-1.10, 0.75), 64, [(1, "hold"), (f1, sd)], [(1, "waist"), (f1, "point")], look=lambda f: ((1.6, 1.0, 1.6), 0.95), start=4)
    e = scroll5(None, (0, 0, 0), 0.44, 0.60)
    held(e, "R", (-1.10, 0.75), 64, [(1, "hold"), (f1, sd)], lambda f: (0.05 - 0.30 * S2(f, f1 - 12, f1), -0.10, 0.10 + 0.14 * S2(f, f1 - 12, f1)), lambda f: (-6, 16 * math.sin(f * 0.50) * S2(f, f1 - 4, f1 + 4), 14))
    for k, (x, y, c, h) in enumerate(((0.95, 0.75, (0.14, 0.26, 0.52), (0.46, 0.28, 0.12)), (1.70, 1.15, (0.12, 0.38, 0.24), (0.12, 0.08, 0.05)), (1.35, 1.75, (0.56, 0.12, 0.12), (0.62, 0.60, 0.56)))):
        K = king(f"Kg{k}", c, h, ("full", "short", "full")[k] if False else "full")
        q = empty((0, 0, 0), "Bk")
        act(K, N, (x, y), -72 + 8 * k, [(1, "hips"), (f1 + 3 + 3 * k, "shrug")], [(1, "hips"), (f1 + 3 + 3 * k, "shrug")], look=lambda f: ((-0.8, 0.6, 1.85), 0.95), start=5 + 3 * k)
        K.ob.parent = q
        anim(q, "location", lambda f, k=k: (0.50 * S2(f, f1 + 2 + 3 * k, f1 + 20 + 3 * k), 0, 0), 1, None)
        anim(q, "rotation_euler", lambda f, k=k: (0, 0.05 * S2(f, f1 + 2 + 3 * k, f1 + 16 + 3 * k), 0), 1, None)
    cam([(1, (-0.1, -3.4, 1.5), (0.1, 1.0, 1.42)), (N, (0.2, -2.7, 1.45), (0.25, 1.0, 1.45))], 28, "s")


@sc("n7")
def n7(N):
    """1440: night, one candle, a scholar bends over the parchment; thunder"""
    f1 = fr("terrible") - 2
    inside(N, 0.16, (1.0, 0.86, 0.68))
    room(5.6, 5.4, 3.4, noise_mat("VlW", (0.42, 0.34, 0.25), (0.54, 0.45, 0.33), 1.0, 0.9, 0.1, 0.3, 9), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), M("VlC", (0.20, 0.14, 0.09), 0.9), None, -3.0)
    box((1.25, 0.10, 1.65), (-1.35, 2.36, 1.85), EM("NgtW", (0.05, 0.09, 0.22), 1.0), 0)
    fl = box((1.23, 0.10, 1.63), (-1.35, 2.35, 1.85), EM("NgtF", (0.74, 0.84, 1.0), 9.0), 0)
    fs = [(f1, f1 + 3), (f1 + 6, f1 + 9)]
    on = lambda f: any(a <= f < b for a, b in fs)  # noqa: E731
    anim(fl, "scale", lambda f: (1,) * 3 if on(f) else (0.001,) * 3, 1, None)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    for x in (-1.98, -1.35, -0.72):
        box((0.07, 0.14, 1.75), (x, 2.30, 1.85), wd, 0.01)
    for z in (1.0, 1.85, 2.70):
        box((1.36, 0.14, 0.07), (-1.35, 2.30, z), wd, 0.01)
    bl = light("AREA", (-1.3, 1.9, 2.2), 0, 1.2, (0.72, 0.84, 1.0), (0.2, 0, 1.0))
    anim(bl.data, "energy", lambda f: 420 if on(f) else 14, 1, None)
    r = random.Random(4)
    for z in (1.15, 1.75, 2.35):
        box((1.7, 0.34, 0.05), (1.40, 2.18, z), wd, 0.005)
        x = 0.62
        while x < 2.15:
            w, h = r.uniform(0.05, 0.11), r.uniform(0.28, 0.42)
            c = ((0.42, 0.14, 0.10), (0.22, 0.28, 0.20), (0.50, 0.36, 0.18), (0.18, 0.20, 0.34))[r.randrange(4)]
            box((w, 0.24, h), (x + w / 2, 2.16, z + 0.025 + h / 2), M(f"Bk{c}", c, 0.7), 0.006, (0, r.uniform(-3, 3), 0))
            x += w + 0.008
    desk((0.05, 0.1, 0), 0, 2.0, 0.95, 0.80, wd)
    chair5((0.05, 1.05, 0), 0) if False else None
    P = CA.gent("Valla", (70, 26, 34), (52, 30, 30), (0.20, 0.12, 0.12), wig=False, hat=None, trim=(96, 60, 40), plain=True, hair=(0.20, 0.13, 0.08), seed=77, look=dict(nose=1.1, chin=0.4, cheeks=-0.2, long=0.3, brow=0.4))
    hat(P, "beret", (0.36, 0.08, 0.10), None)
    act(P, N, (0.05, 0.82), 0, [(1, "table"), (f1 - 30, ((0.05, 0.50, 1.00), 1.0, (-0.1, 1.0, -0.4), (0, 0, -1)))], [(1, "table"), (f1 - 6, "chin")], look=lambda f: (lerp((0.05, 0.05, 0.85), (0.2, -3, 1.45), S2(f, f1 - 4, f1 + 6)), 0.95), start=4)
    e = scroll5(None, (0.05, 0.02, 0.835), 0.62, 0.84)
    e.rotation_euler = (math.radians(-86), 0, math.radians(3))
    candle5((-0.62, 0.10, 0.80), 0.24, None, 34, N)
    candle5((0.78, 0.22, 0.80), 0.16, None, 16, N)
    q = root((0.62, -0.10, 0.80), 0)
    lathe([(0.0, 0), (0.05, 0), (0.055, 0.03), (0.035, 0.06), (0.025, 0.075), (0.0, 0.075)], (0, 0, 0), M("InkP", (0.10, 0.12, 0.20), 0.15, coat=0.8), (0, 0, 0), q, 24)
    f_ = crv([(0, 0, 0.05), (0.05, 0.0, 0.20), (0.13, 0.0, 0.34)], 6)
    V = []
    for i, p in enumerate(f_):
        w = 0.030 * math.sin(math.pi * min(1, i / (len(f_) - 1) * 0.95 + 0.05)) if i > 3 else 0.003
        V += [(p[0] - w * 0.9, p[1], p[2] + w * 0.4), (p[0] + w * 0.9, p[1], p[2] - w * 0.4)]
    mesh("Fth", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(f_) - 1)], M("FthW", (0.95, 0.94, 0.90), 0.8), parent=q, solid=0.003)
    light("AREA", (1.4, -2.0, 2.4), 16, 1.0, (0.70, 0.80, 1.0), (0, 0.4, 1.1))
    cam([(1, (1.0, -3.2, 1.9), (0.0, 0.5, 1.20)), (f1 - 10, (0.35, -1.7, 1.62), (0.05, 0.5, 1.18)), (N, (0.12, -1.15, 1.52), (0.05, 0.6, 1.36))], 29, "s")
    shake(f1, 14, 0.012)


SCENES = SC
