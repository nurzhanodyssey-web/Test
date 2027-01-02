"""The narration of the whole video: the four recorded files -> one even voice, a little faster, with pauses chosen for the picture.
python3 v6/vo6.py  ->  renders6/audio/vo.wav (48 kHz), project6/words.json   (word times of the recording: project6/align.json, tools/align.py)
The phrases of the hook are put exactly where the approved hook needs them."""
import json
import os
import re
import subprocess
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, f"{R}/v5")
from voice5 import SR, eq, load, lufs, tone  # noqa: E402

P6, OUT = f"{R}/project6", f"{R}/renders6/audio"
TEMPO = 1.08
CAP = dict(end=0.27, comma=0.17, word=0.11, para=0.46)                         # longest pause kept, seconds in the finished voice
# the hook: (first words, start in s, longest duration in s)
HOOK = [("Out of", 0.10, 1.48), ("fewer than", 1.80, 1.80), ("Only two", 4.05, 1.80), ("This crystal?", 6.68, 0.72), ("There is one.", 7.66, 0.95), ("In the entire", 8.72, 1.40),
        ("And this atom", 10.28, 1.62), ("that right", 11.98, 1.20), ("zero.", 13.58, 0.72), ("So, what's", 15.35, 2.60)]
DROP = [(337.62, 338.655)]                                                     # taken out of the recording: a name that is not in the final text, seconds in the joined files
START = 20.05                                                                  # the first word after the hook
# pauses made on purpose: (last words before the pause, seconds)
PAUSE = [("for your wallet.", 0.45), ("Every single year.", 0.50), ("advertising agency.", 0.75), ("home right now.", 0.45), ("like gravel.", 0.75), ("higher we climb.", 0.70), ("First step.", 0.45), ("than fifty. Geneva", 0.95),
         ("something's missing.", 0.50), ("same thing.", 0.45), ("Nothing. Your", 0.85), ("all of them.", 0.45), ("be born.", 0.75), ("isn't gold.", 0.35), ("five-star restaurant.", 0.95), ("active donors.", 0.65), ("he fell?", 0.50), ("own ticket.", 0.80),
         ("golden money.", 0.60), ("1933.", 0.45), ("Melt the rest.", 0.50), ("And they did.", 0.45), ("the building.", 0.75), ("dollars for it.", 0.75), ("bucks.", 0.35), ("pizza with it.", 0.40), ("Please don't.", 1.00),
         ("Next step.", 0.45), ("Two. This", 0.95), ("Najin.", 0.40), ("With rifles.", 0.40), ("Day and night.", 0.75), ("on Tinder.", 0.45), ("not joking.", 0.50), ("depends on me.\"", 0.50), ("Loves grass.", 0.90), ("he died.", 0.60), ("were two.", 0.50), ("them female.", 0.80),
         ("a thermos.", 0.95), ("Higher.", 0.45), ("One. And", 0.75), ("the only one. First:", 0.80), ("piece of paper.", 0.55), ("six shillings.", 0.50), ("ever sold.", 0.75), ("with the stamp.", 0.60), ("only one.\"", 0.75), ("stay rare.", 0.85),
         ("the planet.", 0.50), ("It isn't.", 0.45), ("a male.", 0.45), ("for a female.", 0.60), ("artificial intelligence.", 0.50), ("Nothing. Today", 0.75), ("it's himself.", 0.85), ("that name.", 0.85),
         ("the crystal.", 0.50), ("Nothing special.", 0.45), ("a second one. One", 0.50), ("paper clip.", 0.70), ("dish once.", 0.95), ("beat one?", 0.50), ("go to zero.", 0.85), ("This is oganesson.", 0.45), ("at a time.", 0.60), ("four months.", 0.40), ("billion shots.", 0.55), ("one atom. Maybe", 0.45), ("Maybe two.", 0.75),
         ("it was gone.", 0.65), ("a blink.", 0.60), ("is zero.", 1.00), ("than zero.", 0.60), ("Right?", 1.30), ("more step?", 0.95), ("been cheating.", 0.45), ("that diamond.", 0.90), ("Literally raining.", 0.45), ("trillion carats.", 0.45), ("Beatles song.", 0.45), ("jewelry store.", 0.80),
         ("the Moon.", 0.38), ("Mars.", 0.38), ("we've discovered.", 0.55), ("years of life.", 0.60), ("has it.", 0.55), ("This one.", 1.10), ("here it is.", 0.60), ("thing on Earth. It's", 2.10), ("piece of wood.", 1.40), ("Yes.", 0.30), ("Wood. There", 0.55), ("nobody cares.", 0.45), ("We burn it.", 0.40), ("the stick.", 0.60), ("the universe. Okay", 0.85),
         ("out of cheese.", 0.90), ("Your table.", 0.35), ("old door.", 0.55), ("is gravel.", 0.45), ("your pencil? That", 0.40), ("a museum.", 0.40), ("With bodyguards.", 0.80), ("your gold.", 0.45), ("a chair.", 1.00), ("even rarer.", 0.45), ("then subscribes.", 0.50), ("Come on.", 0.45)]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def find(W, phrase, pos=0):
    c = [norm(x) for x in phrase.split()]
    for k in range(pos, len(W) - len(c) + 1):
        if [norm(w["word"]) for w in W[k:k + len(c)]] == c:
            return k
    raise SystemExit(f"not found after word {pos}: {phrase}")


def stretch(y, k):
    if abs(k - 1) < 0.003:
        return y
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"rubberband=tempo={k}:pitchq=quality:transients=smooth:formant=preserved", "-f", "f32le", "-"], input=y.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def compress(x, thr, ratio=2.2, att=0.006, rel=0.12):
    """evens out loud and quiet words, 1 ms steps"""
    k = SR // 1000
    e = np.abs(np.pad(x, (0, -len(x) % k))).reshape(-1, k).max(1)
    a, b, v, y = np.exp(-0.001 / att), np.exp(-0.001 / rel), 0.0, np.empty(len(e))
    for i, q in enumerate(e):
        v = a * v + (1 - a) * q if q > v else b * v + (1 - b) * q
        y[i] = v
    l = 20 * np.log10(y + 1e-9)  # noqa: E741
    g = np.where(l > thr, (thr - l) * (1 - 1 / ratio), 0.0)
    return x * 10 ** (np.interp(np.arange(len(x)), np.arange(len(g)) * k, g) / 20)


def silences(x):
    """[(from, to)] in seconds: quiet stretches"""
    h = SR // 100
    e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1))
    q = e < np.percentile(e, 90) * 10 ** (-34 / 20)
    d = np.flatnonzero(np.diff(np.r_[0, q.astype(int), 0]))
    return [(a / 100, b / 100) for a, b in zip(d[::2], d[1::2]) if b - a >= 4]


def main():
    AL = json.load(open(f"{P6}/align.json"))
    text = open(f"{P6}/voiceover-EN.txt").read()
    X = [load(f"{P6}/vo_part{i}.mp3") for i in (1, 2, 3, 4)]
    T = [tone(x) for x in X]
    ref = np.nanmean([v for _, v in T], 0)
    Y, off, t0 = [], [], 0.0
    for p, x in enumerate(X):
        c, v = T[p]
        g = np.nan_to_num(np.clip(np.convolve(np.pad(np.nan_to_num(ref - v), 1, "edge"), [0.25, 0.5, 0.25], "valid"), -4, 4))
        print("part", p + 1, f"{lufs(x):.1f} LUFS, tone, dB:", " ".join(f"{int(a)}:{b:+.1f}" for a, b in zip(c, g) if abs(b) > 1.0) or "same")
        x = eq(x, c, g) if np.abs(g).max() > 1.0 else x
        x = x * 10 ** ((-18.0 - lufs(x)) / 20)
        x = compress(x, -19)
        x = x * 10 ** ((-18.0 - lufs(x)) / 20)
        Y.append(x)
        off.append(t0)
        t0 += len(x) / SR
    x = np.concatenate(Y)
    W = AL
    for a, b in DROP:
        x = np.concatenate([x[:int(a * SR)] * 1.0, x[int(b * SR):]])
        for w in W:
            for q in ("start", "end"):
                w[q] -= (b - a) if w[q] >= b - 0.03 else max(0.0, w[q] - a)
    n, para = 0, set()
    for q in re.split(r"\n\s*\n", text.strip()):
        n += len(q.split())
        para.add(n - 1)
    want, pos = {}, 0
    for ph, s in PAUSE:                                                        # "x y. Next" : the pause is before the last word if that starts a sentence
        ws = ph.split()
        k = find(W, ph, pos)
        e = k + len(ws) - 1
        if len(ws) > 1 and re.search(r"[.?!]\"?$", ws[-2]) and not re.search(r"[.?!]\"?$", ws[-1]):
            e -= 1
        want[e] = s * 0.92
        pos = k + 1
    S = silences(x)

    own = {}                                                                   # every silence belongs to one gap between two words, a full stop draws it
    for p, q in S:
        m = (p + q) / 2
        if q < W[0]["start"] + 0.1 or m > W[-1]["end"] - 0.15:
            continue
        k = min(range(len(W) - 1), key=lambda i: abs((W[i]["end"] + W[i + 1]["start"]) / 2 - m) - (0.16 if W[i]["word"][-1] in ".?!\"" else 0.10 if W[i]["word"][-1] in ",;" else 0))
        if k not in own or own[k][1] - own[k][0] < q - p:
            own[k] = (p, q)

    def edges(i):
        """silence between the words i and i + 1: (end of the sound, start of the next one)"""
        return own.get(i)
    # ---- segments of sound (from, to) with the pause wanted after them
    hook = [find(W, h[0]) for h in HOOK] + [find(W, "If you said diamonds")]
    segs, i0, a = [], 0, 0.0
    first = S[0] if S and S[0][0] < 0.02 else (0, W[0]["start"])
    a = max(0.0, first[1] - 0.03)
    for i in range(len(W) - 1):
        e = edges(i)
        t = W[i]["word"]
        if i + 1 in hook:
            s, need = None, True
        elif i in want:
            s, need = want[i], True
        else:
            s = CAP["para"] if i in para else CAP["end"] if re.search(r"[.?!:][\"”']?$", t) else CAP["comma"] if t[-1] in ",;" else CAP["word"]
            need = e is not None and (e[1] - e[0]) / TEMPO > s + 0.02
        if not need:
            continue
        if e is None:                                                          # no real silence: cut at the quietest point
            lo, hi = int((W[i]["end"] - 0.06) * SR), int((W[i + 1]["start"] + 0.06) * SR)
            z = np.convolve(np.abs(x[lo:hi]), np.ones(480) / 480, "same")
            m = (lo + int(np.argmin(z))) / SR
            e = (m, m)
        tail = min(0.05, (e[1] - e[0]) * 0.5)
        if e[0] + tail < a + 0.08:                                             # the same silence was taken by the word before
            print("  skipped a cut after", W[i]["word"], f"{W[i]['end']:.2f}", e)
            continue
        segs.append((a, e[0] + tail, i0, i, s, e[1] - e[0]))
        a, i0 = max(e[0] + tail, e[1] - 0.025), i + 1
    end = S[-1][0] + 0.10 if S[-1][1] > len(x) / SR - 0.05 else len(x) / SR
    segs.append((a, end, i0, len(W) - 1, 0.0, 0.0))
    # ---- lay them out
    out, words, t = [], [dict(w) for w in W], 0.0
    nh = 0
    for a, b, i0, i1, s, sil in segs:
        y = x[int(a * SR):int(b * SR)].copy()
        k = TEMPO
        if i0 < hook[-1]:
            if i0 in hook:
                _, t, mx = HOOK[hook.index(i0)]
                nxt = hook[hook.index(i0) + 1]
                last = max(q[1] for q in segs if q[2] < nxt)
                k = max(1.03, min(1.13, (last - a) / mx))
                S_k = k
                nh += 1
            k = S_k
        elif i0 == hook[-1]:
            t = START
        f = int(0.005 * SR)
        y[:f] *= np.linspace(0, 1, f)
        y[-f:] *= np.linspace(1, 0, f)
        z = stretch(y, k)
        r = (b - a) / (len(z) / SR)
        out.append((t, z))
        for i in range(i0, i1 + 1):
            words[i] = dict(word=W[i]["word"], start=round(t + max(0, W[i]["start"] - a) / r, 3), end=round(t + min(b - a, W[i]["end"] - a) / r, 3), i=i)
        t += len(z) / SR
        if s:
            t += max(0.0, s - min(0.05, sil * 0.5) / k - 0.025 / k)
    for i in range(1, len(words)):                                             # short words that the aligner squeezed between their neighbours
        w, q = words[i], words[i - 1]
        w["start"] = max(w["start"], q["start"] + 0.03)
        w["end"] = max(w["end"], w["start"] + 0.06)
        q["end"] = min(q["end"], max(w["start"], q["start"] + 0.04))
    N = int((out[-1][0] + len(out[-1][1]) / SR + 0.2) * SR)
    v = np.zeros(N, np.float32)
    for t, z in out:
        j = int(t * SR)
        v[j:j + len(z)] += z[: N - j]
    os.makedirs(OUT, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", f"{OUT}/vo.wav"], input=v.tobytes(), check=True)
    json.dump(words, open(f"{P6}/words.json", "w"), indent=0, ensure_ascii=False)
    print(f"voice {N / SR:.1f} s, {len(segs)} pieces, {len(words)} words, {lufs(v):.1f} LUFS, peak {np.abs(v).max():.2f}")
    for h, i in zip(HOOK, hook):
        j = hook[hook.index(i) + 1] - 1
        print(f"  {words[i]['start']:6.2f}-{words[j]['end']:6.2f}", " ".join(w["word"] for w in words[i:j + 1]))


if __name__ == "__main__":
    main()
