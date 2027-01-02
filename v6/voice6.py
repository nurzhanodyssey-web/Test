"""Draft narration of the hook with the open Kokoro-82M voice model (Apache-2.0), offline.
python3 v6/voice6.py <voice> [speed]  ->  renders6/audio/vo_<voice>.wav + .json (word times)
The model files (npm packages kokoro-fp16-shards and kokoro-js) are not in git: KOKORO=<folder with kokoro-fp16.onnx and voices/>"""
import json
import os
import sys

import numpy as np
import onnxruntime as ort
import soundfile as sf

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.environ.get("KOKORO", "/tmp/claude-0/s/058532008501/scratchpad/kk")
OUT = os.path.join(R, "renders6", "audio")
SR = 24000
V = {c: i for c, i in zip(';:,.!?—…"()“” ', (1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 15, 16))}
V.update({"A": 24, "I": 25, "O": 31, "Q": 33, "S": 35, "T": 36, "W": 39, "Y": 41, "ᵊ": 42, "a": 43, "b": 44, "c": 45, "d": 46, "e": 47, "f": 48, "h": 50, "i": 51, "j": 52, "k": 53, "l": 54, "m": 55, "n": 56, "o": 57,
          "p": 58, "q": 59, "r": 60, "s": 61, "t": 62, "u": 63, "v": 64, "w": 65, "x": 66, "y": 67, "z": 68, "ɑ": 69, "ɐ": 70, "ɒ": 71, "æ": 72, "ɔ": 76, "ð": 81, "ʤ": 82, "ə": 83, "ɚ": 85, "ɛ": 86, "ɜ": 87, "ɡ": 92,
          "ɪ": 102, "ŋ": 112, "θ": 119, "ɹ": 123, "ɾ": 125, "ʃ": 131, "ʧ": 133, "ʊ": 135, "ʌ": 138, "ʒ": 147, "ʔ": 148, "ˈ": 156, "ˌ": 157, "ː": 158, "ᵻ": 177})
# (words, sounds, silence after it in seconds, speed)
LINES = [
    ("Out of eight billion people,", "ˈWt ʌv ˈAt bˈɪljən pˈipᵊl,", 0.14, 1.0),
    ("fewer than fifty have this blood.", "fjˈuəɹ ðən fˈɪfti hæv ðˈɪs blˈʌd.", 0.62, 1.0),
    ("Only two of these animals are left.", "ˈOnli tˈu ʌv ðiz ˈænəmᵊlz ɑɹ lˈɛft.", 0.62, 1.0),
    ("This crystal?", "ðˈɪs kɹˈɪstᵊl?", 0.22, 0.96),
    ("There is one. In the entire world.", "ðɛɹ ɪz wˈʌn. ɪn ði ɪntˈIəɹ wˈɜɹld.", 0.70, 0.96),
    ("And this atom is so rare,", "ænd ðˈɪs ˈæTəm ɪz sˈO ɹˈɛɹ,", 0.20, 1.0),
    ("that right now, there are", "ðæt ɹˈIt nˈW, ðɛɹ ˈɑɹ", 0.50, 0.96),
    ("zero.", "zˈɪɹO.", 1.35, 0.92),
    ("So, what's the rarest thing on Earth?", "sˌO, wˌʌts ðə ɹˈɛɹəst θˈɪŋ ˌɔn ˈɜɹθ?", 0.0, 0.94),
]


def main():
    voice = sys.argv[1]
    sp = float(sys.argv[2]) if len(sys.argv) > 2 else 1.08
    os.makedirs(OUT, exist_ok=True)
    so = ort.SessionOptions()
    so.intra_op_num_threads = 2
    s = ort.InferenceSession(f"{K}/kokoro-fp16.onnx", so)
    st = sum(np.fromfile(f"{K}/voices/{v}.bin", np.float32).reshape(-1, 1, 256) for v in voice.split("+")) / len(voice.split("+"))
    out, t, L = [], 0.0, []
    for words, ph, gap, k in LINES:
        ids = [V[c] for c in ph]
        w = s.run(None, {"input_ids": np.array([[0, *ids, 0]], np.int64), "style": st[len(ids)], "speed": np.array([sp * k], np.float32)})[0][0]
        e = np.sqrt(np.convolve(w ** 2, np.ones(240) / 240, "same"))
        on = np.nonzero(e > 0.012 * 1.0)[0]
        a, b = max(0, on[0] - 360), min(len(w), on[-1] + 1200)
        w = w[a:b].copy()
        n = 240
        w[:n] *= np.linspace(0, 1, n)
        w[-n:] *= np.linspace(1, 0, n)
        L.append(dict(text=words, t0=round(t, 3), t1=round(t + len(w) / SR, 3)))
        out += [w, np.zeros(int(gap * SR), np.float32)]
        t += len(w) / SR + int(gap * SR) / SR
    x = np.concatenate(out)
    sf.write(f"{OUT}/vo_{voice}.wav", x / np.abs(x).max() * 0.9, SR)
    json.dump(L, open(f"{OUT}/vo_{voice}.json", "w"), indent=1)
    print(voice, round(len(x) / SR, 2), [(q["text"][:14], q["t0"], q["t1"]) for q in L])


main()
