"""Pictures for the channel (path traced, transparent background):  python3 brand/render.py face|peek|banner out.png [spp] [percent]
face = the hero close up for the avatar; peek = he looks out from behind a red button (video watermark); banner = the words that climb the green steps."""
import math
import os
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["VID"] = "5"
sys.path[:0] = [f"{R}/v5/scenes", f"{R}/v5", f"{R}/v4", f"{R}/v3"]
import kit3  # noqa: E402

kit3.SHOT = {"id": "brand", "n": 8, "words": []}
from k5 import *  # noqa: E402,F401,F403
from pr4 import Doll  # noqa: E402

what, out = sys.argv[1], os.path.abspath(sys.argv[2])
SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 24
PCT = int(sys.argv[4]) if len(sys.argv) > 4 else 50
bpy = kit3.bpy
ANTON = f"{R}/assets/fonts/Anton.ttf"
GRN = (0.30, 0.90, 0.32)


def setup(w, h):
    sc = kit3.reset(8, SPP)
    c = sc.cycles
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 10, 4, 5, 8, 12
    c.sample_clamp_indirect, c.blur_glossy = 6.0, 0.3
    c.denoising_quality, c.denoising_prefilter = "HIGH", "ACCURATE"
    c.use_adaptive_sampling, c.adaptive_threshold = True, 0.02
    sc.render.threads_mode, sc.render.threads = "FIXED", int(os.environ.get("THREADS", 2))
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, PCT
    sc.render.film_transparent = True
    im = sc.render.image_settings
    im.file_format, im.color_mode, im.color_depth = "PNG", "RGBA", "16"
    return sc


def ourhero(name="Hero", smile=0.9, big=1.0, lens=None, fingers=0.3, hood=False):
    """the man of the videos; big = size of the glasses; lens = picture that is mirrored in them"""
    P = Doll(name, "m", 1.0, dict(smile=smile), outfit="hero", glasses="round", hair_style="fluffy", hair=(0.20, 0.115, 0.07), fingers=fingers)
    _, _, eL, _ = P._head()
    if hood:
        P.O["hood"] = P.O["top"][1]
        P._hood()
        o = [x for x in bpy.data.objects if x.type == "MESH" and any(m.material and m.material.name == name + "_hood" for m in x.material_slots)][0]
        c = Vector((0, sum(v.co.y for v in o.data.vertices) / len(o.data.vertices), eL[2]))
        for v in o.data.vertices:
            v.co = c + (v.co - c) * hood
    G_ = [o for o in bpy.data.objects if o.type == "MESH" and any(s.material and s.material.name in (name + "_glass", name + "_lens") for s in o.material_slots)]
    for o in G_:
        y0 = min(v.co.y for v in o.data.vertices)
        for v in o.data.vertices:                                            # the arms run back to the ears as before, only the front grows
            t = min(1.0, max(0.0, (v.co.y - y0 - 0.006) / 0.035)) if "_glass" in o.data.materials[0].name else 0.0
            k = big + (0.97 - big) * t
            v.co.x *= k
            v.co.z = eL[2] - 0.002 + (v.co.z - eL[2] + 0.002) * (big + (1 - big) * t)
            v.co.y -= 0.006 * (big > 1.05) * (1 - t)
    if lens:
        m = bpy.data.materials[name + "_lens"]
        nt = m.node_tree
        nt.nodes.clear()
        N = lambda k: nt.nodes.new("ShaderNode" + k)  # noqa: E731
        o, mx, em, gl, tc, im = N("OutputMaterial"), N("MixShader"), N("Emission"), N("BsdfGlossy"), N("TexCoord"), N("TexImage")
        im.image = bpy.data.images.load(lens)
        im.extension = "EXTEND"
        sp, co = N("SeparateXYZ"), N("CombineXYZ")
        nt.links.new(tc.outputs["Generated"], sp.inputs[0])
        nt.links.new(sp.outputs[0], co.inputs[0])
        nt.links.new(sp.outputs[2], co.inputs[1])
        nt.links.new(co.outputs[0], im.inputs[0])
        nt.links.new(im.outputs[0], em.inputs[0])
        em.inputs[1].default_value = 1.0
        gl.inputs["Roughness"].default_value = 0.08
        mx.inputs[0].default_value = 0.02
        nt.links.new(em.outputs[0], mx.inputs[1])
        nt.links.new(gl.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], o.inputs[0])
    return P


def lamps(L, tgt):
    for loc, e, s, c in L:
        light("AREA", loc, e, s, c, tgt)


def camera(loc, tgt, lens, wide=True):
    kit3.cam([(1, loc, tgt)], lens, drift=0.0, sway=0.0)
    c = bpy.context.scene.camera
    c.data.sensor_fit = "HORIZONTAL" if wide else "VERTICAL"
    c.data.sensor_width = c.data.sensor_height = 36
    return c


def face():
    setup(1600, 1600)
    world((0.5, 0.6, 0.8), (0.5, 0.6, 0.8), 0.32, (0.75, 0.82, 1.0))
    P = ourhero(smile=0.85, big=1.38, lens=f"{R}/brand/src/lens.png", hood=1.16 if "hood" in sys.argv else False)
    P.mocap("77_02", 1, 6, start=5.0, face=9, at=(0, 0), inplace=True, look=lambda f: ((-0.05, -5, 1.50), 1.0))
    lamps([((-1.5, -2.2, 2.7), 62, 1.1, (1.0, 0.95, 0.88)), ((1.9, -1.4, 1.7), 13, 1.4, (0.75, 0.85, 1.0)), ((0.05, -3.2, 1.75), 26, 0.9, (1.0, 0.97, 0.93)), ((1.5, 1.3, 2.3), 95, 0.7, (0.35, 1.0, 0.45)), ((-1.6, 1.4, 2.2), 80, 0.7, (0.55, 0.65, 1.0))], (0, 0, 1.55))
    camera((0.035, -2.35, 1.580), (0.035, 0, 1.613), 170)


def peek():
    setup(1200, 1200)
    world((0.5, 0.6, 0.8), (0.5, 0.6, 0.8), 0.5, (0.85, 0.9, 1.0))
    P = ourhero(big=1.34, lens=f"{R}/brand/src/lens.png", fingers=0.75, hood=1.16)
    zt, yb = 1.485, -0.30                                                    # top edge and place of the button
    hd = lambda s: (lambda f: ((s * 0.165, yb + 0.055, zt - 0.055), 1.0, (0, -0.25, 1.0), (0, -1.0, -0.2)))  # noqa: E731
    P.mocap("77_02", 1, 6, start=5.0, face=0, at=(0, 0.02), inplace=True, look=lambda f: ((0, -5, 1.55), 1.0), ik={"R": hd(-1), "L": hd(1)})
    red = M("BtnR", (0.93, 0.04, 0.05), 0.30, coat=0.5)
    box((0.46, 0.05, 0.150), (0, yb, zt - 0.075), red, 0.024, seg=8)
    text("SUBSCRIBE", (0, yb - 0.0262, zt - 0.119), 0.178, M("BtnW", (1, 1, 1), 0.4), (90, 0, 0), ANTON, ext=0.001, spacing=1.0)
    h = box((3, 0.002, 2), (0, yb + 0.02, zt - 0.008 - 1.0), M("Hold", (0, 0, 0)), 0)
    h.is_holdout = True
    lamps([((-1.5, -2.4, 2.6), 60, 1.2, (1.0, 0.96, 0.90)), ((1.8, -1.8, 1.8), 22, 1.4, (0.85, 0.9, 1.0)), ((0.2, 1.4, 2.6), 60, 0.8, (0.8, 0.9, 1.0))], (0, 0, 1.55))
    camera((0.0, -2.6, 1.57), (0.0, 0, 1.570), 165)


WHITE = (0.95, 0.95, 0.97)
WORDS = [("EVERY", 0.70, WHITE), ("STEP", 0.90, WHITE), ("GETS", 1.12, WHITE), ("CRAZIER", 1.56, (1.0, 0.76, 0.02))]
BASE = [-1.52, -1.16, -0.72, -0.24]
TOPIC = [("HEISTS", 0.52), ("LUCK", 0.62), ("LIES", 0.80), ("BILLION-DOLLAR\nMISTAKES", 0.80)]


def step(x0, x1, z, name="", size=0.5, y0=-1.0, y1=1.6):
    m = flat_mat("GreenB", GRN, 0.42, 0.3)
    box((x1 - x0 - 0.02, y1 - y0, 12), ((x0 + x1) / 2, (y0 + y1) / 2, z - 6), m, 0.035, name="Step", seg=4)
    if name:
        text(name, ((x0 + x1) / 2, y0 - 0.012, z - 2.1 - size), size, flat_mat("InkB", (0.02, 0.16, 0.05), 0.6), (90, 0, 0), ANTON, ext=0.004)


def word(s, cap, col, z, x):
    """thick letters with a bevel, standing on their step; returns the right edge"""
    side = tuple(c * 0.55 for c in col) if col[2] < 0.5 else (0.62, 0.70, 0.86)
    t = text(s, (x, 0, z), 1.0, M("W" + s, col, 0.32, coat=0.4), (90, 0, 0), ANTON, "LEFT", 0.16, spacing=1.04)
    t.data.materials.append(M("S" + s, side, 0.4))
    t.data.bevel_depth, t.data.bevel_resolution = 0.012, 3
    bpy.context.view_layer.update()
    b = [Vector(v) for v in t.bound_box]
    k = cap / (max(v.y for v in b) - 0.0)
    t.scale = (k, k, 0.42 / 0.172 * 0.5)
    t.location.x = x - min(v.x for v in b) * k
    return x + (max(v.x for v in b) - min(v.x for v in b)) * k


def banner():
    setup(2560, 1440)
    world((0.10, 0.12, 0.30), (0.2, 0.2, 0.4), 0.42, (0.70, 0.78, 1.0))
    x, gap = -6.16, 0.18
    E = []
    for (s, cap, col), z, tp in zip(WORDS, BASE, TOPIC):
        x1 = word(s, cap, col, z, x + gap / 2)
        step(x, x1 + gap / 2, z, *tp)
        E.append((x, x1 + gap / 2))
        x = x1 + gap / 2
    a, b = E[-1]
    text("TRUE STORIES THAT SOUND FAKE", ((a + b) / 2, -1.013, -0.24 - 1.16), 0.50, M("Tag", (1, 1, 1), 0.5), (90, 0, 0), ANTON, ext=0.004, spacing=1.03)
    print("EDGES", E)
    if "words" not in sys.argv:
        import fig5  # noqa: F401
        L = E[0][0]
        for i, (w, z, nm, sz) in enumerate(((1.9, -1.72, "$6M\nTOILET", 0.5), (2.2, -1.80, "$70M\nIN CASH", 0.5), (2.2, -1.95, "", 0.5))):
            step(L - w, L, z, nm, sz)
            e = empty((L - w / 2, 0.1, z), f"It{i}")
            left(i, e)
            greencash()
            L -= w
        r = E[-1][1]
        for i, (w, z, nm, sz) in enumerate(((2.1, 0.0, "SOLD\nTWICE", 0.55), (2.2, 0.22, "???", 0.9), (2.4, 0.5, "", 0.5))):
            step(r, r + w, z, nm, sz)
            e = empty((r + w / 2, 0.1, z), f"Rt{i}")
            right(i, e)
            r += w
        P = ourhero(big=1.18, fingers=0.75)
        k = 1.28
        P.mocap("09_01", 1, 6, start=float(os.environ.get("RUN", 0.55)), face=66, at=(0, 0), inplace=True, look=lambda f: ((3.5, -6, 1.2), 0.8))
        q = empty((float(os.environ.get("HX", -4.80)), 0.0, float(os.environ.get("HZ", BASE[0] + 0.70))), "HeroAt")
        q.scale = (k,) * 3
        P.ob.parent = q
    lamps([((-6, -12, 9), 1500, 5, (1.0, 0.94, 0.86)), ((9, -9, 5), 800, 5, (0.72, 0.62, 1.0)), ((0, 7, 8), 1500, 6, (0.55, 0.75, 1.0)), ((11, 4, 7), 900, 3, (1.0, 0.75, 0.35))], (0, 0, 0))
    camera((0.0, -26, 2.6), (0.0, 0, 0.0), 44)


def greencash():
    """the notes are nearly white in the bright light of the ladder: multiply them with green"""
    for m in bpy.data.materials:
        if m.name.startswith(("Bundle", "Note", "Cash")) and m.use_nodes and not m.get("tint"):
            nt = m.node_tree
            for b in [n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"]:
                q = b.inputs["Base Color"]
                mx = nt.nodes.new("ShaderNodeMix")
                mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
                mx.inputs[0].default_value = 1.0
                mx.inputs[6].default_value = q.default_value
                if q.links:
                    nt.links.new(q.links[0].from_socket, mx.inputs[6])
                mx.inputs[7].default_value = (0.30, 0.62, 0.30, 1)
                nt.links.new(mx.outputs[2], q)
            m["tint"] = 1


def left(i, e):
    from lad import item
    if i == 0:
        item("toilet", e)
    else:
        item("cash" if i == 1 else "dia", e)


def right(i, e):
    if i == 0:
        eiffel((0, 0.1, 0), 1.98, e)
    elif i == 1:
        o, _ = cloth5((0, 0, 0), 0.72)
        o.parent = e
    else:
        eiffel((0, 0.1, 0), 1.98, e)


if __name__ == "__main__":
    dict(face=face, peek=peek, banner=banner)[what]()
    sc = bpy.context.scene
    sc.frame_set(3)
    sc.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print("saved", out)
