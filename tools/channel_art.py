"""YouTube channel art from the Max renders (blender/channel_art.py):
  youtube/avatar.png (800x800), youtube/banner.png (2560x1440), youtube/watermark.png (150x150)"""
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = f"{R}/renders/channel"
OUT = f"{R}/youtube"
F = "/usr/share/fonts/opentype/inter/"
NAME = "COSTLY MISTAKES"
RED, DARK, YEL = (232, 50, 43), (16, 18, 28), (255, 205, 0)


def font(w, s):
    return ImageFont.truetype(F + {"black": "Inter-Black.otf", "bold": "Inter-Bold.otf", "semi": "Inter-SemiBold.otf"}[w], s)


def trim(im):
    return im.crop(im.getchannel("A").getbbox())


def radial(size, inner, outer):
    w, h = size
    g = Image.radial_gradient("L").resize((w, h))
    return Image.composite(Image.new("RGB", size, outer), Image.new("RGB", size, inner), g)


def shadow(im, r=18, off=(0, 14), a=120):
    s = Image.new("RGBA", (im.width + 4 * r, im.height + 4 * r))
    s.paste((0, 0, 0, a), (2 * r + off[0], 2 * r + off[1]), im)
    return s.filter(ImageFilter.GaussianBlur(r))


def tag(text, size, fill=RED, fg=(255, 255, 255)):
    f = font("black", size)
    b = f.getbbox(text)
    w, h = b[2] - b[0] + size, b[3] - b[1] + int(size * 0.7)
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=size // 5, fill=fill)
    d.text((size // 2 - b[0], int(size * 0.35) - b[1]), text, font=f, fill=fg)
    return im


def avatar():
    S = 800
    bg = radial((S, S), (255, 95, 70), (170, 20, 25)).convert("RGBA")
    lay = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(lay)
    random.seed(4)
    for _ in range(14):  # faint dollar signs
        x, y, s = random.randint(0, S), random.randint(0, S), random.randint(50, 110)
        d.text((x, y), "$", font=font("black", s), fill=(255, 255, 255, 40), anchor="mm")
    bg.alpha_composite(lay)
    m = trim(Image.open(f"{SRC}/max_bust.png"))
    k = 600 / m.width
    m = m.resize((int(m.width * k), int(m.height * k)), Image.LANCZOS)
    x, y = (S - m.width) // 2 + 10, 110
    bg.alpha_composite(shadow(m), (x - 36, y - 36))
    bg.alpha_composite(m, (x, y))
    bg.convert("RGB").save(f"{OUT}/avatar.png")
    return bg


def watermark(av):
    S = 600
    im = Image.new("RGBA", (S, S))
    mask = Image.new("L", (S, S))
    ImageDraw.Draw(mask).ellipse((20, 20, S - 20, S - 20), fill=255)
    im.paste(av.resize((S, S), Image.LANCZOS), (0, 0), mask)
    ImageDraw.Draw(im).ellipse((20, 20, S - 20, S - 20), outline=(255, 255, 255), width=26)
    im.resize((150, 150), Image.LANCZOS).save(f"{OUT}/watermark.png")


def banner():
    W, H = 2560, 1440
    bg = radial((W, H), (38, 42, 64), DARK).convert("RGBA")
    d = ImageDraw.Draw(bg)
    # rising red bars behind the title, like the video's price columns
    cx, base = W // 2, 1000
    bars = [(-700, 90), (-560, 130), (-420, 180), (330, 230), (470, 300), (610, 380), (750, 470)]
    for dx, h in bars:
        x = cx + dx
        d.rounded_rectangle((x, base - h, x + 100, base), radius=10, fill=(150, 25, 30))
    # safe area 1546x423 centred: everything important lives there
    sx0, sy0 = (W - 1546) // 2, (H - 423) // 2
    m = trim(Image.open(f"{SRC}/max_full.png"))
    k = 400 / m.height
    m = m.resize((int(m.width * k), int(m.height * k)), Image.LANCZOS)
    mx, my = sx0 + 40, sy0 + 423 - m.height
    bg.alpha_composite(shadow(m, 14), (mx - 28, my - 28))
    bg.alpha_composite(m, (mx, my))
    tx = sx0 + 290
    f1 = font("black", 118)
    d.text((tx, sy0 + 60), NAME, font=f1, fill=(255, 255, 255))
    tw = d.textlength(NAME, font=f1)
    d.rectangle((tx, sy0 + 205, tx + tw, sy0 + 215), fill=RED)
    d.text((tx, sy0 + 240), "The most expensive decisions in history — animated.", font=font("semi", 44),
           fill=(215, 220, 235))
    t = tag("NEW VIDEO EVERY WEEK", 38, fill=YEL, fg=DARK)
    bg.alpha_composite(t, (tx, sy0 + 320))
    pt = tag("$100T", 56)
    bg.alpha_composite(pt, (cx + 750 + 50 - pt.width // 2, base - 470 - pt.height - 20))
    bg.convert("RGB").save(f"{OUT}/banner.png")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    av = avatar()
    watermark(av)
    banner()
    print("ok")
