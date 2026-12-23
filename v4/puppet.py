"""Paper-puppet theatre: painted layers with depth, cut-out figures whose parts turn on hinges, soft shadows, a slow camera.

A Puppet is a tree of Parts. A part is an RGBA picture with a pivot (its own pixels) and a joint (pixels of the parent) it hangs on.
Everything is drawn in "stage units": 1 unit = 1 px of the 1920x1080 frame when the camera stands at zoom 1."""
import math
import os
import subprocess

import cv2
cv2.setNumThreads(1)  # one thread from the start: a thread pool in the parent would hang the forked renderers
import numpy as np

W, H = 1920, 1080


def load(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if im.shape[2] == 3:
        im = np.dstack([im, np.ones(im.shape[:2], np.float32)])
    im = im[..., [2, 1, 0, 3]].copy()
    im[..., :3] *= im[..., 3:]                                     # premultiplied
    return im


def ease(t, kind="io"):
    t = min(1.0, max(0.0, t))
    if kind == "io":
        return t * t * t * (t * (6 * t - 15) + 10)
    if kind == "o":
        return 1 - (1 - t) ** 3
    if kind == "i":
        return t ** 3
    if kind == "back":
        s = 1.55
        t -= 1
        return t * t * ((s + 1) * t + s) + 1
    if kind == "bounce":                                          # falls and settles
        for a, b, c in ((0.55, 0.0, 1.0), (0.82, 0.55, 0.12), (1.0, 0.82, 0.03)):
            if t <= a:
                if b == 0.0:
                    return (t / a) ** 2
                m = (t - (a + b) / 2) / ((a - b) / 2)
                return 1 - c * (1 - m * m)
        return 1.0
    return t


def seq(keys, kind="io"):
    """[(second, value[, ease kind]), ...] -> function of time"""
    def f(t):
        if t <= keys[0][0]:
            return keys[0][1]
        for a, b in zip(keys, keys[1:]):
            if t <= b[0]:
                k = ease((t - a[0]) / (b[0] - a[0]), b[2] if len(b) > 2 else kind)
                return a[1] + (b[1] - a[1]) * k
        return keys[-1][1]
    return f


def const(v):
    return v if callable(v) else (lambda t: v)


class Img:
    """picture with smaller copies, so that shrinking never flickers"""
    def __init__(self, im):
        self.lv = [im]
        while min(self.lv[-1].shape[:2]) > 40 and len(self.lv) < 6:
            h, w = self.lv[-1].shape[:2]
            self.lv.append(cv2.resize(self.lv[-1], (max(1, w // 2), max(1, h // 2)), interpolation=cv2.INTER_AREA))

    def draw(self, M, size, border=cv2.BORDER_CONSTANT):
        """M: 2x3 picture px -> output px"""
        s = math.sqrt(abs(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]))
        k = 0
        while s < 0.62 and k < len(self.lv) - 1:
            s *= 2
            k += 1
        im = self.lv[k]
        fx, fy = self.lv[0].shape[1] / im.shape[1], self.lv[0].shape[0] / im.shape[0]
        A = M.copy()
        A[:, 0] *= fx
        A[:, 1] *= fy
        A[:, 2] += M[:, :2] @ np.array([(fx - 1) / 2, (fy - 1) / 2])
        return cv2.warpAffine(im, A, size, flags=cv2.INTER_LINEAR if s <= 1.0 else cv2.INTER_CUBIC, borderMode=border)


def compose(*Ms):
    A = np.eye(3)
    for M in Ms:
        A = A @ np.vstack([M, [0, 0, 1]])
    return A[:2]


def T(x, y):
    return np.array([[1, 0, x], [0, 1, y]], float)


def Rz(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0]], float)


def Sc(sx, sy=None):
    return np.array([[sx, 0, 0], [0, sx if sy is None else sy, 0]], float)


class Part:
    def __init__(self, img, pivot, joint=(0, 0), rot=0, scale=1.0, dx=0, dy=0, sx=1.0, sy=1.0, vis=True, children=(), back=(), swap=None, pre=None):
        self.img = Img(img) if isinstance(img, np.ndarray) else img
        self.pivot, self.joint = pivot, joint
        self.rot, self.scale, self.dx, self.dy, self.sx, self.sy, self.vis = map(const, (rot, scale, dx, dy, sx, sy, vis))
        self.pre = pre                                             # picture px -> rig px (parts are stored cropped)
        self.children, self.back = list(children), list(back)      # back = parts drawn behind this one
        self.swap = swap                                           # function(t) -> Img used instead (blinking, open mouth ...)

    def mat(self, t, parent):
        s = self.scale(t)
        return compose(parent, T(self.joint[0] + self.dx(t), self.joint[1] + self.dy(t)), Rz(self.rot(t)), Sc(s * self.sx(t), s * self.sy(t)), T(-self.pivot[0], -self.pivot[1]))

    def draw(self, out, t, parent):
        if not self.vis(t):
            return
        M = self.mat(t, parent)
        for c in self.back:
            c.draw(out, t, M)
        im = self.swap(t) if self.swap else self.img
        if im is not None:
            over(out, im.draw(M if self.pre is None else compose(M, self.pre), (out.shape[1], out.shape[0])))
        for c in self.children:
            c.draw(out, t, M)


def over(dst, src):
    ys = np.nonzero(src[..., 3].max(1) > 0.002)[0]
    if len(ys) == 0:
        return
    xs = np.nonzero(src[..., 3].max(0) > 0.002)[0]
    a, b, c, d = ys[0], ys[-1] + 1, xs[0], xs[-1] + 1
    s = src[a:b, c:d]
    dst[a:b, c:d] = s + dst[a:b, c:d] * (1 - s[..., 3:])


class Puppet:
    """x, y = feet on the stage; h = height of the root picture on the stage"""
    def __init__(self, root, x, y, scale=1.0, z=1.0, flip=False, rot=0, shadow=0.55, width=150, light=None, cast=(0.55, 0.16), alpha=1.0, lift=0):
        self.root, self.z, self.flip, self.width = root, z, flip, width
        self.x, self.y, self.scale, self.rot, self.shadow, self.light, self.alpha, self.lift = map(const, (x, y, scale, rot, shadow, light, alpha, lift))
        self.cast = cast
        self.vis = lambda t: True
        self.clip = None                                           # stage y: nothing of the figure is drawn below it

    def draw(self, out, t, cam):
        if not self.vis(t):
            return
        k = cam(self.z, t)                                         # stage -> frame
        s = self.scale(t)
        base = compose(k, T(self.x(t), self.y(t)))
        body = np.zeros_like(out)
        M = compose(base, T(0, -self.lift(t)), Rz(self.rot(t)), Sc(s * (-1 if self.flip else 1), s))
        self.root.draw(body, t, M)
        a = self.alpha(t)
        sh = self.shadow(t)
        zoom = math.hypot(k[0, 0], k[1, 0])
        if sh > 0:
            h, w = out.shape[:2]
            c = base @ np.array([0, 0, 1])
            e = np.zeros((h // 4, w // 4), np.float32)
            wd = self.width * s * zoom / 4
            up = 1 / (1 + self.lift(t) / 160)
            cv2.ellipse(e, (int(c[0] / 4 * 16), int(c[1] / 4 * 16)), (int(wd * 16), int(wd * 0.20 * 16)), 0, 0, 360, 1.0, -1, cv2.LINE_AA, 4)
            e = cv2.GaussianBlur(e, (0, 0), max(1.0, wd * 0.16))
            tot = e * 0.95 * up
            if self.cast:                                          # the figure's own silhouette lies on the ground
                A = body[..., 3]
                S = np.array([[1, -self.cast[0], self.cast[0] * c[1]], [0, self.cast[1], c[1] * (1 - self.cast[1])]], float)
                S = compose(Sc(0.25), S)
                q = cv2.warpAffine(A, S, (w // 4, h // 4), flags=cv2.INTER_AREA)
                q = cv2.GaussianBlur(q, (0, 0), 2.2)
                tot = np.maximum(tot, q * 0.95 * up)
            tot = cv2.resize(tot, (w, h), interpolation=cv2.INTER_LINEAR)[..., None] * sh * a
            out[..., :3] = out[..., :3] * (1 - tot * np.array([0.92, 0.96, 1.0], np.float32))
        if self.clip is not None:
            yy = (k @ np.array([0, const(self.clip)(t), 1]))[1]
            body *= np.clip(yy - np.arange(out.shape[0], dtype=np.float32), 0, 1)[:, None, None]
        lt = self.light(t)
        if lt is not None:
            body[..., :3] *= np.array(lt, np.float32)
        if a < 1:
            body *= a
        over(out, body)


class Layer:
    """painted backdrop; the picture is placed so that it fills the frame at zoom 1 (w = width on the stage)"""
    def __init__(self, img, z, w=W, x=W / 2, y=H / 2, blur=0, dx=0, dy=0, vis=True, alpha=1.0):
        self.img = img if isinstance(img, Img) else Img(img)
        self.z, self.w = z, w
        self.x, self.y, self.blur, self.dx, self.dy, self.vis, self.alpha = map(const, (x, y, blur, dx, dy, vis, alpha))

    def draw(self, out, t, cam):
        if not self.vis(t):
            return
        h0, w0 = self.img.lv[0].shape[:2]
        k = cam(self.z, t)
        M = compose(k, T(self.x(t) + self.dx(t), self.y(t) + self.dy(t)), Sc(self.w / w0), T(-w0 / 2, -h0 / 2))
        im = self.img.draw(M, (out.shape[1], out.shape[0]), cv2.BORDER_REFLECT)   # goes on (mirrored) outside the picture
        b = self.blur(t)
        if b > 0.3:
            im = cv2.GaussianBlur(im, (0, 0), b)
        a = self.alpha(t)
        if a < 1:
            im = im * a
        over(out, im)


class Cam:
    """x, y = point of the stage in the middle of the frame, zoom; z of a layer: 1 = stage plane, smaller = further away (moves less)"""
    def __init__(self, x=W / 2, y=H / 2, zoom=1.0, roll=0.0):
        self.x, self.y, self.zoom, self.roll = map(const, (x, y, zoom, roll))

    def __call__(self, z, t):
        zz = 1 + (self.zoom(t) - 1) * z
        cx = W / 2 + (self.x(t) - W / 2) * z
        cy = H / 2 + (self.y(t) - H / 2) * z
        return compose(T(W / 2, H / 2), Rz(self.roll(t)), Sc(zz), T(-cx, -cy))


class Scene:
    def __init__(self, items, cam, dur, grade=None, post=None, fps=24):
        self.items, self.cam, self.dur, self.grade, self.post, self.fps = items, cam, dur, grade, post, fps

    def frame(self, t):
        out = np.zeros((H, W, 4), np.float32)
        for it in self.items:
            it.draw(out, t, self.cam)
        im = out[..., :3]
        if self.grade is not None:
            im = self.grade(im, t)
        if self.post is not None:
            im = self.post(im, t)
        return np.clip(im, 0, 1)

    def still(self, t, p):
        cv2.imwrite(p, (self.frame(t)[..., ::-1] * 255 + 0.5).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])

    def render(self, path, procs=4, f0=0, f1=None):
        """all frames, split over processes, joined without re-encoding"""
        n = f1 or int(round(self.dur * self.fps))
        step = math.ceil((n - f0) / procs)
        kids, names = [], []
        for k in range(procs):
            a, b = f0 + k * step, min(n, f0 + (k + 1) * step)
            if a >= b:
                break
            nm = f"{path}.{k}.mp4"
            names.append(nm)
            pid = os.fork()
            if pid == 0:
                cv2.setNumThreads(1)
                p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(self.fps), "-i", "-", "-an",
                                      "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", nm], stdin=subprocess.PIPE)
                for i in range(a, b):
                    p.stdin.write((self.frame(i / self.fps) * 255 + 0.5).astype(np.uint8).tobytes())
                p.stdin.close()
                os._exit(p.wait())
            kids.append(pid)
        bad = [os.waitpid(p, 0)[1] for p in kids]
        assert not any(bad), bad
        lst = path + ".txt"
        open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in names))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", path], check=True)
        for x in names + [lst]:
            os.remove(x)


def night(im, k=1.0, lamps=None):
    """day painting -> blue night"""
    g = im.mean(2, keepdims=True)
    n = (g * 0.55 + im * 0.45) * np.array([0.34, 0.47, 0.66], np.float32) + np.array([0.012, 0.018, 0.045], np.float32)
    n = np.clip(n, 0, 1) ** 1.08
    if lamps is not None:
        n = n + lamps
    return im * (1 - k) + n * k


def cut(path, poly, out=None, it=6, feather=1.2, grow=0, keep=(), drop=()):
    """cut a figure out of a painting: rough outline (px) -> grabCut -> clean edge. keep / drop = polygons that are surely in / out"""
    im = cv2.imread(path)
    h, w = im.shape[:2]
    m = np.full((h, w), cv2.GC_BGD, np.uint8)
    cv2.fillPoly(m, [np.array(poly, np.int32)], cv2.GC_PR_FGD)
    er = np.zeros((h, w), np.uint8)
    cv2.fillPoly(er, [np.array(poly, np.int32)], 1)
    d = cv2.distanceTransform(er, cv2.DIST_L2, 5)
    m[(d > 0) & (d < max(h, w) * 0.012)] = cv2.GC_PR_BGD
    for p in keep:
        cv2.fillPoly(m, [np.array(p, np.int32)], cv2.GC_FGD)
    for p in drop:
        cv2.fillPoly(m, [np.array(p, np.int32)], cv2.GC_BGD)
    cv2.grabCut(im, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
    a = np.isin(m, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(a)
    a = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - a)          # small holes are closed
    for i in range(1, n):
        if st[i, 4] < h * w * 0.002:
            a[lab == i] = 1
    if grow:
        kq = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * abs(grow) + 1,) * 2)
        a = cv2.dilate(a, kq) if grow > 0 else cv2.erode(a, kq)
    f = cv2.GaussianBlur(a.astype(np.float32), (0, 0), feather)
    f = np.clip((f - 0.45) / 0.45, 0, 1)
    rgb = im[..., ::-1].astype(np.float32) / 255
    from paint import bleed
    rgb = np.where(f[..., None] > 0.98, rgb, bleed(rgb, (f > 0.98).astype(np.float32), 3))
    o = np.dstack([rgb[..., ::-1], f])
    if out:
        cv2.imwrite(out, (np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8))
    return o
