"""Props for video 3 (all modelled in code). Every function returns the root empty / object; units are metres."""
from kit3 import *  # noqa: F401,F403


def _mat(key, fn):
    """one material per scene and key"""
    c = S.setdefault("mats", {})
    if key not in c:
        c[key] = fn()
    return c[key]


def M(name, color=None, rough=0.5, spec=0.4, metal=0.0, coat=0.0):
    return _mat(name, lambda: flat_mat(name, color, rough, spec, metal, 0.0, coat))


def G():
    return _mat("Gold", lambda: gold("Gold", 0.16))


def ST(rough=0.28):
    return _mat(f"Steel{rough}", lambda: steel("Steel", rough=rough))


def EM(name, color, s=1.0):
    return _mat(name, lambda: emit(name, color, s))


def concrete():
    return _mat("Concrete", lambda: noise_mat("Concrete", (0.50, 0.49, 0.47), (0.66, 0.65, 0.62), 2.2, 0.9, 0.15, 0.35, 28, dist=0.01))


def wood(name="Wood", a=(0.30, 0.17, 0.09), b=(0.46, 0.28, 0.15), rough=0.45, coat=0.25):
    def f():
        m, nt, bs = new_mat(name, rough, 0.4, coat=coat)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (14, 14, 1.6)
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value, n.inputs["Distortion"].default_value = 1.6, 6, 0.6
        rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.32, 0.68
        rp.color_ramp.elements[0].color, rp.color_ramp.elements[1].color = (*srgb(a), 1), (*srgb(b), 1)
        nt.links.new(tc.outputs["Object"], mp.inputs[0])
        nt.links.new(mp.outputs[0], n.inputs["Vector"])
        nt.links.new(n.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], bs.inputs["Base Color"])
        return m
    return _mat(name, f)


def root(loc=(0, 0, 0), rz=0.0, s=1.0, parent=None, name="Root"):
    e = empty(loc, name, parent)
    e.rotation_euler.z = math.radians(rz)
    e.scale = (s,) * 3
    return e


def ell(rx, ry, z, n=40, cy=0.0, front=0.0):
    """ellipse ring; front > 0 stretches the -y side"""
    out = []
    for j in range(n):
        a = 2 * math.pi * j / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        if y < 0:
            y *= 1 + front
        out.append((x, cy + y, z))
    return out


# ------------------------------------------------------------------ gold toilet
def toilet(loc=(0, 0, 0), rz=0, s=1.0, mat=None, parent=None, lid=True, fine=False):
    """fine: more rings on the lid, for close-ups (smooth reflections)"""
    r = root(loc, rz, s, parent, "Toilet")
    m = mat or G()
    dark = M("ToiletIn", (0.55, 0.36, 0.10), 0.2, 0.5, 1.0) if mat is None else mat
    rings = [ell(0.115, 0.20, 0.0, cy=0.03, front=0.05), ell(0.118, 0.205, 0.02, cy=0.03, front=0.05), ell(0.100, 0.18, 0.07, cy=0.04, front=0.0),
             ell(0.095, 0.17, 0.16, cy=0.05), ell(0.125, 0.19, 0.24, cy=0.03, front=0.1), ell(0.172, 0.215, 0.31, cy=0.0, front=0.2),
             ell(0.188, 0.225, 0.365, cy=0.0, front=0.24), ell(0.190, 0.227, 0.385, cy=0.0, front=0.24), ell(0.180, 0.217, 0.393, cy=0.0, front=0.24)]
    loft(rings, m, parent=r, sub=1, name="Bowl")
    inner = [ell(0.150, 0.185, 0.396, cy=-0.005, front=0.24), ell(0.140, 0.172, 0.36, cy=-0.01, front=0.22), ell(0.105, 0.130, 0.28, cy=-0.01, front=0.15),
             ell(0.05, 0.06, 0.22, cy=0.0), ell(0.02, 0.02, 0.205, cy=0.0)]
    loft([list(reversed(k)) for k in inner], dark, parent=r, sub=1, name="Inner", cap=False)
    # rim ring + seat
    def ringpts(k, z):
        return [(x * k, y * k, z) for x, y, _z in ell(0.168, 0.203, 0, 48, front=0.235)]
    tube(ringpts(1.0, 0.398), 0.016, m, r, 10, True, "Rim")
    seat = []
    for off, z in ((1.12, 0.408), (1.15, 0.418), (1.12, 0.432), (1.0, 0.437), (0.86, 0.432), (0.82, 0.420), (0.84, 0.408)):
        seat.append(ringpts(off, z))
    loft(seat + [seat[0]], m, parent=r, cap=False, sub=1, name="Seat")
    if lid:
        e = empty((0, 0.214, 0.430), "Lid", r)
        prof = ((0.97, 0.98, 0.0), (1.0, 1.0, 0.004), (1.0, 1.0, 0.014), (0.95, 0.97, 0.021), (0.6, 0.8, 0.026))
        if fine:                                                                    # rings around the middle of the lid
            up = [(k, 0.005 * (1 - k * k)) for k in (0.04, 0.2, 0.4, 0.58, 0.72, 0.83, 0.91, 0.955)] + [(0.98, 0.0), (0.996, 0.003), (1.0, 0.009), (0.994, 0.015), (0.97, 0.020)] + \
                [(k, 0.020 + 0.008 * (1 - k * k)) for k in (0.92, 0.84, 0.72, 0.58, 0.4, 0.2, 0.04)]
            E = [(x, (y - 0.203) * 0.83) for x, y, _z in ell(0.190, 0.215, 0, 96, front=0.23)]
            my = (min(q[1] for q in E) + max(q[1] for q in E)) / 2
            loft([[(x * k, my + (y - my) * k, z) for x, y in E] for k, z in up], m, parent=e, sub=0, name="LidM")
            prof = ()
        L_ = [[(x * k, ((y - 0.203) * k2) * 0.83, z) for x, y, _z in ell(0.190, 0.215, 0, 48, front=0.23)] for k, k2, z in prof]
        if L_:
            loft(L_, m, parent=e, sub=1, name="LidM")
        e.rotation_euler.x = math.radians(-92.5)
        r["lid"] = e.name
    box((0.30, 0.16, 0.10), (0, 0.27, 0.37), m, 0.03, parent=r)
    box((0.21, 0.20, 0.36), (0, 0.22, 0.19), m, 0.04, parent=r)
    box((0.40, 0.165, 0.34), (0, 0.325, 0.60), m, 0.035, parent=r, seg=4)
    box((0.425, 0.185, 0.035), (0, 0.325, 0.785), m, 0.014, parent=r)
    cyl(0.024, 0.014, (0, 0.325, 0.808), m, parent=r, bevel=0.004)
    return r


# ------------------------------------------------------------------ chocolate, sandwich
def chocolate(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    r = root(loc, rz, s, parent, "Choc")
    br = M("Choc", (0.24, 0.11, 0.055), 0.35, 0.5, coat=0.3)
    box((0.080, 0.160, 0.008), (0, 0, 0.004), br, 0.002, parent=r)
    for i in range(3):
        for j in range(6):
            o = box((0.0245, 0.0245, 0.006), (-0.0265 + 0.0265 * i, -0.0665 + 0.0266 * j, 0.0105), br, 0.0035, parent=r)
    wr = M("Wrap", (0.80, 0.08, 0.10), 0.35, 0.5, coat=0.5)
    foil = M("Foil", (0.85, 0.86, 0.90), 0.25, 0.5, 1.0)
    box((0.086, 0.090, 0.0165), (0, -0.040, 0.0075), wr, 0.003, parent=r)
    random.seed(3)
    V, F = [], []
    n = 26
    for k, (y, h) in enumerate(((0.004, 0.0172), (0.012, 0.0185), (0.020, 0.0165))):
        for j in range(n):
            a = 2 * math.pi * j / n
            c, s_ = math.cos(a), math.sin(a)
            p = 0.35
            x = 0.0435 * abs(c) ** p * (1 if c > 0 else -1)
            z = 0.0075 + h / 2 * abs(s_) ** p * (1 if s_ > 0 else -1)
            V.append((x + random.uniform(-0.001, 0.001) * k, y + random.uniform(-0.004, 0.006) * k, z + random.uniform(-0.0012, 0.0012) * k))
    for k in range(2):
        for j in range(n):
            F.append((k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j))
    mesh("Foil", V, F, foil, parent=r)
    text("CHOCOLATE", (0, -0.041, 0.0160), 0.0135, M("WrapT", (0.98, 0.93, 0.80), 0.5), (0, 0, 90), ext=0.0002, parent=r, valign="CENTER")
    return r


def _bitten(pts, c, B):
    """cut a star-shaped outline where the ray from c first meets a bite circle (keeps the polygon simple)"""
    out = []
    for x, y in pts:
        dx, dy = x - c[0], y - c[1]
        t = 1.0
        for bx, by, br in B:
            ex, ey = c[0] - bx, c[1] - by
            a_, b_, c_ = dx * dx + dy * dy, 2 * (ex * dx + ey * dy), ex * ex + ey * ey - br * br
            D = b_ * b_ - 4 * a_ * c_
            if D > 0 and c_ > 0:
                u = (-b_ - math.sqrt(D)) / (2 * a_)
                if 0 < u < t:
                    t = u
        out.append([c[0] + dx * t, c[1] + dy * t])
    return out


def _bread(w, d, h, n=44, bite=None, seed=1):
    """bread outline: square loaf slice with two humps; bite = list of (x, y, r)"""
    pts = []
    for j in range(n * 3):
        a = 2 * math.pi * j / (n * 3)
        c, s_ = math.cos(a), math.sin(a)
        p = 0.42
        x, y = w / 2 * abs(c) ** p * (1 if c > 0 else -1), d / 2 * abs(s_) ** p * (1 if s_ > 0 else -1)
        if y > d * 0.18:
            x *= 1.05
        pts.append([x, y])
    if bite:
        pts = _bitten(pts, (0.0, 0.0), bite)
    return pts


def sandwich(loc=(0, 0, 0), rz=0, s=1.0, bite=True, parent=None):
    r = root(loc, rz, s, parent, "Sandwich")
    crumb = _mat("Crumb", lambda: noise_mat("Crumb", (0.90, 0.80, 0.60), (0.97, 0.91, 0.76), 60, 0.9, 0.1, 0.8, 130, dist=0.003))
    crust = _mat("Crust", lambda: noise_mat("Crust", (0.55, 0.30, 0.12), (0.72, 0.44, 0.19), 40, 0.7, 0.2, 0.3, 90, dist=0.002))
    B = [(0.062, 0.050, 0.030), (0.036, 0.068, 0.024), (0.071, 0.018, 0.024)] if bite else None
    out = _bread(0.125, 0.125, 0.014, bite=B)

    def slab(pts, z, h, m, k=1.0, side=None):
        n = len(pts)
        V, F, I = [], [], []
        prof = [(0.94, 0), (0.99, 0.12), (1.0, 0.5), (0.99, 0.88), (0.94, 1)]
        for kk, t in prof:
            V += [(x * k * kk, y * k * kk, z + h * t) for x, y in pts]
        for a in range(len(prof) - 1):
            for j in range(n):
                F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
                x, y = pts[j]
                I.append(1 if not (B and any(math.hypot(x - bx, y - by) < br * 1.03 for bx, by, br in B)) else 0)
        F += [tuple(range(n))[::-1], tuple(range((len(prof) - 1) * n, len(prof) * n))]
        I += [0, 0]
        o = mesh("Slab", V, F, None, parent=r, mats=[m, side or m], idx=I)
        return o
    slab(out, 0.0, 0.014, crumb, side=crust)
    let = _mat("Lettuce", lambda: noise_mat("Lettuce", (0.28, 0.55, 0.12), (0.58, 0.80, 0.28), 30, 0.5, 0.3, 0.3, 60, dist=0.003))
    rnd = random.Random(4)
    # wavy lettuce
    n = len(out)
    V, F = [], []
    for k, kk in enumerate((0.2, 0.8, 1.0, 1.08)):
        for j, (x, y) in enumerate(out):
            w = 0.0035 * k / 3 * math.sin(j * 0.9 + k) + 0.002 * math.sin(j * 0.37)
            V.append((x * kk, y * kk, 0.0165 + w))
    for a in range(3):
        for j in range(n):
            F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
    o = mesh("Lett", V, F, let, parent=r, solid=0.0012)
    ch = M("Cheese", (0.98, 0.76, 0.22), 0.4, 0.4)
    slab([(x * 1.02, y * 1.02) for x, y in out], 0.019, 0.003, ch)

    def sal():
        m, nt, b = new_mat("Salami", 0.35, 0.5, coat=0.35)
        tc = nt.nodes.new("ShaderNodeTexCoord")
        v = nt.nodes.new("ShaderNodeTexVoronoi")
        v.inputs["Scale"].default_value = 160
        rp = nt.nodes.new("ShaderNodeValToRGB")
        e = rp.color_ramp.elements
        e[0].position, e[1].position = 0.26, 0.36
        e[0].color, e[1].color = (*srgb((0.96, 0.82, 0.76)), 1), (*srgb((0.66, 0.13, 0.12)), 1)
        nt.links.new(tc.outputs["Object"], v.inputs["Vector"])
        nt.links.new(v.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        return m
    sm, sk = _mat("Salami", sal), M("SalSkin", (0.42, 0.08, 0.07), 0.5)
    for k, (x, y) in enumerate(((-0.030, -0.030), (0.028, -0.034), (-0.034, 0.028), (0.012, 0.004), (0.0, 0.036), (-0.002, -0.052), (-0.052, -0.002), (0.046, -0.010))):
        z = 0.0225 + 0.0022 * (k % 3)
        pts = [[x + 0.027 * math.cos(2 * math.pi * j / 40), y + 0.027 * math.sin(2 * math.pi * j / 40)] for j in range(40)]
        if B:
            if any(math.hypot(x - bx, y - by) < br + 0.004 for bx, by, br in B):
                continue
            pts = _bitten(pts, (x, y), B)
        o = extrude(pts, 0.0024, (0, 0, z), sm, parent=r, smooth=True)
        o.rotation_euler = (rnd.uniform(-0.05, 0.05), rnd.uniform(-0.05, 0.05), 0)
    slab(out, 0.0305, 0.014, crumb, side=crust)
    return r


# ------------------------------------------------------------------ vehicles
def wheel(r=0.45, w=0.28, parent=None, loc=(0, 0, 0), rim=None):
    """axis along x"""
    e = empty(loc, "Wheel", parent)
    ty = M("Tyre", (0.045, 0.045, 0.05), 0.8, 0.2)
    rm = rim or M("Rim", (0.62, 0.64, 0.67), 0.35, 0.5, 0.9)
    lathe([(r * 0.62, -w / 2), (r * 0.94, -w / 2), (r, -w * 0.36), (r, w * 0.36), (r * 0.94, w / 2), (r * 0.62, w / 2)], (0, 0, 0), ty, (0, 90, 0), e, 40, "Tyre", False, auto=True)
    lathe([(0.001, -w * 0.20), (r * 0.18, -w * 0.20), (r * 0.22, -w * 0.05), (r * 0.52, -w * 0.05), (r * 0.60, -w * 0.42), (r * 0.64, -w * 0.46)], (0, 0, 0), rm, (0, 90, 0), e, 40, "RimA", False)
    lathe([(0.001, w * 0.20), (r * 0.18, w * 0.20), (r * 0.22, w * 0.05), (r * 0.52, w * 0.05), (r * 0.60, w * 0.42), (r * 0.64, w * 0.46)], (0, 0, 0), rm, (0, 90, 0), e, 40, "RimB", False)
    dk = M("RimD", (0.08, 0.08, 0.09), 0.6)
    for k in range(8):
        a = 2 * math.pi * k / 8
        for sx in (-1, 1):
            cyl(r * 0.06, 0.012, (sx * w * 0.06, r * 0.38 * math.cos(a), r * 0.38 * math.sin(a)), dk, (0, 90, 0), e, 10)
    return e


def spin_wheels(rt, seq):
    """rotate the wheels of a vehicle by travelled distance: seq = fn(frame) -> distance"""
    for o in rt.children_recursive:
        if o.name.startswith("Wheel"):
            r = o.get("r", 0.45)
            anim(o, "rotation_euler", lambda f: (seq(f) / r, 0, 0))


def cab(col, parent, w=2.4, h=2.35, d=1.9, lights=True):
    """cab-over truck cab, front at -y, bottom at z=0.55"""
    m = M(f"Cab{col}", col, 0.35, 0.5, coat=0.6)
    gl = M("Glass", (0.05, 0.07, 0.09), 0.06, 0.6, coat=1.0)
    dk = M("Dark", (0.06, 0.06, 0.07), 0.6)
    side = [(-d / 2, 0), (d / 2, 0), (d / 2, h), (-d / 2 + 0.42, h), (-d / 2 + 0.10, h * 0.62), (-d / 2, h * 0.42)]
    o = extrude([(y, z) for y, z in side], w, (-w / 2, 0, 0.55), m, parent=parent, bevel=0.07, smooth=True)
    o.rotation_euler = (math.radians(90), 0, math.radians(90))
    # windscreen follows the slanted front
    y0, z0, y1, z1 = -d / 2 + 0.115, 0.55 + h * 0.60, -d / 2 + 0.40, 0.55 + h * 0.95
    a = math.degrees(math.atan2(z1 - z0, y1 - y0))
    L_ = math.hypot(z1 - z0, y1 - y0)
    box((w * 0.88, L_, 0.03), (0, (y0 + y1) / 2 - 0.012, (z0 + z1) / 2 + 0.006), gl, 0.012, (a, 0, 0), parent)
    for sx in (-1, 1):
        box((0.03, d * 0.44, h * 0.30), (sx * w / 2, 0.0, 0.55 + h * 0.76), gl, 0.012, parent=parent)
        box((0.05, d * 0.50, 0.03), (sx * (w / 2 + 0.005), 0.0, 0.55 + h * 0.34), dk, 0.01, parent=parent)
        box((0.10, 0.10, 0.34), (sx * (w / 2 + 0.16), -d / 2 + 0.12, 0.55 + h * 0.74), dk, 0.03, parent=parent)
        box((0.14, 0.03, 0.03), (sx * (w / 2 + 0.07), -d / 2 + 0.14, 0.55 + h * 0.86), dk, 0.01, parent=parent)
        hl = EM("Head", (1.0, 0.95, 0.82), 5.0) if lights else M("HeadOff", (0.9, 0.9, 0.88), 0.15, 0.5, coat=1)
        box((0.34, 0.05, 0.16), (sx * w * 0.36, -d / 2 - 0.02, 0.86), hl, 0.03, parent=parent)
        box((0.16, 0.05, 0.10), (sx * w * 0.36, -d / 2 - 0.02, 0.70), M("Amber", (0.95, 0.50, 0.08), 0.3), 0.02, parent=parent)
    box((w * 0.62, 0.05, 0.50), (0, -d / 2 - 0.005, 1.18), dk, 0.03, parent=parent)
    for k in range(5):
        box((w * 0.58, 0.05, 0.022), (0, -d / 2 - 0.022, 0.99 + 0.095 * k), ST(), 0.006, parent=parent)
    box((w * 1.02, 0.16, 0.28), (0, -d / 2 - 0.03, 0.56), M("Bumper", (0.20, 0.20, 0.22), 0.5), 0.05, parent=parent)
    return o


def dump_truck(loc=(0, 0, 0), rz=0, s=1.0, col=(0.90, 0.52, 0.10), load="sand", parent=None):
    """front towards -y"""
    r = root(loc, rz, s, parent, "Truck")
    dk = M("Dark", (0.06, 0.06, 0.07), 0.6)
    cab(col, r)
    box((0.9, 6.0, 0.22), (0, 2.1, 0.72), dk, 0.03, parent=r)
    bed = empty((0, 0, 0), "Bed", r)
    m = M(f"Bed{col}", tuple(c * 0.85 for c in col), 0.5, 0.4)
    W_, L0, L1, z0, z1 = 2.45, 1.15, 5.3, 1.0, 2.15
    box((W_, L1 - L0, 0.10), (0, (L0 + L1) / 2, z0), m, 0.02, parent=bed)
    for sx in (-1, 1):
        box((0.08, L1 - L0, z1 - z0), (sx * W_ / 2, (L0 + L1) / 2, (z0 + z1) / 2), m, 0.02, parent=bed)
        for k in range(5):
            box((0.09, 0.10, z1 - z0), (sx * (W_ / 2 + 0.05), L0 + 0.25 + k * (L1 - L0 - 0.5) / 4, (z0 + z1) / 2), m, 0.02, parent=bed)
        box((0.14, L1 - L0, 0.09), (sx * W_ / 2, (L0 + L1) / 2, z1), m, 0.02, parent=bed)
    box((W_, 0.08, z1 - z0 + 0.25), (0, L0, (z0 + z1) / 2 + 0.12), m, 0.02, parent=bed)
    box((W_, 0.08, z1 - z0), (0, L1, (z0 + z1) / 2), m, 0.02, parent=bed)
    if load:
        heap((0, (L0 + L1) / 2, z1 - 0.38), (W_ / 2 - 0.05, (L1 - L0) / 2 - 0.05, 0.95), load, bed)
    for y in (0.0, 3.1, 4.3):
        for sx in (-1, 1):
            w = wheel(0.48, 0.32 if y == 0 else 0.5, r, (sx * (1.02 if y == 0 else 0.95), y, 0.48), M("RimW", (0.75, 0.75, 0.76), 0.4))
            w["r"] = 0.48
    return r


def heap(loc, dims, kind="sand", parent=None, seed=2, name="Heap"):
    """noisy mound"""
    cols = {"sand": ((0.90, 0.82, 0.66), (0.97, 0.91, 0.78)), "dirt": ((0.27, 0.16, 0.09), (0.42, 0.27, 0.16)), "clay": ((0.45, 0.24, 0.13), (0.60, 0.35, 0.20))}
    a, b = cols[kind]
    m = _mat("Heap" + kind, lambda: noise_mat("Heap" + kind, a, b, 7, 0.95, 0.1, 0.8, 24, dist=0.03))
    n = 34
    V, F = [], []
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(6)]
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = 2 * i / n - 1, 2 * j / n - 1
            e = max(0.0, (1 - abs(x) ** 2.6) * (1 - abs(y) ** 3.2))
            h = e ** 0.75
            h += 0.10 * math.sin(5 * x + ph[0]) * math.sin(4 * y + ph[1]) * e + 0.05 * math.sin(13 * x + ph[2] + 3 * y) * math.sin(11 * y + ph[3]) * e
            V.append((x * dims[0], y * dims[1], h * dims[2]))
    for i in range(n):
        for j in range(n):
            F.append((i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1))
    return mesh(name, V, F, m, loc, True, parent)


def semi(loc=(0, 0, 0), rz=0, s=1.0, col=(0.75, 0.12, 0.10), box_col=(0.86, 0.86, 0.84), parent=None, open_back=False, L_=9.0):
    r = root(loc, rz, s, parent, "Semi")
    dk = M("Dark", (0.06, 0.06, 0.07), 0.6)
    cab(col, r)
    box((0.9, 3.4, 0.22), (0, 1.0, 0.72), dk, 0.03, parent=r)
    m = M("Trailer", box_col, 0.5, 0.4)
    y0, z0, h, w = 1.35, 1.05, 2.7, 2.5
    if open_back:
        t = 0.06
        box((w, L_, t), (0, y0 + L_ / 2, z0), m, 0.01, parent=r)
        box((w, L_, t), (0, y0 + L_ / 2, z0 + h), m, 0.01, parent=r)
        box((w, t, h), (0, y0, z0 + h / 2), m, 0.01, parent=r)
        for sx in (-1, 1):
            box((t, L_, h), (sx * w / 2, y0 + L_ / 2, z0 + h / 2), m, 0.01, parent=r)
            d = box((t, 1.2, h - 0.1), (sx * (w / 2 + 0.30), y0 + L_ + 0.50, z0 + h / 2), m, 0.01, (0, 0, sx * 32), r)
    else:
        box((w, L_, h), (0, y0 + L_ / 2, z0 + h / 2), m, 0.03, parent=r)
    for sx in (-1, 1):
        for k in range(18):
            box((0.03, 0.05, h - 0.16), (sx * (w / 2 + 0.012), y0 + 0.25 + k * (L_ - 0.5) / 17, z0 + h / 2), m, 0.01, parent=r)
        box((0.05, L_, 0.12), (sx * w / 2, y0 + L_ / 2, z0 + 0.02), dk, 0.01, parent=r)
        for y in (0.0, 1.9, y0 + L_ - 2.4, y0 + L_ - 1.25):
            q = wheel(0.48, 0.32 if y == 0 else 0.5, r, (sx * (1.02 if y == 0 else 0.95), y, 0.48), M("RimW", (0.75, 0.75, 0.76), 0.4))
            q["r"] = 0.48
    return r


def car(loc=(0, 0, 0), rz=0, s=1.0, col=(0.10, 0.11, 0.13), lights=True, police=False, parent=None):
    """sedan, front towards -y"""
    r = root(loc, rz, s, parent, "Car")
    m = M(f"Car{col}", col, 0.28, 0.5, coat=1.0)
    gl = M("Glass", (0.05, 0.07, 0.09), 0.06, 0.6, coat=1.0)
    dk = M("Dark", (0.06, 0.06, 0.07), 0.6)
    # body: rings along y (half widths and heights of the lower shell)
    Y = [-2.22, -2.12, -1.75, -1.10, -0.6, 0.4, 1.3, 1.85, 2.15, 2.24]
    HW = [0.62, 0.78, 0.86, 0.89, 0.90, 0.90, 0.89, 0.86, 0.78, 0.66]
    ZT = [0.62, 0.72, 0.80, 0.88, 0.94, 0.96, 0.96, 0.95, 0.90, 0.76]
    ZB = [0.36, 0.26, 0.22, 0.20, 0.20, 0.20, 0.20, 0.22, 0.30, 0.40]
    rings = []
    for y, hw, zt, zb in zip(Y, HW, ZT, ZB):
        zm = zb + (zt - zb) * 0.62
        rings.append([(-hw * 0.90, y, zb), (hw * 0.90, y, zb), (hw, y, zb + 0.10), (hw * 1.015, y, zm), (hw * 0.95, y, zt - 0.03), (hw * 0.80, y, zt + 0.012),
                      (0, y, zt + 0.035), (-hw * 0.80, y, zt + 0.012), (-hw * 0.95, y, zt - 0.03), (-hw * 1.015, y, zm), (-hw, y, zb + 0.10)])
    loft(rings, m, parent=r, sub=2, name="Body")
    Yc = [-0.98, -0.30, 0.25, 0.90, 1.62]
    Zc = [0.92, 1.33, 1.41, 1.36, 0.96]
    Wc = [0.76, 0.66, 0.65, 0.65, 0.74]
    g = []
    for y, z, w in zip(Yc, Zc, Wc):
        g.append([(-0.80, y if z > 1 else y, 0.90), (0.80, y, 0.90), (w, y, z - 0.04), (w * 0.86, y, z), (0, y, z + 0.02), (-w * 0.86, y, z), (-w, y, z - 0.04)])
    loft(g, gl, parent=r, sub=2, name="Glass")
    g2 = [[(-w * 0.84, y, z + 0.004), (w * 0.84, y, z + 0.004), (w * 0.84, y, z + 0.022), (0, y, z + 0.036), (-w * 0.84, y, z + 0.022)] for y, z, w in ((-0.28, 1.315, 0.66), (0.25, 1.395, 0.65), (0.88, 1.35, 0.65))]
    loft(g2, m, parent=r, sub=2, name="Roof")
    for sx in (-1, 1):
        for y in (-1.38, 1.38):
            w = wheel(0.335, 0.22, r, (sx * 0.80, y, 0.335))
            w["r"] = 0.335
            cyl(0.39, 0.10, (sx * 0.86, y, 0.36), dk, (0, 90, 0), r, 28)
        hl = EM("Head", (1.0, 0.95, 0.82), 5.0) if lights else M("HeadOff", (0.9, 0.9, 0.88), 0.15, 0.5, coat=1)
        box((0.34, 0.10, 0.11), (sx * 0.58, -2.10, 0.66), hl, 0.035, (0, 0, sx * 18), r)
        box((0.36, 0.08, 0.11), (sx * 0.58, 2.16, 0.78), EM("Tail", (1.0, 0.08, 0.05), 2.0 if lights else 0.4), 0.03, (0, 0, -sx * 14), r)
        box((0.10, 0.14, 0.10), (sx * 0.96, -0.62, 0.98), m, 0.03, parent=r)
        for y in (-0.30, 0.62):
            box((0.02, 0.16, 0.025), (sx * 0.915, y, 0.80), ST(), 0.006, parent=r)
    box((0.9, 0.05, 0.14), (0, -2.20, 0.48), dk, 0.02, parent=r)
    box((0.42, 0.03, 0.10), (0, -2.235, 0.40), M("Plate", (0.92, 0.92, 0.90), 0.5), 0.006, parent=r)
    box((0.42, 0.03, 0.10), (0, 2.235, 0.62), M("Plate", (0.92, 0.92, 0.90), 0.5), 0.006, parent=r)
    if police:
        wh = M("White", (0.92, 0.92, 0.93), 0.35, 0.5, coat=0.8)
        for sx in (-1, 1):
            box((0.02, 1.7, 0.42), (sx * 0.915, 0.15, 0.62), wh, 0.01, parent=r)
            text("POLICE", (sx * 0.930, 0.15, 0.56), 0.24, M("Navy", (0.05, 0.08, 0.30), 0.5), (90, 0, 90 * sx), parent=r)
        box((1.0, 0.26, 0.05), (0, 0.20, 1.455), dk, 0.015, parent=r)
        a = box((0.44, 0.22, 0.10), (-0.26, 0.20, 1.52), EM("Red", (1.0, 0.05, 0.04), 8), 0.03, parent=r)
        b = box((0.44, 0.22, 0.10), (0.26, 0.20, 1.52), EM("Blue", (0.05, 0.20, 1.0), 8), 0.03, parent=r)
        r["red"], r["blue"] = a.name, b.name
    return r


def beacons(car_root, N, power=900, period=8):
    """alternating red / blue light of a police car"""
    x, y, z = car_root.location
    for k, (c, col) in enumerate((("red", (1, 0.06, 0.04)), ("blue", (0.08, 0.22, 1.0)))):
        L_ = light("POINT", (x + (-0.3 if k == 0 else 0.3), y, z + 1.75 * car_root.scale.x), 0, 0.12, col)
        anim(L_.data, "energy", lambda f: power * (1.0 if (f // period) % 2 == k else 0.03))
    m = {k: bpy.data.objects[car_root[k]].active_material for k in ("red", "blue")}
    for k, key in enumerate(("red", "blue")):
        e = [n for n in m[key].node_tree.nodes if n.type == "EMISSION"][0]
        anim(e.inputs[1], "default_value", lambda f: 14.0 if (f // period) % 2 == k else 0.4)


# ------------------------------------------------------------------ money
def bundle_mat():
    p = os.path.join(R, "assets", "tex3", "bundle.png")
    return _mat("Bundle", lambda: img_mat("Bundle", p, 0.8, 0.1))


def note_mat():
    p = os.path.join(R, "assets", "tex3", "note.png")
    return _mat("Note", lambda: img_mat("Note", p, 0.8, 0.1))


def bundle(loc=(0, 0, 0), rz=0, s=1.0, parent=None, me=[None]):
    """a strap of banknotes (0.156 x 0.066 x 0.014)"""
    k = S.get("bundle_me")
    if k is None:
        w, d, h = 0.156, 0.066, 0.014
        V = [(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-w / 2, -d / 2, h), (w / 2, -d / 2, h), (w / 2, d / 2, h), (-w / 2, d / 2, h)]
        F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
        o = mesh("Bundle", V, F, None, smooth=False, mats=[note_mat(), M("NoteEdge", (0.80, 0.83, 0.74), 0.9), M("Strap", (0.96, 0.95, 0.90), 0.7)], idx=[0, 0, 1, 1, 1, 1])
        uv = o.data.uv_layers.new(name="UV")
        q = [(0, 0), (1, 0), (1, 1), (0, 1)]
        for i in range(8):
            uv.data[i].uv = q[i % 4]
        S["bundle_me"] = k = o.data
        o.name = "BundleSrc"
        o.hide_render = True
        o.location = (0, 0, -50)
    o = link(bpy.data.objects.new("Bundle", k))
    o.location = loc
    o.rotation_euler.z = math.radians(rz)
    o.scale = (s,) * 3
    if parent:
        o.parent = parent
    return o


def cash_block(size, loc=(0, 0, 0), rz=0, parent=None, name="Cash"):
    """solid pallet-size block of banknote bricks; the bundle pattern is a texture"""
    x, y, z = size
    e = root(loc, rz, 1.0, parent, name)
    bx, by, bz = 0.160, 0.070, 0.056
    m = bundle_mat()
    X, Y, Z = x / 2, y / 2, z
    V, F, UV = [], [], []

    def quad(p, u, v):
        i = len(V)
        V.extend(p)
        UV.extend([(0, 0), (u, 0), (u, v), (0, v)])
        F.append((i, i + 1, i + 2, i + 3))
    quad([(-X, -Y, 0), (X, -Y, 0), (X, -Y, Z), (-X, -Y, Z)], x / bx, z / bz)
    quad([(X, Y, 0), (-X, Y, 0), (-X, Y, Z), (X, Y, Z)], x / bx, z / bz)
    quad([(X, -Y, 0), (X, Y, 0), (X, Y, Z), (X, -Y, Z)], y / bx, z / bz)
    quad([(-X, Y, 0), (-X, -Y, 0), (-X, -Y, Z), (-X, Y, Z)], y / bx, z / bz)
    o = mesh("CashSide", V, F, m, parent=e, smooth=False, uv=UV)
    for im in o.active_material.node_tree.nodes:
        if im.type == "TEX_IMAGE":
            im.extension = "REPEAT"
    p2 = os.path.join(R, "assets", "tex3", "notes_top.png")
    mt = _mat("NotesTop", lambda: img_mat("NotesTop", p2, 0.8, 0.1))
    for im in mt.node_tree.nodes:
        if im.type == "TEX_IMAGE":
            im.extension = "REPEAT"
    mesh("CashTop", [(-X, -Y, Z), (X, -Y, Z), (X, Y, Z), (-X, Y, Z)], [(0, 1, 2, 3)], mt, parent=e, smooth=False, uv=[(0, 0), (x / 0.64, 0), (x / 0.64, y / 0.56), (0, y / 0.56)])
    return e


def pallet(loc=(0, 0, 0), rz=0, parent=None):
    r = root(loc, rz, 1, parent, "Pallet")
    w = wood("PalletW", (0.55, 0.40, 0.24), (0.70, 0.54, 0.34), 0.85, 0)
    for k in range(7):
        box((0.10, 1.0, 0.022), (-0.54 + 0.18 * k, 0, 0.135), w, 0.004, parent=r)
    for y in (-0.44, 0, 0.44):
        box((1.2, 0.10, 0.10), (0, y, 0.07), w, 0.006, parent=r)
    return r


def gold_bar(loc=(0, 0, 0), rz=0, s=1.0, parent=None, mat=None):
    k = S.get("bar_me")
    if k is None:
        a, b, h = (0.25, 0.08), (0.225, 0.058), 0.045
        rings = [[(x * w / 2 * f, y * d / 2 * f, z) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for (w, d), z, f in ((a, 0, 1), (b, h, 1))]
        o = loft(rings, mat or G(), name="BarSrc")
        o.data.shade_flat()
        S["bar_me"] = k = o.data
        o.hide_render = True
        o.location = (0, 0, -50)
    o = link(bpy.data.objects.new("Bar", k))
    md = o.modifiers.new("Be", "BEVEL")
    md.width, md.segments = 0.006, 3
    o.location, o.scale = loc, (s,) * 3
    o.rotation_euler.z = math.radians(rz)
    if parent:
        o.parent = parent
    return o


def coin(loc=(0, 0, 0), r=0.5, t=0.08, rot=(90, 0, 0), sym="eth", mat=None, parent=None):
    e = root(loc, 0, 1, parent, "Coin")
    e.rotation_euler = tuple(math.radians(a) for a in rot)
    m = mat or _mat("CoinM", lambda: flat_mat("CoinM", (0.72, 0.76, 0.86), 0.2, 0.5, metal=1.0))
    lathe([(r * 0.80, -t * 0.36), (r * 0.84, -t / 2), (r * 0.97, -t / 2), (r, -t * 0.40), (r, t * 0.40), (r * 0.97, t / 2), (r * 0.84, t / 2), (r * 0.80, t * 0.36)], (0, 0, 0), m, (0, 0, 0), e, 72, "CoinB", True, auto=True)
    ink = M("CoinS", (0.25, 0.30, 0.55), 0.25, 0.5, 0.9)
    for side in (1, -1):
        if sym == "eth":
            k = r * 0.60
            for pts in ([(0, 1.0), (-0.60, 0.02), (0, -0.33)], [(0, 1.0), (0, -0.33), (0.60, 0.02)], [(-0.60, -0.17), (0, -0.52), (0, -1.02)], [(0.60, -0.17), (0, -1.02), (0, -0.52)]):
                p = [(x * k * side, y * k) for x, y in pts]
                if side < 0:
                    p = p[::-1]
                extrude(p, t * 0.20, (0, 0, t * 0.36 if side > 0 else -t * 0.56), ink, parent=e, bevel=r * 0.012)
        else:
            text(sym, (0, 0, side * t * 0.38), r * 1.1, ink, (0, 0 if side > 0 else 180, 0), ext=t * 0.08, parent=e, valign="CENTER")
    return e


# ------------------------------------------------------------------ diamonds
def diamond(loc=(0, 0, 0), r=0.5, rot=(0, 0, 0), parent=None, seed=1, tint=(0.86, 0.93, 1.0), oval=1.0, name="Diamond"):
    """brilliant cut with sparkling facets (per-facet tone + sharp reflections)"""
    n = 8
    V, F = [], []

    def ring(rad, z, k, off=0.0):
        i = len(V)
        for j in range(k):
            a = 2 * math.pi * (j + off) / k
            V.append((rad * math.cos(a) * oval, rad * math.sin(a), z))
        return i
    t = ring(0.56, 0.34, n, 0.5)
    m = ring(0.80, 0.20, n, 0.0)
    g = ring(1.0, 0.03, 2 * n, 0.0)
    g2 = ring(1.0, -0.03, 2 * n, 0.0)
    p = ring(0.46, -0.46, n, 0.0)
    c = len(V)
    V.append((0, 0, -0.86))
    F.append([t + j for j in range(n)])
    for j in range(n):
        F.append((t + j, m + j, m + (j + 1) % n))
        F.append((t + j, m + (j + 1) % n, t + (j + 1) % n)) if False else F.append((t + (j - 1) % n, m + j, t + j))
        a, b = g + 2 * j, g + (2 * j + 1) % (2 * n)
        z = g + (2 * j - 1) % (2 * n)
        F.append((m + j, a, b))
        F.append((m + j, z, a))
        F.append((m + j, b, m + (j + 1) % n))
        F.append((b, g + (2 * j + 2) % (2 * n), m + (j + 1) % n)) if False else None
        q, qb = g2 + 2 * j, g2 + (2 * j + 1) % (2 * n)
        qz = g2 + (2 * j - 1) % (2 * n)
        F.append((p + j, q, qz)) if False else None
        F.append((p + j, qb, q))
        F.append((p + j, q, qz))
        F.append((p + j, p + (j + 1) % n, qb))
        F.append((c, p + (j + 1) % n, p + j))
    F = [f for f in F if f]
    for j in range(2 * n):
        F.append((g + j, g2 + j, g2 + (j + 1) % (2 * n), g + (j + 1) % (2 * n)))
    V = [(x * r, y * r, z * r) for x, y, z in V]
    rnd = random.Random(seed)
    mat = _mat(f"Dia{tint}", lambda: _diamat(tint))
    o = mesh(name, V, F, mat, loc, False, parent, rot=rot)
    at = o.data.color_attributes.new("Col", "FLOAT_COLOR", "CORNER")
    k = 0
    for f in o.data.polygons:
        v = rnd.choice((0.16, 0.30, 0.45, 0.62, 0.80, 1.0, 1.0)) if len(f.vertices) < 8 else 0.62
        h = rnd.uniform(-0.10, 0.10)
        c_ = (min(1, tint[0] * v * (1 + h)), min(1, tint[1] * v), min(1, tint[2] * v * (1 - h) * 1.05), 1)
        for _ in f.loop_indices:
            at.data[k].color = c_
            k += 1
    return o


def _diamat(tint):
    m, nt, b = new_mat("Dia", 0.03, 0.8, coat=1.0)
    a = nt.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    nt.links.new(a.outputs[0], b.inputs["Base Color"])
    b.inputs["Metallic"].default_value = 0.92
    nt.links.new(a.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = 0.22
    return m


def sparkle(loc, s=0.3, f0=1, dur=16, N=None, parent=None):
    """four-point glint that flashes once"""
    m = EM("Glint", (1, 1, 1), 6)
    pts = []
    for k in range(8):
        a = math.pi * k / 4
        q = 1.0 if k % 2 == 0 else 0.10
        pts.append((q * math.sin(a), q * math.cos(a)))
    o = extrude(pts[::-1], 0.002, loc, m, (90, 0, 0), parent)
    anim(o, "scale", lambda f: (max(1e-4, s * math.sin(math.pi * min(1, max(0, (f - f0) / dur)))),) * 3, max(1, f0 - 1), f0 + dur + 1)
    show(o, f0, f0 + dur + 1)
    c = S.get("cam")
    if c:
        t = o.constraints.new("TRACK_TO")
        t.target, t.track_axis, t.up_axis = c, "TRACK_Z", "UP_Y"
    return o


# ------------------------------------------------------------------ frames, paintings
def frame(w=1.6, h=1.3, loc=(0, 0, 0), rz=0, art=None, parent=None, ornate=True, t=0.17, back=(0.20, 0.17, 0.13)):
    """gilded frame, faces -y; origin = centre. art = image path / None (empty: bare back panel)"""
    r = root(loc, rz, 1, parent, "Frame")
    g = _mat("Gilt", lambda: noise_mat("Gilt", (0.62, 0.42, 0.14), (0.98, 0.76, 0.34), 14, 0.34, 0.5, 0.7, 34, metal=0.85, dist=0.02))
    prof = [(0.0, 0.0), (0.0, 0.065), (0.10, 0.075), (0.22, 0.050), (0.42, 0.045), (0.60, 0.085), (0.78, 0.115), (0.92, 0.105), (1.0, 0.06), (1.0, 0.0)]
    rings = []
    for u, d in prof:
        k = u * t
        rings.append([(-w / 2 - k, -d, -h / 2 - k), (w / 2 + k, -d, -h / 2 - k), (w / 2 + k, -d, h / 2 + k), (-w / 2 - k, -d, h / 2 + k)])
    V, F = [], []
    for q in rings:
        V += q
    for a in range(len(rings) - 1):
        for j in range(4):
            F.append((a * 4 + j, a * 4 + (j + 1) % 4, (a + 1) * 4 + (j + 1) % 4, (a + 1) * 4 + j))
    o = mesh("FrameM", V, F, g, parent=r)
    o.data.set_sharp_from_angle(angle=math.radians(38))
    if ornate:
        for sx in (-1, 1):
            for sz in (-1, 1):
                sphere(t * 0.42, (sx * (w / 2 + t * 0.66), -0.10, sz * (h / 2 + t * 0.66)), g, r, 16, 1, 0.5, 1)
    if art is None and back is None:                                # open frame, the wall shows through
        return r
    m = img_mat(f"Art{art}", art, 0.45, 0.3) if art else _mat("BackP", lambda: noise_mat("BackP", tuple(c * 0.85 for c in back), back, 5, 0.9, 0.1))
    card(w, h, m, (0, -0.012, 0), (90, 0, 0), r)
    return r


# ------------------------------------------------------------------ office things
def keyboard(loc=(0, 0, 0), rz=0, s=1.0, col=(0.10, 0.10, 0.11), key=(0.16, 0.16, 0.18), glow=None, parent=None, red_enter=False):
    r = root(loc, rz, s, parent, "Keyb")
    box((0.45, 0.155, 0.018), (0, 0, 0.011), M(f"KbB{col}", col, 0.5), 0.006, parent=r)
    km = M(f"Key{key}", key, 0.55, 0.3)
    lab = EM("KeyGlow", glow, 2.5) if glow else None
    rows = [(0.052, [1.0] * 15), (0.0315, [1.0] * 13 + [2.0]), (0.0125, [1.5] + [1.0] * 12 + [1.5]), (-0.0065, [1.8] + [1.0] * 11 + [2.2]),
            (-0.0255, [2.3] + [1.0] * 10 + [2.7]), (-0.0445, [1.3, 1.3, 1.3, 6.2, 1.3, 1.3, 1.3, 1.0])]
    keys = []
    for y, ws in rows:
        tot = sum(ws)
        u = 0.425 / tot
        x = -0.2125
        for i, w in enumerate(ws):
            big = red_enter and abs(y + 0.0065) < 1e-4 and i == len(ws) - 1
            o = box((w * u - 0.0035, 0.0155, 0.010), (x + w * u / 2, y, 0.024), M("Enter", (0.85, 0.08, 0.08), 0.5) if big else km, 0.003, parent=r)
            if lab:
                box((min(0.006, w * u * 0.3), 0.004, 0.0004), (x + w * u / 2 - 0.004, y + 0.002, 0.0292), lab, 0, parent=r)
            keys.append(o)
            x += w * u
    S["keys"] = keys
    return r


def monitor(loc=(0, 0, 0), rz=0, s=1.0, img=None, col=(0.02, 0.05, 0.03), em=1.6, parent=None, w=0.62, h=0.36):
    r = root(loc, rz, s, parent, "Mon")
    dk = M("MonB", (0.05, 0.05, 0.055), 0.4)
    box((w + 0.024, 0.03, h + 0.024), (0, 0.016, 0.16 + h / 2), dk, 0.006, parent=r)
    m = img_mat(f"Scr{img}", img, 0.3, 0.2, em) if img else EM(f"Scr{col}", col, em)
    c = card(w, h, m, (0, -0.0005, 0.16 + h / 2), (90, 0, 0), r)
    r["screen"] = c.name
    cyl(0.018, 0.20, (0, 0.05, 0.12), dk, parent=r)
    box((0.24, 0.17, 0.012), (0, 0.05, 0.006), dk, 0.005, parent=r)
    return r


def desk(loc=(0, 0, 0), rz=0, w=1.8, d=0.8, h=0.74, mat=None, parent=None):
    r = root(loc, rz, 1, parent, "Desk")
    m = mat or wood("DeskW", (0.33, 0.20, 0.11), (0.47, 0.30, 0.17), 0.4, 0.3)
    box((w, d, 0.04), (0, 0, h - 0.02), m, 0.008, parent=r)
    for sx in (-1, 1):
        box((0.04, d * 0.92, h - 0.04), (sx * (w / 2 - 0.05), 0, (h - 0.04) / 2), m, 0.004, parent=r)
    box((w - 0.12, 0.03, h * 0.5), (0, d * 0.35, h * 0.68), m, 0.004, parent=r)
    return r


def chair(loc=(0, 0, 0), rz=0, parent=None, col=(0.10, 0.10, 0.11)):
    """office chair, sitter looks towards -y"""
    r = root(loc, rz, 1, parent, "Chair")
    m, st = M(f"Ch{col}", col, 0.75, 0.2), ST()
    box((0.50, 0.48, 0.08), (0, 0, 0.46), m, 0.035, parent=r)
    box((0.46, 0.07, 0.60), (0, 0.25, 0.86), m, 0.03, (-8, 0, 0), r)
    cyl(0.028, 0.34, (0, 0, 0.26), st, parent=r)
    for k in range(5):
        a = 2 * math.pi * k / 5
        box((0.30, 0.045, 0.03), (0.15 * math.cos(a), 0.15 * math.sin(a), 0.09), M("Dark", (0.06, 0.06, 0.07), 0.6), 0.01, (0, 0, math.degrees(a)), r)
        sphere(0.032, (0.29 * math.cos(a), 0.29 * math.sin(a), 0.035), M("Dark", (0.06, 0.06, 0.07), 0.6), r, 12)
    return r


def printer(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    r = root(loc, rz, s, parent, "Printer")
    g, d = M("PrA", (0.84, 0.84, 0.83), 0.5), M("PrB", (0.22, 0.23, 0.25), 0.5)
    box((0.46, 0.42, 0.24), (0, 0, 0.13), g, 0.022, parent=r)
    box((0.47, 0.43, 0.03), (0, 0, 0.03), d, 0.01, parent=r)
    box((0.42, 0.36, 0.05), (0, 0.02, 0.265), d, 0.016, parent=r)
    box((0.34, 0.24, 0.02), (0, -0.05, 0.288), g, 0.008, parent=r)
    box((0.30, 0.06, 0.035), (0, -0.200, 0.215), M("Slot", (0.03, 0.03, 0.035), 0.7), 0.006, parent=r)
    box((0.36, 0.012, 0.06), (0, -0.212, 0.075), d, 0.004, parent=r)
    p = box((0.13, 0.02, 0.055), (0.13, -0.207, 0.275), d, 0.006, (-25, 0, 0), r)
    return r


def paper(loc, w=0.21, h=0.297, rot=(0, 0, 0), img=None, parent=None, bend=0.0):
    m = img_mat(f"Pap{img}", img, 0.8, 0.1) if img else M("Paper", (0.95, 0.94, 0.91), 0.9, 0.1)
    return card(w, h, m, loc, rot, parent, "Paper", bend, 10 if bend else 1)


# ------------------------------------------------------------------ nature
def palm(loc=(0, 0, 0), s=1.0, seed=1, lean=0.5, parent=None):
    r = root(loc, 0, s, parent, "Palm")
    rnd = random.Random(seed)
    a = rnd.uniform(0, 6.28)
    bark = _mat("Bark", lambda: noise_mat("Bark", (0.38, 0.28, 0.18), (0.55, 0.43, 0.30), 9, 0.9, 0.1, 0.6, 22, dist=0.03))
    H = 4.2
    pts = [(math.cos(a) * lean * (t ** 2) * 1.6, math.sin(a) * lean * (t ** 2) * 1.6, H * t) for t in np.linspace(0, 1, 14)]
    tube(pts, 0.1, bark, r, 12, rs=[0.16 - 0.08 * t + (0.012 if i % 2 else 0) for i, t in enumerate(np.linspace(0, 1, 14))])
    leaf = _mat("Leaf", lambda: noise_mat("Leaf", (0.10, 0.32, 0.08), (0.28, 0.55, 0.16), 4, 0.5, 0.35))
    top = Vector(pts[-1])
    for k in range(13):
        an = 2 * math.pi * k / 13 + rnd.uniform(-0.2, 0.2)
        L_ = rnd.uniform(1.7, 2.3)
        up = rnd.uniform(0.15, 0.85)
        V, F = [], []
        n = 13
        for i in range(n + 1):
            t = i / n
            c = Vector((math.cos(an) * L_ * t, math.sin(an) * L_ * t, up * t * 1.5 - 1.9 * t * t))
            side = Vector((-math.sin(an), math.cos(an), 0))
            w = 0.34 * math.sin(math.pi * min(1, t * 0.93 + 0.07)) ** 0.7
            V += [top + c + side * w - Vector((0, 0, w * 0.55)), top + c, top + c - side * w - Vector((0, 0, w * 0.55))]
        # slit leaflets: separate quads with gaps
        for i in range(n):
            b = 3 * i
            q = len(V)
            for sgn, e0 in ((0, 0), (1, 2)):
                p0, p1 = V[b + 1], V[b + 4]
                e_ = V[b + e0] * 0.45 + V[b + 3 + e0] * 0.55
                e2 = V[b + e0] * 0.05 + V[b + 3 + e0] * 0.95 + (V[b + 4] - V[b + 1]) * 0.5
                i0 = len(V)
                V += [p0, p0 * 0.25 + p1 * 0.75, e2, e_]
                F.append((i0, i0 + 1, i0 + 2, i0 + 3))
        mesh("Frond", V, F, leaf, parent=r)
    for k in range(4):
        sphere(0.12, top + Vector((0.14 * math.cos(k * 1.6), 0.14 * math.sin(k * 1.6), -0.12)), M("Coco", (0.30, 0.18, 0.09), 0.7), r, 14)
    return r


def pine(loc, s=1.0, seed=1, parent=None, dark=1.0):
    r = root(loc, seed * 37, s, parent, "Pine")
    rnd = random.Random(seed)
    bark = _mat("PineB", lambda: noise_mat("PineB", (0.16, 0.11, 0.08), (0.28, 0.20, 0.15), 6, 0.95, 0.1, 0.8, 18, dist=0.05))
    H = 9.0
    cyl(0.20, H, (0, 0, H / 2), bark, parent=r, n=14, r2=0.05)
    lf = _mat("PineL", lambda: noise_mat("PineL", (0.03, 0.09, 0.045), (0.07, 0.17, 0.08), 3, 0.9, 0.1))
    V, F = [], []
    for k in range(9):
        z = 2.6 + 0.72 * k
        R_ = 1.9 * (1 - k / 9.6)
        nb = 13
        for j in range(nb):
            a = 2 * math.pi * (j + 0.5 * (k % 2)) / nb + rnd.uniform(-0.1, 0.1)
            L_ = R_ * rnd.uniform(0.85, 1.12)
            w = 0.30 * R_ + 0.05
            i0 = len(V)
            c, sn = math.cos(a), math.sin(a)
            V += [(0, 0, z + 0.55), (c * L_ * 0.55 - sn * w, sn * L_ * 0.55 + c * w, z + 0.10), (c * L_, sn * L_, z - 0.38), (c * L_ * 0.55 + sn * w, sn * L_ * 0.55 - c * w, z + 0.10)]
            F.append((i0, i0 + 1, i0 + 2, i0 + 3))
    mesh("Needles", V, F, lf, parent=r, smooth=False)
    return r


def grass_roll(loc=(0, 0, 0), rz=0, r=0.24, L_=1.2, parent=None, out=0.7):
    """rolled turf with a tongue hanging out"""
    e = root(loc, rz, 1, parent, "Roll")
    g = _mat("Turf", lambda: noise_mat("Turf", (0.12, 0.38, 0.08), (0.36, 0.66, 0.18), 40, 0.95, 0.1, 1.0, 90, dist=0.03))
    d = _mat("Soil", lambda: noise_mat("Soil", (0.20, 0.12, 0.07), (0.34, 0.22, 0.13), 14, 0.95, 0.1, 0.8, 40, dist=0.02))
    lathe([(r, -L_ / 2), (r, L_ / 2)], (0, 0, r), d, (0, 90, 0), e, 40, "RollO", False)
    # spiral end caps
    for sx in (-1, 1):
        pts = []
        for k in range(90):
            a = k / 90 * 6 * math.pi
            q = r * (1 - k / 98)
            pts.append((0, q * math.cos(a), q * math.sin(a)))
        tube([(sx * L_ / 2, y, z + r) for _, y, z in pts], 0.012, g, e, 6)
        cyl(r * 0.97, 0.01, (sx * (L_ / 2 - 0.02), 0, r), d, (0, 90, 0), e, 32)
    if out:
        box((L_, out, 0.035), (0, -out / 2, 0.0175), d, 0.004, parent=e)
        box((L_, out, 0.02), (0, -out / 2, 0.045), g, 0.004, parent=e)
    return e


# ------------------------------------------------------------------ tools
def shovel(loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
    r = root(loc, 0, s, parent, "Shovel")
    r.rotation_euler = tuple(math.radians(a) for a in rot)
    w = wood("ShW", (0.55, 0.36, 0.18), (0.70, 0.50, 0.28), 0.6, 0.1)
    cyl(0.018, 1.0, (0, 0, 0.85), w, parent=r, n=16)
    tube([(0, 0, 1.33), (-0.05, 0, 1.385), (-0.058, 0, 1.46), (0.058, 0, 1.46), (0.05, 0, 1.385), (0, 0, 1.33)], 0.013, M("Dark", (0.06, 0.06, 0.07), 0.6), r, 8)
    cyl(0.014, 0.12, (0, 0, 1.46), w, (0, 90, 0), r, 12)
    pts = [(-0.10, 0.36), (0.10, 0.36), (0.115, 0.30), (0.11, 0.12), (0.06, 0.03), (0, 0), (-0.06, 0.03), (-0.11, 0.12), (-0.115, 0.30)]
    V = [(x, 0.03 * (1 - (x / 0.115) ** 2) + 0.02 * (z - 0.18) ** 2, z) for x, z in pts] + [(0, 0.035, 0.2)]
    mesh("Blade", V, [(j, (j + 1) % 9, 9) for j in range(9)], ST(0.35), parent=r, solid=0.004)
    return r


def drill_rig(loc=(0, 0, 0), rz=0, parent=None):
    """diamond core drill on a rail, drilling towards +y"""
    r = root(loc, rz, 1, parent, "Drill")
    red, dk, st = M("DrR", (0.78, 0.07, 0.08), 0.4, coat=0.4), M("Dark", (0.06, 0.06, 0.07), 0.6), ST()
    box((0.10, 0.95, 0.10), (0, 0.0, 1.20), st, 0.008, parent=r)
    for z0 in (0.55,):
        box((0.10, 0.10, 1.25), (0, -0.40, 0.62), st, 0.01, parent=r)
        box((0.10, 0.10, 1.25), (0, 0.36, 0.62), st, 0.01, parent=r)
        box((0.55, 0.95, 0.05), (0, 0, 0.03), dk, 0.01, parent=r)
    h = empty((0, 0, 1.42), "Head", r)
    box((0.26, 0.40, 0.24), (0, -0.20, 0), red, 0.05, parent=h)
    box((0.14, 0.18, 0.14), (0, -0.46, 0), dk, 0.03, parent=h)
    cyl(0.05, 0.12, (0, 0.05, 0), dk, (90, 0, 0), h)
    bit = empty((0, 0, 0), "Bit", h)
    cyl(0.125, 0.62, (0, 0.42, 0), st, (90, 0, 0), bit, 40)
    for k in range(10):
        a = 2 * math.pi * k / 10
        box((0.05, 0.03, 0.02), (0.125 * math.cos(a), 0.735, 0.125 * math.sin(a)), M("Tip", (0.75, 0.60, 0.25), 0.3, metal=1.0), 0.003, (0, -math.degrees(a) + 90, 0), bit)
    tube([(0.13, -0.3, 0), (0.45, -0.45, -0.25), (0.5, -0.8, -1.0), (0.7, -1.4, -1.38)], 0.018, dk, h, 8)
    r["bit"], r["head"] = bit.name, h.name
    return r


def vault_door(loc=(0, 0, 0), rz=0, R_=1.15, parent=None, rim=True):
    """round vault door, front faces -y, centre at loc"""
    r = root(loc, rz, 1, parent, "Vault")
    s1, s2, s3 = _mat("Vs1", lambda: steel("Vs1", (0.58, 0.60, 0.64), 0.30)), _mat("Vs2", lambda: steel("Vs2", (0.78, 0.80, 0.84), 0.22)), G()
    if rim:
        lathe([(R_ * 1.02, 0.12), (R_ * 1.02, -0.10), (R_ * 1.06, -0.14), (R_ * 1.22, -0.14), (R_ * 1.26, -0.10), (R_ * 1.26, 0.12)], (0, 0, 0), s1, (90, 0, 0), r, 96, "Jamb", False, auto=True)
    d = empty((0, 0, 0), "Door", r)
    prof = [(R_ * 0.96, -0.30), (R_ * 0.98, -0.05), (R_, 0.02), (R_, 0.10), (R_ * 0.97, 0.13), (R_ * 0.86, 0.13), (R_ * 0.84, 0.10), (R_ * 0.60, 0.10), (R_ * 0.58, 0.15), (R_ * 0.40, 0.15), (R_ * 0.38, 0.12), (0.01, 0.12)]
    lathe([(a, b) for a, b in prof], (0, 0, 0), s2, (90, 0, 0), d, 96, "Disc", True, auto=True)
    for k in range(16):
        a = 2 * math.pi * k / 16
        cyl(0.045, 0.05, (R_ * 0.72 * math.cos(a), -0.12, R_ * 0.72 * math.sin(a)), s1, (90, 0, 0), d, 20, bevel=0.008)
    bolts = empty((0, 0, 0), "Bolts", d)
    for k in range(12):
        a = 2 * math.pi * (k + 0.5) / 12
        cyl(0.05, 0.30, (R_ * 0.93 * math.cos(a), 0.12, R_ * 0.93 * math.sin(a)), s1, (0, 90 - math.degrees(a), 0), bolts, 20)
    w = empty((0, -0.30, 0), "Wheel_", d)
    pts = [(0.30 * math.cos(2 * math.pi * k / 40), 0, 0.30 * math.sin(2 * math.pi * k / 40)) for k in range(40)]
    tube(pts, 0.022, s3, w, 12, True)
    cyl(0.07, 0.10, (0, 0.02, 0), s3, (90, 0, 0), w, bevel=0.012)
    cyl(0.035, 0.24, (0, 0.10, 0), s1, (90, 0, 0), w)
    for k in range(5):
        a = 2 * math.pi * k / 5
        tube([(0.05 * math.cos(a), 0, 0.05 * math.sin(a)), (0.38 * math.cos(a), 0, 0.38 * math.sin(a))], 0.016, s3, w, 10)
        sphere(0.030, (0.40 * math.cos(a), 0, 0.40 * math.sin(a)), s3, w, 16)
    dl = empty((-R_ * 0.50 * 0.0 + 0.0, -0.18, R_ * 0.49), "Dial", d)
    cyl(0.085, 0.06, (0, 0, 0), M("DialB", (0.05, 0.05, 0.055), 0.4), (90, 0, 0), dl, 48, bevel=0.01)
    cyl(0.04, 0.05, (0, -0.045, 0), s2, (90, 0, 0), dl, 32, bevel=0.006)
    for k in range(20):
        a = 2 * math.pi * k / 20
        box((0.003, 0.004, 0.014), (0.070 * math.sin(a), -0.0312, 0.070 * math.cos(a)), M("Tick", (0.95, 0.95, 0.95), 0.5), 0, (0, math.degrees(a), 0), dl)
    r["door"], r["wheel"], r["dial"] = d.name, w.name, dl.name
    return r


def deposit_wall(loc=(0, 0, 0), nx=14, nz=8, w=0.30, h=0.16, parent=None, rz=0, opened=(), skip=(), depth=0.45, seed=1):
    """wall of safe deposit boxes facing -y. opened = {(i, j): angle}. Returns root; door empties in S['doors'][(i,j)]"""
    r = root(loc, rz, 1, parent, "DepWall")
    st = _mat("Dep", lambda: noise_mat("Dep", (0.60, 0.58, 0.52), (0.72, 0.70, 0.64), 1.4, 0.32, 0.5, metal=0.75))
    dk = M("DepIn", (0.07, 0.07, 0.075), 0.7)
    br = _mat("Brass", lambda: flat_mat("Brass", (0.86, 0.66, 0.30), 0.3, 0.5, metal=1.0))
    X, Z = nx * w, nz * h
    # frame grid
    for i in range(nx + 1):
        box((0.018, 0.04, Z), (-X / 2 + i * w, 0.0, Z / 2), st, 0.003, parent=r)
    for j in range(nz + 1):
        box((X, 0.04, 0.018), (0, 0.0, j * h), st, 0.003, parent=r)
    box((X, 0.02, Z), (0, depth, Z / 2), dk, 0, parent=r)
    doors = S.setdefault("doors", {})
    tpl = box((w - 0.026, 0.018, h - 0.026), (0, 0, -60), st, 0.005, name="DoorT")
    k1 = lathe([(0.011, -0.004), (0.011, 0.006), (0.004, 0.006)], (0, 0, -60), br, (90, 0, 0), None, 20, "LockT")
    pl = box((0.045, 0.004, 0.018), (0, 0, -60), br, 0.002, name="PlateT")
    for i in range(nx):
        for j in range(nz):
            if (i, j) in skip:
                continue
            e = empty((-X / 2 + i * w + 0.013, -0.012, j * h + h / 2), "D", r)
            for t, dx, dy, dz, rot in ((tpl, w / 2 - 0.013, 0, 0, (0, 0, 0)), (k1, w * 0.60, -0.012, -h * 0.16, (90, 0, 0)), (k1, w * 0.76, -0.012, -h * 0.16, (90, 0, 0)), (pl, w * 0.36, -0.010, h * 0.16, (0, 0, 0))):
                o = link(bpy.data.objects.new("d", t.data))
                for md in t.modifiers:
                    nm = o.modifiers.new(md.name, md.type)
                    if md.type == "BEVEL":
                        nm.width, nm.segments = md.width, 2
                o.location, o.parent = (dx, dy, dz), e
                o.rotation_euler = tuple(math.radians(a) for a in rot)
            doors[(i, j)] = e
            if (i, j) in opened:
                e.rotation_euler.z = math.radians(-opened[(i, j)])
    return r


def room(w=8, d=7, h=3.4, wall=None, floor=None, ceil=None, parent=None, y0=-3.0, back=True, left=True, right=True):
    """open-front interior: floor from y0, back wall at y0+d"""
    wl = wall or M("Wall", (0.80, 0.78, 0.74), 0.9, 0.1)
    fl = floor or wood("Floor", (0.35, 0.21, 0.12), (0.48, 0.31, 0.18), 0.35, 0.4)
    box((w, d, 0.1), (0, y0 + d / 2, -0.05), fl, 0, parent=parent)
    if back:
        box((w, 0.1, h), (0, y0 + d + 0.05, h / 2), wl, 0, parent=parent)
    if left:
        box((0.1, d, h), (-w / 2 - 0.05, y0 + d / 2, h / 2), wl, 0, parent=parent)
    if right:
        box((0.1, d, h), (w / 2 + 0.05, y0 + d / 2, h / 2), wl, 0, parent=parent)
    if ceil:
        box((w, d, 0.1), (0, y0 + d / 2, h + 0.05), ceil, 0, parent=parent)


def house(loc=(0, 0, 0), rz=0, w=4, d=4, h=3, col=(0.9, 0.85, 0.7), roof=(0.62, 0.28, 0.18), flat=False, lit=0.0, parent=None, seed=1, floors=1, door=True):
    r = root(loc, rz, 1, parent, "House")
    m = _mat(f"H{col}", lambda: noise_mat(f"H{col}", tuple(c * 0.94 for c in col), col, 1.2, 0.9, 0.1, 0.15, 30))
    box((w, d, h), (0, 0, h / 2), m, 0.02, parent=r)
    rf = _mat(f"R{roof}", lambda: noise_mat(f"R{roof}", tuple(c * 0.8 for c in roof), roof, 8, 0.8, 0.2, 0.4, 20))
    if flat:
        box((w + 0.2, d + 0.2, 0.18), (0, 0, h + 0.09), rf, 0.02, parent=r)
    else:
        o = 0.35
        extrude([(-w / 2 - o, 0), (w / 2 + o, 0), (0, w * 0.30)], d + 2 * o, (0, d / 2 + o, h - 0.02), rf, (90, 0, 0), r)
    fr = M("FrW", (0.93, 0.93, 0.92), 0.6)
    gl = EM("WinL", (1.0, 0.80, 0.45), lit) if lit else M("WinD", (0.16, 0.22, 0.28), 0.1, 0.6, coat=0.8)
    n = max(2, int(w / 1.5))
    for fl in range(floors):
        for k in range(n):
            x = -w / 2 + (k + 0.5) * w / n
            if door and fl == 0 and k == n // 2:
                box((0.95, 0.06, 2.05), (x, -d / 2 - 0.02, 1.02), fr, 0.01, parent=r)
                box((0.80, 0.07, 1.95), (x, -d / 2 - 0.035, 0.98), wood("DoorH", (0.28, 0.16, 0.10), (0.40, 0.25, 0.15)), 0.01, parent=r)
                continue
            z = 1.55 + fl * (h / floors)
            box((0.95, 0.06, 1.05), (x, -d / 2 - 0.02, z), fr, 0.01, parent=r)
            box((0.82, 0.07, 0.92), (x, -d / 2 - 0.03, z), gl, 0.004, parent=r)
            box((0.03, 0.08, 0.92), (x, -d / 2 - 0.035, z), fr, 0, parent=r)
            box((0.82, 0.08, 0.03), (x, -d / 2 - 0.035, z), fr, 0, parent=r)
    return r


def cone(loc=(0, 0, 0), s=1.0, parent=None):
    r = root(loc, 0, s, parent, "Cone")
    o, w = M("ConeO", (0.95, 0.36, 0.06), 0.5), M("ConeW", (0.95, 0.95, 0.95), 0.4)
    box((0.36, 0.36, 0.03), (0, 0, 0.015), o, 0.008, parent=r)
    f = lambda z: 0.14 - 0.115 * z / 0.7  # noqa: E731
    for z0, z1, m in ((0.03, 0.22, o), (0.22, 0.36, w), (0.36, 0.46, o), (0.46, 0.56, w), (0.56, 0.70, o)):
        lathe([(f(z0), z0), (f(z1), z1)], (0, 0, 0), m, (0, 0, 0), r, 28, "Cn", z1 > 0.69)
    return r


def bag(loc=(0, 0, 0), s=1.0, col=(0.03, 0.03, 0.035), seed=1, parent=None, tie=True):
    """tied bin bag"""
    r = root(loc, seed * 50, s, parent, "Bag")
    m = _mat(f"Bag{col}", lambda: _bagmat(col))
    rnd = random.Random(seed)
    n, k = 40, 18
    V, F = [], []
    for a in range(k + 1):
        t = a / k
        z = 0.55 * t
        rr = 0.27 * math.sin(math.pi * min(1, 0.16 + 0.80 * t)) ** 0.75 if t < 0.86 else 0.27 * math.sin(math.pi * 0.848) ** 0.75 * (1 - (t - 0.86) / 0.14 * 0.62)
        for j in range(n):
            an = 2 * math.pi * j / n
            w = 1 + 0.07 * math.sin(an * 3 + seed + 4 * t) + 0.035 * math.sin(an * 11 + 7 * t + seed) * (0.4 + t)
            V.append((rr * w * math.cos(an), rr * w * math.sin(an), z + 0.012 * math.sin(an * 5 + seed)))
    for a in range(k):
        for j in range(n):
            F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
    F += [tuple(range(n))[::-1], tuple(range(k * n, (k + 1) * n))]
    mesh("BagM", V, F, m, parent=r)
    if tie:
        for sx in (-1, 1):
            tube([(0, 0, 0.55), (sx * 0.06, 0.01, 0.62), (sx * 0.12, 0.02, 0.60), (sx * 0.10, 0.02, 0.55)], 0.018, m, r, 8, rs=[0.02, 0.028, 0.024, 0.008])
        sphere(0.045, (0, 0, 0.555), m, r, 16, 1.1, 1, 0.8)
    return r


def _bagmat(col):
    m, nt, b = new_mat("BagMat", 0.28, 0.5, coat=0.5)
    b.inputs["Base Color"].default_value = (*srgb(col), 1)
    human._bump(nt, b, 14, 0.9, 0.03)
    return m


def missile(loc=(0, 0, 0), s=1.0, rot=(0, 0, 0), parent=None, col=(0.86, 0.87, 0.85)):
    r = root(loc, 0, s, parent, "Missile")
    r.rotation_euler = tuple(math.radians(a) for a in rot)
    m, d, rd = M(f"Mis{col}", col, 0.4, 0.4, coat=0.3), M("MisD", (0.13, 0.13, 0.14), 0.5), M("MisR", (0.75, 0.08, 0.08), 0.5)
    lathe([(0.34, -0.25), (0.44, 0.0), (0.45, 0.1), (0.45, 4.6), (0.42, 4.9), (0.36, 5.4), (0.24, 6.0), (0.10, 6.5), (0.01, 6.7)], (0, 0, 0), m, (0, 0, 0), r, 48, "Mis", True)
    for z, h, q in ((0.9, 0.18, d), (2.7, 0.10, d), (4.3, 0.24, rd)):
        lathe([(0.4535, z), (0.4535, z + h)], (0, 0, 0), q, (0, 0, 0), r, 48, "Band", False)
    lathe([(0.30, -0.55), (0.22, -0.25)], (0, 0, 0), d, (0, 0, 0), r, 32, "Noz", False)
    for k in range(4):
        e = empty((0, 0, 0), "F", r)
        e.rotation_euler.z = math.radians(45 + 90 * k)
        extrude([(0.43, 0.05), (0.95, -0.15), (0.95, 0.35), (0.43, 1.1)], 0.04, (0, 0.02, 0), d, (90, 0, 0), e, 0.008)
    return r


def heel(loc=(0, 0, 0), rz=0, s=1.0, col=(0.75, 0.05, 0.10), parent=None, me_only=False):
    """high-heeled pump, toe towards -y, real size about 0.24 m"""
    key = f"heel{col}"
    if key not in S:
        m = M(f"Shoe{col}", col, 0.22, 0.5, coat=1.0)
        inn = M("ShoeIn", (0.78, 0.62, 0.48), 0.6)
        n = 18
        T = np.unique(np.concatenate([np.linspace(0, 1, 26), np.linspace(0, 0.08, 6), np.linspace(0.92, 1, 7)]))
        # sole centre line: toe (t=0) flat to the ball (0.36), then rises to the heel seat
        ys = -0.120 + 0.235 * T
        zs = np.where(T < 0.36, 0.004, 0.004 + 0.084 * np.clip((T - 0.36) / 0.56, 0, 1) ** 1.55)
        hw = np.interp(T, [0, 0.02, 0.07, 0.16, 0.34, 0.55, 0.75, 0.90, 0.965, 1.0], [0.0012, 0.010, 0.020, 0.031, 0.039, 0.029, 0.026, 0.027, 0.018, 0.0015])
        hh = np.interp(T, [0, 0.02, 0.07, 0.18, 0.34, 0.42, 0.60, 0.80, 0.95, 1.0], [0.0012, 0.012, 0.022, 0.034, 0.045, 0.030, 0.020, 0.034, 0.046, 0.045])
        opn = np.interp(T, [0, 0.33, 0.37, 0.45, 1], [0, 0, 0.55, 0.92, 1.0])
        rings = []
        for y, z, w, h, o in zip(ys, zs, hw, hh, opn):
            ring = []
            a0 = math.pi / 2 * o
            for k in range(n + 1):
                a = -math.pi / 2 + a0 * 0 + (2 * math.pi) * k / n if False else None
                u = -1 + 2 * k / n
                an = math.pi / 2 + u * (math.pi - (math.pi / 2) * o * 0.98) if False else (u * (math.pi * (1 - 0.5 * o)))
                # u = 0 bottom centre; +-end = top edge
                x = w * math.sin(an) * (1 if abs(an) < math.pi / 2 else (1 - 0.18 * o * (abs(an) - math.pi / 2)))
                zz = z + h * (1 - math.cos(an)) / 2 if o < 0.5 else z + h * min(1.0, (1 - math.cos(an)))
                ring.append((x, y, zz))
            rings.append(ring)
        o = loft(rings, m, name="HeelSrc", closed=False, cap=False)
        md = o.modifiers.new("So", "SOLIDIFY")
        md.thickness, md.offset = 0.0025, -1
        su = o.modifiers.new("Su", "SUBSURF")
        su.levels = su.render_levels = 1
        # stiletto
        h2 = []
        for t in np.linspace(0, 1, 9):
            z = 0.088 * (1 - t)
            y = 0.098 + 0.006 * t - 0.010 * math.sin(math.pi * t) * 0.5
            q = 0.022 * (1 - t) ** 2.2 + 0.0048
            h2.append([(q * math.cos(a), y + q * 0.9 * math.sin(a), z) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)])
        o2 = loft(h2, m, name="HeelSrc2")
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.from_mesh(o2.data)
        bm.to_mesh(me)
        bm.free()
        me.shade_smooth()
        for x in (o, o2):
            bpy.data.objects.remove(x)
        S[key] = me
    if me_only:
        return S[key]
    o = link(bpy.data.objects.new("Heel", S[key]))
    o.location, o.scale = loc, (s,) * 3
    o.rotation_euler.z = math.radians(rz)
    if parent:
        o.parent = parent
    return o


def key_long(loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
    """vault key about 0.30 m long along +x"""
    r = root(loc, 0, s, parent, "Key")
    r.rotation_euler = tuple(math.radians(a) for a in rot)
    m = ST(0.24)
    cyl(0.0075, 0.23, (0.035, 0, 0), m, (0, 90, 0), r, 24)
    pts = [(-0.115 + 0.032 * math.cos(a), 0, 0.032 * math.sin(a) * 1.15) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    tube(pts, 0.0062, m, r, 12, True)
    for x in (-0.072, -0.060):
        cyl(0.0115, 0.007, (x, 0, 0), m, (0, 90, 0), r, 24, bevel=0.002)
    for k, (x, h, w) in enumerate(((0.082, 0.030, 0.007), (0.093, 0.022, 0.007), (0.104, 0.034, 0.007), (0.115, 0.018, 0.007), (0.126, 0.030, 0.007), (0.137, 0.025, 0.006))):
        for sg in (-1, 1):
            box((w, 0.004, h * (1 if sg < 0 else 0.8)), (x, 0, sg * (0.006 + h / 2 * (1 if sg < 0 else 0.8))), m, 0.001, parent=r)
    cyl(0.0095, 0.012, (0.148, 0, 0), m, (0, 90, 0), r, 24, bevel=0.002)
    return r
