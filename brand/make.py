"""python3 brand/make.py [names]: puts the channel pictures together from the renders in brand/src and real photos; result in brand/out"""
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, R + "covers")
from kit import *  # noqa: E402,F401,F403
from parts import gold_toilet, landfill, skull5  # noqa: E402

SRC = os.environ.get("BSRC", R + "brand/src/")
OUT = os.environ.get("BOUT", R + "brand/out/")
W, H = 2560, 1440
SAFE = (507, 508, 2053, 932)                                             # 1546 x 423: seen on every device


def rgba(n, size):
    a = Image.open(SRC + n).convert("RGBA")
    a = np.asarray(a, np.float32) / 255
    p = a[..., :3] * a[..., 3:]
    q = cv2.resize(np.dstack([p, a[..., 3]]), size, interpolation=cv2.INTER_AREA if a.shape[1] >= size[0] else cv2.INTER_CUBIC)
    m = np.clip(q[..., 3], 0, 1)
    return np.clip(q[..., :3] / np.maximum(m, 1e-4)[..., None], 0, 1), m


def rays(h, w, cx, cy, n=14, a0=0.1):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.arctan2(y - cy, x - cx) * n / (2 * np.pi) + a0
    return np.clip((np.sin(t * 2 * np.pi)) * 6 + .5, 0, 1)


def sky():
    """calm blue morning on the left (real sky over Paris), a real thunderstorm on the right"""
    st = load("portlightning")
    st = denoise(st, 5)
    b = crop(st, 392, 62, 632, (W, H))
    b = grade(blur(b, 1.2), .55, .15, 1.12, .02, -.02)
    c = crop(denoise(load("tower2"), 6), 20, 8, 400, (W, H))
    c = grade(blur(c, 3), .10, .05, 1.25, -.05, 0)
    y, x = yx(H, W)
    k = np.clip((x - .20) / .42, 0, 1)
    k = k * k * (3 - 2 * k)
    o = over(c, b, k)
    g = np.exp(-(((x - .655) / .20) ** 2 + ((y - .44) / .22) ** 2))           # warm glow behind the big word
    return add(o, g[..., None] * np.array([.62, .26, .50], np.float32) * .55)


def bolt(o, cx, y0, w):
    """a real flash (Chicago, Ben Townsend) in the storm sky: only its light is taken over"""
    a = load("chicago")[0:560, 200:480]
    l = lum(a)
    f = np.clip((l - blur(l, 26) - .05) * 3.4, 0, 1) * np.clip((l - .62) / .2, 0, 1)
    k = w / f.shape[1]
    f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).clip(0, 1)
    e = np.clip(np.minimum(np.arange(f.shape[1]), np.arange(f.shape[1])[::-1]) / 60, 0, 1)[None] * np.clip((f.shape[0] - np.arange(f.shape[0])) / 160, 0, 1)[:, None]
    q = np.zeros((H, W), np.float32)
    x0 = int(cx - f.shape[1] / 2)
    h = min(f.shape[0], H - y0)
    a0, a1 = max(0, x0), min(W, x0 + f.shape[1])
    q[y0:y0 + h, a0:a1] = (f * e)[:h, a0 - x0:a1 - x0]
    o = add(o, (blur(q, 60) * 1.6)[..., None] * np.array([.55, .45, 1], np.float32))
    o = add(o, (blur(q, 9) * .9)[..., None] * np.array([.75, .65, 1], np.float32))
    return add(o, q[..., None] * np.array([1, .97, 1], np.float32))


def bannerA():
    o = bolt(sky(), 1985, 0, 640)
    c, m = rgba("banner.png", (W, H))
    y, x = yx(H, W)
    sh = blur(np.roll(m, (10, -14), (0, 1)), 22) * .45                       # soft contact with the sky
    o = o * (1 - sh * (1 - m))[..., None]
    c = grade(c, .06, .22, 1.10)
    c = c * (1 - .45 * np.clip((y - .66) / .34, 0, 1) ** 1.2)[..., None]
    o = over(o, c, m)
    return sharp(o, 1.6, .35)


# ---- second banner: a wall of real photos from the episodes; (photo, x, y, width in the photo, light, contrast, colour)
MID = [("crown", 372, 0, 452, .35, .35, 1.2), ("GOLD", 0, 246, 656, .05, .2, 1.1), ("rig", 190, 6, 590, .12, .45, 1.35), ("chicago", 170, 0, 420, -.42, .75, 1.5), ("tower", 44, 14, 440, .22, .4, 1.25), ("SKULL",)]
TOP = [("wheel", 40, 60, 520, 0, .5, 1.4), ("necklace", 24, 176, 772, .45, .45, 1.0), ("clover", 300, 120, 430, -.05, .35, 1.25), ("hdd", 300, 40, 640, 0, .4, 1.1), ("cashtray", 170, 60, 640, .1, .35, 1.1), ("vasa", 60, 120, 640, .15, .4, 1.2)]
LOW = [("coins", 200, 120, 600, .1, .45, 1.3), ("DOZER", 100, 100, 620, 0, .25, 1.15), ("goldbar", 300, 110, 560, .1, .35, 1.2), ("enter", 280, 120, 600, -.1, .4, .9), ("slot", 175, 612, 440, .15, .35, 1.2), ("diamonds", 200, 40, 560, 0, .35, .7)]


def bannerB():
    gap, n, sl = 14, 6, .22
    o = np.ones((H, W, 3), np.float32) * np.array([.98, .98, .98], np.float32)
    for row, y0, y1, ev in ((TOP, 0, 482, -.18), (MID, 496, 944, 0), (LOW, 958, H, -.18)):
        h = y1 - y0
        d = sl * h
        pw = (W + d) / n
        for k, q in enumerate(row):
            a0 = k * pw - d                                                   # lower left corner; the top edge lies d further right
            x0, x1 = int(np.floor(a0)) - 1, int(np.ceil(a0 + pw + d)) + 1
            sz = (x1 - x0, h)
            if q[0] == "SKULL":
                c = np.asarray(skull5(sz, 500, 330, 205), np.float32)
            else:
                a = gold_toilet()[0] if q[0] == "GOLD" else landfill(0, 165, 1024, None)[::2, ::2] * .8 if q[0] == "DOZER" else denoise(load(q[0]), 2)
                c = crop(a, q[1], q[2], q[3], sz)
                c = sharp(clarity(grade(c, *q[4:]), 40, .3), 1.8, .6)
            c = np.clip(c * 2 ** ev, 0, 1)
            pts = [(a0 + d + gap / 2, y0), (a0 + pw + d - gap / 2, y0), (a0 + pw - gap / 2, y1), (a0 + gap / 2, y1)]
            m = poly((H, W), pts)
            full = np.zeros_like(o)
            u0, u1 = max(0, x0), min(W, x1)
            full[y0:y1, u0:u1] = c[:, u0 - x0:u1 - x0]
            o = over(o, full, m)
    y, x = yx(H, W)
    yy = y * H
    dark = np.clip((yy - 690) / 200, 0, 1) * (yy < 944) * .72                # the lettering stands on the lower part of the middle row
    o = o * (1 - dark)[..., None]
    im = pil(o)
    f = font(188)
    A, B = "IT REALLY ", "HAPPENED"
    wa, wb = f.getlength(A), f.getlength(B)
    x0 = W / 2 - (wa + wb) / 2
    text(im, (x0, 832), A, 188, (255, 255, 255), ew=13)
    text(im, (x0 + wa, 832), B, 188, (255, 214, 10), ew=13)
    return arr(im)


# ---- profile picture: shown as a circle, often only 40 px wide
def avatar(n=1600):
    y, x = yx(n, n)
    d = np.hypot(x - .5, y - .46)
    o = ramp(1 - np.clip(d / .72, 0, 1), [(0, (26, 8, 84)), (.45, (78, 36, 196)), (1, (168, 104, 255))])
    o = add(o, (rays(n, n, n * .5, n * .46, 9) * np.clip(d * 1.6, 0, 1) * .13)[..., None] * np.array([.8, .7, 1], np.float32))
    for i in range(5):                                                       # the green steps go up behind him
        a, b, t = n * i / 5, n * (i + 1) / 5, n * (.67 - .115 * i)
        k = poly((n, n), [(a, t), (b, t), (b, n), (a, n)])[..., None]
        g = np.array([.10, .62, .20], np.float32) * (1.12 - .55 * np.clip((y * n - t) / (n * .6), 0, 1))[..., None]
        g = g * (1 - .45 * np.clip((x * n - b + n * .012) / (n * .012), 0, 1))[..., None]
        g = np.where((y * n < t + n * .022)[..., None], np.array([.42, .95, .40], np.float32), g)
        o = o * (1 - k) + g * k
    c, m = rgba("face.png", (n, n))
    o = o * (1 - .55 * blur(m, n * .022) * (1 - m))[..., None]
    c = grade(c, .10, .25, 1.10)
    return sharp(over(o, c, m), 2, .35)


# ---- video watermark: a sticker with a transparent ground
def watermark(n=600):
    k = 2 * n
    c, m = rgba("peek.png", (k, k))
    ys, xs = np.where(m > .4)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    w = max(y1 - y0, x1 - x0) * 1.055
    M = np.float32([[k / w, 0, k / 2 - (x0 + x1) / 2 * k / w], [0, k / w, k / 2 - (y0 + y1) / 2 * k / w]])
    q = cv2.warpAffine(np.dstack([c * m[..., None], m]), M, (k, k), flags=cv2.INTER_CUBIC)
    m = np.clip(q[..., 3], 0, 1)
    c = grade(np.clip(q[..., :3] / np.maximum(m, 1e-4)[..., None], 0, 1), .16, .2, 1.1)
    r = max(3, int(k * .017))
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    rim = np.clip(blur(cv2.dilate((m > .5).astype(np.float32), e), k * .0016), 0, 1)     # white edge like on a sticker: visible on every film frame
    al = np.maximum(rim, m)
    o = np.ones_like(c) * (1 - m[..., None]) + c * m[..., None]
    z = np.dstack([o, al])
    return Image.fromarray((cv2.resize(z, (n, n), interpolation=cv2.INTER_AREA).clip(0, 1) * 255 + .5).astype(np.uint8), "RGBA")


def small(im, n):
    """clean reduction with the transparency"""
    a = np.asarray(im, np.float32) / 255
    a = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]])
    q = cv2.resize(a, (n, n), interpolation=cv2.INTER_AREA)
    m = q[..., 3:]
    c = np.clip(q[..., :3] / np.maximum(m, 1e-3), 0, 1)
    c = np.clip(c + (c - blur(c, .8)) * .5, 0, 1)
    return Image.fromarray((np.dstack([c, m]) * 255 + .5).astype(np.uint8), "RGBA")


def jpg(im, n, top):
    for q in range(96, 60, -2):
        im.save(OUT + n + ".jpg", quality=q, subsampling=0)
        if os.path.getsize(OUT + n + ".jpg") < top:
            return


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[1:] or ("banner_1", "banner_2", "avatar", "watermark"):
        if n.startswith("banner"):
            jpg(pil(bannerA() if n == "banner_1" else bannerB()), n, 5.6e6)                # YouTube takes at most 6 MB
        elif n == "avatar":
            a = pil(avatar())
            a.resize((800, 800), Image.LANCZOS).save(OUT + "avatar.png")
        else:
            a = watermark()
            a.save(OUT + "watermark_big.png")
            small(a, 150).save(OUT + "watermark.png")
        print(n)
