"""Look over the finished video:  python3 v3/check3.py <file.mp4> [facts|black|loud|sheet <out_dir> <part 0-3>]
facts: size, length, streams   black: black or frozen stretches   loud: loudness   sheet: one picture of the middle of every shot"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import re
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = json.load(open(f"{R}/{PROJ}/timeline.json"))
v, what = sys.argv[1], sys.argv[2]


def shot_at(t):
    return next((s["id"] for s in TL if s["f0"] <= t * 24 < s["f1"]), TL[-1]["id"])


if what == "facts":
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v], capture_output=True, text=True).stdout)
    for s in j["streams"]:
        print({k: s.get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "nb_frames", "duration", "pix_fmt", "sample_rate", "channels") if s.get(k)})
    print(f"{int(j['format']['size']) / 2 ** 20:.0f} MiB, {float(j['format']['duration']):.2f} s, wanted {TL[-1]['f1']} frames = {TL[-1]['f1'] / 24:.2f} s")
elif what == "black":
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-vf", "scale=480:270,blackdetect=d=0.12:pix_th=0.06,freezedetect=n=0.0006:d=1.0", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r):
        print(f"black {a}-{b} s in {shot_at(float(a) + 0.02)}")
    st = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", r)]
    du = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", r)]
    for a, d in zip(st, du):
        print(f"no motion from {a:.2f} s for {d:.2f} s in {shot_at(a + 0.02)}")
    print("done", len(st), "still stretches")
elif what == "loud":
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-vn", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    print("\n".join(x.strip() for x in r.splitlines() if re.search(r"^\s+(I|LRA|Peak):", x)))
elif what == "sheet":
    import cv2
    import numpy as np
    out, part = sys.argv[3], int(sys.argv[4])
    S = TL[part * 36:(part + 1) * 36]
    T = []
    for s in S:
        t = (s["f0"] + s["n"] * 0.62) / 24
        p = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", v, "-frames:v", "1", "-vf", "scale=480:270", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        im = np.frombuffer(p, np.uint8).reshape(270, 480, 3).copy() if len(p) == 270 * 480 * 3 else np.zeros((270, 480, 3), np.uint8)
        cv2.putText(im, f"{s['id']} {int(t // 60)}:{t % 60:04.1f}", (6, 18), 0, 0.5, (255, 0, 255), 1, cv2.LINE_AA)
        T.append(im)
    while len(T) % 6:
        T.append(np.zeros((270, 480, 3), np.uint8))
    cv2.imwrite(f"{out}/sheet_{part}.jpg", np.vstack([np.hstack(T[i:i + 6]) for i in range(0, len(T), 6)]), [1, 88])
    print("sheet", part, len(S))
