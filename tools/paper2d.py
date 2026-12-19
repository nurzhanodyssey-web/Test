"""2D paper-collage map inserts (cut-out countries with white scissor edges and soft shadows,
flat yellow, red yarn, black label strips, a red pin, stop motion on twos).

  python3 tools/paper2d.py            # all scenes -> renders/clips_2d/<name>.mp4
  python3 tools/paper2d.py maginot    # one scene

Country outlines: Natural Earth 1:50m (public domain), assets/geo/ne_50m_countries.geojson.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{R}/renders/clips_2d"
W, H, S = 1920, 1080, 2  # draw at 2x, downscale for clean edges
FPS = 24
SANS = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
YELLOW = (247, 206, 62)
LAND = (226, 219, 200)
SEA = (189, 209, 212)
RED = (208, 34, 40)
INK = (24, 22, 20)

GEO = None


def countries():
    global GEO
    if GEO is None:
        d = json.load(open(f"{R}/assets/geo/ne_50m_countries.geojson"))
        GEO = {}
        for f in d["features"]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            GEO[f["properties"]["NAME"]] = [p[0] for p in polys]
    return GEO


class Proj:
    def __init__(self, lon0, lon1, lat0, lat1):
        self.c = math.cos(math.radians((lat0 + lat1) / 2))
        self.lon0, self.lat1 = lon0, lat1
        w = (lon1 - lon0) * self.c
        h = lat1 - lat0
        self.k = min(W * S / w, H * S / h)  # the whole bbox stays in frame
        self.ox = (W * S - w * self.k) / 2
        self.oy = (H * S - h * self.k) / 2

    def __call__(self, lon, lat):
        return (self.ox + (lon - self.lon0) * self.c * self.k, self.oy + (self.lat1 - lat) * self.k)


def paper(color, seed, size=(W * S, H * S)):
    r = np.random.default_rng(seed)
    w, h = size
    g = r.standard_normal((h // 4, w // 4)).astype(np.float32)
    g = np.array(Image.fromarray(((g * 18) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
                 .filter(ImageFilter.GaussianBlur(2)), np.float32) - 128
    fine = r.standard_normal((h, w)).astype(np.float32) * 5
    a = np.array(color, np.float32)[None, None, :] + (g * 0.35 + fine)[:, :, None]
    yy, xx = np.mgrid[0:h, 0:w]
    vig = 1 - 0.18 * (((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) * 2.2)
    return Image.fromarray((a * vig[:, :, None]).clip(0, 255).astype(np.uint8))


def cutout_layer(shapes, edge=14, shadow=(10, 14), blur=10, alpha=0.38):
    """shapes: list of (list of xy polygons, fill). Returns RGBA layer with white edges + shadow."""
    size = (W * S, H * S)
    white = Image.new("L", size, 0)
    dw = ImageDraw.Draw(white)
    for polys, _ in shapes:
        for p in polys:
            if len(p) > 2:
                dw.polygon(p, fill=255)
                dw.line(p + [p[0]], fill=255, width=edge * 2, joint="curve")
    sh = white.filter(ImageFilter.GaussianBlur(blur))
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    shadow_img = Image.new("RGBA", size, (40, 30, 20, 0))
    shadow_img.putalpha(sh.point(lambda v: int(v * alpha)))
    layer.alpha_composite(shadow_img, shadow)
    wl = Image.new("RGBA", size, (252, 250, 244, 0))
    wl.putalpha(white)
    layer.alpha_composite(wl)
    d = ImageDraw.Draw(layer)
    for polys, fill in shapes:
        for p in polys:
            if len(p) > 2:
                d.polygon(p, fill=fill + (255,))
    for polys, _ in shapes:  # thin white cut line between neighbours
        for p in polys:
            if len(p) > 2:
                d.line(p + [p[0]], fill=(252, 250, 244, 255), width=3 * S, joint="curve")
    # subtle paper grain on the cut-outs
    return layer


def country_shapes(proj, names, highlight, bbox):
    out = []
    lon0, lon1, lat0, lat1 = bbox
    for name in names:
        polys = []
        for ring in countries()[name]:
            xs = [p[0] for p in ring]
            ys = [p[1] for p in ring]
            if max(xs) < lon0 - 15 or min(xs) > lon1 + 15 or max(ys) < lat0 - 10 or min(ys) > lat1 + 10:
                continue
            polys.append([proj(x, y) for x, y in ring])
        out.append((polys, YELLOW if name == highlight else LAND))
    return out


# ------------------------------------------------------------------ animated pieces
def ease_back(u):
    u = min(max(u, 0), 1)
    c = 1.9
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def strip(d_img, text, xy, size=46, rot=-3.0, bg=INK, fg=(255, 255, 255), scale=1.0, font=SANS):
    if scale <= 0.01:
        return
    f = ImageFont.truetype(font, int(size * S * scale))
    tw, th = f.getbbox(text)[2], f.getbbox("Ag")[3]
    pad = int(16 * S * scale)
    im = Image.new("RGBA", (tw + pad * 2 + 12, th + pad * 2 + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((6, 6, im.width - 6, im.height - 6), fill=(252, 250, 244, 255))
    d.rectangle((12, 12, im.width - 12, im.height - 12), fill=bg + (255,))
    d.text((pad + 6, pad + 2), text, font=f, fill=fg)
    im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    shadow = Image.new("RGBA", im.size, (40, 30, 20, 0))
    shadow.putalpha(im.getchannel("A").point(lambda v: v * 0.4).filter(ImageFilter.GaussianBlur(6)))
    x, y = int(xy[0] - im.width / 2), int(xy[1] - im.height / 2)
    d_img.alpha_composite(shadow, (x + 8, y + 12))
    d_img.alpha_composite(im, (x, y))


def pin(img, xy, drop):
    """red map pin; drop 0..1 (falls from above with a bounce)"""
    if drop <= 0:
        return
    x, y = xy
    off = (1 - ease_back(drop)) * 260 * S
    y = y - off
    r = 30 * S
    d = ImageDraw.Draw(img)
    # shadow on the map
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((x - r * 0.9, xy[1] - r * 0.25, x + r * 0.9, xy[1] + r * 0.25), fill=(40, 30, 20, 110))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d.polygon([(x - r * 0.82, y - r * 1.7), (x + r * 0.82, y - r * 1.7), (x, y)], fill=RED)
    d.ellipse((x - r, y - r * 3.0, x + r, y - r * 1.0), fill=RED, outline=(252, 250, 244), width=5 * S)
    d.polygon([(x - r * 0.72, y - r * 1.55), (x + r * 0.72, y - r * 1.55), (x, y - 4 * S)], fill=RED)
    d.ellipse((x - r * 0.38, y - r * 2.38, x + r * 0.38, y - r * 1.62), fill=(252, 250, 244))


def yarn(img, pts, u, width=11, color=RED, seed=0):
    if u <= 0:
        return
    # resample along length, add a slight hand wobble
    p = np.array(pts, float)
    seg = np.hypot(*np.diff(p, axis=0).T)
    L = np.concatenate([[0], np.cumsum(seg)])
    n = max(2, int(L[-1] / (6 * S)))
    s = np.linspace(0, L[-1] * min(u, 1), n)
    x = np.interp(s, L, p[:, 0])
    y = np.interp(s, L, p[:, 1])
    r = np.random.default_rng(seed)
    wob = np.convolve(r.standard_normal(len(s) + 20), np.ones(20) / 20, "same")[: len(s)] * 4 * S
    pts2 = list(zip(x + wob, y - wob))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).line([(a + 5 * S, b + 7 * S) for a, b in pts2], fill=(40, 30, 20, 120), width=width * S, joint="curve")
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(img).line(pts2, fill=color, width=width * S, joint="curve")


def arrow(img, pts, u, width=22):
    if u <= 0:
        return
    p = np.array(pts, float)
    seg = np.hypot(*np.diff(p, axis=0).T)
    L = np.concatenate([[0], np.cumsum(seg)])
    s = np.linspace(0, L[-1] * min(u, 1), 60)
    x, y = np.interp(s, L, p[:, 0]), np.interp(s, L, p[:, 1])
    d = ImageDraw.Draw(img)
    ln = list(zip(x, y))
    d.line(ln, fill=(252, 250, 244), width=(width + 10) * S, joint="curve")
    d.line(ln, fill=INK, width=width * S, joint="curve")
    a = math.atan2(y[-1] - y[-3], x[-1] - x[-3])
    hl = 52 * S
    tip = (x[-1] + math.cos(a) * hl * 0.6, y[-1] + math.sin(a) * hl * 0.6)
    l1 = (tip[0] - math.cos(a - 0.6) * hl, tip[1] - math.sin(a - 0.6) * hl)
    l2 = (tip[0] - math.cos(a + 0.6) * hl, tip[1] - math.sin(a + 0.6) * hl)
    d.polygon([tip, l1, l2], fill=INK, outline=(252, 250, 244), width=4 * S)


def headline(img, text, xy, swipe, size=64):
    """serif line on a paper card with a yellow highlighter swipe behind it"""
    f = ImageFont.truetype(SERIF, size * S)
    bb = f.getbbox(text)
    x, y = xy
    card = (x - 30 * S, y - 26 * S, x + bb[2] + 30 * S, y + bb[3] + 26 * S)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((card[0] + 10 * S, card[1] + 14 * S, card[2] + 10 * S, card[3] + 14 * S), fill=(40, 30, 20, 100))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(img)
    d.rectangle(card, fill=(250, 247, 238))
    if swipe > 0:
        w = (bb[2] + 16 * S) * min(1, swipe)
        d.rectangle((x - 8 * S, y + bb[3] * 0.35, x - 8 * S + w, y + bb[3] + 8 * S), fill=YELLOW)
    d.text((x, y), text, font=f, fill=INK)


# ------------------------------------------------------------------ scenes
def scene_maginot():
    bbox = (-3.5, 13.5, 43.3, 54.0)
    P = Proj(*bbox)
    names = ["France", "Belgium", "Luxembourg", "Netherlands", "Germany", "Switzerland", "Italy", "Spain",
             "United Kingdom", "Austria", "Denmark", "Czechia", "Andorra"]
    base = paper(SEA, 1)
    base.paste(Image.alpha_composite(base.convert("RGBA"), cutout_layer(country_shapes(P, names, "France", bbox))))
    line = [P(5.85, 49.5), P(6.5, 49.45), P(7.05, 49.15), P(7.6, 49.08), P(8.15, 48.97), P(7.8, 48.55),
            P(7.6, 48.1), P(7.55, 47.6)]
    belg = [P(2.55, 51.08), P(3.3, 50.75), P(4.15, 50.3), P(4.85, 50.05), P(5.8, 49.55)]
    arr = [P(8.6, 51.7), P(6.2, 50.9), P(4.4, 50.4), P(3.0, 49.4)]

    def draw(t):
        img = base.convert("RGBA")
        yarn(img, line, (t - 0.25) / 0.6, width=13)
        strip(img, "maginot line", P(10.2, 47.9), 44, rot=-4, scale=ease_back((t - 0.55) / 0.25))
        # unprotected Belgian border: dashed, blinking
        if t > 0.95:
            on = int((t - 0.95) * 6) % 2 == 0
            d = ImageDraw.Draw(img)
            for i in range(len(belg) - 1):
                a, b = np.array(belg[i]), np.array(belg[i + 1])
                for k in range(0, 10, 2):
                    p0, p1 = a + (b - a) * k / 10, a + (b - a) * (k + 1) / 10
                    d.line([tuple(p0), tuple(p1)], fill=RED if on else (252, 250, 244), width=10 * S)
            strip(img, "belgium: no wall", P(4.2, 51.35), 40, rot=3, bg=RED, scale=ease_back((t - 1.05) / 0.25))
        arrow(img, arr, (t - 1.35) / 0.8)
        return img
    return draw, 2.6, (1.0, 1.05)


def scene_chernobyl():
    bbox = (19.0, 42.0, 43.5, 56.5)
    P = Proj(*bbox)
    names = ["Ukraine", "Belarus", "Poland", "Russia", "Moldova", "Romania", "Slovakia", "Hungary", "Lithuania",
             "Latvia", "Turkey", "Bulgaria", "Georgia", "Serbia", "Czechia", "Austria", "Estonia"]
    base = paper(SEA, 2)
    base.paste(Image.alpha_composite(base.convert("RGBA"), cutout_layer(country_shapes(P, names, "Ukraine", bbox))))
    ch = P(30.10, 51.39)

    def draw(t):
        img = base.convert("RGBA")
        strip(img, "soviet ukraine", P(33.5, 47.6), 40, rot=-3, scale=ease_back((t - 0.2) / 0.25))
        pin(img, ch, (t - 0.55) / 0.45)
        strip(img, "chernobyl", (ch[0] + 250 * S, ch[1] - 70 * S), 46, rot=2, bg=RED, scale=ease_back((t - 1.0) / 0.25))
        headline(img, "April 26, 1986", (170 * S, 130 * S), (t - 1.3) / 0.35)
        return img
    return draw, 3.3, (1.0, 1.06)


def scene_gulf():
    bbox = (-101.0, -77.0, 16.5, 34.0)
    P = Proj(*bbox)
    names = ["United States of America", "Mexico", "Cuba", "Guatemala", "Belize", "Honduras", "Bahamas",
             "El Salvador", "Haiti", "Jamaica"]
    base = paper(SEA, 3)
    base.paste(Image.alpha_composite(base.convert("RGBA"), cutout_layer(country_shapes(P, names, None, bbox))))
    rig = P(-88.39, 28.74)

    def draw(t):
        img = base.convert("RGBA")
        strip(img, "gulf of mexico", P(-91.5, 24.6), 46, rot=-3, scale=ease_back((t - 0.15) / 0.25))
        pin(img, rig, (t - 0.45) / 0.45)
        strip(img, "deepwater horizon", (rig[0] + 300 * S, rig[1] - 60 * S), 40, rot=2, bg=RED,
              scale=ease_back((t - 0.85) / 0.25))
        headline(img, "April 20, 2010", (170 * S, 130 * S), (t - 1.1) / 0.35)
        return img
    return draw, 2.4, (1.03, 1.08)


def pin_scene(bbox, names, hi, where, pin_label, title, dur, seed, region=None, zoom=(1.0, 1.06), lab_dx=260, lab_dy=-70):
    """generic: country map, one highlighted country, an optional region strip, a pin + label, a dated headline"""
    def make():
        P = Proj(*bbox)
        base = paper(SEA, seed)
        base.paste(Image.alpha_composite(base.convert("RGBA"), cutout_layer(country_shapes(P, names, hi, bbox))))
        at = P(*where)

        def draw(t):
            img = base.convert("RGBA")
            if region:
                strip(img, region[0], P(*region[1]), 40, rot=-3, scale=ease_back((t - 0.2) / 0.25))
            pin(img, at, (t - 0.45) / 0.45)
            strip(img, pin_label, (at[0] + lab_dx * S, at[1] + lab_dy * S), 44, rot=2, bg=RED, scale=ease_back((t - 0.85) / 0.25))
            if title:
                headline(img, title, (170 * S, 130 * S), (t - 1.1) / 0.35)
            return img
        return draw, dur, zoom
    return make


SCENES = {"maginot": scene_maginot, "chernobyl": scene_chernobyl, "gulf": scene_gulf,
          "stockholm": pin_scene((5.0, 32.0, 53.5, 67.0),
                                 ["Sweden", "Norway", "Finland", "Denmark", "Estonia", "Latvia", "Lithuania", "Germany",
                                  "Poland", "Russia"], "Sweden", (18.07, 59.33), "stockholm", "Stockholm, 1628", 3.4, 4),
          "oregon": pin_scene((-131.0, -63.0, 18.0, 58.0), ["United States of America", "Canada", "Mexico", "Cuba", "Bahamas"],
                              "United States of America", (-121.31, 44.06), "the last blockbuster", "Bend, Oregon", 2.6, 5,
                              lab_dx=300, lab_dy=60),
          }


def render(name):
    draw, dur, (z0, z1) = SCENES[name]()
    os.makedirs(OUT, exist_ok=True)
    out = f"{OUT}/{name}.mp4"
    n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    last = None
    for i in range(n):
        if i % 2 == 0:  # stop motion on twos, with a little camera jitter per held frame
            t = i / FPS
            img = draw(t)
            z = z0 + (z1 - z0) * t / dur
            r = np.random.default_rng(i)
            jx, jy = r.uniform(-3, 3) * S, r.uniform(-3, 3) * S
            cw, chh = W * S / z, H * S / z
            x0 = (W * S - cw) / 2 + jx
            y0 = (H * S - chh) / 2 + jy
            last = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + chh))).resize((W, H), Image.LANCZOS).convert("RGB")
        p.stdin.write(last.tobytes())
    p.stdin.close()
    p.wait()
    print(out)
    return out


if __name__ == "__main__":
    for nm in (sys.argv[1:] or SCENES):
        render(nm)
