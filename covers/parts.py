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

# ---- video 5
def terms(w=620, h=1000, big=True):
    """the page on the phone: a wall of small print, one ticked box and the button"""
    im = Image.new('RGB', (w * 2, h * 2), (250, 251, 253)); d = ImageDraw.Draw(im); g = np.random.default_rng(4); W2, H2 = w * 2, h * 2
    d.text((W2 / 2, 95), 'TERMS & CONDITIONS', font=font(118), fill=(24, 28, 38), anchor='mm'); y = 215
    while y < H2 * .47:
        x = 80; end = W2 - 80 - (g.uniform(100, 500) if g.random() < .22 else 0)
        while x < end:
            n = min(g.uniform(50, 190), end - x); d.rounded_rectangle([x, y, x + n, y + 17], 8, fill=(150, 156, 168)); x += n + 20
        y += 43
    c = int(H2 * .60); d.rounded_rectangle([70, c - 125, 320, c + 125], 40, fill=(22, 170, 76)); d.line([(125, c + 5), (178, c + 62), (268, c - 58)], fill=(255, 255, 255), width=44, joint='curve')
    for q in ((125, c + 5), (268, c - 58)): d.ellipse([q[0] - 22, q[1] - 22, q[0] + 22, q[1] + 22], fill=(255, 255, 255))
    d.text((365, c - 66), 'I HAVE READ', font=font(150), fill=(18, 20, 28), anchor='lm'); d.text((365, c + 84), 'AND AGREE', font=font(150), fill=(18, 20, 28), anchor='lm')
    b = int(H2 * .83); d.rounded_rectangle([70, b - 150, W2 - 70, b + 150], 60, fill=(28, 108, 240)); d.text((W2 / 2, b), 'I AGREE', font=font(220), fill=(255, 255, 255), anchor='mm')
    return arr(im.resize((w, h), Image.LANCZOS))
def screen(a, quad, keep, k=4):
    """puts the page on the screen of a photographed phone; keep = mask of the fingers in front of it"""
    h, w = a.shape[:2]; A = cv2.resize(a, (w * k, h * k), interpolation=cv2.INTER_CUBIC); p = terms(); ph, pw = p.shape[:2]; q = np.float32(quad) * k
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), q)
    if np.linalg.norm(q[1] - q[0]) < pw: p = blur(p, .6)
    s = cv2.warpPerspective(p, M, (w * k, h * k), flags=cv2.INTER_AREA); m = blur(poly(A.shape, q), 2.0) * (1 - cv2.resize(keep, (w * k, h * k), interpolation=cv2.INTER_CUBIC).clip(0, 1))
    y, x = yx(h * k, w * k); s = s * np.array([.985, .985, 1.0], np.float32) * (.90 + .10 * (1 - y))[..., None]
    A = over(np.clip(A, 0, 1), s, m); return np.clip(A, 0, 1)
def phone_a():
    a = denoise(load('phone'), 4); l = lum(a); near = poly(a.shape, [(535, 500), (585, 500), (600, 560), (535, 560)])
    return screen(a, [(437, 132), (654, 138), (560, 533), (342, 505)], blur(((l < .55) & (near > .5)).astype(np.float32), .8))
def phone_b():
    a = denoise(load('phone2'), 4); skin = ((a[..., 0] - a[..., 2] > .20) & (poly(a.shape, [(600, 350), (720, 350), (720, 520), (600, 520)]) > .5)).astype(np.uint8)
    skin = cv2.morphologyEx(cv2.morphologyEx(skin, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); skin = cv2.dilate(skin, np.ones((3, 3), np.uint8))
    return screen(a, [(385, 152.5), (672.5, 191), (613.5, 652.5), (314, 610)], blur(skin.astype(np.float32), .8))
def skull5(size, w, cx, cy):
    """the museum photo of the Piltdown skull: cut from its white page, warm bone colour, one lamp from the left"""
    a = load('skull5'); a = cv2.resize(a, None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA); l = lum(a); bg = (blur(l, 1.2) > .93).astype(np.uint8); n, L, st, _ = cv2.connectedComponentsWithStats(bg)
    e = set(np.unique(np.r_[L[0], L[-1], L[:, 0], L[:, -1]])) - {0}; m = 1 - np.isin(L, [i for i in e if st[i, 4] > 4000]).astype(np.float32)
    m = blur(cv2.erode(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), np.ones((5, 5), np.uint8)), 1.2)
    c = ramp(np.clip(l, 0, 1) ** 1.12, [(0, (14, 8, 5)), (.25, (74, 44, 24)), (.55, (170, 120, 72)), (.8, (226, 190, 138)), (1, (252, 236, 206))])
    tw, th = size; s = w / a.shape[1]; M = np.float32([[s, 0, cx - a.shape[1] * s / 2], [0, s, cy - a.shape[0] * s / 2]]); C = cv2.warpAffine(c, M, size, flags=cv2.INTER_CUBIC); A = cv2.warpAffine(m, M, size, flags=cv2.INTER_LINEAR)
    y, x = yx(th, tw); g = np.exp(-(((x - .45) / .62) ** 2 + ((y - .42) / .42) ** 2)); B = np.array([.055, .05, .06], np.float32) + g[..., None] * np.array([.30, .20, .12], np.float32)
    sh = blur(np.roll(A, (40, 30), (0, 1)), 45); B = B * (1 - .75 * sh[..., None]); lit = 1.12 - .55 * np.clip((x - .35) / .75, 0, 1); return np.clip(over(B, C * lit[..., None], A), 0, 1)
def tag(im, hole, w, ang, top, s='SOLD', seed=3):
    """paper price tag on a string (drawn like real card: grain, soft shade, shadow)"""
    g = np.random.default_rng(seed); h = int(w * .56); n = cv2.resize(g.normal(0, 1, (h // 3, w // 3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); f = blur(g.normal(0, 1, (h, w)).astype(np.float32), 22); f /= abs(f).max()
    y, x = yx(h, w); C = np.array([.955, .905, .80], np.float32) * (1 + n * .012 + f * .035 - .10 * x)[..., None]; k = int(h * .30); P = [(k, 0), (w, 0), (w, h), (k, h), (0, h - k), (0, k)]
    t = pil(np.clip(C, 0, 1)); d = ImageDraw.Draw(t); hx, hy = int(k * .72), h // 2; d.ellipse([hx - 62, hy - 62, hx + 62, hy + 62], fill=(178, 40, 34)); d.rounded_rectangle([k + 40, 46, w - 46, h - 46], 26, outline=(196, 24, 24), width=16)
    d.text(((k + 40 + w - 46) / 2, h / 2 + 6), s, font=font(int(h * .72)), fill=(206, 18, 20), anchor='mm'); m = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(m); dm.polygon(P, fill=255); dm.ellipse([hx - 27, hy - 27, hx + 27, hy + 27], fill=0)
    S = 2 * int(np.hypot(w, h)) + 20; T, A = Image.new('RGB', (S, S)), Image.new('L', (S, S), 0); T.paste(t, (S // 2 - hx, S // 2 - hy)); A.paste(m, (S // 2 - hx, S // 2 - hy)); T, A = T.rotate(ang, Image.BICUBIC), A.rotate(ang, Image.BICUBIC); o = (hole[0] - S // 2, hole[1] - S // 2)
    sh = Image.new('L', im.size, 0); sh.paste(A, (o[0] + 26, o[1] + 44), A); im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .62))); im.paste(T, o, A)
    q = np.linspace(0, 1, 90); a, b = np.array(top, float), np.array(hole, float)
    for off, bend in ((-11, -26), (11, 20)):                                       # two threads of the string
        c = a + (b - a) * q[:, None] + np.c_[off * (1 - q) + np.sin(q * np.pi) * bend, 0 * q]; L = Image.new('L', im.size, 0); ImageDraw.Draw(L).line([tuple(p) for p in c], fill=255, width=11, joint='curve')
        s2 = Image.new('L', im.size, 0); s2.paste(L, (9, 14)); im.paste((0, 0, 0), (0, 0), s2.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * .6))); im.paste((226, 206, 168), (0, 0), L)
        tw = np.zeros((im.height, im.width), np.float32); [cv2.line(tw, (int(c[i][0]) - 5, int(c[i][1]) + 4), (int(c[i][0]) + 5, int(c[i][1]) - 4), 1, 2, cv2.LINE_AA) for i in range(0, 90, 2)]; im.paste((140, 112, 72), (0, 0), pil(np.repeat((tw * np.asarray(L, np.float32) / 255)[..., None], 3, 2)).convert('L'))
def moresky(a, boxes, size, s, seed=7, n=90):
    """more of the same sky: patches of the photo's own clear sky (boxes in source px), flipped and laid over each other with cloudy soft edges"""
    g = np.random.default_rng(seed); w, h = size; mean = np.mean([a[y0:y1, x0:x1].mean((0, 1)) for x0, y0, x1, y1 in boxes], 0).astype(np.float32); N = np.full((h, w), .05, np.float32); S = np.ones((h, w, 3), np.float32) * mean * .05
    gx, gy = np.meshgrid(np.linspace(-120, w - 200, 11), np.linspace(-120, h - 160, 9)); P = np.c_[gx.ravel(), gy.ravel()]; g.shuffle(P)
    for i, (px, py) in enumerate(P[:n]):
        x0, y0, x1, y1 = boxes[i % len(boxes)]; p = a[y0:y1, x0:x1]; p = p[:, ::-1] if g.random() < .5 else p; k = s * g.uniform(1.0, 1.5); p = cv2.resize(p, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); p = p + (mean - blur(p, 160)) * .8
        ph, pw = p.shape[:2]; y, x = yx(ph, pw); f = np.clip(np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)) / .32, 0, 1); f = f * f * (3 - 2 * f); r = blur(g.normal(0, 1, (ph, pw)).astype(np.float32), 34); r /= r.std() + 1e-6; m = f * np.exp(1.1 * np.clip(r, -2, 2))
        X, Y = int(px + g.uniform(-60, 60)), int(py + g.uniform(-60, 60)); u0, v0, u1, v1 = max(0, X), max(0, Y), min(w, X + pw), min(h, Y + ph)
        if u1 <= u0 or v1 <= v0: continue
        q = (slice(v0 - Y, v1 - Y), slice(u0 - X, u1 - X)); S[v0:v1, u0:u1] += p[q] * (m[q] ** 2)[..., None]; N[v0:v1, u0:u1] += m[q] ** 2
    return np.clip(S / N[..., None], 0, 1)
