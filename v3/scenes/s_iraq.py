"""Central Bank of Iraq, March 2003."""
from lad import *
from pr2 import _mat
from s_hatton import dark, lamp

TX = os.path.join(R, "assets/tex3/")


def loaded_truck(x, yb, col, seed=0, rz=180, L_=8.0, fill=3, parent=None):
    """semi with its open back at y = yb, facing the camera, packed with money"""
    y = yb + 1.35 + L_ if rz == 180 else yb
    t = semi((x, y, 0), rz, 1.0, col, parent=parent, open_back=True, L_=L_)
    rnd = random.Random(seed)
    y1 = 1.35 + L_
    for i in range(2):
        for j in range(fill):
            yy = y1 - 0.75 - 1.25 * j
            pallet((-0.58 + 1.16 * i, yy, 1.09), 0, t)
            cash_block((1.06, 0.92, 1.02 + 0.25 * rnd.random()), (-0.58 + 1.16 * i, yy, 1.09 + 0.147), rnd.uniform(-3, 3), t)
    return t


def iq_ladder(N):
    lad(N, "keyb", ["frame", "keyb"])
    x = X["truck"] + 3.4
    t = loaded_truck(x, 0.6, (0.72, 0.12, 0.10), 2, 166, 7.0, 3)
    t.location = (x + 0.9, 8.3, 0)
    light("AREA", (x - 0.4, -3.2, 3.2), 150, 1.6, (1, 0.98, 0.94), (x, 2.2, 2.0))
    rnd = random.Random(1)
    for q in range(30):
        bundle((x + rnd.uniform(-2.2, 1.6), rnd.uniform(-2.6, -0.1), 0.0), rnd.uniform(0, 180), 1.7)
    P = Person("Man", "tshirt", fingers=0.3)
    P.mocap("77_02", 1, N + 2, start=4.0, face=24, at=(x - 2.9, -1.6), inplace=True, look=lambda f: ((x - 8, -5, 1.6) if f < 48 else ((x + 0.2, 1.0, 2.0) if f < 92 else (x - 1.5, -9, 1.9)), 0.92),
            ik={"R": lambda f: ((x - 2.9 - 0.52, -1.6 - 0.22, 1.12), ease((f - 88) / 9, "s"), (-0.8, -0.4, 0.45), (0.1, -0.35, 0.95), (-0.6, 0.5, -1)),
                "L": lambda f: ((x - 2.9 + 0.46, -1.6 - 0.38, 1.12), ease((f - 88) / 9, "s"), (0.8, -0.5, 0.45), (0, -0.35, 0.95), (0.7, 0.5, -1))})
    P.blink([30, 74])
    track("truck", (x, 0.6, 4.2))
    cam([(1, (X["keyb"] - 0.6, -11.8, 3.9), (X["keyb"] - 0.4, 0, 3.0)), (30, (X["keyb"] + 1.2, -11.8, 3.6), (X["keyb"] + 1.4, 0, 2.7)), (74, (x - 1.3, -10.4, 2.6), (x - 0.5, 0, 1.95)), (N, (x - 0.9, -9.4, 2.4), (x - 0.4, 0, 1.9))], 32, "s")


def iq_note(N):
    dark(N, 0.09, (1.0, 0.86, 0.66), 0.62, 0.3, 1.15)
    wd = wood("DeskI", (0.15, 0.065, 0.03), (0.27, 0.13, 0.06), 0.28, 0.6)
    box((2.4, 1.5, 0.08), (0, 0, -0.04), wd, 0.01)
    box((0.80, 0.56, 0.006), (0, -0.02, 0.003), M("LeathG", (0.05, 0.13, 0.09), 0.55, 0.3), 0.003)
    pp = card(0.36, 0.25, img_mat("NoteIq", TX + "note_iq.png", 0.85, 0.1), (0, 0, 0.012), (0, 0, -5))
    pp.location.z = 0.0085
    sl = lambda f: 0.42 * (1 - ease((f - 1) / 13, "out"))  # noqa: E731
    anim(pp, "location", lambda f: (0.02 - sl(f) * 0.25, 0.0 + sl(f), 0.0085))
    anim(pp, "rotation_euler", lambda f: (0, 0, math.radians(-5 + 50 * sl(f))))
    # fountain pen, ink stand, bell, telephone
    pn = root((0.27, -0.03, 0.017), 34)
    bk = M("PenB", (0.03, 0.03, 0.035), 0.2, 0.6, coat=0.8)
    cyl(0.0085, 0.115, (0, 0, 0), bk, (90, 0, 0), pn, 24, bevel=0.003)
    cyl(0.0095, 0.012, (0, -0.052, 0), G(), (90, 0, 0), pn, 24)
    lathe([(0.0065, 0), (0.005, 0.02), (0.0008, 0.045)], (0, -0.060, 0), G(), (90, 0, 0), pn, 20)
    # desk lamp with a brass foot
    g = G()
    lathe([(0.11, 0), (0.11, 0.012), (0.03, 0.03), (0.012, 0.05), (0.012, 0.42)], (-0.46, 0.30, 0), g, n=48)
    lathe([(0.03, 0.10), (0.17, -0.04), (0.166, -0.04), (0.026, 0.094)], (-0.46, 0.30, 0.42), M("LampGr", (0.03, 0.24, 0.14), 0.2, 0.6, coat=0.8), n=48, cap=False)
    sphere(0.032, (-0.46, 0.30, 0.42), EM("BulbW", (1.0, 0.85, 0.60), 24), None, 16)
    light("SPOT", (-0.40, 0.24, 0.60), 44, 0.03, (1.0, 0.82, 0.55), (0.05, 0.0, 0), 80, 0.7)
    light("AREA", (0.9, 0.9, 0.9), 9, 0.5, (0.50, 0.65, 1.0), (0, 0, 0))
    # money slides in
    rnd = random.Random(4)
    for k in range(34):
        a = rnd.uniform(0.3, math.pi - 0.3) if k % 2 else rnd.uniform(math.pi + 0.35, 2 * math.pi - 0.35)
        side = 1 if k % 2 else -1
        x1, y1 = side * rnd.uniform(0.27, 0.72), rnd.uniform(-0.34, 0.26)
        z1 = 0.0 + 0.014 * (k // 9)
        f0 = 62 + 0.42 * k
        b = bundle((x1, y1, z1), rnd.uniform(-60, 60), 1.0)
        r0 = b.rotation_euler.z
        d = lambda f, f0=f0: 1 - ease((f - f0) / 13, "out")  # noqa: E731
        anim(b, "location", lambda f, x1=x1, y1=y1, z1=z1, d=d, side=side: (x1 + side * 1.1 * d(f), y1 - 0.25 * d(f), z1))
        anim(b, "rotation_euler", lambda f, r0=r0, d=d, side=side: (0, 0, r0 + 1.7 * side * d(f)))
        show(b, int(f0))
    track("note", (0, 0, 0.01))
    cam([(1, (0.06, -0.80, 0.72), (0.0, 0.02, 0.0)), (56, (0.02, -0.55, 0.62), (0.0, 0.0, 0.0)), (N, (0.0, -0.78, 0.80), (0.0, 0.02, 0.0))], 36, "s")


def _yard(N):
    dark(N, 0.15, (0.55, 0.66, 1.0), 0.5, 0.5, 1.2)
    box((60, 46, 0.2), (0, 6, -0.1), _mat("YardF", lambda: noise_mat("YardF", (0.33, 0.29, 0.24), (0.44, 0.39, 0.33), 0.7, 0.9, 0.1, 0.4, 24, dist=0.02)), 0)
    sk = EM("NSky2", (0.035, 0.055, 0.13), 1.0)
    box((160, 0.1, 60), (0, 62, 20), sk, 0)
    rnd = random.Random(7)
    lit = EM("WinWarm", (1.0, 0.74, 0.40), 2.4)
    for k in range(17):                                                  # sleeping city
        w, h = rnd.uniform(3.4, 6.5), rnd.uniform(4, 13)
        x, y = -40 + 5.0 * k + rnd.uniform(-1, 1), rnd.uniform(32, 44)
        box((w, 4, h), (x, y, h / 2), M("CityI", (0.13, 0.13, 0.16), 0.9), 0)
        for q in range(int(w * h / 9)):
            if rnd.random() < 0.55:
                box((0.42, 0.05, 0.6), (x + rnd.uniform(-w / 2 + 0.5, w / 2 - 0.5), y - 2.03, rnd.uniform(1.0, h - 0.7)), lit, 0)
    mn = M("Minar", (0.20, 0.20, 0.23), 0.8)                              # mosque silhouette
    lathe([(4.2, 0), (4.2, 4.4), (4.5, 5.0), (4.3, 6.8), (3.2, 8.8), (1.4, 10.3), (0.1, 11.2), (0.05, 12.4)], (-15.5, 36, 0), mn, n=48)
    for x in (-22.5, -8.8):
        lathe([(0.85, 0), (0.8, 13.5), (1.25, 13.7), (1.25, 14.5), (0.65, 14.6), (0.6, 17), (0.75, 17.4), (0.05, 19.4)], (x, 35, 0), mn, n=28)
    for x, y, s, sd in ((-13.5, 17, 1.5, 2), (13.0, 19, 1.7, 5), (17.5, 14, 1.4, 8), (-19.5, 12, 1.5, 9)):
        palm((x, y, 0), s, sd, 0.2)
    # floodlight masts
    for x in (-9.5, 9.5):
        cyl(0.09, 7.6, (x, 7.5, 3.8), M("Pole", (0.30, 0.31, 0.33), 0.5, metal=0.3), n=16)
        box((1.1, 0.16, 0.5), (x, 7.3, 7.6), M("Pole", (0.30, 0.31, 0.33), 0.5, metal=0.3), 0.02)
        for sx in (-0.3, 0.3):
            box((0.42, 0.05, 0.36), (x + sx, 7.2, 7.6), EM("Flood", (1.0, 0.84, 0.58), 26), 0.01)
        light("SPOT", (x, 6.9, 7.5), 5200, 0.35, (1.0, 0.80, 0.52), (x * 0.25, -2.5, 0), 92, 0.6)


def _cart(P, at, off, N, v, seed=1, h=1.05):
    """pallet jack with a block of cash, pushed by P (in-place walk) along +y"""
    e = empty((0, 0, 0), "Cart")
    dk = M("JackR", (0.78, 0.20, 0.06), 0.4, coat=0.4)
    pallet((0, 0, 0.10), 0, e)
    cash_block((1.06, 0.92, h), (0, 0, 0.247), 0, e)
    for sx in (-0.28, 0.28):
        box((0.16, 1.15, 0.05), (sx, 0, 0.10), dk, 0.008, parent=e)
        cyl(0.05, 0.10, (sx, 0.42, 0.05), M("Dark", (0.06, 0.06, 0.07), 0.6), (0, 90, 0), e, 18)
    box((0.62, 0.16, 0.34), (0, -0.66, 0.24), dk, 0.03, parent=e)
    cyl(0.08, 0.10, (0, -0.70, 0.08), M("Dark", (0.06, 0.06, 0.07), 0.6), (0, 90, 0), e, 18)
    tube([(0, -0.70, 0.38), (0, -0.88, 1.0)], 0.022, dk, e, 10)
    tube([(-0.24, -0.90, 1.05), (0.24, -0.90, 1.05)], 0.020, M("Dark", (0.06, 0.06, 0.07), 0.6), e, 10)
    tube([(-0.12, -0.885, 1.0), (0, -0.87, 0.97), (0.12, -0.885, 1.0)], 0.018, dk, e, 8)
    anim(e, "location", lambda f: (at[0], at[1] + off + v * f, 0))
    return e


def iq_trucks(N):
    _yard(N)
    cols = ((0.72, 0.12, 0.10), (0.12, 0.28, 0.58), (0.86, 0.84, 0.80))
    for k, x in enumerate((-5.2, 0.0, 5.2)):
        t = loaded_truck(x, 1.4, cols[k], k + 3, 180, 8.0, 3 if k == 1 else 2)
        for sx in (-1, 1):
            sphere(0.07, (sx * 1.0, 1.35 + 8.03, 0.92), EM("TailR", (1.0, 0.08, 0.05), 9), t, 14)
        light("AREA", (x, 1.7, 3.55), 60, 1.2, (1.0, 0.95, 0.82), (x, 2.6, 1.0))
    dk = M("RampM", (0.42, 0.43, 0.45), 0.45, 0.4, 0.5)
    for x in (-5.2, 0.0, 5.2):
        box((1.9, 3.3, 0.06), (x, -0.10, 0.52), dk, 0.01, (18.5, 0, 0))
    v = 0.031
    for k, (x, y, st, o, kw) in enumerate(((-5.0, -7.4, 1.0, "worker", {"hat": None}), (0.35, -5.4, 2.6, "tshirt", {"top": ("short", (0.62, 0.60, 0.54)), "pants": (0.24, 0.22, 0.20), "skin": "tan", "hair": "black", "beard": "moustache"}),
                                        (5.4, -8.3, 0.4, "tshirt", {"top": ("short", (0.18, 0.28, 0.42)), "pants": (0.20, 0.19, 0.18), "skin": "tan", "hair": "black"}))):
        kw = dict(kw)
        if o == "worker":
            kw = {"skin": "tan", "hair": "black"}
        P = Person(f"Ld{k}", o, fingers=0.75, **kw)
        P.mocap("104_35", 1, N + 2, start=st, face=180, at=(x, y), inplace=True, look=lambda f, x=x: ((x, 5, 1.3), 0.7),
                ik={"R": lambda f, x=x, y=y: ((x + 0.20, y + 0.46, 1.06), 1, (0, 1, 0.1), (0, 0.15, -1)), "L": lambda f, x=x, y=y: ((x - 0.20, y + 0.46, 1.06), 1, (0, 1, 0.1), (0, 0.15, -1))})
        anim(P.ob, "location", lambda f, P=P, x=x, y=y: (x, y + v * f, P.ob.location.z))
        _cart(P, (x, y), 0.46 + 0.96, N, v, k)
    # the man in charge
    B = Person("Boss", "suit", fingers=0.25, beard="moustache", skin="tan", hair="black", hair_style="receding")
    B.mocap("77_02", 1, N + 2, start=3.0, face=206, at=(-2.35, -3.0), inplace=True, look=lambda f: ((0.3 if f > 50 else -5, 0.5, 1.7), 0.92),
            ik={"R": lambda f: ((-2.35 + 0.42, -3.0 + 0.46, 1.36 + 0.03 * math.sin(f / 6)), ease((f - 26) / 12, "s") * (1 - ease((f - 84) / 12, "s")), (0.6, 0.75, 0.15), (0, 0.2, -1))})
    light("AREA", (-7, -9, 5), 260, 3.0, (0.55, 0.68, 1.0), (0, -1, 1.2))
    for k, x in enumerate((-5.2, 0.0, 5.2)):
        track(f"t{k}", (x, 1.4, 4.3))
    cam([(1, (2.0, -8.4, 1.75), (0.5, 0, 1.55)), (N, (0.4, -14.2, 4.3), (0.1, 0, 1.75))], 31, "s")


def iq_1b(N):
    out = lad(N, "keyb", ["frame", "keyb", "truck"], ("truck", 6), dur=34)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=8.0, face=42, at=(X["keyb"] - 0.86, -0.80), z=HT["keyb"], look=lambda f: ((X["truck"], 0, 1.5 + 5.0 * ease((f - 6) / 34)), 0.95))
    P.blink([20, 66])
    track("top", out["truck"][1], (0, 0, 2.2))
    track("side", (X["truck"] + 2.2, 0, 4.0))
    cam([(1, (X["keyb"] + 1.0, -12.4, 3.4), (X["keyb"] + 2.0, 0, 3.0)), (N, (X["keyb"] + 4.0, -14.6, 5.4), (X["keyb"] + 5.0, 0, 4.7))], 31, "s")


SCENES = {"iq_ladder": iq_ladder, "iq_note": iq_note, "iq_trucks": iq_trucks, "iq_1b": iq_1b}
