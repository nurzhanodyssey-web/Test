"""Video 2 3D kit: render setup, lively big-head characters, camera rigs, sets and props.
Scenes live in v2/scenes/*.py as SCENES = {shot_id: build(N)}; v2/r3d.py renders them."""
import math
import os
import random
import sys

BL = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "blender")
sys.path.insert(0, BL)
import lib  # noqa: E402
import hero  # noqa: E402
import props as P  # noqa: E402
import props2 as P2  # noqa: E402
import props3 as P3  # noqa: E402

bpy = lib.bpy
from mathutils import Vector  # noqa: E402

rbox = P.rbox
GOLD = (1.0, 0.70, 0.18)
AMBER = (0.95, 0.50, 0.06)


# ------------------------------------------------------------------ setup
def setup(N, sky=(0.62, 0.78, 0.95), dome=0.6, sky_strength=1.0):
    """Cycles, fast settings; world colour is what the camera sees behind the set."""
    sc = lib.reset("white", samples=4)
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.denoising_quality = "BALANCED"
    sc.cycles.denoising_prefilter = "FAST"
    sc.render.use_persistent_data = True
    sc.frame_start, sc.frame_end = 1, N
    nt = sc.world.node_tree
    bgs = [n for n in nt.nodes if n.type == "BACKGROUND"]
    bgs[0].inputs[0].default_value = (*sky, 1)
    bgs[0].inputs[1].default_value = dome
    bgs[1].inputs[0].default_value = (*lib.srgb(sky), 1)
    bgs[0].inputs[0].default_value = (*lib.srgb(sky), 1)
    bgs[1].inputs[1].default_value = sky_strength
    sc["bg"] = "sky"
    return sc


def mat(name, color, **kw):
    return lib.material(name, color, **kw)


def light(kind="AREA", loc=(0, 0, 5), energy=500, size=3, color=(1, 1, 1), target=None):
    bpy.ops.object.light_add(type=kind, location=loc)
    lt = bpy.context.object
    lt.data.energy = energy
    lt.data.color = color
    if kind == "AREA":
        lt.data.size = size
    elif kind in ("POINT", "SPOT"):
        lt.data.shadow_soft_size = size
    if kind == "SUN":
        lt.data.angle = math.radians(size)
    if target is not None:
        lib.look_at(lt, target)
    return lt


def key(obj, path, frame, value, index=-1):
    v = getattr(obj, path)
    if index >= 0:
        v[index] = value
    else:
        setattr(obj, path, value)
    obj.keyframe_insert(path, frame=frame, index=index)


def keyseq(obj, path, seq):
    """seq = [(frame, value), ...]"""
    for f, v in seq:
        key(obj, path, f, v)


def scale_pop(obj, f0, f1=None, s=1.0, over=1.15):
    f1 = f1 or f0 + 6
    keyseq(obj, "scale", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (int((f0 + f1) / 2) + 1, (s * over,) * 3), (f1, (s,) * 3)])


def hide_until(obj, f, show=True):
    for o in [obj] + list(obj.children_recursive):
        o.hide_render = show
        o.keyframe_insert("hide_render", frame=1)
        o.hide_render = not show
        o.keyframe_insert("hide_render", frame=f)
        if o.animation_data and o.animation_data.action:
            for fc in hero._fcurves(o):
                for k in fc.keyframe_points:
                    k.interpolation = "CONSTANT"


# ------------------------------------------------------------------ camera
def camera(loc, target, lens=35, N=None, to=None, to_target=None, ease="BEZIER"):
    """Camera that tracks an empty; optional move to `to` / `to_target` over the shot."""
    bpy.ops.object.empty_add(location=target)
    tg = bpy.context.object
    tg.name = "CamTarget"
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.object
    cam.data.lens = lens
    c = cam.constraints.new("TRACK_TO")
    c.target = tg
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    bpy.context.scene.camera = cam
    if N and to:
        keyseq(cam, "location", [(1, loc), (N, to)])
    if N and to_target:
        keyseq(tg, "location", [(1, target), (N, to_target)])
    cam["target"] = tg.name
    return cam, tg


def shake(cam, f0, f1, amp=0.04, seed=1):
    rnd = random.Random(seed)
    base = cam.location.copy() if not cam.animation_data else None
    for f in range(f0, f1 + 1, 2):
        d = amp * (1 - (f - f0) / max(1, f1 - f0))
        cam.delta_location = (rnd.uniform(-d, d), rnd.uniform(-d, d), rnd.uniform(-d, d))
        cam.keyframe_insert("delta_location", frame=f)
    cam.delta_location = (0, 0, 0)
    cam.keyframe_insert("delta_location", frame=f1 + 2)
    cam.keyframe_insert("delta_location", frame=max(1, f0 - 1))
    return base


# ------------------------------------------------------------------ characters
LOOKS = {
    "howells": dict(outfit="hoodie", glasses=False),
    "dealer": dict(outfit="casual", glasses=False, top=(0.35, 0.45, 0.25), hair=(0.45, 0.42, 0.40), beard=(0.45, 0.42, 0.4)),
    "cotten": dict(outfit="suit", glasses=False, hair=(0.25, 0.16, 0.08)),
    "stefan": dict(outfit="casual", glasses=True, top=(0.25, 0.25, 0.28), hair=(0.55, 0.38, 0.18)),
    "laszlo": dict(outfit="casual", glasses=True, top=(0.85, 0.30, 0.20), hair=(0.12, 0.08, 0.05)),
    "soldier": dict(outfit="casual", glasses=False, top=(0.33, 0.36, 0.30), pants=(0.28, 0.30, 0.25), hair=(0.2, 0.2, 0.2), cap=(0.3, 0.33, 0.27)),
    "worker": dict(outfit="shirt", glasses=False),
    "diver": dict(outfit="casual", glasses=False, top=(0.08, 0.08, 0.1), pants=(0.08, 0.08, 0.1), hair=(0.1, 0.1, 0.1), cap=(0.08, 0.08, 0.1)),
    "grandma": dict(outfit="casual", glasses=True, top=(0.75, 0.45, 0.6), pants=(0.4, 0.3, 0.4), hair=(0.88, 0.88, 0.9)),
    "tourist": dict(outfit="casual", glasses=False, top=(0.95, 0.55, 0.15)),
}
SKINS = [(0.86, 0.60, 0.46), (0.72, 0.48, 0.34), (0.55, 0.36, 0.24), (0.92, 0.72, 0.60), (0.40, 0.26, 0.17)]
TOPS = [(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.95, 0.66, 0.1), (0.25, 0.65, 0.35), (0.6, 0.3, 0.7), (0.95, 0.95, 0.95), (0.95, 0.45, 0.6)]


def _recolor(J, part, color):
    for o in J["root"].children_recursive:
        if o.type == "MESH" and part in o.name and o.data.materials:
            o.data.materials[0] = mat(f"{part}{color}", color, rough=0.75)


def person(look="howells", loc=(0, 0, 0), rot=0.0, name=None, head=1.22, skin=None, top=None, N=None, seed=0,
           blink=True, breathe=True):
    """Big-head caricature with idle life: breathing, blinking, small weight shifts."""
    L = dict(LOOKS.get(look, {}))
    if top:
        L["top"] = top
    name = name or look.capitalize()
    J = hero.create(loc=loc, rot_z=math.radians(rot), name=name, glasses=L.get("glasses", False),
                    outfit=L.get("outfit", "casual"), skin_tone=skin)
    J["head"].scale = (head,) * 3
    if "top" in L:
        for part in ("_torso", "_uarm_", "_farm_", "_collar_"):
            _recolor(J, part, L["top"])
        for part in ("_hem", "_cuff_"):
            _recolor(J, part, tuple(c * 0.8 for c in L["top"]))
    if "pants" in L:
        for part in ("_hips", "_thigh_", "_shin_"):
            _recolor(J, part, L["pants"])
    if "hair" in L:
        for part in ("_hair", "_tuft_"):
            _recolor(J, part, L["hair"])
    if "beard" in L:
        bm = mat("Beard", L["beard"], rough=0.8)
        b = hero._ellipsoid(name + "_beard", 0.12, bm, J["head"], (0, -0.06, 0.0), sx=1.0, sy=0.75, sz=0.5)
        J["beard"] = b
    if "cap" in L:
        cm = mat(f"Cap{L['cap']}", L["cap"], rough=0.7)
        hero._ellipsoid(name + "_cap", 0.2, cm, J["head"], (0, 0.0, 0.29), sx=1.0, sy=1.02, sz=0.55)
        hero._ellipsoid(name + "_visor", 0.12, cm, J["head"], (0, -0.17, 0.27), sx=1.0, sy=0.8, sz=0.12)
    if N:
        rnd = random.Random(seed)
        if breathe:
            for f in range(1, N + 1, 8):
                J["chest"].scale = (1, 1, 1 + 0.015 * math.sin(f / 9 + seed))
                J["chest"].keyframe_insert("scale", frame=f)
        if blink:
            f = rnd.randint(8, 30)
            while f < N - 4:
                for e in J["eyes"]:
                    keyseq(e, "scale", [(f, (1, 1, 1)), (f + 2, (1, 1, 0.08)), (f + 4, (1, 1, 1))])
                f += rnd.randint(40, 80)
    return J


def kp(J, f, **deg):
    hero.key_pose(J, f, **deg)


def expr(J, name, f=1):
    hero.expression(J, name, frame=f)


def walk(J, f0, f1, p0, p1, stride=8):
    """walk the root from p0 to p1 with swinging legs/arms and a bob"""
    r = J["root"]
    keyseq(r, "location", [(f0, p0), (f1, p1)])
    for f in range(f0, f1 + 1, stride):
        s = 1 if ((f - f0) // stride) % 2 == 0 else -1
        kp(J, f, hip_L=(25 * s, 0, 0), hip_R=(-25 * s, 0, 0), knee_L=(-20 if s < 0 else -5, 0, 0),
           knee_R=(-20 if s > 0 else -5, 0, 0), shoulder_L=(-20 * s, -8, 0), shoulder_R=(20 * s, 8, 0))
    kp(J, f1 + 1, hip_L=(0, 0, 0), hip_R=(0, 0, 0), knee_L=(0, 0, 0), knee_R=(0, 0, 0))


def crowd(n, center=(0, 0, 0), spread=(4, 2), N=None, seed=3, face=0.0, head=1.2):
    rnd = random.Random(seed)
    out = []
    cols = int(math.ceil(math.sqrt(n * spread[0] / spread[1])))
    for i in range(n):
        x = center[0] + (i % cols - cols / 2) * spread[0] / cols * 2 + rnd.uniform(-0.15, 0.15)
        y = center[1] + (i // cols) * 0.9 + rnd.uniform(-0.15, 0.15)
        J = person("tourist", loc=(x, y, center[2]), rot=face + rnd.uniform(-20, 20), name=f"C{seed}_{i}",
                   head=head, skin=rnd.choice(SKINS), top=rnd.choice(TOPS), N=N, seed=i, blink=False)
        out.append(J)
    return out


# ------------------------------------------------------------------ sets
def room(w=10, d=8, h=4.5, wall=(0.93, 0.86, 0.74), floor=(0.55, 0.38, 0.25), boards=True, side=True, y_back=3.2):
    rbox("Floor", (w, d, 0.1), (0, y_back - d / 2, -0.05), floor, bevel=0, rough=0.6)
    if boards:
        for i in range(int(w)):
            rbox(f"Board{i}", (0.02, d, 0.005), (-w / 2 + 0.5 + i, y_back - d / 2, 0.002), tuple(c * 0.8 for c in floor), bevel=0)
    rbox("BackWall", (w, 0.2, h), (0, y_back, h / 2), wall, bevel=0, rough=0.9)
    if side:
        rbox("SideWall", (0.2, d, h), (-w / 2 + 0.8, y_back - d / 2, h / 2), tuple(c * 0.95 for c in wall), bevel=0, rough=0.9)
    rbox("Skirting", (w, 0.06, 0.15), (0, y_back - 0.12, 0.075), (0.98, 0.98, 0.96), bevel=0.01)


def window(x, y, z=2.2, w=1.7, h=1.3, sky=(0.55, 0.75, 0.95), hill=(0.35, 0.6, 0.35), night=False):
    rbox("WinFrame", (w + 0.2, 0.12, h + 0.2), (x, y - 0.08, z), (0.98, 0.98, 0.97), bevel=0.02)
    rbox("WinSky", (w, 0.05, h), (x, y - 0.14, z), sky if not night else (0.05, 0.07, 0.18), bevel=0, emission=1.2 if not night else 0.6)
    if hill:
        rbox("WinHill", (w, 0.04, h * 0.27), (x, y - 0.16, z - h * 0.38), hill if not night else (0.03, 0.05, 0.08), bevel=0, emission=0.8 if not night else 0.3)
    rbox("WinBarV", (0.05, 0.1, h), (x, y - 0.17, z), (0.98, 0.98, 0.97), bevel=0)
    rbox("WinBarH", (w, 0.1, 0.05), (x, y - 0.17, z), (0.98, 0.98, 0.97), bevel=0)
    rbox("Sill", (w + 0.4, 0.3, 0.06), (x, y - 0.2, z - h / 2 - 0.05), (0.98, 0.98, 0.97), bevel=0.01)


def plant(loc, s=1.0):
    rbox("Pot", (0.22 * s, 0.22 * s, 0.22 * s), (loc[0], loc[1], loc[2] + 0.11 * s), (0.85, 0.45, 0.3), bevel=0.05)
    lm = mat("Leaf", (0.25, 0.6, 0.3), rough=0.7)
    for k in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25 * s, location=(loc[0] + 0.12 * s * math.cos(k * 1.3), loc[1] + 0.08 * s * math.sin(k), loc[2] + (0.45 + 0.12 * k) * s))
        bpy.context.object.data.materials.append(lm)
        bpy.ops.object.shade_smooth()


def books(x, y, z, n=6):
    cols = [(0.8, 0.2, 0.2), (0.2, 0.4, 0.8), (0.9, 0.7, 0.2), (0.2, 0.6, 0.4), (0.6, 0.3, 0.6), (0.9, 0.5, 0.2)]
    for i in range(n):
        c = cols[i % len(cols)]
        rbox(f"Book{i}", (0.09, 0.22, 0.3 + 0.04 * (i % 3)), (x + i * 0.11, y, z + 0.15 + 0.02 * (i % 3)), c, bevel=0.01)


def cyl(name, r, h, loc, color, rot=(0, 0, 0), verts=32, **kw):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat(name + str(color), color, **kw))
    bpy.ops.object.shade_smooth()
    return o


def sphere(name, r, loc, color, seg=24, **kw):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat(name + str(color), color, **kw))
    bpy.ops.object.shade_smooth()
    return o


def text(t, loc, size=0.3, color=(1, 1, 1), rot=(90, 0, 0), emission=0.4, font=None, align="CENTER", depth=0.02):
    o = lib.label(t, loc, size=size, color=color, font=font or lib.FONT_BOLD, align=align, depth=depth)
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    if emission:
        o.data.materials[0] = mat(f"Txt{color}{emission}", color, emission=emission)
    return o


def coin(loc, r=0.25, rot=(90, 0, 0), name="Coin", mark=True):
    """gold bitcoin-style coin: rim + face + embossed B with bars"""
    c = cyl(name, r, r * 0.16, loc, GOLD, rot=tuple(math.radians(a) for a in rot), verts=48, rough=0.25, spec=0.8, emission=0.15)
    if mark:
        rim = mat("CoinRim", (0.85, 0.55, 0.1), rough=0.3, spec=0.8)
        for sgn in (-1, 1):
            b = lib.label("B", (0, 0, 0), size=r * 1.15, color=(0.8, 0.5, 0.08), font=lib.FONT_BOLD, depth=0.01)
            b.data.materials[0] = rim
            b.parent = c
            b.location = (0, 0, sgn * r * 0.085)
            b.rotation_euler = (0, 0 if sgn > 0 else math.pi, 0)
            b.scale = (1, 1, 1)
            for dx in (-0.12, 0.12):
                bar = rbox("CoinBar", (r * 0.07, r * 1.2, r * 0.02), (dx * r, 0, sgn * r * 0.09), (0.8, 0.5, 0.08), bevel=0, parent=c)
                bar.data.materials[0] = rim
    return c


def drive(loc, rot=(0, 0, 0), s=1.0, color=(0.15, 0.16, 0.18), label=(1.0, 0.75, 0.1), name="Drive"):
    d = rbox(name, (0.14 * s, 0.2 * s, 0.035 * s), loc, color, bevel=0.01 * s, rot=rot)
    rbox(name + "Lbl", (0.1 * s, 0.12 * s, 0.005 * s), (0, 0, 0.018 * s), label, bevel=0, parent=d, emission=0.6)
    return d


def glow_disc(loc, r=0.3, color=GOLD, strength=15.0, name="Glow"):
    o = cyl(name, r, 0.01, loc, color, emission=strength)
    return o


def trash_pile(center, n=60, rad=3.0, h=1.2, seed=4, name="Trash"):
    rnd = random.Random(seed)
    mound = sphere(name + "Mound", 1.0, (center[0], center[1], center[2]), (0.36, 0.32, 0.26), seg=24, rough=1.0)
    mound.scale = (rad, rad, h)
    cols = [(0.12, 0.12, 0.13), (0.25, 0.3, 0.25), (0.45, 0.42, 0.38), (0.2, 0.3, 0.55), (0.6, 0.55, 0.45),
            (0.15, 0.35, 0.2), (0.7, 0.2, 0.15), (0.9, 0.9, 0.85)]
    out = []
    for i in range(n):
        a = rnd.uniform(0, math.tau)
        r = rad * math.sqrt(rnd.random())
        z = h * math.sqrt(max(0.0, 1 - (r / rad) ** 2)) * rnd.uniform(0.85, 1.0)
        x, y = center[0] + r * math.cos(a), center[1] + r * math.sin(a)
        if rnd.random() < 0.55:
            o = sphere(f"{name}Bag{i}", rnd.uniform(0.35, 0.7), (x, y, center[2] + z), rnd.choice(cols[:3]), seg=12, rough=0.35, spec=0.6)
            o.scale = (1, rnd.uniform(0.8, 1.1), rnd.uniform(0.6, 0.85))
        else:
            o = rbox(f"{name}Box{i}", (rnd.uniform(0.2, 0.6), rnd.uniform(0.2, 0.5), rnd.uniform(0.1, 0.4)), (x, y, center[2] + z),
                     rnd.choice(cols), bevel=0.02, rot=(rnd.uniform(-25, 25), rnd.uniform(-25, 25), rnd.uniform(0, 180)))
        out.append(o)
    return out


def ground(color=(0.4, 0.6, 0.35), size=200, z=0.0):
    return rbox("Ground", (size, size, 0.1), (0, 0, z - 0.05), color, bevel=0, rough=0.9)


def water_surface(size=200, color=(0.08, 0.32, 0.55), N=None, z=0.0):
    w = P.water(size=size, color=color)
    w.location.z = z
    if N:
        P3.animate_water(w, N)
    return w


def underwater_world(color=(0.02, 0.18, 0.28), density=0.05):
    """volumetric blue haze for underwater shots (world volume)"""
    nt = bpy.context.scene.world.node_tree
    vol = nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*color, 1)
    vol.inputs["Density"].default_value = density
    out = [n for n in nt.nodes if n.type == "OUTPUT_WORLD"][0]
    nt.links.new(vol.outputs[0], out.inputs["Volume"])


def particles(n, box, color=(1, 1, 1), r=0.02, N=None, rise=1.0, seed=2, emission=2.0, name="Part"):
    rnd = random.Random(seed)
    m = mat(name + str(color), color, emission=emission)
    out = []
    for i in range(n):
        p = (rnd.uniform(*box[0]), rnd.uniform(*box[1]), rnd.uniform(*box[2]))
        bpy.ops.mesh.primitive_ico_sphere_add(radius=r * rnd.uniform(0.6, 1.4), subdivisions=1, location=p)
        o = bpy.context.object
        o.data.materials.append(m)
        if N:
            keyseq(o, "location", [(1, p), (N, (p[0] + rnd.uniform(-0.2, 0.2), p[1], p[2] + rise * rnd.uniform(0.5, 1.5)))])
        out.append(o)
    return out


def linear(obj):
    if obj.animation_data and obj.animation_data.action:
        for fc in hero._fcurves(obj):
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


def spin(obj, N, turns=1.0, axis=2):
    keyseq(obj, "rotation_euler", [])
    r0 = obj.rotation_euler[axis]
    key(obj, "rotation_euler", 1, r0, index=axis)
    key(obj, "rotation_euler", N, r0 + turns * math.tau, index=axis)
    linear(obj)
