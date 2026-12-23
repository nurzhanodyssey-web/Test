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
    wr(out, sky(int(2560 * k), int(2160 * k), seed=3 if town == "edin" else 12, cover=0.50 if town == "edin" else 0.53, hz=0.75))
else:
    raw = out[:-4] + "_raw.png"
    subprocess.run([sys.executable, os.path.join(HERE, "town.py"), town, l, raw, str(k)], check=True, stdout=subprocess.DEVNULL)
    layer(raw, out, seed=len(l), r=5 if k > 0.9 else 4, haze={"sky": 0.24, "far": 0.08, "near": 0.0}[l])
    os.remove(raw)
print(out, "done")
