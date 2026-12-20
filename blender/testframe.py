"""Quick look at one frame of a shot:  python3 blender/testframe.py N [frac=0.5] [out.png]
Builds the shot, renders one frame at 40% size with few samples (no edit, no finish)."""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "segments"))
import lib  # noqa: E402
import render as RD  # noqa: E402
n = int(sys.argv[1]); frac = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
out = sys.argv[3] if len(sys.argv) > 3 else f"/tmp/tf_{n}.png"
tl = {o["n"]: o for o in json.load(open(os.path.join(lib.ROOT, "project", "timeline.json")))}
kind = RD.find(n)(tl[n]["dur"])
sc = lib.bpy.context.scene
sc.render.resolution_percentage = 40
sc.cycles.samples = 8
N = max(1, round(tl[n]["dur"] * sc.render.fps))
sc.frame_set(max(1, int(N * frac)))
sc.render.filepath = out
lib.bpy.ops.render.render(write_still=True)
print("ok", kind, out)
