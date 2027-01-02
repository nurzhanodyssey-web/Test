"""The whole sound of video 6: Mark's voice + effects (hook: sound6, the rest: fx6) + score that steps back for the voice
  python3 v6/mix7.py      -> renders6/audio/full/mix.wav and the stems voice / sfx_d / music_d"""
import os
import sys

import numpy as np
import soundfile as sf
from scipy import ndimage, signal

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v4", f"{R}/v3"]
import sound6 as s6  # noqa: E402
from sfx3 import SR, hp, momentary_max, ns, room, st  # noqa: E402
from sound6 import compress, db, envelope, level, limiter, shelf  # noqa: E402

A = f"{R}/renders6/audio"
HOOK, BLACK = 595, 571
TOTAL = 14822
N = int(TOTAL / 30 * SR)


def fit(x):
    x = np.asarray(x, np.float64)
    return np.pad(x, ((0, 0), (0, max(0, N - x.shape[1]))))[:, :N]


def short(x, win=3.0, hop=0.25):
    """loudness along the time (K-weighting: a rough one), dB"""
    y = shelf(hp(x, 60, 1), 1800, 3.5)
    p = (y ** 2).sum(0)
    h = ns(hop)
    q = np.add.reduceat(p, np.arange(0, len(p), h)) / h
    q = ndimage.uniform_filter1d(q, max(1, int(win / hop)))
    return -0.69 + 10 * np.log10(q + 1e-9), h


def ride(x, target, amount=0.7, lo=-8, hi=8, win=9.0):
    """evens out the sections of the score, slowly"""
    l, h = short(x, win)  # noqa: E741
    g = np.where(l > -45, np.clip((target - l) * amount, lo, hi), 0)
    g = ndimage.gaussian_filter1d(g, 10)
    return x * db(np.interp(np.arange(x.shape[1]), np.arange(len(g)) * h, g))


def voice():
    x = sf.read(f"{A}/vo.wav", always_2d=True)[0].T[0]
    x = hp(x, 75, 2)
    x = shelf(x, 2600, 2.5)
    x = shelf(x, 160, 1.0, False)
    x = compress(x)
    y = room(st(x), 0.05, 0.45)
    return level(fit(y), -14.5)


def main():
    v = voice()
    s6.effects()
    fx = fit(sf.read(f"{A}/full/sfx.wav")[0].T)
    hk = s6.SFX.copy()
    fx[:, : hk.shape[1]] += hk
    m = fit(sf.read(f"{A}/full/music.wav")[0].T)
    h = int(HOOK / 30 * SR)
    rest = ride(m[:, h:], -21.5)
    m = np.concatenate([level(m[:, :h], -17.5), rest], 1)
    d = envelope(v)
    dm = ndimage.minimum_filter1d(ndimage.maximum_filter1d(d, ns(0.5)), ns(0.5))  # no pumping between the words
    m = m * db(-6.0 * dm)
    fx[:, h:] *= db(3.5)                                                       # as present as in the hook
    s = compress(fx * db(-4.5 * d), -14, 2.5)
    i = int((BLACK - 1) / 30 * SR)
    for b in (m, s):
        k = ns(0.01)
        b[:, i - k:i] *= np.linspace(1, 0, k)
        b[:, i:i + ns(0.033)] = 0
    x = limiter((v + m + s) * 1.06)
    fd = ns(0.8)
    for b in (x, v, m, s):
        b[:, -fd:] *= np.linspace(1, 0, fd) ** 1.5
    for n, b in (("mix", x), ("voice", v), ("sfx_d", s), ("music_d", m)):
        sf.write(f"{A}/full/{n}.wav", b.T.astype(np.float32), SR, subtype="PCM_24")
        print(f"{n:8s} loudest {momentary_max(b):6.1f} LUFS  peak {np.abs(b).max():.2f}", flush=True)
    import json
    lv, hh = short(v)
    lm, _ = short(m)
    ls, _ = short(s)
    T = [("hook", 0, HOOK)] + [(q["id"], q["f0"], q["f1"]) for q in json.load(open(f"{R}/project6/timeline.json")) if q["id"] not in ("s1", "s2", "s3")]
    print("scene   voice  music  effects (mean of the 3 s loudness)")
    for n, a, b in T:
        i, j = int(a / 30 * SR / hh), max(1, int(b / 30 * SR / hh))
        print(f"{n:5s} {lv[i:j].mean():6.1f} {lm[i:j].mean():6.1f} {ls[i:j].mean():6.1f}   loudest effect {ls[i:j].max():6.1f}")


if __name__ == "__main__":
    main()
