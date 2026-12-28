"""python3 brand/evermost.py [logo avatar banner]: the EVERMOST set -> brand/evermost/
The sign is an E made of three bars, each longer than the one below it: every story is bigger than the last. Gold on black, real photos in the banner."""
import os
import sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, R + "covers")
from kit import *  # noqa: E402,F401,F403
from PIL import ImageFont  # noqa: E402

OUT = os.environ.get("BOUT", R + "brand/evermost/")
GOLD = [(0, (46, 22, 5)), (.25, (122, 72, 20)), (.5, (205, 146, 52)), (.72, (246, 203, 108)), (.88, (255, 236, 176)), (1, (255, 252, 236))]


def bars(d, x, y, h, w, cut, t=.235, k=1):
    """the three bars: x, y = lower left corner, h = height, w = length of the top bar at its upper edge, cut = how much shorter per unit of height"""
    g = (1 - 3 * t) / 2
    for i in range(3):
        a, b = i * (t + g), i * (t + g) + t
        d.polygon([(k * (x + p), k * (y - h + q * h)) for p, q in ((0, a), (w - cut * a * h, a), (w - cut * b * h, b), (0, b))], fill=255)


def sign_mask(n, size, cx=.5, cy=.5, cut=.46, wide=1.08):
    s = 3
    I = Image.new("L", (n * s, n * s), 0)
    h = size
    w = h * wide
    bars(ImageDraw.Draw(I), n * cx - w / 2 + w * .03, n * cy + h / 2, h, w, cut, k=s)
    return np.asarray(I.resize((n, n), Image.LANCZOS), np.float32) / 255


def word_mask(W_, H_, cap, cx, base, word="EVERMOST", track=.17, cut=.0, s=2, font_=None, ew=.90, et=.225):
    F = font_ or R + "assets/fonts/ArchivoExpanded.ttf"
    f = ImageFont.truetype(F, 1000)
    b = f.getbbox("H", anchor="ls")
    f = ImageFont.truetype(F, int(1000 * cap * s / -b[1]))
    I = Image.new("L", (W_ * s, H_ * s), 0)
    d = ImageDraw.Draw(I)
    c = cap * s
    P, x = [], 0
    for i, ch in enumerate(word):
        if ch == "E":
            w = c * ew
            P.append((ch, x, w))
        else:
            q = f.getbbox(ch, anchor="ls")
            w = q[2] - q[0]
            P.append((ch, x - q[0], w))
        nx = word[i + 1] if i + 1 < len(word) else ""
        x += w + c * (track + {"EV": -.06, "VE": -.06, "RM": -.01, "ST": -.03}.get(ch + nx, 0))
    tot = x - c * track
    x0 = cx * s - tot / 2
    for ch, px, w in P:
        if ch == "E":
            bars(d, (x0 + px) / s, base, cap, w / s, .16, et, k=s)
        else:
            d.text((x0 + px, base * s), ch, font=f, fill=255, anchor="ls")
    return np.asarray(I.resize((W_, H_), Image.LANCZOS), np.float32) / 255, tot / s


def metal(m, bev, seed=3, ang=-24, warm=1.0):
    """satin gold with a narrow polished edge, lit from the upper left"""
    h, w = m.shape
    dt = cv2.distanceTransform((m > .5).astype(np.uint8), cv2.DIST_L2, 5)
    z = blur(np.clip(dt / bev, 0, 1), max(.6, bev * .10))
    gx, gy = cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) / 8 * bev, cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) / 8 * bev
    e = np.clip(np.hypot(gx, gy), 0, 1)
    ys, xs = np.where(m > .5)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    u = (x - xs.min()) / max(1, xs.max() - xs.min())
    v = (y - ys.min()) / max(1, ys.max() - ys.min())
    g = np.random.default_rng(seed).normal(0, 1, (h, w)).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), sigmaX=max(6, bev * 3), sigmaY=.6)
    g /= g.std() + 1e-6
    q = u * .55 + v * .45
    face = .70 - .30 * v + .16 * np.exp(-((q - .30) / .13) ** 2) - .10 * np.exp(-((q - .62) / .16) ** 2) + .07 * np.exp(-((q - .86) / .07) ** 2) + .010 * g
    lit = (-gx * .55 - gy * .83) * -1                                        # slopes that look up and to the left shine
    edge = .52 + .62 * np.where(lit > 0, lit, lit * .75)
    k = np.clip(e * 1.3, 0, 1)
    return ramp(np.clip(face * (1 - k) + edge * k, 0, 1), GOLD)


def rgba_png(c, m, name, pad=30):
    ys, xs = np.where(m > .02)
    z = np.dstack([np.clip(c, 0, 1), m])[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]
    Image.fromarray((z * 255 + .5).astype(np.uint8), "RGBA").save(OUT + name)


W, H = 2560, 1440


def put(o, a, x, y, m, mode="over"):
    """photo a with the mask m, its upper left corner at x, y"""
    h, w = a.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(o.shape[1], x + w), min(o.shape[0], y + h)
    b, k = a[Y0 - y:Y1 - y, X0 - x:X1 - x], m[Y0 - y:Y1 - y, X0 - x:X1 - x][..., None]
    q = o[Y0:Y1, X0:X1]
    o[Y0:Y1, X0:X1] = 1 - (1 - q) * (1 - np.clip(b * k, 0, 1)) if mode == "screen" else q * (1 - k) + b * k


def soft(w, h, l=.2, r=.2, t=.2, b=.2):
    """mask that runs out on all four sides"""
    f = lambda n, a, c: (lambda u: np.clip(u / max(a, 1e-3), 0, 1) * np.clip((1 - u) / max(c, 1e-3), 0, 1))(np.linspace(0, 1, n, dtype=np.float32))  # noqa: E731
    s_ = lambda v: v * v * (3 - 2 * v)  # noqa: E731
    return s_(f(h, t, b))[:, None] * s_(f(w, l, r))[None]


def oval(w, h, cx=.5, cy=.5, rx=.5, ry=.5, p=.45):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((x / w - cx) / rx, (y / h - cy) / ry)
    v = np.clip((1 - d) / p, 0, 1)
    return v * v * (3 - 2 * v)


def tone(a, k=.55, hi=(1.0, .80, .50), lo=(.05, .07, .11)):
    """one light for all photos: cold shadows, golden lights"""
    l = lum(a)[..., None]
    g = np.array(lo, np.float32) * (1 - l) * l * 2 + np.array(hi, np.float32) * l
    return np.clip(a * (1 - k) + g * k, 0, 1)


HZ = 1010                                                                # the horizon of the scene


def banner(name="banner.jpg", cap=90):
    """one night by the sea: a real storm, the burning rig on the left, the tower and a flash on the right, the name in the light between them"""
    y, x = yx(H, W)
    st = denoise(load("supercell"), 6)
    k = W / 1000
    sky = cv2.resize(st[max(0, int(541 - HZ / k)):541, 12:1012], (W, HZ), interpolation=cv2.INTER_CUBIC).clip(0, 1)
    sky = sharp(clarity(blur(sky, 1.2), 90, .55), 4, .5)
    l = lum(sky)
    sky = ramp(np.clip(l * 1.05, 0, 1), [(0, (3, 5, 10)), (.18, (17, 24, 36)), (.38, (52, 58, 72)), (.60, (150, 104, 58)), (.82, (240, 176, 90)), (1, (255, 226, 160))]) * .75 + grade(sky, .1, .3, .9) * .25
    yy, xx = np.mgrid[0:HZ, 0:W].astype(np.float32)
    low = np.clip((yy - 800) / 190, 0, 1) ** 1.6
    mid = np.exp(-(((xx - 1280) / 700) ** 4 + ((yy - 700) / 190) ** 4))
    sky = sky * (1 - .70 * mid * (1 - low))[..., None] * (.80 + .35 * low)[..., None]
    left = np.clip((xx - 60) / 900, 0, 1)
    sky = sky * (1 - (1 - left) * (.62 + .28 * np.clip((yy - 700) / 220, 0, 1)))[..., None]
    o = np.zeros((H, W, 3), np.float32)
    o[:HZ] = sky
    # flash on the right
    q = 1.63
    fl = denoise(load(R + "assets/cover4/lightning.jpg"), 5)[0:640, 440:1000]
    fl = cv2.resize(fl, None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC).clip(0, 1)
    v = np.clip((fl - .20) * 1.75, 0, 1)
    fx, fy = 2275 - int(335 * q), HZ - int(622 * q)
    m = soft(v.shape[1], v.shape[0], .22, .22, .01, .02)
    glow = blur(v, 90) * np.array([.80, .88, 1.15], np.float32)
    put(o, np.clip(glow * 1.1, 0, 1), fx, fy, m, "screen")
    put(o, v * np.array([.96, .98, 1.0], np.float32), fx, fy, m, "screen")
    # the rig
    q = 1.42
    rg = denoise(load("rig"), 3)[0:545, 150:900]
    rg = cv2.resize(rg, None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC).clip(0, 1)
    rg = sharp(clarity(rg, 45, .35), 2.5, .6)
    fire = np.clip((rg[..., 0] - rg[..., 2]) * 2.6 - .25, 0, 1)
    fire = cv2.morphologyEx(fire, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (121, 121))) * np.clip(lum(rg) * 6 - 3, 0, 1) + fire
    fire = blur(np.clip(fire, 0, 1), 2)
    h, w = fire.shape
    rx, ry = 526 - int(330 * q), HZ - int(541 * q)
    dark = np.clip(rg, 0, 1) ** 1.75 * np.array([.62, .64, .72], np.float32)
    rg = dark * (1 - fire)[..., None] + grade(rg, .10, .45, 1.2, .03) * fire[..., None]
    put(o, rg, rx, ry, np.maximum(oval(w, h, .46, .72, .50, .80, .55) * soft(w, h, .12, .20, .10, .002), fire * soft(w, h, .1, .1, .04, .002)))
    big = np.zeros((H, W), np.float32)
    big[max(0, ry):ry + h, max(0, rx):rx + w] = fire[max(0, -ry):, max(0, -rx):]
    o = add(o, (blur(big, 120) * .55)[..., None] * np.array([1, .42, .10], np.float32))
    # the tower, cut out along its outline
    q = 1.18
    P = [(241, 24), (258, 24), (262, 60), (268, 140), (284, 225), (304, 276), (347, 278), (347, 296), (330, 300), (384, 414), (482, 416), (482, 444), (500, 470), (529, 512), (529, 545), (0, 545), (0, 512), (28, 470), (48, 444), (48, 416), (146, 414), (188, 300), (178, 296), (178, 278), (204, 276), (222, 225), (234, 140), (238, 60)]
    t = sharp(clarity(grade(denoise(load("tower"), 2), .05, .5, .75, .05), 30, .4), 2, .6)
    k2 = poly(t.shape, P)
    warm = np.clip((t[..., 0] - t[..., 2]) * 7 + .30, 0, 1)                  # the blue sky between the beams makes way for the storm
    inner = blur(cv2.erode(k2, np.ones((31, 31), np.uint8)), 5) * .5
    k2 = k2 * np.maximum(np.maximum(np.clip(warm * 1.3 - .22, 0, 1), np.clip(.30 - lum(t), 0, 1) * 1.8 * (blur(k2, 6) > .75)), inner).clip(0, 1)
    z = cv2.resize(np.dstack([tone(t, .45, (1, .78, .46)) * .92, k2])[:545], None, fx=q, fy=q, interpolation=cv2.INTER_CUBIC).clip(0, 1)
    tx, ty = 1938 - int(250 * q), HZ - int(541 * q)
    c, k2 = z[..., :3], z[..., 3]
    edge = np.linspace(-1, 1, k2.shape[1])[None, :, None]
    c = np.clip(c * (1 + np.clip(edge, 0, 1) * np.array([.5, .7, 1.2], np.float32)), 0, 1)
    put(o, c, tx, ty, k2)
    # calm water: everything once more, upside down
    n = H - HZ
    r = cv2.resize(o[HZ - int(n * 1.5):HZ][::-1], (W, n), interpolation=cv2.INTER_AREA)
    g = np.random.default_rng(5)
    yy, xx = np.mgrid[0:n, 0:W].astype(np.float32)
    N = cv2.resize(g.normal(0, 1, (n // 3, W // 60)).astype(np.float32), (W, n), interpolation=cv2.INTER_CUBIC)
    r = cv2.remap(r, xx + N * (6 + yy * .07), yy + N * (2 + yy * .02), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    r = cv2.GaussianBlur(r, (0, 0), sigmaX=3, sigmaY=5) * np.linspace(.62, .12, n, dtype=np.float32)[:, None, None]
    o[HZ:] = r * np.array([.92, .95, 1.05], np.float32)
    ln = np.exp(-((np.mgrid[0:H, 0:W][0] - HZ) / 5.0) ** 2).astype(np.float32) * .55
    o = o * (1 - ln)[..., None]
    o = vign(np.clip(o, 0, 1), .5, .48, 1.05, .35)
    o = np.clip(o + (np.random.default_rng(1).normal(0, 1, (H, W)).astype(np.float32) * .010)[..., None], 0, 1)
    wm, tot = word_mask(W, H, cap, 1270, 720 + cap // 2 + 6)
    print("name", tot)
    o = o * (1 - .75 * np.clip(blur(wm, 26) * 1.6, 0, 1))[..., None]
    pil(sharp(over(o, metal(wm, 3.6), wm), 1.4, .3)).save(OUT + name, quality=95, subsampling=0)


def logo():
    """the name and the sign as gold on a transparent ground, and the name in one colour"""
    w = 3000
    m, _ = word_mask(w, 700, 250, w // 2, 480)
    c = metal(m, 8.5)
    rgba_png(c, m, "logo.png")
    rgba_png(np.ones_like(c), m, "logo_white.png")
    m = sign_mask(1200, 900, cut=.46)
    rgba_png(metal(m, 18), m, "sign.png")


def ground(n):
    """black with a warm light behind the sign, a cold rim towards the edge"""
    y, x = yx(n, n)
    d = np.hypot(x - .5, y - .5)
    o = np.zeros((n, n, 3), np.float32) + np.array([.022, .020, .026], np.float32)
    o = add(o, np.exp(-(np.hypot(x - .47, y - .44) / .31) ** 2)[..., None] * np.array([.50, .27, .07], np.float32) * .80)
    o = add(o, (np.clip((d - .34) / .16, 0, 1) ** 2)[..., None] * np.array([.035, .050, .095], np.float32))
    return np.clip(o + (np.random.default_rng(2).normal(0, 1, (n, n)).astype(np.float32) * .006)[..., None], 0, 1)


def avatar():
    n = 1600
    o = ground(n)
    m = sign_mask(n, 800, cx=.51, cut=.46, wide=1.10)
    o = o * (1 - .75 * blur(np.roll(m, (16, 8), (0, 1)), 26) * (1 - m))[..., None]
    pil(sharp(over(o, metal(m, 15), m), 2, .3)).resize((800, 800), Image.LANCZOS).save(OUT + "avatar.png")
    # video watermark: the avatar as a round badge with a gold rim
    a = arr(Image.open(OUT + "avatar.png").convert("RGB").resize((600, 600), Image.LANCZOS))
    y, x = np.mgrid[0:600, 0:600].astype(np.float32)
    d = np.hypot(x - 299.5, y - 299.5)
    k = np.clip(292 - d, 0, 1)
    r = np.clip(292 - d, 0, 1) * np.clip(d - 274, 0, 1)
    a = over(a, metal(r, 7), r)
    z = Image.fromarray((np.dstack([a, k]) * 255 + .5).clip(0, 255).astype(np.uint8), "RGBA")
    z.resize((150, 150), Image.LANCZOS).save(OUT + "watermark.png")


if __name__ == "__main__" and "test" not in sys.argv:
    os.makedirs(OUT, exist_ok=True)
    for q in sys.argv[1:] or ("logo", "avatar", "banner"):
        dict(logo=logo, avatar=avatar, banner=banner)[q]()

if __name__ == "__main__" and "test" in sys.argv:
    S = "/tmp/claude-0/s/058532008501/scratchpad/"
    o = np.zeros((900, 1500, 3), np.float32) + .02
    for i, (cut, wide) in enumerate(((.46, 1.08), (.62, 1.15), (.30, 1.0), (.80, 1.25))):
        m = sign_mask(360, 230, cut=cut, wide=wide)
        o[20:380, 10 + i * 370:370 + i * 370] = over(o[20:380, 10 + i * 370:370 + i * 370], metal(m, 6), m)
    for i, (n, ew, et) in enumerate((("Montserrat", .78, .215), ("Archivo", .90, .225), ("Unbounded", .95, .235), ("KumbhSans", .74, .22), ("Outfit", .72, .21), ("Syncopate", .95, .2))):
        x, y = i % 2 * 750, 400 + i // 2 * 165
        m, t = word_mask(750, 160, 74, 375, 115, font_=S + "f/" + n + ".ttf", ew=ew, et=et)
        o[y:y + 160, x:x + 750] = over(o[y:y + 160, x:x + 750], metal(m, 3), m)
    pil(o).save(S + "k.jpg", quality=93)
