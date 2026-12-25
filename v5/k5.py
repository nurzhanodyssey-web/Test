"""3D kit of video 5: people of ten stories (hats, uniforms, gestures) and their sets. Scenes: v5/scenes/?_*.py"""
import os as _os
import sys as _sys

_R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path[:0] = [p for p in (_os.path.join(_R, "v5"), _os.path.join(_R, "v4", "scenes"), _os.path.join(_R, "v4"), _os.path.join(_R, "v3")) if p not in _sys.path]
from lad5 import *  # noqa: E402,F401,F403
from lad5 import _mat  # noqa: E402,F401
from pr5 import sea, cruiser, rowboat, hullshape, rock, funnel_smoke, earth, bed, lantern, blackboard, wake, confetti, pic  # noqa: E402,F401
from q_petrov import sit, redphone  # noqa: E402,F401
import cast as CA  # noqa: E402
import town  # noqa: E402
from town import tenement, Acc, tf, stall, blob_tree, palm4, cobble_mat, board_mat, stone_mat  # noqa: E402,F401

_sea4 = sea


def sea(*a, near=10.0, far=70.0, keep=0.05, **k):  # noqa: F811
    """the sea of video 4 with calmer waves far away: steep far waves mirror the ground below the horizon and give black dots"""
    o = _sea4(*a, **k)
    S["look_sea"] = 18.0                                                    # and post3 cleans what is left beyond this distance
    nt = o.active_material.node_tree
    bp = next(n for n in nt.nodes if n.type == "BUMP")
    if not bp.inputs["Strength"].is_linked:
        cd, mr = nt.nodes.new("ShaderNodeCameraData"), nt.nodes.new("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHERSTEP"
        b = bp.inputs["Strength"].default_value
        for i, v in enumerate((near, far, b, b * keep), 1):
            mr.inputs[i].default_value = v
        nt.links.new(cd.outputs["View Distance"], mr.inputs[0])
        nt.links.new(mr.outputs[0], bp.inputs["Strength"])
        bs = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        rp = next(n for n in nt.nodes if n.type == "VALTORGB")
        mx, m2 = nt.nodes.new("ShaderNodeMix"), nt.nodes.new("ShaderNodeMapRange")          # ... and one colour far away (the pattern is finer than a pixel there)
        mx.data_type = "RGBA"
        for i, v in enumerate((near, far, 0.0, 1.0), 1):
            m2.inputs[i].default_value = v
        nt.links.new(cd.outputs["View Distance"], m2.inputs[0])
        nt.links.new(m2.outputs[0], mx.inputs[0])
        nt.links.new(rp.outputs[0], mx.inputs[6])
        mx.inputs[7].default_value = [sum(e.color[i] for e in rp.color_ramp.elements) / len(rp.color_ramp.elements) for i in range(4)]
        nt.links.new(mx.outputs[2], bs.inputs["Base Color"])
    return o


T5 = _os.path.join(_R, "assets", "tex5")
SC = {}


def sc(i):
    def d(fn):
        SC[i] = fn
        return fn
    return d


def tex(name, rough=0.7, em=0.0):
    return _mat("T5" + name + str(em), lambda: img_mat("T5" + name + str(em), _os.path.join(T5, name), rough, 0.15, em))


# ------------------------------------------------------------------ hats (profiles: radius, height above the eyes)
HATS = dict(
    fedora=[(0.004, 0.160), (0.040, 0.160), (0.066, 0.148), (0.084, 0.104), (0.091, 0.074), (0.128, 0.064), (0.146, 0.068), (0.147, 0.063), (0.128, 0.058), (0.089, 0.060)],
    bowler=[(0.004, 0.170), (0.045, 0.164), (0.076, 0.138), (0.090, 0.098), (0.092, 0.072), (0.120, 0.070), (0.128, 0.078), (0.129, 0.073), (0.120, 0.064), (0.090, 0.062)],
    boater=[(0.004, 0.142), (0.084, 0.142), (0.089, 0.138), (0.091, 0.072), (0.150, 0.070), (0.152, 0.066), (0.150, 0.062), (0.090, 0.062)],
    tophat=[(0.004, 0.258), (0.090, 0.258), (0.095, 0.252), (0.089, 0.150), (0.091, 0.074), (0.118, 0.070), (0.136, 0.078), (0.137, 0.073), (0.118, 0.063), (0.090, 0.062)],
    straw=[(0.004, 0.165), (0.045, 0.160), (0.074, 0.136), (0.088, 0.092), (0.092, 0.070), (0.165, 0.056), (0.205, 0.050), (0.206, 0.045), (0.165, 0.050), (0.090, 0.060)],
    beret=[(0.004, 0.128), (0.060, 0.126), (0.112, 0.108), (0.124, 0.088), (0.108, 0.070), (0.092, 0.060), (0.090, 0.048)],
    turban=[(0.004, 0.176), (0.050, 0.172), (0.094, 0.146), (0.118, 0.108), (0.116, 0.070), (0.094, 0.046), (0.086, 0.040)],
    skull=[(0.004, 0.136), (0.045, 0.130), (0.076, 0.104), (0.090, 0.066), (0.091, 0.056)],
    peaked=[(0.004, 0.140), (0.080, 0.140), (0.122, 0.128), (0.124, 0.118), (0.096, 0.086), (0.092, 0.054)],
)


def hat(p, kind, col=(0.10, 0.10, 0.11), band=(0.05, 0.05, 0.055), pinch=0.10):
    c, eL = p.hc()
    o = c + V3(0, 0.010, 0.0)
    m = M(f"Felt{col}", col, 0.92)
    wav = None
    if kind == "fedora":
        wav = lambda a, t: 1 - (pinch * max(0, math.cos(2 * a)) * max(0, 1 - 4 * abs(t - 0.2)) if t < 0.4 else 0)  # noqa: E731
    if kind == "turban":
        wav = lambda a, t: 1 + 0.045 * math.sin(a * 5 + t * 16)  # noqa: E731
    p.spin(HATS[kind], "head", [m], o, 64, 1.0, 1.10, wav, name="hat5", sub=1)
    if band and kind in ("fedora", "bowler", "boater", "tophat", "straw"):
        p.spin([(0.0925, 0.073), (0.0915, 0.094 if kind != "boater" else 0.100)], "head", [M("Bd" + str(band), band, 0.6)], o, 64, 1.0, 1.10, name="hband")
    if kind == "peaked":
        p.spin([(0.0930, 0.056), (0.0965, 0.084)], "head", [M("PkB", (0.03, 0.03, 0.035), 0.5)], o, 64, 1.0, 1.10, name="hband")
        V, F, n = [], [], 24
        for j in range(n + 1):
            a = math.radians(-62 + 124 * j / n)
            e = max(0.0, math.cos(a * 90 / 62)) ** 0.8
            for k in range(3):
                r = 0.094 + 0.050 * e * k / 2
                V.append(o + V3(r * math.sin(a), -r * 1.10 * math.cos(a), 0.058 - 0.030 * e * k / 2))
        F = [(j * 3 + k, j * 3 + k + 1, j * 3 + k + 4, j * 3 + k + 3) for j in range(n) for k in range(2)]
        v = p._mesh("visor", np.array(V), F, bone="head", mats=[M("PkV", (0.02, 0.02, 0.022), 0.2, coat=0.8)])
        s = v.modifiers.new("S", "SOLIDIFY")
        s.thickness = 0.004
        p.blobs([(o + V3(0, -0.108, 0.098), (0.014, 0.006, 0.013), 0)], "head", G(), "badge", 12)
    if kind == "turban":
        p.blobs([(o + V3(0, -0.128, 0.098), (0.013, 0.008, 0.018), 0)], "head", M("Ruby", (0.75, 0.02, 0.05), 0.08, coat=1), "gem", 14)
        p.blobs([(o + V3(0, -0.118, 0.160), (0.012, 0.010, 0.050), 0)], "head", M("Fthr", (0.95, 0.94, 0.90), 0.8), "fthr", 14)
    return p


def crown(p, col=None, pts=8, h=0.075, lift=0.030):
    c, eL = p.hc()
    o = c + V3(0, 0.010, 0.066 + lift)
    n = pts * 8
    V, F = [], []
    for j in range(n):
        a = 2 * math.pi * j / n
        k = abs((j % 8) - 4) / 4
        for z, r in ((0, 0.092), (h * (0.45 + 0.55 * k), 0.092 + 0.018 * k)):
            V.append(o + V3(r * math.sin(a), -1.1 * r * math.cos(a), z))
    F = [(2 * j, 2 * ((j + 1) % n), 2 * ((j + 1) % n) + 1, 2 * j + 1) for j in range(n)]
    q = p._mesh("crown", np.array(V), F, bone="head", mats=[col or G()])
    s = q.modifiers.new("S", "SOLIDIFY")
    s.thickness = 0.005
    it = []
    for k in range(pts):
        a = 2 * math.pi * k / pts
        it.append((o + V3(0.110 * math.sin(a), -1.1 * 0.110 * math.cos(a), h), (0.009, 0.009, 0.009), 0))
    p.blobs(it, "head", G(), "pearl", 10)
    p.blobs([(o + V3(0.095 * math.sin(a), -1.1 * 0.095 * math.cos(a), 0.018), (0.008, 0.008, 0.010), 0) for a in np.linspace(0, 2 * math.pi, pts, endpoint=False)], "head", M("Ruby", (0.75, 0.02, 0.05), 0.08, coat=1), "gems", 10)
    return p


def mitre(p, col=(0.95, 0.93, 0.87)):
    c, eL = p.hc()
    o = c + V3(0, 0.010, 0.052)
    n, m = 48, 10
    V, F = [], []
    for i in range(m + 1):
        t = i / m
        for j in range(n):
            a = 2 * math.pi * j / n
            top = 0.10 + 0.19 * abs(math.cos(a)) ** 1.5
            r = 0.091 + 0.022 * math.sin(math.pi * min(1, t * 1.1)) - 0.045 * t ** 3 * abs(math.cos(a))
            V.append(o + V3(r * math.sin(a), -1.1 * r * math.cos(a), top * t))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m) for j in range(n)]
    q = p._mesh("mitre", np.array(V), F, bone="head", mats=[cloth_mat(p.name + "_mt", col, folds=0.03)])
    s = q.modifiers.new("S", "SOLIDIFY")
    s.thickness = 0.005
    p.spin([(0.0945, 0.054), (0.0990, 0.084)], "head", [G()], c + V3(0, 0.010, 0), 64, 1.0, 1.10, name="mb")
    V, F = [], []
    for i in range(m + 1):
        t = i / m
        z = 0.29 * t
        r = 0.091 + 0.022 * math.sin(math.pi * min(1, t * 1.1)) - 0.045 * t ** 3 + 0.006
        for x in (-0.010, 0.010):
            V.append(o + V3(x, -1.1 * r, z * 0.97))
    F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(m)]
    p._mesh("ms", np.array(V), F, bone="head", mats=[G()])
    return p


def bicorne(p, col=(0.05, 0.05, 0.06), cockade=((0.12, 0.22, 0.62), (0.95, 0.95, 0.93), (0.78, 0.08, 0.10))):
    """two-pointed hat worn across"""
    c, eL = p.hc()
    o = c + V3(0, 0.010, 0.055)
    n, m = 30, 20
    V, F = [], []
    for i in range(n + 1):
        u = -1 + 2 * i / n
        x = 0.215 * u
        h = 0.022 + 0.135 * max(0.0, 1 - abs(u) ** 1.7) ** 0.9
        w = 0.012 + 0.108 * max(0.0, 1 - abs(u) ** 1.9) ** 0.8
        lo = -0.018 * (1 - abs(u)) + 0.012 * abs(u) ** 2
        for j in range(m):
            a = 2 * math.pi * j / m
            V.append(o + V3(x, w * math.cos(a), lo + h * (0.5 + 0.5 * math.sin(a))))
    F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)]
    p._mesh("bic", np.array(V), F, bone="head", mats=[M(f"Felt{col}", col, 0.92)])
    for k, q in enumerate(cockade):
        p.blobs([(o + V3(0.075, -0.108 - 0.004 * k, 0.062), (0.024 - 0.007 * k,) * 2 + (0.024 - 0.007 * k,), 0)], "head", M(f"Ck{k}", q, 0.7), f"ck{k}", 14)
    return p


# ------------------------------------------------------------------ people
def suit(name, col=(0.13, 0.14, 0.18), look=None, hatk=None, hatc=(0.13, 0.13, 0.15), band=(0.04, 0.04, 0.045), texd=None, **k):
    """man in a suit; texd = ready-made suit texture (suit, suit_grey, suit_black)"""
    k = dict(dict(hair=(0.12, 0.08, 0.05), hair_style="short", skin="light", fingers=0.4), **k)
    p = guy(name, "suit", look, top=("jacket", texd or "suit"), pants=k.pop("pants", col), hat=None, **k)
    if hatk:
        hat(p, hatk, hatc, band)
    return p


def lustig(name="Lustig", **k):
    return suit(name, (0.10, 0.10, 0.12), dict(nose=0.8, jaw=0.3, chin=0.6, cheeks=-0.3, brow=0.4, long=0.3, smile=1.0, btilt=0.6), "fedora", (0.16, 0.16, 0.19), texd="suit_black", hair=(0.07, 0.05, 0.04), **k)


def macg(name="MacG", hatted=False, **k):
    p = CA.gent(name, (176, 30, 34), (238, 232, 216), (0.90, 0.88, 0.82), wig=False, hat=None, trim=(226, 190, 90), hair=(0.18, 0.10, 0.06), hs="fluffy", seed=31, look=dict(nose=0.3, chin=0.5, jaw=0.2, brow=0.4, smile=0.9))
    if hatted:
        crown(p)
    return p


def turk(name="Turk"):
    """the chess machine's figure: red robe, white turban, painted moustache"""
    p = guy(name, "suit", dict(nose=0.9, brow=1.2, jaw=0.4, cheeks=0.6), top=("long", (0.66, 0.10, 0.10)), pants=(0.16, 0.26, 0.22), skin=(0.66, 0.44, 0.31), hair=(0.04, 0.035, 0.03), hair_style=None, beard="moustache", fingers=0.4)
    hat(p, "turban", (0.93, 0.91, 0.86), None)
    p.fur("collarF", (0.92, 0.90, 0.85), 1.49, 1.40, 0.120, 0.165, "spine01", 3, 0.85)
    return p


def ponzi(name="Ponzi", **k):
    return suit(name, (0.62, 0.58, 0.48), dict(nose=0.9, jaw=-0.1, cheeks=0.7, chin=0.3, lips=0.4, smile=1.3), "boater", (0.88, 0.76, 0.48), (0.10, 0.12, 0.32), texd="suit_cream", hair=(0.08, 0.06, 0.05), **k)


def pope(name="Pope"):
    p = guy(name, "suit", dict(nose=1.0, cheeks=0.6, jaw=0.4), top=("long", (0.93, 0.91, 0.86)), pants=(0.93, 0.91, 0.86), hair=(0.80, 0.79, 0.77), hair_style="receding", beard="full", skin="light", fingers=0.4)
    p.skirt((0.92, 0.90, 0.85), None, 1.10, 0.180, 0.36, 15)
    p.cape((0.62, 0.08, 0.10), 1.50, 1.05, 0.33, 12, "cope")
    return mitre(p)


def king(name, robe=(0.34, 0.10, 0.42), hair=(0.30, 0.18, 0.09), beard="full", crowned=True, **k):
    p = guy(name, "suit", dict(nose=0.6, jaw=0.7, chin=0.4), top=("long", robe), pants=robe, hair=hair, hair_style="fluffy", beard=beard, fingers=0.4, **k)
    p.skirt(tuple(x * 0.92 for x in robe), None, 1.08, 0.175, 0.33, 15)
    p.cape((0.90, 0.88, 0.83), 1.50, 1.30, 0.27, 10, "ermine")
    return crown(p) if crowned else p


def navy(name, seed=0, capt=True, **k):
    p = guy(name, "suit", dict(nose=0.3 * seed, jaw=0.4 - 0.2 * seed, cheeks=0.25 * (seed % 3)), top=("jacket", "suit_navy"), pants=(0.06, 0.07, 0.13), hair=((0.14, 0.09, 0.05), (0.42, 0.28, 0.14), (0.25, 0.16, 0.09))[seed % 3], fingers=0.4, **k)
    if capt:
        hat(p, "peaked", (0.94, 0.94, 0.93))
    return p


# ------------------------------------------------------------------ gestures: hand places in the person's own frame
# (out to that side, forward, up), weight, fingers' direction, palm direction
GS = dict(
    down=((0.26, 0.05, 0.86), 0.0, (0, 0, -1), (-1, 0, 0)),
    hold=((0.17, 0.36, 1.20), 1.0, (-0.25, 0.55, 0.80), (-1.0, 0.1, 0.1)),
    paper=((0.27, 0.36, 1.24), 1.0, (-0.45, 0.25, 0.85), (-0.6, -0.8, 0.0)),
    shrug=((0.44, 0.22, 1.14), 1.0, (0.75, 0.60, 0.12), (0, 0.1, 1.0)),
    present=((0.52, 0.30, 1.26), 1.0, (0.90, 0.42, 0.10), (0, 0.3, 1.0)),
    low=((0.40, 0.30, 0.98), 1.0, (0.6, 0.75, 0.0), (0, 0.2, 1.0)),
    lips=((0.040, 0.245, 1.405), 1.0, (-0.10, -0.05, 1.0), (-1.0, -0.3, 0.0)),
    chin=((0.03, 0.19, 1.36), 1.0, (-0.55, -0.30, 0.75), (-0.2, -1.0, 0.0)),
    up=((0.28, 0.12, 1.96), 1.0, (0.0, 0.05, 1.0), (0, 1.0, 0)),
    point=((0.22, 0.58, 1.42), 1.0, (0.0, 1.0, 0.05), (-0.4, 0, -1.0)),
    pointup=((0.32, 0.42, 1.66), 1.0, (0.15, 0.55, 0.85), (-0.7, 0.4, -0.3)),
    give=((0.08, 0.52, 1.12), 1.0, (-0.1, 1.0, 0.0), (0, 0, 1.0)),
    table=((0.24, 0.42, 0.92), 1.0, (-0.25, 0.95, -0.05), (0, 0, -1.0)),
    head=((0.13, 0.06, 1.70), 1.0, (-0.85, -0.10, 0.45), (-0.5, -0.4, -0.75)),
    hips=((0.21, 0.04, 1.00), 1.0, (-0.45, 0.65, -0.35), (-1.0, -0.2, 0.0)),
    salute=((0.10, 0.12, 1.66), 1.0, (-0.75, 0.10, 0.45), (-0.2, 0.1, -1.0)),
    chest=((0.02, 0.20, 1.26), 1.0, (-0.95, 0.10, 0.20), (0.0, -1.0, 0.0)),
    waist=((0.10, 0.26, 1.02), 1.0, (-0.8, 0.55, 0.0), (0.0, -0.4, 1.0)),
)


def hand(side, at, face, seq, z=0.0, s=1.0, wob=0.006):
    """seq = preset name / tuple, or [(frame, preset), ...]; returns fn(frame) for ik. at may be fn(frame)"""
    if isinstance(seq, str) or not isinstance(seq, list):
        seq = [(1, seq)]
    K = [(f, GS[g] if isinstance(g, str) else (g if len(g) == 4 else (g, 1.0, (0, 1, 0), (0, 0, 1)))) for f, g in seq]
    sg = 1 if side == "R" else -1

    def ax(f):
        a = math.radians(face(f) if callable(face) else face)
        return (-math.cos(a) * sg, -math.sin(a) * sg, 0), (math.sin(a), -math.cos(a), 0), (0, 0, 1)

    def fn(f):
        i = 0
        while i + 1 < len(K) and f >= K[i + 1][0]:
            i += 1
        a = K[i]
        g = a[1]
        if i + 1 < len(K):
            d = min(K[i + 1][0] - a[0], 14)
            k = S2(f, K[i + 1][0] - d, K[i + 1][0])
            b = K[i + 1][1]
            wa, wb = g[1], b[1]
            p0, p1 = (b[0] if wa == 0 else g[0]), (g[0] if wb == 0 else b[0])
            f0, f1 = (b[2] if wa == 0 else g[2]), (g[2] if wb == 0 else b[2])
            n0, n1 = (b[3] if wa == 0 else g[3]), (g[3] if wb == 0 else b[3])
            g = (lerp(p0, p1, k), wa + (wb - wa) * k, lerp(f0, f1, k), lerp(n0, n1, k))
        E = ax(f)
        q = at(f) if callable(at) else at
        w = lambda v: tuple(sum(v[i] * E[i][j] for i in range(3)) for j in range(3))  # noqa: E731
        p = w(tuple(x * s for x in g[0]))
        zz = z(f) if callable(z) else z
        return ((q[0] + p[0], q[1] + p[1], zz + p[2] + wob * math.sin(f * 0.21 + sg)), g[1], w(g[2]), w(g[3]))
    return fn


def act(P, N, at=(0, 0), face=0, R="down", L="down", look=None, start=3.0, z=0.0, clip="77_02", curl=None, **k):
    """stands on one spot, idle body; hands follow the gesture lists, look = point / fn(frame) -> (point, weight)"""
    lk = look if callable(look) or look is None else (lambda f: (look, 0.85))
    ik = {s: hand(s, at, face, q, z) for s, q in (("R", R), ("L", L)) if q != "down"}
    P.mocap(clip, 1, N + 2, start=start, face=face, at=at, z=z, inplace=True, look=lk, ik=ik or None, **k)
    if curl is not None:
        P.curl(curl)
    P.blink([17 + 31 * j + int(start * 7) % 13 for j in range(1 + N // 31)])
    return P


def held(o, side, at, face, seq, off=(0, 0, 0.10), rot=None, z=0.0, turn=None):
    """an object that goes with a hand (same gesture list as in act), but keeps its own attitude to the camera; off in world axes from the wrist"""
    fn = hand(side, at, face, seq, z)
    anim(o, "location", lambda f: tuple(a + b for a, b in zip(fn(f)[0], off(f) if callable(off) else off)), 1, None)
    if rot is not None:
        anim(o, "rotation_euler", lambda f: tuple(math.radians(a) for a in (rot(f) if callable(rot) else rot)), 1, None)
    return o


def index(P, side="R"):
    """fist with the index finger out"""
    P.curl(0.95, side, 0.9)
    for j in (1, 2, 3):
        P._axis_rot(P.ob.pose.bones[f"finger2-{j}.{side}"], P._curl_axis(2, side), 4)


def walk(P, N, at, face=90, speed=1.0, start=1.5, look=None, ik=None, z=0.0):
    P.mocap("104_19", 1, N + 2, start=start, face=face, at=at, speed=speed, look=look, ik=ik, z=z)
    return P


def frz(P, frame=1, keep=False):
    o = frozen(P, frame)
    if not keep:
        drop(P)
    return o


def stander(P, face=0, R="down", L="down", look=None, start=3.0, clip="77_02"):
    """freeze a posed person for cheap copies"""
    P.mocap(clip, 1, 2, start=start, face=face, at=(0, 0), inplace=True, look=(lambda f: (look, 0.85)) if look else None, ik={s: hand(s, (0, 0), face, q) for s, q in (("R", R), ("L", L)) if q != "down"} or None)
    return frz(P)


# ------------------------------------------------------------------ steel lattice, tower
def beams(items, mat, name="Beams", parent=None, loc=(0, 0, 0)):
    """[(p, q, half width)] -> one mesh of square bars"""
    V, F = [], []
    for p, q, r in items:
        p, q = np.array(p, float), np.array(q, float)
        d = q - p
        d /= np.linalg.norm(d) + 1e-9
        u = np.cross(d, (0, 0, 1) if abs(d[2]) < 0.9 else (1, 0, 0))
        u /= np.linalg.norm(u)
        w = np.cross(d, u)
        b = len(V)
        for c in (p, q):
            for a, e in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                V.append(tuple(c + (u * a + w * e) * r))
        F += [(b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7), (b + 3, b + 2, b + 1, b), (b + 4, b + 5, b + 6, b + 7)]
    return mesh(name, V, F, mat, loc, False, parent)


def eiffel(loc=(0, 0, 0), H=30.0, parent=None, col=(0.42, 0.25, 0.15)):
    """the tower, H high; root empty at the foot"""
    e = root(loc, 0, H, parent, "Tower")
    m = noise_mat("Iron5", tuple(c * 0.75 for c in col), tuple(min(1, c * 1.25) for c in col), 9, 0.6, 0.35, 0.2, 30)
    A = lambda z: np.interp(z, [0, 0.05, 0.10, 0.19, 0.28, 0.385], [0.200, 0.172, 0.148, 0.113, 0.082, 0.058])  # noqa: E731  centre of a leg
    B = lambda z: np.interp(z, [0, 0.19, 0.385], [0.040, 0.026, 0.019])  # noqa: E731  half width of a leg
    it = []
    zs = [0, 0.032, 0.064, 0.096, 0.128, 0.160, 0.19, 0.222, 0.254, 0.286, 0.318, 0.35, 0.385]
    for sx in (-1, 1):
        for sy in (-1, 1):
            def c(z, a, b):
                return (sx * A(z) + a * B(z), sy * A(z) + b * B(z), z)
            R4 = ((-1, -1), (1, -1), (1, 1), (-1, 1))
            for z0, z1 in zip(zs, zs[1:]):
                for i in range(4):
                    p, q = R4[i], R4[(i + 1) % 4]
                    it += [(c(z0, *p), c(z1, *p), 0.0042), (c(z0, *p), c(z1, *q), 0.0018), (c(z0, *q), c(z1, *p), 0.0018), (c(z1, *p), c(z1, *q), 0.0024)]
            box((0.115, 0.115, 0.022), (sx * 0.200, sy * 0.200, 0.006), M("Base5", (0.72, 0.68, 0.60), 0.8), 0.004, parent=e)
    U = lambda z: np.interp(z, [0.385, 0.50, 0.65, 0.80, 0.93], [0.077, 0.045, 0.026, 0.0155, 0.0105])  # noqa: E731
    zz = np.concatenate([np.linspace(0.385, 0.60, 9), np.linspace(0.62, 0.93, 16)])
    for z0, z1 in zip(zz, zz[1:]):
        a, b = U(z0), U(z1)
        R4 = ((-1, -1), (1, -1), (1, 1), (-1, 1))
        for i in range(4):
            p, q = R4[i], R4[(i + 1) % 4]
            P = lambda s, r, z: (s[0] * r, s[1] * r, z)  # noqa: E731
            it += [(P(p, a, z0), P(p, b, z1), 0.0034 * (1 - 0.5 * z0)), (P(p, a, z0), P(q, b, z1), 0.0016), (P(q, a, z0), P(p, b, z1), 0.0016), (P(p, b, z1), P(q, b, z1), 0.0018)]
    for s in (0, 1, 2, 3):                                                 # arches between the feet
        c, sn = math.cos(s * math.pi / 2), math.sin(s * math.pi / 2)
        prev = None
        for t in np.linspace(0, math.pi, 23):
            pts = []
            for r in (0.150, 0.166):
                x, z = r * math.cos(t), 0.012 + (r - 0.02) * math.sin(t)
                y = -A(min(0.19, max(0, z))) - B(z) * 0.6
                pts.append((x * c - y * sn, x * sn + y * c, z))
            if prev:
                it += [(prev[0], pts[0], 0.0022), (prev[1], pts[1], 0.0026), (prev[0], pts[1], 0.0013)]
            prev = pts
    beams(it, m, "TowerM", e)
    for z, a, h in ((0.193, 0.145, 0.013), (0.387, 0.082, 0.011), (0.93, 0.020, 0.010)):
        box((2 * a, 2 * a, h), (0, 0, z), m, 0.002, parent=e)
        box((2 * a + 0.012, 2 * a + 0.012, h * 0.3), (0, 0, z + h * 0.6), m, 0.001, parent=e)
    box((0.026, 0.026, 0.020), (0, 0, 0.945), m, 0.002, parent=e)
    cyl(0.0022, 0.05, (0, 0, 0.978), m, parent=e, n=8)
    return e


# ------------------------------------------------------------------ streets
PAL = dict(
    paris=(((0.86, 0.80, 0.68), (0.80, 0.73, 0.60)), ((0.90, 0.85, 0.74), (0.84, 0.78, 0.66)), ((0.82, 0.75, 0.62), (0.76, 0.69, 0.56))),
    london=(((0.62, 0.42, 0.32), (0.54, 0.35, 0.27)), ((0.70, 0.62, 0.50), (0.62, 0.54, 0.43)), ((0.55, 0.38, 0.30), (0.47, 0.32, 0.25))),
    boston=(((0.62, 0.30, 0.22), (0.53, 0.25, 0.18)), ((0.70, 0.40, 0.29), (0.60, 0.33, 0.24)), ((0.52, 0.27, 0.21), (0.45, 0.22, 0.17))),
    york=(((0.72, 0.50, 0.38), (0.62, 0.42, 0.32)), ((0.80, 0.72, 0.58), (0.72, 0.64, 0.50)), ((0.58, 0.34, 0.26), (0.50, 0.28, 0.21))),
)


def tmats(kind="london", lit=1.0):
    p = PAL[kind]
    f = lambda n, fn: _mat(kind + n, fn)  # noqa: E731
    return dict(
        w1=f("W1", lambda: stone_mat(kind + "W1", *p[0])), w2=f("W2", lambda: stone_mat(kind + "W2", *p[1])), w3=f("W3", lambda: stone_mat(kind + "W3", *p[2])), w4=f("W4", lambda: stone_mat(kind + "W4", (0.88, 0.82, 0.70), (0.82, 0.75, 0.62), bump=0.2)),
        trim=f("Tr", lambda: noise_mat(kind + "Tr", (0.78, 0.73, 0.63), (0.90, 0.86, 0.77), 5)), slate=f("Sl", lambda: stone_mat(kind + "Sl", (0.30, 0.33, 0.38), (0.38, 0.41, 0.46), (0.34, 0.16))),
        tile=f("Ti", lambda: stone_mat(kind + "Ti", (0.62, 0.33, 0.20), (0.52, 0.27, 0.17), (0.26, 0.20))), glass=M("Gls5", (0.16, 0.19, 0.24), 0.10, 0.6), litglass=EM("Lit5", (1.0, 0.72, 0.32), lit),
        bar=M("Bar5", (0.88, 0.86, 0.80), 0.6), pot=M("Pot5", (0.62, 0.36, 0.22), 0.8), door=f("Do", lambda: board_mat(kind + "Do", (0.18, 0.28, 0.24), 0.2, True)), door2=f("D2", lambda: board_mat(kind + "D2", (0.42, 0.17, 0.12), 0.2, True)),
        wood=f("Wo", lambda: noise_mat(kind + "Wo", (0.30, 0.20, 0.12), (0.45, 0.31, 0.19), 6)), wood2=f("Wp", lambda: board_mat(kind + "Wp", (0.42, 0.29, 0.18), 0.16)),
        cloth1=M("Cl15", (0.86, 0.77, 0.60), 0.9), cloth2=M("Cl25", (0.70, 0.20, 0.16), 0.9), red=M("Re5", (0.70, 0.18, 0.12), 0.5), ochre=M("Oc5", (0.86, 0.60, 0.20), 0.5), greeng=M("Gn5", (0.38, 0.50, 0.20), 0.5), bread=M("Br5", (0.72, 0.48, 0.24), 0.7))


def street5(kind="london", half=7.0, y0=-4, y1=44, floors=(3, 4), gable="eave", seed=1, lit=0.0, left=True, right=True, end=True, ground=True):
    """two rows of houses along y; the road is `half` wide on each side of x = 0"""
    r = random.Random(seed)
    A = Acc()
    for sx, on in ((-1, left), (1, right)):
        y = y0
        k = 0
        while on and y < y1:
            w = r.uniform(6.4, 8.6)
            tenement(A, sx * (half + r.uniform(0, 0.3)), y + w / 2, w, 6, r.choice(floors), -90 * sx, f"w{1 + (k + (sx > 0)) % 3}", seed * 10 + k + (50 if sx > 0 else 0), gable=gable, roofm=r.choice(("slate", "slate", "tile")), lit=lit)
            y += w + 0.05
            k += 1
    if end:
        for i, x in enumerate((-8.5, 0, 8.5)):
            tenement(A, x, y1 + 2, 8.4, 6, r.choice(floors) + 1, 0, f"w{1 + i % 3}", seed * 7 + i, gable=gable, lit=lit)
    A.flush(tmats(kind))
    if ground:
        g = _mat("Cob" + kind, lambda: cobble_mat("Cob" + kind, (0.46, 0.42, 0.38), (0.66, 0.61, 0.54), 2.8))
        mesh("Ground", [(-60, -30, 0), (60, -30, 0), (60, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)], g)
        for sx in (-1, 1):
            box((1.7, y1 - y0 + 30, 0.14), (sx * (half - 0.6), (y0 + y1) / 2, 0.07), M("Kerb5", (0.66, 0.63, 0.58), 0.85), 0.02)


def day(N, sun=(50, 0, -35), e=2.6, sky=(0.40, 0.62, 0.90), hor=(0.90, 0.93, 0.95), amb=0.62, ambcol=(0.80, 0.88, 1.0), suncol=(1.0, 0.93, 0.82), size=2.0):
    reset(N)
    world(sky, hor, amb, ambcol)
    s = light("SUN", (0, 0, 10), e, size, suncol)
    s.rotation_euler = tuple(math.radians(a) for a in sun)
    S["sun"], S["sun0"] = s, e
    S["look_vig"] = 0.30
    return s


def night5(N, amb=0.16, sky=(0.03, 0.05, 0.12), hor=(0.10, 0.14, 0.24), moon=0.5, rot=(52, 0, 30)):
    reset(N)
    world(sky, hor, amb, (0.55, 0.70, 1.0))
    s = light("SUN", (0, 0, 10), moon, 1.0, (0.62, 0.76, 1.0))
    s.rotation_euler = tuple(math.radians(a) for a in rot)
    S["look_vig"] = 0.45
    return s


def inside(N, amb=0.35, col=(1.0, 0.93, 0.84)):
    reset(N)
    world((0.05, 0.05, 0.06), (0.05, 0.05, 0.06), amb, col)
    S["look_vig"] = 0.42


def clouds5(n=7, y=80, z=24, w=120, seed=2, size=16, alpha=0.85):
    r = random.Random(seed)
    for k in range(n):
        t = _os.path.join(_R, "assets", "tex3", f"cloud{k % 5}.png")
        s = size * r.uniform(0.7, 1.4)
        sprite(t, s, s * 0.5, (-w / 2 + w * (k + r.random()) / n, y + r.uniform(-8, 8), z + r.uniform(-6, 9)), (1, 1, 1), alpha)


# ------------------------------------------------------------------ small things
def news(loc=(0, 0, 0), w=0.40, h=0.56, img="news.png", parent=None, rot=(0, 0, 0), bend=0.03):
    """an open newspaper (front page towards -y), held at its middle"""
    e = empty(loc, "News", parent)
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    card(w, h, tex(img, 0.9), (0, 0, 0), (90, 0, 0), e, "Pg", bend, 8)
    card(w, h, tex("news_back.png", 0.9), (0, 0.004, 0), (90, 0, 180), e, "PgB", -bend, 8)
    return e


def case5(loc=(0, 0, 0), rz=0, parent=None, col=(0.36, 0.19, 0.09), s=1.0, open_=None):
    """leather briefcase standing on its base; open_ = fn(frame) -> lid angle for a case lying flat with money"""
    e = root(loc, rz, s, parent, "Case")
    m = M(f"Lth{col}", col, 0.42, 0.4, coat=0.25)
    if open_ is None:
        box((0.44, 0.13, 0.32), (0, 0, 0.17), m, 0.02, parent=e)
        box((0.45, 0.145, 0.13), (0, 0, 0.275), m, 0.018, parent=e)
        for x in (-0.12, 0.12):
            box((0.035, 0.012, 0.05), (x, -0.078, 0.215), G(), 0.004, parent=e)
        tube([(-0.09, 0, 0.335), (-0.08, 0, 0.385), (0.08, 0, 0.385), (0.09, 0, 0.335)], 0.012, m, e, 10)
        return e
    for z0, nm in ((0, "a"),):
        box((0.52, 0.38, 0.09), (0, 0, 0.045), m, 0.015, parent=e)
        box((0.48, 0.34, 0.02), (0, 0, 0.085), M("Vlv", (0.16, 0.03, 0.05), 0.9), 0, parent=e)
    h = empty((0, 0.19, 0.09), "Lid", e)
    box((0.52, 0.38, 0.06), (0, -0.19, 0.03), m, 0.015, parent=h)
    anim(h, "rotation_euler", lambda f: (-math.radians(open_(f)), 0, 0), 1, None)
    for i in range(3):
        for j in range(4):
            for k in range(3):
                bundle((-0.16 + 0.16 * i, -0.12 + 0.08 * j, 0.092 + 0.014 * k), 0, 1.0, e)
    return e


def bulb5(loc=(0, 0, 0), s=1.0, f0=None, parent=None):
    """light bulb that pops up and glows"""
    e = root(loc, 0, s, parent, "Bulb")
    sphere(0.10, (0, 0, 0.16), EM("BulbE", (1.0, 0.86, 0.30), 3.2), e, 28, 1, 1, 1.08)
    cyl(0.052, 0.07, (0, 0, 0.045), M("BulbN", (0.70, 0.71, 0.74), 0.3, metal=1.0), parent=e, n=24)
    sphere(0.03, (0, 0, 0.005), M("Dark", (0.06, 0.06, 0.07), 0.6), e, 12)
    for k in range(8):
        a = 2 * math.pi * k / 8
        tube([(0.17 * math.cos(a), 0, 0.17 + 0.17 * math.sin(a)), (0.24 * math.cos(a), 0, 0.17 + 0.24 * math.sin(a))], 0.012, EM("BulbE", (1.0, 0.86, 0.30), 3.2), e, 6)
    if f0:
        pop(e, f0, 9, s)
    return e


def sign5(s, loc=(0, 0, 0), rz=0, w=1.6, h=0.6, col=(0.93, 0.90, 0.80), ink=(0.70, 0.06, 0.05), size=0.3, post=0.9, parent=None, dy=0.0):
    """board with letters; post = length of the pole under it (0 = none)"""
    e = root(loc, rz, 1, parent, "Sign")
    if post:
        box((0.07, 0.05, post + h * 0.5), (0, 0.03, (post + h * 0.5) / 2), wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), 0.006, parent=e)
    box((w, 0.045, h), (0, 0, post + h / 2), M(f"Bd5{col}", col, 0.75), 0.012, parent=e)
    L = s.split("\n")
    for k, t in enumerate(L):
        text(t, (0, -0.026, post + h / 2 + (len(L) - 1) * size * 0.52 - k * size * 1.04 - size * 0.34 + dy), size, M(f"Ik5{ink}", ink, 0.6), parent=e)
    return e


def table5(loc=(0, 0, 0), r=0.75, h=0.74, parent=None, cloth=(0.93, 0.91, 0.86), n=64):
    """round table with a white cloth"""
    e = root(loc, 0, 1, parent, "Table")
    V, F = [], []
    for z, k, wv in ((h, 0.0, 0), (h, 1.0, 0), (h - 0.02, 1.02, 0.0), (h - 0.18, 1.05, 0.05), (h - 0.40, 1.10, 0.09)):
        for j in range(n):
            a = 2 * math.pi * j / n
            q = r * (k + wv * math.sin(9 * a))
            V.append((q * math.cos(a), q * math.sin(a), z))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(4) for j in range(n)]
    mesh("Cloth", V, F, M(f"Tc{cloth}", cloth, 0.9), parent=e)
    cyl(0.05, h - 0.04, (0, 0, h / 2 - 0.02), M("Dark", (0.06, 0.06, 0.07), 0.6), parent=e, n=16)
    cyl(0.28, 0.03, (0, 0, 0.015), M("Dark", (0.06, 0.06, 0.07), 0.6), parent=e, n=28)
    return e


def chair5(loc=(0, 0, 0), rz=0, parent=None, col=(0.45, 0.10, 0.12)):
    """wooden chair with a cushion; the sitter looks towards -y"""
    e = root(loc, rz, 1, parent, "Ch5")
    w = wood("ChW", (0.24, 0.13, 0.07), (0.36, 0.21, 0.12), 0.4, 0.3)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.045, 0.045, 0.44 if sy < 0 else 1.02), (sx * 0.21, sy * 0.21, 0.22 if sy < 0 else 0.51), w, 0.006, parent=e)
    box((0.47, 0.47, 0.05), (0, 0, 0.43), w, 0.01, parent=e)
    box((0.42, 0.42, 0.05), (0, 0, 0.47), M(f"Cu{col}", col, 0.85), 0.02, parent=e)
    box((0.40, 0.03, 0.30), (0, 0.21, 0.84), M(f"Cu{col}", col, 0.85), 0.012, parent=e)
    return e


def candle5(loc, h=0.16, parent=None, power=18, N=None):
    e = root(loc, 0, 1, parent, "Cndl")
    lathe([(0.045, 0), (0.048, 0.008), (0.012, 0.016), (0.012, 0.05), (0.022, 0.056)], (0, 0, 0), G(), (0, 0, 0), e, 24)
    cyl(0.011, h, (0, 0, 0.05 + h / 2), M("Candle", (0.95, 0.93, 0.86), 0.6), parent=e, n=14)
    sphere(0.011, (0, 0, 0.075 + h), EM("Flame5", (1.0, 0.72, 0.30), 16), e, 12, 1, 1, 2.0)
    if power:
        l_ = light("POINT", (0, 0, 0.12 + h), power, 0.03, (1.0, 0.66, 0.32))
        l_.parent = e
        anim(l_.data, "energy", lambda f: power * (1 + 0.10 * math.sin(f * 1.1) * math.sin(f * 0.37)), 1, None)
    return e


def flagpole(loc, h=2.6, w=1.0, img=None, col=(0.2, 0.5, 0.3), N=None, parent=None, amp=0.10, cross=None):
    """waving flag (shape keys): cross = colour of a cross on it"""
    e = root(loc, 0, 1, parent, "Flag")
    cyl(0.022, h, (0, 0, h / 2), M("PoleW", (0.80, 0.78, 0.72), 0.4), parent=e, n=14)
    sphere(0.045, (0, 0, h), G(), e, 16)
    hh = w * 0.62
    n, m = 20, 8
    mats = [tex(img, 0.85) if img else M(f"Fl{col}", col, 0.85)]
    V = [(0.02 + w * i / n, 0, h - 0.05 - hh * j / m) for j in range(m + 1) for i in range(n + 1)]
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    UV = [(i / n, 1 - j / m) for j in range(m + 1) for i in range(n + 1)]
    idx = None
    if cross:
        mats.append(M(f"Fl{cross}", cross, 0.85))
        idx = [1 if (3 <= j <= 4 or 9 <= i <= 11) else 0 for j in range(m) for i in range(n)]
    o = mesh("FlagC", V, F, mats[0], parent=e, uv=UV, mats=mats if idx else None, idx=idx)
    o.shape_key_add(name="Basis")
    K = []
    for q in range(4):
        k = o.shape_key_add(name=f"w{q}")
        for v, p in zip(k.data, V):
            u = (p[0] - 0.02) / w
            v.co.y = amp * u * math.sin(2 * math.pi * (u * 1.3 - q / 4))
            v.co.z -= 0.05 * u * u
        K.append(k)
    for q, k in enumerate(K):
        anim(k, "value", lambda f, q=q: max(0.0, math.cos(2 * math.pi * (f / 22 - q / 4))), 1, None)
    return e


def crowd5(ms, spots, seed=1, s=1.0, parent=None, jig=0.0, N=None):
    """copies of frozen people; spots = [(x, y, face)]"""
    r = random.Random(seed)
    out = []
    for x, y, a in spots:
        e = stand(ms[r.randrange(len(ms))], (x, y, 0), a + r.uniform(-12, 12), s * r.uniform(0.94, 1.05), parent)
        if jig:
            ph, w = r.uniform(0, 6.28), r.uniform(0.28, 0.42)
            anim(e, "location", lambda f, x=x, y=y, ph=ph, w=w: (x, y, jig * abs(math.sin(f * w + ph))), 1, None)
        out.append(e)
    return out


def book5(loc=(0, 0, 0), rz=0, s=1.0, parent=None, img="medbook.png", tilt=0, flips=(), w=0.62, h=0.42):
    """a big open book lying on its back; flips = frames at which a page turns"""
    e = root(loc, rz, s, parent, "Book")
    e.rotation_euler.x = math.radians(tilt)
    c = M("BkC", (0.12, 0.26, 0.42), 0.6, coat=0.2)
    box((w + 0.03, h + 0.03, 0.014), (0, 0, 0.007), c, 0.004, parent=e)
    for sx in (-1, 1):
        box((w / 2 - 0.004, h, 0.034), (sx * w / 4, 0, 0.030), M("PgW", (0.94, 0.91, 0.83), 0.9), 0.008, parent=e)
    card(w, h, tex(img, 0.9), (0, 0, 0.0485), (0, 0, 0), e, "Pg")
    for t in flips:
        q = empty((0, 0, 0.050), "Fl", e)
        o = card(w / 2, h, M("PgW", (0.94, 0.91, 0.83), 0.9), (w / 4, 0, 0), (0, 0, 0), q)
        anim(q, "rotation_euler", lambda f, t=t: (0, -math.pi * S2(f, t, t + 7), 0), 1, None)
        show(q, t, t + 9)
    return e


def crownprop(s=1.0, parent=None):
    """crown as a loose thing, foot at the origin, the size of a head"""
    e = root((0, 0, 0), 0, s, parent, "CrownP")
    pts, h, n = 8, 0.075, 64
    V = []
    for j in range(n):
        a = 2 * math.pi * j / n
        k = abs((j % 8) - 4) / 4
        for z, r in ((0, 0.092), (h * (0.45 + 0.55 * k), 0.092 + 0.018 * k)):
            V.append((r * math.sin(a), -1.1 * r * math.cos(a), z))
    mesh("Cr", V, [(2 * j, 2 * ((j + 1) % n), 2 * ((j + 1) % n) + 1, 2 * j + 1) for j in range(n)], G(), parent=e, solid=0.005)
    for k in range(pts):
        a = 2 * math.pi * k / pts
        sphere(0.009, (0.110 * math.sin(a), -0.121 * math.cos(a), h), G(), e, 10)
        sphere(0.009, (0.096 * math.sin(a), -0.1056 * math.cos(a), 0.018), M("Ruby", (0.75, 0.02, 0.05), 0.08, coat=1), e, 10)
    return e


def sailship(loc=(0, 0, 0), rz=0, s=1.0, parent=None, flag=None):
    """three-master of 1820, 30 long, bow towards -y"""
    e = root(loc, rz, s, parent, "Ship5")
    hm = _mat("Hull5", lambda: board_mat("Hull5", (0.26, 0.16, 0.10), 0.35))
    wd = wood("MastW", (0.36, 0.23, 0.13), (0.52, 0.36, 0.22), 0.7, 0)
    sm = _mat("Sail5", lambda: noise_mat("Sail5", (0.90, 0.86, 0.76), (0.97, 0.94, 0.86), 1.4))
    P = hullshape(28.0, 7.0, 4.2, 0.9, 26, 0.24, 0.16)
    loft([[(-w, y, t), (-w * 1.04, y, t * 0.6), (-w * 0.9, y, 0.4), (-w * 0.4, y, -1.4), (w * 0.4, y, -1.4), (w * 0.9, y, 0.4), (w * 1.04, y, t * 0.6), (w, y, t)] for y, w, t in P], hm, parent=e, name="Hull")
    for sx in (-1, 1):
        tube([(sx * w * 1.05, y, t * 0.72) for y, w, t in P], 0.16, M("StrO", (0.86, 0.64, 0.24), 0.5), e, 8)
        tube([(sx * w, y, t + 0.05) for y, w, t in P], 0.14, wd, e, 8)
        for y in np.linspace(-7, 8, 8):
            box((0.16, 0.62, 0.56), (sx * 3.52, y, 1.75), M("Dark", (0.06, 0.06, 0.07), 0.6), 0.02, parent=e)
    mesh("Dk", [(q * w * 0.97, y, t - 0.5) for y, w, t in P for q in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], wd, parent=e)
    tube([(0, -13, 4.6), (0, -20, 7.6)], 0.22, wd, e, 10, rs=[0.24, 0.12])
    for y, h in ((-7.5, 21), (0.5, 24), (8.0, 18)):
        tube([(0, y, 2), (0, y + 0.4, 3 + h)], 0.3, wd, e, 10, rs=[0.34, 0.12])
        z = 6.0
        for k, (w, hh) in enumerate(((9.5, 5.6), (8.0, 4.8), (6.0, 3.6))):
            hh *= h / 23
            w *= h / 23
            n, m = 10, 8
            V = [(w * (i / n - 0.5) * (1 - 0.14 * j / m), y - 0.5 - 1.5 * math.sin(math.pi * min(1, 0.12 + 0.88 * (1 - j / m))) * math.cos((i / n - 0.5) * 2.4), z + hh * j / m) for j in range(m + 1) for i in range(n + 1)]
            mesh("Sail", V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], sm, parent=e, solid=0.05)
            tube([(-w * 0.5, y - 0.3, z + hh + 0.05), (w * 0.5, y - 0.3, z + hh + 0.05)], 0.12, wd, e, 8)
            z += hh + 0.5
    for sx in (-1, 1):
        for y in (-7.5, 0.5, 8.0):
            for d in (-1.2, 0, 1.2):
                tube([(sx * 3.3, y + d + 1, 4.2), (0, y + 0.3, 16.5)], 0.035, M("Rope", (0.30, 0.22, 0.14), 0.9), e, 5)
    if flag:
        f = flagpole((0, 13.4, 4.0), 5.5, 4.0, None, flag[0], cross=flag[1], parent=e, amp=0.45)
        f.scale = (1, 1, 1)
    return e


def temple(kind, parent=None, loc=(0, 0, 0), s=1.0, mat=None):
    """model buildings about 1 high: cathedral, palace, opera"""
    e = root(loc, 0, s, parent, kind)
    w = mat or stone("Mdl", (0.88, 0.84, 0.74), (0.96, 0.93, 0.85))
    rf = mat or M("MdlR", (0.24, 0.44, 0.52), 0.5)
    g = mat or G()
    dk = mat or M("MdlD", (0.22, 0.20, 0.24), 0.6)
    if kind == "cathedral":
        box((0.42, 0.95, 0.46), (0, 0.30, 0.23), w, 0.01, parent=e)
        mesh("Rf", [(-0.24, -0.18, 0.46), (0.24, -0.18, 0.46), (0, -0.18, 0.72), (-0.24, 0.80, 0.46), (0.24, 0.80, 0.46), (0, 0.80, 0.72)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], rf, parent=e)
        for sx in (-1, 1):
            box((0.20, 0.20, 0.82), (sx * 0.25, -0.16, 0.41), w, 0.008, parent=e)
            lathe([(0.14, 0.82), (0.0, 1.26)], (sx * 0.25, -0.16, 0), rf, (0, 0, 0), e, 4)
            for z in (0.36, 0.62):
                box((0.06, 0.02, 0.13), (sx * 0.25, -0.262, z), dk, 0.004, parent=e)
        cyl(0.085, 0.02, (0, -0.185, 0.50), dk, (90, 0, 0), e, 28)
        box((0.12, 0.02, 0.22), (0, -0.185, 0.11), dk, 0.004, parent=e)
        box((0.012, 0.012, 0.14), (0, -0.17, 0.79), g, 0, parent=e)
        box((0.07, 0.012, 0.012), (0, -0.17, 0.81), g, 0, parent=e)
    elif kind == "palace":
        box((1.10, 0.42, 0.42), (0, 0.1, 0.21), w, 0.01, parent=e)
        box((0.40, 0.52, 0.50), (0, 0.08, 0.25), w, 0.01, parent=e)
        box((1.14, 0.46, 0.03), (0, 0.1, 0.43), rf, 0.004, parent=e)
        for k in range(10):
            x = -0.49 + 0.98 * k / 9
            if abs(x) > 0.21:
                for z in (0.13, 0.31):
                    box((0.05, 0.02, 0.10), (x, -0.112, z), dk, 0.003, parent=e)
        for k in range(4):
            cyl(0.020, 0.36, (-0.15 + 0.10 * k, -0.20, 0.20), w, parent=e, n=14)
        box((0.42, 0.08, 0.04), (0, -0.20, 0.40), w, 0.004, parent=e)
        lathe([(0.17, 0.50), (0.17, 0.56), (0.165, 0.62), (0.12, 0.72), (0.05, 0.78), (0.0, 0.79)], (0, 0.08, 0), rf, (0, 0, 0), e, 28)
        cyl(0.010, 0.20, (0, 0.08, 0.86), g, parent=e, n=8)
        box((0.12, 0.006, 0.07), (0.065, 0.08, 0.92), mat or M("FlR", (0.80, 0.10, 0.12), 0.7), 0, parent=e)
    else:
        box((0.70, 0.70, 0.44), (0, 0.18, 0.22), w, 0.01, parent=e)
        for k in range(6):
            cyl(0.030, 0.36, (-0.30 + 0.12 * k, -0.24, 0.20), w, parent=e, n=16)
        box((0.76, 0.16, 0.05), (0, -0.22, 0.40), w, 0.004, parent=e)
        mesh("Pd", [(-0.40, -0.31, 0.425), (0.40, -0.31, 0.425), (0, -0.31, 0.62), (-0.40, 0.54, 0.425), (0.40, 0.54, 0.425), (0, 0.54, 0.62)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], rf, parent=e)
        box((0.76, 0.16, 0.03), (0, -0.22, 0.015), w, 0.004, parent=e)
        lathe([(0.04, 0.0), (0.05, 0.05), (0.02, 0.10), (0.03, 0.16), (0.0, 0.18)], (0, -0.28, 0.60), g, (0, 0, 0), e, 16)
    return e


def jungle(xs=(-16, 16), y=(8, 22), n=60, seed=3, z=0.0, big=1.0):
    """green wall: palms, bushes, big leaves"""
    r = random.Random(seed)
    wd = _mat("PWood5", lambda: noise_mat("PWood5", (0.34, 0.24, 0.15), (0.52, 0.38, 0.25), 3, bump=0.8, bscale=9))
    gm = _mat("PLeaf5", lambda: noise_mat("PLeaf5", (0.13, 0.32, 0.10), (0.30, 0.50, 0.17), 2.0))
    tm = _mat("Bush5", lambda: noise_mat("Bush5", (0.10, 0.28, 0.10), (0.26, 0.45, 0.17), 2.5, bump=1.0, bscale=3))
    for k in range(int(n * 0.36)):
        palm4(r.uniform(*xs), r.uniform(y[0] + 1, y[1]), r.uniform(0.85, 1.5) * big, wd, gm, r.uniform(-1.2, 1.2), seed * 50 + k)
    for k in range(n):
        q = r.uniform(0.8, 2.0) * big
        sphere(q, (r.uniform(*xs), r.uniform(y[0], y[1]), z + q * 0.35), tm, None, 14, 1.2, 1.0, 0.85)


def seated(P, N, at, face, dz=0.0, start=3.0, look=None, hands=None, parent=None):
    """sit() at any height: dz moves the seat (0 = chair of 0.46), hands in world places"""
    sit(P, N, at, face, 0.46, start, (lambda f: (lambda q: ((q[0][0], q[0][1], q[0][2] - dz), q[1]))(look(f))) if look else None, None if not hands else tuple((h[0], h[1], h[2] - dz) for h in hands))
    P.ob.location.z += dz
    if parent is not None:
        P.ob.parent = parent
    return P


def crv(pts, n=5):
    """smooth curve (Catmull-Rom) through the points"""
    P = [np.array(p, float) for p in pts]
    P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        for k in range(n):
            t = k / n
            a, b, c, d = P[i - 1:i + 3]
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out + [tuple(P[-2])]


def sib(f):
    """another scene file of this video as a module (its helpers); its shots do not get into the registry of the caller"""
    import importlib.util as iu
    p = _os.path.join(_R, "v5", "scenes", f + ".py")
    sp = iu.spec_from_file_location("sib_" + f, p)
    m = iu.module_from_spec(sp)
    keep = dict(SC)
    sp.loader.exec_module(m)
    SC.clear()
    SC.update(keep)
    return m


def tickmark(loc=(0, 0, 0), r=0.2, parent=None, col=(0.12, 0.72, 0.30), em=0.0):
    """white tick on a round green plate, front towards -y"""
    e = empty(loc, "Tick", parent)
    cyl(r, r * 0.22, (0, 0, 0), EM(f"TkGe{col}", col, em) if em else M(f"TkG{col}", col, 0.35, coat=0.5), (90, 0, 0), e, 40, bevel=r * 0.04)
    P = [(-0.52, 0.02), (-0.36, 0.18), (-0.12, -0.08), (0.38, 0.44), (0.54, 0.28), (-0.12, -0.40)]
    extrude([(x * r, y * r) for x, y in P][::-1], r * 0.08, (0, -r * 0.11, 0), EM("TkWe", (1.0, 1.0, 0.98), 1.3 * em) if em else M("TkW", (0.98, 0.98, 0.97), 0.4), (90, 0, 0), e, r * 0.01)
    return e
