"""Scenes e6, e7: the orange crystal; the Earth as a cook"""
import k5
import x6
from x6 import *  # noqa: F401,F403
from x6 import T, bright, curves, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q8 import *  # noqa: F401,F403
from q8 import (Vector, arc6, balance6, bismuth, box, bpy, chefhat, clip8, conehat, cross6, cyl, cycad, dust, face7, faceter, flame6, forest, glass6, goldm, island, jar8, kit3, kyaw, letters, link, magnifier, mat6, mesh, microscope, mineral, np, pagoda, path,  # noqa: F401
                pebble8, perform, pr, pr2, random, say, scroll6, sparks8, sphere, stall8, stamp6, steth, medic, torus, tray8, tube, vapor)

OR = (0.96, 0.42, 0.05)


def expert(name="Exp"):
    p = pr4.guy(name, "suit", dict(nose=0.2, nosew=0.5, cheeks=0.5, jaw=0.2, smile=0.6), top=("short", (0.93, 0.93, 0.90)), pants=(0.20, 0.24, 0.34), hair=(0.05, 0.04, 0.035), hair_style="short", skin="tan", fingers=0.5)
    return p


@scene("e6")
def e6(N):
    setup(N, bounces=(7, 3, 3, 9, 18))
    bright(sun=(48, 0, -34), energy=2.7)
    cry, y10, mya, buys, little, market, nothing, cuts, cant, lab, never, nature, brand, nobody, second, one, third, weigh, clip = (
        T("the crystal."), T("In 2010,"), T("Myanmar,"), T("a gem expert"), T("a little orange"), T("at a market."), T("Nothing special."), T("He cuts it,"), T("and he can't"), T("So he sends"), T("And the lab"), T("it in nature."), T("It's a brand"),
        T("And nobody"), T("a second one."), T("One stone."), T("A third"), T("It weighs"), T("a paper clip."))
    k1, k2, k3, k4, k5_, k6_, k7, k8, k9 = (round(f - 4) for f in (y10, nothing, cuts, lab, never, brand, nobody, one, weigh))
    pw = mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3)

    @x6.part(None, k1)
    def _():
        for x in (-2.9, -1.45, 0.0):
            cyl(0.42, 0.95, (x, 0.0, 0), pw, n=64, bevel=0.03, origin="b")
        stamp6((-2.9, 0, 1.24), 0.70, 8, glow=0.15)
        c, _m = cycad((-1.45, 0, 0.95), 0.42, 2, None, h=0.72, cones=3, leaves=26)
        g = kyaw(0.34, (0, 0, 0), None, 1.6, N)
        f0 = round(cry - 6)
        key(g, "location", [(f0 - 9, (0, 0, 5.2), "QUAD_IN"), (f0, (0, 0, 1.34), "SINE_OUT"), (f0 + 5, (0, 0, 1.50), "SINE_IN_OUT"), (f0 + 12, (0, 0, 1.42))])
        hide(g, f0 - 9)
        for i, (d, e_) in enumerate((((-1.3, -0.6, 2.6), 60), ((1.4, 0.8, 2.0), 45))):
            kit3.light("AREA", d, e_, 0.5, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (0, 0, 1.4)).visible_camera = False
        fly(1, k1, [(1, (-2.6, -3.6, 1.75), (-2.1, 0, 1.25), 31, 3.6, 5), (f0 - 4, (-0.5, -3.3, 1.70), (-0.30, 0, 1.35), 32, 3.3, 5), (k1, (0.35, -1.9, 1.55), (0.0, 0, 1.40), 34, 1.95, 4)], smooth=5, seed=1, shakes=((f0, 0.03, 8),))

    @x6.part(k1, k3)
    def _():                                                                    # noqa: F811
        cyl(150, 0.03, (0, 40, 0.017), kit3.noise_mat("MkS", (0.72, 0.56, 0.38), (0.84, 0.68, 0.48), 0.6, 0.95, 0.1, 0.4, 8, dist=0.02), n=96)
        pagoda((-5.2, 21, 0), 1.25)
        pagoda((7.5, 30, 0), 0.95)
        pagoda((16, 26, 0), 0.7)
        g = random.Random(5)
        forest([(g.uniform(-26, 26), g.uniform(30, 48), g.uniform(1.6, 2.4)) for _ in range(26)], 3, 4)
        for x, y, s_ in ((-8.5, 9, 0.9), (9.0, 10, 1.0), (1.6, 16, 1.0), (-13, 15, 1.1), (14, 16, 1.1)):
            pr.palm((x, y, 0), s_, int(x * 3) % 7, 0.4)
        stall8((0, 0.9, 0), 0, seed=1)
        stall8((-3.3, 1.5, 0), 10, ((0.14, 0.40, 0.70), (0.96, 0.94, 0.88)), 2)
        stall8((3.4, 1.6, 0), -12, ((0.95, 0.66, 0.14), (0.96, 0.94, 0.88)), 3)
        stall8((-5.6, 6.0, 0), 20, ((0.20, 0.55, 0.32), (0.96, 0.94, 0.88)), 4)
        stall8((5.9, 6.2, 0), -20, ((0.80, 0.25, 0.45), (0.96, 0.94, 0.88)), 5)
        y = letters("MYANMAR 2010", (0.0, -1.75, 0.04), 0.42, goldm()) if False else say("MYANMAR 2010", (-0.1, -1.9, 0.05), 0.40, goldm(), depth=0.12)
        popin(y, mya - 2)
        popout(y, buys + 22)
        sel = pr4.lady("Sel", (0.30, 0.46, 0.62), (0.62, 0.20, 0.30), (0.05, 0.04, 0.035), "bun", "long", 0.10, skin="tan")
        conehat(sel)
        get, ho = round(little + 2), round(little + 12)
        pay = round(market + 4)
        ex = expert()
        bx, by = 0.52, -0.30
        fc = 168
        # the stone: the tray, his hand, back at the front of the stall for the close look
        low = ((0.10, 0.52, 1.02), 1.0, (-0.1, 0.9, -0.35), (0, 0, -1))
        hi = ((0.02, 0.38, 1.50), 1.0, (-0.3, 0.3, 0.9), (-0.9, -0.3, 0.2))
        A = round(buys + 20)
        L = [(k1, "down"), (A - 2, "down"), (A + 8, low), (get, low), (ho, hi), (round(nothing) - 2, hi), (round(nothing) + 12, "shrug")]
        R = [(k1, "down"), (pay - 8, "down"), (pay + 2, low), (pay + 10, low), (pay + 20, "down"), (round(nothing), "down"), (round(nothing) + 12, "shrug")]
        at = path([(k1, (4.3, -0.85, 0.02)), (A, (bx, by, 0.02))])
        perform(ex, N, [(k1 - 10, "104_19", 1.2, 1.28, -98), (A, "77_02", 3.0, 1, fc), (round(nothing) - 2, "77_02", 5.0, 1, 42)], at, lambda f: ((at(f)[0] - 3, -2.0, 1.4), 0.5) if f < A - 6 else ((bx - 0.1, 0.75, 1.0), 0.9) if f < get + 4 else ((bx + 0.3, by + 0.5, 1.60), 0.7) if f < nothing else ((0.3, -5, 1.5), 0.85), R=R, L=L)
        perform(sel, N, [(k1, "77_02", 7.0, 1, 5)], (0.25, 1.75, 0.02), lambda f: ((bx, by, 1.4), 0.9) if f > A - 10 else ((-1.5, -4, 1.4), 0.7), R=[(k1, "table"), (pay, "table"), (pay + 8, "give"), (pay + 26, "give"), (pay + 34, "table")], L="table")
        st = empty((0, 0, 0), "St")
        pebble8(0.032, OR, 4, st)
        lf = k5.hand("L", (bx, by), fc, L, 0.02)
        rest = Vector((0.40, 0.60, 0.965))

        def sp(f):
            u = ease((f - get) / 5)
            p = rest.lerp(Vector(lf(f)[0]) + Vector((0.0, 0.03, 0.115)), u)
            return dict(loc=tuple(p), rot=(f * 2.0 * u, f * 3.0 * u, 0), scale=1 + 0.5 * u)
        track(st, sp)
        hide(st, None, round(nothing) + 2)
        for s_, m0, m1 in ((3, 0, 0), (5, 1, 1)):
            del s_, m0, m1
        for i, (x, yy, rz, k) in enumerate(((-3.0, 2.6, 15, 1), (3.3, 2.7, -12, 3), (-3.0, -0.1, 165, 2), (4.4, 0.0, 200, 4))):
            if i == 0:
                F = pr4.folk(5, 9, "now")
            pr4.stand(F[k], (x, yy, 0.02), rz)
        # nothing special: the same stone among the others, with its tag
        q = round(nothing)
        tb = empty((0.0, -14.0, 0), "Close")
        box((3.4, 2.2, 0.08), (0, 0.2, 0.86), kit3.noise_mat("Bamb", (0.68, 0.54, 0.28), (0.84, 0.70, 0.42), 4, 0.5), 0.01, parent=tb)
        tray8((0, 0, 0.90), 1.25, 0.72, 46, 77, tb, 0, 0.070, skip=(0.0, -0.05, 0.17))
        pebble8(0.088, OR, 4, tb, (0, -0.05, 0.99))
        tg = empty((0.0, -0.425, 0.90), "Tag", tb)
        tg.rotation_euler.x = math.radians(-13)
        box((0.66, 0.014, 0.125), (0, 0, 0.065), mat6("TagW", (0.97, 0.95, 0.88), 0.8), 0.006, parent=tg)
        say("NOTHING SPECIAL", (0, -0.010, 0.045), 0.062, ink(), depth=0.006, parent=tg)
        popin(tg, q + 3)
        fly(k1, k2, [
            (k1, (-2.4, -8.6, 3.5), (-0.6, 1.5, 2.05), 29, 9.5, 9),
            (mya + 14, (-0.3, -6.9, 2.0), (0.2, 0.3, 1.35), 30, 6.8, 8),
            (A, (1.1, -4.2, 1.75), (0.55, 0.2, 1.25), 30, 4.3, 6),
            (ho + 2, (1.55, -2.2, 1.66), (0.52, 0.0, 1.38), 31, 2.5, 4.5),
            (k2, (1.35, -1.85, 1.62), (0.48, 0.0, 1.45), 31, 2.1, 4.5),
        ], smooth=5, seed=2)
        fly(k2, k3, [(k2, (0.50, -15.45, 1.95), (0.02, -14.05, 1.00), 33, 1.7, 4.5), (k3, (0.18, -15.05, 1.60), (0.0, -14.08, 1.02), 34, 1.15, 4)], smooth=4, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        wd = kit3.noise_mat("BnW", (0.42, 0.27, 0.16), (0.58, 0.40, 0.25), 3, 0.5, 0.3)
        box((2.9, 1.1, 0.07), (0, 0.1, 0.80), wd, 0.02)
        for x in (-1.3, 1.3):
            for y in (-0.3, 0.5):
                box((0.09, 0.09, 0.78), (x, y, 0.39), wd, 0.01)
        cut = round(cant - 8)
        _e, lh = faceter((-0.30, 0, 0.835), N, (k3 - 30, cut + 4), s=0.95)
        lap = Vector((-0.30 - 0.16 * 0.95 + 0.17, -0.05, 0.835 + lh))
        arm = empty((0, 0, 0), "Arm")
        stl = mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85)
        cyl(0.012, 0.36, (0, 0, 0.27), stl, parent=arm, n=16)
        cyl(0.026, 0.06, (0, 0, 0.43), mat6("FmD", (0.12, 0.13, 0.15), 0.5), parent=arm, n=20)
        cyl(0.022, 0.03, (0, 0, 0.085), goldm(), parent=arm, n=20)
        ro = pebble8(0.062, OR, 4, arm, (0, 0, 0.035))
        gm_ = kyaw(0.066, (0, 0, 0.022), arm, tilt=180)
        hide(ro, None, cut)
        hide(gm_, cut)
        up = lambda f: ease((f - cut) / 9)                                     # noqa: E731
        track(arm, lambda f: dict(loc=(lap.x + 0.012 * math.sin(f * 0.9) + 0.10 * up(f), lap.y, lap.z + 0.008 + 0.16 * up(f) + 0.006 * max(0, math.sin(f * 0.35)) * (1 - up(f))), rot=(0, 34 - 8 * up(f), 14 * f * (1 - up(f)) * 0.5)))
        sparks8((lap.x, lap.y - 0.02, lap.z + 0.012), k3 - 2, cut, N, 90, 1.6, 3, dirx=-1.0, s=0.006)
        vapor((lap.x, lap.y, lap.z), k3 - 10, cut, N, rate=0.5, s=0.06, spread=0.10, drop=False, life=20, seed=3, up=0.12, rim=0.02)
        for i, (d, e_) in enumerate((((lap.x - 0.5, -0.5, 1.9), 9), ((lap.x + 0.6, 0.4, 1.7), 7))):
            kit3.light("AREA", d, e_, 0.2, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], tuple(lap)).visible_camera = False
        ex = expert()
        hr = ((0.16, 0.42, 1.26), 1.0, (-0.3, 0.8, 0.1), (-0.5, 0, -0.8))
        q = round(cant + 4)
        perform(ex, N, [(k3, "77_02", 3.0, 1, 0)], (-0.28, 0.98, 0.0), lambda f: ((lap.x, lap.y, lap.z), 0.9) if f < q + 12 else ((0.5, -4, 1.9), 0.8), R=[(k3, hr), (q, hr), (q + 12, "chin")], L=[(k3, hr), (q + 2, hr), (q + 12, "chest")])
        pk = mat6("QM", (0.96, 0.42, 0.05), 0.35, 0.5, coat=0.4)
        for i, (x, z, h, r) in enumerate(((-0.95, 1.55, 0.38, 14), (0.38, 1.62, 0.46, -12), (-0.28, 2.02, 0.34, 3))):
            o = say("?", (x, 0.95, z), h, pk, (90, r, 0), depth=0.10)
            popin(o, q + 4 + 7 * i)
        fly(k3, k4, [(k3, (0.48, -0.92, 1.52), (lap.x, lap.y, lap.z + 0.05), 34, 1.05, 3.5), (cut - 2, (0.25, -1.05, 1.45), (lap.x, lap.y, lap.z + 0.07), 34, 1.05, 3.5), (q + 10, (0.45, -2.6, 1.72), (-0.18, 0.5, 1.48), 31, 3.0, 5), (k4, (0.30, -2.9, 1.72), (-0.20, 0.5, 1.50), 31, 3.3, 5)], smooth=5, seed=4)

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        ex = expert()
        th = k4 + 11
        lw = ((0.14, 0.34, 1.02), 1.0, (0, 0.8, 0.3), (-0.8, 0, 0.5))
        fl = ((0.10, 0.60, 1.60), 1.0, (0, 0.8, 0.6), (-0.6, 0.3, 0.4))
        perform(ex, N, [(k4, "77_02", 3.0, 1, 74)], (-4.4, 0, 0), lambda f: ((1.0, 0, 1.8), 0.9), R=[(k4, lw), (th - 5, lw), (th + 1, fl), (th + 12, fl), (th + 22, "down")], L=[(k4, lw), (th - 5, lw), (th + 1, fl), (th + 12, fl), (th + 22, "down")])
        # the laboratory
        W = empty((3.2, 0.6, 0), "LabH")
        wl, gl = mat6("LbW", (0.95, 0.96, 0.98), 0.4, 0.4, coat=0.2), mat6("LbG", (0.28, 0.46, 0.62), 0.06, 0.8, coat=0.8)
        box((4.4, 3.0, 3.0), (0, 0.9, 1.5), wl, 0.04, parent=W)
        for z in (1.02, 2.20):
            box((1.55, 0.03, 0.72), (1.12, -0.61, z), gl, 0.0, parent=W)
        box((1.25, 0.03, 0.55), (-0.95, -0.61, 2.28), gl, 0.0, parent=W)
        box((4.5, 3.1, 0.14), (0, 0.9, 3.07), mat6("LbT", (0.16, 0.42, 0.72), 0.4), 0.02, parent=W)
        say("LAB", (0, -0.35, 3.14), 0.85, mat6("LbT", (0.16, 0.42, 0.72), 0.4), depth=0.22, parent=W)
        box((1.15, 0.02, 1.75), (-1.0, -0.605, 0.875), x6.emit6("LbIn", (1.0, 0.97, 0.90), 1.6), 0, parent=W)
        sl = [box((0.58, 0.05, 1.75), (-1.0 + s * 0.29, -0.64, 0.875), gl, 0.005, parent=W) for s in (-1, 1)]
        ar = th + 21
        for s, o in zip((-1, 1), sl):
            x0 = -1.0 + s * 0.29
            key(o, "location", [(ar - 10, (x0, -0.64, 0.875), "CUBIC_OUT"), (ar - 3, (x0 + s * 0.55, -0.64, 0.875), "LINEAR"), (ar + 2, (x0 + s * 0.55, -0.64, 0.875), "CUBIC_IN"), (ar + 8, (x0, -0.64, 0.875))])
        pc = empty((0, 0, 0), "Parc")
        box((0.40, 0.30, 0.28), (0, 0, 0), kit3.noise_mat("Card6", (0.66, 0.48, 0.30), (0.76, 0.58, 0.38), 5, 0.9), 0.012, parent=pc)
        box((0.41, 0.05, 0.29), (0, 0, 0), mat6("Tape", (0.84, 0.74, 0.52), 0.5), 0.003, parent=pc)
        say("FRAGILE", (0, -0.155, -0.03), 0.068, mat6("PoR", (0.72, 0.10, 0.12), 0.5), depth=0.006, parent=pc)
        rf = k5.hand("R", (-4.4, 0), 74, [(k4, lw), (th - 5, lw), (th + 1, fl), (th + 12, fl), (th + 22, "down")])
        lf = k5.hand("L", (-4.4, 0), 74, [(k4, lw), (th - 5, lw), (th + 1, fl), (th + 12, fl), (th + 22, "down")])
        mid = lambda f: (Vector(rf(f)[0]) + Vector(lf(f)[0])) / 2 + Vector((0.05, 0, 0.05))   # noqa: E731
        a0 = mid(th)
        cv = arc6(tuple(a0), (2.2, 0.35, 0.75), 1.55)

        def pp(f):
            if f <= th:
                return dict(loc=tuple(mid(f)), rot=(0, 0, 0))
            u = min(1, (f - th) / (ar - th))
            return dict(loc=tuple(cv(u)), rot=(0, 540 * u, 0))
        track(pc, pp)
        hide(pc, None, ar + 1)
        fly(k4, k5_, [(k4, (-3.6, -4.2, 1.7), (-3.9, 0, 1.25), 30, 4.4, 6), (th + 2, (-2.0, -6.6, 2.0), (-1.9, 0, 1.75), 30, 6.6, 8), (ar, (0.9, -8.3, 2.2), (1.9, 0, 1.95), 30, 8.2, 9), (k5_, (1.7, -6.4, 1.9), (2.4, 0, 1.75), 30, 6.3, 9)], smooth=4, seed=5, full=[(th - 2, ar + 2)])

    @x6.part(k5_, k6_)
    def _():                                                                    # noqa: F811
        nx, nz = 13, 6
        cw = 0.56
        x0, z0 = -(nx - 1) * cw / 2, 0.55
        fr, bk = mat6("CbF", (0.93, 0.94, 0.96), 0.4, 0.4, coat=0.2), x6.emit6("CbB", (0.90, 0.95, 1.0), 0.75)
        box((nx * cw + 0.14, 0.03, nz * cw + 0.14), (0, 1.52, z0 + (nz - 1) * cw / 2), bk, 0)
        for i in range(nx + 1):
            box((0.045, 0.42, nz * cw + 0.10), (x0 - cw / 2 + i * cw, 1.32, z0 + (nz - 1) * cw / 2), fr, 0)
        for j in range(nz + 1):
            box((nx * cw + 0.10, 0.43, 0.045), (0, 1.32, z0 - cw / 2 + j * cw), fr, 0)
        g = random.Random(4)
        COL = [(0.56, 0.20, 0.78), (0.10, 0.62, 0.35), (0.16, 0.36, 0.86), (0.90, 0.12, 0.20), (0.94, 0.80, 0.18), (0.20, 0.72, 0.80), (0.94, 0.52, 0.66), (0.90, 0.91, 0.94), (0.34, 0.36, 0.42), (0.52, 0.72, 0.20)]
        cells = [(i, j) for j in range(nz) for i in range(nx)]
        for i, j in cells:
            mineral(g.randrange(5), COL[g.randrange(len(COL))], 0.155, None, (x0 + i * cw, 1.28, z0 - cw / 2 + 0.035 + j * cw), seed=i * 7 + j)
        order = sorted(cells, key=lambda c: c[0] + 0.35 * abs(c[1] - 2.5) + g.random() * 1.3)
        f0, f1 = round(never + 14), round(nature + 2)
        red = x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5)
        for k, (i, j) in enumerate(order):
            c = cross6((x0 + i * cw, 1.04, z0 + j * cw), 0.17, (0, 0, 0), red)
            popin(c, round(f0 + (f1 - f0) * (k / len(order)) ** 0.85), dur=6)
        # bench, microscope, the stone, the scientist
        box((2.5, 0.75, 0.06), (0.45, -0.35, 0.86), fr, 0.015)
        for x in (-0.6, 1.5):
            box((0.10, 0.60, 0.84), (x, -0.35, 0.42), fr, 0.01)
        microscope((-0.28, -0.36, 0.89), 90, 1.15)
        cyl(0.17, 0.03, (0.85, -0.38, 0.905), mat6("CpD", (0.13, 0.14, 0.17), 0.5), n=48)
        kyaw(0.15, (0.85, -0.38, 1.13), None, 2.2, N)
        cyl(0.012, 0.10, (0.85, -0.38, 0.965), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), n=12)
        for i, (d, e_) in enumerate((((0.35, -1.0, 1.9), 14), ((1.4, 0.2, 1.7), 10))):
            kit3.light("AREA", d, e_, 0.25, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (0.85, -0.38, 1.1)).visible_camera = False
        d = medic("Sci", dict(nose=0.7, long=0.4, cheeks=-0.3), (0.72, 0.70, 0.66), "receding")
        up = round(never + 24)
        perform(d, N, [(k5_, "77_02", 6.0, 1, 74)], (-0.92, -0.42, 0), lambda f: ((-0.2, -0.36, 1.15), 0.95) if f < up else ((-0.2 + 0.03 * (f - up), 1.2, 1.9), 0.85) if f < nature + 6 else ((0.5, -5, 1.6), 0.85), R=[(k5_, "table"), (round(nature), "table"), (round(nature) + 12, "head")], L=[(k5_, "table"), (round(nature) + 2, "table"), (round(nature) + 14, "head")])
        o = say("0 MATCHES", (0, 1.30, z0 + nz * cw - 0.06), 0.50, mat6("CntR", (0.92, 0.12, 0.10), 0.4, 0.4, coat=0.3), depth=0.14)
        popin(o, round(nature) + 2)
        fly(k5_, k6_, [(k5_, (0.9, -3.2, 1.55), (0.15, -0.2, 1.20), 31, 3.1, 5), (never + 22, (1.1, -4.6, 1.95), (0.1, 0.6, 1.60), 30, 5.3, 7), (nature, (0.3, -6.6, 2.15), (0, 0.9, 1.95), 29, 7.5, 9), (k6_, (-0.2, -6.3, 2.20), (0, 0.9, 2.10), 29, 7.2, 9)], smooth=5, seed=6)

    @x6.part(k6_, k7)
    def _():                                                                    # noqa: F811
        cyl(0.66, 0.85, (0.95, 0, 0), pw, n=64, bevel=0.03, origin="b")
        vel = mat6("Velv", (0.52, 0.06, 0.16), 0.95, 0.1)
        o = box((0.84, 0.84, 0.19), (0.95, 0, 0.945), vel, 0.085)
        del o
        for a in range(4):
            sphere(0.05, (0.95 + 0.41 * (1 if a % 3 == 0 else -1), 0.41 * (1 if a < 2 else -1), 0.95), goldm(), None, 16)
        kyaw(0.26, (0.95, 0, 1.34), None, 2.4, N)
        for i, (d, e_) in enumerate((((0.2, -1.0, 2.4), 28), ((1.8, 0.6, 2.0), 20))):
            kit3.light("AREA", d, e_, 0.35, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (0.95, 0, 1.3)).visible_camera = False
        s = scroll6((-0.60, 0.15, 2.45), 1.60, 1.85, "NEW MINERAL", 7, None, "KYAWTHUITE", 0.185)
        hide(s, k6_ + 2)
        key(s, "scale", [(k6_ + 1, (1, 1, 0.06), "CUBIC_OUT"), (k6_ + 14, (1, 1, 1))])
        pr5.confetti((0.4, -0.2, 1.0), round(brand + 12), 120, 3, 5.0, 1.8, 60)
        fly(k6_, k7, [(k6_, (1.2, -4.7, 1.7), (0.25, 0, 1.45), 30, 4.7, 6), (k7, (0.3, -3.9, 1.65), (0.20, 0, 1.45), 31, 3.9, 6)], smooth=4, seed=7)

    @x6.part(k7, k8)
    def _():                                                                    # noqa: F811
        cyl(150, 0.03, (0, 40, 0.017), kit3.noise_mat("DgS", (0.56, 0.40, 0.25), (0.70, 0.52, 0.34), 0.7, 0.95, 0.1, 0.5, 7, dist=0.03), n=96)
        hl = mat6("HoleD", (0.10, 0.065, 0.045), 1.0, 0.0)
        g = random.Random(12)
        md = pr2.mound((0, 0, -50), 0.85, 0.60, 0.48, "dirt", None, 1)
        F = pr4.folk(6, 31, "now")
        H = []
        for r in range(7):
            for c in range(-3 - r // 2, 4 + r // 2):
                H.append((1.95 * c + (0.95 if r % 2 else 0) + g.uniform(-0.2, 0.2), 0.3 + 2.15 * r + g.uniform(-0.2, 0.2)))
        for i, (x, y) in enumerate(H):
            if abs(x) < 0.3 and y < 1.0:
                x = 0.0
            cyl(0.52, 0.012, (x, y, 0.036), hl, n=36)
            torus(0.56, 0.085, (x, y, 0.03), kit3.noise_mat("DgR", (0.36, 0.23, 0.13), (0.50, 0.34, 0.20), 5, 0.95, 0.1, 0.8, 12, dist=0.03), (0, 0, 0), None, 36, 10)
            if g.random() < 0.72:
                clone(md, (x + g.choice((-1, 1)) * 0.98, y + 0.28, 0.02), g.uniform(0, 360), g.uniform(0.6, 0.95))
            if i % 2 == 0 or g.random() < 0.3:
                p = pr4.stand(F[i % 6], (x, y, -1.2), g.uniform(-25, 25))
                a, T_ = g.uniform(0, 34), g.uniform(34, 46)

                def bob(f, x=x, y=y, a=a, T_=T_):
                    u = ((f + a) % T_) / T_
                    h = ease(u / 0.16) * (1 - ease((u - 0.68) / 0.16))
                    return dict(loc=(x, y, -2.0 + 1.22 * h), rot=(0, 0, 34 * math.sin(f * 0.34) * (1 if 0.2 < u < 0.66 else 0)))
                track(p, bob)
        # the front hole: the hero throws out earth and looks over the edge
        h = pr4.hero()
        X0, Y0 = -0.95, -2.2
        cyl(0.60, 0.012, (X0, Y0, 0.036), hl, n=36)
        torus(0.64, 0.09, (X0, Y0, 0.03), kit3.noise_mat("DgR", (0.36, 0.23, 0.13), (0.50, 0.34, 0.20), 5, 0.95, 0.1, 0.8, 12, dist=0.03), (0, 0, 0), None, 36, 10)
        clone(md, (X0 - 1.15, Y0 + 0.25, 0.02), 30, 1.1)
        q = round(k7 + 24)
        perform(h, N, [(k7, "77_02", 4.0, 1, 10)], (X0, Y0, -0.62), lambda f: ((X0 + 0.4, Y0 - 1.0, 0.5), 0.8) if f < q else ((0.8, -8, 1.5), 0.85), R=[(k7, "waist"), (q, "waist"), (q + 11, "shrug")], L=[(k7, "waist"), (q, "waist"), (q + 11, "shrug")])
        sg = k5.sign5("No. 2", (0.55, -1.75, 0.02), -8, 1.05, 0.46, size=0.30, post=0.62)
        o = say("?", (1.28, -1.8, 0.05), 0.78, mat6("QM", (0.96, 0.42, 0.05), 0.35, 0.5, coat=0.4), (90, 0, -8), depth=0.16)
        popin(o, round(second - 2))
        del sg
        fly(k7, k8, [(k7, (-0.2, -5.6, 1.75), (-0.35, -1.9, 0.75), 30, 3.9, 6), (nobody + 24, (0.2, -6.9, 2.9), (-0.1, -0.5, 0.65), 30, 6.6, 8), (k8, (0.3, -9.4, 7.6), (0, 3.4, 0.0), 29, 13, 11)], smooth=6, seed=8)

    @x6.part(k8, k9)
    def _():                                                                    # noqa: F811
        # a stage for one stone, then the pocket scales
        sc = empty((0, 0, 0), "Dig")
        box((1.25, 1.05, 0.25), (0, 0, 0.925), mat6("DsB", (0.20, 0.34, 0.56), 0.3, 0.5, coat=0.4), 0.04, parent=sc)
        cyl(0.42, 0.035, (0, 0.10, 1.066), mat6("FmS", (0.76, 0.78, 0.82), 0.25, 0.6, metal=0.85), parent=sc, n=72, bevel=0.01)
        box((0.92, 0.03, 0.175), (0, -0.525, 0.928), mat6("DsP", (0.05, 0.07, 0.07), 0.2, 0.6), 0.008, parent=sc)
        cyl(0.60, 0.80, (0, 0, 0), pw, n=64, bevel=0.03, origin="b")
        ln = round(third - 6)
        g = kyaw(0.23, (0, 0, 0), None, 2.0, N)
        track(g, lambda f: dict(loc=(0, 0.10, 1.083 + 0.17 + 0.62 * (1 - ease((f - ln) / 8, "s")) + 0.03 * math.sin(f * 0.12) * (f < ln))))
        for i, (d, e_) in enumerate((((-0.8, -1.0, 2.5), 28), ((0.9, 0.7, 2.1), 20))):
            kit3.light("AREA", d, e_, 0.35, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (0, 0.1, 1.5)).visible_camera = False
        n = number("1", (0.62, 0.25, 1.06), 0.72, goldm(), 0.18)
        popin(n, round(one) + 1)
        popout(n, ln - 2)
        gr = x6.emit6("DsL", (0.35, 1.0, 0.55), 1.6)
        seq = [(k8, ln + 6, "0.00 g"), (ln + 6, ln + 9, "0.19 g"), (ln + 9, ln + 12, "0.37 g"), (ln + 12, ln + 15, "0.30 g"), (ln + 15, k9 + 1, "0.32 g")]
        for a, b, t in seq:
            o = say(t, (0, -0.545, 0.872), 0.145, gr, depth=0.006)
            vis(o, a, b)
        fly(k8, k9, [(k8, (-0.5, -3.1, 2.0), (0.10, 0.1, 1.55), 31, 3.1, 5), (ln + 4, (-0.2, -2.6, 1.95), (0.0, 0, 1.18), 32, 2.7, 4.5), (k9, (0.25, -2.25, 1.75), (0.0, 0, 1.12), 33, 2.35, 4.5)], smooth=5, seed=9)

    @x6.part(k9, None)
    def _():                                                                    # noqa: F811
        ld, lc = round(weigh + 2), round(clip - 2)
        b, pl, pr_ = balance6((0, 0, 0), [(0, 0), (ld, -9), (lc, 13)], N, 1.0)
        g = kyaw(0.19, (0, 0, 0), pl, 1.5, N)
        key(g, "location", [(ld - 10, (0, 0, 3.4), "QUAD_IN"), (ld, (0, 0, 0.13))])
        hide(g, ld - 10)
        c = empty((0, 0, 0), "ClpH", pr_)
        cc = clip8(0.95, c, (0, 0, 0))
        cc.rotation_euler = (math.radians(0), math.radians(0), math.radians(-14))
        key(c, "location", [(lc - 9, (0, 0, 3.6), "QUAD_IN"), (lc, (0, 0, 0.01))])
        key(c, "rotation_euler", [(lc - 9, (0, -0.9, 0), "LINEAR"), (lc, (0, 0, 0), "SINE_OUT"), (lc + 5, (0, 0.13, 0), "SINE_IN_OUT"), (lc + 11, (0, -0.05, 0), "SINE_IN_OUT"), (lc + 17, (0, 0, 0))])
        hide(c, lc - 9)
        h = pr4.hero()
        perform(h, N, [(k9, "77_02", 2.0, 1, -28)], (2.75, 0.15, 0), lambda f: ((-1.5, 0, 1.5), 0.85) if f < lc - 4 else ((1.5, 0, 1.2), 0.9) if f < lc + 14 else ((0.8, -6, 1.6), 0.85), R=[(k9, "down"), (lc - 2, "down"), (lc + 10, "present")])
        fly(k9, N + 1, [(k9, (-1.9, -5.0, 2.2), (-0.7, 0, 1.55), 30, 5.0, 6), (lc, (0.5, -6.0, 2.1), (0.35, 0, 1.50), 30, 6.0, 7), (N, (1.5, -5.0, 1.75), (0.75, 0, 1.35), 30, 5.0, 7)], smooth=5, seed=10)


@scene("e7")
def e7(N):
    setup(N, bounces=(7, 3, 3, 9, 18))
    bright(sun=(48, 0, -34), energy=2.6)
    stra, bi, sb, ox, earth, allin, know, cook, once = T("strange part."), T("bismuth,"), T("antimony,"), T("oxygen."), T("Earth"), T("all the ingredients"), T("As far as"), T("it just cooked"), T("once.")
    # a kitchen in the white world: counter, shelf with jars, stove
    wd, tp = kit3.noise_mat("KcW", (0.16, 0.36, 0.42), (0.20, 0.42, 0.48), 2, 0.5, 0.3), mat6("KcT", (0.95, 0.94, 0.91), 0.25, 0.5, coat=0.5)
    oak = kit3.noise_mat("BnW", (0.42, 0.27, 0.16), (0.58, 0.40, 0.25), 3, 0.5, 0.3)
    z = 1.0
    box((6.6, 0.95, 0.08), (0, 0, z - 0.04), tp, 0.02)
    box((6.4, 0.82, z - 0.10), (0, 0.03, (z - 0.10) / 2), wd, 0.01)
    for i in range(8):
        box((0.72, 0.03, 0.72), (-2.8 + 0.8 * i, -0.39, 0.47), wd, 0.02)
        sphere(0.028, (-2.52 + 0.8 * i, -0.42, 0.74), goldm(), None, 14)
    Y = 2.15
    box((7.6, 0.12, 4.3), (0, Y + 0.25, 2.15), mat6("KcWl", (0.96, 0.90, 0.78), 0.9), 0)
    g = random.Random(3)
    til = [(x * 0.30 - 3.6, Y + 0.18, 0.42 + 0.30 * k, 0.285, 0.02, 0.285, (x + k) % 2) for x in range(25) for k in range(5)]
    boxset(til, [mat6("TlA", (0.98, 0.98, 0.97), 0.15, 0.6, coat=0.6), mat6("TlB", (0.55, 0.78, 0.82), 0.15, 0.6, coat=0.6)], "Tiles")
    for zz in (2.30, 3.10):
        box((7.0, 0.34, 0.05), (0, Y, zz), oak, 0.01)

    def w_bi(e):
        for i in range(3):
            bismuth(0.15, e, (0.10 * math.cos(2.1 * i), 0.10 * math.sin(2.1 * i), 0.13 + 0.17 * i), i)

    def w_sb(e):
        r = random.Random(2)
        for i in range(24):
            o = pebble8(r.uniform(0.045, 0.085), (0.66, 0.69, 0.74), i % 5, e, (r.uniform(-0.17, 0.17), r.uniform(-0.17, 0.17), 0.07 + 0.44 * (i / 24)))
            o.data.materials.clear()
            o.data.materials.append(mat6("SbM", (0.70, 0.73, 0.78), 0.18, 0.6, metal=0.9))
            o.rotation_euler = (r.uniform(0, 6), r.uniform(0, 6), 0)

    def w_ox(e):
        m = glass6("OxG", (0.62, 0.84, 1.0), (0.20, 0.52, 0.95), 1.3, 0.5)
        r = random.Random(8)
        fs = list(range(0, N + 3))
        for i in range(13):
            q = r.uniform(0.035, 0.070)
            x, y, a, v = r.uniform(-0.16, 0.16), r.uniform(-0.16, 0.16), r.uniform(0, 0.5), r.uniform(0.003, 0.006)
            for s in (-1, 1):                                                  # two atoms hold hands
                o = sphere(q * 0.72, (0, 0, 0), m, e, 20)
                x6.curves(o, "location", fs, [(x + s * q * 0.5 * math.cos(f * 0.04 + i), y + s * q * 0.5 * math.sin(f * 0.04 + i), 0.09 + (a + v * f) % 0.50) for f in fs])
    J = []
    for lab, sub, w, x, f in (("Bi", "BISMUTH", w_bi, -1.55, bi), ("Sb", "ANTIMONY", w_sb, -0.72, sb), ("O", "OXYGEN", w_ox, 0.11, ox)):
        j = jar8((x, -0.06, z), lab, w, None, 0.92, sub)
        f = round(f - 1)
        key(j, "location", [(f - 8, (x, -0.06, z + 3.2), "QUAD_IN"), (f, (x, -0.06, z))])
        key(j, "scale", [(f - 1, (0.92,) * 3, "LINEAR"), (f + 1, (0.99, 0.99, 0.82), "SINE_OUT"), (f + 5, (0.90, 0.90, 0.97), "SINE_IN_OUT"), (f + 9, (0.92,) * 3)])
        hide(j, f - 8)
        J.append(j)
    # shelves full of the same jars: they drop into place when we hear "all"
    fa = round(allin - 2)
    k = 0
    for zz in (2.325, 3.125):
        for i in range(14):
            x = -3.15 + 0.485 * i
            lab, w = (("Bi", w_bi), ("Sb", w_sb), ("O", w_ox))[(i + (zz > 3)) % 3]
            c = clone(J[(i + (zz > 3)) % 3], (x, Y - 0.02, zz), 0, 0.62)
            for o in [c] + list(c.children_recursive):                          # copies share their keys with the original: give each its own
                ad = o.animation_data
                if ad and ad.action:
                    ad.action = ad.action.copy()
                    if ad.action_slot is None:
                        ad.action_slot = ad.action.slots[0]
                if o.name.startswith("Jar"):
                    o.animation_data_clear()
                elif ad and o.type != "EMPTY":
                    for fc in [q for q in kit3.fcurves(o) if "hide" in q.data_path]:
                        x6._rmfc(o, fc)
                    o.hide_render = False
            c.scale, c.location = (0.62,) * 3, (x, Y - 0.02, zz)
            popin(c, fa + round(0.7 * k), dur=8)
            k += 1
            del lab, w
    # the recipe on a slate, with the stone in front of it
    sl = empty((-2.45, 0.26, z), "Slate")
    sl.rotation_euler = (math.radians(-9), 0, math.radians(-8))
    box((1.02, 0.05, 1.16), (0, 0, 0.58), oak, 0.015, parent=sl)
    box((0.90, 0.02, 1.04), (0, -0.022, 0.58), mat6("SlB", (0.10, 0.17, 0.15), 0.9), 0, parent=sl)
    ch = x6.emit6("Chalk", (0.95, 0.95, 0.90), 0.85)
    say("RECIPE", (0, -0.036, 0.90), 0.14, ch, depth=0.004, parent=sl)
    box((0.74, 0.004, 0.010), (0, -0.034, 0.86), ch, 0, parent=sl)
    for i, (w, f) in enumerate((("BISMUTH", bi), ("ANTIMONY", sb), ("OXYGEN", ox))):
        o = say(w, (0, -0.036, 0.66 - 0.21 * i), 0.115, ch, depth=0.004, parent=sl)
        popin(o, round(f) - 1)
    g0 = kyaw(0.15, (0, 0, 0), None, 2.0, N)
    f0 = round(bi - 7)
    track(g0, lambda f: dict(loc=(-2.42, -0.16, 1.48 + 0.02 * math.sin(f * 0.15) - 0.42 * ease((f - f0) / 9)), scale=1 - 0.30 * ease((f - f0) / 9)))
    hide(g0, None, round(ox) + 12)
    for i, (d, e_) in enumerate((((-3.0, -1.0, 2.1), 16), ((-1.9, 0.0, 2.2), 11))):
        kit3.light("AREA", d, e_, 0.25, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (-2.42, -0.16, 1.4)).visible_camera = False
    # the cook
    E0, R_ = Vector((0.95, 1.30, 1.76)), 0.80
    co = empty(tuple(E0), "Cook")
    gl = pr5.earth((0, 0, 0), R_, clouds=False)
    gl.parent = co
    gl.rotation_euler = (math.radians(8), 0, math.radians(-38))
    fe = round(earth - 3)
    st0, lid = round(know + 2), round(cook + 8)
    look = lambda f: (-0.9, -0.5) if f < fe + 26 else (-0.7, 0.8) if f < fe + 44 else (0.9, -0.9) if f < lid + 10 else (0.0, 0.1)   # noqa: E731
    fc_ = empty((0, 0, 0), "FaceE", co)
    face7(fc_, -R_ * 0.955, 0.16, 2.1, N, look, 4, tie=None)
    for sg in (-1, 1):                                                         # a proud moustache
        tube([(0, -R_ - 0.03, -0.13), (sg * 0.12, -R_ - 0.035, -0.10), (sg * 0.26, -R_ + 0.0, -0.13), (sg * 0.37, -R_ + 0.07, -0.05)], 0.05, mat6("MouE", (0.16, 0.09, 0.05), 0.7, 0.3), fc_, 14, rs=[0.050, 0.062, 0.045, 0.012])
    chefhat((0.05, -0.05, R_ - 0.07), 0.98, co, 7)
    fs = list(range(0, N + 3))
    up = lambda f: ease((f - fe) / 9, "back") if f > fe else 0.0               # noqa: E731
    x6.curves(co, "location", fs, [(E0.x + 0.05 * math.sin(f * 0.11), E0.y, E0.z - 3.4 * (1 - up(f)) + 0.03 * math.sin(f * 0.22)) for f in fs])
    x6.curves(co, "rotation_euler", fs, [(0, math.radians(4 * math.sin(f * 0.13)), math.radians(-8 + 6 * math.sin(f * 0.06))) for f in fs])
    # pot on the stove, ladle, steam; one plate with one stone
    px = 1.75
    box((0.95, 0.74, 0.03), (px, -0.02, z + 0.015), mat6("StvK", (0.07, 0.07, 0.08), 0.12, 0.6, coat=0.7), 0.01)
    torus(0.24, 0.014, (px, -0.02, z + 0.032), x6.emit6("Hot", (1.0, 0.25, 0.05), 4.0), (0, 0, 0))
    cu = mat6("Copper8", (0.86, 0.48, 0.28), 0.2, 0.6, metal=0.85)
    pt = empty((px, -0.02, z + 0.05), "Pot")
    kit3.lathe([(0.001, 0), (0.33, 0), (0.36, 0.03), (0.36, 0.42), (0.385, 0.435), (0.345, 0.44), (0.34, 0.04), (0.001, 0.03)], (0, 0, 0), cu, (0, 0, 0), pt, 64)
    cyl(0.342, 0.01, (0, 0, 0.36), x6.emit6("Soup", (1.0, 0.45, 0.06), 0.9), parent=pt, n=48)
    for sg in (-1, 1):
        tube([(sg * 0.355, -0.08, 0.33), (sg * 0.46, -0.07, 0.34), (sg * 0.46, 0.07, 0.34), (sg * 0.355, 0.08, 0.33)], 0.018, goldm(), pt, 12)
    fs2 = list(range(0, N + 3))
    x6.curves(pt, "rotation_euler", fs2, [(0, math.radians(1.5 * math.sin(f * 1.3)) * (st0 < f < lid), 0) for f in fs2])
    la = empty((px, -0.02, z + 0.42), "Ladle")
    tube([(0.10, 0, -0.16), (0.16, 0, 0.10), (0.30, 0.02, 0.62)], 0.017, oak, la, 10)
    x6.curves(la, "rotation_euler", fs2, [(0, 0, 0.16 * min(max(0, f - fe), lid - fe)) for f in fs2])
    vapor((px, -0.02, z + 0.50), fe, N, N, rate=0.5, s=0.20, spread=0.16, drop=False, life=34, seed=5, up=0.85, rim=0.12)
    flash = round(cook + 2)
    sparks8((px, -0.02, z + 0.5), flash, flash + 9, N, 50, 2.6, 4, (1.0, 0.62, 0.15), 0.014)
    # the dish
    dx = 2.62
    kit3.lathe([(0.001, 0), (0.16, 0), (0.30, 0.03), (0.305, 0.036), (0.16, 0.014), (0.001, 0.012)], (dx, -0.10, z), mat6("PlW", (0.97, 0.97, 0.98), 0.1, 0.6, coat=0.8), (0, 0, 0), None, 64)
    gm_ = kyaw(0.13, (0, 0, 0), None, 2.2, N)
    ar = arc6((px, -0.02, z + 0.4), (dx, -0.10, z + 0.145), 0.75)
    track(gm_, lambda f: dict(loc=tuple(ar(max(0, min(1, (f - flash) / 13))))))
    hide(gm_, flash)
    for i, (d, e_) in enumerate((((dx - 0.6, -0.9, 2.1), 16), ((dx + 0.5, 0.3, 1.9), 11))):
        kit3.light("AREA", d, e_, 0.25, ((1, 0.95, 0.85), (1, 0.8, 0.6))[i], (dx, -0.1, z + 0.15)).visible_camera = False
    o = say("x1", (dx + 0.46, 0.10, z + 0.02), 0.40, goldm(), depth=0.12)
    popin(o, round(once) - 1)
    fly(1, N + 1, [
        (1, (-2.9, -2.1, 1.75), (-2.42, 0.1, 1.45), 31, 2.3, 4.5),
        (bi - 14, (-2.5, -2.9, 1.80), (-2.05, 0.1, 1.45), 31, 3.0, 5),
        (sb, (-1.6, -3.5, 1.80), (-1.25, 0, 1.42), 31, 3.5, 5),
        (ox + 8, (-0.4, -3.1, 1.70), (-0.60, 0, 1.38), 31, 3.15, 5),
        (fe + 14, (0.3, -4.9, 2.0), (0.35, 0.6, 1.75), 30, 5.5, 7),
        (allin + 18, (0.1, -6.0, 2.3), (0.15, 1.0, 2.15), 29, 7.0, 9),
        (cook - 6, (1.1, -4.0, 2.0), (1.35, 0.4, 1.55), 30, 4.4, 6),
        (once, (2.0, -3.1, 1.75), (1.95, 0.1, 1.36), 31, 3.3, 5),
        (N, (2.3, -2.6, 1.62), (2.52, 0, 1.25), 32, 2.6, 4.5),
    ], smooth=5, seed=3)
