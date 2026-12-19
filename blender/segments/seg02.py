"""Segment 2 — The $340 Million Typo (Mizuho, Tokyo 2005), shots 10–21."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import hero
import lib
import props as P
from seg01 import _base, _ease, cursor_arrow  # noqa: F401

SKIN_JP = (0.92, 0.74, 0.60)


def _trader(loc=(0, 0, 0), rot_z=0, seated=True, expr="flat"):
    J = hero.create(loc=loc, rot_z=math.radians(rot_z), name="Trader", outfit="shirt", glasses=False,
                    skin_tone=SKIN_JP)
    hero.expression(J, expr)
    if seated:
        J["pelvis"].location = (0, 0, 0.55)
        hero.pose(J, hip_L=(-88, 0, 0), hip_R=(-88, 0, 0), knee_L=(88, 0, 0), knee_R=(88, 0, 0),
                  shoulder_L=(-38, -8, 0), shoulder_R=(-38, 8, 0), elbow_L=(-48, 0, 0), elbow_R=(-48, 0, 0))
    return J


def _office(dark=True):
    """Trading desk cluster with glowing monitors + Tokyo skyline behind glass."""
    P.desk((0, 0, 0), w=1.7)
    P.chair((0, -0.8, 0), rot_z=180)
    m1, s1 = P.monitor((-0.38, -0.1, 0.765), rot_z=12, name="MonL")
    m2, s2 = P.monitor((0.38, -0.1, 0.765), rot_z=-12, name="MonR")
    kb, keys = P.keyboard((0, -0.22, 0.77), scale=1.0)
    return s1, s2, keys


def _main_screen(loc=(0, 0, 1.25), w=1.6, h=0.95, col=(0.04, 0.06, 0.11)):
    """One big monitor for close-ups; returns the screen object (content at y=-0.004)."""
    body = P.rbox("BigMon", (w + 0.06, 0.06, h + 0.06), loc, (0.05, 0.05, 0.06), 0.03)
    scr = P.rbox("BigScreen", (w, 0.005, h), (0, -0.031, 0), col, 0.0, emission=1.0, parent=body)
    P.rbox("BigNeck", (0.1, 0.06, 0.5), (0, 0.04, -h / 2 - 0.2), (0.1, 0.1, 0.11), 0.02, parent=body)
    # header bar of the trading terminal
    P.rbox("Header", (w, 0.004, 0.09), (0, -0.003, h / 2 - 0.045), (0.12, 0.18, 0.32), 0.0, emission=1.2, parent=scr)
    P.screen_text("ORDER ENTRY", scr, (-w / 2 + 0.06, -0.006, h / 2 - 0.06), size=0.05, align="LEFT",
                  color=(0.75, 0.82, 1.0))
    return body, scr


def _order(scr, qty, price, y=-0.006, col=(1, 1, 1), name=""):
    a = P.screen_text("SELL", scr, (-0.45, y, 0.18), size=0.12, color=(1.0, 0.3, 0.3))
    b = P.screen_text(qty, scr, (0.0, y, 0.0), size=0.13, color=col)
    c = P.screen_text(price, scr, (0.0, y, -0.2), size=0.13, color=(0.4, 1.0, 0.55))
    return [a, b, c]


# ---------------------------------------------------------------- shots
def shot_10(dur):
    """Trading floor in Tokyo at night: rows of desks, glowing monitors."""
    _base("black")
    random.seed(10)
    for r in range(4):
        for c in range(5):
            x, y = -5 + c * 2.4, r * 2.2
            P.desk((x, y, 0), w=1.7)
            P.monitor((x - 0.38, y - 0.1, 0.765), rot_z=10, name=f"M{r}{c}a")
            P.monitor((x + 0.38, y - 0.1, 0.765), rot_z=-10, name=f"M{r}{c}b")
            if random.random() < 0.55:
                J = hero.create(loc=(x, y - 0.72, 0), rot_z=math.radians(180), name=f"T{r}{c}",
                                outfit="shirt", glasses=False, skin_tone=SKIN_JP)
                J["pelvis"].location = (0, 0, 0.55)
                hero.pose(J, hip_L=(-88, 0, 0), hip_R=(-88, 0, 0), knee_L=(88, 0, 0), knee_R=(88, 0, 0))
    P.city_skyline(y=14, count=50, seed=4)
    for i in range(4):
        bpy.ops.object.light_add(type="AREA", location=(-4 + i * 3, 3, 4))
        L = bpy.context.object
        L.data.energy = 220
        L.data.size = 3
    cam = lib.camera((-7.5, -5.5, 3.6), (0, 3.5, 0.8), lens=32)
    lib.tag("TOKYO · 2005", (-3.6, -2.0, 2.4), cam, size=0.22)
    return "still"


def shot_11(dur):
    """The junior trader at his desk, monitors glowing on his face."""
    _base("black")
    _office()
    J = _trader((0, -0.72, 0), rot_z=180, expr="smile")
    hero.pose(J, head=(0, 0, -25))
    bpy.ops.object.light_add(type="AREA", location=(0, -0.2, 1.3))
    L = bpy.context.object
    L.data.energy = 40
    L.data.size = 0.8
    L.data.color = (0.6, 0.75, 1.0)
    lib.look_at(L, Vector((0, -0.7, 1.4)))
    f = lib.spotlight_on((0, -0.7, 1.4), energy=250, height=2, cone=30)
    f.location = (1.8, -0.4, 1.8)
    lib.look_at(f, (0, -0.7, 1.45))
    lib.spotlight_on((0, -0.3, 0.8), energy=700, height=5, cone=40)
    cam = lib.camera((2.1, 0.5, 1.6), (-0.1, -0.55, 1.2), lens=35)
    lib.tag("JUNIOR TRADER", (-0.35, -0.75, 2.15), cam, size=0.1)
    return "still"


def shot_12(dur):
    """Monitor close-up: SELL 1 share @ ¥610,000."""
    _base("black")
    body, scr = _main_screen()
    _order(scr, "1 share", "@ ¥610,000")
    lib.camera((0, -2.7, 1.25), (0, 0, 1.25), lens=50)
    return "still"


def shot_13(dur):
    """Over the shoulder: hands on the keyboard, typing."""
    _base("black")
    _office()
    J = _trader((0, -0.72, 0), rot_z=180, expr="flat")
    hero.pose(J, shoulder_L=(-60, -14, 0), shoulder_R=(-60, 14, 0), elbow_L=(-38, 0, 0), elbow_R=(-38, 0, 0),
              head=(18, 0, 0))
    lib.spotlight_on((0, -0.2, 0.8), energy=700, height=4, cone=35)
    lib.camera((0.6, -1.85, 1.8), (0, -0.05, 0.95), lens=38)
    return "still"


def shot_14(dur):
    """The numbers flip: SELL 610,000 shares @ ¥1, red flash."""
    _base("black", samples=32)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    body, scr = _main_screen()
    old = _order(scr, "1 share", "@ ¥610,000")
    new = _order(scr, "610,000 shares", "@ ¥1", col=(1.0, 0.85, 0.3))
    flip = int(N * 0.25)
    for o in old:
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=flip - 3)
        o.scale = (1, 0.0, 1); o.keyframe_insert("scale", frame=flip)
    for o in new:
        o.scale = (1, 0.0, 1); o.keyframe_insert("scale", frame=flip)
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=flip + 4)
    # red flash of the whole screen
    m = scr.data.materials[0]
    b = m.node_tree.nodes["Principled BSDF"]
    base = (*lib.srgb((0.04, 0.06, 0.11)), 1)
    red = (*lib.srgb((0.9, 0.05, 0.05)), 1)
    for f, c, e in [(flip, base, 1.0), (flip + 2, red, 3.0), (flip + 8, base, 1.0), (flip + 12, red, 2.0),
                    (flip + 18, base, 1.0)]:
        b.inputs["Emission Color"].default_value = c
        b.inputs["Emission Strength"].default_value = e
        b.inputs["Emission Color"].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    cam = lib.camera((0, -2.8, 1.25), (0, 0, 1.25), lens=50)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0, -2.3, 1.22)
    cam.keyframe_insert("location", frame=N)
    return "anim"


def _cancel_scene(state="normal", expr="worried"):
    _base("black")
    body, scr = _main_screen(loc=(0, 0, 1.3))
    for o in _order(scr, "610,000 shares", "@ ¥1", col=(1.0, 0.85, 0.3)):
        o.location.z += 0.17
        o.scale = (0.7, 0.7, 0.7)
    col = (0.85, 0.08, 0.1) if state != "dead" else (0.35, 0.35, 0.37)
    btn = P.button("CANCEL", (0.0, -0.01, -0.3), color=col, size=(0.6, 0.03, 0.16), parent=scr,
                   glow=1.5 if state != "dead" else 0.3, text_col=(1, 1, 1) if state != "dead" else (0.6, 0.6, 0.6))
    return body, scr, btn


def shot_15(dur):
    """He notices and reaches for the red CANCEL button."""
    body, scr, btn = _cancel_scene()
    J = _trader((-0.55, -0.95, 0), rot_z=150, seated=False, expr="shock")
    hero.pose(J, shoulder_R=(-80, 25, 0), elbow_R=(-10, 0, 0), shoulder_L=(-20, -30, 0), elbow_L=(-90, 0, 0),
              head=(-5, 0, 10))
    lib.spotlight_on((0, -0.5, 1), energy=900, height=5, cone=40)
    f = lib.spotlight_on((-0.5, -1, 1.6), energy=300, height=2, cone=30)
    f.location = (0.8, -3.0, 2.0)
    lib.look_at(f, (-0.5, -0.95, 1.55))
    lib.camera((1.6, -3.6, 1.6), (-0.1, 0, 1.25), lens=38)
    return "still"


def shot_16(dur):
    """Exchange software bug: CANCEL button glitching, warning sign."""
    body, scr, btn = _cancel_scene()
    random.seed(16)
    for i in range(7):  # glitch slices
        P.rbox("Glitch", (random.uniform(0.2, 0.9), 0.003, random.uniform(0.01, 0.04)),
               (random.uniform(-0.4, 0.4), -0.004, random.uniform(-0.45, -0.1)),
               random.choice([(0.2, 1, 1), (1, 0.2, 0.8), (1, 1, 1)]), 0.0, emission=3.0, parent=scr)
    P.warning_sign((0.62, -0.05, 0.15), s=0.55, parent=scr)
    btn.location.x += 0.03
    lib.camera((0.3, -3.0, 1.25), (0.05, 0, 1.2), lens=50)
    return "still"


def shot_17(dur):
    """The cancel button doesn't work: greyed out, big X."""
    body, scr, btn = _cancel_scene(state="dead")
    from seg01 import red_x
    red_x(scr, (0.0, -0.03, -0.3), size=0.32)
    lib.camera((0.3, -3.0, 1.25), (0.05, 0, 1.2), lens=50)
    return "still"


def shot_18(dur):
    """Order goes through anyway: big green checkmark, screen flashes white."""
    _base("black")
    body, scr = _main_screen(col=(0.75, 0.8, 0.85))
    P.screen_text("ORDER EXECUTED", scr, (0, -0.006, 0.28), size=0.1, color=(0.05, 0.3, 0.1))
    P.checkmark((0, -0.06, -0.08), s=1.1, parent=scr)
    lib.camera((0, -2.7, 1.25), (0, 0, 1.25), lens=50)
    return "still"


def shot_19(dur):
    """41 times more shares than exist: one block surrounded by 41 copies."""
    _base("white")
    cam = lib.camera((0, -10.5, 6.0), (0, 0, 0.2), lens=40)
    lib.block("Real", 0.6, 0.6, 0.6, loc=(0, 0, 0), color=lib.GREEN)
    k = 0
    ring = 1
    while k < 41:
        n_ring = 8 * ring
        for i in range(n_ring):
            if k >= 41:
                break
            a = 2 * math.pi * i / n_ring + ring * 0.3
            r = 1.05 * ring
            lib.block(f"Fake{k}", 0.55, 0.55, 0.55, loc=(math.cos(a) * r * 1.35, math.sin(a) * r, 0),
                      color=lib.CRIMSON)
            k += 1
        ring += 1
    lib.tag("x41", (3.6, -1.5, 2.0), cam, size=0.6, plate=(0.80, 0.04, 0.10))
    lib.tag("REAL", (0.0, -0.2, 1.15), cam, size=0.32, plate=(0.15, 0.62, 0.22))
    return "still"


def grow_tower(dur, amount, height=5.6, man_loc=(-1.6, 0.3, 0), grid=True, color=lib.CRIMSON):
    """Shared 'value block rises with its price tag' shot on the grid floor."""
    lib.reset("white", samples=32)
    if grid:
        lib.grid_floor()
        lib.key_light(energy=900, loc=(-5, -6, 9), size=5)
        lib.key_light(energy=300, loc=(5, -5, 3), size=8)
        bpy.ops.object.light_add(type="SUN")
        bpy.context.object.data.energy = 2.0
        bpy.context.object.rotation_euler = (math.radians(40), 0, math.radians(-30))
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    J = hero.create(loc=man_loc, rot_z=math.radians(-25))
    hero.expression(J, "flat", frame=1)
    t0, t1 = int(N * 0.1), int(N * 0.5)
    hero.key_pose(J, t0, head=(0, 0, 0), shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0))
    hero.key_pose(J, t1, head=(-28, 0, 0), shoulder_L=(-25, -35, 0), shoulder_R=(-25, 35, 0))
    hero.expression(J, "shock", frame=t0 + 6)
    b = lib.block("Tower", 1.0, 1.0, 1.0, color=color, bevel=0.0)
    for v in b.data.vertices:
        v.co.z += 0.5
    b.location = (0.5, 0.6, 0)
    m = b.modifiers.new("bev2", "BEVEL"); m.width = 0.04; m.segments = 4
    b.scale = (1.6, 1.6, 0.05); b.keyframe_insert("scale", frame=t0)
    b.scale = (1.6, 1.6, height); b.keyframe_insert("scale", frame=t1)
    _ease(b, None)
    cam = lib.camera((-0.2, -13.5, 2.0), (0, 0, 2.6), lens=38)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.3, -15.0, 2.4)
    cam.keyframe_insert("location", frame=N)
    tg = lib.tag(amount, (0.5, 0.6, height + 0.75), cam, size=0.62, plate=(0.80, 0.04, 0.10))
    tg.scale = (0, 0, 0); tg.keyframe_insert("scale", frame=t1)
    tg.scale = (1.15, 1.15, 1.15); tg.keyframe_insert("scale", frame=t1 + 5)
    tg.scale = (1, 1, 1); tg.keyframe_insert("scale", frame=t1 + 9)
    return "anim"


def shot_20(dur):
    return grow_tower(dur, "$340M")


def shot_21(dur):
    """One typo, one broken button, $340 million: three icons in a row."""
    _base("black")
    kb, keys = P.keyboard((-1.3, 0, 0.9), scale=2.2)
    kb.rotation_euler = (math.radians(60), 0, math.radians(-8))
    btn = P.button("CANCEL", (0, 0, 1.0), color=(0.35, 0.35, 0.37), size=(1.0, 0.1, 0.32), glow=0.2,
                   text_col=(0.6, 0.6, 0.6))
    btn.rotation_euler = (0, math.radians(6), 0)
    from seg01 import red_x
    red_x(btn, (0, -0.07, 0), size=0.45)
    d = lib.label("$", (1.35, 0, 0.95), size=0.95, color=(0.2, 0.85, 0.3), font=lib.FONT_IMPACT, depth=0.12)
    d.rotation_euler = (math.radians(90), 0, math.radians(-8))
    for x in (-1.3, 0, 1.35):
        lib.spotlight_on((x, 0, 0.9), energy=500, height=4, cone=22)
    lib.camera((0, -4.6, 1.15), (0, 0, 0.95), lens=55)
    return "still"


SHOTS = {10: shot_10, 11: shot_11, 12: shot_12, 13: shot_13, 14: shot_14, 15: shot_15, 16: shot_16,
         17: shot_17, 18: shot_18, 19: shot_19, 20: shot_20, 21: shot_21}
