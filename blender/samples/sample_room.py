"""Video 2 style sample: a lively character in a dressed room (the hard-drive toss).
  python3 blender/samples/sample_room.py [still|anim]   -> renders/samples/room.png | room/####.png"""
import math
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import lib  # noqa: E402
import hero  # noqa: E402
import props as P  # noqa: E402
import props3 as R  # noqa: E402

mode = sys.argv[1] if len(sys.argv) > 1 else "still"
N = 84  # 3.5 s
lib.reset("white", samples=16 if mode == "anim" else 48)
sc = lib.bpy.context.scene
bpy = lib.bpy

# ---------------------------------------------------------------- room
WALL = (0.93, 0.86, 0.74)
P.rbox("Floor", (12, 10, 0.1), (0, 1.5, -0.05), (0.55, 0.38, 0.25), bevel=0, rough=0.6)
for i in range(12):  # floor boards
    P.rbox(f"Board{i}", (0.02, 10, 0.005), (-5.5 + i, 1.5, 0.002), (0.42, 0.28, 0.18), bevel=0)
P.rbox("BackWall", (12, 0.2, 5), (0, 3.2, 2.5), WALL, bevel=0, rough=0.9)
P.rbox("SideWall", (0.2, 8, 5), (-4.2, 0, 2.5), (0.88, 0.8, 0.68), bevel=0, rough=0.9)
P.rbox("Skirting", (12, 0.06, 0.15), (0, 3.08, 0.075), (0.98, 0.98, 0.96), bevel=0.01)
# window with sky and a far hill
P.rbox("WinFrame", (1.9, 0.12, 1.5), (1.6, 3.12, 2.2), (0.98, 0.98, 0.97), bevel=0.02)
P.rbox("WinSky", (1.7, 0.05, 1.3), (1.6, 3.06, 2.2), (0.55, 0.75, 0.95), bevel=0, emission=1.2)
P.rbox("WinHill", (1.7, 0.04, 0.35), (1.6, 3.04, 1.7), (0.35, 0.6, 0.35), bevel=0, emission=0.8)
P.rbox("WinBarV", (0.05, 0.1, 1.3), (1.6, 3.03, 2.2), (0.98, 0.98, 0.97), bevel=0)
P.rbox("WinBarH", (1.7, 0.1, 0.05), (1.6, 3.03, 2.2), (0.98, 0.98, 0.97), bevel=0)
P.rbox("Sill", (2.1, 0.3, 0.06), (1.6, 3.0, 1.43), (0.98, 0.98, 0.97), bevel=0.01)
# poster + shelf with books + plant
P.rbox("Poster", (0.9, 0.04, 1.2), (-1.9, 3.08, 2.4), (0.12, 0.14, 0.22), bevel=0.005)
P.rbox("PosterCoin", (0.5, 0.03, 0.5), (-1.9, 3.05, 2.55), (1.0, 0.72, 0.1), bevel=0.2, emission=0.4)
P.screen_text("HODL", None, (-1.9, 3.04, 1.98), size=0.16, color=(1, 1, 1))
P.rbox("Shelf", (1.4, 0.3, 0.05), (-0.2, 3.0, 2.0), (0.45, 0.3, 0.2), bevel=0.01)
cols = [(0.8, 0.2, 0.2), (0.2, 0.4, 0.8), (0.9, 0.7, 0.2), (0.2, 0.6, 0.4), (0.6, 0.3, 0.6), (0.9, 0.5, 0.2)]
for i, c in enumerate(cols):
    P.rbox(f"Book{i}", (0.09, 0.22, 0.3 + 0.04 * (i % 3)), (-0.75 + i * 0.11, 2.98, 2.18 + 0.02 * (i % 3)), c, bevel=0.01)
R_ = 0.0
P.rbox("Pot", (0.22, 0.22, 0.22), (2.9, 2.6, 0.11), (0.85, 0.45, 0.3), bevel=0.05)
for k in range(5):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(2.9 + 0.12 * math.cos(k * 1.3), 2.6 + 0.08 * math.sin(k), 0.45 + 0.12 * k))
    bpy.context.object.data.materials.append(lib.material("Leaf", (0.25, 0.6, 0.3), rough=0.7))
    bpy.ops.object.shade_smooth()

# desk, monitor, lamp, mug, scattered drives
P.desk((-0.6, 1.6, 0), w=1.8, d=0.8, color=(0.62, 0.45, 0.3))
P.monitor((-0.6, 1.75, 0.78), w=0.7, h=0.42)
P.keyboard((-0.6, 1.4, 0.79))
P.rbox("LampBase", (0.18, 0.18, 0.04), (0.05, 1.8, 0.8), (0.15, 0.15, 0.17))
P.rbox("LampArm", (0.03, 0.03, 0.5), (0.05, 1.8, 1.05), (0.15, 0.15, 0.17))
P.rbox("LampHead", (0.2, 0.25, 0.12), (0.05, 1.68, 1.3), (1.0, 0.85, 0.5), emission=3.0, bevel=0.04)
P.rbox("Mug", (0.1, 0.1, 0.12), (-1.25, 1.45, 0.85), (0.95, 0.95, 0.95), bevel=0.04)
for i in range(3):
    P.rbox(f"Drive{i}", (0.16, 0.24, 0.04), (-1.15 + 0.08 * i, 1.75, 0.8 + 0.04 * i), (0.25, 0.27, 0.3), bevel=0.01)

# bin
bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.5, location=(1.35, 0.9, 0.25), vertices=32)
binm = bpy.context.object
binm.data.materials.append(lib.material("Bin", (0.3, 0.35, 0.4), rough=0.5))
sol = binm.modifiers.new("s", "SOLIDIFY")
sol.thickness = 0.02
bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.02, location=(1.35, 0.9, 0.42), vertices=32)
paper = bpy.context.object
paper.data.materials.append(lib.material("Paper", (0.95, 0.95, 0.92)))
# golden glow that rises from the bin when the drive lands
bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.01, location=(1.35, 0.9, 0.48), vertices=32)
glow = bpy.context.object
gm = lib.material("BinGlow", (1.0, 0.62, 0.08), emission=18.0)
glow.data.materials.append(gm)
for f, v in ((1, 0.0), (int(N * 0.62), 0.0), (int(N * 0.66), 1.25), (int(N * 0.72), 1.0)):
    glow.scale = (v, v, 1)
    glow.keyframe_insert("scale", frame=f)
bpy.ops.object.light_add(type="POINT", location=(1.35, 0.9, 0.75))
bl = bpy.context.object
bl.data.color = (1.0, 0.7, 0.25)
bl.data.shadow_soft_size = 0.3
for f, v in ((1, 0.0), (int(N * 0.62), 0.0), (int(N * 0.67), 260.0), (N, 160.0)):
    bl.data.energy = v
    bl.data.keyframe_insert("energy", frame=f)

# ---------------------------------------------------------------- character: big head, lively
J = hero.create(loc=(0.1, 0.9, 0), rot_z=math.radians(28), name="Howells", glasses=False)
J["head"].scale = (1.18, 1.18, 1.18)
hero.expression(J, "smile", frame=1)
hero.expression(J, "grin", frame=int(N * 0.3))
hero.expression(J, "shock", frame=int(N * 0.72))

t_wind, t_throw, t_follow = int(N * 0.22), int(N * 0.42), int(N * 0.55)
hero.key_pose(J, 1, head=(-4, 0, -8), chest=(0, 0, 0), shoulder_L=(-25, -10, 0), elbow_L=(-75, 0, 0),
              shoulder_R=(0, 8, 0), elbow_R=(-10, 0, 0))
hero.key_pose(J, t_wind, head=(-10, 0, -15), chest=(0, 0, -20), shoulder_L=(-155, -25, 0), elbow_L=(-55, 0, 0),
              shoulder_R=(-20, 25, 0), elbow_R=(-20, 0, 0))
hero.key_pose(J, t_throw, head=(8, 0, 25), chest=(5, 0, 25), shoulder_L=(-70, 10, 0), elbow_L=(-5, 0, 0),
              shoulder_R=(10, 20, 0), elbow_R=(-10, 0, 0))
hero.key_pose(J, t_follow, head=(6, 0, 35), chest=(8, 0, 28), shoulder_L=(-35, 15, 0), elbow_L=(-10, 0, 0))
hero.key_pose(J, int(N * 0.72), head=(-6, 0, 10), chest=(-2, 0, 10), shoulder_L=(-30, -15, 0), elbow_L=(-120, 0, 0),
              shoulder_R=(-30, 15, 0), elbow_R=(-120, 0, 0))
hero.key_pose(J, N, head=(-14, 8, 0), chest=(-5, 0, 5), shoulder_L=(-40, -15, 0), elbow_L=(-125, 0, 0),
              shoulder_R=(-40, 15, 0), elbow_R=(-125, 0, 0))
# breathing / bounce on the root
root = J["root"]
for f in range(1, N + 1, 6):
    root.location.z = 0.012 * math.sin(f / 6.0)
    root.keyframe_insert("location", frame=f)

# the drive: in the hand, then an arc into the bin
drv = P.rbox("TossDrive", (0.14, 0.2, 0.035), (0, 0, 0), (0.15, 0.16, 0.18), bevel=0.01)
P.rbox("TossLabel", (0.1, 0.12, 0.005), (0, 0, 0.02), (1.0, 0.75, 0.1), bevel=0, parent=drv, emission=0.6)
pts = [(1, (0.42, 0.62, 1.05)), (t_wind, (0.2, 1.05, 1.85)), (t_throw, (0.7, 0.6, 1.5)),
       (int(N * 0.52), (1.1, 0.8, 1.2)), (int(N * 0.62), (1.35, 0.9, 0.5))]
for f, p in pts:
    drv.location = p
    drv.rotation_euler = (f * 0.25, f * 0.1, 0)
    drv.keyframe_insert("location", frame=f)
    drv.keyframe_insert("rotation_euler", frame=f)
drv.scale = (1, 1, 1)
drv.keyframe_insert("scale", frame=int(N * 0.62))
drv.scale = (0, 0, 0)
drv.keyframe_insert("scale", frame=int(N * 0.63))

# ---------------------------------------------------------------- light + camera
lib.key_light(700, loc=(-3, -4, 5), size=5)
win = lib.key_light(500, loc=(1.6, 4.5, 2.5), size=2)
lamp = lib.key_light(120, loc=(0.05, 1.5, 1.3), size=0.3)
cam = lib.camera((0.9, -2.9, 1.55), (0.45, 1.2, 1.05), lens=32)
cam.keyframe_insert("location", frame=1)
cam.location = (0.75, -2.5, 1.5)
cam.keyframe_insert("location", frame=N)

out = os.path.join(lib.ROOT, "renders", "samples")
os.makedirs(out, exist_ok=True)
sc.frame_end = N
if mode == "anim":
    sc.render.resolution_percentage = 50
    lib.render_anim(os.path.join(out, "room", ""), 1, N)
else:
    sc.frame_set(int(N * 0.66))
    sc.render.resolution_percentage = 60
    sc.render.filepath = os.path.join(out, "room.png")
    bpy.ops.render.render(write_still=True)
print("ok")
