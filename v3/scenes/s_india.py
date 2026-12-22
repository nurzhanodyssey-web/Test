"""India: the biggest theft of all."""
from lad import *
from pr2 import _mat
from s_hook import _studio
from s_hatton import dark, lamp
from s_antwerp import beam

BR = ["India", "Pakistan", "Bangladesh"]


def _flat_sea(col=(0.50, 0.72, 0.88), size=90):
    bpy.ops.mesh.primitive_plane_add(size=size)
    o = bpy.context.object
    o.data.materials.append(_mat(f"SeaF{col}", lambda: noise_mat(f"SeaF{col}", tuple(c * 0.97 for c in col), col, 0.6, 0.55, 0.3)))
    return o


def souvenir(N):
    """the diamond on the map; then the whole land lights up"""
    sc = reset(N)
    world((0.62, 0.80, 0.93), (0.50, 0.72, 0.88), 0.75)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.42, 0.35, 0.82
    _flat_sea()
    lo, la, k = 79.5, 22.5, 0.30
    wl = _mat("LandW", lambda: noise_mat("LandW", (0.90, 0.91, 0.90), (0.96, 0.96, 0.95), 1.4, 0.8, 0.2, 0.08, 30))
    ne = ["Siachen Glacier", "Nepal", "Bhutan", "China", "Myanmar", "Sri Lanka", "Afghanistan", "Iran", "Thailand", "Tajikistan", "Turkmenistan", "Uzbekistan", "Kyrgyzstan", "Oman", "Laos", "Cambodia", "Vietnam", "Malaysia", "United Arab Emirates", "Kazakhstan", "Mongolia", "Indonesia"]
    relief(ne, lo, la, k, 0.16, wl, min_area=0.5)
    gm, nt, b = new_mat("LandG", 0.45, 0.4)
    c0, c1 = srgb((0.42, 0.88, 0.42)), srgb((1.0, 0.74, 0.16))
    f0, f1 = 62, 92
    for f, c in ((1, c0), (f0, c0), (f1, c1)):
        b.inputs["Base Color"].default_value = (*c, 1)
        b.inputs["Base Color"].keyframe_insert("default_value", frame=f)
    b.inputs["Emission Color"].default_value = (*srgb((1.0, 0.62, 0.10)), 1)
    for f, e in ((1, 0.0), (f0, 0.0), (f1, 0.55)):
        b.inputs["Emission Strength"].default_value = e
        b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    r = relief(BR, lo, la, k, 0.30, gm, min_area=0.2)
    anim(r, "scale", lambda f: (1, 1, 1 + 0.9 * ease((f - f0) / (f1 - f0), "back")))
    # the stone, near Lahore
    c = math.cos(math.radians(la))
    dx, dy = (74.35 - lo) * c * k, (31.55 - la) * k
    hz = lambda f: 0.30 * (1 + 0.9 * ease((f - f0) / (f1 - f0), "back"))  # noqa: E731
    d = diamond((dx, dy, 0.52), 0.24, (20, 0, 10), None, 7, (0.93, 0.96, 1.0), 1.18)
    anim(d, "location", lambda f: (dx, dy, hz(f) + 0.19 + 0.012 * math.sin(f / 7)))
    anim(d, "rotation_euler", lambda f: (math.radians(20), 0, math.radians(10 + 1.6 * f)))
    for q, (a, z, s, f_) in enumerate(((0.10, 0.62, 0.30, 10), (-0.14, 0.56, 0.24, 24), (0.02, 0.44, 0.24, 36))):
        sparkle((dx + a, dy - 0.26, z), s, f_, 14)
    # treasure appears all over the country
    rnd = random.Random(5)
    pts = [(77.2, 28.6), (88.3, 22.6), (90.4, 23.8), (80.3, 13.1), (72.9, 19.1), (78.5, 17.4), (81.0, 26.8), (85.1, 25.6), (75.8, 23.2), (73.0, 26.3), (76.6, 12.3), (84.0, 20.6), (70.8, 22.6), (68.4, 26.4), (79.1, 21.1), (72.0, 30.6), (77.5, 15.2), (82.6, 23.4)]
    for q, (o_, a_) in enumerate(pts):
        x, y = (o_ - lo) * c * k, (a_ - la) * k
        e = empty((x, y, 0), "Loot")
        e.scale = (1.75,) * 3
        z0 = 0.0
        kind = q % 3
        if kind == 0:
            for w in range(5):
                gold_bar(((w % 3 - 1) * 0.085 if w < 3 else (w - 3.5) * 0.085, 0, 0.036 * (w // 3)), 90, 1.0, e)
        elif kind == 1:
            for w in range(9):
                an, r_ = rnd.uniform(0, 6.28), rnd.uniform(0, 0.11)
                cyl(0.045, 0.014, (r_ * math.cos(an), r_ * math.sin(an), 0.010 + 0.013 * (w // 2)), G(), (rnd.uniform(-8, 8), rnd.uniform(-8, 8), 0), e, 24, bevel=0.003)
        else:
            sk = M("Sack", (0.70, 0.55, 0.34), 0.95, 0.1)
            for w in range(3):
                sphere(0.075, ((w - 1) * 0.12, 0.03 * (w % 2), 0.055), sk, e, 18, 1, 0.8, 0.75)
        fr = 66 + 2 * (q % 12)
        anim(e, "location", lambda f, x=x, y=y, fr=fr: (x, y, hz(f) + 0.005 + 1.2 * max(0.0, 1 - (f - fr) / 8) ** 2))
        show(e, fr)
        for o in e.children_recursive:
            show(o, fr)
    light("SUN", (0, 0, 10), 2.3, 3, (1, 0.97, 0.92)).rotation_euler = (math.radians(38), 0, math.radians(-38))
    track("dia", (dx, dy, 1.0))
    track("ind", ((78.5 - lo) * c * k, (20.5 - la) * k, 0.7))
    cam([(1, (dx + 0.35, dy - 1.85, 1.35), (dx, dy, 0.42)), (46, (dx + 0.28, dy - 2.2, 1.65), (dx + 0.05, dy, 0.40)), (92, (0.4, -8.4, 7.4), (0.15, -0.95, 0.2)), (N, (0.2, -8.8, 8.0), (0.10, -0.95, 0.2))], 33, "s")


def big64(N):
    """the column under his feet goes through the sky"""
    lad(N, "koh", ["shoe", "chair", "koh"], energy=2.25)
    x = X["koh"] + 12
    f0 = 82
    T = 60.0

    def H(f):
        if f < 60:
            return 0.35
        return 0.35 + 352 * ease((f - 60) / 104)
    b = box((9, 9, 1), (x, 0, 0), flat_mat("G64", GREEN, 0.5, 0.25), 0.0, origin="b")
    anim(b, "scale", lambda f: (1, 1, H(f)))
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=5.0, face=-26, at=(x, -1.5), inplace=True, look=lambda f: ((x - 16, -4, 9 if f < 64 else H(f) - 14 * ease((f - 64) / 20)), 0.9))
    z0 = P.ob.location.z
    anim(P.ob, "location", lambda f: (x, -1.5, z0 + H(f)))
    for z, n, s in ((55, 14, 6.0), (105, 16, 9), (170, 18, 12), (250, 18, 16), (338, 24, 20)):
        puffs(n, (x - 85, x + 85, 14 + 1.6 * s, 110), z, s, None, int(z))    # big cards turn to the camera: far enough behind, or they cut the tower
        if s < 13:
            puffs(3, (x - 52, x - 24, 2, 10), z, s * 0.7, None, int(z) + 1)
            puffs(3, (x + 24, x + 52, 2, 10), z, s * 0.7, None, int(z) + 2)
    track("feet", b, (0, -4.5, 1.0))
    track("man", P.ob, (0, 0, 2.0))
    K = [(1, (x - 1.5, -14.5, 2.4), (x - 1.0, 0, 1.6)), (56, (x - 1.0, -13.0, 2.2), (x - 0.6, 0, 1.5))]
    for f in range(64, N + 3, 6):
        t = ease((f - 60) / 70, "s")
        h = H(f)
        K.append((f, (x - 1.0 - 9 * t, -13.0 - 37 * t, 2.2 + h - 0.35 + 9.0 * t), (x - 0.6, 0, 1.4 + h - 0.35 - 2.6 * t)))
    cam(K, 31, "s", drift=0.006)


def us_gdp(N):
    """US economy next to the $64 trillion block"""
    ladder(N, energy=2.3)
    k = 0.135
    lo, la = -96.5, 38.0
    f0 = 26
    h1, h2 = 4.4, 9.4                                                    # 30 against 64
    bl = flat_mat("BlueU", (0.20, 0.42, 0.86), 0.5, 0.25)
    A = lambda f: 0.02 + h1 * ease((f - 2) / 18, "io")  # noqa: E731
    B_ = lambda f: 0.02 + h2 * ease((f - 14) / 40, "io")  # noqa: E731
    b1 = box((4.6, 3.4, 1), (-3.6, 0, 0), bl, 0.0, origin="b")
    anim(b1, "scale", lambda f: (1, 1, A(f)))
    e = empty((-3.6, 0, 0), "US")
    e.rotation_euler.x = math.radians(90)
    anim(e, "location", lambda f: (-3.6, -0.1, A(f) + 1.13))
    relief(["United States of America"], lo, la, 0.080, 0.16, flat_mat("NvU", (0.10, 0.20, 0.52), 0.5, 0.3), e, min_area=300, bevel=0.0)
    b2 = box((4.6, 3.4, 1), (3.2, 0, 0), flat_mat("G64", GREEN, 0.5, 0.25), 0.0, origin="b")
    anim(b2, "scale", lambda f: (1, 1, B_(f)))
    e2 = empty((3.2, 0, 0), "IN")
    e2.rotation_euler.x = math.radians(90)
    anim(e2, "location", lambda f: (3.2, -0.1, B_(f) + 1.50))
    relief(BR, 79.5, 22.5, 0.100, 0.16, flat_mat("GoF", (0.98, 0.70, 0.12), 0.4, 0.5), e2, min_area=0.4, bevel=0.0)
    ink = flat_mat("Ink", (0.03, 0.03, 0.035), 0.6)
    for x, H, s, m, f_ in ((-3.6, A, "$30t", flat_mat("InkW", (0.97, 0.97, 0.98), 0.6), 8), (3.2, B_, "$64t", ink, 22)):
        o = text(s, (x, -1.712, 0), 1.25, m, ext=0.006)
        anim(o, "location", lambda f, x=x, H=H: (x, -1.712, H(f) - 1.6))
        show(o, f_)
    P = Person("Man", "tshirt", fingers=0.2)
    P.mocap("77_02", 1, N + 2, start=3.0, face=170, at=(-0.35, -4.2), inplace=True, look=lambda f: ((-3.6 + 6.8 * ease((f - 20) / 20, "s"), 0, 4.2 + 5 * ease((f - 20) / 22, "s")), 0.95))
    track("us", (-3.6, -1.7, h1 + 0.9))
    track("in", (3.2, -1.7, h2 + 0.9))
    cam([(1, (-1.8, -16.5, 3.2), (-1.6, 0, 3.4)), (N, (0.6, -22.5, 5.8), (0.0, 0, 5.9))], 31, "s")


def sowhat(N):
    """he looks up at the tower"""
    ladder(N, energy=2.25)
    column(1.6, 420, 3.2, 7, 7)
    for z, n, s in ((46, 14, 5.0), (90, 16, 8), (150, 18, 12)):
        puffs(n, (-60, 60, 12, 70), z, s, None, int(z))
    P = Person("Man", "tshirt", fingers=0.3)
    P.mocap("77_02", 1, N + 2, start=7.0, face=16, at=(-1.7, -3.0), inplace=True,
            look=lambda f: ((-0.5, -9, 1.75) if f < 24 else (1.2, -1.0, 9.0), 0.95),
            ik={"R": lambda f: ((-1.7 - 0.02, -3.0 - 0.22, 1.42 + 0.006 * math.sin(f * 0.5)), ease((f - 30) / 12, "s"), (0.25, 0.30, 0.90), (0.2, 0.95, -0.2), (-0.7, -0.5, -1)),
                "L": lambda f: ((-1.7 - 0.02, -3.0 - 0.27, 1.10), ease((f - 30) / 12, "s"), (-1, -0.1, 0.12), (0, 0.9, 0.2), (0.8, -0.2, -0.8))})
    P.blink([12, 40, 66])
    track("man", (-1.7, -3.0, 2.1))
    cam([(1, (-1.0, -7.6, 1.65), (-1.0, 0, 1.75)), (N, (-1.5, -7.2, 0.55), (-0.5, 0, 3.0))], 27, "s")


def nots(N):
    """toilet, vault, bank: none of them"""
    ladder(N)
    e0, e1, e2 = empty((0, 0, 0), "E0"), empty((5.6, 0.3, 0), "E1"), empty((12.4, 3.4, 0), "E2")
    toilet((0, 0, 0), 26, 1.9, None, e0)
    v = vault_door((0, 0.1, 1.42), 0, 1.15, e1)
    bank((0, 0, 0), 0, 0.62, "BANK", e2)
    for e, f0, x in ((e0, 4, 0.0), (e1, 33, 5.6), (e2, 61, 12.4)):
        pop(e, f0, 9)
        burst((x, -0.6, 0.1), f0 + 1, 14, 2.6, 0.42, 20, (0.96, 0.96, 0.97), int(f0), 0.2)
    track("a", (0, -0.2, 0.95))
    track("b", (5.6, 0.0, 1.4))
    track("c", (12.4, 1.6, 1.9))
    cam([(1, (0.2, -7.0, 1.8), (0.1, 0, 1.0)), (26, (0.3, -6.8, 1.8), (0.2, 0, 1.0)), (42, (5.7, -7.6, 1.9), (5.6, 0, 1.35)), (54, (5.8, -7.5, 1.9), (5.7, 0, 1.35)), (71, (12.3, -8.6, 2.1), (12.4, 0, 1.75)), (N, (12.4, -8.3, 2.1), (12.4, 0, 1.75))], 33, "s")


def prison2(N):
    dark(N, 0.20, (0.70, 0.82, 1.0), 0.55, 0.45, 1.12)
    r = cell()
    d = bpy.data.objects[r["door"]]
    d.rotation_euler.z = math.radians(-104)
    beam((0.0, 3.3, 2.15), (0.1, 1.0, 0.0), 0.34, 0.75, (0.80, 0.90, 1.0), 0.20, "Win", 40, 0.75)
    light("SPOT", (0.0, 3.2, 2.35), 900, 0.12, (0.75, 0.87, 1.0), (0.1, 0.9, 0.0), 52, 0.5)
    light("AREA", (0, 1.6, 2.72), 46, 1.2, (0.90, 0.96, 1.0), (0, 1.6, 0))
    light("AREA", (1.8, -2.6, 2.7), 70, 1.4, (1.0, 0.84, 0.62), (0, 0, 1.0))
    # striped uniform nobody ever wore, on a hanger, and a sign "vacant"
    sg = root((0.95, -0.06, 1.72), 0)
    box((0.62, 0.02, 0.22), (0, 0, 0), M("SignR", (0.70, 0.08, 0.08), 0.5), 0.01, parent=sg)
    text("VACANT", (0, -0.013, -0.002), 0.125, M("White", (0.95, 0.95, 0.95), 0.5), parent=sg, valign="CENTER", ext=0.002)
    for sx in (-0.2, 0.2):
        tube([(sx, 0, 0.10), (sx * 0.6, 0.02, 0.33)], 0.004, ST(0.4), sg, 6)
    anim(sg, "rotation_euler", lambda f: (0, math.radians(3.5 * math.sin(f / 8) * math.exp(-f / 70)), 0))
    track("sign", (0.95, -0.1, 1.95))
    cam([(1, (-0.7, -2.7, 1.52), (0.08, 0.8, 1.30)), (N, (-1.0, -3.9, 1.55), (0.10, 0.6, 1.30))], 30, "s")


def loot3(N):
    """he shrugs, turns and walks off under the endless tower"""
    ladder(N, energy=2.25)
    column(4.6, 420, 5.0, 7, 7)
    for z, n, s in ((46, 14, 5.0), (90, 16, 8), (150, 18, 12)):
        puffs(n, (-60, 60, 12, 70), z, s, None, int(z))
    P = Person("Man", "tshirt", fingers=0.3)
    sh = lambda f: ease((f - 14) / 8, "s") * (1 - ease((f - 40) / 10, "s"))  # noqa: E731
    P.mocap("77_02", 1, N + 2, start=5.0, face=0, at=(0, 0), inplace=True,
            look=lambda f: ((0.1, -7, 1.68) if f < 62 else (2.4, 1.0, 7.5), 0.95),
            ik={"R": lambda f: ((-0.50, -0.24, 1.10 + 0.04 * sh(f)), sh(f), (-0.75, -0.45, 0.45), (0.1, -0.35, 0.95), (-0.6, 0.5, -1)),
                "L": lambda f: ((0.50, -0.24, 1.10 + 0.04 * sh(f)), sh(f), (0.75, -0.45, 0.45), (0, -0.35, 0.95), (0.6, 0.5, -1))})
    P.blink([8, 44, 90, 140])
    track("man", (0, 0, 2.0))
    cam([(1, (0.1, -4.6, 1.5), (0.0, 0, 1.22)), (52, (0.05, -4.3, 1.5), (0.0, 0, 1.24)), (N, (-1.6, -13.8, 1.5), (0.9, 0, 4.4))], 32, "s")


SCENES = {"souvenir": souvenir, "big64": big64, "us_gdp": us_gdp, "sowhat": sowhat, "nots": nots, "prison2": prison2, "loot3": loot3}
