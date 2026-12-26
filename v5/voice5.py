"""The recorded voice, a little faster: long pauses cut down, tempo x TEMPO, the four parts brought to one level and one tone.
python3 v5/voice5.py  ->  renders5/audio/vo.wav, project5/words.json, project5/voice_parts.json
needs the word times of each part:  project5/align.json  (tools/align.py per part)"""
import json
import os
import re
import subprocess
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P5, OUT = f"{R}/project5", f"{R}/renders5/audio"
SR = 48000
TEMPO = 1.075
CAP = dict(end=0.36, comma=0.20, word=0.12, para=0.54, hook=0.25)            # longest pause kept, seconds before the change of tempo


def load(p):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True)
    return float(re.findall(rb"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


def tone(x):
    """average level in third-octave bands of the loud frames"""
    n = 4096
    F = np.lib.stride_tricks.sliding_window_view(x, n)[::n // 2] * np.hanning(n)
    A = np.abs(np.fft.rfft(F)) ** 2
    e = A.sum(1)
    A = A[e > np.percentile(e, 45)].mean(0)
    f = np.fft.rfftfreq(n, 1 / SR)
    c = 63 * 2 ** (np.arange(0, 24) / 3)
    v = np.array([10 * np.log10(A[(f >= q / 2 ** (1 / 6)) & (f < q * 2 ** (1 / 6))].mean() + 1e-12) if ((f >= q / 2 ** (1 / 6)) & (f < q * 2 ** (1 / 6))).any() else np.nan for q in c])
    return c, v - np.nanmean(v[3:18])


def eq(x, c, g):
    """zero-phase equaliser with the gains g (dB) at the frequencies c"""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * 10 ** (np.interp(np.log(np.maximum(f, 20)), np.log(c), g) / 20), len(x)).astype(np.float32)


def cutlist(x, W, paras, hook_end):
    """[(from, to)] pieces of silence to drop, in samples"""
    h = SR // 100
    e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1))
    ref = np.percentile(e, 90)
    q = e < ref * 10 ** (-32 / 20)
    out, i = [], 0
    while i < len(q):
        if not q[i]:
            i += 1
            continue
        j = i
        while j < len(q) and q[j]:
            j += 1
        a, b = i / 100, j / 100
        m = (a + b) / 2
        k = max([w["i"] for w in W if (w["start"] + w["end"]) / 2 < m], default=-1)
        if k < 0:
            keep = 0.08
            out.append((0, int((b - keep) * SR))) if b > keep else None
        elif k == len(W) - 1:
            if b - a > 0.10 and j >= len(q) - 3:
                out.append((int((a + 0.12) * SR), len(x)))
        else:
            t = W[k]["word"]
            c = CAP["para"] if k in paras else CAP["end"] if re.search(r"[.?!:][\"”']?$", t) else CAP["comma"] if t[-1] in ",;—" else CAP["word"]
            if k < hook_end:
                c = min(c, CAP["hook"])
            if b - a > c + 0.03:
                d = (b - a) - c
                z = a + 0.55 * c                                             # keep the tail of the word and the breath before the next one
                out.append((int(z * SR), int((z + d) * SR)))
        i = j
    return out


MUTE = [("In", "London,", "Churchill")]                                      # words taken out of the recording (he was in Washington that week), and the word after them


def mute():
    """silence the words of MUTE in vo.wav (the timing stays), mark them in words.json"""
    words = json.load(open(f"{P5}/words.json"))
    y = load(f"{OUT}/vo.wav").copy()
    for *cut, nxt in MUTE:
        i = next(i for i in range(len(words)) if [w["word"] for w in words[i:i + len(cut) + 1]] == [*cut, nxt])
        for w in words[i:i + len(cut)]:
            w["mute"] = True
        h = int(0.02 * SR)
        a, b = int(((words[i - 1]["end"] + words[i]["start"]) / 2 + 0.03) * SR), int((words[i + len(cut)]["start"] - 0.06) * SR)
        y[a - h:a] *= np.linspace(1, 0, h)
        y[a:b] = 0
        y[b:b + h] *= np.linspace(0, 1, h)
        print("muted", " ".join(cut), f"{a / SR:.2f}-{b / SR:.2f} s")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", f"{OUT}/vo.wav"], input=y.tobytes(), check=True)
    json.dump(words, open(f"{P5}/words.json", "w"), indent=0, ensure_ascii=False)


def main():
    AL = json.load(open(f"{P5}/align.json"))
    X = [load(f"{P5}/vo_part{i}.mp3") for i in (1, 2, 3, 4)]
    T = [tone(x) for x in X]
    ref = np.nanmean([v for _, v in T[1:]], 0)
    pieces, words, parts, t0, n0 = [], [], [], 0.0, 0
    for p, (x, W) in enumerate(zip(X, AL)):
        c, v = T[p]
        g = np.nan_to_num(np.clip(np.convolve(np.pad(np.nan_to_num(ref - v), 1, "edge"), [0.25, 0.5, 0.25], "valid"), -4, 4))
        print("part", p + 1, "tone, dB:", " ".join(f"{int(a)}:{b:+.1f}" for a, b in zip(c, g) if abs(b) > 1.0) or "same")
        x = eq(x, c, g) if np.abs(g).max() > 1.0 else x
        x = x * 10 ** ((-18.0 - lufs(x)) / 20)
        text = open(f"{P5}/vo_part{p + 1}.txt").read()
        n, paras = 0, set()
        for q in re.split(r"\n\s*\n", text.strip()):
            n += len(q.split())
            paras.add(n - 1)
        hook = next((w["i"] for w in W if w["word"].startswith("Welcome")), 0) if p == 0 else 0
        C = cutlist(x, W, paras if p else {q for q in paras if q >= hook}, hook)
        keep, pos = [], 0
        F = int(0.006 * SR)
        for a, b in C:
            keep.append((pos, a))
            pos = b
        keep.append((pos, len(x)))
        y = []
        for a, b in keep:
            s = x[a:b].copy()
            if len(s) > 2 * F:
                s[:F] *= np.linspace(0, 1, F)
                s[-F:] *= np.linspace(1, 0, F)
            y.append(s)
        y = np.concatenate(y)
        gone = lambda t: sum(min(b, max(a, t * SR)) - a for a, b in C) / SR  # noqa: E731
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"rubberband=tempo={TEMPO}:pitchq=quality:transients=smooth:formant=preserved", "-f", "f32le", "-"], input=y.tobytes(), capture_output=True, check=True)
        z = np.frombuffer(r.stdout, np.float32)
        k = len(y) / len(z)
        parts.append(round(t0, 3))
        for w in W:
            words.append(dict(word=w["word"], start=round(t0 + (w["start"] - gone(w["start"])) / k, 3), end=round(t0 + (w["end"] - gone(w["end"])) / k, 3), i=len(words)))
        print(f"part {p + 1}: {len(x) / SR:.1f} s -> pauses out {len(y) / SR:.1f} -> tempo {len(z) / SR:.1f}, {len(C)} cuts")
        gap = np.zeros(int((0.34 if p < 3 else 0.0) * SR), np.float32)
        pieces += [z, gap]
        t0 += (len(z) + len(gap)) / SR
    y = np.concatenate(pieces)
    os.makedirs(OUT, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", f"{OUT}/vo.wav"], input=y.tobytes(), check=True)
    json.dump(words, open(f"{P5}/words.json", "w"), indent=0, ensure_ascii=False)
    json.dump(parts, open(f"{P5}/voice_parts.json", "w"))
    print(f"voice {len(y) / SR:.1f} s, {len(words)} words, {len(words) / (len(y) / SR) * 60:.0f} words a minute, {lufs(y):.1f} LUFS")


if __name__ == "__main__":
    if sys.argv[1:] != ["mute"]:
        main()
    mute()
