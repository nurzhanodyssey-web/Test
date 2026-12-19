"""YouTube thumbnail: three vertical panels, big amounts on top (white Anton, black outline)."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, GAP = 1280, 720, 8
pw = (W - 2 * GAP) // 3

def crop(path, cx, cy=0.5, zoom=1.0):
    im = Image.open(path).convert("RGB")
    h = int(im.height / zoom); w = int(h * pw / H)
    x = int(cx * im.width - w / 2); x = max(0, min(im.width - w, x))
    y = int(cy * im.height - h / 2); y = max(0, min(im.height - h, y))
    return im.crop((x, y, x + w, y + h)).resize((pw, H), Image.LANCZOS)

panels = [
    (crop(f"{R}/assets/cover/panel1_keyboard.png", 0.62, 0.55, 1.15), "$340M"),
    (crop(f"{R}/assets/cover/panel2_rig.png", 0.49, 0.55, 1.15), "$65B"),
    (crop(f"{R}/assets/cover/panel3_earth.png", 0.5, 0.42, 1.0), "$100T"),
]
cv = Image.new("RGB", (W, H), "white")
font = ImageFont.truetype(f"{R}/assets/fonts/Anton.ttf", 132)
for k, (im, txt) in enumerate(panels):
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.25)).enhance(1.1)
    # darken top so the number pops
    shade = Image.linear_gradient("L").resize((pw, H)).point(lambda v: 255 - min(255, int(v * 2.2)))
    im = Image.composite(Image.new("RGB", (pw, H), "black"), im, shade.point(lambda v: int(v * 0.55)))
    x0 = k * (pw + GAP)
    cv.paste(im, (x0, 0))
    d = ImageDraw.Draw(cv)
    tw = d.textlength(txt, font=font)
    d.text((x0 + (pw - tw) / 2, 18), txt, font=font, fill="white", stroke_width=9, stroke_fill="black")
out = f"{R}/assets/cover/thumbnail.png"
cv.save(out)
print(out)
