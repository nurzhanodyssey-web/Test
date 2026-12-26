"""Story shots that used to be flat drawings, now in 3D: only the short jokes stay flat."""
from k5 import *
from k5 import _mat
import n_donation as ND
import i_piltdown as PD
import d_turk as TK
import c_macgregor as MG
import e_ponzi as PZ
import f_moon as MO
import j_mincemeat as MC
import z_finale as ZF
from g_spaghetti import PASTA
import b_demara as DM
import a_lustig as AL

INK = lambda: M("InkD", (0.12, 0.10, 0.09), 0.8)  # noqa: E731
RED = lambda: M("RdM", (0.84, 0.05, 0.06), 0.45, coat=0.3)  # noqa: E731


def xmark(parent, x, y, r, f0):
    """red cross painted on a sheet (local xz plane, front towards -y)"""
    e = empty((x, -0.050, y), "Xm", parent)
    for a in (45, -45):
        box((2 * r, 0.008, 0.36 * r), (0, 0, 0), RED(), 0.002, (0, a, 0), e)
    pop(e, f0, 7)
    return e


def vstudy(N, amb=0.26):
    """the scholar's room in the evening: shelves, a window, a desk, a candle"""
    inside(N, amb, (1.0, 0.86, 0.68))
    room(5.6, 5.4, 3.4, noise_mat("VlW", (0.42, 0.34, 0.25), (0.54, 0.45, 0.33), 1.0, 0.9, 0.1, 0.3, 9), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), M("VlC", (0.20, 0.14, 0.09), 0.9), None, -3.0)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    box((1.25, 0.10, 1.65), (-1.35, 2.36, 1.85), EM("NgtW", (0.10, 0.16, 0.36), 1.0), 0)
    for x in (-1.98, -1.35, -0.72):
        box((0.07, 0.14, 1.75), (x, 2.30, 1.85), wd, 0.01)
    for z in (1.0, 1.85, 2.70):
        box((1.36, 0.14, 0.07), (-1.35, 2.30, z), wd, 0.01)
    r = random.Random(4)
    for z in (1.15, 1.75, 2.35):
        box((1.7, 0.34, 0.05), (1.40, 2.18, z), wd, 0.005)
        x = 0.62
        while x < 2.15:
            w, h = r.uniform(0.05, 0.11), r.uniform(0.28, 0.42)
            c = ((0.42, 0.14, 0.10), (0.22, 0.28, 0.20), (0.50, 0.36, 0.18), (0.18, 0.20, 0.34))[r.randrange(4)]
            box((w, 0.24, h), (x + w / 2, 2.16, z + 0.025 + h / 2), M(f"Bk{c}", c, 0.7), 0.006, (0, r.uniform(-3, 3), 0))
            x += w + 0.008
    desk((0.05, 0.1, 0), 0, 2.0, 0.95, 0.80, wd)
    return wd


def valla():
    P = CA.gent("Valla", (70, 26, 34), (52, 30, 30), (0.20, 0.12, 0.12), wig=False, hat=None, trim=(96, 60, 40), plain=True, hair=(0.20, 0.13, 0.08), seed=77, look=dict(nose=1.1, chin=0.4, cheeks=-0.2, long=0.3, brow=0.4))
    return hat(P, "beret", (0.36, 0.08, 0.10), None)


@sc("n2")
def n2(N):
    """the emperor unrolls his letter, then lays the hand on the heart"""
    ND.chapel(N, 0.32)
    f1 = fr("constantine") - 4
    A = ND.constantine()
    sq = [(1, ((0.24, 0.40, 1.22), 1.0, (-0.45, 0.25, 0.85), (-0.6, -0.8, 0.0)))]
    act(A, N, (-0.22, 0.9), 8, sq, [(1, "waist"), (f1, "chest")], look=lambda f: (lerp((-0.6, -0.6, 1.25), (0.2, -5, 1.6), S2(f, f1 - 4, f1 + 6)), 0.95), start=4)
    e = scroll_(0.50, 0.68)
    held(e, "R", (-0.22, 0.9), 8, sq, (-0.20, -0.12, 0.05), (-6, 0, 12))
    G_ = guy("Grd", "suit", dict(nose=0.7, jaw=0.5), top=("long", (0.60, 0.10, 0.10)), pants=(0.36, 0.22, 0.14), hair_style=None, fingers=0.4)
    hat(G_, "skull", (0.70, 0.55, 0.22), None)
    for sx in (-1, 1):
        cyl(0.016, 2.5, (sx * 1.85 - 0.44, 1.88, 1.25), wood("SprW", (0.30, 0.18, 0.10), (0.46, 0.30, 0.18), 0.6, 0.1), n=12)
        lathe([(0.0, 0.30), (0.045, 0.06), (0.018, 0.0)], (sx * 1.85 - 0.44, 1.88, 2.5), G(), (0, 0, 0), None, 12)
    G_.mocap("77_02", 1, 2, start=3, face=0, at=(0, 0), inplace=True, ik={"R": hand("R", (0, 0), 0, ((0.34, 0.12, 1.30), 1.0, (0.2, 0.9, 0.2), (-0.8, 0, 0)))})
    ms = frz(G_)
    stand(ms, (-1.95, 2.0, 0), 0)
    stand(ms, (1.75, 2.0, 0), 0)
    light("SPOT", (1.4, -2.6, 3.6), 420, 0.4, (1.0, 0.90, 0.72), (-0.2, 0.9, 1.3), 40, 0.7)
    cam([(1, (0.9, -2.9, 1.45), (-0.1, 0.9, 1.32)), (f1, (0.2, -2.0, 1.5), (-0.25, 0.9, 1.36)), (N, (0.0, -1.45, 1.55), (-0.2, 0.9, 1.45))], 30, "s")


def scroll_(w, h):
    return ND.scroll5(None, (0, 0, 0), w, h)


@sc("n9")
def n9(N):
    """red crosses land on the parchment; satraps, in Rome?"""
    vstudy(N)
    f1, f2 = fr("wrong") - 2, fr("words") + 4
    f3 = fr("wrong", 1) - 3
    P = valla()
    act(P, N, (0.05, 0.86), 0, [(1, "table"), (f1, ((0.10, 0.52, 1.06), 1.0, (-0.1, 1.0, -0.4), (0, 0, -1)))], [(1, "table"), (f3, "head")], look=lambda f: (lerp((0.05, 0.05, 0.85), (0.3, -3, 1.5), S2(f, f3 - 2, f3 + 7)), 0.95), start=4)
    e = ND.scroll5(None, (0.05, 0.00, 0.845), 0.78, 1.02)
    e.rotation_euler = (math.radians(-62), 0, 0)
    e.location = (0.05, -0.02, 1.02)
    box((0.9, 0.5, 0.05), (0.05, 0.10, 0.93), wood("LecW", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3), 0.01, (28, 0, 0))
    for k, (x, y, t) in enumerate(((-0.20, 0.20, f1), (0.14, 0.12, f1 + 5), (-0.08, 0.02, f1 + 10), (0.18, -0.10, f1 + 15))):
        xmark(e, x, y, 0.055, t)
    q = empty((-0.02, -0.052, -0.20), "Rng", e)
    tube([(0.20 * math.cos(a), 0, 0.055 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)[:-1]], 0.007, RED(), q, 8, closed=True)
    pop(q, f2, 8)
    t = text("satraps? in Rome??", (0.0, -0.050, -0.325), 0.080, RED(), (90, 0, 0), parent=e, ext=0.003)
    pop(t, f2 + 6, 8)
    candle5((-0.72, 0.02, 0.80), 0.22, None, 22, N)
    light("SPOT", (0.4, -1.4, 2.7), 150, 0.3, (1.0, 0.88, 0.66), (0.05, 0.05, 0.95), 46, 0.8)
    cam([(1, (0.25, -1.55, 1.90), (0.05, 0.1, 1.05)), (f1 + 8, (0.10, -1.10, 1.78), (0.05, 0.04, 1.02)), (f3 - 4, (0.05, -1.05, 1.72), (0.05, 0.02, 1.00)), (N, (0.0, -1.75, 1.62), (0.05, 0.4, 1.22))], 32, "s")


@sc("n11")
def n11(N):
    """from the emperor's tomb past four signs, a hundred years each, to a monk who is writing"""
    ND.chapel(N, 0.26)
    f1 = fr("four") - 6
    sg = [fr("four"), fr("hundred"), fr("years"), fr("after")]
    x0 = -2.7
    mb = noise_mat("MrbG", (0.70, 0.69, 0.66), (0.86, 0.85, 0.81), 1.2, 0.5, 0.3, 0.1, 9, coat=0.2)
    box((1.5, 0.75, 0.62), (x0, 0.6, 0.31), mb, 0.03)
    box((1.64, 0.88, 0.12), (x0, 0.6, 0.68), mb, 0.02)
    text("CONSTANTINVS", (x0, 0.215, 0.36), 0.165, INK(), (90, 0, 0), ext=0.004)
    text("† 337", (x0, 0.215, 0.13), 0.15, INK(), (90, 0, 0), ext=0.004)
    c = crownprop(1.5)
    c.location = (x0, 0.5, 0.745)
    for k in range(4):
        e = sign5(f"+{(k + 1) * 100}", (x0 + 1.32 + 0.62 * k, 0.9, 0), 0, 0.54, 0.30, (0.93, 0.90, 0.80), (0.70, 0.06, 0.05), 0.19, 0.72)
        pop(e, sg[k] - 4, 8)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    dx = 1.75
    desk((dx, 0.35, 0), 0, 1.35, 0.75, 0.80, wd)
    box((0.80, 0.52, 0.05), (dx, 0.33, 0.93), wd, 0.01, (24, 0, 0))
    s = ND.scroll5(None, (dx, 0.28, 0.985), 0.46, 0.62)
    s.rotation_euler = (math.radians(-66), 0, 0)
    m = guy("Mnk", "suit", dict(nose=1.0, cheeks=0.9, smile=1.0, jaw=0.1), top=("long", (0.36, 0.24, 0.15)), pants=(0.36, 0.24, 0.15), hair=(0.30, 0.18, 0.10), hair_style="receding", belly=0.6, fingers=0.4)
    m.skirt((0.34, 0.23, 0.14), None, 1.06, 0.18, 0.31, 15)
    m.cape((0.30, 0.20, 0.12), 1.50, 1.28, 0.25, 10, "hood")
    wr = lambda f: ((0.10 + 0.05 * math.sin(f * 0.32), 0.50 + 0.02 * math.sin(f * 0.9), 1.08), 1.0, (-0.2, 1.0, -0.35), (-0.4, 0, -1.0))  # noqa: E731
    act(m, N, (dx, 1.06), 0, [(1, wr(1))], [(1, "table")], look=lambda f: (lerp((dx, 0.2, 1.0), (dx - 0.6, -5, 1.5), S2(f, N - 26, N - 16)), 0.95), start=5)
    q = empty((0, 0, 0), "Qll")
    tube([(0, 0, 0), (0.05, 0.03, 0.16), (0.12, 0.06, 0.34)], 0.006, M("Fthr", (0.95, 0.94, 0.90), 0.8), q, 8)
    mesh("Vn", [(0.03, 0.02, 0.09), (0.13, 0.03, 0.20), (0.16, 0.06, 0.36), (0.07, 0.07, 0.24)], [(0, 1, 2, 3)], M("Fthr", (0.95, 0.94, 0.90), 0.8), parent=q, solid=0.002)
    held(q, "R", (dx, 1.06), 0, [(1, wr(1))], lambda f: (0.02 + 0.035 * math.sin(f * 0.32), -0.10 + 0.012 * math.sin(f * 0.9), -0.02))
    candle5((dx + 0.52, 0.25, 0.80), 0.20, None, 22, N)
    light("SPOT", (dx, -2.2, 3.4), 260, 0.4, (1.0, 0.88, 0.66), (dx, 0.5, 1.1), 36, 0.8)
    light("SPOT", (x0, -2.6, 3.4), 260, 0.4, (0.84, 0.90, 1.0), (x0, 0.5, 0.5), 36, 0.8)
    cam([(1, (x0 + 0.95, -2.3, 1.45), (x0 + 0.12, 0.5, 0.62)), (f1, (x0 + 0.8, -2.5, 1.35), (x0 + 0.6, 0.5, 0.66)), (sg[3] + 6, (dx - 0.8, -2.4, 1.45), (dx - 0.35, 0.5, 1.02)), (N, (dx - 0.1, -1.5, 1.62), (dx, 0.5, 1.20))], 30, "s")


@sc("k4")
def k4(N):
    """a cave man gets a bowler hat, a flag and a cup of tea"""
    day(N, (48, 0, -40), 2.6, (0.42, 0.62, 0.88), (0.92, 0.94, 0.94), 0.62)
    town.ground(((0.30, 0.50, 0.20), (0.48, 0.64, 0.28)), "Eng", 80, 0.7)
    town.hill([-90, -40, -10, 20, 60, 90], [8, 12, 7, 11, 9, 6], 70, noise_mat("Ft5", (0.30, 0.46, 0.24), (0.44, 0.60, 0.30), 0.2, detail=8), seed=8)
    clouds5(6, 90, 26, 110, 3, 16, 0.9)
    f1 = fr("english") - 3
    C = CA.cave("Cav")
    n0 = len(C.parts)
    hat(C, "bowler", (0.07, 0.07, 0.08))
    for o in C.parts[n0:]:
        show(o, f1)
    club, cup = [(1, "low"), (f1 - 6, "waist")], [(1, "head"), (f1 - 6, "hold")]
    act(C, N, (0, 0), 0, club, cup, look=lambda f: (lerp((1.2 * math.sin(f * 0.13), -3, 1.3), (0.1, -5, 1.6), S2(f, f1 - 8, f1)), 0.95), start=5)
    t = empty((0, 0, 0), "Tea")
    lathe([(0.0, 0.0), (0.085, 0.004), (0.10, 0.018)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), t, 32)
    lathe([(0.022, 0.012), (0.048, 0.036), (0.058, 0.085), (0.054, 0.085), (0.044, 0.038), (0.0, 0.03)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), t, 32)
    lathe([(0.0, 0.074), (0.052, 0.074)], (0, 0, 0), M("TeaL", (0.40, 0.16, 0.05), 0.15, coat=0.8), (0, 0, 0), t, 28, cap=False)
    t.scale = (1.35,) * 3
    held(t, "L", (0, 0), 0, cup, (0.0, -0.10, 0.09))
    show(t, f1 - 2)
    fl = flagpole((0.88, 0.5, 0), 2.5, 1.0, None, (0.95, 0.95, 0.94), cross=(0.80, 0.05, 0.09), amp=0.11, N=N)
    fl.scale = (1, 1, 1)
    anim(fl, "location", lambda f: (0.88, 0.5, -2.7 * (1 - ease(min(1, max(0, (f - f1 + 2) / 10)), "back"))), 1, None)
    rk = noise_mat("Rk5", (0.40, 0.38, 0.35), (0.58, 0.56, 0.52), 1.2, 0.95, 0.1, 0.8, 5)
    for k, (x, y, s) in enumerate(((-1.7, 1.2, 0.55), (2.3, 2.6, 0.8), (-3.0, 3.4, 1.0))):
        rock((x, y, 0.1), s, k + 3, None, rk, 0.7)
    cam([(1, (0.8, -3.3, 1.35), (0.05, 0, 1.12)), (f1, (0.35, -2.8, 1.45), (0.15, 0, 1.25)), (N, (0.2, -2.9, 1.5), (0.42, 0, 1.42))], 30, "s")


@sc("k6")
def k6(N):
    """towers of papers shoot up around the famous skull"""
    f1 = fr("hundreds")
    inside(N, 0.42, (1.0, 0.92, 0.80))
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    room(7, 6.4, 3.8, M("WallS6", (0.20, 0.30, 0.30), 0.85, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.4)
    r = random.Random(8)
    for z in (0.55, 1.15, 1.75, 2.35, 2.95):
        box((6.6, 0.36, 0.05), (0, 2.78, z), wd, 0.005)
        x = -3.2
        while x < 3.15:
            w, h = r.uniform(0.05, 0.12), r.uniform(0.30, 0.46)
            c = ((0.42, 0.14, 0.10), (0.22, 0.28, 0.20), (0.50, 0.36, 0.18), (0.18, 0.20, 0.34), (0.60, 0.54, 0.44))[r.randrange(5)]
            box((w, 0.26, h), (x + w / 2, 2.74, z + 0.025 + h / 2), M(f"Bk{c}", c, 0.7), 0.006)
            x += w + 0.006
    cyl(0.34, 0.9, (0, 0.2, 0.45), wd, n=40, bevel=0.02)
    cyl(0.40, 0.05, (0, 0.2, 0.92), G(), n=40, bevel=0.01)
    PD.skull5((0, 0.2, 1.235), 0.24)
    PD.jaw5((0, 0.2, 1.225), 0.24, hs=0.13)
    pg = M("PgW", (0.94, 0.91, 0.83), 0.9)
    for k in range(15):
        a = math.radians(-168 + 24 * k)
        x, y = (1.05 + 0.42 * (k % 2)) * math.sin(a) * 1.25, 0.45 - (0.95 + 0.30 * (k % 2)) * math.cos(a) * 0.9
        if y < -0.45 and abs(x) < 0.95:
            x = math.copysign(1.15 + 0.2 * (k % 2), x if abs(x) > 1e-3 else 1)
        h = r.uniform(0.8, 1.7) * (0.62 if y < 0 else 1.0)
        e = empty((x, y, 0), "Twr")
        n = int(h / 0.075)
        for j in range(n):
            box((0.42, 0.56, 0.070), (r.uniform(-0.03, 0.03), r.uniform(-0.03, 0.03), 0.0375 + 0.075 * j), pg if j % 3 else M("PgW2", (0.82, 0.79, 0.72), 0.9), 0.004, (0, 0, r.uniform(-9, 9)), e)
        t0 = f1 + 1 + 2.6 * k
        anim(e, "scale", lambda f, t0=t0: (1, 1, max(0.002, ease(min(1, max(0, (f - t0) / 10)), "back"))), 1, None)
    for k in range(12):                                                      # loose sheets sail down
        o = card(0.21, 0.29, pg, (0, 0, 0), (0, 0, 0))
        x, y, p, z0 = r.uniform(-1.6, 1.6), r.uniform(-0.6, 1.4), r.uniform(0, 6), r.uniform(2.6, 4.6)
        anim(o, "location", lambda f, x=x, y=y, p=p, z0=z0: (x + 0.22 * math.sin(f * 0.12 + p), y, z0 - 0.030 * f), 1, None)
        anim(o, "rotation_euler", lambda f, p=p: (0.5 * math.sin(f * 0.14 + p), 0.5 * math.cos(f * 0.12 + p), p + f * 0.02), 1, None)
    light("SPOT", (-1.0, -2.0, 3.4), 420, 0.3, (1.0, 0.92, 0.76), (0, 0.2, 1.1), 44, 0.7)
    light("AREA", (2.2, -2.0, 2.6), 60, 1.4, (0.80, 0.88, 1.0), (0, 0.4, 1.0))
    cam([(1, (0.4, -2.0, 1.45), (0, 0.2, 1.20)), (N, (0.0, -3.1, 1.95), (0, 0.4, 1.12))], 28, "s")


@sc("k11")
def k11(N):
    """a line-up of five gentlemen; the light finds the one in the tweed suit"""
    f1, f2, f3 = fr("scientists") - 2, fr("dawson") - 4, fr("himself")
    inside(N, 0.36, (0.90, 0.94, 1.0))
    room(8.4, 6, 3.6, M("WallH", (0.78, 0.78, 0.74), 0.85, 0.1), checker("LabF", (0.80, 0.80, 0.76), (0.30, 0.34, 0.34), 0.5, 0.25, 0), None, None, -3.9)
    for k in range(9):                                                       # height marks on the wall
        z = 0.9 + 0.15 * k
        box((7.6, 0.012, 0.016 if k % 2 else 0.030), (0, 2.09, z), M("LnH", (0.20, 0.22, 0.26), 0.8), 0)
    D = suit("Dawson", (0.34, 0.27, 0.18), dict(nose=0.7, cheeks=0.6, smile=0.6), "bowler", (0.16, 0.12, 0.09), texd="suit_tweed", hair=(0.24, 0.16, 0.09), beard="moustache", glasses=True)
    act(D, N, (0.62, 1.25), 0, [(1, "down"), (f2 + 8, "shrug")], [(1, "down"), (f2 + 8, "shrug")], look=lambda f: (lerp((0.8 * math.sin(f * 0.08), -4, 1.6), (0.1, -4, 1.62), S2(f, f2, f2 + 8)), 0.95), start=4)
    O = [suit("Su1", (0.12, 0.12, 0.14), dict(nose=1.0, jaw=0.4), "tophat", (0.07, 0.07, 0.08), texd="suit_black", hair=(0.14, 0.09, 0.05), beard="full"),
         suit("Su2", (0.30, 0.31, 0.33), dict(nose=0.2, cheeks=0.8, chin=0.4), None, texd="suit_grey", hair=(0.62, 0.60, 0.56), hair_style="receding", beard="moustache"),
         suit("Su3", (0.62, 0.58, 0.48), dict(nose=0.6, jaw=-0.2), "boater", (0.88, 0.76, 0.48), (0.10, 0.12, 0.32), texd="suit_cream", hair=(0.40, 0.24, 0.12)),
         suit("Su4", (0.13, 0.14, 0.18), dict(nose=0.8, long=0.4), "fedora", (0.20, 0.20, 0.23), hair=(0.10, 0.08, 0.06), glasses=True)]
    for k, p in enumerate(O):
        x = (-1.94, -1.09, -0.24, 1.48)[k]
        act(p, N, (0, 0), 0, "down", [(1, "down")], look=lambda f, x=x: (lerp((0.6 * math.sin(f * 0.07 + x), -4, 1.55), (0.62 - x, -0.3, 1.6), S2(f, f2, f2 + 9)), 0.95), start=2 + 2 * k)
        e = empty((0, 0, 0), "Side")
        p.ob.parent = e
        anim(e, "location", lambda f, x=x: (x + (0.34 if x > 0.62 else -0.30) * S2(f, f2 + 4, f2 + 18), 1.25 + 0.18 * S2(f, f2 + 4, f2 + 18), 0), 1, None)
    S_ = lady("Sci6", (0.92, 0.93, 0.94), (0.92, 0.93, 0.94), (0.24, 0.13, 0.07), look=dict(nose=-0.3, nosew=-0.5, jaw=-0.5, lips=0.8, smile=0.5))
    act(S_, N, (-1.35, -0.75), 150, [(1, "waist"), (f2 - 10, "point")], [(1, "waist")], look=lambda f: ((0.6 * math.sin(f * 0.05), 1.25, 1.6), 0.95), start=6)
    sp = light("SPOT", (0, -1.6, 3.4), 760, 0.15, (1.0, 0.95, 0.84), (0, 1.25, 1.1), 26, 0.35)
    ks = [(1, -1.94), (f1 + 12, -1.94), (f1 + 26, -0.24), (f1 + 40, 1.48), (f2 - 12, -1.09), (f2, 0.62)]

    def aim(f):
        i = 0
        while i + 1 < len(ks) and f >= ks[i + 1][0]:
            i += 1
        x = ks[i][1] if i + 1 >= len(ks) else ks[i][1] + (ks[i + 1][1] - ks[i][1]) * S2(f, ks[i][0], ks[i + 1][0])
        return x
    if sp.constraints:
        for c in list(sp.constraints):
            sp.constraints.remove(c)
    sp.rotation_mode = "XYZ"
    anim(sp, "location", lambda f: (aim(f) * 0.55, -1.7, 3.4), 1, None)
    anim(sp, "rotation_euler", lambda f: tuple((Vector((aim(f), 1.25, 1.05)) - Vector((aim(f) * 0.55, -1.7, 3.4))).to_track_quat("-Z", "Y").to_euler()), 1, None)
    t = text("IT WAS HIM", (0.62, 1.95, 2.30), 0.30, EM("RedE", (0.95, 0.06, 0.06), 0.9), (90, 0, 0), ext=0.02)
    pop(t, f3 - 2, 8)
    cam([(1, (-0.6, -4.3, 1.75), (-0.15, 1.0, 1.32)), (f2 - 8, (0.0, -3.5, 1.65), (0.0, 1.0, 1.32)), (f2 + 10, (0.55, -1.75, 1.60), (0.62, 1.25, 1.50)), (N, (0.62, -1.45, 1.60), (0.62, 1.25, 1.56))], 29, "s")


@sc("t6")
def t6(N):
    """the machine rides on the turning globe, city after city"""
    f1, f2 = fr("toured") - 4, fr("eighty") - 6
    day(N, (48, 0, -38), 2.6, (0.40, 0.62, 0.92), (0.92, 0.95, 0.97), 0.62)
    R_ = 3.4
    w = empty((0, 0.4, -R_), "Turn")
    earth((0, 0, 0), R_, (0, 0, 0), w, True)
    for o in w.children_recursive:
        if o.name.startswith("Earth"):
            o.rotation_euler = (math.radians(-42), 0, math.radians(-8))
    spin = lambda f: math.radians(-6 + 128 * S2(f, f1, N + 14))  # noqa: E731
    anim(w, "rotation_euler", lambda f: (0, -spin(f), 0), 1, None)
    for k, s in enumerate(("Vienna", "Paris", "London", "Berlin", "New York")):
        a = math.radians(-14 + 27 * k)
        q = empty((R_ * math.sin(a), -0.62, R_ * math.cos(a)), "Cty", w)
        q.rotation_euler = (0, a, 0)
        sign5(s, (0, 0, 0), 0, 0.24 + 0.135 * len(s), 0.34, (0.93, 0.90, 0.80), (0.70, 0.06, 0.05), 0.21, 0.42, parent=q)
    e, _ = TK.cabinet((0, 0.55, 0.02), 0, N=N)
    _, P, sq = TK.board5(e)
    c = 0.62 / 8.89
    T = TK.turk_at(e, N, [(1, (0.30, 0.02, 1.30)), (24, (c * 1.5, -0.02 + c * 0.5, 1.33)), (50, (-c * 1.5, -0.02 - c * 0.5, 1.33)), (80, (0.30, 0.02, 1.30))])
    q = empty((0, 0, 0), "Hop")
    e.parent = q
    T.ob.parent = q
    anim(q, "location", lambda f: (0, 0, 0.055 * abs(math.sin((f - f1) * 0.42)) * S2(f, f1, f1 + 6)), 1, None)
    anim(q, "rotation_euler", lambda f: (0, 0.030 * math.sin((f - f1) * 0.42) * S2(f, f1, f1 + 6), 0), 1, None)
    t = text("80+ YEARS ON TOUR", (0, 1.6, 2.30), 0.40, RED(), (90, 0, 0), ext=0.03)
    pop(t, f2, 9)
    clouds5(5, 60, 16, 90, 5, 13, 0.9)
    cam([(1, (0.9, -4.6, 1.55), (0, 0.4, 0.95)), (f1 + 6, (0.4, -5.2, 1.5), (0, 0.4, 0.80)), (N, (-0.3, -6.3, 1.45), (0, 0.4, 0.88))], 30, "s")


@sc("c6")
def c6(N):
    """love letters with a ribbon, then two theatre tickets drop on the desk"""
    f1, f2 = fr("love"), fr("theatre") - 6
    MC.warroom(N, (0.24, 0.27, 0.27))
    desk((0, 0.2, 0), 0, 2.2, 1.0, 0.80)
    L = empty((-0.30, 0.06, 0.80), "Let")
    pk, wh = M("EnvP", (0.92, 0.80, 0.74), 0.9), M("EnvW", (0.94, 0.90, 0.80), 0.9)
    r = random.Random(3)
    for k in range(7):
        box((0.36, 0.24, 0.012), (r.uniform(-0.006, 0.006), r.uniform(-0.006, 0.006), 0.007 + 0.0135 * k), pk if k % 2 else wh, 0.002, (0, 0, r.uniform(-4, 4)), L)
    rb = M("Rib", (0.80, 0.06, 0.12), 0.35, coat=0.3)
    box((0.375, 0.030, 0.104), (0, 0, 0.049), rb, 0.003, parent=L)
    box((0.030, 0.255, 0.104), (0, 0, 0.049), rb, 0.003, parent=L)
    for s in (-1, 1):
        tube(crv([(0, 0, 0.105), (s * 0.05, 0.02, 0.135), (s * 0.10, 0.0, 0.125), (s * 0.05, -0.02, 0.105), (0, 0, 0.105)], 6), 0.007, rb, L, 8)
        tube(crv([(0, 0, 0.105), (s * 0.05, -0.05, 0.108), (s * 0.085, -0.115, 0.104)], 5), 0.006, rb, L, 8)
    L.rotation_euler.z = math.radians(12)
    anim(L, "location", lambda f: (-0.30, 0.06, 0.80 + 0.9 * (1 - ease(min(1, max(0, (f - f1 + 1) / 8)), "in"))), 1, None)
    hr = M("Hrt", (0.88, 0.05, 0.10), 0.25, coat=0.7)
    pts = [(16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17) for a in np.linspace(0, 2 * math.pi, 41)[:-1]]
    for k in range(5):                                                       # little hearts float up from the letters
        h = empty((0, 0, 0), "Hr")
        extrude([(x * 0.045, y * 0.045) for x, y in pts][::-1], 0.018, (0, 0.009, 0), hr, (90, 0, 0), h, 0.003)
        t0 = f1 + 9 + 5 * k
        anim(h, "location", lambda f, k=k, t0=t0: (-0.42 + 0.075 * k + 0.02 * math.sin(f * 0.3 + k), 0.05, 0.93 + 0.012 * max(0, f - t0)), 1, None)
        pop(h, t0, 7, 0.8 + 0.12 * k)
    for k in range(2):
        e = empty((0, 0, 0), "Tkt")
        m = M("TkR", (0.86, 0.26, 0.22), 0.7) if k == 0 else M("TkY", (0.94, 0.74, 0.30), 0.7)
        box((0.42, 0.19, 0.010), (0, 0, 0), m, 0.003, parent=e)
        box((0.004, 0.17, 0.012), (0.125, 0, 0), INK(), 0, parent=e)
        text("THEATRE", (-0.045, -0.005, 0.0055), 0.062, INK(), (0, 0, 0), parent=e, ext=0.001)
        text("ADMIT ONE", (-0.045, -0.060, 0.0055), 0.036, INK(), (0, 0, 0), parent=e, ext=0.001)
        text("23", (0.167, -0.014, 0.0055), 0.050, INK(), (0, 0, 90), parent=e, ext=0.001)
        t0 = f2 + 6 * k
        q = lambda f, t0=t0: ease(min(1, max(0, (f - t0) / 9)), "in")  # noqa: E731
        anim(e, "location", lambda f, k=k, q=q: (0.27 + 0.12 * k, -0.02 - 0.13 * k, 0.808 + 0.012 * k + 0.75 * (1 - q(f))), 1, None)
        anim(e, "rotation_euler", lambda f, k=k, q=q: (0.9 * (1 - q(f)), 0.5 * (1 - q(f)), math.radians(-14 + 24 * k) + 1.2 * (1 - q(f))), 1, None)
        show(e, max(1, t0 - 1))
    light("SPOT", (-0.9, -1.5, 2.6), 110, 0.3, (1.0, 0.88, 0.68), (0, 0.0, 0.82), 44, 0.8)
    cam([(1, (-0.10, -1.15, 1.72), (-0.22, 0.05, 0.86)), (f2, (0.0, -1.10, 1.68), (-0.05, 0.03, 0.86)), (N, (0.10, -1.0, 1.60), (0.08, 0.0, 0.84))], 30, "s")


@sc("c13")
def c13(N):
    """the prime minister gets the telegram, reads it, and a big fish jumps past with the letter in its mouth"""
    f1, f2, f3 = fr("gets") - 2, fr("mincemeat") - 2, fr("rod") - 2
    MC.warroom(N, (0.44, 0.34, 0.24))
    light("AREA", (-1.6, -2.4, 2.6), 120, 1.4, (1.0, 0.90, 0.74), (0, 0.9, 1.2))
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    r = random.Random(9)
    for z in (0.75, 1.30, 1.85, 2.40):                                       # bookcase behind him
        box((3.2, 0.36, 0.05), (1.0, 3.18, z), wd, 0.005)
        x = -0.55
        while x < 2.5:
            w, h = r.uniform(0.05, 0.12), r.uniform(0.28, 0.42)
            c = ((0.42, 0.14, 0.10), (0.22, 0.28, 0.20), (0.50, 0.36, 0.18), (0.18, 0.20, 0.34))[r.randrange(4)]
            box((w, 0.26, h), (x + w / 2, 3.14, z + 0.025 + h / 2), M(f"Bk{c}", c, 0.7), 0.006)
            x += w + 0.008
    frame(1.15, 0.85, (-1.75, 3.36, 1.75), 0, T5 + "/deed.png") if False else None
    box((1.5, 0.08, 1.5), (-1.75, 3.36, 1.85), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.02)
    box((1.34, 0.10, 1.34), (-1.75, 3.34, 1.85), EM("Morn", (0.72, 0.88, 1.0), 1.2), 0)
    for q in (-0.22, 0.22):
        box((0.04, 0.12, 1.34), (-1.75 + q, 3.33, 1.85), M("FrW", (0.95, 0.94, 0.90), 0.6), 0)
    desk((0, 0.45, 0), 0, 2.3, 1.0, 0.78)
    lathe([(0.0, 0), (0.09, 0), (0.10, 0.02), (0.02, 0.05), (0.016, 0.26), (0.0, 0.26)], (0.78, 0.5, 0.78), G(), (0, 0, 0), None, 28)
    lathe([(0.10, 0.34), (0.17, 0.20), (0.165, 0.20), (0.095, 0.335)], (0.78, 0.5, 0.78), EM("LmpS", (1.0, 0.82, 0.50), 1.6), (0, 0, 0), None, 36, cap=False)
    C = suit("Wsc", (0.09, 0.09, 0.11), dict(nose=0.1, nosew=0.6, jaw=1.4, cheeks=1.6, chin=0.7, brow=0.5, smile=0.4), "bowler", (0.05, 0.05, 0.06), texd="suit_black", hair=(0.62, 0.60, 0.58), hair_style="receding", belly=1.5)
    c0, eL = C.hc()
    ci = [(c0 + CA.V3(0.028, -0.115, -0.085), (0.010, 0.030, 0.010), 0), (c0 + CA.V3(0.034, -0.155, -0.088), (0.010, 0.026, 0.010), 0)]
    C.blobs(ci, "head", M("Cgr", (0.30, 0.16, 0.08), 0.8), "cigar", 12)
    C.blobs([(c0 + CA.V3(0.038, -0.182, -0.090), (0.009, 0.008, 0.009), 0)], "head", EM("CgE", (1.0, 0.35, 0.08), 2.0), "cigarE", 10)
    rd = ((0.05, 0.42, 1.20), 1.0, (-0.45, 0.25, 0.85), (-0.6, -0.8, 0.0))
    sq = [(1, "table"), (f1 + 8, rd), (N - 22, rd)]
    act(C, N, (0.10, 1.28), 0, sq, [(1, "table"), (f3 + 10, "chest")], look=lambda f: (lerp(lerp((-1.0, 0.9, 1.4), (0.05, 0.6, 1.20), S2(f, f1 + 4, f1 + 14)), (0.0, -5, 1.62), S2(f, f3 + 18, f3 + 28)), 0.95), start=4)
    A = MC.officer(0)
    gv = [(1, "give"), (f1 + 12, "down"), (f1 + 26, "salute")]
    act(A, N, (-0.92, 1.10), 62, "down", gv[:1] + [(f1 + 14, "down")], look=lambda f: ((0.1, 1.0, 1.55), 0.95), start=6)
    p = empty((0, 0, 0), "Tlg")
    box((0.40, 0.006, 0.28), (0, 0.004, 0), M("TlgP", (0.93, 0.86, 0.66), 0.9), 0.001, parent=p)
    text("TELEGRAM", (0, -0.0006, 0.088), 0.040, INK(), (90, 0, 0), parent=p, ext=0.0006)
    a_ = text("MINCEMEAT SWALLOWED", (0, -0.0006, 0.015), 0.032, INK(), (90, 0, 0), parent=p, ext=0.0006)
    b_ = text("ROD, LINE AND SINKER.", (0, -0.0006, -0.050), 0.032, INK(), (90, 0, 0), parent=p, ext=0.0006)
    show(a_, f2)
    show(b_, f3)
    k = lambda f: S2(f, f1 + 2, f1 + 16)  # noqa: E731
    z = lambda f: S2(f, f2 - 10, f2 + 2) * (1 - S2(f, N - 26, N - 14))  # noqa: E731
    anim(p, "location", lambda f: lerp(lerp((-0.55, 0.72, 1.13), (0.0, 0.72, 1.26), k(f)), (0.06, -0.14, 1.375), z(f)), 1, None)
    anim(p, "rotation_euler", lambda f: (math.radians(-8), 0, 0.5 * (1 - k(f)) + 0.02 * math.sin(f * 0.1)), 1, None)
    fs = empty((0, 0, 0), "Fsh")                                             # the fish that swallowed it all
    fm = noise_mat("FshM", (0.30, 0.52, 0.66), (0.55, 0.74, 0.80), 5, 0.25, 0.6, 0.2, 40, coat=0.8)
    prof = [(0.0, -0.40), (0.09, -0.36), (0.155, -0.22), (0.175, -0.05), (0.15, 0.14), (0.085, 0.32), (0.035, 0.42), (0.0, 0.43)]
    lathe(prof, (0, 0, 0), fm, (0, 90, 0), fs, 36, sx=1.25, sy=0.62, sub=1)
    for s in (-1, 1):
        sphere(0.034, (-0.27, s * 0.070, 0.055), M("EyW", (0.97, 0.97, 0.95), 0.2, coat=1), fs, 18)
        sphere(0.018, (-0.285, s * 0.092, 0.060), M("EyB", (0.02, 0.02, 0.02), 0.1, coat=1), fs, 14)
    extrude([(0.36, 0.0), (0.62, 0.20), (0.56, 0.0), (0.62, -0.20)], 0.016, (0, 0.008, 0), fm, (90, 0, 0), fs, 0.002)
    extrude([(-0.10, 0.19), (0.06, 0.33), (0.18, 0.15)][::-1], 0.014, (0, 0.007, 0), fm, (90, 0, 0), fs, 0.002)
    box((0.15, 0.004, 0.10), (-0.45, 0, -0.02), M("TlgP", (0.93, 0.86, 0.66), 0.9), 0, (0, 18, 0), fs)
    ln = empty((0, 0, 0), "Lin")
    tube([(0, 0, 0), (0.0, 0, 3.4)], 0.004, M("LnW", (0.9, 0.9, 0.88), 0.4), ln, 6)
    t0 = f3 + 2
    go = lambda f: (0.55, 0.10, 0.55 + 1.05 * math.sin(math.pi * min(1, max(0, (f - t0) / 30)) ** 0.8))  # noqa: E731
    anim(fs, "location", go, 1, None)
    anim(fs, "rotation_euler", lambda f: (0, math.radians(62 + 14 * math.sin(f * 0.7)), 0.25 * math.sin(f * 0.8)), 1, None)
    anim(ln, "location", lambda f: tuple(a + b for a, b in zip(go(f), (-0.20, 0, 0.40))), 1, None)
    for o in (fs, ln):
        show(o, t0, t0 + 31)
    cam([(1, (0.3, -2.6, 1.70), (-0.15, 0.9, 1.25)), (f1 + 8, (0.15, -2.1, 1.60), (0.0, 0.9, 1.28)), (f2, (0.06, -0.74, 1.42), (0.06, 0.4, 1.34)), (f3 - 2, (0.06, -0.76, 1.42), (0.06, 0.4, 1.34)), (f3 + 14, (0.15, -1.45, 1.58), (0.18, 0.8, 1.38)), (N, (0.10, -1.05, 1.62), (0.10, 1.0, 1.52))], 29, "s")


@sc("p4")
def p4(N):
    """coupons fly over the map from Europe to America and turn into money"""
    f1, f2, f3 = fr("europe") - 4, fr("swap") - 4, fr("america") - 6
    PZ.poffice(N) if False else None
    inside(N, 0.42, (1.0, 0.94, 0.86))
    room(7.2, 7, 3.2, M("WallP", (0.72, 0.60, 0.40), 0.8, 0.1), wood("LoF", (0.34, 0.21, 0.12), (0.50, 0.33, 0.20), 0.5, 0.2), None, None, -3.4)
    light("AREA", (-1.8, -2.4, 3.0), 150, 1.6, (1.0, 0.92, 0.78), (0, 0.4, 0.8))
    light("AREA", (2.6, -1.6, 2.6), 60, 1.4, (0.82, 0.90, 1.0), (0, 0.4, 0.8))
    h, w, d, k, lo, la = 0.80, 3.1, 1.55, 0.0265, -42.0, 45.0
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    box((w + 0.12, d + 0.12, 0.09), (0, 0.3, h - 0.045), wd, 0.012)
    for sx in (-1, 1):
        for sy in (-1, 1):
            box((0.10, 0.10, h - 0.08), (sx * (w / 2 - 0.05), 0.3 + sy * (d / 2 - 0.05), (h - 0.08) / 2), wd, 0.01)
    card(w, d, _mat("MpSea", lambda: noise_mat("MpSea", (0.20, 0.40, 0.50), (0.30, 0.52, 0.60), 3, 0.5, 0.3, 0.1, 9)), (0, 0.3, h + 0.002), (0, 0, 0))
    from j5 import clip
    c = math.cos(math.radians(la))
    n0 = set(bpy.data.objects)
    relief(["United States of America", "Canada"], lo, la, k, 0.035, M("AmG", (0.36, 0.60, 0.40), 0.8), None, (0, 0.3, h), 3.0)
    relief(["Ireland", "United Kingdom", "Portugal", "Spain", "France", "Belgium", "Netherlands", "Luxembourg", "Germany", "Switzerland", "Italy", "Austria", "Denmark", "Norway", "Sweden", "Poland", "Czech Republic", "Czechia", "Slovakia", "Hungary", "Morocco", "Algeria", "Tunisia", "Slovenia", "Croatia"], lo, la, k, 0.035, M("EuO", (0.90, 0.66, 0.34), 0.8), None, (0, 0.3, h), 0.6)
    lm = list(set(bpy.data.objects) - n0)
    q0 = empty((0, 0.3, 0), "MapQ")
    del q0
    clip([o for o in lm], w / 2, d / 2)
    W_ = lambda lon, lat, z=0.0: ((lon - lo) * c * k, 0.3 + (lat - la) * k, h + 0.04 + z)  # noqa: E731
    A, B = W_(8, 46), W_(-88, 40)
    lw = M("LblW", (0.95, 0.93, 0.88), 0.5)
    t = text("EUROPE", (A[0], A[1] - 0.40, A[2] + 0.004), 0.15, lw, (52, 0, 0), ext=0.008)
    pop(t, f1, 8)
    u = text("AMERICA", (B[0], B[1] - 0.46, B[2] + 0.004), 0.15, lw, (52, 0, 0), ext=0.008)
    pop(u, f3, 8)
    cm = tex("coupon.png", 0.9)
    pr = empty((A[0] - 0.02, A[1] + 0.12, A[2] + 0.36), "P1")
    text("1¢", (0, 0, 0), 0.26, RED(), (74, 0, 0), parent=pr, ext=0.02)
    pop(pr, f1 + 5, 8)
    pr2 = empty((B[0] - 0.02, B[1] + 0.12, B[2] + 0.52), "P2")
    text("6¢", (0, 0, 0), 0.40, M("GrnN", (0.06, 0.50, 0.18), 0.4, coat=0.4), (74, 0, 0), parent=pr2, ext=0.03)
    pop(pr2, f3 + 6, 9)
    r = random.Random(6)
    for j in range(9):                                                       # a stack of coupons in Europe
        o = card(0.30, 0.19, cm, (0, 0, 0), (0, 0, 0))
        x, y = A[0] + r.uniform(-0.05, 0.05), A[1] + r.uniform(-0.04, 0.04)
        t0 = f1 + 1 + 2 * j
        a0 = r.uniform(-0.4, 0.4)
        anim(o, "location", lambda f, t0=t0, x=x, y=y, j=j: (x, y, A[2] + 0.012 + 0.006 * j + 0.8 * (1 - ease(min(1, max(0, (f - t0) / 7)), "in"))), 1, None)
        o.rotation_euler.z = a0
        t1 = f2 + 3 * (8 - j)
        show(o, max(1, t0), t1)
        g = empty((0, 0, 0), "Fly")                                          # ... flies over and lands as a stamp
        card(0.30, 0.19, cm, (0, 0, 0.002), (0, 0, 0), g)
        box((0.24, 0.17, 0.003), (0, 0, -0.002), M("Stmp", (0.16, 0.52, 0.30), 0.7), 0.0005, parent=g)
        box((0.15, 0.10, 0.004), (0, 0, -0.0035), M("StmpW", (0.92, 0.90, 0.80), 0.7), 0.0005, parent=g)
        e_ = lambda f, t1=t1: ease(min(1, max(0, (f - t1) / 18)), "s")  # noqa: E731
        bx, by = B[0] + r.uniform(-0.26, 0.26), B[1] + r.uniform(-0.12, 0.12)
        anim(g, "location", lambda f, e_=e_, x=x, y=y, j=j, bx=bx, by=by: (x + (bx - x) * e_(f), y + (by - y) * e_(f), A[2] + 0.015 + 0.006 * j + 0.55 * math.sin(math.pi * e_(f))), 1, None)
        anim(g, "rotation_euler", lambda f, e_=e_, a0=a0: (math.pi * e_(f), 0, a0 + 0.5 * e_(f)), 1, None)
        show(g, t1)
    P = ponzi()
    act(P, N, (0.05, 1.62), 0, [(1, "table"), (f2, ((0.44, 0.52, 1.14), 1.0, (0.5, 0.9, -0.2), (0, 0, -1)))], [(1, ((0.40, 0.52, 1.10), 1.0, (0.3, 0.9, -0.3), (0, 0, -1))), (f2, "table"), (f3 + 8, "present")], look=lambda f: (lerp(lerp((A[0], A[1], 0.9), (B[0], B[1], 0.9), S2(f, f2 + 4, f2 + 22)), (0, -4, 1.5), S2(f, f3 + 12, f3 + 20)), 0.95), start=5)
    cam([(1, (0.7, -1.9, 1.95), (0.45, 0.65, 1.02)), (f2, (0.4, -1.95, 1.95), (0.25, 0.6, 1.02)), (N, (-0.45, -2.0, 1.9), (-0.25, 0.62, 1.04))], 28, "s")


@sc("p13")
def p13(N):
    """a pyramid of people with money, he stands on the top; big letters fall down in front"""
    f1, f2 = fr("name") - 4, fr("ponzi") - 6
    PZ.boston(N, end=True)
    m = flat_mat("PyrG", (0.20, 0.56, 0.30), 0.55, 0.25)
    H, Y = 0.78, 4.6
    for k, w in enumerate((6.4, 4.4, 2.5)):
        box((w, w * 0.62, H), (0, Y, H * k + H / 2), m, 0.02)
        box((w + 0.10, w * 0.62 + 0.10, 0.06), (0, Y, H * (k + 1) - 0.02), G(), 0.01)
    ms = []
    for k in range(6):
        p = PZ.bostonian(k, f"Py{k}", smile=0.9)
        s = ("up", "shrug", "present", "up", "chest", "hips")[k]
        ms.append(stander(p, 0, s, ("up", "shrug", "waist", "up", "present", "up")[k], look=(0.3 * (k - 3), -5, 2.0), start=2 + 2 * k))
    r = random.Random(4)
    j = 0
    for k, (w, n) in enumerate(((6.4, 8), (4.4, 5))):
        for i in range(n):
            x = -(w - 0.7) / 2 + (w - 0.7) * i / (n - 1)
            e = stand(ms[(j * 5 + k) % 6], (x, Y - w * 0.31 + 0.34, H * (k + 1)), r.uniform(-12, 12))
            a = r.uniform(0, 6)
            z = H * (k + 1)
            x_, y_ = x, Y - w * 0.31 + 0.34
            anim(e, "location", lambda f, a=a, z=z, x_=x_, y_=y_: (x_, y_, z + 0.07 * max(0, math.sin(f * 0.45 + a))), 1, None)
            j += 1
    P = ponzi()
    act(P, N, (0, 0), 0, [(1, "present"), (f2, "up")], [(1, "present"), (f2, "up")], look=lambda f: ((0.8 * math.sin(f * 0.07), -8, 1.2), 0.9), start=4)
    e = empty((0, Y - 0.2, 3 * H), "Tp")
    e.scale = (1.15,) * 3
    P.ob.parent = e
    for i in range(3):
        for q in range(5):
            for s in (-1, 1):
                bundle((s * (0.70 + 0.02 * i), Y - 0.4 + 0.16 * i, 3 * H + 0.0238 * q), 0, 1.7)
    X = {}
    for w_, z0, t0, sz in (("PONZI", 1.28, f2, 1.35), ("SCHEME", 0.18, fr("scheme") - 4, 1.05)):
        o = text(w_, (0, 0, 0), sz, RED(), (90, 0, 0), ext=0.10)
        t0 = max(2, t0)
        anim(o, "location", lambda f, z0=z0, t0=t0: (0, 0.9, z0 + 6.0 * (1 - ease(min(1, max(0, (f - t0) / 7)), "in"))), 1, None)
        show(o, max(1, t0 - 1))
        X[w_] = t0 + 7
    for k in range(26):                                                      # banknotes rain
        o = card(0.31, 0.135, note_mat(), (0, 0, 0), (0, 0, 0))
        x, y, a, z0 = r.uniform(-4, 4), r.uniform(1.2, 5), r.uniform(0, 6), r.uniform(3, 8)
        anim(o, "location", lambda f, x=x, y=y, a=a, z0=z0: (x + 0.35 * math.sin(f * 0.09 + a), y, z0 - 0.045 * f), 1, None)
        anim(o, "rotation_euler", lambda f, a=a: (0.9 * math.sin(f * 0.13 + a), 0.8 * math.cos(f * 0.11 + a), a + 0.03 * f), 1, None)
    cam([(1, (1.6, -4.2, 2.4), (0, Y, 2.35)), (f1, (0.8, -4.6, 1.9), (0, Y, 2.1)), (N, (0.0, -5.4, 1.5), (0, 3.0, 1.75))], 28, "s")
    for t0 in X.values():
        shake(t0, 8, 0.03)


@sc("m10")
def m10(N):
    """a brick of a book lands on the desk and its pages run"""
    f1, f2 = fr("guidebook") - 5, fr("three") - 2
    MG.landoffice(N)
    P = macg(hatted=True)
    act(P, N, (0, 1.80), 0, [(1, "present"), (f1 - 2, "table"), (f2 + 4, "present")], [(1, "present"), (f1 - 2, "table"), (f2 + 8, "hips")], look=lambda f: (lerp((0.3, -4, 1.6), (0, 0.6, 1.0), S2(f, f1 - 6, f1 + 2) * (1 - S2(f, f2 + 8, f2 + 16))), 0.95), start=4)
    e = empty((0, 0, 0), "Gbk")
    gc = M("GbC", (0.10, 0.36, 0.22), 0.5, 0.4, coat=0.3)
    w, d, h = 0.62, 0.80, 0.30
    box((w, d, 0.025), (0, 0, 0.0125), gc, 0.006, parent=e)
    box((w - 0.03, d - 0.04, h), (0.006, 0, 0.025 + h / 2), M("PgW", (0.94, 0.91, 0.83), 0.9), 0.004, parent=e)
    for k in range(14):
        box((w - 0.024, d - 0.034, 0.0022), (0.006, 0, 0.040 + 0.0205 * k), M("PgL", (0.74, 0.70, 0.60), 0.9), 0, parent=e)
    extrude([(-w / 2 + 0.012 - 0.055 * math.sin(a), 0.025 + h / 2 - (h + 0.05) / 2 * math.cos(a)) for a in np.linspace(0, math.pi, 17)], d, (0, d / 2, 0), gc, (90, 0, 0), e, 0.002)
    lid = empty((-w / 2, 0, 0.025 + h), "Cov", e)
    box((w, d, 0.025), (w / 2, 0, 0.0125), gc, 0.006, parent=lid)
    text("SKETCH", (w / 2, 0.14, 0.026), 0.115, G(), (0, 0, 0), parent=lid, ext=0.002)
    text("OF", (w / 2, 0.02, 0.026), 0.075, G(), (0, 0, 0), parent=lid, ext=0.002)
    text("POYAIS", (w / 2, -0.15, 0.026), 0.135, G(), (0, 0, 0), parent=lid, ext=0.002)
    op = lambda f: S2(f, f2 - 2, f2 + 9)  # noqa: E731
    anim(lid, "rotation_euler", lambda f: (0, -math.radians(158) * op(f), 0), 1, None)
    for k in range(9):                                                       # the pages run
        q = empty((-w / 2 + 0.012, 0, 0.026 + h - 0.0006 * k), "Pgr", e)
        card(w - 0.04, d - 0.05, M("PgW", (0.94, 0.91, 0.83), 0.9) if k % 2 else tex("page.png", 0.9), ((w - 0.04) / 2, 0, 0), (0, 0, 0), q)
        t0 = f2 + 7 + 3.0 * k
        anim(q, "rotation_euler", lambda f, t0=t0, k=k: (0, -math.radians(150 - 2 * k) * S2(f, t0, t0 + 8), 0), 1, None)
    fall = lambda f: ease(min(1, max(0, (f - f1) / 7)), "in")  # noqa: E731
    anim(e, "location", lambda f: (0.06, 0.78, 0.80 + 1.5 * (1 - fall(f))), 1, None)
    e.rotation_euler = (0, 0, math.radians(-6))
    show(e, max(1, f1 - 1))
    t = text("355 PAGES", (0.0, 0.46, 1.62), 0.24, RED(), (90, 0, 0), ext=0.02)
    t.location = (0.0, 1.15, 1.93)
    pop(t, f2 + 8, 8)
    cam([(1, (0.6, -2.3, 1.75), (0, 1.1, 1.40)), (f1 + 6, (0.35, -1.5, 1.95), (0.02, 0.95, 1.18)), (N, (0.1, -1.55, 2.05), (0.0, 1.0, 1.26))], 28, "s")
    shake(f1 + 7, 9, 0.035)


@sc("m21")
def m21(N):
    """the same prince, the same flag, another street: Paris"""
    f1, f2 = fr("moved") - 2, fr("tried") - 4
    day(N, (52, 0, -42), 2.6, (0.44, 0.64, 0.90), (0.94, 0.93, 0.90), 0.62)
    street5("paris", 6.4, -3, 44, (3, 4), "eave", 7)
    clouds5(5, 90, 26, 100, 4, 15, 0.9)
    P = macg(hatted=True)
    act(P, N, (-0.15, 1.35), 0, [(1, "hips"), (f2, "present")], [(1, "hips"), (f2, "present")], look=lambda f: ((0.9 * math.sin(f * 0.10), -4, 1.6), 0.95), start=4)
    e = root((0, 0.55, 0), 0)                                                # his new stall
    wd = wood("KtT", (0.56, 0.38, 0.22), (0.72, 0.52, 0.32), 0.6, 0.1)
    box((2.3, 0.62, 0.06), (0, 0, 0.86), wd, 0.01, parent=e)
    box((2.2, 0.05, 0.78), (0, -0.26, 0.44), M("StlB", (0.16, 0.28, 0.52), 0.7), 0.008, parent=e)
    text("POYAIS", (0, -0.295, 0.33), 0.32, M("LblW", (0.95, 0.93, 0.88), 0.5), (90, 0, 0), parent=e, ext=0.01)
    for sx in (-1, 1):
        cyl(0.03, 2.5, (sx * 1.12, 0.1, 1.25), wd, parent=e, n=14)
    aw = [M("AwR", (0.80, 0.14, 0.14), 0.85), M("AwW", (0.95, 0.94, 0.90), 0.85)]
    for k in range(8):
        box((0.30, 0.95, 0.03), (-1.05 + 0.30 * k, -0.18, 2.50), aw[k % 2], 0.004, (16, 0, 0), e)
    for k in range(3):
        box((0.20, 0.28, 0.05 + 0.03 * k), (-0.82 + 0.26 * k, -0.02, 0.91 + 0.015 * k), M("GbC", (0.10, 0.36, 0.22), 0.5, 0.4, coat=0.3), 0.005, (0, 0, 6 * k), e)
    for k in range(4):
        bundle((0.55 + 0.17 * (k % 2), -0.04 + 0.09 * (k // 2), 0.89), 5 * k, 1.1, e)
    fg = flagpole((1.55, 0.75, 0), 2.9, 1.1, None, (0.95, 0.95, 0.93), cross=(0.08, 0.48, 0.22), amp=0.11, N=N)
    pop(fg, f1, 10)
    tr = root((-1.9, 1.2, 0), 0)                                             # the flag of France of the time after 1830 is well known: here a plain sign says it
    sign5("PARIS", (0, 0, 0), 8, 1.05, 0.42, (0.10, 0.26, 0.52), (0.95, 0.94, 0.90), 0.27, 1.55, parent=tr)
    for k in range(3):
        p = MG.londoner(k + 1, f"Prs{k}")
        act(p, N, ((-1.45, 1.10, 1.75)[k], (-0.75, -0.95, -0.45)[k]), (155, 206, 218)[k], [(1, "down"), (f2 + 10 + 4 * k, ("up", "point", "chin")[k])], "down", look=(0, 1.3, 1.6), start=2 + 2 * k)
    cam([(1, (1.7, -4.4, 2.1), (0, 0.8, 1.45)), (f2, (0.7, -3.7, 1.95), (0, 0.9, 1.42)), (N, (0.25, -3.2, 1.95), (0, 1.0, 1.50))], 29, "s")


@sc("s7")
def s7(N):
    """a couple in a kitchen of 1957 looks at the strangest thing they have ever been served"""
    f1, f2, f3 = fr("spaghetti") - 3, fr("exotic") - 2, fr("can") - 6
    inside(N, 0.52, (1.0, 0.95, 0.88))
    room(6, 6, 2.9, M("WallK", (0.90, 0.80, 0.56), 0.8, 0.1), wood("KitF", (0.52, 0.34, 0.20), (0.66, 0.46, 0.29), 0.5, 0.2), None, None, -3.0)
    box((1.5, 0.08, 1.2), (-1.4, 2.94, 1.75), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.02)
    box((1.32, 0.10, 1.02), (-1.4, 2.92, 1.75), EM("Morn", (0.72, 0.88, 1.0), 1.4), 0)
    box((0.05, 0.12, 1.02), (-1.4, 2.91, 1.75), M("FrW", (0.95, 0.94, 0.90), 0.6), 0)
    box((1.9, 0.45, 0.9), (1.5, 2.7, 0.45), M("KitC", (0.55, 0.72, 0.66), 0.5), 0.02)
    box((1.94, 0.49, 0.04), (1.5, 2.7, 0.92), M("FrW", (0.95, 0.94, 0.90), 0.6), 0.008)
    light("AREA", (-1.8, -2.4, 2.7), 130, 1.4, (1.0, 0.93, 0.80), (0, 0.3, 1.0))
    light("AREA", (2.2, -1.6, 2.2), 45, 1.4, (0.80, 0.90, 1.0), (0, 0.3, 1.0))
    table5((0, 0.05, 0), 0.92, 0.74, cloth=(0.34, 0.52, 0.72))
    A = suit("Hus", (0.30, 0.31, 0.33), dict(nose=0.9, cheeks=0.5, brow=0.8, smile=-0.5), texd="suit_grey", hair=(0.24, 0.14, 0.07), hair_style="receding", beard="moustache", glasses=True)
    B = lady("Wif", (0.74, 0.26, 0.28), (0.74, 0.26, 0.28), (0.50, 0.30, 0.12))
    for k, (p, x) in enumerate(((A, -0.62), (B, 0.62))):
        chair5((x, 1.02, 0), 0, col=(0.30, 0.44, 0.40))
        sit(p, N, (x, 0.96), 8 if k else -8, 0.46, 4 + 3 * k, look=lambda f, x=x: (lerp((0, 0.0, 0.88), (-1.5 * x, 0.9, 1.25), S2(f, f2, f2 + 8) * (1 - S2(f, f2 + 24, f2 + 32))), 1.0), hands=((x - 0.24, 0.42, 0.78), (x + 0.24, 0.42, 0.78)))
    pl = empty((0, -0.10, 0.745), "Plt")
    lathe([(0.0, 0.004), (0.17, 0.004), (0.25, 0.030), (0.252, 0.036), (0.17, 0.012), (0.0, 0.010)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), pl, 48)
    ps = M("Pasta", PASTA, 0.45, coat=0.25)
    r = random.Random(5)
    for k in range(46):                                                      # a heap of spaghetti
        a, q, z = r.uniform(0, 6.28), r.uniform(0.02, 0.10), r.uniform(0.02, 0.085)
        tube(crv([(q * math.cos(a + 0.9 * i) * (1 + 0.25 * math.sin(i * 2 + k)), q * math.sin(a + 0.9 * i), z * (1 - q * 3.5) + 0.012 * math.sin(i + k)) for i in range(6)], 4), 0.0055, ps, pl, 6)
    lathe([(0.0, 0.105), (0.04, 0.098), (0.065, 0.070), (0.05, 0.062)], (0, 0, 0), M("Sce", (0.76, 0.10, 0.04), 0.15, coat=0.9), (0, 0, 0), pl, 24)
    wig = lambda f: 1 + 0.05 * math.sin(f * 0.9) * max(0, 1 - abs(f - f2 - 6) / 14)  # noqa: E731
    anim(pl, "scale", lambda f: (1, 1, wig(f)), 1, None)
    fk = empty((0, 0, 0), "Frk")
    tube([(0, 0, 0.006), (0.0, 0.05, 0.016), (0.0, 0.12, 0.014), (0.0, 0.22, 0.008)], 0.007, ST(0.2), fk, 8)                  # lies flat beside the plate
    box((0.044, 0.012, 0.007), (0, 0, 0.006), ST(0.2), 0.002, parent=fk)
    for i in range(4):
        tube([(0.012 * (i - 1.5), 0, 0), (0.012 * (i - 1.5), -0.055, 0.004)], 0.0028, ST(0.2), fk, 6)
    fk.location = (-0.335, 0.02, 0.747)
    fk.rotation_euler = (0, 0, math.radians(172))
    t = empty((0, 0, 0), "Tin")
    lathe([(0.0, 0.006), (0.148, 0.006), (0.158, 0.0), (0.158, 0.016), (0.150, 0.022), (0.150, 0.34), (0.158, 0.350), (0.158, 0.364), (0.146, 0.364), (0.0, 0.356)], (0, 0, 0), ST(0.22), (0, 0, 0), t, 64, cap=False)
    lathe([(0.1515, 0.045), (0.1515, 0.318)], (0, 0, 0), M("TinR", (0.80, 0.08, 0.07), 0.4, coat=0.4), (0, 0, 0), t, 64, cap=False)
    lathe([(0.1525, 0.13), (0.1525, 0.245)], (0, 0, 0), M("TinW", (0.95, 0.92, 0.82), 0.5), (0, 0, 0), t, 64, cap=False)
    s_ = "SPAGHETTI"
    for i, ch in enumerate(s_):
        a = math.radians(-90 + (i - (len(s_) - 1) / 2) * 11.5)
        text(ch, (0.1545 * math.cos(a), 0.1545 * math.sin(a), 0.166), 0.054, M("TinR", (0.80, 0.08, 0.07), 0.4, coat=0.4), (90, 0, math.degrees(a) + 90), parent=t, ext=0.0008)
    t.scale = (0.92,) * 3
    dn = lambda f: ease(min(1, max(0, (f - f3) / 8)), "in")  # noqa: E731
    anim(t, "location", lambda f: (0.46, -0.30, 0.745 + 1.1 * (1 - dn(f))), 1, None)
    show(t, max(1, f3 - 1))
    cam([(1, (0.5, -2.5, 1.62), (0, 0.5, 1.04)), (f1, (0.15, -1.75, 1.45), (0, 0.45, 1.02)), (f3, (0.10, -1.65, 1.38), (0.08, 0.3, 0.98)), (N, (0.30, -1.32, 1.18), (0.26, 0.1, 0.94))], 30, "s")
    shake(f3 + 8, 6, 0.012)


@sc("z6")
def z6(N):
    """a pram rolls up to the phone; the price tag says PAYMENT"""
    f1 = fr("first") - 4
    ZF.sky(N)
    ZF.phone6((-0.72, 0.25, 0.02), 2.35, None, None, "frame*-0.02", rz=10)
    e = empty((0, 0, 0), "Prm")
    nv = M("PrmN", (0.10, 0.18, 0.40), 0.45, 0.4, coat=0.4)
    V, F, n, m_ = [], [], 40, 14                                             # tub
    for i in range(m_ + 1):
        t = i / m_
        for j in range(n):
            a = 2 * math.pi * j / n
            q = math.sin(t * math.pi / 2) ** 0.6
            V.append((0.50 * q * math.cos(a), 0.27 * q * math.sin(a), 0.62 + 0.34 * t ** 1.6))
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m_) for j in range(n)]
    mesh("Tub", V, F, nv, parent=e, solid=0.02)
    tube([(0.51 * math.cos(a), 0.28 * math.sin(a), 0.965) for a in np.linspace(0, 2 * math.pi, 49)[:-1]], 0.018, G(), e, 10, closed=True)
    V, F = [], []                                                            # hood
    for i in range(13):
        b = math.radians(90 * i / 12)
        for j in range(17):
            a = math.pi * j / 16
            V.append((0.10 + 0.42 * math.sin(b) * 1.0, 0.285 * math.cos(a) * (0.55 + 0.45 * math.cos(b * 0.6)), 0.965 + 0.44 * math.sin(a) * (0.35 + 0.65 * math.cos(b * 0.75))))
    F = [(i * 17 + j, i * 17 + j + 1, (i + 1) * 17 + j + 1, (i + 1) * 17 + j) for i in range(12) for j in range(16)]
    mesh("Hood", V, F, nv, parent=e, solid=0.015)
    wh = M("Blk", (0.03, 0.03, 0.035), 0.2, coat=1)
    W_ = []
    for x in (-0.30, 0.30):
        for y in (-0.27, 0.27):
            q = empty((x, y, 0.22), "Whl", e)
            tube([(0.21 * math.cos(a), 0, 0.21 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 41)[:-1]], 0.016, wh, q, 8, closed=True)
            for k in range(6):
                a = math.pi * k / 3
                tube([(0, 0, 0), (0.20 * math.cos(a), 0, 0.20 * math.sin(a))], 0.006, ST(0.2), q, 6)
            sphere(0.03, (0, 0, 0), G(), q, 14)
            W_.append(q)
        tube([(x, -0.27, 0.22), (x, 0.27, 0.22)], 0.012, ST(0.2), e, 8)
        tube(crv([(x, 0, 0.22), (x * 1.15, 0, 0.45), (x * 0.7, 0, 0.64)], 4), 0.016, ST(0.2), e, 8)
    tube(crv([(-0.48, 0, 0.93), (-0.74, 0, 1.02), (-0.86, 0, 1.10)], 4), 0.014, ST(0.2), e, 8)
    tube([(-0.86, -0.20, 1.10), (-0.86, 0.20, 1.10)], 0.018, wh, e, 10)
    sk = M("BbS", (0.92, 0.68, 0.55), 0.5, coat=0.1)                         # the first-born: a round head with a curl and a dummy
    b = empty((0.16, -0.03, 1.02), "Bby", e)
    sphere(0.135, (0, 0, 0.05), sk, b, 32, 1, 0.98, 1.0)
    for s in (-1, 1):
        sphere(0.016, (s * 0.045 - 0.03, -0.122, 0.065), M("EyB", (0.02, 0.02, 0.02), 0.1, coat=1), b, 14)
        sphere(0.026, (s * 0.075 - 0.03, -0.108, 0.022), M("Chk", (0.95, 0.52, 0.48), 0.6), b, 14, 1, 0.4, 0.8)
        sphere(0.030, (s * 0.132, 0, 0.05), sk, b, 14, 0.5, 0.8, 1)
    tube(crv([(0, -0.02, 0.185), (0.02, -0.04, 0.225), (-0.015, -0.05, 0.235), (-0.02, -0.03, 0.205)], 5), 0.008, M("Crl", (0.42, 0.24, 0.10), 0.7), b, 8)
    cyl(0.034, 0.014, (-0.03, -0.140, 0.008), M("DmB", (0.20, 0.60, 0.86), 0.3, coat=0.5), (90, 0, 0), b, 24)
    tube([(-0.03 + 0.020 * math.cos(a), -0.158, 0.008 + 0.020 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 21)[:-1]], 0.005, M("DmB", (0.20, 0.60, 0.86), 0.3, coat=0.5), b, 6, closed=True)
    sphere(0.24, (0.02, 0, 0.955), M("Blk5", (0.94, 0.90, 0.78), 0.9), e, 28, 1.75, 1.05, 0.36)
    anim(b, "rotation_euler", lambda f: (0, 0.12 * math.sin(f * 0.22), 0.25 * math.sin(f * 0.13)), 1, None)
    xs = lambda f: 0.86 + 2.6 * (1 - ease(min(1, max(0, (f - 1) / 20)), "s"))  # noqa: E731
    anim(e, "location", lambda f: (xs(f), -0.35, 0.02 + 0.008 * abs(math.sin(f * 0.8)) * (1 - S2(f, 14, 21))), 1, None)
    for q in W_:
        anim(q, "rotation_euler", lambda f: (0, xs(f) / 0.225, 0), 1, None)
    g = empty((-0.18, -0.30, 0.93), "Tag", e)                                # price tag on a string
    tube([(0, 0, 0), (0.02, -0.02, -0.12)], 0.004, INK(), g, 6)
    extrude([(-0.24, -0.34), (0.24, -0.34), (0.24, -0.18), (0.14, -0.11), (-0.10, -0.11), (-0.24, -0.18)], 0.012, (0, 0, 0), M("TagY", (0.98, 0.80, 0.20), 0.6), (90, 0, 0), g, 0.002)
    text("PAYMENT", (0, -0.0145, -0.285), 0.092, RED(), (90, 0, 0), parent=g, ext=0.002)
    anim(g, "rotation_euler", lambda f: (0, 0.18 * math.sin(f * 0.25) * math.exp(-max(0, f - f1) / 26), 0), 1, None)
    pop(g, f1, 9)
    cam([(1, (0.9, -4.4, 1.45), (0.25, 0, 1.05)), (N, (0.45, -3.1, 1.35), (0.28, 0, 0.98))], 31, "s")


@sc("d16")
def d16(N):
    """a revolving stage: on one side he is a monk, on the other a professor"""
    f1 = fr("college") - 8
    studio(N, (0.05, 0.045, 0.06), None, True, 0.4)
    light("SPOT", (-1.6, -3.4, 4.2), 1100, 0.5, (1.0, 0.90, 0.74), (0, -0.9, 1.1), 46, 0.6)
    light("AREA", (2.6, -2.6, 2.4), 70, 1.4, (0.78, 0.86, 1.0), (0, -0.8, 1.1))
    e = empty((0, 0, 0), "Rev")
    cyl(2.3, 0.14, (0, 0, 0.07), wood("StgW", (0.30, 0.16, 0.08), (0.46, 0.28, 0.15), 0.4, 0.3), parent=e, n=96, bevel=0.02)
    tube([(2.31 * math.cos(a), 2.31 * math.sin(a), 0.10) for a in np.linspace(0, 2 * math.pi, 97)[:-1]], 0.022, G(), e, 8, closed=True)
    st = _mat("ChpS", lambda: stone_mat("ChpS", (0.62, 0.56, 0.46), (0.52, 0.46, 0.37), (0.80, 0.36), 0.7, 0.4))
    box((4.0, 0.10, 2.9), (0, -0.07, 0.14 + 1.45), st, 0.01, parent=e)
    box((4.0, 0.10, 2.9), (0, 0.07, 0.14 + 1.45), M("WallT", (0.34, 0.46, 0.50), 0.85, 0.1), 0.01, parent=e)
    # abbey side
    cs = ((0.90, 0.16, 0.14), (0.16, 0.36, 0.80), (0.96, 0.76, 0.16), (0.16, 0.60, 0.34))
    q = empty((-1.05, -0.13, 2.0), "Wdw", e)
    for i in range(3):
        for j in range(5):
            if j == 4 and i != 1:
                continue
            box((0.20, 0.02, 0.24), (0.215 * (i - 1), 0, 0.255 * (j - 2)), EM(f"Gls{(i * 3 + j) % 4}", cs[(i * 3 + j) % 4], 1.5), 0, parent=q)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    for sz, lc in (((0.09, 0.06, 0.95), (1.15, -0.15, 2.05)), ((0.55, 0.06, 0.09), (1.15, -0.15, 2.25))):
        box(sz, lc, wd, 0.008, parent=e)
    for x in (-1.45, 1.55):
        lathe([(0.13, 0), (0.14, 0.03), (0.03, 0.08), (0.025, 0.95), (0.06, 1.0), (0.07, 1.03), (0.0, 1.03)], (x, -0.75, 0.14), G(), (0, 0, 0), e, 24)
        cyl(0.022, 0.26, (x, -0.75, 1.30), M("Candle", (0.95, 0.93, 0.86), 0.6), parent=e, n=14)
        sphere(0.016, (x, -0.75, 1.46), EM("Flame5", (1.0, 0.72, 0.30), 16), e, 12, 1, 1, 2.0)
    m = guy("DMnk", "suit", dict(cheeks=1.3, jaw=0.8, nosew=0.9, nose=0.4, chin=0.5, smile=0.5), top=("long", (0.36, 0.24, 0.15)), pants=(0.36, 0.24, 0.15), hair=(0.10, 0.07, 0.05), hair_style="short", belly=0.8, fingers=0.4)
    m.skirt((0.34, 0.23, 0.14), None, 1.06, 0.18, 0.31, 15)
    m.cape((0.30, 0.20, 0.12), 1.50, 1.28, 0.25, 10, "hood")
    pr = ((0.015, 0.26, 1.26), 1.0, (-0.05, 0.30, 0.95), (-1.0, 0, 0.1))
    act(m, N, (0, -0.95), 0, pr, pr, look=lambda f: (lerp((0, -4, 2.6), (0.2, -5, 1.6), S2(f, 16, 24)), 0.95), start=4, z=0.14)
    # classroom side (built turned round)
    T_ = empty((0, 0, 0), "Cls", e)
    T_.rotation_euler.z = math.pi
    box((2.7, 0.06, 1.35), (0.25, -0.15, 1.98), M("BrdF", (0.40, 0.25, 0.14), 0.6), 0.01, parent=T_)
    box((2.56, 0.02, 1.21), (0.25, -0.19, 1.98), M("BrdG", (0.07, 0.20, 0.15), 0.9), 0, parent=T_)
    ch = M("Chk5", (0.93, 0.93, 0.90), 0.95)
    text("E = mc²", (0.42, -0.205, 2.10), 0.40, ch, (90, 0, 0), parent=T_, ext=0.002)
    text("(maybe)", (0.62, -0.205, 1.62), 0.22, ch, (90, 0, 0), parent=T_, ext=0.002)
    box((1.1, 0.5, 0.05), (1.25, -0.95, 0.90), wd, 0.01, parent=T_)
    for sx in (-1, 1):
        box((0.06, 0.44, 0.74), (1.25 + sx * 0.5, -0.95, 0.51), wd, 0.006, parent=T_)
    for k, c in enumerate(((0.62, 0.14, 0.12), (0.16, 0.32, 0.56), (0.84, 0.62, 0.20))):
        box((0.34, 0.24, 0.06), (1.10 + 0.02 * k, -0.95, 0.955 + 0.062 * k), M(f"Bk{c}", c, 0.7), 0.006, (0, 0, 7 * k), T_)
    sphere(0.055, (1.48, -0.95, 0.98), M("Apl", (0.78, 0.06, 0.06), 0.2, coat=0.8), T_, 20, 1, 1, 0.92)
    tc = guy("DTch", "suit", dict(cheeks=1.3, jaw=0.8, nosew=0.9, nose=0.4, chin=0.5, smile=0.9), top=("jacket", "suit_tweed"), pants=(0.34, 0.27, 0.18), hair=(0.10, 0.07, 0.05), hair_style="short", belly=0.8, fingers=0.4, glasses=True)
    act(tc, N, (-0.62, -0.95), 10, [(1, "waist")], [(1, "waist"), (f1 + 12, "pointup")], look=lambda f: ((0.2, -5, 1.6), 0.95), start=7, z=0.14)
    tc.ob.parent = T_
    m.ob.parent = e
    anim(e, "rotation_euler", lambda f: (0, 0, math.pi * ease(min(1, max(0, (f - f1) / 15)), "s")), 1, None)
    for s_, x, t0, t1 in (("MONK", 0, fr("monk") - 3, f1), ("TEACHER", 0, f1 + 13, None)):
        o = text(s_, (x, -2.62, 0.02), 0.34, G(), (78, 0, 0), ext=0.02)
        pop(o, t0, 8)
        show(o, t0, t1)
    cam([(1, (0.5, -5.6, 1.75), (0, -0.6, 1.22)), (N, (-0.1, -4.9, 1.65), (0, -0.6, 1.20))], 31, "s")


@sc("o13")
def o13(N):
    """the real one looks at the real sky under Table Mountain, a cup of tea in the hand"""
    f1 = fr("idea") - 8
    day(N, (48, 0, -40), 2.8, (0.24, 0.56, 0.92), (0.88, 0.94, 0.98), 0.62)
    town.ground(((0.44, 0.50, 0.22), (0.64, 0.62, 0.32)), "Veld", 80, 0.7)
    rk = noise_mat("TblM", (0.40, 0.42, 0.50), (0.58, 0.58, 0.62), 0.10, 0.95, 0.1, 1.0, 0.5, detail=10, dist=1.5)
    town.hill([-90, -52, -40, -36, 24, 29, 40, 62, 90], [6, 13, 20, 29, 30, 27, 15, 9, 5], 110, rk, seed=6)
    town.hill([-90, -40, 0, 50, 90], [5, 9, 6, 10, 5], 80, noise_mat("Ft5", (0.30, 0.42, 0.24), (0.44, 0.54, 0.30), 0.2, detail=8), seed=8)
    clouds5(5, 100, 33, 120, 3, 18, 0.9)
    MO.telescope((1.35, 1.9, 0), 0.72, 34, 62)
    P = MO.astronomer("Her4", smile=0.9, belly=0.4)
    tea = [(1, "hold")]
    act(P, N, (-0.45, 0.5), 12, tea, [(1, "waist"), (f1, "shrug")], look=lambda f: (lerp((-3, 2, 6.5), (0.2, -5, 1.55), S2(f, f1 - 10, f1)), 0.95), start=5)
    t = empty((0, 0, 0), "Tea")
    lathe([(0.0, 0.0), (0.085, 0.004), (0.10, 0.018)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), t, 32)
    lathe([(0.022, 0.012), (0.048, 0.036), (0.058, 0.085), (0.054, 0.085), (0.044, 0.038), (0.0, 0.03)], (0, 0, 0), M("Chn", (0.95, 0.94, 0.91), 0.2, coat=0.6), (0, 0, 0), t, 32)
    held(t, "R", (-0.45, 0.5), 12, tea, (0.0, -0.10, 0.09))
    wd = noise_mat("Bark5", (0.26, 0.18, 0.11), (0.40, 0.29, 0.19), 5)
    gm = _mat("Leaf5", lambda: noise_mat("Leaf5", (0.20, 0.40, 0.12), (0.42, 0.62, 0.22), 2.4, 0.9, 0.1, 1.0, 6, dist=0.2))
    for x, y, s, k in ((-3.2, 6.0, 1.2, 3), (5.4, 9.0, 1.3, 4), (-6.5, 12.0, 1.6, 7)):
        blob_tree(x, y, s, gm, wd, k)
    q = text("?", (-0.45, 0.45, 2.02), 0.42, RED(), (90, 0, 0), ext=0.04)
    pop(q, f1 + 8, 8)
    cam([(1, (0.9, -5.2, 1.7), (0.2, 2, 2.2)), (int(N * 0.45), (0.5, -3.8, 1.6), (0.2, 1.5, 1.75)), (N, (0.0, -2.2, 1.55), (-0.25, 0.6, 1.55))], 28, "s")


SCENES = SC


# ------------------------------------------------------------------ Lustig's auction, the bribe, Capone's money; the papers climb to the top
def envel(s=1.0, name="Env"):
    """cream envelope with a wax seal, banknotes look out; front towards -y"""
    e = empty((0, 0, 0), name)
    q = empty((0, 0, 0), name + "q", e)
    q.scale = (s,) * 3
    box((0.27, 0.014, 0.165), (0, 0, 0), M("EnvC", (0.94, 0.89, 0.76), 0.85), 0.004, parent=q)
    mesh("Flap", [(-0.133, -0.0085, 0.080), (0.133, -0.0085, 0.080), (0.0, -0.0105, -0.012)], [(0, 1, 2)], M("EnvD", (0.80, 0.73, 0.58), 0.85), parent=q, smooth=False, solid=0.0015)
    cyl(0.021, 0.008, (0, -0.013, -0.006), M("Wax", (0.66, 0.05, 0.06), 0.35, coat=0.5), (90, 0, 0), q, 24, bevel=0.003)
    for k, x in enumerate((-0.05, 0.0, 0.05)):
        box((0.15, 0.002, 0.07), (x, 0.003 * (k - 1), 0.088 + 0.008 * (k % 2)), M(f"Nt{k}", ((0.36, 0.56, 0.38), (0.46, 0.64, 0.45), (0.40, 0.60, 0.42))[k], 0.85), 0, (0, 7 * (k - 1), 0), q)
    return e


@sc("l9")
def l9(N):
    """the tower as a model on the table, 7,000 tons; the dealers' hands go up one after the other"""
    AL.salon(N)
    table5((0, -0.35, 0), 0.92, 0.74)
    eiffel((0, -0.20, 0.745), 1.08)
    t = text("7,000 TONS", (0, -0.90, 0.752), 0.25, M("GldT", (0.95, 0.66, 0.16), 0.28, 0.9), ext=0.03)
    pop(t, 2, 9)
    s0, s1 = fr("sold"), fr("bidder")
    D = dealers_(4)
    T = [s0 - 2, s0 + 7, s0 + 13, s0 + 19]
    for k, (p, x, o) in enumerate(zip(D, (-1.42, -0.62, 0.66, 1.46), (1, 0, 3, 2))):
        up = ((0.30 + 0.03 * k, 0.14, 1.90 + 0.03 * k), 1.0, (0.05 * (k - 1), 0.05, 1.0), (0, 1.0, 0))
        sd = {"R": "down", "L": "down"}
        sd["R" if k % 2 else "L"] = [(1, "down"), (T[o] + 6, up), (T[o] + 14, ((0.33, 0.20, 1.86), 1.0, (0.1, 0.1, 1.0), (0, 1.0, 0)))]
        act(p, N, (x, 0.92 + 0.10 * (k % 3 > 0)), -x * 9, sd["R"], sd["L"], look=lambda f, x=x, k=k: (lerp((0, -0.3, 1.25), (0.3 * x, -5, 1.55), S2(f, T[o] - 2, T[o] + 8) * 0.7), 0.9), start=2 + 3 * k)
    P = lustig()
    act(P, N, (-2.12, 0.10), 38, "waist", [(1, "present"), (s0, "present"), (s1 - 6, "up" if False else "point")], look=lambda f: (lerp((0, -0.2, 1.2), (0.8, 0.9, 1.6), S2(f, s0, s0 + 10)), 0.9), start=5)
    light("SPOT", (0.6, -2.8, 3.0), 240, 0.4, (1.0, 0.88, 0.66), (0, -0.4, 1.0), 40, 0.7)
    cam([(1, (0.62, -2.30, 1.02), (0.22, -0.4, 1.08)), (s0 - 10, (0.42, -2.55, 1.16), (0.12, -0.2, 1.14)), (s0 + 8, (0.0, -3.95, 1.62), (-0.30, 0.3, 1.26)), (N, (0.0, -3.80, 1.60), (-0.28, 0.4, 1.28))], 30, "s")


def dealers_(n):
    return AL.dealers(n)


@sc("l12")
def l12(N):
    """the envelope: he refuses, then he takes it"""
    AL.salon(N)
    b, tk, f3 = fr("bribe") - 4, fr("sure") - 6, fr("win") - 4
    A = AL.dealers(5, 0)[0]
    P = lustig()
    pa, pb = (-0.56, 0.30), (0.56, 0.30)
    no = ((0.16, 0.40, 1.30), 1.0, (0.0, 0.15, 1.0), (0.1, 1.0, 0.1))
    sa = [(1, "down"), (b - 8, "chest"), (b + 3, "give"), (tk + 14, "down")]
    sb = [(1, "waist"), (b + 10, no), (tk - 9, no), (tk, "give"), (tk + 16, "chest")]
    act(A, N, pa, 66, sa, "down", look=lambda f: (lerp((0.5, 0.2, 1.62), (0.05, 0.1, 1.2), pulse_(f, b - 6, b + 8)), 0.95), start=3)
    act(P, N, pb, -66, [(1, "waist"), (b + 10, "chest"), (tk, "waist")], sb, look=lambda f: (lerp(lerp((-0.5, 0.2, 1.60), (0.0, 0.1, 1.16), S2(f, b, b + 8)), (0.25, -5, 1.62), S2(f, f3 - 8, f3 + 2)), 0.95), start=6)
    e1, e2 = envel(1.0, "E1"), envel(1.0, "E2")
    held(e1, "R", pa, 66, sa, (0.12, -0.05, 0.05), lambda f: (0, 5 * math.sin(f * 0.2), 8))
    held(e2, "L", pb, -66, sb, (-0.12, -0.05, 0.05), lambda f: (0, 5 * math.sin(f * 0.2) + 24 * S2(f, tk, tk + 14), 8 - 30 * S2(f, tk + 4, tk + 16)))
    show(e1, b - 6, tk)
    show(e2, tk)
    anim(e2, "scale", lambda f: (1 - 0.999 * S2(f, tk + 18, tk + 28),) * 3, tk, None)
    light("SPOT", (0.2, -2.6, 2.9), 170, 0.35, (1.0, 0.88, 0.68), (0, 0.3, 1.2), 40, 0.8)
    cam([(1, (0.9, -2.6, 1.50), (-0.12, 0.3, 1.36)), (b + 8, (0.25, -1.75, 1.36), (0.02, 0.25, 1.26)), (tk + 4, (0.15, -1.75, 1.38), (0.06, 0.25, 1.28)), (N, (0.30, -1.65, 1.50), (0.34, 0.3, 1.43))], 32, "s")


def pulse_(f, a, b):
    return S2(f, a, a + 6) * (1 - S2(f, b, b + 6))


@sc("l15")
def l15(N):
    """Chicago: the boss pushes fifty thousand dollars across the desk"""
    AL.office(N)
    f1, f2 = fr("borrowed"), fr("fifty") - 3
    f3 = fr("al") - 4
    B = AL.boss()
    chair((0, 1.0, 0), 0)
    psh = lambda f: S2(f, f1 - 2, f1 + 14)  # noqa: E731
    sit(B, N, (0, 0.92), 0, 0.46, 4, look=lambda f: (lerp((-0.6, -1.2, 1.65), (0.6, -3.2, 1.45), S2(f, f3 + 2, f3 + 12)), 0.9), hands=((-0.34, 0.26, 0.76), (0.34, 0.26, 0.76)))
    P = lustig()
    act(P, N, (-0.95, -1.00), 142, [(1, "chest"), (f1 - 6, "low"), (f2 + 14, "chest")], [(1, "down"), (f1 - 6, "low"), (f2 + 14, "down")], look=lambda f: (lerp((0, 0.9, 1.25), (0.1, -0.1, 0.9), pulse_(f, f1, f2 + 14)), 0.9), start=3)
    s = empty((0, 0, 0), "Pile")
    r = random.Random(5)
    for k, (x, y, h) in enumerate(((-0.20, 0.02, 0.17), (0.02, 0.05, 0.23), (0.24, 0.02, 0.17), (0.02, -0.14, 0.115))):
        cash_block((0.20, 0.15, h), (x, y, 0), r.uniform(-6, 6), s)
    anim(s, "location", lambda f: (0.42 - 0.30 * psh(f), 0.26 - 0.26 * psh(f), 0.76), 1, None)
    q = empty((0.02, 0.02, 0.26), "Lbl", s)
    t = text("$50,000", (0, 0, 0), 0.19, M("GrnT5", (0.08, 0.62, 0.24), 0.5), parent=q, ext=0.016)
    pop(t, f2, 9)
    cam([(1, (1.75, -3.0, 1.70), (-0.40, 0.0, 1.25)), (f1 + 4, (1.25, -2.35, 1.60), (-0.12, 0.2, 1.12)), (f2 + 14, (0.75, -1.75, 1.45), (0.10, 0.25, 1.06)), (f3 + 8, (0.42, -1.50, 1.46), (0.05, 0.6, 1.24)), (N, (0.32, -1.36, 1.46), (0.04, 0.7, 1.27))], 28, "s")


@sc("c11")
def c11(N):
    """the copy goes from hand to hand up the marble stairs: a clerk, a spy, an officer, and at the top a man seen from behind"""
    inside(N, 0.40, (0.92, 0.95, 1.0))
    X, dz = (-3.0, -1.25, 0.50, 2.35), 0.46
    mb = noise_mat("MrbG", (0.70, 0.69, 0.66), (0.86, 0.85, 0.81), 1.2, 0.5, 0.3, 0.1, 9, coat=0.2)
    box((16, 9, 0.1), (0, 0.5, -0.05), checker("FlC1", (0.30, 0.31, 0.32), (0.62, 0.62, 0.60), 0.8, 0.25), 0)
    cr = noise_mat("Carp", (0.46, 0.05, 0.08), (0.58, 0.09, 0.11), 9, 0.95, 0.05, 0.3, 60)
    for k, x in enumerate(X):
        w = 1.76 if k < 3 else 3.6
        xc = x if k < 3 else x + 0.92
        z = dz * k
        if k:
            box((w, 2.6, z), (xc, 0.35, z / 2), mb, 0.02)
            box((w + 0.05, 2.66, 0.05), (xc, 0.35, z - 0.012), mb, 0.012)
        box((w + 0.02, 1.25, 0.014), (xc, 0.15, z + 0.018), cr, 0.004)
        if k:
            box((0.014, 1.25, dz), (xc - w / 2 - 0.03, 0.15, z - dz / 2 + 0.02), cr, 0)
    panel_wall(17, 5.4, (0.5, 1.85, 0), 0, None, 9, M("WallH", (0.42, 0.44, 0.42), 0.8, 0.15), M("WallI", (0.52, 0.53, 0.50), 0.7, 0.15))
    for x in (-4.0, -2.1, -0.38, 1.40, 4.3):
        cyl(0.17, 5.2, (x, 1.62, 2.6), mb, n=36)
        box((0.50, 0.40, 0.10), (x, 1.62, 5.0), mb, 0.02)
    wd = wood("MpT", (0.26, 0.15, 0.08), (0.42, 0.26, 0.15), 0.4, 0.3)
    desk((X[3] + 1.45, 0.55, 3 * dz + 0.02), -60, 1.5, 0.8, 0.78, wd)
    A = suit("Clk", (0.30, 0.26, 0.20), dict(nose=0.9, cheeks=0.4), None, texd="suit_brown", hair=(0.08, 0.06, 0.05), beard="moustache")
    Y = suit("Spy", (0.13, 0.13, 0.15), dict(nose=1.2, chin=0.6, cheeks=-0.6, long=0.5), "fedora", (0.10, 0.10, 0.12), texd="suit_grey", glasses="round", hair=(0.20, 0.14, 0.09))
    O = guy("Gen0", "suit", dict(nose=1.0, jaw=0.5, brow=0.6, smile=-0.6), top=("jacket", (0.30, 0.33, 0.33)), pants=(0.24, 0.26, 0.27), hair=(0.56, 0.54, 0.50), fingers=0.4)
    hat(O, "peaked", (0.28, 0.31, 0.31))
    H = guy("Dict", "suit", dict(nose=0.2), top=("jacket", (0.40, 0.31, 0.18)), pants=(0.10, 0.10, 0.11), hair=(0.09, 0.07, 0.06), hair_style="fluffy", fingers=0.4)
    a1, a2, a3 = fr("german") + 2, fr("spies") + 14, fr("hitler") + 3              # the copy arrives at the spy, the officer, the top
    go = [a1 - 10, a2 - 10, a3 - 10]
    arr = [None, a1, a2, a3]
    K = []                                                                   # the way of the sheet
    off = (0, -0.05, 0.11)
    pt = lambda k, sx: (X[k] + sx * 0.52 + off[0], 0.15 - 0.30 + off[1], dz * k + 0.02 + 1.26 + off[2])  # noqa: E731
    top = (X[3] - 0.60, 0.10, dz * 3 + 0.02 + 1.26 + 0.11)

    def way(f):
        if f <= go[0]:
            return lerp((X[0] - 0.05, -0.32, 1.30), pt(0, 1), S2(f, go[0] - 10, go[0]))
        for k in (1, 2, 3):
            g, a = go[k - 1], arr[k]
            p, q = pt(k - 1, 1), (pt(k, -1) if k < 3 else top)
            if f <= a:
                u = S2(f, g, a)
                v = lerp(p, q, u)
                return (v[0], v[1], v[2] + 0.30 * math.sin(math.pi * u))
            if k < 3 and f <= go[k]:
                u = S2(f, a, go[k])
                v = lerp(q, pt(k, 1), u)
                return (v[0], v[1] - 0.14 * math.sin(math.pi * u), v[2] - 0.08 * math.sin(math.pi * u))
        return top
    lk = lambda k: (lambda f: (lerp(way(f), (X[min(3, k + 1)] - 0.2, 0.1, dz * (k + 1) + 1.6), S2(f, go[k] + 12, go[k] + 22)), 0.95))  # noqa: E731
    act(A, N, (X[0], 0.15), 6, [(1, "chest"), (go[0] - 2, "waist")], [(1, "chest"), (go[0], "present"), (go[0] + 16, "waist")], look=lk(0), start=3, z=0.02)
    act(Y, N, (X[1], 0.15), 0, [(1, "down"), (a1, "present"), (a1 + 12, "waist")], [(1, "down"), (go[1], "present"), (go[1] + 16, "down")], look=lk(1), start=5, z=dz + 0.02)
    act(O, N, (X[2], 0.15), 0, [(1, "down"), (a2, "present"), (a2 + 12, "waist")], [(1, "down"), (go[2], "present"), (go[2] + 14, "down")], look=lk(2), start=8, z=2 * dz + 0.02)
    act(H, N, (X[3], 0.15), -150, "hips", [(1, "down"), (a3, "present")], look=lambda f: (lerp((X[3] + 1.6, 1.5, 3 * dz + 1.4), top, S2(f, a3 - 12, a3 - 2)), 0.95), start=4, z=3 * dz + 0.02)
    p = empty((0, 0, 0), "Copy")
    box((0.25, 0.006, 0.34), (0, 0.004, 0), M("Ppr", (0.96, 0.94, 0.88), 0.9), 0.001, parent=p)
    for j in range(8):
        box((0.19 - 0.05 * (j % 3 == 2), 0.002, 0.007), (-0.012 * (j % 3 == 2), 0.0, 0.055 - 0.024 * j), M("Lin", (0.25, 0.24, 0.24), 0.9), 0, parent=p)
    text("TOP SECRET", (0, -0.0006, 0.095), 0.043, RED(), (90, 0, 0), parent=p, ext=0.001)
    anim(p, "location", way, 1, None)
    anim(p, "rotation_euler", lambda f: (math.radians(-6), math.radians(9 * math.sin(f * 0.33)), math.radians(6 * math.sin(f * 0.21))), 1, None)
    light("AREA", (-2.4, -3.4, 3.8), 190, 1.6, (1.0, 0.93, 0.82), (-1.5, 0.2, 1.2))
    light("AREA", (3.2, -3.0, 4.6), 200, 1.4, (1.0, 0.88, 0.70), (2.2, 0.2, 2.3))
    cam([(1, (-2.0, -3.1, 1.45), (-2.35, 0.2, 1.18)), (a1, (-1.15, -3.3, 1.75), (-1.30, 0.2, 1.52)), (a2, (0.55, -3.3, 2.30), (0.50, 0.2, 2.02)), (a3, (1.65, -2.8, 2.90), (1.75, 0.2, 2.55)), (N, (1.75, -2.55, 2.95), (1.85, 0.2, 2.62))], 28, "s")
