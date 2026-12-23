"""Satellite zooms for video 3 (space -> city).
Sources: NASA Blue Marble (public domain) and the ESA WorldCover 2021 Sentinel-2 composite (CC BY 4.0, read from AWS open data).
python3 v3/sat.py fetch <place> ...   builds project3/photos/sat/<place>_L*.npz ; Zoom(place).frame(...) draws a frame."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import concurrent.futures as cf
import math
import os
import sys

import cv2
import numpy as np

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
D = f"{R}/{PROJ}/photos/sat"
RE = 6371.0
W, H = 1920, 1080
# lat, lon, extra centre shift
PLACES = {"jamaica": (18.4935, -77.5900), "fortaleza": (-3.7275, -38.5270), "antwerp": (51.2150, 4.4170), "london": (51.5090, -0.1050),
          "boston": (42.3500, -71.0750), "dhaka": (23.7280, 90.4170), "baghdad": (33.3300, 44.4000), "pyongyang": (39.0250, 125.7500),
          "manila": (14.5950, 120.9940), "newyork": (40.7085, -74.0089)}
LV = ((14.0, 8.0, 150), (2.6, 1.5, 800), (0.40, 0.225, 12000))         # degrees wide, high, pixels per degree


def _tile(la, lo):
    n = f"{'N' if la >= 0 else 'S'}{abs(la):02d}{'E' if lo >= 0 else 'W'}{abs(lo):03d}"
    return f"https://esa-worldcover-s2.s3.eu-central-1.amazonaws.com/rgbnir/2021/{n[:3]}/ESA_WorldCover_10m_2021_v200_{n}_S2RGBNIR.tif"


def fetch(name):
    os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif", GDAL_HTTP_TIMEOUT="60",
                      GDAL_HTTP_MAX_RETRY="3", GDAL_HTTP_RETRY_DELAY="1", GDAL_CACHEMAX="256")
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.windows import from_bounds
    la, lo = PLACES[name]
    os.makedirs(D, exist_ok=True)
    for k, (dw, dh, ppd) in enumerate(LV):
        out = f"{D}/{name}_L{k}.npy"
        if os.path.exists(out):
            continue
        cw = 1 / max(0.35, math.cos(math.radians(la)))                  # keep the ground width when far from the equator
        x0, x1, y0, y1 = lo - dw * cw / 2, lo + dw * cw / 2, la - dh / 2, la + dh / 2
        px, py = int(round((x1 - x0) * ppd / cw)), int(round((y1 - y0) * ppd))
        A = np.zeros((4, py, px), np.uint16)
        jobs = [(a, b) for a in range(math.floor(y0), math.floor(y1) + 1) for b in range(math.floor(x0), math.floor(x1) + 1)]

        def one(j):
            a, b = j
            u0, u1, v0, v1 = max(x0, b), min(x1, b + 1), max(y0, a), min(y1, a + 1)
            c0, c1 = int(round((u0 - x0) / (x1 - x0) * px)), int(round((u1 - x0) / (x1 - x0) * px))
            r0, r1 = int(round((y1 - v1) / (y1 - y0) * py)), int(round((y1 - v0) / (y1 - y0) * py))
            if c1 <= c0 or r1 <= r0:
                return
            try:
                with rasterio.open(_tile(a, b)) as d:
                    q = d.read([1, 2, 3, 4], window=from_bounds(u0, v0, u1, v1, d.transform), out_shape=(4, r1 - r0, c1 - c0), resampling=Resampling.average)
                A[:, r0:r1, c0:c1] = q
            except rasterio.errors.RasterioIOError:
                pass                                                     # open sea: no tile
        with cf.ThreadPoolExecutor(8) as ex:
            list(ex.map(one, jobs))
        np.save(out, A)
        np.save(out.replace(".npy", "_b.npy"), np.array([x0, x1, y0, y1]))
        print(name, "L", k, A.shape, f"{(A[1] > 0).mean():.2f} filled", flush=True)


def _look(A, lv=2):
    """reflectance -> natural looking RGB + coverage"""
    a = A.astype(np.float32) / 10000.0
    ok = (A[:3].min(0) > 0).astype(np.float32)
    rgb = np.stack([a[0], a[1], a[2] * 1.02], -1)
    ndwi = (a[1] - a[3]) / np.maximum(a[1] + a[3], 1e-4)
    wat = np.clip((ndwi - 0.02) / 0.22, 0, 1) * np.clip((0.16 - a[3]) / 0.06, 0, 1)
    b = np.clip(rgb / 0.255, 0, 1) ** 0.70
    g = b.mean(-1, keepdims=True)
    b = np.clip(g + (b - g) * 1.28, 0, 1)
    sea = np.array([0.030, 0.100, 0.215], np.float32) + b * np.array([0.34, 0.52, 0.66], np.float32)
    b = b + (sea - b) * wat[..., None] * 0.88
    miss = ok < 0.5
    if miss.any():                                                       # open sea without data: continue the water colour, far out fade to the globe picture
        w_ = (wat * ok > 0.5).astype(np.float32)
        q = 8
        sz = (max(4, ok.shape[1] // q), max(4, ok.shape[0] // q))
        ws = cv2.resize(w_, sz, interpolation=cv2.INTER_AREA)
        cs = cv2.resize(b * w_[..., None], sz, interpolation=cv2.INTER_AREA)
        num, den = np.zeros_like(cs), np.zeros_like(ws)
        for sg, g_ in ((4, 1.0), (14, 1e-3), (50, 1e-6), (180, 1e-9)):
            num += cv2.GaussianBlur(cs, (0, 0), sg) * g_
            den += cv2.GaussianBlur(ws, (0, 0), sg) * g_
        fill = cv2.resize(cv2.GaussianBlur(num / np.maximum(den, 1e-14)[..., None], (0, 0), 3), (ok.shape[1], ok.shape[0]), interpolation=cv2.INTER_CUBIC)
        e = cv2.GaussianBlur(ok, (0, 0), 6)
        e = np.clip((e - 0.55) / 0.4, 0, 1)[..., None] * ok[..., None]
        near = cv2.GaussianBlur((wat * ok), (0, 0), 6)
        land = ((ok > 0.5) & (near < 0.35))[..., None]
        b = np.where(land, b, fill + (b - fill) * e)
        dt = cv2.distanceTransform(miss.astype(np.uint8), cv2.DIST_L2, 5) / ok.shape[1]
        r = (0.015, 0.22, 9.0)[lv]
        ok = np.clip(1.25 - dt / r, 0, 1)
        ok = ok * ok * (3 - 2 * ok)
    return (np.clip(b, 0, 1) * 255).astype(np.uint8), ok


class Zoom:
    def __init__(self, name, night=0.0):
        self.la, self.lo = PLACES[name]
        self.L = []
        bm = cv2.imread(f"{R}/assets/geo/blue_marble.jpg")[..., ::-1]
        x = bm.astype(np.float32) / 255
        x = np.clip(x * 1.22, 0, 1) ** 0.86
        self.L.append(self._mips((x * 255).astype(np.uint8), None, (-180, 180, -90, 90), 0))
        for k in range(3):
            p = f"{D}/{name}_L{k}.npy"
            im, ok = _look(np.load(p), k)
            h, w = ok.shape
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            e = np.minimum(np.minimum(xx, w - 1 - xx) / (0.16 * w), np.minimum(yy, h - 1 - yy) / (0.16 * h))
            al = np.clip(e, 0, 1)
            al = al * al * (3 - 2 * al) * cv2.erode(ok, np.ones((3, 3)))
            self.L.append(self._mips(im, (al * 255).astype(np.uint8), tuple(np.load(p.replace(".npy", "_b.npy"))), k + 1))
        r = np.random.default_rng(3)
        st = np.zeros((H, W), np.float32)
        for x, y, b in zip(r.integers(2, W - 2, 900), r.integers(2, H - 2, 900), r.random(900) ** 4):
            st[y, x] = b
        self.stars = cv2.GaussianBlur(st, (0, 0), 0.7) * 2.2

    @staticmethod
    def _mips(im, al, bnd, k):
        M = [(im, al)]
        while min(im.shape[:2]) > 300:
            im = cv2.pyrDown(im)
            al = cv2.pyrDown(al) if al is not None else None
            M.append((im, al))
        return M, bnd, k

    def frame(self, dist, tilt=0.0, az=0.0, fov=38.0, dla=0.0, dlo=0.0):
        """camera `dist` km from the target, tilted `tilt` degrees from straight down, looking towards azimuth az"""
        la, lo = math.radians(self.la + dla), math.radians(self.lo + dlo)
        up = np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
        ea = np.array([-math.sin(lo), math.cos(lo), 0.0])
        no = np.cross(up, ea)
        a, t = math.radians(az), math.radians(tilt)
        fw_g = no * math.cos(a) + ea * math.sin(a)                        # ground direction we look along
        ri = ea * math.cos(a) - no * math.sin(a)
        P = up * RE + (up * math.cos(t) - fw_g * math.sin(t)) * dist
        f = -(up * math.cos(t) - fw_g * math.sin(t))
        u = np.cross(ri, f)
        k = math.tan(math.radians(fov / 2))
        gw, gh = 241, 136
        X, Y = np.meshgrid(np.linspace(-1, 1, gw), np.linspace(-1, 1, gh))
        d = f[None, None] + X[..., None] * k * ri + (-Y * k * H / W)[..., None] * u
        d /= np.linalg.norm(d, axis=-1, keepdims=True)
        b = d @ P
        c = P @ P - RE * RE
        disc = b * b - c
        s = -b - np.sqrt(np.maximum(disc, 0))
        q = P + d * s[..., None]
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        lat, lon = np.degrees(np.arcsin(np.clip(q[..., 2], -1, 1))), np.degrees(np.arctan2(q[..., 1], q[..., 0]))
        lon = (lon - math.degrees(lo) + 180) % 360 - 180 + math.degrees(lo)
        lat, lon = (cv2.resize(v.astype(np.float32 if abs(v).max() < 1 else np.float64), (W, H), interpolation=cv2.INTER_LINEAR) for v in (lat, lon))
        dpp = 2 * k * dist / W / 111.2                                    # degrees per pixel in the centre
        out = None
        for M, (x0, x1, y0, y1), lv in self.L:
            w0 = M[0][0].shape[1]
            if lv and (x1 - x0) / (dpp * W) < 0.03:
                continue                                                 # still tiny on screen
            m = int(np.clip(math.floor(math.log2(max(1.0, dpp / ((y1 - y0) / M[0][0].shape[0]))) + 0.35), 0, len(M) - 1))
            im, al = M[m]
            h, w = im.shape[:2]
            mx = ((lon - x0) / (x1 - x0) * w - 0.5).astype(np.float32)
            my = ((y1 - lat) / (y1 - y0) * h - 0.5).astype(np.float32)
            if lv == 0:
                mx %= w
            c_ = cv2.remap(im, mx, my, cv2.INTER_LINEAR if m else cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP if lv == 0 else cv2.BORDER_CONSTANT).astype(np.float32)
            if al is None:
                out = c_
            else:
                a_ = cv2.remap(al, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)[..., None] / 255
                out += (c_ - out) * a_
        # limb and air
        rp = np.linalg.norm(P)
        if rp * math.sin(math.atan(k * 1.15)) > RE * 0.55 or tilt > 40 or dist > 2500:
            X, Y = np.meshgrid(np.linspace(-1, 1, W, dtype=np.float32), np.linspace(-1, 1, H, dtype=np.float32))
            dv = [f[i] + X * k * ri[i] - Y * k * H / W * u[i] for i in range(3)]
            n = np.sqrt(dv[0] ** 2 + dv[1] ** 2 + dv[2] ** 2)
            b = (dv[0] * P[0] + dv[1] * P[1] + dv[2] * P[2]) / n
            near = np.sqrt(np.maximum(P @ P - b * b, 0))                 # closest approach to the centre
            px = 2 * k * dist / W
            a = np.clip((RE - near) / max(px, 1.0) + 0.5, 0, 1)
            rim = np.exp(-np.maximum(near - RE, 0) / 95.0) * (1 - a)
            ins = np.exp(-np.maximum(RE - near, 0) / 420.0) * a
            sky = self.stars[..., None] * 255 * (1 - rim[..., None])
            sky = sky + rim[..., None] * np.array([70, 140, 255], np.float32) * 0.95
            out = out * a[..., None] + sky * (1 - a[..., None])
            out = out + (np.array([120, 175, 255], np.float32) - out) * (ins * 0.55)[..., None]
        return np.clip(out, 0, 255).astype(np.uint8)

    def project(self, la, lo, dist, tilt=0.0, az=0.0, fov=38.0, dla=0.0, dlo=0.0):
        """screen position of a ground point (None behind the horizon)"""
        A, O = math.radians(self.la + dla), math.radians(self.lo + dlo)
        up = np.array([math.cos(A) * math.cos(O), math.cos(A) * math.sin(O), math.sin(A)])
        ea = np.array([-math.sin(O), math.cos(O), 0.0])
        no = np.cross(up, ea)
        a, t = math.radians(az), math.radians(tilt)
        fg = no * math.cos(a) + ea * math.sin(a)
        ri = ea * math.cos(a) - no * math.sin(a)
        P = up * RE + (up * math.cos(t) - fg * math.sin(t)) * dist
        f = -(up * math.cos(t) - fg * math.sin(t))
        u = np.cross(ri, f)
        x, y = math.radians(la), math.radians(lo)
        q = np.array([math.cos(x) * math.cos(y), math.cos(x) * math.sin(y), math.sin(x)]) * RE
        v = q - P
        z = v @ f
        if z <= 0 or (q @ P) < RE * RE:
            return None
        k = math.tan(math.radians(fov / 2))
        return (W / 2 + v @ ri / z / k * W / 2, H / 2 - v @ u / z / k * W / 2)


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        for p in sys.argv[2:] or PLACES:
            fetch(p)
    else:
        z = Zoom(sys.argv[1])
        O = "/tmp/claude-0/s/058532008501/scratchpad/hu/"
        import time
        T = []
        for i, (dd, tl) in enumerate(((13000, 0), (2600, 0), (700, 6), (140, 14), (42, 24), (22, 30))):
            t0 = time.time()
            T.append(cv2.resize(z.frame(dd, tl), (860, 484), interpolation=cv2.INTER_AREA))
            print(dd, round(time.time() - t0, 2))
        cv2.imwrite(O + "sat.jpg", np.vstack([np.hstack(T[:3]), np.hstack(T[3:])])[..., ::-1])
