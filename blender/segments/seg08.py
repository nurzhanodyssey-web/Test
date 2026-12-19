"""Segment 8 — The Ship That Sank in 20 Minutes (the Vasa, Stockholm 1628), shots 85–99."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import hero
import lib
import props as P
from seg01 import _base, _ease
from seg03 import _grid


def _harbor(sky=True, sun=True):
    lib.reset("white")
    P.water()
    w = bpy.context.scene.world.node_tree
    cam_bg = [n for n in w.nodes if n.type == "BACKGROUND"][1]
    cam_bg.inputs[0].default_value = (0.55, 0.72, 0.9, 1)
    # distant shore strip
    P.rbox("Shore", (200, 6, 1.2), (0, 60, 0.3), (0.35, 0.42, 0.32), 0.0, rough=0.9)
    lib.key_light(energy=900, loc=(-5, -6, 9), size=6)
    if sun:
        bpy.ops.object.light_add(type="SUN")
        s = bpy.context.object
        s.data.energy = 3.0
        s.rotation_euler = (math.radians(45), 0, math.radians(-35))


def _king(loc=(-2.6, -1.5, 0), rot=-60, expr="angry"):
    J = hero.create(loc=loc, rot_z=math.radians(rot), name="King", outfit="royal", glasses=False)
    hero.expression(J, expr)
    P.crown((0, 0.0, 0.42), s=1.0, parent=J["head"])
    return J


def _dock():
    P.rbox("Dock", (14, 5, 0.3), (0, -3.5, 0.15), (0.55, 0.38, 0.2), 0.02, rough=0.8)


def shot_85(dur):
    _harbor()
    cam = lib.camera((0, -12, 2.5), (0, 20, 1.0), lens=35)
    lib.tag("STOCKHOLM · 1628", (0, -3, 2.6), cam, size=0.3)
    return "still"


def shot_86(dur):
    """The king points at his warship's hull."""
    _harbor()
    _dock()
    P.ship((1.5, 2.5, 0.55), s=0.9, decks=1, cannons=False)
    J = _king((-2.4, -2.6, 0.3), rot=-50, expr="grin")
    hero.pose(J, shoulder_L=(-80, -40, 0), elbow_L=(-5, 0, 0))
    lib.camera((-4.5, -9.0, 2.6), (0.2, 1.0, 1.6), lens=35)
    return "still"


def shot_87(dur):
    """Extra cannons, extra decks, extra everything."""
    _harbor()
    _dock()
    P.ship((1.0, 2.5, 0.55), s=0.9, decks=4, cannons=True)
    cam = lib.camera((-4.5, -9.5, 2.8), (0.5, 1.5, 2.0), lens=35)
    lib.tag("+ DECKS", (-1.6, 2.0, 4.1), cam, size=0.25)
    lib.tag("+ CANNONS", (2.9, 1.3, 1.6), cam, size=0.25)
    return "still"


def shot_88(dur):
    """A shipbuilder warns: too heavy on top."""
    _harbor()
    _dock()
    P.ship((1.0, 2.5, 0.55), s=0.9, decks=4)
    J = hero.create(loc=(-1.8, -2.6, 0.3), rot_z=math.radians(-30), name="Builder", outfit="casual", glasses=False)
    hero.expression(J, "worried")
    hero.pose(J, shoulder_R=(-20, 160, 0), elbow_R=(-20, 0, 0))
    cam = lib.camera((-4.0, -8.5, 2.2), (0, 0, 1.6), lens=35)
    P.warning_sign((-1.8, -2.6, 2.75), s=0.8)
    return "still"


def shot_89(dur):
    """He doesn't listen: the king turns away with a wave."""
    _harbor()
    _dock()
    P.ship((1.0, 2.5, 0.55), s=0.9, decks=4)
    J = _king((-2.2, -2.3, 0.3), rot=150, expr="angry")
    hero.pose(J, shoulder_R=(-10, 120, 0), elbow_R=(-60, 0, 0), head=(-10, 0, 0))
    B = hero.create(loc=(-0.6, -2.9, 0.3), rot_z=math.radians(-110), name="Builder", outfit="casual")
    hero.expression(B, "sad")
    lib.camera((-3.0, -8.5, 2.0), (-1.2, -2.0, 1.4), lens=40)
    return "still"


def shot_90(dur):
    _base("black")
    J = _king((0, 0, 0), rot=10, expr="flat")
    lib.spotlight_on((0, 0, 1.4), energy=1800, height=6, cone=28)
    cam = lib.camera((0.4, -5.0, 1.4), (0, 0, 1.15), lens=45)
    lib.tag("KING GUSTAV II ADOLF", (1.25, -0.2, 2.2), cam, size=0.16)
    return "still"


def shot_91(dur):
    """Not used to hearing 'no': crown glints, slow push-in."""
    _base("black", samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    J = _king((0, 0, 0), rot=10, expr="angry")
    hero.pose(J, head=(-10, 0, 0))
    lib.spotlight_on((0, 0, 1.4), energy=1800, height=6, cone=28)
    glint = P.glow_shell((0.08, -0.12, 2.15), 0.05, color=(1, 0.95, 0.8), strength=30, falloff=0.5)
    glint.scale = (0.01, 0.01, 0.01); glint.keyframe_insert("scale", frame=int(N * 0.5))
    glint.scale = (1.4, 1.4, 1.4); glint.keyframe_insert("scale", frame=int(N * 0.6))
    glint.scale = (0.01, 0.01, 0.01); glint.keyframe_insert("scale", frame=int(N * 0.72))
    cam = lib.camera((0.4, -5.0, 1.4), (0, 0, 1.2), lens=45)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.15, -2.6, 1.75)
    cam.keyframe_insert("location", frame=N)
    con = cam.constraints.new("TRACK_TO")
    tgt = bpy.data.objects.new("T", None)
    bpy.context.collection.objects.link(tgt)
    tgt.location = (0, 0, 1.6)
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    _ease(cam, None)
    return "anim"


def shot_92(dur):
    _harbor()
    P.ship((0, 4, 0.55), s=1.0, decks=4, rot=(0, 0, 15))
    lib.camera((-6, -9, 2.2), (0, 4, 2.0), lens=35)
    return "still"


def shot_93(dur):
    """It sails less than a mile: a short dotted line behind it."""
    _harbor()
    P.ship((2.0, 4, 0.55), s=1.0, decks=4, rot=(0, 0, 0))
    mat = lib.material("Wake", (1, 1, 1), emission=2)
    for i in range(10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(-2.0 - i * 0.7, 4, 0.05))
        bpy.context.object.data.materials.append(mat)
    cam = lib.camera((0, -10, 3.0), (0, 4, 1.5), lens=35)
    lib.tag("< 1 MILE", (-4.0, 3.5, 1.4), cam, size=0.3)
    return "still"


def shot_94(dur):
    """A gust of wind sweeps across toward the ship."""
    _harbor()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    ship = P.ship((2.0, 4, 0.55), s=1.0, decks=4)
    wind = P.wind_swirl((-9, 2.5, 3.0), s=1.3)
    wind.keyframe_insert("location", frame=1)
    wind.location = (1.0, 2.5, 3.0)
    wind.keyframe_insert("location", frame=N)
    ship.keyframe_insert("rotation_euler", frame=int(N * 0.6))
    ship.rotation_euler = (math.radians(12), 0, 0)
    ship.keyframe_insert("rotation_euler", frame=N)
    lib.camera((0, -10, 3.0), (0, 4, 1.8), lens=35)
    return "anim"


def shot_95(dur):
    """The most powerful warship in the world tips over."""
    _harbor()
    P.ship((2.0, 4, 0.3), s=1.0, decks=4, rot=(38, 0, 0))
    lib.camera((-2, -10, 2.6), (1.5, 4, 1.4), lens=35)
    return "still"


def shot_96(dur):
    """It sinks in the middle of the harbor; ripples spread."""
    _harbor()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    ship = P.ship((2.0, 4, 0.3), s=1.0, decks=4, rot=(38, 0, 0))
    ship.keyframe_insert("location", frame=1)
    ship.keyframe_insert("rotation_euler", frame=1)
    ship.location = (2.0, 4, -6.5)
    ship.rotation_euler = (math.radians(70), 0, math.radians(8))
    ship.keyframe_insert("location", frame=int(N * 0.8))
    ship.keyframe_insert("rotation_euler", frame=int(N * 0.8))
    for i, r in enumerate(P.ripples((2.0, 4, 0.02), n=4)):
        f0 = int(N * (0.3 + i * 0.12))
        r.scale = (0.1, 0.1, 1); r.keyframe_insert("scale", frame=f0)
        r.scale = (5.0, 5.0, 1); r.keyframe_insert("scale", frame=min(N, f0 + int(N * 0.5)))
    lib.camera((-2, -10, 2.6), (1.5, 4, 1.0), lens=35)
    return "anim"


def shot_97(dur):
    """In front of the entire city: silhouettes on the shore."""
    _harbor()
    random.seed(97)
    P.rbox("Quay", (30, 3, 0.6), (0, -3.5, 0.3), (0.5, 0.5, 0.52), 0.02)
    for i in range(34):
        P.silhouette((random.uniform(-9, 9), random.uniform(-4.6, -2.6), 0.6), rot_z=random.uniform(-20, 20),
                     seated=False, color=(0.1, 0.12, 0.16), name=f"C{i}")
    for i, r in enumerate(P.ripples((2.0, 12, 0.02), n=3)):
        r.scale = (2 + i * 1.5, 2 + i * 1.5, 1)
    lib.camera((0, -12, 2.2), (0, 8, 0.8), lens=35)
    return "still"


def shot_98(dur):
    """About 5% of Sweden's economy that year."""
    _grid()
    lib.block("Cost", 0.7, 0.7, 0.7, loc=(-1.8, 0, 0), color=lib.GREEN)
    lib.block("Economy", 2.8, 2.8, 2.8, loc=(1.2, 0.8, 0), color=(0.75, 0.8, 0.88))
    cam = lib.camera((0, -9.5, 2.2), (0, 0, 1.3), lens=38)
    lib.tag("5%", (-1.8, 0, 1.3), cam, size=0.3, plate=(0.15, 0.62, 0.22))
    lib.tag("SWEDEN'S ECONOMY", (1.2, 0.8, 3.4), cam, size=0.26)
    return "still"


def shot_99(dur):
    """333 years on the seabed: a faded wreck under deep blue."""
    lib.reset("black")
    w = bpy.context.scene.world.node_tree
    bgs = [n for n in w.nodes if n.type == "BACKGROUND"]
    bgs[1].inputs[0].default_value = (0.01, 0.05, 0.12, 1)
    bgs[0].inputs[0].default_value = (0.1, 0.3, 0.6, 1)
    bgs[0].inputs[1].default_value = 0.4
    P.rbox("Seabed", (200, 200, 0.2), (0, 0, -0.1), (0.25, 0.28, 0.25), 0.0, rough=1.0)
    s = P.ship((0, 3, 0.6), s=1.0, decks=4, cannons=False, rot=(25, 0, 20))
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name not in ("Seabed",):
            for i, m in enumerate(o.data.materials):
                if m and not m.name.startswith("Wreck"):
                    pass
    bpy.ops.object.light_add(type="SPOT", location=(0, 0, 12))
    L = bpy.context.object
    L.data.energy = 4000
    L.data.color = (0.5, 0.75, 1.0)
    L.data.spot_size = math.radians(50)
    lib.look_at(L, Vector((0, 3, 0)))
    cam = lib.camera((-3.0, -8.0, 2.0), (0, 3, 0.8), lens=35)
    lib.tag("333 YEARS", (2.6, 2.0, 3.2), cam, size=0.3, plate=(0.1, 0.3, 0.6))
    return "still"


SHOTS = {85: shot_85, 86: shot_86, 87: shot_87, 88: shot_88, 89: shot_89, 90: shot_90, 91: shot_91,
         92: shot_92, 93: shot_93, 94: shot_94, 95: shot_95, 96: shot_96, 97: shot_97, 98: shot_98,
         99: shot_99}
