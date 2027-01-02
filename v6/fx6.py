"""Sound effects of the whole video 6: one sound for every movement, scene by scene (frames are those of the scene, 30 fps).
  python3 v6/fx6.py [scene ...]      -> renders6/audio/full/sfx.wav   (with scene names: only those, for a test)
What moves when comes from renders6/ev/<scene>.json (v6/ev7.py) and from the spoken words."""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy import signal

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v4", f"{R}/v3"]
import sfx3  # noqa: E402
import sfx4  # noqa: E402,F401
import sound6  # noqa: E402
from sfx3 import SR, bp, fades, hp, lib, lp, made, modal, ns, pan, phase, rng, room, smooth_noise, st, tt  # noqa: E402,F401

TL = {s["id"]: s for s in json.load(open(f"{R}/project6/timeline.json"))}
TOTAL = max(s["f1"] for s in TL.values())
BUF = np.zeros((2, int((TOTAL / 30 + 1) * SR)), np.float32)
CUR = {}
norm = lambda s: "".join(c for c in s.lower() if c.isalnum())  # noqa: E731
RN = np.random.default_rng(11)


# ------------------------------------------------------------------ more sounds made here
@made("snort", 0.75, -23)
def _(r, d):
    return sound6.snort(d, int(r.integers(99)))[:, : ns(d)]


@made("sizzle", 1.6, -27)
def _(r, d):
    n = ns(d)
    t = tt(d)
    e = np.interp(t / d, [0, .04, .5, 1], [0, 1, .5, 0])
    y = bp(r.standard_normal(n), 3000, 12000, 1) * (0.35 + 0.65 * np.clip(smooth_noise(n, r, 60), 0, 2)) + 0.3 * bp(r.standard_normal(n), 700, 2500, 1)
    return room(y * e, 0.12, 0.6)[:, :n]


@made("steam", 2.0, -27)
def _(r, d):
    n = ns(d)
    t = tt(d)
    e = np.interp(t / d, [0, .10, .45, 1], [0, 1, .6, 0])
    y = bp(r.standard_normal(n), 900, 9000, 1) + 0.7 * lp(r.standard_normal(n), 500, 1)
    return room(y * e * (0.8 + 0.2 * smooth_noise(n, r, 8)), 0.2, 0.9)[:, :n]


@made("stamp", 0.5, -20)
def _(r, d):
    """coin press: a dull blow with a ring of metal"""
    t = tt(d)
    y = np.sin(phase(70 + 60 * np.exp(-t / 0.02))) * np.exp(-t / 0.07) * 1.5 + lp(r.standard_normal(len(t)), 900, 2) * np.exp(-t / 0.02) * 1.5
    y += sum(a * np.sin(2 * np.pi * f * r.uniform(.98, 1.02) * t) * np.exp(-t / q) for f, a, q in ((640, .30, .10), (1480, .22, .08), (2630, .16, .07), (4210, .10, .05)))
    return room(fades(y, 0.0005, 0.08), 0.14, 0.6)


@made("clink", 0.35, -25)
def _(r, d):
    t = tt(d)
    f0 = r.uniform(3100, 4600)
    y = sum(a * np.sin(2 * np.pi * f0 * m * t + r.uniform(0, 6)) * np.exp(-t / q) for m, a, q in ((1, 1, .10), (1.52, .6, .07), (2.31, .45, .05), (2.9, .3, .03)))
    return room(fades(y + 0.3 * hp(r.standard_normal(len(t)), 4000, 1) * np.exp(-t / .004), 0.0003, 0.05), 0.15, 0.6)


@made("gem", 0.6, -26)
def _(r, d):
    """a small stone of glass"""
    t = tt(d)
    f0 = r.uniform(2300, 3900)
    y = sum(a * np.sin(2 * np.pi * f0 * m * t + r.uniform(0, 6)) * np.exp(-t / q) for m, a, q in ((1, 1, .16), (2.13, .5, .10), (3.4, .35, .06)))
    return room(fades(y, 0.0003, 0.1), 0.3, 1.1)


@made("rainofgems", 3.0, -25)
def _(r, d):
    """thousands of little stones pour out: every grain has its own pitch and dies at once, a few ring longer"""
    n = ns(d)
    y = np.zeros((2, n + ns(0.3)))
    e = lambda u: np.interp(u, [0, .08, .8, 1], [0.1, 1, .8, 0.1])             # noqa: E731
    for _i in range(int(230 * d)):
        k = r.uniform(0, d - 0.02)
        if r.random() > e(k / d):
            continue
        long_ = r.random() < 0.06
        m = ns(0.22 if long_ else 0.07)
        t = np.arange(m) / SR
        f0 = np.exp(r.uniform(np.log(2300), np.log(9500)))
        q = np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * f0 * r.uniform(1.4, 1.9) * t)
        q *= np.exp(-t / (r.uniform(.03, .06) if long_ else r.uniform(.004, .016))) * r.uniform(.08, 1) ** 2
        b, i = r.uniform(-.9, .9), ns(k)
        y[:, i:i + m] += q * np.array([[min(1, 1 - b)], [min(1, 1 + b)]])
    w = bp(r.standard_normal(y.shape[1]), 2500, 9000, 1) * np.interp(np.arange(y.shape[1]) / n, [0, .08, .8, 1], [0, 1, .7, 0], right=0) * 0.05
    return room(y + w, 0.12, 0.7)[:, :n + ns(0.3)]


@made("step", 0.25, -27)
def _(r, d):
    """a shoe on a hard floor"""
    t = tt(d)
    y = lp(r.standard_normal(len(t)), 900, 2) * np.exp(-t / 0.014) * 1.3 + np.sin(phase(95 + 60 * np.exp(-t / .01))) * np.exp(-t / .03)
    u = np.clip(t - 0.045, 0, None)
    y += 0.35 * bp(r.standard_normal(len(t)), 900, 3800, 1) * np.exp(-u / 0.012) * (t > 0.045)
    return room(fades(y, 0.0005, 0.05), 0.10, 0.5)


@made("stomp", 0.9, -19)
def _(r, d):
    """something that weighs tons sets down a foot"""
    t = tt(d)
    y = np.sin(phase(38 + 34 * np.exp(-t / 0.04))) * np.exp(-t / 0.20) * 1.6 + lp(r.standard_normal(len(t)), 260, 2) * np.exp(-t / 0.09) * 2.2
    y += bp(r.standard_normal(len(t)), 300, 1500, 1) * np.exp(-t / 0.05) * 0.25
    return room(fades(y, 0.001, 0.15), 0.22, 0.9)


@made("alien", 0.8, -23)
def _(r, d):
    """he says something short"""
    n = ns(d)
    k = max(2, int(d / 0.14))
    y = np.zeros(n)
    for i in range(k):
        a, m = ns(i * d / k), ns(d / k * 0.92)
        t = np.arange(m) / SR
        f0 = r.uniform(260, 620)
        f = f0 * (1 + 0.35 * np.sin(2 * np.pi * r.uniform(3, 9) * t + r.uniform(0, 6)))
        q = np.sin(phase(f) + 2.2 * np.sin(phase(f * 1.5))) * np.hanning(m) ** 0.5
        y[a:a + m] += bp(q, 300, 3200, 1)[:m] * r.uniform(.6, 1)
    return room(fades(y, 0.004, 0.05), 0.25, 0.9)


@made("ufo", 3.0, -26)
def _(r, d):
    t = tt(d)
    f = 190 + 46 * np.sin(2 * np.pi * 5.2 * t)
    y = sum(np.sin(k * phase(f)) / k ** 1.3 for k in (1, 2, 3)) + 0.5 * np.sin(phase(f * 2.02))
    e = np.interp(t / d, [0, .15, .8, 1], [0, 1, .8, 0])
    return room(st(y * e), 0.4, 1.4)[:, : ns(d)]


@made("match", 1.2, -24)
def _(r, d):
    n = ns(d)
    t = tt(d)
    a = bp(r.standard_normal(n), 2000, 9000, 1) * np.interp(t, [0, .02, .16, .22], [0, .8, .5, 0], right=0)
    b = bp(r.standard_normal(n), 300, 5000, 1) * np.interp(t, [.16, .22, .45, d], [0, 1.3, .35, 0], left=0) * (0.7 + 0.3 * smooth_noise(n, r, 20))
    return room(a + b, 0.12, 0.6)[:, :n]


@made("gavel", 0.6, -19)
def _(r, d):
    m = [(f * r.uniform(.98, 1.02), a, q) for f, a, q in ((310, 1, .07), (520, .8, .06), (870, .6, .045), (1430, .5, .03), (2250, .35, .02))]
    y = modal(d, m, r) + lp(r.standard_normal(ns(d)), 1800, 1) * np.exp(-tt(d) / 0.006) * 1.2
    return room(fades(y, 0.0003, 0.1), 0.35, 1.3)


@made("woodtock", 0.4, -21)
def _(r, d):
    m = [(f * r.uniform(.97, 1.03), a, q) for f, a, q in ((420, 1, .05), (760, .7, .04), (1240, .5, .03), (1980, .3, .02))]
    y = modal(d, m, r) + lp(r.standard_normal(ns(d)), 1500, 1) * np.exp(-tt(d) / 0.005) * 0.9
    return room(fades(y, 0.0003, 0.08), 0.18, 0.7)


@made("geiger", 2.0, -30)
def _(r, d):
    y = np.zeros(ns(d))
    for _i in range(int(26 * d)):
        i = int(r.uniform(0, len(y) - 300))
        y[i:i + 200] += r.choice([-1, 1]) * np.exp(-np.arange(200) / 26) * r.uniform(.3, 1)
    return room(bp(y, 800, 9000, 1), 0.15, 0.6)[:, : ns(d)]


# ------------------------------------------------------------------ putting them in
def T(phrase, end=False, k=0):
    c = [norm(x) for x in phrase.split()]
    W = CUR["words"]
    n = 0
    for i in range(len(W)):
        if [norm(w[0]) for w in W[i:i + len(c)]] == c:
            if n == k:
                return W[i + len(c) - 1][2] if end else W[i][1]
            n += 1
    raise SystemExit(f"{CUR['id']}: not said here: {phrase}")


def a(f, snd, g=0.0, p=1.0, pn=0.0, dur=None, seed=None, cut=None, to=None, fo=None):
    """sound whose hit lies on the local frame f"""
    if seed is None:
        seed = int(RN.integers(1, 5))
    if dur and snd in sfx3.MADE and dur < sfx3.MADE[snd][1]:                     # made here: the whole sound, then faded out early
        x, sync = lib(snd, None, seed)
        x = fades(x[:, : ns(sync + dur)].astype(np.float64), 0.0, min(0.35, dur * 0.4))
    else:
        x, sync = lib(snd, dur, seed)
    x = np.asarray(x, np.float64)
    if p != 1.0:
        x = signal.resample_poly(x, 200, int(round(200 * p)), axis=1)
        sync /= p
    if cut:
        x = lp(x, cut, 2)
    if pn:
        x = x * np.array([[min(1, 1 - pn)], [min(1, 1 + pn)]])
    t = (CUR["f0"] + f - 1) / 30
    i = int((t - sync) * SR)
    if i < 0:
        x, i = x[:, -i:], 0
    if to:
        n = int((CUR["f0"] + to - 1) / 30 * SR) - i
        x = x[:, :max(0, n)].copy()
        k = min(x.shape[1], ns(fo or 0.06))
        if k:
            x[:, -k:] *= np.linspace(1, 0, k)
    n = min(x.shape[1], BUF.shape[1] - i)
    if n > 0:
        BUF[:, i:i + n] += (x[:, :n] * 10 ** (g / 20)).astype(np.float32)


def loop(f0, f1, snd, g=0.0, p=1.0, pn=0.0, seed=1, fi=0.25, fo=0.35, cut=None):
    """a sound that goes on: repeated with soft overlaps between two frames"""
    x, _s = lib(snd, None, seed)
    x = np.asarray(x, np.float64)
    if p != 1.0:
        x = signal.resample_poly(x, 200, int(round(200 * p)), axis=1)
    if cut:
        x = lp(x, cut, 2)
    n = int((f1 - f0) / 30 * SR)
    k = min(ns(0.35), x.shape[1] // 4)
    w = np.ones(x.shape[1])
    w[:k], w[-k:] = np.sin(np.linspace(0, np.pi / 2, k)), np.cos(np.linspace(0, np.pi / 2, k))
    y = np.zeros((2, n + x.shape[1]))
    i = 0
    while i < n:
        y[:, i:i + x.shape[1]] += x * w
        i += x.shape[1] - k
    y = y[:, :n]
    p_, q_ = min(n // 2, ns(fi)), min(n // 2, ns(fo))
    if p_:
        y[:, :p_] *= np.linspace(0, 1, p_)
    if q_:
        y[:, -q_:] *= np.linspace(1, 0, q_)
    if pn:
        y = y * np.array([[min(1, 1 - pn)], [min(1, 1 + pn)]])
    i = int((CUR["f0"] + f0 - 1) / 30 * SR)
    n = min(n, BUF.shape[1] - i)
    BUF[:, i:i + n] += (y[:, :n] * 10 ** (g / 20)).astype(np.float32)


def walk(f0, f1, every=15.0, g=-8, p=1.0, pn=(0, 0), snd="step", jit=0.6):
    f, k = f0, 0
    while f < f1:
        u = (f - f0) / max(1, f1 - f0)
        a(f + RN.uniform(-jit, jit), snd, g + RN.uniform(-1.5, 1.0) - 1.0 * (k % 2), p * RN.uniform(.94, 1.06), pn[0] + (pn[1] - pn[0]) * u)
        f, k = f + every, k + 1


def many(fs, snds, g=-8, p=(0.9, 1.15), pn=0.5, fall=0.0):
    fs = list(fs)
    for i, f in enumerate(fs):
        s = snds if isinstance(snds, str) else snds[int(RN.integers(len(snds)))]
        a(f, s, g + RN.uniform(-2.5, 1) - fall * i / max(1, len(fs)), RN.uniform(*p), RN.uniform(-pn, pn))


def ticks(f0, f1, n, p0=0.9, p1=1.8, g=-7, snd="data-tick", pow_=1.0):
    """counter that runs"""
    for i in range(n):
        u = (i + 0.5) / n
        a(f0 + (f1 - f0) * u ** pow_, snd, g + 2 * u, p0 + (p1 - p0) * u, 0.2 * (-1) ** i)


def word(f, g=0.0, pn=0.0, big=False, p=1.0):
    """a word or number of letters lands in the picture"""
    if big:
        a(f + 2, "data-number-land", g, p, pn)
        a(f + 2, "impact-medium-soft", g - 3, p, pn)
        a(f, "pop-large-in", g - 5, p, pn)
    else:
        a(f + 1, "pop-medium-in", g - 2, p, pn)
        a(f + 3, "impact-light-soft", g - 5, p * 1.1, pn)


def coin(f, g=0.0, p=1.0, pn=0.0):
    a(f, "money-coin-drop", g, p, pn)


CUTS = (("whoosh-fast-medium", -5, 1.0), ("whoosh-medium-medium", -5, 1.08), ("whoosh-fast-hard", -7, 0.95), ("swish-hard", -5, 0.9))


def auto(mp=None, cams=True, cuts=True, first=True):
    """whooshes for cuts and camera moves, and everything that pops in, lands or puffs; mp: {name prefix: (sound, gain, pitch) or None or function}"""
    p = f"{R}/renders6/ev/{CUR['id']}.json"
    if not os.path.exists(p):
        print("   no events yet:", CUR["id"])
        return
    E = json.load(open(p))["e"]
    mp = mp or {}
    nc = int(CUR["f0"]) % 4
    last = {}
    for e in E:
        f, k, n = e["f"], e["kind"], (e.get("n") or "")
        if f < 1:
            continue
        x = float(np.clip((e.get("x", 0.5) - 0.5) * 1.3, -0.85, 0.85))
        off = not (-0.25 < e.get("x", .5) < 1.25 and -0.35 < e.get("y", .5) < 1.35)
        key = next((q for q in mp if n.startswith(q) and (":" not in q)), None) or next((q for q in mp if q == f"{k}:" or n.startswith(q.split(":")[-1]) and q.startswith(k + ":") and q.split(":")[1]), None)
        if key is not None:
            s = mp[key]
            if s is None:
                continue
            if callable(s):
                s(f, x, e)
                continue
            if off or f - last.get(key, -99) < 1:
                continue
            last[key] = f
            a(f, s[0], s[1], (s[2] if len(s) > 2 else 1.0) * RN.uniform(.96, 1.04), x)
            continue
        if k == "cut":
            if not cuts or (f == 1 and not first):
                continue
            nc += 1
            s = CUTS[nc % 4]
            a(f, s[0], s[1], s[2], 0.25 * (-1) ** nc)
            a(f, "reverse-whoosh-short-soft", -8, 1.1, to=f + 2)
        elif k == "cam" and cams:
            v = e["v"]
            q0, q1 = (int(t) for t in e["n"].split("-"))
            d = q1 - q0
            if v < 0.042 and d > 25:
                continue
            s = "whoosh-fast-medium" if d < 15 else "whoosh-medium-medium" if d < 28 else "whoosh-slow-medium"
            if v > 0.075:
                s = s[:-6] + "hard"
            a(f, s, -6 + 40 * min(0.1, v - 0.03), 1.0 if d < 30 else 0.88, 0.3 * (-1) ** nc)
        elif off:
            continue
        elif k == "popin":
            num = n.startswith("Num")
            if num or n.startswith("Say"):
                word(f, -1 if num else -3, x, num)
            elif f - last.get("pi", -99) >= 2:
                a(f, ("pop-small-in", "pop-medium-in", "pop-small-bubble")[f % 3], -6, RN.uniform(.95, 1.15), x)
                last["pi"] = f
        elif k == "popout" and f - last.get("po", -99) >= 3:
            a(f, "pop-small-out", -7, RN.uniform(.95, 1.1), x)
            a(f, "swish-soft", -9, 1.1, x)
            last["po"] = f
        elif k == "dust":
            a(f, "appear-poof", -9, 0.95, x)
        elif k == "land" and f - last.get("la", -99) >= 2:
            a(f, "impact-light-firm", -6, RN.uniform(.9, 1.1), x)
            last["la"] = f


SC = {}


def fx(sid):
    def d(fn):
        SC[sid] = fn
        return fn
    return d


# ================================================================== diamonds
@fx("d1")
def _():
    auto({"Brill": ("gem", -2)}, first=False)
    a(1, "shimmer-medium-sparkle", -4)
    loop(14, 88, "idle", -9, 1.0, 0.1)
    for k in range(6):                                                         # the truck reverses
        a(22 + 11 * k, "beep", -14, 0.85, 0.2, cut=3200)
    a(T("your wallet."), "money-coin-drop", -5, 0.9, -0.2)
    a(86, "clunk", -3, 0.9)                                                   # the bed goes up
    loop(86, 134, "pull", -7, 1.1)
    a(100, "impact-medium-firm", -3, 0.85)
    for f, d, g in ((99, 3.0, 3), (150, 3.0, 2), (196, 2.0, 1)):
        a(f, "rainofgems", g, 1.0, dur=d)
    a(99, "jewels", 1)
    a(126, "jewels", -2, 0.9)
    a(106, "rubble", -6, 1.4, dur=1.2)
    a(T("hundred million") - 1, "bass-sub-drop-short", -6)
    ticks(146, 172, 14, 1.0, 1.9, -9)
    a(T("twenty tons") - 4, "impact-heavy-firm", -2)
    for x, p in ((-0.6, 0.95), (-0.3, 1.05), (0.4, 0.9), (0.7, 1.0)):         # four more trucks
        a(245 + 6 * x, "clunk", -7, p, x)
        loop(242, 280, "pull", -14, p, x)
        a(261 + 8 * abs(x), "rainofgems", -2, p, x, dur=2.2)
    a(262, "rubble", -7, 1.3, dur=1.3)
    for k in range(4):
        word(T("Every single year") + 3 * k, -5, (-0.6, -0.2, 0.3, 0.7)[k])
    a(320, "shimmer-short-sparkle", -5)
    a(T("rare."), "notification-failure-pluck", -6)
    a(356, "mechanical-switch-heavy", -1)                                      # the board lights up
    a(357, "hum", -12, 1.4, dur=2.4)
    for k in range(7):
        a(360 + 2.2 * k, "click-toggle-on-soft", -6, 0.9 + 0.06 * k, -0.6 + 0.2 * k)
    a(T("good"), "shimmer-short-bright", -5, 1.0, -0.3)
    a(424, "move-zoom-in", -5)
    a(431, "click-button-firm", -6, 1.1)


@fx("d2")
def _():
    auto({"Brill.001": ("foley-glass-touch", 3, 0.8), "Brill": ("gem", 4, 0.9), "Pebble": ("foley-wood-touch", -6, 1.3), "Hero": None, "dust:": None})
    a(1, "swish-medium", -4, 1.0, 0.1)
    a(13, "impact-light-hard", -2, 1.1)
    a(26, "gem", 2, 1.05)
    a(38, "foley-glass-slide", -5)
    a(110, "whoosh-slow-hard", -4, 0.9)                                        # up along the steps
    for k, f in enumerate((120, 134, 147, 159)):
        a(f, f"tone-step-{k + 1}", -6)
    a(T("something"), "shimmer-medium-soft", -6)
    for k in range(3):
        a(T("something") + 25 + 15 * k, "heart", -3, 1.0)
    a(258, "faller-1s-soft", -7, 1.5, to=268)
    a(268, "impact-medium-firm", -3, 1.1, -0.2)
    a(270, "shimmer-short-sparkle", -5, 1.0, -0.3)
    a(T("gravel") - 2, "crunch", 2, 0.9, -0.2)                                 # the diamond turns to gravel
    a(T("gravel"), "rubble", -1, 1.1, -0.2, dur=1.2)
    a(T("gravel"), "appear-poof", -2, 0.9, -0.2)
    a(345, "whoosh-slow-hard", -3, 1.0)
    for k, f in enumerate((383, 395, 408, 420, 432)):
        a(f, f"tone-step-{min(5, k + 1)}", -4)
        a(f, "click-toggle-on-firm", -6, 0.9 + 0.08 * k)
    a(462, "move-spring", -4)                                                  # his jump
    a(464, "whoosh-fast-medium", -5)
    a(477, "impact-medium-firm", 0, 1.0)
    a(477, "appear-poof", -6)
    a(T("Fewer than"), "shimmer-short-soft", -6)
    a(T("fifty."), "data-number-land", -2)


# ================================================================== golden blood
@fx("b1")
def _():
    auto({"Sph": ("data-tick", -9, 1.6), "popin:Germ": ("squeak", -7, 1.3), "popout:Germ": ("pop-small-bubble", -6, 1.2)}, cams=False)
    a(T("Switzerland") - 2, "impact-medium-soft", -2, 1.1)
    a(T("Switzerland") - 3, "foley-paper-slide", -4)
    a(33, "whoosh-slow-hard", -4, 1.05)
    a(44, "impact-light-firm", -3, 0.9)
    for k, f in enumerate((47, 51, 55, 60)):
        a(f, ("click-clip-firm", "foley-wood-touch")[k % 2], -5, 1 + .05 * k, 0.2)
    walk(46, 112, 9.5, -7, 1.2, (-0.5, -0.1))
    loop(60, 235, "hum", -22, 1.6)
    for k in range(9):
        a(64 + 20 * k, "beep", -19, 1.3, 0.55)
    for f, g in ((134, -7), (150, -9)):
        a(f, "squeak", g, 1.5, 0.1)
    a(T("blood."), "props-drip", -2, 1.0)
    a(T("blood.") + 2, "transform-fill", -4, 1.05)                             # the tube fills
    a(T("blood.") + 8, "bubbles_", -12, 1.2, dur=0.8)
    a(190, "foley-glass-touch", -2, 1.0)
    a(T("missing"), "notification-failure-pluck", -5)
    a(236, "whoosh-medium-hard", -1, 1.05, -0.3)                               # the tube flies to Amsterdam
    a(244, "plane", -13, 1.5, dur=1.0)
    a(262, "foley-glass-touch", 0, 0.95)
    a(262, "impact-light-firm", -4)
    word(266, -3, 0.2)
    a(264, "groan", -17, 1.8, 0.5, dur=0.9)                                    # the mill turns
    a(283, "whoosh-medium-hard", -2, 1.15, 0.3)
    a(296, "foley-glass-touch", 0, 1.0, -0.1)
    a(296, "metal", -14, 1.3, dur=0.6)
    word(298, -3, -0.1)
    a(318, "whoosh-slow-hard", -4, 0.95)
    for k, f in enumerate((384, 386, 388)):
        a(f + 1, "impact-light-hard", -4, 0.9 - 0.06 * k, 0.3 * (k - 1))
    a(T("Nothing."), "notification-failure-thud", -3)


@fx("b2")
def _():
    loop(1, 440, "flood", -17, 0.7, cut=900, fi=0.5, fo=0.5)                    # inside a vessel
    for k in range(13):
        a(6 + 34 * k, "heart", -7, 0.9)
    auto({"Let": ("click-clip-firm", -6), "Box.013": None, "popin:Num.002": None})
    a(1, "props-splash", -5, 0.8)
    a(10, "whoosh-medium-soft", -5, 0.8)
    many((60, 64, 68, 71, 75, 78, 82, 86), ("pop-small-bubble", "pop-small-in"), -8, (1.0, 1.5))
    for f in (100, 106, 112, 118, 124):
        a(f, "pop-medium-bubble", -8, 1 + 0.004 * (f - 100), 0.1 * (-1) ** f)
    a(T("missing,"), "pop-large-out", -3, 0.9, 0.2)                            # the main marker lets go
    a(T("missing,") + 5, "swish-medium", -5, 0.9, 0.4)
    a(T("minus") - 11, "notification-failure-low", -7)
    for k in range(9):                                                         # all of them drop off
        a(T("missing", k=0) + 4 * k if k < 4 else T("all") + 3 * (k - 4), "pop-small-out", -6, 1.25 - 0.06 * k, -0.4 + 0.1 * k)
    a(T("them.", k=1), "transform-empty", -5)
    a(302, "riser-1s-soft", -6, to=316)
    a(T("1961") - 3, "impact-medium-hard", -3)
    a(T("1961") - 1, "vrewind", -12, 1.2)
    a(419, "whoosh-slow-hard", -3, 1.0)
    a(443, "whoosh-medium-hard", -4, 1.1)


@fx("b3")
def _():
    auto(first=False)
    a(1, "whoosh-medium-soft", -4)
    a(3, "shimmer-long-bright", -4)
    a(T("golden") + 1, "pop-large-in", -5)
    a(T("golden") + 4, "whoosh-slow-medium", -5, 1.15)
    for k in range(5):                                                         # gold bars come out, circle, and fall on the floor
        a(T("golden") + 2 + 1.5 * k, "clink", -9 + k, 1.25 + 0.14 * k, -0.5 + 0.25 * k)
    a(T("isn't"), "notification-failure-pluck", -7)
    a(T("isn't") + 7, "swish-hard", -6, 0.85)
    for k in range(5):
        a(T("isn't") + 25 + 2.4 * k, "metal", -6 - k, 0.82 + 0.07 * k, -0.5 + 0.25 * k)
    a(T("It's"), "swish-soft", -4)
    a(T("red,"), "transform-morph", -3, 1.0)
    a(T("red,") + 3, "props-drip", -4)
    for k, f in enumerate((144, 153, 162)):                                    # it runs through the three hoses
        a(f, "transform-fill", -6, 1.0 + 0.1 * k, (-0.3, 0.1, 0.5)[k])
        a(f + 4, "bubbles_", -15, 1.3, (-0.3, 0.1, 0.5)[k], dur=1.0)
    for k, f in enumerate((184, 197, 210)):
        a(f, "heart", -2, 1.05 + 0.05 * k, (-0.2, 0.2, 0.5)[k])
        a(f + 4, "shimmer-short-soft", -5, 1.0 + 0.12 * k, (-0.2, 0.2, 0.5)[k])
    a(T("nothing"), "shimmer-medium-soft", -6)


@fx("v1")
def _():
    a(1, "writing-marker-draw", -6, 1.1, dur=0.5)
    a(1, "sting-minimal-short", -14, 0.6)
    a(3, "thunder", -12, 1.1, dur=2.2)
    for k, f in enumerate((7, 14, 22)):
        a(f, "knife", -8, 1.1 + 0.05 * k, 0.2 * (-1) ** k)                     # fork and knife
        a(f, "foley-wood-touch", -5, 1.0, -0.2)
    a(28, "whoosh-medium-hard", -3, 1.0, 0.3)
    a(36, "impact-medium-firm", -2, 1.0, 0.5)
    a(37, "props-shop-bell", -4, 1.0, 0.5)
    for k in range(5):
        a(T("five-star") - 3 + 3.4 * k, "tone-ding-high", -6, 0.8 + 0.11 * k, 0.3 + 0.1 * k)
        a(T("five-star") - 3 + 3.4 * k, "pop-small-in", -6, 1 + 0.1 * k, 0.4)
    a(T("restaurant.") + 3, "pop-medium-bubble", -4, 0.8, -0.4)


@fx("b4")
def _():
    auto({"Pin": None, "Tick": ("writing-marker-tick", -3), "Cross6": None, "Bag": None, "popin:Num.002": None}, cams=False)
    for k in range(4):                                                         # his bags fly to the others
        a(60 + 9 * k, "whoosh-fast-soft", -5, 1.0 + 0.06 * k, (-0.5, -0.2, 0.3, 0.6)[k])
        a(72 + 9 * k, "pop-medium-bubble", -5, 1 + 0.05 * k, (-0.5, -0.2, 0.3, 0.6)[k])
    for k in range(4):                                                         # theirs bounce off
        x = (-0.3, -0.2, 0.15, 0.3)[k]
        a(124 + 6 * k, "whoosh-fast-soft", -6, 1.1, x)
        a(133 + 6 * k, "move-bounce", -5, 1.05, x, to=133 + 6 * k + 14)
        a(134 + 6 * k, "notification-error-soft", -7, 1.0 - 0.05 * k, x)
        a(142 + 6 * k, "foley-plastic-touch", -2, 0.8, x)
    a(162, "whoosh-medium-soft", -4, 1.1)
    a(169, "shimmer-short-bright", -4)
    a(170, "pop-medium-bubble", -4, 0.8)
    a(193, "whoosh-slow-hard", -2, 0.9)
    loop(194, 396, "wind", -18, 0.7)
    word(T("planet") + 6, 1, 0, True, 0.9)
    a(248, "pop-large-out", -4)
    for k in range(18):
        a(242 + 1.6 * k, "pop-small-in", -8, 0.9 + 0.045 * k, RN.uniform(-.5, .5))
    a(250, "data-number-land", 0)
    for k in range(18):
        a(325 + 1.3 * k, "pop-small-out", -8, 1.5 - 0.04 * k, RN.uniform(-.5, .5))
    a(338, "data-number-land", 0, 0.9)
    a(338, "impact-medium-firm", -3, 0.9)
    for k in range(9):
        a(T("active") + 2 * k, "tone-ding-high", -12, 0.9 + 0.06 * k, RN.uniform(-.5, .5))


@fx("b5")
def _():
    auto({"Sign": ("foley-wood-touch", 0, 0.9), "Say.002": None, "popout:Say": None}, cams=False)
    loop(1, 126, "birds", -10)
    walk(4, 76, 9.0, -9, 1.3, (-0.7, 0.3))
    walk(8, 76, 9.0, -11, 1.4, (-0.8, 0.2))
    a(T("summer"), "celebration-applause-small", -18, 1.3, dur=1.0)
    a(T("wouldn't"), "swish-soft", -5)
    a(T("go"), "notification-failure-minor", -7)
    a(T("fell?") - 3, "faller-1s-soft", -5, 1.4, to=T("fell?") + 14)
    a(T("fell?") + 8, "impact-light-firm", -4, 1.1)
    a(128, "whoosh-medium-medium", -3)                                         # the careful driver
    loop(128, 217, "idle", 2, 1.1)
    for k in range(6):
        a(136 + 13 * k, "lamp", -6, 1.0, 0.3)                                  # indicator
        a(142 + 13 * k, "lamp", -8, 0.85, 0.3)
    a(150, "foley-fabric-slide", -3)
    a(T("carefully.") - 24, "squeak", -12, 0.7)
    a(194, "whoop", -14, 1.3, 0.6)
    a(219, "whoosh-slow-medium", -3)                                           # the train to France
    loop(222, 300, "train", -6, 1.05)
    a(228, "trainwhistle", -9, 1.05, -0.2)
    word(243, -3, -0.3)
    a(268, "klaxon", -22, 1.3, dur=0.5)
    a(T("France"), "shimmer-short-bright", -5)
    a(304, "steam", -7, 1.0)
    a(T("gave"), "transform-fill", -6)
    a(T("blood"), "heart", -2)
    a(329, "notification-failure-pluck", -7)
    a(T("ticket.") - 12, "money-coin-drop", -4)
    a(T("ticket.") + 2, "money-register", -6)
    a(T("ticket.") + 6, "foley-paper-slide", -2)


# ================================================================== the coin
@fx("c1")
def _():
    auto({"Ram": None, "Str": None, "Drop": None, "Bar": ("impact-light-firm", -4, 1.2), "USA": ("impact-heavy-hard", 0, 0.9), "Scroll": ("foley-paper-slide", 2, 0.9), "Num.019": ("data-number-land", -1)})
    a(8, "shimmer-short-bright", -6)
    a(T("stands") - 4, "money-coin-spin", -2, 0.9, 0.3)
    a(57, "impact-medium-firm", -2, 1.0, 0.3)
    a(60, "money-coin-drop", -2, 0.8, 0.3)
    a(T("golden money"), "shimmer-medium-bright", -5, 1.0, 0.2)
    a(101, "impact-medium-hard", -2)
    a(102, "celldoor", -14, 1.3, dur=0.8)
    loop(147, 308, "chug", -12, 1.2)                                           # the mint
    for m, x in enumerate((-0.45, -0.15, 0.15, 0.45)):
        for k in range(14):
            f = 153 + 3 * m + 11 * k
            g = -4 - 2.0 * m - (8 if f > 287 else 0)
            a(f, "stamp", g, (1.0, 1.08, 0.94, 1.14)[m], x)
            if m < 2:
                a(f + 3, "clink", -9 - 2 * m, RN.uniform(.85, 1.15), x + 0.3)
    a(190, "money-coins-pour", -3, 0.95, 0.3)
    a(235, "money-coins-pour", -3, 1.05, 0.3)
    ticks(T("almost") - 6, T("half") + 20, 18, 0.9, 1.7, -9)
    word(T("half") + 12, -2, 0, True)
    a(T("twenty dollars"), "money-coin-stack", -3)
    a(287, "digital-power-down", -9, 0.8)
    walk(300, 322, 10, -6, 0.9)
    a(T("off") - 2, "mechanical-latch-heavy", -1, 0.9, -0.3)
    a(357, "impact-deep-hard", 0)
    a(358, "crash", -9, 0.9, -0.3, dur=1.2)
    a(359, "money-coins-pour", -1, 0.9, -0.3)
    a(T("the order"), "whoosh-medium-hard", -4, 0.9, 0.3)
    a(378, "impact-medium-firm", -2, 0.9, 0.3)
    for k in range(2):                                                         # two for the museum
        a(T("two") - 2 + 7 * k, "money-coin-drop", -2, 1.0 + 0.1 * k, 0.2)
    a(T("museum."), "foley-glass-touch", 1, 0.9, 0.2)
    a(T("museum.") + 6, "mechanical-lock-light", -3)
    a(T("Melt"), "fire", -3, 0.8, dur=2.6)
    loop(T("Melt"), 503, "flood", -12, 0.55, cut=700)
    for f in range(461, 503, 2):                                               # coins rain into the pot
        a(f, ("clink", "money-coin-drop")[f % 3 == 0], -9 - (f % 3), RN.uniform(.8, 1.2), RN.uniform(0, .4))
    for f in (463, 474, 486, 497):
        a(f, "sizzle", -7, RN.uniform(.9, 1.1), 0.2)
    loop(505, 636, "crickets", -17)                                            # on tiptoe past the guard
    for k in range(13):
        a(510 + 9.4 * k, "foley-wood-touch", -8, 1.2 + 0.05 * (k % 2), -0.4 + 0.06 * k)
    for k in range(14):
        a(512 + 9.0 * k, "clink", -10, RN.uniform(.8, 1.1), -0.3 + 0.05 * k)
    for f in (552, 575, 581, 607, 629):
        a(f, "money-coin-drop", -3, RN.uniform(.95, 1.15), -0.2)
    a(T("quietly") - 4, "groan", -15, 1.5, 0.4, dur=1.2)                       # the guard snores
    a(566, "swish-soft", -5)
    a(T("building.") + 2, "doorcreak", -9, 1.1, 0.5)


@fx("c2")
def _():
    auto({"Sea": None, "popin:Num.002": None, "Tick": ("writing-marker-tick", -2), "Badge": ("impact-light-hard", 0, 1.1), "Say.022": None})
    for k in range(4):                                                         # four men run after a coin
        walk(3 + 2 * k, 84, 11, -9, 0.95 + 0.06 * k, (-0.1 * k, 0.1))
    loop(1, 84, "fan", -19, 1.6)
    a(6, "whistle", -10, 1.0, -0.4)
    a(4, "money-coin-spin", -2, 1.0, 0.3)
    a(46, "money-coin-spin", -4, 1.1, 0.3)
    a(60, "whistle", -13, 1.1, -0.5)
    loop(86, 158, "wind", -12, 1.0)
    a(92, "money-coin-spin", -2, 0.9, -0.3)
    a(T("king") - 4, "foley-fabric-slide", 0)
    a(128, "swish-medium", -4)
    a(T("Egypt.") - 2, "shimmer-short-sparkle", -5)
    a(146, "whoop", -15, 0.8)
    word(161, 0, 0, True)
    a(168, "mechanical-latch-light", 0, 0.9)                                   # the case, the money
    a(T("buyer,") - 2, "money-notes", -2)
    a(214, "foley-glass-touch", -3)
    a(232, "swish-soft", -5)
    g0 = T("and grabbed")
    a(g0 - 1, "swipe-fast-firm", 0)
    a(g0 + 1, "foley-wood-touch", 2, 0.9)
    a(g0 + 3, "impact-medium-hard", -2)
    for i in range(3):
        a(g0 + 7 + 4 * i, "foley-fabric-slide", 1, 1.0 + 0.1 * i, (-0.4, 0, 0.4)[i])
        a(g0 + 11 + 4 * i, "swish-medium", -4, 1.0, (-0.4, 0, 0.4)[i])
    a(g0 + 15, "metal", -9, 1.3, dur=0.5)
    loop(296, 336, "siren", -19, 1.0, 0.4)
    a(300, "whoosh-slow-hard", -2, 0.9)
    loop(336, 463, "waves", -16, 1.1)                                          # half a million, and one
    for k in range(16):
        a(T("half") + 2 * k, ("clink", "money-coin-drop")[k % 4 == 0], -9, RN.uniform(.8, 1.2), RN.uniform(-.6, .6))
    word(367, -2, 0, True)
    a(386, "bass-sub-drop-short", -5)
    a(388, "money-coins-pour", -2, 0.8)
    a(T("exactly") + 1, "whoosh-medium-soft", -3, 1.0)
    a(T("exactly") + 4, "money-coin-spin", 0, 0.95)
    a(T("one is"), "data-number-land", 0, 1.1)
    a(T("legal"), "notification-success-chime", -5)
    a(465, "murmur", -15, 1.0, dur=1.8)                                        # the auction
    a(473, "impact-light-firm", -4)
    for k, f in enumerate((482, 489, 496, 502, 507, 511)):
        a(f, "swish-soft", -6, 1 + .05 * k, RN.uniform(-.6, .6))
        a(f + 2, "pop-small-in", -7, 0.9 + 0.06 * k, RN.uniform(-.6, .6))
    ticks(T("paid") - 4, T("nineteen") + 14, 24, 0.8, 2.0, -7)
    word(T("nineteen") + 14, 1, 0.2, True)
    a(T("million") + 8, "gavel", 2)
    a(T("million") + 9, "celebration-applause-big", -12, dur=2.0)
    a(T("million") + 12, "celebration-popper", -5)


@fx("c3")
def _():
    auto(cams=False)
    a(4, "money-coin-drop", -3, 0.9)
    loop(4, 150, "murmur", -24)
    a(T("twenty"), "money-coin-stack", -4)
    walk(30, 72, 10, -7, 1.0, (0.7, 0.3))                                      # the man with the pizza
    a(44, "props-shop-bell", -7, 1.1, 0.5)
    a(70, "swish-medium", -4, 1.0, 0.4)
    a(T("pizza") + 1, "foley-card-slide", 0, 0.8, 0.2)
    a(T("pizza") + 3, "sizzle", -10)
    a(T("Please") - 7, "swipe-fast-firm", -1)
    for k in range(5):
        a(T("Please") - 7 + 2 * k, "pop-medium-in", -5, 0.9 + 0.08 * k, -0.4 + 0.2 * k)
    a(T("don't."), "impact-medium-firm", -3)


# ================================================================== the rhinos
@fx("r1")
def _():
    auto({"Hero": None, "dust:": None}, first=False)
    a(2, "whoosh-slow-hard", -4, 1.0)
    a(11, "move-spring", -4)
    a(14, "whoosh-fast-medium", -5)
    a(25, "impact-medium-firm", 1, 0.95)
    a(25, "appear-poof", -6)
    a(T("Two."), "data-number-land", -1)
    a(T("Two.") + 4, "snort", -4, 1.0, 0.3)


@fx("r2")
def _():
    auto({"RhE_": None, "RhF_": None}, cams=False)
    loop(1, 196, "birds", -13, 0.9)
    loop(1, 350, "crickets", -24, 0.8)
    for f, g, x in ((10, -3, -0.2), (30, -5, -0.2), (58, -4, 0.3), (72, -6, 0.3), (96, -6, 0.3)):
        a(f, "stomp", g, 1.05, x)
    a(36, "snort", -3, 0.95, -0.3)
    a(94, "snort", -5, 1.15, 0.35)
    a(124, "stomp", -6, 0.95, -0.3)
    a(150, "stomp", -6, 1.0, 0.3)
    a(168, "snort", -5, 1.05)
    a(196, "whoosh-slow-hard", -2, 0.95)                                       # the globe
    a(204, "move-spin", -4)
    a(213, "impact-heavy-firm", -2, 1.0, -0.1)
    a(218, "impact-heavy-firm", -3, 1.1, 0.1)
    a(224, "whoosh-medium-medium", -4)
    for k in range(4):
        walk(232 + 2 * k, 262, 9, -8, 0.9 + 0.05 * k, (-0.6 + 0.4 * k, -0.6 + 0.4 * k))
    a(T("rifles."), "mechanical-ratchet-heavy", 0, 1.1, -0.3)
    a(T("rifles.") + 5, "mechanical-latch-heavy", 1, 1.0, 0.3)
    a(T("Day"), "shimmer-short-bright", -7)
    a(T("night."), "mechanical-switch-heavy", -4, 0.8)
    loop(T("night.") - 4, 351, "crickets", -8)
    a(T("night.") + 8, "owl", -12, 1.0, 0.5)


@fx("r3")
def _():
    auto({"Phone6": None, "Fr": None, "dust:": None, "RhT_": None, "popin:Bub": ("notification-message-in-clear", -2), "popin:Num": None})
    loop(1, 140, "birds", -14, 0.85)
    for f, g in ((8, -4), (28, -6), (48, -6)):
        a(f, "stomp", g, 0.9, 0.2)
    a(22, "snort", -4, 0.85, 0.2)
    walk(64, 98, 9, -7, 1.0, (-0.7, -0.3))
    a(T("desperate") + 2, "mechanical-shutter-heavy", 2, 1.0, -0.2)            # he takes the picture
    a(T("desperate") + 3, "click-snap-firm", -2, 1.2)
    a(130, "whoosh-slow-hard", -2, 0.9)
    a(138, "faller-1s-strong", -5, 1.1, to=157)
    a(157, "impact-deep-hard", 1)                                              # the giant phone lands
    a(158, "foley-glass-touch", 2, 0.5)
    a(158, "rubble", -9, 1.0, dur=1.0)
    a(T("Tinder."), "phone-vibrate-hand", 0)
    a(T("Tinder.") + 8, "notification-message-in-soft", -4)
    walk(184, 206, 9, -7, 1.0, (0.4, 0.2))
    a(T("His profile"), "swipe-medium-firm", -2)
    for f, n in ((262, 30), (306, 30), (349, 22)):
        a(f, "keyboard-typing-quick-short", -9, 1.1, 0.1, to=f + n)
    a(T("literally"), "heart", -2)
    a(392, "whoosh-medium-hard", -3)
    a(T("Six") + 3, "transform-stretch", -3)
    ticks(398, 412, 8, 0.9, 1.5, -6)
    a(420, "faller-1s-soft", -5, 1.3, to=427)
    a(427, "impact-heavy-hard", 2, 0.9)                                        # the scales
    a(427, "metal", -6, 0.8, dur=1.0)
    a(429, "data-number-land", -1)
    a(430, "groan", -9, 0.9, dur=1.0)
    many(range(467, 474), "foley-fabric-touch", -4, (1.1, 1.5))
    a(T("Loves"), "crunch", -4, 1.1)
    for f in (480, 489, 498, 507):
        a(f, "crunch", -5, RN.uniform(.95, 1.15), 0.1)
    a(476, "snort", -6, 0.95)


@fx("r4")
def _():
    auto({"dust:": None, "popin:Sex": ("pop-medium-bubble", -4)}, cams=False)
    loop(1, 150, "wind", -12, 0.8)
    a(1, "bass-sub-drop-long", -9, 0.9, dur=3.0)
    a(T("died."), "shimmer-long-soft", -3, 0.9)
    a(T("died.") + 8, "appear-dissolve", -3, 0.9)
    a(68, "swish-soft", -7)
    a(82, "data-number-land", -2, 0.9)
    a(84, "impact-medium-soft", -3, 0.9)
    a(96, "stomp", -8, 1.0, -0.3)


@fx("r5")
def _():
    auto({"Swim": None, "Cell": None, "Lid": None, "dust:": None, "popin:Sph": ("pop-small-bubble", -5, 1.1), "popin:Think": ("pop-large-bubble", -3), "Stop": None, "Cup": None, "popin:Sex": ("pop-medium-in", -5)}, cams=False)
    a(12, "foley-fabric-slide", 1, 0.8)                                        # the curtain falls
    a(20, "swipe-slow-firm", -3, 0.8)
    a(T("story.") - 6, "impact-medium-soft", -4, 0.8)
    a(T("But"), "vrewind", -9, 1.1)
    a(T("But") + 4, "whoosh-medium-hard", -3)                                  # and is pulled away again
    a(75, "foley-fabric-slide", 2, 1.1)
    loop(80, 294, "hum", -20, 1.3)
    a(T("frozen") - 3, "steam", -1)
    a(T("frozen"), "shimmer-medium-bright", -6, 1.3)
    a(T("frozen") + 16, "steam", -6, 1.1)
    many((112, 118, 125, 133, 141, 148), "squeak", -14, (1.5, 2.1), 0.4)       # the frozen swimmers shiver
    a(T("collected"), "foley-glass-touch", -2, 1.0, -0.2)
    for f in (178, 186, 194, 201):
        a(f, "pop-small-bubble", -5, 0.9 + 0.004 * (f - 170), 0.1)
    for k, f in enumerate(np.linspace(222, 262, 14)):                          # a flash for every embryo
        a(f, "zip-in-soft", -9, 1.1 + 0.03 * k, 0.5 * (-1) ** k)
        a(f + 3, "tone-ding-high", -10, 0.8 + 0.05 * k, 0.5 * (-1) ** k)
        a(f + 3, "pop-small-in", -8, 1 + 0.03 * k, 0.5 * (-1) ** k)
    ticks(222, 266, 20, 0.9, 1.8, -10)
    a(T("thirty-nine") + 14, "data-number-land", -1)
    a(295, "whoosh-medium-medium", -4)                                         # into the nitrogen
    a(300, "mechanical-latch-heavy", -2, 0.9)
    a(302, "steam", 2, 0.9)
    a(318, "props-splash", -4, 1.2)
    a(333, "metal", -7, 0.9, dur=0.8)
    a(334, "steam", -1, 0.8)
    a(350, "snort", -5, 1.0, 0.4)
    a(376, "shimmer-short-soft", -6, 1.0, 0.3)
    a(394, "whoosh-slow-medium", -2)
    for k, f in enumerate((430, 440, 450, 460, 470)):                          # everything goes into the thermos
        a(f, "swish-medium", -5, 1.0 + 0.07 * k, 0.1 * (-1) ** k)
        a(f + 6, "pop-small-bubble", -5, 0.9 + 0.07 * k)
    a(480, "shimmer-medium-soft", -7)
    a(501, "foley-plastic-touch", 3, 0.9)
    a(508, "metal", -6, 1.5, dur=0.4)
    a(508, "mechanical-lock-light", 0)
    a(516, "mechanical-ratchet-light", -2, 1.0)


# ================================================================== the ones
@fx("e1")
def _():
    auto({"Hero": None, "Stamp6": None, "Cycad": None, "Trophy": None, "Fl": None, "Sock": None, "Co": None, "Ball": None, "dust:": None}, first=False)
    a(2, "whoosh-slow-hard", -4, 1.05)
    a(11, "move-spring", -4, 1.05)
    a(14, "whoosh-fast-medium", -5, 1.05)
    a(25, "impact-medium-firm", 1, 1.0)
    a(25, "appear-poof", -6)
    a(T("One."), "data-number-land", -1)
    L = ((76, "foley-paper-slide", 2, 1.0), (89, "foley-wood-touch", 2, 0.8), (102, "metal", -5, 1.1), (115, "gem", 3, 1.0), (128, "foley-fabric-touch", 4, 0.9), (141, "money-coin-drop", 0, 1.0), (154, "move-bounce", -2, 1.0))
    for k, (f, s, g, p) in enumerate(L):                                       # everything that is the only one falls on the step
        x = (-0.2, 0.2, 0.25, -0.2, 0.05, -0.1, 0.3)[k]
        a(f - 1, "swish-medium", -7, 1.2, x)
        a(f, "impact-light-firm", -2, 0.9 + 0.05 * k, x)
        a(f + 1, s, g, p, x, dur=0.9)
    a(178, "shimmer-short-sparkle", -7)


@fx("e2")
def _():
    auto({"Box": None, "Shil": None, "Bar": None, "Brill": None, "Parcel": None, "popin:Say": None, "Stamp6": ("foley-paper-touch", 2), "popin:Num": None, "Doll": None})
    a(8, "foley-paper-slide", 1)
    a(24, "swish-soft", -4)
    a(T("ugly"), "notification-failure-pluck", -7)
    a(30, "foley-paper-touch", 3)
    word(102, -3, -0.1)
    a(T("British") - 2, "impact-medium-soft", -2, 1.0)
    word(144, -4, 0.1)
    loop(150, 290, "waves", -9)
    a(158, "gulls", -12, 1.0, 0.4)
    a(T("running") - 2, "props-box-open", -1)
    for k in range(6):                                                         # he shakes the empty box
        a(T("running") + 6 + 5 * k, "foley-wood-touch", -3, 1.0 + 0.1 * (k % 2), -0.2)
    loop(190, 246, "murmur", -12, 1.1)
    a(T("The ship"), "shiphorn", -8, 1.0, 0.4)
    a(T("The ship") + 6, "waves", -5, 1.1, 0.3, dur=2.4)
    a(262, "whoosh-fast-soft", -4, 1.0, 0.2)
    a(275, "foley-paper-touch", 4, 0.9, -0.2)                                  # one sheet is all it brought
    a(T("enough.") + 2, "notification-failure-deflate", -7)
    a(291, "whoosh-medium-medium", -4)
    for f in (306, 326):                                                       # the printing press
        a(f - 7, "mechanical-slider-heavy", -2, 1.0)
        a(f, "impact-heavy-firm", -1, 1.05)
        a(f + 1, "stamp", -4, 0.8)
        a(f + 9, "foley-paper-slide", 1, 1.1)
    a(T("the local"), "props-shop-bell", -12)
    a(349, "drawer", -2, 0.9)                                                  # old papers fly over his shoulder
    loop(350, 510, "birds", -20)
    for k in range(9):
        a(360 + 5 * k, "foley-paper-slide", -3, 0.95 + 0.05 * (k % 3), -0.2)
        a(376 + 5 * k, "foley-paper-touch", -2, 0.9 + 0.05 * (k % 4), -0.5)
    a(T("finds"), "shimmer-short-sparkle", -4)
    a(T("and sells") + 2, "swish-soft", -4)
    for k in range(6):                                                         # six shillings
        a(474 + 5.4 * k, "money-coin-drop", 0, 0.9 + 0.05 * k, -0.3 + 0.1 * k)
    word(T("six shillings."), -3, -0.2, True)
    a(512, "murmur", -14, 1.0, dur=1.6)                                        # the scales
    a(524, "whoosh-slow-medium", -3)
    a(T("In 2014") + 20, "foley-paper-touch", 3)
    a(T("In 2014") + 21, "groan", -12, 1.4, dur=0.8)
    ticks(534, 566, 26, 0.8, 2.0, -7)
    word(567, 1, 0, True)
    a(569, "gavel", 1)
    a(570, "celebration-applause-big", -13, dur=2.0)
    for f in range(635, 676, 4):                                               # gold and diamonds change nothing
        a(f, "impact-light-hard", -3, RN.uniform(.9, 1.1), 0.2)
        a(f, "clink", -6, 0.6, 0.2)
    for f in (681, 686, 691, 696):
        a(f, "gem", 2, RN.uniform(.9, 1.15), 0.2)
    a(636, "groan", -13, 1.3, 0.2, dur=1.6)                                     # the pan with the gold slowly wins ground
    k = T("ever sold.") + 7                                                    # the stamp slams down, the gold flies off
    a(k - 3, "whoosh-fast-hard", -2, 1.0, -0.2)
    a(k + 4, "impact-heavy-firm", 1, 1.0, -0.2)
    a(k + 5, "groan", -10, 1.5, 0.0, dur=0.7)
    for i in range(7):
        a(k + 4 + 2.6 * i, "clink", -4, RN.uniform(.7, 1.2), 0.1 + 0.05 * i)
    for i in range(3):
        a(k + 7 + 5 * i, "gem", 0, RN.uniform(.9, 1.2), 0.3)


@fx("e3")
def _():
    auto({"popin:Say": None, "popout:Say": None, "Box": None, "Shard": None, "popin:Num": None})
    loop(1, 460, "fire", -14, 0.9, -0.4)                                       # fireplace
    loop(1, 418, "time-clock", -18, 0.9, 0.4)
    a(66, "foley-glass-touch", -3)
    word(115, -4, -0.1)
    a(139, "knock", -2, 1.0, 0.5)
    a(147, "doorcreak", -3, 1.0, 0.5)
    walk(158, 196, 9.5, -5, 0.95, (0.6, 0.2))
    a(T("with a second") + 6, "foley-paper-slide", 2)
    a(T("with a second") + 8, "notification-alert-soft", -8)
    a(T("buys it.") - 2, "money-notes", 0)
    a(T("buys it.") + 10, "foley-wood-slide", -3)
    a(T("He takes") + 7, "foley-fabric-slide", 1)
    a(T("cigar."), "foley-paper-touch", -2)
    a(286, "match", 2)                                                         # the candle, and the stamp burns
    a(300, "fire", 2, 1.3, dur=1.9)
    a(312, "sizzle", -6, 1.2)
    a(346, "steam", -8, 0.9)
    a(351, "whoosh-slow-medium", -4)
    a(358, "foley-paper-touch", -3, 0.8)
    a(T("only one."), "impact-deep-firm", -3)
    op = 430
    a(421, "swish-medium", -3)
    a(op, "drawer", 2)
    a(op + 4, "appear-poof", -4)
    a(op + 5, "squeak", -6, 1.4)                                               # only a moth
    a(op + 8, "swish-soft", -8, 1.6)
    a(op + 16, "swish-soft", -9, 1.7, 0.3)
    a(472, "whoosh-fast-medium", -4)
    a(484, "crash", -7, 1.5, -0.3, dur=1.1)                                    # the other vase
    a(485, "foley-glass-touch", 3, 0.7, -0.3)
    for k in range(7):
        a(487 + 2.2 * k, "gem", -1, RN.uniform(.6, .9), RN.uniform(-.6, 0))
    word(488, -3, 0.2)


@fx("e4")
def _():
    auto({"popin:Box": None, "Box": None, "dust:": None, "popin:Sign": ("impact-light-firm", -3, 0.9), "popin:Sex": ("pop-medium-in", -4), "popout:Pair": None, "popout:Sex": None, "popout:Bow": None}, cams=False)
    loop(1, 90, "wind", -14, 0.9)
    a(19, "swish-soft", -7)
    a(T("loneliest"), "tone-ding-low", -8, 0.8)
    a(46, "foley-paper-touch", -6, 0.7)
    a(91, "foley-paper-slide", -2)
    loop(91, 250, "birds", -9, 0.95)
    arr = T("and finds") + 12
    for k, f in enumerate(np.arange(94, arr, 9.5)):                            # through the undergrowth
        a(f, "crunch", -7 - 1.5 * (k % 2), RN.uniform(.9, 1.15), -0.3 + 0.03 * k)
    a(T("and finds") - 4, "foley-paper-slide", -4, 0.8, -0.3)
    a(arr + 1, "shimmer-medium-bright", -3)
    a(T("strange") + 4, "pop-large-bubble", -5)
    a(T("It looks like") + 16, "writing-marker-draw", -3, 1.0, dur=0.5)
    a(T("It looks like") + 17, "pop-medium-in", -5)
    q = T("It isn't.") - 1
    a(q, "impact-heavy-hard", 0, 0.95)                                         # the stamp NO
    a(q, "stamp", -2, 0.8)
    a(317, "whoosh-slow-hard", -3, 0.9)
    st_ = T("the dinosaurs.") + 2
    for k, f in enumerate(np.arange(325, st_ + 4, 13)):
        a(f, "stomp", -1, 0.85 + 0.04 * (k % 2), -0.5 + 0.12 * k)
    a(st_ + 6, "growl", -6, 0.9, 0.1)
    a(st_ + 20, "crunch", -4, 0.8, 0.1)
    a(T("This one"), "swish-soft", -6)
    a(452, "transform-deflate", -4, 1.1, 0.3)                                  # she goes up in smoke
    a(456, "appear-poof", 0, 1.0, 0.3)
    a(T("male.") + 14, "notification-failure-pluck", -6)
    a(483, "pop-medium-bubble", -4)
    a(484, "appear-poof", -3, 1.1)
    for k in range(5):
        walk(486 + 1.7 * k, 546, 7.5, -10, 1.0 + 0.05 * k, (-0.3 + 0.15 * k, -0.6 + 0.3 * k))
    a(T("looking"), "whistle", -14, 1.1)


@fx("e5")
def _():
    auto({"Tumble": None, "Date": None, "Ext": None, "Say": None, "popin:Brk": None, "popin:Cross": None, "popin:Cycad": None, "popin:Say": None, "popout:Say": None, "popin:Num": None, "popin:Ext": None, "dust:": None}, cams=False)
    loop(1, 188, "birds", -12, 1.0)
    for k, f in enumerate(np.arange(4, 86, 8.5)):                              # year after year on foot
        a(f, "crunch", -8 - 1.5 * (k % 2), RN.uniform(.9, 1.15), 0.1 * (-1) ** k)
    for k, f in enumerate((1, 27, 55)):
        a(f + 1, "data-number-land", -5, 0.9 + 0.1 * k)
        a(f + 1, "foley-wood-touch", -4, 0.9 + 0.1 * k)
        a(f, "swish-medium", -7, 1.0, 0.3)
    loop(80, 140, "fan", -5, 1.9)                                              # the drone
    a(78, "whoosh-medium-hard", -5, 1.2, 0.5)
    a(T("With drones."), "beep", -14, 1.6)
    a(138, "riser-1s-soft", -8, 1.2, to=150)
    a(139, "digital-scan-clear", -4, 1.0)
    for k in range(20):
        a(141 + 2.1 * k, "data-tick", -5, 1.0 + 0.03 * k, RN.uniform(-.7, .7))
    for k in range(9):
        a(149 + 4.3 * k, "notification-error-soft", -11, 1.0 - 0.02 * k, RN.uniform(-.7, .7))
    a(T("Nothing.") - 1, "notification-failure-thud", -1)
    loop(191, 228, "wind", -10, 1.0)
    for k in range(4):
        a(200 + 7 * k, "foley-paper-touch", -8, 0.7 + .1 * k, -0.4 + 0.2 * k)  # tumbleweed
    a(229, "whoosh-slow-hard", -3, 1.0)
    for k in range(20):                                                        # hundreds, all over the world
        a(244 + 2.1 * k, "pop-small-in", -6, 0.85 + 0.035 * k, RN.uniform(-.6, .6))
    a(T("gardens"), "shimmer-short-bright", -7)
    loop(320, 400, "chug", -10, 1.5)                                           # the copying machine
    for k in range(5):
        a(328 + 15 * k, "digital-scan-clear", -7, 1.1)
        a(337 + 15 * k, "foley-plastic-slide", 0, 1.0, 0.3)
        a(340 + 15 * k, "pop-medium-bubble", -5, 1.0, 0.3)
    a(T("a clone of him."), "tone-ding-high", -8)
    loop(401, 494, "murmur", -24, 1.1)                                         # the date
    a(404, "props-shop-bell", -9)
    for k, f in enumerate((427, 439, 451)):
        a(f, "pop-medium-bubble", -4, 1.1 + 0.12 * k)
        a(f, "heart", -6, 1.2)
    a(T("it's himself.") - 2, "foley-card-slide", 0)
    a(466, "pop-small-out", -4)
    for k in range(3):
        a(467 + k, "foley-glass-touch", -3, 1.3 + 0.1 * k, 0.1)
    a(T("himself."), "notification-failure-deflate", -4)
    a(T("By the way,"), "foley-paper-slide", -4)
    for f, g in ((552, 2), (574, -2), (589, -1)):                              # his name falls down in wooden letters
        a(f - 1, "faller-1s-soft", -12, 1.6, to=f)
        a(f, "woodtock", g + 1, 0.8)
        a(f, "impact-heavy-firm", g - 3, 1.05)
    a(553, "appear-poof", -5)
    a(T("Wood.", k=1), "woodtock", 0, 0.9)
    a(T("Remember"), "shimmer-short-sparkle", -5)


@fx("e6")
def _():
    auto(E6)
    f0 = T("the crystal.") - 6
    a(f0 - 2, "swish-medium", -5, 1.1)
    a(f0, "foley-glass-touch", 3, 0.9)
    a(f0, "impact-light-firm", -4)
    a(f0 + 3, "shimmer-medium-sparkle", -3)
    a(56, "swish-soft", -6)
    loop(60, 226, "murmur", -12, 1.0)                                          # the market
    a(62, "props-shop-bell", -12, 1.0, 0.4)
    walk(62, T("buys") + 16, 9.5, -7, 1.0, (-0.6, -0.1))
    a(T("a little orange") + 2, "gem", 4, 1.0)
    a(T("a little orange") + 4, "swish-soft", -7)
    a(T("at a market.") + 2, "money-coin-drop", -3)
    a(T("at a market.") + 10, "money-coin-stack", -6)
    a(T("Nothing special."), "foley-card-slide", -1)
    a(T("Nothing special.") + 4, "gem", 1, 0.9)
    a(T("special."), "notification-failure-pluck", -7)
    cut = T("and he can't") - 8
    loop(230, cut, "drill", -15, 1.5)                                          # the grinding wheel
    a(229, "whoosh-medium-medium", -4)
    loop(232, cut, "flood", -18, 1.6)
    a(cut, "swish-soft", -4)
    a(cut + 4, "shimmer-medium-sparkle", -3)
    a(T("what it is.") + 6, "crickets", -10, 1.0, dur=1.2)
    a(299, "foley-card-slide", 1, 0.9)                                         # parcel, lorry, laboratory
    a(304, "props-tape", -3)
    a(310, "whoosh-medium-hard", -3, 1.1, -0.3)
    a(T("lab.") - 3, "doorcreak", -11, 1.3, 0.4)
    a(T("lab.") + 4, "foley-plastic-slide", -1, 0.9, 0.3)
    loop(340, 434, "hum", -19, 1.4)
    a(T("the lab"), "mechanical-ratchet-light", -3, 1.1)
    f0, f1 = T("never", k=0) + 14, T("nature") + 2
    for k in range(18):                                                        # crosses on every known mineral
        u = (k / 18) ** 0.85
        a(f0 + (f1 - f0) * u, "writing-marker-tick", -5, 0.95 + 0.02 * k, RN.uniform(-.5, .5))
    a(f1 + 1, "pop-large-bubble", -3, 0.9)
    a(434, "transform-grow", -3)
    a(441, "foley-paper-slide", 0, 0.8)
    a(T("brand") + 12, "celebration-confetti", 0)
    a(T("brand") + 12, "celebration-popper", 0)
    a(T("brand") + 10, "notification-success-chime", -4)
    a(T("mineral."), "celebration-applause-small", -9, dur=1.6)
    for k in range(7):                                                         # digging for the second one
        a(488 + 9 * k, "shovel", -5, 0.95 + 0.05 * (k % 3), 0.25 * (-1) ** k)
        a(493 + 9 * k, "rubble", -15, 1.5, 0.3 * (-1) ** k, dur=0.7)
    a(T("second one."), "notification-failure-pluck", -5)
    a(557, "whoosh-slow-medium", -3)
    a(T("One stone.") + 1, "data-number-land", -1)
    a(T("One stone."), "shimmer-short-bright", -5)
    a(T("A third") - 6, "foley-glass-touch", 1, 1.0)
    ticks(T("A third") - 4, T("A third") + 16, 9, 1.0, 1.5, -5)
    a(T("A third") + 17, "beep", -11, 1.3)
    a(T("It weighs") + 2, "gem", 3, 0.9, -0.2)
    a(T("a paper clip.") - 3, "swish-soft", -5, 1.2)
    a(T("a paper clip.") - 2, "metal", -8, 1.9, 0.2, dur=0.5)
    a(T("a paper clip."), "click-clip-firm", -2, 1.0, 0.2)
    a(T("a paper clip.") + 6, "groan", -18, 1.9, dur=0.6)


E6 = {"dust:": None, "Say": None, "popin:Say": None, "popin:Num": None, "popout:Num": None, "popin:": None, "popout:": None, "land:": None}


@fx("e7")
def _():
    auto({"land:": None, "popin:": None, "dust:": None}, cams=False)
    loop(1, 270, "murmur", -30)
    a(1, "props-page-turn", -4)
    for k, w in enumerate(("bismuth,", "antimony,", "oxygen.")):               # the jars come down
        f = T(w) - 1
        a(f, "foley-glass-touch", 3, 0.85 + 0.12 * k, -0.3 + 0.3 * k)
        a(f, "impact-light-firm", -3, 0.9 + 0.1 * k, -0.3 + 0.3 * k)
        a(f - 1, "swish-medium", -7, 1.0 + 0.1 * k)
    a(T("bismuth,") - 7, "gem", 1, 0.9, -0.3)
    a(T("oxygen.") + 8, "pop-small-bubble", -5, 1.2)
    fe = T("Earth") - 3
    a(fe, "move-spring", -4)                                                   # the Earth is the cook
    a(fe + 2, "swish-medium", -5)
    a(fe + 4, "metal", -11, 1.2, dur=0.6)
    fa = T("all the ingredients") - 2
    for k in range(18):
        a(fa + 1.6 * k, "foley-glass-touch", -4, RN.uniform(.8, 1.25), RN.uniform(-.7, .7))
    a(fa + 30, "impact-medium-soft", -4)
    loop(fe, 272, "bubbles_", -13, 1.0, 0.2)
    lid = T("it just cooked") + 8
    a(T("As far as") + 2, "foley-wood-touch", -3, 1.1, 0.2)
    a(T("it just cooked") + 2, "zapp", -11, 0.9, 0.2, dur=0.5)
    a(T("it just cooked") + 2, "appear-burst", -3)
    a(lid, "metal", -4, 1.2, dur=0.9)
    a(lid + 2, "steam", -4)
    a(lid + 4, "shimmer-short-sparkle", -3)
    a(T("once.") - 1, "props-doorbell", -6, 1.3)                               # the bell on the counter
    a(T("once."), "data-number-land", -3)


# ================================================================== the zeros
@fx("z1")
def _():
    auto({"Hero": None, "dust:": None, "land:": None}, cams=False, first=False)
    a(1, "whoosh-slow-medium", -4)
    a(T("beat"), "swish-soft", -7)
    jump = next((e["f"] for e in json.load(open(f"{R}/renders6/ev/z1.json"))["e"] if e["kind"] == "dust"), 52)
    a(jump - 14, "move-spring", -4, 1.1)
    a(jump - 11, "whoosh-fast-medium", -5, 1.1)
    a(jump + 1, "impact-medium-firm", 1, 1.05)
    a(jump + 1, "appear-poof", -6)
    a(T("zero.") - 2, "riser-1s-strong", -5, 1.2, to=102)
    a(T("zero."), "data-number-land", -2)
    a(99, "whoosh-fast-hard", -1, 0.9)                                         # into the hole of the 0
    a(97, "impact-deep-firm", -3)


@fx("z2")
def _():
    auto({"land:": None, "dust:": None, "popin:Num": None, "popout:Num": None, "popin:": None}, cams=False)
    a(1, "shimmer-long-soft", -5, 0.9)
    loop(1, 57, "hum", -14, 1.8)
    for k in range(7):                                                         # electrons go round
        a(4 + 8 * k, "swish-soft", -11, 1.5, 0.6 * (-1) ** k)
    word(T("oganesson.") - 1, -2)
    el = T("Element")
    a(el - 7, "whoosh-medium-medium", -4, 1.1)
    ticks(el - 4, el + 28, 16, 0.9, 1.9, -6)
    a(el + 30, "data-number-land", 0)
    a(el + 30, "tone-ding-high", -6, 1.2)
    a(T("You can't dig") - 4, "whoosh-fast-medium", -4)
    for k in range(3):
        a(T("You can't dig") + 3 + 9 * k, "shovel", -2, 1.0 + 0.06 * k, 0.1)
    a(T("dig") + 6, "rubble", -13, 1.4, dur=0.8)
    a(T("up."), "notification-error-soft", -6)
    a(T("You can't buy"), "props-shop-bell", -8)
    a(T("You can't buy") + 6, "foley-wood-touch", -2, 0.9)
    a(T("You can't buy") + 14, "impact-light-firm", -2)
    a(T("buy"), "money-register", -12, 0.8)
    a(T("it.", k=1), "notification-error-clear", -7)
    k3 = T("You have to build") - 4
    loop(k3, T("In 2002,") - 6, "crane", -15, 1.1)                             # the crane puts atom on atom
    f0, f1 = k3 + 4, T("In 2002,") - 27
    for k in range(20):
        u = k / 19
        a(f0 + (f1 - f0) * u, "pop-small-in", -6, 0.9 + 0.03 * k, 0.25 * (-1) ** k)
        if k % 2 == 0:
            a(f0 + (f1 - f0) * u, "click-snap-firm", -6, 0.9 + 0.02 * k, 0.25 * (-1) ** k)
    for k in range(10):
        a(f0 + (f1 - f0) * (k + 1) / 10, "data-tick", -6, 1 + 0.06 * k)
    a(f1 + 4, "data-number-land", -1, 1.1)
    y02, tiny, fired, four, shots, they, maybe = T("In 2002,"), T("a tiny piece"), T("and fired"), T("For four"), T("Twenty-five"), T("And they got"), T("Maybe")
    a(y02 - 4, "whoosh-medium-medium", -4)
    loop(y02, they - 4, "hum", -15, 1.0)
    word(y02 + 2, -2)
    a(T("Russian"), "click-button-firm", -7)
    a(tiny, "pop-small-in", -5)
    a(tiny + 24, "foley-glass-touch", 0, 1.2)
    a(tiny + 27, "mechanical-latch-light", -1)
    a(fired - 14, "riser-1s-strong", -6, 1.2, to=fired + 4)
    a(fired + 2, "mechanical-switch-heavy", 0, 0.9)
    loop(fired + 4, they - 6, "fan", -14, 2.2)                                 # the cannon hums
    for k, f in enumerate(np.arange(fired + 5, four - 2, 3.4)):
        a(f, "zip-out-soft", -11 - (k > 8) * 2, 1.2 + 0.08 * (k % 4), 0.3)
        if k % 2 == 0:
            a(f + 2, "zapp", -22, 1.6, 0.4, dur=0.15)
    for k in range(5):                                                         # the calendar flies
        a(four + 2 + 7 * k, "props-page-turn", -3, 1.0 + 0.06 * k, 0.3 * (-1) ** k)
    a(four + 4, "time-clock-fast", -8, dur=1.3)
    for k, f in enumerate(np.arange(four, shots - 4, 5.0)):
        a(f, "zip-out-soft", -14, 1.3 + 0.06 * (k % 4), 0.3)
    a(shots - 4, "whoosh-slow-hard", -3)
    for k in range(18):                                                        # the zeros fall down in a row
        a(shots + 8 + 3.2 * k, "impact-light-firm", -5, 0.85 + 0.025 * k, -0.6 + 0.07 * k)
        a(shots + 8 + 3.2 * k, "pop-small-in", -8, 0.9 + 0.03 * k, -0.6 + 0.07 * k)
    a(shots + 68, "impact-deep-firm", -3)
    loop(they - 30, they + 4, "drum_roll", -14, 1.0, fi=0.5, fo=0.05)
    a(they - 4, "whoosh-medium-soft", -4)
    a(they + 6, "pop-large-bubble", -1, 1.2)
    a(they + 7, "notification-success-chime", -4)
    a(they + 8, "squeak", -8, 1.5)
    a(maybe, "pop-large-bubble", -2, 1.35, 0.3)
    a(maybe + 4, "squeak", -9, 1.7, 0.3)


@fx("z3")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    g = T("gone.") - 1
    a(4, "squeak", -10, 1.5)
    a(g, "pop-large-out", -1, 1.2)
    a(g + 1, "appear-poof", -1, 1.1)
    a(g + 16, "crickets", -8, 1.0, dur=1.2)
    a(54, "whoosh-medium-medium", -4)
    pr_ = T("This atom lives") + 20
    a(pr_ - 1, "click-button-firm", 0)                                         # the stopwatch
    a(pr_, "pop-small-in", -5, 1.3)
    a(pr_, "time-stopwatch", -4, dur=0.6)
    a(pr_ + 14, "pop-small-out", -3, 1.3)
    a(pr_ + 16, "click-button-firm", 0, 1.1)
    word(T("a thousandth") - 1, -1)
    ia, ad = T("In all of"), T("Add their")
    a(ia - 4, "whoosh-slow-medium", -3)
    loop(ia, ad - 4, "wind", -14, 0.8)
    for i in range(5):                                                         # five little stones
        f = ia + 16 + (ad - 30 - ia - 16) * i / 4
        a(f, "impact-heavy-soft", -2, 1.05 - 0.05 * i, -0.5 + 0.25 * i)
        a(f, "rubble", -15, 1.2, -0.5 + 0.25 * i, dur=0.6)
        a(f + 1, f"tone-step-{5 - i}", -7)
    a(T("five of them."), "crow", -17, 1.0, 0.5)
    a(ad - 4, "whoosh-medium-medium", -4)
    for i in range(5):
        a(ad + 6 + 4 * i, "pop-small-bubble", -4, 1.1 + 0.08 * i, -0.3 + 0.15 * i)
    a(ad + 14, "data-bar-grow", -3, 1.3)
    b0, b1 = T("it's still") - 2, T("a blink.") + 12
    a(b0 + 4, "transform-stretch", -4, 0.9)
    ticks(b0, b1, 14, 0.9, 1.5, -8)
    a(b1, "pop-medium-bubble", -3, 0.8)                                        # the eye shuts and opens
    a(b1 + 8, "swish-soft", -4, 1.2)
    so, num, z0 = T("So right now,"), T("the number"), T("zero.") - 1
    a(so - 4, "whoosh-slow-medium", -3)
    loop(so, 498, "hum", -20, 1.0)
    for k in range(9):                                                         # the counter runs down
        a(num + 6 + 3.2 * k, "data-tick", -4, 1.4 - 0.07 * k)
    a(num + 36, "digital-power-down", -6)
    a(z0 - 6, "faller-1s-strong", -5, 1.4, to=z0)
    a(z0, "impact-deep-hard", 2, 0.95)
    a(z0, "cinematic-slam-big", -4)
    a(z0 + 1, "rubble", -10, 0.9, dur=1.2)


@fx("z4")
def _():
    auto({"land:": None, "dust:": None}, cams=False)
    loop(1, 110, "wind", -17, 0.9)
    walk(4, 30, 10, -8)
    a(T("Right?"), "pop-medium-bubble", -4)
    a(T("Right?") + 2, "swish-soft", -7)
    a(T("Then why"), "notification-alert-soft", -7)
    a(T("one more step?") - 6, "whoosh-slow-hard", -4)
    a(T("one more step?"), "impact-medium-soft", -3, 0.8)
    a(T("cheating."), "notification-failure-deflate", -4)
    only, now, every, br = T("We only"), T("So now,"), T("count everywhere."), T("And let's")
    a(only - 2, "whoosh-slow-hard", 0, 0.8)                                    # the staircase gets smaller and smaller
    a(only, "faller-2s-soft", -6, 0.9)
    a(T("Earth."), "impact-medium-soft", -3)
    a(T("Earth.") + 1, "shimmer-short-soft", -5)
    a(now - 4, "digital-power-up", -5)
    a(now + 4, "riser-2s-strong", -7, to=every + 6)
    a(now + 10, "rocket", -4, 1.0, dur=3.6)
    a(every, "whoosh-slow-hard", -2, 0.9)
    a(every + 2, "shimmer-long-sparkle", -3)
    loop(every + 20, 408, "rocket", -19, 0.8)
    a(br + 8, "whoosh-fast-soft", -4, 1.1, 0.4)
    a(T("diamond.") - 2, "gem", 4, 0.9)
    a(T("diamond."), "shimmer-medium-sparkle", -3)


# ================================================================== into space
@fx("g1")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None, "popout:": None}, cams=False)
    rain, lit, ins = T("raining diamonds."), T("Literally"), T("There are")
    k1, k2, k3, k4, k5 = rain - 14, ins - 4, CUR["cut"][3], CUR["cut"][4], CUR["cut"][5]
    loop(1, k1, "rocket", -16, 0.85)
    a(1, "whoosh-slow-hard", -3, 0.9)
    a(T("Neptune,"), "bass-sub-drop-short", -7)
    a(T("Neptune,") + 2, "shimmer-medium-soft", -7, 0.8)
    a(k1, "whoosh-medium-hard", -2, 0.9)
    loop(k1, k2, "wind", -11, 0.9)
    a(k1 + 2, "rainofgems", 4, 1.0, dur=3.4)
    a(k1 + 30, "jewels", -5, 1.1)
    for k in range(9):                                                         # stones on the umbrella
        a(rain + 4 + 7 * k, "foley-plastic-touch", 0, 0.8 + 0.08 * (k % 3), 0.15 * (-1) ** k)
    a(rain + 8, "thunder", -9, 0.9, dur=2.5)
    a(lit + 4, "move-bounce", -4, 1.2, dur=0.6)
    a(lit + 4, "gem", 4, 0.8)
    met = T("meteorites.")
    loop(k2, k3, "rocket", -20, 0.7)
    a(k2, "whoosh-slow-medium", -3)
    a(met - 24, "fire", -4, 0.9, dur=1.2)
    a(met - 15, "impact-heavy-hard", 0, 0.9)                                   # the meteorite breaks in two
    a(met - 14, "rubble", -3, 1.0, dur=1.4)
    a(met - 10, "jewels", -2, 1.0)
    a(met - 8, "shimmer-medium-sparkle", -3)
    a(k3, "whoosh-slow-hard", -2, 0.85)
    dead, heart = T("a dead star"), T("a heart")
    a(dead, "bass-sub-drop-long", -7, 0.8, dur=3.0)
    op = heart - 12
    a(op, "mechanical-slider-heavy", -1, 0.8)                                  # the shell opens like a shutter
    a(op + 2, "celldoor", -10, 0.8, dur=1.4)
    a(op + 14, "shimmer-long-sparkle", -2, 0.9)
    for k in range(9):
        if op + 27 * k < k4 - 4:
            a(op + 27 * k, "heart", 0, 0.8)
    ten, call, lucy = T("Ten billion"), T("Astronomers"), T("Lucy.")
    a(ten - 4, "riser-1s-soft", -8, to=ten + 24)
    for k in range(22):                                                        # the long row of zeros
        a(ten - 2 + 2.4 * k, "data-tick", -5, 0.9 + 0.035 * k, -0.6 + 0.055 * k)
    a(T("carats.") - 1, "data-number-land", 0)
    a(T("carats."), "impact-deep-firm", -4)
    a(call - 6, "swish-medium", -5)
    a(call + 3, "foley-paper-slide", 2)
    a(call + 5, "pop-medium-in", -5)
    word(lucy - 1, -1)
    a(lucy + 2, "notification-success-chime", -6)
    a(k4, "whoosh-medium-medium", -3)
    loop(k4, k5, "crickets", -16, 1.1)
    for k in range(4):                                                         # beetles play on a stage
        walk(k4 + 4 + k, k5 - 4, 5.5, -17, 1.8 + 0.1 * k, (-0.5 + 0.3 * k, -0.5 + 0.3 * k))
    a(k4 + 10, "celebration-applause-small", -14, 1.5, dur=1.6)
    store = T("store.") if CUR["has"]("store.") else k5 + 4
    a(k5, "whoosh-medium-medium", -3)
    a(k5 + 2, "props-shop-bell", -4)
    for i in range(5):
        f = store - 2 + 7 * i
        if f < CUR["n"]:
            a(f, "impact-light-firm", -2, 0.95 + 0.06 * i, -0.4 + 0.2 * i)
            a(f, "gem", 1, 0.8 + 0.1 * i, -0.4 + 0.2 * i)


@fx("g2")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    C = CUR["cut"]
    moon, mars, six, disc, bec, this = T("Not on the"), T("Not on", k=1), T("six thousand"), T("we've discovered."), T("Because to"), C[4] + 2
    a(1, "swish-medium", -4)
    walk(4, moon - 4, 10, -8, 1.0, (-0.3, 0))
    a(moon - 8, "pop-large-bubble", -5)
    loop(moon - 6, disc, "rocket", -21, 0.7)
    a(moon + 4, "crunch", -5, 0.8)
    a(moon + 13, "stamp", -1, 0.9)
    a(moon + 14, "notification-error-soft", -6)
    a(mars - 2, "whoosh-medium-hard", -3, 1.1)
    a(mars + 2, "wind", -9, 1.2, dur=1.4)
    a(C[2] - 15, "stamp", -1, 0.95)
    a(C[2] - 14, "notification-error-soft", -6, 0.93)
    a(C[2], "whoosh-slow-hard", -2, 0.95)
    f0, f1 = C[2] + 24, disc + 2
    for k in range(26):                                                        # a wave of crosses over all planets
        a(f0 + (f1 - f0) * k / 26, ("pop-small-in", "writing-marker-tick")[k % 2], -6, 0.85 + 0.025 * k, RN.uniform(-.7, .7))
    a(six - 1, "data-number-land", 0)
    a(f1, "notification-failure-thud", -4)
    a(C[3], "swish-medium", -4)
    b = bec - 4
    a(b, "whoosh-medium-medium", -3)
    w0, a0, s0 = T("you need water,") + 8, T("air,") - 1, T("sunlight,") - 1
    a(w0 - 20, "faller-1s-soft", -6, 1.4, to=w0)
    a(w0, "props-splash", 1, 0.9)
    a(w0 + 2, "flood", -8, 1.1, dur=1.6)
    a(a0, "whoosh-slow-soft", -1, 1.1)
    a(a0 + 4, "wind", -7, 1.2, dur=1.2)
    a(s0 + 2, "whoosh-medium-medium", -4)
    a(s0 + 12, "shimmer-medium-bright", -2)
    y0, y1 = T("and a few"), T("of life.") + 2
    ticks(y0, y1, 24, 0.9, 1.8, -6)
    a(y0 - 1, "time-clock-fast", -6, dur=(y1 - y0) / 30)
    for k in range(16):                                                        # plants everywhere
        a(y0 + 8 + (y1 - y0) * 0.95 * k / 16, "pop-small-in", -8, 1.0 + 0.03 * k, RN.uniform(-.5, .5))
    a(y1, "data-number-land", -1)
    wh = T("whole") if CUR["has"]("whole") else C[4]
    a(wh - 4, "whoosh-slow-hard", 0, 0.8)                                      # out of the galaxy, down to the blue dot
    a(wh, "riser-4s-soft" if CUR["n"] - wh > 100 else "riser-2s-soft", -8, to=CUR["n"])
    a(wh + 10, "shimmer-long-soft", -4, 0.9)
    try:
        pin = T("this one.") - 1
    except SystemExit:
        pin = CUR["n"] - 24
    a(pin - 8, "swish-medium", -4)
    a(pin, "impact-medium-firm", 0, 1.0)
    a(pin + 1, "pop-large-in", -2)


# ================================================================== the piece of wood
@fx("h1")
def _():
    auto({"land:": None, "dust:": None}, cams=False, first=False)
    a(1, "shimmer-short-soft", -6)
    r_, e_ = T("The rarest"), T("Earth.")
    off = r_ - 12
    a(off, "mechanical-switch-heavy", 1, 0.8)                                  # lights off
    a(off + 1, "bass-sub-drop-short", -5)
    for k, f in enumerate((r_ - 6, r_ + 2, r_ + 10)):                          # three stage lights
        a(f, "lamp", -1, 0.85 + 0.08 * k, (-0.5, 0.5, 0)[k])
        a(f, "impact-light-hard", -5, 0.7, (-0.5, 0.5, 0)[k])
    loop(off + 6, e_ + 2, "drum_roll", -9, 1.0, fi=0.8, fo=0.05)
    f0, f1 = e_ + 4, e_ + 26
    a(f0 - 1, "cinematic-drum-big", -4)
    a(f0 + 2, "foley-fabric-slide", 4, 0.8)                                    # the cloth is pulled away
    a(f0 + 6, "swipe-slow-firm", -2, 0.9)
    a(f0 + 14, "shimmer-medium-sparkle", -4)
    a(f1 + 14, "mechanical-switch-heavy", -1, 1.1)
    a(f1 + 14, "vscratch", -8)
    a(T("It's a piece"), "woodtock", 0, 1.0)
    a(T("wood."), "woodtock", 2, 0.8)
    a(T("wood.") + 10, "crickets", -7, 1.0, dur=1.6)


@fx("h2")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    C = CUR["cut"]
    wd = T("Wood.")
    for k in range(3):                                                         # he knocks on it
        a(wd - 1 + 6 * k, "woodtock", 1 - k, 1.0 + 0.04 * k)
    a(C[1], "whoosh-slow-hard", -2, 0.95)
    loop(C[1], C[3] - 2, "birds", -9)
    for k in range(18):                                                        # three trillion trees
        a(C[1] + 4 + 2.4 * k, "pop-small-in", -7, 0.8 + 0.035 * k, RN.uniform(-.7, .7))
    a(T("trillion") + 6, "data-number-land", 0)
    a(T("trillion") + 6, "impact-deep-firm", -4)
    so, cares = T("so nobody"), T("cares.")
    walk(so - 2, cares + 1, 9.5, -7, 1.0, (-0.5, 0.1))
    a(so, "keyboard-typing-quick-short", -12, 1.1, -0.2, dur=0.9)
    a(cares + 3, "woodtock", 2, 0.75, 0.1)                                     # walks into the tree
    a(cares + 3, "impact-medium-hard", 0)
    a(cares + 6, "droll", -10, 1.0, dur=1.2)
    for k in range(4):
        a(cares + 10 + 4 * k, "foley-paper-touch", -7, 1.1, RN.uniform(-.3, .3))
    a(C[3], "fire", 1, 0.9, dur=(C[4] - C[3]) / 30)
    a(C[3], "whoosh-fast-medium", -4)
    for k in range(3):
        a(C[3] + 6 + 9 * k, "click-snap-firm", -6, 0.7, 0.2)
    po = T("toothpicks") - 2
    a(C[4], "drill", -12, 0.9, dur=0.9)
    a(po, "appear-poof", 2, 0.9)
    for k in range(16):
        a(po + 2 + 1.4 * k, "woodtock", -9, RN.uniform(1.7, 2.4), RN.uniform(-.5, .5))
    ice, th = C[5] + 4, T("and throw") + 10
    for i in range(4):
        a(ice + 9 + 8 * i, "foley-plastic-touch", 0, 1.1 + 0.05 * i, 0.1)
        a(ice + 10 + 8 * i, "pop-small-bubble", -5, 0.8, 0.1)
    a(th, "swish-medium", -3, 1.1, 0.2)
    a(T("stick.") + 4, "foley-plastic-touch", 2, 0.8, 0.5)
    a(T("stick.") + 5, "metal", -12, 1.5, 0.5, dur=0.4)
    but = T("But as far")
    a(but - 4, "whoosh-slow-hard", -2, 0.85)
    loop(but, CUR["n"], "rocket", -18, 0.7)
    a(but + 4, "bass-sub-drop-long", -7, 0.8, dur=3.0)
    a(T("one single"), "shimmer-medium-sparkle", -3, 0.9)
    a(CUR["n"] - 40, "whoosh-slow-medium", -3, 0.9)


@fx("h3")
def _():
    a(1, "props-page-turn", -5)
    a(4, "writing-marker-draw", -7, 1.0, dur=0.5)
    ch = T("cheese.")
    a(T("rarer?") if CUR["has"]("rarer?") else 30, "notification-failure-deflate", -6)
    a(ch - 8, "swish-medium", -5)
    a(ch - 2, "pop-large-bubble", -2, 0.9)
    a(ch + 2, "celebration-popper", -9, 1.1)
    for k in range(5):                                                         # crossed out on every planet
        a(ch + 14 + 3 * k, "writing-marker-tick", -4, 1.0 + 0.06 * k, -0.4 + 0.2 * k)
    hs = T("house")
    a(hs - 8, "whoosh-fast-medium", -4)
    a(hs - 2, "impact-medium-soft", -1, 1.0)
    a(hs + 2, "pop-large-in", -4)
    n = CUR["n"]
    a(hs + 10, "transform-deflate", -2, 0.8)                                   # it melts
    a(hs + 14, "bubbles_", -11, 0.8, dur=1.3)
    a(n - 30, "foley-fabric-touch", 2, 0.7)                                    # the roof is a hat now
    a(n - 30, "impact-light-firm", -3, 0.8)
    a(n - 16, "squeak", -4, 1.3, 0.5)
    a(n - 12, "knife", -10, 1.3, 0.5)


@fx("h4")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    C = CUR["cut"]
    tb = T("Your table.")
    a(tb, "woodtock", 2, 0.75)
    for i in range(4):
        a(tb + 2 + 5 * i, "gem", -2, 1.0 + 0.1 * i, (-.5, .5, .1, -.1)[i])
    a(C[1], "swish-medium", -4)
    a(C[1] + 4, "writing-pencil-write", 0, 1.0)
    a(C[2], "swish-medium", -4)
    a(T("squeaky"), "doorcreak", 2, 1.2)
    a(T("squeaky") + 14, "doorcreak", -3, 1.4)
    al, rg, gr = T("To an alien,"), T("ring"), T("gravel.")
    a(C[3], "whoosh-medium-hard", -2, 0.95)
    a(C[3], "ufo", -3, 1.0, 0.4)
    a(al + 4, "alien", -4, 1.0, 0.2)
    a(rg - 10, "swipe-fast-firm", -3)
    a(rg - 6, "gem", 3, 1.0)
    a(rg + 2, "alien", -4, 0.9, 0.2, dur=0.5)
    a(gr - 8, "swish-hard", -3, 1.0, 0.3)                                      # away with it
    a(gr + 2, "crunch", 2, 1.0, 0.4)
    a(gr + 3, "rubble", -6, 1.4, 0.4, dur=0.9)
    p2 = T("pencil?")
    a(C[4], "swish-medium", -4)
    a(p2 - 2, "alien", -1, 1.25, 0.1, dur=1.1)
    a(p2, "shimmer-long-sparkle", -2)
    for k in range(3):
        a(p2 + 2 + 5 * k, "alien", -8, 1.3 + 0.1 * k, (-0.5, 0.5, 0.2)[k], dur=0.5)
    c5 = C[5]
    a(c5, "whoosh-slow-hard", -2, 0.95)
    for i in range(4):
        a(c5 + 12 + 7 * i, "lamp", -5, 0.9 + 0.05 * i, -0.4 + 0.25 * i)
    loop(c5 + 4, CUR["n"], "murmur", -22, 1.5)
    bm = T("bodyguards.") - 2
    for f in (bm, bm + 5):                                                     # two guards drop in
        a(f, "stomp", 1, 1.0, -0.4 if f == bm else 0.4)
        a(f, "impact-medium-firm", -2, 0.9, -0.4 if f == bm else 0.4)
    for k in range(5):
        if bm + 12 + 5 * k < CUR["n"]:
            a(bm + 12 + 5 * k, "mechanical-shutter-heavy", -4, 1.1 + 0.05 * k, RN.uniform(-.6, .6))


@fx("h5")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    d, g, o_, c = T("don't offer"), T("gold."), T("Offer him", k=1), T("chair.")
    a(1, "ufo", -9, 1.1)
    a(d - 10, "pop-medium-in", -5)
    a(g - 4, "metal", -6, 1.0, dur=0.6)
    a(g + 2, "notification-error-clear", -6)
    a(g + 4, "alien", -5, 0.8, 0.3, dur=0.5)
    a(g + 9, "swish-medium", -6)
    a(g + 15, "impact-heavy-firm", -2, 1.05)
    a(o_, "swish-medium", -4)
    a(c - 8, "swish-hard", -5, 1.1)
    a(c, "woodtock", 2, 0.85)
    a(c, "impact-medium-firm", -1)
    a(c + 1, "groan", -13, 1.8, dur=0.6)
    a(c + 2, "shimmer-medium-sparkle", -3)
    a(c + 3, "alien", -1, 1.35, 0.3, dur=1.0)
    for k in range(3):
        if c + 12 + 9 * k < CUR["n"]:
            a(c + 12 + 9 * k, "move-bounce", -6, 1.2 + 0.1 * k, dur=0.4)


@fx("h6")
def _():
    auto({"land:": None, "dust:": None, "popin:": None, "popin:Num": None}, cams=False)
    C = CUR["cut"]
    oh, even, last, sub_, come, be, sb = T("Oh,"), T("even rarer."), T("last"), T("and then"), T("Come on."), T("Be wood."), T("subscribes.")
    a(oh, "pop-medium-bubble", -5)
    rise = even - 20
    a(rise, "rubble", -4, 0.8, dur=1.4)  # one more step rises
    a(rise + 2, "riser-1s-strong", -6, to=rise + 26)
    a(rise + 22, "impact-deep-hard", 0)
    a(rise + 23, "shimmer-short-bright", -4)
    a(C[1], "swish-medium", -4)
    for k in range(5):                                                         # somebody eats popcorn in front of the television
        a(C[1] + 8 + 11 * k, "crunch", -10, 1.5 + 0.1 * (k % 2), -0.1)
    loop(C[1], C[2], "murmur", -26, 1.2)
    a(last + 12, "digital-power-down", -4)
    a(last + 12, "click-toggle-off-firm", -3)
    a(C[2], "whoosh-fast-medium", -3)
    pr_ = sb + 5
    a(pr_ - 8, "swish-soft", -5)
    a(pr_, "click-button-firm", 3)                                             # the button
    a(pr_ + 1, "pop-large-in", -2)
    a(pr_ + 3, "props-doorbell", -5, 1.2)
    a(pr_ + 3, "celebration-confetti", -3)
    a(C[3], "whoosh-medium-medium", -3)
    a(come + 4, "squeak", -9, 1.2)
    b1 = be - 1
    for k in range(6):                                                         # BE WOOD falls down in wooden letters
        a(b1 + 3 * k, "woodtock", 1, 0.8 + 0.05 * k, -0.4 + 0.16 * k)
        a(b1 + 3 * k, "impact-light-firm", -3, 0.9, -0.4 + 0.16 * k)
    a(b1 + 24, "pop-small-bubble", -3, 1.3)                                    # and it winks
    a(b1 + 25, "tone-ding-high", -5, 1.3)


if __name__ == "__main__":
    only = sys.argv[1:]
    for sid, s in TL.items():
        if sid in ("s1", "s2", "s3") or sid.startswith("hook") or (only and sid not in only):
            continue
        if sid not in SC:
            print("no sounds for", sid)
            continue
        W = s["words"]                                                         # (word, first frame, last frame)
        CUR.clear()
        p = f"{R}/renders6/ev/{sid}.json"
        cuts = [e["f"] for e in json.load(open(p))["e"] if e["kind"] == "cut"] if os.path.exists(p) else []
        CUR.update(id=sid, f0=s["f0"], n=s["f1"] - s["f0"], words=W, cut=cuts, has=lambda t, W=W: any(norm(w[0]) == norm(t) for w in W))
        try:
            SC[sid]()
        except IndexError:
            if os.path.exists(p):
                raise
            print(f"{sid}: its events are not written yet (v6/ev7.py), only a part of its sounds is in")
        i, j = int(s["f0"] / 30 * SR), int(s["f1"] / 30 * SR)
        q = BUF[:, i:j]
        print(f"{sid}: peak {np.abs(q).max():.2f}  rms {20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9):.1f} dB", flush=True)
    os.makedirs(f"{R}/renders6/audio/full", exist_ok=True)
    out = f"{R}/renders6/audio/full/sfx{'_' + '_'.join(only) if only else ''}.wav"
    sf.write(out, BUF.T, SR, "FLOAT")
    print(out)
