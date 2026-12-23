"""3D people and things of video 4 (on top of v3/kit3.py, pr.py, pr2.py, lad.py)."""
import os as _os
import sys as _sys

_R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path[:0] = [p for p in (_os.path.join(_R, "v4"), _os.path.join(_R, "v3")) if p not in _sys.path]
from lad import *  # noqa: E402,F401,F403
from lad import _mat  # noqa: E402,F401
from pr import *  # noqa: E402,F401,F403
from cast import Doll, V3, face  # noqa: E402,F401
import human  # noqa: E402
from human import cloth_mat  # noqa: E402,F401

SNOWM = lambda: _mat("Snow", lambda: noise_mat("Snow", (0.80, 0.86, 0.94), (0.95, 0.97, 1.0), 0.6, 0.85, 0.25, 0.35, 5, dist=0.15))  # noqa: E731


def lerp(a, b, k):
    return tuple(x + (y - x) * k for x, y in zip(a, b))


def S2(f, a, b):
    return ease((f - a) / max(1e-6, b - a), "s")


def fr(word, k=0, end=False):
    """frame of the k-th spoken word that starts with `word` in the shot being rendered"""
    import kit3
    n = 0
    for w, a, b in kit3.SHOT.get("words", []):
        if re.sub(r"[^a-z0-9ć]", "", w.lower()).startswith(word):
            if n == k:
                return max(1, int(round((b if end else a) * 24)) + 1)
            n += 1
    return int(S["N"] * 0.5) if "N" in S else 40


import re  # noqa: E402


# ------------------------------------------------------------------ people
def hero(name="Hero", **kw):
    """our own main character: yellow hoodie, round glasses"""
    kw = dict(dict(glasses="round", hair_style="fluffy", hair=(0.20, 0.115, 0.07), fingers=0.3), **kw)
    return Person(name, "hero", **kw)


def skullr(p):
    """radius of the head seen from its centre: r(direction)"""
    from mathutils.bvhtree import BVHTree
    c, eL = p.hc()
    F = np.array(p.d["groups"]["body"])
    cc = p.V[F].mean(1)
    F = [tuple(int(i) for i in f) for f in F[(cc[:, 2] > c[2] - 0.20) & (np.abs(cc[:, 0]) < 0.12)]]
    bv = BVHTree.FromPolygons([Vector(v) for v in p.V], F)

    def r(d, o=(0, 0, 0)):
        d = Vector(d).normalized()
        o = Vector(c) + Vector(o)
        h = bv.ray_cast(o + d * 0.35, -d, 0.35)
        return 0.35 - h[3] if h[0] is not None else 0.085
    return c, eL, r


def bob(p, col, long=0.115, flick=0.012, open_=58, bun=False, part=0.35):
    """bobbed hair that follows the skull, side parting; or combed back with a bun"""
    c, eL, R0 = skullr(p)
    m = _mat(p.name + "_bob", lambda: noise_mat(p.name + "_bob", tuple(x * 0.88 for x in col), tuple(min(1, x * 1.10) for x in col), 90, 0.42, 0.5, bump=0.35, bscale=120, dist=0.003, coat=0.10))
    V, F, ok = [], [], []
    n, k, kt = 96, 40, 26
    ez = eL[2] - c[2]
    A = [2 * math.pi * j / n for j in range(n)]
    side = np.array([max(R0((math.sin(a), -math.cos(a), t)) * math.cos(math.atan(t)) for t in (-0.25, 0.0, 0.25, 0.5)) for a in A])
    side = np.convolve(np.r_[side[-8:], side, side[:8]], np.ones(9) / 9, "same")[8:-8]      # the hair hangs from the widest part of the head

    def line(a):                                                            # height of the hair line at this angle (side parting)
        q = math.degrees(math.atan2(math.sin(a), math.cos(a)))
        w = abs(q)
        e = open_ + 6 * (1 if q > 0 else -1) * (1 if part > 0 else -1)
        z = ez + 0.066 - 0.020 * abs(q - math.degrees(part)) / 60
        return z - 0.30 * max(0, (w - e + 16) / 24) ** 2 if not bun else z - 0.075 * max(0, (w - 38) / 42) ** 2
    for i in range(k + 1):
        for j, a in enumerate(A):
            hl = line(a)
            w = 0.0016 * math.sin(a * 23 + 3 * math.sin(a * 4))
            if i <= kt:
                th = math.radians(90) * i / kt
                d = (math.sin(th) * math.sin(a), -math.sin(th) * math.cos(a), math.cos(th))
                q = R0(d)
                lift = 0.015 + 0.004 * math.sin(th) + w
                lift *= min(1.0, 0.35 + max(0, q * math.cos(th) - hl) / 0.030)
                q += lift
                x, y, z = q * d[0], q * d[1], q * d[2]
            else:
                down = (i - kt) / (k - kt)
                q = side[j] + 0.016 + w - (0.034 * down if bun else 0.004 * down) + (0 if bun else flick * down ** 2)
                if abs(math.degrees(math.atan2(math.sin(a), math.cos(a)))) > 120 and not bun:
                    q -= 0.012 * down
                x, y, z = q * math.sin(a), -q * math.cos(a), -(0.075 if bun else long) * down
            V.append((c[0] + x, c[1] + y, c[2] + z))
            ok.append(z >= hl)
    for i in range(k):
        for j in range(n):
            q = (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)
            if all(ok[x] for x in q):
                F.append(q)
    V = np.array(V)
    used = np.unique(np.array(F))                                           # drop the points that carry no face
    mp = -np.ones(len(V), int)
    mp[used] = np.arange(len(used))
    o = p._mesh("bob", V[used], [tuple(mp[list(q)]) for q in F], bone="head", mats=[m], sub=1)
    s = o.modifiers.new("So", "SOLIDIFY")
    s.thickness, s.offset = 0.011, -1
    if bun:
        y = R0((0, 1, 0.35)) * 0.95
        p.blobs([(c + V3(0, y + 0.030, 0.035), (0.042, 0.036, 0.042), 0)], "head", m, "bun", 24)
    return o


def kskirt(p, col, z1=0.50, w1=0.262, z0=1.05, w0=0.152, folds=9):
    m = cloth_mat(p.name + "_sk", col, folds=0.25)
    prof = [(w0 - 0.008 + (w1 - w0 + 0.008) * t ** 0.72, z0 - (z0 - z1) * t) for t in np.linspace(0, 1, 12)]
    o = p.spin(prof, "root", [m], V3(0, 0.005, 0), 96, 1.0, 0.90, lambda a, t: 1 + 0.02 * math.sin(a * folds) * t, "skirt", sub=1, solid=0.006)
    # the waist follows the body, the cloth below swings with the thighs
    from mathutils.kdtree import KDTree
    ix = np.unique(np.array(p.d["groups"]["helper-tights"]))
    ix = ix[(p.V[ix, 2] > 0.90) & (p.V[ix, 2] < 1.12) & (np.abs(p.V[ix, 0]) < 0.24)]
    kd = KDTree(len(ix))
    for a, i in enumerate(ix):
        kd.insert(p.V[i], a)
    kd.balance()
    from mathutils.bvhtree import BVHTree
    F_, c_ = p._tights()
    F_ = F_[(np.abs(c_[:, 0]) < 0.235) & (c_[:, 2] < 1.2)]                  # without arms and hands
    bv = BVHTree.FromPolygons([tuple(q) for q in p.V], [tuple(int(i) for i in f) for f in F_])
    for v in o.data.vertices:                                               # snug at the waist, bell below the hips
        z = v.co.z
        if z < 0.70:
            continue
        r = math.hypot(v.co.x, v.co.y)
        d = Vector((v.co.x, v.co.y, 0)).normalized()
        h = bv.ray_cast(Vector((d.x * 0.6, d.y * 0.6 + 0.0, z)), -d, 0.6)[0]
        if h is None:
            continue
        rb = math.hypot(h.x, h.y) + 0.0045
        k = min(1.0, max(0.0, (z - 0.78) / 0.15))
        k = k * k * (3 - 2 * k)
        q = max(rb, r * (1 - k) + rb * k)
        v.co.x, v.co.y = d.x * q, d.y * q
    o.vertex_groups.clear()
    for v in o.data.vertices:
        t = min(1.0, max(0.0, (0.99 - v.co.z) / 0.34))
        w, s = 0.80 * t * t * (3 - 2 * t), 0.5 + 0.5 * math.tanh(v.co.x / 0.07)
        W = {"upperleg01.L": w * s, "upperleg01.R": w * (1 - s)}
        for _, a, _ in kd.find_n((v.co.x, v.co.y, max(0.965, v.co.z)), 8):
            for b, q in p.W.get(int(ix[a]), ()):
                W[b] = W.get(b, 0) + (1 - w) * q / 8
        for b, q in W.items():
            (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([v.index], q, "REPLACE")
    return o


WLOOK = dict(nose=-0.5, nosew=-0.6, jaw=-0.7, lips=0.9, chin=-0.2, cheeks=0.25)


def lady(name="Lady", top=(0.10, 0.16, 0.34), skirt=(0.10, 0.16, 0.34), hair=(0.20, 0.11, 0.06), hairdo="bob", kind="jacket", long=0.115, z1=0.50, look=None, hat=None, skin="light", stock=(0.72, 0.52, 0.42), **kw):
    p = Doll(name, "f", kw.pop("morph", -0.45), dict(WLOOK, **(look or {})), outfit="suit", top=(kind, top), loose=0.0098, pants=(0.08, 0.08, 0.09), skin=skin, hair=hair, hair_style="fluffy", chest=0.55,
             fingers=kw.pop("fingers", 0.35), shoes=kw.pop("shoes", ((0.05, 0.05, 0.06), (0.03, 0.03, 0.03))), **kw)
    if skirt:
        for o in [o for o in p.parts if o.name.startswith(name + "_pants")]:
            o.hide_render = True
        F, c = p._tights()
        F = F[(c[:, 2] < z1 + 0.07) & (c[:, 2] > 0.05) & (np.abs(c[:, 0]) < 0.33)]   # nothing above the hem: a knee cannot come through the cloth
        p._garment("stock", F, 0.0030, cloth_mat(name + "_st", stock, folds=0.05), it=3)
        kskirt(p, skirt, z1)
    for o in p.parts:                                                       # the short strands under the bob
        if "strands" in o.name or "hair" in o.name.lower():
            o.hide_render = True
    bob(p, hair, long, bun=hairdo == "bun")
    c, eL = p.hc()
    if hat == "pill":                                                       # stewardess cap
        m = cloth_mat(name + "_hat", top, folds=0.1)
        t = skullr(p)[2]((0, 0.10, 1)) + 0.030
        p.spin([(0.070, t - 0.034), (0.074, t - 0.014), (0.072, t + 0.024), (0.056, t + 0.032), (0.004, t + 0.034)], "head", [m], c + V3(0, 0.012, 0.0), 48, 1.0, 1.15, name="pill", cap=True)
        p.blobs([(c + V3(0, 0.012 - 0.086, t + 0.006), (0.014, 0.006, 0.010), 0)], "head", G(), "badge", 12)
    if hat == "nurse":
        m = cloth_mat(name + "_hat", (0.94, 0.94, 0.93), folds=0.1)
        t = skullr(p)[2]((0, 0.10, 1)) + 0.030
        p.spin([(0.076, t - 0.036), (0.082, t - 0.010), (0.080, t + 0.024), (0.05, t + 0.034), (0.004, t + 0.035)], "head", [m], c + V3(0, 0.012, 0.0), 48, 1.0, 1.12, name="cap", cap=True)
    if hat == "maid":
        m = cloth_mat(name + "_hat", (0.95, 0.95, 0.94), folds=0.1)
        t = skullr(p)[2]((0, 0.10, 1)) + 0.030
        p.spin([(0.076, t - 0.036), (0.098, t - 0.022), (0.080, t - 0.004), (0.05, t + 0.010), (0.004, t + 0.013)], "head", [m], c + V3(0, 0.014, 0.0), 88, 1.0, 1.12, lambda a, t: 1 + 0.045 * math.sin(a * 22) * max(0, 1 - abs(t - 0.25) * 4), name="cap", cap=True)
    return p


def rangerhat(p, col=(0.52, 0.40, 0.24)):
    """flat-brimmed campaign hat"""
    c, eL = p.hc() if hasattr(p, "hc") else (None, None)
    m = cloth_mat(p.name + "_rh", col, folds=0.05)
    prof = [(0.004, 0.168), (0.045, 0.165), (0.066, 0.140), (0.086, 0.088), (0.092, 0.072), (0.150, 0.070), (0.172, 0.073), (0.173, 0.068), (0.150, 0.063), (0.090, 0.062)]
    p.spin(prof, "head", [m], c + V3(0, 0.010, 0.0), 64, 1.0, 1.10, lambda a, t: 1 - (0.12 * max(0, math.cos(2 * a + math.pi / 4 * 0)) * max(0, 1 - 4 * abs(t - 0.2)) if t < 0.4 else 0), name="rhat", sub=1)
    p.spin([(0.0935, 0.074), (0.0935, 0.088)], "head", [M("Band", (0.16, 0.10, 0.05), 0.5)], c + V3(0, 0.010, 0.0), 64, 1.0, 1.10, name="hband")


def guy(name, outfit="suit", look=None, morph=1.0, **kw):
    """man with his own face"""
    return Doll(name, "m", morph, look or {}, outfit=outfit, **kw)


def ranger(name="Roy", **kw):
    p = guy(name, "gardener", dict(jaw=0.6, chin=0.7, nose=0.5, brow=0.6, cheeks=0.3), top=("short", (0.62, 0.55, 0.38)), pants=(0.24, 0.27, 0.17), hat=None, hair=kw.pop("hair", (0.24, 0.17, 0.10)),
            hair_style=kw.pop("hair_style", "short"), skin="tan", fingers=kw.pop("fingers", 0.35), shoes=((0.09, 0.055, 0.035), (0.05, 0.04, 0.03)), **kw)
    return p


# ------------------------------------------------------------------ freeze people into cheap copies
def showP(P, f0=None, f1=None):
    """show a person only from f0 to f1 (parts that are hidden for good stay hidden)"""
    for o in P.parts:
        if not o.hide_render:
            show(o, f0, f1)


def frozen(P, frame=1):
    """evaluated mesh of a posed person as one list of plain meshes (for crowds)"""
    sc = bpy.context.scene
    sc.frame_set(frame)
    dg = bpy.context.evaluated_depsgraph_get()
    out = []
    Mi = P.ob.matrix_world.inverted()
    for o in P.parts:
        if o.hide_render:
            continue
        e = o.evaluated_get(dg)
        me = bpy.data.meshes.new_from_object(e, preserve_all_data_layers=True, depsgraph=dg)
        me.transform(Mi @ o.matrix_world)
        out.append(me)
    return out


def drop(P):
    """remove the original after freezing"""
    for o in list(P.parts):
        bpy.data.objects.remove(o)
    bpy.data.objects.remove(P.ob)
    P.parts = []


def stand(meshes, loc, rz=0, s=1.0, parent=None):
    e = empty(loc, "Copy", parent)
    e.rotation_euler.z = math.radians(rz)
    e.scale = (s,) * 3
    for me in meshes:
        o = bpy.data.objects.new("c", me)
        link(o)
        o.parent = e
    return e


def folk(n=8, seed=1, period="now", pose="77_02"):
    """n different ordinary people, frozen"""
    rnd = random.Random(seed)
    out = []
    cols = [(0.70, 0.15, 0.13), (0.16, 0.34, 0.62), (0.20, 0.48, 0.30), (0.82, 0.62, 0.20), (0.45, 0.25, 0.50), (0.85, 0.82, 0.76), (0.18, 0.20, 0.26), (0.80, 0.42, 0.18), (0.35, 0.55, 0.65), (0.60, 0.44, 0.32)]
    for k in range(n):
        c = cols[k % len(cols)]
        sk = ("light", "tan", "brown", "asian", "dark")[(k * 3 + seed) % 5]
        hc = rnd.choice(((0.20, 0.11, 0.06), (0.05, 0.04, 0.035), (0.42, 0.28, 0.14), (0.45, 0.44, 0.43)))
        if k % 2:
            p = lady(f"F{seed}{k}", c, rnd.choice(((0.15, 0.16, 0.20), (0.35, 0.18, 0.16), c)), hc, rnd.choice(("bob", "bun")), rnd.choice(("jacket", "long")), 0.10 + 0.05 * rnd.random(), skin=sk)
        else:
            p = guy(f"M{seed}{k}", "suit", dict(nose=rnd.uniform(-0.3, 1.2), jaw=rnd.uniform(-0.5, 0.9), cheeks=rnd.uniform(-0.6, 1), chin=rnd.uniform(-0.3, 1)), top=(rnd.choice(("short", "long", "jacket")), c), pants=rnd.choice(((0.12, 0.13, 0.17), (0.30, 0.26, 0.20), (0.17, 0.22, 0.34))),
                    skin=sk, hair=hc, hair_style=rnd.choice(("short", "receding", "fluffy")), beard=rnd.choice((None, None, "full", "moustache")), belly=rnd.choice((0, 0, 0.6)), fingers=0.4)
        p.mocap(pose, 1, 2, start=2 + 2.3 * k, face=0, at=(0, 0))
        out.append(frozen(p))
        drop(p)
    return out


# ------------------------------------------------------------------ luck
def clover(loc=(0, 0, 0), s=1.0, rot=(0, 0, 0), leaves=4, parent=None, mat=None, stem=True, fine=True):
    """clover, about 1.5 s tall, faces -y"""
    e = empty(loc, "Clover", parent)
    e.rotation_euler = [math.radians(a) for a in rot]
    e.scale = (s,) * 3
    g = mat or _mat("Clv", lambda: noise_mat("Clv", (0.10, 0.42, 0.11), (0.20, 0.60, 0.18), 7, 0.45, 0.35, bump=0.25))
    lt = M("ClvL", (0.55, 0.84, 0.46), 0.6)
    st = M("ClvS", (0.24, 0.55, 0.20), 0.5)
    top = np.array([0, 0, 1.02])

    def dep(px, py):
        return 0.045 * (1 - math.cos(min(1, abs(px) / 0.16) * math.pi)) * 0.5 + 0.05 * (py / 0.5) ** 2
    for k in range(leaves):
        a = math.radians((45 if leaves == 4 else 0) + 360 / leaves * k)
        V, F, n, m = [], [], 40 if fine else 18, 7 if fine else 3
        for i in range(m + 1):
            t = i / m
            for j in range(n):
                u = 2 * math.pi * j / n
                x = 16 * math.sin(u) ** 3 / 17.0
                y = (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u) + 17) / 17.0
                px, py = x * t * 0.30, (0.45 + (y - 0.45) * t) * 0.30
                V.append((px * math.cos(a) + py * math.sin(a), dep(px, py), px * -math.sin(a) + py * math.cos(a)))
        for i in range(m):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        mesh("Leaf", np.array(V) + top, F, g, sub=1 if fine else 0, solid=0.012, parent=e)
        if fine:
            P = []
            for q in np.linspace(-1, 1, 13):
                px, py = q * 0.150, 0.33 - 0.10 * abs(q) ** 1.3
                P.append(top + np.array([px * math.cos(a) + py * math.sin(a), dep(px, py) - 0.010, px * -math.sin(a) + py * math.cos(a)]))
            tube(P, 0.008, lt, parent=e, n=6)
    if stem:
        tube([top + np.array([0.10 * math.sin(t * 2.2) * (1 - t), 0.02 + 0.03 * t, -1.02 * t]) for t in np.linspace(0, 1, 16)], 0.022, st, parent=e, n=10)
    return e


def catface(parent, loc, s, m, eye):
    """black cat head as a flat relief"""
    e = empty(loc, "Cat", parent)
    e.scale = (s,) * 3
    pts = []
    for a in np.linspace(math.radians(38), math.radians(-218), 40):
        pts.append((math.cos(a) * 0.52, math.sin(a) * 0.44))
    P = [(0.52 * math.cos(math.radians(38)), 0.44 * math.sin(math.radians(38)))] + [(0.47, 0.66), (0.17, 0.42), (-0.17, 0.42), (-0.47, 0.66)] + [p for p in pts[::-1]][:-1]
    extrude(P, 0.05, (0, 0, 0), m, (90, 0, 0), e, 0.01)
    for sx in (-1, 1):
        sphere(0.10, (sx * 0.19, -0.05, 0.04), eye, e, 24, 1, 0.35, 1.15)
        sphere(0.05, (sx * 0.19, -0.088, 0.04), M("BlkE", (0.01, 0.01, 0.01), 0.2), e, 16, 0.5, 0.3, 1.6)
        for k in (-1, 0, 1):
            tube([(sx * 0.12, -0.055, -0.14 + 0.02 * k), (sx * 0.62, -0.06, -0.12 + 0.10 * k)], 0.007, eye, e, 6)
    sphere(0.035, (0, -0.055, -0.10), M("PinkN", (0.85, 0.45, 0.48), 0.4), e, 14, 1.2, 0.6, 0.8)
    return e


def luckcoin(loc=(0, 0, 0), r=1.0, parent=None):
    """gold coin: four-leaf clover on the front (-y), black cat on the back (+y)"""
    e = empty(loc, "LCoin", parent)
    g = G()
    cyl(r, 0.16 * r, (0, 0, 0), g, (90, 0, 0), e, 96, bevel=0.012 * r)
    for sy in (-1, 1):
        V = [(math.cos(a) * r * 0.93, sy * 0.083 * r, math.sin(a) * r * 0.93) for a in np.linspace(0, 2 * math.pi, 96, endpoint=False)]
        tube(V, 0.030 * r, g, e, 10, True)
        for k in range(48):
            a = 2 * math.pi * k / 48
            sphere(0.017 * r, (math.cos(a) * r * 0.85, sy * 0.080 * r, math.sin(a) * r * 0.85), g, e, 10)
    c = clover((0, -0.135 * r, (0.12 - 1.02 * 1.42) * r), 1.42 * r, (0, 0, 0), parent=e, stem=False)
    c.scale.y *= 0.42
    tube([(0, -0.11 * r, 0.12 * r), (0.05 * r, -0.11 * r, -0.30 * r), (0.20 * r, -0.11 * r, -0.70 * r)], 0.032 * r, M("ClvS", (0.24, 0.55, 0.20), 0.5), e, 10)
    b = empty((0, 0.10 * r, 0), "Back", e)
    b.rotation_euler.z = math.pi
    catface(b, (0, 0.0, -0.04 * r), 0.98 * r, M("CatB", (0.03, 0.03, 0.035), 0.45, 0.4), M("CatE", (0.98, 0.80, 0.12), 0.3))
    return e


# ------------------------------------------------------------------ lightning and weather
def bolt(p0, p1, f0, dur=7, seed=1, w=0.05, branches=4, power=6000, col=(0.75, 0.86, 1.0), jag=0.10, flash=None):
    """lightning from p0 down to p1; visible for dur frames with a flicker, plus a light"""
    rnd = random.Random(seed)
    m = EM("Bolt", col, 26)

    def path(a, b, n, j):
        a, b = Vector(a), Vector(b)
        L_ = (b - a).length
        P = [a]
        for i in range(1, n):
            P.append(a.lerp(b, i / n) + Vector((rnd.uniform(-1, 1), rnd.uniform(-0.5, 0.5), rnd.uniform(-0.4, 0.4))) * L_ * j)
        return P + [b]
    out = []
    P = path(p0, p1, 11, jag * 0.62)
    out.append(tube([tuple(p) for p in P], w, m, None, 6, rs=[w * (1.0 - 0.55 * i / (len(P) - 1)) for i in range(len(P))]))
    d = Vector(p1) - Vector(p0)
    for k in range(branches):
        i = rnd.randint(2, 8)
        q = P[i] + Vector((rnd.choice((-1, 1)) * rnd.uniform(0.14, 0.30) * d.length, rnd.uniform(-0.05, 0.05) * d.length, d.z * rnd.uniform(0.12, 0.26)))
        B = path(P[i], q, 6, 0.08)
        out.append(tube([tuple(p) for p in B], w * 0.55, m, None, 5, rs=[w * 0.55 * (1 - 0.8 * i_ / 6) for i_ in range(7)]))
    for o in out:
        o.visible_shadow = False
        show(o, f0, f0 + dur)
    if power:
        for q, pw in ((Vector(p1) + Vector((0, -1.0, 1.2)), 0.35), (Vector(p0).lerp(Vector(p1), 0.4) + Vector((0, -2.5, 0)), 1.0)):
            L_ = light("POINT", tuple(q), 0, 0.5, col)
            anim(L_.data, "energy", lambda f: power * pw * (0 if f < f0 or f > f0 + dur + 5 else (1.0 if f < f0 + 2 else 0.45 if f < f0 + 4 else 0.9 if f < f0 + 6 else 0.9 * math.exp(-(f - f0 - 6) / 2.2))))
    return out


def storm(loc, s=1.0, seed=1, n=16, dark=0.32, parent=None, flat=0.45):
    """a dark thunder cloud of puffs around loc; returns its parent (move that)"""
    e = parent or empty(loc, "Storm")
    rnd = random.Random(seed)
    for k in range(n):
        a, d = rnd.uniform(0, 6.283), rnd.uniform(0, 1) ** 0.6
        z = rnd.uniform(-0.25, 0.65)
        c = dark * (0.75 + 0.75 * (z + 0.25)) * rnd.uniform(0.9, 1.1)
        q = 0.95 - 0.45 * d
        o = puffs(1, (0, 0, 0, 0), 0, 0.62 * q * s, (c, c * 1.03, c * 1.12), seed * 50 + k, e, 1.0, "puff", 0.95)[0]
        o.location = (math.cos(a) * d * 1.35 * s, math.sin(a) * d * 0.6 * s, z * flat * s * 1.5)
    return e


def rain(area, z, n=160, seed=1, parent=None, L_=0.55, speed=0.9):
    m = EM("Rain", (0.62, 0.72, 0.85), 0.8)
    rnd = random.Random(seed)
    V, F = [], []
    for k in range(n):
        x, y, q = rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), rnd.uniform(0, z)
        i = len(V)
        V += [(x - 0.005, y, q), (x + 0.005, y, q), (x + 0.005, y, q + L_), (x - 0.005, y, q + L_)]
        F.append((i, i + 1, i + 2, i + 3))
    for d in (0, z):
        o = mesh("Rain", V, F, m, smooth=False, parent=parent)
        o.visible_shadow = False
        anim(o, "location", lambda f: (0, 0, d - (f * speed) % z), 1, None)
    return o


def snowfall(area, z, n=260, seed=1, speed=0.045, r=0.022, parent=None):
    """slowly falling flakes"""
    m = EM("Flake", (0.96, 0.98, 1.0), 1.1)
    g_ = (1 + 5 ** 0.5) / 2                                                 # icosahedron: still round when it falls past the lens
    IV = [Vector(v).normalized() for v in ((-1, g_, 0), (1, g_, 0), (-1, -g_, 0), (1, -g_, 0), (0, -1, g_), (0, 1, g_), (0, -1, -g_), (0, 1, -g_), (g_, 0, -1), (g_, 0, 1), (-g_, 0, -1), (-g_, 0, 1))]
    IF = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for q in range(3):
        rnd = random.Random(seed * 10 + q)
        V, F = [], []
        for k in range(n // 3):
            c = Vector((rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), rnd.uniform(0, z)))
            i = len(V)
            s = r * rnd.uniform(0.6, 1.4)
            V += [tuple(c + d * s * 0.85) for d in IV]
            F += [tuple(i + a for a in t) for t in IF]
        sp = speed * (0.8 + 0.25 * q)
        for d in (0, z):
            o = mesh("Snowf", V, F, m, smooth=False, parent=parent)
            o.visible_shadow = False
            anim(o, "location", lambda f, d=d, sp=sp, q=q: (0.25 * math.sin(f / 40 + q * 2), 0.15 * math.sin(f / 33 + q), d - (f * sp) % z), 1, None)


# ------------------------------------------------------------------ aeroplane
def _hull(prof, mat, parent, n=48, name="Fus", cap=False, sub=0):
    """lathe along y: prof = [(y, r, dz)]"""
    V, F = [], []
    for y, r, dz in prof:
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append((r * math.sin(a), y, dz + r * math.cos(a)))
    for i in range(len(prof) - 1):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    if cap:
        F += [tuple(range(n))[::-1], tuple(range((len(prof) - 1) * n, len(prof) * n))]
    return mesh(name, V, F, mat, parent=parent, sub=sub)


def _livery():
    def f():
        m, nt, b = new_mat("Livery", 0.30, 0.5, coat=0.6)
        tc, sp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sp.inputs[0])
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.interpolation = "CONSTANT"
        mp = nt.nodes.new("ShaderNodeMapRange")
        mp.inputs[1].default_value, mp.inputs[2].default_value = -2.0, 2.0
        nt.links.new(sp.outputs[2], mp.inputs[0])
        nt.links.new(mp.outputs[0], rp.inputs[0])
        el = rp.color_ramp.elements
        el[0].position, el[0].color = 0.0, (*srgb((0.70, 0.72, 0.75)), 1)
        el[1].position, el[1].color = 0.46, (*srgb((0.10, 0.22, 0.52)), 1)
        for p, c in ((0.555, (0.80, 0.13, 0.13)), (0.585, (0.93, 0.94, 0.95))):
            q = el.new(p)
            q.color = (*srgb(c), 1)
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        return m
    return _mat("Livery", f)


def _windows(y0, y1, parent, r=1.72, dz=0.0, step=0.80):
    V, F = [], []
    for sx in (-1, 1):
        for y in np.arange(y0, y1, step):
            i = len(V)
            a0, a1 = math.radians(74), math.radians(62)
            for yy, a in ((y, a0), (y + 0.30, a0), (y + 0.30, a1), (y, a1)):
                V.append((sx * r * math.sin(a), yy, dz + r * math.cos(a)))
            F.append((i, i + 1, i + 2, i + 3))
    return mesh("Win", V, F, M("WinD", (0.05, 0.07, 0.10), 0.08, 0.6, coat=1.0), parent=parent, smooth=False)


def _torn(y, parent, d, seed=1, r=1.70):
    """ragged edge ring of torn skin at y pointing in direction d"""
    rnd = random.Random(seed)
    m = M("Torn", (0.42, 0.43, 0.46), 0.4, 0.5, metal=0.7)
    V, F = [], []
    n = 34
    for j in range(n + 1):
        a = 2 * math.pi * j / n
        V += [(r * math.sin(a), y, r * math.cos(a)), (r * rnd.uniform(0.92, 1.10) * math.sin(a), y + d * rnd.uniform(0.1, 1.3), r * rnd.uniform(0.92, 1.10) * math.cos(a))]
    for j in range(n):
        F.append((2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1))
    mesh("TornE", V, F, m, parent=parent, smooth=False, solid=0.03)


def wing(P, parent, mat):
    """P = [(x, y front, y back, z, thickness)] from root to tip"""
    rings = []
    for x, a, b, z, t in P:
        c = b - a
        rings.append([(x, a, z), (x, a + 0.10 * c, z + 0.55 * t), (x, a + 0.35 * c, z + t), (x, a + 0.7 * c, z + 0.55 * t), (x, b, z + 0.02), (x, a + 0.7 * c, z - 0.15 * t), (x, a + 0.35 * c, z - 0.45 * t), (x, a + 0.10 * c, z - 0.35 * t)])
    return loft(rings, mat, parent=parent, name="Wing")


def plane_front(parent):
    r = 1.70
    m = _livery()
    _hull([(-17.6, 0.02, -0.35), (-17.4, 0.42, -0.32), (-16.8, 0.86, -0.24), (-15.8, 1.28, -0.12), (-14.4, 1.58, -0.03), (-13, r, 0), (8, r, 0)], m, parent)
    _hull([(8, r - 0.03, 0), (6.5, r - 0.10, 0), (4.0, r - 0.12, 0)], M("InD", (0.05, 0.05, 0.055), 0.9), parent, cap=True)
    _windows(-12.4, 7.2, parent)
    V = []
    for sx in (-1, 1):                                                    # cockpit
        i = len(V)
        V += [(0, -16.52, 0.93), (sx * 0.62, -16.30, 0.80), (sx * 0.70, -15.90, 1.16), (0, -16.05, 1.28)]
    mesh("Ck", V, [(0, 1, 2, 3), (4, 5, 6, 7)], M("WinD", (0.05, 0.07, 0.10), 0.08, 0.6, coat=1.0), parent=parent, solid=0.05)
    mw = M("WingM", (0.78, 0.80, 0.83), 0.32, 0.5, metal=0.25, coat=0.3)
    for sx in (-1, 1):
        wing([(sx * 1.2, -3.2, 3.6, -1.0, 0.55), (sx * 6.0, -0.2, 4.0, -0.65, 0.34), (sx * 14.0, 4.4, 6.0, -0.05, 0.14)], parent, mw)


def plane_tail(parent, engines=True, inner=True):
    r = 1.70
    m = _livery()
    _hull([(8, r, 0), (10.5, r, 0), (12.5, 1.55, 0.12), (14.5, 1.22, 0.34), (16.4, 0.74, 0.62), (17.6, 0.36, 0.82), (18.2, 0.05, 0.92)], m, parent)
    if inner:
        _hull([(8, r - 0.03, 0), (9.5, r - 0.10, 0), (12.0, 1.40, 0.10)], M("InT", (0.30, 0.29, 0.28), 0.9), parent, cap=False)
        _hull([(12.0, 1.40, 0.10), (12.01, 0.01, 0.10)], M("InB", (0.36, 0.33, 0.30), 0.8), parent)
    _windows(8.5, 11.6, parent)
    bl = M("FinB", (0.10, 0.22, 0.52), 0.3, 0.5, coat=0.6)
    fin = [[(sx * w, y, z) for sx, y in ((0, a), (-1, a + 0.3 * (b - a)), (-1, a + 0.7 * (b - a)), (0, b), (1, a + 0.7 * (b - a)), (1, a + 0.3 * (b - a)))] for z, a, b, w in ((0.8, 12.2, 17.4, 0.20), (3.4, 14.6, 18.2, 0.15), (5.2, 16.2, 18.9, 0.11))]
    loft(fin, bl, parent=parent, name="Fin")
    mw = M("WingM", (0.78, 0.80, 0.83), 0.32, 0.5, metal=0.25, coat=0.3)
    for sx in (-1, 1):
        wing([(0, 16.0, 19.0, 5.2, 0.20), (sx * 5.0, 18.2, 19.8, 5.25, 0.08)], parent, mw)
        if engines:
            e = empty((sx * 2.55, 11.2, 0.45), "Eng", parent)
            _hull([(-2.0, 0.50, 0), (-1.95, 0.62, 0), (-1.0, 0.70, 0), (1.2, 0.62, 0), (2.4, 0.42, 0)], M("EngM", (0.86, 0.87, 0.89), 0.3, 0.5, coat=0.5), e)
            _hull([(-1.9, 0.56, 0), (-1.5, 0.50, 0), (-1.49, 0.01, 0)], M("EngD", (0.08, 0.08, 0.09), 0.4), e)
            box((0.7, 1.8, 0.16), (-sx * 0.75, 0.2, 0), mw, 0.03, parent=e)


def airliner(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    """twin-jet of the seventies, nose towards -y; returns (root, front, tail)"""
    r = root(loc, rz, s, parent, "Plane")
    a, b = empty((0, 0, 0), "Front", r), empty((0, 0, 0), "TailP", r)
    plane_front(a)
    plane_tail(b)
    return r, a, b


# ------------------------------------------------------------------ mountains
def terrain(cx=0, cy=0, size=400, n=150, amp=40, seed=1, mat=None, z=0.0, ridge=1.0, freq=0.011, flat=None, power=1.6):
    """snowy mountains (ridged noise)"""
    g = np.linspace(-size / 2, size / 2, n)
    X_, Y_ = np.meshgrid(g + cx, g + cy)
    P = np.stack([X_.ravel(), Y_.ravel(), np.zeros(X_.size) + seed * 13.7], 1)
    h, a, f = np.zeros(len(P)), 1.0, freq
    for o in range(5):
        c_, s_ = math.cos(0.7 + 1.1 * o), math.sin(0.7 + 1.1 * o)                 # every octave turned: no pattern along the axes
        wx, wy = P[:, 0] + 0.35 / freq * (_n2(P[:, 0] * freq * 0.8, P[:, 1] * freq * 0.8, 77) - 0.5), P[:, 1] + 0.35 / freq * (_n2(P[:, 0] * freq * 0.8 + 9, P[:, 1] * freq * 0.8, 78) - 0.5)
        q = _n2((wx * c_ - wy * s_) * f, (wx * s_ + wy * c_) * f, seed * 31 + o)
        h += a * (1 - np.abs(2 * q - 1)) ** (2 if o < 3 else 1)
        a, f = a * 0.5, f * 2.05
    h = (h / 1.94) ** power * amp
    if flat is not None:
        h = flat(P[:, 0], P[:, 1], h)
    V = np.stack([P[:, 0], P[:, 1], h + z], 1)
    F = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)]
    return mesh("Terrain", V, F, mat or snowrock(), smooth=True), (lambda x, y: float(np.interp(0, [0], [0])))


def _n2(x, y, seed):
    """value noise 0..1, vectorised"""
    xi, yi = np.floor(x).astype(np.int64), np.floor(y).astype(np.int64)
    fx, fy = x - xi, y - yi
    fx, fy = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10)

    def h(a, b):
        v = (a * 374761393 + b * 668265263 + seed * 982451653) & 0x7fffffff
        v = ((v ^ (v >> 13)) * 1274126177) & 0x7fffffff
        return ((v ^ (v >> 16)) & 0xffff) / 65535.0
    return (h(xi, yi) * (1 - fx) + h(xi + 1, yi) * fx) * (1 - fy) + (h(xi, yi + 1) * (1 - fx) + h(xi + 1, yi + 1) * fx) * fy


def snowrock(lo=0.55, hi=0.80, snow=(0.90, 0.94, 1.0), rock=(0.22, 0.24, 0.29), forest=None):
    """white on flat ground, rock on steep faces"""
    def f():
        m, nt, b = new_mat("SnowRock", 0.9, 0.15)
        ge, sp = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(ge.outputs["Normal"], sp.inputs[0])
        tc, n = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 0.12, 5
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        ad = nt.nodes.new("ShaderNodeMath")
        ad.operation = "MULTIPLY_ADD"
        ad.inputs[1].default_value, ad.inputs[2].default_value = 0.45, -0.22
        nt.links.new(n.outputs[0], ad.inputs[0])
        a2 = nt.nodes.new("ShaderNodeMath")
        nt.links.new(sp.outputs[2], a2.inputs[0])
        nt.links.new(ad.outputs[0], a2.inputs[1])
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = lo, hi
        rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*srgb(rock), 1), (*srgb(snow), 1)
        nt.links.new(a2.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        return m
    return _mat("SnowRock", f)


def snowpine(loc, s=1.0, seed=1, parent=None):
    """pine with snow on its branches"""
    r = pine(loc, s, seed, parent)
    rnd = random.Random(seed)
    V, F = [], []
    for k in range(9):
        z = 2.6 + 0.72 * k
        R_ = 1.9 * (1 - k / 9.6)
        for j in range(13):
            if rnd.random() < 0.25:
                continue
            a = 2 * math.pi * (j + 0.5 * (k % 2)) / 13 + rnd.uniform(-0.1, 0.1)
            L_, w = R_ * rnd.uniform(0.65, 0.95), 0.24 * R_ + 0.04
            i0, c, sn = len(V), math.cos(a), math.sin(a)
            V += [(c * 0.15 * R_, sn * 0.15 * R_, z + 0.56), (c * L_ * 0.55 - sn * w, sn * L_ * 0.55 + c * w, z + 0.17), (c * L_, sn * L_, z - 0.20), (c * L_ * 0.55 + sn * w, sn * L_ * 0.55 - c * w, z + 0.17)]
            F.append((i0, i0 + 1, i0 + 2, i0 + 3))
    mesh("SnowN", V, F, SNOWM(), parent=r, smooth=False, solid=0.05)
    return r


_PC = {}


def pines(P, snow=True, seed=1, variants=4):
    """many trees as linked copies: P = [(x, y, z, scale)]"""
    key = [((snowpine if snow else pine)((0, 0, -500), 1.0, seed + k)) for k in range(variants)]
    rnd = random.Random(seed)
    for x, y, z, s in P:
        src = key[rnd.randrange(variants)]
        e = empty((x, y, z), "PineC")
        e.rotation_euler.z = rnd.uniform(0, 6.28)
        e.scale = (s * rnd.uniform(0.92, 1.1),) * 2 + (s,)
        for o in src.children:
            c = bpy.data.objects.new("pc", o.data)
            link(c)
            c.parent = e
            c.location = o.location
            for md in o.modifiers:
                if md.type == "SOLIDIFY":
                    q = c.modifiers.new("So", "SOLIDIFY")
                    q.thickness = md.thickness


# ------------------------------------------------------------------ uniform parts that follow the body
def dress(P, boards=(0.55, 0.42, 0.12), tie=(0.10, 0.12, 0.08), tabs=(0.62, 0.06, 0.05), buttons=True):
    """shoulder boards, tie, collar tabs and gold buttons laid on the jacket (skinned like the body below)"""
    from mathutils.bvhtree import BVHTree
    from mathutils.kdtree import KDTree
    top = next(o for o in P.parts if "_top" in o.name or "jacket" in o.name.lower())
    me = top.data
    bv = BVHTree.FromPolygons([v.co.copy() for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    ix = np.unique(np.array(P.d["groups"]["helper-tights"]))
    kd = KDTree(len(ix))
    for a, i in enumerate(ix):
        kd.insert(P.V[i], a)
    kd.balance()

    def near(p):
        return int(ix[kd.find(p)[1]])

    def front(x, z, off):
        h = bv.ray_cast(Vector((x, -1.0, z)), Vector((0, 1, 0)))[0]
        return (x, (h.y if h else -0.10) - off, z)

    def above(x, y, off):
        h = bv.ray_cast(Vector((x, y, 2.2)), Vector((0, 0, -1)))[0]
        return (x, y, (h.z if h else 1.40) + off)

    def sheet(name, G_, m, th=0.004):
        n, k = len(G_), len(G_[0])
        V = [p for r in G_ for p in r]
        F = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)]
        o = P._mesh(name, np.array(V), F, [near(p) for p in V], [m], sub=0)
        s = o.modifiers.new("So", "SOLIDIFY")
        s.thickness, s.offset = th, 0
        return o
    zs = max(v.co.z for v in me.vertices if abs(v.co.x) < 0.10)             # height of the collar
    if boards:
        bm, rm = cloth_mat(P.name + "_bd", boards, folds=0.05), M("BdR", (0.70, 0.08, 0.06), 0.6)
        sh = P.d["bones"]["upperarm01.L"]["head"]
        for s in (-1, 1):
            xs = np.linspace(0.082, abs(sh[0]) - 0.004, 6)
            sheet("bd", [[above(s * x, sh[1] + 0.004 + w, 0.007) for w in np.linspace(-0.026, 0.026, 4)] for x in xs], bm, 0.007)
            for w in (-0.010, 0.010):
                sheet("bdr", [[above(s * x, sh[1] + 0.004 + w + q, 0.012) for q in (-0.002, 0.002)] for x in xs], rm, 0.002)
    if tie:
        tm = cloth_mat(P.name + "_tie", tie, folds=0.05)
        z0 = zs - 0.030
        sheet("tie", [[front(w * (0.011 + 0.018 * t ** 0.7 if t > 0.10 else 0.014), z0 - 0.27 * t, 0.007) for w in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, 14)], tm, 0.005)
    if tabs:
        rm = cloth_mat(P.name + "_tab", tabs, folds=0.03)
        for s in (-1, 1):
            sheet("tab", [[front(s * (0.036 + 0.012 * a + 0.010 * b), zs - 0.052 - 0.040 * a, 0.007) for b in (-1, 1)] for a in (0, 0.5, 1)], rm, 0.004)
    if buttons:
        for q in range(4):
            c = Vector(front(0.0 if not tie else 0.042, zs - 0.30 - 0.085 * q, 0.004))
            V, F = [], []
            for i in range(5):
                for j in range(12):
                    r, a = 0.0095 * math.cos(i / 4 * math.pi / 2), 2 * math.pi * j / 12
                    V.append((c.x + r * math.cos(a), c.y - 0.006 * math.sin(i / 4 * math.pi / 2), c.z + r * math.sin(a)))
            for i in range(4):
                for j in range(12):
                    F.append((i * 12 + j, i * 12 + (j + 1) % 12, (i + 1) * 12 + (j + 1) % 12, (i + 1) * 12 + j))
            P._mesh("btn", np.array(V), F, [near(tuple(c))] * len(V), [G()], sub=0)
    return P


def blend(P, Q, f0, f1, kind="s"):
    """P goes over from its own motion into Q's between f0 and f1; Q (same kind of body) is removed"""
    N = S["N"] + 2
    fq = {(c.data_path, c.array_index): c for c in fcurves(Q.ob)}
    for c in fcurves(P.ob):
        d = fq.get((c.data_path, c.array_index))
        if not d or "pose" not in c.data_path:
            continue
        v = np.array([c.evaluate(f) for f in range(1, N + 1)])
        w = np.array([d.evaluate(f) for f in range(1, N + 1)])
        s = np.array([S2(f, f0, f1) for f in range(1, N + 1)])
        P.__dict__.setdefault("_bl", {}).setdefault(c.data_path, {})[c.array_index] = (c, v, w, s)
    for path, D in P._bl.items():
        idx = sorted(D)
        A = np.stack([D[i][1] for i in idx], 1)
        B = np.stack([D[i][2] for i in idx], 1)
        s = D[idx[0]][3][:, None]
        if len(idx) == 4:                                                    # quaternions: shorter way round, then normalise
            B = np.where((A * B).sum(1, keepdims=True) < 0, -B, B)
        R_ = A * (1 - s) + B * s
        if len(idx) == 4:
            R_ /= np.linalg.norm(R_, axis=1, keepdims=True)
        for k, i in enumerate(idx):
            c = D[i][0]
            c.keyframe_points.clear()
            c.keyframe_points.add(N)
            co = np.empty(2 * N, np.float32)
            co[0::2], co[1::2] = np.arange(1, N + 1), R_[:, k]
            c.keyframe_points.foreach_set("co", co)
            for kp in c.keyframe_points:
                kp.interpolation = "LINEAR"
            c.update()
    del P._bl
    drop(Q)
    return P
