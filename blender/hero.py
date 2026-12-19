"""'Max' — the channel's own cartoon presenter.

Stylized proportions (big head, readable face at small size), mustard hoodie,
charcoal trousers, white sneakers, round glasses, messy brown hair.
Face: eyes with iris/pupil/highlight, posable eyebrows, swappable mouths
(smile / grin / shock / flat / worried) for expressions.

    J = hero.create(loc=(0,0,0), rot_z=0)
    hero.pose(J, shoulder_R=(-40, 10, 0))          # degrees
    hero.expression(J, "shock")                     # or keyframe with frame=
"""
import math

import bpy  # noqa: I001
import bmesh
from mathutils import Vector

import lib

HOODIE = (0.95, 0.66, 0.10)
HOODIE_DARK = (0.80, 0.50, 0.06)
PANTS = (0.17, 0.18, 0.21)
SNEAKER = (0.95, 0.95, 0.95)
SOLE = (0.12, 0.12, 0.13)
SKIN = (0.86, 0.60, 0.46)
HAIR = (0.24, 0.14, 0.07)
IRIS = (0.30, 0.18, 0.08)
LIP = (0.55, 0.18, 0.16)
MOUTH_IN = (0.22, 0.04, 0.05)
GLASSES = (0.08, 0.08, 0.09)


def _mat_skin():
    m = bpy.data.materials.get("HeroSkin")
    if m:
        return m
    m = lib.material("HeroSkin", SKIN, rough=0.5, spec=0.3)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Subsurface Weight"].default_value = 0.0
    b.inputs["Subsurface Radius"].default_value = (0.4, 0.15, 0.08)
    b.inputs["Subsurface Scale"].default_value = 0.05
    return m


def _mat_fabric(name, color):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = lib.material(name, color, rough=0.85, spec=0.15)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Sheen Weight"].default_value = 0.4
    return m


def _mesh_obj(name, bm, mat, parent, loc=(0, 0, 0), smooth=True, subsurf=0):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = smooth
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(mat)
    o.parent = parent
    o.location = loc
    if subsurf:
        mod = o.modifiers.new("sub", "SUBSURF")
        mod.levels = mod.render_levels = subsurf
    return o


def _ellipsoid(name, r, mat, parent, loc=(0, 0, 0), sx=1, sy=1, sz=1, seg=32):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
    return _mesh_obj(name, bm, mat, parent, loc)


def _limb(name, r0, r1, length, mat, parent, loc=(0, 0, 0)):
    """Tapered capsule hanging down from its origin: radius r0 at top, r1 at bottom."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=18, radius=1.0)
    for v in bm.verts:
        z = v.co.z
        if z >= 0:
            v.co *= r0
        else:
            v.co.x *= r1
            v.co.y *= r1
            v.co.z = z * r1 - length
    # smooth taper along the straight section
    for v in bm.verts:
        if -length < v.co.z < 0:
            t = -v.co.z / length
            k = (r0 + (r1 - r0) * t) / r0
            v.co.x *= k
            v.co.y *= k
    return _mesh_obj(name, bm, mat, parent, loc)


def _joint(name, parent, loc):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.empty_display_size = 0.04
    e.parent = parent
    e.location = loc
    e.rotation_mode = "XYZ"
    return e


def _on_head(cx, cz, r, dx, dz, sy=1.0):
    """Point on the front (-Y) of an ellipsoid head centred at (0,0,cz)."""
    x, z = dx, dz
    y = -math.sqrt(max(r * r - x * x - z * z, 0)) * sy
    return Vector((cx + x, y, cz + z))


def _mouth_curve(name, pts, mat, parent, bevel=0.009):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = bevel
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    o = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(mat)
    o.parent = parent
    return o


OUTFITS = {
    # Max: the presenter
    "hoodie": dict(top=HOODIE, top_dark=HOODIE_DARK, pants=PANTS, shoe=SNEAKER, hair=HAIR, hoodie=True),
    # office worker / trader / engineer: white shirt, navy tie
    "shirt": dict(top=(0.95, 0.95, 0.97), top_dark=(0.85, 0.86, 0.9), pants=(0.12, 0.14, 0.25),
                  shoe=(0.06, 0.06, 0.07), hair=(0.03, 0.03, 0.035), hoodie=False, tie=(0.10, 0.16, 0.45)),
    # casual founder / young guy: blue tee, jeans
    "casual": dict(top=(0.20, 0.45, 0.85), top_dark=(0.16, 0.36, 0.70), pants=(0.15, 0.22, 0.40),
                   shoe=SNEAKER, hair=(0.10, 0.07, 0.05), hoodie=False, tie=None),
    # 17th-century king: crimson robe, gold trim (crown added in the shot)
    "royal": dict(top=(0.55, 0.04, 0.10), top_dark=(0.95, 0.75, 0.25), pants=(0.40, 0.03, 0.08),
                  shoe=(0.15, 0.08, 0.04), hair=(0.35, 0.22, 0.10), hoodie=False, tie=None),
    # executive: dark suit jacket
    "suit": dict(top=(0.13, 0.14, 0.18), top_dark=(0.10, 0.11, 0.14), pants=(0.13, 0.14, 0.18),
                 shoe=(0.06, 0.06, 0.07), hair=(0.45, 0.42, 0.40), hoodie=False, tie=(0.75, 0.08, 0.10)),
}


def create(loc=(0, 0, 0), rot_z=0.0, name="Max", glasses=True, outfit="hoodie", skin_tone=None):
    O = OUTFITS[outfit]
    skin = _mat_skin() if skin_tone is None else lib.material(f"Skin{skin_tone}", skin_tone, rough=0.5, spec=0.3)
    hood = _mat_fabric(f"Top{O['top']}", O["top"])
    hood_d = _mat_fabric(f"TopD{O['top_dark']}", O["top_dark"])
    pants = _mat_fabric(f"Pants{O['pants']}", O["pants"])
    snk = lib.material(f"Shoe{O['shoe']}", O["shoe"], rough=0.6)
    sole = lib.material("Sole", SOLE, rough=0.7)
    hair = lib.material(f"Hair{O['hair']}", O["hair"], rough=0.65, spec=0.4)

    root = _joint(name, None, loc)
    root.rotation_euler.z = rot_z
    J = {"root": root, "name": name}
    pelvis = _joint(name + "_pelvis", root, (0, 0, 0.80))
    chest = _joint(name + "_chest", pelvis, (0, 0, 0.42))
    J.update(pelvis=pelvis, chest=chest)

    # torso (hoodie) — rounded, slightly pear shaped, hangs from chest
    _limb(name + "_torso", 0.20, 0.19, 0.30, hood, chest, (0, 0, -0.02)).scale = (1.0, 0.72, 1.0)
    # hoodie hem band + pocket + hood roll
    if not O["hoodie"]:
        # collar + tie instead of hood, drawstrings and pocket
        for sx in (-1, 1):
            c = _ellipsoid(f"{name}_collar_{sx}", 0.05, hood, chest, (0.045 * sx, -0.1, 0.165), sx=1.0, sy=0.5, sz=0.6)
            c.rotation_euler = (0, math.radians(-30 * sx), 0)
        if O.get("tie"):
            tie = lib.material(f"Tie{O['tie']}", O["tie"], rough=0.5)
            _ellipsoid(name + "_knot", 0.025, tie, chest, (0, -0.14, 0.15), sx=1.0, sy=0.6, sz=1.0)
            tb = _limb(name + "_tie", 0.022, 0.035, 0.22, tie, chest, (0, -0.145, 0.13))
            tb.scale = (1, 0.35, 1)
    hem = _ellipsoid(name + "_hem", 0.195, hood_d, pelvis, (0, 0, 0.07), sx=1.0, sy=0.74, sz=0.22)
    pocket = None if not O["hoodie"] else _ellipsoid(name + "_pocket", 0.11, hood_d, pelvis, (0, -0.13, 0.17), sx=1.15, sy=0.25, sz=0.55)
    if O["hoodie"]:
        _hood(name, hood, chest)
    # trousers top
    _ellipsoid(name + "_hips", 0.175, pants, pelvis, (0, 0, -0.02), sx=1.0, sy=0.72, sz=0.55)
    return _rest(J, name, chest, pelvis, skin, hood, hood_d, pants, snk, sole, hair, glasses)


def _hood(name, hood, chest):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.10, minor_radius=0.036, major_segments=32, minor_segments=12)
    t = bpy.context.object
    t.name = name + "_hood"
    t.data.materials.append(hood)
    t.parent = chest
    t.location = (0, 0.03, 0.17)
    t.rotation_euler = (math.radians(-12), 0, 0)
    t.scale = (1.1, 1.0, 0.8)
    bpy.ops.object.shade_smooth()
    # drawstrings
    for sx in (-1, 1):
        _limb(f"{name}_string_{sx}", 0.008, 0.008, 0.12, lib.material("String", (0.97, 0.97, 0.95)),
              chest, (0.04 * sx, -0.135, 0.13))


def _rest(J, name, chest, pelvis, skin, hood, hood_d, pants, snk, sole, hair, glasses):
    white = lib.material("EyeWhite", (0.97, 0.97, 0.96), rough=0.15, spec=0.6)
    iris = lib.material("Iris", IRIS, rough=0.2, spec=0.6)
    black = lib.material("Pupil", (0.01, 0.01, 0.01), rough=0.1, spec=0.7)
    shine = lib.material("EyeShine", (1, 1, 1), emission=4.0)
    lip = lib.material("Lip", LIP, rough=0.5)
    m_in = lib.material("MouthIn", MOUTH_IN, rough=0.6)
    teeth = lib.material("Teeth", (0.96, 0.95, 0.92), rough=0.3)
    gl = lib.material("Glasses", GLASSES, rough=0.25, spec=0.6)
    brow = lib.material("Brow", (0.18, 0.10, 0.05), rough=0.7)

    # neck + head
    neck = _joint(name + "_neck", chest, (0, 0, 0.18))
    _limb(name + "_neckm", 0.05, 0.05, 0.05, skin, neck, (0, 0, 0.05))
    head = _joint(name + "_head", neck, (0, 0, 0.04))
    J.update(neck=neck, head=head)
    HR, HZ = 0.19, 0.19  # head radius and centre height above head joint
    _ellipsoid(name + "_headm", HR, skin, head, (0, 0, HZ), sx=0.95, sy=0.98, sz=1.06, seg=48)
    # ears
    for sx in (-1, 1):
        _ellipsoid(f"{name}_ear_{sx}", 0.045, skin, head, (0.178 * sx, 0.0, HZ - 0.01), sx=0.45, sy=0.8, sz=1.0)
    # nose
    _ellipsoid(name + "_nose", 0.03, skin, head, _on_head(0, HZ, HR, 0, -0.035, 0.98) + Vector((0, -0.006, 0)),
               sx=0.9, sy=0.8, sz=1.0)
    # eyes: big sclera, iris, pupil, highlight
    J["eyes"] = []
    for sx in (-1, 1):
        p = _on_head(0, HZ, HR, 0.068 * sx, 0.035, 0.98)
        eye = _joint(f"{name}_eye_{sx}", head, p + Vector((0, 0.018, 0)))
        _ellipsoid(f"{name}_sclera_{sx}", 0.046, white, eye, (0, 0, 0), sx=0.85, sy=0.6, sz=1.05)
        _ellipsoid(f"{name}_iris_{sx}", 0.026, iris, eye, (0, -0.024, -0.003), sx=1, sy=0.35, sz=1.05)
        _ellipsoid(f"{name}_pupil_{sx}", 0.015, black, eye, (0, -0.031, -0.003), sx=1, sy=0.3, sz=1.05)
        _ellipsoid(f"{name}_shine_{sx}", 0.0065, shine, eye, (0.009, -0.035, 0.011), sy=0.4)
        J["eyes"].append(eye)
        # eyebrow on its own joint (raise / tilt for expressions)
        bj = _joint(f"{name}_brow_{sx}", head, _on_head(0, HZ, HR, 0.07 * sx, 0.098, 0.98) + Vector((0, -0.004, 0)))
        b = _limb(f"{name}_browm_{sx}", 0.012, 0.012, 0.06, brow, bj, (0.03 * sx, 0, 0))
        b.rotation_euler = (0, math.radians(90 * sx), 0)
        b.scale = (1, 0.6, 1)
        J[f"brow_{'L' if sx > 0 else 'R'}"] = bj
    # glasses: two round rims + bridge
    if glasses:
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.052, minor_radius=0.006, major_segments=40, minor_segments=8)
            r = bpy.context.object
            r.name = f"{name}_rim_{sx}"
            r.data.materials.append(gl)
            r.parent = head
            r.location = _on_head(0, HZ, HR, 0.068 * sx, 0.032, 0.98) + Vector((0, -0.03, 0))
            r.rotation_euler = (math.radians(90), 0, math.radians(-12 * sx))
            bpy.ops.object.shade_smooth()
            arm = _limb(f"{name}_temple_{sx}", 0.005, 0.005, 0.15, gl, head,
                        (0.118 * sx, -0.13, HZ + 0.032))
            arm.rotation_euler = (math.radians(-90), 0, math.radians(-8 * sx))
        br = _limb(f"{name}_bridge", 0.005, 0.005, 0.03, gl, head, (0.015, -0.183, HZ + 0.04))
        br.rotation_euler = (0, math.radians(90), 0)
    # hair: messy cap of blobs
    cap = _ellipsoid(name + "_hair", HR * 1.03, hair, head, (0, 0.03, HZ + 0.06), sx=0.97, sy=0.98, sz=0.8)
    cap.scale = (1, 1, 1)
    for i, (x, y, z, s) in enumerate([(-0.08, -0.11, 0.165, 0.065), (-0.01, -0.13, 0.175, 0.07),
                                       (0.07, -0.11, 0.165, 0.065), (0.13, -0.05, 0.13, 0.055),
                                       (-0.14, -0.03, 0.12, 0.055), (0.0, -0.04, 0.21, 0.08),
                                       (0.03, 0.06, 0.20, 0.08)]):
        _ellipsoid(f"{name}_tuft_{i}", s, hair, head, (x, y, HZ + z), sx=1.2, sy=1.0, sz=0.7)

    # mouths (only one visible at a time)
    mz = HZ - 0.085
    J["mouths"] = {}
    mouth_root = _joint(name + "_mouth", head, (0, 0, 0))
    def front(x, z, push=0.0):
        return _on_head(0, HZ, HR, x, z - HZ, 0.98) + Vector((0, -push, 0))
    J["mouths"]["smile"] = _mouth_curve(name + "_m_smile", [front(-0.05, mz + 0.012), front(0, mz - 0.012), front(0.05, mz + 0.012)], lip, mouth_root)
    J["mouths"]["flat"] = _mouth_curve(name + "_m_flat", [front(-0.04, mz), front(0, mz - 0.002), front(0.04, mz)], lip, mouth_root)
    J["mouths"]["worried"] = _mouth_curve(name + "_m_worried", [front(-0.04, mz - 0.01), front(-0.015, mz + 0.004), front(0.015, mz - 0.004), front(0.04, mz + 0.006)], lip, mouth_root)
    J["mouths"]["frown"] = _mouth_curve(name + "_m_frown", [front(-0.045, mz - 0.014), front(0, mz + 0.006), front(0.045, mz - 0.014)], lip, mouth_root)
    o = _ellipsoid(name + "_m_shock", 0.036, m_in, mouth_root, front(0, mz - 0.01, -0.012), sx=0.9, sy=0.35, sz=1.25)
    J["mouths"]["shock"] = o
    g = _ellipsoid(name + "_m_grin", 0.045, m_in, mouth_root, front(0, mz - 0.003, -0.016), sx=1.0, sy=0.3, sz=0.45)
    th = _ellipsoid(name + "_m_teeth", 0.04, teeth, g, (0, -0.004, 0.006), sx=1.0, sy=0.3, sz=0.22)
    J["mouths"]["grin"] = g
    J["mouth_extra"] = {"grin": [th]}

    # arms (hoodie sleeves) and hands
    for side, sx in (("L", 1), ("R", -1)):
        sh = _joint(f"{name}_shoulder_{side}", chest, (0.205 * sx, 0, 0.10))
        _limb(f"{name}_uarm_{side}", 0.068, 0.06, 0.20, hood, sh)
        el = _joint(f"{name}_elbow_{side}", sh, (0, 0, -0.23))
        _limb(f"{name}_farm_{side}", 0.06, 0.055, 0.17, hood, el)
        _ellipsoid(f"{name}_cuff_{side}", 0.058, hood_d, el, (0, 0, -0.205), sz=0.45)
        wr = _joint(f"{name}_wrist_{side}", el, (0, 0, -0.225))
        _ellipsoid(f"{name}_palm_{side}", 0.048, skin, wr, (0, 0, -0.045), sx=0.75, sy=1.0, sz=1.1)
        th = _limb(f"{name}_thumb_{side}", 0.017, 0.015, 0.03, skin, wr, (0.0, -0.035, -0.02))
        th.rotation_euler = (math.radians(35), 0, 0)
        hp = _joint(f"{name}_hip_{side}", pelvis, (0.095 * sx, 0, -0.02))
        _limb(f"{name}_thigh_{side}", 0.085, 0.072, 0.30, pants, hp)
        kn = _joint(f"{name}_knee_{side}", hp, (0, 0, -0.36))
        _limb(f"{name}_shin_{side}", 0.072, 0.064, 0.30, pants, kn)
        an = _joint(f"{name}_ankle_{side}", kn, (0, 0, -0.375))
        shoe = _ellipsoid(f"{name}_shoe_{side}", 0.07, snk, an, (0, -0.04, -0.03), sx=0.85, sy=1.55, sz=0.6)
        _ellipsoid(f"{name}_sole_{side}", 0.07, sole, an, (0, -0.04, -0.055), sx=0.9, sy=1.6, sz=0.22)
        J.update({f"shoulder_{side}": sh, f"elbow_{side}": el, f"wrist_{side}": wr,
                  f"hip_{side}": hp, f"knee_{side}": kn, f"ankle_{side}": an})
    # relaxed default
    pose(J, shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0), elbow_L=(-12, 0, 0), elbow_R=(-12, 0, 0))
    expression(J, "smile")
    return J


def pose(J, **deg):
    for k, v in deg.items():
        J[k].rotation_euler = tuple(math.radians(a) for a in v)


def key_pose(J, frame, **deg):
    pose(J, **deg)
    for k in deg:
        J[k].keyframe_insert("rotation_euler", frame=frame)


EXPR = {  # mouth, brow raise (m), inner-brow tilt (deg)
    "smile": ("smile", 0.0, 0), "grin": ("grin", 0.01, 0), "flat": ("flat", 0.0, 0),
    "shock": ("shock", 0.035, -10), "worried": ("worried", 0.012, -18), "angry": ("frown", -0.008, 22),
    "sad": ("frown", 0.006, -20),
}


def expression(J, name, frame=None):
    mouth, raise_, tilt = EXPR[name]
    for k, o in J["mouths"].items():
        hide = k != mouth
        objs = [o] + J.get("mouth_extra", {}).get(k, [])
        for ob in objs:
            ob.hide_render = ob.hide_viewport = hide
            if frame is not None:
                ob.keyframe_insert("hide_render", frame=frame)
    for side, sx in (("L", 1), ("R", -1)):
        b = J[f"brow_{side}"]
        if "_base" not in b:
            b["_base"] = tuple(b.location)
        bx, by, bz = b["_base"]
        b.location = (bx, by, bz + raise_)
        b.rotation_euler = (0, math.radians(tilt * sx), 0)
        if frame is not None:
            b.keyframe_insert("location", frame=frame)
            b.keyframe_insert("rotation_euler", frame=frame)
    if frame is not None:
        for o in J["mouths"].values():
            if o.animation_data and o.animation_data.action:
                for fc in _fcurves(o):
                    for kp in fc.keyframe_points:
                        kp.interpolation = "CONSTANT"


def _fcurves(o):
    act = o.animation_data.action
    if hasattr(act, "fcurves"):
        return act.fcurves
    out = []
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                out.extend(bag.fcurves)
    return out


def look(J, dx=0.0, dz=0.0):
    """Shift pupils (eye direction), small values like 0.01."""
    for e in J["eyes"]:
        for ch in e.children:
            if "_sclera_" in ch.name:
                continue
            base = ch.get("_base") or tuple(ch.location)
            ch["_base"] = base
            ch.location = (base[0] + dx, base[1], base[2] + dz)
