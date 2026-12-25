"""Piltdown Man: a gravel pit in Sussex, a skull and a jaw, and the teeth under the magnifying glass."""
from k5 import *
from k5 import _mat

BONE = ((0.46, 0.29, 0.15), (0.70, 0.50, 0.30))


def bone(name="BoneB", c=BONE):
    return _mat(name, lambda: noise_mat(name, c[0], c[1], 2.6, 0.62, 0.3, 0.35, 22, detail=9, dist=0.02))


def skull5(loc=(0, 0, 0), s=1.0, parent=None, upper=True):
    """human skull without the lower jaw, face towards -y, about 2 high at s=1 (star-shaped, carved)"""
    e = root(loc, 0, s, parent, "Skull")
    nu, nv = 220, 150
    E = [((0, 0.16, 0.16), (0.80, 1.04, 0.86)), ((0, -0.36, 0.20), (0.66, 0.60, 0.62)), ((0, -0.62, -0.36), (0.42, 0.36, 0.40)), ((0, -0.30, -0.42), (0.46, 0.60, 0.26)), ((0, 0.42, -0.30), (0.52, 0.56, 0.36))]
    for sx in (-1, 1):
        E += [((sx * 0.27, -0.80, 0.10), (0.27, 0.16, 0.10)), ((sx * 0.50, -0.58, -0.24), (0.24, 0.26, 0.16)), ((sx * 0.68, -0.18, -0.24), (0.12, 0.44, 0.07)), ((sx * 0.58, 0.30, -0.50), (0.14, 0.20, 0.20))]
    D_ = [((sx * 0.30, -1.00, -0.10), (0.215, 0.36, 0.185)) for sx in (-1, 1)] + [((0, -1.08, -0.36), (0.115, 0.30, 0.17))] + [((sx * 0.98, -0.46, 0.04), (0.24, 0.34, 0.34)) for sx in (-1, 1)]
    R_ = np.zeros((nv + 1, nu))
    T = np.linspace(0, math.pi, nv + 1)[:, None]
    P = np.linspace(0, 2 * math.pi, nu, endpoint=False)[None]
    d = np.stack([np.sin(T) * np.cos(P), np.sin(T) * np.sin(P), np.cos(T) * np.ones_like(P)], -1)

    def hit(c, r):
        c, r = np.array(c) / 1.0, np.array(r)
        a = ((d / r) ** 2).sum(-1)
        b = -2 * (d * c / r ** 2).sum(-1)
        q = ((c / r) ** 2).sum() - 1
        h = b * b - 4 * a * q
        ok = h > 0
        h = np.sqrt(np.maximum(h, 0))
        return ok, (-b - h) / (2 * a), (-b + h) / (2 * a)
    acc = np.zeros_like(R_)
    p = 14
    for c, r in E:
        ok, t0, t1 = hit(c, r)
        acc += np.where(ok & (t1 > 0), np.maximum(t1, 0) ** p, 0)
    R_ = acc ** (1 / p)
    import cv2
    R_ = np.concatenate([R_[:, -12:], R_, R_[:, :12]], 1)
    R_ = cv2.GaussianBlur(R_, (0, 0), 2.6)[:, 12:-12]
    for c, r in D_:
        ok, t0, t1 = hit(c, r)
        t0 = np.maximum(t0, 0.45)
        R_ = np.where(ok & (t0 < R_), t0, R_)
    R_ = np.concatenate([R_[:, -12:], R_, R_[:, :12]], 1)
    R_ = cv2.GaussianBlur(R_, (0, 0), 0.9)[:, 12:-12]
    V = (d * R_[..., None]).reshape(-1, 3)
    F = [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)]
    mesh("SkullM", V, F, bone(), parent=e)
    dk = M("SkD", (0.075, 0.045, 0.03), 0.95)
    for sx in (-1, 1):
        sphere(0.19, (sx * 0.29, -0.70, -0.10), dk, e, 24, 1, 0.6, 0.9)
    sphere(0.10, (0, -0.76, -0.36), dk, e, 20, 1, 0.6, 1.5)
    if upper:
        teeth(e, 0.33, -0.56, -0.60, -1, 0.13, 12)
    return e


def teeth(e, rx, yc, z, up, h, n, m=None, flat=False, canine=0.0, wear=0):
    m = m or M("ToothB", (0.88, 0.80, 0.62), 0.35, coat=0.3)
    out = []
    for k in range(n):
        a = math.pi * (k + 0.5) / n
        w = 0.075 if 3 <= k < n - 3 else 0.105
        hh = h * (1 + canine * (k in (n // 2 - 3, n // 2 + 2)))
        x, y = -rx * math.cos(a), yc - 0.36 * math.sin(a)
        o = box((w, 0.085 if w < 0.1 else 0.12, hh), (x, y, z + up * hh * 0.5), m, 0.022, (0, 0, math.degrees(math.atan2(-0.36 * math.cos(a), rx * math.sin(a)))), e, "Tth")
        out.append(o)
    return out


def jaw5(loc=(0, 0, 0), s=1.0, parent=None, canine=0.7, m=None, hs=0.15):
    """heavy ape jaw, same scale as skull5"""
    e = root(loc, 0, s, parent, "Jaw")
    m = m or bone("BoneJ", ((0.30, 0.17, 0.08), (0.50, 0.33, 0.18)))
    P = []
    for sx in (-1, 1):
        q = [(sx * 0.60, 0.16, -0.30), (sx * 0.58, 0.14, -0.62), (sx * 0.53, -0.04, -1.00), (sx * 0.45, -0.40, -1.06), (sx * 0.30, -0.80, -1.08), (sx * 0.0, -0.98, -1.08)]
        P.append(q)
    c = crv(P[0] + P[1][-2::-1], 7)
    n = len(c)
    rs = [0.115 + 0.055 * math.sin(math.pi * i / (n - 1)) for i in range(n)]
    o = tube(c, 0.14, m, e, 18, rs=rs)
    for sx in (-1, 1):                                                       # broad branch and the joint
        box((0.12, 0.42, 0.62), (sx * 0.575, 0.02, -0.66), m, 0.055, (8, 0, 0), e, seg=5)
        sphere(0.13, (sx * 0.60, 0.16, -0.28), m, e, 20, 1.2, 0.8, 0.8)
    T_ = teeth(e, 0.42, -0.50, -0.93, 1, hs, 12, None, False, canine)
    return e, T_


def bodyless(N):
    """dark studio with a warm key"""
    studio(N, (0.055, 0.050, 0.060), None, True, 0.4)


@sc("k1")
def k1(N):
    """1912: a gravel pit in Sussex; the lawyer digs, stops and lifts a brown piece of skull"""
    f1, f2 = fr("digs") - 8, fr("pieces")
    day(N, (50, 0, -42), 2.5, (0.42, 0.62, 0.86), (0.92, 0.94, 0.92), 0.62)
    gr = _mat("PitG", lambda: noise_mat("PitG", (0.44, 0.31, 0.17), (0.68, 0.52, 0.32), 2.0, 0.95, 0.1, 1.0, 9, detail=10))
    nx, ny = 300, 230                                                        # pit: a hollow with a rim of grass
    V, F = [], []
    from kit3 import noise1
    for j in range(ny):
        for i in range(nx):
            x, y = -16 + 32 * i / (nx - 1), -6 + 26 * j / (ny - 1)
            q = math.hypot(x / 1.25, (y - 1.0) * 0.95)
            h = 2.3 * ease(min(1, max(0, (q - 3.2) / 2.2)), "s") + 0.10 * noise1(x * 1.1, 3) * noise1(y * 1.3, 5) + 0.12 * noise1(x * 0.7 + y * 0.4, 9)
            if y < 0.5:
                h *= max(0, 1 - (0.5 - y) / 1.5)
            V.append((x, y, h))
    F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
    o = mesh("Pit", V, F, gr)
    o.data.materials.append(noise_mat("PitGr", (0.22, 0.42, 0.14), (0.40, 0.58, 0.22), 1.6, 0.95, 0.1, 0.9, 18))
    for p in o.data.polygons:
        if sum(o.data.vertices[v].co.z for v in p.vertices) / 4 > 2.05:
            p.material_index = 1
    town.hill([-70, -40, -10, 20, 45, 70], [7, 10, 6, 8, 11, 7], 60, noise_mat("SusH", (0.24, 0.42, 0.18), (0.40, 0.56, 0.26), 0.2, detail=8), seed=4)
    wd = noise_mat("Bark5", (0.26, 0.18, 0.11), (0.40, 0.29, 0.19), 5)
    gm = _mat("Leaf5", lambda: noise_mat("Leaf5", (0.20, 0.40, 0.12), (0.42, 0.62, 0.22), 2.4, 0.9, 0.1, 1.0, 6, dist=0.2))
    for k, (x, y, s) in enumerate(((-7, 10, 1.5), (-3, 13, 1.7), (2.5, 12, 1.4), (7, 10.5, 1.8), (10, 13, 1.5))):
        n0 = set(bpy.data.objects)
        blob_tree(x, y, s, gm, wd, k)
        for q in set(bpy.data.objects) - n0:
            q.location.z += 2.0
    clouds5(6, 110, 30, 180, 4, 24, 0.9)
    r = random.Random(2)
    for k in range(46):
        rock((r.uniform(-4, 4), r.uniform(-0.6, 5), r.uniform(0.0, 0.05)), r.uniform(0.05, 0.18), k, None, _mat("Peb", lambda: noise_mat("Peb", (0.50, 0.42, 0.32), (0.76, 0.68, 0.55), 5)))
    from pr import shovel as sh
    lathe([(1.15, -0.1), (0.95, 0.12), (0.62, 0.42), (0.28, 0.68), (0.0, 0.76)], (2.5, 2.6, 0), gr, (0, 0, 0), None, 40, sy=0.85)
    sign5("PILTDOWN", (-2.4, 2.3, 0.0), 12, 1.3, 0.42, (0.90, 0.86, 0.74), (0.14, 0.12, 0.10), 0.24, 1.1)
    P = suit("Dawson", (0.34, 0.27, 0.18), dict(nose=0.7, cheeks=0.6, smile=0.6), "bowler", (0.16, 0.12, 0.09), texd="suit_tweed", hair=(0.24, 0.16, 0.09), beard="moustache", glasses=True)
    dig = ((0.10, 0.44, 0.86), 1.0, (-0.6, 0.6, -0.5), (0.0, 0.2, -1.0))
    dig2 = ((0.16, 0.40, 1.16), 1.0, (-0.6, 0.6, -0.5), (0.0, 0.2, 1.0))
    show_ = ((0.24, 0.48, 1.24), 1.0, (-0.3, 0.6, 0.6), (-0.2, -0.3, 1.0))
    lk = lambda f: (lerp((0.1, -1.4, 0.1), (-0.35, -1.2, 1.28), S2(f, f2 - 6, f2 + 6)), 0.95)  # noqa: E731
    act(P, N, (0, 1.0), 6, [(1, dig2), (f2 - 14, "waist"), (f2 + 4, show_)], [(1, dig), (f2 - 14, "down"), (f2 + 4, "waist")], look=lk, start=4)
    e = empty((0, 0, 0), "Shv")
    s = sh((0, 0, 0), (0, 0, 0), 1.0, e)
    swing = lambda f: math.sin(f * 0.22)  # noqa: E731
    anim(e, "location", lambda f: (-0.05, 0.42 + 0.05 * swing(f), 0.02 + 0.10 * max(0, swing(f))), 1, None)
    anim(e, "rotation_euler", lambda f: (math.radians(-16 + 9 * swing(f)), math.radians(8), 0), 1, None)
    show(e, None, f2 - 12)
    for o in e.children_recursive:
        show(o, None, f2 - 12)
    q = empty((0, 0, 0), "Frag")                                             # bowl-shaped piece of a brown skull
    V, F, n = [], [], 26
    rr = random.Random(5)
    ed = [rr.uniform(0.72, 1.1) for _ in range(n)]
    for i in range(7):
        for j in range(n):
            t = 1.02 * i / 6 * ed[j]
            a = 2 * math.pi * j / n
            V.append((0.13 * math.sin(t) * math.cos(a), 0.13 * math.sin(t) * math.sin(a), 0.13 * math.cos(t) - 0.09))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(6) for j in range(n)]
    mesh("Fr", V, F, bone("BoneF", ((0.34, 0.19, 0.09), (0.58, 0.38, 0.20))), parent=q, solid=0.014)
    held(q, "R", (0, 1.0), 6, [(1, "waist"), (f2 + 4, show_)], (0.02, -0.03, 0.10), lambda f: (70, 0, 20 + 14 * math.sin(f * 0.06)))
    show(q, f2 - 6)
    cam([(1, (1.7, -4.6, 1.8), (-0.4, 2, 1.45)), (f2 - 4, (0.9, -3.0, 1.65), (0.0, 1.5, 1.25)), (N, (0.25, -1.25, 1.62), (-0.04, 1.0, 1.45))], 28, "s")


@sc("k2")
def k2(N):
    """a human skull from above, an ape's jaw from below: click"""
    f1, f2 = fr("jaw") - 5, fr("ape") + 5
    bodyless(N)
    light("AREA", (-3.0, -3.4, 4.2), 420, 2.0, (1.0, 0.88, 0.70), (0, 0, 1.5))
    light("AREA", (3.4, 1.6, 3.0), 260, 1.4, (0.60, 0.76, 1.0), (0, 0, 1.6))
    e = empty((0, 0, 0), "All")
    s = skull5((0, 0, 0), 0.72, e)
    j, _ = jaw5((0, 0, 0), 0.72, e)
    z = lambda f: 1.92 + 0.02 * math.sin(f * 0.12)  # noqa: E731
    c = lambda f: ease(min(1, max(0, (f - f2) / 5)), "in") if f < f2 + 5 else 1.0  # noqa: E731
    anim(s, "location", lambda f: (0, 0, z(f) + 0.55 * (1 - ease(min(1, f / 10), "out")) - 0.10 * c(f)), 1, None)
    anim(j, "location", lambda f: (0, 0, z(f) - 0.10 - 0.42 * (1 - c(f)) - 1.6 * (1 - ease(min(1, max(0, (f - f1) / 10)), "out"))), 1, None)
    anim(e, "rotation_euler", lambda f: (0, 0, math.radians(34 - 44 * f / N)), 1, None)
    show(j, f1)
    for o in j.children:
        show(o, f1)
    w = M("LblW", (0.95, 0.93, 0.88), 0.5)
    t1 = text("HUMAN", (1.55, 0.2, 2.08), 0.36, w, (90, 0, 0), ext=0.02)
    pop(t1, fr("human"), 7)
    t2 = text("APE", (-1.42, 0.2, 1.05), 0.36, w, (90, 0, 0), ext=0.02)
    pop(t2, fr("ape"), 7)
    for p, q, f0 in (((1.02, 0.1, 2.16), (0.70, -0.1, 2.12), fr("human")), ((-1.02, 0.1, 1.17), (-0.52, -0.3, 1.20), fr("ape"))):
        o = tube([p, q], 0.014, w, None, 8)
        show(o, f0 + 3)
    burst((0, -0.3, 1.45), f2 + 5, 10, 0.9, 0.16, 12, None, 3, 0.2, alpha=0.5)
    cam([(1, (0.5, -4.8, 1.9), (0.05, 0, 1.70)), (N, (0.0, -3.9, 1.75), (0.02, 0, 1.62))], 33, "s")
    shake(f2 + 5, 10, 0.03)


def lab53(N, dy=0.1):
    inside(N, 0.42, (0.92, 0.96, 1.0))
    room(6.4, 6, 3.4, M("WallL5", (0.46, 0.56, 0.56), 0.85, 0.1), checker("LabF", (0.80, 0.80, 0.76), (0.30, 0.34, 0.34), 0.5, 0.25, 0), None, None, -3.2)
    light("AREA", (-1.8, -2.2, 3.0), 120, 1.3, (0.92, 0.97, 1.0), (0, 0.4, 0.9))
    light("AREA", (2.2, -0.6, 2.2), 45, 1.0, (1.0, 0.86, 0.62), (0, 0.4, 0.9))
    desk((0, dy, 0), 0, 2.2, 0.95, 0.80)
    wd = wood("ShW", (0.30, 0.18, 0.10), (0.46, 0.30, 0.18), 0.6, 0.1)
    for z in (1.55, 2.05, 2.55):
        box((3.6, 0.32, 0.04), (0, 2.62, z), wd, 0.004)
        r = random.Random(int(z * 10))
        for k in range(12):
            x = -1.6 + 0.29 * k
            h = r.uniform(0.16, 0.32)
            c = ((0.72, 0.84, 0.80), (0.80, 0.62, 0.36), (0.52, 0.66, 0.40))[r.randrange(3)]
            lathe([(0.0, 0), (0.075, 0), (0.08, 0.02), (0.08, h * 0.8), (0.055, h * 0.9), (0.055, h), (0, h)], (x, 2.60, z + 0.02), M(f"Jar{c}", c, 0.10, 0.6, coat=0.8), (0, 0, 0), None, 24)


@sc("k7")
def k7(N):
    """1953: a lamp, a magnifying glass, a man in a white coat bends over the jaw"""
    lab53(N)
    f1 = fr("close") - 8
    s = skull5((0.52, 0.22, 1.045), 0.155)
    s.rotation_euler.z = math.radians(-34)
    j, _ = jaw5((-0.02, 0.27, 0.99), 0.155)
    j.rotation_euler = (math.radians(4), 0, math.radians(8))
    P = suit("Sci", (0.92, 0.93, 0.94), dict(nose=0.9, cheeks=-0.1, long=0.3, brow=0.5), texd="suit_lab", hair=(0.36, 0.33, 0.30), hair_style="receding", glasses=True)
    lens = [(1, ((0.02, 0.42, 1.36), 1.0, (-0.4, 0.6, -0.5), (-0.6, 0.2, 0.0))), (f1 + 6, ((0.02, 0.50, 1.20), 1.0, (-0.4, 0.6, -0.5), (-0.6, 0.2, 0.0)))]
    act(P, N, (-0.02, 0.86), 0, lens, [(1, "table")], look=lambda f: ((0.0, 0.2, 0.92), 1.0), start=4)
    e = empty((0, 0, 0), "Mag")
    tube([(0.155 * math.cos(a), 0, 0.155 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 33)[:-1]], 0.014, G(), e, 8, closed=True)
    gl = _mat("LensG", lambda: _lens())
    cyl(0.150, 0.006, (0, 0, 0), gl, (90, 0, 0), e, 40)
    tube([(0, 0, 0.155), (0, 0, 0.36)], 0.018, wood("HndW", (0.16, 0.08, 0.05), (0.28, 0.15, 0.09), 0.3, 0.5), e, 10)
    held(e, "R", (-0.02, 0.86), 0, lens, (0.0, -0.31, -0.17), (-58, 0, 0))
    lp = root((-0.72, 0.24, 0.80), 24)
    cyl(0.10, 0.025, (0, 0, 0.012), M("LmpG", (0.10, 0.26, 0.20), 0.3, coat=0.6), parent=lp, n=32)
    tube(crv([(0, 0, 0.02), (0.0, 0, 0.32), (0.10, -0.02, 0.48), (0.22, -0.06, 0.46)], 6), 0.012, G(), lp, 8)
    lathe([(0.03, 0.06), (0.05, 0.05), (0.13, -0.06), (0.135, -0.065), (0.12, -0.06), (0.04, 0.03)], (0.24, -0.065, 0.42), M("LmpG", (0.10, 0.26, 0.20), 0.3, coat=0.6), (0, 0, 0), lp, 32)
    light("SPOT", (-0.42, 0.16, 1.22), 18, 0.08, (1.0, 0.84, 0.56), (0.02, 0.0, 0.80), 80, 0.7)
    sign5("1953", (0.80, -0.22, 0.80), -8, 0.34, 0.15, (0.93, 0.90, 0.80), (0.12, 0.10, 0.09), 0.10, 0)
    cam([(1, (0.9, -2.6, 1.75), (0.05, 0.5, 1.22)), (f1, (0.6, -1.9, 1.60), (0.05, 0.4, 1.12)), (N, (0.10, -0.62, 1.46), (0.0, 0.15, 0.95))], 30, "s")


def _lens():
    m = bpy.data.materials.new("LensG")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o, mx, tr, gl = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "BsdfGlossy"))
    tr.inputs[0].default_value = (0.86, 0.95, 1.0, 1)
    gl.inputs["Roughness"].default_value = 0.05
    mx.inputs[0].default_value = 0.10
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(gl.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs[0])
    return m


@sc("k8")
def k8(N):
    """macro: a steel file goes to and fro over the flat teeth"""
    lab53(N, -0.40)
    light("SPOT", (-1.0, -1.6, 2.4), 60, 0.2, (1.0, 0.88, 0.66), (0, 0, 1.0), 40, 0.7)
    j, T_ = jaw5((0, 0, 1.30), 0.42, None, 0.0, None, 0.16)
    j.rotation_euler = (math.radians(10), 0, math.radians(14))
    fl = empty((0, 0, 0), "File")
    st = noise_mat("FileS", (0.46, 0.47, 0.49), (0.60, 0.61, 0.64), 60, 0.40, 0.6, 0.5, 260, metal=0.8)
    box((0.98, 0.095, 0.022), (0, 0, 0), st, 0.004, parent=fl)
    tube([(0.49, 0, 0), (0.60, 0, 0)], 0.012, ST(), fl, 10)
    lathe([(0.0, 0), (0.030, 0.01), (0.042, 0.10), (0.032, 0.20), (0.045, 0.30), (0.03, 0.34), (0, 0.345)], (0.58, 0, 0), wood("HndW2", (0.50, 0.28, 0.12), (0.70, 0.44, 0.22), 0.4, 0.4), (0, 90, 0), fl, 28)
    ph = lambda f: math.sin(f * 0.62)  # noqa: E731
    anim(fl, "location", lambda f: (0.06 + 0.20 * ph(f), -0.36, 1.012), 1, None)
    fl.rotation_euler = (math.radians(8), math.radians(2), math.radians(14))
    r = random.Random(3)
    dm = M("DustT", (0.94, 0.86, 0.68), 0.9)
    for k in range(70):
        f0 = r.randrange(0, max(1, N - 2))
        x, vx, vy = r.uniform(-0.17, 0.17), r.uniform(-0.008, 0.008), r.uniform(-0.016, -0.004)
        o = sphere(r.uniform(0.003, 0.008), (0, 0, 0), dm, None, 6)
        anim(o, "location", lambda f, f0=f0, x=x, vx=vx, vy=vy: (x + vx * (f - f0), -0.38 + vy * (f - f0), 1.0 + 0.010 * (f - f0) - 0.0022 * (f - f0) ** 2), 1, None)
        show(o, max(1, f0), f0 + 22)
    cam([(1, (0.42, -1.45, 1.42), (0.02, -0.25, 0.97)), (N, (0.18, -1.15, 1.30), (0.02, -0.28, 0.97))], 34, "s")
    shake(1, N, 0.004)


SCENES = SC
