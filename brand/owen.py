"""python3 brand/owen.py [logo avatar watermark banner preview test]: channel set "owen billions" -> brand/owenbillions/
One real photo on a flat colour: marble bust of Marsyas (Balthasar Permoser, about 1680-85), photo by Rodney, CC BY 2.0, flickr.com/photos/rjhuttondfw/1253780899."""
import sys, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; O = R + 'brand/owenbillions/'; os.makedirs(O, exist_ok=True)
NAME = ('owen', 'billions'); INK = (17, 17, 19); RED = (232, 30, 42); YEL = (255, 206, 0); GRN = (46, 214, 99); WHT = (255, 255, 255)

def bust():
    """graded cut-out, float RGBA, 2304x3072"""
    a = cv2.imread(R + 'brand/src/marsyas_cut.png', -1).astype(np.float32) / 255; rgb = a[..., 2::-1]; m = a[..., 3]
    l = rgb @ np.array([.3, .59, .11], np.float32); b = cv2.GaussianBlur(l, (0, 0), 60); d = l - cv2.GaussianBlur(l, (0, 0), 9)
    l = np.clip(l + (l - b) * .55 + d * .9, 0, 1); lo, hi = np.percentile(l[m > .9], (2, 99)); l = np.clip((l - lo) / (hi - lo), 0, 1)
    l = l * l * (3 - 2 * l) * .55 + l * .45; l = l ** .86
    rng = np.random.default_rng(4); g = cv2.GaussianBlur(rng.normal(0, 1, l.shape).astype(np.float32), (0, 0), 1.3); l = np.clip(l + g * .035, 0, 1)
    c = np.array([20, 18, 24]) / 255 * (1 - l[..., None]) + np.array([255, 252, 246]) / 255 * l[..., None]
    return np.dstack([c, m]).astype(np.float32)

B = bust()
def tongue(b, k=.85):
    """the mouth gets the red of the brand"""
    h, w = b.shape[:2]; m = np.zeros((h, w), np.float32)
    P = np.array([[1240, 1330], [1262, 1262], [1330, 1206], [1420, 1190], [1490, 1210], [1524, 1262], [1512, 1320], [1450, 1368], [1360, 1392], [1285, 1386]], np.int32)
    cv2.fillPoly(m, [P], 1); m = cv2.GaussianBlur(m, (0, 0), 9) * k; l = b[..., :3].mean(-1, keepdims=True)
    c = np.clip(np.array(RED, np.float32) / 255 * (.12 + 1.25 * l), 0, 1); o = b.copy(); o[..., :3] = b[..., :3] * (1 - m[..., None]) + c * m[..., None]; return o
B = tongue(B)

def put(cv, b, x, y, w, edge=0, ecol=WHT, shadow=None):
    """b (float RGBA) onto cv (float RGB) with its left top at x, y and width w"""
    k = w / b.shape[1]; s = cv2.resize(b * np.dstack([b[..., 3:]] * 3 + [np.ones_like(b[..., 3:])]), None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    h, w = s.shape[:2]; H, W = cv.shape[:2]; x, y = int(x), int(y); pad = max(edge, 0) + (abs(shadow[0]) + abs(shadow[1]) if shadow else 0) + 2
    s = np.pad(s, ((pad, pad), (pad, pad), (0, 0))); x -= pad; y -= pad; h, w = s.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H); q = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)); t = (slice(y0, y1), slice(x0, x1)); a = s[..., 3]
    if edge: a2 = np.clip(cv2.GaussianBlur(cv2.dilate(a, cv2.getStructuringElement(2, (2 * edge + 1,) * 2)), (0, 0), 1.0), 0, 1)
    else: a2 = a
    if shadow:
        z = cv2.warpAffine(a2, np.float32([[1, 0, shadow[0]], [0, 1, shadow[1]]]), (w, h)); cv[t] *= 1 - z[q][..., None] * shadow[2]
    if edge: cv[t] = cv[t] * (1 - a2[q][..., None]) + np.array(ecol) / 255 * a2[q][..., None]
    cv[t] = cv[t] * (1 - a[q][..., None]) + s[q][..., :3]
    return cv

def flat(w, h, c): return np.ones((h, w, 3), np.float32) * np.array(c, np.float32) / 255
def save(cv, n, size=None, **k):
    im = Image.fromarray((np.clip(cv, 0, 1) * 255 + .5).astype(np.uint8)); im = im.resize(size, Image.LANCZOS) if size else im; im.save(O + n, **k); print(n, im.size, os.path.getsize(O + n) // 1024, 'KB')
def font(px, wg=900, wd=100):
    f = ImageFont.truetype(R + 'assets/fonts/Inter.ttf', px)
    try: f.set_variation_by_axes([32, wg] if len(f.get_variation_axes()) == 2 else [wg])
    except OSError: pass
    return f
def text(s, px, col, track=-.055):
    """tight lower-case word as RGBA, cropped to its ink; also gives the baseline"""
    f = font(px); im = Image.new('L', (int(px * len(s)), int(px * 1.7)), 0); d = ImageDraw.Draw(im); x = px * .2
    for i, c in enumerate(s):
        d.text((x, px * 1.25), c, 255, font=f, anchor='ls'); x += f.getlength(s[i:i + 2]) - f.getlength(s[i + 1:i + 2]) + track * px if i + 1 < len(s) else 0
    b = im.getbbox(); im = im.crop(b); o = Image.new('RGBA', im.size, col + (0,)); o.putalpha(im); return o, px * 1.25 - b[1]
def head(cv, cx, cy, hh, **k):
    """head centre at cx, cy; hh = height of the head (hair to chin)"""
    w = hh / 1390 * 2304; s = w / 2304; return put(cv, B, cx - 1310 * s, cy - 1010 * s, w, **k)

def avatar(bg=YEL, n='avatar.png'):
    cv = flat(1600, 1600, bg); head(cv, 800, 772, 1230, shadow=(26, 22, .16)); save(cv, n, (800, 800)); return cv
def watermark():
    S = 600; cv = flat(S, S, YEL); head(cv, 300, 292, 440); yy, xx = np.mgrid[0:S, 0:S]; m = np.clip(S / 2 - 2 - np.hypot(xx - S / 2 + .5, yy - S / 2 + .5), 0, 1)
    im = Image.fromarray((np.dstack([np.clip(cv, 0, 1), m]) * 255).astype(np.uint8), 'RGBA').resize((150, 150), Image.LANCZOS); im.save(O + 'watermark.png'); print('watermark.png', im.size)
def banner(bg=YEL, n='banner.jpg'):
    """2560x1440; phones show x 507-2053, y 508-932"""
    cv = flat(2560, 1440, bg); head(cv, 1222, 715, 398, shadow=(16, 14, .16)); cv[1196:] = np.array(INK) / 255; im = Image.fromarray((np.clip(cv, 0, 1) * 255 + .5).astype(np.uint8))
    for s, right in ((NAME[0], 1014), (NAME[1], None)):
        t, bl = text(s, 166, INK); im.paste(t, (right - t.width if right else 1430, int(776 - bl)), t)
    im.save(O + n, quality=94, subsampling=0); print(n, im.size, os.path.getsize(O + n) // 1024, 'KB'); return im
def logo(col=INK, n='logo.png'):
    """yellow disc, the hair sticks out of it, name in two lines; transparent"""
    H, D, W = 1040, 900, 2900; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); c = np.clip(D / 2 - np.hypot(xx - 470, yy - 560) + .5, 0, 1)
    f = np.ones((H, W, 3), np.float32) * np.array(YEL, np.float32) / 255; g = f.copy(); M = np.zeros((H, W, 3), np.float32); b = B.copy(); b[..., :3] = 1
    head(f, 470, 540, 800); global_b = globals()['B']; globals()['B'] = b; head(M, 470, 540, 800); globals()['B'] = global_b
    m = M[..., 0]; top = np.clip((560 - yy) / 2, 0, 1); al = np.maximum(c, m * top); im = Image.fromarray((np.dstack([np.clip(f, 0, 1), al]) * 255 + .5).astype(np.uint8), 'RGBA')
    for s, y in ((NAME[0], 500), (NAME[1], 880)):
        q, bl = text(s, 440, col); im.alpha_composite(q, (990, int(y - bl)))
    im = im.crop(im.getbbox()); im.save(O + n); print(n, im.size)
def preview():
    """how the channel page looks on a phone"""
    im = Image.new('RGB', (1080, 900), (15, 15, 15)); d = ImageDraw.Draw(im); ss = lambda s, r: (lambda m: (ImageDraw.Draw(m).rounded_rectangle((0, 0, s[0] * 4 - 1, s[1] * 4 - 1), r * 4, 255), m.resize(s, Image.LANCZOS))[1])(Image.new('L', (s[0] * 4, s[1] * 4)))
    b = Image.open(O + 'banner.jpg').crop((507, 508, 2053, 932)).resize((984, 270), Image.LANCZOS); im.paste(b, (48, 40), ss((984, 270), 24)); a = Image.open(O + 'avatar.png').convert('RGB').resize((216, 216), Image.LANCZOS); im.paste(a, (48, 346), ss((216, 216), 108))
    d.text((312, 360), ' '.join(NAME), (241, 241, 241), font(60, 700)); d.text((314, 446), '@' + ''.join(NAME), (241, 241, 241), font(32, 500)); d.text((48, 604), FIRST, (170, 170, 170), font(32, 400))
    x = 48
    for s, k in ((98, 0), (64, 0), (40, 0), (28, 0)): q = a.resize((s, s), Image.LANCZOS); im.paste(q, (x, 720 + (98 - s) // 2), ss((s, s), s // 2)); x += s + 34
    w = Image.open(O + 'watermark.png').resize((98, 98), Image.LANCZOS); d.rounded_rectangle((560, 690, 1032, 860), 18, (60, 90, 120)); im.paste(w, (918, 746), w); im.save(O + 'preview.jpg', quality=93); print('preview.jpg', im.size)
FIRST = 'videos about money, luck and terrible decisions'

if __name__ == '__main__':
    J = sys.argv[1:] or ['logo', 'avatar', 'watermark', 'banner', 'preview']
    if 'test' in J:
        L = [Image.fromarray((np.clip(head(flat(800, 800, c), 400, 380, 565, shadow=(13, 11, .16)), 0, 1) * 255).astype(np.uint8)) for c in (YEL, RED, GRN, WHT)]; W = Image.new('RGB', (3200, 800)); [W.paste(i, (k * 800, 0)) for k, i in enumerate(L)]; W.resize((1600, 400), Image.LANCZOS).save(sys.argv[-1])
    if 'logo' in J: logo(); logo(WHT, 'logo_white.png')
    if 'avatar' in J: avatar()
    if 'watermark' in J: watermark()
    if 'banner' in J: banner()
    if 'preview' in J: preview()
