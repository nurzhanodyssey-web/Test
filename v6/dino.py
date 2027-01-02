"""Our own long-necked dinosaur: implicit surface -> mesh -> assets/dino6.npz (python3 v6/dino.py); build() makes the Blender object, about 9 m long"""
import math
import os
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v3"]
from rhino import cone, ell, nets, smax, smin  # noqa: E402
F = os.path.join(R, "assets", "dino6.npz")
HIP = {"fl": (1.02, 1), "fr": (1.02, -1), "bl": (-0.98, 1), "br": (-0.98, -1)}


def chain(P, pts, rs, k=0.12, flat=1.0):
    d = None
    for (a, b), (ra, rb) in zip(zip(pts, pts[1:]), zip(rs, rs[1:])):
        c = cone(P, a, b, ra, rb, flat)
        d = c if d is None else smin(d, c, k)
    return d


NECK = [(1.15, 0, 2.55), (1.95, 0, 3.15), (2.50, 0, 3.95), (2.82, 0, 4.75), (3.05, 0, 5.15)]


def body(P):
    P = P.copy()
    P[..., 1] = np.abs(P[..., 1])
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    d = ell(P, (0.0, 0, 2.15), (1.62, 0.86, 0.86), 4)
    d = smin(d, ell(P, (-0.75, 0, 2.15), (0.95, 0.74, 0.78)), 0.25)
    d = smin(d, ell(P, (0.85, 0, 2.28), (0.80, 0.70, 0.78), 12), 0.25)
    d = smin(d, chain(P, NECK, (0.56, 0.38, 0.27, 0.215, 0.20), 0.20), 0.30)
    d = smin(d, chain(P, [(-1.25, 0, 2.15), (-2.3, 0, 1.85), (-3.4, 0, 1.45), (-4.5, 0, 1.25), (-5.4, 0, 1.38)], (0.55, 0.34, 0.20, 0.10, 0.035), 0.20), 0.30)
    for hx in (1.02, -0.98):
        f = 1 if hx > 0 else -1
        L = cone(P, (hx, 0.42, 1.95), (hx + 0.10 * f, 0.50, 1.05), 0.44, 0.255)
        L = smin(L, cone(P, (hx + 0.10 * f, 0.50, 1.05), (hx - 0.02 * f, 0.50, 0.25), 0.245, 0.225), 0.08)
        L = smin(L, ell(P, (hx + 0.06, 0.50, 0.10), (0.31, 0.27, 0.13)), 0.08)
        d = smin(d, L, 0.14)
        for a in (0, 48, -48):
            t = math.radians(a)
            d = smin(d, ell(P, (hx + 0.06 + 0.27 * math.cos(t), 0.50 + 0.23 * math.sin(t), 0.075), (0.085, 0.080, 0.080)), 0.02)
    h = ell(P, (3.18, 0, 5.28), (0.34, 0.225, 0.235), -8)
    h = smin(h, ell(P, (3.50, 0, 5.16), (0.30, 0.190, 0.135), -8), 0.10)        # snout
    h = smin(h, ell(P, (3.45, 0, 5.03), (0.28, 0.165, 0.075), -8), 0.04)        # lower jaw
    h = smin(h, ell(P, (3.20, 0.135, 5.41), (0.12, 0.075, 0.095)), 0.06)        # brow
    d = smin(d, h, 0.16)
    m = np.abs(z - (5.085 - 0.10 * (x - 3.45) + 0.10 * np.clip(3.30 - x, 0, 1))) - 0.008
    d = smax(d, -np.where(x > 3.20, np.maximum(m, -(d + 0.030)), 1.0), 0.012)
    d = smax(d, -ell(P, (3.72, 0.075, 5.24), (0.035, 0.018, 0.022), -20), 0.015)
    d = smax(d, -z, 0.02)
    return d


def make(step=0.034):
    lo, hi = np.array([-5.6, -1.15, -0.06]), np.array([3.95, 1.15, 5.75])
    n = ((hi - lo) / step).astype(int) + 1
    ax = [np.linspace(lo[i], lo[i] + step * (n[i] - 1), n[i], dtype=np.float32) for i in range(3)]
    D = np.empty(n, np.float32)
    for i in range(0, n[0], 24):
        D[i:i + 24] = body(np.stack(np.meshgrid(ax[0][i:i + 24], ax[1], ax[2], indexing="ij"), -1))
    V, T = nets(D)
    V = (V * step + lo).astype(np.float32)
    nb = len(V)
    vs, fs, ms = [V], [T], [np.zeros(len(T), np.int8)]
    o = nb
    for s in (1, -1):                                                         # eyes: white ball, dark pupil in front of it
        for r, c, m in ((0.085, (3.235, s * 0.170, 5.400), 1), (0.046, (3.268, s * 0.222, 5.405), 2)):
            v, f = [], []
            for i in range(13):
                for j in range(20):
                    a, b = math.pi * i / 12, 2 * math.pi * j / 20
                    v.append((c[0] + r * math.sin(a) * math.cos(b), c[1] + r * math.sin(a) * math.sin(b), c[2] + r * math.cos(a)))
            for i in range(12):
                for j in range(20):
                    f.append((o + i * 20 + j, o + i * 20 + (j + 1) % 20, o + (i + 1) * 20 + (j + 1) % 20, o + (i + 1) * 20 + j))
            vs.append(np.array(v, np.float32))
            fs.append(np.array(f))
            ms.append(np.full(len(f), m, np.int8))
            o += len(v)
    np.savez_compressed(F, V=np.concatenate(vs), F=np.concatenate(fs).astype(np.int32), M=np.concatenate(ms))
    print(o, "points")


def skin(bpy, col=((0.30, 0.47, 0.24), (0.48, 0.64, 0.33)), belly=(0.80, 0.78, 0.55)):
    nm = f"DinoS{col}"
    m = bpy.data.materials.get(nm)
    if m:
        return m
    from human import new_mat, srgb
    m, nt, b = new_mat(nm, 0.62, 0.3)
    N, L = nt.nodes.new, nt.links.new
    tc, n1, rp = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeValToRGB")
    n1.inputs["Scale"].default_value, n1.inputs["Detail"].default_value = 1.3, 3
    L(tc.outputs["Object"], n1.inputs["Vector"])
    L(n1.outputs["Fac"], rp.inputs[0])
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[0].color = 0.42, (*srgb(col[0]), 1)
    rp.color_ramp.elements[1].position, rp.color_ramp.elements[1].color = 0.58, (*srgb(col[1]), 1)
    at = N("ShaderNodeAttribute")
    at.attribute_name = "belly"
    mx = N("ShaderNodeMix")
    mx.data_type = "RGBA"
    L(at.outputs["Fac"], mx.inputs[0])
    L(rp.outputs[0], mx.inputs[6])
    mx.inputs[7].default_value = (*srgb(belly), 1)
    L(mx.outputs[2], b.inputs["Base Color"])
    vo, bp = N("ShaderNodeTexVoronoi"), N("ShaderNodeBump")
    vo.inputs["Scale"].default_value = 11
    bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.45, 0.02
    L(tc.outputs["Object"], vo.inputs["Vector"])
    L(vo.outputs["Distance"], bp.inputs["Height"])
    L(bp.outputs[0], b.inputs["Normal"])
    return m


def bend(V, yaw, pitch):
    """turns the neck and head, more and more towards the head, along the line of the neck (true bend, no crushing)"""
    V = V.astype(float)
    K = np.array(NECK + [(3.45, 0, 5.25)], float)
    m = 120
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
    t = np.linspace(0, 1, m)
    C = np.stack([np.interp(t * d[-1], d, K[:, i]) for i in range(3)], 1)
    for _ in range(30):                                                       # soft line without corners
        C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
    T = np.gradient(C, axis=0)
    w = np.clip(t / 0.86, 0, 1)
    w = w * w * (3 - 2 * w)

    def R_(a, b):                                                             # pitch about y (b), then yaw about z (a)
        ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
        return np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]]) @ np.array([[cb, 0, -sb], [0, 1, 0], [sb, 0, cb]])
    Rs = np.stack([R_(math.radians(yaw) * k, math.radians(pitch) * k) for k in w])
    dP = np.einsum("nij,nj->ni", Rs, T)
    P = C[0] + np.r_[np.zeros((1, 3)), np.cumsum((dP[1:] + dP[:-1]) / 2, axis=0)]
    out = V.copy()
    sel = np.nonzero((V[:, 0] > 0.9) & (V[:, 2] > 2.3))[0]
    for q in np.array_split(sel, 12):
        D = np.linalg.norm(V[q][:, None] - C[None], axis=2)
        i = D.argmin(1)
        e = np.exp(-((D - D.min(1, keepdims=True)) / 0.10) ** 2)              # soft choice of the place on the line
        e /= e.sum(1, keepdims=True)
        del i
        X = np.einsum("mij,nmj->nmi", Rs, V[q][:, None] - C[None]) + P[None]
        out[q] = (X * e[..., None]).sum(1)
    return out


def build(bpy, name="Dino", loc=(0, 0, 0), face=0.0, scale=1.0, col=None):
    """keys: yaw (-1..1), down (0..1), up, legs fl fr bl br (-1..1), tail (-1..1); looks towards -y at face 0"""
    from human import flat_mat
    z = np.load(F)
    V, Q, M_ = z["V"].astype(float), z["F"], z["M"]
    rot = lambda v: np.stack([v[:, 1], -v[:, 0], v[:, 2]], 1)                 # noqa: E731
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(p) for p in rot(V)], [], [tuple(int(i) for i in q) for q in Q])
    g = lambda n, c, r, s=0.3: bpy.data.materials.get(n) or flat_mat(n, c, r, s)   # noqa: E731
    for m in (skin(bpy, **({"col": col} if col else {})), g("DnE", (0.97, 0.96, 0.92), 0.15, 0.6), g("DnP", (0.03, 0.025, 0.02), 0.06, 0.8)):
        me.materials.append(m)
    me.polygons.foreach_set("material_index", M_.astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(Q), bool))
    me.update()
    nz = np.empty(len(V) * 3, np.float32)
    me.vertices.foreach_get("normal", nz)
    be = np.clip((-nz[2::3] - 0.15) / 0.6, 0, 1) * (V[:, 2] > 0.9)
    me.attributes.new("belly", "FLOAT", "POINT").data.foreach_set("value", be.astype(np.float32))
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler, o.scale = loc, (0, 0, math.radians(face)), (scale,) * 3
    o.shape_key_add(name="Basis")
    K = dict(yaw=bend(V, 60, 0), down=bend(V, 0, -45), down2=bend(V, 0, -95), up=bend(V, 0, 22))
    for n, (hx, sy) in HIP.items():
        w = np.clip((1.75 - V[:, 2]) / 0.9, 0, 1) ** 1.2 * (np.abs(V[:, 0] - hx) < 0.80) * (V[:, 1] * sy > 0.06)
        a = math.radians(24) * w
        p, q = V[:, 0] - hx, V[:, 2] - 1.85
        e = V.copy()
        e[:, 0], e[:, 2] = hx + p * np.cos(a) - q * np.sin(a), 1.85 + p * np.sin(a) + q * np.cos(a)
        K[n] = e
    e = V.copy()
    e[:, 1] += 0.9 * np.clip((-1.3 - V[:, 0]) / 4.1, 0, 1) ** 1.7
    K["tail"] = e
    for n, v in K.items():
        k = o.shape_key_add(name=n)
        k.slider_min, k.slider_max = -1.5, 1.5
        k.data.foreach_set("co", rot(v).astype(np.float32).ravel())
    return o


def live(o, N, walk=None, yaw=None, down=None, ph=0.0, stride=44):
    """walk(f) = distance gone (m) -> legs; yaw / down = fn(frame)"""
    import x6
    k = o.data.shape_keys.key_blocks
    fs = list(range(0, N + 3))
    if walk:
        for n, p in (("fl", 0.0), ("br", 0.20), ("fr", 0.5), ("bl", 0.70)):
            x6.curves(k[n], "value", fs, [math.sin(2 * math.pi * (walk(f) / 2.3 + p)) for f in fs])
    x6.curves(k["yaw"], "value", fs, [(yaw(f) if yaw else 0.22 * math.sin(f * 0.05 + ph)) for f in fs])
    D = [(down(f) if down else 0.05 * math.sin(f * 0.07 + ph) + 0.05) for f in fs]
    x6.curves(k["down"], "value", fs, [(2 * d if d < 0.5 else 2 - 2 * d) for d in D])
    x6.curves(k["down2"], "value", fs, [max(0, 2 * d - 1) for d in D])
    x6.curves(k["tail"], "value", fs, [0.8 * math.sin(f * 0.075 + ph) for f in fs])
    return o


if __name__ == "__main__":
    make()
