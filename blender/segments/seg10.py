"""Segment 10 — The Warning They Ignored (Deepwater Horizon, 2010), shots 114–126."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
import props3 as R
from seg01 import _base, red_x


def _ocean(samples=64, sky=(0.42, 0.6, 0.82), N=None, dusk=False, cloud_n=8):
    lib.reset("white", samples=24 if N else samples)
    wt = P.water(color=(0.03, 0.17, 0.38))
    b = wt.data.materials[0].node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.3
    w = bpy.context.scene.world.node_tree
    bgs = [n for n in w.nodes if n.type == "BACKGROUND"]
    bgs[1].inputs[0].default_value = (*lib.srgb(sky), 1)
    bgs[0].inputs[0].default_value = (0.55, 0.68, 0.9, 1)
    if dusk:
        R.sky_gradient(top=(0.16, 0.2, 0.38), horizon=(0.95, 0.55, 0.35))
    else:
        R.sky_gradient(top=(0.25, 0.47, 0.82), horizon=(0.78, 0.88, 0.97))
    if cloud_n:
        R.clouds(n=cloud_n, seed=7, N=N, y=(50, 90), z=(8, 18), dark=dusk)
    if N:
        R.animate_water(wt, N, speed=(0.8, 0.3), strength=0.5)
    lib.key_light(energy=900, loc=(-6, -8, 12), size=8)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.0
    s.rotation_euler = (math.radians(50), 0, math.radians(-35))
    return wt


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
    """Warning signs flashing all over the rig, dusk, supply ship passing."""
    N = R.nframes(dur)
    _ocean(sky=(0.22, 0.3, 0.45), N=N, dusk=True)
    root, lamps = Q.oil_rig((0, 8, 0), s=1.0)
    for i, l in enumerate(lamps):
        R.flicker(l, N, period_f=8 + i % 3 * 2)
    sup = R.supply_ship((-14, 22, 0), s=0.8)
    sup.keyframe_insert("location", index=0, frame=1)
    sup.location.x = -9
    sup.keyframe_insert("location", index=0, frame=N)
    R.gulls(3, N, seed=5, area=((-8, 6), (4, 12), (6, 9)))
    cam = lib.camera((-6.5, -7, 3.6), (0.3, 8, 4.0), lens=38)
    R.drift(cam, N, (0.6, 1.2, 0.2))
    sign = P.warning_sign((-2.3, 6.5, 6.0), s=0.8)
    R.sine_keys(sign, "location", 2, sign.location.z, 0.12, 10, N)
    lib.tag("DEEPWATER HORIZON", (3.4, 6.4, 6.2), cam, size=0.3)
    return "anim"


def shot_116(dur):
    """Pressure tests come back wrong: gauge needle in the red."""
    _base("white")
    cam = lib.camera((0, -6.5, 1.6), (0, 0, 1.6), lens=45)
    Q.gauge((0, 0, 1.6), angle=95, s=1.6)
    lib.tag("PRESSURE TEST", (0, -0.3, 3.0), cam, size=0.28, plate=(0.80, 0.04, 0.10))
    return "still"


def _deck(N):
    wt = _ocean(N=N, cloud_n=6)
    wt.location.z = -2.5  # the sea is far below the deck
    sock = R.rig_deck_set()
    R.wave_flag(sock, N, amp=20, period_f=20)
    R.supply_ship((-18, 40, 0), s=1.0)
    return sock


def shot_117(dur):
    """Workers raise concerns."""
    N = R.nframes(dur)
    _deck(N)
    A = hero.create(loc=(-1.6, 0, 0), rot_z=math.radians(35), name="W1", outfit="casual", glasses=False)
    _hardhat(A)
    hero.expression(A, "worried")
    for f, a in ((1, 150), (int(N * 0.3), 168), (int(N * 0.6), 150), (N, 165)):
        hero.key_pose(A, f, shoulder_R=(-20, a, 0), elbow_R=(-20, 0, 0))
    B = hero.create(loc=(-0.3, 0.4, 0), rot_z=math.radians(10), name="W2", outfit="casual", glasses=True)
    _hardhat(B, (0.95, 0.45, 0.1))
    hero.expression(B, "worried")
    hero.key_pose(B, 1, head=(0, 0, 0))
    hero.key_pose(B, N, head=(0, 0, 18))
    cam = lib.camera((-0.8, -7.0, 1.8), (-0.6, 0, 1.45), lens=40)
    R.drift(cam, N, (0.4, 0.7, 0.0))
    sign = P.warning_sign((-1.6, 0, 2.7), s=0.6)
    R.sine_keys(sign, "location", 2, sign.location.z, 0.05, 12, N)
    return "anim"


def shot_118(dur):
    """Management decides the warnings aren't worth the delay."""
    N = R.nframes(dur)
    _deck(N)
    M = hero.create(loc=(0.6, 0, 0), rot_z=math.radians(-15), name="Boss", outfit="suit", glasses=False)
    hero.expression(M, "flat")
    hero.key_pose(M, 1, shoulder_L=(-10, -20, 0), elbow_L=(-10, 0, 0), head=(0, 0, 0))
    hero.key_pose(M, int(N * 0.35), shoulder_L=(-70, -60, 0), elbow_L=(-30, 0, 0), head=(0, 0, 15))
    hero.key_pose(M, N, shoulder_L=(-72, -62, 0), elbow_L=(-30, 0, 0), head=(0, 0, 18))
    A = hero.create(loc=(-1.4, 0.2, 0), rot_z=math.radians(30), name="W1", outfit="casual", glasses=False)
    _hardhat(A)
    hero.expression(A, "sad")
    w = P.warning_sign((-0.3, -0.3, 2.2), s=0.6)
    w.keyframe_insert("location", frame=1)
    w.keyframe_insert("rotation_euler", frame=1)
    w.location = (-0.3, -0.3, 0.9)
    w.rotation_euler = (math.radians(90), math.radians(-55), 0)
    w.keyframe_insert("location", frame=int(N * 0.45))
    w.keyframe_insert("rotation_euler", frame=int(N * 0.45))
    cam = lib.camera((-0.4, -7.0, 1.8), (-0.3, 0, 1.35), lens=40)
    R.drift(cam, N, (0.0, 0.8, 0.0))
    lib.tag("NOT WORTH THE DELAY", (1.3, 0, 2.45), cam, size=0.22)
    return "anim"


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
    N = R.nframes(dur)
    _ocean(sky=(0.22, 0.3, 0.45), N=N, dusk=True)
    root, lamps = Q.oil_rig((0, 8, 0), s=1.0)
    for l in lamps:
        R.flicker(l, N, period_f=6)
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


def _gulf_top(samples=64, N=None):
    _ocean(samples=samples, sky=(0.35, 0.5, 0.7), N=N, cloud_n=0)


def _skimmers(N, n=4, r=7.0, seed=2):
    """small orange response boats circling the slick"""
    random.seed(seed)
    for i in range(n):
        piv = Q._empty(f"Orbit{i}", (0.3, 0.3, 0.05))
        b = Q._empty(f"Skim{i}", (r * random.uniform(0.8, 1.1), 0, 0))
        b.parent = piv
        P.rbox("SkimHull", (0.9, 0.35, 0.22), (0, 0, 0.1), (0.98, 0.45, 0.08), 0.08, parent=b)
        P.rbox("SkimCab", (0.3, 0.25, 0.2), (-0.15, 0, 0.3), (0.95, 0.95, 0.95), 0.03, parent=b)
        b.rotation_euler.z = math.radians(90)
        piv.rotation_euler.z = random.uniform(0, 6.28)
        piv.keyframe_insert("rotation_euler", index=2, frame=1)
        piv.rotation_euler.z += random.choice((-1, 1)) * random.uniform(0.35, 0.6)
        piv.keyframe_insert("rotation_euler", index=2, frame=N)


def shot_122(dur):
    """For 87 days, oil pours: the stain spreads."""
    N = R.nframes(dur)
    _gulf_top(N=N)
    root, lamps = Q.oil_rig((0, 0, 0), s=0.5)
    st = Q.stain((0.3, 0.3, 0.02), r=0.5, seed=4)
    st.keyframe_insert("scale", frame=1)
    st.scale = (6.0, 6.0, 1)
    st.keyframe_insert("scale", frame=N)
    _skimmers(N, r=5.0)
    cam = lib.camera((0, -14, 14), (0, 1, 0), lens=35)
    R.drift(cam, N, (0.0, -2.0, 2.0))
    lib.tag("87 DAYS", (-4.5, -2, 2.6), cam, size=0.45)
    return "anim"


def shot_123(dur):
    """Non-stop: failed attempts pop up around the rig."""
    N = R.nframes(dur)
    _gulf_top(N=N)
    Q.oil_rig((0, 0, 0), s=0.5)
    Q.stain((0.3, 0.3, 0.02), r=6.5, seed=4)
    _skimmers(N, r=7.5, seed=3)
    for i, (x, y) in enumerate(((-2.2, -1.6), (2.4, -1.2), (-1.0, 2.6))):
        e = Q._empty(f"XP{i}", (x, y, 1.2))
        red_x(e, (0, 0, 0), size=0.55)
        e.rotation_euler = (math.radians(-35), 0, 0)
        f = 1 + int(i * N * 0.25)
        e.scale = (0.01, 0.01, 0.01); e.keyframe_insert("scale", frame=f)
        e.scale = (1.2, 1.2, 1.2); e.keyframe_insert("scale", frame=f + 4)
        e.scale = (1, 1, 1); e.keyframe_insert("scale", frame=f + 7)
    cam = lib.camera((0, -14, 14), (0, 1, 0), lens=35)
    R.drift(cam, N, (0.8, 0.6, -0.6))
    lib.tag("NON-STOP", (-4.5, -2, 2.6), cam, size=0.45, plate=(0.80, 0.04, 0.10))
    return "anim"


def shot_124(dur):
    """$65 billion: the crimson block rises beside the slick."""
    N = R.nframes(dur)
    _gulf_top(N=N)
    Q.oil_rig((-1.5, 2, 0), s=0.5)
    Q.stain((-1.0, 2.5, 0.02), r=6.0, seed=4)
    _skimmers(N, r=6.5, seed=4)
    blk = lib.block("Val", 2.2, 2.2, 6.0, loc=(5.0, 0.5, 0), color=lib.CRIMSON)
    blk.scale.z = 0.02; blk.keyframe_insert("scale", index=2, frame=1)
    blk.scale.z = 1.06; blk.keyframe_insert("scale", index=2, frame=max(3, int(N * 0.45)))
    blk.scale.z = 1.0; blk.keyframe_insert("scale", index=2, frame=max(5, int(N * 0.55)))
    cam = lib.camera((0.5, -18, 7.0), (1.5, 1, 3.3), lens=35)
    R.drift(cam, N, (0.8, 1.5, 0.2))
    tg = lib.tag("$65B", (5.0, 0.5, 6.9), cam, size=0.75, plate=(0.80, 0.04, 0.10))
    return "anim"


def shot_125(dur):
    """Cleanup, fines, settlements: three tags slap on one by one."""
    N = R.nframes(dur)
    _gulf_top(N=N)
    Q.stain((-1.0, 2.5, 0.02), r=6.0, seed=4)
    _skimmers(N, r=6.5, seed=5)
    lib.block("Val", 2.2, 2.2, 6.0, loc=(5.0, 0.5, 0), color=lib.CRIMSON)
    cam = lib.camera((0.5, -18, 7.0), (1.5, 1, 3.3), lens=35)
    lib.tag("$65B", (5.0, 0.5, 6.9), cam, size=0.75, plate=(0.80, 0.04, 0.10))
    for i, t in enumerate(("CLEANUP", "FINES", "SETTLEMENTS")):
        tg = lib.tag(t, (1.2, -0.5, 5.0 - i * 1.0), cam, size=0.36)
        f = 1 + int(i * N * 0.22)
        tg.scale = (0.01, 0.01, 0.01); tg.keyframe_insert("scale", frame=f)
        tg.scale = (1.15, 1.15, 1.15); tg.keyframe_insert("scale", frame=f + 4)
        tg.scale = (1, 1, 1); tg.keyframe_insert("scale", frame=f + 7)
    return "anim"


def shot_126(dur):
    """All because executives thought a delay cost more than the risk — wide pull-back."""
    N = R.nframes(dur)
    _gulf_top(N=N)
    Q.oil_rig((0, 0, 0), s=0.5)
    Q.stain((0.3, 0.3, 0.02), r=12.0, seed=4)
    Q.stain((6.0, 5.0, 0.021), r=5.0, seed=8)
    _skimmers(N, n=6, r=13.0, seed=6)
    cam = lib.camera((0, -14, 14), (0, 3, 0), lens=35)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0, -26, 26)
    cam.keyframe_insert("location", frame=N)
    lib.tag("DELAY  >  RISK ?", (0, -6, 5), cam, size=0.9)
    return "anim"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(114, 127)}
