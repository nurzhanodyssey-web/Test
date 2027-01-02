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
        popout(y, bri + 30)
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
            (k3, (-0.9, -4.25, 2.05), (-0.45, -0.3, 1.58), 32, 3.7, 5),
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
        t0 = round(wei + 2)
        so = round(T("ever sold.") + 7)
        # the pan with the gold slowly wins ground, then the stamp slams down and throws everything off
        b, pl, pr_ = balance6((0, 0, 0), [(0, 0), (ld, -11)] + [(t0 + 4 * i, -11 + 0.42 * (i + 1)) for i in range(11)] + [(t0 + 46 + 5 * i, -5.2 + 1.5 * i) for i in range(4)] + [(so, -19)], N, 1.0)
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
        popout(o, wei - 4)
        # gold and diamonds on the other side change nothing
        import pr
        from p6 import brilliant
        rg = np.random.default_rng(11)

        def thrown(o, f, x, y, z, big):                                        # falls onto the pan, flies off when the stamp slams down
            v = (x * 3.0 + rg.uniform(-0.3, 0.45), y * 2.6 + rg.uniform(-0.5, 0.1), rg.uniform(4.3, 5.6) + 0.5 * z + 0.4 * (not big))
            w = [rg.uniform(-420, 420) for _ in range(3)]

            def m(q):
                u = min(1.0, max(0.0, (q - f + 8) / 8))
                t = max(0.0, (q - so - 1) / 30)
                return dict(loc=(x + v[0] * t, y + v[1] * t, z + (4.2 - z) * (1 - u * u) + v[2] * t - 4.6 * t * t), rot=tuple(a * t for a in w))
            track(o, m)
            hide(o, f - 8)
        P = [(-0.27, -0.20, 0), (0.27, -0.20, 0), (-0.27, 0.0, 0), (0.27, 0.0, 0), (-0.27, 0.20, 0), (0.27, 0.20, 0), (-0.13, -0.10, 1), (0.13, -0.10, 1), (-0.13, 0.12, 1), (0.13, 0.12, 1), (0.0, 0.0, 2)]
        for i, (x, y, l) in enumerate(P[:11]):
            h = empty((0, 0, 0), "Bar", pr_)
            r_ = pr.gold_bar((0, 0, 0), 0, 2.1, h)
            del r_
            thrown(h, t0 + 4 * i, x, y, 0.01 + 0.097 * l, True)
        for i, (x, y) in enumerate(((-0.34, -0.28), (0.36, -0.26), (0.02, -0.38), (0.0, 0.0))):
            g = brilliant(0.13 if i < 3 else 0.22)
            g.parent = pr_
            thrown(g, t0 + 46 + 5 * i, x, y, (0.20, 0.20, 0.11)[i] if i < 3 else 0.43, False)
        fly(k4, N + 1, [
            (k4, (-3.4, -4.6, 3.0), (-1.1, 0, 2.2), 30, 5.0, 6),
            (ld + 8, (-2.1, -5.2, 2.3), (-0.8, 0, 1.75), 30, 5.3, 7),
            (mil, (0.5, -6.9, 2.5), (0, 0, 2.35), 29, 6.9, 8),
            (wei + 14, (2.0, -4.7, 2.25), (0.75, 0, 1.78), 30, 4.9, 6),
            (exp + 8, (1.5, -4.4, 1.95), (0.45, 0, 1.72), 31, 4.6, 6),
            (so - 4, (1.0, -5.0, 1.9), (0.15, 0, 1.75), 31, 5.0, 7),
            (so + 12, (0.5, -5.9, 2.0), (0.1, 0, 2.05), 31, 5.9, 7),
            (N, (0.3, -6.2, 2.05), (0.1, 0, 2.15), 31, 6.1, 7),
        ], smooth=5, seed=5, shakes=((so + 5, 0.022, 9),), full=[(so, N)])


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
            box((0.28, 0.40, 0.88), (X + sx * 0.66, Y - 0.23, z + 0.44), st, 0.02)
        box((1.64, 0.44, 0.27), (X, Y - 0.24, z + 1.015), st, 0.02)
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
        nm = say("ARTHUR HIND", (-0.10, -0.92, z + 0.03), 0.34, goldm(), depth=0.10)
        popin(nm, ar - 1)
        popout(nm, day + 8)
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
                hide(o, round(day + 30), burn)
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
        vapor((tw.x, tw.y, tw.z + 0.01), round(lights + 34), round(only - 12), N, rate=0.34, s=0.085, spread=0.05, drop=False, life=40, seed=5, up=0.42, alpha=0.5, rim=0.01)
        # the money
        cb = pr.cash_block((0.42, 0.30, 0.24), (0, 0, dt), 0)
        key(cb, "location", [(round(buys - 2), (-0.10, 0.30, dt - 0.55), "BACK_OUT"), (round(buys + 5), (-0.10, 0.02, dt), "CUBIC_OUT"), (round(buys + 16), (0.78, 0.12, dt))])
        for o in cb.children_recursive:
            hide(o, round(buys - 2))
        fly(1, k1, [
            (1, (0.75, -1.25, z + 1.32), (0.12, -0.10, z + 1.00), 34, 1.25, 4.5),
            (26, (0.95, -1.75, z + 1.45), (0.08, 0.05, z + 1.08), 32, 1.8, 5),
            (be + 14, (1.55, -3.9, z + 1.95), (0.0, 0.6, z + 1.40), 30, 4.7, 6),
            (ar + 6, (1.20, -5.1, z + 1.80), (0.02, 0.4, z + 1.05), 29, 5.5, 7),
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


@scene("e4")
def e4(N):
    from q7 import clone, forest, rocks, volcano
    import pr
    setup(N, bounces=(5, 2, 2, 4, 16))
    bright(sun=(50, 0, -38), energy=2.8)
    lone, y95, bot, find, looks, isnt, before, dinos, come, fem, this, so, went = T("loneliest"), T("In 1895,"), T("a botanist"), T("and finds"), T("It looks like"), T("It isn't."), T("Plants like this"), T("the dinosaurs."), T("They come in"), T("female."), T("This one"), T("So, people"), T("went looking")
    k1, k2, k3, k4, k5_ = (round(f - 4) for f in (y95, looks, before, come, so))
    gm = grassmat("GrassL", (0.20, 0.38, 0.12), (0.46, 0.62, 0.24))

    @x6.part(None, k1)
    def _():
        R_ = 1.9
        pl = empty((0, 0, 1.25), "Planet")
        sphere(R_, (0, 0, 0), kit3.noise_mat("PlG", (0.28, 0.48, 0.18), (0.46, 0.64, 0.28), 1.6, 0.9, 0.1, 0.5, 9, dist=0.03), pl, 72)
        g = np.random.default_rng(3)
        d = g.normal(size=(900, 3))
        d /= np.linalg.norm(d, axis=1)[:, None]
        t = tuft("TuP", 9, 0.13, 0.05, 5, gm, 0.007)
        for i in range(260):                                                   # little tufts all over the ball
            o = link(bpy.data.objects.new("T", t.data))
            o.parent = pl
            v = Vector(d[i])
            o.location = v * (R_ - 0.005)
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = v.to_track_quat("Z", "Y")
        c, me = cycad((0, 0, R_ - 0.03), 0.62, 2, pl, h=1.5, cones=3)
        del c, me
        x6.curves(pl, "rotation_euler", [0, k1 + 2], [(0, 0, 0), (0, 0, math.radians(50))])
        tb = tumble(0.25, 2)
        a0, a1 = -62, 74

        def roll(f):
            u = (f - 20) / (k1 - 18)
            a = math.radians(a0 + (a1 - a0) * u)
            h = R_ + 0.24 + 0.18 * abs(math.sin(u * 15))
            return dict(loc=(h * math.sin(a), -0.44 * h * math.cos(a), 1.25 + 0.898 * h * math.cos(a)), rot=(10, math.degrees(R_ * (a - math.radians(a0)) / 0.25), 0))
        track(tb, roll)
        hide(tb, 19)
        for i, (x, y, z, s) in enumerate(((-3.6, 3.5, 2.9, 0.8), (3.9, 4.5, 1.6, 1.0), (1.7, 5.5, 4.3, 0.7))):
            m = mat6("Cloud6", (1, 1, 1), 1.0, 0.0)
            cl = empty((x, y, z), "Cl")
            for a, b, r in ((0, 0, 0.42), (0.42, -0.06, 0.30), (-0.44, -0.08, 0.28), (0.18, 0.16, 0.30)):
                sphere(r * s, (a * s, 0, b * s), m, cl, 24)
            track(cl, lambda f, x=x, y=y, z=z, i=i: dict(loc=(x + 0.006 * f * (1 + 0.3 * i), y, z)))
        fly(1, k1, [(1, (1.4, -7.6, 5.0), (0, 0, 2.5), 30, 8.0, 8), (lone, (0.6, -6.3, 4.3), (0, 0, 3.05), 31, 6.5, 7), (k1, (-0.9, -5.2, 4.0), (0, 0, 3.55), 32, 5.3, 6)], smooth=5, seed=1)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        px, py = 1.15, 0.95
        from q7 import DAY6, mood
        lg = dict(DAY6, amb=1.05, sun=3.4, ambc=(0.96, 1.0, 0.90))
        mood([(0, dict(DAY6, sun=2.8)), (k1 - 1, dict(DAY6, sun=2.8)), (k1, lg), (k2 - 1, lg), (k2, dict(DAY6, sun=2.8))])
        savanna((0, 0, 0), 60, 4200, clear=((-5, 0.55, 0.8), (-4, 0.5, 0.8), (-3, 0.5, 0.8), (-2, 0.45, 0.8), (-1.1, 0.4, 0.9), (px, py, 0.55), (-3.4, -1.6, 0.9)), seed=7, trees=(), front=-5, tall=0.9, mountain=False, gmat=gm, half=16, lush=True)
        g = random.Random(6)
        P = [(-7.6, 3.2, 1.0), (-5.3, 4.1, 1.2), (-3.2, 3.3, 0.95), (-1.3, 4.6, 1.25), (3.4, 4.2, 1.1), (5.2, 3.0, 1.0), (7.4, 4.6, 1.2)]
        P += [(g.uniform(-15, 17), g.uniform(6.5, 24), g.uniform(1.1, 1.7)) for _ in range(26)]
        forest(P, 3, 2)
        rocks([(px + 0.75, py + 0.35, 0.34), (px - 0.62, py + 0.55, 0.26), (px + 0.45, py - 0.42, 0.18), (-2.5, 1.5, 0.3), (-4.6, -0.6, 0.22)], 3)
        c, me = cycad((px, py, 0), 1.0, 2, None, h=1.55)
        del c, me
        y = say("1895", (-3.1, 1.75, 0.10), 1.05, goldm(), depth=0.24)
        popin(y, y95 + 8)
        popout(y, bot + 14)
        w = pr4.guy("Wood", "suit", dict(nose=0.8, jaw=0.2, cheeks=0.2, chin=0.4, long=0.3, brow=0.3), top=("jacket", (0.50, 0.40, 0.26)), pants=(0.36, 0.30, 0.22), hair=(0.38, 0.27, 0.17), hair_style="short", beard="full", skin="light", fingers=0.45)
        k5.hat(w, "straw", (0.86, 0.76, 0.54), (0.30, 0.18, 0.10))
        arr = round(find + 12)
        A, B = (-1.12 - (arr - k1) * 0.0437, 0.50, 0.02), (-0.30, 0.42, 0.02)
        st = ((0.30, 0.34, 1.02), 1.0, (-0.1, 0.9, 0.2), (-1.0, 0.0, 0.2))
        R = [(0, st), (arr + 2, st)]
        L = [(0, "down"), (arr - 2, "down"), (arr + 12, ((0.16, 0.42, 1.38), 1.0, (-0.2, 0.5, 0.85), (-1.0, 0.1, 0.1))), (k2, ((0.16, 0.42, 1.38), 1.0, (-0.2, 0.5, 0.85), (-1.0, 0.1, 0.1)))]
        at = path([(k1, A), (arr, B)])
        perform(w, N, [(0, "104_19", 1.0, 1.12, 88), (arr, "77_02", 4.0, 1, 72)], at, lambda f: ((-1.0 + 0.05 * (f - k1), -3.0, 1.4), 0.45) if f < find - 14 else ((px, py - 0.1, 1.75), 0.95), R=R, L=L)
        rf = k5.hand("R", lambda f: at(f)[:2], lambda f: 88 - 16 * ease((f - arr + 7) / 14), R, 0.02)
        sk = empty((0, 0, 0), "Stick")
        cyl(0.016, 1.15, (0, 0, -0.45), kit3.noise_mat("StkW", (0.36, 0.22, 0.12), (0.52, 0.34, 0.20), 6, 0.6), parent=sk, n=12)
        sphere(0.030, (0, 0, 0.13), goldm(), sk, 16)
        track(sk, lambda f: dict(loc=tuple(Vector(rf(f)[0]) + Vector((0.02, -0.05, -0.02 + 0.05 * abs(math.sin(f * 0.19)) * (1 - ease((f - arr) / 6))))), rot=(0, 9 * math.sin(f * 0.19) * (1 - ease((f - arr) / 6)), 0)))
        lf = k5.hand("L", lambda f: at(f)[:2], lambda f: 88 - 16 * ease((f - arr + 7) / 14), L, 0.02)
        mg = magnifier(0.34)
        track(mg, lambda f: dict(loc=tuple(Vector(lf(f)[0]) + Vector((0.02, -0.03, 0.27))), rot=(0, 0, 72)))
        hide(mg, arr + 3)
        sun = kit3.light("SPOT", (px + 1.4, py - 2.4, 7.0), 900, 0.35, (1.0, 0.90, 0.66), (px, py, 1.2), 30, 0.7)
        x6.curves(sun.data, "energy", [0, round(find - 6), round(find + 14), k2 + 2], [0, 0, 900, 900])
        X = lambda f: at(f)[0]                                                 # noqa: E731
        fly(k1, k2, [
            (k1, (-7.2, -5.6, 2.1), (-4.7, 0.6, 1.15), 30, 6.0, 7),
            (bot + 14, (X(bot + 14) + 0.9, -4.3, 1.75), (X(bot + 14) + 0.5, 0.5, 1.18), 30, 4.8, 6),
            (find - 14, (X(find - 14) + 1.2, -3.9, 1.65), (X(find - 14) + 0.85, 0.5, 1.25), 30, 4.4, 5.5),
            (arr + 6, (0.25, -4.1, 1.70), (0.50, 0.6, 1.45), 30, 4.7, 6),
            (k2, (0.70, -3.2, 1.75), (0.75, 0.7, 1.62), 31, 3.9, 5),
        ], smooth=6, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        sm = kit3.noise_mat("Sand7", (0.90, 0.82, 0.62), (0.97, 0.91, 0.74), 2.0, 0.95, 0.1, 0.4, 9, dist=0.02)
        for x in (-1.75, 1.75):
            sphere(1.05, (x, 0, -0.06), sm, None, 48, 1, 1, 0.24)
        p = pr.palm((-1.75, 0, 0.15), 0.62, 3, 0.35)
        del p
        c, me = cycad((1.75, 0, 0.15), 0.98, 4, None, h=1.75)
        del c, me
        sh = empty((-1.55, -0.95, 0.02), "Shades")
        for i, (x, y, r) in enumerate(((-1.25, -0.62, 0.115), (-1.02, -0.45, 0.105))):
            sphere(r, (x, y, 0.20), kit3.noise_mat("Coco", (0.26, 0.15, 0.08), (0.40, 0.25, 0.14), 20, 0.9), None, 24)
        del sh
        b = [box((0.66, 0.16, 0.15), (0, -0.2, 1.50 + dz), ink(), 0.02) for dz in (-0.17, 0.17)]
        for o in b:
            popin(o, round(looks + 16))
        sl = box((0.17, 0.20, 1.15), (0, -0.24, 1.50), mat6("RedS", (0.93, 0.10, 0.10), 0.35, 0.4, coat=0.3), 0.02, (0, 32, 0))
        q = round(isnt - 1)
        key(sl, "location", [(q - 6, (0.9, -0.24, 4.6), "QUAD_IN"), (q, (0, -0.24, 1.50))])
        hide(sl, q - 6)
        for o in b:
            s0 = tuple(o.scale)
            key(o, "rotation_euler", [(q, (0, 0, 0), "SINE_OUT"), (q + 3, (0, 0.10, 0), "SINE_IN_OUT"), (q + 7, (0, -0.05, 0), "SINE_IN_OUT"), (q + 11, (0, 0, 0))])
            del s0
        fly(k2, k3, [(k2, (-2.4, -6.6, 2.0), (-0.9, 0, 1.55), 30, 6.7, 7), (isnt - 8, (0.0, -6.9, 1.95), (0, 0, 1.52), 30, 6.9, 7), (k3, (0.7, -5.7, 1.85), (0.45, 0, 1.55), 31, 5.8, 7)], smooth=5, seed=3, shakes=((q, 0.05, 9),))

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        savanna((0, 0, 0), 60, 3600, clear=((-1.2, 0, 1.3), (2.5, 1.5, 2.2), (5.5, 2, 2)), seed=9, trees=(), front=-5, tall=0.8, mountain=False, gmat=gm, half=18, lush=True)
        c, me = cycad((-1.3, 0.1, 0), 0.95, 2, None, h=1.5)
        for x, y, s, sd in ((-3.5, 2.4, 1.1, 3), (-5.6, 5.0, 1.3, 5), (6.3, 7.5, 1.5, 6), (-9.5, 11, 1.6, 7), (11.5, 13, 1.7, 8)):
            cycad((x, y, 0), s, sd, me=me)
        del c
        volcano((-34, 120, -2), 46, 32, N)
        rocks([(-2.5, 0.8, 0.34), (0.2, 1.5, 0.28), (-0.35, -1.0, 0.18)], 5)
        d = dino.build(bpy, "D1", (0, 0, 0), 0, 0.92)
        st = round(dinos + 2)
        V0, V1 = (12.6, 3.4), (4.15, 1.35)
        tot = math.hypot(V1[0] - V0[0], V1[1] - V0[1])
        go = lambda f: tot * ease(max(0, min(1, (f - k3 + 8) / (st - k3 + 8))), "out") if False else tot * math.sin(math.pi / 2 * max(0, min(1, (f - k3 + 14) / (st - k3 + 14))))   # noqa: E731
        fc = math.degrees(math.atan2(V1[0] - V0[0], -(V1[1] - V0[1])))
        dino.live(d, N, walk=go, yaw=lambda f: 0.12 * math.sin(f * 0.10) + 0.10 * ease((f - st + 10) / 20), down=lambda f: 0.06 + 0.72 * ease((f - st + 26) / 28))
        track(d, lambda f: dict(loc=(V0[0] + (V1[0] - V0[0]) * go(f) / tot, V0[1] + (V1[1] - V0[1]) * go(f) / tot, 0.05 * abs(math.sin(go(f) * 2.73))), rot=(0, 1.2 * math.sin(go(f) * 2.73), fc)))
        d2 = dino.build(bpy, "D2", (-17, 30, 0), 70, 0.95, ((0.42, 0.36, 0.52), (0.58, 0.50, 0.66)))
        dino.live(d2, N, walk=lambda f: 0.045 * f, ph=1.0)
        track(d2, lambda f: dict(loc=(-17 + 0.04 * (f - k3), 30, 0), rot=(0, 0, 80)))
        fly(k3, k4, [(k3, (-2.6, -3.4, 1.35), (-1.25, 0.2, 1.35), 30, 3.9, 6), (before + 24, (-1.5, -5.6, 1.35), (0.3, 1.0, 2.1), 28, 7.0, 8), (st, (-1.2, -6.9, 1.55), (1.2, 1.0, 2.5), 27, 8.2, 9), (k4, (-1.7, -5.4, 1.75), (0.2, 0.8, 2.15), 28, 6.6, 8)], smooth=6, seed=4, shakes=tuple((f, 0.035, 7) for f in range(k3 + 6, st, 12)))

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        pt = mat6("PotC", (0.78, 0.36, 0.20), 0.6, 0.3)
        sl = mat6("Soil7", (0.20, 0.13, 0.08), 0.95)
        out = []
        for x, c_, sd in ((-1.35, 3, 2), (1.35, 1, 6)):
            e = empty((x, 0, 0), "Pair")
            kit3.lathe([(0.001, 0), (0.42, 0), (0.56, 0.52), (0.64, 0.52), (0.64, 0.66), (0.56, 0.66), (0.54, 0.58), (0.001, 0.58)], (0, 0, 0), pt, (0, 0, 0), e, 56)
            cyl(0.545, 0.02, (0, 0, 0.585), sl, parent=e, n=40)
            cycad((0, 0, 0.55), 0.80, sd, e, h=1.15, cones=c_)
            out.append(e)
        ms = sexsign("m", (-1.35, -0.72, 0.02), 0.52)
        fs_ = sexsign("f", (1.35, -0.72, 0.02), 0.52)
        popin(ms, round(come + 18))
        popin(fs_, round(fem - 2))
        bow = empty((1.35, -0.30, 1.52), "Bow")
        pk = mat6("SexF", (0.93, 0.22, 0.48), 0.35, 0.5, coat=0.4)
        for sg in (-1, 1):
            o = sphere(0.13, (sg * 0.14, 0, 0), pk, bow, 24, 1.15, 0.42, 0.78)
            o.rotation_euler = (0, math.radians(-18 * sg), 0)
        sphere(0.06, (0, -0.03, 0), pk, bow, 18)
        gone = round(this + 8)
        for o in (out[1], fs_, bow):
            popout(o, gone, 8)
        dust((1.35, 0, 0.4), gone + 4, 16, 0.6, 0.20, 3)
        q = say("?", (1.35, 0, 0.05), 1.5, pk, depth=0.28)
        popin(q, gone + 7)
        sg_ = k5.sign5("SINGLE", (-0.35, -0.35, 0), -6, 0.95, 0.36, size=0.22, post=0.85)
        popin(sg_, round(this + 20))
        fly(k4, k5_, [(k4, (-0.7, -7.0, 2.1), (0, 0, 1.30), 30, 7.0, 7), (this, (0.3, -6.3, 1.95), (0.0, 0, 1.25), 30, 6.3, 7), (k5_, (-0.5, -5.2, 1.75), (-0.45, 0, 1.25), 30, 5.2, 6)], smooth=5, seed=5)

    @x6.part(k5_, None)
    def _():                                                                    # noqa: F811
        e = empty((0, 0, 0), "P")
        kit3.lathe([(0.001, 0), (0.42, 0), (0.56, 0.52), (0.64, 0.52), (0.64, 0.66), (0.56, 0.66), (0.54, 0.58), (0.001, 0.58)], (0, 0, 0), mat6("PotC", (0.78, 0.36, 0.20), 0.6, 0.3), (0, 0, 0), e, 56)
        cyl(0.545, 0.02, (0, 0, 0.585), mat6("Soil7", (0.20, 0.13, 0.08), 0.95), parent=e, n=40)
        cycad((0, 0, 0.55), 0.80, 2, e, h=1.15, cones=3)
        sg_ = k5.sign5("WANTED", (-1.85, -0.25, 0), 8, 1.15, 0.95, size=0.20, post=0.75, dy=0.25)
        del sg_
        sexsign("f", (-1.85, -0.36, 0.88), 0.30)
        who = [(pr4.hero(), -38, 1.15), (pr4.ranger("Rg"), 62, 1.3), (pr4.lady("Ld", (0.20, 0.46, 0.62), (0.16, 0.18, 0.24), (0.42, 0.26, 0.12), "bob", "jacket", 0.1), 118, 1.3), (pr4.guy("G4", "suit", dict(nose=0.6, cheeks=0.5), top=("short", (0.80, 0.28, 0.20)), pants=(0.24, 0.28, 0.38), skin="dark", hair=(0.05, 0.04, 0.035), hair_style="short", fingers=0.5), -98, 1.3), (pr4.guy("G5", "suit", dict(jaw=0.4), top=("short", (0.30, 0.62, 0.36)), pants=(0.30, 0.26, 0.20), skin="tan", hair=(0.25, 0.16, 0.09), hair_style="fluffy", fingers=0.5), 20, 1.25)]
        from p6 import runner
        t0 = k5_ - 2
        for i, (p, a, r) in enumerate(who):
            if a == -38:
                k5.hat(p, "straw", (0.86, 0.76, 0.54), (0.30, 0.18, 0.10)) if False else None
            dr = Vector((math.sin(math.radians(a)), -math.cos(math.radians(a)), 0))
            v = 0.112
            at = (lambda f, dr=dr, r=r, v=v: tuple(dr * (r + v * max(0, f - t0))))
            runner(p, N, at, a, 0.2 * i, lambda f, at=at, dr=dr: (tuple(Vector(at(f)) + dr * 4 + Vector((1.2 * math.sin(f * 0.15), 0, 1.5))), 0.6))
            dust((dr.x * r, dr.y * r, 0), t0 + 3, 7, 0.4, 0.12, 20 + i)
        fly(k5_, N + 1, [(k5_, (2.2, -6.0, 2.6), (-0.1, 0, 1.0), 30, 6.3, 8), (went + 8, (0.9, -9.6, 5.6), (-0.2, 0, 0.7), 29, 10.5, 9), (N, (0.2, -13.2, 9.6), (-0.1, 0, 0.3), 29, 16, 11)], smooth=6, seed=6)


@scene("e5")
def e5(N):
    from q7 import DAY6, bracket6, clone, copier6, cross6, drone6, face7, forest, mood, woodletters
    setup(N, bounces=(5, 2, 2, 5, 16))
    bright(sun=(50, 0, -38), energy=2.8)
    foot, dr, ai, no, today, hund, gard, every, clo, so, new, him, way, name, w1, john, med, w2, rem = T("On foot."), T("With drones."), T("With artificial"), T("Nothing."), T("Today,"), T("hundreds"), T("in gardens"), T("and every single"), T("a clone of him."), T("So whenever"), T("somebody new,"), T("it's himself."), T("By the way,"), T("name was"), T("Wood."), T("John"), T("Medley"), T("Wood.", k=1), T("Remember")
    k0, k1, k2, k3, k4, k5_ = (round(f - 4) for f in (dr, no, today, every, so, way))
    gm = grassmat("GrassL", (0.20, 0.38, 0.12), (0.46, 0.62, 0.24))
    lg = dict(DAY6, amb=1.0, sun=3.3, ambc=(0.96, 1.0, 0.92))
    mood([(0, lg), (k1 - 1, lg), (k1, dict(DAY6, sun=2.8))])

    @x6.part(None, k0)
    def _():
        V_ = 0.072
        X = lambda f: -6.0 + V_ * f                                            # noqa: E731
        sw = (30, 58)
        tx = [X(f) + 0.07 for f in sw]
        savanna((0, 0, 0), 60, 3600, clear=tuple((x, 0.0, 0.75) for x in np.arange(-7, 4, 0.9)), seed=7, trees=(), front=-3.2, tall=0.85, mountain=False, gmat=gm, half=20, lush=True)
        g = random.Random(8)
        P = [(g.uniform(-15, 13), g.uniform(4.4, 22), g.uniform(1.1, 1.6)) for _ in range(34)] + [(-8.2, 3.1, 1.1), (-5.9, 3.5, 1.2), (-3.6, 3.0, 1.05), (-0.9, 3.4, 1.2), (1.5, 3.1, 1.1), (3.6, 3.6, 1.2)]
        forest(P, 3, 2)
        bk = kit3.noise_mat("BigB", (0.24, 0.16, 0.10), (0.42, 0.30, 0.20), 5, 0.95, 0.1, 1.0, 14, dist=0.06)
        for x in tx:                                                           # thick trunks in front: behind them one seeker turns into the next
            kit3.lathe([(0.62, 0.0), (0.50, 0.18), (0.44, 0.6), (0.42, 2.0), (0.42, 6.0)], (x, -1.25, 0), bk, (0, 0, 0), None, 40)
        who = [pr4.guy("Wood", "suit", dict(nose=0.8, jaw=0.2, cheeks=0.2, chin=0.4, long=0.3, brow=0.3), top=("jacket", (0.50, 0.40, 0.26)), pants=(0.36, 0.30, 0.22), hair=(0.38, 0.27, 0.17), hair_style="short", beard="full", skin="light", fingers=0.45), pr4.ranger("Ex"), pr4.hero()]
        k5.hat(who[0], "straw", (0.86, 0.76, 0.54), (0.30, 0.18, 0.10))
        k5.hat(who[1], "fedora", (0.62, 0.52, 0.34), (0.26, 0.18, 0.10))
        st = ((0.30, 0.34, 1.02), 1.0, (-0.1, 0.9, 0.2), (-1.0, 0.0, 0.2))
        for p, a, b, r in ((who[0], None, sw[0], st), (who[1], sw[0], sw[1], "down"), (who[2], sw[1], None, "down")):
            perform(p, N, [(0, "104_19", 1.0, 1.62, 90)], lambda f: (X(f), 0, 0.02), lambda f: ((X(f) + 3, -1.5 + 2.5 * math.sin(f * 0.11), 1.5), 0.6), R=[(0, r)] if r != "down" else "down")
            hideP(p, a, b)
        rf = k5.hand("R", lambda f: (X(f), 0), 90, [(0, st)], 0.02)
        sk = empty((0, 0, 0), "Stick")
        cyl(0.016, 1.15, (0, 0, -0.45), kit3.noise_mat("StkW", (0.36, 0.22, 0.12), (0.52, 0.34, 0.20), 6, 0.6), parent=sk, n=12)
        track(sk, lambda f: dict(loc=tuple(Vector(rf(f)[0]) + Vector((0.02, -0.05, 0.03))), rot=(0, 10 * math.sin(f * 0.27), 0)))
        hide(sk, None, sw[0])
        for s_, x, a in (("1895", X(13), 0), ("1960", X(44) + 0.1, sw[0] - 3), ("TODAY", X(76) + 0.2, sw[1] - 3)):
            o = say(s_, (x, 1.25, 2.22), 0.60, goldm(), depth=0.16)
            if a:
                popin(o, a)
            if s_ != "TODAY":
                popout(o, sw[0] - 1 if a == 0 else sw[1] - 1, 5)
        fly(1, k0, [
            (1, (X(1) + 0.75, -5.2, 1.65), (X(1) + 0.55, 0.3, 1.18), 30, 5.3, 6),
            (30, (X(30) + 0.35, -5.0, 1.60), (X(30) + 0.30, 0.3, 1.16), 30, 5.1, 6),
            (58, (X(58) + 0.35, -5.0, 1.55), (X(58) + 0.30, 0.3, 1.14), 30, 5.1, 6),
            (foot - 8, (X(foot - 8) + 0.5, -4.2, 1.35), (X(foot - 8) + 0.30, 0.2, 1.05), 30, 4.4, 6),
            (foot + 5, (X(foot + 5) + 0.95, -1.75, 0.36), (X(foot + 5) + 0.10, 0.0, 0.28), 30, 2.0, 4.5),
            (k0, (X(k0) + 1.10, -1.55, 0.32), (X(k0) + 0.12, 0.0, 0.26), 30, 1.9, 4.5),
        ], smooth=4, seed=1)

    @x6.part(k0, k1)
    def _():                                                                    # noqa: F811
        cyl(160, 0.03, (0, 40, 0.017), kit3.noise_mat("SavGTrue", (0.34, 0.44, 0.16), (0.52, 0.60, 0.26), 0.35, 0.95, 0.1, 0.5, 9, dist=0.04), n=96)
        g = random.Random(11)
        P = []
        t = 0
        while len(P) < 130 and t < 9000:
            t += 1
            x, y = g.uniform(-17, 17), g.uniform(-3, 40)
            if all((x - a) ** 2 + (y - b) ** 2 > 2.35 ** 2 for a, b, _ in P):
                P.append((x, y, g.uniform(0.95, 1.35)))
        forest(P, 3, 2)
        d = drone6(N, s=1.35)
        a0 = k0 - 10
        track(d, lambda f: (lambda u: dict(loc=(5.2 - 6.4 * u + 0.15 * math.sin(f * 0.2), 2.2 + 4.2 * u, 7.5 + 0.6 * math.sin(3.0 * u) + 0.08 * math.sin(f * 0.33)), rot=(-14 * math.sin(min(1, u * 1.3) * math.pi), -16 * math.cos(u * 2.4), 35 - 60 * u)))(ease((f - a0) / 62, "out")))
        # the search: a sheet of light runs over the trees, every tree gets a frame and a no
        s0, s1 = round(ai - 2), round(no - 8)
        sh = mesh("Scan", [(-20, 0, 0), (20, 0, 0), (20, 0, 5.6), (-20, 0, 5.6)], [(0, 1, 2, 3)], glass6("ScanG", (0.35, 1.0, 0.55), (0.35, 1.0, 0.55), 0.6, 0.1), smooth=False)
        ln = box((40, 0.10, 0.10), (0, 0, 5.6), x6.emit6("BrkG", (0.25, 1.0, 0.45), 1.6), 0)
        yy = lambda f: -3 + 34 * max(0, (f - s0) / (s1 - s0)) ** 1.15          # noqa: E731
        for o in (sh, ln):
            track(o, lambda f, o=o: dict(loc=(0, yy(f), 0 if o is sh else 5.6)))
            hide(o, s0, s1)
            o.visible_shadow = False
        cam = Vector((0.4, -8.5, 17.0))
        red = x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5)
        for x, y, s in P:
            if y > 27 or abs(x) > 12 + 0.25 * y:
                continue
            f = round(s0 + (s1 - s0) * max(0, (y + 3) / 34) ** (1 / 1.15))
            p = Vector((x, y, 3.3 * s + 1.5 * s))
            v = p - cam
            pit = math.degrees(math.atan2(-v.z, math.hypot(v.x, v.y)))
            ya = -math.degrees(math.atan2(v.x, v.y))
            b = bracket6(tuple(p), 1.05 * s, (-pit, 0, ya))
            popin(b, f, dur=6)
            hide_ = f + 9
            for o in b.children:
                hide(o, f, hide_)
            c = cross6(tuple(p), 0.62 * s, (-pit, 0, ya), red)
            popin(c, hide_ - 2, dur=6)
        fly(k0, k1, [
            (k0, (3.6, -4.6, 9.2), (3.4, 4.5, 6.6), 30, 8.5, 8),
            (dr + 16, (1.6, -5.6, 10.0), (0.6, 5.6, 6.2), 30, 11, 9),
            (ai + 12, (0.6, -7.6, 14.5), (0.0, 7.0, 3.4), 29, 18, 12),
            (k1, (0.4, -9.6, 19.0), (0.0, 10.5, 2.4), 29, 25, 14),
        ], smooth=6, seed=2)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        h = pr4.hero()
        eye = ((0.085, 0.17, 1.62), 1.0, (-0.45, 0.15, 0.85), (-0.5, -0.8, 0.0))
        fc = lambda f: 22 * math.sin((f - k1) * 0.16)                          # noqa: E731
        R = [(k1, eye), (k1 + 20, eye), (k1 + 32, "low")]
        perform(h, N, [(k1, "77_02", 4.0, 1, 0)], (-0.5, 0, 0), lambda f: ((-0.5 + 5 * math.sin((f - k1) * 0.15), -5, 1.6), 0.9) if f < k1 + 20 else ((-0.3, -5, 1.4), 0.8), R=R, L=R)
        bn = empty((0, 0, 0), "Bino")
        dk = mat6("DrnD", (0.10, 0.11, 0.13), 0.4, 0.5)
        for sx in (-1, 1):
            cyl(0.034, 0.13, (sx * 0.040, 0, 0), dk, (90, 0, 0), bn, 24, r2=0.026)
            cyl(0.030, 0.004, (sx * 0.040, -0.067, 0), mat6("BnG", (0.30, 0.45, 0.75), 0.05, 0.8, coat=1.0), (90, 0, 0), bn, 24)
        box((0.05, 0.05, 0.02), (0, 0.01, 0.01), dk, 0.004, parent=bn)

        def bp(f):
            a = math.radians(math.degrees(math.atan2(5 * math.sin((f - k1) * 0.15), 5)) * 0.8)
            u = ease((f - k1 - 20) / 12)
            return dict(loc=(-0.5 + 0.215 * math.sin(a), -0.215 * math.cos(a) - 0.1 * u, 1.655 - 0.62 * u), rot=(8 - 60 * u, 0, math.degrees(a)))
        track(bn, bp)
        del fc
        tb = tumble(0.34, 4)
        bouncer(tb, 3.6, -3.4, -0.75, 0.34, k1 + 2, k2 + 8, N, 0.35, 4)
        n = number("0", (0.95, 0.35, 0), 1.45, ink(), 0.35)
        popin(n, k1 + 5)
        fly(k1, k2, [(k1, (0.5, -5.9, 1.5), (0.25, 0, 1.02), 30, 5.8, 7), (k2, (0.1, -4.9, 1.45), (0.20, 0, 1.02), 30, 4.9, 6)], smooth=4, seed=3)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        R_ = 2.3
        e = pr5.earth((0, 0, 2.75), R_, clouds=False)
        c, me = cycad((0, 0, -40), 1.0, 2, None, h=1.0, leaves=18, cones=3, L_=1.3)
        del c
        S_ = [(51.5, -0.3), (48.8, 2.3), (40.8, 14.2), (53.4, -6.3), (38.7, -9.1), (-29.8, 31.0), (-34.0, 18.5), (-25.7, 28.2), (28.0, -16.5), (59.3, 18.0), (30.0, 31.2), (-1.3, 36.8), (32.0, 34.9), (45.5, 9.2), (55.9, -3.2), (40.7, -73.9), (25.7, -80.3), (39.9, -75.7), (34.1, -118.1), (-33.9, 151.2), (-27.5, 153.0), (1.3, 103.8), (35.7, 139.7), (-22.9, -43.2), (-34.6, -58.4), (19.4, -99.1), (13.0, 77.6), (22.5, 88.3), (36.8, 10.2), (14.7, -17.4), (6.5, 3.4), (-18.9, 47.5), (41.0, 29.0), (37.9, 23.7), (-8.8, 13.2)]
        g = random.Random(3)
        vis_first = sorted(range(len(S_)), key=lambda i: (abs(S_[i][1] - 15) > 60, g.random()))
        for j, i in enumerate(vis_first):
            la, lo = (math.radians(a) for a in S_[i])
            v = Vector((math.cos(la) * math.sin(lo), -math.cos(la) * math.cos(lo), math.sin(la)))
            o, _m = cycad((0, 0, 0), 0.17 * g.uniform(0.85, 1.15), i, e, me=me)
            o.location = v * (R_ - 0.005)
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = v.to_track_quat("Z", "Y")
            popin(o, round(hund - 8 + j * 1.25), dur=8)
        x6.curves(e, "rotation_euler", [k2 - 2, k3 + 2], [(math.radians(16), 0, math.radians(18)), (math.radians(16), 0, math.radians(-34))])
        h = pr4.hero()
        perform(h, N, [(k2, "77_02", 6.0, 1, 18)], (-3.35, -0.5, 0), lambda f: ((0, 0, 2.9), 0.85), L=[(k2, "down"), (round(hund) - 4, "down"), (round(hund) + 10, "present")])
        fly(k2, k3, [(k2, (-1.9, -6.6, 2.3), (-1.35, 0, 2.2), 30, 6.0, 7), (hund + 10, (-0.5, -8.0, 2.9), (-0.55, 0, 2.55), 30, 7.0, 8), (k3, (0.6, -7.2, 3.2), (-0.2, 0, 2.75), 31, 5.9, 8)], smooth=5, seed=4)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        fl = [k3 + 8, k3 + 26, k3 + 42, k3 + 56, k3 + 68, k3 + 79]
        copier6((-2.1, 0, 0), N, fl, s=1.0)
        pot = mat6("PotC", (0.78, 0.36, 0.20), 0.6, 0.3)
        from p6 import belt6
        belt6(-1.10, 9.0, 0, 0.72, 0.95, N, v=0.060)

        def plant(seed=2, me=[None]):
            e = empty((0, 0, 0), "Cln")
            kit3.lathe([(0.001, 0), (0.17, 0), (0.24, 0.24), (0.275, 0.24), (0.275, 0.31), (0.24, 0.31), (0.23, 0.28), (0.001, 0.28)], (0, 0, 0), pot, (0, 0, 0), e, 40)
            c, me[0] = cycad((0, 0, 0.26), 0.42, 2, e, h=0.72, cones=3, leaves=26, me=me[0])
            c.rotation_euler.z = 2.6
            return e
        a = plant()
        a.location = (-2.1, 0.02, 1.225)
        face7(a, -0.125, 0.455, 0.72, N, lambda f: (0.9 * math.sin(f * 0.07), -0.1), 1, tie=None)
        v = 0.060
        for i, f in enumerate(fl):
            b = plant()
            s = f + 12
            face7(b, -0.125, 0.455, 0.72, N, lambda f: (0.9 * math.sin(f * 0.07), -0.1), 1, tie=None)
            track(b, lambda t, s=s: dict(loc=(-1.45 + v * max(0, t - s) * (1 if t > s else 0) + 0.0, 0, 0.72 + 0.03 * math.exp(-max(0, t - s - 10) / 3.0) * abs(math.sin((t - s) * 0.6))), scale=0.72 + 0.28 * ease((t - s - 6) / 9)))
            hide(b, s + 1)
        box((0.10, 1.10, 1.10), (-1.165, 0, 1.02), mat6("CpG", (0.52, 0.58, 0.66), 0.45, 0.4), 0.02)
        for i in range(7):                                                     # rubber strips at the exit
            o = box((0.02, 0.145, 0.66), (-1.10, -0.47 + 0.157 * i, 1.10), mat6("CpD", (0.13, 0.14, 0.17), 0.5), 0.004)
            o.location.z = 1.43
            o.data.transform(__import__("mathutils").Matrix.Translation((0, 0, -0.33)))
            fs = list(range(k3 - 1, k4 + 2))
            x6.curves(o, "rotation_euler", fs, [(0, -max([0.0] + [0.9 * math.exp(-((t - f - 20) / 4.5) ** 2) for f in fl]) * (0.8 + 0.2 * math.sin(i * 2)), 0) for t in fs])
        h = pr4.hero()
        pr_ = ((0.10, 0.42, 1.16), 1.0, (-0.1, 0.9, -0.2), (0, 0, -1))
        perform(h, N, [(k3, "77_02", 2.0, 1, 148)], (-1.05, -1.25, 0), lambda f: ((-1.5 + 0.03 * max(0, f - k3), 0.2, 1.15), 0.9), R="hips", L=[(k3, pr_)])
        fly(k3, k4, [(k3, (-3.1, -4.3, 2.2), (-1.95, 0, 1.20), 30, 4.5, 6), (k3 + 30, (-0.9, -4.9, 2.1), (-0.9, 0, 1.10), 30, 5.0, 7), (k4, (3.0, -4.9, 2.3), (0.9, 0, 1.00), 29, 5.3, 8)], smooth=6, seed=5)

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        k5.table5((0, 0, 0), 0.62, 0.78)
        k5.candle5((0, 0.10, 0.78), 0.20, power=4)
        for i, (x, y) in enumerate(((-0.28, -0.1), (0.28, -0.1))):
            kit3.lathe([(0.055, 0), (0.05, 0.006), (0.008, 0.012), (0.007, 0.10), (0.045, 0.14), (0.058, 0.20), (0.052, 0.255), (0.048, 0.255), (0.053, 0.20), (0.04, 0.145), (0.001, 0.13)], (x, y, 0.78), glass6("WineG", (0.97, 0.985, 1.0), (0.72, 0.84, 0.94), 1.6, 0.6), (0, 0, 0), None, 28)
            cyl(0.046, 0.055, (x, y, 0.945), mat6("WineR", (0.55, 0.03, 0.09), 0.1, 0.6, coat=0.5), n=24, r2=0.053)
        pot = mat6("PotC", (0.78, 0.36, 0.20), 0.6, 0.3)
        me = [None]

        def date(x, sg, tie, lk, seed):
            k5.chair5((x, 0, 0), 90 * sg, col=(0.45, 0.10, 0.12))
            e = empty((x, 0, 0.47), "Date")
            kit3.lathe([(0.001, 0), (0.20, 0), (0.27, 0.27), (0.305, 0.27), (0.305, 0.35), (0.27, 0.35), (0.26, 0.31), (0.001, 0.31)], (0, 0, 0), pot, (0, 0, 0), e, 40)
            c, me[0] = cycad((0, 0, 0.29), 0.56, 2, e, h=1.05, cones=3, leaves=28, me=me[0])
            f = empty((0, 0, 0), "Turn", e)
            f.rotation_euler.z = math.radians(38 * sg)
            face7(f, -0.165, 0.74, 0.95, N, lk, seed, tie)
            return e
        mn = round(him - 4)                                                    # the menu in front of the newcomer goes down
        lo = lambda f: ease((f - mn) / 10)                                     # noqa: E731
        A = date(-1.02, 1, (0.88, 0.10, 0.14), lambda f: (0.9, -0.1 + 0.5 * lo(f)) if f < mn + 16 or f > mn + 26 else (0.0, 0.0), 1)
        B = date(1.02, -1, (0.88, 0.10, 0.14), lambda f: (-0.9, 0.1) if f < mn + 16 or f > mn + 26 else (0.0, 0.0), 2)
        key(A, "location", [(mn + 5, (-1.02, 0, 0.47), "QUAD_OUT"), (mn + 9, (-1.10, 0, 0.66), "QUAD_IN"), (mn + 13, (-1.10, 0, 0.47))])
        key(B, "location", [(mn + 5, (1.02, 0, 0.47), "QUAD_OUT"), (mn + 9, (1.10, 0, 0.66), "QUAD_IN"), (mn + 13, (1.10, 0, 0.47))])
        m = empty((0, 0, 0), "Menu")
        cv = mat6("MenuC", (0.10, 0.22, 0.36), 0.5, 0.3)
        for sg in (-1, 1):
            b = box((0.30, 0.02, 0.56), (sg * 0.148, 0.02, 0), cv, 0.006, (0, 0, 12 * sg), m)
            del b
        say("MENU", (0, -0.012, 0.02), 0.13, goldm(), depth=0.01, parent=m)
        track(m, lambda f: dict(loc=(0.72 - 0.02 * lo(f), -0.34, 1.24 - 0.62 * lo(f)), rot=(-6 - 70 * lo(f), 0, -38)))
        for i, f in enumerate((round(so + 22), round(so + 34), round(so + 46))):
            o = heart6((-0.55 + 0.25 * i, -0.2, 0), 0.13 + 0.03 * i)
            o.rotation_euler.x = math.radians(90)
            popin(o, f)
            key(o, "location", [(f, (-0.60 + 0.30 * i, -0.2, 1.75), "SINE_OUT"), (mn + 2, (-0.45 + 0.32 * i, -0.2, 2.30 + 0.10 * (i % 2)), "QUAD_IN"), (mn + 14, (-0.45 + 0.32 * i, -0.2, 0.2))])
            hide(o, f, mn + 14)
        fly(k4, k5_, [(k4, (-1.5, -4.6, 1.95), (-0.35, 0, 1.25), 30, 4.8, 6), (new + 10, (-0.3, -4.2, 1.75), (0.0, 0, 1.30), 30, 4.3, 6), (mn + 4, (0.2, -3.9, 1.65), (0.02, 0, 1.30), 30, 4.0, 6), (k5_, (0.0, -3.5, 1.60), (0.0, 0, 1.30), 30, 3.6, 6)], smooth=5, seed=6)

    @x6.part(k5_, None)
    def _():                                                                    # noqa: F811
        w = pr4.guy("Wood", "suit", dict(nose=0.8, jaw=0.2, cheeks=0.2, chin=0.4, long=0.3, brow=0.3), top=("jacket", (0.50, 0.40, 0.26)), pants=(0.36, 0.30, 0.22), hair=(0.38, 0.27, 0.17), hair_style="short", beard="full", skin="light", fingers=0.45)
        k5.hat(w, "straw", (0.86, 0.76, 0.54), (0.30, 0.18, 0.10))
        px = -2.0
        R = [(k5_, "down"), (round(rem) - 2, "down"), (round(rem) + 10, "pointup")]
        L = [(k5_, "hips"), (round(w1) - 8, "hips"), (round(w1) + 6, "present"), (round(rem), "present"), (round(rem) + 12, "hips")]
        perform(w, N, [(k5_, "77_02", 7.0, 1, 12)], (px, -0.35, 0), lambda f: ((0.5, -6, 1.6), 0.8) if f < w1 - 8 else ((1.4, 0, 1.6), 0.7) if f < w2 + 8 else ((0.4, -6, 1.6), 0.9), R=R, L=L)
        cy, _m = cycad((px - 1.25, 0.75, 0), 0.92, 2, None, h=1.45)
        B_ = woodletters("WOOD", (0.95, 0.15, 0.0), 1.30)
        t = tuple(B_.location)
        f1 = round(w1)
        key(B_, "location", [(f1 - 7, (t[0], t[1], t[2] + 5), "QUAD_IN"), (f1, t, "SINE_OUT"), (f1 + 3, (t[0], t[1], t[2] + 0.10), "SINE_IN"), (f1 + 6, t)])
        hide(B_, f1 - 7)
        dust((0.95, 0.0, 0), f1, 22, 1.5, 0.24, 4)
        for s_, x, f in (("JOHN", 0.05, john), ("MEDLEY", 1.65, med)):
            o = woodletters(s_, (x, 0.15, 1.52), 0.42)
            f = round(f)
            q = tuple(o.location)
            key(o, "location", [(f - 6, (q[0], q[1], q[2] + 3.4), "QUAD_IN"), (f, q, "SINE_OUT"), (f + 3, (q[0], q[1], q[2] + 0.05), "SINE_IN"), (f + 6, q)])
            hide(o, f - 6)
        r = round(w2)
        s0 = tuple(B_.scale)
        key(B_, "scale", [(r - 1, s0, "SINE_OUT"), (r + 4, tuple(v * 1.07 for v in s0), "SINE_IN_OUT"), (r + 11, s0)])
        fly(k5_, N + 1, [
            (k5_, (-2.6, -3.4, 1.75), (-2.1, 0, 1.35), 31, 3.3, 5),
            (name + 4, (-1.5, -4.6, 1.75), (-1.2, 0, 1.15), 30, 4.5, 6),
            (w1 + 8, (-0.1, -5.9, 1.65), (-0.35, 0, 1.08), 29, 6.0, 8),
            (w2 + 6, (0.3, -5.9, 1.70), (-0.20, 0, 1.12), 29, 6.0, 8),
            (rem + 10, (0.5, -5.2, 1.50), (0.15, 0, 1.00), 30, 5.3, 7),
            (N, (1.15, -4.0, 1.10), (0.95, 0, 0.82), 31, 4.1, 6),
        ], smooth=5, seed=7, shakes=((f1, 0.07, 11), (round(john), 0.03, 7), (round(med), 0.03, 7)))
