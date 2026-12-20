"""YouTube thumbnail for video 2 -> renders2/thumbnail.png (1280x720)."""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1]
im = Image.open(src).convert("RGB")
# crop around the glowing bag (left 2/3 of the frame), fill 1280x720
im = im.crop((420, 270, 1860, 1080)).resize((1280, 720), Image.LANCZOS)
im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.3)).enhance(1.15)
# darken the right side for text
g = Image.linear_gradient("L").rotate(90, expand=True).resize((1280, 720))
dark = Image.new("RGB", im.size, (0, 0, 0))
im = Image.composite(dark, im, g.point(lambda v: int(max(0, v - 90) * 0.9)))
d = ImageDraw.Draw(im)
A = lambda s: ImageFont.truetype(f"{R}/assets/fonts/Anton.ttf", s)
def txt(x, y, s, size, fill, stroke=8):
    d.text((x, y), s, font=A(size), fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0), anchor="mm")
txt(960, 210, "$1 BILLION", 150, (255, 255, 255), 9)
txt(960, 375, "IN THE TRASH", 104, (255, 200, 40), 8)
# glow ring around the bag
glow = Image.new("L", im.size, 0)
ImageDraw.Draw(glow).ellipse((255, 280, 575, 580), outline=255, width=14)
glow = glow.filter(ImageFilter.GaussianBlur(6))
im = Image.composite(Image.new("RGB", im.size, (255, 60, 50)), im, glow)
out = f"{R}/renders2/thumbnail.png"
im.save(out); print(out)
