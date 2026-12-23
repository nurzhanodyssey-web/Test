"""Original score for video 3, written note by note here and played by FluidSynth (MuseScore_General soundfont, MIT).

  python3 v3/music3.py            -> renders3/audio/music.wav
Every story has its own style; the bars of each section are stretched a little so that it starts and
ends exactly on the shot it belongs to."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json
import os
import re
import struct
import subprocess
import sys

import numpy as np
import soundfile as sf
from scipy import signal

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
OUT = f"{R}/{REN}/audio"
FONT = "/usr/share/sounds/sf3/MuseScore_General_Full.sf3"
TL = json.load(open(f"{R}/{PROJ}/timeline.json"))
SH = {s["id"]: s for s in TL}
T0 = {s["id"]: s["f0"] / 24 for s in TL}
TOTAL = TL[-1]["f1"] / 24
rnd = np.random.default_rng(7)


def wt(sid, word, k=0, end=False):
    q = [x for x in SH[sid]["words"] if x[0].lower().lstrip('"“‘\'(').startswith(word.lower())]
    x = q[min(k, len(q) - 1)]
    return T0[sid] + (x[2] if end else x[1])


# ------------------------------------------------------------------ pitch and chord helpers
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
Q = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "maj7": (0, 4, 7, 11), "m6": (0, 3, 7, 9), "6": (0, 4, 7, 9),
     "m9": (0, 3, 7, 10, 14), "9": (0, 4, 7, 10, 14), "13": (0, 4, 10, 14, 21), "7b9": (0, 4, 7, 10, 13), "dim7": (0, 3, 6, 9), "sus4": (0, 5, 7),
     "5": (0, 7), "m7b5": (0, 3, 6, 10), "maj9": (0, 4, 7, 11, 14)}


def N(s):
    m = re.match(r"([A-G])([#b]?)(-?\d)$", s)
    return PC[m[1]] + (m[2] == "#") - (m[2] == "b") + 12 * (int(m[3]) + 1)


def ch(s):
    """'Cm7' -> (root pitch class, intervals)"""
    m = re.match(r"([A-G])([#b]?)(.*)$", s)
    return (PC[m[1]] + (m[2] == "#") - (m[2] == "b")) % 12, Q[m[3]]


def voice(c, lo, hi, n=4, near=None):
    """close voicing of a chord with all notes inside lo..hi, centred near the previous one"""
    r, iv = ch(c)
    pcs = [(r + i) % 12 for i in iv]
    if len(pcs) > n:
        pcs = [p for p in pcs if p != r][-n:] if n < 4 else pcs[1:] if len(pcs) > 4 else pcs
    best = None
    for base in range(lo, hi - 8):
        if base % 12 not in pcs:
            continue
        v, p = [base], base
        while len(v) < min(n, len(pcs)):
            p += 1
            if p % 12 in pcs and p % 12 not in [x % 12 for x in v]:
                v.append(p)
            if p > hi + 12:
                break
        if v[-1] > hi:
            continue
        score = abs(np.mean(v) - (near if near is not None else (lo + hi) / 2))
        if best is None or score < best[0]:
            best = (score, v)
    return best[1] if best else [lo + (p - lo) % 12 for p in pcs[:n]]


# ------------------------------------------------------------------ midi
class Midi:
    def __init__(self):
        self.ev, self.use, self.cur = [], {}, {}

    def chan(self, prog, t):
        """channel that plays `prog` from time t on (least recently used one is re-programmed)"""
        if prog in self.cur:
            c = self.cur[prog]
        else:
            free = [c for c in range(16) if c != 9 and c not in self.cur.values()]
            if free:
                c = free[0]
            else:
                p = min(self.cur, key=lambda k: self.use[self.cur[k]])
                c = self.cur.pop(p)
            self.cur[prog] = c
            self.ev.append((max(0, t - 0.02), 0, bytes([0xC0 | c, prog])))
        self.use[c] = t
        return c

    def note(self, prog, p, t, d, v, pan=None, det=0.0):
        c = self.chan(prog, t)
        v = int(np.clip(v, 1, 127))
        t = max(0, t)
        self.ev.append((t, 2, bytes([0x90 | c, p, v])))
        self.ev.append((t + max(0.03, d), 1, bytes([0x80 | c, p, 0])))

    def drum(self, kit, p, t, v, d=0.2):
        if self.cur.get("kit") != kit:
            self.cur_kit(kit, t)
        self.ev.append((max(0, t), 2, bytes([0x99, p, int(np.clip(v, 1, 127))])))
        self.ev.append((max(0, t) + d, 1, bytes([0x89, p, 0])))

    def cur_kit(self, kit, t):
        self.kit = kit
        if getattr(self, "_k", None) != kit:
            self._k = kit
            self.ev.append((max(0, t - 0.03), 0, bytes([0xC9, kit])))

    def bend(self, prog, t, semis):
        c = self.chan(prog, t)
        b = int(np.clip(8192 + semis / 2 * 8191, 0, 16383))
        self.ev.append((max(0, t), 1, bytes([0xE0 | c, b & 127, b >> 7])))

    def write(self, path):
        def vlq(n):
            o = [n & 127]
            while n > 127:
                n >>= 7
                o.append((n & 127) | 128)
            return bytes(o[::-1])
        out, last = b"\x00\xff\x51\x03" + (500000).to_bytes(3, "big"), 0
        for t, _, b in sorted(self.ev, key=lambda e: (round(e[0] * 1920), e[1])):
            k = int(round(t * 1920))
            out += vlq(k - last) + b
            last = k
        out += b"\x00\xff\x2f\x00"
        open(path, "wb").write(b"MThd" + struct.pack(">IHHH", 6, 0, 1, 960) + b"MTrk" + struct.pack(">I", len(out)) + out)


RHY, HAR, MEL = Midi(), Midi(), Midi()                                 # three stems
SAMP = []                                                              # (time, sample name, gain, pan)
CUTS = []                                                              # (t0, t1): total silence of the band (stops)

BASS, FBASS, SBASS, TUBA, TIMP, CBASS = 32, 33, 38, 58, 47, 43
PIZZ, HARPSI, ACC, NYLON, JAZZG, CLEAN, MUTEG, ORG, STR, TREM, PIANO, EP, PADW, BRASS, CHOIR, SYNSTR = 45, 6, 21, 24, 26, 27, 28, 17, 48, 44, 0, 4, 89, 61, 52, 50
VIB, STEEL, CLAR, FLUTE, MTRPT, BARI, CEL, MBOX, DULC, SITAR, FID, WHIS, HORN, GLOCK, BSN, SQ, XYL, OBOE, HARP, CELLO, TRBN, TPT, SAWL = 11, 114, 71, 73, 59, 67, 8, 10, 15, 104, 110, 78, 60, 9, 70, 80, 13, 68, 46, 42, 57, 56, 81
STDK, JAZK, BRUK, E808, ORCK = 0, 32, 40, 25, 48


class Sec:
    """a stretch of music from t0 to t1 with n bars of m beats; sw = swing (0.5 straight, 0.64 swing)"""

    def __init__(self, t0, t1, n, m=4, sw=0.5, hum=0.005):
        self.t0, self.t1, self.n, self.m, self.sw, self.hum = t0, t1, n, m, sw, hum
        self.beat = (t1 - t0) / (n * m)
        self.gain = 1.0

    @property
    def bpm(self):
        return 60 / self.beat

    def t(self, bar, beat=0.0):
        x = bar * self.m + beat
        b = np.floor(x + 1e-6)
        f = x - b
        if self.sw != 0.5 and f > 0:
            f = f * 2 * self.sw if f <= 0.5 else self.sw + (f - 0.5) * 2 * (1 - self.sw)
        return self.t0 + (b + f) * self.beat

    def nt(self, S, prog, bar, beat, dur, p, v):
        if isinstance(p, str):
            p = N(p)
        a = self.t(bar, beat)
        if a >= self.t1 - 0.02:
            return
        e = min(self.t(bar, beat + dur), self.t1 + 0.4)
        S.note(prog, p, a + rnd.normal(0, self.hum), (e - a) * 0.96, v * self.gain + rnd.normal(0, 3))

    def line(self, S, prog, bar, s, v, oct=0, leg=1.0, acc=True):
        """'C4/1.5 r/.5 Eb4/1' -> notes one after another"""
        b = 0.0
        for tok in s.split():
            p, d = tok.split("/")
            d = float(d)
            if p != "r":
                a = v + (6 if acc and abs(b - round(b)) < 0.01 else -2)
                for q in p.split("+"):
                    self.nt(S, prog, bar, b, d * leg, N(q) + 12 * oct, a)
            b += d

    def chord(self, S, prog, bar, beat, dur, notes, v, strum=0.0):
        for i, p in enumerate(notes):
            a = self.t(bar, beat)
            if a >= self.t1 - 0.02:
                return
            e = min(self.t(bar, beat + dur), self.t1 + 0.4)
            S.note(prog, p, a + i * strum + rnd.normal(0, self.hum * 0.6), (e - a) * 0.96, v * self.gain + rnd.normal(0, 3))

    def dr(self, kit, bar, beat, p, v, d=0.2):
        a = self.t(bar, beat)
        if a < self.t1 - 0.02:
            RHY.drum(kit, p, a + rnd.normal(0, self.hum * 0.7), v * self.gain + rnd.normal(0, 4), d)

    def snap(self, bar, beat, g=1.0):
        a = self.t(bar, beat)
        if a < self.t1 - 0.02:
            SAMP.append((a, "snap", g, 0.15))


# ------------------------------------------------------------------ building blocks
def walk(s, chords, b0=0, v=92, prog=BASS, lo=28, hi=48):
    """walking bass: root, chord tones, approach note into the next root"""
    last = None
    for i, c in enumerate(chords):
        r, iv = ch(c)
        nr = ch(chords[(i + 1) % len(chords)])[0]
        root = min((x for x in range(lo, hi) if x % 12 == r), key=lambda x: abs(x - (last or 36)))
        tones = [x for x in range(lo, hi) if (x - r) % 12 in [j % 12 for j in iv[:4]]]
        up = root < 38
        t2 = min((x for x in tones if (x > root) == up and x != root), key=lambda x: abs(x - root), default=root + 7)
        t3 = min((x for x in tones if (x > t2) == up and x not in (t2, root)), key=lambda x: abs(x - t2), default=root)
        nx = min((x for x in range(lo, hi) if x % 12 == nr), key=lambda x: abs(x - t3))
        t4 = nx + (1 if t3 > nx else -1) if abs(t3 - nx) != 1 else nx + (2 if t3 > nx else -2)
        for k, p in enumerate((root, t2, t3, t4)):
            s.nt(RHY, prog, b0 + i, k, 0.92, p, v + (6 if k == 0 else 0))
        last = nx


RIFF = (((0, 1, 0), (1, 1, 3), (2, .5, 5), (2.5, .5, 6), (3, 1, 7)), ((0, 1, 10), (1, 1, 7), (2, .5, 5), (2.5, .5, 3), (3, 1, -5)))


def riff(s, chords, b0=0, v=96, prog=BASS):
    """the video's bass riff on minor chords, walking on the others"""
    for i, c in enumerate(chords):
        r, iv = ch(c)
        base = 36 + r if r < 5 else 24 + r
        if iv[1] == 3:
            for b, d, k in RIFF[i % 2]:
                s.nt(RHY, prog, b0 + i, b, d * 0.9, base + k, v + (5 if b == 0 else 0))
        else:
            nr = ch(chords[(i + 1) % len(chords)])[0]
            nb = 36 + nr if nr < 5 else 24 + nr
            for b, k in enumerate((0, iv[1], iv[2])):
                s.nt(RHY, prog, b0 + i, b, 0.92, base + k if base + k < 50 else base + k - 12, v)
            s.nt(RHY, prog, b0 + i, 3, 0.92, nb + 1, v)


def brushes(s, b0, b1, v=62, ride=True, snaps=1.0, kick=True):
    for b in range(b0, b1):
        for k in (0, 1, 2, 3):
            if ride:
                s.dr(BRUK, b, k, 51, v * (0.9 if k % 2 == 0 else 1.1))
                if k in (1, 3):
                    s.dr(BRUK, b, k + 0.5, 51, v * 0.72)
            if k in (1, 3):
                s.dr(BRUK, b, k, 44, v * 0.9)
                if snaps:
                    s.snap(b, k, snaps)
        if kick:
            s.dr(BRUK, b, 0, 36, v * 0.8)
            s.dr(BRUK, b, 2, 36, v * 0.6)
        s.dr(BRUK, b, 0, 40, v * 0.55, 0.9)
        if b % 4 == 3:
            for q, vv in ((3, .8), (3.5, .95)):
                s.dr(BRUK, b, q, 38, v * vv)


def stabs(s, S, prog, chords, b0, v, lo, hi, beats=((1.5, .4), (3, .5)), n=3):
    near = None
    for i, c in enumerate(chords):
        x = voice(c, lo, hi, n, near)
        near = np.mean(x)
        for b, d in beats:
            s.chord(S, prog, b0 + i, b, d, x, v)


def pads(s, S, prog, chords, b0, v, lo, hi, n=3, bars=1):
    near = None
    for i, c in enumerate(chords):
        x = voice(c, lo, hi, n, near)
        near = np.mean(x)
        s.chord(S, prog, b0 + i * bars, 0, s.m * bars, x, v)


FORM8 = ["Cm6", "Cm6", "Fm7", "Cm6", "Ab7", "G7", "Cm6", "G7"]
THEME = ["r/1.5 G4/.5 Bb4/1 G4/.5 F#4/.5", "F4/1.5 Eb4/.5 C4/2", "r/1.5 Ab4/.5 C5/1 Ab4/.5 G4/.5", "Eb4/1.5 F4/.5 G4/2",
         "r/1 C5/.5 Bb4/.5 Ab4/1 Gb4/1", "F4/.5 G4/.5 B3/1 D4/1 F4/1", "Eb4/1 C4/.5 Eb4/.5 G4/1.5 F#4/.5", "G4/1 r/1 G3/.5 B3/.5 D4/.5 F4/.5"]
ANSW = {1: "r/2 r/.5 Eb5/.5 D5/.5 C5/.5", 3: "r/1 r/.5 G5/.5 F#5/.5 F5/.5 Eb5/1", 5: "r/2 D5/.5 F5/.5 Ab5/.5 G5/.5", 7: "r/1 G5/.5 r/.5 G5/.5 F5/.5 D5/.5 B4/.5"}


def main_theme(s, b0, nb, level=1.0, mel=VIB, bass=True, drums=True, comp=True, ans=False, start=0, v0=84):
    """bars b0 .. b0+nb of the ladder theme, beginning at bar `start` of the 8-bar form"""
    idx = [(start + i) % 8 for i in range(nb)]
    C = [FORM8[i] for i in idx]
    if bass:
        for i, c in enumerate(C):
            riff(s, [c, FORM8[(idx[i] + 1) % 8]][:1] if ch(c)[1][1] == 3 else [c], b0 + i, 98 * level) if False else None
        riff(s, C, b0, 98 * level)
    if drums:
        brushes(s, b0, b0 + nb, 62 * level)
    if comp:
        stabs(s, HAR, PIZZ, C, b0, 66 * level, 55, 74)
    for i, k in enumerate(idx):
        if mel is not None:
            s.line(MEL, mel, b0 + i, THEME[k], v0 * level)
        if ans and k in ANSW:
            s.line(MEL, MTRPT, b0 + i, ANSW[k], 74 * level, leg=0.8)


def hit(t, notes=("C2", "C3"), v=110, brass=("C4", "Eb4", "G4", "C5"), d=0.35, timp=True, cym=True):
    """tutti accent at an absolute time"""
    for p in notes:
        RHY.note(BASS, N(p), t, d, v)
    if timp:
        RHY.note(TIMP, N(notes[0]) if N(notes[0]) >= 36 else N(notes[0]) + 12, t, 1.2, v * 0.8)
    for p in brass:
        HAR.note(BRASS, N(p), t, d, v * 0.85)
        HAR.note(PIZZ, N(p), t, d, v * 0.7)
    if cym:
        RHY.drum(BRUK, 49, t, v * 0.55, 1.2)
        RHY.drum(BRUK, 36, t, v * 0.9)


# ------------------------------------------------------------------ the score
def hook():
    # cold open: snaps + bass grow until "they build you a statue"
    a, b = 0.0, T0["statue"]
    s = Sec(a, b, 4, 4, 0.64)
    for i in range(4):
        for k in ((1, 3) if i else (3,)):
            s.snap(i, k, 0.9)
    riff(s, ["Cm6"] * 4, 0, 88)
    for i in range(1, 4):
        for k in range(4):
            s.dr(BRUK, i, k, 44 if k % 2 else 42, 46 + 6 * i)
    s.line(MEL, VIB, 1, "r/2 r/.5 G4/.5 F#4/.5 F4/.5", 70)
    s.line(MEL, VIB, 2, "Eb4/2 r/.5 G4/.5 Bb4/.5 G4/.5", 74)
    s.line(MEL, VIB, 3, "C5/1 Bb4/.5 G4/.5 F#4/.5 G4/.5 A4/.5 B4/.5", 80)
    for i, c in ((2, "Cm6"), (3, "G7")):
        s.chord(HAR, TREM, i, 0, 4, voice(c, 60, 79, 3), 44 + 14 * (i - 2))
    # statue: small fanfare
    t = T0["statue"]
    e = T0["row"]
    q = (e - t) / 8
    for k, (n, d) in enumerate((("C5+E4+G4", 1), ("C5+E4+G4", .5), ("C5+E4+G4", .5), ("G5+E5+C5", 2.6))):
        o = (0, 1, 1.5, 2)[k]
        for p in n.split("+"):
            MEL.note(TPT, N(p), t + o * q * 1.25, d * q * 1.2, 84)
    for p in ("C3", "G3", "E4"):
        HAR.note(BRASS, N(p), t, q * 6.3, 60)
    RHY.note(TIMP, N("C3"), t, 1.0, 88)
    RHY.note(TIMP, N("G2"), t + 1.25 * q * 1.5, 0.4, 70)
    RHY.note(TIMP, N("C3"), t + 2.5 * q, 1.2, 96)
    # theme
    a, b = T0["row"], T0["beach_a"]
    s = Sec(a, b, 11, 4, 0.64)
    hit(a)
    main_theme(s, 0, 8, 1.0, ans=False)
    main_theme(s, 8, 3, 1.04, ans=True, start=4)
    pads(s, HAR, STR, ["Ab7", "G7", "Cm6"], 8, 46, 58, 74)


def beach():
    s = Sec(T0["beach_a"], T0["cz_map"], 6, 4, 0.56, 0.006)
    C = ["F", "Bb", "F", "C7", "Bb", "C7"]
    B = ["F2/.75 r/.25 A2/.5 C3/.5 r/.5 C3/.5 A2/.5 F2/.5", "Bb1/.75 r/.25 D2/.5 F2/.5 r/.5 F2/.5 D2/.5 Bb1/.5", "F2/.75 r/.25 A2/.5 C3/.5 r/.5 D3/.5 C3/.5 A2/.5",
         "C2/.75 r/.25 E2/.5 G2/.5 r/.5 G2/.5 Bb2/.5 G2/.5", "Bb1/.75 r/.25 D2/.5 F2/.5 r/.5 F2/.5 D2/.5 Bb1/.5", "C2/.75 r/.25 E2/.5 G2/.5 C3/1 r/1"]
    M = ["C5/.5 A4/.5 F4/.5 A4/.5 C5/1 D5/.5 C5/.5", "Bb4/.5 D5/.5 F5/1 D5/.5 Bb4/.5 r/1", "A4/.5 C5/.5 F5/.5 C5/.5 A4/1 F4/.5 A4/.5", "G4/.5 Bb4/.5 E5/1 C5/.5 Bb4/.5 G4/1",
         "Bb4/.5 D5/.5 F5/.5 D5/.5 G5/1 F5/.5 D5/.5", "E5/.5 C5/.5 E5/.5 G5/.5 C6/1 r/1"]
    near = None
    for i, c in enumerate(C):
        x = voice(c, 60, 76, 3, near)
        near = np.mean(x)
        for k in range(4):
            s.chord(HAR, MUTEG, i, k + 0.5, 0.22, x, 76)
            s.chord(HAR, ORG, i, k + 0.5, 0.30, x, 44)
            s.dr(STDK, i, k, 42, 52)
            s.dr(STDK, i, k + 0.5, 42, 66)
        s.dr(STDK, i, 2, 36, 96)
        s.dr(STDK, i, 2, 37, 92)
        s.line(RHY, FBASS, i, B[i], 98)
        if i >= 1 or True:
            s.line(MEL, STEEL, i, M[i], 78, leg=0.9)
        if i % 2 == 1:
            for q, p in ((3, 63), (3.25, 63), (3.5, 64), (3.75, 62)):
                s.dr(STDK, i, q, p, 62)
    for q, p in ((0, 47), (.5, 47), (.75, 45)):
        s.dr(STDK, 0, q, p, 70)


def polka():
    s = Sec(T0["cz_map"], T0["notbad"], 14, 2, 0.5, 0.005)
    C = ["G", "D7", "G", "G", "C", "G", "D7", "G", "G", "D7", "G", "C", "D7", "G"]
    M = ["B4/.5 D5/.5 G5/.5 D5/.5", "F#5/.5 D5/.5 C5/.5 A4/.5", "B4/.5 C5/.5 D5/.5 G4/.5", "B4/1 r/1", "E5/.5 G5/.5 E5/.5 C5/.5", "D5/.5 B4/.5 G4/.5 B4/.5", "A4/.5 C5/.5 F#4/.5 A4/.5", "G4/1 r/1",
         "B4/.5 D5/.5 G5/.5 D5/.5", "F#5/.5 E5/.5 D5/.5 C5/.5", "B4/.5 G4/.5 B4/.5 D5/.5", "E5/.5 D5/.5 E5/.5 G5/.5", "F#5/.5 D5/.5 E5/.5 F#5/.5", "G5/1 r/1"]
    for i, c in enumerate(C):
        r, _ = ch(c)
        base = 36 + r if r < 8 else 24 + r
        s.nt(RHY, TUBA, i, 0, 0.7, base, 100)
        s.nt(RHY, TUBA, i, 1, 0.7, base - 5 if base > 40 else base + 7, 90)
        x = voice(c, 60, 77, 3)
        for k in (0.5, 1.5):
            s.chord(HAR, ACC, i, k, 0.32, x, 74)
            s.dr(STDK, i, k, 38, 46)
        s.dr(STDK, i, 0, 36, 74)
        s.dr(STDK, i, 1, 36, 60)
        s.dr(STDK, i, 1.5, 76 if i % 2 else 77, 60)
        s.line(MEL, CLAR, i, M[i], 80, leg=0.75)
        if i >= 8:
            s.line(MEL, XYL, i, M[i], 48, leg=0.5)


def notbad():
    s = Sec(T0["notbad"], T0["t_ladder"], 3, 4, 0.64)
    main_theme(s, 0, 2, 0.95, mel=None)
    s.line(MEL, MTRPT, 0, "r/1 G4/.5 r/.5 F#4/.5 F4/.5 Eb4/1", 74)
    s.line(MEL, MTRPT, 1, "C4/2 r/2", 74)
    t = wt("notbad", "Golden") - 0.02
    CUTS.append((t - 0.30, t))
    for p in ("C5", "E5", "G5", "B5", "D6", "G6"):
        MEL.note(CEL, N(p), t + 0.05 * (N(p) - 72) / 4, 1.4, 70)
    for k, p in enumerate(("G3", "B3", "D4", "G4", "B4", "D5", "G5")):
        MEL.note(HARP, N(p), t + 0.04 * k, 1.2, 80)


def toilet():
    # minuet at the palace
    s = Sec(T0["t_ladder"], T0["t_crash"], 12, 3, 0.5, 0.004)
    C = ["D", "A7", "Bm", "F#m", "G", "D", "Em7", "A7", "D", "G", "A7", "D"]
    M = ["F#5/1 D5/.5 E5/.5 F#5/.5 G5/.5", "E5/1 C#5/1 A4/1", "D5/1 B4/.5 C#5/.5 D5/.5 E5/.5", "C#5/1.5 B4/.5 A4/1", "B4/1 G4/.5 A4/.5 B4/.5 C#5/.5", "D5/1 A4/1 F#4/1", "G4/.5 B4/.5 E5/1 D5/1", "C#5/1 A4/1 r/1",
         "F#5/.5 G5/.5 A5/1 F#5/1", "B5/.5 A5/.5 G5/1 B4/1", "C#5/.5 D5/.5 E5/.5 G5/.5 F#5/.5 E5/.5", "D5/2 r/1"]
    for i, c in enumerate(C):
        r, iv = ch(c)
        base = 48 + r if r < 5 else 36 + r
        s.nt(RHY, CBASS, i, 0, 2.8, base - 12, 60)
        s.nt(RHY, PIZZ, i, 0, 0.9, base, 84)
        for k in (1, 2):
            s.nt(RHY, PIZZ, i, k, 0.7, base + iv[k] if k < len(iv) else base, 66)
        v = voice(c, 57, 74, 3)
        for k, j in enumerate((0, 1, 2, 1, 2, 1)):
            s.nt(HAR, HARPSI, i, k * 0.5, 0.45, v[j], 70)
        s.nt(HAR, HARPSI, i, 0, 2.6, base, 70)
        s.line(MEL, HARPSI, i, M[i], 86)
        s.line(MEL, OBOE, i, M[i], 60 if i >= 4 else 46, leg=0.95)
        if i % 2 == 0:
            s.dr(ORCK, i, 0, 81, 40, 0.8)
    pads(s, HAR, STR, C, 0, 38, 55, 76)
    # chase
    s = Sec(T0["t_crash"], T0["t_gone"], 8, 4, 0.5, 0.004)
    C = ["Dm", "Dm", "Bb7", "A7", "Dm", "Gm", "A7", "A7"]
    for i, c in enumerate(C):
        r, iv = ch(c)
        base = 24 + r if r > 3 else 36 + r
        for k, j in enumerate((0, 0, 12, 0, 3 if iv[1] == 3 else 4, 0, 5 if iv[1] == 3 else 7, 6 if iv[1] == 3 else 10)):
            s.nt(RHY, BASS, i, k * 0.5, 0.42, base + j, 98 if k % 2 == 0 else 86)
        for k in range(8):
            s.dr(JAZK, i, k * 0.5, 51, 58 if k % 2 == 0 else 44)
        s.dr(JAZK, i, 0, 36, 92)
        s.dr(JAZK, i, 1.5, 36, 74)
        s.dr(JAZK, i, 2.5, 36, 70)
        s.dr(JAZK, i, 1, 38, 82)
        s.dr(JAZK, i, 3, 38, 88)
        x = voice(c, 58, 76, 4)
        for b, d in ((0, .4), (1.5, .4)) if i % 2 == 0 else ((0, .4), (1.5, .4), (2.5, .3), (3, .4)):
            s.chord(HAR, BRASS, i, b, d, x, 84)
        s.chord(HAR, TREM, i, 0, 4, voice(c, 62, 81, 3), 52)
    for i, m in ((1, "r/1 D5/.5 E5/.5 F5/.5 E5/.5 D5/.5 A4/.5"), (3, "r/.5 C#5/.5 E5/.5 G5/.5 Bb5/.5 A5/.5 G5/.5 E5/.5"), (5, "r/.5 Bb4/.5 D5/.5 G5/.5 Bb5/1 A5/.5 G5/.5"), (6, "A5/.5 G5/.5 E5/.5 C#5/.5 A4/.5 C#5/.5 E5/.5 G5/.5"), (7, "A5/1 r/3")):
        s.line(MEL, XYL, i, m, 74)
        s.line(MEL, CLAR, i, m, 62, leg=0.7)
    RHY.note(TIMP, N("D2"), s.t0, 1.5, 104)
    RHY.drum(JAZK, 49, s.t0, 84, 1.5)
    s2 = Sec(T0["t_gone"] - 2 * s.beat, T0["t_gone"], 1, 2)
    # wedding waltz
    s = Sec(T0["t_gone"], T0["zeros"], 8, 3, 0.5, 0.006)
    C = ["Gm", "D7", "Gm", "D7", "G", "C", "D7", "G"]
    M = ["Bb4/2 A4/1", "G4/1 F#4/2", "G4/1 Bb4/1 D5/1", "C5/1 A4/1 F#4/1", "B4/1.5 C5/.5 D5/1", "E5/1.5 D5/.5 C5/1", "B4/1 A4/1 D5/1", "G4/2 r/1"]
    for i, c in enumerate(C):
        r, iv = ch(c)
        base = 36 + r if r < 8 else 24 + r
        s.nt(RHY, BASS, i, 0, 0.9, base, 80)
        x = voice(c, 57, 72, 3)
        for k in (1, 2):
            s.chord(HAR, PIZZ, i, k, 0.5, x, 56)
        s.line(MEL, CEL, i, M[i], 82, 0 if i < 4 else 1)
        if i >= 4:
            s.line(MEL, STR, i, M[i], 46)
            s.nt(MEL, GLOCK, i, 0, 1, N("G5") if i != 6 else N("A5"), 44)


def zeros():
    s = Sec(T0["zeros"], T0["london"], 1, 4, 0.5)
    for k, p in enumerate(("G3", "A3", "B3", "C4", "D4", "E4", "F4", "G4")):
        s.nt(MEL, XYL, 0, k * 0.5, 0.4, p, 84 + 5 * k)
        s.nt(HAR, PIZZ, 0, k * 0.5, 0.4, N(p) - 12, 80 + 5 * k)
    for k in range(4):
        s.dr(BRUK, 0, 3 + k * 0.25, 38, 76 + 12 * k)


LON = ["Gm6", "Gm6", "Gm6", "D7", "Gm6", "Cm7", "D7", "Gm6"]


def london():
    s = Sec(T0["london"], T0["dig"], 20, 4, 0.64)
    form = LON + LON + ["Eb7", "D7", "Gm6", "Gm6"]
    M = {0: "r/1 D4/.5 F4/.5 G4/1 Bb4/1", 1: "A4/.5 G4/.5 F#4/1 G4/2", 2: "r/1 D4/.5 F4/.5 G4/1 Bb4/1", 3: "C5/.5 A4/.5 F#4/1 D4/2"}
    riff(s, form[:18], 0, 96)
    b_v = int(round((T0["hg_vault"] - s.t0) / (4 * s.beat)))
    b_p = int(round((T0["hg_pens"] - s.t0) / (4 * s.beat)))
    b_c = int(round((T0["hg_caught"] - s.t0) / (4 * s.beat)))
    brushes(s, 0, b_c, 58)
    for i, c in enumerate(form[:b_c]):
        if i < b_v:
            if i in M:
                s.line(MEL, CLAR, i, M[i], 78, leg=0.85)
            elif i == 4:
                s.line(MEL, CLAR, i, "D5/1.5 C5/.5 Bb4/.5 A4/.5 G4/1", 78, leg=0.85)
        elif i < b_p:
            s.chord(HAR, TREM, i, 0, 4, voice(c, 60, 78, 3), 50)
            s.line(MEL, VIB, i, ("G4/.5 r/.5 Bb4/.5 r/.5 D5/.5 r/.5 F#5/.5 r/.5", "Eb5/.5 D5/.5 C5/.5 Bb4/.5 A4/1 r/1", "r/1 F#4/.5 A4/.5 C5/.5 Eb5/.5 D5/1", "Bb4/1.5 A4/.5 G4/2")[(i - b_v) % 4], 72)
        else:
            s.line(MEL, BSN, i, ("G3/.5 r/.5 D3/.5 r/.5 G3/.5 A3/.5 Bb3/.5 G3/.5", "C4/.5 Bb3/.5 A3/.5 G3/.5 F#3/.5 r/.5 D3/1", "Eb3/.5 r/.5 G3/.5 r/.5 Bb3/.5 A3/.5 G3/.5 Eb3/.5", "D3/.5 F#3/.5 A3/.5 C4/.5 Bb3/.5 A3/.5 G3/1", "G3/1 r/3")[(i - b_p) % 5], 92, leg=0.7)
    stabs(s, HAR, PIZZ, form[:b_c], 0, 64, 55, 74)
    # caught, "but most of the loot": thin again
    for i in range(b_c, 20):
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.chord(HAR, TREM, i, 0, 4, voice(form[i], 58, 76, 3), 46)
    s.line(MEL, CLAR, 18, "r/1 D4/.5 F4/.5 G4/1 Bb4/1", 74, leg=0.85)
    s.line(MEL, CLAR, 19, "A4/.5 G4/.5 F#4/1 G4/1.5 r/.5", 74, leg=0.85)


def brazil():
    s = Sec(T0["dig"], T0["antw_map"], 20, 4, 0.5, 0.006)
    A = ["Dm9", "Dm9", "Bb7", "A7", "Dm9", "Gm7", "Bb7", "A7"]
    B = ["Gm7", "C9", "Fmaj9", "Bbmaj7", "Em7b5", "A7b9", "Dm9", "Dm9"]
    form = A + B + ["Gm7", "A7", "Dm9", "Dm6"]
    near = None
    MA = {0: "r/1 A4/.5 C5/.5 E5/1.5 D5/.5", 1: "C5/.5 A4/.5 F4/1 A4/2", 2: "r/.5 D5/.5 F5/.5 Ab5/.5 G5/1 F5/1", 3: "E5/1.5 C#5/.5 A4/2", 4: "r/1 A4/.5 C5/.5 E5/1.5 F5/.5", 5: "D5/.5 Bb4/.5 G4/1 Bb4/2", 6: "r/.5 Ab4/.5 Bb4/.5 D5/.5 F5/1 D5/1", 7: "C#5/2 r/2",
          8: "Bb4/1.5 D5/.5 F5/1 D5/1", 9: "E5/1.5 D5/.5 Bb4/1 G4/1", 10: "A4/1.5 C5/.5 G5/1 E5/1", 11: "F5/1 D5/1 A4/2", 12: "G4/1 Bb4/1 E5/1 D5/1", 13: "C#5/.5 E5/.5 G5/.5 Bb5/.5 A5/1 G5/1", 14: "F5/1.5 E5/.5 D5/2", 15: "r/4",
          16: "Bb4/.5 D5/.5 G5/1 F5/1 D5/1", 17: "C#5/1 E5/1 A5/2", 18: "D5/2 r/2"}
    b_t = int(round((T0["fort_cut"] - s.t0) / (4 * s.beat)))
    b_c = int(round((T0["fort_cash"] - s.t0) / (4 * s.beat)))
    for i, c in enumerate(form):
        r, iv = ch(c)
        base = 36 + r if r < 5 else 24 + r
        for b, d, k, v in ((0, 1.4, 0, 92), (1.5, .45, 7 if iv[2] == 7 else iv[2], 76), (2, 1.4, 7 if iv[2] == 7 else iv[2], 86), (3.5, .45, 0, 74)):
            s.nt(RHY, BASS, i, b, d, base + k if base + k < 48 else base + k - 12, v)
        x = voice(c, 53, 72, 4, near)
        near = np.mean(x)
        pat = ((0, .8), (1, .4), (1.5, .8), (2.5, .8), (3.5, .4)) if i % 2 == 0 else ((.5, .8), (1.5, .4), (2, .8), (3, .8))
        for b, d in pat:
            s.chord(HAR, NYLON, i, b, d, x, 78, 0.008)
        for k in range(8):
            s.dr(STDK, i, k * 0.5, 82, 58 if k % 2 == 0 else 74)
            if i >= b_c:
                s.dr(STDK, i, k * 0.5 + 0.25, 82, 48)
        for b in ((0, 1.5, 3) if i % 2 == 0 else (1, 2.5)):
            s.dr(STDK, i, b, 37, 72)
        s.dr(STDK, i, 0, 36, 64)
        s.dr(STDK, i, 2, 36, 74)
        if i >= b_c:
            for b, p in ((0, 67), (.5, 67), (1, 68), (2, 67), (2.5, 68), (3.5, 68)):
                s.dr(STDK, i, b, p, 46)
        if i in MA and not (b_t <= i < b_c):
            s.line(MEL, FLUTE, i, MA[i], 80, leg=0.92)
        if b_t <= i < b_c:
            s.chord(HAR, TREM, i, 0, 4, voice(c, 60, 78, 3), 48)
            s.line(MEL, VIB, i, MA.get(i, "r/4"), 70)


def antwerp():
    s = Sec(T0["antw_map"], T0["aw_perf"], 16, 4, 0.5, 0.003)
    form = ["Em", "Em", "C", "C", "Am", "Am", "B7", "B7", "Em", "Em", "C", "C", "Am", "F#m7b5", "B7", "B7"]
    top = {0: "B5/3 r/1", 2: "C6/2 B5/1 G5/1", 4: "A5/3 E5/1", 6: "F#5/2 D#5/2", 8: "B5/2 E6/2", 10: "C6/1.5 B5/.5 G5/2", 12: "A5/1 B5/1 C6/1 E6/1", 14: "D#6/2 B5/2", 15: "F#5/1 A5/1 B5/1 D#6/1"}
    for i, c in enumerate(form):
        r, iv = ch(c)
        e = 0.75 + 0.35 * i / 16
        x = [52 + (r - 4) % 12, 52 + (r - 4) % 12 + iv[1], 52 + (r - 4) % 12 + iv[2]]
        pat = [x[0], x[1], x[2], x[0] + 12, x[2], x[1], x[2], x[1]]
        for k in range(16):
            s.nt(HAR, PIZZ, i, k * 0.25, 0.22, pat[k % 8], (74 if k % 4 == 0 else 56) * e)
        for k in range(16):
            s.dr(STDK, i, k * 0.25, 42, (58 if k % 4 == 0 else 34 if k % 2 == 0 else 24) * e)
        for k in range(4):
            s.dr(STDK, i, k, 76 if k % 2 == 0 else 77, 62 * e)             # the clock
        base = 36 + r if r < 5 else 24 + r
        for b, d in ((0, .4), (1.5, .4), (3, .4)) if i % 2 == 0 else ((0, .4), (1.5, .4), (2.5, .4), (3.5, .4)):
            s.nt(RHY, BASS, i, b, d, base, 92 * e)
            s.nt(RHY, CELLO, i, b, d, base + 12, 70 * e)
        if i >= 4:
            s.chord(HAR, STR, i, 0, 4, voice(c, 55, 74, 3), 34 + 1.6 * i)
        if i in top:
            s.line(MEL, CEL, i, top[i], 74, -1)
            s.line(MEL, VIB, i, top[i], 62, -1)
        if i >= 8:
            s.dr(ORCK if False else STDK, i, 0, 36, 70 * e)
            s.dr(STDK, i, 2.5, 36, 60 * e)
    # "it was the perfect crime": bright shining chord
    t = T0["aw_perf"]
    for k, p in enumerate(("E3", "B3", "E4", "G#4", "B4", "E5", "G#5", "B5", "E6")):
        MEL.note(HARP, N(p), t + 0.045 * k, 1.8, 84)
    for p in ("E3", "B3", "E4", "G#4", "B4"):
        HAR.note(STR, N(p), t, 1.75, 58)
    MEL.note(CEL, N("B5"), t + 0.45, 1.4, 70)
    # panic: comic swing
    s = Sec(T0["aw_forest"], T0["bo_cut"], 8, 4, 0.64)
    form = ["Em", "Am6", "B7", "Em", "Am6", "Em", "F#7", "B7"]
    form = [c if c != "F#7" else "C7" for c in form]
    riff(s, form[:6], 0, 94)
    brushes(s, 0, 6, 54)
    stabs(s, HAR, PIZZ, form[:6], 0, 64, 55, 74)
    BM = ["E3/.5 r/.5 G3/.5 r/.5 B3/.5 A3/.5 G3/.5 E3/.5", "A3/.5 C4/.5 E4/.5 C4/.5 A3/.5 r/.5 F#3/1", "B2/.5 D#3/.5 F#3/.5 A3/.5 G3/.5 F#3/.5 D#3/1", "E3/1 r/1 E4/.5 r/.5 E3/1", "A3/.5 r/.5 C4/.5 r/.5 E4/.5 D4/.5 C4/.5 A3/.5", "G3/.5 F#3/.5 E3/1 r/2"]
    for i, m in enumerate(BM):
        s.line(MEL, BSN, i, m, 92, leg=0.7)
    for i in (6, 7):
        s.chord(HAR, STR, i, 0, 4, voice(["Em", "B7"][i - 6], 52, 72, 4), 56)
        s.nt(RHY, CBASS, i, 0, 4, ["E2", "B1"][i - 6], 74)
        s.snap(i, 1, .7)
        s.snap(i, 3, .7)
    s.line(MEL, CLAR, 6, "r/1 B4/1 G4/1 E4/1", 66)
    s.line(MEL, CLAR, 7, "F#4/2 D#4/2", 66)


def boston():
    s = Sec(T0["bo_cut"], T0["bd_sofar"], 32, 2, 0.5, 0.005)            # 2 dotted beats per bar; eighths = thirds
    T = 1 / 3

    def jig(b, notes, prog, v, oct=0):
        for k, p in enumerate(notes.split()):
            if p not in ("r", "-"):
                d = 1
                L = notes.split()
                while k + d < len(L) and L[k + d] == "-":
                    d += 1
                s.nt(MEL, prog, b, k * T, d * T * 0.92, N(p) + 12 * oct, v + (8 if k % 3 == 0 else 0))
    # five bars of build-up
    for b, c in enumerate(["Em", "C", "Am", "B7", "B7"]):
        x = voice(c, 55, 72, 3)
        s.chord(HAR, TREM if b < 4 else STR, b, 0, 2, x, 40 + 4 * b)
        r = ch(c)[0]
        s.nt(RHY, BASS, b, 0, 0.9, (36 + r if r < 5 else 24 + r), 80)
        for k in range(6):
            s.nt(HAR, PIZZ, b, k * T, T * 0.8, x[(0, 1, 2, 1, 2, 1)[k]], 54 + (8 if k % 3 == 0 else 0))
    # the tune (E dorian, original)
    A = ["E5 F#5 G5 B5 G5 E5", "D5 - F#5 A5 F#5 D5", "E5 F#5 G5 B5 A5 G5", "F#5 D5 B4 D5 - B4", "E5 F#5 G5 B5 G5 E5", "D5 E5 F#5 A5 B5 A5", "G5 F#5 E5 F#5 D5 B4", "E5 - - E5 - -"]
    CA = ["Em", "D", "Em", "Bm", "Em", "D", "Bm", "Em"]

    def backing(b, c, v=1.0, drum=True):
        r = ch(c)[0]
        base = 36 + r if r < 5 else 24 + r
        s.nt(RHY, BASS, b, 0, 0.6, base, 92 * v)
        s.nt(RHY, BASS, b, 1, 0.6, base + 7 if base + 7 < 47 else base - 5, 78 * v)
        x = voice(c, 55, 71, 3)
        for k in (T, 2 * T, 1 + T, 1 + 2 * T):
            s.chord(HAR, CLEAN, b, k, T * 0.7, x, 58 * v)
        if drum:
            for k in range(6):
                s.dr(STDK, b, k * T, 41 if k % 3 == 0 else 45, (78 if k % 3 == 0 else 46 if k % 3 == 1 else 56) * v)
            s.dr(STDK, b, 0, 36, 70 * v)
    for i in range(8):
        backing(5 + i, CA[i])
        jig(5 + i, A[i], FID, 78)
        if i >= 4:
            jig(5 + i, A[i], WHIS, 62)
    # the fake policemen are in: only a pulse is left
    form = ["Em", "Em", "C", "C", "Am", "B7"]
    for i, c in enumerate(form):
        b = 13 + i
        r = ch(c)[0]
        base = 36 + r if r < 5 else 24 + r
        for k in (0, 2 * T, 1, 1 + 2 * T):
            s.nt(RHY, BASS, b, k, T * 0.8, base, 80 + (10 if k == 0 else 0))
        for k in range(6):
            s.dr(STDK, b, k * T, 42, 50 if k % 3 == 0 else 30)
        s.dr(STDK, b, 0, 76, 60)
        s.dr(STDK, b, 1, 77, 60)
        s.chord(HAR, TREM, b, 0, 2, voice(c, 57, 76, 3), 44 + 3 * i)
    # the list of paintings: tune comes back
    for i in range(4):
        backing(19 + i, ["Em", "D", "C", "B7"][i], 0.95)
        jig(19 + i, ["E5 F#5 G5 B5 G5 E5", "D5 E5 F#5 A5 F#5 D5", "C5 E5 G5 C6 B5 G5", "F#5 D#5 B4 D#5 F#5 A5"][i], FID, 76)
    # total value: chords; then a lonely fiddle for the empty frames
    for i, c in enumerate(["Em", "Em", "C", "D", "Em", "Am", "B7", "Em", "Em"]):
        b = 23 + i
        s.chord(HAR, STR, b, 0, 2, voice(c, 52, 71, 4), 58 if i < 3 else 46)
        r = ch(c)[0]
        s.nt(RHY, CBASS, b, 0, 1.9, 36 + r if r < 5 else 24 + r, 66)
        if i < 3:
            s.nt(RHY, TIMP, b, 0, 1, 40 if c == "Em" else 36, 72)
    for b, m in ((26, "E5 - - G5 - F#5"), (27, "E5 - - B4 - -"), (28, "C5 - - E5 - D5"), (29, "B4 - - - - -"), (30, "E5 - - - - -")):
        jig(b, m, FID, 66)


def hackers():
    # recap in the main groove
    s = Sec(T0["bd_sofar"], T0["bd_key"], 3, 4, 0.64)
    hit(s.t0, v=96)
    main_theme(s, 0, 3, 0.95, start=4, ans=False)
    t, e = T0["bd_key"], T0["bd_hack"]
    q = (e - t) / 12
    for k, p in enumerate(("A3", "E4", "A4", "C5", "B4", "E4", "A3", "E4", "A4", "C5", "E5", "A5")):
        MEL.note(SQ, N(p), t + k * q, q * 0.8, 34 + 2.5 * k)
    HAR.note(PADW, N("A3"), t, e - t, 50)
    HAR.note(PADW, N("E4"), t, e - t, 46)
    s = Sec(T0["bd_hack"], T0["iq_ladder"], 18, 4, 0.5, 0.002)
    electro(s, ["Am", "Am", "F", "E7", "Am", "Am", "Dm", "E7", "Am", "Am", "F", "E7", "Dm", "Am", "F", "E7", "Am", "Am"],
            int(round((T0["bd_typo"] - s.t0) / (4 * s.beat))), int(round((T0["bd_fbi"] - s.t0) / (4 * s.beat))))


def electro(s, form, b_break=99, b_back=99, march=False):
    for i, c in enumerate(form):
        r, iv = ch(c)
        base = 24 + r if r > 3 else 36 + r
        br = b_break <= i < b_back
        for k in range(16):
            if br and k % 4:
                continue
            s.nt(RHY, SBASS, i, k * 0.25, 0.2, base + (12 if k % 4 == 2 else 0), 92 if k % 4 == 0 else 70)
        x = [69 + (r - 9) % 12 - 12, 69 + (r - 9) % 12 - 12 + iv[1], 69 + (r - 9) % 12 - 12 + iv[2], 69 + (r - 9) % 12]
        for k, j in enumerate((0, 2, 1, 3, 2, 1, 3, 2)):
            s.nt(MEL, SQ, i, k * 0.5, 0.35, x[j] + (12 if (i // 2) % 2 and k >= 4 else 0), 40 if k % 2 == 0 else 32)
            if not br:
                s.nt(MEL, SQ, i, k * 0.5 + 0.25, 0.2, x[(j + 1) % 4], 24)
        s.chord(HAR, PADW, i, 0, 4, voice(c, 55, 74, 3), 58)
        if not br and not march:
            s.dr(E808, i, 0, 36, 104)
            s.dr(E808, i, 1.75, 36, 80)
            s.dr(E808, i, 2.5, 36, 92)
            s.dr(E808, i, 1, 39, 74)
            s.dr(E808, i, 3, 39, 78)
            for k in range(16):
                s.dr(E808, i, k * 0.25, 42, 58 if k % 4 == 2 else 34)
        if br:
            s.dr(E808, i, 0, 36, 90)
            for k in range(8):
                s.dr(E808, i, k * 0.5, 75 if k in (0, 3, 6) else 42, 50)
            s.chord(HAR, PIZZ, i, 0.5, 0.3, voice(c, 55, 74, 3), 66)
            s.chord(HAR, PIZZ, i, 2.5, 0.3, voice(c, 55, 74, 3), 66)
        if march:
            for b, v in ((0, 96), (.5, 60), (.75, 66), (1, 88), (1.5, 58), (2, 94), (2.25, 54), (2.5, 62), (2.75, 66), (3, 90), (3.5, 74)):
                s.dr(ORCK, i, b, 38, v * 0.8)
            s.dr(E808, i, 0, 36, 104)
            s.dr(E808, i, 2, 36, 96)
            s.dr(E808, i, 2.75, 36, 74)


def iraq():
    s = Sec(T0["iq_ladder"], T0["nk_rem"], 12, 4, 0.5, 0.005)
    form = ["D5", "D5", "D5", "Eb", "D5", "Gm", "Cm", "D5", "D5", "Eb", "Cm", "D5"]
    M = {1: "D5/.5 Eb5/.5 F#5/1 G5/.5 F#5/.5 Eb5/1", 2: "D5/2 r/.5 A4/.5 D5/.5 Eb5/.5", 3: "G5/.5 F#5/.5 G5/.5 Bb5/.5 A5/1 G5/1", 4: "F#5/.5 Eb5/.5 D5/2 r/1", 5: "Bb4/.5 D5/.5 G5/1 A5/.5 Bb5/.5 A5/.5 G5/.5", 6: "Eb5/1 G5/.5 F#5/.5 Eb5/.5 D5/.5 C5/1",
         7: "D5/3 r/1", 8: "A5/.5 Bb5/.5 A5/.5 G5/.5 F#5/.5 G5/.5 F#5/.5 Eb5/.5", 9: "G5/1 Eb5/.5 G5/.5 Bb5/1 A5/.5 G5/.5", 10: "Eb5/.5 G5/.5 F#5/.5 Eb5/.5 C5/1 Eb5/1", 11: "D5/2 r/2"}
    for i, c in enumerate(form):
        r = ch(c)[0]
        base = 36 + r if r < 5 else 24 + r
        s.nt(RHY, CBASS, i, 0, 3.9, 38 if c == "D5" else base, 76)
        s.nt(RHY, BASS, i, 0, 0.8, 38 if c == "D5" else base, 90)
        s.nt(RHY, BASS, i, 1.5, 0.4, 45 if c == "D5" else base + 7, 74)
        s.nt(RHY, BASS, i, 2, 0.8, 38 if c == "D5" else base, 84)
        s.nt(RHY, BASS, i, 3.5, 0.4, 36 if c == "D5" else base, 70)
        for k, b in enumerate((0, .5, 1.5, 2, 3)):                          # maqsum: dum tek . tek dum . tek .
            SAMP.append((s.t(i, b), "dum" if b in (0, 2) else "tek", 1.0 if b in (0, 2) else 0.8, -0.1))
        for b in (.75, 1, 1.75, 2.5, 2.75, 3.5, 3.75):
            SAMP.append((s.t(i, b), "ka", 0.38, 0.15))
        for k in range(8):
            s.dr(STDK, i, k * 0.5, 54, 40 if k % 2 else 52)
        s.chord(HAR, STR, i, 0, 4, [N("D4"), N("A4")] if c == "D5" else voice(c, 57, 74, 3), 46 + i)
        if i in M:
            s.line(MEL, DULC, i, M[i], 88)
            if i >= 5:
                s.line(MEL, OBOE, i, M[i], 56)


def bybit():
    s = Sec(T0["nk_rem"], T0["su_swap"], 12, 4, 0.5, 0.002)
    electro(s, ["Am", "Am", "F", "E7", "Am", "F", "Dm", "E7", "Am", "F", "E7", "Am"], march=True)
    low = {0: "A3/2 E3/1 A3/1", 1: "C4/3 B3/1", 2: "A3/2 F3/1 A3/1", 3: "G#3/2 B3/2", 4: "A3/2 E3/1 A3/1", 5: "C4/2 A3/2", 6: "D4/2 F4/1 D4/1", 7: "E4/3 r/1", 8: "A3/2 E3/1 A3/1", 9: "C4/2 A3/2", 10: "B3/1 G#3/1 E3/2", 11: "A3/2 r/2"}
    for i, m in low.items():
        s.line(MEL, TRBN, i, m, 72)
        s.line(MEL, HORN, i, m, 58)


def suits():
    s = Sec(T0["su_swap"], T0["marcos"], 3, 4, 0.64)
    riff(s, ["Fm6", "Fm6", "Fm6"], 0, 90)
    t = wt("su_swap", "suits") - 0.02
    CUTS.append((t - 0.42, t))
    for i in range(3):
        s.snap(i, 1, 0.8)
        s.snap(i, 3, 0.8)
        s.dr(BRUK, i, 1, 44, 50)
        s.dr(BRUK, i, 3, 44, 50)
    hit(t, ("F1", "F2"), 112, ("Ab3", "D4", "F4", "Ab4", "C5"), 0.55)
    s = Sec(T0["marcos"], T0["top"], 14, 4, 0.64)
    form = ["Fm7", "Bb9", "Fm7", "C7", "Fm7", "Bb9", "Db7", "C7", "Fm7", "Fm7", "Bbm7", "C7", "Fm7", "C7"]
    walk(s, form, 0, 96)
    for i, c in enumerate(form):
        for k in range(4):
            s.dr(JAZK, i, k, 51, 62)
            if k in (1, 3):
                s.dr(JAZK, i, k + 0.5, 51, 46)
                s.dr(JAZK, i, k, 44, 60)
                s.dr(JAZK, i, k, 38, 56)
        s.dr(JAZK, i, 0, 36, 70)
        s.dr(JAZK, i, 2.5, 36, 58)
        x = voice(c, 56, 74, 4)
        if i % 2 == 1:
            for b, d in ((1.5, .4), (2.5, .4), (3.5, .45)):
                s.chord(HAR, BRASS, i, b, d, x, 82)
        else:
            s.chord(HAR, BRASS, i, 3.5, 0.45, x, 70)
        for b, d in ((0.5, .4), (2, .6)):
            s.chord(HAR, PIANO, i, b, d, voice(c, 55, 72, 3), 58)
    BR = ["F2/.5 r/.5 Ab2/.5 Bb2/.5 B2/.5 C3/.5 r/1", "D3/1 Bb2/.5 Ab2/.5 F2/1 r/1", "F2/.5 r/.5 Ab2/.5 Bb2/.5 B2/.5 C3/.5 Eb3/1", "E3/1 C3/.5 Bb2/.5 G2/1 r/1"]
    for i in range(14):
        s.line(MEL, BARI, i, BR[i % 4] if i % 8 not in (6, 7) else ("Db3/1 B2/.5 Ab2/.5 F2/1 r/1", "C3/.5 E3/.5 G3/.5 Bb3/.5 C4/1 r/1")[i % 8 - 6], 92, leg=0.8)
    TP = {2: "r/1 C5/.5 Eb5/.5 F5/1 Eb5/.5 C5/.5", 6: "r/.5 F5/.5 Ab5/.5 F5/.5 B4/1 Db5/1", 8: "r/1 C5/.5 Eb5/.5 F5/1.5 Ab5/.5", 10: "r/.5 F5/.5 Db5/.5 Bb4/.5 Db5/1 F5/1"}
    for i, m in TP.items():
        s.line(MEL, MTRPT, i, m, 76, leg=0.85)


def raga():
    # rising swell to the top of the ladder
    a, b = T0["top"], T0["koh"]
    for k in range(12):
        t = a + (b - a) * k / 12
        HAR.note(TREM, (62, 65, 69, 70, 74, 77, 74, 77, 81, 82, 86, 89)[k], t, (b - a) / 12 * 2.2, 34 + 5 * k)
        RHY.note(TIMP, 38, t, 0.3, 36 + 5 * k)
    RHY.note(CBASS, 38, a, b - a, 70)
    s = Sec(b, T0["souvenir"], 12, 4, 0.5, 0.006)
    for i in range(12):
        for k, p in enumerate((45, 50, 50, 38)):                             # tanpura: Pa Sa' Sa' Sa
            s.nt(HAR, SITAR, i, k, 1.6, p, 40)
        s.chord(HAR, PADW, i, 0, 4, [50, 57, 62], 44)
        for k, b2 in enumerate((0, .5, 1, 1.5, 2, 2.5, 3, 3.5)):              # eight beats of tabla
            nm = ("ge", "na", "tin", "na", "ge", "ge", "na", "tin")[k] if i % 4 != 3 else ("ge", "na", "tin", "na", "te", "ge", "te", "na")[k]
            if i >= 1:
                SAMP.append((s.t(i, b2), nm, 0.9 if k in (0, 4) else 0.62, 0.12))
        if i >= 1:
            for b2 in (0.75, 2.75, 3.75):
                SAMP.append((s.t(i, b2), "te", 0.34, 0.12))
    M = {0: "r/1 D4/.5 E4/.5 F4/2", 1: "E4/.5 F4/.5 D4/1 A4/2", 2: "Bb4/.5 A4/.5 G4/.5 F4/.5 E4/1 F4/1", 3: "D4/3 r/1", 4: "r/.5 A4/.5 D5/1.5 C#5/.5 D5/1", 5: "E5/.5 D5/.5 C#5/.5 Bb4/.5 A4/2",
         6: "G4/.5 A4/.5 Bb4/.5 A4/.5 G4/.5 F4/.5 E4/1", 7: "D4/3 r/1", 8: "F4/1 E4/.5 F4/.5 A4/2", 9: "Bb4/1 A4/.5 G4/.5 A4/2", 10: "C#5/.5 D5/.5 E5/.5 F5/.5 E5/.5 D5/.5 C#5/1", 11: "D5/2 r/2"}
    for i, m in M.items():
        s.line(MEL, SITAR, i, m, 92)
        if i >= 4:
            s.line(MEL, FLUTE, i, m, 52, 0 if i < 8 else 0)
    pads(s, HAR, STR, ["Dm", "Dm", "Gm", "Dm", "Dm", "A7", "Gm", "A7"], 4, 44, 50, 70)


def empire():
    s = Sec(T0["souvenir"], T0["big64"], 9, 4, 0.5, 0.004)
    form = ["Dm", "Dm", "Bb", "Gm", "A7", "Dm", "Bb", "Gm", "A7"]
    for i, c in enumerate(form):
        r, iv = ch(c)
        g = 0.62 + 0.045 * i
        x = voice(c, 50, 68, 3)
        for k in range(8):
            s.nt(HAR, STR, i, k * 0.5, 0.36, x[(0, 1, 2, 1, 0, 1, 2, 1)[k]], (78 if k % 4 == 0 else 60) * g)
            s.nt(HAR, PIZZ, i, k * 0.5, 0.3, x[(0, 1, 2, 1, 0, 1, 2, 1)[k]] + 12, (58 if k % 4 == 0 else 44) * g)
        base = 36 + r if r < 5 else 24 + r
        s.nt(RHY, CBASS, i, 0, 3.8, base, 84 * g)
        s.nt(RHY, CELLO, i, 0, 3.8, base + 12, 78 * g)
        for b, v in ((0, 104), (1.5, 74), (2.5, 80)):
            s.dr(ORCK, i, b, 36, v * g)
            s.nt(RHY, TIMP, i, b, 0.6, 38 if c != "A7" else 45, v * 0.72 * g)
        for b in (0, .5, 1, 1.5, 2, 2.5, 3, 3.5):
            if i >= 2:
                SAMP.append((s.t(i, b), "ge" if b in (0, 2.5) else "na", 0.5 * g, 0.1))
    HM = {1: "D4/2 F4/1 E4/1", 2: "D4/3 F4/1", 3: "G4/2 Bb4/1 A4/1", 4: "A4/2 G4/1 E4/1", 5: "F4/2 A4/1 G4/1", 6: "F4/2 Bb4/2", 7: "D5/2 C5/1 Bb4/1", 8: "A4/2 C#5/2"}
    for i, m in HM.items():
        s.line(MEL, HORN, i, m, 66 + 3 * i)
        if i >= 5:
            s.line(MEL, STR, i, m, 60 + 3 * i, 1)
    # the 64 trillion: everything climbs, then one huge chord
    t0, tb = T0["big64"], wt("big64", "sixty") - 0.05
    n = 16
    for k in range(n):
        t = t0 + (tb - t0) * k / n
        x = (50, 53, 57, 62, 55, 58, 62, 67, 57, 61, 64, 69, 61, 64, 69, 73)[k]
        for o in (0, 12):
            HAR.note(TREM, x + o, t, (tb - t0) / n * 1.7, 48 + 3 * k)
        RHY.note(TIMP, 45 if k >= 8 else 38, t, 0.25, 44 + 4 * k)
        RHY.note(TIMP, 45 if k >= 8 else 38, t + (tb - t0) / n / 2, 0.2, 38 + 4 * k)
        RHY.note(CBASS, (38, 38, 38, 38, 43, 43, 43, 43, 45, 45, 45, 45, 45, 45, 45, 45)[k], t, (tb - t0) / n, 74 + 2 * k)
    CUTS.append((tb - 0.16, tb))
    for p in ("D2", "A2", "D3"):
        RHY.note(CBASS, N(p), tb, 3.0, 112)
        RHY.note(TRBN, N(p) + 12, tb, 2.4, 100)
    for p in ("D4", "F4", "A4", "D5", "F5", "A5"):
        HAR.note(STR, N(p), tb, 2.6, 96)
        HAR.note(BRASS, N(p) - 12, tb, 1.8, 92)
    RHY.note(TIMP, 38, tb, 2.0, 118)
    RHY.drum(ORCK, 49, tb, 104, 2.5)
    RHY.drum(ORCK, 36, tb, 118)
    # twice the american economy: two hits
    for w, p in (("more", ("Bb1", "Bb2")), ("twice", ("A1", "A2"))):
        t = wt("us_gdp", w) - 0.02
        for x in p:
            RHY.note(CBASS, N(x), t, 0.8, 100)
        RHY.note(TIMP, N(p[1]), t, 0.9, 100)
        for x in (("Bb3", "D4", "F4", "Bb4") if p[0] == "Bb1" else ("A3", "C#4", "E4", "G4", "A4")):
            HAR.note(STR, N(x), t, 1.0 if p[0] == "Bb1" else 1.6, 84)
            HAR.note(BRASS, N(x), t, 0.4, 70)
    # historians, 25 % -> 2 %: piano and falling strings
    s = Sec(T0["histo"], T0["sowhat"], 4, 4, 0.5, 0.008)
    for i, (c, m) in enumerate((("Dm", "r/1 A4/1 F4/1 D4/1"), ("Bb", "D5/2 C5/1 Bb4/1"), ("Gm", "Bb4/1.5 A4/.5 G4/1 D4/1"), ("A7", "E4/2 C#4/2"))):
        x = voice(c, 53, 70, 3)
        r = ch(c)[0]
        for k in range(8):
            s.nt(HAR, PIANO, i, k * 0.5, 0.8, ([36 + r if r < 5 else 24 + r + 12] + x + [x[1], x[2], x[1], x[0]])[k], 56)
        s.chord(HAR, STR, i, 0, 4, x, 48)
        s.nt(RHY, CBASS, i, 0, 3.9, 36 + r if r < 5 else 24 + r, 58)
        s.line(MEL, CELLO, i, m, 76)


def finale():
    a, b = T0["sowhat"], T0["nots"]
    s = Sec(a, b, 2, 4, 0.64)
    riff(s, ["Cm6", "Cm6"], 0, 86)
    for i in range(2):
        s.snap(i, 1, 0.9)
        s.snap(i, 3, 0.9)
    CUTS.append((b - 0.12, b))
    for w, p in (("toilet", "C2"), ("vault", "Eb2"), ("bank", "F2")):
        t = wt("nots", w) + 0.02
        r = N(p)
        hit(t, (p, p[:-1] + "3"), 98, [n for n in ("C4", "Eb4", "G4")] if p != "F2" else ["C4", "F4", "Ab4"], 0.22, True, False)
    # "a country": low, wide chord
    t = wt("country", "country") - 0.02
    e = T0["clive"]
    for p in ("Ab1", "Ab2", "Eb3"):
        RHY.note(CBASS, max(28, N(p)), t, e - t - 0.1, 96)
    RHY.note(TIMP, N("Ab2"), t, 2.0, 112)
    for p in ("C4", "Eb4", "Ab4", "C5"):
        HAR.note(STR, N(p), t, e - t - 0.1, 74)
    # the statue: noble, a bit ironic
    s = Sec(T0["clive"], T0["loot1"], 4, 4, 0.5, 0.005)
    for i, (c, m) in enumerate((("C", "G4/1.5 C5/.5 E5/1 D5/1"), ("F", "C5/2 A4/1 C5/1"), ("Dm7", "D5/1.5 C5/.5 A4/1 F4/1"), ("G7", "G4/1 B4/1 D5/1 F5/1"))):
        r = ch(c)[0]
        s.line(MEL, HORN, i, m, 84)
        s.line(MEL, TPT, i, m, 46)
        s.chord(HAR, STR, i, 0, 4, voice(c, 53, 71, 3), 56)
        s.nt(RHY, CBASS, i, 0, 1.9, 36 + r if r < 5 else 24 + r, 78)
        s.nt(RHY, CBASS, i, 2, 1.9, (36 + r if r < 5 else 24 + r) + 7 if r != 7 else 31, 70)
        for k, v in ((0, 78), (2, 60), (3, 52), (3.5, 58)):
            s.dr(ORCK, i, k, 38, v * 0.55)
        s.nt(RHY, TIMP, i, 0, 0.8, 48 if r == 0 else 41 if r == 5 else 38 if r == 2 else 43, 66)
    # loot: the theme tiptoes back
    s = Sec(T0["loot1"], T0["loot3"], 3, 4, 0.64)
    riff(s, ["Cm6", "Cm6", "G7"], 0, 88)
    for i in range(3):
        s.snap(i, 1, 0.95)
        s.snap(i, 3, 0.95)
        if i:
            s.dr(BRUK, i, 1, 44, 48)
            s.dr(BRUK, i, 3, 44, 48)
    s.line(MEL, VIB, 1, "r/1.5 G4/.5 Bb4/1 G4/.5 F#4/.5", 72)
    s.line(MEL, VIB, 2, "F4/.5 G4/.5 B3/1 D4/2", 72)
    CUTS.append((T0["loot3"] - 0.05, wt("loot3", "too", end=True) + 0.10))
    # end card: whole band
    t = wt("loot3", "too", end=True) + 0.12
    bt = 60 / 117
    s = Sec(t, t + 8 * bt, 2, 4, 0.64)
    hit(t, v=112)
    main_theme(s, 0, 2, 1.12, start=4, ans=True)
    f = t + 8 * bt
    hit(f, ("C2", "C3"), 118, ("C4", "Eb4", "G4", "A4", "D5"), 0.4)
    for k, p in enumerate(("C4", "Eb4", "G4", "A4", "D5", "G5", "C6")):
        MEL.note(VIB, N(p), f + 0.035 * k, 2.2, 82)
    HAR.note(STR, N("C4"), f, 1.9, 60)
    HAR.note(STR, N("G4"), f, 1.9, 60)


# ------------------------------------------------------------------ rendering
def synth(m, name):
    m.write(f"{OUT}/{name}.mid")
    w = f"{OUT}/{name}_raw.wav"
    subprocess.run(["fluidsynth", "-ni", "-q", "-R", "0", "-C", "0", "-g", "0.45", "-r", str(SR), "-O", "s24", "-T", "wav", "-F", w, FONT, f"{OUT}/{name}.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    x, _ = sf.read(w, dtype="float32", always_2d=True)
    os.remove(w)
    n = int((TOTAL + 1.0) * SR)
    x = x[:n].T
    return np.pad(x, ((0, 0), (0, n - x.shape[1]))).astype(np.float32)


SMP = {"snap": ("perc_snap", 1.0), "dum": ("tabla_ghe2", 0.9), "tek": ("tabla_na_s", 0.7), "ka": ("tabla_ke1", 0.6), "ge": ("tabla_ghe4", 0.9), "na": ("tabla_na", 0.7), "tin": ("tabla_tun1", 0.7), "te": ("tabla_te1", 0.6)}


def load(name):
    for d in (f"{R}/assets/sfx/sonicpi", "/tmp/claude-0/s/058532008501/scratchpad/sfx/sp/x/usr/share/sonic-pi/samples"):
        p = f"{d}/{name}.flac"
        if os.path.exists(p):
            x, sr = sf.read(p, dtype="float32", always_2d=True)
            x = x.mean(1)
            if sr != SR:
                x = signal.resample_poly(x, SR, sr).astype(np.float32)
            return x / (np.abs(x).max() + 1e-9)
    raise FileNotFoundError(name)


def samples():
    n = int((TOTAL + 1.0) * SR)
    dry = np.zeros((2, n), np.float32)
    S = {k: load(v[0]) * v[1] for k, v in SMP.items()}
    # two snaps on top of each other sound like a small group
    s = S["snap"][: int(0.35 * SR)]
    lay = np.zeros(len(s) + 900, np.float32)
    lay[: len(s)] += s
    lay[620: 620 + len(s)] += 0.55 * s
    S["snap"] = lay
    for t, nm, g, pan in SAMP:
        x = S[nm]
        i = int(max(0, t + rnd.normal(0, 0.002)) * SR)
        x = x[: max(0, n - i)]
        a = (pan + 1) * np.pi / 4
        dry[0, i:i + len(x)] += x * g * np.cos(a)
        dry[1, i:i + len(x)] += x * g * np.sin(a)
    return dry


def ir(rt, seed, pre=0.014, bright=5200):
    r = np.random.default_rng(seed)
    n = int(rt * 1.2 * SR)
    t = np.arange(n) / SR
    z = r.standard_normal((2, n)) * np.exp(-6.91 * t / rt)
    z = signal.sosfilt(signal.butter(1, bright, output="sos", fs=SR), z)
    z = signal.sosfilt(signal.butter(2, 220, "highpass", output="sos", fs=SR), z)
    z /= np.sqrt((z ** 2).sum() / 2)
    return np.concatenate([np.zeros((2, int(pre * SR))), z], 1).astype(np.float32)


def main(parts=None):
    os.makedirs(OUT, exist_ok=True)
    for f in parts or (hook, beach, polka, notbad, toilet, zeros, london, brazil, antwerp, boston, hackers, iraq, bybit, suits, raga, empire, finale):
        f()
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex:
        rhy, har, mel = ex.map(lambda a: synth(*a), ((RHY, "rhy"), (HAR, "har"), (MEL, "mel")))
    smp = samples()
    for a, b in CUTS:
        i, j = int(a * SR), int(b * SR)
        k = min(int(0.05 * SR), max(0, j - i))
        if k == 0:
            continue
        g = np.ones(j - i, np.float32) * 0.0
        g[:k] = np.linspace(1, 0, k)
        for x in (rhy, har, mel, smp):
            x[:, i:j] *= g[None]
    mix = 1.0 * rhy + 0.85 * har + 0.95 * mel + 0.30 * smp
    send = 0.25 * rhy + 0.9 * har + 1.0 * mel + 0.35 * smp
    I = ir(1.25, 5)
    wet = np.stack([signal.fftconvolve(send[c], I[c])[: mix.shape[1]] for c in range(2)])
    mix = mix + 0.16 * wet
    e = int((TOTAL - 0.35) * SR)
    mix[:, e:] *= np.clip(1 - np.arange(mix.shape[1] - e) / (0.35 * SR), 0, 1)[None]
    mix = mix[:, : int(TOTAL * SR)]
    pk = np.abs(mix).max()
    mix *= 0.7 / pk
    sf.write(f"{OUT}/music.wav", mix.T, SR, subtype="PCM_24")
    print("music.wav", round(mix.shape[1] / SR, 2), "s, peak was", round(float(pk), 2))


if __name__ == "__main__":
    main()
