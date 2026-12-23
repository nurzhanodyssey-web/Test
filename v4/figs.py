"""assembles the painted parts of v4/cast.py into puppets with hinges"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from puppet import *  # noqa: E402,F403

PUP = os.path.join(os.path.dirname(HERE), "assets", "puppets")
_C = {}


def pic(name, part):
    k = (name, part)
    if k not in _C:
        _C[k] = Img(load(os.path.join(PUP, name, part + ".png")))
    return _C[k]


def rig(name):
    return json.load(open(os.path.join(PUP, name, "rig.json")))


def bit(name, g, part, at, **kw):
    x0, y0, z = g["parts"][part]
    return Part(pic(name, part), at, at, pre=compose(T(x0, y0), Sc(1 / z)), **kw)


def figure(name, x, y, height=560, flip=False, head=1.75, z=1.0, armL=0, foreL=0, armR=0, foreR=0, legL=0, legR=0, nod=0, torso=0, hx=0, hy=0, hold=None, hand="foreL", headpic=None, **kw):
    """height = stage px of a 1.8 m person; angles in degrees (functions of time or numbers), + = clockwise on the picture"""
    g = rig(name)
    s = height / (1.8 * g["px_per_m"])
    P = lambda k: tuple(g[k][:2])
    legs = os.path.exists(os.path.join(PUP, name, "legL.png"))
    arm = {}
    for sd, a, f in (("L", armL, foreL), ("R", armR, foreR)):
        ch = list(hold or []) if hand == "fore" + sd else []
        arm[sd] = bit(name, g, "arm" + sd, P("arm" + sd), rot=a, children=[bit(name, g, "fore" + sd, P("fore" + sd), rot=f, back=ch)])
    hd = headpic or bit(name, g, "head", P("head"), rot=nod, scale=head, dx=hx, dy=hy)
    near, far = ("L", "R") if g["armL"][2] < g["armR"][2] else ("R", "L")
    body = bit(name, g, "torso", P("head"), children=[arm[near], hd])
    hip = [(g["legL"][0] + g["legR"][0]) / 2, (g["legL"][1] + g["legR"][1]) / 2]
    body.pivot = body.joint = tuple(hip)
    body.rot = const(torso)
    body.back = [arm[far]]
    if legs:
        body.back += [bit(name, g, "leg" + q, P("leg" + q), rot=r) for q, r in ((far, legL if far == "L" else legR), (near, legL if near == "L" else legR))]
    ground = (hip[0], g["ground"])
    root = Part(np.zeros((2, 2, 4), np.float32), (0, 0), (0, 0), children=[Part(np.zeros((2, 2, 4), np.float32), ground, (0, 0), children=[body])])
    root.g = g
    kw.setdefault("width", 165 * (1.0 if legs else 1.45))
    return Puppet(root, x, y, scale=s, z=z, flip=flip, **kw)


def bust(name, x, y, height=560, head=1.75, flip=False, z=1.0, rot=0, armL=0, foreL=0, armR=0, foreR=0, nod=0, vis=True, **kw):
    """upper half only, turning about the hips (someone who sits up in a box)"""
    g = rig(name)
    P = lambda k: tuple(g[k][:2])
    hip = ((g["legL"][0] + g["legR"][0]) / 2, (g["legL"][1] + g["legR"][1]) / 2 - 40)
    k = (name, "bust")
    if k not in _C:
        im = load(os.path.join(PUP, name, "torso.png"))
        yy = np.arange(im.shape[0])[:, None, None] + g["parts"]["torso"][1]
        im = im * np.clip((hip[1] + 46 - yy) / 20, 0, 1).astype(np.float32)
        _C[k] = Img(im)
    arm = {}
    for sd, a, f in (("L", armL, foreL), ("R", armR, foreR)):
        arm[sd] = bit(name, g, "arm" + sd, P("arm" + sd), rot=a, children=[bit(name, g, "fore" + sd, P("fore" + sd), rot=f)])
    near, far = ("L", "R") if g["armL"][2] < g["armR"][2] else ("R", "L")
    x0, y0, q = g["parts"]["torso"]
    body = Part(_C[k], hip, (0, 0), rot=rot, pre=compose(T(x0, y0), Sc(1 / q)), vis=vis, back=[arm[far]], children=[arm[near], bit(name, g, "head", P("head"), rot=nod, scale=head)])
    root = Part(np.zeros((2, 2, 4), np.float32), (0, 0), (0, 0), children=[body])
    return Puppet(root, x, y, scale=height / (1.8 * g["px_per_m"]), z=z, flip=flip, shadow=0, **kw)


def prop(name, x, y, px_h=None, rot=0, scale=1.0, lift=0, **kw):
    """a painted thing of v4/props.py: 1 m = 311 px at height 560 like the figures; pivot = where it stands"""
    j = json.load(open(os.path.join(PUP, "props", name + ".json")))
    s = 560 / 1.8 / j["px_per_m"]
    sc = scale
    return Puppet(Part(pic("props", name), tuple(j["pivot"]), (0, 0)), x, y, scale=(lambda t: s * const(sc)(t)), rot=rot, lift=lift, **kw)


def idle(amp=1.5, sp=1.0, ph=0.0):
    return lambda t: amp * math.sin(2 * math.pi * (t * 0.42 * sp + ph)) + amp * 0.35 * math.sin(2 * math.pi * (t * 0.93 * sp + ph * 1.7))


def add(*fs):
    fs = [const(f) for f in fs]
    return lambda t: sum(f(t) for f in fs)


FONT = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf"
REGU = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Regular.otf"


class Title:
    """year + place, drawn on the sky like in the references: big bold year, small lowercase place"""
    def __init__(self, big, small, t0, t1, x=W / 2, y=300, col=((0.88, 0.16, 0.20), (1, 1, 1)), size=150):
        from PIL import Image, ImageDraw, ImageFont
        self.t0, self.t1 = t0, t1
        im = Image.new("L", (1400, 420), 0)
        d = ImageDraw.Draw(im)
        if big:
            d.text((700, 150), big, font=ImageFont.truetype(FONT, size), fill=255, anchor="mm")
        d.text((700, 150 + int(size * 0.76) if big else 200), small, font=ImageFont.truetype(REGU, int(size * 0.56)), fill=255, anchor="mm")
        a = np.asarray(im, np.float32) / 255
        self.a, self.x, self.y, self.col = a, x, y, col

    def draw(self, out, t, cam):
        if not self.t0 <= t <= self.t1:
            return
        u = ease((t - self.t0) / 0.5, "o")
        v = 1 - ease((t - self.t1 + 0.4) / 0.4)
        c = np.array(self.col[0]) + (np.array(self.col[1]) - np.array(self.col[0])) * ease((t - self.t0 - 0.35) / 0.6)
        k = 0.92 + 0.08 * u
        M = compose(T(self.x, self.y + 14 * (1 - u)), Sc(k), T(-700, -200))
        a = cv2.warpAffine(self.a, M, (W, H), flags=cv2.INTER_LINEAR) * u * v
        sh = cv2.GaussianBlur(a, (0, 0), 9) * 0.45
        out[..., :3] *= (1 - np.clip(sh, 0, 1))[..., None]
        out[..., :3] = out[..., :3] * (1 - a[..., None]) + c.astype(np.float32) * a[..., None]
