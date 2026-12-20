"""Render one 3D shot of video 2:  python3 v2/r3d.py <shot_id> [--still F] [--preview]
Frames -> renders2/f/<id>/####.png (resumable), then encoded to renders2/b/<id>.mp4 (1920x1080, 24 fps)."""
import glob
import importlib
import json
import os
import subprocess
import sys

V2 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V2)
sys.path.insert(0, V2)
sys.path.insert(0, os.path.join(V2, "scenes"))
import kit  # noqa: E402


def find(sid):
    for f in sorted(glob.glob(os.path.join(V2, "scenes", "[st]_*.py"))):
        mod = importlib.import_module(os.path.basename(f)[:-3])
        if sid in mod.SCENES:
            return mod.SCENES[sid]
    return None


def main():
    sid = sys.argv[1]
    tl = {s["id"]: s for s in json.load(open(os.path.join(R, "project2", "timeline.json")))}
    N = max(2, round(tl[sid]["dur"] * 24))
    build = find(sid)
    if build is None:
        raise SystemExit(f"no scene for {sid}")
    build(N)
    sc = kit.bpy.context.scene
    sc.frame_end = N
    sc.render.resolution_percentage = int(os.environ.get("PCT", 67))
    sc.cycles.samples = int(os.environ.get("SPP", 4))
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    if "--still" in sys.argv:
        f = int(sys.argv[sys.argv.index("--still") + 1])
        sc.frame_set(f)
        sc.render.filepath = os.path.join(R, "renders2", "test", f"{sid}_{f}.png")
        kit.bpy.ops.render.render(write_still=True)
        return
    out = os.path.join(R, "renders2", "f", sid, "")
    os.makedirs(out, exist_ok=True)
    sc.render.use_overwrite = False
    sc.render.filepath = out
    sc.frame_start = 1
    kit.bpy.ops.render.render(animation=True)
    os.makedirs(os.path.join(R, "renders2", "b"), exist_ok=True)
    mp4 = os.path.join(R, "renders2", "b", f"{sid}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", out + "%04d.png",
                    "-vf", "scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    "-pix_fmt", "yuv420p", mp4], check=True)
    subprocess.run(["rm", "-rf", out])
    print("done", sid)


if __name__ == "__main__":
    main()
