"""3D props with a transparent background for the 2D shots: python3 v3/sprites.py [name ...] -> assets/sprites3/<name>.png"""
import math
import os
import random
import sys

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
sys.path[:0] = [V3, os.path.join(V3, "scenes")]
from lad import *  # noqa: E402,F401,F403
from pr2 import _mat, bank, cash_bag, police_hat, handcuffs, chips  # noqa: E402,F401
import kit3  # noqa: E402

OUT = f"{R}/assets/sprites3"


def view(center, dist=6.0, lens=50, az=0, el=12, key=1.0, amb=0.85):
    """product shot: camera `dist` away, key light top left, rim from the right"""
    world(amb=amb)
    a, e = math.radians(az), math.radians(el)
    c = Vector(center)
    p = c + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * dist
    cam([(1, tuple(p), tuple(c))], lens, drift=0.0)
    k = dist * dist / 36
    light("AREA", tuple(c + Vector((-0.62, -0.75, 0.95)) * dist), 520 * k * key, dist * 0.35, (1, 0.98, 0.95), tuple(c))
    light("AREA", tuple(c + Vector((0.95, 0.35, 0.60)) * dist), 260 * k * key, dist * 0.30, (0.92, 0.96, 1.0), tuple(c))


def toilet_():
    toilet((0, 0, 0), 28, 1.0, G())
    view((0, 0, 0.42), 3.4, 60, 0, 14)


def bundle_():
    bundle((0, 0, 0), 24, 1.0)
    view((0, 0, 0.0), 0.62, 60, 0, 34)


def cash_():
    r = random.Random(4)
    o = bundle((0, 0, 0), 0, 1.0)
    kit3.bpy.context.view_layer.update()
    P = [(c.matrix_world @ Vector(b)) for c in [o, *o.children_recursive] if c.type == "MESH" for b in c.bound_box]
    dx, dy, dz = (max(p[i] for p in P) - min(p[i] for p in P) for i in range(3))
    print("bundle", dx, dy, dz)
    o.location = (0, 0, -50)
    for z in range(6):
        for x in range(4 - z // 2):
            for y in range(5 - z // 2):
                if r.random() < 0.10 and z > 3:
                    continue
                bundle(((x - (3 - z // 2) / 2) * dx * 1.03 + r.uniform(-0.004, 0.004), (y - (4 - z // 2) / 2) * dy * 1.05, dz * (z + 0.5)), r.uniform(-5, 5), 1.0)
    view((0, 0, dz * 2.6), 2.05, 60, 24, 20)


def brick_():
    cash_block((1.2, 0.8, 0.7), (0, 0, 0.35), 24)
    view((0, 0, 0.35), 4.2, 60, 0, 22)


def coin_():
    coin((0, 0, 0), 0.5, 0.09, (78, 0, 24), "eth")
    view((0, 0, 0), 2.7, 60, 0, 6)


def dia_():
    diamond((0, 0, 0), 0.5, (24, 0, 12), None, 7, (0.93, 0.96, 1.0), 1.18)
    light("AREA", (-3.2, -2.4, 1.6), 160, 1.0, (1, 1, 1), (0, 0, 0))
    light("AREA", (0.2, -2.4, 2.4), 110, 0.6, (1, 1, 1), (0, 0, 0))
    view((0, 0, 0), 2.7, 60, 0, 14)


def bars_():
    m = G()
    for z in range(3):
        for x in range(3 - z):
            gold_bar((-0.086 + 0.043 * z + 0.086 * x, 0, 0.0455 * z), 90, 1.0, None, m)
    view((0, 0, 0.06), 0.95, 60, 24, 24)


def crown_():
    g = G()
    velvet = noise_mat("CrownV", (0.13, 0.02, 0.20), (0.24, 0.05, 0.36), 6, 0.85, 0.15, 0.25, 40)
    erm = noise_mat("Ermine", (0.86, 0.85, 0.82), (0.98, 0.97, 0.95), 9, 0.95, 0.05, 0.5, 40)
    pearl = M("Pearl", (0.95, 0.93, 0.90), 0.18, 0.6, 0.0, 0.6)
    ruby, sap, eme = (M(n, c, 0.06, 0.8, 0.0, 1.0) for n, c in (("Ruby", (0.62, 0.01, 0.04)), ("Sap", (0.02, 0.07, 0.55)), ("Eme", (0.01, 0.36, 0.12))))
    ink = M("Tail", (0.02, 0.02, 0.02), 0.8)
    lathe([(0.86, -0.20), (0.98, -0.16), (1.04, 0.0), (0.98, 0.15), (0.86, 0.18)], (0, 0, 0), erm, n=80, name="Erm", cap=False)
    for k in range(26):
        a = 2 * math.pi * k / 26
        sphere(0.030, (1.035 * math.cos(a), 1.035 * math.sin(a), 0.02 - 0.05 * (k % 2)), ink, None, 10, 0.5, 0.5, 2.0)
    lathe([(0.90, 0.16), (0.93, 0.18), (0.93, 0.24), (0.905, 0.26), (0.905, 0.46), (0.93, 0.48), (0.93, 0.54), (0.90, 0.56)], (0, 0, 0), g, n=80, name="Band", cap=False)
    for k in range(20):
        a = 2 * math.pi * (k + 0.5) / 20
        c, s = math.cos(a), math.sin(a)
        if k % 2:
            box((0.12, 0.05, 0.13), (0.915 * c, 0.915 * s, 0.36), (ruby, sap, eme)[k // 2 % 3], 0.03, (0, 0, math.degrees(a) + 90))
        else:
            diamond((0.915 * c, 0.915 * s, 0.36), 0.075, (90, 0, math.degrees(a) + 90), None, k)
    for k in range(60):
        a = 2 * math.pi * k / 60
        for z in (0.21, 0.51):
            sphere(0.024, (0.935 * math.cos(a), 0.935 * math.sin(a), z), pearl, None, 10)
    for k in range(8):
        a = math.radians(-90 + 45 * k)
        e = empty((0.91 * math.cos(a), 0.91 * math.sin(a), 0.56), f"E{k}")
        e.rotation_euler.z = a + math.pi / 2
        if k % 2 == 0:                                                # cross pattee
            for rz in range(4):
                w0, w1, L_ = 0.045, 0.13, 0.21
                pts = [(-w0, 0), (w0, 0), (w1, L_), (-w1, L_)]
                q = math.radians(90 * rz)
                extrude([(x * math.cos(q) - y * math.sin(q), x * math.sin(q) + y * math.cos(q)) for x, y in pts], 0.05, (0, 0.025, 0.24), g, (90, 0, 0), e, 0.008)
            if k == 0:
                diamond((0, -0.07, 0.24), 0.135, (90, 0, 0), e, 7, (0.95, 0.98, 1.0), 1.2)
            else:
                box((0.13, 0.06, 0.13), (0, -0.03, 0.24), ruby, 0.03, parent=e)
        else:                                                         # fleur-de-lis
            sphere(0.075, (0, 0, 0.24), g, e, 20, 0.62, 0.35, 1.7)
            for s in (-1, 1):
                sphere(0.06, (s * 0.085, 0, 0.17), g, e, 20, 0.6, 0.35, 1.3, rot=(0, s * 38, 0))
            box((0.22, 0.05, 0.04), (0, 0, 0.09), g, 0.012, parent=e)
            sphere(0.032, (0, -0.045, 0.24), sap, e, 14)
    sphere(0.86, (0, 0, 0.50), velvet, None, 48, 1, 1, 0.92)
    for k in range(4):                                                # half arches
        a = math.radians(-90 + 90 * k)
        P = []
        for u in np.linspace(0, 1, 24):
            rr = 0.93 * (1 - u) ** 0.62 * (1 + 0.42 * math.sin(math.pi * u) ** 1.0) if u < 1 else 0
            z = 1.0 + 0.58 * math.sin(math.pi * min(1, u * 0.62)) - 0.10 * max(0, u - 0.75) / 0.25
            P.append((rr * math.cos(a), rr * math.sin(a), z))
        tube(P, 0.045, g, None, 12, name="Arch")
        for q in range(1, 22, 2):
            x, y, z = P[q]
            n = Vector((math.cos(a), math.sin(a), 0.55)).normalized() * 0.055
            sphere(0.034, (x + n.x, y + n.y, z + n.z), pearl, None, 10)
    top = P[-1][2]
    sphere(0.125, (0, 0, top + 0.12), g, None, 32)
    tube([(0.127 * math.cos(t), 0.127 * math.sin(t), top + 0.12) for t in np.linspace(0, 2 * math.pi, 40)], 0.012, pearl, None, 8, True)
    for rz in range(4):
        q = math.radians(90 * rz)
        pts = [(-0.02, 0), (0.02, 0), (0.062, 0.11), (-0.062, 0.11)]
        extrude([(x * math.cos(q) - y * math.sin(q), x * math.sin(q) + y * math.cos(q)) for x, y in pts], 0.035, (0, 0.018, top + 0.35), g, (90, 0, 0), None, 0.005)
    diamond((0, -0.04, top + 0.35), 0.045, (90, 0, 0), None, 3)
    light("AREA", (0.4, -5.5, 1.2), 260, 0.8, (1, 1, 1), (0, 0, 0.8))
    view((0, 0, 0.78), 6.6, 62, 0, 7, 1.15)


def sack_():
    r = bag((0, 0, 0), 1.0, (0.62, 0.47, 0.28), 2, None, True)
    m = noise_mat("Burlap", (0.50, 0.36, 0.20), (0.70, 0.54, 0.33), 7, 0.95, 0.06, 0.5, 90, dist=0.012)
    for o in kit3.bpy.data.objects:
        if o.type == "MESH":
            o.data.materials.clear()
            o.data.materials.append(m)
    view((0, 0, 0.30), 2.3, 60, 0, 12)


def crate_():
    w = _mat("CrateW", lambda: noise_mat("CrateW", (0.40, 0.25, 0.12), (0.58, 0.39, 0.21), 3.2, 0.75, 0.2, 0.35, 26))
    e = root((0, 0, 0), 24, 1.0)
    box((1.0, 0.8, 0.8), (0, 0, 0.42), w, 0.01, parent=e)
    for x in (-0.46, 0.46):
        for y in (-0.41, 0.41):
            box((0.12, 0.05, 0.86), (x, y, 0.42), w, 0.012, parent=e)
        for z in (0.05, 0.79):
            box((0.05, 0.86, 0.12), (x + (0.05 if x > 0 else -0.05), 0, z), w, 0.012, parent=e)
    for y in (-0.42, 0.42):
        for z in (0.05, 0.79):
            box((1.04, 0.05, 0.12), (0, y, z), w, 0.012, parent=e)
    text("TEA", (0, -0.408, 0.42), 0.34, M("Ink2", (0.05, 0.03, 0.02), 0.7), (90, 0, 0), ext=0.004, parent=e, valign="CENTER")
    view((0, 0, 0.42), 4.1, 60, 0, 16)


def bale_():
    c = _mat("Cotton", lambda: noise_mat("Cotton", (0.84, 0.83, 0.80), (0.98, 0.98, 0.97), 5, 0.95, 0.05, 1.0, 14, dist=0.08))
    e = root((0, 0, 0), 24, 1.0)
    box((1.2, 0.75, 0.75), (0, 0, 0.38), c, 0.14, parent=e, seg=8)
    s = M("Strap", (0.42, 0.30, 0.16), 0.7)
    for x in (-0.36, 0.0, 0.36):
        tube([(x, 0.385 * a, 0.38 + 0.385 * b) for a, b in ((-0.8, -1), (0.8, -1), (1, -0.8), (1, 0.8), (0.8, 1), (-0.8, 1), (-1, 0.8), (-1, -0.8))], 0.018, s, e, 8, True)
    view((0, 0, 0.38), 4.1, 60, 0, 16)


def barrel_():
    w = _mat("BarrelW", lambda: noise_mat("BarrelW", (0.30, 0.17, 0.08), (0.48, 0.29, 0.14), 4, 0.6, 0.3, 0.3, 30, coat=0.2))
    lathe([(0.0, 0.03), (0.30, 0.03), (0.32, 0.0), (0.385, 0.25), (0.40, 0.45), (0.385, 0.65), (0.32, 0.90), (0.30, 0.87), (0.0, 0.87)], (0, 0, 0), w, n=48)
    for z, r in ((0.10, 0.352), (0.30, 0.393), (0.60, 0.393), (0.80, 0.352)):
        lathe([(r, z - 0.03), (r + 0.012, z - 0.03), (r + 0.012, z + 0.03), (r, z + 0.03)], (0, 0, 0), ST(0.4), n=48, cap=False)
    view((0, 0, 0.45), 3.4, 60, 0, 14)


def bank_():
    bank((0, 0, 0), 24, 1.0, "BANK")
    view((0, 0, 3.0), 32, 62, 0, 9)


def bag_():
    cash_bag((0, 0, 0), 1.0, None, 2)
    view((0, 0, 0.16), 2.3, 60, 0, 18)


def missile_():
    missile((0, 0, 0), 1.0, (0, 0, 0))
    kit3.bpy.context.view_layer.update()
    zz = [(c.matrix_world @ Vector(b)).z for c in kit3.bpy.data.objects if c.type == "MESH" for b in c.bound_box]
    m_ = (min(zz) + max(zz)) / 2
    view((0, 0, m_), (max(zz) - min(zz)) * 1.95, 60, 0, 4)


def cuffs_():
    handcuffs((0, 0, 0), 1.0, (0, 0, 0))
    view((0, 0, 0), 1.6, 60, 0, 40)


def ship_():
    """East Indiaman with full sails, sailing to the right"""
    wood_ = _mat("ShipW", lambda: noise_mat("ShipW", (0.22, 0.11, 0.05), (0.36, 0.20, 0.10), 4, 0.55, 0.3, 0.2, 20, coat=0.2))
    dk = M("ShipD", (0.05, 0.045, 0.04), 0.5)
    ye = M("ShipY", (0.80, 0.55, 0.18), 0.5)
    sail = _mat("Sail", lambda: noise_mat("Sail", (0.86, 0.82, 0.72), (0.96, 0.94, 0.87), 2.5, 0.9, 0.08, 0.15, 20))
    rings = []
    for u in np.linspace(0, 1, 26):
        x = -2.15 + 4.3 * u
        w = 0.56 * (1 - max(0, (u - 0.62) / 0.38) ** 2.2) * (1 - 0.34 * max(0, (0.24 - u) / 0.24) ** 1.6)
        w = max(0.012, w)
        zt = 0.55 + 0.34 * (2 * u - 1) ** 2 + (0.26 if u < 0.24 else 0.0)
        d = 0.62 * (1 - max(0, (u - 0.80) / 0.20) ** 2 * 0.75)
        ring = []
        for a in np.linspace(0, math.pi, 17):
            q = math.sin(a) ** 0.55
            e = q * (0.5 + 0.5 * math.sin(a))
            ring.append((x + 0.42 * max(0, (u - 0.86) / 0.14) ** 1.5 * (1 - e) - 0.62 * max(0, (u - 0.72) / 0.28) ** 2 * e, w * math.copysign(abs(math.cos(a)) ** 0.72, math.cos(a)) * (1 - 0.10 * (1 - q)), zt - (zt + d) * e))
        rings.append(ring)
    loft(rings, wood_, cap=True, closed=True, name="Hull")
    for k, (z, r) in enumerate(((0.42, 0.022), (0.20, 0.018), (0.60, 0.02))):
        for s in (-1, 1):
            P = []
            for u in np.linspace(0.02, 0.93, 26):
                x = -2.15 + 4.3 * u
                w = 0.56 * (1 - max(0, (u - 0.62) / 0.38) ** 2.2) * (1 - 0.34 * max(0, (0.24 - u) / 0.24) ** 1.6)
                P.append((x, s * (w * 1.0 + 0.012), z - 0.05 + 0.30 * (2 * u - 1) ** 2 * (0.6 + k * 0.1)))
            tube(P, r, ye if k == 0 else dk, None, 8)
    for q in range(9):
        u = 0.20 + 0.066 * q
        x = -2.15 + 4.3 * u
        box((0.12, 1.16, 0.12), (x, 0, 0.28 + 0.24 * (2 * u - 1) ** 2), dk, 0.01)
    for q in range(4):
        box((0.05, 0.13, 0.17), (-2.13, -0.27 + 0.18 * q, 0.72), ye, 0.01)

    def sail_(x, z0, z1, w0, w1, b):
        n = 12
        V, F = [], []
        br = math.radians(-40)                                         # braced yards: the sails show their face
        cb, sb = math.cos(br), math.sin(br)
        for i in range(n + 1):
            for j in range(n + 1):
                a, c = i / n, j / n
                w = w0 + (w1 - w0) * a
                bul = b * math.sin(math.pi * c) ** 0.8 * math.sin(math.pi * (0.12 + 0.80 * a)) ** 0.8
                px, py = bul, (c - 0.5) * w
                V.append((x + px * cb - py * sb, px * sb + py * cb, z0 + (z1 - z0) * a - 0.06 * math.sin(math.pi * c) * (1 - a)))
        for i in range(n):
            for j in range(n):
                p = i * (n + 1) + j
                F.append((p, p + 1, p + n + 2, p + n + 1))
        mesh("Sail", V, F, sail, solid=0.012)
        cyl(0.028, w1 * 1.08, (x, 0, z1 + 0.02), dk, (90, 0, -40))
        cyl(0.030, w0 * 1.06, (x, 0, z0 - 0.02), dk, (90, 0, -40))
    for x, h, s in ((-1.15, 3.35, 0.82), (0.05, 3.95, 1.0), (1.15, 3.55, 0.88)):
        cyl(0.045, h, (x, 0, 0.4), wood_, r2=0.02, origin="b")
        z = 0.95
        for w0, w1, dh in ((1.75, 1.60, 1.05), (1.58, 1.25, 0.95), (1.20, 0.85, 0.68)):
            sail_(x + 0.05, z, z + dh * s, w0 * s, w1 * s, 0.34 * s)
            z += dh * s + 0.09
    tube([(2.0, 0, 0.90), (3.0, 0, 1.45)], 0.035, wood_, rs=[0.045, 0.02])
    for a, b in (((2.95, 0, 1.42), (1.17, 0, 3.6)), ((2.45, 0, 1.18), (1.17, 0, 2.7))):
        V = [a, b, (1.45, 0.14, 1.25)]
        mesh("Jib", V, [(0, 1, 2)], sail, solid=0.01)
    red, wh = M("FlagR", (0.75, 0.03, 0.05), 0.7), M("FlagW", (0.95, 0.95, 0.95), 0.7)
    for i in range(9):                                                 # striped company flag
        P0 = [(-2.15 - 0.92 * u, 0.05 * math.sin(u * 7), 1.42 + 0.072 * i + 0.05 * math.sin(u * 5)) for u in np.linspace(0, 1, 14)]
        V = P0 + [(x, y, z + 0.074) for x, y, z in P0]
        mesh("Fl", V, [(j, j + 1, j + 15, j + 14) for j in range(13)], red if i % 2 == 0 else wh, solid=0.006)
    cyl(0.02, 1.35, (-2.13, 0, 0.85), dk, origin="b")
    view((0.15, 0, 1.75), 17.5, 62, -24, 7, 1.0)


def plane_():
    m = M("PlW", (0.92, 0.93, 0.95), 0.3, 0.5, 0.0, 0.5)
    b = M("PlB", (0.10, 0.25, 0.60), 0.3, 0.5, 0.0, 0.5)
    prof = [(0.0, -1.0), (0.05, -0.96), (0.10, -0.80), (0.115, -0.5), (0.115, 0.55), (0.10, 0.72), (0.05, 0.98), (0.0, 1.02)]
    lathe(prof, (0, 0, 0), m, (0, 90, 0), n=32)
    for s in (-1, 1):
        extrude([(0.18, 0), (-0.22, 0), (-0.52, s * 1.0), (-0.36, s * 1.0)][::s], 0.02, (0, 0, -0.03), m, bevel=0.004)
        extrude([(-0.72, 0), (-0.92, 0), (-1.02, s * 0.36), (-0.92, s * 0.36)][::s], 0.015, (0, 0, 0.02), m, bevel=0.003)
        cyl(0.05, 0.22, (-0.02, s * 0.36, -0.09), b, (0, 90, 0))
    extrude([(-0.68, 0.05), (-0.94, 0.05), (-1.04, 0.42), (-0.93, 0.42)], 0.018, (0, 0.009, 0), b, (90, 0, 0), bevel=0.003)
    view((0, 0, 0), 9.0, 62, -14, 50)


# ------------------------------------------------------------------ people
def _pose(P, clip="77_02", start=2.0, face=0, at=(0, 0), **k):
    P.mocap(clip, 1, 4, start=start, face=face, at=at, inplace=True, **k)
    return P


def folk(center, dist, lens=70, el=4, az=0):
    view(center, dist, lens, az, el, 0.80, 0.95)


def cops_():
    P = Person("Cop0", "police", fingers=0.35, beard="moustache", skin="light", hair="black")
    _pose(P, start=3.0, face=14, at=(-0.36, 0), look=lambda f: ((-0.5, -4, 1.55), 0.9))
    Q = Person("Cop1", "police", fingers=0.35, beard="moustache", skin="tan", hair="brown", belly=0.7, scale=0.97)
    _pose(Q, start=9.0, face=-12, at=(0.38, 0.05), look=lambda f: ((0.4, -4, 1.5), 0.9))
    folk((0, 0, 0.92), 4.8)


def hacker_():
    P = Person("Hk", "hoodie", fingers=0.45)
    _pose(P, "114_05", 3.0, 0, (0, 0.55), look=lambda f: ((0.05, -0.6, 1.02), 0.9),
          ik={"R": lambda f: ((-0.16, 0.02, 0.80), 1, (0.12, -1, -0.10), (0, 0, -1)), "L": lambda f: ((0.16, 0.02, 0.80), 1, (-0.12, -1, -0.10), (0, 0, -1))})
    box((1.25, 0.60, 0.05), (0, 0.0, 0.72), M("DeskH", (0.10, 0.10, 0.11), 0.4), 0.01)
    lp = M("Lap", (0.42, 0.43, 0.46), 0.35, 0.5, 0.8)
    box((0.40, 0.27, 0.016), (0, -0.06, 0.755), lp, 0.006)
    box((0.40, 0.012, 0.27), (0, -0.235, 0.885), lp, 0.006, (14, 0, 0))
    light("AREA", (0, -0.17, 0.93), 9, 0.34, (0.45, 1.0, 0.72), (0, 0.5, 1.25))
    folk((0, 0, 1.06), 3.4, 70, 6)


def thief_():
    P = Person("T", "thief", fingers=0.85)
    _pose(P, "104_35", 0.6, 62, (0, 0), look=lambda f: ((-0.6, -4, 1.45), 0.8), ik={"R": lambda f: ((-0.10, -0.20, 1.42), 1, (-0.35, 0.4, 0.85), (-0.3, 0.9, 0.2))})
    b = cash_bag((0, 0, 0), 0, 1.0) if False else None  # noqa: F841
    sc = 0.36
    tube([(-0.10, -0.24, 1.44), (-0.16, 0.02, 1.52), (-0.24, 0.20, 1.40)], 0.05, M("SackN", (0.52, 0.40, 0.24), 0.9))
    sphere(sc, (-0.34, 0.34, 1.06), M("SackN", (0.52, 0.40, 0.24), 0.9), None, 40)
    folk((-0.05, 0, 0.92), 4.9)


def suit_():
    P = Person("St", "suit", hair_style="short", hair="black", beard="moustache", skin="tan", fingers=0.3)
    _pose(P, start=2.0, face=0, look=lambda f: ((0, -5, 1.6), 0.9))
    folk((0, 0, 0.92), 4.7)


def hero_():
    P = Person("Man", "tshirt", fingers=0.12)
    _pose(P, start=2.0, face=0, look=lambda f: ((0.15, -4, 1.75), 0.9),
          ik={"R": lambda f: ((-0.44, -0.26, 1.12), 1, (-0.75, -0.55, 0.25), (0, 0.15, 1), (-0.4, 0.2, -1)), "L": lambda f: ((0.44, -0.26, 1.12), 1, (0.75, -0.55, 0.25), (0, 0.15, 1), (0.4, 0.2, -1))})
    folk((0, 0, 0.92), 4.7)


def farmer_():
    P = Person("Fm", "tshirt", skin="brown", hair="black", beard="moustache", fingers=0.35, top=("long", (0.88, 0.85, 0.77)), pants=(0.84, 0.81, 0.73))
    _pose(P, start=5.0, face=10, look=lambda f: ((0.6, -4, 1.5), 0.9))
    folk((0, 0, 0.92), 4.7)


def boss_():
    P = Person("Boss", "suit", fingers=0.3, hair="grey", hair_style="receding", belly=0.9, glasses=True)
    _pose(P, start=7.0, face=-8, look=lambda f: ((-0.5, -4, 1.6), 0.9))
    folk((0, 0, 0.92), 4.7)


SP = {k[:-1]: v for k, v in list(globals().items()) if k.endswith("_") and callable(v) and not k.startswith("_") and getattr(v, "__module__", "") == __name__}


def main():
    import cv2
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:] or SP:
        sc = kit3.reset(1, 48)
        import pr
        import pr2
        for md in (pr, pr2):
            for a in ("_MATS", "MATS", "_M"):
                if isinstance(getattr(md, a, None), dict):
                    getattr(md, a).clear()
        SP[n]()
        sc.render.film_transparent = True
        sc.cycles.max_bounces, sc.cycles.diffuse_bounces, sc.cycles.glossy_bounces = 8, 3, 6
        sc.cycles.denoising_quality, sc.cycles.denoising_prefilter = "HIGH", "ACCURATE"
        sc.render.resolution_x = sc.render.resolution_y = 1000
        sc.render.resolution_percentage = 100
        im = sc.render.image_settings
        im.file_format, im.color_mode, im.color_depth = "PNG", "RGBA", "8"
        p = f"{OUT}/{n}.png"
        sc.render.filepath = p
        kit3.bpy.ops.render.render(write_still=True)
        a = cv2.imread(p, -1)
        ys, xs = np.where(a[..., 3] > 10)
        print(n, a.shape, "content", xs.min(), xs.max(), ys.min(), ys.max(), flush=True)
        cv2.imwrite(p, a[max(0, ys.min() - 3):ys.max() + 4, max(0, xs.min() - 3):xs.max() + 4])


if __name__ == "__main__":
    main()
