"""Bangladesh Bank, February 2016."""
from lad import *
from pr2 import _mat
from s_hatton import dark, lamp

TX = os.path.join(R, "assets/tex3/")


def scroll_screen(mon, img, every=4, seed=0, em=1.7):
    """make a monitor show a tall log that jumps up line by line"""
    m, nt, b = new_mat(f"Log{seed}", 0.3, 0.2)
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(img, check_existing=True)
    tc, mp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping")
    nt.links.new(tc.outputs["UV"], mp.inputs[0])
    nt.links.new(mp.outputs[0], im.inputs[0])
    mp.inputs["Scale"].default_value = (1, 0.25, 1)
    nt.links.new(im.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = em
    b.inputs["Base Color"].default_value = (0.01, 0.01, 0.01, 1)
    L_ = 30 / 2880
    for f in range(1, S["N"] + 3, every):
        mp.inputs["Location"].default_value = (0, 0.75 - L_ * ((f // every) + 7 * seed) % 0.75, 0)
        mp.inputs["Location"].keyframe_insert("default_value", frame=f)
    ad = nt.animation_data.action
    for fc in kit_fcurves(ad):
        for k in fc.keyframe_points:
            k.interpolation = "CONSTANT"
    c = bpy.data.objects[mon["screen"]]
    c.data.materials.clear()
    c.data.materials.append(m)


def kit_fcurves(ac):
    if hasattr(ac, "fcurves") and len(getattr(ac, "fcurves", [])):
        return list(ac.fcurves)
    out = []
    for la in ac.layers:
        for st in la.strips:
            for cb in st.channelbags:
                out += list(cb.fcurves)
    return out


def bd_sofar(N):
    lad(N, "frame", ["boxes", "cash", "dia", "frame"])
    y = -4.6
    d = drill_rig((0, 0, 0), 0)
    e = empty((9.6, y, 0), "DrE")
    d.parent = e
    d.rotation_euler.z = math.radians(-62)
    e.scale = (1.55,) * 3
    pop(e, 58, 10)
    m = empty((15.0, y - 0.1, 0), "ShE")
    mound((0, 0, 0), 1.0, 0.85, 0.55, "dirt", m, 4, 14)
    shovel((0.05, -0.10, 0.10), (12, 10, 24), 1.45, m)
    pop(m, 86, 10)
    h = empty((19.7, y, 0), "HaE")
    box((1.35, 1.35, 0.85), (0, 0, 0), flat_mat("GrH", GREEN, 0.5, 0.25), 0.0, origin="b", parent=h)
    police_hat((0, 0, 0.87), -18, 5.0, h)
    pop(h, 99, 10)
    for x, f in ((9.6, 58), (15.0, 86), (19.7, 99)):
        burst((x, y, 0.1), f + 1, 12, 2.4, 0.42, 22, (0.96, 0.96, 0.97), int(x), 0.2)
    track("drill", (9.6, y, 2.5))
    track("shovel", (15.0, y, 2.6))
    track("hat", (19.7, y, 2.25))
    cam([(1, (11.0, -16.5, 3.8), (13.2, 0, 2.0)), (52, (12.2, -15.0, 3.2), (13.6, 0, 1.75)), (N, (16.6, -15.6, 3.1), (16.5, 0, 1.7))], 34, "s")


def bd_key(N):
    out = lad(N, "frame", ["frame", "keyb"], None)
    x = X["keyb"] + 0.2
    kb = out["keyb"][1]
    kb.location.x = x
    pop(kb, 32, 10)
    burst((x, -0.2, 0.1), 33, 16, 2.8, 0.45, 22, (0.96, 0.96, 0.97), 3, 0.2)
    P = Person("Man", "tshirt", fingers=0.25)
    P.mocap("77_02", 1, N + 2, start=7.0, face=34, at=(x - 2.35, -0.9), look=lambda f: ((x - 1.2, -6, 1.7) if f < 30 else (x, -0.1, 0.6), 0.95))
    P.blink([12, 47])
    dim([(1, 1.0), (28, 1.0), (42, 0.16)], (x, 0, 0.3), 7.5, 2600, 30, (0.4, -1.6))
    track("kb", (x, 0, 1.3))
    cam([(1, (x - 0.6, -8.2, 2.2), (x - 1.0, 0, 1.25)), (N, (x - 0.1, -6.3, 2.1), (x - 0.35, 0, 0.95))], 34, "s")


def bd_hack(N):
    dark(N, 0.10, (0.45, 0.70, 0.75), 0.55, 0.55, 1.2)
    box((14, 11, 0.1), (0, 1.0, -0.05), M("CarpD", (0.05, 0.055, 0.065), 0.9), 0)
    box((14, 0.2, 4), (0, 4.6, 2), _mat("WallH", lambda: noise_mat("WallH", (0.09, 0.10, 0.12), (0.13, 0.14, 0.17), 1, 0.9, 0.1, 0.2, 20)), 0)
    dk = _mat("DeskD", lambda: noise_mat("DeskD", (0.07, 0.07, 0.08), (0.10, 0.10, 0.11), 2, 0.45, 0.3, 0.05, 40))
    # racks with blinking lights
    rnd = random.Random(4)
    for x in (-4.3, -3.4, 3.5, 4.4):
        box((0.82, 0.8, 2.3), (x, 4.0, 1.15), M("Rack", (0.03, 0.032, 0.036), 0.4, 0.4), 0.02)
        for q in range(12):
            box((0.70, 0.02, 0.10), (x, 3.59, 0.25 + 0.165 * q), M("RackF", (0.07, 0.075, 0.085), 0.5), 0.006)
            for w in range(rnd.randint(2, 6)):
                c = rnd.choice(((0.2, 1.0, 0.45), (0.2, 1.0, 0.45), (0.25, 0.6, 1.0), (1.0, 0.25, 0.15)))
                o = box((0.022, 0.01, 0.016), (x - 0.30 + 0.075 * w, 3.575, 0.25 + 0.165 * q), EM(f"Led{c}", c, 14), 0)
                if rnd.random() < 0.4:
                    p0 = rnd.randint(4, 9)
                    anim(o, "scale", lambda f, p0=p0: (1, 1, 1 if (f // p0) % 2 else 0.05), step=1)
    # main desk
    desk((0, 0, 0), 0, 2.5, 0.85, 0.74, dk)
    for k, (x, y, rz, img) in enumerate(((-0.72, 0.10, 20, None), (0.0, 0.20, 0, TX + "scr_xfer.png"), (0.72, 0.10, -20, TX + "scr_map.png"))):
        mo = monitor((x, y, 0.74), rz, 1.12, img, em=1.7)
        if img is None:
            scroll_screen(mo, TX + "scr_code.png", 4, 0)
    keyboard((0.0, -0.22, 0.745), 0, 1.0, glow=(0.2, 1.0, 0.5))
    light("AREA", (0, -0.02, 1.15), 34, 1.6, (0.45, 1.0, 0.72), (0, -1.2, 1.1), size_y=0.5)
    chair((0, -0.78, 0), 180, None, (0.05, 0.05, 0.055))
    P = Person("Hk", "hoodie", fingers=0.45)
    ty = lambda f, p: 0.014 * max(0, math.sin(f * 1.9 + p)) + 0.008 * math.sin(f * 0.7 + p)  # noqa: E731
    P.mocap("114_05", 1, N + 2, start=3.0, face=180, at=(0, -0.80), inplace=True, look=lambda f: ((-0.6 if (f // 40) % 2 else 0.35, 0.2, 1.05), 0.9),
            ik={"R": lambda f: ((0.17 + 0.03 * math.sin(f / 7), -0.40, 0.80 + ty(f, 0)), 1, (-0.12, 1, -0.10), (0, 0.1, -1)), "L": lambda f: ((-0.17 + 0.03 * math.sin(f / 9 + 1), -0.40, 0.80 + ty(f, 2)), 1, (0.12, 1, -0.10), (0, 0.1, -1))})
    # accomplice across the room, lit by his own screen
    desk((-2.3, 2.2, 0), 0, 1.7, 0.8, 0.74, dk)
    monitor((-2.3, 1.95, 0.74), 180, 1.0, None, (0.10, 0.55, 0.30), 1.6)
    keyboard((-2.3, 2.42, 0.745), 180, 1.0)
    chair((-2.3, 3.0, 0), 0, None, (0.05, 0.05, 0.055))
    Q = Person("Hk2", "hoodie", fingers=0.45, skin="tan", top=("long", (0.10, 0.12, 0.20)))
    Q.mocap("114_05", 1, N + 2, start=9.0, face=0, at=(-2.3, 3.0), inplace=True, look=lambda f: ((-2.3, 1.9, 1.05), 0.9),
            ik={"R": lambda f: ((-2.47, 2.60, 0.80 + ty(f, 4)), 1, (0.1, -1, -0.1), (0, 0, -1)), "L": lambda f: ((-2.13, 2.60, 0.80 + ty(f, 5)), 1, (-0.1, -1, -0.1), (0, 0, -1))})
    light("AREA", (-2.3, 2.05, 1.15), 26, 0.8, (0.45, 1.0, 0.70), (-2.3, 3.0, 1.1))
    # mugs, cables, cans
    cyl(0.038, 0.095, (0.95, -0.22, 0.79), M("Mug", (0.75, 0.10, 0.08), 0.4), bevel=0.008, n=24)
    for k in range(4):
        cyl(0.031, 0.115, (-1.02 + 0.075 * (k % 2), -0.20 + 0.075 * (k // 2), 0.80), M(f"Can{k%2}", ((0.10, 0.45, 0.80), (0.80, 0.82, 0.85))[k % 2], 0.3, 0.6, 0.6), bevel=0.006, n=20)
    light("AREA", (-3.6, -2.2, 2.6), 60, 1.2, (0.40, 0.55, 1.0), (0, -0.8, 1.1))
    light("AREA", (3.0, -1.6, 2.4), 38, 1.0, (1.0, 0.45, 0.30), (0, -0.8, 1.1))
    track("scr", (0, 0.2, 1.4))
    cam([(1, (1.75, -3.0, 1.62), (0.1, 0.2, 1.08)), (N, (0.55, -2.35, 1.46), (0.02, 0.2, 1.10))], 32, "s")


def bd_951(N):
    LAB["keyb"] = "$951m"
    out = lad(N, "frame", ["dia", "frame", "keyb"], ("keyb", 10), dur=56, heights={"keyb": 6.4})
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=40, at=(X["frame"] - 0.86, -0.86), z=HT["frame"], look=lambda f: ((X["keyb"], 0, 2.0 + 6.0 * ease((f - 10) / 56, "io")), 0.95))
    P.blink([20, 70])
    track("top", out["keyb"][1], (0, 0, 2.2))
    cam([(1, (X["frame"] + 1.6, -12.5, 4.0), (X["frame"] + 2.2, 0, 3.4)), (N, (X["frame"] + 2.6, -13.5, 5.6), (X["frame"] + 3.0, 0, 5.0))], 31, "s")


def bd_print(N):
    dark(N, 0.55, (0.95, 0.97, 1.0), 0.42, 0.2, 1.02)
    wl = _mat("OffW", lambda: noise_mat("OffW", (0.78, 0.76, 0.70), (0.84, 0.82, 0.76), 0.6, 0.9, 0.1, 0.06, 30))
    box((9, 0.2, 3.2), (0, 1.3, 1.6), wl, 0)
    box((9, 8, 0.1), (0, -2.6, -0.05), checker("OffF", (0.62, 0.60, 0.55), (0.56, 0.54, 0.50), 0.6, 0.35, 0), 0)
    box((9, 0.05, 0.12), (0, 1.19, 0.06), M("Skirt", (0.45, 0.40, 0.34), 0.6), 0.01)
    # window with blinds
    box((1.9, 0.06, 1.5), (-1.95, 1.22, 1.75), EM("WinDay", (0.62, 0.80, 1.0), 1.5), 0)
    for q in range(17):
        box((1.86, 0.07, 0.008), (-1.95, 1.15, 1.06 + 0.086 * q), M("Blind", (0.93, 0.93, 0.92), 0.5), 0.002, (28, 0, 0))
    for (a, b, px, pz) in ((2.02, 0.07, 0, 2.53), (2.02, 0.07, 0, 0.97), (0.07, 1.6, -0.98, 1.75), (0.07, 1.6, 0.98, 1.75)):
        box((a, 0.10, b), (-1.95 + px, 1.16, pz), M("White", (0.95, 0.95, 0.95), 0.5), 0.01)
    light("AREA", (-1.95, 0.9, 1.8), 120, 1.6, (0.80, 0.90, 1.0), (0.2, -1.2, 0.9))
    lamp((0.4, -0.9, 3.0), 1.2, 95, (1.0, 0.97, 0.90), 5)
    # clock, calendar
    cyl(0.17, 0.03, (0.05, 1.17, 2.35), M("Dark", (0.06, 0.06, 0.07), 0.6), (90, 0, 0), bevel=0.008, n=48)
    cyl(0.150, 0.032, (0.05, 1.165, 2.35), M("White", (0.95, 0.95, 0.95), 0.5), (90, 0, 0), n=48)
    for a, l_, w_ in ((-52, 0.085, 0.014), (150, 0.12, 0.010)):
        o = box((w_, 0.004, l_), (0.05 + 0.5 * l_ * math.sin(math.radians(a)), 1.145, 2.35 + 0.5 * l_ * math.cos(math.radians(a))), M("Dark", (0.06, 0.06, 0.07), 0.6), 0, (0, a, 0))
    # cabinet and the printer
    cb = M("Cab", (0.40, 0.44, 0.48), 0.45, 0.4)
    box((1.5, 0.62, 0.72), (0.75, 0.78, 0.36), cb, 0.015)
    for q in range(2):
        for z in (0.20, 0.53):
            box((0.70, 0.02, 0.29), (0.39 + 0.73 * q, 0.465, z), M("CabF", (0.46, 0.50, 0.55), 0.4, 0.4), 0.01)
            box((0.16, 0.03, 0.02), (0.39 + 0.73 * q, 0.445, z + 0.08), ST(0.3), 0.005)
    pr = printer((0.62, 0.72, 0.72), -14, 1.45)
    sh = lambda f: 0.6 * math.sin(f * 2.1) * (1 if (f // 9) % 3 else 0)  # noqa: E731
    anim(pr, "rotation_euler", lambda f: (0, math.radians(sh(f) * 0.5), math.radians(-14 + sh(f))))
    er = card(0.24, 0.09, img_mat("ErrS", TX + "scr_err.png", 0.4, 0.2, 2.6), (0.535, 0.395, 1.055), (62, 0, -14))
    anim(er, "scale", lambda f: ((1, 1, 1) if (f // 7) % 2 else (1e-3,) * 3))
    L_ = light("POINT", (0.45, 0.10, 1.2), 0, 0.05, (1.0, 0.12, 0.08))
    anim(L_.data, "energy", lambda f: 9 if (f // 7) % 2 else 0.5)
    # jammed sheet
    pts = [(-0.10, 0), (0.10, 0)]
    V, F = [], []
    for i in range(15):
        t = i / 14
        for j in range(9):
            x = -0.15 + 0.30 * j / 8
            V.append((x, -0.26 * t - 0.02 * math.sin(6 * t + j), 0.02 * math.sin(9 * t + j * 0.8) + 0.10 * t - 0.16 * t * t))
    for i in range(14):
        for j in range(8):
            a = i * 9 + j
            F.append((a, a + 1, a + 10, a + 9))
    mesh("Jam", V, F, M("Paper", (0.93, 0.93, 0.91), 0.8), (0, -0.24, 0.16), True, pr)
    rnd = random.Random(3)
    for q in range(7):
        sphere(0.055 + 0.02 * rnd.random(), (rnd.uniform(-1.1, 0.35), rnd.uniform(-0.6, 0.2), 0.05), M("Paper", (0.93, 0.93, 0.91), 0.8), None, 7, 1, 0.9, 0.85, "Ball", (rnd.uniform(0, 90), rnd.uniform(0, 90), 0))
    # water cooler
    cyl(0.16, 0.95, (2.25, 0.85, 0.475), M("Cool", (0.90, 0.91, 0.92), 0.4), bevel=0.03, n=32)
    lathe([(0.10, 0.95), (0.15, 1.02), (0.155, 1.33), (0.12, 1.38), (0.01, 1.39)], (2.25, 0.85, 0), M("Bottle", (0.45, 0.68, 0.92), 0.08, 0.7, coat=0.6), n=32)
    # puzzled clerk
    P = Person("Clerk", "cardigan", fingers=0.35, glasses=True, hair="black", skin="tan", hair_style="short")
    tap = lambda f: 0.045 * max(0.0, math.sin((f - 14) * 0.62)) * (14 <= f <= 50)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=2.0, face=118, at=(-0.30, 0.02), inplace=True,
            look=lambda f: ((0.6, 0.6, 1.0) if f < 60 else (0.4, -3.0, 1.55), 0.92),
            ik={"R": lambda f: ((0.31, 0.30, 1.21 + tap(f)), ease((f - 2) / 8, "s") * (1 - ease((f - 56) / 10, "s")), (0.9, 0.35, -0.15), (0, 0, -1)),
                "L": lambda f: ((-0.30 + 0.02, 0.02 - 0.10, 1.72), ease((f - 58) / 12, "s"), (0.1, 0.3, 0.9), (0, 0.9, -0.3), (0.9, -0.6, 0.2))})
    P.blink([10, 34, 66])
    track("printer", (0.62, 0.55, 1.35))
    track("jam", (0.62, 0.2, 0.9))
    cam([(1, (0.55, -3.7, 1.55), (0.22, 0.4, 1.18)), (N, (0.42, -2.9, 1.48), (0.16, 0.4, 1.20))], 32, "s")


def bd_casino(N):
    dark(N, 0.14, (1.0, 0.82, 0.60), 0.5, 0.7, 1.12)
    box((3.6, 2.2, 0.08), (0.35, 0, -0.04), _mat("Felt0", lambda: noise_mat("Felt0", (0.055, 0.36, 0.21), (0.06, 0.40, 0.235), 20, 0.95, 0.05, 0.1, 200)), 0.02)
    card(2.02, 0.926, img_mat("FeltL", TX + "felt.jpg", 0.95, 0.05), (0.98, -0.12, 0.0015), (0, 0, 0))
    wd = wood("RouW", (0.26, 0.11, 0.05), (0.42, 0.20, 0.09), 0.18, 0.9)
    for y in (-1.16, 1.16):
        cyl(0.10, 3.9, (0.35, y, 0.0), wd, (0, 90, 0), n=32)
    for x in (-1.52, 2.22):
        cyl(0.10, 2.4, (x, 0, 0.0), wd, (90, 0, 0), n=32)
    ro = roulette((-0.72, 0.10, 0), 1.35)
    w = bpy.data.objects[ro["wheel"]]
    anim(w, "rotation_euler", lambda f: (0, 0, -0.105 * f + 0.00028 * f * f))
    ba = sphere(0.017, (0, 0, 0), M("BallW", (0.96, 0.95, 0.93), 0.15, 0.7, coat=1.0), ro, 24)
    rb = lambda f: 0.405 - 0.075 * ease((f - 40) / 50, "s")  # noqa: E731
    anim(ba, "location", lambda f: (rb(f) * math.cos(0.17 * f - 0.0004 * f * f), rb(f) * math.sin(0.17 * f - 0.0004 * f * f), 0.142 - 0.055 * ease((f - 40) / 50, "s")))
    rnd = random.Random(6)
    cols = ((0.72, 0.04, 0.06), (0.05, 0.16, 0.55), (0.03, 0.03, 0.035), (0.05, 0.42, 0.18), (0.88, 0.62, 0.10))
    for k in range(17):
        x, y = rnd.uniform(0.15, 1.95), rnd.uniform(-0.55, 0.40)
        c = chips((x, y, 0.004), rnd.randint(4, 16), cols[k % 5], None, k, 1.35)
    # bundles rain on the layout
    for k in range(30):
        x, y, rz = rnd.uniform(0.05, 1.95), rnd.uniform(-0.80, 0.62), rnd.uniform(0, 180)
        f0, z1 = 12 + 2.0 * k, 0.004 + 0.020 * (k // 8)
        b = bundle((x, y, 0), rz, 1.45)
        T = 13

        def loc(f, x=x, y=y, f0=f0, z1=z1):
            t = max(0.0, 1 - (f - f0) / T)
            return (x, y, z1 + 1.7 * t * (2 - t) if f < f0 + T else z1)
        anim(b, "location", loc)
        sp = rnd.uniform(-1.6, 1.6)
        anim(b, "rotation_euler", lambda f, rz=rz, f0=f0, sp=sp: (sp * max(0.0, 1 - (f - f0) / T), 0.6 * sp * max(0.0, 1 - (f - f0) / T), math.radians(rz)))
        show(b, int(f0))
    for k in range(6):
        cash_block((0.34, 0.30, 0.16 + 0.04 * (k % 3)), (0.2 + 0.36 * k, 0.86, 0.0), rnd.uniform(-6, 6))
    # hanging lamps and far bokeh
    for x in (-0.6, 1.0):
        lathe([(0.03, 0.17), (0.26, -0.02), (0.255, -0.02), (0.025, 0.16)], (x, 0.25, 1.92), M("LampR", (0.42, 0.04, 0.04), 0.3, coat=0.6), n=40, cap=False)
        sphere(0.06, (x, 0.25, 1.92), EM("BulbW", (1.0, 0.85, 0.60), 24), None, 16)
        light("SPOT", (x, 0.25, 1.86), 190, 0.06, (1.0, 0.86, 0.62), (x, 0.0, 0), 112, 0.6)
    pal = ((1.0, 0.72, 0.30), (1.0, 0.30, 0.25), (0.35, 0.60, 1.0), (0.95, 0.35, 0.85), (1.0, 0.85, 0.55))
    for k in range(70):
        c = pal[k % 5]
        sphere(rnd.uniform(0.04, 0.10), (rnd.uniform(-9, 11), rnd.uniform(6, 13), rnd.uniform(-0.6, 4.6)), EM(f"Bok{k%5}", c, 9), None, 12)
    light("AREA", (2.8, -2.6, 1.8), 40, 1.4, (0.75, 0.55, 1.0), (0, 0, 0))
    track("wheel", (-0.72, 0.1, 0.3))
    cam([(1, (1.2, -2.35, 1.10), (0.15, 0.10, 0.10)), (N, (-0.35, -2.05, 0.80), (0.02, 0.10, 0.10))], 31, "s", dof=2.4)


def bd_drop(N):
    out = lad(N, "frame", ["dia", "frame"])
    x = X["keyb"]
    f0, h0, h1 = 14, 6.4, HT["keyb"]
    H = lambda f: h0 + (h1 - h0) * ease((f - f0) / 32, "io")  # noqa: E731
    b, t = column(x, h1, 0, CW, CW, None, f0, h0=h0, dur=32)
    item("keyb", t)
    ink = flat_mat("Ink", (0.03, 0.03, 0.035), 0.6)
    for s, a, z in (("$951m", 1, 30), ("$81m", 30, None)):
        o = text(s, (x, -CW / 2 - 0.012, 0), 0.60 if a == 1 else 0.72, ink, ext=0.006)
        anim(o, "location", lambda f, a=a: (x, -CW / 2 - 0.012, H(f) - (0.60 if a == 1 else 0.72) * 1.15))
        show(o, a, z)
    burst((x, 0, 0.1), f0 + 30, 22, 4.2, 0.6, 26, (0.95, 0.95, 0.96), 5, 0.15)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=9.0, face=40, at=(X["frame"] - 0.86, -0.86), z=HT["frame"], look=lambda f: ((x, 0, H(f) + 1.0), 0.95))
    P.blink([9, 58])
    track("top", t, (0, 0, 2.2))
    track("lab", (x, -1.2, h1 * 0.4))
    cam([(1, (X["frame"] + 2.4, -13.2, 5.4), (X["frame"] + 3.0, 0, 4.8)), (N, (X["frame"] + 2.8, -11.2, 3.8), (X["frame"] + 3.3, 0, 3.4))], 31, "s")


SCENES = {"bd_sofar": bd_sofar, "bd_key": bd_key, "bd_hack": bd_hack, "bd_951": bd_951, "bd_print": bd_print, "bd_casino": bd_casino, "bd_drop": bd_drop}
