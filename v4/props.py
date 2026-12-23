"""painted things for the puppet scenes: python3 v4/props.py <name> ... -> assets/puppets/props/<name>.png + .json"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "v3"), HERE]
from kit3 import *  # noqa: E402,F403
from pr import root  # noqa: E402
from cast import OUT, stage  # noqa: E402

PX = 600


def slab(P, h, m, z=0.0):
    n = len(P)
    V = [(x, y, z) for x, y in P] + [(x, y, z + h) for x, y in P]
    F = [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    return mesh("Slab", np.array(V), F, m, smooth=False, bevel=0.008)


HEX = [(-1.0, -0.17), (-0.52, -0.33), (1.0, -0.20), (1.0, 0.20), (-0.52, 0.33), (-1.0, 0.17)]


def wood():
    return noise_mat("Cof", (0.30, 0.18, 0.10), (0.46, 0.29, 0.16), 5, 0.6, bump=0.3)


def boards(i, m, z=0.52, h=0.40):
    a, b = np.array(HEX[i]), np.array(HEX[(i + 1) % 6])
    d = (b - a) / np.linalg.norm(b - a)
    n = np.array([d[1], -d[0]]) * 0.022
    P = [tuple(a + n), tuple(b + n), tuple(b - n), tuple(a - n)]
    slab(P, h, m, z)


def coffin_back():
    m = wood()
    slab(HEX, 0.03, m, 0.52)
    for i in (2, 3, 4, 5):
        boards(i, m)
    slab([(x * 0.95, y * 0.9) for x, y in HEX], 0.12, noise_mat("Linen", (0.80, 0.76, 0.68), (0.93, 0.90, 0.83), 6, bump=0.6), 0.55)
    dk = noise_mat("Tr", (0.22, 0.14, 0.09), (0.34, 0.23, 0.14), 6)
    for x in (-0.62, 0.62):                                        # trestles
        box((0.07, 0.66, 0.06), (x, 0, 0.49), dk, 0.008)
        for y in (-0.28, 0.28):
            for s in (-1, 1):
                box((0.045, 0.045, 0.52), (x + s * 0.09, y, 0.25), dk, 0.006, rot=(0, -s * 14, 0))


def coffin_front():
    m = wood()
    for i in (0, 1):
        boards(i, m)
    g = flat_mat("Br", (0.72, 0.55, 0.28), 0.35, 0.5, metal=0.7)
    for x in (-0.25, 0.30, 0.78):
        y = np.interp(x, [-0.52, 1.0], [-0.33, -0.20]) - 0.03
        tube([(x - 0.07, y, 0.76), (x - 0.06, y - 0.03, 0.70), (x + 0.06, y - 0.03, 0.70), (x + 0.07, y, 0.76)], 0.011, g)


def coffin_lid():
    m = wood()
    slab([(x * 1.04, y * 1.10) for x, y in HEX], 0.045, m, 0.92)
    slab([(x * 0.86, y * 0.72) for x, y in HEX], 0.035, m, 0.965)
    g = flat_mat("Br", (0.72, 0.55, 0.28), 0.35, 0.5, metal=0.7)
    box((0.62, 0.05, 0.012), (-0.25, 0, 1.005), g, 0.004)
    box((0.05, 0.26, 0.012), (-0.40, 0, 1.005), g, 0.004)


# ------------------------------------------------------------------ things for the Dexter story and the finale
def brass(name="Brass", c=(0.80, 0.55, 0.24)):
    return flat_mat(name, c, 0.28, 0.6, metal=0.85)


def pole(P0, P1, r, m, n=12):
    return tube([P0, P1], r, m, None, n)


def bedwarmer():
    """long handle, round brass pan with holes; the hand holds it at the pivot"""
    wd = noise_mat("HandW", (0.30, 0.17, 0.09), (0.48, 0.30, 0.16), 9)
    pole((0, 0, -0.32), (0, 0, 0.74), 0.020, wd)
    sphere(0.030, (0, 0, -0.32), wd, seg=14)
    b = brass()
    pole((0, 0, 0.70), (0, 0, 0.84), 0.027, b)
    o = lathe([(0.0, -0.060), (0.135, -0.055), (0.165, -0.030), (0.172, 0.0), (0.165, 0.022), (0.12, 0.045), (0.0, 0.058)], (0, 0, 1.0), b, n=48)
    o.rotation_euler = (math.radians(90), 0, 0)
    dk = flat_mat("Hole", (0.16, 0.09, 0.04), 0.8)
    for k in range(18):
        a, r = 2 * math.pi * k / 12, (0.115 if k < 12 else 0.055)
        a = a if k < 12 else 2 * math.pi * (k - 12) / 6
        sphere(0.0115, (r * math.sin(a), -0.050 - 0.012 * (r < 0.1), 1.0 + r * math.cos(a)), dk, seg=10, sy=0.4)


def barrel_(x=0, y=0, s=1.0, top=None):
    wd = noise_mat("BarW", (0.36, 0.23, 0.13), (0.54, 0.37, 0.21), 7, bump=0.5)
    ir = flat_mat("Iron", (0.17, 0.16, 0.16), 0.5, metal=0.5)
    prof = [(0.29, 0), (0.345, 0.2), (0.365, 0.45), (0.345, 0.7), (0.30, 0.9), (0.27, 0.9), (0.27, 0.80), (0.0, 0.80)]
    lathe([(r * s, z * s) for r, z in prof], (x, y, 0), wd, n=40, cap=False)
    for z in (0.10, 0.24, 0.64, 0.78):
        r = float(np.interp(z, [0, 0.2, 0.45, 0.7, 0.9], [0.29, 0.345, 0.365, 0.345, 0.30]))
        lathe([((r + 0.001) * s, z * s), ((r + 0.012) * s, (z + 0.012) * s), ((r + 0.012) * s, (z + 0.036) * s), ((r + 0.001) * s, (z + 0.05) * s)], (x, y, 0), ir, n=40, cap=False)
    if top:
        cyl(0.272 * s, 0.012, (x, y, 0.845 * s), top, n=40)


def molasses():
    m = flat_mat("Mol", (0.13, 0.05, 0.02), 0.10, 0.8)
    barrel_(0, 0, 1.0, m)
    lab = flat_mat("Lab", (0.90, 0.84, 0.68), 0.8)
    box((0.46, 0.012, 0.17), (0, -0.362, 0.44), lab, 0.004)
    text("MOLASSES", (0, -0.374, 0.402), 0.088, flat_mat("LabT", (0.16, 0.09, 0.05), 0.8), ext=0.003)
    for x, z0 in ((0.16, 0.60), (0.21, 0.42), (-0.20, 0.66)):                 # drips
        tube([(x, -0.30, 0.90), (x, -0.335, 0.86), (x, -0.365 + 0.2 * abs(z0 - 0.45) ** 2, z0)], 0.013, m, None, 10)


def barrel():
    barrel_()


def planks(w, d, h, m, x=0, y=0, z=0, n=4):
    for k in range(n):
        q = h / n
        for yy in (-d / 2, d / 2):
            box((w, 0.03, q - 0.012), (x, y + yy, z + q * (k + 0.5)), m, 0.006)
        for xx in (-w / 2, w / 2):
            box((0.03, d, q - 0.012), (x + xx, y, z + q * (k + 0.5)), m, 0.006)
    for xx in (-w / 2, w / 2):
        for yy in (-d / 2, d / 2):
            box((0.07, 0.07, h + 0.02), (x + xx, y + yy, z + h / 2), m, 0.006)


def crate():
    planks(0.95, 0.60, 0.62, noise_mat("CrW", (0.48, 0.33, 0.19), (0.68, 0.50, 0.30), 6, bump=0.4))


def crate_warm():
    """a crate full of bed warmers"""
    crate()
    b, wd = brass(), noise_mat("HandW", (0.30, 0.17, 0.09), (0.48, 0.30, 0.16), 9)
    for k, (x, a, h) in enumerate(((-0.34, -20, 0.62), (-0.16, -9, 0.80), (0.02, 3, 0.70), (0.18, 11, 0.84), (0.34, 22, 0.60))):
        a = math.radians(a)
        d = (math.sin(a), math.cos(a))
        y = 0.12 - 0.05 * (k % 2)
        pole((x, y, 0.3), (x + d[0] * h, y, 0.3 + d[1] * h), 0.018, wd)
        o = lathe([(0.0, -0.05), (0.13, -0.045), (0.155, 0.0), (0.12, 0.04), (0.0, 0.05)], (x + d[0] * (h + 0.14), y, 0.3 + d[1] * (h + 0.14)), b, n=40)
        o.rotation_euler = (math.radians(90), 0, 0)


def melt(B, mat, vox=0.012, it=6, name="Melt"):
    """balls melted together: [(centre, radii)]"""
    import bmesh
    V, F = [], []
    for c, q in B:
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
        b = len(V)
        bm.verts.ensure_lookup_table()
        V += [(c[0] + v.co.x * q[0], c[1] + v.co.y * q[1], c[2] + v.co.z * q[2]) for v in bm.verts]
        F += [tuple(b + v.index for v in f.verts) for f in bm.faces]
        bm.free()
    o = mesh(name, V, F, mat)
    r = o.modifiers.new("Rem", "REMESH")
    r.mode, r.voxel_size, r.use_smooth_shade = "VOXEL", vox, True
    s = o.modifiers.new("Sm", "SMOOTH")
    s.factor, s.iterations = 0.5, it
    return o


def chain(P, r0, r1=None, n=14):
    """balls along a line"""
    P = [np.array(p, float) for p in P]
    r1 = r0 if r1 is None else r1
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(P) - 1)
        k = min(int(t), len(P) - 2)
        c = P[k] + (P[k + 1] - P[k]) * (t - k)
        r = r0 + (r1 - r0) * i / (n - 1)
        out.append((tuple(c), (r, r, r)))
    return out


CATS = {"g": ((0.80, 0.42, 0.14), (0.95, 0.62, 0.28), (0.96, 0.88, 0.76)), "k": ((0.05, 0.05, 0.06), (0.14, 0.13, 0.14), (0.90, 0.88, 0.84)), "w": ((0.56, 0.52, 0.48), (0.76, 0.72, 0.66), (0.97, 0.95, 0.92))}


def cathead(x, y, z, fur, lt, side=0.0, s=1.0):
    """head looking at us (side = turn in degrees)"""
    c, sn = math.cos(math.radians(side)), math.sin(math.radians(side))
    R_ = lambda q: (x + s * (c * q[0] - sn * q[1]), y + s * (sn * q[0] + c * q[1]), z + s * q[2])
    B = [(R_((0, 0, 0)), (0.115 * s,) * 3), (R_((0.055, -0.045, -0.035)), (0.062 * s,) * 3), (R_((-0.055, -0.045, -0.035)), (0.062 * s,) * 3)]
    for a in (-1, 1):
        B += [(R_((a * (0.070 + 0.004 * k), 0.005, 0.075 + 0.020 * k)), ((0.036 - 0.0062 * k) * s,) * 3) for k in range(5)]
    melt(B, fur, 0.009 * s, 4, "CatH")
    ink, eye, pk = flat_mat("Ink", (0.03, 0.03, 0.03), 0.2, 0.6), flat_mat("CatE", (0.72, 0.82, 0.22), 0.1, 0.7), flat_mat("CatN", (0.86, 0.45, 0.42), 0.5)
    for a in (-1, 1):
        sphere(0.031 * s, R_((a * 0.047, -0.092, 0.018)), eye, seg=18)
        sphere(0.018 * s, R_((a * 0.046, -0.112, 0.018)), ink, seg=14, sx=0.55, sz=1.25)
        sphere(0.034 * s, R_((a * 0.026, -0.112, -0.040)), lt, seg=16, sy=0.8)
        for k in range(3):
            tube([R_((a * 0.045, -0.135, -0.036 - 0.008 * k)), R_((a * 0.155, -0.145, -0.018 - 0.028 * k))], 0.0022 * s, flat_mat("Wh", (0.95, 0.94, 0.9), 0.6), None, 5)
        tube([R_((0, -0.143, -0.040)), R_((a * 0.018, -0.140, -0.062)), R_((a * 0.034, -0.132, -0.054))], 0.0035 * s, ink, None, 6)
    sphere(0.013 * s, R_((0, -0.145, -0.024)), pk, seg=12, sx=1.3)


def cat_mats(k):
    a, b, c = CATS[k]
    return noise_mat("Cat" + k, a, b, 14, 0.9, 0.1, bump=0.5, bscale=70, dist=0.006), flat_mat("CatL" + k, c, 0.9)


def cat_sit(k):
    fur, lt = cat_mats(k)
    B = [((0, 0.06, 0.13), (0.135, 0.15, 0.13)), ((0, 0.03, 0.24), (0.115, 0.115, 0.13)), ((0, -0.01, 0.34), (0.088, 0.085, 0.10))]
    for a in (-1, 1):
        B += [((a * 0.10, 0.0, 0.08), (0.07, 0.11, 0.08)), ((a * 0.10, -0.10, 0.03), (0.045, 0.07, 0.03))]
        B += chain([(a * 0.055, -0.06, 0.28), (a * 0.05, -0.09, 0.04)], 0.040, 0.034, 8)
        B += [((a * 0.05, -0.115, 0.025), (0.040, 0.05, 0.026))]
    B += chain([(0.10, 0.12, 0.06), (0.24, 0.04, 0.05), (0.27, -0.06, 0.09), (0.21, -0.08, 0.17)], 0.036, 0.024, 16)
    melt(B, fur, 0.010, 5, "CatB")
    sphere(0.060, (0, -0.075, 0.30), lt, seg=20, sz=1.3, sy=0.6)
    cathead(0, -0.03, 0.475, fur, lt)


def cat_run(k):
    """side view, jumps to the right"""
    fur, lt = cat_mats(k)
    B = chain([(-0.20, 0, 0.30), (0.0, 0, 0.345), (0.19, 0, 0.33)], 0.098, 0.090, 12)
    for a in (-1, 1):
        B += chain([(0.20, a * 0.05, 0.28), (0.36, a * 0.05, 0.20), (0.46 - 0.07 * (a > 0), a * 0.05, 0.12)], 0.045, 0.030, 10)
        B += chain([(-0.21, a * 0.05, 0.26), (-0.33, a * 0.05, 0.22), (-0.45 + 0.09 * (a > 0), a * 0.05, 0.10)], 0.058, 0.030, 10)
    B += chain([(-0.27, 0, 0.34), (-0.42, 0, 0.44), (-0.52, 0, 0.60), (-0.60, 0, 0.64)], 0.036, 0.022, 16)
    B += chain([(0.20, 0, 0.36), (0.29, 0, 0.44)], 0.075, 0.07, 5)
    melt(B, fur, 0.011, 5, "CatR")
    cathead(0.335, -0.02, 0.475, fur, lt, 48)


def rat():
    m, pk = noise_mat("Rat", (0.26, 0.22, 0.20), (0.44, 0.38, 0.34), 20, bump=0.4, bscale=90, dist=0.004), flat_mat("RatP", (0.84, 0.55, 0.50), 0.6)
    B = chain([(-0.11, 0, 0.085), (0.0, 0, 0.095), (0.10, 0, 0.085)], 0.072, 0.055, 9) + chain([(0.12, 0, 0.09), (0.215, 0, 0.066)], 0.046, 0.017, 8)
    melt(B, m, 0.007, 4, "RatB")
    tube([(-0.17, 0, 0.07), (-0.26, 0, 0.04), (-0.34, 0, 0.07), (-0.43, 0, 0.05)], 0.0095, pk, None, 8)
    for y in (-0.035, 0.035):
        o = sphere(0.032, (0.105, y, 0.135), pk, seg=16)
        o.scale = (1, 0.35, 1)
        for x in (-0.09, 0.08):
            tube([(x, y, 0.06), (x + 0.03, y * 1.3, 0.008)], 0.011, pk, None, 8)
    sphere(0.010, (0.155, -0.034, 0.098), flat_mat("Ink", (0.03, 0.03, 0.03), 0.15, 0.7), seg=12)
    sphere(0.010, (0.232, 0, 0.066), pk, seg=10)


def coal():
    import random as _r
    r = _r.Random(3)
    m = [noise_mat("Coal%d" % k, (0.030, 0.030, 0.035), (0.13, 0.13, 0.145), 5, 0.38, 0.6, bump=0.8) for k in range(2)]
    for k in range(230):
        h = r.random() ** 1.5
        q = (1 - h) * r.random() ** 0.5
        a = r.uniform(0, 6.28)
        s = r.uniform(0.055, 0.12)
        box((s * 1.2, s, s * 0.9), (0.98 * q * math.cos(a), 0.55 * q * math.sin(a), 0.03 + 0.76 * h), m[k % 2], 0.012, rot=(r.uniform(0, 90), r.uniform(0, 90), r.uniform(0, 90)))


def coin(x, y, z, m, r=0.055, rot=(0, 0, 0)):
    o = cyl(r, 0.012, (x, y, z), m, n=22)
    o.rotation_euler = [math.radians(a) for a in rot]


def coins():
    import random as _r
    r = _r.Random(5)
    m = [flat_mat("Gold%d" % k, c, 0.28, 0.6, metal=0.8) for k, c in enumerate(((0.96, 0.72, 0.22), (0.88, 0.60, 0.16)))]
    for k in range(420):
        h = r.random() ** 1.6
        q = (1 - h) * r.random() ** 0.5
        a = r.uniform(0, 6.28)
        coin(0.92 * q * math.cos(a), 0.52 * q * math.sin(a), 0.015 + 0.72 * h * (1 - 0.25 * q), m[k % 2], 0.055, (r.uniform(-32, 32), r.uniform(-32, 32), 0))


def onecoin():
    m = flat_mat("Gold", (0.96, 0.72, 0.22), 0.25, 0.6, metal=0.8)
    coin(0, 0, 0.09, m, 0.085, (76, 0, 12))


def sack():
    m = noise_mat("SackC", (0.60, 0.48, 0.31), (0.78, 0.66, 0.46), 9, bump=0.5)
    melt([((0, 0, 0.20), (0.25, 0.20, 0.21)), ((0, 0, 0.34), (0.19, 0.16, 0.14)), ((0, 0, 0.45), (0.085, 0.08, 0.07)), ((0, 0, 0.53), (0.13, 0.11, 0.045))], m, 0.012, 5)
    lathe([(0.082, 0.0), (0.096, 0.012), (0.096, 0.028), (0.082, 0.04)], (0, 0, 0.445), noise_mat("Rope", (0.40, 0.28, 0.16), (0.55, 0.40, 0.24), 20), n=24, cap=False)
    text("$", (0, -0.215, 0.12), 0.24, flat_mat("SackT", (0.20, 0.30, 0.16), 0.8), ext=0.012)


def _bill(w=0.36, h=0.23):
    from PIL import Image, ImageDraw, ImageFont
    p = os.path.join(OUT, "props", "_bill.png")
    if not os.path.exists(p):
        im = Image.new("RGB", (720, 460), (222, 206, 164))
        d = ImageDraw.Draw(im)
        F = lambda s: ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/C059-Bold.otf", s)
        ink = (70, 44, 26)
        for q, w_ in ((14, 7), (28, 3)):
            d.rectangle((q, q, 719 - q, 459 - q), outline=ink, width=w_)
        for k in range(26):
            d.ellipse((34 + 25 * k, 36, 50 + 25 * k, 52), outline=ink, width=2)
            d.ellipse((34 + 25 * k, 408, 50 + 25 * k, 424), outline=ink, width=2)
        d.text((360, 104), "FIVE DOLLARS", font=F(64), fill=ink, anchor="mm")
        for k in range(5):
            d.line((250, 168 + 30 * k, 670, 168 + 30 * k + (k % 2)), fill=(120, 88, 58), width=5)
        d.ellipse((58, 160, 218, 320), outline=ink, width=6)
        d.text((138, 240), "5", font=F(110), fill=ink, anchor="mm")
        d.text((420, 360), "1776", font=F(70), fill=(130, 40, 28), anchor="mm")
        im.save(p)
    return img_mat("Bill", p, 0.9)


def bill():
    m = _bill()
    n = 10
    V, F, uv = [], [], []
    for i in range(n + 1):
        for j in (0, 1):
            u = i / n
            V.append((0.40 * (u - 0.5), 0.03 * math.sin(u * 5), 0.02 + 0.255 * j + 0.015 * math.sin(u * 7)))
            uv.append((u, j))
    for i in range(n):
        F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1))
    mesh("Bill", V, F, m, uv=uv)


def bills():
    """bundles of old paper money"""
    import random as _r
    r = _r.Random(2)
    pm, bd = flat_mat("BillS", (0.80, 0.72, 0.54), 0.9), flat_mat("BandB", (0.55, 0.18, 0.13), 0.8)
    top = _bill()
    for k, (x, y, z, a) in enumerate(((-0.42, 0, 0, 4), (0.02, 0.03, 0, -5), (0.46, 0, 0, 7), (-0.22, 0.0, 0.17, -4), (0.24, 0.02, 0.17, 5), (0.02, 0, 0.34, -8))):
        e = root((x, y, z), a)
        for q in range(9):
            box((0.40, 0.25, 0.017), (r.uniform(-0.006, 0.006), r.uniform(-0.006, 0.006), 0.009 + 0.018 * q), pm, 0.002, parent=e)
        V = [(-0.2, -0.125, 0.164), (0.2, -0.125, 0.164), (0.2, 0.125, 0.164), (-0.2, 0.125, 0.164)]
        mesh("BT", V, [(0, 1, 2, 3)], top, parent=e, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        box((0.055, 0.262, 0.172), (0, 0, 0.083), bd, 0.003, parent=e)


def signboard(txt, w=0.9, h=0.5, col=(0.86, 0.80, 0.66), tc=(0.12, 0.08, 0.05), size=0.2, stick=1.3, wood_=False):
    """hand-held or standing sign"""
    wd = noise_mat("StickW", (0.40, 0.27, 0.15), (0.56, 0.40, 0.24), 7)
    pole((0, 0.03, 0), (0, 0.03, stick + h * 0.9), 0.024, wd)
    b = noise_mat("BoardP", tuple(c * 0.90 for c in col), col, 5) if not wood_ else noise_mat("BoardW", (0.34, 0.22, 0.13), (0.50, 0.34, 0.20), 5)
    box((w, 0.035, h), (0, 0, stick + h / 2), b, 0.008)
    t = flat_mat("SignT", tc, 0.8)
    L_ = txt.split("|")
    for k, l in enumerate(L_):
        sz = size * (1.0 if k == 0 else 0.5)
        zz = stick + h / 2 + (0.0 if len(L_) == 1 else (0.045 if k == 0 else -h * 0.33)) - sz * 0.35
        text(l, (0, -0.024, zz), sz, t, ext=0.004)


def pubsign():
    """iron arm with a hanging board"""
    ir = flat_mat("Iron", (0.10, 0.10, 0.11), 0.5, metal=0.4)
    pole((-0.95, 0, 2.55), (0.75, 0, 2.55), 0.022, ir)
    pole((-0.95, 0, 0.0), (-0.95, 0, 2.75), 0.045, noise_mat("StickW", (0.20, 0.14, 0.10), (0.32, 0.22, 0.14), 7))
    tube([(-0.95, 0, 2.05), (-0.62, 0, 2.18), (-0.36, 0, 2.55)], 0.016, ir, None, 8)
    for x in (-0.38, 0.58):
        pole((x, 0, 2.55), (x, 0, 2.38), 0.010, ir)
    box((1.36, 0.05, 1.02), (0.1, 0, 1.87), noise_mat("PubG", (0.06, 0.18, 0.13), (0.10, 0.26, 0.18), 5), 0.015)
    g = flat_mat("PubT", (0.92, 0.74, 0.34), 0.45, 0.5)
    for a, b, c, d in ((-0.53, 0.73, 1.405, 1.435), (-0.53, 0.73, 2.305, 2.335), (-0.53, -0.50, 1.405, 2.335), (0.70, 0.73, 1.405, 2.335)):
        box((b - a, 0.012, d - c), ((a + b) / 2, -0.03, (c + d) / 2), g, 0.002)
    text("Maggie", (0.1, -0.03, 1.93), 0.29, g, ext=0.008)
    text("Dickson's", (0.1, -0.03, 1.66), 0.25, g, ext=0.008)
    text("pub", (0.1, -0.03, 1.49), 0.13, g, ext=0.006)


def mug():
    """wooden beer mug, held at the pivot"""
    wd = noise_mat("MugW", (0.44, 0.28, 0.15), (0.62, 0.43, 0.25), 12)
    lathe([(0.0, -0.09), (0.066, -0.09), (0.060, 0.02), (0.060, 0.075), (0.050, 0.075), (0.050, 0.05), (0, 0.05)], (0.055, 0, 0.09), wd, n=28, cap=False)
    fo = flat_mat("Foam", (0.97, 0.94, 0.86), 0.9)
    melt([((0.055 + 0.028 * math.cos(k), 0.028 * math.sin(k), 0.168), (0.032, 0.032, 0.026)) for k in range(7)], fo, 0.008, 3)
    ir = flat_mat("Iron", (0.17, 0.16, 0.16), 0.5, metal=0.5)
    for z in (0.03, 0.12):
        lathe([(0.062, 0), (0.068, 0.004), (0.068, 0.014), (0.062, 0.018)], (0.055, 0, z), ir, n=28, cap=False)
    tube([(-0.003, 0, 0.13), (-0.045, 0, 0.12), (-0.045, 0, 0.05), (-0.003, 0, 0.035)], 0.011, wd, None, 8)


def cart():
    """hand cart with a coffin on it, wheels are extra; drives to the right"""
    wd = noise_mat("CartW", (0.38, 0.26, 0.15), (0.56, 0.40, 0.24), 6, bump=0.4)
    box((1.9, 0.72, 0.07), (0, 0, 0.62), wd, 0.01)
    for y in (-0.33, 0.33):
        pole((-0.9, y, 0.66), (1.75, y, 0.70), 0.032, wd)
    pole((1.66, -0.36, 0.70), (1.66, 0.36, 0.70), 0.026, wd)
    pole((0, -0.42, 0.42), (0, 0.42, 0.42), 0.04, wd)
    box((0.12, 0.7, 0.18), (0, 0, 0.51), wd, 0.01)
    m = wood()
    P = [(x * 0.92, y * 0.85) for x, y in HEX]
    slab(P, 0.34, m, 0.70)
    slab([(x * 1.04, y * 1.08) for x, y in P], 0.045, m, 1.05)
    g = flat_mat("Br", (0.72, 0.55, 0.28), 0.35, 0.5, metal=0.7)
    for x in (-0.25, 0.30, 0.72):
        tube([(x - 0.07, -0.30, 0.92), (x - 0.06, -0.325, 0.86), (x + 0.06, -0.325, 0.86), (x + 0.07, -0.30, 0.92)], 0.011, g)


def wheel():
    wd, ir = noise_mat("CartW", (0.34, 0.23, 0.13), (0.50, 0.35, 0.21), 6), flat_mat("Iron", (0.17, 0.16, 0.16), 0.5, metal=0.5)
    e = root((0, 0, 0.0))
    o = lathe([(0.36, -0.03), (0.42, -0.03), (0.42, 0.03), (0.36, 0.03), (0.36, -0.03)], (0, 0, 0), wd, n=48, cap=False)
    o.rotation_euler = (math.radians(90), 0, 0)
    o2 = lathe([(0.42, -0.034), (0.434, -0.034), (0.434, 0.034), (0.42, 0.034)], (0, 0, 0), ir, n=48, cap=False)
    o2.rotation_euler = (math.radians(90), 0, 0)
    for k in range(8):
        a = math.pi * k / 4
        pole((0, 0, 0), (0.37 * math.cos(a), 0, 0.37 * math.sin(a)), 0.020, wd)
    o3 = cyl(0.065, 0.12, (0, 0, 0), wd, n=24)
    o3.rotation_euler = (math.radians(90), 0, 0)


def jdesk():
    """high desk of the judge"""
    wd, dk = noise_mat("JD", (0.32, 0.17, 0.09), (0.46, 0.26, 0.14), 4, 0.45, 0.4, bump=0.2), noise_mat("JDd", (0.20, 0.11, 0.06), (0.30, 0.17, 0.09), 4, 0.45, 0.4)
    box((2.3, 0.7, 1.15), (0, 0, 0.575), wd, 0.01)
    box((2.5, 0.86, 0.09), (0, 0, 1.19), dk, 0.015)
    box((2.44, 0.80, 0.14), (0, 0, 0.07), dk, 0.012)
    for x in (-0.76, 0, 0.76):
        box((0.62, 0.03, 0.72), (x, -0.355, 0.63), dk, 0.012)
        box((0.50, 0.03, 0.60), (x, -0.372, 0.63), wd, 0.02)
    for x, w_, c in ((-0.75, 0.42, (0.50, 0.12, 0.10)), (-0.72, 0.38, (0.16, 0.26, 0.36))):
        box((w_, 0.28, 0.075), (x, 0, 1.273 + (0.076 if w_ < 0.4 else 0)), flat_mat("Bk%.2f" % w_, c, 0.6), 0.008, rot=(0, 0, 8 if w_ < 0.4 else -4))
    pole((0.82, 0, 1.23), (0.82, 0, 1.44), 0.022, flat_mat("Cnd", (0.95, 0.92, 0.82), 0.7))
    lathe([(0.0, 0), (0.09, 0), (0.09, 0.015), (0.03, 0.03), (0, 0.03)], (0.82, 0, 1.235), brass(), n=28)


def gavel():
    wd = noise_mat("GvW", (0.36, 0.20, 0.11), (0.52, 0.31, 0.17), 8, 0.4, 0.5)
    pole((0, 0, -0.05), (0, 0, 0.27), 0.014, wd)
    o = lathe([(0.0, -0.09), (0.045, -0.09), (0.052, -0.07), (0.045, -0.05), (0.045, 0.05), (0.052, 0.07), (0.045, 0.09), (0.0, 0.09)], (0, 0, 0.28), wd, n=28)
    o.rotation_euler = (0, math.radians(90), 0)


def gallows():
    wd = noise_mat("GalW", (0.26, 0.18, 0.12), (0.42, 0.30, 0.20), 5, bump=0.4)
    box((2.6, 1.5, 0.10), (0, 0, 0.95), wd, 0.01)
    for x in (-1.15, 0, 1.15):
        for y in (-0.65, 0.65):
            box((0.12, 0.12, 0.92), (x, y, 0.46), wd, 0.008)
    for x in (-0.85, 0.85):
        box((0.14, 0.14, 2.45), (x, 0, 2.2), wd, 0.008)
        tube([(x, 0, 2.95), (x - 0.42 * np.sign(x), 0, 3.36)], 0.05, wd, None, 4)
    box((2.1, 0.15, 0.15), (0, 0, 3.42), wd, 0.008)
    for k in range(5):
        box((0.6, 0.22, 0.05), (1.62 + 0.16 * k, -0.2, 0.82 - 0.19 * k), wd, 0.006)
    rp = noise_mat("Rope", (0.66, 0.54, 0.36), (0.82, 0.70, 0.50), 30)
    pole((0, 0, 3.36), (0, 0, 2.62), 0.018, rp)
    tube([(0.13 * math.sin(a), 0, 2.45 + 0.18 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 25)], 0.018, rp, None, 8)
    cyl(0.032, 0.12, (0, 0, 2.66), rp, n=14)


def hanky():
    m = flat_mat("Hk", (0.97, 0.96, 0.93), 0.9)
    V, F = [], []
    n = 12
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n - 0.5, j / n
            V.append((0.20 * u * (0.25 + v), 0.03 * math.sin(9 * u + 3 * v), 0.03 - 0.22 * v + 0.012 * math.sin(14 * u)))
    for i in range(n):
        for j in range(n):
            F.append((i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1))
    mesh("Hk", V, F, m)


def bundle():
    """stick with a little sack, over the shoulder"""
    wd = noise_mat("StickW", (0.40, 0.27, 0.15), (0.56, 0.40, 0.24), 7)
    pole((0, 0, 0), (0, 0, 0.95), 0.017, wd)
    m = noise_mat("BunC", (0.62, 0.20, 0.16), (0.78, 0.30, 0.22), 6, bump=0.3)
    melt([((0, 0, 1.0), (0.05, 0.05, 0.05)), ((0.10, 0, 0.92), (0.15, 0.14, 0.14)), ((-0.04, 0, 1.05), (0.07, 0.03, 0.03)), ((0.04, 0, 1.06), (0.07, 0.03, 0.03))], m, 0.012, 4)


def mammoth():
    fur = noise_mat("MamF", (0.18, 0.10, 0.05), (0.40, 0.24, 0.13), 7, 0.95, 0.1, bump=1.0, bscale=22, dist=0.05)
    B = [((-0.55, 0, 1.55), (0.95, 0.72, 0.85)), ((0.35, 0, 1.80), (0.80, 0.68, 0.85)), ((0.30, 0, 2.45), (0.45, 0.42, 0.36)), ((1.18, -0.05, 2.15), (0.52, 0.48, 0.58)), ((1.10, -0.05, 2.62), (0.34, 0.32, 0.30))]
    for x in (-1.05, 0.55):
        for y in (-0.38, 0.38):
            B += chain([(x, y, 1.1), (x + (0.05 if y < 0 else 0.22), y, 0.20)], 0.33, 0.26, 8)
    B += chain([(1.55, -0.05, 2.0), (1.78, -0.05, 1.45), (1.80, -0.05, 0.85), (2.02, -0.05, 0.50), (2.25, -0.05, 0.62)], 0.24, 0.09, 20)
    o = melt(B, fur, 0.045, 6, "Mam")
    iv = flat_mat("Ivory", (0.94, 0.88, 0.74), 0.4, 0.5)
    for y in (-0.34, 0.24):
        P = [(1.45, y, 1.72), (1.75, y * 1.25, 1.20), (2.25, y * 1.4, 0.98), (2.65, y * 1.3, 1.25), (2.72, y, 1.70)]
        from scipy.interpolate import CubicSpline
        tt = np.linspace(0, 4, 26)
        tube([tuple(q) for q in CubicSpline(range(5), np.array(P))(tt)], 1, iv, None, 14, rs=list(np.interp(tt, range(5), [0.115, 0.105, 0.085, 0.060, 0.016])))
    sphere(0.055, (1.52, -0.46, 2.18), flat_mat("Ink", (0.03, 0.03, 0.03), 0.15, 0.7), seg=14)
    e = sphere(0.30, (0.86, -0.52, 2.20), fur, seg=20)
    e.scale = (0.75, 0.25, 1.05)
    tube([(-1.45, 0, 1.6), (-1.62, 0, 1.2), (-1.60, 0, 0.9)], 0.05, fur, None, 8)


def bearp():
    import pr5
    pr5.bear((0, 0, 0), 0, 0.92, None, "stand", 1.0)


def shield():
    wd, ir = board_m("ShW", (0.60, 0.20, 0.14)), flat_mat("Iron", (0.45, 0.44, 0.43), 0.4, metal=0.7)
    o = lathe([(0.0, 0.05), (0.30, 0.03), (0.36, 0.0), (0.36, -0.025), (0, -0.02)], (0, 0, 0), wd, n=48)
    o.rotation_euler = (math.radians(90), 0, 0)
    o = lathe([(0.34, -0.03), (0.385, -0.03), (0.385, 0.03), (0.34, 0.035)], (0, 0, 0), ir, n=48, cap=False)
    o.rotation_euler = (math.radians(90), 0, 0)
    sphere(0.085, (0, -0.04, 0), ir, seg=22, sy=0.6)


def board_m(name, c):
    return noise_mat(name, tuple(x * 0.8 for x in c), c, 6, 0.6)


def arrow():
    wd = noise_mat("ArW", (0.52, 0.38, 0.22), (0.68, 0.52, 0.32), 9)
    pole((-0.62, 0, 0), (0, 0, 0), 0.011, wd, 8)
    lathe([(0.0, 0.10), (0.032, 0.0), (0.0, -0.01)], (0, 0, 0), flat_mat("Iron", (0.45, 0.44, 0.43), 0.4, metal=0.7), n=10).rotation_euler = (0, math.radians(90), 0)
    f = flat_mat("Fea", (0.92, 0.90, 0.84), 0.9)
    for s_ in (-1, 1):
        mesh("Fe", [(-0.64, 0, 0), (-0.48, 0, 0), (-0.52, 0, s_ * 0.05), (-0.67, 0, s_ * 0.05)], [(0, 1, 2, 3)], f)


def spear():
    pole((0, 0, -0.9), (0, 0, 0.95), 0.016, noise_mat("StickW", (0.40, 0.27, 0.15), (0.56, 0.40, 0.24), 7))
    lathe([(0.0, 0.30), (0.055, 0.10), (0.060, 0.05), (0.022, -0.02), (0, -0.03)], (0, 0, 0.94), noise_mat("Flint", (0.36, 0.36, 0.38), (0.56, 0.56, 0.56), 12), n=6)


def logs():
    wd = noise_mat("LogW", (0.20, 0.13, 0.08), (0.36, 0.24, 0.15), 6, bump=0.6)
    for a in (20, 80, 140):
        c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        pole((-0.42 * c, -0.42 * s_, 0.06), (0.42 * c, 0.42 * s_, 0.12), 0.06, wd)
    st = noise_mat("DryS", (0.36, 0.35, 0.34), (0.56, 0.54, 0.52), 5, bump=0.8)
    for k in range(12):
        sphere(0.10, (0.58 * math.cos(k * 0.524), 0.42 * math.sin(k * 0.524), 0.05), st, seg=12, sz=0.8)


def flame():
    for c, k, z0 in (((1.0, 0.36, 0.05), 1.0, 0), ((1.0, 0.66, 0.12), 0.68, 0.02), ((1.0, 0.92, 0.50), 0.38, 0.03)):
        P = [(0, 0.95), (0.05, 0.78), (0.15, 0.62), (0.12, 0.50), (0.25, 0.34), (0.24, 0.14), (0.12, 0.0), (-0.12, 0.0), (-0.24, 0.12), (-0.26, 0.32), (-0.17, 0.44), (-0.18, 0.62), (-0.08, 0.70)]
        for _ in range(3):                                                # rounder
            P = [q for a, b in zip(P, P[1:] + P[:1]) for q in ((a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75))]
        mesh("Fl", [(x * k, -0.05 * (1 - k), z0 + z * k) for x, z in P], [tuple(range(len(P)))], emit("Fl%.2f" % k, c, 1.1), smooth=False)


def heart():
    t = np.linspace(0, 2 * math.pi, 60, endpoint=False)
    P = [(0.016 * 16 * math.sin(a) ** 3 / 16 * 16, 0.016 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in t]
    m = flat_mat("Heart", (0.90, 0.12, 0.18), 0.3, 0.6)
    o = mesh("Hrt", [(x, y, z) for y in (-0.05, 0.05) for x, z in P], [tuple(range(60)), tuple(range(60, 120))[::-1]] + [(i, (i + 1) % 60, 60 + (i + 1) % 60, 60 + i) for i in range(60)], m, smooth=False, bevel=0.03)


def spyglass():
    b = brass()
    for x0, x1, r in ((0, 0.20, 0.032), (0.18, 0.36, 0.027), (0.34, 0.50, 0.022)):
        pole((-x0, 0, 0), (-x1, 0, 0), r, b)
    pole((0, 0, 0), (-0.03, 0, 0), 0.038, noise_mat("HandW", (0.30, 0.17, 0.09), (0.48, 0.30, 0.16), 9))


def ship():
    import town
    town.port("ship")


PROPS = dict(coffin_back=(coffin_back, 0), coffin_front=(coffin_front, 0), coffin_lid=(coffin_lid, 0), bedwarmer=(bedwarmer, 0), molasses=(molasses, 0), barrel=(barrel, 0), crate=(crate, 0), crate_warm=(crate_warm, 0),
             coal=(coal, 0), coins=(coins, 0), onecoin=(onecoin, 0), sack=(sack, 0), bill=(bill, 0), bills=(bills, 0), rat=(rat, 0), mug=(mug, 0), cart=(cart, (4.0, 2.0, 0.75)), wheel=(wheel, (1.2, 1.2, 0.0, 0)), jdesk=(jdesk, (3.0, 2.0, 0.75)), gavel=(gavel, 0),
             gallows=(gallows, (4.6, 4.2, 1.8, 6, 330)), hanky=(hanky, 0), bundle=(bundle, 0), mammoth=(mammoth, (5.6, 3.4, 1.4, 6, 300)), bearp=(bearp, (2.6, 3.2, 1.2, 6)), shield=(shield, (1.2, 1.2, 0, 0)), arrow=(arrow, (1.8, 0.8, 0, 0)), spear=(spear, (1.0, 2.6, 0.1, 0)),
             logs=(logs, 0), flame=(flame, 0), heart=(heart, (1.2, 1.2, 0, 0)), spyglass=(spyglass, (1.4, 0.6, 0, 0)), ship=(ship, (17, 17, 6.4, 3, 90)), pubsign=(pubsign, (2.6, 3.2, 1.4, 6)),
             strike=(lambda: signboard("STRIKE!", 0.95, 0.46, (0.90, 0.86, 0.74), (0.66, 0.08, 0.06), 0.225, 0.95), (2.0, 2.0, 0.75)), nopay=(lambda: signboard("NO PAY,|NO COAL", 0.90, 0.52, (0.90, 0.86, 0.74), (0.12, 0.08, 0.06), 0.19, 0.95), (2.0, 2.0, 0.75)),
             newcastle=(lambda: signboard("NEWCASTLE|coal capital of England", 1.5, 0.52, (0.8, 0.8, 0.8), (0.95, 0.88, 0.66), 0.20, 1.25, True), (2.6, 2.4, 0.95)), old=(lambda: signboard("OLD DOLLARS|almost free!", 1.35, 0.55, (0.90, 0.84, 0.68), (0.14, 0.09, 0.05), 0.175, 0.75), (2.6, 2.0, 0.75)),
             soldout=(lambda: signboard("SOLD OUT", 1.15, 0.42, (0.90, 0.84, 0.68), (0.72, 0.10, 0.07), 0.20, 0.85), (2.6, 2.0, 0.75)), cats_sign=(lambda: signboard("CATS|for sale", 0.95, 0.52, (0.90, 0.84, 0.68), (0.14, 0.09, 0.05), 0.24, 0.75), (2.6, 2.0, 0.75)))
for _k in "gkw":
    PROPS["cat_sit_" + _k] = ((lambda k: lambda: cat_sit(k))(_k), (1.2, 1.0, 0.35))
    PROPS["cat_run_" + _k] = ((lambda k: lambda: cat_run(k))(_k), (1.7, 1.1, 0.40, 4))


def main():
    from paint import bleed, painting, ragged, rd, wr
    d = os.environ.get("PDIR") or os.path.join(OUT, "props")
    os.makedirs(d, exist_ok=True)
    for name in sys.argv[1:]:
        fn, o_ = PROPS[name]
        reset(1, spp=int(os.environ.get("SPP", 24)))
        fn()
        w, h, cz, el, PX = tuple(o_ or ()) + (2.6, 2.0, 0.75, 13, 600)[len(o_ or ()):]
        PX = int(PX * float(os.environ.get("K", 1)))
        sc = stage(int(PX * h))
        c = sc.camera
        c.data.ortho_scale = max(w, h)                                    # Blender takes it for the longer side
        sc.render.resolution_x, sc.render.resolution_y = int(PX * w), int(PX * h)
        c.location = (0, -10 * math.cos(math.radians(el)), cz + 10 * math.sin(math.radians(el)))
        c.rotation_euler = (math.radians(90 - el), 0, 0)
        f = os.path.join(d, name + ".png")
        sc.render.filepath = f
        bpy.ops.render.render(write_still=True)
        rgb, a = rd(f)
        ys, xs = np.nonzero(a > 0.01)
        y0, y1, x0, x1 = max(0, ys.min() - 12), ys.max() + 12, max(0, xs.min() - 12), xs.max() + 12
        rgb, a = rgb[y0:y1, x0:x1], a[y0:y1, x0:x1]
        wr(f, painting(bleed(rgb, a, 4), r=3, bristle=0.03, detail=0.75, L=5, seed=3, warm=0.03), ragged(a, 0.7))
        gx, gy = PX * w / 2, PX * h / 2 + cz * math.cos(math.radians(el)) * PX
        json.dump(dict(px_per_m=PX, pivot=[gx - x0, gy - y0]), open(os.path.join(d, name + ".json"), "w"))


if __name__ == "__main__":
    main()
