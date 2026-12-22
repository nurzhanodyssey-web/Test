"""drawn textures (papers, signs, plaques, posters) for video 3 -> assets/tex3"""
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O = R + "/assets/tex3/"
UB = "/usr/share/fonts/opentype/urw-base35/"
FN = {"B": UB + "NimbusSans-Bold.otf", "R": UB + "NimbusSans-Regular.otf", "M": R + "/assets/fonts/PermanentMarker.ttf", "S": R + "/assets/fonts/PlayfairDisplay.ttf",
      "T": R + "/assets/fonts/SpecialElite.ttf", "C": R + "/assets/fonts/Caveat.ttf", "A": R + "/assets/fonts/Anton.ttf", "Z": UB + "NimbusRoman-Regular.otf", "ZB": UB + "NimbusRoman-Bold.otf"}


def F(k, s):
    return ImageFont.truetype(FN[k], int(s))


def paper(w, h, col=(244, 240, 228), seed=1, n=9):
    import numpy as np
    r = np.random.default_rng(seed)
    a = np.array(col, np.float32)[None, None] + r.normal(0, n * 0.35, (h, w, 1))
    b = Image.fromarray((r.random((h // 24 + 1, w // 24 + 1)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
    a = a + (np.asarray(b, np.float32)[..., None] / 255 - 0.5) * n
    return Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGB")


def T(d, s, x, y, k, size, col=(25, 25, 30), anchor="mm", **kw):
    d.text((x, y), s, font=F(k, size), fill=col, anchor=anchor, **kw)


def stamp(im, s, x, y, size, col, rot, k="B"):
    f = F(k, size)
    w = int(f.getlength(s)) + 60
    L = Image.new("RGBA", (w, int(size * 1.7)), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((5, 5, w - 6, L.height - 6), 12, outline=(*col, 225), width=8)
    d.text((w / 2, L.height / 2), s, font=f, fill=(*col, 225), anchor="mm")
    L = L.rotate(rot, Image.BICUBIC, expand=True)
    im.paste(L, (int(x - L.width / 2), int(y - L.height / 2)), L)


def permit():
    im = paper(840, 1188)
    d = ImageDraw.Draw(im)
    T(d, "CITY OF SLAVKOV", 420, 90, "ZB", 44)
    d.line((90, 130, 750, 130), fill=(40, 40, 50), width=4)
    T(d, "BUILDING PERMIT", 420, 205, "ZB", 76)
    T(d, "for the construction of a new", 420, 300, "Z", 42)
    T(d, "BIKE PATH", 420, 420, "B", 128, (20, 90, 40))
    # bicycle
    c = (20, 90, 40)
    for x in (300, 540):
        d.ellipse((x - 75, 575, x + 75, 725), outline=c, width=11)
    for a, b in (((300, 650), (385, 560)), ((385, 560), (500, 560)), ((500, 560), (540, 650)), ((385, 560), (420, 650)), ((300, 650), (420, 650)), ((420, 650), (500, 560)), ((385, 560), (372, 528)), ((350, 526), (395, 526)), ((500, 560), (490, 520)), ((490, 520), (530, 512))):
        d.line((*a, *b), fill=c, width=11)
    for i, y in enumerate(range(800, 1010, 42)):
        d.line((90, y, 750 - (180 if i == 4 else 0), y), fill=(150, 150, 155), width=9)
    stamp(im, "APPROVED", 560, 1010, 74, (190, 20, 30), 14)
    T(d, "J. Novak", 230, 1075, "C", 82, (30, 40, 130))
    im.save(O + "permit.png")


def plaque():
    im = Image.new("RGB", (900, 560), (176, 137, 66))
    d = ImageDraw.Draw(im)
    for y in range(0, 560, 2):
        k = int(10 * random.random())
        d.line((0, y, 900, y), fill=(176 + k, 137 + k, 66 + k))
    d.rounded_rectangle((22, 22, 877, 537), 18, outline=(70, 48, 18), width=6)
    T(d, "AMERICA", 450, 150, "ZB", 150, (45, 30, 10))
    T(d, "2016", 450, 268, "Z", 62, (45, 30, 10))
    T(d, "18-carat gold, fully working", 450, 360, "Z", 58, (45, 30, 10))
    T(d, "Please book your 3 minutes", 450, 455, "Z", 50, (45, 30, 10))
    im.save(O + "plaque.png")


def sign_wc():
    im = Image.new("RGB", (700, 420), (22, 30, 60))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, 685, 405), 18, outline=(214, 178, 96), width=6)
    T(d, "AMERICA", 350, 130, "ZB", 118, (232, 200, 120))
    T(d, "one visitor at a time", 350, 250, "Z", 56, (232, 220, 190))
    T(d, "3 minutes", 350, 330, "ZB", 66, (232, 200, 120))
    im.save(O + "sign_wc.png")


def blueprint():
    """vault floor plan, white on blue"""
    W, H = 1500, 1050
    im = paper(W, H, (28, 62, 128), 3, 10)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 50):
        d.line((x, 0, x, H), fill=(44, 82, 150), width=1 + (x % 250 == 0))
    for y in range(0, H, 50):
        d.line((0, y, W, y), fill=(44, 82, 150), width=1 + (y % 250 == 0))
    w = (225, 235, 250)
    L = lambda *a, k=6: d.line(a, fill=w, width=k)  # noqa: E731
    d.rectangle((25, 25, W - 25, H - 25), outline=w, width=5)
    d.rectangle((120, 150, 760, 760), outline=w, width=14)
    d.rectangle((150, 180, 730, 730), outline=w, width=3)
    for i in range(15):                                             # boxes along the walls
        d.rectangle((160 + 38 * i, 190, 192 + 38 * i, 232), outline=w, width=2)
        d.rectangle((160 + 38 * i, 680, 192 + 38 * i, 722), outline=w, width=2)
    for i in range(11):
        d.rectangle((160, 240 + 39 * i, 202, 272 + 39 * i), outline=w, width=2)
    d.rectangle((690, 390, 790, 520), fill=(28, 62, 128))
    d.arc((560, 260, 820, 520), 0, 90, fill=w, width=4)
    L(690, 390, 690, 520, k=5)
    L(760, 390, 1130, 390); L(760, 520, 1130, 520); L(1130, 390, 1130, 200); L(1240, 520, 1130, 520); L(1240, 520, 1240, 200); L(1130, 200, 1240, 200)
    for i in range(7):
        L(1130, 225 + 24 * i, 1240, 225 + 24 * i, k=2)
    T(d, "VAULT", 440, 455, "B", 74, w)
    T(d, "189 BOXES", 440, 520, "R", 32, w)
    T(d, "CORRIDOR", 945, 455, "R", 34, w)
    T(d, "STAIRS", 1185, 170, "R", 28, w)
    for x, y, t in ((735, 340, "1"), (820, 455, "2"), (640, 610, "3"), (300, 300, "4"), (560, 330, "5")):
        d.ellipse((x - 24, y - 24, x + 24, y + 24), outline=(255, 215, 90), width=5)
        T(d, t, x, y, "B", 30, (255, 215, 90))
    L(120, 830, 760, 830, k=3); L(120, 815, 120, 845, k=3); L(760, 815, 760, 845, k=3)
    T(d, "8.40 m", 440, 862, "R", 32, w)
    T(d, "LEVEL  -2", 1290, 940, "B", 46, w)
    T(d, "DIAMOND CENTER", 1240, 885, "R", 34, w)
    im.save(O + "blueprint.png")


def cal():
    """wall calendar, February 2003"""
    W, H = 1400, 1150
    im = paper(W, H, (250, 248, 242), 5, 5)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 230), fill=(200, 28, 42))
    T(d, "FEBRUARY", 80, 122, "B", 120, (255, 255, 255), "lm")
    T(d, "2003", W - 80, 122, "R", 120, (255, 225, 225), "rm")
    names = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    cw, ch, y0 = (W - 100) / 7, 160, 330
    for i, n in enumerate(names):
        T(d, n, 50 + cw * (i + 0.5), 285, "B", 38, (200, 28, 42) if i > 4 else (90, 90, 95))
    for k in range(1, 29):
        c = (5 + k - 1) % 7                                         # 1 February 2003 was a Saturday
        r = (5 + k - 1) // 7
        x, y = 50 + cw * c, y0 + ch * r
        d.rectangle((x, y, x + cw, y + ch), outline=(205, 203, 198), width=3)
        T(d, str(k), x + cw / 2, y + ch / 2 + (6 if k != 14 else 0), "B", 82, (200, 28, 42) if c > 4 else (35, 35, 40))
        if k == 14:                                                 # a heart round the 14th
            import math
            pts = [(x + cw / 2 + 4.6 * 16 * math.sin(t) ** 3, y + ch / 2 + 6 - 4.2 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [i / 60 * 2 * math.pi for i in range(61)]]
            d.line(pts, fill=(225, 40, 70), width=8, joint="curve")
    im.save(O + "cal.png")


def note_saddam():
    """hand-written order; a drawn prop, not the historical paper"""
    W, H = 840, 1100
    im = paper(W, H, (236, 226, 198), 8, 14)
    d = ImageDraw.Draw(im)
    for y in range(250, 1000, 74):
        d.line((70, y, W - 70, y), fill=(196, 188, 168), width=2)
    ink = (22, 32, 92)
    T(d, "To the Central Bank", 90, 170, "C", 80, ink, "lm")
    T(d, "Give him", 90, 395, "C", 150, ink, "lm")
    T(d, "the money.", 90, 540, "C", 150, ink, "lm")
    import math
    pts = [(420 + 3.1 * i, 850 + 46 * math.sin(i / 6.5) * math.exp(-((i - 45) / 60) ** 2) + 18 * math.sin(i / 2.1) * (i < 70)) for i in range(110)]
    d.line(pts, fill=ink, width=6, joint="curve")
    d.line((410, 905, 770, 890), fill=ink, width=5)
    im.save(O + "note_iq.png")


def damask():
    """green silk wall covering: ogee vines with a pomegranate palmette, half-drop repeat (6 x 3)"""
    import math
    import numpy as np
    from PIL import ImageChops
    K = 2                                                    # supersampling
    cw, ch = 340 * K, 680 * K                                # half-drop cell
    TW, TH = cw * 2, ch                                      # smallest tile
    base = Image.new("L", (TW * 3, TH * 3), 0)
    d = ImageDraw.Draw(base)

    def poly(pts, f):
        d.polygon([(float(x), float(y)) for x, y in pts], fill=f)

    def leaf(cx, cy, r, a, w=0.34, bend=0.0, f=255, rib=70):
        """curved leaf from (cx, cy), length r, direction a (0 = up, clockwise), bend in rad over its length"""
        n = 40
        x, y, ang = cx, cy, a
        L_, R_, C_ = [], [], []
        for i in range(n + 1):
            t = i / n
            hw = r * w * (math.sin(math.pi * min(1, t * 0.97 + 0.02)) ** 0.85) * (1 - 0.35 * t)
            nx, ny = math.cos(ang), math.sin(ang)            # normal to the direction (sin a, -cos a)
            L_.append((x - nx * hw, y - ny * hw))
            R_.append((x + nx * hw, y + ny * hw))
            C_.append((x, y))
            x += math.sin(ang) * r / n
            y -= math.cos(ang) * r / n
            ang += bend / n
        poly(L_ + R_[::-1], f)
        if rib is not None:
            d.line(C_[3:-5], fill=rib, width=max(2, int(r * 0.030)), joint="curve")

    def tear(cx, cy, a, b, n=0, amp=0.0, f=255, sharp=0.35):
        pts = []
        for i in range(361):
            t = 2 * math.pi * i / 360
            q = 1 + (amp * abs(math.sin(n * t / 2)) if n else 0)
            c = math.cos(t)
            pts.append((cx + a * math.sin(t) * q * (1 - 0.30 * max(0, c) ** 2), cy - b * c * q * (1 + sharp * max(0, c) ** 5)))
        poly(pts, f)

    def motif(cx, cy, k):
        u = cw * k
        for sx in (-1, 1):                                   # acanthus leaves behind the fruit
            leaf(cx + sx * 0.02 * u, cy + 0.40 * u, 0.62 * u, sx * 1.25, 0.20, -sx * 1.55)
            leaf(cx + sx * 0.03 * u, cy + 0.36 * u, 0.66 * u, sx * 0.80, 0.19, -sx * 0.75)
            leaf(cx + sx * 0.02 * u, cy + 0.44 * u, 0.40 * u, sx * 1.85, 0.22, -sx * 1.2)
            leaf(cx + sx * 0.02 * u, cy + 0.50 * u, 0.30 * u, sx * 2.45, 0.24, sx * 1.1)
        leaf(cx, cy + 0.46 * u, 0.34 * u, math.pi, 0.22, 0)
        tear(cx, cy, 0.36 * u, 0.40 * u, 0, 0, 0)            # dark gap round the fruit
        tear(cx, cy, 0.315 * u, 0.355 * u, 22, 0.085, 255)
        tear(cx, cy, 0.255 * u, 0.295 * u, 0, 0, 45)
        tear(cx, cy + 0.005 * u, 0.225 * u, 0.262 * u, 0, 0, 255)
        tear(cx, cy + 0.010 * u, 0.185 * u, 0.220 * u, 0, 0, 60)
        for r_ in range(-3, 4):                              # seeds
            for c_ in range(-3, 4):
                x, y = (c_ + (r_ % 2) * 0.5) * 0.062 * u, r_ * 0.054 * u
                if (x / (0.150 * u)) ** 2 + (y / (0.185 * u)) ** 2 < 1:
                    q = 0.021 * u
                    poly([(cx + x, cy + y - q * 1.25 + 0.012 * u), (cx + x + q, cy + y + 0.012 * u), (cx + x, cy + y + q * 1.25 + 0.012 * u), (cx + x - q, cy + y + 0.012 * u)], 255)
        for a, r_ in ((0, 0.30), (0.62, 0.23), (-0.62, 0.23)):   # crown
            leaf(cx, cy - 0.40 * u, r_ * u, a, 0.20, a * 0.7)

    def small(cx, cy, k):
        u = cw * k
        for a, r_, b in ((0, 0.26, 0), (0.75, 0.22, 0.5), (-0.75, 0.22, -0.5), (1.6, 0.17, 0.9), (-1.6, 0.17, -0.9), (math.pi, 0.18, 0)):
            leaf(cx, cy, r_ * u, a, 0.24, b)
        d.ellipse((cx - 0.05 * u, cy - 0.05 * u, cx + 0.05 * u, cy + 0.05 * u), fill=60)

    for i in range(-1, 8):                                   # vines
        for s_ in (1,):
            pts, lf = [], []
            for q in range(0, 3 * TH + 1, 6):
                x = i * cw + cw * (0.5 + 0.40 * math.cos(2 * math.pi * q / ch + (i % 2) * math.pi))
                pts.append((x, q))
            d.line(pts, fill=230, width=int(0.040 * cw), joint="curve")
            d.line(pts, fill=70, width=int(0.010 * cw), joint="curve")
            for q in range(0, 3 * 8 + 1):
                y = (q + 0.5) * ch / 8
                ph = 2 * math.pi * y / ch + (i % 2) * math.pi
                x = i * cw + cw * (0.5 + 0.40 * math.cos(ph))
                sl = -0.40 * cw * math.sin(ph) * 2 * math.pi / ch
                a = math.atan2(-sl, 1.0)
                for sx in (-1, 1):
                    leaf(x, y, 0.125 * cw, a + sx * 0.75, 0.26, sx * 0.5, 230, None)
    for i in range(-1, 8):
        for j in range(-1, 4):
            motif(i * cw, j * ch + (i % 2) * ch / 2, 0.86)
    L = base.crop((TW, TH, TW * 2, TH * 2))
    N_ = 2040
    t = L.resize((TW // K, TH // K), Image.LANCZOS)
    big = Image.new("L", (N_, N_))
    for x in range(0, N_, t.width):
        for y in range(0, N_, t.height):
            big.paste(t, (x, y))
    a = np.asarray(big.resize((2048, 2048), Image.LANCZOS), np.float32) / 255
    H, W = a.shape
    r = np.random.default_rng(2)
    th = r.normal(0, 1, (H, 1)) * 0.8 + r.normal(0, 1, (1, W)) * 0.8 + r.normal(0, 1, (H, W)) * 1.2
    yy = np.arange(H)[:, None]
    satin = 1.0 + 0.05 * np.sin(yy * math.pi / 2) * a
    c0, c1 = np.array((44, 74, 58), np.float32), np.array((72, 106, 82), np.float32)
    im = (c0 + (c1 - c0) * a[..., None]) * satin[..., None] + th[..., None] * 2.0
    Image.fromarray(im.clip(0, 255).astype("uint8")).save(O + "damask.jpg", quality=92)


def scr_code():
    """tall terminal log, 1240 x 2880 (four screens of 1240 x 720)"""
    import random
    r = random.Random(7)
    im = Image.new("RGB", (1240, 2880), (3, 10, 6))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/NimbusMonoPS-Bold.otf", 25)
    y, k = 12, 0
    w = ["core.net", "ledger", "acct", "swift.srv", "queue", "node", "auth", "printer01", "vault", "msgs", "relay", "patch"]
    while y < 2870:
        t = r.random()
        if k % 24 == 11:
            s, c = "> ACCESS GRANTED " + "=" * 40, (150, 255, 170)
        elif k % 24 == 19:
            s, c = "> user: administrator   session: 0x%06X" % r.randrange(1 << 24), (240, 250, 240)
        elif t < 0.4:
            s, c = "%08x  " % r.randrange(1 << 32) + " ".join("%02x" % r.randrange(256) for _ in range(r.randint(10, 18))), (42, 160, 78)
        elif t < 0.75:
            s, c = "[%02d:%02d:%02d] %s/%s ... ok" % (r.randrange(24), r.randrange(60), r.randrange(60), r.choice(w), r.choice(w)), (70, 214, 110)
        else:
            s, c = "    if (%s.%s != %d) { %s(); }" % (r.choice(w)[:6], r.choice(["len", "id", "state"]), r.randrange(99), r.choice(["skip", "copy", "wipe", "hide"])), (58, 190, 96)
        d.text((22, y), s, font=f, fill=c)
        y += 30
        k += 1
    im.save(O + "scr_code.png")


def scr_xfer():
    """payment orders on a terminal"""
    im = Image.new("RGB", (1240, 720), (7, 14, 30))
    d = ImageDraw.Draw(im)
    B = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf"
    f1, f2, f3 = (ImageFont.truetype(B, q) for q in (44, 30, 62))
    d.rectangle((0, 0, 1240, 78), fill=(16, 60, 124))
    d.text((30, 14), "PAYMENT ORDERS", font=f1, fill=(255, 255, 255))
    d.text((900, 24), "04 FEB 2016", font=f2, fill=(190, 215, 250))
    am = [20, 25, 30, 20, 81, 145, 54, 38, 62]
    for k, a in enumerate(am):
        y = 100 + 52 * k
        if k % 2:
            d.rectangle((0, y - 6, 1240, y + 44), fill=(11, 21, 42))
        d.text((30, y), "#%02d" % (k + 1), font=f2, fill=(110, 140, 190))
        d.text((130, y), "FEDERAL RESERVE, NEW YORK", font=f2, fill=(205, 220, 240))
        d.text((960, y), "$%d,%03d,%03d" % (a, (k * 137) % 1000, 0), font=f2, fill=(110, 240, 140), anchor="ra") if False else d.text((985, y), "$%d,000,000" % a, font=f2, fill=(110, 240, 140), anchor="ra")
        d.text((1210, y), "SENT", font=f2, fill=(255, 208, 70), anchor="ra")
    d.rectangle((0, 590, 1240, 720), fill=(12, 34, 74))
    d.text((30, 625), "35 orders", font=f1, fill=(190, 215, 250))
    d.text((1210, 614), "$951,000,000", font=f3, fill=(120, 255, 150), anchor="ra")
    im.save(O + "scr_xfer.png")


def scr_map():
    """dotted world map with links"""
    import json
    import math
    from PIL import Image as I_
    W, H = 1240, 720
    g = I_.new("L", (W, H), 0)
    d = ImageDraw.Draw(g)
    P = lambda lo, la: ((lo + 180) / 360 * W, (84 - la) / 146 * H)  # noqa: E731
    for ft in json.load(open(os.path.join(os.path.dirname(O.rstrip("/")), "geo", "ne_50m_countries.geojson")))["features"]:
        ge = ft["geometry"]
        for poly in ([ge["coordinates"]] if ge["type"] == "Polygon" else ge["coordinates"]):
            d.polygon([P(*q[:2]) for q in poly[0]], fill=255)
    im = I_.new("RGB", (W, H), (4, 12, 18))
    e = ImageDraw.Draw(im)
    for y in range(6, H, 11):
        for x in range(6, W, 11):
            if g.getpixel((x, y)) > 128:
                e.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(24, 120, 96))
    N = {"dhaka": (90.4, 23.8), "ny": (-74, 40.7), "manila": (121, 14.6), "colombo": (79.9, 6.9), "py": (125.7, 39.0)}
    for a, b, c in (("py", "dhaka", (255, 70, 60)), ("dhaka", "ny", (120, 255, 150)), ("ny", "manila", (255, 205, 70)), ("ny", "colombo", (255, 205, 70))):
        (x0, y0), (x1, y1) = P(*N[a]), P(*N[b])
        pts = []
        for i in range(61):
            t = i / 60
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 0.24 * math.hypot(x1 - x0, y1 - y0) * 4 * t * (1 - t)))
        e.line(pts, fill=c, width=5, joint="curve")
    for x, y in (P(*v) for v in N.values()):
        e.ellipse((x - 10, y - 10, x + 10, y + 10), fill=(255, 255, 255))
        e.ellipse((x - 20, y - 20, x + 20, y + 20), outline=(255, 255, 255), width=3)
    im.save(O + "scr_map.png")


def scr_err():
    """printer panel"""
    im = Image.new("RGB", (512, 192), (60, 6, 6))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf", 92)
    d.text((256, 98), "ERROR", font=f, fill=(255, 235, 225), anchor="mm")
    im.save(O + "scr_err.png")


def felt():
    """roulette betting layout on green felt, 2400 x 1100"""
    import numpy as np
    W, H = 2400, 1100
    im = Image.new("RGB", (W, H), (14, 92, 54))
    d = ImageDraw.Draw(im)
    B = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf"
    f = ImageFont.truetype(B, 92)
    red = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
    x0, y0, cw, ch, g = 250, 60, 150, 200, (232, 222, 170)

    def put(s, cx, cy, fnt=f, rot=90, fill=(255, 255, 255)):
        t = Image.new("RGBA", (700, 700))
        ImageDraw.Draw(t).text((350, 350), s, font=fnt, fill=fill, anchor="mm")
        t = t.rotate(rot, resample=Image.BICUBIC)
        im.paste(t, (int(cx - 350), int(cy - 350)), t)
    d.rectangle((x0 - 150, y0, x0, y0 + 3 * ch), fill=(18, 120, 62), outline=g, width=7)
    put("0", x0 - 75, y0 + 1.5 * ch)
    for c in range(12):
        for r in range(3):
            n = 3 * c + 3 - r
            x, y = x0 + c * cw, y0 + r * ch
            d.rectangle((x, y, x + cw, y + ch), outline=g, width=7)
            d.ellipse((x + 16, y + 22, x + cw - 16, y + ch - 22), fill=(176, 22, 28) if n in red else (20, 20, 22))
            put(str(n), x + cw / 2, y + ch / 2)
    for r in range(3):
        x, y = x0 + 12 * cw, y0 + r * ch
        d.rectangle((x, y, x + cw, y + ch), outline=g, width=7)
        put("2 to 1", x + cw / 2, y + ch / 2, ImageFont.truetype(B, 54))
    for k, s_ in enumerate(("1st 12", "2nd 12", "3rd 12")):
        d.rectangle((x0 + 4 * cw * k, y0 + 3 * ch, x0 + 4 * cw * (k + 1), y0 + 3 * ch + 150), outline=g, width=7)
        put(s_, x0 + 4 * cw * (k + 0.5), y0 + 3 * ch + 75, f, 0)
    for k, s_ in enumerate(("1 to 18", "EVEN", "", "", "ODD", "19 to 36")):
        a = (x0 + 2 * cw * k, y0 + 3 * ch + 150, x0 + 2 * cw * (k + 1), y0 + 3 * ch + 310)
        d.rectangle(a, outline=g, width=7)
        cx, cy = (a[0] + a[2]) / 2, (a[1] + a[3]) / 2
        if k in (2, 3):
            d.polygon([(cx - 105, cy), (cx, cy - 58), (cx + 105, cy), (cx, cy + 58)], fill=(176, 22, 28) if k == 2 else (20, 20, 22))
        else:
            put(s_, cx, cy, ImageFont.truetype(B, 66), 0)
    a = np.asarray(im, np.float32)
    r = np.random.default_rng(3)
    a = a * (1 + 0.05 * r.normal(0, 1, (H, W, 1)))
    Image.fromarray(a.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.7)).save(O + "felt.jpg", quality=92)


def sign_dept():
    """engraved wall sign"""
    im = Image.new("RGB", (2000, 300), (92, 20, 22))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf", 132)
    d.rectangle((14, 14, 1985, 285), outline=(232, 196, 104), width=10)
    d.text((1000, 152), "BANK ROBBERY DEPT.", font=f, fill=(240, 208, 120), anchor="mm")
    im.save(O + "sign_dept.png")


def eom():
    """employee of the month frame"""
    im = Image.new("RGB", (600, 760), (244, 238, 222))
    d = ImageDraw.Draw(im)
    B = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf"
    d.rectangle((20, 20, 579, 739), outline=(150, 110, 40), width=8)
    d.text((300, 80), "EMPLOYEE", font=ImageFont.truetype(B, 62), fill=(110, 20, 20), anchor="mm")
    d.text((300, 142), "OF THE MONTH", font=ImageFont.truetype(B, 50), fill=(110, 20, 20), anchor="mm")
    d.rectangle((110, 200, 490, 620), fill=(166, 182, 198))
    d.pieslice((140, 430, 460, 820), 180, 360, fill=(38, 42, 52))
    d.ellipse((210, 250, 390, 480), fill=(38, 42, 52))
    d.rectangle((110, 620, 490, 720), fill=(244, 238, 222))
    d.text((300, 372), "?", font=ImageFont.truetype(B, 130), fill=(230, 232, 238), anchor="mm")
    d.text((300, 676), "$1,500,000,000", font=ImageFont.truetype(B, 50), fill=(20, 110, 50), anchor="mm")
    im.save(O + "eom.png")


def insert_coin():
    im = Image.new("RGB", (700, 220), (12, 12, 14))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf", 96)
    d.text((350, 112), "INSERT COIN", font=f, fill=(255, 208, 60), anchor="mm")
    im.save(O + "insert_coin.png")


if __name__ == "__main__":
    import sys
    G = globals()
    for n in (sys.argv[1:] or ["permit", "plaque", "sign_wc"]):
        G[n]()
        print(n)
