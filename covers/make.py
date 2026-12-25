"""python3 covers/make.py [names]: builds covers/out/<name>.png and .jpg (1280x720)"""
import sys; from parts import *
WHITE, YEL, RED = (255, 255, 255), (255, 214, 10), (232, 22, 22)
def fade(o, side, k=.85, r=.55, p=1.4):
    """darken one side so that the lettering stands out"""
    y, x = yx(*o.shape[:2]); d = dict(l=x, r=1 - x, t=y, b=1 - y)[side]; return o * (1 - k * np.clip(1 - d / r, 0, 1) ** p)[..., None]
def panel(n, x, y, w, **g):
    a = load(n) if isinstance(n, str) else n; o = crop(a, x, y, w, (PW, PH)); return vign(sharp(clarity(grade(o, **g), 45, .4), 2.5, .8), r=.95, k=.45)
def lift(n, k=1.5):
    """open the shadows of a backlit photo"""
    a = denoise(load(n), 5); l = blur(lum(a), 14); return np.clip(a * (1 + k * np.clip(1 - l / .55, 0, 1))[..., None], 0, 1)
def pk(o, k=.8): return fade(o, 'b', k, .46, 1.1)

def v1_three():
    o, *_ = enter(); y = 1140
    three([pk(panel(o, 214, 130, 512)), pk(panel('rig', 268, 0, 448, ev=.1, con=.35, sat=1.25)), pk(panel(lift('wheel'), 84, 0, 448, ev=-.1, con=.5, sat=1.45, temp=.03))], 'v1_a_three', labels=[('$340M', y, WHITE), ('$65B', y, WHITE), ('$700B', y, YEL)])
def v1_enter():
    o, fin, key = enter(); o = crop(o, 0, 250, 1024, (W, H)); o = sharp(clarity(o, 50, .35), 3, .8); o = vign(o, .5, .5, .8, .55); o = fade(fade(o, 'b', .85, .36), 'l', .45, .5)
    im = pil(o); text(im, (90, 225), '1 TYPO', 350, YEL, ew=20); text(im, (W / 2, 1200), '-$340,000,000', 330, WHITE, ew=20, anchor='mm', maxw=W - 180); save(im, 'v1_b_typo')
def v1_rig():
    o = crop(load('rig'), 0, 60, 1024, (W, H)); o = denoise(o, 3); o = sharp(clarity(grade(o, -.1, .5, 1.3, .03), 60, .5), 3, .9); o = vign(o, .48, .4, .8, .6); o = fade(o, 'b', .9, .42)
    im = pil(o); text(im, (W / 2, 1125), '$65,000,000,000', 330, WHITE, ew=20, anchor='mm', maxw=W - 180); text(im, (90, 170), 'ONE MISTAKE', 200, YEL, ew=16); save(im, 'v1_c_rig')

def amber():
    a = Image.open(R + 'assets/pd/Andrey_Zeest_-_Amber_Room_2_(autochrome).jpg'); return denoise(arr(a), 5)
def v2_three():
    y = 1140; am = amber(); h, w = am.shape[:2]
    three([pk(panel(am, 270, 10, 380, ev=.02, con=.3, sat=1.2)), pk(panel('hdd', 300, 20, 560, ev=-.05, con=.35, sat=1.1)), pk(panel('coins', 190, 30, 520, ev=.1, con=.45, sat=1.3))], 'v2_a_three', labels=[('$500M', y, WHITE), ('$1B', y, WHITE), ('$17B', y, YEL)])
def v2_landfill():
    o = landfill(0, 120, 1024, (2110, 1155, 520, 20), 1.25); o = grade(o, -.12, .32, 1.18); o = vign(o, .6, .55, .85, .55); o = fade(fade(o, 't', .9, .34), 'b', .55, .3); im = pil(o)
    text(im, (W / 2, 165), '$1 BILLION', 290, YEL, ew=20, anchor='mm'); text(im, (90, 1265), 'IN THIS TRASH', 240, WHITE, ew=18)
    marker(im, ring(2110, 1150, 330, 268), RED, 28); arrow(im, (1530, 850), (1772, 1045), .2, 32, 110, RED); save(im, 'v2_b_landfill')
def v2_hdd():
    a = load('hdd'); o = crop(a, 0, 190, 1024, (W, H)); o = sharp(clarity(grade(o, -.15, .45, 1.15), 60, .45), 3, .8); o = vign(o, .55, .45, .85, .5); o = fade(fade(o, 'b', .92, .5), 't', .5, .3)
    im = pil(o); text(im, (W / 2, 910), 'HE THREW AWAY', 210, WHITE, ew=16, anchor='mm'); text(im, (W / 2, 1180), '$1,000,000,000', 340, YEL, ew=22, anchor='mm', maxw=W - 180); save(im, 'v2_c_threwaway')

def v3_three():
    t, M = gold_toilet(); y = 1140; tp = np.pad(t, ((0, 60), (0, 0), (0, 0)), mode='edge')
    c = panel(R + 'project3/photos/taj.jpg', 238, 8, 362, ev=.0, con=.8, sat=1.05, temp=.07, tint=-.055)
    three([pk(vign(sharp(clarity(crop(tp, 10, 0, 632, (PW, PH)), 45, .3), 2.5, .6), r=.95, k=.4)), pk(panel('necklace', 235, 60, 562, ev=.3, con=.5, sat=.9, temp=-.04)), pk(c)], 'v3_a_three', labels=[('$6M', y, WHITE), ('$100M', y, WHITE), ('$64T', y, YEL)])
def v3_frame():
    o, Hm, geo = frame_wall(); o = torn_canvas(o, Hm, geo); im = pil(vign(o, .62, .5, 1, .35))
    text(im, (90, 520), '$500M', 390, WHITE, ew=24); text(im, (90, 930), 'GONE.', 440, YEL, ew=24); save(im, 'v3_b_frame')
def v3_toilet():
    """the golden toilet; wall and floor of the same room go on to the left"""
    t, M = gold_toilet(); h, w = t.shape[:2]; s = 1.5; tw, th = int(w * s), int(h * s); x0 = 1440
    T = cv2.resize(t, (tw, th), interpolation=cv2.INTER_CUBIC); room = grade(denoise(load('toilet'), 3), -1.25, .5, .55, -.05)
    L = np.hstack([room[:, 2:78][:, ::-1], room[:, 2:78]]); L = np.tile(L, (1, 9, 1)); L = L[:, L.shape[1] - int(x0 / s) - 1:]; Rr = np.tile(np.hstack([room[:, 580:656][:, ::-1], room[:, 580:656]]), (1, 2, 1))
    o = np.hstack([L, t, Rr[:, :]]); o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); o = o[20:20 + H, :W] if o.shape[1] >= W else np.pad(o[20:20 + H], ((0, 0), (0, W - o.shape[1]), (0, 0)), mode='edge')
    o = sharp(clarity(np.clip(o, 0, 1), 50, .3), 3, .7); yy, xx = yx(H, W); sp = np.exp(-(((xx - .755) / .235) ** 2 + ((yy - .47) / .62) ** 2) ** 1.5); o = o * (.10 + .95 * sp)[..., None]; im = pil(np.clip(o, 0, 1))
    text(im, (90, 330), 'THIS WAS', 250, WHITE, ew=18); text(im, (90, 680), 'STOLEN', 400, YEL, ew=24); text(im, (90, 1080), '$6,000,000', 300, WHITE, ew=20); save(im, 'v3_c_toilet')
def plane_tone(p):
    l = lum(p); q = grade(p, .22, .40, .14, .01); return np.clip(sharp(q, 2, .35), 0, 1)
def sky_mountains(y0=520, x=0):
    """snowy mountains from the air (NASA), with more of the same sky added above"""
    a = arr(Image.open(R + 'assets/cover4/mountains.jpg')); k = W / a.shape[1]; o = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)[:H - y0]
    top = blur(np.pad(o[:260], ((300, 0), (0, 0), (0, 0)), mode='reflect'), 3)[:300]; c = o[:60].mean((0, 1)); up = np.linspace(1, 0, y0)[:, None, None]
    m = cv2.resize(o[:200][::-1], (W, y0), interpolation=cv2.INTER_CUBIC); full = np.vstack([m, o]); full = full[:H]
    g = grade(full, .05, .75, 1.45, -.07); yy, _ = yx(H, W); hz = np.clip((yy - .5) / .5, 0, 1); return over(g, g * .75 + np.array([.10, .16, .25], np.float32), (1 - hz) * (yy > .2) * .25)
def v4_three():
    p, al = diving_plane(1290, 850, 2050, 8); pl = over(sharp(clarity(sky_mountains(640), 45, .3), 2.5, .7), plane_tone(p), al)[:, 880:880 + PW]
    y = 1140; three([pk(panel('chicago', 118, 0, 399, ev=-.1, con=.5, sat=1.25, temp=-.04)), pk(pl, .7), pk(panel('clover', 300, 0, 399, ev=-.05, con=.35, sat=1.25))], 'v4_a_three', labels=[('7 STRIKES', y, WHITE), ('33,000 FT', y, WHITE), ('$20M', y, YEL)])
def v4_fall():
    p, al = diving_plane(2010, 640, 2300, 8); o = over(sharp(clarity(sky_mountains(600), 50, .35), 3, .7), plane_tone(p), al); o = fade(vign(o, .6, .5, .95, .45), 'l', .35, .6)
    im = pil(np.clip(o, 0, 1)); arrow(im, (1975, 850), (1935, 1175), -.12, 32, 110, RED); text(im, (90, 280), 'SHE FELL', 260, WHITE, ew=18); text(im, (90, 640), '33,000 FT', 400, YEL, ew=24, maxw=1520); text(im, (90, 1010), 'AND LIVED', 260, WHITE, ew=18); save(im, 'v4_b_fall')
def v4_strike():
    o = crop(denoise(load(R + 'assets/cover4/lightning.jpg'), 6), 0, 34, 1080, (W, H)); l = lum(o)[..., None]; glow = blur(np.clip(o - .55, 0, 1), 70) * np.array([1.3, 1.6, 3.2], np.float32)
    o = grade(o, .25, .45, 1.1, -.10) * np.array([.72, .86, 1.12], np.float32); o = add(np.clip(o + l ** 2 * .35, 0, 1), np.clip(glow, 0, 1)); o = sharp(o, 3, .6); o = fade(vign(o, .7, .4, .95, .45), 'l', .45, .5); im = pil(o)
    text(im, (90, 300), 'HE GOT HIT', 250, WHITE, ew=18); text(im, (90, 670), '7 TIMES', 440, YEL, ew=24); text(im, (90, 1060), 'AND SURVIVED', 250, WHITE, ew=18); save(im, 'v4_c_strike')
def v5_three():
    y = 1140; ph = phone_a()
    three([pk(panel('tower', 58, 4, 436, ev=.12, con=.35, sat=1.2)), pk(sharp(skull5((PW, PH), 1010, 470, 560), 2.5, .7)), pk(vign(sharp(crop(ph, 1160, 260, 1500, (PW, PH)), 2.5, .5), r=.95, k=.35), .7)], 'v5_a_three', labels=[('SOLD', y, WHITE), ('FAKE', y, WHITE), ('YOU?', y, YEL)])
def v5_tower():
    """the real tower with a price tag on a string"""
    a = denoise(load('tower'), 3); hh, ww = a.shape[:2]; s = 1.86; tw, th = int(ww * s), int(hh * s); T = sharp(clarity(grade(cv2.resize(a, (tw, th), interpolation=cv2.INTER_LANCZOS4).clip(0, 1), .15, .35, 1.2), 55, .3), 3, .7)[18:18 + H]
    x0 = W - tw + 40; sky = moresky(a, [(352, 30, 529, 255), (0, 75, 150, 225), (345, 20, 529, 240)], (W, H), s * 1.25); sky = clarity(grade(sky, .05, .45, 1.25), 55, .3); P = np.zeros((H, W, 3), np.float32); P[:T.shape[0], x0:] = T[:, :W - x0]
    y, x = yx(H, W); m = np.clip((x * W - x0 - 10) / 260, 0, 1); m = m * m * (3 - 2 * m); o = over(sky, P, m); o = fade(fade(vign(o, .75, .45, .95, .45), 'l', .45, .6), 'b', .55, .3); im = pil(o)
    tag(im, (1905, 700), 700, -13, (2030, 268)); text(im, (90, 300), "HE DIDN'T", 270, WHITE, ew=18); text(im, (90, 640), 'OWN IT.', 270, WHITE, ew=18); text(im, (90, 1050), 'HE SOLD IT', 400, YEL, ew=24, maxw=1480); save(im, 'v5_b_tower')
def v5_phone():
    """the biggest lie of all is on every phone"""
    o = crop(phone_b(), -270 * 4, 96 * 4, 1024 * 4, (W, H)); o = sharp(clarity(grade(o, .1, .3, 1.15), 55, .25), 3, .6); o = fade(vign(o, .72, .5, .95, .45), 'l', .9, .62); im = pil(o)
    text(im, (90, 270), 'THE BIGGEST', 270, WHITE, ew=18); text(im, (90, 640), 'LIE EVER', 400, YEL, ew=24); text(im, (90, 1050), 'YOU TOLD IT', 270, WHITE, ew=18); save(im, 'v5_c_phone')
if __name__ == '__main__':
    L = sys.argv[1:] or [k for k in globals() if k[0] == 'v' and k[1].isdigit()]
    for k in L: globals()[k]()
