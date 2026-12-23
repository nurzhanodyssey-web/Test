"""Delivery copies of the finished film.
  python3 v3/deliver3.py pass1        analysis for the 1080p copy (runs a few minutes)
  python3 v3/deliver3.py pass2        renders3/out/video3_1080p.mp4, at most MIB mebibytes
  python3 v3/deliver3.py 720          renders3/out/video3_720p.mp4
Each part can run in the background; progress is in renders3/out/<part>.log"""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json, os, subprocess, sys
R = f"/home/user/Test/{REN}/"
SRC, OUT = R + "final.mp4", R + "out/"
MIB = 385
os.makedirs(OUT, exist_ok=True)


def run(cmd, log):
    with open(OUT + log + ".log", "w") as f:
        r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-stats", "-i", SRC] + cmd, stderr=f, stdin=subprocess.DEVNULL)
    if r.returncode:
        sys.exit(open(OUT + log + ".log").read()[-600:])


def length():
    p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", SRC], capture_output=True, text=True)
    return float(json.loads(p.stdout)["format"]["duration"])


# the clips are written with ffmpeg's default BT.601 matrix, players and YouTube read HD as BT.709: convert, or the greens turn dull
FIX = "colorspace=ispace=smpte170m:iprimaries=bt709:itrc=bt709:irange=tv:space=bt709:primaries=bt709:trc=bt709:range=tv:format=yuv420p"
AUD = ["-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
COL = ["-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709"]
what = sys.argv[1]
if what in ("pass1", "pass2"):
    kb = int(MIB * 8388.608 / length() - 256 - 12)                       # video kbit/s that fits
    v = ["-vf", FIX, "-c:v", "libx264", "-preset", "slow" if what == "pass1" else "medium", "-b:v", f"{kb}k", "-maxrate", f"{int(kb * 2.2)}k", "-bufsize", f"{kb * 3}k", "-profile:v", "high", "-g", "48",
         "-passlogfile", OUT + "x264"] + COL
    if what == "pass1":
        run(["-map", "0:v"] + v + ["-pass", "1", "-an", "-f", "null", "/dev/null"], "pass1")
    else:
        run(["-map", "0:v", "-map", "0:a"] + v + ["-pass", "2"] + AUD + ["-movflags", "+faststart", OUT + f"video{VID}_1080p.tmp.mp4"], "pass2")
        os.replace(OUT + f"video{VID}_1080p.tmp.mp4", OUT + f"video{VID}_1080p.mp4")
    print(what, kb, "kbit/s")
elif what == "720":
    run(["-map", "0:v", "-map", "0:a", "-vf", "scale=1280:720:flags=lanczos," + FIX, "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "4M", "-bufsize", "8M",
         "-profile:v", "high"] + COL + AUD + ["-b:a", "192k", "-movflags", "+faststart", OUT + f"video{VID}_720p.tmp.mp4"], "720")
    os.replace(OUT + f"video{VID}_720p.tmp.mp4", OUT + f"video{VID}_720p.mp4")
    print("720 ok")
