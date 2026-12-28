"""python3 brand/make_name.py [logo sign avatar banner]: the KLIMBOO set from the renders in brand/src -> brand/klimboo/"""
import os
import sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
os.environ.setdefault("BOUT", R + "brand/klimboo/")
sys.path.insert(0, R + "brand")
from make import *  # noqa: E402,F401,F403
import make as mk  # noqa: E402

DARK, PURPLE = np.array([.07, .03, .20], np.float32), [(0, (26, 8, 84)), (.45, (78, 36, 196)), (1, (168, 104, 255))]


def ground(n, cx=.5, cy=.46, k=9):
    y, x = yx(n, n)
    d = np.hypot(x - cx, y - cy)
    o = ramp(1 - np.clip(d / .72, 0, 1), PURPLE)
    return add(o, (rays(n, n, n * cx, n * cy, k) * np.clip(d * 1.6, 0, 1) * .13)[..., None] * np.array([.8, .7, 1], np.float32))


def grow(m, r):
    e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    return np.clip(blur(cv2.dilate((m > .5).astype(np.float32), e), 1.6), 0, 1)


def logo(w=2400):
    """a sticker: dark edge, then a white one, so that it can be read on every ground"""
    h = w // 2
    c, m = rgba("logo.png", (w, h))
    c = grade(c, -.10, .28, 1.04)
    w_ = np.clip((c.min(-1) - .45) / .25, 0, 1)[..., None]
    c = np.clip(c * (1 + .14 * w_), 0, 1)                                    # the letters pure white, the green stays as it is
    a, b = grow(m, 16), grow(m, 27)
    o = np.ones_like(c)
    o = over(o, DARK + 0 * o, a)
    o = sharp(over(o, c, m), 2, .35)
    z = np.dstack([o, np.maximum(b, m)])
    ys, xs = np.where(z[..., 3] > .02)
    z = z[max(0, ys.min() - 20):ys.max() + 20, max(0, xs.min() - 20):xs.max() + 20]
    Image.fromarray((z * 255 + .5).astype(np.uint8), "RGBA").save(OUT + "logo.png")


def avatar():
    n = 1600
    o = ground(n)
    for i in range(5):
        a, b, t = n * i / 5, n * (i + 1) / 5, n * (.72 - .13 * i)
        k = poly((n, n), [(a, t), (b, t), (b, n), (a, n)])[..., None]
        y, x = yx(n, n)
        g = np.array([.10, .62, .20], np.float32) * (1.12 - .55 * np.clip((y * n - t) / (n * .6), 0, 1))[..., None]
        g = g * (1 - .45 * np.clip((x * n - b + n * .012) / (n * .012), 0, 1))[..., None]
        g = np.where((y * n < t + n * .022)[..., None], np.array([.42, .95, .40], np.float32), g)
        o = o * (1 - k) + g * k
    c, m = rgba("face2.png", (n, n))
    o = o * (1 - .55 * blur(m, n * .022) * (1 - m))[..., None]
    pil(sharp(over(o, grade(c, .12, .25, 1.12), m), 2, .35)).resize((800, 800), Image.LANCZOS).save(OUT + "avatar.png")


def sign():
    n = 1600
    c, m = rgba("mark.png", (n, n))
    y, _ = yx(n, n)
    c = grade(c, -.10, .28, 1.04) * (1 - .55 * np.clip((y - .66) / .34, 0, 1))[..., None]
    o = ground(n, .5, .5)
    o = o * (1 - .5 * blur(m, n * .02) * (1 - m))[..., None]
    pil(sharp(over(o, c, m), 2, .35)).resize((800, 800), Image.LANCZOS).save(OUT + "logo_sign.png")


def banner():
    o = bolt(sky(), 2210, 0, 560)
    c, m = rgba("banner2.png", (W, H))
    y, x = yx(H, W)
    g = np.exp(-(((x - .50) / .24) ** 2 + ((y - .46) / .15) ** 2))
    o = add(o, g[..., None] * np.array([.35, .30, .55], np.float32) * .55)
    o = o * (1 - blur(np.roll(m, (10, -14), (0, 1)), 22) * .50 * (1 - m))[..., None]
    o[806:, 1272:1290] = np.array([.02, .12, .03], np.float32)               # the joint between two steps is open there: dark like the others
    c = grade(c, .10, .24, 1.12) * (1 - .45 * np.clip((y - .66) / .34, 0, 1) ** 1.2)[..., None]
    jpg(pil(sharp(over(o, c, m), 1.6, .35)), "banner", 5.6e6)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for q in sys.argv[1:] or ("logo", "sign", "avatar", "banner"):
        dict(logo=logo, sign=sign, avatar=avatar, banner=banner)[q]()
        print(q)
