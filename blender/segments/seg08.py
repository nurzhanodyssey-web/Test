"""Segment 8 — The Ship That Sank in 20 Minutes (the Vasa, Stockholm 1628), shots 85–99."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import hero
import lib
import props as P
import props3 as R
from seg01 import _base, _ease
from seg03 import _grid


def _harbor(sky=True, sun=True, N=None, city=True, boats=3, birds=4, seed=1):
    """1628 Stockholm harbour: gradient sky with clouds, moving water, the town across the water,
    rowboats and gulls. With N set, everything moves."""
    lib.reset("white", samples=24 if N else 64)
    water = P.water()
    w = bpy.context.scene.world.node_tree
    cam_bg = [n for n in w.nodes if n.type == "BACKGROUND"][1]
    cam_bg.inputs[0].default_value = (0.55, 0.72, 0.9, 1)
    R.sky_gradient()
    if city:
        R.stockholm_skyline(y0=46)
    R.clouds(n=8, seed=seed, N=N)
    lib.key_light(energy=900, loc=(-5, -6, 9), size=6)
    if sun:
        bpy.ops.object.light_add(type="SUN")
        s = bpy.context.object
        s.data.energy = 3.0
        s.rotation_euler = (math.radians(45), 0, math.radians(-35))
    if N:
        R.animate_water(water, N)
        if boats:
            R.rowboats(boats, N, seed=seed + 4, area=((-14, 14), (14, 34)))
        if birds:
            R.gulls(birds, N, seed=seed + 2)
    return water


def _king(loc=(-2.6, -1.5, 0), rot=-60, expr="angry"):
    J = hero.create(loc=loc, rot_z=math.radians(rot), name="King", outfit="royal", glasses=False)
    hero.expression(J, expr)
    P.crown((0, 0.0, 0.42), s=1.0, parent=J["head"])
    return J


def _dock():
    P.rbox("Dock", (14, 5, 0.3), (0, -3.5, 0.15), (0.55, 0.38, 0.2), 0.02, rough=0.8)
    for k in range(28):
        P.rbox("Plank", (0.03, 5.0, 0.02), (-6.75 + k * 0.5, -3.5, 0.305), (0.38, 0.25, 0.12), 0.0)
    R.dock_clutter(y=-3.5)


def _vasa(loc, s=0.9, decks=4, cannons=True, rot=(0, 0, 0), N=None, bob=True):
    ship = P.ship(loc, s=s, decks=decks, cannons=cannons, rot=rot)
    flags = R.ship_details(ship, decks=decks, cannons=cannons)
    if N:
        for i, f in enumerate(flags):
            R.wave_flag(f, N, amp=14, phase=i * 1.3)
        if bob:
            R.bob(ship, N, rot=1.2, z=0.04)
    return ship


def shot_85(dur):
    N = R.nframes(dur)
    _harbor(N=N)
    _vasa((2.0, 8, 0.55), s=1.0, N=N)
    cam = lib.camera((0, -12, 2.5), (0, 20, 1.5), lens=35)
    R.drift(cam, N, (0.8, 1.0, 0.1))
    lib.tag("STOCKHOLM · 1628", (-2.5, -3, 2.6), cam, size=0.3)
    return "anim"


def shot_86(dur):
    """The king points proudly at his warship."""
    N = R.nframes(dur)
    _harbor(N=N)
    _dock()
    _vasa((1.5, 2.5, 0.55), s=0.9, decks=1, cannons=False, N=N)
    J = _king((-2.4, -2.6, 0.3), rot=-50, expr="grin")
    hero.key_pose(J, 1, shoulder_L=(-40, -20, 0), elbow_L=(-20, 0, 0))
    hero.key_pose(J, int(N * 0.3), shoulder_L=(-85, -40, 0), elbow_L=(-5, 0, 0))
    hero.key_pose(J, N, shoulder_L=(-80, -40, 0), elbow_L=(-8, 0, 0))
    cam = lib.camera((-4.5, -9.0, 2.6), (0.2, 1.0, 1.6), lens=35)
    R.drift(cam, N, (0.7, 0.9, 0.0))
    return "anim"


def shot_87(dur):
    """Extra cannons, extra decks, extra everything: decks stack up one by one."""
    N = R.nframes(dur)
    _harbor(N=N)
    _dock()
    ship = _vasa((1.0, 2.5, 0.55), s=0.9, decks=4, cannons=True, N=N)
    parts = sorted([o for o in ship.children if o.name.startswith("Castle")], key=lambda o: o.location.z)
    for i, o in enumerate(parts):  # each deck (block + its gold trim) drops in, one after another
        z = o.location.z
        f = 1 + int((i // 2) * N * 0.14)
        o.location.z = z + 3.0
        o.keyframe_insert("location", index=2, frame=f)
        o.location.z = z
        o.keyframe_insert("location", index=2, frame=f + 6)
    cam = lib.camera((-4.5, -9.5, 2.8), (0.5, 1.5, 2.0), lens=35)
    R.drift(cam, N, (-0.6, 0.8, 0.2))
    lib.tag("+ DECKS", (-1.6, 2.0, 4.1), cam, size=0.25)
    lib.tag("+ CANNONS", (2.9, 1.3, 1.6), cam, size=0.25)
    return "anim"


def shot_88(dur):
    """A shipbuilder warns: too heavy on top."""
    N = R.nframes(dur)
    _harbor(N=N)
    _dock()
    _vasa((1.0, 2.5, 0.55), s=0.9, decks=4, N=N)
    J = hero.create(loc=(-1.8, -2.6, 0.3), rot_z=math.radians(-30), name="Builder", outfit="casual", glasses=False)
    hero.expression(J, "worried")
    for f, a in ((1, 150), (int(N * 0.25), 168), (int(N * 0.5), 150), (int(N * 0.75), 168), (N, 155)):
        hero.key_pose(J, f, shoulder_R=(-20, a, 0), elbow_R=(-20, 0, 0))
    cam = lib.camera((-4.0, -8.5, 2.2), (0, 0, 1.6), lens=35)
    R.drift(cam, N, (0.5, 0.6, 0.0))
    sign = P.warning_sign((-1.8, -2.6, 2.75), s=0.8)
    R.sine_keys(sign, "location", 2, sign.location.z, 0.06, 12, N)
    return "anim"


def shot_89(dur):
    """He doesn't listen: the king turns away with a wave."""
    N = R.nframes(dur)
    _harbor(N=N)
    _dock()
    _vasa((1.0, 2.5, 0.55), s=0.9, decks=4, N=N)
    J = _king((-2.2, -2.3, 0.3), rot=60, expr="angry")
    J["root"].keyframe_insert("rotation_euler", index=2, frame=1)
    J["root"].rotation_euler.z = math.radians(150)
    J["root"].keyframe_insert("rotation_euler", index=2, frame=max(2, int(N * 0.45)))
    hero.key_pose(J, 1, shoulder_R=(-10, 40, 0), elbow_R=(-20, 0, 0), head=(0, 0, 0))
    hero.key_pose(J, N, shoulder_R=(-10, 120, 0), elbow_R=(-60, 0, 0), head=(-10, 0, 0))
    B = hero.create(loc=(-0.6, -2.9, 0.3), rot_z=math.radians(-110), name="Builder", outfit="casual")
    hero.expression(B, "sad")
    cam = lib.camera((-3.0, -8.5, 2.0), (-1.2, -2.0, 1.4), lens=40)
    R.drift(cam, N, (0.3, 0.5, 0.0))
    return "anim"


def _throne(N=None):
    _base("black", samples=24 if N else 64)
    bpy.data.objects.remove(bpy.data.objects["Floor"]) if "Floor" in bpy.data.objects else None
    R.royal_backdrop()
    bpy.ops.object.light_add(type="AREA", location=(-3, -2, 5))
    a = bpy.context.object
    a.data.energy = 600
    a.data.size = 4
    a.data.color = (1.0, 0.85, 0.65)
    lib.look_at(a, Vector((0, 2.5, 3)))


def shot_90(dur):
    N = R.nframes(dur)
    _throne(N)
    J = _king((0, 0, 0), rot=10, expr="flat")
    hero.key_pose(J, 1, head=(0, 0, -8))
    hero.key_pose(J, N, head=(-6, 0, 6))
    lib.spotlight_on((0, 0, 1.4), energy=1500, height=6, cone=28)
    cam = lib.camera((0.4, -5.0, 1.4), (0, 0, 1.15), lens=45)
    R.drift(cam, N, (0.0, 0.6, 0.05))
    lib.tag("KING GUSTAV II ADOLF", (1.1, -0.2, 1.85), cam, size=0.15)
    return "anim"


def shot_91(dur):
    """Not used to hearing 'no': crown glints, slow push-in."""
    N = R.nframes(dur)
    _throne(N)
    J = _king((0, 0, 0), rot=10, expr="angry")
    hero.pose(J, head=(-10, 0, 0))
    lib.spotlight_on((0, 0, 1.4), energy=1500, height=6, cone=28)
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
    """The ship launches: it glides out with flags flying, crowds of boats around."""
    N = R.nframes(dur)
    _harbor(N=N, boats=5)
    ship = _vasa((-1.5, 4, 0.55), s=1.0, decks=4, rot=(0, 0, 15), N=N)
    ship.keyframe_insert("location", index=0, frame=1)
    ship.location.x += 2.2
    ship.keyframe_insert("location", index=0, frame=N)
    cam = lib.camera((-6, -9, 2.2), (0, 4, 2.0), lens=35)
    R.drift(cam, N, (1.5, 0.0, 0.0))
    return "anim"


def shot_93(dur):
    """It sails less than a mile: the wake dots appear behind it."""
    N = R.nframes(dur)
    _harbor(N=N)
    ship = _vasa((0.5, 4, 0.55), s=1.0, decks=4, N=N)
    ship.keyframe_insert("location", index=0, frame=1)
    ship.location.x = 2.5
    ship.keyframe_insert("location", index=0, frame=N)
    mat = lib.material("Wake", (1, 1, 1), emission=2)
    for i in range(10):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.12, location=(-2.0 - i * 0.7, 4, 0.05))
        o = bpy.context.object
        o.data.materials.append(mat)
        f = max(1, int(N * (1 - i / 10)))
        o.scale = (0.01, 0.01, 0.01); o.keyframe_insert("scale", frame=max(1, f - 4))
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f)
    cam = lib.camera((0, -10, 3.0), (0, 4, 1.5), lens=35)
    R.drift(cam, N, (0.8, 0.0, 0.0))
    lib.tag("< 1 MILE", (-4.0, 3.5, 1.4), cam, size=0.3)
    return "anim"


def shot_94(dur):
    """A gust of wind sweeps across toward the ship."""
    N = R.nframes(dur)
    _harbor(N=N, boats=2, birds=2)
    ship = _vasa((2.0, 4, 0.55), s=1.0, decks=4, N=N, bob=False)
    wind = P.wind_swirl((-9, 2.5, 3.0), s=1.3)
    wind.keyframe_insert("location", frame=1)
    wind.location = (1.0, 2.5, 3.0)
    wind.keyframe_insert("location", frame=N)
    ship.keyframe_insert("rotation_euler", frame=int(N * 0.6))
    ship.rotation_euler = (math.radians(12), 0, 0)
    ship.keyframe_insert("rotation_euler", frame=N)
    cam = lib.camera((0, -10, 3.0), (0, 4, 1.8), lens=35)
    R.drift(cam, N, (0.4, 0.3, 0.0))
    return "anim"


def shot_95(dur):
    """The most powerful warship in the world tips over."""
    N = R.nframes(dur)
    _harbor(N=N, boats=2, birds=2)
    ship = _vasa((2.0, 4, 0.5), s=1.0, decks=4, rot=(12, 0, 0), N=N, bob=False)
    ship.keyframe_insert("rotation_euler", index=0, frame=1)
    ship.keyframe_insert("location", index=2, frame=1)
    ship.rotation_euler.x = math.radians(40)
    ship.location.z = 0.25
    ship.keyframe_insert("rotation_euler", index=0, frame=N)
    ship.keyframe_insert("location", index=2, frame=N)
    for i, r in enumerate(P.ripples((2.0, 4, 0.02), n=3)):
        f0 = int(N * (0.2 + i * 0.2))
        r.scale = (0.3, 0.3, 1); r.keyframe_insert("scale", frame=f0)
        r.scale = (3.5, 3.5, 1); r.keyframe_insert("scale", frame=min(N, f0 + int(N * 0.6)))
    cam = lib.camera((-2, -10, 2.6), (1.5, 4, 1.4), lens=35)
    cam.keyframe_insert("location", frame=1)
    for f in range(int(N * 0.3), N, 3):  # small shake as she goes over
        cam.location = (-2 + random.uniform(-0.05, 0.05), -10 + random.uniform(-0.05, 0.05), 2.6 + random.uniform(-0.04, 0.04))
        cam.keyframe_insert("location", frame=f)
    return "anim"


def shot_96(dur):
    """It sinks in the middle of the harbor; ripples spread."""
    N = R.nframes(dur)
    _harbor(N=N, boats=3, birds=2)
    ship = _vasa((2.0, 4, 0.3), s=1.0, decks=4, rot=(38, 0, 0), N=N, bob=False)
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
    cam = lib.camera((-2, -10, 2.6), (1.5, 4, 1.0), lens=35)
    R.drift(cam, N, (0.0, 0.8, 0.0))
    return "anim"


def shot_97(dur):
    """In front of the entire city: the crowd on the quay, ripples where she went down."""
    N = R.nframes(dur)
    _harbor(N=N, boats=4, birds=3)
    random.seed(97)
    P.rbox("Quay", (30, 3, 0.6), (0, -3.5, 0.3), (0.5, 0.5, 0.52), 0.02)
    for i in range(40):
        sil = P.silhouette((random.uniform(-9, 9), random.uniform(-4.6, -2.6), 0.6), rot_z=random.uniform(-20, 20),
                           seated=False, color=random.choice([(0.1, 0.12, 0.16), (0.25, 0.12, 0.1), (0.12, 0.16, 0.25)]),
                           name=f"C{i}")
        R.sine_keys(sil, "rotation_euler", 1, 0.0, math.radians(4), random.uniform(20, 40), N, random.uniform(0, 6), step=6)
    for i, r in enumerate(P.ripples((2.0, 12, 0.02), n=3)):
        r.scale = (2 + i * 1.5, 2 + i * 1.5, 1)
        r.keyframe_insert("scale", frame=1)
        r.scale = (3.5 + i * 1.5, 3.5 + i * 1.5, 1)
        r.keyframe_insert("scale", frame=N)
    cam = lib.camera((0, -12, 2.2), (0, 8, 0.8), lens=35)
    R.drift(cam, N, (0.0, 1.2, 0.1))
    return "anim"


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
    N = R.nframes(dur)
    bpy.context.scene.cycles.samples = 24
    random.seed(99)
    mat = lib.material("Mote", (0.7, 0.85, 1.0), emission=1.5)
    for i in range(40):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(random.uniform(-4, 5), random.uniform(0, 6),
                                                                    random.uniform(0, 4)))
        o = bpy.context.object
        o.data.materials.append(mat)
        o.keyframe_insert("location", index=2, frame=1)
        o.location.z += random.uniform(0.4, 1.0)
        o.keyframe_insert("location", index=2, frame=N)
    for i in range(8):  # seaweed swaying on the bed
        x, y = random.uniform(-4, 4), random.uniform(0, 7)
        sw = P.rbox("Weed", (0.06, 0.06, 1.0), (x, y, 0.5), (0.15, 0.35, 0.2), 0.03)
        R.sine_keys(sw, "rotation_euler", 1, 0.0, math.radians(10), random.uniform(30, 50), N, random.uniform(0, 6), step=6)
    cam = lib.camera((-3.0, -8.0, 2.0), (0, 3, 0.8), lens=35)
    R.drift(cam, N, (0.9, 0.6, 0.2))
    lib.tag("333 YEARS", (2.6, 2.0, 3.2), cam, size=0.3, plate=(0.1, 0.3, 0.6))
    return "anim"


SHOTS = {85: shot_85, 86: shot_86, 87: shot_87, 88: shot_88, 89: shot_89, 90: shot_90, 91: shot_91,
         92: shot_92, 93: shot_93, 94: shot_94, 95: shot_95, 96: shot_96, 97: shot_97, 98: shot_98,
         99: shot_99}
