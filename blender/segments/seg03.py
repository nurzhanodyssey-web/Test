"""Segment 3 — 45 Minutes (Knight Capital, New York 2012), shots 22–34."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import hero
import lib
import props as P
from seg01 import _base, _ease
from seg02 import grow_tower


def _grid():
    lib.reset("white")
    lib.grid_floor()
    lib.key_light(energy=900, loc=(-5, -6, 9), size=5)
    lib.key_light(energy=300, loc=(5, -5, 3), size=8)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 2.0
    s.rotation_euler = (math.radians(40), 0, math.radians(-30))


def _servers(states):
    """Row of 8 racks. states: list of 'off' | 'on' | 'ok' | 'bad'."""
    col = {"off": (0.25, 0.27, 0.3), "on": (0.2, 0.6, 1.0), "ok": (0.15, 0.9, 0.35), "bad": (1.0, 0.08, 0.08)}
    racks = []
    for i, st in enumerate(states):
        r, led = P.server((-4.55 + i * 1.3, 0), leds=col[st], name=f"Srv{i}")
        racks.append(r)
    return racks


def shot_22(dur):
    """New York skyline at night, spotlight on black."""
    _base("black")
    P.city_skyline(y=30, count=70, seed=22, x_span=90, lit=(0.75, 0.85, 1.0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.2, location=(9, 40, 22))
    bpy.context.object.data.materials.append(lib.material("Moon", (1, 0.97, 0.9), emission=3))
    cam = lib.camera((0, -20, 1.5), (0, 30, 8), lens=32)
    lib.tag("NEW YORK · 2012", (-3.2, -8, 3.4), cam, size=0.45)
    return "still"


def shot_23(dur):
    """Eight servers glowing on one by one."""
    _grid()
    _servers(["on"] * 5 + ["off"] * 3)
    lib.camera((0, -12.5, 2.6), (0, 0, 1.0), lens=35)
    return "still"


def shot_24(dur):
    """Seven update perfectly: green + checkmarks."""
    _grid()
    racks = _servers(["ok"] * 7 + ["on"])
    for r in racks[:7]:
        P.checkmark((0, -0.5, 1.35), s=0.75, parent=r)
    lib.camera((0, -12.5, 2.6), (0, 0, 1.0), lens=35)
    return "still"


def shot_25(dur):
    """The eighth flickers red; ghost code wakes up."""
    _grid()
    racks = _servers(["ok"] * 7 + ["bad"])
    bpy.ops.object.light_add(type="POINT", location=(racks[7].location.x, -1.2, 1.3))
    bpy.context.object.data.energy = 300
    bpy.context.object.data.color = (1, 0.1, 0.1)
    cam = lib.camera((5.8, -7.0, 2.2), (3.4, 0, 1.6), lens=38)
    g = lib.label("</>", (racks[7].location.x, -0.4, 2.8), size=0.9, color=(1.0, 0.15, 0.15), face=cam,
                  font=lib.FONT_BOLD, depth=0.05)
    g.data.materials[0] = lib.material("Ghost", (1.0, 0.2, 0.2), emission=4.0)
    return "still"


def shot_26(dur):
    """9:30 AM. The clock hits 9:30 and the opening bell rings."""
    _base("black", samples=32)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    root, hands = P.clock((0, 0, 1.3), hour=9, minute=28, r=0.9)
    hands["minute"].rotation_euler = (0, math.radians(28 * 6), 0)
    hands["minute"].keyframe_insert("rotation_euler", frame=1)
    hands["minute"].rotation_euler = (0, math.radians(30 * 6), 0)
    hands["minute"].keyframe_insert("rotation_euler", frame=int(N * 0.3))
    # bell above the clock
    pivot = bpy.data.objects.new("BellPivot", None)
    bpy.context.collection.objects.link(pivot)
    pivot.location = (0, 0, 2.75)
    bpy.ops.mesh.primitive_cone_add(radius1=0.32, radius2=0.12, depth=0.42, location=(0, 0, -0.25))
    bell = bpy.context.object
    m = bell.modifiers.new("sub", "SUBSURF"); m.levels = m.render_levels = 2
    bell.data.materials.append(lib.material("Bell", (1.0, 0.75, 0.15), rough=0.2, spec=0.9))
    bell.parent = pivot
    bpy.ops.object.shade_smooth()
    t = int(N * 0.3)
    for k, ang in enumerate([0, 0, 22, -22, 18, -18, 12, -12, 6, 0]):
        pivot.rotation_euler = (0, math.radians(ang), 0)
        pivot.keyframe_insert("rotation_euler", frame=max(1, t + (k - 1) * 4))
    lib.spotlight_on((0, 0, 1.6), energy=1600, height=6, cone=35)
    lib.key_light(energy=150, loc=(2, -4, 2), size=4)
    cam = lib.camera((0, -5.2, 1.7), (0, 0, 1.75), lens=45)
    tg = lib.tag("9:30 AM", (1.35, -0.3, 2.55), cam, size=0.24)
    return "anim"


def shot_27(dur):
    """The eighth server trades on its own: erratic signal lines shoot outward."""
    _grid()
    racks = _servers(["ok"] * 7 + ["bad"])
    src = Vector((racks[7].location.x, -0.5, 1.5))
    random.seed(27)
    mat = lib.material("Signal", (1.0, 0.15, 0.1), emission=6)
    for i in range(26):
        d = Vector((random.uniform(-1, 1), random.uniform(-1, 0.3), random.uniform(-0.2, 1))).normalized()
        L = random.uniform(1.5, 4.5)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.02, depth=L, location=src + d * (L / 2 + 0.4))
        c = bpy.context.object
        c.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        c.data.materials.append(mat)
    lib.camera((4.0, -9.0, 2.6), (2.5, 0, 1.4), lens=38)
    return "still"


def shot_28(dur):
    """Buying high, selling low on 150 stocks: red and green ticks everywhere."""
    _base("white")
    random.seed(28)
    for i in range(150):
        P.arrow_tick((random.uniform(-6, 6), random.uniform(-1, 3), random.uniform(0.3, 5.5)),
                     up=random.random() > 0.5, s=random.uniform(0.6, 1.2))
    cam = lib.camera((0, -12, 2.9), (0, 0, 2.8), lens=40)
    lib.tag("150 STOCKS", (0, -3, 4.3), cam, size=0.45)
    return "still"


def shot_29(dur):
    """Empty trading floor; the red server pulses alone at the back."""
    _base("black")
    for r in range(3):
        for c in range(4):
            x, y = -3.6 + c * 2.4, r * 2.2
            P.desk((x, y, 0), w=1.7)
            P.monitor((x, y - 0.1, 0.765), name=f"E{r}{c}", screen_col=(0.02, 0.02, 0.03), chart=False)
            P.chair((x, y - 0.8, 0), rot_z=random.uniform(150, 210))
    rack, led = P.server((0, 8.0), leds=(1, 0.08, 0.08), name="Bad")
    bpy.ops.object.light_add(type="POINT", location=(0, 7.2, 1.4))
    bpy.context.object.data.energy = 900
    bpy.context.object.data.color = (1, 0.1, 0.1)
    for i in range(3):
        bpy.ops.object.light_add(type="AREA", location=(-2 + i * 2, 2, 4))
        bpy.context.object.data.energy = 120
        bpy.context.object.data.size = 3
    lib.camera((-4.5, -5.5, 3.0), (0, 5, 0.8), lens=35)
    return "still"


def shot_30(dur):
    """Not for 45 minutes: a big stopwatch with a red glow."""
    _base("black")
    root, hands = P.clock((0, 0, 1.3), hour=0, minute=45, r=1.0)
    hands["hour"].hide_render = True
    for o in hands["hour"].children:
        o.hide_render = True
    P.rbox("Crown", (0.18, 0.18, 0.22), (0, 0, 2.45), (0.15, 0.15, 0.16), 0.04)
    P.rbox("CrownTop", (0.34, 0.2, 0.1), (0, 0, 2.6), (0.85, 0.1, 0.1), 0.04)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.13, minor_radius=0.03, location=(0, 0.05, 1.3),
                                     rotation=(math.radians(90), 0, 0))
    bpy.context.object.data.materials.append(lib.material("RedGlow", (1, 0.1, 0.08), emission=10))
    lib.spotlight_on((0, 0, 1.5), energy=1200, height=6, cone=35)
    lib.key_light(energy=120, loc=(2, -4, 2), size=4)
    cam = lib.camera((0, -6.3, 1.6), (0, 0, 1.6), lens=45)
    lib.tag("45 MIN", (1.45, -0.3, 2.35), cam, size=0.26, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_31(dur):
    """Someone lunges for the big red OFF button."""
    _base("white")
    P.power_button((0.8, 0.2), s=1.2)
    J = hero.create(loc=(-0.75, 0.1, 0), rot_z=math.radians(-70), name="Eng", outfit="shirt", glasses=False)
    hero.expression(J, "shock")
    J["pelvis"].location = (0, 0, 0.74)
    J["pelvis"].rotation_euler = (math.radians(-28), 0, 0)
    hero.pose(J, shoulder_R=(-95, 15, 0), elbow_R=(-15, 0, 0), shoulder_L=(-85, -15, 0), elbow_L=(-15, 0, 0),
              hip_L=(-35, 0, 0), knee_L=(45, 0, 0), hip_R=(30, 0, 0), knee_R=(20, 0, 0), head=(-20, 0, 0))
    lib.camera((0.3, -4.8, 1.1), (0.1, 0, 0.75), lens=40)
    return "still"


def shot_32(dur):
    """$440M tower on the grid floor."""
    _grid()
    J = hero.create(loc=(-1.6, 0.3, 0), rot_z=math.radians(-25))
    hero.expression(J, "shock")
    hero.pose(J, head=(-28, 0, 0), shoulder_L=(-25, -35, 0), shoulder_R=(-25, 35, 0))
    lib.block("T440", 1.6, 1.6, 6.6, loc=(0.5, 0.6, 0), color=lib.CRIMSON)
    cam = lib.camera((0.3, -15.0, 2.6), (0.2, 0, 3.6), lens=38)
    lib.tag("$440M", (0.5, 0.6, 7.35), cam, size=0.62, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_33(dur):
    """More than the company was worth: the green company block crumbles beside the tower."""
    _grid()
    sc = bpy.context.scene
    sc.cycles.samples = 32
    N = round(dur * sc.render.fps)
    lib.block("T440", 1.6, 1.6, 6.6, loc=(1.2, 0.6, 0), color=lib.CRIMSON)
    P.crumble((1.4, 1.4, 4.2), (-1.0, 0.6, 0), lib.GREEN, start=int(N * 0.2), end=int(N * 0.85),
              pieces=(4, 4, 10), seed=33)
    cam = lib.camera((0.2, -14.0, 2.8), (0.1, 0, 3.0), lens=38)
    lib.tag("$440M", (1.2, 0.6, 7.35), cam, size=0.55, plate=(0.80, 0.04, 0.10))
    t = lib.tag("KNIGHT CAPITAL", (-1.0, 0.6, 4.9), cam, size=0.28, plate=(0.15, 0.62, 0.22))
    t.keyframe_insert("location", frame=int(N * 0.25))
    t.location.z = 0.9
    t.keyframe_insert("location", frame=int(N * 0.7))
    _ease(t, None)
    return "anim"


def shot_34(dur):
    """Progress bar drains to zero."""
    _base("black")
    P.rbox("BarFrame", (4.2, 0.2, 0.6), (0, 0, 1.3), (0.55, 0.55, 0.58), 0.1)
    P.rbox("BarFill", (0.35, 0.22, 0.44), (-1.85, -0.02, 1.3), (0.95, 0.1, 0.1), 0.08, emission=2.0)
    cam = lib.camera((0, -5.5, 1.35), (0, 0, 1.3), lens=45)
    lib.tag("0:45:00", (1.6, -0.3, 2.05), cam, size=0.22)
    lib.spotlight_on((0, 0, 1.3), energy=700, height=5, cone=40)
    return "still"


SHOTS = {22: shot_22, 23: shot_23, 24: shot_24, 25: shot_25, 26: shot_26, 27: shot_27, 28: shot_28,
         29: shot_29, 30: shot_30, 31: shot_31, 32: shot_32, 33: shot_33, 34: shot_34}
