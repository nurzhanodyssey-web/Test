"""Joan Ginther (tickets) and Maggie's step."""
from lad4 import *
from lad4 import _mat


def joan(**k):
    kw = dict(dict(top=(0.46, 0.18, 0.34), skirt=(0.20, 0.20, 0.27), hair=(0.62, 0.58, 0.54), hairdo="bob", glasses="round", long=0.085, look=dict(cheeks=0.35, jaw=-0.3, nose=0.0)), **k)
    return lady("Joan", **kw)


def jo_lad(N):
    """four winning tickets drop on the third step"""
    f1, f2 = fr("joan"), fr("four")
    lad4(N, "pan", hide=("ticket", "pan"), grow={"ticket": 2, "pan": 40})
    x0, z0 = X4["ticket"], H4["ticket"]
    P = joan()
    P.mocap("77_02", 1, N + 2, start=4.0, face=14, at=(x0 - 0.35, -0.62), z=z0, look=lambda f: ((x0 + 0.5, -1.0, z0 + 1.2), 0.8 * S2(f, f2, f2 + 10)))
    P.blink([20, 60, 100])
    showP(P, 16)
    for k in range(4):
        t = f2 + 6 * k
        r = empty((0, 0, 0), "T")
        pic(0.34, 0.68, "ticket.png", (0, 0, 0), (90, 0, 0), r, 0, 0.012)
        x = x0 + 0.02 + 0.30 * k
        anim(r, "location", lambda f, t=t, x=x, k=k: (x, -0.42 + 0.16 * (k % 2), z0 + 0.36 + (0 if f > t + 9 else 3.4 * (1 - max(0, (f - t) / 9) ** 2)) + 0.05 * math.exp(-max(0, f - t - 9) / 5) * abs(math.sin((f - t - 9) * 0.5)) * (f > t + 9)), 1, None)
        r.rotation_euler = (math.radians(-10), 0, math.radians(-10 + 6 * k))
        for o in r.children:
            show(o, max(1, t))
    track("joan", (x0 - 0.35, -0.62, z0 + 1.80))
    cam([(1, (x0 - 3.6, -8.2, 3.6), (x0 - 1.8, 0, 2.1)), (f1, (x0 - 0.7, -6.6, 3.3), (x0 + 0.1, 0, 2.8)), (N, (x0 + 0.4, -5.3, 3.3), (x0 + 0.12, 0, 3.0))], 32, "s")


def jo_zero(N):
    """1 followed by a whole street of digits; our man walks along them"""
    ladder(N, sun=(44, 0, -32))
    f1, f2, f3 = fr("one"), fr("septillion"), fr("zeros")
    red, gr = M("DigR", (0.86, 0.07, 0.08), 0.35, 0.5, coat=0.3), M("DigG", (0.20, 0.22, 0.27), 0.4, 0.4)
    D = "18" + "0" * 24
    ft = fr("four")
    for k in range(4):                                                      # first only four tickets
        r = empty((0, 0, 0), "T")
        pic(0.50, 1.0, "ticket.png", (0, 0, 0.5), (90, 0, 0), r, 0, 0.012)
        r.location = (0.55 + 0.62 * k, 0.05 * (k % 2), 0)
        r.rotation_euler.z = math.radians(-8 + 5 * k)
        anim(r, "scale", lambda f, t=ft - 4 + 4 * k: (max(0.001, ease((f - t) / 10, "back") if f > t else 0.001),) * 3, 1, None)
    text("1 in", (4.4, 0, 0), 1.75, gr, ext=0.18)
    for o in [q for q in bpy.data.objects if q.type == "FONT" or q.name.startswith("Txt")][-1:]:
        anim(o, "scale", lambda f: (max(0.001, ease((f - f1 + 12) / 10, "back") if f > f1 - 12 else 0.001),) * 3, 1, None)
    x = 7.6
    X = []
    for k, d in enumerate(D):
        if k > 1 and (len(D) - k) % 3 == 0:
            x += 0.42
        t = text(d, (x, 0, 0), 2.35, red if k < 2 else gr, ext=0.22, valign="BOTTOM_BASELINE")
        X.append(x)
        f0 = f1 - 6 + (k * 4 if k < 2 else 8 + (k - 2) * (f2 + 20 - f1) / 24)
        anim(t, "scale", lambda f, f0=f0: (max(0.001, ease((f - f0) / 9, "back") if f > f0 else 0.001),) * 3, 1, None)
        x += 1.36
    P = hero()

    def P_x(f):
        return -1.7 + 1.1 * f / 24
    P.mocap("104_19", 1, N + 2, start=0.2, face=90, at=(-1.7, -1.35), loop=None, speed=0.92, look=lambda f: ((P_x(f) + 3.0, 0.6, 1.5), 0.55))
    n = X[-1]
    cam([(1, (0.2, -5.8, 1.5), (0.4, 0, 1.1)), (f1 - 16, (1.0, -6.2, 1.6), (1.4, 0, 1.15)), (f1 + 16, (5.4, -8.6, 2.0), (6.4, 0, 1.3)), (int(f2) + 14, (17.0, -21.0, 6.0), (19.0, 0, 1.5)), (N, (n / 2 + 0.5, -41.0, 12.5), (n / 2 + 2.6, 0, 0.4))], 30, "s")


def _office(N):
    reset(N)
    world((0.62, 0.70, 0.80), (0.88, 0.86, 0.82), 0.42)
    box((14, 12, 0.1), (0, -1, -0.05), wood("OffF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.35, 0.3), 0)
    box((14, 0.1, 4), (0, 1.6, 2), M("OffW", (0.56, 0.62, 0.60), 0.85), 0)
    box((14, 0.14, 0.16), (0, 1.55, 0.08), M("OffS", (0.90, 0.89, 0.85), 0.5), 0.01)
    light("AREA", (-2.6, -2.4, 3.3), 210, 2.0, (1.0, 0.94, 0.84), (0, 0.6, 1.2))
    light("AREA", (2.8, -1.4, 2.8), 90, 1.8, (0.78, 0.88, 1.0), (0, 0.6, 1.2))


def _hatPhD(P):
    """graduation cap"""
    from cast import V3
    c, _e = P.hc()
    m = cloth_mat("CapB", (0.03, 0.03, 0.04), folds=0.05)
    P.spin([(0.098, 0.052), (0.103, 0.085), (0.092, 0.118), (0.004, 0.120)], "head", [m], c + V3(0, 0.012, 0.004), 48, 1.0, 1.16, name="cap0")
    b = box((0.27, 0.27, 0.010), (0, 0, 0), M("CapT", (0.03, 0.03, 0.04), 0.7), 0.003)
    return b


def jo_phd(N):
    """blackboard full of odds"""
    _office(N)
    blackboard((0.45, 1.46, 0), 0, 3.4, 1.6, "board.png")
    P = joan()
    f1 = fr("phd")
    P.mocap("18_08", 1, N + 2, start=4.0, face=12, at=(-1.05, 0.20), look=lambda f: ((-0.4, -4.0, 1.6), 0.6),
            ik={"L": lambda f: ((-0.52, 0.42, 1.56 + 0.02 * math.sin(f * 0.3)), S2(f, 2, 14), (0.75, 0.5, 0.35), (0.1, -0.8, -0.4))})
    P.curl(0.45, "L")
    P.blink([18, 44])
    e = empty((1.72, 0.95, 0), "Dip")
    pic(0.78, 0.567, "diploma.png", (0, 0, 0), (90, 0, 0), e, 0, 0.02)
    box((0.86, 0.02, 0.65), (0, 0.022, 0), wood("FrW", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10)), 0.008, parent=e)
    anim(e, "location", lambda f: (1.30, 0.72, 1.30 + 3.0 * (1 - ease((f - f1 + 6) / 14, "back"))) if f > f1 - 6 else (1.30, 0.72, 4.3), 1, None)
    e.rotation_euler = (math.radians(-4), 0, math.radians(-8))
    cam([(1, (0.5, -4.6, 1.6), (0.10, 0.5, 1.45)), (N, (0.2, -3.7, 1.55), (0.05, 0.5, 1.42))], 32, "s")


def jo_80k(N):
    """four tickets ... no: a mountain"""
    ladder(N, sun=(46, 0, -36))
    f1 = fr("eighty")
    f0 = fr("newspaper") if fr("newspaper") != int(N * 0.5) else 54
    P = joan()
    P.mocap("77_02", 1, N + 2, start=7.0, face=16, at=(-1.55, -0.9), look=lambda f: ((1.4, 0.4, 1.0 + 1.9 * S2(f, f0, f1)), 0.85))
    P.blink([20, 70, 112])
    e = empty((-0.45, -0.95, 0), "Four")
    for k in range(4):
        r = pic(0.20, 0.40, "ticket.png", (0.27 * k, 0, 0.215), (80, 0, -8 + 5 * k), e, 0, 0.006)  # noqa: F841
    rnd = random.Random(8)
    G_ = empty((0, 0, 0), "Heap")
    n = 0
    for ix in range(9):
        for iy in range(6):
            x, y = 0.75 + 0.48 * ix, 0.3 + 0.52 * iy
            q = max(0.0, 1 - ((ix - 4) / 4.9) ** 2 - ((iy - 2.4) / 3.6) ** 2)
            h = 0.15 + 3.5 * q ** 0.9 * rnd.uniform(0.80, 1.05)
            m = int(h / 0.0125)
            t = tickets((x + rnd.uniform(-0.04, 0.04), y + rnd.uniform(-0.04, 0.04), 0.0), 7, rnd.uniform(-9, 9), G_, n, w=0.42, h=0.46)
            for o in list(t.children):
                if o.name.startswith("Tickets"):
                    o.location.z = h
                    top = o
                else:
                    bpy.data.objects.remove(o)
            box((0.415, 0.455, h), (0, 0, h / 2), _tkside(), 0, parent=t)
            a = f0 + 1.1 * n * (f1 + 6 - f0) / 60 + rnd.uniform(-2, 2)
            anim(t, "scale", lambda f, a=a: (1, 1, max(0.001, ease((f - a) / 14, "s"))), 1, None)
            n += 1
    for k in range(70):                                                     # loose ones flutter down
        a, x, y = rnd.uniform(f0, f1 + 26), rnd.uniform(0.3, 5.2), rnd.uniform(-0.4, 3.0)
        o = pic(0.16, 0.32, "ticket.png", (0, 0, 0))
        ph = rnd.uniform(0, 6)
        z1 = rnd.uniform(2.0, 4.0)
        anim(o, "location", lambda f, a=a, x=x, y=y, ph=ph: (x + 0.25 * math.sin(f * 0.13 + ph), y, max(0.02, 6.5 - 0.10 * (f - a))) if f > a else (x, y, -5), 1, None)
        anim(o, "rotation_euler", lambda f, ph=ph: (0.9 * math.sin(f * 0.17 + ph), 0.8 * math.sin(f * 0.11 + ph), f * 0.05 + ph), 1, None)
    track("heap", (2.7, 0.8, 3.75))
    track("four", (-0.045, -0.95, 0.52))
    cam([(1, (-0.9, -4.6, 1.5), (-0.55, 0, 0.95)), (f0, (-0.5, -4.9, 1.6), (-0.3, 0, 1.0)), (f1 + 4, (1.6, -9.6, 2.8), (1.35, 0, 1.9)), (N, (2.0, -9.9, 2.9), (1.5, 0, 1.95))], 32, "s")


def _tkside():
    def mk():
        m = noise_mat("TkSide", (0.74, 0.70, 0.62), (0.97, 0.95, 0.90), 3, 0.85, 0.1)
        nt = m.node_tree
        no = next(n for n in nt.nodes if n.type == "TEX_NOISE")
        mp = nt.nodes.new("ShaderNodeMapping")
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp.inputs["Scale"].default_value = (0.4, 0.4, 60)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], no.inputs["Vector"])
        return m
    return _mat("TkSide", mk)


def mg_lad(N):
    """a coffin on the fifth step; our man knocks, something knocks back"""
    f1, f2 = fr("nobody"), fr("maggie")
    lad4(N, "ship", hide=("coffin", "ship", "pan"), grow={"coffin": 2, "ship": 40})
    x0, z0 = X4["coffin"], H4["coffin"]
    w = wood("Trest", (0.36, 0.21, 0.11), (0.54, 0.34, 0.19))
    for x in (-0.55, 0.55):
        box((0.07, 0.66, 0.06), (x0 + x + 0.25, 0.25, z0 + 0.62), w, 0.006)
        for sy in (-1, 1):
            box((0.05, 0.05, 0.62), (x0 + x + 0.25, 0.25 + 0.27 * sy, z0 + 0.30), w, 0.004)
    r, lid = coffin3((x0 + 0.25, 0.25, z0 + 0.65), 0, 0.98)
    k1, k2 = f1 + 4, f2 + 6
    J = lambda f: sum(math.exp(-(f - a) / 2.2) * (f >= a) for a in (k2, k2 + 6, k2 + 12))  # noqa: E731
    anim(lid, "location", lambda f: (0, 0, 0.44 + 0.07 * J(f)), 1, None)
    anim(lid, "rotation_euler", lambda f: (0.05 * J(f), -0.04 * J(f), 0), 1, None)
    anim(r, "location", lambda f: (x0 + 0.25 + 0.015 * J(f) * math.sin(f * 2.1), 0.25, z0 + 0.65), 1, None)
    P = hero()
    kn = lambda f: sum(math.sin(math.pi * (f - a) / 5) for a in (k1, k1 + 6, k1 + 12) if 0 <= f - a <= 5)  # noqa: E731
    back = lambda f: S2(f, k2 + 1, k2 + 9)  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=3.0, face=38, at=(x0 - 0.52, -0.62), z=z0,
            ik={"R": lambda f: (lerp((x0 - 0.12, -0.10, z0 + 1.30 + 0.08 * (1 - kn(f))), (x0 - 0.62, -0.95, z0 + 1.36), back(f)), S2(f, k1 - 16, k1 - 3), lerp((0.4, 0.55, -0.72), (0.05, -0.2, 1.0), back(f)), lerp((0.2, -0.5, -0.8), (0.9, -0.4, 0.0), back(f))),
                "L": lambda f: ((x0 - 0.18, -0.86, z0 + 1.34), back(f), (-0.05, -0.15, 1.0), (-0.8, -0.5, 0.0))},
            look=lambda f: ((x0 + 0.1, 0.25, z0 + 1.0), 0.8))
    P.curl(0.75, "R")
    showP(P, 14)
    x, y, z = P.ob.location
    anim(P.ob, "location", lambda f: (x - 0.34 * back(f), y - 0.10 * back(f), z + 0.05 * math.sin(math.pi * min(1, max(0, (f - k2) / 8)))), 1, None)
    track("cof", (x0 + 0.3, 0.2, z0 + 1.7))
    cam([(1, (x0 - 3.4, -8.4, 5.0), (x0 - 1.6, 0, 3.6)), (f1, (x0 + 0.2, -5.6, 5.1), (x0 + 0.05, 0, 4.62)), (N, (x0 + 0.35, -4.7, 5.0), (x0 + 0.05, 0, 4.72))], 32, "s")


SCENES = {k: globals()[k] for k in ("jo_lad", "jo_zero", "jo_phd", "jo_80k", "mg_lad")}
