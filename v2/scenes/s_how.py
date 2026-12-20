"""Howells' landfill, the robot-dog plan, the pizza guy."""
import math
import random

from kit import (GOLD, P, P2, bpy, camera, coin, crowd, cyl, drive, expr, ground, keyseq, kp, light, lib, mat,
                 particles, person, plant, rbox, room, setup, sphere, text, trash_pile, walk, window, linear)


def _landfill(N, seed=4):
    setup(N, sky=(0.62, 0.72, 0.85), dome=0.8)
    light("SUN", (0, 0, 10), 3.5, 3, (1.0, 0.95, 0.88), target=(2, 4, 0))
    ground((0.42, 0.38, 0.3))
    trash_pile((0, 6, 0), n=320, rad=7, h=3.2, seed=seed)
    trash_pile((-9, 12, 0), n=60, rad=5, h=2.5, seed=seed + 1)
    trash_pile((9, 11, 0), n=60, rad=5, h=2.5, seed=seed + 2)
    for i in range(6):  # gulls
        g = rbox(f"Gull{i}", (0.4, 0.08, 0.04), (0, 0, 0), (0.95, 0.95, 0.95), bevel=0.01)
        r = random.Random(i)
        p0 = (r.uniform(-8, 8), r.uniform(4, 10), r.uniform(4, 7))
        keyseq(g, "location", [(1, p0), (N, (p0[0] + r.uniform(-3, 3), p0[1] + 1, p0[2] + r.uniform(-0.5, 0.5)))])
        for f in range(1, N, 6):
            g.rotation_euler = (math.radians(25 if (f // 6) % 2 else -25), 0, 0)
            g.keyframe_insert("rotation_euler", frame=f)
    # a yellow digger on the side
    rbox("Digger", (1.6, 1.0, 0.9), (-5, 2, 0.6), (0.95, 0.72, 0.1), bevel=0.05)
    rbox("DigCab", (0.8, 0.9, 0.8), (-5.3, 2, 1.4), (0.95, 0.72, 0.1), bevel=0.05)
    rbox("DigArm", (2.0, 0.2, 0.2), (-3.6, 2, 1.6), (0.95, 0.72, 0.1), bevel=0.03, rot=(0, -25, 0))
    for x in (-5.5, -4.5):
        cyl(f"Wheel{x}", 0.32, 1.1, (x, 2, 0.32), (0.1, 0.1, 0.1), rot=(math.radians(90), 0, 0))


def landfill(N):
    _landfill(N)
    # x-ray cut: a glowing drive deep inside the pile, pulsing
    d = drive((0.4, 0.9, 2.35), s=3.0, name="Lost")
    d.rotation_euler = (math.radians(20), math.radians(-15), math.radians(30))
    g = sphere("LostGlow", 0.35, (0.4, 1.15, 2.2), GOLD, emission=3)
    keyseq(g, "scale", [(f, ((1.0 if (f // 12) % 2 else 0.75),) * 3) for f in range(1, N + 1, 12)])
    lt = light("POINT", (0.4, 0.2, 2.8), 400, 0.5, (1.0, 0.75, 0.3))
    camera((-2, -12, 7), (0, 4, 2.0), lens=35, N=N, to=(-0.5, -6.5, 4.0), to_target=(0.3, 1.2, 2.0))


def _robodog(name, loc, rot, N, seed):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot))
    body = rbox(name + "B", (0.7, 0.3, 0.22), (0, 0, 0.55), (0.95, 0.8, 0.1), bevel=0.06, parent=root)
    head = rbox(name + "H", (0.22, 0.22, 0.16), (0.42, 0, 0.62), (0.15, 0.15, 0.17), bevel=0.04, parent=root)
    eye = rbox(name + "E", (0.02, 0.15, 0.04), (0.53, 0, 0.64), (0.3, 0.8, 1.0), bevel=0, emission=6, parent=root)
    legs = []
    for i, (x, y) in enumerate(((0.28, 0.14), (0.28, -0.14), (-0.28, 0.14), (-0.28, -0.14))):
        piv = bpy.data.objects.new(f"{name}P{i}", None)
        bpy.context.collection.objects.link(piv)
        piv.parent = root
        piv.location = (x, y, 0.5)
        rbox(f"{name}L{i}", (0.07, 0.07, 0.5), (0, 0, -0.25), (0.15, 0.15, 0.17), bevel=0.02, parent=piv)
        for f in range(1, N + 1, 6):
            s = (1 if (f // 6) % 2 else -1) * (1 if i in (0, 3) else -1)
            piv.rotation_euler = (0, math.radians(25 * s), 0)
            piv.keyframe_insert("rotation_euler", frame=f)
    return root


def robodogs(N):
    _landfill(N, seed=7)
    for k, (x, y, r) in enumerate(((-2.5, 1.0, 20), (0.0, 0.0, 5), (2.5, 1.2, -15))):
        dg = _robodog(f"Dog{k}", (x, y, 0), 90 + r, N, k)
        keyseq(dg, "location", [(1, (x, y, 0)), (N, (x + 0.3 * math.sin(math.radians(r)), y + 2.2, 0))])
        sc = rbox(f"Scan{k}", (0.02, 2.0, 0.02), (0, 0, 0), (0.3, 0.9, 1.0), bevel=0, emission=8)
        sc.parent = dg
        sc.location = (1.0, 0, 0.05)
    J = person("howells", loc=(-1.3, -1.6, 0), rot=-20, name="Howells", N=N, head=1.25)
    tab = rbox("Tablet", (0.3, 0.02, 0.22), (0, 0, 0), (0.1, 0.1, 0.12), bevel=0.01)
    tab.parent = J["wrist_L"]
    tab.location = (0, -0.08, -0.08)
    expr(J, "grin", 1)
    kp(J, 1, shoulder_L=(-70, -10, 0), elbow_L=(-60, 0, 0), shoulder_R=(-90, 30, 0), elbow_R=(-10, 0, 0), head=(0, 0, 25))
    kp(J, int(N * 0.5), shoulder_R=(-110, 40, 0), elbow_R=(-5, 0, 0), head=(0, 0, 35))
    kp(J, N, shoulder_R=(-95, 35, 0), elbow_R=(-15, 0, 0), head=(-5, 0, 10))
    camera((-3.5, -6.5, 2.0), (0, 1.5, 0.9), lens=30, N=N, to=(-2.2, -5.5, 1.8), to_target=(0.2, 2.0, 0.8))


def _pizza(name, loc, s=1.0):
    p = cyl(name, 0.32 * s, 0.04 * s, loc, (0.92, 0.7, 0.35))
    cyl(name + "Sauce", 0.28 * s, 0.045 * s, loc, (0.85, 0.25, 0.12))
    cyl(name + "Cheese", 0.26 * s, 0.05 * s, loc, (1.0, 0.88, 0.45))
    rnd = random.Random(len(name))
    for i in range(7):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(0, 0.2) * s
        cyl(f"{name}Pep{i}", 0.04 * s, 0.055 * s, (loc[0] + r * math.cos(a), loc[1] + r * math.sin(a), loc[2]), (0.75, 0.12, 0.08))
    return p


def pizza(N):
    setup(N, sky=(0.95, 0.9, 0.82))
    room(wall=(0.98, 0.92, 0.75), floor=(0.75, 0.6, 0.45))
    window(1.5, 3.2, z=2.2, w=1.8, h=1.4, sky=(0.45, 0.75, 1.0), hill=(0.95, 0.85, 0.6))
    for x in (1.0, 2.0):  # palm trees outside
        rbox(f"Palm{x}", (0.06, 0.02, 0.9), (x, 3.03, 2.0), (0.5, 0.35, 0.2), bevel=0, emission=0.8)
        sphere(f"Frond{x}", 0.25, (x, 3.03, 2.5), (0.2, 0.6, 0.25), emission=0.8).scale = (1.6, 0.1, 0.5)
    rbox("Table", (1.6, 0.9, 0.06), (0, 1.3, 0.75), (0.85, 0.85, 0.82), bevel=0.02)
    for x in (-0.7, 0.7):
        rbox(f"TL{x}", (0.06, 0.8, 0.75), (x, 1.3, 0.37), (0.6, 0.6, 0.62), bevel=0.01)
    for k, x in enumerate((-0.4, 0.4)):
        rbox(f"Box{k}", (0.68, 0.68, 0.03), (x, 1.3, 0.8), (0.95, 0.95, 0.92), bevel=0.01)
        _pizza(f"Pizza{k}", (x, 1.3, 0.84))
    J = person("laszlo", loc=(0.0, 2.1, 0), rot=180 + 180, name="Laszlo", N=N, head=1.25)
    J["root"].rotation_euler.z = math.radians(0)
    J["root"].location = (0, 2.0, 0)
    expr(J, "grin", 1)
    for k, f in enumerate(range(1, N, 20)):  # happy little dance of the arms
        s = 1 if k % 2 else -1
        kp(J, f, shoulder_L=(-20, -140 + 15 * s, 0), elbow_L=(-25, 0, 0), shoulder_R=(-20, 140 + 15 * s, 0), elbow_R=(-25, 0, 0), head=(0, 10 * s, 0), chest=(0, 4 * s, 0))
    for i in range(10):
        c = coin((0.9 + (i % 3) * 0.1, 1.2, 0.79 + 0.025 * i), r=0.07, rot=(0, 0, 0), mark=False, name=f"Stack{i}")
    lib.key_light(650, loc=(-3, -4, 5), size=5)
    lib.key_light(400, loc=(1.5, 4.5, 2.5), size=3)
    camera((0.6, -2.4, 1.8), (0, 1.6, 1.1), lens=30, N=N, to=(0.2, -1.8, 1.75), to_target=(0, 1.6, 1.15))


SCENES = {"landfill": landfill, "robodogs": robodogs, "pizza": pizza}
