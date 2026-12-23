"""edited photos that several covers share"""
from kit import *

def enter():
    """finger over the Enter key: the key is painted red, everything else goes darker and cooler"""
    a = denoise(load('enter'), 4); h, w = a.shape[:2]
    m = np.full((h, w), 2, np.uint8); f = poly(a.shape, [(778, 0), (1024, 0), (1024, 250), (800, 345), (690, 440), (600, 492), (500, 495), (440, 440), (440, 380), (520, 262), (590, 190), (668, 110), (715, 55)])
    core = cv2.erode(f, np.ones((25, 25))); m[f > .5] = 3; m[core > .5] = 1; m[cv2.dilate(f, np.ones((25, 25))) < .5] = 0
    fin = cut(a, mask=m); fin = np.clip(fin, 0, 1)
    key = poly(a.shape, [(262, 516), (300, 508), (610, 455), (636, 470), (672, 560), (668, 578), (326, 680), (308, 672)], 2) * (1 - fin)
    l = lum(a); k = np.clip((l - .22) / .5, 0, 1)
    red = ramp(k, [(0, (45, 0, 0)), (.35, (170, 6, 8)), (.65, (238, 24, 20)), (.85, (255, 96, 74)), (1, (255, 225, 210))])
    bg = grade(a, -.55, .55, .45, -.04); fg = grade(a, .02, .35, 1.12, .02)
    o = over(bg, fg, fin); o = over(o, red, key)
    glow = blur(key, 45)[..., None] * np.array([1, .07, .03], np.float32) * .55
    o = add(o, glow * (.35 + .65 * (1 - key[..., None])) * np.where(fin[..., None] > .5, .8, 1))
    return o, fin, key

GOLD = [(0, (22, 10, 2)), (.22, (92, 48, 8)), (.45, (176, 112, 22)), (.66, (228, 172, 52)), (.82, (255, 218, 112)), (.93, (255, 243, 190)), (1, (255, 253, 240))]
def gold_toilet():
    """a real toilet; the white ceramic and the pipe are recoloured to polished gold, the room goes dark"""
    a = denoise(load('toilet'), 3); h, w = a.shape[:2]
    c = 313; mir = a.copy(); k = np.arange(c, 2 * c); mir[:, k] = a[:, 2 * c - 1 - k]                                     # the seat is broken on the right: take the left side, mirrored
    sm = np.clip((np.arange(w) - c) / 16 + .5, 0, 1)[None, :] * poly(a.shape, [(c - 12, 432), (560, 432), (560, 960), (c - 12, 960)], 6); a = over(a, mir, sm.astype(np.float32))
    M = poly(a.shape, [(112, 363), (530, 363), (533, 440), (541, 560), (547, 650), (536, 720), (502, 800), (448, 868), (398, 905), (362, 942), (264, 942), (228, 905), (178, 868), (124, 800), (90, 720), (79, 650), (85, 560), (99, 440)], 1.2)
    pipe = poly(a.shape, [(262, 62), (290, 52), (365, 70), (372, 112), (420, 105), (415, 75), (455, 60), (492, 80), (490, 130), (478, 178), (440, 172), (425, 155), (372, 165), (345, 175), (345, 370), (358, 415), (272, 415), (285, 370), (290, 205), (240, 195), (165, 186), (165, 164), (240, 158), (285, 150)])
    mp = np.zeros((h, w), np.uint8); mp[cv2.dilate(pipe, np.ones((11, 11))) > .5] = 2; mp[pipe > .5] = 3; mp[cv2.erode(pipe, np.ones((7, 7))) > .5] = 1
    mp = np.clip((blur(cut(a, mask=mp), 3.2) - .56) * 3.2 + .5, 0, 1); M = np.clip(M + mp, 0, 1)
    l = np.where(mp > .5, lum(a), blur(lum(a), 1.6)); d = l - blur(l, 26); y, x = yx(h, w)
    sheen = .11 * np.sin(x * 9 + 1.6 * np.sin(y * 7 + l * 9)) + .07 * np.sin(y * 21 + 3 * np.sin(x * 5) + l * 14)          # soft room reflections in the metal
    g = np.clip((l - .30) / .70, 0, 1) ** 2.3 * .72 + d * 2.3 + sheen * blur(1 - mp, 2) + .06
    k = blur(mp, 2.5); g = g * (1 - k) + np.clip((l - .1) * 1.05, 0, 1) * k
    gold = ramp(np.clip(g, 0, 1), GOLD); gold = add(gold, np.clip(l - .955, 0, 1)[..., None] * 9)
    gold = np.clip(gold + np.random.default_rng(1).normal(0, .008, (h, w, 1)), 0, 1).astype(np.float32)
    room = grade(a, -1.25, .5, .55, -.05); room = room * (1 - .55 * blur(np.roll(M, 14, 0), 22))[..., None]
    room = add(room, blur(M, 60)[..., None] * np.array([.30, .19, .04], np.float32))
    return over(room, gold, M), M

def empty_frame():
    """a real gilded frame: the picture inside is gone, only torn edges of the canvas (Rembrandt's stolen seascape, public domain) are left"""
    a = denoise(load('frame'), 4); h, w = a.shape[:2]
    out = [(97, 85), (110, 45), (160, 35), (300, 42), (445, 45), (590, 35), (740, 38), (785, 50), (790, 100), (772, 190), (782, 255), (770, 380), (765, 480), (772, 520), (762, 600), (768, 660), (745, 700), (700, 703), (590, 698), (440, 695), (300, 700), (180, 700), (125, 690), (115, 650), (125, 590), (118, 490), (112, 380), (108, 250), (112, 190), (97, 120)]
    m = np.zeros((h, w), np.uint8); f = poly(a.shape, out); m[cv2.dilate(f, np.ones((23, 23))) > .5] = 2; m[f > .5] = 3; m[cv2.erode(f, np.ones((45, 45))) > .5] = 1
    F = np.clip(blur(cv2.erode(cut(a, mask=m, it=8), np.ones((3, 3))), .8), 0, 1); hole = poly(a.shape, [(218, 143), (670, 145), (668, 591), (222, 591)], .8)
    return a, F * (1 - hole), hole

def frame_wall(w=1390, x=1090, y=45, bg=(.34, .035, .06)):
    """the empty frame hanging on a dark red museum wall under one lamp, on a W x H canvas; w = width of the frame photo part on the canvas"""
    a, F, hole = empty_frame(); s = w / 720; ox, oy = x - 90 * s, y - 30 * s
    T = np.array([[s, 0, ox], [0, s, oy]], np.float32); wp = lambda q, f=cv2.INTER_CUBIC: cv2.warpAffine(q, T, (W, H), flags=f)
    fr = sharp(grade(clarity(wp(a), 60, .5), .55, .55, 1.35, .05), 3, .7); Fm, Hm = wp(F).clip(0, 1), wp(hole).clip(0, 1)
    wall = cv2.resize(load('frame')[60:700, 830:1010], (W, H), interpolation=cv2.INTER_CUBIC); g = lum(wall); g = g / blur(g, 90)      # real plaster
    n = np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32); g = g * (1 + .035 * blur(n, 1.5) * 4 + .05 * blur(n, 12) * 20)
    yy, xx = yx(H, W); cx, cy = (x + w * .47) / W, (y + w * .45) / H
    lamp = np.exp(-(((xx - cx) * 1.35) ** 2 + ((yy - cy + .06) * .95) ** 2) / .16) * 1.55 + .13
    base = np.array(bg, np.float32) * g[..., None]; o = base * lamp[..., None]
    sh = blur(np.roll(np.maximum(Fm, Hm * 0), (34, 16), (0, 1)), 24); o = o * (1 - .85 * sh)[..., None]                              # shadow of the frame
    inn = base * (lamp * 1.28)[..., None] + np.array([.035, .012, .012], np.float32)                                                    # cleaner paint where the picture used to hang
    sh2 = blur(1 - np.roll(Hm, (30, 14), (0, 1)), 16); inn = inn * (1 - .8 * sh2 * Hm)[..., None]
    o = over(o, inn, Hm)
    o = over(o, fr * (.55 + .62 * np.clip(lamp / 1.6, 0, 1))[..., None], Fm)
    return np.clip(o, 0, 1), Hm, (T, s)

def torn_canvas(o, Hm, geo):
    """what the knife left: strips of the seascape along the inner edge of the frame"""
    T, s = geo; st = load(R + 'assets/pd/storm.jpg'); h, w = 448, 452
    pic = cv2.resize(st[90:90 + 950], (w, h), interpolation=cv2.INTER_AREA); pic = grade(pic, .35, .3, 1.2)
    g = np.random.default_rng(11); m = np.zeros((h, w), np.float32); Y, X = np.mgrid[0:h, 0:w]
    def rag(n, lo, hi, k):                                                       # ragged cutting line, long straight cuts with small frays
        q = np.interp(np.arange(n), np.linspace(0, n, k), g.uniform(lo, hi, k)); return q + np.interp(np.arange(n), np.arange(0, n + 5, 5), g.normal(0, 1.3, len(np.arange(0, n + 5, 5))))
    t, b, l, r = rag(w, 9, 24, 7), rag(w, 14, 40, 6), rag(h, 8, 22, 7), rag(h, 10, 30, 6)
    m = ((Y < t[X]) | (Y > h - b[X]) | (X < l[Y]) | (X > w - r[Y])).astype(np.float32)
    P2 = np.zeros((768, 1024, 3), np.float32); M2 = np.zeros((768, 1024), np.float32); P2[143:143 + h, 219:219 + w] = pic; M2[143:143 + h, 219:219 + w] = m
    wp = lambda q: cv2.warpAffine(q, T, (W, H), flags=cv2.INTER_CUBIC); mm = blur(wp(M2), 1.2).clip(0, 1) * Hm; pp = wp(P2)
    sh = blur(np.roll(mm, (14, 10), (0, 1)), 9) * Hm; o = o * (1 - .6 * sh * (1 - mm))[..., None]
    edge = np.clip(mm - np.roll(mm, (5, 4), (0, 1)), 0, 1) + np.clip(mm - np.roll(mm, (-5, -4), (0, 1)), 0, 1)
    pp = np.clip(pp + edge[..., None] * np.array([.55, .5, .4]), 0, 1)
    return over(o, pp, mm)

def landfill(x=0, y=165, w=1024, hd=(2080, 1120, 430, 20), light=1):
    """a real landfill with its bulldozer; a real hard drive is laid into the rubbish"""
    a = load('landfill')
    bm = np.clip(poly(a.shape, [(410, 228), (482, 224), (484, 246), (412, 250)], 2) + poly(a.shape, [(340, 366), (376, 366), (376, 388), (340, 388)], 2) + poly(a.shape, [(206, 374), (260, 374), (260, 396), (206, 396)], 2), 0, 1)   # brand names off
    a = over(a, cv2.inpaint((a * 255).astype(np.uint8), (bm > .3).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA).astype(np.float32) / 255 + np.random.default_rng(2).normal(0, .02, a.shape).astype(np.float32), bm)
    o = crop(a, x, y, w, (W, H)); o = sharp(clarity(o, 50, .45), 3, .9)
    if hd:
        q = load('hddcut'); h, ww = q.shape[:2]; m0 = np.full((h, ww), 2, np.uint8); l = q.min(2)
        out = poly(q.shape, [(545, 20), (580, 30), (985, 285), (1005, 300), (965, 400), (550, 850), (480, 925), (430, 915), (195, 745), (185, 705), (0, 555), (20, 530), (70, 500), (290, 310), (470, 100)])
        m0[out > .5] = 3; m0[cv2.erode(out, np.ones((31, 31))) > .5] = 1; m0[cv2.dilate(out, np.ones((25, 25))) < .5] = 0
        M = cut(q, mask=m0); cx, cy, sz, ang = hd; k = sz / ww
        Q = cv2.getRotationMatrix2D((ww / 2, h / 2), ang, k); Q[1] *= .80; Q[0, 2] += cx - ww / 2; Q[1, 2] = Q[1, 2] + cy - h / 2 * .80
        wp = lambda z: cv2.warpAffine(z, Q, (W, H), flags=cv2.INTER_AREA)
        mm = wp(M).clip(0, 1); hq = grade(sharp(wp(q), 2, .8), -.15, .35, 1) * light
        lo = o.copy(); near = blur(lum(o), 2)
        yy, xx = np.mgrid[0:H, 0:W]; g = np.random.default_rng(5); line = cy + sz * .24 + 26 * np.sin(xx / 47) + 18 * np.sin(xx / 19 + 1)
        keep = blur(((yy < line) | (near < .42) & (yy < line + 40)).astype(np.float32), 1.5); mm = mm * keep                                   # its lower corner is under the rubbish
        sh = blur(np.roll(wp(M).clip(0, 1), (22, 10), (0, 1)), 20) * keep; o = o * (1 - .8 * sh)[..., None]
        o = over(o, hq, mm)
    return o

def diving_plane(cx=1720, cy=930, size=1500, ang=8):
    """an airliner with its two contrails, turned so that it points straight down; the sky is refitted to the whole canvas"""
    a = denoise(load('contrail'), 7); h, w = a.shape[:2]; y, x = yx(h, w); l = lum(a)
    sky = (l < np.percentile(l, 72)) & (x < .97); A = lambda u, v: np.stack([np.ones_like(u), u, v, u * v], -1)
    B = A(x, y); co = [np.linalg.lstsq(B[sky], a[..., c][sky], rcond=None)[0] for c in range(3)]; fit = np.stack([B @ q for q in co], -1).astype(np.float32)
    al = np.clip((np.abs(a - fit).max(2) - .07) / .16, 0, 1); al = blur(al, .8)
    band = poly(a.shape, [(215, 640), (470, 0), (655, 0), (655, 60), (420, 650), (400, 820), (200, 820)], 10); al = al * band
    s = size / h; Q = cv2.getRotationMatrix2D((290, 740), ang, s); Q[0, 2] += cx - 290; Q[1, 2] += cy - 740
    wp = lambda q: cv2.warpAffine(q, Q, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    return wp(a), wp(al).clip(0, 1)

if __name__ == '__main__':
    import sys
    t, M = gold_toilet(); f, Hm, geo = frame_wall(); f = torn_canvas(f, Hm, geo); g = landfill(); p, al = diving_plane()
    sky = np.zeros((H, W, 3), np.float32) + [.05, .2, .5]
    r = lambda q: cv2.resize(q.astype(np.float32), (1280, 720), interpolation=cv2.INTER_AREA)
    pil(np.vstack([np.hstack([r(f), r(g)]), np.hstack([r(over(sky, p, al)), cv2.resize(np.pad(t, ((0, 0), (560, 560), (0, 0))), (1280, 720), interpolation=cv2.INTER_AREA)])])).save('/tmp/claude-0/s/058532008501/scratchpad/cov/t2.jpg')
