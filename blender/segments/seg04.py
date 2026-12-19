"""Segment 4 — The Billion-Dollar 'No' (Blockbuster/Netflix, Excite/Google), shots 35–46."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
from seg01 import _base, _ease
from seg03 import _grid

NETFLIX_RED = (0.80, 0.05, 0.08)
BLOCKBUSTER_BLUE = (0.10, 0.22, 0.60)


def _big_word(text, color=(0.85, 0.05, 0.08), size=1.6):
    _base("black")
    font = lib.FONT_IMPACT if len(text) <= 3 else lib.FONT_BOLD
    t = lib.label(text, (0, 0, 1.3), size=size, color=color, font=font, depth=0.08)
    t.rotation_euler = (math.radians(90), 0, 0)
    t.data.materials[0] = lib.material(f"Word{color}", color, rough=0.3, spec=0.5, emission=0.4)
    lib.spotlight_on((0, 0, 1.3), energy=1500, height=6, cone=40)
    lib.key_light(energy=200, loc=(2, -4, 3), size=4)
    lib.camera((0, -6.5, 1.35), (0, 0, 1.3), lens=45)


def _meeting(left="casual", right="suit", left_expr="smile", right_expr="flat", left_tag=None, right_tag=None,
             names=("L", "R")):
    """Two people facing each other across a desk."""
    _base("white")
    P.desk((0, 0, 0), w=1.8, d=0.9)
    A = hero.create(loc=(-1.25, 0, 0), rot_z=math.radians(90), name=names[0], outfit=left, glasses=False)
    B = hero.create(loc=(1.25, 0, 0), rot_z=math.radians(-90), name=names[1], outfit=right, glasses=False)
    hero.expression(A, left_expr)
    hero.expression(B, right_expr)
    hero.pose(A, shoulder_L=(-30, -10, 0), elbow_L=(-40, 0, 0))
    hero.pose(B, shoulder_R=(-20, 10, 0), elbow_R=(-60, 0, 0))
    cam = lib.camera((0, -5.6, 1.7), (0, 0, 1.1), lens=40)
    if left_tag:
        lib.tag(left_tag[0], (-1.25, 0, 2.3), cam, size=0.2, plate=left_tag[1])
    if right_tag:
        lib.tag(right_tag[0], (1.25, 0, 2.3), cam, size=0.2, plate=right_tag[1])
    return A, B, cam


def shot_35(dur):
    """Reset: Max on the clean grid floor under the pale sky."""
    _grid()
    J = hero.create(rot_z=math.radians(10))
    hero.expression(J, "smile")
    hero.pose(J, shoulder_R=(-20, 40, 0), elbow_R=(-70, 0, 0))
    lib.camera((0.6, -7.5, 1.4), (0, 0, 1.2), lens=35)
    return "still"


def shot_36(dur):
    _big_word("NO")
    return "still"


def shot_37(dur):
    _meeting(left_tag=("NETFLIX", NETFLIX_RED), right_tag=("BLOCKBUSTER", BLOCKBUSTER_BLUE))
    return "still"


def shot_38(dur):
    A, B, cam = _meeting(left_tag=("NETFLIX", NETFLIX_RED), right_tag=("BLOCKBUSTER", BLOCKBUSTER_BLUE))
    lib.block("Offer", 0.35, 0.35, 0.35, loc=(0, 0, 0.765), color=lib.GREEN)
    lib.tag("$50M", (0, 0, 1.45), cam, size=0.2, plate=(0.15, 0.62, 0.22))
    return "still"


def shot_39(dur):
    """The CEO laughs, Netflix walks away, the offer gets pushed off the desk."""
    A, B, cam = _meeting(left_tag=None, right_tag=("BLOCKBUSTER", BLOCKBUSTER_BLUE), right_expr="grin")
    sc = bpy.context.scene
    sc.cycles.samples = 32
    N = round(dur * sc.render.fps)
    # laugh: head thrown back, shoulders bouncing
    for k, f in enumerate(range(1, N, 5)):
        tilt = -28 if k % 2 == 0 else -18
        hero.key_pose(B, f, head=(tilt, 0, 0), neck=(-10, 0, 0), shoulder_L=(-10, -20 - (k % 2) * 6, 0),
                      shoulder_R=(-35, 20, 0), elbow_R=(-50, 0, 0))
    # pushes the block with his right hand
    blk = lib.block("Offer", 0.35, 0.35, 0.35, loc=(0, 0, 0.765), color=lib.GREEN)
    t1, t2 = int(N * 0.35), int(N * 0.55)
    blk.keyframe_insert("location", frame=t1)
    blk.location = (-0.85, -0.1, blk.location.z)
    blk.keyframe_insert("location", frame=t2)
    blk.location = (-1.05, -0.35, 0.18)
    blk.rotation_euler = (0.6, 0.3, 0.9)
    blk.keyframe_insert("location", frame=t2 + 7)
    blk.keyframe_insert("rotation_euler", frame=t2 + 7)
    blk.rotation_euler = (0, 0, 0)
    blk.keyframe_insert("rotation_euler", frame=t2)
    # Netflix turns and walks out of frame
    hero.expression(A, "sad", frame=1)
    A["root"].keyframe_insert("rotation_euler", frame=int(N * 0.2))
    A["root"].rotation_euler.z = math.radians(-90)
    A["root"].keyframe_insert("rotation_euler", frame=int(N * 0.3))
    A["root"].keyframe_insert("location", frame=int(N * 0.3))
    A["root"].location.x = -4.5
    A["root"].keyframe_insert("location", frame=N)
    for k, f in enumerate(range(int(N * 0.3), N, 6)):
        sw = 25 if k % 2 == 0 else -25
        hero.key_pose(A, f, hip_L=(sw, 0, 0), hip_R=(-sw, 0, 0), shoulder_L=(-sw, -8, 0), shoulder_R=(sw, 8, 0),
                      knee_L=(max(0, -sw) + 10, 0, 0), knee_R=(max(0, sw) + 10, 0, 0))
    return "anim"


def shot_40(dur):
    """The same little block multiplies into a huge tower (x1000)."""
    _grid()
    J = hero.create(loc=(-1.6, 0.2, 0), rot_z=math.radians(-25))
    hero.expression(J, "shock")
    hero.pose(J, head=(-30, 0, 0), shoulder_L=(-25, -35, 0), shoulder_R=(-25, 35, 0))
    random.seed(40)
    for k in range(26):
        for i in range(3):
            for j in range(3):
                if random.random() < 0.93:
                    lib.block("Mul", 0.46, 0.46, 0.3, loc=(0.0 + i * 0.5, 0.5 + j * 0.5, k * 0.31),
                              color=lib.GREEN, bevel=0.03)
    cam = lib.camera((0.3, -19.0, 3.2), (0.3, 0, 4.4), lens=38)
    lib.tag("x1000", (0.5, 1.0, 8.75), cam, size=0.6, plate=(0.15, 0.62, 0.22))
    lib.tag("NETFLIX", (2.3, 0.4, 2.0), cam, size=0.28, plate=NETFLIX_RED)
    return "still"


def shot_41(dur):
    """One small store alone on the empty grid; slow pull back."""
    _grid()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    P.store((0, 0), s=0.8, sign="VIDEO")
    cam = lib.camera((0.5, -6.5, 1.8), (0, 0, 0.9), lens=35)
    cam.keyframe_insert("location", frame=1)
    cam.location = (2.0, -24.0, 6.5)
    cam.keyframe_insert("location", frame=N)
    con = cam.constraints.new("TRACK_TO")
    tgt = bpy.data.objects.new("T", None)
    bpy.context.collection.objects.link(tgt)
    tgt.location = (0, 0, 0.9)
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    _ease(cam, None)
    lib.tag("LAST STORE · OREGON", (0, 0.3, 2.6), cam, size=0.22, plate=BLOCKBUSTER_BLUE)
    return "anim"


def shot_42(dur):
    _big_word("NOT EVEN CLOSE", color=(1, 1, 1), size=0.8)
    return "still"


def _founders(expr="smile"):
    A, B, cam = _meeting(left="casual", right="suit", left_expr=expr,
                         left_tag=("GOOGLE", (0.20, 0.45, 0.85)), right_tag=("EXCITE", (0.45, 0.45, 0.5)),
                         names=("F1", "Ex"))
    F2 = hero.create(loc=(-2.0, 0.95, 0), rot_z=math.radians(60), name="F2", outfit="casual", glasses=True,
                     skin_tone=(0.95, 0.75, 0.62))
    hero.expression(F2, expr)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(-0.78, -0.12, 1.12))
    orb = bpy.context.object
    bpy.ops.object.shade_smooth()
    orb.data.materials.append(lib.material("Orb", (0.35, 0.65, 1.0), emission=5))
    hero.pose(A, shoulder_L=(-70, -20, 0), elbow_L=(-30, 0, 0))
    return A, B, cam, orb


def shot_43(dur):
    _founders()
    return "still"


def shot_44(dur):
    A, B, cam, orb = _founders()
    lib.block("Offer", 0.2, 0.2, 0.2, loc=(0.1, 0, 0.765), color=lib.GREEN)
    lib.tag("$750K", (0.1, 0, 1.35), cam, size=0.18, plate=(0.15, 0.62, 0.22))
    return "still"


def shot_45(dur):
    """Excite says no: a door slammed shut."""
    _base("black")
    P.door((0, 0), open_deg=0, s=1.0)
    mat = lib.material("Slam", (1, 1, 1), emission=4)
    for i, (x, z, a) in enumerate([(0.9, 1.7, -30), (1.0, 1.1, 0), (0.9, 0.5, 30), (-0.9, 1.7, 30),
                                   (-1.0, 1.1, 0), (-0.9, 0.5, -30)]):
        P.rbox("Line", (0.35, 0.02, 0.04), (x, -0.2, z), (1, 1, 1), 0.01, rot=(0, a, 0)).data.materials[0] = mat
    lib.spotlight_on((0, 0, 1.1), energy=1400, height=5, cone=35)
    cam = lib.camera((0, -5.2, 1.2), (0, 0, 1.15), lens=40)
    lib.tag("EXCITE: NO", (0, -0.3, 2.65), cam, size=0.2, plate=(0.45, 0.45, 0.5))
    return "still"


def shot_46(dur):
    """The little orb becomes a giant glowing sphere: $2T+."""
    _base("black")
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=2.2, location=(0, 1.5, 1.6))
    bpy.ops.object.shade_smooth()
    bpy.context.object.data.materials.append(lib.material("OrbBig", (0.35, 0.65, 1.0), emission=2.2))
    P.glow_shell((0, 1.5, 1.6), 2.5, color=(0.3, 0.6, 1.0), strength=1.5, falloff=3.5)
    f = lib.spotlight_on((-2.2, -1.2, 1.4), energy=400, height=2, cone=30)
    f.location = (-1.0, -4.5, 2.0)
    lib.look_at(f, (-2.2, -1.2, 1.3))
    J = hero.create(loc=(-2.2, -1.2, 0), rot_z=math.radians(-40))
    hero.expression(J, "shock")
    hero.pose(J, head=(-15, 0, 20), shoulder_L=(-25, -35, 0), shoulder_R=(-25, 35, 0))
    cam = lib.camera((0, -8.0, 1.6), (0, 0, 1.6), lens=35)
    lib.tag("$2 TRILLION+", (1.6, -1.2, 3.1), cam, size=0.4, plate=(0.15, 0.62, 0.22))
    return "still"


SHOTS = {35: shot_35, 36: shot_36, 37: shot_37, 38: shot_38, 39: shot_39, 40: shot_40, 41: shot_41,
         42: shot_42, 43: shot_43, 44: shot_44, 45: shot_45, 46: shot_46}
