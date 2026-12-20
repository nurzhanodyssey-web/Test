"""Edit: turn rendered shots into clips and assemble them with the voiceover.

  python3 tools/edit.py clip 8          # renders/shots/008(.png|/) -> renders/clips/008.mp4
  python3 tools/edit.py cut 1 9         # clips 1..9 + voiceover (with pauses) -> renders/cut_001-009.mp4

Stills get a slow push-in (100% -> ~108%), animations are upscaled to 1080p.
Every clip is exactly the number of frames the timeline gives it, so picture and
voice never drift apart.
"""
import json
import os
import subprocess
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 24
SHOTS = f"{R}/renders/shots"
CLIPS = f"{R}/renders/clips"
VO = [f"{R}/assets/audio/vo_part1.mp3", f"{R}/assets/audio/vo_part2.mp3"]
TL = {o["n"]: o for o in json.load(open(f"{R}/project/timeline.json"))}
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS)]


def frames(n):
    o = TL[n]
    return round((o["t0"] + o["dur"]) * FPS) - round(o["t0"] * FPS)


def run(cmd):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + cmd, check=True)


FOOT = json.load(open(f"{R}/project/footage.json")) if os.path.exists(f"{R}/project/footage.json") else {}
BLENDER = f"{R}/renders/clips_blender"


def label_png(name, role, path):
    """lower-third name tag: red bar, bold lowercase name, smaller role line, soft dark backing"""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 54)
    fr = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 32)
    w = max(fb.getbbox(name)[2], fr.getbbox(role)[2]) + 80
    im = Image.new("RGBA", (w + 60, 210), (0, 0, 0, 0))
    back = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(back).rounded_rectangle((20, 30, w + 30, 180), 10, fill=(0, 0, 0, 150))
    im.alpha_composite(back.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rectangle((30, 48, 40, 162), fill=(226, 36, 40, 255))
    d.text((62, 42), name, font=fb, fill=(255, 255, 255, 255))
    d.text((64, 114), role, font=fr, fill=(235, 235, 235, 255))
    im.save(path)


def name_label(p, label, nf):
    """overlay a sliding name tag on a footage piece (shown from 0.3 s, for up to 3 s)"""
    png = p.replace(".mp4", "_lbl.png")
    label_png(label[0], label[1], png)
    out = p.replace(".mp4", "_l.mp4")
    t0, t1 = 0.3, min(nf / FPS - 0.25, 3.3)
    run(["-i", p, "-loop", "1", "-i", png, "-filter_complex",
         f"[1:v]format=rgba,fade=in:st={t0}:d=0.25:alpha=1,fade=out:st={t1 - 0.25}:d=0.25:alpha=1[l];"
         f"[0:v][l]overlay=x='60-max(0,(1-(t-{t0})/0.25))*60':y=H-h-80:shortest=1",
         "-frames:v", str(nf)] + ENC + [out])
    return out


def footage_clip(n):
    """Build shot n from real-footage pieces (project/footage.json); the last piece fills the rest."""
    N = frames(n)
    out = f"{CLIPS}/{n:03d}.mp4"
    tmp = f"{R}/renders/_ff"
    os.makedirs(tmp, exist_ok=True)
    pieces, used = [], 0
    for i, pc in enumerate(FOOT[str(n)]):
        last = i == len(FOOT[str(n)]) - 1
        nf = N - used if last else round(pc["len"] * FPS)
        src = f"{BLENDER}/{n:03d}.mp4" if pc["src"] == "blender" else f"{R}/{pc['src']}"
        p = f"{tmp}/{n:03d}_{i}.mp4"
        if pc.get("still"):  # freeze one frame of the source and push in slowly
            png = f"{tmp}/{n:03d}_{i}.png"
            run(["-ss", str(pc.get("start", 0)), "-i", src, "-frames:v", "1", png])
            run(["-loop", "1", "-i", png, "-vf",
                 "scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,"
                 f"zoompan=z='1+0.10*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s=1920x1080:fps={FPS}",
                 "-frames:v", str(nf)] + ENC + [p])
        else:
            pre = f"crop={pc['crop']}," if pc.get("crop") else ""  # e.g. cut pillarbox bars out of 4:3 archive video
            run(["-ss", str(pc.get("start", 0)), "-i", src, "-vf",
                 f"{pre}fps={FPS},scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,"
                 f"tpad=stop_mode=clone:stop_duration=10", "-frames:v", str(nf), "-an"] + ENC + [p])
        if pc.get("label"):
            p = name_label(p, pc["label"], nf)
        pieces.append(p)
        used += nf
    lst = f"{tmp}/{n:03d}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in pieces))
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    return out


def clip(n):
    os.makedirs(CLIPS, exist_ok=True)
    N = frames(n)
    out = f"{CLIPS}/{n:03d}.mp4"
    still = f"{SHOTS}/{n:03d}.png"
    seq = f"{SHOTS}/{n:03d}"
    if os.path.isdir(seq):
        files = sorted(f for f in os.listdir(seq) if f.endswith(".png"))
        step = max(1, round(N / len(files)))  # previews render every 3rd frame
        run(["-framerate", str(FPS / step), "-pattern_type", "glob", "-i", f"{seq}/*.png",
             "-vf", f"scale=1920:1080:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration=10",
             "-frames:v", str(N)] + ENC + [out])
    elif os.path.exists(still):
        z = 0.08
        run(["-loop", "1", "-i", still, "-vf",
             f"scale=3840:2160:flags=lanczos,zoompan=z='1+{z}*on/{N}':x='iw/2-(iw/zoom/2)':"
             f"y='ih/2-(ih/zoom/2)':d={N}:s=1920x1080:fps={FPS}", "-frames:v", str(N)] + ENC + [out])
    else:
        # placeholder: black card so the cut still lines up
        run(["-f", "lavfi", "-i", f"color=c=black:s=1920x1080:r={FPS}", "-frames:v", str(N)] + ENC + [out])
    return out


def voice(first, last, out):
    """Voiceover for shots first..last, with each shot's pause inserted after its line."""
    tmp = f"{R}/renders/_vo"
    os.makedirs(tmp, exist_ok=True)
    full = f"{tmp}/full.wav"
    if not os.path.exists(full):
        run(["-i", VO[0], "-i", VO[1], "-filter_complex", "[0:a][1:a]concat=n=2:v=0:a=1",
             "-ar", "48000", "-ac", "2", full])
    parts = []
    for n in range(first, last + 1):
        o = TL[n]
        nfr = frames(n)
        length = nfr / FPS  # exact clip length, so audio matches video frame for frame
        p = f"{tmp}/{n:03d}.wav"
        run(["-ss", str(o["a0"]), "-to", str(o["a1"]), "-i", full,
             "-af", f"apad=whole_dur={length:.4f},atrim=0:{length:.4f}", p])
        parts.append(p)
    lst = f"{tmp}/list.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "pcm_s16le", out])
    return out


def cut(first, last):
    clips = [clip(n) if not os.path.exists(f"{CLIPS}/{n:03d}.mp4") else f"{CLIPS}/{n:03d}.mp4"
             for n in range(first, last + 1)]
    lst = f"{R}/renders/_clips.txt"
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    vo = voice(first, last, f"{R}/renders/_vo/cut.wav")
    out = f"{R}/renders/cut_{first:03d}-{last:03d}.mp4"
    run(["-f", "concat", "-safe", "0", "-i", lst, "-i", vo, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=7",
         "-shortest", out])
    print(out)


def foot():
    """Rebuild every shot listed in project/footage.json; the Blender clip is kept in renders/clips_blender."""
    import shutil
    os.makedirs(BLENDER, exist_ok=True)
    for k in FOOT:
        if not k.isdigit():
            continue
        n = int(k)
        c, b = f"{CLIPS}/{n:03d}.mp4", f"{BLENDER}/{n:03d}.mp4"
        if os.path.exists(c) and not os.path.exists(b):
            shutil.copy(c, b)
        print(footage_clip(n))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "foot":
        foot()
        sys.exit()
    if cmd == "clip":
        for a in sys.argv[2:]:
            print(clip(int(a)))
    elif cmd == "cut":
        cut(int(sys.argv[2]), int(sys.argv[3]))
