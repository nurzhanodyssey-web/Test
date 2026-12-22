"""Video 3 3D kit: render setup, white-grid "ladder" world, black studio, smooth cameras, mesh helpers.
Scenes: v3/scenes/s_*.py -> SCENES = {shot_id: build(N)}; rendered by v3/r3.py."""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
sys.path.insert(0, V3)
import human  # noqa: E402
from human import Person, flat_mat, new_mat, srgb  # noqa: E402,F401

UB = "/usr/share/fonts/opentype/urw-base35/"
BOLD, REG = UB + "NimbusSans-Bold.otf", UB + "NimbusSans-Regular.otf"
GREEN = (0.36, 0.86, 0.36)
GOLD = (1.0, 0.76, 0.30)
S = {}          # shared handles of the current scene (sun, world nodes, ...)


# ------------------------------------------------------------------ setup
def reset(N, spp=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S.clear()
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    c = sc.cycles
    c.device = "CPU"
    c.samples = spp or int(os.environ.get("SPP", 3))
    c.use_adaptive_sampling = False
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_quality = "BALANCED"
    c.denoising_prefilter = "FAST"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 4, 2, 3, 4, 8
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 3.0
    c.blur_glossy = 0.6
    sc.render.use_persistent_data = True
    sc.render.fps = 24
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.frame_start, sc.frame_end = 1, N
    sc.view_settings.view_transform = "Standard"
    vl = sc.view_layers[0]
    vl.use_pass_vector = vl.use_pass_z = True
    S["N"] = N
    return sc


def world(sky=(0.62, 0.74, 0.88), horizon=(0.93, 0.95, 0.97), amb=0.75, ambcol=(0.86, 0.92, 1.0), cam=1.0):
    """camera sees a vertical gradient (horizon -> sky), light comes from a flat ambient colour"""
    sc = bpy.context.scene
    w = bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lp = nt.nodes.new("ShaderNodeLightPath")
    b1, b2 = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeBackground")
    b1.inputs[0].default_value = (*srgb(ambcol), 1)
    b1.inputs[1].default_value = amb
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.interpolation = "EASE"
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.0, (*srgb(horizon), 1)
    e[1].position, e[1].color = 0.42, (*srgb(sky), 1)
    nt.links.new(tc.outputs["Generated"], sp.inputs[0])
    nt.links.new(sp.outputs[2], rp.inputs[0])
    nt.links.new(rp.outputs[0], b2.inputs[0])
    b2.inputs[1].default_value = cam
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(b1.outputs[0], mix.inputs[1])
    nt.links.new(b2.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    S.update(world=w, amb=b1.inputs[1], camsky=b2.inputs[1], amb0=amb, cam0=cam, horizon=horizon)
    return w


def light(kind="AREA", loc=(0, 0, 5), energy=500, size=3, color=(1, 1, 1), target=None, spot=45, blend=0.6, size_y=None):
    bpy.ops.object.light_add(type=kind, location=loc)
    o = bpy.context.object
    o.data.energy = energy
    o.data.color = color
    if kind == "AREA":
        o.data.size = size
        if size_y:
            o.data.shape = "RECTANGLE"
            o.data.size_y = size_y
    elif kind == "SUN":
        o.data.angle = math.radians(size)
    else:
        o.data.shadow_soft_size = size
    if kind == "SPOT":
        o.data.spot_size = math.radians(spot)
        o.data.spot_blend = blend
    if target is not None:
        aim(o, target)
    return o


def aim(o, target):
    o.rotation_euler = (Vector(target) - Vector(o.location)).to_track_quat("-Z", "Y").to_euler()


def grid_floor(spacing=1.5, col=(0.905, 0.915, 0.93), line=(0.50, 0.54, 0.60), lw=0.020, size=900, z=0.0, rough=0.45):
    """endless white tiles; the lines keep a constant apparent weight with distance (no aliasing)"""
    m, nt, b = new_mat("Grid", rough, 0.25)
    L = nt.links.new
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sx = nt.nodes.new("ShaderNodeSeparateXYZ")
    L(geo.outputs["Position"], sx.inputs[0])
    cd = nt.nodes.new("ShaderNodeCameraData")

    def M(op, a, b_=None, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        n.use_clamp = clamp
        for i, v in enumerate((a, b_, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L(v, n.inputs[i])
        return n.outputs[0]
    d = cd.outputs["View Distance"]
    w = M("MAXIMUM", M("MULTIPLY", d, 0.0013), lw)
    k = M("DIVIDE", lw, w)
    lines = None
    for ax in (0, 1):
        f = M("FRACT", M("DIVIDE", sx.outputs[ax], spacing))
        dist = M("MULTIPLY", M("SUBTRACT", 0.5, M("ABSOLUTE", M("SUBTRACT", f, 0.5))), spacing)
        v = M("SUBTRACT", 1.0, M("DIVIDE", dist, w), clamp=True)
        lines = v if lines is None else M("MAXIMUM", lines, v)
    fac = M("MULTIPLY", M("POWER", lines, 0.7), M("MULTIPLY", k, M("EXPONENT", M("MULTIPLY", d, -1 / 70.0))))
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    L(fac, mx.inputs[0])
    mx.inputs[6].default_value = (*srgb(col), 1)
    mx.inputs[7].default_value = (*srgb(line), 1)
    L(mx.outputs[2], b.inputs["Base Color"])
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    o = bpy.context.object
    o.name = "Floor"
    o.data.materials.append(m)
    # far haze into the horizon colour
    hz = nt.nodes.new("ShaderNodeEmission")
    hz.inputs[0].default_value = (*srgb(S.get("horizon", (0.93, 0.95, 0.97))), 1)
    hz.inputs[1].default_value = 1.0
    ms = nt.nodes.new("ShaderNodeMixShader")
    fog = M("SUBTRACT", 1.0, M("EXPONENT", M("MULTIPLY", M("MAXIMUM", M("SUBTRACT", d, 30.0), 0.0), -1 / 160.0)), clamp=True)
    L(fog, ms.inputs[0])
    out = nt.nodes["Material Output"]
    L(b.outputs[0], ms.inputs[1])
    L(hz.outputs[0], ms.inputs[2])
    L(ms.outputs[0], out.inputs[0])
    S["haze"] = hz.inputs[1]
    return o


def ladder(N, sun=(46, 0, -40), spp=None, energy=2.35):
    """the bright white-grid world of the ladder"""
    sc = reset(N, spp)
    world((0.66, 0.77, 0.89), (0.86, 0.90, 0.94), 0.52)
    grid_floor()
    s = light("SUN", (0, 0, 20), energy, 1.6, (1.0, 0.97, 0.92))
    s.rotation_euler = tuple(math.radians(a) for a in sun)
    S.update(sun=s, sun0=energy)
    return sc


def dim(seq, at=(0, 0, 0), h=9.0, power=2600, cone=26, off=(0, -1.2)):
    """seq = [(frame, day)], day 1 = bright world, 0 = darkness with a spotlight on `at`"""
    sp = light("SPOT", (at[0] + off[0], at[1] + off[1], at[2] + h), 0, 0.12, (1, 0.98, 0.94), at, cone, 0.5)
    for f, v in seq:
        k = 0.035 + 0.965 * v
        S["sun"].data.energy = S["sun0"] * (0.0 if v < 0.02 else v)
        S["sun"].data.keyframe_insert("energy", frame=f)
        S["amb"].default_value = S["amb0"] * k
        S["amb"].keyframe_insert("default_value", frame=f)
        S["camsky"].default_value = S["cam0"] * k
        S["camsky"].keyframe_insert("default_value", frame=f)
        if "haze" in S:
            S["haze"].default_value = k
            S["haze"].keyframe_insert("default_value", frame=f)
        sp.data.energy = power * (1 - v)
        sp.data.keyframe_insert("energy", frame=f)
    return sp


def studio(N, col=(0.045, 0.045, 0.05), spp=None, floor=True, rough=0.35, fade=(5.0, 13.0)):
    """black studio with a soft pool of light; the floor melts into the background (no horizon line)"""
    sc = reset(N, spp)
    bg = (0.030, 0.030, 0.035)
    world(bg, bg, 0.05, (0.8, 0.85, 1), 1.0)
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=120)
        o = bpy.context.object
        m, nt, b = new_mat("Black", rough, 0.4)
        b.inputs["Base Color"].default_value = (*srgb(col), 1)
        human._bump(nt, b, 3.0, 0.10, 0.02)
        o.data.materials.append(m)
        g = nt.nodes.new("ShaderNodeNewGeometry")
        ln = nt.nodes.new("ShaderNodeVectorMath")
        ln.operation = "LENGTH"
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs[1].default_value, mr.inputs[2].default_value = fade
        em, ms = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeMixShader")
        em.inputs[0].default_value = (*srgb(bg), 1)
        nt.links.new(g.outputs["Position"], ln.inputs[0])
        nt.links.new(ln.outputs["Value"], mr.inputs[0])
        nt.links.new(mr.outputs[0], ms.inputs[0])
        nt.links.new(b.outputs[0], ms.inputs[1])
        nt.links.new(em.outputs[0], ms.inputs[2])
        nt.links.new(ms.outputs[0], nt.nodes["Material Output"].inputs[0])
        S["floor"] = o
    return sc


# ------------------------------------------------------------------ animation helpers
def ease(t, kind="io"):
    t = min(1.0, max(0.0, t))
    if kind == "io":
        return t * t * t * (t * (6 * t - 15) + 10)
    if kind == "s":
        return t * t * (3 - 2 * t)
    if kind == "out":
        return 1 - (1 - t) ** 3
    if kind == "in":
        return t ** 3
    if kind == "back":
        c = 1.4
        return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
    if kind == "elastic":
        return 1 - math.exp(-6 * t) * math.cos(t * 13)
    return t


def fcurves(idb):
    ad = idb.animation_data if hasattr(idb, "animation_data") else idb.id_data.animation_data
    if not ad or not ad.action:
        return []
    a = ad.action
    if hasattr(a, "fcurves"):
        return list(a.fcurves)
    return [fc for la in a.layers for st in la.strips for cb in st.channelbags for fc in cb.fcurves]


def linear(idb):
    for fc in fcurves(idb):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


def constant(idb):
    for fc in fcurves(idb):
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"


def anim(o, path, fn, f0=1, f1=None, step=1, index=-1):
    """sample fn(frame) into dense linear keys"""
    f1 = f1 or S["N"] + 2
    for f in list(range(f0, f1 + 1, step)):
        v = fn(f)
        if index >= 0:
            getattr(o, path)[index] = v
        else:
            setattr(o, path, v)
        o.keyframe_insert(path, frame=f, index=index)
    linear(o)
    return o


def tween(o, path, seq, kind="io", index=-1):
    """seq = [(frame, value)], eased segment by segment"""
    f0, f1 = seq[0][0], seq[-1][0]

    def fn(f):
        if f <= f0:
            return seq[0][1]
        for (a, va), (b, vb) in zip(seq, seq[1:]):
            if f <= b:
                k = ease((f - a) / max(1e-6, b - a), kind)
                if isinstance(va, (int, float)):
                    return va + (vb - va) * k
                return tuple(x + (y - x) * k for x, y in zip(va, vb))
        return seq[-1][1]
    return anim(o, path, fn, int(f0), int(f1), 1, index)


def show(o, f0=None, f1=None):
    """visible only in [f0, f1)"""
    obs = [o] + list(o.children_recursive)
    for x in obs:
        if f0 and f0 > 1:
            x.hide_render = True
            x.keyframe_insert("hide_render", frame=1)
            x.hide_render = False
            x.keyframe_insert("hide_render", frame=f0)
        if f1:
            if not (f0 and f0 > 1):
                x.hide_render = False
                x.keyframe_insert("hide_render", frame=1)
            x.hide_render = True
            x.keyframe_insert("hide_render", frame=f1)
        for fc in fcurves(x):
            if fc.data_path == "hide_render":
                for k in fc.keyframe_points:
                    k.interpolation = "CONSTANT"


def pop(o, f0, dur=9, s=1.0, kind="back"):
    """scale in with a small overshoot"""
    base_ = tuple(o.scale)
    anim(o, "scale", lambda f: tuple(b * max(1e-4, ease((f - f0) / dur, kind)) * s for b in base_), 1 if f0 <= 1 else f0 - 1, f0 + dur)
    show(o, f0)


def noise1(t, seed=0):
    r = random.Random(seed)
    return sum(math.sin(t * (0.7 + 0.9 * k) + r.uniform(0, 6.28)) / (k + 1) for k in range(4)) / 2


def cam(keys, lens=35, kind="io", drift=0.012, dof=None, roll=0.0, sway=0.6):
    """keys = [(frame, loc, target[, lens])]; one smooth path sampled every frame, plus a tiny living drift"""
    keys = [k if len(k) > 3 else (*k, lens) for k in keys]
    bpy.ops.object.camera_add()
    c = bpy.context.object
    bpy.context.scene.camera = c
    c.data.sensor_width = 36
    c.data.clip_end = 2000
    c.data.clip_start = 0.02
    F = np.array([k[0] for k in keys], float)
    A = np.array([[*k[1], *k[2], k[3]] for k in keys], float)

    def at(f):
        if len(F) == 1 or f <= F[0]:
            return A[0]
        if f >= F[-1]:
            return A[-1]
        i = min(len(F) - 2, int(np.searchsorted(F, f, "right") - 1))
        if len(F) == 2:
            return A[0] + (A[1] - A[0]) * ease((f - F[0]) / (F[1] - F[0]), kind)
        h = F[i + 1] - F[i]
        t = (f - F[i]) / h

        def tan(j):
            if j == 0 or j == len(F) - 1:
                if kind in ("io", "s"):
                    return 0 * A[0]
                n = 1 if j == 0 else j
                return (A[n] - A[n - 1]) / (F[n] - F[n - 1])
            a, b = (A[j] - A[j - 1]) / (F[j] - F[j - 1]), (A[j + 1] - A[j]) / (F[j + 1] - F[j])
            m = np.where(a * b > 0, 2 * a * b / np.where(np.abs(a + b) < 1e-9, 1, a + b), 0)   # monotone: no overshoot
            return m
        m0, m1 = tan(i) * h, tan(i + 1) * h
        return ((2 * t**3 - 3 * t**2 + 1) * A[i] + (t**3 - 2 * t**2 + t) * m0 + (-2 * t**3 + 3 * t**2) * A[i + 1] + (t**3 - t**2) * m1)
    last = None
    for f in range(1, S["N"] + 3):
        v = at(f)
        loc, tg = Vector(v[:3]), Vector(v[3:6])
        d = (tg - loc).length
        if drift:
            t = f / 24 * sway
            loc = loc + Vector((noise1(t, 1), noise1(t, 2), noise1(t, 3))) * drift * d * 0.6
            tg = tg + Vector((noise1(t, 4), noise1(t, 5), noise1(t, 6))) * drift * d * 0.35
        q = (tg - loc).to_track_quat("-Z", "Y")
        if roll:
            q = q @ Quaternion((0, 0, 1), math.radians(roll))
        if last is not None and q.dot(last) < 0:
            q.negate()
        last = q
        c.rotation_mode = "QUATERNION"
        c.location, c.rotation_quaternion, c.data.lens = loc, q, v[6]
        c.keyframe_insert("location", frame=f)
        c.keyframe_insert("rotation_quaternion", frame=f)
        c.data.keyframe_insert("lens", frame=f)
        if dof:
            c.data.dof.use_dof = True
            c.data.dof.aperture_fstop = dof
            c.data.dof.focus_distance = (tg - loc).length
            c.data.dof.keyframe_insert("focus_distance", frame=f)
    linear(c)
    linear(c.data)
    S["cam"] = c
    for o in S.get("sprites", []):          # clouds and smoke always face the camera
        t = o.constraints.new("COPY_ROTATION")
        t.target = c
        r = o.get("roll", 0.0)
        if r:
            t.mix_mode = "BEFORE"
            o.rotation_euler = (0, 0, math.radians(r))
        else:
            o.rotation_euler = (0, 0, 0)
    return c


def shake(f0, dur=14, amp=0.05, seed=3):
    """decaying impact shake on top of the camera move"""
    c = S["cam"]
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(6)]
    for f in range(max(1, f0 - 1), f0 + dur + 2):
        k = amp * math.exp(-(f - f0) / (dur / 3.5)) if f >= f0 else 0
        if f >= f0 + dur:
            k = 0
        c.delta_location = tuple(k * math.sin(f * w + p) for w, p in zip((2.3, 2.9, 2.6), ph))
        c.keyframe_insert("delta_location", frame=f)
    linear(c)


# ------------------------------------------------------------------ mesh helpers
def link(o):
    bpy.context.collection.objects.link(o)
    return o


def empty(loc=(0, 0, 0), name="E", parent=None):
    o = link(bpy.data.objects.new(name, None))
    o.location = loc
    if parent:
        o.parent = parent
    return o


def mesh(name, V, F, mat=None, loc=(0, 0, 0), smooth=True, parent=None, sub=0, bevel=0, solid=0, mats=None, idx=None, uv=None, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F])
    me.validate()
    if smooth:
        me.shade_smooth()
    for m in (mats or ([mat] if mat else [])):
        me.materials.append(m)
    if idx is not None:
        me.polygons.foreach_set("material_index", np.asarray(idx, np.int32))
    if uv is not None:
        u = me.uv_layers.new(name="UV")
        li = np.empty(len(me.loops), np.int32)
        me.loops.foreach_get("vertex_index", li)
        u.data.foreach_set("uv", np.asarray(uv, np.float32)[li].ravel())
    o = link(bpy.data.objects.new(name, me))
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    if parent:
        o.parent = parent
    if solid:
        md = o.modifiers.new("So", "SOLIDIFY")
        md.thickness = solid
        md.offset = 0
    if bevel:
        md = o.modifiers.new("Be", "BEVEL")
        md.width, md.segments, md.limit_method = bevel, 3, "ANGLE"
    if sub:
        md = o.modifiers.new("Su", "SUBSURF")
        md.levels = md.render_levels = sub
    return o


def box(size, loc=(0, 0, 0), mat=None, bevel=0.01, rot=(0, 0, 0), parent=None, name="Box", seg=3, origin="c"):
    """origin 'c' = centre, 'b' = bottom centre"""
    x, y, z = (s / 2 for s in size)
    zz = (-z, z) if origin == "c" else (0, 2 * z)
    V = [(-x, -y, zz[0]), (x, -y, zz[0]), (x, y, zz[0]), (-x, y, zz[0]), (-x, -y, zz[1]), (x, -y, zz[1]), (x, y, zz[1]), (-x, y, zz[1])]
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh(name, V, F, mat, loc, False, parent, rot=rot)
    if bevel:
        md = o.modifiers.new("Be", "BEVEL")
        md.width, md.segments = min(bevel, min(size) * 0.45), seg
        md.harden_normals = False
        o.data.shade_smooth()
        w = o.modifiers.new("WN", "WEIGHTED_NORMAL")
        w.keep_sharp = False
    return o


def cyl(r, h, loc=(0, 0, 0), mat=None, rot=(0, 0, 0), parent=None, n=40, r2=None, bevel=0.0, name="Cyl", cap=True, origin="c"):
    r2 = r if r2 is None else r2
    z0, z1 = (-h / 2, h / 2) if origin == "c" else (0, h)
    prof = [(r, z0), (r2, z1)]
    if bevel:
        prof = [(r - bevel, z0), (r, z0 + bevel), (r2, z1 - bevel), (r2 - bevel, z1)]
    return lathe(prof, loc, mat, rot, parent, n, name, cap, smooth=True, auto=True)


def lathe(prof, loc=(0, 0, 0), mat=None, rot=(0, 0, 0), parent=None, n=48, name="Lathe", cap=True, sx=1.0, sy=1.0, smooth=True, auto=False, sub=0):
    V, F = [], []
    for r, z in prof:
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append((r * sx * math.cos(a), r * sy * math.sin(a), z))
    for a in range(len(prof) - 1):
        for j in range(n):
            F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
    if cap:
        F.append(list(range(n))[::-1])
        F.append(list(range((len(prof) - 1) * n, len(prof) * n)))
    o = mesh(name, V, F, mat, loc, smooth, parent, sub=sub, rot=rot)
    if auto:
        o.data.set_sharp_from_angle(angle=math.radians(35))
    return o


def sphere(r, loc=(0, 0, 0), mat=None, parent=None, seg=32, sx=1, sy=1, sz=1, name="Sph", rot=(0, 0, 0)):
    k = seg // 2
    V, F = [], []
    for a in range(k + 1):
        th = math.pi * a / k
        for j in range(seg):
            ph = 2 * math.pi * j / seg
            V.append((r * sx * math.sin(th) * math.cos(ph), r * sy * math.sin(th) * math.sin(ph), r * sz * math.cos(th)))
    for a in range(k):
        for j in range(seg):
            F.append((a * seg + j, (a + 1) * seg + j, (a + 1) * seg + (j + 1) % seg, a * seg + (j + 1) % seg))
    return mesh(name, V, F, mat, loc, True, parent, rot=rot)


def tube(pts, r, mat=None, parent=None, n=10, closed=False, name="Tube", loc=(0, 0, 0), rs=None, cap=True):
    """round pipe along a polyline (parallel transport frame)"""
    P = [Vector(p) for p in pts]
    k = len(P)
    V, F = [], []
    up = None
    for i, p in enumerate(P):
        a = P[(i - 1) % k] if (closed or i) else p
        b = P[(i + 1) % k] if (closed or i < k - 1) else p
        t = (b - a).normalized()
        if up is None:
            up = t.orthogonal().normalized()
        up = (up - t * up.dot(t)).normalized()
        s = t.cross(up)
        rr = rs[i] if rs else r
        for j in range(n):
            an = 2 * math.pi * j / n
            V.append(p + up * (rr * math.cos(an)) + s * (rr * math.sin(an)))
    for i in range(k if closed else k - 1):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + (j + 1) % n, ((i + 1) % k) * n + j))
    if cap and not closed:
        F += [list(range(n))[::-1], list(range((k - 1) * n, k * n))]
    return mesh(name, V, F, mat, loc, True, parent)


def extrude(pts, h, loc=(0, 0, 0), mat=None, rot=(0, 0, 0), parent=None, bevel=0.0, name="Ext", smooth=False):
    """2D outline (x, y), counter-clockwise, extruded along +z"""
    n = len(pts)
    V = [(x, y, 0) for x, y in pts] + [(x, y, h) for x, y in pts]
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)]
    o = mesh(name, V, F, mat, loc, smooth, parent, rot=rot)
    if bevel:
        md = o.modifiers.new("Be", "BEVEL")
        md.width, md.segments, md.limit_method, md.angle_limit = bevel, 2, "ANGLE", math.radians(40)
    if smooth:
        o.data.set_sharp_from_angle(angle=math.radians(35))
    return o


def rrect(w, h, r, n=6):
    """rounded rectangle outline"""
    out = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def loft(rings, mat=None, loc=(0, 0, 0), parent=None, cap=True, sub=0, name="Loft", closed=True, rot=(0, 0, 0)):
    """skin a list of equally long point rings"""
    n = len(rings[0])
    V = [p for r in rings for p in r]
    F = []
    for a in range(len(rings) - 1):
        for j in range(n if closed else n - 1):
            F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
    if cap:
        F += [list(range(n))[::-1], list(range((len(rings) - 1) * n, len(rings) * n))]
    return mesh(name, V, F, mat, loc, True, parent, sub=sub, rot=rot)


def text(s, loc=(0, 0, 0), size=0.5, mat=None, rot=(90, 0, 0), font=BOLD, align="CENTER", ext=0.004, parent=None, valign="BOTTOM_BASELINE", name="Txt", spacing=0.95):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    cu.size = size
    cu.font = bpy.data.fonts.load(font, check_existing=True)
    cu.align_x = align
    cu.align_y = valign
    cu.extrude = ext
    cu.space_character = spacing
    cu.resolution_u = 4
    o = link(bpy.data.objects.new(name, cu))
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    cu.materials.append(mat or flat_mat("Ink", (0.03, 0.03, 0.035), 0.6))
    if parent:
        o.parent = parent
    return o


def emit(name, color, strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*srgb(color), 1)
    e.inputs[1].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def img_mat(name, path, rough=0.6, spec=0.3, emission=0.0, alpha=False):
    m, nt, b = new_mat(name, rough, spec)
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(path, check_existing=True)
    im.extension = "EXTEND"
    nt.links.new(im.outputs[0], b.inputs["Base Color"])
    if emission:
        nt.links.new(im.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emission
    if alpha:
        nt.links.new(im.outputs[1], b.inputs["Alpha"])
    return m


def card(w, h, mat, loc=(0, 0, 0), rot=(90, 0, 0), parent=None, name="Card", bend=0.0, n=1):
    """textured rectangle, bottom-left uv (0,0), centred"""
    V, F, UV = [], [], []
    for i in range(n + 1):
        x = -w / 2 + w * i / n
        z = bend * (1 - (2 * i / n - 1) ** 2)
        for j in (0, 1):
            V.append((x, -h / 2 + h * j, z))
            UV.append((i / n, j))
    for i in range(n):
        F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    return mesh(name, V, F, mat, loc, True, parent, uv=UV, rot=rot)


def noise_mat(name, c0, c1, scale=6, rough=0.8, spec=0.2, bump=0.0, bscale=None, detail=5, metal=0.0, lo=0.35, hi=0.65, dist=0.02, coat=0.0):
    """two-tone noise material with optional bump (object coordinates)"""
    m, nt, b = new_mat(name, rough, spec, coat=coat)
    b.inputs["Metallic"].default_value = metal
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = lo, hi
    rp.color_ramp.elements[0].color = (*srgb(c0), 1)
    rp.color_ramp.elements[1].color = (*srgb(c1), 1)
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs[0], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    if bump:
        human._bump(nt, b, bscale or scale * 3, bump, dist)
    return m


def gold(name="Gold", rough=0.16):
    return flat_mat(name, GOLD, rough, 0.5, metal=1.0)


def steel(name="Steel", col=(0.72, 0.74, 0.78), rough=0.28):
    return flat_mat(name, col, rough, 0.5, metal=1.0)


# ------------------------------------------------------------------ the ladder
def column(x, h, y=0.0, w=2.4, d=2.4, label=None, grow=None, lab_h=0.62, h0=0.02, dur=26, color=GREEN):
    """green price column. grow = frame when it starts to rise (None = already there). Returns (block, top_empty)"""
    m = flat_mat(f"Green{x}", color, 0.5, 0.25)
    o = box((w, d, 1.0), (x, y, 0), m, 0.0, origin="b", name="Column")
    top = empty((x, y, 0), "Top")

    def H(f):
        if grow is None:
            return h
        return h0 + (h - h0) * ease((f - grow) / dur, "io")
    if grow is None:
        o.scale.z = h
        top.location.z = h
    else:
        anim(o, "scale", lambda f: (1, 1, H(f)), 1, None)
        anim(top, "location", lambda f: (x, y, H(f)), 1, None)
    if label:
        ink = flat_mat("Ink", (0.03, 0.03, 0.035), 0.6)
        t = text(label, (x, y - d / 2 - 0.012, 0), lab_h, ink, ext=0.006)
        if grow is None:
            t.location.z = max(0.06, h - lab_h * 1.15)
        else:
            anim(t, "location", lambda f: (x, y - d / 2 - 0.012, max(0.06, H(f) - lab_h * 1.15)), 1, None)
            show(t, grow + 3)
    return o, top
