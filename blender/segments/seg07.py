"""Segment 7 — The $16 Million Elbow (casino owner's Picasso, 2006), shots 72–84.
The painting is an abstract placeholder made of simple shapes, never a reproduction."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
from seg01 import _base, _ease
from seg02 import grow_tower
from seg03 import _grid


def _gallery(art=True):
    _base("white")
    sp = lib.spotlight_on((0, 0, 1.3), energy=1500, height=6, cone=32)
    sp.data.color = (1.0, 0.95, 0.85)
    canvas = None
    if art:
        root, canvas = P.abstract_art((0.6, 0.4, 0), s=1.0)
    return canvas


def _owner(loc=(-0.6, -0.1, 0), rot=-60, expr="grin"):
    J = hero.create(loc=loc, rot_z=math.radians(rot), name="Owner", outfit="suit", glasses=False)
    hero.expression(J, expr)
    return J


def shot_72(dur):
    _gallery(art=False)
    lib.camera((0, -6.0, 1.5), (0, 0, 1.1), lens=40)
    return "still"


def shot_73(dur):
    _gallery()
    lib.camera((0.4, -4.3, 1.45), (0.6, 0.4, 1.3), lens=40)
    return "still"


def shot_74(dur):
    """Handshake beside the painting."""
    _gallery()
    A = _owner((-1.55, -0.7, 0), rot=90)
    B = hero.create(loc=(-0.75, -0.7, 0), rot_z=math.radians(-90), name="Buyer", outfit="shirt", glasses=True)
    hero.expression(B, "smile")
    hero.pose(A, shoulder_L=(-60, 15, 0), elbow_L=(-20, 0, 0))
    hero.pose(B, shoulder_R=(-60, -15, 0), elbow_R=(-20, 0, 0))
    cam = lib.camera((-0.4, -5.6, 1.5), (-0.4, 0, 1.2), lens=40)
    lib.tag("2006", (-2.3, -0.6, 2.0), cam, size=0.2)
    return "still"


def shot_75(dur):
    _gallery()
    cam = lib.camera((0.2, -6.2, 1.8), (0.2, 0, 1.4), lens=38)
    lib.block("V139", 0.9, 0.9, 2.2, loc=(-1.3, 0.3, 0), color=lib.GREEN)
    lib.tag("$139M", (-1.3, 0.3, 2.75), cam, size=0.3, plate=(0.15, 0.62, 0.22))
    return "still"


def shot_76(dur):
    """Friends gather around the easel."""
    _gallery()
    _owner((-0.3, -0.6, 0), rot=-30)
    random.seed(76)
    for i, (x, y, r) in enumerate([(-1.4, -0.3, -70), (-1.0, -1.4, -20), (1.6, -0.9, 60), (0.6, -1.6, 10)]):
        J = hero.create(loc=(x, y, 0), rot_z=math.radians(r + 180 if False else r), name=f"Fr{i}",
                        outfit=random.choice(["casual", "shirt"]), glasses=i % 2 == 0)
        hero.expression(J, "smile")
    lib.camera((0.2, -6.0, 2.2), (0.1, 0, 1.1), lens=35)
    return "still"


def _gesture(J, elbow_out=True):
    hero.pose(J, shoulder_L=(-20, -95, 0), elbow_L=(-100, 0, 0), shoulder_R=(-60, 40, 0), elbow_R=(-10, 0, 0),
              head=(0, 0, -25))


def shot_77(dur):
    _gallery()
    J = _owner((-0.15, -0.35, 0), rot=-10)
    _gesture(J)
    lib.camera((-0.6, -4.2, 1.6), (0.0, 0, 1.4), lens=40)
    return "still"


def shot_78(dur):
    """Standing a little too close: his elbow right by the canvas."""
    _gallery()
    J = _owner((0.05, -0.05, 0), rot=-10)
    _gesture(J)
    cam = lib.camera((-1.6, -2.6, 1.55), (0.35, 0.1, 1.35), lens=50)
    return "still"


def shot_79(dur):
    """The elbow goes through: a tear rips across, flash of light."""
    canvas = _gallery()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    J = _owner((0.05, -0.05, 0), rot=-10)
    _gesture(J)
    t0 = int(N * 0.2)
    hero.key_pose(J, 1, shoulder_L=(-20, -95, 0), elbow_L=(-100, 0, 0))
    hero.key_pose(J, t0, shoulder_L=(-20, -95, 0), elbow_L=(-100, 0, 0))
    hero.key_pose(J, t0 + 4, shoulder_L=(10, -105, 0), elbow_L=(-120, 0, 0))
    hero.expression(J, "grin", frame=1)
    hero.expression(J, "shock", frame=t0 + 5)
    tear = P.rbox("Tear", (0.5, 0.03, 0.035), (-0.2, -0.015, 0.05), (0.05, 0.03, 0.02), 0.005, parent=canvas,
                  rot=(0, 18, 0))
    tear.scale = (0.01, 1, 1); tear.keyframe_insert("scale", frame=t0 + 2)
    tear.scale = (1, 1, 1); tear.keyframe_insert("scale", frame=t0 + 7)
    bpy.ops.object.light_add(type="POINT", location=(0.4, -0.4, 1.4))
    L = bpy.context.object
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=t0 + 1)
    L.data.energy = 1500; L.data.keyframe_insert("energy", frame=t0 + 3)
    L.data.energy = 0; L.data.keyframe_insert("energy", frame=t0 + 12)
    lib.camera((-1.6, -2.6, 1.55), (0.35, 0.1, 1.35), lens=50)
    return "anim"


def shot_80(dur):
    """Close-up of the tear, '6 inches'."""
    canvas = _gallery()
    tear = P.rbox("Tear", (0.5, 0.03, 0.035), (-0.2, -0.015, 0.05), (0.05, 0.03, 0.02), 0.005, parent=canvas,
                  rot=(0, 18, 0))
    cam = lib.camera((0.45, -1.6, 1.4), (0.45, 0.35, 1.35), lens=55)
    lib.tag("6 INCHES", (0.65, 0.1, 1.6), cam, size=0.07, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_81(dur):
    """The sale collapses: the $139M block in pieces."""
    _grid()
    random.seed(81)
    for i in range(40):
        s = random.uniform(0.14, 0.3)
        b = lib.block("Piece", s, s, s, loc=(random.gauss(0, 0.8), random.gauss(0, 0.5), 0), color=lib.GREEN,
                      bevel=0.02)
        b.rotation_euler = (0, 0, random.uniform(0, 3))
    cam = lib.camera((0.3, -6.0, 2.4), (0, 0, 0.5), lens=40)
    lib.tag("$139M", (0, 0, 1.25), cam, size=0.3, plate=(0.15, 0.62, 0.22))
    lib.tag("SALE OFF", (1.6, 0.2, 0.95), cam, size=0.18, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_82(dur):
    """Years of restoration: the seam glows gold."""
    canvas = _gallery()
    seam = P.rbox("Seam", (0.5, 0.03, 0.012), (-0.2, -0.016, 0.05), (1.0, 0.8, 0.3), 0.004, parent=canvas,
                  rot=(0, 18, 0), emission=6)
    cam = lib.camera((0.45, -2.2, 1.4), (0.55, 0.35, 1.3), lens=50)
    lib.tag("RESTORED", (1.0, 0.1, 1.72), cam, size=0.09, plate=(0.15, 0.62, 0.22))
    return "still"


def shot_83(dur):
    return grow_tower(dur, "$155M", height=4.2, color=lib.GREEN)


def shot_84(dur):
    """A $16 million typo, made with an elbow."""
    _gallery(art=False)
    J = _owner((0, 0, 0), rot=0, expr="worried")
    hero.pose(J, shoulder_L=(-20, -95, 0), elbow_L=(-110, 0, 0))
    cam = lib.camera((0.5, -3.2, 1.55), (0.25, 0, 1.4), lens=50)
    lib.tag("+$16M", (0.75, -0.2, 1.95), cam, size=0.16, plate=(0.15, 0.62, 0.22))
    return "still"


SHOTS = {72: shot_72, 73: shot_73, 74: shot_74, 75: shot_75, 76: shot_76, 77: shot_77, 78: shot_78,
         79: shot_79, 80: shot_80, 81: shot_81, 82: shot_82, 83: shot_83, 84: shot_84}
