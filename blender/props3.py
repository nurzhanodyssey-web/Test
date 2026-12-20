"""Detail and motion kit for the Vasa (seg08) and Deepwater Horizon (seg10) rework:
sky gradient, clouds, gulls, animated water, bobbing, waving flags, camera drift,
ship rigging/ornaments/flags, the 1628 Stockholm skyline, harbour clutter,
a royal backdrop, and an outdoor rig deck set with containers, pipes and railings."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import lib
from props import rbox
from props2 import _cyl, _empty, _sphere


# ------------------------------------------------------------------ motion helpers
def nframes(dur):
    return max(2, round(dur * bpy.context.scene.render.fps))


def sine_keys(obj, path, index, base, amp, period_f, N, phase=0.0, step=4):
    """keyframe obj.path[index] = base + amp*sin(...) every `step` frames (smooth, loops naturally)"""
    for f in list(range(1, N + 1, step)) + [N]:
        v = base + amp * math.sin(2 * math.pi * (f / period_f) + phase)
        getattr(obj, path)[index] = v
        obj.keyframe_insert(path, index=index, frame=f)


def bob(obj, N, rot=2.0, z=0.05, period=2.6, phase=0.0):
    fps = bpy.context.scene.render.fps
    sine_keys(obj, "rotation_euler", 0, obj.rotation_euler[0], math.radians(rot), period * fps, N, phase)
    sine_keys(obj, "rotation_euler", 1, obj.rotation_euler[1], math.radians(rot * 0.6), period * fps * 1.3, N, phase + 1)
    sine_keys(obj, "location", 2, obj.location[2], z, period * fps * 0.9, N, phase + 2)


def drift(cam, N, d=(0.6, 0.0, 0.0), ease=True):
    """slow camera move by d over the shot (keeps any look-at rotation)"""
    a = cam.location.copy()
    cam.keyframe_insert("location", frame=1)
    cam.location = a + Vector(d)
    cam.keyframe_insert("location", frame=N)
    if cam.animation_data and cam.animation_data.action and not ease:
        pass


def push(cam, N, amount=0.12):
    """dolly forward along the view direction by `amount` of the distance to origin of view"""
    fwd = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))
    dist = 10.0
    drift(cam, N, tuple(fwd * dist * amount))


def flicker(obj, N, period_f=10, lo=0.5, hi=8.0):
    """blink an emissive object (warning lamps) via its material emission strength"""
    m = obj.data.materials[0]
    b = m.node_tree.nodes["Principled BSDF"]
    inp = b.inputs["Emission Strength"]
    for f in range(1, N + 1, max(1, period_f // 2)):
        inp.default_value = hi if (f // max(1, period_f // 2)) % 2 == 0 else lo
        inp.keyframe_insert("default_value", frame=f)
    if m.node_tree.animation_data and m.node_tree.animation_data.action:
        for fc in _fcurves(m.node_tree):
            for k in fc.keyframe_points:
                k.interpolation = "CONSTANT"


def _fcurves(idb):
    ad = idb.animation_data
    if not ad or not ad.action:
        return []
    act = ad.action
    if hasattr(act, "fcurves") and len(act.fcurves):
        return list(act.fcurves)
    out = []
    for layer in getattr(act, "layers", []):
        for strip in layer.strips:
            for bag in strip.channelbags:
                out.extend(bag.fcurves)
    return out


# ------------------------------------------------------------------ sky, clouds, birds, water
def sky_gradient(top=(0.33, 0.55, 0.86), horizon=(0.82, 0.9, 0.97)):
    """camera sees a vertical gradient (screen space) instead of a flat colour"""
    nt = bpy.context.scene.world.node_tree
    bgs = [n for n in nt.nodes if n.type == "BACKGROUND"]
    cam_bg = bgs[1]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (*lib.srgb(horizon), 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (*lib.srgb(top), 1)
    nt.links.new(tc.outputs["Window"], sep.inputs[0])
    nt.links.new(sep.outputs["Y"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], cam_bg.inputs[0])


def clouds(n=7, seed=1, y=(55, 90), x=(-60, 60), z=(10, 22), N=None, wind=3.0, tint=(1, 1, 1), dark=False):
    """puffy cartoon clouds: clusters of soft spheres; drift sideways over the shot"""
    random.seed(seed)
    col = (0.45, 0.47, 0.52) if dark else tint
    mat = lib.material(f"Cloud{col}", col, rough=1.0, emission=0.0 if dark else 0.35)
    out = []
    for i in range(n):
        root = _empty(f"Cloud{i}", (random.uniform(*x), random.uniform(*y), random.uniform(*z)))
        k = random.uniform(2.5, 5.0)
        for j in range(random.randint(4, 7)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                                 radius=k * random.uniform(0.5, 0.9),
                                                 location=(random.uniform(-1.6, 1.6) * k, random.uniform(-0.4, 0.4) * k,
                                                           random.uniform(-0.15, 0.35) * k))
            o = bpy.context.object
            o.scale.z = 0.62
            o.data.materials.append(mat)
            bpy.ops.object.shade_smooth()
            o.parent = root
        if N:
            root.keyframe_insert("location", frame=1)
            root.location.x += wind
            root.keyframe_insert("location", frame=N)
        out.append(root)
    return out


def gulls(n, N, seed=3, area=((-12, 12), (6, 20), (5, 9)), speed=4.0):
    """small white V birds crossing the sky, wings flapping"""
    random.seed(seed)
    mat = lib.material("Gull", (0.97, 0.97, 0.97), rough=0.6, emission=0.3)
    out = []
    for i in range(n):
        g = _empty(f"Gull{i}", (random.uniform(*area[0]), random.uniform(*area[1]), random.uniform(*area[2])))
        wings = []
        for sx in (-1, 1):
            w = rbox("Wing", (0.5, 0.12, 0.03), (sx * 0.24, 0, 0), (0.97, 0.97, 0.97), 0.01, parent=g)
            w.data.materials[0] = mat
            wings.append((w, sx))
        d = 1 if random.random() < 0.5 else -1
        g.rotation_euler.z = 0 if d > 0 else math.pi
        g.keyframe_insert("location", frame=1)
        g.location.x += d * speed * random.uniform(0.7, 1.3)
        g.location.z += random.uniform(-0.5, 0.5)
        g.keyframe_insert("location", frame=N)
        ph = random.uniform(0, 6)
        for w, sx in wings:
            w.rotation_euler.y = 0
            sine_keys(w, "rotation_euler", 1, 0.0, math.radians(28) * sx, 9, N, ph, step=2)
        out.append(g)
    return out


def animate_water(water, N, speed=(0.6, 0.25), strength=0.35, scale=2.2):
    """moving ripples: two noise layers, offset over time, stronger bump"""
    m = water.data.materials[0]
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    add = nt.nodes.new("ShaderNodeMath")
    add.operation = "ADD"
    for k, (sc, sp, det) in enumerate(((scale, 1.0, 3), (scale * 3.5, 1.7, 2))):
        mp = nt.nodes.new("ShaderNodeMapping")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = sc
        nz.inputs["Detail"].default_value = det
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
        nt.links.new(nz.outputs["Fac"], add.inputs[k])
        loc = mp.inputs["Location"]
        loc.default_value = (0, 0, 0)
        loc.keyframe_insert("default_value", frame=1)
        loc.default_value = (speed[0] * sp * N / 24, speed[1] * sp * N / 24, 0.15 * N / 24)
        loc.keyframe_insert("default_value", frame=N)
    for fc in _fcurves(nt):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    nt.links.new(add.outputs[0], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])


def wave_flag(pivot, N, amp=18, period_f=14, phase=0.0):
    sine_keys(pivot, "rotation_euler", 2, pivot.rotation_euler[2], math.radians(amp), period_f, N, phase, step=2)


# ------------------------------------------------------------------ Vasa details
BLUE = (0.1, 0.25, 0.65)
YEL = (0.98, 0.8, 0.1)
GOLD = (0.9, 0.7, 0.25)
RED = (0.62, 0.1, 0.08)
ROPE = (0.18, 0.14, 0.1)


def _line(p, q, r, mat, parent):
    p, q = Vector(p), Vector(q)
    d = q - p
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r, depth=d.length)
    o = bpy.context.object
    o.data.materials.append(mat)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
    o.location = (p + q) / 2
    o.parent = parent
    return o


def swedish_flag(parent, loc, w=0.7, h=0.42, name="SweFlag", rot_z=0.0):
    """blue flag with yellow Nordic cross on a pivot (rotate the pivot to wave). Returns pivot."""
    pv = _empty(name, loc)
    pv.parent = parent
    pv.rotation_euler.z = rot_z
    rbox(name + "B", (0.02, w, h), (0, w / 2, 0), BLUE, 0.0, parent=pv, rough=0.9)
    rbox(name + "Y1", (0.03, w, h * 0.2), (0, w / 2, 0), YEL, 0.0, parent=pv, rough=0.9)
    rbox(name + "Y2", (0.03, h * 0.2, h), (0, w * 0.36, 0), YEL, 0.0, parent=pv, rough=0.9)
    return pv


def pennant(parent, loc, L=1.2, name="Pennant"):
    pv = _empty(name, loc)
    pv.parent = parent
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.09, depth=L, location=(0, L / 2, 0),
                                    rotation=(math.radians(-90), 0, 0))
    o = bpy.context.object
    o.scale.x = 0.2
    o.data.materials.append(lib.material("PennantRed", (0.85, 0.12, 0.1), rough=0.8))
    o.parent = pv
    return pv


def ship_details(root, decks=4, cannons=True):
    """dress P.ship(root): bowsprit, lion figurehead, gilded red stern with windows and lanterns,
    rails, yards, shrouds, crow's nests, red gunport lids, Swedish ensign and pennants.
    Returns list of flag pivots (to wave)."""
    L, W = 6.0, 1.5
    rope = lib.material("Rope", ROPE, rough=0.9)
    gold = lib.material("GildGold", GOLD, rough=0.3, spec=0.8)
    flags = []
    # bowsprit + stays
    _line((2.85, 0, 0.35), (4.6, 0, 1.25), 0.055, lib.material("Spar", (0.3, 0.18, 0.08), rough=0.7), root)
    # lion figurehead (gold)
    lion = _empty("Lion", (3.12, 0, 0.18))
    lion.parent = root
    _sphere("LionHead", 0.17, (0.08, 0, 0.12), GOLD, parent=lion)
    _sphere("LionMane", 0.24, (0, 0, 0.1), (0.85, 0.6, 0.18), parent=lion)
    rbox("LionBody", (0.42, 0.16, 0.16), (-0.18, 0, -0.05), GOLD, 0.05, parent=lion, rot=(0, -25, 0))
    # stern: gilded red transom with windows, three lanterns, ensign
    top = 0.25 + decks * 0.55
    sx = -L / 2 + 0.9 - 0.77
    rbox("Transom", (0.06, W * 0.92, top + 0.35), (sx, 0, (top - 0.35) / 2), RED, 0.02, parent=root)
    for row in range(decks + 1):
        z = 0.0 + row * 0.55
        rbox("TransomGild", (0.07, W * 0.95, 0.05), (sx - 0.01, 0, z + 0.05), GOLD, 0.0, parent=root)
        for c in range(3):
            y = -0.45 + c * 0.45
            rbox("SternWin", (0.07, 0.22, 0.2), (sx - 0.02, y, z + 0.3), (0.95, 0.8, 0.4), 0.01, parent=root,
                 emission=1.2)
            rbox("SternWinF", (0.075, 0.27, 0.25), (sx - 0.015, y, z + 0.3), GOLD, 0.01, parent=root)
    _sphere("SternCrest", 0.24, (sx - 0.04, 0, top + 0.05), GOLD, parent=root)
    for y in (-0.6, 0.0, 0.6):
        _cyl("LanternPost", 0.03, 0.4, (sx + 0.05, y, top + 0.25), GOLD, parent=root)
        _cyl("Lantern", 0.09, 0.22, (sx + 0.05, y, top + 0.55), GOLD, parent=root)
        _sphere("LanternGlow", 0.06, (sx + 0.05, y, top + 0.55), (1.0, 0.85, 0.5), parent=root, emission=6)
    _cyl("EnsignStaff", 0.025, 1.4, (sx - 0.15, 0, top + 0.7), (0.3, 0.18, 0.08), parent=root)
    flags.append(swedish_flag(root, (sx - 0.15, 0, top + 1.2), 0.9, 0.55, "Ensign", rot_z=math.pi / 2 + 0.3))
    # rails along the waist
    for side in (-1, 1):
        rbox("Rail", (3.6, 0.04, 0.05), (0.6, side * W * 0.47, 0.32), (0.3, 0.18, 0.08), 0.01, parent=root)
        for k in range(10):
            rbox("RailPost", (0.04, 0.04, 0.3), (-1.1 + k * 0.38, side * W * 0.47, 0.17), (0.3, 0.18, 0.08), 0.0,
                 parent=root)
        rbox("Wale", (L * 0.82, 0.05, 0.07), (0.1, side * W * 0.5, -0.32), (0.12, 0.08, 0.05), 0.01, parent=root)
    # masts: yards, crow's nests, shrouds, pennants
    for i, (x, mh) in enumerate([(-1.4, 3.6), (0.4, 4.6), (2.0, 3.4)]):
        for (z, sw) in [(mh * 0.45, 1.25), (mh * 0.78, 0.9)]:
            for dz in (mh * 0.135, -mh * 0.135):
                _line((x + 0.1, -sw * 0.82, z + dz), (x + 0.1, sw * 0.82, z + dz), 0.035,
                      lib.material("Spar", (0.3, 0.18, 0.08), rough=0.7), root)
        _cyl("Top", 0.2, 0.1, (x, 0, mh * 0.62), (0.3, 0.18, 0.08), parent=root)
        for side in (-1, 1):
            for k in range(3):
                _line((x - 0.25 + k * 0.25, side * W * 0.48, 0.3), (x, side * 0.12, mh * 0.6), 0.012, rope, root)
                _line((x - 0.12 + k * 0.12, side * 0.2, mh * 0.64), (x, side * 0.05, mh * 0.9), 0.009, rope, root)
        flags.append(pennant(root, (x, 0, mh + 0.05), L=1.4 if i == 1 else 1.0, name=f"Pennant{i}"))
    # forestay / backstay
    _line((0.4, 0, 4.4), (4.4, 0, 1.2), 0.012, rope, root)
    _line((2.0, 0, 3.3), (4.55, 0, 1.25), 0.012, rope, root)
    _line((0.4, 0, 4.4), (-1.4, 0, 3.4), 0.012, rope, root)
    # red gunport lids, propped open above each port
    if cannons:
        rows = 2 + max(0, decks - 1)
        lid = lib.material("PortLid", (0.78, 0.12, 0.08), rough=0.6)
        for r in range(rows):
            for c in range(7):
                x = -1.9 + c * 0.6
                for side in (-1, 1):
                    o = rbox("Lid", (0.17, 0.02, 0.12), (x, side * (W / 2 + 0.04), -0.45 + r * 0.32 + 0.12),
                             (0.78, 0.12, 0.08), 0.0, parent=root, rot=(side * 35, 0, 0))
                    o.data.materials[0] = lid
    return flags


def stockholm_skyline(y0=46, seed=28, x=(-55, 55)):
    """the 1628 town across the water: gabled houses in ochre/rust/cream, church spires,
    trees and low hills, plus a stone quay"""
    random.seed(seed)
    cols = [(0.85, 0.62, 0.32), (0.72, 0.32, 0.2), (0.93, 0.86, 0.7), (0.8, 0.5, 0.35), (0.62, 0.55, 0.45),
            (0.9, 0.75, 0.5)]
    roof_cols = [(0.45, 0.18, 0.12), (0.3, 0.3, 0.32), (0.55, 0.25, 0.15)]
    rbox("Quay", (abs(x[1] - x[0]) + 20, 6, 1.0), (0, y0 - 2, 0.3), (0.55, 0.53, 0.5), 0.05, rough=0.9)
    rbox("Hill", (200, 30, 4), (0, y0 + 26, -0.5), (0.32, 0.42, 0.3), 1.5, rough=1.0)
    xx = x[0]
    while xx < x[1]:
        w = random.uniform(1.4, 2.8)
        h = random.uniform(2.2, 5.0)
        d = random.uniform(2, 3.5)
        yy = y0 + random.uniform(0, 4)
        c = random.choice(cols)
        rbox("House", (w, d, h), (xx + w / 2, yy, 0.8 + h / 2), c, 0.03, rough=0.85)
        rbox("Roof", (w * 0.73, d * 1.02, w * 0.73), (xx + w / 2, yy, 0.8 + h), random.choice(roof_cols), 0.02,
             rough=0.8, rot=(0, 45, 0))
        for k in range(int(h // 1.1)):
            for j in range(max(1, int(w // 0.8))):
                rbox("Win", (0.22, 0.05, 0.3), (xx + 0.4 + j * 0.7, yy - d / 2 - 0.01, 1.5 + k * 1.05),
                     (0.2, 0.22, 0.28), 0.0)
        xx += w + random.uniform(0.0, 0.5)
    # church spires (copper green) and a castle block
    for sx_, sh in ((-18, 14), (7, 17), (29, 12)):
        rbox("Church", (4, 6, 6), (sx_, y0 + 6, 3.8), (0.9, 0.82, 0.68), 0.05, rough=0.9)
        rbox("Tower", (2, 2, sh * 0.55), (sx_, y0 + 4, 0.8 + sh * 0.275), (0.85, 0.75, 0.6), 0.03)
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=1.3, depth=sh * 0.5, location=(sx_, y0 + 4, 0.8 + sh * 0.55 + sh * 0.25))
        sp = bpy.context.object
        sp.data.materials.append(lib.material("Copper", (0.35, 0.62, 0.52), rough=0.6))
    rbox("Castle", (14, 8, 7), (-36, y0 + 7, 4.3), (0.82, 0.74, 0.6), 0.05, rough=0.9)
    for k in range(4):
        _cyl("CastleTower", 1.3, 10, (-42 + k * 4, y0 + 3, 5.8), (0.8, 0.72, 0.58))
    # trees
    for i in range(30):
        tx = random.uniform(*x)
        _sphere("Tree", random.uniform(1.0, 1.8), (tx, y0 + random.uniform(8, 14), random.uniform(2, 3.5)),
                (0.25, 0.42, 0.22))


def rowboats(n, N, seed=5, area=((-10, 12), (8, 30))):
    random.seed(seed)
    out = []
    for i in range(n):
        b = _empty(f"Boat{i}", (random.uniform(*area[0]), random.uniform(*area[1]), 0.12))
        b.rotation_euler.z = random.uniform(-0.6, 0.6)
        rbox("BoatHull", (1.5, 0.55, 0.3), (0, 0, 0), (0.45, 0.28, 0.14), 0.12, parent=b)
        rbox("BoatIn", (1.3, 0.42, 0.05), (0, 0, 0.14), (0.3, 0.18, 0.08), 0.02, parent=b)
        if random.random() < 0.6:
            _sphere("Rower", 0.13, (0, 0, 0.42), (0.85, 0.65, 0.5), parent=b)
            rbox("RowerBody", (0.22, 0.26, 0.3), (0, 0, 0.25), random.choice([(0.6, 0.15, 0.1), (0.2, 0.3, 0.55)]), 0.05,
                 parent=b)
        bob(b, N, rot=4, z=0.04, period=random.uniform(1.8, 2.8), phase=random.uniform(0, 6))
        out.append(b)
    return out


def dock_clutter(y=-3.5, seed=9):
    """posts along the dock edge, barrels, crates, a coil of rope"""
    random.seed(seed)
    wood = (0.42, 0.28, 0.15)
    for k in range(8):
        _cyl("Post", 0.13, 1.4, (-6.5 + k * 1.85, y + 2.45, 0.2), (0.3, 0.2, 0.1))
    for i in range(5):
        _cyl("Barrel", 0.26, 0.6, (random.uniform(-6, 6), y + random.uniform(-2, -0.6), 0.6), (0.5, 0.32, 0.16))
    for i in range(4):
        s = random.uniform(0.4, 0.7)
        rbox("Crate", (s, s, s), (random.uniform(-6, 6), y + random.uniform(-2, -0.8), 0.3 + s / 2), wood, 0.02,
             rot=(0, 0, random.uniform(-20, 20)))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.3, minor_radius=0.06, location=(3.2, y + 1.6, 0.36))
    bpy.context.object.data.materials.append(lib.material("Rope", ROPE, rough=0.9))


def royal_backdrop():
    """dark throne-room wall: red drapes, two Swedish banners, gold trim, a window glow"""
    rbox("Wall", (14, 0.3, 8), (0, 3.0, 4), (0.24, 0.06, 0.06), 0.0, rough=0.9)
    for xx in (-3.6, -2.4, 2.4, 3.6):
        rbox("Drape", (0.9, 0.2, 6.5), (xx, 2.7, 3.3), (0.55, 0.07, 0.08), 0.2, rough=0.95)
    rbox("Trim", (14, 0.25, 0.25), (0, 2.75, 6.6), GOLD, 0.03)
    for xx in (-1.3, 1.3):
        b = rbox("Banner", (0.9, 0.05, 2.2), (xx, 2.7, 3.6), BLUE, 0.0, rough=0.9)
        rbox("BannerY1", (0.9, 0.06, 0.32), (xx, 2.68, 3.9), YEL, 0.0)
        rbox("BannerY2", (0.2, 0.06, 2.2), (xx - 0.12, 2.68, 3.6), YEL, 0.0)
        rbox("BannerRod", (1.1, 0.1, 0.08), (xx, 2.65, 4.75), GOLD, 0.02)
    rbox("Floor", (14, 8, 0.1), (0, 0, -0.05), (0.2, 0.12, 0.07), 0.0, rough=0.6)
    rbox("Carpet", (2.2, 7, 0.02), (0, -0.5, 0.01), (0.6, 0.08, 0.1), 0.0, rough=0.95)


# ------------------------------------------------------------------ rig deck set (outdoors)
def rig_deck_set(seed=11):
    """deck plate with yellow railings, containers, pipe rack, lifeboat, derrick lattice and crane behind;
    open ocean beyond (call after an ocean/sky setup)"""
    random.seed(seed)
    steel = (0.55, 0.57, 0.6)
    rbox("RigDeck", (16, 9, 0.3), (0, 2.0, -0.15), (0.5, 0.52, 0.55), 0.02, rough=0.6)
    for k in range(14):
        rbox("Stripe", (0.4, 0.02, 0.02), (-6.5 + k, -1.49, 0.0), (0.95, 0.75, 0.1), 0.0)
    # railings at the back edge (ocean behind)
    yb = 6.4
    for k in range(17):
        _cyl("RailPost", 0.04, 1.1, (-8 + k, yb, 0.55), (0.95, 0.72, 0.12))
    for z in (0.55, 1.1):
        rbox("RailBar", (16, 0.06, 0.06), (0, yb, z), (0.95, 0.72, 0.12), 0.01)
    # containers
    ccols = [(0.15, 0.35, 0.65), (0.75, 0.2, 0.12), (0.2, 0.5, 0.3), (0.85, 0.55, 0.12)]
    for i, (x, y, z) in enumerate(((-6.0, 3.6, 0.65), (-6.0, 3.6, 1.95), (-3.6, 4.4, 0.65), (5.6, 4.0, 0.65))):
        rbox("Container", (2.4, 1.2, 1.3), (x, y, z), ccols[i % 4], 0.03, rough=0.7)
        for k in range(8):
            rbox("Rib", (0.05, 1.22, 1.2), (x - 1.05 + k * 0.3, y, z), tuple(c * 0.8 for c in ccols[i % 4]), 0.0)
    # pipe rack
    for k in range(3):
        rbox("RackLeg", (0.12, 0.12, 1.2), (6.0 + k * 0.0, 2.4 + k * 1.0, 0.6), steel, 0.01)
    for j in range(6):
        _cyl("RackPipe", 0.11, 4.2, (5.2, 2.6 + (j % 3) * 0.3, 0.25 + (j // 3) * 0.24),
             (0.35, 0.36, 0.38) if j % 2 else (0.7, 0.3, 0.12), rot=(0, 90, 0))
    # lifeboat capsule
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.7, location=(-1.0, 5.6, 1.4))
    lb = bpy.context.object
    lb.scale = (2.2, 1.0, 0.9)
    lb.data.materials.append(lib.material("Lifeboat", (0.98, 0.45, 0.08), rough=0.4))
    bpy.ops.object.shade_smooth()
    rbox("Davit", (0.15, 0.15, 2.2), (-2.4, 6.0, 1.1), steel, 0.01)
    rbox("Davit", (0.15, 0.15, 2.2), (0.4, 6.0, 1.1), steel, 0.01)
    # derrick lattice behind (white), with a red crown
    mat = lib.material("Derrick", (0.92, 0.92, 0.94), rough=0.4)
    cx, cy, base, top, H = 2.0, 7.5, 1.6, 0.45, 14.0
    corners = [(1, 1), (1, -1), (-1, -1), (-1, 1)]

    def pt(a, b, t):
        w = base + (top - base) * t
        return (cx + a * w, cy + b * w, H * t)
    for a, b in corners:
        _line(pt(a, b, 0), pt(a, b, 1), 0.09, mat, None)
    for lv in range(9):
        t0, t1 = lv / 9, (lv + 1) / 9
        for i in range(4):
            a, b = corners[i], corners[(i + 1) % 4]
            _line(pt(*a, t1), pt(*b, t1), 0.05, mat, None)
            _line(pt(*a, t0), pt(*b, t1), 0.04, mat, None)
    rbox("Crown", (1.2, 1.2, 0.6), (cx, cy, H + 0.3), (0.85, 0.15, 0.12), 0.05)
    # crane boom
    rbox("CraneBase", (0.8, 0.8, 2.4), (-5.5, 7.5, 1.2), (0.95, 0.72, 0.12), 0.05)
    rbox("Boom", (7.0, 0.3, 0.3), (-8.0, 8.5, 4.2), (0.95, 0.72, 0.12), 0.04, rot=(0, -30, 20))
    # windsock pivot (animated by caller)
    _cyl("SockPole", 0.05, 3.0, (7.5, 5.8, 1.5), steel)
    pv = _empty("Sock", (7.5, 5.8, 2.95))
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.25, radius2=0.1, depth=1.2, location=(0.6, 0, 0),
                                    rotation=(0, math.radians(90), 0))
    s = bpy.context.object
    s.data.materials.append(lib.material("Sock", (0.98, 0.35, 0.1), rough=0.8))
    s.parent = pv
    return pv


def supply_ship(loc, s=1.0):
    root = _empty("Supply", loc)
    rbox("SHull", (6 * s, 1.6 * s, 0.9 * s), (0, 0, 0.2 * s), (0.75, 0.15, 0.1), 0.2 * s, parent=root)
    rbox("SBridge", (1.6 * s, 1.4 * s, 1.2 * s), (2.0 * s, 0, 1.2 * s), (0.95, 0.95, 0.95), 0.05 * s, parent=root)
    rbox("SDeck", (3.5 * s, 1.5 * s, 0.1 * s), (-1.0 * s, 0, 0.7 * s), (0.4, 0.42, 0.45), 0.02 * s, parent=root)
    return root
