"""Segment 11 — The Game of Pretend (2008 financial crisis), shots 127–140."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
from seg01 import _base, _ease
from seg02 import grow_tower
from seg03 import _grid

GREY = (0.62, 0.64, 0.68)
BUNDLE = (0.98, 0.78, 0.2)


def bank(loc, s=1.0, color=GREY, name="Bank"):
    """Classical bank: podium, columns, pediment."""
    root = Q._empty(name, loc)
    P.rbox("BStep", (3.2 * s, 2.2 * s, 0.3 * s), (0, 0, 0.15 * s), color, 0.02, parent=root)
    P.rbox("BBody", (2.6 * s, 1.6 * s, 1.8 * s), (0, 0.15 * s, 1.2 * s), color, 0.02, parent=root)
    for k in range(5):
        Q._cyl("Col", 0.1 * s, 1.8 * s, ((-1.1 + k * 0.55) * s, -0.8 * s, 1.2 * s), (0.9, 0.9, 0.92), parent=root,
               verts=16)
    P.rbox("BBeam", (3.0 * s, 2.0 * s, 0.25 * s), (0, 0, 2.22 * s), color, 0.02, parent=root)
    pd = Q.prism("Ped", [(-1.5 * s, 0), (1.5 * s, 0), (0, 0.6 * s)], 2.0 * s, color, bevel=0.02)
    pd.parent = root
    pd.rotation_euler = (math.radians(90), 0, 0)
    pd.location = (0, 1.0 * s, 2.34 * s)
    return root


def _banks_row(dim=False):
    random.seed(12)
    out = []
    for i in range(7):
        x = -12 + i * 4.0
        y = 6 + random.uniform(-0.5, 2.0)
        h = random.uniform(5, 13)
        col = (0.25, 0.26, 0.28) if (dim and i % 2 == 0) else (0.68, 0.7, 0.74)
        out.append(P.rbox(f"Tower{i}", (2.6, 2.6, h), (x, y + 5, h / 2), col, 0.03))
        if not dim or i % 2:
            for k in range(int(h / 1.2)):
                P.rbox("TW", (2.0, 0.02, 0.3), (0, -1.31, -h / 2 + 0.8 + k * 1.2), (0.85, 0.9, 0.98), 0.0,
                       parent=out[-1], emission=0.3)
    for i, x in enumerate((-6, 0, 6)):
        bank((x, 2, 0), s=1.2, color=(0.4, 0.42, 0.45) if dim else GREY, name=f"Bank{i}")
    return out


def shot_127(dur):
    """Some mistakes are so big no one gets the blame: pan across the banks."""
    _grid()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    _banks_row()
    cam = lib.camera((-6, -12, 2.5), (-4, 4, 3.0), lens=35)
    cam.keyframe_insert("location", frame=1)
    cam.location = (5, -12, 2.5)
    cam.keyframe_insert("location", frame=N)
    tgt = bpy.data.objects.new("CamT", None)
    bpy.context.collection.objects.link(tgt)
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    tgt.location = (-4, 4, 3.0); tgt.keyframe_insert("location", frame=1)
    tgt.location = (5, 4, 3.0); tgt.keyframe_insert("location", frame=N)
    return "anim"


def _houses(n=36, seed=3, warn=False, grey=False, scatter=False):
    random.seed(seed)
    out = []
    for i in range(n):
        gx, gy = i % 9, i // 9
        x = -6 + gx * 1.5 + random.uniform(-0.2, 0.2)
        y = -1 + gy * 1.5 + random.uniform(-0.2, 0.2)
        rz = random.uniform(-15, 15)
        col, roof = (0.96, 0.96, 0.96), random.choice(((0.82, 0.25, 0.18), (0.25, 0.42, 0.72), (0.2, 0.6, 0.3)))
        if grey:
            col, roof = (0.6, 0.6, 0.6), (0.45, 0.45, 0.45)
        h = Q.house((x, y, 0), s=0.9, color=col, roof=roof, rot_z=rz, name=f"H{i}")
        if scatter:
            h.location.x += random.uniform(-0.8, 0.8)
            h.location.y += random.uniform(-0.8, 0.8)
            h.rotation_euler = (math.radians(random.uniform(-25, 25)), math.radians(random.uniform(-25, 25)),
                                math.radians(random.uniform(0, 360)))
            h.location.z = 0.15
        if warn and random.random() < 0.6:
            P.warning_sign((x, y - 0.2, 1.4), s=0.75)
        out.append(h)
    return out


def shot_128(dur):
    """Early 2000s: millions of home loans — houses multiply."""
    _grid()
    _houses()
    cam = lib.camera((0, -11, 5.5), (0, 1.5, 0.4), lens=35)
    lib.tag("EARLY 2000s", (-3.6, -2.2, 2.4), cam, size=0.4)
    return "still"


def shot_129(dur):
    """To people who can't afford them: red cautions pop over houses."""
    _grid()
    _houses(warn=True)
    lib.camera((0, -11, 5.5), (0, 1.5, 0.4), lens=35)
    return "still"


def _bundle(loc=(0, 0, 0), s=1.0, name="Bundle"):
    b = lib.block(name, 2.0 * s, 2.0 * s, 2.0 * s, loc=loc, color=BUNDLE)
    b.data.materials[0] = lib.material("BundleM", BUNDLE, rough=0.25, emission=0.6)
    # ribbon
    P.rbox("Ribbon", (2.06 * s, 0.25 * s, 2.06 * s), (loc[0], loc[1], loc[2] + 1.0 * s), (0.85, 0.08, 0.1), 0.01)
    P.rbox("Ribbon2", (0.25 * s, 2.06 * s, 2.06 * s), (loc[0], loc[1], loc[2] + 1.0 * s), (0.85, 0.08, 0.1), 0.01)
    return b


def shot_130(dur):
    """Risky loans folded into one glowing bundle."""
    _grid()
    random.seed(5)
    for i in range(8):
        a = i / 8 * math.tau
        Q.house((math.cos(a) * 3.2, 1 + math.sin(a) * 2.2, 0), s=0.7, rot_z=math.degrees(a), name=f"H{i}")
    _bundle((0, 1, 0), s=1.0)
    cam = lib.camera((0, -9.5, 3.5), (0, 1, 1.0), lens=38)
    lib.tag("BUNDLE", (0, 1, 2.9), cam, size=0.4, plate=(0.15, 0.62, 0.22))
    lib.tag("SAFE*", (2.4, 0.4, 2.2), cam, size=0.3)
    return "still"


def shot_131(dur):
    """Sold as safe investments to the whole world: bundles orbit the globe."""
    lib.reset("black")
    P.starfield(n=500)
    Q.earth((0, 0, 0), r=2.0, burn=0.0)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.0
    s.rotation_euler = (math.radians(60), 0, math.radians(-60))
    s.data.use_shadow = False
    random.seed(4)
    for i in range(7):
        a = i / 7 * math.tau + 0.3
        p = (math.cos(a) * 2.9, math.sin(a) * 1.2 - 0.6, math.sin(a * 2) * 1.0 + 0.4)
        b = P.rbox(f"Bn{i}", (0.4, 0.4, 0.4), p, BUNDLE, 0.03, emission=1.2, rot=(20 * i, 30, 10 * i))
    pts = [(math.cos(t / 30 * math.tau) * 2.9, math.sin(t / 30 * math.tau) * 1.2 - 0.6) for t in range(31)]
    cu = Q.border_glow(pts, color=BUNDLE, z=0.4, r=0.015, emission=3.0, name="Orbit")
    cam = lib.camera((0, -9.5, 1.5), (0, 0, 0), lens=45)
    lib.tag("SOLD WORLDWIDE", (0, -2, 2.9), cam, size=0.33)
    return "still"


def _chain_scene(coins=False, warns=False):
    _base("white")
    people = []
    for i in range(5):
        x = -4 + i * 2.0
        outfit = ("casual", "shirt", "shirt", "suit", "suit")[i]
        rot = (-1) ** i * 55
        J = hero.create(loc=(x, 0, 0), rot_z=math.radians(rot), name=f"P{i}", outfit=outfit,
                        glasses=(i % 2 == 0))
        hero.expression(J, "grin" if coins else "flat")
        if coins:
            hero.pose(J, shoulder_L=(0, -30, 0), shoulder_R=(0, 30, 0))
            for k in range(3):
                Q.coin((x + (k - 1) * 0.35, -0.1, 2.5 + k * 0.45 + (i % 2) * 0.2), s=0.8, name=f"Coin{i}{k}")
        people.append(J)
    return people


def shot_132(dur):
    """Everyone up the chain knows the loans are shaky."""
    _base("white")
    Q.chain((0, 0, 0.3), (0, 0, 5.2), n=12, r=0.24)
    for z in (1.2, 2.7, 4.2):
        P.warning_sign((0.75, -0.2, z), s=0.6)
    cam = lib.camera((0, -9, 2.8), (0, 0, 2.7), lens=40)
    lib.tag("SHAKY", (-1.4, 0, 3.4), cam, size=0.32, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_133(dur):
    """Nobody wants to be the one to say so — each looks away."""
    _chain_scene()
    lib.camera((0, -8.8, 1.8), (0, 0, 1.3), lens=36)
    return "still"


def shot_134(dur):
    """Because everyone's making money — coins rise above each figure."""
    _chain_scene(coins=True)
    lib.camera((0, -9.2, 2.2), (0, 0, 1.9), lens=36)
    return "still"


def shot_135(dur):
    """2008: the tower of bundles collapses."""
    _grid()
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    P.crumble((1.6, 1.6, 6.0), (0, 1, 0), BUNDLE, start=int(N * 0.25), end=int(N * 0.9), pieces=(3, 3, 9), seed=8,
              name="BT")
    J = hero.create(loc=(-2.6, -0.4, 0), rot_z=math.radians(-35))
    hero.expression(J, "flat", frame=1)
    hero.expression(J, "shock", frame=int(N * 0.3))
    hero.key_pose(J, 1, head=(0, 0, 0), shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0))
    hero.key_pose(J, int(N * 0.4), head=(-20, 0, 0), shoulder_L=(-40, -40, 0), shoulder_R=(-40, 40, 0))
    cam = lib.camera((-0.5, -12.5, 3.0), (0, 1, 2.6), lens=36)
    tg = lib.tag("2008", (2.4, 1, 5.0), cam, size=0.5, plate=(0.80, 0.04, 0.10))
    return "anim"


def shot_136(dur):
    """Banks fail. Markets crash: towers go dark."""
    _grid()
    _banks_row(dim=True)
    cam = lib.camera((0, -14, 3.5), (0, 4, 4.0), lens=33)
    P.arrow_tick((5.5, -2, 6.5), up=False, s=3.0)
    return "still"


def shot_137(dur):
    """Millions lose their homes: houses grey and scattered."""
    _grid()
    _houses(grey=True, scatter=True)
    lib.camera((0, -11, 5.5), (0, 1.5, 0.4), lens=35)
    return "still"


def shot_138(dur):
    """Total cost to the global economy? — globe with a question mark."""
    lib.reset("black")
    P.starfield(n=500)
    Q.earth((0, 0, 0), r=2.0, burn=0.0)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 3.0
    s.rotation_euler = (math.radians(60), 0, math.radians(-60))
    cam = lib.camera((0, -9.5, 0.5), (0, 0, 0), lens=45)
    lib.tag("?", (1.9, -1.6, 1.1), cam, size=0.7, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_139(dur):
    return grow_tower(dur, "$22T")


def shot_140(dur):
    """The most expensive game of pretend: the bundle was hollow."""
    _base("white")
    col = BUNDLE
    s = 2.4
    for name, size, loc in (("Bot", (s, s, 0.1), (0, 0, 0.05)), ("Bk", (s, 0.1, s), (0, s / 2, s / 2)),
                            ("Lf", (0.1, s, s), (-s / 2, 0, s / 2)), ("Rt", (0.1, s, s), (s / 2, 0, s / 2)),
                            ("Fr", (s, 0.1, s * 0.45), (0, -s / 2, s * 0.225))):
        o = P.rbox(name, size, loc, col, 0.02, rough=0.3)
    lid = P.rbox("Lid", (s, s, 0.1), (2.9, 0.4, 0.06), col, 0.02, rot=(0, 0, 18))
    J = hero.create(loc=(-2.6, -0.6, 0), rot_z=math.radians(50))
    hero.expression(J, "shock")
    hero.pose(J, head=(-15, 0, 0), shoulder_L=(-30, -40, 0), shoulder_R=(-30, 40, 0))
    cam = lib.camera((-0.5, -8.5, 5.0), (0.2, 0, 1.2), lens=36)
    lib.tag("EMPTY", (0, 0, 2.9), cam, size=0.4)
    return "still"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(127, 141)}
