"""Golden blood: Geneva, inside a vessel, the bag, nine donors, the careful life"""
from x6 import *  # noqa: F401,F403
from x6 import S, T, Quaternion, Vector, bpy, box, bright, cyl, ease, emit6, empty, fly, goldm, hide, ink, k6, key, kit3, light, mat6, math, mesh, np, number, popin, popout, pr4, pr5, random, scene, setup, sphere, track, tube, vis  # noqa: F401
from p6 import bighead, dust, germ, glass6, hopseg, island, kid, medic, path, perform, say, swissflag, letters, vial  # noqa: F401
import k5
import pr2
import x6

GENEVA = (6.14, 46.2)
K = 4.0


def geo(lon, lat, k=K, c=GENEVA):
    return (lon - c[0]) * math.cos(math.radians(c[1])) * k, (lat - c[1]) * k


def europe(k=K, h=0.5):
    """the map lies on the floor as a puzzle of plates"""
    A = {(0.78, 0.84, 0.90): ["France", "Austria", "Denmark", "Slovakia", "Ireland"], (0.86, 0.89, 0.92): ["Germany", "Spain", "Hungary", "Croatia"],
         (0.70, 0.78, 0.86): ["Italy", "Belgium", "Poland", "Portugal", "Slovenia"], (0.82, 0.85, 0.88): ["Netherlands", "Czechia", "United Kingdom", "Luxembourg"]}
    for c, n in A.items():
        pr2.relief(n, GENEVA[0], GENEVA[1], k, h, mat6(f"Land{c}", c, 0.6, 0.3), bevel=0.07)
    return pr2.relief(["Switzerland"], GENEVA[0], GENEVA[1], k, h + 0.35, mat6("Swiss", (0.86, 0.10, 0.10), 0.45, 0.4, coat=0.3), bevel=0.09)


def canalhouse(loc, w, n, col, seed=1, s=1.0, parent=None):
    """narrow Amsterdam house with a stepped gable, n floors"""
    e = empty(loc, "Canal", parent)
    e.scale = (s,) * 3
    m, wh, gl = mat6(f"Ch{col}", col, 0.8, 0.2), mat6("ChW", (0.95, 0.94, 0.90), 0.6), mat6("ChG", (0.14, 0.20, 0.28), 0.1, 0.6)
    fh = 0.82
    H = n * fh + 0.25
    box((w, 1.6, H), (0, 0, H / 2), m, 0.01, parent=e)
    st = 4
    for i in range(st):
        ww = w * (1 - (i + 0.7) / (st + 0.5))
        box((ww, 0.3, 0.24), (0, -0.65, H + 0.12 + 0.24 * i), m, 0.01, parent=e)
        box((ww + 0.05, 0.34, 0.045), (0, -0.65, H + 0.24 + 0.24 * i), wh, 0.005, parent=e)
    box((w * 0.9, 1.3, 0.1), (0, 0.15, H + 0.05), mat6("ChR", (0.30, 0.16, 0.12), 0.8), 0.01, parent=e)
    for f in range(n):
        for x in ((-0.28, 0.28) if f else (0.28,)):
            box((w * 0.30, 0.06, 0.52), (x * w * 0.9, -0.80, 0.50 + f * fh), wh, 0.006, parent=e)
            box((w * 0.24, 0.07, 0.44), (x * w * 0.9, -0.805, 0.50 + f * fh), gl, 0, parent=e)
            box((w * 0.02, 0.075, 0.44), (x * w * 0.9, -0.81, 0.50 + f * fh), wh, 0, parent=e)
    box((w * 0.28, 0.07, 0.66), (-0.27 * w * 0.9, -0.80, 0.36), mat6("ChD", (0.08, 0.26, 0.20), 0.4), 0.01, parent=e)
    return e


def windmill(loc, s, N, parent=None):
    e = empty(loc, "Mill", parent)
    e.scale = (s,) * 3
    kit3.lathe([(0.85, 0), (0.50, 2.3), (0.46, 2.4), (0.001, 2.4)], (0, 0, 0), mat6("MillB", (0.50, 0.27, 0.19), 0.85), (0, 0, 0), e, 8)
    kit3.lathe([(0.56, 2.38), (0.50, 2.65), (0.30, 2.95), (0.001, 3.05)], (0, 0, 0), mat6("MillC", (0.20, 0.17, 0.16), 0.8), (0, 0, 0), e, 32)
    a = empty((0, -0.72, 2.66), "Sails", e)
    cyl(0.07, 0.5, (0, 0.1, 0), mat6("MillC", (0.2, 0.17, 0.16), 0.8), (90, 0, 0), a, 16)
    w = mat6("MillW", (0.93, 0.91, 0.86), 0.7)
    for i in range(4):
        b = empty((0, 0, 0), "Sail", a)
        b.rotation_euler.y = math.radians(90 * i)
        box((0.07, 0.05, 1.85), (0, 0, 0.92), w, 0.006, parent=b)
        for j in range(8):
            box((0.40, 0.02, 0.025), (0.22, 0, 0.42 + 0.19 * j), w, 0, parent=b)
        box((0.025, 0.02, 1.40), (0.42, 0, 1.10), w, 0, parent=b)
    track(a, lambda f: dict(rot=(0, f * 2.2, 0)))
    return e


def arc(P, Q, h):
    return lambda u: (P[0] + (Q[0] - P[0]) * u, P[1] + (Q[1] - P[1]) * u, P[2] + (Q[2] - P[2]) * u + 4 * h * u * (1 - u))


@scene("b1")
def b1(N):
    setup(N)
    bright(sun=(46, 0, -34), energy=2.7)
    boy, test, miss, ams, par, every, noth = T("A ten-year-old"), T("They test"), T("something's"), T("Amsterdam"), T("Paris"), T("And everybody"), T("Nothing")
    swiss = europe()
    key(swiss, "scale", [(1, (1, 1, 0.55), "LINEAR"), (T("Switzerland") - 3, (1, 1, 0.55), "BACK_OUT"), (T("Switzerland") + 8, (1, 1, 1))])
    Z = 0.5
    # ---- the hospital stands on the map in Geneva
    G = empty((0, 0, 0.86), "Geneva")
    til = pr2.checker("WardT", (0.90, 0.93, 0.93), (0.74, 0.83, 0.84), 0.55, 0.2, 0)
    island(6.4, 4.8, (0, 0, 0), 0.16, parent=G, tiles=til)
    F = 0.17
    wl, wn = mat6("WardW6", (0.83, 0.90, 0.89), 0.8), mat6("WardN6", (0.25, 0.55, 0.54), 0.6)
    box((6.2, 0.14, 3.0), (0, 2.25, F + 1.5), wl, 0.02, parent=G)
    box((6.2, 0.05, 0.12), (0, 2.16, F + 1.05), wn, 0, parent=G)
    box((0.14, 4.5, 3.0), (-3.05, 0.05, F + 1.5), wl, 0.02, parent=G)
    box((0.05, 4.4, 0.12), (-2.96, 0.05, F + 1.05), wn, 0, parent=G)
    box((1.7, 0.1, 1.4), (-1.5, 2.17, F + 1.95), mat6("WinF6", (0.96, 0.96, 0.95), 0.5), 0.02, parent=G)
    box((1.5, 0.12, 1.2), (-1.5, 2.165, F + 1.95), emit6("WinS6", (0.72, 0.87, 1.0), 1.15), 0, parent=G)
    box((0.06, 0.13, 1.2), (-1.5, 2.16, F + 1.95), mat6("WinF6", (0.96, 0.96, 0.95), 0.5), 0, parent=G)
    pr5.bed((1.75, 0.95, F), 0, G, 22)
    pr5.ecg((2.75, 1.6, F), -20, G)
    say("HOSPITAL", (0, 2.2, F + 3.12), 0.62, wn, parent=G, depth=0.16)
    key(G, "scale", [(1, (1, 1, 0.001), "LINEAR"), (boy - 16, (1, 1, 0.001), "BACK_OUT"), (boy - 3, (1, 1, 1))])
    hide(G, boy - 16)
    fl = swissflag((3.6, -1.9, 0.85), 3.3, 1.15, N)
    hide(fl, boy - 8)
    g = 0.86 + F
    tom = kid("Tom")
    w0, w1 = boy - 2, boy + 66
    way = path([(w0, (-4.6, -3.6, g)), (w1, (0.05, -0.55, g))])
    perform(tom, N, [(0, "104_19", 1.5, 1.0, 57), (w1 + 2, "77_02", 4.0, 1, 24)], way, lambda f: ((0.9, 0.3, g + 1.45), 0.7) if f < miss + 26 else ((0.4, -4, g + 1.0), 0.7),
            R=[(1, "down"), (w1 + 6, "down"), (w1 + 18, "lips"), (w1 + 40, "lips"), (w1 + 52, "down")], gs=0.76)
    k5_hide(tom, boy - 3)
    for i in range(3):
        a = i * 2.1
        ge = germ((0, 0, 0), 0.085, i + 1, N=N)
        track(ge, lambda f, a=a: dict(loc=tuple(Vector(way(f)) + Vector((0.50 * math.cos(f * 0.07 + a), 0.50 * math.sin(f * 0.07 + a) - 0.05, 1.62 + 0.10 * math.sin(f * 0.15 + 2 * a)))), rot=(0, 12 * math.sin(f * 0.2 + a), 10 * math.sin(f * 0.13))))
        popin(ge, T("infection") - 4 + 4 * i, 1.0, 7)
        popout(ge, test - 4 + 3 * i, 6)
    doc = medic("Doc")
    tk = test + 10
    perform(doc, N, [(0, "77_02", 6.0, 1, -42)], (1.05, 0.25, g), lambda f: (tuple(Vector(way(f)) + Vector((0, 0, 1.25))), 0.8) if f < test - 6 else ((0.45, -0.75, g + 1.45), 0.8),
            R=[(1, "down"), (w1 - 20, "down"), (w1 - 6, "low"), (test - 10, "low"), (test + 4, ((0.06, 0.52, 1.34), 1.0, (-0.2, 0.55, 0.8), (-1.0, 0.1, 0.1)))])
    k5_hide(doc, boy - 12)
    # ---- the tube of blood
    hp = Vector((0.67, -0.24, g + 1.27))
    va = vial((0, 0, 0), 0.34)
    P0, P1, P2 = Vector((0.10, -1.45, g + 1.05)), Vector((*geo(4.9, 52.37), 0)), Vector((*geo(2.35, 48.86), 0))
    L1, L2 = P1 + Vector((0, -3.2, Z + 0.25)), P2 + Vector((3.2, -2.6, Z + 0.25))
    f1, a1, f2, a2 = miss + 38, ams + 6, ams + 20, par + 5
    A1, A2 = arc(P0, L1, 7.0), arc(L1, L2, 5.5)

    def tb(f):
        s = 0.34
        if f < tk:
            p, r = hp, (0, 0, 0)
        elif f < f1:
            u = ease((f - tk) / 16, "s")
            p, r = hp.lerp(P0, u), (0, 10 * math.sin(f * 0.13) * u, f * 1.2 * u)
            s = 0.34 + 0.72 * u
        elif f < a1:
            u = ease((f - f1) / (a1 - f1), "s")
            p, r, s = Vector(A1(u)), (-62 * math.sin(math.pi * u), 0, f * 1.2 + 360 * u), 1.06 + 0.9 * u
        elif f < f2:
            p, r, s = L1, (0, 0, f * 1.2), 1.96
        elif f < a2:
            u = ease((f - f2) / (a2 - f2), "s")
            p, r, s = Vector(A2(u)), (0, -62 * math.sin(math.pi * u), f * 1.2 + 360 * u), 1.96
        else:
            p, r, s = L2, (0, 0, f * 1.2), 1.96
        return dict(loc=tuple(p), rot=r, scale=s)
    track(va, tb)
    hide(va, test - 2)
    dm = goldm()
    for A, fa, fb, n in ((A1, f1, a1, 26), (A2, f2, a2, 18)):
        for i in range(1, n):
            o = sphere(0.10, A(i / n), dm, seg=14)
            popin(o, fa + (fb - fa) * np.interp(i / n, [ease(x, "s") for x in np.linspace(0, 1, 60)], np.linspace(0, 1, 60)) + 1, 1.0, 5)
    qs = []
    q = number("?", (P0.x + 0.62, P0.y + 0.05, P0.z + 0.28), 0.62, goldm())
    popin(q, miss + 2)
    popout(q, f1 - 6)
    # ---- Amsterdam, Paris
    am = empty((P1.x, P1.y, Z), "Ams")
    x = -3.6
    for i, (w, n, c) in enumerate(((1.25, 3, (0.48, 0.20, 0.15)), (1.1, 4, (0.20, 0.27, 0.34)), (1.35, 3, (0.72, 0.49, 0.26)), (1.15, 4, (0.56, 0.24, 0.20)), (1.3, 3, (0.30, 0.38, 0.33)))):
        canalhouse((x + w / 2, 0.8, 0), w, n, c, i, 1.25, am)
        x += w * 1.25 + 0.04
    windmill((5.3, 1.2, 0), 1.45, N, am)
    say("AMSTERDAM", (0.4, -5.1, 0), 0.95, ink(), parent=am, depth=0.14)
    pa = empty((P2.x, P2.y, Z), "Par")
    k5.eiffel((0, 0.5, 0), 11.0, pa)
    say("PARIS", (0.2, -4.6, 0), 0.95, ink(), parent=pa, depth=0.14)
    for o, f in ((am, f1 + 2), (pa, f2 + 2)):
        key(o, "scale", [(1, (1, 1, 0.001), "LINEAR"), (f, (1, 1, 0.001), "BACK_OUT"), (f + 14, (1, 1, 1))])
        hide(o, f)
    gl = say("GENEVA", (-0.2, -3.35, 0.86), 0.62, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.12)
    popin(gl, 5)
    # ---- the same answer everywhere
    for i, (p, h) in enumerate(((Vector((0.2, 1.9, 5.1)), 2.6), (L1 + Vector((2.9, -0.3, 0.2)), 2.7), (L2 + Vector((2.9, -0.3, 0.2)), 2.7))):
        f = (every + 10, a1 + 2, a2 + 2)[i]
        o = number("?", tuple(p), h, goldm())
        popin(o, f)
        popout(o, noth - 3, 4)
        z = number("0", tuple(p), h * 1.15, ink())
        popin(z, noth + 1 + i * 2)
        qs.append(o)
    m1 = (L1 + L2) * 0.5
    fly(1, N + 1, [
        (1, (-4.0, -34.0, 52.0), (-1.0, 2.0, 0), 30, 60, 16),
        (20, (-2.0, -22.0, 22.0), (0.2, 0.0, 0.5), 30, 31, 12),
        (boy - 2, (-0.6, -11.6, 6.2), (0.1, 0.2, 1.8), 30, 12.6, 9),
        (w1 - 8, (-1.3, -7.7, 3.5), (0.25, 0.1, 1.75), 32, 7.6, 6),
        (w1 + 26, (-1.2, -5.2, 2.7), (0.35, -0.2, 2.0), 34, 5.0, 5),
        (test + 6, (-0.5, -4.3, 2.45), (0.45, -0.5, 2.15), 36, 3.8, 5),
        (miss + 6, (0.15, -4.35, 2.45), (0.28, -1.45, 2.55), 38, 2.95, 5),
        (f1 - 4, (0.4, -4.6, 2.55), (0.26, -1.4, 2.55), 38, 3.2, 5),
        (f1 + 14, (3.2, -6.0, 9.0), (-1.6, 10.0, 7.0), 30, 15, 9),
        (a1 + 1, (3.4, L1.y - 11.5, 5.2), (L1.x + 0.5, L1.y + 1.0, 2.1), 31, 12, 8),
        (f2 - 1, (2.6, L1.y - 11.3, 5.2), (L1.x + 0.4, L1.y + 1.0, 2.1), 31, 12, 8),
        (a2 + 1, (L2.x + 4.6, L2.y - 11.8, 4.6), (L2.x - 1.0, L2.y + 1.2, 3.1), 31, 12, 8),
        (every - 6, (L2.x + 4.6, L2.y - 12.6, 5.6), (L2.x - 0.6, L2.y + 1.2, 3.1), 30, 12, 8),
        (every + 34, (3.0, -25.0, 17.0), (-3.0, 7.5, 1.0), 29, 36, 11),
        (N, (1.0, -28.0, 19.5), (-3.0, 8.0, 0.5), 29, 40, 11),
    ], smooth=4.5, full=[(1, boy + 2), (f1 - 2, a1 + 6), (f2 - 2, a2 + 6), (noth - 2, noth + 8)])


def k5_hide(P, f0=None, f1=None):
    x6.hideP(P, f0, f1)


# ------------------------------------------------------------------ inside a vessel
def cellz(r):
    return 0.5 * np.sqrt(np.maximum(0, 1 - r * r)) * (0.207161 + 2.002558 * r * r - 1.122762 * r ** 4) * 1.02


def cellmesh(name="Cell", mat=None, n=72):
    r = np.sin(np.linspace(0, math.pi / 2, 26))
    prof = [(max(a, 0.0005), -b) for a, b in zip(r, cellz(r))] + [(max(a, 0.0005), b) for a, b in zip(r[::-1][1:], cellz(r[::-1][1:]))]
    o = kit3.lathe(prof, (0, 0, 0), mat, (0, 0, 0), None, n)
    o.name = name
    return o


def oncell(k, n, seed=0):
    """point k of n evenly spread over the disc: (position, normal)"""
    u = (k + 0.5) / n
    side = 1 if k % 2 else -1
    r = math.sqrt(u) * 0.97
    a = k * 2.39996 + seed
    e = 1e-3
    d = (cellz(min(0.9995, r + e)) - cellz(r - e)) / (2 * e)
    nz = Vector((-d * math.cos(a), -d * math.sin(a), 1)).normalized()
    nz.z *= side
    return Vector((r * math.cos(a), r * math.sin(a), side * float(cellz(r)))), nz


@scene("b2")
def b2(N):
    setup(N, bounces=(6, 3, 3, 6, 16))
    fam, rh, main, minus, allm, until, could, born = T("There's a"), T("Rh"), T("If the main"), T("minus"), T("Thomas is"), T("Until"), T("couldn't"), T("born")
    kit3.world((0.35, 0.06, 0.07), (0.55, 0.14, 0.12), 0.16, (1.0, 0.6, 0.55))
    # ---- the vessel
    R0, n, m = 6.4, 96, 220
    ys = np.linspace(-46, 230, m)
    V, F = [], []
    for i, y in enumerate(ys):
        for j in range(n):
            a = 2 * math.pi * j / n
            r = R0 * (1 + 0.05 * math.sin(a * 5 + y * 0.21) + 0.04 * math.sin(a * 3 - y * 0.34) + 0.025 * math.sin(a * 11 + y * 0.9) + 0.05 * math.sin(y * 0.55))
            V.append((r * math.cos(a), y, r * math.sin(a)))
    for i in range(m - 1):
        for j in range(n):
            q, k = i * n + j, i * n + (j + 1) % n
            F.append((q, q + n, k + n, k))
    wall = kit3.noise_mat("Vessel6", (0.36, 0.045, 0.055), (0.74, 0.20, 0.18), 0.55, 0.34, 0.45, 0.5, 4, dist=0.12)
    b = next(x for x in wall.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value = (0.55, 0.035, 0.03, 1)
    b.inputs["Emission Strength"].default_value = 0.05
    mesh("Vessel", V, F, wall)
    sphere(7.5, (0, 232, 0), emit6("End6", (1.0, 0.78, 0.66), 3.5), seg=32)
    for y in (-16, 2, 20, 40, 62, 86, 112, 140, 170, 200):
        q = light("AREA", (1.5, y, 5.3), 900, 3.0, (1.0, 0.86, 0.78), (0, y + 2, 0))
        q.visible_camera = False
        q = light("POINT", (-4.0, y + 8, -3.0), 220, 1.0, (1.0, 0.55, 0.45))
        q.visible_camera = False
    # ---- everybody else
    red = flat_red("RedCell", (0.70, 0.030, 0.035))
    cols = [(0.15, 0.45, 0.95), (0.20, 0.72, 0.34), (0.62, 0.30, 0.85), (0.95, 0.95, 0.95)]
    mk = [mat6(f"Mk{i}", c, 0.3, 0.5, coat=0.5) for i, c in enumerate(cols)]
    gold = mat6("MkG", (1.0, 0.66, 0.08), 0.25, 0.6, metal=0.3, coat=0.5)
    bb = next(x for x in gold.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    bb.inputs["Emission Color"].default_value = (1.0, 0.42, 0.02, 1)
    for f, v in ((1, 0.05), (rh - 6, 0.05), (rh, 1.6), (rh + 14, 0.45)):
        bb.inputs["Emission Strength"].default_value = v
        bb.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    tpl = cellmesh("CellT", red, 48)
    VV, FF, IX = [tuple(v.co) for v in tpl.data.vertices], [tuple(p.vertices) for p in tpl.data.polygons], [0] * len(tpl.data.polygons)
    for k in range(46):
        p, nn = oncell(k, 46, 0.4)
        rr = 0.060
        o0 = len(VV)
        for i in range(7):
            for j in range(10):
                th, ph = math.pi * i / 6, 2 * math.pi * j / 10
                VV.append(tuple(p + nn * 0.05 + Vector((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))) * rr))
        for i in range(6):
            for j in range(10):
                FF.append((o0 + i * 10 + j, o0 + (i + 1) * 10 + j, o0 + (i + 1) * 10 + (j + 1) % 10, o0 + i * 10 + (j + 1) % 10))
                IX.append(1 + k % 5)
    tpl.hide_render = True
    ot = mesh("CellM", VV, FF, red, mats=[red, *mk, gold], idx=IX)
    me = ot.data
    ot.hide_render = True
    g = random.Random(5)
    for i in range(120):
        while True:
            a, r = g.uniform(0, 6.283), g.uniform(2.7, 5.3)
            y = g.uniform(-30, 190)
            x, z = r * math.cos(a), r * math.sin(a)
            if not (r < 3.6 and -16 < y < 12):
                break
        o = link_(bpy.data.objects.new("RC", me))
        s = g.uniform(0.62, 0.95)
        o.scale = (s,) * 3
        v, w = g.uniform(0.05, 0.12), [g.uniform(-1.3, 1.3) for _ in range(3)]
        r0 = [g.uniform(0, 360) for _ in range(3)]
        track(o, lambda f, x=x, y=y, z=z, v=v, w=w, r0=r0: dict(loc=(x, y + v * f, z), rot=tuple(r0[q] + w[q] * f for q in range(3))))
    # ---- the cell we look at
    H = empty((0, 0, 0), "HeroCell")
    hm = flat_red("RedHero", (0.74, 0.030, 0.035))
    nt = hm.node_tree
    b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED")
    for f, c, e in ((1, (0.74, 0.030, 0.035), 0.0), (allm + 26, (0.74, 0.030, 0.035), 0.0), (allm + 48, (1.0, 0.68, 0.10), 0.10)):
        b.inputs["Base Color"].default_value = (*srgb6(c), 1)
        b.inputs["Base Color"].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Color"].default_value = (1.0, 0.50, 0.05, 1)
        b.inputs["Emission Strength"].default_value = e
        b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    hc = cellmesh("Hero", hm, 128)
    hc.parent = H
    SC = 2.0
    VEL = 0.72
    fl = lambda f: 0.0 if f < until - 14 else VEL / 80 * (f - until + 14) ** 2 if f < until + 26 else VEL * 20 + VEL * (f - until - 26)   # noqa: E731
    hit = round(born + 2)
    nm = 64
    dk = min((k for k in range(nm) if k % 2), key=lambda k: abs(oncell(k, nm)[0].length - 0.55))
    th = math.atan2(oncell(dk, nm)[0].y, oncell(dk, nm)[0].x)
    face = Vector((0, 0, 1)).rotation_difference(Vector((0.34, -0.80, 0.50)))
    up0 = face.inverted() @ Vector((1.0, 0, 0.35))                               # this side of the disc is to the right on the screen
    a0 = math.atan2(up0.y, up0.x) - th

    def pose(f):
        k = ease((f - until + 14) / 40, "s")
        spin = a0 + math.radians(0.55 * (min(f, allm) - main - 14)) + math.radians(1.1 * max(0, f - allm))
        wob = Quaternion((1, 0, 0), math.radians(5 * math.sin(f * 0.043))) @ Quaternion((0, 0, 1), math.radians(7 * math.sin(f * 0.031)))
        tum = Quaternion((1, 0, 0), math.radians(-1.5 * max(0, f - until) * k))
        return tum @ wob @ face @ Quaternion((0, 0, 1), spin)
    H.rotation_mode = "QUATERNION"
    fs = list(range(0, N + 3))
    Q_ = [pose(f) for f in fs]
    for i in range(1, len(Q_)):
        if Q_[i].dot(Q_[i - 1]) < 0:
            Q_[i].negate()
    x6.curves(H, "location", fs, [(0.10 * math.sin(f * 0.05), fl(f), 0.12 * math.sin(f * 0.063)) for f in fs])
    x6.curves(H, "rotation_quaternion", fs, [tuple(q) for q in Q_])
    H.scale = (SC,) * 3
    typ = [i % 4 for i in range(nm)]
    random.Random(8).shuffle(typ)
    for k in range(nm):
        p, nn = oncell(k, nm)
        isr = k == dk or typ[k] == 1
        rr = 0.115 if k == dk else 0.066 if isr else 0.052
        e = empty(tuple(p), "Mk", H)
        e.rotation_euler = nn.to_track_quat("Z", "Y").to_euler()
        ma = gold if isr else mk[(typ[k] + k // 9) % 4]
        cyl(rr * 0.30, rr * 1.3, (0, 0, rr * 0.5), ma, parent=e, n=12)
        t = (k * 7 // 3) % 3
        if k == dk:
            pr_ = [(0.001, 0), (rr * 0.9, rr * 0.55), (rr * 1.05, rr * 1.1), (rr * 0.65, rr * 1.75), (0.001, rr * 1.9)]
            kit3.lathe(pr_, (0, 0, rr * 0.7), ma, (0, 0, 0), e, 8)
        elif isr:
            kit3.lathe([(0.001, 0), (rr, rr * 0.5), (rr, rr * 1.0), (0.001, rr * 1.5)], (0, 0, rr * 0.6), ma, (0, 0, 0), e, 6)
        elif t == 0:
            sphere(rr, (0, 0, rr * 1.5), ma, e, 18)
        elif t == 1:
            box((rr * 1.6,) * 3, (0, 0, rr * 1.6), ma, rr * 0.25, parent=e)
        else:
            kit3.lathe([(rr * 0.4, 0), (rr * 1.1, rr * 0.9), (rr * 1.1, rr * 1.1), (0.001, rr * 1.2)], (0, 0, rr * 0.7), ma, (0, 0, 0), e, 20)
        # when it lets go
        f = main + 22 if k == dk else allm + 8 + 0.62 * (k * 37 % nm) if isr else None
        if f:
            f = round(f)
            d = nn * (1.9 if k == dk else 1.3)
            key(e, "location", [(f, tuple(p), "QUAD_OUT"), (f + (34 if k == dk else 22), tuple(p + d))])
            key(e, "scale", [(f, (1, 1, 1), "BACK_IN"), (f + (40 if k == dk else 22), (0.001,) * 3)])
            hide(e, None, f + (40 if k == dk else 22))
        else:
            f = round(until - 16 + 0.3 * k)
            key(e, "scale", [(f, (1, 1, 1), "QUAD_IN"), (f + 14, (0.001,) * 3)])
            hide(e, None, f + 14)
    # ---- Rh, the minus
    wh = mat6("TxtW", (0.97, 0.97, 0.96), 0.3, 0.5, coat=0.5)
    b = next(x for x in wh.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = (1, 1, 1, 1), 0.35
    o = number("Rh", (2.75, -0.6, 0.35), 1.15, wh, 0.14)
    popin(o, rh - 2)
    popout(o, main + 6)
    Q = empty((2.75, -0.4, -0.55), "Type")
    o = number("A", (-0.42, 0, 0), 1.25, wh, 0.16)
    o.parent = Q
    bar = (0.52, 0.17, 0.17)
    box(bar, (0.46, 0, 0.62), wh, 0.03, parent=Q)
    vb = box((0.17, 0.175, 0.52), (0.46, 0, 0.62), wh, 0.03, parent=Q)
    fm = round(minus - 2)
    key(vb, "location", [(fm, (0.46, 0, 0.62), "QUAD_OUT"), (fm + 9, (0.72, -0.5, 1.25), "QUAD_IN"), (fm + 26, (1.25, -1.2, -3.2))])
    key(vb, "rotation_euler", [(fm, (0, 0, 0), "LINEAR"), (fm + 26, (2.0, 3.4, 1.0))])
    popin(Q, main + 34)
    popout(Q, allm - 4)
    # ---- nineteen sixty-one
    y61 = fl(T("1961") + 44)
    o = number("1961", (0.3, y61, 1.55), 2.5, wh, 0.35)
    popin(o, T("1961") - 5)
    YB = fl(hit) + 0.8
    L = letters("IMPOSSIBLE", (0, YB, -0.62), 1.36, wh, 0.3)
    for i, o in enumerate(L):
        x, y, z = o.location
        popin(o, could - 34 + i, dur=7)
        q = random.Random(i + 3)
        dx = (x + 0.3) * 0.75 + q.uniform(-0.8, 0.8)
        key(o, "location", [(hit, (x, y, z), "QUAD_OUT"), (hit + 40, (x + dx * 1.6, y + 16 + q.uniform(-4, 7), z + q.uniform(-2.5, 3.5)))])
        key(o, "rotation_euler", [(hit, (math.pi / 2, 0, 0), "LINEAR"), (hit + 40, (math.pi / 2 + q.uniform(-4, 4), q.uniform(-4, 4), q.uniform(-4, 4)))])
    c = lambda f: fl(f)   # noqa: E731
    fly(1, N + 1, [
        (1, (1.6, -29.0, 1.0), (0.0, -6.0, 0.0), 26, 18, 6),
        (34, (0.9, -13.0, 0.7), (0.0, 0.0, 0.0), 28, 11, 5),
        (fam - 10, (-1.3, -6.2, 1.0), (0.1, 0, 0), 31, 5.2, 5),
        (rh + 4, (-0.3, -5.6, 0.9), (0.95, 0, 0.1), 31, 4.6, 5),
        (main + 2, (0.2, -5.4, 0.8), (0.95, 0, 0.1), 31, 4.4, 5),
        (minus + 4, (1.1, -6.6, 0.5), (1.15, 0, 0.05), 32, 6.0, 6),
        (allm - 2, (1.0, -6.6, 0.6), (0.8, 0, 0.05), 32, 5.8, 6),
        (allm + 34, (-0.9, -6.2, 0.9), (0.0, 0, 0.0), 32, 5.5, 5),
        (until - 12, (-0.6, c(until - 12) - 7.0, 1.0), (0.2, c(until - 12), 0.1), 30, 6.6, 5),
        (until + 20, (2.0, c(until + 20) - 9.6, 1.1), (0.7, c(until + 20) + 6, 1.1), 27, 10, 8),
        (until + 50, (3.3, c(until + 50) - 11.2, 1.6), (0.9, c(until + 50) + 6, 0.7), 27, 13, 9),
        (hit - 26, (3.6, c(hit - 26) - 11.6, 2.0), (0.9, c(hit - 26) + 5, 0.2), 28, 14, 9),
        (hit, (2.2, c(hit) - 10.4, 1.5), (0.3, c(hit) + 5, 0.0), 28, 10, 8),
        (N + 6, (0.6, c(N + 6) - 7.6, 0.8), (0.0, c(N + 6) + 3, 0.0), 30, 8, 6),
    ], smooth=4.0, shakes=((hit, 0.10, 14),), full=[(1, 36), (until + 14, N + 1)])


def srgb6(c):
    return tuple(k6.srgb(c))


def link_(o):
    return k6.link(o)


def flat_red(name, col):
    """red cell: soft rim of light"""
    m = mat6(name, col, 0.32, 0.5, coat=0.35, sheen=0.4)
    return m


# ------------------------------------------------------------------ the bag
@scene("b3")
def b3(N):
    from p6 import bloodbag, flowtube, ivstand, patient
    setup(N, bounces=(6, 2, 4, 8, 24))
    bright(sun=(48, 0, -36), energy=2.6)
    isnt, red, can, rare, when = T("It isn't"), T("red"), T("because"), T("rare"), T("when")
    ivstand((0, 0.10, 0), 2.32)
    seq = [(1, -0.3), (red - 5, -0.3), (red + 9, 1.3)]
    bag = bloodbag((0, 0, 2.28), 0.62, N, seq)
    track(bag, lambda f: dict(rot=(0, 1.6 * math.sin(f * 0.07), 10 * math.sin(f * 0.035))))
    key(bag, "scale", [(red - 4, (0.62,) * 3, "QUAD_OUT"), (red + 1, (0.69, 0.69, 0.66), "BACK_OUT"), (red + 12, (0.62,) * 3)])
    # gold bars fly out and circle the bag; then it turns out that it isn't gold
    gold, drop = T("golden") + 1, T("isn't") + 5
    a_, b_, h_, t_ = 0.094, 0.040, 0.034, 0.016
    bv = [(-a_, -b_, -h_ / 2), (a_, -b_, -h_ / 2), (a_, b_, -h_ / 2), (-a_, b_, -h_ / 2), (-a_ + t_, -b_ + t_, h_ / 2), (a_ - t_, -b_ + t_, h_ / 2), (a_ - t_, b_ - t_, h_ / 2), (-a_ + t_, b_ - t_, h_ / 2)]
    gm = goldm("IngotG", 0.18, 0.05)
    gb = next(n for n in gm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    gb.inputs["Metallic"].default_value = 0.85
    for lk in list(gb.inputs["Base Color"].links):
        gm.node_tree.links.remove(lk)
    gb.inputs["Base Color"].default_value = (1.0, 0.60, 0.085, 1)
    for i in range(5):
        o = mesh(f"Ingot{i}", bv, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], gm, smooth=False, bevel=0.005)
        fd = drop + 1.6 * i

        def pos(f, i=i):
            a = math.radians(72 * i - 60 + 3.3 * (f - gold))
            k = ease((f - gold - 1.2 * i) / 16, "out")
            return Vector((0.43 * k * math.cos(a), 0.30 * k * math.sin(a) - 0.02, 1.985 + 0.055 * math.sin(1.9 * i + f * 0.09) + 0.10 * k * math.sin(a + 0.6)))

        def fall(f, i=i, fd=fd, pos=pos):
            if f <= fd:
                return dict(loc=tuple(pos(f)), rot=(14 * math.sin(f * 0.08 + i), 10 * math.cos(f * 0.07 + 2 * i), 3.3 * (f - gold) + 72 * i))
            q, v = (f - fd) / 30, (pos(fd) - pos(fd - 1)) * 30
            return dict(loc=(pos(fd).x + v.x * 0.5 * q, pos(fd).y + v.y * 0.5 * q, max(0.02, pos(fd).z + 0.35 * q - 4.9 * q * q)), rot=(14 * math.sin(fd * 0.08 + i) + 260 * q * (-1) ** i, 10 * math.cos(fd * 0.07 + 2 * i) + 190 * q, 3.3 * (fd - gold) + 72 * i + 60 * q))
        track(o, fall, rot=True)
        popin(o, gold + 1.2 * i, 1.0, 8)
        hide(o, gold - 1, red + 2)
    F0 = can - 6
    k6.vessels(1, False)
    P = [(2, 1.55, 0.35, -8), (1, 2.75, -0.05, 4), (4, 3.95, 0.35, 12)]
    for i, (k, x, y, rz) in enumerate(P):
        J = k6.joints(k)
        el = J["lowerarm01.R"][0]
        c, s = math.cos(math.radians(rz)), math.sin(math.radians(rz))
        A = Vector((x + c * el.x - s * el.y, y + s * el.x + c * el.y, el.z))
        f0, f1 = F0 + 9 * i, F0 + 34 + 13 * i
        flowtube([((i - 1) * 0.10, 0, 1.62), ((i - 1) * 0.11, -0.02, 1.35), (0.25 + 0.42 * i, -0.30 + 0.05 * i, 0.72 - 0.12 * i), (A.x - 0.45, A.y - 0.25, A.z - 0.38), (A.x - 0.13, A.y - 0.08, A.z - 0.12), tuple(A)],
                 0.0115, f"Hose{i}", None, (0.70, 0.015, 0.025), [(1, -0.1), (f0, -0.1), (f1, 1.1)], soft=0.02, em=(0, 0.25))
        v = patient(k, (x, y, 0), rz, 1.0, f"Pat{i}", [(1, -0.2), (f1 - 2, -0.2), (f1 + 34, 1.9)], start=el)
        h = v[1]
        b0 = f1 + 14
        q = []
        for f in range(0, N + 3):
            u = max(0, f - b0) / 30 * 1.5
            ph = u % 1
            q.append(1 + (f > b0) * 0.20 * (math.exp(-((ph - 0.08) / 0.05) ** 2) + 0.6 * math.exp(-((ph - 0.28) / 0.05) ** 2)))
        x6.curves(h, "scale", list(range(0, N + 3)), [(a * 1.15,) * 3 for a in q])
        # they come round: a slumped head lifts a little as the whole figure straightens
        key(v[0], "rotation_euler", [(1, (math.radians(-5), math.radians(3 - 3 * i), math.radians(rz)), "SINE_IO"), (f1 + 6, (math.radians(-5), math.radians(3 - 3 * i), math.radians(rz)), "BACK_OUT"), (f1 + 26, (0, 0, math.radians(rz)))])
    fly(1, N + 1, [
        (1, (-0.55, -1.25, 2.20), (0.0, 0, 1.98), 42, 1.35, 5),
        (isnt, (-0.18, -1.22, 2.02), (0.0, 0, 1.95), 42, 1.22, 5),
        (red + 4, (0.12, -1.45, 1.98), (0.02, 0, 1.94), 42, 1.45, 5),
        (can - 2, (0.45, -2.1, 1.85), (0.35, 0, 1.72), 38, 2.1, 6),
        (can + 40, (1.35, -4.0, 1.60), (1.55, 0, 1.28), 33, 4.0, 7),
        (when, (1.95, -4.9, 1.50), (1.95, 0, 1.10), 31, 4.9, 8),
        (N, (2.5, -4.5, 1.45), (2.15, 0, 1.12), 31, 4.5, 8),
    ], smooth=4.5, full=[(gold - 1, gold + 14), (drop, drop + 16), (red - 5, red + 10)])


# ------------------------------------------------------------------ a terrible deal
CITY = [(-0.1, 51.5), (-74, 40.7), (139.7, 35.7), (-46.6, -23.5), (151.2, -33.9), (6.1, 46.2), (28, -26.2), (77.2, 28.6), (-99.1, 19.4), (37.6, 55.7), (116.4, 39.9), (31.2, 30.0), (-79.4, 43.7), (18, 59.3), (-3.7, 40.4),
        (12.5, 41.9), (13.4, 52.5), (21, 52.2), (29, 41), (51.4, 35.7), (76.9, 43.2), (103.8, 1.35), (106.8, -6.2), (100.5, 13.7), (121, 14.6), (127, 37.5), (174.8, -36.8), (-58.4, -34.6), (-70.7, -33.4), (-77, -12),
        (-74, 4.7), (-118.2, 34), (-122.4, 37.8), (-87.6, 41.9), (-95.4, 29.8), (3.4, 6.5), (36.8, -1.3), (-17.4, 14.7), (-7.6, 33.6), (46.7, 24.7), (67, 24.9), (88.4, 22.6), (-114, 51)]


def onglobe(lon, lat, r):
    a, b = math.radians(lon), math.radians(lat)
    return Vector((r * math.cos(b) * math.sin(a), -r * math.cos(b) * math.cos(a), r * math.sin(b)))


@scene("b4")
def b4(N):
    from p6 import bloodbag
    setup(N, bounces=(6, 2, 4, 8, 24))
    bright(sun=(48, 0, -36), energy=2.6)
    give, need, only, so, fewer, nine = T("give"), T("needs"), T("only golden"), T("So on"), T("fewer than"), T("nine")
    cut = round(so - 4)
    # ---- Thomas and the others: bags fly out to them, nothing comes back
    k6.glassperson(2, (0, 0, 0), 0, 1.0, True)
    for v in S.get("pulse", []):
        for f, x in ((1, 0.0), (601, 30.0)):
            v.outputs[0].default_value = x
            v.outputs[0].keyframe_insert("default_value", frame=f)
        kit3.linear(v.id_data)
    spots = [(-3.15, 0.7, 30), (-1.75, 1.2, 16), (1.75, 1.2, -16), (3.15, 0.7, -30)]
    for i, (x, y, rz) in enumerate(spots):
        o = k6.person((0, 4, 5, 8)[i])
        o = bpy.data.objects.new(f"Oth{i}", o.data)
        k6.link(o)
        o.location, o.rotation_euler = (x, y, 0), (0, 0, math.radians(rz))
        # his blood to them
        f = give + 4 + 7 * i
        b = bloodbag((0, 0, 0), 0.50, N, [(1, 2.0)], tag=f"g{i}")
        A, B = Vector((0, -0.45, 1.55)), Vector((x * 0.90, y - 0.55, 1.52))
        track(b, lambda q, A=A, B=B, f=f: dict(loc=tuple(Vector(arc(A, B, 1.1)(ease((q - f) / 24, "s")))), rot=(0, 0, 360 * ease((q - f) / 24, "s")), scale=0.5 * max(0.001, min(1, (q - f + 3) / 5))))
        hide(b, f - 2, need + 2 + 3 * i)
        t = k5.tickmark((x * 0.90 + 0.30, y - 0.72, 1.62), 0.17)
        popin(t, f + 25, 1.0)
        popout(t, need - 2 + 3 * i, 6)
        # theirs to him: no good
        f = need + 4 + 6 * i
        b = bloodbag((0, 0, 0), 0.50, N, [(1, 2.0)], c1=(0.36, 0.05, 0.10), tag=f"n{i}")
        C = Vector((x * 0.26, -0.75, 1.66))
        D = Vector((x * 0.60, -2.6 - 0.3 * i, -0.3))

        def pos(q, B=B, C=C, D=D, f=f):
            u = (q - f) / 16
            if u < 1:
                return Vector(arc(B, C, 0.9)(ease(u, "in") if u > 0 else 0))
            v = (q - f - 16) / 20
            return Vector(arc(C, D, 1.5)(v))
        track(b, lambda q, pos=pos, f=f, i=i: dict(loc=tuple(pos(q)), rot=(max(0, q - f - 16) * 9, 0, 200 * ease((q - f) / 16, "s") + max(0, q - f - 16) * 14), scale=0.5 * max(0.001, min(1, (q - f + 3) / 5))))
        hide(b, f - 2, f + 36)
        cr = redcross((C.x, C.y - 0.15, C.z - 0.2), 0.22)
        popin(cr, f + 16, 1.0, 6)
        popout(cr, f + 24, 5)
    g = bloodbag((0, 0, 0), 0.62, N, [(1, -1.0)], tag="gold")
    f = only + 11
    track(g, lambda q: dict(loc=(0.62, -0.62, 1.78 + 2.2 * (1 - ease((q - f) / 14, "out")) + 0.02 * math.sin(q * 0.2)), rot=(0, 0, 220 * (1 - ease((q - f) / 24, "out")) + 12 * math.sin(q * 0.06))))
    hide(g, f)
    # ---- the planet
    X = 60.0
    e = pr5.earth((0, 0, 0), 2.6, clouds=False)
    E_ = Vector((X, 0, 3.4))
    e.location = E_
    rot = lambda q: -6 + (q - cut) * 0.55                                       # noqa: E731
    track(e, lambda q: dict(rot=(16, 0, rot(q))))
    keep = {5, 0, 1, 2, 3, 6, 7, 9, 10}
    gm = emit6("PinG", (1.0, 0.66, 0.10), 2.2)
    r = random.Random(4)
    for i, (lo, la) in enumerate(CITY):
        d = onglobe(lo, la, 1.0)
        pin = empty(tuple(d * 2.6), "Pin", e)
        pin.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        cyl(0.016, 0.34, (0, 0, 0.17), goldm(), parent=pin, n=10)
        sphere(0.085, (0, 0, 0.38), gm if i in keep else goldm(), pin, 18)
        popin(pin, fewer - 10 + 0.8 * r.uniform(0, 42), 1.0, 7)
        if i not in keep:
            popout(pin, nine - 16 + r.uniform(0, 16), 7)
    o = number("8,000,000,000", (X + 0.1, -3.1, 0.85), 1.28, goldm())
    popin(o, T("planet") + 6)
    popout(o, fewer - 4, 5)
    o = number("<50", (X + 4.9, 0.2, 1.6), 1.9, goldm())
    popin(o, fewer - 1)
    popout(o, nine - 14)
    o = number("9", (X + 4.9, 0.2, 1.5), 2.3, goldm())
    popin(o, nine - 3)
    fly(1, cut, [
        (1, (-1.6, -3.4, 1.9), (0, 0, 1.35), 34, 3.6, 6),
        (give - 6, (-0.6, -4.9, 1.85), (0, 0.3, 1.2), 31, 5.0, 8),
        (give + 42, (0.4, -5.7, 2.0), (0, 0.4, 1.2), 30, 6.0, 9),
        (need + 20, (0.4, -5.4, 1.9), (0, 0.2, 1.2), 30, 5.4, 9),
        (only, (0.5, -4.6, 1.85), (0.05, 0, 1.35), 32, 4.6, 7),
        (cut, (0.75, -3.1, 1.75), (0.16, -0.2, 1.45), 34, 3.0, 5),
    ], smooth=4.5, full=[(give + 2, give + 50), (need + 2, need + 62), (only + 10, only + 28)])
    fly(cut, N + 1, [
        (cut, (X - 1.0, -15.5, 5.2), (X, 0, 2.9), 30, 15, 11),
        (fewer - 6, (X + 0.3, -12.5, 4.4), (X + 0.4, 0, 3.1), 30, 11, 10),
        (fewer + 30, (X + 1.9, -11.2, 4.0), (X + 1.7, 0, 3.2), 30, 9.6, 10),
        (nine + 10, (X + 2.1, -10.6, 3.9), (X + 1.9, 0, 3.15), 30, 9, 10),
        (N, (X + 2.3, -10.2, 3.9), (X + 1.9, 0, 3.15), 30, 9, 10),
    ], smooth=6, seed=3)


def redcross(loc, r, parent=None):
    """white x on a round red plate, like k5.tickmark"""
    e = empty(loc, "Cross6", parent)
    cyl(r, r * 0.22, (0, 0, 0), mat6("TkR", (0.86, 0.06, 0.07), 0.35, 0.5, coat=0.5), (90, 0, 0), e, 40, bevel=r * 0.04)
    for a in (45, -45):
        box((r * 1.15, r * 0.10, r * 0.24), (0, -r * 0.13, 0), mat6("TkW6", (0.98, 0.98, 0.97), 0.4), r * 0.02, (0, a, 0), e)
    return e


# ------------------------------------------------------------------ the careful life
@scene("b5")
def b5(N):
    from p6 import bloodbag, flag6, pillow, snail, tgv, torus
    import pr
    setup(N, bounces=(6, 2, 4, 8, 20))
    bright(sun=(48, 0, -36), energy=2.7)
    camp, fell, grew, twice, france, gave, paid, tick = T("summer camp"), T("What if"), T("When he grew"), T("And about"), T("France"), T("and gave"), T("Nobody"), T("He even")
    c1, c2 = round(grew - 4), round(twice - 4)
    # ---- childhood
    st0 = x6.Stage(None, c1)
    island(13, 7.2, (0.6, 0.6, 0), 0.2, (0.47, 0.70, 0.32))
    Z = 0.2
    pr.house((-3.7, 2.0, Z), 0, 3.4, 2.6, 2.3, (0.93, 0.86, 0.70), (0.70, 0.27, 0.18))
    for i in range(9):
        cyl(0.33, 0.05, (-2.6 + 0.82 * i, -0.15 - 0.25 * math.sin(i * 0.7), Z), mat6("Stone6", (0.82, 0.80, 0.76), 0.8), n=24, bevel=0.015, origin="b")
    for x, y, s, q in ((5.6, 2.9, 1.15, 2), (3.2, 3.2, 0.9, 3), (-6.0, 3.3, 1.0, 4), (0.7, 3.4, 0.8, 5)):
        pr2.tree_round((x, y, Z), s, q)
    sg = empty((4.5, 0.9, Z), "Sign")
    wd = pr.wood("SignWd", (0.42, 0.25, 0.13), (0.60, 0.39, 0.21))
    cyl(0.06, 1.9, (0, 0, 0.95), wd, parent=sg, n=14)
    k = 0.60
    kit3.extrude([(-1.15, -0.30), (0.95, -0.30), (1.35, 0.0), (0.95, 0.30), (-1.15, 0.30)], 0.07, (0, -0.06, 1.62), wd, (90, 0, 0), sg, 0.01)
    say("CAMP", (-0.08, -0.145, 1.47), 0.30, mat6("SignI", (0.97, 0.95, 0.90), 0.6), parent=sg, depth=0.02)
    popin(sg, camp - 4)
    for i, (sh, pa, hr, x0) in enumerate((((0.90, 0.24, 0.20), (0.22, 0.26, 0.36), (0.10, 0.07, 0.05), -0.3), ((0.20, 0.62, 0.40), (0.50, 0.42, 0.30), (0.52, 0.36, 0.18), 0.95))):
        p = kid(f"Camp{i}", sh, pa, hr)
        perform(p, c1 + 2, [(0, "104_19", 1.5 + 0.6 * i, 1.0, 90)], lambda f, x0=x0: (x0 + 0.033 * f, 0.55 + 0.1 * i, Z), None)
        bp = empty((0, 0, 0), "Pack")
        box((0.17, 0.27, 0.34), (0, 0, 0), mat6(f"Pack{i}", ((0.15, 0.35, 0.75), (0.93, 0.55, 0.12))[i], 0.7), 0.06, parent=bp)
        box((0.07, 0.20, 0.13), (-0.11, 0, -0.07), mat6(f"Pack{i}", ((0.15, 0.35, 0.75), (0.93, 0.55, 0.12))[i], 0.7), 0.03, parent=bp)
        track(bp, lambda f, x0=x0: dict(loc=(x0 + 0.033 * f - 0.19, 0.55 + 0.1 * i, Z + 0.97 + 0.012 * math.sin(f * 0.42 + i)), rot=(0, 4, 0)), 1, c1 + 2)
        hide(bp, None, c1)
        x6.hideP(p, None, c1)
    tom = kid("Tom")
    R_ = 0.96
    f0, f1 = fell - 12, c1 + 6
    B = empty((0, 0, 0), "Zorb")
    d = lambda f: 2 * math.pi * R_ * ease((f - f0) / (f1 - f0), "s")           # noqa: E731
    x0, y0 = -1.55, -1.75
    track(B, lambda f: dict(loc=(x0 + d(f), y0, Z + R_), rot=(0, math.degrees(d(f) / R_), 0)))
    perform(tom, c1 + 2, [(0, "77_02", 4.0, 1, 30)], (0, 0, -R_ + 0.045), lambda f: ((3, 2.0, 0.1), 0.8) if f < f0 else ((0, -3, 0.3), 0.5),
            R=[(1, "down"), (f0 - 4, "down"), (f0 + 5, "shrug")], L=[(1, "down"), (f0 - 4, "down"), (f0 + 5, "shrug")], gs=0.76)
    tom.ob.parent = B
    x6.hideP(tom, None, c1)
    g = sphere(R_, (0, 0, 0), glass6(), B, 64)
    g.visible_shadow = False
    for r in ((90, 0, 0), (90, 0, 90), (0, 0, 0)):
        torus(R_ * 1.002, 0.018, (0, 0, 0), mat6("ZorbR", (0.92, 0.20, 0.20), 0.3, 0.5, coat=0.5), r, B)
    ma = pr4.lady("Mum", (0.55, 0.32, 0.55), (0.24, 0.27, 0.38), (0.24, 0.13, 0.07), "bun")
    perform(ma, c1 + 2, [(0, "77_02", 6.0, 1, 14)], (-2.75, -1.35, Z), lambda f: ((x0 + d(f), y0, Z + 1.1), 0.85),
            R=[(1, "down")], L=[(1, ((0.22, 0.42, 1.30), 1.0, (0.3, 0.9, 0.2), (-0.1, 0.5, -0.9))), (f0 - 2, ((0.22, 0.42, 1.30), 1.0, (0.3, 0.9, 0.2), (-0.1, 0.5, -0.9))), (f0 + 12, "head")])
    x6.hideP(ma, None, c1)
    fly(1, c1, [
        (1, (-3.4, -6.8, 2.1), (-1.9, -0.6, 1.25), 30, 5.4, 7),
        (camp - 10, (-0.9, -8.1, 2.5), (0.0, -0.3, 1.35), 30, 7, 8),
        (fell - 6, (0.2, -8.2, 2.3), (0.5, -0.6, 1.25), 30, 6.6, 8),
        (c1, (2.9, -7.0, 1.8), (2.7, -1.2, 1.15), 31, 5.4, 7),
    ], smooth=5, full=[(f0 - 2, c1)])
    st0.end()
    st0 = x6.Stage(c1, c2)
    # ---- the most careful driver of Switzerland
    X = 80.0
    rd = mat6("Road6", (0.20, 0.21, 0.23), 0.85, 0.2)
    box((90, 7.4, 0.08), (X, 0, 0.0), rd, 0.01)
    for i in range(-18, 19):
        box((1.3, 0.13, 0.012), (X + i * 2.4, 0, 0.045), mat6("RoadW", (0.95, 0.95, 0.93), 0.7), 0)
    for y in (-3.45, 3.45):
        box((90, 0.12, 0.012), (X, y, 0.045), mat6("RoadW", (0.95, 0.95, 0.93), 0.7), 0)
    cr = pr.car((0, 0, 0), 90, 1.0, (0.86, 0.10, 0.10))
    v = 0.0075
    track(cr, lambda f: dict(loc=(X + 0.2 + v * (f - c1), -1.75, 0.045 + 0.006 * math.sin(f * 0.9))))
    pw = [mat6("PillA", (0.96, 0.95, 0.92), 0.95, 0.1), mat6("PillB", (0.62, 0.78, 0.93), 0.95, 0.1), mat6("PillC", (0.98, 0.84, 0.50), 0.95, 0.1)]
    for i, (lc, rt) in enumerate((((-0.48, -2.40, 0.56), (90, 0, 0)), ((0.48, -2.40, 0.56), (90, 0, 0)), ((0.0, -1.62, 1.04), (8, 0, 0)), ((-1.10, 0.12, 0.64), (90, 0, 90)), ((-1.10, -0.92, 0.62), (90, 0, 90)), ((-1.10, 1.16, 0.62), (90, 0, 90)),
                                   ((0.0, 0.25, 1.56), (0, 0, 0)), ((-0.48, 2.42, 0.62), (90, 0, 0)), ((0.48, 2.42, 0.62), (90, 0, 0)))):
        pillow(lc, 0.95, 0.72 if i != 6 else 1.2, 0.34, pw[i % 3], rt, cr)
    for y in (-0.35, 0.65):                                                    # ropes over the roof
        tube([(-1.02, y, 0.62), (-0.98, y, 0.98), (-0.70, y, 1.46), (-0.3, y, 1.75), (0.3, y, 1.75), (0.70, y, 1.46), (0.98, y, 0.98), (1.02, y, 0.62)], 0.018, mat6("Rope6", (0.62, 0.48, 0.28), 0.9), cr, 8)
    for i, c in enumerate(((0.16, 0.34, 0.62), (0.90, 0.90, 0.90), (0.25, 0.48, 0.36))):
        o = pr.car((0, 0, 0), 90, 1.0, c)
        track(o, lambda f, i=i: dict(loc=(X - 6.6 - 5.4 * i + v * (f - c1) + 0.20 * math.sin(f * 0.11 + i), -1.75, 0.045)))
    sn = snail((0, 0, 0), 90, 1.25, None, N)
    vs = 0.052
    track(sn, lambda f: dict(loc=(X - 2.9 + vs * (f - c1), -4.25, 0.0), scale=(1.25, 1.25 * (1 + 0.07 * math.sin(f * 0.33)), 1.25 * (1 - 0.04 * math.sin(f * 0.33)))))
    o = say("3 km/h", (X + 0.75, -1.75, 2.0), 0.78, ink(), depth=0.14)
    popin(o, grew + 40)
    fly(c1, c2, [
        (c1, (X + 5.4, -7.2, 1.15), (X + 0.9, -1.9, 0.9), 29, 7, 7),
        (c1 + 40, (X + 2.6, -8.6, 1.7), (X + 0.9, -1.6, 0.95), 28, 6.9, 7),
        (c2, (X + 2.1, -9.2, 2.1), (X + 1.3, -1.6, 0.95), 28, 7.4, 7),
    ], smooth=5, seed=2)
    st0.end()
    st0 = x6.Stage(c2, None)
    # ---- over the border, twice a year
    Y = 90.0
    for c, n in (((0.55, 0.69, 0.88), ["France"]), ((0.86, 0.89, 0.92), ["Germany"]), ((0.72, 0.79, 0.86), ["Italy"]), ((0.80, 0.84, 0.88), ["Austria", "Belgium", "Luxembourg"])):
        pr2.relief(n, GENEVA[0], GENEVA[1], K, 0.5, mat6(f"Land5{c}", c, 0.6, 0.3), loc=(0, Y, 0), bevel=0.07)
    pr2.relief(["Switzerland"], GENEVA[0], GENEVA[1], K, 0.5, mat6("Swiss", (0.86, 0.10, 0.10), 0.45, 0.4, coat=0.3), loc=(0, Y, 0), bevel=0.09)
    ty = Y + 2.6
    rt = empty((0, 0, 0.56), "Rails")
    rt.rotation_euler.z = math.radians(-90)
    for sx in (-1, 1):
        box((44, 0.05, 0.10), (-3, ty + sx * 0.42, 0.68), kit3.steel(), 0.01)
    for i in range(75):
        box((0.16, 1.25, 0.07), (-25 + 0.6 * i, ty, 0.60), mat6("Sleep6", (0.45, 0.34, 0.25), 0.9), 0.01)
    tr = tgv(2)
    tr.scale = (0.62,) * 3
    stop = france + 18
    tx = lambda f: 13.5 - 20.0 * ease((f - c2 + 10) / (stop - c2 + 10), "s")     # noqa: E731
    track(tr, lambda f: dict(loc=(tx(f), ty, 0.66), rot=(0, 0, -90)))
    swissflag((5.2, Y + 0.3, 0.5), 3.4, 1.2, N)
    ff = flag6((-6.4, Y - 0.2, 0.5), 3.4, 1.75, 1.15, lambda u, v: min(2, int(u * 3)), [mat6("FrB", (0.05, 0.13, 0.45), 0.8), mat6("SwW", (0.97, 0.97, 0.97), 0.8), mat6("FrR", (0.84, 0.05, 0.10), 0.8)], N)
    hide(ff, c2)
    o = say("x2", (1.0, Y - 1.6, 0.5), 1.7, goldm(), depth=0.2)
    popin(o, twice + 20)
    popout(o, france - 2)
    b = bloodbag((0, 0, 0), 1.3, N, [(1, 2.0)], tag="fr")
    P0, P1 = Vector((-5.0, ty - 0.9, 1.6)), Vector((-3.6, Y - 1.9, 2.75))
    f = gave + 2
    track(b, lambda q: dict(loc=tuple(Vector(arc(P0, P1, 0.9)(ease((q - f) / 20, "s"))) + Vector((0, 0, 0.05 * math.sin(q * 0.1)))), rot=(0, 0, 360 * ease((q - f) / 24, "s") + 8 * math.sin(q * 0.05)), scale=1.3 * max(0.001, min(1, (q - f + 2) / 8))))
    hide(b, f - 1)
    o = say("$0", (-1.35, Y - 2.0, 0.62), 1.75, ink(), depth=0.2)
    popin(o, paid + 2)
    tk = empty((-2.5, Y - 5.0, 0), "Ticket")
    pc = mat6("TkP", (0.98, 0.93, 0.80), 0.75)
    W_, H_ = 3.6, 1.55
    pts = []
    for x, y, a0 in ((W_ / 2, H_ / 2, 0), (-W_ / 2, H_ / 2, 90), (-W_ / 2, -H_ / 2, 180), (W_ / 2, -H_ / 2, 270)):
        for a in np.linspace(a0 + 270, a0 + 180, 9):                           # bitten corners
            pts.append((x + 0.16 * math.cos(math.radians(a)) * 1.0, y + 0.16 * math.sin(math.radians(a))))
    kit3.extrude(pts, 0.05, (0, 0, 0), pc, (90, 0, 0), tk, 0.006)
    bl = mat6("TkBl", (0.10, 0.24, 0.56), 0.6)
    box((W_ - 0.4, 0.012, 0.03), (0, -0.056, 0.50), bl, 0, parent=tk)
    box((W_ - 0.4, 0.012, 0.03), (0, -0.056, -0.52), bl, 0, parent=tk)
    say("GENEVA", (-1.0, -0.058, 0.06), 0.25, bl, parent=tk, depth=0.012)
    say("FRANCE", (1.02, -0.058, 0.06), 0.25, bl, parent=tk, depth=0.012)
    kit3.extrude([(-0.20, 0.03), (-0.20, -0.03), (0.05, -0.03), (0.05, -0.11), (0.22, 0.0), (0.05, 0.11), (0.05, 0.03)], 0.012, (0.02, -0.052, 0.18), bl, (90, 0, 0), tk)
    say("1 ADULT", (-1.08, -0.058, -0.34), 0.15, bl, parent=tk, depth=0.012)
    f = tick + 14
    track(tk, lambda q: dict(loc=(-2.45, Y - 5.0, 2.25 - 4.0 * (1 - ease((q - f) / 15, "out")) + 0.03 * math.sin(q * 0.09)), rot=(-6, 3 + 1.2 * math.sin(q * 0.06), -6 + 14 * (1 - ease((q - f) / 22, "out")))))
    hide(tk, f - 1)
    st = say("PAID", (0.82, -0.075, -0.38), 0.30, mat6("TkRd", (0.86, 0.08, 0.10), 0.6), parent=tk, depth=0.014)
    st.rotation_euler = (math.radians(90), math.radians(-9), 0)
    f = T("ticket") + 4
    key(st, "scale", [(f - 7, (2.6, 2.6, 2.6), "QUAD_IN"), (f, (1, 1, 1))])
    hide(st, f - 7)
    st0.end()
    fly(c2, N + 1, [
        (c2, (12.5, Y - 7.0, 3.2), (9.0, ty, 1.2), 30, 9, 8),
        (c2 + 26, (5.6, Y - 9.5, 4.2), (3.2, ty - 1.0, 1.3), 30, 11, 9),
        (stop - 4, (-2.4, Y - 9.6, 3.6), (-3.2, ty - 1.4, 1.55), 30, 9.5, 9),
        (paid, (-2.3, Y - 9.3, 3.1), (-3.0, Y - 0.6, 1.8), 31, 8, 9),
        (tick + 6, (-2.3, Y - 9.5, 2.9), (-2.8, Y - 0.6, 1.9), 31, 7.4, 9),
        (N, (-2.4, Y - 9.1, 2.75), (-2.5, Y - 1.0, 2.05), 32, 4.4, 9),
    ], smooth=5, seed=4, full=[(c2, stop + 2)], shakes=((f, 0.02, 10),))
