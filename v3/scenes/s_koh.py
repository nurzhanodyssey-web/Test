"""Top of the ladder: the Koh-i-Noor."""
from lad import *
from pr2 import _mat
from s_hook import _studio
from s_antwerp import beam


def in_front(o, p, t, f0, f1):
    """keep a glint at the share t of the way from the camera to the point p, so the thing at p never cuts it"""
    sc, c, p, at = bpy.context.scene, S["cam"], Vector(p), {}
    for f in range(f0, f1 + 1):
        sc.frame_set(f)
        at[f] = c.matrix_world.translation.copy()
    anim(o, "location", lambda f: tuple(at[f] + (p - at[f]) * t), f0, f1)


def top(N):
    out = lad(N, "koh", ["coin", "shoe", "chair", "koh"])
    x = X["koh"]
    k = out["koh"][2]
    for z, n, s, sd in ((9.0, 9, 2.0, 2), (12.5, 8, 2.4, 5)):
        puffs(n, (x - 22, x + 22, 9, 26), z, s, None, sd)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=40, at=(X["chair"] - 0.95, -0.95), z=HT["chair"], look=lambda f: ((x, 0, HT["koh"] + 0.8), 0.95))
    P.blink([30, 80])
    light("AREA", (x - 3.0, -4.0, HT["koh"] + 4.0), 420, 1.6, (1, 0.97, 0.9), (x, 0, HT["koh"] + 0.8))
    T = [((x + a, b, HT["koh"] + z), f0, sparkle((x + a, b, HT["koh"] + z), s * 0.72, f0, 14)) for a, b, z, s, f0 in
         ((0.30, -0.45, 1.05, 0.75, 72), (-0.42, -0.30, 0.80, 0.55, 80), (0.05, -0.50, 0.66, 0.60, 88))]
    track("dia", (x, 0, HT["koh"] + 1.7))
    cam([(1, (X["coin"] + 1.0, -17.0, 4.2), (X["coin"] + 3.4, 0, 6.0)), (56, (x - 5.6, -12.6, 13.4), (x - 2.6, 0, 12.6)), (N, (x - 1.5, -6.0, HT["koh"] + 2.1), (x - 0.10, 0, HT["koh"] + 0.72))], 32, "s")
    for p, f0, o in T:
        in_front(o, p, 0.72, f0 - 1, min(N + 2, f0 + 15))


def koh(N):
    _studio(N, (0, 0, 0.75), 1100, 620, rough=0.22)
    beam((0.25, 0.7, 5.6), (0, 0.2, 0.0), 0.10, 1.25, (0.90, 0.95, 1.0), 0.26, "Hz", 48, 0.84)
    cushion((0, 0, 0), 1.0)
    d = diamond((0, 0, 0.98), 0.62, (24, 0, 12), None, 7, (0.93, 0.96, 1.0), 1.18)
    anim(d, "rotation_euler", lambda f: (math.radians(24), 0, math.radians(12 + 1.15 * f)))
    anim(d, "location", lambda f: (0, 0, 0.98 + 0.035 * math.sin(f / 9)))
    for a, e, s in ((-3.2, 60, 1.0), (3.0, 48, 0.8), (0.2, 40, 0.6)):
        light("AREA", (a, -2.4, 2.4), e, s, (1, 1, 1), (0, 0, 0.95))
    for q, (x, z, s, f0) in enumerate(((0.36, 1.22, 0.55, 8), (-0.44, 1.10, 0.42, 18), (0.10, 0.86, 0.40, 26), (0.50, 0.98, 0.36, 34))):
        sparkle((x, -0.66, z), s, f0, 14)
    track("dia", (0, 0, 1.55))
    cam([(1, (0.55, -3.2, 1.55), (0, 0, 0.86)), (N, (0.15, -2.55, 1.42), (0, 0, 0.90))], 40, "s")


SCENES = {"top": top, "koh": koh}
