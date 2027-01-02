"""What moves when: builds a scene without rendering it and writes down every event that deserves a sound.
  python3 v6/ev7.py <scene> [...]      -> renders6/ev/<scene>.json  and a readable list .txt"""
import glob
import importlib
import json
import math
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v3"]
LOG = []
WATCH = ("popin", "popout", "dust", "pour", "vapor", "sparks8", "beam8", "flame6", "door6", "flipnum", "stream6", "press", "balance6", "rocket8", "perform", "hopseg", "runner", "drop", "mood", "cuts",
         "pull10", "tipkeys", "fan", "atom8", "phone6", "screen10", "subscribe10", "bin10", "germ", "flowtube", "patient", "swimmer", "fire", "live", "cyclotron", "stopwatch8", "calendar8", "live", "stream6", "belt6")


def brief(x):
    if hasattr(x, "name") and hasattr(x, "bl_rna"):
        return x.name
    if isinstance(x, float):
        return round(x, 2)
    if isinstance(x, (int, str, bool)) or x is None:
        return x
    if isinstance(x, (list, tuple)):
        return [brief(a) for a in list(x)[:14]]
    return type(x).__name__ if not callable(x) else "fn"


def where():
    f = sys._getframe(2)
    while f:
        b = os.path.basename(f.f_code.co_filename)
        if b.startswith("c_"):
            return f"{b}:{f.f_lineno}"
        f = f.f_back
    return ""


def wrap(nm, fn):
    def w(*a, **k):
        o = fn(*a, **k)
        LOG.append(dict(fn=nm, a=[brief(x) for x in a[:9]], k={q: brief(v) for q, v in k.items()}, at=where(), o=a[0].name if nm in ("popin", "popout") else None))
        return o
    return w


def main(sid):
    import x6
    bpy = x6.bpy
    for p in sorted(glob.glob(f"{R}/v6/c_*.py")):
        if f'scene("{sid}")' in open(p).read():
            importlib.import_module(os.path.basename(p)[:-3])
    done = {}
    for m in list(sys.modules.values()):
        if not str(getattr(m, "__file__", "") or "").startswith(R):
            continue
        for nm in WATCH:
            fn = m.__dict__.get(nm)
            if callable(fn) and getattr(fn, "__name__", "") != "w":
                done.setdefault(id(fn), wrap(nm, fn))
                setattr(m, nm, done[id(fn)])
    N = x6.start(sid)
    x6.SCN[sid](N)
    sc = bpy.context.scene
    from bpy_extras.object_utils import world_to_camera_view as w2c
    from mathutils import Vector
    import kit3
    E = []
    cams = x6.S["cams"]

    def cam(f):
        return next((c for a, b, c in cams if a <= f < b), cams[-1][2])
    for a, b, c in cams:                                                        # the camera itself
        E.append(dict(f=a, kind="cut", n=f"{a}-{b}"))
        K = {(fc.data_path, fc.array_index): fc for fc in kit3.fcurves(c)}
        D = {fc.data_path: fc for fc in kit3.fcurves(c.data)}
        fs = range(max(1, a), min(N, b))
        P = [Vector([K[("location", i)].evaluate(f) for i in range(3)]) for f in fs]
        Q = [[K[("rotation_quaternion", i)].evaluate(f) for i in range(4)] for f in fs]
        d = [max(0.02, D["dof.focus_distance"].evaluate(f)) if "dof.focus_distance" in D else 5 for f in fs]
        v = [0.0]
        for i in range(1, len(P)):
            an = 2 * math.acos(min(1, abs(sum(x * y for x, y in zip(Q[i], Q[i - 1])))))
            v.append((P[i] - P[i - 1]).length / (0.5 * (d[i] + d[i - 1])) * 0.8 + an)
        for i in range(2, len(v) - 2):
            lo, hi = max(0, i - 9), min(len(v), i + 10)
            if v[i] > 0.035 and v[i] == max(v[lo:hi]):
                fw = (P[i] - P[i - 1]).dot(Vector(P[i] - P[i - 1]).normalized()) if (P[i] - P[i - 1]).length else 0
                j0 = i
                while j0 > 0 and v[j0] > v[i] * 0.35:
                    j0 -= 1
                j1 = i
                while j1 < len(v) - 1 and v[j1] > v[i] * 0.35:
                    j1 += 1
                E.append(dict(f=fs[i], kind="cam", v=round(v[i], 3), n=f"{fs[j0]}-{fs[j1]}"))
                del fw
    for o in bpy.data.objects:                                                  # things that fall and land
        if o.type == "CAMERA" or not o.animation_data or not o.animation_data.action:
            continue
        fc = next((c for c in kit3.fcurves(o) if c.data_path == "location" and c.array_index == 2), None)
        if not fc:
            continue
        z = [fc.evaluate(f) for f in range(0, N + 2)]
        s = max(1e-6, max(z) - min(z))
        if s < 0.04:
            continue
        for f in range(3, N):
            v0, v1 = z[f - 1] - z[f - 2], z[f] - z[f - 1]
            if v0 < -0.05 and v1 > v0 * 0.25 and v0 <= z[f - 2] - z[f - 3] + 0.02 and s > 0.15:
                E.append(dict(f=f, kind="land", n=o.name, v=round(-v0, 3), ob=o.name))
    for q in LOG:
        nm = q["fn"]
        if nm in ("popin", "popout"):
            E.append(dict(f=round(q["a"][1]) if isinstance(q["a"][1], (int, float)) else 0, kind=nm, n=q["o"], ob=q["o"], at=q["at"]))
        elif nm == "dust":
            E.append(dict(f=round(q["a"][1]), kind="dust", n=str(q["a"][2:]) + str(q["k"] or ""), pos=q["a"][0], at=q["at"]))
        elif nm == "pour":
            E.append(dict(f=round(q["a"][3]), f1=round(q["a"][4]), kind="pour", n=f"{q['a'][0]} n={q['a'][1]}", at=q["at"]))
        else:
            E.append(dict(f=0, kind="call", n=f"{nm} {q['a']} {q['k'] or ''}"[:420], at=q["at"]))
    E = [e for e in E if e["f"] <= N]
    # where on the screen
    for f in sorted({e["f"] for e in E if e.get("ob") or e.get("pos")}):
        if f < 1:
            continue
        sc.frame_set(f + 3)
        c = cam(f)
        for e in E:
            if e["f"] != f:
                continue
            ob = bpy.data.objects.get(e.get("ob") or "")
            p = Vector(e["pos"][:3]) if e.get("pos") and all(isinstance(t, (int, float)) for t in e["pos"]) else ob.matrix_world.translation if ob else None
            if p is None:
                continue
            v = w2c(sc, c, p)
            e["x"], e["y"], e["d"] = round(v.x, 2), round(v.y, 2), round(v.z, 2)
            if ob and ob.type == "MESH" and ob.data.vertices:
                dims = ob.dimensions
                e["s"] = round(max(dims) / max(0.01, v.z), 3)
                m = ob.active_material
                e["m"] = m.name if m else ""
            elif ob:
                ch = [x for x in ob.children_recursive if x.type == "MESH"]
                e["m"] = ",".join(sorted({x.active_material.name for x in ch if x.active_material})[:4])
    E.sort(key=lambda e: (e["f"], e["kind"]))
    os.makedirs(f"{R}/renders6/ev", exist_ok=True)
    json.dump(dict(n=N, e=E), open(f"{R}/renders6/ev/{sid}.json", "w"), indent=0)
    with open(f"{R}/renders6/ev/{sid}.txt", "w") as h:
        W = [(a, w) for w, a, _ in x6.CUR["words"]]

        def said(to):
            o = []
            while W and W[0][0] <= to:
                o.append(f"{W[0][1]}({W[0][0]:.0f})")
                W.pop(0)
            if o:
                h.write("      » " + " ".join(o) + "\n")
        for e in E:
            said(e["f"])
            h.write(f"{e['f']:5d} {e['kind']:7s} {e['n']}" + "".join(f" {k}={e[k]}" for k in ("v", "f1", "x", "y", "d", "s", "m", "at") if k in e) + "\n")
        said(1e9)
    print(sid, len(E), "events", flush=True)


if len(sys.argv) > 2:
    import subprocess
    for s in sys.argv[1:]:
        r = subprocess.run([sys.executable, __file__, s], capture_output=True, text=True)
        print((r.stdout.strip().splitlines() or ["?"])[-1], "" if r.returncode == 0 else r.stderr[-400:], flush=True)
else:
    main(sys.argv[1])
