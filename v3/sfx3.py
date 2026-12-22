"""Sound effects library for video 3.
  lib(name) -> (stereo float32 at 48 kHz, sync offset in s), every sound at its own loudness
Sources: SFX Kit by Wyzowl (CC0), Sonic Pi samples (CC0), and the sounds made right here."""
import functools
import json
import os
import shutil
import sys

import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
sys.path.insert(0, f"{R}/.claude/skills/cartoon-3d-short/templates/audio")
import sfx_gen as G  # noqa: E402
from dsp import SR, bp, colored, convolve_st, fades, hp, lp, make_ir, modal, momentary_max, ns, pan, phase, resbank, rng, shape, smooth_noise, st, tt, widen  # noqa: E402

KIT = f"{R}/assets/sfx/kit"                                            # only the sounds that are used are copied here
PI = f"{R}/assets/sfx/sonicpi"
SCR = "/tmp/claude-0/s/058532008501/scratchpad/sfx"
META = f"{R}/assets/sfx/sounds.json"
if not os.path.exists(META):
    os.makedirs(os.path.dirname(META), exist_ok=True)
    shutil.copy(f"{SCR}/fm/package/sounds.json", META)
    shutil.copy(f"{SCR}/fm/package/LICENSE-SOUNDS", f"{R}/assets/sfx/LICENSE-CC0")
M = {s["id"]: s for s in json.load(open(META))["sounds"]}
_IR = {}


def room(x, wet=0.25, rt=0.9, seed=3):
    if rt not in _IR:
        _IR[rt] = make_ir(rt, seed)
    x = st(x)
    pad = ns(rt * 0.8)
    x = np.pad(x, ((0, 0), (0, pad)))
    return x + wet * convolve_st(x, _IR[rt])[:, : x.shape[1]]


def put(buf, x, t, g=1.0):
    i = ns(t)
    n = min(len(x), len(buf) - i)
    if n > 0 and i >= 0:
        buf[i:i + n] += x[:n] * g


# ------------------------------------------------------------------ own sounds: name -> (function(r, dur), default length, loudness LUFS, sync)
MADE = {}


def made(name, dur, lufs, sync=0.0):
    def d(fn):
        MADE[name] = (fn, dur, lufs, sync)
        return fn
    return d


@made("stone", 1.0, -25)
def _(r, d):
    n = ns(d)
    e = np.interp(np.linspace(0, 1, n), [0, .06, .9, 1], [0, 1, .85, 0])
    a = 0.55 + 0.45 * smooth_noise(n, r, 11)
    low = lp(colored(n, r, 1.7), 190, 2)
    grit = bp(r.standard_normal(n), 260, 1500, 1) * 0.16 * (0.5 + 0.5 * smooth_noise(n, r, 26))
    return widen((low + grit) * a * e, r, 9, 0.6)


@made("thunk", 0.9, -19)
def _(r, d):
    t = tt(d)
    y = np.sin(phase(46 + 40 * np.exp(-t / 0.03))) * np.exp(-t / 0.16) * 1.5
    y += lp(r.standard_normal(len(t)), 420, 2) * np.exp(-t / 0.045) * 1.6
    y += bp(r.standard_normal(len(t)), 700, 3000, 1) * np.exp(-t / 0.018) * 0.4
    return room(fades(y, 0.0005, 0.1), 0.18, 0.7)


@made("truck", 3.0, -26)
def _(r, d):
    return engine(r, d, [(0, 31), (0.25, 36), (1, 48)], 700, 0.5)


@made("idle", 3.0, -30)
def _(r, d):
    return engine(r, d, [(0, 27), (1, 27)], 520, 0.6)


@made("pull", 2.5, -24)
def _(r, d):
    return engine(r, d, [(0, 28), (0.35, 52), (0.42, 38), (1, 62)], 900, 0.5)


@made("rev", 1.7, -21, 1.6)
def _(r, d):
    return engine(r, d, [(0, 62), (0.55, 128), (0.62, 92), (1, 165)], 1900, 0.35, True)


def engine(r, d, f, cut, rough, grow=False):
    n = ns(d)
    u = np.linspace(0, 1, n)
    fr = np.interp(u, [a for a, _ in f], [b for _, b in f]) * (1 + 0.012 * smooth_noise(n, r, 6))
    ph = phase(fr)
    y = np.zeros(n)
    for k in range(1, 26):
        y += np.sin(k * ph + r.uniform(0, 6.28)) * k ** -0.75 * r.uniform(0.5, 1.0)
    y *= 1 - rough * 0.5 + rough * 0.5 * np.sin(ph * 0.5)
    y = lp(y, cut, 2) + 0.10 * bp(r.standard_normal(n), 900, 4200, 1) * (0.6 + 0.4 * np.sin(ph * 0.5))
    e = np.interp(u, [0, .08, .88, 1], [0, 1, 1, 0]) * (0.35 + 0.65 * u ** 1.5 if grow else 1)
    return widen(y * e, r, 7, 0.5)


@made("crash", 2.6, -15)
def _(r, d):
    n = ns(d)
    y = np.zeros(n)
    for t0, g in ((0, 1.0), (0.075, 0.7), (0.17, 0.8), (0.42, 0.45), (0.8, 0.3)):
        t = tt(1.3)
        m = [(f * r.uniform(0.94, 1.06), a, q) for f, a, q in ((92, 1.2, .22), (171, 1, .25), (263, .9, .3), (412, .8, .26), (655, .7, .22), (980, .5, .18), (1540, .4, .12), (2480, .3, .08), (3900, .2, .05))]
        k = modal(1.3, m, r) * 0.6 + lp(r.standard_normal(len(t)), 7000, 1) * np.exp(-t / 0.055) * 1.4 + np.sin(phase(58 + 40 * np.exp(-t / .03))) * np.exp(-t / .14) * 1.6
        put(y, k, t0, g)
    put(y, G.rattle(1.6, r, 60, np.exp(-np.linspace(0, 1, ns(1.6)) * 3), True) * 0.5, 0.15)
    for _i in range(46):
        put(y, G.clink(r, r.uniform(3000, 8500), 0.1), abs(r.normal(0.12, 0.35)), r.uniform(0.05, 0.28))
    return room(widen(fades(y, 0.0003, 0.4), r, 11, 0.8), 0.22, 1.2)


@made("whoop", 0.62, -23)
def _(r, d):
    t = tt(d)
    f = np.interp(t, [0, 0.42, d], [520, 1480, 1250])
    y = sum(np.sin(k * phase(f)) / k for k in (1, 2, 3, 4)) * np.interp(t, [0, .03, .45, d], [0, 1, .9, 0])
    return room(bp(y, 480, 4200, 1), 0.35, 1.1)


@made("siren", 4.0, -27)
def _(r, d):
    t = tt(d)
    f = np.where((t % 1.04) < 0.52, 762.0, 1016.0)
    f = lp(f - 762, 60, 1) + 762
    y = sum(np.sin(k * phase(f)) / k for k in (1, 2, 3, 5)) * np.interp(t, [0, .25, d - .5, d], [0, 1, .85, 0])
    return room(bp(y, 500, 3600, 1), 0.5, 1.3)


@made("wail", 4.0, -29)
def _(r, d):
    t = tt(d)
    f = 720 + 420 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 1.9))
    y = sum(np.sin(k * phase(f)) / k for k in (1, 2, 3)) * np.interp(t, [0, .5, d - .8, d], [0, 1, .85, 0])
    return room(bp(y, 450, 2800, 1), 0.7, 1.6)


@made("whistle", 0.42, -24)
def _(r, d):
    t = tt(d)
    e = np.interp(t, [0, .015, d - .05, d], [0, 1, .9, 0])
    trill = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 36 * t))
    y = (np.sin(2 * np.pi * 2790 * t) + 0.8 * np.sin(2 * np.pi * 3110 * t)) * lp(trill, 300, 1) + 0.25 * bp(r.standard_normal(len(t)), 2200, 5200, 1)
    return room(y * e, 0.3, 0.9)


@made("drill", 3.4, -20)
def _(r, d):
    n = ns(d)
    t = tt(d)
    u = t / d
    f = np.interp(u, [0, .07, .12, .9, .96, 1], [30, 128, 112, 104, 126, 70]) * (1 + 0.015 * smooth_noise(n, r, 5))
    ph = phase(f)
    motor = sum(np.sin(k * ph + r.uniform(0, 6)) * k ** -0.6 for k in range(1, 22))
    grind = bp(r.standard_normal(n), 700, 5200, 1) * (0.55 + 0.45 * np.sin(ph)) * np.interp(u, [0, .1, .16, .9, .93, 1], [0, .1, 1, 1, .15, 0]) * (0.7 + 0.3 * smooth_noise(n, r, 8))
    rock = lp(colored(n, r, 1.4), 260, 2) * np.interp(u, [0, .1, .16, .9, .95, 1], [0, 0, 1, 1, 0, 0]) * 0.9
    y = lp(motor, 3000, 1) * 0.32 + grind * 1.0 + rock
    return room(widen(y * np.interp(u, [0, .03, .95, 1], [0, 1, .8, 0]), r, 8, 0.6), 0.15, 0.6)


@made("knock", 1.0, -20)
def _(r, d):
    y = np.zeros(ns(d))
    for k, t0 in enumerate((0, 0.21, 0.42)):
        t = tt(0.3)
        k_ = modal(0.3, [(148, 1.1, .055), (287, .9, .045), (505, .55, .03), (905, .35, .016), (1650, .2, .008)], r) + lp(r.standard_normal(len(t)), 2400, 1) * np.exp(-t / .006) * 0.8
        put(y, k_, t0, (0.9, 0.85, 1.0)[k])
    return room(y, 0.22, 0.8)


@made("waves", 5.0, -30)
def _(r, d):
    n = ns(d)
    o = np.zeros((2, n))
    for c in range(2):
        s = 0.5 + 0.5 * np.sin(2 * np.pi * (tt(d) / 3.4) + 0.5 * c + 4.6)
        o[c] = lp(colored(n, r, 1.0), 1100, 1) * (0.35 + 0.65 * s) + hp(r.standard_normal(n), 2600, 1) * 0.10 * s ** 2.2
    return fades(o, 0.4, 0.8)


@made("gulls", 2.2, -30)
def _(r, d):
    y = np.zeros(ns(d))
    for t0, f0, L in ((0.05, 1750, .30), (0.42, 1900, .22), (0.68, 1880, .22), (0.94, 1820, .26), (1.5, 1600, .34)):
        t = tt(L)
        f = f0 * np.interp(t / L, [0, .18, 1], [0.78, 1.0, 0.62])
        v = sum(np.sin(k * phase(f)) * g for k, g in ((1, 1), (2, .8), (3, .5), (4, .25))) * np.sin(np.pi * t / L) ** 0.7
        put(y, v * (1 + 0.25 * r.standard_normal(len(t))), t0, r.uniform(.6, 1))
    return room(pan(y, 0.35), 0.6, 1.6)


@made("rocket", 3.2, -19, 0.15)
def _(r, d):
    n = ns(d)
    t = tt(d)
    e = np.interp(t, [0, .12, .5, 1.5, d], [0, 1, .95, .55, 0])
    low = lp(colored(n, r, 1.3), 420, 1) * 1.5
    crk = lp(np.where(r.random(n) < 0.012, r.standard_normal(n) * 9, 0), 3400, 1) * 0.8
    roar = shape(colored(n, r, 0.7), lambda T, F: np.exp(-0.5 * (np.log2(np.maximum(F[:, None], 20) / np.interp(T, [0, .4, d], [900, 1500, 380])[None, :]) / 1.3) ** 2))
    return room(widen((low + roar + crk) * e, r, 12, 0.9), 0.3, 1.5)


@made("roulette", 2.6, -26)
def _(r, d):
    n = ns(d)
    t = tt(d)
    f = np.interp(t, [0, 1.7, d], [15, 7, 4])
    w = (0.5 + 0.5 * np.sin(phase(f))) ** 3
    y = bp(r.standard_normal(n), 1300, 4600, 1) * (0.25 + 0.75 * w) * np.interp(t, [0, .1, 1.6, 1.8], [0, 1, .7, 0]) * 0.5
    tm, g = 1.65, 0.12
    while tm < d - 0.15 and g > 0.02:
        k = modal(0.12, [(2300 * r.uniform(.9, 1.1), 1, .012), (3900, .6, .007), (1200, .5, .015)], r)
        put(y, k, tm, 1.8 * g / 0.12)
        tm += g
        g *= 0.84
    return room(y, 0.15, 0.6)


@made("jackpot", 1.5, -26)
def _(r, d):
    y = np.zeros(ns(d))
    for k in range(18):
        f = (1046.5, 1318.5, 1568.0, 2093.0)[k % 4]
        put(y, modal(0.35, [(f, 1, .09), (f * 2.01, .4, .05), (f * 3.02, .2, .03)], r), k * 0.066, 0.8 if k % 4 else 1)
    return room(pan(y, -0.15), 0.3, 0.9)


@made("shovel", 0.8, -22, 0.03)
def _(r, d):
    n = ns(d)
    t = tt(d)
    e = np.interp(t, [0, .02, .06, .2, .24], [0, 1, .7, .25, 0])
    y = bp(r.standard_normal(n), 900, 5600, 1) * e * (0.7 + 0.3 * smooth_noise(n, r, 60))
    y += modal(d, [(1650, .10, .10), (2750, .07, .07)], r) + np.sin(phase(75 + 40 * np.exp(-t / .02))) * np.exp(-t / .05) * 0.8
    for _i in range(70):
        g = bp(r.standard_normal(ns(.02)), 400, 2600, 1) * np.exp(-tt(.02) / .003)
        put(y, g, 0.30 + abs(r.normal(0, .12)), r.uniform(.05, .3))
    return room(y, 0.08, 0.5)


@made("celldoor", 2.2, -18, 0.0)
def _(r, d):
    t = tt(d)
    y = modal(d, [(71, 1.3, .35), (133, 1, .4), (208, .9, .5), (337, .7, .45), (561, .5, .35), (874, .35, .25), (1370, .25, .16), (2210, .15, .1)], r)
    y += lp(r.standard_normal(len(t)), 3000, 1) * np.exp(-t / .02) * 1.6
    put(y, modal(.4, [(980, .8, .03), (2300, .5, .02), (3600, .3, .01)], r) + 0, 0.16, 0.9)
    return room(fades(y, .0003, .4), 0.35, 1.5)


@made("flood", 4.0, -25)
def _(r, d):
    n = ns(d)
    w = G.water_bed(d, r, 1.0, 2.2)
    h = np.stack([bp(r.standard_normal(n), 700, 7000, 1) for _ in range(2)]) * (0.8 + 0.2 * smooth_noise(n, r, 4))
    return fades(w * 0.8 + h * 0.30, 0.08, 0.4)


@made("burst", 2.4, -18)
def _(r, d):
    n = ns(d)
    y = G.splash_big(r)[:n]
    y = np.pad(y, (0, n - len(y)))
    y += bp(r.standard_normal(n), 900, 8000, 1) * np.interp(tt(d), [0, .03, .5, d], [0, .5, .35, 0])
    return room(widen(y, r, 10, 0.7), 0.15, 0.8)


@made("rubble", 1.6, -21)
def _(r, d):
    y = np.zeros(ns(d))
    put(y, G.wood_crack(r)[: ns(1.0)], 0, 0.55)
    for _i in range(60):
        f = r.uniform(260, 1500)
        put(y, modal(.07, [(f, 1, .009), (f * 2.3, .5, .005)], r) + lp(r.standard_normal(ns(.07)), 1500) * np.exp(-tt(.07) / .006), abs(r.normal(.12, .4)), r.uniform(.05, .5))
    put(y, lp(colored(ns(1.2), r, 1.2), 500, 1) * np.exp(-tt(1.2) / .3), 0, .7)
    return room(widen(y, r, 9, .7), 0.15, 0.8)


@made("groan", 1.8, -25)
def _(r, d):
    y = G.creak(d, r, 34, 58, [(130, 12, 1), (247, 16, .9), (398, 20, .7), (690, 24, .5), (1180, 26, .3)], [(0, 0), (.2, .8), (.7, 1), (1, 0)], 0.2, 0.03)
    return room(y, 0.4, 1.3)


@made("crane", 4.0, -30)
def _(r, d):
    n = ns(d)
    ph = phase(np.full(n, 118.0) * (1 + 0.01 * smooth_noise(n, r, 2)))
    y = sum(np.sin(k * ph + r.uniform(0, 6)) * k ** -1.0 for k in range(1, 12)) * (0.8 + 0.2 * np.sin(phase(np.full(n, 13.0))))
    y = lp(y, 1500, 1) + 0.25 * G.rattle(d, r, 22, None, True)
    return fades(widen(y, r, 8, .5), .2, .4)


@made("fan", 4.0, -34)
def _(r, d):
    n = ns(d)
    y = lp(colored(n, r, 1.0), 700, 1) + 0.25 * np.sin(phase(np.full(n, 98.0))) + 0.1 * np.sin(phase(np.full(n, 196.0)))
    return fades(widen(y, r, 11, .8), .3, .5)


@made("crickets", 4.0, -34)
def _(r, d):
    return fades(widen(G.crickets(d, r, 4), r, 9, .9), .15, .4)


@made("owl", 1.6, -29)
def _(r, d):
    y = np.zeros(ns(d))
    for t0, L, g in ((0, .16, .7), (.30, .13, .7), (.50, .42, 1)):
        t = tt(L)
        y_ = np.sin(phase(392 * (1 - .06 * (t / L)))) * np.sin(np.pi * t / L) ** .6 + .12 * np.sin(phase(784 * (1 - .06 * (t / L)))) * np.sin(np.pi * t / L)
        put(y, y_, t0, g)
    return room(pan(y, -.4), .8, 1.8)


@made("wind", 4.0, -32)
def _(r, d):
    return fades(G.breeze(d, r, 1.0, .5, 700), .5, .8)


@made("birds", 4.0, -34)
def _(r, d):
    return fades(room(pan(G.bird_chirps(d, r, .9), .3), .5, 1.2)[:, : ns(d)], .1, .3)


@made("crunch", 0.55, -21, 0.0)
def _(r, d):
    y = np.zeros(ns(d))
    for t0 in (0, .012, .03, .05, .075, .11, .15, .2):
        k = bp(r.standard_normal(ns(.05)), 500, 5200, 1) * np.exp(-tt(.05) / r.uniform(.004, .012))
        put(y, k, t0, r.uniform(.5, 1))
    return room(y, .06, .4)


@made("steps", 1.8, -27)
def _(r, d):
    y = np.zeros(ns(d))
    for k in range(4):
        put(y, G.stroll_step(r, .8), .05 + k * .44 + r.normal(0, .012), r.uniform(.8, 1))
    return room(y, .2, .8)


@made("march", 2.2, -24)
def _(r, d):
    y = np.zeros(ns(d))
    for k in range(5):
        put(y, G.boot(r, 1.0), .02 + k * .42, 1)
    return room(y, .2, .8)


@made("jewels", 1.6, -25)
def _(r, d):
    y = np.zeros(ns(d))
    for _i in range(80):
        put(y, G.clink(r, r.uniform(2800, 9000), .14, 1.2), min(d - .15, r.beta(1.6, 3.2) * d), r.uniform(.1, .7))
    return room(widen(y, r, 9, .8), .2, .9)


@made("clunk", 0.6, -21)
def _(r, d):
    t = tt(d)
    y = modal(d, [(118, 1, .06), (243, .8, .05), (516, .6, .035), (1130, .5, .02), (2470, .3, .012)], r) + bp(r.standard_normal(len(t)), 400, 5000, 1) * np.exp(-t / .004) * 1.3
    return room(y, .22, .8)


@made("drawer", 0.42, -26)
def _(r, d):
    n = ns(d)
    t = tt(d)
    y = bp(r.standard_normal(n), 600, 3800, 1) * np.interp(t, [0, .02, .16, .2], [0, .7, .5, 0]) + 0.3 * G.creak(d, r, 160, 240, G.SMALLMETAL, [(0, 0), (.1, 1), (.45, .6), (.5, 0), (1, 0)])
    put(y, modal(.2, [(310, 1, .03), (870, .7, .02), (1900, .5, .012)], r), .18, 1.0)
    return room(y, .15, .7)


@made("dialclick", 0.12, -25)
def _(r, d):
    y = modal(d, [(1700, 1, .008), (3300, .7, .005), (620, .7, .014)], r) + hp(r.standard_normal(ns(d)), 2500) * np.exp(-tt(d) / .001) * .5
    return room(y, .12, .5)


@made("page", 0.5, -25)
def _(r, d):
    n = ns(d)
    e = np.interp(tt(d), [0, .05, .16, .3, d], [0, .6, 1, .35, 0])
    return widen(hp(r.standard_normal(n), 1600, 1) * e * (0.5 + 0.5 * np.abs(smooth_noise(n, r, 70))), r, 7, .8)


@made("tear", 0.7, -23)
def _(r, d):
    n = ns(d)
    u = np.linspace(0, 1, n)
    c = np.where(r.random(n) < .035 + .05 * u, r.standard_normal(n) * 4, 0)
    return widen(hp(c + .25 * r.standard_normal(n), 1200, 1) * np.interp(u, [0, .06, .85, 1], [0, .8, 1, 0]), r, 6, .7)


@made("knife", 0.42, -26)
def _(r, d):
    n = ns(d)
    e = np.interp(tt(d), [0, .03, .3, d], [0, 1, .7, 0])
    return widen(bp(r.standard_normal(n), 2600, 9000, 1) * e * (0.6 + 0.4 * smooth_noise(n, r, 45)) + .12 * bp(r.standard_normal(n), 300, 900, 1) * e, r, 5, .5)


@made("typing", 2.4, -26)
def _(r, d):
    y = np.zeros((2, ns(d)))
    ks = [lib_raw(f"keyboard-letter-{k}") for k in ("firm", "medium", "soft")] + [lib_raw("keyboard-space-firm")]
    t = 0.01
    while t < d - .12:
        k = ks[r.integers(0, 4) if r.random() < .3 else r.integers(0, 3)]
        i = ns(t)
        m = min(k.shape[1], y.shape[1] - i)
        y[:, i:i + m] += k[:, :m] * r.uniform(.6, 1)
        t += r.uniform(.055, .13) if r.random() > .12 else r.uniform(.16, .26)
    return y


@made("murmur", 3.0, -35)
def _(r, d):
    y = np.zeros((2, ns(d)))
    for k in range(5):
        y += pan(lp(G.babble(d, r, r.uniform(95, 210), r.uniform(.95, 1.15)), 1800, 1), r.uniform(-.8, .8))
    return fades(room(y, .8, 1.3)[:, : ns(d)], .3, .5)


@made("tick", 0.09, -27)
def _(r, d):
    return pan(modal(d, [(2400, 1, .006), (4100, .7, .004), (900, .5, .01)], r), 0)


@made("explode", 2.6, -25)
def _(r, d):
    t = tt(d)
    y = np.sin(phase(38 + 45 * np.exp(-t / .06))) * np.exp(-t / .4) * 1.6 + lp(colored(len(t), r, 1.0), 700, 1) * np.exp(-t / .45)
    return room(widen(y, r, 11, .8), .7, 1.8)


@made("knock1", 0.4, -19)
def _(r, d):
    t = tt(d)
    y = modal(d, [(148 * r.uniform(.96, 1.04), 1.1, .055), (287, .9, .045), (505, .55, .03), (905, .35, .016), (1650, .2, .008)], r) + lp(r.standard_normal(len(t)), 2400, 1) * np.exp(-t / .006) * 0.8
    return room(y, 0.22, 0.8)


@made("doorcreak", 1.1, -27)
def _(r, d):
    y = G.creak(d, r, 95, 210, G.WOOD, [(0, 0), (.15, .8), (.45, .5), (.8, 1), (1, 0)], 0.10, 0.03, 1.5)
    return room(y, 0.35, 1.0)


@made("flush", 2.6, -23)
def _(r, d):
    n = ns(d)
    t = tt(d)
    e = np.interp(t, [0, .05, .7, 1.7, d], [0, 1, .85, .25, 0])
    fc = np.interp(t, [0, .5, 1.6, d], [1500, 1100, 520, 380])
    y = shape(r.standard_normal(n), lambda T, F: np.exp(-0.5 * (np.log2(np.maximum(F[:, None], 20) / np.interp(T, t[::480], fc[::480])[None, :]) / 1.0) ** 2))
    y = y * e * (0.8 + 0.2 * np.sin(2 * np.pi * 6.5 * t))
    y += G.bubbles(d, r, np.interp(t, [0, 1.1, 1.6, d], [30, 60, 130, 40]), 180, 900, (.012, .05), np.interp(t, [0, .3, 1.4, 2.2, d], [0, .3, 1, .6, 0])) * .5
    put(y, modal(.3, [(210, 1, .04), (760, .6, .02), (1900, .4, .01)], r), 0, .7)
    return room(widen(y, r, 8, .5), .15, .6)


@made("bubbles_", 2.2, -30)
def _(r, d):
    return widen(G.bubbles(d, r, 45, 260, 1500, (.01, .04), np.interp(tt(d), [0, .3, d - .4, d], [0, 1, .8, 0])), r, 9, .8)


@made("cart", 4.0, -29)
def _(r, d):
    n = ns(d)
    t = tt(d)
    y = lp(colored(n, r, 1.1), 500, 1) * (0.6 + 0.4 * smooth_noise(n, r, 9)) + 0.25 * G.rattle(d, r, 30, None, True)
    for k in range(int(d / .62)):
        put(y, G.creak(.24, r, 420, 560, G.SMALLMETAL, [(0, 0), (.3, 1), (.7, .8), (1, 0)], .05, .01), .1 + k * .62, .35)
    return fades(room(pan(y, -.1), .25, .9)[:, :n], .15, .3)


# ------------------------------------------------------------------ access
def lib_raw(name):
    """a kit or Sonic Pi sound as stereo 48 kHz"""
    for d, f in ((KIT, f"{name}.flac"), (PI, f"{name}.flac")):
        p = f"{d}/{f}"
        if os.path.exists(p):
            break
    else:
        src = f"{SCR}/fm/package/{M[name]['file']}" if name in M else f"{SCR}/sp/x/usr/share/sonic-pi/samples/{name}.flac"
        p = f"{KIT if name in M else PI}/{name}.flac"
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copy(src, p)
    x, sr = sf.read(p, dtype="float64", always_2d=True)
    x = x.T
    if sr != SR:
        x = signal.resample_poly(x, SR, sr, axis=1)
    return st(x[0] if x.shape[0] == 1 else x[:2])


PIL = {"perc_till": (-22, 0.02), "perc_door": (-22, 0), "misc_crow": (-27, 0), "vinyl_scratch": (-24, 0), "loop_3d_printer": (-27, 0), "perc_bell": (-25, 0), "misc_cineboom": (-19, 0.1),
       "ambi_choir": (-25, 0.1), "ambi_dark_woosh": (-24, .5), "ambi_swoosh": (-24, .3), "perc_swash": (-25, .1), "drum_roll": (-25, 0), "elec_blip": (-25, 0), "vinyl_rewind": (-25, 0)}


@functools.lru_cache(400)
def lib(name, dur=None, seed=1):
    """-> (stereo float32, sync seconds)"""
    if name in MADE:
        fn, d0, lufs, sync = MADE[name]
        x = st(fn(rng(seed * 977 + len(name)), dur or d0))
    else:
        x = lib_raw(name)
        lufs, sync = (M[name]["level"]["lufs"], M[name]["sync"]["at"]) if name in M else PIL.get(name, (-24, 0))
        if dur and x.shape[1] / SR > dur:
            x = fades(x[:, : ns(dur)], 0.0, min(0.12, dur * 0.35))
    m = momentary_max(x)
    if np.isfinite(m):
        x = x * 10 ** ((lufs - m) / 20)
    pk = np.abs(x).max()
    if pk > 0.9:
        x = x * 0.9 / pk
    return x.astype(np.float32), sync


if __name__ == "__main__":
    import time
    for k in sorted(MADE):
        t = time.time()
        x, s = lib(k)
        print(f"{k:10s} {x.shape[1] / SR:5.2f}s peak {np.abs(x).max():.2f} lufs {momentary_max(x):6.1f}  {time.time() - t:.1f}s", flush=True)
