"""The ladder of lies: contiguous green steps with cardboard cut-outs from the 2D scenes; our man rides up with the steps."""
import os as _os
import sys as _sys

_R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_sys.path[:0] = [p for p in (_os.path.join(_R, "v4"), _os.path.join(_R, "v3")) if p not in _sys.path]
from pr4 import *  # noqa: E402,F401,F403
from pr4 import _mat  # noqa: E402,F401
import json  # noqa: E402

SP5 = 2.62
CW5 = 2.5
ORD5 = ["lustig", "demara", "macg", "turk", "ponzi", "moon", "spag", "pilt", "minc", "dona", "top"]
X5 = {k: i * SP5 for i, k in enumerate(ORD5)}
H5 = dict(lustig=0.55, demara=1.35, macg=2.25, turk=3.2, ponzi=4.25, moon=5.4, spag=6.65, pilt=8.0, minc=9.5, dona=11.1, top=13.4)
LB5 = dict(lustig="1 man", demara="1 warship", macg="250 settlers", turk="80 years", ponzi="30,000 wallets", moon="a city", spag="8 million", pilt="science", minc="Hitler", dona="a continent", top="everyone")
ST5 = json.load(open(_R + "/assets/tex5/st.json"))
TH5 = dict(lustig=2.15, demara=2.15, macg=2.3, turk=2.1, ponzi=2.25, moon=2.1, spag=2.3, pilt=2.0, minc=1.9, dona=2.3)


def standee(k, loc=(0, 0, 0), h=2.2, parent=None, rz=0):
    """cardboard cut-out with a printed front, `h` tall"""
    D = ST5[k]
    e = empty(loc, "St_" + k, parent)
    e.rotation_euler.z = math.radians(rz)
    P = [(x * h, y * h) for x, y in D["pts"]]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    extrude(P, 0.07, (0, 0.035, 0), M("CardW", (0.90, 0.89, 0.85), 0.8, 0.15), (90, 0, 0), e)
    m = _mat("StM" + k, lambda: img_mat("StM" + k, _os.path.join(_R, "assets", "tex5", f"st_{k}.png"), 0.62, 0.25))
    n, w = len(P), D["w"] * h
    mesh("Front", [(x, y, 0) for x, y in P], [tuple(range(n))], m, (0, -0.0375, 0), False, e, uv=[(x / w + 0.5, y / h) for x, y in P], rot=(90, 0, 0))
    for s in (-1, 1):                                                    # feet
        extrude([(0.03, 0), (0.62, 0), (0.03, 0.75)], 0.05, (s * w * 0.20 + 0.025, 0, 0), M("CardF", (0.72, 0.64, 0.52), 0.85, 0.1), (90, 0, 90), e)
    return e


def step5(k, H=None, label=True, thing=True, x=None):
    """one step. H = None (stands) or fn(frame) -> height. returns (top empty, standee)"""
    x = X5[k] if x is None else x
    fn = H or (lambda f: H5[k])
    m = flat_mat("Green5", GREEN, 0.5, 0.25)
    o = box((CW5, 2.4, 1.0), (x, 0, 0), m, 0.0, origin="b", name="Step")
    top = empty((x, 0, 0), "Top")
    t = None
    lh = 0.40 if H5[k] > 0.7 else 0.30
    if label:
        ink = flat_mat("Ink", (0.03, 0.03, 0.035), 0.6)
        s = LB5[k]
        t = text(s, (x, -1.2 - 0.012, 0), min(lh, 3.9 / len(s)) if len(s) > 8 else lh, ink, ext=0.006)
        lh = min(lh, 3.9 / len(s)) if len(s) > 8 else lh
    if H:
        anim(o, "scale", lambda f: (1, 1, max(0.02, fn(f))), 1, None)
        anim(top, "location", lambda f: (x, 0, fn(f)), 1, None)
        if t:
            anim(t, "location", lambda f: (x, -1.212, max(-1.0, fn(f) - lh * 1.25)), 1, None)
    else:
        o.scale.z = H5[k]
        top.location.z = H5[k]
        if t:
            t.location.z = H5[k] - lh * 1.25
    st = standee(k, (0, 0.62, 0), TH5[k], top) if thing and k != "top" else None
    return top, st


def lad5(N, upto="dona", items=None, energy=2.35, sun=(46, 0, -40), H=None, hide=(), labels=True):
    """the ladder world. H = {key: fn(frame) -> height}"""
    ladder(N, sun, None, energy)
    L = items or ORD5[:ORD5.index(upto) + 1]
    out = {k: step5(k, (H or {}).get(k), labels, k not in hide) for k in L}
    S["lad"] = out
    return out


def rise(a, b, f0, d=16, kind="s"):
    return lambda f: a + (b - a) * ease(min(1, max(0, (f - f0) / d)), kind)


def lift(k0, k1, f0, f1, d=16):
    """the next step comes up to the level of the old one at f0.., waits for him, goes on up at f1"""
    a, b = H5[k0], H5[k1]
    p, q = rise(0.02, a, f0, d), rise(0, b - a, f1, d + 2)
    return lambda f: p(f) + q(f)


def popst(st, f0, dur=9):
    """the cut-out flips up from the floor of the step"""
    if st is None:
        return
    anim(st, "rotation_euler", lambda f: (math.radians(-88 * (1 - ease(min(1, max(0, (f - f0) / dur)), "back"))) * -1, 0, 0), 1, None)
    for q in st.children:
        show(q, max(1, int(f0)))


def cross(P, k0, k1, f0, f1, N, fn, y=-0.62, x0=0.35, x1=-0.35):
    """he stands on step k0, walks over to k1 between f0 and f1, and rides up with it (fn = height of k1)"""
    xa, xb = X5[k0] + x0, X5[k1] + x1
    b = P.ob.location.copy()
    n = lambda f: S2(f, f0, f1)  # noqa: E731
    anim(P.ob, "location", lambda f: (b.x + (xb - xa) * n(f), b.y, b.z + (fn(f) - H5[k0] if n(f) > 0.5 else 0.0)), 1, None)


def cloth5(loc, s=1.0, h=2.35, w=0.95):
    """red cloth over the thing on the top step"""
    e = empty(loc, "Veil5")
    e.scale = (s,) * 3
    V, F = [], []
    n, k = 140, 34
    for i in range(k + 1):
        t = i / k
        for j in range(n):
            a = 2 * math.pi * j / n
            if t < 0.20:
                q = t / 0.20
                ww, d, z = w * q ** 0.55, 0.30 * q ** 0.7, h - 0.05 * q ** 3
            else:
                q = (t - 0.20) / 0.80
                ww, d, z = w + 0.20 * q ** 1.4, 0.30 + 0.26 * q, (h - 0.05) * (1 - q)
            c_, s_ = math.cos(a), math.sin(a)
            r = 1 / max(abs(s_) ** 4 + abs(c_) ** 4, 1e-6) ** 0.25           # a rounded box, not an ellipse
            r = 1 + (r - 1) * 0.75
            f = 1 + (0.055 * math.sin(a * 11 + 1.5 * math.sin(a * 2)) + 0.03 * math.sin(a * 23 + 1)) * max(0, (t - 0.16)) * 1.6
            V.append((ww * f * r * s_, -d * f * r * c_, max(0.012, z)))
    for i in range(k):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    o = mesh("Cloth", V, F, cloth_mat("VeilC", (0.72, 0.05, 0.08), folds=0.25), parent=e, sub=1, solid=0.01)
    return e, o


def phone5(loc, h=2.3, parent=None, img="terms.png"):
    """a phone as tall as a man, with the terms on it"""
    e = empty(loc, "Phone5", parent)
    w = h * 0.488
    P = [(x, y + h / 2) for x, y in rrect(w, h, 0.17, 8)]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) < 0:
        P = P[::-1]
    extrude(P, 0.14, (0, 0.07, 0), M("PhB", (0.045, 0.045, 0.055), 0.25, 0.6, coat=0.6), (90, 0, 0), e, 0.02)
    m = _mat("PhS" + img, lambda: img_mat("PhS" + img, _os.path.join(_R, "assets", "tex5", img), 0.25, 0.3, emission=0.75))
    ww, hh = w * 0.915, h * 0.955
    Q = [(x, y + h / 2) for x, y in rrect(ww, hh, 0.13, 8)]
    if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(Q, Q[1:] + Q[:1])) < 0:
        Q = Q[::-1]
    mesh("Scr", [(x, y, 0) for x, y in Q], [tuple(range(len(Q)))], m, (0, -0.0735, 0), False, e, uv=[(x / ww + 0.5, (y - h / 2) / hh + 0.5) for x, y in Q], rot=(90, 0, 0))
    return e


def rider(N, k0, k1, f0, f1, fn, face0=14, face1=14, look=None, y=-0.66, x0=0.45, x1=-0.72, start=5.0, ik=None):
    """our man stands on k0, walks over to k1 (frames f0..f1), rides up with it. fn = height of the step k1"""
    P = hero()
    P.mocap("77_02", 1, N + 2, start=start, face=face0, at=(0, 0), inplace=True, look=look, ik=ik)
    d = X5[k1] + x1 - X5[k0] - x0
    sp = max(0.9, d / ((f1 - f0) / 24) / 1.16)
    Q = hero("Walk")
    Q.mocap("104_19", 1, N + 2, start=1.5, face=90, at=(0, 0), inplace=True, speed=sp)
    blend(P, Q, f0 - 4, f0 + 5)
    if f1 < N - 4:
        R_ = hero("End")
        R_.mocap("77_02", 1, N + 2, start=start + 2, face=face1, at=(0, 0), inplace=True, look=look, ik=ik)
        blend(P, R_, f1 - 5, f1 + 6)
    b = P.ob.location.copy()
    e = lambda f: S2(f, f0 - 2, f1 + 2) * 0.35 + min(1, max(0, (f - f0) / (f1 - f0))) * 0.65  # noqa: E731

    def at(f):
        x = X5[k0] + x0 + d * e(f)
        on = x > X5[k1] - CW5 / 2 - 0.02
        return (x, y, b.z + (fn(f) if on else H5[k0]))
    anim(P.ob, "location", at, 1, None)
    return P


def onstep(N, k, x=-0.72, y=-0.66, face=14, fn=None, start=5.0, name="Hero", clip="77_02", **kw):
    """our man stands on one step (and goes up with it if fn is given)"""
    P = hero(name)
    P.mocap(clip, 1, N + 2, start=start, face=face, at=(0, 0), inplace=True, **kw)
    b = P.ob.location.copy()
    z = fn or (lambda f: H5[k])
    if fn:
        anim(P.ob, "location", lambda f: (X5[k] + x, y, b.z + z(f)), 1, None)
    else:
        P.ob.location = (X5[k] + x, y, b.z + H5[k])
    return P
