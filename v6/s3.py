"""Hook, part 3 (126 frames): the way up. 50, 2, 1, 0 ... and something under a black cloth"""
from k6 import *  # noqa: F401,F403
from k6 import INK, S, bpy, bright, ease, empty, flat_mat, flight, glassperson, goldm, key, kit3, light, link, math, mesh, np, number, random, setup, srgb, vis  # noqa: F401
from mathutils import Quaternion, Vector
import rhino

N = 126
W, D, G = 4.0, 4.0, 0.55                                                       # width and depth of a step, gap
H = [1.6, 3.9, 6.6, 9.7, 13.6]
NUM = ["<50", "2", "1", "0", "?"]


def X(i):
    return 2.2 + i * (W + G)


def block(x, h, m):
    from kit3 import box
    return box((W, D, h), (x, 0, h / 2), m, 0.07)


def cloth(at, r=1.0, hh=1.55):
    """a black cloth fallen over something nobody can guess: folds from a real cloth simulation, kept in a file"""
    f = os.path.join(B6, "cloth.npz")                                          # noqa: F405
    n = 110
    if not os.path.exists(f):
        sc = bpy.context.scene
        hid = [o for o in sc.objects]
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r * 0.62, depth=hh, location=(50, 0, hh / 2))
        c = bpy.context.object
        b = c.modifiers.new("b", "BEVEL")
        b.width, b.segments = 0.22, 5
        bpy.ops.mesh.primitive_plane_add(size=14, location=(50, 0, 0))
        g = bpy.context.object
        for o in (c, g):
            o.modifiers.new("col", "COLLISION")
            o.collision.thickness_outer = 0.02
            o.collision.cloth_friction = 12
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=n, y_subdivisions=n, size=3.9 * r, location=(50, 0, hh + 0.05))
        k = bpy.context.object
        k.rotation_euler.z = math.radians(21)
        cm = k.modifiers.new("cl", "CLOTH")
        cs = cm.settings
        cs.quality, cs.mass, cs.air_damping = 8, 0.35, 1.2
        cs.tension_stiffness = cs.compression_stiffness = 18
        cs.shear_stiffness, cs.bending_stiffness = 8, 0.35
        cm.collision_settings.collision_quality = 3
        cm.collision_settings.use_self_collision = True
        cm.collision_settings.self_distance_min = 0.012
        cm.point_cache.frame_start, cm.point_cache.frame_end = 1, 46
        for i in range(1, 47):
            sc.frame_set(i)
        e = k.evaluated_get(bpy.context.evaluated_depsgraph_get())
        V = np.array([tuple(k.matrix_world @ v.co) for v in e.data.vertices]) - np.array([50, 0, 0])
        F = np.array([tuple(p.vertices) for p in e.data.polygons])
        np.savez_compressed(f, V=V.astype(np.float32), F=F.astype(np.int32))
        for o in (c, g, k):
            bpy.data.objects.remove(o)
        sc.frame_set(1)
        del hid
    z = np.load(f)
    m = flat_mat("Cloth6", (0.050, 0.050, 0.062), 0.62, 0.35, sheen=0.6)
    S["clothV"] = z["V"].astype(float)
    o = mesh("Cloth", [tuple(v) for v in z["V"]], [tuple(int(i) for i in q) for q in z["F"]], m, sub=1, solid=0.012)
    o.location = at
    return o


PULL = 105                                                                     # somebody pulls the cloth up


def unveil():
    """the cloth is pulled up by its middle: a point s (along the cloth) away from it follows as soon as the slack is gone"""
    o = bpy.data.objects["Cloth"]
    V = S["clothV"]
    k = round(len(V) ** 0.5)
    i, j = np.divmod(np.arange(len(V)), k)
    gx, gy = (i / (k - 1) - 0.5) * 3.9, (j / (k - 1) - 0.5) * 3.9
    s = np.hypot(gx, gy)
    a = np.arctan2(V[:, 1], V[:, 0])
    o.shape_key_add(name="Basis", from_mix=False)
    top = V[:, 2].max()
    fr = [PULL - 1, *range(PULL + 2, N + 5, 2)]
    for f in fr:
        u = max(0.0, (f - PULL) / (N - PULL))
        h = top + 2.9 * u ** 2.1
        hang = h - 0.97 * s
        w = 1 / (1 + np.exp(-np.clip((hang - V[:, 2] + 0.05) / 0.13, -40, 40)))
        if u == 0:
            w = w * 0
        fold = 1 + 0.30 * np.sin(a * 9 + 1.5 * np.sin(a * 2)) * np.clip(s, 0, 1)
        r0 = np.hypot(V[:, 0], V[:, 1])
        r = r0 + w * (np.minimum(r0, (0.05 + 0.36 * np.sqrt(s)) * fold) - r0)
        kb = o.shape_key_add(name=f"p{f}", from_mix=False)
        Q = np.stack([r * np.cos(a + 0.5 * u * w), r * np.sin(a + 0.5 * u * w), V[:, 2] * (1 - w) + np.maximum(hang, V[:, 2]) * w], 1)
        kb.data.foreach_set("co", Q.ravel())
    for n, f in enumerate(fr):
        kb = o.data.shape_keys.key_blocks[f"p{f}"]
        for g, v in ((fr[n - 1] if n else f - 3, 0), (f, 1), (fr[n + 1] if n + 1 < len(fr) else f + 2, 0)):
            kb.value = v
            kb.keyframe_insert("value", frame=g)
    kit3.linear(o.data.shape_keys)
    at = Vector((X(4), -0.25, H[4]))                                           # all we get to see: light
    m = bpy.data.materials.new("Secret")
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (*srgb((1.0, 0.80, 0.42)), 1)
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs[0])
    for f, v in ((62, 0.0), (90, 1.6), (PULL, 5.0), (PULL + 14, 60.0)):
        em.inputs[1].default_value = v
        em.inputs[1].keyframe_insert("default_value", frame=f)
    from kit3 import cyl
    cyl(0.66, 0.03, tuple(at), m, n=64, bevel=0.005, origin="b")
    gl = light("POINT", at + Vector((0, 0, 0.55)), 0, 0.35, (1.0, 0.72, 0.28))
    gl.visible_camera = False
    for f, v in ((62, 0), (90, 260), (PULL, 500), (PULL + 14, 5000)):
        gl.data.energy = v
        gl.data.keyframe_insert("energy", frame=f)


def build():
    import time
    t0 = time.time()
    setup(N)
    bright(sun=(48, 0, -30), energy=2.6)
    dark = flat_mat("Step6", (0.115, 0.135, 0.185), 0.38, 0.45, coat=0.25)
    white = flat_mat("White6", (0.96, 0.96, 0.97), 0.45, 0.3)
    for i, h in enumerate(H):
        last = i == 4
        block(X(i), h, goldm("GoldStep", 0.34, 0.05) if last else dark)
        o = number(NUM[i], (X(i), -D / 2 - 0.03, h - 1.50 if i == 0 else h - 1.95 if not last else h - 3.0), 1.10 if i == 0 else 1.55 if not last else 2.4, white if not last else dark, 0.05)
        o.data.bevel_depth = 0.008
    # what stands on the steps
    glassperson(0, (X(0) - 1.0, -0.5, H[0]), 20, 1.3)
    glassperson(1, (X(0) + 0.9, 0.0, H[0]), -12, 1.3)
    glassperson(3, (X(0) + 0.0, 1.0, H[0]), 6, 1.3)
    for v in S.get("pulse", []):
        for f, x in ((1, 0.0), (301, 15.0)):
            v.outputs[0].default_value = x
            v.outputs[0].keyframe_insert("default_value", frame=f)
        kit3.linear(v.id_data)
    for nm, at, fc, s in (("RhA_", (X(1) - 0.85, -0.1, H[1]), 24, 0.80), ("RhB_", (X(1) + 0.95, 0.35, H[1]), -20, 0.76)):
        o = rhino.build(bpy, nm, at, fc, s)
        k = o.data.shape_keys.key_blocks["turn" if nm == "RhA_" else "turnR"]
        for f in range(1, N + 2, 6):
            k.value = 0.35 * math.sin(f * 0.05 + (nm == "RhB_"))
            k.keyframe_insert("value", frame=f)
    import s1
    me = s1.gemmesh()
    me.materials.append(s1.gemmat())
    g = bpy.data.objects.new("Crystal", me)
    link(g)
    g.scale = (1.0,) * 3
    s1.cards((X(2), -0.3, H[2] + 1.55), 52)
    g.rotation_mode = "QUATERNION"
    for f in range(0, N + 2, 2):
        g.location = (X(2), -0.3, H[2] + 1.55 + 0.07 * math.sin(f * 0.09))
        g.rotation_quaternion = Quaternion((1, 0, 0), math.radians(52)) @ Quaternion((0, 0, 1), f * 0.035)
        g.keyframe_insert("location", frame=f)
        g.keyframe_insert("rotation_quaternion", frame=f)
    kit3.linear(g)
    box6 = flat_mat("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3)                    # nothing at all stands on this one
    from kit3 import cyl
    cyl(0.95, 0.38, (X(3), -0.2, H[3]), box6, n=64, bevel=0.03, origin="b")
    cloth((X(4), -0.25, H[4]))
    unveil()
    print(f"props {time.time() - t0:.0f}s", flush=True)
    import pr4
    p = pr4.hero()
    p.mocap("77_02", 1, N + 2, start=4.0, face=100, at=(-2.2, -2.6), inplace=True, look=lambda f: ((X(3), 0, 9.5), 0.85))
    print(f"hero {time.time() - t0:.0f}s", flush=True)
    x4, z4 = X(4), H[4]
    flight([
        (0, (-4.6, -5.6, 1.15), (1.5, -1.2, 2.6), 24, 3.6, 5),
        (12, (-3.6, -7.4, 1.9), (4.2, -0.6, 3.6), 25, 7, 6),
        (30, (3.2, -11.6, 6.6), (8.8, 0, 5.2), 27, 13, 9),
        (50, (11.5, -11.2, 11.8), (15.2, 0, 9.6), 29, 12, 9),
        (68, (x4 - 1.9, -8.6, z4 + 1.9), (x4, 0, z4 + 0.3), 32, 8.6, 8),
        (96, (x4 - 0.3, -6.0, z4 + 1.10), (x4, -0.2, z4 + 0.62), 34, 5.9, 7),
        (126, (x4 + 0.5, -4.5, z4 + 0.95), (x4, -0.25, z4 + 0.72), 35, 4.4, 6),
    ], smooth=4.0)
    return N
