"""Isabella Stewart Gardner Museum, Boston, 18 March 1990."""
from lad import *
from pr2 import _mat
from s_hook import _studio, lerp
from s_hatton import dark, lamp, DARKC, FLOORC
from s_antwerp import beam

TX = os.path.join(R, "assets/tex3/")
PD = os.path.join(R, "assets/pd/")
STORM = PD + "storm.jpg"                                             # Rembrandt, 1633, public domain


def gallery(N, W=14.4, night=False, amb=0.32, back=3.6):
    """Dutch-room style gallery: green silk, dark wood, red tiles; wall at y = 0, visitor side -y"""
    dark(N, amb, (0.80, 0.86, 1.0) if night else (1.0, 0.93, 0.82), 0.5, 0.3, 1.1)
    dm = img_mat("Damask", TX + "damask.jpg", 0.6, 0.25)
    nt = dm.node_tree
    p = 3.6
    n = int(round(W / p))
    for k in range(n):
        card(p, p, dm, (-W / 2 + p * (k + 0.5), -0.001, 1.05 + p / 2))
    wd = wood("DarkW", (0.13, 0.07, 0.04), (0.21, 0.12, 0.07), 0.3, 0.5)
    panel_wall(W, 1.08, (0, -0.03, 0), 0, None, n * 3, wd) if False else box((W, 0.08, 1.05), (0, 0.0, 0.525), wd, 0)
    m = int(W / 1.2)
    for k in range(m):
        x = -W / 2 + 1.2 * (k + 0.5)
        for (sx, sz, px, pz) in ((1.0, 0.05, 0, 0.22), (1.0, 0.05, 0, 0.88), (0.05, 0.70, -0.48, 0.55), (0.05, 0.70, 0.48, 0.55)):
            box((sx, 0.04, sz), (x + px, -0.05, pz), wd, 0.012)
    for z, h, d in ((0.06, 0.14, 0.12), (1.07, 0.09, 0.14), (4.30, 0.12, 0.10)):
        box((W, d, h), (0, -d / 2, z), wd, 0.015)
    fl = checker("GalF", (0.36, 0.16, 0.12), (0.27, 0.115, 0.09), 0.42, 0.22, 45)
    box((W, back + 5, 0.1), (0, -(back + 5) / 2, -0.05), fl, 0)
    return wd


def sconce(x, z=2.4, p=26, on=True):
    g = G()
    box((0.09, 0.03, 0.26), (x, -0.03, z - 0.05), g, 0.02)
    for sx in (-1, 1):
        tube([(x, -0.05, z - 0.08), (x + sx * 0.08, -0.12, z - 0.14), (x + sx * 0.14, -0.13, z - 0.02)], 0.010, g, None, 8)
        cyl(0.012, 0.10, (x + sx * 0.14, -0.13, z + 0.04), M("Candle", (0.95, 0.93, 0.86), 0.6), n=12)
        sphere(0.018, (x + sx * 0.14, -0.13, z + 0.115), EM("Flame", (1.0, 0.78, 0.42), 14), None, 12, 1, 1, 1.7)
    light("POINT", (x, -0.24, z + 0.14), p, 0.06, (1.0, 0.72, 0.38))


def pic_light(x, z, w, p=60):
    """brass picture lamp"""
    g = G()
    cyl(0.03, w * 0.55, (x, -0.26, z), g, (0, 90, 0), None, 20, bevel=0.006)
    tube([(x, 0.0, z - 0.02), (x, -0.14, z + 0.06), (x, -0.26, z + 0.02)], 0.010, g, None, 8)
    L_ = light("AREA", (x, -0.28, z - 0.03), p, w * 0.5, (1.0, 0.86, 0.62), (x, -0.02, z - 1.0), size_y=0.06)
    return L_


def torn(w, h, parent, seed=3, amp=0.05):
    """rag of canvas left along the inner edge of a frame"""
    rnd = random.Random(seed)
    cv = M("Canvas", (0.80, 0.72, 0.58), 0.95, 0.1)
    for (x0, z0, x1, z1, nx, nz) in ((-w / 2, h / 2, w / 2, h / 2, 0, -1), (-w / 2, -h / 2, w / 2, -h / 2, 0, 1), (-w / 2, -h / 2, -w / 2, h / 2, 1, 0), (w / 2, -h / 2, w / 2, h / 2, -1, 0)):
        n = 40
        V, F = [], []
        for i in range(n + 1):
            t = i / n
            q = 0.02 + amp * rnd.random() * (0.5 + 0.5 * math.sin(t * 9 + seed))
            x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
            V += [(x, -0.020, z), (x + nx * q, -0.026 - 0.012 * rnd.random(), z + nz * q)]
        for i in range(n):
            F.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
        mesh("Torn", V, F, cv, parent=parent, smooth=False)


def bo_cut(N):
    ladder(N)
    # left: a diamond that gets cut
    column(-2.4, 0.9, 0, 1.7, 1.7)
    f0 = 26
    d0 = diamond((-2.4, 0, 1.72), 0.72, (0, 0, 14), None, 3)
    show(d0, None, f0)
    ln = box((0.012, 0.012, 3.0), (-2.4, -0.1, 1.9), EM("Laser", (1.0, 0.12, 0.08), 9), 0)
    anim(ln, "location", lambda f: (-3.5 + 2.2 * ease((f - 15) / 11, "s"), -0.72, 1.9))
    show(ln, 15, f0 + 1)
    rnd = random.Random(2)
    for q in range(9):
        a = 2 * math.pi * q / 9 + 0.2
        s = rnd.uniform(0.17, 0.25)
        tx, ty = -2.4 + (0.62 if q % 2 else 0.30) * math.cos(a), (0.55 if q % 2 else 0.28) * math.sin(a)
        o = diamond((0, 0, 0), s, (0, 0, 0), None, q + 5)
        p0 = Vector((-2.4 + 0.22 * math.cos(a), 0.2 * math.sin(a), 1.65))

        def loc(f, p0=p0, tx=tx, ty=ty, s=s):
            t = min(1, max(0, (f - f0) / 15))
            return (p0.x + (tx - p0.x) * t, p0.y + (ty - p0.y) * t, p0.z + (0.9 + s * 0.62 - p0.z) * t + 2.0 * t * (1 - t))
        fly = 38 + 2 * q                                           # "and sold"

        def loc2(f, loc=loc, fly=fly, q=q):
            x, y, z = loc(f)
            u = max(0, f - fly) / 24
            return (x - 0.4 * u * (q % 3 - 1), y - 0.6 * u, z + 6.5 * u * u)
        anim(o, "location", loc2)
        anim(o, "rotation_euler", lambda f, q=q, fly=fly: (math.radians(38) * (1 - max(0, 1 - max(0, f - f0) / 15)), 0, q + 0.10 * max(0, f - f0) * (1 if f < f0 + 15 else 0) + 0.12 * max(0, f - fly)))
        show(o, f0)
        b = bundle((tx, ty - 0.0, 0.93), rnd.uniform(-40, 40), 2.0)
        pop(b, fly + 3, 8, 2.0)
    # right: a masterpiece on an easel
    X0 = 3.3
    wd = wood("Easel", (0.40, 0.25, 0.13), (0.56, 0.38, 0.22), 0.5, 0.2)
    e = root((X0, 0, 0), -6)
    for sx in (-1, 1):
        cyl(0.035, 2.9, (sx * 0.52, 0.10, 1.42), wd, (-6, -sx * 7, 0), e, 14)
    cyl(0.035, 2.7, (0, 0.62, 1.30), wd, (18, 0, 0), e, 14)
    box((1.5, 0.12, 0.06), (0, -0.10, 0.72), wd, 0.01, parent=e)
    f = frame(1.22, 1.516, (0, -0.04, 1.62), 0, STORM, e)
    f.rotation_euler.x = math.radians(-6)
    track("art", (X0, -0.2, 1.62))
    track("gem", (-2.4, 0, 1.7))
    track("arttop", (X0, -0.2, 2.75))
    cam([(1, (-2.0, -6.0, 2.0), (-2.4, 0, 1.35)), (44, (-1.6, -5.8, 2.0), (-2.2, 0, 1.45)), (66, (3.1, -5.9, 1.9), (X0 - 0.1, 0, 1.52)), (N, (3.5, -5.2, 1.85), (X0, 0, 1.55))], 33, "io")


def bo_weird(N):
    lad(N, "dia", ["cash", "dia"], None)
    x = X["frame"] + 0.4
    w, h, s = 1.35, 1.65, 1.0
    f = frame(w, h, (x, 0.0, 1.0), -8, None, None, back=None)
    torn(w, h, f, 3, 0.07)
    # the man looks through it: his face where the painting used to be
    P = Person("Man", "tshirt", fingers=0.3)
    lx = lambda q: 0.13 * math.sin(max(0, q - 8) / 11)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=4.0, face=-6, at=(x + 0.02, 0.62), z=0.0, inplace=True, look=lambda q: ((x - 1.6 + 3.2 * ease((q - 10) / 16, "s") - 1.5 * ease((q - 38) / 12, "s"), -4, 1.0 + 0.5 * math.sin(q / 14)), 0.9),
            ik={"R": lambda q: ((x - 0.05, 0.62 - 0.20, 1.415 + 0.006 * math.sin(q * 0.5)), ease((q - 6) / 12, "s"), (0.25, 0.30, 0.90), (0.2, 0.95, -0.2), (-0.7, -0.5, -1)),
                "L": lambda q: ((x - 0.02, 0.62 - 0.24, 1.10), ease((q - 6) / 12, "s"), (-1, -0.1, 0.12), (0, 0.9, 0.2), (0.8, -0.2, -0.8))})
    P.blink([18, 44])
    track("fr", (x, 0, 2.05))
    cam([(1, (X["dia"] + 2.2, -7.2, 2.3), (X["dia"] + 2.6, 0, 1.75)), (24, (x - 0.9, -4.3, 1.45), (x - 0.1, 0, 1.18)), (N, (x - 0.35, -3.6, 1.35), (x, 0, 1.18))], 32, "io")


def _street_door(N):
    """brick front with an arched wooden door, lantern light"""
    dark(N, 0.16, (0.50, 0.62, 1.0), 0.55, 0.45, 1.2)
    bk = brick("BrkB", (0.36, 0.17, 0.13), (0.48, 0.25, 0.19), (0.50, 0.47, 0.43), 1.0)
    st = stone("StnB", (0.55, 0.53, 0.48), (0.70, 0.68, 0.62))
    wd = wood("DoorB", (0.17, 0.085, 0.045), (0.28, 0.15, 0.08), 0.35, 0.4)
    w, h = 1.7, 2.35
    for x0, x1 in ((-9, -w / 2 - 0.35), (w / 2 + 0.35, 9)):
        box((x1 - x0, 0.5, 6), ((x0 + x1) / 2, 0.25, 3), bk, 0)
    box((w + 0.7, 0.5, 6 - h - 1.2), (0, 0.25, (6 + h + 1.2) / 2), bk, 0)
    # stone surround with an arch
    for sx in (-1, 1):
        box((0.36, 0.62, h), (sx * (w / 2 + 0.17), 0.22, h / 2), st, 0.02)
        box((0.46, 0.72, 0.20), (sx * (w / 2 + 0.17), 0.22, h), st, 0.02)
    n = 13
    for k in range(n):
        a = math.pi * (k + 0.5) / n
        box((0.36, 0.62, (w / 2 + 0.17) * math.pi / n - 0.01), ((w / 2 + 0.17) * math.cos(a), 0.22, h + 0.08 + (w / 2 + 0.17) * math.sin(a)), st, 0.015, (0, -math.degrees(a), 0))
    box((w + 1.6, 0.5, 1.4), (0, 0.30, h + 1.55), bk, 0) if False else None
    pts = [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(a), h + 0.08 + w / 2 * math.sin(a)) for a in np.linspace(0, math.pi, 30)]
    extrude(pts, 0.08, (0, 0.36, 0), wd, (90, 0, 0))
    for k in range(7):
        box((0.02, 0.012, h + 0.5), (-w / 2 + w * (k + 1) / 8, 0.274, (h + 0.5) / 2), M("Dark", (0.06, 0.06, 0.07), 0.6), 0)
    ir = M("Iron", (0.05, 0.05, 0.055), 0.45, 0.5, 0.6)
    for z in (0.5, 1.55, 2.2):
        for sx in (-1, 1):
            box((0.62, 0.03, 0.07), (sx * 0.48, 0.265, z), ir, 0.01)
    tube([(0.14 + 0.07 * math.cos(a), 0.22, 1.32 + 0.09 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)], 0.012, G(), None, 8, True)
    # lintel fill above the arch (brick)
    for q in range(26):
        x = -(w / 2 + 0.33) + (w + 0.66) * (q + 0.5) / 26
        z0 = h + 0.08 + math.sqrt(max(0, (w / 2 + 0.34) ** 2 - x * x))
        box(((w + 0.66) / 26 + 0.004, 0.5, h + 1.25 - z0), (x, 0.25, (h + 1.25 + z0) / 2), bk, 0)
    box((18, 7, 0.2), (0, -3.4, -0.1), _mat("SideN", lambda: noise_mat("SideN", (0.25, 0.25, 0.26), (0.34, 0.34, 0.34), 3, 0.35, 0.3, 0.2, 40, dist=0.006, coat=0.4)), 0)
    box((2.6, 0.9, 0.16), (0, -0.25, 0.08), st, 0.02)
    # wall lantern
    for sx in (-1, 1):
        x = sx * 1.75
        box((0.16, 0.16, 0.26), (x, -0.22, 2.45), EM("Lant", (1.0, 0.74, 0.40), 9), 0.01)
        for a in (-1, 1):
            for b in (-1, 1):
                box((0.018, 0.018, 0.32), (x + a * 0.09, -0.22 + b * 0.09, 2.45), ir, 0)
        lathe([(0.17, 0), (0.02, 0.14)], (x, -0.22, 2.60), ir, (0, 0, 45), None, 4, smooth=False)
        box((0.05, 0.25, 0.04), (x, -0.08, 2.62), ir, 0)
        light("POINT", (x, -0.45, 2.42), 75, 0.10, (1.0, 0.72, 0.40))
    # windows
    for x in (-5.2, 5.2):
        box((1.5, 0.1, 2.1), (x, 0.0, 2.2), M("WinN", (0.03, 0.04, 0.06), 0.1, 0.6, coat=0.8), 0)
        for (a, b, px, pz) in ((1.7, 0.14, 0, 1.1), (1.7, 0.18, 0, 3.3), (0.12, 2.1, -0.8, 2.2), (0.12, 2.1, 0.8, 2.2), (0.05, 2.1, 0, 2.2), (1.5, 0.05, 0, 2.3)):
            box((a, 0.2, b), (x + px, -0.03, pz), st, 0.01)


def cops(N, places, seed=0, **over):
    out = []
    for k, (x, y, face, st, ik, look, kw) in enumerate(places):
        P = Person(f"Cop{k}", "police", fingers=0.35, beard="moustache", skin="light" if k == 0 else "tan", hair="black" if k == 0 else "brown", **kw)
        P.mocap("77_02", 1, N + 2, start=st, face=face, at=(x, y), inplace=True, ik=ik, look=look)
        P.blink([14 + 9 * k, 50 + 11 * k])
        out.append(P)
    return out


def bo_door(N):
    _street_door(N)
    kn = lambda f: 0.085 * max(0.0, math.sin((f - 46) * 0.85)) * (46 <= f <= 68)  # noqa: E731
    cops(N, [(0.34, -0.50, 168, 3.0, {"R": lambda f: ((0.40, 0.055 - kn(f) * 1.2, 1.50), ease((f - 34) / 10, "s"), (-0.2, 0.75, 0.62), (0, 0.8, -0.5), (0.9, -0.3, -0.7))}, lambda f: ((0.15, 0.4, 1.5) if f > 30 else (1.6, -2.2, 1.6), 0.9), {}),
             (-0.72, -0.62, 196, 9.0, None, lambda f: ((2.6 - 0.03 * f, -4.5, 1.4) if f < 40 else (0.1, 0.4, 1.5), 0.85), {"belly": 0.7, "scale": 0.98})])
    light("AREA", (3.6, -3.0, 2.6), 150, 1.6, (0.55, 0.68, 1.0), (0, -0.4, 1.3))
    track("cop", (0.1, -0.6, 2.05))
    cam([(1, (3.5, -3.9, 1.65), (0.05, -0.1, 1.60)), (N, (2.75, -2.9, 1.60), (0.0, -0.05, 1.52))], 28, "s")


def bo_in(N):
    dark(N, 0.22, (1.0, 0.86, 0.68), 0.5, 0.4, 1.12)
    wl = _mat("HallW", lambda: noise_mat("HallW", (0.60, 0.50, 0.38), (0.70, 0.60, 0.46), 0.8, 0.9, 0.1, 0.1, 30))
    wd = wood("DoorB", (0.17, 0.085, 0.045), (0.28, 0.15, 0.08), 0.35, 0.4)
    w, h = 1.9, 2.7
    for x0, x1 in ((-7, -w / 2), (w / 2, 7)):
        box((x1 - x0, 0.3, 4), ((x0 + x1) / 2, 0.15, 2), wl, 0)
        box((x1 - x0, 0.36, 1.0), ((x0 + x1) / 2, 0.12, 0.5), wd, 0.01)
    box((w, 0.3, 4 - h), (0, 0.15, (4 + h) / 2), wl, 0)
    wj = wood("JambB", (0.17, 0.085, 0.045), (0.28, 0.15, 0.08), 0.75, 0.1)
    for sx in (-1, 1):
        box((0.16, 0.42, h + 0.1), (sx * (w / 2 + 0.05), 0.12, h / 2), wj, 0.02)
    box((w + 0.5, 0.46, 0.20), (0, 0.12, h + 0.08), wj, 0.02)
    box((14, 9, 0.1), (0, -4.4, -0.05), checker("HallF", (0.75, 0.72, 0.66), (0.20, 0.18, 0.17), 0.55, 0.15, 45), 0)
    # outside: blue night
    box((14, 8, 0.1), (0, 4.3, -0.06), M("NStreet", (0.10, 0.12, 0.17), 0.4, 0.4, coat=0.4), 0)
    box((26, 0.1, 12), (0, 12, 5), EM("NSky", (0.05, 0.10, 0.24), 0.9), 0)
    light("SPOT", (1.2, 6.0, 4.2), 1500, 0.8, (0.45, 0.62, 1.0), (0, 0.8, 0.9), 60, 0.6)
    puffs(8, (-3, 3, 3, 6), 0.6, 1.2, (0.22, 0.32, 0.55), 5, None, 0.5, "puff", 0.35)
    lamp_ = light("POINT", (0.6, -2.4, 3.2), 110, 0.2, (1.0, 0.80, 0.52))
    light("AREA", (-2.6, -4.2, 2.8), 90, 1.6, (1.0, 0.86, 0.66), (0, 0.4, 1.3))
    # door leaf swings in
    D = empty((-w / 2, 0.02, 0), "Leaf")
    op = lambda f: 96 * ease((f - 3) / 20, "s")  # noqa: E731
    anim(D, "rotation_euler", lambda f: (0, 0, -math.radians(op(f))))
    box((w, 0.07, h), (w / 2, 0, h / 2), wd, 0.01, parent=D)
    for z0, z1 in ((0.25, 1.15), (1.35, 2.5)):
        for x0 in (0.18, 1.02):
            box((0.70, 0.10, z1 - z0), (x0 + 0.35, 0, (z0 + z1) / 2), wd, 0.03, parent=D)
    sphere(0.045, (w - 0.12, -0.09, 1.12), G(), D, 18)
    # guard pulls the door
    gx, gy = -1.02, -1.55
    hd = lambda f: (-w / 2 + (w - 0.14) * math.cos(math.radians(op(f))), 0.02 - (w - 0.14) * math.sin(math.radians(op(f))) - 0.06, 1.14)  # noqa: E731
    Gd = Person("Guard", "guard", fingers=0.5, hair="brown")
    Gd.mocap("77_02", 1, N + 2, start=6.0, face=158, at=(0.98, -0.95), inplace=True, look=lambda f: ((0.0, 1.5, 1.6), 0.9),
             ik={"R": lambda f: (hd(f), 1 - ease((f - 10) / 9, "s"), (-0.4, 0.9, 0), (0, 0, -1)),
                 "L": lambda f: ((0.46, -1.02, 1.12), ease((f - 14) / 12, "s"), (-0.95, -0.25, 0.1), (0, 0.4, 0.9))})
    v = 0.030
    for k, (x, st, kw) in enumerate(((-0.34, 1.0, {"skin": "light"}), (0.36, 2.7, {"skin": "tan", "belly": 0.7, "hair": "brown"}))):
        P = Person(f"Cop{k}", "police", fingers=0.35, beard="moustache", **kw)
        P.mocap("104_35", 1, N + 2, start=st, face=0, at=(x, 2.3 + 0.3 * k), inplace=True, look=lambda f, x=x: ((x * 0.4 + 0.3, -4, 1.62), 0.8))
        anim(P.ob, "location", lambda f, P=P, x=x, k=k: (x, 2.3 + 0.3 * k - v * f, P.ob.location.z))
    track("mid", (0, 0, 2.0))
    cam([(1, (0.15, -5.0, 1.55), (0.05, 0, 1.42)), (N, (-0.10, -4.1, 1.55), (0.0, 0, 1.45))], 31, "s")


def _hull(P):
    P = sorted(set((round(float(x), 4), round(float(y), 4)) for x, y in P))
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])  # noqa: E731
    lo, up = [], []
    for q in P:
        while len(lo) > 1 and cr(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in P[::-1]:
        while len(up) > 1 and cr(up[-2], up[-1], q) <= 0:
            up.pop()
        up.append(q)
    return np.array(lo[:-1] + up[:-1])


def wrap(objs, z, h, mat, frames, f0=None, off=0.006, tilt=0.0, n=72, name="TapeR", keep=None):
    """band of tape pulled tight round the given objects at height z (world), width h"""
    sc = bpy.context.scene
    P = []
    for f in frames:
        sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get()
        for o in objs:
            ev = o.evaluated_get(dg)
            me = ev.to_mesh()
            c = np.empty(len(me.vertices) * 3, np.float32)
            me.vertices.foreach_get("co", c)
            M_ = np.array(ev.matrix_world)
            w = c.reshape(-1, 3) @ M_[:3, :3].T + M_[:3, 3]
            ev.to_mesh_clear()
            m = abs(w[:, 2] - z - tilt * w[:, 0]) < h * 0.75
            if keep:
                m &= keep(w)
            P.append(w[m, :2])
    H = _hull(np.concatenate(P))
    c = H.mean(0)
    d = np.roll(H, -1, 0) - H                                   # even spacing along the outline
    L_ = np.concatenate([[0], np.cumsum(np.linalg.norm(d, axis=1))])
    t = np.linspace(0, L_[-1], n, endpoint=False)
    HH = np.vstack([H, H[:1]])
    x, y = np.interp(t, L_, HH[:, 0]), np.interp(t, L_, HH[:, 1])
    for _ in range(2):                                          # soften the corners
        x = (np.roll(x, 1) + 2 * x + np.roll(x, -1)) / 4
        y = (np.roll(y, 1) + 2 * y + np.roll(y, -1)) / 4
    r = np.hypot(x - c[0], y - c[1])
    ux, uy = (x - c[0]) / r, (y - c[1]) / r
    rings = []
    for e, dz in ((0.0, -h / 2), (off, -h / 2), (off, -h / 2), (off, h / 2), (off, h / 2), (0.0, h / 2)):
        rings.append([(float(x[i] + ux[i] * e), float(y[i] + uy[i] * e), z + dz + tilt * float(x[i])) for i in range(n)])
    o = loft(rings, mat, cap=False, name=name)
    o.data.set_sharp_from_angle(angle=math.radians(35))
    if f0:
        show(o, f0)
    return o


def bo_tie(N):
    dark(N, 0.13, (0.65, 0.78, 1.0), 0.55, 0.35, 1.18)
    box((9, 7, 0.2), (0, -2, -0.1), FLOORC(), 0)
    box((9, 0.3, 3.2), (0, 1.0, 1.6), brick("BrkC", (0.30, 0.27, 0.25), (0.38, 0.35, 0.32), (0.42, 0.41, 0.39), 1.0), 0)
    for x, r_, c in ((-1.9, 0.07, (0.62, 0.10, 0.08)), (-1.7, 0.045, (0.55, 0.56, 0.58)), (2.1, 0.09, (0.45, 0.46, 0.48))):
        cyl(r_, 3.2, (x, 0.72, 1.6), M(f"Pipe{c}", c, 0.35, coat=0.3), n=20)
        for z in (0.5, 1.7, 2.8):
            cyl(r_ * 1.4, 0.07, (x, 0.72, z), M(f"Pipe{c}", c, 0.35, coat=0.3), n=20)
    cyl(0.08, 9, (0, 0.62, 2.75), M("PipeH", (0.55, 0.56, 0.58), 0.35, coat=0.3), (0, 90, 0), n=20)
    lamp_ = empty((0, -0.9, 2.9), "Bulb")
    cyl(0.008, 0.9, (0, 0, 0.45), M("Dark", (0.06, 0.06, 0.07), 0.6), parent=lamp_)
    lathe([(0.03, 0.08), (0.20, -0.06), (0.195, -0.06), (0.025, 0.07)], (0, 0, 0), M("LampG", (0.05, 0.22, 0.14), 0.3, coat=0.6), (0, 0, 0), lamp_, 36, cap=False)
    sphere(0.045, (0, 0, -0.03), EM("BulbW", (1.0, 0.85, 0.60), 30), lamp_, 16)
    L_ = light("SPOT", (0, 0, -0.06), 420, 0.05, (1.0, 0.82, 0.55), None, 118, 0.4)
    L_.parent = lamp_
    sw = lambda f: 0.10 * math.sin(f / 9.0)  # noqa: E731
    anim(lamp_, "rotation_euler", lambda f: (0, sw(f), 0))
    tape = _mat("TapeM", lambda: noise_mat("TapeM", (0.52, 0.54, 0.56), (0.66, 0.68, 0.70), 9, 0.38, 0.5, 0.35, 45, dist=0.004))
    wdc = wood("ChairW", (0.36, 0.22, 0.12), (0.50, 0.33, 0.19), 0.5, 0.2)
    for k, (x, face, st, kw) in enumerate(((-0.72, 10, 3.0, {"hair": "brown"}), (0.74, -12, 9.0, {"hair": "black", "skin": "tan", "belly": 0.7}))):
        ch = root((x, 0.02, 0), face)
        box((0.46, 0.44, 0.04), (0, 0.02, 0.43), wdc, 0.01, parent=ch)
        for sx in (-0.2, 0.2):
            box((0.04, 0.04, 0.43), (sx, -0.17, 0.215), wdc, 0.005, parent=ch)
            box((0.04, 0.04, 0.98), (sx, 0.24, 0.49), wdc, 0.005, parent=ch)
        for z in (0.68, 0.90):
            box((0.42, 0.03, 0.08), (0, 0.24, z), wdc, 0.005, parent=ch)
        P = Person(f"G{k}", "guard", fingers=0.5, **kw)
        c, s_ = math.cos(math.radians(face)), math.sin(math.radians(face))
        wr = lambda dx, dy: (x + dx * c - dy * s_, 0.02 + dx * s_ + dy * c)  # noqa: E731
        w1 = 0.05 * 1
        P.mocap("114_05", 1, N + 2, start=st, speed=0.25, face=face, at=(x, 0.0), inplace=True, look=lambda f, x=x, k=k: ((-x * 1.2 + 0.7 * math.sin(f / 5 + k), -1.6, 1.0 + 0.2 * math.sin(f / 4 + 2 * k)), 0.9),
                ik={"R": lambda f, wr=wr: ((*wr(-0.06, 0.33), 0.62), 1.0, (0.5, 0.2, -0.8), (0, 1, 0), (-0.8, 0.9, 0)), "L": lambda f, wr=wr: ((*wr(0.06, 0.33), 0.60), 1.0, (-0.5, 0.2, -0.8), (0, 1, 0), (0.8, 0.9, 0))})
        P.blink([10 + 6 * k, 30 + 5 * k])
        backs = [o for o in ch.children if o.type == "MESH"]
        kp = lambda w, x=x: (w[:, 1] > -0.17) & (abs(w[:, 0] - x) < 0.31)  # noqa: E731
        for q, (z, tl) in enumerate(((0.80, 0.05), (0.855, -0.04), (0.915, 0.03), (0.975, -0.05))):
            wrap(P.parts + backs, z - tl * x, 0.052, tape, (1, N // 2, N), 6 + 5 * q + 4 * k, tilt=tl, keep=kp)
    track("g0", (-0.72, 0, 1.55))
    track("g1", (0.74, 0, 1.55))
    cam([(1, (0.7, -3.5, 1.45), (0, 0, 0.86)), (N, (0.35, -2.9, 1.30), (0, 0, 0.88))], 33, "s")


def canvas_roll(w, h, img, parent, prog, N, n=44, r0=0.055):
    """painted canvas that comes off from the top and rolls down; prog(f) = 0..1"""
    m = img_mat("CanvasP", img, 0.55, 0.25)
    bk = M("Canvas", (0.80, 0.72, 0.58), 0.95, 0.1)
    nx = 10

    def shape(p):
        L_ = p * h
        V = []
        for i in range(n + 1):
            u = h * i / n                                         # from the top edge down
            if u >= L_:
                y, z = -0.022, h / 2 - u
            else:
                s_ = L_ - u
                th, rr = 0.0, r0 + 0.012 * L_
                rad = rr
                th = s_ / rr
                rad = rr * (1 - 0.018 * th)
                y, z = -0.022 - rad * (1 - math.cos(th)) - (rr - rad) * 1.0, h / 2 - L_ + rad * math.sin(th)
            for j in range(nx + 1):
                x = -w / 2 + w * j / nx
                V.append((x, y - 0.010 * math.sin(3.1 * j / nx + 2 * p) * min(1, max(0, L_ - u) * 6), z))
        return V
    V = shape(0)
    F, uv = [], []
    for i in range(n):
        for j in range(nx):
            a = i * (nx + 1) + j
            F.append((a, a + nx + 1, a + nx + 2, a + 1))
    uv = [(j / nx, 1 - i / n) for i in range(n + 1) for j in range(nx + 1)]
    # painted front, raw canvas back
    mm, nt, b = new_mat("CanvasTwo", 0.6, 0.25)
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(img, check_existing=True)
    gm, mx = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    nt.links.new(gm.outputs["Backfacing"], mx.inputs[0])
    nt.links.new(im.outputs[0], mx.inputs[6])
    mx.inputs[7].default_value = (*srgb((0.80, 0.72, 0.58)), 1)
    nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    o = mesh("CanvasRoll", V, F, mm, (0, 0, 0), True, parent, uv=uv)
    o.shape_key_add(name="Basis", from_mix=False)
    K = 40
    for k in range(1, K + 1):
        sk = o.shape_key_add(name=f"k{k}", from_mix=False)
        sk.value = 0.0
        co = np.array(shape(k / K), np.float32).ravel()
        sk.data.foreach_set("co", co)
    kb = o.data.shape_keys.key_blocks
    for f in range(1, N + 3):
        p = max(0.0, min(1.0, prog(f))) * K
        i0 = int(p)
        for k in range(1, K + 1):
            v = (1 - (p - i0)) if k == i0 else ((p - i0) if k == i0 + 1 else 0.0)
            if f == 1 or abs(k - p) < 3.5:
                kb[k].value = v
                kb[k].keyframe_insert("value", frame=f)
    linear(o.data.shape_keys)
    return o


def bo_81(N):
    gallery(N, 14.4, True, 0.24)
    w, h = 1.62, 2.013
    zc = 2.18
    e = root((0, -0.05, zc), 0)
    frame(w, h, (0, 0, 0), 0, None, e, back=(0.30, 0.24, 0.17), t=0.21)
    torn(w, h, e, 5, 0.03)
    cut = lambda f: 0.02 + 0.70 * ease((f - 18) / 62, "s")  # noqa: E731
    canvas_roll(w * 0.985, h * 0.985, STORM, e, cut, N)
    zl = lambda f: zc + h / 2 - cut(f) * h  # noqa: E731
    # neighbours
    frame(0.95, 1.2, (-3.0, -0.05, 2.1), 0, None, None, back=None, t=0.16)
    torn(0.95, 1.2, bpy.data.objects.new("x", None), 1) if False else None
    frame(1.15, 0.9, (3.05, -0.05, 2.15), 0, None, None, back=(0.30, 0.24, 0.17), t=0.16)
    pic_light(0, zc + h / 2 + 0.36, 1.6, 55)
    sconce(-1.85, 2.4, 10)
    sconce(1.85, 2.4, 10)
    # cop with a knife follows the edge of the canvas
    px, py = 1.18, -0.86
    P = Person("Cop0", "police", fingers=0.75, beard="moustache")
    kx = lambda f: w / 2 - 0.10 - 0.05 * math.sin(f * 0.8)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=3.0, face=152, at=(px, py), inplace=True, look=lambda f: ((0.55, -0.05, min(1.95, zl(f))), 0.95),
            ik={"R": lambda f: ((kx(f) - 0.02, -0.33, max(1.18, min(2.05, zl(f) + 0.05 + 0.03 * math.sin(f * 0.8)))), 1.0, (-0.45, 0.85, 0.15), (-0.6, -0.4, -0.3)),
                "L": lambda f: ((kx(f) + 0.32, -0.30, max(1.05, min(1.75, zl(f) - 0.25))), 1.0, (-0.3, 0.85, 0.4), (-0.5, 0.5, 0))})
    kn = empty((0, 0, 0), "Knife")
    cyl(0.013, 0.11, (0, 0, 0), M("KnR", (0.75, 0.08, 0.06), 0.4), (90, 0, 0), kn, 16)
    extrude([(-0.010, 0), (0.010, 0), (0.010, 0.05), (-0.010, 0.075)], 0.002, (0, 0.055, -0.001), ST(0.2), (0, 0, 0), kn)
    P.grip(kn, "R", (0.03, 0.09, 0.0), (0, 0, 0))
    # second one holds the torch
    Q = Person("Cop1", "police", fingers=0.75, beard="moustache", skin="tan", hair="brown", belly=0.7)
    Q.mocap("77_02", 1, N + 2, start=9.0, face=202, at=(-1.62, -1.55), inplace=True, look=lambda f: ((0.1, 0, 2.0), 0.95),
            ik={"R": lambda f: ((-1.24, -1.22, 1.34 + 0.01 * math.sin(f / 5)), 1.0, (0.65, 0.65, 0.35), (-0.5, 0.6, 0))})
    t = empty((0, 0, 0), "TorchG")
    tm = M("TorchM", (0.05, 0.05, 0.055), 0.4, 0.5, 0.4)
    cyl(0.017, 0.17, (0, 0, 0), tm, (90, 0, 0), t, 18)
    cyl(0.028, 0.05, (0, 0.10, 0), tm, (90, 0, 0), t, 18)
    cyl(0.024, 0.004, (0, 0.127, 0), EM("TorchL", (1.0, 0.93, 0.78), 60), (90, 0, 0), t, 18)
    Q.grip(t, "R", (0.03, 0.10, 0.0), (0, 0, 0))
    sp = light("SPOT", (-1.16, -1.10, 1.42), 240, 0.03, (1.0, 0.94, 0.80), (0.1, 0, 2.2), 52, 0.3)
    light("AREA", (2.6, -4.0, 2.4), 70, 1.5, (0.60, 0.72, 1.0), (0.2, 0, 1.6))
    track("clock", (0, -0.1, zc))
    cam([(1, (0.75, -5.0, 1.75), (0.0, 0, 1.92)), (N, (0.25, -4.2, 1.7), (0.05, 0, 1.92))], 31, "s")


def bo_500(N):
    lad(N, "dia", ["cash", "dia", "frame"], ("frame", 24), dur=26)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=44, at=(X["dia"] - 0.86, -0.86), z=HT["dia"], look=lambda f: ((X["frame"], 0, 2.6 + 3.4 * ease((f - 26) / 26)), 0.95))
    P.blink([14, 60])
    track("top", S["lad"]["frame"][1], (0, 0, 2.3))
    cam([(1, (X["dia"] + 0.2, -11.5, 3.6), (X["dia"] + 1.6, 0, 3.0)), (N, (X["dia"] + 2.0, -11.0, 4.6), (X["dia"] + 3.2, 0, 4.3))], 31, "s")


def bo_empty(N):
    gallery(N, 18.0, False, 0.34)
    for k, (x, w, h, z) in enumerate(((-4.6, 1.15, 1.45, 2.25), (-1.35, 1.62, 2.01, 2.32), (2.1, 1.25, 1.55, 2.25), (5.2, 1.7, 1.25, 2.2))):
        f = frame(w, h, (x, -0.05, z), 0, None, None, back=None, t=0.20)
        torn(w, h, f, k + 2, 0.02)
        pic_light(x, z + h / 2 + 0.34, w, 34)
        for sx in (-1, 1):
            pass
    for x in (-3.0, 0.45, 3.75):
        sconce(x, 2.5, 12)
    # velvet rope and a lonely visitor
    br = G()
    pts = []
    for q in range(7):
        x = -6.0 + 2.0 * q
        lathe([(0.15, 0), (0.15, 0.02), (0.03, 0.05), (0.022, 0.10), (0.022, 0.90), (0.04, 0.93), (0.045, 0.97), (0.01, 1.0)], (x, -1.15, 0), br, n=28)
        if q < 6:
            tube([(x + 2.0 * t, -1.15, 0.90 - 0.75 * t * (1 - t)) for t in np.linspace(0, 1, 14)], 0.020, M("Rope", (0.45, 0.03, 0.06), 0.85), None, 10)
    P = Person("Man", "tshirt", fingers=0.3)
    P.mocap("77_02", 1, N + 2, start=8.0, face=182, at=(-1.05, -2.0), inplace=True, look=lambda f: ((-1.35 + 0.6 * math.sin(f / 16), 0, 2.25 + 0.3 * math.sin(f / 12)), 0.95))
    light("AREA", (0, -5.2, 3.8), 120, 3.0, (1.0, 0.90, 0.76), (-1, 0, 1.6))
    for k, x in enumerate((-4.6, -1.35, 2.1)):
        track(f"f{k}", (x, -0.1, 2.25))
    cam([(1, (-3.6, -5.6, 1.7), (-2.6, 0, 1.95)), (N, (0.1, -5.0, 1.75), (-0.5, 0, 1.98))], 30, "s")


SCENES = {"bo_cut": bo_cut, "bo_weird": bo_weird, "bo_door": bo_door, "bo_in": bo_in, "bo_tie": bo_tie, "bo_81": bo_81, "bo_500": bo_500, "bo_empty": bo_empty}
