"""Segment 6 — 'Total Crap' (the Ratner speech, 1991), shots 58–71."""
import math
import random

import bpy  # noqa: I001

import hero
import lib
import props as P
from seg01 import _base, red_x
from seg03 import _grid
from seg04 import _big_word

WARM = (1.0, 0.82, 0.6)


def _stage(speaker=True, expr="smile", audience=False):
    _base("black")
    P.podium((0, 0))
    sp = lib.spotlight_on((0, 0.3, 1.2), energy=2200, height=6, cone=30)
    sp.data.color = WARM
    J = None
    if speaker:
        J = hero.create(loc=(0, 0.55, 0), rot_z=0, name="CEO", outfit="suit", glasses=False)
        hero.expression(J, expr)
        hero.pose(J, shoulder_L=(-50, -10, 0), elbow_L=(-40, 0, 0), shoulder_R=(-50, 10, 0), elbow_R=(-40, 0, 0))
    sils = []
    if audience:
        for r in range(5):
            for c in range(9):
                sils.append(P.silhouette((-4 + c * 1.0 + (r % 2) * 0.5, -2.5 - r * 1.1, 0), rot_z=180,
                                         name=f"A{r}{c}"))
        f = lib.key_light(energy=300, loc=(0, -9, 4), size=10)
    return J, sils


def shot_58(dur):
    """A warm spotlight on an empty stage."""
    _base("black")
    sp = lib.spotlight_on((0, 0, 0), energy=4500, height=6, cone=30)
    sp.data.color = WARM
    lib.camera((0, -6.5, 1.6), (0, 0, 0.6), lens=40)
    return "still"


def shot_59(dur):
    _stage(speaker=False)
    lib.camera((0.4, -3.6, 1.5), (0, 0, 1.0), lens=40)
    return "still"


def shot_60(dur):
    J, _ = _stage(expr="grin")
    cam = lib.camera((0.6, -4.8, 1.6), (0, 0.3, 1.35), lens=40)
    lib.tag("JEWELLERY CEO · 1991", (1.1, 0.4, 2.15), cam, size=0.15)
    return "still"


def shot_61(dur):
    """Wide: hundreds of business leaders facing the podium."""
    J, sils = _stage(audience=True)
    lib.camera((-3.5, -9.5, 4.5), (0, -1.5, 0.8), lens=32)
    return "still"


def shot_62(dur):
    """Too confident: chest out, chin up."""
    J, _ = _stage(expr="grin")
    J["chest"].rotation_euler = (math.radians(8), 0, 0)
    hero.pose(J, head=(-14, 0, 0), shoulder_L=(0, -30, 0), elbow_L=(-130, 0, 0), wrist_L=(0, 0, 0),
              shoulder_R=(0, 30, 0), elbow_R=(-130, 0, 0))
    lib.camera((0.5, -3.0, 2.15), (0, 0.5, 1.8), lens=45)
    return "still"


def shot_63(dur):
    """'Total crap': the decanter set with a big red X."""
    _base("black")
    P.rbox("Pedestal", (0.8, 0.8, 1.0), (0, 0, 0.5), (0.9, 0.9, 0.92), 0.03)
    P.decanter_set((0, 0, 1.0), s=1.3)
    red_x(bpy.data.objects.new("XRoot", None), (0, -0.6, 1.35), size=0.75)
    bpy.context.collection.objects.link(bpy.data.objects["XRoot"])
    sp = lib.spotlight_on((0, 0, 1.1), energy=1600, height=5, cone=30)
    sp.data.color = WARM
    lib.key_light(energy=150, loc=(2, -4, 3), size=4)
    cam = lib.camera((0, -4.2, 1.6), (0, 0, 1.3), lens=45)
    lib.tag('"TOTAL CRAP"', (0, -0.3, 2.0), cam, size=0.2, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_64(dur):
    """Earrings cheaper than a prawn sandwich."""
    _grid()
    P.jewelry_box((-1.0, 0, 0), s=1.6)
    P.sandwich((1.1, 0, 0), s=1.5)
    cam = lib.camera((0, -4.8, 1.9), (0, 0, 0.45), lens=40)
    t = lib.label("<", (0.05, -0.2, 0.45), size=1.3, color=(0.85, 0.05, 0.1), face=cam, font=lib.FONT_IMPACT,
                  depth=0.06)
    lib.tag("EARRINGS", (-1.0, 0, 1.3), cam, size=0.2)
    lib.tag("PRAWN SANDWICH", (1.1, 0, 1.3), cam, size=0.2)
    return "still"


def shot_65(dur):
    """...and probably won't last as long: the jewelry box in pieces."""
    _grid()
    random.seed(65)
    for i in range(26):
        sz = random.uniform(0.08, 0.22)
        b = P.rbox("JShard", (sz, sz * 0.8, sz * 0.5), (random.gauss(0, 0.5), random.gauss(0, 0.35), sz * 0.25),
                   (0.45, 0.05, 0.15), 0.01)
        b.rotation_euler = (random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5), random.uniform(0, 3))
    gold = lib.material("EarGold", (1.0, 0.78, 0.3), rough=0.15, spec=1.0)
    for x in (-0.3, 0.4):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.08, minor_radius=0.018, location=(x, -0.2, 0.02))
        bpy.context.object.data.materials.append(gold)
    lib.camera((0, -3.6, 1.8), (0, 0, 0.1), lens=40)
    return "still"


def shot_66(dur):
    """The room laughs: the audience rocks back, HA! bubbles pop up."""
    J, sils = _stage(audience=True, expr="grin")
    sc = bpy.context.scene
    sc.cycles.samples = 24
    N = round(dur * sc.render.fps)
    cam = lib.camera((-3.5, -9.5, 4.5), (0, -1.5, 0.8), lens=32)
    random.seed(66)
    for s in sils:
        ph = random.randint(0, 6)
        for k, f in enumerate(range(1 + ph, N, 7)):
            s.rotation_euler = (math.radians(-14 if k % 2 == 0 else -4), 0, math.radians(180))
            s.keyframe_insert("rotation_euler", frame=f)
    for i, s in enumerate(random.sample(sils, 9)):
        t = lib.tag("HA!", (s.location.x, s.location.y, 1.75), cam, size=0.22, plate=(0.98, 0.8, 0.1),
                    tilt=random.uniform(-12, 12))
        f0 = int(N * random.uniform(0.05, 0.6))
        t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=f0)
        t.scale = (1.2, 1.2, 1.2); t.keyframe_insert("scale", frame=f0 + 4)
        t.scale = (1, 1, 1); t.keyframe_insert("scale", frame=f0 + 7)
    return "anim"


def shot_67(dur):
    """Next morning: every newspaper runs the quote."""
    _grid()
    random.seed(67)
    for i in range(9):
        P.newspaper((-2.4 + i * 0.6, random.uniform(-0.4, 0.6), i * 0.04), rot_z=random.uniform(-25, 25),
                    headline='"TOTAL CRAP"' if i % 2 == 0 else "CEO'S JOKE")
    lib.camera((0, -3.8, 3.6), (0, 0.2, 0), lens=35)
    return "still"


def shot_68(dur):
    """Customers stop buying: CLOSED over the storefront."""
    _grid()
    st = P.store((0, 0), s=1.0, sign="JEWELLERY")
    cam = lib.camera((0.3, -7.0, 1.6), (0, 0, 1.1), lens=40)
    lib.tag("CLOSED", (0, -1.4, 1.0), cam, size=0.45, plate=(0.80, 0.04, 0.10), tilt=-8)
    return "still"


def shot_69(dur):
    """Nearly £500 million gone: the red line plunges."""
    _base("white", samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    pts = [(0, 0.82), (0.1, 0.86), (0.2, 0.83), (0.3, 0.88), (0.38, 0.85), (0.45, 0.6), (0.52, 0.35), (0.6, 0.28),
           (0.7, 0.18), (0.8, 0.12), (0.9, 0.08), (1.0, 0.05)]
    line = P.line_chart(pts, (0, 0.5, 2.0), w=6.0, h=3.0)
    line.data.bevel_factor_end = 0.0
    line.data.keyframe_insert("bevel_factor_end", frame=1)
    line.data.bevel_factor_end = 1.0
    line.data.keyframe_insert("bevel_factor_end", frame=int(N * 0.75))
    cam = lib.camera((0, -7.6, 2.1), (0, 0, 2.0), lens=40)
    t = lib.tag("−£500M", (2.4, -0.2, 1.0), cam, size=0.35, plate=(0.80, 0.04, 0.10))
    t.scale = (0, 0, 0); t.keyframe_insert("scale", frame=int(N * 0.7))
    t.scale = (1, 1, 1); t.keyframe_insert("scale", frame=int(N * 0.78))
    return "anim"


def shot_70(dur):
    _base("white")
    P.chalkboard((0, 0, 1.5), "LESSON 1:\nDON'T DO A RATNER")
    lib.camera((0, -5.2, 1.5), (0, 0, 1.5), lens=40)
    return "still"


def shot_71(dur):
    _big_word("“DON'T DO A RATNER.”", color=(1, 1, 1), size=0.55)
    return "still"


SHOTS = {58: shot_58, 59: shot_59, 60: shot_60, 61: shot_61, 62: shot_62, 63: shot_63, 64: shot_64,
         65: shot_65, 66: shot_66, 67: shot_67, 68: shot_68, 69: shot_69, 70: shot_70, 71: shot_71}
