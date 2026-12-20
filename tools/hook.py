"""Hook (shots 1-9): make the opening jerky and loud.

  python3 tools/hook.py            # renders/clips/001..009.mp4 rebuilt from renders/clips_hooksrc/

Per shot: a whip-in with a white flash, a handheld shake, a punch-in zoom on every
key word with an RGB split, and big kinetic words timed to the voice. The calm
originals are kept in renders/clips_hooksrc/ so this can be re-run. Word times are
written to renders/audio/hook_hits.json for score.py to put a hit under each word.
"""
import json
import math
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/.claude/skills/cartoon-3d-short/templates/audio")
import edit  # noqa: E402
from dsp import read_wav  # noqa: E402

R = edit.R
FPS = edit.FPS
W, H = 1920, 1080
SRC = f"{R}/renders/clips_hooksrc"
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
WHITE, YEL, RED = (255, 255, 255), (255, 212, 0), (255, 60, 50)

# shot -> [(key words in the line, text, colour, (x, y) centre, size)]
WORDS = {
    1: [("one embarrassing", "1 MISTAKE", WHITE, (1460, 400), 125),
        ("every single day", "EVERY. SINGLE. DAY.", YEL, (960, 880), 120)],
    2: [("most expensive", "MOST EXPENSIVE\nMISTAKE EVER", WHITE, (470, 190), 95)],
    3: [("graveyard", "GRAVEYARD", RED, (1180, 300), 170),
        ("catastrophic", "OF BAD DECISIONS", WHITE, (1180, 470), 90)],
    4: [("definitely", "YOU'VE DONE THIS", YEL, (1050, 900), 110)],
    5: [("wrong person", "WRONG PERSON", RED, (960, 150), 130)],
    6: [("reply all", "REPLY ALL", YEL, (960, 170), 170)],
    7: [("dignity", "DIGNITY: -100", RED, (1480, 150), 100),
        ("zero dollars", "$0", (60, 220, 90), (1480, 380), 260)],
    8: [("$340 million", "COUNTER", YEL, (500, 420), 115)],
    9: [("single click", "ONE CLICK", WHITE, (520, 880), 170)],
}

# shot -> (point the zoom pushes toward, as a share of the height; zoom step per key word)
AIM = {1: (0.3, 0.06), 2: (0.35, 0.07), 3: (0.4, 0.07), 4: (0.45, 0.07), 5: (0.4, 0.07),
       6: (0.5, 0.06), 7: (0.35, 0.06), 8: (0.3, 0.04), 9: (0.45, 0.08)}

# ------------------------------------------------------------------ timing
_vo = None


def onsets():
    """times (s) where the voice starts again after a short gap"""
    global _vo
    if _vo is None:
        x, sr = read_wav(f"{R}/renders/audio/vo.wav")
        m = x.mean(0) if x.ndim == 2 else x
        h = sr // 100
        k = len(m) // h
        db = 20 * np.log10(np.sqrt((m[: k * h].reshape(k, h) ** 2).mean(1)) + 1e-9)
        on = db > -38
        t, quiet = [], 99
        for i, v in enumerate(on):
            if v and quiet >= 5:
                t.append(i / 100)
            quiet = 0 if v else quiet + 1
        _vo = np.array(t)
    return _vo


def word_time(n, key):
    """seconds into clip n where key is spoken: share of the line's letters, snapped to a voice onset"""
    o = edit.TL[n]
    i = o["vo"].lower().find(key.lower())
    assert i >= 0, (n, key)
    line = o["a1"] - o["a0"]
    guess = o["t0"] + line * i / len(o["vo"])
    on = onsets()
    near = on[np.abs(on - guess) < 0.35]
    g = near[np.argmin(np.abs(near - guess))] if len(near) else guess
    return max(0.15, g - o["t0"])


# ------------------------------------------------------------------ text
def text_img(txt, col, size):
    f = ImageFont.truetype(FONT, size)
    sw = max(6, size // 14)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    b = d0.multiline_textbbox((0, 0), txt, font=f, stroke_width=sw, align="center", spacing=size // 8)
    w, h = int(b[2] - b[0]) + 40, int(b[3] - b[1]) + 40
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    d.multiline_text((20 - b[0], 20 - b[1]), txt, font=f, fill=col, stroke_width=sw,
                     stroke_fill=(0, 0, 0), align="center", spacing=size // 8)
    sh = Image.new("RGBA", (w + 24, h + 24))
    sh.paste((0, 0, 0, 150), (14, 16), im)
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    sh.alpha_composite(im, (0, 0))
    return sh


def pop(t):
    """scale for a word t seconds after it lands: 0 -> 1.18 -> 1"""
    if t < 0:
        return 0
    if t < 0.1:
        return 1.18 * t / 0.1
    if t < 0.22:
        return 1.18 - 0.18 * (t - 0.1) / 0.12
    return 1.0


def money(v):
    return "$" + f"{int(v):,}"


# ------------------------------------------------------------------ frames
def wob(t, seed, f=(1.3, 2.9, 5.1)):
    return sum(math.sin(t * fi * 2 * math.pi + seed * (k + 1) * 1.7) / (k + 1) for k, fi in enumerate(f))


def process(n):
    src = f"{SRC}/{n:03d}.mp4"
    out = f"{edit.CLIPS}/{n:03d}.mp4"
    N = edit.frames(n)
    ev = [(word_time(n, k), txt, col, pos, size) for k, txt, col, pos, size in WORDS[n]]
    hits = [e[0] for e in ev]
    cache = {}
    dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + edit.ENC + [out], stdin=subprocess.PIPE)
    for i in range(N):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        t = i / FPS
        im = Image.frombytes("RGB", (W, H), raw)
        # zoom: whip-in at the cut, then a step up on every key word, slow creep in between
        ay, step = AIM[n]
        z = 1.02 + 0.015 * t
        z += 0.22 * math.exp(-t / 0.07)
        kick = 0.0
        for j, h in enumerate(hits):
            if t >= h:
                z += step * min(1, (t - h) / 0.08)
                kick = max(kick, math.exp(-(t - h) / 0.18))
        amp = 6 + 28 * kick + 30 * math.exp(-t / 0.1)
        dx, dy = amp * wob(t, n), amp * 0.7 * wob(t, n + 7)
        rot = (0.5 + 1.5 * kick) * wob(t, n + 3) * math.pi / 180
        c, s = math.cos(rot) / z, math.sin(rot) / z
        oy = ay * H
        cx, cy = W / 2 + dx, oy + dy
        im = im.transform((W, H), Image.AFFINE,
                          (c, -s, cx - c * W / 2 + s * oy, s, c, cy - s * W / 2 - c * oy),
                          Image.BICUBIC)
        if t < 0.12:  # whip blur on the cut
            im = im.filter(ImageFilter.BoxBlur(int(14 * (1 - t / 0.12)) + 1))
        a = np.asarray(im).astype(np.int16)
        split = int(16 * kick + 18 * math.exp(-t / 0.06))
        if split > 1:
            a[:, :, 0] = np.roll(a[:, :, 0], split, 1)
            a[:, :, 2] = np.roll(a[:, :, 2], -split, 1)
        flash = 0.85 * math.exp(-t / 0.05) + max((0.35 * math.exp(-(t - h) / 0.04) for h in hits if t >= h), default=0)
        if flash > 0.01:
            a = a + (255 - a) * min(flash, 1)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
        # kinetic words: each stays until the next one in the shot lands
        for j, (h, txt, col, pos, size) in enumerate(ev):
            nxt = ev[j + 1][0] if j + 1 < len(ev) else 1e9
            same_line = j + 1 < len(ev) and ev[j + 1][3][1] != pos[1]  # different spot -> keep both
            if t < h or (t >= nxt and not same_line):
                continue
            k = pop(t - h)
            if txt == "COUNTER":
                p = min(1, (t - h) / 0.9)
                val = 340_000_000 * (1 - (1 - p) ** 3)
                label = money(round(val / 1e5) * 1e5) if p < 1 else "$340,000,000"
                colr = col if p < 1 else RED
                key = (label, colr, size)
                k = 1.0 if p < 1 else pop(t - h - 0.9) or 1.0
            else:
                key = (txt, col, size)
            if key not in cache:
                cache[key] = text_img(*key)
            ti = cache[key]
            tilt = 4 * wob(h, j + n)
            tw, th = max(1, int(ti.width * k)), max(1, int(ti.height * k))
            t2 = ti.resize((tw, th), Image.BICUBIC).rotate(tilt, expand=True, resample=Image.BICUBIC)
            jx, jy = 4 * wob(t * 3, j), 4 * wob(t * 3, j + 5)
            im.alpha_composite(t2, (int(pos[0] - t2.width / 2 + jx), int(pos[1] - t2.height / 2 + jy)))
        enc.stdin.write(im.convert("RGB").tobytes())
    enc.stdin.close()
    enc.wait()
    dec.stdout.close()
    dec.wait()
    return [edit.TL[n]["t0"] + h for h in hits]


def main():
    os.makedirs(SRC, exist_ok=True)
    allhits = []
    for n in sorted(WORDS):
        if not os.path.exists(f"{SRC}/{n:03d}.mp4"):
            shutil.copy(f"{edit.CLIPS}/{n:03d}.mp4", f"{SRC}/{n:03d}.mp4")
        allhits += [{"t": t, "shot": n, "cut": False} for t in process(n)]
        allhits.append({"t": edit.TL[n]["t0"], "shot": n, "cut": True})
        print("hook", n)
    json.dump(sorted(allhits, key=lambda h: h["t"]), open(f"{R}/renders/audio/hook_hits.json", "w"), indent=1)


if __name__ == "__main__":
    main()
