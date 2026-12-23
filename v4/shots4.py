"""Shot list of video 4 -> project4/timeline.json.  B = 3D render, D = 2D / map / document, P = painted puppet scene."""
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, LEAD, TAIL = 24, 0.14, 8.0
SHOTS = [
    # hook: one long fall
    ("hk_sky", "B", "Ten thousand meters"), ("hk_fall", "B", "A twenty two year"), ("hk_down", "B", "In a few minutes"), ("hk_live", "B", "And she'll live"),
    ("hk_coin", "B", "So is she the"),
    ("in_lad", "B", "Today we're climbing"), ("in_car", "B", "A man who died"), ("in_fun", "P", "A woman who woke"), ("in_rng", "B", "A park ranger who"), ("in_top", "B", "And at the very"),
    # clover
    ("cl_start", "B", "But let's start"), ("cl_field", "B", "The chance of finding"), ("cl_bolt", "B", "The chance of being"), ("cl_rem", "D", "Remember that number"),
    # Bill Morgan
    ("bl_lad", "B", "Our first step"), ("bl_ecg", "D", "In the late nineties"), ("bl_bed", "B", "Doctors brought him"), ("bl_card", "B", "Then he bought"), ("bl_car", "B", "And won a car"),
    ("bl_tv", "B", "A TV crew heard"), ("bl_scr", "B", "So Bill bought"), ("bl_250", "B", "I just won two"),
    # Joan Ginther
    ("jo_lad", "B", "Winning twice"), ("jo_tx", "D", "Between 1993"), ("jo_zero", "B", "If she'd bought only"), ("jo_phd", "B", "But Joan had"), ("jo_80k", "B", "And she didn't buy"), ("jo_home", "D", "So maybe it wasn't"),
    # Timothy Dexter
    ("dx_meet", "P", "The next man never"), ("dx_old", "P", "He left school"), ("dx_rich", "P", "Then the government agreed"), ("dx_whis", "P", "The story goes that his"),
    ("dx_warm", "P", "Sell bed warmers"), ("dx_coal", "P", "Sell coal to"), ("dx_cats", "P", "He even shipped"), ("dx_fun", "P", "Then he faked"), ("dx_wife", "P", "But he got angry"),
    # Maggie Dickson
    ("mg_lad", "B", "If you really want"), ("mg_1724", "P", "Edinburgh 1724"), ("mg_road", "P", "She's put in a"), ("mg_inn", "P", "On the way they"), ("mg_knock", "P", "And then from inside"),
    ("mg_law", "P", "But now the law"), ("mg_home", "P", "She walked home"), ("mg_pub", "P", "Today there's a pub"),
    # Violet Jessop
    ("jp_lad", "B", "So far everyone"), ("jp_oly", "B", "In 1911 she"), ("jp_tit", "B", "It made it back"), ("jp_ice", "B", "When it hit the"), ("jp_baby", "B", "she was put in"),
    ("jp_brit", "B", "Four years later"), ("jp_prop", "B", "Her lifeboat was"), ("jp_three", "B", "Three sister ships"), ("jp_train", "B", "If you ever see"),
    # Roy Sullivan
    ("rs_rem", "D", "Now remember the"), ("rs_meet", "B", "Roy Sullivan was"), ("rs_seven", "B", "Then it happened"), ("rs_hair", "B", "One bolt set"), ("rs_cloud", "B", "Another time he"),
    ("rs_boss", "B", "Once he was"), ("rs_fish", "B", "The seventh one"), ("rs_bear", "B", "And on the way back"), ("rs_guin", "B", "Guinness says"),
    # Vesna Vulovic
    ("vs_back", "B", "Which brings us"), ("vs_list", "D", "Vesna Vulović wasn't"), ("vs_map", "D", "Over Czechoslovakia"), ("vs_cart", "B", "But Vesna was pinned"), ("vs_slope", "B", "It came down through"),
    ("vs_man", "B", "A man from the"), ("vs_walk", "B", "Ten months later"), ("vs_desk", "B", "She even wanted"), ("vs_high", "B", "She fell ten"), ("vs_quote", "B", "But years later she"),
    # Tsutomu Yamaguchi
    ("ym_man", "B", "There's one man"), ("ym_map", "D", "Tsutomu Yamaguchi an"), ("ym_flash", "B", "The atomic bomb"), ("ym_train", "B", "But he makes it"), ("ym_boss", "B", "On August 9"), ("ym_said", "D", "I thought the mushroom"),
    ("ym_2009", "D", "He survived again"),
    # Stanislav Petrov
    ("pt_lad", "B", "And sometimes one"), ("pt_alarm", "B", "September 26"), ("pt_scr", "D", "The screen says"), ("pt_dec", "B", "The officer on"), ("pt_back", "B", "If he reports an"), ("pt_five", "B", "But something feels"),
    ("pt_false", "B", "He reports a false"), ("pt_sun", "B", "Nothing happens"), ("pt_rew", "D", "Petrov never got"), ("pt_bbc", "B", "Years later he told"),
    # the top
    ("tp_who", "B", "So who's at"), ("tp_you", "B", "You are Think"), ("tp_tree", "B", "You have two parents"), ("tp_surv", "P", "And every single one"), ("tp_meet", "P", "Every one of them"),
    ("tp_ice", "P", "Then go back further"), ("tp_ast", "B", "Past the asteroid"), ("tp_cell", "B", "All the way to"), ("tp_line", "B", "In all that time"), ("tp_less", "B", "If a single one"),
    ("tp_all", "B", "So the luckiest person"), ("tp_watch", "B", "It's the one"), ("en_clov", "B", "So if you never"), ("en_roy", "B", "And if you're ever"),
]


def norm(s):
    return re.sub(r"[^a-zć0-9]", "", s.lower().replace("'", ""))


def main():
    W = json.load(open(f"{R}/project4/words.json"))
    toks = []
    for w in W:
        for p in re.split(r"[-–—]", w["word"]):
            if norm(p):
                toks.append((norm(p), w["i"]))
    pos, out = 0, []
    for sid, kind, cue in SHOTS:
        c = [norm(x) for x in cue.split()]
        for k in range(pos, len(toks)):
            if [t for t, _ in toks[k:k + len(c)]] == c:
                break
        else:
            raise SystemExit(f"cue not found: {sid} '{cue}' after '{' '.join(t for t, _ in toks[pos:pos + 12])}'")
        i = toks[k][1]
        out.append(dict(id=sid, kind=kind, i=i, start=W[i]["start"]))
        pos = k + 1
    total = W[-1]["end"] + TAIL
    for a, s in enumerate(out):
        t = 0.0 if a == 0 else s["start"] - LEAD
        prev_end = W[s["i"] - 1]["end"] if s["i"] else 0
        if a:
            t = max(t, prev_end - 0.02) if t < prev_end else t
        s["f0"] = round(t * FPS)
    for a, s in enumerate(out):
        s["f1"] = out[a + 1]["f0"] if a + 1 < len(out) else round(total * FPS)
        s["n"] = s["f1"] - s["f0"]
        s["t0"], s["t1"], s["dur"] = s["f0"] / FPS, s["f1"] / FPS, s["n"] / FPS
        j = out[a + 1]["i"] if a + 1 < len(out) else len(W)
        s["vo"] = " ".join(w["word"] for w in W[s["i"]:j])
        s["words"] = [(w["word"], round(w["start"] - s["t0"], 3), round(w["end"] - s["t0"], 3)) for w in W[s["i"]:j]]
    json.dump(out, open(f"{R}/project4/timeline.json", "w"), indent=1, ensure_ascii=False)
    for K in "BDP":
        print(K, sum(s["kind"] == K for s in out), "shots", round(sum(s["dur"] for s in out if s["kind"] == K), 1), "s")
    return out


if __name__ == "__main__":
    print(" ".join(f"{s['id']}:{s['n']}" for s in main()))
