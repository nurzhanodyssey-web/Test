"""Renders a part of the hook:
  python3 v6/r6.py s1 still out.jpg f [f ...]        small test pictures (PCT, SPP)
  python3 v6/r6.py s1 run a b [step]                 (step < 0: backwards, a > b) frames a..b -> renders6/f/s1/0001.png"""
import importlib
import os
import sys
import time

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v3"]
import k6  # noqa: E402
bpy = k6.bpy


def main():
    sid, mode = sys.argv[1:3]
    t = time.time()
    importlib.import_module(sid).build()
    sc = bpy.context.scene
    for m in bpy.data.materials:                                               # glowing things are seen, they need not be sampled as lamps
        m.cycles.emission_sampling = "NONE"
    sc.render.resolution_percentage = int(os.environ.get("PCT", 100 if mode == "run" else 40))
    if os.environ.get("W"):                                                    # W=1280 -> 1280x720
        sc.render.resolution_x, sc.render.resolution_y = int(os.environ["W"]), int(os.environ["W"]) * 9 // 16
    if os.environ.get("THR"):
        sc.render.threads_mode, sc.render.threads = "FIXED", int(os.environ["THR"])
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_depth = "8"
    sc.render.image_settings.compression = 30
    print(f"built {time.time() - t:.0f}s", flush=True)
    if mode == "still":
        import cv2
        import numpy as np
        C = []
        for a in sys.argv[4:]:
            t = time.time()
            sc.frame_set(int(a))
            sc.render.filepath = f"{sys.argv[3]}.{a}.png"
            bpy.ops.render.render(write_still=True)
            im = cv2.imread(sc.render.filepath)
            os.remove(sc.render.filepath)
            cv2.putText(im, a, (8, 24), 0, 0.7, (255, 0, 255), 2, cv2.LINE_AA)
            C.append(im)
            print(a, f"{time.time() - t:.1f}s", flush=True)
        while len(C) % 2:
            C.append(np.zeros_like(C[0]))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(C[i:i + 2]) for i in range(0, len(C), 2)]), [1, 90])
        return
    a, b = int(sys.argv[3]), int(sys.argv[4])
    st = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    d = f"{R}/renders6/{os.environ.get('OUT', 'f')}/{sid}"
    os.makedirs(d, exist_ok=True)
    for f in range(a, b + (1 if st > 0 else -1), st):
        p = f"{d}/{f:04d}.png"
        if os.path.exists(p):
            continue
        open(p, "w").close()                                                   # claims the frame (several programs may work on one part)
        t = time.time()
        sc.frame_set(f)
        sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        print(f, f"{time.time() - t:.1f}s", flush=True)


main()
