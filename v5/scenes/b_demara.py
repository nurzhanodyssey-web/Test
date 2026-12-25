"""Ferdinand Demara, surgeon without a school: ship, sickbay, cabin, breakfast, interview."""
from k5 import *
from k5 import _mat

GOWN = (0.42, 0.66, 0.62)


def demara(name="Demara", gown=False, capt=True, **k):
    lk = dict(cheeks=1.3, jaw=0.8, nosew=0.9, nose=0.4, chin=0.5, smile=k.pop("smile", 0.5))
    if gown:
        p = guy(name, "suit", lk, top=("long", GOWN), pants=GOWN, hair=(0.10, 0.07, 0.05), hair_style="short", belly=0.8, fingers=0.4, **k)
        return hat(p, "skull", GOWN, None)
    p = guy(name, "suit", lk, top=("jacket", "suit_navy"), pants=(0.06, 0.07, 0.13), hair=(0.10, 0.07, 0.05), hair_style="short", belly=0.8, fingers=0.4, **k)
    return hat(p, "peaked", (0.94, 0.94, 0.93)) if capt else p


def warship(loc=(0, 0, 0), rz=0, s=1.0):
    M("FunC", (0.44, 0.46, 0.49), 0.5)
    c = cruiser(loc, rz, s)
    flagpole((0, 5.6, 0.9), 1.5, 0.9, None, (0.93, 0.93, 0.91), cross=(0.78, 0.10, 0.12), parent=c, amp=0.10)
    return c


@sc("d2")
def d2(N):
    """warship on a grey sea, a small boat full of men comes alongside"""
    day(N, (58, 0, -40), 1.9, (0.46, 0.56, 0.68), (0.80, 0.84, 0.86), 0.65)
    sea((0.10, 0.26, 0.32), (0.04, 0.13, 0.19), 900, 0.30, 0.9, 0.16)
    c = warship((3.0, 26, -0.6), 62, 2.2)
    anim(c, "location", lambda f: (3.0 - 0.012 * f, 26, -0.6 + 0.12 * math.sin(f * 0.06)), 1, None)
    anim(c, "rotation_euler", lambda f: (0.012 * math.sin(f * 0.05), 0.02 * math.sin(f * 0.045), math.radians(62)), 1, None)
    funnel_smoke((0.42, 0.42, 0.43), 1.5, (1.5, 0.6, 1.1), 0.3, 60, 0.5, 2.2, None) if False else None
    b = rowboat((-2.2, 7.5, -0.35), 58, 0.62, num="", col=(0.40, 0.42, 0.40))
    P = [guy(f"W{k}", "worker", dict(nose=0.3 * k), top=("long", (0.36, 0.37, 0.24)), pants=(0.30, 0.31, 0.22), hat=None, hair=(0.08, 0.06, 0.05), skin=("asian", "light", "asian")[k], seed=k) for k in range(3)]
    ms = []
    for k, p in enumerate(P):
        p.fur("band", (0.94, 0.93, 0.90), 1.70, 1.66, 0.092, 0.100, "head", 2, 0.6) if hasattr(p, "fur") else None
        sit(p, 4, (0, 0), 0, 0.46, 3 + k, look=lambda f: ((0, -1, 1.0), 0.6), hands=((-0.2, -0.35, 0.62), (0.2, -0.35, 0.62)))
        ms.append(frz(p))
    r = random.Random(4)
    for k, (x, y) in enumerate(((-0.55, -2.6), (0.55, -2.3), (0.0, -1.3), (-0.6, -0.2), (0.6, 0.1), (0.0, 1.2), (-0.5, 2.4), (0.5, 2.7))):
        stand(ms[k % 3], (x, y, 0.26), r.uniform(-60, 60), 1.35, b)
    anim(b, "location", lambda f: (-2.2 + 0.010 * f, 7.5 + 0.012 * f, -0.30 + 0.08 * math.sin(f * 0.09)), 1, None)
    anim(b, "rotation_euler", lambda f: (0.03 * math.sin(f * 0.08), 0.05 * math.sin(f * 0.07 + 1), math.radians(58)), 1, None)
    clouds5(7, 170, 34, 320, 5, 44, 0.8)
    cam([(1, (-5.4, -2.6, 2.2), (0.0, 14, 2.2)), (N, (-3.4, -1.2, 1.7), (0.4, 14, 2.4))], 28, "s")


def sick(N, amb=0.45, beds=((-2.5, 1.7), (2.5, 1.7), (-2.5, 4.1), (2.5, 4.1)), table=True, occupied=True, sway=True):
    """sickbay of the ship: grey steel walls, portholes, lamps on chains"""
    inside(N, amb, (0.92, 0.97, 1.0))
    room(7.6, 9.0, 2.75, M("WallN", (0.66, 0.74, 0.74), 0.6, 0.2), _mat("LinoN", lambda: checker("LinoN", (0.60, 0.66, 0.64), (0.40, 0.48, 0.48), 0.6, 0.25, 0)), M("CeilN", (0.78, 0.84, 0.84), 0.7), None, -3.2)
    for x in (-2.4, 0.0, 2.4):
        cyl(0.27, 0.07, (x, 5.77, 1.72), ST(0.35), (90, 0, 0), None, 36, bevel=0.02)
        cyl(0.20, 0.09, (x, 5.76, 1.72), EM("SeaB", (0.46, 0.66, 0.86), 1.4), (90, 0, 0), None, 32)
    for x in (-3.72, 3.72):
        for z in (2.35, 2.52):
            tube([(x, -3, z), (x, 5.7, z)], 0.05, M("Pipe5", (0.82, 0.84, 0.82), 0.4), None, 12)
    for y in (0.0, 3.4):
        q = empty((0, y, 2.72), "Sw")
        cyl(0.008, 0.36, (0, 0, -0.18), ST(), parent=q, n=8)
        lathe([(0.03, -0.34), (0.08, -0.37), (0.26, -0.48), (0.255, -0.485), (0.06, -0.38)], (0, 0, 0), M("LpE", (0.93, 0.93, 0.90), 0.4, coat=0.4), (0, 0, 0), q, 36)
        sphere(0.055, (0, 0, -0.46), EM("Blb5", (1.0, 0.92, 0.76), 10), q, 16)
        l_ = light("POINT", (0, 0, -0.60), 80, 0.12, (1.0, 0.93, 0.82))
        l_.parent = q
        if sway:
            anim(q, "rotation_euler", lambda f, y=y: (0, 0.12 * math.sin(f * 0.075 + y), 0), 1, None)
    light("AREA", (0, -2.8, 2.5), 90, 2.0, (0.92, 0.97, 1.0), (0, 1.5, 0.9))
    if occupied:
        p = guy("Wd", "worker", dict(nose=0.4, cheeks=-0.4, smile=-0.5, btilt=-0.6), top=("long", (0.40, 0.42, 0.30)), hat=None, hair=(0.06, 0.05, 0.04), skin="asian")
        q = guy("We", "worker", dict(nose=0.9, smile=-0.5, btilt=-0.6), top=("long", (0.34, 0.36, 0.26)), hat=None, hair=(0.20, 0.12, 0.07))
        for o in (p, q):
            o.fur("band", (0.95, 0.94, 0.91), 1.705, 1.665, 0.094, 0.104, "head", 2, 0.6)
        ms = [stander(p, 0, start=3), stander(q, 0, start=5)]
        for k, (x, y) in enumerate(beds):
            bed((x, y, 0), 90 if x > 0 else -90, None, 0, (0.40, 0.44, 0.34), 0.30, 0.20)
            sx = 1 if x > 0 else -1
            e = empty((x - sx * 0.76, y, 0.80), "Ly")
            e.rotation_euler = (0, 0, 0)
            m = stand(ms[k % 2], (0, 0, 0), 0, 0.98, e)
            e.rotation_euler = (math.radians(-90), 0, math.radians(-90 * sx))
    return None


@sc("d3")
def d3(N):
    sick(N)
    cam([(1, (0.0, -2.9, 1.9), (0, 3.4, 0.9)), (N, (0.0, -0.9, 1.6), (0, 4.2, 0.85))], 24, "s")
    shake(1, N, 0.012)


@sc("d4")
def d4(N):
    """every head turns to the man in the middle"""
    sick(N, occupied=False)
    f1 = fr("looks") - 4
    A = ((-1.15, 0.2, 60), (1.15, 0.2, -60), (-1.75, -1.0, 100), (1.75, -1.0, -100))
    for k, (x, y, a) in enumerate(A):
        p = navy(f"Cr{k}", k, k % 2 == 0)
        act(p, N, (x, y), a * 0.45, look=lambda f, x=x, k=k: (lerp((x * 2.2, -4, 1.0), (0, 1.9, 1.62), S2(f, f1 + 2 * k, f1 + 9 + 2 * k)), 0.95), start=2 + 2 * k)
    D = demara()
    act(D, N, (0, 1.9), 0, [(1, "waist"), (f1 + 22, "chest")], "waist", look=lambda f: ((1.6 * math.sin(f * 0.13) * (f > f1 + 6), -3, 1.55), 0.95), start=5)
    cam([(1, (0.0, -3.0, 1.70), (0, 1.9, 1.35)), (f1 + 8, (0.0, -2.6, 1.68), (0, 1.9, 1.38)), (N, (0.0, 0.30, 1.62), (0, 1.9, 1.56))], 26, "s")


@sc("d6")
def d6(N):
    """he shrugs at us"""
    sick(N)
    D = demara(smile=0.9)
    act(D, N, (0, 0.2), 0, [(1, "down"), (4, "shrug")], [(1, "down"), (4, "shrug")], look=lambda f: ((0, -5, 1.62), 1.0), start=5)
    cam([(1, (0.0, -1.7, 1.55), (0, 0.2, 1.42)), (N, (0.0, -1.45, 1.55), (0, 0.2, 1.44))], 30, "s", dof=4)


def cabin(N):
    inside(N, 0.26, (0.80, 0.88, 1.0))
    room(4.2, 4.6, 2.5, M("WallN2", (0.50, 0.60, 0.60), 0.6, 0.2), wood("CabF", (0.28, 0.17, 0.10), (0.40, 0.26, 0.16), 0.5, 0.2), M("CeilN2", (0.62, 0.70, 0.70), 0.7), None, -2.4)
    cyl(0.30, 0.07, (-1.1, 2.17, 1.55), M("Brass5", (0.80, 0.60, 0.26), 0.3, metal=1.0), (90, 0, 0), None, 36, bevel=0.02)
    cyl(0.22, 0.09, (-1.1, 2.16, 1.55), EM("NSea", (0.12, 0.22, 0.42), 1.0), (90, 0, 0), None, 32)
    for z in (1.35, 1.72):
        box((1.35, 0.24, 0.03), (0.85, 2.05, z), wood("CabS", (0.36, 0.22, 0.13), (0.50, 0.33, 0.20), 0.5, 0.2), 0.004)
        r = random.Random(int(z * 10))
        x = 0.24
        while x < 1.42:
            w = r.uniform(0.03, 0.07)
            box((w, 0.17, r.uniform(0.20, 0.28)), (x + w / 2, 2.05, z + 0.14), M(f"Bk{r.randrange(5)}", ((0.55, 0.12, 0.12), (0.12, 0.26, 0.42), (0.16, 0.36, 0.22), (0.66, 0.50, 0.24), (0.30, 0.20, 0.36))[r.randrange(5)], 0.6), 0.004)
            x += w + 0.004
    desk((0, 0.0, 0), 0, 1.7, 0.8, 0.76)
    l_ = light("SPOT", (0.62, -0.10, 1.42), 95, 0.06, (1.0, 0.84, 0.58), (0.02, 0.05, 0.8), 110, 0.8)
    lathe([(0.10, 0), (0.10, 0.015), (0.015, 0.03), (0.012, 0.42)], (0.66, 0.12, 0.76), M("Brass5", (0.80, 0.60, 0.26), 0.3, metal=1.0), (0, 0, 0), None, 24)
    lathe([(0.04, 0.10), (0.15, 0.0), (0.145, -0.004), (0.035, 0.09)], (0.62, 0.04, 1.20), M("LampG", (0.06, 0.30, 0.18), 0.25, coat=0.8), (14, -10, 0), None, 32)
    light("AREA", (-1.6, -2.0, 2.2), 34, 1.4, (0.70, 0.82, 1.0), (0, 0.4, 1.1))


@sc("d8")
def d8(N):
    """into the cabin, the textbook opens"""
    cabin(N)
    f1 = fr("opens")
    D = demara(capt=True, smile=0.0)
    chair((0, 0.86, 0), 0)
    sit(D, N, (0, 0.80), 0, 0.46, 4, look=lambda f: ((0, -0.1, 0.8), 0.9), hands=((-0.30, 0.10, 0.80), (0.30, 0.10, 0.80)))
    e = root((0, -0.08, 0.765), 180)                                         # the cover swings open
    b = book5((0, 0, 0), 0, 1.0, e)
    show(b, f1 + 5)
    c = M("BkC", (0.12, 0.26, 0.42), 0.6, coat=0.2)
    q = root((0, 0, 0), 0, 1, e)
    box((0.33, 0.45, 0.075), (0.16, 0, 0.038), c, 0.008, parent=q)
    h = empty((0, 0, 0.078), "Hg", q)
    box((0.33, 0.45, 0.012), (0.16, 0, 0), c, 0.004, parent=h)
    text("HOW TO", (0.16, 0.06, 0.007), 0.066, G(), (0, 0, 0), parent=h, ext=0.002)
    text("OPERATE", (0.16, -0.03, 0.010), 0.066, G(), (0, 0, 0), parent=h, ext=0.002)
    anim(h, "rotation_euler", lambda f: (0, -math.pi * 0.98 * S2(f, f1 - 4, f1 + 6), 0), 1, None)
    show(q, None, f1 + 6)
    cam([(1, (1.5, -2.2, 1.9), (0, 0.4, 1.0)), (f1 - 6, (0.35, 1.25, 1.95), (0.0, -0.05, 0.78)), (N, (0.05, 0.75, 1.65), (0.0, -0.08, 0.78))], 26, "s")


@sc("d9")
def d9(N):
    """eyes race along the lines, pages fly"""
    cabin(N)
    D = demara(capt=True, smile=-0.6)
    chair((0, 0.86, 0), 0)
    e = root((0, 0.10, 0.93), 0)
    e.rotation_euler = (math.radians(56), 0, math.radians(180))
    c = M("BkC", (0.12, 0.26, 0.42), 0.6, coat=0.2)
    for sx in (-1, 1):
        box((0.31, 0.44, 0.02), (sx * 0.155, 0, 0), c, 0.004, (0, sx * 10, 0), e)
        box((0.29, 0.41, 0.03), (sx * 0.150, 0, 0.024), M("PgW", (0.94, 0.91, 0.83), 0.9), 0.006, (0, sx * 10, 0), e)
    q = empty((-0.155, 0.02, -0.012), "Tt", e)
    q.rotation_euler = (math.radians(180), math.radians(10), math.radians(180))
    text("HOW TO", (0, 0.02, 0.014), 0.066, G(), (0, 0, 0), parent=q, ext=0.002)
    text("OPERATE", (0, -0.07, 0.030), 0.066, G(), (0, 0, 0), parent=q, ext=0.002)
    for k in range(6):
        t = 3 + 7 * k
        q = empty((0, 0, 0.045), "Fl", e)
        card(0.28, 0.40, M("PgW", (0.94, 0.91, 0.83), 0.9), (0.14, 0, 0), (0, 0, 0), q)
        anim(q, "rotation_euler", lambda f, t=t: (0, -math.pi * S2(f, t, t + 6), 0), 1, None)
        show(q, t, t + 7)
    light("AREA", (0.5, -0.9, 1.9), 26, 0.5, (1.0, 0.88, 0.68), (0, 0.6, 1.25))
    sit(D, N, (0, 0.80), 0, 0.46, 4, look=lambda f: ((0.60 * math.sin(f * 0.75), -0.05, 1.16), 1.0), hands=((-0.27, 0.12, 0.84), (0.27, 0.12, 0.84)))
    cam([(1, (0.25, -1.55, 1.40), (0.0, 0.5, 1.22)), (N, (0.0, -1.10, 1.42), (0.0, 0.5, 1.27))], 30, "s", dof=5)


@sc("d10")
def d10(N):
    """the door opens and he walks out in a gown, hands up"""
    sick(N, occupied=False, beds=())
    box((1.24, 0.12, 2.16), (0, 1.52, 1.08), M("DrF", (0.44, 0.52, 0.52), 0.5), 0.02)
    f0 = 3
    for sx in (-1, 1):
        box((2.3, 0.10, 2.75), (sx * 1.76, 1.55, 1.375), M("WallN", (0.66, 0.74, 0.74), 0.6, 0.2), 0)
    box((1.5, 0.10, 0.62), (0, 1.55, 2.45), M("WallN", (0.66, 0.74, 0.74), 0.6, 0.2), 0)
    bpy.data.objects.remove(bpy.data.objects[[o.name for o in bpy.data.objects if o.type == "MESH" and any(m and m.name.startswith("DrF") for m in o.data.materials)][0]])
    for sx in (-1, 1):
        h = empty((sx * 0.61, 1.55, 0), "Dr")
        box((0.60, 0.05, 2.12), (-sx * 0.305, 0, 1.07), M("DrW", (0.90, 0.92, 0.90), 0.5), 0.01, parent=h)
        cyl(0.13, 0.055, (-sx * 0.305, 0, 1.55), M("DrG", (0.30, 0.40, 0.44), 0.1), (90, 0, 0), h, 28)
        anim(h, "rotation_euler", lambda f, sx=sx: (0, 0, sx * math.radians(100) * (S2(f, f0, f0 + 9) - 0.12 * math.sin(max(0, f - f0 - 9) * 0.35) * math.exp(-max(0, f - f0 - 9) / 14) * (f > f0 + 9))), 1, None)
    D = demara(gown=True, smile=0.3)
    walk(D, N, (-0.30, 2.3), 0, 0.8, 1.6, look=lambda f: ((0, -6, 1.6), 1.0))
    sc_ = bpy.context.scene
    T = []
    for f in range(1, N + 3):
        sc_.frame_set(f)
        w_ = D.bone_world("root")
        T.append((w_.x, w_.y))
    mk = lambda s: hand(s, lambda f: T[min(len(T) - 1, max(0, int(f) - 1))], 0, [(1, ((0.17, 0.26, 1.36), 1.0, (-0.05, 0.05, 1.0), (-0.2, 1.0, 0)))])  # noqa: E731
    walk(D, N, (-0.30, 2.3), 0, 0.8, 1.6, look=lambda f: ((0, -6, 1.6), 1.0), ik={"R": mk("R"), "L": mk("L")})
    cam([(1, (0.0, -2.9, 1.25), (0, 1.5, 1.25)), (N, (0.0, -1.9, 1.35), (0, 1.0, 1.38))], 27, "s")


def optable(patient=True):
    box((0.70, 2.0, 0.10), (0, 0, 0.86), ST(0.3), 0.03)
    box((0.30, 0.5, 0.80), (0, 0, 0.42), ST(0.35), 0.04)
    if patient:
        V, F = [], []
        n, k = 26, 40
        for i in range(k + 1):
            for j in range(n + 1):
                x, y = -0.62 + 1.24 * j / n, -1.05 + 1.85 * i / k
                z = 0.93 + 0.20 * math.exp(-(x / 0.23) ** 2) * (1.0 if y > -0.2 else 0.75) + 0.008 * math.sin(x * 23 + y * 11)
                if abs(x) > 0.38:
                    z -= (abs(x) - 0.38) * 2.6
                V.append((x, y, z))
        F = [(i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j) for i in range(k) for j in range(n)]
        mesh("Drape", V, F, M("Drp", (0.36, 0.62, 0.58), 0.9), solid=0.01, sub=1)


@sc("d11")
def d11(N):
    """one operation after another: three beds, three quick looks"""
    sick(N, occupied=False, beds=())
    optable()
    D = demara(gown=True, smile=0.0)
    act(D, N, (-0.72, 0.1), 90, [(1, ((0.10, 0.52, 1.18), 1.0, (-0.2, 1.0, -0.2), (0, 0, -1.0)))], [(1, ((0.14, 0.48, 1.16), 1.0, (-0.2, 1.0, -0.2), (0, 0, -1.0)))], look=lambda f: ((0.05, 0.1 + 0.2 * math.sin(f * 0.3), 1.05), 1.0), start=6)
    p = navy("Nrs", 1, False)
    act(p, N, (0.80, 0.25), -90, "give", "waist", look=(0.0, 0.1, 1.1), start=3)
    q = navy("Nr2", 2, False)
    act(q, N, (0.30, 1.55), 0, "waist", "waist", look=(0.0, 0.1, 1.1), start=8)
    light("SPOT", (0, 0, 2.6), 160, 0.3, (1.0, 0.98, 0.92), (0, 0, 0.9), 60, 0.6)
    third = max(6, N // 3)
    C = [((1.9, -2.2, 2.0), (0, 0.2, 1.1)), ((-0.2, -2.6, 1.5), (0, 0.4, 1.15)), ((0.2, -0.9, 2.45), (0, 0.15, 0.95))]
    K = []
    for i, (l_, t) in enumerate(C):
        a, b = 1 + i * third, (i + 1) * third if i < 2 else N
        K += [(a, l_, t), (b, tuple(x * 0.94 for x in l_), t)]
    cam(K, 28, "s")


@sc("d12")
def d12(N):
    """the bullet drops into a steel dish, right beside a little model heart"""
    reset(N)
    world((0.10, 0.26, 0.28), (0.36, 0.62, 0.62), 0.45, (0.9, 0.98, 1.0))
    S["look_vig"] = 0.5
    f1 = fr("bullet")
    f2 = fr("heart") - 2
    card(6, 4, M("Drp", (0.36, 0.62, 0.58), 0.9), (0, 0, 0), (0, 0, 0))
    n = 60
    lathe([(0.0, 0.010), (0.24, 0.010), (0.27, 0.030), (0.300, 0.10), (0.318, 0.104), (0.316, 0.110), (0.292, 0.106), (0.262, 0.036), (0.235, 0.018), (0.0, 0.018)], (-0.16, 0, 0), ST(0.16), (0, 0, 0), None, 96)
    e = empty((0, 0, 0), "Bul")
    lathe([(0.0, 0.0), (0.036, 0.0), (0.038, 0.01), (0.038, 0.085), (0.030, 0.125), (0.014, 0.150), (0.0, 0.156)], (0, 0, -0.078), M("Brz", (0.72, 0.42, 0.20), 0.22, metal=1.0), (0, 0, 0), e, 40)

    def fall(f):
        t = f - f1
        if t < 0:
            return (-0.16, 0, 0.95)
        z = 0.95 - 0.012 * t * t * 1.4
        if z > 0.06:
            return (-0.16, 0, z)
        t0 = math.sqrt(0.89 / 0.0168)
        u = t - t0
        b = 0.16 * abs(math.sin(u * 0.42)) * math.exp(-u / 6)
        return (-0.16 + 0.05 * (1 - math.exp(-u / 9)), 0.03 * (1 - math.exp(-u / 9)), 0.056 + b)
    anim(e, "location", fall, 1, None)
    t0 = f1 + math.sqrt(0.89 / 0.0168)
    anim(e, "rotation_euler", lambda f: (math.radians(90) * S2(f, t0, t0 + 5), 0, 0.5 + 0.9 * (1 - math.exp(-max(0, f - t0) / 9))), 1, None)
    for sx, a in ((-1, 0), (1, 1)):                                          # forceps hold it, then let go
        q = empty((-0.16, 0, 1.04), "Fc")
        tube([(sx * 0.044, 0, -0.10), (sx * 0.050, 0, -0.02), (sx * 0.026, 0, 0.12), (sx * 0.05, 0, 0.55)], 0.013, ST(0.18), q, 12)
        anim(q, "rotation_euler", lambda f, sx=sx: (0, -sx * 0.16 * S2(f, f1 - 3, f1), 0), 1, None)
        anim(q, "location", lambda f: (-0.16, 0, 1.04 + 0.7 * S2(f, f1 + 6, f1 + 20)), 1, None)
    h = empty((0.42, 0.10, 0.19), "Ht")
    pts = [(0.17 * math.sin(t) ** 3, (0.14 * math.cos(t) - 0.053 * math.cos(2 * t) - 0.02 * math.cos(3 * t) - 0.01 * math.cos(4 * t))) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
    extrude(pts[::-1], 0.10, (0, 0.05, 0), M("HtR", (0.86, 0.06, 0.10), 0.22, coat=0.8), (90, 0, 0), h, 0.03)
    anim(h, "scale", lambda f: (1 + 0.07 * max(0, math.sin(f * 0.52)) ** 3 + 0.05 * max(0, math.sin(f * 0.52 - 0.9)) ** 3,) * 3, 1, None)
    light("AREA", (-0.8, -1.2, 1.9), 34, 0.7, (1.0, 0.97, 0.92), (0, 0, 0))
    light("AREA", (1.2, 0.6, 1.4), 22, 0.6, (0.70, 0.84, 1.0), (0, 0, 0))
    cam([(1, (0.25, -1.55, 0.78), (0.0, 0, 0.42)), (f1 + 10, (0.12, -1.35, 0.66), (0.05, 0, 0.20)), (N, (0.22, -1.10, 0.52), (0.12, 0.0, 0.13))], 34, "s", dof=8)


@sc("d13")
def d13(N):
    """everybody sits up in bed: thumbs up"""
    sick(N, occupied=False, beds=())
    r = random.Random(3)
    for k, (x, y) in enumerate(((-2.0, 1.2), (0.0, 1.9), (2.0, 1.2), (-1.05, 3.8), (1.05, 3.8))):
        bed((x, y, 0), 0, None, 62, (0.40, 0.44, 0.34), 0.0, 0.14)
        p = guy(f"Pt{k}", "worker", dict(nose=0.3 * k, smile=1.2, cheeks=0.5), top=("long", (0.88, 0.90, 0.92)), hat=None, hair=(0.06, 0.05, 0.04) if k % 2 else (0.24, 0.15, 0.08), skin=("asian", "light")[k % 2], seed=k)
        p.fur("band", (0.95, 0.94, 0.91), 1.705, 1.665, 0.094, 0.104, "head", 2, 0.6)
        t = 2 + 3 * k
        e_ = [(1, "waist"), (t + 5, "up")]
        act(p, N, (x, y + 0.30), 0, e_, "up" if k in (1, 4) else "down", look=lambda f, x=x: ((x * 0.3, -5, 1.5), 0.9), start=2 + k, z=-0.36)
    cam([(1, (0.0, -2.4, 1.75), (0, 2.0, 1.05)), (N, (0.0, -1.9, 1.65), (0, 2.0, 1.08))], 25, "s")


@sc("d15")
def d15(N):
    """the real Dr Cyr reads the news about himself at breakfast"""
    inside(N, 0.55, (1.0, 0.96, 0.88))
    room(6, 6, 2.9, M("WallK", (0.90, 0.80, 0.56), 0.8, 0.1), wood("KitF", (0.52, 0.34, 0.20), (0.66, 0.46, 0.29), 0.5, 0.2), None, None, -3.0)
    box((1.5, 0.08, 1.2), (-1.3, 2.94, 1.75), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.02)
    box((1.32, 0.10, 1.02), (-1.3, 2.92, 1.75), EM("Morn", (0.72, 0.88, 1.0), 1.5), 0)
    box((0.05, 0.12, 1.02), (-1.3, 2.91, 1.75), M("FrW", (0.95, 0.94, 0.90), 0.6), 0)
    box((1.5, 0.45, 0.9), (1.5, 2.7, 0.45), M("KitC", (0.55, 0.72, 0.66), 0.5), 0.02)
    box((1.54, 0.49, 0.04), (1.5, 2.7, 0.92), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.008)
    light("AREA", (-1.8, -2.4, 2.7), 130, 1.4, (1.0, 0.93, 0.80), (0, 0.3, 1.0))
    light("AREA", (2.2, -1.6, 2.2), 45, 1.4, (0.80, 0.90, 1.0), (0, 0.3, 1.0))
    table5((0, -0.05, 0), 0.72, 0.74, cloth=(0.86, 0.30, 0.28))
    chair5((0, 0.86, 0), 0, col=(0.30, 0.44, 0.40))
    lathe([(0.0, 0.0), (0.13, 0.004), (0.15, 0.016)], (0.36, -0.36, 0.745), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), None, 32)
    for dx in (-0.03, 0.05):
        sphere(0.036, (0.36 + dx, -0.36, 0.77), M("Yolk", (0.98, 0.66, 0.08), 0.25, coat=0.5), None, 16, 1, 1, 0.5)
    c = empty((-0.36, -0.40, 0.745), "Cup")
    lathe([(0.030, 0.0), (0.042, 0.03), (0.046, 0.085), (0.042, 0.085), (0.038, 0.03), (0.0, 0.012)], (0, 0, 0), M("CupB", (0.24, 0.42, 0.66), 0.25, coat=0.6), (0, 0, 0), c, 28)
    f1 = fr("found")
    P = guy("Cyr", "suit", dict(nose=1.1, jaw=0.2, cheeks=0.1, long=0.4, smile=-0.7, btilt=-0.7), top=("jacket", "suit_grey"), pants=(0.30, 0.31, 0.33), hair=(0.22, 0.15, 0.09), hair_style="receding", glasses=True)
    P.mocap("77_02", 1, 2, face=0)
    n = news((0, 0.12, 1.06), 0.50, 0.66, "news_cyr.png", None, (-12, 0, 0))
    k = lambda f: S2(f, f1, f1 + 9)  # noqa: E731
    anim(n, "location", lambda f: (0, 0.13 - 0.10 * k(f), 1.16 - 0.34 * k(f)), 1, None)
    anim(n, "rotation_euler", lambda f: (math.radians(-12 - 40 * k(f)), 0, 0), 1, None)
    sit(P, N, (0, 0.80), 0, 0.46, 4, look=lambda f: (lerp((0, -0.2, 1.1), (0, -6, 1.45), S2(f, f1 + 16, f1 + 24)), 0.95), hands=((-0.24, 0.16, 0.74), (0.24, 0.16, 0.74)))
    P.lids(-16)
    cam([(1, (0.5, -2.6, 1.55), (0, 0.4, 1.10)), (f1 + 4, (0.15, -1.75, 1.35), (0, 0.4, 1.16)), (N, (0.05, -1.25, 1.36), (0, 0.4, 1.24))], 30, "s")


@sc("d18")
def d18(N):
    """in an armchair opposite a reporter: rascality"""
    inside(N, 0.55, (1.0, 0.92, 0.84))
    room(7, 7, 3.2, M("WallB", (0.32, 0.20, 0.17), 0.8, 0.1), _mat("Parq", lambda: checker("Parq", (0.62, 0.42, 0.25), (0.48, 0.30, 0.17), 0.5, 0.25)), None, None, -3.2)
    cyl(1.9, 0.02, (0, 0.4, 0.012), M("CarpB", (0.16, 0.30, 0.36), 0.95), n=72)
    light("SPOT", (-1.8, -2.4, 3.0), 760, 0.4, (1.0, 0.90, 0.74), (0.4, 0.4, 1.0), 62, 0.6)
    light("AREA", (2.6, -1.8, 2.2), 42, 1.4, (0.70, 0.82, 1.0), (0, 0.4, 1.0))
    for x, rz in ((0.62, -24), (-0.86, 40)):
        e = root((x, 0.55, 0), rz)
        m = M(f"Arm{x > 0}", (0.52, 0.14, 0.12) if x > 0 else (0.30, 0.36, 0.30), 0.7)
        box((0.78, 0.74, 0.30), (0, 0, 0.29), m, 0.06, parent=e, seg=4)
        box((0.78, 0.20, 0.86), (0, 0.34, 0.62), m, 0.08, parent=e, seg=4)
        for sx in (-1, 1):
            box((0.16, 0.74, 0.50), (sx * 0.38, 0, 0.40), m, 0.06, parent=e, seg=4)
    f1 = fr("rascality") - 5
    D = demara(capt=False, smile=1.1)
    a = math.radians(-24)
    pos = lambda x0, y0, dx, dy, an: (x0 + dx * math.cos(an) - dy * math.sin(an), y0 + dx * math.sin(an) + dy * math.cos(an))  # noqa: E731
    sit(D, N, (0.62, 0.50), -24, 0.46, 5, look=lambda f: (lerp((-1.0, -0.4, 1.35), (0.1, -4.5, 1.45), S2(f, f1 - 3, f1 + 6)), 0.95), hands=((*pos(0.62, 0.50, -0.36, -0.34, a), 0.70), (*pos(0.62, 0.50, 0.36, -0.34, a), 0.70)))
    R_ = lady("Rep", (0.20, 0.34, 0.46), (0.20, 0.34, 0.46), (0.36, 0.18, 0.08))
    sit(R_, N, (-0.86, 0.50), 40, 0.46, 7, look=lambda f: ((0.6, 0.4, 1.25), 0.95), hands=((*pos(-0.86, 0.50, -0.14, -0.40, math.radians(40)), 0.66), (*pos(-0.86, 0.50, 0.14, -0.40, math.radians(40)), 0.66)))
    n = empty((*pos(-0.86, 0.50, 0.02, -0.44, math.radians(40)), 0.80), "Pad")
    box((0.17, 0.24, 0.02), (0, 0, 0), M("PgW", (0.94, 0.91, 0.83), 0.9), 0.003, (30, 0, 40), n)
    cam([(1, (0.2, -3.0, 1.55), (-0.05, 0.5, 0.98)), (f1, (0.3, -2.5, 1.45), (0.2, 0.5, 1.02)), (f1 + 12, (0.25, -1.35, 1.32), (0.58, 0.4, 1.18)), (N, (0.28, -1.15, 1.32), (0.58, 0.4, 1.20))], 28, "s")


SCENES = SC
