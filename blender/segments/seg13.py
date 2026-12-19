"""Segment 13 — The Mistake Still Being Made (finale), shots 153–167."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
from seg01 import _base
from seg03 import _grid

# earlier costs, for the row of faint "echo" blocks (height ~ log of the cost)
ECHO = [('$16M', 0.59), ('$50M', 0.81), ('$139M', 1.01), ('$155M', 1.04), ('$327M', 1.18), ('$340M', 1.19), ('$440M', 1.24), ('$65B', 2.22), ('$700B', 2.68), ('$22T', 3.35)]


def _space(samples=64):
    lib.reset("black", samples=samples)
    P.starfield(n=900)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.0
    s.rotation_euler = (math.radians(70), 0, math.radians(-70))


def shot_153(dur):
    """$700B isn't the most expensive mistake being made now — pull back to Earth alone on black."""
    _space(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    Q.earth((0, 0, 0), r=1.0, burn=0.0)
    cam = lib.camera((0, -2.6, 0.2), (0, 0, 0), lens=50)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0, -7.5, 0.6)
    cam.keyframe_insert("location", frame=N)
    for fc in hero._fcurves(cam):
        for k in fc.keyframe_points:
            k.interpolation = "SINE"
            k.easing = "EASE_IN_OUT"
    return "anim"


def shot_154(dur):
    """Over $100 trillion: a huge pale outline block forms around the globe."""
    _space()
    Q.earth((0, 0, 0), r=1.0, burn=0.15)
    Q.outline_block(3.6, 3.6, 3.6, loc=(0, 0, -1.8), color=(1.0, 0.25, 0.25), r=0.03, emission=3.0)
    cam = lib.camera((2.8, -11.5, 2.2), (0, 0, 0.2), lens=40)
    lib.tag("$100T+", (0, -1.8, 2.25), cam, size=0.45, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_155(dur):
    """By the end of the century: a timeline stretching into the distance."""
    _grid()
    P.rbox("Line", (0.18, 60, 0.08), (0, 28, 0.05), (0.2, 0.2, 0.22), 0.02)
    for k, yr in enumerate(("2025", "2050", "2075", "2100")):
        y = 1 + k * 7
        P.rbox(f"Tk{k}", (0.8, 0.1, 0.1), (0, y, 0.1), (0.2, 0.2, 0.22), 0.02)
    cam = lib.camera((7.0, -3.5, 3.0), (-0.5, 8, 0.4), lens=30)
    for k, yr in enumerate(("2025", "2050", "2075", "2100")):
        y = 1 + k * 7
        lib.tag(yr, (-0.9, y, 0.9 + k * 0.25), cam, size=0.3 + 0.12 * k,
                plate=(0.80, 0.04, 0.10) if yr == "2100" else (0.08, 0.08, 0.09))
    return "still"


def shot_156(dur):
    """Burning fuel we know is warming the planet: factories smoking around the globe."""
    _space()
    Q.earth((0, 0, 0), r=1.6, burn=0.25)
    random.seed(5)
    for i, a in enumerate((-2.4, -1.0, 0.5, 2.0)):
        x, z = math.cos(a) * 1.55, math.sin(a) * 1.55
        f = Q.factory((x, -0.5, z), s=0.25, name=f"F{i}")
        f.rotation_euler = (0, -a + math.pi / 2, 0)
        sm = Q.smoke((x * 1.08, -0.6, z * 1.08), n=8, s=0.35, seed=i, name=f"Sm{i}")
    cam = lib.camera((0, -11, 0.5), (0, 0, 0), lens=45)
    return "still"


def shot_157(dur):
    """Because stopping felt more expensive than continuing: red tint creeps across the globe."""
    _space(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    e, nodes = Q.earth((0, 0, 0), r=1.0, burn=0.1)
    Q.key_burn(nodes, 1, 0.15)
    Q.key_burn(nodes, N, 0.75)
    e.rotation_euler = (math.radians(15), 0, math.radians(-30))
    e.keyframe_insert("rotation_euler", frame=1)
    e.rotation_euler = (math.radians(15), 0, math.radians(-14))
    e.keyframe_insert("rotation_euler", frame=N)
    lib.camera((0, -6.2, 0.1), (0, 0, 0), lens=50)
    return "anim"


def shot_158(dur):
    """Nobody knows the final price: the outline block, unresolved."""
    _space()
    Q.earth((0, 0, 0), r=1.0, burn=0.6)
    Q.outline_block(3.6, 3.6, 3.6, loc=(0, 0, -1.8), color=(1.0, 0.25, 0.25), r=0.02, emission=1.5)
    cam = lib.camera((2.8, -11.5, 2.2), (0, 0, 0.2), lens=40)
    lib.tag("$ ? ? ?", (0, -1.8, 2.25), cam, size=0.45, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_159(dur):
    """The bill is still being written: a label with a blinking cursor."""
    _space()
    Q.earth((-1.4, 0, 0), r=1.0, burn=0.6)
    Q.outline_block(2.6, 2.6, 2.6, loc=(-1.4, 0, -1.3), color=(1.0, 0.25, 0.25), r=0.02, emission=1.5)
    cam = lib.camera((0, -8.0, 0.8), (0, 0, 0), lens=42)
    lib.tag("THE BILL: $_", (1.9, -0.5, 0.4), cam, size=0.4)
    return "still"


def shot_160(dur):
    """But here's the strange part: only the globe, warm light."""
    _space()
    Q.earth((0, 0, 0), r=1.0, burn=0.0)
    bpy.ops.object.light_add(type="AREA", location=(-3, -3, 2))
    a = bpy.context.object
    a.data.energy = 400
    a.data.color = (1.0, 0.75, 0.45)
    a.data.size = 3
    lib.look_at(a, (0, 0, 0))
    lib.camera((0, -6.4, 0), (0, 0, 0), lens=50)
    return "still"


def _echoes(alpha=0.35, line=False):
    out = []
    for i, (txt, h) in enumerate(ECHO):
        x = -8.1 + i * 1.8
        b = Q.ghost_block(1.2, 1.2, h, loc=(x, 2.0, 0), color=lib.CRIMSON, alpha=alpha, name=f"E{i}")
        out.append((b, x, h, txt))
    if line:
        pts = [(x, 1.35) for _, x, _, _ in out]
        cu = bpy.data.curves.new("Thread", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.03
        sp = cu.splines.new("POLY")
        sp.points.add(len(out) - 1)
        for p, (_, x, h, _) in zip(sp.points, out):
            p.co = (x, 1.35, h * 0.5, 1)
        o = bpy.data.objects.new("Thread", cu)
        bpy.context.collection.objects.link(o)
        o.data.materials.append(lib.material("ThreadM", (1.0, 0.8, 0.3), emission=4.0))
    return out


def shot_161(dur):
    """Every mistake in this video: faint echoes of every block in a row."""
    _grid()
    ex = _echoes()
    cam = lib.camera((0, -16.5, 3.4), (0, 2, 1.5), lens=32)
    for b, x, h, txt in ex:
        lib.tag(txt, (x, 1.3, h + 0.5), cam, size=0.27, plate=(0.35, 0.35, 0.38))
    return "still"


def shot_162(dur):
    """They all have one thing in common: a thread connects them."""
    _grid()
    _echoes(line=True)
    lib.camera((0, -16.5, 3.4), (0, 2, 1.5), lens=32)
    return "still"


def shot_163(dur):
    """Someone was too afraid to say 'wait, this might be wrong.' — Max hesitates, raises a hand, lowers it."""
    _grid()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    _echoes(alpha=0.25)
    J = hero.create(loc=(0, -1.5, 0), rot_z=math.radians(-10))
    hero.expression(J, "worried", frame=1)
    hero.key_pose(J, 1, shoulder_R=(0, 10, 0), elbow_R=(0, 0, 0), head=(0, 0, 0))
    hero.key_pose(J, int(N * 0.35), shoulder_R=(-20, 150, 0), elbow_R=(-25, 0, 0), head=(-5, 0, 0))
    hero.key_pose(J, int(N * 0.6), shoulder_R=(-20, 150, 0), elbow_R=(-25, 0, 0), head=(-5, 0, 0))
    hero.key_pose(J, int(N * 0.9), shoulder_R=(0, 10, 0), elbow_R=(0, 0, 0), head=(12, 0, 0))
    hero.expression(J, "sad", frame=int(N * 0.75))
    cam = lib.camera((0.5, -7.5, 1.8), (0, 0, 1.3), lens=40)
    tg = lib.tag("WAIT...", (0.9, -1.5, 2.6), cam, size=0.25)
    f0, f1 = int(N * 0.3), int(N * 0.75)
    tg.scale = (0, 0, 0); tg.keyframe_insert("scale", frame=f0)
    tg.scale = (1, 1, 1); tg.keyframe_insert("scale", frame=f0 + 5)
    tg.keyframe_insert("scale", frame=f1)
    tg.scale = (0, 0, 0); tg.keyframe_insert("scale", frame=f1 + 5)
    return "anim"


def shot_164(dur):
    """It was never really about money: only Max remains."""
    _grid()
    J = hero.create(loc=(0, 0, 0), rot_z=math.radians(-10))
    hero.expression(J, "flat")
    hero.pose(J, head=(10, 0, 0))
    lib.camera((0.5, -9, 1.8), (0, 0, 1.2), lens=40)
    return "still"


def _warm(energy=1200):
    bpy.ops.object.light_add(type="AREA", location=(2.5, -3.5, 3.0))
    a = bpy.context.object
    a.data.energy = energy
    a.data.color = (1.0, 0.72, 0.42)
    a.data.size = 3
    lib.look_at(a, (0, 0, 1.2))
    return a


def shot_165(dur):
    """The fear of admitting one — Max straightens up, warm light rising."""
    _grid()
    _warm(500)
    J = hero.create(loc=(0, 0, 0), rot_z=math.radians(-10))
    hero.expression(J, "smile")
    hero.pose(J, head=(-6, 0, 0), chest=(-4, 0, 0))
    lib.camera((0.5, -8.5, 1.8), (0, 0, 1.25), lens=40)
    return "still"


def shot_166(dur):
    """Maybe the real question… — slow push-in on Max, warm."""
    _base("white")
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    _warm(400)
    J = hero.create(loc=(0, 0, 0), rot_z=math.radians(-10))
    hero.expression(J, "smile", frame=1)
    hero.key_pose(J, 1, head=(0, 0, 0))
    hero.key_pose(J, N, head=(-4, 0, 6))
    cam = lib.camera((0.6, -8.0, 1.6), (0, 0, 1.3), lens=40)
    cam.keyframe_insert("location", frame=1)
    cam.location = (0.25, -4.0, 1.75)
    cam.keyframe_insert("location", frame=N)
    for fc in hero._fcurves(cam):
        for k in fc.keyframe_points:
            k.interpolation = "SINE"
            k.easing = "EASE_IN_OUT"
    return "anim"


def shot_167(dur):
    """The longer you wait to notice it — Max alone on the empty grid. Wide."""
    _grid()
    _warm(400)
    J = hero.create(loc=(0, 0, 0), rot_z=math.radians(-10))
    hero.expression(J, "smile")
    lib.camera((0, -17, 3.4), (0, 0, 1.2), lens=35)
    return "still"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(153, 168)}
