"""Video 2 shot list. Each shot starts at the first spoken word matching its cue
(searched after the previous shot's start). kind: B = Blender 3D, D = 2D animation.
python3 v2/shots.py  -> writes project2/timeline.json and prints a summary."""
import json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAIL = 2.5  # seconds after the last word (end card)

SHOTS = [
    # --- hook
    ("toss", "B", "In 2013,"),
    ("btc8000", "D", "On that drive"),
    ("pricechart", "D", "Back then"),
    ("trashbag", "B", "that bag"),
    ("notclose", "D", "And he's not"),
    ("lostthings", "D", "Because we lose"),
    ("ladder", "B", "Today we're"),
    # --- egg
    ("fleamarket", "B", "Let's start small"),
    ("pricetag", "D", "He pays"),
    ("kitchen", "B", "But nobody"),
    ("search", "D", "One night"),
    ("heartstop", "B", "And his heart"),
    ("eggreveal", "B", "It's one of"),
    ("romanovs", "D", "Starting in 1885"),
    ("revolution", "D", "After the revolution"),
    ("egg33m", "D", "This one had"),
    ("egggrid", "D", "Fifty of these"),
    ("grandma", "B", "So maybe check"),
    # --- bomb
    ("notdollars", "D", "Some lost things"),
    ("b47photo", "D", "February 1958."),
    ("collision", "B", "A fighter jet"),
    ("hbomb", "D", "The crew has"),
    ("bombdrop", "B", "So they drop"),
    ("bombsink", "D", "Seven thousand six"),
    ("divers", "B", "Navy divers"),
    ("lostdoc", "D", "On April"),
    ("sonar", "D", "People have searched"),
    ("beach", "B", "It is still there"),
    # --- quadriga
    ("cotten", "B", "December 2018."),
    ("india", "D", "dies suddenly"),
    ("customers", "D", "His company holds"),
    ("vaultlocked", "B", "And there's a problem"),
    ("onlyone", "D", "Only one person"),
    ("shrug", "B", "Not his wife"),
    ("password", "D", "For a moment"),
    ("court1", "D", "Angry customers"),
    ("vaultempty", "B", "Then investigators"),
    ("drain", "D", "The money had"),
    ("lostgone", "D", "Sometimes"),
    # --- amber room
    ("emptyroom", "B", "Now imagine"),
    ("peter", "D", "In 1716,"),
    ("amberroom", "B", "Tons of it"),
    ("autochrome", "D", "It ends up"),
    ("crates", "B", "In 1941,"),
    ("konigsberg", "D", "In 1945,"),
    ("theories", "D", "Burned?"),
    ("hunter", "B", "Treasure hunters"),
    ("copy", "D", "Russia eventually"),
    ("amber500", "D", "The original"),
    # --- stefan thomas
    ("newway", "D", "Then came bitcoin"),
    ("stefan", "B", "Stefan Thomas,"),
    ("tries", "D", "The drive gives"),
    ("paper", "B", "He wrote the"),
    ("guesses", "D", "He has tried"),
    ("hackers", "D", "Hackers have"),
    ("guess880", "D", "At the peak, those two"),
    ("typing", "B", "Imagine typing"),
    ("safe", "B", "The drive sits"),
    # --- howells + pizza
    ("wales", "D", "Back to Wales"),
    ("landfill", "B", "It's buried"),
    ("robodogs", "B", "He has a plan"),
    ("plan", "D", "He offers"),
    ("cityno", "D", "The city says"),
    ("court2", "D", "He goes to court"),
    ("buyland", "D", "He even offers"),
    ("pizza", "B", "Meanwhile, in Florida"),
    ("pizzabuy", "D", "In 2010,"),
    ("receipt", "D", "It was the first"),
    ("dinner", "D", "At the peak, that"),
    # --- san jose
    ("ocean", "B", "But crypto"),
    ("galleon", "D", "June 1708."),
    ("battle", "B", "Off the coast"),
    ("sinking", "B", "Almost six hundred"),
    ("years", "D", "For three hundred"),
    ("found", "D", "Then, in 2015,"),
    ("rov", "B", "Six hundred meters"),
    ("claims", "D", "And instantly"),
    ("stuck", "D", "The richest"),
    # --- mt gox
    ("tokyo", "D", "February 2014."),
    ("cards", "D", "Fun fact"),
    ("withdraw", "B", "One morning"),
    ("drained", "D", "Then it admits"),
    ("oldwallet", "B", "A month later"),
    ("arrest", "D", "The rest are"),
    ("gox107", "D", "At the peak, those eight"),
    # --- finale
    ("crowd", "B", "But the biggest"),
    ("coingrid", "D", "Analysts estimate"),
    ("reasons", "D", "Forgotten passwords."),
    ("onein6", "D", "That's about one"),
    ("laddertop", "B", "At the peak — almost"),
    ("glass", "D", "And the strangest"),
    ("thething", "B", "Here's the thing."),
    ("later", "D", "It was lost to a thought"),
    ("three", "D", "The backup."),
    ("notgold", "D", "The most expensive thing you"),
    ("finale", "B", "It's the moment"),
]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def build():
    words = json.load(open(f"{R}/project2/words.json"))
    W = [norm(w["word"]) for w in words]
    out, pos = [], 0
    for sid, kind, cue in SHOTS:
        c = [norm(x) for x in cue.split() if norm(x)]
        for i in range(pos, len(W)):
            if W[i:i + len(c)] == c:
                break
        else:
            raise SystemExit(f"cue not found: {sid} {cue!r}")
        out.append({"id": sid, "kind": kind, "t0": words[i]["start"], "w0": i})
        pos = i + 1
    end = words[-1]["end"] + TAIL
    out[0]["t0"] = 0.0
    for k, s in enumerate(out):
        # cut a little before the first word so the picture leads the voice
        if k:
            s["t0"] = round(max(out[k - 1]["t0"] + 0.5, s["t0"] - 0.12), 3)
    for k, s in enumerate(out):
        s["t1"] = out[k + 1]["t0"] if k + 1 < len(out) else round(end, 3)
        s["dur"] = round(s["t1"] - s["t0"], 3)
        s["n"] = k + 1
        w1 = out[k + 1]["w0"] if k + 1 < len(out) else len(words)
        s["vo"] = " ".join(w["word"] for w in words[s["w0"]:w1])
    json.dump(out, open(f"{R}/project2/timeline.json", "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    tl = build()
    b = sum(s["dur"] for s in tl if s["kind"] == "B")
    print(len(tl), "shots,", round(tl[-1]["t1"], 1), "s; 3D", round(b, 1), "s =", int(b * 24), "frames")
    for s in tl:
        print(f'{s["n"]:3d} {s["id"]:12s} {s["kind"]} {s["t0"]:7.2f} {s["dur"]:5.2f}  {s["vo"][:60]}')
