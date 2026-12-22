"""The ladder of video 3: which item stands where, how high its column is, and builders for ladder shots."""
from pr2 import *  # noqa: F401,F403
from pr2 import _mat

SP = 5.0
ORDER = ["choc", "toilet", "boxes", "cash", "dia", "frame", "keyb", "truck", "coin", "shoe", "chair", "koh"]
X = {k: i * SP for i, k in enumerate(ORDER)}
HT = {"choc": 0.22, "toilet": 1.1, "boxes": 1.9, "cash": 2.7, "dia": 3.5, "frame": 4.7, "keyb": 3.1, "truck": 6.0, "coin": 7.2, "shoe": 9.0, "chair": 11.5, "koh": 14.0}
LAB = {"choc": "$2", "toilet": "$6m", "boxes": "$20m", "cash": "$70m", "dia": "$100m", "frame": "$500m", "keyb": "$81m", "truck": "$1b", "coin": "$1.5b", "shoe": "$5-10b", "chair": "$15-35b", "koh": ""}
CW = 2.4


def item(k, parent, detail=True):
    """build item k on `parent` (an empty at the column top or on the floor)"""
    if k == "choc":
        r = chocolate((0, 0.0, 0.74), 0, 8.6, parent)
        r.rotation_euler = (math.radians(80), 0, math.radians(14))
        return r
    if k == "toilet":
        return toilet((0, -0.05, 0), 24, 1.75, None, parent)
    if k == "boxes":
        r = root((0, 0.2, 0), 8, 1, parent, "BoxesI")
        random.seed(4)
        op = {(1, 5): 105, (3, 4): 80, (4, 6): 112, (2, 2): 95, (5, 3): 70}
        deposit_wall((0, 0, 0.04), 6, 9, 0.32, 0.18, r, 0, op, (), 0.42)
        box((2.06, 0.5, 0.05), (0, 0.24, 0.02), ST(0.4), 0.01, parent=r)
        box((2.06, 0.5, 0.05), (0, 0.24, 1.69), ST(0.4), 0.01, parent=r)
        for sx in (-1, 1):
            box((0.05, 0.5, 1.70), (sx * 1.0, 0.24, 0.85), ST(0.4), 0.01, parent=r)
        return r
    if k == "cash":
        r = root((0, 0, 0), 24, 1.25, parent, "CashI")
        pallet((0, 0, 0), 0, r)
        cash_block((1.12, 0.93, 0.95), (0, 0, 0.147), 0, r)
        rnd = random.Random(5)
        for q in range(14):
            bundle((rnd.uniform(-0.75, 0.75), rnd.uniform(-0.85, -0.58), 0.0 + 0.0), rnd.uniform(0, 180), 1.15, r)
        for q in range(5):
            bundle((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.3, 0.3), 1.098), rnd.uniform(0, 180), 1.15, r)
        return r
    if k == "dia":
        r = root((0, 0, 0), 0, 1, parent, "DiaI")
        diamond((0, 0, 0.72), 0.78, (0, 0, 10), r, 3)
        rnd = random.Random(2)
        for q in range(16):
            a, d = rnd.uniform(0, 6.28), rnd.uniform(0.55, 1.05)
            s = rnd.uniform(0.07, 0.17)
            diamond((d * math.cos(a), d * math.sin(a) * 0.9 - 0.1, s * 0.62), s, (rnd.uniform(35, 50) * rnd.choice((-1, 1)), 0, rnd.uniform(0, 360)), r, q)
        return r
    if k == "frame":
        r = root((0, 0.25, 0), 12, 1, parent, "FrameI")
        frame(1.35, 1.677, (0, 0, 1.13), 0, os.path.join(R, "assets/pd/storm.jpg"), r)   # Rembrandt, 1633, public domain
        return r
    if k == "keyb":
        r = root((0, 0, 0), 0, 1, parent, "KeybI")
        extrude([(-0.42, 0), (0.15, 0), (-0.24, 0.62), (-0.29, 0.62)], 1.5, (0.75, 0, 0), M("Dark", (0.06, 0.06, 0.07), 0.6), (90, 0, -90), r)
        kb = keyboard((0, 0, 0.345), 0, 4.6, parent=r, red_enter=True)
        kb.rotation_euler = (math.radians(57), 0, 0)
        r.rotation_euler.z = math.radians(8)
        return r
    if k == "truck":
        r = root((0, -1.15, 0), 0, 0.42, parent, "TruckI")
        semi((0, 0, 0), 0, 1, parent=r, L_=7.0)
        return r
    if k == "coin":
        return coin((0, 0, 0.86), 0.85, 0.15, (90, 0, 14), "eth", None, parent)
    if k == "shoe":
        return heel((0, 0.05, 0), -52, 7.6, (0.75, 0.05, 0.10), parent)
    if k == "chair":
        return throne((0, 0, 0), 18, 1.0, parent)
    if k == "koh":
        r = root((0, 0, 0), 0, 1, parent, "KohI")
        cushion((0, 0, 0), 1.0, r)
        diamond((0, 0, 0.86), 0.62, (18, 0, 12), r, 7, (0.93, 0.96, 1.0), 1.18)
        return r


def cushion(loc=(0, 0, 0), s=1.0, parent=None, col=(0.35, 0.03, 0.10)):
    r = root(loc, 0, s, parent, "Cushion")
    m = _mat("Velvet", lambda: noise_mat("Velvet", tuple(c * 0.75 for c in col), col, 5, 0.9, 0.1, 0.2, 60))
    V, F = [], []
    n = 40
    for side in (1, -1):
        b0 = len(V)
        for i in range(n + 1):
            for j in range(n + 1):
                x, y = 2 * i / n - 1, 2 * j / n - 1
                e = max(0.0, (1 - x * x) * (1 - y * y)) ** 0.42
                pin = 1 - 0.10 * (1 - abs(x)) ** 1.0 * abs(y) ** 3 - 0.0
                V.append((x * 0.85 * (1 - 0.08 * (1 - y * y) * abs(x) ** 3), y * 0.85 * (1 - 0.08 * (1 - x * x) * abs(y) ** 3), 0.22 + side * 0.21 * e * (1 - 0.35 * math.exp(-(x * x + y * y) * 7) * (side > 0))))
        for i in range(n):
            for j in range(n):
                a = b0 + i * (n + 1) + j
                q = (a, a + n + 1, a + n + 2, a + 1)
                F.append(q if side > 0 else q[::-1])
    mesh("Cush", V, F, m, parent=r)
    pts = []
    for t in np.linspace(0, 4, 80, endpoint=False):
        i, u = int(t), (t - int(t)) * 2 - 1
        x, y = [(u, -1), (1, u), (-u, 1), (-1, -u)][i]
        pts.append((x * 0.85 * (1 - 0.08 * (1 - y * y) * abs(x) ** 3), y * 0.85 * (1 - 0.08 * (1 - x * x) * abs(y) ** 3), 0.22))
    tube(pts, 0.022, G(), r, 8, True)
    for sx in (-1, 1):
        for sy in (-1, 1):
            sphere(0.05, (sx * 0.87, sy * 0.87, 0.20), G(), r, 16)
            lathe([(0.018, 0), (0.05, -0.17)], (sx * 0.91, sy * 0.91, 0.18), G(), (0, 0, 0), r, 14, "Tas")
    return r


def throne(loc=(0, 0, 0), rz=0, s=1.0, parent=None):
    """presidential armchair on a heap of cash, faces -y"""
    r = root(loc, rz, s, parent, "Throne")
    w, lt = wood("ThrW", (0.20, 0.09, 0.05), (0.33, 0.16, 0.08), 0.25, 0.7), M("Leather", (0.42, 0.05, 0.05), 0.42, 0.4, coat=0.15)
    g = G()
    box((0.86, 0.80, 0.16), (0, 0, 0.44), w, 0.03, parent=r)
    box((0.74, 0.72, 0.17), (0, -0.03, 0.58), lt, 0.07, parent=r, seg=5)
    b = empty((0, 0.33, 0.55), "Back", r)
    b.rotation_euler.x = math.radians(-9)
    box((0.90, 0.13, 1.18), (0, 0.03, 0.62), w, 0.05, parent=b)
    box((0.72, 0.10, 0.98), (0, -0.06, 0.60), lt, 0.05, parent=b, seg=5)
    for i in range(3):
        for j in range(4):
            sphere(0.016, (-0.22 + 0.22 * i, -0.115, 0.26 + 0.23 * j), g, b, 12)
    extrude([(-0.45, 0), (0.45, 0), (0.40, 0.10), (0.18, 0.16), (0, 0.30), (-0.18, 0.16), (-0.40, 0.10)], 0.10, (0, 0.08, 1.20), w, (90, 0, 0), b, 0.02)
    sphere(0.075, (0, -0.03, 1.32), g, b, 24)
    for sx in (-1, 1):
        box((0.13, 0.74, 0.10), (sx * 0.45, -0.02, 0.86), w, 0.045, parent=r, seg=5)
        box((0.11, 0.50, 0.03), (sx * 0.45, -0.02, 0.92), lt, 0.014, parent=r)
        box((0.10, 0.10, 0.36), (sx * 0.45, -0.32, 0.66), w, 0.03, parent=r)
        box((0.10, 0.10, 0.36), (sx * 0.45, 0.28, 0.66), w, 0.03, parent=r)
        for y in (-0.34, 0.32):
            lathe([(0.05, 0.37), (0.062, 0.28), (0.035, 0.18), (0.05, 0.10), (0.042, 0.0)], (sx * 0.37, y, 0), w, (0, 0, 0), r, 18)
        sphere(0.055, (sx * 0.45, -0.40, 0.88), g, r, 18)
    rnd = random.Random(8)
    for q in range(46):
        a = rnd.uniform(0, 6.28)
        d = rnd.uniform(0.62, 1.05)
        o = bundle((d * math.cos(a), d * math.sin(a) * 0.95, 0.014 * rnd.randint(0, 3)), rnd.uniform(0, 180), 1.5, r)
    return r


def lad(N, done=None, items=None, grow=None, floor=(), pad=0, energy=2.35, sun=(46, 0, -40), dur=26, labels=True, heights=None, build=True):
    """ladder world. done = last item whose column has already risen; grow = (item, frame) rises during the shot;
    items = which items to build (default: all up to one after done); floor = extra items lying on the ground.
    Returns {item: (block, top_empty, item_root)}"""
    ladder(N, sun, None, energy)
    out = {}
    nd = -1 if done is None else ORDER.index(done)
    H = dict(HT, **(heights or {}))
    for i, k in enumerate(ORDER):
        if items is not None and k not in items:
            continue
        if items is None and i > nd + 1 and k not in floor and not (grow and k == grow[0]):
            continue
        if grow and k == grow[0]:
            b, t = column(X[k], H[k], 0, CW, CW, LAB[k] if labels else None, grow[1], dur=dur, lab_h=labh(k))
        elif i <= nd:
            b, t = column(X[k], H[k], 0, CW, CW, LAB[k] if labels else None, lab_h=labh(k))
        else:
            b, t = None, empty((X[k], 0, 0), "Ground")
        out[k] = (b, t, item(k, t) if build else None)
    S["lad"] = out
    return out


def labh(k):
    n = len(LAB[k])
    if HT[k] < 0.5:
        return 0.17
    return 0.72 if n <= 4 else (0.60 if n <= 5 else 0.52)


def man(clip="77_02", N=None, start=0.5, face=0, at=(0, 0), z=0.0, name="Man", outfit="tshirt", **k):
    """the red-shirt hero (or anyone else) playing one clip in place"""
    kw = {q: k.pop(q) for q in ("speed", "loop", "inplace", "ground", "ref") if q in k}
    P = Person(name, outfit, **k)
    P.mocap(clip, 1, (N or S["N"]) + 2, start=start, face=face, at=at, **kw)
    if z:
        x, y = P.ob.location.x, P.ob.location.y
        P.move(x, y, z)
    return P
