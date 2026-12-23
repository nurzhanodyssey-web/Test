"""Turns a render (or a cut-out) into an old oil painting: Kuwahara smoothing, strokes along the shapes, canvas, varnish.
python3 v4/paint.py in.png out.png [strength] ; also used as a module."""
import sys

import cv2
import numpy as np


def fbm(h, w, scale, octaves=5, seed=0, stretch=(1, 1)):
    r = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32)
    amp, tot = 1.0, 0
    for o in range(octaves):
        gh, gw = int(h / (scale * stretch[0]) * 2 ** o) + 3, int(w / (scale * stretch[1]) * 2 ** o) + 3
        g = r.random((gh, gw)).astype(np.float32)
        out += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += amp
        amp *= 0.5
    return out / tot


def kuwahara(im, r):
    """generalised Kuwahara: eight soft sectors, the calmest ones win"""
    h, w = im.shape[:2]
    y, x = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32)
    d = np.hypot(x, y)
    base = np.exp(-(d / (0.6 * r)) ** 2) * (d <= r)
    a = np.arctan2(y, x)
    num, den = 0, 0
    lum2 = im * im
    for k in range(8):
        da = np.angle(np.exp(1j * (a - k * np.pi / 4)))
        kr = base * np.clip(1.25 - np.abs(da) / (np.pi / 8 * 1.3), 0, 1)
        kr[r, r] = base[r, r] * 0.4
        kr = (kr / kr.sum()).astype(np.float32)
        m = cv2.filter2D(im, -1, kr)
        s = (cv2.filter2D(lum2, -1, kr) - m * m).clip(0).sum(2)
        wt = 1.0 / (1 + (255 * 255 * s * 0.9) ** 2.2 * 1e-4)
        num = num + m * wt[..., None]
        den = den + wt[..., None]
    return num / den


def tangent(im, s=5.0):
    g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    gx, gy = cv2.Scharr(g, -1, 1, 0), cv2.Scharr(g, -1, 0, 1)
    E, F, G = (cv2.GaussianBlur(v, (0, 0), s) for v in (gx * gx, gx * gy, gy * gy))
    th = 0.5 * np.arctan2(2 * F, E - G) + np.pi / 2
    return th, np.sqrt((E - G) ** 2 + 4 * F * F) / (E + G + 1e-6)


def lic(tex, th, L):
    """smears tex along the direction field"""
    h, w = tex.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = np.cos(th).astype(np.float32), np.sin(th).astype(np.float32)
    acc, n = tex.copy(), 1
    for sg in (1, -1):
        px, py = xx.copy(), yy.copy()
        cx, cy = dx * sg, dy * sg
        for k in range(L):
            px += cx
            py += cy
            vx = cv2.remap(dx, px, py, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
            vy = cv2.remap(dy, px, py, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
            f = np.sign(vx * cx + vy * cy)
            f[f == 0] = 1
            cx, cy = vx * f, vy * f
            acc += cv2.remap(tex, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            n += 1
    return acc / n


def painting(rgb, r=4, bristle=0.030, sat=1.06, warm=0.045, detail=0.55, L=6, seed=1, canvas=0.012, colour=0.004, haze=0.0, hazecol=(0.86, 0.86, 0.80)):
    """rgb float 0..1 -> painted rgb"""
    im = rgb.astype(np.float32)
    h, w = im.shape[:2]
    k = kuwahara(im, r)
    th, co = tangent(cv2.GaussianBlur(k, (0, 0), 1.5), 6)
    fl = (fbm(h, w, 520, 2, seed + 7) - 0.5) * 1.1               # calm areas: strokes in loose changing directions
    mix = np.clip(co * 1.6 - 0.25, 0, 1)
    th = 0.5 * np.arctan2(np.sin(2 * th) * mix + np.sin(2 * fl) * (1 - mix), np.cos(2 * th) * mix + np.cos(2 * fl) * (1 - mix))
    k = lic(k, th, L // 2)
    k = k + detail * (im - cv2.GaussianBlur(im, (0, 0), 2.2))      # some of the drawing comes back
    rn = np.random.default_rng(seed)
    nz = rn.normal(0, 1, (h, w)).astype(np.float32)
    nz = cv2.GaussianBlur(nz, (0, 0), 1.3)
    b = lic(nz, th, L * 2)
    b /= b.std() + 1e-6
    col = lic(cv2.GaussianBlur(rn.normal(0, 1, (h, w, 3)).astype(np.float32), (0, 0), 3.0), th, L * 2)
    col /= col.std() + 1e-6
    lum = k.mean(2, keepdims=True)
    k = k * (1 + bristle * 0.55 * b[..., None]) + bristle * 0.10 * b[..., None] + col * colour * (0.4 + lum)
    # relief light on the paint
    gx = cv2.Sobel(b, -1, 1, 1, ksize=3)
    k = k + bristle * 0.10 * np.clip(gx, -2.5, 2.5)[..., None]
    y, x = np.mgrid[0:h, 0:w]
    cv = (np.sin(x * 2 * np.pi / 4.0) * np.sin(y * 2 * np.pi / 4.0)).astype(np.float32)
    k = k * (1 + canvas * cv[..., None])
    g = k.mean(2, keepdims=True)
    k = g + (k - g) * sat
    k = k * (1 - haze) + np.array(hazecol, np.float32) * haze
    k = k * np.array([1 + warm, 1.0, 1 - warm * 1.6], np.float32)
    k = np.clip(k, 0, 1)
    return np.clip(k * 1.03 - 0.012, 0, 1)


def bleed(rgb, a, n=6):
    """colour of the object continues outside its edge (no dark fringe)"""
    v = (rgb * a[..., None]).astype(np.float32)
    ww = a.astype(np.float32)
    out, done = v.copy(), ww.copy()
    s = 2.0
    for _ in range(n):
        bv, bw = cv2.GaussianBlur(v, (0, 0), s), cv2.GaussianBlur(ww, (0, 0), s)
        f = bv / np.maximum(bw, 1e-4)[..., None]
        k = np.clip(1 - done, 0, 1)[..., None] * (bw > 1e-3)[..., None]
        out += f * k
        done = np.maximum(done, (bw > 1e-3).astype(np.float32))
        s *= 2.4
    return np.clip(out, 0, 1)


def clouds(h, w, seed=3, cover=0.50, y1=0.62):
    """painted cumulus: density + light from the upper right; returns colour, alpha"""
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    d = fbm(h, w, h * 0.46, 8, seed, (0.50, 1.55))
    d2 = fbm(h, w, h * 0.13, 6, seed + 1, (0.7, 1.4))
    n = 0.70 * d + 0.30 * d2
    a = np.clip((n - cover + 0.05) / 0.20, 0, 1)
    a = a ** 1.3 * np.clip((y1 - y) / 0.22, 0, 1)
    l = 0
    for k in (0.012, 0.03, 0.06):
        b = cv2.GaussianBlur(n, (0, 0), h * k * 0.5)
        sh = np.roll(np.roll(b, int(h * k), 0), -int(h * k), 1)
        l = l + (n - sh) * 1.5
    l = np.clip(0.66 + l, 0, 1)[..., None]
    lo, hi = np.array([0.74, 0.75, 0.79], np.float32), np.array([0.99, 0.965, 0.90], np.float32)
    return lo * (1 - l) + hi * l, a


def rd(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if im.ndim == 2:
        im = np.repeat(im[..., None], 3, 2)
    a = im[..., 3] if im.shape[2] == 4 else np.ones(im.shape[:2], np.float32)
    return im[..., 2::-1].copy(), a


def wr(p, rgb, a=None):
    o = np.clip(rgb, 0, 1)[..., ::-1]
    if a is not None:
        o = np.dstack([o, np.clip(a, 0, 1)])
    cv2.imwrite(p, (o * 255 + 0.5).astype(np.uint8))


def ragged(a, amp=1.6, seed=5):
    """edge of a painted shape: slightly irregular"""
    h, w = a.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = (fbm(h, w, 26, 3, seed) - 0.5) * 4 * amp, (fbm(h, w, 26, 3, seed + 9) - 0.5) * 4 * amp
    return cv2.GaussianBlur(cv2.remap(a, xx + dx, yy + dy, cv2.INTER_LINEAR), (0, 0), 0.8)


def sky(w, h, top=(0.33, 0.55, 0.78), low=(0.93, 0.88, 0.76), seed=3, cover=0.50, night=False, hz=0.62):
    y = np.clip(np.linspace(0, 1, h, dtype=np.float32)[:, None, None] / hz, 0, 1)
    c = np.array(top, np.float32) * (1 - y ** 1.3) + np.array(low, np.float32) * y ** 1.3
    c = np.repeat(c, w, 1)
    col, a = clouds(h, w, seed, cover, hz + 0.05)
    a = a[..., None] * 0.96
    return painting(c * (1 - a) + col * a, r=5, bristle=0.035, detail=0.3, L=8, seed=seed)


def layer(src, dst, **kw):
    rgb, a = rd(src)
    wr(dst, painting(bleed(rgb, a), **kw), ragged(a))


if __name__ == "__main__":
    layer(sys.argv[1], sys.argv[2])
