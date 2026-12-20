import sys
from PIL import Image
fs = sys.argv[2:]; out = sys.argv[1]
ims = [Image.open(f).convert("RGB") for f in fs]
w = 640; ims = [i.resize((w, int(i.height * w / i.width))) for i in ims]
h = max(i.height for i in ims); cols = 2 if len(ims) > 1 else 1; rows = (len(ims) + cols - 1) // cols
c = Image.new("RGB", (w * cols, h * rows))
for k, i in enumerate(ims):
    c.paste(i, ((k % cols) * w, (k // cols) * h))
c.save(out)
