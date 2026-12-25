"""Flat shots of video 5:
  python3 v5/render5.py sheet out.jpg "id t [t ...]" ...   test pictures (t = seconds, or 40% of the shot)
  python3 v5/render5.py clip id ...                        renders5/f/<id>.mp4
  python3 v5/render5.py all [procs]                        every flat shot that is not up to date
  python3 v5/render5.py cues                               project5/cues.json (times of everything that appears, for the sounds)"""
import glob
import hashlib
import importlib
import inspect
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cv2  # noqa: E402
import numpy as np  # noqa: E402

import flat  # noqa: E402
from flat import BY, FPS, F, H, R, SH, W  # noqa: E402

for m in sorted(glob.glob(HERE + "/s_*.py")):
    importlib.import_module(os.path.basename(m)[:-3])
flat.load_tl()
IDS = [s["id"] for s in flat.TL]
OUT = f"{R}/renders5"


def frame(i, k):
    """k = frame of the shot, 0 .. n-1"""
    c = F(BY[i], k / FPS)
    SH[i](c)

    def prev():
        j = IDS.index(i) - 1
        if j < 0:
            return np.zeros((H, W, 3), np.float32)
        p = BY[IDS[j]]
        if p["kind"] == "F" and p["id"] in SH:
            q = F(p, (p["n"] - 1) / FPS)
            SH[p["id"]](q)
            q.post = []
            return q.out().astype(np.float32) / 255
        v = cv2.VideoCapture(f"{OUT}/c/{p['id']}.mp4")
        v.set(cv2.CAP_PROP_POS_FRAMES, p["n"] - 1)
        ok, im = v.read()
        return im[..., ::-1].astype(np.float32) / 255 if ok else np.zeros((H, W, 3), np.float32)
    return c.out(prev)


def sig(i):
    """source of the shot and of the helpers + its timing"""
    s = BY[i]
    src = inspect.getsource(SH[i]) + json.dumps([s["n"], s["words"]])
    return hashlib.md5(src.encode()).hexdigest()


def clip(i, crf=16):
    os.makedirs(f"{OUT}/f", exist_ok=True)
    o = f"{OUT}/f/{i}.mp4"
    t = time.time()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                          "-c:v", "libx264", "-crf", str(crf), "-preset", "fast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-threads", "1", o + ".tmp.mp4"], stdin=subprocess.PIPE)
    n = BY[i]["n"]
    for k in range(n):
        p.stdin.write(frame(i, k).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(o + ".tmp.mp4", o)
    open(o + ".sig", "w").write(sig(i))
    print(i, n, "frames", f"{time.time() - t:.0f} s", f"{(time.time() - t) / n:.2f}", flush=True)


def fresh(i):
    o = f"{OUT}/f/{i}.mp4"
    return os.path.exists(o) and os.path.exists(o + ".sig") and open(o + ".sig").read() == sig(i)


def par(todo, procs, fn):
    kids = {}
    todo, bad = list(todo), []
    while todo or kids:
        while todo and len(kids) < procs:
            i = todo.pop(0)
            pid = os.fork()
            if pid == 0:
                try:
                    fn(i)
                    os._exit(0)
                except BaseException:  # noqa: BLE001
                    import traceback
                    print("FAILED", i, traceback.format_exc()[-900:], flush=True)
                    os._exit(1)
            kids[pid] = i
        pid, st = os.wait()
        i = kids.pop(pid, None)
        if st:
            bad.append(i)
    return bad


def sheet(out, items, procs=4, cols=4, w=640):
    jobs = []
    for it in items:
        i, *ts = it.split()
        s = BY[i]
        for t in ts or ("15%", "55%", "92%"):
            f = float(t[:-1]) / 100 * (s["n"] - 1) if t.endswith("%") else float(t) * FPS
            jobs.append((i, min(s["n"] - 1, int(round(f)))))
    tmp = out + "_t"
    os.makedirs(tmp, exist_ok=True)

    def one(q):
        n, (i, k) = q
        im = cv2.resize(frame(i, k), (w, w * 9 // 16), interpolation=cv2.INTER_AREA)[..., ::-1].copy()
        cv2.putText(im, f"{i} {k / FPS:.1f}/{BY[i]['dur']:.1f}", (6, 16), 0, 0.45, (0, 0, 0), 3, cv2.LINE_AA)
        cv2.putText(im, f"{i} {k / FPS:.1f}/{BY[i]['dur']:.1f}", (6, 16), 0, 0.45, (255, 120, 255), 1, cv2.LINE_AA)
        cv2.imwrite(f"{tmp}/{n:03d}.png", im)
    for n in range(len(jobs)):
        if os.path.exists(f"{tmp}/{n:03d}.png"):
            os.remove(f"{tmp}/{n:03d}.png")
    par(list(enumerate(jobs)), procs, one)
    ims = [cv2.imread(f"{tmp}/{n:03d}.png") if os.path.exists(f"{tmp}/{n:03d}.png") else np.full((w * 9 // 16, w, 3), 60, np.uint8) for n in range(len(jobs))]
    while len(ims) % cols:
        ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[k:k + cols]) for k in range(0, len(ims), cols)]), [1, 88])


def cues(ids=None):
    """what is drawn when, for the sound effects; four shots at a time, only `ids` if given"""
    out = f"{R}/project5/cues.json"
    d = json.load(open(out)) if ids and os.path.exists(out) else {}
    tmp = f"{R}/renders5/cues"
    os.makedirs(tmp, exist_ok=True)

    def one(i):
        log, n = {}, BY[i]["n"]
        for k in sorted({0, n // 4, n // 2, 3 * n // 4, n - 1}):
            SH[i](F(BY[i], k / FPS, log))
        json.dump([[*k, v] for k, v in sorted(log.items(), key=lambda q: q[0][1])], open(f"{tmp}/{i}.json", "w"), ensure_ascii=False)
    todo = [i for i in (ids or IDS) if i in SH and BY[i]["kind"] == "F"]
    bad = par(todo, 4, one)
    for i in todo:
        if i not in bad:
            d[i] = json.load(open(f"{tmp}/{i}.json"))
    json.dump({i: d[i] for i in IDS if i in d}, open(out, "w"), indent=0, ensure_ascii=False)
    print("cues of", len(d), "shots; bad:", bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "sheet":
        sheet(a[1], a[2:])
    elif a[0] == "clip":
        print("bad:", par(a[1:], 4, clip))
    elif a[0] == "all":
        todo = [i for i in IDS if BY[i]["kind"] == "F" and i in SH and not fresh(i)]
        print(len(todo), "to render", flush=True)
        print("bad:", par(todo, int(a[1]) if len(a) > 1 else 4, clip))
        print("missing:", [i for i in IDS if BY[i]["kind"] == "F" and i not in SH])
    elif a[0] == "cues":
        cues(a[1:])
