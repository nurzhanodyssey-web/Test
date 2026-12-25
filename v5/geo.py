"""flat maps from Natural Earth 1:50m (public domain): sea, land, borders, coloured countries -> one big sprite"""
import functools
import json
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from flat import R, Sp, noise, prem


@functools.lru_cache(1)
def world():
    d = json.load(open(f"{R}/assets/geo/ne_50m_countries.geojson"))
    o = {}
    for f in d["features"]:
        g = f["geometry"]
        o[f["properties"]["NAME"]] = [np.array(p[0], float)[:, :2] for p in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]])]
    return o


class Map:
    """part of the world lon0..lon1 round the latitude `lat`, drawn w px wide; xy(lon, lat) -> px of the sprite"""
    STY = dict(white=((190, 224, 246), (252, 252, 250), (206, 210, 214)), old=((196, 180, 140), (233, 217, 178), (150, 120, 80)), dark=((20, 26, 38), (52, 60, 76), (84, 94, 114)), sepia=((160, 186, 184), (238, 226, 196), (170, 150, 116)))

    def __init__(self, lon0, lon1, lat, w=3000, h=1700, style="white", fill=(), key=None):
        self.c = math.cos(math.radians(lat))
        self.lon0, self.k = lon0, w / ((lon1 - lon0) * self.c)
        self.lat1 = lat + h / 2 / self.k
        self.w, self.h = w, h
        sea, land, brd = self.STY[style]
        z = 2
        im = Image.new("RGB", (w * z, h * z), sea)
        L = Image.new("L", (w * z, h * z), 0)
        dl = ImageDraw.Draw(L)
        P = {}
        for n, ps in world().items():
            q = []
            for p in ps:
                x, y = (p[:, 0] - lon0) * self.c * self.k * z, (self.lat1 - p[:, 1]) * self.k * z
                if x.max() < 0 or x.min() > w * z or y.max() < 0 or y.min() > h * z:
                    continue
                q.append(list(map(tuple, np.column_stack([x, y]))))
            if q:
                P[n] = q
                for a in q:
                    dl.polygon(a, fill=255)
        s = L.filter(ImageFilter.GaussianBlur(7 * z))
        im = Image.composite(Image.new("RGB", im.size, tuple(int(v * 0.86) for v in sea)), im, s.point(lambda v: int(v * 0.8)))
        d = ImageDraw.Draw(im)
        F = dict(fill)
        for n, q in P.items():
            for a in q:
                d.polygon(a, fill=F.get(n, land))
        for n, q in P.items():
            for a in q:
                d.line(a + a[:1], fill=brd, width=int(1.4 * z), joint="curve")
        a = prem(im.resize((w, h), Image.LANCZOS))
        if style in ("old", "sepia"):
            n = noise(w, h, 120, 3) * 0.03 + noise(w, h, 8, 4) * 0.012 + noise(w, h, 1.2, 5) * 0.018
            a[..., :3] = np.clip(a[..., :3] * (1 + n[..., None]), 0, 1)
        self.sp = Sp(a)

    def xy(self, lon, lat):
        return (lon - self.lon0) * self.c * self.k, (self.lat1 - lat) * self.k


@functools.lru_cache(6)
def mp(*a, **k):
    return Map(*a, **k)


class View:
    """a map under a moving camera: v = View(c, map, (lon, lat, zoom), (lon, lat, zoom), t0, t1); v(lon, lat) -> stage px"""
    def __init__(self, c, m, a, b=None, t0=0.0, t1=None, kind="io"):
        from flat import ease, W, H
        b = b or a
        t1 = c.T if t1 is None else t1
        q = ease((c.t - t0) / max(1e-6, t1 - t0), kind)
        (x0, y0), (x1, y1) = m.xy(*a[:2]), m.xy(*b[:2])
        z = a[2] * (b[2] / a[2]) ** q
        u = q if abs(a[2] - b[2]) < 1e-3 else (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2])
        self.m, self.z = m, z * W / m.w
        self.x, self.y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
        hw, hh = W / 2 / self.z, H / 2 / self.z
        self.x, self.y = min(max(self.x, hw), m.w - hw), min(max(self.y, hh), m.h - hh)
        c.put(m.sp, W / 2 - (self.x - m.w / 2) * self.z, H / 2 - (self.y - m.h / 2) * self.z, self.z)

    def __call__(self, lon, lat):
        x, y = self.m.xy(lon, lat)
        return 960 + (x - self.x) * self.z, 540 + (y - self.y) * self.z


def arc(a, b, bend=0.2, n=40):
    """curved route between two points"""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    c = (a + b) / 2 + np.array([d[1], -d[0]]) * bend
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b
