"""3D busts of the rulers in the Koh-i-Noor story (used when no free painting of a person is at hand), transparent background:
python3 v3/royal3.py <name|all> [height in px] [samples]  ->  assets/royal3/<name>.png"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import math
import os
import sys

import numpy as np

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
sys.path.insert(0, V3)
import kit3  # noqa: E402
from human import Person, cloth_mat, flat_mat, new_mat, srgb  # noqa: E402
from kit3 import bpy, light, reset  # noqa: E402
from mathutils import Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402

GOLD = dict(rough=0.28, spec=0.5, metal=1.0)
IVORY = (0.93, 0.90, 0.82)


def gold(n="RGold", c=(0.95, 0.70, 0.28)):
    return flat_mat(n, c, 0.28, 0.5, metal=1.0)


def pearl():
    return flat_mat("RPearl", (0.93, 0.91, 0.86), 0.18, 0.6, coat=0.7)


def gem(c, n):
    return flat_mat("RGem" + n, c, 0.05, 0.8, coat=1.0)


def ball(c, r, sy=1.0, n=10, m=7):
    V, F = [], []
    for i in range(m + 1):
        t = math.pi * i / m
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append((c[0] + r * math.sin(t) * math.cos(a), c[1] + r * sy * math.sin(t) * math.sin(a), c[2] + r * math.cos(t)))
    for i in range(m):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    return V, F


def join(parts):
    V, F, k = [], [], 0
    for v, f in parts:
        V += [tuple(x) for x in v]
        F += [tuple(i + k for i in q) for q in f]
        k += len(v)
    return np.array(V, float), F


class Royal(Person):
    def _hat(self, kind):
        pass

    def _belly(self, k):
        if k > 0:
            return Person._belly(self, k)
        # k < 0: a child's face (short lower face, small nose, round cheeks)
        h0, h1, eL, eR = self._head()
        V, ez = self.V, eL[2]
        B = {b: dict(q) for b, q in self.d["bones"].items()}                 # the lips are painted where these bones are
        for b, e in (("oris03.L", "head"), ("jaw", "tail")):
            q = np.array(B[b][e], float)
            q[2] += (ez - 0.012 - q[2]) * 0.17
            B[b][e] = q
        self.d = dict(self.d, bones=B)
        x, y, z = V[:, 0], V[:, 1], V[:, 2]
        w = np.clip((z - (ez - 0.175)) / 0.055, 0, 1) * (np.abs(x) < 0.12) * (y < h0[1] + 0.10)
        lo = np.clip((ez - 0.012 - z) / 0.10, 0, 1)
        nose = np.exp(-(x / 0.015) ** 2 - ((z - (ez - 0.036)) / 0.020) ** 2) * (y < h0[1] - 0.06)
        cheek = np.exp(-((np.abs(x) - 0.046) / 0.022) ** 2 - ((z - (ez - 0.050)) / 0.028) ** 2) * (y < h0[1])
        V[:, 2] += w * np.where(z < ez - 0.012, (ez - 0.012 - z) * 0.17, 0)
        V[:, 0] *= 1 - 0.05 * w * lo
        V[:, 1] += w * nose * 0.0085 - w * cheek * 0.0045

    def robe(self, m=None):
        """the jacket cut without the shirt collar: hangs looser over the chest"""
        for o in list(bpy.data.objects):
            if o.name.startswith(self.name) and "collar" in o.name:
                bpy.data.objects.remove(o)
        self._collar(self.top.data.materials[0])

    def head_c(self):
        h0, h1, eL, eR = self._head()
        return np.array([0, h0[1] + 0.006, eL[2]])

    # ---------------------------------------------------------- cloth wound around the head
    def band(self, r, z, up=0.0, tilt=0.0, w=0.020, th=0.012, seed=0, sharp=0.75, sy=1.12, n=96, m=14):
        """one turn of cloth: up = how much higher it runs at the front, tilt = left end lower than the right one"""
        c = self.head_c()
        rng = np.random.default_rng(seed)
        ph = rng.uniform(0, 6.28, 4)
        V, F = [], []
        for i in range(n):
            a = 2 * math.pi * i / n - math.pi
            wob = 0.0022 * math.sin(3 * a + ph[0]) + 0.0014 * math.sin(7 * a + ph[1])
            pk = math.exp(-(abs(a) / 1.05) ** (2 * sharp))
            zc = z + up * (pk - 0.35) + tilt * math.sin(a) + wob
            rr = r + 0.0016 * math.sin(5 * a + ph[2])
            for k in range(m):
                q = 2 * math.pi * k / m
                g = 1 + 0.10 * math.sin(4 * q + 6 * a / math.pi + ph[3])                 # small pleats along the cloth
                dr, dz = th * math.cos(q) * g, w * math.sin(q) * g
                V.append(c + np.array([(rr + dr) * math.sin(a), -(rr + dr) * sy * math.cos(a), zc + dz + 0.25 * dr]))
        for i in range(n):
            for k in range(m):
                F.append((i * m + k, i * m + (k + 1) % m, ((i + 1) % n) * m + (k + 1) % m, ((i + 1) % n) * m + k))
        return V, F

    def dome(self, prof, lobes=0, amp=0.0, sy=1.12, n=64):
        c = self.head_c()
        V, F = [], []
        for i, (r, z) in enumerate(prof):
            t = i / (len(prof) - 1)
            for j in range(n):
                a = 2 * math.pi * j / n
                q = r * (1 + amp * t * math.cos(lobes * a)) if lobes else r
                V.append(c + np.array([q * math.sin(a), -q * sy * math.cos(a), z + (amp * 0.10 * t * t * math.cos(lobes * a) if lobes else 0)]))
        for i in range(len(prof) - 1):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        F.append(tuple(range((len(prof) - 1) * n, len(prof) * n)))
        return V, F

    def on_head(self, name, parts, mat, sub=1):
        V, F = join(parts)
        return self._mesh(name, V, F, bone="head", mats=[mat], sub=sub, attrs={"rest": V})

    def jewel(self, a, z, r, col, tag, off=0.0, size=1.0, sy=1.12):
        """a gem in gold with a ring of pearls, on the turban at angle a (0 = front)"""
        c = self.head_c()
        p = c + np.array([(r + off) * math.sin(a), -(r + off) * sy * math.cos(a), z])
        o = np.array([math.sin(a), -math.cos(a), 0.0])
        t = np.array([math.cos(a), math.sin(a), 0.0])
        s = size
        disc = []
        for k in range(24):
            q = 2 * math.pi * k / 24
            disc.append(p + t * 0.0165 * s * math.cos(q) + np.array([0, 0, 0.021 * s * math.sin(q)]) + o * 0.002)
        V = disc + [x + o * 0.004 for x in disc] + [p + o * 0.0075]
        F = [(k, (k + 1) % 24, 24 + (k + 1) % 24, 24 + k) for k in range(24)] + [(24 + k, 24 + (k + 1) % 24, 48) for k in range(24)]
        self._mesh("jw" + tag, np.array(V), F, bone="head", mats=[gold()], sub=0)
        v, f = ball((0, 0, 0), 1, n=16, m=10)
        v = [p + o * (0.006 + 0.007 * s * x[1] * -1) + t * 0.0105 * s * x[0] + np.array([0, 0, 0.0145 * s * x[2]]) for x in v]
        self._mesh("gm" + tag, np.array(v), f, bone="head", mats=[gem(col, tag)], sub=0)
        P = [ball(p + t * 0.0205 * s * math.cos(q) + np.array([0, 0, 0.0255 * s * math.sin(q)]) + o * 0.004, 0.0040 * s) for q in np.linspace(0, 2 * math.pi, 16)[:-1]]
        self.on_head("jp" + tag, P, pearl(), 0)
        return p, o, t

    def plume(self, p, o, t, h=0.13, col=(0.02, 0.02, 0.025), curl=0.05, w=0.024, side=1):
        """feather that rises from the jewel and bends over"""
        rng = np.random.default_rng(4)
        up = np.array([0, 0, 1.0])
        sp = lambda s: p + o * (0.004 + 0.010 * s) + up * (0.018 + h * (s - 0.16 * s ** 3)) + (t * side * 0.8 - o * 0.9) * curl * s ** 2.2  # noqa: E731
        V, F = [], []
        for i in range(620):
            s = rng.uniform(0.04, 1)
            a, b = sp(s), sp(min(1.0, s + 0.02))
            d = (b - a) / (np.linalg.norm(b - a) + 1e-9)
            sd = rng.choice((-1, 1))
            L = w * math.sin(math.pi * min(1, 0.18 + 0.80 * s)) ** 0.7 * rng.uniform(0.75, 1.1)
            q = t * sd + d * 1.0 + o * rng.normal(0, 0.22)
            q /= np.linalg.norm(q)
            e = a + q * L - up * 0.15 * L
            n_ = np.cross(q, o)
            k = len(V)
            V += [a - n_ * 0.0008, a + n_ * 0.0008, (a + e) / 2 + n_ * 0.0010 + d * 0.001, (a + e) / 2 - n_ * 0.0010 + d * 0.001, e]
            F += [(k, k + 1, k + 2, k + 3), (k + 3, k + 2, k + 4)]
        self._mesh("plume", np.array(V), F, bone="head", mats=[flat_mat("RPlume", col, 0.5, 0.4, sheen=0.4)], sub=0)

    def long_beard(self, L0=0.05, n=5200, wide=0.068, mustache=0.0):
        rng = np.random.default_rng(self.seed + 21)
        lx, mz = self.lip
        x = rng.uniform(-wide, wide, n)
        z = mz + rng.uniform(-0.058, 0.055, n)
        k = ~((np.abs(x) < 0.026) & (z > mz - 0.013) & (z < mz + 0.007)) & (z < mz + 0.014 + np.abs(x) * 0.50 + 0.012 * (np.abs(x) > 0.045))
        P, N, ok = self._face_project(list(zip(x[k], z[k])))
        lo = np.clip((mz + 0.012 - P[:, 2]) / 0.065, 0, 1)                                 # 0 on the lip, 1 under the chin
        D = np.stack([P[:, 0] * -2.2 * lo + np.sign(P[:, 0]) * 0.30 * (1 - lo), -0.22 * lo, -np.ones(len(P))], 1) + rng.normal(0, 0.10, (len(P), 3))
        s = (D * N).sum(1, keepdims=True)
        D -= N * np.minimum(s, 0) * 1.0                                                   # never into the skin
        D /= np.linalg.norm(D, axis=1, keepdims=True)
        L = (0.013 + L0 * lo ** 0.8) * rng.uniform(0.65, 1.1, len(P))
        self._ribbons("beard", (P + N * 0.0006)[ok], D[ok], N[ok], L[ok], np.full(ok.sum(), 0.0010), self._hairmat(), 5)
        if mustache:
            m = 620
            u = rng.uniform(0, 1, m)
            sd = rng.choice((-1, 1), m)
            xz = [(q * (0.004 + 0.030 * v), mz + 0.0125 + rng.normal(0, 0.0016) - 0.005 * v) for q, v in zip(sd, u)]
            P, N, ok = self._face_project(xz)
            D = np.stack([sd * 1.0, 0.10 * np.ones(m), -0.55 + 0.75 * mustache * u], 1)
            D -= N * np.minimum((D * N).sum(1, keepdims=True), 0)
            D /= np.linalg.norm(D, axis=1, keepdims=True)
            self._ribbons("mou", (P + N * 0.0012)[ok], D[ok], N[ok], (0.009 + 0.009 * u)[ok], np.full(ok.sum(), 0.0007), self._hairmat(), 4)

    # ---------------------------------------------------------- things lying on the robe
    def _onrobe(self):
        if not hasattr(self, "_rb"):
            me = self.top.data
            self._rb = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
        return self._rb

    def robe_pt(self, x, z):
        h = self._onrobe().ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
        if h[0] is None:
            return None, None
        n = h[1] if h[1].y < 0 else -h[1]
        return np.array(h[0]), np.array(n)

    def neckz(self):
        return self.d["bones"]["neck01"]["head"][2]

    def pearls(self, drop, half, r=0.0062, mat=None, tag="", pend=None, z0=0.0):
        """string of pearls hanging `drop` below the neck, `half` wide at the shoulders"""
        nz = self.neckz() + z0
        T = np.linspace(-1, 1, 600)
        pts = []
        for u in T:
            x = half * math.sin(u * math.pi / 2)
            z = nz - drop * (1 - abs(u) ** 2.4)
            p, n = self.robe_pt(x, z)
            if p is not None:
                pts.append(p + n * r * 0.9)
        B, last = [], None
        for p in pts:
            if last is None or np.linalg.norm(p - last) >= 2.02 * r:
                B.append(ball(p, r))
                last = p
        V, F = join(B)
        self._mesh("prl" + tag, V, F, bone="spine01", mats=[mat or pearl()], sub=0)
        if pend is not None:
            p, n = self.robe_pt(0, nz - drop - 0.012)
            v, f = ball((0, 0, 0), 1, n=16, m=10)
            self._mesh("pnd" + tag, np.array([p + n * 0.004 + np.array([0.011 * a, 0.006 * b, 0.015 * c]) for a, b, c in v]), f, bone="spine01", mats=[gem(pend, "p" + tag)], sub=0)
            self._mesh("pnr" + tag, np.array([p + n * 0.002 + np.array([0.0145 * a, 0.004 * b, 0.0185 * c]) for a, b, c in v]), f, bone="spine01", mats=[gold()], sub=0)

    def strip(self, path, w, mat, tag, lift=0.0035):
        """gold border sewn on the robe along (x, z) points"""
        P = []
        for (x0, z0), (x1, z1) in zip(path[:-1], path[1:]):
            m = max(2, int(math.hypot(x1 - x0, z1 - z0) / 0.006))
            P += [(x0 + (x1 - x0) * i / m, z0 + (z1 - z0) * i / m) for i in range(m)]
        P.append(path[-1])
        V, F = [], []
        for i, (x, z) in enumerate(P):
            a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]
            d = np.array([b[0] - a[0], b[1] - a[1]])
            d /= np.linalg.norm(d) + 1e-9
            s = np.array([-d[1], d[0]])
            q = [self.robe_pt(x + s[0] * k * w, z + s[1] * k * w) for k in (-1, -0.33, 0.33, 1)]
            if any(y[0] is None for y in q):
                continue
            V += [y[0] + y[1] * lift * (1 if k in (1, 2) else 0.55) for k, y in enumerate(q)]
        for i in range(len(V) // 4 - 1):
            for k in range(3):
                F.append((i * 4 + k, i * 4 + k + 1, i * 4 + k + 5, i * 4 + k + 4))
        self._mesh("strp" + tag, np.array(V), F, bone="spine01", mats=[mat], sub=1)


def brocade(m, col=(0.95, 0.72, 0.30), k=24.0, size=0.20):
    """small gold flowers woven into the robe"""
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    L = nt.links.new
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "rest"
    sp = nt.nodes.new("ShaderNodeSeparateXYZ")
    L(at.outputs["Vector"], sp.inputs[0])

    def M(op, a, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for i, v in enumerate((a, c)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            elif v is not None:
                L(v, n.inputs[i])
        return n.outputs[0]
    row = M("FLOOR", M("MULTIPLY", sp.outputs[2], k))
    u = M("SUBTRACT", M("FRACT", M("ADD", M("MULTIPLY", sp.outputs[0], k), M("MULTIPLY", row, 0.5))), 0.5)
    v = M("SUBTRACT", M("FRACT", M("MULTIPLY", sp.outputs[2], k)), 0.5)
    r = M("SQRT", M("ADD", M("MULTIPLY", u, u), M("MULTIPLY", v, v)))
    ang = M("ARCTAN2", u, v)
    pet = M("ADD", size, M("MULTIPLY", M("COSINE", M("MULTIPLY", ang, 5.0)), size * 0.35))
    f = M("MULTIPLY", M("SUBTRACT", pet, r), 18.0, True)
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    old = b.inputs["Base Color"]
    if old.is_linked:
        L(old.links[0].from_socket, mx.inputs[6])
    else:
        mx.inputs[6].default_value = old.default_value
    mx.inputs[7].default_value = (*srgb(col), 1)
    L(f, mx.inputs[0])
    L(mx.outputs[2], old)
    L(M("MULTIPLY", f, 0.75), b.inputs["Metallic"])


def turban(P, col, kind, seed=1):
    m = cloth_mat(P.name + "_turb", col, rough=0.72, folds=0.35)
    B = []
    if kind == "sikh":                                         # high front, the layers meet in the middle of the forehead
        for i in range(8):
            t = i / 7
            B.append(P.band(0.092 + 0.022 * math.sin(math.pi * (0.20 + 0.62 * t)), 0.050 + 0.088 * t, 0.036 - 0.006 * t, 0.010 * (-1) ** i, 0.0150, 0.0125, seed + i, 0.62))
        B.append(P.dome([(0.098, 0.105), (0.104, 0.130), (0.094, 0.155), (0.070, 0.172), (0.038, 0.180), (0.010, 0.182)]))
    elif kind == "mughal":                                     # low and flat, bands crossing each other
        for i, (r, z, tl, w) in enumerate(((0.094, 0.050, 0.000, 0.0155), (0.101, 0.064, 0.012, 0.015), (0.106, 0.078, -0.014, 0.016), (0.108, 0.092, 0.016, 0.016), (0.104, 0.106, -0.012, 0.015), (0.096, 0.119, 0.010, 0.013))):
            B.append(P.band(r, z, 0.010, tl, w, 0.0125, seed + i))
        B.append(P.dome([(0.095, 0.100), (0.098, 0.122), (0.086, 0.140), (0.060, 0.151), (0.030, 0.155), (0.008, 0.156)]))
    elif kind == "small":
        for i in range(3):
            B.append(P.band(0.094 + 0.004 * i, 0.050 + 0.018 * i, 0.012, 0.010 * (-1) ** i, 0.0145, 0.0115, seed + i))
    P.on_head("turban", B, m)
    return m


def common(P, trim, robe_dots=True, dots=(0.95, 0.72, 0.30)):
    P.robe()
    nz = P.neckz()
    if robe_dots:
        brocade(P.top.data.materials[0], dots)
    g = gold("RTrim", trim)
    for s in (-1, 1):
        P.strip([(s * 0.082, nz + 0.012), (s * 0.055, nz - 0.055), (s * 0.004, nz - 0.150)], 0.0125, g, f"v{s}")
    P.strip([(0, nz - 0.150), (0, nz - 0.45)], 0.0125, g, "c")


def shahjahan():
    P = Royal("Shah", "tourist", "brown", "black", "short", top=("jacket", (0.86, 0.46, 0.10)), fingers=0.2, hat="cap", seed=3)
    P.long_beard(0.040, mustache=0.6)
    common(P, (0.95, 0.72, 0.30))
    turban(P, (0.78, 0.20, 0.13), "mughal", 5)
    P.on_head("tb", [P.band(0.1085, 0.080, 0.010, 0.0, 0.0050, 0.0140, 3)], gold())
    p, o, t = P.jewel(0.0, 0.090, 0.1165, (0.02, 0.36, 0.16), "a", 0.002, 1.15)
    P.plume(p, o, t, 0.120, (0.03, 0.03, 0.035), 0.055, 0.020)
    P.pearls(0.085, 0.085, 0.0060, tag="1")
    P.pearls(0.150, 0.100, 0.0066, tag="2", pend=(0.55, 0.01, 0.04))
    P.pearls(0.215, 0.110, 0.0060, gem((0.02, 0.36, 0.16), "e"), tag="3")
    return P


def nader():
    P = Royal("Nader", "tourist", "tan", "black", "short", top=("jacket", (0.52, 0.05, 0.07)), fingers=0.2, hat="cap", seed=8)
    P.long_beard(0.085, 6800, mustache=0.9)
    common(P, (0.95, 0.72, 0.30))
    red = cloth_mat("NadHat", (0.62, 0.05, 0.06), rough=0.8, folds=0.15)
    P.on_head("hat", [P.dome([(0.093, 0.050), (0.098, 0.085), (0.099, 0.120), (0.098, 0.150), (0.094, 0.178), (0.080, 0.190), (0.045, 0.180), (0.010, 0.176)], 4, 0.17)], red)
    turban(P, IVORY, "small", 9)
    p, o, t = P.jewel(0.0, 0.094, 0.108, (0.55, 0.01, 0.04), "a", 0.002, 1.15)
    P.plume(p, o, t, 0.105, (0.90, 0.88, 0.83), 0.050, 0.020)
    P.pearls(0.110, 0.090, 0.0064, tag="1", pend=(0.02, 0.36, 0.16))
    P.pearls(0.185, 0.105, 0.0064, tag="2")
    return P


def ahmadshah():
    P = Royal("Ahmad", "tourist", "tan", "black", "short", top=("jacket", (0.07, 0.30, 0.20)), fingers=0.2, hat="cap", seed=12)
    P.long_beard(0.055, mustache=0.7)
    common(P, (0.95, 0.72, 0.30))
    turban(P, (0.88, 0.84, 0.74), "mughal", 14)
    # gold crown with points around the turban
    c = P.head_c()
    V, F = [], []
    n = 72
    for j in range(n):
        a = 2 * math.pi * j / n
        k = abs(((j + 4.5) % 9) - 4.5) / 4.5
        for r, z in ((0.1125, 0.058), (0.1165, 0.080), (0.1205, 0.092 + 0.044 * (1 - k) ** 1.2)):
            V.append(c + np.array([r * math.sin(a), -r * 1.12 * math.cos(a), z]))
    for j in range(n):
        for i in range(2):
            F.append((j * 3 + i, ((j + 1) % n) * 3 + i, ((j + 1) % n) * 3 + i + 1, j * 3 + i + 1))
    o_ = P._mesh("crown", np.array(V), F, bone="head", mats=[gold()], sub=0)
    so = o_.modifiers.new("S", "SOLIDIFY")
    so.thickness = 0.003
    P.on_head("cb", [ball(c + np.array([0.1225 * math.sin(a), -0.1225 * 1.12 * math.cos(a), 0.141]), 0.0055) for a in np.arange(8) * math.pi / 4], pearl(), 0)
    for i, a in enumerate((-0.785, 0.785)):
        P.jewel(a, 0.083, 0.117, (0.02, 0.36, 0.16), f"s{i}", 0.002, 0.62)
    p, o, t = P.jewel(0.0, 0.086, 0.117, (0.55, 0.01, 0.04), "a", 0.003, 0.95)
    P.plume(p + np.array([0, 0, 0.02]), o, t, 0.110, (0.03, 0.03, 0.035), 0.050, 0.018)
    P.pearls(0.100, 0.090, 0.0064, tag="1", pend=(0.02, 0.36, 0.16))
    P.pearls(0.170, 0.105, 0.0060, tag="2")
    return P


def ranjit():
    P = Royal("Ranjit", "tourist", "brown", (0.86, 0.85, 0.83), "short", top=("jacket", (0.10, 0.17, 0.42)), fingers=0.2, hat="cap", seed=16)
    P.long_beard(0.105, 7600, mustache=0.4)
    common(P, (0.95, 0.72, 0.30))
    turban(P, (0.93, 0.60, 0.16), "sikh", 17)
    p, o, t = P.jewel(0.0, 0.100, 0.1155, (0.02, 0.36, 0.16), "a", 0.004, 1.0)
    P.plume(p, o, t, 0.110, (0.92, 0.90, 0.86), 0.050, 0.018)
    P.pearls(0.120, 0.092, 0.0068, tag="1", pend=(0.55, 0.01, 0.04))
    P.pearls(0.200, 0.108, 0.0068, tag="2")
    return P


def duleep():
    P = Royal("Duleep", "tourist", "brown", "black", "short", top=("jacket", (0.66, 0.07, 0.10)), fingers=0.3, belly=-1, hat="cap", seed=21)
    common(P, (0.95, 0.72, 0.30))
    turban(P, (0.95, 0.80, 0.42), "sikh", 22)
    p, o, t = P.jewel(0.0, 0.098, 0.1155, (0.02, 0.36, 0.16), "a", 0.004, 1.25)
    P.plume(p, o, t, 0.120, (0.94, 0.92, 0.88), 0.055, 0.020)
    for i, (d, h) in enumerate(((0.070, 0.082), (0.115, 0.094), (0.165, 0.102), (0.220, 0.110))):
        P.pearls(d, h, 0.0066, tag=str(i), pend=(0.55, 0.01, 0.04) if i == 3 else None)
    return P


def clive():
    P = Royal("Clive", "cardigan", "light", (0.90, 0.89, 0.87), None, top=("jacket", (0.66, 0.05, 0.06)), belly=0.35, fingers=0.2, seed=26)
    hm = P._hairmat()
    c = P.head_c()
    n, m = 180, 22
    V, F = [], []
    for j in range(n):                                         # powdered wig, brushed back
        a = 2 * math.pi * j / n - math.pi
        zl = 0.054 - 0.118 * float(np.clip((abs(a) - 0.95) / 0.75, 0, 1)) ** 1.2 + 0.006 * math.cos(6 * a) * (abs(a) < 0.9)
        for i in range(m):
            t = i / (m - 1)
            z = zl + (0.150 - zl) * math.sin(t * math.pi / 2)
            q = (z - 0.030) / 0.122
            r = 0.103 * math.sqrt(max(0.0004, 1 - q * q)) if z > 0.030 else 0.103 - 0.10 * (0.030 - z)
            r *= 1 - 0.10 * (1 - t) ** 4
            r += 0.0016 * math.sin(46 * a + 5 * t) * (1 - t ** 3) + 0.0012 * math.sin(23 * a)
            V.append(c + np.array([r * math.sin(a), -r * (1.10 if abs(a) < 1.57 else 1.16) * math.cos(a) + 0.004, z]))
    for j in range(n):
        for i in range(m - 1):
            F.append((j * m + i, ((j + 1) % n) * m + i, ((j + 1) % n) * m + i + 1, j * m + i + 1))
    parts = [(V, F)]
    for s in (-1, 1):                                          # two rolls above each ear, as worn in the 1760s
        for k in range(2):
            z, x0 = 0.014 - 0.027 * k, 0.100 - 0.002 * k
            V, F = [], []
            for i in range(15):
                y = -0.022 + 0.088 * i / 14
                r = 0.0155 * (1 - 0.35 * (abs(i - 7) / 7) ** 3)
                for j in range(16):
                    a = 2 * math.pi * j / 16
                    V.append(c + np.array([s * (x0 + r * math.cos(a)), y, z + r * math.sin(a)]))
            for i in range(14):
                for j in range(16):
                    F.append((i * 16 + j, i * 16 + (j + 1) % 16, (i + 1) * 16 + (j + 1) % 16, (i + 1) * 16 + j))
            F += [tuple(range(16)), tuple(range(14 * 16, 15 * 16))]
            parts.append((V, F))
    P.on_head("rolls", parts, hm)
    nz = P.neckz()
    w = cloth_mat("Cravat", (0.95, 0.94, 0.92), rough=0.8, folds=0.6)
    R_ = []
    for i in range(4):                                         # white neck cloth
        V, F = [], []
        ring = P._neck_ring(0.030 - 0.013 * i, 0.007 + 0.003 * i, 48)
        for q in ring:
            d = q - np.array([0, ring[:, 1].mean(), q[2]])
            d /= np.linalg.norm(d) + 1e-9
            for k in range(10):
                a = 2 * math.pi * k / 10
                V.append(q + d * 0.006 * math.cos(a) + np.array([0, 0, 0.0085 * math.sin(a)]))
        for a in range(48):
            for k in range(10):
                F.append((a * 10 + k, a * 10 + (k + 1) % 10, ((a + 1) % 48) * 10 + (k + 1) % 10, ((a + 1) % 48) * 10 + k))
        R_.append((V, F))
    V, F = join(R_)
    P._mesh("cravat", V, F, bone="neck01", mats=[w], sub=1, attrs={"rest": V})
    g = gold("RTrim", (0.95, 0.72, 0.30))
    for s in (-1, 1):
        P.strip([(s * 0.070, nz - 0.005), (s * 0.062, nz - 0.10), (s * 0.058, nz - 0.42)], 0.014, g, f"l{s}")
    for s in (-1, 1):
        for k in range(5):
            p, n = P.robe_pt(s * 0.093, nz - 0.085 - 0.060 * k)
            if p is not None:
                v, f = ball(p + n * 0.003, 0.0085, 0.6, 14, 8)
                P._mesh(f"bt{s}{k}", np.array(v), f, bone="spine01", mats=[g], sub=0)
    P.strip([(0, nz - 0.030), (0, nz - 0.42)], 0.054, cloth_mat("Vest", (0.92, 0.88, 0.78), rough=0.8, folds=0.3), "w", 0.006)
    for k in range(5):
        p, n_ = P.robe_pt(0, nz - 0.10 - 0.055 * k)
        v, f = ball(p + n_ * 0.004, 0.0065, 0.6, 14, 8)
        P._mesh(f"vb{k}", np.array(v), f, bone="spine01", mats=[g], sub=0)
    return P


WHO = {"shahjahan": (shahjahan, 24), "nader": (nader, -24), "ahmadshah": (ahmadshah, 22), "ranjit": (ranjit, -22), "duleep": (duleep, 16), "clive": (clive, -26)}


def shoot(name, H, spp):
    fn, face = WHO[name]
    sc = reset(4, spp)
    w = bpy.data.worlds.new("W")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.80, 0.88, 1.0, 1), 0.55
    P = fn()
    P.mocap("18_08", 1, 4, start=5.0, face=face, at=(0, 0))
    if name == "duleep":                                       # a boy of ten: larger head, narrow shoulders
        for b, k in (("head", 1.20), ("neck01", 1.0)):
            P.ob.pose.bones[b].scale = (k,) * 3
        for s in "LR":
            P.ob.pose.bones[f"clavicle.{s}"].scale = (0.86,) * 3
    sc.frame_set(2)
    bpy.context.view_layer.update()
    hd = P.ob.matrix_world @ P.ob.pose.bones["head"].head
    zc = hd.z - 0.045
    light("AREA", (hd.x - 1.5, -2.0, hd.z + 1.1), 95, 1.3, (1, 0.96, 0.90), hd)
    light("AREA", (hd.x + 1.8, -1.6, hd.z + 0.1), 26, 1.6, (0.85, 0.92, 1.0), hd)
    light("AREA", (hd.x + 0.9, 1.7, hd.z + 0.9), 85, 0.9, (1, 0.95, 0.88), hd)
    light("AREA", (hd.x - 1.2, 1.5, hd.z + 0.6), 45, 0.9, (0.9, 0.95, 1.0), hd)
    cam = bpy.data.objects.new("C", bpy.data.cameras.new("C"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.lens, cam.data.sensor_width = 85, 36
    cam.location = (hd.x, hd.y - 2.45, zc + 0.10)
    kit3.aim(cam, (hd.x, hd.y, zc))
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = int(H * 1.0), H, 100
    cam.data.sensor_fit = "VERTICAL"
    cam.data.sensor_height = 26.0
    sc.render.film_transparent = True
    sc.view_layers[0].use_pass_vector = sc.view_layers[0].use_pass_z = False
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    os.makedirs(f"{R}/assets/royal3", exist_ok=True)
    p = f"{R}/assets/royal3/{name}.png" if H >= 700 else f"{R}/{REN}/test/royal_{name}.png"
    sc.render.filepath = p
    bpy.ops.render.render(write_still=True)
    print("done", p, flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    names = list(WHO) if a[0] == "all" else a[0].split(",")
    H = int(a[1]) if len(a) > 1 else 1000
    spp = int(a[2]) if len(a) > 2 else 40
    for n in names:
        shoot(n, H, spp)
