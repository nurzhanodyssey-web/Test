"""Costumed 3D figures -> painted cut-out parts for the puppet scenes (v4/puppet.py).
python3 v4/cast.py <name> [--look]   -> assets/puppets/<name>/{torso,armL,foreL,...,head}.png + rig.json
--look renders the whole figure only."""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
sys.path[:0] = [os.path.join(R, "v3"), HERE]
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
import human  # noqa: E402
import mhbody  # noqa: E402
import outfits as tx  # noqa: E402
from human import Person, cloth_mat, flat_mat, smooth, vert_normals  # noqa: E402
from kit3 import aim, light, noise_mat, reset, world  # noqa: E402

OUT = os.path.join(R, "assets", "puppets")


# ------------------------------------------------------------------ painted-on coat fronts
def frock(name, coat, vest, trim=(196, 158, 84), shirt=(236, 230, 216), vb=(210, 176, 100), open_=0.055, plain=False):
    im, d = tx.new(coat)
    dark = tuple(int(c * 0.60) for c in coat)
    neck = 1.50
    tx.poly(d, [(-0.075, neck + 0.08), (0.075, neck + 0.08), (open_ + 0.012, 1.30), (open_, 1.10), (open_ + 0.035, 0.75), (-open_ - 0.035, 0.75), (-open_, 1.10), (-open_ - 0.012, 1.30)], vest)
    tx.poly(d, [(-0.060, neck + 0.08), (0.060, neck + 0.08), (0.030, 1.36), (0.0, 1.30), (-0.030, 1.36)], shirt)          # cravat
    for k in range(5):
        z = 1.47 - 0.034 * k
        w = 0.046 - 0.006 * k
        tx.line(d, [(-w, z + 0.010), (-w * 0.3, z - 0.004), (w * 0.4, z + 0.006), (w, z - 0.008)], tuple(int(c * 0.86) for c in shirt), 5)
    if not plain:
        for k in range(11):
            tx.dot(d, 0.0, 1.275 - 0.048 * k, 0.0062, tuple(int(c * 0.6) for c in vb))
            tx.dot(d, -0.001, 1.276 - 0.048 * k, 0.0046, vb)
    tx.line(d, [(0.0, 1.29), (0.0, 0.76)], tuple(int(c * 0.72) for c in vest), 4)
    e = [(0.075, neck + 0.06), (open_ + 0.012, 1.30), (open_, 1.10), (open_ + 0.035, 0.75)]
    tx.line(d, [(x + 0.004, z) for x, z in e], dark, 10, True)
    if not plain:
        tx.line(d, [(x + 0.013, z) for x, z in e], trim, 9, True)
        for k in range(9):
            for s in (-1, 1):
                z = 1.36 - 0.060 * k
                x = np.interp(z, [0.75, 1.10, 1.30, 1.56], [open_ + 0.035, open_, open_ + 0.012, 0.075]) + 0.030
                tx.line(d, [(s * (x - 0.012), z), (s * (x + 0.030), z)], trim, 6)
                tx.dot(d, s * (x + 0.002), z, 0.0085, tuple(int(c * 0.55) for c in trim))
                tx.dot(d, s * (x + 0.001), z + 0.001, 0.0066, trim)
        for s in (-1, 1):                                          # pocket flaps
            tx.poly(d, [(s * 0.105, 0.955), (s * 0.185, 0.965), (s * 0.182, 0.905), (s * 0.145, 0.895), (s * 0.108, 0.905)], tuple(int(c * 0.86) for c in coat))
            tx.line(d, [(s * 0.105, 0.955), (s * 0.108, 0.905), (s * 0.145, 0.895), (s * 0.182, 0.905), (s * 0.185, 0.965)], trim, 7)
    im = tx.fabric(im, 4, 3)
    q = os.path.join(tx.OUT, f".{name}_{os.getpid()}.png")                   # several renders run side by side: never leave a half-written file
    im.save(q)
    os.replace(q, os.path.join(tx.OUT, f"top_{name}.png"))
    return name


def V3(*a):
    return np.array(a, float)


def face(d, nose=0.0, nosew=0.0, jaw=0.0, cheeks=0.0, chin=0.0, brow=0.0, lips=0.0, long=0.0, smile=0.0, btilt=0.0):
    """caricature: moves the features of the base head; values around -1 .. 1.5"""
    V = d["V"]
    e = d["bones"]["eye.L"]["head"]
    x, y, z = V[:, 0], V[:, 1], V[:, 2] - e[2]
    head = human.sstep(z, -0.150, -0.110) * (np.abs(x) < 0.12)
    front = human.sstep(-y, 0.06, 0.12)

    def g(cx, cy, cz, sx, sy, sz):
        return np.exp(-((np.abs(x) - cx) / sx) ** 2 - ((y - cy) / sy) ** 2 - ((z - cz) / sz) ** 2) * head
    tip = V[(np.abs(x) < 0.01) & (np.abs(z + 0.035) < 0.02) & (head > 0)][:, 1].min()
    n = g(0, tip, -0.036, 0.017, 0.030, 0.022)
    b = g(0, tip + 0.012, -0.012, 0.012, 0.030, 0.020)
    dy = -0.020 * nose * n - 0.009 * nose * b
    dz = -0.006 * nose * n
    dx = np.sign(x) * 0.008 * nosew * g(0.012, tip + 0.012, -0.040, 0.012, 0.02, 0.012)
    c = g(0.052, -0.095, -0.045, 0.028, 0.05, 0.030)
    dx += np.sign(x) * 0.014 * cheeks * c
    dy += -0.010 * cheeks * c * front
    j = human.sstep(-z, 0.045, 0.095) * head
    dx += x * 0.20 * jaw * j
    q = g(0, tip + 0.028, -0.112, 0.024, 0.035, 0.020)
    dy += -0.016 * chin * q
    dz += -0.008 * chin * q
    dy += -0.006 * brow * g(0.02, tip + 0.02, 0.026, 0.03, 0.03, 0.012)
    dy += -0.005 * lips * g(0, tip + 0.012, -0.073, 0.020, 0.02, 0.010)
    dz += -0.10 * long * np.clip(-z - 0.02, 0, 0.12) * head
    if smile:                                                              # corners of the mouth up and out, fuller cheeks
        ax = np.abs(x)
        mo = np.exp(-((z + 0.073) / 0.016) ** 2) * human.sstep(-ax, -0.050, -0.026) * front * head
        t = np.clip(ax / 0.0265, 0, 1.25)
        dz += (0.0105 * t ** 2 - 0.0015) * smile * mo
        dx += np.sign(x) * 0.0055 * smile * t * mo
        ck = g(0.040, -0.105, -0.048, 0.017, 0.04, 0.016) * front
        dy += -0.0060 * smile * ck
        dz += 0.0045 * smile * ck
    V[:, 0] += dx
    V[:, 1] += dy
    V[:, 2] += dz


class Doll(Person):
    """Person + period costume"""
    def __init__(self, name, sex="m", morph=1.0, look=None, **kw):
        d = mhbody.load(morph)
        face(d, **(look or {}))
        old, human.base = human.base, lambda: d
        self.sex = sex
        self.smile, self.btilt = (look or {}).get("smile", 0.0), (look or {}).get("btilt", 0.0)
        h = kw.get("hair", "brown")
        self.beard_col = h if isinstance(h, tuple) else dict(black=(0.05, 0.045, 0.045), brown=(0.17, 0.095, 0.05), grey=(0.45, 0.44, 0.42)).get(h, (0.17, 0.10, 0.06))
        super().__init__(name, **kw)
        human.base = old

    def _beard(self, kind):
        """painted figures get a modelled beard: overlapping curls along the jaw"""
        if kind not in ("full", "short"):
            return super()._beard(kind)
        rng = np.random.default_rng(self.seed + 9)
        h = self.beard_col
        m = noise_mat(self.name + "_bd", tuple(x * 0.55 for x in h), tuple(min(1, x * 1.35) for x in h), 60, 0.45, 0.45, bump=0.9, bscale=140, dist=0.004)
        c, eL = self.hc()
        mz = self.lip[1]
        V = self.V
        ang = np.degrees(np.arctan2(V[:, 0], -(V[:, 1] - c[1])))
        rad = np.hypot(V[:, 0], V[:, 1] - c[1])

        def surf(a, z):
            k = (np.abs(ang - a) < 6) & (np.abs(V[:, 2] - z) < 0.008) & (rad < 0.16)
            return rad[k].max() if k.any() else 0
        ref = surf(0, mz)
        thick = 1.0 if kind == "full" else 0.75
        it = []
        rows = np.arange(0, 0.135, 0.0125)
        A = np.arange(-75, 76, 10.0)
        chin = {}
        for j, dz in enumerate(rows):
            z = c[2] + 0.004 - dz
            for a in A + (5 if j % 2 else 0):
                if abs(a) > 78 or a > 60 or (a > 34 and z > mz + 0.004) or (a > 44 and z > mz - 0.012) or (kind == 'short' and a > 50):         # the far cheek is out of sight
                    continue
                top = mz + 0.010 + (c[2] - mz - 0.004) * (abs(a) / 80) ** 2.4
                if z > top + 0.004:
                    continue
                r = surf(a, z)
                if abs(a) > 54:                                           # the ear does not count
                    r = min(r, surf(math.copysign(50, a), z) * math.sin(math.radians(50)) * 1.03 / math.sin(math.radians(abs(a))))
                if r < 0.72 * ref * (1 - 0.0022 * abs(a)):
                    continue
                x = r * math.sin(math.radians(a))
                if abs(x) < 0.030 and mz - 0.013 < z < mz + 0.022:
                    continue
                q = 1 + rng.normal(0, 0.08)
                it.append((V3(x, c[1] - r * math.cos(math.radians(a)), z), (0.0132 * q, 0.0088 * thick, 0.0160 * q), a))
                if abs(a) <= 52 and (round(a) not in chin or z < chin[round(a)][2]):
                    chin[round(a)] = it[-1][0]
        if kind == "full":
            for a, p in chin.items():                                     # hangs over the edge of the chin
                w = 1 - abs(a) / 75
                for k in range(3 if w > 0.5 else 2):
                    it.append((p + V3(0, 0.004 - 0.001 * k, -0.011 * (k + 1)), (0.0130 - 0.0014 * k, 0.0115 - 0.001 * k, 0.0140), a))
        for s_ in (-1, 1):                                                  # moustache
            for k in range(5):
                x = 0.004 + 0.0072 * k
                a = math.degrees(math.atan2(x, 0.1))
                r = surf(s_ * a, mz + 0.012)
                it.append((V3(s_ * x, c[1] - r * math.cos(math.radians(a)) - 0.001, mz + 0.0165 - 0.0002 * k ** 3), (0.0085, 0.0062, 0.0070 - 0.0006 * k), s_ * a))
        self.blobs(it, "head", m, "beard", 12)

    def spin(self, prof, bone, mats, c, n=64, sx=1.0, sy=1.0, wav=None, name="spin", cap=False, sub=1, rest=True, solid=0.0):
        """lathe with waves: prof = [(radius, z)]; wav(angle, t) -> radius factor"""
        V, F = [], []
        for i, (r, z) in enumerate(prof):
            for j in range(n):
                a = 2 * math.pi * j / n
                k = r * (wav(a, i / (len(prof) - 1)) if wav else 1)
                V.append((c[0] + k * sx * math.sin(a), c[1] - k * sy * math.cos(a), c[2] + z))
        for i in range(len(prof) - 1):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        if cap:
            F.append(tuple(range((len(prof) - 1) * n, len(prof) * n)))
        V = np.array(V)
        o = self._mesh(name, V, F, bone=bone, mats=mats, sub=sub, attrs={"rest": V})
        if solid:
            s = o.modifiers.new("So", "SOLIDIFY")
            s.thickness = solid
        return o

    def blobs(self, items, bone, mat, name="blobs", seg=14):
        """items = [(centre, (rx, ry, rz), rot z in degrees)]"""
        V, F = [], []
        for c, r, rz in items:
            b = len(V)
            cz, sz = math.cos(math.radians(rz)), math.sin(math.radians(rz))
            for i in range(seg // 2 + 1):
                th = math.pi * i / (seg // 2)
                for j in range(seg):
                    ph = 2 * math.pi * j / seg
                    p = (r[0] * math.sin(th) * math.cos(ph), r[1] * math.sin(th) * math.sin(ph), r[2] * math.cos(th))
                    V.append((c[0] + cz * p[0] - sz * p[1], c[1] + sz * p[0] + cz * p[1], c[2] + p[2]))
            for i in range(seg // 2):
                for j in range(seg):
                    F.append((b + i * seg + j, b + i * seg + (j + 1) % seg, b + (i + 1) * seg + (j + 1) % seg, b + (i + 1) * seg + j))
        return self._mesh(name, np.array(V), F, bone=bone, mats=[mat], sub=1)

    # -------------------------------------------------------------- clothes
    def stockings(self, col=(0.90, 0.87, 0.80), top=0.52):
        F, c = self._tights()
        F = F[(c[:, 2] < top) & (c[:, 2] > 0.06) & (np.abs(c[:, 0]) < 0.33)]
        self._garment("stock", F, 0.0035, cloth_mat(self.name + "_st", col, folds=0.12), it=3)

    def breeches(self, col):
        """replaces the long trousers"""
        for o in [o for o in self.parts if o.name.startswith(self.name + "_pants")]:
            me = o.data
            me.materials[0] = cloth_mat(self.name + "_br", col, folds=0.5)
            g = o.vertex_groups.new(name="KEEP")
            r = np.empty(len(me.vertices) * 3, np.float32)
            me.attributes["rest"].data.foreach_get("vector", r)
            z = r.reshape(-1, 3)[:, 2]
            g.add([int(i) for i in np.nonzero(z > 0.455)[0]], 1.0, "REPLACE")
            m = o.modifiers.new("Keep", "MASK")
            m.vertex_group = "KEEP"
            o.modifiers.move(o.modifiers.find("Keep"), 0)

    def buckles(self):
        g = flat_mat(self.name + "_bk", (0.86, 0.78, 0.55), 0.3, 0.5, metal=0.9)
        for s in "LR":
            f = self.d["bones"][f"foot.{s}"]["head"]
            c = V3(f[0], f[1] - 0.085, 0.092)
            self.blobs([(c, (0.026, 0.010, 0.016), 0)], f"foot.{s}", g, "buckle" + s)

    def skirt(self, col, apron=None, z0=1.045, w0=0.150, w1=0.40, folds=17):
        m = cloth_mat(self.name + "_sk", col, folds=0.35)
        c = V3(0, 0.005, 0)
        prof = [(w0 + (w1 - w0) * (0.42 * t ** 0.55 + 0.58 * t), z0 - (z0 - 0.035) * t) for t in np.linspace(0, 1, 18)]
        sd = self.seed

        def wav(a, t):
            return 1 + (0.055 * math.sin(a * folds + 1.7 * math.sin(3 * a + sd)) + 0.03 * math.sin(a * 7 + sd)) * t ** 0.7
        self.spin(prof, "root", [m], c, 160, 1.0, 0.92, wav, "skirt", sub=0)
        self.spin([(w0 + 0.004, 0.028), (w0 + 0.010, 0.012), (w0 + 0.010, -0.012), (w0 + 0.004, -0.028)], "root", [m], V3(0, 0.005, z0), 64, 1, 0.92, name="band")
        if apron:
            ma = cloth_mat(self.name + "_ap", apron, folds=0.3)
            V, F = [], []
            nu, nt = 26, 16
            for i in range(nt + 1):
                t = i / nt * 0.86
                r = w0 + (w1 - w0) * (0.42 * t ** 0.55 + 0.58 * t)
                sp = math.radians(38 + 12 * (1 - t))
                for j in range(nu + 1):
                    a = -sp + 2 * sp * j / nu
                    k = r * wav(a, t) + 0.010 + 0.012 * t
                    V.append((k * math.sin(a), 0.005 - 0.92 * k * math.cos(a), z0 - (z0 - 0.035) * t))
            for i in range(nt):
                for j in range(nu):
                    q = i * (nu + 1) + j
                    F.append((q, q + 1, q + nu + 2, q + nu + 1))
            V = np.array(V)
            self._mesh("apron", V, F, bone="root", mats=[ma], sub=1, attrs={"rest": V})

    def cape(self, col, z0=1.485, z1=1.235, w=0.268, open_=17, name="shawl", bone="spine01"):
        """shawl round the shoulders, crossed at the front"""
        m = cloth_mat(self.name + "_" + name, col, folds=0.5)
        V, F = [], []
        n, k = 72, 12
        for i in range(k + 1):
            t = i / k
            for j in range(n + 1):
                a = math.radians(open_ * (0.15 + 0.85 * t)) + (2 * math.pi - 2 * math.radians(open_ * (0.15 + 0.85 * t))) * j / n
                r = 0.072 + (w - 0.072) * t ** 0.62
                r *= 1 + 0.035 * math.sin(a * 9 + 4 * t) * t
                fr = (1 + math.cos(a)) / 2
                back = 1 - fr
                z = z0 - (z0 - z1) * (0.10 * t + 0.90 * t ** 1.9) * (1 + 0.25 * back) + 0.05 * back * (1 - t)
                V.append((r * math.sin(a), 0.004 - r * math.cos(a) * (0.62 + 0.10 * (1 - t)), z))
        for i in range(k):
            for j in range(n):
                q = i * (n + 1) + j
                F.append((q, q + 1, q + n + 2, q + n + 1))
        V = np.array(V)
        o = self._mesh(name, V, F, bone=bone, mats=[m], sub=1, attrs={"rest": V})
        s = o.modifiers.new("So", "SOLIDIFY")
        s.thickness = 0.010

    # -------------------------------------------------------------- heads
    def hc(self):
        h0, h1, eL, eR = self._head()
        return V3(0, h0[1] + 0.006, eL[2]), eL

    def brow(self, z):
        """y of the forehead at height z over the eyes (it differs from face to face)"""
        c, eL = self.hc()
        V = self.V
        k = (np.abs(V[:, 0]) < 0.025) & (np.abs(V[:, 2] - c[2] - z) < 0.010)
        return float(V[k][:, 1].min()) - c[1] if k.any() else -0.12

    def mobcap(self, col=(0.95, 0.93, 0.87), ribbon=(0.25, 0.36, 0.55)):
        c, eL = self.hc()
        c = c + V3(0, min(0, self.brow(0.075) + 0.092), 0.012)        # the brim lies on the hairline
        m = cloth_mat(self.name + "_cap", col, folds=0.5)
        tilt = lambda V: V
        prof = [(0.118, 0.012), (0.126, 0.022), (0.112, 0.040), (0.103, 0.048), (0.114, 0.066), (0.128, 0.095), (0.122, 0.130), (0.095, 0.158), (0.05, 0.172), (0.004, 0.176)]
        o = self.spin(prof, "head", [m], c + V3(0, 0.020, 0.020), 96, 1.0, 1.10, lambda a, t: 1 + (0.055 * math.sin(a * 24) if t < 0.2 else 0.02 * math.sin(a * 15) * (t < 0.7)), "mob")
        me = o.data
        for v in me.vertices:                                       # sits lower at the back
            v.co.z -= max(0, v.co.y - c[1]) * 0.55
        if ribbon:
            r = self.spin([(0.1070, 0.034), (0.1140, 0.037), (0.1140, 0.051), (0.1070, 0.054)], "head", [flat_mat(self.name + "_rb", ribbon, 0.7)], c + V3(0, 0.020, 0.020), 64, 1.0, 1.10, name="ribbon")
            for v in r.data.vertices:
                v.co.z -= max(0, v.co.y - c[1]) * 0.55

    def locks(self, col):
        """long hair: parted over the forehead, waves behind the ears down to the shoulders"""
        c, eL = self.hc()
        m = noise_mat(self.name + "_lk", tuple(x * 0.65 for x in col), tuple(min(1, x * 1.45) for x in col), 34, 0.45, 0.4, bump=0.8, bscale=90, dist=0.004)
        it = []
        fy = min(-0.122, self.brow(0.062))
        for s in (-1, 1):
            for k in range(9):                                        # over the forehead to the temple
                a = math.radians(4 + 9.5 * k)
                it.append((c + V3(s * 0.099 * math.sin(a), (fy + 0.004) * math.cos(a), 0.050 - 0.0010 * k * k), (0.021, 0.016, 0.018), s * math.degrees(a)))
            for k in range(11):                                       # down to the shoulder
                it.append((c + V3(s * (0.090 + 0.008 * math.sin(k * 1.1)), -0.012 + 0.008 * math.sin(k * 0.8 + s), 0.040 - 0.022 * k), (0.020, 0.030, 0.021), 0))
                it.append((c + V3(s * (0.066 + 0.006 * math.sin(k * 0.9)), 0.052, 0.030 - 0.023 * k), (0.032, 0.036, 0.024), 0))
        self.blobs(it, "head", m, "locks", 12)

    def tricorn(self, col=(0.07, 0.065, 0.07), trim=(0.80, 0.63, 0.28), feather=None):
        c, eL = self.hc()
        m = cloth_mat(self.name + "_tri", col, folds=0.2)
        c = c + V3(0, 0.004, 0.058)
        n, k = 96, 10
        V, F = [], []
        for i in range(k + 1):
            t = i / k
            for j in range(n):
                a = 2 * math.pi * j / n                              # 0 = front
                q = (1 + math.cos(3 * a)) / 2                         # 1 at the three corners
                q = q ** 0.8
                r = 0.094 + (0.060 + 0.080 * q) * math.sin(t * math.pi / 2 * (0.72 + 0.28 * q))
                r = r - (1 - q) * 0.035 * t ** 2
                z = (0.115 * (1 - q) + 0.030 * q) * t ** 1.5
                V.append((c[0] + r * math.sin(a), c[1] - r * 1.10 * math.cos(a), c[2] + z))
        for i in range(k):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        V = np.array(V)
        o = self._mesh("brim", V, F, bone="head", mats=[m], sub=1, attrs={"rest": V})
        s = o.modifiers.new("So", "SOLIDIFY")
        s.thickness = 0.005
        self.spin([(0.097, -0.004), (0.098, 0.03), (0.092, 0.066), (0.070, 0.088), (0.03, 0.096), (0.003, 0.097)], "head", [m], c, 48, 1, 1.10, name="crown")
        if trim:
            E = V[k * n:]
            self.rope(E, 0.0048, "head", flat_mat(self.name + "_gold", trim, 0.4, 0.4, metal=0.5), True, "trim")
        if feather:
            fm = cloth_mat(self.name + "_fe", feather, folds=0.6)
            it = []
            for i in range(16):
                t = i / 15
                it.append((c + V3(0.105 + 0.02 * t, 0.02 + 0.13 * t, 0.075 + 0.075 * math.sin(math.pi * t * 0.75)), (0.012, 0.024 * (1 - 0.4 * t), 0.020 + 0.016 * math.sin(math.pi * t)), 20))
            self.blobs(it, "head", fm, "feather")

    def beak(self):
        """plague doctor: leather mask with a long beak and round glasses"""
        c, eL = self.hc()
        m = noise_mat(self.name + "_lea", (0.40, 0.27, 0.16), (0.62, 0.45, 0.28), 26, 0.55, 0.4, bump=0.4, bscale=60, dist=0.003)
        self.spin([(0.106, -0.15), (0.112, -0.08), (0.108, 0.0), (0.104, 0.06), (0.10, 0.10)], "head", [m], c + V3(0, 0.0, 0.0), 48, 0.92, 1.16, name="mask")
        V, F, n, k = [], [], 24, 14
        for i in range(k + 1):
            t = i / k
            r = 0.058 * (1 - t) ** 0.62 + 0.006
            cc = c + V3(0, -0.105 - 0.27 * t, -0.040 - 0.115 * t ** 1.7)
            for j in range(n):
                a = 2 * math.pi * j / n
                V.append((cc[0] + r * 0.86 * math.cos(a), cc[1], cc[2] + r * math.sin(a)))
        for i in range(k):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        self._mesh("beak", np.array(V), F, bone="head", mats=[m], sub=1, attrs={"rest": np.array(V)})
        for s_ in (-1, 1):
            q = c + V3(s_ * 0.050, -0.112, 0.014)
            self.blobs([(q, (0.034, 0.016, 0.034), 0)], "head", flat_mat(self.name + "_br", (0.70, 0.52, 0.26), 0.35, 0.5, metal=0.8), "ring%d" % s_)
            self.blobs([(q + V3(s_ * 0.002, -0.008, 0), (0.026, 0.013, 0.026), 0)], "head", flat_mat(self.name + "_gl", (0.10, 0.06, 0.05), 0.08, 0.7), "lens%d" % s_)

    def fur(self, name, col, z0, z1, w0, w1, bone, seed=0, sy=0.80):
        """ragged piece of fur"""
        m = noise_mat(self.name + "_fur", tuple(x * 0.6 for x in col), tuple(min(1, x * 1.35) for x in col), 30, 0.95, 0.1, bump=1.0, bscale=110, dist=0.010)
        prof = [(w0 + (w1 - w0) * t ** 0.8, z0 - (z0 - z1) * t) for t in np.linspace(0, 1, 14)]
        o = self.spin(prof, bone, [m], V3(0, 0.005, 0), 110, 1.0, sy, lambda a, t: 1 + 0.03 * math.sin(a * 23 + seed) + 0.03 * math.sin(a * 9 + 2 * seed), name, sub=0)
        rr = np.random.default_rng(seed)
        jag = rr.uniform(-0.05, 0.05, 110)
        for v in o.data.vertices[-110:]:
            v.co.z += jag[v.index % 110]
        o.modifiers.new("So", "SOLIDIFY").thickness = 0.016

    def roundhat(self, col=(0.06, 0.055, 0.06), h=0.13):
        c, eL = self.hc()
        m = cloth_mat(self.name + "_rh", col, folds=0.1)
        self.spin([(0.205, 0.0), (0.208, 0.004), (0.10, 0.006), (0.097, 0.03), (0.093, h - 0.01), (0.085, h), (0.004, h + 0.002)], "head", [m], c + V3(0, 0.004, 0.060), 72, 1, 1.06, lambda a, t: 1 + 0.02 * math.cos(2 * a) * (t < 0.2), "hat")

    def rope(self, P, r, bone, mat, closed=False, name="rope", ms=6):
        n = len(P)
        V, F = [], []
        for i in range(n):
            a, b = P[i - 1 if (closed or i) else 0], P[(i + 1) % n if (closed or i < n - 1) else i]
            t = b - a
            t = t / (np.linalg.norm(t) + 1e-9)
            u = np.cross(t, V3(0.1, 0.2, 1))
            u /= np.linalg.norm(u) + 1e-9
            w = np.cross(t, u)
            for q in range(ms):
                an = 2 * math.pi * q / ms
                V.append(P[i] + r * (math.cos(an) * u + math.sin(an) * w))
        for i in range(n if closed else n - 1):
            for q in range(ms):
                F.append((i * ms + q, i * ms + (q + 1) % ms, ((i + 1) % n) * ms + (q + 1) % ms, ((i + 1) % n) * ms + q))
        self._mesh(name, np.array(V), F, bone=bone, mats=[mat], sub=0)

    def wig(self, kind="tied", col=(0.86, 0.84, 0.79)):
        """white curls: tied = two rolls over each ear and a tail; judge = long full wig down to the chest"""
        c, eL = self.hc()
        m = noise_mat(self.name + "_wig", tuple(x * 0.80 for x in col), col, 70, 0.8, 0.2, bump=0.7, bscale=160, dist=0.004)
        it = []
        for s in (-1, 1):
            if kind == "tied":
                for k, (z, y, r) in enumerate(((-0.004, 0.012, 0.021), (0.030, 0.016, 0.021), (-0.036, 0.024, 0.019))):
                    it.append((c + V3(s * 0.090, y, z), (r, 0.040, r), 0))
            else:
                rng = np.random.default_rng(4)
                for col_ in range(4):
                    y = -0.050 + 0.045 * col_
                    for k in range(11):
                        z = 0.085 - 0.030 * k
                        out = 0.080 + 0.028 * math.sin(math.pi * min(1, (k + 1.5) / 8)) + (0.012 if k > 6 else 0)
                        it.append((c + V3(s * (out - 0.012 * abs(col_ - 1.2)), y + 0.006 * rng.normal(), z), (0.026, 0.026, 0.0205), 0))
        if kind == "judge":
            for k in range(9):
                for j in range(5):
                    it.append((c + V3((j - 2) * 0.042, 0.100, 0.07 - 0.034 * k), (0.030, 0.028, 0.023), 0))
        else:
            it += [(c + V3(0, 0.115, -0.045 - 0.032 * k), (0.022 - 0.0015 * k, 0.020, 0.024), 0) for k in range(5)]
        self.blobs(it, "head", m, "curls", 12)
        if kind == "judge":
            self.spin([(0.112, 0.055), (0.118, 0.080), (0.112, 0.115), (0.085, 0.138), (0.045, 0.148), (0.004, 0.150)], "head", [m], c + V3(0, 0.012, -0.010), 48, 1, 1.08, lambda a, t: 1 + 0.03 * math.sin(a * 13) * (1 - t), "wigtop")

    def bands(self):
        m = cloth_mat(self.name + "_bands", (0.95, 0.94, 0.90), folds=0.1)
        nk = self.d["bones"]["neck01"]["head"]
        for s in (-1, 1):
            V = np.array([(s * 0.004, -0.125, 1.468), (s * 0.034, -0.118, 1.468), (s * 0.052, -0.158, 1.335), (s * 0.012, -0.162, 1.335)])
            self._mesh("band%d" % s, V, [(0, 1, 2, 3)], bone="spine01", mats=[m], sub=0, attrs={"rest": V}).modifiers.new("So", "SOLIDIFY").thickness = 0.006


SKINS = dict(light=(0.86, 0.66, 0.55), pale=(0.90, 0.74, 0.65), ruddy=(0.84, 0.58, 0.47), tan=(0.74, 0.54, 0.41))


def gent(name, coat, vest, br, wig=True, hat="tricorn", trim=(196, 158, 84), feather=None, plain=False, skin="light", hair=(0.86, 0.84, 0.80), belly=0.0, beard=None, seed=1, morph=1.0, hs=None, glasses=False, wigcol=(0.86, 0.84, 0.79), look=None, stock=(0.90, 0.87, 0.80)):
    t = frock(name, coat, vest, trim, plain=plain)
    p = Doll(name, "m", morph, look, hat="tri" if hat else None, outfit="suit", skin=SKINS[skin], hair=hair, hair_style=hs or ("receding" if wig else "short"), beard=beard, belly=belly, seed=seed, top=("jacket", t), hem=0.655,
             pants=br, shoes=((0.05, 0.04, 0.035), (0.04, 0.03, 0.025)), glasses=glasses, fingers=0.45, sub=1)
    for o in [o for o in p.parts if o.name.endswith("_collar")]:
        o.data.materials[0] = flat_mat(name + "_cr", (0.93, 0.90, 0.84), 0.8)
    p.stockings(stock)
    p.breeches(br)
    p.buckles()
    if wig:
        p.wig("tied", wigcol)
    if hat == "tricorn":
        p.tricorn(feather=feather, trim=None if plain else tuple(x / 255 for x in trim))
    elif hat == "round":
        p.roundhat()
    elif hat == "straw":
        p.roundhat((0.86, 0.70, 0.40), 0.10)
    elif hat == "low":
        p.roundhat((0.30, 0.22, 0.15), 0.075)
    elif hat == "captain":
        p.tricorn((0.08, 0.10, 0.18), (0.86, 0.70, 0.32))
    return p


def dame(name, top, skirt, apron=(0.90, 0.87, 0.79), shawl=(0.90, 0.88, 0.82), hair=(0.30, 0.13, 0.06), skin="pale", cap=True, seed=1, belly=0.0, ribbon=(0.25, 0.36, 0.55), look=None, locks=True):
    p = Doll(name, "f", -0.45, look or dict(nose=-0.5, nosew=-0.6, jaw=-0.7, lips=0.9, chin=-0.2, cheeks=0.25), hat="mob" if cap else None, outfit="guard", skin=SKINS[skin], hair=hair, hair_style="fluffy", seed=seed, top=("long", top), belly=belly, chest=0.55, fingers=0.4, shoes=((0.10, 0.07, 0.05), (0.06, 0.05, 0.04)), sub=1)
    p.skirt(skirt, apron)
    if shawl:
        p.cape(shawl)
    if locks:
        p.locks(hair)
    if cap:
        p.mobcap(ribbon=ribbon)
    return p


def judge(name):
    t = frock(name, (146, 26, 30), (132, 20, 26), plain=True, shirt=(236, 232, 222))
    p = Doll(name, "m", 1.0, dict(nose=1.4, nosew=0.8, cheeks=1.1, jaw=0.6, chin=0.8, brow=1.0), outfit="suit", skin=SKINS["ruddy"], hair=(0.86, 0.84, 0.80), hair_style="receding", belly=0.75, seed=3, top=("jacket", t), hem=0.80, pants=(0.1, 0.1, 0.1), fingers=0.4, sub=1)
    p.skirt((0.60, 0.10, 0.12), None, 1.03, 0.185, 0.37, 15)
    p.cape((0.93, 0.91, 0.86), 1.485, 1.20, 0.275, 10, "ermine")
    p.wig("judge")
    p.bands()
    return p


def doctor(name):
    p = Doll(name, "m", 1.0, None, hat="tri", outfit="suit", skin=SKINS["pale"], hair="black", hair_style="receding", seed=11, top=("jacket", frock(name, (30, 28, 30), (30, 28, 30), plain=True)), hem=0.80, pants=(0.05, 0.05, 0.05), fingers=0.4, sub=1)
    p.skirt((0.075, 0.07, 0.08), None, 1.03, 0.165, 0.33, 13)
    p.cape((0.085, 0.08, 0.09), 1.49, 1.10, 0.285, 4, "mantle")
    p.beak()
    p.roundhat((0.05, 0.045, 0.05), 0.12)
    return p


def cave(name, sex="m", col=(0.46, 0.30, 0.16), seed=12):
    m = sex == "m"
    p = Doll(name, sex, 1.0 if m else -0.45, dict(brow=1.4, nosew=1.3, jaw=1.0, nose=0.6) if m else dict(nosew=0.4, cheeks=0.5, lips=0.8), outfit="suit" if m else "guard", skin=SKINS["tan"], hair=(0.16, 0.09, 0.05), hair_style="fluffy", beard="full" if m else None, seed=seed,
             top=("long", (0.62, 0.46, 0.35)), pants=(0.62, 0.46, 0.35), shoes=((0.30, 0.20, 0.12), (0.22, 0.15, 0.09)), fingers=0.45, sub=1, **({} if m else dict(chest=0.5)))
    p.fur("furT", col, 1.47 if m else 1.42, 1.02 if m else 0.96, 0.150 if m else 0.185, 0.225, "spine03", seed, 0.80 if m else 0.92)
    p.fur("furS", tuple(x * 0.85 for x in col), 1.08, 0.50 if m else 0.36, 0.192 if m else 0.168, 0.285, "root", seed + 3)
    p.cape(tuple(min(1, x * 1.25) for x in col), 1.50, 1.20, 0.27, 10, "furC")
    for o in p.parts:
        if o.name.endswith("furC"):
            o.data.materials[0] = bpy.data.materials[name + "_fur"]
    if not m:
        p.locks((0.18, 0.10, 0.06))
    return p


def hoodie(name):
    """our own hero, painted"""
    sys.path.insert(0, HERE)
    import pr4
    p = pr4.hero()
    p.sex, p.name0 = "m", p.name
    return p


CAST = dict(
    wife=lambda: dame("wife", (0.42, 0.24, 0.42), (0.50, 0.30, 0.48), hair=(0.38, 0.24, 0.12), seed=21, ribbon=(0.55, 0.20, 0.30), look=dict(nose=0.2, cheeks=0.5, lips=0.5, chin=0.4, jaw=0.2)),
    captain=lambda: gent("captain", (26, 34, 62), (150, 36, 32), (0.82, 0.78, 0.68), wig=False, hat="captain", trim=(214, 176, 84), skin="tan", beard="full", hair=(0.55, 0.52, 0.48), belly=0.35, seed=22, look=dict(nose=0.8, brow=1.0)),
    miner1=lambda: gent("miner1", (74, 60, 50), (96, 82, 66), (0.22, 0.19, 0.17), wig=False, hat="low", plain=True, skin="tan", beard="moustache", hair=(0.12, 0.08, 0.05), belly=0.2, seed=23, stock=(0.30, 0.27, 0.25), look=dict(jaw=1.0, nose=0.9, brow=1.2)),
    miner2=lambda: gent("miner2", (92, 74, 48), (70, 62, 58), (0.24, 0.21, 0.19), wig=False, hat="low", plain=True, skin="tan", beard="full", hair=(0.34, 0.18, 0.08), belly=0.5, seed=24, stock=(0.38, 0.33, 0.28), look=dict(cheeks=0.8, nosew=1.4, nose=0.5)),
    merchant=lambda: gent("merchant", (222, 208, 172), (170, 70, 48), (0.80, 0.72, 0.56), wig=False, hat="straw", plain=True, skin="tan", beard="moustache", hair=(0.10, 0.07, 0.05), belly=0.7, seed=25, look=dict(nose=0.8, cheeks=1.0, chin=0.4)),
    doctor=lambda: doctor("doctor"),
    peasant=lambda: gent("peasant", (128, 92, 52), (150, 116, 70), (0.34, 0.27, 0.19), wig=False, hat="low", plain=True, skin="light", hair=(0.42, 0.26, 0.12), beard="short", seed=26, stock=(0.62, 0.54, 0.42), look=dict(nose=1.0, chin=0.3, cheeks=0.2)),
    girl=lambda: dame("girl", (0.72, 0.42, 0.18), (0.26, 0.40, 0.30), hair=(0.56, 0.32, 0.12), seed=27, ribbon=(0.70, 0.22, 0.16)),
    caveman=lambda: cave("caveman"),
    cavewoman=lambda: cave("cavewoman", "f", (0.55, 0.40, 0.24), 14),
    hero=lambda: hoodie("hero"),
    maggie=lambda: dame("maggie", (0.24, 0.36, 0.40), (0.52, 0.22, 0.17), hair=(0.42, 0.17, 0.07)),
    judge=lambda: judge("judge"),
    mourner1=lambda: gent("mourner1", (44, 42, 46), (58, 54, 56), (0.13, 0.12, 0.13), plain=True, hat="tricorn", skin="ruddy", belly=0.6, seed=4, look=dict(cheeks=1.2, jaw=0.7, nose=0.5, nosew=1.0)),
    mourner2=lambda: dame("mourner2", (0.10, 0.10, 0.12), (0.13, 0.12, 0.14), apron=None, shawl=(0.16, 0.15, 0.18), hair=(0.55, 0.52, 0.48), seed=5, belly=0.4, ribbon=(0.08, 0.08, 0.09), look=dict(nose=0.9, cheeks=0.8, lips=0.4, chin=0.7), locks=True),
    minister=lambda: gent("minister", (30, 29, 32), (34, 32, 36), (0.09, 0.09, 0.10), wig=False, hat="round", plain=True, skin="pale", hair="grey", seed=6, look=dict(nose=1.6, chin=1.2, cheeks=-0.8, jaw=-0.5, long=1.0)),
    guard=lambda: gent("guard", (150, 40, 34), (214, 200, 168), (0.80, 0.75, 0.62), trim=(222, 206, 166), skin="ruddy", beard="moustache", hair=(0.20, 0.12, 0.07), wig=False, seed=7, look=dict(jaw=0.9, chin=1.0, nose=0.7, brow=1.0)),
    dexter=lambda: gent("dexter", (34, 66, 128), (222, 190, 120), (0.80, 0.70, 0.50), trim=(226, 182, 82), feather=(0.93, 0.91, 0.86), skin="ruddy", belly=0.75, seed=2, look=dict(nose=1.2, nosew=1.2, cheeks=1.0, chin=0.6)),
    neighbor1=lambda: gent("neighbor1", (92, 58, 38), (182, 150, 106), (0.30, 0.22, 0.16), trim=(170, 140, 90), skin="light", seed=8, glasses="round", look=dict(nose=1.5, cheeks=-0.7, chin=0.9, long=0.7)),
    neighbor2=lambda: gent("neighbor2", (62, 84, 58), (196, 180, 146), (0.36, 0.32, 0.24), trim=(180, 160, 110), skin="tan", belly=0.4, seed=9, wig=False, hair="brown", beard="full", look=dict(cheeks=0.9, nosew=1.4, nose=0.3, brow=1.0)),
)


# ------------------------------------------------------------------ rendering
def stage(px=1500, zoom=1.0, yaw=24, cz=0.98, hh=2.36):
    sc = bpy.context.scene
    sc.render.film_transparent = True
    world(amb=0.95, ambcol=(0.84, 0.90, 1.0))
    s = light("SUN", (0, 0, 20), 3.6, 3.0, (1.0, 0.88, 0.70))
    s.rotation_euler = (math.radians(50), 0, math.radians(-52))
    c = bpy.data.cameras.new("C")
    o = bpy.data.objects.new("C", c)
    bpy.context.collection.objects.link(o)
    sc.camera = o
    c.type = "ORTHO"
    c.ortho_scale = hh
    o.location = (0, -10, cz)
    o.rotation_euler = (math.radians(90), 0, 0)
    sc.render.resolution_x, sc.render.resolution_y = int(px * 0.86), px
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    return sc


def pose(p, yaw):
    """arms hang, the whole figure turned a little to the side"""
    B = p.d["bones"]
    for s, sg in (("L", 1), ("R", -1)):
        a = B[f"upperarm01.{s}"]["head"]
        b = B[f"lowerarm01.{s}"]["head"]
        d = b - a
        cur = math.degrees(math.atan2(sg * d[0], -d[2]))
        want = 13 if p.sex == "m" else 11
        pb = p.ob.pose.bones[f"upperarm01.{s}"]
        p._axis_rot(pb, np.array([0.0, sg * 1.0, 0]), cur - want)
        d2 = B[f"wrist.{s}"]["head"] - b
        cur2 = math.degrees(math.atan2(sg * d2[0], -d2[2]))
        p._axis_rot(p.ob.pose.bones[f"lowerarm01.{s}"], np.array([0.0, sg * 1.0, 0]), (cur2 - cur) * 0.9)
    p.ob.rotation_mode = "XYZ"
    p.ob.rotation_euler = (0, 0, math.radians(yaw))
    bpy.context.view_layer.update()


def descend(p, root):
    out, st = set(), [root]
    ch = {}
    for n, b in p.d["bones"].items():
        ch.setdefault(b["parent"], []).append(n)
    while st:
        x = st.pop()
        out.add(x)
        st += ch.get(x, [])
    return out


def split(p):
    """vertex groups PART_* on every mesh"""
    S = {"head": descend(p, "neck02")}
    for s in "LR":
        fore = descend(p, f"lowerarm01.{s}")
        S["fore" + s] = fore
        S["arm" + s] = descend(p, f"upperarm01.{s}") - fore
        S["leg" + s] = descend(p, f"upperleg01.{s}")
    for o in p.parts:
        n = len(o.data.vertices)
        nm = {g.index: g.name for g in o.vertex_groups}
        W = {k: np.zeros(n) for k in S}
        tot = np.zeros(n)
        bones = set(p.d["bones"])
        for v in o.data.vertices:
            for g in v.groups:
                if nm[g.group] in bones:
                    tot[v.index] += g.weight
                for k, bs in S.items():
                    if nm[g.group] in bs:
                        W[k][v.index] += g.weight
        for w in W.values():
            w /= np.maximum(tot, 1e-6)
        if o.name.endswith("_top") or p.sex == "f" or p.name == "judge":   # coat tails and skirts stay on the body
            W["legL"][:] = W["legR"][:] = 0
        W["torso"] = 1 - sum(W.values())
        for k, w in W.items():
            lo = 0.30 if k in ("torso", "armL", "armR", "foreL", "foreR") else 0.45
            g = o.vertex_groups.new(name="PART_" + k)
            i = np.nonzero(w > lo)[0]
            if len(i):
                g.add([int(x) for x in i], 1.0, "REPLACE")
        m = o.modifiers.new("Part", "MASK")
        m.vertex_group = "PART_torso"
        o.modifiers.move(o.modifiers.find("Part"), 0)


def main():
    name = sys.argv[1]
    look = "--look" in sys.argv
    px = 700 if look else 1500
    reset(1, spp=int(os.environ.get("SPP", 10 if look else 24)))
    p = CAST[name]()
    p.lids(-6)
    yaw = 24
    pose(p, yaw)
    sc = stage(px)
    bpy.context.scene.frame_set(1)
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    if look:
        sc.render.filepath = os.path.join(sys.argv[sys.argv.index("--look") + 1], f"{name}.png")
        bpy.ops.render.render(write_still=True)
        return
    from paint import bleed, painting, ragged, rd, wr
    split(p)
    cam, k = sc.camera, px / 2.36

    def proj(b, end="head"):
        q = p.ob.matrix_world @ getattr(p.ob.pose.bones[b], end)
        return [px * 0.86 / 2 + q.x * k, px / 2 - (q.z - cam.location.z) * k, q.y]
    rig = {"size": [int(px * 0.86), px], "ground": px / 2 + cam.location.z * k, "px_per_m": k}
    for s in "LR":
        rig["arm" + s], rig["fore" + s], rig["hand" + s] = proj(f"upperarm01.{s}"), proj(f"lowerarm01.{s}"), proj(f"wrist.{s}", "tail")
        rig["leg" + s] = proj(f"upperleg01.{s}")
    rig["head"], rig["eyes"] = proj("neck02"), [(a + b) / 2 for a, b in zip(proj("eye.L"), proj("eye.R"))]
    json.dump(rig, open(os.path.join(d, "rig.json"), "w"), indent=1)
    parts = ["torso", "armL", "foreL", "armR", "foreR", "head"] + (["legL", "legR"] if p.sex == "m" and name != "judge" else [])
    rig["parts"] = {}
    sx, sy = rig["size"]
    for q in parts:
        P = []
        for o in p.parts:
            o.modifiers["Part"].vertex_group = "PART_" + q
            g = o.vertex_groups["PART_" + q].index
            o.hide_render = not any(x.group == g for v in o.data.vertices for x in v.groups)
        bpy.context.view_layer.update()
        dg = bpy.context.evaluated_depsgraph_get()
        for o in p.parts:
            if not o.hide_render:
                e = o.evaluated_get(dg)
                me = e.to_mesh()
                v = np.empty(len(me.vertices) * 3, np.float32)
                me.vertices.foreach_get("co", v)
                M = np.array(o.matrix_world)
                P.append(v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3])
                e.to_mesh_clear()
        P = np.concatenate(P)
        X, Y = sx / 2 + P[:, 0] * k, sy / 2 - (P[:, 2] - cam.location.z) * k
        z = 2 if q == "head" else 1
        x0, x1, y0, y1 = max(0, int(X.min()) - 14), min(sx, int(X.max()) + 14), max(0, int(Y.min()) - 14), min(sy, int(Y.max()) + 14)
        r = sc.render
        r.resolution_percentage = 100 * z
        r.use_border = r.use_crop_to_border = True
        r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / sx, x1 / sx, 1 - y1 / sy, 1 - y0 / sy
        f = os.path.join(d, q + ".png")
        r.filepath = f
        bpy.ops.render.render(write_still=True)
        rgb, a = rd(f)
        wr(f, painting(bleed(rgb, a, 4), r=3 if z == 1 else 4, bristle=0.030, detail=0.75, L=5, seed=3, warm=0.03), ragged(a, 0.7))
        rig["parts"][q] = [x0, y0, z]
    json.dump(rig, open(os.path.join(d, "rig.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
