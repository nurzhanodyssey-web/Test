"""Victor Lustig, Paris 1925 and Chicago; the opening shots with the tower."""
from k5 import *
from k5 import _mat


def paris(N, evening=False, ty=62, H=48, trees=True):
    """gravel avenue with trees that leads to the tower"""
    if evening:
        day(N, (66, 0, 38), 2.4, (0.42, 0.50, 0.78), (1.0, 0.80, 0.60), 0.55, (0.86, 0.84, 1.0), (1.0, 0.78, 0.52))
    else:
        day(N, (52, 0, -38), 2.7)
    m = _mat("Gravel5", lambda: noise_mat("Gravel5", (0.70, 0.62, 0.50), (0.82, 0.75, 0.62), 1.6, 0.95, 0.1, 0.5, 34, dist=0.02))
    mesh("Gr", [(-160, -40, 0), (160, -40, 0), (160, 220, 0), (-160, 220, 0)], [(0, 1, 2, 3)], m)
    g = _mat("Lawn5", lambda: noise_mat("Lawn5", (0.24, 0.42, 0.15), (0.40, 0.58, 0.24), 1.2, 0.95, 0.1, 0.8, 26, dist=0.05))
    for sx in (-1, 1):
        box((26, 90, 0.10), (sx * 18.5, 42, 0.05), g, 0.03)
        box((0.25, 90, 0.16), (sx * 5.4, 42, 0.08), M("Kerb5", (0.78, 0.75, 0.68), 0.85), 0.02)
    e = eiffel((0, ty, 0), H)
    wd = noise_mat("Bark5", (0.26, 0.18, 0.11), (0.40, 0.29, 0.19), 5)
    gm = _mat("Leaf5", lambda: noise_mat("Leaf5", (0.20, 0.40, 0.12), (0.42, 0.62, 0.22), 2.4, 0.9, 0.1, 1.0, 6, dist=0.2))
    if trees:
        for k in range(6):
            for sx in (-1, 1):
                blob_tree(sx * (8.4 + 0.3 * (k % 2)), 6 + 8 * k, 1.35, gm, wd, k * 2 + (sx > 0), 2.6)
        for k in range(3):
            for sx in (-1, 1):
                lamp_post((sx * 5.9, 3 + 15 * k, 0), None, 1.0)
    A = Acc()
    for i, x in enumerate((-62, -52, -42, -32, 32, 42, 52, 62)):
        tenement(A, x, ty + 26 + (i % 3), 9.6, 7, 5, 0, f"w{1 + i % 3}", i, "eave")
    A.flush(tmats("paris"))
    clouds5(8, 150, 46, 260, 4, 34)
    return e


def lamp_post(loc, parent=None, s=1.0):
    from pr2 import lamp_post as lp
    return lp(loc, parent, s)


@sc("h1")
def h1(N):
    """he walks towards us with a big smile of the tower behind him"""
    paris(N)
    P = lustig()
    walk(P, N, (0.55, 1.2), 0, 1.0, 1.6, look=lambda f: ((0, -9, 1.7), 0.9))
    cam([(1, (0.0, -5.6, 0.9), (0.0, 12, 5.6)), (N, (0.0, -4.4, 0.75), (0.0, 12, 5.4))], 24, "s")


@sc("h2")
def h2(N):
    """a SOLD board slams onto the tower"""
    paris(N, trees=False)
    f0 = fr("tower")
    e = empty((0, 62 - 9.0, 17), "Tag")
    box((21, 0.6, 7.6), (0, 0, 0), M("Sold5", (0.86, 0.06, 0.07), 0.55), 0.2, parent=e)
    box((19.6, 0.7, 6.2), (0, -0.02, 0), M("SoldW", (0.97, 0.95, 0.90), 0.7), 0.15, parent=e)
    text("SOLD", (0, -0.42, -2.35), 6.6, M("Sold5", (0.86, 0.06, 0.07), 0.55), parent=e)
    k = lambda f: ease(min(1, max(0, (f - 3) / 7)), "s")  # noqa: E731
    anim(e, "location", lambda f: (0, 53 - 22 * (1 - k(f)), 17 + 16 * (1 - k(f))), 1, None)
    anim(e, "rotation_euler", lambda f: (0, -0.14 - 0.9 * (1 - k(f)) + 0.05 * math.sin((f - 10) * 0.9) * math.exp(-max(0, f - 10) / 6), 0), 1, None)
    anim(e, "scale", lambda f: (1 + 1.1 * (1 - k(f)),) * 3, 1, None)
    cam([(1, (3, -14, 1.2), (0, 40, 18)), (N, (1, -8, 1.2), (0, 40, 19))], 24, "s")
    shake(10, 10, 0.5)


@sc("l1")
def l1(N):
    """down the tower to the rust and the avenue"""
    e = paris(N, H=52)
    cam([(1, (15, 4, 20), (0, 62, 36)), (int(N * 0.55), (9, -4, 9), (0, 62, 23)), (N, (3.0, -12, 2.2), (0, 62, 18.5))], 26, "s")


def cafe(N, P, look=None):
    table5((0.0, -0.62, 0), 0.46, 0.70)
    chair5((0, 0.12, 0), 0, None, (0.42, 0.10, 0.10))
    c = empty((0.24, -0.72, 0.70), "Cup")
    lathe([(0.0, 0.0), (0.075, 0.004), (0.078, 0.010), (0.03, 0.012)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), c, 28)
    lathe([(0.022, 0.012), (0.040, 0.040), (0.044, 0.068), (0.040, 0.068), (0.036, 0.042)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), c, 28)
    for k, (x, y) in enumerate(((-2.6, 1.4), (2.5, 2.2), (-3.2, 4.2))):
        table5((x, y, 0), 0.46, 0.70)
        chair5((x + 0.8, y + 0.1, 0), 70 + 20 * k, None, (0.42, 0.10, 0.10))


@sc("l4")
def l4(N):
    """Lustig reads the paper at a cafe table"""
    paris(N, H=50)
    P = lustig()
    cafe(N, P)
    f1 = fr("newspaper")
    hz = lambda f: 1.02 + 0.16 * S2(f, 1, 1)  # noqa: E731
    sit(P, N, (0, 0.10), 0, 0.46, 3.0, look=lambda f: ((0.0, -0.5, 1.02), 0.7), hands=((-0.23, -0.42, 0.70), (0.23, -0.42, 0.70)))
    n = news((0, -0.47, 1.00), 0.52, 0.68, "news.png", None, (-14, 0, 0))
    anim(n, "rotation_euler", lambda f: (math.radians(-14 + 1.4 * math.sin(f * 0.13)), 0, math.radians(1.2 * math.sin(f * 0.09))), 1, None)
    cam([(1, (-2.9, -4.6, 1.9), (0.1, 0.6, 1.35)), (int(N * 0.6), (-1.1, -3.6, 1.45), (0.1, 0, 1.12)), (N, (0.1, -1.75, 1.12), (0.0, 0, 1.02))], 30, "s", dof=5.6)


@sc("l5")
def l5(N):
    """the paper goes down; an idea"""
    paris(N, H=50)
    P = lustig()
    cafe(N, P)
    f1 = fr("idea") - 2
    sit(P, N, (0, 0.10), 0, 0.46, 5.0, look=lambda f: ((0.0, -3.0, 1.15 + 0.5 * S2(f, f1 - 4, f1 + 6)), 0.9), hands=((-0.23, -0.44, 0.60), (0.23, -0.44, 0.60)))
    n = news((0, -0.47, 0.92), 0.52, 0.68, "news.png", None, (-14, 0, 0))
    k = lambda f: S2(f, 3, 15)  # noqa: E731
    anim(n, "location", lambda f: (0, -0.47 - 0.05 * k(f), 0.98 - 0.23 * k(f)), 1, None)
    anim(n, "rotation_euler", lambda f: (math.radians(-14 - 60 * k(f)), 0, 0), 1, None)
    b = bulb5((0.0, 0.05, 1.64), 0.95, f1)
    l_ = light("POINT", (0, -0.35, 1.95), 0, 0.12, (1.0, 0.86, 0.45))
    anim(l_.data, "energy", lambda f: 0 if f < f1 else 26, 1, None)
    cam([(1, (0.0, -2.5, 1.30), (0.0, 0, 1.30)), (N, (0.0, -1.95, 1.34), (0.0, 0, 1.42))], 30, "s", dof=4)


def salon(N, amb=0.42):
    """hotel drawing room, evening light"""
    inside(N, amb, (1.0, 0.92, 0.82))
    fl = _mat("Parq", lambda: checker("Parq", (0.62, 0.42, 0.25), (0.48, 0.30, 0.17), 0.5, 0.25))
    box((14, 12, 0.1), (0, 1, -0.05), fl, 0)
    cr = _mat("Carp", lambda: noise_mat("Carp", (0.46, 0.05, 0.08), (0.58, 0.09, 0.11), 9, 0.95, 0.05, 0.3, 60))
    cyl(2.7, 0.02, (0, 0.4, 0.012), cr, n=72)
    lathe([(2.52, 0.026), (2.60, 0.026)], (0, 0.4, 0), G(), (0, 0, 0), None, 72, cap=False)
    wl = M("WallC", (0.90, 0.84, 0.70), 0.8, 0.15)
    g = G()
    panel_wall(13, 4.2, (0, 5.4, 0), 0, None, 7, wl, wl)
    panel_wall(12, 4.2, (-5.8, 0.4, 0), 90, None, 6, wl, wl)
    panel_wall(12, 4.2, (5.8, 0.4, 0), -90, None, 6, wl, wl)
    for x in (-2.8, 2.8):                                                    # tall windows with the city at dusk
        box((1.5, 0.08, 2.9), (x, 5.34, 1.95), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.02)
        box((1.3, 0.10, 2.7), (x, 5.32, 1.95), EM("Dusk", (0.38, 0.52, 0.86), 1.2), 0)
        for q in (-0.22, 0.22):
            box((0.05, 0.12, 2.7), (x + q, 5.31, 1.95), M("FrW", (0.95, 0.94, 0.90), 0.6), 0)
        for sx in (-1, 1):
            n = 40
            V = [(x + sx * (0.62 + 0.42 * i / n), 5.16 + 0.06 * math.sin(i * 1.6), z) for i in range(n + 1) for z in (0.15, 3.55)]
            mesh("Curt", V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], M("Curt", (0.55, 0.07, 0.10), 0.85))
        box((2.5, 0.10, 0.12), (x, 5.12, 3.6), g, 0.03)
    chandelier((0, 0.4, 3.15), 1.25)
    light("AREA", (0, 0.2, 3.3), 150, 1.8, (1.0, 0.82, 0.58), (0, 0.4, 0.8))
    light("AREA", (-2.6, -3.8, 3.0), 90, 1.6, (1.0, 0.90, 0.78), (0, 0.6, 1.1))
    S["look_bloom"], S["look_bloom_th"] = 0.35, 0.8


def dealers(n=5, only=None):
    """scrap metal dealers in Sunday suits"""
    L = [("suit_tweed", (0.30, 0.25, 0.18), dict(nose=1.2, cheeks=0.9, jaw=0.6), "moustache", 0.8, (0.30, 0.19, 0.10), "bowler"), ("suit_grey", (0.30, 0.31, 0.33), dict(nose=0.6, jaw=0.8, chin=0.6), None, 0.4, (0.55, 0.53, 0.50), None),
         ("suit_brown", (0.24, 0.17, 0.12), dict(nose=1.6, cheeks=-0.6, long=0.8), "moustache", 0.0, (0.08, 0.06, 0.05), None), ("suit_blue", (0.13, 0.18, 0.30), dict(nose=0.2, cheeks=1.2, jaw=0.9), "full", 0.9, (0.42, 0.20, 0.09), None),
         ("suit", (0.10, 0.11, 0.15), dict(nose=0.9, chin=1.0, brow=0.8), None, 0.2, (0.16, 0.10, 0.06), "bowler")]
    out = []
    for k, (t, c, lk, b, bl, h, ht) in enumerate(L[:n]):
        if only is not None and k != only:
            continue
        out.append(suit(f"Deal{k}", c, lk, ht, (0.12, 0.10, 0.09), texd=t, beard=b, belly=bl, hair=h, hair_style=("short", "receding", "short", "fluffy", "short")[k], seed=k + 2))
    return out


@sc("l7")
def l7(N):
    """dealers round a table; he leans in"""
    salon(N)
    table5((0, 0.4, 0), 0.95, 0.74)
    f1 = fr("tells")
    D = dealers()
    A = (-152, -98, -45, 45, 98)
    for k, p in enumerate(D):
        a = math.radians(A[k])
        x, y = 1.36 * math.sin(a), 0.4 - 1.36 * math.cos(a)
        y = 0.4 + 1.36 * math.cos(a) * -1
        face = math.degrees(math.atan2(-x, (y - 0.4)))
        chair5((x, y, 0), face)
        sit(p, N, (x, y), face, 0.46, 2 + 1.7 * k, look=lambda f, x=x: (lerp((-x, -x * 0.2, 1.2), (0.0, 1.5, 1.62), S2(f, f1 - 24 + 3 * abs(x), f1 - 12 + 3 * abs(x))), 0.85))
    P = lustig()
    act(P, N, (0, 1.72), 0, [(1, "waist"), (f1 - 10, "present"), (f1 + 26, "lips")], [(1, "down"), (f1 - 10, "low"), (f1 + 26, "waist")], look=lambda f: ((1.2 * math.sin(f * 0.06), -0.6, 1.25), 0.85), start=4)
    cam([(1, (2.6, -3.4, 2.1), (0, 0.8, 1.1)), (f1 - 8, (0.6, -2.7, 1.75), (0, 0.9, 1.20)), (N, (0.1, -1.5, 1.62), (0, 1.5, 1.50))], 28, "s")


@sc("l8")
def l8(N):
    """in their heads the tower already falls"""
    e = paris(N, True, trees=False)
    f0 = max(4, fr("down") - 12)
    k = lambda f: max(0, (f - f0) / 26) ** 2.2  # noqa: E731
    anim(e, "rotation_euler", lambda f: (0, 0.62 * k(f) + 0.004 * math.sin(f * 2.2) * (f < f0 + 8), 0), 1, None)
    for q, x in enumerate((-9, -3, 4, 10)):
        burst((x, 58, 0.6), f0 + 1 + q, 16, 9.0, 3.4, 46, seed=q, up=0.8, alpha=0.8)
    cam([(1, (0, -20, 1.5), (0, 40, 17)), (N, (0, -14, 1.5), (3, 40, 17))], 25, "s")
    shake(f0, 40, 0.30)


@sc("l10")
def l10(N):
    """finger on the lips"""
    salon(N)
    P = lustig()
    f1 = fr("word") - 6
    act(P, N, (0, 0), 0, [(1, "present"), (f1, "lips")], [(1, "low"), (f1, "down")], look=lambda f: ((0.5 * math.sin(f * 0.07), -5, 1.6), 0.95), start=6)
    index(P, "R")
    cam([(1, (0.55, -2.5, 1.62), (0, 0, 1.42)), (N, (0.0, -1.35, 1.58), (0, 0, 1.52))], 32, "s", dof=3.2)


@sc("l11")
def l11(N):
    """a case full of money slides over"""
    salon(N)
    table5((0, 0, 0), 1.1, 0.74)
    f0 = 3
    k = lambda f: ease(min(1, max(0, (f - f0) / 12)), "s")  # noqa: E731
    c = case5((0, 0, 0.742), 0, None, open_=lambda f: 112 * ease(min(1, max(0, (f - 12) / 9)), "back"))
    anim(c, "location", lambda f: (0.75 - 0.75 * k(f), 0.30 - 0.30 * k(f), 0.742), 1, None)
    P = lustig()
    act(P, N, (0, 1.32), 0, [(1, "waist"), (18, "table")], [(1, "waist"), (18, "table")], look=(0, -0.2, 0.8), start=8)
    cam([(1, (0.5, -1.7, 1.75), (0.1, 0.35, 0.95)), (N, (0.1, -1.45, 1.55), (0.0, 0.5, 1.02))], 26, "s")


@sc("l13")
def l13(N):
    """the owner of nothing in front of his tower; a policeman walks by, he looks the other way"""
    paris(N, H=50)
    f1, f2 = fr("bought"), fr("embarrassed")
    P = dealers(5, 3)[0]
    act(P, N, (-0.35, 0), lambda_face(f1), "hold", [(1, "down"), (f1 - 4, "head"), (f2 + 6, "waist")], look=lambda f: (lerp((0, 30, 26), (-6, -3, 0.9), S2(f, f2, f2 + 10)) if f > f1 else (-0.4, -0.5, 1.1), 0.9), start=5)
    pp = empty((0, 0, 0), "Ctr")
    card(0.27, 0.37, tex("contract.png", 0.9), (0, 0, 0), (90, 0, 0), pp, "Pg", 0.02, 8)
    held(pp, "R", (-0.35, 0), 0, "hold", (0.05, -0.05, 0.13), (-8, 0, 14))
    C = Person("Cop", "police", hair_style="short", beard="moustache")
    q = f2 - 26
    walk(C, N, (3.4 + 0, 2.0), -90, 0.9, 1.6)
    ob = C.ob
    x0 = ob.location.x
    anim(ob, "location", lambda f: (x0 + (3.0 if f < q else 3.0 - 0.02 * (f - q)), ob.location.y, ob.location.z), 1, None)
    cam([(1, (0.5, -2.6, 1.2), (-0.1, 6, 3.9)), (f2 - 10, (0.5, -2.5, 1.35), (0.1, 6, 2.6)), (N, (0.3, -1.9, 1.5), (0.1, 3, 1.72))], 25, "s")


def lambda_face(f1):
    return 0


@sc("l14")
def l14(N):
    """same suit, same tower, same board"""
    paris(N, True)
    f1 = fr("sell") - 3
    s = sign5("FOR SALE", (1.0, 0.4, 0), -8, 1.75, 0.62, size=0.40, post=1.0)
    k = lambda f: ease(min(1, max(0, (f - f1) / 7)), "s")  # noqa: E731
    anim(s, "location", lambda f: (1.0, 0.4, 1.9 * (1 - k(f)) if f >= f1 - 1 else 9), 1, None)
    a = sign5("(AGAIN)", (1.0, 0.36, 1.70), -8, 0.95, 0.30, (0.88, 0.10, 0.10), (0.97, 0.95, 0.90), 0.21, 0)
    pop(a, f1 + 12, 8)
    P = lustig()
    W_ = lustig("L2")
    walk(W_, N, (-3.4, 0.2), 90, 1.25, 1.5, look=lambda f: ((2, -6, 1.6), 0.5))
    act(P, N, (-0.45, 0.2), 10, [(1, "down"), (f1 + 4, "present")], [(1, "down"), (f1 + 4, "present")], look=lambda f: ((0.2, -9, 1.7), 0.95), start=4)
    t = f1 - 12
    blend_walk(W_, P, t, N, (-0.45, 0.2))
    cam([(1, (0.5, -4.8, 1.0), (0.3, 6, 3.6)), (N, (0.4, -3.9, 0.95), (0.35, 6, 3.3))], 25, "s")
    shake(f1 + 7, 8, 0.04)


def blend_walk(W_, P, f0, N, at, d=14):
    """the walking figure W_ hands over to the standing P round frame f0 (both stay the same person)"""
    sc_ = bpy.context.scene
    sc_.frame_set(f0)
    h = W_.bone_world("root")
    dx, dy = at[0] - h.x, at[1] - h.y
    o = W_.ob.location
    W_.ob.location = (o.x + dx * 1.0, o.y + dy, o.z)
    showP(W_, None, f0)
    showP(P, f0)


def office(N, amb=0.30, w=7):
    """dark office, one lamp over the desk, blinds"""
    inside(N, amb, (0.75, 0.84, 1.0))
    room(w, 7, 3.2, M("WallO", (0.30, 0.34, 0.32), 0.9, 0.1), None, None, None, -3.0)
    for k in range(13):
        box((1.9, 0.02, 0.055), (-1.6, 3.92, 1.35 + 0.095 * k), M("Blind", (0.80, 0.76, 0.66), 0.7), 0, (24, 0, 0))
    box((1.9, 0.03, 1.3), (-1.6, 3.97, 1.95), EM("NightB", (0.20, 0.32, 0.66), 1.1), 0)
    desk((0, 0.1, 0), 0, 2.1, 0.95, 0.76)
    l0 = light("SPOT", (0, 0.0, 2.50), 330, 0.12, (1.0, 0.84, 0.60), (0, 0.15, 0.7), 118, 0.8)
    cyl(0.01, 0.6, (0, 0, 2.95), M("Dark", (0.06, 0.06, 0.07), 0.6), n=8)
    lathe([(0.03, 0.12), (0.06, 0.10), (0.24, 0.0), (0.235, -0.005), (0.05, 0.09)], (0, 0, 2.6), M("LampG", (0.06, 0.26, 0.16), 0.25, coat=0.8), (0, 0, 0), None, 40)
    sphere(0.05, (0, 0, 2.60), EM("Blb", (1.0, 0.85, 0.55), 12), None, 16)
    light("AREA", (2.4, -2.8, 2.4), 70, 1.6, (0.62, 0.76, 1.0), (0, 0.6, 1.2))


def boss(name="Boss"):
    """gangster in a cream hat"""
    return suit(name, (0.52, 0.49, 0.42), dict(cheeks=1.3, nosew=1.0, jaw=0.9, lips=0.6, brow=0.7), "fedora", (0.88, 0.84, 0.74), (0.10, 0.10, 0.11), texd="suit_cream", belly=0.8, hair=(0.06, 0.05, 0.05))


@sc("l16")
def l16(N):
    """a safe, a calendar that runs, all of it back"""
    inside(N, 0.42)
    room(6, 6, 3.2, M("WallS", (0.44, 0.52, 0.50), 0.9, 0.1), None, None, None, -3.0)
    light("AREA", (-1.8, -2.6, 2.9), 150, 1.4, (1.0, 0.90, 0.74), (0, 1.0, 0.9))
    light("AREA", (2.2, -1.8, 2.2), 50, 1.2, (0.72, 0.84, 1.0), (0, 1.0, 0.9))
    f1, f2 = fr("waited"), fr("gave")
    e = root((-0.62, 1.4, 0), 0)
    m = M("SafeG", (0.16, 0.24, 0.22), 0.4, coat=0.4)
    for b in (((1.1, 0.06, 1.2), (0, 0.42, 0.6)), ((0.09, 0.85, 1.2), (-0.51, 0, 0.6)), ((0.09, 0.85, 1.2), (0.51, 0, 0.6)), ((1.1, 0.85, 0.09), (0, 0, 0.045)), ((1.1, 0.85, 0.09), (0, 0, 1.155))):
        box(b[0], b[1], m, 0.02, parent=e)
    cash_block((0.66, 0.36, 0.42), (0, 0.05, 0.09), 0, e)
    h = empty((-0.51, -0.43, 0), "Door", e)
    box((1.02, 0.08, 1.06), (0.51, 0, 0.6), m, 0.02, parent=h)
    cyl(0.11, 0.04, (0.51, -0.06, 0.72), ST(), (90, 0, 0), h, 32, bevel=0.006)
    for k in range(3):
        box((0.34, 0.02, 0.025), (0.51, -0.10, 0.42), ST(), 0.008, (0, 60 * k, 0), h)
    anim(h, "rotation_euler", lambda f: (0, 0, math.radians(-112 * (1 - S2(f, 3, 15)) - 112 * S2(f, f2 - 2, f2 + 10))), 1, None)
    c = empty((0.98, 1.95, 1.62), "Cal")                                     # tear-off calendar
    box((0.80, 0.03, 0.92), (0, 0.02, 0), M("CalB", (0.30, 0.18, 0.10), 0.6), 0.01, parent=c)
    n = 8
    for k in range(n):
        q = empty((0, -0.012 * (n - k), 0.42), f"Leaf{k}", c)
        o = card(0.74, 0.84, tex("cal_aug.png", 0.9) if k == n - 1 else M("CalW", (0.96, 0.95, 0.92), 0.9), (0, -0.002, -0.42), (90, 0, 0), q)
        box((0.74, 0.002, 0.18), (0, -0.003, -0.09), M("CalR", (0.77, 0.13, 0.14), 0.8), 0, parent=q)
        if k < n - 1:
            text(str(4 + 8 * k), (0, -0.006, -0.62), 0.44, M("CalI", (0.13, 0.13, 0.15), 0.8), parent=q, ext=0.001)
            t = f1 + (f2 - f1 - 8) * (k + 0.6) / n
            anim(q, "rotation_euler", lambda f, t=t: (-1.9 * S2(f, t, t + 7), 0, 0.5 * S2(f, t, t + 7)), 1, None)
            anim(q, "location", lambda f, t=t, k=k: (0.35 * S2(f, t + 3, t + 14), -0.012 * (n - k) - 0.6 * S2(f, t + 2, t + 12), 0.42 - 2.6 * S2(f, t + 4, t + 16)), 1, None)
            show(q, None, t + 17)
    cam([(1, (-0.4, -1.7, 1.25), (-0.5, 1.4, 0.75)), (f1, (0.1, -1.9, 1.35), (0.1, 1.5, 1.05)), (f2 - 4, (0.3, -1.8, 1.4), (0.3, 1.6, 1.18)), (N, (-0.4, -1.5, 1.2), (-0.45, 1.4, 0.75))], 27, "s")


@sc("l17")
def l17(N):
    """sorry, the deal fell through"""
    office(N)
    B = boss()
    chair((0, 1.0, 0), 0)
    sit(B, N, (0, 0.92), 0, 0.46, 4, look=lambda f: ((-0.6, -1.4, 1.65), 0.9), hands=((-0.36, 0.30, 0.76), (0.36, 0.30, 0.76)))
    P = lustig()
    f1 = fr("deal")
    act(P, N, (-0.75, -1.15), 160, [(1, "chest"), (f1, "shrug")], [(1, "down"), (f1, "shrug")], look=lambda f: ((0, 0.9, 1.25), 0.9), start=3)
    cash_block((0.42, 0.26, 0.16), (0.15, -0.05, 0.76), 8)
    cam([(1, (1.9, -2.5, 1.62), (-0.1, 0.2, 1.22)), (N, (1.45, -2.2, 1.56), (-0.1, 0.2, 1.22))], 28, "s")


@sc("l18")
def l18(N):
    """the boss wipes a tear and pushes five thousand over"""
    office(N)
    B = boss()
    chair((0, 1.0, 0), 0)
    f1 = fr("five") - 6
    ik = lambda f: None  # noqa: E731
    B.mocap("77_02", 1, 2, face=0)
    sit(B, N, (0, 0.92), 0, 0.46, 6, look=lambda f: (lerp((-0.5, -2.4, 1.0), (-0.1, -2.6, 1.3), S2(f, f1, f1 + 10)), 0.9), hands=((-0.30, 0.22, 0.76), (0.30, 0.22, 0.76)))
    h = empty((0, 0, 0), "Heart")
    pts = [(0.16 * math.sin(t) ** 3, (0.13 * math.cos(t) - 0.05 * math.cos(2 * t) - 0.02 * math.cos(3 * t) - 0.01 * math.cos(4 * t))) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    extrude(pts[::-1], 0.09, (0, 0.045, 0), M("Hrt", (0.88, 0.05, 0.10), 0.25, coat=0.7), (90, 0, 0), h, 0.02)
    f0 = fr("touched")
    anim(h, "location", lambda f: (0.42, 0.75, 1.55 + 0.03 * math.sin(f * 0.2)), 1, None)
    anim(h, "scale", lambda f: (max(0.001, (ease((f - f0) / 8, "back") if f > f0 else 0) * (1.1 + 0.12 * max(0, math.sin(f * 0.45)))),) * 3, 1, None)
    s = empty((0, 0, 0), "Pile")
    for i in range(5):
        for j in range(2):
            bundle((-0.09 + 0.18 * j, 0, 0.0142 * i), 0, 1.05, s)
    t5 = text("$5,000", (0, -0.05, 0.10), 0.15, M("GrnT5", (0.08, 0.62, 0.24), 0.5), parent=s, ext=0.012)
    pop(t5, fr("thousand") - 3, 8)
    anim(s, "location", lambda f: (0.0, 0.18 - 0.42 * S2(f, f1, f1 + 14), 0.762), 1, None)
    cam([(1, (0.5, -1.9, 1.45), (0.05, 0.6, 1.22)), (f1, (0.25, -1.7, 1.42), (0.05, 0.6, 1.18)), (N, (0.05, -1.5, 1.50), (0.0, 0.3, 0.98))], 28, "s")


@sc("l19")
def l19(N):
    """out in the corridor he counts it and grins at us"""
    paris(N, True, H=50)
    P = lustig()
    s = empty((0, 0, 0), "Fan")
    for i in range(7):
        q = empty((0, 0, 0), "F", s)
        q.rotation_euler.y = math.radians(-36 + 12 * i)
        card(0.066, 0.156, note_mat(), (0, -0.0015 * i, 0.10), (90, 0, 0), q)
    act(P, N, (0, 0), 0, "hold", "present", look=lambda f: ((0.0, -5, 1.6), 1.0), start=9)
    held(s, "R", (0, 0), 0, "hold", (0.01, -0.05, 0.02), (-6, -6, 0))
    cam([(1, (0.35, -2.7, 1.40), (0.05, 2, 1.75)), (N, (0.1, -1.7, 1.45), (0.02, 2, 1.70))], 28, "s", dof=4)


SCENES = SC
