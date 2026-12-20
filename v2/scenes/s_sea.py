"""San José: the ocean, the battle, the sinking, the robot sub at 600 m."""
import math
import random

from kit import (GOLD, P, P2, P3, bpy, camera, coin, cyl, keyseq, light, lib, mat, particles, rbox, setup, shake,
                 sphere, water_surface, underwater_world, linear)


def _galleon(loc, rot=0, s=1.0, name="Galleon", flags=True):
    root = P.ship(loc, s=s, decks=2, cannons=True, rot=(0, 0, rot), name=name)
    try:
        P3.ship_details(root, decks=2)
    except Exception:
        pass
    for o in list(root.children_recursive):
        if any(k in o.name for k in ("Swe", "Pennant", "Flag", "Ensign")):
            for q in [o] + list(o.children_recursive):
                q.hide_render = True
    # simple period flag on the main mast top
    fl = rbox(name + "Ens", (0.02, 0.9, 0.55), (0, 0, 0), (0.97, 0.97, 0.95) if flags == "spain" else (0.8, 0.1, 0.1), bevel=0)
    fl.parent = root
    fl.location = (-2.6, -0.45, 3.2)
    if flags == "spain":
        for a in (33, -33):
            rbox(name + f"X{a}", (0.025, 1.0, 0.07), (0, 0, 0), (0.8, 0.1, 0.1), bevel=0, parent=fl, rot=(a, 0, 0))
    return root


def _chest(loc, name="Chest"):
    c = rbox(name, (0.7, 0.45, 0.4), loc, (0.45, 0.28, 0.12), bevel=0.03)
    rbox(name + "Lid", (0.72, 0.47, 0.12), (0, 0, 0.26), (0.4, 0.25, 0.1), bevel=0.04, parent=c, rot=(-25, 0, 0))
    for x in (-0.25, 0.25):
        rbox(f"{name}Band{x}", (0.06, 0.47, 0.42), (x, 0, 0), GOLD, bevel=0.01, parent=c)
    return c


def _seabed(center=(0, 6, -8), size=60, color=(0.55, 0.5, 0.38), seed=3, coins=40):
    rbox("Seabed", (size, size, 0.2), (center[0], center[1], center[2] - 0.1), color, bevel=0, rough=1.0)
    rnd = random.Random(seed)
    for i in range(30):
        r = sphere(f"SB{i}", rnd.uniform(0.2, 0.7), (center[0] + rnd.uniform(-10, 10), center[1] + rnd.uniform(-4, 12), center[2]), tuple(c * 0.8 for c in color), seg=10, rough=1.0)
        r.scale = (1, 1, 0.4)
    for i in range(coins):
        coin((center[0] + rnd.gauss(0, 1.3), center[1] + rnd.gauss(0, 1.3), center[2] + 0.03), r=0.09, rot=(rnd.uniform(-20, 20), rnd.uniform(-20, 20), 0), mark=False, name=f"SC{i}")


def ocean(N):
    setup(N, sky=(0.5, 0.75, 0.98), dome=0.9)
    light("SUN", (0, 0, 10), 4, 2, (1.0, 0.96, 0.9), target=(1, 3, 0))
    sea = water_surface(size=300, color=(0.05, 0.35, 0.55), N=N, z=0.0)
    m = sea.data.materials[0]
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Transmission Weight"].default_value = 0.85
    b.inputs["IOR"].default_value = 1.33
    m.surface_render_method = "BLENDED" if hasattr(m, "surface_render_method") else None
    # water volume below the surface
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, -15))
    vol = bpy.context.object
    vol.scale = (300, 300, 30)
    vm = bpy.data.materials.new("SeaVol")
    vm.use_nodes = True
    nt = vm.node_tree
    nt.nodes.remove(nt.nodes["Principled BSDF"])
    v = nt.nodes.new("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value = (*lib.srgb((0.1, 0.5, 0.6)), 1)
    v.inputs["Density"].default_value = 0.05
    nt.links.new(v.outputs[0], nt.nodes["Material Output"].inputs["Volume"])
    vol.data.materials.append(vm)
    _seabed(center=(0, 8, -7))
    _chest((0.4, 8, -6.7))
    light("AREA", (0, 8, -2), 2000, 8, (0.6, 0.9, 1.0), target=(0, 8, -7))
    camera((0, -6, 3), (0, 8, 0.5), lens=28, N=N, to=(0, 2.5, -4.2), to_target=(0.3, 9, -7.0))


def battle(N):
    setup(N, sky=(0.95, 0.65, 0.4), dome=0.8)
    light("SUN", (0, 0, 10), 3.0, 2, (1.0, 0.8, 0.6), target=(3, 6, 0))
    water_surface(size=400, color=(0.1, 0.25, 0.4), N=N, z=0.0)
    sj = _galleon((2.5, 8, 0.6), rot=-10, s=1.1, name="SanJose", flags="spain")
    br = _galleon((-6, 4, 0.6), rot=15, s=0.9, name="British")
    for o, ph in ((sj, 0), (br, 1.5)):
        P3.bob(o, N, rot=1.5, z=0.06, period=2.8, phase=ph)
    rnd = random.Random(4)
    smoke_m = mat("CannonSmoke", (0.85, 0.85, 0.82), rough=0.9)
    for i in range(8):  # cannon puffs from the British ship
        f0 = 4 + i * int(N * 0.06)
        p = (-6 + rnd.uniform(-1.5, 1.5) + 1.2, 4 + rnd.uniform(-0.5, 0.5) + 1.0, 1.0)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.4, location=p, segments=12, ring_count=6)
        sm = bpy.context.object
        sm.data.materials.append(smoke_m)
        keyseq(sm, "scale", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 3, (1, 1, 1)), (f0 + 30, (2.5, 2.5, 2.0))])
        keyseq(sm, "location", [(f0, p), (f0 + 30, (p[0] + 0.5, p[1] + 1.0, p[2] + 1.2))])
        fl = sphere(f"Flash{i}", 0.25, p, (1.0, 0.8, 0.3), emission=20)
        keyseq(fl, "scale", [(1, (0, 0, 0)), (f0 - 1, (0, 0, 0)), (f0, (1, 1, 1)), (f0 + 3, (0, 0, 0))])
    boom = int(N * 0.6)
    fb = P2.fireball((2.5, 8, 2.2), s=1.6, name="Boom")
    for o in (fb if isinstance(fb, (tuple, list)) else [fb]):
        keyseq(o, "scale", [(1, (0, 0, 0)), (boom - 1, (0, 0, 0)), (boom + 6, (1.6, 1.6, 1.6)), (N, (2.4, 2.4, 2.2))])
    lt = light("POINT", (2.5, 6.5, 3), 0, 1, (1.0, 0.6, 0.2))
    keyseq(lt.data, "energy", [(boom - 1, 0), (boom + 2, 40000), (N, 8000)])
    for i in range(30):  # debris
        d = rbox(f"Debris{i}", (rnd.uniform(0.1, 0.4), 0.08, rnd.uniform(0.1, 0.5)), (2.5, 8, 2), (0.35, 0.22, 0.1), bevel=0.01)
        tgt = (2.5 + rnd.uniform(-5, 5), 8 + rnd.uniform(-3, 3), rnd.uniform(1, 6))
        keyseq(d, "scale", [(1, (0, 0, 0)), (boom, (0, 0, 0)), (boom + 1, (1, 1, 1))])
        keyseq(d, "location", [(boom, (2.5, 8, 2)), (N, tgt)])
        keyseq(d, "rotation_euler", [(boom, (0, 0, 0)), (N, (rnd.uniform(-6, 6), rnd.uniform(-6, 6), 0))])
    cam, tg = camera((-4, -10, 3.5), (0, 6, 1.5), lens=30, N=N, to=(-2, -9, 3.0), to_target=(1.0, 7, 1.8))
    shake(cam, boom, boom + 14, amp=0.3)


def sinking(N):
    setup(N, sky=(0.02, 0.12, 0.2), dome=0.5)
    underwater_world((0.05, 0.3, 0.42), density=0.03)
    light("SUN", (0, 0, 20), 2.5, 5, (0.6, 0.85, 1.0), target=(0, 3, 0))
    sj = _galleon((0, 6, 6), rot=0, s=1.0, name="Sunk", flags="spain")
    keyseq(sj, "location", [(1, (0, 6, 7)), (N, (0, 6, 1.5))])
    keyseq(sj, "rotation_euler", [(1, (math.radians(8), math.radians(-10), 0)), (N, (math.radians(20), math.radians(-25), math.radians(8)))])
    _seabed(center=(0, 6, -3), coins=10)
    rnd = random.Random(7)
    for i in range(30):  # coins tumbling down
        c = coin((0, 0, 0), r=0.09, rot=(0, 0, 0), mark=False, name=f"Fall{i}")
        x, y = rnd.uniform(-2.5, 2.5), 6 + rnd.uniform(-1, 1)
        z0 = rnd.uniform(4, 7)
        keyseq(c, "location", [(1, (x, y, z0)), (N, (x + rnd.uniform(-0.5, 0.5), y, z0 - rnd.uniform(3, 6)))])
        keyseq(c, "rotation_euler", [(1, (0, 0, 0)), (N, (rnd.uniform(-8, 8), rnd.uniform(-8, 8), 0))])
    particles(50, ((-3, 3), (4, 8), (0, 6)), color=(0.85, 0.95, 1.0), r=0.03, N=N, rise=3.0, emission=1.0, name="Bubble")
    light("AREA", (0, 3, 10), 1500, 10, (0.5, 0.8, 1.0))
    camera((0, -5, 1.2), (0, 6, 3.5), lens=26, N=N, to=(0.5, -4, 0.6), to_target=(0, 6, 2.2))


def rov(N):
    setup(N, sky=(0.0, 0.03, 0.05), dome=0.25)
    underwater_world((0.04, 0.2, 0.28), density=0.025)
    light("AREA", (0, 2, 6), 500, 8, (0.4, 0.7, 0.9))
    _seabed(center=(0, 4, 0), color=(0.4, 0.37, 0.3), coins=60)
    for i, (x, y, r) in enumerate(((-1.2, 3.5, 20), (1.0, 4.8, -30), (0.2, 6.0, 80))):
        c = cyl(f"Cannon{i}", 0.16, 1.6, (x, y, 0.15), (0.12, 0.13, 0.12), rot=(math.radians(90), 0, math.radians(r)), rough=0.8)
    for i in range(4):
        rbox(f"Plank{i}", (2.0, 0.25, 0.08), (-2 + i * 1.3, 6.5 + 0.3 * i, 0.05), (0.25, 0.18, 0.1), bevel=0.01, rot=(0, 0, 15 * i))
    jar = cyl("Jar", 0.18, 0.5, (1.8, 3.5, 0.25), (0.6, 0.45, 0.3), rot=(math.radians(70), 0, math.radians(40)))
    # the ROV: a yellow box with two lamps, drifting forward
    rv = rbox("ROV", (0.9, 0.6, 0.5), (0, 0, 0), (0.95, 0.75, 0.1), bevel=0.05)
    keyseq(rv, "location", [(1, (0.4, 0.0, 1.6)), (N, (0.2, 2.2, 1.3))])
    for sx in (-0.3, 0.3):
        sphere(f"RovLamp{sx}", 0.06, (0, 0, 0), (1, 1, 0.95), emission=20).parent = rv
        bpy.data.objects[f"RovLamp{sx}"].location = (sx, 0.32, -0.15)
        sp = light("SPOT", (0, 0, 0), 1500, 0.05, (0.95, 0.97, 1.0))
        sp.data.spot_size = math.radians(50)
        sp.parent = rv
        sp.location = (sx, 0.35, -0.15)
        sp.rotation_euler = (math.radians(-60), 0, 0)
    for i in range(2):
        cyl(f"Thr{i}", 0.08, 0.3, (0, 0, 0), (0.1, 0.1, 0.1), rot=(math.radians(90), 0, 0)).parent = rv
        bpy.data.objects[f"Thr{i}"].location = (-0.4 + 0.8 * i, -0.3, 0.1)
    particles(70, ((-3, 3), (0, 7), (0.2, 3)), color=(0.8, 0.9, 1.0), r=0.012, N=N, rise=0.4, emission=1.0, name="Snow")
    camera((1.6, -2.6, 2.3), (0, 4, 0.3), lens=28, N=N, to=(1.0, -1.0, 2.0), to_target=(0, 5, 0.2))


SCENES = {"ocean": ocean, "battle": battle, "sinking": sinking, "rov": rov}
