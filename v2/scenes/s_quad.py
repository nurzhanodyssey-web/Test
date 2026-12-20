"""QuadrigaCX: the CEO, the locked wallets, nobody knows, the empty vault."""
import math
import random

from kit import (GOLD, P, bpy, camera, coin, cyl, drive, expr, keyseq, kp, light, lib, mat, particles, person, rbox,
                 room, scale_pop, setup, sphere, text, window, plant, linear)


def cotten(N):
    setup(N, sky=(0.85, 0.88, 0.92))
    room(wall=(0.82, 0.85, 0.9), floor=(0.35, 0.37, 0.42), boards=False)
    rbox("Screen", (3.2, 0.08, 1.8), (-0.4, 3.05, 2.2), (0.05, 0.07, 0.12), bevel=0.02)
    for k, h in enumerate((0.3, 0.45, 0.4, 0.7, 0.65, 0.9, 1.2)):
        rbox(f"Bar{k}", (0.25, 0.02, h), (-1.6 + k * 0.4, 3.0, 1.45 + h / 2), (0.15, 0.85, 0.35), bevel=0, emission=2.0)
    # Canadian-style flag on a stand: red-white-red with a red maple shape
    cyl("FlagPole", 0.025, 2.4, (2.2, 2.6, 1.2), (0.8, 0.8, 0.8))
    for k, (dx, c) in enumerate(((-0.33, (0.85, 0.1, 0.12)), (0.0, (0.97, 0.97, 0.97)), (0.33, (0.85, 0.1, 0.12)))):
        rbox(f"Flag{k}", (0.33, 0.02, 0.6), (2.55 + dx, 2.6, 2.05), c, bevel=0)
    leaf = sphere("Maple", 0.11, (2.55, 2.585, 2.05), (0.85, 0.1, 0.12), seg=8)
    leaf.scale = (1, 0.2, 1.1)
    P.desk((0.6, 1.5, 0), w=1.8, d=0.8, color=(0.25, 0.25, 0.28))
    P.monitor((0.9, 1.7, 0.78), w=0.6, h=0.36)
    rbox("Laptop", (0.45, 0.3, 0.02), (0.2, 1.4, 0.8), (0.75, 0.75, 0.78), bevel=0.01)
    plant((-2.4, 2.4, 0), 1.2)
    window(3.2, 3.2, z=2.2, w=1.3, h=1.4, sky=(0.5, 0.65, 0.85), hill=None)
    J = person("cotten", loc=(-0.2, 0.9, 0), rot=10, name="Cotten", N=N, head=1.25)
    expr(J, "smile", 1)
    expr(J, "grin", int(N * 0.45))
    kp(J, 1, head=(0, 0, 10), shoulder_R=(-60, 20, 0), elbow_R=(-70, 0, 0), shoulder_L=(-10, -10, 0))
    kp(J, int(N * 0.3), head=(-5, 0, -12), shoulder_R=(-90, 40, 0), elbow_R=(-40, 0, 0), shoulder_L=(-50, -30, 0), elbow_L=(-60, 0, 0))
    kp(J, int(N * 0.6), head=(-2, 0, 15), shoulder_R=(-120, 50, 0), elbow_R=(-20, 0, 0), shoulder_L=(-20, -10, 0), elbow_L=(-30, 0, 0))
    kp(J, N, head=(-4, 0, 5), shoulder_R=(-70, 20, 0), elbow_R=(-80, 0, 0), shoulder_L=(-10, -10, 0), elbow_L=(-20, 0, 0))
    lib.key_light(700, loc=(-3, -4, 5), size=5)
    camera((1.4, -2.6, 1.6), (-0.2, 1.3, 1.3), lens=32, N=N, to=(0.9, -2.0, 1.55), to_target=(-0.3, 1.2, 1.35))


def _vault_room(N):
    setup(N, sky=(0.1, 0.1, 0.12), dome=0.3)
    steel = (0.55, 0.57, 0.6)
    rbox("VFloor", (12, 12, 0.1), (0, 0, -0.05), (0.3, 0.31, 0.33), bevel=0)
    rbox("VBack", (12, 0.3, 5), (0, 3.0, 2.5), (0.42, 0.44, 0.47), bevel=0)
    rbox("VLeft", (0.3, 12, 5), (-3.2, 0, 2.5), (0.38, 0.4, 0.43), bevel=0)
    rbox("VRight", (0.3, 12, 5), (3.2, 0, 2.5), (0.38, 0.4, 0.43), bevel=0)
    # wall of deposit boxes
    for r in range(6):
        for c in range(10):
            rbox(f"Box{r}_{c}", (0.5, 0.06, 0.32), (-2.5 + c * 0.55, 2.84, 0.5 + r * 0.38), steel, bevel=0.01)
    light("AREA", (0, 0, 4.5), 500, 4, (0.95, 0.97, 1.0))
    return steel


def vaultlocked(N):
    _vault_room(N)
    rbox("Shelf", (3.4, 0.7, 0.08), (0, 1.6, 1.0), (0.5, 0.52, 0.55), bevel=0.01)
    for k in (-1.6, 1.6):
        rbox(f"SLeg{k}", (0.06, 0.6, 1.0), (k, 1.6, 0.5), (0.45, 0.47, 0.5), bevel=0.01)
    lockm = mat("Lock", GOLD, rough=0.25, spec=0.8)
    for i in range(7):
        x = -1.35 + i * 0.45
        d = drive((x, 1.5, 1.07), rot=(0, 0, 90), s=1.4, name=f"W{i}")
        body = rbox(f"LockB{i}", (0.16, 0.06, 0.13), (x, 1.2, 1.3), GOLD, bevel=0.02)
        bpy.ops.mesh.primitive_torus_add(major_radius=0.05, minor_radius=0.012, location=(x, 1.2, 1.4), rotation=(math.radians(90), 0, 0))
        sh = bpy.context.object
        sh.data.materials.append(lockm)
        f0 = int(N * 0.15) + i * int(N * 0.07)
        for o in (body, sh):
            keyseq(o, "scale", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 4, (1.3, 1.3, 1.3)), (f0 + 7, (1, 1, 1))])
            keyseq(o, "location", [(f0, (x, 1.2, o.location.z + 0.4)), (f0 + 5, (x, 1.2, o.location.z))])
    for i in range(3):
        coin((-1.0 + i * 1.0, 1.75, 1.33), r=0.18, rot=(80, 0, 0), name=f"VC{i}")
    camera((0, -3.0, 1.9), (0, 1.5, 1.1), lens=35, N=N, to=(0.2, -1.8, 1.7), to_target=(0, 1.5, 1.15))


def shrug(N):
    setup(N, sky=(0.92, 0.9, 0.86))
    room(wall=(0.82, 0.85, 0.9), floor=(0.35, 0.37, 0.42), boards=False)
    lib.key_light(700, loc=(-3, -4, 5), size=5)
    wife = person("tourist", loc=(-0.6, 0.8, 0), rot=12, name="Wife", head=1.25, top=(0.85, 0.3, 0.45), N=N, seed=2)
    emp = person("worker", loc=(0.7, 0.9, 0), rot=-12, name="Emp", head=1.25, N=N, seed=3)
    hm = mat("WifeHair", (0.3, 0.17, 0.08), rough=0.7)
    from kit import hero
    for o in wife["root"].children_recursive:
        if "_hair" in o.name or "_tuft_" in o.name:
            o.data.materials[0] = hm
    hero._ellipsoid("WifeBob", 0.2, hm, wife["head"], (0, 0.06, 0.15), sx=1.15, sy=0.9, sz=1.05)
    for k, J in enumerate((wife, emp)):
        expr(J, "flat", 1)
        expr(J, "worried", int(N * 0.25) + 4 * k)
        f0 = int(N * 0.25) + 4 * k
        kp(J, 1, shoulder_L=(0, -10, 0), shoulder_R=(0, 10, 0), elbow_L=(-12, 0, 0), elbow_R=(-12, 0, 0), head=(0, 0, 0), chest=(0, 0, 0))
        kp(J, f0, shoulder_L=(-20, -55, 0), shoulder_R=(-20, 55, 0), elbow_L=(-100, 0, 0), elbow_R=(-100, 0, 0), head=(0, 18, 0), chest=(0, 0, 0))
        kp(J, f0 + 30, shoulder_L=(-20, -60, 0), shoulder_R=(-20, 60, 0), elbow_L=(-105, 0, 0), elbow_R=(-105, 0, 0), head=(0, -14, 0))
        kp(J, N, shoulder_L=(-20, -58, 0), shoulder_R=(-20, 58, 0), elbow_L=(-100, 0, 0), elbow_R=(-100, 0, 0), head=(0, 6, 0))
        q = text("?", (J["root"].location.x, 0.7, 2.1), size=0.5, color=(0.9, 0.15, 0.15), emission=0.5)
        keyseq(q, "scale", [(1, (0, 0, 0)), (f0 + 3, (0, 0, 0)), (f0 + 8, (1.3, 1.3, 1.3)), (f0 + 11, (1, 1, 1))])
        keyseq(q, "rotation_euler", [(f0, (math.radians(90), 0, math.radians(-15))), (N, (math.radians(90), 0, math.radians(15)))])
    camera((0, -3.6, 1.5), (0, 0.8, 1.35), lens=33, N=N, to=(0, -3.1, 1.5))


def vaultempty(N):
    _vault_room(N)
    bpy.data.objects["VFloor"].location.y = 0
    # big round vault door that swings open toward the camera
    hinge = bpy.data.objects.new("DoorHinge", None)
    bpy.context.collection.objects.link(hinge)
    hinge.location = (1.1, -0.6, 1.3)
    rbox("FrontWall", (12, 0.4, 5), (0, -0.6, 2.5), (0.38, 0.4, 0.43), bevel=0).modifiers.new("b", "BOOLEAN")
    fw = bpy.data.objects["FrontWall"]
    bpy.ops.mesh.primitive_cylinder_add(radius=1.1, depth=1.0, location=(0, -0.6, 1.3), rotation=(math.radians(90), 0, 0))
    cutter = bpy.context.object
    cutter.hide_render = True
    fw.modifiers["b"].object = cutter
    fw.modifiers["b"].operation = "DIFFERENCE"
    door = cyl("VDoor", 1.08, 0.35, (0, 0, 0), (0.62, 0.64, 0.68), rot=(math.radians(90), 0, 0), rough=0.3, spec=0.7)
    door.parent = hinge
    door.location = (-1.1, -0.2, 0)
    hub = cyl("Hub", 0.25, 0.2, (0, 0, -0.22), (0.75, 0.77, 0.8), rough=0.25, spec=0.8)
    hub.parent = door
    for k in range(3):
        sp = rbox(f"Spoke{k}", (1.0, 0.05, 0.05), (0, 0, 0), (0.75, 0.77, 0.8), bevel=0.01)
        sp.parent = hub
        sp.location = (0, 0, -0.1)
        sp.rotation_euler = (0, 0, math.radians(60 * k))
    t_open = int(N * 0.15)
    keyseq(hub, "rotation_euler", [(1, (0, 0, 0)), (t_open, (0, 0, math.radians(180)))])
    keyseq(hinge, "rotation_euler", [(1, (0, 0, 0)), (t_open, (0, 0, 0)), (int(N * 0.6), (0, 0, math.radians(-100)))])
    # empty shelves inside, a few cobwebs and dust in the light beam
    for k in range(3):
        rbox(f"EShelf{k}", (3.0, 0.6, 0.05), (0, 2.4, 0.6 + k * 0.7), (0.5, 0.52, 0.55), bevel=0.01)
    coin((0.3, 2.3, 0.65), r=0.12, rot=(0, 0, 0), name="LastCoin")
    particles(60, ((-1.5, 1.5), (0, 2.5), (0.3, 2.5)), color=(1, 1, 0.9), r=0.01, N=N, rise=0.2, emission=3)
    beam = light("SPOT", (0, -2.5, 1.6), 0, 0.1, (1, 0.95, 0.8), target=(0, 2.5, 0.8))
    beam.data.spot_size = math.radians(40)
    keyseq(beam.data, "energy", [(t_open, 0), (int(N * 0.5), 2500)])
    for k, x in enumerate((-0.9, 0.9)):
        J = person("worker", loc=(x, -2.0, 0), rot=180 + (15 if k else -15), name=f"Inv{k}", N=N, seed=k + 4, head=1.2)
        kp(J, 1, shoulder_R=(-80, 0, 0), elbow_R=(-10, 0, 0))
    camera((0, -4.6, 1.6), (0, 1.0, 1.2), lens=30, N=N, to=(0, -3.4, 1.45), to_target=(0, 2.0, 1.0))


SCENES = {"cotten": cotten, "vaultlocked": vaultlocked, "shrug": shrug, "vaultempty": vaultempty}
