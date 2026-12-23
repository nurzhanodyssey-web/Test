"""Text, numbers and signs on top of the 3D shots of video 4 (one function per shot id)."""
import functools
import math

from PIL import Image, ImageDraw, ImageFilter

from ov_shots import *  # noqa: F401,F403
from ov_shots import MGRN, Ov, above, cnt, dim, ov  # noqa: F401
from ov3 import BLK, GRN, H, RED, W, WHT, ease, font, money, text_layer  # noqa: F401
from e_a import bolt_icon, scratch  # noqa: F401

INK = (26, 28, 34)
GREY = (104, 108, 118)
R_ = (214, 26, 32)


def who(c, big, small, t0, x, y, size=104, col=INK, scol=GREY, t1=None, sh=0.0):
    """name of a person with a small grey line below it (on the white floor)"""
    c.text(big, x, y, size, col, "B", t0, shadow=sh, t1=t1)
    if small:
        c.text(small, x, y + size * 0.86, size * 0.54, scol, "R", t0 + 0.18, pop=False, shadow=sh, t1=t1)


@functools.lru_cache(64)
def _word(w, size, col):
    """one word on a fixed base line, with a soft shadow"""
    F_ = font("NB", size)
    L = Image.new("RGBA", (int(F_.getlength(w)) + 60, int(size * 2)), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((30, size * 1.32), w, font=F_, fill=(0, 0, 0, 190), anchor="ls")
    L = L.filter(ImageFilter.GaussianBlur(6))
    ImageDraw.Draw(L).text((30, size * 1.32), w, font=F_, fill=(*col, 255), anchor="ls")
    return L


def quote(c, lines, name=None, size=78, y=None, hi=(), k0=0, t1=None):
    """spoken words appear one after another on a darker lower edge; lines = text split into rows"""
    n = sum(len(r.split()) for r in lines)
    W_ = c.words[k0:k0 + n]
    if not W_ or c.t < W_[0][1] - 0.25:
        return
    off = 1.0 if t1 is None else 1 - c.k(t1, 0.6)                           # t1 = when the words fade away again
    if off <= 0:
        return
    c.base(0.72 * c.k(W_[0][1] - 0.25, 0.4) * off, 520)
    F_ = font("NB", size)
    y = y or 1010 - size * 1.18 * (len(lines) - 1) - (62 if name else 0)
    k = 0
    for r in lines:
        ws = r.split()
        ls = [F_.getlength(w) for w in ws]
        gap = size * 0.27
        x = W / 2 - (sum(ls) + gap * (len(ws) - 1)) / 2
        for w, l in zip(ws, ls):
            q = c.k(W_[k][1] - 0.06, 0.18) * off
            if q > 0:
                c.put(_word(w, size, (255, 212, 120) if w.strip("“”.,").lower() in hi else (244, 240, 232)), x + l / 2, y + (1 - q) * 10, q)
            x += l + gap
            k += 1
        y += size * 1.18
    if name:
        c.text(name, W / 2, y - size * 0.10, 44, (206, 200, 192), "R", W_[-1][1], pop=False, shadow=0.7)


def strikes(c, n, t0=0.0, pop=None):
    """counter in the upper right corner: how often Roy has been hit"""
    if c.t < t0:
        return
    q = c.k(t0, 0.3, "back")
    b = 1.0 if pop is None else 1 + 0.38 * math.exp(-max(0, c.t - pop) / 0.09)
    bolt_icon(c, 1545, 150, 92 * q * b)
    c.text(f"× {n}", 1715, 152, 150 * b, (255, 226, 90), "B", None, min(1, q), shadow=0.75)


# ------------------------------------------------------------------ hook
@ov("hk_sky")
def _(c):
    c.base(0.45, 380)
    c.text("10,000 meters", W / 2, 940, 150, WHT, "B", c.w("ten") + 0.08, shadow=0.8, t1=c.w("breaks") + 0.35)


@ov("hk_fall")
def _(c):
    c.base(0.5, 340)
    c.cap("flight attendant, 22 years old", c.w("twenty") + 0.05, size=62, t1=c.w("no") - 0.12)
    c.text("no parachute", W / 2, 950, 140, WHT, "B", c.w("no") - 0.04, shadow=0.85)


@ov("hk_down")
def _(c):
    f = c.t * 24                                                           # out of the cloud: the last haze thins out, no hard jump
    if f > 30.5:
        w = 0.94 * math.exp(-(max(0, f - 32) / 4.2) ** 1.2)
        if w > 0.01:
            c.im = Image.blend(c.im.convert("RGB"), Image.new("RGB", c.im.size, (243, 243, 241)), w).convert(c.im.mode)
    u = min(1.0, c.t / (c.T - 0.05))
    v = 3400 * (1 - u) ** 1.15
    c.timer(f"{int(v):04d} m", W / 2, 150, 150, 0.0, (255, 72, 58))


@ov("hk_coin")
def _(c):
    t1, t2 = c.w("luckiest") - 0.04, c.w("unluckiest") - 0.04
    c.text("luckiest?", 226, 540, 74, (120, 232, 130), "B", t1, shadow=0.8)
    c.text("unluckiest?", 1694, 540, 68, (255, 86, 74), "B", t2, shadow=0.8)


# ------------------------------------------------------------------ the ladder
@ov("in_lad")
def _(c):
    c.text("the ladder of luck", W / 2, 140, 128, INK, "B", c.w("ladder") - 0.05, shadow=0.0)


@ov("in_car")
def _(c):
    c.note("died", 385, 330, c.w("died") - 0.02, 104, -5)
    c.note("won a car", 1410, 215, c.w("won") - 0.02, 104, 4, (0, 140, 56))


@ov("in_rng")
def _(c):
    hit = [int(c.sh["n"] * 0.40), int(c.sh["n"] * 0.66)]
    n = sum(c.f >= h for h in hit)
    if n:
        strikes(c, n, (hit[0] - 1) / 24, (hit[n - 1] - 1) / 24)


# ------------------------------------------------------------------ clover, lightning
@ov("cl_field")
def _(c):
    c.roof(0.45, 420)
    c.text("1 in 5,000", W / 2, 170, 190, WHT, "B", c.w("one", 1) - 0.05, shadow=0.8)


@ov("cl_bolt")
def _(c):
    t = c.w("one") - 0.05
    c.text("1 in 15,000", 445, 520, 140, INK, "B", t, shadow=0.0)
    c.text("in a lifetime", 445, 632, 66, GREY, "R", t + 0.25, pop=False, shadow=0.0)


# ------------------------------------------------------------------ Bill Morgan
@ov("bl_lad")
def _(c):
    who(c, "Bill Morgan", "truck driver, australia", c.w("Bill") - 0.05, 370, 270)


@ov("bl_bed")
def _(c):
    c.base(0.45)
    c.cap("after 12 days in a coma", c.w("woke") - 0.05, size=60)


def rec(c, t0, a=1.0):
    """viewfinder of the TV camera"""
    q = c.k(t0, 0.25) * a
    if q <= 0:
        return
    m, l = 70, 120
    for x, y, sx, sy in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        c.line([(x + sx * l, y), (x, y), (x, y + sy * l)], WHT, 7, 0.92 * q, True)
    if (c.t - t0) % 1.0 < 0.62:
        c.text("●", 128, 128, 62, (240, 40, 36), "R", None, q, shadow=0.4)
    c.text("REC", 168, 128, 62, WHT, "B", None, q, anchor="l", shadow=0.7)


@ov("bl_tv")
def _(c):
    c.base(0.40)
    c.cap("melbourne, 1999", 0.12, True, t1=c.w("asked"))
    rec(c, c.w("act") - 0.05)


@ov("bl_scr")
def _(c):
    rec(c, -1.0)


@ov("bl_250")
def _(c):
    rec(c, -1.0)
    t = c.w("two") - 0.04
    c.text("$250,000", W / 2, 195, 170, (92, 240, 124), "B", t, shadow=0.95)
    if c.t > c.w("acting") - 0.05:
        c.base(0.55)
        c.text("not acting", W / 2, 960, 104, WHT, "B", c.w("acting") - 0.05, shadow=0.9)


# ------------------------------------------------------------------ Joan Ginther
@ov("jo_lad")
def _(c):
    who(c, "Joan Ginther", "texas", c.w("Joan") - 0.05, 345, 250)


@ov("jo_zero")
def _(c):
    t, t2 = c.w("eighteen") - 0.05, c.w("twenty") - 0.05
    c.text("1 in 18 septillion", W / 2, 180, 150, INK, "B", t, shadow=0.0)
    c.text("24 zeros", W / 2, 850, 120, R_, "B", t2, shadow=0.0)


@ov("jo_phd")
def _(c):
    c.base(0.35)
    c.cap("PhD, Stanford, 1976", c.w("PhD") - 0.05, size=62)


@ov("jo_80k")
def _(c):
    q = c.p("four")
    if q:
        c.text("4", q[0], q[1] - 62, 118, INK, "B", c.w("four") - 0.05, shadow=0.0)
    p = c.p("heap")
    t = c.w("eighty") - 0.05
    if p:
        c.text("~80,000 tickets", min(1420, max(700, p[0])), max(110, p[1] - 120), 120, MGRN, "B", t, shadow=0.0)
    c.cap("estimate: The Philadelphia Inquirer", c.w("newspaper"), size=44, y=1010)


# ------------------------------------------------------------------ Maggie, Violet
@ov("mg_lad")
def _(c):
    who(c, "Maggie Dickson", "scotland, 1724", c.w("Maggie") - 0.05, 1270, 160)


@ov("jp_lad")
def _(c):
    who(c, "Violet Jessop", "ship stewardess and nurse", c.w("Violet") - 0.05, 480, 250)


@ov("jp_oly")
def _(c):
    c.roof(0.25)
    c.text("1911", 200, 130, 120, WHT, "B", c.w("nineteen") if c.w("nineteen") else c.w("1911") - 0.05, shadow=0.85)
    a, b = c.p("oly"), c.p("war")
    if a:
        c.text("Olympic", min(1700, max(230, a[0])), max(300, a[1] - 46), 78, WHT, "B", c.w("Olympic") - 0.05, shadow=0.9, t1=c.w("crashed") + 0.2)
    if b:
        c.text("HMS Hawke", min(1650, max(270, b[0])), max(300, b[1] - 40), 70, WHT, "B", c.w("crashed") - 0.3, shadow=0.9)


@ov("jp_tit")
def _(c):
    c.base(0.40)
    c.cap("southampton, 1912", c.w("Violet"), True, t1=c.w("people") - 0.2)
    c.text("“practically unsinkable”", W / 2, 940, 120, WHT, "NB", c.w("practically") - 0.05, shadow=0.95, t1=c.w("called") - 0.1)


@ov("jp_ice")
def _(c):
    c.base(0.45)
    c.cap("april 14, 1912, 11:40 p.m.", 0.05, size=60)


@ov("jp_baby")
def _(c):
    c.base(0.45)
    c.cap("lifeboat no. 16", c.w("lifeboat") - 0.05, size=62)


@ov("jp_brit")
def _(c):
    c.base(0.45)
    c.cap("hospital ship Britannic, november 1916", c.w("third") - 0.1, size=58)


@ov("jp_prop")
def _(c):
    c.base(0.35)
    c.cap("aegean sea, 1916", 0.12, True, t1=c.w("jumped") - 0.2)


@ov("jp_three")
def _(c):
    t = c.w("disasters")
    for k, (n, y) in enumerate((("Olympic", "1911"), ("Titanic", "1912"), ("Britannic", "1916"))):
        p = c.p(f"s{k}")
        if not p:
            continue
        z = min(1.2, p[3] / 190)
        c.text(n, p[0], p[1] - 250 * z, 84 * z, INK, "B", 0.12 + 0.30 * k, shadow=0.0)
        c.text(y, p[0], p[1] - 175 * z, 58 * z, GREY, "R", 0.20 + 0.30 * k, pop=False, shadow=0.0)
        c.cross(p[0], p[1] + 72 * z, 100 * z, t - 0.55 + 0.30 * k, 0.12, R_, 24 * z, 0.06)


@ov("jp_train")
def _(c):
    p = c.p("train")
    if p:
        c.arrow(min(1780, p[0]), max(465, p[1] - 10), 1.0, c.w("take") - 0.05)


# ------------------------------------------------------------------ Roy Sullivan
@ov("rs_meet")
def _(c):
    t = c.w("struck") - 0.04
    c.roof(0.25)
    c.text("Roy Sullivan", W / 2, 130, 124, WHT, "B", c.w("Roy") - 0.05, shadow=0.9, t1=c.w("In") - 0.1)
    c.text("park ranger, virginia", W / 2, 236, 64, (226, 230, 224), "R", c.w("park") - 0.05, pop=False, shadow=0.9, t1=c.w("In") - 0.1)
    c.text("1942", W / 2, 140, 140, WHT, "B", c.w("1942") - 0.05, shadow=0.9)
    strikes(c, 1, t, t)


@ov("rs_seven")
def _(c):
    a, b = c.w("again"), c.w("again", 1)
    f = lambda t: int(round(t * 24)) + 1  # noqa: E731
    T_ = [f(a) - 2, f(b) - 2]
    p, q = T_[1] + 14, c.sh["n"] - 8
    hit = [6] + T_ + [int(p + (q - p) * k / 3) for k in range(4)]
    n = sum(c.f >= h for h in hit)
    strikes(c, max(1, n), 0.0, (hit[n - 1] - 1) / 24 if n else None)


def nth(c, n, yr, t0=0.12):
    c.base(0.40)
    c.cap(f"strike no. {n}, {yr}", t0, size=60)


@ov("rs_hair")
def _(c):
    nth(c, 4, 1972)


@ov("rs_cloud")
def _(c):
    nth(c, 5, 1973)


@ov("rs_fish")
def _(c):
    nth(c, 7, 1977)


@ov("rs_boss")
def _(c):
    k = next((i for i, w in enumerate(c.words) if w[0].lower().strip("\"'“").startswith("i'll")), None)
    if k is not None:
        quote(c, ["“I'll see you later.”"], None, 110, 960, (), k)


@ov("rs_guin")
def _(c):
    t = c.w("record") - 0.05
    c.text("7", 1575, 380, 330, INK, "B", t, shadow=0.0)
    c.text("lightning strikes", 1575, 580, 70, INK, "B", t + 0.2, shadow=0.0)
    c.text("world record", 1575, 668, 58, R_, "B", t + 0.35, shadow=0.0)
    c.text("good luck?", 262, 420, 78, (0, 140, 56), "B", c.w("good") - 0.05, shadow=0.0)
    c.text("bad luck?", 262, 540, 78, R_, "B", c.w("bad") - 0.05, shadow=0.0)


# ------------------------------------------------------------------ Vesna
@ov("vs_back")
def _(c):
    c.text("january 26, 1972", W / 2, 130, 110, INK, "B", c.w("January") - 0.05, shadow=0.0)


@ov("vs_cart")
def _(c):
    c.lab("food cart", 1540, 700, (1215, 800), WHT, c.w("food") - 0.05, 70, w=6)


@ov("vs_slope")
def _(c):
    c.base(0.45)
    c.cap("srbská kamenice, czechoslovakia", 0.15, True)


@ov("vs_man")
def _(c):
    c.base(0.45)
    c.cap("Bruno Honke, a medic in the war", c.w("medic") - 0.1, size=60)


@ov("vs_walk")
def _(c):
    c.base(0.40)
    c.cap("10 months later", 0.10, size=62)


@ov("vs_desk")
def _(c):
    c.base(0.40)
    c.cap("her new job: safely on the ground", c.w("desk") - 0.05, size=60)


@ov("vs_high")
def _(c):
    p, e = c.p("top"), c.p("eve")
    t, t2 = c.w("ten") - 0.05, c.w("world") - 0.05
    if p:
        x, y = max(860, p[0] + 610), max(170, p[1] - 150)
        c.text("10,160 m", x, y, 150, INK, "B", max(t, 43 / 24), shadow=0.0)          # once the mountain has sunk below it
        c.text("the highest fall ever survived", x + 30, y + 108, 52, R_, "B", t2, shadow=0.0)
    if e and 60 < e[0] < 1860:
        c.text("Everest 8,849 m", min(1560, e[0] + 370), max(470, e[1] + 20), 64, INK, "B", c.w("sixty") - 0.05, shadow=0.0)


@ov("vs_quote")
def _(c):
    k = next((i for i, w in enumerate(c.words) if w[0].strip("\"'“").startswith("I") and i > 2), 5)
    quote(c, ["“I don't know what to say", "when people say I was lucky.”"], "Vesna Vulović", 74, None, ("lucky",), k)


# ------------------------------------------------------------------ Yamaguchi
@ov("ym_man")
def _(c):
    c.base(0.40)
    c.text("august 6, 1945", W / 2, 890, 120, WHT, "B", c.w("August") - 0.05, shadow=0.9)
    c.cap("hiroshima, japan", c.w("August") + 0.25, True, 1000)


@ov("ym_flash")
def _(c):
    if c.t > 46.5 / 24:                                                    # no blue sky behind the dust
        A = np.asarray(c.im.convert("RGB"), np.float32).copy()
        T = A[:220]
        m = np.clip((22 - T[..., 0] + T[..., 2]) / 14, 0, 1)[..., None] * np.clip((220 - np.arange(220)) / 60, 0, 1)[:, None, None]
        L = T.mean(-1, keepdims=True)
        A[:220] = T * (1 - m) + m * np.minimum(L, 86 + 0.06 * (L - 86)) * np.array([1.17, 1.0, 0.83], np.float32)
        c.im = Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert(c.im.mode)
    if c.t > c.w("less") - 0.1:
        c.base(0.40 * c.k(c.w("less") - 0.1, 0.3))
    c.cap("3 kilometers from the explosion", c.w("less"), size=58)
    f = c.t * 24                                                           # the flash fills the picture, then the dust comes through
    w = min(1.0, max(0.0, (f - 40) / 4.5)) if f < 47 else math.exp(-(f - 47) / 5.5)
    if w > 0.01:
        c.im = Image.blend(c.im.convert("RGB"), Image.new("RGB", c.im.size, (255, 253, 246)), w).convert(c.im.mode)


@ov("ym_train")
def _(c):
    c.cap("hiroshima  →  nagasaki", c.w("goes") - 0.05, size=66, y=965)


@ov("ym_boss")
def _(c):
    c.base(0.40 * (1 - c.k(c.w("room") - 0.3, 0.3)))
    c.cap("nagasaki, august 9, 1945", 0.12, True, t1=c.w("room") - 0.2)


# ------------------------------------------------------------------ Petrov
@ov("pt_alarm")
def _(c):
    c.text("september 26, 1983", W / 2, 120, 104, WHT, "B", 0.12, shadow=0.9, t1=c.w("Just") - 0.1)
    c.timer("00:15", 1650, 150, 120, c.w("midnight") - 0.1)
    c.base(0.40)
    c.cap("serpukhov-15, near moscow", c.w("bunker") - 0.05, True)


@ov("pt_dec")
def _(c):
    c.base(0.55)
    c.text("Stanislav Petrov", W / 2, 910, 112, WHT, "B", c.w("Stanislav") - 0.05, shadow=0.9)
    c.cap("lieutenant colonel, 44", c.w("Stanislav") + 0.2, y=1005)


@ov("pt_five")
def _(c):
    p = c.p("five")
    if p:
        c.text("only 5?", max(1110, p[0]), 985, 130, R_, "B", c.w("only") - 0.05, shadow=0.0)


@ov("pt_false")
def _(c):
    c.base(0.50)
    c.text("“false alarm”", W / 2, 950, 120, WHT, "NB", c.w("false") - 0.05, shadow=0.9)


@ov("pt_sun")
def _(c):
    s, g = c.p("sat"), c.p("glint")
    if s and 0 < s[0] < W:
        c.lab("soviet satellite", min(1500, s[0] + 420), max(110, s[1] - 230), (s[0] + 60, s[1] - 70), WHT, c.w("satellites") - 0.05, 60, w=5)
    if g:
        c.lab("sunlight, not missiles", 1370, 560, (g[0], g[1] - 40), (255, 226, 130), c.w("sunlight") - 0.05, 60, w=5)


@ov("pt_bbc")
def _(c):
    k = next((i for i, w in enumerate(c.words) if w[0].strip("\"'“").startswith("They")), 5)
    quote(c, ["“They were lucky it was me", "on shift that night.”"], "Stanislav Petrov, BBC, 2013", 78, None, ("lucky", "me"), k)


# ------------------------------------------------------------------ the top of the ladder
@ov("tp_tree")
def _(c):
    W_ = (("2 parents", "two"), ("4 grandparents", "four"), ("8 great-grandparents", "eight"), ("", "Go"))   # one line on the free sky, it counts up
    for k in range(3):
        t, t1 = c.w(W_[k][1]) - 0.05, c.w(W_[k + 1][1]) - 0.05 + (0.45 if k == 2 else 0)
        if t <= c.t < t1:
            c.text(W_[k][0], W / 2, 165, 130, INK, "B", t, shadow=0.0)
    t = c.w("thousands") - 0.05
    if c.t > t:
        c.roof(0.55 * c.k(t, 0.3), 460)
        c.text("thousands of people", W / 2, 165, 150, WHT, "B", t, shadow=0.9)


@ov("tp_ast")
def _(c):
    c.base(0.40)
    c.cap("66 million years ago", 0.12, size=66)


@ov("tp_cell")
def _(c):
    t = c.w("three") - 0.35
    v = 3e9 * c.k(t, 1.3, "out")
    if c.t > t:
        c.base(0.5)
        c.text(f"{int(v):,}+", W / 2, 890, 130, WHT, "B", t, shadow=0.9)
        c.cap("years ago", t + 0.2, size=62, y=1000)


@ov("tp_line")
def _(c):
    c.text("never broken", W / 2, 130, 130, INK, "B", c.w("Not") - 0.05, shadow=0.0)


@ov("en_roy")
def _(c):
    k = next((i for i, w in enumerate(c.words) if w[0].lower().strip("\"'“").startswith("i'll")), None)
    if k is not None:
        quote(c, ["I'll see you later."], None, 120, 250, (), k, t1=c.words[-1][1] + 2.2)
