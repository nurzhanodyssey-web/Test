"""2D shots of video 3:  python3 v3/d2.py [id ...] [--still F ...] [--force] [--sheet out.jpg]
Shot functions stand in v3/d2_*.py (kit2.SHOTS); output renders3/d/<id>.mp4 (1080p, 24 fps)."""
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
sys.path.insert(0, V3)
import cv2  # noqa: E402
import numpy as np  # noqa: E402

import kit2  # noqa: E402

cv2.setNumThreads(2)
TL = {s["id"]: s for s in json.load(open(f"{R}/{PROJ}/timeline.json"))}


def load():
    for f in sorted(glob.glob(f"{V3}/d2_*.py") if VID == "3" else glob.glob(f"{V}/e_*.py")):
        importlib.import_module(os.path.basename(f)[:-3])
    return kit2.SHOTS


def frame(sid, f):
    c = kit2.D(f, TL[sid])
    kit2.SHOTS[sid](c)
    return np.asarray(c.im.convert("RGB"))


def render(sid):
    out = f"{R}/{REN}/d/{sid}.mp4"
    t = time.time()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "24", "-i", "-",
                          "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "2", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    n = TL[sid]["n"]
    for f in range(1, n + 1):
        p.stdin.write(frame(sid, f).tobytes())
    p.stdin.close()
    p.wait()
    os.replace(out + ".tmp.mp4", out)
    print("2d done", sid, n, f"{time.time() - t:.0f}s", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    S = load()
    if "--still" in a:
        i = a.index("--still")
        o = []
        for x in a[:i]:
            for q in a[i + 1:]:
                if q == "--sheet":
                    break
                t = time.time()
                fr = min(int(q), TL[x]["n"]) if int(q) > 0 else TL[x]["n"]
                im = frame(x, fr)
                cv2.imwrite(f"{R}/{REN}/test/{x}_{fr:04d}.jpg", im[..., ::-1], [1, 92])
                print(x, fr, f"{time.time() - t:.2f}s", flush=True)
    elif "--stills" in a:                                            # id:f1,f2 ... -> one contact sheet
        i = a.index("--stills")
        L = []
        for q in a[i + 2:]:
            x, fs = q.split(":")
            for f in fs.split(","):
                t = time.time()
                fr = min(int(f), TL[x]["n"]) if int(f) > 0 else TL[x]["n"]
                im = cv2.resize(frame(x, fr), (840, 472), interpolation=cv2.INTER_AREA)
                cv2.putText(im, f"{x} {fr} {time.time() - t:.1f}s", (8, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 255), 1, cv2.LINE_AA)
                L.append(im)
        while len(L) % 3:
            L.append(np.zeros((472, 840, 3), np.uint8))
        cv2.imwrite(a[i + 1], np.vstack([np.hstack(L[j:j + 3]) for j in range(0, len(L), 3)])[..., ::-1], [1, 88])
    else:
        ids = [x for x in a if not x.startswith("--")] or [x for x in TL if x in S]
        for x in ids:
            if "--force" in a or not os.path.exists(f"{R}/{REN}/d/{x}.mp4"):
                render(x)
