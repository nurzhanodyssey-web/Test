"""Finds out when every drawn element of a shot appears: runs the shot's drawing function on a few frames with all
drawing methods wrapped, and writes project3/cues.json: {shot: [[what, t0, d, text, x, y, size, line], ...]}
  python3 v3/cues3.py [ids]        (no ids = all shots; results are merged into the file)"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import inspect
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import importlib  # noqa: E402
import kit2  # noqa: E402
import ov3  # noqa: E402

ov3.load()
import d2  # noqa: E402,F401

sys.path.insert(0, f"{R}/v4")
MODS = [importlib.import_module(m) for m in (("e_a", "ov4") if VID == "4" else ("d2_a", "d2_b", "d2_c", "d2_d", "ov_shots"))]
OWN = ("e_a", "ov4") if VID == "4" else ("d2_", "ov_")
LOG, DEPTH = [], [0]
METH = "text marker circle cross strike arrow price count lab cap note timer spell tag pin hop dash".split()
FUNS = "fly slam bubble cnt dim face reign".split()


def wrap(fn, name):
    sig = inspect.signature(fn)

    def g(*a, **k):
        if DEPTH[0] == 0:
            b = sig.bind(*a, **k)
            b.apply_defaults()
            p = b.arguments
            t0 = p.get("t0")
            x, y = p.get("x"), p.get("y")
            if name in ("circle",):
                s = f"{p['rx']:.0f}x{p['ry']:.0f}"
            elif name in ("marker", "dash"):
                P = np.array(p.get("pts", p.get("P")), float)
                s = f"{np.hypot(*np.diff(P, axis=0).T).sum():.0f}"
                x, y = P.mean(axis=0)
            else:
                s = str(p.get("s", p.get("label", p.get("name", ""))) or "")
            d = p.get("d")
            LOG.append([name, None if t0 is None else round(float(t0), 3), None if d is None else round(float(d), 3), s.replace("\n", " ")[:40],
                        None if x is None else int(x), None if y is None else int(y), p.get("size") and int(p["size"]), sys._getframe(1).f_lineno])
        DEPTH[0] += 1
        try:
            return fn(*a, **k)
        finally:
            DEPTH[0] -= 1
    return g


for C in (ov3.Cv, kit2.D):
    for n in METH:
        if n in C.__dict__:
            setattr(C, n, wrap(C.__dict__[n], n))
for n in FUNS:
    src = next((getattr(m, n) for m in MODS if hasattr(m, n)), None)
    if src:
        w = wrap(src, n)
        for m in MODS:
            if hasattr(m, n):
                setattr(m, n, w)
_k = ov3.Cv.k


def k_(self, t0, d=0.35, kind="out"):
    fr = sys._getframe(1)
    if DEPTH[0] == 0 and os.path.basename(fr.f_code.co_filename)[:3] in OWN:
        LOG.append(["k", round(float(t0), 3), round(float(d), 3), str(kind), None, None, None, fr.f_lineno])
    return _k(self, t0, d, kind)


ov3.Cv.k = k_


_p = ov3.Cv.p


def p_(self, name):
    try:
        q = _p(self, name)
    except Exception:
        q = None
    return q if q is not None or self.trk else (960.0, 540.0, 5.0, 110.0, 110.0)


ov3.Cv.p = p_


def main():
    TL = {s["id"]: s for s in json.load(open(f"{R}/{PROJ}/timeline.json"))}
    ids = sys.argv[1:] or list(TL)
    P = f"{R}/{PROJ}/cues.json"
    out = {}
    base = np.zeros((1080, 1920, 3), np.uint8)
    for i in ids:
        sh = TL[i]
        LOG.clear()
        J = f"{R}/{REN}/b/{i}.json"
        trk = json.load(open(J)) if os.path.exists(J) else {}
        for q in (0.12, 0.3, 0.48, 0.66, 0.84, 1.0):
            f = max(1, round(q * sh["n"]))
            DEPTH[0] = 0
            try:
                if i in kit2.SHOTS:
                    d2.frame(i, f)
                elif i in ov3.OV:
                    ov3.draw(i, base, f, sh, trk)
            except Exception as e:
                LOG.append(["ERR", 0, 0, f"{type(e).__name__}: {e}"[:80], None, None, None, 0])
        seen, L = set(), []
        for c in LOG:
            key = (c[0], None if c[1] is None else round(c[1], 1), c[3], c[7] if c[0] == "k" else 0)
            if key not in seen:
                seen.add(key)
                L.append(c)
        out[i] = sorted(L, key=lambda c: -1 if c[1] is None else c[1])
        print(i, len(L), flush=True)
    old = json.load(open(P)) if os.path.exists(P) else {}
    old.update(out)
    json.dump(old, open(P + ".tmp%d" % os.getpid(), "w"))
    os.replace(P + ".tmp%d" % os.getpid(), P)


if __name__ == "__main__":
    main()
