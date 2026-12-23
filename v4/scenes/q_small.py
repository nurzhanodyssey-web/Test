"""Clover, lightning odds, Bill Morgan."""
from lad4 import *
from lad4 import _mat
from q_hook import meadow, woods  # noqa: F401

BILL = dict(look=dict(jaw=0.7, cheeks=0.8, nose=0.6, chin=0.4), hair=(0.30, 0.22, 0.14), hair_style="receding", beard="moustache", belly=0.5, skin="light")


def bill(top=("short", (0.24, 0.36, 0.50)), **k):
    kw = dict(BILL, **k)
    return guy("Bill", "suit", kw.pop("look"), top=top, pants=kw.pop("pants", (0.20, 0.23, 0.30)), shoes=kw.pop("shoes", ((0.25, 0.16, 0.10), (0.2, 0.14, 0.1))), **kw)


def wr(side="R", dx=0.0, dy=0.0, dz=0.0):
    return side


def cl_start(N):
    """first step: our man and one clover"""
    lad4(N, "ticket", hide=("ticket",))
    f1 = fr("with")
    P = hero()
    c = clover((0, 0, 0), 0.26, (0, 0, 0))
    P.mocap("77_02", 1, N + 2, start=5.0, face=-14, at=(-1.75, -0.4),
            ik={"R": lambda f: ((-1.62, -0.92, 1.36), S2(f, 6, 24), (0.15, -0.45, 0.9), (0.9, -0.1, -0.2))},
            look=lambda f: ((-1.55, -0.98, 1.60), 0.85 * S2(f, 6, 24) * (1 - S2(f, f1 + 14, f1 + 24)) + 0.0))
    P.curl(0.55, "R")
    P.grip(c, "R", (0.035, 0.085, 0.0), (90, 0, 90))
    P.blink([16, 47])
    cam([(1, (-0.8, -4.3, 1.55), (-1.25, 0, 1.30)), (N, (-0.95, -3.5, 1.58), (-1.45, 0, 1.40))], 34, "s")


def cl_field(N):
    """hundreds of ordinary clovers, one with four leaves"""
    meadow(N)
    f1 = fr("four")
    protos = [clover((0, 0, -20), 1.0, (0, 0, 0), 3, None, fine=False) for _ in range(1)]
    g = protos[0]
    ms = [o.data for o in g.children]
    for o in list(g.children):
        for m in o.modifiers:
            if m.type == "SUBSURF":
                m.levels = m.render_levels = 0
    dg = bpy.context.evaluated_depsgraph_get()
    ms = []
    for o in g.children:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(o.matrix_local)
        ms.append(me)
    rnd = random.Random(5)
    n = 0
    while n < 2300:
        y = -2.4 + 17 * rnd.random() ** 1.5
        x = rnd.uniform(-1, 1) * (1.8 + 0.62 * (y + 3.2))
        if abs(x - 0.10) < 0.16 and -0.35 < y < 0.12:
            continue
        s = rnd.uniform(0.24, 0.36)
        e = empty((x, y, 0), "c")
        e.rotation_euler = (math.radians(rnd.uniform(-58, -22)), math.radians(rnd.uniform(-22, 22)), rnd.uniform(-0.9, 0.9))
        e.scale = (s,) * 3
        for me in ms:
            o = bpy.data.objects.new("cl", me)
            link(o)
            o.parent = e
        n += 1
    gm = _mat("ClvHero", lambda: noise_mat("ClvHero", (0.10, 0.52, 0.10), (0.30, 0.78, 0.20), 7, 0.35, 0.5, bump=0.2, coat=0.3))
    q = clover((0.10, -0.12, 0), 0.52, (-34, 0, 6), 4, None, gm)
    anim(q, "scale", lambda f: (0.36 + 0.16 * ease((f - f1) / 16, "back"),) * 3 if f >= f1 else (0.36,) * 3, 1, None)
    L_ = light("SPOT", (0.6, -1.8, 3.0), 0, 0.15, (1.0, 0.92, 0.62), (0.10, 0.0, 0.42), 20, 0.6)
    anim(L_.data, "energy", lambda f: 520 * S2(f, f1, f1 + 14))
    track("clv", q, (0, 0, 1.55))
    S["look_bloom"] = 0.25
    cam([(1, (-3.4, -4.6, 2.6), (-2.6, 1.4, 0.2)), (f1, (0.1, -2.95, 1.42), (0.08, 0.0, 0.42)), (N, (0.12, -2.15, 1.10), (0.10, -0.05, 0.50))], 32, "s", dof=(0.10, -0.12, 0.45, 4.0) if False else None)


def cl_bolt(N):
    """a storm rolls over the little step"""
    ladder(N, sun=(46, 0, -40))
    b, t = column(0, 1.0, 0, 2.6, 2.6, None, None)
    f1, f2 = fr("lightning"), fr("one", 0) if fr("one") > 60 else 112
    P = hero()
    P.mocap("77_02", 1, N + 2, start=8.0, face=18, at=(0, 0), z=1.0, look=lambda f: ((0.6, -1.4, 6.0), 0.8 * S2(f, 8, 26) * (1 - 0.6 * S2(f, f2, f2 + 14))))
    e = storm((0.4, 1.0, 5.2), 2.3, 4, 26, 0.22)
    storm((-3.4, 3.2, 5.9), 2.3, 6, 20, 0.30)
    storm((4.4, 3.0, 5.8), 2.4, 8, 20, 0.30)
    for o in bpy.data.objects:
        pass
    anim(e, "location", lambda f: (0.4 - 5.0 * (1 - S2(f, -10, 34)), 1.0, 5.2), 1, None)
    for h, x, y, sd in ((f1 + 2, -2.6, 1.6, 3), (f2 + 1, 2.5, 0.8, 9)):
        bolt((x * 0.55, 1.2, 5.0), (x, y, 0.02), h, 6, sd, 0.045, 4, 1600)
        burst((x, y, 0.08), h + 1, 10, 0.8, 0.22, 26, (0.35, 0.35, 0.38), sd, 0.8, alpha=0.6)
    rain((-7, 7, -3, 6), 7, 210, 2)
    sn = next(o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type == "SUN")
    e0 = sn.data.energy
    anim(sn.data, "energy", lambda f: e0 * (1 - 0.62 * S2(f, -4, 26)), 1, None)
    track("top", (0, 0, 1.0))
    cam([(1, (-1.4, -8.6, 2.3), (0, 0, 2.5)), (N, (0.8, -7.2, 2.1), (0, 0, 2.55))], 31, "s")
    shake(f1 + 2, 9, 0.03)


def bl_lad(N):
    """step two grows; Bill's truck drives onto it"""
    f1 = fr("bill")
    lad4(N, "ticket", hide=("car", "ticket"), grow={"car": 4, "ticket": 26})
    x0 = X4["car"]
    P = bill()
    P.mocap("77_02", 1, N + 2, start=6.0, face=12, at=(x0 + 0.05, -0.72), z=H4["car"], look=lambda f: ((x0 + 0.4, -5.0, 3.0), 0.7),
            ik={"R": lambda f: ((x0 - 0.42 + 0.09 * math.sin(f * 0.55), -0.98, H4["car"] + 1.70), S2(f, f1 + 2, f1 + 12) * (1 - S2(f, N - 16, N - 4)), (0.10 * math.sin(f * 0.55), -0.1, 1.0), (0.1, -1.0, 0.1))})
    P.curl(0.1, "R")
    showP(P, 22)
    t = semi((x0 - 0.1, 0.40, H4["car"]), 58, 0.21, (0.10, 0.30, 0.62), (0.90, 0.90, 0.88))
    anim(t, "scale", lambda f: (0.21 * (0.001 + S2(f, 14, 30)),) * 3, 1, None)
    track("bill", (x0 + 0.1, -0.72, H4["car"] + 1.98))
    cam([(1, (x0 - 5.4, -8.5, 3.0), (x0 - 2.8, 0, 1.2)), (f1, (x0 - 0.6, -7.0, 2.7), (x0 + 0.1, 0, 2.0)), (N, (x0 + 0.5, -5.8, 2.6), (x0 + 0.2, 0, 2.15))], 32, "s")


def bl_bed(N):
    """he wakes up"""
    reset(N)
    world((0.72, 0.82, 0.90), (0.92, 0.95, 0.97), 0.55)
    hospital(8, 5)
    light("AREA", (1.7, 1.6, 2.2), 120, 1.8, (0.92, 0.96, 1.0), (0, -0.5, 0.8))
    light("AREA", (-1.5, -2.8, 2.9), 60, 2.5, (1.0, 0.96, 0.90), (0, 0, 0.8))
    f1 = fr("woke")
    bed((0, 0.35, 0), 0, up=46, upto=0.34, body=0.30, blanket=(0.62, 0.74, 0.82))
    P = bill(("short", (0.66, 0.80, 0.72)), fingers=0.5)
    _sitbed(P, N, lambda f: 0.55 + 0.45 * S2(f, f1 - 4, f1 + 10), (0, 0.55, 0))
    for o in P.parts:
        if "pants" in o.name or "shoe" in o.name or "sole" in o.name:
            o.hide_render = True
    P.blink([f1 - 1, f1 + 4, f1 + 20])
    ecg((-1.25, 0.95, 0), 24)
    D1 = guy("Doc", "suit", dict(nose=0.7, jaw=-0.2, chin=0.3), top=("jacket", (0.92, 0.93, 0.94)), hair=(0.45, 0.43, 0.42), glasses="round")
    D1.mocap("18_08", 1, N + 2, start=3.0, face=-60, at=(1.12, 0.35), look=lambda f: ((0, 0.75, 1.15), 0.8))
    D2 = lady("Nurse", (0.80, 0.90, 0.95), (0.80, 0.90, 0.95), (0.35, 0.18, 0.08), "bun", hat="nurse")
    D2.mocap("18_09", 1, N + 2, start=5.0, face=62, at=(-1.05, 0.05), look=lambda f: ((0, 0.75, 1.15), 0.8))
    cam([(1, (0.9, -4.6, 1.75), (0.05, 0.4, 1.0)), (N, (0.35, -3.6, 1.55), (0.0, 0.5, 1.05))], 32, "s")


def _sitbed(P, N, up=lambda f: 1.0, at=(0, 0.55, 0), z=0.70):
    """half sitting in a bed: hips at `at`, legs straight under the blanket towards -y"""
    P.mocap("77_02", 1, N + 2, start=2.0, face=0, at=(0, 0), look=lambda f: ((0.1, -3.0, 1.4), 0.5 * up(f)))
    pb = P.ob.pose.bones
    ob = P.ob
    sc = bpy.context.scene
    hip = P.d["bones"]["root"]["head"] if "root" in P.d["bones"] else (0, 0, 0.95)
    import mathutils
    for f in range(1, N + 3):
        pass
    a = math.radians(-52)
    ob.rotation_mode = "XYZ"
    for fc in list(fcurves(ob)):
        if fc.data_path in ("location", "rotation_euler", "rotation_quaternion"):
            fc.mute = True
    ob.rotation_euler = (a, 0, 0)
    ob.location = (at[0], at[1] - 0.95 * math.sin(-a) + 0.02, at[2] + z - 0.95 * math.cos(a) + 0.12)


def bl_card(N):
    """the corner shop: a card comes out of the hand"""
    reset(N)
    world((0.80, 0.84, 0.90), (0.95, 0.95, 0.94), 0.5)
    _shop()
    P = bill()
    c = empty((0, 0, 0), "Card")
    pic(0.36, 0.232, "scratch_car.png", (0, -0.003, 0), (90, 0, 0), c, 0, 0.004)
    _silver(c, 0.36, 0.232, None)
    P.mocap("77_02", 1, N + 2, start=9.0, face=0, at=(0, 0),
            ik={"R": lambda f: ((-0.16, -0.46, 1.36 + 0.16 * S2(f, 1, 16)), 1.0, (0.62, -0.05, 0.72), (0.4, 0.8, -0.2))}, look=lambda f: ((0.02, -0.55, 1.52), 0.8))
    P.curl(0.5, "R")
    anim(c, "location", lambda f: (0.03, -0.53, 1.30 + 0.16 * S2(f, 1, 16)), 1, None)
    anim(c, "rotation_euler", lambda f: (-0.10, 0.06 - 0.16 * (1 - S2(f, 1, 18)), 0.10), 1, None)
    cam([(1, (0.25, -2.75, 1.62), (0.0, 0, 1.46)), (N, (0.18, -2.2, 1.58), (0.01, 0, 1.46))], 38, "s")


def _silver(parent, w, h, clear, mat=None):
    """three scratch patches over the picture; clear = [(f0, f1)] when each is rubbed off, stroke by stroke"""
    m = mat or _mat("Silver", lambda: noise_mat("Silver", (0.56, 0.58, 0.62), (0.74, 0.76, 0.80), 40, 0.4, 0.5, metal=0.6))
    out = []
    for k in range(3):
        cx, cy = ((270 + 430 * k) / 1400 - 0.5) * w, (0.5 - 515 / 900) * h
        pw, ph = 356 / 1400 * w, 356 / 900 * h
        n = 12
        for q in range(n):                                                  # slanted strips, each vanishes as the coin passes
            x0 = -pw / 2 + pw * q / n
            o = box((pw / n * 1.04, 0.0012 * w / 0.36, ph), (cx + x0 + pw / n / 2, -0.0052 * w / 0.36, cy), m, 0, parent=parent)
            if clear:
                a, b = clear[k]
                show(o, None, int(a + (b - a) * (q + 0.5) / n))
            out.append(o)
    return out


def bl_car(N):
    """a car with a bow"""
    ladder(N)
    c = giftcar((0, 0.4, 0), 40, 1.0)
    anim(c, "location", lambda f: (0, 0.4, 0 if f > 11 else 2.6 * (1 - (f / 11) ** 2)), 1, None)
    confetti((0, 0.2, 1.0), 11, 170, 3, 6.5, 2.6)
    burst((0, 0.4, 0.1), 11, 14, 2.6, 0.35, 22, (0.93, 0.93, 0.95), 2, 0.25, alpha=0.5)
    P = bill()
    P.mocap("49_02", 1, N + 2, start=1.0, face=10, at=(-2.5, -0.6), look=lambda f: ((0, 0.4, 1.0), 0.5),
            ik={s: (lambda f, s=s, k=k: ((-2.5 + 0.36 * k, -0.75, 2.02 + 0.06 * math.sin(f * 0.8 + k)), S2(f, 4, 14), (0.0, -0.1, 1.0), (0.3 * -k, -0.9, 0.1))) for s, k in (("R", -1), ("L", 1))})
    cam([(1, (1.0, -7.6, 1.9), (-0.7, 0, 1.0)), (N, (0.5, -6.8, 1.8), (-0.65, 0, 1.05))], 33, "s")
    shake(11, 12, 0.05)


def bl_tv(N):
    """a television crew in the corner shop"""
    reset(N)
    world((0.80, 0.84, 0.90), (0.95, 0.95, 0.94), 0.5)
    _shop()
    P = bill()
    f1, f2 = fr("asked"), fr("big")
    P.mocap("18_08", 1, N + 2, start=6.0, face=18, at=(-0.55, 0.35), look=lambda f: ((0.8, -2.4, 1.5), 0.7))
    c = empty((0, 0, 0), "Card")
    c.scale = (0.8,) * 3
    pic(0.30, 0.193, "scratch_car.png", (0, 0, 0), (90, 0, 0), c, 0, 0.004)
    P.grip(c, "L", (0.04, 0.13, 0.0), (90, 0, 90))
    R_ = guy("Rep", "suit", dict(chin=0.5, jaw=0.2, nose=-0.2), top=("jacket", (0.20, 0.23, 0.34)), hair=(0.12, 0.08, 0.05))
    R_.mocap("18_09", 1, N + 2, start=9.0, face=-64, at=(0.62, 0.10), look=lambda f: ((-0.55, 0.35, 1.62), 0.8))
    mic = empty((0, 0, 0), "Mic")
    cyl(0.013, 0.17, (0, 0, 0.0), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), parent=mic, n=16)
    sphere(0.031, (0, 0, 0.11), M("MicF", (0.75, 0.10, 0.10), 0.95), mic, 18)
    R_.grip(mic, "R", (0.03, 0.075, 0.0), (0, 0, 0))
    R_.curl(0.8, "R")
    K = guy("Cam", "tshirt", dict(cheeks=0.4), top=("short", (0.25, 0.27, 0.30)), hat="cap", hair=(0.2, 0.12, 0.08))
    K.mocap("77_02", 1, N + 2, start=3.0, face=172, at=(0.72, -2.55), look=lambda f: ((-0.3, 0.4, 1.5), 0.5),
            ik={"R": lambda f: ((0.55, -2.18, 1.52), 1.0, (0, 1, 0.1), (0.8, 0, -0.4))})
    tvcam((0.62, -1.95, 0), 164, None, 1.42)
    cam([(1, (-1.9, -5.0, 1.75), (0.1, -0.4, 1.25)), (N, (-1.1, -4.4, 1.7), (0.0, -0.3, 1.3))], 32, "s")


def _shop():
    """counter and shelves with bright boxes"""
    box((16, 12, 0.1), (0, -1, -0.05), checker("ShopF", (0.88, 0.87, 0.83), (0.42, 0.46, 0.50), 0.7), 0)
    box((16, 0.1, 3.6), (0, 2.2, 1.8), M("ShopW", (0.86, 0.80, 0.66), 0.8), 0)
    rnd = random.Random(4)
    w = wood("ShelfW", (0.40, 0.25, 0.14), (0.58, 0.40, 0.24))
    cols = [(0.85, 0.16, 0.14), (0.95, 0.72, 0.12), (0.16, 0.45, 0.80), (0.20, 0.62, 0.32), (0.92, 0.90, 0.84), (0.55, 0.25, 0.60), (0.95, 0.48, 0.12)]
    for z in (0.75, 1.25, 1.75, 2.25):
        box((14, 0.36, 0.04), (0, 1.95, z), w, 0.005)
        x = -6.8
        while x < 6.8:
            k = rnd.randint(0, 6)
            bw, bh = rnd.uniform(0.12, 0.22), rnd.uniform(0.20, 0.36)
            for _ in range(rnd.randint(2, 4)):
                box((bw * 0.94, 0.16, bh), (x + bw / 2, 1.88, z + 0.02 + bh / 2), M(f"Bx{k}", cols[k], 0.45), 0.006)
                x += bw
            x += 0.05
    box((3.4, 0.7, 0.95), (-0.9, 1.15, 0.475), M("Cnt", (0.62, 0.20, 0.16), 0.5), 0.02)
    box((3.5, 0.8, 0.05), (-0.9, 1.15, 0.975), w, 0.01)
    r = root((-1.7, 1.05, 1.0), 10, 1)
    box((0.42, 0.40, 0.18), (0, 0, 0.09), M("RegA", (0.30, 0.31, 0.34), 0.4), 0.02, parent=r)
    box((0.36, 0.04, 0.18), (0, 0.10, 0.30), M("RegB", (0.08, 0.20, 0.12), 0.3), 0.01, (-18, 0, 0), r)
    light("AREA", (0.6, -2.8, 3.1), 210, 2.4, (1.0, 0.96, 0.88), (-0.2, 0.4, 1.1))
    light("AREA", (-3.0, 0.6, 2.8), 90, 1.8, (0.80, 0.90, 1.0), (0, 1.2, 1.0))
    light("AREA", (2.6, 1.0, 3.0), 80, 1.4, (1.0, 0.90, 0.76), (0, 1.9, 1.2))


def bl_scr(N):
    """close-up: thumb and coin rub the silver off, then everything stops"""
    reset(N)
    world((0.70, 0.72, 0.76), (0.86, 0.84, 0.80), 0.45)
    box((6, 6, 0.1), (0, 0, -0.05), wood("CountW", (0.36, 0.21, 0.11), (0.54, 0.34, 0.19), 0.35, 0.4), 0)
    light("AREA", (-1.4, 0.8, 1.9), 60, 0.8, (1.0, 0.94, 0.84), (0, 0, 0))
    light("AREA", (1.5, -0.6, 1.4), 16, 0.9, (0.75, 0.86, 1.0), (0, 0, 0))
    f1, f2 = fr("scratched"), fr("went")
    w, h = 0.70, 0.45
    c = empty((0, 0, 0.004), "Card")
    c.rotation_euler = (math.radians(-90), 0, math.radians(-4))
    q = empty((0, 0, 0.004), "CardR")
    c.parent = q
    c.location = (0, 0, 0)
    pic(w, h, "scratch_250.png", (0, 0, 0), (90, 0, 0), c, 0, 0.004)
    C = [(f1 - 22, f1 - 6), (f1 - 2, f1 + 14), (f1 + 18, f2 + 2)]
    _silver(c, w, h, C)
    P = bill(("jacket", (0.24, 0.36, 0.50)))
    co = empty((0, 0, 0), "Co")
    cyl(0.030, 0.006, (0, 0, 0), G(), parent=co, n=40, bevel=0.001)
    cx = [((270 + 430 * k) / 1400 - 0.5) * w for k in range(3)]
    pw = 356 / 1400 * w

    def pos(f):
        for k, (a, b) in enumerate(C):
            if f <= b:
                t = max(0, min(1, (f - a) / (b - a)))
                x = cx[k] - pw / 2 + pw * t
                on = S2(f, a - 5, a)
                y = -0.02 + 0.075 * math.sin((f - a) * 1.35) * (0 if f < a else 1)
                px = cx[k - 1] + pw / 2 if k else 0.45
                if f < a:
                    return (px + (x - px) * on, y - 0.05 * (1 - on), 0.030 + 0.05 * (1 - on))
                return (x, y, 0.030)
        t = S2(f, C[2][1], C[2][1] + 12)
        return (cx[2] + pw / 2 + 0.10 * t, -0.02 - 0.12 * t, 0.03 + 0.03 * t)
    P.mocap("77_02", 1, N + 2, start=3.0, face=180, at=(0.10, -0.62), z=-0.98,
            ik={"R": lambda f: ((pos(f)[0] + 0.035, pos(f)[1] - 0.135, pos(f)[2] + 0.055), 1.0, (-0.2, 0.9, -0.36), (-0.35, -0.2, -0.9), (0.6, -0.3, 0.2)),
                "L": lambda f: ((-0.42, -0.26, 0.05), 1.0, (0.45, 0.85, -0.12), (0.1, 0.05, -1.0), (-0.6, -0.3, 0.2))})
    P.curl(0.55, "R")
    P.curl(0.1, "L")
    anim(co, "location", lambda f: (pos(f)[0], pos(f)[1], 0.024 + pos(f)[2] - 0.03), 1, None)
    co.rotation_euler = (math.radians(38), 0, 0)
    cam([(1, (0.0, -0.62, 1.12), (0, -0.02, 0)), (N, (0.0, -0.42, 0.86), (0, 0.0, 0))], 36, "s", drift=0.003)


def bl_250(N):
    """through the viewfinder: the biggest surprise on television"""
    reset(N)
    world((0.80, 0.84, 0.90), (0.95, 0.95, 0.94), 0.5)
    _shop()
    P = bill()
    c = empty((0, 0, 0), "Card")
    pic(0.30, 0.193, "scratch_250.png", (0, 0, 0), (90, 0, 0), c, 0, 0.004)
    f2 = fr("he")
    P.mocap("77_02", 1, N + 2, start=9.0, face=0, at=(-0.2, 0.2), look=lambda f: ((-0.15, -0.35, 1.34), 0.95 * (1 - S2(f, f2, f2 + 9))),
            ik={"R": lambda f: ((-0.40, -0.18, 1.20 + 0.006 * math.sin(f * 0.9)), 1.0, (0.6, -0.55, 0.45), (0.5, 0.6, -0.5)),
                "L": lambda f: ((0.06 + 0.02 * S2(f, f2, f2 + 9), -0.16 + 0.10 * S2(f, f2, f2 + 9), 1.22 + 0.50 * S2(f, f2, f2 + 9)), 1.0, lerp((-0.6, -0.55, 0.45), (-0.45, 0.25, 0.85), S2(f, f2, f2 + 9)), lerp((-0.5, 0.6, -0.5), (-0.3, 0.9, 0.0), S2(f, f2, f2 + 9)))})
    P.curl(0.4, "RL")
    P.blink([14, 30, f2 + 3, f2 + 8])
    anim(c, "location", lambda f: (-0.17, -0.32, 1.29 + 0.006 * math.sin(f * 0.9)), 1, None)
    c.rotation_euler = (math.radians(-28), 0, 0)
    cam([(1, (0.0, -3.1, 1.52), (-0.2, 0, 1.36)), (N, (-0.05, -2.15, 1.54), (-0.2, 0, 1.44))], 36, "s", drift=0.012)


SCENES = {k: globals()[k] for k in ("cl_start", "cl_field", "cl_bolt", "bl_lad", "bl_bed", "bl_card", "bl_car", "bl_tv", "bl_scr", "bl_250")}
