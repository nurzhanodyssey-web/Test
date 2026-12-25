"""The cold open: the country that vanishes, the man who believed, a cap on the water, a row of liars, a silhouette."""
from k5 import *
from k5 import _mat


def isle_giant(N, f_show=1):
    """MacGregor, a giant behind the model of his country; returns (man, land objects)"""
    n0 = set(bpy.data.objects)
    C = sib("c_macgregor")
    C.dream(N)
    land = [o for o in set(bpy.data.objects) - n0 if o.type == "MESH" and not o.name.startswith("Card") and o.parent is None and max(abs(v) for v in o.location) < 6]
    land += [o for o in set(bpy.data.objects) - n0 if o.type == "EMPTY" and o.parent is None and max(abs(v) for v in o.location) < 6]
    return macg(), land


def sold(e, s=1.0):
    """a wooden SOLD board on a post"""
    r = M("Sold5", (0.86, 0.06, 0.07), 0.55)
    cyl(0.05 * s, 1.5 * s, (0, 0, 0.75 * s), wood("PostW", (0.36, 0.24, 0.14), (0.52, 0.37, 0.23), 0.8, 0), parent=e, n=14)
    box((1.7 * s, 0.09 * s, 0.72 * s), (0, -0.02 * s, 1.35 * s), r, 0.02 * s, parent=e)
    box((1.56 * s, 0.10 * s, 0.58 * s), (0, -0.03 * s, 1.35 * s), M("SoldW", (0.97, 0.95, 0.90), 0.7), 0.02 * s, parent=e)
    text("SOLD", (0, -0.09 * s, 1.14 * s), 0.56 * s, r, parent=e, ext=0.01 * s)


@sc("h4")
def h4(N):
    """a whole country, and a SOLD board drops into it"""
    P, L = isle_giant(N)
    f1 = fr("sold") + 1
    act(P, N, (-0.6, 1.5), 0, [(1, "present")], [(1, "present"), (f1, "hips")], look=lambda f: ((0.0, -6, 2.4), 0.9), start=4, z=1.02)
    e = empty((1.05, -0.45, 0.14), "Sld")
    sold(e, 0.92)
    k = lambda f: ease(min(1, max(0, (f - f1 + 6) / 7)), "in")  # noqa: E731
    anim(e, "location", lambda f: (1.05, -0.45, 0.14 + 4.5 * (1 - k(f))), 1, None)
    anim(e, "rotation_euler", lambda f: (0, 0.09 * math.sin((f - f1) * 0.9) * math.exp(-max(0, f - f1 - 1) / 6) if f > f1 else 0.12, 0), 1, None)
    burst((1.05, -0.55, 0.25), f1 + 1, 9, 0.9, 0.22, 16, None, 3, 0.4, alpha=0.7)
    cam([(1, (0.6, -6.8, 2.4), (0.1, 0.6, 1.30)), (N, (0.2, -5.6, 2.0), (0.1, 0.6, 1.30))], 30, "s")
    shake(f1 + 1, 10, 0.05)


@sc("h5")
def h5(N):
    """puff: only water"""
    P, L = isle_giant(N)
    f1 = 7
    PW = (1.0, 1.0, 1.0)
    act(P, N, (-0.6, 1.5), 0, [(1, "present"), (f1 + 6, "up")], [(1, "present"), (f1 + 6, "up")], look=lambda f: (lerp((0.2, -6, 2.4), (-0.6, 0.6, 0.5), S2(f, f1, f1 + 5)), 0.9), start=4, z=1.02)
    d = empty((0, 0, 0), "Fall")
    P.ob.parent = d
    anim(d, "location", lambda f: (0, 0, -0.030 * max(0, f - f1 - 7) ** 2), 1, None)
    burst((-0.6, 1.3, 0.1), f1 + 14, 12, 1.0, 0.35, 16, PW, 77, 1.0, alpha=0.9)
    e = empty((1.05, -0.45, 0.14), "Sld")
    sold(e, 0.92)
    for o in L + [e]:
        for q in [o] + list(o.children_recursive):
            show(q, None, f1 + 2)
    for k in range(11):
        a = 2 * math.pi * k / 11
        burst((1.9 * math.cos(a), 1.1 * math.sin(a), 0.2), f1, 7, 1.1, 0.75, 20, PW, k, 0.6, alpha=0.95)
    burst((0, 0, 0.4), f1, 14, 1.8, 1.0, 20, PW, 40, 0.8, alpha=0.95)
    for k in range(3):
        n = 60
        V = []
        for i in range(n):
            a = 2 * math.pi * i / n
            V += [(math.cos(a), 0.66 * math.sin(a), 0), (1.035 * math.cos(a), 0.69 * math.sin(a), 0)]
        o = mesh("Rng", V, [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)], M("RngW", (0.90, 0.97, 1.0), 0.4), (0, 0, -0.045))
        anim(o, "scale", lambda f, k=k: (max(0.01, 0.6 + 0.12 * (f - f1 - 3 - 4 * k)),) * 2 + (1,), 1, None)
        show(o, f1 + 3 + 4 * k)
    cam([(1, (0.2, -5.3, 2.0), (0.1, 0.6, 1.25)), (N, (0.1, -5.1, 1.9), (0.0, 0.8, 1.15))], 30, "s")


@sc("h9")
def h9(N):
    """seen from behind: a man in a brown tunic at a map table drives his finger into Greece; two generals look at each other"""
    J = sib("j_mincemeat")
    J.warroom(N, (0.30, 0.31, 0.30))
    f1 = fr("every") - 2
    W_ = J.maptable((0, 0.6, 0), hot={"Greece": M("GrR", (0.80, 0.10, 0.08), 0.6)})
    P = guy("Dict", "suit", dict(nose=0.2), top=("jacket", (0.40, 0.31, 0.18)), pants=(0.10, 0.10, 0.11), hair=(0.09, 0.07, 0.06), hair_style="receding" if False else "fluffy", fingers=0.4)
    pt = ((0.10, 0.60, 1.10), 1.0, (-0.1, 0.9, -0.6), (0, 0, -1))
    act(P, N, (-0.10, -0.60), 172, [(1, ((0.20, 0.44, 1.50), 1.0, (0.0, 0.4, 0.9), (0, 1, 0))), (f1, pt)], [(1, "table")], look=(0.55, 0.65, 0.85), start=5)
    pn = empty(W_(22.2, 39.0, 0.0), "Pin")
    cyl(0.006, 0.30, (0, 0, 0.15), ST(), parent=pn, n=8)
    mesh("Fl", [(0, 0, 0.30), (0.20, 0, 0.245), (0, 0, 0.19)], [(0, 1, 2)], M("FlR", (0.86, 0.06, 0.06), 0.6), parent=pn, solid=0.003, smooth=False)
    pop(pn, f1 + 1, 7)
    for k, x in enumerate((-0.75, 0.95)):
        g = guy(f"Gen{k}", "suit", dict(nose=1.0 - 0.6 * k, jaw=0.5, cheeks=0.7 * k, brow=0.6, smile=-0.6), top=("jacket", (0.30, 0.33, 0.33)), pants=(0.24, 0.26, 0.27), hair=(0.56, 0.54, 0.50), fingers=0.4)
        act(g, N, (x, 1.85), 0, [(1, "chin" if k else "table")], [(1, "table")], look=lambda f, x=x: (lerp((0.4, 0.4, 0.85), (-x, 1.8, 1.6), S2(f, f1 + 3, f1 + 13)), 0.95), start=3 + 4 * k)
    cam([(1, (1.35, -3.0, 2.25), (0.12, 0.7, 1.10)), (N, (1.05, -2.4, 2.15), (0.18, 0.7, 1.05))], 27, "s")
    shake(f1, 8, 0.02)


@sc("h10")
def h10(N):
    """night surf; a naval cap comes in with the wave"""
    J = sib("j_mincemeat")
    night5(N, 0.34, (0.03, 0.06, 0.15), (0.13, 0.19, 0.33), 1.7, (60, 0, 160))
    from pr5 import stars
    stars(420, 260, 4, 0.55)
    sea((0.05, 0.15, 0.24), (0.02, 0.07, 0.13), 900, 0.30, 0.7, 0.10, (0, 0, -0.05))
    sphere(5.0, (18, 170, 34), EM("MoonE", (0.94, 0.94, 0.86), 1.6), None, 40)
    sd = _mat("BchN", lambda: noise_mat("BchN", (0.30, 0.27, 0.22), (0.46, 0.42, 0.35), 1.6, 0.8, 0.2, 0.8, 16, detail=9))
    V = [(-14 + 28 * i / 90, -6 + 9.0 * j / 34, 0.50 * (1 - j / 34) - 0.22 + 0.03 * math.sin(i * 0.5 + j * 0.3) + 0.05 * math.sin(i * 0.16)) for j in range(35) for i in range(91)]
    mesh("BchN", V, [(j * 91 + i, j * 91 + i + 1, (j + 1) * 91 + i + 1, (j + 1) * 91 + i) for j in range(34) for i in range(90)], sd)
    J.coast(110, 5, 6, 0.40, 0.7)
    w = lambda f: 0.5 - 0.5 * math.cos(2 * math.pi * (f + 6) / 44)  # noqa: E731
    e = J.capp(empty((0, 0, 0), "CapS"), 1.0)
    anim(e, "location", lambda f: (0.05 + 0.02 * w(f), 0.35 - 0.55 * S2(f, 2, 24) + 0.06 * w(f), 0.055 + 0.022 * w(f)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.22 + 0.06 * w(f), 0.10 * math.sin(f * 0.12), 0.5 + 0.30 * S2(f, 1, 30)), 1, None)
    fm = M("FoamW", (0.90, 0.94, 0.98), 0.8)
    r = random.Random(4)
    for k in range(90):                                                      # foam line of the wave
        x = -3.2 + 6.4 * k / 89 + r.uniform(-0.03, 0.03)
        dy, q = 0.12 * math.sin(k * 0.21) + 0.05 * math.sin(k * 0.67), r.uniform(0.025, 0.06)
        o = sphere(q, (0, 0, 0), fm, None, 10, 1.6, 1.0, 0.35)
        anim(o, "location", lambda f, x=x, dy=dy: (x, 0.60 - 0.75 * w(f) + dy, 0.045 + 0.045 * w(f)), 1, None)
    light("SPOT", (1.8, 3.6, 3.4), 260, 0.4, (0.70, 0.82, 1.0), (0, 0, 0.1), 40, 0.8)
    light("AREA", (-1.4, -2.2, 1.6), 16, 1.0, (0.80, 0.86, 1.0), (0, 0, 0.1))
    cam([(1, (0.35, -2.1, 0.62), (0.05, 1.0, 0.36)), (N, (0.12, -1.35, 0.42), (0.05, 1.0, 0.33))], 30, "s")


@sc("h11")
def h11(N):
    """five liars on plinths in the light; the lamps go out one after the other"""
    studio(N, (0.055, 0.050, 0.060), None, True, 0.35)
    f1 = fr("biggest") - 4
    P = [lustig(), sib("b_demara").demara(capt=True) if False else navy("Dem5", 1, True), macg(hatted=True), turk(), ponzi()]
    G_ = [("hips", "present"), ("salute", "down"), ("hips", "chest"), ("table", "waist"), ("up", "hips")]
    w = noise_mat("Plth", (0.52, 0.50, 0.48), (0.66, 0.64, 0.61), 1.6, 0.6, 0.3, 0.1, 9)
    for k, p in enumerate(P):
        x, y = -2.9 + 1.45 * k, 0.45 * abs(k - 2)
        h = 0.45 + 0.13 * k
        box((1.0, 1.0, h), (x, y, h / 2), w, 0.03)
        act(p, N, (x, y), -7 * (k - 2), G_[k][0], G_[k][1], look=(0, -7, 1.6 + h), start=3 + 2 * k, z=h)
        l_ = light("SPOT", (x * 1.05, y - 1.6, 5.2), 700, 0.18, (1.0, 0.90, 0.72), (x, y, 1.1 + h), 21, 0.5)
        t = f1 + 7 * k
        anim(l_.data, "energy", lambda f, t=t: 0 if f >= t else 2700 * (0.35 if t - 2 <= f else 1), 1, None)
    light("AREA", (0, 4.5, 4.2), 200, 3.0, (0.50, 0.62, 1.0), (0, 0, 1.4))
    cam([(1, (0.9, -7.2, 1.9), (0, 0.4, 1.65)), (N, (0, -6.2, 1.8), (0, 0.4, 1.62))], 31, "s")


@sc("h12")
def h12(N):
    """a black figure against a disc of light, and a question mark"""
    studio(N, (0.045, 0.045, 0.05), None, True, 0.25)
    f1 = fr("somebody") - 3
    d = cyl(1.75, 0.06, (0, 3.2, 1.75), EM("Disc", (1.0, 0.74, 0.26), 2.4), (90, 0, 0), None, 80)
    S["look_bloom"], S["look_bloom_th"] = 0.35, 0.9
    P = guy("Who", "suit", dict(), top=("long", (0.02, 0.02, 0.025)), pants=(0.02, 0.02, 0.025), hair=(0.01, 0.01, 0.012), hair_style="fluffy")
    act(P, N, (0, 0.6), 0, [(1, "down"), (fr("very") + 4, "shrug")], [(1, "down"), (fr("very") + 4, "shrug")], look=(0, -7, 1.6), start=4)
    bk = M("Shdw", (0.012, 0.012, 0.015), 0.9, 0.05)
    for o in [P.ob] + list(P.ob.children_recursive) + [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == P.ob for m in o.modifiers)]:
        if getattr(o, "data", None) and hasattr(o.data, "materials"):
            for i in range(len(o.data.materials)):
                o.data.materials[i] = bk
    e = empty((0, 0.1, 1.24), "Qm")
    text("?", (0, 0, 0), 0.60, EM("QmE", (0.98, 0.96, 0.92), 1.6), (90, 0, 0), parent=e, ext=0.03)
    pop(e, f1, 9)
    k = N - f1
    cam([(1, (0.8, -5.4, 1.3), (0, 1.0, 1.35)), (f1, (0.3, -4.2, 1.35), (0, 1.0, 1.30)), (N, (0, -2.7, 1.40), (0, 1.0, 1.30))], 32, "s")


SCENES = SC
