"""Segment 1 — Hook (shots 1–9)."""
import math
import random

import bpy  # noqa: I001
import bmesh
from mathutils import Vector

import hero
import lib


def _base(bg="white", samples=64):
    lib.reset(bg, samples=samples)
    lib.floor(bg)
    if bg == "white":
        lib.key_light(energy=800, loc=(-4, -6, 7), size=5)
        lib.key_light(energy=220, loc=(5, -5, 3), size=8)
        lib.key_light(energy=500, loc=(2, 6, 5), size=4)


def _ease(obj, path):
    if obj.animation_data and obj.animation_data.action:
        for fc in hero._fcurves(obj):
            for k in fc.keyframe_points:
                k.interpolation = "BEZIER"
                k.easing = "EASE_IN_OUT"


# ---------------------------------------------------------------- props
def phone(loc, rot=(0, 0, 0), screen="chat", scale=1.0):
    """Smartphone: dark rounded body, glowing screen with a simple chat UI."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    body = bpy.context.object
    body.name = "Phone"
    body.scale = (0.75 * scale, 0.07 * scale, 1.55 * scale)
    bpy.ops.object.transform_apply(scale=True)
    m = body.modifiers.new("bev", "BEVEL")
    m.width = 0.12 * scale
    m.segments = 8
    body.data.materials.append(lib.material("PhoneBody", (0.05, 0.05, 0.06), rough=0.25, spec=0.7))
    bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_plane_add(size=1)
    scr = bpy.context.object
    scr.scale = (0.68 * scale, 1.46 * scale, 1)
    scr.rotation_euler = (math.radians(90), 0, 0)
    scr.parent = body
    scr.location = (0, -0.0365 * scale, 0)
    scr.data.materials.append(lib.material("Screen", (0.06, 0.09, 0.16), rough=0.15, emission=1.0))
    items = []
    if screen == "chat":
        # incoming grey bubble, outgoing green bubble, contact avatar
        for (x, z, w, h, col) in [(-0.1, 0.42, 0.42, 0.13, (0.35, 0.37, 0.42)),
                                  (0.08, 0.18, 0.44, 0.15, (0.15, 0.75, 0.35)),
                                  (-0.08, -0.05, 0.38, 0.12, (0.35, 0.37, 0.42))]:
            bpy.ops.mesh.primitive_cube_add(size=1)
            b = bpy.context.object
            b.scale = (w * scale, 0.01, h * scale)
            bpy.ops.object.transform_apply(scale=True)
            mm = b.modifiers.new("bev", "BEVEL")
            mm.width = h * scale * 0.45
            mm.segments = 6
            b.data.materials.append(lib.material(f"Bubble{col}", col, emission=0.8))
            b.parent = body
            b.location = (x * scale, -0.045 * scale, z * scale)
            items.append(b)
        # avatar at top
        bpy.ops.mesh.primitive_cylinder_add(radius=0.09 * scale, depth=0.01, rotation=(math.radians(90), 0, 0))
        a = bpy.context.object
        a.data.materials.append(lib.material("Avatar", (0.55, 0.6, 0.7), emission=0.8))
        a.parent = body
        a.location = (0, -0.045 * scale, 0.6 * scale)
    body.location = loc
    body.rotation_euler = tuple(math.radians(r) for r in rot)
    return body


def red_x(parent, loc, size=0.35):
    mat = lib.material("RedX", (0.95, 0.06, 0.06), rough=0.3, emission=1.5)
    for a in (45, -45):
        bpy.ops.mesh.primitive_cube_add(size=1)
        b = bpy.context.object
        b.scale = (size, 0.03, size * 0.2)
        bpy.ops.object.transform_apply(scale=True)
        mm = b.modifiers.new("bev", "BEVEL")
        mm.width = size * 0.08
        mm.segments = 4
        b.data.materials.append(mat)
        b.parent = parent
        b.location = loc
        b.rotation_euler = (0, math.radians(a), 0)


def envelope(loc, rot, s=1.0):
    bpy.ops.mesh.primitive_cube_add(size=1)
    e = bpy.context.object
    e.scale = (0.6 * s, 0.03 * s, 0.4 * s)
    bpy.ops.object.transform_apply(scale=True)
    mm = e.modifiers.new("bev", "BEVEL")
    mm.width = 0.02 * s
    mm.segments = 3
    e.data.materials.append(lib.material("Envelope", (0.30, 0.55, 0.95), rough=0.45))
    flap = lib.material("Flap", (0.95, 0.96, 1.0), rough=0.5)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1)
        f = bpy.context.object
        f.scale = (0.36 * s, 0.01, 0.025 * s)
        bpy.ops.object.transform_apply(scale=True)
        f.data.materials.append(flap)
        f.parent = e
        f.location = (0.15 * s * sx, -0.02 * s, 0.07 * s)
        f.rotation_euler = (0, math.radians(33 * sx), 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.05 * s, depth=0.02, rotation=(math.radians(90), 0, 0))
    seal = bpy.context.object
    seal.data.materials.append(lib.material("Seal", (0.85, 0.1, 0.12), rough=0.4))
    seal.parent = e
    seal.location = (0, -0.03 * s, -0.03 * s)
    e.location = loc
    e.rotation_euler = rot
    return e


def cursor_arrow(loc, rot, s=1.0):
    pts = [(0, 0), (0, -17), (4, -13), (7, -20), (9.6, -19), (6.6, -12.2), (12, -12.2)]
    bm = bmesh.new()
    vs = [bm.verts.new((x * 0.05 * s, 0, y * 0.05 * s)) for x, y in pts]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [g for g in ext["geom"] if isinstance(g, bmesh.types.BMVert)]:
        v.co.y += 0.15 * s
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("Cursor")
    bm.to_mesh(me)
    o = bpy.data.objects.new("Cursor", me)
    bpy.context.collection.objects.link(o)
    mm = o.modifiers.new("bev", "BEVEL")
    mm.width = 0.03 * s
    mm.segments = 4
    o.data.materials.append(lib.material("CursorWhite", (0.98, 0.98, 0.98), rough=0.3, spec=0.6))
    o.location = loc
    o.rotation_euler = rot
    return o


def spark(loc, s=1.0, color=(1.0, 0.62, 0.12)):
    mat = lib.material(f"Spark{color}", color, emission=6)
    for i in range(10):
        a = i * math.pi / 5
        L = (0.55 if i % 2 == 0 else 0.32) * s
        bpy.ops.mesh.primitive_cylinder_add(radius=0.018 * s, depth=L)
        r = bpy.context.object
        r.data.materials.append(mat)
        r.rotation_euler = (0, a, 0)
        d = Vector((math.sin(a), 0, math.cos(a)))
        r.location = Vector(loc) + d * (0.25 * s + L / 2)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08 * s, location=loc)
    bpy.context.object.data.materials.append(mat)


# ---------------------------------------------------------------- shots
def shot_1(dur):
    """Max alone on black, single spotlight, neutral."""
    _base("black")
    J = hero.create(rot_z=math.radians(8))
    hero.expression(J, "flat")
    hero.pose(J, head=(4, 0, 0))
    lib.spotlight_on((0, 0, 0), energy=2500, height=6.5, cone=28)
    f = lib.spotlight_on((0, 0, 1.4), energy=350, height=2.0, cone=22)
    f.location = (0.6, -4.0, 1.9)
    lib.look_at(f, (0, 0, 1.4))
    lib.camera((0.0, -5.4, 1.1), (0, 0, 0.9), lens=50)
    return "still"


def shot_2(dur):
    """A red block appears beside him, already dwarfing him. He looks up."""
    _base("black")
    J = hero.create(loc=(-0.9, 0, 0), rot_z=math.radians(-35))
    hero.expression(J, "worried")
    hero.pose(J, head=(-22, 0, 0), neck=(-8, 0, 0))
    lib.block("Red", 1.3, 1.3, 3.0, loc=(0.75, 0.3, 0), color=lib.CRIMSON, bevel=0.05)
    lib.spotlight_on((0, 0.2, 0), energy=4200, height=8, cone=40)
    lib.key_light(energy=80, loc=(-3, -5, 3), size=6)
    lib.camera((0.1, -7.0, 1.2), (0, 0, 1.4), lens=40)
    return "still"


def shot_3(dur):
    """Pull back: a long row of dim blocks fading into the dark — the graveyard."""
    _base("black", samples=32)
    sc = bpy.context.scene
    fps = sc.render.fps
    N = round(dur * fps)
    J = hero.create(loc=(0, 0, 0), rot_z=math.radians(20))
    hero.expression(J, "worried")
    hero.pose(J, head=(-6, 0, 28))
    dim = (0.35, 0.05, 0.07)
    random.seed(3)
    x = 1.4
    for i in range(14):
        h = 1.2 * (1.32 ** i)
        w = 0.9 + i * 0.25
        lib.block(f"G{i}", w, w, h, loc=(x + w / 2, 1.5 + i * 1.6, 0), color=dim, bevel=0.04)
        x += w + 0.9
    lib.spotlight_on((0, 0, 0), energy=1800, height=6, cone=30)
    for i in range(4):
        bpy.ops.object.light_add(type="AREA", location=(6 + i * 9, -2 + i * 7, 14))
        L = bpy.context.object
        L.data.energy = 3000 * (0.6 ** i)
        L.data.size = 8
    cam = lib.camera((0.4, -3.6, 1.5), (0.4, 0, 1.2), lens=40)
    tgt = bpy.data.objects.new("CamTarget", None)
    bpy.context.collection.objects.link(tgt)
    con = cam.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    cam.location = (0.4, -3.6, 1.5); cam.keyframe_insert("location", frame=1)
    tgt.location = (0.4, 0, 1.2); tgt.keyframe_insert("location", frame=1)
    cam.location = (-4.0, -22.0, 7.0); cam.keyframe_insert("location", frame=N)
    tgt.location = (12.0, 14.0, 3.0); tgt.keyframe_insert("location", frame=N)
    _ease(cam, None)
    _ease(tgt, None)
    return "anim"


def shot_4(dur):
    """Close-up of a smartphone on black."""
    _base("black")
    phone((0, 0, 1.0), rot=(0, 0, -18))
    lib.spotlight_on((0, 0, 1.0), energy=1500, height=4, cone=35)
    lib.key_light(energy=150, loc=(3, -3, 2), size=3)
    lib.camera((0.5, -4.6, 1.3), (0, 0, 1.0), lens=50)
    return "still"


def shot_5(dur):
    """Phone in the foreground: wrong contact, red X. Max behind, shocked (out of focus)."""
    _base("white")
    J = hero.create(loc=(0.75, 0.7, 0), rot_z=math.radians(-25))
    hero.expression(J, "shock")
    hero.pose(J, shoulder_L=(-30, -30, 0), elbow_L=(-110, 0, 0), shoulder_R=(-30, 30, 0), elbow_R=(-110, 0, 0))
    p = phone((-0.35, -1.25, 1.3), rot=(-8, 0, 15), scale=0.36)
    red_x(p, (0.0, -0.05, 0.06), size=0.36 * 0.55)
    cam = lib.camera((-0.2, -2.9, 1.45), (0.15, 0, 1.4), lens=40)
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = p
    cam.data.dof.aperture_fstop = 2.0
    return "still"


def shot_6(dur):
    """'Reply all': dozens of envelopes bursting out from the centre, Max worried."""
    _base("white")
    J = hero.create(loc=(0, 0.8, 0))
    hero.expression(J, "worried")
    hero.pose(J, shoulder_L=(-20, -40, 0), elbow_L=(-100, 0, 0), shoulder_R=(-20, 40, 0), elbow_R=(-100, 0, 0),
              head=(-10, 0, 0))
    random.seed(6)
    for i in range(46):
        a = random.uniform(0, 2 * math.pi)
        r = random.uniform(0.6, 3.4)
        envelope((math.cos(a) * r * 1.3, random.uniform(-0.6, 0.6), max(0.4, 1.6 + math.sin(a) * r * 0.75)),
                 (random.uniform(-0.3, 0.3), random.uniform(-0.8, 0.8), random.uniform(-0.4, 0.4)),
                 s=random.uniform(0.5, 0.85))
    lib.camera((0, -7.5, 1.6), (0, 0, 1.5), lens=38)
    return "still"


def shot_7(dur):
    """Facepalm, tiny '$0' price tag beside him."""
    _base("white")
    J = hero.create(rot_z=math.radians(10))
    hero.expression(J, "sad")
    hero.pose(J, shoulder_R=(-62, -10, 18), elbow_R=(-118, 0, 0), wrist_R=(0, 0, 0), head=(14, 0, -5),
              shoulder_L=(0, -10, 0))
    cam = lib.camera((0.5, -4.4, 1.35), (0.25, 0, 1.15), lens=50)
    lib.tag("$0", (0.75, -0.2, 1.05), cam, size=0.16, plate=(0.15, 0.62, 0.22))
    return "still"


def shot_8(dur):
    """The tiny block shoots up into a giant crimson tower: $340M."""
    _base("white", samples=32)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    J = hero.create(loc=(-1.1, 0, 0), rot_z=math.radians(-25))
    hero.expression(J, "flat", frame=1)
    hero.key_pose(J, 1, head=(0, 0, 0), spine=None) if False else None
    hero.key_pose(J, 1, head=(0, 0, 0), shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0))
    t0, t1 = int(N * 0.12), int(N * 0.55)
    hero.key_pose(J, t0, head=(0, 0, 0), shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0))
    hero.key_pose(J, t1, head=(-30, 0, 0), shoulder_L=(-25, -35, 0), shoulder_R=(-25, 35, 0))
    hero.expression(J, "shock", frame=t0 + 6)
    J["root"].location = (-1.1, 0, 0); J["root"].keyframe_insert("location", frame=t0)
    J["root"].location = (-1.45, 0.25, 0); J["root"].keyframe_insert("location", frame=t1)
    b = lib.block("Grow", 1.0, 1.0, 1.0, loc=(0, 0, 0), color=lib.GREEN, bevel=0.0)
    bpy.ops.object.select_all(action="DESELECT")
    # origin at the base so it grows upward
    b.location = (0.6, 0.5, 0)
    me = b.data
    for v in me.vertices:
        v.co.z += 0.5
    mod = b.modifiers.new("bev", "BEVEL"); mod.width = 0.04; mod.segments = 4; mod.affect = "EDGES"
    mod.limit_method = "NONE"
    b.scale = (0.4, 0.4, 0.4); b.keyframe_insert("scale", frame=1); b.keyframe_insert("scale", frame=t0)
    b.scale = (1.6, 1.6, 5.6); b.keyframe_insert("scale", frame=t1)
    # colour: green -> crimson
    m = bpy.data.materials.new("GrowMat"); m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Roughness"].default_value = 0.35
    bs.inputs["Base Color"].default_value = (*lib.srgb(lib.GREEN), 1)
    bs.inputs["Base Color"].keyframe_insert("default_value", frame=t0)
    bs.inputs["Base Color"].default_value = (*lib.srgb(lib.CRIMSON), 1)
    bs.inputs["Base Color"].keyframe_insert("default_value", frame=t1)
    b.data.materials.clear(); b.data.materials.append(m)
    cam = lib.camera((0.0, -9.0, 1.3), (0, 0, 1.2), lens=40)
    cam.keyframe_insert("location", frame=t0); cam.keyframe_insert("rotation_euler", frame=t0)
    cam.location = (0.3, -15.0, 2.6); lib.look_at(cam, Vector((0.2, 0, 3.4)))
    cam.keyframe_insert("location", frame=t1 + 8); cam.keyframe_insert("rotation_euler", frame=t1 + 8)
    tg = lib.tag("$340M", (0.6, 0.5, 6.5), cam, size=0.62, plate=(0.80, 0.04, 0.10))
    tg.scale = (0, 0, 0); tg.keyframe_insert("scale", frame=t1)
    tg.scale = (1.15, 1.15, 1.15); tg.keyframe_insert("scale", frame=t1 + 5)
    tg.scale = (1, 1, 1); tg.keyframe_insert("scale", frame=t1 + 9)
    for o in (b, cam):
        _ease(o, None)
    return "anim"


def shot_9(dur):
    """Extreme close-up: a cursor clicks, a spark of light."""
    _base("black")
    cursor_arrow((0.05, 0, 0.95), (0, math.radians(-12), 0), s=1.0)
    spark((-0.08, 0.0, 1.0), s=0.6)
    bpy.ops.object.light_add(type="POINT", location=(-0.08, -0.3, 1.0))
    bpy.context.object.data.energy = 60
    bpy.context.object.data.color = (1, 0.8, 0.5)
    lib.key_light(energy=200, loc=(2, -3, 3), size=3)
    lib.camera((0.25, -3.0, 0.75), (0.2, 0, 0.6), lens=55)
    return "still"


SHOTS = {1: shot_1, 2: shot_2, 3: shot_3, 4: shot_4, 5: shot_5, 6: shot_6, 7: shot_7, 8: shot_8, 9: shot_9}
