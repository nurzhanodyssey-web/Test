"""Scenes h1, h2, h4, h5, h6: the cloth comes off. It is wood"""
import k5
import p6
import pr2
import s3
import x6
from c_space import inst8
from c_zero import grassg
from x6 import *  # noqa: F401,F403
from x6 import T, bright, curves, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q10 import *  # noqa: F401,F403
from q10 import alien10, bin10, campfire10, chair10, cursor10, icebar, joined, log10, pencil10, pull10, ring10, ropes10, screen10, splinter10, spotcone, subscribe10, table10, toothpick, ufo10, vitrine10  # noqa: F401
from q9 import (DARK6, DAY6, SPACE6, Vector, arc6, box, bpy, clone, cross6, cuts, cyl, dust, face7, forest, goldm, ground8, glowdisc, kit3, letters, link, mat6, mesh, mood,  # noqa: F401
                np, path, perform, planet8, pr, random, s1, say, sparks8, specks8, sphere, stairs, torus, tube)
from q7 import EVE6, door6, woodletters
from q6 import heart6, phone6

STAGE6 = dict(hor=(0.20, 0.23, 0.32), top=(0.10, 0.12, 0.20), amb=0.15, ambc=(0.75, 0.82, 1.0), sun=0.18, sunc=(0.85, 0.90, 1.0))
NIGHT10 = dict(hor=(0.16, 0.20, 0.36), top=(0.04, 0.06, 0.16), amb=0.26, ambc=(0.60, 0.72, 1.0), sun=0.55, sunc=(0.70, 0.80, 1.0))
ALIEN6 = dict(hor=(0.98, 0.70, 0.72), top=(0.42, 0.34, 0.78), amb=0.72, ambc=(0.92, 0.84, 1.0), sun=2.8, sunc=(1.0, 0.90, 0.84))
X4, H4 = s3.X(4), s3.H[4]
GS10, HR = 2.4, 90


def lights10(at, f0, f1, N, e=900):
    """three stage lights with visible beams on one place, from f0 to f1"""
    for i, (x, y, c) in enumerate(((-4.2, -2.2, (1.0, 0.90, 0.70)), (4.0, -2.6, (1.0, 0.94, 0.82)), (0.4, 3.6, (0.85, 0.90, 1.0)))):
        p = (at[0] + x, at[1] + y, at[2] + 6.5)
        b = spotcone(p, (at[0], at[1], at[2] + 0.02), 0.72, c, 0.028)
        li = kit3.light("SPOT", p, 0, 0.15, c, at, 24)
        li.visible_camera = False
        f = f0 + 7 * i
        hide(b, f, f1)
        key(li.data, "energy", [(f - 1, 0, "CONSTANT"), (f, e), (f1 - 1, e, "CONSTANT"), (f1, 0)])


@scene("h1")
def h1(N):
    setup(N, bounces=(6, 2, 3, 6, 18))
    fl = bright(sun=(48, 0, -30), energy=2.6)
    here, rar, earth_, it_, wood = T("So, here"), T("The rarest"), T("Earth."), T("It's a piece"), T("wood.")
    f0, f1 = round(earth_ + 4), round(earth_ + 26)
    cuts([(1, DAY6, True), (round(rar) - 12, STAGE6, False), (f1 + 14, DAY6, True)], fl)      # lights off, three stage lights; lights on
    stairs(N, things=(2,), cloth=True, lit={0: -30, 1: -30, 2: -30, 3: -30})
    at = (X4, -0.25, H4)
    lg = log10(0.40, 1.02, at, None, 2)
    lg.rotation_euler.z = math.radians(-14)
    hide(lg, f0 + 4)
    pull10(f0, f1, N, 3.4, 1.2)
    lights10(at, round(rar) - 6, f1 + 14, N, 1500)
    P = pr4.hero()
    ha = (X4 - 1.28, -0.95, H4)
    perform(P, N, [(0, "77_02", 4.0, 1, 36), (f1 + 4, "77_02", 6.0, 1, 40)], ha,
            lambda f: ((X4 - 0.6, -7, H4 + 1.6), 0.85) if f < rar - 4 else ((X4, -0.25, H4 + (1.1 if f < f0 else 2.6 if f < f1 else 0.7)), 0.95) if f < it_ - 6 else ((X4 - 0.7, -7, H4 + 1.4), 0.9),
            L=[(1, "down"), (here + 2, "present"), (f1, "present"), (f1 + 10, "down"), (it_ + 2, "down"), (wood - 4, "shrug")], R=[(1, "down"), (it_ + 2, "down"), (wood - 4, "shrug")])
    fly(1, N + 1, [
        (1, (X4 - 3.3, -7.4, H4 + 2.0), (X4 - 0.7, -0.4, H4 + 0.85), 30, 7.0, 7),
        (rar, (X4 - 0.6, -5.6, H4 + 0.9), (X4 - 0.25, -0.3, H4 + 0.95), 30, 5.3, 6),
        (f0, (X4 + 0.5, -4.9, H4 + 0.7), (X4 - 0.15, -0.3, H4 + 0.95), 30, 4.7, 6),
        (f1, (X4 + 0.5, -5.2, H4 + 1.0), (X4 - 0.2, -0.3, H4 + 1.05), 30, 5.0, 6),
        (it_ - 8, (X4 + 0.5, -4.1, H4 + 1.15), (X4 - 0.2, -0.3, H4 + 0.72), 31, 3.8, 6),
        (wood - 2, (X4 + 0.1, -3.9, H4 + 1.25), (X4 - 0.42, -0.35, H4 + 0.88), 31, 3.6, 5),
        (N, (X4 - 0.1, -3.7, H4 + 1.25), (X4 - 0.46, -0.35, H4 + 0.90), 31, 3.4, 5),
    ], smooth=5, seed=2, full=[(f0, f1 + 2)])


@scene("h2")
def h2(N):
    setup(N, bounces=(5, 2, 3, 5, 18))
    fl = bright(sun=(50, 0, -34), energy=2.8)
    yes, wood, three, so, cares, burn, make, ice, throw, stick, but, one, spl, any_, uni = (
        T("Yes."), T("Wood."), T("There are"), T("so nobody"), T("cares."), T("We burn"), T("We make"), T("We eat"), T("and throw"), T("stick."), T("But as far"), T("one single"), T("splinter"), T("anywhere"), T("universe."))
    k1, k2, k3, k4, k5_, k6 = (round(f - 4) for f in (three, so, burn, make, ice, but))
    PARK = dict(DAY6, hor=(0.78, 0.90, 1.0), top=(0.36, 0.62, 0.95))
    cuts([(1, DAY6, True), (k1, PARK, False), (k3, NIGHT10, False), (k4, DAY6, True), (k6, SPACE6, False)], fl)

    @x6.part(None, k1)
    def _():
        cyl(0.80, 0.34, (0.35, 0, 0), goldm("GoldStep", 0.34, 0.05), n=96, bevel=0.03, origin="b")
        lg = log10(0.36, 0.66, (0.35, 0, 0.34), None, 2)
        lg.rotation_euler.z = math.radians(-20)
        P = pr4.hero()
        up, dn = ((-0.02, 0.44, 1.22), 1.0, (0.1, 0.8, -0.35), (-0.9, 0, -0.3)), ((-0.02, 0.44, 1.10), 1.0, (0.1, 0.7, -0.7), (-0.9, 0, -0.3))
        kn = [round(wood) - 1, round(wood) + 5, round(wood) + 11]
        R = [(1, "down"), (wood - 8, "down"), (wood - 4, up)]
        for k in kn:
            R += [(k, dn), (k + 3, up)]
        perform(P, N, [(0, "77_02", 4.0, 1, 52)], (-0.52, -0.16, 0), lambda f: ((-0.1, -5, 1.6), 0.9) if f < wood - 6 else ((0.35, 0, 0.95), 0.7) if f < wood + 14 else ((0.0, -5, 1.6), 0.9), R=R, L=[(1, "hips")], bl=3)
        fly(1, k1, [(1, (0.5, -3.4, 1.55), (-0.25, 0, 1.30), 32, 3.3, 5), (wood, (0.5, -3.1, 1.50), (-0.05, 0, 1.15), 32, 3.0, 5), (k1, (0.4, -2.9, 1.5), (-0.02, 0, 1.14), 32, 2.8, 5)], smooth=4, seed=1)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        # three trillion of them, as far as the eye goes
        RR = 190.0
        gz = lambda x, y: -(x * x + y * y) / (2 * RR) + 0.5 * math.sin(x * 0.11 + 1) * math.cos(y * 0.09)   # noqa: E731
        n = 130
        V = [(-110 + 220 * i / n, -30 + 230 * j / n, 0) for i in range(n + 1) for j in range(n + 1)]
        mesh("Wgr", [(x, y, gz(x, y)) for x, y, _ in V], [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], kit3.noise_mat("WdGr", (0.18, 0.36, 0.10), (0.36, 0.56, 0.18), 0.4, 0.95, 0.1))
        g = np.random.default_rng(4)
        pts = [(x + g.uniform(-0.7, 0.7), y + g.uniform(-0.7, 0.7)) for x in np.arange(-84, 84, 2.1) for y in np.arange(-16, 125, 2.1) if abs(x) < 16 + 0.72 * max(0, y + 8)]
        P = np.array([(x, y, gz(x, y) - 0.05) for x, y in pts])
        kd = g.integers(0, 4, len(P))
        cols = (((0.18, 0.38, 0.11), (0.44, 0.64, 0.22)), ((0.26, 0.46, 0.12), (0.58, 0.72, 0.26)), ((0.14, 0.34, 0.14), (0.34, 0.56, 0.24)))
        src = [joined(pr2.tree_round((0, 0, -60), 1.0, 3 + i, cols=c, leaves=2600, leaf=0.72), f"TrJ{i}") for i, c in enumerate(cols)] + [joined(pr.pine((0, 0, -60), 1.0, 3), "TrJ3")]
        h_ = [max(v.co.z for v in o.data.vertices) for o in src]
        for i, o in enumerate(src):
            ix = np.where(kd == i)[0]
            inst8(o, P[ix], g.uniform(2.3, 3.4, len(ix)) / h_[i] * (1.15 if i == 3 else 1.0), np.stack([np.zeros(len(ix)), np.zeros(len(ix)), g.uniform(0, 6.28, len(ix))], 1), f"Wood{i}")
        t = say("3,000,000,000,000", (0, 20, 5.2), 2.5, goldm(), depth=0.5)
        key(t, "location", [(round(T("trillion")) - 8, (0, 20, -4.0), "BACK_OUT"), (round(T("trillion")) + 10, (0, 20, 4.9))])
        for i, (x, y, z, s) in enumerate(((-26, 85, 17, 5), (18, 95, 22, 6), (48, 90, 15, 5), (-60, 90, 20, 6))):
            for j in range(6):
                sphere(s * (0.55 + 0.3 * math.sin(j * 2 + i)), (x + (j - 2.5) * s * 0.62, y, z + 0.3 * s * math.sin(j * 1.7 + i)), mat6("Cld8", (0.97, 0.98, 1.0), 0.95, 0.05), None, 24, 1.1, 1, 0.7)
        fly(k1, k2, [(k1, (-5, -12, 3.6), (-1, 14, 3.4), 29, 22, 10), (k2, (2.5, -1.5, 8.2), (0.2, 20, 4.4), 29, 24, 10)], smooth=6, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        # somebody with a phone, and a tree
        cyl(150, 0.03, (0, 40, -0.015), grassg(), n=96)
        hit = round(cares + 3)
        t = pr2.tree_round((1.05, 0.05, 0), 1.0, 5, cols=((0.26, 0.46, 0.12), (0.58, 0.72, 0.26)), leaves=6000, leaf=0.50)
        bpy.context.view_layer.update()
        h_ = max((o.matrix_world @ Vector(c)).z for o in t.children_recursive for c in o.bound_box)
        t.scale = (6.4 / h_,) * 3
        forest([(-3.6, 6, 1.1), (-1.0, 9, 1.2), (3.2, 7.5, 1.1), (5.5, 10, 1.3), (-6.5, 9, 1.2), (8, 7, 1.1)], seed=2)
        q = pr4.guy("Busy", "suit")
        sp = 0.0433
        wk = path([(k2 - 10, (1.05 - 0.44 - sp * (hit - k2 + 10), 0, 0)), (hit, (1.05 - 0.44, 0, 0)), (hit + 7, (1.05 - 0.72, 0, 0))])
        ph = ((0.10, 0.30, 1.28), 1.0, (-0.2, 0.5, 0.8), (-0.6, -0.7, 0.3))
        perform(q, N, [(k2 - 10, "104_19", 1.0, 1, 90), (hit + 1, "77_02", 4.0, 1, 90)], wk, lambda f: ((wk(f)[0] + 0.45, 0, 1.05), 0.95) if f < hit else ((wk(f)[0] + 1, 0, 2.4), 0.9), R=[(k2 - 10, ph), (hit, ph), (hit + 9, "head")], L=[(1, "down")], bl=4)
        rf = k5.hand("R", lambda f: wk(f)[:2], 90, [(k2 - 10, ph), (hit, ph), (hit + 9, "head")])
        pb = box((0.012, 0.078, 0.155), (0, 0, 0), mat6("PhB", (0.05, 0.05, 0.06), 0.25, 0.5), 0.008)
        box((0.004, 0.068, 0.140), (-0.007, 0, 0), x6.emit6("PhS", (0.72, 0.88, 1.0), 1.4), 0, parent=pb)
        fl_ = round(hit + 1)
        track(pb, lambda f: dict(loc=tuple(Vector(rf(min(f, fl_))[0]) + Vector((0.035, 0, 0.085)) + Vector((-0.012 * max(0, f - fl_), -0.008 * max(0, f - fl_), -min(1.30, 0.008 * max(0, f - fl_) ** 2)))), rot=(0, 18 + 14 * max(0, min(6, f - fl_)), 0)))
        fs = list(range(0, N + 3))
        b0 = q.ob.rotation_euler.copy() if q.ob.animation_data is None else None
        if b0 is not None:
            curves(q.ob, "rotation_euler", fs, [(0, -0.16 * max(0, 1 - abs(f - hit - 3) / 6) * (f > hit - 2), 0) for f in fs])
        for o in [c for c in t.children_recursive if c.type == "MESH"][:0]:
            del o
        curves(t, "rotation_euler", fs, [(0, 0.025 * math.exp(-(f - hit) / 7) * math.sin((f - hit) * 1.1) * (f >= hit), 0) for f in fs])
        lf = [leaf10((0, 0, 0), 0.15, None, (0, 0, 0), (0.46, 0.66, 0.20)) for _ in range(12)]
        g = random.Random(5)
        for o in lf:
            x, y, z, a, v = 1.0 + g.uniform(-1.1, 0.9), g.uniform(-0.9, 0.3), g.uniform(2.3, 3.0), g.uniform(0, 6), g.uniform(0.022, 0.036)
            track(o, lambda f, x=x, y=y, z=z, a=a, v=v: dict(loc=(x + 0.16 * math.sin(f * 0.16 + a), y, max(0.03, z - v * max(0, f - hit))), rot=(40 * math.sin(f * 0.2 + a), 40 * math.cos(f * 0.17 + a), f * 5)))
            hide(o, hit)
        fly(k2, k3, [(k2, (0.0, -4.9, 1.5), (0.1, 0, 1.25), 30, 4.9, 6), (hit, (0.55, -4.0, 1.5), (0.55, 0, 1.35), 30, 4.0, 6), (k3, (0.5, -3.8, 1.5), (0.55, 0, 1.38), 30, 3.8, 6)], smooth=4, seed=3, shakes=((hit, 0.05, 8),))

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        cyl(150, 0.03, (0, 40, -0.015), grassg(), n=96)
        campfire10((0, 0, 0), N, 1.0, 3, 260)
        forest([(-3.4, 4, 1.1), (0.4, 6, 1.2), (3.6, 4.6, 1.1), (6, 7, 1.3), (-7, 7, 1.2)], seed=4)
        P = pr4.hero()
        H = ((0.16, 0.44, 1.10), 1.0, (-0.1, 0.98, 0.1), (-0.95, 0, -0.2))
        perform(P, N, [(k3, "77_02", 4.0, 1, 78)], (-1.20, 0.10, 0), ((0.05, 0, 0.9), 0.85)[0], R=H, L=[(k3, "down")])
        rf = k5.hand("R", (-1.20, 0.10), 78, H)
        a = Vector(rf(k3)[0])
        b = Vector((-0.30, -0.10, 1.02))
        tube([tuple(a - (b - a).normalized() * 0.12), tuple(b)], 0.011, barkst(), None, 8)
        cyl(0.055, 0.10, tuple(b), mat6("Marsh", (0.98, 0.94, 0.88), 0.8), (0, 84, 0), n=28, bevel=0.02)
        fly(k3, k4, [(k3, (1.3, -3.9, 1.35), (-0.35, 0, 0.95), 30, 4.1, 5), (k4, (0.8, -3.3, 1.30), (-0.38, 0, 0.98), 30, 3.5, 5)], smooth=3, seed=4)

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        # one trunk, poof, a heap of toothpicks
        po = round(T("toothpicks") - 2)
        lg = log10(0.36, 1.05, (0, 0, 0), None, 6, True)
        fs = list(range(0, N + 3))
        curves(lg, "rotation_euler", fs, [(0, 0.05 * math.sin(f * 1.9) * max(0, min(1, (f - po + 10) / 9)), 0) for f in fs])
        hide(lg, None, po + 2)
        src = toothpick()

        def em(k, u, r):
            a, q = r.uniform(0, 6.28), 0.34 * r.random() ** 0.5
            return (q * math.cos(a), q * math.sin(a), r.uniform(0.1, 1.0)), (math.cos(a) * r.uniform(0.4, 2.4), math.sin(a) * r.uniform(0.4, 2.4), r.uniform(0.8, 3.8))
        x6.pour(src, 1500, 0.040, po, po + 3, em, N, seed=3, name="Tps", cache="h2picks", fric=0.7)
        dust((0, -0.1, 0.3), po, 18, 0.9, 0.34, 4)
        fly(k4, k5_, [(k4, (0.5, -4.0, 1.5), (0, 0, 0.55), 30, 3.9, 6), (po + 4, (0.3, -4.2, 1.5), (0, 0, 0.62), 30, 4.1, 7), (k5_, (0.1, -2.9, 1.05), (0, 0, 0.25), 30, 2.9, 6)], smooth=4, seed=5, shakes=((po, 0.04, 8),), full=[(po - 1, po + 12)])

    @x6.part(k5_, k6)
    def _():                                                                    # noqa: F811
        P = pr4.hero()
        bt = [round(ice + 9 + 8 * i) for i in range(4)]
        th = round(throw + 10)
        land = round(stick + 4)
        far = ((0.15, 0.38, 1.10), 1.0, (-0.45, 0.35, 0.85), (-0.7, -0.6, 0.2))
        near = [((0.045, 0.275, 1.185 + c), 1.0, (-0.45, 0.25, 0.90), (-0.7, -0.6, 0.2)) for c in (0.0, 0.06, 0.12, 0.17)]
        out = ((0.30, 0.44, 1.52), 1.0, (-0.1, 0.9, 0.4), (-0.6, 0.0, -0.8))
        bk_ = ((0.34, 0.10, 1.46), 1.0, (-0.2, 0.2, 0.95), (-0.6, 0.5, 0))
        R = [(k5_, far)]
        for i, b in enumerate(bt):
            R += [(b - 1, near[i]), (b + 4, far)]
        R += [(th - 8, bk_), (th, out), (th + 12, "down")]
        face = 26
        perform(P, N, [(k5_, "77_02", 4.0, 1, face)], (0, 0, 0), lambda f: ((0.5, -4, 1.45), 0.85) if f < th - 12 else ((1.7, -0.9, 0.9), 0.85), R=R, L=[(k5_, "hips")], bl=4)
        rf = k5.hand("R", (0, 0), face, R)
        ib = icebar(None, (0, 0, 0), 0.72, bt)
        bn = (1.55, -0.55, 0)
        bin10(bn, N, 1.0, land)
        A = Vector(rf(th)[0])
        ar = arc6(tuple(A), (bn[0] - 0.02, bn[1], 0.72), 0.75)

        def im(f):
            if f < th:
                p = Vector(rf(f)[0])
                return dict(loc=tuple(p + Vector((0.01, -0.035, 0.075))), rot=(-10, -8, 16))
            u = min(1, (f - th) / (land - th))
            return dict(loc=ar(u), rot=(-10 + 60 * u, -8 + 560 * u, 16))
        track(ib, im)
        g = random.Random(8)
        cm = mat6("Straw", (0.96, 0.36, 0.52), 0.25, 0.6, coat=0.7)
        for b in bt:
            p = Vector(rf(b)[0]) + Vector((0.0, -0.05, 0.24))
            for i in range(6):
                v = (g.uniform(-0.02, 0.02), g.uniform(-0.025, 0.0), g.uniform(0.0, 0.025))
                o = sphere(g.uniform(0.005, 0.011), (0, 0, 0), cm, None, 8)
                track(o, lambda f, b=b, p=p, v=v: dict(loc=(p[0] + v[0] * (f - b), p[1] + v[1] * (f - b), p[2] + v[2] * (f - b) - 0.0055 * (f - b) ** 2)))
                hide(o, b, b + 18)
        fly(k5_, k6, [(k5_, (0.75, -2.5, 1.62), (0.08, 0, 1.46), 34, 2.4, 5), (throw - 2, (0.60, -2.2, 1.58), (0.08, 0, 1.48), 34, 2.1, 5), (th + 2, (0.75, -3.6, 1.55), (0.55, -0.1, 1.25), 31, 3.5, 6), (land, (1.0, -3.9, 1.50), (0.85, -0.2, 1.02), 31, 3.6, 6), (k6, (1.1, -3.6, 1.45), (1.0, -0.2, 0.95), 31, 3.3, 6)], smooth=3.5, seed=6, full=[(th - 2, land + 2)])

    @x6.part(k6, None)
    def _():                                                                    # noqa: F811
        # one splinter, and nothing like it in all the rest
        pr5.stars(1100, 900, 5, 1.6)
        sl = splinter10(2.0)
        fs = list(range(0, N + 3))
        curves(sl, "rotation_euler", fs, [(0.10 * f * 0.2, math.radians(-24) + 0.05 * math.sin(f * 0.05), 0.30 + 0.25 * math.sin((f - k6) * 0.016)) for f in fs])
        for q, e_, c in (((-2.0, -2.4, 2.2), 130, (1, 0.94, 0.84)), ((2.2, 1.6, 0.8), 150, (0.60, 0.78, 1.0))):
            kit3.light("AREA", q, e_, 0.7, c, (0, 0, 0)).visible_camera = False
        glowdisc((0, 1.6, 0), 2.6, (1.0, 0.72, 0.34), 0.5, core=0.0, power=2.0)
        g = random.Random(4)
        p0 = round(spl + 8)
        cy = lambda f: -3.3 - 62 * ease((f - p0) / (N - p0), "s")               # noqa: E731
        kinds = ("neptune", "mars", "gas", "ice", "lava", "violet", "venus", "moon", "green")
        zm = x6.emit6("Zer", (1.0, 0.70, 0.18), 1.5)
        for i in range(34):
            y = -5.0 - 1.75 * i
            sg = (-1, 1)[i % 2]
            dist = g.uniform(5.0, 9.0)
            x, z, r = sg * g.uniform(1.5, 3.9), g.uniform(-1.9, 2.1), g.uniform(0.45, 1.05)
            del dist
            if abs(z) < 0.5 and abs(x) < 2.0:
                x = sg * 2.4
            planet8((x, y, z), r, kinds[i % 9], None, (0.80, 0.68, 0.50) if i % 6 == 2 else None, g.uniform(-25, 25))
            o = say("0", (x, y - r * 1.25, z - r * 0.48), r * 1.35, zm, depth=0.10 * r)
            seen = next((f for f in range(p0, N + 2) if cy(f) < y - 4.2 - 1.2 * r), N + 2)
            popin(o, seen, dur=8)
        C = [(k6, (0.9, -3.0, 0.5), (0, 0, 0), 32, 3.0, 4), (p0, (0.2, -3.3, 0.35), (0, 0, 0), 32, 3.3, 5)]
        for k in range(1, 9):
            f = p0 + (N + 1 - p0) * k / 8
            C.append((f, (0.2 * (1 - k / 8), cy(f), 0.35 * (1 - k / 8) + 0.05 * k), (0, cy(f) + max(3.3, 9), 0), 32, 8 if k > 1 else 4.5, 9))
        fly(k6, N + 1, C, smooth=6, seed=7)


def barkst():
    from q10 import barkmat
    return barkmat()


@scene("h4")
def h4(N):
    setup(N, bounces=(6, 2, 4, 7, 18))
    fl = bright(sun=(50, 0, -34), energy=2.8)
    tab, pen, door, ali, ring, grav, butp, pen2, that, mus, body = (
        T("Your table."), T("Your pencil."), T("That squeaky"), T("To an alien,"), T("ring"), T("gravel."), T("But your"), T("pencil?"), T("That belongs"), T("museum."), T("With bodyguards."))
    k1, k2, k3, k4, k5_ = (round(f - 3) for f in (pen, door, ali, butp, that))
    HALL = dict(hor=(0.10, 0.11, 0.20), top=(0.05, 0.055, 0.11), amb=0.34, ambc=(0.80, 0.85, 1.0), sun=0.5, sunc=(0.9, 0.92, 1.0))
    cuts([(1, DAY6, True), (k3, ALIEN6, False), (k5_, HALL, True)], fl)

    @x6.part(None, k1)
    def _():
        table10((0, 0, 0), 0, 1.5, 0.85)
        for x, r in ((-0.52, 90), (0.52, -90)):
            chair10((x * 1.95, 0.0, 0), r)
        kit3.lathe([(0.001, 0), (0.10, 0.0), (0.17, 0.03), (0.175, 0.035), (0.10, 0.012), (0.001, 0.010)], (-0.25, -0.12, 0.752), mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), n=56)
        sphere(0.055, (-0.25, -0.12, 0.80), mat6("RedA", (0.86, 0.10, 0.08), 0.25, 0.5, coat=0.6), None, 30, 1, 1, 0.92)
        cyl(0.045, 0.10, (0.18, -0.16, 0.752), mat6("MugT", (0.16, 0.56, 0.95), 0.3, 0.5, coat=0.5), n=36, bevel=0.006, origin="b")
        torus(0.030, 0.008, (0.235, -0.16, 0.805), mat6("MugT", (0.16, 0.56, 0.95), 0.3, 0.5, coat=0.5), (90, 0, 0), None, 28, 8)
        for i in range(4):
            pr.sparkle(((-0.62, 0.60, 0.1, -0.1)[i], -0.44, (0.80, 0.74, 0.90, 0.35)[i]), 0.16, round(tab + 2 + 5 * i), 14, N)
        fly(1, k1, [(1, (1.7, -2.9, 1.65), (0, 0, 0.58), 31, 3.4, 6), (k1, (1.0, -2.6, 1.45), (0, 0, 0.60), 31, 2.8, 6)], smooth=3, seed=1)

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        # the pencil writes one word
        pp = box((1.6, 1.1, 0.012), (0, 0, 0.006), mat6("Pap1", (0.985, 0.98, 0.96), 0.85), 0.002, (0, 0, -6))
        del pp
        f0, f1 = k1 - 4, k2 - 2
        pts = [(-0.52 + 1.04 * i / 60, 0.10 * math.sin(i / 60 * 6.28 * 3.5), 0.014) for i in range(61)]
        ln = tube(pts, 0.0065, mat6("PenG", (0.10, 0.10, 0.115), 0.35, 0.5), None, 6)
        md = ln.modifiers.new("Bd", "BUILD")
        md.frame_start, md.frame_duration = f0, f1 - f0
        pc = pencil10(0.95)
        ax = Vector((-0.42, 0.34, -0.84)).normalized()
        q = ax.to_track_quat("X", "Z").to_euler()

        def im(f):
            u = min(1, max(0, (f - f0) / (f1 - f0)))
            i = u * 60
            p = Vector((-0.52 + 1.04 * u, 0.10 * math.sin(i / 60 * 6.28 * 3.5), 0.012))
            return dict(loc=tuple(p - ax * 0.475), rot=tuple(math.degrees(a) for a in q))
        track(pc, im)
        fly(k1, k2, [(k1, (-0.35, -1.55, 0.95), (-0.10, 0, 0.16), 33, 1.75, 5), (k2, (0.45, -1.5, 0.85), (0.18, 0, 0.18), 33, 1.65, 5)], smooth=2, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        wl = mat6("Wall10", (0.62, 0.78, 0.86), 0.9)
        for x, w in ((-2.585, 4.0), (2.585, 4.0)):
            box((w, 0.14, 3.4), (x, 0.03, 1.7), wl, 0.0)
        box((1.18, 0.14, 1.3), (0, 0.03, 2.225 + 0.65), wl, 0.0)
        box((6, 3, 0.02), (0, 1.6, 0.0), mat6("DkFl", (0.24, 0.20, 0.20), 0.8), 0)
        o0 = round(door + 4)
        seq = [(k2 - 2, 4), (o0, 4), (o0 + 7, 22), (o0 + 11, 20), (o0 + 20, 46), (o0 + 24, 43), (k3, 78)]
        door6((0, 0, 0), seq, col=(0.44, 0.25, 0.12))
        P = pr4.hero()
        hh = ((0.34, 0.34, 1.10), 1.0, (-0.1, 0.9, 0.4), (-0.3, 0.9, -0.3))
        perform(P, N, [(k2, "77_02", 4.0, 1, 4)], path([(o0 + 8, (-0.30, 1.05, 0)), (k3, (-0.14, 0.62, 0))]), lambda f: ((0.1, -5, 1.55), 0.9), L=[(k2, hh)], R=[(k2, "down")])
        kit3.light("AREA", (0, 1.6, 2.6), 60, 1.0, (1.0, 0.94, 0.86), (0, 0.8, 1)).visible_camera = False
        fly(k2, k3, [(k2, (-0.9, -4.0, 1.6), (0, 0, 1.15), 30, 4.1, 6), (k3, (-0.35, -2.9, 1.55), (-0.08, 0.3, 1.30), 31, 3.2, 6)], smooth=4, seed=3)

    hx, ax_ = (-0.95, 0.0), (0.80, 0.10)

    def away(f0, f1, n=2600):
        """the front yard of somebody on another planet: the gravel is diamonds"""
        ground8("alien", N, 5, keep=5.0, craters=14)
        for i, (x, y, s) in enumerate(((-7.5, 13, 1.0), (7.0, 15, 1.3), (-2.0, 21, 1.6), (13, 20, 1.5), (-14, 22, 1.8))):   # round houses
            c = ((0.95, 0.62, 0.36), (0.50, 0.80, 0.86), (0.95, 0.84, 0.50))[i % 3]
            kit3.lathe([(1.5, 0), (1.62, 0.9), (1.3, 1.9), (0.6, 2.6), (0.12, 2.95), (0.10, 3.6), (0.001, 3.7)], (x, y, 0), mat6(f"Hs{c}", c, 0.5, 0.4, coat=0.3), (0, 0, 0), None, 48).scale = (s,) * 3
            sphere(0.24 * s, (x, y, 3.75 * s), x6.emit6("AlA", (1.0, 0.80, 0.25), 1.6), None, 20)
            cyl(0.42 * s, 0.1, (x + 0.1, y - 1.56 * s, 1.0 * s), x6.emit6("HsW", (1.0, 0.92, 0.66), 1.4), (84, 0, 0), n=32)
        planet8((-9, 46, 21), 6.0, "gas", None, (0.95, 0.82, 0.70), 24)
        planet8((15, 50, 27), 2.2, "ice")
        src = p6.brilliant(1.0, (0, 0, -60), None, False)
        for m in src.data.materials:
            for nn in m.node_tree.nodes:
                if nn.type == "EMISSION":
                    nn.inputs[0].default_value, nn.inputs[1].default_value = (0.62, 0.84, 1.0, 1), 0.48
        g = np.random.default_rng(6)
        pts, sz = [], []
        for _ in range(n):
            x, y = g.uniform(-2.9, 2.9), g.uniform(-2.4, 9.0)
            s = g.uniform(0.035, 0.075)
            pts.append((x + 0.5 * math.sin(y * 0.5), y, s * 0.35))
            sz.append(s)
        for _ in range(1500):                                                  # and a heap of it
            a, q = g.uniform(0, 6.28), 1.05 * g.random() ** 0.6
            s = g.uniform(0.05, 0.095)
            pts.append((1.95 + q * math.cos(a), 1.75 + q * math.sin(a), max(0.02, 0.92 * (1 - q / 1.05) * g.uniform(0.88, 1.0))))
            sz.append(s)
        inst8(src, np.array(pts), np.array(sz), g.uniform(0, 6.28, (len(pts), 3)), "Gravel")
        box((0.04, 0.04, 1.3), (2.05, 1.45, 1.05), plank10(), 0.01, (18, -14, 0))
        for i, (q, e_) in enumerate((((-2.5, -3.0, 3.2), 160), ((2.5, -3.0, 2.4), 100))):
            kit3.light("AREA", q, e_, 1.0, ((1, 0.97, 0.92), (0.9, 0.93, 1.0))[i], (0, 0, 1.0)).visible_camera = False

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        away(k3, k4)
        give = ((0.16, 0.46, 1.20), 1.0, (-0.1, 0.9, 0.3), (-0.4, 0, 0.9))
        ta, to = round(ring - 10), round(grav - 8)                              # he takes it / throws it away
        P = pr4.hero()
        perform(P, N, [(k3, "77_02", 4.0, 1, 74)], (*hx, 0), lambda f: ((ax_[0], 0, 1.3), 0.85) if f < to + 2 else ((1.9, 1.6, 0.8), 0.95), R=[(k3, give), (ta + 4, give), (ta + 16, "down"), (to + 6, "down"), (to + 14, "low")], L=[(k3, "down"), (to + 6, "down"), (to + 14, "low")])
        rf = k5.hand("R", hx, 74, give)
        p_h = Vector(rf(k3)[0]) + Vector((0.06, -0.01, 0.12))
        rz = -62
        c_, s_ = math.cos(math.radians(rz)), math.sin(math.radians(rz))
        loc = lambda p: (c_ * (p[0] - ax_[0]) + s_ * (p[1] - ax_[1]), -s_ * (p[0] - ax_[0]) + c_ * (p[1] - ax_[1]), p[2])   # noqa: E731   world -> his own frame
        rest = (-0.27, -0.10, 0.46)
        tk = loc((p_h.x + 0.10, p_h.y - 0.02, p_h.z - 0.04))
        see = (-0.10, -0.34, 0.98)
        bk = (-0.30, 0.16, 1.24)
        H = [(k3, rest), (ta - 10, rest), (ta, tk), (ta + 12, see), (to - 9, see), (to, bk), (to + 12, rest), (N, rest)]

        def R(f):
            for (a, p), (b, q) in zip(H, H[1:]):
                if f <= b:
                    u = ease((f - a) / max(1, b - a), "s")
                    return tuple(p[i] + (q[i] - p[i]) * u for i in range(3))
            return rest
        alien10((*ax_, 0), N, 1.12, rz, R=R, mood=[(-18, "flat"), (ta + 6, "bored")], look=lambda f: (-0.5, 0.0) if f < ta - 8 else (-0.6, -0.5) if f < to - 6 else (0.0, 0.2), seed=3)
        rg, _b = ring10(0.10, None, (0, 0, 0), 0.115)
        for m in _b.data.materials:
            for nn in m.node_tree.nodes:
                if nn.type == "EMISSION":
                    nn.inputs[0].default_value, nn.inputs[1].default_value = (0.62, 0.84, 1.0, 1), 0.5
        wd = lambda q: (ax_[0] + 1.12 * (c_ * q[0] - s_ * q[1]), ax_[1] + 1.12 * (s_ * q[0] + c_ * q[1]), 1.12 * q[2])   # noqa: E731
        land = to + 15
        tgt = (1.72, 1.10, 0.62)
        ar = arc6(wd((bk[0], bk[1], bk[2] + 0.10)), tgt, 0.75)

        def im(f):
            if f < ta:
                return dict(loc=tuple(p_h), rot=(0, 0, 14 * math.sin(f * 0.12)))
            if f < to:
                q = R(f)
                return dict(loc=wd((q[0], q[1] - 0.02, q[2] + 0.11)), rot=(0, 0, 14 * math.sin(f * 0.12)))
            u = min(1, (f - to) / (land - to))
            return dict(loc=ar(u), rot=(560 * u, 300 * u, 40))
        track(rg, im)
        fly(k3, k4, [(k3, (-1.6, -5.8, 1.9), (0.2, 0.6, 1.05), 29, 5.6, 7), (ta, (-0.1, -4.0, 1.5), (0.1, 0, 1.12), 30, 4.0, 6), (to, (0.3, -3.9, 1.5), (0.45, 0, 1.12), 30, 3.9, 6), (k4, (0.9, -3.8, 1.55), (1.05, 0.2, 0.98), 30, 3.9, 6)], smooth=4, seed=4, full=[(to - 2, land + 2)])

    @x6.part(k4, k5_)
    def _():                                                                    # noqa: F811
        away(k4, k5_)
        P = pr4.hero()
        H = ((0.20, 0.46, 1.34), 1.0, (-0.35, 0.45, 0.82), (-0.9, 0.2, 0.0))
        perform(P, N, [(k4, "77_02", 4.0, 1, 74)], (*hx, 0), lambda f: ((ax_[0], 0, 1.3), 0.85), R=[(k4 - 2, "down"), (k4 + 2, H)], L=[(k4, "hips")], bl=6)
        rf = k5.hand("R", hx, 74, [(k4 - 2, "down"), (k4 + 2, H)])
        pc = pencil10(0.52)
        track(pc, lambda f: dict(loc=tuple(Vector(rf(f)[0]) + Vector((0.09, -0.02, 0.17))), rot=(0, -72, 20)))
        wow = round(pen2 - 2)
        pr.sparkle((hx[0] + 0.72, -0.35, 1.78), 0.42, wow - 4, 18, N)
        up = lambda f: ease((f - wow) / 7, "s")                                 # noqa: E731
        alien10((*ax_, 0), N, 1.12, -58, R=lambda f: (-0.27 + 0.02 * up(f), -0.10 - 0.16 * up(f), 0.46 + 0.52 * up(f) + 0.02 * math.sin(f * 1.3) * up(f)), L=lambda f: (0.27 - 0.02 * up(f), -0.10 - 0.16 * up(f), 0.46 + 0.52 * up(f) + 0.02 * math.sin(f * 1.3 + 1) * up(f)), mood=[(-18, "bored"), (wow, "wow")], look=lambda f: (-0.4, 0.2),
                hop=lambda f: 0.10 * max(0, math.sin((f - wow) * 0.5)) * (f > wow + 2), lean=lambda f: (0.12 * up(f), 0, 0), seed=5)
        fly(k4, k5_, [(k4, (0.2, -3.9, 1.5), (0.0, 0, 1.18), 30, 3.9, 6), (k5_, (-0.05, -2.7, 1.5), (0.22, 0, 1.25), 31, 2.8, 5)], smooth=3, seed=5)

    @x6.part(k5_, None)
    def _():                                                                    # noqa: F811
        # the best room of their museum
        vitrine10((0, 0, 0), N, 1.0, "PENCIL", "planet Earth", h=1.0)
        cu = empty((0, 0, 1.28), "PenSt")
        pc = pencil10(0.86, cu)
        fs = list(range(0, N + 3))
        pc.rotation_euler = (0, math.radians(-12), math.radians(8))
        curves(cu, "location", fs, [(0, 0, 1.29 + 0.015 * math.sin(f * 0.08)) for f in fs])
        for i, (x, y, e_) in enumerate(((-1.6, -2.2, 420), (1.6, -2.2, 420), (0, 2.4, 300))):
            li = kit3.light("SPOT", (x, y, 4.4), e_, 0.12, (1.0, 0.94, 0.82), (0, 0, 1.2), 30)
            li.visible_camera = False
            spotcone((x, y, 4.4), (0, 0, 0.98), 0.62, (1.0, 0.93, 0.78), 0.05)
        ropes10([(-1.35, 0.9), (-1.35, -0.95), (1.35, -0.95), (1.35, 0.9)])
        kit3.light("AREA", (0, -5.5, 3.6), 130, 3.0, (0.85, 0.90, 1.0), (0, 0, 0.8)).visible_camera = False
        wa, tr = mat6("HallW", (0.20, 0.13, 0.30), 0.8, 0.2), goldm()          # the wall behind, with pictures of other treasures
        box((24, 0.2, 9), (0, 3.9, 4.5), wa, 0)
        for z, hh in ((0.16, 0.32), (1.05, 0.05)):
            box((24, 0.10, hh), (0, 3.78, z), tr if hh < 0.1 else mat6("HallB", (0.10, 0.07, 0.16), 0.6), 0.01)
        for x in (-5.6, -2.9, 2.9, 5.6):
            cyl(0.20, 6.0, (x, 3.55, 0), mat6("VtW", (0.95, 0.95, 0.97), 0.4, 0.4, coat=0.2), n=40, origin="b")
            for z in (0.0, 0.12):
                cyl(0.28 - z * 0.4, 0.12, (x, 3.55, z), tr, n=40, origin="b")
        for x, w in ((-4.25, 1.5), (4.25, 1.5), (0, 2.6)):
            box((w, 0.08, 1.5), (x, 3.74, 2.55), tr, 0.03)
            box((w - 0.18, 0.02, 1.32), (x, 3.69, 2.55), mat6("PicB", (0.80, 0.88, 0.94), 0.8), 0)
            kit3.light("SPOT", (x, 1.6, 4.6), 260, 0.2, (1.0, 0.92, 0.80), (x, 3.7, 2.4), 46).visible_camera = False
        c = chair10((-4.25, 3.62, 1.98), 24, None, 1.05)                        # a chair, a log and a door knob's worth of nothing else
        c.scale = (1.05, 0.10, 1.05)
        q = log10(0.34, 0.95, (4.25, 3.60, 2.02), None, 4)
        q.scale = (1, 0.12, 1)
        from q10 import barkmat, ringmat                                       # and a slice of a trunk
        cyl(0.57, 0.05, (0, 3.66, 2.55), barkmat(), (90, 0, 0), n=72)
        cyl(0.53, 0.06, (0, 3.65, 2.55), ringmat(scale=4.2), (90, 0, 0), n=72)
        bm = round(body - 2)
        sp = [(-1.55, -2.0, (0.36, 0.78, 0.30), 158), (-0.80, -2.35, (0.55, 0.62, 0.95), 170), (0.92, -2.3, (0.96, 0.60, 0.30), 192), (-2.15, -1.0, (0.90, 0.50, 0.72), 118), (1.75, -1.75, (0.45, 0.82, 0.78), 212)]
        for i, (x, y, c, rz) in enumerate(sp):
            up = lambda f, i=i: ease((f - k5_ - 10 - 7 * i) / 8, "s")           # noqa: E731
            alien10((x, y, 0), N, 0.70 + 0.04 * (i % 3), rz, c, ((0.62, 0.66, 0.74), (0.90, 0.80, 0.40), (0.42, 0.50, 0.80))[i % 3], L=lambda f, u=up, i=i: (0.28, -0.10 - 0.10 * u(f), 0.44 + (0.62 if i % 2 else 0.1) * u(f)), R=lambda f, u=up, i=i: (-0.28, -0.10 - 0.10 * u(f), 0.44 + (0.1 if i % 2 else 0.62) * u(f)), mood=[(-18, "wow")], look=lambda f: (0, 0.3), hop=lambda f, i=i: 0.05 * abs(math.sin(f * 0.16 + i)), seed=i)
        for sg in (-1, 1):
            g = alien10((0, 0, 0), N, 1.44, sg * 8, (0.36, 0.78, 0.30) if sg < 0 else (0.55, 0.62, 0.95), (0.055, 0.058, 0.072), L=lambda f: (0.05, -0.27, 0.50), R=lambda f: (-0.05, -0.29, 0.47), mood=[(-18, "bored")], look=lambda f: (0, 0), sh=True, seed=9 + sg)
            f = bm + (0 if sg < 0 else 5)
            key(g, "location", [(f - 8, (sg * 0.98, -0.36, 5.0), "QUAD_IN"), (f, (sg * 0.98, -0.36, 0))])
            s = 1.44
            key(g, "scale", [(f - 1, (s,) * 3, "LINEAR"), (f + 2, (s * 1.14, s * 1.14, s * 0.76), "SINE_OUT"), (f + 7, (s * 0.96, s * 0.96, s * 1.05), "SINE_IN_OUT"), (f + 12, (s,) * 3)])
            hide(g, f - 8)
            dust((sg * 1.02, -0.35, 0.02), f, 14, 0.6, 0.18, 4 + sg)
        for i in range(5):                                                     # cameras flash
            f = k5_ + 8 + 9 * i + (i * 7) % 5
            li = kit3.light("POINT", ((-1, 0.9, -0.2, 2.0, -2.0)[i], -2.2, 1.3), 0, 0.05, (0.9, 0.95, 1.0))
            li.visible_camera = False
            key(li.data, "energy", [(f - 1, 0, "CONSTANT"), (f, 160, "LINEAR"), (f + 3, 0)])
        fly(k5_, N + 1, [(k5_, (1.6, -6.4, 2.7), (0, 0.4, 1.20), 30, 6.5, 7), (mus + 8, (0.3, -4.7, 2.15), (0, 0, 1.22), 30, 4.9, 6), (bm + 4, (0.1, -5.4, 2.2), (0, 0, 1.28), 30, 5.5, 7), (N, (0.0, -5.0, 2.1), (0, 0, 1.30), 30, 5.1, 7)], smooth=4, seed=6, shakes=((bm, 0.05, 8), (bm + 5, 0.05, 8)))


def plank10():
    from q10 import plank
    return plank("ChW", (0.52, 0.30, 0.14), (0.72, 0.46, 0.24), 0.35, 0.5)


@scene("h5")
def h5(N):
    setup(N, bounces=(6, 2, 4, 7, 18))
    bright(sun=(50, 0, -34), energy=2.8)
    dont, gold, offer, chair = T("don't offer"), T("gold."), T("Offer him", k=1), T("chair.")
    sw = round(offer - 2)
    P = pr4.hero()
    hp, ap = (-1.05, 0.0), (0.72, 0.05)
    G = ((0.13, 0.46, 1.08), 1.0, (-0.35, 0.9, 0.0), (0.0, 0.0, 1.0))
    perform(P, N, [(0, "77_02", 4.0, 1, 76)], (*hp, 0), lambda f: ((ap[0], 0, 1.3), 0.85) if not sw - 2 < f < sw + 14 else ((-0.1, -0.2, 0.5), 0.8), R=[(1, "down"), (dont - 14, "down"), (dont - 4, G), (gold + 8, G), (gold + 16, "down"), (sw + 2, "low"), (sw + 20, "low"), (chair + 14, "up")], L=[(1, "down"), (dont - 14, "down"), (dont - 4, G), (gold + 8, G), (gold + 16, "down"), (sw + 2, "low"), (sw + 20, "low"), (chair + 14, "up")])
    rf, lf = (k5.hand(q, hp, 76, [(1, "down"), (dont - 14, "down"), (dont - 4, G), (gold + 8, G), (gold + 16, "down")]) for q in "RL")
    gb = empty((0, 0, 0), "GbH")
    pr.gold_bar((0, 0, 0), 0, GS10, gb)
    fall = round(gold + 9)

    def im(f):
        p = (Vector(rf(min(f, fall))[0]) + Vector(lf(min(f, fall))[0])) / 2 + Vector((0.08, -0.01, 0.045))
        z = p.z if f < fall else max(0.0, p.z - 0.012 * (f - fall) ** 2)
        return dict(loc=(p.x, p.y - 0.10 * (f > fall), z), rot=(0, 0, 76 if f < fall else 76 + min(20, 3 * (f - fall))))
    track(gb, im)
    popin(gb, round(dont - 10))
    o = cross6((0, 0, 0), 0.34, (0, 0, 0), x6.emit6("BrkR", (1.0, 0.13, 0.10), 1.5))
    o.location = (-0.22, -0.45, 1.66)
    popin(o, round(gold + 2))
    popout(o, sw)
    ufo10((2.3, 3.6, 0.35), N, 1.35)
    ch = chair10((-0.12, -0.25, 0), -28)
    f = sw + 9
    key(ch, "location", [(f - 9, (-0.12, -0.25, 3.6), "QUAD_IN"), (f, (-0.12, -0.25, 0))])
    key(ch, "scale", [(f - 1, (1, 1, 1), "LINEAR"), (f + 1, (1.1, 1.1, 0.84), "SINE_OUT"), (f + 5, (0.97, 0.97, 1.04), "SINE_IN_OUT"), (f + 9, (1, 1, 1))])
    hide(ch, f - 9)
    dust((-0.12, -0.3, 0.02), f, 14, 0.55, 0.16, 4)
    jp = round(chair + 10)
    up = lambda f: ease((f - chair) / 6, "s")                                   # noqa: E731
    al = alien10((*ap, 0), N, 1.10, -50, mood=[(-18, "flat"), (round(dont + 4), "bored"), (round(chair - 2), "wow"), (jp + 6, "smile")],
                 R=lambda f: (-0.28, -0.08 - 0.06 * up(f), 0.44 + 0.62 * up(f) + 0.05 * math.sin(f * 0.9) * up(f)), L=lambda f: (0.28, -0.08 - 0.06 * up(f), 0.44 + 0.62 * up(f) + 0.05 * math.sin(f * 0.9 + 2) * up(f)),
                 look=lambda f: (-0.45, -0.3) if f < dont + 10 else (0.85 * math.sin((f - dont) * 0.42), 0.0) if f < gold + 14 else (-0.5, -0.4) if f < jp else (0, 0.2), seed=4)
    P0, P1 = Vector((*ap, 0)), Vector((-0.12, -0.25, 0.49))

    def am(f):
        u = min(1, max(0, (f - jp) / 12))
        p = P0 + (P1 - P0) * u + Vector((0, 0, 4 * 0.42 * u * (1 - u)))
        if f > jp + 12:
            p.z += 0.15 * abs(math.sin((f - jp - 12) * 0.30))
        return dict(loc=tuple(p), rot=(0, 0, -50 + 46 * u))
    track(al, am)
    for i in range(7):
        h = heart6((0, 0, 0), 0.11 + 0.03 * (i % 3))
        f0, x, y = jp + 4 + 4 * i, (-0.55, 0.38, -0.05, 0.62, -0.72, 0.15, 0.5)[i], (-0.3, -0.35, 0.1, -0.2, -0.1, -0.5, 0.1)[i]
        track(h, lambda f, f0=f0, x=x, y=y, i=i: dict(loc=(-0.12 + x + 0.05 * math.sin(f * 0.2 + i), -0.3 + y, 1.75 + 0.020 * (f - f0)), rot=(HR, 12 * math.sin(f * 0.15 + i), 0), scale=min(1, max(0.0001, (f - f0) / 6))))
        hide(h, f0)
    fly(1, N + 1, [(1, (-1.2, -6.4, 2.0), (0.3, 0.6, 1.10), 30, 6.3, 8), (dont, (0.0, -4.3, 1.6), (-0.10, 0, 1.15), 30, 4.3, 6), (gold, (0.1, -3.9, 1.55), (-0.10, 0, 1.18), 30, 3.9, 6), (sw + 8, (-0.1, -4.5, 1.6), (-0.15, 0, 1.15), 30, 4.5, 6), (N, (0.1, -4.4, 1.55), (-0.20, 0, 1.28), 30, 4.4, 6)], smooth=4, seed=3, full=[(sw, sw + 12)])


@scene("h6")
def h6(N):
    setup(N, bounces=(5, 2, 3, 6, 18))
    fl = bright(sun=(48, 0, -30), energy=2.6)
    oh, even, some, last, sub_, come, be = T("Oh,"), T("even rarer."), T("Somebody"), T("last"), T("and then"), T("Come on."), T("Be wood.")
    sb = T("subscribes.")
    k1, k2, k3 = round(some - 4), round(sub_ - 4), round(come - 6)
    ROOM = dict(hor=(0.16, 0.18, 0.30), top=(0.07, 0.08, 0.16), amb=0.30, ambc=(0.75, 0.82, 1.0), sun=0.45, sunc=(0.85, 0.90, 1.0))
    cuts([(1, DAY6, True), (k1, ROOM, True), (k2, DAY6, True)], fl)

    @x6.part(None, k1)
    def _():
        # one more step comes out of the ground, higher than all the others
        stairs(N, things=(2,), cloth=False, lit={0: -30, 1: -30, 2: -30, 3: -30})
        log10(0.40, 1.02, (X4, -0.1, H4), None, 2)
        P = pr4.hero()
        up = round(oh + 22)
        perform(P, N, [(0, "77_02", 4.0, 1, 30), (up, "77_02", 6.0, 1, 70)], (X4 - 1.15, -0.95, H4), lambda f: ((X4 - 0.6, -7, H4 + 1.6), 0.85) if f < up - 2 else ((X4 + 4.6, -0.4, H4 + 3.6), 0.9), R=[(1, "down"), (oh + 2, "pointup"), (up, "pointup"), (up + 14, "down")], L=[(1, "down")])
        st = empty((0, 0, 0), "New")
        x5, h5_ = X4 + 4.55, H4 + 3.4
        box((3.3, 4.4, 20.0), (x5, 0, h5_ - 10.0), mat6("StepR", (0.90, 0.055, 0.085), 0.22, 0.6, coat=0.8), 0.05, parent=st)
        t = say("YOU", (x5, -2.23, h5_ - 2.05), 1.12, mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), depth=0.10, parent=st)
        del t
        rise = round(even - 20)
        key(st, "location", [(rise, (0, 0, -18), "CUBIC_OUT"), (rise + 26, (0, 0, 0))])
        hide(st, rise)
        fly(1, k1, [(1, (X4 - 0.9, -5.2, H4 + 1.35), (X4 - 0.5, -0.5, H4 + 0.95), 31, 5.0, 6), (rise, (X4 + 0.3, -7.2, H4 + 1.5), (X4 + 0.5, -0.3, H4 + 1.15), 30, 7.0, 7), (rise + 26, (X4 + 1.2, -12.5, H4 + 2.9), (X4 + 2.3, 0, H4 + 1.9), 29, 12.3, 9), (k1, (X4 + 1.5, -12.8, H4 + 3.0), (X4 + 2.5, 0, H4 + 2.0), 29, 12.6, 9)], smooth=5, seed=1, shakes=((rise + 4, 0.06, 22),))

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        # the last second of a video
        end = round(last + 12)
        screen10((0, 1.5, 0), N, x6.R + "/assets/blend6/tv.png", 3.3, None, (k1, end))
        vx, vy = -0.95, -1.15
        P = pr4.guy("Viewer", "tshirt", top=("short", (0.16, 0.56, 0.92)), pants=(0.20, 0.24, 0.34))
        chair10((vx, vy, 0), 180)
        k5.seated(P, N, (vx, vy), 180, 0.0, 3.0, None)
        li = kit3.light("AREA", (0, 1.25, 1.5), 120, 2.4, (0.95, 0.96, 1.0), (0, -1.2, 1.0))
        li.visible_camera = False
        # his room in the evening: a wall, a rug, a lamp, a plant, popcorn
        box((16, 0.2, 7), (0, 2.5, 3.5), mat6("RmW", (0.16, 0.30, 0.40), 0.85, 0.2), 0)
        box((16, 0.06, 0.16), (0, 2.38, 0.08), mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), 0.01)
        fm = plank10()
        for i in range(-11, 12):
            box((0.345, 12, 0.02), (i * 0.35, -3.5, 0.0), fm, 0.004)
        cyl(1.9, 0.02, (-0.1, -0.9, 0.012), mat6("Rug1", (0.90, 0.62, 0.20), 0.95, 0.1), n=80, origin="b")
        cyl(1.55, 0.022, (-0.1, -0.9, 0.013), mat6("Rug2", (0.94, 0.90, 0.80), 0.95, 0.1), n=80, origin="b")
        cyl(1.2, 0.024, (-0.1, -0.9, 0.014), mat6("Rug3", (0.84, 0.30, 0.22), 0.95, 0.1), n=80, origin="b")
        cyl(0.018, 1.75, (-2.55, 1.9, 0), goldm(), n=14, origin="b")
        cyl(0.17, 0.03, (-2.55, 1.9, 0), goldm(), n=32, origin="b")
        kit3.lathe([(0.30, 0.0), (0.19, 0.36)], (-2.55, 1.9, 1.60), x6.emit6("LmpS", (1.0, 0.80, 0.50), 1.6), (0, 0, 0), None, 48, cap=False)
        kit3.light("POINT", (-2.55, 1.7, 1.75), 90, 0.15, (1.0, 0.76, 0.45)).visible_camera = False
        kit3.lathe([(0.001, 0), (0.17, 0.0), (0.22, 0.34), (0.20, 0.34), (0.18, 0.30), (0.001, 0.30)], (2.6, 1.9, 0), mat6("White6", (0.96, 0.96, 0.97), 0.45, 0.3), n=48)
        from q7 import cycad
        cycad((2.6, 1.9, 0.28), 0.42, 4, h=0.9, leaves=16, cones=0)
        kit3.light("AREA", (0.5, -4.0, 3.8), 60, 1.5, (0.80, 0.86, 1.0), (0, 0, 0.8)).visible_camera = False
        pb = empty((vx + 0.62, vy - 0.02, 0.0), "Pop")                          # popcorn on a stool
        cyl(0.20, 0.44, (0, 0, 0), plank10(), parent=pb, n=40, bevel=0.01, origin="b")
        for i in range(10):
            a0 = 2 * math.pi * i / 10
            V = [(q * math.cos(a0 + d), q * math.sin(a0 + d), z) for q, z in ((0.095, 0.44), (0.14, 0.72)) for d in (0, math.pi / 10, math.pi / 5)]
            mesh("PopB", V, [(0, 1, 4, 3), (1, 2, 5, 4)], mat6(f"PopC{i % 2}", ((0.92, 0.10, 0.10), (0.97, 0.97, 0.95))[i % 2], 0.6), parent=pb, solid=0.006)
        g = random.Random(3)
        for i in range(70):
            a, q = g.uniform(0, 6.28), 0.125 * g.random() ** 0.5
            sphere(g.uniform(0.018, 0.027), (q * math.cos(a), q * math.sin(a), 0.71 + 0.05 * (1 - (q / 0.125) ** 2) + g.uniform(-0.01, 0.012)), mat6("PopK", (0.99, 0.93, 0.74), 0.8), pb, 10)
        fly(k1, k2, [(k1, (1.9, -4.9, 2.15), (0.1, 0.6, 1.10), 30, 5.2, 7), (end, (0.35, -3.9, 1.95), (0.05, 1.4, 1.12), 30, 5.0, 8), (k2, (0.25, -3.6, 1.90), (0.05, 1.4, 1.12), 30, 4.8, 8)], smooth=5, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        pr_ = round(sb + 5)
        subscribe10((0, 0, 1.15), N, pr_, 1.0)
        cu = cursor10((0, 0, 0), 0.62)
        pa = path([(k2, (2.7, -0.75, -0.2)), (pr_ - 5, (0.85, -0.55, 1.05)), (pr_, (0.80, -0.36, 1.06)), (pr_ + 5, (0.84, -0.62, 1.05)), (N, (0.9, -0.66, 1.0))])
        track(cu, lambda f: dict(loc=pa(f)))
        pr5.confetti((0, -0.2, 1.3), pr_ + 1, 170, 3, 5.0, 2.0, 80)
        P = pr4.hero()
        perform(P, N, [(k2, "77_02", 4.0, 1, 26)], (-2.35, 0.1, 0), lambda f: ((0.3, -0.6, 1.2), 0.9), R=[(k2, "down"), (pr_, "down"), (pr_ + 7, "up")], L=[(k2, "present"), (pr_, "present"), (pr_ + 7, "up")])
        fly(k2, k3, [(k2, (-0.8, -6.2, 1.5), (-0.5, 0, 1.15), 30, 6.1, 7), (k3, (0.3, -5.6, 1.45), (-0.3, 0, 1.20), 30, 5.5, 7)], smooth=4, seed=3, shakes=((pr_, 0.04, 8),))

    @x6.part(k3, None)
    def _():                                                                    # noqa: F811
        # the piece of wood has a face, and it winks
        cyl(1.05, 0.34, (0, 0, 0), goldm("GoldStep", 0.34, 0.05), n=96, bevel=0.03, origin="b")
        lg = log10(0.42, 0.98, (0, 0, 0.34), None, 2)
        fs = list(range(0, N + 3))
        b1 = round(be - 1)
        face7(lg, -0.425, 0.62, 1.25, N, lambda f: (-0.55, 0.45) if f < b1 - 8 else (0.0, 0.0), 6, tie=(0.88, 0.10, 0.14))
        tube([(0.11 * math.sin(a), -0.435 - 0.008 * math.cos(a), 0.44 - 0.055 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 13)], 0.013, mat6("BtD", (0.07, 0.06, 0.08), 0.35, 0.5), lg, 8)
        curves(lg, "rotation_euler", fs, [(0, 0.035 * math.sin(f * 0.13) + 0.06 * math.exp(-max(0, f - b1) / 9) * math.sin((f - b1) * 0.5) * (f > b1), 0) for f in fs])
        P = pr4.hero()
        lean = ((0.30, 0.16, 1.36), 1.0, (0.3, 0.6, -0.2), (0, 0, -1.0))
        cb = ((0.30, 0.38, 1.36), 1.0, (-0.1, -0.2, 1.0), (0.1, -0.95, 0.1))
        cb2 = ((0.26, 0.30, 1.42), 1.0, (-0.1, -0.85, 0.4), (0.1, -0.6, -0.6))
        perform(P, N, [(k3, "77_02", 4.0, 1, 10)], (-0.98, -0.30, 0), lambda f: ((-0.3, -5, 1.5), 0.9) if not be - 2 < f < be + 16 else ((0, -0.4, 1.0), 0.8),
                R=[(k3, "down"), (come - 2, cb), (come + 5, cb2), (come + 11, cb), (come + 17, cb2), (come + 24, "hips"), (N - 60, "hips"), (N - 48, "up")], L=[(k3, "down"), (k3 + 6, lean)], bl=5)
        L = [*letters("BE", (-1.06, 0, 0), 0.62, woodm(), 0.22, 0.06), *letters("WOOD", (0.56, 0, 0), 0.62, woodm(), 0.22, 0.06)]
        for i, o in enumerate(L):
            x = o.location.x + 0.10
            o.location = (x, -1.55, 0.02)
            f = b1 + (2 * i if i < 2 else 5 + 2 * i)
            key(o, "location", [(f - 8, (x, -1.55, 3.4), "QUAD_IN"), (f, (x, -1.55, 0.02))])
            key(o, "scale", [(f - 1, (1, 1, 1), "LINEAR"), (f + 1, (1.12, 1.12, 0.78), "SINE_OUT"), (f + 5, (0.96, 0.96, 1.06), "SINE_IN_OUT"), (f + 9, (1, 1, 1))])
            hide(o, f - 8)
        fly(k3, N + 1, [(k3, (-0.9, -3.4, 1.55), (-0.45, 0, 1.25), 31, 3.3, 5), (be - 4, (-0.3, -3.9, 1.55), (-0.30, 0, 1.15), 31, 3.8, 6), (be + 16, (0.1, -6.2, 1.75), (0.0, -0.4, 0.98), 31, 5.9, 8), (N, (0.25, -6.0, 1.70), (0.0, -0.4, 1.00), 31, 5.7, 8)], smooth=5, seed=4)


def woodm():
    return kit3.noise_mat("WdL", (0.50, 0.30, 0.15), (0.74, 0.50, 0.28), 3, 0.45, 0.4, 0.15, 26, dist=0.01, coat=0.25)
