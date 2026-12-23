"""ladder of luck: steps and the small things on them"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "v3")]
from kit3 import *  # noqa: E402,F403


def hero(name="Hero", **kw):
    """our own main character: yellow hoodie, round glasses"""
    kw = dict(dict(glasses="round", hair_style="fluffy", hair=(0.20, 0.115, 0.07), fingers=0.3), **kw)
    return Person(name, "hero", **kw)


def clover(loc=(0, 0, 0), s=1.0, rot=(0, 0, 0), leaves=4, parent=None):
    """four-leaf clover, about 1.5 s tall"""
    e = empty(loc, "Clover", parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (s,) * 3
    g = noise_mat("Clv", (0.12, 0.46, 0.13), (0.22, 0.62, 0.20), 7, 0.45, 0.35, bump=0.25)
    lt = flat_mat("ClvL", (0.55, 0.84, 0.46), 0.6)
    st = flat_mat("ClvS", (0.24, 0.55, 0.20), 0.5)
    top = np.array([0, 0, 1.02])
    for k in range(leaves):
        a = math.radians(45 + 360 / leaves * k)
        V, F, n, m = [], [], 40, 7
        for i in range(m + 1):
            t = i / m
            for j in range(n):
                u = 2 * math.pi * j / n
                x = 16 * math.sin(u) ** 3 / 17.0                      # heart outline, tip at the stem
                y = (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u) + 17) / 17.0
                px, py = x * t * 0.30, (0.45 + (y - 0.45) * t) * 0.30
                dep = 0.045 * (1 - math.cos(min(1, abs(px) / 0.16) * math.pi)) * 0.5 + 0.05 * (py / 0.5) ** 2
                V.append((px * math.cos(a) + py * math.sin(a), dep, px * -math.sin(a) + py * math.cos(a)))
        for i in range(m):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        o = mesh("Leaf", np.array(V) + top, F, g, sub=1, solid=0.012, parent=e)
        P = []                                                      # light chevron on the leaf
        for q in np.linspace(-1, 1, 13):
            px, py = q * 0.150, 0.33 - 0.10 * abs(q) ** 1.3
            dep = 0.045 * (1 - math.cos(min(1, abs(px) / 0.16) * math.pi)) * 0.5 + 0.05 * (py / 0.5) ** 2 - 0.010
            P.append(top + np.array([px * math.cos(a) + py * math.sin(a), dep, px * -math.sin(a) + py * math.cos(a)]))
        tube(P, 0.008, lt, parent=e, n=6)
    tube([top + np.array([0.10 * math.sin(t * 2.2) * (1 - t), 0.02 + 0.03 * t, -1.02 * t]) for t in np.linspace(0, 1, 16)], 0.022, st, parent=e, n=10)
    return e


def look(N):
    """portrait of the new main character at the first step"""
    ladder(N, spp=24)
    column(1.25, 0.95, label="1 in 5,000", lab_h=0.24)
    clover((1.25, -0.2, 0.95), 0.95, (0, 0, 8))
    P = hero()
    P.mocap("77_02", 1, N + 2, start=2.0, face=22, at=(-0.95, -0.1), look=lambda f: ((-0.4, -9, 1.75), 1.0))
    cam([(1, (0.10, -7.4, 1.55), (0.25, 0, 1.16)), (N, (0.15, -7.2, 1.55), (0.25, 0, 1.16))], 46)


SCENES = {"look": look}
