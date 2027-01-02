"""Sound of the hook: draft voice at the planned times + an effect on every movement + music that steps back for the voice
  python3 v6/sound6.py            -> renders6/audio/mix.wav (and stems voice / sfx / music)
Times are frames of the whole hook (30 fps, first frame = 1)."""
import json
import os
import sys

import numpy as np
import soundfile as sf
from scipy import signal

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v4", f"{R}/v3"]
import sfx3  # noqa: E402
import sfx4  # noqa: E402,F401
from sfx3 import G, SR, bp, fades, hp, lib, lp, momentary_max, ns, pan, phase, rng, room, smooth_noise, st, tt  # noqa: E402

A = f"{R}/renders6/audio"
END = 595                                                                      # black after the cut, the last sound dies away
NS = int(END / 30 * SR)
VO = os.environ.get("VO", "am_michael+am_fenrir")
LINES = [(0.15, 0), (1.62, 1), (4.05, 2), (6.70, 3), (7.72, 4), (10.40, 5), (11.85, 6), (13.60, 7), (15.45, 8)]
SFX = np.zeros((2, NS), np.float64)


def at(f):
    return (f - 1) / 30


def db(x):
    return 10 ** (x / 20)


def add(f, snd, g=0.0, p=1.0, pn=0.0, dur=None, seed=1, cut=None, buf=None, to=None, fo=None):
    """put a sound so that its hit lies on frame f; g dB, p pitch, pn pan, cut low-pass in Hz, to = frame where it must be over"""
    if isinstance(snd, str):
        x, sync = lib(snd, dur, seed)
    else:
        x, sync = snd, 0.0
    x = np.asarray(x, np.float64)
    if p != 1.0:
        x = signal.resample_poly(x, 200, int(round(200 * p)), axis=1)
        sync /= p
    if cut:
        x = lp(x, cut, 2)
    if pn:
        x = x * np.array([[min(1, 1 - pn)], [min(1, 1 + pn)]])
    i = int((at(f) - sync) * SR)
    if i < 0:
        x, i = x[:, -i:], 0
    if to:
        n = int(at(to) * SR) - i
        x = x[:, :n]
        k = min(x.shape[1], ns(fo or 0.02))
        x = x.copy()
        x[:, -k:] *= np.linspace(1, 0, k)
    B = SFX if buf is None else buf
    n = min(x.shape[1], B.shape[1] - i)
    if n > 0:
        B[:, i:i + n] += x[:, :n] * db(g)


def level(x, lufs):
    return x * db(lufs - momentary_max(x))


# ------------------------------------------------------------------ sounds made here
def crowd(d=3.0):
    """a square full of people"""
    r = rng(5)
    y = np.zeros((2, ns(d)))
    for k in range(26):
        y += pan(G.babble(d, r, r.uniform(90, 230), r.uniform(.9, 1.2)), r.uniform(-1, 1)) * r.uniform(.3, 1)
    y = bp(y, 220, 3200, 1)
    return level(room(y, 1.2, 1.6)[:, : ns(d)], -25)


def snort(d=0.75, seed=2):
    """a rhino blows air through its nose"""
    r = rng(seed)
    t = tt(d)
    e = np.interp(t, [0, .03, .16, .24, .30, .42, d], [0, 1, .5, .05, .75, .25, 0])
    n = r.normal(0, 1, ns(d))
    f = 62 + 10 * smooth_noise(ns(d), r, 9)
    flap = 0.55 + 0.45 * np.sign(np.sin(phase(f)))
    y = bp(n * flap, 90, 900, 1) + 0.5 * bp(n, 500, 2600, 1)
    y = y + 0.8 * lp(np.tanh(2 * np.sin(phase(f))), 260, 2) * 0.5
    return level(room(st(y * e), 0.2, 0.7), -23)


def atom(d=3.0):
    """hum that climbs and shakes harder and harder"""
    t = tt(d)
    u = t / d
    f = 49 * 2 ** (1.0 * u ** 2.2)
    sh = 7 + 15 * u ** 2
    am = 0.72 + 0.28 * np.sin(phase(sh))
    y = sum(a * np.sin(phase(f * k) + k) for k, a in ((1, 1), (2, .6), (3, .35), (5, .18), (7.02, .10), (9.97, .07)))
    y = np.tanh(1.6 * y * am) * np.interp(u, [0, .06, .7, 1], [0, .6, .8, 1.25])
    L = y + 0.1 * np.sin(phase(f * 8.02))
    Rr = y + 0.1 * np.sin(phase(f * 7.98))
    return level(np.stack([L, Rr]), -23)


def electrons(d=3.0):
    """something very fast flies around your head: left, right, left"""
    r = rng(9)
    y = np.zeros((2, ns(d)))
    t = tt(d)
    u = t / d
    for k in range(5):
        w = r.uniform(1.3, 2.1) * (1 + 1.2 * u ** 2)
        ph = phase(w) + k * 1.3
        near = (0.5 + 0.5 * np.cos(ph)) ** 5
        c = bp(r.normal(0, 1, ns(d)), 700 + 500 * k, 1500 + 900 * k, 2)
        s = np.sin(phase((880 + 210 * k) * (1 + 0.16 * np.sin(ph)))) * 0.12
        p = np.sin(ph) * 0.9
        q = (c * 0.8 + s) * near
        y += np.stack([q * np.sqrt((1 - p) / 2), q * np.sqrt((1 + p) / 2)])
    return level(room(y * np.interp(u, [0, .05, 1], [0, .7, 1.2]), 0.35, 1.0)[:, : ns(d)], -27)


def flyers():
    """thousands of people shoot up: a cloud of little pops and swishes that runs outwards"""
    r = np.random.default_rng(4)
    for k in range(70):
        u = (k + r.uniform(0, 1)) / 70
        f = 51 + 29 * u ** 0.85
        nm = ("pop-small-out", "pop-small-in", "pop-medium-out", "pop-small-bubble")[r.integers(4)]
        add(f, nm, -7 - 8 * u + r.uniform(-3, 2), r.uniform(0.75, 1.7), r.uniform(-.9, .9))
    for k in range(12):
        f = 52 + 28 * (k / 12) ** 0.85
        add(f, ("swish-soft", "whoosh-fast-soft", "swish-medium")[k % 3], -6 - 5 * k / 12, r.uniform(1.0, 1.5), r.uniform(-.8, .8))


# ------------------------------------------------------------------ the list
def effects():
    # 1. everyone on Earth
    add(1, crowd(2.2), 3.0, to=56, fo=0.45)
    add(20, "whoosh-slow-hard", -1)
    add(3, "reverse-whoosh-short-soft", -4)
    add(36, "boom-hit-medium", -5)
    add(40, "wind", 2, dur=1.6, to=62)
    add(44, "riser-1s-soft", -2, to=51)
    # the wave
    add(50, "impact-deep-hard", 1)
    add(50, "bass-sub-drop-medium", -2, to=90, fo=0.3)
    add(53, "whoosh-fast-hard", 0)
    flyers()
    for i, f in enumerate(range(54, 84, 2)):
        add(f, "data-tick", -1 + 3 * i / 15, 1.9 - 1.0 * i / 15, 0.15 * (-1) ** i)
    add(74, "whoosh-medium-hard", 1)                                           # the camera dives down to the man
    add(84, "data-number-land", 0)
    add(84, "impact-medium-firm", -2, 0.9)
    add(85, "shimmer-short-sparkle", -1)
    # the body turns to glass
    add(86, "digital-scan-clear", -5, 1.1)
    add(88, "shimmer-medium-soft", -4, to=124, fo=0.3)
    for k in range(3):
        add(84 + 20 * k + 1, "heart", 2.0 - 1.5 * (k == 2), 1.12)
    # they fly away, the camera turns
    add(122, "whoosh-medium-hard", 1, 0.95)
    for k, f in enumerate((118, 121, 123, 125, 127, 128)):
        add(f, "swish-medium", -6, 1.0 + 0.09 * k, (-0.7, 0.6, -0.3, 0.8, 0.2, -0.5)[k])
    # two rhinos
    add(132, "faller-1s-soft", -2, 1.5, -0.2, to=134)
    add(133, "impact-heavy-hard", 3, 0.9, -0.25)
    add(133, "cinematic-drum-massive", 0)
    add(134, "rubble", -7, 1.2, dur=0.9)
    add(141, "whoosh-fast-medium", -4, 1.0, 0.4)
    add(142, "impact-heavy-hard", 1, 1.05, 0.35)
    add(142, "bass-rumble-short", -3)
    add(143, "rubble", -9, 1.35, 0.3, dur=0.8)
    add(160, snort(0.75, 2), 0, 1.0, -0.35)
    add(184, snort(0.6, 7), -3, 1.18, 0.4)
    # the crystal
    add(199, "move-zoom-in", 0)
    add(203, "pop-medium-in", -1, 1.2)
    add(204, "shimmer-medium-sparkle", 1)
    add(205, "tone-ding-high", -5)
    add(228, "whoosh-medium-soft", -3, 1.0, 0.1)                               # the 2 flies off
    add(233, "impact-light-hard", 1, 1.1)
    add(233, "pop-large-in", -1)
    add(236, "shimmer-short-bright", -6, 1.2)
    add(262, "shimmer-short-soft", -5, 1.3, -0.4)
    add(298, "riser-1s-strong", -1, to=302)
    add(299, "whoosh-slow-hard", 0, 1.1)
    # the atom
    add(301, "boom-drop-medium", 0)
    add(301, "reverse-whoosh-short-strong", -6)
    add(312, "whoosh-slow-medium", 0, 0.85)
    add(301, atom(3.02), 0.5)
    add(301, electrons(3.02), 1.0)
    add(390, "riser-1s-strong", -1, to=392)
    add(391, "impact-deep-hard", 2)
    add(391, "explode", -1, to=409, fo=0.2)
    add(407, "reverse-whoosh-medium-strong", 1, to=408)
    # zero
    add(408, "bass-sub-drop-long", 2, to=452, fo=0.4)
    add(408, "data-number-land", -2, 0.8)
    add(409, "shimmer-long-soft", -6, to=450, fo=0.5)
    add(444, "whoosh-slow-hard", 1, 0.95)
    add(450, "reverse-whoosh-medium-soft", -2, to=452)
    # the way up
    add(451, "impact-deep-firm", 0)
    add(456, "whoosh-medium-medium", -3)
    for k, f in enumerate((459, 473, 486, 500)):
        add(f, f"tone-step-{k + 1}", -1)
        add(f, "thunk", -5, 1.0 + 0.08 * k)
        add(f + 3, "whoosh-fast-soft", -3, 0.9 + 0.1 * k, (-0.4, 0.4)[k % 2])
    add(517, "whoosh-medium-medium", -1, 0.9)
    add(518, "boom-hit-strong", -2)
    # the cloth
    for k in range(3):
        add(527 + 15 * k, "heart", 1.0 + k, 1.0)
    add(570, "riser-2s-strong", 1, to=571)
    add(556, "foley-fabric-slide", 6, 0.9)
    add(558, "swipe-slow-firm", 0, 0.85)
    add(566, "shimmer-medium-bright", -2, to=571)
    add(572, "cinematic-slam-massive", -1)
    add(572, "bass-sub-drop-short", -4)


# ------------------------------------------------------------------ voice, music, mix
def shelf(x, f, g, hi=True):
    """simple first-order shelf"""
    w = hp(x, f, 1) if hi else lp(x, f, 1)
    return x + (db(g) - 1) * w


def compress(x, thr=-20, ratio=3.0, att=0.004, rel=0.09):
    e = np.abs(x).max(0) if x.ndim == 2 else np.abs(x)
    k = max(1, int(0.001 * SR))
    e = np.maximum.reduceat(e, np.arange(0, len(e), k))
    a, b = np.exp(-0.001 / att), np.exp(-0.001 / rel)
    y, v = np.empty_like(e), 0.0
    for i, q in enumerate(e):
        v = a * v + (1 - a) * q if q > v else b * v + (1 - b) * q
        y[i] = v
    l = 20 * np.log10(y + 1e-9)  # noqa: E741
    g = np.where(l > thr, (thr - l) * (1 - 1 / ratio), 0.0)
    g = np.interp(np.arange(x.shape[-1]), np.arange(len(g)) * k, g)
    return x * db(g)


def voice():
    x, sr = sf.read(f"{A}/vo_{VO}.wav")
    L = json.load(open(f"{A}/vo_{VO}.json"))
    out = np.zeros(NS)
    for t, i in LINES:
        q = L[i]
        a, b = max(0, int((q["t0"] - 0.03) * sr)), min(len(x), int((q["t1"] + 0.09) * sr))
        y = x[a:b].copy()
        k = int(0.012 * sr)
        y[:k] *= np.linspace(0, 1, k)
        y[-3 * k:] *= np.linspace(1, 0, 3 * k)
        y = signal.resample_poly(y, SR, sr)
        j = int((t - 0.03) * SR)
        out[j:j + len(y)] += y[: NS - j]
        print(f"{t:5.2f}-{t + q['t1'] - q['t0']:5.2f} {q['text']}")
    out = hp(out, 75, 2)
    out = shelf(out, 2600, 3.5)
    out = shelf(out, 160, 1.5, False)
    out = compress(out)
    y = st(out)
    y = room(y, 0.05, 0.45)[:, :NS]
    return level(y, -14.5)


def envelope(x, att=0.05, rel=0.35):
    e = np.sqrt(signal.fftconvolve((x ** 2).mean(0), np.ones(ns(0.03)) / ns(0.03), "same").clip(0))
    on = (e > e.max() * 0.05).astype(float)
    k = ns(0.01)
    q, v = on[::k], 0.0
    y = np.empty_like(q)
    for i, a in enumerate(q):
        v += (a - v) * (1 - np.exp(-0.01 / (att if a > v else rel)))
        y[i] = v
    return np.interp(np.arange(len(on)), np.arange(len(q)) * k, y)


def limiter(x, top=0.89):
    k = ns(0.003)
    pk = np.abs(x).max(0)
    g = np.minimum(1, top / np.maximum(1e-9, np.lib.stride_tricks.sliding_window_view(np.pad(pk, k), 2 * k + 1).max(1)))
    w = np.hanning(2 * k + 1)
    return x * signal.fftconvolve(np.pad(g, k, "edge"), w / w.sum(), "valid")


def main():
    effects()
    v = voice()
    m = sf.read(f"{A}/music.wav")[0].T
    m = np.pad(m, ((0, 0), (0, max(0, NS - m.shape[1]))))[:, :NS]
    m = level(m, -19.5)
    d = envelope(v)
    m = m * db(-6.0 * d)
    s = SFX * db(-3.0 * d)
    s = compress(s, -14, 2.5)
    black = int(at(571) * SR)                                                  # one empty moment right before the last hit
    for b in (m, s):
        k = ns(0.01)
        b[:, black - k:black] *= np.linspace(1, 0, k)
        b[:, black:black + ns(0.033)] = 0
    x = v + m + s
    x = limiter(x * 1.06)
    fd = ns(0.5)
    x[:, -fd:] *= np.linspace(1, 0, fd) ** 1.5
    for n, b in (("mix", x), ("voice", v), ("sfx", s), ("music_d", m)):
        sf.write(f"{A}/{n}.wav", b.T.astype(np.float32), SR, subtype="PCM_24")
        print(f"{n:8s} loudest {momentary_max(b):6.1f} LUFS  peak {np.abs(b).max():.2f}")


if __name__ == "__main__":
    main()
