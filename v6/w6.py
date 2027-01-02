"""words of scenes with their frames:  python3 v6/w6.py d2 b1 ..."""
import json, os, sys
T = {s["id"]: s for s in json.load(open(os.path.join(os.path.dirname(__file__), "../project6/timeline.json")))}
for k in sys.argv[1:] or T:
    s = T[k]; o = f"{k} [{s['n']}]"; p = -99
    for w, a, b in s["words"]:
        if a - p > 9 or w[0].isupper() and w not in ("I", "I've"):
            o += f"  |{a:.0f}"
        o += " " + w; p = b
    print(o)
