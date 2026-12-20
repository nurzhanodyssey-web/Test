"""Max portrait renders (transparent background) for the YouTube avatar and banner.
  python3 blender/channel_art.py  -> renders/channel/max_bust.png, max_full.png"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib  # noqa: E402
import hero  # noqa: E402

OUT = os.path.join(lib.ROOT, "renders", "channel")
os.makedirs(OUT, exist_ok=True)


def scene(full):
    lib.reset("white", res=(1600, 1600) if not full else (1400, 2000), samples=int(os.environ.get("SPP", 96)))
    sc = lib.bpy.context.scene
    sc.render.film_transparent = True
    J = hero.create(rot_z=math.radians(-12))
    hero.expression(J, os.environ.get("EXPR", "smile"))
    hero.pose(J, head=(-6, 0, -8))
    lib.key_light(900, loc=(-3, -5, 6), size=5)
    f = lib.key_light(300, loc=(4, -4, 3), size=4)
    rim = lib.key_light(600, loc=(1.5, 4, 4), size=2)
    if full:
        lib.camera((0, -4.6, 1.0), (0, 0, 0.92), lens=50)
    else:
        lib.camera((0, -2.6, 1.75), (0, 0, 1.6), lens=70)
    sc.render.filepath = os.path.join(OUT, "max_full.png" if full else "max_bust.png")
    sc.render.image_settings.color_mode = "RGBA"
    lib.bpy.ops.render.render(write_still=True)


scene(False)
scene(True)
print("ok")
