"""Cover of video 4: three real looking panels, big numbers on top (same layout as videos 1 and 3) -> project4/thumbnail.png + .jpg
Photographs: NASA/KSC (lightning, 10 June 2022) and NASA/GSFC/Jefferson Beck (Geikie Plateau), public domain."""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = f"{R}/assets/cover4"
W, H, GAP, Q = 1280, 720, 8, 2
pw = (W - 2 * GAP) // 3


def fit(im, box):
    return im.crop(box).resize((pw * Q, H * Q), Image.LANCZOS)


def arr(im):
    return np.asarray(im.convert("RGB"), np.float32) / 255


def img(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


def bolt():
    im = Image.open(f"{C}/lightning.jpg").convert("RGB")
    h = 690                                                                  # bolt, horizon and its light on the water
    w = h * pw / H
    x = 772 - w * 0.60
    a = arr(fit(im.filter(ImageFilter.MedianFilter(3)), (int(x), 0, int(x + w), h)))
    n = cv2.fastNlMeansDenoisingColored((np.clip(a, 0, 1) * 255).astype(np.uint8), None, 5, 8, 5, 15)
    a = 0.8 * n.astype(np.float32) / 255 + 0.2 * a
    a = np.clip((a - 0.02) * 1.12, 0, 1)
    a = a * np.array([0.90, 0.98, 1.20], np.float32)
    g = arr(img(a).filter(ImageFilter.GaussianBlur(60)))
    a = 1 - (1 - a) * (1 - 0.55 * g)
    yy = np.linspace(0, 1, H * Q, dtype=np.float32)[:, None, None]
    a = a * (1 - 0.45 * np.clip((yy - 0.80) / 0.2, 0, 1))
    m = Image.open(f"{C}/man.png").convert("RGBA")
    k = 0.92
    m = m.resize((int(m.width * k * pw * Q / m.width), int(m.height * k * pw * Q / m.width)), Image.LANCZOS)
    b = m.getbbox()
    m = m.crop(b)
    px, py = int(pw * Q * 0.30 - m.width / 2), int(H * Q * 1.02 - m.height)
    rgb, al = np.asarray(m, np.float32)[..., :3] / 255, np.asarray(m, np.float32)[..., 3:] / 255
    rgb = rgb * np.array([0.66, 0.76, 1.05], np.float32) * 0.80
    y1 = min(H * Q, py + m.height)
    x0, x1 = max(0, px), min(pw * Q, px + m.width)
    s = a[py:y1, x0:x1]
    al, rgb = al[: y1 - py, x0 - px:x1 - px], rgb[: y1 - py, x0 - px:x1 - px]
    a[py:y1, x0:x1] = s * (1 - al) + rgb * al
    return img(a)


def fall():
    im = Image.open(f"{C}/mountains.jpg").convert("RGB")
    h = im.height * 0.80
    w = h * pw / H
    x, y = im.width * 0.50 - w / 2, im.height * 0.02
    a = arr(fit(im, (int(x), int(y), int(x + w), int(y + h))))
    a = np.clip((a - 0.10) * 1.22, 0, 1) ** 1.06
    a = a * np.array([0.93, 1.0, 1.10], np.float32)
    b = arr(img(a).filter(ImageFilter.GaussianBlur(2.4)))                    # far away, a little out of focus
    haze = np.array([0.80, 0.88, 0.97], np.float32)
    a = b * 0.90 + haze * 0.10
    m = Image.open(f"{C}/fall.png").convert("RGBA")
    m = m.crop(m.getbbox()).rotate(-14, Image.BICUBIC, expand=True)
    k = pw * Q * 0.80 / m.width
    m = m.resize((int(m.width * k), int(m.height * k)), Image.LANCZOS)
    m = m.filter(ImageFilter.GaussianBlur(0.6))
    px, py = int(pw * Q * 0.51 - m.width / 2), int(H * Q * 0.63 - m.height / 2)
    rgb, al = np.asarray(m, np.float32)[..., :3] / 255, np.asarray(m, np.float32)[..., 3:] / 255
    s = a[py:py + m.height, px:px + m.width]
    s[:] = s * (1 - al) + np.clip(rgb * 1.02, 0, 1) * al
    return img(a)


def clover():
    im = Image.open(f"{C}/clover.png").convert("RGB")
    a = arr(im.resize((pw * Q, H * Q), Image.LANCZOS))
    yy, xx = np.mgrid[0:H * Q, 0:pw * Q].astype(np.float32)
    v = np.exp(-(((xx / (pw * Q) - 0.5) / 0.75) ** 2 + ((yy / (H * Q) - 0.55) / 0.62) ** 2) * 1.0)[..., None]
    bg = np.array([0.10, 0.055, 0.02], np.float32) * np.exp(-((yy / (H * Q) - 0.25) / 0.28) ** 2)[..., None]
    return img(1 - (1 - a * (0.55 + 0.55 * v)) * (1 - bg))


PANELS = [(bolt, "7 TIMES", 1.10, 1.06), (fall, "33,000 FT", 1.12, 1.05), (clover, "$20M", 1.10, 1.08)]


def main(out=f"{R}/project4/thumbnail"):
    cv = Image.new("RGB", (W, H), "white")
    for k, (fn, txt, col, con) in enumerate(PANELS):
        im = fn().resize((pw, H), Image.LANCZOS)
        im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(col)).enhance(con).filter(ImageFilter.UnsharpMask(1.3, 60, 2))
        im = ImageChops.screen(im, im.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.12)))
        shade = Image.linear_gradient("L").resize((pw, H)).point(lambda v: 255 - min(255, int(v * 2.4)))
        im = Image.composite(Image.new("RGB", (pw, H), "black"), im, shade.point(lambda v: int(v * 0.42)))
        x0 = k * (pw + GAP)
        cv.paste(im, (x0, 0))
        d, size = ImageDraw.Draw(cv), 170
        while True:
            font = ImageFont.truetype(f"{R}/assets/fonts/Anton.ttf", size)
            if d.textlength(txt, font=font) <= pw - 36:
                break
            size -= 2
        d.text((x0 + pw / 2, 34 + (170 - size) * 0.42), txt, font=font, fill="white", stroke_width=10, stroke_fill="black", anchor="mt")
    cv.save(out + ".png")
    cv.save(out + ".jpg", quality=93, subsampling=0)
    print(out, cv.size)


if __name__ == "__main__":
    main(*sys.argv[1:2])
