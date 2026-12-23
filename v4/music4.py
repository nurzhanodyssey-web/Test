"""Original score for video 4, written note by note and played by FluidSynth (MuseScore_General soundfont, MIT).
  VID=4 python3 v4/music4.py            -> renders4/audio/music.wav
The bars of each section are stretched a little, so that it starts and ends exactly on its shots."""
import os
import sys

os.environ["VID"] = "4"
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3")]
import music3 as M3  # noqa: E402
from music3 import *  # noqa: E402,F401,F403
from music3 import SAMP, CUTS, RHY, HAR, MEL, T0, TOTAL, N, ch, voice, wt, rnd  # noqa: E402

BANJO, KOTO, SHAKU, HARM, BAG, RECO, DBELL, VOX, HALO, BOWED = 105, 107, 77, 22, 109, 74, 14, 53, 94, 92
T_ = 1 / 3
base = lambda c, k=5: (36 if ch(c)[0] < k else 24) + ch(c)[0]  # noqa: E731


def bars(a, b, bpm, m=4):
    """number of bars that comes closest to a tempo"""
    return max(1, round((b - a) * bpm / 60 / m))


def tone(S, prog, notes, t, d, v, step=0.0):
    for k, p in enumerate(notes.split()):
        S.note(prog, N(p), t + step * k, d, v)


def boom(t, v=112, p="C2"):
    RHY.note(TIMP, N(p) + 12, t, 1.6, v)
    RHY.note(CBASS, N(p), t, 1.6, v * 0.9)
    RHY.drum(ORCK, 36, t, v)
    RHY.drum(ORCK, 49, t, v * 0.6, 2.0)


# ------------------------------------------------------------------ hook: the fall
def hook():
    tb = wt("hk_sky", "breaks") - 0.02
    # high cold strings, a heart beat below
    tone(HAR, TREM, "C5 G5", 0.05, tb, 40)
    tone(HAR, STR, "C4 Eb4", 0.05, tb, 38)
    for k, t in enumerate(np.arange(0.30, tb - 0.4, 0.92)):
        RHY.note(TIMP, 36, t, 0.4, 62 + 5 * k)
        RHY.note(TIMP, 36, t + 0.24, 0.4, 46 + 5 * k)
    tone(MEL, CEL, "G5 F#5 C5", 0.7, 0.8, 58, 0.75)
    boom(tb, 118)
    tone(HAR, BRASS, "C3 G3 Db4 Gb4", tb, 0.9, 92)
    # the long way down: eighths in the low strings, a line that keeps falling
    a, b = T0["hk_fall"] + 0.05, T0["hk_live"]
    s = Sec(a, b, 4, 4, 0.5, 0.004)
    form = ["Cm", "Ab", "Fm", "G7"]
    fall = ["G5/1.5 F5/.5 Eb5/1 D5/1", "C5/1.5 Bb4/.5 Ab4/1 G4/1", "F5/1 Eb5/1 D5/1 C5/1", "B4/1 D5/1 F5/1 Ab5/1"]
    for i, c in enumerate(form):
        x = voice(c, 48, 67, 3)
        for k in range(8):
            s.nt(HAR, STR, i, k * 0.5, 0.40, x[(0, 1, 2, 1, 0, 2, 1, 2)[k]], 66 + 5 * i + (12 if k % 4 == 0 else 0))
            s.nt(HAR, PIZZ, i, k * 0.5, 0.35, x[(0, 1, 2, 1, 0, 2, 1, 2)[k]] + 12, 44 + 5 * i)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 84)
        for q, v in ((0, 88), (1.5, 58), (2.5, 64)):
            s.nt(RHY, TIMP, i, q, 0.5, 36 if c != "G7" else 43, v + 4 * i)
        s.line(MEL, TREM, i, fall[i], 62 + 5 * i)
        s.line(MEL, VOX, i, fall[i], 50 + 5 * i)
    for k in range(10):                                                       # drum roll into the ground
        RHY.note(TIMP, 43, b - 1.0 + 0.1 * k, 0.12, 50 + 6 * k)
    CUTS.append((b - 0.05, b + 0.22))
    # and she'll live
    t = b + 0.25
    tone(HAR, STR, "C3 G3 E4 C5", t, 1.35, 52)
    tone(MEL, HARP, "C4 E4 G4 C5 E5 G5", t, 1.4, 74, 0.05)
    # the coin
    a, b = T0["hk_coin"], T0["in_lad"]
    s = Sec(a, b, 2, 4, 0.64)
    CUTS.append((wt("hk_coin", "unluckiest", end=True) + 0.02, b - 0.02))
    riff(s, ["Cm6", "G7"], 0, 86)
    for i in range(2):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
        for k in range(4):
            s.dr(BRUK, i, k, 44 if k % 2 else 42, 48)
    s.line(MEL, CEL, 0, "r/1 G5/.5 Bb5/.5 G5/.5 F#5/.5 F5/.5 Eb5/.5", 72)
    s.line(MEL, VIB, 1, "G4/.5 B4/.5 D5/1 F5/1 r/1", 78)


# ------------------------------------------------------------------ the ladder theme
def intro():
    a, b = T0["in_lad"], T0["cl_start"]
    n = bars(a, b, 122)
    s = Sec(a, b, n, 4, 0.64)
    hit(a)
    main_theme(s, 0, n - 1, 1.0, ans=False)
    main_theme(s, n - 1, 1, 1.0, mel=None, start=5)
    pads(s, HAR, STR, ["Ab7", "G7"], n - 2, 46, 58, 74)
    s.line(MEL, VIB, n - 1, "G4/.5 B4/.5 D5/.5 F5/.5 G5/1 r/1", 80)


def clover():
    a, b = T0["cl_start"], T0["bl_lad"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.56, 0.005)
    form = (["F", "Dm7", "Gm7", "C7", "F", "Bb", "C7"] * 2)[:n - 1] + ["C7"]
    mel = {0: "r/1 C5/.5 F5/.5 A5/1 G5/.5 F5/.5", 1: "D5/1 F5/1 r/2", 2: "r/1 D5/.5 G5/.5 Bb5/1 A5/.5 G5/.5", 3: "E5/1 C5/1 r/2", 4: "A5/.5 G5/.5 F5/1 C5/2", 5: "D5/.5 F5/.5 Bb5/1 F5/1 r/1", 6: "E5/1 G5/1 C6/2"}
    near = None
    for i, c in enumerate(form):
        x = voice(c, 57, 74, 3, near)
        near = np.mean(x)
        for k in (0.5, 1.5, 2.5, 3.5):
            s.chord(HAR, PIZZ, i, k, 0.35, x, 62)
            s.chord(HAR, NYLON, i, k, 0.35, x, 50)
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 84)
        s.nt(RHY, BASS, i, 2, 0.9, base(c) + 7 if base(c) < 42 else base(c) - 5, 74)
        for k in range(4):
            s.dr(STDK, i, k + 0.5, 82, 46)
        s.snap(i, 1, 0.5)
        s.snap(i, 3, 0.5)
        if i in mel:
            s.line(MEL, FLUTE, i, mel[i], 74)
            if i >= 4:
                s.line(MEL, GLOCK, i, mel[i], 40)
    t = wt("cl_bolt", "lightning") - 0.05
    RHY.note(TIMP, 38, t, 1.2, 96)


# ------------------------------------------------------------------ Bill Morgan: a lazy outback blues
def bill():
    a, b = T0["bl_lad"], T0["bl_ecg"]
    s = Sec(a, b, 2, 4, 0.62, 0.007)

    def groove(s, i, c, v=1.0, drums=True):
        r = base(c)
        for k, p in enumerate((0, 0, 4, 7, 9, 7, 10, 9) if not ch(c)[1][1] == 3 else (0, 0, 3, 7, 10, 7, 3, 0)):
            s.nt(RHY, BASS, i, k * 0.5, 0.45, r + p if r + p < 50 else r + p - 12, (86 if k % 2 == 0 else 66) * v)
        x = voice(c, 52, 69, 3)
        for k in (1, 3):
            s.chord(HAR, 25, i, k, 0.5, x, 70 * v, 0.012)
            s.chord(HAR, 25, i, k + 0.5, 0.3, x, 48 * v, 0.008)
        if drums:
            for k in range(4):
                s.dr(BRUK, i, k, 51, 50 * v)
                s.dr(BRUK, i, k + 0.5, 51, 38 * v)
            s.dr(BRUK, i, 0, 36, 78 * v)
            s.dr(BRUK, i, 2, 36, 60 * v)
            s.dr(BRUK, i, 1, 40, 60 * v)
            s.dr(BRUK, i, 3, 40, 66 * v)
    for i, c in enumerate(("G7", "C7")):
        groove(s, i, c)
    s.line(MEL, HARM, 0, "r/.5 B4/.5 D5/1 E5/.5 D5/.5 B4/.5 G4/.5", 78)
    s.line(MEL, HARM, 1, "Bb4/.5 C5/.5 E5/1 D5/.5 C5/.5 r/1", 78)
    # the heart stops: only one cold note is left
    t = wt("bl_ecg", "stopped")
    e = T0["bl_bed"]
    tone(HAR, STR, "G3 Bb3 D4", T0["bl_ecg"], t - T0["bl_ecg"], 44)
    tone(HAR, TREM, "D5", t, e - t - 0.1, 34)
    tone(HAR, PADW, "G2 D3", t, e - t - 0.1, 52)
    tone(MEL, PIANO, "D4 Bb3 G3 F#3", t + 0.9, 1.4, 52, 0.95)
    # he wakes up
    a, b = T0["bl_bed"], T0["bl_card"]
    tone(HAR, STR, "C3 G3 E4 B4", a, b - a, 48)
    tone(MEL, HARP, "C4 E4 G4 B4 D5 E5", wt("bl_bed", "woke") - 0.1, 1.5, 70, 0.07)
    # scratch cards: the groove comes back and gets brighter
    a, b = T0["bl_card"], T0["bl_scr"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.62, 0.007)
    form = ["G7", "C7", "G7", "D7", "G7", "C7"][:n]
    for i, c in enumerate(form):
        groove(s, i, c, 1.05)
    L = ["r/1 G4/.5 B4/.5 D5/1 E5/.5 D5/.5", "E5/.5 G5/.5 E5/.5 C5/.5 Bb4/1 r/1", "D5/.5 B4/.5 G4/.5 A4/.5 B4/1 r/1", "A4/.5 C5/.5 D5/.5 F#5/.5 A5/1 r/1", "G5/1 r/3", "r/4"]
    for i in range(n):
        s.line(MEL, HARM, i, L[i], 76)
    # the second card: everything holds its breath
    a, t = T0["bl_scr"], wt("bl_250", "two") - 0.06
    for k in range(int((t - a) / 0.42)):
        q = a + 0.42 * k
        HAR.note(PIZZ, (55, 58)[k % 2], q, 0.3, 46 + 1.5 * k)
        RHY.drum(STDK, 76 if k % 2 == 0 else 77, q, 44)
    tone(HAR, TREM, "D4 Ab4", a, t - a - 0.15, 40)
    CUTS.append((wt("bl_scr", "quiet") + 0.35, T0["bl_250"] + 0.05))
    CUTS.append((t - 0.12, t))
    e = T0["jo_lad"]
    s = Sec(t, e, bars(t, e, 126), 4, 0.62, 0.006)
    tone(MEL, TPT, "G4 B4 D5 G5", t, 0.8, 88, 0.07)
    RHY.drum(STDK, 49, t, 90, 1.5)
    for i in range(s.n):
        groove(s, i, ("G7", "C7", "D7")[i % 3], 1.15)
    s.line(MEL, HARM, 0, "G5/1 E5/.5 D5/.5 B4/.5 D5/.5 G4/1", 82)
    CUTS.append((e - 0.16, e))


# ------------------------------------------------------------------ Joan Ginther: Texas swing
def joan():
    a, b = T0["jo_lad"], T0["jo_zero"]
    n = bars(a, b, 96, 2)
    s = Sec(a, b, n, 2, 0.56, 0.005)
    form = (["D", "D", "A7", "D", "G", "D", "A7", "A7"] * 3)[:n]
    L = ["F#5/.5 A5/.5 F#5/.5 D5/.5", "E5/.5 F#5/.5 A5/1", "G5/.5 E5/.5 C#5/.5 E5/.5", "F#5/.5 D5/.5 A4/1", "B4/.5 D5/.5 G5/.5 B5/.5", "A5/.5 F#5/.5 D5/.5 F#5/.5", "E5/.5 F#5/.5 G5/.5 E5/.5", "A5/1 r/1"]
    for i, c in enumerate(form):
        s.nt(RHY, BASS, i, 0, 0.8, base(c), 92)
        s.nt(RHY, BASS, i, 1, 0.8, base(c) + 7 if base(c) < 42 else base(c) - 5, 82)
        x = voice(c, 55, 72, 3)
        for k in (0.5, 1.5):
            s.chord(HAR, 25, i, k, 0.32, x, 72, 0.006)
            s.dr(BRUK, i, k, 40, 60)
        for k in range(4):
            s.dr(BRUK, i, k * 0.5, 42, 44)
        s.dr(BRUK, i, 0, 36, 74)
        s.dr(BRUK, i, 1, 36, 60)
        s.line(MEL, FID, i, L[i % 8], 76, leg=0.85)
        if i % 8 in (3, 7):
            s.line(MEL, 26, i, "A3/.25 D4/.25 F#4/.25 A4/.25 D5/.5 r/.5", 66)
    # the zeros roll on and on
    a, b = T0["jo_zero"], T0["jo_phd"]
    n = bars(a, b, 110)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Dm", "Bb", "Gm", "A7")[i % 4]
        x = voice(c, 57 + i, 76 + i, 3)
        for k in range(16):
            s.nt(HAR, PIZZ, i, k * 0.25, 0.2, x[(0, 1, 2, 1)[k % 4]] + (12 if k % 8 >= 4 else 0), 48 + 5 * i + (8 if k % 4 == 0 else 0))
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 78)
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 72, 3), 38 + 5 * i)
        for k in range(8):
            s.dr(STDK, i, k * 0.5, 42, 40 + 4 * i)
    t = wt("jo_zero", "septillion")
    RHY.note(TIMP, 38, t, 1.4, 92)
    # homework: thinking music
    a, b = T0["jo_phd"], T0["dx_meet"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.60, 0.005)
    form = (["Dm", "Gm7", "A7", "Dm", "Bb7", "A7"] * 2)[:n - 1] + ["A7"]
    walk(s, form, 0, 84)
    stabs(s, HAR, PIZZ, form, 0, 62, 56, 74)
    for i in range(n):
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.dr(BRUK, i, 0, 51, 46)
        s.dr(BRUK, i, 2, 51, 46)
        s.line(MEL, CLAR, i, ["r/1 D5/.5 F5/.5 E5/.5 C#5/.5 D5/1", "r/.5 Bb4/.5 D5/.5 F5/.5 E5/1 D5/1", "C#5/.5 E5/.5 G5/.5 Bb5/.5 A5/1 r/1", "F5/.5 D5/.5 A4/1 r/2", "Ab4/.5 Bb4/.5 D5/.5 F5/.5 Ab5/1 F5/1", "E5/.5 C#5/.5 A4/1 r/2"][i % 6], 70, leg=0.85)
    t = wt("jo_home", "homework") - 0.02
    tone(MEL, GLOCK, "A5 C#6 E6 A6", t, 1.0, 62, 0.06)


# ------------------------------------------------------------------ Timothy Dexter: a gavotte that trips over itself
def gav(s, i, c, v=1.0):
    r = base(c, 8) + (0 if base(c, 8) > 40 else 0)
    s.nt(RHY, BSN, i, 0, 0.6, r + 12, 84 * v)
    s.nt(RHY, BSN, i, 1, 0.6, r + 19 if r + 19 < 62 else r + 7, 74 * v)
    s.nt(RHY, BSN, i, 2, 0.6, r + 12, 80 * v)
    s.nt(RHY, BSN, i, 3, 0.6, r + 7, 70 * v)
    s.nt(RHY, CBASS, i, 0, 1.8, r if r < 44 else r - 12, 62 * v)
    x = voice(c, 57, 74, 3)
    for k in range(4):
        s.chord(HAR, HARPSI, i, k, 0.5, x, (78 if k % 2 == 0 else 62) * v, 0.008)
        s.nt(HAR, HARPSI, i, k + 0.5, 0.4, x[k % 3] + 12, 56 * v)


G_A = ["r/2 G5/.5 A5/.5 B5/.5 G5/.5", "D5/1 D5/1 E5/.5 F#5/.5 G5/.5 E5/.5", "D5/1 B4/1 C5/.5 D5/.5 E5/.5 C5/.5", "A4/1 D5/1 B4/.5 C5/.5 D5/.5 B4/.5", "G4/1 G5/1 F#5/.5 E5/.5 F#5/.5 G5/.5",
       "A5/1 D5/1 G5/.5 F#5/.5 G5/.5 A5/.5", "B5/.5 A5/.5 G5/.5 F#5/.5 E5/.5 D5/.5 C5/.5 A4/.5", "G4/1 G5/1 r/2"]
G_C = ["G", "G", "G", "D", "G", "D", "D7", "G"]


def dexter():
    # he walks in, gets rich
    a, b = T0["dx_meet"], T0["dx_whis"]
    n = bars(a, b, 122)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        gav(s, i, G_C[i % 8])
        s.line(MEL, RECO, i, G_A[i % 8], 80, leg=0.75)
        s.line(MEL, OBOE, i, G_A[i % 8], 56, leg=0.75)
        for k, v in ((0, 60), (2, 48), (3, 40), (3.5, 46)):
            s.dr(ORCK, i, k, 38, v * 0.7)
        if i % 4 == 3:
            s.dr(ORCK, i, 2, 81, 44, 0.6)
    t = wt("dx_old", "laughed") if any(w[0].lower().startswith("laughed") for w in M3.SH["dx_old"]["words"]) else wt("dx_old", "everyone")
    for k, p in enumerate((67, 65, 64, 62, 60)):                              # the town laughs: trombone
        MEL.note(TRBN, p - 7, t + 0.05 + 0.13 * k, 0.12, 84)
    t = wt("dx_rich", "exchange")
    boom(t + 0.05, 70, "D2")
    tone(MEL, GLOCK, "G5 B5 D6 G6 B6 D7", t + 0.1, 0.9, 66, 0.06)
    # whispers
    a, b = T0["dx_whis"], T0["dx_warm"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.005)
    for i in range(n):
        c = ("Em", "B7")[i % 2]
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, voice(c, 52, 67, 3)[(0, 1, 2, 1, 0, 1, 2, 1)[k]], 62)
        s.nt(RHY, BASS, i, 0, 0.6, base(c), 74)
        s.nt(RHY, BASS, i, 2, 0.6, base(c), 64)
        s.line(MEL, BSN, i, ("E3/.5 G3/.5 F#3/.5 E3/.5 B3/1 r/1", "D#3/.5 F#3/.5 A3/.5 G3/.5 F#3/1 r/1")[i % 2], 82, leg=0.7)
    # the caribbean: the same gavotte with steel drums and a shaker
    a, b = T0["dx_warm"], T0["dx_coal"]
    n = bars(a, b, 116)
    s = Sec(a, b, n, 4, 0.56, 0.005)
    for i in range(n):
        c = ["G", "D7", "G", "D7", "G", "C", "D7", "G"][i % 8]
        for bt, d, k in ((0, .7, 0), (1.5, .4, 7), (2, .4, 7), (3, .4, 12), (3.5, .4, 7)):
            p = base(c) + k
            s.nt(RHY, FBASS, i, bt, d, p if p < 50 else p - 12, 90)
        x = voice(c, 58, 74, 3)
        for k in range(4):
            s.chord(HAR, MUTEG, i, k + 0.5, 0.22, x, 74)
            s.dr(STDK, i, k, 82, 50)
            s.dr(STDK, i, k + 0.5, 82, 66)
        s.dr(STDK, i, 0, 36, 86)
        s.dr(STDK, i, 2, 36, 80)
        for q, p in ((0, 64), (1.5, 63), (2, 64), (3, 63), (3.5, 63)):
            s.dr(STDK, i, q, p, 56)
        s.line(MEL, STEEL, i, G_A[i % 8], 78, leg=0.9)
    # coal to newcastle: the tune in minor, with the anvil of the mine; then the strike
    a, t = T0["dx_coal"], wt("dx_coal", "strike") - 0.45
    n = bars(a, t, 92)
    s = Sec(a, t, n, 4, 0.5, 0.005)
    for i in range(n):
        c = ("Gm", "Cm", "D7", "Gm")[i % 4]
        gav(s, i, c, 0.85)
        s.line(MEL, CLAR, i, ("r/2 G4/.5 A4/.5 Bb4/.5 G4/.5", "Eb5/1 C5/1 D5/.5 Eb5/.5 F5/.5 Eb5/.5", "D5/1 A4/1 F#4/.5 A4/.5 C5/.5 A4/.5", "Bb4/1 G4/1 r/2")[i % 4], 74, leg=0.8)
        for k in (0, 2):
            s.dr(ORCK, i, k, 36, 58)
        s.dr(STDK, i, 1, 76, 40)
        s.dr(STDK, i, 3, 76, 40)
    CUTS.append((t - 0.10, t + 0.02))
    b = T0["dx_cats"]
    s = Sec(t + 0.02, b, bars(t, b, 132), 4, 0.5, 0.004)
    tone(MEL, TPT, "G4 B4 D5 G5", t + 0.02, 0.5, 84, 0.08)
    for i in range(s.n):
        gav(s, i, ("G", "D7")[i % 2], 1.1)
        s.line(MEL, RECO, i, ("D5/.5 G5/.5 B5/.5 G5/.5 D6/1 B5/1", "A5/.5 F#5/.5 D5/.5 F#5/.5 G5/1 r/1")[i % 2], 82, leg=0.75)
    # cats: a chase
    a, b = T0["dx_cats"], T0["dx_fun"]
    n = bars(a, b, 138)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Em", "Em", "Am", "B7", "Em", "G")[i % 6] if i < n - 1 else "G"
        x = voice(c, 57, 74, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.25, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 70)
            s.nt(RHY, BSN, i, k * 0.5, 0.3, base(c) + 12 + (0, 0, 7, 0, 3 if ch(c)[1][1] == 3 else 4, 0, 7, 0)[k], 62)
        s.line(MEL, XYL, i, ("E5/.5 F#5/.5 G5/.5 E5/.5 B5/.5 G5/.5 E5/.5 G5/.5", "F#5/.5 G5/.5 A5/.5 F#5/.5 D#5/.5 F#5/.5 B4/1")[i % 2], 74)
        s.line(MEL, CLAR, i, ("E4/.5 F#4/.5 G4/.5 E4/.5 B4/.5 G4/.5 E4/.5 G4/.5", "F#4/.5 G4/.5 A4/.5 F#4/.5 D#4/.5 F#4/.5 B3/1")[i % 2], 60, leg=0.6)
        for k in range(4):
            s.dr(ORCK, i, k, 38, 34)
            s.dr(STDK, i, k + 0.5, 42, 40)
    t = wt("dx_cats", "sold")
    tone(MEL, GLOCK, "G5 B5 D6 G6", t, 0.8, 66, 0.06)
    # his own funeral: a march in minor that keeps winking
    a, b = T0["dx_fun"], T0["mg_lad"]
    n = bars(a, b, 96)
    s = Sec(a, b, n, 4, 0.5, 0.005)
    for i in range(n):
        c = ("Gm", "Cm", "Gm", "D7")[i % 4]
        for k, v in ((0, 84), (1, 52), (1.5, 52), (2, 78), (3, 56)):
            s.dr(ORCK, i, k, 36 if k in (0, 2) else 38, v * 0.8)
        s.nt(RHY, TUBA, i, 0, 0.9, base(c), 90)
        s.nt(RHY, TUBA, i, 2, 0.9, base(c) + 7 if base(c) < 40 else base(c) - 5, 80)
        s.chord(HAR, ORG, i, 0, 3.8, voice(c, 53, 70, 3), 56)
        s.line(MEL, TRBN, i, ("G3/1.5 G3/.5 G3/2", "Eb4/1.5 D4/.5 C4/2", "Bb3/1 A3/1 G3/2", "F#3/1 A3/1 D4/2")[i % 4], 76)
        if i % 2 == 1:
            s.line(MEL, RECO, i, "r/2 r/.5 D6/.5 Bb5/.5 G5/.5", 60, leg=0.6)
    t = wt("dx_wife", "angry")
    tone(HAR, HARPSI, "G4 Bb4 D5 F#5", t, 0.4, 96)
    CUTS.append((b - 0.14, b))


# ------------------------------------------------------------------ Half-Hangit Maggie
def jig(s, b, notes, prog, v, oct=0):
    L = notes.split()
    for k, p in enumerate(L):
        if p in ("r", "-"):
            continue
        d = 1
        while k + d < len(L) and L[k + d] == "-":
            d += 1
        s.nt(MEL, prog, b, k * T_, d * T_ * 0.92, N(p) + 12 * oct, v + (8 if k % 3 == 0 else 0))


def jback(s, b, c, v=1.0, drum=True):
    s.nt(RHY, BASS, b, 0, 0.6, base(c), 90 * v)
    s.nt(RHY, BASS, b, 1, 0.6, base(c) + 7 if base(c) < 40 else base(c) - 5, 78 * v)
    x = voice(c, 55, 71, 3)
    for k in (T_, 2 * T_, 1 + T_, 1 + 2 * T_):
        s.chord(HAR, 25, b, k, T_ * 0.7, x, 56 * v)
    if drum:
        for k in range(6):
            s.dr(STDK, b, k * T_, 41 if k % 3 == 0 else 45, (74 if k % 3 == 0 else 44 if k % 3 == 1 else 54) * v)
        s.dr(STDK, b, 0, 36, 64 * v)


JA = ["A4 C5 E5 A5 G5 E5", "G5 E5 D5 B4 D5 G4", "A4 C5 E5 A5 B5 C6", "B5 G5 E5 D5 B4 G4", "A4 C5 E5 A5 G5 E5", "F5 A5 F5 E5 G5 E5", "D5 E5 D5 B4 G4 B4", "A4 - A4 A4 - -"]
JC = ["Am", "G", "Am", "Em", "Am", "F", "G", "Am"]


def maggie():
    # ladder theme for the step, then a drum and a pipe drone
    a, b = T0["mg_lad"], T0["mg_1724"]
    n = bars(a, b, 118)
    s = Sec(a, b, n, 4, 0.64)
    main_theme(s, 0, n, 0.95, start=4)
    a, t = T0["mg_1724"], wt("mg_1724", "hanged") - 0.02
    b = T0["mg_road"]
    tone(HAR, BAG, "A3 E4", a, t - a, 40)
    tone(HAR, STR, "A2 E3 A3", a, b - a, 50)
    s = Sec(a, t, bars(a, t, 84), 4, 0.5, 0.004)
    for i in range(s.n):
        for k, v in ((0, 88), (1, 50), (1.75, 40), (2, 78), (3, 50), (3.25, 40), (3.5, 46), (3.75, 54)):
            s.dr(ORCK, i, k, 38 if k != 0 else 36, v * 0.8)
        s.line(MEL, FID, i, ("A4/1 C5/.5 E5/.5 A5/1.5 G5/.5", "E5/1 D5/.5 C5/.5 B4/2")[i % 2], 74)
    for k in range(12):
        RHY.drum(ORCK, 38, t - 0.75 + 0.0625 * k, 40 + 5 * k)
    CUTS.append((t, t + 0.35))
    boom(t + 0.36, 96, "A1")
    # the road home: a slow air
    a, b = T0["mg_road"], T0["mg_inn"]
    n = bars(a, b, 74, 3)
    s = Sec(a, b, n, 3, 0.5, 0.008)
    for i in range(n):
        c = ("Am", "F", "Em", "Am")[i % 4]
        s.chord(HAR, STR, i, 0, 3, voice(c, 53, 70, 3), 50)
        s.nt(RHY, CBASS, i, 0, 2.9, base(c), 62)
        s.line(MEL, FID, i, ("E5/1.5 D5/.5 C5/1", "A4/1.5 C5/.5 F5/1", "E5/1 D5/.5 B4/.5 G4/1", "A4/3")[i % 4], 74)
        for k in range(6):
            s.nt(HAR, HARP, i, k * 0.5, 0.8, voice(c, 52, 69, 3)[(0, 1, 2, 1, 2, 1)[k]], 50)
    # the inn: a drinking jig
    a, b = T0["mg_inn"], T0["mg_knock"]
    n = bars(a, b, 118, 2)
    s = Sec(a, b, n, 2, 0.5, 0.005)
    for i in range(n):
        jback(s, i, JC[i % 8])
        jig(s, i, JA[i % 8], FID, 80)
        jig(s, i, JA[i % 8], WHIS, 56)
    # knock, knock
    tk, ts, te = wt("mg_knock", "knock"), wt("mg_knock", "sits"), T0["mg_law"]
    a = T0["mg_knock"]
    CUTS.append((a - 0.02, a + 0.12))
    tone(HAR, TREM, "A3 Eb4", a + 0.12, tk - a - 0.2, 42)
    CUTS.append((tk - 0.05, tk + 1.35))
    t = tk + 1.4
    n = max(3, int((ts - t) / 0.36))
    for k in range(n):
        q = t + (ts - t) * k / n
        HAR.note(PIZZ, 45 + k, q, 0.25, 58 + 4 * k)
        HAR.note(TREM, 57 + k, q, (ts - t) / n * 1.5, 40 + 4 * k)
        RHY.note(TIMP, 45, q, 0.2, 44 + 5 * k)
    boom(ts, 110, "A1")
    tone(HAR, BRASS, "A3 C4 Eb4 F#4 A4", ts, 0.5, 98)
    s = Sec(ts + 0.45, te, bars(ts + 0.45, te, 150, 2), 2, 0.5, 0.004)
    for i in range(s.n):                                                        # the mourners run
        jback(s, i, ("Am", "Am", "Dm", "E7")[i % 4], 1.05)
        jig(s, i, ("A5 G5 F5 E5 D5 C5", "B4 C5 D5 E5 F5 G#5", "A5 F5 D5 A4 D5 F5", "E5 G#5 B5 E5 D5 B4")[i % 4], FID, 82)
        jig(s, i, ("A5 G5 F5 E5 D5 C5", "B4 C5 D5 E5 F5 G#5", "A5 F5 D5 A4 D5 F5", "E5 G#5 B5 E5 D5 B4")[i % 4], XYL, 60)
    # the law: harpsichord, bassoon and a thinking judge
    a, t = T0["mg_law"], wt("mg_law", "nobody") - 0.05
    n = bars(a, t, 100)
    s = Sec(a, t, n, 4, 0.5, 0.005)
    for i in range(n):
        c = ("Am", "E7", "Am", "Dm", "E7", "E7")[i % 6]
        gav(s, i, c, 0.85)
        s.line(MEL, OBOE, i, ("A4/1 C5/.5 E5/.5 A5/1 r/1", "G#5/1 E5/.5 D5/.5 B4/1 r/1", "C5/.5 B4/.5 A4/1 r/2", "D5/.5 F5/.5 A5/1 G5/.5 F5/.5 r/1", "E5/1 D5/.5 C5/.5 B4/2", "r/4")[i % 6], 70, leg=0.8)
    CUTS.append((t - 0.22, t))
    b = T0["jp_lad"]
    n = bars(t, b, 122, 2)
    s = Sec(t, b, n, 2, 0.5, 0.005)
    M = ["A5 E5 C#5 A4 C#5 E5", "F#5 A5 F#5 E5 C#5 A4", "B4 C#5 D5 E5 F#5 G#5", "A5 - E5 A5 - -", "C#6 A5 E5 C#5 E5 A5", "D6 A5 F#5 D5 F#5 A5", "G#5 E5 B4 G#4 B4 E5", "A4 C#5 E5 A5 - -"]
    C = ["A", "D", "E7", "A", "A", "D", "E7", "A"]
    for i in range(n):
        jback(s, i, C[i % 8], 1.05)
        jig(s, i, M[i % 8], FID, 78)
        jig(s, i, M[i % 8], WHIS, 60)
        if T0["mg_home"] < s.t(i) < T0["mg_pub"] + 2.0:
            jig(s, i, M[i % 8], BAG, 52)
    CUTS.append((b - 0.14, b))


# ------------------------------------------------------------------ Violet Jessop: a ship's orchestra
def violet():
    def waltz(s, i, c, m, v=1.0, mel=(FID, STR), oct=0):
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 82 * v)
        x = voice(c, 56, 73, 3)
        for k in (1, 2):
            s.chord(HAR, PIZZ, i, k, 0.5, x, 58 * v)
            s.chord(HAR, ACC, i, k, 0.4, x, 46 * v)
        for p, q in zip(mel, (74, 46)):
            s.line(MEL, p, i, m, q * v, oct)
    a, b = T0["jp_lad"], T0["jp_tit"]
    n = bars(a, b, 168, 3)
    s = Sec(a, b, n, 3, 0.5, 0.005)
    C = ["F", "F", "C7", "C7", "Gm", "C7", "F", "F", "F", "A7", "Dm", "Dm", "Gm", "C7", "F", "C7"]
    L = ["A4/2 C5/1", "F5/2 E5/1", "E5/1 D5/1 C5/1", "Bb4/3", "D5/2 Bb4/1", "G5/1 F5/1 E5/1", "F5/2 C5/1", "A4/3", "C5/2 F5/1", "A5/2 G5/1", "F5/1 E5/1 D5/1", "A4/3", "Bb4/1 D5/1 G5/1", "E5/1 G5/1 Bb5/1", "A5/2 F5/1", "G5/1 E5/1 C5/1"]
    for i in range(n):
        waltz(s, i, C[i % 16], L[i % 16])
    t = wt("jp_oly", "crashed")
    boom(t, 96, "F1")
    tone(HAR, BRASS, "F3 Ab3 B3 D4", t, 0.5, 86)
    # titanic: the same waltz, twice as grand
    a, t = T0["jp_tit"], T0["jp_ice"]
    n = bars(a, t, 158, 3)
    s = Sec(a, t, n, 3, 0.5, 0.005)
    for i in range(n):
        v = 0.85 + 0.35 * i / n
        waltz(s, i, C[(i + 0) % 16], L[i % 16], v, (STR, HORN))
        s.chord(HAR, STR, i, 0, 3, voice(C[i % 16], 55, 72, 3), 46 * v)
        if i % 4 == 0:
            s.nt(RHY, TIMP, i, 0, 0.9, 41, 64 * v)
        if i >= n // 2:
            s.line(MEL, FLUTE, i, L[i % 16], 50 * v, 1)
    t2 = wt("jp_tit", "titanic") - 0.02
    boom(t2, 84, "F1")
    # iceberg
    CUTS.append((t - 0.06, t + 0.10))
    q = wt("jp_ice", "iceberg") - 0.03
    tone(HAR, TREM, "F#4 G4 C5", t + 0.1, q - t - 0.1, 50)
    boom(q, 118, "F1")
    tone(HAR, BRASS, "C3 F#3 B3 F4", q, 1.0, 96)
    # the lifeboat: a lullaby
    a, b = T0["jp_baby"], T0["jp_brit"]
    n = bars(a, b, 92, 3)
    s = Sec(a, b, n, 3, 0.5, 0.008)
    for i in range(n):
        c = ("Dm", "Gm", "Dm", "A7", "Bb", "F")[i % 6] if i < n - 1 else "F"
        x = voice(c, 53, 70, 3)
        for k in range(6):
            s.nt(HAR, HARP, i, k * 0.5, 1.0, ([base(c) + 12] + x + [x[1], x[2]])[k % 6], 56)
        s.chord(HAR, STR, i, 0, 3, x, 40)
        s.line(MEL, MBOX, i, ("A5/1.5 G5/.5 F5/1", "D5/2 G5/1", "F5/1.5 E5/.5 D5/1", "C#5/1 E5/1 A5/1", "D5/1 F5/1 Bb5/1", "A5/3")[i % 6], 78)
    # britannic and the propellers
    a, t = T0["jp_brit"], wt("jp_brit", "hit") - 0.05
    n = bars(a, t, 96)
    s = Sec(a, t, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Dm", "Bb", "Gm", "A7")[i % 4]
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 70, 3), 52)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 70)
        s.line(MEL, HORN, i, ("D4/1.5 A3/.5 D4/1 F4/1", "F4/2 D4/2", "G4/1.5 F4/.5 E4/1 D4/1", "E4/2 C#4/2")[i % 4], 70)
        for k, v in ((0, 64), (1, 40), (1.5, 40), (2, 54), (3, 40), (3.5, 46)):
            s.dr(ORCK, i, k, 38, v)
    m = wt("jp_brit", "mine")
    boom(m, 114, "D2")
    a, b = m + 0.4, T0["jp_three"]
    j = wt("jp_prop", "alive")
    n = bars(a, j, 140)
    s = Sec(a, j, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Dm", "Dm", "Bb7", "A7")[i % 4]
        u = i / n
        for k, p in enumerate((0, 0, 12, 0, 3, 0, 7, 6)):
            s.nt(RHY, CELLO, i, k * 0.5, 0.4, base(c) + 12 + p, 72 + 18 * u)
            s.nt(RHY, CBASS, i, k * 0.5, 0.4, base(c) + (0 if p == 12 else p), 66 + 16 * u)
        x = voice(c, 57 + int(4 * u), 76 + int(4 * u), 3)
        for k in range(16):
            s.nt(HAR, STR, i, k * 0.25, 0.22, x[(0, 1, 2, 1)[k % 4]], 48 + 20 * u + (8 if k % 4 == 0 else 0))
        for q_, v in ((0, 80), (1.5, 60), (3, 66)):
            s.nt(RHY, TIMP, i, q_, 0.4, 38 if c != "A7" else 45, v + 14 * u)
    for w, p in (("jumped", "D2"), ("hit", "Bb1")):
        boom(wt("jp_prop", w), 88, p)
    tone(HAR, STR, "D3 A3 F#4 A4 D5", j, b - j, 66)
    tone(MEL, HARP, "D4 F#4 A4 D5 F#5 A5", j, 1.4, 74, 0.05)
    # three ships, and back to work: waltz with a shrug
    a, b = T0["jp_three"], T0["rs_rem"]
    n = bars(a, b, 160, 3)
    s = Sec(a, b, n, 3, 0.56, 0.006)
    for i in range(n):
        waltz(s, i, C[i % 16], L[i % 16], 0.95, (CLAR, XYL))
    t = wt("jp_train", "take") - 0.05
    CUTS.append((t - 0.12, t))
    CUTS.append((b - 0.10, b))


# ------------------------------------------------------------------ Roy Sullivan: banjo, harmonica and bad weather
def roy():
    def pick(s, i, c, v=1.0, drums=True):
        x = voice(c, 55, 74, 3)
        for k in range(8):
            s.nt(HAR, BANJO, i, k * 0.5, 0.4, (x + [x[1] + 12 if x[1] < 66 else x[1]])[(0, 1, 3, 2, 0, 1, 3, 2)[k]], (76 if k % 2 == 0 else 60) * v)
        s.nt(RHY, BASS, i, 0, 0.8, base(c), 90 * v)
        s.nt(RHY, BASS, i, 2, 0.8, base(c) + 7 if base(c) < 40 else base(c) - 5, 80 * v)
        if drums:
            for k in range(4):
                s.dr(BRUK, i, k + 0.5, 40, 50 * v)
                s.dr(BRUK, i, k, 36, (66 if k % 2 == 0 else 44) * v)
            s.dr(STDK, i, 1, 37, 44 * v)
            s.dr(STDK, i, 3, 37, 44 * v)
    a, t = T0["rs_rem"], wt("rs_meet", "struck") - 0.05
    n = bars(a, t, 108)
    s = Sec(a, t, n, 4, 0.58, 0.006)
    form = (["A", "A", "D", "A", "E7"] * 2)[:n - 1] + ["E7"]
    H_ = ["r/1 E5/.5 C#5/.5 A4/1 r/1", "B4/.5 C#5/.5 E5/1 F#5/.5 E5/.5 r/1", "F#5/1 A5/.5 F#5/.5 D5/1 r/1", "E5/1 C#5/.5 A4/.5 r/2", "B4/.5 D5/.5 E5/1 G#5/1 r/1"]
    for i, c in enumerate(form):
        pick(s, i, c, 0.95)
        s.line(MEL, HARM, i, H_[i % 5], 74)
    boom(t, 92, "A1")
    a, b = t + 0.5, T0["rs_seven"]
    tone(HAR, BANJO, "A3 E4 A4 C#5", a, 0.8, 66, 0.10)
    # seven hits: up a step each time
    a, b = T0["rs_seven"], T0["rs_hair"]
    n = bars(a, b, 132)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        pick(s, i, ("A", "D", "E7")[i % 3], 1.05)
    fps = 24
    f1, f2 = round((wt("rs_seven", "again") - a) * fps) - 1, round((wt("rs_seven", "again", 1) - a) * fps) - 1
    p, q = f2 + 14, M3.SH["rs_seven"]["n"] - 8
    for k, f in enumerate([5, f1, f2] + [int(p + (q - p) * j / 3) for j in range(4)]):
        tt = a + f / fps
        for x in (57, 61, 64):
            HAR.note(BRASS, x + 2 * k, tt, 0.18, 74 + 4 * k)
        RHY.drum(ORCK, 36, tt, 80)
    # hair, cloud chase
    a, b = T0["rs_hair"], T0["rs_boss"]
    n = bars(a, b, 150)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("A", "D", "A", "E7", "A", "F#m", "D", "E7")[i % 8]
        pick(s, i, c, 1.1)
        s.line(MEL, FID, i, ("A5/.5 E5/.5 C#5/.5 E5/.5 A5/.5 B5/.5 C#6/.5 A5/.5", "F#5/.5 A5/.5 D6/.5 A5/.5 F#5/.5 D5/.5 F#5/.5 A5/.5", "E5/.5 C#5/.5 A4/.5 C#5/.5 E5/.5 F#5/.5 E5/1", "G#5/.5 B5/.5 G#5/.5 E5/.5 D5/.5 B4/.5 E5/1")[i % 4], 76, leg=0.7)
        if i >= 3:
            s.line(MEL, TUBA, i, "A2/1 r/1 E2/1 r/1" if c != "D" else "D3/1 r/1 A2/1 r/1", 70)
    # the boss leaves, fishing, the bear, the record
    a, t = T0["rs_boss"], wt("rs_boss", "i'll") - 0.12
    n = bars(a, t, 96)
    s = Sec(a, t, n, 4, 0.6, 0.006)
    for i in range(n):
        pick(s, i, ("A", "D", "E7")[i % 3], 0.85)
        s.line(MEL, WHIS, i, ("E5/1 C#5/.5 E5/.5 A5/1 r/1", "F#5/1 D5/.5 F#5/.5 A5/1 r/1", "r/4")[i % 3], 62)
    CUTS.append((t, T0["rs_fish"] - 0.02))
    a, b = T0["rs_fish"], T0["rs_guin"]
    n = bars(a, b, 116)
    s = Sec(a, b, n, 4, 0.56, 0.006)
    for i in range(n):
        pick(s, i, ("A", "D", "Am", "E7")[i % 4], 1.0)
        s.line(MEL, (HARM, TUBA)[i % 4 >= 2], i, ("r/1 A4/.5 C#5/.5 E5/1 F#5/.5 E5/.5", "D5/1 F#5/1 A5/1 r/1", "A2/1 A2/.5 C3/.5 E3/1 D3/1", "E2/1 G#2/1 B2/1 E3/1")[i % 4], 80)
    a, b = T0["rs_guin"], T0["vs_back"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.58, 0.006)
    for i in range(n):
        c = (["A", "D", "A", "E7"] * 3)[i] if i < n - 1 else "A"
        pick(s, i, c, 0.9)
        s.line(MEL, HARM, i, H_[i % 4] if i < n - 1 else "A4/1 r/3", 72)
    tone(MEL, GLOCK, "A5 C#6 E6", wt("rs_guin", "good"), 0.6, 56, 0.06)
    tone(MEL, BSN, "E3 C3 A2", wt("rs_guin", "bad"), 0.5, 88, 0.16)


# ------------------------------------------------------------------ Vesna Vulović
def vesna():
    a, t = T0["vs_back"], wt("vs_map", "explosion") - 0.02
    n = bars(a, t, 76)
    s = Sec(a, t, n, 4, 0.5, 0.008)
    C = ["Em", "C", "Am", "B7", "Em", "C", "Am", "B7"]
    L = ["B4/2 E5/1 F#5/1", "G5/2 E5/2", "A4/1.5 C5/.5 E5/2", "D#5/2 B4/2", "E5/1.5 F#5/.5 G5/1 B5/1", "A5/1 G5/1 E5/2", "C5/1.5 E5/.5 A5/2", "F#5/2 D#5/2"]

    def arp(s, i, c, v=1.0):
        x = voice(c, 52, 69, 3)
        for k in range(8):
            s.nt(HAR, PIANO, i, k * 0.5, 0.9, ([base(c) + 12] + x + [x[1] + 12 if x[1] < 60 else x[1], x[2], x[1], x[0]])[k], 56 * v)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 56 * v)
    for i in range(n):
        c = C[i % 8]
        arp(s, i, c)
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 71, 3), 34 + 3 * i)
        if i >= 1:
            s.line(MEL, (PIANO, CELLO)[i % 4 >= 2], i, L[i % 8], 66, (0, -1)[i % 4 >= 2])
    boom(t, 116, "E2")
    tone(HAR, BRASS, "E3 G3 Bb3 C#4", t, 0.9, 88)
    e = wt("vs_map", "killed", end=True)
    tone(HAR, TREM, "E4 B4 G5", t + 0.3, e - t, 36)
    tone(MEL, DBELL, "E4", wt("vs_map", "killed") - 0.02, 2.5, 60)
    tone(RHY, CBASS, "E2", t + 0.3, e - t, 60)
    # she is found
    a, b = T0["vs_cart"], T0["vs_walk"]
    n = bars(a, b, 72)
    s = Sec(a, b, n, 4, 0.5, 0.008)
    for i in range(n):
        c = ("Em", "C", "G", "D")[i % 4]
        arp(s, i, c, 0.95)
        s.chord(HAR, STR, i, 0, 4, voice(c, 55, 74, 3), 42 + 3 * i)
        s.line(MEL, CELLO, i, ("E4/2 G4/1 F#4/1", "E4/1.5 D4/.5 C4/2", "B3/1 D4/1 G4/2", "F#4/1.5 E4/.5 D4/2")[i % 4], 74)
    # she walks: light comes in
    a, b = T0["vs_walk"], T0["vs_quote"]
    n = bars(a, b, 92)
    s = Sec(a, b, n, 4, 0.5, 0.006)
    for i in range(n):
        c = ("G", "C", "Em", "D", "G", "C")[i % 6]
        x = voice(c, 55, 72, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.35, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 58)
            s.nt(HAR, PIANO, i, k * 0.5, 0.5, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]] + 12, 42)
        s.nt(RHY, BASS, i, 0, 1.8, base(c), 74)
        s.nt(RHY, BASS, i, 2, 1.8, base(c) + 7 if base(c) < 40 else base(c) - 5, 64)
        s.chord(HAR, STR, i, 0, 4, voice(c, 55, 74, 3), 44)
        s.line(MEL, OBOE, i, ("D5/1.5 B4/.5 G5/2", "E5/1 D5/.5 C5/.5 E5/2", "G5/1.5 F#5/.5 E5/1 B4/1", "D5/1 F#5/1 A5/2", "B5/2 A5/1 G5/1", "E5/1 G5/1 C6/2")[i % 6], 70)
        if i >= n - 2:
            s.line(MEL, HORN, i, ("G4/2 D4/2", "E4/2 G4/2")[i % 2], 60)
    a, b = T0["vs_quote"], T0["ym_man"]
    tone(HAR, STR, "E3 B3 G4", a, (b - a) * 0.55, 44)
    tone(HAR, STR, "C3 G3 E4", a + (b - a) * 0.55, (b - a) * 0.42, 44)
    s = Sec(a, b, 2, 4, 0.5, 0.01)
    s.line(MEL, PIANO, 0, "B4/1 E5/1 G5/2", 58)
    s.line(MEL, PIANO, 1, "F#5/1 E5/1 E5/2", 52)


# ------------------------------------------------------------------ Yamaguchi: very little music
def yama():
    a, t = T0["ym_man"], T0["ym_flash"]
    n = bars(a, t, 66)
    s = Sec(a, t, n, 4, 0.5, 0.012)
    P = ["D4/1 E4/.5 A4/.5 Bb4/2", "A4/1 F4/.5 E4/.5 D4/2", "D5/1.5 Bb4/.5 A4/2", "E4/.5 F4/.5 A4/1 r/2"]
    for i in range(n):
        s.line(MEL, KOTO, i, P[i % 4], 78, leg=2.0)
        s.chord(HAR, PADW, i, 0, 4, [50, 57, 62], 46)
        if i >= 1:
            s.line(MEL, SHAKU, i, ("r/2 A4/2", "D5/1.5 E5/.5 D5/2", "r/1 F5/1 E5/2", "A4/3 r/1")[i % 4], 60)
    k = wt("ym_flash", "explodes")
    CUTS.append((t - 0.02, t + 0.02))
    tone(HAR, TREM, "A5 Bb5", t + 0.02, k - t, 30)
    boom(k, 120, "D1") if False else boom(k, 118, "D2")
    e = T0["ym_train"]
    CUTS.append((k + 2.2, e))
    # the train home
    a, t = T0["ym_train"], wt("ym_boss", "room") - 0.10
    n = bars(a, t, 84)
    s = Sec(a, t, n, 4, 0.5, 0.006)
    for i in range(n):
        c = ("Dm", "Dm", "Bb", "Gm", "A7", "Dm", "Bb", "A7")[i % 8]
        for k in range(16):                                                      # wheels
            s.dr(STDK, i, k * 0.25, 42, 40 if k % 4 in (0, 1) else 22)
        x = voice(c, 53, 70, 3)
        for k in range(8):
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, x[(0, 1, 2, 1, 0, 1, 2, 1)[k]], 50 + i)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 62)
        s.chord(HAR, STR, i, 0, 4, x, 36 + 2 * i)
        s.line(MEL, (KOTO, SHAKU)[i % 4 >= 2], i, P[i % 4], 70, leg=1.6)
    CUTS.append((t, T0["ym_said"]))
    # after it
    a, b = T0["ym_said"], T0["pt_lad"]
    n = bars(a, b, 66)
    s = Sec(a, b, n, 4, 0.5, 0.010)
    for i in range(n):
        c = ("Dm", "Bb", "Gm", "Bb", "F", "F")[min(i, 5)] if n < 7 else ("Dm", "Bb", "Gm", "A7", "Bb", "C", "F", "F")[min(i, 7)]
        s.chord(HAR, STR, i, 0, 4, voice(c, 50, 69, 3), 40 + (2 * i if i > 1 else 0))
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 52)
        s.line(MEL, (KOTO, SHAKU)[i % 2], i, ("D4/1 A4/1 D5/2", "F5/2 D5/2", "Bb4/1 D5/1 G5/2", "D5/2 F5/2", "A4/1 C5/1 F5/2", "A5/4")[i % 6], 66, leg=1.6)
    CUTS.append((b - 0.12, b))


# ------------------------------------------------------------------ Petrov: a clock and a cold synth
def petrov():
    a, b = T0["pt_lad"], T0["pt_alarm"]
    n = bars(a, b, 118)
    s = Sec(a, b, n, 4, 0.64)
    main_theme(s, 0, n, 0.95, start=6)
    ta = wt("pt_alarm", "alarms") - 0.04
    a = b
    n = bars(a, ta, 60)
    for k in range(int(ta - a)):                                                   # the clock
        RHY.drum(STDK, 76 if k % 2 == 0 else 77, a + k, 58)
    tone(HAR, PADW, "E2 B2 E3", a, ta - a, 56)
    tone(HAR, TREM, "B4", a + 2, ta - a - 2, 30)
    tone(MEL, 15, "E4 G4 F#4 B3", a + 1.0, 0.6, 62, 1.0)
    boom(ta, 104, "E2")
    # minutes to decide
    a, t = ta + 0.05, wt("pt_false", "false") - 0.05
    n = bars(a, t, 128)
    s = Sec(a, t, n, 4, 0.5, 0.003)
    te = wt("pt_five", "something") - 0.1
    for i in range(n):
        calm = te < s.t(i) < wt("pt_five", "five")
        u = i / n
        c = ("Em", "Em", "C", "Am", "Em", "Em", "F", "B7")[i % 8]
        for k in range(8):
            s.nt(RHY, SBASS, i, k * 0.5, 0.35, base(c), (62 if calm else 82) + (12 if k % 4 == 0 else 0))
        for k in range(16):
            s.nt(HAR, 81 if False else PIZZ, i, k * 0.25, 0.2, voice(c, 57, 76, 3)[(0, 2, 1, 2)[k % 4]], (38 if calm else 50 + 14 * u) + (8 if k % 4 == 0 else 0))
        for k in range(4):
            s.dr(STDK, i, k, 76 if k % 2 == 0 else 77, 52)
            if not calm:
                s.dr(E808, i, k, 36, 74 + 14 * u)
                s.dr(E808, i, k + 0.5, 42, 52)
        s.chord(HAR, TREM, i, 0, 4, voice(c, 59, 79, 3), 34 + 26 * u)
        s.nt(RHY, CELLO, i, 0, 3.9, base(c) + 12, 60)
        if not calm and i % 2 == 0:
            s.line(MEL, HORN, i, ("E4/1.5 F4/.5 E4/2", "E4/1 G4/1 F#4/2")[(i // 2) % 2], 64 + 16 * u)
    CUTS.append((t, wt("pt_false", "alarm", end=True) + 0.10))
    # he waits
    a, b = wt("pt_false", "alarm", end=True) + 0.10, T0["pt_sun"]
    for k in range(int((b - a) / 0.5)):
        RHY.drum(STDK, 76 if k % 2 == 0 else 77, a + 0.5 * k, 60)
    tone(HAR, TREM, "B4 C5", a, b - a - 0.25, 36)
    CUTS.append((b - 0.22, b + 0.05))
    # nothing happens: sunrise, then a russian waltz
    a, b = T0["pt_sun"] + 0.05, T0["pt_rew"]
    n = bars(a, b, 76)
    s = Sec(a, b, n, 4, 0.5, 0.008)
    for i in range(n):
        c = ("C", "Am", "F", "G7")[i % 4]
        s.chord(HAR, STR, i, 0, 4, voice(c, 52, 72, 4), 44 + 5 * i)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 58)
        for k in range(8):
            s.nt(HAR, HARP, i, k * 0.5, 1.0, voice(c, 60, 79, 3)[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 52)
        s.line(MEL, HORN, i, ("G4/2 C5/1 E5/1", "E5/1.5 D5/.5 C5/2", "A4/1 C5/1 F5/2", "D5/2 B4/2")[i % 4], 64)
    a, b = T0["pt_rew"], T0["tp_who"]
    n = bars(a, b, 126, 3)
    s = Sec(a, b, n, 3, 0.5, 0.008)
    for i in range(n):
        c = ("Am", "Dm", "E7", "Am", "F", "Dm", "E7", "Am")[i % 8]
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 72)
        for k in (1, 2):
            s.chord(HAR, NYLON, i, k, 0.5, voice(c, 57, 72, 3), 54, 0.008)
        L = ("E5/2 C5/1", "D5/1 F5/1 A5/1", "G#5/2 E5/1", "C5/3", "F5/2 A5/1", "D5/1 F5/1 D5/1", "B4/1 E5/1 G#5/1", "A5/3")[i % 8]
        p, d = L.split()[0].split("/")
        for tok, bt in zip(L.split(), np.cumsum([0] + [float(q.split("/")[1]) for q in L.split()])[:-1]):   # tremolo like a balalaika
            p, d = tok.split("/")
            for j in range(int(float(d) * 5)):
                s.nt(MEL, NYLON, i, bt + j / 5, 0.18, p, 66 + (10 if j == 0 else 0))
        s.chord(HAR, ACC, i, 0, 3, voice(c, 55, 70, 3), 38)
    CUTS.append((b - 0.10, b))


# ------------------------------------------------------------------ the top of the ladder
def finale():
    a, b = T0["tp_who"], T0["tp_you"]
    # who is it? drum roll, the theme climbs
    n = 16
    for k in range(n):
        t = a + (b - a) * k / n
        x = (48, 51, 55, 60, 53, 56, 60, 65, 55, 59, 62, 67, 59, 62, 65, 71)[k]
        for o in (0, 12):
            HAR.note(TREM, x + o, t, (b - a) / n * 1.7, 44 + 3 * k)
        for j in range(3):
            RHY.drum(ORCK, 38, t + (b - a) / n * j / 3, 26 + 3 * k)
        RHY.note(CBASS, (36, 36, 36, 36, 41, 41, 41, 41, 43, 43, 43, 43, 43, 43, 43, 43)[k], t, (b - a) / n, 66 + 2 * k)
    u = wt("tp_you", "you") - 0.03
    CUTS.append((b - 0.14, u))
    boom(u, 116, "C2")
    tone(HAR, BRASS, "C4 E4 G4 C5", u, 1.1, 92)
    tone(HAR, STR, "C3 G3 E4 G4 C5 E5", u, 1.9, 84)
    tone(MEL, HARP, "C4 E4 G4 C5 E5 G5 C6", u, 1.6, 84, 0.045)
    # the family tree: a hopeful pulse that grows
    a, b = T0["tp_tree"], T0["tp_surv"]
    n = bars(a, b, 112)
    s = Sec(a, b, n, 4, 0.5, 0.004)

    def pulse(s, i, c, g, mel=None, prog=HORN):
        x = voice(c, 55, 74, 3)
        for k in range(8):
            s.nt(HAR, PIANO, i, k * 0.5, 0.45, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]] + 12, 52 + 26 * g)
            s.nt(HAR, PIZZ, i, k * 0.5, 0.35, x[(0, 1, 2, 1, 2, 1, 0, 1)[k]], 50 + 26 * g)
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 74, 4), 38 + 36 * g)
        s.nt(RHY, CBASS, i, 0, 1.9, base(c), 66 + 20 * g)
        s.nt(RHY, CBASS, i, 2, 1.9, base(c), 58 + 20 * g)
        for k in range(4):
            s.dr(ORCK, i, k, 36, 40 + 44 * g)
        if g > 0.4:
            for k in range(8):
                s.dr(STDK, i, k * 0.5, 82, 34 + 24 * g)
            s.nt(RHY, TIMP, i, 0, 0.8, 36 if ch(c)[0] in (0, 9, 5) else 43, 50 + 40 * g)
        if mel:
            s.line(MEL, prog, i, mel, 62 + 22 * g)
    C = ["C", "G", "Am", "F"]
    L = ["E4/1.5 G4/.5 C5/2", "D5/1.5 C5/.5 B4/2", "C5/1 E5/1 A4/2", "A4/1 C5/1 F5/1 E5/.5 D5/.5"]
    for i in range(n):
        pulse(s, i, C[i % 4], i / n * 0.75, L[i % 4] if i >= 1 else None)
    # they survived everything: the tune in the strings with drums
    a, b = T0["tp_surv"], T0["tp_meet"]
    n = bars(a, b, 126)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        c = ("Am", "F", "Dm", "E7")[i % 4]
        pulse(s, i, c, 0.72, ("A4/1 C5/.5 E5/.5 A5/2", "A5/1 G5/.5 F5/.5 C5/2", "D5/1 F5/.5 A5/.5 D6/2", "B5/1 G#5/1 E5/2")[i % 4], STR)
        for q, v in ((0, 88), (0.75, 60), (1.5, 70), (2, 80), (3, 70), (3.5, 74)):
            s.dr(ORCK, i, q, 38 if q in (0.75, 3.5) else 41, v)
    for w in ("plague", "wars", "winters", "bears"):
        boom(wt("tp_surv", w) - 0.08, 80, "A1")
    # and they met
    a, b = T0["tp_meet"], T0["tp_ice"]
    n = bars(a, b, 88, 3)
    s = Sec(a, b, n, 3, 0.5, 0.008)
    for i in range(n):
        c = ("F", "C", "G7", "C")[i % 4]
        s.chord(HAR, STR, i, 0, 3, voice(c, 53, 72, 3), 46)
        s.nt(RHY, BASS, i, 0, 1, base(c), 68)
        for k in range(6):
            s.nt(HAR, HARP, i, k * 0.5, 0.9, voice(c, 60, 79, 3)[(0, 1, 2, 1, 2, 1)[k]], 56)
        s.line(MEL, FID, i, ("A5/1.5 G5/.5 F5/1", "E5/1 G5/1 C6/1", "B5/1.5 A5/.5 F5/1", "E5/3")[i % 4], 70)
    # ice age, asteroid, first cell: further and further back
    a, b = T0["tp_ice"], T0["tp_line"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        g = 0.35 + 0.30 * i / n
        pulse(s, i, ("Am", "F", "C", "G", "Dm", "F", "G", "G")[i % 8], g, None)
        s.chord(HAR, CHOIR, i, 0, 4, voice(("Am", "F", "C", "G", "Dm", "F", "G", "G")[i % 8], 57, 76, 3), 44 + 30 * g)
    # the unbroken line
    a, b = T0["tp_line"], T0["tp_less"]
    n = bars(a, b, 104)
    s = Sec(a, b, n, 4, 0.5, 0.004)
    for i in range(n):
        pulse(s, i, C[i % 4], 0.85, L[i % 4], HORN)
        s.line(MEL, STR, i, L[i % 4], 80, 1)
    CUTS.append((b - 0.12, b))
    # a little less lucky: empty
    a, b = T0["tp_less"], T0["tp_all"]
    tone(HAR, TREM, "A4 E5", a, b - a - 0.2, 34)
    s = Sec(a, b, 2, 4, 0.5, 0.01)
    s.line(MEL, PIANO, 0, "E5/1 C5/1 A4/2", 60)
    s.line(MEL, PIANO, 1, "G4/1 E4/1 r/2", 54)
    CUTS.append((wt("tp_less", "here", end=True) + 0.05, b))
    # so the luckiest person
    a, b = T0["tp_all"], T0["tp_watch"]
    n = bars(a, b, 96)
    s = Sec(a, b, n, 4, 0.5, 0.005)
    for i in range(n):
        pulse(s, i, ("F", "C", "G", "G")[i % 4] if i < n - 1 else "G", 0.30 + 0.45 * i / n, ("A4/1 C5/1 F5/2", "E5/1.5 D5/.5 C5/2", "D5/1 G5/1 B5/2", "A5/2 G5/2")[i % 4], (HORN, STR)[i > 0])
    t = T0["tp_watch"]
    e = T0["en_clov"]
    boom(t + 0.02, 104, "C2")
    tone(HAR, BRASS, "C4 E4 G4 C5", t + 0.02, 0.9, 84)
    tone(HAR, STR, "C3 G3 E4 C5 E5 G5", t + 0.02, e - t, 78)
    tone(MEL, GLOCK, "C6 E6 G6 C7", t + 0.1, 1.2, 64, 0.07)
    # goodbye: clover tune, then thunder
    a = e
    tb = wt("en_roy", "thunder") - 0.05
    n = bars(a, tb, 106)
    s = Sec(a, tb, n, 4, 0.56, 0.005)
    form = (["F", "Dm7", "Gm7", "C7"] * 3)[:n]
    M = ["r/1 C5/.5 F5/.5 A5/1 G5/.5 F5/.5", "D5/1 F5/1 r/2", "r/1 D5/.5 G5/.5 Bb5/1 A5/.5 G5/.5", "E5/1 C5/1 r/2"]
    for i, c in enumerate(form):
        x = voice(c, 57, 74, 3)
        for k in (0.5, 1.5, 2.5, 3.5):
            s.chord(HAR, PIZZ, i, k, 0.35, x, 60)
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 82)
        s.nt(RHY, BASS, i, 2, 0.9, base(c) + 7 if base(c) < 42 else base(c) - 5, 72)
        s.snap(i, 1, 0.6)
        s.snap(i, 3, 0.6)
        s.line(MEL, FLUTE, i, M[i % 4], 74)
        if T0["en_roy"] - 0.2 < s.t(i):
            s.line(MEL, BANJO, i, M[i % 4], 60, -1)
    CUTS.append((tb, wt("en_roy", "later", end=True) + 0.10))
    # end card: the whole band with the ladder theme
    t = wt("en_roy", "later", end=True) + 0.12
    bt = 60 / 120
    n = int((TOTAL - 1.9 - t) / (4 * bt))
    bt = (TOTAL - 1.9 - t) / (4 * n)
    s = Sec(t, t + 4 * n * bt, n, 4, 0.64)
    hit(t, v=110)
    main_theme(s, 0, n, 1.08, start=(8 - n) % 8, ans=True)
    f = t + 4 * n * bt
    hit(f, ("C2", "C3"), 116, ("C4", "Eb4", "G4", "A4", "D5"), 0.4)
    tone(MEL, VIB, "C4 Eb4 G4 A4 D5 G5 C6", f, 1.7, 82, 0.035)


if __name__ == "__main__":
    M3.main((hook, intro, clover, bill, joan, dexter, maggie, violet, roy, vesna, yama, petrov, finale))
