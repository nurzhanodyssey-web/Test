"""The flea-market Fabergé egg."""
import math
import random

import bmesh
from kit import (GOLD, P, bpy, camera, cyl, expr, glow_disc, ground, key, keyseq, kp, light, lib, mat, particles,
                 person, plant, rbox, room, scale_pop, setup, sphere, text, window, books, linear, crowd)

DIAM = (0.95, 0.97, 1.0)


def _half(name, r, top, m, sz=1.3):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=r)
    geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=top, clear_outer=not top)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(m)
    for p in o.data.polygons:
        p.use_smooth = True
    o.scale = (1, 1, sz)
    return o


def egg(loc, s=1.0, name="Egg", stand=True, open_frames=None):
    """golden imperial-style egg: two halves, ribbed bands, diamond studs, little watch inside, on a stand."""
    gold = mat("EggGold", GOLD, rough=0.22, spec=0.9, emission=0.05)
    enamel = mat("EggEnamel", (0.95, 0.85, 0.55), rough=0.15, spec=0.9)
    dia = mat("Diamond", DIAM, rough=0.05, spec=1.0, emission=1.2)
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.scale = (s, s, s)
    lo = _half(name + "Lo", 0.3, False, gold)
    lo.parent = root
    hinge = bpy.data.objects.new(name + "Hinge", None)
    bpy.context.collection.objects.link(hinge)
    hinge.parent = root
    hinge.location = (0, 0.3, 0)
    hi = _half(name + "Hi", 0.3, True, enamel)
    hi.parent = hinge
    hi.location = (0, -0.3, 0)
    for z, par, rr in ((0.0, lo, 0.302), (0.2, hi, 0.24), (-0.2, lo, 0.24)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr, minor_radius=0.012, major_segments=48, minor_segments=8)
        t = bpy.context.object
        t.data.materials.append(gold)
        t.parent = par
        t.location = (0, 0, z / 1.3 * (1 if par is lo else 1))
        if par is hi:
            t.location = (0, 0, 0.2 / 1.3)
            t.scale = (1, 1, 1 / 1.3)
        elif z:
            t.scale = (1, 1, 1 / 1.3)
            t.location = (0, 0, z / 1.3)
    for i in range(16):  # diamond studs around the middle band
        a = i / 16 * math.tau
        for par, z in ((lo, -0.05), (hi, 0.05)):
            bpy.ops.mesh.primitive_ico_sphere_add(radius=0.016, subdivisions=1, location=(0.29 * math.cos(a), 0.29 * math.sin(a), z))
            d = bpy.context.object
            d.data.materials.append(dia)
            d.parent = par
            d.scale = (1, 1, 1 / 1.3)
    top = sphere(name + "Top", 0.04, (0, -0.3, 0.32), DIAM, emission=1.5)
    top.parent = hinge
    # the tiny watch inside
    w = cyl(name + "Watch", 0.11, 0.03, (0, 0.0, 0.05), (0.98, 0.95, 0.85), rot=(math.radians(80), 0, 0), emission=0.4)
    w.parent = root
    for k in range(12):
        a = k / 12 * math.tau
        m = rbox(f"{name}Tick{k}", (0.006, 0.003, 0.02), (0.085 * math.sin(a), -0.016, 0.085 * math.cos(a)), (0.1, 0.1, 0.1), bevel=0, parent=w)
        m.rotation_euler = (math.radians(90), 0, -a)
    if stand:
        st = cyl(name + "Stand", 0.18, 0.04, (0, 0, -0.4), GOLD, rough=0.25, spec=0.9)
        st.parent = root
        for k in range(3):
            a = k / 3 * math.tau
            leg = cyl(f"{name}Leg{k}", 0.015, 0.16, (0.12 * math.cos(a), 0.12 * math.sin(a), -0.32), GOLD, rough=0.25)
            leg.parent = root
        st.location = (0, 0, -0.4)
    if open_frames:
        f0, f1 = open_frames
        keyseq(hinge, "rotation_euler", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f1, (math.radians(-110), 0, 0))])
    return root


def _market(N):
    setup(N, sky=(0.55, 0.75, 0.95), dome=0.8)
    ground((0.45, 0.62, 0.32))
    rbox("Path", (40, 4, 0.02), (0, 0.8, 0.0), (0.75, 0.68, 0.55), bevel=0)
    light("SUN", (0, 0, 10), 3.5, 3, (1.0, 0.95, 0.85), target=(1, 2, 0))
    rnd = random.Random(5)
    cloths = [(0.85, 0.25, 0.2), (0.2, 0.45, 0.8), (0.95, 0.8, 0.3), (0.3, 0.65, 0.4)]
    junk = [(0.6, 0.45, 0.3), (0.3, 0.3, 0.35), (0.8, 0.8, 0.75), (0.5, 0.2, 0.2), (0.25, 0.5, 0.6)]
    for i, x in enumerate((-6.5, -3.2, 3.2, 6.5)):
        y = 2.6
        rbox(f"Table{i}", (2.6, 1.0, 0.06), (x, y, 0.8), cloths[i], bevel=0.02)
        rbox(f"Skirt{i}", (2.6, 0.02, 0.75), (x, y - 0.5, 0.42), cloths[i], bevel=0)
        for k in (-1.2, 1.2):
            cyl(f"Pole{i}{k}", 0.03, 2.4, (x + k, y + 0.45, 1.2), (0.85, 0.85, 0.85))
        rbox(f"Awning{i}", (2.8, 1.4, 0.05), (x, y + 0.1, 2.35), cloths[(i + 1) % 4], bevel=0.02, rot=(-12, 0, 0))
        for k in range(6):
            o = rbox(f"Junk{i}{k}", (rnd.uniform(0.15, 0.4), rnd.uniform(0.15, 0.35), rnd.uniform(0.1, 0.45)),
                     (x - 1.0 + k * 0.4, y + rnd.uniform(-0.2, 0.2), 0.95), rnd.choice(junk), bevel=0.03)
            o.location.z = 0.83 + o.dimensions.z / 2
    # the dealer's stall in the middle
    rbox("TableM", (2.4, 1.0, 0.06), (0, 2.0, 0.8), (0.55, 0.38, 0.25), bevel=0.02)
    for k in (-1.1, 1.1):
        rbox(f"LegM{k}", (0.06, 0.8, 0.8), (k, 2.0, 0.4), (0.45, 0.3, 0.2), bevel=0.01)
    for k, (dx, c) in enumerate(((-0.8, (0.4, 0.4, 0.42)), (-0.4, (0.6, 0.35, 0.2)), (0.5, (0.3, 0.3, 0.32)), (0.85, (0.7, 0.7, 0.66)))):
        rbox(f"Scrap{k}", (0.3, 0.3, 0.2 + 0.1 * (k % 2)), (dx, 2.15, 0.95 + 0.05 * (k % 2)), c, bevel=0.03)
    # trees in the back
    for i in range(10):
        P2_tree((rnd.uniform(-12, 12), rnd.uniform(8, 14), 0), rnd.uniform(1.4, 2.2))


def P2_tree(loc, s):
    import props2
    props2.tree(loc, s=s)


def fleamarket(N):
    _market(N)
    e = egg((0.05, 1.85, 0.98), s=0.35, name="Egg")
    J = person("dealer", loc=(0.0, 1.0, 0), rot=0, name="Dealer", N=N, head=1.25)
    crowd(3, center=(-4.5, 0.2, 0), spread=(2.5, 1), N=N, seed=7, face=20)
    crowd(2, center=(5.0, 0.4, 0), spread=(1.6, 1), N=N, seed=9, face=-20)
    t_grab, t_up = int(N * 0.35), int(N * 0.5)
    expr(J, "flat", 1)
    expr(J, "smile", t_up)
    expr(J, "grin", int(N * 0.75))
    kp(J, 1, head=(25, 0, 0), chest=(18, 0, 0), shoulder_R=(-40, 0, 0), elbow_R=(-20, 0, 0))
    kp(J, t_grab, head=(30, 0, 0), chest=(25, 0, 0), shoulder_R=(-70, 0, 0), elbow_R=(-10, 0, 0))
    kp(J, t_up, head=(-5, 0, 0), chest=(0, 0, 0), shoulder_R=(-95, 15, 0), elbow_R=(-60, 0, 0))
    kp(J, int(N * 0.75), head=(-8, 0, 10), shoulder_R=(-100, 15, 0), elbow_R=(-70, 0, 0), shoulder_L=(-60, -20, 0), elbow_L=(-80, 0, 0))
    kp(J, N, head=(-10, 0, -5), shoulder_R=(-105, 12, 0), elbow_R=(-70, 0, 0), shoulder_L=(-65, -20, 0), elbow_L=(-85, 0, 0))
    # egg moves with the hand: keyed path
    keyseq(e, "location", [(t_grab, (0.05, 1.85, 0.98)), (t_up, (-0.12, 0.55, 1.45)), (int(N * 0.75), (-0.08, 0.55, 1.5)), (N, (-0.1, 0.55, 1.52))])
    keyseq(e, "rotation_euler", [(t_up, (0, 0, 0)), (N, (0, 0, math.radians(120)))])
    camera((2.2, -3.4, 1.7), (0, 1.3, 1.1), lens=35, N=N, to=(1.3, -2.4, 1.6), to_target=(-0.05, 0.8, 1.3))


def _kitchen(N, night=False):
    setup(N, sky=(0.9, 0.85, 0.78))
    room(wall=(0.85, 0.9, 0.82), floor=(0.75, 0.72, 0.68), boards=False)
    for i in range(10):  # tiles
        rbox(f"Tile{i}", (0.02, 8, 0.004), (-4.5 + i, -0.8, 0.002), (0.6, 0.58, 0.55), bevel=0)
    rbox("Counter", (5.0, 0.8, 0.9), (0.2, 2.75, 0.45), (0.95, 0.95, 0.93), bevel=0.02)
    rbox("Top", (5.1, 0.85, 0.06), (0.2, 2.73, 0.93), (0.35, 0.3, 0.28), bevel=0.01)
    for k in range(5):
        rbox(f"Door{k}", (0.92, 0.02, 0.7), (-1.8 + k, 2.34, 0.45), (0.9, 0.9, 0.88), bevel=0.01)
        rbox(f"Knob{k}", (0.12, 0.03, 0.03), (-1.8 + k, 2.32, 0.7), (0.5, 0.5, 0.52), bevel=0.01)
    for k in range(4):
        rbox(f"Cab{k}", (1.0, 0.45, 0.8), (-1.6 + k * 1.05, 2.95, 2.4), (0.92, 0.92, 0.9), bevel=0.02)
    rbox("Fridge", (0.95, 0.8, 2.1), (3.3, 2.7, 1.05), (0.88, 0.9, 0.92), bevel=0.04)
    rbox("Stove", (0.8, 0.02, 0.5), (1.4, 2.32, 0.5), (0.15, 0.15, 0.16), bevel=0.01)
    window(-0.7, 3.2, z=1.9, w=1.4, h=1.0, night=night)
    # cookbooks on the counter
    books(-0.35, 2.85, 0.96, n=5)
    for i, c in enumerate(((0.95, 0.95, 0.95), (0.85, 0.3, 0.25))):
        cyl(f"Jar{i}", 0.09, 0.24, (1.0 + 0.25 * i, 2.85, 1.08), c)
    clk = P.clock((1.9, 3.06, 2.6), hour=9, minute=0, r=0.28, name="Clock")
    lib.key_light(600, loc=(-2, -3, 4), size=5)
    return clk


def kitchen(N):
    clk = _kitchen(N)
    e = egg((0.5, 2.8, 1.25), s=0.4)
    # time-lapse: the sky outside cycles day/night several times
    sky = bpy.data.objects["WinSky"].data.materials[0].node_tree.nodes["Principled BSDF"]
    cols = [(0.55, 0.75, 0.95), (0.95, 0.55, 0.3), (0.03, 0.04, 0.12), (0.55, 0.75, 0.95)]
    f = 1
    k = 0
    while f <= N:
        c = lib.srgb(cols[k % 4])
        sky.inputs["Base Color"].default_value = (*c, 1)
        sky.inputs["Emission Color"].default_value = (*c, 1)
        sky.inputs["Base Color"].keyframe_insert("default_value", frame=f)
        sky.inputs["Emission Color"].keyframe_insert("default_value", frame=f)
        f += 10
        k += 1
    # dust settles: a grey film grows on the egg's shelf area + cobweb
    for nm, h in clk[1].items():
        turns = 6 if nm == "hour" else 40
        keyseq(h, "rotation_euler", [(1, tuple(h.rotation_euler)), (N, (h.rotation_euler.x, h.rotation_euler.y + math.tau * turns, h.rotation_euler.z))])
        linear(h)
    keyseq(e, "rotation_euler", [(1, (0, 0, math.radians(-20))), (N, (0, 0, math.radians(-20)))])
    camera((0.2, -1.2, 1.7), (0.3, 2.8, 1.2), lens=35, N=N, to=(0.35, 0.2, 1.45), to_target=(0.45, 2.8, 1.2))


def heartstop(N):
    setup(N, sky=(0.05, 0.06, 0.1), dome=0.1)
    room(wall=(0.25, 0.27, 0.35), floor=(0.3, 0.25, 0.22))
    J = person("dealer", loc=(0, 0.8, 0), rot=0, name="Dealer", N=N, head=1.25)
    P.desk((0, 0.2, 0), w=1.6, d=0.7, color=(0.45, 0.32, 0.22))
    lap = rbox("Laptop", (0.5, 0.35, 0.02), (0, 0.15, 0.8), (0.3, 0.3, 0.32), bevel=0.01)
    scr = rbox("LapScr", (0.5, 0.02, 0.32), (0, -0.02, 0.97), (0.6, 0.8, 1.0), bevel=0.005, emission=2.5, rot=(-15, 0, 0))
    light("AREA", (0, -0.3, 1.2), 45, 0.5, (0.6, 0.75, 1.0), target=(0, 0.8, 1.55))
    light("AREA", (-2, -2, 3), 60, 3)
    expr(J, "flat", 1)
    expr(J, "shock", int(N * 0.3))
    kp(J, 1, head=(12, 0, 0), chest=(10, 0, 0))
    kp(J, int(N * 0.3), head=(-12, 0, 0), chest=(-8, 0, 0), shoulder_L=(-40, -20, 0), elbow_L=(-120, 0, 0), shoulder_R=(-40, 20, 0), elbow_R=(-120, 0, 0))
    kp(J, N, head=(-14, 0, 0), chest=(-10, 0, 0), shoulder_L=(-45, -20, 0), elbow_L=(-125, 0, 0), shoulder_R=(-45, 20, 0), elbow_R=(-125, 0, 0))
    cam, tg = camera((0, -1.6, 1.75), (0, 0.8, 1.6), lens=40)
    keyseq(cam.data, "lens", [(1, 40), (int(N * 0.3), 40), (int(N * 0.42), 62), (N, 66)])


def eggreveal(N):
    setup(N, sky=(0.03, 0.02, 0.04), dome=0.05)
    rbox("Velvet", (6, 6, 0.1), (0, 0, -0.05), (0.35, 0.03, 0.06), bevel=0, rough=0.9)
    rbox("VelvetBack", (6, 0.1, 4), (0, 2.0, 2), (0.25, 0.02, 0.05), bevel=0, rough=0.9)
    e = egg((0, 0, 0.62), s=1.0, open_frames=(int(N * 0.45), int(N * 0.7)))
    keyseq(e, "rotation_euler", [(1, (0, 0, math.radians(-50))), (int(N * 0.45), (0, 0, math.radians(0))), (N, (0, 0, math.radians(8)))])
    light("SPOT", (0.5, -1.5, 3.5), 900, 0.3, (1, 0.95, 0.85), target=(0, 0, 0.6)).data.spot_size = math.radians(35)
    light("AREA", (-2, -1, 1.5), 80, 2, (1.0, 0.8, 0.6))
    rim = light("AREA", (1.5, 1.5, 1.8), 200, 1, (1.0, 0.85, 0.6), target=(0, 0, 0.6))
    particles(30, ((-0.8, 0.8), (-0.6, 0.6), (0.2, 1.4)), color=(1, 0.9, 0.6), r=0.012, N=N, rise=0.3, emission=6)
    camera((0.0, -2.6, 1.3), (0, 0, 0.7), lens=50, N=N, to=(0.0, -1.9, 1.15), to_target=(0, 0, 0.72))


def grandma(N):
    _kitchen(N)
    door = rbox("CupDoor", (0.92, 0.02, 0.7), (0, 0, 0), (0.9, 0.9, 0.88), bevel=0.01)
    hinge = bpy.data.objects.new("CupHinge", None)
    bpy.context.collection.objects.link(hinge)
    hinge.location = (0.66, 2.31, 0.45)
    door.parent = hinge
    door.location = (-0.46, 0, 0)
    bpy.data.objects["Door2"].hide_render = True
    keyseq(hinge, "rotation_euler", [(1, (0, 0, 0)), (int(N * 0.25), (0, 0, 0)), (int(N * 0.5), (0, 0, math.radians(-105)))])
    rbox("Recess", (0.88, 0.02, 0.66), (0.2, 2.335, 0.45), (0.06, 0.05, 0.05), bevel=0)
    rbox("RecessShelf", (0.88, 0.25, 0.03), (0.2, 2.22, 0.15), (0.85, 0.85, 0.83), bevel=0)
    egg((0.2, 2.22, 0.38), s=0.28, stand=True)
    lt = light("POINT", (0.2, 2.0, 0.45), 0, 0.2, (1.0, 0.75, 0.3))
    keyseq(lt.data, "energy", [(int(N * 0.3), 0), (int(N * 0.5), 120)])
    J = person("grandma", loc=(0.95, 1.75, 0), rot=-55, name="Gran", N=N, head=1.25)
    expr(J, "smile", 1)
    expr(J, "shock", int(N * 0.55))
    kp(J, 1, head=(20, 0, 10), chest=(15, 0, 0), shoulder_R=(-50, 0, 0), elbow_R=(-30, 0, 0))
    kp(J, int(N * 0.5), head=(25, 0, 15), chest=(20, 0, 0), shoulder_R=(-80, 20, 0), elbow_R=(-20, 0, 0))
    kp(J, N, head=(-5, 0, -20), chest=(0, 0, -10), shoulder_L=(-40, -20, 0), elbow_L=(-120, 0, 0), shoulder_R=(-40, 20, 0), elbow_R=(-120, 0, 0))
    camera((-1.0, -2.2, 1.75), (0.45, 2.0, 1.05), lens=28, N=N, to=(-0.8, -1.7, 1.7), to_target=(0.4, 2.0, 1.0))


SCENES = {"fleamarket": fleamarket, "kitchen": kitchen, "heartstop": heartstop, "eggreveal": eggreveal, "grandma": grandma}
