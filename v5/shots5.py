"""Shot list of video 5 and the timeline: python3 v5/shots5.py [--guess]  -> project5/timeline.json
  F = flat 2D shot (v5/s_*.py), B = the 3D ladder. A shot starts with the first word of its cue. --guess = words.json from the text (before the voice exists)"""
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, LEAD, TAIL = 24, 0.06, 1.6
S = """
h1 F In 1925 this man|h2 F Eiffel Tower|h3 F He didn't own the|h4 F This man sold a|h5 F It didn't exist|h6 F This robot beat people|h7 F It wasn't a robot|h8 F And this man lied|h9 F Hitler believed every word|h10 F The man was already
h11 F But none of them|h12 F That one was told|h13 B Welcome to the ladder|h14 B The bigger the lie|h15 B And we start right
l1 F Paris 1925|l2 F it's expensive to paint|l3 F and it was only|l4 F A con man named|l5 F And he gets an|l6 F He prints fake government|l7 F invites a few scrap|l8 F The tower is coming|l9 F Seven thousand tons|l10 F And please gentlemen
l11 F One of them pays|l12 F The story goes|l13 F And when he finally|l14 F So Lustig came back|l15 F Later in America|l16 F He put it in|l17 F Sorry he said|l18 F Capone was so touched|l19 F Which was the plan|l20 B But Lustig only needed
d1 F 1951 the Korean War|d2 F A Canadian warship|d3 F Some of them need|d4 F Everybody looks at|d5 F There's one small|d6 F And he isn't a|d7 F His name is Ferdinand|d8 F So he goes to|d9 F and reads as fast|d10 F Then he comes out
d11 F One man after another|d12 F He even takes out|d13 F And nobody dies|d14 F The navy was so|d15 F Which is how the|d16 F Before that Demara|d17 F After that he ran|d18 F When somebody asked|d19 B Demara invented a new
m1 F Gregor MacGregor invented a|m2 F London 1822|m3 F And he says he's|m4 F a paradise on|m5 F Three harvests a year|m6 F Gold in the rivers|m7 F A capital city|m8 F He has a flag|m9 F He has banknotes|m10 F He has a guidebook
m11 F People loved it|m12 F They swapped their real|m13 F And about two hundred|m14 F packed up their whole|m15 F They landed on an|m16 F No palace No opera|m17 F Then the rain came|m18 F Most of them never|m19 F And here's the strangest|m20 F They just couldn't believe|m21 F And MacGregor He moved|m22 B So far all our
t1 F Vienna 1770|t2 F On top of it|t3 F The inventor opens the|t4 F He winds it up|t5 F And the machine starts|t6 F They called it the|t7 F They say it beat|t8 F It even played Napoleon|t9 F The first time the|t10 F The second time it|t11 F The third time it
t12 F So how did it|t13 F He sat on a|t14 F The world's first artificial|t15 B Okay A guy in
p1 F Boston 1920|p2 F Give me your money|p3 F The secret he says|p4 F You buy them cheap|p5 F And the first people|p6 F So they tell their|p7 F Then a newspaper does|p8 F he'd need a hundred|p9 F In the whole world|p10 F So where did the|p11 F From the next person|p12 F When it was all|p13 F And this trick still|p14 B A newspaper caught Ponzi
o1 F New York August|o2 F The Sun prints incredible|o3 F A famous astronomer has|o4 F and he's found life|o5 F First come the forests|o6 F Blue goats with a|o7 F Beavers that walk|o8 F And on day four|o9 F The city went crazy|o10 F The Sun bragged|o11 F And how did the|o12 F How convenient|o13 F The real astronomer was|o14 F When they finally told|o15 B And if a newspaper
s1 F April 1|s2 F reports on a farm|s3 F The winter was mild|s4 F and the spaghetti harvest|s5 F From the trees|s6 F About eight million|s7 F And in Britain back|s8 F So the next day|s9 F Where can I buy|s10 F The BBC had a|s11 F Place a sprig|s12 B Fine you say|s13 F You could For
k1 F England 1912|k2 F The head of a|k3 F The missing link|k4 F And the first human|k5 F Which the English found|k6 F Hundreds of scientific|k7 F Then in 1953|k8 F They'd been filed|k9 F The skull was only|k10 F And the jaw belonged|k11 F In 2016 scientists|k12 F And he'd been dead|k13 B But the most important
c1 F 1943 The Allies|c2 F So British intelligence|c3 F They take the body|c4 F A name Major William|c5 F A photo of his|c6 F Love letters|c7 F Even an angry|c8 F And in his briefcase|c9 F A submarine leaves|c10 F A fisherman finds|c11 F Copies of the papers|c12 F And Hitler sends a|c13 F In London Churchill|c14 F In July a hundred|c15 F against far fewer|c16 F Nobody can say|c17 F But if you visit|c18 B One dead man fooled
n1 F In the Middle Ages|n2 F A letter from the Roman|n3 F It says that the|n4 F And to say thank|n5 F That's still the biggest|n6 F For centuries popes|n7 F Until 1440|n8 F He checked the grammar|n9 F The Latin was wrong|n10 F It was like finding|n11 F Somebody had written|n12 B So what's left|n13 B What lie could be
z1 B You've told it|z2 B Maybe this week|z3 F I have read and|z4 F In 2016 two|z5 F Deep inside the rules|z6 F that you pay with|z7 F Ninety-eight percent|z8 F They clicked agree|z9 F Lustig needed fake|z10 F MacGregor needed a|z11 F The British needed|z12 F And you did it|z13 F Billions of people|z14 B No con man in|z15 F Oh and one more|z16 F By watching this|z17 F It was in the
"""
SHOTS = [tuple(x.split(" ", 2)) for l in S.strip().splitlines() for x in l.split("|")]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def syl(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    return max(1, len(re.findall(r"[aeiouy]+", w)) - (w.endswith("e") and not w.endswith("le") and len(w) > 3))


def guess():
    """word times from the text alone, about the tempo that we want (175 words a minute)"""
    W, t = [], 0.15
    for x in open(f"{R}/project5/voiceover-EN.txt").read().split():
        n = 6 if re.search(r"\d{4}", x) else 2 if re.search(r"\d", x) else syl(x)
        d = 0.055 + 0.148 * n
        W.append(dict(word=x, start=round(t, 3), end=round(t + d, 3), i=len(W)))
        t += d + 0.02 + (0.36 if re.search(r"[.?!][\"”]?$", x) else 0.15 if x[-1] in ",:;" else 0)
    json.dump(W, open(f"{R}/project5/words.json", "w"), indent=0, ensure_ascii=False)


def main():
    W = json.load(open(f"{R}/project5/words.json"))
    for i, w in enumerate(W):
        w["i"] = i
    toks = [(norm(p), w["i"]) for w in W for p in re.split(r"[-–—]", w["word"]) if norm(p)]
    pos, out = 0, []
    for sid, kind, cue in SHOTS:
        c = [norm(x) for x in re.split(r"[ -]", cue)]
        for k in range(pos, len(toks)):
            if [t for t, _ in toks[k:k + len(c)]] == c:
                break
        else:
            raise SystemExit(f"cue not found: {sid} '{cue}' after '{' '.join(t for t, _ in toks[pos:pos + 12])}'")
        out.append(dict(id=sid, kind=kind, i=toks[k][1], start=W[toks[k][1]]["start"]))
        pos = k + 1
    total = W[-1]["end"] + TAIL
    for a, s in enumerate(out):
        t = 0.0 if a == 0 else s["start"] - LEAD
        if a:
            t = max(t, min(s["start"], W[s["i"] - 1]["end"] - 0.02))
        s["f0"] = round(t * FPS)
    for a, s in enumerate(out):
        s["f1"] = out[a + 1]["f0"] if a + 1 < len(out) else round(total * FPS)
        s["n"] = s["f1"] - s["f0"]
        s["t0"], s["t1"], s["dur"] = s["f0"] / FPS, s["f1"] / FPS, s["n"] / FPS
        j = out[a + 1]["i"] if a + 1 < len(out) else len(W)
        s["vo"] = " ".join(w["word"] for w in W[s["i"]:j])
        s["words"] = [(w["word"], round(w["start"] - s["t0"], 3), round(w["end"] - s["t0"], 3)) for w in W[s["i"]:j]]
    json.dump(out, open(f"{R}/project5/timeline.json", "w"), indent=1, ensure_ascii=False)
    d = [s["dur"] for s in out]
    print(len(out), "shots", f"{total / 60:.2f} min, average {sum(d) / len(d):.2f} s, longest {max(d):.1f} s, shortest {min(d):.2f} s,", sum(s["kind"] == "B" for s in out), "in 3D,", round(sum(s["dur"] for s in out if s["kind"] == "B")), "s")
    return out


if __name__ == "__main__":
    if "--guess" in sys.argv:
        guess()
    for s in main():
        if s["dur"] < 0.7 or s["dur"] > 6.5:
            print(s["id"], round(s["dur"], 2), s["vo"][:90])
