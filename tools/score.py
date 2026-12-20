"""Original background score + sound effects for the whole video, mixed under the voiceover.

  python3 tools/score.py            # -> renders/audio/{music,sfx,vo,mix}.wav
  python3 tools/score.py final      # also -> renders/final.mp4 (all clips + mix, -14 LUFS)

Everything is synthesized here (numpy/scipy), using the small DSP/instrument kit that ships
with the cartoon-3d-short skill. Each story gets its own key, tempo and energy; story changes
get a whoosh + low hit, money reveals a soft bell, disasters a boom. Music ducks under speech.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, f"{R}/.claude/skills/cartoon-3d-short/templates/audio")
sys.path.insert(0, f"{R}/tools")
from dsp import SR, ns, rng, lp, hp, fades, dbg, make_ir, convolve_st, integrated, read_wav, write_wav, pan  # noqa: E402
import instruments as I  # noqa: E402
import sfx_gen as G  # noqa: E402
import edit  # noqa: E402

FPS = edit.FPS
TL = edit.TL
OUT = f"{R}/renders/audio"


def t_start(n):
    """where shot n starts in the finished video (frame-exact, same rounding as edit.frames)"""
    return round(TL[n]["t0"] * FPS) / FPS


TOTAL = (round((TL[167]["t0"] + TL[167]["dur"]) * FPS)) / FPS

# (first shot, name, root midi, minor?, bpm, energy 0..1)
SECTIONS = [
    (1, "hook", 57, True, 96, 0.60),
    (10, "mizuho", 50, True, 100, 0.70),
    (22, "knight", 52, True, 112, 0.85),
    (35, "netflix", 55, False, 96, 0.50),
    (47, "mars", 53, True, 88, 0.55),
    (58, "ratner", 58, False, 100, 0.50),
    (72, "picasso", 55, False, 92, 0.45),
    (85, "vasa", 50, True, 84, 0.60),
    (100, "maginot", 48, True, 90, 0.60),
    (114, "deepwater", 52, True, 100, 0.75),
    (127, "crisis", 57, True, 104, 0.70),
    (141, "chernobyl", 51, True, 72, 0.50),
    (153, "finale", 53, True, 80, 0.45),
]
# chord roots (semitones from key root) and quality, one chord per bar
PROG_MIN = [(0, "m"), (8, "M"), (3, "M"), (10, "M")]
PROG_MAJ = [(0, "M"), (7, "M"), (9, "m"), (5, "M")]


def triad(root, q):
    return [root, root + (3 if q == "m" else 4), root + 7]


# ------------------------------------------------------------------ cheap instruments (fast for 10 minutes)
_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def saw_pad(midis, dur, vel=0.3, seed=0):
    r = rng(seed)
    n = ns(dur + 1.2)
    t = np.arange(n) / SR
    out = np.zeros((2, n))
    for m in midis:
        f = I.m2f(m)
        for dc, p in [(-8, -0.7), (0, 0), (8, 0.7)]:
            ph = 2 * np.pi * f * 2 ** (dc / 1200) * t + r.uniform(0, 6.28)
            y = 2 * ((ph / (2 * np.pi)) % 1.0) - 1
            out += pan(y, p)
    out = np.stack([lp(out[0], 1100, 2), lp(out[1], 1100, 2)])
    env = np.minimum(1, t / 0.5) * np.clip((dur + 1.2 - t) / 1.2, 0, 1)
    return out * env * vel / (3 * len(midis))


def kick(vel=0.8):
    t = np.arange(ns(0.35)) / SR
    f = 45 + 75 * np.exp(-t / 0.04)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16)
    return fades(y * vel, 0.0005, 0.03)


def hat(vel=0.3, seed=1):
    r = rng(seed)
    t = np.arange(ns(0.08)) / SR
    return fades(hp(r.standard_normal(len(t)), 7000, 2) * np.exp(-t / 0.025) * vel, 0.0005, 0.01)


def sub(m, dur, vel=0.5):
    t = np.arange(ns(dur)) / SR
    f = I.m2f(m)
    y = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return fades(y * np.exp(-t / (dur * 0.7)) * vel, 0.004, 0.08)


# ------------------------------------------------------------------ music
def music():
    buf = np.zeros((2, ns(TOTAL + 4)))
    bounds = [t_start(s[0]) for s in SECTIONS] + [TOTAL]
    for i, (first, name, key, minor, bpm, energy) in enumerate(SECTIONS):
        beat = 60.0 / bpm
        bar = 4 * beat
        t0, t1 = bounds[i], bounds[i + 1]
        # stop a little before the next story so the whoosh/hit lands in a gap (not after the last section)
        stop = t1 - (0.55 if i < len(SECTIONS) - 1 else 0.0)
        prog = PROG_MIN if minor else PROG_MAJ
        nbars = int(np.ceil((stop - t0) / bar))
        for b in range(nbars):
            tb = t0 + b * bar
            if tb >= stop:
                break
            # energy shape: the finale swells in the middle and settles at the end
            e = energy
            if name == "finale":
                u = (tb - t0) / (t1 - t0)
                e = 0.4 + 0.35 * np.sin(np.pi * min(1, u * 1.3))
            root, q = prog[b % 4]
            ch = [key + x for x in triad(root, q)]
            bar_len = min(bar, stop - tb)
            buf_add(buf, cached(("pad", tuple(ch), round(bar_len, 2)), lambda: saw_pad(ch, bar_len, 0.55)), tb)
            if e >= 0.45:
                for k in (0, 2):
                    if tb + k * beat < stop:
                        buf_add(buf, cached(("sub", key + root - 12, round(beat * 1.8, 2)),
                                            lambda: sub(key + root - 12 if key + root - 12 > 33 else key + root, beat * 1.8, 0.5)),
                                tb + k * beat)
            if e >= 0.5:
                pat = [0, 7, 12, 7 + 12 * 0, 12 + (3 if q == "m" else 4), 12, 7, 12]
                for k, iv in enumerate(pat):
                    tk = tb + k * beat / 2
                    if tk >= stop:
                        break
                    m = key + root + iv + 12
                    y = cached(("pl", m), lambda: I.pluck(I.m2f(m), 0.5, rng(m), dur=0.7, bright=0.45))
                    buf_add(buf, pan(y, 0.35 * np.sin(k)) * (0.9 if k % 2 == 0 else 0.6) * 0.5, tk)
            if e >= 0.6:
                for k in (0, 2):
                    if tb + k * beat < stop:
                        buf_add(buf, cached("kick", kick) * 0.55, tb + k * beat)
            if e >= 0.7:
                for k in range(8):
                    tk = tb + k * beat / 2
                    if tk < stop and k % 2 == 1:
                        buf_add(buf, pan(cached("hat", hat), 0.3) * 0.5, tk)
            if e >= 0.8:
                for k in (1, 3):
                    if tb + k * beat < stop:
                        buf_add(buf, cached("sn", lambda: I.snare(0.5, rng(5), dur=0.25)) * 0.35, tb + k * beat)
            # a bell on the first bar of every 4-bar phrase, lighter stories get it every 2 bars
            if b % (2 if not minor else 4) == 0:
                m = key + root + 24 + (7 if b % 8 == 4 else 0)
                buf_add(buf, pan(cached(("gl", m), lambda: I.glock(I.m2f(m), 0.5, rng(m + 1))), -0.3) * 0.22, tb)
        # soft fade at the end of each section
        a, z = ns(stop - 0.25), ns(stop)
        if z > a:
            buf[:, a:z] *= np.linspace(1, 0, z - a)[None, :]
            buf[:, z:ns(t1)] = 0
    # last chord rings out over the final pause
    last = SECTIONS[-1]
    buf_add(buf, saw_pad([last[2] + x for x in triad(0, "m")] + [last[2] + 12], 3.5, 0.6), TOTAL - 3.0)
    ir = make_ir(1.6, 7)
    wet = convolve_st(buf, ir)[:, : buf.shape[1]]
    return buf + 0.25 * wet


def buf_add(buf, x, t):
    x = np.asarray(x)
    if x.ndim == 1:
        x = np.stack([x, x])
    i = ns(t)
    a, b = max(0, i), min(buf.shape[1], i + x.shape[1])
    if b > a:
        buf[:, a:b] += x[:, a - i: b - i]


# ------------------------------------------------------------------ sound effects
MONEY = re.compile(r"[$£]\s?\d|million|billion|trillion", re.I)
BOOM = re.compile(r"explo|disintegrat|tips over|collapses|crash|falls in|sinks|blows|pours", re.I)


def sfx():
    buf = np.zeros((2, ns(TOTAL + 4)))
    r = rng(11)
    for first, *_ in SECTIONS[1:]:
        t = t_start(first)
        w = G.whoosh(0.9, r, peak=0.6, f_lo=300, f_hi=2600, tail=0.2)
        buf_add(buf, G.widen(w, r, amount=0.7) * 0.45, t - 0.6)
        buf_add(buf, pan(I.timpani(55.0, 0.7, r, dur=1.8), 0) * 0.5, t)
    for n, o in TL.items():
        t = t_start(n)
        if MONEY.search(o["vo"]):
            buf_add(buf, pan(I.glock(I.m2f(91), 0.5, r, dur=1.0), 0.25) * 0.18, t + 0.12)
            buf_add(buf, pan(I.glock(I.m2f(96), 0.5, r, dur=1.2), 0.25) * 0.15, t + 0.22)
        if BOOM.search(o["vo"]):
            y = I.timpani(41.0, 1.0, r, dur=2.5)
            nz = lp(r.standard_normal(ns(2.0)), 180, 2) * np.exp(-np.arange(ns(2.0)) / SR / 0.5)
            buf_add(buf, pan(y, 0) * 0.6, t + 0.15)
            buf_add(buf, G.widen(nz, r, amount=0.8) * 0.5, t + 0.15)
            buf_add(buf, pan(I.cymbal(0.4, r, dur=2.0), 0.2) * 0.12, t + 0.15)
    # hook: a punch under every kinetic word, a whoosh into every cut (written by tools/hook.py)
    hp_ = f"{OUT}/hook_hits.json"
    if os.path.exists(hp_):
        for h in json.load(open(hp_)):
            if h["cut"]:
                w = G.whoosh(0.35, r, peak=0.8, f_lo=600, f_hi=5000, tail=0.05)
                buf_add(buf, G.widen(w, r, amount=0.6) * 0.35, h["t"] - 0.28)
            else:
                buf_add(buf, pan(kick(0.9), 0) * 0.9, h["t"])
                nz = hp(r.standard_normal(ns(0.12)), 2500, 2) * np.exp(-np.arange(ns(0.12)) / SR / 0.03)
                buf_add(buf, G.widen(nz, r, amount=0.5) * 0.25, h["t"])
    return buf


# ------------------------------------------------------------------ mix
def speech_env(vo, win=0.05):
    """1 where the voice is speaking (RMS gate), smoothed into a duck curve"""
    mono = vo.mean(0)
    h = ns(win)
    k = len(mono) // h
    rms = np.sqrt((mono[: k * h].reshape(k, h) ** 2).mean(1) + 1e-12)
    on = (20 * np.log10(rms) > -45).astype(float)
    # hold 0.25 s after speech, attack 0.08 s
    hold = int(0.25 / win)
    on2 = np.convolve(on, np.ones(hold * 2 + 1), "same") > 0
    curve = np.interp(np.arange(len(mono)), np.arange(k) * h + h / 2, on2.astype(float))
    from scipy.ndimage import uniform_filter1d
    return uniform_filter1d(curve, ns(0.15))


def main(final=False):
    os.makedirs(OUT, exist_ok=True)
    vo_path = f"{OUT}/vo.wav"
    edit.voice(1, 167, vo_path)
    vo, _sr = read_wav(vo_path)
    vo = vo if vo.ndim == 2 and vo.shape[0] == 2 else np.stack([vo, vo])
    print("music..."); m = music()
    print("sfx..."); s = sfx()
    n = vo.shape[1]
    m, s = m[:, :n], s[:, :n]
    m = np.pad(m, ((0, 0), (0, n - m.shape[1])))
    s = np.pad(s, ((0, 0), (0, n - s.shape[1])))
    duck = speech_env(vo)
    lv = integrated(vo)
    m *= dbg(lv - 8 - integrated(m))  # music bed ~8 LU under the voice when nobody speaks...
    m *= dbg(-6 * duck)                # ...and 6 dB further down under speech
    s *= dbg(lv - 9 - integrated(s))
    mix = vo + m + s
    peak = np.abs(mix).max()
    if peak > 0.98:
        mix *= 0.98 / peak
    write_wav(f"{OUT}/music.wav", m)
    write_wav(f"{OUT}/sfx.wav", s)
    write_wav(f"{OUT}/mix.wav", mix)
    print("mix", f"{OUT}/mix.wav", "LUFS voice/music/sfx:", round(lv, 1), round(integrated(m), 1), round(integrated(s), 1))
    if final:
        clips = [f"{edit.CLIPS}/{k:03d}.mp4" for k in range(1, 168)]
        missing = [c for c in clips if not os.path.exists(c)]
        if missing:
            sys.exit(f"missing clips: {len(missing)} (first {missing[0]})")
        lst = f"{R}/renders/_final.txt"
        open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
        out = f"{R}/renders/final.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                        "-i", f"{OUT}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                        "-b:a", "256k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-shortest", out], check=True)
        print(out)


if __name__ == "__main__":
    main(final=len(sys.argv) > 1 and sys.argv[1] == "final")
