"""Style test: man next to a small green $0 block and a huge crimson $340M tower."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import lib  # noqa: E402

lib.reset("white", samples=int(os.environ.get("SAMPLES", 48)),
          res=(int(os.environ.get("W", 1920)), int(os.environ.get("H", 1080))))
lib.floor("white")
lib.key_light(energy=1400, loc=(-5, -6, 9), size=5)
lib.key_light(energy=300, loc=(6, -4, 4), size=8)

J = lib.scale_man(loc=(-1.0, 0, 0), rot_z=0.35)
lib.pose(J, shoulder_L=(0, -8, 0), shoulder_R=(-20, 8, 0), elbow_R=(-60, 0, 0),
         head=(-12, 0, 0))
small = lib.block("Small", 0.45, 0.45, 0.45, loc=(-0.25, -0.3, 0), color=lib.GREEN)
tower = lib.block("Tower", 1.6, 1.6, 5.2, loc=(1.6, 0.8, 0), color=lib.CRIMSON, bevel=0.06)
tower.scale = (1, 1, 1)

cam = lib.camera(loc=(0.6, -14.0, 2.2), target=(0.6, 0, 2.6), lens=35)
lib.label("$0", (-0.25, -0.3, 0.75), size=0.28, face=cam)
lib.label("$340M", (1.6, 0.8, 5.75), size=0.75, color=lib.LABEL_RED, face=cam)

out = os.path.join(lib.ROOT, "renders", "test_style.png")
lib.render_still(out)
lib.save_blend(os.path.join(lib.ROOT, "blender", "blend", "test_style.blend"))
