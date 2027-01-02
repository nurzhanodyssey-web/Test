"""Things of video 6 on top of the older kits: clear gems, tipping truck, billboard, steps"""
from x6 import *  # noqa: F401,F403
from x6 import M, S, Quaternion, Vector, vis, bpy, box, cyl, emit6, empty, flat_mat, goldm, hide, ink, key, kit3, light, link, mat6, math, mesh, np, number, pr4, random, sphere, srgb, text, track, tube  # noqa: F401
import pr
import k6
import s1
import x6


def gemlook(name, front=(0.97, 0.985, 1.0), back=(0.90, 0.95, 1.0), ior=2.0, refl=0.55, glow=0.0):
    """refracting stone, as the amber crystal of the hook but of any colour"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    k = dict(s1.GEMC)
    s1.GEMC.update(front=front, back=back, ior=ior, refl=refl, glow=glow)
    m = s1.gemmat()
    s1.GEMC.update(k)
    m.name = name
    return m


def brilliant(r=1.0, loc=(0, 0, 0), parent=None, clear=True, name="Brill", tint=(0.86, 0.93, 1.0)):
    """brilliant cut; clear = real refraction (close shots), otherwise toned facets (heaps)"""
    o = pr.diamond(loc, r, parent=parent, tint=tint, name=name)
    if clear:
        o.data.materials.clear()
        o.data.materials.append(gemlook("Clear6"))
    return o


def fire(at, s=1.0, glossy=True):
    """what a clear stone shows in its facets: grey cards and a few coloured sparks around it, not seen by the camera itself"""
    g = mat6("Card6", (0.20, 0.25, 0.36), 0.9, 0.0)
    for dx, dy, dz, w, h, m in ((-.17, .02, .04, .030, .12, g), (.16, .10, .05, .035, .12, g), (-.02, -.10, -.16, .10, .07, emit6("FireX", (0.80, 0.88, 1.0), 0.85)), (.10, -.17, -.02, .03, .05, emit6("FireX", (0.80, 0.88, 1.0), 0.85)),
                                (-.10, -.12, .12, .022, .022, emit6("FireA", (1.0, 0.45, 0.12), 3.0)), (.13, -.10, -.06, .020, .020, emit6("FireB", (0.15, 0.55, 1.0), 3.0)),
                                (.05, -.14, .15, .018, .018, emit6("FireC", (0.55, 1.0, 0.45), 2.0)), (-.14, .10, -.10, .020, .020, emit6("FireD", (0.85, 0.30, 1.0), 2.4)), (.0, -.06, .19, .05, .05, emit6("FireW", (1, 1, 1), 3.5))):
        q = mesh("Card", [(-w * s, 0, -h * s), (w * s, 0, -h * s), (w * s, 0, h * s), (-w * s, 0, h * s)], [(0, 1, 2, 3)], m)
        q.location = (at[0] + dx * s, at[1] + dy * s, at[2] + dz * s)
        q.rotation_euler = Vector((dx, dy, dz)).to_track_quat("Y", "Z").to_euler()
        q.visible_camera = q.visible_shadow = q.visible_diffuse = False
        q.visible_glossy = glossy


def cone(src, at, rb, h, n, r, seed=1, pw=1.15, name="Cone", flat=None):
    """a heap: copies of src on (and just under) a cone that stands at `at`; scale.z of the object lets it grow; flat = discs lie more or less level (spread in radians)"""
    g = np.random.default_rng(seed)
    rho = rb * np.sqrt(g.uniform(0, 1, n))
    a = g.uniform(0, 2 * math.pi, n)
    wob = 1 + 0.10 * np.sin(a * 3 + seed) + 0.06 * np.sin(a * 7 + 2 * seed)
    z = h * np.clip(1 - rho / (rb * wob), 0, 1) ** pw - g.uniform(0, r * 1.2, n)
    o = x6.scatter(src, np.stack([rho * np.cos(a), rho * np.sin(a), np.maximum(z, r * 0.4)], 1), g.uniform(0.8, 1.2, n) if flat is None else g.uniform(0.97, 1.03, n), g.uniform(0, 6.28, n) if flat is None else g.normal(0, flat, n), name, seed)
    ax = g.normal(size=(n, 3))
    if flat is not None:
        ax[:, 2] = 0
    o.data.attributes["ax"].data.foreach_set("vector", (ax / np.linalg.norm(ax, axis=1)[:, None]).astype(np.float32).ravel())
    if flat is not None:
        o.data.attributes["s"].data.foreach_set("value", (r * g.uniform(0.97, 1.03, n)).astype(np.float32))
    o.location = at
    return o


def tipper(loc, rz=0, s=1.5, col=(0.96, 0.68, 0.08)):
    """dump truck whose bed tips: returns (root, bed, gate); tip(f) in degrees through tipkeys()"""
    t = pr.dump_truck(loc, rz, s, col, None)
    bed = next(c for c in t.children if c.name.startswith("Bed"))
    gate = min(bed.children, key=lambda c: abs(c.location.y - 5.3) + abs(c.location.x) + abs(c.dimensions.y - 0.08) * 5)
    return t, bed, gate


def tipkeys(bed, gate, seq, N):
    """seq = [(frame, angle)]"""
    hy, hz = 5.3, 1.0

    def a(f):
        q = np.interp(f, [s[0] for s in seq], [s[1] for s in seq])
        return math.radians(q)
    fs = range(0, N + 3)
    L, Ro, G, Gl = [], [], [], []
    gz = gate.location.z
    for f in fs:
        t = -a(f)                                                              # front goes up
        c, s_ = math.cos(t), math.sin(t)
        L.append((0, hy - (c * hy - s_ * hz), hz - (s_ * hy + c * hz)))
        Ro.append((t, 0, 0))
        g = -min(1.0, max(0.0, a(f) - 0.03) * 5) * (0.97 * math.pi - a(f))     # the gate falls open and hangs from its lower edge
        d = gz - hz
        G.append((g, 0, 0))
        Gl.append((0, hy - d * math.sin(g), hz + d * math.cos(g)))
    x6.curves(bed, "location", list(fs), L)
    x6.curves(bed, "rotation_euler", list(fs), Ro)
    x6.curves(gate, "rotation_euler", list(fs), G)
    x6.curves(gate, "location", list(fs), Gl)


def say(s, loc, h, mat=None, rot=(90, 0, 0), depth=0.06, name="Say", parent=None):
    """solid letters (Inter), h = height of a capital"""
    o = number(s, loc, h, mat, depth, rot, name=name)
    o.data.space_character = 0.98
    if parent:
        o.parent = parent
    return o


# ------------------------------------------------------------------ people who move: pieces of motion capture joined together
def perform(P, N, segs, at=(0, 0, 0), look=None, R="down", L="down", bl=7, blink=True, curl=None, wob=0.006, gs=1.0):
    """segs = [(frame, clip, start second, speed, face), ...]; at = (x, y, z) or fn(frame); look = point or fn(frame) -> (point, weight) in the world;
    R / L = gestures as in k5.act (in the person's own frame, which faces `face` of the running piece)"""
    import k5
    pos = at if callable(at) else (lambda f: at)
    lk = None
    if look is not None:
        g = look if callable(look) else (lambda f: (look, 0.85))

        def lk(f):
            p, w = g(f)
            a = pos(f)
            return (p[0] - a[0], p[1] - a[1], p[2] - a[2]), w
    a0, b0 = 0, N + 2
    n = b0 - a0 + 1
    OUT, W = {}, np.zeros(n)
    for i, (f0, clip, st, sp, face) in enumerate(segs):
        f1 = segs[i + 1][0] if i + 1 < len(segs) else b0
        a = max(a0, int(round(f0 - bl))) if i else a0
        b = min(b0, int(round(f1 + bl)))
        ik = {s: k5.hand(s, (0, 0), face, q, wob=wob, s=gs) for s, q in (("R", R), ("L", L)) if q != "down"}
        for c in list(kit3.fcurves(P.ob)):
            if "pose" in c.data_path:
                c.keyframe_points.clear()
        # the clip may not be started before its first second
        s0 = st - (f0 - a) / 30 * sp
        P.mocap(clip, a, b, start=max(0.0, s0), speed=sp, face=face, at=(0, 0), inplace=True, look=lk, ik=ik or None)
        s = np.clip((np.arange(a, b + 1) - (f0 - bl)) / (2 * bl), 0, 1) if i else np.ones(b - a + 1)
        s = s * s * (3 - 2 * s)
        D = {}
        for c in kit3.fcurves(P.ob):
            if "pose" not in c.data_path or not len(c.keyframe_points):
                continue
            co = np.empty(2 * len(c.keyframe_points), np.float32)
            c.keyframe_points.foreach_get("co", co)
            D.setdefault(c.data_path, {})[c.array_index] = np.interp(np.arange(a, b + 1), co[::2], co[1::2])
        for path, q in D.items():
            B = np.stack([q[j] for j in sorted(q)], 1)
            if path not in OUT:
                OUT[path] = np.repeat(B[:1], n, 0)
            A = OUT[path][a - a0:b - a0 + 1]
            if B.shape[1] == 4:
                B = np.where((A * B).sum(1, keepdims=True) < 0, -B, B)
            M_ = A * (1 - s[:, None]) + B * s[:, None]
            if B.shape[1] == 4:
                M_ /= np.linalg.norm(M_, axis=1, keepdims=True)
            OUT[path][a - a0:b - a0 + 1] = M_
            OUT[path][b - a0 + 1:] = M_[-1]
    fr = np.arange(a0, b0 + 1)
    for c in kit3.fcurves(P.ob):
        if c.data_path not in OUT:
            continue
        v = OUT[c.data_path][:, c.array_index]
        c.keyframe_points.clear()
        c.keyframe_points.add(n)
        co = np.empty(2 * n, np.float32)
        co[::2], co[1::2] = fr, v
        c.keyframe_points.foreach_set("co", co)
        c.keyframe_points.foreach_set("interpolation", np.full(n, 1, np.int32))
        c.update()
    base = P.ob.location.copy()
    if callable(at):
        x6.curves(P.ob, "location", fr, [tuple(base + Vector(pos(f))) for f in fr])
    else:
        P.ob.location = base + Vector(at)
    if blink:
        P.blink([13 + 37 * j + (len(segs) * 7 + j * j * 5) % 17 for j in range(1 + N // 37)])
    if curl is not None:
        P.curl(curl)
    return P


def path(pts):
    """pts = [(frame, (x, y, z)) or (frame, (x, y, z), 'hop', height)]: stands still / walks evenly between them; hop = a jump that ENDS at this point"""
    def fn(f):
        if f <= pts[0][0]:
            return pts[0][1]
        for p, q in zip(pts, pts[1:]):
            if f <= q[0]:
                u = (f - p[0]) / max(1e-6, q[0] - p[0])
                a, b = p[1], q[1]
                x = [a[i] + (b[i] - a[i]) * u for i in range(3)]
                if len(q) > 2 and q[2] == "hop":
                    x[2] += 4 * q[3] * u * (1 - u)
                return tuple(x)
        return pts[-1][1]
    return fn


def hopseg(f, face):
    """piece of motion for a jump that leaves the ground at frame f and lands 15 frames later"""
    return (f - 16, "13_39", 1.36 - 16 / 30, 1.0, face)


# ------------------------------------------------------------------ the stairs of the hook
def stairs(N, things=(0, 1, 2), cloth=True, lit=(), nums=True):
    """lit = {step: frame} -> the number of this step turns to gold light at the frame. Returns the number objects"""
    import rhino
    import s3
    dark = flat_mat("Step6", (0.115, 0.135, 0.185), 0.38, 0.45, coat=0.25)
    white = flat_mat("White6", (0.96, 0.96, 0.97), 0.45, 0.3)
    out = []
    for i, h in enumerate(s3.H):
        last = i == 4
        s3.block(s3.X(i), h, goldm("GoldStep", 0.34, 0.05) if last else dark)
        m = white if not last else dark
        if i in lit:
            m = flat_mat(f"Lit{i}", (0.96, 0.96, 0.97), 0.45, 0.3)
            b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            b.inputs["Emission Color"].default_value = (*srgb((1.0, 0.56, 0.06)), 1)
            for f, v, c in ((lit[i] - 2, 0.0, (0.9, 0.9, 0.91)), (lit[i] + 3, 1.5, (1.0, 0.52, 0.04)), (lit[i] + 16, 0.42, (1.0, 0.52, 0.04))):
                b.inputs["Emission Strength"].default_value = v
                b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
                b.inputs["Base Color"].default_value = (*c, 1)
                b.inputs["Base Color"].keyframe_insert("default_value", frame=f)
        o = number(s3.NUM[i], (s3.X(i), -s3.D / 2 - 0.03, h - 1.50 if i == 0 else h - 1.95 if not last else h - 3.0), 1.10 if i == 0 else 1.55 if not last else 2.4, m, 0.05)
        o.data.bevel_depth = 0.008
        out.append(o)
    from k6 import glassperson
    if 0 in things:
        glassperson(0, (s3.X(0) - 1.0, 0.1, s3.H[0]), 20, 1.3)
        glassperson(1, (s3.X(0) + 1.1, 0.4, s3.H[0]), -12, 1.3)
        glassperson(3, (s3.X(0) + 0.1, 1.2, s3.H[0]), 6, 1.3)
        for v in S.get("pulse", []):
            for f, x in ((1, 0.0), (301, 15.0), (901, 45.0)):
                v.outputs[0].default_value = x
                v.outputs[0].keyframe_insert("default_value", frame=f)
            kit3.linear(v.id_data)
    if 1 in things:
        for nm, at, fc, s in (("RhA_", (s3.X(1) - 0.85, -0.1, s3.H[1]), 24, 0.80), ("RhB_", (s3.X(1) + 0.95, 0.35, s3.H[1]), -20, 0.76)):
            o = rhino.build(bpy, nm, at, fc, s)
            k = o.data.shape_keys.key_blocks["turn" if nm == "RhA_" else "turnR"]
            for f in range(1, N + 2, 6):
                k.value = 0.35 * math.sin(f * 0.05 + (nm == "RhB_"))
                k.keyframe_insert("value", frame=f)
    if 2 in things:
        me = s1.gemmesh()
        me.materials.append(s1.gemmat())
        g = bpy.data.objects.new("Crystal", me)
        link(g)
        s1.cards((s3.X(2), -0.3, s3.H[2] + 1.55), 52)
        g.rotation_mode = "QUATERNION"
        fs = list(range(0, N + 3))
        x6.curves(g, "location", fs, [(s3.X(2), -0.3, s3.H[2] + 1.55 + 0.07 * math.sin(f * 0.09)) for f in fs])
        x6.curves(g, "rotation_quaternion", fs, [tuple(Quaternion((1, 0, 0), math.radians(52)) @ Quaternion((0, 0, 1), f * 0.035)) for f in fs])
    cyl(0.95, 0.38, (s3.X(3), -0.2, s3.H[3]), mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3), n=64, bevel=0.03, origin="b")
    if cloth:
        s3.cloth((s3.X(4), -0.25, s3.H[4]))
    return out


def dust(at, f0, n=26, rad=1.0, s=0.35, seed=1, life=26):
    """a flat cloud of dust that runs out from where something lands; rad = how far, s = size of the puffs"""
    s1.puffs((0, 0, -50), -100, 1, 1, 1, 0.1)                                  # makes the material
    m = bpy.data.materials["Dust6"]
    r = random.Random(seed)
    me = bpy.data.meshes.get("PuffMe")
    if not me:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1)
        o = bpy.context.object
        for p in o.data.polygons:
            p.use_smooth = True
        o.data.materials.append(m)
        me = o.data
        me.name = "PuffMe"
        bpy.data.objects.remove(o)
    fs = np.arange(0, life + 1, 1.0)
    u = fs / life
    g = 1 - (1 - u) ** 3
    for i in range(n):
        o = link(bpy.data.objects.new("Puff", me))
        o.visible_shadow = False
        a = 2 * math.pi * (i + r.uniform(-0.45, 0.45)) / n
        q, e = rad * r.uniform(0.45, 1.25), s * r.uniform(0.55, 1.35)
        z = e * (0.35 + 0.65 * g)
        x6.curves(o, "location", fs + round(f0), np.stack([at[0] + math.cos(a) * (0.18 * rad + q * g), at[1] + math.sin(a) * (0.18 * rad + q * g), at[2] + e * (0.25 + r.uniform(0.3, 0.9) * u)], 1))
        x6.curves(o, "scale", fs + round(f0), np.stack([z, z, z * 0.66], 1))
        x6.curves(o, "color", fs + round(f0), np.stack([u * 0 + 1, u * 0 + 1, u * 0 + 1, 0.62 * (1 - u) ** 1.3], 1))
        vis(o, round(f0), round(f0) + life)


def pebble(loc, r=0.2, seed=1, mat=None, flat=0.72, pts=15):
    """an edgy little stone"""
    import bmesh
    g = np.random.default_rng(seed)
    P = g.normal(size=(pts, 3))
    P = P / np.linalg.norm(P, axis=1)[:, None] * g.uniform(0.82, 1.1, (pts, 1)) * (1.1, 0.95, flat) * r
    bm = bmesh.new()
    for p in P:
        bm.verts.new(tuple(p))
    bmesh.ops.convex_hull(bm, input=list(bm.verts))
    me = bpy.data.meshes.new("Pebble")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat or kit3.noise_mat("PebbleM", (0.40, 0.39, 0.37), (0.60, 0.585, 0.56), 9, 0.95, 0.15, 0.6, 6, dist=0.02))
    o = link(bpy.data.objects.new("Pebble", me))
    b = o.modifiers.new("b", "BEVEL")
    b.width, b.segments = r * 0.07, 2
    o.location = loc
    return o


# ------------------------------------------------------------------ people of this video
def bighead(P, k=1.22):
    """children: the head (with hair and eyes) is bigger in proportion"""
    b = P.ob.pose.bones.get("neck03") or P.ob.pose.bones["head"]
    b.scale = (k,) * 3
    return P


def _bigeyes(k=0.30, r=0.030):
    """context: dolls built inside get larger eyes (children)"""
    import contextlib
    import cast

    @contextlib.contextmanager
    def c():
        old = cast.face

        def f(d, **kw):
            old(d, **kw)
            V = d["V"]
            for s in "LR":
                e = np.array(d["bones"][f"eye.{s}"]["head"], float)
                q = V - e
                w = np.exp(-(np.linalg.norm(q * (1, 0.7, 1), axis=1) / r) ** 4)
                V += q * (k * w)[:, None]
        cast.face = f
        try:
            yield
        finally:
            cast.face = old
    return c()


def kid(name="Kid", shirt=(0.16, 0.50, 0.86), pants=(0.24, 0.27, 0.36), hair=(0.34, 0.21, 0.11), s=0.74, **kw):
    import pr4 as q
    with _bigeyes():
        p = q.guy(name, "tshirt", dict(nose=-0.5, nosew=-0.6, jaw=-0.5, chin=-0.3, cheeks=0.8, brow=-0.8, smile=1.0), morph=0.45, top=("short", shirt), pants=pants, hair=hair, hair_style=kw.pop("hair_style", "fluffy"), scale=s, chest=0.3, fingers=0.3, **kw)
    return bighead(p, 1.26)


def coat(p, col=(0.90, 0.915, 0.93), z0=1.02, z1=0.50, w0=0.172, w1=0.225):
    """lower half of an open white coat"""
    from human import cloth_mat
    m = cloth_mat(p.name + "_coat", col, folds=0.25, blotch=0.2)
    V, F = [], []
    nu, nt = 96, 14
    for i in range(nt + 1):
        t = i / nt
        op = math.radians(4 + 11 * t)
        for j in range(nu + 1):
            a = op + (2 * math.pi - 2 * op) * j / nu
            r = (w0 + (w1 - w0) * t) * (1 + 0.035 * t * math.sin(9 * a + 1.2 * math.sin(2 * a)))
            V.append((r * math.sin(a), 0.006 - 0.86 * r * math.cos(a), z0 + (z1 - z0) * t))
    for i in range(nt):
        for j in range(nu):
            q = i * (nu + 1) + j
            F.append((q, q + 1, q + nu + 2, q + nu + 1))
    V = np.array(V)
    o = p._mesh("coat", V, F, bone="root", mats=[m], sub=1, attrs={"rest": V})
    md = o.modifiers.new("t", "SOLIDIFY")
    md.thickness = 0.006
    return p


def steth(p):
    """stethoscope round the neck"""
    a = [(-0.050, -0.128, 1.16), (-0.062, -0.135, 1.26), (-0.082, -0.125, 1.36), (-0.086, -0.085, 1.44), (-0.070, -0.01, 1.487), (-0.030, 0.045, 1.495), (0.030, 0.045, 1.495), (0.070, -0.01, 1.487), (0.086, -0.085, 1.44), (0.080, -0.125, 1.36), (0.056, -0.138, 1.27), (0.046, -0.135, 1.20)]
    P = np.array(a)
    t = np.linspace(0, len(P) - 1, 60)
    from scipy.interpolate import CubicSpline
    P = CubicSpline(range(len(P)), P)(t)
    o = tube([tuple(q) for q in P], 0.0075, mat6("StethT", (0.07, 0.08, 0.10), 0.35, 0.5), n=10)
    V = np.array([tuple(v.co) for v in o.data.vertices])
    F = [tuple(f.vertices) for f in o.data.polygons]
    bpy.data.objects.remove(o)
    p._mesh("steth", V, F, bone="spine01", mats=[mat6("StethT", (0.07, 0.08, 0.10), 0.35, 0.5)], sub=0)
    p.blobs([((0.046, -0.142, 1.185), (0.020, 0.008, 0.020), 0), ((-0.050, -0.136, 1.145), (0.012, 0.008, 0.016), 0)], "spine01", kit3.steel(), "stethm", 18)
    return p


def medic(name="Doc", look=None, hair=(0.16, 0.10, 0.06), style="short", pants=(0.25, 0.33, 0.44), **kw):
    """white coat down to the knees, stethoscope"""
    import pr4 as q
    p = q.guy(name, "suit", look or dict(nose=0.5, jaw=0.2, cheeks=0.3, smile=0.5), top=("jacket", (0.90, 0.915, 0.93)), pants=pants, hair=hair, hair_style=style, fingers=0.3, **kw)
    return steth(coat(p))


# ------------------------------------------------------------------ things
def glass6(name="Glassy", col=(0.975, 0.985, 1.0), edge=(0.90, 0.94, 0.98), p=2.2, shine=0.55):
    """cheap clear glass: see-through in the middle, tinted at the rim, with highlights"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    N_, L_ = nt.nodes.new, nt.links.new
    tr, gl, mx, lw = N_("ShaderNodeBsdfTransparent"), N_("ShaderNodeBsdfGlossy"), N_("ShaderNodeMixShader"), N_("ShaderNodeLayerWeight")
    rp = N_("ShaderNodeValToRGB")
    lw.inputs[0].default_value = 0.5
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.55, (*srgb(col), 1)
    e[1].position, e[1].color = 1.0, (*srgb(edge), 1)
    L_(lw.outputs["Facing"], rp.inputs[0])
    L_(rp.outputs[0], tr.inputs[0])
    gl.inputs["Roughness"].default_value = 0.05
    fr = N_("ShaderNodeMath")                                                  # not a real Fresnel node: it turns the back walls into mirrors
    fr.operation = "POWER"
    fr.inputs[1].default_value = 4.0
    L_(lw.outputs["Facing"], fr.inputs[0])
    mu = N_("ShaderNodeMath")
    mu.operation, mu.use_clamp = "MULTIPLY", True
    mu.inputs[1].default_value = shine
    L_(fr.outputs[0], mu.inputs[0])
    L_(mu.outputs[0], mx.inputs[0])
    L_(tr.outputs[0], mx.inputs[1])
    L_(gl.outputs[0], mx.inputs[2])
    L_(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def vial(loc=(0, 0, 0), s=1.0, level=0.62, col=(0.62, 0.012, 0.020), cap=(0.16, 0.42, 0.85), parent=None, label=True, em=0.0, cam=True):
    """test tube with blood, 1 high at s = 1, stands on its round end"""
    e = empty(loc, "Vial", parent)
    e.scale = (s,) * 3
    R_ = 0.115
    arc = [(R_ * math.sin(a), R_ - R_ * math.cos(a)) for a in np.linspace(0.02, math.pi / 2, 10)]
    g = kit3.lathe([(0.001, 0), *arc, (R_, 0.90), (R_ + 0.012, 0.91), (R_ + 0.012, 0.925), (R_ - 0.012, 0.925), (R_ - 0.012, R_), *[(0.89 * x, 0.012 + 0.89 * z) for x, z in arc[::-1]]], (0, 0, 0), glass6(), (0, 0, 0), e, 48)
    g.visible_shadow = False
    r = R_ - 0.018
    bl = mat6(f"Blood{col}", col, 0.12, 0.6, coat=0.6)
    if em:
        b = next(n for n in bl.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Emission Color"].default_value = (*srgb(col), 1)
        b.inputs["Emission Strength"].default_value = em
    kit3.lathe([(0.001, 0.016), *[(r / R_ * x, 0.016 + r / R_ * z) for x, z in arc], (r, level - 0.006), (r - 0.006, level), (0.001, level - 0.004)], (0, 0, 0), bl, (0, 0, 0), e, 48)
    cyl(R_ + 0.030, 0.13, (0, 0, 0.90), mat6(f"Cap{cap}", cap, 0.35, 0.5), parent=e, n=40, bevel=0.02, origin="b")
    if label:
        a = np.linspace(-1.0, 1.0, 22)
        V = [((R_ + 0.003) * math.sin(x), -(R_ + 0.003) * math.cos(x), z) for z in (0.60, 0.80) for x in a]
        mesh("Lab", V, [(i, i + 1, i + 23, i + 22) for i in range(21)], mat6("LabW", (0.95, 0.95, 0.93), 0.7), parent=e)
        for k, (z, w) in enumerate(((0.755, 0.75), (0.71, 0.55), (0.655, 0.68))):
            a = np.linspace(-0.78, -0.78 + 1.56 * w, 14)
            V = [((R_ + 0.0045) * math.sin(x), -(R_ + 0.0045) * math.cos(x), z + dz) for dz in (0, 0.016 if k else 0.03) for x in a]
            mesh("Ln", V, [(i, i + 1, i + 15, i + 14) for i in range(13)], mat6("LabI", (0.16, 0.17, 0.22), 0.7), parent=e)
    return e


def germ(loc, r=0.10, seed=1, col=(0.36, 0.72, 0.16), N=60, parent=None, face=True):
    """a cartoon microbe with spikes and eyes, wobbling"""
    e = empty(loc, "Germ", parent)
    m = mat6(f"Germ{col}", col, 0.35, 0.5, coat=0.4)
    sphere(r, (0, 0, 0), m, e, 32)
    g = random.Random(seed)
    for i in range(16):
        z = 1 - 2 * (i + 0.5) / 16
        a = i * 2.4 + g.random()
        d = Vector((math.sqrt(1 - z * z) * math.cos(a), math.sqrt(1 - z * z) * math.sin(a), z))
        if d.y < -0.72:
            continue
        o = cyl(r * 0.07, r * 0.42, d * r * 1.15, m, parent=e, n=10)
        o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        sphere(r * 0.13, d * r * 1.38, m, e, 12)
    if face:
        for s in (-1, 1):
            sphere(r * 0.27, (s * r * 0.33, -r * 0.83, r * 0.18), mat6("EyeW", (0.97, 0.97, 0.97), 0.2), e, 20)
            sphere(r * 0.13, (s * r * 0.30, -r * 1.06, r * 0.16), mat6("EyeB", (0.02, 0.02, 0.03), 0.2), e, 14)
            b = box((r * 0.42, r * 0.10, r * 0.10), (s * r * 0.34, -r * 1.0, r * 0.52), mat6("BrowG", tuple(c * 0.35 for c in col), 0.5), r * 0.03, (0, s * 24, 0), e)
            del b
    ph = g.random() * 6
    track(e, lambda f: dict(loc=(loc[0] + 0.25 * r * math.sin(f * 0.19 + ph), loc[1], loc[2] + 0.35 * r * math.sin(f * 0.27 + ph)), rot=(0, 14 * math.sin(f * 0.23 + ph), 16 * math.sin(f * 0.13 + ph))), 1, N)
    return e


def island(w, d, loc=(0, 0, 0), h=0.16, col=(0.93, 0.935, 0.94), r=0.25, parent=None, tiles=None):
    """rounded platform a little room stands on; its top is at loc z + h"""
    o = box((w, d, h), (loc[0], loc[1], loc[2] + h / 2), mat6(f"Isl{col}", col, 0.5, 0.35), min(0.05, h * 0.3), (0, 0, 0), parent, name="Island")
    if tiles:
        box((w - 0.25, d - 0.25, 0.012), (loc[0], loc[1], loc[2] + h + 0.004), tiles, 0, (0, 0, 0), parent)
    return o


def flag6(loc, h, w, hh, idx, mats, N, parent=None, amp=0.09, n=28):
    """waving flag with its picture made of cells: idx(u, v) -> number of the material (u from the pole, v from the top)"""
    e = empty(loc, "Flag6", parent)
    cyl(0.03, h, (0, 0, h / 2), mat6("PoleW6", (0.90, 0.90, 0.88), 0.35), parent=e, n=14)
    sphere(0.06, (0, 0, h), goldm(), e, 16)
    V = [(0.03 + w * i / n, 0, h - 0.06 - hh * j / n) for j in range(n + 1) for i in range(n + 1)]
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    o = mesh("FlagC", V, F, mats[0], parent=e, mats=mats, idx=[idx((i + 0.5) / n, (j + 0.5) / n) for j in range(n) for i in range(n)])
    o.shape_key_add(name="Basis")
    for q in range(4):
        k = o.shape_key_add(name=f"w{q}")
        P = np.array(V)
        u = (P[:, 0] - 0.03) / w
        P[:, 1] += amp * w * u * np.sin(2 * math.pi * (u * 1.2 - q / 4))
        P[:, 2] -= 0.05 * w * u * u
        k.data.foreach_set("co", P.astype(np.float32).ravel())
        x6.curves(k, "value", list(range(0, N + 3)), [max(0.0, math.cos(2 * math.pi * (f / 28 - q / 4))) for f in range(0, N + 3)])
    return e


def swissflag(loc, h, w, N, parent=None):
    def ix(u, v):
        a, b = abs(u - 0.5), abs(v - 0.5)
        return 1 if (a < 0.3125 and b < 0.094) or (b < 0.3125 and a < 0.094) else 0
    return flag6(loc, h, w, w, ix, [mat6("SwR", (0.84, 0.05, 0.06), 0.8), mat6("SwW", (0.97, 0.97, 0.97), 0.8)], N, parent)


def letters(s, loc, h, mat=None, depth=0.10, gap=0.07, name="Let"):
    """a word as separate solid letters, centred on loc; returns the objects from left to right"""
    L, x = [], 0.0
    for ch in s:
        o = number(ch, (0, 0, 0), h, mat, depth, name=name)
        o.data.align_x = "LEFT"
        bpy.context.view_layer.update()
        xs = [v[0] * o.scale.x for v in o.bound_box]
        L.append((o, x - min(xs)))
        x += max(xs) - min(xs) + gap * h
    x -= gap * h
    for o, a in L:
        o.location = (loc[0] - x / 2 + a, loc[1], loc[2])
    return [o for o, _ in L]


def flowmat(name, off, on, seq, attr="t", em=(0.0, 0.0), soft=0.012, glow=0.0):
    """colour `on` where the float attribute is below the value of seq = [(frame, value)], else `off` (None = nothing there); a bright front of `glow` runs ahead"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N_, L_ = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.2
    at = N_("ShaderNodeAttribute")
    at.attribute_name = attr
    v = N_("ShaderNodeValue")
    for f, x in seq:
        v.outputs[0].default_value = x
        v.outputs[0].keyframe_insert("default_value", frame=f)
    k = k6._math(nt, "SUBTRACT", v.outputs[0], at.outputs["Fac"])
    d = nt.nodes.new("ShaderNodeMath")
    d.operation, d.use_clamp = "MULTIPLY_ADD", True
    L_(k, d.inputs[0])
    d.inputs[1].default_value, d.inputs[2].default_value = 1 / soft, 0.5
    w = d.outputs[0]
    mx = N_("ShaderNodeMix")
    mx.data_type = "RGBA"
    L_(w, mx.inputs["Factor"])
    c = [s for s in mx.inputs if s.type == "RGBA"]
    c[0].default_value, c[1].default_value = (*srgb(off or on), 1), (*srgb(on), 1)
    o = next(s for s in mx.outputs if s.type == "RGBA")
    L_(o, b.inputs["Base Color"])
    L_(o, b.inputs["Emission Color"])
    fr = k6._math(nt, "MULTIPLY", k6._math(nt, "POWER", k6._math(nt, "MAXIMUM", k6._math(nt, "SUBTRACT", 1.0, k6._math(nt, "MULTIPLY", k6._math(nt, "ABSOLUTE", k, None), 9.0)), 0.0), 2.0), glow)
    L_(k6._math(nt, "ADD", k6._math(nt, "ADD", em[0], k6._math(nt, "MULTIPLY", w, em[1] - em[0])), fr), b.inputs["Emission Strength"])
    if off is None:
        tr, ms, out = N_("ShaderNodeBsdfTransparent"), N_("ShaderNodeMixShader"), nt.nodes["Material Output"]
        L_(w, ms.inputs[0])
        L_(tr.outputs[0], ms.inputs[1])
        L_(b.outputs[0], ms.inputs[2])
        L_(ms.outputs[0], out.inputs[0])
    return m


def flowtube(pts, r, name, off, on, seq, n=12, smooth=8, glass=True, parent=None, **k):
    """hose along pts that fills up from its first point on"""
    from scipy.interpolate import CubicSpline
    P = np.array(pts, float)
    u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    Q = CubicSpline(u, P)(np.linspace(0, u[-1], max(24, len(pts) * smooth)))
    o = tube([tuple(q) for q in Q], r, flowmat(name, off, on, seq, **k), n=n, parent=parent, name=name)
    me = o.data
    i = np.arange(len(me.vertices)) // n
    me.attributes.new("t", "FLOAT", "POINT").data.foreach_set("value", (i / (len(Q) - 1)).astype(np.float32))
    if glass:
        g = tube([tuple(q) for q in Q], r * 1.35, glass6(), n=n + 4, parent=parent)
        g.visible_shadow = False
    return Q


def bloodbag(loc, s=1.0, N=60, seq=((1, 0.0),), c0=(1.0, 0.64, 0.06), c1=(0.66, 0.012, 0.02), parent=None, tag="", level=0.80):
    """transparent bag, 1 high and 0.72 wide at s = 1, hangs from its top (loc = top middle); the colour c1 comes up from below as seq says"""
    e = empty(loc, "Bag", parent)
    e.scale = (s,) * 3

    def body(k, z0, z1, dz=0.0):
        V, F, m, n = [], [], 26, 56
        for i in range(m + 1):
            t = i / m
            z = z0 + (z1 - z0) * t
            edge = 1 - abs(2 * t - 1) ** 7
            th = 0.150 * (math.sin(math.pi * min(1, (0.12 + 0.88 * t)) ** 0.9) ** 0.55) * (1.25 - 0.55 * (z + 1)) * k + 0.004
            w = 0.36 * (0.80 + 0.20 * edge ** 0.5) * k
            for j in range(n):
                a = 2 * math.pi * j / n
                ca, sa = math.cos(a), math.sin(a)
                V.append((w * math.copysign(abs(ca) ** 0.62, ca), th * math.copysign(abs(sa) ** 1.05, sa), z))
        for i in range(m):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        F += [tuple(range(n))[::-1], tuple(range(m * n, m * n + n))]
        return V, F
    V, F = body(1.0, -1.0, 0.0)
    g = mesh("BagG", V, F, glass6(), parent=e, sub=1)
    g.visible_shadow = False
    V, F = body(0.95, -0.975, -0.975 + 0.95 * level)
    fm = flowmat(f"BagB{tag}{loc[0]:.2f}", c0, c1, seq, attr="t", em=(0.05, 0.0), soft=0.10)
    nt = fm.node_tree
    nt.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0.6
    o = mesh("BagB", V, F, fm, parent=e, sub=1)
    o.data.attributes.new("t", "FLOAT", "POINT").data.foreach_set("value", (np.array([v[2] for v in V]) + 1).astype(np.float32))
    wh = mat6("BagW", (0.93, 0.93, 0.92), 0.6)
    for z in (0.005, -0.995):
        box((0.62, 0.016, 0.05), (0, 0, z), wh, 0.008, parent=e)
    cyl(0.030, 0.02, (0, 0, 0.012), mat6("BagH", (0.30, 0.32, 0.36), 0.5), (90, 0, 0), e, 20)
    for x in (-0.16, 0, 0.16):
        cyl(0.022, 0.10, (x, 0, -1.05), wh, parent=e, n=14)
    V = [(-0.20 + 0.40 * i / 12, -(0.150 * 1.0 + 0.006) * math.sqrt(max(0, 1 - abs((-0.20 + 0.40 * i / 12) / 0.36) ** 3.2)) * (1.25 - 0.55 * (z + 1)) - 0.006, z) for z in (-0.66, -0.56, -0.46, -0.36, -0.26) for i in range(13)]
    F = [(a * 13 + i, a * 13 + i + 1, a * 13 + i + 14, a * 13 + i + 13) for a in range(4) for i in range(12)]
    mesh("BagL", V, F, wh, parent=e, sub=1)
    for z, h_, w_, m_ in ((-0.395, 0.022, 0.30, ink()), (-0.44, 0.012, 0.22, ink()), (-0.475, 0.012, 0.26, ink()), (-0.535, 0.045, 0.30, ink())):
        if h_ > 0.04:
            g = random.Random(3)
            x = -0.15
            while x < 0.15:                                                    # bar code
                w2 = g.choice((0.006, 0.010, 0.014))
                box((w2, 0.004, h_), (x, -0.196 + 0.16 * (abs(x) / 0.3) ** 2, z), m_, 0, parent=e)
                x += w2 + g.choice((0.006, 0.012))
        else:
            box((w_, 0.004, h_), (-0.15 + w_ / 2, -0.197, z), m_, 0, parent=e)
    for x, t, c in ((0.0, "Rh null", ink()),):
        o = say(t, (x + 0.02, -0.193, -0.36), 0.058, c, depth=0.005, parent=e)
    return e


def ivstand(loc, h=2.2, parent=None, arm=0.24):
    e = empty(loc, "IV", parent)
    st = kit3.steel()
    cyl(0.018, h, (0, 0, h / 2), st, parent=e, n=16)
    tube([(-arm, 0, h - 0.06), (-arm, 0, h), (-arm * 0.6, 0, h + 0.03), (0, 0, h), (arm * 0.6, 0, h + 0.03), (arm, 0, h), (arm, 0, h - 0.06)], 0.009, st, e, 10)
    for a in range(5):
        c, s_ = math.cos(a * 1.2566 + 0.3), math.sin(a * 1.2566 + 0.3)
        tube([(0, 0, 0.14), (0.20 * c, 0.20 * s_, 0.09), (0.30 * c, 0.30 * s_, 0.06)], 0.014, st, e, 10)
        sphere(0.03, (0.30 * c, 0.30 * s_, 0.03), mat6("WheelB", (0.08, 0.08, 0.09), 0.5), e, 14)
    return e


def patient(k, loc, rz, s, name, seq, off=(0.62, 0.70, 0.80), on=(0.80, 0.02, 0.03), start=None, em=(0.25, 1.5), glow=5.0):
    """glass person whose vessels fill from the point `start` (own coordinates; default heart) as far as seq = [(frame, metres)] says"""
    e = empty(loc, "GP")
    e.rotation_euler.z = math.radians(rz)
    e.scale = (s,) * 3
    o = link(bpy.data.objects.new("gp", k6.glassman(k)))
    o.parent = e
    cu = k6.vessels(k, False).copy()
    cu.materials.clear()
    m = flowmat(name, off, on, seq, attr="nothing", em=em, soft=0.06, glow=glow)
    nt = m.node_tree
    a = next(n for n in nt.nodes if n.type == "ATTRIBUTE")
    to = [l.to_socket for l in a.outputs["Fac"].links]
    tc, vm = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeVectorMath")
    vm.operation = "DISTANCE"
    vm.inputs[1].default_value = tuple(start if start is not None else S["heart"])
    nt.links.new(tc.outputs["Object"], vm.inputs[0])
    for x in to:
        nt.links.new(vm.outputs["Value"], x)
    cu.materials.append(m)
    v = link(bpy.data.objects.new("veins", cu))
    v.parent = e
    me = k6.heartmesh(f"HP{name}")
    me.materials.clear()
    me.materials.append(m)
    h = link(bpy.data.objects.new("heart", me))
    h.parent = e
    h.location = S["heart"]
    return e, h


def snail(loc=(0, 0, 0), rz=0, s=1.0, parent=None, N=60):
    """garden snail, front towards -y, 1 long at s = 1"""
    e = empty(loc, "Snail", parent)
    e.rotation_euler.z = math.radians(rz)
    e.scale = (s,) * 3
    sk, sh = mat6("SnailS", (0.66, 0.55, 0.38), 0.35, 0.5, coat=0.5), kit3.noise_mat("SnailH", (0.36, 0.17, 0.07), (0.78, 0.50, 0.22), 7, 0.3, 0.5, 0.3, 4, coat=0.6, dist=0.01)
    y = np.linspace(-0.50, 0.50, 20)
    w = 0.135 * np.clip(np.sin(np.linspace(0.32, math.pi, 20)), 0.02, 1) ** 0.5
    b = tube([(0, a, 0.055 + 0.16 * max(0, -a - 0.28) ** 1.0) for a in y], 0.1, sk, e, 20, rs=[max(0.012, q) for q in w])
    b.scale = (1, 1, 0.85)
    for sx in (-1, 1):
        tube([(sx * 0.035, -0.47, 0.11), (sx * 0.055, -0.53, 0.20), (sx * 0.075, -0.56, 0.27)], 0.014, sk, e, 10)
        sphere(0.030, (sx * 0.075, -0.56, 0.28), mat6("EyeW", (0.97, 0.97, 0.97), 0.2), e, 16)
        sphere(0.015, (sx * 0.077, -0.585, 0.285), mat6("EyeB", (0.02, 0.02, 0.03), 0.2), e, 12)
        tube([(sx * 0.03, -0.50, 0.07), (sx * 0.045, -0.56, 0.085)], 0.009, sk, e, 8)
    P, R_ = [], []
    for a in np.linspace(0, 5.1 * math.pi, 110):
        q = math.exp(0.115 * (a - 5.1 * math.pi))
        P.append((0.045 * (1 - q), 0.08 + 0.195 * q * math.sin(-a + 1.26), 0.335 + 0.195 * q * math.cos(-a + 1.26)))
        R_.append(0.142 * q + 0.004)
    tube(P, 0.1, sh, e, 24, rs=R_)
    return e


def tgv(cars=2, parent=None, L_=7.2, col=(0.93, 0.94, 0.95), stripe=(0.10, 0.28, 0.72)):
    """modern fast train, front towards -y"""
    e = empty((0, 0, 0), "Tgv", parent)
    m, d, st = mat6("TgvW", col, 0.25, 0.5, coat=0.6), mat6("TgvD", (0.05, 0.07, 0.10), 0.1, 0.6, coat=0.6), mat6("TgvS", stripe, 0.3, 0.5, coat=0.5)

    def ring(w, z0, z1, y, n=36):
        o = []
        for j in range(n):
            a = 2 * math.pi * j / n
            o.append((w * math.copysign(abs(math.cos(a)) ** 0.45, math.cos(a)), y, (z0 + z1) / 2 + (z1 - z0) / 2 * math.copysign(abs(math.sin(a)) ** 0.55, math.sin(a))))
        return o
    nose = [(0.16, 0.50, 0.72, -2.2), (0.46, 0.40, 1.02, -2.05), (0.74, 0.34, 1.34, -1.55), (0.92, 0.32, 1.82, -0.8), (1.0, 0.32, 2.35, 0.1), (1.03, 0.32, 2.62, 1.0), (1.04, 0.32, 2.70, 2.0), (1.04, 0.32, 2.70, L_)]
    kit3.loft([ring(*q) for q in nose], m, parent=e, sub=1, name="Nose")
    kit3.loft([ring(*q) for q in ((0.50, 1.40, 1.62, -1.08), (0.70, 1.52, 2.05, -0.55), (0.74, 1.75, 2.45, 0.05), (0.60, 2.1, 2.62, 0.5))], d, parent=e, sub=1, name="Wind")
    for sx in (-1, 1):
        box((0.20, 0.06, 0.07), (sx * 0.52, -1.72, 0.96), emit6("TgvL", (1.0, 0.97, 0.9), 5), 0.02, (0, 0, sx * 32), e)
        box((0.03, L_ - 2.0, 0.55), (sx * 1.035, L_ / 2 + 0.9, 1.72), d, 0.01, parent=e)
        box((0.03, L_ - 0.6, 0.16), (sx * 1.045, L_ / 2 + 0.4, 1.10), st, 0.01, parent=e)
    y = L_ + 0.12
    for c in range(cars):
        kit3.loft([ring(1.04, 0.32, 2.70, y + q) for q in (0, 0.05, L_ - 0.05, L_)], m, parent=e, sub=0, name="Car")
        for sx in (-1, 1):
            box((0.03, L_ - 0.5, 0.55), (sx * 1.035, y + L_ / 2, 1.72), d, 0.01, parent=e)
            box((0.03, L_, 0.16), (sx * 1.045, y + L_ / 2, 1.10), st, 0.01, parent=e)
        y += L_ + 0.12
    box((1.5, y - 0.5, 0.35), (0, y / 2, 0.22), d, 0.02, parent=e)
    return e


def torus(R_, r, loc=(0, 0, 0), mat=None, rot=(0, 0, 0), parent=None, n=72, k=14):
    o = tube([(R_ * math.cos(a), R_ * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, n + 1)[:-1]], r, mat, parent, k, closed=True, loc=loc)
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    return o


def pillow(loc, w, d, h, mat, rot=(0, 0, 0), parent=None):
    V, F, n = [], [], 14
    for s_ in (1, -1):
        for i in range(n + 1):
            for j in range(n + 1):
                u, v = 2 * i / n - 1, 2 * j / n - 1
                k = (1 - abs(u) ** 4) * (1 - abs(v) ** 4)
                q = 1 - 0.07 * (1 - abs(v) ** 2) * abs(u) ** 6
                V.append((w / 2 * u * (1 - 0.06 * (1 - v * v) * abs(u) ** 3), d / 2 * v * (1 - 0.06 * (1 - u * u) * abs(v) ** 3) * q, s_ * h / 2 * max(0, k) ** 0.45))
    m = (n + 1) ** 2
    for b in (0, m):
        for i in range(n):
            for j in range(n):
                q = b + i * (n + 1) + j
                F.append((q, q + n + 1, q + n + 2, q + 1) if b == 0 else (q, q + 1, q + n + 2, q + n + 1))
    o = mesh("Pillow", V, F, mat, loc, True, parent, sub=1)
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    return o


def arc6(P, Q, h):
    """flight from P to Q, h high in the middle: fn(u), u = 0..1"""
    return lambda u: Vector((P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u, P[2] + (Q[2] - P[2]) * u + 4 * h * u * (1 - u)))


# ------------------------------------------------------------------ the gold piece of 1933
def coinmat(side, name=None):
    """gold face with our own relief (assets/tex6, made by mkcoin.py): bump, and darker in the hollows"""
    n_ = name or f"Coin{side}"
    m = bpy.data.materials.get(n_)
    if m:
        return m
    m = bpy.data.materials.new(n_)
    m.use_nodes = True
    nt = m.node_tree
    N_, L_ = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    im = N_("ShaderNodeTexImage")
    im.image = bpy.data.images.load(f"{x6.R}/assets/tex6/coin_{side}.png", check_existing=True)
    im.image.colorspace_settings.name = "Non-Color"
    im.interpolation, im.extension = "Cubic", "EXTEND"
    bu = N_("ShaderNodeBump")
    bu.inputs["Strength"].default_value, bu.inputs["Distance"].default_value = 0.9, 0.055
    L_(im.outputs["Color"], bu.inputs["Height"])
    L_(bu.outputs[0], b.inputs["Normal"])
    cr = N_("ShaderNodeValToRGB")
    e = cr.color_ramp.elements
    e[0].position, e[0].color = 0.16, (*srgb((0.80, 0.50, 0.08)), 1)
    e[1].position, e[1].color = 0.52, (*srgb((1.0, 0.80, 0.30)), 1)
    L_(im.outputs["Color"], cr.inputs[0])
    L_(cr.outputs[0], b.inputs["Base Color"])
    L_(cr.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.10
    b.inputs["Metallic"].default_value, b.inputs["Roughness"].default_value = 0.62, 0.27
    return m


def eagle(r=1.0, loc=(0, 0, 0), parent=None, t=0.13, n=180, rings=60, name="Eagle", disp=True):
    """twenty-dollar gold piece; its front looks towards -y, its axis is y. Returns the object (rolls around its local y)"""
    H = {}
    for s_ in "ab":
        import cv2
        H[s_] = cv2.GaussianBlur(cv2.imread(f"{x6.R}/assets/tex6/coin_{s_}.png", -1).astype(np.float32) / 65535, (0, 0), 2.5)
    V, F, uv, mi = [], [], [], []
    rad = np.r_[0.0, np.linspace(0.02, 0.93, rings), 0.945, 0.955, 0.985, 0.997] if disp else np.r_[0.0, 0.5, 0.93, 0.955, 0.985, 0.997]
    for s_, sg in (("a", -1), ("b", 1)):
        k0 = len(V)
        for q in rad:
            for j in range(n):
                a = 2 * math.pi * j / n
                x, z = q * math.cos(a), q * math.sin(a)
                u, v = (0.5 + 0.5 * x * (1 if sg < 0 else -1)), 0.5 + 0.5 * z
                h = H[s_][min(1023, int((1 - v) * 1023)), min(1023, max(0, int(u * 1023)))] if disp else (0.2 if q < 0.94 else 0.8)
                h = h if q < 0.96 else (0.80 if q < 0.99 else 0.70)
                V.append((x, sg * (t * 0.5 - 0.055 + 0.060 * h), z))
                uv.append((u, v))
        for i in range(len(rad) - 1):
            for j in range(n):
                f = (k0 + i * n + j, k0 + i * n + (j + 1) % n, k0 + (i + 1) * n + (j + 1) % n, k0 + (i + 1) * n + j)
                F.append(f if sg > 0 else f[::-1])
                mi.append(0 if s_ == "a" else 1)
    k0 = len(V)                                                                  # reeded edge
    e = 2 * n if disp else n
    for y in (-1, 1):
        for j in range(e):
            a = 2 * math.pi * j / e
            q = 1.0 if j % 2 else 0.985
            V.append((q * math.cos(a), y * (t * 0.5 - 0.014), q * math.sin(a)))
            uv.append((0.5 + 0.47 * math.cos(a), 0.02))
    for j in range(e):
        F.append((k0 + j, k0 + (j + 1) % e, k0 + e + (j + 1) % e, k0 + e + j))
        mi.append(2)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(r * c for c in v) for v in V], [], F)
    for m in (coinmat("a"), coinmat("b"), goldm("GoldE", 0.3, 0.06)):
        me.materials.append(m)
    me.polygons.foreach_set("material_index", np.array(mi, np.int32))
    me.polygons.foreach_set("use_smooth", np.array([m < 2 for m in mi], bool))
    ul = me.uv_layers.new(name="UVMap")
    ul.data.foreach_set("uv", np.array([uv[v] for f in F for v in f], np.float32).ravel())
    me.update()
    o = bpy.data.objects.new(name, me)
    link(o)
    o.location = loc
    o.parent = parent
    return o


def usflag(loc, h, w, N, parent=None):
    """stars and stripes; the stars are little white cells"""
    def idx(u, v):
        if u < 0.40 and v < 7 / 13:
            return 2 if (int(u / 0.40 * 11) % 2 == 1 and int(v * 13 / 7 * 9) % 2 == 1) else 1
        return 0 if int(v * 13) % 2 == 0 else 2
    return flag6(loc, h, w, w / 1.9, idx, [mat6("UsR", (0.70, 0.06, 0.12), 0.8), mat6("UsB", (0.06, 0.10, 0.32), 0.8), mat6("SwW", (0.97, 0.97, 0.97), 0.8)], N, parent, n=65)


def belt6(x0, x1, y, z, w, N, v=0.02, parent=None, col=(0.16, 0.17, 0.19)):
    """conveyor along x; the slats move by v per frame"""
    e = empty((0, 0, 0), "Belt", parent)
    L_ = x1 - x0
    dk, st = mat6("BeltK", col, 0.75, 0.2), mat6("BeltS", (0.62, 0.66, 0.72), 0.35, 0.5, coat=0.3)
    box((L_, w, 0.05), ((x0 + x1) / 2, y, z - 0.03), dk, 0.02, parent=e)
    for s_ in (-1, 1):
        box((L_ + 0.1, 0.05, 0.14), ((x0 + x1) / 2, y + s_ * (w / 2 + 0.03), z - 0.04), st, 0.015, parent=e)
        for x in np.arange(x0 + 0.4, x1, 1.5):
            box((0.06, 0.06, z - 0.08), (x, y + s_ * (w / 2), (z - 0.08) / 2), st, 0.01, parent=e)
    d = 0.24
    sl = empty((0, 0, 0), "Slats", e)
    m = mat6("BeltL", (0.26, 0.27, 0.30), 0.7, 0.2)
    V, F = [], []
    for x in np.arange(x0 + 0.02, x1 - d, d):
        i = len(V)
        V += [(x, y - w / 2, z - 0.003), (x + 0.03, y - w / 2, z - 0.003), (x + 0.03, y + w / 2, z - 0.003), (x, y + w / 2, z - 0.003)]
        F.append((i, i + 1, i + 2, i + 3))
    mesh("Slat", V, F, m, parent=sl, smooth=False)
    x6.curves(sl, "location", list(range(0, N + 3)), [((v * f) % d, 0, 0) for f in range(0, N + 3)])
    return e


def scroll6(loc, w, h, title, lines=6, parent=None, sub=None, k=None):
    """official sheet hanging between two rods, its top at loc"""
    e = empty(loc, "Scroll", parent)
    pa = mat6("ScrP", (0.97, 0.94, 0.85), 0.8, 0.2)
    wd, n = mat6("ScrW", (0.42, 0.25, 0.13), 0.4, 0.5, coat=0.4), 24
    V = [(-w / 2 + w * i, -0.05 * math.sin(math.pi * j / n), -h * j / n) for j in range(n + 1) for i in (0, 1)]
    mesh("Sheet", V, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], pa, parent=e)
    for z in (0, -h):
        cyl(0.05, w + 0.24, (0, 0, z), wd, (0, 90, 0), e, 24)
        for s_ in (-1, 1):
            sphere(0.075, (s_ * (w / 2 + 0.14), 0, z), goldm(), e, 18)
    y = lambda z: -0.05 * math.sin(math.pi * min(1, max(0, -z / h))) - 0.012   # noqa: E731
    k = k or w * 0.17
    say(title, (0, y(-h * 0.16), -h * 0.10 - k), k, ink(), depth=0.012, parent=e)
    r = random.Random(5)
    z = -h * 0.10 - k * 1.75
    if sub:
        say(sub, (0, y(z), z - k * 0.34), k * 0.48, mat6("ScrR", (0.80, 0.08, 0.08), 0.6), depth=0.012, parent=e)
        z -= k * 0.95
    for i in range(lines):
        q = w * (0.74 if i < lines - 1 else 0.40) * r.uniform(0.92, 1.0)
        box((q, 0.006, k * 0.10), (-w * 0.37 + q / 2, y(z), z), mat6("ScrL", (0.35, 0.34, 0.36), 0.8), 0, parent=e)
        z -= k * 0.30
    return e


def trench(p, col=(0.46, 0.37, 0.25)):
    """closed overcoat with a belt and a turned-up collar"""
    coat(p, col, 1.00, 0.42, 0.178, 0.245)
    return p


# ------------------------------------------------------------------ dressing people up
def onhead(p, V, F, mat, name):
    """extra piece that moves with the head; V in the coordinates of the resting person"""
    return p._mesh(name, np.array(V, float), F, bone="head", mats=[mat])


def texthead(p, s, c, h, mat, name="HTxt"):
    """letters fixed to the head in front of the point c"""
    o = say(s, (0, 0, 0), h, mat, depth=0.006)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    V = [(v.co.x + c[0], -v.co.z + c[1], v.co.y + c[2] - h / 2) for v in me.vertices]
    F = [tuple(q.vertices) for q in me.polygons]
    bpy.data.objects.remove(o)
    return onhead(p, V, F, mat, name)


def paperbag(p, s="?"):
    """shopping bag over the head, two eye holes, a question mark"""
    c, eL = p.hc()
    m = kit3.noise_mat("BagPap", (0.66, 0.50, 0.33), (0.76, 0.60, 0.42), 9, 0.9, 0.1, 0.5, 8, dist=0.01)
    V, F, n, k = [], [], 40, 12
    g = random.Random(4)
    for i in range(k + 1):
        t = i / k
        for j in range(n):
            a = 2 * math.pi * j / n
            ca, sa = math.cos(a), math.sin(a)
            x, y = math.copysign(abs(ca) ** 0.35, ca), math.copysign(abs(sa) ** 0.35, sa)
            f = 1 + 0.02 * math.sin(a * 4 + t * 9) + 0.03 * t * math.sin(a * 2 + 1)
            V.append((c[0] + 0.125 * x * f, c[1] - 0.005 + 0.135 * y * f, c[2] + 0.215 - 0.37 * t + 0.008 * (i == k) * math.sin(9 * a)))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    F.append(tuple(range(n)))
    onhead(p, V, F, m, "pbag")
    for o in p.parts:
        if "glass" in o.name.lower() or "hair" in o.name.lower() or "strand" in o.name.lower():
            o.hide_render = True
    dk = mat6("HoleB", (0.02, 0.02, 0.025), 0.8)
    for sx in (-1, 1):
        p.blobs([((c[0] + sx * 0.042, c[1] - 0.142, eL[2] + 0.005), (0.021, 0.004, 0.017), 0)], "head", dk, "hole", 14)
    texthead(p, s, (c[0], c[1] - 0.146, c[2] + 0.140), 0.085, ink(), "bagq")
    return p


def fez(p, col=(0.62, 0.05, 0.07)):
    c, eL = p.hc()
    m = mat6("Fez", col, 0.9, 0.2)
    p.spin([(0.092, 0.060), (0.089, 0.085), (0.074, 0.190), (0.070, 0.196), (0.002, 0.197)], "head", [m], c + np.array([0, 0.012, 0.0]), 56, 1.0, 1.10, name="fez", cap=True)
    b = mat6("FezT", (0.03, 0.03, 0.035), 0.8)
    for i in range(8):
        t = i / 7
        p.blobs([((c[0] + 0.02 + 0.075 * min(1, t * 1.6), c[1] + 0.03, c[2] + 0.200 - 0.11 * max(0, t - 0.55) / 0.45), (0.007 + 0.006 * (i == 7), 0.007 + 0.006 * (i == 7), 0.010 + 0.016 * (i == 7)), 0)], "head", b, "tass", 8)
    return p


def moustache(p, col=(0.05, 0.035, 0.025), s=1.0, name="fakem"):
    """big curled moustache on the head; returns its objects, so that it can come off"""
    c, eL = p.hc()
    m = mat6(f"Mou{col}", col, 0.7, 0.3)
    n0 = len(p.parts)
    z, y = eL[2] - 0.045, c[1] - 0.116
    for sx in (-1, 1):
        for i in range(9):
            t = i / 8
            p.blobs([((c[0] + sx * s * (0.006 + 0.062 * t), y + 0.030 * t ** 1.6, z - 0.010 * math.sin(t * 3.0) + 0.030 * max(0, t - 0.55) ** 1.2 * 2), (0.012 * s, 0.009 * s, (0.0125 - 0.009 * t) * s), 0)], "head", m, name, 10)
    return p.parts[n0:]


def runner(p, N, at, face=90, off=0.0, look=None, **k):
    """runs as long as needed (a looped stride)"""
    F = [22 * i - 22 * off for i in range(int(N / 22) + 3)]
    perform(p, N, [(f, "09_01", 0.235, 1.0, face) for f in F if f > -14 and f < N - 2], at, look, bl=6, **k)


def pizza(loc=(0, 0, 0), s=1.0, parent=None, seed=3):
    """whole pizza, radius 1 at s = 1, lies on its back"""
    e = empty(loc, "Pizza", parent)
    e.scale = (s,) * 3
    g = random.Random(seed)
    cr = kit3.noise_mat("PizC", (0.66, 0.38, 0.14), (0.90, 0.66, 0.34), 6, 0.7, 0.3, 0.6, 7, dist=0.02)
    ch = kit3.noise_mat("PizK", (0.95, 0.52, 0.14), (1.0, 0.83, 0.42), 5, 0.35, 0.5, 0.5, 6, coat=0.4, dist=0.02)
    kit3.lathe([(0.0, 0.0), (0.90, 0.0), (0.99, 0.045), (1.0, 0.09), (0.95, 0.14), (0.87, 0.125), (0.83, 0.075), (0.0, 0.075)], (0, 0, 0), cr, (0, 0, 0), e, 72, "Crust", True)
    V, F, n, m = [(0, 0, 0.10)], [], 72, 9
    for i in range(1, m + 1):
        for j in range(n):
            a = 2 * math.pi * j / n
            r = 0.875 * i / m * (1 + 0.02 * math.sin(7 * a) + 0.015 * math.sin(13 * a + 1))
            V.append((r * math.cos(a), r * math.sin(a), 0.10 + 0.010 * math.sin(r * 11 + 2 * a) * math.cos(3 * a) - 0.02 * (i == m)))
    F += [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]
    F += [(1 + (i - 1) * n + j, 1 + i * n + j, 1 + i * n + (j + 1) % n, 1 + (i - 1) * n + (j + 1) % n) for i in range(1, m) for j in range(n)]
    mesh("Cheese", V, F, ch, parent=e, sub=1)
    pp, ba = mat6("Pepp", (0.72, 0.12, 0.07), 0.35, 0.5, coat=0.4), mat6("Basil", (0.10, 0.40, 0.10), 0.5)
    P = [(0, 0)] + [(0.38 * math.cos(a), 0.38 * math.sin(a)) for a in np.linspace(0.3, 6.58, 6)[:-1]] + [(0.68 * math.cos(a), 0.68 * math.sin(a)) for a in np.linspace(0, 6.28, 10)[:-1]]
    for x, y in P:
        x, y = x + g.uniform(-0.04, 0.04), y + g.uniform(-0.04, 0.04)
        kit3.lathe([(0, 0.0), (0.118, 0.0), (0.125, 0.018), (0.110, 0.022), (0.0, 0.014)], (x, y, 0.108), pp, (g.uniform(-4, 4), g.uniform(-4, 4), 0), e, 28, "Pep", True)
    for i in range(7):
        a, r = g.uniform(0, 6.28), g.uniform(0.15, 0.75)
        o = sphere(0.07, (r * math.cos(a), r * math.sin(a), 0.125), ba, e, 12)
        o.scale = (1.0, 0.55, 0.16)
        o.rotation_euler.z = g.uniform(0, 6)
    return e


def pizzabox(loc=(0, 0, 0), s=1.0, parent=None):
    """flat box with a pizza; returns (root, lid): the lid turns round its back edge (rotation x, 0 = closed, -110 = open)"""
    e = empty(loc, "PBox", parent)
    e.scale = (s,) * 3
    cb, rd = mat6("PBoxW", (0.93, 0.90, 0.83), 0.8, 0.2), mat6("PBoxR", (0.80, 0.10, 0.08), 0.6)
    box((2.2, 2.2, 0.03), (0, 0, 0.015), cb, 0.006, parent=e)
    for a, b, w, d in ((0, -1.09, 2.2, 0.03), (0, 1.09, 2.2, 0.03), (-1.09, 0, 0.03, 2.2), (1.09, 0, 0.03, 2.2)):
        box((w, d, 0.28), (a, b, 0.15), cb, 0.006, parent=e)
    l = empty((0, 1.10, 0.30), "Lid", e)
    box((2.22, 2.22, 0.03), (0, -1.10, 0), cb, 0.006, parent=l)
    cyl(0.62, 0.008, (0, -1.10, 0.018), rd, parent=l, n=56)
    say("PIZZA", (0, -1.22, 0.022), 0.26, cb, rot=(0, 0, 0), depth=0.006, parent=l)
    pizza((0, 0, 0.03), 1.0, e)
    return e, l
