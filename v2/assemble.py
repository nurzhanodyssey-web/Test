"""Assemble video 2:  python3 v2/assemble.py [--preview]
  1. one clip per shot, frame-exact to the timeline (3D clips get text overlays from v2/ov.py)
  2. music + sfx under the voiceover (reuses the synth kit of tools/score.py)
  3. renders2/final.mp4 (-14 LUFS)
--preview: missing 3D clips become a dark placeholder card instead of stopping."""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

V2 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V2)
sys.path.insert(0, V2)
sys.path.insert(0, f"{R}/tools")
import d2lib as L  # noqa: E402
from ov import OV  # noqa: E402

TL = json.load(open(f"{R}/project2/timeline.json"))
WORDS = json.load(open(f"{R}/project2/words.json"))
FPS = 24
W, H = 1920, 1080
OUT = f"{R}/renders2"
CL = f"{OUT}/c"
AUD = f"{OUT}/audio"
F0 = [round(s["t0"] * FPS) for s in TL]
F1 = F0[1:] + [round(TL[-1]["t1"] * FPS)]
TOTAL = F1[-1] / FPS


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def make_wt(sh):
    def wt(word, n=1):
        c = 0
        for x in WORDS:
            if sh["t0"] - 0.2 <= x["start"] < sh["t1"] and norm(x["word"]) == norm(word):
                c += 1
                if c == n:
                    return x["start"] - sh["t0"]
        return None
    return wt


def src_of(sh):
    return f"{OUT}/{'b' if sh['kind'] == 'B' else 'd'}/{sh['id']}.mp4"


def enc(out):
    return subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                             "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)


def frames_of(path):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield Image.frombytes("RGB", (W, H), b)
    p.wait()


def placeholder(sh):
    img = L.dark_bg((40, 20, 20))
    L.label(img, f"3D: {sh['id']} (rendering)", W / 2, H / 2, 70, L.WHITE, 1.0, "c", "ExtraBold")
    return img


def build_clip(i, sh, preview):
    n = F1[i] - F0[i]
    out = f"{CL}/{i:03d}_{sh['id']}.mp4"
    src = src_of(sh)
    have = os.path.exists(src)
    stamp_ = f"{out}.src"
    sig = f"{n}|{os.path.getmtime(src) if have else 'ph'}|{os.path.getmtime(V2 + '/ov.py') if sh['id'] in OV else ''}"
    if os.path.exists(out) and os.path.exists(stamp_) and open(stamp_).read() == sig:
        return out
    if not have and not preview:
        sys.exit(f"missing {src}")
    e = enc(out + ".tmp.mp4")
    T = n / FPS
    fn = OV.get(sh["id"])
    wt = make_wt(sh)
    it = frames_of(src) if have else iter(())
    last = placeholder(sh) if not have else None
    for f in range(n):
        im = next(it, None)
        if im is None:
            im = last.copy()
        else:
            last = im
        if fn:
            im = im.copy()
            fn(im, f / FPS, T, wt)
        e.stdin.write(im.convert("RGB").tobytes())
    e.stdin.close()
    e.wait()
    if hasattr(it, "close"):
        it.close()
    os.replace(out + ".tmp.mp4", out)
    open(stamp_, "w").write(sig)
    return out


# ------------------------------------------------------------------ audio
SECTIONS2 = [("toss", "hook", 57, True, 96, 0.60), ("fleamarket", "egg", 55, False, 96, 0.50),
             ("notdollars", "bomb", 50, True, 104, 0.75), ("cotten", "quadriga", 52, True, 100, 0.65),
             ("emptyroom", "amber", 53, True, 84, 0.50), ("newway", "stefan", 55, True, 100, 0.60),
             ("wales", "howells", 57, False, 100, 0.55), ("ocean", "sanjose", 50, True, 88, 0.70),
             ("tokyo", "gox", 52, True, 108, 0.80), ("crowd", "finale", 53, True, 80, 0.45)]


def audio():
    import score as S
    from dsp import read_wav, write_wav, integrated, dbg, pan, rng
    import instruments as I
    import sfx_gen as G
    os.makedirs(AUD, exist_ok=True)
    idx = {s["id"]: i for i, s in enumerate(TL)}
    starts = {i: F0[i] / FPS for i in range(len(TL))}
    S.TOTAL = TOTAL
    S.t_start = lambda n: starts[n]
    S.SECTIONS = [(idx[a], b, c, d, e, f) for a, b, c, d, e, f in SECTIONS2]
    S.OUT = AUD
    # cut whooshes: every shot change inside a story (story changes get the big whoosh+hit from score.sfx)
    big = {idx[a] for a, *_ in SECTIONS2}
    hits = [{"t": starts[i], "cut": True} for i in range(1, len(TL)) if i not in big]
    json.dump(hits, open(f"{AUD}/hook_hits.json", "w"))
    S.TL = {i: {"vo": s["vo"]} for i, s in enumerate(TL)}
    S.MONEY = re.compile(r"[$£]\s?\d|million|billion|trillion|thousand dollars", re.I)
    S.BOOM = re.compile(r"slams|explodes|destroys|drop it|sinks|arrested|stops letting|crash", re.I)
    vo_path = f"{AUD}/vo.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{R}/project2/vo_part1.mp3", "-i", f"{R}/project2/vo_part2.mp3",
                    "-filter_complex", f"[0][1]concat=n=2:v=0:a=1,apad=whole_dur={TOTAL}", "-ar", "48000", "-ac", "2",
                    "-t", str(TOTAL), vo_path], check=True)
    vo, _ = read_wav(vo_path)
    vo = vo if vo.ndim == 2 and vo.shape[0] == 2 else np.stack([vo, vo])
    print("music...", flush=True)
    m = S.music()
    print("sfx...", flush=True)
    s = S.sfx()
    n = vo.shape[1]
    m = np.pad(m[:, :n], ((0, 0), (0, max(0, n - m.shape[1]))))
    s = np.pad(s[:, :n], ((0, 0), (0, max(0, n - s.shape[1]))))
    duck = S.speech_env(vo)
    lv = integrated(vo)
    m *= dbg(lv - 8 - integrated(m))
    m *= dbg(-6 * duck)
    s *= dbg(lv - 9 - integrated(s))
    mix = vo + m + s
    pk = np.abs(mix).max()
    if pk > 0.98:
        mix *= 0.98 / pk
    write_wav(f"{AUD}/mix.wav", mix)
    print("mix ok", round(lv, 1), round(integrated(m), 1), round(integrated(s), 1), flush=True)


def main():
    preview = "--preview" in sys.argv
    os.makedirs(CL, exist_ok=True)
    clips = []
    for i, sh in enumerate(TL):
        clips.append(build_clip(i, sh, preview))
        print("clip", i, sh["id"], flush=True)
    if "--noaudio" not in sys.argv or not os.path.exists(f"{AUD}/mix.wav"):
        audio()
    lst = f"{OUT}/_final.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    out = f"{OUT}/{'preview' if preview else 'final'}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", f"{AUD}/mix.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out)


if __name__ == "__main__":
    main()
