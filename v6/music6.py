"""Original score for the hook of video 6, written to the picture and played by FluidSynth (MuseScore_General soundfont, MIT).
  python3 v6/music6.py            -> renders6/audio/music.wav"""
import os
import sys

os.environ["VID"] = "6"
R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(R_, "v3"), os.path.join(R_, "v4")]
import music3 as M3  # noqa: E402
from music3 import *  # noqa: E402,F401,F403
from music3 import CUTS, HAR, MEL, N, RHY, SAMP, Sec, ch, voice  # noqa: E402,F401


def at(f):
    return (f - 1) / 30


WAVE, R1, R2, GEM, ONE, ATOM, BOOM, ZERO, UP, PULL, CUT = (at(f) for f in (50, 133, 142, 203, 233, 301, 391, 408, 451, 555, 571))


def tone(S, prog, notes, t, d, v, step=0.0):
    for k, p in enumerate(notes.split()):
        S.note(prog, N(p), t + step * k, d, v)


def boom(t, v=112, p="C2", cym=True):
    RHY.note(TIMP, N(p) + 12, t, 1.6, v)                                       # noqa: F405
    RHY.note(CBASS, N(p), t, 1.6, v * 0.9)                                     # noqa: F405
    RHY.drum(ORCK, 36, t, v)                                                   # noqa: F405
    if cym:
        RHY.drum(ORCK, 49, t, v * 0.55, 2.0)                                   # noqa: F405


base = lambda c, k=5: (36 if ch(c)[0] < k else 24) + ch(c)[0]  # noqa: E731


def motor(s, form, g0=0.75, g1=1.0, snaps=True, bass=True):
    """low strings and pizzicato that never stop"""
    for i, c in enumerate(form):
        x = voice(c, 48, 64, 3)
        g = g0 + (g1 - g0) * i / max(1, len(form) - 1)
        for k in range(8 if s.m == 2 else 16):
            q = k * 0.25
            s.nt(HAR, STR, i, q, 0.20, x[(0, 1, 2, 1, 0, 2, 1, 2)[k % 8]], (82 if k % 4 == 0 else 56) * g)              # noqa: F405
            s.nt(HAR, PIZZ, i, q, 0.20, x[(0, 1, 2, 1, 0, 2, 1, 2)[k % 8]] + 12, (70 if k % 4 == 0 else 44) * g)        # noqa: F405
        if bass:
            for q, v in ((0, 104), (1.5, 74), (2, 92), (3.5, 70)):
                if q < s.m:
                    s.nt(RHY, SBASS, i, q, 0.42, base(c), v * g)               # noqa: F405
        for q, v in ((0, 104), (1.75, 54), (2, 90), (3.25, 50)):
            if q < s.m:
                s.dr(ORCK, i, q, 36, v * g)                                    # noqa: F405
        for k in range(2 * s.m):
            s.dr(STDK, i, k * 0.5 + 0.25, 42, 46 * g)                          # noqa: F405
        if snaps:
            for q in range(1, s.m, 2):
                s.snap(i, q, 0.9)


def hook():
    # everyone on Earth: one wide chord that grows with the picture
    for p, v in (("C3", 60), ("G3", 58), ("C4", 56), ("Eb4", 56), ("G4", 52)):
        HAR.note(STR, N(p), 0.0, WAVE - 0.1, v)                                # noqa: F405
    for k in range(6):
        MEL.note(PIZZ, N("C5 Eb5 G5 C6 Eb6 G6".split()[k]), 0.16 + k * 0.23, 0.2, 52 + 6 * k)                            # noqa: F405
    for k in range(7):
        RHY.drum(ORCK, 59, 0.0 + k * 0.23, 24 + 8 * k, 0.5)                    # noqa: F405
    # the wave
    boom(WAVE, 112)
    s = Sec(WAVE, R1, 3, 2, 0.5, 0.002)
    motor(s, ["Cm", "Ab", "G7"], 0.70, 0.9)
    tone(MEL, TREM, "C5", WAVE + 1.1, R1 - WAVE - 1.2, 54)                     # noqa: F405
    tone(MEL, CEL, "G5 C6 Eb6 G6", at(84), 0.8, 78, 0.07)                      # noqa: F405
    # two rhinos
    boom(R1, 120)
    boom(R2, 106, "C2", False)
    tone(HAR, BRASS, "C3 G3 C4 Eb4", R1, 0.35, 92)                             # noqa: F405
    s = Sec(R1, ATOM, 3, 4, 0.5, 0.003)
    form = ["Cm", "Fm", "G7"]
    for i, c in enumerate(form):
        for q, d, k in ((0, .5, 0), (1, .5, 7), (1.5, .4, 3), (2, .5, 0), (3, .5, 7), (3.5, .4, 11 if i == 2 else 10)):
            s.nt(RHY, SBASS, i, q, d, base(c) + k - (12 if base(c) + k > 47 else 0), 92)                                 # noqa: F405
            s.nt(RHY, CBASS, i, q, d, base(c) + k - (12 if base(c) + k > 47 else 0), 84)                                 # noqa: F405
        for q in (0, 2):
            s.dr(ORCK, i, q, 36, 88)                                           # noqa: F405
        for q in (1, 3):
            s.snap(i, q, 1.0)
        for k in range(8):
            s.dr(STDK, i, k * 0.5 + 0.25, 42, 44)                              # noqa: F405
        x = voice(c, 60, 76, 3)
        for q in (0.5, 1.5, 2.5, 3.5):
            for p in x:
                s.nt(HAR, PIZZ, i, q, 0.2, p, 62)                              # noqa: F405
    s.line(MEL, BSN, 0, "r/1 C3/.5 Eb3/.5 G3/.5 F#3/.5 G3/1", 88)              # noqa: F405
    s.line(MEL, CEL, 1, "r/1 C6/.25 Ab5/.25 F5/.25 C6/.25 F6/.5 C6/.5 Ab5/1", 78)                                        # noqa: F405
    s.line(MEL, CEL, 2, "B5/.25 D6/.25 F6/.25 G6/.25 B6/1", 74)                # noqa: F405
    tone(HAR, TREM, "G3 B3 D4 F4 G4", s.t(2, 1), ATOM - s.t(2, 1), 62)         # noqa: F405
    # the atom: a pulse that gets faster and faster
    boom(ATOM, 104, "C2", False)
    t, d = ATOM, 0.30
    k = 0
    while t < BOOM - 0.05:
        g = (t - ATOM) / (BOOM - ATOM)
        RHY.note(SBASS, N("C2"), t, d * 0.7, 66 + 40 * g)                      # noqa: F405
        HAR.note(PIZZ, N(("C4", "G4", "Eb4", "F#4")[k % 4]), t, 0.15, 56 + 40 * g)                                       # noqa: F405
        HAR.note(PIZZ, N(("C5", "G5", "Eb5", "F#5")[k % 4]), t + d / 2, 0.15, 44 + 40 * g)                               # noqa: F405
        RHY.drum(STDK, 42, t + d / 2, 30 + 40 * g)                             # noqa: F405
        t, k = t + d, k + 1
        d = 0.30 - 0.17 * min(1, (t - ATOM) / (BOOM - ATOM))
    for p, v in (("C3", 50), ("F#3", 50), ("C4", 52)):
        HAR.note(TREM, N(p), ATOM, BOOM - ATOM, v)                             # noqa: F405
    for p in ("Eb4", "A4", "C5"):
        HAR.note(TREM, N(p), ATOM + 1.5, BOOM - ATOM - 1.5, 62)                # noqa: F405
    boom(BOOM, 118)
    CUTS.append((BOOM + 0.22, at(424)))
    # through the zero
    for p in ("C4", "G4", "C5", "Eb5"):
        HAR.note(STR, N(p), at(424), UP - at(424), 62)                         # noqa: F405
    tone(MEL, HARP, "C4 Eb4 G4 C5 Eb5 G5 C6 Eb6", at(430), 0.8, 74, 0.075)     # noqa: F405
    # the way up
    boom(UP, 112)
    s = Sec(UP, PULL, 4, 2, 0.5, 0.002)
    motor(s, ["Cm", "Ab", "Bb", "G7"], 0.80, 1.05)
    s.line(MEL, HORN, 0, "C4/.5 Eb4/.5 G4/1", 84)                              # noqa: F405
    s.line(MEL, HORN, 1, "C4/.5 Eb4/.5 Ab4/1", 88)                             # noqa: F405
    s.line(MEL, BRASS, 2, "D4/.5 F4/.5 Bb4/1", 92)                             # noqa: F405
    s.line(MEL, BRASS, 3, "D4/.5 G4/.5 B4/1", 98)                              # noqa: F405
    for p in ("G3", "B3", "D4", "F4", "Ab4", "B4", "D5"):
        HAR.note(TREM, N(p), PULL, CUT - PULL, 96)                             # noqa: F405
    for k in range(9):
        RHY.note(TIMP, N("G2"), PULL + k * (CUT - PULL) / 9, 0.1, 60 + 6 * k)  # noqa: F405
    CUTS.append((CUT - 0.01, CUT + 0.02))
    boom(CUT + 0.03, 92, "C2", False)


if __name__ == "__main__":
    M3.main((hook,))
