"""Props for segments 9–13: map of Europe, wall, tanks, forest, oil rig, houses, reactor, Earth."""
import math
import random

import bmesh  # noqa: F401  (needs bpy first in some builds)
import bpy  # noqa: I001
from mathutils import Vector

import lib
from props import rbox


def _empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    e.location = loc
    return e


def _cyl(name, r, h, loc, color, rot=(0, 0, 0), parent=None, verts=32, rough=0.4, emission=0.0, mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=(0, 0, 0))
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat or lib.material(f"{name}_{color}_{emission}", color, rough=rough, emission=emission))
    bpy.ops.object.shade_smooth()
    o.parent = parent
    o.location = loc
    o.rotation_euler = tuple(math.radians(a) for a in rot)
    return o


def _sphere(name, r, loc, color, parent=None, emission=0.0, mat=None, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=(0, 0, 0))
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat or lib.material(f"{name}_{color}_{emission}", color, rough=0.5, emission=emission))
    bpy.ops.object.shade_smooth()
    o.parent = parent
    o.location = loc
    return o


def prism(name, pts, h, color, z=0.0, bevel=0.03, rough=0.6, mat=None):
    """Extrude a 2D polygon (list of (x, y)) up by h, base at z."""
    import bmesh as bm_
    me = bpy.data.meshes.new(name)
    bm = bm_.new()
    vs = [bm.verts.new((x, y, z)) for x, y in pts]
    f = bm.faces.new(vs)
    if f.normal.z < 0:
        f.normal_flip()
    r = bm_.ops.extrude_face_region(bm, geom=[f])
    top = [v for v in r["geom"] if isinstance(v, bm_.types.BMVert)]
    bm_.ops.translate(bm, verts=top, vec=(0, 0, h))
    bm_.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    if bevel:
        m = o.modifiers.new("bev", "BEVEL")
        m.width = bevel
        m.segments = 3
        m.limit_method = "ANGLE"
    o.data.materials.append(mat or lib.material(f"Prism_{color}", color, rough=rough))
    return o


# ------------------------------------------------------------------ map
FRANCE = [(-4.0, -3.6), (-1.0, -4.2), (1.2, -3.6), (1.6, -2.2), (2.4, -1.2), (2.2, 0.6), (2.6, 1.6),
          (1.6, 2.4), (0.2, 2.9), (-1.0, 3.3), (-1.8, 2.2), (-3.0, 2.0), (-4.6, 1.4), (-4.2, 0.6),
          (-3.0, 0.2), (-3.4, -1.6)]
BELGIUM = [(-1.0, 3.3), (0.2, 2.9), (1.6, 2.4), (2.6, 1.6), (3.0, 2.4), (2.8, 3.4), (1.8, 4.2), (0.2, 4.2),
           (-0.8, 3.8)]
GERMANY = [(2.6, 1.6), (2.2, 0.6), (2.4, -1.2), (4.0, -1.6), (6.5, -1.2), (7.5, 0.5), (7.6, 3.0), (7.0, 5.5),
           (5.0, 6.5), (3.2, 6.0), (2.6, 4.6), (1.8, 4.2), (2.8, 3.4), (3.0, 2.4)]
NETHER = [(-0.8, 3.8), (0.2, 4.2), (1.8, 4.2), (2.6, 4.6), (3.2, 6.0), (1.6, 6.4), (0.4, 5.2)]
SWISS = [(2.4, -1.2), (1.6, -2.2), (2.2, -2.8), (4.0, -2.8), (4.0, -1.6)]
ITALY = [(1.2, -3.6), (1.6, -2.2), (2.2, -2.8), (4.0, -2.8), (5.5, -3.0), (6.2, -5.4), (3.5, -5.4)]
SPAIN = [(-4.0, -3.6), (-1.0, -4.2), (-1.5, -5.4), (-5.8, -5.4), (-5.8, -4.0)]
UK = [(-3.6, 4.0), (-1.6, 4.4), (-1.2, 6.0), (-2.2, 7.2), (-3.4, 6.8), (-3.0, 5.4)]
BORDER_DE = [(2.6, 1.6), (2.2, 0.6), (2.4, -1.2)]           # France–Germany: the wall goes here
BORDER_BE = [(2.6, 1.6), (1.6, 2.4), (0.2, 2.9), (-1.0, 3.3)]  # France–Belgium: the gap


def europe_map(muted=False, grey_others=True):
    """Stylized relief map on a sea slab. Returns dict of country objects."""
    sea = rbox("Sea", (15.0, 13.4, 0.2), (1.0, 0.9, -0.1), (0.72, 0.82, 0.88), 0.08, rough=0.7)
    sea.name = "Sea"
    cols = {
        "France": (0.55, 0.72, 0.50), "Germany": (0.42, 0.52, 0.42), "Belgium": (0.68, 0.76, 0.56),
        "Nether": (0.76, 0.80, 0.70), "Swiss": (0.78, 0.80, 0.74), "Italy": (0.80, 0.82, 0.74),
        "Spain": (0.80, 0.82, 0.74), "UK": (0.80, 0.82, 0.74),
    }
    out = {}
    for name, pts in (("France", FRANCE), ("Germany", GERMANY), ("Belgium", BELGIUM), ("Nether", NETHER),
                      ("Swiss", SWISS), ("Italy", ITALY), ("Spain", SPAIN), ("UK", UK)):
        h = 0.22 if name in ("France", "Germany", "Belgium") else 0.14
        # shrink slightly toward centroid so borders read as thin white gaps
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        sp = [(cx + (x - cx) * 0.985, cy + (y - cy) * 0.985) for x, y in pts]
        out[name] = prism("C_" + name, sp, h, cols[name], z=0.0, bevel=0.04)
    return out


def border_glow(pts, color=(1.0, 0.1, 0.08), z=0.25, r=0.06, name="Glow", emission=4.0):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 3
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, (x, y) in zip(sp.points, pts):
        p.co = (x, y, z, 1)
    o = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(lib.material(f"BGlow{color}{emission}", color, emission=emission))
    return o


def wall(pts, color=(0.95, 0.72, 0.18), h=0.45, w=0.28, z=0.22, emission=0.35, name="Wall"):
    """Fortified wall along a polyline: a thick band with crenellations. Returns list of pieces."""
    pieces = []
    mat = lib.material(f"Wall{color}{emission}", color, rough=0.35, emission=emission)
    for i in range(len(pts) - 1):
        a, b = Vector((*pts[i], 0)), Vector((*pts[i + 1], 0))
        d = b - a
        L = d.length
        ang = math.degrees(math.atan2(d.y, d.x))
        mid = (a + b) / 2
        seg = rbox(f"{name}{i}", (L + w, w, h), (mid.x, mid.y, z + h / 2), color, 0.02, rot=(0, 0, ang))
        seg.data.materials[0] = mat
        pieces.append(seg)
        n = max(2, int(L / 0.32))
        for k in range(n):
            t = (k + 0.5) / n
            p = a + d * t
            c = rbox(f"{name}Cr", (0.14, w * 1.02, 0.14), (p.x, p.y, z + h + 0.07), color, 0.01, rot=(0, 0, ang))
            c.data.materials[0] = mat
            pieces.append(c)
    return pieces


def tank(loc, rot_z=0, s=1.0, color=(0.36, 0.40, 0.26), name="Tank"):
    root = _empty(name, loc)
    root.rotation_euler = (0, 0, math.radians(rot_z))
    dark = (0.12, 0.12, 0.12)
    rbox("Hull", (1.0 * s, 0.62 * s, 0.26 * s), (0, 0, 0.24 * s), color, 0.04 * s, parent=root)
    for side in (-1, 1):
        rbox("Track", (1.12 * s, 0.16 * s, 0.22 * s), (0, side * 0.36 * s, 0.11 * s), dark, 0.08 * s, parent=root)
    rbox("Turret", (0.48 * s, 0.42 * s, 0.2 * s), (-0.05 * s, 0, 0.47 * s), color, 0.06 * s, parent=root)
    _cyl("Barrel", 0.04 * s, 0.6 * s, (0.45 * s, 0, 0.49 * s), color, rot=(0, 90, 0), parent=root, verts=16)
    return root


def tree(loc, s=1.0, color=(0.18, 0.42, 0.2), name="Tree"):
    root = _empty(name, loc)
    _cyl("Trunk", 0.05 * s, 0.25 * s, (0, 0, 0.12 * s), (0.4, 0.26, 0.14), parent=root, verts=10)
    bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=0.26 * s, depth=0.62 * s)
    c = bpy.context.object
    c.data.materials.append(lib.material(f"Leaf{color}", color, rough=0.7))
    bpy.ops.object.shade_smooth()
    c.parent = root
    c.location = (0, 0, 0.52 * s)
    return root


def forest(center, rx, ry, n=40, s=0.6, seed=3, z=0.22, name="Forest"):
    random.seed(seed)
    out = []
    for i in range(n):
        a = random.uniform(0, math.tau)
        rr = math.sqrt(random.random())
        p = (center[0] + math.cos(a) * rx * rr, center[1] + math.sin(a) * ry * rr, z)
        g = random.uniform(0.15, 0.3)
        out.append(tree(p, s * random.uniform(0.8, 1.2), color=(0.12, g + 0.15, 0.14), name=f"{name}{i}"))
    return out


def train(loc, rot_z=0, cars=3, s=1.0, name="Train"):
    root = _empty(name, loc)
    root.rotation_euler = (0, 0, math.radians(rot_z))
    cols = [(0.85, 0.12, 0.12)] + [(0.2, 0.32, 0.6)] * (cars - 1)
    for i, c in enumerate(cols):
        car = rbox(f"Car{i}", (0.7 * s, 0.32 * s, 0.3 * s), (-i * 0.78 * s, 0, 0.2 * s), c, 0.05 * s, parent=root)
        for j in range(3):
            w = rbox("Win", (0.12 * s, 0.01, 0.09 * s), (-0.2 * s + j * 0.2 * s, -0.165 * s, 0.04 * s),
                     (1.0, 0.9, 0.6), 0.0, parent=car, emission=2.0)
        for dx in (-0.22, 0.22):
            _cyl("Wheel", 0.06 * s, 0.34 * s, (dx * s, 0, -0.15 * s), (0.1, 0.1, 0.1), rot=(90, 0, 0), parent=car,
                 verts=14)
    return root


def track(p0, p1, z=0.0, name="Rails"):
    a, b = Vector(p0), Vector(p1)
    d = b - a
    ang = math.degrees(math.atan2(d.y, d.x))
    mid = (a + b) / 2
    for side in (-0.1, 0.1):
        off = Vector((-math.sin(math.radians(ang)), math.cos(math.radians(ang)), 0)) * side
        rbox(name, (d.length, 0.03, 0.03), (mid.x + off.x, mid.y + off.y, z), (0.5, 0.5, 0.55), 0.0, rot=(0, 0, ang))
    n = int(d.length / 0.25)
    for k in range(n):
        p = a + d * ((k + 0.5) / n)
        rbox("Sleeper", (0.06, 0.32, 0.02), (p.x, p.y, z - 0.02), (0.4, 0.28, 0.18), 0.0, rot=(0, 0, ang))


def calendar(loc, top="MAY", num="10", s=1.0, rot_z=0, name="Cal"):
    b = rbox(name, (1.2 * s, 0.12 * s, 1.3 * s), loc, (0.98, 0.98, 0.98), 0.06 * s, rot=(0, 0, rot_z))
    hdr = rbox("CalHdr", (1.2 * s, 0.13 * s, 0.34 * s), (0, -0.005, 0.48 * s), (0.85, 0.08, 0.1), 0.05 * s, parent=b)
    t = lib.label(top, (0, 0, 0), size=0.2 * s, color=(1, 1, 1))
    t.parent = hdr; t.location = (0, -0.075 * s, 0); t.rotation_euler = (math.radians(90), 0, 0)
    n = lib.label(num, (0, 0, 0), size=0.55 * s, color=(0.08, 0.08, 0.1))
    n.parent = b; n.location = (0, -0.07 * s, -0.15 * s); n.rotation_euler = (math.radians(90), 0, 0)
    for dx in (-0.3, 0.3):
        _cyl("Ring", 0.04 * s, 0.25 * s, (dx * s, 0, 0.66 * s), (0.3, 0.3, 0.32), parent=b, verts=12)
    return b


# ------------------------------------------------------------------ ocean / rig
def oil_rig(loc, s=1.0, name="Rig", lights=None):
    """Offshore drilling rig: pontoons, columns, deck, derrick, helideck, crane.
    Returns (root, list_of_warning_lamps)."""
    root = _empty(name, loc)
    steel = (0.55, 0.57, 0.6)
    yellow = (0.95, 0.72, 0.12)
    red = (0.75, 0.12, 0.1)
    for side in (-1, 1):
        rbox("Pontoon", (5.0 * s, 0.9 * s, 0.6 * s), (0, side * 1.6 * s, -0.4 * s), red, 0.2 * s, parent=root)
        for dx in (-1.8, 1.8):
            _cyl("Column", 0.38 * s, 2.4 * s, (dx * s, side * 1.6 * s, 0.9 * s), yellow, parent=root)
    deck = rbox("Deck", (5.0 * s, 4.2 * s, 0.5 * s), (0, 0, 2.3 * s), (0.82, 0.82, 0.84), 0.05 * s, parent=root)
    rbox("DeckHouse", (1.6 * s, 3.0 * s, 0.9 * s), (-1.6 * s, 0, 3.0 * s), (0.95, 0.95, 0.95), 0.05 * s,
         parent=root)
    for k in range(3):
        rbox("HouseWin", (0.01, 2.6 * s, 0.14 * s), (-2.41 * s, 0, 2.8 * s + k * 0.25 * s), (0.25, 0.45, 0.7),
             0.0, parent=root, emission=0.6)
    # derrick: tapered lattice tower
    H = 4.2 * s
    base, top = 0.8 * s, 0.22 * s
    zb = 2.55 * s
    corners = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
    mat = lib.material("Derrick", (0.92, 0.92, 0.94), rough=0.4)
    def pt(cx, cy, t):
        w = base + (top - base) * t
        return Vector((0.6 * s + cx * w, cy * w, zb + H * t))
    def strut(p, q, r=0.035 * s):
        d = q - p
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=r, depth=d.length)
        o = bpy.context.object
        o.data.materials.append(mat)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
        o.location = (p + q) / 2
        o.parent = root
    for cx, cy in corners:
        strut(pt(cx, cy, 0), pt(cx, cy, 1), 0.05 * s)
    levels = 6
    for lv in range(levels):
        t0, t1 = lv / levels, (lv + 1) / levels
        for i in range(4):
            a, b = corners[i], corners[(i + 1) % 4]
            strut(pt(*a, t1), pt(*b, t1))
            strut(pt(*a, t0), pt(*b, t1), 0.025 * s)
    rbox("Crown", (0.6 * s, 0.6 * s, 0.25 * s), (0.6 * s, 0, zb + H + 0.1 * s), (0.85, 0.15, 0.12), 0.03 * s,
         parent=root)
    # helideck
    hd = _cyl("Helideck", 1.0 * s, 0.12 * s, (2.6 * s, -1.4 * s, 3.2 * s), (0.25, 0.3, 0.28), parent=root)
    rbox("H1", (0.08 * s, 0.6 * s, 0.01), (2.4 * s, -1.4 * s, 3.27 * s), (1, 0.85, 0.1), 0.0, parent=root)
    rbox("H2", (0.08 * s, 0.6 * s, 0.01), (2.8 * s, -1.4 * s, 3.27 * s), (1, 0.85, 0.1), 0.0, parent=root)
    rbox("H3", (0.4 * s, 0.08 * s, 0.01), (2.6 * s, -1.4 * s, 3.27 * s), (1, 0.85, 0.1), 0.0, parent=root)
    rbox("HdLeg", (0.1 * s, 0.1 * s, 0.7 * s), (2.6 * s, -1.4 * s, 2.8 * s), steel, 0.0, parent=root)
    # crane
    rbox("CraneBase", (0.4 * s, 0.4 * s, 0.8 * s), (-0.6 * s, 1.5 * s, 2.95 * s), yellow, 0.03 * s, parent=root)
    boom = rbox("Boom", (2.4 * s, 0.14 * s, 0.14 * s), (-1.6 * s, 1.9 * s, 3.8 * s), yellow, 0.02 * s, parent=root,
                rot=(0, -25, 30))
    # warning lamps
    lamps = []
    lamp_pos = lights or [(0.6, 0, zb / s + 4.45), (-2.4, 1.5, 3.5), (2.4, 1.9, 2.6), (-1.6, -1.5, 3.5),
                          (0.6, 0.8, 4.4), (1.6, -1.9, 2.6)]
    for i, (x, y, z) in enumerate(lamp_pos):
        lamps.append(_sphere(f"Lamp{i}", 0.12 * s, (x * s, y * s, z * s), (1, 0.08, 0.05), parent=root,
                             emission=8.0))
    return root, lamps


def gauge(loc, angle=60, s=1.0, name="Gauge", face=None):
    """Pressure dial; angle in degrees from straight up (positive = clockwise into red)."""
    root = _empty(name, loc)
    _cyl("GaugeRim", 0.62 * s, 0.14 * s, (0, 0, 0), (0.3, 0.3, 0.32), rot=(90, 0, 0), parent=root, verts=48)
    _cyl("GaugeFace", 0.55 * s, 0.15 * s, (0, -0.005, 0), (0.97, 0.97, 0.95), rot=(90, 0, 0), parent=root,
         verts=48)
    for k in range(13):
        a = math.radians(-120 + k * 20)
        col = (0.85, 0.08, 0.08) if k >= 9 else (0.15, 0.15, 0.15)
        r = 0.45 * s
        t = rbox("Tick", (0.025 * s, 0.01, 0.09 * s if k % 3 == 0 else 0.05 * s),
                 (math.sin(a) * r, -0.08 * s, math.cos(a) * r), col, 0.0, parent=root, rot=(0, math.degrees(a), 0))
    # red zone arc
    for k in range(10):
        a = math.radians(60 + k * 6.5)
        rbox("Red", (0.06 * s, 0.01, 0.06 * s), (math.sin(a) * 0.5 * s, -0.079 * s, math.cos(a) * 0.5 * s),
             (0.9, 0.08, 0.08), 0.0, parent=root, rot=(0, math.degrees(a), 0), emission=0.8)
    nd = _empty("Needle", (0, -0.1 * s, 0))
    nd.parent = root
    rbox("NeedleBar", (0.04 * s, 0.02 * s, 0.42 * s), (0, 0, 0.19 * s), (0.85, 0.05, 0.05), 0.01, parent=nd)
    _cyl("Hub", 0.06 * s, 0.05 * s, (0, -0.01, 0), (0.15, 0.15, 0.15), rot=(90, 0, 0), parent=nd, verts=16)
    nd.rotation_euler = (0, math.radians(angle), 0)
    if face is not None:
        d = Vector(face.location) - Vector(loc)
        root.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.radians(90))
    return root, nd


def stain(loc, r=1.0, seed=1, color=(0.02, 0.02, 0.025), name="Oil"):
    """Irregular flat oil slick (disc with noisy edge), glossy black."""
    import bmesh as bm_
    random.seed(seed)
    me = bpy.data.meshes.new(name)
    bm = bm_.new()
    n = 64
    ph = [random.uniform(0, math.tau) for _ in range(4)]
    vs = []
    for i in range(n):
        a = i / n * math.tau
        rr = 1.0 + 0.16 * math.sin(3 * a + ph[0]) + 0.1 * math.sin(5 * a + ph[1]) + 0.06 * math.sin(9 * a + ph[2])
        vs.append(bm.verts.new((math.cos(a) * rr, math.sin(a) * rr * 0.8, 0)))
    bm.faces.new(vs)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    m = o.modifiers.new("sol", "SOLIDIFY"); m.thickness = 0.02
    o.data.materials.append(lib.material(f"Oil{color}", color, rough=0.12, spec=0.8))
    o.location = loc
    o.scale = (r, r, 1)
    return o


def burst(loc, s=1.0, color=(0.08, 0.06, 0.06), n=26, seed=5, name="Burst"):
    """Cluster of dark blobs (oil/smoke eruption). Returns list for animation."""
    random.seed(seed)
    out = []
    for i in range(n):
        p = Vector(loc) + Vector((random.uniform(-0.6, 0.6) * s, random.uniform(-0.6, 0.6) * s,
                                  random.uniform(0, 3.0) * s))
        r = random.uniform(0.25, 0.6) * s * (1 - 0.15 * (p.z - loc[2]) / (3 * s + 1e-6))
        out.append(_sphere(f"{name}{i}", r, p, color, seg=16))
    return out


def fireball(loc, s=1.0, name="Fire"):
    core = _sphere(name, 0.7 * s, loc, (1.0, 0.6, 0.15), emission=12.0, seg=32)
    shell = _sphere(name + "Out", 1.0 * s, loc, (1.0, 0.25, 0.05), emission=6.0, seg=32)
    m = shell.modifiers.new("disp", "DISPLACE")
    tex = bpy.data.textures.new("FireN", "CLOUDS"); tex.noise_scale = 0.4
    m.texture = tex; m.strength = 0.5 * s
    return core, shell


# ------------------------------------------------------------------ houses / finance
def house(loc, s=1.0, color=(0.95, 0.95, 0.95), roof=(0.82, 0.25, 0.18), rot_z=0, name="House"):
    root = _empty(name, loc)
    root.rotation_euler = (0, 0, math.radians(rot_z))
    rbox("HBody", (0.8 * s, 0.7 * s, 0.55 * s), (0, 0, 0.275 * s), color, 0.03 * s, parent=root)
    pr = prism("HRoof", [(-0.48 * s, 0), (0.48 * s, 0), (0, 0.36 * s)], 0.8 * s, roof, bevel=0.015,
               mat=lib.material(f"Roof{roof}", roof, rough=0.5))
    pr.parent = root
    pr.rotation_euler = (math.radians(90), 0, 0)
    pr.location = (0, 0.4 * s, 0.55 * s)
    rbox("HDoor", (0.16 * s, 0.02, 0.28 * s), (0, -0.355 * s, 0.14 * s), (0.45, 0.28, 0.16), 0.0, parent=root)
    rbox("HWin", (0.16 * s, 0.02, 0.14 * s), (0.24 * s, -0.355 * s, 0.33 * s), (0.5, 0.7, 0.9), 0.0, parent=root)
    rbox("HWin", (0.16 * s, 0.02, 0.14 * s), (-0.24 * s, -0.355 * s, 0.33 * s), (0.5, 0.7, 0.9), 0.0, parent=root)
    return root


def coin(loc, s=1.0, color=(0.2, 0.78, 0.25), name="Coin"):
    c = _cyl(name, 0.25 * s, 0.06 * s, loc, color, rot=(90, 0, 0), verts=40, rough=0.3)
    t = lib.label("$", (0, 0, 0), size=0.3 * s, color=(1, 1, 1))
    t.parent = c
    t.location = (0, 0, 0.035 * s)
    return c


def chain(p0, p1, n=8, r=0.22, color=(0.6, 0.62, 0.66), name="Chain"):
    a, b = Vector(p0), Vector(p1)
    mat = lib.material(f"Chain{color}", color, rough=0.25, spec=0.8)
    out = []
    for i in range(n):
        p = a + (b - a) * (i / max(1, n - 1))
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.22, location=p)
        o = bpy.context.object
        o.scale = (0.7, 1, 1.3)
        o.rotation_euler = (math.radians(90), 0, math.radians(90 if i % 2 else 0))
        o.data.materials.append(mat)
        bpy.ops.object.shade_smooth()
        out.append(o)
    return out


# ------------------------------------------------------------------ industry
def reactor(loc, s=1.0, broken=False, color=(0.72, 0.72, 0.7), name="Reactor"):
    """Reactor block with turbine hall and striped vent stack. Broken: roof blown, walls jagged."""
    root = _empty(name, loc)
    rbox("Turbine", (6.0 * s, 2.0 * s, 1.6 * s), (0.5 * s, 1.6 * s, 0.8 * s), (0.62, 0.62, 0.6), 0.04, parent=root)
    if not broken:
        rbox("Core", (2.6 * s, 2.4 * s, 3.0 * s), (0, 0, 1.5 * s), color, 0.05, parent=root)
        rbox("Roof", (2.7 * s, 2.5 * s, 0.15 * s), (0, 0, 3.05 * s), (0.5, 0.5, 0.5), 0.03, parent=root)
    else:
        random.seed(4)
        rbox("CoreLow", (2.6 * s, 2.4 * s, 1.6 * s), (0, 0, 0.8 * s), color, 0.05, parent=root)
        for i in range(14):
            x = random.uniform(-1.2, 1.2) * s
            hgt = random.uniform(0.3, 1.4) * s
            side = random.choice((-1.2, 1.2)) * s
            if random.random() < 0.5:
                p, sz = (x, side, 1.6 * s + hgt / 2), (random.uniform(0.2, 0.5) * s, 0.2 * s, hgt)
            else:
                p, sz = (side, x, 1.6 * s + hgt / 2), (0.2 * s, random.uniform(0.2, 0.5) * s, hgt)
            rbox("Shard", sz, p, color, 0.01, parent=root, rot=(random.uniform(-10, 10), random.uniform(-10, 10), 0))
        for i in range(10):
            rbox("Debris", (random.uniform(0.15, 0.4) * s,) * 3,
                 (random.uniform(-2.5, 2.5) * s, random.uniform(-2.8, -1.4) * s, 0.1 * s), (0.45, 0.45, 0.45),
                 0.01, parent=root, rot=(random.uniform(0, 60), random.uniform(0, 60), random.uniform(0, 90)))
    # vent stack (red/white bands)
    for k in range(6):
        col = (0.85, 0.1, 0.1) if k % 2 == 0 else (0.95, 0.95, 0.95)
        _cyl("Stack", (0.38 - k * 0.025) * s, 0.9 * s, (2.2 * s, 2.0 * s, (2.0 + k * 0.9) * s), col, parent=root)
    rbox("StackBase", (1.2 * s, 1.2 * s, 1.6 * s), (2.2 * s, 2.0 * s, 0.8 * s), (0.6, 0.6, 0.6), 0.03, parent=root)
    return root


def plume(loc, height=6.0, s=1.0, color=(0.55, 0.85, 0.45), emission=3.0, seed=9, name="Plume"):
    """Thin glowing column of puffs rising and drifting."""
    random.seed(seed)
    out = []
    mat = lib.material(f"Plume{color}{emission}", color, emission=emission)
    n = int(height / 0.35)
    for i in range(n):
        t = i / n
        p = Vector(loc) + Vector((t * t * 2.0 * s + random.uniform(-0.1, 0.1), random.uniform(-0.1, 0.1),
                                  t * height))
        out.append(_sphere(f"{name}{i}", (0.18 + 0.35 * t) * s, p, color, mat=mat, seg=16))
    return out


def factory(loc, s=1.0, name="Factory"):
    root = _empty(name, loc)
    rbox("FBody", (2.0 * s, 1.2 * s, 0.9 * s), (0, 0, 0.45 * s), (0.55, 0.5, 0.48), 0.03, parent=root)
    for k in range(3):
        pr = prism("Saw", [(0, 0), (0.66 * s, 0), (0, 0.4 * s)], 1.2 * s, (0.45, 0.42, 0.4), bevel=0.01)
        pr.parent = root
        pr.rotation_euler = (math.radians(90), 0, 0)
        pr.location = (-1.0 * s + k * 0.66 * s, 0.6 * s, 0.9 * s)
    for dx in (0.55, 0.85):
        _cyl("Chim", 0.12 * s, 1.6 * s, (dx * s, 0.2 * s, 1.5 * s), (0.6, 0.3, 0.25), parent=root, verts=16)
    return root


def smoke(loc, n=10, s=1.0, color=(0.35, 0.33, 0.33), seed=2, name="Smoke"):
    random.seed(seed)
    out = []
    mat = lib.material(f"Smoke{color}", color, rough=0.9)
    for i in range(n):
        t = i / n
        p = Vector(loc) + Vector((t * 0.8 * s + random.uniform(-0.08, 0.08), 0, t * 2.2 * s))
        out.append(_sphere(f"{name}{i}", (0.14 + 0.25 * t) * s, p, color, mat=mat, seg=16))
    return out


def switch(loc, on=True, s=1.0, name="Sw", parent=None):
    """Toggle switch plate; lever up (green) = on, down (red) = off."""
    b = rbox(name, (0.3 * s, 0.08 * s, 0.45 * s), loc, (0.85, 0.85, 0.86), 0.03 * s, parent=parent)
    lamp_col = (0.15, 0.9, 0.3) if on else (0.95, 0.1, 0.08)
    _sphere("SwLamp", 0.05 * s, (0, -0.05 * s, 0.16 * s), lamp_col, parent=b, emission=4.0)
    lev = rbox("Lever", (0.06 * s, 0.25 * s, 0.06 * s), (0, -0.12 * s, -0.02 * s), (0.2, 0.2, 0.22), 0.02 * s,
               parent=b, rot=(-35 if on else 35, 0, 0))
    return b, lev


def earth(loc=(0, 0, 0), r=1.0, burn=0.0, name="Earth"):
    """Procedural Earth with an animatable burn mask (see shots/earth_burning.py).
    Returns (earth, [mask_map_range, atmo_map_range]); keyframe .inputs['From Min'/'From Max']."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1.0, location=loc)
    e = bpy.context.object
    e.name = name
    e.scale = (r, r, r)
    bpy.ops.object.shade_smooth()
    e.rotation_euler = (math.radians(15), 0, math.radians(-30))
    m = bpy.data.materials.new("EarthM")
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    bsdf = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord")
    land = N.new("ShaderNodeTexNoise")
    land.inputs["Scale"].default_value = 1.6
    land.inputs["Detail"].default_value = 12
    land.inputs["Roughness"].default_value = 0.62
    L.new(tc.outputs["Object"], land.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    el = ramp.color_ramp.elements
    el[0].position, el[0].color = 0.485, (0.008, 0.045, 0.22, 1)
    el[1].position, el[1].color = 0.50, (0.05, 0.22, 0.05, 1)
    x = el.new(0.58); x.color = (0.18, 0.15, 0.06, 1)
    x = el.new(0.66); x.color = (0.30, 0.26, 0.18, 1)
    L.new(land.outputs["Fac"], ramp.inputs["Fac"])
    cl = N.new("ShaderNodeTexNoise")
    cl.inputs["Scale"].default_value = 4.5
    cl.inputs["Detail"].default_value = 8
    cl.inputs["Distortion"].default_value = 0.8
    L.new(tc.outputs["Object"], cl.inputs["Vector"])
    clr = N.new("ShaderNodeValToRGB")
    clr.color_ramp.elements[0].position = 0.55
    clr.color_ramp.elements[0].color = (0, 0, 0, 1)
    clr.color_ramp.elements[1].position = 0.75
    clr.color_ramp.elements[1].color = (1, 1, 1, 1)
    L.new(cl.outputs["Fac"], clr.inputs["Fac"])
    mixc = N.new("ShaderNodeMix"); mixc.data_type = "RGBA"
    L.new(clr.outputs["Color"], mixc.inputs["Factor"])
    L.new(ramp.outputs["Color"], mixc.inputs["A"])
    mixc.inputs["B"].default_value = (0.9, 0.92, 0.95, 1)
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    bn = N.new("ShaderNodeTexNoise")
    bn.inputs["Scale"].default_value = 3.0
    bn.inputs["Detail"].default_value = 10
    L.new(tc.outputs["Object"], bn.inputs["Vector"])
    add = N.new("ShaderNodeMath"); add.operation = "ADD"
    L.new(sep.outputs["X"], add.inputs[0])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    L.new(bn.outputs["Fac"], mul.inputs[0]); mul.inputs[1].default_value = 0.9
    L.new(mul.outputs[0], add.inputs[1])
    mask = N.new("ShaderNodeMapRange")
    mask.inputs["From Min"].default_value = 0.35 + (1 - burn) * 2.0
    mask.inputs["From Max"].default_value = 0.65 + (1 - burn) * 2.0
    L.new(add.outputs[0], mask.inputs["Value"])
    scorch = N.new("ShaderNodeMix"); scorch.data_type = "RGBA"
    L.new(mask.outputs["Result"], scorch.inputs["Factor"])
    L.new(mixc.outputs["Result"], scorch.inputs["A"])
    scorch.inputs["B"].default_value = (0.05, 0.015, 0.008, 1)
    L.new(scorch.outputs["Result"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.6
    vor = N.new("ShaderNodeTexVoronoi"); vor.feature = "DISTANCE_TO_EDGE"
    vor.inputs["Scale"].default_value = 16
    warp = N.new("ShaderNodeVectorMath"); warp.operation = "ADD"
    L.new(tc.outputs["Object"], warp.inputs[0]); L.new(bn.outputs["Color"], warp.inputs[1])
    L.new(warp.outputs[0], vor.inputs["Vector"])
    veins = N.new("ShaderNodeMapRange")
    veins.inputs["From Max"].default_value = 0.03
    veins.inputs["To Min"].default_value = 1.0
    veins.inputs["To Max"].default_value = 0.0
    L.new(vor.outputs["Distance"], veins.inputs["Value"])
    glow = N.new("ShaderNodeMath"); glow.operation = "MULTIPLY"
    L.new(veins.outputs["Result"], glow.inputs[0]); L.new(mask.outputs["Result"], glow.inputs[1])
    glow2 = N.new("ShaderNodeMath"); glow2.operation = "MULTIPLY"
    L.new(glow.outputs[0], glow2.inputs[0]); glow2.inputs[1].default_value = 6.0
    fire_col = N.new("ShaderNodeValToRGB")
    fire_col.color_ramp.elements[0].color = (1.0, 0.12, 0.0, 1)
    fire_col.color_ramp.elements[1].color = (1.0, 0.65, 0.1, 1)
    L.new(bn.outputs["Fac"], fire_col.inputs["Fac"])
    L.new(fire_col.outputs["Color"], bsdf.inputs["Emission Color"])
    L.new(glow2.outputs[0], bsdf.inputs["Emission Strength"])
    e.data.materials.append(m)
    # atmosphere
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.035, location=loc)
    atm = bpy.context.object
    atm.scale = (r, r, r)
    atm.name = name + "Atmo"
    bpy.ops.object.shade_smooth()
    am = bpy.data.materials.new("AtmoM")
    am.use_nodes = True
    an = am.node_tree.nodes
    an.clear()
    out = an.new("ShaderNodeOutputMaterial")
    lw = an.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.25
    em = an.new("ShaderNodeEmission")
    tr = an.new("ShaderNodeBsdfTransparent")
    mx = an.new("ShaderNodeMixShader")
    g2 = an.new("ShaderNodeNewGeometry")
    s2 = an.new("ShaderNodeSeparateXYZ")
    mr = an.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = loc[0] - 0.2 * r + (1 - burn) * 2 * r
    mr.inputs["From Max"].default_value = loc[0] + 0.5 * r + (1 - burn) * 2 * r
    col = an.new("ShaderNodeMix"); col.data_type = "RGBA"
    col.inputs["A"].default_value = (0.25, 0.55, 1.0, 1)
    col.inputs["B"].default_value = (1.0, 0.35, 0.05, 1)
    al = am.node_tree.links
    al.new(g2.outputs["Position"], s2.inputs[0])
    al.new(s2.outputs["X"], mr.inputs["Value"])
    al.new(mr.outputs["Result"], col.inputs["Factor"])
    al.new(col.outputs["Result"], em.inputs["Color"])
    em.inputs["Strength"].default_value = 2.0
    pw = an.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 4.0
    al.new(lw.outputs["Facing"], pw.inputs[0]); al.new(pw.outputs[0], mx.inputs[0])
    al.new(tr.outputs[0], mx.inputs[1])
    al.new(em.outputs[0], mx.inputs[2])
    al.new(mx.outputs[0], out.inputs[0])
    atm.data.materials.append(am)
    atm.parent = None
    return e, [mask, mr]


def key_burn(nodes, frame, burn, loc_x=0.0, r=1.0):
    mask, mr = nodes
    mask.inputs["From Min"].default_value = 0.35 + (1 - burn) * 2.0
    mask.inputs["From Max"].default_value = 0.65 + (1 - burn) * 2.0
    mr.inputs["From Min"].default_value = loc_x - 0.2 * r + (1 - burn) * 2 * r
    mr.inputs["From Max"].default_value = loc_x + 0.5 * r + (1 - burn) * 2 * r
    for n in (mask, mr):
        n.inputs["From Min"].keyframe_insert("default_value", frame=frame)
        n.inputs["From Max"].keyframe_insert("default_value", frame=frame)


def outline_block(w, d, h, loc=(0, 0, 0), color=(1, 1, 1), r=0.03, emission=2.0, name="Outline"):
    """Wireframe value block (edges only), for 'unresolved' cost."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = name
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    o.location = (loc[0], loc[1], loc[2] + h / 2)
    m = o.modifiers.new("wire", "WIREFRAME"); m.thickness = r; m.use_even_offset = True
    o.data.materials.append(lib.material(f"Outl{color}{emission}", color, emission=emission))
    return o


def ghost_block(w, d, h, loc=(0, 0, 0), color=(0.8, 0.05, 0.1), alpha=0.25, name="Ghost"):
    o = lib.block(name, w, d, h, loc=loc, color=color)
    mat = lib.material(f"GhostM{color}{alpha}", color, rough=0.3, alpha=alpha)
    o.data.materials[0] = mat
    return o
