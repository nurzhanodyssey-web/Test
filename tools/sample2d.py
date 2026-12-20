"""Video 2 style sample: animated 2D cut-out over a public-domain painting (Amber Room gift, 1716).
  python3 tools/sample2d.py PAINTING.jpg  -> renders/samples/amber.mp4"""
import math
import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, SEC = 1920, 1080, 24, 5.0
N = int(FPS * SEC)
F = "/usr/share/fonts/opentype/inter/"


def ease(t):
    t = min(max(t, 0), 1)
    return 1 - (1 - t) ** 3


def back(t, s=1.7):  # overshoot ease
    t = min(max(t, 0), 1) - 1
    return t * t * ((s + 1) * t + s) + 1


def text_img(txt, size, weight="Bold", color=(255, 255, 255)):
    f = ImageFont.truetype(F + f"Inter-{weight}.otf", size)
    b = f.getbbox(txt)
    w, h = b[2] - b[0] + 40, b[3] - b[1] + 40
    im = Image.new("RGBA", (w, h))
    sh = Image.new("RGBA", (w, h))
    ImageDraw.Draw(sh).text((20 - b[0] + 3, 20 - b[1] + 4), txt, font=f, fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), txt, font=f, fill=color)
    return im


def gold_frame(pic, border=46):
    w, h = pic.width + 2 * border, pic.height + 2 * border
    fr = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(fr)
    for i in range(border):  # bevelled gold
        k = i / border
        c = (int(150 + 100 * math.sin(k * math.pi)), int(105 + 80 * math.sin(k * math.pi)), int(30 + 30 * k))
        d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=c)
    for i in range(0, w, 22):  # little carved beads
        for y in (border // 2, h - border // 2):
            d.ellipse((i + 4, y - 5, i + 14, y + 5), fill=(250, 215, 120))
    fr.paste(pic, (border, border))
    return fr


def amber_panel(w=480, h=600, seed=3):
    """procedural amber wall panel: honey mosaic, gold rococo frame, shine"""
    random.seed(seed)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):  # warm vertical gradient
        k = y / h
        d.line((0, y, w, y), fill=(int(235 - 60 * k), int(150 - 70 * k), int(40 - 20 * k), 255))
    for _ in range(170):  # mosaic chips of amber
        x, y = random.randint(0, w), random.randint(0, h)
        r = random.randint(14, 34)
        c = random.choice([(255, 190, 70), (230, 130, 30), (190, 85, 20), (255, 210, 110), (160, 70, 15)])
        pts = [(x + r * math.cos(a) * random.uniform(0.7, 1.1), y + r * math.sin(a) * random.uniform(0.7, 1.1))
               for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
        d.polygon(pts, fill=(*c, 235), outline=(120, 55, 10, 255))
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    d = ImageDraw.Draw(im)
    # central medallion
    d.ellipse((w * 0.25, h * 0.28, w * 0.75, h * 0.62), fill=(255, 215, 120, 255), outline=(140, 90, 20), width=10)
    d.ellipse((w * 0.32, h * 0.33, w * 0.68, h * 0.57), fill=(220, 140, 40, 255))
    # gold frame + corner scrolls
    for i in range(26):
        k = i / 26
        d.rectangle((i, i, w - 1 - i, h - 1 - i), outline=(int(170 + 80 * math.sin(k * math.pi)), int(125 + 75 * math.sin(k * math.pi)), 30))
    for cx, cy in ((0, 0), (w, 0), (0, h), (w, h)):
        d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(245, 200, 90), outline=(150, 100, 20), width=6)
    # glossy diagonal shine
    sh = Image.new("RGBA", (w, h))
    ImageDraw.Draw(sh).polygon([(w * 0.1, 0), (w * 0.35, 0), (w * 0.0, h * 0.55), (0, h * 0.3)], fill=(255, 255, 255, 60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    return im


def sparkle(d, x, y, r, a):
    c = (255, 240, 190, int(255 * a))
    d.polygon([(x, y - r), (x + r * 0.22, y), (x, y + r), (x - r * 0.22, y)], fill=c)
    d.polygon([(x - r, y), (x, y + r * 0.22), (x + r, y), (x, y - r * 0.22)], fill=c)


def main(painting):
    src = Image.open(painting).convert("RGB")
    # background: the painting itself, huge, blurred and dark, like a museum wall
    k = W / src.width
    bg = src.resize((W, int(src.height * k)), Image.LANCZOS).crop((0, 200, W, 200 + H))
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new("RGB", (W, H), (25, 15, 10)), 0.55)
    # framed portrait
    ph = 820
    pic = src.resize((int(src.width * ph / src.height), ph), Image.LANCZOS)
    framed = gold_frame(pic)
    shadow = Image.new("RGBA", (framed.width + 80, framed.height + 80))
    shadow.paste((0, 0, 0, 160), (40 + 18, 40 + 26), framed)
    shadow = shadow.filter(ImageFilter.GaussianBlur(22))
    panel = amber_panel()
    t1716 = text_img("1716", 120, "Black")
    tsub = text_img("a gift from the king of prussia", 44, "SemiBold", (240, 225, 200))
    tname = text_img("peter the great", 46, "Bold")
    random.seed(5)
    sparks = [(random.uniform(0.62, 0.95) * W, random.uniform(0.15, 0.8) * H, random.uniform(10, 26), random.uniform(0, 6.28))
              for _ in range(14)]
    out = f"{R}/renders/samples/amber.mp4"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out],
                           stdin=subprocess.PIPE)
    rng = np.random.default_rng(1)
    for i in range(N):
        t = i / FPS
        # slow camera push on the whole plate
        z = 1.0 + 0.05 * t / SEC
        frame = bg.copy().convert("RGBA")
        fx = int(230 - 25 * ease(t / SEC))
        fy = int((H - framed.height) / 2)
        frame.alpha_composite(shadow, (fx - 40, fy - 40))
        frame.alpha_composite(framed, (fx, fy))
        # name label with a pin line pointing at his face
        if t > 0.5:
            a = ease((t - 0.5) / 0.35)
            px, py = fx + framed.width * 0.48, fy + 230
            lx, ly = fx + framed.width * 0.6, fy + 95
            d = ImageDraw.Draw(frame)
            ex = px + (lx - px) * a
            ey = py + (ly - py) * a
            d.line((px, py, ex, ey), fill=(255, 255, 255, 230), width=4)
            d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=(230, 40, 40), outline=(255, 255, 255), width=3)
            if a > 0.6:
                lab = tname.copy()
                lab.putalpha(lab.getchannel("A").point(lambda v: int(v * min(1, (a - 0.6) / 0.4))))
                frame.alpha_composite(lab, (int(lx), int(ly - lab.height / 2)))
        # year title drops in
        if t > 1.2:
            a = back((t - 1.2) / 0.5)
            ty = int(-160 + (40 + 160) * a)
            frame.alpha_composite(t1716, (int(W * 0.78 - t1716.width / 2), ty))
            if t > 1.6:
                s = tsub.copy()
                s.putalpha(s.getchannel("A").point(lambda v: int(v * ease((t - 1.6) / 0.4))))
                frame.alpha_composite(s, (int(W * 0.78 - s.width / 2), ty + 135))
        # the amber panel slides in from the right, swings, settles
        if t > 2.0:
            a = back((t - 2.0) / 0.8, 1.3)
            ang = 8 * math.sin((t - 2.0) * 7) * math.exp(-(t - 2.0) * 2.2)
            p = panel.rotate(ang, expand=True, resample=Image.BICUBIC)
            psh = Image.new("RGBA", (p.width + 60, p.height + 60))
            psh.paste((0, 0, 0, 150), (30 + 14, 30 + 20), p)
            psh = psh.filter(ImageFilter.GaussianBlur(16))
            x = int(W + 50 - (W + 50 - W * 0.78 + p.width / 2) * a)
            y = int(H * 0.6 - p.height / 2 + 40)
            frame.alpha_composite(psh, (x - 30, y - 30))
            frame.alpha_composite(p, (x, y))
            d = ImageDraw.Draw(frame)
            for (sx, sy, r, ph) in sparks:
                tw = max(0, math.sin(t * 5 + ph))
                if tw > 0.2:
                    sparkle(d, sx, sy, r * tw, tw)
        # zoom, vignette, grain
        fr = frame.convert("RGB")
        if z > 1.0:
            cw, chh = int(W / z), int(H / z)
            fr = fr.crop(((W - cw) // 2, (H - chh) // 2, (W - cw) // 2 + cw, (H - chh) // 2 + chh)).resize((W, H), Image.BILINEAR)
        arr = np.asarray(fr).astype(np.int16)
        arr += rng.integers(-7, 8, size=(H, W, 1), dtype=np.int16)
        enc.stdin.write(np.clip(arr, 0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    enc.wait()
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
