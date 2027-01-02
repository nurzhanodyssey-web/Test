"""Props for the crystal, the Earth's kitchen and after"""
from q7 import *  # noqa: F401,F403
import colorsys
import pr
import pr2
import s1
import x6
from q7 import (T6, Vector, bpy, box, cyl, empty, face7, glass6, goldm, hide, ink, k5, key, kit3, link, mat6, math, mesh, np, pr4, random, say, sphere, torus, track, tube)  # noqa: F401


def kyaw(r=0.3, loc=(0, 0, 0), parent=None, spin=None, N=100, tilt=34, clear=True, env=True):
    """the orange stone, radius r; spin = degrees per frame"""
    e = empty(loc, "Kyaw", parent)
    me = bpy.data.meshes.get("GemK")
    if me is None:
        me = s1.gemmesh()
        me.name = "GemK"
        me.materials.append(s1.gemmat())
    o = link(bpy.data.objects.new("Crystal", me))
    o.parent = e
    o.scale = (r,) * 3
    if not clear:
        o.data = me = me.copy()
        me.materials.clear()
        me.materials.append(mat6("KyO", (0.96, 0.42, 0.05), 0.12, 0.7, coat=0.9))
    q = empty((0, 0, 0), "KyT", e)
    o.parent = q
    o.rotation_euler = (math.radians(tilt), 0, 0)
    if spin:
        fs = list(range(0, N + 3))
        x6.curves(q, "rotation_euler", fs, [(0, 0, math.radians(20 + spin * f)) for f in fs])
    else:
        q.rotation_euler.z = math.radians(20)
    if env and clear:
        had = {x.name for x in bpy.data.objects}
        s1.cards((0, 0, 0), r * 20)
        for x in list(bpy.data.objects):
            if x.name not in had:
                x.parent = e
    return e


def pebble8(r, col, seed=1, parent=None, loc=(0, 0, 0)):
    """rough little stone with a few flat breaks"""
    import bmesh
    g = np.random.default_rng(seed)
    bm = bmesh.new()
    for p in g.normal(size=(22, 3)):
        p = p / np.linalg.norm(p) * g.uniform(0.82, 1.05)
        bm.verts.new((p[0] * 1.15, p[1], p[2] * 0.82))
    bmesh.ops.convex_hull(bm, input=bm.verts)
    me = bpy.data.meshes.new("Peb8")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat6(f"Peb{col}", col, 0.28, 0.6, coat=0.6))
    o = link(bpy.data.objects.new("Peb8", me))
    o.scale, o.location = (r,) * 3, loc
    if parent:
        o.parent = parent
    return o


JEWEL = ((0.86, 0.08, 0.16), (0.12, 0.28, 0.82), (0.08, 0.62, 0.32), (0.62, 0.20, 0.78), (0.95, 0.80, 0.16), (0.20, 0.72, 0.82), (0.95, 0.45, 0.62), (0.92, 0.93, 0.96))


def tray8(loc, w=0.5, d=0.34, n=34, seed=1, parent=None, rz=0, r=0.022, skip=None):
    """wooden tray with loose cut stones"""
    e = empty(loc, "Tray", parent)
    e.rotation_euler.z = math.radians(rz)
    wd = kit3.noise_mat("TrW", (0.34, 0.20, 0.11), (0.50, 0.31, 0.18), 5, 0.6)
    box((w, d, 0.015), (0, 0, 0.0075), mat6("TrV", (0.10, 0.10, 0.13), 0.95), 0, parent=e)
    for a, b in (((w + 0.03, 0.02, 0.045), (0, -d / 2, 0.022)), ((w + 0.03, 0.02, 0.045), (0, d / 2, 0.022)), ((0.02, d, 0.045), (-w / 2, 0, 0.022)), ((0.02, d, 0.045), (w / 2, 0, 0.022))):
        box(a, b, wd, 0.004, parent=e)
    g = random.Random(seed)
    P = []
    t = 0
    while len(P) < n and t < 4000:
        t += 1
        x, y = g.uniform(-w / 2 + 0.04, w / 2 - 0.04), g.uniform(-d / 2 + 0.04, d / 2 - 0.04)
        if all((x - a) ** 2 + (y - b) ** 2 > (2.05 * r) ** 2 for a, b in P) and (skip is None or (x - skip[0]) ** 2 + (y - skip[1]) ** 2 > (skip[2]) ** 2):
            P.append((x, y))
    gm = s1.gemmesh() if "GemS" not in bpy.data.meshes else bpy.data.meshes["GemS"]
    gm.name = "GemS"
    for x, y in P:
        c = g.randrange(len(JEWEL))
        nm = f"GemS{c}"
        me = bpy.data.meshes.get(nm)
        if me is None:
            me = gm.copy()
            me.name = nm
            me.materials.clear()
            me.materials.append(mat6(f"Jwl{c}", JEWEL[c], 0.08, 0.8, coat=1.0))
        o = link(bpy.data.objects.new("J", me))
        o.parent = e
        o.scale = (r * g.uniform(0.75, 1.1),) * 3
        o.location = (x, y, 0.015 + r * 0.62)
        o.rotation_euler = (g.uniform(-0.5, 0.5), g.uniform(-0.5, 0.5), g.uniform(0, 6))
    return e


def stall8(loc, rz=0, cols=((0.86, 0.16, 0.18), (0.96, 0.94, 0.88)), seed=1, parent=None, w=2.3):
    """market stall with a striped roof and trays full of stones"""
    e = empty(loc, "Stall", parent)
    e.rotation_euler.z = math.radians(rz)
    bm = kit3.noise_mat("Bamb", (0.68, 0.54, 0.28), (0.84, 0.70, 0.42), 4, 0.5)
    for x in (-w / 2, w / 2):
        for y, h in ((-0.42, 2.15), (0.55, 2.55)):
            cyl(0.032, h, (x, y, h / 2), bm, parent=e, n=14)
    a, b = mat6(f"Aw{cols[0]}", cols[0], 0.85), mat6(f"Aw{cols[1]}", cols[1], 0.85)
    n = 11
    V, F, I = [], [], []
    for i in range(n * 3 + 1):
        x = -w / 2 - 0.15 + (w + 0.3) * i / (n * 3)
        for y, z in ((0.72, 2.66), (0.05, 2.38), (-0.66, 2.10), (-0.70, 1.94 - 0.05 * abs(math.sin(math.pi * i / 3)))):
            V.append((x, y, z + 0.02 * math.sin(i * 0.9)))
    for i in range(n * 3):
        for j in range(3):
            F.append((i * 4 + j, (i + 1) * 4 + j, (i + 1) * 4 + j + 1, i * 4 + j + 1))
            I.append((i // 3) % 2)
    mesh("Awn", V, F, None, parent=e, mats=[a, b], idx=I, solid=0.01, smooth=False)
    box((w - 0.1, 0.86, 0.05), (0, 0, 0.88), bm, 0.01, parent=e)
    V = [(-w / 2 + 0.03 + (w - 0.06) * i / 40, -0.44 - 0.012 * math.sin(i * 1.5), 0.90 if j == 0 else 0.12) for i in range(41) for j in (0, 1)]
    mesh("ClothS", V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(40)], mat6(f"StC{seed % 3}", ((0.56, 0.14, 0.18), (0.14, 0.30, 0.42), (0.34, 0.22, 0.48))[seed % 3], 0.95), parent=e)
    for i in range(4):
        tray8((-w / 2 + 0.36 + i * (w - 0.72) / 3, -0.05, 0.905), 0.47, 0.50, 40, seed * 10 + i, e, 0, 0.026)
    return e


def pagoda(loc, s=1.0, parent=None):
    """golden bell-shaped pagoda, about 10 high"""
    e = empty(loc, "Pagoda", parent)
    e.scale = (s,) * 3
    go = goldm("PagG", 0.30, 0.03)
    wh = mat6("PagW", (0.95, 0.93, 0.88), 0.7)
    for i, (r, h) in enumerate(((3.4, 0.5), (2.9, 0.45), (2.45, 0.4))):
        z = sum(x[1] for x in ((3.4, 0.5), (2.9, 0.45), (2.45, 0.4))[:i])
        cyl(r, h, (0, 0, z + h / 2), wh if i == 0 else go, parent=e, n=8, bevel=0.04)
    P = [(2.15, 1.35), (2.1, 1.6), (1.95, 1.75), (1.98, 1.9), (1.8, 2.05), (1.72, 2.5), (1.5, 3.1), (1.22, 3.6), (1.02, 3.95), (1.06, 4.05), (0.86, 4.2), (0.88, 4.35), (0.70, 4.5), (0.72, 4.65), (0.55, 4.85), (0.56, 5.0), (0.40, 5.3), (0.46, 5.7), (0.36, 6.2), (0.18, 6.9), (0.10, 7.6), (0.22, 7.7), (0.20, 7.8), (0.09, 7.95), (0.05, 8.7), (0.12, 8.82), (0.001, 9.0)]
    kit3.lathe(P, (0, 0, 0), go, (0, 0, 0), e, 48)
    for k in range(8):
        a = math.pi / 4 * k + math.pi / 8
        kit3.lathe([(0.26, 0), (0.24, 0.3), (0.16, 0.6), (0.07, 0.95), (0.03, 1.4), (0.001, 1.5)], (2.9 * math.cos(a), 2.9 * math.sin(a), 0.5), go, (0, 0, 0), e, 20)
    return e


def conehat(p):
    """wide woven sun hat"""
    from p6 import onhead
    c, eL = p.hc()
    z0 = eL[2] + 0.085
    n = 40
    V = [(0, c[1], z0 + 0.145)]
    R_ = [(0.03, 0.140), (0.10, 0.100), (0.17, 0.045), (0.235, 0.0), (0.235, -0.008), (0.17, 0.030), (0.09, 0.075)]
    for r, z in R_:
        for i in range(n):
            a = 2 * math.pi * i / n
            V.append((r * math.cos(a), c[1] + r * math.sin(a), z0 + z + 0.0015 * (i % 2)))
    F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    for j in range(len(R_) - 1):
        F += [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for i in range(n)]
    return onhead(p, V, F, kit3.noise_mat("HatB", (0.72, 0.56, 0.30), (0.88, 0.74, 0.46), 24, 0.85), "ConeHat")


def faceter(loc, N, spin=(0, 999), parent=None, s=1.0):
    """gem cutting machine: turning lap, splash pan, tap; returns (root, height of the lap)"""
    e = empty(loc, "Facet", parent)
    e.scale = (s,) * 3
    b, st, dk = mat6("FmB", (0.18, 0.36, 0.56), 0.35, 0.5, coat=0.4), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), mat6("FmD", (0.12, 0.13, 0.15), 0.5)
    box((1.25, 0.86, 0.16), (0, 0, 0.08), b, 0.03, parent=e)
    kit3.lathe([(0.001, 0.17), (0.42, 0.17), (0.44, 0.19), (0.44, 0.27), (0.425, 0.27), (0.42, 0.20), (0.001, 0.195)], (-0.16, 0, 0), dk, (0, 0, 0), e, 64)
    lp = empty((-0.16, 0, 0.255), "Lap", e)
    cyl(0.335, 0.028, (0, 0, 0), st, parent=lp, n=80, bevel=0.005)
    for r in (0.11, 0.17, 0.23, 0.29):
        torus(r, 0.0015, (0, 0, 0.0145), dk, (0, 0, 0), lp, 80, 6)
    for k in range(3):
        a = 2.1 * k
        box((0.10, 0.008, 0.002), (0.21 * math.cos(a), 0.21 * math.sin(a), 0.0148), dk, 0, (0, 0, math.degrees(a)), lp)
    cyl(0.035, 0.05, (0, 0, 0.03), goldm(), parent=lp, n=24)
    fs = list(range(0, N + 3))
    A = np.cumsum([0.95 * max(0, min(1, (f - spin[0]) / 10, (spin[1] - f) / 14)) for f in fs])
    x6.curves(lp, "rotation_euler", fs, [(0, 0, a) for a in A])
    cyl(0.022, 0.55, (0.42, 0.16, 0.42), st, parent=e, n=20)
    cyl(0.045, 0.05, (0.42, 0.16, 0.60), dk, parent=e, n=24)
    cyl(0.055, 0.16, (-0.56, 0.30, 0.56), glass6("TapG", (0.86, 0.94, 1.0), (0.55, 0.75, 0.92), 1.6, 0.5), parent=e, n=28)
    tube([(-0.56, 0.30, 0.48), (-0.50, 0.24, 0.42), (-0.34, 0.14, 0.40), (-0.30, 0.10, 0.34)], 0.010, st, e, 10)
    tube([(-0.56, 0.36, 0.16), (-0.56, 0.36, 0.56)], 0.012, st, e, 10)
    return e, 0.27 * s


def sparks8(at, f0, f1, N, n=60, v=2.2, seed=1, col=(1.0, 0.72, 0.25), s=0.010, dirx=1.0):
    """short glowing streaks that fly off a grinding point"""
    g = random.Random(seed)
    m = x6.emit6(f"Spk{col}", col, 7.0)
    for i in range(n):
        f = f0 + (f1 - f0) * (i + g.random()) / n
        o = sphere(s, (0, 0, 0), m, None, 8, 1, 1, 3.2)
        o.visible_shadow = False
        a = g.uniform(-0.9, 0.9)
        u = Vector((dirx * math.cos(a), math.sin(a), g.uniform(0.25, 1.2))) * v * g.uniform(0.5, 1.2)
        fs = [math.floor(f) + k for k in range(10)]
        P = [Vector(at) + u * (k / 30) + Vector((0, 0, -4.9 * (k / 30) ** 2)) for k in range(10)]
        x6.curves(o, "location", fs, [tuple(p) for p in P])
        x6.curves(o, "rotation_euler", fs, [tuple((u + Vector((0, 0, -9.8 * k / 30))).to_track_quat("Z", "Y").to_euler()) for k in range(10)])
        x6.curves(o, "scale", fs, [(1 - k / 10,) * 3 for k in range(10)])
        hide(o, math.floor(f), math.floor(f) + 10)


def mineral(kind, col, s=0.1, parent=None, loc=(0, 0, 0), seed=1):
    """small showpiece: cluster of points, cubes, a ball, flat leaves or a cut stone"""
    nm = f"Min{kind}{col}"
    me = bpy.data.meshes.get(nm)
    if me is None:
        import bmesh
        g = random.Random(seed)
        bm = bmesh.new()

        def prism(at, ax, r, h, n=6, tip=0.35):
            ax = Vector(ax).normalized()
            x = ax.orthogonal().normalized()
            y = ax.cross(x)
            at = Vector(at)
            rs = [[bm.verts.new(at + ax * z + (x * math.cos(2 * math.pi * i / n) + y * math.sin(2 * math.pi * i / n)) * q) for i in range(n)] for z, q in ((0, r), (h * (1 - tip), r), (h, r * 0.06))]
            for a, b in zip(rs, rs[1:]):
                for i in range(n):
                    bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
            bm.faces.new(rs[-1])
            bm.faces.new(rs[0][::-1])
        if kind == 0:
            for i in range(9):
                a = i * 2.4
                q = 0.0 if i == 0 else 0.32
                prism((q * math.cos(a), q * math.sin(a), -0.2), (0.75 * q * math.cos(a) * 2, 0.75 * q * math.sin(a) * 2, 1), 0.20 if i == 0 else g.uniform(0.11, 0.17), 1.45 if i == 0 else g.uniform(0.7, 1.15))
        elif kind == 1:
            for i in range(5):
                z = (0.62, 0.45, 0.38, 0.30, 0.26)[i]
                m = __import__("mathutils").Matrix.Translation((0.36 * math.cos(i * 2.2) * (i > 0), 0.36 * math.sin(i * 2.2) * (i > 0), z / 2 + 0.2 * (i == 3))) @ __import__("mathutils").Matrix.Rotation(0.5 * i, 4, "Z") @ __import__("mathutils").Matrix.Rotation(0.18 * i, 4, "X")
                bmesh.ops.create_cube(bm, size=z * 1.25, matrix=m)
        elif kind == 2:
            bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.62, matrix=__import__("mathutils").Matrix.Translation((0, 0, 0.5)))
            for v in bm.verts:
                v.co += v.co.normalized() * 0.07 * (math.sin(v.co.x * 11) * math.sin(v.co.y * 12 + 1) + math.sin(v.co.z * 10))
        elif kind == 3:
            for i in range(8):
                a = i * 0.8
                prism((0.1 * math.cos(a), 0.1 * math.sin(a), 0), (0.9 * math.cos(a), 0.9 * math.sin(a), 0.7 + 0.1 * i), 0.10, g.uniform(0.8, 1.2), 4, 0.8)
        else:
            k = s1.gemmesh()
            bm.from_mesh(k)
            for v in bm.verts:
                v.co = v.co * 0.66 + Vector((0, 0, 0.55))
        me = bpy.data.meshes.new(nm)
        bm.to_mesh(me)
        bm.free()
        me.name = nm
        if kind == 2:
            me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
        me.materials.append(mat6(f"MnM{col}", col, 0.14, 0.7, coat=0.8))
    o = link(bpy.data.objects.new("Mineral", me))
    o.scale, o.location = (s,) * 3, loc
    o.rotation_euler.z = seed * 1.1
    if parent:
        o.parent = parent
    return o


def microscope(loc, rz=0, s=1.0, parent=None):
    e = empty(loc, "Micro", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, 0, math.radians(rz))
    w, dk, st = mat6("McW", (0.92, 0.93, 0.95), 0.3, 0.5, coat=0.4), mat6("McD", (0.12, 0.13, 0.16), 0.4, 0.5), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
    box((0.20, 0.27, 0.045), (0, 0.02, 0.0225), w, 0.015, parent=e)
    tube([(0, 0.13, 0.03), (0, 0.15, 0.16), (0, 0.13, 0.28), (0, 0.05, 0.345)], 0.030, w, e, 14)
    box((0.15, 0.15, 0.016), (0, 0.005, 0.13), dk, 0.004, parent=e)
    cyl(0.03, 0.02, (0, 0, 0.055), x6.emit6("McL", (1.0, 0.95, 0.8), 4.0), parent=e, n=24)
    cyl(0.034, 0.10, (0, 0.0, 0.33), w, parent=e, n=28)
    for a in (-0.5, 0.0, 0.5):
        cyl(0.013, 0.07, (0.03 * math.sin(a), -0.01 + 0.03 * (1 - math.cos(a)), 0.235), st, (math.degrees(0.2 * a), math.degrees(-a * 0.5), 0), e, 16)
    cyl(0.032, 0.03, (0, 0, 0.275), dk, parent=e, n=24)
    for x in (-0.03, 0.03):
        cyl(0.019, 0.14, (x, -0.055, 0.425), dk, (-38, 0, 0), e, 20)
    for x in (-0.05, 0.05):
        cyl(0.026, 0.025, (x, 0.14, 0.14), dk, (0, 90, 0), e, 20)
    return e


def clip8(s=1.0, parent=None, loc=(0, 0, 0), col=(0.80, 0.82, 0.86)):
    """paper clip, 1 high, standing in the xz plane"""
    e = empty(loc, "Clip", parent)
    e.scale = (s,) * 3
    P = []

    def arc(cx, cz, r, a0, a1, n=12):
        return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), 0, cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    P += [(0.075, 0.03, 0.26)]
    P += arc(0.0, 0.80, 0.075, 0, 180)
    P += [(-0.075, 0.0, 0.5)]
    P += arc(0.02, 0.12, 0.095, 180, 360)
    P += [(0.115, 0.0, 0.5)]
    P += arc(0.0, 0.885, 0.115, 0, 180)
    P += [(-0.115, 0.0, 0.30)]
    tube(P, 0.020, mat6(f"Clp{col}", col, 0.22, 0.6, metal=0.9), e, 14)
    return e


def chefhat(loc, s=1.0, parent=None, tilt=8):
    e = empty(loc, "ChefHat", parent)
    e.scale, e.rotation_euler = (s,) * 3, (0, math.radians(tilt), 0)
    m = mat6("Chef", (0.98, 0.98, 0.97), 0.9, 0.1)
    kit3.lathe([(0.40, 0.0), (0.42, 0.02), (0.42, 0.40), (0.40, 0.44), (0.001, 0.46)], (0, 0, 0), m, (0, 0, 0), e, 48)
    for i in range(8):
        a = 2 * math.pi * i / 8
        sphere(0.27, (0.33 * math.cos(a), 0.33 * math.sin(a), 0.60), m, e, 28, 1, 1, 0.95)
    sphere(0.42, (0, 0, 0.74), m, e, 32, 1, 1, 0.72)
    return e


def bismuth(s=0.3, parent=None, loc=(0, 0, 0), seed=1):
    """stepped rainbow crystal"""
    e = empty(loc, "Bismuth", parent)
    e.scale = (s,) * 3
    g = random.Random(seed)
    for c, (x, y, z, q, r, tl) in enumerate(((0, 0, 0, 1.0, 0, (0, 0)), (0.55, -0.35, -0.12, 0.62, 40, (0.5, 0.35)), (-0.55, 0.10, -0.15, 0.58, 15, (-0.15, -0.55)), (0.05, 0.50, 0.05, 0.50, 65, (-0.6, 0.1)))):
        b = empty((x, y, z), "Bc", e)
        b.rotation_euler = (tl[0], tl[1], math.radians(r))
        b.scale = (q,) * 3
        n = 7
        for k in range(n):
            w = 1.0 * (1 - k / n)
            t = w * 0.13
            h = 0.10
            m = mat6(f"Bi{(k + c) % 7}", colorsys.hsv_to_rgb(((k + 2 * c) * 0.143 + 0.55) % 1.0, 0.72, 0.95), 0.16, 0.7, metal=0.75, coat=0.6)
            zz = -0.25 + k * h if k < 5 else -0.25 + 5 * h - (k - 5) * h * 1.3 - h
            for a, bb in (((w, t, h), (0, -w / 2 + t / 2, zz)), ((w, t, h), (0, w / 2 - t / 2, zz)), ((t, w, h), (-w / 2 + t / 2, 0, zz)), ((t, w, h), (w / 2 - t / 2, 0, zz))):
                box(a, bb, m, 0.006, parent=b)
            if k == n - 1:
                box((w, w, h), (0, 0, zz), m, 0.006, parent=b)
    del g
    return e


def jar8(loc, label, what, parent=None, s=1.0, sub=None):
    """big kitchen jar with a cork and a label"""
    e = empty(loc, "Jar", parent)
    e.scale = (s,) * 3
    kit3.lathe([(0.001, 0.0), (0.27, 0.0), (0.30, 0.03), (0.30, 0.60), (0.27, 0.68), (0.22, 0.71), (0.22, 0.77), (0.235, 0.79), (0.21, 0.79), (0.205, 0.71), (0.26, 0.66), (0.285, 0.60), (0.285, 0.04), (0.001, 0.03)], (0, 0, 0), glass6("JarG", (0.97, 0.985, 1.0), (0.72, 0.84, 0.92), 1.9, 0.5), (0, 0, 0), e, 56)
    cyl(0.205, 0.14, (0, 0, 0.82), kit3.noise_mat("Cork", (0.66, 0.46, 0.28), (0.82, 0.62, 0.40), 22, 0.9), parent=e, n=36, bevel=0.02, r2=0.225)
    V, n = [], 24
    for i in range(n + 1):
        a = math.radians(-90 - 46 + 92 * i / n)
        for z in (0.09, 0.50):
            V.append((0.306 * math.cos(a), 0.306 * math.sin(a), z))
    mesh("Lbl", V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], mat6("LblP", (0.97, 0.95, 0.88), 0.8), parent=e)
    say(label, (0, -0.325, 0.25), 0.20, ink(), depth=0.03, parent=e)
    if sub:
        say(sub, (0, -0.318, 0.145), 0.066, mat6("LbR", (0.72, 0.10, 0.10), 0.6), depth=0.02, parent=e)
    what(e)
    return e
