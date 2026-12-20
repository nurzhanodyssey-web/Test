"""Mt. Gox and the finale: the closed exchange, the forgotten wallet, all of us, the thought, the backup."""
import math
import random

from kit import (GOLD, P, bpy, camera, coin, crowd, cyl, drive, expr, keyseq, kp, light, lib, mat, particles,
                 person, plant, rbox, room, scale_pop, setup, sphere, text, window, books, linear)


def withdraw(N):
    setup(N, sky=(0.7, 0.75, 0.82), dome=0.8)
    light("SUN", (0, 0, 10), 3, 3, (1, 0.97, 0.92), target=(1, 3, 0))
    rbox("Pave", (40, 20, 0.1), (0, 0, -0.05), (0.55, 0.55, 0.57), bevel=0)
    rbox("Facade", (12, 0.4, 6), (0, 3.2, 3), (0.85, 0.86, 0.88), bevel=0)
    rbox("Glass", (3.0, 0.1, 2.4), (0, 2.98, 1.2), (0.25, 0.35, 0.45), bevel=0, rough=0.05)
    rbox("Shutter", (3.0, 0.05, 2.4), (0, 2.9, 1.2), (0.55, 0.56, 0.58), bevel=0)
    for k in range(12):
        rbox(f"Slat{k}", (3.0, 0.06, 0.02), (0, 2.87, 0.1 + k * 0.2), (0.45, 0.46, 0.48), bevel=0)
    rbox("SignPlate", (2.2, 0.04, 0.6), (0, 2.84, 1.3), (0.95, 0.95, 0.92), bevel=0.01)
    text("WITHDRAWALS", (0, 2.81, 1.42), size=0.17, color=(0.8, 0.1, 0.1), emission=0.2)
    text("SUSPENDED", (0, 2.81, 1.17), size=0.17, color=(0.8, 0.1, 0.1), emission=0.2)
    rbox("Logo", (3.6, 0.1, 0.6), (0, 2.95, 3.2), (0.12, 0.2, 0.45), bevel=0.02)
    text("BITCOIN EXCHANGE", (0, 2.88, 3.2), size=0.26, color=(1, 1, 1), emission=1.0)
    for i in range(6):  # lanterns / signs nearby
        rbox(f"Neon{i}", (0.25, 0.1, 0.9), (-5 + i * 2 if i < 3 else 1 + i * 0.9, 2.9, 2.6), [(0.9, 0.2, 0.3), (0.2, 0.7, 0.9)][i % 2], bevel=0.02, emission=2)
    ppl = crowd(9, center=(0, 0.6, 0), spread=(3.5, 1.2), N=N, seed=31, face=180)
    for k, J in enumerate(ppl):
        expr(J, "angry", 1)
        for f in range(1 + k, N, 10):
            s = 1 if (f // 10) % 2 else -1
            kp(J, f, shoulder_R=(-150 + 25 * s, 15, 0), elbow_R=(-30, 0, 0), shoulder_L=(-30 if k % 2 else -140 - 20 * s, -15, 0))
    camera((2.5, -5.0, 1.8), (0, 2.5, 1.5), lens=30, N=N, to=(1.6, -4.0, 1.7))


def oldwallet(N):
    setup(N, sky=(0.15, 0.15, 0.17), dome=0.3)
    room(wall=(0.55, 0.57, 0.6), floor=(0.35, 0.35, 0.37), boards=False)
    for k in range(4):
        P.server((-2.4 + k * 0.7, 2.6, 0), h=1.9, name=f"Srv{k}")
    cab = rbox("Cabinet", (1.0, 0.7, 1.2), (1.2, 2.3, 0.6), (0.45, 0.47, 0.42), bevel=0.02)
    drw = rbox("Drawer", (0.9, 0.65, 0.3), (1.2, 2.0, 0.85), (0.5, 0.52, 0.47), bevel=0.02)
    rbox("DHandle", (0.3, 0.04, 0.04), (0, -0.34, 0.05), (0.75, 0.75, 0.78), bevel=0.01, parent=drw)
    keyseq(drw, "location", [(1, (1.2, 2.0, 0.85)), (int(N * 0.2), (1.2, 2.0, 0.85)), (int(N * 0.4), (1.2, 1.5, 0.85))])
    d = drive((0, 0.1, 0.12), s=1.6, name="OldWallet")
    d.parent = drw
    d.location = (0, 0.05, 0.12)
    dust = mat("Dust", (0.6, 0.58, 0.5), rough=1)
    for i in range(6):
        sphere(f"Web{i}", 0.05, (1.2 + random.Random(i).uniform(-0.4, 0.4), 1.95, 1.0), (0.85, 0.85, 0.85), seg=8).scale = (1, 0.1, 0.3)
    g = sphere("DGlow", 0.3, (0, 0.05, 0.2), GOLD, emission=5)
    g.parent = drw
    keyseq(g, "scale", [(1, (0, 0, 0)), (int(N * 0.42), (0, 0, 0)), (int(N * 0.5), (1.3, 1.3, 0.6)), (N, (1.2, 1.2, 0.6))])
    for i in range(16):
        c = coin((0, 0, 0), r=0.08, rot=(90, 0, 0), mark=False, name=f"Up{i}")
        r = random.Random(i)
        p0 = (1.2 + r.uniform(-0.2, 0.2), 1.5, 1.0)
        f0 = int(N * 0.5) + i * 2
        keyseq(c, "location", [(f0, p0), (min(N, f0 + 25), (p0[0] + r.uniform(-1, 1), 1.4, 1.6 + r.uniform(0, 1.2)))])
        keyseq(c, "scale", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 2, (1, 1, 1))])
    lt = light("POINT", (1.2, 1.3, 1.3), 0, 0.3, (1, 0.75, 0.3))
    keyseq(lt.data, "energy", [(int(N * 0.42), 0), (int(N * 0.5), 300)])
    J = person("worker", loc=(0.1, 1.1, 0), rot=-60, name="Clerk", N=N, head=1.25)
    expr(J, "flat", 1)
    expr(J, "shock", int(N * 0.5))
    kp(J, 1, shoulder_L=(-60, -10, 0), elbow_L=(-20, 0, 0))
    kp(J, int(N * 0.35), shoulder_L=(-75, -10, 0), elbow_L=(-10, 0, 0), head=(10, 0, 0))
    kp(J, int(N * 0.55), shoulder_L=(-40, -20, 0), elbow_L=(-120, 0, 0), shoulder_R=(-40, 20, 0), elbow_R=(-120, 0, 0), head=(-12, 0, 0))
    light("AREA", (0, -2, 3.5), 350, 4)
    camera((-1.2, -2.3, 1.7), (0.9, 1.7, 0.9), lens=30, N=N, to=(-0.6, -1.6, 1.6), to_target=(1.0, 1.6, 0.95))


def crowd_shot(N):
    setup(N, sky=(0.97, 0.97, 0.98), dome=0.9)
    lib.grid_floor(size=120, spacing=1.0)
    ppl = crowd(42, center=(0, 2.5, 0), spread=(6, 3), N=N, seed=41, face=0, head=1.25)
    for k, J in enumerate(ppl):
        expr(J, ["smile", "flat", "worried"][k % 3], 1)
    me = person("howells", loc=(0.2, 0.2, 0), rot=0, name="Front", N=N, head=1.3)
    expr(me, "smile", 1)
    camera((0, -2.4, 1.6), (0.2, 0.5, 1.5), lens=35, N=N, to=(0, -10, 7.5), to_target=(0, 4, 0.8))


def thething(N):
    setup(N, sky=(0.12, 0.1, 0.14), dome=0.25)
    room(wall=(0.35, 0.32, 0.42), floor=(0.4, 0.3, 0.25))
    window(1.6, 3.2, night=True)
    P.desk((-0.6, 1.6, 0), w=1.8, d=0.8, color=(0.62, 0.45, 0.3))
    P.monitor((-0.6, 1.75, 0.78), w=0.7, h=0.42)
    rbox("LampHead", (0.2, 0.25, 0.12), (0.05, 1.68, 1.3), (1.0, 0.85, 0.5), emission=4.0, bevel=0.04)
    light("POINT", (0.05, 1.5, 1.25), 90, 0.3, (1.0, 0.8, 0.5))
    J = person("howells", loc=(0.3, 0.9, 0), rot=10, name="Me", N=N, head=1.28)
    expr(J, "flat", 1)
    expr(J, "smile", int(N * 0.7))
    kp(J, 1, head=(0, 0, 0), shoulder_R=(-20, 10, 0), elbow_R=(-30, 0, 0))
    for k, f in enumerate(range(int(N * 0.15), int(N * 0.6), 9)):  # shakes head: no thief, no war, no storm
        kp(J, f, head=(0, 0, 14 if k % 2 else -14))
    kp(J, int(N * 0.65), head=(-6, 0, 0), shoulder_R=(-100, 20, 0), elbow_R=(-110, 0, 0))
    kp(J, N, head=(-8, 6, 0), shoulder_R=(-105, 20, 0), elbow_R=(-115, 0, 0))
    # three icons float up and pop: mask (thief), helmet (war), cloud (storm)
    icons = []
    m = sphere("IcoMask", 0.18, (0, 0, 0), (0.1, 0.1, 0.12))
    m.scale = (1.4, 0.4, 0.6)
    h = sphere("IcoHelm", 0.18, (0, 0, 0), (0.35, 0.4, 0.3))
    h.scale = (1.1, 1.1, 0.7)
    c = sphere("IcoCloud", 0.2, (0, 0, 0), (0.55, 0.58, 0.65))
    c.scale = (1.6, 0.6, 0.8)
    for k, o in enumerate((m, h, c)):
        x = -0.6 + k * 0.6
        f0 = int(N * 0.12) + k * int(N * 0.12)
        keyseq(o, "location", [(f0, (x, 0.5, 2.15)), (f0 + 20, (x, 0.5, 2.3))])
        keyseq(o, "scale", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 5, tuple(v * 1.2 for v in o.scale)), (f0 + 8, tuple(o.scale)),
                            (int(N * 0.65), tuple(o.scale)), (int(N * 0.68), (0, 0, 0))])
        x_ = text("x", (x, 0.45, 2.15), size=0.45, color=(0.9, 0.1, 0.1), emission=1.0)
        keyseq(x_, "scale", [(1, (0, 0, 0)), (f0 + 10, (0, 0, 0)), (f0 + 14, (1.2, 1.2, 1.2)), (int(N * 0.65), (1, 1, 1)), (int(N * 0.68), (0, 0, 0))])
    light("AREA", (-2, -4, 4), 650, 5, (0.9, 0.92, 1.0))
    camera((0.6, -2.5, 1.65), (0.1, 1.0, 1.55), lens=32, N=N, to=(0.45, -1.9, 1.65))


def finale(N):
    setup(N, sky=(0.95, 0.85, 0.7))
    room(wall=(0.93, 0.86, 0.74), floor=(0.55, 0.38, 0.25))
    window(1.6, 3.2, sky=(1.0, 0.75, 0.45), hill=(0.45, 0.55, 0.3))
    P.desk((-0.3, 1.6, 0), w=1.8, d=0.8, color=(0.62, 0.45, 0.3))
    P.monitor((-0.7, 1.75, 0.78), w=0.7, h=0.42)
    box = rbox("BackupBox", (0.45, 0.35, 0.25), (0.75, 1.4, 0.92), (0.2, 0.55, 0.85), bevel=0.03)
    t = text("BACKUP", (0.75, 1.22, 0.95), size=0.08, color=(1, 1, 1), emission=1.0)
    J = person("howells", loc=(-0.15, 0.8, 0), rot=-25, name="Howells", N=N, head=1.25)
    d = drive((0, 0, 0), s=1.0, name="FinalDrive")
    t_in = int(N * 0.35)
    keyseq(d, "location", [(1, (0.1, 0.65, 1.15)), (int(N * 0.2), (0.4, 1.0, 1.3)), (t_in, (0.75, 1.4, 1.0))])
    keyseq(d, "scale", [(t_in, (1, 1, 1)), (t_in + 1, (0, 0, 0))])
    kp(J, 1, shoulder_L=(-60, -10, 0), elbow_L=(-50, 0, 0), head=(10, 0, 20))
    kp(J, t_in, shoulder_L=(-80, 10, 0), elbow_L=(-15, 0, 0), head=(18, 0, 30))
    kp(J, int(N * 0.55), shoulder_L=(-20, -10, 0), elbow_L=(-30, 0, 0), head=(-5, 0, 10), shoulder_R=(-60, 40, 0), elbow_R=(-90, 0, 0))
    kp(J, N, shoulder_L=(-20, -10, 0), elbow_L=(-30, 0, 0), head=(-8, 0, 12), shoulder_R=(-60, 40, 0), elbow_R=(-95, 0, 0))
    expr(J, "smile", 1)
    expr(J, "grin", int(N * 0.5))
    g = sphere("BoxGlow", 0.15, (0.75, 1.4, 1.08), GOLD, emission=8)
    keyseq(g, "scale", [(1, (0, 0, 0)), (t_in, (0, 0, 0)), (t_in + 5, (1.4, 1.4, 0.4)), (t_in + 30, (0, 0, 0))])
    lib.key_light(650, loc=(-3, -4, 5), size=5)
    lib.key_light(500, loc=(1.6, 4.5, 2.5), size=2)
    camera((0.6, -1.6, 1.55), (0.2, 1.2, 1.2), lens=35, N=N, to=(0.9, -3.6, 1.9), to_target=(0.1, 1.4, 1.3))


SCENES = {"withdraw": withdraw, "oldwallet": oldwallet, "crowd": crowd_shot, "thething": thething, "finale": finale}
