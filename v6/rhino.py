"""Our own northern white rhino: an implicit surface (smooth unions) -> mesh -> assets/blend6/rhino.npz; build() makes the Blender object
python3 v6/rhino.py            makes the mesh
python3 v6/rhino.py view out.jpg   three test views"""
import math
import os
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(R, "assets", "rhino6.npz")


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def ell(P, c, r, pitch=0.0):
    q = P - np.array(c, np.float32)
    if pitch:
        a = math.radians(pitch)
        x, z = q[..., 0] * math.cos(a) + q[..., 2] * math.sin(a), -q[..., 0] * math.sin(a) + q[..., 2] * math.cos(a)
        q = np.stack([x, q[..., 1], z], -1)
    r = np.array(r, np.float32)
    k0 = np.linalg.norm(q / r, axis=-1)
    k1 = np.linalg.norm(q / (r * r), axis=-1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)


def cone(P, a, b, ra, rb, flat=1.0):
    """tapered capsule; flat < 1 squeezes it sideways"""
    a, b = np.array(a, np.float32), np.array(b, np.float32)
    d = b - a
    q = P - a
    t = np.clip((q @ d) / (d @ d), 0, 1)
    v = q - t[..., None] * d
    v = v * np.array([1, 1 / flat, 1], np.float32)
    return np.linalg.norm(v, axis=-1) - (ra + (rb - ra) * (t * t * (3 - 2 * t)))


def rbox(P, c, h, r):
    q = np.abs(P - np.array(c, np.float32)) - np.array(h, np.float32)
    return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r


def body(P):
    """forward = +x, up = +z; y is mirrored"""
    P = P.copy()
    P[..., 1] = np.abs(P[..., 1])
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    d = ell(P, (-0.18, 0, 1.06), (1.18, 0.585, 0.54))
    d = smin(d, ell(P, (-0.92, 0, 1.13), (0.62, 0.52, 0.56)), 0.16)
    d = smin(d, ell(P, (0.66, 0, 1.14), (0.56, 0.50, 0.58)), 0.16)
    d = smin(d, ell(P, (0.88, 0, 1.50), (0.42, 0.20, 0.235), 14), 0.20)                     # the hump of the neck
    d = smin(d, cone(P, (0.95, 0, 1.24), (1.52, 0, 1.02), 0.40, 0.265, 0.86), 0.16)
    # legs
    leg = cone(P, (0.70, 0.27, 0.98), (0.76, 0.30, 0.50), 0.27, 0.165)
    leg = smin(leg, cone(P, (0.76, 0.30, 0.50), (0.75, 0.30, 0.13), 0.160, 0.142), 0.06)
    leg = smin(leg, ell(P, (0.79, 0.30, 0.075), (0.195, 0.170, 0.10)), 0.06)
    hind = cone(P, (-0.98, 0.25, 1.02), (-0.84, 0.29, 0.62), 0.38, 0.205)
    hind = smin(hind, cone(P, (-0.84, 0.29, 0.62), (-1.07, 0.30, 0.42), 0.185, 0.140), 0.08)
    hind = smin(hind, cone(P, (-1.07, 0.30, 0.42), (-1.03, 0.30, 0.12), 0.138, 0.135), 0.05)
    hind = smin(hind, ell(P, (-0.98, 0.30, 0.075), (0.185, 0.165, 0.10)), 0.06)
    for L in (leg, hind):
        d = smin(d, L, 0.10)
    # the long head, low, with the wide flat mouth of a white rhino
    h = cone(P, (1.52, 0, 1.03), (2.06, 0, 0.66), 0.235, 0.155, 0.90)
    h = smin(h, ell(P, (1.55, 0, 1.13), (0.20, 0.155, 0.12), -35), 0.10)
    h = smin(h, cone(P, (1.60, 0, 0.82), (2.05, 0, 0.53), 0.175, 0.12, 1.0), 0.10)          # jaw
    h = smin(h, rbox(P, (2.130, 0, 0.560), (0.050, 0.085, 0.040), 0.100), 0.10)             # the wide flat mouth
    h = smin(h, ell(P, (2.175, 0.085, 0.475), (0.085, 0.095, 0.050)), 0.05)
    h = smin(h, ell(P, (2.120, 0, 0.440), (0.110, 0.130, 0.045), 4), 0.03)                  # lower lip
    h = smin(h, ell(P, (2.12, 0, 0.72), (0.115, 0.105, 0.085), -35), 0.05)                  # foot of the front horn
    h = smin(h, ell(P, (1.875, 0, 0.905), (0.095, 0.085, 0.06), -35), 0.05)
    h = smin(h, ell(P, (1.79, 0.165, 0.895), (0.085, 0.045, 0.05), -30), 0.05)              # brow
    h = smin(h, ell(P, (1.66, 0.155, 0.80), (0.15, 0.06, 0.13), -35), 0.07)                 # cheek
    d = smin(d, h, 0.09)
    # mouth line and nostrils
    m = np.abs(z - (0.462 + 0.16 * np.clip(2.18 - x, 0, 1) ** 1.3 - 0.10 * np.clip(y - 0.06, 0, 1))) - 0.009
    lip = np.where((x > 1.86), np.maximum(m, -(d + 0.030)), 1.0)
    d = smax(d, -lip, 0.012)
    d = smax(d, -ell(P, (2.232, 0.098, 0.612), (0.050, 0.020, 0.034), -35), 0.018)
    d = smin(d, ell(P, (2.190, 0.122, 0.640), (0.050, 0.030, 0.022), -35), 0.03)            # rim of the nostril
    # eye socket with heavy lids
    d = smax(d, -ell(P, (1.800, 0.205, 0.845), (0.042, 0.030, 0.022), -30), 0.02)
    for a, t in ((0.032, 0.014), (-0.030, 0.011)):
        d = smin(d, ell(P, (1.800 + 0.4 * a, 0.186, 0.845 + a), (0.060, 0.026, t), -30), 0.016)
    d = d + 0.006 * np.sin((z - 0.45 * x) * 95) * np.exp(-((x - 1.78) / 0.10) ** 2) * np.exp(-((z - 0.92) / 0.05) ** 2)
    # skin folds: a groove with a soft roll beside it
    def fold(s, w, a):
        return a * np.exp(-(s / w) ** 2) - 0.55 * a * np.exp(-((np.abs(s) - 2.4 * w) / (1.5 * w)) ** 2)
    near = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1)                                 # noqa: E731
    top = np.clip((1.42 - z) / 0.35, 0, 1)
    d = d + fold(x - 0.30 - 0.10 * np.sin(z * 3.0), 0.040, 0.020) * near(0.55, 0.8, z) * top
    d = d + fold(x + 0.52 + 0.16 * (z - 1.0) - 0.25 * (z - 0.9) ** 2, 0.040, 0.017) * near(0.50, 0.75, z) * top
    d = d + (fold(x - 1.23 + 0.32 * (z - 1.0), 0.026, 0.017) + fold(x - 1.36 + 0.34 * (z - 1.0), 0.022, 0.013)) * np.clip((1.50 - z) / 0.3, 0.25, 1)
    d = d + fold(x - 1.10 + 0.28 * (z - 1.0), 0.030, 0.012) * near(1.45, 1.1, z)
    for zz, a in ((0.655, 0.011), (0.37, 0.006), (0.315, 0.005)):
        d = d + fold(z - zz - 0.10 * (x - 0.75), 0.016, a) * (x > 0.45) * (x < 1.05)
    for zz, a in ((0.57, 0.009), (0.37, 0.005), (0.315, 0.005)):
        d = d + fold(z - zz, 0.016, a) * (x < -0.6)
    # ribs, very soft
    d = d + 0.004 * np.sin(x * 46 + z * 5) * np.exp(-((x + 0.1) / 0.45) ** 2) * np.exp(-((z - 1.05) / 0.28) ** 2) * (y > 0.25)
    d = smax(d, -z, 0.02)
    # toes
    for cx in (0.79, -0.98):
        for a, r in ((0, 1.0), (52, 0.92), (-52, 0.92)):
            t = math.radians(a)
            d = smin(d, ell(P, (cx + 0.165 * math.cos(t), 0.30 + 0.140 * math.sin(t), 0.052), (0.055 * r, 0.055 * r, 0.058)), 0.018)
    return d


def sweep(pts, rs, n=20, flat=None):
    """tube through points with a radius at each; returns V, F (quads), open root"""
    pts = np.array(pts, float)
    V, Fc = [], []
    for i, p in enumerate(pts):
        t = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
        t /= np.linalg.norm(t)
        s = np.array([0, 1.0, 0])
        s = s - t * (s @ t)
        s /= np.linalg.norm(s)
        u = np.cross(t, s)
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append(p + rs[i] * (math.cos(a) * s * (flat or 1) + math.sin(a) * u))
    for i in range(len(pts) - 1):
        for j in range(n):
            a, b = i * n + j, i * n + (j + 1) % n
            Fc.append((a, b, b + n, a + n))
    Fc.append(tuple(range((len(pts) - 1) * n, len(pts) * n)))
    return V, Fc


def bez(a, b, c, n):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(a) + 2 * t * (1 - t) * np.array(b) + t ** 2 * np.array(c)


def nets(D):
    """surface nets: one point per cell that the surface crosses, one quad per crossed grid edge"""
    S = D < 0
    n = np.array(D.shape) - 1
    P, C = np.zeros((*n, 3), np.float32), np.zeros(n, np.float32)
    sl = lambda o: tuple(slice(o[i], o[i] + n[i]) for i in range(3))                       # noqa: E731
    for ax in range(3):
        u, v = [i for i in range(3) if i != ax]
        for a in (0, 1):
            for b in (0, 1):
                o0 = [0, 0, 0]
                o0[u], o0[v] = a, b
                o1 = list(o0)
                o1[ax] = 1
                d0, d1 = D[sl(o0)], D[sl(o1)]
                c = S[sl(o0)] != S[sl(o1)]
                t = np.where(c, d0 / np.where(c, d0 - d1, 1), 0)
                for i in range(3):
                    P[..., i] += c * (t if i == ax else o0[i])
                C += c
    on = C > 0
    ids = np.full(tuple(n), -1, np.int64)
    ids[on] = np.arange(on.sum())
    V = P[on] / C[on][:, None] + np.argwhere(on)
    Q = []
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3
        a = [slice(0, n[i]) for i in range(3)]
        b = list(a)
        a[u] = b[u] = slice(1, n[u])
        a[v] = b[v] = slice(1, n[v])
        b[ax] = slice(1, n[ax] + 1)
        s0, s1 = S[tuple(a)], S[tuple(b)]
        for sg in (True, False):
            e = np.argwhere((s0 != s1) & (s0 == sg))
            e[:, u] += 1
            e[:, v] += 1
            k = []
            for du, dv in ((0, 0), (-1, 0), (-1, -1), (0, -1)):
                q = e.copy()
                q[:, u] += du
                q[:, v] += dv
                k.append(ids[q[:, 0], q[:, 1], q[:, 2]])
            k = np.stack(k if sg else k[::-1], 1)
            Q.append(k)
    return V, np.concatenate(Q)


def make(step=0.0125):
    lo, hi = np.array([-1.70, -0.80, -0.03]), np.array([2.42, 0.80, 1.85])
    n = ((hi - lo) / step).astype(int) + 1
    ax = [np.linspace(lo[i], lo[i] + step * (n[i] - 1), n[i], dtype=np.float32) for i in range(3)]
    D = np.empty(n, np.float32)
    for i in range(0, n[0], 24):
        D[i:i + 24] = body(np.stack(np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing="ij"), -1))
    V, T = nets(D)
    V = V * step + lo
    parts = [(V, [tuple(t) for t in T], 0)]
    # horns (2 = horn)
    rf = np.linspace(0, 1, 26)
    H = bez((2.085, 0, 0.72), (2.34, 0, 0.94), (2.30, 0, 1.40), 26)
    v, f = sweep(H, 0.092 * (1 - rf) ** 0.72 * (1 + 0.14 * np.exp(-((rf) / 0.08) ** 2)) + 0.004, 24, 0.86)
    parts.append((v, f, 2))
    H = bez((1.86, 0, 0.90), (1.96, 0, 1.02), (1.935, 0, 1.19), 16)
    rs = np.linspace(0, 1, 16)
    v, f = sweep(H, 0.072 * (1 - rs) ** 0.75 + 0.004, 20, 0.86)
    parts.append((v, f, 2))
    # ears: cups, open to the front and side (3 = ear)
    for s in (1, -1):
        v, f = [], []
        m, k = 22, 18
        o = np.array([1.470, s * 0.135, 1.165])
        up = np.array([0.02, s * 0.42, 0.90])
        up /= np.linalg.norm(up)
        fw = np.array([0.90, s * 0.55, 0.0])
        fw = fw - up * (fw @ up)
        fw /= np.linalg.norm(fw)
        sd = np.cross(up, fw)
        for i in range(m):
            t = i / (m - 1)
            w = 0.088 * ((0.50 + 0.50 * math.sin(math.pi * min(0.5, t * 0.9))) if t < 0.55 else math.sqrt(max(0.0, 1 - ((t - 0.55) / 0.45) ** 2.2)))
            for j in range(k + 1):
                a = math.radians(-152 + 304 * j / k) if t < 0.15 else math.radians(-(152 - 42 * min(1, (t - 0.15) / 0.5)) + 2 * (152 - 42 * min(1, (t - 0.15) / 0.5)) * j / k)
                v.append(o + up * (0.315 * t) + fw * (-math.cos(a) * w + 0.03 * t * t) + sd * (math.sin(a) * w))
        for i in range(m - 1):
            for j in range(k):
                a = i * (k + 1) + j
                f.append((a, a + 1, a + k + 2, a + k + 1))
        parts.append((v, f, 3))
    # tail
    T_ = bez((-1.47, 0, 1.33), (-1.66, 0, 1.22), (-1.60, 0, 0.72), 16)
    v, f = sweep(T_, np.r_[np.linspace(0.055, 0.022, 13), 0.034, 0.030, 0.006], 12)
    parts.append((v, f, 0))
    for s in (1, -1):                                                         # eyes (4)
        v, f = [], []
        c = np.array([1.802, s * 0.178, 0.846])
        for i in range(9):
            for j in range(16):
                a, b = math.pi * i / 8, 2 * math.pi * j / 16
                v.append(c + 0.036 * np.array([math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)]))
        for i in range(8):
            for j in range(16):
                f.append((i * 16 + j, i * 16 + (j + 1) % 16, (i + 1) * 16 + (j + 1) % 16, (i + 1) * 16 + j))
        parts.append((v, f, 4))
    VV, FF, MM, PP, o = [], [], [], [], 0
    for k, (v, f, m) in enumerate(parts):
        VV.append(np.array(v, np.float32))
        FF += [tuple(int(a) + o for a in q) for q in f]
        MM += [m] * len(f)
        PP += [k] * len(v)
        o += len(v)
    V = np.concatenate(VV)
    lens = np.array([len(q) for q in FF], np.int32)
    np.savez_compressed(F, V=V, F=np.concatenate([np.array(q, np.int32) for q in FF]), L=lens, M=np.array(MM, np.int8), P=np.array(PP, np.int8))
    print(len(V), "points", len(FF), "faces")


def yaw(V, deg, pitch=0.0):
    """the neck and head turned to the side (and up/down), the body stays"""
    x = V[:, 0]
    w = np.clip((x - 0.85) / (1.60 - 0.85), 0, 1)
    w = w * w * (3 - 2 * w)
    c = np.array([1.05, 0, 1.20])
    a, b = np.radians(deg) * w, np.radians(pitch) * w
    q = V - c
    X, Z = q[:, 0] * np.cos(b) - q[:, 2] * np.sin(b), q[:, 0] * np.sin(b) + q[:, 2] * np.cos(b)
    q = np.stack([X, q[:, 1], Z], 1)
    X, Y = q[:, 0] * np.cos(a) - q[:, 1] * np.sin(a), q[:, 0] * np.sin(a) + q[:, 1] * np.cos(a)
    return np.stack([X, Y, q[:, 2]], 1) + c


def skin(bpy):
    m = bpy.data.materials.get("RhinoSkin")
    if m:
        return m
    from human import _bump, new_mat, srgb
    m, nt, b = new_mat("RhinoSkin", 0.78, 0.25)
    L = nt.links.new
    N = nt.nodes.new
    tc = N("ShaderNodeTexCoord")
    n1 = N("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value = 3.0, 6
    L(tc.outputs["Object"], n1.inputs["Vector"])
    rp = N("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[0].color = 0.30, (*srgb((0.50, 0.47, 0.44)), 1)
    rp.color_ramp.elements[1].position, rp.color_ramp.elements[1].color = 0.72, (*srgb((0.68, 0.645, 0.60)), 1)
    L(n1.outputs["Fac"], rp.inputs[0])
    g = N("ShaderNodeNewGeometry")
    mr = N("ShaderNodeMapRange")
    for i, v in enumerate((0.42, 0.52, 0.42, 1.06), 1):
        mr.inputs[i].default_value = v
    L(g.outputs["Pointiness"], mr.inputs[0])
    vo = N("ShaderNodeTexVoronoi")
    vo.feature = "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = 58
    wn = N("ShaderNodeTexNoise")
    wn.inputs["Scale"].default_value = 9
    mxv = N("ShaderNodeMix")
    mxv.data_type = "RGBA"
    mxv.inputs[0].default_value = 0.16
    L(tc.outputs["Object"], mxv.inputs[6])
    L(tc.outputs["Object"], wn.inputs["Vector"])
    L(wn.outputs["Color"], mxv.inputs[7])
    L(mxv.outputs[2], vo.inputs["Vector"])
    cr = N("ShaderNodeMapRange")
    for i, v in enumerate((0.0, 0.10, 0.90, 1.0), 1):
        cr.inputs[i].default_value = v
    L(vo.outputs["Distance"], cr.inputs[0])
    mm = N("ShaderNodeMath")
    mm.operation = "MULTIPLY"
    L(mr.outputs[0], mm.inputs[0])
    L(cr.outputs[0], mm.inputs[1])
    mx = N("ShaderNodeMix")
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    mx.inputs[0].default_value = 1.0
    L(rp.outputs[0], mx.inputs[6])
    L(mm.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    b1, b2 = N("ShaderNodeBump"), N("ShaderNodeBump")
    b1.inputs["Strength"].default_value, b1.inputs["Distance"].default_value = 0.40, 0.008
    b2.inputs["Strength"].default_value, b2.inputs["Distance"].default_value = 0.35, 0.02
    L(vo.outputs["Distance"], b1.inputs["Height"])
    n2 = N("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value, n2.inputs["Detail"].default_value = 60, 4
    L(tc.outputs["Object"], n2.inputs["Vector"])
    L(n2.outputs["Fac"], b2.inputs["Height"])
    wv = N("ShaderNodeTexNoise")                                              # long wrinkles across the limbs
    wm = N("ShaderNodeMapping")
    wm.inputs["Scale"].default_value = (2.0, 2.0, 26.0)
    L(tc.outputs["Object"], wm.inputs["Vector"])
    L(wm.outputs[0], wv.inputs["Vector"])
    wv.inputs["Scale"].default_value, wv.inputs["Detail"].default_value, wv.inputs["Distortion"].default_value = 1.0, 3, 0.6
    b3 = N("ShaderNodeBump")
    b3.inputs["Strength"].default_value, b3.inputs["Distance"].default_value = 0.45, 0.022
    L(wv.outputs["Fac"], b3.inputs["Height"])
    L(b1.outputs[0], b3.inputs["Normal"])
    L(b3.outputs[0], b2.inputs["Normal"])
    L(b2.outputs[0], b.inputs["Normal"])
    return m


def build(bpy, name="Rhino", loc=(0, 0, 0), face=0.0, scale=1.0):
    """object with shape keys: turn (head +25 deg to its left), turnR, down, up, squash, earL, earR, tail; it looks towards -y at face 0"""
    from human import flat_mat, srgb  # noqa: F401
    z = np.load(F)
    V, L_, M_, P_ = z["V"].astype(float), z["L"], z["M"], z["P"]
    Q = np.split(z["F"], np.cumsum(L_)[:-1])
    me = bpy.data.meshes.new(name)
    rot = lambda v: np.stack([v[:, 1], -v[:, 0], v[:, 2]], 1)                               # noqa: E731  forward +x -> -y
    me.from_pydata([tuple(p) for p in rot(V)], [], [tuple(int(i) for i in q) for q in Q])
    me.materials.append(skin(bpy))
    g = lambda n, c, r, s=0.3: bpy.data.materials.get(n) or flat_mat(n, c, r, s)            # noqa: E731
    me.materials.append(g("RhA", (0.4, 0.4, 0.4), 0.6))
    horn = g("RhHorn", (0.44, 0.39, 0.33), 0.5)
    me.materials.append(horn)
    me.materials.append(g("RhEar", (0.52, 0.47, 0.44), 0.8))
    me.materials.append(g("RhEye", (0.035, 0.022, 0.018), 0.06, 0.8))
    me.materials.append(g("RhNail", (0.62, 0.58, 0.52), 0.45))
    C = np.array([V[q].mean(0) for q in Q])
    nail = np.zeros(len(Q), bool)
    for cx in (0.79, -0.98):
        for a in (0, 52, -52):
            t = math.radians(a)
            p = np.array([cx + 0.185 * math.cos(t), 0.30 + 0.158 * math.sin(t), 0.050])
            e = (np.stack([C[:, 0], np.abs(C[:, 1]), C[:, 2]], 1) - p) / np.array([0.046, 0.046, 0.040])
            nail |= (e ** 2).sum(1) < 1
    M_ = np.where(nail & (M_ == 0), 5, M_)
    me.polygons.foreach_set("material_index", M_.astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(Q), bool))
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = loc, (0, 0, math.radians(face)), (scale,) * 3
    o.shape_key_add(name="Basis")
    K = dict(turn=yaw(V, 26), turnR=yaw(V, -26), down=yaw(V, 0, -14), up=yaw(V, 0, 15))
    s = V.copy()
    s[:, 2] = np.where(V[:, 2] > 0.14, 0.14 + (V[:, 2] - 0.14) * 0.80, V[:, 2])
    s[:, 1] *= 1 + 0.10 * np.clip((V[:, 2] - 0.3) / 0.6, 0, 1)
    K["squash"] = s
    for k, n in ((3, "earL"), (4, "earR")):
        e = V.copy()
        i = P_ == k
        c = V[i][:19].mean(0)
        q = V[i] - c
        a = math.radians(34)
        e[i] = np.stack([q[:, 0] * math.cos(a) - q[:, 2] * math.sin(a), q[:, 1], q[:, 0] * math.sin(a) + q[:, 2] * math.cos(a)], 1) + c
        K[n] = e
    e = V.copy()
    i = P_ == 5
    e[i, 1] += 0.55 * np.clip((1.33 - V[i, 2]) / 0.6, 0, 1) ** 1.3 * 0.6
    K["tail"] = e
    b = V.copy()                                                              # breath
    w = np.exp(-((V[:, 0] + 0.15) / 0.55) ** 2) * (V[:, 2] > 0.6)
    b[:, 1] *= 1 + 0.045 * w
    K["breath"] = b
    for n, v in K.items():
        k = o.shape_key_add(name=n)
        k.slider_min, k.slider_max = -1.5, 1.5
        k.data.foreach_set("co", rot(v).astype(np.float32).ravel())
    return o


def view(out):
    sys.path[:0] = [os.path.join(R, "v3")]
    import kit3
    from kit3 import bpy, light
    import cv2
    sc = kit3.reset(1, 12)
    kit3.world((1, 1, 1), (1, 1, 1), 0.7, (1, 1, 1))
    bpy.ops.mesh.primitive_plane_add(size=60)
    bpy.context.object.data.materials.append(kit3.flat_mat("Fl", (0.93, 0.93, 0.94), 0.8, 0.1))
    light("SUN", (0, 0, 9), 2.4, 3).rotation_euler = (math.radians(48), 0, math.radians(-38))
    o = build(bpy)
    sc.render.resolution_percentage = 45
    C = []
    for i, (p, t, ln, k) in enumerate((((5.6, -3.2, 1.5), (0, -0.3, 0.85), 42, {}), ((1.2, -6.2, 1.1), (0, -0.6, 0.9), 42, dict(turn=0.5)), ((7.4, 0.0, 1.2), (0, -0.25, 0.85), 50, {}), ((1.15, -3.6, 0.95), (0, -1.7, 0.85), 40, dict(turn=0.7, earL=0.6)))):
        for n in o.data.shape_keys.key_blocks[1:]:
            n.value = k.get(n.name, 0)
        c = kit3.cam([(1, p, t, ln)], drift=0)
        sc.frame_set(1)
        sc.render.filepath = f"/tmp/claude-0/s/058532008501/scratchpad/rhino/v{i}.png"
        sc.render.image_settings.file_format = "PNG"
        bpy.ops.render.render(write_still=True)
        C.append(cv2.imread(sc.render.filepath))
        bpy.data.objects.remove(c)
    cv2.imwrite(out, np.vstack([np.hstack(C[:2]), np.hstack(C[2:])]), [1, 90])


if __name__ == "__main__":
    if sys.argv[1:2] == ["view"]:
        view(sys.argv[2])
    else:
        make()
