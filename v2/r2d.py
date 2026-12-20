"""Render 2D shots of video 2:  python3 v2/r2d.py [id ...] [--still SEC] [--force]
Each shot module v2/d2_*.py defines SHOTS = {id: fn(t, T, S) -> PIL RGB}. Output renders2/d/<id>.mp4."""
import glob
import importlib
import json
import os
import re
import subprocess
import sys

V2 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V2)
sys.path.insert(0, V2)
import d2lib as L  # noqa: E402

TL = json.load(open(os.path.join(R, "project2", "timeline.json")))
WORDS = json.load(open(os.path.join(R, "project2", "words.json")))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def shots():
    out = {}
    for f in sorted(glob.glob(os.path.join(V2, "d2_*.py"))):
        out.update(importlib.import_module(os.path.basename(f)[:-3]).SHOTS)
    return out


def make_wt(sh):
    """wt('word', n=1) -> seconds into the shot where the n-th matching word starts (None if absent)"""
    def wt(word, n=1, default=None):
        w = norm(word)
        c = 0
        for x in WORDS:
            if sh["t0"] - 0.2 <= x["start"] < sh["t1"] and norm(x["word"]) == w:
                c += 1
                if c == n:
                    return max(0.0, x["start"] - sh["t0"])
        return default
    return wt


def render(sid, fn, still=None, force=False):
    sh = next(s for s in TL if s["id"] == sid)
    T = sh["dur"]
    N = max(2, round(T * L.FPS))
    S = {"wt": make_wt(sh), "id": sid}
    if still is not None:
        os.makedirs(os.path.join(R, "renders2", "test"), exist_ok=True)
        fn(float(still), T, S).save(os.path.join(R, "renders2", "test", f"d_{sid}_{still}.png"))
        return
    out = os.path.join(R, "renders2", "d", f"{sid}.mp4")
    if os.path.exists(out) and not force:
        return
    os.makedirs(os.path.dirname(out), exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L.W}x{L.H}",
                            "-r", str(L.FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", out + ".tmp.mp4"],
                           stdin=subprocess.PIPE)
    for f in range(N):
        im = fn(f / L.FPS, T, S).convert("RGB")
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    os.replace(out + ".tmp.mp4", out)
    print("2d done", sid, flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    still = sys.argv[sys.argv.index("--still") + 1] if "--still" in sys.argv else None
    if still in args:
        args.remove(still)
    S = shots()
    ids = args or [s["id"] for s in TL if s["id"] in S]
    for sid in ids:
        render(sid, S[sid], still, "--force" in sys.argv)
