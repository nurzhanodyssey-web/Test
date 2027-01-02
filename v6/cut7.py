"""Puts the whole video 6 together: hook frames + scenes (every second frame rendered, the others built from the motion) -> graded 1080p
  python3 v6/cut7.py clip d1 b1 ...     -> renders6/c/<scene>.mkv (graded, 1080p, no sound; redone when its frames are newer)
  python3 v6/cut7.py join [out.mp4]     -> all clips + mix
  python3 v6/cut7.py look d1 20 35 ...  -> single graded frames as jpg"""
import json
import os
import subprocess
import sys
from functools import lru_cache

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6"]
_a, sys.argv = sys.argv, sys.argv[:1]                                          # cut6 reads the command line for itself
import cut6  # noqa: E402
sys.argv = _a
from cut6 import H, VIG, W  # noqa: E402

G, C = f"{R}/renders6/g", f"{R}/renders6/c"
TL = json.load(open(f"{R}/project6/timeline.json"))
S = {s["id"]: s for s in TL}
DRAWN = ("v1", "h3")
cv2.setNumThreads(3)
_g = np.mgrid[0:720, 0:1280].astype(np.float32)
DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
DIS.setFinestScale(1)


def mid(a, b, t=0.5):
    """the picture between a and b, t = 0..1 of the way"""
    ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    h, w = ga.shape
    yy, xx = _g[0][:h, :w], _g[1][:h, :w]
    f, g = DIS.calc(ga, gb, None), DIS.calc(gb, ga, None)
    wp = lambda im, fl, k: cv2.remap(im, xx + fl[..., 0] * k, yy + fl[..., 1] * k, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)  # noqa: E731
    A, B = wp(a, g, t), wp(b, f, 1 - t)
    ca, cb = np.abs(f + wp(g, f, 1.0)).sum(-1), np.abs(g + wp(f, g, 1.0)).sum(-1)
    wa, wb = (1 - t) * 2 / (1 + cb), t * 2 / (1 + ca)
    wa, wb = (cv2.GaussianBlur(x, (0, 0), 2)[..., None] for x in (wa, wb))
    return np.clip((A * wa + B * wb) / (wa + wb), 0, 255).astype(np.uint8)


class Scene:
    def __init__(self, sid):
        self.id, self.n = sid, S[sid]["n"]
        self.d = f"{G}/{sid}"
        self.drawn = sid in DRAWN
        if self.drawn:
            self.have, self.cuts = set(range(1, self.n + 1)), [1]
        else:
            p = json.load(open(f"{self.d}/plan.json"))
            self.cuts = sorted(set(p["cuts"]) | {1})
            self.have = {int(f[:4]) for f in os.listdir(self.d) if f.endswith(".png") and f[:4].isdigit() and os.path.getsize(f"{self.d}/{f}") > 1000}
            lack = [f for f in p["first"] if f not in self.have]
            if lack:
                raise SystemExit(f"{sid}: {len(lack)} frames are not rendered yet")

    @lru_cache(4)
    def raw(self, f):
        x = cv2.imread(f"{self.d}/{f:04d}.{'jpg' if self.drawn else 'png'}")
        if x is None:
            raise SystemExit(f"missing {self.d}/{f:04d}")
        return x

    def frame(self, f):
        f = min(f, self.n)
        if f in self.have:
            return self.raw(f)
        c0 = max(c for c in self.cuts if c <= f)
        c1 = min([c for c in self.cuts if c > f] + [self.n + 1])
        a = [k for k in self.have if c0 <= k < f]
        b = [k for k in self.have if f < k < c1]
        if not a or not b:                                                     # at the edge of a shot: the nearest one
            return self.raw(max(a) if a else min(b))
        a, b = max(a), min(b)
        return mid(self.raw(a), self.raw(b), (f - a) / (b - a))


NOISE = None


def grain(g):
    global NOISE
    if NOISE is None:
        r = np.random.default_rng(1)
        NOISE = [r.normal(0, 1, (H, W, 1)).astype(np.float32) * 0.006 for _ in range(5)]
    return NOISE[g % 5]


def grade(x, drawn=False):
    """same look as the hook; dark pictures (space, night, the stage) glow more"""
    small = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    lum = float(small.mean())
    dk = float(np.clip((0.42 - lum) / 0.22, 0, 1)) * (not drawn)               # 0 bright world .. 1 dark one
    if not drawn:
        th = 0.93 - 0.33 * dk
        b = np.clip(small - th, 0, None) / (1 - th)
        glow = cv2.GaussianBlur(b, (0, 0), 5) * 0.55 + cv2.GaussianBlur(b, (0, 0), 22) * 0.75
        glow = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
        x = 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(glow * (0.05 + 0.30 * dk), 0, 1))
        x = x + 0.45 * (x - cv2.GaussianBlur(x, (0, 0), 1.3))
    y = x.mean(2, keepdims=True)
    x = y + (x - y) * (1.10 if not drawn else 1.04)
    if not drawn:
        x = x + 0.10 * (x - 0.5) * (1 - np.abs(2 * np.clip(x, 0, 1) - 1))
    return x * (1 - (0.10 + 0.14 * dk) * VIG)


def punch(x, k):
    """quick zoom blur for the jump from one story into the next: k > 0 flying in, size of the blur"""
    if abs(k) < 1e-3:
        return x
    acc = np.zeros_like(x)
    n = 9
    for i in range(n):
        s = 1 + abs(k) * (i / (n - 1))
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, s)
        acc += cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return acc / n


def picture(sc, f, first=True, last=True):
    x = sc.frame(f)
    if x.shape[1] != W:
        x = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4)
    x = grade(x.astype(np.float32) / 255, sc.drawn)
    n = sc.n
    k = 0.0
    if first and f <= 3:
        k = (0.10, 0.05, 0.02)[f - 1]
    elif last and f > n - 3:
        k = (0.02, 0.06, 0.13)[f - (n - 2)]
    return punch(x, k)


def enc(out, n_in="-", crf=14, extra=()):
    return subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-threads", "3",
                             "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-g", "60", *extra, out], stdin=subprocess.PIPE)


# scenes that start straight out of the one before (the camera flies on): no punch between them
SMOOTH = {("z1", "z2"), ("h1", "h2")}


def clip(sid):
    os.makedirs(C, exist_ok=True)
    out = f"{C}/{sid}.mkv"
    sc = Scene(sid)
    ids = [s["id"] for s in TL]
    i = ids.index(sid)
    first = i > 0 and (ids[i - 1], sid) not in SMOOTH
    last = i < len(ids) - 1 and (sid, ids[i + 1]) not in SMOOTH
    p = enc(out + ".tmp.mkv")
    for f in range(1, sc.n + 1):
        x = np.clip(picture(sc, f, first, last) + grain(S[sid]["f0"] + f), 0, 1)
        p.stdin.write((x * 255 + 0.5).astype(np.uint8).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"{sid}: ffmpeg failed")
    os.replace(out + ".tmp.mkv", out)
    print(out, sc.n, "frames", os.path.getsize(out) // 1024, "KB", flush=True)


def hook():
    """the approved opening, same picture as cut6"""
    os.makedirs(C, exist_ok=True)
    out = f"{C}/hook.mkv"
    p = enc(out + ".tmp.mkv")
    g = 0
    for part, n in cut6.PARTS:
        for f in range(1, n + 1):
            g += 1
            x = cut6.grade(cut6.load(f"{R}/renders6/f/{part}/{f:04d}.png"), g, part, f)
            w = cut6.white(g, part, f)
            col = np.array([0.80, 0.93, 1.0] if part == "s3" and f > 100 else [1, 1, 1], np.float32)
            x = np.clip(x * (1 - w) + col * w + grain(g), 0, 1)
            p.stdin.write((x * 255 + 0.5).astype(np.uint8).tobytes())
    while g < cut6.END:
        g += 1
        p.stdin.write(bytes(W * H * 3))
    p.stdin.close()
    if p.wait():
        raise SystemExit("hook: ffmpeg failed")
    os.replace(out + ".tmp.mkv", out)
    print(out, g, "frames")


def join(out):
    ids = ["hook"] + [s["id"] for s in TL if s["id"] not in ("s1", "s2", "s3")]
    lack = [i for i in ids if not os.path.exists(f"{C}/{i}.mkv")]
    if lack:
        raise SystemExit(f"not cut yet: {lack}")
    open(f"{C}/list.txt", "w").write("".join(f"file '{C}/{i}.mkv'\n" for i in ids))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{C}/list.txt", "-i", f"{R}/renders6/audio/full/mix.wav", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-af", "volume=2.6dB,alimiter=limit=0.86:attack=2:release=60:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "256k",
                    "-movflags", "+faststart", "-shortest", out], check=True)
    print(out, os.path.getsize(out) // 2 ** 20, "MB")


if __name__ == "__main__":
    w, a = sys.argv[1], sys.argv[2:]
    if w == "clip":
        for s in a:
            hook() if s == "hook" else clip(s)
    elif w == "look":
        sc = Scene(a[0])
        os.makedirs(f"{C}/look", exist_ok=True)
        for f in map(int, a[1:]):
            cv2.imwrite(f"{C}/look/{a[0]}_{f:04d}.jpg", np.clip(picture(sc, f) * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    elif w == "join":
        join(a[0] if a else f"{R}/project6/video6.mp4")
