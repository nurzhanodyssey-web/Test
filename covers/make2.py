"""python3 covers/make2.py [names]: the covers without words (numbers and signs only) -> covers/no_text/<name>.jpg, 1280x720.
Real photos; the arrows, rings, tags, silhouettes and the wooden nose are drawn on top."""
import sys
import parts
from make import *
RED2 = (236, 28, 28)
def out(im, n):
    im = im.resize((1280, 720), Image.LANCZOS); os.makedirs(R + 'covers/no_text', exist_ok=True); im.save(R + f'covers/no_text/{n}.jpg', quality=94, subsampling=0); print(n, os.path.getsize(R + f'covers/no_text/{n}.jpg') // 1024, 'KB')
def stack(im, x, y, a, z, big=330, maxw=750, fill=WHITE, anchor='m', zmax=250):
    """a price in two lines: the first digits large, all the zeros below"""
    s = min(zmax, int(100 * maxw / font(100).getlength(z))); text(im, (x, y), a, big, fill, anchor=anchor + 's', ew=18); text(im, (x, y + int(s * .95) + 34), z, s, fill, anchor=anchor + 's', ew=14)
def panels(ps, n, gap=20):
    w = (W - 2 * gap) / 3; im = Image.new('RGB', (W, H), (255, 255, 255)); c = []
    for k, a in enumerate(ps):
        x0, x1 = round(k * (w + gap)), round(k * (w + gap) + w); im.paste(pil(cv2.resize(a, (x1 - x0, H), interpolation=cv2.INTER_AREA)), (x0, 0)); c.append((x0 + x1) / 2)
    return im, c
def line(im, pts, col, w, edge=(255, 255, 255), ew=12, glow=None, curve=False):
    L, E = Image.new('L', im.size, 0), Image.new('L', im.size, 0); p = [tuple(q) for q in pts]
    for I, k in ((E, w + 2 * ew), (L, w)):
        d = ImageDraw.Draw(I); d.line(p, fill=255, width=k, joint='curve'); [d.ellipse([x - k / 2, y - k / 2, x + k / 2, y + k / 2], fill=255) for x, y in p]
    if glow: a = arr(im); g = blur(np.asarray(E, np.float32) / 255, 40)[..., None] * np.array(glow, np.float32) / 255; im.paste(pil(add(a, g * .9)))
    s = Image.new('L', im.size, 0); s.paste(E, (12, 18)); im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * .7)))
    if ew: im.paste(edge, (0, 0), E)
    im.paste(col, (0, 0), L)
def head(im, tip, ang, s, col, edge=(255, 255, 255), ew=12):
    a = np.radians(ang); u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); t = np.array(tip, float); P = [t, t - u * s + v * s * .62, t - u * s - v * s * .62]
    for c, k in ((edge, ew), (col, 0)):
        I = Image.new('L', im.size, 0); d = ImageDraw.Draw(I); q = [tuple(p) for p in P]; d.polygon(q, fill=255)
        if k: d.line(q + [q[0], q[1]], fill=255, width=2 * k, joint='curve')
        im.paste(c, (0, 0), I)
def person(size, pose):
    """black figure as a mask; pose = falling or standing"""
    k = size / 200; I = Image.new('L', (int(400 * k), int(400 * k)), 0); d = ImageDraw.Draw(I); c = 200
    J = dict(fall=([(0, -52), (0, 0), (4, 34)], [[(-8, -46), (-46, -74), (-62, -112)], [(8, -46), (52, -62), (84, -92)], [(-6, 34), (-40, 58), (-34, 104)], [(10, 34), (42, 66), (78, 82)]], (0, -80)),
             stand=([(0, -52), (0, 0), (0, 34)], [[(-14, -50), (-46, -24), (-70, -56)], [(14, -50), (46, -24), (70, -56)], [(-9, 34), (-18, 78), (-24, 128)], [(9, 34), (18, 78), (24, 128)]], (0, -84)))[pose]
    def seg(p, w):
        p = [((x + c) * k, (y + c) * k) for x, y in p]; d.line(p, fill=255, width=int(w * k), joint='curve'); [d.ellipse([x - w * k / 2, y - w * k / 2, x + w * k / 2, y + w * k / 2], fill=255) for x, y in p]
    seg(J[0], 40); [seg(q, 15 if i < 2 else 19) for i, q in enumerate(J[1])]; x, y = J[2]; r = 19; d.ellipse([(x + c - r) * k, (y + c - r * 1.15) * k, (x + c + r) * k, (y + c + r * 1.15) * k], fill=255); seg([(0, -66), (0, -52)], 14)
    if pose == 'fall': [seg([(x, -88), (x * 1.6 + 6, -122 - q)], 9) for x, q in ((-12, 0), (-4, 10), (5, 6), (13, -4))]
    return I
def figure(im, xy, size, pose, ang=0, col=(10, 12, 20), rim=None):
    m = person(size, pose).rotate(ang, Image.BICUBIC); o = (int(xy[0] - m.width / 2), int(xy[1] - m.height / 2))
    if rim: e = m.filter(ImageFilter.MaxFilter(9)); im.paste(rim, o, e)
    im.paste(col, o, m)
def heart(im, cx, cy, s, col=RED2):
    t = np.linspace(0, 2 * np.pi, 200); x = 16 * np.sin(t) ** 3; y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)); p = [(cx + a * s / 32, cy + b * s / 32) for a, b in zip(x, y)]
    line(im, p + p[:1], col, 6, ew=12); I = Image.new('L', im.size, 0); ImageDraw.Draw(I).polygon(p, fill=255); im.paste(col, (0, 0), I); q = Image.new('L', im.size, 0); ImageDraw.Draw(q).ellipse([cx - s * .34, cy - s * .30, cx - s * .16, cy - s * .12], fill=170); im.paste((255, 255, 255), (0, 0), q.filter(ImageFilter.GaussianBlur(5)))
def pulse(im, x, y, w, h=150):
    """he or she lives: a heart and its beat"""
    heart(im, x + 105, y, 210); a = x + 250; p = [(0, 0), (.18, 0), (.25, -.35), (.32, .25), (.40, -1.1), (.50, .9), (.57, 0), (.66, -.25), (.72, 0), (1, 0)]
    line(im, [(a + u * (w - 250), y + v * h) for u, v in p], (60, 230, 90), 22, edge=(0, 0, 0), ew=8, glow=(30, 200, 70))
def nose(im, base, tip, r0, r1, seed=2):
    """a long wooden nose: round shading, grain along it, a little twig with two leaves"""
    a, b = np.array(base, float), np.array(tip, float); L = np.hypot(*(b - a)); u = (b - a) / L; v = np.array([-u[1], u[0]]); y, x = np.mgrid[0:im.height, 0:im.width].astype(np.float32)
    s = (x - a[0]) * u[0] + (y - a[1]) * u[1]; t = (x - a[0]) * v[0] + (y - a[1]) * v[1]; q = np.clip(s / L, 0, 1); r = r0 + (r1 - r0) * q ** .8; end = np.clip((s - (L - r1)) / r1, 0, 1); r = r * np.sqrt(np.clip(1 - end ** 2, 0, 1)); r = np.where(s < 0, np.sqrt(np.clip((r0 * r0 - (s * 1.6) ** 2), 0, None)), r)
    m = np.clip(r - np.abs(t) + .5, 0, 1) * (s > -r0) * (s < L); k = np.clip(t / np.maximum(r, 1), -1, 1); vy = v[1] if abs(v[1]) > .01 else 1
    n = np.sqrt(np.clip(1 - k ** 2, 0, 1)); li = np.clip(.42 + .55 * n - .42 * k * np.sign(vy), 0, 1.15); g = np.random.default_rng(seed); G = blur(cv2.resize(g.normal(0, 1, (240, 26)).astype(np.float32), (1300, 240), interpolation=cv2.INTER_CUBIC), 1); G /= G.std()
    w = cv2.remap(G, np.clip(s / L * 1200, 0, 1299).astype(np.float32), (120 + np.arcsin(k) / np.pi * 200).astype(np.float32), cv2.INTER_LINEAR); ring_ = .06 * np.sin(s / 7 + 3 * w); C = np.array([.80, .53, .29], np.float32) * (li * (1 + .10 * w + ring_))[..., None] + (np.clip(n - .2, 0, 1) ** 6 * (k * np.sign(vy) < 0) * .16)[..., None]
    o = arr(im); sh = blur(np.roll(m, (46, 10), (0, 1)), 26); o = o * (1 - .6 * sh * (1 - m))[..., None]; im.paste(pil(over(o, np.clip(C, 0, 1), m)))
    p = a + u * L * .72; tip2 = p - np.array([-.25, 1.0]) * r0 * 2.0; line(im, [p - np.array([0, r1 * .6]), tip2], (112, 72, 38), int(r1 * .42), ew=0)
    for dx, an in ((-1, 200), (1, -28)):
        I = Image.new('RGBA', (int(r0 * 4), int(r0 * 4)), 0); d = ImageDraw.Draw(I); c = r0 * 2; e = [(c + r0 * 1.9 * z, c + s_ * r0 * .52 * np.sin(np.pi * z) ** .8) for s_ in (1, -1) for z in (np.linspace(0, 1, 30) if s_ == 1 else np.linspace(1, 0, 30))]; d.polygon(e, fill=(58, 150, 46, 255)); d.line([(c, c), (c + r0 * 1.8, c)], fill=(150, 214, 110, 255), width=5); I = I.rotate(-an, Image.BICUBIC); im.paste(I, (int(tip2[0] - c), int(tip2[1] - c)), I)
def eye(im, x, y, r, look=(-.42, .30)):
    """a big toy eye"""
    a = arr(im); Y_, X_ = np.mgrid[0:im.height, 0:im.width].astype(np.float32); d = np.hypot(X_ - x, Y_ - y); sh = blur((np.hypot(X_ - x - 12, Y_ - y - 24) < r).astype(np.float32), 16); a = a * (1 - .55 * sh)[..., None]
    c = np.ones_like(a) * (1 - .22 * np.clip(np.hypot(X_ - x + r * .3, Y_ - y + r * .35) / (1.5 * r), 0, 1) ** 2)[..., None]; a = over(a, np.array([.04, .04, .06], np.float32) + 0 * a, np.clip(r + 9 - d + .5, 0, 1)); a = over(a, c, np.clip(r - d + .5, 0, 1))
    px, py, pr = x + look[0] * r, y + look[1] * r, r * .50; e = np.hypot(X_ - px, Y_ - py); a = over(a, np.array([.03, .03, .05], np.float32) + 0 * a, np.clip(pr - e + .5, 0, 1)); a = over(a, np.ones_like(a), np.clip(pr * .32 - np.hypot(X_ - px + pr * .35, Y_ - py + pr * .38) + .5, 0, 1)); im.paste(pil(a))
def key():
    """the red key without the word on it"""
    o, fin, k = enter(); m = poly(o.shape, [(511, 506), (535, 496), (565, 495), (603, 486), (608, 510), (530, 534), (512, 530)]) * (1 - (fin > .02)); u = (np.clip(o, 0, 1) * 255).astype(np.uint8); m = np.clip(m + poly(o.shape, [(576, 690), (668, 660), (716, 652), (724, 684), (640, 716), (590, 726)]), 0, 1)
    for q in ([(278, 206), (440, 172), (452, 202), (286, 240)], [(296, 86), (392, 72), (398, 96), (302, 118)], [(76, 128), (198, 110), (206, 136), (90, 160)], [(488, 42), (582, 26), (588, 48), (494, 66)], [(546, 138), (612, 122), (622, 160), (566, 184)], [(250, 760), (366, 724), (374, 756), (258, 796)], [(570, 700), (604, 690), (616, 724), (584, 736)], [(858, 676), (930, 656), (936, 680), (866, 704)], [(676, 12), (740, 2), (744, 24), (682, 34)]):
        m = np.maximum(m, poly(o.shape, q) * (1 - (blur(fin, 2) > .02)))
    f = cv2.inpaint(u, (m > .3).astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA).astype(np.float32) / 255; return over(o, blur(f, 1.2), blur(m, 1.2))
def terms0(w=620, h=1000, big=True):
    """the page on the phone, without one readable word"""
    im = Image.new('RGB', (w * 2, h * 2), (250, 251, 253)); d = ImageDraw.Draw(im); g = np.random.default_rng(4); W2, H2 = w * 2, h * 2
    def rows(y, y1, x0, th, gap, col):
        while y < y1:
            x = x0; end = W2 - 80 - (g.uniform(100, 500) if g.random() < .22 else 0)
            while x < end: n = min(g.uniform(50, 190), end - x); d.rounded_rectangle([x, y, x + n, y + th], th // 2, fill=col); x += n + 20
            y += gap
    rows(70, H2 * .47, 80, 17, 43, (150, 156, 168)); c = int(H2 * .61); d.rounded_rectangle([70, c - 160, 390, c + 160], 50, fill=(22, 170, 76)); d.line([(138, c + 5), (208, c + 78), (325, c - 76)], fill=(255, 255, 255), width=56, joint='curve')
    for q in ((138, c + 5), (325, c - 76)): d.ellipse([q[0] - 28, q[1] - 28, q[0] + 28, q[1] + 28], fill=(255, 255, 255))
    rows(c - 105, c + 110, 460, 40, 90, (60, 66, 80)); b = int(H2 * .85); d.rounded_rectangle([70, b - 150, W2 - 70, b + 150], 60, fill=(28, 108, 240)); d.line([(W2 / 2 - 90, b), (W2 / 2 - 25, b + 62), (W2 / 2 + 100, b - 66)], fill=(255, 255, 255), width=46, joint='curve')
    return arr(im.resize((w, h), Image.LANCZOS))
parts.terms = terms0

Y = 1130
def v1_a():
    im, c = panels([pk(panel(key(), 214, 130, 512)), pk(panel('rig', 268, 0, 448, ev=.1, con=.35, sat=1.25)), pk(panel(lift('wheel'), 84, 0, 448, ev=-.1, con=.5, sat=1.45, temp=.03))], 'v1_a')
    for x, a, z, f in zip(c, ('$340', '$65', '$700'), ('000 000', '000 000 000', '000 000 000'), (WHITE, WHITE, YEL)): stack(im, x, Y, a, z, fill=f)
    out(im, 'v1_a')
def v1_b():
    """one touch, and the money line crashes"""
    o = crop(key(), 0, 250, 1024, (W, H)); o = sharp(clarity(o, 50, .35), 3, .8); o = vign(o, .5, .5, .8, .55); o = fade(o, 'b', .88, .42); im = pil(o)
    p = [(70, 150), (250, 90), (400, 210), (560, 130), (700, 330), (840, 250), (1000, 560), (1110, 470), (1290, 830), (1390, 730), (1640, 1000)]; p = [(x * .52 + 40, y * .86 + 40) for x, y in p]
    line(im, p, RED2, 34, glow=(255, 20, 10)); head(im, (p[-1][0] + 70, p[-1][1] + 76), 47, 130, RED2)
    text(im, (W / 2, 1220), '-$340,000,000', 390, WHITE, ew=22, anchor='mm', maxw=W - 160); out(im, 'v1_b')
def v1_c():
    o = crop(load('rig'), 0, 40, 1024, (W, H)); o = denoise(o, 3); o = sharp(clarity(grade(o, .0, .5, 1.35, .03), 60, .5), 3, .9); o = vign(o, .48, .4, .8, .55); o = fade(o, 'b', .9, .42); im = pil(o)
    text(im, (W / 2, 1180), '-$65,000,000,000', 380, YEL, ew=22, anchor='mm', maxw=W - 150); out(im, 'v1_c')

def v2_a():
    am = amber(); im, c = panels([pk(panel(am, 270, 10, 380, ev=.02, con=.3, sat=1.2)), pk(panel('hdd', 300, 20, 560, ev=-.05, con=.35, sat=1.1)), pk(panel('coins', 190, 30, 520, ev=.1, con=.45, sat=1.3))], 'v2_a')
    for x, a, z, f in zip(c, ('$500', '$1', '$17'), ('000 000', '000 000 000', '000 000 000'), (WHITE, WHITE, YEL)): stack(im, x, Y, a, z, fill=f)
    out(im, 'v2_a')
def v2_b():
    o = landfill(0, 120, 1024, (2070, 1110, 600, 20), 1.3); o = grade(o, -.12, .32, 1.18); o = vign(o, .6, .55, .85, .55); o = fade(o, 't', .92, .40); im = pil(o)
    text(im, (W / 2, 190), '$1,000,000,000', 360, YEL, ew=22, anchor='mm', maxw=W - 200); marker(im, ring(2070, 1105, 375, 300), RED, 32); arrow(im, (1330, 800), (1680, 1000), .2, 38, 130, RED); out(im, 'v2_b')
def v2_c():
    """ten tries for the password, eight are gone"""
    o = crop(load('hdd'), 0, 190, 1024, (W, H)); o = sharp(clarity(grade(o, -.35, .5, 1.1, -.05), 60, .45), 3, .8); o = vign(o, .5, .5, .95, .4); o = o * .95; im = pil(o); n, s, g = 10, 208, 30; x0 = (W - n * s - (n - 1) * g) / 2; y0 = 300
    a = np.asarray(im, np.float32) / 255; m = blur(poly(a.shape, [(x0 - 70, y0 - 70), (W - x0 + 70, y0 - 70), (W - x0 + 70, y0 + s + 70), (x0 - 70, y0 + s + 70)]), 12); im = pil(over(a, a * .25 + np.array([.02, .02, .04], np.float32), m * .92)); d = ImageDraw.Draw(im)
    for i in range(n):
        x = x0 + i * (s + g); left = i >= 8; d.rounded_rectangle([x, y0, x + s, y0 + s], 30, fill=(250, 250, 252) if left else (60, 14, 18), outline=YEL if left else RED2, width=14)
        if left: d.text((x + s / 2, y0 + s / 2 + 4), '?', font=font(170), fill=(20, 20, 30), anchor='mm')
        else: [d.line(q, fill=RED2, width=28) for q in ([(x + 52, y0 + 52), (x + s - 52, y0 + s - 52)], [(x + s - 52, y0 + 52), (x + 52, y0 + s - 52)])]
    text(im, (W / 2, 1060), '$880,000,000', 420, YEL, ew=24, anchor='mm', maxw=W - 240); out(im, 'v2_c')

def v3_a():
    t, M = gold_toilet(); tp = np.pad(t, ((0, 60), (0, 0), (0, 0)), mode='edge'); c_ = panel(R + 'project3/photos/taj.jpg', 238, 8, 362, ev=.0, con=.8, sat=1.05, temp=.07, tint=-.055)
    im, c = panels([pk(vign(sharp(clarity(crop(tp, 10, 0, 632, (PW, PH)), 45, .3), 2.5, .6), r=.95, k=.4)), pk(panel('necklace', 235, 60, 562, ev=.3, con=.5, sat=.9, temp=-.04)), pk(c_)], 'v3_a')
    for x, a, z, f in zip(c, ('$6', '$100', '$64'), ('000 000', '000 000', '000 000 000 000'), (WHITE, WHITE, YEL)): stack(im, x, Y, a, z, fill=f)
    out(im, 'v3_a')
def v3_b():
    """what hung here?"""
    o, Hm, geo = frame_wall(); o = torn_canvas(o, Hm, geo); im = pil(vign(o, .62, .5, 1, .35)); T, s = geo; cx, cy = 445 * s + T[0, 2], 367 * s + T[1, 2]
    text(im, (cx, cy + 10), '?', 900, YEL, ew=30, anchor='mm'); stack(im, 90, 690, '$500', '000 000', 500, 950, WHITE, 'l', 330); out(im, 'v3_b')
def v3_c():
    import make; keep = make.text, make.save; box = []; make.text = lambda *a, **k: None; make.save = lambda im, n: box.append(im)
    try: make.v3_toilet()
    finally: make.text, make.save = keep
    im = box[0]; stack(im, 90, 720, '$6', '000 000', 620, 1100, YEL, 'l', 380); arrow(im, (760, 420), (1360, 560), -.22, 40, 140, RED); out(im, 'v3_c')

def v4_a():
    p, al = diving_plane(1290, 700, 1750, 8); pl = over(sharp(clarity(sky_mountains(640), 45, .3), 2.5, .7), plane_tone(p), al)[:, 880:880 + PW]
    im, c = panels([pk(panel('chicago', 118, 0, 399, ev=-.1, con=.5, sat=1.25, temp=-.04)), pk(pl, .7), pk(panel('clover', 300, 0, 399, ev=-.05, con=.35, sat=1.25))], 'v4_a')
    text(im, (c[0], 1215), '×7', 470, WHITE, ew=22, anchor='mm'); x = c[1] + 40; figure(im, (x, 860), 120, 'fall', 25, rim=(255, 255, 255)); marker(im, ring(x, 860, 125, 118), RED, 20); line(im, [(x, 1010), (x, 1090)], RED2, 24); head(im, (x, 1160), 90, 76, RED2)
    text(im, (c[1], 1290), '10 160 m', 215, WHITE, ew=16, anchor='mm', maxw=760); stack(im, c[2], Y, '$20', '000 000', fill=YEL); out(im, 'v4_a')
def v4_b():
    """she fell out of the sky, and her heart still beats"""
    p, al = diving_plane(2110, 400, 1750, 8); o = over(sharp(clarity(sky_mountains(600), 50, .35), 3, .7), plane_tone(p), al); o = fade(vign(o, .6, .5, .95, .45), 'l', .30, .6); im = pil(np.clip(o, 0, 1)); x, y = 1800, 640
    figure(im, (x, y), 190, 'fall', 24, rim=(255, 255, 255)); marker(im, ring(x, y, 205, 190), RED, 28); line(im, [(x, y + 235), (x, y + 420)], RED2, 34); head(im, (x, y + 540), 90, 120, RED2)
    text(im, (90, 470), '10 160 m', 440, YEL, ew=24, maxw=1380); pulse(im, 110, 930, 1250, 190); out(im, 'v4_b')
def v4_c():
    o = crop(denoise(load(R + 'assets/cover4/lightning.jpg'), 6), 0, 34, 1080, (W, H)); l = lum(o)[..., None]; glow = blur(np.clip(o - .55, 0, 1), 70) * np.array([1.3, 1.6, 3.2], np.float32)
    o = grade(o, .25, .45, 1.1, -.10) * np.array([.72, .86, 1.12], np.float32); o = add(np.clip(o + l ** 2 * .35, 0, 1), np.clip(glow, 0, 1)); o = sharp(o, 3, .6); o = fade(vign(o, .7, .4, .95, .45), 'l', .45, .5); im = pil(o)
    text(im, (90, 560), '×7', 860, YEL, ew=34); figure(im, (1836, 1215), 270, 'stand', col=(4, 5, 12), rim=(190, 205, 255)); pulse(im, 110, 1190, 1250, 170); out(im, 'v4_c')

def tower_p(size, x, y, w): return sharp(clarity(grade(crop(denoise(load('tower'), 3), x, y, w, size), .15, .35, 1.2), 55, .3), 3, .7)
def v5_a():
    sk = pil(sharp(skull5((PW, PH), 860, 640, 690), 2.5, .7)); nose(sk, (392, 730), (48, 800), 66, 46)
    ph = vign(sharp(crop(parts.phone_a(), 1160, 260, 1500, (PW, PH)), 2.5, .5), r=.95, k=.35); im, c = panels([fade(tower_p((PW, PH), 58, 4, 436), 'b', .5, .4, 1.1), arr(sk), ph], 'v5_a')
    tag(im, (190, 1010), 560, -13, (330, 640), '$ ?'); marker(im, ring(1996, 668, 160, 145), RED, 26); out(im, 'v5_a')
def v5_b():
    """a tray of cash for the Eiffel Tower"""
    a = crop(load('cashtray'), 60, 0, 698, (1270, H)) if False else None; s = load('cashtray'); a = np.zeros((H, 1270, 3), np.float32) + .02; k = 1270 / 760; q = cv2.resize(s[:, 130:890], None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC).clip(0, 1); y0 = (H - q.shape[0]) // 2
    a = blur(cv2.resize(s[:, 300:720], (1270, H), interpolation=cv2.INTER_AREA), 60) * .28; f = np.clip(np.minimum(np.arange(q.shape[0]), np.arange(q.shape[0])[::-1]) / 130, 0, 1)[:, None, None]; a[y0:y0 + q.shape[0]] = a[y0:y0 + q.shape[0]] * (1 - f) + q * f
    a = sharp(clarity(grade(a, .1, .35, 1.2), 50, .3), 3, .6); b = tower_p((1270, H), 0, 20, 529); im = Image.new('RGB', (W, H), (255, 255, 255)); im.paste(pil(a), (0, 0)); im.paste(pil(b), (W - 1270, 0)); tag(im, (1760, 860), 700, -13, (1905, 420), '$ ?')
    for y, d, c in ((590, 1, YEL), (850, -1, YEL)): line(im, [(W / 2 - 200 * d, y), (W / 2 + 130 * d, y)], c, 74, edge=(0, 0, 0), ew=18); head(im, (W / 2 + 300 * d, y), 0 if d > 0 else 180, 200, c, edge=(0, 0, 0), ew=18)
    out(im, 'v5_b')
def v5_c():
    """the tick that everybody sets grows a nose"""
    o = crop(parts.phone_b(), -270 * 4, 96 * 4, 1024 * 4, (W, H)); o = sharp(clarity(grade(o, .1, .3, 1.15), 55, .25), 3, .6); o = fade(vign(o, .72, .5, .95, .45), 'l', .8, .55); im = pil(o); 
    for x, y in ((1890, 330), (2150, 362)): eye(im, x, y, 118)
    nose(im, (1985, 590), (150, 700), 84, 58); out(im, 'v5_c')
if __name__ == '__main__':
    for k in sys.argv[1:] or [f'v{i}_{c}' for i in range(1, 6) for c in 'abc']: globals()[k]()
