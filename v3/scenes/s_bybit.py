"""The Bybit hack, February 2025."""
from lad import *
from pr2 import _mat
from s_hatton import dark, lamp
from s_bangla import scroll_screen

TX = os.path.join(R, "assets/tex3/")


def bb_ladder(N):
    out = lad(N, "truck", ["keyb", "truck", "coin"], ("coin", 8), dur=34)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=42, at=(X["truck"] - 0.90, -0.92), z=HT["truck"], look=lambda f: ((X["coin"], 0, 2.0 + 6.4 * ease((f - 8) / 34)), 0.95))
    P.blink([18, 58])
    c = out["coin"][2]
    r0 = c.rotation_euler.z
    anim(c, "rotation_euler", lambda f: (c.rotation_euler.x, 0, r0 + math.radians(360) * ease((f - 34) / 34, "s")))
    track("top", out["coin"][1], (0, 0, 2.1))
    cam([(1, (X["truck"] + 0.4, -12.6, 5.2), (X["truck"] + 1.6, 0, 4.6)), (N, (X["truck"] + 2.6, -13.6, 6.8), (X["truck"] + 3.2, 0, 6.3))], 31, "s")


def bb_miss(N):
    ladder(N, sun=(50, 0, -46))
    # coin-operated launch pad
    dk, wh = M("Dark", (0.06, 0.06, 0.07), 0.6), M("PadW", (0.80, 0.81, 0.82), 0.5)
    yl = M("PadY", (0.95, 0.72, 0.08), 0.5)
    cyl(1.55, 0.34, (0, 0, 0.17), wh, n=64, bevel=0.03)
    for k in range(16):
        a = 2 * math.pi * k / 16
        box((0.30, 0.02, 0.16), (1.555 * math.cos(a), 1.555 * math.sin(a), 0.19), yl if k % 2 else dk, 0, (0, 0, math.degrees(a) + 90))
    cyl(0.62, 0.05, (0, 0, 0.36), dk, n=48)
    for k in range(4):
        a = math.pi / 4 + math.pi / 2 * k
        box((0.12, 0.12, 0.46), (0.62 * math.cos(a), 0.62 * math.sin(a), 0.56), dk, 0.01, (0, 0, 45))
    lf = 38                                                              # lift-off
    zz = lambda f: 1.15 + (0.018 * (f - lf) ** 1.95 if f > lf else 0.0) + (0.008 * math.sin(f * 2.4) if lf - 8 < f < lf else 0)  # noqa: E731
    ms = missile((0, 0, 1.15), 0.82)
    anim(ms, "location", lambda f: (0, 0, zz(f)))
    # slot machine box
    b = root((-2.45, -0.75, 0), 16)
    box((0.95, 0.7, 1.35), (0, 0, 0.675), M("BoxR", (0.72, 0.07, 0.07), 0.35, coat=0.5), 0.05, parent=b)
    card(0.72, 0.226, img_mat("InsC", TX + "insert_coin.png", 0.4, 0.2, 1.2), (0, -0.356, 1.12), (90, 0, 0), b)
    box((0.46, 0.03, 0.10), (0, -0.355, 0.82), G(), 0.01, parent=b)
    box((0.34, 0.035, 0.035), (0, -0.362, 0.82), M("Blk", (0.0, 0.0, 0.0), 1.0, 0.0), 0, parent=b)
    bt = cyl(0.12, 0.05, (0, -0.37, 0.48), EM("BtnG", (0.15, 1.0, 0.35), 3.0), (90, 0, 0), b, 32, bevel=0.012)
    tube([(0.45, 0.1, 0.1), (0.9, 0.2, 0.05), (1.2, 0.3, 0.05)], 0.05, dk, b, 10)
    c = coin((0, 0, 0), 0.42, 0.075, (90, 0, 0), "eth")
    c.parent = b

    def cl(f):
        t = ease((f - 2) / 22, "s")
        u = max(0.0, (f - 25) / 7)
        return (0.0 + (1 - t) * -0.5, -1.35 + 0.30 * t + 0.95 * min(1, u) if f < 60 else 5, 0.82 + (1 - t) * 1.9)
    c.rotation_mode = "XYZ"
    anim(c, "location", cl)
    anim(c, "rotation_euler", lambda f: (math.radians(90) - math.radians(90) * ease((f - 12) / 11, "s"), 0, math.radians(540) * (1 - ease((f - 1) / 21, "s"))))
    anim(c, "scale", lambda f: (1 if f < 26 else max(1e-3, 1 - 0.55 * ease((f - 26) / 6)),) * 2 + (1 if f < 26 else 0.5,))
    show(c, 1, 33)
    # flame and smoke
    fl = EM("FlameA", (1.0, 0.62, 0.20), 22)
    f2 = EM("FlameB", (1.0, 0.92, 0.70), 40)
    e = empty((0, 0, -0.42), "Fl", ms)
    lathe([(0.24, 0.0), (0.30, -0.5), (0.20, -1.3), (0.02, -2.3)], (0, 0, 0), fl, (0, 0, 0), e, 28)
    lathe([(0.15, 0.0), (0.18, -0.35), (0.10, -0.9), (0.01, -1.5)], (0, 0, 0.01), f2, (0, 0, 0), e, 28)
    anim(e, "scale", lambda f: (0.95 + 0.08 * math.sin(f * 2.7), 0.95 + 0.08 * math.sin(f * 2.7), (0.55 + 0.45 * ease((f - lf) / 10)) * (1 + 0.12 * math.sin(f * 3.9))))
    show(e, lf - 7)
    for o in e.children:
        show(o, lf - 7)
    L_ = light("POINT", (0, -0.9, 1.0), 0, 0.4, (1.0, 0.66, 0.30))
    anim(L_.data, "energy", lambda f: 1400 * ease((f - lf + 7) / 4) * (0.85 + 0.15 * math.sin(f * 2.2)))
    anim(L_, "location", lambda f: (0, -0.9, max(0.8, zz(f) - 0.9)))
    bpy.context.scene.cycles.transparent_max_bounces = 96
    burst((0, 0, 0.35), lf - 6, 30, 6.8, 1.35, 42, (0.96, 0.96, 0.97), 3, 0.22)
    burst((0, 0, 0.35), lf + 1, 24, 8.6, 1.6, 44, (0.94, 0.94, 0.95), 8, 0.30)
    plume((0, 0, 0), (0, 0, -0.6), 1.0, 0.85, 34, lf + 2, None, (0.96, 0.96, 0.97), 2.6, 4, 0.25, 0.75, lambda q: (0, 0, zz(q) - 1.4))
    track("tip", ms, (0, 0, 5.8))
    cam([(1, (-2.9, -7.6, 1.85), (-1.45, 0, 1.75)), (26, (-2.0, -9.4, 2.0), (-0.9, 0, 2.6)), (lf + 4, (-1.0, -12.2, 2.0), (-0.2, 0, 3.6)), (N, (-0.6, -13.6, 2.2), (0, 0, 7.6))], 31, "s")


def bb_job(N):
    dark(N, 0.34, (0.80, 0.92, 1.0), 0.45, 0.35, 1.08)
    wl = _mat("JobW", lambda: noise_mat("JobW", (0.46, 0.53, 0.50), (0.52, 0.59, 0.55), 0.7, 0.9, 0.1, 0.08, 30))
    box((34, 0.2, 3.4), (8, 5.2, 1.7), wl, 0)
    box((34, 0.03, 1.1), (8, 5.09, 0.55), M("JobW2", (0.24, 0.34, 0.33), 0.6), 0)
    box((34, 14, 0.1), (8, 0, -0.05), checker("JobF", (0.52, 0.53, 0.50), (0.46, 0.47, 0.44), 0.6, 0.22, 0), 0)
    box((34, 14, 0.1), (8, 0, 3.35), M("JobC", (0.75, 0.77, 0.76), 0.9), 0)
    card(4.4, 0.66, img_mat("SgnD", TX + "sign_dept.png", 0.4, 0.3), (1.35, 5.085, 2.38), (90, 0, 0))
    ee = frame(0.60, 0.76, (4.75, 5.06, 2.02), 0, TX + "eom.png", None, False, 0.05)
    cyl(0.20, 0.04, (-2.0, 5.08, 2.5), M("Dark", (0.06, 0.06, 0.07), 0.6), (90, 0, 0), bevel=0.008, n=48)
    cyl(0.178, 0.042, (-2.0, 5.075, 2.5), M("White", (0.95, 0.95, 0.95), 0.5), (90, 0, 0), n=48)
    for a, l_, w_ in ((-100, 0.10, 0.016), (40, 0.145, 0.011)):
        box((w_, 0.004, l_), (-2.0 + 0.5 * l_ * math.sin(math.radians(a)), 5.045, 2.5 + 0.5 * l_ * math.cos(math.radians(a))), M("Dark", (0.06, 0.06, 0.07), 0.6), 0, (0, a, 0))
    for x in (-2.4, 1.2, 4.8, 8.4):
        for y in (0.2, 3.0):
            lamp((x, y, 3.24), 1.5, 62, (0.86, 1.0, 0.95), 5.5)
    dk = _mat("DeskG", lambda: noise_mat("DeskG", (0.40, 0.42, 0.43), (0.48, 0.50, 0.51), 2, 0.45, 0.3, 0.05, 40))
    ty = lambda f, p: 0.014 * max(0, math.sin(f * 1.9 + p)) + 0.008 * math.sin(f * 0.7 + p)  # noqa: E731
    k = 0
    skins = ("light", "tan", "light", "tan", "light", "tan", "light", "tan", "light")
    for r_, y in enumerate((-0.6, 1.4, 3.4)):
        for c_, x in enumerate((-1.9, 0.75, 3.4)):
            desk((x + 0.78, y, 0), -90, 1.5, 0.78, 0.74, dk)
            mo = monitor((x + 0.98, y, 0.74), -90, 1.08, None, em=1.7)
            if (r_ + c_) % 3 == 2:
                c = bpy.data.objects[mo["screen"]]
                c.data.materials.clear()
                c.data.materials.append(img_mat("ScrXf", TX + "scr_xfer.png", 0.3, 0.2, 1.7))
            else:
                scroll_screen(mo, TX + "scr_code.png", 3 + (k % 3), k + 1)
            keyboard((x + 0.56, y, 0.745), -90, 1.0)
            chair((x, y, 0), 90, None, (0.07, 0.07, 0.08))
            hood = k % 3 != 1
            P = Person(f"W{k}", "hoodie" if hood else "guard", fingers=0.45, skin=skins[k], hair="black", glasses=k % 4 == 1,
                       **({"top": ("long", ((0.10, 0.11, 0.13), (0.14, 0.17, 0.25), (0.20, 0.10, 0.10), (0.12, 0.18, 0.14))[k % 4])} if hood else {}))
            P.mocap("114_05", 1, N + 2, start=1.0 + 1.7 * k, face=90, at=(x, y), inplace=True, look=lambda f, x=x, y=y, k=k: ((x + 1.0, y + 0.10 * math.sin(f / 13 + k), 1.05), 0.9),
                    ik={"R": lambda f, x=x, y=y, k=k: ((x + 0.40, y - 0.17 + 0.02 * math.sin(f / 7 + k), 0.80 + ty(f, k)), 1, (1, 0.12, -0.1), (0, 0, -1)),
                        "L": lambda f, x=x, y=y, k=k: ((x + 0.40, y + 0.17 + 0.02 * math.sin(f / 9 + k), 0.80 + ty(f, k + 2)), 1, (1, -0.12, -0.1), (0, 0, -1))})
            P.blink([9 + 7 * k, 60 + 5 * k])
            if k % 2:
                cyl(0.038, 0.095, (x + 0.62, y + 0.45, 0.79), M(f"Mug{k%4}", ((0.75, 0.10, 0.08), (0.92, 0.92, 0.90))[(k // 2) % 2], 0.4), bevel=0.008, n=24)
            light("AREA", (x + 0.86, y, 1.12), 5, 0.6, (0.50, 1.0, 0.72), (x, y, 1.1), size_y=0.35)
            k += 1
    track("sign", (1.35, 5.08, 2.38))
    track("eom", (4.75, 5.0, 2.45))
    cam([(1, (-4.9, -3.9, 2.25), (0.2, 1.4, 1.05)), (N, (-3.1, -3.7, 1.75), (1.2, 2.0, 1.32))], 29, "s")


SCENES = {"bb_ladder": bb_ladder, "bb_miss": bb_miss, "bb_job": bb_job}
