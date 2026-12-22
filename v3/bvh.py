"""CMU mocap (BVH) -> global joint rotations and root track, in Blender axes (facing -Y, Z up)."""
import os

import numpy as np

ROOT = "/home/user/una-dinosauria/cmu-mocap/data"
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "mocap")
A = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)  # y-up/+z-forward -> z-up/-y-forward


def _rot(axis, deg):
    a = np.radians(deg)
    c, s = np.cos(a), np.sin(a)
    o, z = np.ones_like(a), np.zeros_like(a)
    if axis == "X":
        m = [[o, z, z], [z, c, -s], [z, s, c]]
    elif axis == "Y":
        m = [[c, z, s], [z, o, z], [-s, z, c]]
    else:
        m = [[c, -s, z], [s, c, z], [z, z, o]]
    return np.moveaxis(np.array(m), -1, 0)


def path(clip):
    s = clip.split("_")[0]
    p = os.path.join(CACHE, clip + ".bvh")
    return p if os.path.exists(p) else os.path.join(ROOT, f"{int(s):03d}", clip + ".bvh")


def load(clip):
    """-> dict(names, parent, off (J,3), R (F,J,3,3) global rotations, pos (F,3) root, dt); frame 0 is the T-pose"""
    lines = open(path(clip)).read().split("\n")
    names, parent, off, chans, stack = [], [], [], [], []
    i, cur, end = 0, -1, False
    while True:
        l = lines[i].strip()
        i += 1
        if l.startswith(("ROOT", "JOINT")):
            names.append(l.split()[1])
            parent.append(stack[-1] if stack else -1)
            off.append([0, 0, 0])
            chans.append([])
            cur = len(names) - 1
        elif l.startswith("End Site"):
            end = True
            cur = -2
        elif l == "{":
            stack.append(cur)
        elif l == "}":
            stack.pop()
            if end:
                end = False
        elif l.startswith("OFFSET"):
            if not end:
                off[stack[-1]] = [float(x) for x in l.split()[1:]]
        elif l.startswith("CHANNELS"):
            chans[stack[-1]] = l.split()[2:]
        elif l.startswith("MOTION"):
            break
    n = int(lines[i].split()[1])
    dt = float(lines[i + 1].split()[2])
    M = np.array([[float(x) for x in l.split()] for l in lines[i + 2:i + 2 + n]])
    n = len(M)
    J = len(names)
    R = np.zeros((n, J, 3, 3))
    pos = np.zeros((n, 3))
    c = 0
    for j in range(J):
        L = np.repeat(np.eye(3)[None], n, 0)
        for ch in chans[j]:
            v = M[:, c]
            c += 1
            if ch.endswith("position"):
                pos[:, "XYZ".index(ch[0])] = v
            else:
                L = L @ _rot(ch[0], v)
        R[:, j] = L if parent[j] < 0 else R[:, parent[j]] @ L
    off = np.array(off)
    R = A @ R @ A.T
    return dict(names=names, parent=parent, off=off @ A.T, R=R, pos=pos @ A.T, dt=dt)


def fk(d, f):
    """global joint positions at frame f"""
    P = np.zeros((len(d["names"]), 3))
    for j, p in enumerate(d["parent"]):
        P[j] = d["pos"][f] if p < 0 else P[p] + d["R"][f, p] @ d["off"][j]
    return P


if __name__ == "__main__":
    import sys
    d = load(sys.argv[1])
    P = fk(d, 0)
    print(len(d["R"]), "frames", d["dt"])
    for n, p in zip(d["names"], P):
        print(f"{n:16s}", p.round(2))
