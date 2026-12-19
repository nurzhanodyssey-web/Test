"""Segment 12 — The Test That Broke a Country (Chernobyl, 1986), shots 141–152."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
from seg01 import _base

CONCRETE = (0.72, 0.72, 0.7)


def _plant(bg="white", samples=64):
    lib.reset(bg, samples=samples)
    lib.floor(bg)
    if bg == "white":
        lib.key_light(energy=700, loc=(-6, -8, 10), size=8)
        lib.key_light(energy=250, loc=(7, -5, 4), size=8)
        bpy.ops.object.light_add(type="SUN")
        s = bpy.context.object
        s.data.energy = 1.6
        s.rotation_euler = (math.radians(45), 0, math.radians(-30))
    P.rbox("Yard", (24, 16, 0.08), (0, 3, 0.04), (0.5, 0.5, 0.5), 0.0, rough=0.9)
    for i in range(14):
        P.rbox("Fence", (0.06, 0.06, 1.2), (-8 + i * 1.2, -4.5, 0.6), (0.35, 0.35, 0.36), 0.0)
    P.rbox("FenceTop", (16, 0.04, 0.04), (-0.2, -4.5, 1.15), (0.35, 0.35, 0.36), 0.0)


def _night():
    lib.key_light(energy=250, loc=(-6, -8, 10), size=8)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 0.25
    s.data.color = (0.6, 0.7, 1.0)
    s.rotation_euler = (math.radians(45), 0, math.radians(-30))


def shot_141(dur):
    """April 26th, 1986 — Chernobyl Nuclear Power Plant."""
    _plant()
    Q.reactor((0, 2, 0), s=1.0)
    Q.reactor((7.5, 3, 0), s=1.0, name="R3")
    cam = lib.camera((-3, -12, 3.2), (1.5, 2, 2.4), lens=33)
    lib.tag("APRIL 26, 1986", (-3.0, -1, 4.9), cam, size=0.34)
    lib.tag("CHERNOBYL", (-2.8, -1, 3.9), cam, size=0.34, plate=(0.80, 0.04, 0.10))
    return "still"


def _control_room(alarm=False):
    lib.reset("black")
    lib.floor("black")
    lib.key_light(energy=180, loc=(-3, -5, 5), size=5)
    lit = (0.95, 0.1, 0.08) if alarm else (0.3, 0.8, 0.5)
    panel = P.rbox("Panel", (6.0, 0.8, 1.6), (0, 1.2, 0.8), (0.55, 0.58, 0.55), 0.03)
    P.rbox("PanelTop", (6.0, 1.0, 0.1), (0, 0.9, 1.6), (0.45, 0.48, 0.46), 0.02, rot=(25, 0, 0))
    random.seed(1)
    for i in range(16):
        for j in range(4):
            on = random.random() < (0.9 if alarm else 0.5)
            c = lit if on else (0.15, 0.15, 0.15)
            P.rbox("Ind", (0.16, 0.02, 0.12), (-2.6 + i * 0.35, -0.41, -0.45 + j * 0.25), c, 0.0, parent=panel,
                   emission=4.0 if on else 0.0)
    P.rbox("Wall", (8, 0.3, 4), (0, 2.4, 2), (0.35, 0.38, 0.36), 0.0)
    for i in range(5):
        P.rbox("Mimic", (1.0, 0.02, 1.0), (-2.4 + i * 1.2, 2.24, 2.6), (0.85, 0.85, 0.8) if not alarm else lit,
               0.0, emission=0.3 if not alarm else 2.0)
    if alarm:
        bpy.ops.object.light_add(type="AREA", location=(0, -1, 3.5))
        a = bpy.context.object
        a.data.energy = 900
        a.data.color = (1, 0.15, 0.1)
        a.data.size = 4


def shot_142(dur):
    """Late-night safety test in the control room."""
    _control_room()
    A = hero.create(loc=(-1.0, -0.4, 0), rot_z=math.radians(55), name="Eng1", outfit="shirt", glasses=True)
    B = hero.create(loc=(1.0, -0.6, 0), rot_z=math.radians(-50), name="Eng2", outfit="shirt", glasses=False)
    hero.expression(A, "flat")
    hero.expression(B, "flat")
    hero.pose(A, shoulder_L=(-60, -10, 0), elbow_L=(-30, 0, 0))
    cam = lib.camera((0, -7.5, 2.2), (0, 0.5, 1.3), lens=36)
    lib.tag("SAFETY TEST", (2.6, 0.8, 2.9), cam, size=0.28)
    return "still"


def shot_143(dur):
    """They disable the safety systems: switches flipped off one by one."""
    _base("white")
    for i in range(6):
        off = i < 4
        Q.switch((-2.5 + i * 1.0, 0, 1.4), on=not off, s=1.6, name=f"Sw{i}")
    cam = lib.camera((0, -7.0, 1.8), (0, 0, 1.4), lens=40)
    lib.tag("SAFETY: OFF", (0, 0, 2.6), cam, size=0.32, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_144(dur):
    """The test goes wrong: the panel flashes red."""
    _control_room(alarm=True)
    A = hero.create(loc=(-0.3, -0.6, 0), rot_z=math.radians(-15), name="Eng1", outfit="shirt", glasses=True)
    hero.expression(A, "shock")
    hero.pose(A, shoulder_L=(-30, -50, 0), shoulder_R=(-30, 50, 0))
    lib.camera((0, -7.5, 2.2), (0, 0.5, 1.3), lens=36)
    return "still"


def shot_145(dur):
    """Power surges — explosion; the reactor block fractures."""
    _plant(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    fb = 8
    intact = Q.reactor((0, 2, 0), s=1.0, name="RI")
    broken = Q.reactor((0, 2, 0), s=1.0, broken=True, name="RB")

    def vis(root, show_from, hide_from=None):
        objs = [root] + list(root.children_recursive)
        for o in objs:
            o.hide_render = show_from > 1
            o.keyframe_insert("hide_render", frame=1)
            o.hide_render = False
            o.keyframe_insert("hide_render", frame=show_from)
            if hide_from:
                o.hide_render = True
                o.keyframe_insert("hide_render", frame=hide_from)
    vis(intact, 1, fb)
    vis(broken, fb)
    core, shell = Q.fireball((0, 2, 3.2), s=1.2)
    for o in (core, shell):
        o.scale = (0.01,) * 3; o.keyframe_insert("scale", frame=fb - 1)
        o.scale = (2.0,) * 3; o.keyframe_insert("scale", frame=fb + 5)
        o.scale = (0.6,) * 3; o.keyframe_insert("scale", frame=N)
    bpy.ops.object.light_add(type="POINT", location=(0, 1, 4))
    L = bpy.context.object
    L.data.color = (1, 0.6, 0.2)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=fb - 1)
    L.data.energy = 30000; L.data.keyframe_insert("energy", frame=fb + 2)
    L.data.energy = 4000; L.data.keyframe_insert("energy", frame=N)
    cam = lib.camera((-3, -12, 3.2), (0, 2, 2.4), lens=35)
    random.seed(2)
    for f in range(fb, min(N, fb + 14), 2):
        cam.location = (-3 + random.uniform(-0.15, 0.15), -12, 3.2 + random.uniform(-0.12, 0.12))
        cam.keyframe_insert("location", frame=f)
    cam.location = (-3, -12, 3.2)
    cam.keyframe_insert("location", frame=min(N, fb + 16))
    return "anim"


def shot_146(dur):
    """Reactor Number 4 is destroyed."""
    _plant()
    Q.reactor((0, 2, 0), s=1.0, broken=True)
    cam = lib.camera((-2, -10.5, 3.0), (0.5, 2, 2.0), lens=35)
    lib.tag("REACTOR 4", (0, 0.4, 4.3), cam, size=0.4, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_147(dur):
    """The core burns openly into the sky: glowing plume at night."""
    lib.reset("black")
    lib.floor("black")
    _night()
    Q.reactor((0, 2, 0), s=1.0, broken=True)
    Q.plume((0, 2, 2.0), height=9.0, s=1.0, color=(0.9, 0.45, 0.15), emission=4.0)
    bpy.ops.object.light_add(type="POINT", location=(0, 2, 2.5))
    bpy.context.object.data.energy = 3000
    bpy.context.object.data.color = (1, 0.5, 0.2)
    lib.camera((-3, -16, 3.0), (0.8, 2, 4.8), lens=30)
    return "still"


def shot_148(dur):
    """36 hours to evacuate the town: figures walk away along a road."""
    _plant()
    Q.reactor((4, 8, 0), s=0.8, broken=True)
    P.rbox("Road", (2.0, 30, 0.02), (-2, -2, 0.09), (0.3, 0.3, 0.32), 0.0)
    random.seed(7)
    for i in range(16):
        P.silhouette((-2 + random.uniform(-0.7, 0.7), -1 - i * 0.9 + random.uniform(-0.3, 0.3), 0.1), rot_z=180,
                     seated=False, color=(0.18, 0.2, 0.24), name=f"Ev{i}")
    cam = lib.camera((-8, -14, 4.0), (-1, 0, 1.0), lens=35)
    lib.tag("36 HOURS", (-4.5, -2.0, 2.8), cam, size=0.4, plate=(0.80, 0.04, 0.10))
    return "still"


def _northmap():
    """Stylized map: Scandinavia top-left, Soviet Ukraine bottom-right."""
    lib.reset("white")
    lib.floor("white").location.z = -0.25
    lib.key_light(energy=900, loc=(-5, -7, 11), size=7)
    bpy.ops.object.light_add(type="SUN")
    bpy.context.object.data.energy = 2.0
    bpy.context.object.rotation_euler = (math.radians(40), 0, math.radians(-30))
    P.rbox("Sea", (14, 11, 0.2), (0, 0, -0.1), (0.72, 0.82, 0.88), 0.08, rough=0.7)
    scand = [(-5.5, 1.0), (-3.6, 0.4), (-2.6, 1.8), (-1.4, 3.6), (-0.4, 4.8), (-1.6, 5.4), (-3.8, 5.2),
             (-5.2, 4.0)]
    main = [(-6.8, -5.3), (6.8, -5.3), (6.8, 5.3), (1.2, 5.3), (0.6, 2.6), (-0.8, 0.6), (-2.6, -0.6),
            (-4.6, -1.0), (-6.8, -1.2)]
    Q.prism("Scand", scand, 0.2, (0.68, 0.76, 0.6), bevel=0.04)
    Q.prism("Main", main, 0.16, (0.62, 0.7, 0.56), bevel=0.04)
    Q._sphere("ChDot", 0.18, (4.2, -3.4, 0.3), (0.85, 0.08, 0.08), emission=3.0)


def _drift(n=12):
    random.seed(3)
    for i in range(n):
        t = i / (n - 1)
        x = 4.2 + (-7.8) * t + random.uniform(-0.3, 0.3)
        y = -3.4 + 6.0 * t + random.uniform(-0.3, 0.3)
        for k in range(3):
            o = Q._sphere(f"Cloud{i}_{k}", (0.22 + 0.25 * t) * random.uniform(0.7, 1.1),
                          (x + random.uniform(-0.35, 0.35), y + random.uniform(-0.35, 0.35), 0.7 + random.uniform(0, 0.3)),
                          (0.55, 0.85, 0.45), mat=lib.material("Rad", (0.55, 0.85, 0.45), rough=0.8, emission=0.6))
            o.scale = (1.3, 1.3, 0.6)


def shot_149(dur):
    """Days before other countries even find out: the plume drifts across the map."""
    _northmap()
    _drift(8)
    cam = lib.camera((0, -10.5, 10.5), (0, 0, 0), lens=34)
    lib.tag("USSR", (4.2, -3.0, 1.2), cam, size=0.3, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_150(dur):
    """Radiation detectors in Sweden pick it up first."""
    _northmap()
    _drift(12)
    Q._sphere("Alarm", 0.28, (-3.2, 2.6, 0.7), (1.0, 0.1, 0.05), emission=10.0)
    for k, r in enumerate((0.6, 1.0, 1.4)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.03, location=(-3.2, 2.6, 0.45))
        bpy.context.object.data.materials.append(lib.material("AlarmRing", (1.0, 0.15, 0.1), emission=4.0))
    cam = lib.camera((0, -10.5, 10.5), (0, 0, 0), lens=34)
    lib.tag("SWEDEN", (-3.2, 2.6, 2.0), cam, size=0.34)
    return "still"


def shot_151(dur):
    """Long-term cost: $700 billion."""
    _plant()
    Q.reactor((-2.5, 2, 0), s=1.0, broken=True)
    lib.block("Val", 2.4, 2.4, 6.0, loc=(4.0, 1.0, 0), color=lib.CRIMSON)
    cam = lib.camera((0.5, -16, 4.0), (1.0, 1.5, 3.4), lens=32)
    lib.tag("$700B", (4.0, 1.0, 6.9), cam, size=0.75, plate=(0.80, 0.04, 0.10))
    return "still"


def _apartment(loc, w=3.0, h=6.0, name="Apt"):
    b = P.rbox(name, (w, 1.6, h), (loc[0], loc[1], h / 2), (0.78, 0.78, 0.76), 0.02)
    for k in range(int(h / 0.8)):
        for j in range(int(w / 0.6)):
            P.rbox("AW", (0.32, 0.02, 0.36), (-w / 2 + 0.3 + j * 0.6, -0.81, -h / 2 + 0.5 + k * 0.8),
                   (0.18, 0.2, 0.22), 0.0, parent=b)
    return b


def ferris(loc, r=2.4):
    mat = lib.material("Ferris", (0.85, 0.75, 0.2), rough=0.4)
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.06, location=(loc[0], loc[1], loc[2] + r + 0.6),
                                     rotation=(math.radians(90), 0, 0))
    bpy.context.object.data.materials.append(mat)
    for k in range(10):
        a = k / 10 * math.tau
        Q._cyl("Spoke", 0.025, r, (loc[0] + math.cos(a) * r / 2, loc[1], loc[2] + r + 0.6 + math.sin(a) * r / 2),
               (0.85, 0.75, 0.2), rot=(0, 90 - math.degrees(a), 0), verts=8, mat=mat)
        P.rbox("Gondola", (0.3, 0.3, 0.3), (loc[0] + math.cos(a) * r, loc[1], loc[2] + r + 0.4 + math.sin(a) * r),
               (0.75, 0.2, 0.15), 0.03)
    for sx in (-1, 1):
        Q._cyl("Leg", 0.06, r * 1.5, (loc[0] + sx * 0.5, loc[1], loc[2] + (r + 0.6) / 2), (0.6, 0.6, 0.6),
               rot=(0, sx * 15, 0), verts=8)


def shot_152(dur):
    """An entire city remains abandoned: slow pull-back, nothing moves."""
    _plant(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    Q.reactor((9, 12, 0), s=0.8, broken=True)
    random.seed(11)
    for i in range(7):
        _apartment((-9 + i * 3.4, 4 + random.uniform(-1, 1.5)), w=2.6, h=random.uniform(4, 8), name=f"Apt{i}")
    ferris((-3, -0.5, 0), r=2.0)
    cam = lib.camera((-2, -6.5, 2.0), (-2, 2, 2.5), lens=35)
    cam.keyframe_insert("location", frame=1)
    cam.location = (-1, -17, 4.5)
    cam.keyframe_insert("location", frame=N)
    for fc in __import__("hero")._fcurves(cam):
        for k in fc.keyframe_points:
            k.interpolation = "SINE"
            k.easing = "EASE_OUT"
    return "anim"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(141, 153)}
