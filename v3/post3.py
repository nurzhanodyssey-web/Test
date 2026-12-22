"""Turn the path-traced EXR frames (1, 3, 5, ...) of a shot into a 24 fps 1080p clip.
In-between frames are rebuilt from both neighbours with the renderer's exact motion vectors + depth,
then a light temporal clean-up, grade (tone curve, bloom, vignette, grain) and upscale.

python3 v3/post3.py <shot_id> <N>"""
import json
import os
import subprocess
import sys

import cv2
import numba as nb
import numpy as np
import OpenEXR

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
OUT = os.path.join(R, "renders3")
W, H = 1920, 1080
cv2.setNumThreads(2)


def read(path):
    F = OpenEXR.File(path, separate_channels=True)
    g = {}
    for i in range(len(F.parts)):
        for k, v in F.channels(i).items():
            p = k.split(".")
            g[".".join(p[-2:])] = v.pixels.astype(np.float32)
    col = np.dstack([g["Combined.R"], g["Combined.G"], g["Combined.B"]])
    vec = np.dstack([g["Vector.X"], g["Vector.Y"], g["Vector.Z"], g["Vector.W"]])
    z = np.clip(g["Depth.Z"], 1e-3, 1e6)
    return np.nan_to_num(col), snap(z, np.ascontiguousarray(np.nan_to_num(vec))), z


@nb.njit(cache=True)
def snap(z, v):
    """motion is averaged over the pixel at silhouettes (depth is not): take it from the nearest clean pixel of the same depth"""
    h, w = z.shape
    e = np.zeros((h, w), np.uint8)
    for y in range(h):
        for x in range(w):
            lo = hi = z[y, x]
            for r in range(max(0, y - 1), min(h, y + 2)):
                for q in range(max(0, x - 1), min(w, x + 2)):
                    lo, hi = min(lo, z[r, q]), max(hi, z[r, q])
            if hi > lo * 1.02 + 0.03:
                e[y, x] = 1
    o = v.copy()
    for y in range(h):
        for x in range(w):
            if e[y, x]:
                best, bd = 1e9, 0
                for r in range(max(0, y - 4), min(h, y + 5)):
                    for q in range(max(0, x - 4), min(w, x + 5)):
                        if not e[r, q]:
                            c = abs(np.log(z[r, q] / z[y, x])) * 60 + ((r - y) ** 2 + (q - x) ** 2) ** 0.5 * 0.15
                            if c < best:
                                best = c
                                for k in range(4):
                                    o[y, x, k] = v[r, q, k]
    return o


@nb.njit(cache=True)
def carry(z, dx, dy):
    """move the motion field to the middle frame (z-buffered) -> dx, dy, depth; depth = 1e12 where nothing lands"""
    h, w = z.shape
    zb = np.full((h, w), 1e12, np.float32)
    ox, oy = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    for y in range(h):
        for x in range(w):
            u, v = x + dx[y, x], y + dy[y, x]
            i, j = int(np.floor(u)), int(np.floor(v))
            for a in (0, 1):
                for b in (0, 1):
                    q, r = i + a, j + b
                    if 0 <= q < w and 0 <= r < h:
                        k = (1 - abs(u - q)) * (1 - abs(v - r))
                        if k > 0.10 and z[y, x] < zb[r, q]:
                            zb[r, q], ox[r, q], oy[r, q] = z[y, x], dx[y, x], dy[y, x]
    return ox, oy, zb


@nb.njit(cache=True)
def tidy(ox, oy, zb):
    """holes take the farthest neighbour (= background), then every pixel follows the nearest surface around it (3x3)"""
    h, w = zb.shape
    hole = zb > 1e11
    X, Y, Z = ox.copy(), oy.copy(), zb.copy()
    for y in range(h):
        for x in range(w):
            if hole[y, x]:
                best = -1.0
                for rad in (1, 2, 4, 8, 14):
                    for r in range(max(0, y - rad), min(h, y + rad + 1), max(1, rad // 2)):
                        for q in range(max(0, x - rad), min(w, x + rad + 1), max(1, rad // 2)):
                            if not hole[r, q] and zb[r, q] > best:
                                best = zb[r, q]
                                X[y, x], Y[y, x], Z[y, x] = ox[r, q], oy[r, q], zb[r, q]
                    if best > 0:
                        break
    X2, Y2 = X.copy(), Y.copy()
    for y in range(h):
        for x in range(w):
            best = Z[y, x] * 0.97 - 0.03
            for r in range(max(0, y - 1), min(h, y + 2)):
                for q in range(max(0, x - 1), min(w, x + 2)):
                    if Z[r, q] < best:
                        best = Z[r, q]
                        X2[y, x], Y2[y, x] = X[r, q], Y[r, q]
    return X2, Y2, Z, hole


def between(A, B):
    """frame exactly between two rendered ones"""
    (ca, va, za), (cb, vb, zb) = A, B
    # Vector pass: (x, y) = previous - now, (z, w) = now - next, y up
    ax, ay, az, ah = tidy(*carry(za, -va[..., 2], va[..., 3]))
    bx, by, bz, bh = tidy(*carry(zb, vb[..., 0], -vb[..., 1]))
    ax, ay, bx, by = (cv2.medianBlur(k, 5) for k in (ax, ay, bx, by))
    a, b = sample(ca, -ax, -ay), sample(cb, -bx, -by)
    near = np.minimum(np.where(ah, 1e12, az), np.where(bh, 1e12, bz))
    ka = ((~ah) & (az <= near * 1.03 + 0.05)).astype(np.float32)
    kb = ((~bh) & (bz <= near * 1.03 + 0.05)).astype(np.float32)
    both = ah & bh
    ka[both] = kb[both] = 1
    ka, kb = cv2.blur(ka, (3, 3)) * np.maximum(ka, 0.02), cv2.blur(kb, (3, 3)) * np.maximum(kb, 0.02)
    s = np.maximum(ka + kb, 1e-4)
    return (a * (ka / s)[..., None] + b * (kb / s)[..., None]).astype(np.float32)


_GX = _GY = None


def sample(img, dx, dy):
    global _GX, _GY
    h, w = dx.shape
    if _GX is None or _GX.shape != dx.shape:
        _GX, _GY = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(img, _GX + dx, _GY + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def steady(c, v, prev, nxt):
    """blend a rendered frame with its (motion compensated) neighbours; clamp to the local colour range"""
    lo = cv2.erode(c, np.ones((3, 3), np.uint8))
    hi = cv2.dilate(c, np.ones((3, 3), np.uint8))
    out, w = c * 0.5, 0.5
    for im, dx, dy in ((prev, v[..., 0], -v[..., 1]), (nxt, -v[..., 2], v[..., 3])):
        if im is None:
            continue
        s = np.clip(sample(im, dx, dy), lo - 0.01, hi + 0.01)
        out = out + 0.25 * s
        w += 0.25
    return out / w


# ------------------------------------------------------------------ grade
def tone(x, exposure=1.0, knee=0.72):
    """linear -> display with a soft highlight shoulder"""
    x = np.maximum(x * exposure, 0)
    y = np.where(x <= knee, x, knee + (1 - knee) * (1 - np.exp(-(x - knee) / (1 - knee))))
    return np.where(y <= 0.0031308, y * 12.92, 1.055 * np.power(np.maximum(y, 1e-6), 1 / 2.4) - 0.055)


_VIG = {}


def vignette(h, w, amt, inner=0.62, power=2.2):
    k = (h, w, amt, inner, power)
    if k not in _VIG:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32)
        r = np.sqrt(((x / w - 0.5) / 0.5) ** 2 * 0.62 + ((y / h - 0.5) / 0.5) ** 2 * 0.62)
        t = np.clip((r - inner) / (1.12 - inner), 0, 1)
        _VIG[k] = (1 - amt * t ** power)[..., None].astype(np.float32)
    return _VIG[k]


_RNG = np.random.default_rng(7)
_GR = [None]


def grade(c, look, f=0, final=True):
    """linear float image -> uint8 1080p RGB"""
    c = c.astype(np.float32)
    bl = look.get("bloom", 0.10)
    if bl:
        th = look.get("bloom_th", 0.9)
        hi = np.maximum(c - th, 0)
        hi = np.minimum(hi, 6)
        s = cv2.resize(hi, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)
        g = cv2.GaussianBlur(s, (0, 0), 6) * 0.6 + cv2.GaussianBlur(s, (0, 0), 20) * 0.4
        c = c + bl * cv2.resize(g, (c.shape[1], c.shape[0]))
    d = tone(c, look.get("exp", 1.0)).astype(np.float32)
    sat = look.get("sat", 1.06)
    l = (d @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    d = l + (d - l) * sat
    con = look.get("con", 1.0)
    if con != 1:
        d = 0.5 + (d - 0.5) * con
    tint = look.get("tint")
    if tint:
        d = d * np.array(tint, np.float32)
    if final:
        d = cv2.resize(d, (W, H), interpolation=cv2.INTER_LANCZOS4)
        bl_ = cv2.GaussianBlur(d, (0, 0), 1.3)
        d = d + 0.35 * (d - bl_)
    d = d * vignette(*d.shape[:2], look.get("vig", 0.45), look.get("vin", 0.62))
    gr = look.get("grain", 0.007)
    if gr:
        if _GR[0] is None:
            _GR[0] = [cv2.GaussianBlur(_RNG.normal(0, 1, (H + 64, W + 64)).astype(np.float32), (0, 0), 0.7) * 1.7 for _ in range(3)]
        h, w = d.shape[:2]
        o = _RNG.integers(0, 64, 2)
        d = d + gr * _GR[0][f % 3][o[0]:o[0] + h, o[1]:o[1] + w][..., None]
    return (np.clip(d, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    sid, N = sys.argv[1], int(sys.argv[2])
    d = f"{OUT}/x/{sid}"
    look = json.load(open(f"{d}/look.json")) if os.path.exists(f"{d}/look.json") else {}
    os.makedirs(f"{OUT}/b", exist_ok=True)
    mp4 = f"{OUT}/b/{sid}.mp4"
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
                          "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", mp4 + ".tmp.mp4"], stdin=subprocess.PIPE)
    fr = list(range(1, N + 2, 2))
    get = lambda f: read(f"{d}/{f:04d}.exr")  # noqa: E731
    cur, pm, n = get(fr[0]), None, 0

    def put(img):
        nonlocal n
        if n < N:
            e.stdin.write(grade(img, look, n).tobytes())
            n += 1
    for f in fr:
        nx = get(f + 2) if os.path.exists(f"{d}/{f + 2:04d}.exr") else None
        mid = between(cur, nx) if nx is not None else None
        put(steady(cur[0], cur[1], pm, mid))
        if mid is not None:
            put(mid)
        if nx is None:
            break
        cur, pm = nx, mid
    while n < N:
        put(cur[0])
    e.stdin.close()
    e.wait()
    os.replace(mp4 + ".tmp.mp4", mp4)
    subprocess.run(["rm", "-rf", d])
    print("done", sid, n, flush=True)


if __name__ == "__main__":
    main()
