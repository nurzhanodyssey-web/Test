"""Segment 5 — Lost in Translation (NASA Mars Climate Orbiter, 1999), shots 47–57."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import hero
import lib
import props as P
from seg01 import _base
from seg03 import _grid

UNIT_RED = (0.80, 0.04, 0.10)
UNIT_BLUE = (0.10, 0.30, 0.75)


def _space():
    _base("black")
    for o in [o for o in bpy.data.objects if o.name.startswith("Floor")]:
        o.hide_render = True
    P.starfield()
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.5
    s.rotation_euler = (math.radians(55), 0, math.radians(-25))
    lib.key_light(energy=700, loc=(-3, -6, 4), size=6)


def shot_47(dur):
    """Grid floor gives way to the stars: Max floats in space."""
    _space()
    J = hero.create(loc=(0, 0, -0.9), rot_z=math.radians(15))
    hero.expression(J, "shock")
    hero.pose(J, shoulder_L=(0, -70, 0), shoulder_R=(0, 70, 0), hip_L=(-15, 0, 0), knee_L=(30, 0, 0))
    lib.camera((0.5, -5.5, 0.4), (0, 0, 0.2), lens=45)
    return "still"


def shot_48(dur):
    """The $327 million probe, a green value block beside it."""
    _space()
    P.probe((-0.6, 0, 1.2), s=1.0, rot=(10, 0, 20))
    lib.block("V327", 0.7, 0.7, 0.7, loc=(1.8, 0.5, 0.3), color=lib.GREEN).rotation_euler = (0.3, 0.2, 0.4)
    cam = lib.camera((0.6, -7.0, 1.5), (0.6, 0, 1.2), lens=40)
    lib.tag("$327M", (1.8, 0.3, 1.75), cam, size=0.28, plate=(0.15, 0.62, 0.22))
    return "still"


def _units(n_tag=False, neq=False):
    _space()
    root, thr = P.probe((-1.2, 0, 1.0), s=1.0, rot=(10, 0, 20))
    cam = lib.camera((0.5, -8.2, 1.0), (0.5, 0, 0.75), lens=38)
    num = lib.tag("4.45", (0.9, -0.4, 0.4), cam, size=0.3, plate=(0.2, 0.2, 0.22))
    a = lib.tag("lbf·s", (2.2, -0.4, 1.3), cam, size=0.3, plate=UNIT_RED)
    b = None
    if n_tag:
        b = lib.tag("N·s", (2.2, -0.4, -0.45), cam, size=0.3, plate=UNIT_BLUE)
    if neq:
        t = lib.label("≠", (2.2, -0.4, 0.42), size=0.6, color=(1, 1, 1), face=cam)
        t.data.materials[0] = lib.material("Neq", (1, 1, 1), emission=2)
    return cam, a, b


def shot_49(dur):
    _units()
    return "still"


def shot_50(dur):
    """'The imperial unit': a little flag reading lb."""
    _space()
    P.rbox("Pole", (0.04, 0.04, 2.0), (0, 0, 1.0), (0.85, 0.85, 0.88), 0.01)
    f = P.rbox("Flag", (1.1, 0.03, 0.7), (0.57, 0, 1.6), UNIT_RED, 0.02)
    t = lib.label("lb", (0.57, -0.04, 1.6), size=0.45, color=(1, 1, 1))
    t.rotation_euler = (math.radians(90), 0, 0)
    lib.camera((0.4, -4.2, 1.3), (0.4, 0, 1.3), lens=45)
    return "still"


def shot_51(dur):
    """'Expecting metric': N·s pops in beside lbf·s."""
    cam, a, b = _units(n_tag=True)
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    t = int(N * 0.35)
    b.scale = (0, 0, 0); b.keyframe_insert("scale", frame=t)
    b.scale = (1.2, 1.2, 1.2); b.keyframe_insert("scale", frame=t + 5)
    b.scale = (1, 1, 1); b.keyframe_insert("scale", frame=t + 9)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.6, -5.8, 0.9)
    cam.keyframe_insert("location", frame=N)
    return "anim"


def shot_52(dur):
    _units(n_tag=True, neq=True)
    return "still"


def _mars_scene(probe_loc, probe_rot, dotted=True, atm=False):
    _space()
    mars = P.planet((4.5, 6, -1.0), r=4.0)
    P.glow_shell((4.5, 6, -1.0), 4.35, color=(1.0, 0.35, 0.12), strength=3 if atm else 1.2, falloff=3)
    if dotted:
        mat = lib.material("Dot", (1, 1, 1), emission=3)
        for i in range(26):
            t = i / 25
            p = Vector((-5 + t * 7.6, -2 + t * 5.0, 3.2 - t * 2.4 + math.sin(t * 3.1) * 0.6))
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=p)
            bpy.context.object.data.materials.append(mat)
    root, thr = P.probe(probe_loc, s=0.45, rot=probe_rot)
    return root


def shot_53(dur):
    """Wrong angle: the probe drifts below the dotted path toward Mars."""
    _mars_scene((0.6, 0.2, 0.4), (20, 0, 50))
    lib.camera((-2.5, -9.5, 2.5), (1.0, 2, 0.6), lens=32)
    return "still"


def shot_54(dur):
    """Too low: inside the glowing atmosphere."""
    root = _mars_scene((1.8, 1.9, 1.95), (30, 0, 60), dotted=False, atm=True)
    P.glow_shell(tuple(root.location), 0.65, color=(1.0, 0.55, 0.15), strength=6, falloff=1.6)
    lib.camera((-1.0, -3.6, 2.6), (2.0, 2.2, 1.6), lens=40)
    return "still"


def shot_55(dur):
    """Disintegration: the probe breaks apart in a flash."""
    _mars_scene((0, 0, 0), (0, 0, 0), dotted=False, atm=True)
    for o in [o for o in bpy.data.objects if o.name.startswith(("Probe", "Panel", "Boom", "Dish", "Nozzle"))]:
        o.hide_render = True
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    c = Vector((1.8, 1.9, 1.95))
    random.seed(55)
    gold = lib.material("GoldF", (0.95, 0.72, 0.25), rough=0.3, spec=1.0)
    blue = lib.material("SolarF", (0.08, 0.15, 0.45), rough=0.2, spec=0.9)
    t0 = int(N * 0.15)
    for i in range(70):
        sz = random.uniform(0.04, 0.16)
        f = P.rbox("Frag", (sz, sz * random.uniform(0.2, 1), sz), tuple(c), (0.9, 0.7, 0.25), 0.005)
        f.data.materials[0] = gold if i % 3 else blue
        d = Vector((random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(-1, 1))).normalized()
        f.location = c + d * 0.15
        f.keyframe_insert("location", frame=t0)
        f.keyframe_insert("rotation_euler", frame=t0)
        f.location = c + d * random.uniform(1.0, 3.0)
        f.rotation_euler = (random.uniform(-6, 6), random.uniform(-6, 6), random.uniform(-6, 6))
        f.keyframe_insert("location", frame=N)
        f.keyframe_insert("rotation_euler", frame=N)
    flash = P.glow_shell(tuple(c), 0.3, color=(1.0, 0.85, 0.5), strength=20, falloff=0.8)
    flash.scale = (0.1, 0.1, 0.1); flash.keyframe_insert("scale", frame=t0 - 1)
    flash.scale = (3, 3, 3); flash.keyframe_insert("scale", frame=t0 + 4)
    flash.scale = (0.01, 0.01, 0.01); flash.keyframe_insert("scale", frame=t0 + 14)
    bpy.ops.object.light_add(type="POINT", location=c)
    L = bpy.context.object
    L.data.color = (1, 0.7, 0.4)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=t0 - 1)
    L.data.energy = 3000; L.data.keyframe_insert("energy", frame=t0 + 2)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=t0 + 16)
    lib.camera((-1.0, -3.6, 2.6), (2.0, 2.2, 1.6), lens=40)
    return "anim"


def shot_56(dur):
    """$327 million, nine months of travel: the green block lies in pieces."""
    _grid()
    random.seed(56)
    for i in range(48):
        s = random.uniform(0.12, 0.25)
        b = lib.block("Piece", s, s, s, loc=(random.gauss(0, 0.7), random.gauss(0, 0.5), 0), color=lib.GREEN,
                      bevel=0.02)
        b.rotation_euler = (0, 0, random.uniform(0, 3))
    J = hero.create(loc=(-1.6, 0.2, 0), rot_z=math.radians(-35))
    hero.expression(J, "sad")
    hero.pose(J, head=(18, 0, 0))
    cam = lib.camera((0.3, -6.0, 2.4), (0, 0, 0.6), lens=40)
    lib.tag("$327M", (0.4, 0, 1.2), cam, size=0.3, plate=(0.15, 0.62, 0.22))
    lib.tag("9 MONTHS", (1.9, 0.3, 0.9), cam, size=0.18)
    return "still"


def shot_57(dur):
    _base("black")
    cam = lib.camera((0, -6.2, 1.3), (0, 0, 1.3), lens=45)
    lib.tag("lbf·s", (-1.15, 0, 1.3), cam, size=0.4, plate=UNIT_RED, tilt=0)
    lib.tag("N·s", (1.25, 0, 1.3), cam, size=0.4, plate=UNIT_BLUE, tilt=0)
    t = lib.label("≠", (0.05, 0, 1.3), size=0.8, color=(1, 1, 1), face=cam)
    t.data.materials[0] = lib.material("Neq", (1, 1, 1), emission=2)
    lib.spotlight_on((0, 0, 1.3), energy=700, height=5, cone=40)
    return "still"


SHOTS = {47: shot_47, 48: shot_48, 49: shot_49, 50: shot_50, 51: shot_51, 52: shot_52, 53: shot_53,
         54: shot_54, 55: shot_55, 56: shot_56, 57: shot_57}
