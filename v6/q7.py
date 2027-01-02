"""Props for the chapter "1": stamp, cycad, press, scales, market, laboratory, kitchen"""
import os

from q6 import *  # noqa: F401,F403
import k5
import pr2
import x6
from p6 import (S, Vector, arc6, bpy, box, cyl, ease, empty, glass6, goldm, hide, ink, key, kit3, link, math, mesh, mat6, moustache, np, number, path, perform, pr4, random, say, sphere, torus, track, tube)  # noqa: F401
from q6 import sexsign  # noqa: F401
T6 = f"{x6.R}/assets/tex6"


def stamp6(loc=(0, 0, 0), w=1.0, rz=0, parent=None, curl=0.05, glow=0.12, name="Stamp6"):
    """the one-cent stamp standing upright, front towards -y, w wide, centre at loc"""
    e = empty(loc, name, parent)
    e.rotation_euler.z = math.radians(rz)
    x0, x1, y0, y1 = 0.088, 0.912, 0.075, 0.925                                # part of the picture that is used
    asp = 1400 * (x1 - x0) / (1180 * (y1 - y0))
    h = w / asp
    cu = 0.155
    n = 28

    def half(y):                                                               # half width of the eight-cornered outline at the height y (-.5 .. .5)
        d = max(0.0, abs(y) - (0.5 - cu * 1.15)) / (cu * 1.15)
        return 0.5 - cu * d
    V, UV = [], []
    g = random.Random(3)
    jag = [[g.uniform(-0.004, 0.004) for _ in range(2)] for _ in range(n + 1)]
    for j in range(n + 1):
        y = -0.5 + j / n
        for i in range(n + 1):
            x = (-1 + 2 * i / n) * (half(y) + jag[j][i > n / 2] * (i in (0, n)))
            V.append((x * w, -curl * w * (4 * x * x - 0.35) * 0.5 + 0.02 * w * math.sin(5 * y + 3 * x), y * h))
            UV.append((x0 + (x + 0.5) * (x1 - x0), y0 + (y + 0.5) * (y1 - y0)))
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)]
    m = kit3.img_mat("Stamp6M", f"{T6}/stamp.png", 0.8, 0.2, emission=glow)
    bk = kit3.noise_mat("Stamp6B", (0.70, 0.52, 0.52), (0.82, 0.68, 0.64), 5, 0.9)
    o = mesh("StF", V, F, m, parent=e, uv=UV)
    b = mesh("StB", [(x, y + 0.006 * w, z) for x, y, z in V], [f[::-1] for f in F], bk, parent=e)
    b.visible_shadow = False
    del o
    return e


def cycad(loc=(0, 0, 0), s=1.0, seed=1, parent=None, h=2.0, leaves=34, cones=3, r=0.27, L_=1.75, col=((0.08, 0.24, 0.10), (0.20, 0.42, 0.17)), me=None):
    """the lonely plant: thick scaly trunk, crown of stiff arching feather leaves, orange cones (a male); me = mesh of an earlier one to copy"""
    e = empty(loc, "Cycad", parent)
    e.scale = (s,) * 3
    e.rotation_euler.z = seed * 1.3
    if me:
        for q in me:
            o = link(bpy.data.objects.new("CyC", q))
            o.parent = e
        return e, me
    g = random.Random(seed)
    bark = kit3.noise_mat("CyB", (0.26, 0.19, 0.13), (0.44, 0.34, 0.24), 7, 0.95, 0.1, 0.7, 20, dist=0.03)
    lf = kit3.noise_mat(f"CyL{col}", col[0], col[1], 1.8, 0.35, 0.45)
    V, F = [], []
    n, k = 64, int(h / 0.035)
    for j in range(k + 1):                                                     # trunk with the diamond pattern of fallen leaves
        z = h * j / k
        for i in range(n):
            a = 2 * math.pi * i / n
            d = abs(math.sin(a * 7 + z * 13)) * abs(math.sin(a * 7 - z * 13))
            q = r * (1.0 + 0.10 * math.sin(z * 2.1 + seed) + 0.16 * (1 - z / h) ** 6) + 0.050 * d ** 0.6
            V.append((q * math.cos(a), q * math.sin(a), z))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)]
    F.append(tuple(range(k * n, (k + 1) * n)))
    out = [mesh("CyT", V, F, bark, parent=e).data]
    V, F = [], []
    for b in range(leaves):
        ring = b / leaves
        az = b * 2.39996
        el0 = math.radians(82 - 62 * ring ** 0.8 + g.uniform(-4, 4))           # inner leaves stand up, outer ones spread
        le = L_ * (0.80 + 0.30 * math.sin(math.pi * (0.25 + 0.7 * ring))) * g.uniform(0.94, 1.06)
        m = 26
        P = []
        p, el = Vector((0.10 * math.cos(az), 0.10 * math.sin(az), h - 0.02)), el0
        ca, sa = math.cos(az), math.sin(az)
        for i in range(m + 1):
            P.append((p.copy(), el))
            el -= (1.35 / m) * (0.35 + 1.3 * i / m)
            p = p + Vector((math.cos(el) * ca, math.cos(el) * sa, math.sin(el))) * (le / m)
        sd = Vector((-sa, ca, 0))
        for i in range(m):                                                     # midrib
            a0, a1 = P[i][0], P[i + 1][0]
            w0, w1 = 0.016 * (1 - i / m) + 0.003, 0.016 * (1 - (i + 1) / m) + 0.003
            q = len(V)
            V += [a0 - sd * w0, a0 + sd * w0, a1 + sd * w1, a1 - sd * w1]
            F.append((q, q + 1, q + 2, q + 3))
        for i in range(2, m * 2):                                              # leaflets
            t = i / (m * 2)
            j = min(m - 1, int(t * m))
            u = t * m - j
            c = P[j][0].lerp(P[j + 1][0], u)
            el = P[j][1]
            f = Vector((math.cos(el) * ca, math.cos(el) * sa, math.sin(el)))
            up = sd.cross(f)
            ln = 0.27 * le / 1.75 * max(0.05, math.sin(math.pi * (0.10 + 0.86 * t))) ** 0.6
            for sg in (-1, 1):
                d = (sd * sg * 0.86 + f * (0.42 + 0.3 * t) + up * 0.22).normalized()
                w = f * 0.0175
                q = len(V)
                V += [c - w * 0.6, c + d * ln * 0.45 - w, c + d * ln, c + d * ln * 0.45 + w, c + w * 0.6]
                F.append((q, q + 1, q + 2, q + 3, q + 4) if sg > 0 else (q + 4, q + 3, q + 2, q + 1, q))
    out.append(mesh("CyLv", V, F, lf, parent=e, smooth=False).data)
    if cones:
        V, F = [], []
        for c in range(cones):
            a = 2 * math.pi * c / cones + 0.5
            b = Vector((0.13 * math.cos(a), 0.13 * math.sin(a), h - 0.02))
            ax = Vector((0.40 * math.cos(a), 0.40 * math.sin(a), 1)).normalized()
            n_, k_ = 26, 46
            q = len(V)
            x_ = ax.orthogonal().normalized()
            y_ = ax.cross(x_)
            hh = 1.02 * g.uniform(0.9, 1.1)
            for j in range(k_ + 1):
                t = j / k_
                for i in range(n_):
                    an = 2 * math.pi * i / n_
                    rr = 0.098 * max(0.02, math.sin(math.pi * (0.10 + 0.90 * t) ** 0.85)) ** 0.55 * (1 if t < 1 else 0.05)
                    rr += 0.014 * (abs(math.sin(an * 6.5 + t * 34)) * abs(math.sin(an * 6.5 - t * 34))) ** 0.7
                    V.append(b + ax * (hh * t) + (x_ * math.cos(an) + y_ * math.sin(an)) * rr)
            F += [(q + j * n_ + i, q + j * n_ + (i + 1) % n_, q + (j + 1) * n_ + (i + 1) % n_, q + (j + 1) * n_ + i) for j in range(k_) for i in range(n_)]
        out.append(mesh("CyCo", V, F, mat6("CyCone", (0.98, 0.52, 0.07), 0.45, 0.4), parent=e).data)
    return e, out


def magnifier(s=1.0, parent=None, loc=(0, 0, 0)):
    """looking glass: ring in the xz plane round the origin, handle downwards"""
    e = empty(loc, "Magni", parent)
    e.scale = (s,) * 3
    torus(0.30, 0.030, (0, 0, 0), goldm(), (90, 0, 0), e)
    cyl(0.29, 0.016, (0, 0, 0), glass6("LensG", (0.975, 0.99, 1.0), (0.80, 0.90, 0.97), 2.2, 0.5), (90, 0, 0), e, 64)
    cyl(0.024, 0.10, (0, 0, -0.37), goldm(), parent=e, n=20)
    cyl(0.036, 0.36, (0, 0, -0.58), mat6("MgH", (0.26, 0.12, 0.06), 0.3, 0.5, coat=0.5), parent=e, n=24, bevel=0.012)
    return e


def balance6(loc, seq, N, s=1.0, parent=None, span=1.5, h=2.5, pan=0.62):
    """beam scales; seq = [(frame, angle in degrees)] with + = the right side sinks; returns (root, left pan, right pan)"""
    e = empty(loc, "Balance", parent)
    e.scale = (s,) * 3
    go, dk = goldm("BalG", 0.28, 0.04), mat6("BalD", (0.14, 0.09, 0.06), 0.35, 0.5, coat=0.5)
    cyl(0.62, 0.10, (0, 0, 0.05), dk, parent=e, n=64, bevel=0.02)
    cyl(0.50, 0.08, (0, 0, 0.14), go, parent=e, n=64, bevel=0.02)
    kit3.lathe([(0.10, 0.18), (0.055, 0.30), (0.045, 0.9), (0.075, 1.0), (0.045, 1.1), (0.040, h - 0.1), (0.070, h - 0.02), (0.001, h + 0.05)], (0, 0, 0), go, (0, 0, 0), e, 32)
    bm = empty((0, 0, h), "Beam", e)
    V = [(-span, 0, 0), (-span * 0.5, 0, 0.055), (0, 0, 0.11), (span * 0.5, 0, 0.055), (span, 0, 0)]
    tube(V, 0.036, go, bm, 12)
    sphere(0.085, (0, 0, 0.11), go, bm, 24)
    box((0.018, 0.018, 0.42), (0, -0.06, -0.20), mat6("NdR", (0.88, 0.07, 0.07), 0.4), 0.002, parent=bm)
    fs = list(range(0, N + 3))
    v = u = 0.0
    A = []
    v = seq[0][1]
    for f in fs:
        t = [b for a, b in seq if f >= a]
        t = t[-1] if t else seq[0][1]
        for _ in range(4):
            u += (26.0 * (t - v) - 3.2 * u) / 120
            v += u / 120 * 4
        A.append(v)
    x6.curves(bm, "rotation_euler", fs, [(0, math.radians(a), 0) for a in A])
    out = []
    for sg in (-1, 1):
        p = empty((0, 0, 0), "Pan", e)
        x6.curves(p, "location", fs, [(sg * span * math.cos(math.radians(a)), 0, h - sg * span * math.sin(math.radians(a))) for a in A])
        dz = 1.25
        for k in range(3):
            a = 2 * math.pi * k / 3 + 0.5
            tube([(0, 0, 0), (pan * 0.94 * math.cos(a), pan * 0.94 * math.sin(a), -dz)], 0.007, go, p, 6)
        kit3.lathe([(0.001, -dz - 0.07), (pan * 0.6, -dz - 0.055), (pan * 0.92, -dz - 0.015), (pan, -dz + 0.02), (pan * 0.985, -dz + 0.025), (pan * 0.90, -dz), (pan * 0.6, -dz - 0.035), (0.001, -dz - 0.05)], (0, 0, 0), go, (0, 0, 0), p, 56)
        q = empty((0, 0, -dz - 0.045), "On", p)
        out.append(q)
    return e, out[0], out[1]


def tumble(r=0.42, seed=1, parent=None):
    """tumbleweed: a loose ball of dry twigs"""
    g = random.Random(seed)
    e = empty((0, 0, 0), "Tumble", parent)
    m = mat6("Twig", (0.60, 0.44, 0.24), 0.9, 0.1)
    for i in range(46):
        a = Vector((g.gauss(0, 1), g.gauss(0, 1), g.gauss(0, 1))).normalized()
        b = a.orthogonal().normalized()
        q = Quaternion(a, g.uniform(0, 6.28))
        b = q @ b
        c = a.cross(b)
        st, le = g.uniform(0, 6.28), g.uniform(1.6, 4.2)
        rr = r * g.uniform(0.55, 1.0)
        pts = [tuple(a * rr * 0.25 * math.sin(3 * t) + (b * math.cos(st + le * t) + c * math.sin(st + le * t)) * rr * (1 + 0.08 * math.sin(9 * t + i))) for t in [j / 8 for j in range(9)]]
        tube(pts, r * 0.014, m, e, 5)
    return e


def bouncer(o, x0, x1, y, r, f0, f1, N, hop=0.5, n=5, z=0.0):
    """rolls and hops along x like a tumbleweed"""
    def fn(f):
        u = (f - f0) / (f1 - f0)
        x = x0 + (x1 - x0) * u
        h = abs(math.sin(math.pi * n * u)) ** 0.9 * hop * (0.7 + 0.3 * math.sin(7 * u))
        return dict(loc=(x, y + 0.2 * math.sin(5 * u), z + r + h), rot=(20 * math.sin(6 * u), math.degrees((x - x0) / r) * 0.8, 15 * math.sin(4 * u)))
    track(o, fn)
    hide(o, f0, f1)
    return o


def snowflake(loc, r=0.5, parent=None):
    from kit3 import extrude
    e = empty(loc, "Flake", parent)
    m = mat6("FlakeM", (0.80, 0.91, 1.0), 0.15, 0.6, coat=0.6)
    for i in range(6):
        a = empty((0, 0, 0), "Arm", e)
        a.rotation_euler = (0, math.radians(60 * i), 0)
        box((0.085 * r, 0.10 * r, r), (0, 0, r / 2), m, 0.012 * r, parent=a)
        for z, w in ((0.42, 0.30), (0.64, 0.24), (0.84, 0.13)):
            for sg in (-1, 1):
                b = box((0.062 * r, 0.085 * r, w * r), (sg * w * r * 0.35, 0, z * r + w * r * 0.30), m, 0.01 * r, parent=a)
                b.rotation_euler = (0, math.radians(58 * sg), 0)
    P = [(0.17 * r * math.cos(math.radians(60 * i + 30)), 0.17 * r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    extrude(P, 0.12 * r, (0, 0.06 * r, 0), m, (90, 0, 0), e, 0.01 * r)
    return e


def sock(loc, s=1.0, rz=0, parent=None):
    """one sock without its partner"""
    e = empty(loc, "Sock", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    P = [(0, 0, 1.05), (0, 0, 0.85), (0, 0, 0.60), (0.01, 0, 0.36), (0.05, 0, 0.20), (0.16, 0, 0.115), (0.32, 0, 0.105), (0.46, 0, 0.100), (0.53, 0, 0.105)]
    R_ = [0.150, 0.146, 0.138, 0.142, 0.155, 0.128, 0.112, 0.100, 0.045]
    n, m, V, C = 28, 46, [], []
    t0 = np.linspace(0, 1, len(P))
    tt = np.linspace(0, 1, m)
    Q = np.stack([np.interp(tt, t0, [p[i] for p in P]) for i in range(3)], 1)
    for _ in range(3):
        Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    rr = np.interp(tt, t0, R_)
    for j in range(m):
        d = Q[min(m - 1, j + 1)] - Q[max(0, j - 1)]
        d /= np.linalg.norm(d)
        u = np.array([0, 1.0, 0])
        w = np.cross(d, u)
        for i in range(n):
            a = 2 * math.pi * i / n
            V.append(tuple(Q[j] + rr[j] * (0.80 * u * math.cos(a) + w * math.sin(a))))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    for j in range(m - 1):
        C += [1 if j < 5 or j > m - 7 or 21 <= j <= 26 else (2 if (j // 3) % 2 else 0)] * n
    F.append(tuple(range((m - 1) * n, m * n)))
    C.append(1)
    mesh("SockM", V, F, None, parent=e, mats=[mat6("SkA", (0.95, 0.94, 0.90), 0.95, 0.1), mat6("SkB", (0.86, 0.16, 0.20), 0.95, 0.1), mat6("SkC", (0.16, 0.42, 0.78), 0.95, 0.1)], idx=C)
    return e


def trophy(loc, s=1.0, txt="1", parent=None):
    e = empty(loc, "Trophy", parent)
    e.scale = (s,) * 3
    go = goldm()
    cyl(0.25, 0.16, (0, 0, 0.08), mat6("TrB", (0.12, 0.08, 0.06), 0.3, 0.5, coat=0.5), parent=e, n=48, bevel=0.015)
    kit3.lathe([(0.17, 0.16), (0.15, 0.19), (0.05, 0.25), (0.035, 0.36), (0.06, 0.42), (0.16, 0.50), (0.25, 0.64), (0.285, 0.84), (0.295, 0.98), (0.28, 0.98), (0.268, 0.84), (0.235, 0.66), (0.001, 0.55)], (0, 0, 0), go, (0, 0, 0), e, 64)
    for sg in (-1, 1):
        tube([(sg * 0.275, 0, 0.90), (sg * 0.42, 0, 0.92), (sg * 0.45, 0, 0.78), (sg * 0.36, 0, 0.62), (sg * 0.22, 0, 0.58)], 0.024, go, e, 12)
    say(txt, (0, -0.300, 0.66), 0.22, mat6("TrT", (0.12, 0.08, 0.06), 0.4), depth=0.02, parent=e)
    return e


def handpress(loc, pulls, N, parent=None, s=1.0):
    """iron hand press of the 1850s; pulls = frames at which the lever is pulled. Returns (root, bed top as a point, lever hand point fn)"""
    e = empty(loc, "Press", parent)
    e.scale = (s,) * 3
    ir, br, wd = mat6("PrI", (0.12, 0.13, 0.15), 0.35, 0.5, coat=0.3), goldm(), kit3.noise_mat("PrW", (0.40, 0.24, 0.13), (0.55, 0.35, 0.20), 3, 0.6)
    for sx in (-1, 1):
        kit3.lathe([(0.13, 0.0), (0.11, 0.06), (0.075, 0.12), (0.065, 0.5), (0.085, 0.72), (0.065, 0.95), (0.065, 1.55), (0.09, 1.62), (0.09, 1.78), (0.001, 1.80)], (sx * 0.56, 0, 0), ir, (0, 0, 0), e, 28)
        sphere(0.075, (sx * 0.56, 0, 1.86), br, e, 20)
    box((1.30, 0.20, 0.20), (0, 0, 1.64), ir, 0.03, parent=e)
    from kit3 import extrude
    P = [(0.55 * math.cos(a), 0.30 * math.sin(a)) for a in np.linspace(0, math.pi, 24)]
    extrude(P, 0.10, (0, 0.05, 1.72), ir, (90, 0, 0), e, 0.01)
    cyl(0.14, 0.03, (0, -0.062, 1.86), br, (90, 0, 0), e, 40)
    box((1.05, 1.90, 0.10), (0, 0, 0.72), wd, 0.015, parent=e)
    for y in (-0.8, 0.8):
        for x in (-0.44, 0.44):
            box((0.09, 0.09, 0.70), (x, y, 0.35), wd, 0.01, parent=e)
    box((0.82, 1.05, 0.06), (0, 0, 0.80), ir, 0.01, parent=e)
    fs = list(range(0, N + 3))

    def pr(f):
        return max([0.0] + [ease((f - p) / 7, "s") * (1 - ease((f - p - 10) / 8, "s")) for p in pulls])
    pl = empty((0, 0, 0), "Platen", e)
    box((0.80, 0.80, 0.09), (0, 0, 1.10), ir, 0.015, parent=pl)
    cyl(0.07, 0.46, (0, 0, 1.34), br, parent=pl, n=28)
    x6.curves(pl, "location", fs, [(0, 0, -0.185 * pr(f)) for f in fs])
    lv = empty((0.16, -0.10, 1.40), "Lever", e)
    tube([(0, 0, 0), (0.25, -0.05, 0.0), (0.45, -0.08, -0.08), (0.62, -0.10, -0.20)], 0.022, ir, lv, 12)
    cyl(0.034, 0.26, (0.74, -0.12, -0.20), wd, (0, 90, -10), lv, 20, bevel=0.01)
    A = lambda f: -18 - 62 * pr(f)                                             # noqa: E731
    x6.curves(lv, "rotation_euler", fs, [(0, 0, math.radians(A(f))) for f in fs])

    def grip(f):
        a = math.radians(A(f))
        x, y = 0.74, -0.12
        return Vector(loc) + Vector((0.16 + x * math.cos(a) - y * math.sin(a), -0.10 + x * math.sin(a) + y * math.cos(a), 1.20)) * s
    return e, 0.83 * s, grip


def trunk6(loc, rz=0, s=1.0, parent=None, open_=100):
    """old travelling chest with an open round lid"""
    e = empty(loc, "Trunk", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    wd, br, dk = kit3.noise_mat("TkW", (0.36, 0.20, 0.10), (0.50, 0.30, 0.16), 3, 0.55, 0.3, 0.1, 20, dist=0.01), goldm("TkB", 0.35, 0.02), mat6("TkD", (0.10, 0.06, 0.04), 0.9)
    w, d, h = 1.05, 0.62, 0.50
    for y in (-d / 2, d / 2):
        box((w, 0.04, h), (0, y, h / 2), wd, 0.01, parent=e)
    for x in (-w / 2, w / 2):
        box((0.04, d, h), (x, 0, h / 2), wd, 0.01, parent=e)
    box((w, d, 0.04), (0, 0, 0.03), dk, 0, parent=e)
    for x in (-0.36, 0.36):
        box((0.07, 0.05, h + 0.01), (x, -d / 2 - 0.003, h / 2), br, 0.006, parent=e)
    box((0.13, 0.03, 0.13), (0, -d / 2 - 0.025, h - 0.06), br, 0.01, parent=e)
    li = empty((0, d / 2, h), "Lid", e)
    n = 20
    V, F = [], []
    for t in (0.0, 0.04):
        for i in range(n + 1):
            a = math.pi * i / n
            for x in (-w / 2 - 0.02, w / 2 + 0.02):
                V.append((x, -d / 2 + (d / 2 + 0.02 - t) * math.cos(a) * -1, (0.24 - t) * math.sin(a)))
    m = 2 * (n + 1)
    for i in range(n):
        F += [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2), (m + 2 * i, m + 2 * i + 2, m + 2 * i + 3, m + 2 * i + 1), (2 * i, 2 * i + 2, m + 2 * i + 2, m + 2 * i), (2 * i + 1, m + 2 * i + 1, m + 2 * i + 3, 2 * i + 3)]
    mesh("LidM", V, F, wd, parent=li, smooth=False)
    for x in (-w / 2, w / 2):
        mesh("LidS", [(x, -d / 2 - (d / 2 + 0.01) * math.cos(math.pi * i / n), 0.23 * math.sin(math.pi * i / n)) for i in range(n + 1)], [tuple(range(n + 1))], wd, parent=li, smooth=False)
    li.rotation_euler.x = math.radians(-open_)
    return e


def shilling(loc, r=0.16, rz=0, parent=None):
    e = empty(loc, "Shil", parent)
    e.rotation_euler.z = math.radians(rz)
    m = mat6("Silver6", (0.80, 0.81, 0.83), 0.24, 0.5, metal=0.95)
    cyl(r, r * 0.16, (0, 0, 0), m, (90, 0, 0), e, 64, bevel=r * 0.03)
    torus(r * 0.93, r * 0.055, (0, -r * 0.08, 0), m, (90, 0, 0), e, 64, 10)
    dk = mat6("SilverD", (0.30, 0.31, 0.34), 0.35, 0.5, metal=0.9)
    say("1", (0, -r * 0.085, -r * 0.42), r * 0.84, dk, depth=r * 0.07, parent=e)
    for i in range(28):
        a = 2 * math.pi * i / 28
        sphere(r * 0.030, (r * 0.80 * math.sin(a), -r * 0.085, r * 0.80 * math.cos(a)), m, e, 8)
    return e


# ------------------------------------------------------------------ fire, mood, study
def flame6(loc, s=1.0, f0=0, f1=None, N=100, parent=None, seed=1, power=0, grow=5, n=3):
    """a living flame, about s high, root at loc; f0..f1 = while it burns (it grows and dies within `grow` frames); power = watts of the light that goes with it"""
    g = random.Random(seed)
    f1 = N + 3 if f1 is None else f1
    e = empty(loc, "Flame", parent)
    fl = empty((seed * 3.1, 0, 0), "Flow")
    key(fl, "location", [(0, (seed * 3.1, 0, 0), "LINEAR"), (N + 4, (seed * 3.1, 0.3 * N / 30, 1.5 * s * (N + 4) / 30), "LINEAR")])
    tx = bpy.data.textures.new(f"FlT{seed}", "CLOUDS")
    tx.noise_scale, tx.cloud_type, tx.noise_depth = 0.34 * s, "COLOR", 1

    def mt(nm, c0, c1, st, al):
        m = bpy.data.materials.get(nm)
        if m:
            return m
        m = bpy.data.materials.new(nm)
        m.use_nodes = True
        nt = m.node_tree
        for q in list(nt.nodes):
            if q.type != "OUTPUT_MATERIAL":
                nt.nodes.remove(q)
        A, L = (lambda t: nt.nodes.new("ShaderNode" + t)), nt.links.new
        at, rp, em, tr, mx, lw, pw = A("Attribute"), A("ValToRGB"), A("Emission"), A("BsdfTransparent"), A("MixShader"), A("LayerWeight"), A("Math")
        at.attribute_name = "hh"
        rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*kit3.srgb(c0), 1), (*kit3.srgb(c1), 1)
        L(at.outputs["Fac"], rp.inputs[0])
        L(rp.outputs[0], em.inputs[0])
        em.inputs[1].default_value = st
        lw.inputs[0].default_value = 0.5
        pw.operation = "POWER"
        L(lw.outputs["Facing"], pw.inputs[0])
        pw.inputs[1].default_value = 1.6
        mr = A("MapRange")
        mr.inputs[3].default_value, mr.inputs[4].default_value = al, 0.0
        L(pw.outputs[0], mr.inputs[0])
        L(mr.outputs[0], mx.inputs[0])
        L(tr.outputs[0], mx.inputs[1])
        L(em.outputs[0], mx.inputs[2])
        L(mx.outputs[0], next(q for q in nt.nodes if q.type == "OUTPUT_MATERIAL").inputs[0])
        return m
    mo, mi = mt("FlOut", (1.0, 0.58, 0.10), (0.96, 0.22, 0.03), 2.6, 0.95), mt("FlIn", (1.0, 0.93, 0.62), (1.0, 0.70, 0.16), 5.0, 1.0)
    pr_ = [(0.03, 0), (0.16, 0.05), (0.245, 0.16), (0.25, 0.28), (0.205, 0.45), (0.135, 0.63), (0.062, 0.82), (0.002, 1.0)]
    zz = np.linspace(0, 1, 26)
    rr = np.interp(zz, [q[1] for q in pr_], [q[0] for q in pr_])
    for k in range(n):
        t = empty((0, 0, 0) if k == 0 else (0.16 * s * math.cos(k * 2.6 + seed), 0.13 * s * math.sin(k * 2.6 + seed), 0), "Tg", e)
        h = s * (1.0 if k == 0 else g.uniform(0.50, 0.72))
        for m, q, dz in ((mo, 1.0, 0.0), (mi, 0.56, 0.015)):
            V = [(rr[j] * h * q * math.cos(2 * math.pi * i / 24), rr[j] * h * q * math.sin(2 * math.pi * i / 24), zz[j] * h * (q * 1.08 if q < 1 else 1) + dz * s) for j in range(26) for i in range(24)]
            F = [(j * 24 + i, j * 24 + (i + 1) % 24, (j + 1) * 24 + (i + 1) % 24, (j + 1) * 24 + i) for j in range(25) for i in range(24)]
            o = mesh("Tongue", V, F, m, parent=t)
            o.visible_shadow = False
            o.data.attributes.new("hh", "FLOAT", "POINT").data.foreach_set("value", np.repeat(zz, 24).astype(np.float32))
            vg = o.vertex_groups.new(name="h")
            for j in range(26):
                vg.add(list(range(j * 24, j * 24 + 24)), float(zz[j] ** 1.1), "REPLACE")
            md = o.modifiers.new("D", "DISPLACE")
            md.texture, md.texture_coords, md.texture_coords_object = tx, "OBJECT", fl
            md.direction, md.space, md.strength, md.mid_level, md.vertex_group = "RGB_TO_XYZ", "LOCAL", 0.95 * h, 0.5, "h"
        a = g.uniform(0, 6)
        fs = list(range(max(0, int(f0) - 1), int(min(f1, N + 2)) + 2))
        x6.curves(t, "scale", fs, [(1 + 0.06 * math.sin(f * 0.9 + a),) * 2 + (1 + 0.16 * math.sin(f * 0.55 + a) + 0.08 * math.sin(f * 1.3 + 2 * a),) for f in fs])
    G = lambda f: max(0.001, min(1, (f - f0) / grow, (f1 - f) / grow))        # noqa: E731
    fs = list(range(max(0, int(f0) - 1), int(min(f1, N + 2)) + 2))
    x6.curves(e, "scale", fs, [(G(f),) * 3 for f in fs])
    if power:
        li = kit3.light("POINT", (0, 0, 0.5 * s), power, 0.12 * s, (1.0, 0.58, 0.25))
        li.parent = e
        x6.curves(li.data, "energy", fs, [power * G(f) * (1 + 0.14 * math.sin(f * 0.8 + seed) + 0.10 * math.sin(f * 1.9)) for f in fs])
    x6.vis(e, f0, f1) if False else [hide(o, f0, f1) for o in e.children_recursive if o.type != "EMPTY"]
    return e


DAY6 = dict(hor=(0.945, 0.96, 0.98), top=(0.70, 0.81, 0.93), amb=0.60, ambc=(0.92, 0.95, 1.0), sun=2.6, sunc=(1.0, 0.965, 0.91))
EVE6 = dict(hor=(0.17, 0.13, 0.16), top=(0.06, 0.05, 0.09), amb=0.20, ambc=(1.0, 0.82, 0.66), sun=0.30, sunc=(1.0, 0.72, 0.50))


def mood(seq):
    """light of the whole scene over time: [(frame, DAY6-like dict), ...]; between two entries it glides"""
    w = bpy.context.scene.world.node_tree
    rp = next(n for n in w.nodes if n.type == "VALTORGB").color_ramp
    amb = next(b for b in (n for n in w.nodes if n.type == "BACKGROUND") if not b.inputs[0].is_linked)
    s, sg = x6.S["sun"], kit3.srgb
    for f, d in seq:
        for el, c in ((rp.elements[0], d["hor"]), (rp.elements[1], d["top"])):
            el.color = (*sg(c), 1)
            el.keyframe_insert("color", frame=f)
        amb.inputs[1].default_value, amb.inputs[0].default_value = d["amb"], (*sg(d["ambc"]), 1)
        amb.inputs[1].keyframe_insert("default_value", frame=f)
        amb.inputs[0].keyframe_insert("default_value", frame=f)
        s.data.energy, s.data.color = d["sun"], sg(d["sunc"])
        s.data.keyframe_insert("energy", frame=f)
        s.data.keyframe_insert("color", frame=f)


def boxset(items, mats, name="Boxes", parent=None, loc=(0, 0, 0)):
    """many boxes as one mesh: (cx, cy, cz, sx, sy, sz, material index[, lean about y in degrees])"""
    V, F, I = [], [], []
    for it in items:
        cx, cy, cz, sx, sy, sz, m = it[:7]
        a = math.radians(it[7]) if len(it) > 7 else 0
        q = len(V)
        for x in (-.5, .5):
            for y in (-.5, .5):
                for z in (-.5, .5):
                    X, Z = x * sx, z * sz
                    V.append((cx + X * math.cos(a) + Z * math.sin(a), cy + y * sy, cz - X * math.sin(a) + Z * math.cos(a)))
        for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            F.append(tuple(q + i for i in f))
            I.append(m)
    return mesh(name, V, F, None, loc, False, parent, mats=mats, idx=I)


def bookcase(loc, w=1.7, h=2.6, d=0.34, n=6, seed=1, parent=None, wood=None):
    g = random.Random(seed)
    wd = wood or kit3.noise_mat("BcW", (0.25, 0.13, 0.07), (0.38, 0.21, 0.12), 3, 0.45, 0.3)
    e = empty(loc, "Bookcase", parent)
    it = [(-w / 2, 0, h / 2, 0.06, d, h, 0), (w / 2, 0, h / 2, 0.06, d, h, 0), (0, d / 2 - 0.01, h / 2, w, 0.02, h, 0), (0, 0, h, w + 0.16, d + 0.08, 0.07, 0)]
    C = [(0.48, 0.10, 0.10), (0.13, 0.26, 0.20), (0.14, 0.20, 0.38), (0.55, 0.38, 0.16), (0.30, 0.16, 0.10), (0.68, 0.60, 0.44)]
    for k in range(n):
        z = 0.05 + (h - 0.05) * k / n
        it.append((0, 0, z, w, d, 0.04, 0))
        x = -w / 2 + 0.05
        while x < w / 2 - 0.09:
            t, hh = g.uniform(0.035, 0.075), (h / n) * g.uniform(0.60, 0.84)
            if g.random() < 0.07:
                x += g.uniform(0.05, 0.14)
                continue
            it.append((x + t / 2, -0.02 + g.uniform(-0.015, 0.02), z + 0.02 + hh / 2, t * 0.94, d * 0.7, hh, 1 + g.randrange(6)))
            if g.random() < 0.6:
                it.append((x + t / 2, -0.02 - d * 0.35 - 0.002, z + 0.02 + hh * 0.78, t * 0.80, 0.012, hh * 0.05, 7))
            x += t
    boxset(it, [wd] + [mat6(f"Bk{i}", c, 0.6, 0.3) for i, c in enumerate(C)] + [goldm()], "Shelf", e)
    return e


def door6(loc, seq, rz=0, w=0.98, h=2.12, parent=None, col=(0.34, 0.18, 0.10)):
    """door leaf in a white frame on a wall that faces -y; seq = [(frame, angle)]; opens into the room, hinge on the right"""
    e = empty(loc, "Door", parent)
    e.rotation_euler.z = math.radians(rz)
    wh, wd = mat6("DrF", (0.90, 0.88, 0.82), 0.5), kit3.noise_mat(f"DrW{col}", col, tuple(min(1, c * 1.4) for c in col), 2.5, 0.4, 0.3)
    for x in (-w / 2 - 0.05, w / 2 + 0.05):
        box((0.10, 0.16, h), (x, 0, h / 2), wh, 0.01, parent=e)
    box((w + 0.24, 0.20, 0.12), (0, 0, h + 0.06), wh, 0.01, parent=e)
    lf = empty((w / 2, -0.02, 0), "Leaf", e)
    box((w, 0.05, h), (-w / 2, 0, h / 2), wd, 0.006, parent=lf)
    for z, hh in ((0.55, 0.75), (1.50, 0.85)):
        box((w * 0.68, 0.064, hh), (-w / 2, 0, z), wd, 0.02, parent=lf)
    for y in (-0.06, 0.06):
        sphere(0.035, (-w + 0.09, y, 1.02), goldm(), lf, 20)
    key(lf, "rotation_euler", [(f, (0, 0, math.radians(a)), "CUBIC_OUT") for f, a in seq])
    return e


def burnmat(name, img):
    """picture that burns from below: returns (material, socket); socket value 0 = whole, 1.15 = gone"""
    m, nt, b = kit3.new_mat(name, 0.8, 0.2) if hasattr(kit3, "new_mat") else __import__("human").new_mat(name, 0.8, 0.2)
    A, L = (lambda t: nt.nodes.new("ShaderNode" + t)), nt.links.new
    im, tc, nz, sx, v = A("TexImage"), A("TexCoord"), A("TexNoise"), A("SeparateXYZ"), A("Value")
    im.image = bpy.data.images.load(img, check_existing=True)
    L(tc.outputs["UV"], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 7, 4
    L(tc.outputs["UV"], sx.inputs[0])

    def M_(op, a, c):
        q = A("Math")
        q.operation = op
        for i, x in enumerate((a, c)):
            if isinstance(x, (int, float)):
                q.inputs[i].default_value = x
            else:
                L(x, q.inputs[i])
        return q.outputs[0]
    d = M_("SUBTRACT", M_("ADD", M_("MULTIPLY", sx.outputs[1], 0.72), M_("MULTIPLY", nz.outputs["Fac"], 0.50)), v.outputs[0])
    d = M_("SUBTRACT", d, 0.10)
    mx = A("Mix")
    mx.data_type = "RGBA"
    mr = A("MapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = 0.03, 0.14
    L(d, mr.inputs[0])
    L(mr.outputs[0], mx.inputs[0])
    mx.inputs[6].default_value = (0.006, 0.004, 0.003, 1)
    L(im.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    b.inputs["Emission Color"].default_value = (1.0, 0.16, 0.02, 1)
    L(M_("MULTIPLY", M_("LESS_THAN", d, 0.028), 9.0), b.inputs["Emission Strength"])
    L(M_("GREATER_THAN", d, 0.0), b.inputs["Alpha"])
    v.outputs[0].default_value = 0.0
    return m, v.outputs[0]


def skeys(sock, seq):
    for f, x in seq:
        sock.default_value = x
        sock.keyframe_insert("default_value", frame=f)


def cigar6(p, L_=0.15, r=0.0125, lit=None, N=100):
    """cigar between the lips of a person (moves with the head); returns (objects, tip in the coordinates of the resting person)"""
    c, eL = p.hc()
    a = np.array([c[0] + 0.014, c[1] - 0.100, eL[2] - 0.072])
    d = np.array([0.22, -0.95, -0.10])
    d /= np.linalg.norm(d)
    u = np.cross(d, (0, 0, 1))
    u /= np.linalg.norm(u)
    w = np.cross(u, d)
    n0 = len(p.parts)

    def cylv(t0, t1, r0, r1, cap=True):
        V = [tuple(a + d * t + (u * math.cos(2 * math.pi * i / 16) + w * math.sin(2 * math.pi * i / 16)) * q) for t, q in ((t0, r0), (t1, r1)) for i in range(16)]
        F = [(i, (i + 1) % 16, 16 + (i + 1) % 16, 16 + i) for i in range(16)]
        if cap:
            F += [tuple(range(16))[::-1], tuple(range(16, 32))]
        return V, F
    from p6 import onhead
    onhead(p, *cylv(0, L_, r * 0.85, r), kit3.noise_mat("CigB", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 40, 0.7), "Cig")
    onhead(p, *cylv(L_ * 0.30, L_ * 0.42, r * 1.07, r * 1.07), mat6("CigR", (0.80, 0.10, 0.08), 0.35, 0.5), "CigR")
    onhead(p, *cylv(L_ * 0.335, L_ * 0.385, r * 1.10, r * 1.10), goldm(), "CigG")
    onhead(p, *cylv(L_, L_ + 0.010, r, r * 0.96), x6.emit6("Ember6", (1.0, 0.30, 0.05), 5.0) if lit else mat6("CigA", (0.5, 0.5, 0.5), 0.9), "CigT")
    if lit:
        hide(p.parts[-1], lit)
    return p.parts[n0:], a + d * L_


def vase6(loc, parent=None, s=1.0):
    """blue-and-white vase, 0.62 high"""
    e = empty(loc, "Vase", parent)
    e.scale = (s,) * 3
    P = VASE
    zz = np.linspace(0, 1, 60)
    t = np.linspace(0, 1, len(P))
    R_, Z = np.interp(zz, t, [q[0] for q in P]), np.interp(zz, t, [q[1] for q in P])
    for _ in range(4):
        R_[1:-1] = (R_[:-2] + 2 * R_[1:-1] + R_[2:]) / 4
    n = 48
    uv, V2, F = vgrid(R_, Z, 0, n, 0, 59)
    mesh("VaseM", V2, F, vmat(), parent=e, uv=uv, solid=0.008)
    return e, (R_, Z)


VASE = [(0.10, 0.0), (0.115, 0.02), (0.10, 0.05), (0.15, 0.14), (0.205, 0.26), (0.215, 0.36), (0.16, 0.46), (0.075, 0.52), (0.065, 0.56), (0.095, 0.615), (0.10, 0.62)]


def vgrid(R_, Z, i0, i1, j0, j1, n=48, s=1.0):
    """part of the vase as (uv, points, faces); open seam, so that the picture can run round"""
    m = i1 - i0 + 1
    V = [(R_[j] * math.cos(2 * math.pi * i / n) * s, R_[j] * math.sin(2 * math.pi * i / n) * s, Z[j] * s) for j in range(j0, j1 + 1) for i in range(i0, i1 + 1)]
    uv = [(i / n, j / 59) for j in range(j0, j1 + 1) for i in range(i0, i1 + 1)]
    F = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(j1 - j0) for i in range(m - 1)]
    return uv, V, F


def vmat():
    """blue-and-white picture of the vase, drawn once"""
    m = bpy.data.materials.get("VaseM6")
    if m:
        return m
    p = f"{T6}/vase.png"
    if not os.path.exists(p):
        from PIL import Image, ImageDraw
        W, H = 3000, 1200
        im = Image.new("RGB", (W, H), (244, 246, 250))
        q = ImageDraw.Draw(im)
        B, L = (22, 58, 158), (96, 140, 214)
        Y = lambda v: H * (1 - v)                                              # noqa: E731
        for a, b in ((0, 0.05), (0.155, 0.185), (0.655, 0.685), (0.965, 1.0)):
            q.rectangle((0, Y(b), W, Y(a)), fill=B)
        for k in range(24):                                                    # leaves round the neck and the foot
            x = W * (k + 0.5) / 24
            q.polygon([(x - 46, Y(0.70)), (x, Y(0.90)), (x + 46, Y(0.70))], fill=B)
            q.polygon([(x - 22, Y(0.715)), (x, Y(0.82)), (x + 22, Y(0.715))], fill=L)
            q.ellipse((x - 16, Y(0.135), x + 16, Y(0.075)), fill=B)
        for k in range(6):                                                     # big flowers
            x, y = W * (k + 0.5) / 6, Y(0.425)
            for i in range(8):
                a = math.pi / 4 * i
                cx, cy = x + 92 * math.cos(a), y + 92 * math.sin(a)
                q.ellipse((cx - 52, cy - 52, cx + 52, cy + 52), fill=B)
                q.ellipse((cx - 27, cy - 27, cx + 27, cy + 27), fill=L)
            q.ellipse((x - 48, y - 48, x + 48, y + 48), fill=(244, 246, 250))
            q.ellipse((x - 30, y - 30, x + 30, y + 30), fill=B)
            x2 = W * k / 6
            for xx in (x2, x2 + W):
                for sg in (-1, 1):
                    q.polygon([(xx, y), (xx - 44, y + sg * 90), (xx, y + sg * 205), (xx + 44, y + sg * 90)], fill=B)
                    q.polygon([(xx, y + sg * 40), (xx - 18, y + sg * 95), (xx, y + sg * 160), (xx + 18, y + sg * 95)], fill=L)
        im.save(p)
    m = kit3.img_mat("VaseM6", p, 0.10, 0.6)
    m.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0.7
    return m


def shatter(loc, prof, f0, N, v0=(0, 0, 0), seed=2, nu=9, nv=6, s=1.0, floor=0.0, out=1.6):
    """the vase as pieces that fly apart at the frame f0 from the place loc"""
    g = random.Random(seed)
    R_, Z = prof
    fs = list(range(int(f0) - 1, N + 3))
    for a in range(nu):
        for b in range(nv):
            i0, j0, j1 = a * 48 // nu, b * 59 // nv, (b + 1) * 59 // nv
            i1 = (a + 1) * 48 // nu
            uv, V, F = vgrid(R_, Z, i0, i1, j0, j1, s=s)
            V = [Vector(v) for v in V]
            c = sum(V, Vector()) / len(V)
            o = mesh("Shard", [tuple(v - c) for v in V], F, vmat(), uv=uv, solid=0.008 * s)
            d = Vector((c.x, c.y, 0)).normalized() if c.xy.length > 1e-4 else Vector((1, 0, 0))
            vel = d * out * g.uniform(0.4, 1.2) + Vector((v0[0], v0[1], g.uniform(0.6, 2.4)))
            p, A = Vector(loc) + c, [0.0] * 3
            sp = [g.uniform(-11, 11) for _ in range(3)]
            Lp, Lr = [], []
            for f in fs:
                if f >= f0:
                    for _ in range(4):
                        vel.z -= 9.8 / 120
                        p = p + vel / 120
                        if p.z < floor + 0.03 * s and vel.z < 0:
                            p.z = floor + 0.03 * s
                            vel = Vector((vel.x * 0.55, vel.y * 0.55, -vel.z * 0.28))
                            sp = [q * 0.45 for q in sp]
                            if abs(vel.z) < 0.25:
                                vel, sp = Vector((vel.x * 0.5, vel.y * 0.5, 0)), [0, 0, 0]
                        A = [x + y / 120 for x, y in zip(A, sp)]
                Lp.append(tuple(p))
                Lr.append(tuple(A))
            x6.curves(o, "location", fs, Lp)
            x6.curves(o, "rotation_euler", fs, Lr)
            hide(o, f0)


def clone(e, loc, rz=0.0, s=1.0):
    """a second copy of a built thing (root with children), sharing its meshes"""
    def cp(o, parent):
        q = o.copy()
        x6.link(q)
        q.parent = parent
        for c in o.children:
            cp(c, q)
        return q
    n = cp(e, None)
    n.location, n.rotation_euler, n.scale = loc, (0, 0, math.radians(rz)), (s,) * 3
    return n


def forest(spots, kinds=3, seed=1, cols=(((0.22, 0.42, 0.13), (0.48, 0.66, 0.24)), ((0.30, 0.48, 0.14), (0.60, 0.72, 0.28)), ((0.17, 0.38, 0.16), (0.38, 0.58, 0.26)))):
    """leafy trees at spots = [(x, y, s)]"""
    g = random.Random(seed)
    src = []
    for i, (x, y, s) in enumerate(spots):
        k = i % kinds
        if len(src) <= k:
            t = pr2.tree_round((x, y, 0), 1.0, seed + k, cols=cols[k % len(cols)], leaves=4600, leaf=0.58)
            t.rotation_euler.z, t.scale = g.uniform(0, 6), (s,) * 3
            src.append(t)
        else:
            clone(src[k], (x, y, 0), g.uniform(0, 360), s)


def rocks(P, seed=1, col=((0.46, 0.42, 0.38), (0.66, 0.62, 0.56))):
    g = np.random.default_rng(seed)
    m = kit3.noise_mat("Rock7", col[0], col[1], 3, 0.9, 0.2, 0.8, 9, dist=0.05)
    for x, y, s in P:
        o = sphere(s, (x, y, s * 0.35), m, None, 26, 1.0 + 0.3 * g.random(), 0.8 + 0.3 * g.random(), 0.72)
        for v in o.data.vertices:
            c = v.co
            n = math.sin(c.x * 5 / s + x * 7) * math.sin(c.y * 4 / s + y * 5) + 0.5 * math.sin(c.z * 9 / s + x)
            v.co = c * (1 + 0.10 * n)
        o.rotation_euler.z = g.uniform(0, 6)


def volcano(loc, r, h, N, seed=1, f0=-80):
    """far volcano with a glowing mouth and a slow column of smoke"""
    m = kit3.noise_mat("Volc", (0.40, 0.33, 0.33), (0.56, 0.48, 0.46), 0.06, 0.95, 0.1)
    n, k = 80, 30
    V = []
    for i in range(k + 1):
        t = i / k
        q = r * (1 - t) ** 1.5 + r * 0.13
        for j in range(n):
            a = 2 * math.pi * j / n
            w = 1 + 0.07 * math.sin(a * 9 + seed) * (1 - t) + 0.05 * math.sin(a * 17 + 3 * t)
            V.append((q * w * math.cos(a), q * w * math.sin(a), h * t + 0.02 * h * math.sin(a * 5) * t))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)]
    e = empty(loc, "Volcano")
    mesh("VolcM", V, F, m, parent=e)
    cyl(r * 0.13, 0.5, (0, 0, h * 0.97), x6.emit6("Lava6", (1.0, 0.36, 0.06), 3.0), parent=e, n=40)
    sm = kit3.noise_mat("VSmk", (0.80, 0.78, 0.78), (0.93, 0.92, 0.92), 0.05, 1.0, 0.0)
    g = random.Random(seed)
    life = 130
    for i in range(int((N - f0) / 9)):                                         # round puffs, one after the other
        o = sphere(1.0, (0, 0, 0), sm, None, 20)
        b, a, q = f0 + 9 * i, g.uniform(0, 6.28), g.uniform(0.8, 1.25)
        fs = [b + k * 10 for k in range(life // 10 + 1)]
        us = [k * 10 / life for k in range(life // 10 + 1)]
        x6.curves(o, "location", fs, [(loc[0] + r * (0.10 * math.cos(a) + 0.75 * u ** 1.6), loc[1] + r * 0.1 * math.sin(a), loc[2] + h * (0.96 + 0.95 * u ** 0.8)) for u in us])
        x6.curves(o, "scale", fs, [(q * r * (0.08 + 0.12 * u ** 0.7) * min(1, (1 - u) * 6 + 0.001),) * 3 for u in us])
        hide(o, b, b + life)
        o.visible_shadow = False
    return e


def drone6(N, parent=None, s=1.0):
    """quadcopter about 1.1 wide with turning rotors and a camera eye"""
    e = empty((0, 0, 0), "Drone", parent)
    e.scale = (s,) * 3
    w, dk = mat6("DrnW", (0.93, 0.94, 0.96), 0.25, 0.5, coat=0.5), mat6("DrnD", (0.10, 0.11, 0.13), 0.4, 0.5)
    sphere(0.20, (0, 0, 0), w, e, 36, 1.25, 1.0, 0.52)
    sphere(0.085, (0, -0.10, -0.115), dk, e, 24)
    sphere(0.045, (0, -0.165, -0.125), x6.emit6("DrnEye", (0.25, 0.75, 1.0), 3.0), e, 18)
    fs = list(range(0, N + 3))
    bl = bpy.data.materials.get("DrnBl")
    if bl is None:
        bl = glass6("DrnBl", (0.62, 0.66, 0.72), (0.40, 0.44, 0.50), 1.2, 0.2)
    for i in range(4):
        a = math.radians(45 + 90 * i)
        x, y = 0.46 * math.cos(a), 0.46 * math.sin(a)
        tube([(0.12 * math.cos(a), 0.12 * math.sin(a), 0.02), (x, y, 0.06)], 0.022, w, e, 10)
        cyl(0.045, 0.09, (x, y, 0.08), dk, parent=e, n=20)
        r = empty((x, y, 0.135), "Rot", e)
        cyl(0.235, 0.004, (0, 0, 0), bl, parent=r, n=40)
        box((0.46, 0.026, 0.006), (0, 0, 0.004), dk, 0, parent=r)
        x6.curves(r, "rotation_euler", fs, [(0, 0, (1 if i % 2 else -1) * 1.9 * f) for f in fs])
        torus(0.245, 0.010, (x, y, 0.135), w, (0, 0, 0), e, 40, 8)
        sphere(0.018, (x, y, 0.02), x6.emit6("DrnL" + "RG"[i % 2], ((1.0, 0.10, 0.08), (0.15, 1.0, 0.30))[i % 2], 4.0), e, 10)
    for sx in (-1, 1):
        tube([(sx * 0.13, 0.12, -0.08), (sx * 0.17, 0.13, -0.21), (sx * 0.17, -0.13, -0.21), (sx * 0.13, -0.12, -0.08)], 0.012, dk, e, 8)
    return e


def copier6(loc, N, flashes=(), parent=None, s=1.0):
    """office photocopier; a bar of light runs under the glass at every frame in flashes"""
    e = empty(loc, "Copier", parent)
    e.scale = (s,) * 3
    w, g, d = mat6("CpW", (0.92, 0.93, 0.95), 0.4, 0.4, coat=0.2), mat6("CpG", (0.52, 0.58, 0.66), 0.45, 0.4), mat6("CpD", (0.13, 0.14, 0.17), 0.5)
    box((1.9, 1.2, 1.12), (0, 0, 0.60), w, 0.05, parent=e)
    box((1.96, 1.26, 0.10), (0, 0, 0.06), g, 0.03, parent=e)
    box((1.96, 1.26, 0.09), (0, 0, 1.17), g, 0.03, parent=e)
    box((1.62, 0.98, 0.012), (0, 0.02, 1.218), mat6("CpGl", (0.66, 0.84, 0.92), 0.05, 0.7, coat=0.8), 0, parent=e)
    for z in (0.34, 0.62):
        box((1.30, 0.03, 0.23), (-0.18, -0.605, z), g, 0.012, parent=e)
        box((0.34, 0.04, 0.035), (-0.18, -0.625, z + 0.04), d, 0.008, parent=e)
    box((0.06, 0.96, 0.92), (0.94, 0, 0.60), d, 0.01, parent=e)
    box((0.42, 0.06, 0.20), (0.62, -0.62, 1.02), d, 0.02, parent=e)
    sphere(0.045, (0.74, -0.66, 1.02), x6.emit6("CpB", (0.15, 1.0, 0.35), 3.0), e, 18)
    box((0.20, 0.02, 0.10), (0.56, -0.655, 1.02), x6.emit6("CpS", (0.35, 0.75, 1.0), 1.5), 0.005, parent=e)
    br = box((0.07, 0.94, 0.02), (0, 0.02, 1.232), x6.emit6("CpL", (0.70, 1.0, 0.85), 14.0), 0, parent=e)
    br.visible_shadow = False
    for i, f in enumerate(flashes):
        o = br if i == 0 else None
        if o is None:
            o = br.copy()
            x6.link(o)
            o.animation_data_clear()
        key(o, "location", [(f - 1, (-0.80, 0.02, 1.232), "SINE_IN_OUT"), (f + 11, (0.80, 0.02, 1.232))])
        hide(o, f - 1, f + 12)
    return e


def face7(e, y, z, s=1.0, N=100, look=None, seed=1, tie=(0.88, 0.10, 0.14), hatk=None):
    """two big eyes, brows and a bow tie for a plant: on the front of the trunk; y = surface, z = height of the eyes"""
    h = empty((0, y, z), "Face7", e)
    wh, bk = mat6("EyeW7", (0.98, 0.98, 0.97), 0.12, 0.6, coat=0.6), mat6("EyeB7", (0.02, 0.02, 0.025), 0.06, 0.8)
    fs = list(range(0, N + 3))
    g = random.Random(seed)
    bl = sorted(g.uniform(0, N) for _ in range(N // 50 + 1))
    for sx in (-1, 1):
        q = empty((sx * 0.105 * s, -0.01, 0), "Eye7", h)
        sphere(0.095 * s, (0, 0, 0), wh, q, 32, 1, 0.62, 1.12)
        p = sphere(0.046 * s, (0, -0.045 * s, 0), bk, q, 20, 1, 0.55, 1.1)
        if look:
            x6.curves(p, "location", fs, [(0.040 * s * look(f)[0], -0.045 * s, 0.045 * s * look(f)[1]) for f in fs])
        x6.curves(q, "scale", fs, [(1, 1, max(0.08, min([1.0] + [abs(f - b) / 3.0 for b in bl]))) for f in fs])
    if tie:
        b = empty((0, -0.05, -0.36 * s), "Tie", h)
        m = mat6(f"Tie{tie}", tie, 0.45, 0.4)
        for sg in (-1, 1):
            V = [(0, -0.03, 0.022), (sg * 0.17, -0.045, 0.085), (sg * 0.17, -0.045, -0.085), (0, -0.03, -0.022), (0, 0.02, 0.022), (sg * 0.17, 0.02, 0.085), (sg * 0.17, 0.02, -0.085), (0, 0.02, -0.022)]
            mesh("BowT", [tuple(c * s for c in v) for v in V], [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], m, parent=b, smooth=False, bevel=0.01 * s)
        box((0.055 * s, 0.075 * s, 0.065 * s), (0, -0.015, 0), m, 0.012 * s, parent=b)
    return h


def cross6(loc, r=0.4, rot=(0, 0, 0), m=None, parent=None):
    e = empty(loc, "Cross", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    m = m or mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3)
    for a in (45, -45):
        box((r * 2, r * 0.30, r * 0.30), (0, 0, 0), m, r * 0.05, (0, a, 0), e)
    return e


def bracket6(loc, r=0.9, rot=(0, 0, 0), m=None, parent=None):
    """the four corners of a search frame"""
    e = empty(loc, "Brk", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    m = m or x6.emit6("BrkG", (0.25, 1.0, 0.45), 1.6)
    t = r * 0.10
    for sx in (-1, 1):
        for sz in (-1, 1):
            box((r * 0.5, t, t), (sx * (r - r * 0.25), 0, sz * r), m, 0, parent=e)
            box((t, t, r * 0.5), (sx * r, 0, sz * (r - r * 0.25)), m, 0, parent=e)
    return e


def woodletters(s, loc, h, depth=None, rot=(90, 0, 0), parent=None):
    """letters cut from a plank"""
    m = kit3.noise_mat("WdL", (0.50, 0.30, 0.15), (0.74, 0.50, 0.28), 3, 0.45, 0.4, 0.15, 26, dist=0.01, coat=0.25)
    o = say(s, loc, h, m, rot, depth or h * 0.26, parent=parent)
    o.data.space_character = 1.07
    return o
