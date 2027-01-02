"""vertical shorts from the long videos
  python3 shorts/build.py 01_lightning_man ...        render -> renders_shorts/<id>.mp4 (no names = all, four at a time)
  python3 shorts/build.py --sheet out.jpg <id> [n]     contact sheet: n frames per shot (default 3)"""
import json
import math
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

if any("s6_" in x for x in sys.argv):
    os.environ["SFPS"] = "30"
from kit import FPS, H, INK, R, RED, W, WHT, YEL, back, box, clamp, clockim, ease, font, lerp, photo, pinim, put, text, window
from plan import SHORTS

OUT = f"{R}/renders_shorts"
AUD = {1: "renders", 2: "renders2", 3: "renders3", 4: "renders4", 5: "renders5"}
COL = {"w": WHT, "k": INK, "y": YEL, "y2": (255, 206, 84), "r": RED, "r2": (255, 74, 62), "g": (0, 156, 52), "g2": (84, 240, 124), "c": (110, 226, 255)}
CAPY = 1310


def norm(x):
    return re.sub(r"[^\w$%']", "", x.lower())


# ------------------------------------------------------------------ time line of one short
class Short:
    def __init__(s, sid):
        P = SHORTS[sid]
        s.id, s.P, s.v = sid, P, P["v"]
        tl = json.load(open(f"{R}/project{'' if s.v == 1 else s.v}/timeline.json"))
        if s.v == 6:                                                            # frames -> seconds; the finished clips with the sound of the whole video
            words = [dict(word=w, start=(x["f0"] + a - 1) / 30, end=(x["f0"] + b - 1) / 30) for x in tl for w, a, b in x["words"]]
            tl = [dict(id=x["id"], t0=x["f0"] / 30, t1=(x["f0"] + x["n"]) / 30) for x in tl]
        T = {x.get("id", x.get("n")): x for x in tl}
        words = words if s.v == 6 else json.load(open(f"{R}/shorts/words_v1.json" if s.v == 1 else f"{R}/project{s.v}/words.json"))
        s.shots, s.runs, o, prev = [], [], 0, None
        for src, win, labs, *opt in P["shots"]:
            opt = opt[0] if opt else {}
            q = str(src)
            if q.startswith("photo:"):
                path, n = q[6:].split("|")
                d = dict(kind="photo", path=path, n=int(n), off=0, a=prev)
            else:
                kind, sidx = ("card", q[5:]) if q.startswith("card:") else ("rot", q[4:]) if q.startswith("rot:") else ("clip", q)
                sidx, _, cut = sidx.partition("@")
                x = T[int(sidx) if s.v == 1 else sidx]
                a = round(x["t0"] * FPS)
                b = round((x.get("t1", x["t0"] + x.get("dur", 0))) * FPS)
                c0, c1 = (int(z) for z in cut.split(":")) if cut else (0, b - a)
                p = f"{R}/renders6/c/{sidx}.mkv" if s.v == 6 else f"{OUT}/cards/{sidx}.mp4" if kind == "card" else f"{R}/renders/clips/{int(sidx):03d}.mp4" if s.v == 1 else next(
                    z for z in (f"{R}/renders{s.v}/{e}/{sidx}.mp4" for e in "bpdf") if os.path.exists(z)) if s.v != 5 else next((z for z in (f"{R}/renders5/{e}/{sidx}.mp4" for e in "bf") if os.path.exists(z)), "")
                d = dict(kind=kind, path=p, n=c1 - c0 + opt.get("tail", 0), off=c0, a=a + c0, id=sidx)
            d.update(o=o, win=win, labs=labs, yc=opt.get("yc", 846 if s.v == 6 else 880), capy=opt.get("capy", 1466 if s.v == 6 else CAPY), sg=opt.get("sg", 7))
            if prev != d["a"]:
                s.runs.append([d["a"], d["a"], o])                       # source frame in, out; output frame
            prev = d["a"] + d["n"]
            s.runs[-1][1] = prev
            o += d["n"]
            s.shots.append(d)
        s.n = o
        s.words = []
        for a, b, f in s.runs:
            for w in words:
                if a / FPS - 0.06 <= w["start"] < b / FPS - 0.05 and not w.get("mute"):
                    s.words.append([w["word"], w["start"] - a / FPS + f / FPS, min(w["end"], b / FPS) - a / FPS + f / FPS])
        for d in s.shots:
            d["w"] = [(norm(w), t - d["o"] / FPS) for w, t, _ in s.words if d["o"] / FPS - 0.06 <= t < (d["o"] + d["n"]) / FPS - 0.05]
            d["cam"] = camera(d["win"], d["n"], d["sg"]) if d["win"] and d["kind"] in ("clip",) else None
            d["L"] = [s.label(d, x) for x in d["labs"]]
        s.caps = chunks(subst(s.words, P.get("sub", {})))
        t1 = min([x["t0"] + d["o"] / FPS for d in s.shots for x in d["L"] if x["y"] < 700] or [9])
        s.hook = min(P.get("hook_end", 3.4), t1 - 0.25)

    def time(s, d, x):
        if x is None:
            return d["n"] / FPS + 9
        if not isinstance(x, str):
            return float(x)
        if x[0] == "e" and x[1:].isdigit():
            return None
        m = re.match(r"([\w']+?)(?:#(\d))?([+-][\d.]+)?$", x)
        L = [t for w, t in d["w"] if w.startswith(m[1])]
        if not L:
            raise KeyError((s.id, d.get("id"), x, d["w"]))
        return L[int(m[2] or 1) - 1] + float(m[3] or 0)

    def label(s, d, x):
        kind, val, a, b, cx, cy, size, col, rot = x
        L = dict(kind=kind, val=val, t0=s.time(d, a), t1=s.time(d, b), x=cx, y=cy, size=size, col=COL[col], rot=rot, ck=col)
        if kind == "bolts":                                              # [frame, word, word, "eN" = N more until the end]
            hit = []
            for z in val:
                t = s.time(d, z) if isinstance(z, str) else z / FPS
                if t is None:
                    a0, b0 = hit[-1] + 0.6, (d["n"] - 8) / FPS
                    hit += [a0 + (b0 - a0) * k / (int(z[1:]) - 1) for k in range(int(z[1:]))]
                else:
                    hit.append(t)
            L["val"] = hit
        return L


def camera(win, n, g=7):
    """window per frame: straight between the keys, then smoothed, so the camera has no kinks"""
    q = np.arange(n) / max(1, n - 1)
    K = np.array([x[0] for x in win])
    o = []
    for c in (1, 2):
        v = np.interp(q, K, [x[c] for x in win])
        if len(win) > 1:
            u = np.arange(-3 * g, 3 * g + 1)
            w = np.exp(-(u / g) ** 2 / 2)
            v = np.convolve(np.pad(v, 3 * g, mode="edge"), w / w.sum(), "valid")
        o.append(v)
    return np.stack(o, 1)


def subst(words, sub):
    """spelled numbers -> digits (the time of the words is shared out by length)"""
    N = [norm(w[0].replace("-", " ").replace(",", "")).strip() for w in words]
    flat = []
    for w in words:                                                       # hyphenated words count as several
        parts = [p for p in re.split(r"(?<=[A-Za-z])-(?=[A-Za-z])", w[0])]
        for i, p in enumerate(parts):
            d = (w[2] - w[1]) / len(parts)
            flat.append([p, w[1] + i * d, w[1] + (i + 1) * d, i < len(parts) - 1])
    N = [norm(w[0]) for w in flat]
    o, i = [], 0
    keys = sorted(((k.split(), v) for k, v in sub.items()), key=lambda x: -len(x[0]))
    while i < len(flat):
        for k, v in keys:
            if N[i:i + len(k)] == k:
                a, b = flat[i][1], flat[i + len(k) - 1][2]
                end = re.search(r"[.,!?:]*[\"”]?$", flat[i + len(k) - 1][0])[0]
                V = v.split()
                tot, t = sum(len(x) + 1 for x in V), a
                for j, x in enumerate(V):
                    e = t + (b - a) * (len(x) + 1) / tot
                    o.append([x + (end if j == len(V) - 1 else ""), t, e])
                    t = e
                i += len(k)
                break
        else:
            w = flat[i]
            t, a = w[0], w[1]
            while flat[i][3]:                                             # put the hyphenated word together again
                i += 1
                t += "-" + flat[i][0]
            o.append([t, a, flat[i][2]])
            i += 1
    return o


def chunks(W_):
    """one to three words at a time, never over a full stop"""
    o, c = [], []

    def flush():
        if c:
            o.append([list(x) for x in c])
            c.clear()
    for i, w in enumerate(W_):
        ln = sum(len(x[0]) + 1 for x in c) + len(w[0])
        if c and (len(c) >= 3 or ln > 17 or w[1] - c[-1][2] > 0.45):
            flush()
        c.append(w)
        if re.search(r"[.!?,:][\"”']?$", w[0]):
            flush()
    flush()
    for a in range(len(o) - 1, 0, -1):                                    # a lonely short word joins its neighbour
        if len(o[a]) == 1 and len(o[a][0][0]) <= 3 and len(o[a - 1]) < 3 and not re.search(r"[.!?,:]", o[a - 1][-1][0]):
            o[a - 1] += o.pop(a)
    R_ = []
    for i, c in enumerate(o):
        t1 = c[-1][2] + 0.30
        if i + 1 < len(o):
            t1 = min(max(t1, 0), o[i + 1][0][1]) if o[i + 1][0][1] - c[-1][2] > 0.7 else o[i + 1][0][1]
        R_.append(dict(t0=c[0][1] - 0.03, t1=t1 - 0.03, w=c))
    return R_


_CC = {}


def capim(c, act):
    k = (id(c), act)
    if k not in _CC:
        ws = [re.sub(r"[.,:;\"“”]+$|^[\"“]", "", x[0]).upper() for x in c["w"]]
        size = 122
        while True:
            f = font("A", size)
            sp = size * 0.26
            wd = [f.getlength(x) for x in ws]
            tot = sum(wd) + sp * (len(ws) - 1)
            if tot <= 830 or size < 70:
                break
            size -= 4
        im = Image.new("RGBA", (int(tot) + 90, int(size * 1.9)), (0, 0, 0, 0))
        from PIL import ImageFilter
        m = Image.new("L", im.size, 0)
        d = ImageDraw.Draw(m)
        y = im.height / 2
        x = 45.0
        for q, l_ in zip(ws, wd):
            d.text((x, y + 7), q, font=f, fill=190, anchor="lm", stroke_width=12)
            x += l_ + sp
        im.putalpha(m.filter(ImageFilter.GaussianBlur(9)))
        d = ImageDraw.Draw(im)
        x = 45.0
        for q, l_ in zip(ws, wd):
            d.text((x, y), q, font=f, fill=WHT, anchor="lm", stroke_width=11, stroke_fill=(8, 8, 10))
            x += l_ + sp
        x = 45.0
        for j, (q, l_) in enumerate(zip(ws, wd)):
            d.text((x, y), q, font=f, fill=YEL if j == act else WHT, anchor="lm")
            x += l_ + sp
        _CC[k] = im
    return _CC[k]


# ------------------------------------------------------------------ painting
def pop(t, t0, d=0.30):
    return back((t - t0) / d) if t >= t0 else 0.0


def boltim(s=150):
    im = Image.new("RGBA", (s * 2, int(s * 2.6)), (0, 0, 0, 0))
    P = [(0.62, 0.02), (0.16, 0.56), (0.46, 0.56), (0.30, 0.98), (0.86, 0.38), (0.54, 0.38), (0.80, 0.02)]
    d = ImageDraw.Draw(im)
    Q = [(x * im.width * 0.9 + 0.05 * im.width, y * im.height * 0.94 + 0.03 * im.height) for x, y in P]
    d.polygon(Q, fill=YEL)
    d.line(Q + Q[:2], fill=INK, width=int(s * 0.09), joint="curve")
    return im.resize((s, int(s * 1.3)), Image.LANCZOS)


def paint(A, L, t):
    if not L["t0"] <= t < L["t1"]:
        return
    q = 1 if L["t0"] < 0 else pop(t, L["t0"])
    a = clamp((L["t1"] - t) / 0.12)
    x, y, z, col, kd, v = L["x"], L["y"], L["size"], L["col"], L["kind"], L["val"]
    dark = sum(col) < 200 or L["ck"] == "g"
    T_ = lambda s, f="B", st=None: text(s, f, z, col, (0 if dark else max(3, z // 22)) if st is None else st, shadow=0.0 if dark else 0.7)  # noqa: E731
    if kd == "scrim":
        g = np.clip(1 - np.arange(v, dtype=np.float32) / v, 0, 1)[:, None, None] ** 0.8 * 0.85 * clamp((t - L["t0"]) / 0.3)
        A[:v] = (A[:v] * (1 - g)).astype(np.uint8)
    elif kd == "txt":
        im = T_(v)
        put(A, im, x, y, q * min(1, 980 / im.width), a, L["rot"])
    elif kd == "mark":
        put(A, text(v, "M", z, col, max(5, z // 14), WHT if L["ck"] in ("r", "g") else INK, 0.5), x, y, q, a, L["rot"])
    elif kd == "box":
        bg = {"w": WHT, "y": YEL, "r": RED}[L["ck"]]
        im = box(v, "A", z, WHT if L["ck"] == "r" else INK, bg)
        put(A, im, x, y, q * min(1, 980 / im.width), a, L["rot"])
    elif kd == "tri":
        im = box(v, "A", z, WHT, RED)
        put(A, im, x, y, q * (1 + 0.03 * math.sin(t * 12)), a)
    elif kd == "pin":
        im = text(v, "B", z, col, 4, shadow=0.7)
        put(A, pinim(int(z * 1.25)), x - im.width / 2 - 8, y - 4 + 24 * (1 - min(1, q)), 1, a * clamp(q))
        put(A, im, x + z * 0.5, y, 1, a * clamp(q))
    elif kd == "count":
        v0, v1, pre, d = v[:4]
        k = 1 - (1 - clamp((t - L["t0"]) / d)) ** 3
        im = text(f"{pre}{int(round(lerp(v0, v1, k))):,}{v[4] if len(v) > 4 else ''}", "A", z, col, 0 if dark else 9, shadow=0.0 if dark else 0.7)
        put(A, im, x, y, q * min(1, 960 / im.width), a)
    elif kd == "alt":
        k = clamp((t - L["t0"]) / 2.45)
        put(A, clockim(f"{int(lerp(v[0], v[1], 0) * (1 - k) ** 1.15):04d} m", z), x, y, 1, a)
    elif kd == "cd":
        s = max(0, v[0] - int(max(0, t - L["t0"] - 0.35) * v[1]))
        put(A, clockim(f"{s // 60}:{s % 60:02d}", z), x, y, q, a)
    elif kd == "cu":
        s = int(v[1] * clamp((t - L["t0"] - 0.12) / v[2]))
        put(A, clockim(f"{s // 60}:{s % 60:02d}", z), x, y, q, a)
    elif kd == "prog":
        n = min(v, 1 + int(max(0, t - L["t0"]) / 0.115))
        put(A, text(f"{n} / {v}", "A", z, (0, 156, 52) if n == v else col, 0, shadow=0), x, y, q, a)
    elif kd in ("bolt", "bolts"):
        n, t9 = (v, L["t0"]) if kd == "bolt" else (max(1, sum(t >= h for h in v)), max([h for h in v if t >= h] or [-9]))
        e = 1 + 0.35 * math.exp(-max(0, t - t9) * 9)
        im = text(f"\u00d7{n}", "A", z, col, 9, INK, shadow=0.7)
        b = boltim(int(z * 0.95))
        put(A, b, x - im.width / 2 + 6, y, e, a)
        put(A, im, x + b.width / 2 - 10, y, e, a)
    elif kd == "rec":
        im = Image.new("RGBA", (W, 1300), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for px, py, sx, sy in ((70, 40, 1, 1), (W - 70, 40, -1, 1), (70, 1080, 1, -1), (W - 70, 1080, -1, -1)):
            d.line([(px + sx * 110, py), (px, py), (px, py + sy * 110)], fill=(255, 255, 255, 235), width=9)
        if t % 1.0 < 0.6:
            d.ellipse((108, 82, 146, 120), fill=(236, 30, 34, 255))
        d.text((166, 101), "REC", font=font("B", 54), fill=WHT, anchor="lm")
        put(A, im, W / 2, 130 + 650, 1, a * clamp(q))


def hookims(P):
    o = []
    for i, x in enumerate(P["hook"]):
        z = 112
        while box(x, "A", z).width > 985:
            z -= 3
        o.append(box(x, "A", z, INK, WHT if i == 0 else YEL, 30, 17, 16))
    return o


class Reader:
    def __init__(s, path, off):
        s.c = cv2.VideoCapture(path)
        for _ in range(off):
            s.c.grab()
        s.last = None

    def next(s):
        ok, f = s.c.read()
        if ok:
            s.last = f[..., ::-1]
        return s.last


def base(d, i, f):
    """picture of the shot without texts; f = source frame"""
    if d["kind"] == "photo":
        w = d["win"]
        k = i / max(1, d["n"] - 1)
        return photo(d["path"], w[0][3], w[1][3], (w[0][1], w[0][2]), (w[1][1], w[1][2]), k)
    if d["kind"] == "card":
        return f.copy()
    if d["kind"] == "rot":                                                # a long thing on black stands up
        g = cv2.rotate(f, cv2.ROTATE_90_CLOCKWISE)
        g = cv2.resize(g, (1080, 1920), interpolation=cv2.INTER_LINEAR)
        return g.copy()
    cx, cw = d["cam"][i]
    return window(np.ascontiguousarray(f), cx, cw, d["yc"])


def frame(S, d, i, f):
    A = base(d, i, f)
    t = i / FPS
    n = d["o"] + i
    T = n / FPS
    if T >= S.hook - 0.01:
        for L in d["L"]:
            paint(A, L, t)
    if T < S.hook:
        e = clamp((S.hook - T) / 0.2)
        y = S.P.get("hy", 215)
        for im in S.hk:
            put(A, im, W / 2, y + im.height / 2 - 40 * (1 - e), 1, e)
            y += im.height - 14
    left = (S.n - n) / FPS
    if left < 2.3:
        e = ease((2.3 - left) / 0.25)
        put(A, S.tag, W / 2, 166 - 30 * (1 - e), 1, e)
    c = next((c for c in S.caps if c["t0"] <= T < c["t1"]), None)
    if c:
        act = max([j for j, w in enumerate(c["w"]) if T >= w[1] - 0.04] or [0])
        k = clamp((T - c["t0"]) / 0.12)
        put(A, capim(c, act), W / 2, d["capy"], 0.88 + 0.12 * back(k, 2.2))
    return A


def open_(sid):
    S = Short(sid)
    S.hk = hookims(S.P)
    S.tag = box("FULL VIDEO ON THE CHANNEL", "A", 54, WHT, RED, 26, 14, 14)
    return S


# ------------------------------------------------------------------ sound
def audio(S, out):
    p = f"{R}/renders6/audio/full/mix.wav" if S.v == 6 else f"{R}/{AUD[S.v]}/audio/mix.wav"
    w = sf.SoundFile(p)                                                   # 24 bit
    sr, ch = w.samplerate, w.channels
    N = round(S.n / FPS * sr)
    o = np.zeros((N + sr, ch), np.float32)
    F = int((0.02 if S.v == 1 else 0.10) * sr)                             # overlap where two pieces meet; video 1 has almost no pauses
    gap = S.n / FPS - S.words[-1][2]                                      # never fade over the last word
    for i, (a, b, f) in enumerate(S.runs):
        a0, b0, f0 = round(a / FPS * sr), round(b / FPS * sr), round(f / FPS * sr)
        pre = F if i else 0
        post = F if i + 1 < len(S.runs) else 0
        w.seek(a0 - pre)
        x = w.read(b0 - a0 + pre + post, dtype="float32", always_2d=True)
        g = np.ones(len(x), np.float32)
        fi, fo = (2 * F if pre else int(0.012 * sr)), (2 * F if post else int(clamp(gap - 0.02, 0.06, 0.30) * sr))
        g[:fi] = np.sin(np.linspace(0, math.pi / 2, fi)) if pre else np.linspace(0, 1, fi)
        g[-fo:] *= np.cos(np.linspace(0, math.pi / 2, fo))
        o[f0 - pre:f0 - pre + len(x)] += x * g[:, None]
    o = o[:N]
    sf.write(out, np.clip(o, -1, 1), sr, subtype="PCM_24")


def loud(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    return json.loads(r[r.rindex("{"):])


def sound(S, wav):
    """build the sound, return the filter that brings it to -14 LUFS"""
    audio(S, wav)
    m = loud(wav)
    ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.8:level=false"
    return ln


def render(sid):
    cv2.setNumThreads(1)
    S = open_(sid)
    wav, tmp = f"{OUT}/{sid}.wav", f"{OUT}/{sid}.t.mp4"
    ln = sound(S, wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "14M", "-bufsize", "20M", "-threads", "1",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for d in S.shots:
        r = Reader(d["path"], d["off"]) if d["kind"] != "photo" else None
        for i in range(d["n"]):
            p.stdin.write(np.ascontiguousarray(frame(S, d, i, r.next() if r else None)).tobytes())
        _CC.clear()
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f"{OUT}/{sid}.mp4")
    return sid, S.n / FPS


def pack(sid):
    """file for the upload: smaller video, final sound"""
    S = Short(sid)
    wav, out = f"{OUT}/{sid}.wav", f"{R}/shorts/out/{sid}.mp4"
    ln = sound(S, wav)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{OUT}/{sid}.mp4", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M",
                        "-threads", "2", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", ln, "-ar", "48000", "-c:a", "aac", "-b:a", "192k",
                        "-map_metadata", "-1", "-movflags", "+faststart", out])
    return sid, r.returncode


def sheet(a):
    sid, j, qs = a
    cv2.setNumThreads(1)
    S = open_(sid)
    d = S.shots[j]
    r = Reader(d["path"], d["off"]) if d["kind"] != "photo" else None
    want = [min(d["n"] - 1, int(d["n"] * q)) for q in qs]
    o = []
    for i in range(max(want) + 1):
        f = r.next() if r else None
        if i in want:
            im = cv2.resize(frame(S, d, i, f), (270, 480), interpolation=cv2.INTER_AREA)
            o.append(cv2.putText(np.ascontiguousarray(im), f"{d.get('id', 'photo')} {(d['o'] + i) / FPS:.1f}s", (4, 474), 0, 0.42, (255, 0, 255), 1, cv2.LINE_AA))
    return o


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--sheet":
        n = int(a[3]) if len(a) > 3 else 3
        qs = [(i + 0.55) / n for i in range(n)]
        with ProcessPoolExecutor(4) as ex:
            L = [x for y in ex.map(sheet, [(a[2], j, qs) for j, d in enumerate(Short(a[2]).shots) if d["kind"] == "photo" or d["path"]]) for x in y]
        while len(L) % 9:
            L.append(np.zeros_like(L[0]))
        cv2.imwrite(a[1], np.vstack([np.hstack(L[i:i + 9]) for i in range(0, len(L), 9)])[..., ::-1], [1, 88])
    elif a and a[0] == "--pack":
        with ProcessPoolExecutor(3) as ex:
            for r in ex.map(pack, a[1:] or list(SHORTS)):
                print(*r, flush=True)
    else:
        with ProcessPoolExecutor(4) as ex:
            for r in ex.map(render, a or list(SHORTS)):
                print(*r, flush=True)
