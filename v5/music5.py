"""Original score for video 5, written note by note and played by FluidSynth (MuseScore_General soundfont, MIT).
  VID=5 python3 v5/music5.py            -> renders5/audio/music.wav
Hook = dark, hard cuts; then the ladder theme and one style for each liar."""
import os
import sys

os.environ["VID"] = "5"
R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(R_, "v3"), os.path.join(R_, "v4")]
import music3 as M3  # noqa: E402
from music3 import *  # noqa: E402,F401,F403
from music3 import SAMP, CUTS, RHY, HAR, MEL, T0, TOTAL, N, ch, voice, wt, rnd  # noqa: E402

BANJO, HARM, RECO, DBELL, VOX, HALO, BOWED, CLAV, ORGC, OUD = 105, 22, 74, 14, 53, 94, 92, 7, 19, 24
base = lambda c, k=5: (36 if ch(c)[0] < k else 24) + ch(c)[0]  # noqa: E731


def bars(a, b, bpm, m=4):
    return max(1, round((b - a) * bpm / 60 / m))


def tone(S, prog, notes, t, d, v, step=0.0):
    for k, p in enumerate(notes.split()):
        S.note(prog, N(p), t + step * k, d, v)


def boom(t, v=112, p="C2", cym=True):
    RHY.note(TIMP, N(p) + 12, t, 1.6, v)
    RHY.note(CBASS, N(p), t, 1.6, v * 0.9)
    RHY.drum(ORCK, 36, t, v)
    if cym:
        RHY.drum(ORCK, 49, t, v * 0.6, 2.0)


def stop(t0, t1):
    CUTS.append((t0, t1))


# ------------------------------------------------------------------ hook: a machine that never stops, a hit on every cut
def hook():
    a, b = 0.0, T0["h10"]
    n = 8
    s = Sec(a, b, n, 4, 0.5, 0.002)
    form = ["Cm", "Cm", "Ab", "Ab", "Fm", "Fm", "G7", "G7"]
    for i, c in enumerate(form):
        x = voice(c, 48, 64, 3)
        g = 0.72 + 0.045 * i
        for k in range(16):                                                    # sixteenths in the low strings
            q = k * 0.25
            s.nt(HAR, STR, i, q, 0.20, x[(0, 1, 2, 1, 0, 1, 2, 1)[k % 8]], (84 if k % 4 == 0 else 58) * g)
            s.nt(HAR, PIZZ, i, q, 0.20, x[(0, 1, 2, 1, 0, 1, 2, 1)[k % 8]] + 12, (64 if k % 4 == 0 else 40) * g)
        for q, v in ((0, 104), (1.5, 78), (2.5, 88), (3.5, 64)):
            s.nt(RHY, SBASS, i, q, 0.45, base(c), v * g)
        for q, v in ((0, 104), (1.75, 60), (2, 88)):
            s.dr(ORCK, i, q, 36, v * g)
        for k in range(8):
            s.dr(STDK, i, k * 0.5 + 0.25, 42, 44 * g)
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.line(MEL, BRASS if i % 2 else TREM, i, ("C5/.75 Eb5/.75 G5/.5 F#5/2", "r/2 C4/.5 Eb4/.5 F#4/.5 G4/.5", "C5/.75 Eb5/.75 Ab5/.5 G5/2", "r/2 Ab3/.5 C4/.5 Eb4/.5 F#4/.5",
                                                  "C5/.75 F5/.75 Ab5/.5 G5/2", "r/2 F3/.5 Ab3/.5 C4/.5 Eb4/.5", "B4/.75 D5/.75 F5/.5 Ab5/2", "G3/.5 B3/.5 D4/.5 F4/.5 G4/.5 B4/.5 D5/.5 F5/.5")[i], 70 * g + 6)
    for k in ("h1", "h2", "h4", "h6", "h8", "h9"):
        boom(T0[k] + 0.01, 104, "C2" if k != "h8" else "Ab1")
    stop(T0["h5"] - 0.02, T0["h5"] + 0.26)                                    # it didn't exist / it wasn't a robot: the band falls silent
    stop(T0["h7"] + 0.02, T0["h7"] + 0.55)
    # the man was already dead
    a, b = T0["h10"], T0["h11"]
    stop(a - 0.10, a + 0.01)
    tone(HAR, TREM, "C5 F#5", a + 0.02, b - a - 0.05, 46)
    tone(MEL, CEL, "G5 F#5 C5", a + 0.25, 0.9, 60, 0.34)
    RHY.note(CBASS, 24 + 12, a + 0.02, b - a, 84)
    # the lamps go out one by one
    for k, w in enumerate(("none", "them", "told", "biggest")):
        t = wt("h11", w) if w != "none" else wt("h11", "none")
        boom(t, 62 + 9 * k, ("C2", "B1", "Bb1", "A1")[k], cym=False)
        tone(HAR, STR, ("C4 Eb4 G4", "B3 Eb4 G4", "Bb3 Eb4 G4", "A3 Eb4 F#4")[k], t, 0.75, 56 + 5 * k)
    a, b = T0["h12"], T0["h13"]
    boom(a + 0.01, 104, "C2")
    m = 10
    for k in range(m):                                                        # it climbs until the ladder appears
        t = a + (b - a) * k / m
        for o in (0, 12):
            HAR.note(TREM, (48, 51, 54, 55, 58, 60, 63, 66, 67, 71)[k] + o, t, (b - a) / m * 1.6, 44 + 5 * k)
        for j in range(4):
            RHY.drum(ORCK, 38, t + (b - a) / m * j / 4, 18 + 5.5 * k)
    stop(b - 0.12, b - 0.01)


def intro():
    a, b = T0["h13"], T0["l1"]
    n = bars(a, b, 124)
    s = Sec(a, b, n, 4, 0.64)
    boom(a, 110)
    hit(a)
    main_theme(s, 0, n, 1.0, ans=True)
    pads(s, HAR, STR, ["Cm6", "G7"], n - 2, 46, 58, 74)


# ------------------------------------------------------------------ Lustig: a musette waltz with sly fingers
W_M = {0: "E5/1.5 D#5/.5 E5/1", 1: "C5/2 A4/1", 2: "D5/1.5 C#5/.5 D5/1", 3: "B4/2 G#4/1", 4: "C5/.5 B4/.5 A4/.5 C5/.5 E5/.5 A5/.5", 5: "G#5/1 F5/1 D5/1", 6: "C5/.5 D5/.5 E5/.5 D5/.5 C5/.5 B4/.5", 7: "A4/2 r/1"}
W_C = ["Am", "Am", "Dm", "E7", "Am", "E7", "E7", "Am"]


def waltz(s, i, c, v=1.0, drum=True):
    x = voice(c, 57, 72, 3)
    s.nt(RHY, BASS, i, 0, 0.9, base(c), 86 * v)
    for k in (1, 2):
        s.chord(HAR, NYLON, i, k, 0.6, x, 66 * v, 0.008)
        s.chord(HAR, ACC, i, k, 0.35, x, 36 * v)
        if drum:
            s.dr(BRUK, i, k, 40, 46 * v)
    if drum:
        s.dr(BRUK, i, 0, 36, 54 * v)


def lustig():
    a, b = T0["l1"], T0["l5"]
    n = bars(a, b, 164, 3)
    s = Sec(a, b, n, 3, 0.5, 0.006)
    for i in range(n):
        waltz(s, i, W_C[i % 8])
        s.line(MEL, ACC, i, W_M[i % 8], 78)
    # the idea: only fingers and bass
    a, b = T0["l5"], T0["l9"]
    n = bars(a, b, 116)
    s = Sec(a, b, n, 4, 0.62, 0.005)
    form = (["Am", "E7", "Am", "Dm", "E7"] * 2)[:n - 1] + ["E7"]
    tone(MEL, GLOCK, "E5 G#5 B5 E6", wt("l5", "idea"), 0.8, 58, 0.06)
    walk(s, form, 0, 84)
    stabs(s, HAR, PIZZ, form, 0, 60, 57, 74)
    for i in range(n):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
        s.line(MEL, CLAR, i, ("r/1 A4/.5 C5/.5 B4/.5 G#4/.5 A4/1", "r/.5 G#4/.5 B4/.5 D5/.5 C5/1 B4/1", "r/1 E5/.5 D#5/.5 E5/.5 C5/.5 A4/1", "F5/.5 E5/.5 D5/.5 A4/.5 F4/2")[i % 4], 66, leg=0.85)
    t = T0["l8"]
    stop(t - 0.10, t + 0.25)
    # seven thousand tons, not a word, he pays, he is ashamed: the waltz again
    a, b = T0["l9"], T0["l14"]
    n = bars(a, b, 168, 3)
    s = Sec(a, b, n, 3, 0.5, 0.006)
    for i in range(n):
        waltz(s, i, W_C[i % 8], 1.05)
        s.line(MEL, ACC, i, W_M[i % 8], 78)
        if i % 8 >= 4:
            s.line(MEL, FID, i, W_M[i % 8], 48)
    stop(wt("l13", "embarrassed", end=True) - 0.05, wt("l13", "police", end=True) - 0.45)
    tone(MEL, BSN, "E3 D#3 D3 C#3", wt("l13", "embarrassed", end=True) - 0.02, 0.2, 78, 0.16)
    # again: the same bars a tone higher and faster
    a, b = T0["l14"], T0["l15"]
    s = Sec(a, b, 3, 3, 0.5, 0.005)
    for i, c in enumerate(("Bm", "F#7", "Bm")):
        waltz(s, i, c, 1.15)
        s.line(MEL, ACC, i, ("F#5/1.5 E#5/.5 F#5/1".replace("E#5", "F5"), "D5/.5 C#5/.5 A#4/.5 C#5/.5 E5/.5 F#5/.5", "B4/1 F#5/1 B5/1")[i], 84)
    # Capone: a slow stride with muted trumpet
    a, b = T0["l15"], T0["l19"]
    n = bars(a, b, 108)
    s = Sec(a, b, n, 4, 0.64, 0.006)
    form = (["Dm", "Gm7", "A7", "Dm", "Bb7", "A7", "Dm"] * 2)[:n - 1] + ["A7"]
    L = ["r/1 A4/.5 D5/.5 F5/1 E5/.5 D5/.5", "Bb4/1.5 D5/.5 C5/.5 Bb4/.5 r/1", "C#5/.5 E5/.5 G5/1 F5/.5 E5/.5 C#5/1", "D5/1 A4/1 r/2", "r/1 F5/.5 Ab5/.5 F5/.5 D5/.5 Bb4/1", "A4/.5 C#5/.5 E5/.5 G5/.5 F5/.5 E5/.5 C#5/1", "D5/2 r/2"]
    walk(s, form, 0, 88)
    brushes(s, 0, n, 54, True, 0.7)
    stabs(s, HAR, PIANO, form, 0, 56, 55, 72)
    for i in range(n):
        s.line(MEL, MTRPT, i, L[i % 7], 74, leg=0.9)
    t = T0["l17"]
    stop(t + 0.02, wt("l17", "deal") - 0.1)
    # the plan, and the step up
    a = T0["l19"]
    tone(HAR, BRASS, "D4 F4 A4 D5", a, 0.3, 84)
    tone(MEL, GLOCK, "D6 F6 A6 D7", wt("l19", "plan"), 0.7, 58, 0.06)
    ladder("l20", "d1", 2)
    stop(a + 0.35, wt("l19", "plan") - 0.05)


def ladder(x0, x1, start, ans=True, bpm=122, lvl=0.95, end="G7"):
    a, b = T0[x0], T0[x1]
    n = bars(a, b, bpm)
    s = Sec(a, b, n, 4, 0.64)
    hit(a, v=96, d=0.25)
    main_theme(s, 0, n, lvl, start=start, ans=ans)
    return s


# ------------------------------------------------------------------ Demara: a military march in the wrong hands
MA = ["G4/.75 G4/.25 C5/1 E5/1 D5/.5 C5/.5", "A4/.75 A4/.25 D5/1 F5/1 E5/.5 D5/.5", "B4/.5 C5/.5 D5/.5 E5/.5 F5/.5 D5/.5 B4/.5 G4/.5", "E5/1 C5/1 G4/2"]
MC = ["C", "Dm", "G7", "C"]


def march(s, i, c, v=1.0, snare=True):
    s.nt(RHY, TUBA, i, 0, 0.7, base(c), 88 * v)
    s.nt(RHY, TUBA, i, 2, 0.7, base(c) + 7 if base(c) < 40 else base(c) - 5, 80 * v)
    x = voice(c, 57, 73, 3)
    for k in (1, 3):
        s.chord(HAR, HORN, i, k, 0.35, x, 54 * v)
        s.chord(HAR, PIZZ, i, k, 0.35, x, 58 * v)
    if snare:
        for q, w in ((0, 50), (0.5, 34), (0.75, 38), (1, 58), (2, 46), (2.5, 34), (2.75, 38), (3, 58), (3.25, 36), (3.5, 42), (3.75, 46)):
            s.dr(ORCK, i, q, 38, w * v)
        s.dr(ORCK, i, 0, 36, 60 * v)


def demara():
    a, b = T0["d1"], T0["d3"]
    n = bars(a, b, 116)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        march(s, i, ("Cm", "Fm", "G7")[i % 3], 0.95)
        s.line(MEL, TRBN, i, ("C4/.75 C4/.25 Eb4/1 G4/2", "Ab4/1 F4/1 C4/2", "D4/.5 F4/.5 Ab4/.5 B4/.5 G4/2")[i % 3], 74)
    # some of them need surgery: a clock
    a, b = T0["d3"], T0["d5"]
    n = bars(a, b, 120)
    s = Sec(a, b, n, 4, 0.5, 0.003)
    for i in range(n):
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, (60, 67, 63, 67)[k % 4], 50 + 4 * i)
            s.dr(STDK, i, k * 0.5, 76 if k % 2 == 0 else 77, 34)
        s.chord(HAR, TREM, i, 0, 4, [N("C4"), N("Eb4"), N("Ab4")] if i % 2 else [N("C4"), N("Eb4"), N("G4")], 38 + 4 * i)
        s.nt(RHY, CBASS, i, 0, 3.8, 36, 70)
    # small problem: the bassoon trips
    a, b = T0["d5"], T0["d8"]
    n = bars(a, b, 118)
    s = Sec(a, b, n, 4, 0.56, 0.005)
    form = (["C", "Am", "Dm", "G7"] * 2)[:n - 1] + ["G7"]
    for i, c in enumerate(form):
        s.nt(RHY, BASS, i, 0, 0.6, base(c), 82)
        s.nt(RHY, BASS, i, 2, 0.6, base(c) + 7 if base(c) < 42 else base(c) - 5, 72)
        s.chord(HAR, PIZZ, i, 1, 0.4, voice(c, 57, 72, 3), 60)
        s.chord(HAR, PIZZ, i, 3, 0.4, voice(c, 57, 72, 3), 60)
        s.snap(i, 1, 0.7)
        s.snap(i, 3, 0.7)
        s.line(MEL, BSN, i, ("G3/.5 F#3/.5 G3/.5 C4/.5 E4/1 r/1", "E4/.5 D#4/.5 E4/.5 C4/.5 A3/1 r/1", "F4/.5 E4/.5 D4/.5 A3/.5 F3/1 r/1", "G3/.5 B3/.5 D4/.5 F4/.5 E4/.5 D4/.5 B3/1")[i % 4], 84, leg=0.75)
    # he reads as fast as he can: an accelerando in xylophone sixteenths
    a, b = T0["d8"], T0["d10"]
    t, k, L = a, 0, (60, 64, 67, 72, 62, 65, 69, 74, 64, 67, 71, 76, 65, 69, 72, 77)
    step = 0.27
    while t < b - 0.06:
        p = L[(k // 1) % 16] + (12 if t > T0["d9"] else 0)
        MEL.note(XYL, p, t, 0.10, 62 + 14 * (t - a) / (b - a))
        HAR.note(PIZZ, p - 12, t, 0.12, 56)
        if k % 4 == 0:
            RHY.note(BASS, (36, 38, 40, 41)[(k // 4) % 4], t, 0.18, 80)
        t += step
        step = max(0.085, step * 0.965)
        k += 1
    # he operates: serious pulse, then hope
    a, b = T0["d10"], T0["d14"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    form = (["Am", "F", "C", "G"] * 2)[:n - 1] + ["C"]
    for i, c in enumerate(form):
        g = 0.8 + 0.25 * i / n
        x = voice(c, 53, 72, 3)
        for k in range(8):
            s.nt(HAR, STR, i, k * 0.5, 0.42, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 66 * g)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 82 * g)
        s.dr(ORCK, i, 0, 36, 66 * g)
        s.dr(ORCK, i, 2, 36, 54 * g)
        s.line(MEL, HORN, i, ("E4/1.5 A4/.5 C5/2", "A4/1.5 C5/.5 F5/2", "E5/1.5 D5/.5 C5/2", "D5/1 B4/1 G4/2", )[i % 4] if i < n - 1 else "E5/1 G5/3", 72 * g)
    # the newspapers: full march
    a, b = T0["d14"], T0["d18"]
    n = bars(a, b, 122)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    hit(a, v=92)
    for i in range(n):
        c = MC[i % 4] if i < n - 1 else "G7"
        march(s, i, c, 1.0)
        s.line(MEL, (TPT, FLUTE)[(i // 4) % 2], i, MA[i % 4], 76, leg=0.85)
        if (i // 4) % 2:
            s.line(MEL, CLAR, i, MA[i % 4], 62, leg=0.85)
    t = wt("d15", "found")
    # rascality: he only smiles
    a, b = T0["d18"], T0["d19"]
    s = Sec(a, b, 3, 4, 0.62, 0.006)
    walk(s, ["C", "A7", "Dm"], 0, 78)
    for i in range(3):
        s.snap(i, 1, 1.0)
        s.snap(i, 3, 1.0)
    s.line(MEL, CLAR, 0, "r/1 G4/.5 A4/.5 C5/.5 Eb5/.5 E5/1", 64)
    stop(wt("d18", "rascality") - 0.12, wt("d18", "rascality", end=True) + 0.10)
    tone(HAR, HARPSI, "C4 E4 A4 D5", b - 0.42, 0.3, 74)
    ladder("d19", "m1", 6, False)


# ------------------------------------------------------------------ MacGregor: a sea shanty that ends in the rain
SH_C = ["Dm", "C", "Dm", "Am", "Dm", "C", "Am", "Dm"]
SH_M = ["D5/1 D5/.5 D5/.5 D5/.5 A4/.5 F4/.5 D4/.5", "C5/1 C5/.5 C5/.5 C5/.5 G4/.5 E4/.5 C4/.5", "D5/1 D5/.5 D5/.5 D5/.5 E5/.5 F5/.5 D5/.5", "C5/.5 A4/.5 G4/.5 E4/.5 D4/1 r/1",
        "F5/1 F5/.5 E5/.5 D5/.5 E5/.5 F5/.5 D5/.5", "E5/1 E5/.5 D5/.5 C5/.5 D5/.5 E5/.5 C5/.5", "A4/.5 B4/.5 C5/.5 A4/.5 G4/.5 E4/.5 G4/.5 A4/.5", "D5/1 D5/1 r/2"]


def shanty(s, i, c, v=1.0, prog=FID, dr=True, mel=True, k0=0):
    r = base(c)
    for k in range(4):
        s.nt(RHY, BASS, i, k, 0.7, r if k % 2 == 0 else (r + 7 if r < 42 else r - 5), (88 if k == 0 else 72) * v)
        s.chord(HAR, BANJO, i, k + 0.5, 0.3, voice(c, 55, 72, 3), 54 * v, 0.006)
        s.chord(HAR, 25, i, k + 0.5, 0.3, voice(c, 50, 67, 3), 58 * v, 0.006)
        if dr:
            s.dr(STDK, i, k, 36 if k % 2 == 0 else 45, (76 if k % 2 == 0 else 50) * v)
            s.dr(STDK, i, k + 0.5, 54, 40 * v)
    if mel:
        s.line(MEL, prog, i, SH_M[(i + k0) % 8], 78 * v, leg=0.9)
        s.line(MEL, ACC, i, SH_M[(i + k0) % 8], 46 * v, -1, leg=0.9)


def macgregor():
    a, b = T0["m1"], T0["m4"]
    n = bars(a, b, 128)
    s = Sec(a, b, n, 4, 0.5, 0.005)
    for i in range(n):
        shanty(s, i, SH_C[i % 8], 0.95)
    t = wt("m3", "prince")
    tone(MEL, TPT, "D5 F5 A5 D6", t - 0.05, 0.5, 78, 0.08)
    # paradise: steel drums, a bright major
    a, b = T0["m4"], T0["m8"]
    n = bars(a, b, 118)
    s = Sec(a, b, n, 4, 0.56, 0.005)
    for i in range(n):
        c = ("F", "Bb", "C7", "F")[i % 4] if i < n - 1 else "C7"
        for bt, d, k in ((0, .7, 0), (1.5, .4, 7), (2, .4, 7), (3, .4, 12), (3.5, .4, 7)):
            p = base(c, 6) + k
            s.nt(RHY, FBASS, i, bt, d, p if p < 50 else p - 12, 88)
        x = voice(c, 58, 74, 3)
        for k in range(4):
            s.chord(HAR, MUTEG, i, k + 0.5, 0.22, x, 70)
            s.dr(STDK, i, k + 0.5, 82, 62)
            s.dr(STDK, i, k, 82, 46)
        s.dr(STDK, i, 0, 36, 82)
        s.dr(STDK, i, 2, 36, 76)
        for q, p in ((0, 64), (1.5, 63), (2, 64), (3, 63), (3.5, 63)):
            s.dr(STDK, i, q, p, 52)
        s.line(MEL, STEEL, i, ("C5/.5 F5/.5 A5/1 G5/.5 F5/.5 C5/1", "D5/.5 F5/.5 Bb5/1 A5/.5 F5/.5 D5/1", "E5/.5 G5/.5 Bb5/.5 G5/.5 E5/1 C5/1", "F5/1 A5/.5 C6/.5 F5/1 r/1")[i % 4], 78, leg=0.9)
        s.line(MEL, FLUTE, i, ("C5/.5 F5/.5 A5/1 G5/.5 F5/.5 C5/1", "D5/.5 F5/.5 Bb5/1 A5/.5 F5/.5 D5/1", "E5/.5 G5/.5 Bb5/.5 G5/.5 E5/1 C5/1", "F5/1 A5/.5 C6/.5 F5/1 r/1")[i % 4], 46, leg=0.9)
    # flag, banknotes, guidebook, land: the shanty at full sail
    a, b = T0["m8"], T0["m15"]
    n = bars(a, b, 132)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    hit(a, ("D2", "D3"), 88, ("D4", "F4", "A4", "D5"), 0.25)
    for i in range(n):
        shanty(s, i, SH_C[(i + 4) % 8], 1.05, FID if i < n - 3 else TPT, k0=4)
        if i % 2 == 0:
            s.dr(ORCK, i, 0, 49, 44, 1.0)
    # an empty beach: the tune is left alone, very slow
    a = T0["m15"]
    stop(a - 0.10, a + 0.10)
    b = T0["m19"]
    tone(HAR, TREM, "D5 A5", a + 0.1, T0["m16"] - a, 32)
    tone(HAR, STR, "D3 A3 F4", a + 0.1, wt("m16", "jungle") - a, 44)
    tone(HAR, STR, "Bb2 F3 D4", wt("m16", "jungle"), T0["m18"] - wt("m16", "jungle"), 48)
    tone(HAR, STR, "A2 E3 C4", T0["m18"], b - T0["m18"] - 0.1, 46)
    q = (b - a - 0.6) / 16
    for k, (p, d) in enumerate((("D5", 2), ("D5", 1), ("A4", 1), ("F4", 2), ("D4", 2), ("C5", 2), ("A4", 1), ("G4", 1), ("E4", 2), ("D4", 2))):
        o = (0, 2, 3, 4, 6, 8, 10, 11, 12, 14)[k]
        MEL.note(PIANO, N(p), a + 0.5 + o * q, d * q * 1.2, 52)
        MEL.note(CELLO, N(p) - 12, a + 0.5 + o * q, d * q * 1.05, 38)
    # some survivors defended him: a sly walk; and he tried it again
    a, b = T0["m19"], T0["m22"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.62, 0.005)
    form = (["Dm", "Dm", "Gm7", "A7", "Dm", "A7"] * 2)[:n - 1] + ["A7"]
    walk(s, form, 0, 80)
    stabs(s, HAR, PIZZ, form, 0, 58, 56, 73)
    for i in range(n):
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.line(MEL, CLAR, i, ("r/1 D4/.5 F4/.5 E4/.5 C#4/.5 D4/1", "r/1 A4/.5 F4/.5 G4/.5 E4/.5 F4/1", "r/.5 Bb4/.5 D5/.5 Bb4/.5 G4/1 r/1", "A4/.5 G4/.5 E4/.5 C#4/.5 A3/1 r/1")[i % 4], 64, leg=0.8)
    t = wt("m21", "tried")
    tone(MEL, ACC, "D5 D5 A4 F4 D4", t, 0.14, 84, 0.15)
    ladder("m22", "t1", 4, True)


# ------------------------------------------------------------------ the Turk: a clockwork minuet for harpsichord and music box
MI_C = ["Gm", "D7", "Gm", "Cm", "F7", "Bb", "D7", "Gm"]
MI_M = ["G5/1 D5/.5 Eb5/.5 D5/1", "F#5/1 A5/.5 G5/.5 F#5/1", "Bb5/1 A5/.5 G5/.5 D5/1", "Eb5/.5 F5/.5 G5/1 Eb5/1", "A5/.5 G5/.5 F5/.5 Eb5/.5 D5/.5 C5/.5", "D5/1 F5/1 Bb5/1", "A5/.5 G5/.5 F#5/.5 E5/.5 D5/.5 C5/.5", "Bb4/1 G4/2"]


def minuet(s, i, c, v=1.0, mel=(HARPSI, MBOX), tick=True, k0=0):
    x = voice(c, 55, 71, 3)
    s.nt(RHY, BSN, i, 0, 0.8, base(c) + 12, 66 * v)
    s.nt(RHY, CBASS, i, 0, 0.9, base(c), 66 * v)
    for k in (1, 2):
        s.chord(HAR, HARPSI, i, k, 0.5, x, 62 * v, 0.006)
        s.nt(RHY, PIZZ, i, k, 0.4, base(c) + 12 + (7 if k == 2 else 0), 58 * v)
    if tick:
        for k in range(6):
            s.dr(STDK, i, k * 0.5, 76 if k == 0 else 77, (44 if k % 2 == 0 else 26) * v)
    for p, w in zip(mel, (76, 58)):
        s.line(MEL, p, i, MI_M[(i + k0) % 8], w * v, leg=0.85)


def turk():
    a, b = T0["t1"], T0["t6"]
    n = bars(a, b, 126, 3)
    s = Sec(a, b, n, 3, 0.5, 0.004)
    for i in range(n):
        minuet(s, i, MI_C[i % 8], 0.9 if i < 8 else 1.0)
    stop(wt("t3", "nothing") - 0.12, wt("t3", "gears", end=True) + 0.02)
    # it tours the world: grand
    a, b = T0["t6"], T0["t9"]
    n = bars(a, b, 138, 3)
    s = Sec(a, b, n, 3, 0.5, 0.004)
    hit(a, ("G1", "G2"), 80, ("G3", "Bb3", "D4", "G4"), 0.3)
    for i in range(n):
        minuet(s, i, MI_C[i % 8], 1.05, (FLUTE, HARPSI))
        s.chord(HAR, STR, i, 0, 3, voice(MI_C[i % 8], 55, 74, 3), 48)
        s.dr(ORCK, i, 0, 36, 60)
    t = wt("t8", "cheated")
    stop(t - 0.08, t + 0.5)
    # three times: each time a step up, then the board flies
    for k, (x, y) in enumerate((("t9", "t10"), ("t10", "t11"), ("t11", "t12"))):
        a, b = T0[x], T0[y]
        n = bars(a, b, 132, 3)
        s = Sec(a, b, n, 3, 0.5, 0.003)
        for i in range(n):
            c = (("Gm", "D7"), ("Am", "E7"), ("Bm", "F#7"))[k][i % 2]
            for q in range(6):
                s.nt(HAR, PIZZ, i, q * 0.5, 0.25, voice(c, 57, 75, 3)[(0, 1, 2, 1, 2, 1)[q]], 60 + 7 * k)
            s.nt(RHY, BSN, i, 0, 0.6, base(c) + 12, 80)
            s.nt(RHY, CBASS, i, 0, 0.9, base(c), 80)
            s.dr(STDK, i, 0, 76, 48)
            s.line(MEL, HARPSI, i, (("D5/.5 G5/.5 Bb5/1 A5/1", "F#5/.5 A5/.5 D6/2"), ("E5/.5 A5/.5 C6/1 B5/1", "G#5/.5 B5/.5 E6/2"), ("F#5/.5 B5/.5 D6/1 C#6/1", "A#5/.5 C#6/.5 F#6/2"))[k][i % 2], 78 + 4 * k)
    t = wt("t11", "swept") - 0.03
    boom(t, 96, "F#1")
    stop(t + 0.35, T0["t12"])
    # so how did it work? sneaking
    a, b = T0["t12"], T0["t15"]
    n = bars(a, b, 108)
    s = Sec(a, b, n, 4, 0.60, 0.005)
    form = (["Gm", "Cm", "D7", "Gm", "Eb7", "D7"] * 2)[:n - 1] + ["D7"]
    walk(s, form, 0, 82)
    stabs(s, HAR, PIZZ, form, 0, 60, 55, 73)
    for i in range(n):
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.line(MEL, (BSN, CLAR)[i % 2], i, ("r/1 G3/.5 Bb3/.5 A3/.5 F#3/.5 G3/1", "r/.5 Eb5/.5 D5/.5 C5/.5 G4/1 r/1", "D4/.5 C4/.5 A3/.5 F#3/.5 D3/1 r/1", "r/1 D5/.5 C#5/.5 D5/.5 Bb4/.5 G4/1")[i % 4], 72, leg=0.8)
    t = wt("t14", "just") - 0.05
    stop(t, wt("t14", "guy"))
    ladder("t15", "p1", 0, True)


# ------------------------------------------------------------------ Ponzi: Boston ragtime that runs out of money
RG_C = ["C", "C", "G7", "C", "F", "C", "D7", "G7"]
RG_M = ["E5/.5 G5/.25 E5/.5 G5/.25 E5/.5 C5/.5 D5/.5 E5/1", "G5/.5 A5/.25 G5/.5 E5/.25 C5/.5 E5/.5 G5/1.5", "F5/.5 A5/.25 F5/.5 D5/.25 B4/.5 D5/.5 F5/.5 D5/1", "E5/.5 C5/.5 G4/.5 E5/.5 C5/2",
        "A5/.5 C6/.25 A5/.5 F5/.25 A5/.5 C6/.5 A5/1.5", "G5/.5 E5/.25 G5/.5 E5/.25 C5/.5 G4/.5 E5/1.5", "F#5/.5 A5/.25 F#5/.5 D5/.25 F#5/.5 A5/.5 D6/1.5", "B5/.5 G5/.5 F5/.5 D5/.5 B4/.5 A4/.5 G4/1"]


def rag(s, i, c, v=1.0, mel=PIANO, k0=0, drum=True):
    r = base(c)
    x = voice(c, 55, 71, 3)
    for k in (0, 2):
        p = r if k == 0 else (r + 7 if r < 42 else r - 5)
        s.nt(RHY, TUBA, i, k, 0.7, p, 80 * v)
        s.nt(RHY, PIANO, i, k, 0.6, p + 12, 66 * v)
        s.chord(HAR, PIANO, i, k + 1, 0.4, x, 62 * v)
        s.chord(HAR, BANJO, i, k + 1, 0.3, x, 50 * v, 0.006)
        if drum:
            s.dr(BRUK, i, k, 36, 60 * v)
            s.dr(BRUK, i, k + 1, 38, 50 * v)
            s.dr(STDK, i, k + 1, 76, 34 * v)
    if mel is not None:
        s.line(MEL, mel, i, RG_M[(i + k0) % 8], 80 * v, leg=0.85)


def ponzi():
    a, b = T0["p1"], T0["p7"]
    n = bars(a, b, 126)
    s = Sec(a, b, n, 4, 0.54, 0.004)
    for i in range(n):
        rag(s, i, RG_C[i % 8], 0.95 + 0.01 * i)
        if i % 8 >= 4:
            s.line(MEL, CLAR, i, RG_M[i % 8], 56, leg=0.7)
    t = wt("p2", "fifty")
    tone(MEL, GLOCK, "C6 E6 G6 C7", t, 0.7, 60, 0.06)
    # the newspaper does the math: the rag slows down and turns to minor
    a, b = T0["p7"], T0["p10"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Am", "E7", "F", "E7")[i % 4]
        x = voice(c, 55, 72, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, x[(0, 1, 2, 1, 0, 1, 2, 1)[k]], 56 + 3 * i)
            s.dr(STDK, i, k * 0.5, 76 if k % 2 == 0 else 77, 30)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 80)
        s.line(MEL, CLAR, i, ("A4/.5 C5/.5 E5/1 D5/.5 C5/.5 B4/1", "G#4/.5 B4/.5 D5/1 C5/.5 B4/.5 r/1", "A4/.5 C5/.5 F5/1 E5/.5 C5/.5 A4/1", "B4/1 G#4/1 E4/2")[i % 4], 66, leg=0.85)
    boom(wt("p8", "hundred"), 92, "A1")
    t = wt("p9", "twenty")
    stop(t - 0.10, t + 0.32)
    # from the next person in line
    a, b = T0["p10"], T0["p12"]
    s = Sec(a, b, 2, 4, 0.5, 0.004)
    tone(HAR, TREM, "A4 C5 E5", a, T0["p11"] - a - 0.12, 44)
    stop(T0["p11"] - 0.12, T0["p11"])
    rag(s, 1, "C", 1.05, PIANO, 0)
    # it is all over: the piano out of tune, alone
    a, b = T0["p12"], T0["p13"]
    s = Sec(a, b, 2, 4, 0.56, 0.012)
    s.line(MEL, 3, 0, "E5/.5 G5/.25 E5/.5 G5/.25 E5/.5 C5/.5 D5/.5 Eb5/1", 66)
    s.line(MEL, 3, 1, "D5/.5 B4/.5 G4/1 r/2", 58)
    s.nt(RHY, 3, 0, 0, 1.8, "C3", 58)
    s.nt(RHY, 3, 0, 2, 1.8, "A2", 54)
    s.nt(RHY, 3, 1, 0, 1.8, "G2", 54)
    a, b = T0["p13"], T0["p14"]
    s = Sec(a, b, 2, 4, 0.54, 0.004)
    for i in range(2):
        rag(s, i, ("D7", "G7")[i], 1.0, PIANO, 6)
    ladder("p14", "o1", 2, True)


# ------------------------------------------------------------------ the Moon hoax: town music, then a dreamland waltz
MO_C = ["F", "Dm", "Gm", "C7", "F", "Bb", "C7", "F"]
MO_M = ["C5/1 F5/1 A5/1", "D5/1 F5/1 A5/1", "Bb5/2 A5/.5 G5/.5", "E5/1 G5/1 C6/1", "A5/1.5 G5/.5 F5/1", "D5/1 F5/1 Bb5/1", "G5/1.5 A5/.5 E5/1", "F5/3"]


def moon():
    a, b = T0["o1"], T0["o3"]
    n = bars(a, b, 128)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("G", "D7", "G")[i % 3]
        march(s, i, c, 0.85)
        s.line(MEL, 72, i, ("G5/.5 A5/.5 B5/.5 G5/.5 D5/.5 G5/.5 B5/1", "A5/.5 B5/.5 C6/.5 A5/.5 F#5/.5 D5/.5 A5/1", "G5/.5 B5/.5 D6/1 G5/2")[i % 3], 66, leg=0.8)
    # telescope, forests, goats, beavers, bat people
    a, b = T0["o3"], T0["o8"]
    n = bars(a, b, 126, 3)
    s = Sec(a, b, n, 3, 0.5, 0.007)
    for i in range(n):
        c = MO_C[i % 8]
        s.chord(HAR, (STR, CHOIR)[i >= 6], i, 0, 3, voice(c, 53, 72, 3), 46 if i < 6 else 52)
        s.nt(RHY, BASS, i, 0, 1, base(c), 66)
        for k in range(6):
            s.nt(HAR, HARP, i, k * 0.5, 0.9, voice(c, 60, 79, 3)[(0, 1, 2, 1, 2, 1)[k]], 56)
        for k in (1, 2):
            s.dr(STDK, i, k, 81, 26)
        s.line(MEL, CEL, i, MO_M[i % 8], 74)
        s.line(MEL, VOX, i, MO_M[i % 8], 44)
        if T0["o7"] - 0.1 < s.t(i):                                            # the beavers walk in
            s.line(MEL, BSN, i, ("F3/1 r/.5 F3/.5 A3/1", "D3/1 r/.5 D3/.5 F3/1")[i % 2], 70, leg=0.7)
    a, b = T0["o8"], T0["o9"]
    t = wt("o8", "people")
    tone(HAR, CHOIR, "F4 A4 C5", a, t - a - 0.1, 50)
    for k in range(9):
        RHY.drum(ORCK, 38, a + (t - a - 0.12) * k / 9, 24 + 5 * k)
    stop(t - 0.10, t)
    boom(t, 92, "Db2")
    tone(HAR, CHOIR, "Db4 F4 Ab4 C5 F5", t, b - t - 0.05, 66)
    tone(HAR, STR, "Db3 Ab3 F4", t, b - t - 0.05, 60)
    tone(MEL, HARP, "Db4 F4 Ab4 C5 F5 Ab5 C6", t, 1.6, 70, 0.05)
    # the city goes crazy
    a, b = T0["o9"], T0["o12"]
    n = bars(a, b, 134)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("G", "C", "D7", "G", "Em", "Am", "D7", "G")[i % 8] if i < n - 1 else "D7"
        march(s, i, c, 0.98)
        s.line(MEL, (TPT, 72)[i % 4 >= 2], i, ("D5/.5 G5/.5 B5/.5 G5/.5 D6/1 B5/1", "C6/.5 B5/.5 A5/.5 G5/.5 E5/1 G5/1", "F#5/.5 A5/.5 C6/.5 A5/.5 F#5/.5 D5/.5 A5/1", "G5/1 B5/1 G5/2")[i % 4], 74, leg=0.8)
    t = wt("o11", "burned")
    boom(t, 92, "D2")
    t = T0["o12"]
    stop(t - 0.10, t + 0.02)
    tone(MEL, TRBN, "D4 C#4 C4 B3", t + 0.10, 0.16, 76, 0.20)
    stop(T0["o13"] - 0.18, T0["o13"])
    # the astronomer, far away in the south
    a, b = T0["o13"], T0["o15"]
    n = bars(a, b, 112, 3)
    s = Sec(a, b, n, 3, 0.5, 0.007)
    for i in range(n):
        c = MO_C[i % 8]
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 68)
        for k in (1, 2):
            s.chord(HAR, NYLON, i, k, 0.6, voice(c, 57, 73, 3), 60, 0.01)
        s.line(MEL, FLUTE, i, MO_M[i % 8], 66)
    t = wt("o14", "laughed")
    tone(MEL, BSN, "C4 A3 C4 A3 F3", t, 0.12, 74, 0.13)
    ladder("o15", "s1", 4, True)


# ------------------------------------------------------------------ spaghetti: very serious television, then a tarantella
TA_C = ["Am", "Am", "E7", "Am", "Dm", "Am", "E7", "Am"]
TA_M = ["E5/.333 F5/.333 E5/.334 D#5/.333 E5/.333 A5/.334", "C6/.333 B5/.333 A5/.334 E5/1", "D5/.333 E5/.333 D5/.334 C5/.333 B4/.333 G#4/.334", "A4/.333 C5/.333 E5/.334 A5/1",
        "F5/.333 G5/.333 F5/.334 E5/.333 F5/.333 A5/.334", "E5/.333 F5/.333 E5/.334 C5/1", "B4/.333 D5/.333 G#5/.334 B5/.333 A5/.333 G#5/.334", "A5/1 A4/1"]


def taran(s, i, c, v=1.0, k0=0):
    s.nt(RHY, BASS, i, 0, 0.6, base(c), 86 * v)
    s.nt(RHY, BASS, i, 1, 0.6, base(c) + 7 if base(c) < 42 else base(c) - 5, 74 * v)
    x = voice(c, 55, 72, 3)
    for k in (0.333, 0.667, 1.333, 1.667):
        s.chord(HAR, NYLON, i, k, 0.25, x, 54 * v, 0.005)
    for k in range(6):
        s.dr(STDK, i, k / 3, 54, (56 if k % 3 == 0 else 34) * v)
    s.line(MEL, 25, i, TA_M[(i + k0) % 8], 74 * v)
    s.line(MEL, ACC, i, TA_M[(i + k0) % 8], 54 * v)
    s.line(MEL, NYLON, i, TA_M[(i + k0) % 8], 62 * v, -1)


def spaghetti():
    a, b = T0["s1"], T0["s2"]
    s = Sec(a, b, 2, 4, 0.5, 0.004)                                           # a pompous little opening for a serious programme
    for i in range(2):
        c = ("C", "G7")[i]
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 74, 4), 56)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 76)
        s.nt(RHY, TIMP, i, 0, 0.8, (48, 43)[i], 74)
        s.nt(RHY, TIMP, i, 2, 0.8, (48, 43)[i], 60)
        s.line(MEL, TPT, i, ("G4/1 C5/.75 D5/.25 E5/1 G5/1", "F5/.75 E5/.25 D5/1 G5/2")[i], 72)
        s.line(MEL, HORN, i, ("E4/1 G4/.75 B4/.25 C5/1 E5/1", "D5/.75 C5/.25 B4/1 B4/2")[i], 60)
    a, b = T0["s2"], T0["s6"]
    n = bars(a, b, 116, 2)
    s = Sec(a, b, n, 2, 0.5, 0.004)
    for i in range(n):
        taran(s, i, TA_C[i % 8], 0.95)
    t = T0["s5"]
    stop(t - 0.06, t + 0.10)
    a, b = T0["s6"], T0["s8"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.60, 0.005)
    form = (["Am", "Dm", "E7", "Am"] * 2)[:n - 1] + ["E7"]
    walk(s, form, 0, 80)
    stabs(s, HAR, PIZZ, form, 0, 58, 56, 73)
    for i in range(n):
        s.snap(i, 1, 0.7)
        s.snap(i, 3, 0.7)
        s.line(MEL, CLAR, i, ("r/1 A4/.5 C5/.5 E5/.5 D#5/.5 E5/1", "F5/.5 E5/.5 D5/1 A4/1 r/1", "r/.5 G#4/.5 B4/.5 D5/.5 C5/.5 B4/.5 G#4/1")[i % 3], 64, leg=0.8)
    a, b = T0["s8"], T0["s12"]
    n = bars(a, b, 126, 2)
    s = Sec(a, b, n, 2, 0.5, 0.004)
    for i in range(n):
        taran(s, i, TA_C[i % 8], 1.05)
    t = wt("s11", "hope")
    stop(wt("s11", "sauce", end=True) + 0.02, t - 0.04)
    ladder("s12", "s13", 0, True)
    # forty-one years
    a, b = T0["s13"], T0["k1"]
    stop(a - 0.12, a + 0.02)
    t = wt("s13", "forty")
    tone(HAR, TREM, "G4 B4 D5", a + 0.02, t - a - 0.1, 44)
    boom(t, 104, "C2")
    tone(HAR, BRASS, "C4 Eb4 G4 C5", t, b - t - 0.2, 76)


# ------------------------------------------------------------------ Piltdown: stiff upper lip in 4/4, then the magnifying glass
def pilt():
    a, b = T0["k1"], T0["k3"]
    n = bars(a, b, 100)
    s = Sec(a, b, n, 4, 0.56, 0.006)
    form = (["Em", "Em", "Am", "B7"] * 2)[:n - 1] + ["B7"]
    for i, c in enumerate(form):
        x = voice(c, 52, 69, 3)
        for k in range(4):
            s.nt(RHY, PIZZ, i, k, 0.6, base(c) + (12, 19, 12, 19 if base(c) < 40 else 7)[k], 66)
            s.dr(STDK, i, k, 77 if k % 2 else 76, 30)
        s.chord(HAR, STR, i, 0, 4, x, 42)
        s.line(MEL, OBOE, i, ("E5/1.5 F#5/.5 G5/1 E5/1", "B4/1 D5/.5 C5/.5 B4/2", "C5/1 E5/1 A5/1 G5/1", "F#5/1.5 D#5/.5 B4/2")[i % 4], 68)
    # the missing link! rule, Edwardian pomp
    a, b = T0["k3"], T0["k7"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    hit(a, ("G1", "G2"), 100, ("G4", "B4", "D5", "G5"), 0.4)
    PM = ["D5/1.5 E5/.5 D5/1 B4/1", "C5/1.5 D5/.5 C5/1 A4/1", "B4/1 D5/1 G5/1.5 A5/.5", "F#5/1 E5/1 D5/2", "B5/1.5 A5/.5 G5/1 D5/1"]
    PC5 = ["G", "D7", "G", "D7", "G", "D7"]
    for i in range(n):
        c = PC5[i % 6] if i < n - 1 else "D7"
        march(s, i, c, 1.0)
        s.chord(HAR, STR, i, 0, 4, voice(c, 55, 74, 3), 50)
        s.line(MEL, TPT, i, PM[i % 5], 74)
        s.line(MEL, HORN, i, PM[i % 5], 62, -1)
    t = wt("k5", "completely")
    # a close look at the teeth
    a, b = T0["k7"], T0["k11"]
    stop(a - 0.12, a + 0.02)
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    form = (["Em", "C7", "Am", "B7"] * 2)[:n - 1] + ["B7"]
    for i, c in enumerate(form):
        x = voice(c, 55, 72, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, x[(0, 1, 2, 1, 0, 1, 2, 1)[k]], 54 + 2 * i)
            s.dr(STDK, i, k * 0.5, 76 if k % 2 == 0 else 77, 30)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 74)
        s.line(MEL, CLAR, i, ("r/1 E4/.5 G4/.5 F#4/.5 D#4/.5 E4/1", "r/1 G4/.5 Bb4/.5 A4/.5 F#4/.5 G4/1", "r/.5 C5/.5 E5/.5 C5/.5 A4/1 r/1", "B4/.5 A4/.5 F#4/.5 D#4/.5 B3/2")[i % 4], 66, leg=0.85)
    boom(T0["k8"], 72, "E2", cym=False)
    t = wt("k10", "orangutan")
    tone(MEL, TRBN, "E4 D#4 D4", t, 0.18, 74, 0.16)
    # who did it: the net closes
    a, b = T0["k11"], T0["k13"]
    t = wt("k11", "dawson")
    n = 12
    for k in range(n):
        q = a + (t - a - 0.12) * k / n
        HAR.note(TREM, (52, 55, 59, 64, 54, 57, 60, 66, 55, 59, 63, 67)[k], q, (t - a) / n * 1.7, 44 + 3 * k)
        RHY.note(CBASS, (40, 40, 40, 40, 42, 42, 42, 42, 35, 35, 35, 35)[k], q, (t - a) / n, 64 + 2 * k)
        RHY.drum(ORCK, 38, q, 24 + 3 * k)
        RHY.drum(ORCK, 38, q + (t - a) / n / 2, 20 + 3 * k)
    stop(t - 0.14, t - 0.02)
    boom(t, 100, "E2")
    tone(HAR, BRASS, "E4 G4 B4 E5", t, 0.8, 80)
    a = T0["k12"]
    tone(HAR, STR, "E3 B3 G4", a, b - a, 48)
    tone(MEL, CEL, "B5 G5 E5 D#5 E5", a + 0.3, 0.8, 54, 0.45)
    # the next step is a serious one: the ladder theme without drums, low
    a, b = T0["k13"], T0["c1"]
    s = Sec(a, b, 2, 4, 0.5, 0.004)
    boom(a, 86, "C2")
    s.chord(HAR, STR, 0, 0, 4, [N("C3"), N("G3"), N("Eb4")], 58)
    s.chord(HAR, STR, 1, 0, 4, [N("G2"), N("F3"), N("B3")], 60)
    s.line(MEL, CELLO, 0, THEME[0], 66, -1)
    s.line(MEL, CELLO, 1, "G4/1 F#4/1 F4/1 D4/1", 66, -1)
    for k in range(8):
        s.dr(ORCK, k // 4, k % 4, 41, 44 + 3 * k)


# ------------------------------------------------------------------ Mincemeat: spies at night, and a grave
def mince():
    a, b = T0["c1"], T0["c9"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.003)
    form = (["Cm", "Cm", "Ab", "G7", "Cm", "Fm", "Ab", "G7"] * 3)[:n - 1] + ["G7"]
    for i, c in enumerate(form):
        g = 0.82 + 0.22 * i / n
        x = voice(c, 48, 65, 3)
        for k in range(8):
            s.nt(HAR, STR, i, k * 0.5, 0.36, x[(0, 1, 2, 1, 0, 2, 1, 2)[k]], (66 if k % 4 == 0 else 52) * g)
            s.dr(STDK, i, k * 0.5, 42, 28 * g)
        s.nt(RHY, CBASS, i, 0, 1.8, base(c), 82 * g)
        s.nt(RHY, CBASS, i, 2.5, 1.2, base(c), 70 * g)
        s.dr(ORCK, i, 0, 36, 60 * g)
        s.dr(ORCK, i, 2.5, 36, 46 * g)
        for q in (3, 3.25, 3.5, 3.75):
            s.dr(ORCK, i, q, 38, 26 * g)
        s.line(MEL, (PIANO, HORN)[(i // 4) % 2], i, ("G4/1.5 Ab4/.5 G4/2", "Eb4/1.5 F4/.5 G4/2", "C5/1.5 Bb4/.5 Ab4/1 G4/1", "F4/1 D4/1 B3/2")[i % 4], 64 * g)
    # the sea, the coast of Spain
    a, b = T0["c9"], T0["c11"]
    stop(a - 0.10, a)
    tone(HAR, STR, "C3 G3 Eb4", a, b - a, 46)
    tone(HAR, TREM, "G5", a, b - a, 30)
    tone(MEL, CELLO, "G3 Eb3 D3 C3", a + 0.3, 1.0, 54, 0.85)
    # the papers travel, Hitler sends the tanks
    a, b = T0["c11"], T0["c13"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.5, 0.003)
    for i in range(n):
        c = ("Cm", "Ab", "G7")[i % 3]
        g = 0.95 + 0.1 * i / n
        x = voice(c, 48, 65, 3)
        for k in range(16):
            s.nt(HAR, STR, i, k * 0.25, 0.2, x[(0, 1, 2, 1)[k % 4]], (68 if k % 4 == 0 else 48) * g)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 86 * g)
        for q, v in ((0, 74), (1, 40), (1.5, 44), (2, 66), (3, 42), (3.25, 40), (3.5, 46)):
            s.dr(ORCK, i, q, 36 if q in (0, 2) else 38, v * g)
        s.line(MEL, TRBN, i, ("C4/1 Eb4/1 G4/2", "Ab4/1 G4/1 Eb4/2", "D4/1 F4/1 B3/2")[i % 3], 74 * g)
    # Churchill gets the message: the morse, then relief
    a, b = T0["c13"], T0["c16"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    t = wt("c13", "mincemeat")
    for i in range(n):
        c = ("C", "G", "Am", "F", "C", "G")[i % 6]
        g = 0.72 + 0.34 * i / n
        x = voice(c, 53, 72, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.35, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 58 * g)
        s.chord(HAR, STR, i, 0, 4, x, 54 * g)
        s.nt(RHY, CBASS, i, 0, 1.9, base(c), 80 * g)
        s.nt(RHY, CBASS, i, 2, 1.9, base(c), 70 * g)
        for q, v in ((0, 60), (1, 34), (1.5, 38), (2, 54), (3, 40), (3.5, 44)):
            s.dr(ORCK, i, q, 36 if q in (0, 2) else 38, v * g)
        s.line(MEL, HORN, i, ("E4/1.5 G4/.5 C5/2", "D5/1.5 C5/.5 B4/2", "C5/1 E5/1 A4/2", "A4/1 C5/1 F5/2", "E5/1.5 D5/.5 C5/2", "D5/1 B4/1 G4/2")[i % 6], 72 * g)
    # his real name
    a, b = T0["c16"], T0["c18"]
    n = bars(a, b, 66, 3)
    s = Sec(a, b, n, 3, 0.5, 0.012)
    for i in range(n):
        c = ("Am", "F", "C", "G", "C", "C")[i % 6]
        s.chord(HAR, STR, i, 0, 3, voice(c, 52, 70, 3), 44)
        s.nt(RHY, CBASS, i, 0, 2.8, base(c), 56)
        s.line(MEL, PIANO, i, ("E5/1 C5/1 A4/1", "C5/1.5 B4/.5 A4/1", "G4/1 C5/1 E5/1", "D5/2 B4/1", "C5/3", "r/3")[i % 6], 58)
        s.line(MEL, CELLO, i, ("E4/1 C4/1 A3/1", "C4/1.5 B3/.5 A3/1", "G3/1 C4/1 E4/1", "D4/2 B3/1", "C4/3", "r/3")[i % 6], 44)
    stop(b - 0.12, b - 0.01)
    ladder("c18", "n1", 4, True, 118, 0.88)


# ------------------------------------------------------------------ the Donation: organ, choir, and a lute that does not believe it
CH_M = ["D4/2 F4/1 E4/1", "D4/1 C4/1 D4/2", "F4/1 G4/1 A4/2", "G4/1 F4/1 E4/2", "A4/2 C5/1 A4/1", "G4/1 F4/1 D4/2"]
CH_C = ["Dm", "Am", "F", "C", "F", "Dm"]


def donation():
    a, b = T0["n1"], T0["n5"]
    n = bars(a, b, 88)
    s = Sec(a, b, n, 4, 0.5, 0.006)
    for i in range(n):
        c = CH_C[i % 6]
        g = 0.85 + 0.25 * i / n
        s.chord(HAR, ORGC, i, 0, 4, voice(c, 50, 69, 3), 50 * g)
        s.chord(HAR, CHOIR, i, 0, 4, voice(c, 53, 72, 3), 54 * g)
        s.nt(RHY, ORGC, i, 0, 3.9, base(c) + (12 if base(c) < 36 else 0), 62 * g)
        s.line(MEL, CHOIR, i, CH_M[i % 6], 70 * g)
        s.line(MEL, NYLON, i, ("D5/.5 E5/.5 F5/.5 D5/.5 A4/1 r/1", "C5/.5 B4/.5 A4/.5 C5/.5 E5/1 r/1", "F5/.5 E5/.5 D5/.5 C5/.5 A4/1 r/1", "E5/.5 F5/.5 G5/.5 E5/.5 C5/1 r/1")[i % 4], 60)
    boom(wt("n4", "whole"), 76, "D2")
    # the biggest tip: everything stops for the joke
    a, b = T0["n5"], T0["n6"]
    stop(a - 0.10, a)
    s = Sec(a, b, 2, 4, 0.62, 0.005)
    walk(s, ["Dm", "A7"], 0, 82)
    for i in range(2):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
    s.line(MEL, CLAR, 0, "r/1 D5/.5 F5/.5 E5/.5 C#5/.5 D5/1", 68)
    s.line(MEL, CLAR, 1, "r/.5 A4/.5 C#5/.5 E5/.5 G5/1 r/1", 68)
    # popes and kings: a stately dance
    a, b = T0["n6"], T0["n8"]
    n = bars(a, b, 108)
    s = Sec(a, b, n, 4, 0.5, 0.005)
    for i in range(n):
        c = ("Dm", "C", "Dm", "A7")[i % 4]
        s.nt(RHY, CBASS, i, 0, 1.8, base(c), 74)
        s.nt(RHY, CBASS, i, 2, 1.8, base(c), 62)
        for q, v in ((0, 70), (1, 44), (1.5, 44), (2, 60), (3, 46)):
            s.dr(STDK, i, q, 41 if q in (0, 2) else 54, v)
        for k in range(4):
            s.chord(HAR, NYLON, i, k, 0.7, voice(c, 55, 72, 3), 56, 0.02)
        s.line(MEL, RECO, i, ("D5/1 F5/.5 E5/.5 D5/1 A4/1", "C5/1 E5/.5 D5/.5 C5/1 G4/1", "F5/1 A5/.5 G5/.5 F5/.5 E5/.5 D5/1", "C#5/1 E5/1 A4/2")[i % 4], 74, leg=0.85)
        s.line(MEL, OBOE, i, ("D5/1 F5/.5 E5/.5 D5/1 A4/1", "C5/1 E5/.5 D5/.5 C5/1 G4/1", "F5/1 A5/.5 G5/.5 F5/.5 E5/.5 D5/1", "C#5/1 E5/1 A4/2")[i % 4], 50, leg=0.85)
    # he checked the grammar
    a, b = T0["n8"], T0["n12"]
    stop(a - 0.14, wt("n8", "grammar", end=True) + 0.05)
    a = wt("n8", "grammar", end=True) + 0.06
    n = bars(a, b, 114)
    s = Sec(a, b, n, 4, 0.62, 0.005)
    form = (["Dm", "Gm7", "A7", "Dm", "Bb7", "A7"] * 2)[:n - 1] + ["A7"]
    walk(s, form, 0, 84)
    stabs(s, HAR, HARPSI, form, 0, 62, 56, 73)
    for i in range(n):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
        s.dr(BRUK, i, 0, 51, 44)
        s.dr(BRUK, i, 2, 51, 44)
        s.line(MEL, VIB, i, ("r/1 D5/.5 F5/.5 E5/.5 C#5/.5 D5/1", "r/.5 Bb4/.5 D5/.5 F5/.5 E5/1 D5/1", "C#5/.5 E5/.5 G5/.5 Bb5/.5 A5/1 r/1", "F5/.5 D5/.5 A4/1 r/2")[i % 4], 74)
    t = wt("n10", "sent")
    stop(t - 0.10, wt("n10", "iphone", end=True) + 0.10)
    # what is left?
    a, b = T0["n12"], T0["n13"]
    stop(a - 0.12, a + 0.02)
    tone(HAR, TREM, "C4 F#4", a + 0.02, b - a - 0.05, 40)
    tone(MEL, VIB, "C4 Eb4 F#4", a + 0.2, 0.9, 58, 0.38)


# ------------------------------------------------------------------ you
def finale():
    # bigger than a country, bigger than Hitler, bigger than half of Europe
    a, b = T0["n13"], T0["z1"]
    n = 16
    for k in range(n):
        t = a + (b - a) * k / n
        x = (48, 51, 55, 60, 53, 56, 60, 65, 55, 59, 62, 67, 59, 62, 65, 71)[k]
        for o in (0, 12):
            HAR.note(TREM, x + o, t, (b - a) / n * 1.7, 46 + 3 * k)
        for j in range(3):
            RHY.drum(ORCK, 38, t + (b - a) / n * j / 3, 24 + 3 * k)
        RHY.note(CBASS, (36, 36, 36, 36, 41, 41, 41, 41, 43, 43, 43, 43, 43, 43, 43, 43)[k], t, (b - a) / n, 64 + 2 * k)
    for w, p in (("country", "C2"), ("hitler", "F1"), ("europe", "G1")):
        boom(wt("n13", w), 84, p)
    # you've told it: only a heart beat and the theme in the vibraphone
    a, b = T0["z1"], T0["z3"]
    stop(a - 0.14, a + 0.02)
    s = Sec(a, b, 2, 4, 0.5, 0.004)
    for i in range(2):
        for q in (0, 0.5, 2, 2.5):
            s.nt(RHY, TIMP, i, q, 0.4, 36, 66 if q in (0, 2) else 48)
        s.chord(HAR, TREM, i, 0, 4, [N("C4"), N("Eb4"), N(("G4", "Ab4")[i])], 38 + 8 * i)
    s.line(MEL, VIB, 0, THEME[0], 66)
    s.line(MEL, VIB, 1, THEME[1], 66)
    t = wt("z2", "ready")
    stop(t - 0.06, b - 0.01)
    # "I have read, and agree to, the terms and conditions": the whole band
    a, b = T0["z3"], T0["z4"]
    boom(a, 118, "C2")
    hit(a, v=116)
    s = Sec(a, b, 2, 4, 0.64)
    main_theme(s, 0, 2, 1.0, start=0, ans=True)
    # the experiment
    a, b = T0["z4"], T0["z8"]
    n = bars(a, b, 110)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    form = (["Cm", "Ab", "Fm", "G7"] * 3)[:n - 1] + ["G7"]
    for i, c in enumerate(form):
        x = voice(c, 55, 74, 3)
        for k in range(8):
            s.nt(HAR, EP, i, k * 0.5, 0.45, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 58)
            s.nt(HAR, PIZZ, i, k * 0.5, 0.35, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 54)
            s.dr(E808, i, k * 0.5, 42, 36)
        s.nt(RHY, SBASS, i, 0, 1.4, base(c), 80)
        s.nt(RHY, SBASS, i, 2.5, 1.0, base(c), 66)
        s.dr(E808, i, 0, 36, 70)
        s.dr(E808, i, 2.5, 36, 54)
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.line(MEL, VIB, i, ("r/1 G4/.5 C5/.5 Eb5/1 D5/.5 C5/.5", "C5/1 Ab4/1 r/2", "r/1 F4/.5 Ab4/.5 C5/1 Bb4/.5 Ab4/.5", "G4/1 B4/1 D5/2")[i % 4], 66)
    t = wt("z6", "first")
    stop(t - 0.08, T0["z7"] - 0.02)
    boom(T0["z7"], 84, "C2")
    # they clicked; Lustig, MacGregor, the British: each with his own colour, higher and higher
    a, b = T0["z8"], T0["z13"]
    n = bars(a, b, 118)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Cm", "Ab", "Fm", "G7", "G7")[min(i, 4)]
        g = 0.75 + 0.3 * i / n
        x = voice(c, 48, 65, 3)
        for k in range(16):
            s.nt(HAR, STR, i, k * 0.25, 0.2, x[(0, 1, 2, 1)[k % 4]], (72 if k % 4 == 0 else 50) * g)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 84 * g)
        for q, v in ((0, 84), (1.5, 52), (2, 70), (3.5, 56)):
            s.dr(ORCK, i, q, 36, v * g)
    for sid, prog, L, v in (("z9", ACC, "E5/.4 Eb5/.2 C5/.6 G4/.6", 80), ("z10", FID, "F5/.3 F5/.3 C5/.3 Ab4/.3 F5/.6", 80), ("z11", TRBN, "D4/.5 F4/.5 G4/.8", 80)):
        t = T0[sid] + 0.05
        for tok in L.split():
            p, d = tok.split("/")
            MEL.note(prog, N(p), t, float(d) * 0.9, v)
            t += float(d)
    t = wt("z12", "one")
    stop(t - 0.10, t + 0.5)
    # billions of people: the theme in the strings, huge
    a, b = T0["z13"], T0["z15"]
    n = bars(a, b, 116)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    boom(a, 108, "C2")
    for i in range(n):
        c = ("Cm", "Ab", "Fm", "G7")[(i + 4 - n) % 4]
        x = voice(c, 55, 74, 3)
        for k in range(8):
            s.nt(HAR, PIANO, i, k * 0.5, 0.45, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]] + 12, 66)
        s.chord(HAR, STR, i, 0, 4, voice(c, 50, 74, 4), 66)
        s.nt(RHY, CBASS, i, 0, 1.9, base(c), 88)
        s.nt(RHY, CBASS, i, 2, 1.9, base(c), 78)
        for q, v in ((0, 88), (0.75, 54), (1.5, 62), (2, 78), (3, 62), (3.5, 68)):
            s.dr(ORCK, i, q, 36 if q in (0, 2) else 41, v)
        L = ("G4/1.5 C5/.5 Eb5/2", "Eb5/1.5 D5/.5 C5/2", "C5/1 F5/1 Ab5/2", "G5/2 B4/1 D5/1")[(i + 4 - n) % 4]
        s.line(MEL, HORN, i, L, 82)
        s.line(MEL, STR, i, L, 74, 1)
    t = wt("z14", "close")
    boom(t, 96, "C2")
    tone(HAR, BRASS, "C4 Eb4 G4 C5", t, 0.5, 86)
    # one more thing: fingers and bass, then the last hit
    a = T0["z15"]
    stop(a - 0.16, a + 0.02)
    t = wt("z17", "terms") - 0.03
    n = bars(a, t, 112)
    s = Sec(a, t, n, 4, 0.64, 0.005)
    form = (["Cm6", "G7"] * 3)[:n - 1] + ["G7"]
    walk(s, form, 0, 84)
    for i in range(n):
        s.snap(i, 1, 1.0)
        s.snap(i, 3, 1.0)
        s.line(MEL, VIB, i, ("r/1 G4/.5 Bb4/.5 G4/.5 F#4/.5 F4/.5 Eb4/.5", "r/.5 B3/.5 D4/.5 F4/.5 Ab4/1 G4/1")[i % 2], 70)
    stop(t - 0.12, t)
    hit(t, ("C2", "C3"), 116, ("C4", "Eb4", "G4", "A4", "D5"), 0.4)
    boom(t, 100, "C2")
    tone(MEL, VIB, "C4 Eb4 G4 A4 D5 G5 C6", t, 1.7, 82, 0.035)


if __name__ == "__main__":
    M3.main((hook, intro, lustig, demara, macgregor, turk, ponzi, moon, spaghetti, pilt, mince, donation, finale))
