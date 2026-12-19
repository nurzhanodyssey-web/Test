"""Shared Blender helpers for "The Most Expensive Mistakes in History".

Style: clean minimalist 3D infographic (white or black seamless background,
green / crimson value blocks, small man in a red shirt, labels as real 3D text).
Run scenes with:  python3 blender/shots/<shot>.py
"""
import math
import os

import bpy  # noqa: I001  (bpy must load before bmesh)
import bmesh
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_BOLD = os.path.join(ROOT, "assets", "fonts", "Inter.ttf")
FONT_IMPACT = os.path.join(ROOT, "assets", "fonts", "Anton.ttf")

# ---- palette -------------------------------------------------------------
GREEN = (0.20, 0.78, 0.25)
CRIMSON = (0.80, 0.05, 0.12)
PINK = (0.95, 0.25, 0.40)
SHIRT_RED = (0.75, 0.03, 0.03)
JEANS = (0.06, 0.09, 0.20)
SHOES = (0.25, 0.13, 0.06)
SKIN = (0.80, 0.55, 0.42)
HAIR = (0.05, 0.035, 0.03)
LABEL_BLACK = (0.01, 0.01, 0.01)
LABEL_RED = (0.85, 0.02, 0.02)


def srgb(c):
    """sRGB 0..1 -> linear, so colours match what we see on screen."""
    def f(x):
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return tuple(f(x) for x in c)


# ---- scene ---------------------------------------------------------------
def reset(bg="white", res=(1920, 1080), samples=64, fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.04
    sc.cycles.max_bounces = 4
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2
    sc.cycles.transparent_max_bounces = 4
    sc.cycles.caustics_reflective = False
    sc.cycles.caustics_refractive = False
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.render.film_transparent = False

    world = bpy.data.worlds.new("World")
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    # Light the scene with a soft grey dome; the camera sees the pure bg colour.
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    dome = nt.nodes.new("ShaderNodeBackground")
    dome.inputs[0].default_value = (1, 1, 1, 1)
    dome.inputs[1].default_value = 0.55 if bg == "white" else 0.0
    cam_bg = nt.nodes.new("ShaderNodeBackground")
    v = 1.0 if bg == "white" else 0.0
    cam_bg.inputs[0].default_value = (v, v, v, 1)
    cam_bg.inputs[1].default_value = 1.0
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(dome.outputs[0], mix.inputs[1])
    nt.links.new(cam_bg.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    sc["bg"] = bg
    return sc


def material(name, color, rough=0.45, spec=0.35, emission=0.0, alpha=1.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    lin = srgb(color)
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = spec
    if emission:
        b.inputs["Emission Color"].default_value = (*lin, 1)
        b.inputs["Emission Strength"].default_value = emission
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
    return m


def floor(bg="white", size=200):
    """Seamless floor that fades into the background colour."""
    bpy.ops.mesh.primitive_plane_add(size=size)
    f = bpy.context.object
    f.name = "Floor"
    v = 1.0 if bg == "white" else 0.02
    f.data.materials.append(material("Floor_" + bg, (v, v, v), rough=0.9, spec=0.1))
    if bg == "white":
        f.is_shadow_catcher = True
        bpy.context.scene.render.film_transparent = True
    else:
        f.data.materials[0] = material("FloorDark", (0.03, 0.03, 0.033), rough=0.5, spec=0.25)
    return f


def grid_floor(size=400, spacing=1.0):
    """Light grey-white floor with thin grid lines + pale sky (the 'comparison line' set)."""
    bpy.ops.mesh.primitive_plane_add(size=size)
    f = bpy.context.object
    f.name = "GridFloor"
    m = bpy.data.materials.new("GridFloor")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.8
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1 / spacing, 1 / spacing, 1)
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.012
    br.inputs["Color1"].default_value = (0.93, 0.93, 0.95, 1)
    br.inputs["Color2"].default_value = (0.93, 0.93, 0.95, 1)
    br.inputs["Mortar"].default_value = (0.62, 0.64, 0.68, 1)
    br.offset = 0.0
    br.inputs["Brick Width"].default_value = 1.0
    br.inputs["Row Height"].default_value = 1.0
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    nt.links.new(mp.outputs[0], br.inputs[0])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    f.data.materials.append(m)
    # sky gradient for camera rays
    w = bpy.context.scene.world.node_tree
    cam_bg = [n for n in w.nodes if n.type == "BACKGROUND"][1]
    grad_tc = w.nodes.new("ShaderNodeTexCoord")
    sep = w.nodes.new("ShaderNodeSeparateXYZ")
    ramp = w.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.85, 0.90, 0.97, 1)
    ramp.color_ramp.elements[1].position = 0.45
    ramp.color_ramp.elements[1].color = (0.35, 0.58, 0.88, 1)
    w.links.new(grad_tc.outputs["Generated"], sep.inputs[0])
    w.links.new(sep.outputs["Z"], ramp.inputs[0])
    w.links.new(ramp.outputs[0], cam_bg.inputs[0])
    return f


def key_light(energy=900, loc=(-4, -5, 8), size=6, spot=False):
    kind = "SPOT" if spot else "AREA"
    bpy.ops.object.light_add(type=kind, location=loc)
    L = bpy.context.object
    L.data.energy = energy
    if spot:
        L.data.spot_size = math.radians(40)
        L.data.spot_blend = 0.6
        L.data.shadow_soft_size = 0.4
    else:
        L.data.size = size
    look_at(L, Vector((0, 0, 0.5)))
    return L


def spotlight_on(target=(0, 0, 0), energy=4000, height=7, cone=30):
    """Single theatrical spotlight (for the black-background shots)."""
    bpy.ops.object.light_add(type="SPOT", location=(target[0] + 0.6, target[1] - 1.2, height))
    L = bpy.context.object
    L.data.energy = energy
    L.data.spot_size = math.radians(cone)
    L.data.spot_blend = 0.35
    L.data.shadow_soft_size = 0.3
    look_at(L, Vector(target))
    return L


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def camera(loc, target, lens=50):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    c.data.lens = lens
    look_at(c, Vector(target))
    bpy.context.scene.camera = c
    return c


# ---- geometry ------------------------------------------------------------
def block(name, w, d, h, loc=(0, 0, 0), color=GREEN, bevel=0.04):
    """Value block standing on the floor; loc is the centre of its base."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = name
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    o.location = (loc[0], loc[1], loc[2] + h / 2)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 4
    o.data.materials.append(material(f"Val_{color}", color, rough=0.35, spec=0.5))
    bpy.ops.object.shade_smooth()
    return o


def label(text, loc, size=0.4, color=LABEL_BLACK, font=FONT_BOLD, align="CENTER",
          face=None, depth=0.01):
    """Real 3D text (crisp, correctly spelled). Faces `face` (usually the camera)."""
    curve = bpy.data.curves.new(type="FONT", name="lbl")
    curve.body = text
    curve.font = bpy.data.fonts.load(font, check_existing=True)
    curve.size = size
    curve.extrude = depth
    curve.align_x = align
    curve.align_y = "CENTER"
    o = bpy.data.objects.new("Label_" + text, curve)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.data.materials.append(material(f"Lbl_{color}", color, rough=0.6, emission=0.6))
    if face is not None:
        # billboard toward the camera but stay upright
        d = Vector(face.location) - Vector(loc)
        o.rotation_euler = (math.radians(90), 0, math.atan2(d.y, d.x) + math.radians(90))
    return o


def _capsule(name, radius, length, mat, rx=1.0, ry=1.0):
    """Capsule hanging DOWN from its origin (origin = top joint)."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=radius)
    for v in bm.verts:
        v.co.x *= rx
        v.co.y *= ry
        if v.co.z < 0:
            v.co.z -= length
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -radius * 0.0))
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(mat)
    return o


def _joint(name, parent, loc):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.empty_display_size = 0.05
    e.parent = parent
    e.location = loc
    e.rotation_mode = "XYZ"
    return e


def _attach(obj, joint):
    obj.parent = joint


def scale_man(loc=(0, 0, 0), rot_z=0.0, name="Man"):
    """Small simplified man: red long-sleeve shirt, dark jeans, brown shoes, dark hair,
    no facial details. Returns dict of joints for posing (rotation_euler in radians)."""
    shirt = material("Shirt", SHIRT_RED, rough=0.7, spec=0.2)
    jeans = material("Jeans", JEANS, rough=0.8, spec=0.15)
    shoes = material("Shoes", SHOES, rough=0.5)
    skin = material("Skin", SKIN, rough=0.55, spec=0.3)
    hair = material("Hair", HAIR, rough=0.7)

    root = _joint(name, None, loc)
    root.rotation_euler.z = rot_z
    J = {"root": root}
    pelvis = _joint(name + "_pelvis", root, (0, 0, 0.98))
    J["pelvis"] = pelvis
    spine = _joint(name + "_spine", pelvis, (0, 0, 0.0))
    J["spine"] = spine
    # torso grows upward: capsule hanging from chest joint
    chest = _joint(name + "_chest", spine, (0, 0, 0.50))
    J["chest"] = chest
    _attach(_capsule(name + "_torso", 0.17, 0.30, shirt, rx=1.05, ry=0.68), chest)
    hips_m = _capsule(name + "_hipsmesh", 0.155, 0.02, jeans, rx=1.08, ry=0.75)
    _attach(hips_m, pelvis)
    hips_m.location = (0, 0, 0.05)
    neck = _joint(name + "_neck", chest, (0, 0, 0.13))
    J["neck"] = neck
    _attach(_capsule(name + "_neckmesh", 0.05, 0.06, skin), neck)
    head = _joint(name + "_head", neck, (0, 0, 0.03))
    J["head"] = head
    hd = _capsule(name + "_headmesh", 0.105, 0.04, skin, rx=0.92, ry=1.0)
    _attach(hd, head)
    hd.location = (0, 0, 0.17)
    hr = _capsule(name + "_hairmesh", 0.11, 0.0, hair, rx=0.95, ry=1.04)
    _attach(hr, head)
    hr.location = (0, 0.012, 0.205)
    hr.scale = (1, 1, 0.62)

    for side, sx in (("L", 1), ("R", -1)):
        sh = _joint(f"{name}_shoulder_{side}", chest, (0.215 * sx, 0, 0.0))
        _attach(_capsule(f"{name}_uarm_{side}", 0.058, 0.26, shirt), sh)
        el = _joint(f"{name}_elbow_{side}", sh, (0, 0, -0.29))
        _attach(_capsule(f"{name}_farm_{side}", 0.05, 0.22, shirt), el)
        wr = _joint(f"{name}_wrist_{side}", el, (0, 0, -0.26))
        _attach(_capsule(f"{name}_hand_{side}", 0.045, 0.05, skin, rx=0.8, ry=0.55), wr)
        hp = _joint(f"{name}_hip_{side}", pelvis, (0.09 * sx, 0, 0.0))
        _attach(_capsule(f"{name}_thigh_{side}", 0.075, 0.38, jeans), hp)
        kn = _joint(f"{name}_knee_{side}", hp, (0, 0, -0.45))
        _attach(_capsule(f"{name}_shin_{side}", 0.062, 0.40, jeans), kn)
        an = _joint(f"{name}_ankle_{side}", kn, (0, 0, -0.47))
        ft = _capsule(f"{name}_foot_{side}", 0.05, 0.0, shoes, rx=1.0, ry=2.1)
        _attach(ft, an)
        ft.location = (0, -0.05, -0.02)
        ft.scale = (1, 1, 0.8)
        J.update({f"shoulder_{side}": sh, f"elbow_{side}": el, f"wrist_{side}": wr,
                  f"hip_{side}": hp, f"knee_{side}": kn, f"ankle_{side}": an})
    # relaxed default: arms slightly away from body
    J["shoulder_L"].rotation_euler.y = math.radians(-8)
    J["shoulder_R"].rotation_euler.y = math.radians(8)
    return J


def pose(J, **angles_deg):
    """pose(J, shoulder_L=(x,y,z), knee_R=(x,0,0), ...) in degrees.
    Body faces -Y. +X rotation on shoulder swings the arm forward (toward camera at -Y)."""
    for k, v in angles_deg.items():
        J[k].rotation_euler = tuple(math.radians(a) for a in v)


def key_pose(J, frame, **angles_deg):
    pose(J, **angles_deg)
    for k in angles_deg:
        J[k].keyframe_insert("rotation_euler", frame=frame)


# ---- render --------------------------------------------------------------
def render_still(path):
    sc = bpy.context.scene
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.filepath = path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    finish(path, sc.get("bg", "white"))


def finish(path, bg="white", vignette=0.55):
    """Composite a transparent render over the seamless background + vignette
    (the soft grey corners of the reference)."""
    import numpy as np
    from PIL import Image
    im = np.asarray(Image.open(path).convert("RGBA")).astype(np.float32) / 255
    h, w = im.shape[:2]
    base = np.ones((h, w, 3), np.float32) * (1.0 if bg == "white" else 0.0)
    a = im[..., 3:4]
    rgb = im[..., :3] * a + base * (1 - a)  # Blender saves straight alpha
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / np.sqrt(2)
    v = 1 - vignette * np.clip((r - 0.35) / 0.65, 0, 1) ** 1.6
    rgb = rgb * v[..., None]
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(path)


def render_anim(path_prefix, start, end):
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = start, end
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.filepath = path_prefix
    os.makedirs(os.path.dirname(path_prefix), exist_ok=True)
    bpy.ops.render.render(animation=True)


def save_blend(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=path)


def tag(text, loc, face, size=0.35, plate=(0.08, 0.08, 0.09), ink=(1, 1, 1), tilt=-4):
    """Channel-style price tag: rounded colour plate with bold white text,
    slightly tilted, with a small hole like a shop price tag."""
    t = label(text, (0, 0, 0), size=size, color=ink, font=FONT_BOLD, depth=0.004)
    t.data.materials[0] = material(f"TagInk_{ink}", ink, rough=0.5, emission=0.3)
    bpy.context.view_layer.update()
    w = len(text) * size * 0.62 + size * 0.9
    h = size * 1.45
    bpy.ops.mesh.primitive_cube_add(size=1)
    p = bpy.context.object
    p.name = "TagPlate_" + text
    p.scale = (w, size * 0.12, h)
    bpy.ops.object.transform_apply(scale=True)
    bev = p.modifiers.new("bev", "BEVEL")
    bev.width = h * 0.3
    bev.segments = 6
    p.data.materials.append(material(f"Tag_{plate}", plate, rough=0.35, spec=0.4))
    bpy.ops.object.shade_smooth()
    # hole
    bpy.ops.mesh.primitive_cylinder_add(radius=size * 0.1, depth=size * 0.2,
                                        location=(-w / 2 + size * 0.32, 0, 0),
                                        rotation=(math.radians(90), 0, 0))
    hole = bpy.context.object
    hole.data.materials.append(material("TagHole", (1, 1, 1)))
    hole.parent = p
    t.parent = p
    t.location = (size * 0.12, -size * 0.07, 0)
    t.rotation_euler = (math.radians(90), 0, 0)
    p.location = loc
    d = Vector(face.location) - Vector(loc)
    p.rotation_euler = (0, math.radians(tilt), math.atan2(d.y, d.x) + math.radians(90))
    return p
