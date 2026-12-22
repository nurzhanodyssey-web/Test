"""Antwerp Diamond Center, February 2003."""
from lad import *
from pr2 import _mat
from s_hook import _studio, lerp
from s_hatton import dark, lamp, DARKC, FLOORC

TX = os.path.join(R, "assets/tex3/")


def beam(p, q, r0, r1, col, k=0.5, name=None, n=40, soft=0.35):
    """additive cone of light from p to q (no noise: emission + transparent)"""
    p, q = Vector(p), Vector(q)
    d = q - p
    L_ = d.length
    V, F, A = [], [], []
    m_ = 14
    for i in range(m_ + 1):
        t = i / m_
        r_ = r0 + (r1 - r0) * t
        for j in range(n):
            a = 2 * math.pi * j / n
            V.append((r_ * math.cos(a), r_ * math.sin(a), L_ * t))
            A.append((1 - t) ** 1.5 + 0.10 * (1 - t))
    for i in range(m_):
        for j in range(n):
            F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    m = bpy.data.materials.new(name or "Beam")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out, em, tr, ad = (nt.nodes.new(x) for x in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeAddShader"))
    at, mu = nt.nodes.new("ShaderNodeAttribute"), nt.nodes.new("ShaderNodeMath")
    lw, m2 = nt.nodes.new("ShaderNodeLayerWeight"), nt.nodes.new("ShaderNodeMath")
    at.attribute_name = "a"
    mu.operation = m2.operation = "MULTIPLY"
    mu.name = "Gain"
    mu.inputs[1].default_value = k
    iv = nt.nodes.new("ShaderNodeMath")
    iv.operation = "SUBTRACT"
    iv.inputs[0].default_value = 1.0
    lw.inputs[0].default_value = soft                                    # 0.83 = very soft edge
    em.inputs[0].default_value = (*srgb(col), 1)
    nt.links.new(at.outputs["Fac"], mu.inputs[0])
    nt.links.new(lw.outputs["Facing"], iv.inputs[1])
    nt.links.new(mu.outputs[0], m2.inputs[0])
    nt.links.new(iv.outputs[0], m2.inputs[1])
    nt.links.new(m2.outputs[0], em.inputs[1])
    nt.links.new(em.outputs[0], ad.inputs[0])
    nt.links.new(tr.outputs[0], ad.inputs[1])
    nt.links.new(ad.outputs[0], out.inputs[0])
    o = mesh("Beam", V, F, m, p, True)
    at_ = o.data.attributes.new("a", "FLOAT", "POINT")
    at_.data.foreach_set("value", A)
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.visible_shadow = False
    S.setdefault("gain", {})[o.name] = mu.inputs[1]
    return o


NAMES = ["combination lock", "key lock", "seismic sensor", "steel gate", "magnetic field", "camera", "alarm code", "light sensor", "heat sensor", "motion sensor"]


def _cam_box(p, loc, rz=0, tilt=-18):
    """security camera on a bracket"""
    e = root(loc, rz, 1, p, "SecCam")
    w, dk = M("CamW", (0.86, 0.87, 0.88), 0.35, coat=0.3), M("Dark", (0.06, 0.06, 0.07), 0.6)
    b = empty((0, -0.16, 0.0), "SC", e)
    b.rotation_euler.x = math.radians(tilt)
    box((0.15, 0.34, 0.13), (0, -0.06, 0), w, 0.02, parent=b)
    box((0.17, 0.40, 0.02), (0, -0.08, 0.075), w, 0.006, parent=b)
    cyl(0.045, 0.05, (0, -0.245, 0), dk, (90, 0, 0), b, 28)
    cyl(0.032, 0.012, (0, -0.272, 0), M("Lens", (0.04, 0.05, 0.10), 0.05, 0.8, coat=1), (90, 0, 0), b, 28)
    sphere(0.010, (0.05, -0.232, 0.04), EM("LedR", (1.0, 0.05, 0.03), 14), b, 12)
    cyl(0.022, 0.16, (0, -0.06, 0.0), w, (90, 0, 0), e, 14)
    return e


def layer(k, num_rz=52):
    """security layer k (0..9): slab about 2.5 x 2.5 m standing on the floor, front towards -y; pivot at the back lower edge"""
    r = empty((0, 0, 0), f"Lay{k}")
    st = _mat("LaySt", lambda: noise_mat("LaySt", (0.40, 0.42, 0.46), (0.50, 0.52, 0.56), 1.2, 0.34, 0.5, metal=0.7))
    lt = _mat("LayLt", lambda: noise_mat("LayLt", (0.70, 0.72, 0.75), (0.80, 0.82, 0.85), 1.2, 0.40, 0.5, metal=0.4))
    dk, g = M("Dark", (0.06, 0.06, 0.07), 0.6), G()
    W, H, D = 2.5, 2.5, 0.14
    y = -D / 2
    f = y - D / 2
    if k != 3:
        box((W, D, H), (0, y, H / 2), st if k % 2 else lt, 0.03, parent=r)
        for sx in (-1, 1):
            for sz in (0.12, H - 0.12):
                cyl(0.035, 0.03, (sx * (W / 2 - 0.12), f - 0.01, sz), dk, (90, 0, 0), r, 16)
    if k == 0:
        cyl(0.62, 0.08, (0, f - 0.03, 1.28), M("DialB", (0.05, 0.05, 0.055), 0.4), (90, 0, 0), r, 64, bevel=0.02)
        cyl(0.30, 0.20, (0, f - 0.14, 1.28), lt, (90, 0, 0), r, 48, bevel=0.03)
        for q in range(50):
            a = 2 * math.pi * q / 50
            L_ = 0.09 if q % 5 == 0 else 0.05
            box((0.010, 0.006, L_), ((0.56 - L_ / 2) * math.sin(a), f - 0.072, 1.28 + (0.56 - L_ / 2) * math.cos(a)), M("Tick", (0.95, 0.95, 0.95), 0.5), 0, (0, math.degrees(a), 0), r)
    if k == 1:
        cyl(0.42, 0.06, (0, f - 0.02, 1.28), g, (90, 0, 0), r, 56, bevel=0.015)
        cyl(0.10, 0.02, (0, f - 0.052, 1.38), dk, (90, 0, 0), r, 28)
        extrude([(-0.045, 0), (0.045, 0), (0.075, -0.30), (-0.075, -0.30)][::-1], 0.02, (0, f - 0.043, 1.36), dk, (90, 0, 0), r)
    if k == 2:
        gl = EM("SeisG", (0.15, 1.0, 0.45), 3.0)
        box((1.7, 0.05, 1.0), (0, f - 0.02, 1.3), dk, 0.03, parent=r)
        pts = []
        for q in range(121):
            t = q / 120
            x = -0.78 + 1.56 * t
            am = 0.36 * math.exp(-((t - 0.52) / 0.16) ** 2)
            pts.append((x, f - 0.055, 1.3 + am * math.sin(t * 95)))
        tube(pts, 0.013, gl, r, 6)
    if k == 3:
        ir = M("GateI", (0.16, 0.17, 0.19), 0.35, 0.5, 0.85)
        for sx in (-1, 1):
            box((0.14, D, H), (sx * (W / 2 - 0.07), y, H / 2), ir, 0.02, parent=r)
        for z in (0.07, H * 0.5, H - 0.07):
            box((W, D, 0.14), (0, y, z), ir, 0.02, parent=r)
        for q in range(12):
            cyl(0.028, H, (-W / 2 + 0.22 + q * (W - 0.44) / 11, y, H / 2), ir, (0, 0, 0), r, 14)
        box((0.24, D + 0.06, 0.34), (W / 2 - 0.36, y, H * 0.5), g, 0.03, parent=r)
    if k == 4:
        mb = EM("MagB", (0.25, 0.55, 1.0), 3.0)
        for sx in (-1, 1):
            box((0.30, 0.12, 0.95), (sx * 0.72, f - 0.05, 1.28), M("MagR" if sx < 0 else "MagW", (0.78, 0.06, 0.06) if sx < 0 else (0.88, 0.88, 0.90), 0.4), 0.03, parent=r)
        for q in range(7):
            h = 0.12 * (q - 3)
            tube([(-0.57, f - 0.06, 1.28 + h * 0.9), (-0.25, f - 0.10, 1.28 + h * 1.9), (0.25, f - 0.10, 1.28 + h * 1.9), (0.57, f - 0.06, 1.28 + h * 0.9)], 0.011, mb, r, 6)
    if k == 5:
        _cam_box(r, (0, f, 1.55), 0, -12).scale = (2.6, 2.6, 2.6)
    if k == 6:
        box((0.95, 0.07, 1.35), (0, f - 0.03, 1.28), dk, 0.05, parent=r)
        box((0.72, 0.02, 0.22), (0, f - 0.072, 1.74), EM("KpS", (0.20, 0.95, 0.50), 1.6), 0.01, parent=r)
        for q in range(12):
            c = M("KpK", (0.80, 0.81, 0.82), 0.5) if q not in (9, 11) else M("KpR" if q == 9 else "KpG", (0.80, 0.10, 0.08) if q == 9 else (0.10, 0.60, 0.20), 0.5)
            box((0.19, 0.05, 0.17), (-0.25 + 0.25 * (q % 3), f - 0.075, 1.44 - 0.23 * (q // 3)), c, 0.02, parent=r)
    if k == 7:
        sphere(0.42, (0, f, 1.30), EM("LiS", (1.0, 0.90, 0.45), 2.6), r, 40, 1, 0.45, 1)
        for q in range(10):
            a = 2 * math.pi * q / 10
            box((0.05, 0.03, 0.24), (0.68 * math.sin(a), f - 0.01, 1.30 + 0.68 * math.cos(a)), EM("LiS", (1.0, 0.90, 0.45), 2.6), 0.012, (0, math.degrees(a), 0), r)
    if k == 8:
        rd = EM("HeS", (1.0, 0.22, 0.06), 2.4)
        cyl(0.15, 0.06, (0, f - 0.02, 0.80), rd, (90, 0, 0), r, 32)
        for q in (-1, 0, 1):
            pts = [(q * 0.34 + 0.09 * math.sin(t * 6.5), f - 0.03, 1.10 + 0.75 * t) for t in np.linspace(0, 1, 24)]
            tube(pts, 0.036, rd, r, 10)
    if k == 9:
        bl = EM("MoS", (0.20, 0.85, 1.0), 2.4)
        sphere(0.20, (0, f, 1.95), M("CamW", (0.86, 0.87, 0.88), 0.35, coat=0.3), r, 32)
        for q in range(4):
            rr = 0.40 + 0.26 * q
            tube([(rr * math.sin(a), f - 0.03, 1.95 - rr * math.cos(a)) for a in np.linspace(-0.75, 0.75, 22)], 0.026, bl, r, 8)
    t = text(str(k + 1), (0.0, y, H + 0.06), 0.72, GREENM(), (90, 0, num_rz), ext=0.05, parent=r)
    return r


def GREENM():
    return M("NumG", (0.16, 0.62, 0.20), 0.45)


def _layers(N):
    ladder(N)
    L_ = []
    for k in range(10):
        L_.append(layer(k))
    return L_


def aw_layers(N):
    L_ = _layers(N)
    f0 = 58
    gap = lambda f: 0.16 + 1.02 * ease((f - f0) / 32, "io")  # noqa: E731
    for k, e in enumerate(L_):
        anim(e, "location", lambda f, k=k: (0, gap(f) * k, 0), f0 - 2, f0 + 36)
        e.location = (0, 0.16 * k, 0)
        track(f"l{k}", e, (1.25, -0.14, 0.62))
    for k in range(1, 10):
        t = [c for c in L_[k].children if c.name.startswith("Txt")]
        for c in t:
            pop(c, f0 + 4 + 3 * k, 9)
    for k, key in ((5, "SecCam"), (4, "Box"), (7, "Sph"), (0, "zzz")):       # parts that stick out grow once there is room
        for c in L_[k].children:
            if c.name.startswith(key) and (k != 4 or c.dimensions.x < 0.5):
                pop(c, f0 + 10 + k, 10, c.scale.x)
    cam([(1, (1.4, -6.6, 1.55), (0.1, 0, 1.38)), (f0 - 6, (1.9, -5.7, 1.65), (0.1, 0, 1.40)), (f0 + 34, (7.4, -4.6, 3.3), (0.0, 3.6, 1.2)), (N, (8.0, -3.4, 3.4), (0.0, 4.0, 1.2))], 34, "s")


def aw_past(N):
    L_ = _layers(N)
    sp, f0, dur, dt = 1.05, 9, 8.5, 4.3
    th = lambda f, k: math.radians(83.5 if k < 9 else 90) * min(1, max(0, (f - f0 - k * dt) / dur)) ** 1.9  # noqa: E731
    for k, e in enumerate(L_):
        e.location = (0, sp * k, 0)
        anim(e, "rotation_euler", lambda f, k=k: (-th(f, k), 0, 0), max(1, int(f0 + k * dt) - 2), min(N + 2, int(f0 + k * dt + dur) + 3))
        if k:
            for c in [c for c in e.children if c.name.startswith("Txt")]:
                pass
    burst((0, sp * 9 + 2.0, 0.1), int(f0 + 9 * dt + dur), 26, 2.2, 0.5, 26, (0.93, 0.94, 0.96), 4, 0.5, alpha=0.5)
    P = Person("T", "thief", fingers=0.1)
    a = lambda f: th(f, 0)  # noqa: E731
    hy = lambda f: -0.14 * math.cos(a(f)) + 1.42 * math.sin(a(f))  # noqa: E731
    hz = lambda f: 1.42 * math.cos(a(f)) + 0.14 * math.sin(a(f))  # noqa: E731
    w = lambda f: 1 - ease((f - f0 - 5) / 9, "s")  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=5.0, face=180, at=(0.05, -0.72), inplace=True, look=lambda f: ((0, 5, 1.2), 0.8),
            ik={"R": lambda f: ((0.30, hy(f) - 0.10, hz(f)), w(f), (0, 0.3, 1), (0, 1, 0)), "L": lambda f: ((-0.22, hy(f) - 0.10, hz(f)), w(f), (0, 0.3, 1), (0, 1, 0))})
    cam([(1, (6.0, -4.4, 2.3), (0, 0.6, 1.15)), (12, (6.3, -3.4, 2.4), (0, 1.2, 1.1)), (56, (7.0, 6.6, 3.1), (0, 8.8, 0.8)), (N, (7.0, 7.2, 3.1), (0, 9.2, 0.7))], 31, "s")
    shake(int(f0 + 9 * dt + dur), 12, 0.05)


def aw_dial(N):
    _studio(N, (0, 0, 1.2), 900, 260)
    st = _mat("LaySt", lambda: noise_mat("LaySt", (0.34, 0.36, 0.40), (0.46, 0.48, 0.52), 1.6, 0.30, 0.5, 0.15, 160, metal=0.8))
    box((5, 0.3, 4.2), (0, 0.18, 1.6), st, 0.0)
    for sx in (-1.5, 1.5):
        for z in (0.4, 1.2, 2.0):
            cyl(0.06, 0.05, (sx, 0.02, z), ST(0.25), (90, 0, 0), None, 28, bevel=0.012)
    c = (0, 0, 1.2)
    lathe([(0.60, 0.05), (0.60, -0.02), (0.63, -0.05), (0.70, -0.05), (0.73, -0.01), (0.73, 0.05)], c, ST(0.2), (90, 0, 0), None, 96, "Ring", False, auto=True)
    d = empty(c, "Dial")
    cyl(0.595, 0.09, (0, -0.03, 0), M("DialB", (0.035, 0.035, 0.04), 0.35, 0.5, coat=0.4), (90, 0, 0), d, 96, bevel=0.012)
    tk = M("Tick", (0.95, 0.95, 0.95), 0.5)
    for q in range(100):
        a = 2 * math.pi * q / 100
        L_ = 0.075 if q % 10 == 0 else (0.052 if q % 5 == 0 else 0.032)
        box((0.0065 if q % 10 == 0 else 0.004, 0.003, L_), ((0.578 - L_ / 2) * math.sin(a), -0.0765, (0.578 - L_ / 2) * math.cos(a)), tk, 0, (0, math.degrees(a), 0), d)
        if q % 10 == 0:
            text(str(q), (0.455 * math.sin(a), -0.0765, 0.455 * math.cos(a)), 0.085, tk, (90, math.degrees(a), 0), ext=0.0005, parent=d, valign="CENTER")
    kn = _mat("KnobS", lambda: noise_mat("KnobS", (0.58, 0.60, 0.64), (0.68, 0.70, 0.74), 40, 0.38, 0.5, 0.05, 200, metal=0.55))
    lathe([(0.0, 0.28), (0.20, 0.28), (0.225, 0.26), (0.235, 0.10), (0.27, 0.07), (0.27, 0.04)], (0, 0, 0), kn, (90, 0, 0), d, 72, "Knob", True, auto=True)
    for q in range(36):
        a = 2 * math.pi * q / 36
        cyl(0.012, 0.16, (0.236 * math.cos(a), -0.18, 0.236 * math.sin(a)), kn, (90, 0, 0), d, 10)
    extrude([(-0.035, 0), (0.035, 0), (0, -0.075)][::-1], 0.012, (0, -0.075, 1.2 + 0.70), M("Ptr", (0.85, 0.06, 0.05), 0.4), (90, 0, 0))
    K = [(1, 0), (16, -34), (22, -34), (38, 57), (44, 57), (58, -12), (63, -12), (80, 78), (N + 2, 78)]

    def an(f):
        for (a, u), (b, v) in zip(K, K[1:]):
            if f <= b:
                return u + (v - u) * ease((f - a) / (b - a), "io")
        return K[-1][1]
    anim(d, "rotation_euler", lambda f: (0, math.radians(3.6 * an(f)), 0))
    light("AREA", (-2.4, -2.2, 2.8), 120, 1.0, (0.75, 0.88, 1.0), (0, 0, 1.2))
    light("AREA", (2.2, -1.6, 0.6), 50, 0.8, (1.0, 0.85, 0.65), (0, 0, 1.2))
    track("dial", (0, 0, 2.05))
    cam([(1, (-0.9, -2.7, 1.55), (0.0, 0, 1.24)), (N, (0.55, -2.35, 1.25), (0.0, 0, 1.26))], 36, "s")


def aw_key(N):
    _studio(N, (0, 0, 0.06), 260, 90)
    box((5, 3.2, 0.06), (0, 0.4, -0.03), _mat("Felt", lambda: noise_mat("Felt", (0.09, 0.13, 0.12), (0.13, 0.18, 0.165), 20, 0.95, 0.1, 0.4, 160)), 0.01)
    # ruler, 12 inches = 1.5 units, so the key is scaled x4.92
    wd = wood("RulW", (0.80, 0.60, 0.34), (0.90, 0.72, 0.45), 0.45, 0.3)
    box((1.60, 0.17, 0.018), (0, -0.24, 0.009), wd, 0.003)
    ink = M("Ink", (0.03, 0.03, 0.035), 0.6)
    for q in range(97):
        x = -0.75 + 1.5 * q / 96
        L_ = 0.062 if q % 8 == 0 else (0.044 if q % 4 == 0 else (0.03 if q % 2 == 0 else 0.02))
        box((0.0028, L_, 0.0012), (x, -0.157 - L_ / 2, 0.0185), ink, 0)
        if q % 8 == 0 and q:
            text(str(q // 8), (x - 0.005, -0.288, 0.0186), 0.055, ink, (0, 0, 0), ext=0.0003)
    k = key_long((0, 0, 0), (0, 0, 0), 4.92)
    f0, imp = -4, 6

    def z(f):
        if f < imp:
            t = max(0, (f - f0) / (imp - f0))
            return 0.10 + 0.9 * (1 - t * t)
        u = (f - imp) / 24
        return 0.10 + max(0, 0.9 * u - 4.9 * u * u)
    anim(k, "location", lambda f: (-0.0, 0.05, z(f)))
    anim(k, "rotation_euler", lambda f: (math.radians(90 + 0), 0.25 * max(0, 1 - (f - f0) / (imp - f0)), 0))
    sparkle((0.52, 0.02, 0.22), 0.16, 20, 14)
    track("a", (-0.75, 0.33, 0.03))
    track("b", (0.75, 0.33, 0.03))
    cam([(1, (0.35, -1.75, 1.45), (0, -0.02, 0.05)), (N, (-0.15, -1.55, 1.35), (0, -0.02, 0.05))], 38, "s")


def aw_sens(N):
    dark(N, 0.13, (0.6, 0.75, 1.0), 0.5, 0.5, 1.15)
    wl = _mat("SenW", lambda: noise_mat("SenW", (0.20, 0.24, 0.30), (0.25, 0.29, 0.36), 0.8, 0.6, 0.3, 0.08, 40))
    box((22, 0.3, 4.4), (2, 0.15, 2.2), wl, 0)
    for x in np.arange(-8, 13, 1.6):
        box((0.03, 0.02, 4.4), (x, -0.005, 2.2), M("Dark", (0.06, 0.06, 0.07), 0.6), 0)
    box((22, 9, 0.2), (2, -4.4, -0.1), FLOORC(), 0)
    w, lens = M("CamW", (0.86, 0.87, 0.88), 0.35, coat=0.3), M("Lens", (0.04, 0.05, 0.10), 0.05, 0.8, coat=1)
    spec = ((-3.0, 4, (1.0, 0.25, 0.06), "h"), (0.0, 30, (1.0, 0.92, 0.60), "l"), (3.0, 60, (0.15, 0.75, 1.0), "m"))
    for x, f0, col, nm in spec:
        b = root((x, 0, 2.75), 0, 1, None, "Sen" + nm)
        box((0.46, 0.20, 0.62), (0, -0.10, 0), w, 0.05, parent=b)
        if nm == "h":
            cyl(0.15, 0.06, (0, -0.21, 0.06), M("Dark", (0.06, 0.06, 0.07), 0.6), (90, 0, 0), b, 36)
            cyl(0.115, 0.03, (0, -0.24, 0.06), EM("LenH", col, 5), (90, 0, 0), b, 36)
        elif nm == "l":
            sphere(0.16, (0, -0.18, 0.05), EM("LenL", col, 4), b, 32, 1, 0.55, 1)
        else:
            sphere(0.19, (0, -0.16, 0.04), M("LenM", (0.80, 0.85, 0.90), 0.25, 0.5, coat=0.6), b, 32, 1, 0.65, 0.9)
            for q in range(5):
                box((0.012, 0.02, 0.26), (-0.10 + 0.05 * q, -0.275 + 0.012 * abs(q - 2), 0.04), EM("LenQ", col, 4), 0, parent=b)
        sphere(0.018, (0.16, -0.205, -0.22), EM("LedG", (0.2, 1.0, 0.3), 14), b, 12)
        pop(b, f0, 10)
        bm = beam((x, -0.30, 2.80), (x, -2.1, 0.0), 0.10, 1.0, col, 0.0, "Bm" + nm)
        on = lambda f, f0=f0, nm=nm: ease((f - f0 - 5) / 8, "s") * (1 + 0.25 * math.sin(f * 0.6))  # noqa: E731
        anim(S["gain"][bm.name], "default_value", lambda f, on=on: 0.42 * on(f))
        sp = light("SPOT", (x, -0.32, 2.80), 0, 0.04, col, (x, -2.1, 0), 58, 0.25)
        anim(sp.data, "energy", lambda f, on=on: 420 * on(f))
        track("s" + nm, (x, -0.2, 3.25))
    # vault door with magnets
    X0 = 6.7
    ds = _mat("LaySt", lambda: noise_mat("LaySt", (0.40, 0.42, 0.46), (0.50, 0.52, 0.56), 1.2, 0.34, 0.5, metal=0.7))
    for sx in (-1, 1):
        box((1.15, 0.16, 3.1), (X0 + sx * 0.59, -0.08, 1.55), ds, 0.02)
        box((0.26, 0.16, 0.70), (X0 + sx * 0.30, -0.24, 2.35), M("MagR" if sx < 0 else "MagW", (0.78, 0.06, 0.06) if sx < 0 else (0.88, 0.88, 0.90), 0.4), 0.03)
        tube([(X0 + sx * 0.32, -0.30, 1.25), (X0 + sx * 0.32, -0.36, 1.30), (X0 + sx * 0.32, -0.36, 1.70), (X0 + sx * 0.32, -0.30, 1.75)], 0.022, ST(0.25), None, 10)
    f0 = 92
    mb = emit("MagF", (0.35, 0.60, 1.0), 0)
    s_ = mb.node_tree.nodes["Emission"].inputs[1]
    anim(s_, "default_value", lambda f: 2.2 * ease((f - f0) / 10, "s") * (1 + 0.3 * math.sin(f * 0.8)))
    for q in range(11):
        h = (q - 5) / 5
        R1 = 0.5 + 0.9 * abs(h)
        sg = 1 if h >= 0 else -1
        for side in (-1, 1):
            pass
        pts = [(X0 + 0.40 * (0.55 + abs(h) * 1.7) * math.cos(a), -0.36 - 0.05 * abs(h), 2.35 + sg * (0.04 + abs(h) * 1.05) * math.sin(a)) for a in np.linspace(0, math.pi, 30)]
        o = tube(pts, 0.012, mb, None, 8)
        show(o, f0 + int(abs(h) * 8))
    L_ = light("POINT", (X0, -0.9, 2.35), 0, 0.3, (0.35, 0.60, 1.0))
    anim(L_.data, "energy", lambda f: 38 * ease((f - f0) / 10, "s") * (1 + 0.25 * math.sin(f * 0.8)))
    light("AREA", (X0, -4.0, 3.2), 45, 1.6, (0.8, 0.9, 1.0), (X0, 0, 1.6))
    track("mag", (X0, -0.2, 3.35))
    cam([(1, (-2.6, -6.4, 1.7), (-2.6, 0, 1.75)), (28, (-1.5, -6.4, 1.7), (-1.3, 0, 1.75)), (62, (2.2, -6.4, 1.7), (2.3, 0, 1.75)), (100, (6.0, -5.9, 1.8), (6.4, 0, 1.85)), (N, (6.4, -5.5, 1.85), (6.6, 0, 1.9))], 31, "io")


def aw_leo(N):
    _studio(N, (0, 0, 1.1), 700, 260)
    light("SPOT", (0.0, 3.4, 4.2), 1500, 0.3, (0.75, 0.86, 1.0), (0, 0, 1.0), 46, 0.7)
    light("AREA", (0.9, -3.4, 1.9), 60, 1.4, (1.0, 0.95, 0.88), (0, 0, 1.45))
    puffs(10, (-2.6, 2.6, 1.6, 3.4), 0.5, 1.0, (0.35, 0.40, 0.50), 3, None, 0.5, "puff", 0.16)
    P = Person("Leo", "suit", skin="tan", hair="darkgrey", hair_style="receding", fingers=0.45)
    v = 0.038
    P.mocap("104_35", 1, N + 2, start=1.5, face=0, at=(0, 2.0), inplace=True, look=lambda f: ((0.4, -8, 1.55), 0.8))
    anim(P.ob, "location", lambda f: (0, 2.0 - v * f, P.ob.location.z))
    P.blink([24, 58])
    b = empty((0, 0, 0), "Case")
    lt = M("CaseL", (0.20, 0.10, 0.05), 0.4, 0.4, coat=0.4)
    box((0.12, 0.46, 0.33), (0, 0, -0.24), lt, 0.02, parent=b)
    tube([(0, -0.07, -0.075), (0, -0.06, -0.015), (0, 0.06, -0.015), (0, 0.07, -0.075)], 0.012, lt, b, 8)
    for y in (-0.15, 0.15):
        box((0.126, 0.035, 0.05), (0, y, -0.10), G(), 0.004, parent=b)
    h = lambda f: P.bone_world("wrist.L", True)  # noqa: E731
    P.grip(b, "L", (0.03, 0.10, 0.0), (0, 0, 0))
    track("head", P.ob, (0.0, 0.0, 1.95))
    cam([(1, (0.7, -3.3, 1.35), (0, 0.6, 1.15)), (N, (0.45, -3.6, 1.45), (0, -0.2, 1.28))], 38, "s")


def aw_office(N):
    dark(N, 0.5, (0.84, 0.90, 1.0), 0.45, 0.25, 1.22)
    wl = _mat("OffW", lambda: noise_mat("OffW", (0.62, 0.60, 0.54), (0.70, 0.68, 0.62), 0.7, 0.9, 0.1, 0.1, 40))
    room(6.4, 6.0, 3.1, wl, wood("OffF", (0.30, 0.18, 0.10), (0.42, 0.27, 0.16), 0.35, 0.3), M("Ceil", (0.75, 0.74, 0.71), 0.9), y0=-3.4)
    yw = 2.6
    card(2.7, 1.89, img_mat("BluP", TX + "blueprint.png", 0.7, 0.2, 0.12), (0.35, yw - 0.02, 1.72))
    pin, red = M("Pin", (0.85, 0.05, 0.05), 0.3, coat=0.5), M("Str", (0.80, 0.04, 0.05), 0.7)
    for x, z in ((-0.95, 2.62), (1.65, 2.62), (-0.95, 0.82), (1.65, 0.82)):
        sphere(0.022, (x, yw - 0.035, z), pin, None, 14)
    rnd = random.Random(5)
    note = [M("Nt1", (0.98, 0.90, 0.35), 0.8), M("Nt2", (0.98, 0.62, 0.45), 0.8), M("Nt3", (0.62, 0.86, 0.62), 0.8)]
    spots = [(-1.55, 2.35), (-1.75, 1.75), (-1.45, 1.20), (2.15, 2.30), (2.40, 1.72), (2.10, 1.15)]
    tgt = [(-0.32, 2.05), (0.05, 1.55), (-0.05, 1.32), (0.60, 1.95), (0.95, 1.83), (1.35, 2.15)]
    for q, ((x, z), (tx, tz)) in enumerate(zip(spots, tgt)):
        card(0.42, 0.30, img_mat("PhL%d" % (q % 2), TX + ("blueprint.png" if q % 2 else "permit.png"), 0.7, 0.2) if q % 3 == 2 else M("Phot%d" % (q % 3), ((0.30, 0.34, 0.40), (0.42, 0.38, 0.32))[q % 2], 0.4), (x, yw - 0.018, z), (90, rnd.uniform(-6, 6), 0))
        card(0.46, 0.36, M("PhW", (0.93, 0.92, 0.88), 0.7), (x, yw - 0.012, z - 0.01), (90, rnd.uniform(-3, 3), 0))
        sphere(0.020, (x, yw - 0.035, z + 0.15), pin, None, 12)
        sphere(0.020, (tx, yw - 0.035, tz), pin, None, 12)
        o = tube([(x, yw - 0.04, z + 0.15), (tx, yw - 0.04, tz)], 0.006, red, None, 6)
        show(o, 12 + 7 * q)
        n_ = card(0.17, 0.17, note[q % 3], (x + 0.33 * (1 if x < 0 else -1), yw - 0.022, z - 0.12), (90, rnd.uniform(-10, 10), 0))
        show(n_, 9 + 7 * q)
    desk((-0.9, 0.55, 0), 0, 2.0, 0.85)
    for q in range(7):
        paper((-0.9 + rnd.uniform(-0.7, 0.7), 0.55 + rnd.uniform(-0.22, 0.22), 0.745 + 0.002 * q), rot=(0, 0, rnd.uniform(-60, 60)), img=TX + "blueprint.png" if q == 6 else None)
    # desk lamp
    lm = M("LampG", (0.05, 0.22, 0.14), 0.3, coat=0.6)
    lathe([(0.10, 0), (0.10, 0.02), (0.02, 0.035)], (-1.65, 0.75, 0.74), G(), n=32)
    tube([(-1.65, 0.75, 0.76), (-1.65, 0.75, 1.10), (-1.52, 0.72, 1.20)], 0.012, G(), None, 10)
    lathe([(0.03, 0.10), (0.15, 0.0), (0.145, 0.0), (0.028, 0.092)], (-1.46, 0.70, 1.10), lm, (12, 14, 0), n=36, cap=False)
    light("POINT", (-1.46, 0.70, 1.09), 28, 0.05, (1.0, 0.82, 0.55))
    # sun sweeps past the window: days go by
    sp = light("SPOT", (-6, -4, 4), 0, 0.05, (1.0, 0.90, 0.72), (0.4, yw, 1.6), 42, 0.15)
    for f in range(1, N + 3):
        t = ((f - 1) % 30) / 30
        a = -1 + 2 * t
        sp.location = (-5.4 * a, -3.1, 2.4 + 0.6 * (1 - a * a))
        aim(sp, (0.4 + 0.9 * a, yw, 1.5))
        sp.keyframe_insert("location", frame=f)
        sp.keyframe_insert("rotation_euler", frame=f)
        sp.data.energy = 900 * max(0, math.sin(math.pi * t)) ** 1.2
        sp.data.keyframe_insert("energy", frame=f)
    light("AREA", (0.6, -2.6, 2.8), 60, 2.0, (0.85, 0.92, 1.0), (0.4, yw, 1.5))
    P = Person("Leo", "suit", skin="tan", hair="darkgrey", hair_style="receding", fingers=0.45)
    x, y = 1.05, 0.62
    P.mocap("77_02", 1, N + 2, start=8.0, face=172, at=(x, y), inplace=True, look=lambda f: ((0.3 + 0.8 * math.sin(f / 15), yw, 1.75 + 0.25 * math.sin(f / 11)), 0.95),
            ik={"R": lambda f: ((x + 0.02, y + 0.24, 1.42 + 0.006 * math.sin(f / 6)), 1.0, (-0.25, -0.1, 1.0), (0, -1, 0.2)), "L": lambda f: ((x + 0.10, y + 0.24, 1.10), 1.0, (1.0, 0.1, 0.1), (0, -1, 0))})
    track("bp", (0.35, yw, 2.75))
    cam([(1, (2.2, -3.1, 1.75), (0.45, yw, 1.55)), (N, (0.9, -2.5, 1.65), (0.30, yw, 1.62))], 29, "s")


def aw_val(N):
    dark(N, 0.55, (1.0, 0.92, 0.90), 0.5, 0.2, 1.05)
    wl = _mat("ValW", lambda: noise_mat("ValW", (0.62, 0.40, 0.42), (0.70, 0.47, 0.48), 0.9, 0.9, 0.1, 0.1, 40))
    box((9, 0.2, 5), (0, 0.1, 2.2), wl, 0)
    card(2.24, 1.84, img_mat("Cal", TX + "cal.png", 0.75, 0.15), (0, -0.045, 1.62))
    box((2.24, 0.03, 1.84), (0, -0.022, 1.62), M("PhW", (0.93, 0.92, 0.88), 0.7), 0.004)
    for q in range(30):                                            # wire binding
        x = -1.05 + 2.1 * q / 29
        tube([(x + 0.0, -0.05 + 0.03 * math.cos(a), 2.545 + 0.03 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)], 0.0045, ST(0.25), None, 6, True)
    wd = wood("ShelfW", (0.40, 0.26, 0.15), (0.55, 0.38, 0.24), 0.4, 0.3)
    box((4.2, 0.55, 0.07), (0, -0.28, 0.42), wd, 0.01)
    # heart box of chocolates, a rose and candles
    hp = [(0.030 * 16 * math.sin(t) ** 3, 0.030 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in np.linspace(0, 2 * math.pi, 60, endpoint=False)]
    hp = hp[::-1]
    hb = extrude(hp, 0.16, (-1.42, -0.42, 0.86), M("HeaR", (0.78, 0.04, 0.10), 0.35, 0.5, coat=0.6), (78, 0, 12), None, 0.02)
    for q, (x, y, h) in enumerate(((1.35, -0.25, 0.30), (1.58, -0.36, 0.20), (1.12, -0.38, 0.14))):
        cyl(0.065, h, (x, y, 0.455 + h / 2), M("Wax", (0.95, 0.90, 0.80), 0.6), n=28, bevel=0.01)
        fl = sphere(0.022, (x, y, 0.455 + h + 0.05), EM("Flm", (1.0, 0.70, 0.25), 18), None, 14, 1, 1, 2.0)
        anim(fl, "scale", lambda f, q=q: (1, 1, 1 + 0.18 * math.sin(f * 0.9 + q * 2)))
        light("POINT", (x, y - 0.05, 0.455 + h + 0.12), 7, 0.03, (1.0, 0.66, 0.32))
    st = M("Stem", (0.10, 0.32, 0.10), 0.6)
    tube([(-0.55, -0.46, 0.475), (-0.1, -0.44, 0.48), (0.35, -0.42, 0.50)], 0.010, st, None, 8)
    rr = M("RoseR", (0.72, 0.02, 0.06), 0.55, 0.3)
    for q in range(9):
        a = q * 2.4
        sphere(0.055 - 0.003 * q, (0.42 + 0.006 * q + 0.018 * math.cos(a), -0.42 + 0.026 * math.cos(a), 0.52 + 0.026 * math.sin(a)), rr, None, 16, 0.75, 1, 1)
    rnd = random.Random(8)
    for q in range(14):
        sphere(0.030, (rnd.uniform(-0.9, 1.0), rnd.uniform(-0.50, -0.20), 0.462), rr, None, 12, 1.3, 1, 0.18)
    light("AREA", (-1.8, -3.0, 3.6), 95, 1.8, (1.0, 0.94, 0.86), (0, 0, 1.6))
    light("AREA", (2.4, -2.2, 1.4), 35, 1.2, (1.0, 0.70, 0.70), (0, 0, 1.4))
    cw, ch, W, H = 1300 / 7, 160, 1400, 1150
    for nm, c, r_ in (("d14", 4, 2), ("d15", 5, 2), ("d16", 6, 2)):
        px, py = 50 + cw * (c + 0.5), 330 + ch * (r_ + 0.5)
        track(nm, ((px / W - 0.5) * 2.24, -0.05, 1.62 + (0.5 - py / H) * 1.84))
    cam([(1, (-0.7, -3.9, 1.6), (0.0, 0, 1.42)), (N, (0.42, -2.35, 1.62), (0.38, 0, 1.46))], 34, "s")


def aw_dia(N):
    lad(N, "cash", ["boxes", "cash", "dia"], ("dia", 26), dur=26)
    x0 = X["cash"] + 0.2
    for i, (dx, st, kw) in enumerate(((0.0, 1.0, {}), (-1.55, 2.4, {"skin": "tan", "belly": 0.7}), (-3.0, 3.6, {"scale": 0.96}))):
        P = Person(f"T{i}", "thief", fingers=0.8, **kw)
        v = 0.052
        P.mocap("104_19", 1, N + 2, start=st, face=90, at=(x0 + dx - 1.6, -3.4 - 0.15 * i), inplace=True, look=lambda f, dx=dx: ((x0 + dx + v * f + 3, -4.4 if i else -8, 1.4), 0.4))
        anim(P.ob, "location", lambda f, P=P, dx=dx, i=i: (x0 + dx - 1.6 + v * f, -3.4 - 0.15 * i, P.ob.location.z))
        b = cash_bag((0, 0, 0), 0.95, None, 3 + i)
        P.grip(b, "R", (0.02, 0.10, 0.0), (0, 0, 0))
        b.rotation_euler = (0, 0, 0)
        b["fix"] = 1
    for q, (dx, dz, f0) in enumerate(((0.45, 1.05, 60), (-0.55, 0.75, 66), (0.1, 1.45, 72), (0.7, 0.4, 84), (-0.3, 0.3, 98))):
        sparkle((X["dia"] + dx, -0.75, HT["dia"] + dz), 0.34, f0, 16)
    track("top", S["lad"]["dia"][1], (0, 0, 1.9))
    cam([(1, (X["cash"] + 0.4, -12.5, 2.4), (X["cash"] + 1.4, 0, 2.35)), (N, (X["cash"] + 2.6, -11.0, 3.2), (X["cash"] + 3.6, 0, 3.05))], 32, "s")


def aw_perf(N):
    sc = reset(N)
    world((0.20, 0.24, 0.42), (1.00, 0.56, 0.30), 0.50, (0.75, 0.62, 0.72), 1.0)
    S["look_vig"], S["look_bloom"], S["look_exp"] = 0.5, 0.45, 1.08
    light("SUN", (0, 0, 10), 2.6, 0.03, (1.0, 0.60, 0.34)).rotation_euler = (math.radians(80), 0, math.radians(150))
    gr = _mat("DuskG", lambda: noise_mat("DuskG", (0.16, 0.17, 0.10), (0.27, 0.25, 0.14), 0.6, 0.95, 0.1, 0.6, 9, dist=0.05))
    box((160, 420, 0.1), (0, 150, -0.12), gr, 0)
    rd = _mat("Asph", lambda: noise_mat("Asph", (0.13, 0.13, 0.145), (0.18, 0.18, 0.19), 5, 0.75, 0.25, 0.4, 70, dist=0.01))
    box((8.4, 420, 0.1), (0, 150, -0.06), rd, 0)
    ln = M("Line", (0.93, 0.92, 0.86), 0.8)
    v = 0.92
    mv = empty((0, 0, 0), "Mv")
    for sx in (-3.85, 3.85):
        box((0.14, 420, 0.012), (sx, 150, -0.004), ln, 0)
    for q in range(-3, 34):
        box((0.14, 3.0, 0.012), (0, q * 7.0, -0.004), ln, 0, parent=mv)
    rnd = random.Random(3)
    for q in range(-2, 16):
        y = q * 14.0
        for sx in (-1, 1):
            cyl(0.05, 1.0, (sx * 4.5, y, 0.5), M("White", (0.92, 0.92, 0.93), 0.35, 0.5, coat=0.8), parent=mv, n=12)
            pine((sx * rnd.uniform(15, 24), y + rnd.uniform(-5, 5), -0.4), rnd.uniform(0.7, 1.15), q * 2 + (sx > 0) + 40, mv)
            if q % 3 == 0:
                pine((sx * rnd.uniform(26, 40), y + rnd.uniform(-5, 5), -0.4), rnd.uniform(0.8, 1.2), q * 2 + (sx > 0) + 90, mv)
    anim(mv, "location", lambda f: (0, (v * f), 0))
    # the car drives towards the camera, the world slides back
    c = car((1.9, 0, 0), 0, 1.0, (0.10, 0.13, 0.20))
    spin_wheels(c, lambda f: v * f)
    anim(c, "location", lambda f: (1.9, 0.0, 0.012 * math.sin(f * 1.1)))
    for sx in (-0.58, 0.58):
        L_ = light("SPOT", (1.9 + sx, -2.25, 0.66), 380, 0.05, (1.0, 0.93, 0.80), (1.9 + sx * 0.5, -16, 0.0), 40, 0.5)
    sphere(13, (-36, 250, 14), EM("SunD", (1.0, 0.78, 0.45), 4.0), None, 40)
    cam([(1, (-0.6, -7.8, 1.15), (1.6, 0, 0.95)), (N, (-1.7, -6.4, 1.05), (1.5, 0, 0.92))], 33, "s")


def _forest(N, seed=1, moon=1.0):
    sc = reset(N)
    world((0.020, 0.030, 0.060), (0.045, 0.065, 0.11), 0.35 * moon, (0.45, 0.60, 1.0), 1.0)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"], S["look_exp"] = 0.5, 0.45, 0.85, 1.55
    light("SUN", (0, 0, 10), 0.95 * moon, 0.05, (0.55, 0.68, 1.0)).rotation_euler = (math.radians(48), 0, math.radians(-150))
    gr = _mat("ForG", lambda: noise_mat("ForG", (0.10, 0.085, 0.05), (0.20, 0.17, 0.09), 2.2, 0.95, 0.1, 1.0, 14, dist=0.05))
    box((120, 120, 0.1), (0, 30, -0.05), gr, 0)
    rnd = random.Random(seed)
    k = 0
    for q in range(60):
        x, y = rnd.uniform(-22, 22), rnd.uniform(3.5, 34)
        if abs(x - 0.25 * y + 1.0) < 2.8 and y < 26:
            continue
        pine((x, y, -0.1), rnd.uniform(0.75, 1.25), q + seed)
        k += 1
    for q in range(70):                                            # ferns and leaves
        x, y = rnd.uniform(-7, 7), rnd.uniform(-1.6, 7)
        s = rnd.uniform(0.03, 0.07)
        sphere(s, (x, y, 0.004), M("Leaf%d" % (q % 3), ((0.35, 0.20, 0.07), (0.28, 0.24, 0.08), (0.42, 0.28, 0.10))[q % 3], 0.9, 0.1), None, 8, 1, 1.5, 0.12, rot=(rnd.uniform(-15, 15), rnd.uniform(-15, 15), rnd.uniform(0, 180)))


def aw_forest(N):
    _forest(N, 2)
    c = car((-1.9, 4.6, 0), 118, 1.0, (0.10, 0.13, 0.20))
    yaw = math.radians(118)
    fx = lambda a, b: (-1.9 + a * math.cos(yaw) - b * math.sin(yaw), 4.6 + a * math.sin(yaw) + b * math.cos(yaw))  # noqa: E731
    for sx in (-0.58, 0.58):
        p, q = fx(sx, -2.3), fx(sx * 0.6, -12)
        light("SPOT", (*p, 0.66), 900, 0.05, (1.0, 0.92, 0.76), (*q, 0.0), 46, 0.5)
        beam((*p, 0.66), (*fx(sx * 0.9, -7.5), 0.45), 0.09, 1.1, (1.0, 0.92, 0.76), 0.10, "HB%d" % int(sx * 10))
    light("POINT", (*fx(0, 2.6), 0.8), 16, 0.2, (1.0, 0.08, 0.05))
    puffs(14, (-9, 9, 4.5, 11), 0.5, 1.5, (0.16, 0.20, 0.30), 5, None, 0.4, "puff", 0.22)
    P = Person("T", "thief", fingers=0.75, top=("long", (0.16, 0.17, 0.20)))
    px, py = 0.55, 2.15
    f0 = 68                                                        # "dumped"

    def swing(f):
        """hand height / forward position while swinging the bag"""
        if f < f0 - 18:
            t = 0
        elif f < f0 - 7:
            t = -ease((f - f0 + 18) / 11, "s")
        elif f < f0 + 2:
            t = -1 + 2.3 * ease((f - f0 + 7) / 9, "s")
        else:
            t = 1.3 - 0.9 * ease((f - f0 - 2) / 18, "s")
        return t

    def hand(f):
        t = swing(f)
        return Vector((px + 0.10 + 0.55 * t, py - 0.42 - 0.12 * abs(t), 0.98 + 0.34 * max(0, t) + 0.05 * max(0, -t)))
    P.mocap("77_02", 1, N + 2, start=4.0, face=20, at=(px, py), inplace=True, look=lambda f: (((-1.5, -3, 1.4) if (f // 26) % 2 else (3.0, -1, 1.4)) if f < f0 - 20 else (2.3, -0.5, 0.6), 0.85),
            ik={"R": lambda f: (tuple(hand(f) + Vector((-0.07, 0, 0.02))), 1 - ease((f - f0 - 12) / 14, "s"), (0.3, -0.7, -0.6), (0.8, 0.2, -0.2)), "L": lambda f: (tuple(hand(f) + Vector((0.09, -0.02, 0))), 1 - ease((f - f0 - 12) / 14, "s"), (-0.1, -0.7, -0.6), (-0.8, 0.2, -0.2))})
    b = bag((0, 0, 0), 1.25, seed=2)
    rel = f0 + 1
    p0 = hand(rel) + Vector((0.05, -0.08, -0.74))
    v0 = Vector((2.35, -2.5, 1.9))

    def bl(f):
        if f <= rel:
            h = hand(f)
            return tuple(h + Vector((0.05 + 0.10 * swing(f), -0.08, -0.74)))
        t = (f - rel) / 24
        q = p0 + v0 * t - Vector((0, 0, 4.9 * t * t))
        if q.z < 0.02:
            t1 = (v0.z + math.sqrt(v0.z ** 2 + 2 * 9.8 * (p0.z - 0.02))) / 9.8
            q = p0 + v0 * t1
            u = min(1, (t - t1) / 0.35)
            return (q.x + 0.22 * ease(u, "out"), q.y - 0.24 * ease(u, "out"), 0.02 + 0.07 * math.sin(math.pi * u))
        return tuple(q)
    anim(b, "location", bl)
    anim(b, "rotation_euler", lambda f: (0.9 * ease((f - rel) / 16, "s"), 0.25 * swing(min(f, rel)) - 0.4 * ease((f - rel) / 16, "s"), 0.4))
    b2 = bag((px - 0.72, py - 0.15, 0), 1.15, seed=4)
    # moonlit rim and a soft fill for the figure
    light("AREA", (3.2, -1.2, 2.6), 120, 1.4, (0.62, 0.74, 1.0), (px, py, 1.1))
    track("bag", b, (0, 0, 0.9))
    cam([(1, (1.0, -5.4, 1.35), (0.2, 3, 1.25)), (N, (1.5, -4.7, 1.15), (0.75, 3, 1.08))], 30, "s")


def aw_bag(N):
    _forest(N, 5, 0.7)
    b = bag((0.0, 0.62, 0.05), 2.0, seed=3, tie=False)
    b.rotation_euler = (math.radians(76), 0, math.radians(12))
    b.location = (0.10, 0.85, 0.42)
    rnd = random.Random(4)
    sandwich((-0.62, -0.42, 0.03), -110, 1.7)
    for q in range(9):                                             # torn envelopes and receipts
        x, y = rnd.uniform(-0.75, 0.9), rnd.uniform(-0.45, 0.35)
        card(0.34, 0.20, M("Env%d" % (q % 3), ((0.93, 0.91, 0.84), (0.80, 0.68, 0.48), (0.90, 0.90, 0.92))[q % 3], 0.85, 0.1), (x, y, 0.025 + 0.012 * q), (rnd.uniform(-9, 9), rnd.uniform(-9, 9), rnd.uniform(0, 180)))
    box((0.36, 0.21, 0.055), (0.50, -0.42, 0.05), M("Dark", (0.06, 0.06, 0.07), 0.6), 0.012, (0, 0, -18))    # video tape
    box((0.22, 0.10, 0.004), (0.50, -0.42, 0.080), M("PhW", (0.93, 0.92, 0.88), 0.7), 0, (0, 0, -18))
    for sx in (-0.085, 0.085):
        cyl(0.035, 0.004, (0.50 + sx, -0.42 - sx * 0.32, 0.081), M("CamW", (0.86, 0.87, 0.88), 0.35), n=20)
    for q in range(7):
        diamond((rnd.uniform(-0.3, 0.75), rnd.uniform(-0.55, 0.15), 0.07), 0.035, (40, 0, rnd.uniform(0, 360)), None, q)
    for q, (x, y, rz) in enumerate(((-0.98, -0.30, 14), (0.02, -0.72, 0), (0.88, -0.30, -16))):
        t = tag_yellow(str(q + 1), (x, y, 0.0), 1.7, rz)
        pop(t, 31 + 4 * q, 8, 1.7)
    # torch light slides on to the find
    L_ = light("SPOT", (-1.0, -3.2, 2.1), 480, 0.06, (1.0, 0.95, 0.84), (0, 0, 0), 27, 0.35)
    for f in range(1, N + 3):
        t = ease((f - 1) / 15, "s")
        aim(L_, (-2.6 + 2.7 * t + 0.05 * math.sin(f / 5), 0.5 - 0.5 * t, 0.05))
        L_.keyframe_insert("rotation_euler", frame=f)
    cam([(1, (0.55, -2.9, 1.75), (0.02, 0.0, 0.22)), (N, (0.25, -2.55, 1.55), (0.02, -0.05, 0.20))], 36, "s")


def aw_dna(N):
    _studio(N, (0, 0, 0.35), 460, 190)
    lathe([(0.0, 0.0), (0.62, 0.0), (0.92, 0.07), (0.94, 0.085), (0.90, 0.09), (0.60, 0.03), (0.0, 0.03)], (0, 0, 0), M("PlateW", (0.86, 0.87, 0.88), 0.2, 0.5, coat=0.8), n=80, cap=False)
    s = sandwich((0, 0, 0.04), -112, 4.2)
    t = tag_yellow("7", (0.92, 0.92, 0), 2.6, -14)                       # behind the plate, not through its rim
    pop(t, 6, 9, 2.6)
    f0 = 64
    e = empty((0, 0.10, 0.55), "Dn")
    d = dna((0, 0, 0), 2.0, 0.26, 2.0, e, em=1.6)
    anim(e, "rotation_euler", lambda f: (0, 0, f * 0.055))
    anim(e, "scale", lambda f: (max(1e-3, ease((f - f0) / 12, "s")),) * 2 + (max(1e-3, ease((f - f0) / 22, "s")),), f0 - 2, f0 + 24)
    show(e, f0) if False else None
    for c in d.children:
        show(c, f0)
    gl = light("POINT", (0, -0.4, 1.5), 0, 0.3, (0.45, 0.65, 1.0))
    anim(gl.data, "energy", lambda f: 70 * ease((f - f0) / 16, "s"))
    track("dna", (0.55, 0.1, 2.0))
    track("sand", (0, 0, 0.6))
    cam([(1, (0.7, -2.6, 1.15), (0, 0, 0.28)), (56, (0.35, -2.5, 1.15), (0, 0, 0.32)), (84, (0.1, -4.2, 1.75), (0, 0, 1.12)), (N, (-0.1, -4.3, 1.75), (0, 0, 1.15))], 36, "s")


def aw_ten(N):
    dark(N, 0.14, (0.7, 0.8, 1.0), 0.55, 0.35, 1.15)
    c = cell(3.0, 3.2, 2.8, None, 0.0)
    light("AREA", (0, 1.6, 2.7), 60, 1.2, (0.85, 0.93, 1.0), (0, 1.4, 0))
    light("SPOT", (-1.0, -4.2, 2.6), 900, 0.3, (1.0, 0.95, 0.86), (0, 0.4, 1.3), 34, 0.7)
    P = Person("Leo", "suit", skin="tan", hair="darkgrey", hair_style="receding", fingers=0.65)
    P.mocap("77_02", 1, N + 2, start=11.0, face=0, at=(0.0, 0.42), look=lambda f: ((0.3, -5, 1.35), 0.8),
            ik={"R": lambda f: ((-0.215, 0.10, 1.30), 1.0, (0, -0.5, 0.85), (0.6, -0.8, 0)), "L": lambda f: ((0.215, 0.10, 1.30), 1.0, (0, -0.5, 0.85), (-0.6, -0.8, 0))})
    P.blink([20, 40])
    # empty cushion on a pedestal next door
    X0 = 7.6
    box((9, 0.3, 4), (X0 + 0.6, 2.4, 2.0), DARKC(), 0)
    pedestal((X0, 0.4, 0), 0.95, 1.05, None, M("PedB", (0.10, 0.10, 0.11), 0.3, coat=0.5))
    e = empty((X0, 0.4, 0.95), "Cu")
    cushion((0, 0, 0), 0.62, e)
    L_ = light("SPOT", (X0, -0.4, 4.6), 900, 0.10, (1.0, 0.97, 0.90), (X0, 0.4, 1.2), 24, 0.4)
    beam((X0, 0.0, 4.6), (X0, 0.4, 0.9), 0.08, 0.95, (1.0, 0.97, 0.90), 0.10, "BmP")
    f0 = 73
    rnd = random.Random(3)
    for q in range(7):
        a = 2 * math.pi * q / 6
        p = (X0 + (0.24 * math.cos(a) if q else 0), 0.4 + (0.20 * math.sin(a) if q else 0) - 0.02, 1.32 + (0.03 if q else 0.08))
        o = diamond(p, 0.17 if q == 0 else 0.10, (20, 0, 50 * q), None, q)
        g0 = f0 + int(2.0 * q)
        anim(o, "scale", lambda f, g0=g0: (max(1e-3, 1 - ease((f - g0) / 7, "in")),) * 3, g0 - 1, g0 + 8)
        show(o, None, g0 + 8)
        sparkle((p[0], p[1] - 0.16, p[2]), 0.26, g0 + 1, 13)
    track("bars", (0, 0, 2.3))
    track("ped", (X0, 0.4, 2.1))
    cam([(1, (0.5, -4.3, 1.5), (0.05, 0.4, 1.32)), (46, (0.8, -4.0, 1.5), (0.15, 0.4, 1.35)), (70, (X0 - 0.7, -3.6, 1.75), (X0 - 0.05, 0.4, 1.35)), (N, (X0 - 0.3, -3.1, 1.75), (X0, 0.4, 1.33))], 33, "io")


SCENES = {"aw_layers": aw_layers, "aw_dial": aw_dial, "aw_key": aw_key, "aw_sens": aw_sens, "aw_leo": aw_leo, "aw_office": aw_office, "aw_val": aw_val, "aw_past": aw_past,
          "aw_dia": aw_dia, "aw_perf": aw_perf, "aw_forest": aw_forest, "aw_bag": aw_bag, "aw_dna": aw_dna, "aw_ten": aw_ten}
