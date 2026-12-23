"""helpers for the painted puppet scenes of video 4: registry, walking, held things, bubbles, particles, titles"""
import glob
import json

from PIL import Image, ImageDraw, ImageFont

from figs import *  # noqa: F401,F403
from figs import _C  # noqa: F401
from p_maggie import hop, runner, town  # noqa: F401

R = os.path.dirname(HERE)
SHOTS = {}
TL = {s["id"]: s for s in json.load(open(os.path.join(R, "project4", "timeline.json")))}
DUR = {k: s["n"] for k, s in TL.items()}


def wt(i):
    """seconds from the start of the shot at which the k-th word beginning with txt is spoken"""
    s = TL[i]

    def f(txt, k=0):
        q = [w for w in s["words"] if w[0].lower().strip("\"'“”.,").startswith(txt.lower())]
        return q[k][1] - s["words"][0][1] + s["start"] - s["t0"]
    return f


SERIF = "/usr/share/fonts/opentype/urw-base35/C059-Bold.otf"
F = lambda n: n / 24.0  # noqa: E731


def p(i):
    def d(fn):
        SHOTS[i] = fn
        return fn
    return d


def pal(name, blur=0, **kw):
    return town(name, blur, **kw)


def vig(k=0.28, mul=(1, 1, 1), sat=1.0, dark=None):
    """vignette, colour, fade: dark(t) 0..1"""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (1 - k * (((x / W - 0.5) * 1.5) ** 2 + ((y / H - 0.5) * 1.3) ** 2))[..., None] * np.array(mul, np.float32)

    def g(im, t):
        if sat != 1.0:
            m = im.mean(2, keepdims=True)
            im = m + (im - m) * sat
        im = im * v
        if dark is not None:
            im = im * (1 - dark(t))
        return im
    return g


def scene(i, items, cam, grade=None, over_=(), night_=None):
    """night_ = (function k(t), warm light centre x, y)"""
    n = DUR.get(i, 100)
    y_, z_ = cam.y, cam.zoom
    cam.y = lambda t: min(y_(t), H - H / 2 / z_(t) - 1)                    # never below the lower edge of the painting
    g0 = grade or vig()

    def g(im, t):
        if night_:
            k = const(night_[0])(t)
            if k > 0:
                y, x = np.mgrid[0:H, 0:W].astype(np.float32)
                q = np.exp(-(((x - night_[1]) / 640) ** 2 + ((y - night_[2]) / 380) ** 2))[..., None] * (0.94 + 0.06 * math.sin(t * 9) * math.sin(t * 5.3))
                im = np.clip(night(im, k) * (1 + 0.25 * k) + im * q * k * np.array([0.34, 0.235, 0.12], np.float32), 0, 1)
        return g0(im, t)
    s = Scene(items, cam, n / 24, grade=g)
    if over_:
        def post(im, t):
            o = np.dstack([im, np.ones(im.shape[:2], np.float32)]).astype(np.float32)
            for q in over_:
                q.draw(o, t, cam)
            return o[..., :3]
        s.post = post
    return s


# ---------------------------------------------------------------- fast little sprites
def blit(out, img, M, alpha=1.0, light=None):
    h, w = img.lv[0].shape[:2]
    c = np.array([[0, 0, 1], [w, 0, 1], [w, h, 1], [0, h, 1]], float) @ M.T
    x0, y0 = np.floor(c.min(0)).astype(int) - 2
    x1, y1 = np.ceil(c.max(0)).astype(int) + 2
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(out.shape[1], x1), min(out.shape[0], y1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    s = img.draw(compose(T(-x0, -y0), M), (int(x1 - x0), int(y1 - y0)))
    if light is not None:
        s[..., :3] *= np.array(light, np.float32)
    if alpha < 1:
        s = s * alpha
    d = out[y0:y1, x0:x1]
    out[y0:y1, x0:x1] = s + d * (1 - s[..., 3:])


def ppm(name):
    j = json.load(open(os.path.join(PUP, "props", name + ".json")))
    return j["px_per_m"], tuple(j["pivot"])


class Swarm:
    """many copies of one prop: fn(k, t) -> None or (x, y, rot, scale[, alpha]) on the stage"""
    def __init__(self, name, n, fn, z=1.0, flip=None, light=None):
        k, pv = ppm(name) if isinstance(name, str) else (1.0, None)
        self.img = pic("props", name) if isinstance(name, str) else name
        h, w = self.img.lv[0].shape[:2]
        self.pv = pv or (w / 2, h / 2)
        self.s = 560 / 1.8 / k if isinstance(name, str) else 1.0
        self.n, self.fn, self.z, self.flip, self.light = n, fn, z, flip, light
        self.vis = lambda t: True

    def draw(self, out, t, cam):
        if not self.vis(t):
            return
        c = cam(self.z, t)
        for k in range(self.n):
            q = self.fn(k, t)
            if q is None:
                continue
            f = -1 if self.flip and self.flip(k) else 1
            blit(out, self.img, compose(c, T(q[0], q[1]), Rz(q[2]), Sc(q[3] * self.s * f, q[3] * self.s), T(-self.pv[0], -self.pv[1])), q[4] if len(q) > 4 else 1.0, self.light)


def center(name):
    """turn a prop about its middle (coins, notes)"""
    im = pic("props", name)
    h, w = im.lv[0].shape[:2]
    return (w / 2, h / 2)


def fountain(name, n, x, y, t0, t1, up=900, side=420, g=1900, s=1.0, floor=985, seed=0, life=2.2, z=1.0, spin=400):
    """things thrown up from (x, y) between t0 and t1, they stay on the ground"""
    r = np.random.default_rng(seed)
    a = np.stack([np.linspace(t0, t1, n) + r.uniform(0, 0.05, n), r.uniform(-side, side, n), r.uniform(0.55, 1.0, n) * up, r.uniform(-spin, spin, n), r.uniform(-14, 26, n), r.uniform(0.85, 1.15, n)], 1)

    def fn(k, t):
        q = a[k]
        u = t - q[0]
        if u < 0:
            return None
        fl = floor + q[4]
        yy = y - q[2] * u + g * u * u / 2
        # time when it reaches the ground
        ue = (q[2] + math.sqrt(max(0, q[2] ** 2 + 2 * g * (fl - y)))) / g
        if u > ue:
            u = ue
            yy = fl
        return (x + q[1] * u, yy, q[3] * u, s * q[5])
    sw = Swarm(name, n, fn, z)
    sw.pv = center(name)
    return sw


# ---------------------------------------------------------------- people
def walk(name, X, y, height=560, flip=None, step=150, amp=24, **kw):
    """X(t) = place; the legs go with the way that has been covered. flip None = looks where it goes (fixed at the start)"""
    X = const(X)
    v = lambda t: (X(t + 0.04) - X(t - 0.04)) / 0.08  # noqa: E731
    k = lambda t: min(1.0, abs(v(t)) / 130)  # noqa: E731
    ph = lambda t: math.pi * X(t) / step * (height / 560)  # noqa: E731
    f = bool(flip)
    kw.setdefault("armL", lambda t: -4 + 17 * k(t) * math.sin(ph(t) + math.pi))
    kw.setdefault("armR", lambda t: 4 + 17 * k(t) * math.sin(ph(t)))
    kw.setdefault("foreL", lambda t: -9 * k(t))
    kw.setdefault("foreR", lambda t: -9 * k(t))
    kw.setdefault("nod", idle(1.3, 1, (hash(name) % 7) / 7))
    lf = const(kw.pop("lift", 0))
    return figure(name, X, y, height, flip=f, legL=lambda t: amp * k(t) * math.sin(ph(t)), legR=lambda t: -amp * k(t) * math.sin(ph(t)), lift=lambda t: lf(t) + 9 * k(t) * abs(math.sin(ph(t))), **kw)


def held(name, pr, side="L", rot=0, k=1.0, off=(0, 0), vis=True, mirror=False, grip=0):
    """thing in the hand of a puppet; mirror = text stays readable on a flipped puppet; grip = hold it that many px (of the prop) further up"""
    g = rig(name)
    px, pv = ppm(pr)
    h = g["hand" + side]
    e = g["fore" + side]
    d = np.array([h[0] - e[0], h[1] - e[1]])
    d = d / np.linalg.norm(d)
    q = (h[0] - d[0] * 8 + off[0], h[1] - d[1] * 8 + off[1])
    im = pic("props", pr)
    pv = (pv[0], pv[1] - grip)
    if mirror:
        q0 = im.lv[0]
        im = Img(np.ascontiguousarray(q0[:, ::-1]))
        pv = (q0.shape[1] - 1 - pv[0], pv[1])
    return Part(im, pv, q, rot=rot, scale=k * g["px_per_m"] / px, vis=vis)


def laugh(t0, t1=99, amp=4.5, sp=5.2):
    k = lambda t: ease((t - t0) / 0.25) * (1 - ease((t - t1) / 0.3))  # noqa: E731
    return dict(torso=lambda t: k(t) * (-3 + amp * math.sin(2 * math.pi * sp * t)), nod=lambda t: idle(1.2)(t) + k(t) * (-7 + 5 * math.sin(2 * math.pi * sp * t + 0.8)))


def dim(*fs, k=0.24):
    """dark people at the front, out of focus"""
    for f in fs:
        f.light = const((k, k * 0.95, k * 1.05))
        f.shadow = const(0)
    return list(fs)


# ---------------------------------------------------------------- drawn things
def pil(w, h, fn, ss=2):
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), ss, im)
    a = np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255
    a = a.copy()
    a[..., :3] *= a[..., 3:]
    return Img(a)


class Card:
    """a picture that pops up: x, y = middle on the frame (screen = True) or on the stage"""
    def __init__(self, img, x, y, t0, t1=99, rot=0, scale=1.0, kind="back", d=0.35, screen=True, z=1.0, alpha=1.0, wob=0):
        self.img, self.t0, self.t1, self.kind, self.d, self.screen, self.z, self.wob = img, t0, t1, kind, d, screen, z, wob
        self.x, self.y, self.rot, self.scale, self.alpha = map(const, (x, y, rot, scale, alpha))
        self.pv = None

    def draw(self, out, t, cam):
        if not self.t0 <= t <= self.t1:
            return
        u = ease((t - self.t0) / self.d, self.kind) if self.kind != "stamp" else 1 + 1.4 * (1 - ease((t - self.t0) / 0.16, "i"))
        v = 1 - ease((t - self.t1 + 0.22) / 0.22)
        s = self.scale(t) * (u if self.kind != "fade" else 1) * (0.6 + 0.4 * v)
        al = self.alpha(t) * v * (ease((t - self.t0) / 0.12) if self.kind in ("stamp", "fade") else min(1, max(0, (t - self.t0) / 0.06)))
        if s <= 0.01:
            return
        h, w = self.img.lv[0].shape[:2]
        pv = self.pv or (w / 2, h / 2)
        M = compose(T(self.x(t), self.y(t)), Rz(self.rot(t) + self.wob * math.sin(t * 2.2)), Sc(s), T(-pv[0], -pv[1]))
        if not self.screen:
            M = compose(cam(self.z, t), M)
        blit(out, self.img, M, al)


def bubble(w, h, inside, tail=(0.25, 1.0), col=(250, 247, 238)):
    """speech bubble; inside(d, ss, im) draws the content"""
    pad = 90

    def fn(d, q, im):
        x0, y0, x1, y1 = pad * q, 20 * q, (pad + w) * q, (20 + h) * q
        tx, ty = (pad + w * tail[0]) * q, (20 + h + 62) * q
        bx = (pad + w * (0.5 + (tail[0] - 0.5) * 0.62)) * q
        for g, c in ((9, (34, 26, 22)), (0, col)):
            gq = g * q
            d.ellipse((x0 - gq, y0 - gq, x1 + gq, y1 + gq), fill=c + (255,))
            d.polygon([(bx - 34 * q - gq, y1 - h * 0.18 * q), (bx + 34 * q + gq, y1 - h * 0.18 * q), (tx + (gq * 0.2), ty + gq * 1.6)], fill=c + (255,))
        inside(d, q, im, (x0 + x1) / 2, (y0 + y1) / 2)
    im = pil(w + 2 * pad, h + 110, fn)
    im.tip = (pad + w * tail[0], 20 + h + 62)
    return im


def paste(im, name, cx, cy, hpx, rot=0):
    """a prop painted into a PIL picture"""
    s = Image.open(os.path.join(PUP, "props", name + ".png")).convert("RGBA")
    k = hpx / s.height
    s = s.resize((max(1, int(s.width * k)), max(1, int(hpx))), Image.LANCZOS)
    if rot:
        s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def words(txt, size, col=(255, 255, 255), stroke=0, sc=(20, 16, 14), font=FONT, pad=30, rot=0):
    f = ImageFont.truetype(font, size * 2)
    b = f.getbbox(txt, stroke_width=stroke * 2)
    w, h = (b[2] - b[0]) // 2 + 2 * pad, (b[3] - b[1]) // 2 + 2 * pad

    def fn(d, q, im):
        d.text((w * q / 2, h * q / 2), txt, font=f, fill=col + (255,), stroke_width=stroke * q, stroke_fill=sc + (255,), anchor="mm")
    return pil(w, h, fn)


def stamp(txt, size=120, col=(190, 28, 30)):
    f = ImageFont.truetype(FONT, size * 2)
    b = f.getbbox(txt)
    w, h = (b[2] - b[0]) // 2 + 110, (b[3] - b[1]) // 2 + 100

    def fn(d, q, im):
        d.rounded_rectangle((12 * q, 12 * q, (w - 12) * q, (h - 12) * q), 18 * q, outline=col + (255,), width=12 * q)
        d.text((w * q / 2, h * q / 2), txt, font=f, fill=col + (255,), anchor="mm")
    im = pil(w, h, fn)
    r = np.random.default_rng(1)
    n = cv2.resize(r.random((h // 6 + 1, w // 6 + 1)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    n2 = cv2.resize(r.random((h // 2 + 1, w // 2 + 1)).astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR)
    k = np.clip((n * 0.6 + n2 * 0.4 - 0.20) / 0.18, 0.0, 1)[..., None]
    return Img(im.lv[0] * k)


def label(txt, small="", size=54):
    """name or place at the lower edge, as in the 3D scenes"""
    f, g = ImageFont.truetype(FONT, size * 2), ImageFont.truetype(REGU, int(size * 0.62) * 2)
    wb = f.getlength(txt) / 2
    ws = g.getlength(small) / 2 if small else 0
    w, h = int(max(wb, ws)) + 80, size + (int(size * 0.80) if small else 0) + 56

    def fn(d, q, im):
        d.rounded_rectangle((8 * q, 8 * q, (w - 8) * q, (h - 8) * q), 14 * q, fill=(18, 16, 15, 226))
        d.text((w * q / 2, (26 + size * 0.42) * q), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")
        if small:
            d.text((w * q / 2, (30 + size * 1.24) * q), small, font=g, fill=(236, 206, 120, 255), anchor="mm")
    return pil(w, h, fn)


class Num(Title):
    """a title whose text changes"""
    def __init__(self, fn, small, t0, t1, **k):
        self.fn, self.small, self.k, self.memo = fn, small, k, {}
        super().__init__(fn(t0), small, t0, t1, **k)

    def draw(self, out, t, cam):
        if self.t0 <= t <= self.t1:
            s = self.fn(t)
            if s not in self.memo:
                self.memo[s] = Title(s, self.small, self.t0, self.t1, **self.k).a
            self.a = self.memo[s]
            super().draw(out, t, cam)


def main(argv):
    out = os.path.join(R, "renders4", "p")
    os.makedirs(out, exist_ok=True)
    i = argv[1]
    if "--still" in argv:
        s = SHOTS[i]()
        for f in argv[argv.index("--still") + 1:]:
            pth = os.path.join(R, "renders4", "test", f"{i}_{int(f):04d}.jpg")
            s.still(F(int(f) - 1), pth)
            print("still", i, f, flush=True)
        return
    for i in (list(SHOTS) if i == "all" else i.split(",")):
        s = SHOTS[i]()
        tmp = os.path.join(out, i + ".part.mp4")
        s.render(tmp, procs=int(os.environ.get("PROCS", 2)))
        os.replace(tmp, os.path.join(out, i + ".mp4"))
        print("done", i, flush=True)
