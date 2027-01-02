"""Props for the second half of the video: savanna, rangers, rhinos' story, laboratory"""
from p6 import *  # noqa: F401,F403
import k5
import p6
import pr2
import rhino
import x6
from p6 import (S, Vector, bpy, box, cyl, ease, empty, glass6, goldm, ink, key, kit3, link, math, mesh, mat6, np, number, pr4, random, say, sphere, torus, tube)  # noqa: F401


# ------------------------------------------------------------------ savanna
def grassmat(name="GrassG", lo=(0.56, 0.42, 0.18), hi=(0.90, 0.76, 0.42)):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m, nt, b = kit3.new_mat(name, 0.85, 0.15)
    N, L = nt.nodes.new, nt.links.new
    a = N("ShaderNodeAttribute")
    a.attribute_name = "h"
    oi, mx, mr = N("ShaderNodeObjectInfo"), N("ShaderNodeMix"), N("ShaderNodeValToRGB")
    mr.color_ramp.elements[0].color, mr.color_ramp.elements[1].color = (*kit3.srgb(lo), 1), (*kit3.srgb(hi), 1)
    L(a.outputs["Fac"], mr.inputs[0])
    mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
    mx.inputs[0].default_value = 1.0
    rp = N("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (0.62, 0.66, 0.50, 1), (1.0, 0.98, 0.90, 1)
    L(oi.outputs["Random"], rp.inputs[0])
    L(mr.outputs[0], mx.inputs[6])
    L(rp.outputs[0], mx.inputs[7])
    L(mx.outputs[2], b.inputs["Base Color"])
    return m


def tuft(name="Tuft", n=18, h=0.42, r=0.10, seed=1, mat=None, w=0.011):
    g = random.Random(seed)
    V, F, H = [], [], []
    for i in range(n):
        a, q = g.uniform(0, 6.28), r * g.random() ** 0.6
        x, y = q * math.cos(a), q * math.sin(a)
        hh, be = h * g.uniform(0.55, 1.1), g.uniform(0.10, 0.55)
        d, e = (math.cos(a + g.uniform(-.7, .7)), math.sin(a + g.uniform(-.7, .7))), g.uniform(0, 3.14)
        k0 = len(V)
        for j in range(5):
            t = j / 4
            z, o = hh * t * (1 - 0.22 * be * t), be * hh * t * t
            ww = w * (1 - t ** 1.6) + 0.0006
            V += [(x + d[0] * o - ww * math.cos(e), y + d[1] * o - ww * math.sin(e), z), (x + d[0] * o + ww * math.cos(e), y + d[1] * o + ww * math.sin(e), z)]
            H += [t, t]
        F += [(k0 + 2 * j, k0 + 2 * j + 1, k0 + 2 * j + 3, k0 + 2 * j + 2) for j in range(4)]
    o = mesh(name, V, F, mat or grassmat())
    o.data.attributes.new("h", "FLOAT", "POINT").data.foreach_set("value", np.array(H, np.float32))
    o.location = (0, 0, -60)
    return o


def acacia(loc, s=1.0, seed=1, parent=None, green=((0.20, 0.30, 0.09), (0.42, 0.50, 0.18))):
    """umbrella thorn tree, about 6 m high"""
    r = empty(loc, "Acacia", parent)
    r.scale, r.rotation_euler = (s,) * 3, (0, 0, seed * 1.7)
    g = random.Random(seed)
    bark = kit3.noise_mat("AcBark", (0.24, 0.17, 0.11), (0.40, 0.30, 0.21), 6, 0.95, 0.1, 0.8, 18, dist=0.05)
    tube([(0, 0, 0), (0.06, 0.02, 0.9), (0.16, -0.03, 1.9), (0.10, 0.02, 2.6)], 0.15, bark, r, 10)
    lf = kit3.noise_mat(f"AcLf{green}", green[0], green[1], 1.4, 0.85, 0.15)
    C = []
    n = 7
    for i in range(n):
        a = 2 * math.pi * i / n + g.uniform(-0.3, 0.3)
        R_, z = g.uniform(1.5, 2.9), g.uniform(4.7, 5.4)
        x, y = R_ * math.cos(a), R_ * math.sin(a)
        tube([(0.10, 0.02, 2.5), (0.10 + 0.35 * x, 0.35 * y, 3.5), (0.10 + 0.72 * x, 0.72 * y, z - 0.75), (x, y, z - 0.1)], 0.055, bark, r, 7)
        C.append((x, y, z, g.uniform(1.15, 1.65), g.uniform(0.26, 0.40)))
    C.append((0.1, 0, 5.5, 1.7, 0.40))
    V, F = [], []
    for x, y, z, a_, h in C:
        for k in range(620):
            a, u = g.uniform(0, 6.283), g.uniform(-0.45, 1)
            q = math.sqrt(max(0, 1 - u * u)) * g.random() ** 0.35
            c = Vector((x + a_ * q * math.cos(a), y + a_ * q * math.sin(a), z + h * u * g.uniform(0.7, 1.1)))
            nn = Vector((g.uniform(-.6, .6), g.uniform(-.6, .6), 1)).normalized()
            t = nn.orthogonal().normalized()
            b = nn.cross(t)
            an = g.uniform(0, 6.28)
            t, b = t * math.cos(an) + b * math.sin(an), b * math.cos(an) - t * math.sin(an)
            w = g.uniform(0.07, 0.15)
            i = len(V)
            V += [c + t * w, c + b * w * 0.5, c - t * w, c - b * w * 0.5]
            F.append((i, i + 1, i + 2, i + 3))
    mesh("AcLeaves", V, F, lf, parent=r, smooth=False)
    return r


def savanna(loc=(0, 0, 0), R_=90.0, n=7000, clear=(), seed=1, trees=((-9, 16, 1.0), (11, 24, 1.15), (-22, 38, 1.2), (26, 46, 1.3), (4, 60, 1.3), (-44, 70, 1.5), (40, 84, 1.5)), front=-14, tall=1.0, mountain=True, gmat=None, half=30, lush=False):
    """golden grass land over the white floor; clear = [(x, y, r)] stays short"""
    g = np.random.default_rng(seed)
    m = kit3.noise_mat("SavG" + str(lush), (0.58, 0.44, 0.22) if not lush else (0.34, 0.44, 0.16), (0.74, 0.60, 0.34) if not lush else (0.52, 0.60, 0.26), 0.35, 0.95, 0.1, 0.5, 9, dist=0.04)
    e = empty(loc, "Savanna")
    cyl(R_ * 3.2, 0.03, (0, 20, 0.017), m, n=96, parent=e)
    P, S_ = [], []
    while len(P) < n:
        y = front + (R_ * 0.75 - front) * g.random() ** 2.1
        x = g.normal(0, 0.5) * (half * 0.5 + 0.55 * (y - front))
        k = 1.0
        for cx, cy, r in clear:
            d = math.hypot(x - cx, y - cy)
            if d < r:
                k = 0.0 if d < 0.8 * r else min(k, 0.55)
        if k == 0:
            continue
        P.append((loc[0] + x, loc[1] + y, loc[2] + 0.02))
        S_.append(k * tall * g.uniform(0.55, 1.25) * (1 + 0.012 * max(0, y)))
    P, S_ = np.array(P), np.array(S_)
    w = g.integers(0, 3, len(P))
    for i in range(3):
        x6.scatter(tuft(f"Tuft{i}{seed}", 20, 0.40, 0.14, seed * 5 + i, gmat), P[w == i], S_[w == i], name=f"Grass{i}", seed=seed + i)
    for i, (x, y, s) in enumerate(trees):
        acacia((loc[0] + x, loc[1] + y, loc[2]), s, seed + i)
    if mountain:
        peak((loc[0] - 60, loc[1] + 420, loc[2] - 4), 260, 78)
    return e


def peak(loc, r, h, seed=4):
    """far mountain with a little snow, already pale from the air in between"""
    n, k = 120, 40
    V, F, C = [], [], []
    for i in range(k + 1):
        t = i / k
        for j in range(n):
            a = 2 * math.pi * j / n
            ro = 0.5 + 0.5 * math.sin(a * 5 + seed) * math.sin(a * 11 + 2 * seed) + 0.35 * math.sin(a * 23 + seed)
            z = h * (1 - t) ** 1.55 * (1 - 0.10 * ro * (t < 0.9)) + (h * 0.05 * math.sin(a * 7) * (t < 0.12))
            q = r * t * (1 + 0.10 * ro * t)
            V.append((q * math.cos(a), q * math.sin(a), z))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n))
            C.append(1 if (1 - i / k) ** 1.55 + 0.05 * math.sin(j * 1.9) + 0.04 * math.sin(j * 0.77) > 0.74 else 0)
    o = mesh("Peak", V, F, None, loc, True, mats=[kit3.emit("PeakA", (0.66, 0.74, 0.84), 1.0), kit3.emit("PeakB", (0.90, 0.94, 0.98), 1.0)], idx=C)
    o.visible_shadow = False
    return o


# ------------------------------------------------------------------ rangers
def shades(p, col=(0.02, 0.02, 0.025)):
    c, eL = p.hc()
    m = mat6("ShadeL", col, 0.08, 0.9, coat=1.0)
    y = c[1] - 0.113
    for s in (-1, 1):
        p.blobs([((s * eL[0], y + 0.004, eL[2] - 0.003), (0.0275, 0.0085, 0.0215), 0)], "head", m, "shade", 22)
        p.blobs([((s * (eL[0] + 0.040 - 0.001 * i), y + 0.012 + 0.012 * i, eL[2] + 0.006), (0.005, 0.010, 0.0035), 0) for i in range(8)], "head", m, "temple", 8)
    p.blobs([((0, y - 0.001, eL[2] + 0.005), (0.014, 0.004, 0.004), 0)], "head", m, "bridge", 10)
    return p


def rifle(parent=None, s=1.0, name="Rifle"):
    """plain service rifle; grip at the origin, barrel along +x, top +z"""
    e = empty((0, 0, 0), name, parent)
    e.scale = (s,) * 3
    st, wd, bl = mat6("RfS", (0.10, 0.105, 0.115), 0.35, 0.6), mat6("RfW", (0.34, 0.19, 0.09), 0.45, 0.4, coat=0.3), mat6("RfB", (0.05, 0.05, 0.055), 0.4, 0.5)
    box((0.30, 0.036, 0.070), (0.10, 0, 0.055), st, 0.008, parent=e)                    # receiver
    box((0.20, 0.030, 0.016), (0.09, 0, 0.097), st, 0.006, parent=e)
    box((0.040, 0.030, 0.105), (-0.012, 0, -0.018), bl, 0.008, (0, 16, 0), e)            # grip
    box((0.27, 0.036, 0.052), (-0.185, 0, 0.045), wd, 0.012, (0, 5, 0), e)               # stock
    box((0.030, 0.038, 0.120), (-0.325, 0, 0.030), wd, 0.010, parent=e)
    box((0.055, 0.028, 0.155), (0.130, 0, -0.045), bl, 0.008, (0, -12, 0), e)            # magazine
    box((0.20, 0.042, 0.050), (0.345, 0, 0.055), wd, 0.012, parent=e)                    # fore-end
    cyl(0.0095, 0.34, (0.55, 0, 0.060), st, (0, 90, 0), e, 12)
    cyl(0.007, 0.24, (0.42, 0, 0.088), st, (0, 90, 0), e, 10)
    cyl(0.0135, 0.05, (0.715, 0, 0.060), bl, (0, 90, 0), e, 12)
    box((0.008, 0.006, 0.040), (0.665, 0, 0.088), st, 0.001, parent=e)
    return e


PORT = ((0.155, 0.285, 1.055), (-0.145, 0.345, 1.285))                       # right hand on the grip, left hand on the fore-end (own frame, x to the right)
LOWR = ((0.215, 0.265, 0.965), (-0.085, 0.330, 0.820))


def soldier(p, N, at, face, seq, look=None, start=2.0, rz=None):
    """stands with a rifle in both hands; seq = [(frame, 'low' | 'port')]; at = (x, y, z)"""
    F = [f for f, _ in seq]
    Q = [PORT if k == "port" else LOWR for _, k in seq]

    def hands(f):
        i = max(0, sum(f >= a for a in F) - 1)
        if i + 1 < len(F) and f > F[i + 1] - 7:
            u = ease((f - F[i + 1] + 7) / 7, "s")
            return [Vector(Q[i][j]).lerp(Vector(Q[i + 1][j]), u) for j in (0, 1)]
        return [Vector(Q[i][j]) for j in (0, 1)]
    K = sorted({1} | {max(1, a - 7 + j) for a in F for j in range(8)})
    R = [(f, (tuple(hands(f)[0]), 1.0, (-0.25, 0.85, 0.45), (-1.0, -0.2, 0.0))) for f in K]
    L = [(f, (tuple(v if i else -v for i, v in enumerate(hands(f)[1])), 1.0, (-0.75, 0.55, 0.30), (-0.25, -0.1, 1.0))) for f in K]
    perform(p, N, [(0, "77_02", start, 1, face)], at, look, R=R, L=L, wob=0.0)
    g = rifle()
    a = math.radians(face)
    ax, fw = Vector((-math.cos(a), -math.sin(a), 0)), Vector((math.sin(a), -math.cos(a), 0))
    fs = list(range(0, N + 3))
    P, O = [], []
    g.rotation_mode = "QUATERNION"
    for f in fs:
        h = [Vector(at) + ax * v[0] + fw * v[1] + Vector((0, 0, v[2])) for v in hands(f)]
        d = (h[1] - h[0]).normalized()
        side = fw.cross(d).normalized()
        up = d.cross(side).normalized()
        up = -up if up.z < 0 and abs(d.z) < 0.9 else up
        yy = up.cross(d)
        from mathutils import Matrix
        M_ = Matrix((d, yy, up)).transposed()
        O.append(tuple(M_.to_quaternion()))
        P.append(tuple(h[0] + fw * 0.055 - d * 0.02))
    x6.curves(g, "location", fs, P)
    x6.curves(g, "rotation_quaternion", fs, O)
    return g


def ranger6(name, seed=0, hat="beret", glasses=True, skin="dark"):
    lk = [dict(nose=0.5, jaw=0.6, chin=0.4, cheeks=0.2), dict(nose=0.2, jaw=0.2, cheeks=0.9, lip=0.5), dict(nose=0.8, jaw=0.9, chin=0.7, brow=0.5), dict(nose=0.1, jaw=0.4, chin=0.2, cheeks=0.5)][seed % 4]
    lk.pop("lip", None)
    p = pr4.guy(name, "gardener", lk, top=("long", (0.27, 0.33, 0.18)), pants=(0.20, 0.25, 0.14), hat=None, hair=(0.03, 0.025, 0.02), hair_style="short", skin=skin if isinstance(skin, str) else tuple(skin), fingers=0.85, shoes=((0.05, 0.045, 0.04), (0.03, 0.03, 0.03)))
    if hat == "beret":
        k5.hat(p, "beret", (0.10, 0.28, 0.13), None)
    elif hat == "hat":
        pr4.rangerhat(p, (0.42, 0.40, 0.24))
    if glasses:
        shades(p)
    return p


# ------------------------------------------------------------------ signs
def sexsign(kind, loc, s=1.0, col=None, parent=None):
    """male or female sign, about 1.6 s high"""
    e = empty(loc, "Sex", parent)
    m = mat6("SexF", col or (0.93, 0.22, 0.48), 0.35, 0.5, coat=0.4) if kind == "f" else mat6("SexM", col or (0.16, 0.46, 0.92), 0.35, 0.5, coat=0.4)
    torus(0.40, 0.095, (0, 0, 1.15), m, (90, 0, 0), e)
    if kind == "f":
        cyl(0.09, 0.72, (0, 0, 0.42), m, parent=e, n=24, bevel=0.02)
        cyl(0.09, 0.56, (0, 0, 0.36), m, (0, 90, 0), e, 24, bevel=0.02)
    else:
        d = Vector((1, 0, 1)).normalized()
        a, b = Vector((0, 0, 1.15)) + d * 0.42, Vector((0, 0, 1.15)) + d * 1.02
        tube([tuple(a), tuple(b)], 0.09, m, e, 16)
        tube([(b.x - 0.42, 0, b.z), (b.x, 0, b.z)], 0.09, m, e, 16)
        tube([(b.x, 0, b.z - 0.42), (b.x, 0, b.z)], 0.09, m, e, 16)
        sphere(0.09, tuple(b), m, e, 16)
        for v in ((b.x - 0.42, 0, b.z), (b.x, 0, b.z - 0.42)):
            sphere(0.09, v, m, e, 16)
    e.scale = (s,) * 3
    return e


def rhdrive(o, N, turn=0.35, sp=0.05, ph=0.0, ears=0.8, down=None, seed=1):
    """quiet life: the head swings, ears flick, the tail moves, it breathes"""
    k = o.data.shape_keys.key_blocks
    g = random.Random(seed)
    fs = list(range(0, N + 3))
    fl = [(g.uniform(0, N), g.choice(("earL", "earR"))) for _ in range(2 + N // 40)]
    D = {n: [0.0] * len(fs) for n in ("turn", "turnR", "down", "earL", "earR", "tail", "breath")}
    for i, f in enumerate(fs):
        t = turn(f) if callable(turn) else turn * math.sin(f * sp + ph)
        D["turn"][i], D["turnR"][i] = max(0.0, t), max(0.0, -t)
        D["down"][i] = (down(f) if callable(down) else (down or 0.0))
        D["tail"][i] = 0.7 * math.sin(f * 0.16 + ph * 3) * (0.5 + 0.5 * math.sin(f * 0.037 + ph))
        D["breath"][i] = 0.5 + 0.5 * math.sin(f * 0.11 + ph)
        for a, n in fl:
            u = (f - a) / 8
            if 0 < u < 1:
                D[n][i] = max(D[n][i], ears * math.sin(math.pi * u))
    for n, v in D.items():
        x6.curves(k[n], "value", fs, v)
    return o


# ------------------------------------------------------------------ phone, bubbles, hearts, scales
def phone6(loc, h, img, parent=None, glow=0.8):
    from kit3 import extrude, img_mat, rrect
    e = empty(loc, "Phone6", parent)
    w = h * 0.488

    def rr(a, b, r):
        P = [(x, y + h / 2) for x, y in rrect(a, b, r, 10)]
        return P[::-1] if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])) < 0 else P
    extrude(rr(w, h, 0.075 * h), 0.055 * h, (0, 0.0275 * h, 0), mat6("PhB6", (0.045, 0.045, 0.055), 0.25, 0.6, coat=0.6), (90, 0, 0), e, 0.008 * h)
    ww, hh = w * 0.93, h * 0.965
    Q = rr(ww, hh, 0.060 * h)
    m = img_mat("PhS6" + img, f"{p6.x6.R}/assets/tex6/{img}", 0.25, 0.3, emission=glow)
    mesh("Scr6", [(x, y, 0) for x, y in Q], [tuple(range(len(Q)))], m, (0, -0.0290 * h, 0), False, e, uv=[(x / ww + 0.5, (y - h / 2) / hh + 0.5) for x, y in Q], rot=(90, 0, 0))
    return e


def bubble(lines, loc, h=0.24, mat=None, tm=None, parent=None, tail=-1, name="Bub", pad=0.9):
    """speech bubble standing in space, with solid letters; loc = lower corner on the side of the tail"""
    from kit3 import extrude, rrect
    e = empty(loc, name, parent)
    T_ = []
    wm = 0
    for i, s in enumerate(lines):
        o = say(s, (0, 0, 0), h, tm or ink(), depth=0.012, parent=e)
        bpy.context.view_layer.update()
        xs = [v[0] * o.scale.x for v in o.bound_box]
        T_.append((o, xs))
        wm = max(wm, max(xs) - min(xs))
    lh = h * 1.55
    W_, H_ = wm + 2 * pad * h, lh * len(lines) + 1.15 * h
    sg = 1 if tail < 0 else -1
    P = [(x + sg * W_ / 2, y + H_ / 2) for x, y in rrect(W_, H_, min(0.9 * h, H_ * 0.4), 10)]
    if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    m = mat or mat6("BubW", (0.97, 0.97, 0.98), 0.4, 0.4)
    extrude(P, 0.07, (0, 0.05, 0), m, (90, 0, 0), e, 0.014)
    q = [(sg * 0.25 * h, 0.95 * h), (-sg * 0.75 * h, 0.05 * h), (sg * 1.3 * h, 0.12 * h)]
    if sum(p[0] * r[1] - r[0] * p[1] for p, r in zip(q, q[1:] + q[:1])) < 0:
        q = q[::-1]
    extrude(q, 0.05, (0, 0.04, 0), m, (90, 0, 0), e, 0.006)
    for i, (o, xs) in enumerate(T_):
        o.location = (sg * W_ / 2 - (max(xs) + min(xs)) / 2, -0.035, H_ - 0.95 * h - h * 0.62 - lh * i)
    e["w"], e["h"] = W_, H_
    return e


def heart6(loc=(0, 0, 0), s=0.3, col=(0.93, 0.12, 0.24), parent=None):
    from kit3 import extrude
    P = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        P.append((s * 16 * math.sin(t) ** 3 / 32, s * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 32))
    P = P[::-1]
    return extrude(P, 0.22 * s, loc, mat6(f"Heart{col}", col, 0.25, 0.5, coat=0.6), (90, 0, 0), parent, 0.05 * s)


def ruler6(loc, ft=7, unit=0.3048, w=0.34, parent=None, k=1.0):
    """standing measuring rod marked in feet"""
    e = empty(loc, "Ruler", parent)
    u = unit * k
    box((w, 0.05, u * ft + 0.05), (0, 0, (u * ft + 0.05) / 2), mat6("RulY", (0.98, 0.78, 0.14), 0.45, 0.4, coat=0.2), 0.012, parent=e)
    for i in range(1, ft * 4 + 1):
        z = u * i / 4
        b = i % 4 == 0
        box((w * (0.42 if b else 0.24), 0.006, 0.012 if b else 0.007), (-w / 2 + w * (0.21 if b else 0.12), -0.027, z), ink(), 0, parent=e)
        if b and i // 4 < ft:
            say(str(i // 4), (w * 0.20, -0.029, z - 0.055), 0.11, ink(), depth=0.004, parent=e)
    return e


def scale6(loc, seq, w=3.4, d=2.2, parent=None, top=8000, N=60):
    """platform scales with a big round dial; seq = [(frame, pounds)]; returns (root, platform)"""
    e = empty(loc, "Scale", parent)
    st, dk = mat6("ScB", (0.15, 0.42, 0.78), 0.4, 0.5, coat=0.4), mat6("ScD", (0.16, 0.17, 0.19), 0.5)
    box((w, d, 0.12), (0, 0, 0.06), dk, 0.02, parent=e)
    pl = empty((0, 0, 0), "Plate", e)
    box((w - 0.1, d - 0.1, 0.12), (0, 0, 0.22), st, 0.025, parent=pl)
    x = w / 2 + 0.34
    cyl(0.09, 1.85, (x, 0, 0.92), dk, parent=e, n=24)
    box((0.7, 0.6, 0.12), (x, 0, 0.06), dk, 0.02, parent=e)
    cyl(0.62, 0.20, (x, 0, 2.30), st, (90, 0, 0), e, 64, bevel=0.03)
    cyl(0.54, 0.02, (x, -0.10, 2.30), mat6("ScW", (0.97, 0.97, 0.96), 0.4), (90, 0, 0), e, 64)
    for i in range(0, 41):
        a = math.radians(-140 + 280 * i / 40)
        b = i % 5 == 0
        r0 = 0.40 if b else 0.455
        q = box((0.016 if b else 0.008, 0.006, 0.50 - r0), (x + math.sin(a) * (r0 + 0.50) / 2, -0.113, 2.30 + math.cos(a) * (r0 + 0.50) / 2), ink(), 0, parent=e)
        q.rotation_euler = (0, a, 0)
        if b:
            say(str(i // 5), (x + math.sin(a) * 0.32, -0.113, 2.30 + math.cos(a) * 0.32 - 0.04), 0.075, ink(), depth=0.004, parent=e)
    say("x1000 lb", (x, -0.113, 2.02), 0.060, ink(), depth=0.004, parent=e)
    nd = empty((x, -0.125, 2.30), "Needle", e)
    box((0.024, 0.010, 0.42), (0, 0, 0.17), mat6("NdR", (0.88, 0.07, 0.07), 0.4), 0.002, parent=nd)
    cyl(0.045, 0.02, (0, 0, 0), dk, (90, 0, 0), nd, 20)
    F = [a for a, _ in seq]
    vals, v, u = [], 0.0, 0.0
    fs = list(range(0, N + 3))
    for f in fs:                                                               # the needle overshoots and settles
        t = next((b for a, b in reversed(seq) if f >= a), seq[0][1])
        for _ in range(4):
            u += (42.0 * (t - v) - 5.0 * u) / 120
            v += u / 120 * 4
        vals.append((0, math.radians(-140 + 280 * max(0, min(1.1 * top, v)) / top), 0))
    x6.curves(nd, "rotation_euler", fs, vals)
    del F
    return e, pl


# ------------------------------------------------------------------ cells, cold tanks, curtain
def swimmer(loc=(0, 0, 0), s=1.0, N=60, seed=1, parent=None, face=True, col=(0.90, 0.95, 1.0), wag=True):
    """a cartoon sperm cell: head along +x, about 1 long"""
    e = empty(loc, "Swim", parent)
    e.scale = (s,) * 3
    m = mat6(f"Swm{col}", col, 0.3, 0.5, coat=0.5)
    o = sphere(0.17, (0, 0, 0), m, e, 32)
    o.scale = (1.35, 1.0, 0.92)
    n, k = 26, 8
    V = []
    R_ = lambda t: 0.050 * (1 - t) ** 0.8 + 0.006                             # noqa: E731

    def ring(ph, amp):
        W_ = []
        for i in range(n + 1):
            t = i / n
            x, z = -0.16 - 0.95 * t, amp * (0.25 + t) * math.sin(2 * math.pi * (1.35 * t - ph))
            for j in range(k):
                a = 2 * math.pi * j / k
                W_.append((x, R_(t) * math.cos(a), z + R_(t) * math.sin(a)))
        return W_
    V = ring(0, 0.0)
    F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n) for j in range(k)]
    t_ = mesh("Tail", V, F, m, parent=e)
    t_.shape_key_add(name="Basis")
    for q in range(4):
        kb = t_.shape_key_add(name=f"w{q}")
        kb.data.foreach_set("co", np.array(ring(q / 4, 0.13), np.float32).ravel())
        if wag:
            x6.curves(kb, "value", list(range(0, N + 3)), [max(0.0, math.cos(2 * math.pi * (f / 11 + seed * 0.37 - q / 4))) for f in range(0, N + 3)])
        else:
            kb.value = 1.0 if q == seed % 4 else 0.0
    if face:
        w, b = mat6("EyeW6", (0.98, 0.98, 0.98), 0.2, 0.6), mat6("EyeB6", (0.02, 0.02, 0.025), 0.1, 0.8)
        for sz in (-1, 1):
            sphere(0.050, (0.12 + 0.01, -0.125, 0.045 + 0.0 * sz + 0.055 * (sz > 0) - 0.02), w, e, 18).location.x += 0.05 * sz
            sphere(0.024, (0.135, -0.168, 0.030 + 0.055 * (sz > 0)), b, e, 14).location.x += 0.05 * sz
    return e


def icecube(loc=(0, 0, 0), s=1.0, parent=None):
    """clear ice: a camera-cheap shell (no refraction) with a white rim and a few cracks"""
    o = box((s, s, s), loc, glass6("Ice6", (0.90, 0.965, 1.0), (0.66, 0.84, 0.98), 2.4, 0.5), 0.10 * s, parent=parent)
    return o


def cell(loc=(0, 0, 0), r=0.12, n=8, seed=1, parent=None, glow=0.5, N=None):
    """embryo: clear ball with a handful of round cells in it"""
    e = empty(loc, "Cell", parent)
    sphere(r, (0, 0, 0), glass6("CellG", (1.0, 0.95, 0.90), (1.0, 0.72, 0.52), 2.0, 0.5), e, 40)
    m = bpy.data.materials.get("CellM")
    if m is None:
        m = mat6("CellM", (1.0, 0.66, 0.46), 0.4, 0.4)
        b = next(q for q in m.node_tree.nodes if q.type == "BSDF_PRINCIPLED")
        b.inputs["Emission Color"].default_value = (*kit3.srgb((1.0, 0.50, 0.28)), 1)
        b.inputs["Emission Strength"].default_value = glow
    g = random.Random(seed)
    P = [Vector((g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(-1, 1))) for _ in range(n)]
    q = r * (0.60 if n <= 2 else 0.50 if n <= 4 else 0.40)
    for _ in range(60):                                                        # push the little balls apart inside the big one
        for i in range(n):
            f = Vector((0, 0, 0))
            for j in range(n):
                if i != j:
                    d = P[i] - P[j]
                    if d.length < 1e-4:
                        d = Vector((0.01 * i, 0.02, 0.01))
                    f += d.normalized() * max(0.0, 2 * q - d.length * r * 0.5) * 2
            P[i] += f
            if P[i].length > (r - q) / (r * 0.5):
                P[i] = P[i].normalized() * (r - q) / (r * 0.5)
    for p in P:
        sphere(q, tuple(p * r * 0.5), m, e, 20)
    return e


def steelm():
    return kit3.flat_mat("Steel6", (0.74, 0.76, 0.79), 0.30, 0.5, metal=0.9) if not bpy.data.materials.get("Steel6") else bpy.data.materials["Steel6"]


def dewar(loc=(0, 0, 0), s=1.0, parent=None, label=True):
    """storage tank for liquid nitrogen, 1.35 high at s = 1, open neck on top; returns (root, lid)"""
    e = empty(loc, "Dewar", parent)
    e.scale = (s,) * 3
    st, dk, bl = steelm(), mat6("DwD", (0.15, 0.16, 0.18), 0.5), mat6("DwB", (0.10, 0.36, 0.72), 0.4, 0.5, coat=0.4)
    kit3.lathe([(0.001, 0.10), (0.50, 0.10), (0.56, 0.16), (0.56, 0.86), (0.53, 0.98), (0.42, 1.08), (0.27, 1.13), (0.25, 1.16), (0.25, 1.26), (0.275, 1.27), (0.275, 1.30), (0.235, 1.30), (0.225, 1.25), (0.225, 0.55), (0.001, 0.55)], (0, 0, 0), st, (0, 0, 0), e, 72)
    kit3.lathe([(0.565, 0.40), (0.567, 0.41), (0.567, 0.62), (0.565, 0.63)], (0, 0, 0), bl, (0, 0, 0), e, 72)
    for i in range(5):
        a = 2 * math.pi * i / 5
        cyl(0.05, 0.05, (0.42 * math.cos(a), 0.42 * math.sin(a), 0.05), dk, (90, 0, math.degrees(a)), e, 16)
    for sx in (-1, 1):
        tube([(sx * 0.40, 0, 1.06), (sx * 0.47, 0, 1.18), (sx * 0.47, 0.0, 1.24), (sx * 0.34, 0, 1.22)], 0.022, dk, e, 10)
    if label:
        say("-196", (0, -0.575, 0.45), 0.12, mat6("DwW", (0.97, 0.97, 0.97), 0.5), depth=0.012, parent=e)
    lid = empty((0, 0, 1.30), "Lid", e)
    cyl(0.285, 0.07, (0, 0, 0.035), dk, parent=lid, n=48, bevel=0.015)
    cyl(0.215, 0.26, (0, 0, -0.13), mat6("DwF", (0.88, 0.89, 0.90), 0.8), parent=lid, n=40)
    tube([(-0.10, 0, 0.07), (-0.09, 0, 0.14), (0.09, 0, 0.14), (0.10, 0, 0.07)], 0.018, dk, lid, 10)
    return e, lid


def thermos6(loc=(0, 0, 0), s=1.0, parent=None, col=(0.10, 0.42, 0.34)):
    """classic flask with a cup on top, 1.0 high at s = 1; returns (root, cup, stopper)"""
    e = empty(loc, "Thermos", parent)
    e.scale = (s,) * 3
    st, bd, dk = steelm(), mat6("ThB", col, 0.30, 0.5, coat=0.6), mat6("ThD", (0.10, 0.10, 0.11), 0.5)
    kit3.lathe([(0.001, 0.0), (0.150, 0.0), (0.158, 0.008), (0.158, 0.06)], (0, 0, 0), st, (0, 0, 0), e, 64)
    kit3.lathe([(0.158, 0.06), (0.162, 0.064), (0.162, 0.640), (0.158, 0.645)], (0, 0, 0), bd, (0, 0, 0), e, 64)
    kit3.lathe([(0.158, 0.645), (0.157, 0.68), (0.135, 0.735), (0.112, 0.755), (0.108, 0.80), (0.096, 0.80), (0.092, 0.75), (0.092, 0.12), (0.001, 0.12)], (0, 0, 0), st, (0, 0, 0), e, 64)
    for z in (0.085, 0.615):
        kit3.lathe([(0.1625, z), (0.1645, z + 0.004), (0.1645, z + 0.014), (0.1625, z + 0.018)], (0, 0, 0), st, (0, 0, 0), e, 64)
    tube([(0.155, 0, 0.56), (0.235, 0, 0.55), (0.250, 0, 0.50), (0.250, 0, 0.26), (0.235, 0, 0.21), (0.155, 0, 0.20)], 0.017, dk, e, 12)
    sp = empty((0, 0, 0.80), "Stop", e)
    cyl(0.090, 0.10, (0, 0, -0.035), dk, parent=sp, n=40, bevel=0.01)
    cyl(0.098, 0.03, (0, 0, 0.022), dk, parent=sp, n=40, bevel=0.008)
    cup = empty((0, 0, 0.735), "Cup", e)
    kit3.lathe([(0.140, 0.0), (0.146, 0.004), (0.140, 0.20), (0.120, 0.262), (0.110, 0.268), (0.001, 0.268)], (0, 0, 0), st, (0, 0, 0), cup, 64)
    kit3.lathe([(0.001, 0.255), (0.108, 0.255), (0.130, 0.19), (0.136, 0.0), (0.140, 0.0)], (0, 0, 0), st, (0, 0, 0), cup, 64)
    return e, cup, sp


def vapor(at, f0, f1, N, rate=1.2, s=0.28, spread=0.5, drop=True, life=34, seed=1, up=0.35, alpha=0.5, rim=0.22):
    """cold fog that wells up over a rim, runs over it and sinks"""
    dust((0, 0, -80), -200, 1, 0.1, 0.1, life=2)                               # makes mesh and material
    me = bpy.data.meshes.get("FogMe")
    if me is None:
        me = bpy.data.meshes["PuffMe"].copy()
        me.name = "FogMe"
        m = bpy.data.materials["Dust6"].copy()
        m.name = "Fog6"
        nt = m.node_tree
        d = next(q for q in nt.nodes if q.type == "BSDF_DIFFUSE")
        d.inputs[0].default_value = (0.95, 0.97, 1.0, 1)
        to = d.outputs[0].links[0].to_socket
        em, mx = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeMixShader")
        em.inputs[0].default_value, em.inputs[1].default_value = (*kit3.srgb((0.90, 0.95, 1.0)), 1), 0.95
        mx.inputs[0].default_value = 0.62
        nt.links.new(d.outputs[0], mx.inputs[1])
        nt.links.new(em.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], to)
        me.materials.clear()
        me.materials.append(m)
    g = random.Random(seed)
    n = int((f1 - f0) * rate)
    u = np.linspace(0, 1, life + 1)
    for i in range(n):
        o = x6.link(bpy.data.objects.new("Vap", me))
        o.visible_shadow = False
        a, b = g.uniform(0, 6.283), f0 + (f1 - f0) * (i + g.random()) / n
        q, e = rim + spread * g.uniform(0.3, 1.0), s * g.uniform(0.6, 1.3)
        fs = np.arange(0, life + 1) + round(b)
        rr = rim * 0.3 + (q - rim * 0.3) * (1 - (1 - u) ** 2)
        z = up * np.sin(np.minimum(1, u * 2.2) * math.pi / 2) * g.uniform(0.3, 1.0) - (0.95 * np.maximum(0, u - 0.28) ** 1.6 if drop else -0.7 * u ** 1.3)
        sz = e * (0.25 + 0.75 * u ** 0.6)
        x6.curves(o, "location", fs, np.stack([at[0] + rr * np.cos(a + 0.6 * u), at[1] + rr * np.sin(a + 0.6 * u), at[2] + z], 1))
        x6.curves(o, "scale", fs, np.stack([sz, sz, sz * 0.7], 1))
        x6.curves(o, "color", fs, np.stack([u * 0 + 1, u * 0 + 1, u * 0 + 1, alpha * np.sin(math.pi * np.minimum(1, u * 1.02 + 0.02)) ** 0.8], 1))
        p6.vis(o, round(b), round(b) + life)


def curtain(loc, w, h, seq, N, parent=None, col=(0.60, 0.03, 0.05), folds=9):
    """red stage curtain in two halves; seq = [(frame, 0 open .. 1 closed)]; returns the root"""
    e = empty(loc, "Curtain", parent)
    m = mat6("CurtR", col, 0.75, 0.3, sheen=0.5) if "sheen" in kit3.flat_mat.__code__.co_varnames else mat6("CurtR", col, 0.75, 0.3)
    n, k = 150, 22

    def half(c):
        """c = share of the half width it covers"""
        V = []
        for j in range(k + 1):
            v = j / k
            for i in range(n + 1):
                u = i / n
                pinch = 1.0
                x = u * (w / 2) * c * pinch
                d = 0.10 + 0.20 * (1 - c)
                y = d * math.sin(u * folds * 2 * math.pi + 0.5 * math.sin(v * 3)) + 0.03 * math.sin(u * 31 + v * 2)
                V.append((x - w / 2, y, h * (1 - v)))
        return V
    F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(k) for i in range(n)]
    for sx in (1, -1):
        A, B = np.array(half(1.02)), np.array(half(0.16))
        A[:, 0] *= sx
        B[:, 0] *= sx
        o = mesh("CurtH", [tuple(p) for p in A], F if sx > 0 else [q[::-1] for q in F], m, parent=e)
        o.shape_key_add(name="Basis")
        kb = o.shape_key_add(name="open")
        kb.data.foreach_set("co", B.astype(np.float32).ravel())
        mid = o.shape_key_add(name="lag")                                      # the hem follows a little later than the top
        C = A.copy()
        t = (1 - A[:, 2] / h) ** 1.5
        C[:, 0] += -sx * 0.0 + np.sign(A[:, 0]) * -0.35 * t
        mid.data.foreach_set("co", C.astype(np.float32).ravel())
        fs = list(range(0, N + 3))

        def c_(f):
            r = seq[0][1]
            for (a, x), (b, y) in zip(seq, seq[1:]):
                if f >= b:
                    r = y
                elif f > a:
                    return x + (y - x) * ease((f - a) / (b - a))
            return r
        v = [1 - c_(f) for f in fs]
        x6.curves(kb, "value", fs, v)
        x6.curves(mid, "value", fs, [(-9.0) * (v[min(len(v) - 1, i + 1)] - v[max(0, i - 1)]) / 2 for i in range(len(v))])
        mid.slider_min, mid.slider_max = -2, 2
    cyl(0.07, w + 0.6, (0, 0, h + 0.02), goldm(), (0, 90, 0), e, 20)
    V, F = [], []                                                              # valance
    for j in range(3):
        for i in range(161):
            u = i / 160
            V.append((w * (u - 0.5) * 1.03, -0.22 + 0.07 * math.sin(u * 60), h + 0.10 - (0.35 + 0.16 * abs(math.sin(u * math.pi * 6))) * j))
    F = [(j * 161 + i, (j + 1) * 161 + i, (j + 1) * 161 + i + 1, j * 161 + i + 1) for j in range(2) for i in range(160)]
    mesh("Val", V, F, m, parent=e)
    return e
