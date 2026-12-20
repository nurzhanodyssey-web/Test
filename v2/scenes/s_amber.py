"""The Amber Room: the empty hall, the glowing room, the crates, the treasure hunter."""
import math
import random

from kit import (AMBER, GOLD, bpy, camera, cyl, expr, keyseq, kp, light, lib, mat, particles, person, rbox, setup,
                 sphere, text, walk, linear)


def amber_mat():
    m = bpy.data.materials.get("AmberPanel")
    if m:
        return m
    m = bpy.data.materials.new("AmberPanel")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 9.0
    nz.inputs["Detail"].default_value = 6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*lib.srgb((0.55, 0.22, 0.02)), 1)
    ramp.color_ramp.elements[1].color = (*lib.srgb((1.0, 0.68, 0.18)), 1)
    nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.2
    b.inputs["Roughness"].default_value = 0.15
    return m


def _hall(N, amber=True, panels_out=None, seed=1):
    """palace room: parquet, gilded pilasters, panels (amber or plain), chandeliers. Returns the panel objects."""
    setup(N, sky=(0.2, 0.15, 0.1), dome=0.2)
    rbox("Parquet", (14, 14, 0.1), (0, 0, -0.05), (0.55, 0.33, 0.16), bevel=0, rough=0.35)
    for i in range(14):
        rbox(f"PQ{i}", (0.03, 14, 0.004), (-6.5 + i, 0, 0.003), (0.42, 0.24, 0.1), bevel=0)
    rbox("Ceiling", (14, 14, 0.2), (0, 0, 5.1), (0.95, 0.92, 0.82), bevel=0)
    gold = mat("Gilt", GOLD, rough=0.25, spec=0.9, emission=0.1)
    plain = (0.92, 0.88, 0.78)
    panels = []
    am = amber_mat()
    walls = [((0, 3.5), 0), ((-3.5, 0), 90), ((3.5, 0), -90)]
    for (wx, wy), rz in walls:
        rbox(f"Wall{rz}", (7.2, 0.2, 5.0), (wx, wy, 2.5), plain, bevel=0, rot=(0, 0, rz))
        for k in range(5):
            off = -2.8 + k * 1.4
            ca, sa = math.cos(math.radians(rz)), math.sin(math.radians(rz))
            px, py = wx + off * ca, wy + off * sa
            inward = (-sa * 0.12 if rz else 0, -0.12 if rz == 0 else 0)
            nx, ny = (0, -1) if rz == 0 else ((1, 0) if rz == 90 else (-1, 0))
            pl = rbox(f"Panel{rz}_{k}", (1.1, 0.06, 3.4), (px + nx * 0.12, py + ny * 0.12, 2.3), plain, bevel=0.02, rot=(0, 0, rz))
            if amber:
                pl.data.materials[0] = am
            panels.append(pl)
            fr = rbox(f"Frame{rz}_{k}", (1.25, 0.05, 3.55), (px + nx * 0.1, py + ny * 0.1, 2.3), GOLD, bevel=0.02, rot=(0, 0, rz))
            fr.data.materials[0] = gold
            if k < 4:
                pil = rbox(f"Pil{rz}_{k}", (0.12, 0.12, 4.6), (px + 0.7 * ca + nx * 0.14, py + 0.7 * sa + ny * 0.14, 2.3), GOLD, bevel=0.03, rot=(0, 0, rz))
                pil.data.materials[0] = gold
    for i, x in enumerate((-1.6, 1.6)):
        cyl(f"ChainC{i}", 0.02, 1.0, (x, 1.2, 4.6), GOLD)
        ring = cyl(f"Chand{i}", 0.5, 0.08, (x, 1.2, 4.1), GOLD, rough=0.25)
        for k in range(8):
            a = k / 8 * math.tau
            sphere(f"Flame{i}{k}", 0.04, (x + 0.5 * math.cos(a), 1.2 + 0.5 * math.sin(a), 4.22), (1.0, 0.75, 0.35), emission=20)
        light("POINT", (x, 1.2, 4.0), 110, 0.5, (1.0, 0.8, 0.55))
    light("AREA", (0, -3, 4), 160, 5, (1.0, 0.92, 0.85))
    return panels


def emptyroom(N):
    panels = _hall(N, amber=True)
    # the room empties: amber panels pop out one by one, bare walls remain
    order = list(range(len(panels)))
    random.Random(2).shuffle(order)
    for k, i in enumerate(order):
        f0 = int(N * 0.15 + k * (N * 0.6) / len(panels))
        keyseq(panels[i], "scale", [(1, (1, 1, 1)), (f0, (1, 1, 1)), (f0 + 3, (1.08, 1.08, 1.08)), (f0 + 6, (0, 0, 0))])
    camera((0, -3.2, 1.7), (0, 3.5, 2.1), lens=24, N=N, to=(0, -2.6, 1.7))


def amberroom(N):
    _hall(N, amber=True)
    particles(40, ((-3, 3), (-2, 3), (0.5, 4)), color=(1, 0.85, 0.5), r=0.012, N=N, rise=0.3, emission=4)
    camera((-2.4, -3.0, 1.6), (0.5, 3.4, 2.2), lens=22, N=N, to=(1.8, -2.6, 1.8), to_target=(-0.4, 3.4, 2.3))


def _crate(name, loc, s=1.0):
    wood = (0.62, 0.45, 0.26)
    c = rbox(name, (1.2 * s, 0.8 * s, 0.9 * s), loc, wood, bevel=0.02)
    for k in (-0.45, 0.45):
        rbox(name + f"S{k}", (0.1 * s, 0.82 * s, 0.92 * s), (k * s, 0, 0), (0.5, 0.35, 0.2), bevel=0.01, parent=c)
    t = text("FRAGILE", (0, -0.41 * s, 0.1 * s), size=0.12 * s, color=(0.15, 0.1, 0.05), emission=0)
    t.parent = c
    t.rotation_euler = (math.radians(90), 0, 0)
    return c


def crates(N):
    panels = _hall(N, amber=True)
    for i, p in enumerate(panels):  # half the room already stripped
        if i % 2 == 0 or i < 5:
            p.hide_render = True
    for i, (x, y) in enumerate(((-1.6, 0.6), (-0.3, 0.9), (1.2, 0.5), (-1.0, -0.6), (2.0, -0.4))):
        c = _crate(f"Crate{i}", (x, y, 0.45))
        c.rotation_euler.z = math.radians((i * 17) % 30 - 15)
    # two soldiers carry an amber panel toward the crates
    pan = rbox("Carried", (1.1, 0.06, 1.7), (0, 0, 0), (1, 0.6, 0.1), bevel=0.02)
    pan.data.materials[0] = amber_mat()
    A = person("soldier", loc=(2.6, 2.4, 0), rot=120, name="SolA", N=N, seed=1, head=1.2)
    B = person("soldier", loc=(1.6, 3.0, 0), rot=120, name="SolB", N=N, seed=2, head=1.2)
    walk(A, 1, N, (2.6, 2.2, 0), (0.6, 0.6, 0), stride=8)
    walk(B, 1, N, (1.7, 2.8, 0), (-0.3, 1.2, 0), stride=8)
    for J in (A, B):
        expr(J, "flat", 1)
        kp(J, 1, shoulder_L=(-80, -15, 0), shoulder_R=(-80, 15, 0), elbow_L=(-40, 0, 0), elbow_R=(-40, 0, 0))
        kp(J, N, shoulder_L=(-80, -15, 0), shoulder_R=(-80, 15, 0), elbow_L=(-40, 0, 0), elbow_R=(-40, 0, 0))
    keyseq(pan, "location", [(1, (2.15, 2.5, 1.25)), (N, (0.15, 0.9, 1.25))])
    keyseq(pan, "rotation_euler", [(1, (0, 0, math.radians(30))), (N, (0, 0, math.radians(30)))])
    camera((-1.8, -3.6, 2.6), (0.5, 1.5, 1.0), lens=24, N=N, to=(-0.8, -3.3, 2.4), to_target=(0.3, 1.2, 1.0))


def hunter(N):
    setup(N, sky=(0.0, 0.0, 0.0), dome=0.02)
    rock = (0.32, 0.27, 0.22)
    rnd = random.Random(6)
    for i in range(30):  # tunnel of rough rocks
        z = i * 0.6
        for side in (-1, 1):
            r = sphere(f"TR{i}{side}", rnd.uniform(0.9, 1.3), (side * 1.6, z, 1.2), rock, seg=10, rough=1.0)
            r.scale = (0.6, 0.8, 1.6)
        top = sphere(f"TT{i}", 1.3, (0, z, 3.1), rock, seg=10, rough=1.0)
        top.scale = (1.6, 0.8, 0.5)
        if i % 4 == 0:
            for side in (-1, 1):
                rbox(f"Beam{i}{side}", (0.15, 0.15, 2.6), (side * 1.05, z, 1.3), (0.45, 0.3, 0.15), bevel=0.01)
            rbox(f"Lintel{i}", (2.4, 0.15, 0.15), (0, z, 2.55), (0.45, 0.3, 0.15), bevel=0.01)
    rbox("MineFloor", (6, 40, 0.1), (0, 8, -0.05), (0.25, 0.2, 0.16), bevel=0, rough=1.0)
    for k in range(2):
        rbox(f"Rail{k}", (0.05, 40, 0.06), (-0.35 + 0.7 * k, 8, 0.03), (0.4, 0.38, 0.36), bevel=0)
    J = person("worker", loc=(0, 1.0, 0), rot=180, name="Hunter", N=N, seed=5, head=1.2)
    walk(J, 1, N, (0, 0.8, 0), (0, 2.6, 0), stride=10)
    helmet = sphere("Helmet", 0.22, (0, 0, 0), (0.95, 0.75, 0.1), rough=0.4)
    helmet.parent = J["head"]
    helmet.location = (0, 0, 0.3)
    helmet.scale = (1.0, 1.05, 0.7)
    lamp = light("SPOT", (0, 0, 0), 700, 0.05, (1.0, 0.95, 0.8))
    lamp.data.spot_size = math.radians(45)
    lamp.parent = J["head"]
    lamp.location = (0, -0.25, 0.3)
    lamp.rotation_euler = (math.radians(-80), 0, 0)
    keyseq(lamp, "rotation_euler", [(1, (math.radians(-80), math.radians(-15), 0)), (int(N / 2), (math.radians(-80), math.radians(15), 0)), (N, (math.radians(-80), math.radians(-10), 0))])
    light("POINT", (0, -1.5, 2.0), 60, 0.5, (0.6, 0.7, 1.0))
    camera((0.6, -2.2, 1.7), (0, 4, 1.3), lens=28, N=N, to=(0.4, -0.9, 1.7), to_target=(0, 5, 1.2))


SCENES = {"emptyroom": emptyroom, "amberroom": amberroom, "crates": crates, "hunter": hunter}
