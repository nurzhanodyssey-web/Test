"""Render one 3D shot of video 3:  python3 v3/r3.py <shot_id> [--still F ...] [--n N]
Every 2nd frame is path traced (EXR with motion vectors); v3/post3.py rebuilds the frames in between.
<shot_id>__e renders the other half of the frames too and weaves them into the finished clip (for shots with fast motion).
<shot_id>__p does this only for the stretches listed for the shot in project3/parts.json ({id: [[first, last], ...]}, even frames)."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import glob
import importlib
import json
import os
import subprocess
import sys
import time

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
sys.path.insert(0, os.path.join(V3, "scenes"))
if VID != "3":
    sys.path.insert(0, os.path.join(V, "scenes"))
OUT = os.path.join(R, REN)


def find(sid):
    for f in sorted(glob.glob(os.path.join(V, "scenes", "?_*.py"))):
        if f"\"{sid}\"" not in open(f).read():
            continue
        mod = importlib.import_module(os.path.basename(f)[:-3])
        if sid in mod.SCENES:
            return mod.SCENES[sid]
    return None


def shot(sid):
    tl = {s["id"]: s for s in json.load(open(os.path.join(R, PROJ, "timeline.json")))}
    return tl[sid]


def tracks(kit3, N, frames=None):
    """screen position (1080p pixels), depth and scale of every registered point"""
    bpy = kit3.bpy
    T = kit3.S.get("tracks")
    if not T:
        return {}
    sc = bpy.context.scene
    out = {k: {} for k in T}
    for f in frames or list(range(1, N + 2, 2)):
        sc.frame_set(f)
        c = sc.camera
        Mi = c.matrix_world.inverted()
        k = c.data.lens / 36 * 1920
        for name, on in T.items():
            p = Mi @ bpy.data.objects[on].matrix_world.translation
            z = -p.z
            out[name][f] = (960 + p.x / z * k, 540 - p.y / z * k, z, k / z) if z > 0.01 else None
    return out


def main():
    import kit3
    sid = sys.argv[1]
    even, part = sid.endswith("__e"), sid.endswith("__p")
    base = sid[:-3] if even or part else sid
    if even or part:
        os.environ.setdefault("SPP", "4")
    if "--n" in sys.argv:
        N, sh = int(sys.argv[sys.argv.index("--n") + 1]), {}
    else:
        sh = shot(base)
        N = sh["n"]
    kit3.SHOT = sh
    fn = find(base)
    if fn is None:
        raise SystemExit(f"no scene for {sid}")
    t0 = time.time()
    fn(N)
    bpy = kit3.bpy
    sc = bpy.context.scene
    sc.render.resolution_percentage = int(os.environ.get("PCT", 67))
    im = sc.render.image_settings
    print(f"built {sid} N={N} {time.time() - t0:.1f}s", flush=True)
    im.media_type = "MULTI_LAYER_IMAGE"
    im.file_format = "OPEN_EXR_MULTILAYER"
    im.color_depth = "16"
    im.exr_codec = "ZIP"
    look = {k[5:]: v for k, v in kit3.S.items() if isinstance(k, str) and k.startswith("look_")}
    if "--still" in sys.argv:
        import cv2
        import post3
        os.makedirs(f"{OUT}/test", exist_ok=True)
        post3.SEA[0] = look.get("sea")
        for a in sys.argv[sys.argv.index("--still") + 1:]:
            if not a.isdigit():
                break
            t = time.time()
            f = min(int(a), N) if int(a) > 0 else N
            sc.frame_set(f)
            p = f"{OUT}/test/{sid}_{int(a):04d}"
            sc.render.filepath = p + ".exr"
            bpy.ops.render.render(write_still=True)
            im8 = post3.grade(post3.read(p + ".exr")[0], look, 0, "--full" in sys.argv)
            import ov3
            ov3.load()
            if sid in ov3.OV:
                tr = tracks(kit3, N, [f])
                im8 = ov3.draw(sid, im8, f, sh, {a: {f: b[f]} for a, b in tr.items()})
            cv2.imwrite(p + ".jpg", im8[..., ::-1], [1, 92])
            if "--exr" not in sys.argv:
                os.remove(p + ".exr")
            print(f"still {sid} {f} {time.time() - t:.1f}s", flush=True)
        return
    if part:
        for q, (a, b) in enumerate(json.load(open(os.path.join(R, PROJ, "parts.json")))[base]):
            d = f"{OUT}/x/{sid}{q}"
            os.makedirs(d, exist_ok=True)
            json.dump(look, open(f"{d}/look.json", "w"))
            sc.frame_start, sc.frame_end, sc.frame_step = a, b, 2
            sc.render.use_overwrite = False
            sc.render.filepath = d + "/"
            t = time.time()
            bpy.ops.render.render(animation=True)
            print(f"rendered {sid} {a}-{b} {time.time() - t:.0f}s", flush=True)
            for f in range(a, b + 1, 2):
                os.replace(f"{d}/{f:04d}.exr", f"{d}/{f - a + 1:04d}.exr")
            subprocess.run([sys.executable, os.path.join(V3, "post3.py"), f"{sid}{q}", str(b - a + 1)], check=True)
        subprocess.run([sys.executable, os.path.join(V3, "weave3.py"), base, "--parts"], check=True)
        return
    d = f"{OUT}/x/{sid}"
    os.makedirs(d, exist_ok=True)
    json.dump(look, open(f"{d}/look.json", "w"))
    os.makedirs(f"{OUT}/b", exist_ok=True)
    if not even:
        json.dump(tracks(kit3, N), open(f"{OUT}/b/{sid}.json", "w"))
    sc.frame_start, sc.frame_end, sc.frame_step = 1 + even, N + 1 + even, 2
    sc.render.use_overwrite = False
    sc.render.filepath = d + "/"
    t = time.time()
    bpy.ops.render.render(animation=True)
    print(f"rendered {sid} {time.time() - t:.0f}s", flush=True)
    if even:
        for f in range(2, N + 3, 2):
            if os.path.exists(f"{d}/{f:04d}.exr"):
                os.replace(f"{d}/{f:04d}.exr", f"{d}/{f - 1:04d}.exr")
    subprocess.run([sys.executable, os.path.join(V3, "post3.py"), sid, str(N)], check=True)
    if even:
        subprocess.run([sys.executable, os.path.join(V3, "weave3.py"), base], check=True)


if __name__ == "__main__":
    main()
