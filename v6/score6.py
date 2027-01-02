"""Original score for the whole of video 6, written note by note and played by FluidSynth (MuseScore_General soundfont, MIT).
  python3 v6/score6.py            -> renders6/audio/full/music.wav
The hook keeps its music (music6.hook); then every story gets a style of its own, and every step up the stairs the same horn call."""
import json
import os
import sys

R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R_}/v6", f"{R_}/v3", f"{R_}/v4"]
import music6 as M6  # noqa: E402
import music3 as M3  # noqa: E402
from music3 import *  # noqa: E402,F401,F403
from music3 import (ACC, BASS, BRASS, BRUK, BSN, CBASS, CEL, CELLO, CHOIR, CLAR, CUTS, DULC, EP, FBASS, FID, FLUTE, GLOCK, HAR, HARP, HARPSI, HORN, MBOX, MEL, MTRPT, N, NYLON, OBOE, ORCK, ORG, PADW, PIANO, PIZZ, RHY,  # noqa: E402
                    SAMP, SBASS, STDK, STR, SYNSTR, Sec, TIMP, TREM, TUBA, VIB, WHIS, XYL, brushes, ch, main_theme, pads, rnd, stabs, voice, walk)
from music6 import base, boom, motor, tone  # noqa: E402

KALI, MARI, WOODB, BANJO, SITAR, KOTO, SAWL, VOX, NEWAGE, CRYST, OCAR, STEEL, CHURCH, HALO, SAX = 108, 12, 115, 105, 104, 107, 81, 53, 88, 98, 79, 114, 19, 94, 66
TL = json.load(open(f"{R_}/project6/timeline.json"))
SH = {s["id"]: s for s in TL}
M3.TOTAL = TL[-1]["f1"] / 30
M3.OUT = f"{R_}/renders6/audio/full"


def at(sid, f=1.0):
    return (SH[sid]["f0"] + f - 1) / 30


def S(a, b, bpm, m=4, sw=0.5, hum=0.004):
    """bars from a to b (each (scene, frame)), stretched so that they fit exactly"""
    t0, t1 = at(*a), at(*b)
    return Sec(t0, t1, max(1, round((t1 - t0) * bpm / 60 / m)), m, sw, hum)


def form(s, c, last=None):
    c = c.split()
    F = [c[i % len(c)] for i in range(s.n)]
    if last and s.n > 1:
        F[-1] = last
    return F


def stop(a, b):
    CUTS.append((a, b))


def hitt(t, root="C2", chord="C4 Eb4 G4 C5", v=100, d=0.35, cym=True):
    boom(t, v, root, cym)
    tone(HAR, BRASS, chord, t, d, v * 0.82)
    tone(HAR, PIZZ, chord, t, d, v * 0.7)


def step(t, k=0):
    """one step up: the horn call that belongs to the stairs, each time a tone higher"""
    boom(t, 108, ("C2", "D2", "Eb2", "F2", "G2")[k])
    o = (0, 2, 3, 5, 7)[k]
    for p, q, d in ((60, 0.0, 0.16), (63, 0.17, 0.16), (67, 0.34, 0.9)):
        HAR.note(HORN, p + o, t + q, d, 92)
        MEL.note(BRASS, p + o + (12 if p == 67 else 0), t + q, d, 78)
    for j, p in enumerate((72, 75, 79, 84)):
        MEL.note(CEL, p + o, t + 0.34 + 0.06 * j, 0.5, 66)


# ------------------------------------------------------------------ ways to accompany
def funny(s, F, g=1.0, chord=PIZZ, bass=PIZZ, drums=True, lo=55, hi=72):
    """tiptoe: bass on 1 and 3, short chords in between"""
    for i, c in enumerate(F):
        b = base(c) + (12 if bass == PIZZ and base(c) < 36 else 0)
        x = voice(c, lo, hi, 3)
        for q in range(0, s.m, 2):
            s.nt(RHY, bass, i, q, 0.5, b if q == 0 else b + 7 if b < 41 else b - 5, 92 * g)
            s.nt(RHY, CBASS, i, q, 0.4, b - (12 if b > 40 else 0), 62 * g)
            if q + 1 < s.m:
                s.chord(HAR, chord, i, q + 1, 0.35, x, 64 * g)
        if drums:
            for q in range(s.m):
                s.dr(STDK, i, q + 0.5, 42, 34 * g)
            s.dr(ORCK, i, 0, 36, 62 * g)
            for q in range(1, s.m, 2):
                s.snap(i, q, 0.75 * g)


def air(s, F, g=1.0, pad=STR, arp=HARP, lo=48, hi=74, bass=True, up=8):
    """wide chords, a harp that runs through them, no drums"""
    near = None
    for i, c in enumerate(F):
        x = voice(c, lo, hi, 4, near)
        near = np.mean(x)
        s.chord(HAR, pad, i, 0, s.m, x, 58 * g)
        if bass:
            s.nt(RHY, CBASS, i, 0, s.m * 0.97, base(c), 74 * g)
        if arp is not None:
            y = x + [p + 12 for p in x]
            k = s.m * 2 if up == 8 else s.m * 4
            for j in range(k):
                s.nt(HAR, arp, i, j * s.m / k, 0.9, y[(0, 1, 2, 3, 4, 5, 3, 2)[j % 8]] + 12, (56 if j % 4 == 0 else 44) * g)


def lab(s, F, g=1.0, g1=None, kick=True):
    """a laboratory: soft electric pulse"""
    g1 = g1 or g
    for i, c in enumerate(F):
        v = g + (g1 - g) * i / max(1, s.n - 1)
        x = voice(c, 60, 77, 3)
        for k in range(s.m * 4):
            s.nt(HAR, EP if k % 2 == 0 else PIZZ, i, k * 0.25, 0.2, x[(0, 2, 1, 2, 0, 1, 2, 1)[k % 8]], (62 if k % 4 == 0 else 42) * v)
        s.chord(HAR, PADW, i, 0, s.m, voice(c, 50, 66, 3), 44 * v)
        for q, w in ((0, 92), (1.5, 64), (2.5, 78)):
            s.nt(RHY, SBASS, i, q, 0.5, base(c), w * v)
        if kick:
            for q in range(s.m):
                s.dr(STDK, i, q, 36, 66 * v)
                s.dr(STDK, i, q + 0.5, 42, 44 * v)
            for q in range(1, s.m, 2):
                s.snap(i, q, 0.8 * v)


def waltz(s, F, g=1.0, a=NYLON, b=ACC, drum=True):
    for i, c in enumerate(F):
        x = voice(c, 57, 72, 3)
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 86 * g)
        for k in (1, 2):
            s.chord(HAR, a, i, k, 0.6, x, 64 * g, 0.008)
            if b is not None:
                s.chord(HAR, b, i, k, 0.35, x, 34 * g)
            if drum:
                s.dr(BRUK, i, k, 40, 44 * g)
        if drum:
            s.dr(BRUK, i, 0, 36, 52 * g)


def folk(s, F, g=1.0, kick=True):
    """everything made of wood: banjo, bass, wood blocks, spoons"""
    for i, c in enumerate(F):
        x = voice(c, 55, 72, 3)
        b = base(c)
        s.nt(RHY, BASS, i, 0, 0.8, b, 96 * g)
        s.nt(RHY, BASS, i, 2, 0.8, b + 7 if b < 40 else b - 5, 86 * g)
        for k in range(8):
            s.nt(HAR, BANJO, i, k * 0.5, 0.4, (x + [x[0] + 12])[(0, 2, 3, 1, 2, 3, 0, 2)[k]], (72 if k % 2 == 0 else 58) * g)
        for q in (1, 3):
            s.chord(HAR, NYLON, i, q, 0.3, x, 56 * g, 0.006)
            s.dr(STDK, i, q, 77, 72 * g)
        for q in (0.5, 1.5, 2.5, 3.5, 3.75):
            s.dr(STDK, i, q, 76, 48 * g)
        if kick:
            s.dr(BRUK, i, 0, 36, 72 * g)
            s.dr(BRUK, i, 2, 36, 66 * g)


def savanna(s, F, g=1.0, drums=True):
    for i, c in enumerate(F):
        x = voice(c, 60, 76, 3)
        y = x + [x[0] + 12, x[1] + 12]
        for k, j in enumerate((0, 2, 1, 3, 2, 4, 3, 1)):
            s.nt(HAR, KALI, i, k * 0.5, 0.8, y[j], (74 if k % 3 == 0 else 54) * g)
        s.chord(HAR, NYLON, i, 0, 1.8, x, 42 * g, 0.02)
        for q, p in ((0, 0), (1.5, 7), (2.5, 0)):
            b = base(c)
            s.nt(RHY, BASS, i, q, 0.9, b + (p if b + p < 48 else p - 12), 82 * g)
        if drums:
            for q, nm, v in ((0, "dum", .9), (0.75, "ka", .5), (1.5, "tek", .7), (2, "dum", .7), (2.5, "ka", .5), (3, "tek", .8), (3.5, "ka", .5)):
                SAMP.append((s.t(i, q), nm, 0.55 * v * g, -0.1))
            for k in range(8):
                s.dr(STDK, i, k * 0.5, 70, (40 if k % 2 else 28) * g)


def march(s, F, g=1.0):
    for i, c in enumerate(F):
        b = base(c)
        s.nt(RHY, TUBA, i, 0, 0.7, b, 88 * g)
        s.nt(RHY, TUBA, i, 2, 0.7, b + 7 if b < 40 else b - 5, 80 * g)
        x = voice(c, 57, 73, 3)
        for k in (1, 3):
            s.chord(HAR, PIZZ, i, k, 0.35, x, 62 * g)
        for q, w in ((0, 50), (0.5, 34), (0.75, 38), (1, 58), (2, 46), (2.5, 34), (2.75, 38), (3, 58), (3.25, 36), (3.5, 42), (3.75, 46)):
            s.dr(ORCK, i, q, 38, w * g)
        s.dr(ORCK, i, 0, 36, 62 * g)


def swing(s, F, g=1.0, comp=PIANO, snaps=1.0):
    walk(s, F, 0, 90 * g)
    brushes(s, 0, s.n, 58 * g, True, snaps)
    stabs(s, HAR, comp, F, 0, 58 * g, 55, 73)


def mel(s, prog, bars, v=76, oct=0, leg=0.95, b0=0, b1=None):
    L = bars.split("|")
    for i in range(b0, min(s.n, b1 or s.n)):
        x = L[(i - b0) % len(L)].strip()
        if x:
            s.line(MEL, prog, i, x, v, oct, leg)


def clock(t0, t1, step_=0.5, v=52):
    t, k = t0, 0
    while t < t1 - 0.05:
        RHY.drum(STDK, 76 if k % 2 == 0 else 77, t, v)
        t, k = t + step_, k + 1


def roll(t0, t1, v0=30, v1=100, dt=0.055):
    """snare roll that grows"""
    n = max(1, int((t1 - t0) / dt))
    for k in range(n):
        RHY.drum(ORCK, 38, t0 + (t1 - t0) * k / n, v0 + (v1 - v0) * k / n + rnd.normal(0, 3), 0.1)


def climb(t0, t1, notes, prog=TREM, v0=46, v1=92):
    P = notes.split()
    d = (t1 - t0) / len(P)
    for k, p in enumerate(P):
        for o in (0, 12):
            HAR.note(prog, N(p) + o, t0 + k * d, d * 1.5, v0 + (v1 - v0) * k / max(1, len(P) - 1))


# ------------------------------------------------------------------ diamonds
def diamonds():
    a = at("d1")
    tone(MEL, CEL, "G5 C6 E6 G6 C7", a + 0.1, 0.9, 74, 0.07)
    s = S(("d1", 1), ("d1", 103), 132, sw=0.62)
    F = form(s, "C6 Am7 Dm7 G7", "G7")
    funny(s, F, 0.9)
    mel(s, VIB, "r/1 G5/.5 E5/.5 C6/1 B5/.5 A5/.5 | r/1 E5/.5 C5/.5 A5/1 G5/1 | r/.5 F5/.5 A5/.5 C6/.5 E6/1 D6/1 | B5/.5 G5/.5 F5/.5 D5/.5 G5/1 r/1", 72)
    t = at("d1", 62)                                                          # bad news for your wallet
    tone(MEL, BSN, "G3 F#3 F3 E3", t, 0.22, 84, 0.20)
    boom(at("d1", 103), 100, "C2")
    s = S(("d1", 103), ("d1", 320), 126)
    F = form(s, "Cm Ab Fm G7", "G7")
    motor(s, F, 0.72, 1.0)
    mel(s, CEL, "C6/.5 Eb6/.5 G6/1 Eb6/.5 C6/.5 r/1 | C6/.5 Eb6/.5 Ab6/1 G6/.5 Eb6/.5 r/1 | F6/.5 Ab6/.5 C7/1 Ab6/.5 F6/.5 r/1 | B5/.5 D6/.5 F6/1 G6/2", 72)
    mel(s, HORN, " | | C4/1 F4/1 Ab4/2 | G4/2 B3/2", 74)
    hitt(at("d1", 218), v=96)
    hitt(at("d1", 268), "Ab1", "C4 Eb4 Ab4 C5", 92)
    t = at("d1", 320)
    stop(t - 0.03, at("d1", 356))
    tone(MEL, PIZZ, "C4 Eb4 F#3 G3 C3", at("d1", 357), 0.2, 86, 0.0)
    s = S(("d1", 358), ("d2", 1), 108, sw=0.64)                               # an agency: smooth lounge
    swing(s, form(s, "Cm7 F9 Bbmaj7 G7", "G7"), 0.92, EP)
    mel(s, SAX, "r/.5 G4/.5 Bb4/.5 C5/.5 Eb5/1.5 D5/.5 | C5/1 A4/1 r/1 F4/1 | D5/1.5 C5/.5 Bb4/2 | B4/1 D5/1 F5/1 r/1", 78)
    # the floor, the rules
    t = at("d2")
    boom(t + 0.02, 84, "C2", False)
    s = S(("d2", 1), ("d2", 108), 112, sw=0.60)
    funny(s, form(s, "Cm Fm Cm G7", "G7"), 0.85)
    mel(s, BSN, "r/1 C4/.5 B3/.5 C4/.5 G3/.5 Eb3/1 | Ab3/.5 G3/.5 Ab3/.5 C4/.5 F4/1 r/1 | Eb4/.5 D4/.5 C4/.5 G3/.5 C3/1 r/1 | G3/.5 B3/.5 D4/1 G3/1 r/1", 80, leg=0.7)
    s = S(("d2", 108), ("d2", 228), 96)                                       # up to the top: what is under the cloth?
    air(s, form(s, "Cm Ab Fm G7", "G7"), 1.0, TREM)
    mel(s, CEL, "G5/1 C6/.5 Eb6/.5 D6/2 | C6/1 Eb6/.5 Ab6/.5 G6/2 | F6/1 Ab6/1 G6/2", 66)
    boom(at("d2", 166), 74, "Ab1", False)
    for k in range(3):
        boom(at("d2", 200 + 15 * k), 50, "C2", False)
    s = S(("d2", 244), ("d2", 345), 118, sw=0.60)
    funny(s, form(s, "Cm Ab Dm7b5 G7", "G7"), 0.95)
    mel(s, CLAR, "r/1 C5/.5 Eb5/.5 G5/1 F#5/.5 G5/.5 | Ab5/1 G5/.5 Eb5/.5 C5/1 r/1 | r/1 D5/.5 F5/.5 Ab5/1 r/1", 76)
    t = at("d2", 311)                                                         # gravel
    tone(MEL, BSN, "C3", t, 0.5, 96)
    boom(t, 88, "C2", False)
    s = S(("d2", 345), ("d2", 456), 122)                                      # the rules
    motor(s, form(s, "Cm Ab Bb G7", "G7"), 0.72, 1.0)
    for k, f in enumerate((383, 395, 408, 420, 432)):
        tone(MEL, MARI, ("C4 G4", "Eb4 Bb4", "G4 D5", "Bb4 F5", "D5 A5")[k], at("d2", f), 0.3, 84)
    climb(at("d2", 440), at("d2", 462), "G3 B3 D4 F4 G4 B4", v0=60)
    step(at("d2", 462), 0)
    s = S(("d2", 484), ("b1", 1), 104)
    lab(s, form(s, "Cm G7"), 0.7, kick=False)


# ------------------------------------------------------------------ golden blood
def blood():
    s = S(("b1", 1), ("b1", 76), 116, sw=0.56)
    funny(s, form(s, "F C7 F C7", "C7"), 0.9)
    mel(s, FLUTE, "C5/.5 F5/.5 A5/1 G5/.5 F5/.5 C5/1 | E5/.5 G5/.5 Bb5/1 A5/.5 G5/.5 E5/1", 74)
    s = S(("b1", 76), ("b1", 192), 108, sw=0.58)
    funny(s, form(s, "Dm Gm A7 Dm", "A7"), 0.85)
    mel(s, CLAR, "r/1 A4/.5 D5/.5 F5/.5 E5/.5 D5/1 | r/1 G4/.5 Bb4/.5 D5/.5 C5/.5 Bb4/1 | A4/1 C#5/.5 E5/.5 G5/1 r/1 | F5/.5 E5/.5 D5/1 r/2", 70)
    t = at("b1", 194)
    boom(t, 84, "D2", False)
    tone(HAR, TREM, "D4 F4 G#4 B4", t, (238 - 194) / 30, 60)
    clock(t + 0.3, at("b1", 236), 0.25, 44)
    s = S(("b1", 238), ("b1", 312), 172, 3)                                   # by post through Europe: a little musette
    waltz(s, form(s, "Dm Dm A7 A7 Dm Gm A7 A7"), 1.0)
    mel(s, ACC, "A5/1 F5/1 D5/1 | F5/.5 E5/.5 D5/2 | C#5/1 E5/1 G5/1 | Bb5/1.5 A5/.5 G5/1 | F5/1 A5/1 D6/1 | Bb5/1 G5/1 D5/1 | C#5/.5 E5/.5 A5/2 | r/3", 82)
    s = S(("b1", 312), ("b1", 378), 110)
    for i, c in enumerate(form(s, "Dm Bb A7", "A7")):
        s.chord(HAR, TREM, i, 0, 4, voice(c, 55, 74, 4), 54 + 8 * i)
        for q in range(4):
            s.nt(RHY, PIZZ, i, q, 0.3, base(c) + 12, 72 + 5 * i)
    hitt(at("b1", 382), "D2", "D4 F4 G#4 B4", 92, 0.5, False)
    stop(at("b1", 400), at("b2", 1))
    # red cells
    s = S(("b2", 2), ("b2", 90), 118, sw=0.56)
    funny(s, form(s, "Bb Gm7 Cm7 F7", "F7"), 0.9, MARI)
    mel(s, VIB, "r/.5 D5/.5 F5/.5 Bb5/.5 A5/1 F5/1 | r/.5 D5/.5 G5/.5 Bb5/.5 A5/1 G5/1 | Eb5/.5 G5/.5 Bb5/1 C6/1 r/1", 70)
    s = S(("b2", 90), ("b2", 250), 112, sw=0.58)
    funny(s, form(s, "Gm Eb Cm D7", "D7"), 0.92, MARI)
    mel(s, CLAR, "G4/.5 Bb4/.5 D5/1 C5/.5 Bb4/.5 G4/1 | Bb4/.5 Eb5/.5 G5/1 F5/.5 Eb5/.5 Bb4/1 | C5/.5 Eb5/.5 G5/1 A5/.5 G5/.5 Eb5/1 | D5/1 F#5/1 A5/1 r/1", 70)
    hitt(at("b2", 166), "G1", "G4 Bb4 D5", 70, 0.25, False)
    t = at("b2", 252)                                                         # he misses all of them
    tone(MEL, VIB, "D6 C6 A5 F#5 Eb5 D5 C5 A4", t + 0.4, 0.4, 70, 0.13)
    s = S(("b2", 252), ("b2", 312), 84)
    air(s, form(s, "Gm Cm", "D7"), 1.0, TREM, None)
    s = S(("b2", 312), ("b3", 1), 104, sw=0.62)                               # 1961: an old record
    swing(s, form(s, "Gm6 Gm6 Cm7 D7", "D7"), 0.85, PIANO)
    mel(s, MTRPT, "r/1 D5/.5 Bb4/.5 G4/1 F#4/1 | G4/.5 A4/.5 Bb4/1 D5/2 | r/1 Eb5/.5 C5/.5 G4/1 A4/1", 74)
    stop(at("b2", 436), at("b3", 2))
    # golden blood
    t = at("b3", 3)
    tone(MEL, HARP, "G3 D4 G4 B4 D5 G5 B5 D6", t, 1.2, 84, 0.055)
    tone(MEL, GLOCK, "G5 B5 D6 G6", at("b3", 30), 0.9, 74, 0.07)
    s = S(("b3", 3), ("b3", 86), 92)
    air(s, form(s, "G Cmaj7 D7", "D7"), 1.05)
    s = S(("b3", 86), ("v1", 1), 100)
    air(s, form(s, "Em Cmaj7 G D7", "D7"), 1.1)
    mel(s, HORN, "B3/1 E4/1 G4/2 | E4/1 G4/1 B4/2 | D5/2 B4/1 G4/1 | A4/2 F#4/2", 78)
    # the vampire
    stop(at("v1") - 0.06, at("v1") + 0.01)
    t = at("v1", 2)
    for p in ("C3", "G3", "C4", "Eb4", "F#4"):
        HAR.note(CHURCH, N(p), t, 0.95, 88)
    tone(MEL, CHURCH, "C6 B5 C6 G5 F5 Eb5 D5 C5", t, 0.16, 92, 0.11)
    s = S(("v1", 31), ("b4", 1), 176, 3)
    waltz(s, form(s, "C Am Dm G7 C Am G7 C"), 1.05)
    mel(s, ACC, "E5/1 G5/1 C6/1 | A5/1.5 G5/.5 E5/1 | F5/1 A5/1 D6/1 | B5/1 G5/1 F5/1 | E5/.5 G5/.5 C6/2 | A5/1 C6/1 E6/1 | D6/1 B5/1 G5/1 | C6/3", 84)
    # a terrible deal
    hitt(at("b4", 3), "C2", "C4 Eb4 F#4 A4", 80, 0.4, False)
    s = S(("b4", 3), ("b4", 100), 104)
    funny(s, form(s, "Cm Fm G7 Cm", "G7"), 0.85)
    mel(s, CLAR, "G4/.5 C5/.5 Eb5/1 D5/.5 C5/.5 G4/1 | Ab4/.5 C5/.5 F5/1 Eb5/.5 C5/.5 Ab4/1 | B4/1 D5/1 F5/2", 72)
    s = S(("b4", 100), ("b4", 192), 92)
    for i, c in enumerate(form(s, "Cm Ab G7", "G7")):
        s.chord(HAR, TREM, i, 0, 4, voice(c, 50, 70, 4), 50 + 8 * i)
        for q in (0, 0.5, 2, 2.5):
            s.nt(RHY, SBASS, i, q, 0.3, 24, 92 if q in (0, 2) else 70)
    boom(at("b4", 193), 104, "C2")
    s = S(("b4", 193), ("b4", 322), 116)
    motor(s, form(s, "Cm Ab Eb Bb", "G7"), 0.72, 0.95, False)
    mel(s, STR, "G4/2 C5/2 | Eb5/2 C5/2 | Bb4/2 G4/2 | F5/2 D5/2", 74, leg=1.0)
    hitt(at("b4", 250), "Ab1", "C4 Eb4 Ab4 C5", 84, 0.5)
    s = S(("b4", 322), ("b5", 1), 100)
    air(s, form(s, "Cm G7", "G7"), 0.85, STR, None)
    for k in range(9):
        MEL.note(GLOCK, N(("C6", "D6", "Eb6", "G6", "C7", "Eb6", "G6", "D6", "C6")[k]), at("b4", 330) + 0.12 * k, 0.4, 60)
    # a careful life
    s = S(("b5", 1), ("b5", 92), 118, sw=0.56)
    for i, c in enumerate(form(s, "C Am F G7", "G7")):
        x = voice(c, 60, 74, 3)
        for q in (0, 1, 1.5, 2.5, 3):
            s.chord(HAR, NYLON, i, q, 0.4, x, 62, 0.012)
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 78)
        s.nt(RHY, BASS, i, 2, 0.9, base(c) + 7 if base(c) < 40 else base(c) - 5, 70)
        s.dr(STDK, i, 1, 39, 30)
        s.dr(STDK, i, 3, 39, 30)
    mel(s, WHIS, "E5/.5 G5/.5 C6/1 B5/.5 A5/.5 G5/1 | A5/.5 G5/.5 E5/1 C5/1 r/1 | F5/.5 A5/.5 C6/1 A5/.5 G5/.5 F5/1", 74)
    t = at("b5", 97)                                                          # what if he fell?
    stop(at("b5", 92), t)
    tone(MEL, XYL, "G6 F6 D6 B5 A5 F5 D5 B4 G4", t + 0.15, 0.12, 76, 0.055)
    boom(t + 0.72, 82, "G1", False)
    s = S(("b5", 128), ("b5", 218), 72, sw=0.56)                              # very, very carefully
    for i, c in enumerate(form(s, "C F G7", "G7")):
        for q in range(4):
            s.nt(RHY, TUBA, i, q, 0.35, base(c) + (0, 7, 0, 7)[q] - (12 if base(c) + 7 > 46 and q % 2 else 0), 78)
            s.chord(HAR, PIZZ, i, q + 0.5, 0.2, voice(c, 60, 74, 3), 56)
    mel(s, BSN, "C4/.5 r/.5 E4/.5 r/.5 G4/.25 F#4/.25 G4/.5 E4/1 | A4/.5 r/.5 F4/.5 r/.5 C4/1 r/1 | B3/.5 D4/.5 F4/.5 A4/.5 G4/1 r/1", 84, leg=0.6)
    s = S(("b5", 218), ("b5", 322), 168, 3)                                   # off to France
    waltz(s, form(s, "F F C7 C7 F Dm Gm C7"), 1.0)
    mel(s, ACC, "C5/1 F5/1 A5/1 | C6/1.5 A5/.5 F5/1 | E5/1 G5/1 Bb5/1 | D6/1 C6/1 Bb5/1 | A5/1 C6/1 F6/1 | D6/1 A5/1 F5/1 | G5/1 Bb5/1 D6/1 | C6/1 G5/1 E5/1", 80)
    s = S(("b5", 322), ("c1", 1), 96)                                         # nobody paid him: thank you, Thomas
    air(s, form(s, "F C Dm Bb C7", "C7"), 1.05)
    mel(s, CELLO, "A3/1 C4/1 F4/2 | E4/1 G4/1 C4/2 | D4/1 F4/1 A4/2 | Bb4/2 A4/1 G4/1", 84, leg=1.0)


# ------------------------------------------------------------------ the golden coin
def coin():
    stop(at("c1") - 0.05, at("c1") + 0.005)
    hitt(at("c1", 2), "C2", "C4 E4 G4 C5", 88)
    s = S(("c1", 2), ("c1", 100), 124, sw=0.64)
    swing(s, form(s, "C6 A7 Dm7 G7", "G7"), 0.9)
    mel(s, MTRPT, "r/1 G4/.5 A4/.5 C5/1 E5/1 | r/.5 G5/.5 E5/.5 C#5/.5 A4/2 | D5/.5 F5/.5 A5/1 F5/.5 D5/.5 r/1", 78)
    s = S(("c1", 100), ("c1", 286), 152, sw=0.64)                             # 1933: a stride piano for the mint
    F = form(s, "C6 C6 A7 A7 D9 G7 C6 G7", "G7")
    for i, c in enumerate(F):
        b = base(c)
        x = voice(c, 55, 72, 3)
        for q in (0, 2):
            s.nt(RHY, PIANO, i, q, 0.8, b if q == 0 else b + 7 if b < 40 else b - 5, 84)
            s.chord(HAR, PIANO, i, q + 1, 0.4, x, 62)
        s.dr(BRUK, i, 1, 40, 46)
        s.dr(BRUK, i, 3, 40, 46)
        s.dr(BRUK, i, 0, 36, 56)
        s.dr(BRUK, i, 2, 36, 50)
    mel(s, PIANO, "G5/.5 A5/.5 C6/.5 E6/.5 D6/.5 C6/.5 A5/1 | G5/.5 E5/.5 C5/.5 D5/.5 E5/1 r/1 | C#6/.5 A5/.5 G5/.5 E5/.5 C#5/1 E5/1 | G5/.5 F#5/.5 G5/.5 A5/.5 C#6/1 r/1 | "
           "D6/.5 C6/.5 A5/.5 F#5/.5 D5/1 F#5/1 | B5/.5 D6/.5 F6/.5 D6/.5 B5/1 G5/1 | C6/.5 E6/.5 G6/1 E6/.5 C6/.5 G5/1 | F5/.5 D5/.5 B4/.5 D5/.5 G5/1 r/1", 80, leg=0.85)
    stop(at("c1", 286), at("c1", 289))
    s = S(("c1", 289), ("c1", 362), 112)                                      # the president
    march(s, form(s, "Cm G7", "G7"), 0.95)
    mel(s, BRASS, "C4/.75 C4/.25 Eb4/1 G4/2 | F4/.5 Eb4/.5 D4/.5 B3/.5 G3/2", 78)
    hitt(at("c1", 364), "G1", "G3 B3 D4 F4", 104, 0.5)
    s = S(("c1", 400), ("c1", 440), 112, sw=0.6)
    funny(s, form(s, "Cm", "G7"), 0.8)
    tone(MEL, CEL, "G5 C6", at("c1", 408), 0.5, 76, 0.16)
    s = S(("c1", 441), ("c1", 506), 104)                                      # melted
    for i, c in enumerate(form(s, "Cm Fm", "G7")):
        for q in range(8):
            s.nt(RHY, CBASS, i, q * 0.5, 0.4, base(c), 88 if q % 2 == 0 else 66)
        s.chord(HAR, TREM, i, 0, 4, voice(c, 48, 66, 4), 66)
        s.chord(HAR, BRASS, i, 0, 1.6, voice(c, 48, 62, 3), 66)
    stop(at("c1", 500), at("c1", 508))
    s = S(("c1", 508), ("c2", 1), 116, sw=0.64)                               # on tiptoe out of the building
    main_theme(s, 0, s.n, 0.85, VIB, start=0)
    # decades of hunting
    hitt(at("c2", 2), v=92)
    s = S(("c2", 2), ("c2", 86), 138)
    motor(s, form(s, "Cm Cm Ab G7", "G7"), 0.85, 1.0)
    mel(s, BRASS, "C4/.5 r/.5 Eb4/.5 r/.5 F#4/.5 G4/1.5 | r/1 G4/.5 F#4/.5 F4/.5 Eb4/.5 C4/1 | Ab4/.5 G4/.5 F4/.5 Eb4/.5 C4/2 | D4/.5 F4/.5 Ab4/.5 B4/.5 G4/2", 74, leg=0.8)
    s = S(("c2", 88), ("c2", 158), 104)                                       # the king of Egypt
    for i, c in enumerate(form(s, "D D Eb D")):
        b = base(c)
        for q, nm, v in ((0, "dum", 1), (0.5, "tek", .7), (1.5, "tek", .7), (2, "dum", .9), (3, "tek", .8), (3.5, "ka", .5)):
            SAMP.append((s.t(i, q), nm, 0.8 * v, 0.1))
        s.nt(RHY, CBASS, i, 0, 3.8, b, 78)
        s.chord(HAR, TREM, i, 0, 4, voice(c, 55, 70, 3), 44)
    mel(s, 24, "D5/.5 Eb5/.5 F#5/.5 G5/.5 A5/1 G5/.5 F#5/.5 | Eb5/.5 F#5/.5 Eb5/.5 D5/.5 C5/.5 Eb5/.5 D5/1", 92, leg=0.9)
    mel(s, OBOE, "D5/.5 Eb5/.5 F#5/.5 G5/.5 A5/1 G5/.5 F#5/.5 | Eb5/.5 F#5/.5 Eb5/.5 D5/.5 C5/.5 Eb5/.5 D5/1", 56, leg=1.0)
    s = S(("c2", 161), ("c2", 262), 112, sw=0.62)                             # the agent: fingers and a bass
    F = form(s, "Cm6 Fm7 G7 Cm6", "G7")
    walk(s, F, 0, 92)
    for i in range(s.n):
        s.snap(i, 1, 1.0)
        s.snap(i, 3, 1.0)
        for k in range(4):
            s.dr(BRUK, i, k, 51, 44)
    mel(s, VIB, "r/1 G4/.5 Bb4/.5 G4/.5 F#4/.5 F4/.5 Eb4/.5 | r/1.5 Ab4/.5 C5/.5 Ab4/.5 F4/1 | B3/.5 D4/.5 F4/.5 Ab4/.5 G4/1 r/1", 76)
    hitt(at("c2", 263), "C2", "C4 Eb4 F#4 C5", 108)
    s = S(("c2", 263), ("c2", 334), 144)
    motor(s, form(s, "Cm Ab G7", "G7"), 1.0, 1.05)
    mel(s, TREM, "C5/.5 Eb5/.5 G5/.5 C6/.5 B5/.5 G5/.5 Eb5/.5 C5/.5", 74)
    stop(at("c2", 334), at("c2", 340))
    s = S(("c2", 340), ("c2", 428), 92)                                       # exactly one
    air(s, form(s, "Ab Eb", "G7"), 0.95)
    hitt(at("c2", 405), "C2", "C4 E4 G4 C5", 76, 0.9, False)
    tone(MEL, GLOCK, "C6 E6 G6 C7", at("c2", 406), 1.0, 76, 0.06)
    s = S(("c2", 462), ("c3", 1), 126)                                        # nineteen million
    motor(s, form(s, "F Dm Bb C7", "C7"), 0.8, 1.0)
    roll(at("c2", 480), at("c2", 524), 24, 84)
    hitt(at("c2", 526), "F1", "F4 A4 C5 F5", 100)
    mel(s, MTRPT, "|| F4/.5 A4/.5 C5/.5 F5/.5 A5/2 | G5/.5 F5/.5 E5/.5 C5/.5 G5/2", 78)
    # twenty bucks: a tarantella
    stop(at("c3") - 0.05, at("c3") + 0.005)
    s = S(("c3", 2), ("c3", 112), 190, 3)
    for i, c in enumerate(form(s, "Am Am E7 E7 Am Dm E7 Am")):
        b = base(c)
        x = voice(c, 57, 72, 3)
        s.nt(RHY, BASS, i, 0, 0.8, b, 86)
        for k in (1, 2):
            s.chord(HAR, NYLON, i, k, 0.4, x, 66, 0.006)
        for k in range(6):
            s.dr(STDK, i, k * 0.5, 54, 52 if k % 3 == 0 else 34)
    mel(s, DULC, "E5/.5 A5/.5 C6/.5 B5/.5 A5/.5 E5/.5 | C5/.5 E5/.5 A5/1 r/1 | D5/.5 G#5/.5 B5/.5 A5/.5 G#5/.5 D5/.5 | B4/.5 D5/.5 G#5/1 r/1 | E5/.5 A5/.5 C6/.5 E6/.5 D6/.5 C6/.5 | D6/.5 C6/.5 A5/.5 F5/.5 D5/1", 84)
    stop(at("c3", 110), at("c3", 116))
    tone(MEL, BSN, "E3 A2", at("c3", 116), 0.3, 90, 0.42)


# ------------------------------------------------------------------ the rhinos
def rhinos():
    step(at("r1", 6), 1)
    s = S(("r1", 30), ("r2", 1), 112)
    savanna(s, form(s, "G D7"), 0.7)
    hitt(at("r1", 36), "D2", "D4 F#4 A4 D5", 72, 0.4, False)
    s = S(("r2", 1), ("r2", 196), 106)                                        # Najin and Fatu
    savanna(s, form(s, "D G D A7", "A7"), 0.95)
    mel(s, OCAR, "A4/.5 D5/.5 F#5/1 E5/.5 D5/.5 A4/1 | B4/.5 D5/.5 G5/1 F#5/.5 E5/.5 D5/1 | F#5/.5 A5/.5 F#5/.5 E5/.5 D5/2 | C#5/1 E5/1 A4/2", 72)
    s = S(("r2", 196), ("r2", 264), 110)
    savanna(s, form(s, "Bm A7", "A7"), 1.0)
    s = S(("r2", 264), ("r3", 1), 116)                                        # bodyguards with rifles
    march(s, form(s, "Bm F#7", "A7"), 0.95)
    mel(s, TUBA, "B2/.5 D3/.5 F#3/.5 D3/.5 B2/1 r/1 | F#2/.5 A#2/.5 C#3/.5 E3/.5 F#3/1 r/1", 84)
    s = S(("r3", 1), ("r3", 100), 88)                                         # Sudan
    air(s, form(s, "D A Bm G", "A7"), 0.95, STR, NYLON)
    mel(s, CELLO, "F#4/1.5 E4/.5 D4/2 | C#4/1 E4/1 A3/2 | B3/1 D4/1 F#4/2", 78, leg=1.0)
    t = at("r3", 156)
    climb(at("r3", 104), t, "D4 E4 F#4 G4 G#4 A4", TREM, 40, 74)
    stop(t, t + 0.06)
    s = S(("r3", 160), ("r3", 224), 88, sw=0.56)                              # Tinder: slow and hot
    _soul(s, form(s, "Dmaj7 G9", "A7"), 1.0)
    mel(s, SAX, "r/.5 A4/.5 C#5/.5 D5/.5 F#5/1.5 E5/.5 | D5/.5 B4/.5 A4/1 r/2", 86)
    s = S(("r3", 224), ("r3", 392), 84, sw=0.56)
    _soul(s, form(s, "Dmaj7 G9 Em7 A7", "A7"), 0.82)
    for k, (f, c) in enumerate(((397, "D4 F#4 A4 D5"), (427, "E4 G#4 B4 E5"), (469, "F#4 A#4 C#5 F#5"))):
        hitt(at("r3", f), ("D2", "E2", "F#2")[k], c, 84, 0.3, False)
    s = S(("r3", 469), ("r4", 1), 96)
    savanna(s, form(s, "D A7"), 0.8)
    # he died
    stop(at("r4") - 0.12, at("r4") + 0.01)
    s = S(("r4", 1), ("r4", 150), 66)
    F = form(s, "Bm G Em", "A7")
    for i, c in enumerate(F):
        s.chord(HAR, STR, i, 0, 4, voice(c, 47, 68, 4), 54)
        s.nt(RHY, CBASS, i, 0, 3.9, base(c), 62)
        for k, j in enumerate((0, 1, 2, 1)):
            s.nt(HAR, PIANO, i, k, 1.2, voice(c, 59, 74, 3)[j], 50)
    mel(s, CELLO, "F#4/1.5 D4/.5 B3/2 | D4/1.5 C#4/.5 B3/2 | G4/1 F#4/1 E4/2", 86, leg=1.0)
    # not the end
    s = S(("r5", 1), ("r5", 60), 84)
    air(s, form(s, "G A7"), 0.8, STR, PIANO)
    s = S(("r5", 60), ("r5", 210), 112)
    lab(s, form(s, "Bm G D A", "A7"), 0.78, 0.95)
    mel(s, GLOCK, "F#5/.5 B5/.5 D6/1 C#6/.5 B5/.5 F#5/1 | G5/.5 B5/.5 D6/1 B5/.5 G5/.5 D5/1 | A5/.5 D6/.5 F#6/1 E6/.5 D6/.5 A5/1 | C#6/1 E6/1 A5/2", 58)
    s = S(("r5", 210), ("r5", 296), 112)
    lab(s, form(s, "D A Bm G", "A7"), 1.0, 1.08)
    mel(s, HORN, "D4/1 F#4/1 A4/2 | E4/1 A4/1 C#5/2 | D5/1.5 C#5/.5 B4/2", 80)
    for k in range(12):
        MEL.note(CEL, N("D5") + (0, 4, 7, 12, 16, 19, 24, 19, 16, 12, 7, 4)[k], at("r5", 246) + 0.11 * k, 0.3, 62)
    hitt(at("r5", 252), "D2", "D4 F#4 A4 D5", 78, 0.5, False)
    s = S(("r5", 296), ("r5", 394), 76)
    air(s, form(s, "Em Bm A", "A7"), 0.9, PADW, CEL)
    s = S(("r5", 394), ("e1", 1), 76)
    air(s, form(s, "G D Em A7", "A7"), 1.0)
    mel(s, CELLO, "B3/1 D4/1 G4/2 | F#4/1 A4/1 D4/2 | E4/1 G4/1 B4/2 | A4/2 C#5/2", 84, leg=1.0)


def _soul(s, F, g=1.0):
    for i, c in enumerate(F):
        x = voice(c, 54, 72, 4)
        b = base(c)
        s.chord(HAR, EP, i, 0, 1.4, x, 66 * g, 0.02)
        s.chord(HAR, EP, i, 2.5, 1.2, x, 54 * g, 0.02)
        for q, k in ((0, 0), (1.5, 0), (2, 7), (3.5, -1)):
            s.nt(RHY, FBASS, i, q, 0.6, b + (k if b + k < 47 else k - 12), 88 * g)
        s.dr(STDK, i, 0, 36, 78 * g)
        s.dr(STDK, i, 2.5, 36, 66 * g)
        s.dr(STDK, i, 1, 37, 66 * g)
        s.dr(STDK, i, 3, 37, 66 * g)
        for k in range(8):
            s.dr(STDK, i, k * 0.5, 42, (42 if k % 2 == 0 else 28) * g)
        s.snap(i, 1, 0.9 * g)
        s.snap(i, 3, 0.9 * g)


# ------------------------------------------------------------------ three ways to be the only one
def ones():
    step(at("e1", 4), 2)
    hitt(at("e1", 32), "Eb2", "Eb4 G4 Bb4 Eb5", 80, 0.4, False)
    s = S(("e1", 62), ("e2", 1), 120, sw=0.60)
    funny(s, form(s, "Eb Cm Fm Bb7", "Bb7"), 0.95)
    mel(s, CLAR, "G4/.5 Bb4/.5 Eb5/1 D5/.5 C5/.5 Bb4/1 | C5/.5 Eb5/.5 G5/1 F5/.5 Eb5/.5 C5/1 | Ab4/.5 C5/.5 F5/1 Eb5/.5 C5/.5 Ab4/1", 76)
    # the stamp
    s = S(("e2", 1), ("e2", 90), 96, sw=0.58)
    funny(s, form(s, "Gm Cm D7", "D7"), 0.85, HARPSI)
    mel(s, BSN, "G3/.5 Bb3/.5 D4/1 C#4/.5 D4/.5 Bb3/1 | C4/.5 Eb4/.5 G4/1 F4/.5 Eb4/.5 C4/1 | F#3/.5 A3/.5 C4/.5 D4/.5 F#3/1 r/1", 80, leg=0.75)
    s = S(("e2", 90), ("e2", 236), 116)                                       # British Guiana: fiddle and a small drum
    for i, c in enumerate(form(s, "G C G D7", "D7")):
        x = voice(c, 57, 72, 3)
        for q in (0, 1, 2, 3):
            s.chord(HAR, NYLON, i, q + 0.5, 0.3, x, 56, 0.008)
        s.nt(RHY, BASS, i, 0, 0.9, base(c), 84)
        s.nt(RHY, BASS, i, 2, 0.9, base(c) + 7 if base(c) < 40 else base(c) - 5, 74)
        for q, v in ((0, .8), (1, .5), (1.5, .6), (2, .7), (3, .6), (3.5, .5)):
            SAMP.append((s.t(i, q), "dum" if q in (0, 2) else "ka", 0.5 * v, -0.1))
    mel(s, FID, "D5/.5 G5/.5 B5/.5 A5/.5 G5/.5 D5/.5 B4/1 | C5/.5 E5/.5 G5/.5 E5/.5 C5/1 E5/1 | D5/.5 B4/.5 G4/.5 B4/.5 D5/1 G5/1 | F#5/.5 E5/.5 D5/.5 C5/.5 A4/2", 72)
    s = S(("e2", 236), ("e2", 292), 120)                                      # the ship
    waltz_ = form(s, "Em B7", "D7")
    for i, c in enumerate(waltz_):
        s.chord(HAR, ACC, i, 0, 1.8, voice(c, 55, 70, 3), 52)
        s.chord(HAR, ACC, i, 2, 1.8, voice(c, 55, 70, 3), 46)
        s.nt(RHY, TUBA, i, 0, 1.0, base(c), 78)
        s.nt(RHY, TUBA, i, 2, 1.0, base(c), 70)
    mel(s, ACC, "E5/.75 F#5/.25 G5/1 F#5/.5 E5/.5 B4/1 | D#5/.5 F#5/.5 B5/1 A5/.5 F#5/.5 D#5/1", 76)
    s = S(("e2", 292), ("e2", 348), 132)                                      # the newspaper prints
    for i, c in enumerate(form(s, "G D7")):
        for k in range(8):
            s.nt(HAR, XYL, i, k * 0.5, 0.2, voice(c, 67, 82, 3)[(0, 1, 2, 1)[k % 4]], 62)
            s.dr(STDK, i, k * 0.5, 76 if k % 2 else 77, 46)
        s.nt(RHY, TUBA, i, 0, 0.5, base(c), 84)
        s.nt(RHY, TUBA, i, 2, 0.5, base(c) + 7 if base(c) < 40 else base(c) - 5, 78)
    s = S(("e2", 348), ("e2", 510), 108, sw=0.56)                             # the schoolboy
    funny(s, form(s, "C Am Dm G7", "G7"), 0.85)
    mel(s, FLUTE, "G5/.5 E5/.5 C5/.5 E5/.5 G5/1 A5/.5 G5/.5 | E5/.5 C5/.5 A4/.5 C5/.5 E5/1 r/1 | F5/.5 A5/.5 D6/1 C6/.5 A5/.5 F5/1 | B5/.5 A5/.5 G5/.5 F5/.5 D5/1 r/1", 74)
    boom(at("e2", 512), 84, "G1", False)
    roll(at("e2", 540), at("e2", 566), 24, 80)                                # the auction
    s = S(("e2", 512), ("e2", 628), 122)
    motor(s, form(s, "Cm Ab Fm G7", "G7"), 0.72, 1.0)
    hitt(at("e2", 567), "C2", "C4 E4 G4 C5", 104)
    s = S(("e2", 628), ("e3", 1), 104)
    air(s, form(s, "Ab Bb C", "G7"), 1.0)
    mel(s, HORN, "C4/1 Eb4/1 Ab4/2 | D4/1 F4/1 Bb4/2 | C5/3 G4/1", 82)
    # a man with a second one: smoke and a muted trumpet
    stop(at("e3") - 0.04, at("e3") + 0.01)
    s = S(("e3", 1), ("e3", 142), 92, sw=0.64)
    F = form(s, "Cm6 Fm7 Dm7b5 G7", "G7")
    swing(s, F, 0.8, PIANO, 0.5)
    mel(s, MTRPT, "r/1 Eb5/.5 D5/.5 C5/1 G4/1 | r/.5 Ab4/.5 C5/.5 Eb5/.5 D5/1 C5/1 | F5/1 D5/.5 C5/.5 Ab4/2", 76, leg=1.0)
    s = S(("e3", 142), ("e3", 240), 100, sw=0.62)
    F = form(s, "Cm Cm/ G7".replace("Cm/", "Ab7"), "G7")
    walk(s, F, 0, 88)
    for i in range(s.n):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
    mel(s, CLAR, "r/.5 G4/.5 C5/.5 D5/.5 Eb5/.5 D5/.5 C5/1 | r/.5 Ab4/.5 C5/.5 Eb5/.5 Gb5/1 F5/1", 72)
    tone(MEL, GLOCK, "G5 C6 E6", at("e3", 219), 0.5, 70, 0.07)
    t, e = at("e3", 242), at("e3", 343)                                       # the cigar: it gets quieter and tighter
    for k, (p, q) in enumerate((("C4", "Eb4"), ("C4", "F4"), ("C4", "F#4"), ("B3", "G4"))):
        d = (e - t) / 4
        for x in (p, q):
            HAR.note(TREM, N(x), t + k * d, d * 1.02, 48 + 9 * k)
            HAR.note(TREM, N(x) + 12, t + k * d, d * 1.02, 40 + 9 * k)
        RHY.note(CBASS, N("C2"), t + k * d, d, 66 + 6 * k)
    clock(t, e, 0.42, 48)
    stop(at("e3", 341), at("e3", 346))
    hitt(at("e3", 386), "C2", "C4 Eb4 F#4 A4", 86, 0.6)                       # there's only one
    s = S(("e3", 420), ("e4", 1), 104, sw=0.64)
    main_theme(s, 0, s.n, 0.8, VIB, start=4)
    # the loneliest guy
    stop(at("e4") - 0.04, at("e4") + 0.01)
    s = S(("e4", 1), ("e4", 90), 116, 3)
    waltz(s, form(s, "Am Dm E7 Am Am Dm E7 E7", "E7"), 0.75, NYLON, None, False)
    mel(s, OBOE, "E5/2 C5/1 | D5/1.5 C5/.5 A4/1 | G#4/2 B4/1 | A4/3 | C5/2 E5/1 | F5/1.5 E5/.5 D5/1 | B4/3", 78, leg=1.0)
    s = S(("e4", 90), ("e4", 252), 104)                                       # South Africa, 1895
    savanna(s, form(s, "Am F C E7", "E7"), 0.9)
    mel(s, OCAR, "A4/.5 C5/.5 E5/1 D5/.5 C5/.5 A4/1 | F4/.5 A4/.5 C5/1 D5/.5 C5/.5 A4/1 | G4/.5 C5/.5 E5/1 G5/.5 E5/.5 C5/1 | B4/1 D5/1 E5/2", 70)
    s = S(("e4", 252), ("e4", 316), 108, sw=0.58)
    funny(s, form(s, "Am E7"), 0.85)
    tone(MEL, BSN, "E3 D#3 D3 A2", at("e4", 297), 0.2, 86, 0.16)
    s = S(("e4", 316), ("e4", 393), 92)                                       # before the dinosaurs
    for i, c in enumerate(form(s, "Am F", "E7")):
        s.chord(HAR, BRASS, i, 0, 1.7, voice(c, 45, 60, 3), 88)
        s.chord(HAR, BRASS, i, 2, 1.7, voice(c, 45, 60, 3), 80)
        s.chord(HAR, TREM, i, 0, 4, voice(c, 57, 74, 4), 56)
        for q in range(4):
            s.dr(ORCK, i, q, 36, 86 if q % 2 == 0 else 66)
            s.nt(RHY, CBASS, i, q, 0.8, base(c), 88)
    s = S(("e4", 393), ("e4", 482), 96, sw=0.56)                              # a male and no female
    _soul(s, form(s, "Fmaj7 G6", "E7"), 0.75)
    mel(s, CLAR, "A4/.5 C5/.5 E5/1 D5/.5 C5/.5 A4/1 | B4/.5 D5/.5 G5/1 r/2", 70)
    s = S(("e4", 482), ("e5", 1), 124)
    march(s, form(s, "Am E7"), 0.85)
    s = S(("e5", 1), ("e5", 190), 124)                                        # a hundred and thirty years
    march(s, form(s, "Am Dm G C F Dm E7 E7", "E7"), 0.95)
    mel(s, FLUTE, "A5/.75 A5/.25 C6/1 B5/.5 A5/.5 E5/1 | F5/.75 A5/.25 D6/1 C6/.5 A5/.5 F5/1 | G5/.75 B5/.25 D6/1 B5/.5 G5/.5 D5/1 | C6/.5 G5/.5 E5/.5 G5/.5 C6/2 | "
           "A5/.75 C6/.25 F6/1 E6/.5 C6/.5 A5/1 | D6/.5 C6/.5 A5/.5 F5/.5 D5/2 | E5/.5 G#5/.5 B5/.5 D6/.5 E6/2", 70, leg=0.85)
    mel(s, TUBA, "||| G2/1 E2/1 C2/2", 78)
    hitt(at("e5", 195), "A1", "A3 C4 D#4 F#4", 90, 0.4, False)                # nothing
    stop(at("e5", 208), at("e5", 230))
    s = S(("e5", 230), ("e5", 400), 108, sw=0.5)                              # always himself: a music box that repeats one bar
    F = form(s, "C C C C F C G7 C", "C")
    for i, c in enumerate(F):
        g = 0.7 + 0.04 * i
        for k, p in enumerate(("E5", "G5", "C6", "G5", "E5", "G5", "D6", "C6")):
            s.nt(MEL, MBOX, i, k * 0.5, 0.5, N(p) + (0 if c[0] == "C" else 1 if c[0] == "F" and p[0] == "E" else 0), 74 * g)
            if i >= 2:
                s.nt(MEL, CEL, i, k * 0.5 + 0.25, 0.4, N(p), 50 * g)
            if i >= 4:
                s.nt(HAR, PIZZ, i, k * 0.5, 0.3, N(p) - 12, 56 * g)
        s.nt(RHY, CBASS, i, 0, 1.8, base(c), 72)
        s.nt(RHY, CBASS, i, 2, 1.8, base(c), 62)
    s = S(("e5", 400), ("e5", 494), 84, 3)
    waltz(s, form(s, "Am Dm E7 Am", "Am"), 0.8, NYLON, None, False)
    mel(s, OBOE, "E5/2 C5/1 | D5/1.5 C5/.5 A4/1 | G#4/1 B4/1 D5/1 | C5/1 A4/2", 80, leg=1.0)
    s = S(("e5", 496), ("e6", 1), 92)                                         # Wood. John Medley Wood.
    for i, c in enumerate(form(s, "Am F", "E7")):
        s.chord(HAR, TREM, i, 0, 4, voice(c, 50, 70, 4), 48 + 5 * i)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 70)
    for f, p in ((554, "E4 A4 C5"), (605, "E4 A4 C5 E5")):
        boom(at("e5", f), 74, "A1", False)
        tone(MEL, MARI, p, at("e5", f), 0.6, 92)
        tone(MEL, CEL, p, at("e5", f), 1.2, 70)
    # the crystal
    stop(at("e6") - 0.04, at("e6") + 0.01)
    s = S(("e6", 1), ("e6", 60), 92)
    air(s, form(s, "Cmaj7 D"), 1.0, PADW, CEL)
    s = S(("e6", 60), ("e6", 195), 112)                                       # Myanmar: gongs and a pentatonic tune
    for i in range(s.n):
        for k, p in enumerate(("C4", "G4", "A4", "G4", "D5", "A4", "G4", "E4")):
            s.nt(HAR, MARI, i, k * 0.5, 0.4, N(p) + (0, 0, 2, -3)[i % 4] * 0, 66 if k % 2 == 0 else 50)
        s.nt(RHY, CBASS, i, 0, 3.5, N(("C2", "A1", "D2", "G1")[i % 4]), 76)
        SAMP.append((s.t(i, 0), "dum", 0.6, 0))
        SAMP.append((s.t(i, 1.5), "tek", 0.35, 0.2))
        SAMP.append((s.t(i, 2.5), "dum", 0.45, 0))
        SAMP.append((s.t(i, 3), "tek", 0.35, 0.2))
    mel(s, KOTO, "G5/.5 A5/.5 C6/1 A5/.5 G5/.5 E5/1 | D5/.5 E5/.5 G5/1 E5/.5 D5/.5 C5/1 | D5/.5 G5/.5 A5/1 C6/.5 A5/.5 G5/1 | E5/.5 D5/.5 C5/.5 A4/.5 G4/2", 84)
    tone(MEL, BSN, "G3 E3 D3 C3", at("e6", 200), 0.2, 82, 0.14)               # nothing special
    s = S(("e6", 228), ("e6", 295), 108, sw=0.56)
    funny(s, form(s, "Am F", "E7"), 0.85)
    mel(s, CLAR, "E5/.5 D#5/.5 E5/.5 C5/.5 A4/1 r/1 | F5/.5 E5/.5 C5/.5 A4/.5 F4/1 r/1", 74)
    s = S(("e6", 295), ("e6", 432), 116)
    lab(s, form(s, "Am F C E7", "E7"), 0.8, 1.05)
    mel(s, GLOCK, "E5/.5 A5/.5 C6/1 B5/.5 A5/.5 E5/1 | F5/.5 A5/.5 C6/1 D6/.5 C6/.5 A5/1 | G5/.5 C6/.5 E6/1 D6/.5 C6/.5 G5/1 | B5/1 D6/1 E6/2", 58)
    hitt(at("e6", 436), "A1", "A4 C#5 E5 A5", 84, 0.6, False)
    tone(MEL, HARP, "A4 C#5 E5 A5 C#6 E6 A6", at("e6", 437), 1.0, 80, 0.06)
    s = S(("e6", 436), ("e6", 556), 92)
    air(s, form(s, "A F#m D E7", "E7"), 1.05)
    mel(s, HORN, "A4/1 C#5/1 E5/2 | F#5/1.5 E5/.5 C#5/2 | D5/1 F#4/1 A4/2", 76)
    for f, r, c in ((561, "A1", "A4 C5 E5"), (592, "F1", "A4 C5 F5")):
        hitt(at("e6", f), r, c, 76, 0.35, False)
    s = S(("e6", 592), ("e7", 1), 108, sw=0.58)
    funny(s, form(s, "Dm E7"), 0.8)
    # the Earth cooks
    s = S(("e7", 1), ("e7", 172), 128, sw=0.56)
    funny(s, form(s, "C Am Dm G7 C F G7 G7", "G7"), 0.95, NYLON)
    mel(s, CLAR, "E5/.5 F5/.5 G5/1 C6/.5 B5/.5 A5/1 | C6/.5 A5/.5 E5/1 C5/1 r/1 | D5/.5 E5/.5 F5/1 A5/.5 G5/.5 F5/1 | D5/.5 F5/.5 B5/1 G5/1 r/1 | E5/.5 G5/.5 C6/.5 E6/.5 D6/1 C6/1", 78, leg=0.85)
    for k, f in enumerate((62, 82, 108)):
        tone(MEL, XYL, ("C6 G5", "D6 A5", "E6 C6")[k], at("e7", f), 0.2, 78, 0.07)
    s = S(("e7", 174), ("z1", 1), 88)
    air(s, form(s, "F Fm C", "G7"), 0.95)
    tone(MEL, GLOCK, "C6 E6 G6 C7", at("e7", 236), 0.8, 78, 0.05)


# ------------------------------------------------------------------ zero
def zero():
    s = S(("z1", 1), ("z1", 54), 112)
    climb(at("z1", 1), at("z1", 54), "C4 D4 Eb4 F4 F#4 G4 Ab4 B4", TREM, 42, 92)
    step(at("z1", 58), 3)
    s = S(("z1", 80), ("z2", 112), 104)
    lab(s, form(s, "Fm Db Ab C7", "C7"), 0.8)
    mel(s, CRYST, "C6/1 F6/1 Ab6/2 | Db6/1 F6/1 Ab6/2", 54)
    s = S(("z2", 112), ("z2", 272), 112, sw=0.58)                             # you can't dig it, you can't buy it
    funny(s, form(s, "Fm Bbm C7 Fm", "C7"), 0.9)
    mel(s, CLAR, "r/.5 C5/.5 F5/.5 Ab5/.5 G5/.5 F5/.5 C5/1 | r/.5 Db5/.5 F5/.5 Bb5/.5 Ab5/1 F5/1 | E5/.5 G5/.5 Bb5/.5 C6/.5 G5/2 | F5/1 C5/1 Ab4/1 r/1", 74)
    a, b = at("z2", 272), at("z2", 590)                                       # the cannon: a pulse that gets faster
    hitt(a, "F1", "F3 Ab3 C4 F4", 92)
    t, k = a, 0
    while t < b - 0.06:
        g = (t - a) / (b - a)
        d = 0.30 - 0.15 * g
        r = (0, -4, 1, -5)[min(3, int(g * 4))]
        RHY.note(SBASS, 29 + r + (12 if r < -1 else 0), t, d * 0.7, 74 + 30 * g)
        HAR.note(PIZZ, 65 + r + (0, 7, 3, 7)[k % 4], t, 0.15, 52 + 36 * g)
        HAR.note(PIZZ, 77 + r + (0, 7, 3, 7)[k % 4], t + d / 2, 0.15, 42 + 38 * g)
        HAR.note(EP, 77 + r + (3, 7, 12, 7)[k % 4], t + d / 2, 0.15, 40 + 20 * g)
        RHY.drum(STDK, 42, t + d / 2, 34 + 34 * g)
        if k % 2 == 0:
            RHY.drum(ORCK, 36, t, 62 + 30 * g)
        t, k = t + d, k + 1
    for j, c in enumerate(("Fm", "Db", "Gb", "C7")):
        u = (b - a) / 4
        for p in voice(c, 50, 70, 4):
            HAR.note(TREM, p, a + j * u, u * 1.02, 42 + 13 * j)
            if j > 1:
                HAR.note(BRASS, p, a + j * u, u * 0.9, 50 + 10 * j)
    boom(at("z2", 505), 100, "C2")
    stop(b - 0.02, at("z2", 618))
    tone(MEL, CEL, "C6 F6 A6", at("z2", 619), 1.0, 84, 0.05)                  # one atom
    HAR.note(STR, N("F4"), at("z2", 619), 1.6, 50)
    HAR.note(STR, N("C5"), at("z2", 619), 1.6, 50)
    tone(MEL, CEL, "D6 G6", at("z2", 646), 0.7, 66, 0.05)
    # and gone
    t = at("z3", 14)
    stop(t - 0.02, t + 0.35)
    tone(MEL, VIB, "B5 F5 D5 Ab4", t + 0.5, 0.5, 70, 0.12)
    s = S(("z3", 54), ("z3", 224), 92, sw=0.56)
    funny(s, form(s, "Fm Db Gm7b5 C7", "C7"), 0.75, MARI, drums=False)
    clock(at("z3", 60), at("z3", 222), 0.32, 40)
    mel(s, VIB, "r/1 C5/.5 Ab5/.5 G5/1 F5/1 | r/1 Ab5/.5 F5/.5 Db5/2 | Bb4/.5 Db5/.5 F5/1 E5/2", 64)
    s = S(("z3", 224), ("z3", 330), 96)
    lab(s, form(s, "Db Ab", "C7"), 0.85, kick=False)
    tone(MEL, XYL, "C6 C5", at("z3", 312), 0.1, 90, 0.07)                     # a blink
    s = S(("z3", 330), ("z4", 1), 84)
    air(s, form(s, "Fm Db Bbm", "C7"), 0.95, STR, None)
    for p in ("F3", "C4", "F4", "Ab4"):
        HAR.note(CHOIR, N(p), at("z3", 400), (500 - 400) / 30, 56)
    hitt(at("z3", 462), "F1", "F3 C4 F4 Ab4", 92, 1.0)
    # right?
    s = S(("z4", 1), ("z4", 62), 100)
    for i, c in enumerate(form(s, "F C")):
        s.chord(HAR, BRASS, i, 0, 3.5, voice(c, 53, 70, 4), 70)
        s.nt(RHY, CBASS, i, 0, 3.5, base(c), 76)
    stop(at("z4", 66), at("z4", 90))
    tone(MEL, BSN, "C4 B3", at("z4", 91), 0.25, 84, 0.26)
    s = S(("z4", 110), ("z4", 186), 96)
    for i, c in enumerate(form(s, "Fm Dbmaj7", "C7")):
        s.chord(HAR, TREM, i, 0, 4, voice(c, 53, 74, 4), 52 + 10 * i)
        s.nt(RHY, CBASS, i, 0, 3.8, base(c), 70)
        s.line(MEL, CEL, i, ("F5/1 Ab5/1 C6/2", "Db6/1 C6/1 Ab5/2", "G5/1 Bb5/1 E6/2")[i % 3], 64)
    s = S(("z4", 188), ("z4", 286), 116, sw=0.62)                             # we've been cheating
    F = form(s, "Fm6 Fm6 Db7 C7", "C7")
    walk(s, F, 0, 88)
    for i in range(s.n):
        s.snap(i, 1, 1.0)
        s.snap(i, 3, 1.0)
    mel(s, BSN, "r/.5 C4/.5 F4/.5 Ab4/.5 G4/.5 F4/.5 C4/1 | r/.5 D4/.5 F4/.5 Ab4/.5 G4/1 F4/1 | Db4/.5 F4/.5 Ab4/.5 B4/.5 Ab4/1 r/1", 80, leg=0.7)
    s = S(("z4", 286), ("g1", 1), 116)                                        # count everywhere: lift off
    motor(s, form(s, "F Db Eb C7", "C7"), 0.8, 1.05)
    mel(s, HORN, "F4/1 A4/1 C5/2 | Db5/1 Ab4/1 F4/2 | Eb5/1 G4/1 Bb4/2 | C5/2 E5/2", 86)
    roll(at("z4", 380), at("z4", 409), 24, 84)


# ------------------------------------------------------------------ space
def space():
    boom(at("g1", 2), 92, "D2")
    s = S(("g1", 2), ("g1", 105), 84)                                         # Neptune
    air(s, form(s, "D Bbmaj7 D", "A7"), 1.05, NEWAGE, HARP, 50, 74)
    pads(s, HAR, STR, form(s, "D Bbmaj7 D", "A7"), 0, 48, 55, 76)
    for k in range(18):
        MEL.note(CEL, N("D6") + (0, 7, 4, 12, 9, 2, 16, 7)[k % 8], at("g1", 55) + 0.11 * k + rnd.uniform(-.02, .02), 0.5, 44 + 2 * k)
    s = S(("g1", 105), ("g1", 152), 118, sw=0.56)                             # literally
    funny(s, form(s, "D A7"), 0.9)
    mel(s, WHIS, "F#5/.5 A5/.5 D6/1 B5/.5 A5/.5 F#5/1 | G5/.5 E5/.5 C#5/.5 E5/.5 A5/1 r/1", 76)
    s = S(("g1", 152), ("g1", 215), 108)
    motor(s, form(s, "Bm G", "A7"), 0.75, 0.95)
    s = S(("g1", 215), ("g1", 348), 76)                                       # the heart of a dead star
    F = form(s, "Bm G Em", "F#7")
    air(s, F, 1.0, CHOIR, HARP)
    for k in range(5):
        t = at("g1", 222 + 27 * k)
        boom(t, 52, "B1", False)
        boom(t + 0.22, 38, "B1", False)
    climb(at("g1", 350), at("g1", 440), "B3 D4 F#4 G4 B4 D5 F#5 A5", STR, 46, 88)
    roll(at("g1", 400), at("g1", 440), 16, 70)
    hitt(at("g1", 470), "A1", "A4 C#5 E5 A5", 84, 0.5)
    s = S(("g1", 470), ("g1", 524), 126)                                      # four beetles on a stage
    for i, c in enumerate(form(s, "A D", "E7")):
        x = voice(c, 57, 73, 3)
        for k in range(8):
            s.chord(HAR, 27, i, k * 0.5, 0.3, x, 74 if k % 2 == 0 else 58, 0.004)
            s.dr(STDK, i, k * 0.5, 46 if k % 2 else 42, 62)
        for q in (0, 1, 1.5, 2, 3, 3.5):
            s.nt(RHY, FBASS, i, q, 0.5, base(c) + (0, 0, 7, 4, 7, 9)[(0, 1, 1.5, 2, 3, 3.5).index(q)] - (12 if base(c) > 40 else 0) + (12 if base(c) < 33 else 0), 92)
        for q in (1, 3):
            s.dr(STDK, i, q, 38, 92)
            s.snap(i, q, 1.0)
        for q in (0, 2, 2.5):
            s.dr(STDK, i, q, 36, 92)
        for q in (0, 1, 2, 3):
            s.dr(STDK, i, q, 54, 52)
    mel(s, ORG, "E5/.5 E5/.5 C#5/.5 E5/.5 A5/1 F#5/1 | D5/.5 F#5/.5 A5/.5 F#5/.5 D5/1 E5/1", 80)
    s = S(("g1", 524), ("g2", 1), 116, sw=0.64)                               # the jewelry store
    swing(s, form(s, "D6 Bm7 Em7 A7", "A7"), 0.9, EP)
    mel(s, VIB, "A5/.5 F#5/.5 D6/1 B5/.5 A5/.5 F#5/1 | D5/.5 F#5/.5 B5/1 A5/2", 72)
    # not there either
    t = at("g2", 2)
    boom(t, 72, "E2", False)
    s = S(("g2", 2), ("g2", 76), 76)
    air(s, form(s, "Em C"), 0.9, PADW, CEL)
    for f, r, c, g in ((84, "E2", "E4 G4 B4", 74), (118, "D2", "D4 F#4 A4", 78)):
        hitt(at("g2", f), r, c, g, 0.3, False)
        tone(MEL, BSN, "E3 D#3" if r == "E2" else "D3 C#3", at("g2", f + 14), 0.2, 72, 0.18)
    s = S(("g2", 142), ("g2", 240), 120)
    motor(s, form(s, "Am F Dm E7", "E7"), 0.75, 1.0)
    for k in range(20):
        MEL.note(XYL, N("A5") - (0, 3, 5, 7, 10, 12)[k % 6], at("g2", 172) + 0.10 * k, 0.1, 50 + 2 * k)
    # the recipe: every ingredient brings its instrument
    t0 = at("g2", 242)
    s = S(("g2", 242), ("g2", 400), 104)
    F = form(s, "C G Am F C G F G", "G7")
    add = [at("g2", f) for f in (265, 289, 309, 352)]
    for i, c in enumerate(F):
        x = voice(c, 60, 77, 3)
        for k in range(8):
            t = s.t(i, k * 0.5)
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, x[(0, 1, 2, 1)[k % 4]], 66)
            if t > add[0]:
                s.nt(HAR, HARP, i, k * 0.5, 0.8, x[(2, 0, 1, 2)[k % 4]] + 12, 56)
            if t > add[2]:
                s.nt(HAR, GLOCK, i, k * 0.5, 0.3, x[(0, 2, 1, 2)[k % 4]] + 12, 38)
        if s.t(i) > add[1] - 0.5:
            s.chord(HAR, STR, i, 0, 4, voice(c, 50, 70, 4), 58 + 4 * i)
        if s.t(i) > add[2] - 0.5:
            s.nt(RHY, BASS, i, 0, 1.6, base(c), 86)
            s.nt(RHY, BASS, i, 2, 1.6, base(c), 76)
            for q in range(4):
                s.dr(ORCK, i, q, 36, 52 + 6 * i)
    roll(at("g2", 356), at("g2", 398), 16, 84)
    del t0
    boom(at("g2", 401), 96, "C2")
    s = S(("g2", 401), ("g2", 510), 84)                                       # one place
    F = form(s, "C G Am F", "G7")
    air(s, F, 1.15, STR, HARP, 52, 79)
    mel(s, HORN, "E4/1 G4/1 C5/2 | D5/1.5 B4/.5 G4/2 | C5/1 E5/1 A4/2 | F4/1 A4/1 C5/2", 88)
    mel(s, STR, "E5/1 G5/1 C6/2 | D6/1.5 B5/.5 G5/2 | C6/1 E6/1 A5/2", 70, leg=1.0)
    hitt(at("g2", 513), "C2", "C4 E4 G4 C5 E5", 92, 1.1)
    tone(MEL, HARP, "C5 E5 G5 C6 E6 G6 C7", at("g2", 513), 1.2, 78, 0.06)


# ------------------------------------------------------------------ wood
def wood():
    step(at("h1", 4), 4)
    roll(at("h1", 44), at("h1", 100), 18, 92)                                 # drum roll in the dark
    for p in ("G3", "B3", "D4", "F4", "Ab4"):
        HAR.note(TREM, N(p), at("h1", 44), (100 - 44) / 30, 66)
    hitt(at("h1", 101), "C2", "C4 E4 G4 C5", 108, 0.9)
    tone(MEL, CHOIR, "C5 E5 G5", at("h1", 101), 1.5, 78)
    stop(at("h1", 148), at("h1", 154))
    tone(MEL, WOODB, "C5 C5", at("h1", 180), 0.1, 108, 0.16)                  # a piece of wood: tock tock
    tone(MEL, BSN, "G3 C3", at("h1", 196), 0.25, 88, 0.22)
    tone(MEL, WOODB, "C5", at("h2", 9), 0.1, 104)
    tone(MEL, WOODB, "G4", at("h2", 30), 0.1, 112)
    s = S(("h2", 54), ("h2", 308), 126)
    F = form(s, "C F C G7 C Am D7 G7", "G7")
    folk(s, F, 0.95)
    mel(s, FID, "E5/.5 G5/.5 A5/.5 G5/.5 E5/.5 D5/.5 C5/1 | A5/.5 C6/.5 A5/.5 F5/.5 A5/1 G5/1 | E5/.5 G5/.5 C6/.5 G5/.5 E5/1 C5/1 | D5/.5 B4/.5 G4/.5 B4/.5 D5/1 r/1 | "
           "E5/.5 E5/.5 G5/.5 A5/.5 C6/1 A5/.5 G5/.5 | E5/.5 C5/.5 A4/.5 C5/.5 E5/2 | F#5/.5 A5/.5 D6/.5 A5/.5 F#5/1 D5/1 | G5/.5 F5/.5 D5/.5 B4/.5 G4/2", 76)
    stop(at("h2", 306), at("h2", 311))
    s = S(("h2", 311), ("h3", 1), 76)                                         # one splinter in the whole universe
    F = form(s, "C Em F Fm C G", "G7")
    air(s, F, 1.1, STR, HARP, 52, 79)
    mel(s, CELLO, "G4/2 E4/2 | G4/1 B4/1 E4/2 | A4/1.5 G4/.5 F4/2 | Ab4/2 F4/2 | G4/1 C5/1 E5/2", 84, leg=1.0)
    for k in range(10):
        MEL.note(CEL, N("C6") + (0, 4, 7, 11, 12, 16, 12, 7, 4, 0)[k], at("h2", 400) + 0.2 * k, 0.8, 50)
    # cheese: a polka
    stop(at("h3") - 0.05, at("h3") + 0.005)
    tone(MEL, TUBA, "C3 G2", at("h3", 7), 0.25, 92, 0.30)
    s = S(("h3", 31), ("h3", 133), 136, 2)
    for i, c in enumerate(form(s, "C C G7 G7 C F G7 C", "G7")):
        s.nt(RHY, TUBA, i, 0, 0.5, base(c), 92)
        s.chord(HAR, ACC, i, 0.5, 0.3, voice(c, 60, 74, 3), 62)
        s.nt(RHY, TUBA, i, 1, 0.5, base(c) + 7 if base(c) < 40 else base(c) - 5, 82)
        s.chord(HAR, ACC, i, 1.5, 0.3, voice(c, 60, 74, 3), 58)
        s.dr(BRUK, i, 0, 36, 70)
        s.dr(BRUK, i, 0.5, 38, 46)
        s.dr(BRUK, i, 1, 36, 64)
        s.dr(BRUK, i, 1.5, 38, 50)
    mel(s, CLAR, "G5/.5 E5/.5 G5/.5 C6/.5 | B5/.5 A5/.5 G5/1 | F5/.5 D5/.5 F5/.5 B5/.5 | A5/.5 G5/.5 F5/1 | E5/.5 G5/.5 C6/.5 E6/.5 | D6/.5 C6/.5 A5/1 | G5/.5 F5/.5 D5/.5 B4/.5", 82, leg=0.8)
    t = at("h3", 134)                                                         # and it melts
    stop(t - 0.02, t)
    for k, p in enumerate(("G4", "F#4", "F4", "E4", "Eb4", "D4", "Db4", "C4")):
        MEL.note(57, N(p) - 12, t + 0.07 * k, 0.09, 88)
    tone(MEL, TUBA, "C2", t + 0.62, 0.35, 100)
    # your table
    s = S(("h4", 1), ("h4", 108), 124)
    folk(s, form(s, "G C G D7", "D7"), 0.85)
    mel(s, MARI, "D5/.5 G5/.5 B5/1 A5/.5 G5/.5 D5/1 | E5/.5 G5/.5 C6/1 B5/.5 G5/.5 E5/1 | D5/.5 B4/.5 D5/.5 G5/.5 F#5/1 r/1", 76)
    hitt(at("h4", 110), "E2", "E4 G4 B4 D#5", 70, 0.4, False)
    s = S(("h4", 110), ("h4", 192), 108, sw=0.56)                             # the alien
    F = form(s, "Em C F#7", "B7")
    funny(s, F, 0.85, MARI)
    _theremin(s, ("E5/1.5 G5/.5 B5/1.5 A#5/.5", "C6/1 B5/1 G5/2", "A#5/1 C#6/1 E6/1 C#6/1", "D#6/2 B5/2"), 66)
    s = S(("h4", 194), ("h4", 226), 110)
    climb(at("h4", 194), at("h4", 226), "B3 D#4 F#4 A4 B4 D#5", TREM, 50, 84)
    s = S(("h4", 226), ("h4", 280), 100)                                      # a museum: harpsichord and trumpets
    for i, c in enumerate(form(s, "D A7", "A7")):
        x = voice(c, 60, 76, 3)
        for k in range(16):
            s.nt(HAR, HARPSI, i, k * 0.25, 0.25, (x + [x[1] + 12])[(0, 1, 2, 3, 2, 1, 0, 1)[k % 8]], 72 if k % 4 == 0 else 56)
        for q in (0, 2):
            s.nt(RHY, CELLO, i, q, 1.6, base(c) + 12, 78)
    mel(s, 56, "D5/.75 E5/.25 F#5/1 A5/1 F#5/1 | E5/.5 D5/.5 C#5/.5 B4/.5 A4/2", 76)
    hitt(at("h4", 282), "D2", "D4 F4 A4 D5", 96, 0.3)
    s = S(("h4", 282), ("h5", 1), 120)
    motor(s, form(s, "Dm A7"), 0.85, 0.9)
    mel(s, BRASS, "D4/.5 r/.5 F4/.5 r/.5 G#4/.5 A4/1.5", 78, leg=0.7)
    # a chair
    s = S(("h5", 1), ("h5", 88), 116, sw=0.56)
    funny(s, form(s, "Em Am B7", "B7"), 0.9, MARI)
    _theremin(s, ("B5/1 G5/1 E5/2", "C6/1 A5/1 E5/2", "D#5/1 F#5/1 A5/1 F#5/1"), 62)
    stop(at("h5", 88), at("h5", 104))
    hitt(at("h5", 106), "G1", "G4 B4 D5 G5", 92, 0.4)
    s = S(("h5", 106), ("h6", 1), 126)
    folk(s, form(s, "G D7"), 1.0)
    mel(s, FID, "G5/.5 B5/.5 D6/.5 B5/.5 G5/1 D5/1", 82)
    # one more thing
    stop(at("h6") - 0.06, at("h6") + 0.005)
    s = S(("h6", 2), ("h6", 78), 96)
    air(s, form(s, "C Am", "G7"), 0.95)
    step(at("h6", 52), 4)
    s = S(("h6", 78), ("h6", 166), 100)
    folk(s, form(s, "C Em F G7", "G7"), 0.75, False)
    mel(s, FLUTE, "G5/1 E5/1 C6/2 | B5/1 G5/1 E5/2 | A5/1 C6/1 A5/1 G5/1", 66)
    roll(at("h6", 166), at("h6", 184), 30, 90)
    hitt(at("h6", 186), "C2", "C4 E4 G4 C5", 98, 0.5)
    tone(MEL, GLOCK, "C6 E6 G6 C7", at("h6", 187), 0.8, 78, 0.05)
    s = S(("h6", 205), ("h6", 236), 112)
    folk(s, form(s, "F G7"), 0.9)
    stop(at("h6", 236), at("h6", 239))
    tone(MEL, WOODB, "G4 C5", at("h6", 241), 0.1, 112, 0.30)                  # be - wood
    s = S(("h6", 262), ("h6", 378), 126)
    F = form(s, "C F C G7", "C")
    folk(s, F, 1.0)
    mel(s, FID, "E5/.5 G5/.5 A5/.5 G5/.5 E5/.5 D5/.5 C5/1 | A5/.5 C6/.5 A5/.5 F5/.5 A5/1 G5/1 | E5/.5 G5/.5 C6/.5 G5/.5 E5/1 C5/1 | D5/.5 B4/.5 G4/.5 B4/.5 C5/1 r/1", 84)
    mel(s, WHIS, "E5/.5 G5/.5 A5/.5 G5/.5 E5/.5 D5/.5 C5/1 | A5/.5 C6/.5 A5/.5 F5/.5 A5/1 G5/1 | E5/.5 G5/.5 C6/.5 G5/.5 E5/1 C5/1 | D5/.5 B4/.5 G4/.5 B4/.5 C5/1 r/1", 62, 1)


def _theremin(s, L, v):
    """a whistle that slides and trembles: the alien's voice in the band"""
    for i in range(s.n):
        s.line(MEL, WHIS, i, L[i % len(L)], v, 0, 1.06)
        s.line(MEL, VOX, i, L[i % len(L)], v * 0.55, 0, 1.06)


if __name__ == "__main__":
    M3.main((M6.hook, diamonds, blood, coin, rhinos, ones, zero, space, wood))
