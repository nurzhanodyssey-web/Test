"""photo editing helpers for the YouTube covers: real photos only, nothing generated. Working size 2560x1440, saved at 1280x720."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
W, H = 2560, 1440
P = R + 'covers/photos/'

def load(n):
    f = n if os.path.exists(n) else next(P + n + e for e in ('.jpg', '.png') if os.path.exists(P + n + e))
    return np.asarray(Image.open(f).convert('RGB'), np.float32) / 255

def crop(a, x, y, w, size, ang=0, interp=cv2.INTER_LANCZOS4):
    """window with top left (x, y) and width w (source px) -> size (tw, th)"""
    tw, th = size; s = tw / w
    M = np.array([[s, 0, -x * s], [0, s, -y * s]], np.float32)
    if ang:
        Q = cv2.getRotationMatrix2D((tw / 2, th / 2), ang, 1); M = (np.vstack([Q, [0, 0, 1]]) @ np.vstack([M, [0, 0, 1]]))[:2]
    return np.clip(cv2.warpAffine(a, M, (tw, th), flags=interp if s >= 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT), 0, 1)

def blur(a, s): return cv2.GaussianBlur(a, (0, 0), s)
def lum(a): return a @ np.array([.299, .587, .114], np.float32)
def sharp(a, s=2.0, k=.6): return np.clip(a + (a - blur(a, s)) * k, 0, 1)
def clarity(a, s=40, k=.35):
    l = lum(a); return np.clip(a + ((l - blur(l, s)) * k)[..., None], 0, 1)
def denoise(a, h=6): return cv2.fastNlMeansDenoisingColored((a * 255).astype(np.uint8), None, h, h, 5, 15).astype(np.float32) / 255
def grade(a, ev=0, con=0, sat=1, temp=0, tint=0, gamma=1):
    a = np.clip(a * 2 ** ev, 0, 1) ** gamma
    s = a * a * (3 - 2 * a); a = a + (s - a) * con
    l = lum(a)[..., None]; a = l + (a - l) * sat
    return np.clip(a * np.array([1 + temp, 1 + tint, 1 - temp], np.float32), 0, 1)
def tone(a, sh, hi, k=.25):
    """split toning: colour of the shadows and of the highlights"""
    l = lum(a)[..., None]; t = np.array(sh, np.float32) * (1 - l) + np.array(hi, np.float32) * l
    return np.clip(a + (t - .5) * k * 2 * (l * (1 - l) * 4 * .5 + .5) * .5, 0, 1)
def yx(h, w):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); return y / h, x / w
def vign(a, cx=.5, cy=.5, r=.75, k=.6, p=2.2):
    h, w = a.shape[:2]; y, x = yx(h, w); d = np.hypot((x - cx) * w / h * .75, y - cy) / r
    return a * (1 - k * np.clip(d, 0, 1.3) ** p).clip(0, 1)[..., None]
def ramp(l, stops):
    """gradient map: luminance -> colours"""
    x = [s[0] for s in stops]; return np.stack([np.interp(l, x, [s[1][c] / 255 for s in stops]) for c in range(3)], -1).astype(np.float32)
def poly(shape, pts, soft=0):
    m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array(pts) * 16)], 255, cv2.LINE_AA, 4)
    m = m.astype(np.float32) / 255; return blur(m, soft) if soft else m
def cut(a, rect=None, mask=None, it=6):
    """GrabCut: rect (x, y, w, h) or a hint mask (0 bg, 1 fg, 2 maybe bg, 3 maybe fg) -> soft mask"""
    u = (a * 255).astype(np.uint8)[..., ::-1].copy(); b, f = np.zeros((1, 65)), np.zeros((1, 65))
    m = np.zeros(a.shape[:2], np.uint8) if mask is None else mask.astype(np.uint8).copy()
    cv2.grabCut(u, m, rect, b, f, it, cv2.GC_INIT_WITH_RECT if mask is None else cv2.GC_INIT_WITH_MASK)
    return blur(((m == 1) | (m == 3)).astype(np.float32), 1.0)
def over(a, b, m): return a * (1 - m[..., None]) + b * m[..., None]
def add(a, b): return 1 - (1 - a) * (1 - np.clip(b, 0, 1))                     # screen
def pil(a): return Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
def arr(i): return np.asarray(i.convert('RGB'), np.float32) / 255

def font(size, name='Anton.ttf'): return ImageFont.truetype(R + 'assets/fonts/' + name, size)
def text(im, xy, s, size, fill=(255, 255, 255), edge=(0, 0, 0), ew=None, anchor='lm', shadow=.75, name='Anton.ttf', ang=0, track=0, grad=None, maxw=None):
    """big cover lettering: dark edge, soft shadow, optional vertical gradient (top colour, bottom colour)"""
    if maxw:
        while font(size, name).getlength(s) > maxw: size -= 2
    f = font(size, name); ew = size // 16 if ew is None else ew
    L = Image.new('L', im.size, 0); E = Image.new('L', im.size, 0)
    ImageDraw.Draw(E).text(xy, s, font=f, fill=255, stroke_width=ew, stroke_fill=255, anchor=anchor); ImageDraw.Draw(L).text(xy, s, font=f, fill=255, anchor=anchor)
    if ang: L = L.rotate(ang, Image.BICUBIC, center=xy); E = E.rotate(ang, Image.BICUBIC, center=xy)
    if shadow:
        sh = Image.new('L', im.size, 0); sh.paste(E, (size // 22, size // 14)); sh = sh.filter(ImageFilter.GaussianBlur(size / 11))
        im.paste((0, 0, 0), (0, 0), sh.point(lambda v: int(v * shadow)))
    if ew: im.paste(edge, (0, 0), E)
    if grad:
        x0, y0, x1, y1 = L.getbbox(); t = np.clip((np.arange(im.height) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
        im.paste(pil(np.broadcast_to(np.array(grad[0]) / 255 * (1 - t) + np.array(grad[1]) / 255 * t, (im.height, im.width, 3))), (0, 0), L)
    else: im.paste(fill, (0, 0), L)
    return size

def marker(im, pts, col=(235, 20, 20), w=26, seed=1, shadow=.6):
    """felt pen stroke through the points (slightly uneven width)"""
    g = np.random.default_rng(seed); pts = np.array(pts, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    n = int(t[-1] / 3); q = np.linspace(0, t[-1], n); x, y = np.interp(q, t, pts[:, 0]), np.interp(q, t, pts[:, 1])
    wob = np.interp(np.arange(n), np.arange(0, n + 60, 60), g.uniform(.8, 1.12, len(np.arange(0, n + 60, 60))))
    L = Image.new('L', im.size, 0); d = ImageDraw.Draw(L)
    for a, b, k in zip(x, y, wob): r = w / 2 * k; d.ellipse([a - r, b - r, a + r, b + r], fill=255)
    if shadow:
        s = Image.new('L', im.size, 0); s.paste(L, (6, 9)); s = s.filter(ImageFilter.GaussianBlur(9)); im.paste((0, 0, 0), (0, 0), s.point(lambda v: int(v * shadow)))
    im.paste(col, (0, 0), L.filter(ImageFilter.GaussianBlur(1)))
def ring(cx, cy, rx, ry, a0=-60, turn=395, tilt=-8, drift=.07):
    t = np.radians(np.linspace(a0, a0 + turn, 140)); k = 1 + drift * np.linspace(-.5, .5, 140); c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    x, y = rx * k * np.cos(t), ry * k * np.sin(t); return np.c_[cx + x * c - y * s, cy + x * s + y * c]
def arrow(im, a, b, bend=.18, w=30, head=95, col=(235, 20, 20)):
    a, b = np.array(a, float), np.array(b, float); d = b - a; n = np.array([-d[1], d[0]]); c = (a + b) / 2 + n * bend
    t = np.linspace(0, 1, 60)[:, None]; q = (1 - t) ** 2 * a + 2 * t * (1 - t) * c + t * t * b; e = q[-1] - q[-5]; g = np.arctan2(e[1], e[0])
    h = [b - head * np.array([np.cos(g + s), np.sin(g + s)]) for s in (.55, -.55)]
    marker(im, q, col, w, 2); marker(im, [h[0], b, h[1]], col, w, 3)

def save(im, n):
    im = im.resize((1280, 720), Image.LANCZOS) if im.size != (1280, 720) else im
    os.makedirs(R + 'covers/out', exist_ok=True); im.save(R + f'covers/out/{n}.png'); q = 94
    while True:
        im.save(R + f'covers/out/{n}.jpg', quality=q, subsampling=0)
        if os.path.getsize(R + f'covers/out/{n}.jpg') < 1.95e6: break
        q -= 2
    print(n, 'jpg', os.path.getsize(R + f'covers/out/{n}.jpg') // 1024, 'KB')

def three(panels, n, gap=20, size=250, labels=None):
    """three vertical photos with white bars and one big number each"""
    w = (W - 2 * gap) / 3; im = Image.new('RGB', (W, H), (255, 255, 255))
    for k, a in enumerate(panels):
        x0, x1 = round(k * (w + gap)), round(k * (w + gap) + w)
        im.paste(pil(cv2.resize(a, (x1 - x0, H), interpolation=cv2.INTER_AREA)), (x0, 0))
    for k, (s, y, fill) in enumerate(labels):
        text(im, (k * (w + gap) + w / 2, y), s, size, fill=fill, anchor='mm', ew=16, maxw=w - 70)
    save(im, n); return im
PW, PH = 840, 1440
