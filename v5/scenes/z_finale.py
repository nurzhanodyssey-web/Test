"""The finale: the giant phone, a class of students, a click, the liars once more, the whole Earth, and the small print."""
import os as _os
from k5 import *
from k5 import _mat
from lad5 import phone5


def strip_mat(img, spd):
    """running text: the picture moves with the frame number"""
    n = "Run" + img
    m = img_mat(n, _os.path.join(T5, img), 0.3, 0.2, 0.75)
    nt = m.node_tree
    im = next(q for q in nt.nodes if q.type == "TEX_IMAGE")
    im.extension = "REPEAT"
    mp, uv = nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"])
    for l_ in list(im.inputs["Vector"].links):
        nt.links.remove(l_)
    nt.links.new(mp.outputs[0], im.inputs["Vector"])
    d = mp.inputs["Location"].driver_add("default_value", 1).driver
    d.type = "SCRIPTED"
    d.expression = spd
    return m


def phone6(loc, h=2.35, tick=None, press=None, spd="frame*-0.05", parent=None, rz=0):
    """phone5 with running terms, a box that gets its tick and a real button"""
    e = phone5(loc, h, parent)
    e.rotation_euler.z = math.radians(rz)
    k = h * 0.955 / 560.0 * 1.040
    w, z = lambda a: a * k, lambda y: h / 2 + (h * 0.955) * (0.5 - y / 560) * 1.0  # noqa: E731
    ww = h * 0.488 * 0.915
    card(ww * 0.955, z(84) - z(438), strip_mat("ph_body.png", spd), (0, -0.0765, (z(84) + z(438)) / 2), (90, 0, 0), e, "Body")
    for nm, a, b in (("ph_foot0.png", 1, tick), ("ph_foot1.png", tick, None)):
        if tick is None and nm == "ph_foot0.png":
            continue
        o = card(ww * 0.955, z(441) - z(536), _mat("PhF" + nm, lambda nm=nm: img_mat("PhF" + nm, _os.path.join(T5, nm), 0.3, 0.2, 0.75)), (0, -0.0768, (z(441) + z(536)) / 2), (90, 0, 0), e, "Foot")
        show(o, a if a and a > 1 else None, b)
    bl = M("BtnB", (0.10, 0.42, 0.95), 0.35, coat=0.4)
    if tick is not None:
        for o in ():
            pass
    bh = z(490) - z(532)
    q = empty((0, -0.08, (z(490) + z(532)) / 2), "Btn", e)
    b = box((ww * 0.86, 0.07, bh), (0, 0, 0), bl, 0.02, parent=q)
    t = text("AGREE", (0, -0.038, -bh * 0.25), bh * 0.66, M("TkW", (0.98, 0.98, 0.97), 0.4), (90, 0, 0), parent=q, ext=0.003)
    if press:
        anim(q, "location", lambda f: (0, -0.08 + 0.040 * max([0] + [1 - abs(f - p) / 4 for p in press if abs(f - p) < 4]), (z(490) + z(532)) / 2), 1, None)
    return e, z


def cursor(parent=None, s=1.0):
    """the pointing hand of every screen, tip at the origin, front towards -y"""
    e = empty((0, 0, 0), "Curs", parent)
    w, k = M("CurW", (0.98, 0.98, 0.97), 0.4, coat=0.3), M("CurK", (0.04, 0.04, 0.05), 0.5)

    def shape(o):
        P = []
        F = [(-0.10, 0.10, 0.0), (0.13, 0.31, -0.42), (0.34, 0.51, -0.47), (0.54, 0.70, -0.55)]      # fingers x0, x1, top
        for i, (a, b, t) in enumerate(F):
            a, b = a - (o if i == 0 else -0.0 if o == 0 else 0), b + (o if i == 3 else 0)
            r = (b - a) / 2
            c = (a + b) / 2
            for g in np.linspace(math.pi, 0, 9):
                P.append((c + r * math.cos(g), t + o - r + r * math.sin(g)))
        P += [(0.70 + o, -0.95), (0.62 + o, -1.25), (0.52 + o, -1.42), (0.52 + o, -1.62 - o), (-0.10 - o, -1.62 - o), (-0.10 - o, -1.42), (-0.30 - o, -1.18), (-0.52 - o, -0.82 + o * 0.3), (-0.50 - o * 0.6, -0.68 + o), (-0.36, -0.66 + o), (-0.10 - o, -0.92 + o * 2.2)]
        return [(x * s, y * s) for x, y in P]
    for o, d, m, y in ((0.055, 0.16, k, 0.03), (0.0, 0.18, w, 0.0)):
        extrude(shape(o)[::-1], d * s, (0, y * s, 0), m, (90, 0, 0), e, 0.01 * s)
    for x in (0.115, 0.325, 0.525):
        box((0.030 * s, 0.02 * s, 0.34 * s), (x * s, -0.18 * s, -0.86 * s), k, 0.004, parent=e)
    return e


def sky(N):
    ladder(N, (46, 0, -40), None, 2.35)


@sc("z3")
def z3(N):
    """the text races by; tick"""
    f1 = fr("agree") - 1
    sky(N)
    e, z = phone6((0.30, 0, 0.02), 2.35, f1, None, "frame*-0.045", rz=-7)
    P = hero()
    act(P, N, (-1.02, -0.30), 22, [(1, "chest"), (f1 + 4, "shrug")], [(1, "down"), (f1 + 4, "shrug")], look=lambda f: (lerp((0.5, -0.4, 1.3), (-0.3, -6, 1.6), S2(f, f1 - 2, f1 + 7)), 0.95), start=5)
    t = tickmark((0, 0, 0), 0.20)
    t.location = (0.98, -0.35, 1.9)
    pop(t, f1 + 1, 9)
    cam([(1, (0.9, -5.0, 1.5), (-0.1, 0, 1.18)), (N, (0.1, -3.9, 1.35), (-0.15, 0, 1.12))], 32, "s")


def laptop(loc, rz=0, s=1.0, scr=None, col=(0.60, 0.61, 0.64)):
    e = root(loc, rz, s, None, "Lap")
    m = M("LapM", col, 0.35, metal=0.6)
    box((0.34, 0.24, 0.016), (0, 0, 0.008), m, 0.006, parent=e)
    box((0.29, 0.10, 0.004), (0, 0.03, 0.017), M("LapK", (0.10, 0.10, 0.11), 0.6), 0.001, parent=e)
    h = empty((0, 0.12, 0.014), "Hg", e)
    h.rotation_euler.x = math.radians(-16)
    box((0.34, 0.012, 0.23), (0, 0, 0.115), m, 0.006, parent=h)
    box((0.31, 0.004, 0.20), (0, -0.007, 0.118), scr or EM("LapS", (0.72, 0.84, 1.0), 1.3), 0, parent=h)
    return e


STU = [((0.72, 0.20, 0.18), (0.22, 0.26, 0.40)), ((0.20, 0.46, 0.62), (0.16, 0.16, 0.18)), ((0.86, 0.66, 0.20), (0.24, 0.30, 0.46)), ((0.30, 0.52, 0.32), (0.50, 0.42, 0.30)), ((0.52, 0.34, 0.60), (0.20, 0.22, 0.30))]


def student(k):
    c, p = STU[k % 5]
    if k % 2:
        return lady(f"Stu{k}", c, c, ((0.30, 0.16, 0.08), (0.08, 0.06, 0.05), (0.62, 0.42, 0.18))[k // 2 % 3])
    return guy(f"Stu{k}", "worker", dict(nose=0.2 * k, jaw=-0.2, cheeks=0.3), top=("long", c), pants=p, hat=None, hair=((0.14, 0.09, 0.06), (0.46, 0.28, 0.12), (0.08, 0.06, 0.05))[k // 2 % 3], hair_style="fluffy", skin=("light", "tan", "asian")[k // 2 % 3])


@sc("z4")
def z4(N):
    """2016: a lecture hall, a made-up social network on the board, everybody signs up"""
    f1, f2 = fr("invented") - 2, fr("five") - 2
    inside(N, 0.50, (1.0, 0.97, 0.92))
    room(11, 11, 4.0, M("WallC5", (0.74, 0.78, 0.80), 0.85, 0.1), wood("KitF", (0.52, 0.34, 0.20), (0.66, 0.46, 0.29), 0.5, 0.2), M("CeilC", (0.88, 0.88, 0.86), 0.9), None, -5.5)
    light("AREA", (-2.0, 0, 3.8), 260, 2.6, (1.0, 0.97, 0.92), (0, 1.0, 0))
    light("AREA", (2.4, 3.0, 3.8), 170, 2.0, (0.92, 0.96, 1.0), (0, 4.0, 1.2))
    box((4.6, 0.08, 2.0), (0, 5.42, 2.05), M("ScrF", (0.10, 0.10, 0.11), 0.5), 0.02)
    box((4.44, 0.02, 1.86), (0, 5.37, 2.05), EM("ScrW", (0.93, 0.96, 1.0), 1.0), 0)
    e = empty((0, 5.34, 2.05), "Logo")
    b = M("LogoB", (0.12, 0.44, 0.92), 0.4)
    cyl(0.34, 0.03, (-1.55, 0, 0.12), b, (90, 0, 0), e, 40)
    cyl(0.12, 0.04, (-1.55, -0.01, 0.20), M("TkW", (0.98, 0.98, 0.97), 0.4), (90, 0, 0), e, 28)
    lathe([(0.0, 0.0), (0.20, 0.0), (0.19, 0.08), (0.11, 0.15), (0.0, 0.17)], (-1.55, -0.02, -0.10), M("TkW", (0.98, 0.98, 0.97), 0.4), (0, 0, 0), e, 28, sy=0.12)
    text("NameDrop", (0.42, -0.01, 0.0), 0.62, b, (90, 0, 0), parent=e, ext=0.01)
    text("a new social network", (0.42, -0.01, -0.36), 0.22, M("InkD", (0.12, 0.10, 0.09), 0.8), (90, 0, 0), parent=e, ext=0.004)
    pop(e, f1, 9)
    A = suit("Res1", (0.24, 0.30, 0.36), dict(nose=0.6, smile=0.8), hair=(0.30, 0.20, 0.12), beard="full", glasses=True)
    B = lady("Res2", (0.62, 0.22, 0.24), (0.16, 0.16, 0.20), (0.28, 0.14, 0.07), look=dict(nose=-0.3, nosew=-0.5, jaw=-0.5, lips=0.8, smile=0.8))
    act(A, N, (-2.75, 4.2), 14, [(1, "chest"), (f1, "present")], [(1, "down"), (f1, "present")], look=(0, -4, 1.3), start=4)
    act(B, N, (2.75, 4.2), -14, [(1, "waist"), (f1 + 4, "present")], [(1, "waist")], look=(0, -4, 1.3), start=8)
    ms = []
    for k in range(5):
        p = student(k)
        sit(p, 4, (0, 0), 180, 0.46, 3 + 2 * k, look=lambda f, k=k: ((0.1 * (k - 2), 0.55, 0.86), 0.9), hands=((0.12, 0.40, 0.80), (-0.12, 0.40, 0.80)))
        ms.append(frz(p))
    r = random.Random(7)
    wd = wood("DskW", (0.62, 0.46, 0.30), (0.78, 0.62, 0.42), 0.5, 0.2)
    k = 0
    for j, y in enumerate((-2.6, -0.9, 0.8, 2.4)):
        for i in range(6):
            x = -3.7 + 1.48 * i
            box((1.30, 0.56, 0.04), (x, y + 0.55, 0.74), wd, 0.008)
            for sx in (-1, 1):
                box((0.04, 0.5, 0.72), (x + sx * 0.6, y + 0.55, 0.36), M("LegG", (0.30, 0.31, 0.33), 0.5), 0.004)
            laptop((x, y + 0.60, 0.76), r.uniform(-4, 4), 1.0)
            stand(ms[(k * 3 + j) % 5], (x, y, 0), r.uniform(-4, 4))
            box((0.42, 0.42, 0.05), (x, y - 0.02, 0.45), M("ChP", (0.86, 0.40, 0.16), 0.5), 0.02)
            box((0.42, 0.05, 0.34), (x, y - 0.24, 0.78), M("ChP", (0.86, 0.40, 0.16), 0.5), 0.02)
            t = tickmark((x, y + 0.2, 1.62), 0.13, em=0.95)
            pop(t, fr("sign") - 6 + (k * 5) % 22, 7)
            k += 1
    n = empty((0, 2.6, 2.55), "Num")
    cam([(1, (0.4, -1.6, 2.5), (0.0, 5, 1.75)), (f1 + 14, (0.2, -2.6, 2.4), (0.0, 5, 1.65)), (N, (0.0, -5.2, 2.9), (0, 3.4, 1.35))], 26, "s")


@sc("z8")
def z8(N):
    """click"""
    f1 = fr("clicked") + 3
    reset(N)
    world((0.20, 0.50, 0.92), (0.44, 0.70, 0.98), 0.9)
    S["look_vig"] = 0.3
    s = light("SUN", (0, 0, 10), 2.2, 1.5, (1.0, 0.96, 0.90))
    s.rotation_euler = tuple(math.radians(a) for a in (48, 0, -32))
    box((30, 0.2, 20), (0, 1.0, 0), M("WlB", (0.93, 0.95, 0.98), 0.8), 0)
    q = empty((0, 0, 0), "BtnB")
    dn = lambda f: max(0.0, 1 - abs(f - f1) / 4)  # noqa: E731
    box((3.5, 0.42, 1.05), (0, 0, 0), M("BtnB", (0.10, 0.42, 0.95), 0.35, coat=0.4), 0.16, parent=q, seg=6)
    text("AGREE", (0, -0.215, -0.24), 0.72, M("TkW", (0.98, 0.98, 0.97), 0.4), (90, 0, 0), parent=q, ext=0.015)
    anim(q, "location", lambda f: (0, 0.62 + 0.26 * dn(f), 0), 1, None)
    box((3.8, 0.10, 1.32), (0, 0.88, 0), M("BtnR", (0.72, 0.76, 0.82), 0.6), 0.1, seg=5)
    c = cursor(None, 1.05)
    k = lambda f: ease(min(1, max(0, (f - 1) / max(1, f1 - 4))), "s")  # noqa: E731
    anim(c, "location", lambda f: (2.6 - 1.75 * k(f), -0.10 + 0.40 * dn(f), -1.4 + 1.35 * k(f)), 1, None)
    c.rotation_euler = (0, math.radians(-12), 0)
    for i in range(10):
        a = 2 * math.pi * i / 10
        o = tube([(1.02 * math.cos(a) * 2.0, 0.3, 0.98 * math.sin(a)), (1.22 * math.cos(a) * 2.0, 0.3, 1.22 * math.sin(a))], 0.045, M("RayY", (1.0, 0.74, 0.16), 0.5), None, 10)
        show(o, f1, f1 + 7)
    cam([(1, (0.5, -6.2, 0.5), (0.15, 0.4, -0.05)), (N, (0.2, -5.2, 0.3), (0.12, 0.4, -0.05))], 33, "s")
    shake(f1, 6, 0.03)


@sc("z9")
def z9(N):
    """Lustig behind piles of letters, one more gets its stamp"""
    A = sib("a_lustig")
    A.office(N, 0.42)
    P = lustig()
    f1 = fr("fake") - 2
    st_ = [(1, ((0.12, 0.46, 1.14), 1.0, (-0.2, 0.7, -0.6), (0, 0, -1))), (f1, ((0.12, 0.50, 0.93), 1.0, (-0.2, 0.7, -0.6), (0, 0, -1))), (f1 + 7, ((0.12, 0.46, 1.14), 1.0, (-0.2, 0.7, -0.6), (0, 0, -1))), (f1 + 14, ((0.12, 0.50, 0.93), 1.0, (-0.2, 0.7, -0.6), (0, 0, -1)))]
    act(P, N, (0, 0.86), 0, st_, [(1, "table")], look=lambda f: (lerp((0.0, 0.1, 0.8), (0.1, -4, 1.5), S2(f, f1 + 12, f1 + 20)), 0.95), start=4)
    s = empty((0, 0, 0), "Stp")
    lathe([(0.0, 0.0), (0.045, 0.0), (0.045, 0.02), (0.014, 0.04), (0.012, 0.09), (0.024, 0.115), (0.020, 0.14), (0.0, 0.145)], (0, 0, 0), wood("HndW2", (0.50, 0.28, 0.12), (0.70, 0.44, 0.22), 0.4, 0.4), (0, 0, 0), s, 24)
    held(s, "R", (0, 0.86), 0, st_, (0.01, -0.10, -0.12))
    r = random.Random(3)
    for k, (x, y, n) in enumerate(((-0.72, 0.05, 26), (-0.45, 0.28, 15), (0.50, 0.20, 20), (0.80, 0.0, 34))):
        for i in range(n):
            box((0.235, 0.13, 0.006), (x + r.uniform(-0.012, 0.012), y + r.uniform(-0.01, 0.01), 0.763 + 0.0065 * i), M(f"Env{i % 3}", ((0.93, 0.90, 0.82), (0.88, 0.84, 0.74), (0.96, 0.94, 0.88))[i % 3], 0.9), 0.001, (0, 0, r.uniform(-7, 7)))
    e = card(0.32, 0.44, tex("letter.png", 0.9), (-0.12, 0.02, 0.763), (0, 0, 4))
    cam([(1, (0.7, -2.2, 1.65), (0, 0.5, 1.12)), (N, (0.25, -1.55, 1.50), (0, 0.5, 1.14))], 29, "s")
    shake(f1, 5, 0.012)


@sc("z10")
def z10(N):
    """the giant with the model of his country, now with its name"""
    H = sib("h_hook")
    P, L = H.isle_giant(N)
    f1 = fr("fake") - 2
    act(P, N, (0.55, 2.7), -6, [(1, "give"), (f1, "present")], [(1, "give"), (f1, "present")], look=lambda f: (lerp((0.2, 0, 0.4), (0.3, -6, 1.7), S2(f, f1 - 4, f1 + 6)), 0.9), start=4, z=0.10)
    r = random.Random(2)
    for o in L:
        t = 2 + int(r.uniform(0, 16))
        s = tuple(o.scale)
        if o.name.startswith("Isl"):
            continue
        anim(o, "scale", lambda f, t=t, s=s: tuple(v * max(0.001, ease(min(1, max(0, (f - t) / 9)), "back")) for v in s), 1, None)
    sg = sign5("POYAIS", (-0.9, -1.0, 0.12), 6, 1.7, 0.55, (0.95, 0.92, 0.80), (0.10, 0.40, 0.24), 0.42, 0.75)
    pop(sg, f1 + 2, 9)
    cam([(1, (1.4, -5.6, 2.6), (0.1, 0.6, 0.95)), (N, (0.5, -4.8, 2.1), (0.0, 0.6, 1.00))], 30, "s")


@sc("z11")
def z11(N):
    """the submarine runs past us in bright daylight"""
    J = sib("j_mincemeat")
    day(N, (52, 0, -40), 2.7, (0.28, 0.56, 0.92), (0.88, 0.94, 0.98), 0.60)
    sea((0.06, 0.32, 0.44), (0.03, 0.16, 0.28), 900, 0.32, 0.9, 0.12)
    clouds5(6, 200, 40, 280, 5, 36, 0.9)
    e = J.sub5((-8.5, 12.5, 0), 74, 1.0, (0.26, 0.30, 0.33))
    anim(e, "location", lambda f: (-8.5 + 0.13 * f, 12.5 - 0.036 * f, -0.10 + 0.06 * math.sin(f * 0.11)), 1, None)
    anim(e, "rotation_euler", lambda f: (0.012 * math.sin(f * 0.10), 0.015 * math.sin(f * 0.08), math.radians(74)), 1, None)
    ms = [stander(J.tommy(1, "Sl1") if False else navy("Sl1", 1, True), 0, start=3, R="salute"), stander(navy("Sl2", 2, True), 20, start=6)]
    stand(ms[0], (0.0, -0.9, 2.1), 0, 0.78, e)
    stand(ms[1], (0.05, 0.35, 2.1), 20, 0.78, e)
    wake(e, 14.0, 2.0, 22, 4, 0.6)
    for k in range(8):
        plume((0, 0, 0), (0.02, -0.02, 0.05), 0.5, 0.35, 16, 1, None, (0.95, 0.98, 1.0), 2.2, k, 0.7, 0.6, src=(lambda f: (-8.5 + 0.13 * f + 6.9, 12.5 - 0.036 * f - 1.9, 0.15)), g=0.006) if k == 0 else None
    cam([(1, (2.2, -1.0, 1.6), (0.0, 12, 1.9)), (N, (2.0, 0.6, 1.5), (0.6, 12, 1.9))], 27, "s")


@sc("z12")
def z12(N):
    """close: a thumb comes in and presses AGREE"""
    sky(N)
    f1 = fr("one") + 3
    e, z = phone6((0, 0, 0.02), 2.35, None, (f1,), "frame*-0.03")
    t = empty((0, 0, 0), "Thmb")
    sk = _mat("ThSk", lambda: noise_mat("ThSk", (0.86, 0.60, 0.46), (0.92, 0.67, 0.53), 5, 0.5, 0.35, 0.12, 60, dist=0.004))
    c = crv([(0, 0, 0), (0.06, -0.02, -0.05), (0.17, -0.10, -0.13), (0.36, -0.24, -0.27), (0.60, -0.36, -0.50), (0.92, -0.46, -0.86)], 6)
    n = len(c)
    rs = [0.030, 0.062, 0.084, 0.098, 0.107, 0.112, 0.115, 0.117, 0.118, 0.117, 0.114, 0.111, 0.108, 0.106, 0.106, 0.108, 0.113, 0.118, 0.123, 0.127, 0.131, 0.136, 0.141, 0.146, 0.152, 0.158, 0.163, 0.168, 0.172, 0.176, 0.18]
    rs = [float(np.interp(i / (n - 1), np.linspace(0, 1, len(rs)), rs)) for i in range(n)]
    tube(c, 0.1, sk, t, 28, rs=rs)
    sphere(0.031, c[0], sk, t, 20)
    nl = sphere(0.085, (0.110, -0.155, -0.045), M("NailP", (0.97, 0.80, 0.74), 0.22, coat=0.7), t, 28, 1.05, 0.30, 0.80, rot=(-36, 28, -38))
    for q in (0.0, 0.035):                                                   # creases of the knuckle
        k_ = int(n * 0.47)
        p = Vector(c[k_]) + (Vector(c[k_ + 1]) - Vector(c[k_])) * (q / 0.035)
        d = (Vector(c[k_ + 1]) - Vector(c[k_])).normalized()
        u = d.orthogonal().normalized()
        v = d.cross(u)
        rr = rs[k_] * 0.997
        tube([tuple(p + (u * math.cos(a) + v * math.sin(a)) * rr) for a in np.linspace(0, 6.283, 41)[:-1]], 0.0035, M("ThCr", (0.76, 0.48, 0.36), 0.7), t, 6, closed=True)
    sl = crv([(0.80, -0.43, -0.72), (1.10, -0.50, -1.10), (1.5, -0.55, -1.6)], 6)
    hd = _mat("HdY", lambda: noise_mat("HdY", (0.92, 0.58, 0.10), (0.98, 0.66, 0.16), 30, 0.95, 0.1, 0.3, 200))
    tube(sl, 0.25, hd, t, 28, rs=[0.215 + 0.012 * i for i in range(len(sl))])
    tube([tuple(Vector(sl[0]) + (Vector((0.62, 0.55, 0.55)).normalized() * 0)) , sl[1], sl[2]], 0.25, _mat("HdY2", lambda: noise_mat("HdY2", (0.84, 0.50, 0.07), (0.92, 0.58, 0.11), 40, 0.95, 0.1, 0.4, 260)), t, 28, rs=[0.232, 0.236, 0.232])
    zb = (z(490) + z(532)) / 2
    k = lambda f: ease(min(1, max(0, (f - 3) / max(4, f1 - 7))), "s")  # noqa: E731
    dn = lambda f: S2(f, f1 - 4, f1) * (1 - 0.6 * S2(f, f1 + 3, f1 + 8))  # noqa: E731
    anim(t, "location", lambda f: (0.16 + 0.75 * (1 - k(f)), -0.30 + 0.135 * dn(f), zb + 0.0 - 0.55 * (1 - k(f)) + 0.03), 1, None)
    tk = tickmark((0, 0, 0), 0.24)
    tk.location = (-0.05, -0.30, 1.20)
    pop(tk, f1 + 4, 8)
    cam([(1, (0.1, -3.6, 1.05), (0.12, 0, 0.92)), (N, (-0.05, -2.7, 0.80), (0.08, 0, 0.72))], 33, "s")
    shake(f1, 6, 0.012)


@sc("z13")
def z13(N):
    """the Earth from space; ticks pop up on every continent"""
    night5(N, 0.35, (0.01, 0.015, 0.05), (0.01, 0.015, 0.05), 2.6, (64, 0, -40))
    from pr5 import stars, earth
    stars(700, 260, 4, 0.55)
    e = empty((0, 0, 0), "Wrld")
    earth((0, 0, 0), 2.0, (0.35, 0, 0), e, False)
    anim(e, "rotation_euler", lambda f: (0, 0, 0.010 * f), 1, None)
    r = random.Random(5)
    n = 170
    for k in range(n):
        z = r.uniform(-0.75, 0.92)
        a = r.uniform(math.pi * 0.88, math.pi * 2.12)
        c = math.sqrt(1 - z * z)
        d = Vector((c * math.cos(a), c * math.sin(a), z))
        q = empty(tuple(d * 2.06), "Tk", e)
        q.rotation_mode = "QUATERNION"
        q.rotation_quaternion = d.to_track_quat("-Y", "Z")
        t = tickmark((0, 0, 0), r.uniform(0.065, 0.125), q, em=0.9)
        f0 = int(3 + (N * 0.80) * (k / n) ** 0.62)
        pop(q, f0, 7)
        for o in t.children:
            show(o, f0)
    cam([(1, (0.6, -7.6, 0.9), (0, 0, 0.1)), (N, (0.0, -5.9, 0.5), (0, 0, 0.1))], 32, "s")


@sc("z15")
def z15(N):
    """he leans back into the picture"""
    sky(N)
    f1 = fr("one") - 3
    P = hero()
    act(P, N, (0, 0), 6, [(1, "down"), (f1, "pointup")], "down", look=lambda f: ((-0.1, -5, 1.55), 0.95), start=5)
    index(P)
    e = empty((0, 0, 0), "In")
    P.ob.parent = e
    anim(e, "location", lambda f: (-1.9 * (1 - ease(min(1, max(0, (f - 1) / 11)), "back")), 0, 0), 1, None)
    anim(e, "rotation_euler", lambda f: (0, 0.20 * (1 - ease(min(1, max(0, (f - 3) / 13)), "back")), 0), 1, None)
    cam([(1, (0.1, -2.25, 1.52), (0.05, 0, 1.44)), (N, (0.05, -1.85, 1.52), (0.02, 0, 1.46))], 33, "s")


def subbtn(loc, s=1.0, parent=None):
    """red button with a play sign"""
    q = empty(loc, "Sbt", parent)
    box((2.3 * s, 0.26 * s, 0.62 * s), (0, 0, 0), M("SubR", (0.88, 0.05, 0.06), 0.35, coat=0.5), 0.10 * s, parent=q, seg=6)
    text("SUBSCRIBE", (0.13 * s, -0.135 * s, -0.115 * s), 0.33 * s, M("TkW", (0.98, 0.98, 0.97), 0.4), (90, 0, 0), parent=q, ext=0.008 * s)
    return q


def bell(loc, s=1.0):
    e = empty(loc, "Bell")
    lathe([(0.0, 0.50), (0.05, 0.50), (0.06, 0.44), (0.17, 0.36), (0.22, 0.16), (0.25, 0.03), (0.33, -0.05), (0.33, -0.09), (0.0, -0.09)], (0, 0, 0), G(), (0, 0, 0), e, 40).scale = (s,) * 3
    sphere(0.075 * s, (0, 0, -0.12 * s), G(), e, 20)
    return e


@sc("z16")
def z16(N):
    """a red button as big as he is; the bell rings"""
    sky(N)
    f1, f2 = fr("agreed") - 4, fr("subscribe") + 2
    P = hero()
    act(P, N, (-1.35, -0.1), 14, [(1, "waist"), (f1, "shrug"), (f2, "waist")], [(1, "waist"), (f1, "present"), (f2, "point")], look=lambda f: (lerp((-0.4, -6, 1.6), (0.7, -0.2, 1.4), S2(f, f1, f1 + 8) * (1 - S2(f, f2 + 6, f2 + 14))), 0.95), start=5)
    q = subbtn((0.62, 0.15, 1.20), 0.92)
    dn = lambda f: max(0.0, 1 - abs(f - f2 - 6) / 4)  # noqa: E731
    k = lambda f: ease(min(1, max(0, (f - f1) / 12)), "back")  # noqa: E731
    anim(q, "location", lambda f: (0.62, 0.15 + 0.14 * dn(f), 3.6 - 2.4 * k(f)), 1, None)
    c = cursor(None, 0.42)
    g = lambda f: S2(f, f2 - 10, f2 + 2)  # noqa: E731
    anim(c, "location", lambda f: (2.4 - 1.25 * g(f), -0.22 + 0.14 * dn(f), 0.2 + 0.90 * g(f)), 1, None)
    b = bell((0.62, 0.15, 1.78), 0.95)
    pop(b, f2 + 7, 8)
    anim(b, "rotation_euler", lambda f: (0, 0.42 * math.sin((f - f2 - 8) * 0.95) * math.exp(-max(0, f - f2 - 8) / 16) if f > f2 + 8 else 0, 0), 1, None)
    confetti((0.62, 0.2, 1.4), f2 + 6, 90, 3, 3.2, 1.2, 60)
    cam([(1, (-0.5, -4.6, 1.5), (-0.5, 0, 1.30)), (f1 + 8, (0.1, -4.7, 1.5), (0.02, 0, 1.28)), (N, (0.0, -4.1, 1.45), (0.05, 0, 1.30))], 32, "s")


@sc("z17")
def z17(N):
    """the terms are long: the paper runs from his hands over the floor to our feet; the last line is marked"""
    sky(N)
    f1 = fr("terms") - 6
    P = hero()
    g = ((0.16, 0.40, 1.30), 1.0, (-0.3, 0.5, 0.8), (-0.8, 0.2, 0.3))
    act(P, N, (0, 1.4), 0, [(1, g)], [(1, g)], look=lambda f: (lerp((0, -0.6, 0.1), (0.05, -5, 1.6), S2(f, f1 - 4, f1 + 6)), 0.95), start=5)
    w = 0.62
    pt = crv([(0, 0.95, 1.52), (0, 0.93, 1.05), (0, 0.90, 0.40), (0, 0.72, 0.045), (0, 0.2, 0.012), (0, -1.0, 0.012), (0, -2.6, 0.012)], 9)
    L, uvs, V = 0, [], []
    for i, p in enumerate(pt):
        if i:
            L += (Vector(p) - Vector(pt[i - 1])).length
        V += [(-w / 2, p[1], p[2]), (w / 2, p[1], p[2])]
        uvs += [(0, -L / (w * 354 / 238)), (1, -L / (w * 354 / 238))]
    m = img_mat("LongT", _os.path.join(T5, "ph_body.png"), 0.85, 0.1)
    next(q for q in m.node_tree.nodes if q.type == "TEX_IMAGE").extension = "REPEAT"
    mesh("Strip", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pt) - 1)], m, uv=uvs)
    box((w, 0.36, 0.004), (0, -2.42, 0.014), M("StrW", (0.985, 0.985, 0.98), 0.85), 0)
    hl = box((w - 0.04, 0.17, 0.004), (0, -2.42, 0.0165), M("HlY", (1.0, 0.86, 0.16), 0.8), 0, origin="c")
    anim(hl, "scale", lambda f: (max(0.001, S2(f, f1, f1 + 10)), 1, 1), 1, None)
    anim(hl, "location", lambda f: (-(w - 0.04) / 2 * (1 - S2(f, f1, f1 + 10)), -2.42, 0.0165), 1, None)
    text("99. You will subscribe.", (0, -2.445, 0.0195), 0.062, M("InkD", (0.12, 0.10, 0.09), 0.8), (0, 0, 0), ext=0.0006)
    cyl(0.055, w + 0.01, (0, -2.66, 0.055), M("StrW", (0.985, 0.985, 0.98), 0.85), (0, 90, 0), None, 32)
    cam([(1, (0.9, -3.3, 1.75), (0.0, 0.9, 1.10)), (int(N * 0.42), (0.5, -3.5, 1.30), (0, -0.4, 0.55)), (N, (0.05, -3.35, 0.92), (0, -2.36, 0.05))], 30, "s")


SCENES = SC
