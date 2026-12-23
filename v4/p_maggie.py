"""Painted puppet scene: Edinburgh 1724, Half-Hangit Maggie.  python3 v4/p_maggie.py demo out.mp4 | still t out.jpg"""
import sys

from figs import *  # noqa: F403

BD = os.path.join(os.path.dirname(HERE), "assets", "backdrops")


def town(name, blur=0, horizon=0.638):
    """sky, hills, far houses, a strip of ground that closes the gap when the camera moves up or down, near houses + ground"""
    out = []
    for l, z, w in (("sky0", 0.10, 2060), ("sky", 0.24, 1990), ("far", 0.55, 1950), ("near", 1.0, 1920)):
        f = os.path.join(BD, f"{'moor' if name == 'road' and l != 'near' else name}_{l}.png")
        if name == "court" and l == "sky":
            continue
        im = load(f)
        if l == "near":
            h = im.shape[0]
            y = (np.arange(h) / h * 1620 - 540)[:, None, None]
            st = im * ((y > horizon * 1080 - 1) & (y < horizon * 1080 + 230)).astype(np.float32)
            out.append(Layer(st, 0.55, w=1950, y=540 + (270 - 540) * 1950 / 1920, blur=blur))
            out.insert(2, Layer(st, 0.24, w=1990, y=540 + (270 - 540) * 1990 / 1920, blur=blur))
        out.append(Layer(im, z, w=w, y=540 + (270 - 540) * w / 1920, blur=blur if l != "near" else (lambda t: const(blur)(t) * 0.6)))
    return out


def hop(t, t0, n, dur, h):
    """n little jumps"""
    u = (t - t0) / dur
    return h * abs(math.sin(math.pi * n * u)) if 0 <= u <= 1 else 0.0


def runner(name, x, y, t0, dirn, sp=720, height=560, delay=0, **kw):
    """stands, jumps with fright at t0, then runs out of the picture"""
    a = t0 + 0.45 + delay

    def X(t):
        u = max(0, t - a)
        return const(x)(t) + dirn * sp * (u * u / (u + 0.35))

    def leg(ph):
        return lambda t: 0 if t < a else 34 * math.sin(2 * math.pi * 2.6 * (t - a) + ph) * ease((t - a) / 0.2)
    lift = lambda t: hop(t, t0, 1, 0.42, 60) + (0 if t < a else 16 * abs(math.sin(2 * math.pi * 2.6 * (t - a))))
    up = lambda t: ease((t - t0) / 0.22, "o")
    f = dirn < 0
    return figure(name, X, y, height, flip=f, legL=leg(0), legR=leg(math.pi), lift=lift, torso=lambda t: 11 * ease((t - a) / 0.3),
                  armL=lambda t: -14 * 1 - 120 * up(t) + 12 * math.sin(16 * t) * up(t), armR=lambda t: 10 + 115 * up(t) + 12 * math.sin(17 * t + 1) * up(t),
                  foreL=lambda t: -30 * up(t), foreR=lambda t: 30 * up(t), nod=add(idle(1.6, 1, x if not callable(x) else 0), lambda t: -9 * up(t)), **kw)


def demo():
    N0 = 5.6                                                       # night falls
    K1, K2, LID, SIT = N0 + 1.5, N0 + 2.25, N0 + 3.15, N0 + 3.35
    day = lambda t: t < N0
    ngt = lambda t: t >= N0
    L = town("edin", blur=seq([(0, 0), (1.2, 0), (2.4, 0)]))
    jud = figure("judge", 500, 950, 590, armL=seq([(2.6, -8), (3.05, -98, "back"), (4.6, -92), (5.1, -60)]), foreL=seq([(2.6, -10), (3.1, 6)]), nod=add(idle(1.4), seq([(2.9, 0), (3.1, 5), (3.4, 0)])), torso=idle(0.5, 0.8))
    mag = figure("maggie", 1000, 965, 555, flip=True, armL=add(seq([(3.0, -8), (3.35, -46, "o"), (5, -40)]), idle(2, 1.3)), foreL=seq([(3.0, 0), (3.4, -52)]), armR=seq([(3.0, 6), (3.4, 22)]),
                 nod=lambda t: idle(1.2)(t) + (13 * math.sin(2 * math.pi * 1.7 * (t - 3.5)) * ease((t - 3.5) / 0.2) * (1 - ease((t - 4.9) / 0.3)) if t > 3.5 else 0))
    grd = figure("guard", 1260, 955, 590, flip=True, armL=add(-6, idle(1.2, 0.9)), nod=idle(1.3, 0.8, 0.4))
    m1 = figure("mourner1", 1530, 985, 600, flip=True, nod=idle(1.6, 1, 0.2), armL=idle(2, 0.7))
    for q in (jud, mag, grd, m1):
        q.vis = day
    kn = lambda t: sum(5.0 * math.exp(-(t - k) * 9) * math.sin(70 * (t - k)) for k in (K1, K1 + 0.22, K2, K2 + 0.2, K2 + 0.4) if t >= k)
    cx, cy = 960, 965
    back = prop("coffin_back", lambda t: cx + kn(t) * 0.5, cy, rot=lambda t: kn(t) * 0.10, scale=1.12, cast=(0.5, 0.2), width=310)
    front = prop("coffin_front", lambda t: cx + kn(t) * 0.5, cy, rot=lambda t: kn(t) * 0.10, scale=1.12, shadow=0)

    def fl(t):
        u = max(0, t - LID)
        return u
    lid = prop("coffin_lid", lambda t: cx + kn(t) * 0.5 + 520 * fl(t), cy, rot=lambda t: kn(t) * 0.10 + 210 * fl(t), scale=1.12, lift=lambda t: 1150 * fl(t) - 1500 * fl(t) ** 2 + (abs(kn(t)) * 0.8), shadow=0)
    sit = bust("maggie", cx - 20, cy - 238, 570, rot=seq([(SIT, -84), (SIT + 0.38, 7, "o"), (SIT + 0.62, 0)]), nod=add(idle(1.2), seq([(SIT, 0), (SIT + 0.6, 0), (SIT + 1.0, 16), (SIT + 1.6, 16), (SIT + 2.0, -10)])),
               armL=seq([(SIT, 0), (SIT + 1.5, 0), (SIT + 1.8, -120, "back"), (9e9, -120)]), foreL=lambda t: -10 + (16 * math.sin(13 * t) if t > SIT + 1.7 else 0), vis=lambda t: t >= SIT)
    sit.clip = cy - 235
    n2 = runner("mourner2", 1390, 940, LID + 0.35, 1, 640)
    n1 = runner("mourner1", 560, 950, LID + 0.42, -1, 760)
    gl = lambda t: 1300 * max(0, t - LID - 1.0) ** 2 / (max(0, t - LID - 1.0) + 0.5)       # the minister does not run, he glides
    mn = figure("minister", lambda t: 1640 + gl(t), 975, 590, armL=seq([(LID + 0.5, -4), (LID + 0.8, -70, "back")]), armR=seq([(LID + 0.5, 4), (LID + 0.8, 60, "back")]), legL=seq([(LID + 0.8, 0), (LID + 1.2, -38)]), torso=seq([(LID + 0.8, 0), (LID + 1.2, 12)]), nod=idle(1.4, 1, 0.3), flip=False)
    grp = [n1, mn, n2, back, sit, front, lid]
    for q in grp:
        q.vis = ngt
        q.light = const(None) if q in (back, front, lid) else (lambda t: (1.35, 1.32, 1.25))
    cam = Cam(x=seq([(0, 940), (2.5, 960), (N0, 900), (N0 + 0.001, 960), (LID, 960), (12, 985)]), y=seq([(0, 95), (0.45, 95), (2.6, 540), (N0, 590), (N0 + 0.001, 540), (LID + 0.2, 610), (12, 640)]),
              zoom=seq([(0, 1.05), (2.6, 1.02), (N0, 1.13), (N0 + 0.001, 1.03), (LID, 1.20), (12, 1.30)]))
    dark = seq([(N0 - 0.35, 0), (N0 + 0.05, 1)])
    tl = [Title("1724", "in edinburgh", 0.35, 2.1, y=270), Title("", "later that day", N0 + 0.15, N0 + 1.4, y=360, col=((0.95, 0.75, 0.70), (1, 1, 1)), size=120)]

    def grade(im, t):
        k = dark(t)
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        if k > 0:
            g = np.exp(-(((x - 960) / 640) ** 2 + ((y - 720) / 380) ** 2))[..., None] * (0.94 + 0.06 * math.sin(t * 9) * math.sin(t * 5.3))
            im = np.clip(night(im, k) * (1 + 0.25 * k) + im * g * k * np.array([0.34, 0.235, 0.12], np.float32), 0, 1)       # moonlight + a warm lantern
        v = 1 - 0.28 * (((x / W - 0.5) * 1.5) ** 2 + ((y / H - 0.5) * 1.3) ** 2)
        return im * v[..., None]
    s = Scene(L + [jud, grd, mag, m1] + grp, cam, 11.0, grade=grade)

    def post(im, t):
        o = np.dstack([im, np.ones(im.shape[:2], np.float32)]).astype(np.float32)
        for q in tl:
            q.draw(o, t, cam)
        return o[..., :3]
    s.post = post
    return s


if __name__ == "__main__":
    sc = demo()
    if sys.argv[1] == "still":
        for a in sys.argv[3:]:
            sc.still(float(a), sys.argv[2].replace("%", a))
    else:
        sc.render(sys.argv[2])
