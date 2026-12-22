"""The biggest thieves wore suits: Marcos and Suharto."""
from lad import *
from pr2 import _mat
from s_hook import _studio
from s_hatton import dark, lamp
from s_antwerp import beam

TX = os.path.join(R, "assets/tex3/")


def su_swap(N):
    """the masked thief turns round once and is a gentleman in a suit"""
    _studio(N, (0, 0, 1.1), 1500, 520, rough=0.28)
    beam((0.35, 0.9, 6.4), (0, 0.35, 0.0), 0.10, 1.5, (0.85, 0.92, 1.0), 0.20, "Hz", 48, 0.84)
    sw = 103                                                              # "They wore suits"
    yaw = lambda f: 360 * 2 * ease((f - (sw - 11)) / 24, "io")  # noqa: E731
    look = lambda f: ((0.5 * math.sin(f / 15), -6, 1.62), 0.85)  # noqa: E731
    A = Person("Thief", "thief", fingers=0.35)
    A.mocap("77_02", 1, N + 2, start=3.0, face=0, at=(0, 0), inplace=True, look=look,
            ik={"R": lambda f: ((-0.30, -0.16, 0.86), 0.0, (0, 0, -1))})
    B = Person("Boss", "suit", fingers=0.3, hair="darkgrey", hair_style="receding", skin="tan", belly=0.5)
    B.mocap("77_02", 1, N + 2, start=3.0, face=0, at=(0, 0), inplace=True, look=look,
            ik={"R": lambda f: ((-0.06, -0.24, 1.12 + 0.012 * math.sin(f * 0.6)), ease((f - sw - 8) / 14, "s"), (0.8, 0.0, 0.35), (0, 1, 0), (-1, -0.2, -0.5))})
    for P, a, z in ((A, 1, sw), (B, sw, None)):
        r0 = P.ob.rotation_euler.z
        anim(P.ob, "rotation_euler", lambda f, r0=r0: (0, 0, r0 + math.radians(yaw(f))))
        for o in P.parts:
            show(o, a, z)
    b = bag((0.62, -0.10, 0), 0.72, (0.03, 0.03, 0.035), 3)
    for o in [b] + list(b.children_recursive):
        show(o, 1, sw - 2)
    # suitcase takes its place
    e = empty((0.60, -0.12, 0), "Case")
    lt = M("CaseL", (0.13, 0.065, 0.035), 0.35, 0.5, coat=0.4)
    box((0.46, 0.15, 0.36), (0, 0, 0.19), lt, 0.02, parent=e)
    box((0.465, 0.155, 0.012), (0, 0, 0.19), G(), 0.003, parent=e)
    tube([(-0.08, 0, 0.37), (-0.07, 0, 0.42), (0.07, 0, 0.42), (0.08, 0, 0.37)], 0.012, lt, e, 10)
    for sx in (-0.13, 0.13):
        box((0.05, 0.16, 0.03), (sx, 0, 0.30), G(), 0.004, parent=e)
    e.rotation_euler.z = math.radians(-16)
    pop(e, sw + 6, 9)
    burst((0, 0, 0.1), sw - 3, 20, 2.0, 0.34, 26, (0.55, 0.60, 0.70), 5, 0.45, alpha=0.45)
    track("head", (0, -0.1, 1.66))
    track("chest", (0, -0.1, 1.25))
    cam([(1, (0.25, -4.6, 1.35), (0.0, 0, 1.02)), (80, (0.10, -3.1, 1.52), (0.0, 0, 1.36)), (sw - 4, (0.05, -3.1, 1.50), (0.0, 0, 1.32)), (N, (-0.1, -4.4, 1.32), (0.06, 0, 1.02))], 38, "s")


def shoes(N):
    dark(N, 0.42, (1.0, 0.94, 0.86), 0.45, 0.3, 1.04)
    box((26, 16, 0.1), (0, -2, -0.05), checker("ShF", (0.86, 0.83, 0.77), (0.76, 0.71, 0.63), 0.9, 0.10, 0), 0)
    box((26, 0.2, 5.4), (0, 0.75, 2.7), M("ShW", (0.72, 0.66, 0.56), 0.8), 0)
    nx, nz = 24, 11
    for k in range(4):
        shelf_shoes(nx, nz, (-8.9 + 5.94 * k, 0.30, 0.0), 0, None, 5 + k)
    g = G()
    for k in range(5):
        x = -11.87 + 5.94 * k
        box((0.16, 0.34, 4.1), (x, 0.22, 2.05), M("ShCol", (0.94, 0.92, 0.88), 0.5), 0.02)
        box((0.20, 0.38, 0.08), (x, 0.21, 4.08), g, 0.01)
    for k in range(9):
        light("AREA", (-10 + 2.5 * k, -1.4, 4.3), 46, 1.0, (1.0, 0.92, 0.80), (-10 + 2.5 * k, 0.3, 1.8))
    # rolling ladder with brass rails
    wd = wood("LadW", (0.36, 0.20, 0.10), (0.50, 0.30, 0.16), 0.4, 0.4)
    e = root((2.35, -0.55, 0), 0)
    for sx in (-0.24, 0.24):
        cyl(0.028, 4.2, (sx, 0.26, 2.02), wd, (-15, 0, 0), e, 14)
    for q in range(13):
        z = 0.32 + 0.29 * q
        cyl(0.018, 0.48, (0, -0.24 + 0.268 * z - 0.0, z), wd, (0, 90, 0), e, 10)
    cyl(0.022, 26, (0, -0.02 + 0.0, 4.02), g, (0, 90, 0), None, 16)
    P = Person("Man", "tshirt", fingers=0.3)
    P.mocap("77_02", 1, N + 2, start=6.0, face=176, at=(-0.55, -2.2), inplace=True, look=lambda f: ((-3.4 + 7.0 * ease((f - 8) / 62, "s"), 0.4, 2.0 + 1.7 * math.sin(math.pi * ease((f - 8) / 62, "s"))), 0.97))
    # an opened box with a pair
    hr = root((0.55, -1.75, 0), 18)
    box((0.34, 0.24, 0.13), (0, 0, 0.065), M("ShBox", (0.86, 0.16, 0.24), 0.6), 0.004, parent=hr)
    for sx in (-0.06, 0.06):
        heel((sx, 0.0, 0.135), 0, 1.0, (0.85, 0.62, 0.20), hr)
    track("wall", (0, 0.3, 3.0))
    cam([(1, (-1.6, -4.0, 1.35), (-1.3, 0, 1.55)), (N, (0.7, -6.4, 2.15), (0.35, 0, 1.85))], 30, "s")


def ma_ladder(N):
    out = lad(N, "coin", ["truck", "coin", "shoe"], ("shoe", 74), dur=44)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=42, at=(X["coin"] - 0.88, -0.90), z=HT["coin"], look=lambda f: ((X["shoe"], 0, 2.0 + 8.0 * ease((f - 74) / 44)) if f > 40 else (X["coin"] - 4, -9, 8.6), 0.95))
    P.blink([20, 64, 110])
    track("top", out["shoe"][1], (0, 0, 2.2))
    track("base", (X["shoe"], -1.2, 1.4))
    cam([(1, (X["coin"] - 0.6, -10.4, 7.6), (X["coin"] + 0.6, 0, 7.4)), (62, (X["coin"] + 0.8, -11.6, 7.4), (X["coin"] + 1.8, 0, 7.0)), (N, (X["coin"] + 2.7, -14.4, 8.8), (X["coin"] + 3.2, 0, 7.9))], 31, "s")


def sh_ladder(N):
    out = lad(N, "shoe", ["coin", "shoe", "chair"], ("chair", 36), dur=56)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=9.0, face=42, at=(X["shoe"] - 0.88, -0.90), z=HT["shoe"], look=lambda f: ((X["chair"], 0, 3.0 + 9.4 * ease((f - 36) / 56)), 0.95))
    P.blink([26, 90])
    track("top", out["chair"][1], (0, 0, 2.6))
    cam([(1, (X["shoe"] + 0.4, -11.6, 9.4), (X["shoe"] + 1.6, 0, 9.0)), (N, (X["shoe"] + 2.7, -15.4, 11.4), (X["shoe"] + 3.2, 0, 10.4))], 31, "s")


def prison(N):
    dark(N, 0.20, (0.70, 0.82, 1.0), 0.55, 0.45, 1.15)
    r = cell()
    d = bpy.data.objects[r["door"]]
    anim(d, "rotation_euler", lambda f: (0, 0, math.radians(-58 - 26 * math.sin(f / 15) * math.exp(-f / 60))))
    beam((0.0, 3.3, 2.15), (0.25, 0.9, 0.0), 0.34, 0.75, (0.80, 0.90, 1.0), 0.20, "Win", 40, 0.75)
    light("SPOT", (0.0, 3.2, 2.35), 900, 0.12, (0.75, 0.87, 1.0), (0.25, 0.8, 0.0), 52, 0.5)
    light("AREA", (0, 1.6, 2.72), 46, 1.2, (0.90, 0.96, 1.0), (0, 1.6, 0))
    light("AREA", (-1.8, -2.6, 2.7), 70, 1.4, (1.0, 0.84, 0.62), (0, 0, 1.0))
    # cobweb across the open doorway corner
    wb = M("Web", (0.86, 0.88, 0.92), 0.8)
    c0 = Vector((0.47, 0.0, 2.02))
    an = [math.radians(a) for a in (180, 200, 222, 245, 270)]
    R0 = (0.50, 0.55, 0.52, 0.60, 0.58)
    for a, q in zip(an, R0):
        tube([tuple(c0), (c0.x + q * math.cos(a), 0.01, c0.z + q * math.sin(a))], 0.0018, wb, None, 5)
    for m in range(1, 7):
        pts = []
        for i in range(len(an)):
            q = R0[i] * m / 6.5
            pts.append((c0.x + q * math.cos(an[i]), 0.005, c0.z + q * math.sin(an[i])))
            if i < len(an) - 1:
                b, q2 = (an[i] + an[i + 1]) / 2, (R0[i] + R0[i + 1]) / 2 * m / 6.5 * 0.88
                pts.append((c0.x + q2 * math.cos(b), 0.005, c0.z + q2 * math.sin(b)))
        tube(pts, 0.0013, wb, None, 5)
    track("cell", (0, 0.5, 2.0))
    cam([(1, (0.9, -4.0, 1.55), (0.12, 0.6, 1.30)), (N, (0.35, -3.1, 1.50), (0.05, 0.8, 1.28))], 30, "s")


SCENES = {"su_swap": su_swap, "shoes": shoes, "ma_ladder": ma_ladder, "sh_ladder": sh_ladder, "prison": prison}
