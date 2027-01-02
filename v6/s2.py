"""Hook, part 2 (150 frames): the atom that does not exist any more. Shells of electrons collapse into a zero, the camera flies through it"""
from k6 import *  # noqa: F401,F403
from k6 import S, bpy, ease, empty, flight, key, kit3, light, link, math, mesh, new_mat, np, number, random, setup, srgb, vis  # noqa: F401
from mathutils import Quaternion, Vector

N = 150
BOOM, ZERO = 91, 108
SHELLS = [(2, 1.38), (8, 1.85), (18, 2.38), (32, 2.94), (32, 3.50), (18, 4.06), (8, 4.60)]


def emi(name, col, s, alpha=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value, em.inputs[1].default_value = (*srgb(col), 1), s
    out = nt.nodes["Material Output"].inputs[0]
    if alpha is None:
        nt.links.new(em.outputs[0], out)
        return m, em.inputs[1]
    tr, mx = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    at = nt.nodes.new("ShaderNodeAttribute")                                   # the trail melts away behind the electron
    at.attribute_name = "fade"
    mu = nt.nodes.new("ShaderNodeMath")
    mu.operation = "MULTIPLY"
    mu.inputs[1].default_value = alpha
    nt.links.new(at.outputs["Fac"], mu.inputs[0])
    nt.links.new(mu.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out)
    return m, mu.inputs[1]


def ring(n, rad, mats, seed, sgn):
    """one orbit: thin line, n electrons with trails; lies in xz (faces -y), turns around y"""
    V, F, M, A = [], [], [], []

    def tube(a0, a1, r0, r1, f0, f1, k, mi, closed=False):
        o = len(V)
        for i in range(k + 1):
            u = i / k
            a, r = a0 + (a1 - a0) * u, r0 + (r1 - r0) * u
            for j in range(6):
                b = 2 * math.pi * j / 6
                q = rad + r * math.cos(b)
                V.append((q * math.cos(a), r * math.sin(b), q * math.sin(a)))
                A.append(f0 + (f1 - f0) * u)
        for i in range(k):
            for j in range(6):
                F.append((o + i * 6 + j, o + i * 6 + (j + 1) % 6, o + (i + 1) * 6 + (j + 1) % 6, o + (i + 1) * 6 + j))
                M.append(mi)
    tube(0, 2 * math.pi, 0.0055, 0.0055, 1, 1, 128, 0)
    for e in range(n):
        a = 2 * math.pi * e / n
        L = min(0.55, 2 * math.pi / n * 0.55)
        tube(a - sgn * L, a, 0.003, 0.024, 0.0, 1.0, 18, 1)
        o = len(V)
        p = np.array([rad * math.cos(a), 0, rad * math.sin(a)])
        for i in range(9):
            t = math.pi * i / 8
            for j in range(12):
                b = 2 * math.pi * j / 12
                V.append(tuple(p + 0.052 * np.array([math.sin(t) * math.cos(b), math.cos(t), math.sin(t) * math.sin(b)])))
                A.append(1)
        for i in range(8):
            for j in range(12):
                F.append((o + i * 12 + j, o + i * 12 + (j + 1) % 12, o + (i + 1) * 12 + (j + 1) % 12, o + (i + 1) * 12 + j))
                M.append(2)
    me = bpy.data.meshes.new("Orbit")
    me.from_pydata(V, [], F)
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", np.array(M, np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    at = me.attributes.new("fade", "FLOAT", "POINT")
    at.data.foreach_set("value", np.array(A, np.float32))
    o = bpy.data.objects.new("Orbit", me)
    link(o)
    o.rotation_mode = "QUATERNION"
    o.visible_shadow = False
    return o


def pack(n, r, seed=2):
    """n balls pressed into one lump"""
    g = np.random.default_rng(seed)
    P = g.normal(size=(n, 3)) * r * 3
    for it in range(260):
        d = P[:, None] - P[None]
        l = np.linalg.norm(d, axis=-1) + np.eye(n) * 9  # noqa: E741
        push = np.clip(1.86 * r - l, 0, None)[..., None] * d / l[..., None]
        P = P + 0.45 * push.sum(1) - P * (0.035 if it < 200 else 0.006)
    return P


def build():
    setup(N, blur=0.5, bounces=(4, 2, 3, 3, 12))
    world((0.030, 0.045, 0.105), (0.050, 0.060, 0.115), 0.20, (0.55, 0.65, 1.0))           # noqa: F405
    light("AREA", (-5, -7, 6), 900, 3.0, (1.0, 0.86, 0.66), (0, 0, 0))
    light("AREA", (7, 3, 1), 800, 3.0, (0.35, 0.55, 1.0), (0, 0, 0))
    light("AREA", (0, -9, -5), 160, 5.0, (1.0, 0.6, 0.4), (0, 0, 0))
    r = random.Random(4)
    core, glow = emi("Core", (1.0, 0.62, 0.20), 5.0)
    # ---- nucleus: 118 protons, 176 neutrons
    pm = flat_mat("Proton", (1.0, 0.44, 0.06), 0.24, 0.5, coat=0.5)                          # noqa: F405
    nm = flat_mat("Neutron", (0.80, 0.86, 0.98), 0.24, 0.5, coat=0.5)                        # noqa: F405
    em = []
    for m, c in ((pm, (1.0, 0.36, 0.04)), (nm, (0.55, 0.70, 1.0))):
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Emission Color"].default_value = (*srgb(c), 1)
        em.append(b.inputs["Emission Strength"])
        for f, v in ((1, 0.10), (BOOM - 12, 0.12), (BOOM - 2, 2.6), (BOOM + 3, 3.0), (BOOM + 16, 0.4)):
            b.inputs["Emission Strength"].default_value = v
            b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    P = pack(294, 0.125)
    me = []
    for m in (pm, nm):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=0.125)
        q = bpy.context.object
        q.data.polygons.foreach_set("use_smooth", np.ones(len(q.data.polygons), bool))
        q.data.materials.append(m)
        me.append(q.data)
        bpy.data.objects.remove(q)
    idx = list(range(294))
    r.shuffle(idx)
    for i in idx:
        o = bpy.data.objects.new("n", me[0 if idx[i] < 118 else 1])
        link(o)
        p = P[i]
        d = p / (np.linalg.norm(p) + 1e-6)
        ph = [r.uniform(0, 6.28) for _ in range(3)]
        sp, far = r.uniform(0.8, 1.3), r.uniform(5, 15)
        for f in list(range(0, BOOM, 3)) + list(range(BOOM, BOOM + 30, 1)):
            j = 0.018 + 0.055 * max(0.0, (f - BOOM + 26) / 26) ** 2 * (f < BOOM)
            w = Vector([j * math.sin(f * 0.55 * sp + a) for a in ph])
            c = 1 - 0.16 * ease((f - BOOM + 12) / 11) * (f < BOOM)
            if f < BOOM:
                o.location, s = Vector(p * c) + w, 1.0
            else:
                u = (f - BOOM) / 29
                g = 1 - (1 - u) ** 2.6
                o.location, s = Vector(p * 0.84 + d * far * g), max(0.0, 1 - u) ** 0.8
            o.scale = (s,) * 3
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("scale", frame=f)
        kit3.linear(o)
        vis(o, None, BOOM + 29)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=0.55)
    q = bpy.context.object
    q.data.materials.append(core)
    for f, v in ((1, 3.0), (BOOM - 12, 3.0), (BOOM - 1, 16.0), (BOOM + 2, 60.0), (BOOM + 9, 0.0)):
        glow.default_value = v
        glow.keyframe_insert("default_value", frame=f)
    key(q, "scale", [(1, (0.9,) * 3), (BOOM - 1, (0.9,) * 3, "QUAD_OUT"), (BOOM + 3, (2.3,) * 3, "QUAD_IN"), (BOOM + 9, (0.01,) * 3)])
    vis(q, None, BOOM + 9)
    lp = light("POINT", (0, 0, 0), 0, 0.5, (1.0, 0.66, 0.34))
    for f, v in ((1, 90), (BOOM - 12, 90), (BOOM - 1, 700), (BOOM + 2, 3500), (BOOM + 14, 0)):
        lp.data.energy = v
        lp.data.keyframe_insert("energy", frame=f)
    # ---- shells
    line, la = emi("OrbitLine", (0.34, 0.55, 0.95), 1.0, 0.4)
    trail, ta = emi("Trail", (0.30, 0.66, 1.0), 2.4, 0.8)
    ele, es = emi("Electron", (0.62, 0.86, 1.0), 6.0)
    front = Quaternion()
    k = 0
    for si, (n, rad) in enumerate(SHELLS):
        parts = max(1, math.ceil(n / 8))
        for j in range(parts):
            m = n // parts + (j < n % parts)
            sg = 1 if k % 2 else -1
            o = ring(m, rad, (line, trail, ele), k, sg)
            ax = Vector((math.sin(k * 2.399), 0.35 * math.cos(k * 1.7), math.cos(k * 2.399))).normalized()
            tilt = Quaternion(ax, math.radians(28 + 54 * ((k * 0.618) % 1)))
            w = sg * (0.115 - 0.010 * si)
            a0 = r.uniform(0, 6.28)
            last = None
            for f in range(0, ZERO + 3):
                u = ease((f - BOOM - 1 - si * 0.5) / (ZERO - BOOM - 2), "in") if f > BOOM else 0.0
                kick = 1 + 0.34 * math.sin(math.pi * min(1, max(0, (f - BOOM) / 10))) * (f > BOOM) * (1 - u)
                q = tilt.slerp(front, ease(max(0.0, (f - BOOM) / (ZERO - BOOM - 2)), "s")) @ Quaternion((0, 1, 0), a0 + w * f + sg * 2.5 * u)
                if last is not None and q.dot(last) < 0:
                    q.negate()
                last = q
                s = (1 + (2.02 / rad - 1) * u) * kick * ease((f + 6) / 26 - si * 0.02, "out")
                o.rotation_quaternion, o.scale = q, (s, s, s)
                o.keyframe_insert("rotation_quaternion", frame=f)
                o.keyframe_insert("scale", frame=f)
            kit3.linear(o)
            vis(o, None, ZERO + 2)
            k += 1
    for f, a, b in ((1, 0.38, 0.75), (BOOM, 0.38, 0.75), (ZERO - 2, 1.0, 1.0)):
        la.default_value, ta.default_value = a, b
        la.keyframe_insert("default_value", frame=f)
        ta.keyframe_insert("default_value", frame=f)
    # ---- the zero
    zm = flat_mat("ZeroGold", (1.0, 0.68, 0.12), 0.25, 0.6, metal=0.2, coat=0.4)             # noqa: F405
    b = next(n for n in zm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = (*srgb((1.0, 0.62, 0.08)), 1)
    for f, v in ((ZERO - 1, 4.0), (ZERO + 2, 1.6), (ZERO + 14, 0.30)):
        b.inputs["Emission Strength"].default_value = v
        b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    z = number("0", (0, 0, 0), 5.0, zm, 0.22)
    z.data.align_y = "CENTER"
    key(z, "scale", [(ZERO - 1, (0.78,) * 3, "BACK_OUT"), (ZERO + 9, (1, 1, 1), "LINEAR"), (N, (1.0,) * 3)])
    vis(z, ZERO - 1)
    zl = light("POINT", (0, -2.0, 0), 0, 1.0, (1.0, 0.72, 0.3))
    for f, v in ((ZERO - 2, 0), (ZERO, 900), (ZERO + 14, 60)):
        zl.data.energy = v
        zl.data.keyframe_insert("energy", frame=f)
    # ---- daylight inside the hole
    day, ds = emi("Day", (0.95, 0.97, 1.0), 0.0)
    V = [(0, 0, 0)] + [(1.0 * math.cos(a), 0, 1.9 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 73)[:-1]]
    d = mesh("Day", V, [(0, i + 1, (i + 1) % 72 + 1) for i in range(72)], day)
    d.location = (0, 1.0, 0)
    for f, v in ((ZERO + 11, 0.0), (ZERO + 15, 0.95), (ZERO + 30, 1.3), (N, 3.0)):
        ds.default_value = v
        ds.keyframe_insert("default_value", frame=f)
    vis(d, ZERO + 11)
    # ---- dust that gives the flight its depth
    dm, _ = emi("Speck", (0.65, 0.78, 1.0), 1.6)
    V, F = [], []
    for i in range(420):
        p = np.array([r.uniform(-16, 16), r.uniform(-15, 22), r.uniform(-10, 10)])
        if math.hypot(p[0], p[2]) < 1.3 or np.linalg.norm(p) < 2:
            continue
        s, o = r.uniform(0.006, 0.020), len(V)
        V += [tuple(p + s * np.array(v)) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        F += [(o, o + 2, o + 4), (o + 2, o + 1, o + 4), (o + 1, o + 3, o + 4), (o + 3, o, o + 4), (o + 2, o, o + 5), (o + 1, o + 2, o + 5), (o + 3, o + 1, o + 5), (o, o + 3, o + 5)]
    mesh("Specks", V, F, dm)
    for t in bpy.data.node_groups:
        pass
    flight([
        (0, (0.25, -1.25, 0.10), (0, 0, 0), 30, 0.55, 5),
        (8, (0.9, -2.6, 0.5), (0, 0, 0), 30, 1.9, 5),
        (30, (8.3, -6.4, 4.2), (0, 0, 0), 32, 10.5, 5),
        (56, (6.1, -8.0, 1.6), (0, 0, 0), 32, 9.6, 5),
        (84, (1.9, -8.3, -1.1), (0, 0, 0), 33, 8.2, 5),
        (106, (0.25, -13.6, 0.15), (0, 0, 0), 34, 13, 5),
        (124, (0.0, -11.2, 0.0), (0, 0, 0), 34, 11, 6),
        (138, (0.0, -5.6, 0.0), (0, 1, 0), 32, 5.5, 8),
        (150, (0.0, 0.2, 0.0), (0, 6, 0), 28, 5, 12),
    ], smooth=2.6, drift=0.004, shakes=((BOOM, 0.22, 18), (ZERO, 0.16, 16)))
    return N
