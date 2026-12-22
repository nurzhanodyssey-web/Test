"""Second pass of a shot: python3 v3/weave3.py <shot_id>
renders3/b/<id>.mp4 has true frames at 1, 3, 5, ... and rebuilt ones between them; <id>__e.mp4 is the same shot one frame later, so its
frames 1, 3, 5, ... are the true frames 2, 4, 6, ... Woven together every frame of the clip is a rendered one."""
import os
import subprocess
import sys

import numpy as np

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(R, "renders3", "b")
W, H = 1920, 1080
SZ = W * H * 3 // 2


def frames(p):
    q = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    while True:
        b = q.stdout.read(SZ)
        if len(b) < SZ:
            break
        yield b
    q.wait()


def lum(b):
    return np.frombuffer(b, np.uint8, W * H).reshape(H, W)[::4, ::4].astype(np.float32)


def main():
    sid = sys.argv[1]
    old, new = f"{B}/{sid}.mp4", f"{B}/{sid}__e.mp4"
    # the same picture from both passes: a large difference means that the scene was changed after the first pass
    d, last = [], None
    for k, (a, b) in enumerate(zip(frames(old), frames(new))):
        if k % 2 == 0 and last is not None:
            d.append(float(np.abs(lum(a) - lum(last)).mean()))
        last = b
    dif = float(np.median(d))
    tmp = f"{old}.tmp.mp4"
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                          "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    n, last = 0, None
    for k, (a, b) in enumerate(zip(frames(old), frames(new))):
        if dif > 5.0:
            e.stdin.write(b if last is None else last)                      # only the new pass (it is one frame late)
        else:
            e.stdin.write(a if k % 2 == 0 else last)
        last = b
        n += 1
    e.stdin.close()
    e.wait()
    os.replace(tmp, old)
    print(f"woven {sid} {n} frames, difference of the passes {dif:.2f}" + (" -> NEW PASS ONLY" if dif > 5.0 else ""), flush=True)


if __name__ == "__main__":
    main()
