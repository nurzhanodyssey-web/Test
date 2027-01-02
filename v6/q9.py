"""Props for "zero" and for space: atoms, accelerator, clocks, eyes, planets, rocket, aliens"""
from q8 import *  # noqa: F401,F403
import k5
import k6
import kit3
import pr2
import pr4
import pr5
import s2
import x6
from q8 import (Vector, arc6, box, bpy, clone, cyl, empty, glass6, goldm, hide, ink, key, link, mat6, math, mesh, np, random, say, sphere, torus, track, tube)  # noqa: F401
from q7 import DAY6, boxset, mood  # noqa: F401
from mathutils import Quaternion

DARK6 = dict(hor=(0.050, 0.060, 0.115), top=(0.030, 0.045, 0.105), amb=0.22, ambc=(0.55, 0.65, 1.0), sun=0.0, sunc=(1.0, 0.9, 0.8))
SPACE6 = dict(hor=(0.035, 0.040, 0.095), top=(0.018, 0.022, 0.060), amb=0.16, ambc=(0.60, 0.68, 1.0), sun=4.2, sunc=(1.0, 0.95, 0.88))
SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu "
       "Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()


def cuts(seq, floor=None):
    """world that changes at hard cuts: [(first frame, mood dict, floor seen?), ...]"""
    K = []
    for i, (f, d, _) in enumerate(seq):
        if i:
            K.append((f - 1, seq[i - 1][1]))
        K.append((f, d))
    mood(K)
    w = bpy.context.scene.world
    for c in kit3.fcurves(w.node_tree):
        for p in c.keyframe_points:
            p.interpolation = "LINEAR"
    if floor:
        key(floor, "hide_render", [(f if i else -20, not s, "CONSTANT") for i, (f, _, s) in enumerate(seq)])


# ------------------------------------------------------------------ atoms
def balls8(P, r, kinds, cols, name="Balls", seg=(20, 12), parent=None):
    """many small balls as one mesh; kinds[i] = number of the material"""
    U = [(math.sin(math.pi * i / seg[1]) * math.cos(2 * math.pi * j / seg[0]), math.sin(math.pi * i / seg[1]) * math.sin(2 * math.pi * j / seg[0]), math.cos(math.pi * i / seg[1])) for i in range(seg[1] + 1) for j in range(seg[0])]
    U = np.array(U) * r
    Q = [(i * seg[0] + j, (i + 1) * seg[0] + j, (i + 1) * seg[0] + (j + 1) % seg[0], i * seg[0] + (j + 1) % seg[0]) for i in range(seg[1]) for j in range(seg[0])]
    Q = np.array(Q)
    V = np.concatenate([U + np.array(p) for p in P])
    F = np.concatenate([Q + k * len(U) for k in range(len(P))])
    me = bpy.data.meshes.new(name)
    me.from_pydata(V.tolist(), [], F.tolist())
    for m in cols:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", np.repeat(np.array(kinds, np.int32), len(Q)))
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    o = link(bpy.data.objects.new(name, me))
    if parent:
        o.parent = parent
    return o


def nucmats(em=0.12):
    out = []
    for nm, c, e in (("Proton8", (1.0, 0.44, 0.06), (1.0, 0.36, 0.04)), ("Neutron8", (0.80, 0.86, 0.98), (0.55, 0.70, 1.0))):
        m = bpy.data.materials.get(nm)
        if m is None:
            m = mat6(nm, c, 0.24, 0.5, coat=0.5)
            b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            b.inputs["Emission Color"].default_value = (*kit3.srgb(e), 1)
            b.inputs["Emission Strength"].default_value = em
        out.append(m)
    return out


def atom8(loc, s, N, parent=None, dark=True, lamp=90, shells=None, f0=0, spin=1.0, n=294):
    """the heavy atom of the hook: a lump of balls and seven shells of electrons. dark=False = colours that are seen on white"""
    e = empty(loc, "Atom", parent)
    e.scale = (s,) * 3
    g = random.Random(4)
    fs = list(range(0, N + 3))
    P = s2.pack(n, 0.125)
    idx = list(range(n))
    g.shuffle(idx)
    G = 9
    for k in range(G):
        q = [i for i in range(n) if i % G == k]
        o = balls8([P[i] for i in q], 0.125, [0 if idx[i] < n * 0.4 else 1 for i in q], nucmats(), "Nuc", parent=e)
        ph = [g.uniform(0, 6.28) for _ in range(3)]
        x6.curves(o, "location", fs, [tuple(0.020 * math.sin(f * 0.55 + a) for a in ph) for f in fs])
    if lamp:
        kit3.light("POINT", (0, 0, 0), lamp * s * s, 0.5 * s, (1.0, 0.66, 0.34)).parent = e
    if dark:
        M3 = [bpy.data.materials.get(a) for a in ("OrbitLine", "Trail", "Electron")]
        if M3[0] is None:
            M3 = [s2.emi("OrbitLine", (0.34, 0.55, 0.95), 1.0, 0.38)[0], s2.emi("Trail", (0.30, 0.66, 1.0), 2.4, 0.75)[0], s2.emi("Electron", (0.62, 0.86, 1.0), 6.0)[0]]
    else:
        M3 = [bpy.data.materials.get(a) for a in ("OrbitLineW", "TrailW", "ElectronW")]
        if M3[0] is None:
            M3 = [s2.emi("OrbitLineW", (0.12, 0.24, 0.56), 0.7, 0.75)[0], s2.emi("TrailW", (0.03, 0.26, 0.85), 0.9, 1.0)[0], s2.emi("ElectronW", (0.02, 0.30, 0.95), 1.1)[0]]
    k = 0
    for si, (m, rad) in enumerate(shells or s2.SHELLS):
        parts = max(1, math.ceil(m / 8))
        for j in range(parts):
            c = m // parts + (j < m % parts)
            sg = 1 if k % 2 else -1
            o = s2.ring(c, rad, M3, k, sg)
            o.parent = e
            ax = Vector((math.sin(k * 2.399), 0.35 * math.cos(k * 1.7), math.cos(k * 2.399))).normalized()
            tilt = Quaternion(ax, math.radians(28 + 54 * ((k * 0.618) % 1)))
            w = sg * (0.115 - 0.010 * si) * spin
            a0 = g.uniform(0, 6.28)
            Q, last = [], None
            for f in fs:
                q = tilt @ Quaternion((0, 1, 0), a0 + w * f)
                if last is not None and q.dot(last) < 0:
                    q.negate()
                last = q
                Q.append(tuple(q))
            x6.curves(o, "rotation_quaternion", fs, Q)
            k += 1
    return e


def specks8(box_=((-16, 16), (-15, 22), (-10, 10)), n=420, seed=4, hole=2.0, s=(0.006, 0.020), col=(0.65, 0.78, 1.0), e=1.6):
    """dust that gives a flight in the dark its depth"""
    r = random.Random(seed)
    V, F = [], []
    for _ in range(n):
        p = np.array([r.uniform(*b) for b in box_])
        if np.linalg.norm(p) < hole:
            continue
        q, o = r.uniform(*s), len(V)
        V += [tuple(p + q * np.array(v)) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        F += [(o, o + 2, o + 4), (o + 2, o + 1, o + 4), (o + 1, o + 3, o + 4), (o + 3, o, o + 4), (o + 2, o, o + 5), (o + 1, o + 2, o + 5), (o + 3, o + 1, o + 5), (o, o + 3, o + 5)]
    return mesh("Specks", V, F, x6.emit6(f"Speck{col}{e}", col, e))


def table118(loc, cw=1.15, lit=None, N=100, f0=0, parent=None):
    """periodic table as a wall of tiles; the last one lights up at the frame lit. Returns (root, place of the last tile)"""
    e = empty(loc, "Table118", parent)
    COL = [mat6("PtA", (0.10, 0.20, 0.42), 0.35, 0.5, coat=0.4), mat6("PtB", (0.11, 0.32, 0.38), 0.35, 0.5, coat=0.4), mat6("PtC", (0.28, 0.17, 0.42), 0.35, 0.5, coat=0.4), mat6("PtD", (0.38, 0.20, 0.26), 0.35, 0.5, coat=0.4)]
    tx = x6.emit6("PtT", (0.72, 0.84, 1.0), 1.1)
    pos = {}
    for z in range(1, 119):
        if z == 1:
            r, c = 1, 1
        elif z == 2:
            r, c = 1, 18
        elif z <= 10:
            r, c = 2, (z - 2 if z <= 4 else z + 8)
        elif z <= 18:
            r, c = 3, (z - 10 if z <= 12 else z)
        elif z <= 36:
            r, c = 4, z - 18
        elif z <= 54:
            r, c = 5, z - 36
        elif z <= 86:
            r, c = (6, z - 54) if z <= 56 else (8.35, z - 53) if z <= 70 else (6, z - 68)
        else:
            r, c = (7, z - 86) if z <= 88 else (9.35, z - 85) if z <= 102 else (7, z - 100)
        pos[z] = ((c - 9.5) * cw, 0, (4.5 - r) * cw)
    for m in range(4):
        it = [(*p, cw * 0.91, 0.16, cw * 0.91, 0) for z, p in pos.items() if z < 118 and ((0 if p[0] < -7 * cw else 3 if z > 102 else 2 if p[2] < -3.4 * cw else 1 if p[0] < 3 * cw else 0)) == m]
        if it:
            boxset(it, [COL[m]], "Tiles", e)
    for z, p in pos.items():
        if z < 118:
            say(SYM[z - 1], (p[0], -0.085, p[2] - 0.20 * cw), 0.40 * cw, tx, depth=0.012, parent=e)
    gm = mat6("OgT", (0.98, 0.66, 0.10), 0.28, 0.6, coat=0.5)
    b = next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = (*kit3.srgb((1.0, 0.52, 0.04)), 1)
    if lit:
        for f, v in ((lit - 2, 0.0), (lit + 3, 1.5), (lit + 18, 0.6)):
            b.inputs["Emission Strength"].default_value = v
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    p = pos[118]
    t = empty(p, "Og", e)
    box((cw * 0.95, 0.20, cw * 0.95), (0, 0, 0), gm, 0.02, parent=t)
    say("Og", (0, -0.105, -0.20 * cw), 0.46 * cw, ink(), depth=0.03, parent=t)
    say("118", (-0.24 * cw, -0.105, 0.26 * cw), 0.17 * cw, ink(), depth=0.02, parent=t)
    if lit:
        key(t, "scale", [(lit - 1, (1, 1, 1), "QUAD_OUT"), (lit + 4, (1.45, 2.2, 1.45), "SINE_IN_OUT"), (lit + 16, (1.25, 1.8, 1.25))])
    return e, Vector(loc) + Vector(p)


def hc8(p):
    """middle of the head and place of the left eye, for any kind of person"""
    h0, _, eL, _ = p._head()
    return Vector((0, h0[1] + 0.006, eL[2])), eL


def spin8(p, prof, mat, o, name, sy=1.0, n=56):
    V = [(o[0] + r * math.sin(2 * math.pi * j / n), o[1] - r * sy * math.cos(2 * math.pi * j / n), o[2] + z) for r, z in prof for j in range(n)]
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)]
    return p._mesh(name, np.array(V), F, bone="head", mats=[mat])


def hardhat(p, col=(0.98, 0.74, 0.06)):
    """builder's helmet"""
    c, _ = hc8(p)
    o = np.array(c) + np.array([0, 0.008, 0.0])
    m = mat6(f"HardH{col}", col, 0.25, 0.5, coat=0.5)
    spin8(p, [(0.001, 0.170), (0.020, 0.169), (0.042, 0.164), (0.064, 0.152), (0.082, 0.134), (0.096, 0.110), (0.104, 0.084), (0.106, 0.068), (0.126, 0.062), (0.131, 0.056), (0.126, 0.051), (0.100, 0.056)], m, o, "hardhat", 1.14)
    return p


def scaffold8(w, d, h, lv=3, parent=None, loc=(0, 0, 0)):
    """builders' frame around something: poles, planks, braces"""
    e = empty(loc, "Scaf", parent)
    st, pl = mat6("ScfS", (0.70, 0.73, 0.78), 0.3, 0.6, metal=0.8), kit3.noise_mat("ScfP", (0.62, 0.44, 0.24), (0.78, 0.60, 0.36), 6, 0.8)
    for x in (-w / 2, 0, w / 2):
        for y in (-d / 2, d / 2):
            if y < 0 and x == 0:
                continue
            cyl(0.022, h, (x, y, h / 2), st, parent=e, n=12)
    for k in range(1, lv + 1):
        z = h * k / (lv + 0.35)
        for y in (-d / 2, d / 2):
            cyl(0.016, w + 0.2, (0, y, z), st, (0, 90, 0), e, 10)
        for x in (-w / 2, w / 2):
            cyl(0.016, d + 0.2, (x, 0, z), st, (90, 0, 0), e, 10)
            box((0.34, d + 0.1, 0.025), (x + (0.17 if x > 0 else -0.17), 0, z + 0.02), pl, 0.004, parent=e)
        box((w + 0.1, 0.34, 0.025), (0, d / 2 + 0.17, z + 0.02), pl, 0.004, parent=e)
    return e


def shelf8(loc, gap=None, w=3.6, rows=4, seed=1, rz=0, parent=None):
    """supermarket shelf; gap = (row, x, width) stays empty"""
    e = empty(loc, "Shelf8", parent)
    e.rotation_euler.z = math.radians(rz)
    wh, rd = mat6("ShW", (0.94, 0.95, 0.96), 0.35, 0.4), mat6("ShR", (0.90, 0.16, 0.14), 0.4, 0.4)
    dz = 0.52
    it = [(0, 0.24, 1.12, w, 0.04, 2.24, 0)] + [(s * w / 2, 0, 1.12, 0.05, 0.52, 2.24, 0) for s in (-1, 1)]
    for r in range(rows + 1):
        it.append((0, 0, 0.10 + r * dz, w, 0.50, 0.035, 0))
        if r < rows:
            it.append((0, -0.26, 0.10 + r * dz, w, 0.02, 0.075, 1))
    boxset(it, [wh, rd], "Rack", e)
    g = random.Random(seed)
    C = [mat6(f"Pk{i}", c, 0.45, 0.4, coat=0.2) for i, c in enumerate(((0.95, 0.72, 0.10), (0.12, 0.50, 0.86), (0.16, 0.66, 0.36), (0.94, 0.38, 0.16), (0.62, 0.24, 0.70), (0.96, 0.94, 0.90), (0.92, 0.18, 0.34)))]
    it, can = [], []
    for r in range(rows):
        x = -w / 2 + 0.10
        while x < w / 2 - 0.2:
            bw, bh, c, kind, m = g.uniform(0.15, 0.26), g.uniform(0.24, 0.42), g.randrange(7), g.random() < 0.35, g.randint(2, 4)
            for _ in range(m):
                if x + bw > w / 2 - 0.05:
                    break
                if gap and r == gap[0] and abs(x + bw / 2 - gap[1]) < gap[2] / 2 + bw / 2:
                    x += bw + 0.015
                    continue
                z = 0.118 + r * dz
                if kind:
                    can.append((x + bw / 2, -0.06, z, bw / 2, bh * 0.72, c))
                else:
                    it.append((x + bw / 2, -0.02, z + bh / 2, bw, 0.30, bh, c))
                    it.append((x + bw / 2, -0.172, z + bh * 0.55, bw * 0.72, 0.006, bh * 0.35, (c + 3) % 7))
                x += bw + 0.015
    boxset(it, C, "Goods", e)
    for x, y, z, r_, h, c in can:
        cyl(r_ * 0.95, h, (x, y, z), C[c], parent=e, n=24, bevel=0.01, origin="b")
        cyl(r_ * 0.96, h * 0.45, (x, y, z + h * 0.28), C[(c + 2) % 7], parent=e, n=24, origin="b")
    for r in range(rows):
        for k in range(7):
            box((0.13, 0.008, 0.055), (-w / 2 + 0.28 + k * 0.52, -0.274, 0.10 + r * dz), mat6("TagW", (0.97, 0.95, 0.88), 0.8), 0, parent=e)
    return e


def cyclotron(loc, N, parent=None, on=(0, 9999), s=1.0):
    """two big round magnets in a yoke; glowing track in the gap, the beam leaves towards +x at the height 1.50 * s"""
    e = empty(loc, "Cyclo", parent)
    e.scale = (s,) * 3
    bl, yl, st = mat6("CyB", (0.10, 0.32, 0.62), 0.35, 0.5, coat=0.3), mat6("CyY", (0.98, 0.74, 0.08), 0.4, 0.4, coat=0.3), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
    for z, sg in ((0.72, 1), (2.28, -1)):
        cyl(1.75, 0.72, (0, 0, z), bl, parent=e, n=96, bevel=0.05)
        cyl(1.50, 0.20, (0, 0, z + sg * 0.44), st, parent=e, n=96, bevel=0.03)
        torus(1.77, 0.045, (0, 0, z + 0.20), yl, (0, 0, 0), e, 96)
        torus(1.77, 0.045, (0, 0, z - 0.20), yl, (0, 0, 0), e, 96)
    box((1.9, 0.72, 3.5), (0, 1.95, 1.55), bl, 0.05, parent=e)
    box((1.9, 2.9, 0.42), (0, 0.85, 2.92), bl, 0.05, parent=e)
    box((1.9, 2.9, 0.36), (0, 0.85, 0.18), bl, 0.05, parent=e)
    for x in (-0.6, 0.6):
        box((0.12, 2.92, 0.44), (x, 0.85, 2.92), yl, 0.02, parent=e)
        tube([(x, 1.55, 3.05), (x, 1.2, 3.5), (x * 1.6, 0.4, 3.6), (x * 2.2, -0.4, 3.3), (x * 2.2, -0.9, 2.6)], 0.05, mat6("FmD", (0.12, 0.13, 0.15), 0.5), e, 12)
    P = [((0.25 + 1.20 * u) * math.cos(u * 2 * math.pi * 6), (0.25 + 1.20 * u) * math.sin(u * 2 * math.pi * 6), 1.50) for u in np.linspace(0, 1, 400)]
    sp = tube(P, 0.010, x6.emit6("CyT", (0.20, 0.60, 1.0), 2.2), e, 6)
    hide(sp, *on)
    bm = x6.emit6("CyP", (0.45, 0.80, 1.0), 6.0)
    fs = list(range(0, N + 3))
    for k in range(10):
        o = sphere(0.055, (0, 0, 0), bm, e, 14)

        def at(f, k=k):
            u = ((f * 0.022 + k / 10) % 1.0)
            v = u ** 0.6
            return ((0.25 + 1.20 * v) * math.cos(v * 2 * math.pi * 6), (0.25 + 1.20 * v) * math.sin(v * 2 * math.pi * 6), 1.50)
        x6.curves(o, "location", fs, [at(f) for f in fs])
        hide(o, *on)
    return e


def russiaflag(loc, h, w, N, parent=None):
    W, B, Rr = mat6("RuW", (0.96, 0.96, 0.96), 0.8), mat6("RuB", (0.05, 0.22, 0.62), 0.8), mat6("RuR", (0.82, 0.08, 0.10), 0.8)
    from p6 import flag6
    return flag6(loc, h, w, w * 0.66, lambda u, v: min(2, int(v * 3)), [W, B, Rr], N, parent)


def beam8(x0, x1, y, z, f0, f1, N, rate=1.0, r=0.045, v=0.35, col=(0.20, 0.55, 1.0), spread=0.02, seed=1, glow=2.5, parent=None, n=None):
    """a stream of little atoms that fly along x; each with a short tail"""
    g = random.Random(seed)
    m, t = x6.emit6(f"Bm{col}", col, glow), x6.emit6(f"BmT{col}", tuple(0.5 + 0.5 * c for c in col), glow * 0.6)
    T_ = abs(x1 - x0) / v
    k = max(3, int(T_ * rate)) if n is None else n
    fs = list(range(0, N + 3))
    sg = 1 if x1 > x0 else -1
    for i in range(k):
        e = empty((0, 0, 0), "Bm", parent)
        o = sphere(r, (0, 0, 0), m, e, 16)
        q = mesh("Tail", [(-sg * r * 9, 0, 0), (0, r * 0.7, 0), (0, 0, r * 0.7), (0, -r * 0.7, 0), (0, 0, -r * 0.7)], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1)], t, parent=e)
        o.visible_shadow = q.visible_shadow = False
        a, b, ph = g.uniform(-spread, spread), g.uniform(-spread, spread), i / k

        def at(f):
            u = ((f - f0) / T_ + ph) % 1.0
            return (x0 + (x1 - x0) * u, y + a, z + b)
        P = [at(f) for f in fs]
        x6.curves(e, "location", fs, P)
        S_ = [1.0 if f0 <= f <= f1 else 0.001 for f in fs]
        for j in range(1, len(fs)):                                            # the jump back to the start is not seen
            if abs(P[j][0] - P[j - 1][0]) > abs(x1 - x0) * 0.5:
                S_[j] = 0.001
                S_[j - 1] = 0.001
        x6.curves(e, "scale", fs, [(s,) * 3 for s in S_])


def beard8(p, f0, f1, L_=0.85, col=(0.80, 0.78, 0.74), N=100):
    """a beard that grows between the two frames"""
    c, eL = hc8(p)
    ch = p.chin() if hasattr(p, "chin") and callable(p.chin) else None
    z0 = eL[2] - 0.055
    n, m = 20, 16
    V, W = [], []
    for j in range(m + 1):
        v = j / m
        for i in range(n + 1):
            a = math.radians(-82 + 164 * i / n)
            k = math.cos(a)
            x = 0.074 * math.sin(a) * (1 - 0.25 * v)
            y = c[1] - 0.030 - 0.072 * k
            side = abs(math.sin(a)) ** 3
            z = z0 - 0.020 - 0.045 * k * 0.6 + 0.045 * side
            V.append((x, y - 0.012 * v, z - v * 0.045 * (0.35 + k)))
            q = v * (0.10 + 0.90 * k ** 0.7)
            W.append((x * (1 + 0.5 * v * k) * (1 - 0.55 * v ** 3) + 0.010 * math.sin(i * 1.9 + v * 9) * v, y - 0.055 * math.sin(math.pi * min(1, v * 1.3)) - 0.020 * v, z - q * L_ + 0.012 * math.sin(i * 2.3) * v))
    del ch
    F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(m) for i in range(n)]
    o = p._mesh("beard", np.array(V), F, bone="head", mats=[kit3.noise_mat(f"Brd{col}", tuple(x * 0.72 for x in col), col, 60, 0.9, 0.2, 0.9, 90, dist=0.004)])
    names = {g.name for g in o.vertex_groups}
    chest = next((b for b in ("spine_03", "spine03", "spine.003", "spine_02", "chest", "spine02", "Spine1", "spine") if b in {x.name for x in p.ob.data.bones}), None)
    if chest and "head" in names:                                              # the tip hangs on the chest, so that it does not swing through the body
        gh, gc = o.vertex_groups["head"], o.vertex_groups.new(name=chest)
        for j in range(m + 1):
            q = min(1.0, max(0.0, (j / m - 0.15) / 0.5))
            ids = [j * (n + 1) + i for i in range(n + 1)]
            gh.add(ids, 1 - q, "REPLACE")
            gc.add(ids, q, "REPLACE")
    else:
        print("beard8: bones", sorted(names), [x.name for x in p.ob.data.bones][:60])
    o.shape_key_add(name="Basis", from_mix=False)
    k = o.shape_key_add(name="grow", from_mix=False)
    B = np.array([tuple(v.co) for v in o.data.vertices])
    k.data.foreach_set("co", (B + np.array(W) - np.array(V)).astype(np.float32).ravel())
    fs = list(range(0, N + 3))
    x6.curves(k, "value", fs, [0.0 if f <= f0 else min(1.0, ((f - f0) / (f1 - f0)) ** 0.9) for f in fs])
    md = o.modifiers.new("S", "SOLIDIFY")
    md.thickness, md.offset = 0.022, -1
    return o


def calendar8(loc, flips, parent=None, s=1.0, head="MONTH", labels=("1", "2", "3", "4")):
    """wall calendar on a stand; at every frame in flips the front page tears off and flies away"""
    e = empty(loc, "Calen", parent)
    e.scale = (s,) * 3
    pa, rd = mat6("CalP", (0.98, 0.98, 0.96), 0.8), mat6("CalR", (0.90, 0.14, 0.14), 0.5)
    box((1.56, 0.10, 1.90), (0, 0.06, 0.98), mat6("CalB", (0.20, 0.22, 0.28), 0.5), 0.03, parent=e)
    for x in (-0.5, 0.5):
        torus(0.07, 0.016, (x, -0.01, 1.90), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), (0, 90, 0), e, 24, 8)
    n = len(labels)
    for i, t in enumerate(labels):
        q = empty((0, -0.022 * (n - i) - 0.004, 1.86), "Page", e)
        box((1.44, 0.008, 1.72), (0, 0, -0.88), pa, 0, parent=q)
        box((1.44, 0.010, 0.40), (0, -0.001, -0.22), rd, 0, parent=q)
        say(head, (0, -0.007, -0.30), 0.20, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.003, parent=q)
        say(t, (0, -0.007, -1.48), 0.98, ink(), depth=0.003, parent=q)
        if i < len(flips):
            f = flips[i]
            g = random.Random(i + 3)
            z = -0.022 * (n - i) - 0.004
            fs = list(range(round(f) - 1, round(f) + 30))
            sx = g.choice((-1, 1)) * g.uniform(1.6, 2.6)
            x6.curves(q, "location", fs, [(sx * ((k - f) / 24) ** 1.3 if k > f else 0, z - 3.0 * max(0, (k - f) / 24), 1.86 + (2.2 * ((k - f) / 24) - 2.3 * ((k - f) / 24) ** 2 if k > f else 0)) for k in fs])
            x6.curves(q, "rotation_euler", fs, [((-1.9 - i) * max(0, k - f) / 16, 0.7 * max(0, k - f) / 24 * (-1) ** i, 1.1 * max(0, k - f) / 24) for k in fs])
            hide(q, None, round(f) + 28)
    return e


def stopwatch8(loc, r=1.0, hand=None, N=100, parent=None, press=None):
    """stopwatch facing -y; hand = fn(frame) -> turns"""
    e = empty(loc, "Watch8", parent)
    e.scale = (r,) * 3
    st, wh = mat6("WtS", (0.80, 0.82, 0.86), 0.30, 0.6, metal=0.85), mat6("WtF", (0.98, 0.98, 0.97), 0.5)
    kit3.lathe([(0.001, 0.16), (0.80, 0.16), (0.98, 0.10), (1.02, 0.0), (1.02, -0.08), (0.97, -0.15), (0.90, -0.15), (0.90, -0.10), (0.001, -0.10)], (0, 0, 0), st, (-90, 0, 0), e, 96)
    cyl(0.895, 0.01, (0, -0.105, 0), wh, (90, 0, 0), e, 96)
    it = []
    for k in range(60):
        a = 2 * math.pi * k / 60
        L_ = 0.12 if k % 5 == 0 else 0.055
        it.append(((0.84 - L_ / 2) * math.sin(a), -0.114, (0.84 - L_ / 2) * math.cos(a), 0.022 if k % 5 == 0 else 0.010, 0.008, L_, 0, math.degrees(a)))
    boxset(it, [ink()], "Ticks", e)
    for k in range(12):
        a = 2 * math.pi * k / 12
        say(str(60 if k == 0 else 5 * k), (0.62 * math.sin(a), -0.112, 0.62 * math.cos(a) - 0.045), 0.10, ink(), depth=0.006, parent=e)
    h = empty((0, -0.13, 0), "Hand", e)
    box((0.026, 0.012, 0.92), (0, 0, 0.32), mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3), 0.004, parent=h)
    cyl(0.055, 0.03, (0, 0, 0), mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3), (90, 0, 0), h, 32)
    if hand:
        fs = list(range(0, N + 3))
        x6.curves(h, "rotation_euler", fs, [(0, 2 * math.pi * hand(f), 0) for f in fs])
    cyl(0.10, 0.16, (0, 0.0, 1.08), st, parent=e, n=32)
    b = cyl(0.16, 0.13, (0, 0.0, 1.24), st, parent=e, n=40, bevel=0.02)
    if press:
        key(b, "location", [(press - 3, (0, 0, 1.24), "QUAD_IN"), (press, (0, 0, 1.18), "SINE_OUT"), (press + 8, (0, 0, 1.24))])
    for a in (-40, 40):
        q = math.radians(a)
        cyl(0.07, 0.16, (1.10 * math.sin(q), 0, 1.10 * math.cos(q)), st, (0, a, 0), e, 28, bevel=0.015)
    torus(0.19, 0.028, (0, 0, 1.42), st, (90, 0, 0), e, 40, 10)
    return e


def grave8(loc, text, sub="", s=1.0, rz=0, parent=None):
    e = empty(loc, "Grave", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    m = kit3.noise_mat("GrvS", (0.52, 0.54, 0.57), (0.68, 0.70, 0.72), 5, 0.85, 0.2, 0.4, 24, dist=0.01)
    n = 24
    P = [(-0.36, 0.0), (0.36, 0.0), (0.36, 0.62)] + [(0.36 * math.cos(math.pi * i / n), 0.62 + 0.36 * math.sin(math.pi * i / n)) for i in range(1, n)] + [(-0.36, 0.62)]
    V = [(x, y, z) for y in (-0.08, 0.08) for x, z in P]
    k = len(P)
    mesh("Slab", V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, parent=e, smooth=False, bevel=0.018)
    box((0.92, 0.34, 0.09), (0, 0, 0.045), m, 0.02, parent=e)
    dk = mat6("GrvT", (0.16, 0.17, 0.20), 0.8)
    say(text, (0, -0.083, 0.50), 0.30, dk, depth=0.008, parent=e)
    if sub:
        say(sub, (0, -0.083, 0.30), 0.10, dk, depth=0.008, parent=e)
    return e


def eye8(loc, r=1.0, close=None, N=100, look=None, iris=(0.20, 0.52, 0.80), skin=(0.93, 0.70, 0.56), parent=None, lash=True):
    """giant eye: ball, iris, two lids; close = fn(frame) 0..1"""
    e = empty(loc, "Eye8", parent)
    e.scale = (r,) * 3
    b = empty((0, 0, 0), "Ball", e)
    sphere(0.97, (0, 0, 0), mat6("EyeW8", (0.985, 0.98, 0.97), 0.10, 0.6, coat=0.8), b, 96)
    ir = kit3.noise_mat("Iris8", tuple(c * 0.55 for c in iris), tuple(min(1, c * 1.25) for c in iris), 9, 0.25, 0.5)

    def cap(r_, a0, a1, m, nm, n=72, k=10):
        V = [(r_ * math.sin(a0 + (a1 - a0) * i / k) * math.cos(2 * math.pi * j / n), -r_ * math.cos(a0 + (a1 - a0) * i / k), r_ * math.sin(a0 + (a1 - a0) * i / k) * math.sin(2 * math.pi * j / n)) for i in range(k + 1) for j in range(n)]
        mesh(nm, V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)], m, parent=b)
    cap(0.976, 0.0, 0.46, mat6("IrisR8", tuple(c * 0.28 for c in iris), 0.2, 0.5, coat=0.8), "Ring")
    cap(0.982, 0.0, 0.42, ir, "Iris")
    cap(0.988, 0.0, 0.20, mat6("EyeB7", (0.02, 0.02, 0.025), 0.06, 0.8), "Pupil")
    sphere(0.085, (0.20, -0.95, 0.24), x6.emit6("Gl8", (1, 1, 1), 1.6), b, 16, 1, 0.3, 1)
    fs = list(range(0, N + 3))
    if look:
        x6.curves(b, "rotation_euler", fs, [(math.radians(-look(f)[1]), 0, math.radians(look(f)[0])) for f in fs])
    sk = mat6(f"Lid{skin}", skin, 0.5, 0.35)
    for up in (1, -1):
        L = empty((0, 0, 0), "Lid", e)
        n, k = 48, 14
        V = []
        for i in range(k + 1):                                                 # shell from the front edge over the top to the back
            a = math.pi * i / k                                                # 0 = edge in front, pi = back
            for j in range(n + 1):
                t = math.pi * j / n                                            # across, pole to pole along x
                x, q = math.cos(t), math.sin(t)
                V.append((1.05 * x, -1.05 * q * math.cos(a), up * 1.05 * q * math.sin(a)))
        mesh("LidS", V, [(i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j) for i in range(k) for j in range(n)], sk, parent=L, solid=0.05)
        if lash:
            for j in range(9 if up > 0 else 7):
                t = math.radians(28 + 124 * j / (8 if up > 0 else 6))
                p0 = Vector((1.06 * math.cos(t), -1.06 * math.sin(t), 0.0))
                d = Vector((math.cos(t) * 0.9, -math.sin(t), up * 0.7)).normalized()
                ll = 0.30 if up > 0 else 0.16
                tube([tuple(p0), tuple(p0 + d * ll * 0.5 + Vector((0, 0, -up * 0.03))), tuple(p0 + d * ll + Vector((0, 0, up * 0.07)))], 0.022, mat6("Lash", (0.05, 0.035, 0.03), 0.6), L, 8, rs=[0.026, 0.018, 0.003])
        c = close or (lambda f: 0.0)
        o0 = 42 if up > 0 else 34                                              # open: degrees above / below the middle
        x6.curves(L, "rotation_euler", fs, [(-math.radians(up * (o0 - (o0 + (4 if up > 0 else -4)) * c(f))), 0, 0) for f in fs])
    return e


def flipnum(loc, seq, N, h=1.4, parent=None, mat=None, n=1, w=None, plate=(0.10, 0.11, 0.14)):
    """split-flap counter; seq = [(frame, text)]: the upper half falls and uncovers the next one"""
    e = empty(loc, "Flip", parent)
    W = w or h * 0.74 * n
    pl = mat6(f"Flp{plate}", plate, 0.35, 0.5, coat=0.3)
    box((W + 0.12, 0.10, h + 0.12), (0, 0.09, 0), mat6("FlpF", (0.86, 0.88, 0.91), 0.3, 0.5, metal=0.4), 0.03, parent=e)
    box((W, 0.04, h), (0, 0.02, 0), pl, 0.01, parent=e)
    m = mat or mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3)
    for i, (f, t) in enumerate(seq):
        o = say(t, (0, -0.004, -h * 0.34), h * 0.68, m, depth=0.01, parent=e)
        hide(o, f if i else None, seq[i + 1][0] if i + 1 < len(seq) else None)
        if i:
            q = empty((0, -0.02, 0), "Flap", e)
            box((W, 0.012, h / 2), (0, 0, h / 4), pl, 0.005, parent=q)
            key(q, "rotation_euler", [(f - 2, (0, 0, 0), "QUAD_IN"), (f + 3, (math.radians(178), 0, 0))])
            hide(q, f - 2, f + 4)
    box((W, 0.016, 0.012), (0, -0.014, 0), mat6("FmD", (0.12, 0.13, 0.15), 0.5), 0, parent=e)
    return e


# ------------------------------------------------------------------ space
def planetmat(kind):
    """drawn surfaces of planets; kind = neptune, mars, moon, venus, gas, ice, lava"""
    name = f"Pl_{kind}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    P = dict(neptune=((0.10, 0.28, 0.78), (0.22, 0.52, 0.95), 1.3, 7.0), mars=((0.50, 0.19, 0.09), (0.82, 0.42, 0.22), 2.2, 1.0), moon=((0.42, 0.42, 0.44), (0.78, 0.78, 0.78), 2.5, 1.0), venus=((0.78, 0.55, 0.24), (0.96, 0.82, 0.52), 1.5, 3.5), gas=((0.62, 0.40, 0.26), (0.95, 0.84, 0.68), 1.4, 9.0), ice=((0.58, 0.80, 0.90), (0.94, 0.98, 1.0), 2.0, 1.5), lava=((0.14, 0.06, 0.05), (0.96, 0.34, 0.05), 2.4, 1.0), green=((0.10, 0.34, 0.24), (0.40, 0.68, 0.42), 1.8, 2.0), violet=((0.30, 0.16, 0.50), (0.68, 0.48, 0.86), 1.5, 5.0))[kind]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N_, L = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.75 if kind not in ("neptune", "ice") else 0.45
    tc, mp, n1, rp = N_("ShaderNodeTexCoord"), N_("ShaderNodeMapping"), N_("ShaderNodeTexNoise"), N_("ShaderNodeValToRGB")
    mp.inputs["Scale"].default_value = (1, 1, P[3])
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value, n1.inputs["Distortion"].default_value = P[2], 9, 0.6
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], n1.inputs["Vector"])
    L(n1.outputs["Fac"], rp.inputs[0])
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.34, 0.66
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*kit3.srgb(P[0]), 1), (*kit3.srgb(P[1]), 1)
    L(rp.outputs[0], b.inputs["Base Color"])
    if kind in ("moon", "mars", "ice", "lava"):
        vo, bp, mx = N_("ShaderNodeTexVoronoi"), N_("ShaderNodeBump"), N_("ShaderNodeValToRGB")
        vo.inputs["Scale"].default_value = 5.0
        L(tc.outputs["Object"], vo.inputs["Vector"])
        mx.color_ramp.elements[0].position, mx.color_ramp.elements[1].position = 0.16, 0.30
        el = mx.color_ramp.elements.new(0.36)
        el.color = (0.6, 0.6, 0.6, 1)
        L(vo.outputs["Distance"], mx.inputs[0])
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.55, 0.05
        ad = N_("ShaderNodeMath")
        ad.operation = "ADD"
        L(mx.outputs[0], ad.inputs[0])
        L(n1.outputs["Fac"], ad.inputs[1])
        L(ad.outputs[0], bp.inputs["Height"])
        L(bp.outputs[0], b.inputs["Normal"])
    if kind == "lava":
        L(rp.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 0.7
    return m


def planet8(loc, r, kind, parent=None, rings=None, tilt=18, rim=None):
    e = empty(loc, f"Pl8{kind}", parent)
    e.scale = (r,) * 3
    e.rotation_euler = (0, math.radians(tilt), 0)
    me = bpy.data.meshes.get(f"PlM{kind}")
    if me is None:
        o = sphere(1.0, (0, 0, 0), planetmat(kind), e, 96)
        o.data.name = f"PlM{kind}"
    else:
        o = link(bpy.data.objects.new("PlS", me))
        o.parent = e
    if rings:
        n = 120
        V = [(q * math.cos(2 * math.pi * j / n), q * math.sin(2 * math.pi * j / n), 0) for q in (1.35, 1.72, 1.78, 2.15) for j in range(n)]
        m = mat6(f"Rng{rings}", rings, 0.8)
        mesh("Rings", V, [(a * n + j, (a + 1) * n + j, (a + 1) * n + (j + 1) % n, a * n + (j + 1) % n) for a in (0, 2) for j in range(n)], m, parent=e)
    if rim:
        a = sphere(1.03, (0, 0, 0), halo8(rim), e, 64)
        a.visible_shadow = False
    return e


def halo8(col):
    """thin shine of air around a planet: seen only at the edge"""
    name = f"Halo{col}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    N_, L = nt.nodes.new, nt.links.new
    lw, tr, em, mx, mr = N_("ShaderNodeLayerWeight"), N_("ShaderNodeBsdfTransparent"), N_("ShaderNodeEmission"), N_("ShaderNodeMixShader"), N_("ShaderNodeValToRGB")
    lw.inputs["Blend"].default_value = 0.5
    mr.color_ramp.elements[0].position, mr.color_ramp.elements[0].color = 0.45, (0, 0, 0, 1)
    mr.color_ramp.elements[1].position, mr.color_ramp.elements[1].color = 0.86, (0.62, 0.62, 0.62, 1)
    q = mr.color_ramp.elements.new(1.0)
    q.color = (0, 0, 0, 1)
    L(lw.outputs["Facing"], mr.inputs[0])
    L(mr.outputs[0], mx.inputs[0])
    em.inputs[0].default_value, em.inputs[1].default_value = (*kit3.srgb(col), 1), 0.9
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    L(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def helmet8(p, parent=True):
    """round glass helmet with a white collar"""
    c, _ = hc8(p)
    o = np.array(c)
    g = glass6("HelmG", (0.97, 0.985, 1.0), (0.66, 0.80, 0.95), 2.6, 0.7)
    R_ = 0.192
    spin8(p, [(0.002, R_)] + [(R_ * math.sin(a), R_ * math.cos(a)) for a in np.linspace(0.08, 2.35, 22)], g, o + np.array([0, -0.012, 0.030]), "helmet")
    z = 0.030 + R_ * math.cos(2.35)
    r = R_ * math.sin(2.35)
    spin8(p, [(r - 0.010, z + 0.022), (r + 0.016, z + 0.020), (r + 0.026, z + 0.002), (r + 0.022, z - 0.022), (r - 0.006, z - 0.030)], mat6("HelmW", (0.95, 0.95, 0.97), 0.3, 0.5, coat=0.4), o + np.array([0, -0.012, 0]), "hcollar")
    return p


def rocket8(loc, N, parent=None, s=1.0, burn=(0, 9999), col=(0.92, 0.14, 0.12)):
    """open rocket lying along +x: a seat in front, a seat behind; flame at -x"""
    e = empty(loc, "Rocket8", parent)
    e.scale = (s,) * 3
    rd, wh, dk = mat6(f"RkR{col}", col, 0.22, 0.6, coat=0.7), mat6("RkW", (0.95, 0.95, 0.97), 0.25, 0.5, coat=0.5), mat6("FmD", (0.12, 0.13, 0.15), 0.5)
    P = [(-1.75, 0.34), (-1.6, 0.44), (-1.1, 0.60), (-0.3, 0.68), (0.5, 0.66), (1.2, 0.52), (1.7, 0.33), (2.05, 0.14), (2.18, 0.0)]
    n = 56
    X_ = np.linspace(-1.75, 2.18, 64)
    Rr = np.interp(X_, [p[0] for p in P], [p[1] for p in P])
    for _ in range(4):
        Rr[1:-1] = (Rr[:-2] + 2 * Rr[1:-1] + Rr[2:]) / 4
    V = [(x, r * math.sin(2 * math.pi * j / n), r * math.cos(2 * math.pi * j / n)) for x, r in zip(X_, Rr) for j in range(n)]
    F, I = [], []
    for i in range(len(X_) - 1):
        for j in range(n):
            x, a = (X_[i] + X_[i + 1]) / 2, 2 * math.pi * (j + 0.5) / n
            y = Rr[i] * math.sin(a)
            if math.cos(a) > 0.35 and ((((x - 0.55) / 0.52) ** 2 + (y / 0.44) ** 2 < 1) or (((x + 0.72) / 0.50) ** 2 + (y / 0.44) ** 2 < 1)):
                continue
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
            I.append(1 if x > 1.28 or x < -1.35 else 0)
    mesh("Hull8", V, F, None, parent=e, mats=[wh, rd, dk], idx=I, solid=0.035)
    for x0, rx in ((0.55, 0.52), (-0.72, 0.50)):
        Q = []
        for k in range(49):
            a = 2 * math.pi * k / 48
            x, y = x0 + rx * math.cos(a), 0.44 * math.sin(a)
            r = np.interp(x, X_, Rr)
            Q.append((x, y, math.sqrt(max(0.01, r * r - y * y))))
        tube(Q, 0.035, rd, e, 12)
    o = say("RARE 1", (-0.10, -0.685, -0.16), 0.27, rd, (90, 0, 0), depth=0.09, parent=e)
    o.rotation_euler = (math.radians(90 + 8), 0, 0)
    for a in (90, 210, 330):
        q = empty((-1.35, 0, 0), "Fin", e)
        q.rotation_euler.x = math.radians(a)
        mesh("FinM", [(0.35, 0, 0.40), (-0.55, 0, 0.30), (-0.95, 0, 1.05), (-0.45, 0, 1.00)], [(0, 1, 2, 3)], rd, parent=q, solid=0.07, smooth=False, bevel=0.02)
    kit3.lathe([(0.20, 0), (0.24, -0.10), (0.33, -0.30), (0.31, -0.30), (0.20, -0.06), (0.001, -0.05)], (-1.72, 0, 0), dk, (0, 90, 0), e, 40)
    for sg in (-1, 1):
        torus(0.15, 0.03, (1.35, sg * 0.44, 0.06), rd, (90, 0, sg * 24), e, 32, 10)
        cyl(0.14, 0.02, (1.35, sg * 0.435, 0.06), mat6("LbG", (0.28, 0.46, 0.62), 0.06, 0.8, coat=0.8), (90, 0, sg * 24), e, 32)
    fl = flame6((0, 0, 0), 1.0, 0, N, N, None, 3, power=0) if False else None
    del fl
    fs = list(range(0, N + 3))
    for k, (r, L_, c, em) in enumerate(((0.27, 1.9, (1.0, 0.30, 0.04), 3.0), (0.19, 1.35, (1.0, 0.66, 0.12), 6.0), (0.10, 0.80, (1.0, 0.95, 0.75), 12.0))):
        W = [(-L_ * u, r * math.sin(math.pi * (0.28 + 0.72 * u)) * math.cos(2 * math.pi * j / 20), r * math.sin(math.pi * (0.28 + 0.72 * u)) * math.sin(2 * math.pi * j / 20)) for u in np.linspace(0, 1, 16) for j in range(20)]
        o = mesh("RkF", W, [(i * 20 + j, i * 20 + (j + 1) % 20, (i + 1) * 20 + (j + 1) % 20, (i + 1) * 20 + j) for i in range(15) for j in range(20)], x6.emit6(f"RkF{k}", c, em), (-1.98, 0, 0), parent=e)
        o.visible_shadow = False
        x6.curves(o, "scale", fs, [((1 + 0.22 * math.sin(f * 1.7 + k) + 0.14 * math.sin(f * 2.9)) * (1 if burn[0] <= f <= burn[1] else 0.001), 1 + 0.06 * math.sin(f * 2.3), 1 + 0.06 * math.sin(f * 2.3)) for f in fs])
    return e


def umbrella8(s=1.0, parent=None, loc=(0, 0, 0), cols=((0.92, 0.14, 0.16), (0.97, 0.97, 0.95))):
    """open umbrella, handle at the origin, top at 1.25 * s"""
    e = empty(loc, "Umbr", parent)
    e.scale = (s,) * 3
    R_, n, k = 0.95, 8, 10
    V, F, I = [], [], []
    m = n * 6
    for i in range(k + 1):
        u = i / k
        for j in range(m + 1):
            a = 2 * math.pi * j / m
            sag = 1 - 0.07 * u ** 3 * (0.5 - 0.5 * math.cos(a * n))
            V.append((R_ * math.sin(u * 1.25) / math.sin(1.25) * math.cos(a) * sag, R_ * math.sin(u * 1.25) / math.sin(1.25) * math.sin(a) * sag, 1.20 - 0.46 * (1 - math.cos(u * 1.25)) / (1 - math.cos(1.25)) * (2 - sag)))
    for i in range(k):
        for j in range(m):
            F.append((i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1))
            I.append((j // 6) % 2)
    mesh("Canopy", V, F, None, parent=e, mats=[mat6(f"Um{c}", c, 0.5, 0.4) for c in cols], idx=I, solid=0.010)
    st = mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
    cyl(0.013, 1.30, (0, 0, 0), st, parent=e, n=12, origin="b")
    tube([(0, 0, 0.10), (0, 0, -0.10), (0.03, 0, -0.16), (0.08, 0, -0.16), (0.10, 0, -0.10)], 0.024, mat6("UmH", (0.30, 0.16, 0.08), 0.35, coat=0.5), e, 10)
    sphere(0.025, (0, 0, 1.30), goldm(), e, 14)
    return e


def beetle8(loc, kind, N, parent=None, s=1.0, rz=0, col=(0.16, 0.20, 0.42), ph=0.0, hair=(0.10, 0.06, 0.04)):
    """a little bug in a suit with a mop of hair, standing on two legs; kind = guitar, bass, drums, sing"""
    e = empty(loc, "Beetle", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    b = empty((0, 0, 0), "BtB", e)
    sh, dk, wh = mat6(f"Btl{col}", col, 0.18, 0.7, coat=0.9), mat6("BtD", (0.07, 0.06, 0.08), 0.35, 0.5), mat6("EyeW7", (0.98, 0.98, 0.97), 0.12, 0.6, coat=0.6)
    sphere(0.34, (0, 0.02, 0.62), sh, b, 40, 1, 0.82, 1.22)
    for sg in (-1, 1):                                                         # wing cases behind
        sphere(0.35, (sg * 0.10, 0.10, 0.62), sh, b, 32, 0.80, 0.72, 1.22)
    sphere(0.25, (0, -0.10, 0.60), mat6("BtS", (0.97, 0.97, 0.95), 0.6), b, 28, 0.72, 0.86, 1.25)
    for z, w in ((0.84, 0.085), (0.70, 0.030)):
        box((w, 0.03, 0.15 if z < 0.8 else 0.05), (0, -0.325, z), dk, 0.01, parent=b)
    hd = empty((0, -0.02, 1.16), "BtH", b)
    sphere(0.25, (0, 0, 0), dk, hd, 36, 1.06, 0.95, 0.96)
    for sg in (-1, 1):
        sphere(0.095, (sg * 0.105, -0.195, 0.0), wh, hd, 24, 1, 0.6, 1.12)
        sphere(0.045, (sg * 0.10, -0.245, -0.005), mat6("EyeB7", (0.02, 0.02, 0.025), 0.06, 0.8), hd, 16, 1, 0.5, 1)
        tube([(sg * 0.08, 0.0, 0.26), (sg * 0.13, -0.04, 0.44), (sg * 0.22, -0.08, 0.52)], 0.014, dk, hd, 8)
        sphere(0.032, (sg * 0.225, -0.08, 0.525), dk, hd, 14)
    tube([(-0.07, -0.235, -0.125), (0, -0.25, -0.145), (0.07, -0.235, -0.125)], 0.012, mat6("BtM", (0.90, 0.30, 0.30), 0.5), hd, 8)
    hm = kit3.noise_mat(f"BtHr{hair}", tuple(c * 0.7 for c in hair), tuple(min(1, c * 1.8) for c in hair), 40, 0.5, 0.5, 0.6, 60, dist=0.01)
    V, F = [], []                                                              # the mop: a bowl with a fringe of strands
    n, k = 72, 12
    for i in range(k + 1):
        for j in range(n):
            a = 2 * math.pi * j / n
            fr = max(0.0, math.cos(a - math.pi * 1.5))
            end = 1.72 - 0.42 * fr + 0.06 * (j % 3 == 0)
            t = end * i / k
            r = 0.295 * (1 + 0.035 * math.sin(a * 12 + 2) * (i / k))
            V.append((r * math.sin(t) * math.cos(a) * 1.06, r * math.sin(t) * math.sin(a) * 1.02 + 0.01, r * math.cos(t) * 1.0 + 0.02))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    mesh("Mop", V, F, hm, parent=hd, solid=0.03)
    for sg in (-1, 1):
        tube([(sg * 0.12, 0, 0.30), (sg * 0.15, -0.02, 0.14), (sg * 0.13, -0.02, 0.05)], 0.035, dk, b, 10)
        sphere(0.06, (sg * 0.135, -0.07, 0.035), dk, b, 18, 1, 1.5, 0.62)
    fs = list(range(0, N + 3))
    w = 0.42
    x6.curves(b, "location", fs, [(0.02 * math.sin(f * w / 2 + ph), 0, 0.055 * abs(math.sin(f * w / 2 + ph))) for f in fs])
    x6.curves(b, "rotation_euler", fs, [(0, 0.07 * math.sin(f * w / 2 + ph), 0) for f in fs])
    x6.curves(hd, "rotation_euler", fs, [(0.10 * math.sin(f * w + ph), 0.16 * math.sin(f * w / 2 + ph), 0.22 * math.sin(f * 0.07 + ph)) for f in fs])

    def arm(sg, fn):
        h = sphere(0.045, (0, 0, 0), dk, b, 16)
        u = cyl(0.026, 1.0, (0, 0, 0), dk, parent=b, n=10)
        S_ = Vector((sg * 0.27, -0.10, 0.84))
        P = [Vector(fn(f)) for f in fs]
        x6.curves(h, "location", fs, [tuple(p) for p in P])
        x6.curves(u, "location", fs, [tuple((p + S_) / 2) for p in P])
        x6.curves(u, "rotation_euler", fs, [tuple((p - S_).to_track_quat("Z", "Y").to_euler()) for p in P])
        x6.curves(u, "scale", fs, [(1, 1, (p - S_).length) for p in P])
    if kind in ("guitar", "bass"):
        g = empty((0.02, -0.40, 0.60), "Gtr", b)
        g.rotation_euler = (0, math.radians(-64), 0)
        c = (0.62, 0.20, 0.08) if kind == "bass" else (0.90, 0.16, 0.14)
        gm = mat6(f"Gt{c}", c, 0.15, 0.6, coat=0.9)
        for z, r in ((-0.10, 0.155), (0.10, 0.115)):
            cyl(r, 0.07, (0, 0, z), gm, (90, 0, 0), g, 36, bevel=0.015)
        box((0.15, 0.065, 0.12), (0, 0, 0.0), gm, 0.01, parent=g)
        cyl(0.045, 0.006, (0, -0.037, 0.0), dk, (90, 0, 0), g, 24)
        box((0.040, 0.030, 0.62), (0, -0.030, 0.42), mat6("UmH", (0.30, 0.16, 0.08), 0.35, coat=0.5), 0.006, parent=g)
        box((0.070, 0.028, 0.13), (0, -0.028, 0.76), dk, 0.01, parent=g)
        arm(-1, lambda f: (-0.02 + 0.01 * math.sin(f), -0.47, 0.60 + 0.085 * math.sin(f * w * 2 + ph)))
        arm(1, lambda f: (0.42 + 0.06 * math.sin(f * w + ph), -0.45, 0.80 + 0.03 * math.sin(f * w + ph)))
    elif kind == "drums":
        d = empty((0, -0.62, 0), "Drum", e)
        cyl(0.33, 0.26, (0, 0, 0.36), mat6("DrR", (0.92, 0.18, 0.18), 0.2, 0.6, coat=0.8), (90, 0, 0), d, 56)
        for y in (-0.13, 0.13):
            torus(0.335, 0.020, (0, y, 0.36), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), (90, 0, 0), d, 48, 10)
        cyl(0.325, 0.004, (0, -0.132, 0.36), mat6("BtS", (0.97, 0.97, 0.95), 0.6), (90, 0, 0), d, 48)
        for x in (-0.40, 0.40):
            cyl(0.16, 0.15, (x, 0.06, 0.64), mat6("DrR", (0.92, 0.18, 0.18), 0.2, 0.6, coat=0.8), (-12, 0, 0), d, 36)
            cyl(0.155, 0.156, (x, 0.06, 0.642), mat6("BtS", (0.97, 0.97, 0.95), 0.6), (-12, 0, 0), d, 36)
        for x in (-0.66, 0.66):
            cyl(0.010, 0.95, (x, 0.12, 0), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), parent=d, n=10, origin="b")
            cyl(0.21, 0.010, (x, 0.12, 0.96), goldm(), (-10, 0, 0), d, 36)
        arm(-1, lambda f: (-0.34, -0.48, 0.80 + 0.13 * max(0, math.sin(f * w * 2 + ph))))
        arm(1, lambda f: (0.34, -0.48, 0.80 + 0.13 * max(0, -math.sin(f * w * 2 + ph))))
    else:
        cyl(0.012, 1.02, (0, -0.50, 0), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), parent=e, n=10, origin="b")
        cyl(0.11, 0.02, (0, -0.50, 0), dk, parent=e, n=24, origin="b")
        sphere(0.055, (0, -0.48, 1.06), dk, e, 20)
        arm(-1, lambda f: (-0.05, -0.47, 0.86 + 0.01 * math.sin(f * w)))
        arm(1, lambda f: (0.44 + 0.03 * math.sin(f * w), -0.25, 1.02 + 0.10 * math.sin(f * w / 2)))
    return e


def dishes():
    return None


def ringbox(loc, N, s=1.0, rz=0, col=(0.10, 0.14, 0.34), parent=None, cush=None):
    """open jewel case with a cushion"""
    e = empty(loc, "RBox", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    m, v = mat6(f"RbB{col}", col, 0.35, 0.5, coat=0.5), mat6(f"RbV{cush}", cush or (0.95, 0.94, 0.92), 0.95, 0.1)
    box((1.5, 1.2, 0.50), (0, 0, 0.25), m, 0.08, parent=e)
    box((1.34, 1.04, 0.10), (0, 0, 0.50), v, 0.05, parent=e)
    l_ = empty((0, 0.60, 0.50), "Lid8", e)
    l_.rotation_euler.x = math.radians(-102)
    box((1.5, 1.2, 0.36), (0, -0.60, 0.18), m, 0.08, parent=l_)
    box((1.34, 1.04, 0.04), (0, -0.60, 0.0), v, 0.02, parent=l_)
    torus(0.09, 0.022, (0, -0.60, 0.30), goldm(), (90, 0, 0), e, 28, 8)
    return e


def pricetag(loc, text, h=0.5, rot=(90, 0, 0), parent=None, col=(0.98, 0.84, 0.10)):
    e = empty(loc, "PrTag", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    w = h * (0.52 * len(text) + 0.9)
    V = [(-w / 2, -h / 2, 0), (-w / 2 + h * 0.3, -h / 2 - h * 0.12, 0), (w / 2, -h / 2 - h * 0.12, 0), (w / 2, h / 2 + h * 0.12, 0), (-w / 2 + h * 0.3, h / 2 + h * 0.12, 0), (-w / 2, h / 2, 0)]
    mesh("TagB", [(x - h * 0.15, y, z) for x, y, z in V], [(0, 1, 2, 3, 4, 5)], mat6(f"PrT{col}", col, 0.5), parent=e, solid=0.03 * h / 0.5, smooth=False)
    say(text, (0.10 * h, -h * 0.34, 0.02 * h / 0.5), h * 0.68, ink(), (0, 0, 0), depth=0.02, parent=e)
    return e


def detector8(parent=None, loc=(0, 0, 0), s=1.0):
    """metal detector, handle at the origin, plate in front (-y) below"""
    e = empty(loc, "Detec", parent)
    e.scale = (s,) * 3
    dk, rd = mat6("FmD", (0.12, 0.13, 0.15), 0.5), mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3)
    tube([(0, 0.32, 0.20), (0, 0.0, 0.04), (0, -0.80, -0.82)], 0.016, mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), e, 10)
    box((0.07, 0.16, 0.08), (0, 0.04, 0.10), dk, 0.01, parent=e)
    sphere(0.018, (0.0, -0.05, 0.14), x6.emit6("DtL", (0.3, 1.0, 0.4), 3.0), e, 12)
    torus(0.17, 0.028, (0, -0.83, -0.86), rd, (0, 0, 0), e, 40, 10)
    torus(0.07, 0.016, (0, -0.83, -0.86), rd, (0, 0, 0), e, 28, 8)
    return e


def ground8(kind, N=None, seed=1, size=60, parent=None, loc=(0, 0, 0), amp=0.5, craters=26, keep=3.0):
    """uneven ground of a dead world, with craters and stones; flat within `keep` of the middle"""
    g = np.random.default_rng(seed)
    n = 220
    u = np.linspace(-1, 1, n)
    q = np.sign(u) * np.abs(u) ** 1.8 * size
    X, Y = np.meshgrid(q, q, indexing="ij")
    Z = np.zeros_like(X)
    for _ in range(14):
        a, w, p = g.uniform(0, 6.28), g.uniform(0.08, 0.5), g.uniform(0, 6.28)
        Z += amp * 0.16 / (w * 4) * np.sin((X * np.cos(a) + Y * np.sin(a)) * w + p)
    for _ in range(craters):
        x, y, r = g.uniform(-22, 22), g.uniform(-4, 34), g.uniform(0.5, 2.6)
        if math.hypot(x, y) < keep + r:
            continue
        d = np.hypot(X - x, Y - y) / r
        Z += r * 0.24 * (np.exp(-((d - 1) / 0.22) ** 2) * 0.55 - np.clip(1 - d ** 2, 0, 1) * 0.9)
    D = np.hypot(X, Y)
    Z *= np.clip((D - keep * 0.4) / keep, 0, 1)
    Z += np.clip((D - 24) / 30, 0, 1) ** 2 * 5 * (0.5 + 0.5 * np.sin(np.arctan2(Y, X) * 7 + 1)) * amp * 1.4
    V = np.stack([X, Y, Z], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(n - 1), np.arange(n - 1), indexing="ij")
    a = (i * n + j).ravel()
    F = np.stack([a, a + n, a + n + 1, a + 1], 1)
    C = dict(moon=((0.44, 0.44, 0.46), (0.72, 0.72, 0.73)), mars=((0.56, 0.24, 0.12), (0.82, 0.44, 0.24)), alien=((0.30, 0.20, 0.50), (0.52, 0.38, 0.72)))[kind]
    m = kit3.noise_mat(f"Gnd{kind}", *C, 0.8, 0.98, 0.05, 0.7, 9, dist=0.05)
    o = mesh("Ground8", V.tolist(), F.tolist(), m, loc, parent=parent)
    rm = kit3.noise_mat(f"Gst{kind}", tuple(c * 0.8 for c in C[0]), C[1], 4, 0.98, 0.05, 0.9, 12, dist=0.02)
    for _ in range(46):
        x, y, r = g.uniform(-16, 16), g.uniform(-2, 26), g.uniform(0.05, 0.34)
        if math.hypot(x, y) < 1.6:
            continue
        ix, iy = (int(np.argmin(np.abs(q - c))) for c in (x, y))
        pr5.rock((x + loc[0], y + loc[1], float(Z[ix, iy]) + r * 0.25 + loc[2]), r, int(g.integers(1, 9)), parent, rm)
    return o


def glowdisc(loc, r, col, strength=2.0, parent=None, rot=(90, 0, 0), core=0.30, power=2.6):
    """round soft glow (a flat disc that fades out), for something that shines"""
    nm = f"GlowD{col}{strength}{core}"
    m = bpy.data.materials.get(nm)
    if m is None:
        m = bpy.data.materials.new(nm)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        N_, L = nt.nodes.new, nt.links.new
        tc, ln, mr, pw, em, tr, mx, out = (N_(f"ShaderNode{k}") for k in ("TexCoord", "VectorMath", "MapRange", "Math", "Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
        ln.operation = "LENGTH"
        L(tc.outputs["Object"], ln.inputs[0])
        L(ln.outputs["Value"], mr.inputs["Value"])
        for k, v in (("From Min", core), ("From Max", 1.0), ("To Min", 1.0), ("To Max", 0.0)):
            mr.inputs[k].default_value = v
        pw.operation, pw.inputs[1].default_value = "POWER", power
        L(mr.outputs[0], pw.inputs[0])
        em.inputs[0].default_value, em.inputs[1].default_value = (*kit3.srgb(col), 1), strength
        L(pw.outputs[0], mx.inputs[0])
        L(tr.outputs[0], mx.inputs[1])
        L(em.outputs[0], mx.inputs[2])
        L(mx.outputs[0], out.inputs[0])
    n = 64
    o = mesh("GlowD", [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n), 0) for i in range(n)], [tuple(range(n))], m, loc, False, parent, rot=rot)
    o.scale = (r, r, r)
    o.visible_shadow = False
    return o


def octa8(r, loc, parent, mat, seed=1):
    """rough diamond: an eight-sided crystal with cut edges"""
    g = np.random.default_rng(seed)
    k = 0.16
    P = []
    for ax in range(3):
        for sg in (-1, 1):
            for a in range(2):
                for s2 in (-1, 1):
                    v = np.zeros(3)
                    v[ax] = sg * (1 - k)
                    v[(ax + 1 + a) % 3] = s2 * k
                    P.append(v)
    P = np.array(P) * np.array([1.0, g.uniform(0.85, 1.1), g.uniform(1.05, 1.35)]) * r
    from scipy.spatial import ConvexHull
    h = ConvexHull(P)
    F = []
    for s_ in h.simplices:
        a, b, c = P[s_]
        if np.dot(np.cross(b - a, c - a), a + b + c) < 0:
            s_ = s_[::-1]
        F.append(tuple(int(q) for q in s_))
    return mesh("Octa", P.tolist(), F, mat, loc, parent=parent, smooth=False)
