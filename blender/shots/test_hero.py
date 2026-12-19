"""Character sheet: full body + face close-ups with expressions."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import lib  # noqa: E402
import hero  # noqa: E402

MODE = os.environ.get("MODE", "body")
EXPR = os.environ.get("EXPR", "smile")
lib.reset("white", samples=int(os.environ.get("SAMPLES", 64)),
          res=(int(os.environ.get("W", 1920)), int(os.environ.get("H", 1080))))
lib.floor("white")
lib.key_light(energy=800, loc=(-4, -6, 7), size=5)
lib.key_light(energy=220, loc=(5, -5, 3), size=8)
lib.key_light(energy=600, loc=(2, 6, 5), size=4)  # rim

J = hero.create(loc=(0, 0, 0), rot_z=math.radians(15))
hero.expression(J, EXPR)
if EXPR == "shock":
    hero.pose(J, shoulder_L=(-30, -30, 0), elbow_L=(-110, 0, 0), shoulder_R=(-30, 30, 0), elbow_R=(-110, 0, 0))
elif EXPR == "grin":
    hero.pose(J, shoulder_R=(0, 150, 0), elbow_R=(0, 0, 0))

if MODE == "body":
    lib.camera(loc=(0.4, -5.2, 1.3), target=(0, 0, 0.95), lens=50)
else:
    lib.camera(loc=(0.15, -1.6, 1.55), target=(0, 0, 1.5), lens=75)
lib.render_still(os.path.join(lib.ROOT, "renders", f"hero_{MODE}_{EXPR}.png"))
