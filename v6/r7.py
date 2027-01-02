"""Renderer of the scenes of the full video:
  python3 v6/r7.py <scene> still out.jpg f [f ...]     test pictures (PCT, SPP)
  python3 v6/r7.py <scene> run [1|2] [a b]             pass 1 = every second frame + fast stretches, pass 2 = the rest -> renders6/g/<scene>/0001.png
  python3 v6/r7.py <scene> sheet out.jpg n             n frames spread over the scene"""
import glob
import importlib
import json
import os
import sys
import time

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v3"]
import x6  # noqa: E402
bpy = x6.bpy
for p in sorted(glob.glob(f"{R}/v6/c_*.py")):
    if f'scene("{sys.argv[1]}")' in open(p).read():
        importlib.import_module(os.path.basename(p)[:-3])

SINCE = 1798913426                                                              # older frames are made again: since then with the better noise filter


def cam(f):
    for a, b, c in x6.S["cams"]:
        if a <= f < b:
            return c
    return x6.S["cams"][-1][2] if f >= x6.S["cams"][-1][1] else x6.S["cams"][0][2]


def plan(N):
    """(frames of pass 1, frames of pass 2): a stretch without a cut starts and ends with a rendered frame"""
    A = set()
    for a, b, _ in x6.S["cams"]:
        a, b = max(1, a), min(N + 1, b)
        A |= set(range(a, b, 2)) | {b - 1}
    for a, b in x6.S["full"]:
        A |= set(range(max(1, a), min(N + 1, b)))
    A = {f for f in A if 1 <= f <= N}
    return sorted(A), [f for f in range(1, N + 1) if f not in A]


def main():
    sid, mode = sys.argv[1:3]
    t = time.time()
    if mode == "still":
        x6.FRAMES = [int(a) for a in sys.argv[4:]]
    N = x6.start(sid)
    x6.SCN[sid](N)
    sc = bpy.context.scene
    sc.frame_end = N + 2
    for m in bpy.data.materials:
        m.cycles.emission_sampling = "NONE"
    run = mode == "run"
    sc.render.resolution_percentage = int(os.environ.get("PCT", 100 if run else 50))
    w = int(os.environ.get("W", 1280))
    sc.render.resolution_x, sc.render.resolution_y = w, w * 9 // 16
    if os.environ.get("THR"):
        sc.render.threads_mode, sc.render.threads = "FIXED", int(os.environ["THR"])
    im_ = sc.render.image_settings
    im_.file_format, im_.color_depth, im_.compression = "PNG", "8", 30
    print(f"built {time.time() - t:.0f}s, {N} frames", flush=True)
    if mode in ("still", "sheet"):
        import cv2
        import numpy as np
        C = []
        fs = [int(a) for a in sys.argv[4:]] if mode == "still" else [int(round(1 + (N - 1) * (i + 0.5) / int(sys.argv[4]))) for i in range(int(sys.argv[4]))]
        for a in fs:
            t = time.time()
            sc.camera = cam(a)
            sc.frame_set(a)
            sc.render.filepath = f"{sys.argv[3]}.{a}.png"
            bpy.ops.render.render(write_still=True)
            im = cv2.imread(sc.render.filepath)
            os.remove(sc.render.filepath)
            cv2.putText(im, f"{sid} {a}", (8, 24), 0, 0.7, (255, 0, 255), 2, cv2.LINE_AA)
            C.append(im)
            print(a, f"{time.time() - t:.1f}s", flush=True)
        k = 2 if len(C) < 5 else 3
        while len(C) % k:
            C.append(np.zeros_like(C[0]))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(C[i:i + k]) for i in range(0, len(C), k)]), [1, 90])
        return
    ps = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    d = f"{R}/renders6/{os.environ.get('OUT', 'g')}/{sid}"
    os.makedirs(d, exist_ok=True)
    P = plan(N)
    json.dump(dict(n=N, cuts=[max(1, a) for a, _, _ in x6.S["cams"]], first=P[0]), open(f"{d}/plan.json", "w"))
    fs = P[ps - 1]
    if os.environ.get("STEP"):                                                  # quick moving sketch: OUT=anim W=320 SPP=1 STEP=5
        fs = list(range(1, N + 1, int(os.environ["STEP"])))
    if len(sys.argv) > 5:
        fs = [f for f in fs if int(sys.argv[4]) <= f <= int(sys.argv[5])]
    for f in fs:
        p = f"{d}/{f:04d}.png"
        if os.path.exists(p) and os.path.getmtime(p) > SINCE:
            continue
        open(p, "w").close()                                                   # claims the frame (several programs may work on one scene)
        t = time.time()
        sc.camera = cam(f)
        sc.frame_set(f)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        print(sid, f, f"{time.time() - t:.1f}s", flush=True)
    print(sid, "done", flush=True)


main()
