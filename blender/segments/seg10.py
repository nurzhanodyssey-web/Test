"""Segment 10 — The Warning They Ignored (Deepwater Horizon, 2010), shots 114–126."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
from seg01 import _base, red_x


def _ocean(samples=64, sky=(0.42, 0.6, 0.82)):
    lib.reset("white", samples=samples)
    wt = P.water(color=(0.03, 0.17, 0.38))
    b = wt.data.materials[0].node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.3
    w = bpy.context.scene.world.node_tree
    bgs = [n for n in w.nodes if n.type == "BACKGROUND"]
    bgs[1].inputs[0].default_value = (*lib.srgb(sky), 1)
    bgs[0].inputs[0].default_value = (0.55, 0.68, 0.9, 1)
    lib.key_light(energy=900, loc=(-6, -8, 12), size=8)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.0
    s.rotation_euler = (math.radians(50), 0, math.radians(-35))


def _hardhat(J, color=(0.98, 0.75, 0.1)):
    import bmesh
    mat = lib.material(f"Hat{color}", color, rough=0.3, spec=0.6)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.215, location=(0, 0, 0))
    h = bpy.context.object
    bm = bmesh.new(); bm.from_mesh(h.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.01], context="VERTS")
    bm.to_mesh(h.data); bm.free()
    h.scale = (1.0, 1.05, 0.85)
    h.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    h.parent = J["head"]
    h.location = (0, 0.01, 0.285)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.235, depth=0.018)
    b = bpy.context.object
    b.scale = (1.0, 1.12, 1.0)
    b.data.materials.append(mat)
    b.parent = J["head"]
    b.location = (0, -0.02, 0.285)
    return h


def shot_114(dur):
    """April 20th, 2010 — the Gulf of Mexico."""
    _ocean()
    Q.oil_rig((0, 14, 0), s=1.0)
    cam = lib.camera((-6, -6, 3.0), (-1.5, 14, 3.0), lens=40)
    lib.tag("APRIL 20, 2010", (-5.6, 4, 4.6), cam, size=0.35)
    lib.tag("GULF OF MEXICO", (-5.4, 4, 3.6), cam, size=0.3, plate=(0.12, 0.35, 0.65))
    return "still"


def shot_115(dur):
    """Warning signs flashing all over the rig."""
    _ocean(sky=(0.22, 0.3, 0.45))
    Q.oil_rig((0, 8, 0), s=1.0)
    cam = lib.camera((-6.5, -7, 3.6), (0.3, 8, 4.0), lens=38)
    P.warning_sign((-2.3, 6.5, 6.0), s=0.8)
    lib.tag("DEEPWATER HORIZON", (3.4, 6.4, 6.2), cam, size=0.3)
    return "still"


def shot_116(dur):
    """Pressure tests come back wrong: gauge needle in the red."""
    _base("white")
    cam = lib.camera((0, -6.5, 1.6), (0, 0, 1.6), lens=45)
    Q.gauge((0, 0, 1.6), angle=95, s=1.6)
    lib.tag("PRESSURE TEST", (0, -0.3, 3.0), cam, size=0.28, plate=(0.80, 0.04, 0.10))
    return "still"


def _deck():
    _base("white")
    bpy.data.objects["Floor"].location.z = -0.35
    P.rbox("RigDeck", (9, 6, 0.3), (0, 1.5, -0.15), (0.55, 0.57, 0.6), 0.02, rough=0.6)
    for k in range(9):
        P.rbox("Stripe", (0.4, 0.02, 0.02), (-4 + k, -1.49, 0.0), (0.95, 0.75, 0.1), 0.0)
    # derrick legs in the background
    for x in (1.6, 3.4):
        P.rbox("Leg", (0.2, 0.2, 5), (x, 3.0, 2.5), (0.9, 0.9, 0.92), 0.02)
    P.rbox("Beam", (2.2, 0.2, 0.2), (2.5, 3.0, 1.6), (0.9, 0.9, 0.92), 0.02)
    Q._cyl("Pipe", 0.18, 4, (2.5, 3.0, 2.0), (0.4, 0.4, 0.42))


def shot_117(dur):
    """Workers raise concerns."""
    _deck()
    A = hero.create(loc=(-1.6, 0, 0), rot_z=math.radians(35), name="W1", outfit="casual", glasses=False)
    _hardhat(A)
    hero.expression(A, "worried")
    hero.pose(A, shoulder_R=(-20, 160, 0), elbow_R=(-20, 0, 0))
    B = hero.create(loc=(-0.3, 0.4, 0), rot_z=math.radians(10), name="W2", outfit="casual", glasses=True)
    _hardhat(B, (0.95, 0.45, 0.1))
    hero.expression(B, "worried")
    cam = lib.camera((-0.8, -7.0, 1.8), (-0.6, 0, 1.4), lens=40)
    P.warning_sign((-1.6, 0, 2.95), s=0.6)
    return "still"


def shot_118(dur):
    """Management decides the warnings aren't worth the delay."""
    _deck()
    M = hero.create(loc=(0.6, 0, 0), rot_z=math.radians(-15), name="Boss", outfit="suit", glasses=False)
    hero.expression(M, "flat")
    hero.pose(M, shoulder_L=(-70, -60, 0), elbow_L=(-30, 0, 0), head=(0, 0, 15))
    A = hero.create(loc=(-1.4, 0.2, 0), rot_z=math.radians(30), name="W1", outfit="casual", glasses=False)
    _hardhat(A)
    hero.expression(A, "sad")
    w = P.warning_sign((-0.3, -0.3, 0.9), s=0.6)
    w.rotation_euler = (math.radians(90), math.radians(-55), 0)
    cam = lib.camera((-0.4, -7.0, 1.8), (-0.3, 0, 1.3), lens=40)
    lib.tag("NOT WORTH THE DELAY", (1.3, 0, 2.7), cam, size=0.22)
    return "still"


def _section():
    """Cross-section: water above, seabed below, pipe down."""
    _base("white")
    bpy.data.objects.remove(bpy.data.objects["Floor"])
    P.rbox("WaterSlab", (10, 0.4, 5), (0, 0, 4.5), (0.1, 0.35, 0.65), 0.0, rough=0.2)
    P.rbox("Seabed", (10, 0.4, 2), (0, 0, 1.0), (0.5, 0.4, 0.28), 0.0, rough=0.9)
    P.rbox("Rock", (10, 0.4, 2), (0, 0, -1.0), (0.35, 0.28, 0.22), 0.0, rough=0.9)
    Q._cyl("Riser", 0.12, 8.0, (0, -0.3, 3.0), (0.6, 0.6, 0.62))


def shot_119(dur):
    """They keep drilling: drill bit continues downward."""
    _section()
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.25, depth=0.6, location=(0, -0.3, -1.25),
                                    rotation=(math.radians(180), 0, 0))
    d = bpy.context.object
    d.data.materials.append(lib.material("Bit", (0.75, 0.75, 0.78), rough=0.25, spec=0.8))
    bpy.ops.object.shade_smooth()
    cam = lib.camera((0, -11, 1.2), (0, 0, 1.2), lens=32)
    lib.tag("KEEP DRILLING", (1.9, -0.4, -0.9), cam, size=0.28)
    return "still"


def shot_120(dur):
    """The well blows out: dark eruption at the rig."""
    _ocean(samples=24, sky=(0.22, 0.3, 0.45))
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    Q.oil_rig((0, 8, 0), s=1.0)
    blobs = Q.burst((0.6, 8, 4.5), s=1.6, n=30)
    for i, b in enumerate(blobs):
        tgt = b.location.copy()
        b.location = (0.6, 8, 4.5)
        b.scale = (0.05, 0.05, 0.05)
        b.keyframe_insert("location", frame=1)
        b.keyframe_insert("scale", frame=1)
        b.location = tgt
        b.scale = (1, 1, 1)
        f = min(N, 6 + i // 3)
        b.keyframe_insert("location", frame=f + 8)
        b.keyframe_insert("scale", frame=f + 8)
    core, shell = Q.fireball((0.6, 8, 4.0), s=0.9)
    for o in (core, shell):
        o.scale = (0.05,) * 3; o.keyframe_insert("scale", frame=1)
        o.scale = (1.4,) * 3; o.keyframe_insert("scale", frame=8)
        o.scale = (1.1,) * 3; o.keyframe_insert("scale", frame=N)
    cam = lib.camera((-5, -5, 3.2), (0.3, 8, 4.2), lens=38)
    cam.keyframe_insert("location", frame=1)
    cam.location = (-5.1, -5.1, 3.25)
    cam.keyframe_insert("location", frame=3)
    cam.location = (-4.9, -4.95, 3.15)
    cam.keyframe_insert("location", frame=5)
    cam.location = (-5, -5, 3.2)
    cam.keyframe_insert("location", frame=8)
    return "anim"


def shot_121(dur):
    """Eleven workers die: eleven pale lights, dimmed."""
    lib.reset("black")
    lib.floor("black")
    for i in range(11):
        x = -3.0 + i * 0.6
        Q._cyl(f"Candle{i}", 0.08, 0.4, (x, 0, 0.2), (0.92, 0.9, 0.85))
        Q._sphere(f"Flame{i}", 0.05, (x, 0, 0.47), (1.0, 0.75, 0.4), emission=12)
        bpy.ops.object.light_add(type="POINT", location=(x, -0.1, 0.6))
        bpy.context.object.data.energy = 6
        bpy.context.object.data.color = (1, 0.7, 0.4)
    cam = lib.camera((0, -6.5, 1.6), (0, 0, 0.4), lens=45)
    lib.tag("11", (0, 0.4, 1.4), cam, size=0.4, plate=(0.15, 0.15, 0.16))
    return "still"


def _gulf_top(samples=64):
    _ocean(samples=samples, sky=(0.35, 0.5, 0.7))


def shot_122(dur):
    """For 87 days, oil pours: the stain spreads."""
    _gulf_top(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    Q.oil_rig((0, 0, 0), s=0.5)
    st = Q.stain((0.3, 0.3, 0.02), r=0.5, seed=4)
    st.keyframe_insert("scale", frame=1)
    st.scale = (6.0, 6.0, 1)
    st.keyframe_insert("scale", frame=N)
    cam = lib.camera((0, -14, 14), (0, 1, 0), lens=35)
    tg = lib.tag("87 DAYS", (-4.5, -2, 2.6), cam, size=0.45)
    return "anim"


def shot_123(dur):
    """Non-stop: failed attempts flicker near the rig."""
    _gulf_top()
    Q.oil_rig((0, 0, 0), s=0.5)
    Q.stain((0.3, 0.3, 0.02), r=6.5, seed=4)
    for i, (x, y) in enumerate(((-2.2, -1.6), (2.4, -1.2), (-1.0, 2.6))):
        e = Q._empty(f"XP{i}", (x, y, 1.2))
        red_x(e, (0, 0, 0), size=0.55)
        e.rotation_euler = (math.radians(-35), 0, 0)
    cam = lib.camera((0, -14, 14), (0, 1, 0), lens=35)
    lib.tag("NON-STOP", (-4.5, -2, 2.6), cam, size=0.45, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_124(dur):
    """$65 billion: crimson block beside the slick."""
    _gulf_top()
    Q.oil_rig((-1.5, 2, 0), s=0.5)
    Q.stain((-1.0, 2.5, 0.02), r=6.0, seed=4)
    lib.block("Val", 2.2, 2.2, 6.0, loc=(5.0, 0.5, 0), color=lib.CRIMSON)
    cam = lib.camera((0.5, -18, 7.0), (1.5, 1, 3.3), lens=35)
    lib.tag("$65B", (5.0, 0.5, 6.9), cam, size=0.75, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_125(dur):
    """Cleanup, fines, settlements: three tags stacked."""
    _gulf_top()
    Q.stain((-1.0, 2.5, 0.02), r=6.0, seed=4)
    lib.block("Val", 2.2, 2.2, 6.0, loc=(5.0, 0.5, 0), color=lib.CRIMSON)
    cam = lib.camera((0.5, -18, 7.0), (1.5, 1, 3.3), lens=35)
    lib.tag("$65B", (5.0, 0.5, 6.9), cam, size=0.75, plate=(0.80, 0.04, 0.10))
    for i, t in enumerate(("CLEANUP", "FINES", "SETTLEMENTS")):
        lib.tag(t, (1.2, -0.5, 5.0 - i * 1.0), cam, size=0.36)
    return "still"


def shot_126(dur):
    """All because executives thought a delay cost more than the risk — wide pull-back."""
    _gulf_top()
    Q.oil_rig((0, 0, 0), s=0.5)
    Q.stain((0.3, 0.3, 0.02), r=12.0, seed=4)
    Q.stain((6.0, 5.0, 0.021), r=5.0, seed=8)
    cam = lib.camera((0, -26, 26), (0, 3, 0), lens=35)
    lib.tag("DELAY  >  RISK ?", (0, -6, 5), cam, size=0.9)
    return "still"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(114, 127)}
