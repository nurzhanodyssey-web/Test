"""Second opinion for the rebuilt frames of a finished clip:  python3 v3/mend3.py <shot_id> [out.mp4]
Frames 2, 4, 6, ... were rebuilt from motion vectors and can carry stray outlines or broken edges. Both rendered neighbours are laid over
the rebuilt frame with optical flow and the middle value of the three pictures is taken where the rebuilt one stands out."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import os
import subprocess
import sys

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, REN, "b")
W, H = 1920, 1080
_G = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
_D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)


def small(x):
    return cv2.cvtColor(cv2.resize(x, (W // 2, H // 2), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)


def over(x, e_s, x_s):
    """picture x laid over the rebuilt frame (e_s, x_s: both at half size in grey)"""
    f = _D.calc(e_s, x_s, None)
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR) * 2
    return cv2.remap(x, _G[0] + f[..., 0], _G[1] + f[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def step(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mend(a, e, b, info=None):
    """middle value of the rebuilt picture and its two neighbours laid over it: an outline that neither neighbour has goes,
    everything that at least one of them confirms stays; differences of a few grey levels (grain) are left alone"""
    es = small(e)
    wa, wb = over(a, es, small(a)), over(b, es, small(b))
    m = np.maximum(np.minimum(wa, wb), np.minimum(np.maximum(wa, wb), e))
    k = step(cv2.absdiff(e, m).max(2).astype(np.float32), 5, 12)
    k = cv2.GaussianBlur(cv2.dilate(k, np.ones((3, 3), np.uint8)), (3, 3), 0.8)
    if info is not None:
        info.append(float(k.mean()))
    return np.clip(e + (m.astype(np.float32) - e) * k[..., None] + 0.5, 0, 255).astype(np.uint8)


def frames(p):
    q = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-threads", "1", "-i", p, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = q.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    q.wait()


def main():
    cv2.setNumThreads(int(os.environ.get("CVT", 1)))
    sid = sys.argv[1]
    src = f"{B}/{sid}.mp4"
    out = sys.argv[2] if len(sys.argv) > 2 else src
    F = list(frames(src))
    tmp = out + ".tmp.mp4"
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-threads", "1", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    info = []
    for k, x in enumerate(F):
        if k % 2 and k + 1 < len(F):
            x = mend(F[k - 1], x, F[k + 1], info)
        e.stdin.write(x.tobytes())
    e.stdin.close()
    e.wait()
    os.replace(tmp, out)
    print(f"mended {sid} {len(F)} frames, {100 * np.mean(info):.2f} % of the pixels, at most {100 * max(info):.2f} %", flush=True)


if __name__ == "__main__":
    main()
