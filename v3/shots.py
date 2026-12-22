"""Shot list of video 3 -> project3/timeline.json.
(id, kind, first words of the voiceover it starts on). B = 3D render, D = 2D / photo / map."""
import json
import os
import re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, LEAD, TAIL = 24, 0.14, 7.0
SHOTS = [
    # hook
    ("choc", "B", "If you steal a chocolate"), ("push1b", "B", "If you steal a billion"), ("tower64", "B", "And if you steal sixty"),
    ("statue", "B", "they build you a statue"), ("row", "B", "Today we're finding"), ("stairs", "B", "We'll climb a ladder"),
    ("h_toilet", "B", "A golden toilet"), ("h_cop", "B", "A fake police officer"), ("h_sandw", "B", "A salami sandwich"),
    ("h_nk", "D", "A country that robs"), ("h_top", "B", "And at the very top"), ("h_word", "D", "it gave the English"),
    # small
    ("beach_a", "B", "But let's start small"), ("jam_map", "D", "In 2008 people"), ("beach_b", "B", "Hundreds of truckloads"),
    ("resort", "D", "a beach that was about"), ("hotels", "D", "Detectives suspected rival"), ("cz_map", "D", "Four years later"),
    ("bridge", "B", "a gang showed up"), ("papers", "B", "When police stopped them"), ("carryon", "B", "So the police let"),
    ("notbad", "B", "Not bad"),
    # toilet
    ("t_ladder", "B", "In 2019 an artist"), ("blenheim", "D", "inside Blenheim Palace"), ("churchill", "D", "the birthplace of Winston"),
    ("t_room", "B", "It was called America"), ("t_queue", "B", "and visitors could book"), ("t_crash", "B", "Two days later thieves"),
    ("t_rip", "B", "ripped the toilet out"), ("t_flood", "B", "Since it was still"), ("t_gone", "D", "The toilet was never"),
    ("t_bars", "B", "Police believe it was"), ("t_ring", "B", "So somewhere out there"),
    # hatton garden
    ("zeros", "B", "Now let's add some"), ("london", "D", "Easter weekend"), ("hg_sneak", "B", "A gang broke into"),
    ("hg_street", "D", "in Hatton Garden the"), ("hg_vault", "B", "They didn't even try"), ("hg_drill", "B", "They drilled straight"), ("hg_crawl", "B", "and crawled inside"),
    ("hg_boxes", "B", "They opened seventy"), ("hg_gems", "B", "and took up to"), ("hg_pens", "B", "The best part"), ("hg_76", "B", "The oldest was"),
    ("hg_paper", "D", "The newspapers called"), ("hg_caught", "B", "Within weeks they"), ("hg_loot", "B", "But most of the loot"),
    # fortaleza
    ("dig", "B", "Of course real"), ("fort_map", "D", "In 2005 a new"), ("fort_shop", "B", "A landscaping company"),
    ("fort_truck", "B", "Every day neighbors"), ("fort_nograss", "B", "For a grass company"), ("fort_cut", "B", "The gang was digging"),
    ("fort_vault", "B", "under the street and"), ("fort_cash", "B", "Over one weekend"), ("fort_70", "B", "About seventy million"),
    ("fort_pol", "D", "Police caught some"),
    # antwerp
    ("antw_map", "D", "Next stop"), ("antw_photo", "D", "The diamond capital"), ("aw_layers", "B", "Under the Antwerp"),
    ("aw_dial", "B", "A combination lock"), ("aw_key", "B", "A key a foot"), ("aw_sens", "B", "Heat sensors"),
    ("aw_leo", "B", "An Italian thief"), ("aw_office", "B", "rented an office"), ("aw_val", "B", "Then over Valentine's"), ("aw_past", "B", "his crew got through"), ("aw_dia", "B", "They walked out"),
    ("aw_perf", "B", "It was the perfect"), ("aw_forest", "B", "Until one of them"), ("aw_bag", "B", "Inside the bags"), ("aw_dna", "B", "Including a half eaten"),
    ("aw_ten", "B", "Notarbartolo got ten"),
    # boston
    ("bo_cut", "B", "But diamonds can be"), ("bo_weird", "B", "Which makes our next"), ("boston", "D", "Boston 1990"), ("bo_door", "B", "Two men dressed"),
    ("gardner", "D", "the Isabella Stewart"), ("bo_in", "B", "The guard lets"), ("bo_tie", "B", "They tie up both"),
    ("bo_81", "B", "and spend eighty one"), ("bo_13", "D", "They take thirteen"), ("bo_500", "B", "Total value"),
    ("bo_fbi", "D", "It's still the biggest"), ("bo_empty", "B", "And the empty frames"),
    # bangladesh
    ("bd_sofar", "B", "So far every thief"), ("bd_key", "B", "The next one only"), ("bd_hack", "B", "February 2016"),
    ("bd_dhaka", "D", "of Bangladesh's central"), ("bd_map", "D", "On a Thursday night"), ("bd_951", "B", "asking for nine hundred"),
    ("bd_print", "B", "They even hack the"), ("bd_casino", "B", "Eighty one million dollars"), ("bd_drop", "B", "The rest was saved"),
    ("bd_typo", "D", "The hackers had written"), ("bd_fbi", "D", "The FBI later"),
    # iraq
    ("iq_ladder", "B", "But even the best"), ("iq_bagh", "D", "Baghdad March"), ("iq_map", "D", "Two days before American"),
    ("iq_bank", "D", "walks into the Central"), ("iq_note", "B", "The note says"), ("iq_trucks", "B", "Nearly one billion"),
    ("iq_quarter", "D", "A quarter of the country's"), ("iq_1b", "B", "Guinness still lists"),
    # bybit
    ("nk_rem", "D", "Remember North"), ("bb_ladder", "B", "and took one and"), ("bb_chart", "D", "The biggest crypto"),
    ("bb_2b", "D", "That year alone"), ("bb_miss", "B", "Experts believe it"), ("bb_job", "B", "Which makes it probably"),
    # suits
    ("su_swap", "B", "But here's the thing"), ("marcos", "D", "In 1986 the president"), ("palace", "D", "When people walked into"),
    ("shoes", "B", "they found more than"), ("ma_ladder", "B", "Transparency International"), ("suharto", "D", "And he wasn't even"),
    ("sh_ladder", "B", "is estimated to have"), ("prison", "B", "Neither of them ever"),
    # koh-i-noor
    ("top", "B", "Which brings us to"), ("koh", "B", "This is the Koh"), ("koh_map", "D", "For centuries it"),
    ("duleep", "D", "In 1849 after"), ("treaty", "D", "One line in it"), ("tower", "D", "Today it sits"),
    ("asks", "D", "India has asked"), ("no", "D", "The answer is always"),
    # india
    ("souvenir", "B", "But the diamond was"), ("eic", "D", "For almost two hundred"), ("loop", "D", "They taxed Indian"),
    ("free", "D", "So the goods were"), ("patn", "D", "Economists Utsa"), ("big64", "B", "Between 1765 and"),
    ("us_gdp", "B", "That's more than twice"), ("histo", "D", "Historians still argue"), ("chart25", "D", "But in 1750"),
    ("sowhat", "B", "So what's the most"), ("nots", "B", "Not a toilet"), ("country", "D", "A country And"),
    ("prison2", "B", "And the men who"), ("clive", "D", "Robert Clive the"), ("loot1", "D", "Oh and that word"),
    ("loot2", "D", "It's not English"), ("loot3", "B", "They took that too"),
]
NUM = {"2008": "2008"}


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower().replace("'", ""))


def main():
    W = json.load(open(f"{R}/project3/words.json"))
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
    json.dump(out, open(f"{R}/project3/timeline.json", "w"), indent=1, ensure_ascii=False)
    b = sum(s["dur"] for s in out if s["kind"] == "B")
    print(len(out), "shots", round(total, 1), "s; 3D", sum(s["kind"] == "B" for s in out), "shots", round(b, 1), "s")
    return out


if __name__ == "__main__":
    for s in main():
        print(f"{s['id']:12s} {s['kind']} {s['t0']:7.2f} {s['dur']:5.2f} n={s['n']:4d} {s['vo'][:90]}")
