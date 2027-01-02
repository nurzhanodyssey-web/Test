"""Puts the hook together: frames -> glow, a little contrast, soft vignette, flashes -> mp4 with the mix
  python3 v6/cut6.py [out.mp4] [frame folder] [step]      (step 2 = preview frames, each shown twice)"""
import os
import subprocess
import sys

import cv2
import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else f"{R}/project6/hook.mp4"
D = sys.argv[2] if len(sys.argv) > 2 else f"{R}/renders6/f"
ST = int(sys.argv[3]) if len(sys.argv) > 3 else 1
W, H = 1920, 1080
PARTS = (("s1", 300), ("s2", 150), ("s3", 120))
END = 595
CUT = 571                                                                      # first black frame
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
q = ((xx / W - 0.5) ** 2 * 1.0 + (yy / H - 0.5) ** 2 * 0.9)
VIG = (np.clip(q - 0.06, 0, None) ** 1.1 / 0.44 ** 1.1)[..., None].astype(np.float32)


def load(p):
    im = cv2.imread(p)
    if im is None:
        raise SystemExit(f"missing {p}")
    if im.shape[1] != W:
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    return im.astype(np.float32) / 255


def grade(x, g, part, f):
    small = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    dark = part == "s2" and f < 136
    th = 0.55 if dark else 0.93
    b = np.clip(small - th, 0, None) / (1 - th)
    glow = cv2.GaussianBlur(b, (0, 0), 5) * 0.55 + cv2.GaussianBlur(b, (0, 0), 22) * 0.75
    k = 0.42 if dark else 0.05
    if part == "s3" and f > 72:
        gold = np.clip(small[..., 2:3] * 1.0 - 0.99, 0, None) * 100 * (small[..., 0:1] < 0.97)
        u = np.clip((f - 72) / 30, 0, 1)
        glow = glow + cv2.GaussianBlur((gold * small).astype(np.float32), (0, 0), 16) * 2.2 * u * (1 + 2 * np.clip((f - 105) / 15, 0, 1))
        k = 0.10 + 0.25 * u
    glow = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
    x = 1 - (1 - np.clip(x, 0, 1)) * (1 - np.clip(glow * k, 0, 1))             # screen
    sh = x - cv2.GaussianBlur(x, (0, 0), 1.3)
    x = x + 0.45 * sh                                                          # crisper after the enlargement
    y = x.mean(2, keepdims=True)
    x = y + (x - y) * 1.10
    x = x + 0.10 * (x - 0.5) * (1 - np.abs(2 * np.clip(x, 0, 1) - 1))
    x = x * (1 - (0.28 if dark else 0.10) * VIG)
    return x


def white(g, part, f):
    """flashes: explosion of the atom, coming out of the zero, the light under the cloth"""
    w = 0.0
    if part == "s2":
        w = max(0.38 * np.exp(-(f - 91) / 2.2) if f >= 91 else 0, 0.35 * np.exp(-(f - 108) / 2.5) if f >= 108 else 0)
    if part == "s3":
        w = max(np.exp(-(f - 1) / 3.0), np.clip((f - 111) / 8.5, 0, 1) ** 1.8)
    return float(w)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wav = f"{R}/renders6/audio/mix.wav"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-af", "volume=2.6dB,alimiter=limit=0.86:attack=2:release=60:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "256k",
                          "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    rnd = np.random.default_rng(1)
    noise = [rnd.normal(0, 1, (H, W, 1)).astype(np.float32) * 0.006 for _ in range(5)]
    g = 0
    for part, n in PARTS:
        for f in range(1, n + 1):
            g += 1
            x = load(f"{D}/{part}/{(f - 1) // ST * ST + 1:04d}.png")
            x = grade(x, g, part, f)
            w = white(g, part, f)
            col = np.array([0.80, 0.93, 1.0] if part == "s3" and f > 100 else [1, 1, 1], np.float32)
            x = x * (1 - w) + col * w
            x = np.clip(x + noise[g % 5], 0, 1)
            p.stdin.write((x * 255 + 0.5).astype(np.uint8).tobytes())
    z = np.zeros((H, W, 3), np.uint8).tobytes()
    while g < END:
        g += 1
        p.stdin.write(z)
    p.stdin.close()
    p.wait()
    print(OUT, os.path.getsize(OUT) // 1024, "KB", g, "frames")


if __name__ == "__main__":
    main()
