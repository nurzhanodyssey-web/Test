"""Scenes g1, g2: counting everywhere. Diamonds rain, stars of diamond, and the one thing nobody ever found out there"""
import k5
import p6
import x6
from c_zero import spaceride
from x6 import *  # noqa: F401,F403
from x6 import T, bright, curves, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q9 import *  # noqa: F401,F403
from q9 import (DARK6, DAY6, SPACE6, Vector, arc6, beetle8, box, glowdisc, octa8, bpy, clone, cross6, cuts, cycad, cyl, detector8, dust, face7, flame6, forest, glass6, goldm, ground8, halo8, helmet8, hopseg, kit3, letters, link, mat6, mesh, mineral, mood,  # noqa: F401
                np, path, perform, planet8, planetmat, pr, pr2, pricetag, random, ringbox, rocket8, s1, say, scale6, sparks8, specks8, sphere, stopwatch8, torus, tube, umbrella8, vapor)

DEEP = dict(hor=(0.10, 0.26, 0.62), top=(0.03, 0.09, 0.32), amb=0.75, ambc=(0.50, 0.70, 1.0), sun=1.5, sunc=(0.80, 0.90, 1.0))
MOON6 = dict(hor=(0.030, 0.034, 0.075), top=(0.016, 0.020, 0.050), amb=0.30, ambc=(0.70, 0.78, 1.0), sun=4.4, sunc=(1.0, 0.97, 0.92))
MARS6 = dict(hor=(0.92, 0.70, 0.50), top=(0.72, 0.46, 0.32), amb=0.62, ambc=(1.0, 0.84, 0.70), sun=3.0, sunc=(1.0, 0.90, 0.76))


def icy(g, e=0.30):
    """in the dark a stone shines a little by itself"""
    for m in g.data.materials:
        for n in m.node_tree.nodes:
            if n.type == "EMISSION":
                n.inputs[0].default_value, n.inputs[1].default_value = (0.62, 0.82, 1.0, 1), e
    return g


@scene("g1")
def g1(N):
    setup(N, bounces=(7, 3, 3, 9, 18))
    fl = bright(sun=(56, 0, -40), energy=4.0)
    nep, rain, lit, ins, met, fifty, dead, heart, ten, call, lucy, bea, song, store = (
        T("Neptune,"), T("raining diamonds."), T("Literally"), T("There are"), T("meteorites."), T("And about"), T("a dead star"), T("a heart"), T("Ten billion"), T("Astronomers"), T("Lucy."), T("Beatles"), T("song."), T("Space is"))
    k1, k2, k3, k4, k5_, k6 = (round(f - 4) for f in (rain - 10, ins, fifty, T("After the"), store, N + 10))
    cuts([(1, SPACE6, False), (k1, DEEP, False), (k2, SPACE6, False)], fl)

    @x6.part(None, k1)
    def _():
        pr5.stars(900, 700, 5, 1.3)
        planet8((3.2, 16, 0.5), 7.5, "neptune", None, None, 28, rim=(0.40, 0.66, 1.0))
        planet8((-14, 40, 9), 1.5, "ice")
        rk, _d, _h = spaceride(N, 0)
        pa = path([(0, (-3.6, -0.4, -0.9)), (22, (-0.6, 2.0, -0.1)), (k1, (2.6, 8.0, 0.6))])
        track(rk, lambda f: dict(loc=pa(f), rot=(6 * math.sin(f * 0.1), -4 + 2 * math.sin(f * 0.13), 48 + 10 * ease(f / k1)), scale=1.0))
        fly(1, k1, [(1, (-1.8, -6.2, 1.2), (-2.0, 1.0, -0.2), 29, 6.2, 7), (26, (-1.5, -5.6, 1.4), (1.2, 6, 0.2), 29, 9.0, 8), (k1, (1.2, 0.5, 1.4), (3.0, 14, 0.6), 30, 9.0, 8)], smooth=4, seed=1, full=[(k1 - 12, k1)])

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        # inside the blue planet: clouds, diamonds, and somebody with an umbrella
        cm = pr2.puffm((0.50, 0.68, 0.96), 0.9, "CldN") if hasattr(pr2, "puffm") else mat6("CldN", (0.42, 0.60, 0.92), 0.95, 0.05)
        g = random.Random(3)
        for i in range(70):
            x, y, r = g.uniform(-15, 15), g.uniform(1.5, 20), g.uniform(0.9, 2.3)
            sphere(r, (x, y, -1.15 - 0.05 * y + g.uniform(-0.25, 0.25)), cm, None, 24, 1.35, 1.1, 0.62)
        for i in range(26):
            x, r = g.uniform(-9, 9), g.uniform(0.6, 1.2)
            sphere(r, (x, g.uniform(-1.6, 1.3), -0.62 - r * 0.55), cm, None, 24, 1.5, 1.2, 0.60)
        for i in range(22):
            x, y, r = g.uniform(-16, 16), g.uniform(8, 22), g.uniform(1.2, 2.8)
            sphere(r, (x, y, 9.0 + g.uniform(-1, 2)), cm, None, 24, 1.6, 1.1, 0.5)
        h = pr4.hero()
        helmet8(h)
        sphere(1.3, (0, 0.1, -0.78), cm, None, 32, 1.25, 1.0, 0.60)
        up = ((0.25, 0.27, 1.16), 1.0, (-0.1, 0.5, 0.6), (-0.9, 0.1, 0.2))
        q = round(lit + 4)
        perform(h, N, [(k1, "77_02", 4.0, 1, 16)], (0, 0, 0), lambda f: ((0.6, -3, 3.0), 0.8) if f < q - 8 else ((0.4, -5, 1.6), 0.85), R=up, L=[(k1, "down"), (k1 + 12, "down"), (k1 + 26, ((0.42, 0.36, 1.10), 1.0, (0.3, 0.9, 0.1), (0, 0.1, 1.0)))])
        rf = k5.hand("R", (0, 0), 16, up)
        um = umbrella8(0.98)
        track(um, lambda f: dict(loc=tuple(Vector(rf(f)[0]) + Vector((0, -0.01, -0.06))), rot=(5 + 2 * math.sin(f * 0.2), 6 + 3 * math.sin(f * 0.13), 10)))
        src = icy(p6.brilliant(0.105, (0, 0, -40), clear=False), 0.55)
        top = Vector(rf(k1)[0]) + Vector((0.03, 0, 0.62))

        def em(k, u, r):
            near = r.random() < 0.55
            if near:
                return (r.uniform(-1.7, 1.9), r.uniform(-0.75, 1.3), 5.4), (0, 0, -2.2)
            return (r.uniform(-7, 7), r.uniform(0.6, 9), 6.8), (0, 0, -2.2)
        x6.pour(src, 900, 0.105, k1 - 56, k2 + 2, em, N, obstacles=[(top.x, top.y, 0.92, top.z + 0.05)], seed=4, g=-2.6, name="Rain", cache="g1rain2", floor=-0.35)
        kit3.light("AREA", (-3.0, -4.0, 5.0), 420, 2.0, (0.85, 0.93, 1.0), (0, 0, 1.3)).visible_camera = False
        kit3.light("AREA", (1.0, -3.2, 1.5), 130, 0.8, (1.0, 0.97, 0.92), (0.05, 0, 1.45)).visible_camera = False
        fly(k1, k2, [(k1, (0.9, -5.4, 0.9), (0.1, 0, 1.55), 29, 5.5, 6), (lit, (-0.5, -3.9, 1.35), (0.05, 0, 1.55), 30, 3.9, 5), (k2, (-0.9, -3.3, 1.50), (0.05, 0, 1.60), 30, 3.4, 5)], smooth=5, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        pr5.stars(900, 700, 6, 1.3)
        planet8((-9, 30, 6), 2.6, "gas", None, (0.80, 0.68, 0.50), 24)
        mt = empty((0, 0, 0), "Met")
        rm = kit3.noise_mat("MetR", (0.10, 0.085, 0.08), (0.30, 0.24, 0.20), 3, 0.9, 0.2, 1.0, 9, dist=0.06, metal=0.3)
        sp = round(met - 14)
        H = []
        gm_ = icy(p6.brilliant(0.1, (0, 0, -60), None, True), 0.42).data.materials[0]
        for sg in (-1, 1):
            e = empty((0, 0, 0), "Half", mt)
            o = pr5.rock((0, 0, 0), 1.0, 5, e, rm, 0.40)
            V = np.array([tuple(v.co) for v in o.data.vertices])
            V[:, 0] = np.maximum(0, V[:, 0] * sg) * sg
            o.data.vertices.foreach_set("co", V.astype(np.float32).ravel())
            g = random.Random(4 + sg)
            dk = mat6("MetI", (0.16, 0.13, 0.16), 0.5, 0.5)
            cyl(0.80, 0.02, (sg * -0.004, 0, 0), dk, (0, 90, 0), e, 48)
            for i in range(34):
                a, r = g.uniform(0, 6.28), 0.68 * g.random() ** 0.5
                b = octa8(g.uniform(0.07, 0.19), (-sg * 0.04, r * math.cos(a), r * math.sin(a)), e, gm_, i)
                b.rotation_euler = (g.uniform(0, 6), g.uniform(0, 6), g.uniform(0, 6))
            H.append(e)
        for sg, e in zip((-1, 1), H):
            key(e, "location", [(sp, (0, 0, 0), "CUBIC_OUT"), (sp + 20, (sg * 0.95, -0.25, 0), "LINEAR"), (k3, (sg * 1.10, -0.28, 0))])
            key(e, "rotation_euler", [(sp, (0, 0, 0), "CUBIC_OUT"), (sp + 20, (0, 0, sg * 0.95), "LINEAR"), (k3, (0, 0, sg * 1.02))])
        pa = path([(k2, (9.0, 7.0, 4.4)), (sp - 12, (0.3, 0.2, 0.2)), (sp, (0, 0, 0)), (k3, (-0.1, 0, 0))])
        track(mt, lambda f: dict(loc=pa(f), rot=((f - sp) * 7 if f < sp else 0, (f - sp) * 4 if f < sp else 0, 0)))
        sparks8((0, -0.2, 0), sp, sp + 4, N, 50, 3.0, 5, (0.7, 0.88, 1.0), 0.018, 1)
        sparks8((0, -0.2, 0), sp, sp + 4, N, 50, 3.0, 6, (0.7, 0.88, 1.0), 0.018, -1)
        fm = [x6.emit6(f"RkF{k}", c, em) for k, (c, em) in enumerate((((1.0, 0.30, 0.04), 3.0), ((1.0, 0.66, 0.12), 6.0)))]
        fs = list(range(0, N + 3))
        d = (Vector((9.0, 7.0, 4.4)) - Vector((0.3, 0.2, 0.2))).normalized()
        for k, (r, L_) in enumerate(((1.15, 4.6), (0.85, 3.2))):
            V = [(r * math.sin(math.pi * (0.5 + 0.5 * u)) ** 0.8 * math.cos(2 * math.pi * j / 28), r * math.sin(math.pi * (0.5 + 0.5 * u)) ** 0.8 * math.sin(2 * math.pi * j / 28), L_ * u - 0.2) for u in np.linspace(0, 0.995, 18) for j in range(28)]
            o = mesh("Tail8", V, [(i * 28 + j, i * 28 + (j + 1) % 28, (i + 1) * 28 + (j + 1) % 28, (i + 1) * 28 + j) for i in range(17) for j in range(28)], fm[k])
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = d.to_track_quat("Z", "Y")
            o.visible_shadow = False
            curves(o, "location", fs, [tuple(Vector(pa(f)) + d * 0.5) for f in fs])
            curves(o, "scale", fs, [((1 + 0.06 * math.sin(f * 2.1 + k)) * (1 - ease((f - sp + 14) / 10)) + 0.0001, (1 + 0.06 * math.sin(f * 1.7 + k)) * (1 - ease((f - sp + 14) / 10)) + 0.0001, (1 + 0.16 * math.sin(f * 1.9 + k)) * (1 - ease((f - sp + 14) / 10)) + 0.0001) for f in fs])
            hide(o, None, sp - 3)
        for i, (q, e_) in enumerate((((-1.6, -3.0, 1.6), 130), ((1.8, -2.6, -0.8), 80))):
            kit3.light("AREA", q, e_, 0.6, ((1, 0.98, 0.95), (0.75, 0.87, 1.0))[i], (0, 0, 0)).visible_camera = False
        fly(k2, k3, [(k2, (2.2, -6.5, 0.4), (2.4, 2, 1.4), 29, 7.5, 8), (sp, (0.5, -4.6, 0.5), (0.1, 0, 0.05), 30, 4.6, 6), (k3, (-0.2, -3.7, 0.35), (0, 0, 0), 30, 3.6, 5)], smooth=4, seed=3, shakes=((sp, 0.05, 12),))

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        # the dead star: a white shell that opens like a shutter, a diamond heart in it
        pr5.stars(1200, 700, 7, 1.3)
        op = round(heart - 12)
        R_ = 2.2
        sm = kit3.noise_mat("StarS", (0.52, 0.72, 1.0), (1.0, 1.0, 1.0), 5, 0.6)
        b = next(n for n in sm.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        q = b.inputs["Base Color"].links[0].from_socket
        sm.node_tree.links.new(q, b.inputs["Emission Color"])
        sm.node_tree.links.remove(b.inputs["Base Color"].links[0])
        b.inputs["Base Color"].default_value = (0.05, 0.08, 0.14, 1)
        b.inputs["Emission Strength"].default_value = 1.05
        inn = mat6("StarI", (0.34, 0.46, 0.66), 0.7)
        st = empty((0, 0, 0), "Star8")
        n, k = 96, 48
        fs = list(range(0, N + 3))
        for w in range(6):                                                     # six slices; the front ones turn aside
            a0, a1 = 2 * math.pi * w / 6, 2 * math.pi * (w + 1) / 6
            V = [(q * math.sin(math.pi * i / k) * math.sin(a0 + (a1 - a0) * j / 16), -q * math.sin(math.pi * i / k) * math.cos(a0 + (a1 - a0) * j / 16), q * math.cos(math.pi * i / k)) for q in (R_, R_ * 0.86) for i in range(k + 1) for j in range(17)]
            m = (k + 1) * 17
            F, I = [], []
            for l_ in (0, 1):
                for i in range(k):
                    for j in range(16):
                        a = l_ * m + i * 17 + j
                        F.append((a, a + 17, a + 18, a + 1))
                        I.append(l_)
            for j in (0, 16):
                for i in range(k):
                    a = i * 17 + j
                    F.append((a, a + 17, a + 17 + m, a + m))
                    I.append(1)
            o = mesh("Slice", V, F, None, parent=st, mats=[sm, inn], idx=I)
            t = {0: 1.0, 5: -1.0}.get(w, 0)
            if t:
                curves(o, "rotation_euler", fs, [(0, 0, t * math.radians(62) * ease((f - op) / 22, "s")) for f in fs])
        del n
        g = icy(p6.brilliant(1.35, (0, 0, 0.0), None, True, "Heart"), 0.7)
        curves(g, "rotation_euler", fs, [(math.radians(18), math.radians(8), f * 0.022) for f in fs])
        bt = lambda f: math.exp(-((f - op) % 27) / 3.0) + 0.6 * math.exp(-(((f - op) % 27 - 7) / 2.5) ** 2)   # noqa: E731   it beats like a heart
        curves(g, "scale", fs, [(1 + 0.055 * bt(f) * (f > op),) * 3 for f in fs])
        li = kit3.light("POINT", (0, -0.9, 1.2), 260, 0.4, (0.80, 0.92, 1.0))
        li.visible_camera = False
        for i, (q, e_) in enumerate((((-3.0, -4.0, 3.0), 300), ((3.2, -3.6, -1.5), 180))):
            kit3.light("AREA", q, e_, 0.9, ((1, 0.98, 0.95), (0.75, 0.87, 1.0))[i], (0, 0, 0)).visible_camera = False
        gd = glowdisc((0, 2.6, 0), R_ * 2.9, (0.50, 0.74, 1.0), 1.1, core=0.36)
        bh = lambda *c: tuple(-Vector(c).normalized() * 2.6)                   # noqa: E731   always right behind the star
        gp = path([(k3, bh(-4.6, -9.0, -0.6)), (op, bh(-1.8, -8.4, 0.5)), (heart + 24, bh(0.3, -7.2, 0.7)), (ten + 10, bh(0.5, -9.3, 0.3)), (k4, bh(0.2, -6.7, -0.3))])
        curves(gd, "location", fs, [tuple(gp(f)) for f in fs])
        # ten billion trillion trillion
        s_ = "10,000,000,000,000,000,000,000,000,000,000,000"
        L = p6.letters(s_, (0, 0, 0), 0.62, x6.emit6("CarG", (1.0, 0.70, 0.18), 1.6), 0.10, 0.045)
        row = empty((0, 0, 0), "Row")
        xs = [o.location.x for o in L]
        W = max(xs) - min(xs)
        for o in L:
            o.parent = row
        f0, f1 = round(ten - 4), round(call - 4)
        track(row, lambda f: dict(loc=(8.0 + W / 2 - (W + 15.5) * max(0, (f - f0) / (f1 - f0)), -2.9, -2.20)))
        hide(row, f0, f1 + 2)
        c = say("CARATS", (0, -2.9, -2.72), 0.34, x6.emit6("CarW", (0.85, 0.93, 1.0), 1.2), depth=0.05)
        popin(c, round(T("carats.")) - 2)
        popout(c, f1 - 2)
        # the sticker with the name
        tg = empty((0.15, -2.0, -1.80), "Name8")
        box((2.10, 0.03, 1.25), (0, 0, 0), mat6("NmR", (0.90, 0.13, 0.14), 0.5), 0.08, parent=tg)
        box((1.96, 0.034, 0.70), (0, -0.002, -0.17), mat6("NmW", (0.98, 0.98, 0.97), 0.7), 0.01, parent=tg)
        say("HELLO", (0, -0.022, 0.33), 0.22, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.01, parent=tg)
        say("my name is", (0, -0.022, 0.215), 0.085, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.01, parent=tg)
        nm = say("LUCY", (0, -0.024, -0.38), 0.42, mat6("NmI", (0.08, 0.12, 0.45), 0.6), depth=0.01, parent=tg)
        popin(tg, round(call + 2))
        popin(nm, round(lucy - 1))
        rk, _d, _h = spaceride(N, k3)
        pa = path([(k3, (-6.5, -2.4, -1.9)), (op, (-3.4, -2.6, -1.4)), (k4, (-3.0, -2.5, -1.2))])
        track(rk, lambda f: dict(loc=tuple(Vector(pa(f)) + Vector((0, 0, 0.06 * math.sin(f * 0.1)))), rot=(4 * math.sin(f * 0.07), -14, 22), scale=0.52))
        fly(k3, k4, [(k3, (-4.6, -9.0, -0.6), (-2.0, -1, -0.5), 29, 8.5, 9), (op, (-1.8, -8.4, 0.5), (-0.7, 0, -0.1), 30, 8.3, 9), (heart + 24, (0.3, -7.2, 0.7), (0.0, 0, 0.0), 30, 6.6, 7), (ten + 10, (0.5, -9.3, 0.3), (0.0, 0, -0.45), 30, 8.2, 9), (call - 4, (0.3, -9.0, 0.3), (0.0, 0, -0.45), 30, 8.0, 9), (lucy + 4, (0.3, -7.1, -0.25), (0.10, 0, -0.72), 30, 5.4, 8), (k4, (0.2, -6.7, -0.30), (0.08, 0, -0.75), 30, 5.0, 8)], smooth=5, seed=4)

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        # four beetles on a stage
        pr5.stars(700, 700, 8, 1.3)
        sd = mat6("StgD", (0.16, 0.10, 0.28), 0.3, 0.5, coat=0.5)
        cyl(2.5, 0.28, (0, 0, -0.28), sd, n=96, bevel=0.04, origin="b")
        for k in range(40):
            a = 2 * math.pi * k / 40
            sphere(0.055, (2.50 * math.cos(a), 2.50 * math.sin(a), -0.14), x6.emit6(f"Blb{k % 2}", ((1.0, 0.78, 0.25), (1.0, 0.35, 0.55))[k % 2], 4.0), None, 12)
        for x, y, kd, c, ph, hr in ((-1.35, -0.25, "guitar", (0.14, 0.34, 0.72), 0, (0.10, 0.06, 0.04)), (-0.40, -0.75, "sing", (0.72, 0.14, 0.20), 1.0, (0.16, 0.09, 0.05)), (0.72, -0.55, "bass", (0.12, 0.52, 0.34), 2.0, (0.08, 0.05, 0.04)), (0.25, 1.05, "drums", (0.55, 0.22, 0.62), 0.5, (0.12, 0.08, 0.05))):
            beetle8((x, y, 0 if kd != "drums" else 0.22), kd, N, None, 1.0, 0, c, ph, hr)
        cyl(0.95, 0.22, (0.25, 0.85, 0), sd, n=64, bevel=0.03, origin="b")
        cols = ((1.0, 0.25, 0.45), (0.25, 0.65, 1.0), (1.0, 0.75, 0.2))
        for i, x in enumerate((-2.2, 0.1, 2.4)):
            li = kit3.light("SPOT", (x, -2.6, 5.2), 900, 0.3, cols[i], (x * 0.3, 0, 0.6), 34)
            li.visible_camera = False
        kit3.light("AREA", (0, -5, 2.5), 160, 2.0, (1, 0.95, 0.9), (0, 0, 0.8)).visible_camera = False
        nt = [x6.emit6(f"Nt{i}", c, 2.0) for i, c in enumerate(cols)]
        g = random.Random(2)
        for i in range(12):
            e = empty((0, 0, 0), "Note")
            s_ = g.uniform(0.7, 1.2)
            sphere(0.085 * s_, (0, 0, 0), nt[i % 3], e, 18, 1.2, 0.5, 0.85)
            box((0.024 * s_, 0.024 * s_, 0.36 * s_), (0.085 * s_, 0, 0.18 * s_), nt[i % 3], 0.004, parent=e)
            box((0.12 * s_, 0.024 * s_, 0.05 * s_), (0.14 * s_, 0, 0.33 * s_), nt[i % 3], 0.004, (0, 25, 0), e)
            x, y, a, f0 = g.uniform(-2, 2), g.uniform(0, 1.2), g.uniform(0, 6), k4 - 30 + i * 6
            track(e, lambda f, x=x, y=y, a=a, f0=f0: dict(loc=(x + 0.25 * math.sin(f * 0.15 + a), y, 1.2 + 0.045 * (f - f0)), rot=(0, 14 * math.sin(f * 0.2 + a), 0)))
            hide(e, f0)
        fly(k4, k5_, [(k4, (-1.6, -5.6, 1.35), (-0.3, 0, 0.95), 29, 5.3, 6), (k5_, (1.0, -5.0, 1.25), (0.05, 0, 0.95), 29, 4.7, 6)], smooth=4, seed=5)

    @x6.part(k5_, None)
    def _():                                                                    # noqa: F811
        # the shop window of space
        pr5.stars(1200, 700, 9, 1.3)
        cn = mat6("ShpC", (0.12, 0.16, 0.38), 0.25, 0.6, coat=0.6)
        box((11.5, 2.4, 0.35), (0, 0, -0.18), cn, 0.04)
        box((11.5, 2.4, 1.2), (0, 0.02, -0.96), mat6("ShpB", (0.08, 0.10, 0.24), 0.35, 0.5, coat=0.4), 0.02)
        for x in (-5.6, 5.6):
            box((0.10, 2.3, 0.08), (x, 0, 0.04), goldm(), 0.01)
        box((11.3, 0.05, 0.10), (0, -1.20, -0.05), goldm(), 0.01)
        pop = [round(store - 2 + 7 * i) for i in range(5)]
        it = []
        for i, (x, pz) in enumerate(((-4.2, "$9"), (-2.1, "$5"), (0.0, "$12"), (2.1, "2 FOR 1"), (4.2, "SALE"))):
            e = empty((x, 0.05, 0), f"Item{i}")
            ringbox((0, 0.25, 0), N, 0.98, 0, ((0.52, 0.06, 0.16), (0.10, 0.34, 0.30), (0.10, 0.14, 0.44), (0.42, 0.14, 0.46), (0.60, 0.36, 0.08))[i], e, cush=(0.03, 0.05, 0.16) if i == 2 else None)
            pricetag((0.0, -0.66, 0.24), pz, 0.30, (78, 0, -6 + 4 * i), e)
            it.append(e)
        planet8((0, 0.20, 1.10), 0.58, "neptune", it[0], (0.45, 0.60, 0.85), 24)
        rm = kit3.noise_mat("MetR", (0.10, 0.085, 0.08), (0.30, 0.24, 0.20), 3, 0.9, 0.2, 1.0, 9, dist=0.06, metal=0.3)
        m_ = pr5.rock((0, 0.20, 0.98), 0.50, 5, it[1], rm, 0.40)
        del m_
        g = random.Random(7)
        for i in range(18):
            d = Vector((g.gauss(0, 1), -abs(g.gauss(0, 1)) - 0.3, g.gauss(0, 1))).normalized()
            b = icy(p6.brilliant(g.uniform(0.06, 0.12), tuple(Vector((0, 0.20, 0.98)) + d * 0.46), it[1], True), 0.5)
            b.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        b = icy(p6.brilliant(0.62, (0, 0.20, 1.05), it[2], True), 0.6)
        b.rotation_euler = (math.radians(16), 0, 0.3)
        planet8((0, 0.20, 1.08), 0.50, "gas", it[3], (0.80, 0.68, 0.50), 22)
        planet8((0, 0.20, 1.06), 0.52, "lava", it[4])
        for e, f in zip(it, pop):
            x, y = e.location.x, e.location.y
            key(e, "location", [(f - 8, (x, y, 4.2), "QUAD_IN"), (f, (x, y, 0)), ])
            key(e, "scale", [(f - 1, (1, 1, 1), "LINEAR"), (f + 1, (1.1, 1.1, 0.8), "SINE_OUT"), (f + 5, (0.97, 0.97, 1.05), "SINE_IN_OUT"), (f + 9, (1, 1, 1))])
            hide(e, f - 8)
        o = say("SPACE JEWELRY", (0, 1.5, 2.55), 0.72, x6.emit6("Neon", (1.0, 0.30, 0.62), 3.2), depth=0.07)
        del o
        tube([(-4.3, 1.5, 2.30), (4.3, 1.5, 2.30)], 0.035, x6.emit6("Neo2", (0.25, 0.80, 1.0), 4.0), None, 10)
        for i, (q, e_) in enumerate((((-4, -3.5, 4.0), 420), ((4, -3.5, 4.0), 420), ((0, -4, 2.0), 160))):
            kit3.light("AREA", q, e_, 1.2, ((1, 0.95, 0.9), (0.9, 0.95, 1.0), (1, 1, 1))[i], (0, 0, 0.6)).visible_camera = False
        h = pr4.hero()
        helmet8(h)
        perform(h, N, [(k5_, "77_02", 4.0, 1, 150)], (-1.1, -2.35, -1.05), lambda f: ((-3 + 6 * min(1, max(0, (f - k5_) / 60)), 0.2, 0.9), 0.9), R=[(k5_, "down"), (k5_ + 40, "down"), (k5_ + 52, "head")])
        fly(k5_, N + 1, [(k5_, (-3.6, -5.0, 1.5), (-2.6, 0, 0.75), 30, 5.1, 7), (N - 10, (0.6, -8.6, 1.9), (0.1, 0, 0.85), 30, 8.6, 9), (N, (0.8, -8.9, 1.9), (0.1, 0, 0.85), 30, 8.9, 9)], smooth=5, seed=6)


@scene("g2")
def g2(N):
    setup(N, bounces=(5, 2, 3, 6, 18))
    fl = bright(sun=(56, 0, -40), energy=4.0)
    moon, mars, six, disc, bec, water, air, sunl, few, life, whole, one, this = (
        T("Not on the"), T("Not on", k=1), T("Not on any"), T("we've discovered."), T("Because to"), T("you need water,"), T("air,"), T("sunlight,"), T("and a few"), T("of life."), T("In the whole"), T("exactly one"), T("This one."))
    k1, k2, k3, k4 = round(mars - 3), round(six - 4), round(bec - 4), round(whole - 4)
    cuts([(1, MOON6, False), (k1, MARS6, False), (k2, SPACE6, False)], fl)

    def search(f0, f1, kind, cam, seed):
        ground8(kind, N, seed)
        h = pr4.hero()
        helmet8(h)
        R = ((0.24, 0.30, 1.04), 1.0, (-0.2, 0.9, 0.2), (-0.9, 0.1, -0.2))
        no = f1 - 20
        wk = path([(f0, (-1.1, 0.15, 0)), (no - 8, (0.0, 0.0, 0)), (f1, (0.0, 0.0, 0))])
        Rk = [(f0, R), (no, R), (no + 9, R)]
        perform(h, N, [(f0 - 6, "104_19", 1.0, 0.75, 84), (no - 10, "77_02", 4.0, 1, 30)], wk, lambda f: ((wk(f)[0] + 0.9, -0.5, 0.0), 0.9) if f < no - 4 else ((0.2, -5, 1.6), 0.9), R=Rk, L=[(f0, "down"), (no - 4, "down"), (no + 6, "low")])
        rf = k5.hand("R", wk, lambda f: 84 if f < no - 10 else 84 - 54 * ease((f - no + 10) / 12), Rk)
        d = detector8()
        track(d, lambda f: dict(loc=rf(f)[0], rot=(0, 0, (84 if f < no - 10 else 84 - 54 * ease((f - no + 10) / 12)) + 24 * math.sin(f * 0.20) * (f < no))))
        return h

    @x6.part(None, k1)
    def _():
        pr5.stars(900, 700, 5, 1.3)
        e = pr5.earth((-9, 46, 17), 4.2, (20, 0, 60), clouds=True)
        del e
        search(1, k1, "moon", None, 3)
        rk, _d, _h = spaceride(N, 0, name="H2") if False else (rocket8((4.4, 5.5, 1.35), N, burn=(-5, -1)), None, None)
        rk.rotation_euler = (0, 0, math.radians(158))
        for a in (-1.0, 0.0, 1.0):
            cyl(0.05, 1.2, (4.4 + a, 5.5 - a * 0.4, 0), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), n=12, origin="b")
        o = cross6((0, 0, 0), 0.55, (0, 0, 0), x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5))
        o.location = (1.55, -0.2, 1.55)
        popin(o, round(moon + 14))
        fly(1, k1, [(1, (3.4, -7.0, 2.6), (0.4, 1.5, 1.35), 28, 7.8, 9), (moon, (1.3, -4.6, 1.6), (0.15, 0, 1.15), 30, 4.7, 6), (k1, (0.9, -3.7, 1.5), (0.45, 0, 1.22), 30, 3.8, 6)], smooth=5, seed=1)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        search(k1, k2, "mars", None, 8)
        o = cross6((0, 0, 0), 0.55, (0, 0, 0), x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5))
        o.location = (1.45, -0.2, 1.55)
        popin(o, k2 - 16)
        cyl(0.02, 1.7, (-2.7, 2.4, 0), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), n=10, origin="b")
        fly(k1, k2, [(k1, (2.2, -4.4, 1.7), (-0.2, 0, 1.10), 30, 5.0, 6), (k2, (0.7, -3.6, 1.5), (0.45, 0, 1.22), 30, 3.7, 6)], smooth=3, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        # thousands of planets; a wave of crosses runs over them
        pr5.stars(900, 900, 5, 1.6)
        g = np.random.default_rng(6)
        KD = ("neptune", "mars", "venus", "gas", "ice", "lava", "green", "violet", "moon")
        kg = []
        for k in KD:
            o = planet8((0, 0, -500), 1.0, k)
            kg.append(o.children[0])
        P = []
        for i in range(-26, 27):
            for j in range(0, 34):
                for l_ in (-1, 0, 1):
                    p = np.array([i * 2.6 + (j % 2) * 1.3, j * 2.9, l_ * 2.9 - 0.2 * j + 0.4]) + g.uniform(-0.75, 0.75, 3)
                    if j < 3 and l_ == 1:
                        continue
                    if abs(p[0]) < 1.5 and j < 1:
                        continue
                    P.append(p)
        P = np.array(P)
        kind = g.integers(0, len(KD), len(P))
        size = g.uniform(0.34, 0.78, len(P))
        for k in range(len(KD)):
            ix = np.where(kind == k)[0]
            inst8(kg[k], P[ix], size[ix], g.uniform(0, 6, (len(ix), 3)), f"Pls{k}")
        f0, f1 = k2 + 24, round(disc + 2)
        red = x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5)
        cr = cross6((0, 0, 0), 1.0, (0, 0, 0), red)
        cm = bpy.data.meshes.new("CrossM")
        import bmesh
        bm = bmesh.new()
        for c in cr.children:
            q = c.data.copy()
            q.transform(c.matrix_basis)
            bm.from_mesh(q)
        bm.to_mesh(cm)
        cm.materials.append(red)
        for c in [*cr.children, cr]:
            bpy.data.objects.remove(c)
        co = link(bpy.data.objects.new("CrossS", cm))
        co.location = (0, 0, -500)
        d = np.hypot(P[:, 0], P[:, 1] * 0.9)
        o_ = d / 60
        B = 10                                                                 # ten waves, near ones first
        for b in range(B):
            ix = np.where((o_ >= b / B) & ((o_ < (b + 1) / B) | (b == B - 1)))[0]
            if not len(ix):
                continue
            q = inst8(co, P[ix] + np.array([0, -1.0, 0]) * size[ix][:, None] * 1.25, size[ix] * 1.15, np.zeros((len(ix), 3)), f"Crs{b}")
            hide(q, round(f0 + (f1 - f0) * b / B))
        n = say("6,000", (0, -4.0, 3.15), 1.9, goldm(), depth=0.34)
        popin(n, round(T("six thousand")) - 1)
        fly(k2, k3, [(k2, (-2.5, -11.5, 1.5), (0, 2, 1.5), 28, 11, 10), (disc, (1.0, -14.0, 2.3), (0, 2, 2.35), 28, 11, 11), (k3, (1.6, -15.0, 2.6), (0, 2, 2.35), 28, 12, 12)], smooth=5, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        recipe(N, k3, k4, (water, air, sunl, few, life))

    @x6.part(k4, None)
    def _():                                                                    # noqa: F811
        # out of the spiral, through the stars, down to one blue dot
        galaxy8((0, 120, -6), 46, 9000, 3, tilt=(62, 14, 0))
        pr5.stars(900, 900, 6, 1.6)
        specks8(((-22, 22), (-60, 40), (-16, 16)), 900, 5, 1.5, (0.02, 0.07), (0.85, 0.92, 1.0), 2.0)
        e = pr5.earth((0, 0, 0), 2.0, clouds=True)
        fs = list(range(0, N + 3))
        curves(e, "rotation_euler", fs, [(math.radians(14), 0, math.radians(20 + 0.6 * f)) for f in fs])
        sphere(2.06, (0, 0, 0), halo8((0.45, 0.72, 1.0)), None, 72).visible_shadow = False
        pin = empty((0.35, -1.0, 2.0), "Pin")
        rd = mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3)
        kit3.lathe([(0.001, 0.0), (0.10, 0.28), (0.30, 0.68), (0.36, 0.92), (0.30, 1.16), (0.16, 1.27), (0.001, 1.30)], (0, 0, 0), rd, (0, 0, 0), pin, 48)
        sphere(0.15, (0, -0.27, 0.93), mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), pin, 24, 1, 0.6, 1)
        f = round(this - 1)
        key(pin, "location", [(f - 9, (0.35, -1.0, 6.0), "QUAD_IN"), (f, (0.35, -1.0, 1.62))])
        key(pin, "scale", [(f - 1, (1, 1, 1), "LINEAR"), (f + 2, (1.2, 1.2, 0.72), "SINE_OUT"), (f + 7, (0.94, 0.94, 1.08), "SINE_IN_OUT"), (f + 12, (1, 1, 1))])
        pin.rotation_euler = (math.radians(20), math.radians(8), 0)
        hide(pin, f - 9)
        fly(k4, N + 1, [(k4, (30, 20, 22), (4, 100, -4), 30, 90, 14), (k4 + 40, (16, -34, 12), (2, 60, -2), 30, 60, 14), (one, (4.2, -24, 4.6), (0.4, 0, 0.3), 31, 24, 12), (this - 6, (0.4, -9.2, 1.9), (0, 0, 0.45), 31, 8.4, 9), (N, (-0.5, -8.0, 1.6), (0, 0, 0.55), 31, 7.2, 9)], smooth=5, seed=4, shakes=((f, 0.05, 10),), full=[(k4, one)])


def inst8(src, P, S_, rot, name="Inst"):
    """copies of an object's mesh at many places (geometry nodes)"""
    me = bpy.data.meshes.new(name)
    me.from_pydata(np.asarray(P, float).tolist(), [], [])
    a = me.attributes.new("sz", "FLOAT", "POINT")
    a.data.foreach_set("value", np.asarray(S_, np.float32))
    a = me.attributes.new("rt", "FLOAT_VECTOR", "POINT")
    a.data.foreach_set("vector", np.asarray(rot, np.float32).ravel())
    o = link(bpy.data.objects.new(name, me))
    ng = bpy.data.node_groups.new(name, "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N_, L = ng.nodes.new, ng.links.new
    gi, go, ip, oi, s1_, r1 = N_("NodeGroupInput"), N_("NodeGroupOutput"), N_("GeometryNodeInstanceOnPoints"), N_("GeometryNodeObjectInfo"), N_("GeometryNodeInputNamedAttribute"), N_("GeometryNodeInputNamedAttribute")
    oi.inputs["Object"].default_value = src
    s1_.data_type, r1.data_type = "FLOAT", "FLOAT_VECTOR"
    s1_.inputs["Name"].default_value, r1.inputs["Name"].default_value = "sz", "rt"
    L(gi.outputs[0], ip.inputs["Points"])
    L(oi.outputs["Geometry"], ip.inputs["Instance"])
    L(s1_.outputs["Attribute"], ip.inputs["Scale"])
    L(r1.outputs["Attribute"], ip.inputs["Rotation"])
    L(ip.outputs[0], go.inputs[0])
    md = o.modifiers.new("gn", "NODES")
    md.node_group = ng
    return o


def galaxy8(loc, R_, n, seed=1, tilt=(60, 0, 0)):
    """spiral of glowing dots with a bright middle"""
    g = np.random.default_rng(seed)
    e = empty(loc, "Galaxy")
    e.rotation_euler = tuple(math.radians(a) for a in tilt)
    k = n // 4
    for c, (col, em) in enumerate((((1.0, 0.86, 0.62), 3.0), ((0.62, 0.78, 1.0), 3.0), ((1.0, 0.62, 0.80), 2.4), ((0.95, 0.97, 1.0), 4.0))):
        r = R_ * (g.random(k) ** (1.6 if c == 0 else 0.75)) * (0.45 if c == 0 else 1.0)
        arm = g.integers(0, 2, k) * math.pi
        a = arm + 3.4 * (r / R_) ** 0.6 * 2.0 + g.normal(0, 0.24 + 0.30 * (1 - r / R_), k)
        P = np.stack([r * np.cos(a), r * np.sin(a), g.normal(0, 0.035 * R_ * (1.1 - r / R_), k)], 1)
        s = R_ * g.uniform(0.0018, 0.0052, k)
        V = (P[:, None] + s[:, None, None] * np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])[None]).reshape(-1, 3)
        q = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)])
        F = (q[None] + 6 * np.arange(k)[:, None, None]).reshape(-1, 3)
        o = mesh(f"Gal{c}", V.tolist(), F.tolist(), x6.emit6(f"Gal{c}", col, em), parent=e, smooth=False)
        o.visible_shadow = False
    sphere(R_ * 0.10, (0, 0, 0), x6.emit6("GalC", (1.0, 0.90, 0.70), 5.0), e, 32, 1, 1, 0.55).visible_shadow = False
    return e


def recipe(N, f0, f1, t):
    """a bare ball gets water, air, sunlight and a few billion years: then it is green"""
    water, air, sunl, few, life = t
    pr5.stars(900, 700, 5, 1.3)
    R_ = 2.0
    b = empty((0, 0, 0), "World8")
    fs = list(range(0, N + 3))
    spin = lambda f: math.radians(96 + 0.55 * (f - f0) + 234 * ease((f - few) / (life + 20 - few), "s") * (f > few))   # noqa: E731
    curves(b, "rotation_euler", fs, [(math.radians(16), 0, spin(f)) for f in fs])
    # the ground: bare rock that turns into land with plants
    n, k = 200, 100
    g = np.random.default_rng(3)
    th, ph = np.meshgrid(np.linspace(0, math.pi, k + 1), np.linspace(0, 2 * math.pi, n, endpoint=False), indexing="ij")
    D = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3)
    h = np.zeros(len(D))
    for _ in range(40):
        w = g.normal(size=3) * g.choice([1.2, 2.2, 4.0, 7.5])
        h += np.sin(D @ w * 1.6 + g.uniform(0, 6.28)) / (0.6 + np.linalg.norm(w))
    h = (h - h.mean()) / h.std()
    V = D * (R_ * (1 + 0.030 * np.clip(h, -1.6, 2.2)))[:, None]
    F = [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(k) for j in range(n)]
    m = bpy.data.materials.new("World8M")
    m.use_nodes = True
    nt = m.node_tree
    N_, L = nt.nodes.new, nt.links.new
    bs = nt.nodes["Principled BSDF"]
    bs.inputs["Roughness"].default_value = 0.9
    at, r1, r2, mx, no = N_("ShaderNodeAttribute"), N_("ShaderNodeValToRGB"), N_("ShaderNodeValToRGB"), N_("ShaderNodeMix"), N_("ShaderNodeTexNoise")
    at.attribute_name = "hgt"
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value = 3.0, 8
    ad = N_("ShaderNodeMath")
    ad.operation = "MULTIPLY_ADD"
    ad.inputs[1].default_value = 0.5
    L(no.outputs["Fac"], ad.inputs[0])
    L(at.outputs["Fac"], ad.inputs[2])
    for r, C in ((r1, ((0.0, (0.20, 0.16, 0.15)), (0.55, (0.42, 0.34, 0.29)), (1.0, (0.60, 0.52, 0.46)))), (r2, ((0.0, (0.66, 0.58, 0.34)), (0.42, (0.30, 0.55, 0.16)), (0.78, (0.13, 0.38, 0.12)), (1.0, (0.55, 0.50, 0.40))))):
        while len(r.color_ramp.elements) < len(C):
            r.color_ramp.elements.new(0.5)
        for el, (p, c) in zip(r.color_ramp.elements, C):
            el.position, el.color = p, (*kit3.srgb(c), 1)
        L(ad.outputs[0], r.inputs[0])
    mx.data_type = "RGBA"
    L(r1.outputs[0], mx.inputs[6])
    L(r2.outputs[0], mx.inputs[7])
    L(mx.outputs[2], bs.inputs["Base Color"])
    for f, v in ((few - 2, 0.0), (life + 4, 1.0)):
        mx.inputs[0].default_value = v
        mx.inputs[0].keyframe_insert("default_value", frame=f)
    o = mesh("Land", V.tolist(), F, m, parent=b)
    a = o.data.attributes.new("hgt", "FLOAT", "POINT")
    a.data.foreach_set("value", np.clip(0.25 + 0.28 * h, 0, 1).astype(np.float32))
    # water
    sea = sphere(R_, (0, 0, 0), mat6("Sea8", (0.03, 0.26, 0.62), 0.10, 0.6, coat=0.8), b, 120)
    w0 = round(water + 8)
    curves(sea, "scale", fs, [(0.93 + 0.077 * ease((f - w0) / 24, "s"),) * 3 for f in fs])
    hide(sea, w0 - 1)
    dr = empty((0, 0, 0), "Drop")
    kit3.lathe([(0.001, -0.36), (0.20, -0.30), (0.32, -0.14), (0.34, 0.02), (0.27, 0.20), (0.15, 0.42), (0.05, 0.62), (0.001, 0.70)], (0, 0, 0), glass6("DropG", (0.30, 0.62, 1.0), (0.05, 0.30, 0.85), 1.4, 0.6), (0, 0, 0), dr, 48)
    key(dr, "location", [(w0 - 26, (-0.3, -0.9, 5.4), "QUAD_IN"), (w0, (-0.2, -0.6, 1.9))])
    hide(dr, w0 - 26, w0 + 1)
    g2_ = random.Random(6)
    for i in range(44):
        a_, e_, v = g2_.uniform(0, 6.28), g2_.uniform(0.3, 1.0), g2_.uniform(0.05, 0.11)
        q = sphere(g2_.uniform(0.035, 0.09), (0, 0, 0), mat6("Sea8", (0.03, 0.26, 0.62), 0.10, 0.6, coat=0.8), None, 14)
        ff = list(range(w0, w0 + 22))
        curves(q, "location", ff, [(-0.2 + math.cos(a_) * v * (f - w0) * 1.2, -0.6 + math.sin(a_) * v * (f - w0), 2.0 + e_ * v * 1.5 * (f - w0) - 0.006 * (f - w0) ** 2) for f in ff])
        curves(q, "scale", ff, [(1 - (f - w0) / 22,) * 3 for f in ff])
        hide(q, w0, w0 + 21)
    # air: a shine and clouds
    hl = sphere(R_ * 1.06, (0, 0, 0), halo8((0.50, 0.78, 1.0)), None, 96)
    hl.visible_shadow = False
    a0 = round(air - 1)
    curves(hl, "scale", fs, [(0.90 + 0.10 * ease((f - a0) / 16, "back"),) * 3 if f > a0 else (0.9,) * 3 for f in fs])
    hide(hl, a0)
    cw = mat6("Cld8", (0.97, 0.98, 1.0), 0.95, 0.05)
    cg = empty((0, 0, 0), "Clouds", None)
    for i in range(13):
        la, lo = math.radians(g2_.uniform(-52, 58)), math.radians(g2_.uniform(0, 360))
        d = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
        c = empty(tuple(d * R_ * 1.13), "Cld", cg)
        c.rotation_mode = "QUATERNION"
        c.rotation_quaternion = d.to_track_quat("Z", "Y")
        for j in range(6):
            sphere(g2_.uniform(0.11, 0.20), ((j - 2.5) * 0.14, g2_.uniform(-0.07, 0.07), g2_.uniform(-0.02, 0.03)), cw, c, 18, 1.1, 1, 0.55)
        popin(c, a0 + i, dur=10)
    curves(cg, "rotation_euler", fs, [(math.radians(16), 0, spin(f) * 0.8 + 0.004 * f) for f in fs])
    # sunlight
    s0 = round(sunl - 1)
    sn = empty((0, 0, 0), "Sun8")
    sphere(0.95, (0, 0, 0), x6.emit6("SunE", (1.0, 0.74, 0.16), 2.6), sn, 48)
    for i in range(14):
        q = 2 * math.pi * i / 14
        L_ = 0.55 if i % 2 else 0.36
        mesh("Ray", [(1.12 * math.cos(q - 0.10), 0, 1.12 * math.sin(q - 0.10)), (1.12 * math.cos(q + 0.10), 0, 1.12 * math.sin(q + 0.10)), ((1.12 + L_) * math.cos(q), 0, (1.12 + L_) * math.sin(q))], [(0, 1, 2)], x6.emit6("SunR", (1.0, 0.82, 0.30), 2.2), parent=sn, solid=0.07, smooth=False)
    face7(sn, -0.92, 0.10, 1.9, N, lambda f: (0.7, -0.5), 5, tie=None)
    key(sn, "location", [(s0 - 3, (-8.5, 1.5, 5.5), "BACK_OUT"), (s0 + 16, (-3.9, 0.6, 1.55))])
    curves(sn, "rotation_euler", fs, [(0, 0.05 * math.sin(f * 0.1), 0.45) for f in fs])
    hide(sn, s0 - 4)
    li = kit3.light("POINT", (-3.2, -1.6, 1.9), 0, 0.5, (1.0, 0.80, 0.45))
    key(li.data, "energy", [(s0, 0), (s0 + 16, 420)])
    # a few billion years: a counter, and plants all over
    y0, y1 = round(few), round(life + 2)
    steps = 9
    for i in range(steps):
        o = say(f"{0.5 * i:.1f} BILLION YEARS", (0, -2.3, -2.06), 0.34, goldm(), depth=0.07)
        hide(o, y0 + round((y1 - y0) * i / (steps - 1)) if i else y0 - 2, y0 + round((y1 - y0) * (i + 1) / (steps - 1)) if i < steps - 1 else None)
    hh = lambda d: 1 + 0.030 * float(np.clip(h[int(np.argmax(D @ np.array(d)))], -1.6, 2.2))   # noqa: E731
    T_ = [pr2.tree_round((0, 0, -60), 0.9, 3 + q, None, *c) for q, c in enumerate(((((0.16, 0.40, 0.12), (0.42, 0.66, 0.22)),), (((0.22, 0.46, 0.12), (0.56, 0.72, 0.26)),)))]
    pn = pr.pine((0, 0, -60), 1.0, 2)
    _c, me = cycad((0, 0, -60), 1.0, 3, h=1.1, leaves=16)
    cnt = 0
    for i in range(400):
        d = Vector((g2_.gauss(0, 1), g2_.gauss(0, 1), g2_.gauss(0, 1))).normalized()
        if hh(d) < 1.010 or cnt >= 74:
            continue
        cnt += 1
        s = g2_.uniform(0.055, 0.095)
        src = (T_[0], T_[1], pn, _c)[cnt % 4]
        e = empty(tuple(d * R_ * (hh(d) - 0.004)), "Plt", b)
        e.rotation_mode = "QUATERNION"
        e.rotation_quaternion = d.to_track_quat("Z", "Y")
        c = clone(src, (0, 0, 0), g2_.uniform(0, 360), s * (1.0 if src is not _c else 1.5))
        c.parent = e
        popin(e, y0 + 8 + round((y1 - y0) * 0.95 * g2_.random()), dur=10)
    fly(f0, f1, [(f0, (1.4, -7.4, 1.5), (0.0, 0, 0.15), 30, 7.0, 8), (water, (0.5, -7.9, 1.9), (-0.1, 0, 0.5), 30, 7.4, 8), (sunl + 6, (-0.3, -9.4, 1.9), (-1.0, 0, 0.45), 30, 8.9, 9), (few + 8, (0.0, -8.9, 1.5), (-0.7, 0, -0.32), 30, 7.9, 9), (life, (0.3, -8.5, 1.1), (-0.45, 0, -0.42), 30, 7.5, 8), (f1, (0.4, -8.2, 0.9), (-0.40, 0, -0.42), 30, 7.2, 8)], smooth=6, seed=7)
