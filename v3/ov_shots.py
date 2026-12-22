"""Text, numbers, arrows and marker notes on top of the 3D shots (one function per shot id)."""
import math

from ov3 import *  # noqa: F401,F403
from ov3 import BLK, GRN, H, RED, W, WHT, Cv, ease, font, money, ov, text_layer  # noqa: F401
from kit2 import D, sprite  # noqa: F401
from d2_a import slam, star  # noqa: F401
from d2_b import bubble

INK = (26, 28, 34)
MGRN = (0, 176, 60)                                                     # money green that also reads on the white floor


class Ov(D):
    """painter over a finished 3D frame"""

    def __init__(self, im, f, sh, trk):
        Cv.__init__(self, im, f, sh, trk)
        self.M = None


def cnt(c, v0, v1, t0, d, x, y, size=120, col=GRN, fmt=money, shadow=0.55, k="B", arrow=False, t1=None, ymin=None, side=0, top=None):
    """number that runs up; with ymin it stays inside the frame and its arrow hides while the thing below is still out of view;
    side: how far it steps to the left while the upper end of the thing (top) is as high as the number"""
    if c.t < t0:
        return
    tip = y + size * 0.62 + 118 * (size / 110)
    y0, y = y, max(y, ymin or size * 0.82)
    if side:
        q = min(1.0, max(0.0, (y + 0.36 * size + 40 - top) / 40))
        x -= side * q * q * (3 - 2 * q)
    c.text(c.count(v0, v1, t0, d, fmt), x, y, size, col, k, t0, shadow=shadow, t1=t1)
    if arrow:
        z = min(size / 110 * 0.8, (tip - y - size * 0.50) / 125)                 # not cut by the upper edge: the arrow gets shorter instead
        if ymin:
            z = min(size / 110 * 0.8, 1.2 * z) * min(1.0, max(0.0, 1 - (y - y0) / 70))
        if z > 0.25:
            c.arrow(x, tip, z, t0 + 0.12)


def above(c, txt, t0, p, off, size, side=0, ymin=88, ylo=850):
    """price above the thing on a column: off is where the thing ends (metres below the tracked point p). The price keeps inside the frame,
    gets a red arrow when there is room for one, and steps aside by side pixels while the thing itself is up there"""
    if c.t < t0:
        return
    top = p[1] + off * p[3]
    y = min(ylo, max(ymin, top - 0.36 * size - 130))
    room = top - y - 0.36 * size
    q = min(1.0, max(0.0, (30 - room) / 40))
    c.text(txt, p[0] - side * q * q * (3 - 2 * q), y, size, MGRN, "B", t0, shadow=0.0)
    z = min(0.85, (room - 30) / 122)
    if z > 0.4 and y < ylo:
        c.arrow(p[0], top - 14, z * min(1.0, (z - 0.4) / 0.12), t0 + 0.12)


def dim(c, a, b, s, t0, size=64, col=WHT, up=54, d=0.45, w=6):
    """dimension line with two arrow heads and a label above its middle"""
    q = c.k(t0, d, "io")
    if q <= 0:
        return
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    p, r = (mx + (a[0] - mx) * q, my + (a[1] - my) * q), (mx + (b[0] - mx) * q, my + (b[1] - my) * q)
    c.line([p, r], col, w, 1, True)
    an = math.atan2(r[1] - p[1], r[0] - p[0])
    for (x, y), s_ in ((p, 1), (r, -1)):
        for e in (0.5, -0.5):
            c.line([(x, y), (x + s_ * 30 * math.cos(an + e), y + s_ * 30 * math.sin(an + e))], col, w, 1, True)
    c.text(s, mx, my - up, size, col, "B", t0 + d * 0.6)


def bigmoney(c, s, t0, size=150, y=200, x=W / 2, col=GRN, step=0.0):
    c.text(s, x, y, size, col, "B", t0)


# ------------------------------------------------------------------ hook
@ov("choc")
def _(c):
    p = c.p("slab")
    c.price("$2", p[0], p[1] - 190, c.w("chocolate") + 0.1, 120)


@ov("push1b")
def _(c):
    p = c.p("cube")
    c.text("$1B", p[0], p[1] - 0.42 * p[3], 0.62 * p[3], RED, "B", c.w("billion") - 0.1)


@ov("tower64")
def _(c):
    t = c.w("sixty") - 0.02
    if c.t < t:
        return
    G = ["$64", ",000", ",000", ",000", ",000"]
    T = [t, c.w("trillion") - 0.30, c.w("trillion") - 0.16, c.w("trillion") - 0.02, c.w("trillion") + 0.12]
    size = 176
    L = [text_layer(g, "B", size, WHT, 0.8) for g in G]
    adv = [font("B", size).getlength(g) for g in G]
    x = W / 2 - sum(adv) / 2
    for l, a, t0 in zip(L, adv, T):
        q = c.k(t0, 0.22, "back")
        if c.t >= t0:
            c.put(l, x + a / 2, 850, min(1, q * 2), 0.55 + 0.45 * q)
        x += a


@ov("row")
def _(c):
    c.text("the most expensive thing", W / 2, 150, 104, INK, "B", c.w("most") - 0.08, shadow=0.0)
    c.text("ever stolen", W / 2, 272, 104, RED, "B", c.w("ever") - 0.05, shadow=0.0)


@ov("h_toilet")
def _(c):
    c.text("$6,000,000", 1440, 330, 110, GRN, "B", c.w("golden") + 0.15)


@ov("h_cop")
def _(c):
    t = c.w("fake") - 0.02
    c.note("fake!", 1370, 300, t, 150, 7)
    c.marker([(1290, 392), (1235, 440), (1175, 470), (1105, 482)], t + 0.18, 0.22, RED, 13)
    c.marker([(1150, 436), (1102, 482), (1158, 520)], t + 0.38, 0.12, RED, 13)


@ov("h_sandw")
def _(c):
    c.note("evidence", 1400, 235, c.w("sandwich") - 0.25, 110, 5)
    c.marker([(1290, 305), (1240, 350), (1180, 378), (1120, 390)], c.w("sandwich") + 0.02, 0.2, RED, 12)
    c.marker([(1168, 346), (1117, 390), (1172, 426)], c.w("sandwich") + 0.2, 0.12, RED, 12)


# ------------------------------------------------------------------ small thefts
@ov("beach_b")
def _(c):
    t = c.w("Hundreds") + 0.05
    n = int(round(500 * c.k(t, 1.5, "out")))
    if c.t > t:
        c.text(f"~{n} truckloads", W / 2, 1000, 104, INK, "B", t, shadow=0.0)


@ov("hotels")
def _(c):
    for k, t in ((0, c.w("suspected") - 0.05), (1, c.w("rival") - 0.05), (2, c.w("hotels") - 0.08)):
        p = c.p(f"h{k}")
        y = max(p[1] - 6, 262)
        c.arrow(p[0], y, 1.15, t)
        c.text("suspect", p[0], y - 196, 70, RED, "B", t + 0.08, shadow=0.0)


@ov("bridge")
def _(c):
    p = c.p("br")
    c.lab("10 tons", p[0] - 520, max(150, p[1] - 210), (p[0] - 150, p[1]), INK, c.w("ten") - 0.08, 92, "B", 6)


@ov("papers")
def _(c):
    p = c.p("paper")
    t = c.w("building") - 0.10
    c.note("fake", p[0] + 210, 150, t, 150, 6)
    c.marker([(p[0] + 150, 225), (p[0] + 80, 262), (p[0] + 30, 300)], t + 0.2, 0.2, RED, 12)
    c.marker([(p[0] + 34, 246), (p[0] + 26, 304), (p[0] + 88, 306)], t + 0.36, 0.12, RED, 12)


@ov("carryon")
def _(c):
    bubble(c, "carry on!", 760, 170, c.w("carry") - 0.12, 92, (-250, 150), k="B")


# ------------------------------------------------------------------ the golden toilet
@ov("t_ladder")
def _(c):
    c.text("2019", 330, 200, 150, INK, "B", c.w("2019") - 0.05, t1=c.w("installed") + 0.2, shadow=0.0)
    c.lab("18-carat gold", 1500, 330, (1165, 545), (255, 214, 96), c.w("eighteen") - 0.05, 100, "B", 6)


@ov("t_room")
def _(c):
    q = c.p("plq")
    if c.t < c.w("insured"):
        c.lab("“america”", q[0] + 330, q[1] - 150, (q[0] + 0.42 * q[3], q[1] - 0.10 * q[3]), WHT, c.w("America") - 0.05, 78, "B", 5)
    p = c.p("toilet")
    t = c.w("six") - 0.08
    cnt(c, 0, 6e6, t, 0.65, 1500, 400, 130, GRN)
    if c.t > t + 0.2:
        c.line([(1330, 480), (1330 + (p[0] + 110 - 1330) * c.k(t + 0.2, 0.3), 480 + (p[1] - 60 - 480) * c.k(t + 0.2, 0.3))], GRN, 6, 1, True)


@ov("t_queue")
def _(c):
    t = c.w("three") - 0.08
    s = max(0, 180 - int(max(0, c.t - t - 0.35) * 34))
    c.timer(f"{s // 60}:{s % 60:02d}", 430, 190, 170, t)


@ov("t_crash")
def _(c):
    c.cap("september 14, 2019, before dawn", 0.15)


@ov("t_rip")
def _(c):
    t = c.w("five") - 0.42
    s = int(300 * c.k(t + 0.12, 0.80, "lin"))
    c.timer(f"{s // 60}:{s % 60:02d}", 330, 180, 170, t)


@ov("t_flood")
def _(c):
    p = c.p("hole")
    if c.t > c.w("plumbed") - 0.05:
        c.note("still plumbed in", 425, 170, c.w("plumbed") - 0.1, 88, 4)


@ov("t_bars")
def _(c):
    c.text("98 kg of gold", W / 2, 190, 112, (255, 214, 96), "B", c.w("sold") - 0.05)


@ov("zeros")
def _(c):
    p = c.p("top")
    size, y = 120, p[1] - 150
    G = ["$6,000,000", ",000", ",000", ",000"]
    T = [0.04, c.w("add") - 0.04, c.w("some") + 0.04, c.w("zeros") + 0.10]
    adv = [font("B", size).getlength(g) for g in G]
    x = W - 90 - sum(adv)
    for i, (g, a, t0) in enumerate(zip(G, adv, T)):
        c.text(g, x + a / 2, y, size, INK if i == 0 else RED, "B", t0, shadow=0.0, d=0.18)
        x += a


# ------------------------------------------------------------------ hatton garden
@ov("hg_vault")
def _(c):
    p = c.p("door")
    c.cross(p[0], p[1], 0.62 * p[3], c.w("didn't") + 0.05, 0.16, RED, 0.10 * p[3])


@ov("hg_drill")
def _(c):
    a, b = c.p("w0"), c.p("w1")
    dim(c, a, b, "50 cm", c.w("half") - 0.05, 92, WHT, 74)


@ov("hg_boxes")
def _(c):
    t = c.w("seventy") - 0.08
    n = int(round(73 * c.k(t, 0.75, "out")))
    if c.t > t:
        c.text(str(n), 1500, 270, 300, WHT, "B", t)
        c.text("boxes", 1500, 440, 90, WHT, "R", t + 0.12)


@ov("hg_gems")
def _(c):
    p = c.p("bag")
    cnt(c, 0, 14e6, c.w("fourteen") - 0.06, 0.8, W / 2, 150, 150, GRN, lambda v: money(v, "£"))


@ov("hg_pens")
def _(c):
    t = c.w("pensioners") - 0.10
    for k, s in enumerate(("74", "67", "76", "60")):         # the man with the cane is the oldest, as in the next shot
        p = c.p(f"h{k}")
        if p:
            c.text(s, p[0], p[1] - 78, 120, YEL_, "B", t + 0.09 * k)


YEL_ = (255, 214, 60)


@ov("hg_76")
def _(c):
    t = c.w("seventy") - 0.08
    p = c.p("h2")                                                  # the small man in the middle
    if p:
        c.text("76", p[0], 118, 200, YEL_, "B", t)
        c.arrow(p[0], 300, 0.80, t + 0.1)


@ov("hg_loot")
def _(c):
    t = c.w("never") - 0.05
    c.note("still missing", 700, 190, t, 112, -4)
    p = c.p("box")
    if p and c.t > t + 0.4:
        x, y = p[0] - 232, p[1] + 190
        c.marker([(830, 268), (900, 0.35 * 268 + 0.65 * y), (x, y)], t + 0.4, 0.2, RED, 11)
        c.marker([(x - 52, y - 42), (x, y), (x - 56, y + 26)], t + 0.58, 0.12, RED, 11)


# ------------------------------------------------------------------ fortaleza
@ov("fort_shop")
def _(c):
    p = c.p("sign")
    t = c.w("company") - 0.05
    g = c.p("grass")
    x, y, k = p[0] - 1.28 * p[3], 0.5 * (p[1] + g[1]) + 0.10 * p[3], 0.60 * p[3]
    c.note("fake", x - 0.1 * k, y - 0.42 * k, t, k, 4)
    c.note("company", x, y + 0.48 * k, t + 0.22, k, 4)


@ov("fort_truck")
def _(c):
    # measured on the picture: middle of the load of the red truck, then of the blue one
    for s_, t, F, X in (("dirt", c.w("drive") - 0.05, (14, 50, 84), (537, 1405, 2091)), ("more dirt", 105 / 24, (104, 110, 115, 119), (30, 206, 354, 469))):
        if t < c.t < F[-1] / 24 + 0.1:
            x = float(np.interp(c.t * 24, F, X))
            c.text(s_, max(x, 300 if s_ != "dirt" else 0), 236, 104, WHT, "B", t, shadow=0.75)
            c.arrow(x, 405, 1.0, t + 0.05)


@ov("fort_nograss")
def _(c):
    p, h = c.p("rack"), c.p("hole")
    t = c.w("no") - 0.06
    c.note("no grass", p[0] - 10, max(215, p[1] + 0.27 * (h[1] - p[1])), t, min(200, 0.92 * p[3]), 4)


@ov("fort_cut")
def _(c):
    a, b = c.p("t0"), c.p("t1")
    if a and b:
        dim(c, a, b, "80 m", c.w("eighty") - 0.05, 104, WHT, 78, 0.6, 8)
    # one lamp and one piece of the pipe, chosen by where they are at the end of the shot
    for w, s, k0, x1, dy in (("lights", "electric light", "b", 560, 400), ("conditioning", "air conditioning", "d", 1180, 330)):
        t = c.w(w) - 0.25
        if c.t < t:
            continue
        end = {}
        for k, T in c.trk.items():
            if k[0] == k0 and k[1:].isdigit() and T:
                q = T[max(T, key=int)]
                if q:
                    end[k] = abs(q[0] - x1)
        q = c.p(min(end, key=end.get))
        if q:
            c.lab(s, q[0], q[1] + dy, (q[0], q[1] + 8), WHT, t, 72, "B", 5)


@ov("fort_vault")
def _(c):
    c.cap("central bank of brazil, fortaleza", c.w("Brazil") - 0.08, True)


@ov("fort_cash")
def _(c):
    p = c.p("load")
    t = c.w("three") - 0.06
    c.text("3+ tons", p[0], p[1] - 0.95 * p[3] - 60, 130, WHT, "B", t)
    c.arrow(p[0], p[1] - 0.52 * p[3], 0.9, t + 0.1)


@ov("fort_70")
def _(c):
    p = c.p("top")
    cnt(c, 0, 70e6, c.w("seventy") - 0.06, 0.85, p[0], p[1] - 0.30 * p[3] - 70, 128, MGRN, shadow=0.0, arrow=True)


# ------------------------------------------------------------------ antwerp
@ov("aw_layers")
def _(c):
    N = ["combination lock", "key lock", "seismic sensor", "steel gate", "magnetic field", "camera", "alarm code", "light sensor", "heat sensor", "motion sensor"]
    t = c.w("ten") - 0.05
    for k, s in enumerate(N):
        p = c.p(f"l{k}")
        if p and 60 < p[0] < W - 60 and p[2] > 0:
            sz = max(26, min(58, 0.20 * p[3]))
            q = c.p(f"l{k + 1}") if k < 9 else c.p(f"l{k - 1}")              # a label appears only when its panel has moved clear of the next one
            if q and abs(q[1] - p[1]) < sz * 0.42 and c.t < t:
                continue
            c.text(s, p[0], p[1], sz, WHT, "B", c.w("ten") - 0.12 + 0.05 * k)
    c.text("10 layers of security", W / 2, 120, 104, WHT, "B", t)


@ov("aw_dial")
def _(c):
    t = c.w("hundred") - 0.08
    c.base(0.92 * c.k(t - 0.2, 0.4, "io"), 520)
    cnt(c, 0, 1e8, t, 0.9, W / 2, 850, 160, WHT, lambda v: f"{int(v):,}")
    c.text("possible codes", W / 2, 985, 80, WHT, "R", c.w("possible") - 0.05)


@ov("aw_key")
def _(c):
    a, b = c.p("a"), c.p("b")
    dim(c, (a[0], a[1] - 62), (b[0] + 30, b[1] - 62), "1 foot (30 cm)", c.w("foot") - 0.10, 92, WHT, 72)


@ov("aw_sens")
def _(c):
    for k, s, w, j in (("sh", "heat", "Heat", 0), ("sl", "light", "light", 0), ("sm", "motion", "motion", 0), ("mag", "magnetic field", "magnetic", 0)):
        p = c.p(k)
        if p and p[2] > 0 and -100 < p[0] < W + 100:
            c.text(s, p[0], 930 if k == "mag" else max(90, p[1] - 40), 96, WHT, "B", max(0.05, c.w(w, j) - 0.06))


@ov("aw_leo")
def _(c):
    c.cap("leonardo notarbartolo, italian thief", c.w("Leonardo") - 0.08, False, 985, 58)


@ov("aw_office")
def _(c):
    p = c.p("bp")
    if p and c.t > c.w("studied") - 0.1:
        c.circle(p[0] - 0.55 * p[3], p[1] + 0.91 * p[3], 0.68 * p[3], 0.66 * p[3], c.w("studied") - 0.08, 0.5, RED, 12, 3)
        c.note("2+ years", p[0] + 0.30 * p[3], p[1] - 0.20 * p[3], c.w("years") - 0.08, 100, 4)


@ov("aw_val")
def _(c):
    t = c.w("weekend") - 0.10
    for k, d in ((15, 0), (16, 0.22)):
        p = c.p(f"d{k}")
        if p:
            c.circle(p[0], p[1], 0.155 * p[3], 0.145 * p[3], t + d, 0.35, RED, 12, k)


@ov("aw_past")
def _(c):
    t = c.w("every") - 0.35
    n = min(10, 1 + int(max(0, c.t - t) / 0.115))
    if c.t > t:
        c.text(f"{n} / 10", 1480, 940, 170, INK if n < 10 else MGRN, "B", t, shadow=0.0)


@ov("aw_dia")
def _(c):
    p = c.p("top")
    cnt(c, 0, 1e8, c.w("hundred") - 0.08, 0.9, p[0], p[1] - 0.25 * p[3] - 70, 128, MGRN, shadow=0.0, arrow=True, ymin=130)


@ov("aw_forest")
def _(c):
    p = c.p("bag")
    t = c.w("garbage") - 0.06
    if p:
        x = min(p[0], 1500)                                              # the bag rolls towards us, the label stays inside the frame
        c.text("their garbage", x, 380, 96, WHT, "B", t)
        c.arrow(x + 150, 580, 0.95, t + 0.1)


@ov("aw_dna")
def _(c):
    p = c.p("dna")
    t = c.w("DNA") - 0.06
    if p:
        c.text("dna", p[0] + 70, p[1] - 10, 150, (120, 235, 130), "B", t)


@ov("aw_ten")
def _(c):
    p, q = c.p("bars"), c.p("ped")
    if p:
        c.text("10 years", p[0], max(110, p[1] - 30), 130, WHT, "B", c.w("ten") - 0.06)
    if q:
        c.note("never found", q[0], max(130, q[1] - 20), c.w("never") - 0.06, 118, 4)


# ------------------------------------------------------------------ boston
@ov("bo_cut")
def _(c):
    g = c.p("gem")
    if g:
        c.text("sold", g[0], g[1] - 60, 110, GRN, "B", c.w("sold") - 0.08, t1=c.w("Famous") + 0.25)
    p, q = c.p("art"), c.p("arttop")
    if p:
        c.cross(p[0], p[1], 0.62 * p[3], c.w("can't") - 0.10, 0.16, RED, 0.10 * p[3])


@ov("bo_door")
def _(c):
    p = c.p("cop")
    t = c.w("police") - 0.05
    if p:
        c.note("not police", p[0] + 0.55 * p[3], max(120, p[1] - 0.30 * p[3]), t, 110, 5)


@ov("bo_in")
def _(c):
    c.note("big mistake", W / 2, 170, c.w("Big") - 0.06, 170, 3)


@ov("bo_81")
def _(c):
    t = 0.05
    m = 1 * 60 + 24 + int(round(81 * c.k(c.w("eighty") - 0.1, c.w("frames") - c.w("eighty"), "lin")))
    c.timer(f"{m // 60}:{m % 60:02d} AM", 335, 140, 110, t)
    c.text("81 minutes", 335, 258, 76, WHT, "B", c.w("eighty") + 0.05)


@ov("bo_500")
def _(c):
    p = c.p("top")
    cnt(c, 0, 5e8, c.w("five") - 0.08, 0.9, p[0] - 560, 190, 128, MGRN, shadow=0.0)


@ov("bo_empty")
def _(c):
    p = c.p("f1")                                                        # inside the empty frame
    if p:
        c.text("$10,000,000", p[0], p[1] - 0.34 * p[3], 84, GRN, "B", c.w("hanging") - 0.1)
        c.text("reward", p[0], p[1] - 0.04 * p[3], 84, GRN, "B", c.w("on") - 0.1)


# ------------------------------------------------------------------ bangladesh
@ov("bd_sofar")
def _(c):
    for k, s, w in (("drill", "a drill", "drill"), ("shovel", "a tunnel", "tunnel"), ("hat", "a costume", "costume")):
        p = c.p(k)
        if p and -200 < p[0] < W + 200:
            c.text(s, p[0], 1000, 100, INK, "B", c.w(w) - 0.08, shadow=0.0)    # below the things: behind them there are the columns


@ov("bd_hack")
def _(c):
    c.text("february 2016", W / 2, 130, 108, WHT, "B", c.w("February") - 0.02)


@ov("bd_951")
def _(c):
    p = c.p("top")
    cnt(c, 0, 951e6, c.w("nine") - 0.08, 1.7, p[0], p[1] - 0.25 * p[3] - 70, 128, MGRN, shadow=0.0, arrow=True, ymin=130)


@ov("bd_print")
def _(c):
    p = c.p("jam")
    t = c.w("printer") - 0.05
    if p:
        c.text("printer error", 1430, 250, 96, (255, 90, 78), "B", t)
        c.lab("", 1430, 250, None, t0=t)
    t = c.w("receipts") - 0.06
    if c.t > t:
        c.text("35 receipts", 1430, 374, 88, INK, "B", t - 0.02, shadow=0.0)
        c.strike(1180, 1680, 380, t + 0.16, 0.22, RED, 16)


@ov("bd_casino")
def _(c):
    cnt(c, 0, 81e6, 0.03, 0.6, W / 2, 140, 140, GRN)
    c.cap("manila, philippines", c.w("in") - 0.02, True)


@ov("bd_drop")
def _(c):
    t = c.w("typo") - 0.08
    c.note("typo!", 1450, 260, t, 190, 6)


# ------------------------------------------------------------------ iraq
@ov("iq_trucks")
def _(c):
    cnt(c, 0, 1e9, c.w("one") - 0.10, 0.9, W / 2, 130, 140, GRN, lambda v: "~" + money(v))
    t = c.w("three") - 0.05
    for k in range(3):
        p = c.p(f"t{k}")
        if p and p[2] > 0:
            c.text(str(k + 1), p[0], p[1] + 0.80 * p[3], 104, RED, "B", t + 0.12 * k, shadow=0.0)    # inside the lit truck


@ov("iq_1b")
def _(c):
    above(c, "$1,000,000,000", 0.12, c.p("top"), 0.54, 104, 480)
    c.text("greatest bank robbery\nby a head of state", 430, 300, 72, INK, "B", c.w("greatest") - 0.08, shadow=0.0)


# ------------------------------------------------------------------ bybit
@ov("bb_ladder")
def _(c):
    p = c.p("top")
    cnt(c, 0, 1.5e9, c.w("one") - 0.08, 0.95, p[0], p[1] - 0.25 * p[3] - 70, 122, MGRN, shadow=0.0, ymin=84, side=570, top=p[1] + 0.35 * p[3])
    t = c.w("minutes") - 0.25
    s = int(max(0, c.t - t) * 1150)
    c.timer(f"{s // 60:02d}:{s % 60:02d}", 280, 200, 118, t)


@ov("bb_job")
def _(c):
    t = c.w("government") - 0.06
    c.note("a day job", 1590, 352, t, 110, 5)


# ------------------------------------------------------------------ suits
@ov("shoes")
def _(c):
    t = c.w("twelve") - 0.08
    n = int(round(1200 * c.k(t, 0.8, "out")))
    if c.t > t:
        c.roof(0.72 * c.k(t, 0.3, "out"), 400)
        c.text(f"{n:,}{'+' if n >= 1200 else ''} pairs", W / 2, 150, 160, WHT, "B", t)


@ov("ma_ladder")
def _(c):
    above(c, "$5–10 billion", c.w("five") - 0.06, c.p("top"), 1.21, 118)
    if c.t > 0.2:
        c.text("source: transparency international, 2004", W / 2, 1040, 30, (110, 116, 128), "R", 0.2, shadow=0.0, pop=False)


@ov("sh_ladder")
def _(c):
    above(c, "$15–35 billion", c.w("fifteen") - 0.06, c.p("top"), 0.65, 118)
    if c.t > 0.2:
        c.text("source: transparency international, 2004", W / 2, 1040, 30, (110, 116, 128), "R", 0.2, shadow=0.0, pop=False)


@ov("prison")
def _(c):
    c.text("days in prison: 0", W / 2, 150, 124, WHT, "B", c.w("day") - 0.10)


# ------------------------------------------------------------------ koh-i-noor, india
@ov("koh")
def _(c):
    c.text("koh-i-noor", W / 2, 885, 170, WHT, "B", c.w("Koh") - 0.10)
    c.text("105.6 carats", W / 2, 1010, 70, WHT, "R", c.w("Koh") + 0.25)


@ov("souvenir")
def _(c):
    p, q = c.p("dia"), c.p("ind")
    if p and c.t < c.w("real"):
        c.text("just a souvenir", p[0] + 10, p[1] + 0.95 * p[3] + 45, 100, INK, "B", c.w("souvenir") - 0.10, shadow=0.0)    # under the stone
    if q:
        c.note("the real theft", q[0] + 60, q[1] - 0.55 * q[3], c.w("everything") - 0.10, 120, 4)


@ov("big64")
def _(c):
    t = c.w("1765") - 0.05
    y = 1765 + int(round(135 * c.k(c.w("1765") + 0.35, c.w("1900") - c.w("1765") - 0.2, "io")))
    c.text(str(y), 400, 170, 170, INK, "B", t, shadow=0.0, t1=c.w("around") + 0.1)
    c.text("+ interest", 400, 292, 80, RED, "B", c.w("interest") - 0.05, shadow=0.0, t1=c.w("around") + 0.1)
    t = c.w("sixty") - 0.08
    if c.t > t:
        v = 64e12 * c.k(t, 1.1, "out")
        c.text(money(round(v, -9)), W / 2, 150, 160, MGRN, "B", t, shadow=0.0)


@ov("us_gdp")
def _(c):
    p, q = c.p("us"), c.p("in")
    for r, h, f0, d, txt, col, t in ((p, 4.4, 2, 18, "us economy,\none year", (247, 247, 250), 0.70), (q, 9.4, 14, 40, "taken\nfrom india", INK, 1.42)):
        if r:                                                            # on the front of each block, below its number
            up = 0.02 + h * ease((c.f - f0) / d, "io")
            c.text(txt, r[0], r[1] + (h + 0.9 - up + 2.8) * r[3], 52, col, "B", t, shadow=0.0)
    if p:
        c.note("2x", p[0] + 0.3 * p[3], max(135, p[1] - 3.1 * p[3]), c.w("twice") - 0.06, 190, 5)


@ov("sowhat")
def _(c):
    p = c.p("man")
    t = c.w("stolen") - 0.05
    for i, (dx, dy, s, r) in enumerate(((-190, -40, 150, 14), (20, -120, 210, -4), (220, -30, 150, -16))):
        c.text("?", p[0] + dx, p[1] + dy + 8 * math.sin(c.t * 4 + i), s, RED, "B", t + 0.08 * i, shadow=0.0, rot=r)


@ov("nots")
def _(c):
    for k, i in (("a", 0), ("b", 1), ("c", 2)):
        p = c.p(k)
        w = ("toilet", "vault", "bank")[i]
        if p and p[2] > 0 and -300 < p[0] < W + 300:
            c.cross(p[0], p[1], min(330, 0.75 * p[3]), c.w(w) + 0.02, 0.13, RED, min(52, 0.12 * p[3]), 0.05)
