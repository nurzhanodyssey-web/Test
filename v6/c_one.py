"""Scenes e1-e4: the step with the 1, the stamp, the cigar, the lonely plant"""
import dino
import k5
import pr2
import s3
import x6
from x6 import *  # noqa: F401,F403
from x6 import T, bright, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q7 import *  # noqa: F401,F403
from q7 import (Quaternion, Vector, acacia, arc6, balance6, bouncer, box, bpy, cell, cyl, cycad, dust, eagle, flag6, goldm, grassmat, hopseg, island, kid, kit3, letters, magnifier, mat6, mesh, moustache, np, path, pebble, perform, random, savanna,  # noqa: F401
                savanna, say, scroll6, sexsign, shades, shilling, handpress, trunk6, snowflake, sock, sphere, stairs, stamp6, torus, trophy, tube, tuft, tumble, vapor)
link = x6.link


def drop(o, at, f, h=5.0, rz=0, spin=0, sq=True):
    """falls from above, lands at the frame f, gives a little"""
    s = tuple(o.scale)
    key(o, "location", [(f - 9, (at[0], at[1], at[2] + h), "QUAD_IN"), (f, at)])
    if spin:
        key(o, "rotation_euler", [(f - 9, (0, 0, math.radians(rz + spin)), "LINEAR"), (f, (0, 0, math.radians(rz)))])
    if sq:
        key(o, "scale", [(f - 1, s, "LINEAR"), (f + 1, (s[0] * 1.12, s[1] * 1.12, s[2] * 0.78), "SINE_OUT"), (f + 5, (s[0] * 0.96, s[1] * 0.96, s[2] * 1.06), "SINE_IN_OUT"), (f + 9, s)])
    hide(o, f - 9)
    return o


@scene("e1")
def e1(N):
    setup(N)
    bright(sun=(48, 0, -30), energy=2.6)
    one, crowd = T("One."), T("it gets crowded")
    jump = 9
    stairs(N, things=(1, 2), cloth=True, lit={0: -30, 1: -30, 2: one - 4})
    X, H = s3.X(2), s3.H[2]
    A, B = (s3.X(1) - 0.10, -1.35, s3.H[1]), (X - 0.30, -1.35, H)
    P = pr4.hero()
    c0 = round(crowd - 2)
    L = [c0 + 13 * i for i in range(7)]
    way = path([(0, A), (jump, A), (jump + 16, B, "hop", 1.45), (L[1], B), (L[1] + 9, (X - 0.75, -1.45, H)), (L[3], (X - 0.75, -1.45, H)), (L[3] + 9, (X - 1.20, -1.55, H)), (L[5], (X - 1.20, -1.55, H)), (L[5] + 9, (X - 1.66, -1.66, H))])
    edge = L[5] + 8
    perform(P, N, [(0, "77_02", 5.0, 1, 50), hopseg(jump, 88), (jump + 26, "77_02", 4.0, 1, 14), (L[1] - 2, "79_73", 2.0, 1.0, 30)], way, lambda f: ((X, -0.5, H + 1.6), 0.85) if f < jump + 20 else ((X + 0.6, -0.8, H + 1.3), 0.8) if f < edge else ((X + 0.2, -6, H + 1.2), 0.85),
            R=[(1, "down"), (c0, "down"), (c0 + 14, "chest"), (edge, "chest"), (edge + 10, "shrug")], L=[(1, "down"), (c0 + 4, "down"), (c0 + 16, "chest"), (edge, "chest"), (edge + 10, "shrug")])
    dust(B, jump + 15, 18, 0.7, 0.20, 4)
    st = stamp6((0, 0, 0), 1.25, 0, glow=0.10)
    for c in st.children:
        c.location.z = 0.56
    th = []
    th.append((st, (X - 1.15, 0.35, H), 10))
    cy, me = cycad((0, 0, 0), 0.62, 3, h=1.35, leaves=26, cones=3, L_=1.45)
    th.append((cy, (X + 1.05, 0.95, H), 0))
    th.append((trophy((0, 0, 0), 1.15), (X + 1.25, -1.10, H), 0))
    fl = empty((0, 0, 0), "Fl")
    snowflake((0, 0, 0.62), 0.60, fl)
    th.append((fl, (X - 1.30, 0.95, H + 1.15), -8))
    th.append((sock((0, 0, 0), 0.82), (X + 0.25, -1.25, H), -25))
    co = empty((0, 0, 0), "Co")
    eagle(0.42, (0, 0, 0.43), co, n=120, rings=40)
    th.append((co, (X - 0.45, -0.55, H), 14))
    bl = empty((0, 0, 0), "Ball")                                              # a red button without a job
    kit3.lathe([(0.40, 0.0), (0.40, 0.10), (0.37, 0.14), (0.27, 0.14), (0.27, 0.22), (0.24, 0.27), (0.001, 0.30)], (0, 0, 0), mat6("BtnR", (0.88, 0.08, 0.08), 0.25, 0.5, coat=0.6), (0, 0, 0), bl, 48)
    th.append((bl, (X + 1.55, 0.0, H), 0))
    for (o, at, rz), f in zip(th, L):
        o.rotation_euler.z = math.radians(rz)
        drop(o, at, f, 5.5, rz, 70)
        dust(at, f, 10, 0.5, 0.15, f)
    fly(1, N + 1, [
        (1, (5.8, -8.4, 5.6), (7.6, -1.0, 5.2), 29, 7.6, 7),
        (jump, (7.2, -9.6, 6.9), (8.9, -1.0, 6.2), 29, 9.0, 8),
        (jump + 17, (9.9, -9.2, 8.0), (11.0, -0.8, 7.4), 30, 8.4, 7),
        (one + 8, (11.0, -7.9, 7.9), (11.3, -0.9, 6.75), 31, 7.0, 7),
        (c0 + 10, (11.7, -7.9, 8.4), (11.3, -0.7, 7.15), 31, 7.0, 8),
        (L[5], (11.9, -7.4, 8.7), (11.25, -0.6, 7.35), 31, 6.7, 8),
        (N, (11.2, -7.4, 8.3), (11.05, -0.7, 7.30), 31, 6.6, 8),
    ], smooth=4.5, seed=3, shakes=((jump + 16, 0.05, 12), *((f, 0.025, 8) for f in L)), full=[(jump - 4, jump + 22)])


def fan(o, seq):
    """keys of a piece of paper that is thrown: seq = (frame, loc, rot in degrees)"""
    key(o, "location", [(f, p, "SINE_IN_OUT") for f, p, _ in seq])
    key(o, "rotation_euler", [(f, tuple(math.radians(a) for a in r), "SINE_IN_OUT") for f, _, r in seq])


@scene("e2")
def e2(N):
    setup(N, bounces=(5, 2, 3, 6, 20))
    bright(sun=(46, 0, -36), energy=2.7)
    ugly, y56, bri, runs, ship, didnt, pap, year, boy, find, old, sells, six, y14, mil, wei, exp = T("ugly"), T("It's 1856,"), T("British"), T("is running"), T("The ship"), T("didn't bring"), T("So the local"), T("Years later,"), T("a schoolboy"), T("finds one"), T("among some"), T("and sells"), T("six shillings."), T("In 2014,"), T("nine and a half"), T("For its weight,"), T("the most expensive")
    k1, k2, k3, k4 = (round(f - 4) for f in (y56, pap, year, y14))

    @x6.part(None, k1)
    def _():
        cyl(0.62, 0.62, (0.55, 0, 0), mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3), n=64, bevel=0.03, origin="b")
        st = stamp6((0, 0, 0), 1.0)
        L0 = 30

        def leaf(f):
            u = min(1, max(0, f / L0))
            s = (1 - u)
            return dict(loc=(0.55 + 1.15 * math.sin(u * 7.5) * s ** 0.8, -0.05 - 0.4 * s, 1.05 + 2.9 * s ** 1.15 + (0.35 * abs(math.sin(u * 7.5)) * s)), rot=(-58 * math.cos(u * 7.5 + 0.4) * s - 6, 34 * math.sin(u * 7.5) * s, 22 * s - 6 + 2.0 * math.sin(f * 0.07) * u))
        track(st, leaf)
        h = pr4.hero()
        hx, hy, fc = -0.95, -0.35, 58
        ho = ((0.04, 0.47, 0.98), 1.0, (-0.15, 0.55, 0.80), (-1.0, 0.1, 0.1))
        seq = [(1, "down"), (18, "down"), (30, ho), (ugly + 22, ho), (ugly + 34, "down")]
        perform(h, N, [(0, "77_02", 4.0, 1, fc)], (hx, hy, 0), lambda f: ((0.55, -0.1, 1.15 + 1.6 * (1 - ease((f - 6) / 24))), 0.9) if f < ugly + 26 else ((1.2, -6, 1.5), 0.85), R=seq, L=[(1, "down"), (ugly + 24, "down"), (ugly + 36, "shrug")])
        fn = k5.hand("R", (hx, hy), fc, seq)
        mg = magnifier(0.62)
        track(mg, lambda f: dict(loc=(fn(f)[0][0] + 0.05, fn(f)[0][1] - 0.02, fn(f)[0][2] + 0.46), rot=(0, 0, fc - 18)))
        hide(mg, 22, ugly + 30)
        fly(1, k1, [
            (1, (1.9, -4.6, 2.3), (0.45, 0, 2.2), 31, 4.9, 6),
            (30, (1.55, -3.9, 1.50), (0.28, 0, 1.25), 32, 3.9, 5),
            (ugly + 10, (1.15, -3.0, 1.30), (0.30, 0, 1.12), 33, 2.9, 4.5),
            (k1, (1.0, -3.3, 1.35), (0.05, 0, 1.18), 33, 3.2, 5),
        ], smooth=5)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        K, LO, LA = 0.78, -59.0, 5.2
        la = mat6("SAm", (0.80, 0.82, 0.74), 0.7, 0.2)
        for c, n in ((la, ["Venezuela", "Suriname", "Peru", "Ecuador", "Paraguay"]), (mat6("SAm2", (0.86, 0.87, 0.80), 0.7, 0.2), ["Brazil", "Trinidad and Tobago"]), (mat6("SAm3", (0.74, 0.78, 0.70), 0.7, 0.2), ["Colombia", "Bolivia", "France"])):
            pr2.relief(n, LO, LA, K, 0.30, c, bevel=0.05, cdt=True)
        g = pr2.relief(["Guyana"], LO, LA, K, 0.75, mat6("Guy", (0.72, 0.16, 0.38), 0.45, 0.4, coat=0.3), bevel=0.06, cdt=True)
        key(g, "scale", [(k1, (1, 1, 0.40), "LINEAR"), (bri - 3, (1, 1, 0.40), "BACK_OUT"), (bri + 8, (1, 1, 1))])
        box((26, 15, 0.10), (4.0, 9.4, 0.05), mat6("SeaP", (0.48, 0.71, 0.88), 0.18, 0.6, coat=0.4), 0.03)
        y = say("1856", (-4.0, 2.2, 0.30), 1.5, ink(), rot=(74, 0, 0), depth=0.16)
        popin(y, y56 + 10)
        o = say("BRITISH GUIANA", (0.3, -3.95, 0.34), 0.66, ink(), rot=(70, 0, 0), depth=0.10)
        popin(o, bri + 4)
        # the post office on the coast: an empty box and people with letters
        zt = 0.75
        W = empty((-0.1, 0.55, zt), "Town")
        W.scale = (0.56,) * 3
        wd, wh = kit3.noise_mat("PoW", (0.50, 0.32, 0.18), (0.64, 0.43, 0.26), 3, 0.6), mat6("PoWh", (0.94, 0.92, 0.86), 0.7)
        box((1.5, 0.55, 0.95), (-1.05, 0.05, 0.475), wd, 0.02, parent=W)
        box((1.62, 0.66, 0.06), (-1.05, 0.05, 0.98), wh, 0.015, parent=W)
        for x in (-1.76, -0.34):
            cyl(0.04, 2.5, (x, 0.45, 1.25), wh, parent=W, n=16)
        box((1.75, 0.10, 0.48), (-1.05, 0.45, 2.42), mat6("PoR", (0.72, 0.10, 0.12), 0.5), 0.02, parent=W)
        say("POST", (-1.05, 0.38, 2.26), 0.32, mat6("Wh", (0.97, 0.97, 0.97), 0.4), depth=0.03, parent=W)
        bx = empty((-0.72, -0.02, 1.01), "Box", W)
        for a, b in (((0.56, 0.02, 0.24), (0, -0.20, 0.12)), ((0.56, 0.02, 0.24), (0, 0.20, 0.12)), ((0.02, 0.40, 0.24), (-0.28, 0, 0.12)), ((0.02, 0.40, 0.24), (0.28, 0, 0.12)), ((0.56, 0.40, 0.02), (0, 0, 0.01))):
            box(a, b, kit3.noise_mat("Card6", (0.66, 0.48, 0.30), (0.76, 0.58, 0.38), 5, 0.9), 0.004, parent=bx)
        say("STAMPS", (0, -0.215, 0.07), 0.095, ink(), depth=0.006, parent=bx)
        rs = round(runs)
        key(bx, "rotation_euler", [(rs + 6, (0, 0, 0), "SINE_IN_OUT"), (rs + 14, (math.radians(62), 0, 0), "SINE_IN_OUT"), (rs + 18, (math.radians(50), 0, 0)), (rs + 22, (math.radians(66), 0, 0)), (rs + 26, (math.radians(50), 0, 0)), (rs + 30, (math.radians(66), 0, 0), "SINE_IN_OUT"), (ship - 2, (math.radians(66), 0, 0), "SINE_IN_OUT"), (ship + 8, (0, 0, 0))])
        key(bx, "location", [(rs + 4, (-0.72, -0.02, 1.01), "SINE_IN_OUT"), (rs + 12, (-0.72, -0.12, 1.20), "SINE_IN_OUT"), (ship - 2, (-0.72, -0.12, 1.20), "SINE_IN_OUT"), (ship + 8, (-0.72, -0.02, 1.01))])
        ms = pr4.folk(6, 5, "now")
        ck = pr4.stand(ms[2], (-1.20, 0.62, 0.10), 0, 1.0, W)
        del ck
        env = mat6("Env6", (0.96, 0.95, 0.91), 0.8)
        for i, (x, yy, rz, k) in enumerate(((0.62, -0.28, -72, 0), (1.32, -0.05, -84, 1), (2.02, -0.25, -80, 3), (2.70, 0.02, -86, 4), (3.35, -0.22, -82, 5))):
            p = pr4.stand(ms[k], (x, yy, 0), rz, 1.0, W)
            a = i * 1.7
            track(p, lambda f, x=x, yy=yy, rz=rz, a=a: dict(loc=(x, yy, 0.05 * abs(math.sin(f * 0.20 + a)) * ease((f - rs) / 8)), rot=(0, 2.5 * math.sin(f * 0.20 + a), rz)))
            e = empty((0.26, -0.24, 1.22), "Env", p)
            box((0.30, 0.02, 0.20), (0, 0, 0), env, 0.004, parent=e)
            mesh("Flap", [(-0.15, -0.0115, 0.10), (0.15, -0.0115, 0.10), (0, -0.0125, -0.01)], [(0, 2, 1)], mat6("EnvF", (0.86, 0.85, 0.80), 0.8), parent=e, smooth=False)
            e.rotation_euler = (0, 0, math.radians(30))
        for o_ in W.children_recursive:
            pass
        key(W, "scale", [(bri + 6, (0.001,) * 3, "BACK_OUT"), (bri + 18, (0.56,) * 3)])
        hide(W, bri + 6)
        # the ship from London
        sh = k5.sailship((0, 0, 0), 0, 0.082)
        S0, S1 = Vector((9.5, 5.2, 0.16)), Vector((1.9, 4.15, 0.16))
        key(sh, "location", [(f, tuple(S0.lerp(S1, ease((f - ship + 40) / 62, "out")))) for f in range(round(ship - 40), round(ship + 24), 2)])
        track(sh, lambda f: dict(rot=(1.5 * math.sin(f * 0.10), 3.0 * math.sin(f * 0.13), -98)), loc=False)
        hide(sh, ship - 40)
        # one little sheet is all it brought
        ps = empty((0, 0, 0), "Parcel")
        box((0.30, 0.22, 0.16), (0, 0, 0), kit3.noise_mat("Card6", (0.66, 0.48, 0.30), (0.76, 0.58, 0.38), 5, 0.9), 0.012, parent=ps)
        box((0.31, 0.035, 0.17), (0, 0, 0), mat6("PoR", (0.72, 0.10, 0.12), 0.5), 0.004, parent=ps)
        box((0.035, 0.23, 0.17), (0, 0, 0), mat6("PoR", (0.72, 0.10, 0.12), 0.5), 0.004, parent=ps)
        ar = arc6((1.7, 3.9, 0.9), (-0.92, 0.50, zt + 0.66), 1.9)
        d0 = round(didnt - 6)
        track(ps, lambda f: dict(loc=tuple(ar(min(1, max(0, (f - d0) / 16)))), rot=(0, 0, 540 * ease((f - d0) / 18, "out") + 12)))
        hide(ps, d0)
        fly(k1, k2, [
            (k1, (-2.5, -15.5, 15.5), (-0.5, 0.5, 0), 30, 21, 11),
            (bri - 2, (-0.9, -11.6, 8.6), (-0.2, -0.7, 0.3), 30, 14, 9),
            (bri + 24, (0.1, -6.6, 4.1), (0.1, 0.4, 1.0), 31, 7.8, 7),
            (ship - 16, (0.45, -4.3, 2.7), (0.25, 0.7, 1.35), 31, 5.2, 6),
            (ship + 22, (0.5, -5.4, 3.3), (0.9, 1.6, 1.35), 30, 7.2, 8),
            (k2, (0.3, -4.9, 3.0), (0.3, 1.2, 1.35), 31, 6.2, 7),
        ], smooth=5, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        wf = kit3.noise_mat("PrF", (0.46, 0.30, 0.18), (0.58, 0.40, 0.25), 2, 0.6, 0.2, 0.1, 14, dist=0.01)
        island(6.4, 4.2, (0.2, 0.2, 0), 0.16)
        box((6.2, 4.0, 0.02), (0.2, 0.2, 0.17), wf, 0.0)
        z = 0.18
        pu = [round(pap + 9), round(pap + 32)]
        e, zb, grip = handpress((0, 0.35, z), pu, N, s=1.12)
        m = pr4.guy("Printer", "suit", dict(nose=1.0, jaw=0.5, cheeks=0.6, chin=0.5), top=("long", (0.90, 0.88, 0.82)), pants=(0.22, 0.20, 0.20), hair=(0.30, 0.20, 0.12), hair_style="receding", beard="full", fingers=0.8)
        pr4_apron(m)
        at, fc = (1.32, -0.42, z), -62
        a = math.radians(fc)
        ax, fw = Vector((-math.cos(a), -math.sin(a), 0)), Vector((math.sin(a), -math.cos(a), 0))

        def own(p):
            q = p - Vector(at)
            return (q.dot(ax), q.dot(fw), q.z)
        R = [(f, (own(grip(f) + Vector((0.02, 0, -0.03))), 1.0, (-0.45, 0.75, 0.25), (-0.5, 0.1, -0.85))) for f in range(k2, k3 + 4)]
        perform(m, N, [(0, "77_02", 2.0, 1, fc)], at, lambda f: ((0, 0, z + 1.2), 0.8), R=R, L=[(1, ((0.24, 0.40, 0.98), 1.0, (0, 0.9, -0.2), (0, 0, -1)))])
        pm = kit3.img_mat("Stamp6M", f"{x6.R}/assets/tex6/stamp.png", 0.8, 0.2, emission=0.12)
        sh = mat6("Sheet6", (0.72, 0.20, 0.40), 0.8)
        for i, p in enumerate(pu):
            o = empty((0, 0, 0), "Sheet")
            box((0.62, 0.010, 0.56), (0, 0.006, 0), sh, 0, parent=o)
            for x in (-0.148, 0.148):
                for zz in (-0.135, 0.135):
                    w, h = 0.275, 0.245
                    mesh("St", [(x - w / 2, -0.001, zz - h / 2), (x + w / 2, -0.001, zz - h / 2), (x + w / 2, -0.001, zz + h / 2), (x - w / 2, -0.001, zz + h / 2)], [(0, 1, 2, 3)], pm, parent=o, uv=[(0.088, 0.075), (0.912, 0.075), (0.912, 0.925), (0.088, 0.925)], smooth=False)
            f = p + 12
            x1 = -1.05 - 0.10 * i
            fan(o, [(p - 8, (0, -0.10, z + zb + 0.02), (-90, 0, 0)), (f, (0, -0.10, z + zb + 0.02), (-90, 0, 0)), (f + 8, (-0.45, -1.0, z + 1.35), (-30, 10, 12)), (f + 16, (x1, -1.05 - 0.02 * i, z + 1.15 + 0.14 * i), (-8, 0, 18 - 10 * i)), (f + 70, (x1, -1.10, z + 1.17 + 0.14 * i), (-6, 2, 14 - 10 * i))])
            hide(o, p - 8 if i else None)
        # the newspaper of the house
        for i in range(7):
            n = k5.news((1.9 + 0.02 * (i % 3), 1.35, z + 0.03 + 0.035 * i), 0.56, 0.76, rot=(0, 0, 8 * (i % 3) - 6)) if False else box((0.60, 0.80, 0.034), (-1.95 + 0.02 * (i % 3), 0.9, z + 0.02 + 0.036 * i), mat6("NewsP", (0.90, 0.88, 0.82), 0.9), 0.004, (0, 0, 5 * (i % 3)))
        del n
        o = say("THE GAZETTE", (0.05, 1.15, z + 2.55), 0.44, ink(), depth=0.10)
        popin(o, pap + 6)
        fly(k2, k3, [
            (k2, (2.3, -5.2, 2.7), (0.35, 0, 1.50), 30, 5.3, 6),
            (pap + 24, (0.9, -4.9, 2.3), (0.0, 0, 1.52), 30, 4.9, 6),
            (k3, (-1.0, -3.7, 1.85), (-0.55, -0.4, 1.42), 32, 3.1, 5),
        ], smooth=5, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        wd = kit3.noise_mat("AtF", (0.44, 0.28, 0.16), (0.58, 0.39, 0.23), 2, 0.65, 0.2, 0.1, 14, dist=0.01)
        rf = kit3.noise_mat("AtR", (0.50, 0.34, 0.21), (0.62, 0.44, 0.28), 2, 0.8)
        island(6.6, 4.8, (0, 0.5, 0), 0.16)
        for i in range(16):                                                    # floor boards
            box((6.3, 0.27, 0.03), (0, -1.65 + 0.285 * i, 0.172), wd, 0.008)
        z = 0.19
        back = 2.6
        V = [(-3.1, back, z), (3.1, back, z), (0, back, z + 4.3)]
        mesh("Gable", V, [(0, 1, 2)], mat6("AtB", (0.72, 0.58, 0.42), 0.85), smooth=False)
        for sg in (-1, 1):
            a = math.atan2(4.3, 3.1)
            le = math.hypot(4.3, 3.1)
            b = box((le, 2.5, 0.08), (sg * 1.55, back - 1.2, z + 2.15), rf, 0.01)
            b.rotation_euler = (0, sg * a, 0)
            for j in range(3):
                q = box((le, 0.10, 0.12), (sg * 1.50, back - 0.15 - 1.05 * j, z + 2.08), wd, 0.01)
                q.rotation_euler = (0, sg * a, 0)
        cyl(0.46, 0.08, (0, back - 0.02, z + 2.55), mat6("AtW", (0.93, 0.90, 0.84), 0.6), (90, 0, 0), None, 48)
        cyl(0.38, 0.10, (0, back - 0.025, z + 2.55), x6.emit6("AtL", (1.0, 0.95, 0.80), 2.2), (90, 0, 0), None, 48)
        for s_ in ((0.80, 0.03, 0.04), (0.04, 0.03, 0.80)):
            box(s_, (0, back - 0.09, z + 2.55), mat6("AtW", (0.93, 0.90, 0.84), 0.6), 0)
        tr = (0.55, 0.15, z)
        trunk6(tr, -8, 1.15, open_=104)
        g = np.random.default_rng(4)
        pm = [mat6(f"OldP{i}", c, 0.9, 0.1) for i, c in enumerate(((0.90, 0.84, 0.70), (0.84, 0.76, 0.60), (0.94, 0.91, 0.82), (0.78, 0.70, 0.56)))]
        for i in range(26):
            b = box((0.34 * g.uniform(0.6, 1.1), 0.24 * g.uniform(0.7, 1.1), 0.006), (tr[0] + g.uniform(-0.38, 0.38), tr[1] + g.uniform(-0.18, 0.18), z + 0.38 + 0.011 * i), pm[i % 4], 0)
            b.rotation_euler = (g.uniform(-0.25, 0.25), g.uniform(-0.25, 0.25), g.uniform(0, 3))
        for i in range(16):
            b = box((0.34, 0.24, 0.006), (g.uniform(-2.3, 2.5), g.uniform(-1.4, 1.3), z + 0.006 + 0.003 * i), pm[i % 4], 0)
            b.rotation_euler = (0, 0, g.uniform(0, 3))
        b = kid("Vern", shirt=(0.86, 0.84, 0.76), pants=(0.36, 0.30, 0.22), hair=(0.36, 0.22, 0.10))
        bx, by, fc = -0.28, -0.05, 62
        up = ((0.16, 0.54, 1.50), 1.0, (-0.05, 0.25, 0.97), (-0.5, 0.8, 0.0))
        dg = ((0.14, 0.46, 1.00), 1.0, (-0.1, 0.75, -0.6), (-0.6, 0.2, -0.6))
        ths = ((0.34, -0.10, 1.66), 1.0, (0.2, -0.6, 0.7), (0, 0.5, 0.6))
        t0 = round(year + 4)
        fi = round(find + 2)
        R = [(1, dg), (t0, dg), (t0 + 8, ths), (t0 + 17, dg), (t0 + 24, ths), (t0 + 32, dg), (fi - 4, dg), (fi + 8, up), (sells + 8, up), (sells + 20, "give")]
        L = [(1, dg), (t0 + 6, dg), (t0 + 13, ths), (t0 + 21, dg), (fi + 4, dg), (fi + 14, "chest"), (sells + 6, "chest"), (sells + 20, "give")]
        perform(b, N, [(0, "77_02", 5.0, 1, fc), (sells + 4, "77_02", 3.0, 1, 24)], (bx, by, z), lambda f: ((0.5, 0.1, z + 0.5), 0.85) if f < fi else ((0.25, -0.35, z + 1.55), 0.9) if f < sells + 6 else ((0.55, -1.0, z + 0.95), 0.85), R=R, L=L, gs=0.76)
        for i in range(9):                                                     # old letters fly over his shoulder
            f = t0 + 3 + 5 * i
            o = box((0.34, 0.24, 0.006), (0, 0, 0), pm[i % 4], 0)
            s = 1 if i % 2 else -1
            fan(o, [(f, (0.25, 0.1, z + 0.6), (20, 10, 0)), (f + 7, (-0.45, 0.2 * s, z + 1.75), (140, 60 * s, 90)), (f + 16, (-1.25 - 0.13 * i, 0.45 * s - 0.3, z + 1.1), (300, 20 * s, 200)), (f + 25, (-1.5 - 0.15 * i, 0.55 * s - 0.35, z + 0.02 + 0.006 * i), (360, 0, 250 + 20 * i))])
            hide(o, f)
        fn = k5.hand("R", (bx, by), lambda f: 62 + (24 - 62) * ease((f - sells + 3) / 14), R, s=0.76)
        st = stamp6((0, 0, 0), 0.30, glow=0.25)
        gv = round(sells + 26)

        def sp(f):
            p = fn(f)[0]
            q = Vector((p[0] + 0.13, p[1] - 0.03, p[2] + z + 0.17))
            u = ease((f - gv) / 16)
            q = q.lerp(Vector((1.9, -2.3, z + 1.9)), u) + Vector((0, 0, 0.3 * math.sin(math.pi * u)))
            return dict(loc=tuple(q), rot=(0, 5 * math.sin(f * 0.1), 10 + 300 * u), scale=1.0 + 0.55 * math.exp(-((f - fi - 12) / 7.0) ** 2))
        track(st, sp)
        hide(st, fi, gv + 17)
        S_ = round(six - 2)
        for i in range(6):
            c = shilling((0, 0, 0), 0.175, 0)
            x = -0.58 + 0.385 * i
            f = S_ + 4.0 * i
            key(c, "location", [(f - 8, (x, -1.05, z + 3.2), "QUAD_IN"), (f, (x, -1.05, z + 0.175), "SINE_OUT"), (f + 4, (x, -1.05, z + 0.48), "SINE_IN"), (f + 8, (x, -1.05, z + 0.175))])
            key(c, "rotation_euler", [(f - 8, (0, 0, -9), "LINEAR"), (f + 8, (0, 0, 0.10 * (i - 2.5)))])
            hide(c, f - 8)
        n = number("6", (-1.16, -1.0, z), 0.56, ink(), 0.14)
        popin(n, S_)
        fly(k3, k4, [
            (k3, (-1.9, -4.3, 2.25), (0.0, 0, 1.15), 30, 4.7, 6),
            (fi - 6, (-0.3, -3.5, 1.75), (0.0, 0, 1.15), 31, 3.6, 5),
            (fi + 24, (0.55, -2.7, 1.60), (0.02, -0.1, 1.38), 32, 2.8, 4.5),
            (sells, (0.9, -3.5, 1.65), (0.15, -0.2, 1.10), 31, 3.5, 5),
            (S_ + 4, (0.35, -4.6, 1.45), (0.18, -0.6, 0.78), 32, 3.8, 5),
            (k4, (0.15, -4.3, 1.30), (0.12, -0.8, 0.72), 32, 3.4, 5),
        ], smooth=5, seed=4)

    @x6.part(k4, None)
    def _():                                                                    # noqa: F811
        ld = round(y14 + 14)
        b, pl, pr_ = balance6((0, 0, 0), [(0, 0), (ld, -11)], N, 1.0)
        st = stamp6((0, 0, 0), 0.92, glow=0.16)
        fs = list(range(0, N + 3))
        bpy.context.view_layer.update()
        st.parent = pl
        track(st, lambda f: dict(loc=(0, 0, 0.43 + 3.6 * (1 - ease((f - ld + 22) / 22, "s"))), rot=(0, 0, 360 * (1 - ease((f - ld + 22) / 26, "out")) + 8 * math.sin(f * 0.06) * ease((f - ld) / 20))))
        hide(st, ld - 24)
        del fs
        at = (0, 0.9, 3.35)
        F = list(range(round(y14 + 20), round(mil - 2), 3))
        for i, q in enumerate(F):
            o = number(f"${int(round(9.5e6 * ((i + 1) / len(F)) ** 1.5 / 1e5) * 1e5) if i < len(F) - 1 else 9500000:,}", at, 0.80, ink())
            vis(o, q, q + 3 if i < len(F) - 1 else round(mil))
        o = number("$9,500,000", at, 0.80, goldm())
        s = tuple(o.scale)
        key(o, "scale", [(mil, tuple(x * 1.35 for x in s), "BACK_OUT"), (mil + 9, s)])
        hide(o, mil)
        # gold and diamonds on the other side change nothing
        import pr
        from p6 import brilliant
        t0 = round(wei + 2)
        P = [(-0.27, -0.20, 0), (0.27, -0.20, 0), (-0.27, 0.0, 0), (0.27, 0.0, 0), (-0.27, 0.20, 0), (0.27, 0.20, 0), (-0.13, -0.10, 1), (0.13, -0.10, 1), (-0.13, 0.12, 1), (0.13, 0.12, 1), (0.0, 0.0, 2)]
        for i, (x, y, l) in enumerate(P[:11]):
            h = empty((0, 0, 0), "Bar", pr_)
            r_ = pr.gold_bar((0, 0, 0), 0, 2.1, h)
            del r_
            f = t0 + 4 * i
            key(h, "location", [(f - 8, (x, y, 4.2), "QUAD_IN"), (f, (x, y, 0.01 + 0.097 * l))])
            hide(h, f - 8)
        for i, (x, y) in enumerate(((-0.34, -0.28), (0.36, -0.26), (0.02, -0.38), (0.0, 0.0))):
            g = brilliant(0.13 if i < 3 else 0.22)
            g.parent = pr_
            f = t0 + 46 + 5 * i
            zz = (0.20, 0.20, 0.11)[i] if i < 3 else 0.43
            key(g, "location", [(f - 8, (x, y, 4.2), "QUAD_IN"), (f, (x, y, zz))])
            hide(g, f - 8)
        fly(k4, N + 1, [
            (k4, (-3.4, -4.6, 3.0), (-1.1, 0, 2.2), 30, 5.0, 6),
            (ld + 8, (-2.1, -5.2, 2.3), (-0.8, 0, 1.75), 30, 5.3, 7),
            (mil, (0.5, -6.9, 2.5), (0, 0, 2.35), 29, 6.9, 8),
            (wei + 6, (1.5, -6.4, 2.4), (0.35, 0, 2.15), 30, 6.4, 8),
            (exp + 6, (1.9, -5.6, 2.2), (0.35, 0, 1.95), 31, 5.7, 7),
            (N, (0.6, -6.0, 2.1), (0.0, 0, 2.0), 31, 5.9, 7),
        ], smooth=5, seed=5)


def pr4_apron(p, col=(0.28, 0.24, 0.20)):
    """long apron over the clothes, open at the back"""
    from p6 import coat
    return coat(p, col, 1.02, 0.50, 0.180, 0.232)


@scene("e3")
def e3(N):
    from q7 import DAY6, EVE6, bookcase, burnmat, cigar6, door6, flame6, mood, shatter, skeys, vase6, moustache
    import pr
    setup(N, bounces=(6, 3, 3, 6, 20))
    bright(sun=(50, 0, -34), energy=2.6)
    be, ar, hi, day, sec, buys, cig, lights, now, only, nob, but, rare = T("belonged"), T("Arthur"), T("Hind."), T("One day,"), T("with a second one."), T("Hind buys it."), T("He takes out"), T("And he lights"), T('"Now,"'), T("there's only one"), T("Nobody ever"), T("But that's"), T("stay rare")
    k1, k2 = round(nob - 4), round(but - 4)
    z = 0.18

    @x6.part(None, k1)
    def _():
        mood([(0, DAY6), (round(cig - 20), DAY6), (round(cig + 22), EVE6), (round(now + 8), EVE6), (round(now + 34), DAY6)])
        wl, wp, tr = mat6("StW", (0.15, 0.32, 0.27), 0.85, 0.15), kit3.noise_mat("StP", (0.27, 0.14, 0.08), (0.40, 0.23, 0.13), 3, 0.5, 0.3), mat6("StT", (0.80, 0.66, 0.38), 0.4, 0.5)
        island(7.4, 5.2, (0.1, 0.35, 0), 0.16)
        fl = kit3.noise_mat("StF", (0.36, 0.21, 0.12), (0.48, 0.30, 0.18), 2, 0.4, 0.3, 0.1, 14, dist=0.01)
        box((7.0, 4.7, 0.02), (0.1, 0.35, z - 0.01), fl, 0)
        box((4.3, 2.7, 0.025), (0.2, 0.05, z + 0.012), mat6("RugA", (0.72, 0.56, 0.28), 0.95, 0.1), 0.01)
        box((4.05, 2.45, 0.03), (0.2, 0.05, z + 0.014), mat6("RugB", (0.50, 0.10, 0.12), 0.95, 0.1), 0.01)
        Y, x0, x1, H = 2.45, -3.35, 3.55, 3.25
        dx = 2.35
        for a, b, zz0, zz1 in ((x0, dx - 0.59, 0, H), (dx + 0.59, x1, 0, H), (dx - 0.59, dx + 0.59, 2.22, H)):
            box((b - a, 0.14, zz1 - zz0), ((a + b) / 2, Y, z + (zz0 + zz1) / 2), wl, 0)
            if zz0 == 0:
                box((b - a, 0.18, 0.95), ((a + b) / 2, Y - 0.01, z + 0.475), wp, 0)
                box((b - a, 0.21, 0.05), ((a + b) / 2, Y - 0.01, z + 0.96), wp, 0.01)
        box((x1 - x0, 0.22, 0.10), ((x0 + x1) / 2, Y - 0.02, z + H - 0.04), tr, 0.02)
        door6((dx, Y, z), [(0, 0), (round(day + 1), 0), (round(day + 9), 105)])
        bookcase((-2.35, Y - 0.27, z), 1.75, 2.75, 0.36, 7, 3)
        # fireplace with the counter above it
        X = -0.35
        st = mat6("Marb", (0.90, 0.88, 0.84), 0.3, 0.5, coat=0.3)
        for sx in (-1, 1):
            box((0.28, 0.42, 1.08), (X + sx * 0.66, Y - 0.24, z + 0.54), st, 0.02)
        box((1.60, 0.42, 0.26), (X, Y - 0.24, z + 1.02), st, 0.02)
        box((1.78, 0.54, 0.07), (X, Y - 0.26, z + 1.18), st, 0.02)
        box((1.06, 0.10, 0.92), (X, Y - 0.10, z + 0.45), mat6("Soot", (0.05, 0.04, 0.04), 0.95), 0)
        for i in range(4):
            cyl(0.055, 0.62, (X + 0.03 * (i % 2), Y - 0.30 + 0.05 * i, z + 0.09 + 0.07 * (i // 2)), mat6("Log", (0.28, 0.16, 0.09), 0.9), (0, 90, 12 * (-1) ** i), n=14)
        flame6((X, Y - 0.26, z + 0.16), 0.62, -6, None, N, seed=4, power=30)
        for sx in (-1, 1):
            k5.candle5((X + sx * 0.72, Y - 0.28, z + 1.215), 0.20)
        cx, cz = X, z + 2.20
        box((1.16, 0.06, 1.16), (cx, Y - 0.10, cz), goldm(), 0.03)
        box((0.98, 0.07, 0.98), (cx, Y - 0.11, cz), mat6("CntB", (0.07, 0.10, 0.12), 0.6), 0.01)
        flip, back = round(sec + 14), round(only + 8)

        def cnt(s, m, a, b):
            o = say(s, (cx, Y - 0.17, cz - 0.33), 0.66, m, depth=0.08)
            vis(o, a, b)
            q = tuple(o.scale)
            if a:
                key(o, "scale", [(a, tuple(v * 1.5 for v in q), "BACK_OUT"), (a + 9, q)])
        cnt("1", goldm(), 0, flip)
        cnt("2", mat6("CntR", (0.92, 0.12, 0.10), 0.4, 0.4, coat=0.3), flip, back)
        cnt("1", goldm(), back, k1 + 1)
        # desk
        dt = z + 0.80
        wd = kit3.noise_mat("DkW", (0.30, 0.15, 0.08), (0.44, 0.25, 0.14), 3, 0.35, 0.4, coat=0.3)
        box((2.5, 1.0, 0.07), (-0.10, 0.10, dt - 0.035), wd, 0.02)
        box((1.9, 0.62, 0.005), (-0.10, 0.10, dt + 0.002), mat6("DkG", (0.10, 0.30, 0.20), 0.9), 0)
        for sx in (-1, 1):
            box((0.62, 0.86, 0.73), (-0.10 + sx * 0.86, 0.12, z + 0.365), wd, 0.015)
            for j in range(3):
                box((0.52, 0.03, 0.19), (-0.10 + sx * 0.86, -0.325, z + 0.13 + 0.225 * j), wd, 0.012)
                sphere(0.022, (-0.10 + sx * 0.86, -0.36, z + 0.13 + 0.225 * j), goldm(), None, 14)
        box((1.1, 0.03, 0.55), (-0.10, 0.35, z + 0.42), wd, 0)
        nm = say("ARTHUR HIND", (-0.10, -0.98, z + 0.02), 0.30, ink(), depth=0.09)
        popin(nm, ar - 1)
        # banker's lamp
        lp = empty((-1.12, 0.28, dt), "Lamp")
        cyl(0.10, 0.03, (0, 0, 0.015), goldm(), parent=lp, n=32, bevel=0.008)
        cyl(0.012, 0.36, (0, 0, 0.19), goldm(), parent=lp, n=12)
        o = kit3.lathe([(0.001, 0.0), (0.05, 0.0), (0.075, 0.03), (0.085, 0.08)], (0, 0, 0.0), mat6("LpG", (0.06, 0.42, 0.24), 0.15, 0.6, coat=0.5), (0, 0, 0), lp, 24)
        o.scale, o.location, o.rotation_euler = (2.1, 1.0, 1.0), (0, -0.03, 0.44), (math.pi, 0, 0)
        li = kit3.light("POINT", (-1.12, 0.22, dt + 0.34), 9, 0.05, (1.0, 0.80, 0.52))
        del li
        # the stamp under glass
        dm = empty((0.12, -0.10, dt), "Dome")
        cyl(0.185, 0.035, (0, 0, 0.0175), wd, parent=dm, n=48, bevel=0.01)
        kit3.lathe([(0.165, 0.035), (0.165, 0.24), (0.150, 0.31), (0.105, 0.365), (0.05, 0.388), (0.001, 0.392)], (0, 0, 0), glass6("DomeG", (0.97, 0.985, 1.0), (0.80, 0.90, 0.96), 2.0, 0.35), (0, 0, 0), dm, 48)
        sphere(0.018, (0, 0, 0.41), goldm(), dm, 16)
        cyl(0.010, 0.05, (0, 0, 0.06), goldm(), parent=dm, n=10)
        stamp6((0, 0, 0.185), 0.23, 14, dm, glow=0.22)
        # candle
        ca = (-0.72, -0.14, dt)
        k5.candle5(ca, 0.15, power=6)
        # the owner
        hx, hy = -0.34, 0.92
        h = pr4.guy("Hind", "suit", dict(nose=0.9, nosew=0.6, jaw=0.5, cheeks=1.1, chin=0.3, brow=0.5), top=("jacket", (0.40, 0.07, 0.12)), pants=(0.14, 0.13, 0.15), hair=(0.46, 0.45, 0.44), hair_style="receding", skin="light", belly=0.9, fingers=0.55)
        moustache(h, (0.42, 0.41, 0.40), 1.05)
        ci, tip = cigar6(h, lit=round(lights + 30), N=N)
        inm = round(cig + 20)
        for o in ci[:-1]:
            hide(o, inm)
        tw = Vector((hx + tip[0], hy + tip[1], z + tip[2]))
        burn, up_ = round(lights + 6), round(lights + 22)
        take = ((0.06, 0.50, 1.10), 1.0, (-0.1, 1.0, 0.1), (-0.6, 0.0, 0.8))
        low = ((ca[0] - hx) * -1 - 0.02, hy - ca[1] - 0.06, 1.10)
        dip = (low, 1.0, (-0.25, 0.9, -0.25), (-1.0, 0.1, 0.1))
        hl = ((0.115, 0.385, 1.36), 1.0, (-0.25, 0.55, 0.80), (-1.0, 0.1, 0.1))
        g0, g1 = round(buys + 4), round(buys + 20)
        R = [(0, "chest"), (round(sec + 8), "chest"), (round(sec + 22), "table"), (g0 - 4, "table"), (g0 + 10, take), (round(cig), take), (round(cig + 14), "hold"), (round(lights - 4), "hold"), (round(lights + 4), dip), (burn + 4, dip), (up_, hl), (round(now + 2), hl), (round(now + 16), "table")]
        L = [(0, "hips"), (round(buys - 8), "hips"), (round(buys + 2), "give"), (round(buys + 14), "table"), (round(cig - 4), "table"), (round(cig + 4), "chest"), (round(cig + 9), "chest"), (round(cig + 20), "lips"), (round(cig + 30), "lips"), (round(cig + 42), "hips"), (round(now + 18), "hips"), (round(now + 30), "pointup"), (k1, "pointup")]

        def lk(f):
            if f < be:
                return (0.1, -0.3, z + 1.2), 0.5
            if f < day + 4:
                return (0.9, -5, z + 1.7), 0.8
            if f < cig:
                return (1.55, 0.5, z + 1.5), 0.95
            if f < lights - 6:
                return (0.1, -2.5, z + 1.5), 0.8
            if f < burn + 2:
                return (ca[0], ca[1] - 0.3, z + 1.25), 0.45
            if f < now:
                return (0.05, -2.0, z + 1.52), 0.7
            return (1.5, 0.3, z + 1.6), 0.9
        perform(h, N, [(0, "77_02", 2.5, 1, 6)], (hx, hy, z), lk, R=R, L=L, curl=None)
        # cigar on its way from the pocket
        hc = empty((0, 0, 0), "CigH")
        cyl(0.0125, 0.15, (0, 0, 0), kit3.noise_mat("CigB", (0.24, 0.12, 0.06), (0.36, 0.20, 0.10), 40, 0.7), (90, 0, 0), hc, 16)
        cyl(0.0137, 0.018, (0, 0.02, 0), mat6("CigR", (0.80, 0.10, 0.08), 0.35, 0.5), (90, 0, 0), hc, 16)
        lf = k5.hand("L", (hx, hy), 6, L, z)
        track(hc, lambda f: dict(loc=tuple(Vector(lf(f)[0]) + Vector((-0.02, -0.06, 0.10))), rot=(0, 0, 12)))
        hide(hc, round(cig + 7), inm)
        # the man with the second one
        v = pr4.guy("Vis", "suit", dict(nose=1.3, jaw=-0.2, cheeks=-0.5, chin=0.4, long=0.3), top=("jacket", (0.66, 0.54, 0.36)), pants=(0.30, 0.25, 0.19), hair=(0.20, 0.12, 0.07), skin="light", fingers=0.45)
        k5.hat(v, "fedora", (0.42, 0.33, 0.22), (0.16, 0.11, 0.08))
        D0, D1, arr = (dx, Y + 0.75, z), (1.62, 0.42, z), round(day + 44)
        show2 = ((0.06, 0.50, 1.46), 1.0, (-0.2, 0.5, 0.85), (-1.0, 0.1, 0.1))
        vL = [(0, "down"), (arr - 10, "down"), (arr + 2, show2), (g0 + 2, show2), (g0 + 12, "give"), (round(cig), "give"), (round(cig + 12), "down"), (burn + 8, "down"), (burn + 22, "head")]
        vR = [(0, "down"), (burn + 10, "down"), (burn + 24, "head")]
        perform(v, N, [(0, "104_19", 0.9, 1.25, -17), (arr, "77_02", 6.0, 1, -84)], path([(round(day + 4), D0), (arr, D1)]), lambda f: ((hx, hy - 0.2, z + (1.55 if f > cig else 1.4)), 0.9), R=vR, L=vL)
        hideP(v, round(day + 1))
        vf = k5.hand("L", lambda f: (D1[0], D1[1]), -84, vL, z)
        rf = k5.hand("R", (hx, hy), 6, R, z)
        # the second stamp: his hand, the owner's hand, the flame
        bm, sk = burnmat("Burn6", f"{x6.R}/assets/tex6/stamp.png")
        s2 = stamp6((0, 0, 0), 0.24, glow=0.22)
        for o in s2.children:
            if o.name.startswith("StF"):
                o.data.materials.clear()
                o.data.materials.append(bm)
                o.scale = (1, 1, 1)
            else:
                hide(o, 0, burn)
        skeys(sk, [(0, 0.0), (burn + 12, 0.0), (round(now - 4), 1.0), (round(now + 4), 1.2)])

        def sp(f):
            a, b = Vector(vf(f)[0]) + Vector((-0.02, -0.03, 0.18)), Vector(rf(f)[0]) + Vector((0.015, -0.03, 0.17))
            u = ease((f - g0 - 2) / (g1 - g0))
            t = ease((f - lights + 8) / 12) * (1 - ease((f - burn - 3) / 12))   # turned upside down over the candle
            p = a.lerp(b, u) + Vector((0, -0.15, 0.32)) * math.sin(math.pi * u)
            if t > 0:
                p = p + (Vector((ca[0] + 0.02, ca[1] - 0.01, dt + 0.36)) - p) * t * 0.9
            return dict(loc=tuple(p), rot=(0, 7 * math.sin(f * 0.09) * (1 - t), 16 + 360 * u), scale=1 + 0.35 * math.exp(-((f - arr - 8) / 8.0) ** 2))
        track(s2, sp)
        hide(s2, round(day + 30), round(now + 5))
        ff = flame6((0, 0, 0), 0.25, burn, round(now + 4), N, seed=9, power=16, grow=7)

        def fp(f):
            q = Vector(sp(f)["loc"])
            u = min(1, max(0, (f - burn) / (now - burn)))
            return dict(loc=(q.x, q.y - 0.02, q.z - 0.10 + 0.17 * u))
        track(ff, fp)
        # ash
        am = mat6("AshM", (0.05, 0.045, 0.045), 0.95)
        g = random.Random(7)
        for i in range(16):
            f = burn + 16 + i * 2.6
            q = Vector(sp(f)["loc"])
            o = box((g.uniform(0.012, 0.03), 0.002, g.uniform(0.012, 0.028)), (0, 0, 0), am, 0)
            a, dx_ = g.uniform(0, 6), g.uniform(-0.10, 0.10)
            fs = [round(f) + j for j in range(0, 34, 3)]
            key(o, "location", [(t, (q.x + dx_ * j / 11 + 0.03 * math.sin(a + j), q.y - 0.02, max(dt + 0.006, q.z + 0.04 * (j < 3) * j - 0.045 * max(0, j - 2))), "SINE_IN_OUT") for j, t in enumerate(fs)])
            key(o, "rotation_euler", [(t, (a + j * 0.9 if j < 10 else math.pi / 2, j * 0.4, a), "LINEAR") for j, t in enumerate(fs)])
            hide(o, round(f))
        vapor((tw.x, tw.y, tw.z + 0.01), round(lights + 34), k1, N, rate=0.34, s=0.085, spread=0.05, drop=False, life=40, seed=5, up=0.42, alpha=0.5, rim=0.01)
        # the money
        cb = pr.cash_block((0.42, 0.30, 0.24), (0, 0, dt), 0)
        key(cb, "location", [(round(buys - 2), (-0.10, 0.30, dt - 0.55), "BACK_OUT"), (round(buys + 5), (-0.10, 0.02, dt), "CUBIC_OUT"), (round(buys + 16), (0.78, 0.12, dt))])
        for o in cb.children_recursive:
            hide(o, round(buys - 2))
        fly(1, k1, [
            (1, (0.75, -1.25, z + 1.32), (0.12, -0.10, z + 1.00), 34, 1.25, 4.5),
            (26, (0.95, -1.75, z + 1.45), (0.08, 0.05, z + 1.08), 32, 1.8, 5),
            (be + 14, (1.55, -3.9, z + 1.95), (0.0, 0.6, z + 1.40), 30, 4.7, 6),
            (ar + 6, (1.35, -4.8, z + 1.95), (0.05, 0.6, z + 1.35), 29, 5.5, 7),
            (day + 12, (0.55, -4.9, z + 1.95), (0.75, 0.8, z + 1.35), 29, 5.7, 7),
            (arr + 6, (0.45, -3.3, z + 1.75), (0.75, 0.5, z + 1.45), 30, 3.7, 5.5),
            (buys + 8, (0.75, -3.5, z + 2.0), (0.42, 0.4, z + 1.22), 30, 3.9, 5.5),
            (cig + 10, (0.55, -2.1, z + 1.78), (-0.20, 0.7, z + 1.48), 31, 2.9, 4.5),
            (lights + 2, (0.20, -1.95, z + 1.66), (-0.45, 0.5, z + 1.30), 32, 2.3, 4.5),
            (up_ + 6, (0.42, -1.05, z + 1.64), (-0.36, 0.65, z + 1.50), 32, 1.7, 4),
            (now - 4, (0.60, -1.15, z + 1.64), (-0.30, 0.65, z + 1.50), 32, 1.8, 4),
            (now + 26, (0.55, -3.7, z + 1.85), (0.45, 0.8, z + 1.55), 30, 4.5, 6),
            (k1, (0.35, -4.1, z + 1.95), (0.35, 0.9, z + 1.60), 30, 5.0, 7),
        ], smooth=5, seed=6)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        gm, dk = mat6("FcG", (0.42, 0.52, 0.56), 0.35, 0.5, metal=0.3, coat=0.3), mat6("FcD", (0.10, 0.11, 0.12), 0.8)
        cb = empty((0.25, 0, 0), "Cab")
        for a, b in (((0.02, 0.62, 1.30), (-0.30, 0, 0.65)), ((0.02, 0.62, 1.30), (0.30, 0, 0.65)), ((0.62, 0.02, 1.30), (0, 0.31, 0.65)), ((0.62, 0.64, 0.03), (0, 0, 1.30)), ((0.62, 0.62, 0.05), (0, 0, 0.025))):
            box(a, b, gm, 0.006, parent=cb)
        ws = mat6("Wh", (0.97, 0.97, 0.97), 0.4)
        op = round(k1 + 9)
        for j in range(3):
            d = empty((0, 0, 0.06 + 0.415 * j), "Drw", cb)
            box((0.57, 0.025, 0.395), (0, -0.315, 0.20), gm, 0.012, parent=d)
            for a, b in (((0.02, 0.56, 0.30), (-0.26, -0.03, 0.17)), ((0.02, 0.56, 0.30), (0.26, -0.03, 0.17)), ((0.52, 0.02, 0.30), (0, 0.24, 0.17)), ((0.52, 0.56, 0.02), (0, -0.03, 0.03))):
                box(a, b, dk, 0, parent=d)
            cyl(0.014, 0.18, (0, -0.37, 0.12), goldm(), (0, 90, 0), d, 14)
            box((0.34, 0.012, 0.13), (0, -0.332, 0.27), ws, 0.004, parent=d)
            say(("LIES", "MYTHS", "PROOF")[j], (0, -0.342, 0.228), 0.088, ink(), depth=0.008, parent=d)
            if j == 2:
                key(d, "location", [(op, (0, 0, 0.06 + 0.83), "BACK_OUT"), (op + 9, (0, -0.44, 0.06 + 0.83))])
        h = pr4.hero()
        at, fc = (-0.42, -0.62, 0), 62
        R = [(0, ((0.02, 0.44, 1.05), 1.0, (-0.2, 0.9, 0.1), (0, 0, -1))), (op, ((0.02, 0.44, 1.05), 1.0, (-0.2, 0.9, 0.1), (0, 0, -1))), (op + 9, ((0.24, 0.16, 1.05), 1.0, (-0.2, 0.9, 0.1), (0, 0, -1))), (op + 20, "shrug")]
        perform(h, N, [(k1, "77_02", 5.0, 1, fc)], at, lambda f: ((0.25, -0.5, 1.0), 0.95) if f < op + 12 else ((0.15, -2.0, 1.9), 0.9) if f < op + 20 else ((0.9, -6, 1.6), 0.85), R=R, L=[(0, "down"), (op + 14, "down"), (op + 24, "shrug")])
        mo = empty((0, 0, 0), "Moth")
        bd, wm = mat6("MothB", (0.45, 0.36, 0.26), 0.9), mat6("MothW", (0.72, 0.62, 0.48), 0.9)
        sphere(0.018, (0, 0, 0), bd, mo, 14, 1, 2.6, 1)
        fs = list(range(k1 - 1, k2 + 2))
        for sg in (-1, 1):
            w = mesh("Wing", [(0, -0.030, 0), (sg * 0.085, -0.060, 0), (sg * 0.105, 0.0, 0), (sg * 0.060, 0.045, 0), (0, 0.030, 0)], [(0, 1, 2, 3, 4)], wm, parent=mo, smooth=False)
            x6.curves(w, "rotation_euler", fs, [(0, sg * 1.05 * math.sin(f * 2.3), 0) for f in fs])
        track(mo, lambda f: (lambda u: dict(loc=(0.25 + 0.55 * u + 0.16 * math.sin(7 * u), -0.45 - 0.5 * u, 0.98 + 1.05 * u ** 0.8 + 0.08 * math.sin(13 * u)), rot=(20, 15 * math.sin(f), -40 + 60 * math.sin(4 * u)), scale=1.5))(max(0, (f - op - 4) / 26)))
        hide(mo, op + 3)
        dust((0.25, -0.5, 1.05), op + 4, 12, 0.35, 0.10, 3)
        fly(k1, k2, [(k1, (1.9, -2.9, 1.75), (0.10, -0.25, 1.08), 31, 3.0, 5), (op + 12, (1.35, -2.7, 1.65), (0.05, -0.35, 1.15), 31, 2.7, 4.5), (k2, (0.9, -3.3, 1.60), (0.0, -0.4, 1.20), 31, 3.1, 5)], smooth=5, seed=8)

    @x6.part(k2, None)
    def _():                                                                    # noqa: F811
        pl = mat6("Plinth6", (0.93, 0.93, 0.95), 0.5, 0.3)
        xs = (-0.15, 1.05)
        for x in xs:
            box((0.62, 0.62, 0.92), (x, 0, 0.46), pl, 0.02)
        keep, prof = vase6((xs[1], 0, 0.92), None, 1.15)
        del keep
        bad, _p = vase6((0, 0, 0), None, 1.15)
        po = round(k2 + 13)
        cr = po + 13

        def fall(f):
            u = max(0, (f - po) / 30)
            if u == 0:
                return dict(loc=(xs[0], 0, 0.92), rot=(0, 0, 0))
            a = min(1, u / 0.20)
            return dict(loc=(xs[0] + 0.06 * a, -0.44 * a - 0.75 * max(0, u - 0.10), 0.92 + 0.03 * a - 4.9 * max(0, u - 0.12) ** 2 * 1.45), rot=(95 * min(1, u / 0.43) ** 1.2, 0, 0))
        track(bad, fall)
        hide(bad, None, cr)
        e = fall(cr)["loc"]
        shatter((e[0], e[1] - 0.15, 0.06), prof, cr, N, (0, -0.5, 0), 5, s=1.15, out=1.5)
        dust((e[0], e[1] - 0.2, 0), cr, 16, 0.7, 0.16, 6)
        h = pr4.hero()
        at, fc = (-0.95, 0.20, 0), 68
        ps = ((0.10, 0.62, 1.22), 1.0, (-0.1, 0.9, 0.1), (0.4, 0.9, 0.0))
        perform(h, N, [(k2, "77_02", 4.0, 1, fc), (cr + 8, "77_02", 3.0, 1, 25)], at, lambda f: ((xs[0], 0, 1.2), 0.9) if f < po + 4 else ((0, -1.3, 0.1), 0.9) if f < cr + 9 else ((1.6, -6, 1.5), 0.85), R=[(k2, "chest"), (po - 8, "chest"), (po, ps), (po + 6, ps), (po + 20, "down")], L=[(k2, "down"), (cr + 10, "down"), (cr + 22, "present")])
        for x in xs:
            o = say("$10", (x, -0.33, 0.40), 0.24, ink(), depth=0.05)
            hide(o, None, cr if x == xs[0] else round(rare) - 1)
        o = say("$1M", (xs[1], -0.33, 0.38), 0.27, goldm(), depth=0.06)
        popin(o, round(rare) - 1)
        fly(k2, N + 1, [(k2, (1.3, -3.9, 1.8), (0.25, 0, 1.05), 30, 4.1, 6), (cr, (1.0, -4.1, 1.55), (0.25, -0.1, 0.90), 30, 4.1, 6), (N, (1.55, -3.3, 1.45), (0.55, 0, 1.02), 31, 3.4, 5.5)], smooth=5, seed=9, shakes=((cr, 0.03, 8),))
