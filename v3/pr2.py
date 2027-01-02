"""Props for video 3, part 2: big set pieces (crane, bridge, palace, vault corridor, forest, prison, casino, maps in relief)."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import json

from pr import *  # noqa: F401,F403
from pr import _mat


def track(name, o, off=(0, 0, 0)):
    """register a point whose screen position the 2D overlay needs (object or world position)"""
    if not hasattr(o, "location"):
        o = empty(o, "Trk_" + name)
    e = empty(off, "Trk_" + name, o)
    S.setdefault("tracks", {})[name] = e.name
    return e


def brick(name="Brick", a=(0.42, 0.20, 0.15), b=(0.55, 0.29, 0.22), mortar=(0.60, 0.56, 0.51), scale=1.0, axis="x"):
    def f():
        m, nt, bs = new_mat(name, 0.9, 0.15)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sx = nt.nodes.new("ShaderNodeSeparateXYZ")
        cb = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(tc.outputs["Object"], sx.inputs[0])
        nt.links.new(sx.outputs[0 if axis == "x" else 1], cb.inputs[0])
        nt.links.new(sx.outputs[2], cb.inputs[1])
        t = nt.nodes.new("ShaderNodeTexBrick")
        t.inputs["Color1"].default_value, t.inputs["Color2"].default_value, t.inputs["Mortar"].default_value = (*srgb(a), 1), (*srgb(b), 1), (*srgb(mortar), 1)
        t.inputs["Scale"].default_value = 1.0 / scale
        t.inputs["Mortar Size"].default_value = 0.012
        t.inputs["Brick Width"].default_value, t.inputs["Row Height"].default_value = 0.26, 0.085
        nt.links.new(cb.outputs[0], t.inputs["Vector"])
        nt.links.new(t.outputs[0], bs.inputs["Base Color"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = 0.5, 0.01
        bp.invert = True
        nt.links.new(t.outputs[1], bp.inputs["Height"])
        nt.links.new(bp.outputs[0], bs.inputs["Normal"])
        return m
    return _mat(name, f)


def checker(name="Checker", a=(0.90, 0.89, 0.86), b=(0.13, 0.13, 0.14), size=0.6, rough=0.12, rot=45):
    def f():
        m, nt, bs = new_mat(name, rough, 0.5, coat=0.4)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Rotation"].default_value = (0, 0, math.radians(rot))
        mp.inputs["Location"].default_value = (0.013, 0.017, 0.5)
        t = nt.nodes.new("ShaderNodeTexChecker")
        t.inputs["Scale"].default_value = 1 / size
        t.inputs["Color1"].default_value, t.inputs["Color2"].default_value = (*srgb(a), 1), (*srgb(b), 1)
        nt.links.new(tc.outputs["Object"], mp.inputs[0])
        nt.links.new(mp.outputs[0], t.inputs["Vector"])
        nt.links.new(t.outputs[0], bs.inputs["Base Color"])
        return m
    return _mat(name, f)


def water(name="Water", col=(0.05, 0.42, 0.52), deep=(0.02, 0.24, 0.38), rough=0.08, bump=0.5, scale=1.6, anim_speed=0.02):
    def f():
        m, nt, b = new_mat(name, rough, 0.6, coat=0.6)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.noise_dimensions = "4D"
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, 4
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        anim(n.inputs["W"], "default_value", lambda f_: f_ * anim_speed, 1, None, 4)
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.3, 0.7
        rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*srgb(deep), 1), (*srgb(col), 1)
        nt.links.new(n.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value, bp.inputs["Distance"].default_value = bump, 0.05
        nt.links.new(n.outputs[0], bp.inputs["Height"])
        nt.links.new(bp.outputs[0], b.inputs["Normal"])
        return m
    return _mat(name, f)


# ------------------------------------------------------------------ clouds, smoke, dust: soft sprites facing the camera
def sprite(img, w, h, loc=(0, 0, 0), col=(1, 1, 1), alpha=1.0, parent=None, name="Sprite", rot=0.0):
    """unlit card with alpha; colour and opacity are the object colour (can be keyed)"""
    def f():
        m = bpy.data.materials.new("Spr_" + img)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        im = nt.nodes.new("ShaderNodeTexImage")
        im.image = bpy.data.images.load(os.path.join(R, "assets", "tex3", img), check_existing=True)
        im.extension = "CLIP"
        oi = nt.nodes.new("ShaderNodeObjectInfo")
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
        mx.inputs[0].default_value = 1
        nt.links.new(im.outputs[0], mx.inputs[6])
        nt.links.new(oi.outputs["Color"], mx.inputs[7])
        em, tr, ms, out = (nt.nodes.new(n) for n in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
        nt.links.new(mx.outputs[2], em.inputs[0])
        q = nt.nodes.new("ShaderNodeMath")
        q.operation = "MULTIPLY"
        nt.links.new(im.outputs[1], q.inputs[0])
        nt.links.new(oi.outputs["Alpha"], q.inputs[1])
        nt.links.new(q.outputs[0], ms.inputs[0])
        nt.links.new(tr.outputs[0], ms.inputs[1])
        nt.links.new(em.outputs[0], ms.inputs[2])
        nt.links.new(ms.outputs[0], out.inputs[0])
        return m
    m = _mat("Spr_" + img, f)
    cy = bpy.context.scene.cycles                                           # a ray must be able to pass all sprites, or thick smoke turns black
    n_ = min(160, 24 + len(S.get("sprites", [])))
    cy.transparent_max_bounces = max(cy.transparent_max_bounces, n_)
    cy.min_transparent_bounces = max(cy.min_transparent_bounces, n_)        # no random stops: they leave dark dots
    o = card(w, h, m, loc, (90, 0, 0), parent, name)
    o.color = (*srgb(col), alpha)
    for a_ in ("visible_shadow", "visible_diffuse", "visible_glossy"):
        setattr(o, a_, False)
    o["roll"] = rot
    S.setdefault("sprites", []).append(o)
    return o


def seq_card(name, w, h, loc, first=1, col=(1, 1, 1), alpha=1.0, n=150, parent=None):
    """camera-facing card that plays seq/<name>/####.png of the render folder from frame `first` on"""
    key = f"Seq_{name}_{first}"

    def f():
        o = sprite("puff0.png", 0.01, 0.01, (0, 0, -90))
        m = o.data.materials[0].copy()
        t = next(q for q in m.node_tree.nodes if q.type == "TEX_IMAGE")
        d = os.path.join(R, REN, "seq", name)
        if not os.path.exists(d + "/0000.png"):                              # in the frame where the card appears Blender still asks for picture 0
            shutil.copy(d + "/0001.png", d + "/0000.png")
        t.image = bpy.data.images.load(d + "/0001.png")
        t.image.source = "SEQUENCE"
        u = t.image_user
        u.frame_duration, u.frame_start, u.use_auto_refresh, u.use_cyclic = n, first, True, False
        return m
    m = _mat(key, f)
    o = card(w, h, m, loc, (90, 0, 0), parent, "SeqCard")
    o.color = (*srgb(col), alpha)
    for a_ in ("visible_shadow", "visible_diffuse"):
        setattr(o, a_, False)
    S.setdefault("sprites", []).append(o)
    return o


def puff_mat(col=(0.97, 0.98, 1.0), em=1.0, name=None):
    return tuple(c * min(1.0, em if em > 0.6 else 1.0) for c in col)


def puffs(n, area, z, size, mat=None, seed=1, parent=None, flat=0.6, kind="cloud", alpha=1.0):
    """n cloud sprites spread over area = (x0, x1, y0, y1) at height z; size = half height of a cloud"""
    rnd = random.Random(seed)
    col = mat or (0.98, 0.99, 1.0)
    out = []
    for k in range(n):
        s = size * rnd.uniform(0.7, 1.35)
        loc = (rnd.uniform(area[0], area[1]), rnd.uniform(area[2], area[3]), z + rnd.uniform(-0.35, 0.35) * size)
        if kind == "cloud":
            o = sprite(f"cloud{rnd.randint(0, 4)}.png", s * 4.6, s * 2.3, loc, col, alpha, parent, "Cloud")
            if rnd.random() < 0.5:
                o.scale.x = -1
        else:
            o = sprite(f"puff{rnd.randint(0, 3)}.png", s * 2.6, s * 2.6, loc, col, alpha, parent, "Puff", rnd.uniform(0, 360))
        out.append(o)
    return out


def burst(loc, f0, n=26, r=2.4, size=0.5, life=30, mat=None, seed=1, up=0.6, dirs=None, alpha=0.85):
    """expanding puffs of dust / smoke starting at frame f0"""
    rnd = random.Random(seed)
    ps = puffs(n, (0, 0, 0, 0), 0, size, mat or (0.88, 0.86, 0.82), seed, None, 1.0, "puff", alpha)
    for k, o in enumerate(ps):
        a, el = rnd.uniform(0, 6.283), rnd.uniform(0.0, 1.1)
        d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el) * up + 0.05)) if dirs is None else Vector(dirs) + Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), rnd.uniform(-0.2, 0.5)))
        q = rnd.uniform(0.35, 1.0) * r
        dl = rnd.randint(0, 3)
        L_ = life * rnd.uniform(0.8, 1.2)
        c = tuple(o.color)

        def pos(f, d=d, q=q, dl=dl, L_=L_):
            t = min(1, max(0, (f - f0 - dl) / L_))
            return tuple(Vector(loc) + d * q * (1 - (1 - t) ** 3))

        def sc(f, dl=dl, L_=L_):
            t = min(1, max(0, (f - f0 - dl) / L_))
            return (max(1e-4, 0.25 + 1.3 * t ** 0.5),) * 3

        def al(f, dl=dl, L_=L_, c=c):
            t = min(1, max(0, (f - f0 - dl) / L_))
            return (c[0], c[1], c[2], c[3] * min(1, t * 8 + 0.2) * (1 - t) ** 1.3)
        e = min(S["N"] + 2, int(f0 + dl + L_ + 1))
        a0 = max(1, f0 - 1)
        if e > a0:
            anim(o, "location", pos, a0, e)
            anim(o, "scale", sc, a0, e)
            anim(o, "color", al, a0, e)
        show(o, f0 if f0 > 1 else None, e if e < S["N"] else None)
    return ps


def plume(loc, vel, rate=1.0, size=0.6, life=34, f0=1, f1=None, col=(0.93, 0.93, 0.94), grow=2.2, seed=1, spread=0.35, alpha=0.8, src=None, g=0.0, z0=None):
    """continuous smoke: sprites emitted every 1/rate frames from loc (or src(frame) -> position)"""
    rnd = random.Random(seed)
    f1 = f1 or S["N"] + 2
    n = int((f1 - f0) * rate)
    for k in range(n):
        b = f0 + k / rate
        if b > S["N"] + 1:
            break
        o = puffs(1, (0, 0, 0, 0), 0, size, col, seed * 100 + k, None, 1.0, "puff", alpha)[0]
        p0 = Vector(src(b) if src else loc)
        v = Vector(vel) * rnd.uniform(0.7, 1.25) + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.6))) * spread
        c = tuple(o.color)
        L_ = life * rnd.uniform(0.8, 1.2)
        i0, i1 = max(1, int(b)), min(S["N"] + 2, int(b + L_) + 1)
        if i1 <= i0:
            continue
        T = lambda f: min(1, max(0, (f - b) / L_))  # noqa: E731
        def pos(f):
            t = T(f) * L_ / 24
            q = p0 + v * t * (1 if g else 1 - 0.35 * T(f)) - Vector((0, 0, 0.5 * g * t * t))
            if z0 is not None:
                q.z = max(z0, q.z)
            return tuple(q)
        anim(o, "location", pos, i0, i1)
        anim(o, "scale", lambda f: (0.35 + grow * T(f) ** 0.7,) * 3, i0, i1)
        anim(o, "color", lambda f: (c[0], c[1], c[2], c[3] * min(1, T(f) * 7) * (1 - T(f)) ** 1.2), i0, i1)
        show(o, i0 if i0 > 1 else None, i1 if i1 < S["N"] else None)


# ------------------------------------------------------------------ crane and bridge
def lattice(L_, w=0.9, h=0.9, r=0.045, bays=8, mat=None, parent=None, loc=(0, 0, 0), top=True):
    """rectangular truss along +x starting at loc"""
    e = empty(loc, "Lattice", parent)
    m = mat or M("CraneY", (0.95, 0.70, 0.08), 0.45, coat=0.2)
    c = [(y, z) for y in (-w / 2, w / 2) for z in (0, h)]
    for y, z in c:
        tube([(0, y, z), (L_, y, z)], r * 1.3, m, e, 6)
    d = L_ / bays
    for k in range(bays + 1):
        x = k * d
        for y in (-w / 2, w / 2):
            tube([(x, y, 0), (x, y, h)], r, m, e, 5)
            if k < bays:
                a, b = ((x, y, 0), (x + d, y, h)) if k % 2 == 0 else ((x, y, h), (x + d, y, 0))
                tube([a, b], r, m, e, 5)
        for z in (0, h):
            tube([(x, -w / 2, z), (x, w / 2, z)], r, m, e, 5)
    return e


def crane(loc=(0, 0, 0), rz=0, s=1.0, boom=11.0, angle=52, parent=None):
    """mobile crane; boom points to +x of its turret. r['hook'] is the moving hook, r['boom'] the boom empty"""
    r = root(loc, rz, s, parent, "Crane")
    y, dk = M("CraneY", (0.95, 0.70, 0.08), 0.45, coat=0.2), M("Dark", (0.06, 0.06, 0.07), 0.6)
    box((7.0, 2.4, 0.55), (0, 0, 1.0), y, 0.06, parent=r)
    box((1.7, 2.3, 1.5), (3.4, 0, 1.55), y, 0.12, parent=r)
    box((0.05, 1.9, 0.75), (4.27, 0, 1.85), M("Glass", (0.05, 0.07, 0.09), 0.06, 0.6, coat=1.0), 0.02, parent=r)
    for x in (-2.8, -1.6, 1.4, 2.9):
        for sy in (-1, 1):
            w = wheel(0.52, 0.42, r, (x, sy * 1.0, 0.52))
            w.rotation_euler.z = math.radians(90)
            w["r"] = 0.52
    for x in (-3.2, 2.2):
        for sy in (-1, 1):
            box((0.25, 1.3, 0.22), (x, sy * 1.7, 0.75), dk, 0.03, parent=r)
            box((0.14, 0.14, 0.75), (x, sy * 2.3, 0.4), ST(), 0.01, parent=r)
            box((0.6, 0.6, 0.06), (x, sy * 2.3, 0.03), dk, 0.01, parent=r)
    t = empty((-0.8, 0, 1.3), "Turret", r)
    cyl(0.9, 0.2, (0, 0, 0.08), dk, parent=t)
    box((2.6, 2.2, 1.1), (-0.8, 0, 0.75), y, 0.10, parent=t)
    box((1.3, 0.9, 1.35), (0.6, -0.95, 0.95), M("Glass", (0.05, 0.07, 0.09), 0.06, 0.6, coat=1.0), 0.06, parent=t)
    b = empty((0.0, 0.25, 1.0), "Boom", t)
    b.rotation_euler.y = -math.radians(angle)
    lattice(boom, 0.55, 0.6, 0.035, 11, y, b, (0, 0, -0.3))
    tip = empty((boom, 0, 0), "Tip", b)
    r["turret"], r["boom"], r["tip"] = t.name, b.name, tip.name
    return r


def truss_bridge(L_=9.0, w=2.4, h=1.7, parent=None, loc=(0, 0, 0), col=(0.50, 0.27, 0.17)):
    """rusty steel footbridge along x, centred"""
    r = root(loc, 0, 1, parent, "Bridge")
    m = _mat("Rust", lambda: noise_mat("Rust", (0.34, 0.17, 0.10), col, 3.0, 0.7, 0.3, 0.3, 30, metal=0.35))
    x0 = -L_ / 2
    n = 6
    d = L_ / n
    for sy in (-1, 1):
        y = sy * w / 2
        box((L_, 0.16, 0.24), (0, y, 0.0), m, 0.01, parent=r)
        box((L_ - 2 * d * 0.5, 0.14, 0.16), (0, y, h), m, 0.01, parent=r)
        for k in range(n + 1):
            x = x0 + k * d
            if 0 < k < n:
                box((0.12, 0.12, h), (x, y, h / 2), m, 0.01, parent=r)
        for k in range(n):
            a, b = (x0 + k * d, 0), (x0 + (k + 1) * d, h)
            if k == 0:
                a, b = (x0, 0), (x0 + d * 0.5, h)
            elif k == n - 1:
                a, b = (x0 + L_ - d * 0.5, h), (x0 + L_, 0)
            elif k >= n // 2:
                a, b = (x0 + k * d, h), (x0 + (k + 1) * d, 0)
            tube([(a[0], y, a[1]), (b[0], y, b[1])], 0.055, m, r, 6)
    for k in range(13):
        box((0.12, w, 0.10), (x0 + k * L_ / 12, 0, -0.05), m, 0.01, parent=r)
    w_ = wood("PlankW", (0.36, 0.27, 0.19), (0.50, 0.40, 0.29), 0.9, 0)
    for k in range(int(L_ / 0.24)):
        box((0.20, w - 0.25, 0.05), (x0 + 0.13 + k * 0.24, 0, 0.13), w_, 0.008, parent=r)
    return r


# ------------------------------------------------------------------ palace
def panel_wall(L_, h=4.0, loc=(0, 0, 0), rz=0, parent=None, n=5, col=None, trim=None, skip=()):
    """oak panelled wall along x, visible side -y, origin = bottom centre"""
    r = root(loc, rz, 1, parent, "PanelW")
    m = col or wood("Oak", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 0.35, 0.35)
    g = trim or m
    d = L_ / n
    for k in range(n):
        if k in skip:
            continue
        x = -L_ / 2 + (k + 0.5) * d
        box((d, 0.10, h), (x, 0.05, h / 2), m, 0, parent=r)
        for z0, z1 in ((0.32, 1.05), (1.25, h - 0.45)):
            zc, zh = (z0 + z1) / 2, z1 - z0
            W_ = d - 0.36
            for (sx, sz, px, pz) in ((W_ + 0.10, 0.07, 0, z0), (W_ + 0.10, 0.07, 0, z1), (0.07, zh + 0.10, -W_ / 2, zc), (0.07, zh + 0.10, W_ / 2, zc)):
                box((sx, 0.05, sz), (x + px, -0.015, pz), g, 0.018, parent=r)
            box((W_ - 0.16, 0.03, zh - 0.16), (x, -0.012, zc), m, 0.012, parent=r)
    full = [k for k in range(n) if k not in skip]
    for z, hh, dd in ((0.09, 0.18, 0.07), (1.15, 0.09, 0.06), (h - 0.14, 0.12, 0.08), (h - 0.02, 0.14, 0.16)):
        for k in full:
            box((d, dd, hh), (-L_ / 2 + (k + 0.5) * d, -dd / 2 + 0.01, z), g, 0.015, parent=r)
    return r


def palace_door(loc=(0, 0, 0), rz=0, w=1.6, h=2.9, parent=None, col=(0.93, 0.91, 0.86), double=True, gilded=True):
    """door leaves in r['l'], r['r'] (hinged empties)"""
    r = root(loc, rz, 1, parent, "PDoor")
    m = M(f"PD{col}", col, 0.4, 0.4, coat=0.3)
    g = G() if gilded else m
    for sx in (-1, 1):
        box((0.18, 0.16, h + 0.1), (sx * (w / 2 + 0.09), 0, h / 2), m, 0.02, parent=r)
        L = empty((sx * w / 2, 0, 0), "Leaf", r)
        ww = w / 2
        box((ww, 0.06, h), (-sx * ww / 2, 0, h / 2), m, 0.01, parent=L)
        for z0, z1 in ((0.25, 1.05), (1.25, h - 0.2)):
            zc, zh = (z0 + z1) / 2, z1 - z0
            for (a, b, px, pz) in ((ww * 0.72, 0.035, 0, z0), (ww * 0.72, 0.035, 0, z1), (0.035, zh, -ww * 0.36, zc), (0.035, zh, ww * 0.36, zc)):
                box((a, 0.09, b), (-sx * ww / 2 + px, 0, pz), g, 0.01, parent=L)
        sphere(0.035, (-sx * (ww - 0.07), -0.07, 1.08), G(), L, 16)
        r["l" if sx < 0 else "r"] = L.name
    box((w + 0.55, 0.22, 0.24), (0, 0, h + 0.14), m, 0.03, parent=r)
    box((w + 0.75, 0.30, 0.08), (0, 0, h + 0.30), g, 0.02, parent=r)
    return r


def iron_gate(loc=(0, 0, 0), rz=0, w=4.6, h=3.0, parent=None):
    """two wrought-iron leaves (r['l'], r['r']) between stone piers"""
    r = root(loc, rz, 1, parent, "Gate")
    st = _mat("StoneP", lambda: noise_mat("StoneP", (0.58, 0.53, 0.42), (0.74, 0.68, 0.55), 1.8, 0.9, 0.1, 0.4, 20))
    ir, g = M("Iron", (0.05, 0.05, 0.055), 0.45, 0.5, 0.6), G()
    for sx in (-1, 1):
        x = sx * (w / 2 + 0.5)
        box((0.9, 0.9, h + 0.3), (x, 0, (h + 0.3) / 2), st, 0.03, parent=r)
        box((1.12, 1.12, 0.18), (x, 0, h + 0.38), st, 0.03, parent=r)
        box((1.08, 1.08, 0.35), (x, 0, 0.17), st, 0.03, parent=r)
        sphere(0.34, (x, 0, h + 0.80), st, r, 28)
        L = empty((sx * w / 2, 0, 0), "GLeaf", r)
        ww = w / 2 - 0.04
        n = 9
        for z in (0.18, 1.15, h - 0.35):
            box((ww, 0.05, 0.06), (-sx * ww / 2, 0, z), ir, 0.008, parent=L)
        for k in range(n + 1):
            xx = -sx * ww * k / n
            top = h - 0.1 + 0.28 * math.sin(math.pi / 2 * k / n)
            cyl(0.018 if 0 < k < n else 0.035, top - 0.08, (xx, 0, (top + 0.08) / 2), ir, parent=L, n=10)
            lathe([(0.03, 0), (0.034, 0.03), (0.002, 0.15)], (xx, 0, top), g, (0, 0, 0), L, 10, "Spike")
        for k in range(3):
            cx = -sx * ww * (0.18 + 0.32 * k)
            pts = [(cx + 0.24 * math.cos(a), 0, 0.66 + 0.30 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
            tube(pts, 0.014, ir, L, 6, True)
        r["l" if sx < 0 else "r"] = L.name
    return r


def chandelier(loc, s=1.0, parent=None, lit=True):
    r = root(loc, 0, s, parent, "Chand")
    g = G()
    cyl(0.012, 1.2, (0, 0, 0.75), g, parent=r, n=10)
    lathe([(0.02, 0.2), (0.09, 0.12), (0.05, 0.02), (0.11, -0.10), (0.02, -0.20)], (0, 0, 0), g, (0, 0, 0), r, 24)
    fl = EM("Flame", (1.0, 0.78, 0.42), 14 if lit else 0.5)
    for ring, n, R_, z in ((0, 8, 0.62, 0.0), (1, 5, 0.36, 0.28)):
        for k in range(n):
            a = 2 * math.pi * k / n + ring * 0.3
            c, s_ = math.cos(a), math.sin(a)
            pts = [(c * R_ * t, s_ * R_ * t, z - 0.16 * math.sin(math.pi * t) + 0.05 * t) for t in np.linspace(0.1, 1, 9)]
            tube(pts, 0.012, g, r, 6)
            cyl(0.014, 0.10, (c * R_, s_ * R_, z + 0.10), M("Candle", (0.95, 0.93, 0.86), 0.6), parent=r, n=10)
            sphere(0.020, (c * R_, s_ * R_, z + 0.175), fl, r, 10, 1, 1, 1.7)
    return r


# ------------------------------------------------------------------ stone, bank, city bits
def stone(name="Stone", a=(0.62, 0.60, 0.55), b=(0.76, 0.74, 0.69)):
    return _mat(name, lambda: noise_mat(name, a, b, 2.2, 0.85, 0.15, 0.3, 26, dist=0.01))


def pedestal(loc=(0, 0, 0), h=2.6, w=1.5, parent=None, mat=None, plaque=None):
    r = root(loc, 0, 1, parent, "Pedestal")
    m = mat or stone("PedS", (0.52, 0.50, 0.48), (0.66, 0.64, 0.61))
    box((w * 1.7, w * 1.7, 0.25), (0, 0, 0.125), m, 0.02, parent=r)
    box((w * 1.4, w * 1.4, 0.25), (0, 0, 0.375), m, 0.02, parent=r)
    box((w, w, h - 0.9), (0, 0, 0.5 + (h - 0.9) / 2), m, 0.015, parent=r)
    box((w * 1.18, w * 1.18, 0.14), (0, 0, h - 0.33), m, 0.03, parent=r)
    box((w * 1.28, w * 1.28, 0.26), (0, 0, h - 0.13), m, 0.03, parent=r)
    if plaque is not None:
        box((w * 0.72, 0.03, 0.42), (0, -w / 2 - 0.012, 1.25), _mat("BrzP", lambda: flat_mat("BrzP", (0.42, 0.29, 0.15), 0.35, 0.5, metal=1.0)), 0.01, parent=r)
        if plaque:
            text(plaque, (0, -w / 2 - 0.032, 1.18), 0.18, M("PlT", (0.92, 0.80, 0.52), 0.4), parent=r)
    return r


def bank(loc=(0, 0, 0), rz=0, s=1.0, sign="BANK", parent=None, col=((0.70, 0.66, 0.58), (0.82, 0.78, 0.70)), n=6):
    """classical bank front facing -y, about 9 x 5 x 6 m"""
    r = root(loc, rz, s, parent, "Bank")
    m = stone(f"BankS{col[0]}", *col)
    for k in range(4):
        box((10.2 - 0.5 * k, 5.6 - 0.5 * k, 0.18), (0, 0.1 * k, 0.09 + 0.18 * k), m, 0.01, parent=r)
    box((8.6, 3.6, 4.2), (0, 0.8, 2.8), m, 0.02, parent=r)
    for k in range(n):
        x = -3.9 + 7.8 * k / (n - 1)
        lathe([(0.34, 0.72), (0.34, 0.86), (0.27, 0.92), (0.25, 2.6), (0.215, 4.45), (0.27, 4.52), (0.33, 4.60), (0.33, 4.74)], (x, -1.65, 0), m, (0, 0, 0), r, 24, "Col", True, auto=True)
        box((0.74, 0.74, 0.10), (x, -1.65, 4.78), m, 0.01, parent=r)
        box((0.74, 0.74, 0.10), (x, -1.65, 0.74), m, 0.01, parent=r)
    box((9.0, 4.6, 0.62), (0, 0.1, 5.14), m, 0.02, parent=r)
    box((9.3, 4.9, 0.14), (0, 0.1, 5.50), m, 0.02, parent=r)
    extrude([(-4.7, 0), (4.7, 0), (0, 1.35)], 4.8, (0, 2.5, 5.55), m, (90, 0, 0), r)
    if sign:
        text(sign, (0, -2.22, 4.93), 0.42, M("Ink", (0.03, 0.03, 0.035), 0.6), ext=0.02, parent=r)
    dk = M("DoorD", (0.10, 0.07, 0.05), 0.4, coat=0.4)
    box((1.5, 0.1, 2.5), (0, -1.02, 1.97), dk, 0.02, parent=r)
    gl = M("WinD", (0.16, 0.22, 0.28), 0.1, 0.6, coat=0.8)
    for x in (-3.1, -1.6, 1.6, 3.1):
        box((0.75, 0.08, 1.6), (x, -1.02, 2.3), gl, 0.01, parent=r)
    return r


def lamp_post(loc, parent=None, s=1.0, power=0, col=(1.0, 0.75, 0.42)):
    r = root(loc, 0, s, parent, "Lamp")
    ir = M("Iron", (0.05, 0.05, 0.055), 0.45, 0.5, 0.6)
    lathe([(0.12, 0), (0.12, 0.25), (0.06, 0.35), (0.045, 2.9), (0.07, 3.0)], (0, 0, 0), ir, (0, 0, 0), r, 16)
    lathe([(0.08, 3.02), (0.15, 3.38)], (0, 0, 0), EM("LampG", col, 6), (0, 0, 0), r, 6, "LG", True, smooth=False)
    lathe([(0.19, 3.38), (0.02, 3.58)], (0, 0, 0), ir, (0, 0, 0), r, 6, "LC", True, smooth=False)
    if power:
        light("POINT", (loc[0], loc[1], loc[2] + 3.2 * s), power, 0.12, col)
    return r


# ------------------------------------------------------------------ prison
def cell(w=3.0, d=3.4, h=2.8, parent=None, y0=0.0, bars=True, door=None, bed=True):
    """prison cell behind bars at y = y0"""
    r = root((0, y0, 0), 0, 1, parent, "Cell")
    c = _mat("CellW", lambda: noise_mat("CellW", (0.36, 0.38, 0.38), (0.52, 0.54, 0.53), 1.6, 0.9, 0.15, 0.35, 22))
    fl = concrete()
    box((w + 6, d + 5, 0.1), (0, d / 2 - 2.0, -0.05), fl, 0, parent=r)
    box((w, 0.2, h), (0, d + 0.1, h / 2), c, 0, parent=r)
    for sx in (-1, 1):
        box((0.2, d, h), (sx * (w / 2 + 0.1), d / 2, h / 2), c, 0, parent=r)
        box((3, 0.2, h), (sx * (w / 2 + 1.7), 0.1, h / 2), c, 0, parent=r)
    box((w + 6, d, 0.2), (0, d / 2, h + 0.1), c, 0, parent=r)
    ir = M("BarI", (0.16, 0.17, 0.18), 0.35, 0.5, 0.8)
    if bars:
        n = int(w / 0.14)
        D = empty((-0.45, 0, 0), "CDoor", r)
        for k in range(n + 1):
            x = -w / 2 + w * k / n
            p = D if (-0.46 < x < 0.46) else r
            cyl(0.016, h, (x - (p.location.x if p is D else 0), 0, h / 2), ir, parent=p, n=10)
        for z in (0.06, 1.05, 2.05, h - 0.05):
            box((w / 2 - 0.46, 0.05, 0.05), (-(w / 2 + 0.46) / 2, 0, z), ir, 0.004, parent=r)
            box((w / 2 - 0.46, 0.05, 0.05), ((w / 2 + 0.46) / 2, 0, z), ir, 0.004, parent=r)
            box((0.92, 0.05, 0.05), (0.45, 0, z), ir, 0.004, parent=D)
        box((0.10, 0.07, 0.24), (0.84, 0, 1.15), ir, 0.01, parent=D)
        r["door"] = D.name
    if bed:
        mt = M("Mattress", (0.40, 0.44, 0.50), 0.9, 0.1)
        box((0.82, 1.95, 0.06), (-w / 2 + 0.45, d - 1.1, 0.44), ir, 0.01, parent=r)
        box((0.80, 1.90, 0.14), (-w / 2 + 0.45, d - 1.1, 0.54), mt, 0.05, parent=r)
        box((0.62, 0.36, 0.12), (-w / 2 + 0.45, d - 0.36, 0.66), M("Pillow", (0.78, 0.79, 0.80), 0.95, 0.1), 0.055, parent=r)
        for sx in (0.06, 0.84):
            for y in (d - 2.0, d - 0.2):
                box((0.05, 0.05, 0.42), (-w / 2 + sx, y, 0.21), ir, 0.004, parent=r)
        st = ST(0.35)
        toilet((w / 2 - 0.5, d - 0.75, 0), 0, 0.95, st, r, False)
        box((0.45, 0.36, 0.14), (w / 2 - 0.4, d - 1.9, 0.86), st, 0.04, parent=r)
        # barred window
        box((0.7, 0.06, 0.55), (0, d - 0.01, 2.1), EM("CellSky", (0.62, 0.78, 0.98), 2.2), 0, parent=r)
        for k in range(5):
            cyl(0.014, 0.55, (-0.28 + 0.14 * k, d - 0.05, 2.1), ir, parent=r, n=8)
    return r


# ------------------------------------------------------------------ casino
def roulette(loc=(0, 0, 0), s=1.0, parent=None):
    """wheel in r['wheel']; about 0.9 m across at s = 1"""
    r = root(loc, 0, s, parent, "Roulette")
    w = wood("RouW", (0.26, 0.11, 0.05), (0.42, 0.20, 0.09), 0.18, 0.9)
    lathe([(0.02, 0), (0.44, 0), (0.46, 0.03), (0.46, 0.13), (0.445, 0.145), (0.42, 0.135), (0.335, 0.075), (0.30, 0.066)], (0, 0, 0), w, (0, 0, 0), r, 96, "Bowl", False, auto=True)
    for k in range(8):
        a = 2 * math.pi * k / 8
        o = box((0.035, 0.012, 0.006), (0.375 * math.cos(a), 0.375 * math.sin(a), 0.107), G(), 0.003, (0, -35, math.degrees(a) + (90 if k % 2 else 0)), r)
    wh = empty((0, 0, 0.062), "RWheel", r)
    red, blk, grn = M("RoR", (0.72, 0.04, 0.05), 0.3, coat=0.5), M("RoB", (0.02, 0.02, 0.022), 0.3, coat=0.5), M("RoG", (0.03, 0.42, 0.14), 0.3, coat=0.5)
    nums = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]
    V, F, I = [], [], []
    for k in range(37):
        a0, a1 = 2 * math.pi * k / 37, 2 * math.pi * (k + 1) / 37
        for r0, z0, r1, z1 in ((0.298, 0.006, 0.245, 0.0), (0.245, 0.0, 0.238, -0.022), (0.238, -0.022, 0.195, -0.022), (0.195, -0.022, 0.185, 0.004)):
            i = len(V)
            V += [(r0 * math.cos(a0), r0 * math.sin(a0), z0), (r0 * math.cos(a1), r0 * math.sin(a1), z0), (r1 * math.cos(a1), r1 * math.sin(a1), z1), (r1 * math.cos(a0), r1 * math.sin(a0), z1)]
            F.append((i, i + 1, i + 2, i + 3))
            I.append(2 if k == 0 else (0 if k % 2 else 1))
        a = (a0 + a1) / 2
        box((0.052, 0.003, 0.024), (0.219 * math.cos(a0), 0.219 * math.sin(a0), -0.012), G(), 0, (0, 0, math.degrees(a0)), wh)
        t = text(str(nums[k]), (0.272 * math.cos(a), 0.272 * math.sin(a), 0.0055), 0.026, M("White", (0.95, 0.95, 0.95), 0.5), (0, 0, math.degrees(a) - 90), ext=0.0004, parent=wh, valign="CENTER")
    mesh("Pock", V, F, None, smooth=False, parent=wh, mats=[red, blk, grn], idx=I)
    lathe([(0.300, 0.004), (0.303, 0.010), (0.297, 0.008)], (0, 0, 0), G(), (0, 0, 0), wh, 96, "Rg", False)
    lathe([(0.187, 0.006), (0.12, 0.020), (0.05, 0.045), (0.03, 0.055)], (0, 0, 0), w, (0, 0, 0), wh, 64, "Cone", False)
    lathe([(0.045, 0.045), (0.035, 0.07), (0.018, 0.09), (0.03, 0.115), (0.016, 0.14), (0.002, 0.15)], (0, 0, 0), G(), (0, 0, 0), wh, 32, "Spin", True)
    for k in range(4):
        a = math.pi / 2 * k + 0.3
        tube([(0, 0, 0.105), (0.10 * math.cos(a), 0.10 * math.sin(a), 0.085)], 0.007, G(), wh, 8)
        sphere(0.013, (0.10 * math.cos(a), 0.10 * math.sin(a), 0.085), G(), wh, 14)
    r["wheel"] = wh.name
    return r


def chips(loc, n=8, col=(0.75, 0.05, 0.07), parent=None, seed=1, s=1.0):
    r = root(loc, 0, s, parent, "Chips")
    rnd = random.Random(seed)
    m, w = M(f"Chip{col}", col, 0.4, 0.4), M("ChipW", (0.94, 0.93, 0.90), 0.4)
    for k in range(n):
        e = empty((rnd.uniform(-0.002, 0.002), rnd.uniform(-0.002, 0.002), 0.0036 * k), "Chip", r)
        e.rotation_euler.z = rnd.uniform(0, 6)
        cyl(0.0195, 0.0034, (0, 0, 0.0017), m, parent=e, n=36, bevel=0.0004)
        for j in range(6):
            a = 2 * math.pi * j / 6
            box((0.0040, 0.0075, 0.00355), (0.0178 * math.cos(a), 0.0178 * math.sin(a), 0.0017), w, 0, (0, 0, math.degrees(a)), e)
        if k == n - 1:
            cyl(0.0110, 0.0002, (0, 0, 0.0035), w, parent=e, n=30)
    return r


# ------------------------------------------------------------------ small evidence things
def handcuffs(loc=(0, 0, 0), s=1.0, rot=(0, 0, 0), parent=None, gap=0.10):
    r = root(loc, 0, s, parent, "Cuffs")
    r.rotation_euler = tuple(math.radians(a) for a in rot)
    m = ST(0.18)
    for sx in (-1, 1):
        cx = sx * gap
        pts = [(cx + 0.036 * math.cos(a), 0.031 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 44, endpoint=False)]
        tube(pts, 0.0048, m, r, 10, True)
        box((0.022, 0.030, 0.012), (cx - sx * 0.036, 0, 0), m, 0.004, parent=r)
    n = 5
    for k in range(n):
        x = -gap + 0.050 + (2 * gap - 0.10) * (k + 0.5) / n
        pts = [(0.0085 * math.cos(a), 0.0052 * math.sin(a), 0) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
        o = tube(pts, 0.0017, m, r, 6, True, loc=(x, 0, 0))
        o.rotation_euler.x = math.radians(90 * (k % 2))
    return r


def tag_yellow(num="1", loc=(0, 0, 0), s=1.0, rz=0, parent=None):
    """folded yellow evidence marker"""
    r = root(loc, rz, s, parent, "EvTag")
    m = M("EvY", (0.98, 0.80, 0.05), 0.5)
    for sg in (-1, 1):
        box((0.10, 0.003, 0.125), (0, sg * 0.022, 0.058), m, 0.001, (sg * 20, 0, 0), r)
    text(num, (0, -0.0385, 0.030), 0.085, M("Ink", (0.03, 0.03, 0.035), 0.6), (70, 0, 0), ext=0.0004, parent=r)
    return r


def dna(loc=(0, 0, 0), h=2.4, r_=0.30, turns=2.2, parent=None, c0=(0.20, 0.55, 1.0), c1=(1.0, 0.30, 0.35), n=26, em=1.2):
    r = root(loc, 0, 1, parent, "DNA")
    a_, b_ = EM("DnaA", c0, em), EM("DnaB", c1, em)
    w_ = EM("DnaW", (0.85, 0.90, 1.0), em * 0.7)
    P, Q = [], []
    for k in range(n * 3 + 1):
        t = k / (n * 3)
        a = 2 * math.pi * turns * t
        P.append((r_ * math.cos(a), r_ * math.sin(a), h * t))
        Q.append((-r_ * math.cos(a), -r_ * math.sin(a), h * t))
    tube(P, r_ * 0.10, a_, r, 10)
    tube(Q, r_ * 0.10, b_, r, 10)
    for k in range(1, n):
        i = 3 * k
        tube([P[i], Q[i]], r_ * 0.045, w_, r, 6)
    return r


def police_hat(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    r = root(loc, rz, s, parent, "PHat")
    nv, bk = M("PHn", (0.045, 0.065, 0.16), 0.75, 0.2), M("PHb", (0.015, 0.015, 0.02), 0.25, 0.5, coat=0.8)
    rings = []
    for f, z, fr in ((0.96, 0.0, 0), (0.97, 0.045, 0), (1.0, 0.055, 0.05), (1.26, 0.105, 0.35), (1.24, 0.120, 0.40), (1.05, 0.132, 0.35), (0.5, 0.138, 0.2)):
        rings.append([(0.088 * f * math.cos(a), 0.100 * f * math.sin(a), z + (0.020 * fr * -math.sin(a))) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
    loft(rings, nv, parent=r, sub=1, name="Crown")
    lathe([(0.0865, 0.004), (0.0875, 0.040)], (0, 0, 0), bk, (0, 0, 0), r, 48, "Band", False, 1, 1.12)
    V, F = [], []
    for i in range(25):
        a = math.radians(-90 - 66 + 132 * i / 24)
        for q, z in ((0.0, 0.010), (0.55, 0.000), (1.0, -0.022)):
            rr = 1 + 0.52 * q * max(0.0, math.cos(math.radians(-66 + 132 * i / 24) * 1.25))
            V.append((0.088 * rr * math.cos(a), 0.100 * rr * math.sin(a), z))
    for i in range(24):
        for j in range(2):
            F.append((3 * i + j, 3 * i + 3 + j, 3 * i + 4 + j, 3 * i + 1 + j))
    mesh("Peak", V, F, bk, parent=r, solid=0.003)
    st = [(0.020 * (1 if k % 2 == 0 else 0.62) * math.sin(math.pi * k / 7), 0.020 * (1 if k % 2 == 0 else 0.62) * math.cos(math.pi * k / 7)) for k in range(14)]
    extrude(st[::-1], 0.004, (0, -0.112, 0.082), _mat("Silver", lambda: flat_mat("Silver", (0.85, 0.86, 0.90), 0.2, 0.5, metal=1.0)), (72, 0, 0), r)
    return r


def flashlight(P, side="R", power=900, spot=34, tgt_len=1.0, loc=(0.0, 0.09, 0.03), col=(1.0, 0.93, 0.78)):
    """torch in a person's hand; the beam follows the lower arm"""
    e = empty((0, 0, 0), "Torch")
    m = M("TorchM", (0.05, 0.05, 0.055), 0.4, 0.5, 0.4)
    cyl(0.016, 0.16, (0, 0, 0), m, (90, 0, 0), e, 18)
    cyl(0.026, 0.05, (0, 0.10, 0), m, (90, 0, 0), e, 18)
    cyl(0.022, 0.004, (0, 0.127, 0), EM("TorchL", col, 40), (90, 0, 0), e, 18)
    L_ = light("SPOT", (0, 0.13, 0), power, 0.03, col, None, spot, 0.35)
    L_.parent = e
    L_.rotation_euler = (math.radians(90), 0, 0)
    P.attach(e, f"wrist.{side}", loc, (0, 0, 0))
    return e


# ------------------------------------------------------------------ relief maps
_GEO = None


def country_polys(names, res=None):
    """list of exterior rings [(lon, lat)] of the named countries (Natural Earth, public domain)"""
    global _GEO
    if _GEO is None:
        _GEO = json.load(open(os.path.join(R, "assets", "geo", "ne_50m_countries.geojson")))["features"]
    out = []
    for f in _GEO:
        p = f["properties"]
        n = p.get("ADMIN") or p.get("admin") or p.get("NAME") or p.get("name")
        if n in names:
            g = f["geometry"]
            for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
                out.append(poly[0])
    return out


def _thin(P, eps):
    """drop points closer than eps to the last kept one"""
    out = [P[0]]
    for q in P[1:]:
        if math.hypot(q[0] - out[-1][0], q[1] - out[-1][1]) >= eps:
            out.append(q)
    if len(out) > 3 and math.hypot(out[0][0] - out[-1][0], out[0][1] - out[-1][1]) < eps:
        out.pop()
    return out


def relief(names, lon0, lat0, k=0.12, h=0.25, mat=None, parent=None, loc=(0, 0, 0), min_area=0.6, bevel=None, side=None, cdt=False):
    """countries as a raised plate; k = metres per degree of latitude"""
    r = root(loc, 0, 1, parent, "Relief")
    c = math.cos(math.radians(lat0))
    bv = bevel if bevel is not None else min(0.012, 0.045 * k)
    for ring in country_polys(names):
        P = np.array(ring)[:-1]
        P = np.stack([(P[:, 0] - lon0) * c * k, (P[:, 1] - lat0) * k], 1)
        a = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - P[:, 1] * np.roll(P[:, 0], -1))
        if abs(a) < min_area * k * k:
            continue
        if a < 0:
            P = P[::-1]
        P = np.array(_thin([tuple(q) for q in P], max(1.2 * bv, 0.06 * k)))
        n = len(P)
        if n < 4:
            continue
        # small chamfer: the top ring moved inwards along the averaged normal
        d1 = P - np.roll(P, 1, 0)
        d2 = np.roll(P, -1, 0) - P
        n1 = np.stack([-d1[:, 1], d1[:, 0]], 1) / np.maximum(np.hypot(*d1.T), 1e-9)[:, None]
        n2 = np.stack([-d2[:, 1], d2[:, 0]], 1) / np.maximum(np.hypot(*d2.T), 1e-9)[:, None]
        nn = n1 + n2
        nn /= np.maximum(np.hypot(*nn.T), 0.7)[:, None]
        T_ = P + nn * bv * 0.55
        V = [(x, y, 0.0) for x, y in P] + [(x, y, h - bv) for x, y in P] + [(x, y, h) for x, y in T_]
        F = [tuple(2 * n + i for i in range(n))]
        if cdt:                                                               # clean triangles also where the moved outline crosses itself
            from mathutils import Vector as Vc
            from mathutils.geometry import delaunay_2d_cdt
            vo, _, fo, *_ = delaunay_2d_cdt([Vc(q) for q in T_], [], [list(range(n))], 1, 1e-6)
            b0 = len(V)
            V += [(q.x, q.y, h) for q in vo]
            F = [tuple(b0 + i for i in t) for t in fo]
        for i in range(n):
            j = (i + 1) % n
            F += [(i, j, n + j, n + i), (n + i, n + j, 2 * n + j, 2 * n + i)]
        me = bpy.data.meshes.new("Land")
        me.from_pydata(V, [], F)
        me.validate()
        me.materials.append(mat)
        o = link(bpy.data.objects.new("Land", me))
        o.parent = r
    return r


def shelf_shoes(nx=26, nz=7, loc=(0, 0, 0), rz=0, parent=None, seed=1, dx=0.24, dz=0.34, cols=None):
    """open shelf with pairs of pumps (shared meshes)"""
    r = root(loc, rz, 1, parent, "Shelf")
    w = M("ShelfW", (0.93, 0.91, 0.87), 0.4, 0.3)
    W_ = nx * dx
    for j in range(nz + 1):
        box((W_ + 0.06, 0.36, 0.025), (0, 0.10, j * dz + 0.10), w, 0.004, parent=r)
    for sx in (-1, 0, 1):
        box((0.03, 0.36, nz * dz + 0.1), (sx * W_ / 2, 0.10, nz * dz / 2 + 0.10), w, 0.004, parent=r)
    box((W_, 0.02, nz * dz + 0.1), (0, 0.29, nz * dz / 2 + 0.1), M("ShelfB", (0.80, 0.77, 0.72), 0.7), 0, parent=r)
    rnd = random.Random(seed)
    C = cols or [(0.75, 0.05, 0.10), (0.03, 0.03, 0.035), (0.92, 0.90, 0.86), (0.10, 0.18, 0.55), (0.85, 0.62, 0.20), (0.62, 0.10, 0.42), (0.08, 0.45, 0.35), (0.80, 0.45, 0.50), (0.45, 0.24, 0.12)]
    for j in range(nz):
        for i in range(nx):
            c = rnd.choice(C)
            for sx in (-1, 1):
                heel((-W_ / 2 + (i + 0.5) * dx + sx * 0.048, 0.08, j * dz + 0.114), rnd.uniform(-4, 4), 1.0, c, r)
    return r


def cash_bag(loc=(0, 0, 0), s=1.0, parent=None, seed=1, col=(0.10, 0.11, 0.13)):
    """duffel bag stuffed with banknotes, zip open"""
    r = root(loc, seed * 23, s, parent, "Duffel")
    m = _mat(f"Duf{col}", lambda: noise_mat(f"Duf{col}", tuple(c * 0.8 for c in col), col, 9, 0.85, 0.2, 0.6, 24, dist=0.02))
    rings = []
    for t in np.linspace(0, 1, 13):
        x = -0.36 + 0.72 * t
        k = min(1.0, math.sin(math.pi * min(1, max(0, t * 0.94 + 0.03))) ** 0.35)
        ring = []
        for a in np.linspace(-0.35 * math.pi, 1.35 * math.pi, 22):
            y, z = 0.17 * k * math.cos(a), 0.15 + 0.155 * k * math.sin(a)
            ring.append((x, y, max(0.004, z)))
        rings.append(ring[::-1])
    loft(rings, m, parent=r, cap=True, closed=True, sub=1)
    rnd = random.Random(seed)
    for k in range(9):
        b = bundle((rnd.uniform(-0.24, 0.24), rnd.uniform(-0.06, 0.06), 0.27 + rnd.uniform(0, 0.05)), rnd.uniform(0, 180), 1.0, r)
        b.rotation_euler.x = rnd.uniform(-0.5, 0.5)
        b.rotation_euler.y = rnd.uniform(-0.5, 0.5)
    for sy in (-1, 1):
        tube([(-0.16, sy * 0.12, 0.24), (-0.12, sy * 0.16, 0.36), (0.12, sy * 0.16, 0.36), (0.16, sy * 0.12, 0.24)], 0.011, m, r, 8)
    return r


def tree_round(loc, s=1.0, seed=1, parent=None, cols=((0.12, 0.30, 0.09), (0.30, 0.52, 0.18)), leaves=1500, leaf=1.0):
    """leafy tree from leaf cards on a noisy crown"""
    r = root(loc, seed * 41, s, parent, "Tree")
    rnd = random.Random(seed)
    bark = _mat("PineB", lambda: noise_mat("PineB", (0.16, 0.11, 0.08), (0.28, 0.20, 0.15), 6, 0.95, 0.1, 0.8, 18, dist=0.05))
    cyl(0.16, 2.2, (0, 0, 1.1), bark, parent=r, n=12, r2=0.09)
    lf = _mat(f"Lf{cols}", lambda: noise_mat(f"Lf{cols}", cols[0], cols[1], 2.2, 0.8, 0.2))
    V, F = [], []
    for k in range(leaves):
        a, u = rnd.uniform(0, 6.283), rnd.uniform(-1, 1)
        q = (1 - u * u) ** 0.5
        rr = 1.35 * rnd.uniform(0.72, 1.08) * (1 + 0.16 * math.sin(3 * a + seed) + 0.12 * math.sin(5 * u + 2 * a))
        c = Vector((rr * q * math.cos(a), rr * q * math.sin(a), 3.0 + 1.05 * rr * u))
        nn = Vector((q * math.cos(a) + rnd.uniform(-.5, .5), q * math.sin(a) + rnd.uniform(-.5, .5), u + rnd.uniform(-.2, .8))).normalized()
        t = nn.orthogonal().normalized()
        b = nn.cross(t)
        w = rnd.uniform(0.09, 0.17) * leaf
        i = len(V)
        V += [c + t * w, c + b * w * 0.6, c - t * w, c - b * w * 0.6]
        F.append((i, i + 1, i + 2, i + 3))
    mesh("Leaves", V, F, lf, parent=r, smooth=False)
    return r


def mound(loc, rx, ry, h, kind="dirt", parent=None, seed=1, clods=10):
    """loose round pile of earth with a few clods around it"""
    cols = {"sand": ((0.90, 0.82, 0.66), (0.97, 0.91, 0.78)), "dirt": ((0.27, 0.16, 0.09), (0.42, 0.27, 0.16)), "clay": ((0.45, 0.24, 0.13), (0.60, 0.35, 0.20))}
    a_, b_ = cols[kind]
    m = _mat("Heap" + kind, lambda: noise_mat("Heap" + kind, a_, b_, 7, 0.95, 0.1, 0.8, 24, dist=0.03))
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(8)]
    nr, na = 22, 56
    V, F = [], []
    for i in range(nr + 1):
        t = i / nr
        for j in range(na):
            a = 2 * math.pi * j / na
            w = 1 + 0.09 * math.sin(2 * a + ph[0]) + 0.06 * math.sin(3 * a + ph[1]) + 0.03 * math.sin(7 * a + ph[2])
            x, y = rx * t * w * math.cos(a), ry * t * w * math.sin(a)
            z = h * (0.5 + 0.5 * math.cos(math.pi * t ** 0.86)) ** 0.92
            z += 0.045 * h * (1 - t) ** 0.5 * (math.sin(x / rx * 9 + ph[3]) * math.sin(y / ry * 8 + ph[4]) + 0.6 * math.sin(x / rx * 21 + ph[5] + 2 * y / ry) * math.sin(y / ry * 19 + ph[6])) * min(1, (1 - t) * 5)
            V.append((x, y, z))
    for i in range(nr):
        for j in range(na):
            F.append((i * na + j, (i + 1) * na + j, (i + 1) * na + (j + 1) % na, i * na + (j + 1) % na))
    o = mesh("Mound", V, F, m, loc, True, parent)
    for k in range(clods):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0.92, 1.35)
        s = rnd.uniform(0.02, 0.06) * min(1.0, h + 0.4)
        sphere(s, (loc[0] + rx * d * math.cos(a), loc[1] + ry * d * math.sin(a), loc[2] + s * 0.5), m, parent, 8, 1.2, 1, 0.75)
    return o
