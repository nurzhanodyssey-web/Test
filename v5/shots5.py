"""Shot list of video 5 and the timeline: python3 v5/shots5.py [--guess]  -> project5/timeline.json
  F = flat 2D shot (v5/s_*.py), B = the 3D ladder. A shot starts with the first word of its cue. --guess = words.json from the text (before the voice exists)"""
import json
import os
import re
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, LEAD, TAIL = 24, 0.06, 1.6
S = """
h1 B In 1925 this man|h2 B Eiffel Tower|h3 F He didn't own the|h4 B This man sold a|h5 B It didn't exist|h6 B This robot beat people|h7 B It wasn't a robot|h8 F And this man lied|h9 B Hitler believed every word|h10 B The man was already
h11 B But none of them|h12 B That one was told|h13 B Welcome to the ladder|h14 B The bigger the lie|h15 B And we start right
l1 B Paris 1925|l2 F it's expensive to paint|l3 F and it was only|l4 B A con man named|l5 B And he gets an|l6 F He prints fake government|l7 B invites a few scrap|l8 B The tower is coming|l9 B Seven thousand tons|l10 B And please gentlemen
l11 B One of them pays|l12 B The story goes|l13 B And when he finally|l14 B So Lustig came back|l15 B Later in America|l16 B He put it in|l17 B Sorry he said|l18 B Capone was so touched|l19 B Which was the plan|l20 B But Lustig only needed
d1 F 1951 the Korean War|d2 B A Canadian warship|d3 B Some of them need|d4 B Everybody looks at|d5 F There's one small|d6 B And he isn't a|d7 F His name is Ferdinand|d8 B So he goes to|d9 B and reads as fast|d10 B Then he comes out
d11 B One man after another|d12 B He even takes out|d13 B And nobody dies|d14 F The navy was so|d15 B Which is how the|d16 B Before that Demara|d17 F After that he ran|d18 B When somebody asked|d19 B Demara invented a new
m1 F Gregor MacGregor invented a|m2 B London 1822|m3 B And he says he's|m4 F a paradise on|m5 B Three harvests a year|m6 B Gold in the rivers|m7 B A capital city|m8 F He has a flag|m9 F He has banknotes|m10 B He has a guidebook
m11 B People loved it|m12 B They swapped their real|m13 B And about two hundred|m14 B packed up their whole|m15 B They landed on an|m16 B No palace No opera|m17 B Then the rain came|m18 B Most of them never|m19 B And here's the strangest|m20 F They just couldn't believe|m21 B And MacGregor He moved|m22 B So far all our
t1 B Vienna 1770|t2 B On top of it|t3 B The inventor opens the|t4 B He winds it up|t5 B And the machine starts|t6 B They called it the|t7 F They say it beat|t8 F It even played Napoleon|t9 B The first time the|t10 B The second time it|t11 B The third time it
t12 F So how did it|t13 B He sat on a|t14 B The world's first artificial|t15 B Okay A guy in
p1 B Boston 1920|p2 B Give me your money|p3 F The secret he says|p4 B You buy them cheap|p5 B And the first people|p6 B So they tell their|p7 F Then a newspaper does|p8 B he'd need a hundred|p9 B In the whole world|p10 F So where did the|p11 B From the next person|p12 F When it was all|p13 B And this trick still|p14 B A newspaper caught Ponzi
o1 B New York August|o2 B The Sun prints incredible|o3 B A famous astronomer has|o4 B and he's found life|o5 B First come the forests|o6 B Blue goats with a|o7 B Beavers that walk|o8 B And on day four|o9 B The city went crazy|o10 F The Sun bragged|o11 B And how did the|o12 F How convenient|o13 B The real astronomer was|o14 B When they finally told|o15 B And if a newspaper
s1 B April 1|s2 B reports on a farm|s3 B The winter was mild|s4 B and the spaghetti harvest|s5 B From the trees|s6 F About eight million|s7 B And in Britain back|s8 B So the next day|s9 B Where can I buy|s10 B The BBC had a|s11 B Place a sprig|s12 B Fine you say|s13 F You could For
k1 B England 1912|k2 B The head of a|k3 F The missing link|k4 B And the first human|k5 F Which the English found|k6 B Hundreds of scientific|k7 B Then in 1953|k8 B They'd been filed|k9 F The skull was only|k10 F And the jaw belonged|k11 B In 2016 scientists|k12 F And he'd been dead|k13 B But the most important
c1 F 1943 The Allies|c2 B So British intelligence|c3 B They take the body|c4 F A name Major William|c5 F A photo of his|c6 B Love letters|c7 F Even an angry|c8 B And in his briefcase|c9 B A submarine leaves|c10 B A fisherman finds|c11 B Copies of the papers|c12 B And Hitler sends a|c13 B In London Churchill|c14 B In July a hundred|c15 F against far fewer|c16 B Nobody can say|c17 B But if you visit|c18 B One dead man fooled
n1 B In the Middle Ages|n2 B A letter from the Roman|n3 F It says that the|n4 B And to say thank|n5 F That's still the biggest|n6 B For centuries popes|n7 B Until 1440|n8 F He checked the grammar|n9 B The Latin was wrong|n10 F It was like finding|n11 B Somebody had written|n12 B So what's left|n13 B What lie could be
z1 B You've told it|z2 B Maybe this week|z3 B I have read and|z4 B In 2016 two|z5 F Deep inside the rules|z6 B that you pay with|z7 F Ninety-eight percent|z8 B They clicked agree|z9 B Lustig needed fake|z10 B MacGregor needed a|z11 B The British needed|z12 B And you did it|z13 B Billions of people|z14 B No con man in|z15 B Oh and one more|z16 B By watching this|z17 B It was in the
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
        s["words"] = [(w["word"], round(w["start"] - s["t0"], 3), round(w["end"] - s["t0"], 3)) for w in W[s["i"]:j] if not w.get("mute")]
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
