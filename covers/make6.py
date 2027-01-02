"""covers of video 6 without words: a) three parts, b) the last rhinos, c) the ring with a piece of wood. python3 covers/make6.py a b c"""
import sys
from kit import *


def logpiece():
    """the cut tree slice of the stump photo with its bark -> (rgb, mask), 460x460 source pixels"""
    a = load('stump')
    D = [(35, 400), (60, 300), (110, 200), (200, 110), (330, 45), (440, 32), (560, 58), (660, 112), (735, 190), (780, 260), (800, 330), (790, 450), (770, 560), (745, 650), (680, 722), (600, 772), (500, 808), (400, 812), (300, 772), (200, 712), (120, 645), (70, 565), (40, 470)]
    p = np.array(D, float) / .954 / 2 + [320, 230]
    m0 = poly(a.shape, p); er = cv2.erode(m0, np.ones((13, 13))); di = cv2.dilate(m0, np.ones((9, 9)))
    h = np.zeros(a.shape[:2], np.uint8); h[di > .5] = 2; h[m0 > .5] = 3; h[er > .5] = 1
    m = cut(a, mask=h); _, l, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8)); k = 1 + np.argmax(st[1:, 4])
    m = m * (cv2.dilate((l == k).astype(np.uint8), np.ones((3, 3))) > 0)
    top = cv2.erode(m0, np.ones((5, 5))); yy = np.arange(a.shape[0])[:, None]; top = blur(top * (yy < 430), 1)          # thin bark rim at the far side
    m = np.maximum(m, top)
    return a[230:690, 320:780], m[230:690, 320:780]


def place(c, m, size, M):
    f = dict(flags=cv2.INTER_LANCZOS4, borderValue=0)
    return np.clip(cv2.warpAffine(c, M, size, **f), 0, 1), np.clip(cv2.warpAffine(m, M, size, flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)


def turn(cx, cy, s, ang, sx=1., sy=1., c0=(230, 230)):
    """source point c0 -> (cx, cy), scaled, turned by ang degrees (clockwise on the picture)"""
    t = np.radians(ang); R_ = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) @ np.diag([s * sx, s * sy])
    return np.c_[R_, np.array([cx, cy]) - R_ @ np.array(c0)]


def glint(shape, x, y, r, k=1.):
    """four-pointed sparkle"""
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32); dx, dy = np.abs(xx - x) / r, np.abs(yy - y) / r
    f = np.exp(-(dx * 2.2 + dy * 60)) + np.exp(-(dy * 2.2 + dx * 60)) + .9 * np.exp(-(np.hypot(dx, dy) * 7) ** 2) + .25 * np.exp(-(np.hypot(dx, dy) * 2.4) ** 2)
    return np.clip(f * k, 0, 1)[..., None]


def c(n='v6_c'):
    """an engagement ring; where the diamond should be sits a slice of a tree"""
    a = load('solitaire'); x0, y0, w = 120, 96, 880; z = W / w
    bg = denoise(crop(a, x0, y0, w, (W, H)), 3); orig = bg.copy()
    P_ = lambda x, y: ((x - x0) * z, (y - y0) * z); G = lambda p: P_(480 + p[0] / 3, 220 + p[1] / 3)       # G: points read off the 3x detail of the stone
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = P_(697, 386); s = z * .72
    L, m = logpiece(); L = sharp(clarity(denoise(L, 3), 24, .45), 1.1, .7); l = lum(L)[..., None]
    L = np.clip(L, 0, 1); L = L * (1 - .20 * np.clip((l - .62) / .3, 0, 1)) + .10 * np.clip((.45 - l) / .3, 0, 1) * np.array([1., .72, .5], np.float32); L = grade(L, 0, .22, 1.22, .04)
    lc, lm = place(L, m, (W, H), turn(cx, cy, s, 62))
    q = np.clip(((y - cy) * .85 + (x - cx) * .15) / (s * 230), -1, 1); lc = np.clip(lc * (1.06 - .24 * q)[..., None], 0, 1)
    # the stone and its mirror image go: the table as it is further to the right
    col = blur(np.repeat(bg[:, -260:-60].mean(1, keepdims=True), W, 1), 12)
    gone = poly(bg.shape, [G(p) for p in [(300, 330), (400, 290), (850, 190), (1000, 160), (1010, 800), (960, 1000), (980, 1500), (190, 1500), (225, 1060), (372, 985), (385, 930), (290, 850), (235, 760), (225, 420)]], 9)
    base = bg * (1 - gone[..., None]) + col * gone[..., None]
    # mirror image of the wood in the black table
    bot = np.where((lm > .5).any(1))[0].max() - 30; sh = int(round(2 * bot - (H - 1)))
    rc, rm = np.roll(lc[::-1], sh, 0), np.roll(lm[::-1], sh, 0); k = np.clip(1 - (y - bot) / 330, 0, 1) * (y > bot - 40) * .38
    out = over(base, blur(rc, 4), blur(rm, 4) * k)
    ds = blur(np.roll(np.roll(lm, 30, 0), -30, 1), 26); out = out * (1 - .6 * ds * (1 - lm))[..., None]
    # cold room, warm wood
    lo = lum(out)[..., None]; room = lum(col)[..., None]; met = blur(np.clip((np.abs(lo - room) - .03) * 9, 0, 1), 7)[..., None] * np.clip((bot + 20 - y) / 60, .25, 1)[..., None]
    cold = np.clip((lo * .85) * np.array([.42, .86, 1.62], np.float32), 0, 1); met_c = np.clip((lo * (1.28 - .2 * lo) - .03) * np.array([.95, 1., 1.09], np.float32), 0, 1)
    out = cold * (1 - met) + met_c * met
    gl = np.exp(-(((x - cx) / 900) ** 2 + ((y - cy + 60) / 620) ** 2)); out = add(out, gl[..., None] * np.array([.05, .16, .34], np.float32) * (1 - np.clip(y - bot, 0, 300) / 420)[..., None])
    out = over(out, lc, lm)
    # the prongs grip the wood
    def prong(pts, dx, dy, ang=0, sc=1.):
        u = np.array([G(p) for p in pts]); c0 = u.mean(0); mk = poly(bg.shape, u, 1.6); M = turn(c0[0] + dx, c0[1] + dy, sc, ang, c0=c0)
        pc, pm = place(grade(orig, .22, .1, .25) * np.array([.95, 1., 1.09], np.float32), mk, (W, H), M); sd = blur(np.roll(np.roll(pm, 14, 0), 8, 1), 10)
        return pc, pm, sd
    for pts, dx, dy, an, sc in [([(205, 290), (250, 262), (395, 312), (350, 345), (345, 402), (300, 405), (225, 385), (195, 330)], 40, -52, 8, 1.25),
                                ([(690, 176), (760, 142), (880, 140), (936, 186), (936, 276), (908, 284), (900, 236), (858, 238), (822, 190), (760, 200)], 18, -104, 0, 1.25),
                                ([(905, 742), (930, 716), (959, 740), (957, 802), (880, 852), (868, 822), (922, 800)], 52, 0, 6, 1.35)]:
        pc, pm, sd = prong(pts, dx, dy, an, sc); out = out * (1 - .55 * sd * lm * (1 - pm))[..., None]; out = over(out, pc, pm)
    out = add(out, glint(out.shape, cx + s * 138, cy - s * 168, 300, 1.) * np.array([1., .97, .9], np.float32)); out = add(out, glint(out.shape, *P_(276, 352), 150, .75))
    return vign(out, .6, .5, .95, .35), (cx, cy, s)


def b(n='v6_b'):
    """the last two northern white rhinos: one face out of the dark and the number"""
    a = load('rhino'); out = np.zeros((H, W, 3), np.float32); z = 2.02; y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    f = np.clip(cv2.warpAffine(a, np.float32([[z, 0, 905], [0, z, -215]]), (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT), 0, 1)
    f = sharp(clarity(denoise(f, 3), 70, .35), 2.0, .5); f = grade(f, .55, .2, .9)
    cx, cy = 905 + 400 * z, 760; d = np.hypot((x - cx) / 860, (y - cy) / 1100); k = np.clip(1.32 - d ** 2.6, 0, 1)[..., None]
    l = lum(f)[..., None]; side = np.clip((x - cx) / 900 + .5, 0, 1)[..., None]
    f = f * (np.array([.80, .98, 1.22], np.float32) * (1 - side) + np.array([1.16, 1.0, .82], np.float32) * side); f = np.clip(f, 0, 1)
    f = f / (1 + .25 * np.clip(f - .6, 0, 1) / .4)
    bg = np.exp(-(((x - 900) / 1300) ** 2 + ((y - 720) / 900) ** 2))[..., None] * np.array([.05, .17, .26], np.float32) + np.array([.006, .012, .02], np.float32)
    return bg * (1 - k) + f * k


def a3():
    r = load('rhino'); p1 = crop(r, 84, 78, 560, (PW, PH)); p1 = sharp(clarity(denoise(p1, 3), 50, .4), 2, .55); p1 = vign(np.clip(grade(p1, .62, .25, 1.) * np.array([1.05, 1., .96], np.float32), 0, 1), .5, .55, .95, .5)
    g = load('solitaire'); p2 = denoise(crop(g, 545, 178, 290, (PW, PH)), 3); l = lum(p2)[..., None]; y, x = np.mgrid[0:PH, 0:PW].astype(np.float32)
    q = lambda u, v: ((u - 545) * PW / 290, (v - 178) * PW / 290); G = lambda p: q(480 + p[0] / 3, 220 + p[1] / 3)
    st = poly(p2.shape, [G(p) for p in [(300, 400), (345, 405), (400, 318), (530, 262), (820, 196), (860, 242), (898, 240), (912, 290), (918, 725), (905, 745), (905, 790), (860, 822), (620, 880), (385, 938), (380, 890), (318, 866)]], 3)[..., None]
    rf = poly(p2.shape, [G(p) for p in [(400, 960), (870, 860), (900, 1000), (880, 1420), (300, 1420), (380, 1100)]], 26)[..., None]
    fire = ramp(np.clip(l[..., 0] * 1.25 + .06, 0, 1), [(0, (34, 4, 0)), (.18, (120, 24, 0)), (.42, (232, 84, 4)), (.66, (255, 150, 26)), (.86, (255, 212, 120)), (1, (255, 250, 232))])
    room = l * np.array([.60, .78, 1.05], np.float32); hl = np.clip((l - .5) / .3, 0, 1); room = room * (1 - hl) + l * hl
    c0 = G((610, 560)); gl = np.exp(-(((x - c0[0]) / 470) ** 2 + ((y - c0[1]) / 520) ** 2))[..., None]
    p2 = room * (1 - st) + fire * st; p2 = p2 * (1 - rf * .8) + fire * rf * .8 * .55; p2 = add(p2, gl * (1 - st) * np.array([.36, .12, .01], np.float32)); p2 = add(p2, glint(p2.shape, *G((842, 225)), 210, .9))
    # third part: a thing nobody is allowed to see yet
    L, m = logpiece(); cv = np.zeros((PH, PW, 3), np.float32); yy = np.exp(-(((x - 420) / 520) ** 2 + ((y - 560) / 620) ** 2))[..., None]; cv = cv + yy * np.array([.30, .05, .42], np.float32) + np.array([.03, .005, .06], np.float32)
    lc, lm = place(np.clip(L * 1.12, 0, 1), m, (PW, PH), turn(420, 545, 1.72, 14)); cv = cv * (1 - .6 * blur(np.roll(lm, 50, 0), 40))[..., None]; cv = over(cv, lc, lm)
    n = 84; t = cv2.resize(cv, (PW // n, round(PH / n)), interpolation=cv2.INTER_AREA); p3 = cv2.resize(t, (PW, PH), interpolation=cv2.INTER_NEAREST)
    mk = blur((np.hypot(x - 420, (y - 545)) < 520).astype(np.float32), 2); p3 = grade(p3, .25, .2, 1.35)
    return [p1, p2, p3]


def put(im, n):
    save(im, n); os.makedirs(R + 'covers/no_text', exist_ok=True); im.resize((1280, 720), Image.LANCZOS).save(R + f'covers/no_text/{n}.jpg', quality=93, subsampling=0)


if __name__ == '__main__':
    for k in sys.argv[1:] or 'abc':
        if k == 'c': put(pil(c()[0]), 'v6_c')
        if k == 'b':
            im = pil(b()); text(im, (545, 735), '2', 1330, grad=((255, 232, 60), (255, 150, 0)), anchor='mm', ew=34); put(im, 'v6_b')
        if k == 'a':
            im = three(a3(), 'v6_a', labels=[('2', 1185, (255, 255, 255)), ('1', 1185, (255, 255, 255)), ('?', 1185, (255, 226, 40))], size=420); put(im, 'v6_a')
