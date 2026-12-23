"""Extra sounds of video 4 (all made here), added to the library of video 3.
  python3 v4/sfx4.py [name]   -> prints loudness, writes a listening strip to renders4/test/sfx4.wav"""
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v3"]
from sfx3 import *  # noqa: E402,F401,F403
from sfx3 import G, MADE, SR, bp, colored, fades, hp, lib, lp, made, modal, ns, np, pan, phase, room, sf, smooth_noise, st, tt, widen  # noqa: E402


def env(t, pts):
    x, y = zip(*pts)
    return np.interp(t, x, y)


def voice(r, d, f0, forms, breath=0.05, tilt=1.1):
    """a throat: buzz of pitch f0(t) through moving formants [(f(t), bandwidth, gain)]"""
    n = ns(d)
    ph = phase(f0 * (1 + 0.012 * smooth_noise(n, r, 9)))
    y = sum(np.sin(k * ph) * k ** -tilt for k in range(1, 26)) + breath * r.standard_normal(n)
    out = np.zeros(n)
    B = 480                                                                # formants move slowly: short overlapping blocks
    w = np.hanning(2 * B)
    for i in range(0, n - 2 * B, B):
        s = y[i:i + 2 * B] * w
        F = np.fft.rfft(s, 2048)
        fr = np.fft.rfftfreq(2048, 1 / SR)
        H = np.zeros(len(fr))
        for f, bw, g in forms:
            fc = f[i + B] if np.ndim(f) else f
            H += g / (1 + ((fr - fc) / bw) ** 2)
        out[i:i + 2 * B] += np.fft.irfft(F * H)[: 2 * B]
    return out


@made("zapp", 2.4, -15)
def _(r, d):
    """lightning that hits right here: tearing crack, then the blow and a rumble"""
    n, t = ns(d), tt(d)
    crack = hp(r.standard_normal(n), 900, 1) * np.exp(-t / 0.035) * 1.4
    for k in range(16):
        a = 0.012 + 0.20 * r.random() ** 1.7
        i, m = ns(a), ns(0.03)
        crack[i:i + m] += hp(r.standard_normal(m), 1400, 1) * np.exp(-np.arange(m) / (SR * r.uniform(.002, .008))) * r.uniform(.5, 1.6)
    hum = np.sign(np.sin(phase(np.full(n, 110.0)))) * r.uniform(0.4, 1, n) * np.exp(-t / 0.11) * 0.30
    body = np.sin(phase(42 + 80 * np.exp(-t / 0.05))) * np.exp(-t / 0.30) * 1.6
    rum = lp(colored(n, r, 1.5), 260, 1) * np.exp(-t / 0.75) * (0.6 + 0.4 * smooth_noise(n, r, 7)) * 1.5
    return room(widen(crack + bp(hum, 200, 5000, 1) + body + rum, r, 9, 0.5), 0.35, 1.4)


@made("thunder", 4.2, -23, 0.25)
def _(r, d):
    n, t = ns(d), tt(d)
    e = env(t, [(0, 0), (.12, .55), (.3, 1), (.8, .55), (1.1, .85), (1.9, .4), (2.3, .5), (d, 0)])
    y = lp(colored(n, r, 1.7), 170, 1) * e * (0.55 + 0.45 * smooth_noise(n, r, 5)) + bp(r.standard_normal(n), 150, 700, 1) * 0.10 * e ** 2
    return room(widen(y, r, 14, 0.8), 0.7, 2.4)


@made("beep", 0.16, -27)
def _(r, d):
    t = tt(d)
    return st(np.sin(2 * np.pi * 960 * t) * env(t, [(0, 0), (.004, 1), (d - .03, .9), (d, 0)]))


@made("flat", 3.0, -30)
def _(r, d):
    t = tt(d)
    return st((np.sin(2 * np.pi * 960 * t) + 0.15 * np.sin(2 * np.pi * 1920 * t)) * env(t, [(0, 0), (.01, 1), (d - .5, .8), (d, 0)]))


@made("heart", 0.7, -20)
def _(r, d):
    n, t = ns(d), tt(d)
    y = np.zeros(n)
    for a, g in ((0.0, 1.0), (0.26, 0.7)):
        u = np.maximum(0, t - a)
        y += (t >= a) * np.sin(phase(np.where(t >= a, 46 + 34 * np.exp(-u / 0.03), 0))) * np.exp(-u / 0.075) * g
    return room(st(y), 0.15, 0.6)


@made("meow", 0.75, -24)
def _(r, d):
    t = tt(d)
    q = r.uniform(0.9, 1.15)
    f0 = env(t, [(0, 430), (.12, 640), (.35, 700), (d, 420)]) * q
    F1 = env(t, [(0, 380), (.2, 900), (.42, 1050), (d, 420)])
    F2 = env(t, [(0, 2300), (.2, 1900), (.45, 1500), (d, 900)])
    y = voice(r, d, f0, [(F1, 130, 1), (F2, 190, .8), (3300, 320, .25)], 0.03, 0.9)
    return room(st(y * env(t, [(0, 0), (.05, .5), (.2, 1), (.5, .8), (d, 0)])), 0.18, 0.7)


@made("squeak", 0.5, -29)
def _(r, d):
    n, t = ns(d), tt(d)
    y = np.zeros(n)
    for k in range(4):
        a, L = 0.02 + 0.115 * k + r.uniform(0, .02), r.uniform(.05, .08)
        i, m = ns(a), ns(L)
        u = np.arange(m) / m
        y[i:i + m] += np.sin(phase(r.uniform(2700, 3500) * (1 + 0.22 * np.sin(np.pi * u))))[:m] * np.sin(np.pi * u) ** 0.7
    return room(st(bp(y, 1500, 8000, 1)), 0.2, 0.6)


@made("laugh", 1.8, -27)
def _(r, d):
    """a few people: ha-ha-ha"""
    n = ns(d)
    out = np.zeros((2, n))
    for k in range(6):
        f = r.uniform(120, 175) if k % 2 else r.uniform(210, 290)
        a, y = r.uniform(0, .12), np.zeros(n)
        st_ = r.uniform(.155, .20)
        for j in range(int((d - a - 0.2) / st_)):
            L = st_ * 0.72
            u = tt(L)
            g = (1 - 0.055 * j) * r.uniform(.8, 1)
            h = voice(r, L, f * (1.18 - 0.035 * j) * env(u, [(0, 1.12), (L, .90)]), [(780 if k % 2 else 900, 120, 1), (1250 if k % 2 else 1400, 150, .7), (2700, 300, .2)], 0.35, 1.0) * env(u, [(0, 0), (.02, 1), (L * .6, .7), (L, 0)])
            i = ns(a + j * st_)
            m = min(len(h), n - i)
            if m > 0:
                y[i:i + m] += h[:m] * max(0.1, g)
        out += pan(y / (np.abs(y).max() + 1e-9), r.uniform(-.7, .7))
    return room(out, 0.4, 1.0)


@made("growl", 1.7, -21)
def _(r, d):
    n, t = ns(d), tt(d)
    f0 = env(t, [(0, 52), (.35, 74), (1.0, 66), (d, 44)]) * (1 + 0.10 * smooth_noise(n, r, 16))
    y = voice(r, d, f0, [(env(t, [(0, 300), (.4, 620), (1.1, 520), (d, 300)]), 130, 1), (1150, 220, .5), (2300, 420, .22)], 0.9, 0.8)
    y *= (0.62 + 0.38 * np.sin(phase(np.full(n, 27.0)))) * env(t, [(0, 0), (.12, .7), (.4, 1), (1.1, .8), (d, 0)])
    return room(st(np.tanh(1.6 * y / (np.abs(y).max() + 1e-9))), 0.25, 1.1)


@made("shiphorn", 2.2, -23)
def _(r, d):
    n, t = ns(d), tt(d)
    y = 0
    for f in (92.0, 116.5, 139.0):
        ph = phase(np.full(n, f) * env(t, [(0, .97), (.15, 1), (d - .3, 1), (d, .98)]))
        y = y + sum(np.sin(k * ph + r.uniform(0, 6)) * k ** -0.75 for k in range(1, 15))
    y = bp(y, 90, 1900, 1) * env(t, [(0, 0), (.12, .8), (.4, 1), (d - .35, .95), (d, 0)]) + 0.10 * bp(r.standard_normal(n), 400, 2600, 1) * env(t, [(0, 0), (.1, 1), (d - .3, .8), (d, 0)])
    return room(widen(y, r, 8, 0.4), 0.7, 2.6)


@made("fire", 3.0, -30)
def _(r, d):
    n = ns(d)
    y = bp(colored(n, r, 0.7), 120, 1400, 1) * 0.35 * (0.6 + 0.4 * smooth_noise(n, r, 6))
    for k in range(int(26 * d)):
        i, m = ns(r.uniform(0, d - 0.03)), ns(0.02)
        y[i:i + m] += hp(r.standard_normal(m), 1200, 1) * np.exp(-np.arange(m) / (SR * r.uniform(.001, .005))) * r.uniform(.2, 1.5) ** 2
    return fades(widen(y, r, 7, .6), .1, .3)


@made("rain", 4.0, -31)
def _(r, d):
    n = ns(d)
    y = bp(r.standard_normal(n), 700, 9000, 1) * (0.85 + 0.15 * smooth_noise(n, r, 3))
    for k in range(int(60 * d)):
        i, m = ns(r.uniform(0, d - 0.02)), ns(0.012)
        y[i:i + m] += np.sin(phase(np.full(m, r.uniform(1500, 4200)))) * np.exp(-np.arange(m) / (SR * .002)) * r.uniform(.5, 2.5)
    return fades(widen(y, r, 9, .8), .3, .5)


@made("plane", 5.0, -28)
def _(r, d):
    n = ns(d)
    y = lp(colored(n, r, 1.1), 900, 1) + 0.10 * sum(np.sin(phase(np.full(n, f)) + r.uniform(0, 6)) for f in (84.0, 126.5, 169, 252, 1180, 1630)) * (0.8 + 0.2 * smooth_noise(n, r, 1.2))
    return fades(widen(y, r, 11, .7), .25, .5)


@made("rush", 5.0, -24)
def _(r, d):
    """air that howls past a falling plane"""
    n, t = ns(d), tt(d)
    m = smooth_noise(n, r, 1.6)
    y = bp(r.standard_normal(n), 180, 2600, 1) * (0.7 + 0.3 * m)
    c = 520 + 170 * m
    y = y + 1.1 * np.sin(phase(c)) * lp(r.standard_normal(n), 30, 1) * 6 * 0.25
    return fades(widen(y, r, 10, .8), .2, .4)


@made("metal", 1.8, -19)
def _(r, d):
    """steel that tears"""
    n, t = ns(d), tt(d)
    y = G.creak(d, r, 46, 150, [(210, 14, 1), (430, 20, .9), (860, 24, .8), (1490, 30, .6), (2600, 34, .4)], [(0, .3), (.1, 1), (.6, .8), (1, 0)], 0.5, 0.05)
    y = y + 0.8 * bp(r.standard_normal(n), 300, 5200, 1) * np.exp(-t / .22)
    return room(y, 0.45, 1.5)


@made("coinflip", 0.9, -25)
def _(r, d):
    t = tt(d)
    y = modal(d, [(3150, 1, .22), (5240, .8, .16), (7900, .5, .10), (9900, .3, .06)], r) * (0.55 + 0.45 * np.sin(phase(np.full(len(t), 21.0))) ** 2)
    return room(pan(y, 0), .2, .7)


@made("scratch", 0.7, -24)
def _(r, d):
    """coin on a scratch card"""
    n, t = ns(d), tt(d)
    y = bp(r.standard_normal(n), 1700, 6800, 1) * np.abs(np.sin(np.pi * t * 5.2)) ** 0.7 * (0.8 + 0.2 * smooth_noise(n, r, 40))
    return room(st(fades(st(y), .02, .06)), .08, .4)


@made("klaxon", 2.0, -24)
def _(r, d):
    n, t = ns(d), tt(d)
    q = t % 0.625
    f = 415 + 95 * np.clip(q / 0.40, 0, 1)
    y = sum(np.sin(k * phase(f)) / k ** 0.8 for k in range(1, 12)) * (q < 0.42)
    return room(bp(lp(y, 2600, 1), 300, 3000, 1), 0.6, 1.7)


@made("hum", 5.0, -36)
def _(r, d):
    """old computers in a bunker"""
    n = ns(d)
    y = sum(np.sin(phase(np.full(n, f)) + r.uniform(0, 6)) * g for f, g in ((50, 1), (100, .8), (150, .3), (200, .3), (412, .10))) + 0.5 * lp(colored(n, r, .9), 1800, 1)
    return fades(widen(y, r, 8, .5), .3, .5)


@made("chug", 3.0, -25)
def _(r, d):
    """steam engine"""
    n = ns(d)
    y = np.zeros(n)
    for k, a in enumerate(np.arange(0, d - 0.2, 0.235)):
        i, m = ns(a), ns(0.20)
        u = np.arange(m) / SR
        g = (1, .62, .8, .62)[k % 4]
        y[i:i + m] += bp(r.standard_normal(m), 130, 2100, 1) * np.exp(-u / .055) * np.minimum(1, u / .008) * g
        y[i:i + m] += np.sin(2 * np.pi * 62 * u) * np.exp(-u / .05) * g * .8
    return fades(room(y, .35, 1.0)[:, : n], .1, .5)


@made("train", 4.0, -29)
def _(r, d):
    """wheels over rail joints"""
    n = ns(d)
    y = lp(colored(n, r, 1.3), 420, 1) * 0.9
    for a in np.arange(0.1, d - .2, 0.86):
        for b in (0, 0.13, 0.42, 0.55):
            h = modal(0.16, [(170, 1, .04), (430, .6, .02), (1250, .3, .012)], r)
            put(y, h, a + b, 1.2)
    return fades(widen(y, r, 8, .5), .25, .5)


@made("trainwhistle", 1.5, -26)
def _(r, d):
    n, t = ns(d), tt(d)
    y = sum(np.sin(phase(np.full(n, f) * env(t, [(0, .96), (.12, 1), (d - .25, 1), (d, .95)]))) * g for f, g in ((622, 1), (740, .9), (932, .8), (1244, .2))) + 0.12 * bp(r.standard_normal(n), 600, 3000, 1)
    return room(st(y * env(t, [(0, 0), (.06, .8), (.2, 1), (d - .3, .9), (d, 0)])), .6, 1.9)


@made("lamp", 0.25, -27)
def _(r, d):
    """a lamp goes out"""
    return room(pan(modal(d, [(620, 1, .018), (1480, .6, .010), (3300, .4, .005)], r) + 0.6 * np.sin(phase(np.linspace(900, 260, ns(d)))) * np.exp(-tt(d) / .05), 0), .25, .8)


@made("crow", 0.62, -25)
def _(r, d):
    t = tt(d)
    q = r.uniform(0.92, 1.08)
    f0 = env(t, [(0, 470), (.08, 640), (.3, 600), (d, 430)]) * q
    y = voice(r, d, f0, [(env(t, [(0, 900), (.1, 1500), (.35, 1380), (d, 950)]), 210, 1), (2500, 330, .7), (3900, 500, .3)], 1.1, 0.6)
    y *= (0.55 + 0.45 * np.sign(np.sin(phase(np.full(len(t), 78.0))))) * env(t, [(0, 0), (.04, .8), (.12, 1), (.35, .8), (d - .05, .2), (d, 0)])
    return room(st(y), 0.35, 1.2)


@made("vscratch", 0.55, -24)
def _(r, d):
    """needle pulled over a record"""
    n, t = ns(d), tt(d)
    v = np.abs(np.sin(np.pi * np.clip(t / d, 0, 1) * 2.0)) ** 0.7
    c = lp(r.standard_normal(n), 6000, 1)
    x = np.interp(np.cumsum(0.15 + 2.6 * v), np.arange(4 * n), np.resize(c, 4 * n))
    return room(st(fades(st(bp(x, 350, 6500, 1) * (0.15 + v)), .01, .05)), 0.10, .4)


@made("vrewind", 0.9, -25)
def _(r, d):
    n, t = ns(d), tt(d)
    f = env(t, [(0, 300), (.25, 1500), (d - .15, 2600), (d, 400)])
    y = sum(np.sin(k * phase(f * (1 + 0.10 * np.sin(phase(np.full(n, 31.0)))))) / k for k in (1, 2, 3)) + 0.7 * bp(r.standard_normal(n), 900, 6000, 1)
    return room(st(y * (0.6 + 0.4 * np.sin(phase(np.full(n, 24.0)))) * env(t, [(0, 0), (.05, .8), (d - .1, 1), (d, 0)])), .12, .5)


@made("droll", 1.6, -25)
def _(r, d):
    """snare roll that swells"""
    n = ns(d)
    y = np.zeros(n)
    a, k = 0.0, 0
    while a < d - 0.08:
        m = ns(0.09)
        u = np.arange(m) / SR
        h = np.sin(phase(np.full(m, 188.0))) * np.exp(-u / .03) * .7 + bp(r.standard_normal(m), 900, 7500, 1) * np.exp(-u / .035)
        put(y, h, a, (0.35 + 0.65 * a / d) * (1 if k % 2 else .85) * r.uniform(.85, 1.1))
        a += 0.047 * r.uniform(.94, 1.06)
        k += 1
    return room(widen(y, r, 6, .3), .25, .8)


@made("choir", 4.0, -27)
def _(r, d):
    """quiet far voices, aah"""
    n, t = ns(d), tt(d)
    out = np.zeros((2, n))
    for f in (220.0, 277.2, 329.6, 440.0):
        for j in range(3):
            v = voice(r, d, f * r.uniform(.994, 1.006) * (1 + 0.006 * np.sin(phase(np.full(n, r.uniform(4.6, 5.6))) + r.uniform(0, 6))), [(700, 130, 1), (1150, 150, .6), (2700, 300, .15)], 0.05, 1.2)
            out += pan(v / (np.abs(v).max() + 1e-9), r.uniform(-.8, .8)) * r.uniform(.6, 1)
    return room(out * env(t, [(0, 0), (d * .3, 1), (d * .6, .9), (d, 0)]), .8, 2.6)


from sfx3 import put  # noqa: E402,F401

if __name__ == "__main__":
    from sfx3 import momentary_max
    nm = sys.argv[1:] or [k for k in MADE if MADE[k][0].__module__ in ("__main__", "sfx4")]
    o = []
    for k in nm:
        x, s = lib(k)
        print(f"{k:12s} {x.shape[1] / SR:5.2f}s peak {np.abs(x).max():.2f} lufs {momentary_max(x):6.1f}", flush=True)
        o += [x, np.zeros((2, SR // 3), np.float32)]
    sf.write(f"{R}/renders4/test/sfx4.wav", np.concatenate(o, 1).T, SR)
