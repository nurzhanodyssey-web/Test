"""Thumbnail of video 3 in the style of video 1: three real looking panels, big amounts on top -> renders3/thumbnail.png"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import os
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, GAP = 1280, 720, 8
pw = (W - 2 * GAP) // 3
C = f"{R}/assets/cover3"
#         file      centre x, y, zoom  text    colour, contrast, brightness, glints (x, y, size)
PANELS = [("toilet", 0.50, 0.52, 1.00, "$6M", 1.18, 1.10, 1.00, [(0.36, 0.60, 46)]),
          ("gems", 0.50, 0.50, 1.00, "$100M", 1.30, 1.06, 0.96, [(0.33, 0.60, 88), (0.70, 0.53, 50), (0.88, 0.80, 44)]),
          ("crown", 0.50, 0.50, 1.00, "$64T", 1.16, 1.10, 1.14, [(0.455, 0.595, 70), (0.36, 0.71, 34)])]

SHIFT = {"crown": 44, "gems": 14}


def crop(path, cx, cy, zoom):
    im = Image.open(path).convert("RGB")
    h = int(im.height / zoom)
    w = int(h * pw / H)
    if w > im.width:
        w, h = im.width, int(im.width * H / pw)
    x = max(0, min(im.width - w, int(cx * im.width - w / 2)))
    y = max(0, min(im.height - h, int(cy * im.height - h / 2)))
    return im.crop((x, y, x + w, y + h)).resize((pw, H), Image.LANCZOS)


def glint(im, x, y, s):
    """star shaped highlight like a lens with a closed iris"""
    yy, xx = np.mgrid[0:H, 0:pw].astype(np.float32)
    dx, dy = xx - x * pw, yy - y * H
    r = np.hypot(dx, dy) + 1e-3
    a = np.exp(-(r / (s * 0.16)) ** 2) * 1.2 + 0.22 * np.exp(-(r / (s * 0.55)) ** 2)
    for th, k in ((0.0, 1.0), (np.pi / 2, 1.0), (np.pi / 4, 0.45), (-np.pi / 4, 0.45)):
        u, v = dx * np.cos(th) + dy * np.sin(th), -dx * np.sin(th) + dy * np.cos(th)
        a += k * np.exp(-np.abs(v) / (0.018 * s + 0.6) * (1 + np.abs(u) / s * 2)) * np.exp(-(np.abs(u) / (s * k)) ** 1.4)
    o = np.asarray(im, np.float32) / 255
    o = 1 - (1 - o) * (1 - np.clip(a, 0, 1)[..., None] * np.array([1.0, 0.98, 0.94], np.float32))
    return Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8))


def main(out=f"{R}/{REN}/thumbnail.png"):
    cv = Image.new("RGB", (W, H), "white")
    for k, (f, cx, cy, zo, txt, col, con, bri, gl) in enumerate(PANELS):
        im = crop(f"{C}/{f}.png", cx, cy, zo)
        dy = SHIFT.get(f, 0)                                       # lower, so that the amount does not cover the top
        if dy:
            a = np.asarray(im)
            im = Image.fromarray(np.concatenate([np.repeat(a[:1], dy, 0), a[:-dy]]))
            gl = [(x, y + dy / H, q) for x, y, q in gl]
        im = ImageEnhance.Brightness(im).enhance(bri)
        im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(col)).enhance(con)
        im = im.filter(ImageFilter.UnsharpMask(1.4, 70, 2))
        for x, y, s in gl:
            im = glint(im, x, y, s)
        glow = im.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.16))
        im = ImageChops.screen(im, glow)
        shade = Image.linear_gradient("L").resize((pw, H)).point(lambda v: 255 - min(255, int(v * 2.4)))
        im = Image.composite(Image.new("RGB", (pw, H), "black"), im, shade.point(lambda v: int(v * 0.50)))
        x0 = k * (pw + GAP)
        cv.paste(im, (x0, 0))
        d = ImageDraw.Draw(cv)
        size = 170
        while True:
            font = ImageFont.truetype(f"{R}/assets/fonts/Anton.ttf", size)
            tw = d.textlength(txt, font=font)
            if tw <= pw - 40:
                break
            size -= 2
        d.text((x0 + pw / 2, 22 + (170 - size) * 0.62), txt, font=font, fill="white", stroke_width=10, stroke_fill="black", anchor="ma")
    cv.save(out)
    print(out, cv.size)


if __name__ == "__main__":
    main()
