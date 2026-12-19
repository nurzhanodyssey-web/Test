"""Map each script shot (Кадр N, its VO line) to start/end seconds in the voiceover.
Writes project/shots.json."""
import json, re, difflib
md = open("project/FULL-PROJECT.md").read()
script = md[md.index("# ЧАСТЬ 2"):md.index("# ЧАСТЬ 3")]
shots = []
for m in re.finditer(r"\*\*Кадр (\d+)\*\*( 🎬)?\n— Озвучка: \"(.*?)\"\n— На экране: (.*?)\n", script):
    shots.append({"n": int(m.group(1)), "anim": bool(m.group(2)), "vo": m.group(3), "screen": m.group(4)})
words = json.load(open("assets/audio/words.json"))
norm = lambda s: re.sub(r"[^a-z0-9$]", "", s.lower())
W = [norm(w["word"]) for w in words]
# global token alignment script -> voiceover words
seq, own = [], []
for k, sh in enumerate(shots):
    for t in sh["vo"].split():
        if norm(t):
            seq.append(norm(t)); own.append(k)
sm = difflib.SequenceMatcher(a=seq, b=W, autojunk=False)
m = {}
for blk in sm.get_matching_blocks():
    for j in range(blk.size):
        m[blk.a + j] = blk.b + j
for k, sh in enumerate(shots):
    idx = [m[i] for i in range(len(seq)) if own[i] == k and i in m]
    tot = sum(1 for o in own if o == k)
    sh["match"] = round(len(idx) / max(tot, 1), 2)
    sh["w0"], sh["w1"] = (min(idx), max(idx)) if idx else (None, None)
# fill unmatched shots between neighbours; make shots contiguous
for k, sh in enumerate(shots):
    if sh["w0"] is None:
        prev = shots[k-1]["w1"] if k else -1
        sh["w0"] = sh["w1"] = prev + 1
for k, sh in enumerate(shots):
    sh["start"] = words[sh["w0"]]["start"]
    sh["end"] = words[sh["w1"]]["end"]
json.dump(shots, open("project/shots.json", "w"), ensure_ascii=False, indent=1)
print(len(shots), "shots; weak matches:", [(s["n"], s["match"]) for s in shots if s["match"] < 0.8])
print("last:", shots[-1]["n"], shots[-1]["end"])
