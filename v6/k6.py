"""Kit of video 6: bright endless world, one long camera path with a moving focus, crowds, glass people with golden blood, big numbers"""
import json
import math
import os
import random
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [p for p in (f"{R}/v6", f"{R}/v4/scenes", f"{R}/v4", f"{R}/v3") if p not in sys.path]
import kit3  # noqa: E402
from kit3 import *  # noqa: E402,F401,F403
from kit3 import S, bpy, ease, empty, flat_mat, fcurves, light, link, mesh, new_mat, noise1, np, srgb  # noqa: E402
from mathutils import Quaternion, Vector  # noqa: E402

FPS = 30
INK, GOLDC = (0.085, 0.085, 0.105), (0.98, 0.66, 0.08)
INTER = f"{R}/assets/fonts/Inter.ttf"
B6 = f"{R}/assets/blend6"


def setup(N, spp=None, blur=0.5, bounces=(6, 2, 4, 8, 24)):
    sc = kit3.reset(N, spp or int(os.environ.get("SPP", 20)))
    c = sc.cycles
    c.use_adaptive_sampling = True
    c.adaptive_threshold, c.adaptive_min_samples = 0.035, 6
    c.denoising_quality, c.denoising_prefilter = os.environ.get("DNQ", "BALANCED"), os.environ.get("PREF", "ACCURATE")   # FAST left grit in fast things and ragged edges
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = bounces
    c.sample_clamp_indirect = 4.0
    sc.render.fps = FPS
    sc.render.use_motion_blur = blur > 0
    sc.render.motion_blur_shutter = blur
    vl = sc.view_layers[0]
    vl.use_pass_vector = vl.use_pass_z = False
    return sc


def bright(sun=(50, 0, -38), energy=2.7, amb=0.60):
    world((0.70, 0.81, 0.93), (0.945, 0.96, 0.98), amb, (0.92, 0.95, 1.0))                   # noqa: F405
    f = grid_floor(2.0, (0.90, 0.91, 0.925), (0.60, 0.65, 0.72), 0.016, 700, 0, 0.55)        # noqa: F405
    s = light("SUN", (0, 0, 30), energy, 2.2, (1.0, 0.965, 0.91))
    s.rotation_euler = tuple(math.radians(a) for a in sun)
    S.update(sun=s, sun0=energy)
    return f


# ------------------------------------------------------------------ camera: one path, everything moves at once and nothing ever stops dead
def flight(keys, smooth=5.0, drift=0.006, shakes=()):
    """keys = [(frame, loc, target, lens, focus distance or None, f-stop)]; monotone splines, then a Gaussian over time"""
    N = S["N"]
    F = np.array([k[0] for k in keys], float)
    A = np.array([[*k[1], *k[2], math.log(k[3]), math.log(k[4] or max(0.01, (Vector(k[2]) - Vector(k[1])).length)), math.log(k[5] if len(k) > 5 else 8.0)] for k in keys], float)
    pad = 40
    fr = np.arange(1 - pad, N + 3 + pad)
    h = np.diff(F)
    dl = np.diff(A, axis=0) / h[:, None]
    m = np.zeros_like(A)
    m[0], m[-1] = dl[0], dl[-1]
    for j in range(1, len(F) - 1):
        a, b = dl[j - 1], dl[j]
        w1, w2 = 2 * h[j] + h[j - 1], h[j] + 2 * h[j - 1]
        ok = a * b > 0
        m[j][ok] = (w1 + w2) / (w1 / a[ok] + w2 / b[ok])
    P = np.empty((len(fr), A.shape[1]))
    for n, f in enumerate(fr):
        f = min(max(f, F[0]), F[-1])
        i = min(len(F) - 2, max(0, int(np.searchsorted(F, f, "right") - 1)))
        t, d = (f - F[i]) / h[i], h[i]
        P[n] = (2 * t**3 - 3 * t**2 + 1) * A[i] + (t**3 - 2 * t**2 + t) * m[i] * d + (-2 * t**3 + 3 * t**2) * A[i + 1] + (t**3 - t**2) * m[i + 1] * d
    if smooth:
        q = np.arange(-int(3 * smooth), int(3 * smooth) + 1)
        g = np.exp(-0.5 * (q / smooth) ** 2)
        g /= g.sum()
        P = np.stack([np.convolve(np.pad(P[:, c], len(q) // 2, "edge"), g, "valid") for c in range(P.shape[1])], 1)
    bpy.ops.object.camera_add()
    c = bpy.context.object
    bpy.context.scene.camera = c
    c.data.sensor_width, c.data.clip_start, c.data.clip_end = 36, 0.002, 3000
    c.data.dof.use_dof = True
    c.rotation_mode = "QUATERNION"
    last = None
    for f in range(0, N + 3):
        v = P[f - fr[0]]
        loc, tg = Vector(v[:3]), Vector(v[3:6])
        d = (tg - loc).length
        t = f / FPS * 0.8
        loc = loc + Vector((noise1(t, 1), noise1(t, 2), noise1(t, 3))) * drift * d
        for f0, amp, dur in shakes:
            if f0 <= f < f0 + dur:
                k = amp * math.exp(-4.0 * (f - f0) / dur)
                e = Vector((math.sin(f * 2.1), 0, math.cos(f * 2.6))) * k
                loc, tg = loc + e, tg + e * 0.4
        q = (tg - loc).to_track_quat("-Z", "Y")
        if last is not None and q.dot(last) < 0:
            q.negate()
        last = q
        c.location, c.rotation_quaternion, c.data.lens = loc, q, math.exp(v[6])
        c.data.dof.focus_distance, c.data.dof.aperture_fstop = math.exp(v[7]), math.exp(v[8])
        c.keyframe_insert("location", frame=f)
        c.keyframe_insert("rotation_quaternion", frame=f)
        c.data.keyframe_insert("lens", frame=f)
        c.data.dof.keyframe_insert("focus_distance", frame=f)
        c.data.dof.keyframe_insert("aperture_fstop", frame=f)
    kit3.linear(c)
    kit3.linear(c.data)
    S["cam"], S["path"] = c, P[1 - fr[0]:, :6]
    return c


# ------------------------------------------------------------------ keys
def key(o, path, seq, index=-1):
    """seq = [(frame, value, 'QUAD_IN' ...)], the third item = how it goes on from there (LINEAR if missing)"""
    for q in seq:
        if index >= 0:
            getattr(o, path)[index] = q[1]
        else:
            setattr(o, path, q[1])
        o.keyframe_insert(path, frame=q[0], index=index)
    for fc in fcurves(o):
        if fc.data_path.split(".")[-1] == path.split(".")[-1] and (index < 0 or fc.array_index == index):
            for k, q in zip(fc.keyframe_points, seq):
                i, e = (q[2].split("_") + [""])[:2] if len(q) > 2 else ("LINEAR", "")
                k.interpolation = i
                if e:
                    k.easing = dict(IN="EASE_IN", OUT="EASE_OUT", IO="EASE_IN_OUT")[e]


def vis(o, f0=None, f1=None):
    """rendered only in [f0, f1)"""
    seq = [(-20, f0 is not None, "CONSTANT")]
    if f0 is not None:
        seq.append((f0, False, "CONSTANT"))
    if f1 is not None:
        seq.append((f1, True, "CONSTANT"))
    key(o, "hide_render", seq)


# ------------------------------------------------------------------ big numbers
def number(s, loc, h, mat=None, depth=0.10, rot=(90, 0, 0), font=INTER, name="Num"):
    """solid digits standing on the floor, h = height of a digit"""
    cu = bpy.data.curves.new(name, "FONT")
    k = "F" + font
    if k not in S:
        S[k] = bpy.data.fonts.load(font)
    cu.font = S[k]
    cu.body, cu.align_x, cu.align_y = s, "CENTER", "BOTTOM_BASELINE"
    cu.size = h / 0.727
    cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset = h * depth / 2, h * 0.012, 2, h * 0.014
    cu.space_character = 0.94
    cu.resolution_u = 10
    o = bpy.data.objects.new(name, cu)
    link(o)
    o.location, o.rotation_euler = loc, tuple(math.radians(a) for a in rot)
    o.data.materials.append(mat or ink())
    return o


def ink():
    return bpy.data.materials.get("Ink6") or flat_mat("Ink6", INK, 0.30, 0.5, coat=0.3)


def goldm(name="Gold6", rough=0.26, em=0.10):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = flat_mat(name, (0.98, 0.70, 0.13), rough, 0.6, metal=0.35, coat=0.4)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = (*srgb((1.0, 0.66, 0.08)), 1)
    b.inputs["Emission Strength"].default_value = em
    return m


# ------------------------------------------------------------------ people
def person(k):
    """mesh object of an ordinary person (not linked), with its joints"""
    n = f"P{k}"
    o = bpy.data.objects.get(n)
    if o is None:
        with bpy.data.libraries.load(f"{B6}/p{k}.blend") as (_, b):
            b.objects = [n]
        o = bpy.data.objects[n]
    return o


def joints(k):
    return {a: [Vector(v[0]), Vector(v[1])] for a, v in json.loads(person(k)["joints"]).items()}


HAIRY = ("hair", "brow", "lash", "bob", "eye", "fur", "bun", "beard", "cornea", "iris")


def glass(name="Glass6", rim=(0.36, 0.53, 0.74), mid=(0.875, 0.93, 0.975), p=1.9):
    """clear body for bright backgrounds: dark blue edges, see-through middle"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    glassnodes(m.node_tree, m.node_tree.nodes["Material Output"].inputs[0], rim, mid, p)
    return m


def glassnodes(nt, sock, rim=(0.36, 0.53, 0.74), mid=(0.875, 0.93, 0.975), p=1.9):
    N, L = nt.nodes.new, nt.links.new
    lw = N("ShaderNodeLayerWeight")
    lw.inputs[0].default_value = 0.5
    pw = N("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = p
    L(lw.outputs["Facing"], pw.inputs[0])
    tr, em, mx = N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeMixShader")
    tr.inputs[0].default_value = (*srgb(mid), 1)
    em.inputs[0].default_value = (*srgb(rim), 1)
    em.inputs[1].default_value = 0.9
    cl = N("ShaderNodeMath")
    cl.operation, cl.inputs[1].default_value = "MULTIPLY", 0.85
    L(pw.outputs[0], cl.inputs[0])
    L(cl.outputs[0], mx.inputs[0])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    lp, m2, t2 = N("ShaderNodeLightPath"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent")   # only a light shadow
    t2.inputs[0].default_value = (0.93, 0.95, 0.97, 1)
    L(lp.outputs["Is Shadow Ray"], m2.inputs[0])
    L(mx.outputs[0], m2.inputs[1])
    L(t2.outputs[0], m2.inputs[2])
    if sock is not None:
        L(m2.outputs[0], sock)
    return m2.outputs[0]


def nomouth(me):
    """the inside of the mouth shows as a ball when the head is glass: delete the skin nobody can see from outside"""
    import bmesh
    from mathutils.bvhtree import BVHTree
    if me.get("nomouth"):
        return
    me["nomouth"] = 1
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    skin = {i for i, m in enumerate(me.materials) if m and "skin" in m.name.lower()}
    t = BVHTree.FromPolygons([v.co for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces if f.material_index in skin])  # without hair, or the scalp goes too
    top = max(v.co.z for v in bm.verts)
    r = random.Random(1)
    D = [Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() for _ in range(70)]
    bad = []
    for f in bm.faces:
        c = f.calc_center_median()
        if f.material_index in skin and top - 0.30 < c.z < top - 0.06 and abs(c.x) < 0.045 and \
                all(t.ray_cast(c + f.normal * 2e-4, d, 3.0)[0] is not None for d in D if d.dot(f.normal) > 0.05):
            bad.append(f)
    print("mouth faces", len(bad), flush=True)
    bmesh.ops.delete(bm, geom=bad, context="FACES")
    bm.to_mesh(me)
    bm.free()


def glassman(k):
    """glass copy of person k without hair and eyes (mesh)"""
    n = f"G{k}"
    me = bpy.data.meshes.get(n)
    if me:
        return me
    import bmesh
    nomouth(person(k).data)
    me = person(k).data.copy()
    me.name = n
    bad = {i for i, m in enumerate(me.materials) if m and any(h in m.name.lower() for h in HAIRY)}
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in bad], context="FACES")
    for f in bm.faces:
        f.material_index = 0
    bm.to_mesh(me)
    bm.free()
    me.materials.clear()
    me.materials.append(glass())
    return me


def bloodmat(name="Blood6", s0=2.2, heart=(0, -0.02, 1.27)):
    """glowing gold, a bright pulse runs from the heart outwards: S['pulse'] = value node (seconds)"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    em = N("ShaderNodeEmission")
    tc, vm = N("ShaderNodeTexCoord"), N("ShaderNodeVectorMath")
    vm.operation = "DISTANCE"
    vm.inputs[1].default_value = heart
    L(tc.outputs["Object"], vm.inputs[0])
    v = N("ShaderNodeValue")
    S.setdefault("pulse", []).append(v)
    M = lambda op, a, b: _math(nt, op, a, b)                                                 # noqa: E731
    w = M("FRACT", M("SUBTRACT", M("MULTIPLY", vm.outputs["Value"], 0.95), v.outputs[0]), None)
    w = M("POWER", w, 7.0)
    L(M("ADD", s0, M("MULTIPLY", w, 7.0)), em.inputs[1])
    em.inputs[0].default_value = (*srgb((1.0, 0.60, 0.06)), 1)
    L(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def _math(nt, op, a, b):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def vessels(k, fine=True, seed=5):
    """tree of blood vessels inside person k: one curve object data"""
    n = f"V{k}{int(fine)}"
    if n in bpy.data.curves:
        return bpy.data.curves[n]
    J = joints(k)
    r = random.Random(seed)
    H = lambda b, t=0: np.array(J[b][t])                                                     # noqa: E731
    heart = H("spine01") * 0.35 + H("spine02") * 0.65 + np.array([0.02, -0.035, 0])
    S["heart"] = heart
    Z = []                                                                                   # (points, radii, limb radius)

    def path(pts, r0, r1, lim, n=7):
        pts = [np.array(p, float) for p in pts]
        q = []
        for i in range(len(pts) - 1):
            p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
            for j in range(n):
                t = j / n
                q.append(0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
        q.append(pts[-1])
        Z.append((np.array(q), np.linspace(r0, r1, len(q)), lim))
    pel = (H("upperleg01.L") + H("upperleg01.R")) / 2 + np.array([0, -0.02, 0.05])
    nk = H("neck01")
    path([heart, heart + (0.0, 0.03, 0.07), heart + (0, 0.05, -0.04), (heart + pel) / 2 + (0, 0.03, 0), pel], 0.0105, 0.0080, 0.095)
    path([heart + (0.0, 0.03, 0.07), nk + (0, 0, 0)], 0.009, 0.0075, 0.05)
    hd = (H("eye.L") + H("eye.R")) / 2 + np.array([0, 0.085, 0.025])
    for s, b in ((1, "L"), (-1, "R")):
        o = lambda x, y=0, z=0: np.array([s * x, y, z])                                      # noqa: E731, B023
        path([nk, H("neck02") + o(0.030, -0.01), H("neck03") + o(0.034, 0.0), hd + o(0.048, 0.0, -0.05), hd + o(0.058, -0.02, 0.0), hd + o(0.040, -0.03, 0.055)], 0.006, 0.002, 0.020)
        path([nk, H(f"clavicle.{b}", 1) * 0.6 + nk * 0.4, H(f"upperarm01.{b}"), H(f"lowerarm01.{b}"), H(f"wrist.{b}")], 0.0078, 0.0045, 0.036)
        path([pel, H(f"upperleg01.{b}") + (0, -0.01, -0.03), H(f"upperleg02.{b}"), H(f"lowerleg01.{b}"), H(f"lowerleg02.{b}"), H(f"foot.{b}")], 0.0082, 0.0042, 0.058)
        path([H(f"foot.{b}"), H(f"foot.{b}") * 0.3 + H(f"foot.{b}", 1) * 0.7], 0.004, 0.002, 0.02)
        for f in range(1, 6):
            c = [x for x in (f"finger{f}-1.{b}", f"finger{f}-2.{b}", f"finger{f}-3.{b}") if x in J]
            path([H(f"wrist.{b}")] + [H(x) for x in c] + [H(c[-1], 1)], 0.0030, 0.0012, 0.006, 4)
        for q in range(7):                                                                   # ribs
            z = -0.10 + 0.045 * q
            a = [heart + np.array([s * 0.125 * math.sin(t), 0.02 - 0.085 * math.cos(t) * (1 if t < 9 else 1), z - 0.02 * math.sin(t)]) for t in np.linspace(math.pi, 0.25, 7)]
            path(a, 0.0032, 0.0014, 0.03, 3)
    L2 = []
    for q, rad, lim in Z:                                                                    # branches that stay inside the limb
        ln = np.linalg.norm(np.diff(q, axis=0), axis=1).sum()
        for _ in range(int(ln * (30 if fine else 11))):
            i = r.randrange(1, len(q) - 1)
            t = q[min(i + 1, len(q) - 1)] - q[i - 1]
            t /= np.linalg.norm(t) + 1e-9
            u = np.array([r.gauss(0, 1) for _ in range(3)])
            u -= t * (u @ t)
            u /= np.linalg.norm(u)
            p, d, pts = q[i].copy(), t * 0.5 + u * 0.9, [q[i].copy()]
            st = lim * 0.30
            for s_ in range(r.randint(6, 10)):
                d = d * 0.75 + t * 0.35 + np.array([r.gauss(0, 0.28) for _ in range(3)])
                d /= np.linalg.norm(d)
                p = p + d * st
                j = int(np.argmin(((q - p) ** 2).sum(1)))
                e = p - q[j]
                m = np.linalg.norm(e)
                if m > lim:
                    p = q[j] + e * lim / m
                pts.append(p.copy())
            L2.append((np.array(pts), np.linspace(rad[i] * 0.45, 0.0006, len(pts)), lim))
    cu = bpy.data.curves.new(n, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", 1.0, 1 if fine else 0, True
    for q, rad, _ in Z + L2:
        sp = cu.splines.new("POLY")
        sp.points.add(len(q) - 1)
        sp.points.foreach_set("co", np.c_[q, np.ones(len(q))].ravel())
        sp.points.foreach_set("radius", np.broadcast_to(rad, len(q)).copy() * (1.0 if fine else 1.9))
    cu.materials.append(bloodmat())
    return cu


def glassperson(k, loc=(0, 0, 0), rz=0.0, s=1.0, fine=False):
    """glass body + golden vessels + heart; returns the root"""
    e = empty(loc, "GP")
    e.rotation_euler.z = math.radians(rz)
    e.scale = (s,) * 3
    for d in (glassman(k), vessels(k, fine)):
        o = bpy.data.objects.new("gp", d)
        link(o)
        o.parent = e
    hm = bpy.data.meshes.get(f"H{k}")
    if hm is None:
        hm = heartmesh(f"H{k}")
    h = bpy.data.objects.new("heart", hm)
    link(h)
    h.parent = e
    h.location = S["heart"]
    e["heart"] = h.name
    return e


def heartmesh(name):
    V, F, n, m = [], [], 28, 18
    for i in range(m + 1):
        a = math.pi * i / m
        for j in range(n):
            b = 2 * math.pi * j / n
            x, y, z = math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)
            w = 1.0 + 0.16 * z
            V.append((0.040 * x * w + 0.010 * (z < 0) * -z * -1.0, 0.033 * y * w, 0.050 * z - 0.010 * abs(x) * (z > 0) + 0.008 * (abs(x) > 0.3) * (z > 0)))
    for i in range(m):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F)
    me.polygons.foreach_set("use_smooth", np.ones(len(F), bool))
    me.materials.append(heartmat())
    return me


def heartmat():
    m = bpy.data.materials.get("Heart6")
    if not m:
        m = flat_mat("Heart6", (1.0, 0.55, 0.05), 0.3, 0.5)
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Emission Color"].default_value = (*srgb((1.0, 0.56, 0.05)), 1)
        b.inputs["Emission Strength"].default_value = 3.0
    return m


def xray(o, heart, seq):
    """turns an ordinary person into glass from the heart outwards: seq = [(frame, radius in m)]"""
    o.data = o.data.copy()
    for i, m in enumerate(list(o.data.materials)):
        m = m.copy()
        o.data.materials[i] = m
        nt = m.node_tree
        N, L = nt.nodes.new, nt.links.new
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        old = out.inputs[0].links[0].from_socket
        tc, vm = N("ShaderNodeTexCoord"), N("ShaderNodeVectorMath")
        vm.operation = "DISTANCE"
        vm.inputs[1].default_value = tuple(heart)
        L(tc.outputs["Object"], vm.inputs[0])
        v = N("ShaderNodeValue")
        for f, r in seq:
            v.outputs[0].default_value = r
            v.outputs[0].keyframe_insert("default_value", frame=f)
        nz = N("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 14
        L(tc.outputs["Object"], nz.inputs["Vector"])
        d = _math(nt, "ADD", vm.outputs["Value"], _math(nt, "MULTIPLY", nz.outputs["Fac"], 0.10))
        k = _math(nt, "LESS_THAN", d, v.outputs[0])
        if any(h in m.name.lower() for h in HAIRY):
            g = N("ShaderNodeBsdfTransparent").outputs[0]
        else:
            g = glassnodes(nt, None)
        ed = N("ShaderNodeEmission")
        ed.inputs[0].default_value, ed.inputs[1].default_value = (*srgb((1.0, 0.62, 0.08)), 1), 7.0
        m0, m1 = N("ShaderNodeMixShader"), N("ShaderNodeMixShader")
        e = _math(nt, "LESS_THAN", d, _math(nt, "ADD", v.outputs[0], 0.022))                 # a thin glowing front
        L(e, m0.inputs[0])
        L(old, m0.inputs[1])
        L(ed.outputs[0], m0.inputs[2])
        L(k, m1.inputs[0])
        L(m0.outputs[0], m1.inputs[1])
        L(g, m1.inputs[2])
        L(m1.outputs[0], out.inputs[0])
        kit3.linear(nt)
