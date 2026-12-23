"""painted things for the puppet scenes: python3 v4/props.py <name> ... -> assets/puppets/props/<name>.png + .json"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(HERE), "v3"), HERE]
from kit3 import *  # noqa: E402,F403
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


PROPS = dict(coffin_back=(coffin_back, 0), coffin_front=(coffin_front, 0), coffin_lid=(coffin_lid, 0))


def main():
    from paint import bleed, painting, ragged, rd, wr
    d = os.path.join(OUT, "props")
    os.makedirs(d, exist_ok=True)
    for name in sys.argv[1:]:
        fn, _ = PROPS[name]
        reset(1, spp=24)
        fn()
        w, h, el = 2.6, 2.0, 13
        sc = stage(int(PX * h))
        c = sc.camera
        c.data.ortho_scale = w
        sc.render.resolution_x, sc.render.resolution_y = int(PX * w), int(PX * h)
        c.location = (0, -10 * math.cos(math.radians(el)), 0.75 + 10 * math.sin(math.radians(el)))
        c.rotation_euler = (math.radians(90 - el), 0, 0)
        f = os.path.join(d, name + ".png")
        sc.render.filepath = f
        bpy.ops.render.render(write_still=True)
        rgb, a = rd(f)
        ys, xs = np.nonzero(a > 0.01)
        y0, y1, x0, x1 = max(0, ys.min() - 12), ys.max() + 12, max(0, xs.min() - 12), xs.max() + 12
        rgb, a = rgb[y0:y1, x0:x1], a[y0:y1, x0:x1]
        wr(f, painting(bleed(rgb, a, 4), r=3, bristle=0.03, detail=0.75, L=5, seed=3, warm=0.03), ragged(a, 0.7))
        gx, gy = PX * w / 2, PX * h / 2 + 0.75 * math.cos(math.radians(el)) * PX
        json.dump(dict(px_per_m=PX, pivot=[gx - x0, gy - y0]), open(os.path.join(d, name + ".json"), "w"))


if __name__ == "__main__":
    main()
