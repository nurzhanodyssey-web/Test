"""Assemble video 3:  python3 v3/assemble3.py [--watch | --all [n] | --audio | --preview | --final]
  --watch    builds the 1080p clip of a shot as soon as its picture is ready (runs next to the render queue)
  --all      builds every clip that is not up to date, n (3) at a time, and ends
  --audio    voice + music + sound effects -> renders3/audio/mix.wav
  --preview  everything that exists (missing shots = dark cards) -> renders3/preview.mp4
  --final    all shots -> renders3/final.mp4 (-14 LUFS)
One clip per shot in renders3/c, frame-exact to the timeline; 3D clips get their overlays (v3/ov_shots.py) here."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import glob
import json
import os
import re
import subprocess
import sys
import time

import numpy as np

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
sys.path.insert(0, V3)
sys.path.insert(0, f"{R}/tools")
sys.path.insert(0, f"{R}/.claude/skills/cartoon-3d-short/templates/audio")
TL = json.load(open(f"{R}/{PROJ}/timeline.json"))
FPS, W, H = 24, 1920, 1080
OUT = f"{R}/{REN}"
CL, AUD = f"{OUT}/c", f"{OUT}/audio"
TOTAL = TL[-1]["f1"] / FPS


def src_of(s):
    b = f"{OUT}/b/{s['id']}.mp4"
    if s["kind"] == "F":                                                     # flat pictures of video 5
        return f"{OUT}/f/{s['id']}.mp4"
    return b if s["kind"] == "B" or s["id"] == "hotels" else f"{OUT}/p/{s['id']}.mp4" if s["kind"] == "P" else f"{OUT}/d/{s['id']}.mp4"


_FN = {}


def fn_text(sid):
    """source text of the overlay function, so a clip is rebuilt only when its own overlay changed"""
    if VID == "5" and sid not in ("",):                                       # captions of video 5 stand in a table
        import ov5
        import inspect
        f = ov5.OV.get(sid)
        return (repr(ov5.CAPS.get(sid)) + inspect.getsource(f)) if f else ""
    if not _FN:
        t = open(f"{V3}/ov_shots.py" if VID == "3" else f"{V}/ov{VID}.py").read()
        for m in re.finditer(r'(?ms)^@ov\((.*?)\)\n(def .*?)(?=^@ov|^def |^[A-Z_]+ = |\Z)', t):
            for i in re.findall(r'"(\w+)"', m[1]):
                _FN[i] = m[2]
        _FN.setdefault("", "")
    return _FN.get(sid, "")


def sig_of(s):
    import hashlib
    p = src_of(s)
    if not os.path.exists(p):
        return None
    return f"{s['n']}|{os.path.getmtime(p):.0f}|{hashlib.md5(fn_text(s['id']).encode()).hexdigest()[:10]}"


def clip(s):
    return f"{CL}/{s['id']}.mp4"


def fresh(s):
    c, q = clip(s), sig_of(s)
    return q and os.path.exists(c) and os.path.exists(c + ".src") and open(c + ".src").read() == q


def build(s):
    import ov3
    ov3.load()
    q = sig_of(s)
    out, src = clip(s), src_of(s)
    J = f"{OUT}/b/{s['id']}.json"
    trk = json.load(open(J)) if os.path.exists(J) and s["id"] in ov3.OV else {}
    d = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-g", "48", "-pix_fmt", "yuv420p", "-threads", "2", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    last = None
    for f in range(1, s["n"] + 1):
        b = d.stdout.read(W * H * 3) if d else b""
        if len(b) == W * H * 3:
            last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        if last is None:
            raise SystemExit(f"no picture in {src}")
        im = ov3.draw(s["id"], last, f, s, trk) if s["id"] in ov3.OV else last
        e.stdin.write(np.ascontiguousarray(im).tobytes())
    d.stdout.close()
    d.wait()
    e.stdin.close()
    if e.wait():
        raise SystemExit(f"encoder failed on {s['id']}")
    os.replace(out + ".tmp.mp4", out)
    open(out + ".src", "w").write(q)


def watch():
    os.makedirs(CL, exist_ok=True)
    while True:
        todo = [s for s in TL if sig_of(s) and not fresh(s) and time.time() - os.path.getmtime(src_of(s)) > 4]
        if not todo:
            if all(sig_of(s) and fresh(s) for s in TL):
                print("all clips are ready", flush=True)
                return
            if os.path.exists(f"{OUT}/STOPW"):
                print("stopped", flush=True)
                return
            time.sleep(5)
            _FN.clear()
            continue
        t = time.time()
        r = subprocess.run([sys.executable, __file__, "--build", todo[0]["id"]])       # own process: takes the newest overlay code
        print(time.strftime("%H:%M:%S"), todo[0]["id"], "ok" if r.returncode == 0 else "FAILED", f"{time.time() - t:.0f}s", len(todo) - 1, "left", flush=True)
        if r.returncode:
            time.sleep(20)
        _FN.clear()


def build_all(k):
    os.makedirs(CL, exist_ok=True)
    todo = [s["id"] for s in TL if sig_of(s) and not fresh(s)]
    run, t0, left = {}, time.time(), len(todo)
    print(left, "clips to build", flush=True)
    while todo or run:
        while todo and len(run) < k:
            i = todo.pop(0)
            run[i] = subprocess.Popen(["nice", "-n", "5", sys.executable, __file__, "--build", i])
        for i, p in list(run.items()):
            if p.poll() is not None:
                del run[i]
                left -= 1
                print(time.strftime("%H:%M:%S"), i, "ok" if p.returncode == 0 else "FAILED", left, "left", flush=True)
        time.sleep(0.3)
    print(f"finished in {time.time() - t0:.0f}s; not up to date:", *[s["id"] for s in TL if not fresh(s)], flush=True)


def card(s):
    """placeholder for a shot that is not rendered yet"""
    out = f"{CL}/_{s['id']}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=0x301818:s={W}x{H}:r={FPS}", "-frames:v", str(s["n"]),
                    "-vf", f"drawtext=text='3D {s['id']}':fontsize=80:fontcolor=white:x=(w-tw)/2:y=(h-th)/2:fontfile={R}/assets/fonts/ShareTech.ttf",
                    "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-g", "48", "-pix_fmt", "yuv420p", out], check=True)
    return out


def audio():
    import score as S
    from dsp import dbg, integrated, momentary, read_wav, write_wav
    from scipy import signal
    os.makedirs(AUD, exist_ok=True)
    vo_path = f"{AUD}/vo.wav"
    P = [x for k in (1, 2, 3) for x in ("-i", f"{R}/{PROJ}/vo_part{k}.mp3")]
    F = f"[0][1][2]concat=n=3:v=0:a=1,highpass=f=65,apad=whole_dur={TOTAL}"
    if VID == "5":                                                           # vo.wav comes from v5/voice5.py, it stays untouched
        P, F, vo_path = ["-i", vo_path], f"[0]highpass=f=65,apad=whole_dur={TOTAL}", f"{AUD}/vo_mix.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *P, "-filter_complex", F,
                    "-ar", "48000", "-ac", "2", "-t", str(TOTAL), vo_path], check=True)
    vo, _ = read_wav(vo_path)
    m, _ = read_wav(f"{AUD}/music.wav")
    s, _ = read_wav(f"{AUD}/sfx.wav")
    n = vo.shape[1]
    m, s = (np.pad(x[:, :n], ((0, 0), (0, max(0, n - x.shape[1])))) for x in (m, s))
    vo = vo * dbg(-16 - integrated(vo))
    duck = S.speech_env(vo)
    m = m * dbg(-23.5 - integrated(m)) * dbg(-6.0 * duck)
    if os.path.exists(f"{R}/{PROJ}/ride.json"):                              # the music a little up or down in some shots (dB)
        G, fr_ = json.load(open(f"{R}/{PROJ}/ride.json")), np.zeros(n // 2000 + 1)
        for q in TL:
            fr_[q["f0"]:q["f1"]] = G.get(q["id"], 0)
        k_ = np.hanning(15)
        fr_ = np.convolve(np.pad(fr_, 7, "edge"), k_ / k_.sum(), "valid")
        m = m * dbg(np.interp(np.arange(n), np.arange(len(fr_)) * 2000, fr_)).astype(np.float32)
    s = s * 2.0 * dbg(-2.5) * dbg(-1.5 * duck)                               # sfx.wav is stored at half level
    # an effect must never cover a word: where it comes closer than 6 dB to the voice it is turned down (at most 10 dB)
    from scipy.ndimage import minimum_filter1d, uniform_filter1d as uf
    win, hop = int(0.4 * 48000), int(0.05 * 48000)
    kw = signal.butter(2, 150, "high", fs=48000, output="sos")

    def lev(x):
        return 10 * np.log10(uf((signal.sosfilt(kw, x) ** 2).mean(0).astype(np.float64), win)[::hop] + 1e-9)
    ev, es = lev(vo), lev(s)
    red = np.where(ev > -32, np.clip(ev - 6.0 - es, -10, 0), 0)
    red = uf(minimum_filter1d(red, 5), 5)
    s = s * dbg(np.interp(np.arange(n), np.arange(len(red)) * hop, red))
    es = lev(s)
    bad = np.where((ev > -30) & (es > ev - 4.0))[0]
    L = {}
    for i in bad:
        t = i * hop / 48000
        sh = next((q for q in TL if q["f0"] <= t * 24 < q["f1"]), TL[-1])
        L.setdefault(sh["id"], []).append((round(t * 24 - sh["f0"]), round(float(es[i] - ev[i]), 1)))
    print(f"turned down {100 * float((red < -1).mean()):.1f}% of the time; still close to the voice:", {k: max(v, key=lambda q: q[1]) + (len(v),) for k, v in L.items()})
    mix = (vo + m + s) * dbg(1.9)
    # soft limiter: only the peaks above -2 dBFS are pulled down
    a = np.abs(mix).max(0)
    k = int(0.004 * 48000)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    g = np.minimum(1.0, 0.80 / np.maximum(maximum_filter1d(a, 2 * k + 1), 1e-6))
    g = uniform_filter1d(np.minimum(g, 1), 2 * k + 1)
    mix = mix * g
    mix = mix * dbg(min(0.0, -14.0 - integrated(mix)))
    write_wav(f"{AUD}/mix.wav", mix)
    print(f"voice {integrated(vo):.1f}  music {integrated(m):.1f}  sfx {integrated(s):.1f}  mix {integrated(mix):.1f} LUFS, limiter works {100 * float((g < 0.97).mean()):.1f}% of the time, peak {np.abs(mix).max():.2f}")


def join(preview):
    L = []
    miss = [s["id"] for s in TL if not fresh(s)]
    if miss and not preview:
        raise SystemExit("not ready: " + " ".join(miss))
    for s in TL:
        L.append(clip(s) if os.path.exists(clip(s)) else card(s))
    lst = f"{OUT}/_final.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in L))
    out = f"{OUT}/{'preview' if preview else 'final'}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", f"{AUD}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    print(out, f"{os.path.getsize(out) / 2 ** 20:.0f} MiB", "missing:" if miss else "", *miss)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--build" in a:
        build(next(s for s in TL if s["id"] == a[a.index("--build") + 1]))
    elif "--watch" in a:
        watch()
    elif "--all" in a:
        build_all(int((a + ["3"])[a.index("--all") + 1]))
    elif "--audio" in a:
        audio()
    elif "--final" in a:
        join(False)
    else:
        join(True)
