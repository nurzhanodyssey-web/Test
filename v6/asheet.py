"""contact sheet of the moving sketch: python3 v6/asheet.py <scene> [step in frames] [a b] -> renders6/sheets/an_<scene>.jpg, with the word being said"""
import glob, json, os, sys
import cv2, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = sys.argv[1]; st = int(sys.argv[2]) if len(sys.argv) > 2 else 15
a, b = (int(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (1, 99999)
S = next(x for x in json.load(open(f"{R}/project6/timeline.json")) if x["id"] == s); C = []
for p in sorted(glob.glob(f"{R}/renders6/anim/{s}/0*.png")):
    f = int(os.path.basename(p)[:4])
    if (f - 1) % st or not a <= f <= b: continue
    im = cv2.imread(p)
    if im is None: continue
    w = [x[0] for x in S["words"] if x[1] - S["f0"] < f + st and x[2] - S["f0"] >= f] if S["words"] and S["words"][0][1] >= S["f0"] else [x[0] for x in S["words"] if x[1] < f + st and x[2] >= f]
    im = cv2.copyMakeBorder(im, 0, 16, 0, 2, cv2.BORDER_CONSTANT, value=(0, 0, 0)); cv2.putText(im, f"{f} {' '.join(w)}"[:52], (3, im.shape[0] - 4), 0, .38, (0, 255, 255), 1, cv2.LINE_AA); C.append(im)
k = 6
while len(C) % k: C.append(np.zeros_like(C[0]))
o = f"{R}/renders6/sheets/an_{s}.jpg"; cv2.imwrite(o, np.vstack([np.hstack(C[i:i + k]) for i in range(0, len(C), k)]), [1, 88]); print(o, len(C))
