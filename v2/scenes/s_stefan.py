"""Stefan Thomas: the tiny drive, the lost paper, the nervous typing, the safe."""
import math
import random

from kit import (GOLD, P, bpy, camera, coin, cyl, drive, expr, keyseq, kp, light, lib, mat, particles, person, plant,
                 rbox, room, scale_pop, setup, sphere, text, window, books, linear)


def _ironkey(name="IK"):
    k = rbox(name, (0.05, 0.12, 0.018), (0, 0, 0), (0.08, 0.08, 0.09), bevel=0.006)
    rbox(name + "Plug", (0.03, 0.04, 0.01), (0, -0.075, 0), (0.75, 0.76, 0.8), bevel=0.002, parent=k)
    rbox(name + "Led", (0.012, 0.012, 0.004), (0, 0.035, 0.01), (0.2, 0.6, 1.0), bevel=0, emission=6, parent=k)
    return k


def _sf_room(N, night=False):
    setup(N, sky=(0.9, 0.88, 0.85))
    room(wall=(0.9, 0.9, 0.92), floor=(0.6, 0.48, 0.36))
    # big window with a red suspension bridge over the bay
    rbox("BigWinSky", (3.0, 0.05, 2.0), (0.8, 3.06, 2.3), (0.65, 0.8, 0.95) if not night else (0.08, 0.1, 0.2), bevel=0, emission=1.3)
    rbox("Bay", (3.0, 0.04, 0.45), (0.8, 3.04, 1.5), (0.25, 0.45, 0.65), bevel=0, emission=0.9)
    br = (0.8, 0.22, 0.12)
    for x in (0.0, 1.6):
        rbox(f"Tower{x}", (0.08, 0.03, 1.2), (x, 3.02, 2.1), br, bevel=0, emission=0.8)
    rbox("Deck", (3.0, 0.03, 0.05), (0.8, 3.015, 1.8), br, bevel=0, emission=0.8)
    for k in range(12):
        t = k / 11
        z = 2.65 - 0.75 * (1 - (2 * t - 1) ** 2)
        rbox(f"Cable{k}", (0.15, 0.02, 0.02), (t * 1.6, 3.01, z), br, bevel=0, emission=0.8)
    for x in (-0.7, 2.3):
        rbox(f"WinF{x}", (0.12, 0.15, 2.1), (x, 3.0, 2.3), (0.98, 0.98, 0.97), bevel=0.01)
    for z in (1.25, 3.35):
        rbox(f"WinH{z}", (3.1, 0.15, 0.12), (0.8, 3.0, z), (0.98, 0.98, 0.97), bevel=0.01)
    plant((-2.6, 2.5, 0), 1.3)
    P.desk((0.2, 1.5, 0), w=1.8, d=0.8, color=(0.85, 0.85, 0.82))
    P.monitor((0.0, 1.75, 0.78), w=0.7, h=0.42)
    P.keyboard((0.0, 1.35, 0.79))
    rbox("Mug", (0.1, 0.1, 0.12), (0.8, 1.4, 0.85), (0.2, 0.45, 0.85), bevel=0.04)
    lib.key_light(650, loc=(-3, -4, 5), size=5)
    lib.key_light(400, loc=(0.8, 4.5, 2.5), size=3)


def stefan(N):
    _sf_room(N)
    J = person("stefan", loc=(-0.6, 0.9, 0), rot=25, name="Stefan", N=N, head=1.25)
    ik = _ironkey()
    ik.parent = J["wrist_R"]
    ik.location = (0, -0.05, -0.1)
    ik.rotation_euler = (math.radians(90), 0, 0)
    ik.scale = (2, 2, 2)
    expr(J, "smile", 1)
    expr(J, "flat", int(N * 0.6))
    kp(J, 1, head=(10, 0, 0), shoulder_R=(-40, 10, 0), elbow_R=(-50, 0, 0))
    kp(J, int(N * 0.35), head=(22, 0, -10), shoulder_R=(-60, 10, 0), elbow_R=(-70, 0, 0), shoulder_L=(-20, -10, 0))
    kp(J, int(N * 0.7), head=(25, 0, -12), shoulder_R=(-65, 12, 0), elbow_R=(-72, 0, 0), shoulder_L=(-50, -20, 0), elbow_L=(-60, 0, 0))
    kp(J, N, head=(24, 6, -14), shoulder_R=(-65, 12, 0), elbow_R=(-74, 0, 0), shoulder_L=(-48, -20, 0), elbow_L=(-62, 0, 0))
    camera((0.9, -2.6, 1.6), (-0.4, 1.0, 1.4), lens=32, N=N, to=(0.2, -1.2, 1.55), to_target=(-0.5, 0.8, 1.4))


def paper(N):
    _sf_room(N)
    # the open side window and the note that flies out of it
    J = person("stefan", loc=(-0.4, 0.8, 0), rot=10, name="Stefan", N=N, head=1.25)
    note = rbox("Note", (0.14, 0.14, 0.004), (0.6, 1.3, 0.8), (1.0, 0.92, 0.3), bevel=0)
    t = text("p4ss****", (0, 0, 0.004), size=0.025, color=(0.1, 0.1, 0.4), rot=(0, 0, 0), emission=0)
    t.parent = note
    t0 = int(N * 0.2)
    path = [(1, (0.6, 1.3, 0.8)), (t0, (0.6, 1.3, 0.8)), (int(N * 0.4), (1.2, 1.8, 1.4)), (int(N * 0.6), (1.6, 2.4, 2.0)), (int(N * 0.8), (1.2, 3.3, 2.4)), (N, (0.4, 4.5, 2.7))]
    keyseq(note, "location", path)
    keyseq(note, "rotation_euler", [(t0, (0, 0, 0)), (N, (math.radians(540), math.radians(200), math.radians(300)))])
    keyseq(note, "scale", [(int(N * 0.8), (1, 1, 1)), (N, (0.2, 0.2, 0.2))])
    expr(J, "smile", 1)
    expr(J, "shock", int(N * 0.45))
    kp(J, 1, head=(5, 0, 0))
    kp(J, int(N * 0.45), head=(-15, 0, -30), chest=(0, 0, -20), shoulder_L=(-130, -10, 0), elbow_L=(-10, 0, 0))
    kp(J, N, head=(-20, 0, -45), chest=(5, 0, -30), shoulder_L=(-150, -10, 0), elbow_L=(-5, 0, 0), shoulder_R=(-40, 30, 0), elbow_R=(-100, 0, 0))
    camera((-0.6, -2.4, 1.6), (0.5, 2.0, 1.5), lens=28, N=N, to=(-0.4, -2.0, 1.7), to_target=(0.8, 3.0, 2.0))


def typing(N):
    setup(N, sky=(0.05, 0.05, 0.08), dome=0.1)
    room(wall=(0.25, 0.26, 0.32), floor=(0.3, 0.25, 0.22))
    J = person("stefan", loc=(0, 0.75, 0), rot=0, name="Stefan", N=N, head=1.25)
    P.desk((0, 0.2, 0), w=1.6, d=0.7, color=(0.4, 0.4, 0.42))
    rbox("Kbd", (0.55, 0.18, 0.03), (0, 0.15, 0.8), (0.15, 0.15, 0.17), bevel=0.01)
    scr = rbox("Scr", (0.8, 0.04, 0.5), (0, -0.25, 1.15), (0.95, 0.2, 0.15), bevel=0.01, emission=1.2, rot=(0, 0, 0))
    scr.location = (0, -0.25, 1.1)
    scr.hide_render = True
    light("AREA", (0, -0.4, 1.2), 70, 0.6, (1.0, 0.4, 0.35), target=(0, 0.75, 1.6))
    light("AREA", (-2, -2, 3), 60, 3)
    expr(J, "worried", 1)
    kp(J, 1, head=(15, 0, 0), chest=(12, 0, 0))
    for k, f in enumerate(range(1, N, 5)):
        s = 1 if k % 2 else -1
        kp(J, f, shoulder_L=(-55 + 8 * s, -12, 0), elbow_L=(-55 - 8 * s, 0, 0), shoulder_R=(-55 - 8 * s, 12, 0), elbow_R=(-55 + 8 * s, 0, 0))
    rnd = random.Random(3)
    sw = mat("Sweat", (0.6, 0.85, 1.0), rough=0.05, emission=0.4)
    for i in range(5):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016, location=(0, 0, 0))
        d = bpy.context.object
        d.data.materials.append(sw)
        d.scale = (1, 1, 1.5)
        f0 = 10 + i * int(N / 6)
        x = rnd.choice((-0.16, 0.16, -0.1, 0.12))
        keyseq(d, "location", [(1, (x, 0.58, 1.86)), (f0, (x, 0.58, 1.86)), (f0 + 16, (x * 1.2, 0.56, 1.6))])
        keyseq(d, "scale", [(1, (0, 0, 0)), (f0, (1, 1, 1.5)), (f0 + 16, (1, 1, 1.5)), (f0 + 17, (0, 0, 0))])
    cam, tg = camera((0.35, -1.3, 1.55), (0, 0.75, 1.45), lens=45, N=N, to=(0.2, -0.9, 1.6), to_target=(0, 0.75, 1.55))


def safe(N):
    setup(N, sky=(0.2, 0.2, 0.22), dome=0.3)
    rbox("SafeWall", (6, 0.2, 4), (0, 1.0, 2), (0.6, 0.55, 0.5), bevel=0, rough=0.9)
    rbox("SafeBody", (1.0, 0.8, 0.9), (0, 0.6, 1.2), (0.2, 0.22, 0.25), bevel=0.04)
    rbox("SafeIn", (0.8, 0.02, 0.7), (0, 0.205, 1.2), (0.05, 0.05, 0.06), bevel=0)
    ik = _ironkey("IKs")
    ik.location = (0, 0.4, 0.95)
    ik.rotation_euler = (0, 0, math.radians(70))
    ik.scale = (2.5, 2.5, 2.5)
    hinge = bpy.data.objects.new("SafeHinge", None)
    bpy.context.collection.objects.link(hinge)
    hinge.location = (0.5, 0.18, 1.2)
    door = rbox("SafeDoor", (1.0, 0.1, 0.9), (0, 0, 0), (0.26, 0.28, 0.32), bevel=0.03)
    door.parent = hinge
    door.location = (-0.5, -0.05, 0)
    dial = cyl("Dial", 0.12, 0.05, (0, 0, 0), (0.75, 0.76, 0.8), rot=(math.radians(90), 0, 0), rough=0.25, spec=0.8)
    dial.parent = door
    dial.location = (0, -0.07, 0.05)
    for k in range(8):
        a = k / 8 * math.tau
        rbox(f"DT{k}", (0.01, 0.01, 0.03), (0.09 * math.cos(a), 0.09 * math.sin(a), -0.03), (0.1, 0.1, 0.1), bevel=0, parent=dial)
    hd = rbox("Handle", (0.25, 0.04, 0.04), (0.25, -0.08, -0.15), (0.75, 0.76, 0.8), bevel=0.01, parent=door)
    keyseq(hinge, "rotation_euler", [(1, (0, 0, math.radians(-95))), (int(N * 0.15), (0, 0, math.radians(-95))), (int(N * 0.45), (0, 0, 0))])
    keyseq(dial, "rotation_euler", [(int(N * 0.5), (math.radians(90), 0, 0)), (int(N * 0.65), (math.radians(90), math.radians(300), 0)), (int(N * 0.8), (math.radians(90), math.radians(120), 0))])
    particles(50, ((-1.5, 1.5), (-1.5, 0.2), (0.3, 2.5)), color=(1, 1, 0.9), r=0.008, N=N, rise=-0.2, emission=2)
    lt = light("SPOT", (0.8, -2.5, 2.5), 900, 0.2, (1.0, 0.9, 0.75), target=(0, 0.5, 1.2))
    lt.data.spot_size = math.radians(30)
    light("AREA", (-2, -2, 3), 80, 3)
    camera((0.9, -2.2, 1.5), (0, 0.5, 1.15), lens=40, N=N, to=(0.5, -1.6, 1.35), to_target=(0, 0.5, 1.2))


SCENES = {"stefan": stefan, "paper": paper, "typing": typing, "safe": safe}
