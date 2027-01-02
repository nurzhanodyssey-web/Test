"""Props of the last chapters: wood in all its glory, and the people from elsewhere who want it"""
import bpy
import k5
import kit3
import p6
import pr
import s3
import x6
from q9 import *  # noqa: F401,F403
from q9 import Vector, box, cyl, empty, face7, goldm, hide, ink, key, kit3, link, mat6, math, mesh, np, random, say, sphere, torus, tube  # noqa: F401


def ringmat(name="Rings", a=(0.86, 0.66, 0.42), b=(0.58, 0.36, 0.19), scale=11.0, dist=2.2):
    """the cut end of a trunk: year rings around the z axis of the object"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m, nt, bs = kit3.new_mat(name, 0.62, 0.3, coat=0.1)
    N_, L = nt.nodes.new, nt.links.new
    tc, w, rp = N_("ShaderNodeTexCoord"), N_("ShaderNodeTexWave"), N_("ShaderNodeValToRGB")
    w.wave_type, w.rings_direction = "RINGS", "Z"
    w.inputs["Scale"].default_value, w.inputs["Distortion"].default_value, w.inputs["Detail"].default_value, w.inputs["Detail Scale"].default_value = scale, dist, 3, 1.1
    for el, (p, c) in zip(rp.color_ramp.elements, ((0.25, a), (0.95, b))):
        el.position, el.color = p, (*kit3.srgb(c), 1)
    L(tc.outputs["Object"], w.inputs["Vector"])
    L(w.outputs["Fac"], rp.inputs[0])
    L(rp.outputs[0], bs.inputs["Base Color"])
    return m


def barkmat(name="Bark10", a=(0.20, 0.12, 0.07), b=(0.42, 0.28, 0.17)):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m, nt, bs = kit3.new_mat(name, 0.9, 0.2)
    N_, L = nt.nodes.new, nt.links.new
    tc, mp, n, rp, bp = N_("ShaderNodeTexCoord"), N_("ShaderNodeMapping"), N_("ShaderNodeTexNoise"), N_("ShaderNodeValToRGB"), N_("ShaderNodeBump")
    mp.inputs["Scale"].default_value = (9, 9, 1.5)
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value, n.inputs["Distortion"].default_value = 1.5, 7, 0.8
    for el, (p, c) in zip(rp.color_ramp.elements, ((0.34, a), (0.66, b))):
        el.position, el.color = p, (*kit3.srgb(c), 1)
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.9, 0.05
    L(tc.outputs["Object"], mp.inputs[0])
    L(mp.outputs[0], n.inputs["Vector"])
    L(n.outputs[0], rp.inputs[0])
    L(n.outputs[0], bp.inputs["Height"])
    L(rp.outputs[0], bs.inputs["Base Color"])
    L(bp.outputs[0], bs.inputs["Normal"])
    return m


def plank(name="Plank10", a=(0.62, 0.40, 0.21), b=(0.80, 0.57, 0.33), rough=0.45, coat=0.25):
    return pr.wood(name, a, b, rough, coat)


def log10(r=0.42, h=1.1, loc=(0, 0, 0), parent=None, seed=1, twig=True, roots=0.0, rot=(0, 0, 0), n=96):
    """a piece of trunk standing on its end: bark around, rings on top; the origin is at the bottom"""
    g = np.random.default_rng(seed)
    e = empty(loc, "Log10", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    ph = g.uniform(0, 6.28, 8)
    k = 26

    def rad(a, u):
        q = 1 + 0.020 * math.sin(3 * a + ph[0]) + 0.016 * math.sin(5 * a + ph[1] + 1.2 * u) + 0.030 * abs(math.sin(11 * a + ph[2] + 2.0 * math.sin(3 * u + ph[3]))) + 0.012 * math.sin(23 * a + ph[4] + 6 * u)
        return r * (q + roots * (1 - u) ** 3 * (0.55 + 0.45 * math.sin(5 * a + ph[5])))
    V = [(rad(2 * math.pi * j / n, i / k) * math.cos(2 * math.pi * j / n), rad(2 * math.pi * j / n, i / k) * math.sin(2 * math.pi * j / n), h * i / k) for i in range(k + 1) for j in range(n)]
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)]
    mesh("Bark", V, F, barkmat(), parent=e)
    for z, s in ((h, 1), (0, -1)):
        c = []
        for q in (0.955, 0.93, 0.5):
            c += [(rad(2 * math.pi * j / n, z / h) * q * math.cos(2 * math.pi * j / n), rad(2 * math.pi * j / n, z / h) * q * math.sin(2 * math.pi * j / n), 0.006 * s if q < 0.95 else -0.004 * s) for j in range(n)]
        c += [(0, 0, 0.006 * s)]
        f = [(a * n + j, (a + 1) * n + j, (a + 1) * n + (j + 1) % n, a * n + (j + 1) % n)[::s] for a in range(2) for j in range(n)]
        f += [(2 * n + j, 3 * n, 2 * n + (j + 1) % n)[::s] for j in range(n)]
        mesh("Cut", c, f, ringmat(scale=2.4 / r), (0, 0, z), False, e)
    if twig:
        a = math.radians(-38)
        p0 = Vector((r * 0.95 * math.cos(a), r * 0.95 * math.sin(a), h * 0.66))
        d = Vector((math.cos(a), math.sin(a), 0.75)).normalized()
        tube([tuple(p0), tuple(p0 + d * 0.14), tuple(p0 + d * 0.30 + Vector((0, 0, 0.04)))], 0.030, barkmat(), e, 12, rs=[0.040, 0.030, 0.022])
        leaf10(tuple(p0 + d * 0.30 + Vector((0, 0, 0.04))), 0.24, e, (62, -28, math.degrees(a) + 20))
        leaf10(tuple(p0 + d * 0.22 + Vector((0, 0, 0.03))), 0.15, e, (50, -60, math.degrees(a) - 40))
    return e


def leaf10(loc, L_=0.2, parent=None, rot=(0, 0, 0), col=(0.34, 0.62, 0.16)):
    V, F = [], []
    k = 12
    for i in range(k + 1):
        u = i / k
        w = 0.30 * L_ * math.sin(math.pi * u ** 0.8) ** 0.9
        for s in (-1, 0, 1):
            V.append((u * L_, s * w, 0.06 * L_ * abs(s) - 0.20 * L_ * u * u))
    for i in range(k):
        for j in range(2):
            F.append((i * 3 + j, i * 3 + j + 1, (i + 1) * 3 + j + 1, (i + 1) * 3 + j))
    return mesh("Leaf10", V, F, mat6(f"Lf{col}", col, 0.45, 0.4), loc, True, parent, solid=0.004, rot=rot)


def pull10(f0, f1, N, up=2.9, side=0.0, step=1):
    """the black cloth (s3.cloth) is pulled up by its middle between f0 and f1, then it is gone"""
    o = bpy.data.objects["Cloth"]
    V = s3.S["clothV"]
    k = round(len(V) ** 0.5)
    i, j = np.divmod(np.arange(len(V)), k)
    gx, gy = (i / (k - 1) - 0.5) * 3.9, (j / (k - 1) - 0.5) * 3.9
    s = np.hypot(gx, gy)
    a = np.arctan2(V[:, 1], V[:, 0])
    o.shape_key_add(name="Basis", from_mix=False)
    top = V[:, 2].max()
    fr = [f0 - 1, *range(f0 + 1, f1 + 1, step)]
    for f in fr:
        u = max(0.0, (f - f0) / (f1 - f0))
        h = top + up * 2.2 * u ** 1.8
        hang = h - 0.97 * s
        w = 1 / (1 + np.exp(-np.clip((hang - V[:, 2] + 0.05) / 0.13, -40, 40))) * (u > 0)
        fold = 1 + 0.30 * np.sin(a * 9 + 1.5 * np.sin(a * 2)) * np.clip(s, 0, 1)
        r0 = np.hypot(V[:, 0], V[:, 1])
        r = r0 + w * (np.minimum(r0, (0.05 + 0.36 * np.sqrt(s)) * fold) - r0)
        kb = o.shape_key_add(name=f"p{f}", from_mix=False)
        Q = np.stack([r * np.cos(a + 0.5 * u * w) + side * u ** 2, r * np.sin(a + 0.5 * u * w), V[:, 2] * (1 - w) + np.maximum(hang, V[:, 2]) * w], 1)
        kb.data.foreach_set("co", Q.ravel())
    for n, f in enumerate(fr):
        kb = o.data.shape_keys.key_blocks[f"p{f}"]
        for g, v in ((fr[n - 1] if n else f - 3, 0), (f, 1), (fr[n + 1] if n + 1 < len(fr) else f + 2, 0)):
            kb.value = v
            kb.keyframe_insert("value", frame=g)
    kit3.linear(o.data.shape_keys)
    hide(o, None, f1)
    return o


def spotcone(loc, tgt, r, col=(1.0, 0.93, 0.78), a=0.10, parent=None):
    """visible beam of a stage light: a cone that fades out"""
    nm = f"Beam10{col}{a}"
    m = bpy.data.materials.get(nm)
    if m is None:
        m = bpy.data.materials.new(nm)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        N_, L = nt.nodes.new, nt.links.new
        tc, sp, mr, lw, mu, em, tr, mx, out = (N_(f"ShaderNode{k}") for k in ("TexCoord", "SeparateXYZ", "MapRange", "LayerWeight", "Math", "Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
        L(tc.outputs["Generated"], sp.inputs[0])
        L(sp.outputs[2], mr.inputs["Value"])
        for k, v in (("From Min", 0.0), ("From Max", 1.0), ("To Min", 0.0), ("To Max", a * 2.2)):
            mr.inputs[k].default_value = v
        lw.inputs["Blend"].default_value = 0.35
        iv = N_("ShaderNodeMath")
        iv.operation, iv.inputs[0].default_value = "SUBTRACT", 1.0
        L(lw.outputs["Facing"], iv.inputs[1])
        mu.operation = "MULTIPLY"
        L(mr.outputs[0], mu.inputs[0])
        L(iv.outputs[0], mu.inputs[1])
        em.inputs[0].default_value, em.inputs[1].default_value = (*kit3.srgb(col), 1), 1.6
        L(mu.outputs[0], mx.inputs[0])
        L(tr.outputs[0], mx.inputs[1])
        L(em.outputs[0], mx.inputs[2])
        L(mx.outputs[0], out.inputs[0])
    A, B = Vector(loc), Vector(tgt)
    h = (B - A).length
    n = 56
    V = [(q * math.cos(2 * math.pi * j / n), q * math.sin(2 * math.pi * j / n), z) for q, z in ((r, 0), (0.06, h)) for j in range(n)]
    o = mesh("Beam10", V, [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], m, tuple(B), True, parent)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = (A - B).to_track_quat("Z", "Y")
    o.visible_shadow = False
    return o


def campfire10(loc, N, s=1.0, seed=1, power=160):
    e = empty(loc, "Camp", None)
    e.scale = (s,) * 3
    g = random.Random(seed)
    m = kit3.noise_mat("Rock7", (0.46, 0.42, 0.38), (0.66, 0.62, 0.56), 3, 0.9, 0.2, 0.8, 9, dist=0.05)
    for i in range(11):
        a = 2 * math.pi * i / 11
        sphere(g.uniform(0.11, 0.15), (0.62 * math.cos(a), 0.62 * math.sin(a), 0.05), m, e, 20, 1.2, 0.95, 0.75)
    for i in range(6):
        a = 2 * math.pi * i / 6 + 0.3
        p, q = Vector((0.46 * math.cos(a), 0.46 * math.sin(a), 0.04)), Vector((-0.07 * math.cos(a), -0.07 * math.sin(a), 0.52))
        l_ = log10(0.055, (q - p).length, tuple(p), e, i, False, n=28)
        l_.rotation_mode = "QUATERNION"
        l_.rotation_quaternion = (q - p).to_track_quat("Z", "Y")
    cyl(0.40, 0.03, (0, 0, 0.02), x6.emit6("Ember", (1.0, 0.28, 0.05), 2.0), parent=e, n=30)
    from q7 import flame6
    for i, (x, y, k) in enumerate(((0, 0, 1.0), (0.16, 0.06, 0.68), (-0.17, -0.02, 0.74), (0.02, -0.15, 0.60))):
        flame6((x, y, 0.10), k, -18, None, N, e, seed + i, power if i == 0 else 0)
    return e


def toothpick(L_=0.34, r=0.0105):
    """one toothpick as an object far below, to be copied"""
    k = 10
    Z = [(-0.5, 0.12), (-0.40, 1.0), (0.40, 1.0), (0.5, 0.12)]
    V = [(r * q * math.cos(2 * math.pi * j / k), r * q * math.sin(2 * math.pi * j / k), z * L_) for z, q in Z for j in range(k)]
    F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(3) for j in range(k)] + [tuple(range(k))[::-1], tuple(range(3 * k, 4 * k))]
    return mesh("Tpick", V, F, mat6("Tpk", (0.90, 0.74, 0.48), 0.55, 0.3), (0, 0, -50), False)


def icebar(parent=None, loc=(0, 0, 0), s=1.0, bites=()):
    """chocolate ice cream on a stick; the stick begins at the origin, the ice stands above it. bites = frames: with each a piece goes"""
    e = empty(loc, "IceBar", parent)
    e.scale = (s,) * 3
    st = mesh("Stick10", *_rounded(0.030, 0.30, 0.0), plank("StickW", (0.80, 0.62, 0.38), (0.92, 0.77, 0.53)), (0, 0, -0.16), False, e, solid=0.010, rot=(90, 0, 0))
    del st
    ch, va = mat6("Straw", (0.96, 0.36, 0.52), 0.25, 0.6, coat=0.7), mat6("Vani", (0.99, 0.95, 0.82), 0.6)
    L = [None, *bites]
    for i in range(len(bites) + 1):
        if i == 4:
            break
        q = empty((0, 0, 0), f"Ice{i}", e)
        w, h, t = 0.085, 0.30, 0.055
        cut = (0, 0.10, 0.18, 0.26)[i]
        n = 40
        P = []
        for j in range(n + 1):                                                 # outline, the top eaten away in small scoops
            x = -w + 2 * w * j / n
            zt = h - (w - math.sqrt(max(0, w * w - x * x))) * 0.9
            if i:
                zt = min(zt, h - cut + 0.022 * abs(math.sin(x / w * 4.2 + i)) + 0.05 * x / w * (-1) ** i)
            P.append((x, max(0.012, zt)))
        out = [(x, z) for x, z in P] + [(w, 0.02), (w - 0.02, 0.0), (-w + 0.02, 0.0), (-w, 0.02)]
        m = len(out)
        for k, (sc, tk, mt) in enumerate(((1.0, t, ch), (0.90, t * 0.80, va))):
            c = (0.0, 0.10)
            pts = [((x - c[0]) * sc + c[0], (z - c[1]) * (sc if i == 0 or z < h - cut - 0.03 else 1.012) + c[1]) for x, z in out]
            V = [(x, y * tk / 2, z) for y in (-1, 1) for x, z in pts]
            F = [tuple(range(m))[::-1], tuple(range(m, 2 * m))] + [(a, (a + 1) % m, m + (a + 1) % m, m + a) for a in range(m)]
            mesh("Ice", V, F, mt, parent=q, smooth=False, bevel=0.008 if k == 0 else 0)
        if i == 3 and len(bites) >= 4:
            hide(q, L[i], bites[3])
        elif bites:
            hide(q, L[i], L[i + 1] if i + 1 < len(L) else None)
    return e


def _rounded(w, h, z0, n=14):
    """flat stick with round ends, in the xy plane"""
    P = [(w * math.cos(math.pi * i / n), h / 2 + w * math.sin(math.pi * i / n), 0) for i in range(n + 1)] + [(w * math.cos(math.pi + math.pi * i / n), -h / 2 + w * math.sin(math.pi + math.pi * i / n), 0) for i in range(n + 1)]
    return P, [tuple(range(len(P)))]


def bin10(loc, N, s=1.0, hit=None, parent=None):
    """round metal bin, already half full"""
    e = empty(loc, "Bin10", parent)
    e.scale = (s,) * 3
    st = mat6("BinS", (0.58, 0.62, 0.66), 0.35, 0.5, metal=0.7)
    b = empty((0, 0, 0), "BinB", e)
    kit3.lathe([(0.001, 0.02), (0.25, 0.02), (0.27, 0.05), (0.33, 0.78), (0.345, 0.80), (0.33, 0.82), (0.315, 0.79), (0.26, 0.06), (0.001, 0.05)], (0, 0, 0), st, (0, 0, 0), b, 64)
    for z in (0.22, 0.56):
        torus(0.281 + 0.084 * (z - 0.05) / 0.73, 0.008, (0, 0, z), st, (0, 0, 0), b, 56, 8)
    g = random.Random(3)
    wh = mat6("BtS", (0.97, 0.97, 0.95), 0.6)
    for i in range(16):
        a, r = g.uniform(0, 6.28), 0.22 * g.random() ** 0.5
        o = pr5_rock((r * math.cos(a), r * math.sin(a), 0.60 + g.uniform(0, 0.06)), g.uniform(0.07, 0.10), i, b, wh)
        del o
    if hit:
        key(b, "rotation_euler", [(hit, (0, 0, 0), "SINE_OUT"), (hit + 2, (0.02, 0.06, 0), "SINE_IN_OUT"), (hit + 5, (-0.01, -0.035, 0), "SINE_IN_OUT"), (hit + 9, (0, 0, 0))])
    return e


def pr5_rock(loc, r, seed, parent, mat):
    import pr5
    return pr5.rock(loc, r, seed, parent, mat, 0.5)


def splinter10(L_=2.2, seed=3, parent=None, loc=(0, 0, 0)):
    """one splinter of wood, long axis = x: a wedge with torn fibres at the thick end"""
    g = np.random.default_rng(seed)
    e = empty(loc, "Splinter", parent)
    m = plank("SplW", (0.66, 0.43, 0.22), (0.92, 0.70, 0.42), 0.6, 0.1)
    for q in range(15):                                                        # a bundle of fibres
        a, r = g.uniform(0, 6.28), 0.085 * L_ * g.random() ** 0.5 * 0.55
        y0, z0 = r * math.cos(a) * 1.3, r * math.sin(a) * 0.7
        x0, x1 = -L_ / 2 * g.uniform(0.66, 1.0), L_ / 2 * g.uniform(0.25, 1.0) if q else L_ / 2
        k, n = 9, 5
        w = L_ * g.uniform(0.012, 0.024)
        V, F = [], []
        ph = g.uniform(0, 6.28)
        for i in range(k + 1):
            u = i / k
            x = x0 + (x1 - x0) * u
            t = (1 - 0.94 * max(0, (x / (L_ / 2) + 0.2) / 1.2)) * (0.25 + 0.75 * min(1, u * 5))
            for j in range(n):
                b = 2 * math.pi * j / n + ph
                V.append((y0 * t + w * t * math.cos(b) + 0.004 * L_ * math.sin(u * 7 + ph), z0 * t + w * t * math.sin(b), x))
        for i in range(k):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        F += [tuple(range(n))[::-1], tuple(range(k * n, k * n + n))]
        mesh("Fib", V, F, m, parent=e, smooth=False, rot=(0, 90, 0))
    return e


def pencil10(L_=1.0, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """yellow pencil along +x, the tip at the end; L_ = length"""
    e = empty(loc, "Pencil", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    r = 0.036 * L_
    ye, wd, gr, ro, mt = mat6("PenY", (1.0, 0.70, 0.06), 0.25, 0.5, coat=0.7), plank("PenW", (0.80, 0.60, 0.36), (0.93, 0.76, 0.52)), mat6("PenG", (0.10, 0.10, 0.115), 0.35, 0.5), mat6("PenR", (0.94, 0.42, 0.44), 0.8), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
    q = empty((0, 0, 0), "PenB", e)
    q.rotation_euler = (0, math.pi / 2, 0)
    cyl(r, 0.72 * L_, (0, 0, -0.05 * L_), ye, parent=q, n=6, bevel=0.0015 * L_)
    n, k = 48, 10
    V = []                                                                     # the sharpened end: wood with a wavy border to the paint
    for i in range(k + 1):
        u = i / k
        for j in range(n):
            a = 2 * math.pi * j / n + math.pi / 6
            hx = r * math.cos(math.pi / 6) / math.cos((a % (math.pi / 3)) - math.pi / 6)
            z = 0.312 * L_ + (0.45 - 0.312) * L_ * u - (1 - u) * 0.012 * L_ * math.cos(6 * a)
            R_ = hx * (1 - u) + 0.28 * r * u
            V.append((R_ * math.cos(a), R_ * math.sin(a), z))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)]
    mesh("PenC", V, F, wd, parent=q)
    cyl(0.28 * r, 0.05 * L_, (0, 0, 0.475 * L_), gr, parent=q, n=24, r2=0.02 * r)
    cyl(1.02 * r, 0.05 * L_, (0, 0, -0.435 * L_), mt, parent=q, n=32)
    for z in (-0.42, -0.45):
        torus(1.02 * r, 0.05 * r, (0, 0, z * L_), mt, (0, 0, 0), q, 32, 8)
    cyl(0.95 * r, 0.05 * L_, (0, 0, -0.48 * L_), ro, parent=q, n=32, bevel=0.3 * r)
    return e


def chair10(loc=(0, 0, 0), rz=0, parent=None, s=1.0):
    """an honest wooden chair, front = -y"""
    e = empty(loc, "Chair10", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    w = plank("ChW", (0.52, 0.30, 0.14), (0.72, 0.46, 0.24), 0.35, 0.5)
    box((0.46, 0.44, 0.045), (0, 0, 0.455), w, 0.014, parent=e)
    for x in (-0.19, 0.19):
        cyl(0.021, 0.44, (x, -0.18, 0), w, parent=e, n=20, origin="b", r2=0.025)
        tube([(x, 0.18, 0), (x, 0.185, 0.45), (x * 1.02, 0.235, 1.00)], 0.022, w, e, 14)
        cyl(0.012, 0.36, (x, 0, 0.20), w, (90, 0, 0), e, 14)
    for z in (0.17, 0.27):
        cyl(0.012, 0.38, (0, -0.18, z), w, (0, 90, 0), e, 14)
    for z, h in ((0.66, 0.05), (0.79, 0.05), (0.94, 0.085)):
        box((0.38, 0.022, h), (0, 0.186 + 0.05 * (z - 0.45) / 0.55, z), w, 0.01, (-5, 0, 0), e)
    return e


def table10(loc=(0, 0, 0), rz=0, w=1.5, d=0.85, h=0.75, parent=None):
    e = empty(loc, "Table10", parent)
    e.rotation_euler.z = math.radians(rz)
    m, m2 = plank("TbW", (0.46, 0.26, 0.12), (0.68, 0.43, 0.22), 0.3, 0.6), plank("ChW", (0.52, 0.30, 0.14), (0.72, 0.46, 0.24), 0.35, 0.5)
    for i in range(5):
        b = box((d / 5 - 0.004, w, 0.045), (0, -d / 2 + d / 5 * (i + 0.5), h - 0.022), m, 0.006, (0, 0, 90), e)
        del b
    for x in (-w / 2 + 0.09, w / 2 - 0.09):
        for y in (-d / 2 + 0.08, d / 2 - 0.08):
            cyl(0.030, h - 0.04, (x, y, 0), m2, parent=e, n=24, origin="b", r2=0.045)
    for y in (-d / 2 + 0.08, d / 2 - 0.08):
        box((w - 0.18, 0.025, 0.09), (0, y, h - 0.09), m2, 0.005, parent=e)
    return e


def alien10(loc, N, s=1.0, rz=0, col=(0.36, 0.78, 0.30), suit=(0.62, 0.66, 0.74), L=None, R=None, mood=((-18, "flat"),), look=None, sh=False, hop=None, seed=1, parent=None, lean=None):
    """visitor from far away, about 1.5 * s high, looks to -y. L/R = fn(frame) -> place of the hand (own frame); mood = [(frame, flat|smile|wow|bored)]"""
    e = empty(loc, "Alien", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    b = empty((0, 0, 0), "AlB", e)
    sk, su, bk, wh, dk = mat6(f"AlS{col}", col, 0.35, 0.5, coat=0.5), mat6(f"AlU{suit}", suit, 0.45, 0.5, coat=0.3), mat6("AlE", (0.012, 0.014, 0.022), 0.04, 1.0, coat=1.0), x6.emit6("AlG", (1, 1, 1), 1.6), mat6("AlM", (0.16, 0.05, 0.07), 0.5)
    fs = list(range(0, N + 3))
    kit3.lathe([(0.001, 0.24), (0.13, 0.25), (0.20, 0.33), (0.215, 0.46), (0.185, 0.62), (0.13, 0.76), (0.09, 0.84), (0.001, 0.86)], (0, 0, 0), su, (0, 0, 0), b, 40, sy=0.86)
    torus(0.100, 0.026, (0, 0, 0.83), su, (0, 0, 0), b, 32, 10)
    if not sh:
        cyl(0.045, 0.02, (0, -0.172, 0.58), goldm(), (80, 0, 0), b, 24)
    for sg in (-1, 1):
        tube([(sg * 0.09, 0, 0.30), (sg * 0.10, -0.01, 0.15), (sg * 0.10, 0, 0.05)], 0.050, su, b, 14)
        sphere(0.072, (sg * 0.105, -0.035, 0.045), mat6("AlBt", (0.16, 0.17, 0.21), 0.4, 0.5), b, 24, 1, 1.45, 0.62)
    cyl(0.050, 0.14, (0, 0, 0.90), sk, parent=b, n=20)
    hd = empty((0, 0, 0.98), "AlH", b)
    V, F = [], []                                                              # head: broad above, a small chin
    n, k = 56, 30
    for i in range(k + 1):
        t = math.pi * i / k
        z = math.cos(t)
        r = math.sin(t) * (1.0 + 0.30 * z) * (1 if z > 0 else 1 - 0.20 * z * z)
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append((0.285 * r * math.cos(a), 0.235 * r * math.sin(a), 0.26 + 0.285 * z))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    mesh("AlHead", V, F, sk, parent=hd)
    st = [m for m in mood]

    def val(f, d):
        v = d[st[0][1]]
        for (q, k_) in st:
            if f >= q:
                u = min(1.0, (f - q) / 5)
                v = v + (d[k_] - v) * (1 - (1 - u) ** 3)
        return v
    g = random.Random(seed)
    bl = sorted(g.uniform(0, N) for _ in range(N // 45 + 1))
    lk = look or (lambda f: (0.0, 0.0))
    eyes = []
    for sg in (-1, 1):
        q = empty((sg * 0.125, -0.195, 0.27), "AlEy", hd)
        q.rotation_euler = (math.radians(6), math.radians(sg * 24), math.radians(sg * 24))
        o = sphere(0.098, (0, 0, 0), bk, q, 40, 0.80, 0.52, 1.18)
        del o
        gl = sphere(0.020, (0, 0, 0), wh, q, 14, 1, 0.5, 1)
        g2 = sphere(0.010, (0, 0, 0), wh, q, 12, 1, 0.5, 1)
        x6.curves(gl, "location", fs, [(-0.022 + 0.022 * lk(f)[0], -0.049, 0.042 + 0.024 * lk(f)[1]) for f in fs])
        x6.curves(g2, "location", fs, [(0.022 + 0.022 * lk(f)[0], -0.050, -0.030 + 0.024 * lk(f)[1]) for f in fs])
        zz = dict(flat=1.0, smile=0.94, wow=1.26, bored=0.48)
        xx = dict(flat=1.0, smile=1.04, wow=1.22, bored=1.0)
        x6.curves(q, "scale", fs, [(val(f, xx), val(f, xx), val(f, zz) * max(0.08, min([1.0] + [abs(f - c) / 3.0 for c in bl]))) for f in fs])
        eyes.append(q)
    M = dict(smile=tube([(0.085 * math.sin(a), -0.186 - 0.014 * math.cos(a), 0.112 - 0.050 * math.cos(a)) for a in np.linspace(-1.25, 1.25, 13)], 0.0095, dk, hd, 8),
             flat=tube([(-0.045, -0.196, 0.085), (0, -0.202, 0.085), (0.045, -0.196, 0.085)], 0.0085, dk, hd, 8),
             bored=tube([(0.055 * math.sin(a), -0.190 - 0.008 * math.cos(a), 0.050 + 0.034 * math.cos(a)) for a in np.linspace(-1.1, 1.1, 11)], 0.0085, dk, hd, 8),
             wow=sphere(0.038, (0, -0.186, 0.078), dk, hd, 24, 1, 0.5, 1.35))
    for nm, o in M.items():
        on = [(q, k_ == nm) for q, k_ in st]
        key(o, "hide_render", [(-20, not on[0][1], "CONSTANT")] + [(q, not v, "CONSTANT") for q, v in on])
    for sg in (-1, 1):
        tube([(sg * 0.07, 0, 0.53), (sg * 0.10, -0.01, 0.66), (sg * 0.17, -0.03, 0.74)], 0.010, sk, hd, 8)
        sphere(0.030, (sg * 0.175, -0.03, 0.75), x6.emit6("AlA", (1.0, 0.80, 0.25), 1.6) if not sh else dk, hd, 16)
    if sh:                                                                     # sunglasses and a little earpiece
        gm = mat6("ShadeL", (0.02, 0.02, 0.025), 0.08, 0.9, coat=1.0)
        for sg in (-1, 1):
            o = box((0.185, 0.03, 0.125), (sg * 0.105, -0.245, 0.275), gm, 0.03, (4, 0, sg * 17), hd)
            tube([(sg * 0.19, -0.20, 0.30), (sg * 0.29, -0.06, 0.30)], 0.012, gm, hd, 8)
        box((0.05, 0.025, 0.02), (0, -0.265, 0.295), gm, 0.005, parent=hd)
        box((0.06, 0.02, 0.20), (0, -0.178, 0.60), mat6("BtD", (0.07, 0.06, 0.08), 0.35, 0.5), 0.01, (8, 0, 0), b)
        mesh("Shirt", [(-0.07, -0.158, 0.78), (0.07, -0.158, 0.78), (0, -0.196, 0.50)], [(0, 1, 2)], mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), parent=b, smooth=False, solid=0.004)
    w = 0.16
    h = hop or (lambda f: 0.0)
    x6.curves(b, "location", fs, [(0, 0, h(f)) for f in fs])
    x6.curves(b, "scale", fs, [(1 - 0.006 * math.sin(f * w + seed), 1, 1 + 0.010 * math.sin(f * w + seed)) for f in fs])
    ln = lean or (lambda f: (0.0, 0.0, 0.0))
    x6.curves(hd, "rotation_euler", fs, [(ln(f)[0] + 0.03 * math.sin(f * 0.11 + seed), ln(f)[1] + 0.04 * math.sin(f * 0.07 + seed), ln(f)[2] + 0.25 * lk(f)[0]) for f in fs])
    for sg, fn in ((1, L), (-1, R)):
        fn = fn or (lambda f, sg=sg: (sg * 0.29, -0.04, 0.42))
        hh = empty((0, 0, 0), "AlHd", b)
        sphere(0.045, (0, 0, 0), sk, hh, 20, 1, 1, 0.8)
        for a in (-38, 0, 38):
            r_ = math.radians(a)
            tube([(0, 0, 0), (0.045 * math.sin(r_), -0.050 * math.cos(r_), 0.005), (0.062 * math.sin(r_), -0.085 * math.cos(r_), 0.022)], 0.014, sk, hh, 8)
        S_ = Vector((sg * 0.135, 0, 0.74))
        P = [Vector(fn(f)) for f in fs]
        x6.curves(hh, "location", fs, [tuple(p) for p in P])
        E = []
        for p in P:                                                            # the elbow sags outwards and down
            d = (p - S_).length
            bend = max(0.0, 0.42 - d) * 0.6
            E.append((S_ + p) / 2 + Vector((sg * bend * 0.8, 0.02, -bend * 0.7)))
        sphere(0.042, (0, 0, 0), su, b, 16)
        jo = sphere(0.040, (0, 0, 0), su, b, 16)
        x6.curves(jo, "location", fs, [tuple(q) for q in E])
        for A, B, m, r in ((lambda i: S_, lambda i: E[i], su, 0.042), (lambda i: E[i], lambda i: P[i], sk if not sh else su, 0.032)):
            u = cyl(r, 1.0, (0, 0, 0), m, parent=b, n=16)
            x6.curves(u, "location", fs, [tuple((A(i) + B(i)) / 2) for i in range(len(fs))])
            x6.curves(u, "rotation_euler", fs, _unwrap([(B(i) - A(i)).to_track_quat("Z", "Y").to_euler() for i in range(len(fs))]))
            x6.curves(u, "scale", fs, [(1, 1, (B(i) - A(i)).length) for i in range(len(fs))])
    return e


def _unwrap(E):
    out = [tuple(E[0])]
    for e in E[1:]:
        e = e.copy()
        e.make_compatible(_eul(out[-1]))
        out.append(tuple(e))
    return out


def _eul(t):
    from mathutils import Euler
    return Euler(t)


def ufo10(loc, N, s=1.0, parent=None, dome=True, legs=1.0):
    """flying saucer, about 2.4 * s wide"""
    e = empty(loc, "Ufo", parent)
    e.scale = (s,) * 3
    st, dk = mat6("UfoS", (0.74, 0.77, 0.84), 0.22, 0.6, metal=0.75), mat6("UfoD", (0.22, 0.24, 0.32), 0.35, 0.5, metal=0.5)
    kit3.lathe([(0.001, 0.0), (0.34, 0.0), (0.48, 0.05), (1.00, 0.24), (1.18, 0.34), (1.20, 0.38), (1.16, 0.42), (0.80, 0.53), (0.46, 0.60), (0.40, 0.61), (0.001, 0.61)], (0, 0, 0.42), st, (0, 0, 0), e, 96)
    torus(1.19, 0.045, (0, 0, 0.80), dk, (0, 0, 0), e, 96, 12)
    ms = [x6.emit6(f"UfL{i}", c, 3.0) for i, c in enumerate(((0.35, 1.0, 0.55), (1.0, 0.80, 0.25), (1.0, 0.35, 0.60)))]
    for i in range(18):
        a = 2 * math.pi * i / 18
        sphere(0.055, (1.06 * math.cos(a), 1.06 * math.sin(a), 0.885), ms[i % 3], e, 14, 1, 1, 0.7)
        sphere(0.045, (0.86 * math.cos(a), 0.86 * math.sin(a), 0.595), ms[(i + 1) % 3], e, 12, 1, 1, 0.7)
    if dome:
        from p6 import glass6
        kit3.lathe([(0.42, 0.0), (0.41, 0.12), (0.36, 0.25), (0.26, 0.35), (0.13, 0.41), (0.001, 0.43)], (0, 0, 1.02), glass6("UfoG", (0.80, 1.0, 0.92), (0.25, 0.75, 0.60), 1.6, 0.6), (0, 0, 0), e, 64)
    if legs:
        for a in (90, 210, 330):
            c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
            tube([(0.55 * c, 0.55 * d, 0.50), (0.90 * c, 0.90 * d, 0.05)], 0.035, dk, e, 12)
            cyl(0.13, 0.04, (0.92 * c, 0.92 * d, 0), dk, parent=e, n=28, origin="b")
    fs = list(range(0, N + 3))
    x6.curves(e, "rotation_euler", fs, [(0, 0, f * 0.010) for f in fs])
    return e


def vitrine10(loc, N, s=1.0, text="EARTH WOOD", sub="priceless", parent=None, h=1.0):
    """museum pedestal with a glass case on it; the floor of the case is at h"""
    from p6 import glass6
    e = empty(loc, "Vitrine", parent)
    e.scale = (s,) * 3
    wt = mat6("VtW", (0.95, 0.95, 0.97), 0.4, 0.4, coat=0.2)
    box((1.10, 0.62, h - 0.06), (0, 0, (h - 0.06) / 2), wt, 0.015, parent=e)
    box((1.18, 0.70, 0.06), (0, 0, h - 0.03), goldm(), 0.01, parent=e)
    box((1.02, 0.54, 0.02), (0, 0, h + 0.01), mat6("VtV", (0.42, 0.04, 0.10), 0.9), 0.005, parent=e)
    gl = glass6("VtG", (0.97, 0.99, 1.0), (0.55, 0.75, 0.90), 3.2, 0.35)
    o = box((1.10, 0.62, 0.62), (0, 0, h + 0.32), gl, 0.01, parent=e)
    o.visible_shadow = False
    for x in (-0.55, 0.55):
        for y in (-0.31, 0.31):
            box((0.018, 0.018, 0.63), (x, y, h + 0.32), goldm(), 0.002, parent=e)
    for y in (-0.31, 0.31):
        box((1.12, 0.018, 0.018), (0, y, h + 0.635), goldm(), 0.002, parent=e)
    for x in (-0.55, 0.55):
        box((0.018, 0.64, 0.018), (x, 0, h + 0.635), goldm(), 0.002, parent=e)
    box((0.80, 0.02, 0.26), (0, -0.318, h - 0.32), goldm(), 0.01, parent=e)
    say(text, (0, -0.332, h - 0.34), 0.115, ink(), depth=0.012, parent=e)
    say(sub, (0, -0.332, h - 0.425), 0.055, ink(), depth=0.010, parent=e)
    return e


def ropes10(P, parent=None, h=0.72, col=(0.62, 0.04, 0.09)):
    """gold posts with a velvet rope from one to the next"""
    for x, y in P:
        cyl(0.12, 0.025, (x, y, 0), goldm(), parent=parent, n=32, origin="b")
        cyl(0.018, h, (x, y, 0), goldm(), parent=parent, n=14, origin="b")
        sphere(0.038, (x, y, h + 0.02), goldm(), parent, 18)
    m = mat6(f"Rope{col}", col, 0.8, 0.2)
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        tube([(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, h - 0.06 - 0.20 * (1 - (2 * u - 1) ** 2)) for u in np.linspace(0, 1, 15)], 0.022, m, parent, 10)


def subscribe10(loc, N, press, s=1.0, parent=None):
    """big red button that says SUBSCRIBE; at `press` it goes down and turns grey: done"""
    e = empty(loc, "Subs", parent)
    e.scale = (s,) * 3
    b = empty((0, 0, 0), "SubB", e)
    rd, gy = mat6("SubR", (0.93, 0.05, 0.07), 0.28, 0.5, coat=0.6), mat6("SubG", (0.16, 0.62, 0.28), 0.28, 0.5, coat=0.6)
    wh = mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3)
    a = box((3.3, 0.34, 0.86), (0, 0, 0), rd, 0.16, parent=b)
    t = say("SUBSCRIBE", (0, -0.17, -0.17), 0.44, wh, depth=0.05, parent=b)
    hide(a, None, press + 1)
    hide(t, None, press + 1)
    a = box((3.3, 0.34, 0.86), (0, 0, 0), gy, 0.16, parent=b)
    t = say("SUBSCRIBED", (0, -0.17, -0.17), 0.42, wh, depth=0.05, parent=b)
    hide(a, press + 1)
    hide(t, press + 1)
    key(b, "location", [(press - 2, (0, 0, 0), "QUAD_IN"), (press, (0, 0.16, 0), "BACK_OUT"), (press + 9, (0, 0, 0))])
    key(b, "scale", [(press - 2, (1, 1, 1), "QUAD_IN"), (press, (0.95, 1, 0.93), "BACK_OUT"), (press + 9, (1, 1, 1))])
    return e


def cursor10(loc, s=1.0, parent=None):
    """the white hand-free arrow of a computer, tip at the origin"""
    P = [(0, 0), (0, -1.0), (0.24, -0.77), (0.41, -1.16), (0.57, -1.09), (0.40, -0.71), (0.72, -0.70)]
    e = empty(loc, "Cursor", parent)
    for k, (sc, m, y) in enumerate(((1.0, mat6("CurK", (0.04, 0.04, 0.05), 0.5), 0.03), (0.80, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), 0.0))):
        c = (0.24, -0.58)
        V = [((x - c[0]) * sc * s + c[0] * s, y * s - 0.02 * s, (z - c[1]) * sc * s + c[1] * s) for x, z in P]
        mesh("Cur", V, [tuple(range(7))], m, parent=e, smooth=False, solid=0.10 * s)
    return e


def screen10(loc, N, img, w=3.2, parent=None, bar=(1, 100), rz=0):
    """big flat TV with a picture and a red progress bar that reaches the end"""
    h = w * 9 / 16
    e = empty(loc, "Tv10", parent)
    e.rotation_euler.z = math.radians(rz)
    bk = mat6("TvB", (0.03, 0.03, 0.035), 0.3, 0.5, coat=0.4)
    box((w + 0.14, 0.10, h + 0.14), (0, 0, h / 2 + 0.35), bk, 0.03, parent=e)
    for x in (-w * 0.3, w * 0.3):
        box((0.10, 0.6, 0.36), (x, 0, 0.16), bk, 0.01, parent=e)
    o = mesh("TvS", [(-w / 2, -0.056, 0.35), (w / 2, -0.056, 0.35), (w / 2, -0.056, 0.35 + h), (-w / 2, -0.056, 0.35 + h)], [(0, 1, 2, 3)], imgmat(img), parent=e, smooth=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    del o
    gr, rd = x6.emit6("BarG", (0.75, 0.75, 0.78), 0.8), x6.emit6("BarR", (1.0, 0.06, 0.06), 1.8)
    L_ = w * 0.94
    box((L_, 0.02, 0.05), (0, -0.07, 0.35 + 0.16), gr, 0, parent=e)
    q = empty((-L_ / 2, -0.075, 0.35 + 0.16), "BarH", e)
    box((1, 0.03, 0.06), (0.5, 0, 0), rd, 0, parent=q)
    kn = sphere(0.065, (0, -0.085, 0.35 + 0.16), rd, e, 24, 1, 0.5, 1)
    fs = list(range(0, N + 3))
    u = [0.90 + 0.10 * min(1, max(0, (f - bar[0]) / (bar[1] - bar[0]))) for f in fs]
    x6.curves(q, "scale", fs, [(L_ * a, 1, 1) for a in u])
    x6.curves(kn, "location", fs, [(-L_ / 2 + L_ * a, -0.085, 0.35 + 0.16) for a in u])
    return e


def imgmat(img, em=1.0):
    nm = f"Img{img}"
    m = bpy.data.materials.get(nm)
    if m:
        return m
    m = bpy.data.materials.new(nm)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    t, e, o = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
    t.image = bpy.data.images.load(img)
    e.inputs[1].default_value = em
    nt.links.new(t.outputs[0], e.inputs[0])
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def ring10(r=0.11, parent=None, loc=(0, 0, 0), stone=0.075):
    """diamond ring; the finger hole looks along y, the stone is on top"""
    e = empty(loc, "Ring10", parent)
    torus(r, r * 0.14, (0, 0, 0), goldm(), (90, 0, 0), e, 56, 12)
    b = p6.brilliant(stone, (0, 0, r + stone * 0.62), e, True)
    for a in range(4):
        q = math.radians(45 + 90 * a)
        tube([(0.3 * stone * math.cos(q), 0.3 * stone * math.sin(q), r), (0.85 * stone * math.cos(q), 0.85 * stone * math.sin(q), r + stone * 0.75)], stone * 0.07, goldm(), e, 8)
    return e, b


def joined(e, name="Joined", loc=(0, 0, -60)):
    """everything under the root e as one mesh object (for thousands of copies); e itself goes away"""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    obs = [o for o in [e, *e.children_recursive] if o.type == "MESH"]
    inv = e.matrix_world.inverted()
    V, F, I, M, sm = [], [], [], [], []
    for o in obs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        n, t = len(me.vertices), inv @ o.matrix_world
        c = np.empty(n * 3, np.float32)
        me.vertices.foreach_get("co", c)
        T_ = np.array(t)
        k = sum(len(v) for v in V)
        V.append(c.reshape(-1, 3) @ T_[:3, :3].T + T_[:3, 3])
        ix = []
        for s in o.material_slots:
            if s.material not in M:
                M.append(s.material)
            ix.append(M.index(s.material))
        for p in me.polygons:
            F.append(tuple(v + k for v in p.vertices))
            I.append(ix[p.material_index] if ix else 0)
            sm.append(p.use_smooth)
        ev.to_mesh_clear()
    out = mesh(name, np.concatenate(V).tolist(), F, None, loc, False, mats=M, idx=I)
    out.data.polygons.foreach_set("use_smooth", sm)
    for o in [*e.children_recursive, e]:
        bpy.data.objects.remove(o)
    return out
