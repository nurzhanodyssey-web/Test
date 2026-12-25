"""Turn the path-traced EXR frames (1, 3, 5, ...) of a shot into a 24 fps 1080p clip.
In-between frames are rebuilt from both neighbours with the renderer's exact motion vectors + depth,
then a light temporal clean-up, grade (tone curve, bloom, vignette, grain) and upscale.

python3 v3/post3.py <shot_id> <N>"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import subprocess
import sys

import cv2
import numba as nb
import numpy as np
import OpenEXR

import mend3

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
OUT = os.path.join(R, REN)
W, H = 1920, 1080
FAR = 25.0                                                               # metres; behind this there are only clouds, sky and towers
cv2.setNumThreads(2)


SEA = [None]                                                                # look["sea"]: distance from which the sea is cleaned


def calm(c, z, near):
    """far sea: at a flat angle single pixels lose their mirror samples and stay dark; they get the median of the sea around them.
    The sea is found by its depth: 1 / z of a plane is linear in the picture, so ships and people in front of it are left alone"""
    h, w = z.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    iz = np.where(z < 5e3, 1 / z, 0)
    q = np.zeros((h, w), bool)
    q[h // 4:] = True
    q &= (iz > 0) & (iz < 1 / near)
    best, rng = None, np.random.default_rng(1)
    Y, X, V = y[q], x[q], iz[q]
    if len(V) < 500:
        return c
    A = np.stack([X, Y, np.ones_like(X)], 1)
    for _ in range(60):                                                     # the plane most pixels agree on
        t = rng.integers(0, len(V), 3)
        try:
            p = np.linalg.solve(A[t].astype(np.float64), V[t].astype(np.float64))
        except np.linalg.LinAlgError:
            continue
        n = np.count_nonzero(np.abs(A[::7] @ p - V[::7]) < 0.02 * V[::7])
        if best is None or n > best[0]:
            best = n, p
    if best is None or best[0] < 0.25 * len(V[::7]):
        return c
    p = best[1]
    pl = p[0] * x + p[1] * y + p[2]
    m = q & (np.abs(pl - iz) < 0.03 * np.maximum(iz, 1e-4) + 2e-4)
    f = m.astype(np.float32)
    k = (15, 5)
    bg = cv2.blur(c * f[..., None], k) / np.maximum(cv2.blur(f, k), 1e-3)[..., None]
    s = np.where(m[..., None], c, bg).astype(np.float32)                    # sea everywhere, so that no ship gets into the median
    md = np.dstack([cv2.medianBlur(s[..., i].copy(), 5) for i in range(3)])
    L = np.array([0.3, 0.6, 0.1], np.float32)
    a, b = c @ L, md @ L
    k = m & (a < 0.95 * b)
    c = c.copy()
    c[k] = md[k]
    return c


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
    if SEA[0]:
        col = calm(np.nan_to_num(col), z, SEA[0])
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
def trust(z, dx, dy):
    """0 = a stray silhouette pixel: its motion is a mix of two surfaces, so it would land somewhere in between"""
    h, w = z.shape
    o = np.ones((h, w), np.uint8)
    for y in range(h):
        for x in range(w):
            n, far = 0, 0.0
            tol = 0.6 + 0.12 * (dx[y, x] ** 2 + dy[y, x] ** 2) ** 0.5
            for r in range(max(0, y - 2), min(h, y + 3)):
                for q in range(max(0, x - 2), min(w, x + 3)):
                    d = ((dx[r, q] - dx[y, x]) ** 2 + (dy[r, q] - dy[y, x]) ** 2) ** 0.5
                    if d < tol and abs(z[r, q] / z[y, x] - 1) < 0.04:
                        n += 1
                    if d > far:
                        far = d
            if n < 9 and far > 2.0:
                o[y, x] = 0
    return o


@nb.njit(cache=True)
def carry(z, dx, dy):
    """move the motion field to the middle frame (z-buffered) -> dx, dy, depth; depth = 1e12 where nothing lands"""
    h, w = z.shape
    good = trust(z, dx, dy)
    zb = np.full((h, w), 1e12, np.float32)
    ox, oy = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    for y in range(h):
        for x in range(w):
            if not good[y, x]:
                continue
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


@nb.njit(cache=True)
def clean(c, z, mx, my):
    """silhouette pixels hold a mix of both colours. Where the near thing moves differently from what is behind it, the mix
    would stay behind as a thin ghost line or travel along as a bright rim: give such pixels the pure colour of their own side"""
    h, w = z.shape
    o = c.copy()
    for y in range(h):
        for x in range(w):
            z0, m0, m1 = z[y, x], mx[y, x], my[y, x]
            lim, up = z0 / 1.02 - 0.03, z0 * 1.02 + 0.03
            if z0 > FAR:                                                 # sky: only next to something close
                nr = False
                for r in range(max(0, y - 3), min(h, y + 4), 3):
                    for q in range(max(0, x - 3), min(w, x + 4), 3):
                        nr = nr or z[r, q] < FAR
                if not nr:
                    continue
            r1, r2 = 0.0, 0.0                                            # relative motion of a nearer / a farther surface close by
            for r in range(max(0, y - 3), min(h, y + 4)):
                for q in range(max(0, x - 3), min(w, x + 4)):
                    zz = z[r, q]
                    d = ((mx[r, q] - m0) ** 2 + (my[r, q] - m1) ** 2) ** 0.5
                    if (zz < lim or (zz < z0 - 0.008 and d > 3.0)) and d > r1:
                        r1 = d
                    elif (zz > up or (zz > z0 + 0.008 and d > 3.0)) and abs(r - y) <= 1 and abs(q - x) <= 1 and d > r2:
                        r2 = d
            if r1 > 0.35:
                side, t = 1, min(1.0, (r1 - 0.35) / 0.6)
            elif r2 > 3.0:
                side, t = 2, min(1.0, (r2 - 3.0) / 3.0)
            else:
                continue
            m = 3 if side == 1 else 1
            n = 0.0
            s0 = s1 = s2 = 0.0
            for rad in ((4, 6, 9) if side == 1 else (2, 3, 4)):
                for r in range(max(0, y - rad), min(h, y + rad + 1)):
                    for q in range(max(0, x - rad), min(w, x + rad + 1)):
                        if abs(z[r, q] / z0 - 1) > 0.05 or abs(mx[r, q] - m0) + abs(my[r, q] - m1) > 3.0:
                            continue
                        ok = True                                       # a pixel well inside the same surface
                        for a in range(max(0, r - m), min(h, r + m + 1)):
                            for b in range(max(0, q - m), min(w, q + m + 1)):
                                far = abs(mx[a, b] - m0) + abs(my[a, b] - m1) > 3.0
                                if (side == 1 and (z[a, b] < lim or (far and z[a, b] < z0))) or (side == 2 and (z[a, b] > up or (far and z[a, b] > z0))):
                                    ok = False
                                    break
                            if not ok:
                                break
                        if ok:
                            k = 1.0 / (1.0 + (r - y) ** 2 + (q - x) ** 2) ** 2
                            n += k
                            s0 += k * c[r, q, 0]
                            s1 += k * c[r, q, 1]
                            s2 += k * c[r, q, 2]
                if n > 0:
                    break
            if n > 0:
                o[y, x, 0] += t * (s0 / n - c[y, x, 0])
                o[y, x, 1] += t * (s1 / n - c[y, x, 1])
                o[y, x, 2] += t * (s2 / n - c[y, x, 2])
    return o


@nb.njit(cache=True)
def pick(o, c, z, dx, dy, ez, mv):
    """near moving silhouettes: bilinear lookup that takes only source pixels of the wanted surface (depth ez)"""
    h, w = z.shape
    for y in range(h):
        for x in range(w):
            if mv[y, x] < 1.0 or ez[y, x] > FAR:
                continue
            u, v = x + dx[y, x], y + dy[y, x]
            i, j = int(np.floor(u)), int(np.floor(v))
            n, t0, t1, t2 = 0.0, 0.0, 0.0, 0.0
            for a in (0, 1):
                for b in (0, 1):
                    q, r = i + a, j + b
                    if 0 <= q < w and 0 <= r < h and abs(z[r, q] / ez[y, x] - 1) < 0.06:
                        k = (1 - abs(u - q)) * (1 - abs(v - r))
                        n += k
                        t0 += k * c[r, q, 0]
                        t1 += k * c[r, q, 1]
                        t2 += k * c[r, q, 2]
            if n > 0.03:
                g = min(1.0, (mv[y, x] - 1.0) / 1.5)
                o[y, x, 0] += g * (t0 / n - o[y, x, 0])
                o[y, x, 1] += g * (t1 / n - o[y, x, 1])
                o[y, x, 2] += g * (t2 / n - o[y, x, 2])
    return o


def spread(dx, dy, r=3):
    """largest difference of motion in a small window"""
    k = np.ones((r, r), np.uint8)
    return np.hypot(cv2.dilate(dx, k) - cv2.erode(dx, k), cv2.dilate(dy, k) - cv2.erode(dy, k)).astype(np.float32)


@nb.njit(cache=True)
def grow(X, Y, Z, edge, rad=14):
    """clouds far away have wide soft edges: the pixels around them move along with them, less and less with the distance"""
    h, w = Z.shape
    X2, Y2, Z2 = X.copy(), Y.copy(), Z.copy()
    for y in range(h):
        for x in range(w):
            if not edge[y, x] or Z[y, x] < FAR:
                continue
            best = 1e9
            for r in range(max(0, y - rad), min(h, y + rad + 1)):
                for q in range(max(0, x - rad), min(w, x + rad + 1)):
                    zz = Z[r, q]
                    if zz > FAR and zz < Z[y, x] * 0.97:
                        d = (r - y) ** 2 + (q - x) ** 2
                        if d < best and d <= rad * rad:
                            best = d
                            k = min(1.0, (rad - d ** 0.5) / (rad - 5.0))
                            X2[y, x], Y2[y, x], Z2[y, x] = X[y, x] + k * (X[r, q] - X[y, x]), Y[y, x] + k * (Y[r, q] - Y[y, x]), zz
    return X2, Y2, Z2


def soft_far(X, Y, Z):
    if not ((Z > FAR) & (Z < 5000)).any():
        return X, Y, Z
    lo = cv2.erode(np.where(Z > FAR, Z, 1e12).astype(np.float32), np.ones((29, 29), np.uint8))
    return grow(X, Y, Z, ((Z > FAR) & (lo < Z * 0.97)).astype(np.uint8))


def drift(az, bz, ok):
    """how much farther the same surfaces are in B than in A (things come closer or move away): local median over about 40 pixels"""
    h, w = az.shape
    k = 8
    H_, W_ = (h + k - 1) // k, (w + k - 1) // k
    q = np.full((H_ * k, W_ * k), np.nan, np.float32)
    q[:h, :w] = np.where(ok, bz - az, np.nan)
    q = np.sort(q.reshape(H_, k, W_, k).transpose(0, 2, 1, 3).reshape(H_, W_, k * k), 2)      # nan goes to the end
    n = np.isfinite(q).sum(2)
    m = np.take_along_axis(q, np.maximum(n // 2 - (n > 0), 0)[..., None], 2)[..., 0]
    m = cv2.medianBlur(np.where(n > 6, m, 0).astype(np.float32), 5)
    return cv2.resize(m, (W_ * k, H_ * k), interpolation=cv2.INTER_LINEAR)[:h, :w]


def feather(k, r=9):
    """weight that fades out towards places where this picture cannot be used, so that no seam is left"""
    return k * (0.002 + cv2.blur(k, (2 * r + 1, 2 * r + 1)) ** 4)


def stray(k):
    """thin lines and dots: distance from the local median"""
    return np.abs(k - cv2.medianBlur(np.minimum(k, 4).astype(np.float32), 5)).max(2)


def between(A, B):
    """frame exactly between two rendered ones"""
    (ca, va, za), (cb, vb, zb) = A, B
    # Vector pass: (x, y) = previous - now, (z, w) = now - next, y up
    fa = np.ascontiguousarray(-va[..., 2]), np.ascontiguousarray(va[..., 3])
    fb = np.ascontiguousarray(vb[..., 0]), np.ascontiguousarray(-vb[..., 1])
    ca, cb = clean(np.ascontiguousarray(ca), za, *fa), clean(np.ascontiguousarray(cb), zb, *fb)
    ax, ay, az, ah = tidy(*carry(za, *fa))
    bx, by, bz, bh = tidy(*carry(zb, *fb))
    ax, ay, bx, by = (cv2.medianBlur(k, 5) for k in (ax, ay, bx, by))
    (ax, ay, az), (bx, by, bz) = soft_far(ax, ay, az), soft_far(bx, by, bz)
    mv = np.maximum(spread(ax, ay, 5), spread(bx, by, 5)) * (np.minimum(az, bz) < FAR)
    a = pick(sample(ca, -ax, -ay), ca, za, -ax, -ay, az, spread(ax, ay, 5))
    b = pick(sample(cb, -bx, -by), cb, zb, -bx, -by, bz, spread(bx, by, 5))
    # which of the two shows the nearest surface: depths are first brought to the middle moment
    o = drift(az, bz, (~ah) & (~bh) & (np.abs(bz - az) < 0.06 * np.minimum(az, bz)))
    za2, zb2 = az + o / 2, bz - o / 2
    near = np.minimum(np.where(ah, 1e12, za2), np.where(bh, 1e12, zb2))
    lim = near + 0.0016 * near + 0.005 + 0.14 * np.abs(o)
    ka, kb = (cv2.medianBlur(((~h) & (z <= lim)).astype(np.uint8), 3).astype(np.float32) * (~h) for z, h in ((za2, ah), (zb2, bh)))
    both = ah & bh
    if both.any():                                                       # seen in neither: trust the frame that really shows the far surface there
        ua = (sample(za, -ax, -ay) > az * 0.93).astype(np.float32)
        ub = (sample(zb, -bx, -by) > bz * 0.93).astype(np.float32)
        ka[both], kb[both] = (ua + 0.02)[both], (ub + 0.02)[both]
    wa, wb = feather(ka), feather(kb)
    none = wa + wb < 1e-6
    wa[none], wb[none] = ka[none] + 0.01, kb[none] + 0.01
    # a stray silhouette line in one of the two: use the other one
    ra, rb = stray(a), stray(b)
    t = 0.010 + 0.08 * np.minimum(a.mean(2), b.mean(2))
    g = (mv > 1.0) & (ka > 0.5) & (kb > 0.5)
    wa[g & (ra > t) & (ra > 2.5 * rb)] *= 0.05
    wb[g & (rb > t) & (rb > 2.5 * ra)] *= 0.05
    s = wa + wb
    m = (a * (wa / s)[..., None] + b * (wb / s)[..., None]).astype(np.float32)
    # single dots that are left next to moving edges
    m3 = cv2.medianBlur(np.minimum(m, 4).astype(np.float32), 3)
    t = 0.008 + 0.06 * m3.mean(2)
    m += (m3 - m) * (np.clip((mv - 0.3) / 0.7, 0, 1) * np.clip((np.abs(m - m3).max(2) - t) / t, 0, 1))[..., None]
    # soften rebuilt silhouettes that move (their anti-aliasing was taken off above)
    e = np.clip((np.maximum(spread(ax, ay), spread(bx, by)) - 1.2) / 1.5, 0, 1) * np.where(near < FAR, 0.7, 0.35).astype(np.float32)
    return (m + (cv2.GaussianBlur(m, (3, 3), 0.75) - m) * e[..., None]).astype(np.float32)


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
    SEA[0] = look.get("sea")
    os.makedirs(f"{OUT}/b", exist_ok=True)
    mp4 = f"{OUT}/b/{sid}.mp4"
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
                          "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", mp4 + ".tmp.mp4"], stdin=subprocess.PIPE)
    fr = list(range(1, N + 2, 2))
    get = lambda f: read(f"{d}/{f:04d}.exr")  # noqa: E731
    cur, pm, n = get(fr[0]), None, 0
    last, wait = None, None

    def put(img, true):
        """grade and write; a rebuilt frame waits for the rendered one after it and is mended with both (v3/mend3.py)"""
        nonlocal n, last, wait
        if n >= N and wait is None:
            return
        g = grade(img, look, n)
        n += 1
        if not true:
            wait = g
            return
        if wait is not None:
            e.stdin.write(mend3.mend(last, wait, g).tobytes())
            wait = None
        if n <= N:
            e.stdin.write(g.tobytes())
        last = g
    for f in fr:
        nx = get(f + 2) if os.path.exists(f"{d}/{f + 2:04d}.exr") else None
        mid = between(cur, nx) if nx is not None else None
        put(steady(cur[0], cur[1], pm, mid), True)
        if mid is not None:
            put(mid, False)
        if nx is None:
            break
        cur, pm = nx, mid
    if wait is not None:
        e.stdin.write(wait.tobytes())
    while n < N:
        put(cur[0], True)
    e.stdin.close()
    e.wait()
    os.replace(mp4 + ".tmp.mp4", mp4)
    subprocess.run(["rm", "-rf", d])
    print("done", sid, n, flush=True)


if __name__ == "__main__":
    main()
