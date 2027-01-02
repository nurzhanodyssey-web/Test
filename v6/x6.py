"""Scenes of the full video 6: timeline from the spoken words, cameras, pouring things, small helpers.
  @scene("d1") def d1(N): ...     in v6/c_*.py; rendered by v6/r7.py
  python3 v6/x6.py                prints the scene list and writes project6/timeline.json"""
import json
import math
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [p for p in (f"{R}/v6", f"{R}/v5", f"{R}/v4/scenes", f"{R}/v4", f"{R}/v3") if p not in sys.path]
FPS = 30
# id, kind (B = Blender, F = drawn insert), first words
LIST = """
d1 B If you said diamonds
d2 B So this one stays
b1 B Geneva Switzerland
b2 B Your red blood cells
b3 B They call it golden
v1 F To a vampire
b4 B But it's a terrible
b5 B So when he was
c1 B And right next to
c2 B The Secret Service hunted
c3 B Technically it's still
r1 B Next step Two
r2 B This is Najin
r3 B The last male
r4 B A year later he
r5 B That should be the
e1 B Higher One
e2 B First this ugly
e3 B And collectors still tell
e4 B Second the loneliest
e5 B They've been looking
e6 B And third the crystal
e7 B And here's the strange
z1 B So how do you
z2 B This is oganesson
z3 B And then it was
z4 B Nothing can be rarer
g1 B Deep inside Neptune
g2 B But there's one thing
h1 B So here it is
h2 B Yes Wood
h3 F Okay fine
h4 B Your table
h5 B So if you ever
h6 B Oh and there's one
"""
HOOKN = 595                                                                    # frames of the approved hook
TAIL = 4.2                                                                     # seconds after the last word


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def timeline(write=False):
    W = json.load(open(f"{R}/project6/words.json"))
    N = [norm(w["word"]) for w in W]
    out, pos = [], 0
    for ln in LIST.strip().splitlines():
        sid, kind, cue = ln.split(" ", 2)
        c = [norm(x) for x in cue.split()]
        k = next((k for k in range(pos, len(W)) if N[k:k + len(c)] == c), None)
        if k is None:
            raise SystemExit(f"cue not found: {ln}")
        out.append(dict(id=sid, kind=kind, i=k))
        pos = k + 1
    for a, s in enumerate(out):
        s["f0"] = HOOKN if a == 0 else round(max(W[s["i"]]["start"] - 0.16, W[s["i"] - 1]["end"] + 0.02) * FPS)
    end = round((W[-1]["end"] + TAIL) * FPS)
    for a, s in enumerate(out):
        s["f1"] = out[a + 1]["f0"] if a + 1 < len(out) else end
        s["n"] = s["f1"] - s["f0"]
        j = out[a + 1]["i"] if a + 1 < len(out) else len(W)
        s["words"] = [(w["word"], round(w["start"] * FPS - s["f0"] + 1, 1), round(w["end"] * FPS - s["f0"] + 1, 1)) for w in W[s["i"]:j]]
    if write:
        json.dump(out, open(f"{R}/project6/timeline.json", "w"), indent=0, ensure_ascii=False)
    return out


TL = {s["id"]: s for s in timeline()}
SCN = {}
CUR = {}


def scene(sid):
    def d(fn):
        SCN[sid] = fn
        return fn
    return d


def T(phrase, end=False, k=0):
    """frame (in the scene being built) where the k-th `phrase` starts to be said (end=True: is over)"""
    c = [norm(x) for x in phrase.split()]
    W = CUR["words"]
    n = 0
    for i in range(len(W)):
        if [norm(w[0]) for w in W[i:i + len(c)]] == c:
            if n == k:
                return W[i + len(c) - 1][2] if end else W[i][1]
            n += 1
    raise SystemExit(f"{CUR['id']}: not said here: {phrase}")


if __name__ == "__main__":
    L = timeline(True)
    for s in L:
        print(f"{s['id']} {s['kind']} {s['f0'] / FPS:7.2f}  {s['n']:4d} f {s['n'] / FPS:5.1f} s  {' '.join(w[0] for w in s['words'])[:110]}")
    print("end", L[-1]["f1"], f"{L[-1]['f1'] / FPS:.1f} s;", "3D frames", sum(s["n"] for s in L if s["kind"] == "B"))
    sys.exit()

_own = {k: globals()[k] for k in ("T", "TL", "SCN", "CUR", "R", "FPS", "norm", "scene", "timeline", "LIST", "HOOKN")}
from k5 import *  # noqa: E402,F401,F403
from k6 import *  # noqa: E402,F401,F403
import human  # noqa: E402
import k6  # noqa: E402
import kit3  # noqa: E402
import pr4  # noqa: E402,F401
import pr5  # noqa: E402,F401
from k6 import (B6, INK, INTER, S, bpy, bright, ease, empty, flat_mat, goldm, ink, key, light, link, mesh, new_mat, noise1, np, number, random, srgb, vis)  # noqa: E402,F401
from mathutils import Matrix, Quaternion, Vector  # noqa: E402,F401

globals().update(_own)
human.FPS = FPS
for _m in (pr4, pr5):
    if hasattr(_m, "FPS"):
        _m.FPS = FPS


def start(sid):
    """called by the renderer before the scene is built"""
    CUR.clear()
    CUR.update(TL[sid])
    return CUR["n"]


def setup(N, spp=None, blur=0.5, bounces=(5, 2, 3, 6, 16)):
    sc = k6.setup(N, spp, blur, (*bounces[:4], max(48, bounces[4])))             # many puffs of dust behind each other must not turn black
    S.update(cams=[], full=[])
    return sc


# ------------------------------------------------------------------ cameras
def fly(f0, f1, keys, smooth=5.0, drift=0.006, shakes=(), full=False, seed=0):
    """one continuous camera for the frames f0 <= f < f1; keys as in k6.flight (frame, loc, target, lens, focus or None, f-stop).
    full = every frame is rendered (fast movement), otherwise every second one"""
    bpy.ops.object.camera_add()
    c = bpy.context.object
    keys = [(k[0], k[1], k[2], k[3] if len(k) > 3 else 35, k[4] if len(k) > 4 else None, k[5] if len(k) > 5 else 8.0) for k in keys]
    F = np.array([k[0] for k in keys], float)
    A = np.array([[*k[1], *k[2], math.log(k[3]), math.log(k[4] or max(0.01, (Vector(k[2]) - Vector(k[1])).length)), math.log(k[5])] for k in keys], float)
    pad = 40
    a, b = int(math.floor(f0)) - 2, int(math.ceil(f1)) + 2
    fr = np.arange(a - pad, b + 1 + pad)
    if len(F) > 1:
        h = np.diff(F)
        dl = np.diff(A, axis=0) / h[:, None]
        m = np.zeros_like(A)
        m[0], m[-1] = dl[0], dl[-1]
        for j in range(1, len(F) - 1):
            p, q = dl[j - 1], dl[j]
            w1, w2 = 2 * h[j] + h[j - 1], h[j] + 2 * h[j - 1]
            ok = p * q > 0
            m[j][ok] = (w1 + w2) / (w1 / p[ok] + w2 / q[ok])
        P = np.empty((len(fr), A.shape[1]))
        for n, f in enumerate(fr):
            f = min(max(f, F[0]), F[-1])
            i = min(len(F) - 2, max(0, int(np.searchsorted(F, f, "right") - 1)))
            t, d = (f - F[i]) / h[i], h[i]
            P[n] = (2 * t**3 - 3 * t**2 + 1) * A[i] + (t**3 - 2 * t**2 + t) * m[i] * d + (-2 * t**3 + 3 * t**2) * A[i + 1] + (t**3 - t**2) * m[i + 1] * d
    else:
        P = np.repeat(A, len(fr), 0)
    if smooth:
        q = np.arange(-int(3 * smooth), int(3 * smooth) + 1)
        g = np.exp(-0.5 * (q / smooth) ** 2)
        g /= g.sum()
        P = np.stack([np.convolve(np.pad(P[:, j], len(q) // 2, "edge"), g, "valid") for j in range(P.shape[1])], 1)
    c.data.sensor_width, c.data.clip_start, c.data.clip_end = 36, 0.002, 4000
    c.data.dof.use_dof = True
    c.rotation_mode = "QUATERNION"
    fs = np.arange(a, b + 1)
    L, Q, X = [], [], []
    last = None
    for f in fs:
        v = P[f - fr[0]]
        loc, tg = Vector(v[:3]), Vector(v[3:6])
        d = (tg - loc).length
        t = f / FPS * 0.8 + seed * 7.3
        loc = loc + Vector((noise1(t, 1), noise1(t, 2), noise1(t, 3))) * drift * d
        for s0, amp, dur in shakes:
            if s0 <= f < s0 + dur:
                k = amp * math.exp(-4.0 * (f - s0) / dur)
                e = Vector((math.sin(f * 2.1), 0, math.cos(f * 2.6))) * k
                loc, tg = loc + e, tg + e * 0.4
        q = (tg - loc).to_track_quat("-Z", "Y")
        if last is not None and q.dot(last) < 0:
            q.negate()
        last = q
        L.append(tuple(loc))
        Q.append(tuple(q))
        X.append((math.exp(v[6]), math.exp(v[7]), math.exp(v[8])))
    X = np.array(X)
    curves(c, "location", fs, np.array(L))
    curves(c, "rotation_quaternion", fs, np.array(Q))
    curves(c.data, "lens", fs, X[:, 0])
    curves(c.data, "dof.focus_distance", fs, X[:, 1])
    curves(c.data, "dof.aperture_fstop", fs, X[:, 2])
    S["cams"].append((int(round(f0)), int(round(f1)), c))
    if full is True:
        S["full"].append((int(round(f0)), int(round(f1))))
    elif full:
        S["full"] += [tuple(int(round(z)) for z in q) for q in full]
    return c


def curves(o, path, frames, vals, lin=True):
    """dense keys written at once (much quicker than keyframe_insert); vals: (n,) or (n, k)"""
    vals = np.asarray(vals, float)
    V = vals[:, None] if vals.ndim == 1 else vals
    cont, attr = o, path
    if "." in path:
        h, attr = path.rsplit(".", 1)
        cont = o.path_resolve(h)
    for i in range(V.shape[1]):
        idx = -1 if vals.ndim == 1 else i
        if vals.ndim == 1:
            setattr(cont, attr, float(V[0, 0]))
        else:
            getattr(cont, attr)[i] = float(V[0, i])
        cont.keyframe_insert(attr, frame=float(frames[0]), index=idx)
    full = o.path_from_id(path) if isinstance(o, bpy.types.ShapeKey) else path
    for fc in kit3.fcurves(o):
        if fc.data_path == full:
            i = fc.array_index if vals.ndim > 1 else 0
            n = len(frames)
            kp = fc.keyframe_points
            kp.clear() if hasattr(kp, "clear") else None
            kp.add(n - len(kp))
            co = np.empty(2 * n, np.float32)
            co[::2], co[1::2] = frames, V[:, i]
            kp.foreach_set("co", co)
            kp.foreach_set("interpolation", np.full(n, 1 if lin else 0, np.int32))
            fc.update()


def track(o, fn, a=1, b=None, loc=True, rot=False, scale=False, step=1):
    """fn(f) -> dict(loc=, rot= (degrees), scale=) sampled into dense keys"""
    b = b or S["N"] + 2
    fs = list(range(int(a) - 1, int(b) + 1, step))
    D = [fn(f) for f in fs]
    if loc and "loc" in D[0]:
        curves(o, "location", fs, [d["loc"] for d in D])
    if "rot" in D[0]:
        curves(o, "rotation_euler", fs, np.radians([d["rot"] for d in D]))
    if "scale" in D[0]:
        curves(o, "scale", fs, [(d["scale"],) * 3 if isinstance(d["scale"], (int, float)) else d["scale"] for d in D])
    return o


def popin(o, f, s=None, dur=9):
    """appears with a small overshoot at frame f"""
    s0 = tuple(o.scale) if s is None else ((s,) * 3 if isinstance(s, (int, float)) else s)
    f = round(f)
    key(o, "scale", [(f - 1, tuple(x * 0.001 for x in s0), "BACK_OUT"), (f + dur, s0)])
    hide(o, f - 1)
    return o


def popout(o, f, dur=7):
    s0 = tuple(o.scale)
    key(o, "scale", [(f, s0, "BACK_IN"), (f + dur, tuple(x * 0.001 for x in s0))])
    hide(o, None, f + dur)


def hide(o, f0=None, f1=None):
    """o and everything that hangs on it is rendered only in [f0, f1)"""
    for x in [o, *o.children_recursive]:
        if not x.hide_render or x.animation_data:
            vis(x, None if f0 is None else round(f0), None if f1 is None else round(f1))


class Stage:
    """everything built between Stage(f0, f1) and .end() is rendered only in [f0, f1): sets of one scene do not show up behind each other"""
    def __init__(s, f0=None, f1=None):
        s.f0, s.f1, s.had = f0 and round(f0), f1 and round(f1), {o.name for o in bpy.data.objects}

    def end(s):
        for o in list(bpy.data.objects):
            if o.name in s.had or o.type == "CAMERA" or o.users == 0:
                continue
            fc = next((c for c in kit3.fcurves(o) if c.data_path == "hide_render"), None) if o.animation_data and o.animation_data.action else None
            if fc is None:
                if not o.hide_render:
                    vis(o, s.f0, s.f1)
                continue
            K = sorted((k.co[0], k.co[1] > 0.5) for k in fc.keyframe_points)
            at = lambda f: [v for t, v in K if t <= f][-1] if f >= K[0][0] else K[0][1]   # noqa: E731, B023
            a, b = s.f0 if s.f0 is not None else -20, s.f1 if s.f1 is not None else 10 ** 6
            new = ([(-20, True)] if s.f0 is not None else []) + [(a, at(a))] + [(t, v) for t, v in K if a < t < b] + ([(b, True)] if s.f1 is not None else [])
            o.animation_data.action.fcurves.remove(fc) if hasattr(o.animation_data.action, "fcurves") else _rmfc(o, fc)
            key(o, "hide_render", [(t, v, "CONSTANT") for t, v in new])


FRAMES = None                                                                    # test pictures only: the frames asked for


def part(f0=None, f1=None):
    """a set of its own, built at once by the decorated function and seen only in [f0, f1); left out when a test picture does not need it"""
    def d(fn):
        if FRAMES is None or any((f0 or 0) <= f + 1 and f - 1 < (f1 or 10 ** 6) for f in FRAMES):
            st = Stage(f0, f1)
            fn()
            st.end()
        return fn
    return d


def _rmfc(o, fc):
    for la in o.animation_data.action.layers:
        for st in la.strips:
            for cb in st.channelbags:
                if any(c == fc for c in cb.fcurves):
                    cb.fcurves.remove(fc)
                    return


def hideP(P, f0=None, f1=None):
    for x in P.parts:
        if not x.hide_render:
            vis(x, None if f0 is None else round(f0), None if f1 is None else round(f1))


def emit6(name, col, s=1.0, shadow=True):
    m = bpy.data.materials.get(name)
    return m or kit3.emit(name, col, s)


def mat6(name, col, rough=0.45, spec=0.4, **k):
    return bpy.data.materials.get(name) or flat_mat(name, col, rough, spec, **k)


# ------------------------------------------------------------------ hundreds of things that fall and pile up
def pour(src, n, r, f0, f1, emitf, N, obstacles=(), box=None, seed=1, g=-9.8, fric=0.55, name="Pour", spin=6.0, sub=4, scale=(0.85, 1.15), cache=None, flat=False, floor=0.0, stick=0.0):
    """n copies of the object data `src` come out between f0 and f1: emitf(k, u, rnd) -> (pos, velocity); they collide as balls of radius r with each other,
    with the floor and with obstacles [(x, y, radius, height)] (upright capsules; fn(f) -> list is allowed). Returns the object with the instances"""
    os.makedirs(f"{R}/renders6/cache", exist_ok=True)
    p = f"{R}/renders6/cache/{cache}.npz" if cache else None
    if p and os.path.exists(p):
        z = np.load(p)
        K, born, rest = z["K"].astype(float), z["born"], z["rest"]
    else:
        from scipy.spatial import cKDTree
        rnd = np.random.default_rng(seed)
        born = np.sort(rnd.uniform(f0, f1, n))
        X, V = np.zeros((n, 3)), np.zeros((n, 3))
        for k in range(n):
            X[k], V[k] = emitf(k, (born[k] - f0) / max(1, f1 - f0), rnd)
        K, rest = [], np.full(n, float(N + 2))
        dt = 1 / FPS / sub
        still = np.zeros(n, int)
        for f in range(int(f0), N + 4):
            obs = obstacles(f) if callable(obstacles) else obstacles
            for s in range(sub):
                on = born <= f + s / sub
                ii = np.flatnonzero(on)
                if len(ii) == 0:
                    continue
                x, v = X[ii], V[ii]
                v[:, 2] += g * dt
                q = x + v * dt
                for it in range(3):
                    if len(ii) > 1:
                        pr = cKDTree(q).query_pairs(2 * r, output_type="ndarray")
                        if len(pr):
                            d = q[pr[:, 0]] - q[pr[:, 1]]
                            l = np.linalg.norm(d, axis=1) + 1e-9  # noqa: E741
                            c = (d / l[:, None]) * ((2 * r - l) * 0.42)[:, None]
                            np.add.at(q, pr[:, 0], c)
                            np.add.at(q, pr[:, 1], -c)
                    for ox, oy, orad, oh in obs:
                        d = q[:, :2] - (ox, oy)
                        l = np.linalg.norm(d, axis=1) + 1e-9  # noqa: E741
                        hit = (l < orad + r) & (q[:, 2] < oh)
                        q[hit, :2] += d[hit] / l[hit, None] * (orad + r - l[hit])[:, None]
                    if box:
                        x0, x1, y0, y1, h = box
                        low = q[:, 2] < h
                        q[low, 0] = np.clip(q[low, 0], x0 + r, x1 - r)
                        q[low, 1] = np.clip(q[low, 1], y0 + r, y1 - r)
                    q[:, 2] = np.maximum(q[:, 2], floor + r * (0.5 if flat else 0.9))
                if stick:                                                      # things that touch others and hardly move stay where they are: steep heaps
                    d = q - x
                    sl = (np.abs(d[:, 2] - v[:, 2] * dt) > 0.02 * r) & (np.hypot(d[:, 0], d[:, 1]) < stick * r)
                    q[sl, :2] = x[sl, :2] + 0.10 * d[sl, :2]
                nv = (q - x) / dt
                touch = np.abs(nv[:, 2] - v[:, 2]) > 0.25
                nv[touch] *= np.array([1 - fric * 0.30, 1 - fric * 0.30, 0.45])
                sp = np.linalg.norm(nv, axis=1)
                nv[sp > 14] *= (14 / sp[sp > 14])[:, None]
                X[ii], V[ii] = q, nv
            sp = np.linalg.norm(V, axis=1)
            still = np.where((born < f - 2) & (sp < 0.35), still + 1, 0)
            rest = np.where((still == 3) & (rest > N), f, rest)
            K.append(X.copy())
        K = np.array(K)
        if p:
            np.savez_compressed(p, K=K.astype(np.float32), born=born, rest=rest)
    me = bpy.data.meshes.new(name)
    Kf = K.copy()
    for k in range(n):                                                         # before it is born a thing waits far below the floor
        b = int(math.ceil(born[k])) - int(f0)
        if b > 0:
            Kf[:b, k] = K[min(b, len(K) - 1), k]
    me.from_pydata([tuple(v) for v in Kf[0]], [], [])
    rnd = np.random.default_rng(seed + 5)
    for nm, a, t in (("born", born, "FLOAT"), ("rest", rest, "FLOAT"), ("s", rnd.uniform(*scale, n), "FLOAT"), ("a0", rnd.uniform(0, 6.28, n), "FLOAT"), ("w", rnd.uniform(-spin, spin, n) / FPS, "FLOAT")):
        me.attributes.new(nm, t, "POINT").data.foreach_set("value", np.asarray(a, np.float32))
    ax = rnd.normal(size=(n, 3))
    if flat:
        ax = ax * 0.10 + np.array([0, 0, 1.0])
    ax /= np.linalg.norm(ax, axis=1)[:, None]
    me.attributes.new("ax", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", ax.astype(np.float32).ravel())
    o = link(bpy.data.objects.new(name, me))
    o.shape_key_add(name="Basis", from_mix=False)
    last = len(K) - 1
    mv = np.abs(np.diff(K, axis=0)).max((1, 2))
    st = 1
    fr = [i for i in range(0, last + 1, st) if i == 0 or mv[max(0, i - 1)] > 1e-4 or i == last]
    for a, i in enumerate(fr):
        kb = o.shape_key_add(name=f"k{i}", from_mix=False)
        kb.data.foreach_set("co", Kf[i].astype(np.float32).ravel())
        q = [(int(f0) + (fr[a - 1] if a else i - 1), 0.0), (int(f0) + i, 1.0), (int(f0) + (fr[a + 1] if a + 1 < len(fr) else i + 1), 0.0 if a + 1 < len(fr) else 1.0)]
        for f, v in q:
            kb.value = v
            kb.keyframe_insert("value", frame=f)
    kit3.linear(o.data.shape_keys)
    instancer(o, src)
    return o


def instancer(o, src):
    """geometry nodes: a copy of src on every point, tumbling until the frame `rest`"""
    ng = bpy.data.node_groups.new("Inst", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes.new, ng.links.new
    gi, go = N("NodeGroupInput"), N("NodeGroupOutput")
    ip, oi, tm = N("GeometryNodeInstanceOnPoints"), N("GeometryNodeObjectInfo"), N("GeometryNodeInputSceneTime")
    oi.inputs["Object"].default_value = src
    oi.inputs["As Instance"].default_value = True

    def at(n, t="FLOAT"):
        a = N("GeometryNodeInputNamedAttribute")
        a.data_type = t
        a.inputs["Name"].default_value = n
        return next(s for s in a.outputs if s.name == "Attribute" and s.enabled)

    def M(op, a, b=None):
        m = N("ShaderNodeMath")
        m.operation = op
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                L(v, m.inputs[i])
        return m.outputs[0]
    fr = tm.outputs["Frame"]
    left = M("MAXIMUM", M("SUBTRACT", at("rest"), fr), 0.0)
    ang = M("ADD", at("a0"), M("MULTIPLY", at("w"), left))
    ro = N("FunctionNodeAxisAngleToRotation")
    L(at("ax", "FLOAT_VECTOR"), ro.inputs["Axis"])
    L(ang, ro.inputs["Angle"])
    sel = M("LESS_THAN", at("born"), fr)
    L(gi.outputs[0], ip.inputs["Points"])
    L(sel, ip.inputs["Selection"])
    L(oi.outputs["Geometry"], ip.inputs["Instance"])
    L(ro.outputs[0], ip.inputs["Rotation"])
    L(at("s"), ip.inputs["Scale"])
    L(ip.outputs[0], go.inputs[0])
    md = o.modifiers.new("Inst", "NODES")
    md.node_group = ng
    src.hide_render = True
    return md


def scatter(src, P, S_=None, rot=None, name="Scat", seed=3):
    """static copies of src on the points P"""
    n = len(P)
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, p)) for p in P], [], [])
    r = np.random.default_rng(seed)
    for nm, a in (("born", np.full(n, -1e6)), ("rest", np.zeros(n)), ("s", np.full(n, 1.0) if S_ is None else S_), ("a0", r.uniform(0, 6.28, n) if rot is None else rot), ("w", np.zeros(n))):
        me.attributes.new(nm, "FLOAT", "POINT").data.foreach_set("value", np.asarray(a, np.float32))
    me.attributes.new("ax", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", np.tile([0, 0, 1.0], n).astype(np.float32))
    o = link(bpy.data.objects.new(name, me))
    instancer(o, src)
    return o
