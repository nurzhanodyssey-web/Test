"""Scenes z1-z4: step zero. The atom that is gone at once; then the whole universe"""
import k5
import pr2
import s3
import x6
from x6 import *  # noqa: F401,F403
from x6 import T, bright, curves, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q9 import *  # noqa: F401,F403
from q9 import (DARK6, DAY6, SPACE6, Vector, arc6, atom8, balls8, beam8, beard8, box, bpy, calendar8, clone, cuts, mood, cyclotron, cyl, dust, eye8, flipnum, forest, glass6, goldm, grave8, hardhat, helmet8, hopseg, kit3, letters, link, mat6, medic, mesh,  # noqa: F401
                np, nucmats, path, pebble8, perform, pillow, planet8, pr, random, rocket8, russiaflag, s1, s2, say, scaffold8, shelf8, sock, sparks8, specks8, sphere, stairs, stopwatch8, table118, torus, tube)


@scene("z1")
def z1(N):
    setup(N)
    bright(sun=(48, 0, -30), energy=2.6)
    zero = T("You go to zero.")
    z = T("zero.")
    jump = round(zero - 3)
    stairs(N, things=(1, 2), cloth=True, lit={0: -30, 1: -30, 2: -30, 3: z})
    X2, X3, H2, H3 = s3.X(2), s3.X(3), s3.H[2], s3.H[3]
    A, B = (X2 + 0.95, -1.15, H2), (X3 - 0.95, -1.30, H3)
    P = pr4.hero()
    way = path([(0, A), (jump, A), (jump + 17, B, "hop", 1.35)])
    perform(P, N, [(0, "77_02", 4.0, 1, 20), hopseg(jump, 92), (jump + 27, "77_02", 4.0, 1, 30)], way, lambda f: ((X2, -7, H2 + 1.6), 0.85) if f < 28 else ((X3, -0.4, H3 + 1.4), 0.9) if f < jump + 18 else ((X3, -0.4, H3 + 0.8), 0.9),
            R=[(1, "hips"), (30, "hips"), (42, "chin"), (jump - 8, "chin"), (jump, "down")], L=[(1, "down")])
    dust(B, jump + 16, 18, 0.7, 0.20, 5)
    zn = (X3, -s3.D / 2 - 0.03, H3 - 1.95 + 0.57)                              # the middle of the number 0 on the step
    fly(1, N + 1, [
        (1, (9.6, -8.2, 7.9), (11.6, -0.9, 7.3), 30, 7.6, 7),
        (jump - 8, (11.4, -8.9, 9.2), (13.5, -0.8, 8.9), 29, 8.6, 8),
        (jump + 17, (14.9, -9.0, 10.8), (15.5, -0.9, 9.9), 30, 8.2, 7),
        (jump + 26, (15.6, -7.6, 9.8), (X3, -1.5, 9.0), 31, 5.8, 7),
        (N - 5, (X3 + 0.05, -3.5, zn[2] + 0.03), zn, 31, 1.5, 8),
        (N, (X3, -2.35, zn[2]), (X3, 0, zn[2]), 31, 0.4, 8),
    ], smooth=3.0, seed=5, shakes=((jump + 17, 0.06, 12),), full=[(jump - 4, jump + 22), (N - 14, N)])


@scene("z2")
def z2(N):
    setup(N, bounces=(5, 2, 3, 5, 18))
    fl = bright(sun=(48, 0, -34), energy=2.6)
    og, el, dig, buy, build, y02, amer, tiny, fired, four, shots, they, maybe = (
        T("oganesson."), T("Element"), T("You can't dig"), T("You can't buy"), T("You have to build"), T("In 2002,"), T("American"), T("a tiny piece"), T("and fired"), T("For four"), T("Twenty-five"), T("And they got"), T("Maybe two."))
    k1, k2, k3, k4, k5_, k6, k7 = (round(f - 4) for f in (dig, buy, build, y02, four, shots, they))
    cuts([(1, DARK6, False), (k1, DAY6, True)], fl)

    @x6.part(None, k1)
    def _():
        go = round(el - 7)
        lit = round(el + 30)
        t, last = table118((0, 9.0, -0.4), 1.15, lit, N)
        for c in t.children:
            c.visible_shadow = False
        kit3.light("AREA", (-7, -2, 9), 1500, 5.0, (0.75, 0.85, 1.0), (0, 9, 0))
        kit3.light("AREA", (9, 1, -6), 700, 4.0, (1.0, 0.72, 0.45), (6, 9, -2))
        a = atom8((0, 0, 0), 0.46, N, None, True, 260)
        cv = arc6((0, 0, 0), (last.x, last.y - 0.5, last.z), 0.6)

        def at(f):
            u = ease((f - go) / (lit - go), "s") if f > go else 0.0
            return dict(loc=tuple(cv(u)), rot=(0, 0, 300 * u), scale=(0.46 * ease((f + 5) / 22)) * (1 - 0.93 * u))
        track(a, at)
        hide(a, None, lit)
        li = kit3.light("POINT", tuple(last + Vector((0, -1.2, 0))), 0, 0.5, (1.0, 0.66, 0.30))
        key(li.data, "energy", [(lit - 2, 0), (lit + 1, 300), (lit + 16, 90)])
        sparks8(tuple(last + Vector((0, -0.3, 0))), lit, lit + 4, N, 40, 3.4, 6, (1.0, 0.70, 0.25), 0.022)
        o = say("OGANESSON", (0.0, -1.2, -2.35), 0.60, x6.emit6("NameG", (1.0, 0.62, 0.16), 2.0), depth=0.08)
        popin(o, round(og) - 1)
        popout(o, go - 3)
        specks8(((-14, 14), (-9, 8), (-8, 8)), 300)
        fly(1, k1, [
            (1, (0.10, -0.62, 0.06), (0, 0, 0), 30, 0.5, 5),
            (7, (0.6, -2.2, 0.4), (0, 0, 0), 30, 2.0, 5),
            (24, (2.9, -6.6, 1.5), (0.0, 0, -0.45), 31, 7.0, 6),
            (go, (1.6, -7.8, 0.7), (0.1, 0, -0.45), 31, 7.7, 6),
            (lit - 4, (6.4, 0.6, -1.4), (last.x - 0.3, 9, last.z + 0.3), 30, 8.5, 7),
            (lit + 4, (8.6, 3.2, -2.2), (last.x - 0.15, 9, last.z + 0.1), 31, 6.0, 7),
            (k1, (5.2, -4.0, 0.6), (5.0, 9, -1.1), 30, 13, 9),
        ], smooth=3.6, seed=1, full=[(go, lit + 6)], shakes=((lit, 0.06, 10),))

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        cyl(150, 0.03, (0, 40, 0.017), grassg(), n=96)
        g = random.Random(4)
        forest([(g.uniform(-15, 15), g.uniform(8, 20), g.uniform(0.9, 1.4)) for _ in range(20)], 3, 7)
        cyl(0.62, 0.012, (0, 0, 0.036), mat6("HoleD", (0.10, 0.065, 0.045), 1.0, 0.0), n=40)
        torus(0.66, 0.095, (0, 0, 0.03), kit3.noise_mat("DgR", (0.36, 0.23, 0.13), (0.50, 0.34, 0.20), 5, 0.95, 0.1, 0.8, 12, dist=0.03), (0, 0, 0), None, 40, 10)
        pr2.mound((1.45, 0.5, 0.02), 0.95, 0.75, 0.55, "dirt", None, 1)
        h = pr4.hero()
        hardhat(h)
        up = k1 + 9
        Ls = [(k1, "waist"), (up - 3, "waist"), (up + 7, ((0.20, 0.46, 1.62), 1.0, (0.1, 0.5, 0.85), (-0.9, 0.2, 0.1)))]
        perform(h, N, [(k1, "77_02", 4.0, 1, 8)], (0, 0, -0.66), lambda f: ((0.1, -1.0, 0.3), 0.8) if f < up else ((0.5, -0.5, 1.15), 0.85), R=[(k1, "waist"), (up + 4, "waist"), (up + 14, "shrug")], L=Ls)
        lf = k5.hand("L", (0, 0), 8, Ls)
        s_ = sock((0, 0, 0), 0.50)
        track(s_, lambda f: dict(loc=tuple(Vector(lf(f)[0]) + Vector((-0.02, -0.06, -0.66 - 0.42))), rot=(6 * math.sin(f * 0.4), 9 * math.sin(f * 0.33), 20)))
        k5.sign5("NO Og HERE", (-1.35, 0.25, 0.02), 10, 1.15, 0.42, size=0.19, post=0.62)
        fly(k1, k2, [(k1, (-0.9, -3.5, 1.65), (0.0, 0, 0.75), 31, 3.6, 5), (k2, (0.3, -3.0, 1.45), (0.12, 0, 0.78), 31, 3.1, 5)], smooth=3, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        shelf8((0, 0.6, 0), (2, 0.25, 0.95), 3.9, 4, 3)
        shelf8((-4.0, 0.6, 0), None, 3.9, 4, 5)
        shelf8((4.0, 0.6, 0), None, 3.9, 4, 8)
        box((0.66, 0.02, 0.17), (0.25, 0.315, 1.235), mat6("TagY", (1.0, 0.84, 0.10), 0.6), 0.004)
        say("OGANESSON", (0.25, 0.302, 1.205), 0.072, ink(), depth=0.006)
        o = empty((0.25, 0.30, 1.40), "Sold")
        o.rotation_euler.y = math.radians(-7)
        box((0.80, 0.02, 0.24), (0, 0, 0), mat6("RedX", (0.95, 0.10, 0.10), 0.35, 0.4, coat=0.3), 0.01, parent=o)
        say("SOLD OUT", (0, -0.014, -0.055), 0.135, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.008, parent=o)
        popin(o, k2 + 9)
        h = pr4.hero()
        perform(h, N, [(k2, "77_02", 4.0, 1, 128)], (-0.72, -0.35, 0), lambda f: ((0.25, 0.3, 1.3), 0.9) if f < k2 + 17 else ((-0.4, -4, 1.6), 0.85), R=[(k2, "chin"), (k2 + 14, "chin"), (k2 + 24, "shrug")], L=[(k2, "down"), (k2 + 14, "down"), (k2 + 24, "shrug")])
        fly(k2, k3, [(k2, (1.35, -2.7, 1.62), (-0.10, 0.3, 1.32), 30, 3.1, 5), (k3, (0.85, -2.35, 1.55), (-0.12, 0.3, 1.34), 30, 2.75, 5)], smooth=3, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        C = Vector((0, 0, 1.55))
        P = s2.pack(150, 0.20, 5)
        o_ = np.argsort(np.linalg.norm(P, axis=1))
        P = P[o_]
        R_ = float(np.linalg.norm(P, axis=1).max()) + 0.2
        g = random.Random(6)
        K = [0 if g.random() < 0.45 else 1 for _ in P]
        n0 = 88
        balls8(P[:n0] + np.array(C), 0.20, K[:n0], nucmats(), "Core")
        scaffold8(2 * R_ + 0.7, 2 * R_ + 0.7, 3.5, 3)
        cyl(0.50, C.z - R_ + 0.42, (0, 0, 0), mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3), n=48, bevel=0.03, origin="b")
        f0, f1 = k3 + 4, round(y02 - 27)
        m = nucmats()
        for i in range(n0, 150):
            f = round(f0 + (f1 - f0) * (i - n0) / (150 - n0))
            p = C + Vector(P[i])
            d = (Vector(P[i]).normalized() + Vector((0, -0.3, 0.9))).normalized()
            q = sphere(0.20, tuple(p), m[K[i]], None, 20)
            key(q, "location", [(f - 8, tuple(p + d * 2.6), "QUAD_IN"), (f, tuple(p - d * 0.03), "SINE_OUT"), (f + 4, tuple(p))])
            hide(q, f - 8)
        cr = pr2.crane((5.4, 1.6, 0), 180, 0.42, 11.0, 50)
        ym = mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3)
        del ym
        hk = Vector((0.55, 0.1, 3.95))
        tube([(2.45, 1.35, 5.1), tuple(hk + Vector((0, 0, 0.3)))], 0.012, mat6("FmD", (0.12, 0.13, 0.15), 0.5), None, 8)
        bl = empty(tuple(hk), "Hook")
        sphere(0.20, (0, 0, 0), m[0], bl, 24)
        torus(0.07, 0.016, (0, 0, 0.24), mat6("FmD", (0.12, 0.13, 0.15), 0.5), (90, 0, 0), bl, 20, 8)
        track(bl, lambda f: dict(loc=(hk.x + 0.10 * math.sin(f * 0.12), hk.y, hk.z - 0.35 * ease((f - k3) / 60))))
        del cr
        h = pr4.hero()
        hardhat(h)
        perform(h, N, [(k3, "77_02", 4.0, 1, 62)], (-2.55, -1.35, 0), lambda f: ((0, 0, 2.2), 0.9), R=[(k3, "point"), (k3 + 30, "point"), (k3 + 42, "up"), (k3 + 52, "point"), (k3 + 62, "up")], L="hips")
        F = pr4.folk(5, 12, "now")
        w1 = medic("W1", dict(nose=0.5, jaw=0.3), (0.12, 0.08, 0.06), "short") if False else None
        del w1
        for i, (x, y, rz, k) in enumerate(((2.35, -1.2, -50, 1), (1.1, 2.2, 160, 2))):
            pr4.stand(F[k], (x, y, 0), rz)
        cnt = flipnum((2.75, -2.1, 0.95), [(k3, "88")] + [(round(f0 + (f1 - f0) * i / 10), str(88 + 3 * i)) for i in range(1, 11)], N, 0.85, None, goldm(), 3, 1.55)
        cnt.rotation_euler.z = math.radians(16)
        for x in (-0.55, 0.55):
            cyl(0.03, 0.55, (2.75 + x * 0.96, -2.0 + x * 0.27, 0.27), mat6("FmD", (0.12, 0.13, 0.15), 0.5), n=14)
        fly(k3, k4, [(k3, (-4.8, -6.2, 1.5), (-0.3, 0, 1.65), 30, 7.4, 8), (k3 + 45, (-1.0, -7.2, 2.5), (0.2, 0, 1.75), 30, 7.2, 8), (k4, (1.9, -7.3, 2.5), (0.75, 0, 1.60), 30, 7.2, 8)], smooth=5, seed=4)

    # ---- the laboratory: one set for the accelerator, the months and the shots
    @x6.part(k4, k6)
    def _():                                                                    # noqa: F811
        TX, BZ = 2.6, 1.50
        cyclotron((-4.6, 0, 0), N, None, (k4, k6))
        st = mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
        gl = glass6("PipeG", (0.94, 0.975, 1.0), (0.52, 0.72, 0.92), 1.7, 0.5)
        o = cyl(0.17, 4.9, (-0.40, 0, BZ), gl, (0, 90, 0), None, 40, cap=False)
        o.visible_shadow = False
        for x in (-2.8, -1.2, 0.4, 2.0):
            torus(0.19, 0.045, (x, 0, BZ), st, (0, 90, 0), None, 40, 12)
            cyl(0.05, BZ - 0.2, (x, 0, 0), st, n=16, origin="b")
            cyl(0.22, 0.05, (x, 0, 0), st, n=28, origin="b")
        # target: a ring on a post with the tiny disc in it
        cyl(0.05, BZ - 0.28, (TX, 0, 0), st, n=16, origin="b")
        cyl(0.26, 0.06, (TX, 0, 0), st, n=36, origin="b")
        torus(0.27, 0.045, (TX, 0, BZ), goldm(), (0, 90, 0), None, 48, 14)
        ds = empty((0, 0, 0), "Disc")
        cyl(0.225, 0.035, (0, 0, 0), mat6("CfM", (0.70, 0.74, 0.80), 0.16, 0.7, metal=0.95), (0, 90, 0), ds, 48, bevel=0.008)
        say("Cf", (-0.022, 0, -0.055), 0.17, mat6("CfT", (0.90, 0.16, 0.10), 0.4), (90, 0, -90), depth=0.006, parent=ds)
        put = round(tiny + 26)
        d1, d2 = medic("Ru", dict(nose=0.6, long=0.3, jaw=0.3), (0.46, 0.33, 0.20), "short"), medic("Us", dict(nose=0.3, cheeks=0.4, smile=0.4), (0.10, 0.08, 0.07), "receding", glasses="round")
        ax, ay = TX + 1.05, 0.10
        bx, by = TX - 0.35, 1.30
        fa, fb = -98, 8
        reach = ((0.10, 0.62, 1.50), 1.0, (-0.1, 1.0, 0.0), (-0.8, 0, -0.5))
        b0, b1 = round(four), k6 - 6
        Ra = [(k4, "down"), (round(tiny) - 4, "down"), (round(tiny) + 8, "chest"), (put - 8, "chest"), (put, reach), (put + 8, reach), (put + 20, "down"), (b0 + 200, "down")]
        perform(d1, N, [(k4, "77_02", 2.0, 1, 30), (round(tiny) + 2, "77_02", 4.0, 1, fa)], (ax, ay, 0), lambda f: ((bx, by - 3, 1.5), 0.6) if f < tiny else ((TX, 0, BZ), 0.9), R=Ra, L=[(k4, "down")])
        perform(d2, N, [(k4, "77_02", 7.0, 1, -12), (round(tiny) + 2, "77_02", 8.0, 1, fb)], (bx, by, 0), lambda f: ((ax, ay - 3, 1.5), 0.6) if f < tiny else ((TX, 0, BZ), 0.9), R=[(k4, "down"), (put + 30, "down"), (put + 42, "chin")], L=[(k4, "down")])
        rf = k5.hand("R", (ax, ay), fa, Ra)

        def dp(f):
            if f < put:
                p = Vector(rf(f)[0]) + Vector((-0.10, -0.02, 0.06))
                return dict(loc=tuple(p), rot=(0, 0, 0), scale=0.55 + 0.45 * ease((f - tiny) / 20))
            u = ease((f - put) / 5)
            p = (Vector(rf(put)[0]) + Vector((-0.10, -0.02, 0.06))).lerp(Vector((TX, 0, BZ)), u)
            return dict(loc=tuple(p), rot=(0, 0, 0), scale=1.0)
        track(ds, dp)
        hide(ds, round(tiny) - 2)
        russiaflag((ax + 0.75, 1.1, 0), 3.0, 1.25, N)
        x6_us = __import__("p6").usflag((bx - 1.9, 1.5, 0), 3.0, 1.25, N)
        del x6_us
        n = say("2002", (-0.4, -2.1, 0.02), 0.85, goldm(), depth=0.20)
        popin(n, round(y02) + 2)
        popout(n, round(tiny) - 4)
        fr = round(fired + 4)
        beam8(-2.9, TX - 0.03, 0, BZ, fr, k6 + 2, N, 0.55, 0.055, 0.28, glow=3.0)
        sparks8((TX - 0.06, 0, BZ), fr + 18, k6, N, 150, 1.7, 8, (1.0, 0.75, 0.30), 0.008, -1.0)
        # four months: the pages fly, the beards grow
        dm = (k6 - b0 + 8) / 4
        calendar8((TX + 2.65, 0.9, 0), [b0 + dm * (i + 0.55) for i in range(3)], None, 1.0).rotation_euler.z = math.radians(18)
        beard8(d1, b0 - 2, k6, 0.95, (0.46, 0.33, 0.20), N)
        beard8(d2, b0 - 2, k6, 0.80, (0.13, 0.11, 0.10), N)
        fly(k4, k6, [
            (k4, (-3.4, -8.6, 2.5), (-1.2, 0, 1.45), 29, 8.9, 9),
            (amer - 4, (-0.6, -8.0, 2.1), (0.2, 0, 1.35), 29, 8.1, 9),
            (tiny + 2, (1.5, -3.9, 1.75), (2.9, 0.2, 1.45), 30, 4.2, 6),
            (put - 2, (1.25, -1.25, 1.72), (TX + 0.25, 0.0, 1.50), 32, 1.75, 4),
            (put + 10, (0.9, -1.5, 1.72), (TX - 0.1, 0.0, 1.50), 32, 2.1, 4),
            (fr + 4, (-3.0, -4.2, 2.2), (-2.6, 0, 1.5), 29, 4.4, 7),
            (fr + 24, (-0.6, -2.9, 1.9), (0.9, 0, 1.45), 30, 3.2, 6),
            (b0 - 2, (1.5, -4.2, 1.75), (3.1, 0.4, 1.35), 30, 4.7, 7),
            (k6, (2.1, -3.9, 1.65), (3.4, 0.4, 1.30), 30, 4.4, 7),
        ], smooth=4, seed=6, full=[(put + 10, fr + 24)])

    @x6.part(k6, k7)
    def _():                                                                    # noqa: F811
        s_ = "25,000,000,000,000,000,000"
        n = len(s_)
        h = 1.05
        L = letters(s_, (0, 0.6, 0.20), h, goldm(), 0.26, 0.07)
        L = L if isinstance(L, (list, tuple)) else [L]
        W = 11.2
        beam8(-16, 14, -0.75, 2.05, k6, N, N, 0.9, 0.07, 0.62, spread=0.34, seed=3, glow=2.0)
        beam8(-16, 14, 1.9, 1.35, k6, N, N, 0.9, 0.07, 0.55, spread=0.55, seed=9, glow=2.0)
        del n, W
        xs = [o.location.x for o in L]
        a, b = min(xs), max(xs)
        for i, o in enumerate(L):
            f = k6 - 3 + 33 * i / len(L)
            z = o.location.z
            x, y = o.location.x, o.location.y
            key(o, "location", [(f - 1, (x, y, z + 3.4), "QUAD_IN"), (f + 5, (x, y, z), "SINE_OUT"), (f + 8, (x, y, z + 0.10), "SINE_IN"), (f + 11, (x, y, z))])
            hide(o, f - 1)
        fly(k6, k7, [(k6, (a - 0.6, -3.5, 1.25), (a + 1.2, 0.5, 0.70), 30, 4.2, 6), (k6 + 40, (b - 3.2, -4.2, 1.5), (b - 1.6, 0.5, 0.75), 29, 5.0, 7), (k7, (0.2, -16.3, 5.6), (0.0, 0.6, 0.80), 30, 17.3, 12)], smooth=4, seed=7, full=True)

    @x6.part(k7, None)
    def _():                                                                    # noqa: F811
        atomdesk(N, k7, N + 2, k7 + 6, None, round(maybe))
        fly(k7, N + 1, [(k7, (0.5, -3.9, 1.95), (0.0, 0.2, 1.42), 31, 4.1, 5), (maybe - 6, (0.05, -2.15, 1.55), (0.0, 0, 1.28), 32, 2.1, 3.5), (N, (-0.05, -2.45, 1.55), (0.12, 0, 1.30), 32, 2.4, 4)], smooth=4, seed=8)


def grassg():
    return kit3.noise_mat("GrG", (0.30, 0.52, 0.16), (0.50, 0.70, 0.26), 0.9, 0.95, 0.1, 0.5, 9, dist=0.03)


def atomdesk(N, f0, f1, pop, gone=None, second=None):
    """two men with very long beards look at one atom on a cushion"""
    wd = kit3.noise_mat("BnW", (0.42, 0.27, 0.16), (0.58, 0.40, 0.25), 3, 0.5, 0.3)
    cyl(0.44, 0.94, (0, 0, 0), mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3), n=64, bevel=0.03, origin="b")
    box((0.50, 0.50, 0.12), (0, 0, 0.99), mat6("Velv", (0.52, 0.06, 0.16), 0.95, 0.1), 0.052)
    for a in range(4):
        sphere(0.030, (0.25 * (1 if a % 3 == 0 else -1), 0.25 * (1 if a < 2 else -1), 0.99), goldm(), None, 16)
    del wd
    at = atom8((0, 0, 1.30), 0.052, N, None, False, 0, spin=1.3)
    w = 1.30
    K = [(pop - 1, (0.0001,) * 3, "BACK_OUT"), (pop + 8, (0.052,) * 3, "LINEAR")]
    if gone:
        K += [(gone - 4, (0.052,) * 3, "SINE_IN_OUT"), (gone - 1, (0.066,) * 3, "QUAD_IN"), (gone + 2, (0.0001,) * 3)]
    key(at, "scale", K)
    hide(at, pop - 1, gone + 2 if gone else None)
    if gone:
        dust((0, 0, 1.24), gone, 16, 0.34, 0.085, 3, 20)
        sparks8((0, 0, w), gone - 1, gone + 2, N, 26, 1.2, 4, (1.0, 0.62, 0.20), 0.007, 1)
        sparks8((0, 0, w), gone - 1, gone + 2, N, 26, 1.2, 5, (1.0, 0.62, 0.20), 0.007, -1)
    if second:
        q = say("?", (0.52, 0.0, 1.16), 0.34, mat6("QM", (0.96, 0.42, 0.05), 0.35, 0.5, coat=0.4), depth=0.07)
        popin(q, second)
        a2 = atom8((0.33, 0.12, 1.36), 0.036, N, None, False, 0, [(8, 1.85), (18, 3.0), (8, 4.2)], n=90)
        fs = list(range(0, N + 3))
        curves(a2, "scale", fs, [((0.036 if (f > second and (math.sin(f * 1.9) > -0.35)) else 0.0001),) * 3 for f in fs])
        hide(a2, second)
    d1, d2 = medic("Ru", dict(nose=0.6, long=0.3, jaw=0.3), (0.46, 0.33, 0.20), "short"), medic("Us", dict(nose=0.3, cheeks=0.4, smile=0.4), (0.10, 0.08, 0.07), "receding", glasses="round")
    g = gone or 9999
    t = gone + 12 if gone else 9999
    perform(d1, N, [(f0, "77_02", 2.0, 1, 62)], (-0.98, 0.28, 0), lambda f: ((0, 0, w), 0.95) if f < t else ((-0.2, -3, 1.5), 0.85) if f < t + 14 else ((0.98, 0.28, 1.6), 0.9), R=[(f0, "chest"), (g + 2, "chest"), (g + 14, "head")], L=[(f0, "down"), (g + 4, "down"), (g + 16, "head")])
    perform(d2, N, [(f0, "77_02", 7.0, 1, -62)], (0.98, 0.28, 0), lambda f: ((0, 0, w), 0.95) if f < t + 6 else ((-0.98, 0.28, 1.6), 0.9), R=[(f0, "down"), (g + 8, "down"), (g + 20, "shrug")], L=[(f0, "chin"), (g + 8, "chin"), (g + 20, "shrug")])
    beard8(d1, -60, -30, 0.95, (0.46, 0.33, 0.20), N)
    beard8(d2, -60, -30, 0.80, (0.13, 0.11, 0.10), N)
    for i, (d, e_) in enumerate((((-0.6, -1.1, 2.3), 16), ((0.8, -0.4, 2.2), 12))):
        q = kit3.light("AREA", d, e_, 0.5, ((1, 0.9, 0.75), (0.8, 0.9, 1.0))[i], (0, 0, w))
        q.visible_camera = False


@scene("z3")
def z3(N):
    setup(N, bounces=(5, 2, 3, 5, 18))
    bright(sun=(48, 0, -34), energy=2.6)
    gone, lives, thou, inall, seen, add, fast, blink, sonow, num, zero = T("gone."), T("This atom lives"), T("a thousandth"), T("In all of"), T("we've only"), T("Add their"), T("it's still"), T("a blink."), T("So right now,"), T("the number"), T("zero.")
    k1, k2, k3, k4 = (round(f - 4) for f in (lives, inall, add, sonow))

    @x6.part(None, k1)
    def _():
        atomdesk(N, 0, k1, -12, round(gone - 1))
        fly(1, k1, [(1, (0.35, -1.75, 1.50), (0.0, 0, 1.27), 33, 1.75, 3.5), (gone, (0.20, -2.0, 1.55), (0.0, 0, 1.30), 32, 2.0, 4), (k1, (0.05, -2.9, 1.75), (0.0, 0.1, 1.45), 31, 2.95, 5)], smooth=4, seed=1, shakes=((round(gone), 0.02, 8),))

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        pr_ = round(lives + 20)
        hd = lambda f: 0.0 if f < pr_ else 0.0035 * min(1.0, (f - pr_) / 2)       # noqa: E731
        stopwatch8((0, 0, 1.75), 1.25, hd, N, None, pr_)
        cyl(0.9, 0.20, (0, 0, 0), mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3), n=64, bevel=0.03, origin="b")
        a = atom8((-1.95, -0.35, 2.45), 0.115, N, None, False, 0, spin=1.6)
        key(a, "scale", [(pr_ - 1, (0.0001,) * 3, "BACK_OUT"), (pr_ + 6, (0.115,) * 3, "LINEAR"), (pr_ + 14, (0.115,) * 3, "BACK_IN"), (pr_ + 19, (0.0001,) * 3)])
        hide(a, pr_ - 1, pr_ + 19)
        for sg in (-1, 1):
            sparks8((-1.95, -0.35, 2.45), pr_ + 15, pr_ + 18, N, 24, 1.8, 4 + sg, (1.0, 0.62, 0.20), 0.012, sg)
        t = say("0.001 s", (1.85, -0.9, 0.02), 0.66, goldm(), depth=0.18)
        popin(t, round(thou - 1))
        h = pr4.hero()
        perform(h, N, [(k1, "77_02", 4.0, 1, 28)], (-1.75, -0.55, 0), lambda f: ((0, 0, 1.9), 0.85) if f < pr_ else ((-1.8, -0.8, 2.6), 0.9) if f < pr_ + 20 else ((-0.6, -5, 1.7), 0.85), R=[(k1, "down"), (pr_ + 22, "down"), (pr_ + 34, "shrug")], L=[(k1, "down"), (pr_ + 22, "down"), (pr_ + 34, "shrug")])
        fly(k1, k2, [(k1, (1.2, -5.6, 2.3), (0.0, 0, 1.75), 31, 5.7, 6), (pr_ + 6, (-0.9, -4.9, 2.1), (-0.55, 0, 1.85), 31, 4.9, 6), (k2, (0.6, -6.9, 1.9), (0.40, -0.2, 1.50), 31, 6.7, 7)], smooth=4, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        cyl(150, 0.03, (0, 40, 0.017), grassg(), n=96)
        g = random.Random(4)
        forest([(g.uniform(-16, 16), g.uniform(9, 22), g.uniform(0.9, 1.5)) for _ in range(22)], 3, 9)
        wh = mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3)
        it = []
        for i in range(40):
            x = -6.0 + i * 0.31
            it.append((x, 1.35, 0.42, 0.10, 0.04, 0.84, 0))
        it += [(0, 1.38, 0.28, 12.6, 0.04, 0.08, 0), (0, 1.38, 0.64, 12.6, 0.04, 0.08, 0)]
        boxset(it, [wh], "Fence")
        f0, f1 = round(inall + 16), round(add - 30)
        for i in range(5):
            x = -2.3 + 1.15 * i
            f = round(f0 + (f1 - f0) * i / 4)
            e = grave8((x, 0.35 + 0.12 * abs(i - 2), 0.03), "Og", f"No. {i + 1}", 0.92, (i - 2) * -5)
            key(e, "location", [(f - 1, (x, 0.35 + 0.12 * abs(i - 2), -1.1), "BACK_OUT"), (f + 7, (x, 0.35 + 0.12 * abs(i - 2), 0.03))])
            hide(e, f - 1)
            dust((x, 0.15 + 0.12 * abs(i - 2), 0.06), f + 1, 10, 0.45, 0.12, i + 3, 20)
            k5.candle5((x + 0.40, 0.02, 0.03), None) if False else None
        h = pr4.hero()
        Lh = [(k2, "chest"), (k3 + 99, "chest")]
        perform(h, N, [(k2, "77_02", 4.0, 1, -128)], (3.15, -0.75, 0.03), lambda f: ((-2.3 + 4.6 * min(1, max(0, (f - f0) / (f1 - f0))), 0.5, 0.5), 0.9), R="chest", L=Lh)
        fl = empty((0, 0, 0), "Bouq")                                             # a small bunch of flowers in the hands
        gr = mat6("StemG", (0.18, 0.46, 0.14), 0.7)
        rr = random.Random(3)
        for i in range(9):
            a, q = rr.uniform(0, 6.28), rr.uniform(0.02, 0.10)
            p = (q * math.cos(a), q * math.sin(a), 0.30 + rr.uniform(-0.04, 0.05))
            tube([(0, 0, 0), (p[0] * 0.4, p[1] * 0.4, 0.16), p], 0.006, gr, fl, 6)
            c = ((0.96, 0.30, 0.40), (1.0, 0.82, 0.16), (0.96, 0.96, 0.98))[i % 3]
            for j in range(6):
                b = j * math.pi / 3
                sphere(0.022, (p[0] + 0.030 * math.cos(b), p[1] + 0.030 * math.sin(b), p[2]), mat6(f"Petal{i % 3}", c, 0.6), fl, 10)
            sphere(0.018, (p[0], p[1], p[2] + 0.012), mat6("PetC", (0.95, 0.55, 0.08), 0.6), fl, 10)
        lf = k5.hand("L", (3.15, -0.75), -128, Lh, 0.03)
        track(fl, lambda f: dict(loc=tuple(Vector(lf(f)[0]) + Vector((0.02, 0.04, -0.06))), rot=(-12, 8, 0)))
        fly(k2, k3, [(k2, (2.0, -3.6, 1.65), (2.55, -0.5, 1.15), 31, 3.3, 5), (f0 + 8, (0.3, -5.0, 1.85), (0.55, 0, 1.0), 30, 5.0, 6), (k3, (0.3, -5.6, 1.75), (0.45, 0.2, 0.92), 30, 5.9, 7)], smooth=4, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        b0, b1 = round(fast - 2), round(blink + 12)
        cl = lambda f: ease((f - b0) / (b1 - b0), "s") if f < b1 + 2 else 1 - ease((f - b1 - 2) / 12, "s")   # noqa: E731
        eye8((0.3, 0.9, 2.75), 1.35, cl, N, lambda f: (10 * math.sin((f - k3) * 0.05), 3))
        # two bars: the five lives, and one blink
        dk = mat6("Step6b", (0.115, 0.135, 0.185), 0.38, 0.45, coat=0.25)
        L, xa = 4.7, -1.75
        for z, t, c, f0, f1, u1 in ((0.98, "5 ATOMS", (1.0, 0.56, 0.08), round(add + 12), round(add + 24), 0.045), (0.42, "1 BLINK", (0.16, 0.56, 0.95), b0, b1, 1.0)):
            box((L + 0.10, 0.16, 0.40), (xa + L / 2, -0.62, z), dk, 0.03)
            m = x6.emit6(f"Bar{t}", c, 1.0)
            q = empty((xa, -0.74, z), "BarH")
            box((1, 0.12, 0.28), (0.5, 0, 0), m, 0.0, parent=q)
            fs = list(range(0, N + 3))
            curves(q, "scale", fs, [(max(0.001, L * u1 * min(1, max(0, (f - f0) / (f1 - f0)))), 1, 1) for f in fs])
            say(t, (-2.68, -0.66, z - 0.11), 0.30, ink(), depth=0.08)
        for x in (xa + 0.5, xa + L - 0.5):
            cyl(0.04, 1.0, (x, -0.52, 0), mat6("FmD", (0.12, 0.13, 0.15), 0.5), n=14, origin="b")
        for i in range(5):
            a = atom8((xa + 0.12, -0.95, 1.52), 0.050, N, None, False, 0, [(8, 1.85), (18, 3.0), (8, 4.2)], n=60)
            f = round(add + 6 + 4 * i)
            key(a, "scale", [(f - 1, (0.0001,) * 3, "BACK_OUT"), (f + 2, (0.065,) * 3, "LINEAR"), (f + 3, (0.0001,) * 3)])
            hide(a, f - 1, f + 3)
        fly(k3, k4, [(k3, (-1.9, -5.9, 1.7), (-0.75, -0.3, 1.55), 30, 5.3, 6), (b0, (-0.6, -8.4, 2.3), (-0.25, 0, 1.95), 30, 7.8, 8), (k4, (0.1, -7.8, 2.3), (-0.15, 0, 1.95), 30, 7.2, 8)], smooth=5, seed=4)

    @x6.part(k4, None)
    def _():                                                                    # noqa: F811
        e = pr5.earth((0, 1.6, 1.95), 1.75, clouds=True)
        fs = list(range(0, N + 3))
        curves(e, "rotation_euler", fs, [(math.radians(12), 0, math.radians(-30 + 0.7 * (f - k4))) for f in fs])
        z0 = round(zero - 1)
        c0 = round(num + 6)
        st = max(5, (z0 - c0) // 5)
        seq = [(k4, "5")] + [(z0 - st * (4 - i) if i < 4 else z0, str(4 - i)) for i in range(5)]
        bd = flipnum((-2.35, 0.35, 1.28), seq, N, 1.35, None, goldm(), 1, 1.15)
        bd.rotation_euler.z = math.radians(8)
        for x in (-0.4, 0.4):
            cyl(0.035, 0.66, (-2.35 + x, 0.42, 0.33), mat6("FmD", (0.12, 0.13, 0.15), 0.5), n=14)
        say("Og ON EARTH", (-2.35, 0.20, 2.12), 0.235, ink(), (90, 0, 8), depth=0.05)
        o = number("0", (0.55, -1.6, 0.0), 2.3, goldm(), 0.34)
        key(o, "location", [(z0 - 7, (0.55, -1.6, 5.4), "QUAD_IN"), (z0, (0.55, -1.6, 0.0), "SINE_OUT"), (z0 + 4, (0.55, -1.6, 0.16), "SINE_IN"), (z0 + 8, (0.55, -1.6, 0.0))])
        hide(o, z0 - 7)
        dust((0.55, -1.6, 0), z0, 30, 1.7, 0.32, 6)
        h = pr4.hero()
        perform(h, N, [(k4, "77_02", 4.0, 1, 40)], (-3.55, -0.55, 0), lambda f: ((-2.35, 0.3, 1.4), 0.85) if f < z0 - 6 else ((0.5, -1.6, 1.2), 0.9), R=[(k4, "down"), (num, "down"), (num + 12, "chin")])
        fly(k4, N + 1, [(k4, (-1.6, -6.4, 2.3), (-1.1, 0.5, 1.75), 30, 7.0, 8), (num, (-2.0, -4.9, 1.75), (-1.75, 0.5, 1.60), 30, 5.3, 7), (z0 - 3, (-0.8, -7.2, 1.9), (-0.55, 0, 1.55), 30, 7.0, 8), (z0 + 22, (0.35, -6.2, 1.55), (0.50, -1.6, 1.20), 30, 4.7, 7), (N - 9, (0.55, -4.9, 1.30), (0.55, -1.6, 1.13), 30, 3.4, 7), (N, (0.55, -2.2, 1.14), (0.55, 0, 1.13), 30, 2.0, 7)], smooth=4, seed=5, shakes=((z0, 0.08, 14),))


@scene("z4")
def z4(N):
    setup(N, bounces=(5, 2, 3, 5, 18))
    fl = bright(sun=(48, 0, -30), energy=2.6)
    noth, right, why, step, cheat, only, earth_, now, every, bring, dia = T("Nothing can"), T("Right?"), T("Then why"), T("one more step?"), T("Because we've"), T("We only"), T("Earth."), T("So now,"), T("count everywhere."), T("And let's"), T("diamond.")
    k1, k2 = round(only - 4), round(now - 4)
    X3, X4, H3, H4 = s3.X(3), s3.X(4), s3.H[3], s3.H[4]
    mx = dict(SPACE6, amb=0.40, sun=2.8)                                       # the sky gets dark while we fall back
    mood([(1, DAY6), (k1 + 8, DAY6), (k1 + 30, mx), (k2 - 1, mx), (k2, SPACE6)])

    @x6.part(None, k1)
    def _():
        stairs(N, things=(2,), cloth=True, lit={0: -30, 1: -30, 2: -30, 3: -30})
        P = pr4.hero()
        at = (X3 - 1.15, -1.15, H3)
        perform(P, N, [(0, "77_02", 4.0, 1, 12), (round(why) + 2, "77_02", 6.0, 1, 62), (round(cheat) - 2, "77_02", 2.0, 1, 10)], at,
                lambda f: ((X3 - 0.6, -7, H3 + 1.6), 0.85) if f < why - 4 else ((X4, -0.3, H4 + 1.3), 0.95) if f < cheat - 2 else ((X3 - 0.9, -7, H3 + 1.2), 0.85),
                R=[(1, "hips"), (right - 4, "hips"), (right + 7, "present"), (why, "present"), (why + 12, "down"), (round(cheat) + 2, "down"), (round(cheat) + 15, "head")], L=[(1, "hips"), (why, "hips"), (why + 12, "down")])
        say("0", (X3 + 0.25, -0.2, H3 + 0.38), 0.95, glass6("Zg", (0.95, 0.98, 1.0), (0.45, 0.66, 0.90), 1.5, 0.5), depth=0.16)
        fly(1, k1, [
            (1, (X3 - 0.9, -5.6, H3 + 1.25), (X3 - 0.55, -0.8, H3 + 1.15), 31, 5.0, 6),
            (right, (X3 - 0.6, -4.3, H3 + 1.55), (X3 - 0.75, -0.9, H3 + 1.30), 32, 3.3, 5),
            (why + 6, (X3 - 0.9, -7.2, H3 + 1.1), (X3 + 0.6, -0.7, H3 + 1.9), 30, 7.0, 8),
            (step + 8, (X3 + 0.6, -8.0, H3 + 2.2), (X4 - 0.9, -0.3, H4 + 0.6), 30, 8.0, 8),
            (cheat - 3, (X3 + 1.6, -6.9, H3 + 3.3), (X4 - 0.5, -0.3, H4 + 0.9), 30, 7.2, 8),
            (cheat + 14, (X3 - 0.5, -4.1, H3 + 1.55), (X3 - 1.0, -1.0, H3 + 1.30), 32, 3.2, 5),
            (k1, (X3 - 0.7, -4.0, H3 + 1.55), (X3 - 1.05, -1.0, H3 + 1.32), 32, 3.1, 5),
        ], smooth=4.5, seed=1)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        # the whole staircase stands on one small ball
        stairs(N, things=(2,), cloth=True, lit={0: -30, 1: -30, 2: -30, 3: -30})
        P = pr4.hero()
        perform(P, N, [(k1, "77_02", 2.0, 1, 10)], (X3 - 1.15, -1.15, H3), None, R="shrug", L="shrug")
        R_ = 42.0
        pr5.earth((11.5, 0, -R_ + 0.8), R_, (-62, 0, -12), clouds=False)
        hl = sphere(R_ * 1.03, (11.5, 0, -R_ + 0.8), halo8((0.45, 0.72, 1.0)), None, 96)
        hl.visible_shadow = False
        pr5.stars(700, 900, 3, 1.5)
        c = Vector((11.5, 0, -R_ + 0.8))
        fly(k1, k2, [(k1, (12.5, -11.0, 11.6), (13.2, -0.6, 9.3), 30, 10.5, 9), (k1 + 14, (11.9, -28.0, 14.0), (11.9, 0, 5.5), 30, 28, 11), (k2, (11.5, -150.0, 26.0), tuple(c + Vector((0, 0, 15))), 30, 140, 16)], smooth=4, seed=2, full=True)
    key(fl, "hide_render", [(-20, False, "CONSTANT"), (k1, True, "CONSTANT")])

    @x6.part(k2, None)
    def _():                                                                    # noqa: F811
        pr5.stars(900, 700, 5, 1.3)
        e = pr5.earth((-9.5, 17, -6.5), 7.5, (18, 0, 35), clouds=True)
        del e
        sphere(7.85, (-9.5, 17, -6.5), halo8((0.45, 0.72, 1.0)), None, 72).visible_shadow = False
        planet8((13, 30, 6.5), 2.6, "gas", None, (0.80, 0.68, 0.50), 24)
        planet8((6.5, 24, -3.8), 1.1, "mars")
        planet8((-3.5, 30, 9.0), 1.0, "moon")
        rk, di, he = spaceride(N, k2, round(dia) - 10)
        pa = path([(k2, (-5.5, 2.5, -2.6)), (k2 + 45, (-0.6, 0.2, 0.0)), (N, (1.6, -0.3, 0.25))])
        track(rk, lambda f: dict(loc=tuple(Vector(pa(f)) + Vector((0, 0, 0.07 * math.sin(f * 0.11)))), rot=(5 * math.sin(f * 0.07), -12 + 9 * ease((f - k2) / 60) + 2 * math.sin(f * 0.09), 14)))
        for i, (x, y, z, r, sd) in enumerate(((3.6, 1.6, -1.5, 0.35, 3), (4.9, 3.2, 1.7, 0.5, 5), (-2.5, 4.0, 2.4, 0.4, 8))):
            o = pr5.rock((x, y, z), r, sd)
            track(o, lambda f, x=x, y=y, z=z, i=i: dict(loc=(x - 0.030 * (f - k2), y, z), rot=(f * (0.8 + 0.3 * i), f * 0.6, 0)))
        fly(k2, N + 1, [(k2, (1.8, -8.6, 1.6), (-2.6, 1.0, -1.0), 29, 9.5, 9), (k2 + 42, (1.9, -5.6, 1.3), (-0.2, 0, 0.55), 30, 5.9, 7), (bring, (0.9, -4.4, 1.35), (0.25, 0, 0.65), 31, 4.5, 6), (N, (0.4, -3.3, 1.55), (0.95, -0.2, 0.95), 32, 3.2, 5)], smooth=5, seed=3)


def spaceride(N, f0, dia=None, name="Hero"):
    """the hero in the front seat, the big diamond in the seat behind with a belt. Returns (rocket, diamond, hero)"""
    from p6 import brilliant
    rk = rocket8((0, 0, 0), N)
    h = pr4.hero(name)
    helmet8(h)
    h.ob.parent = rk
    perform(h, N, [(f0, "77_02", 4.0, 1, 62)], (0.50, 0, -0.60), None, R=[(f0, "hold"), (f0 + 20, "hold"), (f0 + 32, "up"), (f0 + 52, "up"), (f0 + 64, "hold")], L="hold")
    box((0.42, 0.50, 0.10), (-0.72, 0, 0.30), mat6("SeatB", (0.16, 0.17, 0.20), 0.7), 0.04, parent=rk)
    d = empty((-0.72, 0, 0.86), "DiaH", rk)
    g = brilliant(0.46, (0, 0, 0), d)
    g.rotation_euler = (math.radians(14), math.radians(-10), 0)
    for m in g.data.materials:                                                 # in the dark the stone shines a little by itself
        for n in m.node_tree.nodes:
            if n.type == "EMISSION":
                n.inputs[0].default_value, n.inputs[1].default_value = (0.62, 0.82, 1.0, 1), 0.30
    for i, (q, e_) in enumerate((((-1.3, -1.3, 2.0), 40), ((-0.1, -0.9, 1.9), 26))):
        li = kit3.light("AREA", q, e_, 0.35, ((1, 0.98, 0.95), (0.85, 0.92, 1.0))[i], (-0.72, 0, 0.86))
        li.visible_camera = False
        li.parent = rk
    bl = mat6("BeltB", (0.08, 0.09, 0.11), 0.6)
    P = [(-0.72 + 0.06, -0.44 * math.cos(a) * 1.02, 0.52 + 0.62 * math.sin(a)) for a in np.linspace(0, math.pi, 24)]
    V = []
    for x, y, z in P:
        V += [(x - 0.045, y, z), (x + 0.045, y, z)]
    mesh("BeltS", V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], bl, parent=rk, solid=0.012)
    box((0.13, 0.03, 0.10), (-0.66, -0.44, 0.66), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), 0.01, parent=rk)
    return rk, d, h
