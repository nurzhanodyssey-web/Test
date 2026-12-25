"""Operation Mincemeat: a map room, a uniform for a man who never lived, a submarine, tanks, a grave in Spain."""
from k5 import *
from k5 import _mat
from j5 import clip

KH = (0.37, 0.33, 0.21)


def officer(k=0, name=None, nav=False, **kw):
    if nav:
        return navy(name or f"Of{k}", k, True, **kw)
    p = guy(name or f"Of{k}", "suit", dict(nose=0.9 - 0.3 * k, jaw=0.3, cheeks=0.3 * k, chin=0.4), top=("jacket", KH), pants=(0.30, 0.27, 0.17), hair=((0.34, 0.22, 0.12), (0.10, 0.08, 0.06), (0.46, 0.44, 0.42))[k % 3], beard="moustache" if k % 2 == 0 else None, fingers=0.4, **kw)
    return hat(p, "peaked", KH)


def tommy(k=0, name=None):
    """soldier with a flat steel helmet"""
    p = guy(name or f"To{k}", "suit", dict(nose=0.3 * (k % 3), jaw=0.4 - 0.2 * (k % 3), cheeks=0.2 * k), top=("jacket", (0.36, 0.33, 0.20)), pants=(0.32, 0.29, 0.18), hair=((0.30, 0.18, 0.09), (0.10, 0.08, 0.06), (0.52, 0.36, 0.18))[k % 3], fingers=0.4)
    return hat(p, "boater", (0.24, 0.27, 0.16), (0.24, 0.27, 0.16))


def warroom(N, wall=(0.36, 0.33, 0.26)):
    inside(N, 0.32, (1.0, 0.92, 0.80))
    room(8, 7, 3.6, M(f"WallW{wall}", wall, 0.85, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.6)
    light("AREA", (0, 0.3, 3.2), 150, 1.2, (1.0, 0.88, 0.66), (0, 0.5, 0.9))
    light("AREA", (-2.6, -2.4, 2.4), 45, 1.2, (0.72, 0.84, 1.0), (0, 0.5, 1.0))
    lathe([(0.05, 0.28), (0.08, 0.26), (0.42, 0.02), (0.44, 0.0), (0.42, 0.005), (0.06, 0.23)], (0, 0.4, 2.55), M("LmpG", (0.10, 0.26, 0.20), 0.3, coat=0.6), (0, 0, 0), None, 40)
    tube([(0, 0.4, 2.80), (0, 0.4, 3.6)], 0.01, M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1), None, 6)


MED = ["Portugal", "Spain", "France", "Switzerland", "Italy", "Austria", "Slovenia", "Croatia", "Bosnia and Herzegovina", "Republic of Serbia", "Serbia", "Montenegro", "Kosovo", "Albania", "North Macedonia", "Macedonia", "Bulgaria", "Romania", "Hungary", "Greece", "Turkey", "Tunisia", "Algeria", "Libya", "Morocco", "Egypt"]


def maptable(loc, w=3.0, d=1.75, h=0.82, k=0.082, lon=14, lat=38.6, hot=()):
    """sand table: the Mediterranean in relief; returns fn(lon, lat) -> world"""
    e = root(loc, 0)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    box((w + 0.12, d + 0.12, 0.09), (0, 0, h - 0.045), wd, 0.012, parent=e)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.10, 0.10, h - 0.08), (sx * (w / 2 - 0.05), sy * (d / 2 - 0.05), (h - 0.08) / 2), wd, 0.01, parent=e)
    card(w, d, _mat("MpSea", lambda: noise_mat("MpSea", (0.20, 0.40, 0.50), (0.30, 0.52, 0.60), 3, 0.5, 0.3, 0.1, 9)), (0, 0, h + 0.002), (0, 0, 0), e)
    ln = _mat("MpL", lambda: noise_mat("MpL", (0.62, 0.52, 0.32), (0.78, 0.68, 0.46), 5, 0.9, 0.1, 0.5, 20))
    c = math.cos(math.radians(lat))
    n0 = set(bpy.data.objects)
    r = relief([n for n in MED if n not in hot], lon, lat, k, 0.035, ln, e, (0, 0, h), 0.5)
    for n, m in dict(hot).items() if hot else ():
        relief([n], lon, lat, k, 0.05, m, e, (0, 0, h), 0.05)
    clip(set(bpy.data.objects) - n0, w / 2, d / 2)
    return lambda lo, la, z=0.0: (loc[0] + (lo - lon) * c * k, loc[1] + (la - lat) * k, loc[2] + h + 0.05 + z)


def arrow3(a, b, m, w=0.05, h=0.02, lift=0.10, seg=14):
    """a flat arrow that arches from a to b; returns list of (object, share 0..1)"""
    A, B = np.array(a, float), np.array(b, float)
    d = B - A
    n = np.array((-d[1], d[0], 0)) / max(1e-6, math.hypot(d[0], d[1]))
    P = lambda t: A + d * t + np.array((0, 0, lift * math.sin(math.pi * t)))  # noqa: E731
    out = []
    for i in range(seg):
        t0, t1 = 0.86 * i / seg, 0.86 * (i + 1) / seg
        p, q = P(t0), P(t1)
        V = [tuple(p - n * w / 2), tuple(q - n * w / 2), tuple(q + n * w / 2), tuple(p + n * w / 2)]
        out.append((mesh("Arw", V, [(0, 1, 2, 3)], m, smooth=False, solid=h), t0))
    p, q = P(0.86), P(1.0)
    out.append((mesh("Arw", [tuple(p - n * w * 1.2), tuple(q), tuple(p + n * w * 1.2)], [(0, 1, 2)], m, smooth=False, solid=h), 0.86))
    return out


@sc("c2")
def c2(N):
    """two officers bend over the map; the red arrow moves away from Sicily to Greece"""
    f1 = fr("look") - 4
    warroom(N)
    rd = M("RdA", (0.80, 0.08, 0.06), 0.5, coat=0.3)
    W_ = maptable((0, 0.3, 0), hot={"Greece": M("GrB", (0.24, 0.46, 0.66), 0.7)})
    for o, t in arrow3(W_(10, 36.2, 0.01), W_(14.0, 37.6, 0.0), rd, 0.05):
        show(o, 1, f1 + 2)
    for o, t in arrow3(W_(10, 36.2, 0.01), W_(21.6, 38.6, 0.02), rd, 0.06, 0.02, 0.26, 18):
        show(o, f1 + 2 + int(12 * t))
    pn = empty(W_(14.2, 37.5, 0.0), "Pin")
    cyl(0.004, 0.13, (0, 0, 0.065), ST(), parent=pn, n=8)
    mesh("Fl", [(0, 0, 0.13), (0.09, 0, 0.105), (0, 0, 0.075)], [(0, 1, 2)], M("FlW", (0.95, 0.93, 0.86), 0.7), parent=pn, solid=0.002, smooth=False)
    A, B = officer(0), officer(1, nav=True)
    act(A, N, (-0.62, 1.52), -8, [(1, "table"), (f1 + 4, ((0.05, 0.66, 1.06), 1.0, (0.2, 1.0, -0.4), (0, 0, -1)))], [(1, "table")], look=lambda f: (lerp((0.0, 0.1, 0.85), (0.6, 0.25, 0.85), S2(f, f1, f1 + 12)), 1.0), start=3)
    act(B, N, (0.62, 1.55), 10, [(1, "table")], [(1, "chin")], look=lambda f: (lerp((0.0, 0.1, 0.85), (0.6, 0.25, 0.85), S2(f, f1 + 3, f1 + 14)), 1.0), start=7)
    cam([(1, (-0.8, -2.3, 2.15), (0.0, 0.7, 1.10)), (f1, (-0.3, -1.7, 2.0), (0.05, 0.6, 1.02)), (N, (0.25, -1.45, 1.95), (0.2, 0.5, 1.0))], 28, "s")


@sc("c3")
def c3(N):
    """an empty uniform on a stand; a cap, papers, a photo, keys, a ring: a life is put together"""
    f1, f2 = fr("dress") - 4, fr("invent") - 4
    warroom(N, (0.24, 0.27, 0.27))
    st = root((-0.62, 0.6, 0), 0)
    lathe([(0.0, 0.0), (0.24, 0.0), (0.25, 0.03), (0.05, 0.06), (0.022, 0.10), (0.022, 0.86), (0.0, 0.86)], (0, 0, 0), wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3), (0, 0, 0), st, 32)
    P = navy("Uni", 1, False)                                                # only the clothes are kept: head, hands and legs go
    act(P, N, (-0.62, 0.6), 0, start=4)
    o = frozen(P, 1)
    drop(P)
    _headless(o, (-0.62, 0.6, 0))
    q = lathe([(0.075, 1.40), (0.062, 1.47), (0.060, 1.53), (0.070, 1.545), (0.0, 1.58)], (0, 0.0, 0), M("Dmy", (0.80, 0.72, 0.58), 0.8), (0, 0, 0), st, 32)
    cp = empty((0, 0, 0), "CapE", st)
    capp(cp)
    anim(cp, "location", lambda f: (0, 0, 1.56 + 0.9 * (1 - ease(min(1, max(0, (f - f1) / 10)), "in")) if f < f1 + 10 else 1.56 + 0.035 * max(0, math.sin((f - f1 - 10) * 0.6)) * math.exp(-(f - f1 - 10) * 0.2)), 1, None)
    show(cp, f1)
    desk((0.72, 0.4, 0), 0, 1.35, 0.8, 0.80)
    W_ = [("id", (0.40, 0.12, 0), f2, 0.27, 0.18, 8), ("letter", (0.78, 0.10, 0), f2 + 9, 0.21, 0.29, -9), ("photo", (1.12, 0.16, 0), f2 + 18, 0.15, 0.20, 12), ("letter", (0.98, 0.50, 0), f2 + 27, 0.21, 0.29, 24)]
    for k, (kd, p, t, w, h, rz) in enumerate(W_):
        e = empty((0, 0, 0), "It")
        if kd == "id":
            card(w, h, M("IdC", (0.70, 0.62, 0.44), 0.8), (0, 0, 0), (0, 0, 0), e)
            text("IDENTITY CARD", (0, 0.045, 0.002), 0.024, M("InkD", (0.12, 0.10, 0.09), 0.8), (0, 0, 0), parent=e, ext=0.0005)
            box((0.055, 0.070, 0.001), (-0.085, -0.025, 0.001), M("IdP", (0.42, 0.40, 0.36), 0.8), 0, parent=e)
            for i in range(4):
                box((0.13, 0.004, 0.001), (0.035, 0.01 - 0.02 * i, 0.001), M("InkD", (0.12, 0.10, 0.09), 0.8), 0, parent=e)
        elif kd == "photo":
            card(w, h, M("PhW", (0.96, 0.95, 0.91), 0.5), (0, 0, 0), (0, 0, 0), e)
            card(w - 0.02, h - 0.03, M("PhS", (0.56, 0.62, 0.64), 0.4), (0, 0.003, 0.001), (0, 0, 0), e)
            cyl(0.020, 0.001, (0, 0.035, 0.002), M("PhH", (0.88, 0.76, 0.64), 0.6), parent=e, n=20)
            cyl(0.027, 0.001, (0, 0.040, 0.0015), M("PhR", (0.34, 0.20, 0.12), 0.6), parent=e, n=20)
            mesh("Dr", [(-0.035, -0.07, 0.0018), (0.035, -0.07, 0.0018), (0.022, 0.012, 0.0018), (-0.022, 0.012, 0.0018)], [(0, 1, 2, 3)], M("PhD", (0.86, 0.84, 0.80), 0.6), parent=e, smooth=False)
        else:
            card(w, h, tex("letter.png", 0.9), (0, 0, 0), (0, 0, 0), e)
        z = 0.806 + 0.002 * k
        anim(e, "location", lambda f, p=p, t=t, z=z: (p[0], p[1], z + 0.8 * (1 - ease(min(1, max(0, (f - t) / 9)), "in"))), 1, None)
        anim(e, "rotation_euler", lambda f, t=t, rz=rz: (0.5 * (1 - min(1, max(0, (f - t) / 9))), 0.3 * (1 - min(1, max(0, (f - t) / 9))), math.radians(rz)), 1, None)
        show(e, t)
    kk = empty((0.60, 0.42, 0.812), "Keys")
    tube([(0.030 * math.cos(a), 0.030 * math.sin(a), 0) for a in np.linspace(0, 6.283, 17)[:-1]], 0.003, ST(), kk, 6, closed=True)
    for a in (-0.5, 0.0, 0.6):
        c, s = math.sin(a), -math.cos(a)
        tube([(0.03 * c, 0.03 * s, 0.002), (0.10 * c, 0.10 * s, 0.002)], 0.005, G(), kk, 6)
        box((0.022, 0.012, 0.003), (0.095 * c, 0.095 * s, 0.002), G(), 0.001, (0, 0, math.degrees(a)), kk)
    pop(kk, f2 + 36, 7)
    rb = empty((0.38, 0.46, 0.80), "Ring")
    box((0.09, 0.09, 0.05), (0, 0, 0.025), M("RBx", (0.10, 0.12, 0.34), 0.7), 0.01, parent=rb)
    tube([(0.022 * math.cos(a), 0, 0.075 + 0.022 * math.sin(a)) for a in np.linspace(0, 6.283, 17)[:-1]], 0.003, G(), rb, 6, closed=True)
    sphere(0.009, (0, 0, 0.102), M("Dia", (0.90, 0.96, 1.0), 0.02, 0.9, coat=1.0), rb, 8)
    pop(rb, f2 + 45, 7)
    light("SPOT", (-1.4, -2.0, 2.9), 120, 0.4, (1.0, 0.90, 0.72), (-0.3, 0.5, 1.0), 40, 0.8)
    cam([(1, (-0.7, -1.9, 1.55), (-0.55, 0.6, 1.25)), (f1 + 12, (-0.35, -2.1, 1.60), (-0.35, 0.6, 1.20)), (f2 + 6, (0.40, -1.35, 1.65), (0.42, 0.4, 0.95)), (N, (0.72, -0.85, 1.62), (0.74, 0.3, 0.80))], 30, "s")
    light("AREA", (0.9, -0.9, 2.2), 26, 0.8, (1.0, 0.92, 0.80), (0.72, 0.4, 0.8))


def _headless(o, loc):
    """keep the jacket: drop everything above the collar, the hands and the legs"""
    import bmesh
    for m_ in (o if isinstance(o, (list, tuple)) else [o]):
        q = m_ if hasattr(m_, "data") else bpy.data.objects.new("Uni", m_)
        if q.name not in bpy.context.scene.objects:
            link(q)
        if q.type != "MESH":
            continue
        bm = bmesh.new()
        bm.from_mesh(q.data)
        M_ = q.matrix_world.copy()
        kill = []
        nm = [m.name.lower() if m else "" for m in q.data.materials]
        for f in bm.faces:
            c = M_ @ f.calc_center_median()
            sk = any(t in nm[f.material_index] for t in ("skin", "hair", "eye", "lash", "brow", "teeth", "tongue", "nail")) if f.material_index < len(nm) else False
            if c.z > 1.505 or c.z < 0.80 or sk:
                kill.append(f)
        bmesh.ops.delete(bm, geom=kill, context="FACES")
        bm.to_mesh(q.data)
        bm.free()
        q.location = loc


def capp(e, s=1.0, col=(0.94, 0.94, 0.93)):
    """a navy cap as a prop, visor towards -y"""
    w, n = M(f"CpW{col}", col, 0.8), M("CpN", (0.05, 0.06, 0.12), 0.7)
    lathe([(0.092, 0.0), (0.095, 0.045), (0.135, 0.078), (0.138, 0.088), (0.10, 0.100), (0.0, 0.104)], (0, 0, 0), w, (6, 0, 0), e, 44)
    lathe([(0.094, -0.002), (0.0975, 0.0), (0.0975, 0.042), (0.094, 0.044)], (0, 0, 0), n, (6, 0, 0), e, 44, cap=False)
    V = []
    for i in range(17):
        a = math.radians(-160 + 140 * i / 16)
        V += [(0.095 * math.cos(a), 0.095 * math.sin(a), 0.002), (0.128 * math.cos(a), 0.152 * math.sin(a), -0.024)]
    mesh("Vis", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(16)], M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1), parent=e, solid=0.004)
    sphere(0.014, (0, -0.099, 0.030), G(), e, 14, 1, 0.5, 1.3)
    return e


@sc("c8")
def c8(N):
    """the briefcase opens: TOP SECRET, and the target is Greece"""
    f1, f2 = fr("top") - 4, fr("greece") - 2
    warroom(N, (0.30, 0.24, 0.20))
    desk((0, 0.3, 0), 0, 2.2, 1.1, 0.80)
    e = root((0, 0.30, 0.80), 0, 1.55)
    lt = M("Lth(0.30, 0.16, 0.08)", (0.30, 0.16, 0.08), 0.42, 0.4, coat=0.25)
    box((0.52, 0.38, 0.09), (0, 0, 0.045), lt, 0.015, parent=e)
    box((0.48, 0.34, 0.004), (0, 0, 0.0905), M("Vlv", (0.16, 0.03, 0.05), 0.9), 0, parent=e)
    h = empty((0, 0.19, 0.09), "Lid", e)
    box((0.52, 0.38, 0.05), (0, -0.19, 0.03), lt, 0.015, parent=h)
    for x in (-0.15, 0.15):
        box((0.05, 0.012, 0.05), (x, -0.385, 0.01), G(), 0.004, parent=h)
    tube(crv([(-0.09, -0.385, 0.0), (-0.08, -0.435, 0.0), (0.08, -0.435, 0.0), (0.09, -0.385, 0.0)], 5), 0.012, lt, h, 8)
    anim(h, "rotation_euler", lambda f: (-math.radians(112) * ease(min(1, max(0, (f - 5) / 13)), "s"), 0, 0), 1, None)
    p = empty((0, 0, 0), "Ppr")
    card(0.42, 0.58, tex("secret.png", 0.9), (0, 0, 0), (90, 0, 0), p, bend=0.03, n=8)
    k = lambda f: ease(min(1, max(0, (f - f1) / 16)), "s")  # noqa: E731
    anim(p, "location", lambda f: (-0.26 * S2(f, f2 - 12, f2), 0.24 - 0.18 * k(f), 0.94 + 0.50 * k(f) + 0.008 * math.sin(f * 0.15)), 1, None)
    anim(p, "rotation_euler", lambda f: (-math.pi / 2 * (1 - k(f)) - 0.18 * k(f), 0, 0.10 * S2(f, f2 - 12, f2)), 1, None)
    show(p, 14)
    g = root((0.38, 0.10, 1.42), 0, 1.0)
    r = relief(["Greece"], 24.2, 38.6, 0.085, 0.03, M("GrB2", (0.22, 0.50, 0.80), 0.5, coat=0.3), g, (0, 0, 0), 0.04)
    r.rotation_euler = (math.radians(78), 0, 0)
    pop(g, f2 - 2, 9)
    w = M("LblW", (0.95, 0.93, 0.88), 0.5)
    t = text("GREECE", (0.38, 0.04, 0.975), 0.12, w, (84, 0, 0), ext=0.008)
    pop(t, f2 + 2, 8)
    tg = empty((0.32, 0.02, 1.45), "Tgt")
    for rr in (0.09, 0.05):
        tube([(rr * math.cos(a), 0, rr * math.sin(a)) for a in np.linspace(0, 6.283, 33)[:-1]], 0.007, EM("TgE", (1.0, 0.10, 0.06), 2.2), tg, 8, closed=True)
    pop(tg, f2 + 7, 7)
    light("SPOT", (-0.9, -1.6, 2.7), 70, 0.3, (1.0, 0.90, 0.72), (0, 0.2, 1.0), 40, 0.8)
    cam([(1, (0.6, -1.8, 1.95), (0, 0.3, 0.98)), (f1 + 8, (0.1, -1.80, 1.62), (0, 0.2, 1.20)), (N, (0.0, -1.66, 1.56), (0.04, 0.2, 1.27))], 32, "s")


def sub5(loc=(0, 0, 0), rz=0, s=1.0, col=(0.16, 0.18, 0.20)):
    """submarine on the surface, bow towards -y, about 14 long"""
    e = root(loc, rz, s, None, "Sub")
    m = _mat(f"SubM{col}", lambda: noise_mat(f"SubM{col}", tuple(c * 0.75 for c in col), tuple(c * 1.25 for c in col), 1.2, 0.45, 0.4, 0.2, 9, dist=0.01))
    pr = [(0.02, -7.4), (0.30, -7.1), (0.62, -6.2), (0.86, -4.6), (0.95, -2.0), (0.95, 1.5), (0.80, 4.0), (0.45, 6.0), (0.12, 7.2), (0.0, 7.3)]
    lathe(pr, (0, 0, 0), m, (-90, 0, 0), e, 40, sx=1.0)
    box((0.95, 11.6, 0.14), (0, -0.4, 0.90), m, 0.05, parent=e)
    t = loft([[(x * k, y * k + 0.1 * (1 - k), z) for x, y in [(0.42 * math.cos(a) * (0.8 if math.sin(a) < 0 else 1), 1.35 * math.sin(a)) for a in np.linspace(0, 6.283, 33)[:-1]]] for z, k in ((0.92, 1.06), (1.4, 1.0), (2.05, 0.96), (2.10, 0.90))], m, (0, -0.4, 0), e)
    for x, y, h in ((0.0, 0.1, 1.5), (0.10, 0.42, 1.1)):
        cyl(0.045, h, (x, y - 0.4, 2.1 + h / 2), ST(), parent=e, n=12)
    sphere(0.07, (0, -0.33, 3.62), ST(), e, 12)
    for sx in (-1, 1):
        tube([(sx * 0.40, -5.6, 0.95), (sx * 0.40, -5.6, 1.42), (sx * 0.42, 5.0, 1.42), (sx * 0.36, 5.0, 0.95)], 0.018, ST(), e, 6)
        for y in range(-5, 5):
            tube([(sx * 0.41, y + 0.0, 0.95), (sx * 0.41, y + 0.0, 1.42)], 0.012, ST(), e, 5)
    cyl(0.16, 0.45, (0, -3.0, 1.15), m, parent=e, n=20)
    tube([(0, -2.8, 1.42), (0, -4.5, 1.52)], 0.055, m, e, 12, rs=[0.09, 0.045])
    box((0.34, 0.5, 0.26), (0, -2.8, 1.42), m, 0.05, parent=e)
    return e


def coast(y, seed=2, lights=0, dark=1.0, h=1.0):
    m = noise_mat(f"Cst{dark}", tuple(c * dark for c in (0.30, 0.30, 0.20)), tuple(c * dark for c in (0.52, 0.47, 0.32)), 0.16, 0.95, 0.1, 0.8, 0.6, detail=9)
    town.hill([-120, -80, -46, -20, 6, 30, 58, 90, 120], [v * h for v in (3, 7, 12, 8, 13, 17, 10, 8, 4)], y, m, 14, seed)
    r = random.Random(seed)
    for k in range(lights):
        sphere(r.uniform(0.10, 0.2), (r.uniform(-60, 60), y - 1.5, r.uniform(0.4, 3.0)), EM("CLt", (1.0, 0.76, 0.36), 6), None, 8)


@sc("c9")
def c9(N):
    """night, the Spanish coast; a submarine rises out of the black water"""
    night5(N, 0.30, (0.03, 0.06, 0.15), (0.12, 0.18, 0.32), 1.5, (56, 0, 42))
    from pr5 import stars
    stars(420, 260, 4, 0.55)
    sea((0.05, 0.14, 0.24), (0.02, 0.06, 0.12), 900, 0.35, 0.9, 0.10)
    coast(92, 3, 34, 0.45, 0.8)
    sphere(5.0, (52, 150, 46), EM("MoonE", (0.94, 0.94, 0.86), 1.5), None, 40)
    e = sub5((0.6, 13, 0), -62, 1.0)
    f1 = 2
    anim(e, "location", lambda f: (0.6 - 0.02 * f, 13 - 0.012 * f, -2.5 + 2.35 * ease(min(1, max(0, (f - f1) / 30)), "s") + 0.05 * math.sin(f * 0.08)), 1, None)
    anim(e, "rotation_euler", lambda f: (math.radians(-7 * (1 - S2(f, f1, f1 + 32))), 0.015 * math.sin(f * 0.07), math.radians(-62)), 1, None)
    ms = [frz(_quick(tommy(k, f"Dk{k}"), k)) for k in range(2)] if False else []
    for k in range(14):
        a = -62
        an = math.radians(a)
        y0 = -6 + 0.9 * k
        burst((0.6 - y0 * math.sin(an) * -1, 13 + y0 * math.cos(an), 0.05), 6 + k % 5, 6, 1.0, 0.45, 26, None, k, 0.6, alpha=0.5)
    light("SPOT", (-9, -2, 9), 5200, 2.0, (0.66, 0.80, 1.0), (0.4, 13, 0.8), 34, 0.8)
    text("SPAIN", (-14.5, 84, 13.0), 5.0, EM("SpE", (0.95, 0.90, 0.78), 0.9), (90, 0, 0), ext=0.05)
    cam([(1, (-3.4, -1.6, 1.3), (0.6, 14, 2.0)), (N, (-2.2, 1.0, 1.7), (0.5, 14, 1.8))], 27, "s")


def _quick(p, k):
    p.mocap("77_02", 1, 4, start=3 + k, face=0, at=(0, 0), inplace=True)
    return p


def fisherman(name="Fish"):
    p = guy(name, "worker", dict(nose=1.0, cheeks=0.5, jaw=0.3), top=("long", (0.34, 0.42, 0.50)), pants=(0.36, 0.30, 0.22), hat=None, hair=(0.12, 0.09, 0.07), beard="full", skin="tan", belly=0.3)
    return hat(p, "straw", (0.80, 0.66, 0.38), (0.30, 0.18, 0.10))


@sc("c10")
def c10(N):
    """dawn; a fisherman stands up in his boat: a cap and a briefcase drift on the water"""
    day(N, (74, 0, 52), 2.0, (0.42, 0.54, 0.76), (1.0, 0.78, 0.56), 0.55, (0.90, 0.86, 0.90), (1.0, 0.76, 0.52), 1.0)
    sea((0.12, 0.30, 0.36), (0.05, 0.15, 0.22), 900, 0.30, 0.8, 0.12)
    coast(95, 5, 0, 0.9, 0.7)
    b = rowboat((-0.75, 6.4, -0.30), 72, 0.60, num="", col=(0.24, 0.46, 0.62))
    P = fisherman()
    act(P, N, (-0.75, 6.4), 18, [(1, "waist"), (8, "head")], [(1, "down"), (12, "point")], look=lambda f: ((0.5, 2.6, 0.0), 0.95), start=3, z=0.02)
    e = empty((0, 0, 0), "Drft")
    c = capp(empty((-0.10, 0, 0.0), "Cp", e), 1.4)
    c.scale = (1.35,) * 3
    c.rotation_euler = (0.18, 0.10, 0.5)
    k = case5((0.62, 0.35, 0), 0, e, (0.30, 0.16, 0.08), 1.25)
    k.rotation_euler = (math.radians(74), 0, math.radians(-24))
    k.location = (0.52, 0.55, 0.06)
    anim(e, "location", lambda f: (0.10, 2.7, 0.03 + 0.03 * math.sin(f * 0.13)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.05 * math.sin(f * 0.11), 0.05 * math.cos(f * 0.09), 0.004 * f), 1, None)
    cam([(1, (0.6, -0.6, 1.15), (0.0, 5, 0.72)), (N, (0.45, -0.1, 0.95), (0.0, 5, 0.75))], 29, "s")


def tank5(loc=(0, 0, 0), rz=0, s=1.0, N=None, v=0.0, col=(0.44, 0.40, 0.29)):
    """medium tank, gun towards -y, about 5.5 long"""
    e = root(loc, rz, s, None, "Tank")
    m = _mat("TnkM", lambda: noise_mat("TnkM", tuple(c * 0.82 for c in col), tuple(c * 1.10 for c in col), 1.6, 0.7, 0.3, 0.3, 14, dist=0.01))
    d, tr = M("TnkD", (0.13, 0.12, 0.10), 0.8), _mat("Trk", lambda: noise_mat("Trk", (0.12, 0.11, 0.10), (0.24, 0.22, 0.19), 6, 0.7, 0.3, 0.6, 20, metal=0.3))
    q = empty((0, 0, 0), "TBd", e)
    V = [(-0.95, -2.35, 0.75), (0.95, -2.35, 0.75), (0.95, -1.75, 1.45), (-0.95, -1.75, 1.45), (-0.95, 2.4, 1.45), (0.95, 2.4, 1.45), (0.95, 2.6, 0.75), (-0.95, 2.6, 0.75), (-0.95, -2.0, 0.42), (0.95, -2.0, 0.42), (0.95, 2.3, 0.42), (-0.95, 2.3, 0.42)]
    mesh("TH", V, [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 6, 7), (0, 3, 4, 7), (1, 6, 5, 2), (8, 9, 1, 0), (7, 6, 10, 11), (0, 7, 11, 8), (1, 9, 10, 6)], m, parent=q, smooth=False, bevel=0.03)
    box((2.75, 4.4, 0.06), (0, 0.15, 1.22), m, 0.01, parent=q)
    for sx in (-1, 1):
        P = []
        for t in np.linspace(math.pi / 2, 3 * math.pi / 2, 9):
            P.append((-2.25 + 0.42 * math.cos(t), 0.66 + 0.42 * math.sin(t)))
        for t in np.linspace(-math.pi / 2, math.pi / 2, 9):
            P.append((2.25 + 0.42 * math.cos(t), 0.66 + 0.42 * math.sin(t)))
        W = [(sx * 1.16 + dx, y, z) for dx in (-0.22, 0.22) for y, z in P]
        n = len(P)
        F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
        mesh("Tr", W, F, tr, parent=q, smooth=False)
        for k in range(7):
            w = cyl(0.36 if 0 < k < 6 else 0.33, 0.12, (sx * 1.38, -2.1 + 0.70 * k, 0.40 if 0 < k < 6 else 0.62), m, (0, 90, 0), e, 26)
            cyl(0.14, 0.15, (sx * 1.39, -2.1 + 0.70 * k, 0.40 if 0 < k < 6 else 0.62), d, (0, 90, 0), e, 16)
        for k in range(30):                                                   # cleats run along the top and the front
            o = box((0.46, 0.05, 0.035), (0, 0, 0), d, 0, parent=e)

            def fn(f, k=k, sx=sx):
                u = ((k / 30) * 11.64 + v * f) % 11.64
                if u < 4.5:
                    return (sx * 1.16, 2.25 - u, 1.09)
                if u < 5.82:
                    t = math.pi / 2 + (u - 4.5) / 0.42
                    return (sx * 1.16, -2.25 + 0.43 * math.cos(t), 0.66 + 0.43 * math.sin(t))
                if u < 10.32:
                    return (sx * 1.16, -2.25 + (u - 5.82), 0.24)
                t = -math.pi / 2 + (u - 10.32) / 0.42
                return (sx * 1.16, 2.25 + 0.43 * math.cos(t), 0.66 + 0.43 * math.sin(t))
            anim(o, "location", fn, 1, None)
    loft([[(0.88 * k * math.cos(a) * (1.0 if math.sin(a) > 0 else 0.86), 0.15 + 1.12 * k * math.sin(a), z) for a in np.linspace(0, 6.283, 25)[:-1]] for z, k in ((1.45, 1.0), (1.95, 0.92), (2.03, 0.84))], m, (0, 0, 0), q)
    box((0.80, 0.36, 0.42), (0, -0.98, 1.70), m, 0.06, parent=q)
    tube([(0, -1.1, 1.72), (0, -3.2, 1.76), (0, -3.25, 1.76), (0, -3.50, 1.765)], 0.06, m, q, 14, rs=[0.085, 0.060, 0.095, 0.095])
    cyl(0.28, 0.24, (0.24, 0.45, 2.12), m, parent=q, n=24)
    if N:
        anim(q, "rotation_euler", lambda f: (0.012 * math.sin(f * 0.5 + loc[0]), 0.008 * math.sin(f * 0.37), 0), 1, None)
        x, y, z = loc
        a = math.radians(rz)
        anim(e, "location", lambda f: (x + math.sin(a) * v * s * f, y - math.cos(a) * v * s * f, z), 1, None)
    return e


@sc("c12")
def c12(N):
    """tanks roll past the signpost to Greece"""
    day(N, (52, 0, -48), 2.7, (0.36, 0.58, 0.88), (0.96, 0.90, 0.78), 0.55)
    town.ground(((0.56, 0.48, 0.30), (0.74, 0.65, 0.43)), "Dry5", 120, 0.8)
    town.hill([-90, -50, -20, 10, 40, 90], [8, 16, 10, 14, 20, 9], 85, noise_mat("BalH", (0.38, 0.42, 0.26), (0.56, 0.56, 0.38), 0.16, 0.95, 0.1, 0.7, 0.8, detail=9), seed=6)
    clouds5(5, 130, 34, 200, 3, 26, 0.85)
    for k, (x, y) in enumerate([(-4.4 - 6.4 * i, 6.2 + 1.1 * i) for i in range(2)] + [(-1.5 - 6.4 * i, 11.5 + 1.1 * i) for i in range(3)] + [(-6.0 - 6.4 * i, 17 + 1.1 * i) for i in range(2)]):
        tank5((x, y, 0), 80, 1.0, N, 0.085)
        for sx in (-1, 1):
            plume((x - 2.8, y + 0.5, 0.2), (-0.01, 0.01, 0.012), 0.35, 0.8, 40, -30, None, (0.80, 0.70, 0.52), 2.6, k * 2 + sx, 0.6, 0.45, src=(lambda f, x=x, y=y: (x - 2.8 + 0.084 * f, y + 0.5 - 0.015 * f, 0.2)))
            break
    sg = root((1.9, 3.0, 0), 0)
    cyl(0.06, 2.5, (0, 0, 1.25), wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), parent=sg, n=14)
    m = M("SgW", (0.95, 0.92, 0.82), 0.7)
    mesh("Sg", [(-0.75, -0.08, 1.85), (0.75, -0.08, 1.85), (1.08, -0.08, 2.09), (0.75, -0.08, 2.33), (-0.75, -0.08, 2.33)], [(0, 1, 2, 3, 4)], m, parent=sg, smooth=False, solid=0.04)
    text("GREECE", (0.08, -0.125, 1.97), 0.30, M("InkD", (0.12, 0.10, 0.09), 0.8), (90, 0, 0), parent=sg, ext=0.004)
    r = random.Random(3)
    for k in range(20):
        rock((r.uniform(-9, 9), r.uniform(-1, 14), 0), r.uniform(0.06, 0.25), k, None, _mat("Peb", lambda: noise_mat("Peb", (0.50, 0.42, 0.32), (0.76, 0.68, 0.55), 5)))
    cam([(1, (2.6, -3.6, 1.3), (-1.8, 7, 1.7)), (N, (1.9, -3.1, 1.5), (-0.2, 7, 1.65))], 27, "s")
    shake(1, N, 0.012)


def lcraft(loc, rz, s, ms, seed=1):
    e = root(loc, rz, s, None, "LCr")
    g = _mat("LcM", lambda: noise_mat("LcM", (0.30, 0.36, 0.38), (0.44, 0.50, 0.52), 1.4, 0.7, 0.2, 0.2, 9))
    box((2.7, 7.6, 0.5), (0, 0, 0.05), g, 0.06, parent=e)
    for sx in (-1, 1):
        box((0.14, 7.4, 1.15), (sx * 1.30, 0.1, 0.75), g, 0.03, parent=e)
    box((2.6, 0.14, 1.75), (0, -3.95, 0.75), g, 0.03, (24, 0, 0), e)
    box((2.0, 1.3, 1.5), (0, 3.1, 1.0), g, 0.05, parent=e)
    r = random.Random(seed)
    for k in range(8):
        stand(ms[r.randrange(len(ms))], (-0.65 + 1.3 * (k % 2) + r.uniform(-0.1, 0.1), -2.6 + 1.15 * (k // 2), 0.28), r.uniform(-20, 20), 1.0, e)
    return e


@sc("c14")
def c14(N):
    """July: the sea is full of boats, all of them head for Sicily"""
    f1 = fr("hundred") - 3
    day(N, (50, 0, 40), 2.8, (0.30, 0.56, 0.90), (0.90, 0.95, 0.98), 0.60)
    sea((0.06, 0.34, 0.46), (0.03, 0.18, 0.30), 1200, 0.30, 0.8, 0.14)
    coast(120, 7, 0, 1.15, 1.25)
    lathe([(34, 0), (22, 7), (12, 15), (4, 22), (2.4, 23.5), (0, 23)], (30, 170, 0), noise_mat("Etna", (0.34, 0.34, 0.36), (0.56, 0.54, 0.54), 0.12, 0.95, 0.1, 0.6, 0.6, detail=9), (0, 0, 0), None, 60)
    clouds5(5, 230, 60, 320, 3, 40, 0.8)
    ms = [stander(tommy(k), 180, look=None, start=2 + k) for k in range(4)]
    r = random.Random(5)
    n = 0
    for j in range(7):
        for i in range(-3 - j, 4 + j):
            x, y = i * 7.4 + r.uniform(-1.3, 1.3), 4 + 9.5 * j + r.uniform(-1.6, 1.6)
            if abs(x) > 1.05 * (y + 12) * 0.72 or n > 46:
                continue
            e = lcraft((x, y, 0), 180, 1.0, ms, n)
            v = r.uniform(0.050, 0.070)
            anim(e, "location", lambda f, x=x, y=y, v=v, n=n: (x, y + v * f, -0.06 + 0.07 * math.sin(f * 0.10 + n)), 1, None)
            anim(e, "rotation_euler", lambda f, n=n: (0.03 * math.sin(f * 0.10 + n), 0.02 * math.sin(f * 0.08 + 2 * n), math.pi), 1, None)
            wake(e, 7.6, 2.7, 8, n, 0.5) if j < 3 else None
            n += 1
    w = M("NumW", (0.98, 0.96, 0.90), 0.4, coat=0.3)
    t = text("160,000", (0, 42, 7.0), 9.0, w, (90, 0, 0), ext=0.6)
    pop(t, f1, 10)
    cam([(1, (-1.0, -9.5, 4.2), (0, 20, 3.2)), (N, (1.2, -13.5, 9.5), (0, 28, 5.0))], 27, "s")


@sc("c16")
def c16(N):
    """evening on a quiet beach; the ones who are still there"""
    day(N, (78, 0, 12), 2.2, (0.36, 0.44, 0.70), (1.0, 0.72, 0.44), 0.50, (0.86, 0.84, 0.95), (1.0, 0.70, 0.42), 1.0)
    sea((0.16, 0.30, 0.40), (0.08, 0.16, 0.26), 900, 0.22, 0.55, 0.12, (0, 0, -0.14))
    sphere(6.0, (18, 210, 14), EM("SunS", (1.0, 0.70, 0.34), 4.0), None, 48)
    S["look_bloom"], S["look_bloom_th"] = 0.35, 0.9
    sd = _mat("BchS", lambda: noise_mat("BchS", (0.66, 0.52, 0.34), (0.84, 0.70, 0.48), 1.2, 0.95, 0.1, 0.8, 12, detail=9))
    V = [(-40 + 80 * i / 60, -14 + 22 * j / 24, 0.55 * (1 - j / 24) ** 1.2 - 0.24 + 0.03 * math.sin(i * 0.9 + j) + 0.10 * math.sin(i * 0.23) * (j / 24)) for j in range(25) for i in range(61)]
    mesh("Bch", V, [(j * 61 + i, j * 61 + i + 1, (j + 1) * 61 + i + 1, (j + 1) * 61 + i) for j in range(24) for i in range(60)], sd)
    clouds5(6, 200, 34, 300, 6, 40, 0.7)
    ms = [stander(tommy(k), 180 + 14 * k, start=2 + 2 * k, R=("down", "hips", "waist", "head")[k]) for k in range(4)]
    r = random.Random(9)
    for k in range(46):
        x, y = r.uniform(-14, 14), r.uniform(-1.0, 5.4)
        if abs(x - 0.4) < 1.0 and y < 1.5:
            continue
        stand(ms[k % 4], (x, y, 0.55 * max(0, 1 - (y + 14) / 22) ** 1.2 - 0.22), r.uniform(-25, 25))
    P = tommy(1, "Tm")
    act(P, N, (0.4, -1.6), 168, [(1, "down")], [(1, "down"), (26, "head")], look=(3, 60, 6), start=4, z=0.05)
    cam([(1, (0.5, -5.0, 1.35), (0.6, 10, 1.6)), (N, (0.3, -8.0, 3.3), (0.6, 10, 1.6))], 28, "s")


@sc("c17")
def c17(N):
    """Huelva: a stone under cypresses, two names"""
    f1 = fr("real") - 4
    day(N, (52, 0, -52), 2.3, (0.44, 0.62, 0.84), (0.96, 0.92, 0.84), 0.55, (0.90, 0.92, 1.0), (1.0, 0.88, 0.70), 1.5)
    town.ground(((0.40, 0.44, 0.22), (0.62, 0.58, 0.34)), "Cem5", 60, 1.2)
    wh = noise_mat("CemW", (0.86, 0.84, 0.78), (0.95, 0.93, 0.88), 0.9, 0.9, 0.1, 0.4, 8)
    box((40, 0.4, 2.3), (0, 11, 1.15), wh, 0.02)
    box((40.2, 0.6, 0.14), (0, 11, 2.36), M("TilR", (0.68, 0.36, 0.22), 0.8), 0.03)
    g = _mat("Cyp5", lambda: noise_mat("Cyp5", (0.07, 0.20, 0.10), (0.18, 0.34, 0.17), 5, 0.9, 0.1, 1.0, 16, dist=0.08))
    for k, (x, y, s) in enumerate(((-4.6, 7.6, 1.1), (-2.9, 9.4, 1.25), (3.6, 7.8, 1.0), (5.2, 9.5, 1.3), (-7.4, 9.0, 1.2), (7.6, 8.6, 1.1))):
        lathe([(0.0, 0.3), (0.42, 0.5), (0.62, 1.5), (0.56, 3.0), (0.32, 4.6), (0.0, 5.8)], (x, y, 0), g, (0, 0, k * 30), None, 24).scale = (s, s, s)
        cyl(0.10, 0.6, (x, y, 0.3), M("Stk5", (0.46, 0.30, 0.18), 0.8), n=10)
    ms_ = noise_mat("MrbG", (0.70, 0.69, 0.66), (0.86, 0.85, 0.81), 1.2, 0.5, 0.3, 0.1, 9, coat=0.2)
    r = random.Random(4)
    for k in range(14):
        x, y = -7 + 2.15 * (k % 7) + r.uniform(-0.2, 0.2), 4.2 + 2.6 * (k // 7)
        if abs(x) < 1.0 and y < 5:
            continue
        box((0.72, 0.14, 0.9), (x, y, 0.45), ms_, 0.03)
        box((0.10, 0.10, 0.62), (x, y, 1.2), ms_, 0.01)
        box((0.40, 0.085, 0.10), (x, y, 1.28), ms_, 0.01)
    e = root((0, 0.9, 0), 0)
    box((1.55, 2.5, 0.16), (0, 0.4, 0.08), ms_, 0.02, parent=e)
    s = box((1.34, 2.1, 0.12), (0, 0.4, 0.24), M("SlbW", (0.90, 0.89, 0.86), 0.35, coat=0.3), 0.02, (7, 0, 0), e)
    st = empty((0, 0.4, 0.305), "Stn", e)
    st.rotation_euler.x = math.radians(7)
    ink = M("Engr", (0.13, 0.12, 0.11), 0.8)
    for t_, y, z_ in (("WILLIAM MARTIN", 0.62, 0.125), ("1943", 0.44, 0.11)):
        text(t_, (0, y, 0.004), z_, ink, (0, 0, 0), parent=st, ext=0.001)
    box((0.9, 0.006, 0.002), (0, 0.32, 0.003), ink, 0, parent=st)
    n = 0
    for t_, y, z_ in (("GLYNDWR", 0.08, 0.17), ("MICHAEL", -0.14, 0.17)):
        w = len(t_) * z_ * 0.66
        for i, ch in enumerate(t_):
            o = text(ch, (-w / 2 + w * (i + 0.5) / len(t_), y, 0.004), z_, M("EngG", (0.62, 0.42, 0.12), 0.35, metal=0.8), (0, 0, 0), parent=st, ext=0.002)
            show(o, f1 + 2 * n)
            n += 1
    fl = [M(f"Pop{k}", c, 0.7) for k, c in enumerate(((0.80, 0.08, 0.08), (0.92, 0.88, 0.80), (0.86, 0.20, 0.14)))]
    for k in range(16):
        a = r.uniform(0, 6.28)
        x, y = 0.30 * r.random() * math.cos(a), -0.52 + 0.14 * r.random() * math.sin(a)
        sphere(0.045, (x, y, 0.05 + 0.03 * r.random()), fl[k % 3], st, 12, 1, 1, 0.7)
        tube([(x, y, 0.04), (x * 0.4, y - 0.20, 0.01)], 0.006, M("StmG", (0.18, 0.40, 0.14), 0.8), st, 5)
    cam([(1, (0.9, -3.4, 1.9), (0, 2.0, 0.85)), (f1, (0.35, -1.7, 1.85), (0, 1.2, 0.45)), (N, (0.05, -0.95, 1.75), (0, 1.12, 0.34))], 29, "s")


SCENES = SC
