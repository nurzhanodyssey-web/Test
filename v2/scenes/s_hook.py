"""Hook: the hard-drive toss, the billion-dollar bin bag, the ladder of lost fortunes."""
import math

from kit import (GOLD, bpy, camera, coin, cyl, drive, expr, glow_disc, key, keyseq, kp, light, lib, mat, person,
                 plant, rbox, room, scale_pop, setup, sphere, text, window, books, P, particles, linear)


def _office():
    room()
    window(1.6, 3.2)
    rbox("Poster", (0.9, 0.04, 1.2), (-1.9, 3.08, 2.4), (0.12, 0.14, 0.22), bevel=0.005)
    rbox("PosterCoin", (0.5, 0.03, 0.5), (-1.9, 3.05, 2.55), (1.0, 0.72, 0.1), bevel=0.2, emission=0.4)
    P.screen_text("2013", None, (-1.9, 3.04, 1.98), size=0.16, color=(1, 1, 1))
    rbox("Shelf", (1.4, 0.3, 0.05), (-0.2, 3.0, 2.0), (0.45, 0.3, 0.2), bevel=0.01)
    books(-0.75, 2.98, 2.03)
    plant((2.9, 2.6, 0))
    P.desk((-0.6, 1.6, 0), w=1.8, d=0.8, color=(0.62, 0.45, 0.3))
    P.monitor((-0.6, 1.75, 0.78), w=0.7, h=0.42)
    P.keyboard((-0.6, 1.4, 0.79))
    rbox("LampBase", (0.18, 0.18, 0.04), (0.05, 1.8, 0.8), (0.15, 0.15, 0.17))
    rbox("LampArm", (0.03, 0.03, 0.5), (0.05, 1.8, 1.05), (0.15, 0.15, 0.17))
    rbox("LampHead", (0.2, 0.25, 0.12), (0.05, 1.68, 1.3), (1.0, 0.85, 0.5), emission=3.0, bevel=0.04)
    rbox("Mug", (0.1, 0.1, 0.12), (-1.25, 1.45, 0.85), (0.95, 0.95, 0.95), bevel=0.04)
    for i in range(4):
        rbox(f"Paper{i}", (0.3, 0.22, 0.01), (-1.2 + 0.05 * i, 1.7, 0.79 + 0.01 * i), (0.97, 0.97, 0.94), bevel=0, rot=(0, 0, 8 * i))
    lib.key_light(700, loc=(-3, -4, 5), size=5)
    lib.key_light(500, loc=(1.6, 4.5, 2.5), size=2)


def _bin(loc=(1.35, 0.9, 0)):
    b = cyl("Bin", 0.22, 0.5, (loc[0], loc[1], 0.25), (0.3, 0.35, 0.4), rough=0.5)
    b.modifiers.new("s", "SOLIDIFY").thickness = 0.02
    cyl("BinPaper", 0.2, 0.02, (loc[0], loc[1], 0.42), (0.95, 0.95, 0.92))
    return b


def toss(N):
    setup(N, sky=(0.9, 0.85, 0.78))
    _office()
    _bin()
    J = person("howells", loc=(0.1, 0.9, 0), rot=28, name="Howells", N=N)
    t_pick, t_wind, t_throw, t_land = int(N * 0.18), int(N * 0.4), int(N * 0.55), int(N * 0.7)
    expr(J, "flat", 1)
    expr(J, "smile", t_pick)
    expr(J, "grin", t_land + 4)
    kp(J, 1, head=(18, 0, 30), chest=(12, 0, 25), shoulder_L=(-50, -5, 0), elbow_L=(-30, 0, 0), shoulder_R=(-30, 10, 0), elbow_R=(-40, 0, 0))
    kp(J, t_pick, head=(-4, 0, -6), chest=(0, 0, 0), shoulder_L=(-25, -10, 0), elbow_L=(-75, 0, 0), shoulder_R=(0, 8, 0), elbow_R=(-10, 0, 0))
    kp(J, t_wind, head=(-10, 0, -15), chest=(0, 0, -20), shoulder_L=(-155, -25, 0), elbow_L=(-55, 0, 0), shoulder_R=(-20, 25, 0), elbow_R=(-20, 0, 0))
    kp(J, t_throw, head=(8, 0, 25), chest=(5, 0, 25), shoulder_L=(-70, 10, 0), elbow_L=(-5, 0, 0), shoulder_R=(10, 20, 0), elbow_R=(-10, 0, 0))
    kp(J, t_land, head=(10, 0, 30), chest=(6, 0, 22), shoulder_L=(-35, 15, 0), elbow_L=(-10, 0, 0))
    # dusts off his hands, pleased
    for k, f in enumerate(range(t_land + 6, N, 8)):
        s = 1 if k % 2 else -1
        kp(J, f, head=(-6, 0, 5), chest=(0, 0, 5), shoulder_L=(-45, -25 + 6 * s, 0), elbow_L=(-90, 0, 0),
           shoulder_R=(-45, 25 + 6 * s, 0), elbow_R=(-90, 0, 0))
    d = drive((0, 0, 0), name="TossDrive")
    pts = [(1, (-0.15, 1.45, 0.85)), (t_pick, (0.42, 0.62, 1.05)), (t_wind, (0.2, 1.05, 1.85)), (t_throw, (0.7, 0.6, 1.5)),
           (int((t_throw + t_land) / 2), (1.1, 0.8, 1.2)), (t_land, (1.35, 0.9, 0.48))]
    for f, p in pts:
        key(d, "location", f, p)
        key(d, "rotation_euler", f, (f * 0.12 if f > t_pick else 0, f * 0.05 if f > t_pick else 0, 0))
    keyseq(d, "scale", [(t_land, (1, 1, 1)), (t_land + 1, (0, 0, 0))])
    camera((0.9, -2.9, 1.55), (0.45, 1.2, 1.0), lens=32, N=N, to=(0.7, -2.3, 1.45), to_target=(0.6, 1.1, 0.95))


def trashbag(N):
    setup(N, sky=(0.07, 0.08, 0.16), dome=0.15)
    rbox("Street", (30, 12, 0.1), (0, 2, -0.05), (0.18, 0.18, 0.2), bevel=0, rough=0.8)
    rbox("Curb", (30, 0.4, 0.15), (0, 0.6, 0.07), (0.5, 0.5, 0.52), bevel=0.02)
    rbox("Walk", (30, 4, 0.12), (0, 2.8, 0.06), (0.42, 0.42, 0.45), bevel=0, rough=0.8)
    for i in range(-3, 4):  # houses
        h = 2.6 + 0.4 * (i % 2)
        rbox(f"House{i}", (3.2, 2.5, h), (i * 3.6, 6.5, h / 2), [(0.75, 0.6, 0.5), (0.65, 0.68, 0.72), (0.8, 0.75, 0.6)][i % 3], bevel=0.02)
        rbox(f"Roof{i}", (3.4, 2.7, 0.3), (i * 3.6, 6.5, h + 0.15), (0.3, 0.2, 0.18), bevel=0.02)
        for wx in (-0.8, 0.8):
            rbox(f"W{i}{wx}", (0.6, 0.05, 0.6), (i * 3.6 + wx, 5.24, h * 0.55), (1.0, 0.8, 0.45), bevel=0, emission=2.5)
    # street lamp
    cyl("LampPost", 0.05, 3.2, (-1.8, 1.2, 1.6), (0.15, 0.15, 0.17))
    sphere("LampBulb", 0.18, (-1.8, 1.2, 3.25), (1.0, 0.85, 0.55), emission=12)
    light("POINT", (-1.8, 1.2, 3.0), 280, 0.3, (1.0, 0.8, 0.5))
    # bags
    bag_m = mat("BagBlack", (0.05, 0.05, 0.06), rough=0.25, spec=0.8)
    hero_bag = None
    for i, (x, y, s) in enumerate([(0.0, 1.5, 0.55), (-0.75, 1.75, 0.45), (0.7, 1.8, 0.42), (-0.3, 2.1, 0.4)]):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=s, location=(x, y, s * 0.8), segments=24, ring_count=12)
        b = bpy.context.object
        b.scale = (1, 0.95, 1.25)
        b.data.materials.append(bag_m)
        bpy.ops.object.shade_smooth()
        cyl(f"Knot{i}", s * 0.12, s * 0.35, (x, y, s * 0.8 + s * 1.3), (0.05, 0.05, 0.06))
        if i == 0:
            hero_bag = b
    # the golden glow from inside the main bag
    g = sphere("BagGlow", 0.3, (0.05, 1.0, 0.42), GOLD, emission=9)
    keyseq(g, "scale", [(1, (0.05, 0.05, 0.05)), (int(N * 0.3), (0.05, 0.05, 0.05)), (int(N * 0.45), (0.75, 0.25, 0.6)), (N, (0.8, 0.27, 0.65))])
    lt = light("POINT", (0, 0.9, 1.2), 0, 0.4, (1.0, 0.7, 0.25))
    keyseq(lt.data, "energy", [(int(N * 0.3), 0), (int(N * 0.45), 600), (N, 650)])
    mg = mat("BagBlack", (0.05, 0.05, 0.06))
    # coins spilling at the base
    for i in range(14):
        c = coin((-0.4 + 0.07 * i, 1.05 + 0.03 * (i % 3), 0.03), r=0.07, rot=(0, 0, 0), mark=False, name=f"Spill{i}")
        scale_pop(c, int(N * 0.4) + i, int(N * 0.4) + i + 6)
    t = lib.tag("$1,000,000,000", (0.9, 0.9, 1.45), face=bpy.data.objects.new("f", None), size=0.16, plate=(0.1, 0.7, 0.25))
    t.rotation_euler = (0, math.radians(-6), 0)
    keyseq(t, "scale", [(1, (0, 0, 0)), (int(N * 0.5), (0, 0, 0)), (int(N * 0.58), (1.2, 1.2, 1.2)), (int(N * 0.64), (1, 1, 1))])
    keyseq(t, "rotation_euler", [(int(N * 0.58), (0, math.radians(-14), 0)), (int(N * 0.75), (0, math.radians(4), 0)), (N, (0, math.radians(-4), 0))])
    light("AREA", (-3, -4, 5), 300, 5, (0.7, 0.75, 1.0))
    camera((0.3, -3.4, 1.0), (0.1, 1.5, 0.75), lens=38, N=N, to=(0.25, -2.4, 0.9), to_target=(0.2, 1.5, 0.8))


# ------------------------------------------------------------------ ladder
LADDER = [("$14K", 0.5), ("$33M", 1.0), ("$190M", 1.5), ("$500M", 2.0), ("$880M", 2.5), ("$1B", 3.0),
          ("$17B", 4.2), ("$107B", 5.6), ("$500B", 8.0)]


def _ladder(N, pop=True):
    setup(N, sky=(0.97, 0.97, 0.98), dome=0.9)
    lib.grid_floor(size=120, spacing=1.0)
    grn = (0.2, 0.78, 0.25)
    blocks = []
    for i, (lbl, h) in enumerate(LADDER):
        x = i * 1.6
        col = grn if i < len(LADDER) - 1 else (0.95, 0.68, 0.12)
        b = lib.block(f"Step{i}", 1.3, 1.3, h, loc=(x, 0, 0), color=col)
        for v in b.data.vertices:
            v.co.z += h / 2
        b.location.z = 0
        t = text(lbl, (x, -0.68, h + 0.35), size=0.42, color=(0.05, 0.05, 0.06), emission=0, rot=(90, 0, 0))
        blocks.append((b, t, h))
    return blocks


def ladder(N):
    blocks = _ladder(N)
    J = person("howells", loc=(-1.6, -0.2, 0), rot=-10, name="Howells", N=N, head=1.3)
    expr(J, "smile", 1)
    expr(J, "shock", int(N * 0.8))
    kp(J, 1, head=(-10, 0, 0), shoulder_R=(-80, 10, 0), elbow_R=(-30, 0, 0))
    kp(J, int(N * 0.5), head=(-25, 0, 8), shoulder_R=(-150, 10, 0), elbow_R=(-10, 0, 0))
    kp(J, int(N * 0.8), head=(-40, 0, 12), shoulder_R=(-30, 30, 0), elbow_R=(-120, 0, 0), shoulder_L=(-30, -30, 0), elbow_L=(-120, 0, 0))
    step = (N * 0.85) / len(blocks)
    for i, (b, t, h) in enumerate(blocks):
        f0 = int(10 + i * step)
        keyseq(b, "scale", [(1, (1, 1, 0.001)), (f0, (1, 1, 0.001)), (f0 + 8, (1, 1, 1.06)), (f0 + 12, (1, 1, 1))])
        scale_pop(t, f0 + 6, f0 + 13)
    last = (len(blocks) - 1) * 1.6
    camera((-3.2, -6.0, 1.6), (-0.5, 0, 1.0), lens=30, N=N, to=(last - 2.0, -9.0, 7.5), to_target=(last - 1.0, 0, 5.5))


def laddertop(N):
    blocks = _ladder(N)
    last = (len(blocks) - 1) * 1.6
    b, t, h = blocks[-1]
    for i in range(24):
        c = coin((last + (i % 6 - 2.5) * 0.35, -0.2 + (i // 6) * 0.3, h + 5), r=0.16, rot=(90, 0, i * 25), mark=False, name=f"Rain{i}")
        f0 = int(i * N / 30)
        keyseq(c, "location", [(1, (c.location.x, c.location.y, h + 6)), (f0, (c.location.x, c.location.y, h + 4)),
                               (min(N, f0 + 30), (c.location.x, c.location.y, h + 0.1))])
    glow_disc((last, 0, h + 0.02), r=0.6, strength=8)
    camera((last - 3.5, -5.5, h + 1.0), (last, 0, h - 0.3), lens=28, N=N, to=(last - 2.6, -4.4, h + 2.3), to_target=(last, 0, h))


SCENES = {"toss": toss, "trashbag": trashbag, "ladder": ladder, "laddertop": laddertop}
