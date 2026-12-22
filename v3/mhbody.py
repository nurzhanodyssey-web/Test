"""CC0 MakeHuman base mesh -> numpy data for v3/human.py (Blender axes, metres, facing -Y)."""
import json
import os

import numpy as np

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "mh")


def _axes(v):
    v = np.asarray(v, float)
    return np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1) * 0.1


def load(morph=1.0):
    V, uv, groups, g = [], [], {}, None
    for l in open(os.path.join(D, "base.obj")):
        if l.startswith("v "):
            V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("vt "):
            uv.append([float(x) for x in l.split()[1:3]])
        elif l.startswith("g "):
            g = l.split()[1]
            groups.setdefault(g, [])
        elif l.startswith("f "):
            groups[g].append([int(x.split("/")[0]) - 1 for x in l.split()[1:]])
    V = np.array(V)
    t = np.array([[float(x) for x in l.split()] for l in open(os.path.join(D, "caucasian-male-young.target"))
                  if l.strip() and l[0] != "#"])
    V[t[:, 0].astype(int)] += t[:, 1:] * morph
    sk = json.load(open(os.path.join(D, "default.mhskel")))
    joints = {k: V[np.array(i)].mean(0) for k, i in sk["joints"].items()}
    bones = {}
    for n, b in sk["bones"].items():
        bones[n] = dict(parent=b["parent"], head=_axes(joints[b["head"]]), tail=_axes(joints[b["tail"]]))
    w = json.load(open(os.path.join(D, "default_weights.mhw")))["weights"]
    V = _axes(V)
    zmin = V[np.unique(np.array([i for f in groups["body"] for i in f]))][:, 2].min()
    V[:, 2] -= zmin
    for b in bones.values():
        b["head"][2] -= zmin
        b["tail"][2] -= zmin
    return dict(V=V, groups={k: f for k, f in groups.items() if not k.startswith("joint")}, bones=bones, weights=w)


if __name__ == "__main__":
    d = load()
    print(d["V"].shape, {k: len(f) for k, f in d["groups"].items()})
    b = d["bones"]
    for n in ("root", "head", "upperarm01.L", "lowerarm01.L", "wrist.L", "upperleg01.L", "lowerleg01.L", "foot.L"):
        print(n, b[n]["head"].round(3), b[n]["tail"].round(3))
