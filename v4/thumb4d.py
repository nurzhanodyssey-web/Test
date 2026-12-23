"""Pictures for the cover of video 4, path traced:  python3 v4/thumb4d.py man|fall|clover out.png [spp] [percent]
man and fall come with a transparent background, they are laid over real photographs (NASA, public domain)."""
import math
import os
import random
import sys

V4 = os.path.dirname(os.path.abspath(__file__))
os.environ["VID"] = "4"
sys.path[:0] = [f"{V4}/scenes", V4, f"{V4}/../v3"]
import kit3  # noqa: E402

kit3.SHOT = {"id": "thumb", "n": 4, "words": []}
from lad4 import *  # noqa: E402,F401,F403

what, out = sys.argv[1], os.path.abspath(sys.argv[2])
SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 24
PCT = int(sys.argv[4]) if len(sys.argv) > 4 else 50
bpy = kit3.bpy
rnd = random.Random(11)


def setup(alpha):
    sc = kit3.reset(4, SPP)
    c = sc.cycles
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 12, 4, 5, 10, 8
    c.sample_clamp_indirect, c.blur_glossy = 8.0, 0.2
    c.denoising_quality, c.denoising_prefilter = "HIGH", "ACCURATE"
    c.use_adaptive_sampling, c.adaptive_threshold = True, 0.02
    sc.render.threads_mode, sc.render.threads = "FIXED", 3
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - High Contrast"
    sc.render.resolution_x, sc.render.resolution_y = 848, 1440
    sc.render.resolution_percentage = PCT
    sc.render.film_transparent = alpha
    im = sc.render.image_settings
    im.file_format, im.color_mode = "PNG", "RGBA" if alpha else "RGB"
    return sc


def camera(loc, tgt, lens, fstop=None, focus=None):
    kit3.cam([(1, loc, tgt)], lens, drift=0.0)
    c = bpy.context.scene.camera
    c.data.sensor_fit, c.data.sensor_height = "VERTICAL", 24
    if fstop:
        c.data.dof.use_dof, c.data.dof.aperture_fstop = True, fstop
        c.data.dof.focus_object = kit3.empty(focus or tgt, "Focus")
    return c


def gold(rough=0.16, col=(0.80, 0.42, 0.10)):
    m, nt, b = kit3.new_mat("GoldT", rough, 0.5)
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Base Color"].default_value = (*col, 1)
    tc, n, r = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeMapRange")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 9.0, 9
    r.inputs[1].default_value, r.inputs[2].default_value, r.inputs[3].default_value, r.inputs[4].default_value = 0.35, 0.70, rough * 0.7, rough * 2.0
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs[0], r.inputs[0])
    nt.links.new(r.outputs[0], b.inputs["Roughness"])
    return m


def heart(u):
    x = 16 * math.sin(u) ** 3 / 17.0
    y = (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u) + 17) / 17.0
    return x, y


def coin_mesh(m):
    """gold coin with a rim, a grooved edge and a clover in relief; radius 1"""
    N = 180
    prof = [(0, 0.055), (0.80, 0.055), (0.83, 0.040), (0.87, 0.040), (0.90, 0.085), (0.975, 0.085), (1.0, 0.065)]
    prof = prof + [(r, -z) for r, z in reversed(prof)]
    V, F = [], []
    for i, (r, z) in enumerate(prof):
        for j in range(N):
            a = 2 * math.pi * j / N
            q = r - (0.012 if r >= 1.0 and j % 2 else 0)
            V.append((q * math.cos(a), q * math.sin(a), z))
    for i in range(len(prof) - 1):
        for j in range(N):
            F.append((i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j))
    for side in (1, -1):
        for k in range(4):
            a, b0, n = math.radians(45 + 90 * k), len(V), 40
            for ring, (s, z) in enumerate(((1.0, 0.055), (0.93, 0.085), (0.0, 0.100))):
                for j in range(n):
                    x, y = heart(2 * math.pi * j / n)
                    px, py = x * s * 0.27, (0.60 + (y - 0.60) * s) * 0.29
                    V.append((px * math.cos(a) + py * math.sin(a), -px * math.sin(a) + py * math.cos(a), side * z))
            for r_ in range(2):
                for j in range(n):
                    q = (b0 + r_ * n + j, b0 + r_ * n + (j + 1) % n, b0 + (r_ + 1) * n + (j + 1) % n, b0 + (r_ + 1) * n + j)
                    F.append(q if side > 0 else q[::-1])
    o = mesh("Coin", np.array(V), F, m, sub=0)
    return o


def heap(m, R=2.6, n=520, r=0.30):
    """coins fall one after the other on a height map"""
    base = coin_mesh(m)
    G, S_ = 260, 3.4
    H = np.zeros((G, G))
    gx, gy = np.meshgrid(np.linspace(-S_, S_, G), np.linspace(-S_, S_, G))
    for k in range(n):
        d, a = R * rnd.random() ** 0.62, rnd.uniform(0, 2 * math.pi)
        x, y = d * math.cos(a), d * math.sin(a) * 0.9
        q = (gx - x) ** 2 + (gy - y) ** 2 < r * r
        if q.sum() < 9:
            continue
        A = np.c_[gx[q] - x, gy[q] - y, np.ones(q.sum())]
        co, *_ = np.linalg.lstsq(A, H[q], rcond=None)
        sx, sy = np.clip(co[0], -.8, .8) + rnd.gauss(0, .10), np.clip(co[1], -.8, .8) + rnd.gauss(0, .10)
        pl = sx * (gx[q] - x) + sy * (gy[q] - y)
        z = np.quantile(H[q] - pl, 0.90)
        H[q] = np.maximum(H[q], z + pl + 0.040)
        o = bpy.data.objects.new("C", base.data)
        bpy.context.collection.objects.link(o)
        nrm = Vector((-sx, -sy, 1)).normalized()
        o.rotation_mode = "QUATERNION"
        from mathutils import Quaternion
        o.rotation_quaternion = nrm.to_track_quat("Z", "Y") @ Quaternion((0, 0, 1), rnd.uniform(0, 6.28))
        if rnd.random() < .5:
            o.rotation_quaternion = o.rotation_quaternion @ Quaternion((1, 0, 0), math.pi)
        o.location = (x, y, z + 0.022)
        o.scale = (r,) * 3
    base.location = (0, 0, -50)
    return lambda x, y: float(H[int((y + S_) / (2 * S_) * (G - 1)), int((x + S_) / (2 * S_) * (G - 1))])


def leafmat():
    m, nt, b = kit3.new_mat("RealLeaf", 0.42, 0.45)
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "Col"
    nt.links.new(at.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Subsurface Weight"].default_value = 0.08
    b.inputs["Subsurface Radius"].default_value = (0.05, 0.10, 0.02)
    b.inputs["Coat Weight"].default_value, b.inputs["Coat Roughness"].default_value = 0.35, 0.22
    n, bp_ = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeBump")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = 60, 4
    bp_.inputs["Strength"].default_value, bp_.inputs["Distance"].default_value = 0.18, 0.01
    nt.links.new(n.outputs[0], bp_.inputs["Height"])
    nt.links.new(bp_.outputs[0], b.inputs["Normal"])
    return m


def real_clover(e, s=1.0):
    """four leaves with veins, a pale chevron, a fold along the middle; flat on z = 0, dew on top"""
    m = leafmat()
    water = bpy.data.materials.new("Dew")
    water.use_nodes = True
    w = water.node_tree
    w.nodes.clear()
    g, o_ = w.nodes.new("ShaderNodeBsdfGlass"), w.nodes.new("ShaderNodeOutputMaterial")
    g.inputs["IOR"].default_value, g.inputs["Roughness"].default_value = 1.33, 0.0
    w.links.new(g.outputs[0], o_.inputs[0])
    r2 = random.Random(5)
    for k in range(4):
        a = math.radians(45 + 90 * k + (3, -5, 4, -2)[k])
        sz = (1.0, 0.94, 1.05, 0.97)[k] * 0.62
        n, R_ = 240, 90
        lift, V, C, F = (0.16, 0.10, 0.20, 0.13)[k], [], [], []

        def height(px, py):
            f = abs(px) / 0.95
            return 0.30 * f ** 1.15 * (1 - 0.35 * py / 1.9) + lift * (py / 1.9) ** 1.3 + 0.07 * math.sin(3.1 * py + k) * f + 0.0016 * math.sin(58 * (py - 0.62 * abs(px) + 0.03 * math.sin(5 * px + k))) * min(1, 3 * abs(px)) + 0.02 * math.sin(4.3 * px + 2.1 * py + 2 * k)

        def pos(px, py):
            z = height(px, py)
            X, Y = px * 0.93 * sz, (py + 0.03) * sz
            return (X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a), z * sz)
        for i in range(R_ + 1):
            t = i / R_
            for j in range(n):
                x, y = heart(2 * math.pi * j / n)
                edge = 1 + 0.012 * math.sin(j * 2 * math.pi / n * 46) * t ** 8
                px, py = x * t * edge, (0.75 + (y - 0.75) * t * edge)
                V.append(pos(px, py))
                vein = 0.5 + 0.5 * math.sin(58 * (py - 0.62 * abs(px) + 0.03 * math.sin(5 * px + k)))
                mid = math.exp(-(abs(px) / 0.018) ** 2)
                chev = math.exp(-((py - (1.12 - 0.62 * abs(px) ** 1.4 - 0.10 * abs(px))) / 0.085) ** 2) * (1 if abs(px) < 0.74 else math.exp(-((abs(px) - .74) / .08) ** 2))
                c0 = np.array([0.022, 0.120, 0.014]) * (0.92 + 0.30 * vein ** 10) * (0.94 + 0.12 * r2.random()) * (1 + 0.16 * math.sin(7 * px + 3 * k) * math.sin(5 * py + k)) * np.array([1 + 0.5 * t ** 6, 1, 1])
                c0 = c0 * (1 - 0.8 * mid) + np.array([0.16, 0.34, 0.09]) * 0.8 * mid
                chev *= 0.75 + 0.25 * math.sin(23 * px + k) * math.sin(17 * py)
                c0 = c0 * (1 - 0.34 * chev) + np.array([0.20, 0.36, 0.15]) * 0.34 * chev
                C.append(c0)
        for i in range(R_):
            for j in range(n):
                F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
        o = mesh("Leaf", np.array(V), F, m, sub=1, solid=0.010, parent=e)
        ca = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        for i, c in enumerate(C):
            ca.data[i].color = (*c, 1)
        for q in range(0):                                                 # dew
            px, py = r2.uniform(-0.7, 0.7), r2.uniform(0.45, 1.6)
            r_ = r2.choice((0.018, 0.026, 0.034, 0.05, 0.065)) * (0.7 + 0.6 * r2.random())
            d = sphere(1, (0, 0, 0), water, e, 32)
            x, y, z = pos(px, py)
            d.location, d.scale = (x, y, z + 0.004 + r_ * 0.38), (r_, r_, r_ * 0.72)
    tube([(0, 0, 0.0), (0.05, -0.10, -0.06), (0.20, -0.45, -0.16), (0.55, -0.95, -0.10), (0.9, -1.35, -0.2)], 0.030, M("StemR", (0.12, 0.30, 0.07), 0.45), parent=e, n=14)
    e.scale = (s,) * 3


if what == "man":
    setup(True)
    world((0.05, 0.07, 0.12), (0.03, 0.04, 0.07), 0.35)
    P = ranger("Roy")
    rangerhat(P)
    P.mocap("77_02", 1, 6, start=4.0, face=166, at=(0, 0))
    for x, y, z, e, s, c in ((1.3, 3.6, 3.4, 900, 0.5, (0.80, 0.84, 1.0)), (-2.6, 2.2, 2.6, 70, 0.8, (0.70, 0.76, 1.0)), (0.2, -4.0, 3.0, 14, 2.5, (0.5, 0.6, 0.9))):
        light("AREA", (x, y, z), e, s, c, (0, 0, 1.3))
    camera((0.0, -4.6, 1.25), (0.0, 0, 1.30), 46)
elif what == "fall":
    from q_vesna import vesna
    setup(True)
    world((0.42, 0.56, 0.80), (0.86, 0.90, 0.96), 0.55)
    P = vesna(None)
    P.mocap("77_02", 1, 6, start=4.0, face=0, at=(0, 0), ik={
        "R": lambda f: ((-0.72, -0.18, 1.66), 1.0, (-0.8, -0.1, 0.5), (0.1, -0.9, 0.2)),
        "L": lambda f: ((0.74, -0.10, 1.58), 1.0, (0.8, -0.1, 0.4), (-0.1, -0.9, 0.2))})
    q = empty((0, 0, 0.95), "Tilt")
    bpy.context.view_layer.update()
    mw = P.ob.matrix_world.copy()
    P.ob.parent = q
    P.ob.matrix_parent_inverse = q.matrix_world.inverted()
    q.rotation_euler = (math.radians(74), math.radians(16), math.radians(-28))
    bpy.context.scene.frame_set(3)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    hairs = [o for o in bpy.data.objects if o.type == "MESH" and any(sl.material and "hair" in sl.material.name.lower() for sl in o.material_slots)]
    print("HAIR", [(o.name, [sl.material.name for sl in o.material_slots if sl.material]) for o in hairs], [o.name for o in bpy.data.objects if o.type == "MESH"][:40])
    ev = [o.evaluated_get(dg) for o in hairs]                              # middle and size of her hairdo
    pts0 = np.array([tuple(e_.matrix_world @ Vector(v)) for e_ in ev for v in e_.bound_box])
    c0 = (pts0.min(0) + pts0.max(0)) / 2
    hm = M("HairR", (0.52, 0.39, 0.22), 0.42, 0.6)
    for mt in bpy.data.materials:                                           # dark blue uniform cloth
        if mt.name.startswith("Vesna") and mt.use_nodes and not any(w_ in mt.name.lower() for w_ in ("hair", "skin", "eye", "shoe", "sole", "stock", "collar", "lash", "brow", "body", "_st", "_col")):
            print("MAT", mt.name)
            for nd in mt.node_tree.nodes:
                if nd.type == "BSDF_PRINCIPLED":
                    for lk_ in list(nd.inputs["Base Color"].links):
                        mt.node_tree.links.remove(lk_)
                    nd.inputs["Base Color"].default_value = (0.006, 0.013, 0.045, 1)
                    nd.inputs["Roughness"].default_value = 0.75
    body = np.array(tuple(q.matrix_world.to_3x3() @ Vector((0, 0, 1))))      # feet -> head
    back = np.array(tuple(q.matrix_world.to_3x3() @ Vector((0, 1, 0))))
    print("AXES", c0, pts0.max(0) - pts0.min(0), body, back)
    cu = bpy.data.curves.new('Hair', 'CURVE')
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = '3D', 0.00055, 1
    cu.materials.append(hm)
    locks = [np.array([rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1)]) for _ in range(46)]
    for k in range(17000):                                                    # her hair flies upwards in the wind
        d = np.array([rnd.gauss(0, 1) for _ in range(3)])
        d /= np.linalg.norm(d)
        if d @ back < -0.25:
            continue
        p0 = c0 + d * 0.088
        lk = min(range(len(locks)), key=lambda q_: -float(locks[q_] @ d) / np.linalg.norm(locks[q_]))
        L, w_ = rnd.uniform(0.20, 0.40) * (0.8 + 0.4 * math.sin(lk * 1.7) ** 2), lk * 2.4 + rnd.gauss(0, 0.16)
        flow = np.array([0.0, 0, 1.0]) * 0.70 - body * 0.55 + np.array([0.22 * math.sin(lk * 3.1), 0.22 * math.cos(lk * 2.3), 0])
        flow /= np.linalg.norm(flow)
        P_, x_ = [], p0.copy()
        for i_ in range(12):                                                # close to the skull first, then with the wind
            t = i_ / 11
            P_.append(tuple(x_))
            tang = flow - d * float(flow @ d) * 0.85
            v_ = (1 - t) ** 2 * (tang + 0.35 * d) + (1 - (1 - t) ** 2) * flow
            v_ = v_ + 0.30 * t * np.array([math.sin(5.5 * t + w_), math.cos(4.7 * t + 1.7 * w_), 0.4 * math.sin(6 * t + 2 * w_)])
            x_ = x_ + v_ / np.linalg.norm(v_) * L / 11
        sp = cu.splines.new("POLY")
        sp.points.add(len(P_) - 1)
        for i_, v in enumerate(P_):
            sp.points[i_].co, sp.points[i_].radius = (*v, 1), 1 - 0.6 * i_ / 11
    ho = bpy.data.objects.new("HairFly", cu)
    bpy.context.collection.objects.link(ho)
    sun((38, 0, -46), 3.6, (1.0, 0.95, 0.86)) if "sun" in globals() else light("AREA", (-4, -3, 7), 2600, 1.0, (1.0, 0.95, 0.86), (0, 0, 1))
    camera((0.3, -2.7, 5.4), (0.0, 0, 0.95), 36)
elif what == "clover":
    sc = setup(False)
    world((0.05, 0.05, 0.05), (0.02, 0.02, 0.02), 0.5)
    H = heap(gold())
    top = max(H(x, y) for x in np.linspace(-.4, .4, 9) for y in np.linspace(-1.2, -.3, 9))
    e = empty((0.0, -0.75, top + 0.06), "CL")
    e.rotation_euler = (math.radians(46), math.radians(-6), math.radians(17))
    real_clover(e, 0.62)
    for x, y, z, p, s, c in ((-2.6, -2.2, 3.6, 190, 1.4, (1.0, 0.95, 0.86)), (3.0, -1.0, 3.0, 150, 0.9, (1.0, 0.82, 0.56)), (0.3, 3.0, 3.2, 260, 1.6, (1.0, 0.86, 0.62)), (0.2, -4.4, 2.4, 30, 1.0, (1, 1, 1))):
        light("AREA", (x, y, z), p, s, c, (0, -0.6, 0.7))
    camera((0.10, -5.0, top + 1.45), (0.0, -0.62, top + 0.10), 50, 2.0, (0.0, -0.90, top + 0.15))
sc = bpy.context.scene
sc.frame_set(3)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("saved", out, flush=True)
