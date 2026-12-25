"""cardboard cut-outs for the 3D ladder, drawn with the flat engine -> assets/tex5/st_<key>.png + st.json (outline)"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2  # noqa: E402
import numpy as np  # noqa: E402

from doll import DEMARA, LUSTIG, MACG  # noqa: E402
from flat import F, R, W, H  # noqa: E402
from props import put  # noqa: E402
from s_dona import POPE  # noqa: E402
from s_hook import TURK  # noqa: E402
from s_ponzi import PONZI  # noqa: E402

O = R + "/assets/tex5/"


def lustig(c):
    put(c, "eiffel", 1130, 1000, 470, ay=1.0)
    LUSTIG.draw(c, 800, 1000, 760, face="grin", b=(100, 120), a=(20, 40), look=(1, 0))


def demara(c):
    put(c, "warship", 1000, 1000, 900, ay=1.0)
    h = DEMARA.draw(c, 900, 1000, 800, face="smile", b=(110, 160), a=(20, 40))
    put(c, "scalpel", h["b"][0] + 10, h["b"][1] - 60, 60, rot=20) if False else put(c, "scalpel", h["b"][0], h["b"][1], 230, rot=-60)


def macg(c):
    put(c, "flag_p", 1190, 640, 480)
    MACG.w(hat="crown").draw(c, 880, 1000, 820, face="grin", b=(110, 150), a=(20, 60))


def turk(c):
    TURK.draw(c, 960, 640, 520, face="flat", eyes="open", a=(20, 60), b=(20, 60))
    put(c, "cabinet", 960, 1000, 760, ay=1.0)


def ponzi(c):
    PONZI.draw(c, 960, 1000, 860, face="grin", a=(60, 120), b=(60, 120))
    put(c, "cash", 960, 860, 420)


def moon(c):
    put(c, "moon", 960, 560, 860)
    put(c, "batman_m", 960, 620, 760, arg=1)


def spag(c):
    put(c, "spagtree", 960, 1000, 800, ay=1.0)


def pilt(c):
    put(c, "skull", 960, 470, 640)
    put(c, "jaw", 960, 800, 560)


def minc(c):
    put(c, "letter", 1100, 400, 420, rot=9, arg="Top Secret")
    put(c, "briefcase", 960, 650, 820)


def dona(c):
    h = POPE.draw(c, 880, 1040, 800, face="smile", eyes="lazy", b=(80, 110))
    put(c, "scroll", h["b"][0] + 70, h["b"][1] - 20, 340, rot=8)


ALL = dict(lustig=lustig, demara=demara, macg=macg, turk=turk, ponzi=ponzi, moon=moon, spag=spag, pilt=pilt, minc=minc, dona=dona)


def make(k, fn):
    sh = dict(id="x", n=48, words=[])
    im = []
    for col in ((1, 1, 1), (0, 0, 0)):                                   # on white and on black: the difference is the alpha
        c = F(sh, 1.9)
        c.im[:] = np.float32(col)
        fn(c)
        im.append(c.im.copy())
    a = 1 - (im[0] - im[1]).mean(2)
    a2 = np.clip((a - 0.62) / 0.36, 0, 1)
    rgb = im[1] / np.maximum(a, 1e-3)[..., None]
    m = cv2.dilate((a2 > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (27, 27)))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    q = max(cs, key=cv2.contourArea)
    m[:] = 0
    cv2.drawContours(m, [q], -1, 1, -1)
    s = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3.0)
    m = (s > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    q = cv2.approxPolyDP(max(cs, key=cv2.contourArea), 1.2, True)[:, 0]
    x0, y0, x1, y1 = q[:, 0].min(), q[:, 1].min(), q[:, 0].max(), q[:, 1].max()
    out = rgb * a2[..., None] + np.float32([0.97, 0.97, 0.95]) * (1 - a2[..., None])
    out = np.clip(out, 0, 1)[y0:y1 + 1, x0:x1 + 1]
    cv2.imwrite(f"{O}st_{k}.png", (out[..., ::-1] * 255).astype(np.uint8))
    h = float(y1 - y0)
    return dict(w=(x1 - x0) / h, pts=[[round((x - (x0 + x1) / 2) / h, 4), round((y1 - y) / h, 4)] for x, y in q.tolist()])


if __name__ == "__main__":
    D = {k: make(k, f) for k, f in ALL.items()}
    json.dump(D, open(O + "st.json", "w"))
    T = [cv2.resize(cv2.imread(f"{O}st_{k}.png"), None, fx=0.4, fy=0.4) for k in D]
    hh = max(t.shape[0] for t in T)
    cv2.imwrite(sys.argv[1], np.hstack([np.pad(t, ((hh - t.shape[0], 0), (0, 12), (0, 0))) for t in T])) if len(sys.argv) > 1 else None
    print({k: (round(v["w"], 2), len(v["pts"])) for k, v in D.items()})
