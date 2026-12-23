"""renders + paints the layers of a town: python3 v4/backdrops.py <edin|port> <sky0|sky|far|near> [scale] -> assets/backdrops/<town>_<layer>.png"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from paint import layer, sky, wr  # noqa: E402

D = os.path.join(os.path.dirname(HERE), "assets", "backdrops")
town, l = sys.argv[1:3]
k = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
os.makedirs(D, exist_ok=True)
out = os.path.join(D, f"{town}_{l}.png")
if l == "sky0":
    q = dict(edin=dict(seed=3, cover=0.50), port=dict(seed=12, cover=0.53), isle=dict(seed=21, cover=0.56, top=(0.20, 0.56, 0.86), low=(0.86, 0.94, 0.90)), moor=dict(seed=5, cover=0.47), court=dict(seed=7, cover=0.6),
             snow=dict(seed=9, cover=0.45, top=(0.50, 0.62, 0.78), low=(0.90, 0.92, 0.95)))[town]
    wr(out, sky(int(2560 * k), int(2160 * k), hz=0.75, **q))
else:
    raw = out[:-4] + "_raw.png"
    subprocess.run([sys.executable, os.path.join(HERE, "town.py"), town, l, raw, str(k)], check=True, stdout=subprocess.DEVNULL)
    layer(raw, out, seed=len(l), r=5 if k > 0.9 else 4, haze={"sky": 0.24, "far": 0.08, "near": 0.0}[l])
    os.remove(raw)
print(out, "done")
