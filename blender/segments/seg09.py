"""Segment 9 — The Wall They Walked Around (Maginot Line, 1940), shots 100–113."""
import math

import bpy  # noqa: I001

import hero
import lib
import props as P
import props2 as Q
from seg01 import _base, _ease


def _mapset(samples=64):
    lib.reset("white", samples=samples)
    lib.floor("white").location.z = -0.25
    lib.key_light(energy=900, loc=(-5, -7, 11), size=7)
    lib.key_light(energy=300, loc=(7, -4, 5), size=8)
    bpy.ops.object.light_add(type="SUN")
    s = bpy.context.object
    s.data.energy = 2.2
    s.rotation_euler = (math.radians(40), 0, math.radians(-30))
    return Q.europe_map()


def _map_cam(target=(1.0, 0.9, 0), dist=15.0, height=11.0, lens=35, dx=0.0):
    return lib.camera((target[0] + dx, target[1] - dist, height), target, lens=lens)


def shot_100(dur):
    """Now let's go to war: the map appears."""
    _mapset()
    _map_cam(lens=32)
    return "still"


def shot_101(dur):
    """Militaries make expensive mistakes too: Max studies the map."""
    _mapset()
    J = hero.create(loc=(-1.8, -7.0, -0.25), rot_z=math.radians(-160), name="Max")
    hero.expression(J, "worried")
    hero.pose(J, head=(-20, 0, 0), shoulder_R=(-40, 20, 0), elbow_R=(-60, 0, 0))
    lib.camera((-4.5, -12.5, 3.6), (0.0, -2.5, 0.6), lens=32)
    return "still"


def shot_102(dur):
    """Bigger price tags: a crimson block rises at the map edge."""
    _mapset()
    lib.block("Val", 1.6, 1.6, 4.2, loc=(9.6, 2.0, -0.25), color=lib.CRIMSON)
    cam = _map_cam(target=(4.0, 1.2, 1.4), dist=16, height=8.0, lens=30)
    lib.tag("HIGHER STAKES", (9.6, 2.0, 4.6), cam, size=0.4, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_103(dur):
    """France fears Germany: pulsing red glow along the border."""
    _mapset()
    Q.border_glow(Q.BORDER_DE, z=0.24, r=0.08)
    cam = _map_cam(target=(2.0, 0.4, 0), dist=6.5, height=6.0, lens=38)
    lib.tag("FRANCE", (-0.5, -0.6, 0.6), cam, size=0.3, plate=(0.25, 0.42, 0.75))
    lib.tag("GERMANY", (4.8, 1.8, 0.6), cam, size=0.3)
    return "still"


def shot_104(dur):
    """Billions into a wall: it extrudes along the border, glowing gold."""
    _mapset(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    pieces = Q.wall(Q.BORDER_DE, h=0.55)
    for i, p in enumerate(pieces):
        f0 = 2 + int(i / len(pieces) * N * 0.55)
        z = p.location.z
        p.location.z = z - 0.8
        p.keyframe_insert("location", frame=f0)
        p.location.z = z
        p.keyframe_insert("location", frame=f0 + 8)
    cam = _map_cam(target=(2.2, 0.3, 0.2), dist=6.0, height=5.0, lens=38)
    cam.keyframe_insert("location", frame=1)
    cam.location = (2.6, -6.5, 4.0)
    cam.keyframe_insert("location", frame=N)
    tg = lib.tag("$ BILLIONS", (3.4, 0.4, 1.6), cam, size=0.3, plate=(0.80, 0.04, 0.10))
    f = int(N * 0.6)
    tg.scale = (0, 0, 0); tg.keyframe_insert("scale", frame=f)
    tg.scale = (1, 1, 1); tg.keyframe_insert("scale", frame=f + 6)
    return "anim"


def _cutaway():
    """Cross-section of the fortress: bunker rooms underground, turret on top."""
    _base("white")
    bpy.data.objects.remove(bpy.data.objects["Floor"])
    earth = (0.55, 0.42, 0.3)
    P.rbox("Ground", (12, 3, 4), (0, 0, -2), earth, 0.02, rough=0.9)
    P.rbox("Grass", (12, 3, 0.15), (0, 0, 0.07), (0.35, 0.6, 0.3), 0.02, rough=0.9)
    # rooms (front of ground cut away → put them at the front face)
    for i, (x, w) in enumerate(((-3.2, 2.4), (0.0, 2.6), (3.2, 2.4))):
        P.rbox(f"Room{i}", (w, 0.2, 1.4), (x, -1.45, -1.9), (0.92, 0.9, 0.85), 0.03)
        P.rbox(f"Lamp{i}", (0.3, 0.05, 0.06), (x, -1.57, -1.3), (1, 0.9, 0.6), 0.0, emission=4)
    P.rbox("Shaft", (0.5, 0.2, 2.0), (0, -1.45, -0.6), (0.92, 0.9, 0.85), 0.02)
    P.rbox("Tunnel", (12, 0.2, 0.5), (0, -1.46, -3.25), (0.85, 0.83, 0.78), 0.02)
    return earth


def shot_105(dur):
    """Underground bunkers, retractable gun turrets."""
    _cutaway()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(0, -0.6, 0.15))
    t = bpy.context.object
    t.scale = (1, 1, 0.55)
    t.data.materials.append(lib.material("Turret", (0.5, 0.52, 0.5), rough=0.4, spec=0.6))
    bpy.ops.object.shade_smooth()
    Q._cyl("Gun", 0.07, 1.2, (-0.95, -0.6, 0.45), (0.3, 0.3, 0.3), rot=(0, 75, 0))
    Q._cyl("Gun2", 0.07, 1.2, (-0.95, -0.4, 0.45), (0.3, 0.3, 0.3), rot=(0, 75, 0))
    cam = lib.camera((0, -12.5, 0.2), (0, 0, -1.0), lens=40)
    lib.tag("BUNKERS", (-3.2, -1.6, -2.95), cam, size=0.22)
    lib.tag("TURRETS", (2.0, -1.0, 1.2), cam, size=0.22, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_106(dur):
    """Air conditioning. Its own railway."""
    _cutaway()
    Q.train((1.5, -1.65, -3.32), s=0.55)
    for i in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.03, location=(-3.2 + i * 0.25, -1.6, -1.9))
        o = bpy.context.object
        o.rotation_euler = (math.radians(90), 0, 0)
        o.data.materials.append(lib.material("Fan", (0.35, 0.6, 0.95), emission=1.5))
    cam = lib.camera((0, -12.5, -0.6), (0, 0, -1.8), lens=40)
    lib.tag("A/C", (-3.2, -1.6, -0.9), cam, size=0.22, plate=(0.25, 0.42, 0.75))
    lib.tag("RAILWAY", (2.8, -1.6, -2.55), cam, size=0.22)
    return "still"


def shot_107(dur):
    """Just one problem: a caution sign above the wall."""
    _mapset()
    Q.wall(Q.BORDER_DE, h=0.55)
    P.warning_sign((2.6, 0.3, 1.9), s=0.9)
    _map_cam(target=(2.2, 0.4, 0.8), dist=6.0, height=4.5, lens=38)
    return "still"


def shot_108(dur):
    """The wall stops short: the Belgian border glows as a gap."""
    _mapset()
    Q.wall(Q.BORDER_DE, h=0.55)
    Q.border_glow(Q.BORDER_BE, z=0.24, r=0.07)
    cam = _map_cam(target=(1.2, 1.4, 0.3), dist=7.0, height=6.0, lens=36)
    lib.tag("BELGIUM", (0.6, 3.6, 0.6), cam, size=0.28)
    lib.tag("NO WALL", (0.6, 2.4, 1.2), cam, size=0.28, plate=(0.80, 0.04, 0.10))
    return "still"


def shot_109(dur):
    """The Ardennes forest fills the gap."""
    _mapset()
    Q.wall(Q.BORDER_DE, h=0.55)
    Q.forest((1.9, 2.8), 1.1, 0.7, n=45, s=0.6)
    cam = _map_cam(target=(1.6, 1.8, 0.4), dist=6.0, height=4.6, lens=38)
    lib.tag("ARDENNES", (1.9, 3.0, 1.4), cam, size=0.3, plate=(0.15, 0.5, 0.22))
    return "still"


def shot_110(dur):
    """'No tanks can pass through those trees': a crossed-out tank over the forest."""
    _mapset()
    Q.wall(Q.BORDER_DE, h=0.55)
    Q.forest((1.9, 2.8), 1.1, 0.7, n=45, s=0.6)
    tk = Q.tank((1.9, 2.6, 0.9), rot_z=180, s=0.9)
    from seg01 import red_x
    red_x(None, (1.9, 2.0, 1.15), size=0.8)
    J = hero.create(loc=(-0.6, -0.6, 0.22), rot_z=math.radians(-150), name="General", outfit="suit", glasses=False)
    hero.expression(J, "smile")
    hero.pose(J, shoulder_L=(-80, -10, 0))
    _map_cam(target=(0.8, 1.0, 0.9), dist=8.5, height=4.6, lens=34)
    return "still"


def shot_111(dur):
    """1940: tanks roll out of the forest."""
    _mapset(samples=24)
    sc = bpy.context.scene
    N = round(dur * sc.render.fps)
    Q.wall(Q.BORDER_DE, h=0.55)
    Q.forest((1.9, 2.8), 1.1, 0.7, n=45, s=0.6)
    for i in range(4):
        tk = Q.tank((3.6 + i * 0.25, 3.6 + i * 0.6, 0.22), rot_z=-135, s=0.42, name=f"T{i}")
        tk.keyframe_insert("location", frame=1 + i * 4)
        tk.location = (1.4 - i * 0.55, 1.6 + i * 0.35, 0.22)
        tk.keyframe_insert("location", frame=min(N, int(N * 0.85) + i * 4))
    cam = _map_cam(target=(1.6, 2.0, 0.3), dist=6.0, height=4.4, lens=36)
    lib.tag("1940", (-0.6, 2.8, 1.6), cam, size=0.35)
    return "anim"


def shot_112(dur):
    """They simply walk around the wall; the wall turns grey."""
    _mapset()
    for p in Q.wall(Q.BORDER_DE, h=0.55, color=(0.6, 0.6, 0.6), emission=0.0, name="GWall"):
        pass
    Q.forest((1.9, 2.8), 1.1, 0.7, n=45, s=0.6)
    for i in range(5):
        Q.tank((0.8 - i * 0.7, 1.4 - i * 0.55, 0.22), rot_z=-140, s=0.42, name=f"T{i}")
    # dotted path curving around the wall end
    pts = [(4.0, 3.8), (2.6, 3.0), (1.6, 2.2), (0.4, 1.0), (-1.4, -0.4)]
    Q.border_glow(pts, color=(0.85, 0.1, 0.1), z=0.3, r=0.03, emission=2.0, name="Path")
    _map_cam(target=(1.4, 1.2, 0.3), dist=8.0, height=6.5, lens=34)
    return "still"


def shot_113(dur):
    """France falls in six weeks: a calendar stack, falling."""
    _base("white")
    for i, (num, rot) in enumerate((("6", -4), ("5", 6), ("4", -8))):
        Q.calendar((0.25 * i - 0.25, 0.3 * i, 0.72), top="WEEK", num=num, s=1.1, rot_z=rot)
    cam = lib.camera((0, -7.5, 1.6), (0, 0, 1.0), lens=40)
    lib.tag("6 WEEKS", (1.7, -0.4, 2.0), cam, size=0.3, plate=(0.80, 0.04, 0.10))
    return "still"


SHOTS = {n: globals()[f"shot_{n}"] for n in range(100, 114)}
