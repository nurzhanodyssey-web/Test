"""python3 brand/zerotocrazy.py [logo avatar banner watermark]: the ZERO TO CRAZY set -> brand/zerotocrazy/
Stickers cut out of the real photos of the videos on a bright ground; the letters of the name grow from small to huge like the stories in the videos."""
import os
import sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
sys.path.insert(0, R + "covers")
from make2 import *  # noqa: E402,F401,F403

OUT = os.environ.get("BOUT", R + "brand/zerotocrazy/")
FONT = R + "assets/fonts/LuckiestGuy.ttf"


def trim(c, m, pad=4):
    ys, xs = np.where(m > .05)
    a, b, p, q = max(0, ys.min() - pad), ys.max() + pad, max(0, xs.min() - pad), xs.max() + pad
    return c[a:b, p:q], m[a:b, p:q]


def tidy(m, r=2):
    """largest piece without holes, soft edge"""
    u = (m > .5).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(u)
    u = (l == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
    f = cv2.findContours(u, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    cv2.drawContours(u, f, -1, 1, -1)
    return np.clip(blur(cv2.erode(u, np.ones((3, 3), np.uint8)).astype(np.float32), r * .5), 0, 1)


def s_toilet():
    t, M = gold_toilet()
    return trim(sharp(grade(t, .25, .25, 1.15), 2, .5), M)


def s_crown():
    a = denoise(load("crown"), 1)
    m = tidy(cut(a, (468, 18, 266, 346)))
    m[365:] = 0
    return trim(sharp(clarity(grade(a, .55, .25, 1.15, .02), 30, .3), 2, .6), m)


def s_cash():
    a = load("cashtray")
    m = poly(a.shape, [(292, 246), (708, 240), (764, 344), (764, 452), (748, 474), (274, 468), (266, 352)], 1)
    return trim(sharp(grade(a, .15, .25, 1.0), 2, .4), m)


def s_bill(curl=.16):
    a = load("money")
    p = np.float32([(112, 178), (907, 176), (910, 528), (108, 528)])
    w, h = 900, 384
    b = cv2.warpPerspective(a, cv2.getPerspectiveTransform(p, np.float32([(0, 0), (w, 0), (w, h), (0, h)])), (w, h), flags=cv2.INTER_CUBIC).clip(0, 1)
    b = b * np.array([.86, 1.0, .84], np.float32)
    H_ = int(h + w * curl * 2)
    y, x = np.mgrid[0:H_, 0:w].astype(np.float32)
    u = x / w
    dy = np.sin(u * 2 * np.pi) * w * curl * .5
    yy = y - (H_ - h) / 2 - dy
    c = cv2.remap(b, x, yy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).clip(0, 1)
    m = np.clip(yy, 0, 1) * np.clip(h - yy, 0, 1)
    return np.clip(c * (1 - .30 * np.cos(u * 2 * np.pi))[..., None] * 1.05, 0, 1), m


def s_tower():
    t = load("tower")
    P = [(240, 22), (259, 22), (262, 60), (268, 140), (284, 225), (304, 276), (349, 278), (349, 297), (330, 300), (384, 414), (484, 416), (484, 444), (500, 470), (529, 512), (529, 552), (0, 552), (0, 512), (28, 470), (46, 444), (46, 416), (146, 414), (188, 300), (176, 296), (176, 278), (204, 276), (222, 225), (234, 140), (238, 60)]
    c = sharp(clarity(grade(denoise(t, 2), .55, .35, .9, .06), 30, .3), 2, .6)
    return trim(c[:556], poly(t.shape, P)[:556])


def s_skull():
    """the Piltdown skull with a wooden nose: the biggest lie"""
    a = np.asarray(skull5((1300, 1000), 800, 860, 500), np.float32)
    z = cv2.resize(load("skull5"), None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA)
    bg = (blur(lum(z), 1.2) > .93).astype(np.uint8)
    n, L, st, _ = cv2.connectedComponentsWithStats(bg)
    e = set(np.unique(np.r_[L[0], L[-1], L[:, 0], L[:, -1]])) - {0}
    m = 1 - np.isin(L, [i for i in e if st[i, 4] > 4000]).astype(np.float32)
    k = 800 / z.shape[1]
    m = cv2.warpAffine(m, np.float32([[k, 0, 860 - z.shape[1] * k / 2], [0, k, 500 - z.shape[0] * k / 2]]), (1300, 1000), flags=cv2.INTER_LINEAR)
    m = tidy(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)), 3)
    im = pil(np.clip(sharp(a, 2.5, .6) * 1.35, 0, 1))
    g0, g1 = Image.new("RGB", (1300, 1000), (0, 0, 0)), Image.new("RGB", (1300, 1000), (255, 255, 255))
    for q in (g0, g1, im):
        nose(q, (600, 545), (70, 640), 58, 40)
    d = np.abs(arr(g0) - arr(g1)).max(-1)
    k = tidy(np.clip(1 - d * 1.6, 0, 1) * (arr(g0).max(-1) > .12), 2)
    return trim(over(arr(im), arr(g0), k), np.maximum(m, k))


def s_hdd():
    a = load("hddcut")
    m = tidy((a.min(-1) < .93).astype(np.float32))
    return trim(sharp(grade(a, .1, .3, 1.0), 2, .4), m)


def s_hand():
    a = denoise(load("clover"), 2)
    skin = (a[..., 0] > a[..., 1] + .035) & (a[..., 0] > .45) & (a[..., 1] > a[..., 0] * .62)
    leaf = poly(a.shape, [(375, 225), (470, 215), (560, 240), (560, 400), (470, 415), (375, 330)]) * (a[..., 1] > a[..., 0] + .02)
    m = tidy(cv2.morphologyEx(np.maximum(skin.astype(np.float32), leaf), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))), 5)
    return trim(sharp(grade(a, .0, .25, 1.25), 2, .4), m)


def sticker(c, m, w, ang=0, edge=.022, flip=False):
    """photo with a white paper edge, w pixels wide -> RGBA image with room for the edge"""
    if flip:
        c, m = c[:, ::-1], m[:, ::-1]
    k = w / c.shape[1]
    p = int(w * edge * 3) + 6
    q = cv2.resize(np.dstack([c * m[..., None], m]), None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    q = np.pad(q, ((p, p), (p, p), (0, 0)))
    im = Image.fromarray((q.clip(0, 1) * 255 + .5).astype(np.uint8), "RGBA")
    q = np.asarray(im.rotate(ang, Image.BICUBIC, expand=True), np.float32) / 255
    a = q[..., 3]
    r = max(2, int(w * edge))
    e = cv2.dilate((a > .5).astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    e = np.clip(blur(e, 1.2), 0, 1)
    c = q[..., :3] + (1 - a)[..., None]
    return np.dstack([c, np.maximum(a, e)])


def stick(o, s, cx, cy, sh=.42, off=(10, 18)):
    """puts a sticker with its shadow on the ground"""
    h, w = s.shape[:2]
    x, y = int(cx - w / 2), int(cy - h / 2)
    m = np.zeros(o.shape[:2], np.float32)
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(o.shape[1], x + w), min(o.shape[0], y + h)
    m[Y0:Y1, X0:X1] = s[Y0 - y:Y1 - y, X0 - x:X1 - x, 3]
    b = blur(np.roll(m, off[::-1], (0, 1)), 16)
    o *= (1 - sh * b)[..., None]
    k = m[Y0:Y1, X0:X1][..., None]
    o[Y0:Y1, X0:X1] = o[Y0:Y1, X0:X1] * (1 - k) + s[Y0 - y:Y1 - y, X0 - x:X1 - x, :3] * k


SUN, WHT = [(0, (255, 244, 90)), (.45, (255, 214, 10)), (1, (255, 146, 0))], [(0, (255, 255, 255)), (.55, (255, 255, 255)), (1, (176, 214, 255))]


def letters(size, spec, k=1.0):
    """spec: (letter, cap height, x of the left edge, base line, angle, colours) -> RGBA picture: fat letters, black edge, solid block shadow, white paper edge"""
    w, h = size
    fill = np.zeros((h, w, 3), np.float32)
    M_, E_ = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    for ch, cap, x, base, ang, col in spec:
        f = ImageFont.truetype(FONT, 1000)
        b = f.getbbox(ch, anchor="ls")
        f = ImageFont.truetype(FONT, int(1000 * cap / -b[1]))
        b = f.getbbox(ch, anchor="ls")
        p = int(cap * .35)
        I = Image.new("L", (b[2] - b[0] + 2 * p, b[3] - b[1] + 2 * p), 0)
        ImageDraw.Draw(I).text((p - b[0], p - b[1]), ch, font=f, fill=255, anchor="ls")
        n = I.height
        g = ramp(np.clip((np.linspace(0, 1, n, dtype=np.float32) * n - p) / (n - 2 * p), 0, 1), col)[:, None].repeat(I.width, 1)
        m = np.asarray(I, np.float32) / 255
        gl = np.clip(blur(np.roll(m, (int(cap * .035), int(cap * .02)), (0, 1)), cap * .008), 0, 1)
        g = np.clip(g + ((m > .5) * (1 - gl))[..., None] * .35, 0, 1)          # light on the upper left edge
        I = Image.fromarray((np.dstack([g, m]) * 255).astype(np.uint8), "RGBA").rotate(ang, Image.BICUBIC)
        a = np.asarray(I, np.float32) / 255
        X, Y_ = int(x - p), int(base + b[1] - p)
        k_ = a[..., 3]
        sl = (slice(max(0, Y_), min(h, Y_ + k_.shape[0])), slice(max(0, X), min(w, X + k_.shape[1])))
        q = (slice(sl[0].start - Y_, sl[0].stop - Y_), slice(sl[1].start - X, sl[1].stop - X))
        r = max(2, int(cap * .075))
        one = np.zeros((h, w), np.float32)
        one[sl] = k_[q]
        e = blur(cv2.dilate((one > .5).astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))), 1.0)
        for j in range(0, int(cap * .10), 2):                                  # block shadow
            E_ = np.maximum(E_, np.roll(e, (j, int(j * .35)), (0, 1)))
        fill = fill * (1 - e)[..., None]                                       # the edge of this letter lies over the letter before it
        M_ = M_ * (1 - e)
        fill[sl] = fill[sl] * (1 - k_[q])[..., None] + a[q][..., :3] * k_[q][..., None]
        M_ = np.maximum(M_, one)
    r = int(max(c[1] for c in spec) * .05 * k)
    P = blur(cv2.dilate((E_ > .5).astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))), 1.2)
    o = np.ones((h, w, 3), np.float32)
    o = over(o, np.zeros_like(o) + np.array([.03, .03, .09], np.float32), np.clip(E_, 0, 1))
    o = o * (1 - M_)[..., None] + fill
    return np.dstack([np.clip(o, 0, 1), np.maximum(P, np.clip(E_, 0, 1))])


def growing(text_, w, c0, c1, rise, x0=60, base=0, split=7, gap=.02, p=1.35):
    """letters that grow from c0 to c1 and climb by rise"""
    n = len(text_.replace(" ", ""))
    x, out, i = x0, [], 0
    tilt = (-3, 2, -2, 3, -4, 3, -3, 2, -2, 3, 4)
    for j, ch in enumerate(text_):
        t = i / (n - 1)
        cap = c0 * (c1 / c0) ** (t ** p)
        if ch == " ":
            x += cap * .20
            continue
        f = ImageFont.truetype(FONT, 1000)
        b = f.getbbox(ch, anchor="ls")
        q = cap / -b[1]
        out.append([ch, cap, x, base - rise * t, tilt[i % 11], WHT if j < split else SUN])
        x += (b[2] - b[0]) * q + cap * gap
        i += 1
    return out, x


def logo_art(w=1500):
    sp, x = growing("ZERO TO CRAZY", w, 112, 330, 0, base=440, gap=.05)
    k = (w - 120) / (x - 60)
    sp = [[c, h * k, 60 + (X - 60) * k, 470 * k + (0 if i < 0 else 0), a, col] for i, (c, h, X, b, a, col) in enumerate(sp)]
    H_ = int(640 * k)
    a = letters((w, H_), sp)
    ys, xs = np.where(a[..., 3] > .02)
    return a[max(0, ys.min() - 6):ys.max() + 6, max(0, xs.min() - 6):xs.max() + 6]


def bright(w, h, cx, cy, n=13, c0=(.16, .62, 1.0), c1=(.05, .27, .86), dots=True, cell=46):
    """comic ground: rays and halftone dots"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((x - cx), (y - cy) * 1.25) / (max(w, h) * .62)
    t = np.clip(d, 0, 1)[..., None]
    o = np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t
    r = np.clip(np.sin(np.arctan2(y - cy, x - cx) * n) * 14 + .5, 0, 1)
    o = o * (1 + .13 * r * np.clip(d * 3, 0, 1))[..., None]
    if dots:
        u, v = (x + y) / 1.4142, (x - y) / 1.4142
        q = np.hypot((u % cell) - cell / 2, (v % cell) - cell / 2)
        R_ = cell * .46 * np.clip((d - .35) / .65, 0, 1)
        o = o * (1 - .20 * np.clip(R_ - q + .5, 0, 1))[..., None]
    return np.clip(o, 0, 1).astype(np.float32)


def half(a):
    """2x picture with transparency -> clean 1x"""
    q = cv2.resize(np.dstack([a[..., :3] * a[..., 3:], a[..., 3]]), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    return np.dstack([np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1), q[..., 3]])


def s_tag(t="$ ?"):
    """the price tag with its string, cut free"""
    q = [Image.new("RGB", (1100, 900), c) for c in ((0, 0, 0), (255, 255, 255))]
    for im in q:
        tag(im, (330, 470), 640, -10, (250, 60), t)
    a, b = arr(q[0]), arr(q[1])
    m = np.clip(1 - (b - a).max(-1), 0, 1)
    m = np.where(m > .92, 1, 0).astype(np.float32)
    return trim(a, tidy(m, 2))


def logo():
    a = logo_art(4200)
    a = half(a)
    Image.fromarray((a * 255 + .5).clip(0, 255).astype(np.uint8), "RGBA").save(OUT + "logo.png")


def zero(n, crown=True):
    """the big yellow zero that wears the real crown"""
    a = letters((n * 2, n * 2), [["0", n * 1.14, n * .52, n * 1.62, -4, SUN]], .9)
    ys, xs = np.where(a[..., 3] > .02)
    return half(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1])


def avatar(kind="zero", name="avatar.png"):
    n = 1600
    o = bright(n, n, n * .5, n * .55, cell=60)
    if kind == "zero":
        z = zero(n)
        stick(o, z, n * .5, n * .585, .45, (16, 30))
        c, m = s_crown()
        stick(o, sticker(c, m, 560, -13, .022), n * .56, n * .262, .45, (10, 22))
    else:
        c, m = s_toilet()
        stick(o, sticker(c, m, 800, 4, .02), n * .5, n * .66, .45, (16, 30))
        c, m = s_crown()
        stick(o, sticker(c, m, 520, -12, .02), n * .50, n * .255, .45, (10, 22))
    pil(sharp(o, 1.6, .3)).resize((800, 800), Image.LANCZOS).save(OUT + name)


def watermark():
    a = Image.open(OUT + "avatar.png").convert("RGB").resize((600, 600), Image.LANCZOS)
    y, x = np.mgrid[0:600, 0:600].astype(np.float32)
    d = np.hypot(x - 299.5, y - 299.5)
    o = over(arr(a), np.ones((600, 600, 3), np.float32), np.clip(d - 270, 0, 1))
    Image.fromarray((np.dstack([o, np.clip(296 - d, 0, 1)]) * 255 + .5).clip(0, 255).astype(np.uint8), "RGBA").resize((150, 150), Image.LANCZOS).save(OUT + "watermark.png")


def banner():
    o = bright(W, H, W / 2, 740)
    P = {k: f() for k, f in dict(toilet=s_toilet, crown=s_crown, cash=s_cash, bill=s_bill, tower=s_tower, skull=s_skull, hdd=s_hdd, hand=s_hand, tag=s_tag).items()}
    for x, y, w, a in ((210, 215, 380, 24), (640, 130, 330, -14), (1080, 260, 270, -28), (1500, 140, 330, 12), (1960, 270, 290, 20), (2370, 190, 400, -20), (60, 545, 260, -30), (930, 580, 190, 16), (1205, 545, 170, -20), (1480, 545, 150, 24),
                       (2110, 560, 210, -16), (130, 1010, 300, 16), (190, 1330, 380, -18), (880, 1120, 260, 20), (1010, 1360, 350, 8), (1370, 1090, 240, -22), (1560, 1310, 340, -14), (1840, 1080, 250, 14), (2430, 1330, 400, 18), (2450, 1010, 240, -24)):
        stick(o, sticker(*P["bill"], w, a), x, y, .35)
    stick(o, sticker(*P["hand"], 460, 6), 560, 1200)
    stick(o, sticker(*P["hdd"], 430, -8), 2030, 1215)
    stick(o, sticker(*P["cash"], 400, -7), 270, 755)
    stick(o, sticker(*P["skull"], 480, 5), 2300, 745)
    stick(o, sticker(*P["toilet"], 262, -4), 656, 752)
    stick(o, sticker(*P["crown"], 178, -12), 640, 598)
    stick(o, sticker(*P["tower"], 262, 4), 1922, 700)
    stick(o, sticker(*P["tag"], 215, 0, .03), 1950, 800)
    # two notes fly past close to the lens
    for x, y, w, a in ((60, 60, 900, -28), (2560, 1440, 760, -30)):
        q = sticker(*P["bill"], w, a, .0)
        q = np.pad(q, ((60, 60), (60, 60), (0, 0)))
        k = blur(np.dstack([q[..., :3] * q[..., 3:], q[..., 3]]), 14)
        stick(o, np.dstack([np.clip(k[..., :3] / np.maximum(k[..., 3:], 1e-3), 0, 1), k[..., 3]]), x, y, .2)
    a = half(logo_art(2 * 1010))
    stick(o, a, 1290, 742, .45, (12, 24))
    pil(sharp(np.clip(o, 0, 1), 1.4, .3)).save(OUT + "banner.jpg", quality=95, subsampling=0)


if __name__ == "__main__" and not {"parts", "lt"} & set(sys.argv):
    os.makedirs(OUT, exist_ok=True)
    for q in sys.argv[1:] or ("logo", "avatar", "avatar2", "watermark", "banner"):
        dict(logo=logo, avatar=avatar, avatar2=lambda: avatar("toilet", "avatar_2.png"), watermark=watermark, banner=banner)[q]()
        print(q)

if __name__ == "__main__" and "lt" in sys.argv:
    a = logo_art()
    print(a.shape)
    o = np.zeros((a.shape[0] + 60, a.shape[1] + 60, 3), np.float32) + np.array([.10, .45, .95], np.float32)
    stick(o, a, o.shape[1] / 2, o.shape[0] / 2)
    pil(o).save("/tmp/claude-0/s/058532008501/scratchpad/k.jpg", quality=92)

if __name__ == "__main__" and "parts" in sys.argv:
    S = "/tmp/claude-0/s/058532008501/scratchpad/"
    o = np.zeros((1000, 1500, 3), np.float32) + np.array([.10, .45, .95], np.float32)
    for i, f in enumerate((s_toilet, s_crown, s_cash, s_bill, s_tower, s_skull, s_hdd, s_hand)):
        c, m = f()
        w = min(330, int(420 * c.shape[1] / c.shape[0]))
        stick(o, sticker(c, m, w), 190 + i % 4 * 370, 250 + i // 4 * 500)
    pil(o).save(S + "k.jpg", quality=92)
