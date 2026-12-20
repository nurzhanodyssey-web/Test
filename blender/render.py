"""Render one shot by number:  python3 blender/render.py 8 [--preview]

Each segment module (blender/segments/segNN.py) defines SHOTS = {n: build_fn}.
build_fn(dur_seconds) sets up the scene and returns "still" or "anim".
Stills go to renders/shots/NNN.png (motion is added in the edit with a slow push-in);
animations go to renders/shots/NNN/0001.png ...
"""
import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "segments"))
import lib  # noqa: E402

SEGMENTS = ["seg01", "seg02", "seg03", "seg04", "seg05", "seg06", "seg07", "seg08", "seg09", "seg10", "seg11", "seg12", "seg13"]


def find(n):
    for name in SEGMENTS:
        mod = importlib.import_module(name)
        if n in mod.SHOTS:
            return mod.SHOTS[n]
    raise SystemExit(f"shot {n} not built yet")


def main():
    n = int(sys.argv[1])
    preview = "--preview" in sys.argv
    tl = {o["n"]: o for o in json.load(open(os.path.join(lib.ROOT, "project", "timeline.json")))}
    dur = tl[n]["dur"]
    os.environ["PREVIEW"] = "1" if preview else ""
    kind = find(n)(dur)
    if os.environ.get("DRY"):
        print(f"shot {n}: {kind} OK")
        return
    sc = lib.bpy.context.scene
    if preview:
        sc.render.resolution_percentage = 50
        sc.cycles.samples = 12
    elif kind == "anim":
        sc.render.resolution_percentage = 67   # 1280x720, upscaled in the edit
        sc.cycles.samples = int(os.environ.get("ANIM_SPP", 16))  # 8 + denoise for the heavy dressed sets
        sc.render.use_persistent_data = True  # keep the scene between frames: no re-sync per frame
    out = os.path.join(lib.ROOT, "renders", "shots")
    if kind == "still":
        lib.render_still(os.path.join(out, f"{n:03d}.png"))
    else:
        frames = max(1, round(dur * sc.render.fps))
        if preview:
            sc.frame_step = 3
        sc.render.use_overwrite = False  # resume: frames left by an interrupted run are kept
        lib.render_anim(os.path.join(out, f"{n:03d}", ""), 1, frames)
        d = os.path.join(out, f"{n:03d}")
        from PIL import Image
        for f in sorted(os.listdir(d)):
            if Image.open(os.path.join(d, f)).mode == "RGBA":  # raw render, not finished yet
                lib.finish(os.path.join(d, f), sc.get("bg", "white"))


if __name__ == "__main__":
    main()
