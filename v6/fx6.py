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


@made("rainofgems", 3.0, -24)
def _(r, d):
    y = np.zeros((2, ns(d)))
    for _i in range(int(70 * d)):
        k = r.uniform(0, d - 0.1)
        q, _s = lib("gem" if r.random() < .6 else "clink", None, int(r.integers(1, 9)))
        q = pan(q.mean(0), r.uniform(-.9, .9)) * r.uniform(.15, 1) ** 2
        i = ns(k)
        m = min(q.shape[1], y.shape[1] - i)
        y[:, i:i + m] += q[:, :m]
    e = np.interp(np.linspace(0, 1, ns(d)), [0, .08, .85, 1], [0, 1, .9, 0])
    return y * e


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
    x, sync = lib(snd, dur, seed) if isinstance(snd, str) else (snd, 0.0)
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
    a(3, "shimmer-long-bright", -2)
    a(T("isn't"), "notification-failure-pluck", -7)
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
    a(T("restaurant.") + 3, "gulp" if "gulp" in sfx3.MADE else "pop-medium-bubble", -4, 0.8, -0.4)


@fx("b4")
def _():
    auto({"Pin": None, "Tick": ("writing-marker-tick", -3), "Cross6": None, "Bag": None, "popin:Num.002": None}, cams=False)
    for k in range(4):                                                         # his bags fly to the others
        a(60 + 9 * k, "whoosh-fast-soft", -5, 1.0 + 0.06 * k, (-0.5, -0.2, 0.3, 0.6)[k])
        a(72 + 9 * k, "pop-medium-bubble", -5, 1 + 0.05 * k, (-0.5, -0.2, 0.3, 0.6)[k])
    for k in range(4):                                                         # theirs bounce off
        x = (-0.3, -0.2, 0.15, 0.3)[k]
        a(132 + 9 * k, "whoosh-fast-soft", -6, 1.1, x)
        a(141 + 9 * k, "move-bounce", -5, 1.05, x, to=141 + 9 * k + 14)
        a(142 + 9 * k, "notification-error-soft", -7, 1.0 - 0.05 * k, x)
        a(150 + 9 * k, "foley-plastic-touch", -2, 0.8, x)
    a(T("only golden"), "shimmer-short-bright", -5)
    a(193, "whoosh-slow-hard", -2, 0.9)
    loop(194, 396, "wind", -18, 0.7)
    word(T("eight billion") - 3, 1, 0, True, 0.9)
    a(242, "pop-large-out", -4)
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
    a(706, "groan", -13, 1.2, dur=0.9)
    a(T("ever sold.") - 2, "impact-medium-firm", -3)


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
    a(T("cigar."), "lips" if "lips" in sfx3.MADE else "foley-paper-touch", -2)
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
