"""3D: the ladder of lies"""
from lad5 import *
from lad5 import _mat


def T(k, x=0.0, y=0.0, z=0.0):
    """a point near the step k"""
    return (X5[k] + x, y, H5[k] + z)


def h13(N):
    """all the steps shoot up"""
    n = len(ORD5)
    H = {k: rise(0.02, H5[k], 1 + i * 1.9, 13, "back") for i, k in enumerate(ORD5)}
    lad5(N, "top", H=H)
    e, o = cloth5((0, 0, 0))
    anim(e, "location", lambda f: (X5["top"], 0.1, H["top"](f)), 1, None)
    cam([(1, (-1.2, -6.6, 1.3), (1.0, 0, 1.5)), (int(N * 0.45), (5.0, -14.5, 4.6), (7.4, 0, 3.4)), (N, (9.5, -27, 10.5), (13.2, 0, 7.2))], 31, "s", drift=0.004)
    del n


def h14(N):
    """up along the ladder to the red cloth"""
    lad5(N, "top")
    cloth5((X5["top"], 0.1, H5["top"]))
    puffs(9, (-20, 60, 20, 50), 11, 5.0, None, 3, alpha=0.9)
    cam([(1, T("lustig", 0.2, -8.0, 1.6), T("lustig", 1.0, 0, 1.1)), (int(N * 0.55), T("moon", -1.0, -10.5, 2.6), T("moon", 1.6, 0, 1.6)), (N, T("top", -1.5, -6.6, 1.9), T("top", 0.0, 0, 1.15))], 32, "s", drift=0.004)


def h15(N):
    """he comes in and meets the smallest liar"""
    lad5(N, "ponzi")
    f1, f2 = fr("bottom"), fr("one")
    P = hero()
    P.mocap("104_19", 1, N + 2, start=1.5, face=90, at=(-3.55, -1.5), speed=1.0, look=lambda f: ((X5["lustig"], 0.4, H5["lustig"] + 1.6), 0.8 * S2(f, 10, 24)))
    Q = hero("End")
    st = f1 + 8
    Q.mocap("77_02", 1, N + 2, start=5.0, face=26, at=(0, 0), inplace=True, look=lambda f: (lerp((0.2, 0.4, 2.2), (0.6, -9, 1.7), S2(f, f2 - 12, f2 - 2)), 0.9),
            ik={"R": lambda f: ((-0.34, -0.42, 1.42), S2(f, f2 - 7, f2 + 4), (0.0, -0.12, 1.0), (0.1, -1.0, 0.1))})
    Q.curl(0.95, "R")
    for b in ("finger2-1.R", "finger2-2.R", "finger2-3.R"):
        Q.ob.pose.bones[b].rotation_mode = "QUATERNION"
        Q.ob.pose.bones[b].rotation_quaternion = (1, 0, 0, 0)
    P.blink([20, 60])
    # the walk ends where he is at the frame `st`: the standing man takes over there
    sc = bpy.context.scene
    sc.frame_set(st)
    p = P.ob.matrix_world @ P.ob.pose.bones["root"].head
    sc.frame_set(1)
    b = Q.ob.location.copy()
    Q.ob.location = (p.x, p.y, b.z)
    showP(P, None, st)
    showP(Q, st)
    cam([(1, (-1.4, -9.0, 2.2), (-0.2, 0, 1.6)), (st, (-0.5, -7.2, 1.9), (-0.45, 0, 1.35)), (N, (-0.45, -6.2, 1.75), (-0.42, 0, 1.38))], 33, "s", drift=0.004)


def l20(N):
    """the second step comes up, he walks over and rides up"""
    f1, f2 = fr("suits"), fr("scalpel")
    fn = lift("lustig", "demara", 8, f2 - 16)
    L = lad5(N, "demara", H={"demara": fn})
    popst(L["demara"][1], f2 - 5)
    P = rider(N, "lustig", "demara", 30, 30 + 34, fn, look=lambda f: (lerp((3.0, -4.0, 1.7), (2.6, -0.9, 2.3), S2(f, f2 - 12, f2 - 2)), 0.85 * S2(f, 2, 12) * (1 - S2(f, 28, 36) * (1 - S2(f, 60, 68)))))
    P.blink([14, 58, 88])
    cam([(1, T("lustig", 0.6, -6.6, 1.6), T("lustig", 0.7, 0, 1.0)), (f1 + 8, T("lustig", 1.9, -6.6, 1.8), T("lustig", 2.0, 0, 1.0)), (f2 - 12, T("demara", 0.0, -6.5, 1.45), T("demara", -0.2, 0, 0.72)), (N, T("demara", 0.2, -6.0, 1.35), T("demara", -0.05, 0, 0.70))], 33, "s", drift=0.004)


def d19(N):
    """he shoots up with the next step, a prince flips up"""
    f1 = fr("person")
    fn = rise(H5["demara"], H5["macg"], 3, 14)
    L = lad5(N, "macg", H={"macg": fn})
    popst(L["macg"][1], fr("invented") + 6)
    P = onstep(N, "macg", face=20, fn=fn, look=lambda f: (lerp((0.8, -6, 1.9), (2.4, -0.9, 2.4), S2(f, f1 - 20, f1 - 10)), 0.9))
    P.blink([8, 40])
    cam([(1, T("demara", 0.4, -6.4, 1.4), T("demara", 0.9, 0, 1.0)), (N, T("macg", 0.1, -6.0, 1.4), T("macg", -0.02, 0, 0.72))], 33, "s", drift=0.004)


def m22(N):
    """past the human liars to the wooden one: knock, knock"""
    f1, f2 = fr("human"), fr("wood")
    fn = rise(0.02, H5["turk"], f1 - 6, 18)
    L = lad5(N, "turk", H={"turk": fn})
    del L
    k = [f2 - 8, f2 - 1, f2 + 6]
    kn = lambda f: sum(math.exp(-((f - a) / 1.6) ** 2) for a in k)  # noqa: E731
    P = onstep(N, "turk", x=-1.04, y=0.02, face=34, fn=fn, look=lambda f: ((2.2, -0.6, 1.75), 0.85),
               ik={"L": lambda f: ((0.13 + 0.075 * kn(f), -0.30, 1.02), S2(f, k[0] - 16, k[0] - 4), (1.0, 0.12, 0.10), (0.1, -0.6, -0.8))})
    P.curl(0.95, "L")
    P.blink([50, 84])
    cam([(1, T("lustig", 0.4, -6.4, 1.9), T("lustig", 0.9, 0, 1.2)), (f1 + 2, T("macg", -0.3, -6.6, 1.8), T("macg", 0.5, 0, 1.15)), (f2 - 12, T("turk", -0.3, -5.0, 1.6), T("turk", -0.25, 0, 1.05)), (N, T("turk", -0.35, -4.2, 1.55), T("turk", -0.3, 0, 1.08))], 33, "s", drift=0.004)


def t15(N):
    """from the box to the smile"""
    f1, f2, f3 = fr("room"), fr("to"), fr("smile")
    fn = lift("turk", "ponzi", f1 - 2, f3 - 30)
    L = lad5(N, "ponzi", H={"ponzi": fn})
    popst(L["ponzi"][1], f3 - 6)
    a = f2 + 8
    P = rider(N, "turk", "ponzi", a, a + 34, fn, x0=0.62, look=lambda f: (lerp(lerp((-2.4, -1.2, 1.8), (0.3, -9, 2.3), S2(f, 8, 20)), (2.6, -1.0, 2.3), S2(f, f3 - 14, f3 - 4)), 0.8 * (1 - S2(f, a - 4, a + 4) * (1 - S2(f, a + 30, a + 40)))))
    P.blink([18, 66, 120])
    cam([(1, T("turk", 0.1, -5.4, 1.6), T("turk", 0.05, 0, 1.05)), (f1 - 6, T("turk", 0.5, -6.3, 1.45), T("turk", 0.45, 0, 0.74)), (f2, T("turk", 0.9, -6.7, 1.5), T("turk", 1.0, 0, 0.78)), (f3 - 14, T("ponzi", 0.0, -6.3, 1.45), T("ponzi", -0.1, 0, 0.74)), (N, T("ponzi", 0.25, -5.8, 1.4), T("ponzi", 0.05, 0, 0.72))], 33, "s", drift=0.004)


def _paper(parent=None):
    e = empty((0, 0, 0), "News", parent)
    m = _mat("SunP", lambda: img_mat("SunP", os.path.join(R, "assets", "tex5", "sun.png"), 0.85, 0.1))
    for s in (-1, 1):                                                     # two halves with a fold
        V = [(0, 0, -0.40), (s * 0.31, 0.10, -0.40), (s * 0.31, 0.10, 0.40), (0, 0, 0.40)]
        U = [(0.5, 0), (0.5 + s * 0.5, 0), (0.5 + s * 0.5, 1), (0.5, 1)]
        mesh("Half", V, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], m, (0, 0, 0), False, e, uv=U, solid=0.004)
    return e


def p14(N):
    """he reads the paper; the next liar is the paper"""
    f1, f2 = fr("our"), fr("newspaper", 1)
    fn = rise(0.02, H5["moon"], f1 - 4, 20)
    L = lad5(N, "moon", H={"moon": fn})
    popst(L["moon"][1], f2 - 2)
    x0, z0 = X5["ponzi"] + 0.62, H5["ponzi"]
    d = lambda f: S2(f, f1 - 6, f1 + 8)  # noqa: E731
    P = onstep(N, "ponzi", x=0.62, y=-0.62, face=0, look=lambda f: (lerp((0, -1.0, 1.35), (3.2, -2.0, 2.4), d(f)), 0.85),
               ik={"R": lambda f: ((-0.33, -0.44, 1.32 - 0.26 * d(f)), 1.0, (0.35, -0.75, 0.45), (0.85, 0.1, 0.2)), "L": lambda f: ((0.33, -0.44, 1.32 - 0.26 * d(f)), 1.0, (-0.35, -0.75, 0.45), (-0.85, 0.1, 0.2))})
    P.curl(0.6)
    P.blink([30, 64])
    e = _paper()
    anim(e, "location", lambda f: (x0, -1.17, z0 + 1.42 - 0.28 * d(f)), 1, None)
    e.rotation_euler = (math.radians(-10), 0, 0)
    cam([(1, T("ponzi", 0.5, -4.4, 1.7), T("ponzi", 0.42, 0, 1.25)), (f1, T("ponzi", 0.9, -5.2, 1.7), T("ponzi", 0.8, 0, 1.2)), (N, T("moon", -0.7, -6.2, 1.3), T("moon", -0.75, 0, 0.74))], 33, "s", drift=0.004)


def o15(N):
    """imagine what you can do with television"""
    f1, f2 = fr("imagine"), fr("television")
    fn = rise(0.02, H5["spag"], f1 + 2, 22)
    L = lad5(N, "spag", H={"spag": fn})
    popst(L["spag"][1], f2 - 4)
    P = onstep(N, "moon", x=0.80, y=-0.70, face=24, look=lambda f: (lerp((0.1, -9, 2.2), (3.0, -0.6, 3.2), S2(f, f1 - 4, f1 + 10)), 0.9))
    P.blink([24, 70, 96])
    cam([(1, T("moon", 0.2, -5.0, 1.6), T("moon", 0.15, 0, 1.12)), (f1, T("moon", 0.7, -5.6, 1.7), T("moon", 0.7, 0, 1.2)), (N, T("spag", -0.6, -6.6, 1.2), T("spag", -0.65, 0, 0.85))], 33, "s", drift=0.004)


def s12(N):
    """a shrug, then a skull"""
    f1, f2 = fr("you", 1), fr("scientists")
    fn = rise(0.02, H5["pilt"], f1 - 4, 20)
    L = lad5(N, "pilt", H={"pilt": fn})
    popst(L["pilt"][1], f2 - 2)
    s = lambda f: S2(f, 2, 12) * (1 - S2(f, f1 - 8, f1 + 4))  # noqa: E731
    P = onstep(N, "spag", x=0.74, y=-0.70, face=12, look=lambda f: (lerp((0.2, -9, 2.2), (3.0, -0.6, 3.2), S2(f, f1, f1 + 10)), 0.9),
               ik={"R": lambda f: ((-0.50, -0.26, 1.16 + 0.05 * math.sin(f * 0.5)), s(f), (-0.6, -0.75, 0.15), (0.0, 0.0, 1.0)), "L": lambda f: ((0.50, -0.26, 1.16 + 0.05 * math.sin(f * 0.5)), s(f), (0.6, -0.75, 0.15), (0.0, 0.0, 1.0))})
    P.curl(0.12)
    P.blink([20, 58, 92])
    cam([(1, T("spag", 0.7, -4.4, 1.55), T("spag", 0.52, 0, 1.2)), (f1, T("spag", 0.9, -5.2, 1.7), T("spag", 0.85, 0, 1.2)), (N, T("pilt", -0.65, -6.4, 1.2), T("pilt", -0.75, 0, 0.8))], 33, "s", drift=0.004)


def k13(N):
    """it gets dark; one light, one briefcase"""
    f1, f2 = fr("lie"), fr("dead")
    fn = rise(0.02, H5["minc"], 6, 34)
    lad5(N, "minc", H={"minc": fn})
    dim([(1, 1.0), (4, 1.0), (24, 0.10)], T("minc", 0, 0.3, 0), 8.0, 2400, 26)
    cam([(1, T("pilt", 0.2, -7.2, 1.7), T("pilt", 0.8, 0, 1.1)), (f2, T("minc", -0.5, -6.2, 1.4), T("minc", 0, 0, 0.74)), (N, T("minc", -0.3, -5.6, 1.25), T("minc", 0, 0, 0.64))], 33, "s", drift=0.004)
    S["look_vig"] = 0.30


def c18(N):
    """from the briefcase to the paper that fooled a continent"""
    f1, f2 = fr("one", 1), fr("paper")
    fn = rise(0.02, H5["dona"], f1 - 6, 20)
    L = lad5(N, "dona", H={"dona": fn})
    popst(L["dona"][1], f2 - 3)
    P = onstep(N, "minc", x=0.86, y=-0.72, face=-6, look=lambda f: (lerp((-0.6, -2.0, 0.6), (3.0, -0.6, 3.4), S2(f, f1 - 2, f1 + 10)), 0.9))
    P.blink([26, 60, 90])
    cam([(1, T("minc", 0.3, -5.0, 1.55), T("minc", 0.22, 0, 1.08)), (f1, T("minc", 0.8, -5.6, 1.7), T("minc", 0.8, 0, 1.2)), (N, T("dona", -0.6, -6.4, 1.3), T("dona", -0.6, 0, 0.9))], 33, "s", drift=0.004)


def n12(N):
    """he looks up at the last step"""
    lad5(N, "top", items=ORD5[6:])
    cloth5((X5["top"], 0.1, H5["top"]))
    P = onstep(N, "dona", x=0.80, y=-0.70, face=34, look=lambda f: ((2.0, 0.6, 5.0), 0.95 * S2(f, 1, 9)))
    P.blink([5])
    cam([(1, T("dona", 0.6, -6.4, 1.5), T("dona", 0.9, 0, 1.6)), (N, T("dona", 1.2, -8.8, 2.0), T("dona", 1.6, 0, 2.55))], 32, "s", drift=0.004)


def n13(N):
    """past the country, Hitler and half of Europe, up to the cloth"""
    lad5(N, "top")
    cloth5((X5["top"], 0.1, H5["top"]))
    puffs(9, (-20, 60, 20, 50), 11, 5.0, None, 3, alpha=0.9)
    a, b, c = fr("country"), fr("hitler"), fr("europe")
    cam([(1, T("lustig", 0.0, -8.5, 2.0), T("lustig", 0.6, 0, 1.2)), (a + 4, T("macg", -0.2, -6.3, 1.4), T("macg", 0, 0, 0.75)), (a + 12, T("macg", 0.0, -6.2, 1.4), T("macg", 0.1, 0, 0.74)),
         (b + 3, T("minc", -0.3, -6.3, 1.4), T("minc", 0, 0, 0.75)), (b + 11, T("minc", -0.1, -6.2, 1.4), T("minc", 0.1, 0, 0.74)), (c - 2, T("dona", -0.3, -6.3, 1.4), T("dona", 0, 0, 0.75)), (N, T("top", -0.8, -7.4, 1.6), T("top", -0.1, 0, 1.1))], 32, "s", drift=0.004)


def _point(P):
    P.curl(0.95, "R")
    for b in ("finger2-1.R", "finger2-2.R", "finger2-3.R"):
        P.ob.pose.bones[b].rotation_mode = "QUATERNION"
        P.ob.pose.bones[b].rotation_quaternion = (1, 0, 0, 0)


def z1(N):
    """you've told it"""
    lad5(N, "top", items=["minc", "dona", "top"])
    cloth5((X5["top"] + 0.45, 0.35, H5["top"]))
    f1 = fr("you")
    P = onstep(N, "top", x=-0.62, y=-0.55, face=4, look=lambda f: ((0.6, -9, 2.0), 1.0), ik={"R": lambda f: ((-0.12, -0.62, 1.46), S2(f, f1 - 3, f1 + 7), (0.12, -1.0, 0.02), (0.2, 0.1, -1.0))})
    _point(P)
    P.blink([22, 48])
    puffs(9, (-10, 60, 20, 50), 11, 5.0, None, 3, alpha=0.9)
    cam([(1, T("top", 0.1, -5.4, 1.75), T("top", -0.05, 0, 1.12)), (N, T("top", -0.15, -4.1, 1.65), T("top", -0.2, 0, 1.22))], 32, "s", drift=0.004)


def z2(N):
    """his hand is on the cloth"""
    lad5(N, "top", items=["minc", "dona", "top"])
    e, o = cloth5((X5["top"] + 0.45, 0.35, H5["top"]))
    f1 = fr("ready")
    anim(o, "rotation_euler", lambda f: (0, math.radians(-3.0 * S2(f, f1 - 4, f1 + 6) + 0.8 * math.sin(f * 0.9) * S2(f, f1, f1 + 6)), 0), 1, None)
    P = onstep(N, "top", x=-0.86, y=-0.30, face=22, look=lambda f: (lerp((1.6, -0.6, 1.9), (0.9, -9, 2.2), S2(f, f1 - 8, f1)), 0.95),
               ik={"L": lambda f: ((0.47, 0.24, 1.50 - 0.12 * S2(f, f1 - 2, f1 + 8)), S2(f, 1, 12), (0.95, 0.25, 0.1), (0.1, 0.2, -1.0))})
    P.curl(0.7, "L")
    P.blink([14, 34])
    cam([(1, T("top", 0.35, -4.6, 1.7), T("top", 0.0, 0, 1.2)), (N, T("top", 0.25, -3.9, 1.65), T("top", -0.02, 0, 1.25))], 32, "s", drift=0.004)


def z14(N):
    """the biggest liar of all; far below, the small ones"""
    lad5(N, "top")
    phone5((X5["top"] + 0.42, 0.30, H5["top"]), 2.35)
    P = onstep(N, "top", x=-0.72, y=-0.45, face=16, look=lambda f: (lerp((1.6, -1.2, 1.8), (-9, -9, -3.0), S2(f, 10, 28)), 0.8))
    P.blink([18, 50])
    puffs(9, (-20, 60, 20, 50), 11, 5.0, None, 3, alpha=0.9)
    cam([(1, T("top", 0.4, -5.2, 1.7), T("top", 0.0, 0, 1.2)), (int(N * 0.3), T("top", 0.2, -6.0, 2.0), T("top", -0.3, 0, 1.0)), (N, T("top", 4.0, -20.0, 7.5), T("top", -7.0, 0, -4.2))], 31, "s", drift=0.004)


SCENES = {k: globals()[k] for k in ("h13", "h14", "h15", "l20", "d19", "m22", "t15", "p14", "o15", "s12", "k13", "c18", "n12", "n13", "z1", "z2", "z14")}
