"""Hook, part 1 (frames 1-300): everyone on Earth -> fewer than 50 -> 2 -> 1, one flight without a cut"""
from k6 import *  # noqa: F401,F403
from k6 import FPS, S, bpy, ease, empty, flight, glassperson, goldm, grid_floor, ink, key, kit3, light, link, math, mesh, new_mat, np, number, person, random, srgb, vis, xray  # noqa: F401
import k6
import rhino
from mathutils import Quaternion

N = 300
WAVE = 50                                                                     # the ring starts ("fewer")
XR = 84                                                                       # the body turns to glass
R1, R2 = 133, 142                                                             # the rhinos land
GEM, ONE = 203, 233
GP = (0.13, 7.2, 1.06)                                                        # the crystal


def tw(d):
    return WAVE + 30 * (d / 75.0) ** 0.80


def crowd():
    r = random.Random(7)
    acts = {}
    P = []
    y = -36.0
    while y < 74:
        st = 1.08 if y < 18 else 1.7
        x = -14 - 0.80 * (y + 44)
        while x < 14 + 0.80 * (y + 44):
            px, py = x + r.uniform(-0.27, 0.27), y + r.uniform(-0.27, 0.27)
            x += st
            if -5.6 < py < 0.9 and abs(px) < 0.62 + 0.05 * max(0, -py):                     # lane of the camera
                continue
            if math.hypot(px, py) < 0.95:
                continue
            if 28.4 < py < 31.6 and abs(px) < 31:                                            # the number stands here
                continue
            P.append((px, py))
        y += st
    near = sorted(P, key=lambda p: math.hypot(*p))
    keep, cand = [], [p for p in P if 3.4 < math.hypot(*p) < 46 and p[1] < 26 and abs(p[0]) < 22 + 0.4 * p[1]]
    r.shuffle(cand)
    for p in cand:
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 4.6 for q in keep) and not (abs(p[0]) < 1.6 and -14 < p[1] < 0):
            keep.append(p)
        if len(keep) == 44:
            break
    K = set(keep)
    for i, p in enumerate(P):
        d = math.hypot(*p)
        t = tw(d)
        k = r.choice((0, 1, 2, 3, 4, 5, 6, 7, 8) if d > 7 else (1, 2, 3, 4, 5, 6, 7, 8))
        if p in K:
            k = (0, 1, 3)[i % 3]
        o = bpy.data.objects.new("c", person(k).data)
        link(o)
        rz, s = r.gauss(0, 0.30), r.uniform(0.95, 1.06)
        o.location, o.rotation_euler, o.scale = (*p, 0), (0, 0, rz), (s,) * 3
        if p in K:
            vis(o, None, round(t))
            g = glassperson(k, (*p, 0), math.degrees(rz), s)
            key(g, "scale", [(t - 1, (s * 0.9,) * 3, "BACK_OUT"), (t + 10, (s,) * 3)])
            u = R1 - 11 + 7 * (d / 40)
            key(g, "location", [(u, (*p, 0), "QUAD_IN"), (u + 13, (*p, 34.0))], -1)
            for c in g.children:
                vis(c, round(t), round(u + 13))
            continue
        v = r.randrange(5)                                                     # everyone hit at the same moment shares one movement
        q = (round(t * 2), v)
        if q not in acts:
            z = empty((0, 0, 0), "Act")
            t_ = q[0] / 2
            w = random.Random(v * 7 + 1)
            e = w.uniform(-1, 1)
            key(z, "scale", [(t_ - 5, (1, 1, 1), "SINE_OUT"), (t_ - 0.5, (1.10, 1.10, 0.80), "QUAD_OUT"), (t_ + 3, (0.88, 0.88, 1.25), "LINEAR"), (t_ + 8, (0.94, 0.94, 1.1))])
            key(z, "location", [(t_, (0, 0, 0), "QUAD_IN"), (t_ + 14, (w.uniform(-1, 1), w.uniform(-1, 1), w.uniform(28, 38)))])
            key(z, "rotation_euler", [(t_, (0, 0, 0), "QUAD_IN"), (t_ + 14, (e * 0.5, w.uniform(-0.4, 0.4), e * 2.2))])
            vis(z, None, math.ceil(t_ + 14))
            acts[q] = (z.animation_data.action, z.animation_data.action_slot)
            bpy.data.objects.remove(z)
        o.location, o.rotation_euler, o.scale = (0, 0, 0), (0, 0, 0), (1, 1, 1)
        o.delta_location, o.delta_rotation_euler, o.delta_scale = (*p, 0), (0, 0, rz), (s,) * 3
        ad = o.animation_data_create()
        ad.action, ad.action_slot = acts[q]
    print(len(P), "people", len(keep), "stay", flush=True)
    del near


def ring():
    """the wave: a ring of light that runs over the floor"""
    n = 128
    V, F = [], []
    for i in range(n):
        a = 2 * math.pi * i / n
        for rr, z in ((0.955, 0.0), (0.985, 0.018), (1.0, 0.030), (1.006, 0.0)):
            V.append((rr * math.cos(a), rr * math.sin(a), z))
    for i in range(n):
        for j in range(3):
            a, b = i * 4 + j, ((i + 1) % n) * 4 + j
            F.append((a, b, b + 1, a + 1))
    m = bpy.data.materials.new("Ring")
    m.use_nodes = True
    nt = m.node_tree
    em, tr, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    em.inputs[0].default_value, em.inputs[1].default_value = (*srgb((1.0, 0.33, 0.10)), 1), 3.0
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
    for f, v in ((WAVE, 0.0), (WAVE + 1, 1.0), (WAVE + 22, 0.85), (WAVE + 32, 0.0)):
        mx.inputs[0].default_value = v
        mx.inputs[0].keyframe_insert("default_value", frame=f)
    o = mesh("Ring", V, F, m)
    o.visible_shadow = False
    for f in range(WAVE - 1, WAVE + 33):
        d = 75.0 * max(0.0, (f - WAVE) / 30) ** (1 / 0.80) + 0.05
        o.scale = (d, d, min(d, 30))
        o.keyframe_insert("scale", frame=f)
    kit3.linear(o)
    vis(o, WAVE, WAVE + 32)


def counter():
    """8,000,000,000 falls to < 50"""
    at, h = (0, 30, 1.9), 9.4
    r = random.Random(3)
    o = number("8,000,000,000", at, h)
    vis(o, None, WAVE + 4)
    a, b = math.log(8e9), math.log(50)
    F = list(range(WAVE + 4, WAVE + 34, 2))
    for i, f in enumerate(F):
        u = (i + 1) / (len(F) + 1)
        v = math.exp(a + (b - a) * u ** 1.25)
        v = int(v * r.uniform(0.97, 1.03))
        o = number(f"{v:,}", at, h)
        vis(o, f, f + 2)
    at = (-3.8, 27, 0)
    o = number("<50", at, 7.5, goldm())
    f = F[-1] + 2
    key(o, "scale", [(f, (1.28,) * 3, "BACK_OUT"), (f + 9, (1.0,) * 3)])
    key(o, "location", [(R1 - 9, at, "QUAD_IN"), (R1 + 4, (at[0], at[1], 60.0))])
    vis(o, f, R1 + 4)
    o = number("2", (0.15, 25, 0), 8.2, ink())
    key(o, "scale", [(R1 - 1, (1.10, 1.10, 0.82), "BACK_OUT"), (R1 + 9, (1, 1, 1))])
    key(o, "location", [(R1 - 12, (0.15, 25, 42), "QUAD_IN"), (R1 - 1, (0.15, 25, 0), "LINEAR"), (ONE - 12, (0.15, 25, 0), "QUAD_IN"), (ONE + 2, (0.15, 25, 34))])
    vis(o, R1 - 13, ONE + 2)


def puffs(at, f0, n=30, rad=2.6, seed=1, s=1.0):
    """ring of dust after a landing"""
    r = random.Random(seed)
    m = bpy.data.materials.get("Dust6")
    if not m:
        m = bpy.data.materials.new("Dust6")
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.remove(nt.nodes["Principled BSDF"])
        d, tr, mx = nt.nodes.new("ShaderNodeBsdfDiffuse"), nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
        d.inputs[0].default_value = (*srgb((0.86, 0.85, 0.83)), 1)
        lw, oi = nt.nodes.new("ShaderNodeLayerWeight"), nt.nodes.new("ShaderNodeObjectInfo")
        lw.inputs[0].default_value = 0.45
        mt = nt.nodes.new("ShaderNodeMath")                                                  # soft edge, fades with the alpha of the object colour
        mt.operation, mt.use_clamp = "SUBTRACT", True
        mt.inputs[0].default_value = 1.0
        nt.links.new(lw.outputs["Facing"], mt.inputs[1])
        m2 = nt.nodes.new("ShaderNodeMath")
        m2.operation = "POWER"
        m2.inputs[1].default_value = 1.6
        nt.links.new(mt.outputs[0], m2.inputs[0])
        m3 = nt.nodes.new("ShaderNodeMath")
        m3.operation = "MULTIPLY"
        nt.links.new(m2.outputs[0], m3.inputs[0])
        nt.links.new(oi.outputs["Alpha"], m3.inputs[1])
        nt.links.new(m3.outputs[0], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(d.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
    for i in range(n):
        a = 2 * math.pi * (i + r.uniform(-0.3, 0.3)) / n
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1, location=(0, 0, 0))
        o = bpy.context.object
        for p in o.data.polygons:
            p.use_smooth = True
        o.data.materials.append(m)
        o.visible_shadow = False
        q, e = r.uniform(0.75, 1.2) * rad, r.uniform(0.7, 1.25) * s
        c, d = math.cos(a), math.sin(a)
        L = 34
        for f in range(0, L + 1, 2):
            u = f / L
            g = 1 - (1 - u) ** 3
            o.location = (at[0] + c * (0.75 + q * g), at[1] + d * (1.15 + q * g), at[2] + 0.10 + 0.30 * e * u)
            z = e * (0.12 + 0.30 * g)
            o.scale = (z, z, z * 0.72)
            o.color = (1, 1, 1, 0.80 * (1 - u) ** 1.4)
            for p in ("location", "scale", "color"):
                o.keyframe_insert(p, frame=f0 + f)
        kit3.linear(o)
        vis(o, f0, f0 + L)


def rhinos():
    out = []
    for nm, at, face, f0, s in (("RhA_", (-1.75, 11.6, 0), 24, R1, 1.24), ("RhB_", (2.45, 13.2, 0), -32, R2, 1.18)):
        o = rhino.build(bpy, nm, at, face, s)
        key(o, "location", [(f0 - 13, (*at[:2], 17.0), "QUAD_IN"), (f0, at)])
        vis(o, f0 - 13)
        k = o.data.shape_keys.key_blocks

        def drive(n, seq):
            for f, v, *e in seq:
                k[n].value = v
                k[n].keyframe_insert("value", frame=f)
        drive("squash", [(f0 - 1, -0.35), (f0, 0.2), (f0 + 2, 1.15), (f0 + 7, -0.22), (f0 + 12, 0.08), (f0 + 17, 0)])
        drive("breath", [(f0 + 18 + 22 * i, (i % 2) * 1.0) for i in range(8)])
        puffs(at, f0, 30, 3.0, 3 if nm == "RhA_" else 9)
        out.append((o, drive))
    (a, da), (b, db) = out
    da("down", [(R1, 0), (R1 + 3, 0.9), (R1 + 14, 0), (R1 + 60, 0), (R1 + 72, 0.25)])
    db("down", [(R2, 0), (R2 + 3, 0.9), (R2 + 14, 0.0)])
    da("turn", [(R1 + 12, 0.0), (R1 + 28, 0.35), (R1 + 62, 0.45), (R1 + 90, 0.2)])
    db("turnR", [(R2 + 10, 0), (R2 + 26, 0.55), (R2 + 60, 0.25)])
    da("earL", [(R1 + 20, 0), (R1 + 23, 0.9), (R1 + 27, 0), (R1 + 31, 0.7), (R1 + 36, 0)])
    db("earR", [(R2 + 18, 0), (R2 + 21, 0.9), (R2 + 25, 0), (R2 + 46, 0), (R2 + 49, 0.8), (R2 + 53, 0)])
    da("tail", [(R1 + 10 + 9 * i, (-1) ** i * 0.8) for i in range(12)])
    db("tail", [(R2 + 10 + 10 * i, (-1) ** i * 0.8) for i in range(12)])
    for o, _ in out:
        kit3.linear(o.data.shape_keys)
        for fc in kit3.fcurves(o.data.shape_keys):
            for p in fc.keyframe_points:
                p.interpolation = "SINE"
                p.easing = "EASE_IN_OUT"


def gemmesh():
    """cushion cut: table, crown, girdle, pavilion (8-sided)"""
    V = []
    lay = [(0.00, 0.56, 0.42, 1), (0.16, 0.86, 0.30, 1), (0.30, 1.00, 0.10, 1), (0.10, 1.00, 0.00, 0), (0.10, 0.99, -0.06, 0), (0.30, 0.62, -0.46, 1), (0.0, 0.16, -0.80, 1)]
    n = 8
    idx = []
    for a0, r, z, _ in lay:
        idx.append(len(V))
        for j in range(n):
            a = 2 * math.pi * (j + (0.5 if _ and a0 else 0)) / n
            V.append((r * math.cos(a) * 1.12, r * math.sin(a), z))
    import bmesh
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in V]
    bmesh.ops.convex_hull(bm, input=vs)
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(1.0), verts=bm.verts, edges=bm.edges)
    me = bpy.data.meshes.new("Gem")
    bm.to_mesh(me)
    bm.free()
    return me


GEMC = dict(front=(1.0, 0.74, 0.30), back=(1.0, 0.86, 0.60), ior=2.0, refl=0.25, glow=0.02)


def gemmat():
    """deep orange stone: the inside keeps its full reflections, the outside mirrors only a third of the white world"""
    m = bpy.data.materials.new("Gem")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    fr, geo, mp, gl, rf, mx, em, ad = (N("ShaderNode" + k) for k in ("Fresnel", "NewGeometry", "Mix", "BsdfGlossy", "BsdfRefraction", "MixShader", "Emission", "AddShader"))
    fr.inputs["IOR"].default_value = rf.inputs["IOR"].default_value = GEMC["ior"]
    k = N("ShaderNodeMath")
    k.operation = "MULTIPLY"
    L(fr.outputs[0], k.inputs[0])
    mr = N("ShaderNodeMapRange")                                               # front: refl, back: 1
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = GEMC["refl"], 1.0
    L(geo.outputs["Backfacing"], mr.inputs["Value"])
    L(mr.outputs["Result"], k.inputs[1])
    mp.data_type = "RGBA"
    L(geo.outputs["Backfacing"], mp.inputs["Factor"])
    c = [i for i in mp.inputs if i.type == "RGBA"]
    c[0].default_value, c[1].default_value = (1, 1, 1, 1), (*srgb(GEMC["back"]), 1)
    L(next(o for o in mp.outputs if o.type == "RGBA"), gl.inputs["Color"])
    gl.inputs["Roughness"].default_value = rf.inputs["Roughness"].default_value = 0.0
    rf.inputs["Color"].default_value = (*srgb(GEMC["front"]), 1)
    em.inputs[0].default_value, em.inputs[1].default_value = (*srgb((1.0, 0.30, 0.0)), 1), GEMC["glow"]
    L(k.outputs[0], mx.inputs[0])
    L(rf.outputs[0], mx.inputs[1])
    L(gl.outputs[0], mx.inputs[2])
    L(mx.outputs[0], ad.inputs[0])
    L(em.outputs[0], ad.inputs[1])
    L(ad.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def cards(at, s=1.0):
    """dark cards around the stone, seen only in its facets (as in a jeweller's photo)"""
    bk = k6.flat_mat("Card", (0.02, 0.012, 0.01), 0.9, 0.0)
    for dx, dy, dz, w, h in ((-.16, .02, .02, .035, .15), (.15, .10, .06, .045, .15), (0.0, -.05, -.13, .15, .05), (.0, .16, .14, .10, .035)):
        q = mesh("Card", [(-w * s, 0, -h * s), (w * s, 0, -h * s), (w * s, 0, h * s), (-w * s, 0, h * s)], [(0, 1, 2, 3)], bk)
        q.location = (at[0] + dx * s, at[1] + dy * s, at[2] + dz * s)
        q.rotation_euler = k6.Vector((dx, dy, dz)).to_track_quat("Y", "Z").to_euler()
        q.visible_camera = q.visible_shadow = q.visible_diffuse = False


def crystal():
    me = gemmesh()
    me.materials.append(gemmat())
    o = bpy.data.objects.new("Crystal", me)
    link(o)
    r = 0.0165
    for f in range(GEM - 2, N + 3):
        u = (f - GEM) / FPS
        k = ease((f - GEM) / 14, "back") if f > GEM else 0.001
        o.scale = (r * max(0.001, k),) * 3
        q = Quaternion((0, 0, 1), math.radians(-14 + 10 * math.sin(u * 0.9))) @ Quaternion((1, 0, 0), math.radians(56 + 6 * math.sin(u * 1.3))) @ Quaternion((0, 0, 1), math.radians(20 + 34 * u + 300 * math.exp(-max(0, u) * 4)))
        o.rotation_mode, o.rotation_quaternion = "QUATERNION", q
        o.location = (GP[0], GP[1], GP[2] + 0.0012 * math.sin(u * 2.2))
        for p in ("scale", "rotation_quaternion", "location"):
            o.keyframe_insert(p, frame=f)
    kit3.linear(o)
    vis(o, GEM - 1)
    for i, (dx, dy, dz, e) in enumerate(((-0.25, -0.10, 0.30, 1.1), (0.28, 0.16, 0.10, 0.9), (0.0, -0.25, -0.20, 0.5))):
        q = light("AREA", (GP[0] + dx, GP[1] + dy, GP[2] + dz), 0, 0.10, ((1, 0.95, 0.85), (1, 0.8, 0.6), (1, 1, 1))[i], GP)
        for f, v in ((GEM - 8, 0), (GEM + 6, e)):
            q.data.energy = v
            q.data.keyframe_insert("energy", frame=f)
        q.visible_camera = False
    cards(GP)
    o = number("1", (GP[0] + 0.062, GP[1] + 0.012, GP[2] - 0.026), 0.052, ink(), 0.16)
    key(o, "scale", [(ONE - 1, (0.001,) * 3, "BACK_OUT"), (ONE + 9, (1, 1, 1))])
    vis(o, ONE - 1)


def build():
    import time
    from k6 import bright, setup
    setup(N)
    bright()
    t0 = time.time()
    k6.nomouth(person(0).data)
    import bmesh
    hairy = {i for i, m in enumerate(person(0).data.materials) if any(h in m.name.lower() for h in k6.HAIRY)}
    from k6 import vessels
    vessels(0, True)
    H = S["heart"]
    fr = []
    for hair in (False, True):                                                 # the one we look at; his hair is gone for good once he is glass
        me = person(0).data.copy()
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.material_index in hairy) != hair], context="FACES")
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new("FrontHair" if hair else "Front", me)
        link(o)
        xray(o, H, [(XR - 1, -0.3), (XR, 0.0), (XR + 16, 1.55)])
        fr.append(o)
    vis(fr[1], None, XR + 11)
    o = fr[0]
    g = glassperson(0, fine=True)
    bpy.data.objects.remove(g.children[0])                                     # its own body turns to glass, only the vessels are new
    for c in g.children:
        vis(c, XR, R1 + 2)
    h = bpy.data.objects[g["heart"]]
    for f in range(XR - 2, R1 + 4):
        u = ((f - XR) / FPS * 1.5) % 1.0
        k = 1 + 0.30 * math.exp(-((u - 0.06) / 0.05) ** 2) + 0.16 * math.exp(-((u - 0.24) / 0.06) ** 2)
        h.scale = (k,) * 3
        h.keyframe_insert("scale", frame=f)
    kit3.linear(h)
    vis(o, None, R1 + 2)
    for v in S["pulse"]:
        for f, x in ((XR, 0.0), (XR + 300, 15.0)):
            v.outputs[0].default_value = x
            v.outputs[0].keyframe_insert("default_value", frame=f)
        kit3.linear(v.id_data)
    print(f"front {time.time() - t0:.0f}s", flush=True)
    ring()
    counter()
    rhinos()
    crystal()
    print(f"rest {time.time() - t0:.0f}s", flush=True)
    gx, gy, gz = GP
    flight([
        (0, (0.13, -1.12, 1.63), (0.04, 0.0, 1.615), 35, None, 2.8),
        (6, (0.15, -1.60, 1.70), (0.04, 0.5, 1.60), 33, 1.65, 3.2),
        (22, (0.10, -13.5, 7.4), (0.0, 12, 2.2), 28, 20, 8),
        (38, (-0.6, -34.5, 17.0), (0, 14, 1.2), 27, 45, 11),
        (54, (-0.2, -36.5, 17.8), (0, 15, 1.4), 27, 45, 11),
        (70, (0.9, -24.0, 9.6), (0.2, 12, 2.2), 29, 22, 8),
        (84, (1.25, -3.8, 1.95), (0.30, 0.4, 1.40), 34, 4.2, 3.5),
        (94, (0.98, -2.05, 1.47), (0.33, 0.0, 1.35), 36, 2.15, 2.8),
        (116, (0.74, -1.62, 1.40), (0.30, 0.0, 1.35), 36, 1.75, 2.8),
        (126, (0.84, 0.25, 1.38), (0.20, 10.5, 1.75), 32, 7, 5),
        (136, (1.05, 3.9, 0.85), (0.20, 12.0, 1.75), 31, 8.4, 6),
        (162, (0.25, 5.0, 0.72), (0.15, 12.0, 1.62), 31, 6.6, 6),
        (188, (-0.30, 6.05, 0.98), (0.14, 12.0, 1.30), 32, 5.6, 8),
        (208, (0.27, gy - 0.195, 1.085), (gx + 0.006, gy, gz), 46, 0.235, 30),
        (232, (gx + 0.060, gy - 0.158, gz + 0.022), (gx + 0.026, gy, gz + 0.001), 47, 0.165, 34),
        (278, (gx - 0.030, gy - 0.145, gz + 0.016), (gx + 0.023, gy, gz + 0.000), 49, 0.148, 34),
        (290, (gx - 0.012, gy - 0.080, gz + 0.010), (gx + 0.003, gy, gz), 46, 0.075, 30),
        (300, (gx - 0.001, gy - 0.019, gz + 0.003), (gx, gy, gz), 40, 0.030, 20),
    ], smooth=3.2, shakes=((WAVE + 1, 0.10, 16), (R1, 0.085, 16), (R2, 0.085, 18)))
    print(f"camera {time.time() - t0:.0f}s", flush=True)
    crowd()                                                                    # last: everything else is slow with thousands of objects around
    print(f"crowd {time.time() - t0:.0f}s", flush=True)
    return N
