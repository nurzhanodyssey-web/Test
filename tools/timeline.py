"""Build the edit timeline: cut the voiceover between shots, insert dramatic pauses,
and write project/timeline.json (per shot: audio cut points, pause, video duration).

Pause rules (seconds of silence added AFTER the shot's line):
  - line mentions money ($, million, billion, trillion) or ends with '?'  -> 0.7
  - last shot of a segment                                                -> 1.1
  - manual overrides in PAUSE_OVERRIDE
"""
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEG_ENDS = {9, 21, 34, 46, 57, 71, 84, 99, 113, 126, 140, 152, 167}
PAUSE_OVERRIDE = {2: 0.5, 8: 1.0, 166: 1.5, 167: 2.5}
MONEY = re.compile(r"\$|million|billion|trillion", re.I)


def build():
    shots = json.load(open(f"{R}/project/shots.json"))
    words = json.load(open(f"{R}/assets/audio/words.json"))
    total = 565.4
    out = []
    for k, s in enumerate(shots):
        # cut audio in the silence between this line's last word and the next line's first word
        a0 = 0.0 if k == 0 else out[-1]["a1"]
        if k + 1 < len(shots):
            e = words[s["w1"]]["end"]
            n = words[shots[k + 1]["w0"]]["start"]
            a1 = round((e + n) / 2, 3) if n > e else round(n, 3)
        else:
            a1 = total
        p = 0.0
        if MONEY.search(s["vo"]) or s["vo"].rstrip().endswith("?"):
            p = 0.7
        if s["n"] in SEG_ENDS:
            p = 1.1
        p = PAUSE_OVERRIDE.get(s["n"], p)
        out.append({"n": s["n"], "a0": a0, "a1": a1, "pause": p,
                    "dur": round(a1 - a0 + p, 3), "anim": s["anim"], "vo": s["vo"]})
    t = 0.0
    for o in out:
        o["t0"] = round(t, 3)
        t += o["dur"]
    json.dump(out, open(f"{R}/project/timeline.json", "w"), ensure_ascii=False, indent=1)
    print(f"{len(out)} shots, total {t / 60:.2f} min (pauses add {sum(o['pause'] for o in out):.1f}s)")


if __name__ == "__main__":
    build()
