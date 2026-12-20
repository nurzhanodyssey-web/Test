"""Subtitles for video 2 -> renders2/final.srt (chunks of <= 42 chars, timed inside each shot's speech span)."""
import json, os, re, sys
V2 = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(V2)
TL = json.load(open(f"{R}/project2/timeline.json")); WORDS = json.load(open(f"{R}/project2/words.json"))


def ts(x):
    ms = int(round(x * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"


def chunks(text, lim=42):
    out, cur = [], ""
    for w in text.split():
        if cur and (len(cur) + 1 + len(w) > lim):
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
        if re.search(r"[.!?:]$", w) and len(cur) > 14:
            out.append(cur); cur = ""
    if cur:
        out.append(cur)
    k = 1
    while k < len(out):  # glue orphans like "Island." back on
        if len(out[k]) < 12 and len(out[k - 1]) + len(out[k]) < 54 and not re.search(r"[.!?:]$", out[k - 1]):
            out[k - 1] += " " + out.pop(k)
        else:
            k += 1
    return out


lines = []
for s in TL:
    ws = [w for w in WORDS if s["t0"] - 0.05 <= w["start"] < s["t1"] - 0.05]
    a = ws[0]["start"] if ws else s["t0"] + 0.12
    b = ws[-1]["end"] if ws else s["t1"] - 0.3
    cs = chunks(s["vo"]); tot = sum(len(c) for c in cs); t = a
    for c in cs:
        d = (b - a) * len(c) / tot
        lines.append((t, t + d, c)); t += d
out = f"{R}/renders2/final.srt"
with open(out, "w") as f:
    for i, (a, b, c) in enumerate(lines, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(min(b, a + 6))}\n{c}\n\n")
print(out, len(lines))
