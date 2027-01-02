"""Forced-align the clean voiceover text to the audio (offline, pocketsphinx).
Usage: python3 tools/align.py <text.txt> <audio1> [audio2 ...] > words.json
Outputs per-word start/end in seconds on the concatenated timeline."""
import json, re, subprocess, sys, os
import inflect
from pocketsphinx import Decoder, get_model_path

P = inflect.engine()
MP = get_model_path()
DICT = {}
for line in open(os.path.join(MP, "en-us", "cmudict-en-us.dict")):
    w, *ph = line.split()
    DICT.setdefault(w, " ".join(ph))

MANUAL = {  # pronunciations for names missing from CMUdict
    "mizuho": "M IY Z UW HH OW", "maginot": "M AE ZH IH N OW", "gustav": "G UH S T AA V",
    "adolf": "AE D AA L F", "ratner": "R AE T N ER", "pripyat": "P R IH P Y AH T",
    "netflix": "N EH T F L IH K S", "excite": "IH K S AY T", "vasa": "V AA S AH",
    "chernobyl": "CH ER N OW B AH L", "deepwater": "D IY P W AO T ER",
    "ardennes": "AA R D EH N",
    # video 3
    "fandation": "F AE N D EY SH AH N", "patnaik": "P AH T N AY K", "notarbartolo": "N OW T AA R B AA R T OW L OW",
    "noor": "N UH R", "wheezers": "W IY Z ER Z", "utsa": "UH T S AA", "seascape": "S IY S K EY P",
    "fortaleza": "F AO R T AH L EY Z AH", "bybit": "B AY B IH T", "prabhat": "P R AA B AA T",
    # video 4
    "vulovi": "V UW L AH V IH CH", "warmers": "W AO R M ER Z", "unluckiest": "AH N L AH K IY AH S T", "britannic": "B R IH T AE N IH K",
    # video 5
    "lustig": "L AH S T IH G", "demara": "D AH M EH R AH", "cayuga": "K EY UW G AH", "macgregor": "M AH G R EH G ER", "poyais": "P OY EY Z", "ponzi": "P AA N Z IY",
    "piltdown": "P IH L T D AW N", "mincemeat": "M IH N S M IY T", "glyndwr": "G L IH N D UH R", "constantine": "K AA N S T AH N T IY N", "valla": "V AE L AH", "lorenzo": "L AO R EH N Z OW",
    "cyr": "S IH R", "rascality": "R AE S K AE L AH T IY", "wolfgang": "W UH L F G AE NG", "kempelen": "K EH M P AH L AH N", "sauerkraut": "S AW ER K R AW T",
    "septillion": "S EH P T IH L Y AH N", "petrov": "P EH T R AO F", "vesna": "V EH Z N AH", "tsutomu": "T S UW T OW M UW", "yamaguchi": "Y AA M AH G UW CH IY",
    # video 6
    "meteorites": "M IY T IY ER AY T S", "loneliest": "L OW N L IY AH S T", "antimony": "AE N T AH M OW N IY", "najin": "N AA JH IH N", "rh": "AA R EY CH", "oganesson": "OW G AH N EH S AA N", "fatu": "F AA T UW",
}

def spoken(tok):
    """'$340' -> 'three hundred forty dollars' ...; returns list of (display, [words])."""
    t = tok.lower().strip(".,!?;:'\"()—–-")
    if not t:
        return []
    m = re.fullmatch(r"\$?([\d,]+(?:\.\d+)?)(st|nd|rd|th|s)?(%)?", t)
    if m:
        n = m.group(1).replace(",", "")
        if re.fullmatch(r"1[1-9]\d\d|20[1-9]\d", t):                      # a year: nineteen twenty-five
            a, b = int(t[:2]), int(t[2:])
            return re.sub("-", " ", P.number_to_words(a) + " " + ("hundred" if b == 0 else ("oh " if b < 10 else "") + P.number_to_words(b))).split()
        words = P.number_to_words(n, andword="") if "." not in n else P.number_to_words(n, andword="", decimal="point")
        if m.group(2) in ("st", "nd", "rd", "th"):
            words = P.ordinal(words)
        out = re.sub(r"[-,]", " ", words).split()
        if t.startswith("$"):
            out.append("dollars")
        return out
    if t == "ii":
        return ["the", "second"]
    t = t.replace("'s", " s").replace("’s", " s")
    return [w for w in re.split(r"[^a-z']+", t) if w]

def main():
    text = open(sys.argv[1]).read()
    toks = text.split()
    seq, owner = [], []
    for i, tok in enumerate(toks):
        for w in spoken(tok):
            seq.append(w); owner.append(i)
    wav = os.environ.get("ALTMP", "/tmp") + "/vo16k.raw"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + sum([["-i", a] for a in sys.argv[2:]], []) +
                   ["-filter_complex", "".join(f"[{i}:a]" for i in range(len(sys.argv)-2)) + f"concat=n={len(sys.argv)-2}:v=0:a=1",
                    "-ar", "16000", "-ac", "1", "-f", "s16le", wav], check=True)
    import difflib, math
    from collections import Counter
    for w in [w for w in set(seq) if w not in DICT and w not in MANUAL]:
        print("OOV:", w, file=sys.stderr)
    # bigram ARPA LM built from the script itself
    lm = os.environ.get("ALTMP", "/tmp") + "/script.lm"
    words = ["<s>"] + seq + ["</s>"]
    uni = Counter(words); bi = Counter(zip(words, words[1:]))
    vocab = sorted(set(words))
    with open(lm, "w") as f:
        f.write(f"\\data\\\nngram 1={len(vocab)}\nngram 2={len(bi)}\n\n\\1-grams:\n")
        tot = sum(uni.values())
        for w in vocab:
            f.write(f"{math.log10(uni[w]/tot):.4f} {w} -1.0\n")
        f.write("\n\\2-grams:\n")
        for (a, b), c in bi.items():
            f.write(f"{math.log10(c/uni[a]):.4f} {a} {b}\n")
        f.write("\n\\end\\\n")
    dic = os.environ.get("ALTMP", "/tmp") + "/script.dict"
    with open(dic, "w") as f:
        for w in vocab:
            if w in ("<s>", "</s>"):
                continue
            ph = DICT.get(w) or MANUAL.get(w)
            if ph:
                f.write(f"{w} {ph}\n")
    d = Decoder(hmm=os.path.join(MP, "en-us", "en-us"), lm=lm, dict=dic, loglevel="FATAL")
    raw = open(wav, "rb").read()
    import numpy as np
    pcm = np.frombuffer(raw, np.int16).astype(np.float32)
    fr = 160  # 10 ms
    en = np.sqrt((pcm[:len(pcm)//fr*fr].reshape(-1, fr) ** 2).mean(1))
    # cut ~20 s chunks at the quietest 10 ms frame nearby
    cuts, pos = [0], 0
    while pos + 2500 < len(en):
        lo, hi = pos + 1700, min(pos + 2500, len(en))
        c = lo + int(np.argmin(en[lo:hi])); cuts.append(c); pos = c
    cuts.append(len(en))
    hyp = []
    for a, b in zip(cuts, cuts[1:]):
        d.start_utt(); d.process_raw(raw[a*fr*2:b*fr*2], full_utt=True); d.end_utt()
        for sg in d.seg():
            w = re.sub(r"\(\d+\)$", "", sg.word)
            if w.startswith("<") or w.startswith("[") or w == "<sil>":
                continue
            hyp.append((w, (a + sg.start_frame) / 100, (a + sg.end_frame + 1) / 100))
    sm = difflib.SequenceMatcher(a=seq, b=[h[0] for h in hyp], autojunk=False)
    t = [None] * len(seq)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            t[blk.a + k] = hyp[blk.b + k][1:]
    matched = sum(x is not None for x in t)
    print(f"matched {matched}/{len(seq)} words", file=sys.stderr)
    # interpolate gaps
    idx = [i for i, x in enumerate(t) if x]
    for i in range(len(t)):
        if t[i] is None:
            p = max([j for j in idx if j < i], default=None); n = min([j for j in idx if j > i], default=None)
            ps = t[p][1] if p is not None else 0.0
            ns = t[n][0] if n is not None else len(en) / 100
            pi = p if p is not None else -1; ni = n if n is not None else len(t)
            fr_ = (i - pi) / (ni - pi)
            st = ps + (ns - ps) * fr_; t[i] = (st, st + 0.01)
    res = {}
    for (s_, e_), o in zip(t, owner):
        r = res.setdefault(o, [s_, e_]); r[1] = max(r[1], e_)
    out = [{"i": i, "word": toks[i], "start": round(res[i][0], 2), "end": round(res[i][1], 2)} for i in sorted(res)]
    json.dump(out, sys.stdout, ensure_ascii=False, indent=0)

main()
