"""Backdrops for the painted puppet scenes: an old town is built in 3D, rendered once as layers (sky, far, near) and turned into a
painting by v4/paint.py.   python3 v4/town.py <edin|port> <layer> <out.png> [scale]"""
import math
import os
import random
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "v3"))
from kit3 import *  # noqa: E402,F403
import kit3  # noqa: E402


class Acc:
    """collects boxes / polygons per material, then writes one mesh per material"""
    def __init__(self):
        self.d = {}

    def poly(self, m, P, F):
        V, G = self.d.setdefault(m, ([], []))
        b = len(V)
        V.extend([tuple(p) for p in P])
        G.extend([tuple(b + i for i in f) for f in F])

    def box(self, m, T, x0, x1, y0, y1, z0, z1):
        P = [T((x, y, z)) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        self.poly(m, P, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])

    def flush(self, mats):
        out = []
        for m, (V, F) in self.d.items():
            out.append(mesh("T_" + m, np.array(V), F, mats[m], smooth=False))
        self.d = {}
        return out


def tf(x, y, z, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return lambda p: (x + c * p[0] - s * p[1], y + s * p[0] + c * p[1], z + p[2])


def stone_mat(name, c0, c1, brick=(0.62, 0.26), mortar=0.72, bump=0.5):
    """rows of stones in world space (box mapping by normal), stains running down"""
    m, nt, b = new_mat(name, 0.9, 0.15)
    L = nt.links.new
    N = nt.nodes.new
    geo = N("ShaderNodeNewGeometry")
    sp, sn = N("ShaderNodeSeparateXYZ"), N("ShaderNodeSeparateXYZ")
    L(geo.outputs["Position"], sp.inputs[0])
    L(geo.outputs["True Normal"], sn.inputs[0])

    def M(op, a, c=None):
        n = N("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                L(v, n.inputs[i])
        return n.outputs[0]
    # coordinate along the wall: x*|ny| + y*|nx|
    u = M("ADD", M("MULTIPLY", sp.outputs[0], M("ABSOLUTE", sn.outputs[1])), M("MULTIPLY", sp.outputs[1], M("ABSOLUTE", sn.outputs[0])))
    cv = N("ShaderNodeCombineXYZ")
    L(u, cv.inputs[0])
    L(sp.outputs[2], cv.inputs[1])
    nz = N("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 2.2
    L(cv.outputs[0], nz.inputs["Vector"])
    wob = N("ShaderNodeVectorMath")
    wob.operation = "MULTIPLY_ADD"
    L(nz.outputs["Color"], wob.inputs[0])
    wob.inputs[1].default_value = (0.09, 0.07, 0)
    L(cv.outputs[0], wob.inputs[2])
    br = N("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Brick Width"].default_value, br.inputs["Row Height"].default_value = brick
    br.inputs["Mortar Size"].default_value = 0.016
    br.inputs["Mortar Smooth"].default_value = 0.5
    br.inputs["Color1"].default_value = (*srgb(c0), 1)
    br.inputs["Color2"].default_value = (*srgb(c1), 1)
    br.inputs["Mortar"].default_value = (*srgb(np.array(c0) * mortar), 1)
    L(wob.outputs[0], br.inputs["Vector"])
    st = N("ShaderNodeTexNoise")
    st.inputs["Scale"].default_value = 1.0
    st.inputs["Detail"].default_value = 6
    mp = N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.3, 0.35, 1)
    L(cv.outputs[0], mp.inputs[0])
    L(mp.outputs[0], st.inputs["Vector"])
    rp = N("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.30, 0.68
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (0.42, 0.37, 0.33, 1), (1.08, 1.04, 0.98, 1)
    L(st.outputs[0], rp.inputs[0])
    mx = N("ShaderNodeMix")
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    mx.inputs[0].default_value = 1
    L(br.outputs[0], mx.inputs[6])
    L(rp.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    bp = N("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = bump, 0.05
    L(br.outputs["Fac"], bp.inputs["Height"])
    bp.invert = True
    L(bp.outputs[0], b.inputs["Normal"])
    return m


def cobble_mat(name, c0, c1, scale=2.6, wet=0.45):
    m, nt, b = new_mat(name, wet, 0.4)
    L, N = nt.links.new, nt.nodes.new
    geo = N("ShaderNodeNewGeometry")
    mp = N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1, 1.35, 1)
    L(geo.outputs["Position"], mp.inputs[0])
    vo, ve = N("ShaderNodeTexVoronoi"), N("ShaderNodeTexVoronoi")
    ve.feature = "DISTANCE_TO_EDGE"
    for v in (vo, ve):
        v.inputs["Scale"].default_value = scale
        v.inputs["Randomness"].default_value = 0.72
        L(mp.outputs[0], v.inputs["Vector"])
    sx = N("ShaderNodeSeparateColor")
    L(vo.outputs["Color"], sx.inputs[0])
    rp = N("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*srgb(c0), 1), (*srgb(c1), 1)
    L(sx.outputs[0], rp.inputs[0])
    eg = N("ShaderNodeValToRGB")
    eg.color_ramp.elements[0].color, eg.color_ramp.elements[1].color = (0.30, 0.27, 0.24, 1), (1, 1, 1, 1)
    eg.color_ramp.elements[1].position = 0.10
    L(ve.outputs[0], eg.inputs[0])
    big = N("ShaderNodeTexNoise")
    big.inputs["Scale"].default_value = 0.35
    big.inputs["Detail"].default_value = 5
    L(geo.outputs["Position"], big.inputs["Vector"])
    bg = N("ShaderNodeValToRGB")
    bg.color_ramp.elements[0].position, bg.color_ramp.elements[1].position = 0.3, 0.7
    bg.color_ramp.elements[0].color, bg.color_ramp.elements[1].color = (0.62, 0.58, 0.54, 1), (1.05, 1.02, 0.98, 1)
    L(big.outputs[0], bg.inputs[0])
    cur = rp.outputs[0]
    for t in (eg.outputs[0], bg.outputs[0]):
        mx = N("ShaderNodeMix")
        mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
        mx.inputs[0].default_value = 1
        L(cur, mx.inputs[6])
        L(t, mx.inputs[7])
        cur = mx.outputs[2]
    L(cur, b.inputs["Base Color"])
    bp = N("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.8, 0.08
    er = N("ShaderNodeValToRGB")
    er.color_ramp.interpolation = "EASE"
    er.color_ramp.elements[1].position = 0.22
    L(ve.outputs[0], er.inputs[0])
    L(er.outputs[0], bp.inputs["Height"])
    L(bp.outputs[0], b.inputs["Normal"])
    return m


def board_mat(name, c, rows=0.17, vertical=False):
    """clapboards / planks"""
    m, nt, b = new_mat(name, 0.75, 0.2)
    L, N = nt.links.new, nt.nodes.new
    geo = N("ShaderNodeNewGeometry")
    w = N("ShaderNodeTexWave")
    w.wave_profile = "SAW"
    w.bands_direction = "X" if vertical else "Z"
    w.inputs["Scale"].default_value = 0.314 / rows
    w.inputs["Distortion"].default_value = 0.15
    L(geo.outputs["Position"], w.inputs["Vector"])
    n = N("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 1.4
    n.inputs["Detail"].default_value = 6
    L(geo.outputs["Position"], n.inputs["Vector"])
    rp = N("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.32, 0.66
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*srgb(np.array(c) * 0.72), 1), (*srgb(np.clip(np.array(c) * 1.06, 0, 1)), 1)
    L(n.outputs[0], rp.inputs[0])
    er = N("ShaderNodeValToRGB")
    er.color_ramp.elements[0].color, er.color_ramp.elements[1].color = (0.45, 0.42, 0.40, 1), (1, 1, 1, 1)
    er.color_ramp.elements[1].position = 0.22
    L(w.outputs["Fac"], er.inputs[0])
    mx = N("ShaderNodeMix")
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    mx.inputs[0].default_value = 1
    L(rp.outputs[0], mx.inputs[6])
    L(er.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    return m


def window(A, T, x, z, w, h, y=0.0, sur="trim", arch=False, shutter=None, lit=False, bars=(2, 3)):
    """window on the facade y = 0 (facing -y): surround, dark panes, glazing bars, sill"""
    t = 0.11
    A.box("litglass" if lit else "glass", T, x - w / 2, x + w / 2, y - 0.02, y + 0.02, z, z + h)
    for a, b, c, d in ((x - w / 2 - t, x - w / 2, z - t, z + h + t), (x + w / 2, x + w / 2 + t, z - t, z + h + t), (x - w / 2, x + w / 2, z + h, z + h + t * 1.3)):
        A.box(sur, T, a, b, y - 0.09, y + 0.02, c, d)
    A.box(sur, T, x - w / 2 - t * 1.6, x + w / 2 + t * 1.6, y - 0.16, y + 0.02, z - t * 1.2, z)
    for i in range(1, bars[0]):
        c = x - w / 2 + w * i / bars[0]
        A.box("bar", T, c - 0.022, c + 0.022, y - 0.05, y, z, z + h)
    for i in range(1, bars[1]):
        c = z + h * i / bars[1]
        A.box("bar", T, x - w / 2, x + w / 2, y - 0.045, y, c - 0.02, c + 0.02)
    if shutter:
        for s in (-1, 1):
            c = x + s * (w / 2 + t + w * 0.27)
            A.box(shutter, T, c - w * 0.25, c + w * 0.25, y - 0.07, y, z - 0.03, z + h + 0.03)


def roof(A, T, m, w, d, z, rise, over=0.25, gable_front=True):
    """gable roof; ridge runs front to back when the gable faces the street"""
    th = 0.14
    if gable_front:
        for s in (-1, 1):
            a = [(0, -over, z + rise), (s * (w / 2 + over), -over, z - over * rise / (w / 2)), (s * (w / 2 + over), d + over, z - over * rise / (w / 2)), (0, d + over, z + rise)]
            P = [T(p) for p in a] + [T((p[0], p[1], p[2] + th)) for p in a]
            A.poly(m, P, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    else:
        for y0, y1 in ((-over, d / 2), (d + over, d / 2)):
            a = [(-w / 2 - 0.1, y0, z - over * rise / (d / 2)), (w / 2 + 0.1, y0, z - over * rise / (d / 2)), (w / 2 + 0.1, y1, z + rise), (-w / 2 - 0.1, y1, z + rise)]
            P = [T(p) for p in a] + [T((p[0], p[1], p[2] + th)) for p in a]
            A.poly(m, P, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])


def chimney(A, T, m, x, y, z, h=1.5, w=0.75, pots=2):
    A.box(m, T, x - w / 2, x + w / 2, y - 0.32, y + 0.32, z, z + h)
    A.box("trim", T, x - w / 2 - 0.08, x + w / 2 + 0.08, y - 0.40, y + 0.40, z + h, z + h + 0.13)
    for i in range(pots):
        c = x + (i - (pots - 1) / 2) * 0.32
        A.box("pot", T, c - 0.10, c + 0.10, y - 0.10, y + 0.10, z + h + 0.13, z + h + 0.55)


def door(A, T, x, w=1.1, h=2.1, m="door", arch=True):
    A.box(m, T, x - w / 2, x + w / 2, -0.05, 0.02, 0, h)
    for s in (-1, 1):
        A.box("trim", T, x + s * (w / 2 + 0.10) - 0.10, x + s * (w / 2 + 0.10) + 0.10, -0.12, 0.02, 0, h)
    n = 10
    if arch:
        for i in range(n):
            a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
            r0, r1 = w / 2, w / 2 + 0.2
            pts = [(x + r * math.cos(a), h + r * math.sin(a) * 0.75) for a, r in ((a0, r0), (a0, r1), (a1, r1), (a1, r0))]
            P = [T((p[0], yy, p[1])) for yy in (-0.12, 0.0) for p in pts]
            A.poly("trim", P, [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
            A.poly("glass", [T((x, -0.03, h)), T((pts[0][0], -0.03, pts[0][1])), T((pts[3][0], -0.03, pts[3][1]))], [(0, 1, 2)])
    else:
        A.box("trim", T, x - w / 2 - 0.25, x + w / 2 + 0.25, -0.2, 0.02, h, h + 0.22)
    A.box("trim", T, x - w / 2 - 0.2, x + w / 2 + 0.2, -0.5, 0.0, 0, 0.14)


def tenement(A, x, y, w, d, floors, rot, wall, seed=0, gable="step", roofm="slate", shop=None, lit=0.0, z=0.0, fh=2.75):
    """tall Edinburgh stone house"""
    r = random.Random(seed)
    T = tf(x, y, z, rot)
    h = 3.1 + (floors - 1) * fh
    A.box(wall, T, -w / 2, w / 2, 0, d, 0, h)
    n = max(2, int(round(w / 1.75)))
    xs = [(-w / 2 + w * (i + 0.5) / n) for i in range(n)]
    for f in range(1, floors):
        for i, cx in enumerate(xs):
            if r.random() < 0.08:
                continue
            window(A, T, cx, 3.55 + (f - 1) * fh, 0.82, 1.42, lit=r.random() < lit)
    A.box("trim", T, -w / 2 - 0.05, w / 2 + 0.05, -0.12, 0.05, 3.02, 3.16)
    A.box("trim", T, -w / 2 - 0.05, w / 2 + 0.05, -0.16, 0.05, h - 0.12, h + 0.04)
    k = r.randrange(n)
    for i, cx in enumerate(xs):
        if i == k:
            door(A, T, cx, m=r.choice(("door", "door2")))
        else:
            window(A, T, cx, 0.95, 0.95, 1.4, bars=(3, 3), lit=r.random() < lit * 1.4)
    # side walls get windows too
    for s in (-1, 1):
        Ts = (lambda s: lambda p: T((s * (w / 2) + (-s) * p[1], p[0] * s + d / 2, p[2])))(s)
        for f in range(1, floors):
            for c in np.linspace(-d / 2 + 1.1, d / 2 - 1.1, max(2, int(d / 2.4))):
                window(A, Ts, c, 3.55 + (f - 1) * fh, 0.8, 1.35, lit=r.random() < lit)
    if gable == "step":
        rise = w * 0.62
        steps = 7
        for i in range(steps):
            ww = w * (1 - (i + 0.4) / steps)
            A.box(wall, T, -ww / 2, ww / 2, -0.02, 0.42, h + rise * i / steps, h + rise * (i + 1) / steps + 0.10)
            for s in (-1, 1):
                A.box("trim", T, s * ww / 2 - 0.17, s * ww / 2 + 0.17, -0.09, 0.50, h + rise * (i + 1) / steps + 0.08, h + rise * (i + 1) / steps + 0.18)
        window(A, T, 0, h + rise * 0.18, 0.75, 1.15, lit=r.random() < lit)
        chimney(A, T, wall, 0, 0.3, h + rise * 0.98, 1.2, 1.3, 3)
        roof(A, T, roofm, w - 0.3, d, h, rise * 0.86, over=0.05)
    else:
        rise = d * 0.42
        roof(A, T, roofm, w, d, h, rise, gable_front=False)
        for s in (-1, 1):
            A.poly(wall, [T((s * w / 2, 0, h)), T((s * w / 2, d, h)), T((s * w / 2, d / 2, h + rise))], [(0, 1, 2)])
            chimney(A, T, wall, s * (w / 2 - 0.4), d / 2, h + rise - 0.5, 2.0, 0.8, 2)
        for cx in xs[::2]:
            A.box(wall, T, cx - 0.62, cx + 0.62, 0.35, 2.0, h, h + 1.55)
            window(A, T, cx, h + 0.35, 0.72, 0.95, y=0.35, lit=r.random() < lit)
            Td = (lambda cx: lambda p: T((cx + p[0], 0.35 + p[1], p[2])))(cx)
            roof(A, Td, roofm, 1.24, 1.9, h + 1.55, 0.62, over=0.12)
    if shop:
        A.box("wood", T, -w / 2 + 0.3, w / 2 - 0.3, -0.5, -0.1, 2.72, 2.95)


def stall(A, x, y, rot, cloth, seed=0, w=2.6):
    r = random.Random(seed)
    T = tf(x, y, 0, rot)
    for sx in (-1, 1):
        A.box("wood", T, sx * w / 2 - 0.05, sx * w / 2 + 0.05, -0.05, 0.05, 0, 2.25)
        A.box("wood", T, sx * w / 2 - 0.05, sx * w / 2 + 0.05, 1.35, 1.45, 0, 2.65)
    A.box("wood", T, -w / 2, w / 2, -0.1, 1.0, 0.80, 0.88)
    A.box("wood2", T, -w / 2, w / 2, -0.08, -0.03, 0.15, 0.80)
    n = 14
    P, F = [], []
    for i in range(n + 1):
        u = i / n
        sag = 0.10 * math.sin(math.pi * u * 3) ** 2
        for v, (yy, zz) in enumerate(((-0.75, 2.02), (0.35, 2.38), (1.5, 2.72))):
            P.append(T((-w / 2 - 0.15 + (w + 0.3) * u, yy, zz - sag * (1.2 - 0.5 * v))))
    for i in range(n):
        for v in range(2):
            F.append((i * 3 + v, i * 3 + 3 + v, i * 3 + 4 + v, i * 3 + 1 + v))
    A.poly(cloth, P, F)
    P2, F2 = [], []
    for i in range(n + 1):
        u = i / n
        a = P[i * 3]
        P2 += [a, (a[0], a[1], a[2] - 0.26 - 0.07 * math.cos(2 * math.pi * u * 5))]
    F2 = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]
    A.poly(cloth, P2, F2)
    for i in range(9):
        cx = -w / 2 + 0.25 + (w - 0.5) * i / 8
        m = r.choice(("red", "ochre", "greeng", "bread"))
        s = r.uniform(0.09, 0.16)
        A.box(m, T, cx - s, cx + s, 0.1, 0.1 + 2 * s, 0.88, 0.88 + s * r.uniform(1.0, 2.2))


def props(items):
    """barrels, crates, baskets"""
    wd = noise_mat("BarW", (0.36, 0.23, 0.13), (0.52, 0.36, 0.21), 7, bump=0.4)
    ir = flat_mat("Iron", (0.16, 0.15, 0.15), 0.6)
    for kind, x, y, s in items:
        if kind == "barrel":
            prof = [(0.30, 0), (0.355, 0.2), (0.375, 0.45), (0.355, 0.7), (0.30, 0.9)]
            lathe([(r * s, z * s) for r, z in prof], (x, y, 0), wd, n=20)
            for z in (0.13, 0.72):
                lathe([(0.35 * s, z * s), (0.362 * s, (z + 0.03) * s), (0.35 * s, (z + 0.06) * s)], (x, y, 0), ir, n=20, cap=False)
        elif kind == "crate":
            box((0.8 * s, 0.7 * s, 0.6 * s), (x, y, 0), wd, 0.02, (0, 0, (x * 37) % 40 - 20), origin="b")
        elif kind == "sack":
            sphere(0.34 * s, (x, y, 0.30 * s), noise_mat("Sack", (0.60, 0.50, 0.35), (0.74, 0.64, 0.47), 8, bump=0.5), sz=1.15)


def hill(xs, zs, y, mat, depth=6, seed=0):
    """painted hill line: silhouette ribbon with some relief"""
    V, F = [], []
    n = 90
    X = np.linspace(xs[0], xs[-1], n)
    Z = np.interp(X, xs, zs)
    for i in range(n):
        z = Z[i] + 0.35 * kit3.noise1(X[i] * 0.35, seed) + 0.15 * kit3.noise1(X[i] * 1.3, seed + 5)
        V += [(X[i], y, -2), (X[i], y + 0.2, z * 0.5), (X[i], y + depth * 0.5, z)]
    for i in range(n - 1):
        for k in range(2):
            F.append((i * 3 + k, i * 3 + 3 + k, i * 3 + 4 + k, i * 3 + 1 + k))
    mesh("Hill", np.array(V), F, mat)


def edin(layer, night=False):
    mats = dict(
        w1=stone_mat("W1", (0.66, 0.57, 0.45), (0.56, 0.47, 0.37)), w2=stone_mat("W2", (0.60, 0.54, 0.47), (0.50, 0.44, 0.38)),
        w3=stone_mat("W3", (0.74, 0.62, 0.45), (0.62, 0.50, 0.36)), w4=stone_mat("W4", (0.80, 0.72, 0.58), (0.76, 0.67, 0.53), bump=0.2),
        trim=noise_mat("Trim", (0.60, 0.53, 0.43), (0.74, 0.67, 0.55), 5), slate=stone_mat("Slate", (0.30, 0.31, 0.34), (0.38, 0.38, 0.40), (0.34, 0.16)),
        tile=stone_mat("Tile", (0.62, 0.33, 0.20), (0.52, 0.27, 0.17), (0.26, 0.20)), glass=flat_mat("Glass", (0.13, 0.13, 0.15), 0.12, 0.6),
        litglass=emit("Lit", (1.0, 0.72, 0.32), 1.0), bar=flat_mat("Bar", (0.80, 0.76, 0.66), 0.6), pot=flat_mat("Pot", (0.62, 0.36, 0.22), 0.8),
        door=board_mat("Door", (0.24, 0.30, 0.24), 0.2, True), door2=board_mat("Door2", (0.42, 0.19, 0.13), 0.2, True),
        wood=noise_mat("Wood", (0.30, 0.20, 0.12), (0.45, 0.31, 0.19), 6), wood2=board_mat("Wood2", (0.42, 0.29, 0.18), 0.16),
        cloth1=noise_mat("Cl1", (0.72, 0.62, 0.45), (0.86, 0.77, 0.60), 3), cloth2=noise_mat("Cl2", (0.55, 0.20, 0.15), (0.70, 0.28, 0.20), 3),
        red=flat_mat("Red", (0.70, 0.18, 0.12), 0.5), ochre=flat_mat("Och", (0.86, 0.60, 0.20), 0.5), greeng=flat_mat("Grn", (0.38, 0.50, 0.20), 0.5), bread=flat_mat("Brd", (0.72, 0.48, 0.24), 0.7))
    A = Acc()
    lit = 0.35 if night else 0.0
    if layer == "far":
        tenement(A, -10.4, 15.5, 6.2, 6, 3, 14, "w1", 1, lit=lit)
        tenement(A, 2.9, 20.0, 6.0, 6, 3, -3, "w3", 2, gable="eave", roofm="tile", lit=lit)
        tenement(A, 14.2, 15.0, 6.4, 6, 3, -18, "w2", 4, lit=lit)
        tenement(A, -16.6, 11.5, 6, 6, 4, 26, "w3", 7, gable="eave", lit=lit)
        tenement(A, -3.9, 23.0, 7.6, 6, 2, 4, "w4", 21, gable="eave", lit=lit)
        T = tf(8.6, 26, 0, 0)                                      # church tower
        A.box("w1", T, -1.6, 1.6, 0, 3.2, 0, 13)
        A.box("trim", T, -1.8, 1.8, -0.2, 3.4, 13, 13.35)
        A.box("trim", T, -1.7, 1.7, -0.1, 3.3, 9.2, 9.4)
        window(A, T, 0, 10.0, 1.0, 1.9)
        window(A, T, 0, 6.6, 0.8, 1.4)
        P = [T(p) for p in ((-1.6, 0, 13.3), (1.6, 0, 13.3), (1.6, 3.2, 13.3), (-1.6, 3.2, 13.3), (0, 1.6, 19.5))]
        A.poly("slate", P, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    elif layer == "near":
        tenement(A, -12.6, -0.6, 9.5, 6, 4, 78, "w3", 11, gable="eave", lit=lit, fh=2.9)
        tenement(A, -12.3, 8.8, 7.2, 6, 3, 70, "w2", 12, lit=lit)
        tenement(A, 12.9, -0.2, 9.5, 6, 4, -78, "w1", 13, gable="eave", roofm="tile", lit=lit, fh=2.9)
        tenement(A, 12.8, 9.2, 7.2, 6, 3, -70, "w4", 14, lit=lit)
        stall(A, -9.2, 1.8, 72, "cloth1", 1)
        stall(A, 9.5, 2.4, -74, "cloth2", 2)
        stall(A, 9.9, 6.6, -72, "cloth1", 3)
        props([("barrel", -8.6, 4.6, 1), ("barrel", -8.0, 5.2, 0.9), ("crate", -8.4, 6.6, 1.1), ("sack", -8.8, -0.6, 1), ("sack", -8.3, -1.2, 0.85), ("barrel", 8.9, 0.2, 1.05), ("crate", 9.0, -1.1, 1.0), ("sack", 8.9, 4.8, 1)])
    A.flush(mats)
    if layer == "near":
        g = cobble_mat("Cob", (0.50, 0.43, 0.34), (0.74, 0.64, 0.50))
        mesh("Ground", np.array([(-40, -20, 0), (40, -20, 0), (40, 60, 0), (-40, 60, 0)]), [(0, 1, 2, 3)], g)
    if layer == "sky":
        rock = noise_mat("Rock", (0.36, 0.33, 0.27), (0.60, 0.54, 0.42), 0.45, detail=10, bump=1.0, bscale=0.6, dist=1.2)
        green = noise_mat("Green", (0.40, 0.45, 0.27), (0.56, 0.58, 0.36), 0.22, detail=8)
        far = noise_mat("Far", (0.50, 0.58, 0.62), (0.60, 0.66, 0.68), 0.12, detail=6)
        hill([-120, -60, -30, 0, 30, 60, 120], [10, 14, 9, 13, 10, 16, 10], 130, far, seed=1)
        hill([-60, -34, -20, -8, 8, 22, 60], [5, 8, 6, 4, 5, 7, 5], 75, green, seed=2)
        hill([-36, -25, -20, -17.5, 1, 4, 9, 18], [1, 7, 15, 18.5, 18.0, 13, 7, 2], 62, rock, seed=3)
        tm = noise_mat("Tree", (0.20, 0.26, 0.12), (0.38, 0.42, 0.20), 2.5, bump=1.0, bscale=3)
        rr = random.Random(4)
        for i in range(150):
            u = rr.random()
            xx = rr.uniform(-34, 40)
            if xx < 14:                                               # trees and bushes at the foot and on the ledges of the rock
                zz = np.interp(xx, [-36, -25, -20, -17.5, 1, 4, 9, 18], [1, 7, 15, 18.5, 18.0, 13, 7, 2]) * u ** 1.6 * 0.8
                yy = 61 + 3 * zz / 18
            else:
                zz, yy = rr.uniform(3, 6), 72
            q = rr.uniform(0.7, 1.7)
            sphere(q, (xx, yy - 0.6, zz), tm, sz=rr.uniform(0.8, 1.3), seg=12)
        cast = Acc()
        C = tf(-8.0, 64, 17.0, 0)
        for x0, x1, h, d in ((-10, -7.6, 5.2, 3), (-7.6, -5.8, 8.0, 3), (-5.8, 0, 4.0, 2), (0, 4.0, 6.6, 3), (4.0, 8.6, 3.4, 2)):
            cast.box("w2", C, x0, x1, 0, d, -3, h)
            nb = max(2, int((x1 - x0) / 0.9))
            for i in range(nb):
                a = x0 + (x1 - x0) * (i + 0.15) / nb
                cast.box("w2", C, a, a + (x1 - x0) / nb * 0.6, 0, d, h, h + 0.65)
            for i in range(max(1, int((x1 - x0) / 1.7))):
                a = x0 + (x1 - x0) * (i + 0.5) / max(1, int((x1 - x0) / 1.7))
                cast.box("glass", C, a - 0.16, a + 0.16, -0.05, 0.1, h * 0.45, h * 0.45 + 0.8)
        cast.flush(mats)


def port(layer, night=False):
    """a New England harbour town, late 1700s"""
    mats = dict(
        w1=board_mat("W1", (0.86, 0.83, 0.74)), w2=board_mat("W2", (0.62, 0.24, 0.17)), w3=board_mat("W3", (0.80, 0.63, 0.34)), w4=board_mat("W4", (0.47, 0.55, 0.55)),
        brick=stone_mat("Brick", (0.62, 0.32, 0.22), (0.52, 0.25, 0.17), (0.30, 0.11)), trim=noise_mat("Trim", (0.84, 0.81, 0.72), (0.93, 0.90, 0.82), 5),
        slate=stone_mat("Slate", (0.36, 0.30, 0.25), (0.45, 0.38, 0.31), (0.24, 0.18)), glass=flat_mat("Glass", (0.14, 0.16, 0.19), 0.12, 0.6), litglass=emit("Lit", (1.0, 0.72, 0.32), 1.0),
        bar=flat_mat("Bar", (0.90, 0.88, 0.80), 0.6), pot=flat_mat("Pot", (0.55, 0.30, 0.2), 0.8), door=board_mat("Door", (0.20, 0.34, 0.28), 0.2, True), door2=board_mat("Door2", (0.48, 0.17, 0.13), 0.2, True),
        shut=board_mat("Shut", (0.20, 0.31, 0.27), 0.12), wood=noise_mat("Wood", (0.36, 0.26, 0.17), (0.52, 0.39, 0.26), 6), wood2=board_mat("Wood2", (0.50, 0.37, 0.24), 0.16),
        cloth1=noise_mat("Cl1", (0.78, 0.70, 0.55), (0.90, 0.82, 0.68), 3), cloth2=noise_mat("Cl2", (0.28, 0.38, 0.48), (0.38, 0.48, 0.58), 3), sail=noise_mat("Sail", (0.86, 0.80, 0.68), (0.95, 0.91, 0.82), 1.2),
        hull=board_mat("Hull", (0.20, 0.15, 0.12), 0.25), stripe=flat_mat("Stripe", (0.80, 0.62, 0.28), 0.6),
        red=flat_mat("Red", (0.70, 0.18, 0.12), 0.5), ochre=flat_mat("Och", (0.86, 0.60, 0.20), 0.5), greeng=flat_mat("Grn", (0.38, 0.50, 0.20), 0.5), bread=flat_mat("Brd", (0.72, 0.48, 0.24), 0.7))
    A = Acc()
    lit = 0.35 if night else 0.0

    def house(x, y, w, d, floors, rot, wall, seed, gable):
        r = random.Random(seed)
        T = tf(x, y, 0, rot)
        h = 0.4 + floors * 2.75
        A.box("brick", T, -w / 2 - 0.03, w / 2 + 0.03, -0.03, d, 0, 0.42)
        A.box(wall, T, -w / 2, w / 2, 0, d, 0.4, h)
        for s in (-1, 1):
            A.box("trim", T, s * w / 2 - 0.12, s * w / 2 + 0.12, -0.06, 0.06, 0.4, h)
        n = max(3, int(round(w / 1.6)))
        n += 1 - n % 2
        for f in range(floors):
            for i in range(n):
                cx = -w / 2 + w * (i + 0.5) / n
                if f == 0 and i == n // 2:
                    door(A, T, cx, 1.05, 2.25, r.choice(("door", "door2")), arch=False)
                else:
                    window(A, T, cx, 1.05 + f * 2.75, 0.78, 1.45, shutter="shut" if seed % 2 else None, bars=(3, 4), lit=r.random() < lit)
        for s in (-1, 1):
            Ts = (lambda s: lambda p: T((s * (w / 2) + (-s) * p[1], p[0] * s + d / 2, p[2])))(s)
            for f in range(floors):
                for c in np.linspace(-d / 2 + 1.2, d / 2 - 1.2, max(2, int(d / 2.4))):
                    window(A, Ts, c, 1.05 + f * 2.75, 0.75, 1.4, bars=(3, 4), lit=r.random() < lit)
        A.box("trim", T, -w / 2 - 0.15, w / 2 + 0.15, -0.28, 0.05, h - 0.1, h + 0.14)
        if gable:
            rise = w * 0.48
            for yy in (0.0, d):
                A.poly(wall, [T((-w / 2, yy, h)), T((w / 2, yy, h)), T((0, yy, h + rise))], [(0, 1, 2)])
            window(A, T, 0, h + rise * 0.2, 0.75, 1.1, bars=(3, 3))
            roof(A, T, "slate", w, d, h + 0.05, rise)
            chimney(A, T, "brick", w * 0.22, d * 0.5, h + rise * 0.45, 2.3, 0.9, 1)
        else:
            rise = d * 0.38
            for s in (-1, 1):
                A.poly(wall, [T((s * w / 2, 0, h)), T((s * w / 2, d, h)), T((s * w / 2, d / 2, h + rise))], [(0, 1, 2)])
                chimney(A, T, "brick", s * (w / 2 - 0.55), d / 2, h + rise - 0.7, 2.0, 0.85, 1)
            roof(A, T, "slate", w, d, h + 0.05, rise, gable_front=False)

    def ship(x, y, s, rot):
        T0 = tf(x, y, -0.4, rot)
        T = lambda p: T0((p[0] * s, p[1] * s, p[2] * s))
        n, P, F = 26, [], []
        for i in range(n + 1):
            u = i / n
            xx = -7 + 14 * u
            b = 1.75 * (1 - abs(2 * u - 0.95) ** 3.2) * 1.0
            b = max(b, 0.05 if u > 0.5 else 0.9)
            sh = 1.9 + 1.3 * (2 * u - 1) ** 2
            for q in range(7):
                a = -1 + 2 * q / 6
                P.append(T((xx + (0.9 * u if abs(a) > 0.9 else 0), a * b, sh if abs(a) > 0.99 else sh * abs(a) ** 2.5 * 0.92)))
        for i in range(n):
            for q in range(6):
                F.append((i * 7 + q, i * 7 + 7 + q, i * 7 + 8 + q, i * 7 + 1 + q))
        A.poly("hull", P, F)
        for i in range(n):                                     # painted stripe
            for sd in (0, 6):
                a, b = P[i * 7 + sd], P[(i + 1) * 7 + sd]
                o = 0.04 if sd == 0 else -0.04
                A.poly("stripe", [(a[0], a[1] - o, a[2] - 0.55 * s), (b[0], b[1] - o, b[2] - 0.55 * s), (b[0], b[1] - o, b[2] - 0.25 * s), (a[0], a[1] - o, a[2] - 0.25 * s)], [(0, 1, 2, 3)])
        for mx, mh in ((-3.4, 11.5), (0.6, 13.5), (4.2, 11)):
            A.box("wood", T, mx - 0.13, mx + 0.13, -0.13, 0.13, 1.5, mh)
            for k, (z0, z1, wd_) in enumerate(((3.6, 6.4, 3.0), (6.7, 9.1, 2.4), (9.3, 10.8, 1.7))):
                if z1 > mh:
                    continue
                A.box("wood", T, mx - 0.09, mx + 0.09, -wd_ - 0.3, wd_ + 0.3, z1, z1 + 0.14)
                m = 8
                Q, G = [], []
                for i in range(m + 1):
                    for j in range(m + 1):
                        u, v = i / m * 2 - 1, j / m
                        Q.append(T((mx + 0.18 + 0.75 * (1 - u * u * 0.6) * math.sin(math.pi * min(1, v * 0.9 + 0.1)), u * wd_ * (1.05 - 0.10 * v), z0 + (z1 - z0) * v + 0.15 * (1 - v) * (1 - u * u))))
                for i in range(m):
                    for j in range(m):
                        G.append((i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1))
                A.poly("sail", Q, G)
    if layer == "ship":
        ship(0, 0, 1.0, 38)
    elif layer == "far":
        ship(-3.2, 27, 0.95, 58)
        ship(7.5, 34, 0.9, -50)
        house(-14.5, 16.5, 7, 6, 2, 20, "w4", 3, True)
        house(17.0, 17.5, 7.5, 6, 2, -22, "w1", 5, False)
    elif layer == "near":
        house(-12.8, -1.2, 9.0, 6.5, 2, 76, "w3", 11, False)
        house(-12.9, 8.6, 7.4, 6, 3, 68, "w1", 12, True)
        house(13.0, -0.6, 9.0, 6.5, 2, -76, "w2", 13, True)
        house(13.2, 9.0, 7.6, 6, 3, -68, "w3", 14, False)
        stall(A, -9.4, 2.4, 74, "cloth2", 1)
        stall(A, 9.8, 3.6, -74, "cloth1", 2)
        for i in range(9):                                      # quay posts
            A.box("wood", tf(-9 + i * 2.25, 15.2, 0, 0), -0.13, 0.13, -0.13, 0.13, -1, 0.9)
        A.box("wood2", tf(0, 15.2, 0, 0), -11, 11, -0.2, 0.2, -0.25, 0.05)
        props([("barrel", -8.6, 5.2, 1), ("barrel", -8.0, 5.7, 0.9), ("barrel", -8.7, 6.1, 1.0), ("crate", 8.7, 6.6, 1.2), ("sack", 8.9, 1.5, 1), ("barrel", 9.0, 0.4, 1.05), ("crate", -8.9, -0.2, 1.1), ("sack", -8.4, 0.8, 0.9), ("barrel", 4.4, 13.6, 1), ("crate", -4.8, 13.8, 1.2)])
    A.flush(mats)
    if layer == "near":
        g = cobble_mat("Cob", (0.56, 0.48, 0.38), (0.74, 0.65, 0.51), 2.9)
        mesh("Ground", np.array([(-40, -20, 0), (40, -20, 0), (40, 15.2, 0), (-40, 15.2, 0)]), [(0, 1, 2, 3)], g)
    if layer == "sky":
        far = noise_mat("Far", (0.44, 0.54, 0.52), (0.56, 0.63, 0.55), 0.12, detail=6)
        hill([-120, -60, -30, 0, 30, 60, 120], [6, 8, 5, 4, 6, 9, 6], 130, far, seed=1)
        w, nt, b = new_mat("Water", 0.12, 0.5)
        b.inputs["Base Color"].default_value = (*srgb((0.30, 0.46, 0.50)), 1)
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 0.9
        n.inputs["Detail"].default_value = 5
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (0.35, 1.2, 1)
        nt.links.new(geo.outputs["Position"], mp.inputs[0])
        nt.links.new(mp.outputs[0], n.inputs["Vector"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.5, 0.6
        nt.links.new(n.outputs[0], bp.inputs["Height"])
        nt.links.new(bp.outputs[0], b.inputs["Normal"])
        mesh("Water", np.array([(-200, 10, -0.8), (200, 10, -0.8), (200, 135, -0.8), (-200, 135, -0.8)]), [(0, 1, 2, 3)], w)


# ------------------------------------------------------------------ countryside, islands, winter
def ground(cols, name="Gr4", y1=60, scale=1.4, path=None, z=0.0, bump=0.8):
    """grass, sand or snow; path = colours of a road that comes towards us"""
    m, nt, b = new_mat(name, 0.95, 0.1)
    L, N = nt.links.new, nt.nodes.new
    geo = N("ShaderNodeNewGeometry")

    def nz(sc, det, lo, hi, c0, c1):
        n = N("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = sc, det
        L(geo.outputs["Position"], n.inputs["Vector"])
        r = N("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = lo, hi
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*srgb(c0), 1), (*srgb(c1), 1)
        L(n.outputs[0], r.inputs[0])
        return r.outputs[0], n.outputs[0]
    cur, h = nz(scale, 9, 0.34, 0.66, *cols)
    if path:
        pc, _ = nz(2.2, 8, 0.3, 0.7, *path)
        sp = N("ShaderNodeSeparateXYZ")
        w = N("ShaderNodeTexNoise")
        w.inputs["Scale"].default_value = 0.5
        L(geo.outputs["Position"], w.inputs["Vector"])
        wv = N("ShaderNodeVectorMath")
        wv.operation = "MULTIPLY_ADD"
        L(w.outputs["Color"], wv.inputs[0])
        wv.inputs[1].default_value = (0, 2.6, 0)
        L(geo.outputs["Position"], wv.inputs[2])
        L(wv.outputs[0], sp.inputs[0])
        r = N("ShaderNodeValToRGB")                                        # a broad band across the stage
        for i, (p, v) in enumerate(((0.300, 0), (0.335, 1), (0.545, 1), (0.60, 0))):
            e = r.color_ramp.elements[i] if i < 2 else r.color_ramp.elements.new(p)
            e.position, e.color = p, (v, v, v, 1)
        mr = N("ShaderNodeMapRange")
        mr.inputs[1].default_value, mr.inputs[2].default_value = -20, 20
        L(sp.outputs[1], mr.inputs[0])
        L(mr.outputs[0], r.inputs[0])
        mx = N("ShaderNodeMix")
        mx.data_type = "RGBA"
        L(r.outputs[0], mx.inputs[0])
        L(cur, mx.inputs[6])
        L(pc, mx.inputs[7])
        cur = mx.outputs[2]
    L(cur, b.inputs["Base Color"])
    bp = N("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = bump, 0.10
    L(h, bp.inputs["Height"])
    L(bp.outputs[0], b.inputs["Normal"])
    mesh("Ground", np.array([(-60, -20, z), (60, -20, z), (60, y1, z), (-60, y1, z)]), [(0, 1, 2, 3)], m)


def blob_tree(x, y, s, m, wd, seed=0, h=2.2):
    r = random.Random(seed)
    tube([(x, y, 0), (x + 0.1 * s, y, h * 0.6 * s), (x, y, h * s)], 0.17 * s, wd, None, 10)
    for k in range(13):
        a, d = r.uniform(0, 6.28), r.uniform(0, 1.15) * s
        sphere(r.uniform(0.6, 1.0) * s, (x + math.cos(a) * d, y + math.sin(a) * d * 0.7, (h + 0.8 + r.uniform(-0.6, 1.0)) * s), m, sz=0.9, seg=14)


def palm4(x, y, s, wd, gm, lean=0.8, seed=0):
    r = random.Random(seed)
    H_ = r.uniform(5.2, 6.8) * s
    P = [(x + lean * s * (t ** 1.7), y, H_ * t) for t in np.linspace(0, 1, 9)]
    tube(P, 1, wd, None, 12, rs=[0.24 * s * (1 - 0.45 * t) for t in np.linspace(0, 1, 9)])
    cx, cz = P[-1][0], P[-1][2]
    V, F = [], []
    for k in range(13):
        a = 2 * math.pi * k / 13 + r.uniform(-0.2, 0.2)
        L_ = r.uniform(2.2, 2.9) * s
        b = len(V)
        n = 11
        for i in range(n):
            t = i / (n - 1)
            rr, z = L_ * t, 0.95 * s * math.sin(t * 2.4 + 0.1) - 1.15 * s * t * t
            w = 0.36 * s * math.sin(math.pi * min(1, 0.08 + 0.92 * t)) ** 0.6
            for sg in (-1, 0, 1):
                V.append((cx + rr * math.cos(a) - sg * w * math.sin(a), y + rr * math.sin(a) + sg * w * math.cos(a), cz + z - 0.20 * s * abs(sg) - 0.05 * s * (i % 2) * abs(sg)))
        for i in range(n - 1):
            for j in range(2):
                F.append((b + i * 3 + j, b + i * 3 + j + 1, b + i * 3 + j + 4, b + i * 3 + j + 3))
    mesh("PalmL", V, F, gm, smooth=False)
    for k in range(4):
        sphere(0.17 * s, (cx + 0.22 * s * math.cos(k * 1.6), y - 0.2 * s, cz - 0.16 * s), noise_mat("Coco", (0.30, 0.19, 0.10), (0.42, 0.28, 0.15), 8), seg=12)


def water(col=(0.30, 0.46, 0.50), y0=10, y1=135, z=-0.8):
    w, nt, b = new_mat("Water" + str(col[0]), 0.12, 0.5)
    b.inputs["Base Color"].default_value = (*srgb(col), 1)
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 0.9
    n.inputs["Detail"].default_value = 5
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.35, 1.2, 1)
    nt.links.new(geo.outputs["Position"], mp.inputs[0])
    nt.links.new(mp.outputs[0], n.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.5, 0.6
    nt.links.new(n.outputs[0], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    mesh("Water", np.array([(-200, y0, z), (200, y0, z), (200, y1, z), (-200, y1, z)]), [(0, 1, 2, 3)], w)


def isle(layer, night=False):
    """a warm island: turquoise bay, palms, a little trading house"""
    wd = noise_mat("PWood", (0.40, 0.28, 0.18), (0.58, 0.43, 0.29), 3, bump=0.8, bscale=9)
    gm = noise_mat("PLeaf", (0.16, 0.36, 0.12), (0.36, 0.54, 0.20), 2.0)
    tm = noise_mat("Bush", (0.16, 0.34, 0.14), (0.34, 0.50, 0.22), 2.5, bump=1.0, bscale=3)
    if layer == "sky":
        hill([-120, -70, -45, -20, 10, 40, 80, 120], [3, 9, 21, 9, 4, 11, 5, 3], 130, noise_mat("IsF", (0.30, 0.50, 0.42), (0.44, 0.62, 0.50), 0.12, detail=6), seed=3)
        water((0.12, 0.60, 0.62), 10, 135)
    elif layer == "far":
        ground(((0.86, 0.74, 0.52), (0.95, 0.85, 0.65)), "Sand", 21, 0.8)
        for k, (x, y, s) in enumerate(((-15, 17, 1.15), (-11.5, 19, 0.95), (12.5, 18.5, 1.1), (16.5, 16, 1.25), (9.0, 20.3, 0.8))):
            palm4(x, y, s, wd, gm, 1.1 if x < 0 else -1.0, k)
        r = random.Random(2)
        for k in range(34):
            x = r.choice((-1, 1)) * r.uniform(10, 24)
            sphere(r.uniform(0.5, 1.2), (x, r.uniform(15, 20), 0.3), tm, sz=0.8, seg=14)
    elif layer == "near":
        ground(((0.84, 0.71, 0.48), (0.96, 0.86, 0.66)), "Sand", 16, 0.8)
        mats = dict(wall=board_mat("HutW", (0.72, 0.52, 0.32), 0.22, True), thatch=noise_mat("Thatch", (0.52, 0.40, 0.22), (0.78, 0.64, 0.38), 6, bump=1.0, bscale=14), post=wd,
                    trim=noise_mat("Trim", (0.84, 0.81, 0.72), (0.93, 0.90, 0.82), 5), glass=flat_mat("Glass", (0.14, 0.12, 0.10), 0.6), wood=wd, wood2=board_mat("Wood2", (0.50, 0.37, 0.24), 0.16),
                    cloth1=noise_mat("Cl1", (0.88, 0.80, 0.62), (0.97, 0.90, 0.74), 3), red=flat_mat("Red", (0.82, 0.30, 0.16), 0.5), ochre=flat_mat("Och", (0.93, 0.70, 0.18), 0.5), greeng=flat_mat("Grn", (0.44, 0.58, 0.18), 0.5), bread=flat_mat("Brd", (0.80, 0.52, 0.22), 0.7))
        A = Acc()
        for x, y, rot in ((-11.8, 4.5, 66), (12.2, 5.5, -66)):
            T = tf(x, y, 0, rot)
            A.box("wall", T, -3.2, 3.2, 0, 4.5, 0.3, 3.0)
            A.box("glass", T, -0.6, 0.6, -0.03, 0.05, 0.3, 2.3)
            for q in (-2.0, 2.0):
                A.box("glass", T, q - 0.5, q + 0.5, -0.03, 0.05, 1.2, 2.2)
            for q in (-3.2, -1.1, 1.1, 3.2):
                A.box("post", T, q - 0.09, q + 0.09, -1.5, -1.3, 0, 2.7)
            a = [(-3.9, -1.9, 2.4), (3.9, -1.9, 2.4), (3.9, 5.2, 2.4), (-3.9, 5.2, 2.4), (-1.8, 1.8, 5.4), (1.8, 1.8, 5.4)]
            A.poly("thatch", [T(p) for p in a], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)])
        stall(A, 9.3, 1.4, -74, "cloth1", 4)
        A.flush(mats)
        palm4(-8.9, 9.5, 1.0, wd, gm, 1.2, 8)
        palm4(9.4, 11.5, 0.95, wd, gm, -1.1, 9)
        props([("barrel", -8.6, 1.2, 1.05), ("barrel", -8.2, 2.0, 0.95), ("crate", 8.4, 3.6, 1.1), ("sack", -8.9, 0.2, 1), ("barrel", 8.9, -0.6, 1)])


def moor(layer, night=False, inn=True):
    """green hills, a road, dry stone walls, an inn"""
    wd = noise_mat("TWood", (0.26, 0.19, 0.13), (0.40, 0.30, 0.20), 3)
    tm = noise_mat("Tree", (0.20, 0.28, 0.12), (0.40, 0.46, 0.20), 2.5, bump=1.0, bscale=3)
    if layer == "sky":
        hill([-120, -70, -30, 0, 30, 70, 120], [8, 20, 10, 16, 9, 22, 10], 130, noise_mat("Far", (0.44, 0.54, 0.60), (0.56, 0.64, 0.66), 0.12, detail=6), seed=1)
        hill([-80, -44, -20, 6, 26, 50, 80], [6, 12, 5, 8, 4, 11, 6], 80, noise_mat("Green2", (0.40, 0.48, 0.30), (0.54, 0.60, 0.36), 0.22, detail=8), seed=2)
    elif layer == "far":
        g = noise_mat("Green3", (0.34, 0.46, 0.18), (0.54, 0.62, 0.28), 0.6, detail=9, bump=0.6, bscale=2)
        hill([-60, -26, -12, 0, 12, 26, 60], [3.2, 3.4, 1.8, 1.0, 1.6, 3.0, 3.6], 34, g, 16, seed=5)
        r = random.Random(4)
        for k in range(17):
            x = r.choice((-1, 1)) * r.uniform(5, 30)
            blob_tree(x, r.uniform(27, 31), r.uniform(0.8, 1.35), tm, wd, k)
        sh, dk = noise_mat("Wool", (0.84, 0.80, 0.72), (0.96, 0.93, 0.86), 9, bump=1.0, bscale=16), flat_mat("ShF", (0.16, 0.13, 0.12), 0.8)
        for k, (x, y) in enumerate(((-7.5, 25), (-5.8, 26), (4.5, 25.4), (6.4, 26.4), (8.4, 25))):
            sphere(0.42, (x, y, 0.85), sh, sx=1.4, seg=16)
            sphere(0.17, (x + (0.62 if k % 2 else -0.62), y - 0.1, 0.98), dk, sx=1.2, seg=12)
            for q in (-0.3, 0.3):
                cyl(0.05, 0.6, (x + q, y, 0.3), dk, n=8)
    elif layer == "near":
        ground(((0.36, 0.46, 0.17), (0.60, 0.66, 0.30)), "Grass", 26, 1.1, ((0.58, 0.47, 0.33), (0.74, 0.62, 0.45)))
        st = noise_mat("DryS", (0.42, 0.40, 0.36), (0.68, 0.64, 0.56), 1.6, bump=0.8, bscale=5)
        r = random.Random(7)
        for x0, x1 in ((-26, -4.5), (4.5, 26)):
            n = int((x1 - x0) / 0.42)
            for k in range(n):
                for q in range(3):
                    sphere(r.uniform(0.22, 0.32), (x0 + 0.42 * k + 0.2 * (q % 2), 17 + r.uniform(-0.1, 0.1), 0.16 + 0.32 * q), st, sx=1.15, sz=0.75, seg=8)
        if inn:
            mats = dict(w1=stone_mat("W1", (0.80, 0.76, 0.66), (0.72, 0.67, 0.57), bump=0.3), trim=noise_mat("Trim", (0.52, 0.46, 0.38), (0.66, 0.59, 0.49), 5), slate=stone_mat("Slate", (0.36, 0.30, 0.25), (0.46, 0.39, 0.31), (0.30, 0.16)),
                        glass=flat_mat("Glass", (0.13, 0.13, 0.15), 0.12, 0.6), litglass=emit("Lit", (1.0, 0.72, 0.32), 1.2), bar=flat_mat("Bar", (0.80, 0.76, 0.66), 0.6), pot=flat_mat("Pot", (0.62, 0.36, 0.22), 0.8),
                        door=board_mat("Door", (0.24, 0.34, 0.26), 0.2, True), door2=board_mat("Door2", (0.46, 0.18, 0.12), 0.2, True), wood=wd)
            A = Acc()
            tenement(A, 9.6, 8.5, 10.5, 6.0, 2, -24, "w1", 5, gable="eave", lit=0.55, fh=2.6)
            T = tf(9.6, 8.5, 0, -24)
            A.box("wood", T, -5.9, -5.76, -1.9, -1.76, 0, 4.3)
            A.box("wood", T, -5.9, -5.76, -1.9, -0.9, 4.1, 4.22)
            A.flush(mats)
            from pr import root
            sg = root((9.6, 8.5, 0), -24)
            b = box((1.3, 0.07, 0.95), (-5.83, -1.86, 3.35), board_mat("SignW", (0.30, 0.20, 0.12), 0.2), 0.02, parent=sg)
            text("INN", (-5.83, -1.91, 3.10), 0.62, flat_mat("SignT", (0.94, 0.80, 0.40), 0.5), parent=sg, ext=0.01)
            props([("barrel", 5.2, 6.6, 1.0), ("barrel", 5.9, 6.0, 0.9), ("crate", 6.8, 5.2, 1.0)])
        blob_tree(-11.5, 11.0, 1.7, tm, wd, 41)
        blob_tree(-15.5, 7.5, 1.9, tm, wd, 42)


def snow(layer, night=False):
    """deep winter: white hills, firs, mountains of ice"""
    wh = noise_mat("SnowH", (0.78, 0.84, 0.92), (0.96, 0.97, 1.0), 0.3, detail=7)
    if layer == "sky":
        hill([-120, -85, -60, -40, -12, 10, 34, 60, 90, 120], [16, 34, 18, 40, 20, 30, 17, 38, 20, 30], 130, noise_mat("IceM", (0.50, 0.62, 0.78), (0.84, 0.90, 0.97), 0.10, detail=10, bump=1.0, bscale=0.3), 10, seed=1)
        hill([-80, -44, -20, 6, 26, 50, 80], [6, 11, 5, 8, 4, 11, 6], 80, noise_mat("SnF", (0.68, 0.77, 0.88), (0.88, 0.92, 0.97), 0.22, detail=8), seed=2)
    else:
        gm = noise_mat("Fir", (0.12, 0.24, 0.18), (0.24, 0.36, 0.25), 4, bump=0.6)
        wd = noise_mat("TWood", (0.26, 0.19, 0.13), (0.40, 0.30, 0.20), 3)
        r = random.Random(3 if layer == "far" else 8)

        def fir(x, y, s):
            cyl(0.14 * s, 1.0 * s, (x, y, 0.5 * s), wd, n=10)
            for k in range(5):
                q, z = (1.35 - 0.24 * k) * s, (0.8 + 0.78 * k) * s
                lathe([(q, 0), (q * 0.96, 0.05 * s), (q * 0.32, 0.95 * s)], (x, y, z), gm, n=11)
                lathe([(q * 0.90, 0.10 * s), (q * 0.86, 0.17 * s), (q * 0.30, 1.0 * s)], (x + 0.03, y - 0.02, z + 0.02), wh, n=9)
        if layer == "far":
            hill([-60, -26, -12, 0, 12, 26, 60], [3.0, 3.0, 1.6, 0.9, 1.4, 2.8, 3.4], 34, wh, 16, seed=5)
            for k in range(26):
                fir(r.choice((-1, 1)) * r.uniform(4, 32), r.uniform(26, 31), r.uniform(0.9, 1.5))
        else:
            ground(((0.78, 0.84, 0.93), (0.97, 0.98, 1.0)), "SnowG", 26, 0.5)
            for x, y, s in ((-10.5, 9, 1.7), (-13.8, 5.0, 2.1), (-8.6, 14, 1.3), (11.2, 8, 1.8), (14.5, 4.5, 2.2), (9.2, 13.5, 1.35)):
                fir(x, y, s)
            for k in range(14):
                sphere(r.uniform(0.6, 1.5), (r.choice((-1, 1)) * r.uniform(7, 15), r.uniform(0, 13), 0), wh, sz=0.45, sx=1.5, seg=18)


def court(layer, night=False):
    """old court room: tall windows, panelling, benches at the sides"""
    if layer == "sky":
        return
    mats = dict(wall=noise_mat("CW", (0.62, 0.55, 0.42), (0.74, 0.67, 0.53), 1.2, detail=7), pan=board_mat("Pan", (0.36, 0.21, 0.12), 0.9, True), dark=noise_mat("Dk", (0.20, 0.12, 0.07), (0.32, 0.19, 0.11), 5),
                gold=noise_mat("Gd", (0.70, 0.52, 0.22), (0.88, 0.70, 0.34), 9), red=noise_mat("CRed", (0.40, 0.05, 0.06), (0.60, 0.10, 0.10), 1.4), trim=noise_mat("Trim", (0.78, 0.72, 0.60), (0.90, 0.85, 0.74), 5),
                glass=emit("Pane", (0.80, 0.90, 1.0), 0.95), bar=flat_mat("Bar", (0.26, 0.17, 0.10), 0.6), stone=stone_mat("St", (0.66, 0.60, 0.50), (0.58, 0.52, 0.43), (0.9, 0.42)))
    A = Acc()
    if layer == "far":
        T = tf(0, 13, 0, 0)
        A.box("wall", T, -22, 22, 0.3, 0.6, 0, 22)
        A.box("pan", T, -22, 22, 0.0, 0.3, 0, 3.0)
        A.box("dark", T, -22, 22, -0.10, 0.3, 3.0, 3.2)
        A.box("dark", T, -22, 22, -0.10, 0.3, 0, 0.35)
        for k in range(-12, 13):
            A.box("dark", T, k * 1.6 - 0.06, k * 1.6 + 0.06, -0.05, 0.3, 0.35, 3.0)
        for x in (-10.5, -5.6, 5.6, 10.5):
            window(A, T, x, 4.0, 2.0, 4.6, y=0.3, sur="trim", bars=(5, 9))
            for i in range(10):
                a0, a1 = math.pi * i / 10, math.pi * (i + 1) / 10
                A.poly("glass", [T((x, 0.27, 8.6)), T((x + math.cos(a0), 0.27, 8.6 + math.sin(a0))), T((x + math.cos(a1), 0.27, 8.6 + math.sin(a1)))], [(0, 1, 2)])
        A.box("red", T, -2.6, 2.6, 0.12, 0.30, 3.2, 9.2)
        A.box("gold", T, -2.8, 2.8, 0.05, 0.30, 9.2, 9.5)
        for x in (-7.9, 7.9, -13, 13, -3.2, 3.2):
            A.box("stone", T, x - 0.38, x + 0.38, -0.15, 0.3, 3.2, 22)
            A.box("trim", T, x - 0.52, x + 0.52, -0.25, 0.3, 10.3, 10.7)
        A.box("dark", T, -22, 22, -0.2, 0.3, 10.7, 11.2)
        A.flush(mats)
        from kit3 import cyl as _c
        for r_, m_ in ((1.15, "gold"), (0.95, "dark"), (0.80, "gold")):
            o = _c(r_, 0.05, (0, 13.06 - (1.2 - r_) * 0.12, 6.5), mats[m_], n=48)
            o.rotation_euler = (math.radians(90), 0, 0)
        for a in (-1, 1):                                                     # scales
            tube([(0, 12.9, 7.05), (a * 0.5, 12.9, 6.9)], 0.035, mats["dark"], None, 8)
            sphere(0.17, (a * 0.5, 12.9, 6.3), mats["dark"], sz=0.45, seg=16)
            for q in (-0.15, 0.15):
                tube([(a * 0.5, 12.9, 6.9), (a * 0.5 + q, 12.9, 6.33)], 0.014, mats["dark"], None, 6)
        tube([(0, 12.9, 7.15), (0, 12.9, 6.05)], 0.05, mats["dark"], None, 8)
    else:
        for x, rot in ((-10.6, 74), (10.6, -74)):
            for q in range(3):
                T = tf(x + (1 if x > 0 else -1) * q * 1.4, 3.5, 0, rot)
                A.box("pan", T, -6, 6, 0, 0.12, 0, 0.95 + 0.45 * q)
                A.box("dark", T, -6, 6, -0.08, 0.2, 0.95 + 0.45 * q, 1.06 + 0.45 * q)
        for x in (-9.4, 9.4):
            A.box("stone", tf(x, 9.6, 0, 0), -0.6, 0.6, 0, 1.2, 0, 26)
            A.box("trim", tf(x, 9.6, 0, 0), -0.75, 0.75, -0.15, 1.35, 0, 0.5)
        A.flush(mats)
        mesh("Ground", np.array([(-40, -20, 0), (40, -20, 0), (40, 14, 0), (-40, 14, 0)]), [(0, 1, 2, 3)], board_mat("Floor", (0.52, 0.36, 0.22), 0.55, True))


def main():
    kind, layer, out = sys.argv[1:4]
    sc_ = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    night = kind.endswith("_n")
    sc = reset(1, spp=int(os.environ.get("SPP", 48)))
    sc.cycles.max_bounces = 5
    world(sky=(0.35, 0.58, 0.82), horizon=(0.90, 0.90, 0.84), amb=0.80, ambcol=(0.80, 0.88, 1.0))
    light("SUN", (0, 0, 20), 4.2, 1.2, (1.0, 0.87, 0.66)).rotation_euler = (math.radians(50), 0, math.radians(-52))
    {"edin": edin, "port": port, "isle": isle, "moor": moor, "road": lambda l, n=False: moor(l, n, False), "snow": snow, "court": court}[kind.split("_")[0]](layer, night)
    sc.render.film_transparent = True
    c = bpy.data.cameras.new("C")
    o = link(bpy.data.objects.new("C", c)) or bpy.data.objects["C"]
    sc.camera = bpy.data.objects["C"]
    bpy.data.objects["C"].location = (0, -15.0, 2.6)
    aim(bpy.data.objects["C"], (0, 10, 4.3))
    c.lens = 28
    sc.render.resolution_x, sc.render.resolution_y = int(2560 * sc_), int(2160 * sc_)      # the lower two thirds = the normal frame, above it more sky for camera moves
    c.sensor_fit = "HORIZONTAL"
    c.shift_y = 360 / 2560
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.render.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
