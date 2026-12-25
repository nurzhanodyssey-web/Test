"""Paint-style people of video 5: thick outline, big head, drawn in code, put on the frame like a paper cut-out.

d = Doll(coat="suit", coatc=(60, 70, 110), hat="bowler", ...); h = d.draw(c, x, y, H, a=(up, fore), b=(up, fore), walk=0.3, face="smile")
arm angles in degrees: 0 = hangs down, 90 = straight out, 180 = up; `fore` = angle of the forearm. Returns hand positions on the stage: h["a"], h["b"], h["head"]"""
import functools
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw

from flat import INK, Rz, Sc, Sp, T, edge, prem

SK, SK2, SK3 = (250, 214, 180), (214, 160, 116), (142, 96, 66)
Q = 2                                                                     # drawing size: units * S * Q


class Pen:
    def __init__(self, w, h, s, ox, oy):
        self.im = Image.new("RGBA", (int(w * s), int(h * s)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.s, self.ox, self.oy = s, ox, oy

    def p(self, pts):
        return [((x + self.ox) * self.s, (y + self.oy) * self.s) for x, y in pts]

    def blob(self, pts, col, o=9, ink=INK):
        q = self.p(pts)
        if o:
            self.d.line(q + q[:2], fill=ink, width=int(2 * o * self.s), joint="curve")
            for x, y in q:
                r = o * self.s
                self.d.ellipse((x - r, y - r, x + r, y + r), fill=ink)
        self.d.polygon(q, fill=col)

    def ell(self, x, y, rx, ry, col, o=9, ink=INK):
        for r, c in ((o, ink), (0, col)):
            if r or c is col:
                self.d.ellipse([v for a in self.p([(x - rx - r, y - ry - r), (x + rx + r, y + ry + r)]) for v in a], fill=c)

    def limb(self, pts, w, col, o=9, ink=INK):
        q = self.p(pts)
        for r, c in ((w / 2 + o, ink), (w / 2, col)):
            self.d.line(q, fill=c, width=int(2 * r * self.s), joint="curve")
            for x, y in q:
                k = r * self.s
                self.d.ellipse((x - k, y - k, x + k, y + k), fill=c)

    def line(self, pts, w=9, col=INK):
        q = self.p(pts)
        self.d.line(q, fill=col, width=max(1, int(w * self.s)), joint="curve")
        for x, y in (q[0], q[-1]):
            k = w * self.s / 2
            self.d.ellipse((x - k, y - k, x + k, y + k), fill=col)

    def arc(self, x, y, rx, ry, a0, a1, w=9, col=INK):
        self.line([(x + rx * math.cos(math.radians(a)), y + ry * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 14 if abs(a1 - a0) < 200 else 40)], w, col)


def curve(pts, n=10):
    """smooth closed outline through the points"""
    P = np.array(pts, float)
    o = []
    m = len(P)
    for i in range(m):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]
        for t in np.linspace(0, 1, n, endpoint=False):
            o.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return o


DEF = dict(skin=SK, hair="short", hairc=(70, 48, 34), hat=None, hatc=(40, 40, 46), band=(150, 30, 34), coat="suit", coatc=(62, 72, 104), shirt=(250, 250, 250), tie=(190, 30, 36), pants=None, shoe=(40, 34, 32), stache=None, beard=None, glasses=False, girl=False, fat=1.0, badge=None, apron=None)


@functools.lru_cache(700)
def _draw(key, pose, s):
    D = dict(DEF)
    D.update(key)
    face, eyes, look, a1, a2, b1, b2, l1, l2, tilt, back = pose
    W, H, ox, oy = 900, 1340, 450, 200
    P = Pen(W, H, s, ox, oy)
    f = D["fat"]
    coat, cc = D["coat"], D["coatc"]
    pants = D["pants"] or tuple(int(v * 0.72) for v in cc)
    long_ = coat in ("robe", "dress", "gown", "lab", "monk")
    # legs
    for sx, a in ((-1, l1), (1, l2)):
        r = math.radians(a)
        hx, hy = sx * 52 * f, 640
        fx, fy = hx + math.sin(r) * 270, hy + math.cos(r) * 270
        kx, ky = (hx + fx) / 2 + (16 if a > 8 else 0), (hy + fy) / 2
        if not long_ or abs(a) > 3 or coat in ("lab",):
            P.limb([(hx, hy), (kx, ky), (fx, fy)], 74, pants if coat != "dress" else D["skin"])
        P.ell(fx + 22 * sx if abs(a) < 3 else fx + 22, fy + 24, 62, 33, D["shoe"])

    def arm(sx, up, fore):
        r, q = math.radians(up), math.radians(fore)
        x, y = sx * 128 * f, 384
        ex, ey = x + sx * math.sin(r) * 140, y + math.cos(r) * 140
        hx, hy = ex + sx * math.sin(q) * 135, ey + math.cos(q) * 135
        P.ell(hx + sx * math.sin(q) * 16, hy + math.cos(q) * 16, 37, 37, D["skin"])
        P.limb([(x, y), (ex, ey), (hx, hy)], 66 if coat not in ("robe", "monk", "gown") else 88, cc)
        return hx + sx * math.sin(q) * 24, hy + math.cos(q) * 24
    hands = [None, None]
    if back & 1:
        hands[0] = arm(-1, a1, a2)
    if back & 2:
        hands[1] = arm(1, b1, b2)
    # body
    w = 138 * f
    if long_:
        bw = {"robe": 205, "gown": 260, "dress": 235, "lab": 176, "monk": 196}[coat] * (0.55 + 0.45 * f)
        by = {"lab": 815, "dress": 850}.get(coat, 915)
        P.blob(curve([(-w + 20, 322), (0, 300), (w - 20, 322), (w + 8, 420), (w * 0.98, 600), (bw, by), (0, by + 14), (-bw, by), (-w * 0.98, 600), (-w - 8, 420)]), cc)
    else:
        P.blob(curve([(-w + 20, 322), (0, 300), (w - 20, 322), (w + 8, 420), (w * 1.02, 560), (w * 1.04, 668), (0, 680), (-w * 1.04, 668), (-w * 1.02, 560), (-w - 8, 420)]), cc)
    lt = tuple(min(255, int(v * 1.28 + 14)) for v in cc)
    if coat in ("suit", "lab"):
        P.blob([(-52, 312), (52, 312), (0, 480)], D["shirt"], 0)
        if D["tie"]:
            P.blob([(-17, 322), (17, 322), (9, 350), (22, 440), (0, 474), (-22, 440), (-9, 350)], D["tie"], 0)
        P.line([(-52, 312), (0, 482)], 8)
        P.line([(52, 312), (0, 482)], 8)
        P.line([(0, 482), (0, 668 if coat == "suit" else 815)], 7)
        for y in (540, 600):
            P.ell(18, y, 8, 8, INK, 0)
    elif coat == "uniform":
        P.line([(0, 318), (0, 668)], 7)
        for y in (370, 440, 510, 580):
            P.ell(-34, y, 13, 13, (244, 204, 70), 4)
            P.ell(34, y, 13, 13, (244, 204, 70), 4)
        for sx in (-1, 1):
            P.blob([(sx * (w + 8), 322), (sx * (w - 72), 318), (sx * (w - 68), 350), (sx * (w + 12), 366)], (244, 204, 70), 6)
        P.blob([(-w, 610), (w, 610), (w, 646), (-w, 646)], (236, 232, 220), 5)
    elif coat == "sailor":
        P.blob([(-92, 306), (92, 306), (70, 400), (0, 470), (-70, 400)], (48, 82, 150), 6)
        P.blob([(-42, 306), (42, 306), (0, 410)], D["skin"], 5)
        P.blob([(-20, 440), (20, 440), (30, 520), (0, 500), (-30, 520)], INK, 0)
    elif coat in ("shirt", "tee"):
        P.arc(0, 300, 56, 40, 0, 180, 8)
        if coat == "shirt":
            P.line([(0, 344), (0, 668)], 6)
        P.blob([(-w * 1.04, 636), (w * 1.04, 636), (w * 1.04, 672), (-w * 1.04, 672)], (70, 46, 30), 5)
    elif coat in ("robe", "gown"):
        P.blob([(-60, 306), (60, 306), (26, 915), (-26, 915)], lt, 5)
        P.blob([(-w * 1.0, 590), (w * 1.0, 590), (w * 1.04, 632), (-w * 1.04, 632)], (236, 194, 70), 6)
    elif coat == "monk":
        P.arc(0, 318, 100, 56, 0, 180, 9)
        P.line([(-w, 604), (w, 604)], 20, (226, 206, 160))
        P.line([(30, 604), (44, 740)], 13, (226, 206, 160))
    elif coat == "dress":
        P.blob([(-48, 306), (48, 306), (0, 372)], D["skin"], 5)
        P.line([(-w * 0.98, 596), (w * 0.98, 596)], 14, lt)
    elif coat == "jacket":                                                  # 19th century coat with waistcoat
        P.blob([(-54, 306), (54, 306), (62, 668), (-62, 668)], D["shirt"], 6)
        P.blob([(-60, 316), (0, 356), (60, 316), (44, 372), (0, 356), (-44, 372)], D["tie"] or (250, 250, 250), 5)
        for y in (430, 490, 550, 610):
            P.ell(0, y, 8, 8, INK, 0)
    if D["apron"]:
        P.blob([(-90, 420), (90, 420), (118, 700), (-118, 700)], D["apron"], 7)
    if D["badge"]:
        P.ell(-70, 420, 26, 26, D["badge"], 6)
    # arms in front
    if not back & 1:
        hands[0] = arm(-1, a1, a2)
    if not back & 2:
        hands[1] = arm(1, b1, b2)
    head = Pen(W, H, s, ox, oy)
    Hd(head, D, face, eyes, look)
    im = P.im
    h = head.im
    if tilt:
        h = h.rotate(-tilt, Image.BICUBIC, center=(ox * s, (oy + 290) * s))
    im.alpha_composite(h)
    return im, hands


def Hd(P, D, face, eyes, look):
    """head: centre (0, 165)"""
    sk, hc = D["skin"], D["hairc"]
    hair, hat = D["hair"], D["hat"]
    if hair == "long" or D["girl"]:
        P.blob(curve([(-172, 120), (-130, -20), (0, -52), (130, -20), (172, 120), (186, 300), (120, 350), (0, 330), (-120, 350), (-186, 300)]), hc)
    if hair == "wig":
        for sx in (-1, 1):
            for y in (150, 205, 258):
                P.ell(sx * 158, y, 40, 32, hc)
    for sx in (-1, 1):
        P.ell(sx * 150, 180, 26, 34, sk)
    P.blob(curve([(-150, 150), (-112, 30), (0, -12), (112, 30), (150, 150), (128, 270), (62, 326), (-62, 326), (-128, 270)]), sk)
    if D["beard"]:
        P.blob(curve([(-146, 196), (-96, 236), (0, 226), (96, 236), (146, 196), (138, 300), (70, 388), (0, 410), (-70, 388), (-138, 300)]), D["beard"], 7)
    # hair on top
    if hair in ("short", "long", "side") or D["girl"]:
        P.blob(curve([(-154, 130), (-130, 10), (-30, -46), (90, -30), (150, 50), (156, 130), (120, 70), (40, 44), (-60, 62), (-120, 70)]), hc, 8)
    elif hair == "bald":
        for sx in (-1, 1):
            P.blob(curve([(sx * 146, 100), (sx * 166, 150), (sx * 154, 210), (sx * 130, 170)]), hc, 6)
    elif hair == "wig":
        P.blob(curve([(-160, 130), (-128, -14), (0, -66), (128, -14), (160, 130), (100, 52), (0, 26), (-100, 52)]), hc, 8)
    elif hair == "monk":
        P.blob(curve([(-156, 150), (-140, 60), (-104, 22), (-70, 40), (0, 46), (70, 40), (104, 22), (140, 60), (156, 150), (112, 92), (0, 80), (-112, 92)]), hc, 7)
    # eyes
    lx, ly = look
    for sx in (-1, 1):
        x, y = sx * 56, 148
        if eyes == "closed":
            P.arc(x, y - 4, 26, 18, 10, 170, 9)
        elif eyes == "dead":
            P.line([(x - 20, y - 20), (x + 20, y + 20)], 9)
            P.line([(x + 20, y - 20), (x - 20, y + 20)], 9)
        else:
            r = 34 if eyes == "wide" else 27
            P.ell(x, y, r, r * 1.12, (255, 255, 255), 6)
            P.ell(x + lx * 12, y + ly * 12, 12.5, 14, INK, 0)
            if eyes == "lazy":
                P.blob([(x - r - 6, y - r - 10), (x + r + 6, y - r - 10), (x + r + 6, y - 6), (x - r - 6, y - 6)], sk, 0)
                P.line([(x - r - 4, y - 6), (x + r + 4, y - 6)], 8)
        by, k = {"angry": (98, 20), "sad": (96, -16), "wow": (76, 0), "smile": (94, -4), "grin": (92, 12)}.get(face, (98, 2))
        P.line([(x - sx * 30, by + k), (x + sx * 32, by - k)], 11, hc if hair not in ("wig",) else (150, 140, 130))
    if D["glasses"]:
        for sx in (-1, 1):
            P.ell(sx * 56, 150, 44, 44, None, 0) if False else P.arc(sx * 56, 150, 46, 46, 0, 360, 10)
        P.line([(-12, 146), (12, 146)], 9)
    # nose
    P.arc(4, 186, 16, 20, -60, 110, 8)
    # mouth
    m = 252
    if face in ("smile", "side"):
        P.arc(0, m - 26, 58, 38, 20, 160, 10)
    elif face == "grin":
        P.blob(curve([(-66, m - 16), (0, m - 6), (66, m - 16), (44, m + 28), (0, m + 38), (-44, m + 28)]), (255, 255, 255), 7)
        P.line([(-52, m + 10), (52, m + 10)], 5)
    elif face in ("open", "wow"):
        P.ell(0, m + 4, 32 if face == "wow" else 40, 38 if face == "wow" else 28, (120, 26, 30), 7)
        P.ell(0, m + 22, 20, 11, (232, 110, 110), 0)
    elif face == "sad":
        P.arc(0, m + 32, 48, 34, 200, 340, 10)
    elif face == "angry":
        P.line([(-44, m + 12), (-14, m), (14, m + 6), (44, m)], 10)
    elif face == "sick":
        P.line([(-46, m + 6), (-22, m - 6), (0, m + 8), (22, m - 6), (46, m + 6)], 9)
    else:
        P.line([(-36, m), (36, m)], 10)
    if D["girl"]:
        for sx in (-1, 1):
            P.ell(sx * 92, 214, 20, 12, (246, 160, 150), 0)
    if D["stache"]:
        P.blob(curve([(-74, 236), (-30, 208), (0, 216), (30, 208), (74, 236), (34, 238), (0, 232), (-34, 238)]), D["stache"], 5)
    # hats
    c, b = D["hatc"], D["band"]
    if hat == "bowler":
        P.blob(curve([(-128, 40), (-118, -60), (0, -112), (118, -60), (128, 40)]), c)
        P.blob([(-128, 22), (128, 22), (128, 48), (-128, 48)], b, 0)
        P.blob(curve([(-190, 34), (-100, 52), (0, 56), (100, 52), (190, 34), (150, 76), (0, 84), (-150, 76)]), c)
    elif hat == "fedora":
        P.blob(curve([(-122, 40), (-104, -80), (-40, -92), (0, -70), (40, -92), (104, -80), (122, 40)]), c)
        P.blob([(-122, 8), (122, 8), (124, 44), (-124, 44)], b, 0)
        P.blob(curve([(-206, 44), (-100, 40), (0, 44), (100, 40), (206, 44), (150, 78), (0, 74), (-150, 78)]), c)
    elif hat == "top":
        P.blob([(-112, 40), (-124, -170), (124, -170), (112, 40)], c)
        P.blob([(-113, 0), (113, 0), (112, 40), (-112, 40)], b, 0)
        P.blob(curve([(-188, 30), (-100, 48), (0, 52), (100, 48), (188, 30), (150, 74), (0, 80), (-150, 74)]), c)
    elif hat == "flatcap":
        P.blob(curve([(-164, 44), (-150, -30), (-20, -76), (120, -52), (172, 10), (150, 50), (0, 40)]), c)
        P.blob(curve([(-60, 44), (60, 38), (190, 44), (196, 66), (60, 66)]), c)
    elif hat == "sailor":
        P.blob(curve([(-140, 20), (-150, -34), (0, -66), (150, -34), (140, 20)]), (250, 250, 250))
        P.blob([(-134, 10), (134, 10), (130, 50), (-130, 50)], (30, 42, 84), 7)
    elif hat == "officer":
        P.blob(curve([(-170, -10), (-120, -86), (0, -100), (120, -86), (170, -10), (110, 16), (-110, 16)]), c)
        P.blob([(-128, 4), (128, 4), (130, 44), (-130, 44)], b, 7)
        P.ell(0, 0, 24, 26, (244, 204, 70), 5)
        P.blob(curve([(-116, 48), (0, 40), (116, 48), (70, 84), (-70, 84)]), INK, 4)
    elif hat == "crown":
        P.blob([(-128, 40), (-146, -92), (-72, -26), (0, -120), (72, -26), (146, -92), (128, 40)], (246, 202, 56))
        for x, y in ((-146, -98), (0, -128), (146, -98)):
            P.ell(x, y, 16, 16, (220, 40, 50), 6)
        P.line([(-120, 12), (120, 12)], 10, (206, 150, 30))
    elif hat == "bicorne":
        P.blob(curve([(-250, 50), (-150, -40), (0, -140), (150, -40), (250, 50), (120, 30), (0, 20), (-120, 30)]), c)
        P.ell(-60, -30, 26, 26, (230, 40, 46), 5)
        P.ell(-60, -30, 14, 14, (255, 255, 255), 0)
        P.ell(-60, -30, 6, 6, (40, 70, 170), 0)
    elif hat == "tricorne":
        P.blob(curve([(-200, 44), (-150, -40), (0, -96), (150, -40), (200, 44), (80, 20), (0, 60), (-80, 20)]), c)
        P.line([(-190, 36), (-80, 14), (0, 52), (80, 14), (190, 36)], 9, (236, 194, 70))
    elif hat == "turban":
        P.blob(curve([(-164, 60), (-176, -40), (-90, -124), (40, -136), (150, -76), (174, 20), (156, 62), (0, 40)]), c)
        for k in range(3):
            P.line([(-160 + k * 50, 40 - k * 46), (20 + k * 30, -40 - k * 34), (150, -60 + k * 40)], 7, tuple(int(v * 0.72) for v in c))
        P.ell(0, 0, 24, 30, (230, 40, 46), 6)
        P.blob(curve([(-6, -30), (-26, -120), (0, -196), (26, -120), (6, -30)]), (250, 250, 250), 6)
    elif hat == "mitre":
        P.blob(curve([(-130, 50), (-150, -90), (0, -230), (150, -90), (130, 50)]), (250, 246, 232))
        P.line([(0, 40), (0, -190)], 26, (236, 194, 70))
        P.line([(-128, 28), (128, 28)], 26, (236, 194, 70))
    elif hat == "helmet":
        P.blob(curve([(-176, 60), (-166, -30), (-90, -100), (0, -116), (90, -100), (166, -30), (176, 60), (0, 40)]), c)
        P.line([(-170, 48), (0, 30), (170, 48)], 9)
    elif hat == "hood":
        P.blob(curve([(-196, 200), (-176, 20), (0, -90), (176, 20), (196, 200), (150, 330), (128, 200), (112, 60), (0, 14), (-112, 60), (-128, 200), (-150, 330)]), c)
    elif hat == "nurse":
        P.blob(curve([(-140, 46), (-120, -44), (0, -80), (120, -44), (140, 46), (0, 14)]), (250, 250, 250))
        P.line([(-22, -30), (22, -30)], 14, (220, 30, 36))
        P.line([(0, -52), (0, -8)], 14, (220, 30, 36))
    elif hat == "surgeon":
        P.blob(curve([(-150, 70), (-150, -20), (0, -84), (150, -20), (150, 70), (0, 44)]), (120, 190, 180))
    elif hat == "bonnet":
        P.blob(curve([(-184, 210), (-186, 40), (-80, -70), (80, -70), (186, 40), (184, 210), (138, 100), (90, 34), (0, 14), (-90, 34), (-138, 100)]), c)
        P.line([(-150, 250), (-40, 356)], 12, b)
        P.line([(150, 250), (40, 356)], 12, b)
    elif hat == "wreath":
        for k in range(9):
            a = math.radians(200 + k * 17.5)
            P.ell(150 * math.cos(a), 100 + 130 * math.sin(a), 30, 17, (90, 160, 70), 5)
    if D.get("mask"):
        P.blob(curve([(-140, 206), (0, 176), (140, 206), (120, 300), (0, 340), (-120, 300)]), (170, 216, 210), 7)


@functools.lru_cache(400)
def _sp(key, pose, s, e):
    im, hands = _draw(key, pose, s)
    bb = im.getbbox()
    a = prem(im.crop(bb))
    a = cv2.resize(a, (max(1, a.shape[1] // Q), max(1, a.shape[0] // Q)), interpolation=cv2.INTER_AREA)
    o, p = edge(a, e, sh=(6, 10), blur=8, k=0.36)
    S = Sp(o)
    S.k = s / Q                                                           # px per unit
    S.ox, S.oy = p - bb[0] / Q + 450 * S.k, p - bb[1] / Q + 200 * S.k        # where (0, 0) of the drawing is
    return S, hands


class Doll:
    def __init__(self, **k):
        self.key = tuple(sorted(k.items()))

    def w(self, **k):
        """the same person with something changed"""
        d = dict(self.key)
        d.update(k)
        return Doll(**d)

    def draw(self, c, x, y, h=600, a=(12, 6), b=(12, 6), face="smile", eyes="open", look=(0, 0), walk=None, tilt=0, rot=0.0, flip=False, alpha=1.0, back=0, e=8, k=1.0, z=1.0, hop=0.0, step=2, sy=1.0):
        """feet on (x, y), h px tall; walk = steps per second (None = stands)"""
        t = math.floor(c.t * 24 / step) * step / 24
        l1 = l2 = 0
        if walk:
            u = math.sin(2 * math.pi * walk * t)
            l1, l2 = round(26 * u), round(-26 * u)
            hop += abs(u) * 0.02
            rot += 2.0 * math.sin(2 * math.pi * walk * t)
        q = lambda v: int(round(v / 3.0) * 3)
        s = {0: 0.42, 1: 0.7, 2: 1.0}[0 if h < 330 else 1 if h < 640 else 2]
        S, hd = _sp(self.key, (face, eyes, (round(look[0], 1), round(look[1], 1)), q(a[0]), q(a[1]), q(b[0]), q(b[1]), l1, l2, int(round(tilt)), back), s * Q, max(2, int(e * s * 1000 / max(h, 1) * 0.9)) if e else 0)
        u = h * k / 945.0                                                 # stage px per unit
        M = T(x, y - hop * h) @ Rz(rot) @ Sc(-u if flip else u, u * sy) @ T(0, -945)
        S.draw(c.im, c.at(z) @ M @ Sc(1 / S.k) @ T(-S.ox, -S.oy), alpha)

        def st(p):
            v = M @ np.array([p[0], p[1], 1.0])
            return float(v[0]), float(v[1])
        return dict(a=st(hd[0]), b=st(hd[1]), head=st((0, 165)), top=st((0, -20)), mouth=st((0, 255)), chest=st((0, 450)), u=u, M=M)


# the cast
LUSTIG = Doll(hat="fedora", hatc=(74, 70, 78), band=(30, 30, 36), coat="suit", coatc=(58, 62, 78), tie=(150, 28, 40), hairc=(52, 38, 30))
DEALER = [Doll(hat="bowler", hatc=(44, 40, 44), coatc=(96, 74, 56), stache=(60, 44, 34), fat=1.25, tie=(40, 60, 110)), Doll(hat="flatcap", hatc=(110, 96, 74), coatc=(74, 92, 78), stache=(150, 110, 70), tie=(70, 40, 30)), Doll(hat="bowler", hatc=(70, 54, 44), coatc=(60, 64, 92), beard=(96, 70, 50), fat=1.15), Doll(hair="bald", hairc=(130, 120, 112), coatc=(110, 60, 56), glasses=True, tie=(30, 80, 60)), Doll(hat="fedora", hatc=(120, 104, 80), coatc=(120, 108, 90), stache=(40, 30, 26), tie=(130, 30, 30))]
CAPONE = Doll(hat="fedora", hatc=(236, 230, 214), band=(30, 30, 34), coatc=(110, 116, 128), tie=(200, 40, 46), fat=1.25, hairc=(36, 28, 26))
DEMARA = Doll(hat="officer", hatc=(246, 246, 246), band=(26, 34, 64), coat="uniform", coatc=(38, 50, 92), fat=1.2, hairc=(60, 40, 28))
SAILOR = Doll(hat="sailor", coat="sailor", coatc=(246, 246, 248), pants=(236, 236, 240))
MACG = Doll(coat="uniform", coatc=(186, 34, 42), pants=(240, 236, 224), hairc=(120, 74, 40), hat="bicorne", hatc=(34, 34, 44))
CAPT = Doll(coat="uniform", coatc=(38, 50, 92))
