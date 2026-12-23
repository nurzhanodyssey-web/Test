"""Contact sheet of finished 3D clips with their overlays.
python3 v3/ovs.py out.jpg id:f1,f2 id2:f1 …   (frame numbers count from 1)"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ov3  # noqa: E402

R = "/home/user/Test/"
TL = {s["id"]: s for s in json.load(open(R + f"{PROJ}/timeline.json"))}


def main():
    out, items = sys.argv[1], sys.argv[2:]
    C = []
    for it in items:
        sid, fr = it.split(":")
        mp4 = f"{R}{REN}/b/{sid}.mp4"
        if not os.path.exists(mp4):
            print("no clip", sid)
            continue
        jf = mp4[:-3] + "json"
        trk = json.load(open(jf)) if os.path.exists(jf) else {}
        cap = cv2.VideoCapture(mp4)
        for f in map(int, fr.split(",")):
            cap.set(cv2.CAP_PROP_POS_FRAMES, f - 1)
            ok, im = cap.read()
            if not ok:
                print("no frame", sid, f)
                continue
            im = im[:, :, ::-1].copy()
            im = ov3.draw(sid, im, f, TL[sid], trk)
            im = cv2.resize(np.asarray(im), (840, 472), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f"{sid} {f}", (8, 18), 0, 0.5, (255, 0, 255), 1, cv2.LINE_AA)
            C.append(im)
    n = 3
    while len(C) % n:
        C.append(np.zeros((472, 840, 3), np.uint8))
    S = np.vstack([np.hstack(C[i:i + n]) for i in range(0, len(C), n)])
    cv2.imwrite(out, S[:, :, ::-1], [1, 88])


main()
