"""Tybee Island, 1958: the mid-air collision, the bomb drop, the divers, the beach town."""
import math
import random

from kit import (P, P3, bpy, camera, crowd, cyl, expr, keyseq, kp, light, lib, mat, particles, person, rbox, setup,
                 shake, sphere, text, water_surface, ground, linear, underwater_world)

NAVY = (0.02, 0.03, 0.09)


def bomber(loc, rot=(0, 0, 0), s=1.0, name="B47"):
    """B-47-like six-engine jet bomber, nose toward +x."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = (s, s, s)
    metal = (0.62, 0.64, 0.68)
    f = cyl(name + "Fus", 0.32, 7.0, (0, 0, 0), metal, rot=(0, math.radians(90), 0), rough=0.35, spec=0.6)
    f.parent = root
    nose = sphere(name + "Nose", 0.32, (3.5, 0, 0), metal, rough=0.35)
    nose.scale = (2.0, 1, 1)
    nose.parent = root
    can = sphere(name + "Canopy", 0.2, (2.6, 0, 0.28), (0.25, 0.35, 0.45), rough=0.1, spec=0.9)
    can.scale = (2.0, 0.9, 0.7)
    can.parent = root
    for sgn in (-1, 1):
        w = rbox(f"{name}Wing{sgn}", (1.3, 4.6, 0.08), (-0.3 - 0.9, sgn * 2.4, 0.1), metal, bevel=0.03, parent=root, rot=(0, 0, sgn * 28))
        for k, (dy, dx) in enumerate(((1.4, -0.6), (2.9, -1.4))):
            eng = cyl(f"{name}Eng{sgn}{k}", 0.16 + (0.04 if k == 0 else 0), 0.9, (dx, sgn * dy, -0.22), (0.5, 0.52, 0.55), rot=(0, math.radians(90), 0))
            eng.parent = root
        tl = rbox(f"{name}Stab{sgn}", (0.7, 1.6, 0.06), (-3.2, sgn * 0.85, 0.2), metal, bevel=0.02, parent=root, rot=(0, 0, sgn * 30))
    fin = rbox(name + "Fin", (1.1, 0.07, 1.3), (-3.1, 0, 0.75), metal, bevel=0.02, parent=root, rot=(0, -25, 0))
    rbox(name + "Star", (0.5, 0.08, 0.3), (-0.6, 0, 0.0), (0.15, 0.2, 0.45), bevel=0.01, parent=root).scale = (1, 1.2, 1)
    lt = sphere(name + "Nav", 0.07, (-0.6, 5.0, 0.12), (1, 0.1, 0.1), emission=12)
    lt.parent = root
    return root


def fighter(loc, rot=(0, 0, 0), s=1.0, name="F86"):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = tuple(math.radians(a) for a in rot)
    root.scale = (s, s, s)
    metal = (0.75, 0.76, 0.78)
    f = cyl(name + "Fus", 0.25, 3.2, (0, 0, 0), metal, rot=(0, math.radians(90), 0), rough=0.3, spec=0.7)
    f.parent = root
    n = sphere(name + "Nose", 0.25, (1.6, 0, 0), metal)
    n.scale = (1.4, 1, 1)
    n.parent = root
    for sgn in (-1, 1):
        rbox(f"{name}W{sgn}", (0.9, 2.0, 0.06), (0.0, sgn * 1.1, -0.05), metal, bevel=0.02, parent=root, rot=(0, 0, sgn * 30))
    rbox(name + "Fin", (0.6, 0.06, 0.8), (-1.4, 0, 0.45), metal, bevel=0.02, parent=root, rot=(0, -30, 0))
    c = sphere(name + "Can", 0.17, (0.7, 0, 0.2), (0.25, 0.35, 0.45), rough=0.1)
    c.scale = (1.8, 0.9, 0.9)
    c.parent = root
    return root


def _night(N, stars=True):
    setup(N, sky=(0.03, 0.05, 0.14), dome=0.25)
    if stars:
        P.starfield(500, r=80, seed=11)
    moon = sphere("Moon", 3.0, (40, 60, 30), (0.95, 0.93, 0.85), emission=3)
    light("SUN", (0, 0, 20), 1.2, 2, (0.6, 0.7, 1.0), target=(5, 3, 0))
    return moon


def _clouds_below(z=-14, n=40, seed=5):
    rnd = random.Random(seed)
    m = mat("NightCloud", (0.25, 0.28, 0.4), rough=0.9)
    for i in range(n):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rnd.uniform(2, 5), location=(rnd.uniform(-60, 60), rnd.uniform(-20, 60), z + rnd.uniform(-1, 1)), segments=16, ring_count=8)
        o = bpy.context.object
        o.scale = (1.6, 1.0, 0.35)
        o.data.materials.append(m)


def collision(N):
    _night(N)
    _clouds_below()
    b = bomber((0, 0, 0), rot=(0, 0, 0))
    keyseq(b, "location", [(1, (-2, 0, 0)), (N, (6, 0, 0))])
    linear(b)
    fj = fighter((0, 0, 0), rot=(0, 0, 10), s=0.9)
    hit = int(N * 0.45)
    keyseq(fj, "location", [(1, (-14, 7.5, 1.2)), (hit, (1.2, 4.7, 0.35)), (N, (8, 6.5, -2.0))])
    keyseq(fj, "rotation_euler", [(1, (0, 0, math.radians(-12))), (hit, (0, 0, math.radians(-8))), (N, (math.radians(70), math.radians(20), math.radians(10)))])
    # sparks + a burst of fire at the wing
    rnd = random.Random(3)
    fire = mat("Spark", (1.0, 0.55, 0.1), emission=25)
    for i in range(40):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=rnd.uniform(0.03, 0.08), subdivisions=1, location=(0, 0, 0))
        sp = bpy.context.object
        sp.data.materials.append(fire)
        p0 = (2.0 + rnd.uniform(-0.3, 0.3), 4.5, 0.2)
        p1 = (p0[0] - rnd.uniform(1, 5), p0[1] + rnd.uniform(-2, 2), p0[2] + rnd.uniform(-2, 1.5))
        keyseq(sp, "scale", [(1, (0, 0, 0)), (hit - 1, (0, 0, 0)), (hit, (1, 1, 1)), (hit + 14, (0.2, 0.2, 0.2)), (hit + 18, (0, 0, 0))])
        keyseq(sp, "location", [(hit, p0), (hit + 18, p1)])
    fl = light("POINT", (2.0, 4.5, 0.6), 0, 0.5, (1.0, 0.6, 0.2))
    keyseq(fl.data, "energy", [(hit - 1, 0), (hit, 9000), (hit + 10, 1500), (N, 0)])
    cam, tg = camera((-4, -9, 2.2), (0, 2, 0), lens=32)
    tg.parent = b
    tg.location = (0.5, 2.5, 0)
    keyseq(cam, "location", [(1, (-9, -12, 5.5)), (N, (-2, -13, 4.5))])
    shake(cam, hit, hit + 16, amp=0.25)


def bombdrop(N):
    setup(N, sky=(0.07, 0.1, 0.22), dome=0.5)
    P.starfield(400, r=80, seed=11)
    sphere("Moon", 2.5, (30, 60, 6), (0.95, 0.93, 0.85), emission=4)
    light("SUN", (0, 0, 20), 3.0, 2, (0.65, 0.75, 1.0), target=(5, 3, 0))
    sea = water_surface(size=400, color=(0.03, 0.08, 0.16), N=N, z=-18)
    b = bomber((0, 0, 0), rot=(0, 0, 0))
    keyseq(b, "location", [(1, (-3, 0, 0)), (N, (4, 0, 0))])
    linear(b)
    bm = mat("Bomb", (0.35, 0.37, 0.35), rough=0.5)
    bomb = cyl("Bomb", 0.28, 1.6, (0, 0, 0), (0.35, 0.37, 0.35), rot=(0, math.radians(90), 0))
    nose = sphere("BombNose", 0.28, (0.8, 0, 0), (0.35, 0.37, 0.35))
    nose.scale = (1.3, 1, 1)
    nose.parent = bomb
    nose.location = (0, 0, 0.8)
    for k in range(4):
        fin = rbox(f"BFin{k}", (0.03, 0.4, 0.4), (0, 0, -0.85), (0.3, 0.32, 0.3), bevel=0.0, parent=bomb, rot=(0, 0, 45 * k))
    rel = int(N * 0.15)
    keyseq(bomb, "location", [(1, (-3, 0, -0.35)), (rel, (-3 + 7 * rel / N, 0, -0.35)), (N, (1.5, 0, -17.6))])
    keyseq(bomb, "rotation_euler", [(rel, (0, math.radians(90), 0)), (N, (0, math.radians(155), 0))])
    for sgn in (-1, 1):  # bomb-bay doors
        d = rbox(f"Bay{sgn}", (1.8, 0.3, 0.04), (0, sgn * 0.15, -0.31), (0.55, 0.57, 0.6), bevel=0.01, parent=b)
        keyseq(d, "rotation_euler", [(1, (0, 0, 0)), (rel - 4, (math.radians(sgn * 70), 0, 0))])
    cam, tg = camera((-2, -16, -4), (-1, 0, -1), lens=30)
    keyseq(tg, "location", [(1, (-1.5, 0, -1.0)), (int(N * 0.25), (-1.0, 0, -2.0)), (N, (1.0, 0, -13.0))])
    keyseq(cam, "location", [(1, (-3, -17, -3)), (N, (-1, -17, -9))])
    # splash when it hits the water
    rnd = random.Random(2)
    wm = mat("Splash", (0.85, 0.92, 1.0), emission=0.6)
    for i in range(18):
        bpy.ops.mesh.primitive_ico_sphere_add(radius=rnd.uniform(0.1, 0.3), subdivisions=1, location=(1.5, 0, -17.8))
        d = bpy.context.object
        d.data.materials.append(wm)
        a = rnd.uniform(0, math.tau)
        keyseq(d, "scale", [(1, (0, 0, 0)), (N - 3, (0, 0, 0)), (N - 2, (1, 1, 1))])
        keyseq(d, "location", [(N - 2, (1.5, 0, -17.8)), (N, (1.5 + math.cos(a) * 1.5, math.sin(a) * 1.5, -16.2 + rnd.uniform(0, 1.2)))])


def _diver(name, loc, rot, N, seed):
    J = person("diver", loc=loc, rot=rot, name=name, N=N, seed=seed, head=1.1)
    J["root"].rotation_euler.x = math.radians(-75)
    tank = cyl(name + "Tank", 0.1, 0.55, (0, 0.22, 1.2), (0.85, 0.75, 0.1))
    tank.parent = J["root"]
    tank.location = (0, 0.24, 1.15)
    mask = sphere(name + "Mask", 0.12, (0, 0, 0), (0.3, 0.6, 0.8), rough=0.05)
    mask.parent = J["head"]
    mask.location = (0, -0.17, 0.24)
    mask.scale = (1.2, 0.5, 0.7)
    for f in range(1, N + 1, 10):  # flutter kicks
        s = 1 if (f // 10) % 2 else -1
        kp(J, f, hip_L=(15 * s, 0, 0), hip_R=(-15 * s, 0, 0), shoulder_R=(-150, 10, 0), elbow_R=(-10, 0, 0))
    spot = light("SPOT", (0, 0, 0), 600, 0.05, (0.9, 0.95, 1.0))
    spot.data.spot_size = math.radians(30)
    spot.parent = J["wrist_R"]
    spot.location = (0, 0, -0.1)
    spot.rotation_euler = (math.radians(0), 0, 0)
    return J


def divers(N):
    setup(N, sky=(0.02, 0.12, 0.2), dome=0.6)
    underwater_world((0.05, 0.35, 0.45), density=0.025)
    light("SUN", (0, 0, 20), 2.5, 5, (0.6, 0.85, 1.0), target=(0, 3, 0))
    rbox("Mud", (80, 80, 0.2), (0, 0, -0.1), (0.25, 0.22, 0.17), bevel=0, rough=1.0)
    rnd = random.Random(8)
    for i in range(40):
        r = sphere(f"Rock{i}", rnd.uniform(0.1, 0.4), (rnd.uniform(-8, 8), rnd.uniform(-2, 12), 0), (0.3, 0.28, 0.24), seg=10, rough=1.0)
        r.scale = (1, 1, 0.5)
    for i in range(25):
        cyl(f"Weed{i}", 0.03, rnd.uniform(0.4, 1.2), (rnd.uniform(-8, 8), rnd.uniform(0, 12), 0.4), (0.2, 0.45, 0.25))
    j1 = _diver("DiverA", (-1.5, 2.5, 1.6), 200, N, 1)
    j2 = _diver("DiverB", (1.2, 4.0, 2.1), 160, N, 2)
    keyseq(j1["root"], "location", [(1, (-1.5, 2.5, 1.6)), (N, (-0.6, 4.0, 1.5))])
    keyseq(j2["root"], "location", [(1, (1.4, 4.0, 2.1)), (N, (0.9, 5.4, 1.9))])
    for j in (j1, j2):
        keyseq(j["root"], "rotation_euler", [(1, (math.radians(-75), 0, j["root"].rotation_euler.z)), (N, (math.radians(-75), 0, j["root"].rotation_euler.z + math.radians(25)))])
    light("AREA", (0, 3, 8), 1500, 12, (0.5, 0.8, 1.0))
    particles(40, ((-5, 5), (0, 8), (0, 4)), color=(0.8, 0.9, 1.0), r=0.015, N=N, rise=1.0, emission=1.0)
    camera((0, -4.5, 1.6), (0, 4, 1.2), lens=28, N=N, to=(0.3, -3.5, 1.7))


def beach(N):
    setup(N, sky=(0.55, 0.78, 0.98), dome=0.9)
    light("SUN", (0, 0, 10), 4, 2, (1.0, 0.95, 0.85), target=(2, 4, 0))
    rbox("Sand", (200, 60, 0.2), (0, 32, -0.1), (0.93, 0.83, 0.6), bevel=0, rough=0.9)
    sea = water_surface(size=200, color=(0.1, 0.45, 0.6), N=N, z=0.0)
    sea.location = (0, -98, 0.02)
    rnd = random.Random(4)
    cols = [(0.95, 0.3, 0.3), (0.2, 0.5, 0.9), (1.0, 0.85, 0.2), (0.3, 0.75, 0.45), (0.95, 0.55, 0.75)]
    for i in range(14):
        x, y = rnd.uniform(-14, 14), rnd.uniform(2.5, 8)
        cyl(f"UPole{i}", 0.03, 1.8, (x, y, 0.9), (0.9, 0.9, 0.9))
        u = sphere(f"Umb{i}", 0.9, (x, y, 1.8), rnd.choice(cols), seg=16)
        u.scale = (1, 1, 0.35)
        rbox(f"Towel{i}", (0.7, 1.4, 0.02), (x + 0.6, y - 0.3, 0.01), rnd.choice(cols), bevel=0)
    for i in range(9):  # beach-front buildings
        h = rnd.uniform(3, 7)
        rbox(f"Hotel{i}", (3.5, 3, h), (-16 + i * 4, 15, h / 2), rnd.choice([(0.95, 0.92, 0.85), (0.9, 0.75, 0.65), (0.75, 0.85, 0.9)]), bevel=0.05)
        for r_ in range(int(h // 1.2)):
            rbox(f"HW{i}_{r_}", (3.0, 0.05, 0.4), (-16 + i * 4, 13.48, 1.0 + r_ * 1.2), (0.35, 0.55, 0.7), bevel=0)
    ppl = crowd(10, center=(0, 3.5, 0), spread=(9, 2), N=N, seed=21, face=0)
    for k, J in enumerate(ppl):
        kp(J, 1, shoulder_R=(-150 if k % 3 == 0 else -20, 10, 0))
        kp(J, 24 + 6 * k, shoulder_R=(-170 if k % 3 == 0 else -10, 25, 0))
    cyl("Lifeguard", 0.08, 2.5, (8, 5, 1.25), (0.9, 0.2, 0.15))
    rbox("LGBox", (1.2, 1.2, 0.8), (8, 5, 2.6), (0.95, 0.95, 0.9), bevel=0.05)
    camera((0, -12, 2.4), (0, 6, 1.2), lens=32, N=N, to=(1.5, -9.0, 2.0), to_target=(1.0, 6, 1.0))


SCENES = {"collision": collision, "bombdrop": bombdrop, "divers": divers, "beach": beach}
