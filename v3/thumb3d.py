"""Pictures for the thumbnail of video 3, path traced like product photos:
  python3 v3/thumb3d.py toilet|gems|crown out.png [spp] [percent]"""
import math
import os
import random
import sys

V3 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, V3)
sys.path.insert(0, f"{V3}/scenes")
import kit3  # noqa: E402

kit3.SHOT = {"id": "thumb", "n": 4, "words": []}
from kit3 import *  # noqa: E402,F401,F403
from lad import *  # noqa: E402,F401,F403
from pr import *  # noqa: E402,F401,F403
from pr2 import *  # noqa: E402,F401,F403
import sprites  # noqa: E402

what, out = sys.argv[1], os.path.abspath(sys.argv[2])
SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 24
PCT = int(sys.argv[4]) if len(sys.argv) > 4 else 50
bpy = kit3.bpy
rnd = random.Random(7)


def real_gold(name="GoldR", rough=0.13):
    """gold with faint smudges and tiny scratches in the gloss, that is what makes metal look photographed"""
    m, nt, b = kit3.new_mat(name, rough, 0.5)
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Base Color"].default_value = (1.0, 0.62, 0.20, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 5.0, 9
    r = nt.nodes.new("ShaderNodeMapRange")
    r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = 0.35, 0.70, rough * 0.6, rough * 2.1
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs[0], r.inputs[0])
    nt.links.new(r.outputs[0], b.inputs["Roughness"])
    return m


def real_diamond(name="DiaR"):
    """three glasses with slightly different refraction for red, green and blue: colour fire"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    last = None
    for c, i in (((1, 0, 0, 1), 2.385), ((0, 1, 0, 1), 2.420), ((0, 0, 1, 1), 2.470)):
        g = nt.nodes.new("ShaderNodeBsdfGlass")
        g.inputs["Color"].default_value = c
        g.inputs["Roughness"].default_value = 0.0
        g.inputs["IOR"].default_value = i
        if last:
            a = nt.nodes.new("ShaderNodeAddShader")
            nt.links.new(last, a.inputs[0])
            nt.links.new(g.outputs[0], a.inputs[1])
            last = a.outputs[0]
        else:
            last = g.outputs[0]
    nt.links.new(last, o.inputs["Surface"])
    return m


def studio(cam=(0.010, 0.010, 0.013), base=0.05, white=5.0, scale=2.2, seed=3.0, share=0.30, steps=(), up=None):
    """the camera sees a dark room; glass and metal see a studio full of white cards on black"""
    sc = bpy.context.scene
    w = bpy.data.worlds.new("Studio")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    N, K = nt.nodes.new, nt.links.new
    out_, mix, lp = N("ShaderNodeOutputWorld"), N("ShaderNodeMixShader"), N("ShaderNodeLightPath")
    dark, env = N("ShaderNodeBackground"), N("ShaderNodeBackground")
    dark.inputs[0].default_value = (*cam, 1)
    tc, mp, vo, ra = N("ShaderNodeTexCoord"), N("ShaderNodeMapping"), N("ShaderNodeTexVoronoi"), N("ShaderNodeValToRGB")
    mp.inputs["Location"].default_value = (seed, seed * 0.7, 0)
    vo.inputs["Scale"].default_value = scale
    vo.distance = "CHEBYCHEV"
    sp = N("ShaderNodeSeparateColor")
    e = ra.color_ramp.elements
    ra.color_ramp.interpolation = "CONSTANT"
    e[0].position, e[0].color = 0.0, (base, base, base * 1.1, 1)
    e[1].position, e[1].color = 1 - share, (white, white * 0.97, white * 0.92, 1)
    for pos, v in steps:
        q = e.new(pos)
        q.color = (v, v, v * 1.05, 1)
    K(tc.outputs["Generated"], mp.inputs[0])
    K(mp.outputs[0], vo.inputs["Vector"])
    K(vo.outputs["Color"], sp.inputs[0])
    K(sp.outputs[0], ra.inputs[0])
    K(ra.outputs[0], env.inputs[0])
    if up is not None:                                                       # cards only above the table
        sx, mr = N("ShaderNodeSeparateXYZ"), N("ShaderNodeMapRange")
        mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = up - 0.05, up + 0.05, 0.04, 1.0
        K(tc.outputs["Generated"], sx.inputs[0])
        K(sx.outputs[2], mr.inputs[0])
        K(mr.outputs[0], env.inputs[1])
    K(lp.outputs["Is Camera Ray"], mix.inputs[0])
    K(env.outputs[0], mix.inputs[1])
    K(dark.outputs[0], mix.inputs[2])
    K(mix.outputs[0], out_.inputs[0])


def setup():
    sc = kit3.reset(4, SPP)
    c = sc.cycles
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 14, 3, 6, 12, 8
    c.sample_clamp_indirect, c.blur_glossy = 8.0, 0.2
    c.denoising_quality, c.denoising_prefilter = "HIGH", "ACCURATE"
    c.use_adaptive_sampling, c.adaptive_threshold = True, 0.02
    sc.render.threads_mode, sc.render.threads = "FIXED", 3
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - High Contrast"
    sc.render.resolution_x, sc.render.resolution_y = 848, 1440             # one panel, two times 424 x 720
    sc.render.resolution_percentage = PCT
    im = sc.render.image_settings
    im.file_format = "PNG"
    im.color_mode = "RGB"
    return sc


def camera(loc, tgt, lens, fstop, focus=None):
    kit3.cam([(1, loc, tgt)], lens, drift=0.0)
    c = bpy.context.scene.camera
    c.data.sensor_fit = "VERTICAL"
    c.data.sensor_height = 24
    c.data.dof.use_dof = True
    c.data.dof.aperture_fstop = fstop
    e = kit3.empty(focus or tgt, "Focus")
    c.data.dof.focus_object = e


def recolor(root, a, b):
    """swap a material on an object tree"""
    for o in [root] + list(root.children_recursive):
        if o.type == "MESH":
            for s in o.material_slots:
                if s.material and (a is None or s.material.name.startswith(a)):
                    s.material = b


sc = setup()
if what == "toilet":
    import s_toilet
    kit3.world((0.05, 0.04, 0.03), (0.05, 0.04, 0.03), 0.10, (1.0, 0.86, 0.68), 1.0)
    fl = noise_mat("Marble", (0.80, 0.77, 0.71), (0.93, 0.91, 0.87), 2.2, 0.10, 0.5, 0.0, 30, coat=0.6)
    box((9, 9, 0.1), (0, 0, -0.05), checker("ThF", (0.88, 0.85, 0.79), (0.07, 0.06, 0.06), 0.5, 0.07, 45), 0)
    wd = wood("ThOak", (0.10, 0.045, 0.022), (0.20, 0.095, 0.045), 0.30, 0.6)
    panel_wall(7.0, 3.6, (0, 1.15, 0), 0, n=6)
    t = toilet((0, 0.15, 0), -22, 1.0)
    recolor(t, None, real_gold())
    # window and warm lamps: big shapes that the gold can reflect
    for x, y, z, e, s, col in ((-2.6, -1.4, 2.3, 230, 1.5, (0.86, 0.93, 1.0)), (2.4, -0.9, 2.2, 150, 0.9, (1.0, 0.74, 0.44)), (0.2, -3.0, 3.2, 110, 2.4, (1.0, 0.92, 0.80))):
        light("AREA", (x, y, z), e, s, col, (0, 0.15, 0.45), size_y=s * 1.7)
    light("SPOT", (0.3, -0.2, 3.3), 330, 0.12, (1.0, 0.86, 0.64), (0, 0.15, 0.4), 40, 0.8)
    for sx in (-1.05, 1.05):
        light("POINT", (sx, 0.80, 1.95), 26, 0.07, (1.0, 0.66, 0.34))
    camera((0.95, -2.35, 1.35), (0.03, 0.10, 0.66), 47, 2.0, (0.10, -0.15, 0.55))
elif what == "gems":
    # one big brilliant in front, smaller ones around it, a stack of bars out of focus behind
    studio((0.008, 0.010, 0.020), 0.03, 5.0, 5.2, float(os.environ.get("SEED", 17)), 0.40, ((0.22, 0.20), (0.42, 0.9)), up=0.10)
    m = M("BlackGloss", (0.006, 0.007, 0.012), 0.10, 0.5)
    box((9, 9, 0.1), (0, 0, -0.05), m, 0)
    box((9, 0.1, 5), (0, 2.6, 2.4), noise_mat("Wall", (0.004, 0.006, 0.016), (0.012, 0.018, 0.045), 1.2, 0.9, 0.1, 0.0, 30), 0)
    g, dm = real_gold("GoldB", 0.26), real_diamond()
    g.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.62, 0.30, 0.055, 1)
    b = gold_bar((0, 0, 0), 90, 2.6)
    bpy.context.view_layer.update()
    P = [c.matrix_world @ Vector(v) for c in [b, *b.children_recursive] if c.type == "MESH" for v in c.bound_box]
    bw, bh, z0b = max(q.x for q in P) - min(q.x for q in P), max(q.z for q in P) - min(q.z for q in P), min(q.z for q in P)
    b.location = (0, 0, -50)
    for row, xs in enumerate(((-2, -1, 0, 1, 2), (-1.5, -0.5, 0.5, 1.5), (-1, 0, 1), (-0.5, 0.5), (0,))):
        for x in xs:
            q = gold_bar((x * bw * 1.01 + 0.03, 1.15 + rnd.uniform(-0.03, 0.03), row * bh - z0b + 0.001), 90 + rnd.uniform(-1, 1), 2.6)
            recolor(q, None, g)

    def rest(x, y, r, spin, seed, tilt=None):
        """a brilliant lying on its girdle edge and its point, like loose stones do"""
        t = math.degrees(math.atan2(0.83, 1.0))                          # girdle to culet
        e = root((x, y, 0), spin)
        ang = math.radians(t if tilt is None else tilt)
        # the lowest point must touch the table
        pts = [(math.cos(a), math.sin(a), -0.03) for a in np.linspace(0, 2 * math.pi, 33)] + [(0, 0, -0.86)]
        lo = min(py * math.sin(ang) + pz * math.cos(ang) for _, py, pz in pts)
        d = diamond((0, 0, -lo * r), r, (math.degrees(ang), 0, 0), e, seed)
        recolor(d, None, dm)
        return d
    rest(0.0, -0.10, 0.31, 14, 1)
    for k, (x, y, r, sp) in enumerate(((-0.40, -0.52, 0.12, -30), (0.36, -0.55, 0.14, 40), (-0.02, -0.74, 0.085, 10), (0.56, -0.20, 0.10, 75), (-0.58, -0.12, 0.13, -62), (0.16, -0.92, 0.07, -20), (-0.26, -0.90, 0.06, 55), (0.62, -0.80, 0.07, 12), (-0.62, -0.78, 0.075, -10))):
        rest(x, y, r, sp, k + 2)
    for x, y, z, e, s, col in ((-1.9, 0.2, 2.2, 34, 0.5, (1.0, 0.86, 0.66)), (1.9, 0.3, 2.0, 24, 0.4, (1.0, 0.80, 0.56)), (0.0, -2.4, 2.8, 10, 0.8, (1, 1, 1))):
        light("AREA", (x, y, z), e, s, col, (0, 1.0, 0.4))
    camera((0.12, -2.95, 1.12), (0.0, 0.10, 0.40), 43, 1.8, (0.0, -0.30, 0.30))
elif what == "crown":
    sprites.crown_()
    for o in list(bpy.data.objects):
        if o.type in ("LIGHT", "CAMERA"):
            bpy.data.objects.remove(o)
    studio((0.016, 0.013, 0.018), 0.03, 5.0, 3.6, 5.0, 0.22, ((0.25, 0.2), (0.45, 0.6), (0.65, 1.2)))
    dm = real_diamond()
    g = real_gold("GoldC", 0.12)
    for o in list(bpy.data.objects):
        if o.type == "MESH":
            for s in o.material_slots:
                if s.material and s.material.name.startswith("Dia"):
                    s.material = dm
                elif s.material and s.material.name.startswith("Gold"):
                    s.material = g
                elif s.material and s.material.name.startswith("CrownV"):
                    s.material = noise_mat("CrownV2", (0.10, 0.012, 0.17), (0.20, 0.030, 0.32), 5, 0.88, 0.12, 0.35, 70)
    cu = cushion((0, 0, -0.66), 2.1, None, (0.42, 0.018, 0.07))
    for x, y, z, e, s, col in ((-3.2, -2.6, 3.6, 210, 1.2, (1.0, 0.95, 0.88)), (3.4, -1.8, 3.0, 150, 0.8, (0.88, 0.94, 1.0)), (0.4, 3.0, 3.6, 330, 1.4, (1.0, 0.92, 0.82)), (0.7, -2.6, 4.0, 60, 0.3, (1, 1, 1))):
        light("AREA", (x, y, z), e, s, col, (0, 0, 0.6))
    camera((0.75, -7.4, 1.95), (0.0, 0.0, 1.05), 46, 5.6, (0.0, -0.95, 0.75))
sc.frame_set(1)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("saved", out, flush=True)
