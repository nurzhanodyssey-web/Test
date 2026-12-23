"""The ladder of luck: order, heights and the thing on each step."""
from pr5 import *  # noqa: F401,F403
from pr5 import _mat  # noqa: F401

SP4 = 5.0
ORD = ["clover", "car", "ticket", "pan", "coffin", "ship", "bolt", "plane", "crane", "button", "you"]
X4 = {k: i * SP4 for i, k in enumerate(ORD)}
H4 = {"clover": 0.45, "car": 1.3, "ticket": 2.1, "pan": 2.9, "coffin": 3.8, "ship": 4.8, "bolt": 5.9, "plane": 7.2, "crane": 8.6, "button": 10.2, "you": 12.6}
CW4 = 2.4


def bolticon(loc=(0, 0, 0), s=1.0, parent=None):
    """chunky yellow lightning sign"""
    P = [(0.10, 1.60), (-0.46, 0.66), (-0.08, 0.66), (-0.26, 0.0), (0.46, 0.98), (0.06, 0.98), (0.38, 1.60)]
    e = empty(loc, "BoltI", parent)
    e.scale = (s,) * 3
    extrude(P, 0.26, (0, 0.13, 0), M("BoltY", (1.0, 0.76, 0.06), 0.3, 0.5, coat=0.6), (90, 0, 0), e, 0.03)
    return e


def papercrane(loc=(0, 0, 0), rz=0, s=1.0, parent=None, col=(0.93, 0.93, 0.95)):
    """origami crane"""
    e = root(loc, rz, s, parent, "Crane")
    m = M("Pap4", col, 0.75, 0.2)
    V = [(0, -0.10, 0.42), (0, 0.10, 0.42), (0.10, 0, 0.16), (-0.10, 0, 0.16),           # body 0-3
         (1.0, 0.05, 0.92), (-1.0, 0.05, 0.92), (0.0, 0.0, 0.62),                          # wings 4 5, back 6
         (0, -0.62, 0.88), (0.035, -0.50, 0.70), (-0.035, -0.50, 0.70), (0, -0.86, 0.72),  # neck, head 10
         (0, 0.86, 0.95), (0.03, 0.40, 0.44), (-0.03, 0.40, 0.44)]
    F = [(0, 2, 6), (1, 6, 2), (0, 6, 3), (1, 3, 6), (0, 3, 2), (1, 2, 3), (0, 4, 6), (1, 6, 4), (0, 1, 4), (0, 6, 5), (1, 5, 6), (0, 5, 1),
         (0, 8, 7), (0, 7, 9), (0, 9, 8), (7, 8, 10), (7, 10, 9), (8, 9, 10), (1, 11, 12), (1, 13, 11), (1, 12, 13), (11, 13, 12)]
    mesh("CraneM", V, F, m, parent=e, smooth=False, solid=0.006)
    return e


def redbutton(loc=(0, 0, 0), s=1.0, parent=None):
    e = empty(loc, "RBtn", parent)
    e.scale = (s,) * 3
    box((1.3, 1.1, 0.36), (0, 0, 0.18), M("BtnB", (0.95, 0.76, 0.10), 0.45, coat=0.3), 0.05, parent=e)
    for k in range(9):
        q = box((0.10, 0.012, 0.42), (-0.60 + 0.15 * k, -0.553, 0.18), M("Dark", (0.06, 0.06, 0.07), 0.6), 0, (0, 32, 0), e) if 0 < k < 8 else None  # noqa: F841
    cyl(0.44, 0.10, (0, 0, 0.40), ST(), parent=e, n=48, bevel=0.01)
    b = lathe([(0.36, 0), (0.36, 0.14), (0.33, 0.20), (0.22, 0.24), (0.01, 0.25)], (0, 0, 0.44), M("BtnR", (0.86, 0.03, 0.03), 0.18, 0.6, coat=0.9), (0, 0, 0), e, 48)
    return e, b


def item4(k, p, detail=True):
    if k == "clover":
        return clover((0, 0, 0), 0.95, (0, 0, 10), parent=p)
    if k == "car":
        return giftcar((0, 0.1, 0), 62, 0.44, parent=p)
    if k == "ticket":
        r = root((0, 0, 0), 0, 1, p, "TI")
        rnd = random.Random(3)
        for q in range(9):
            tickets((-0.72 + 0.72 * (q % 3) + rnd.uniform(-0.05, 0.05), 0.35 - 0.42 * (q // 3), 0.0), rnd.randint(60, 200), rnd.uniform(-8, 8), r, q, w=0.40, h=0.36 if False else 0.62)
        for q in range(4):
            pic(0.42, 0.84, "ticket.png", (-0.66 + 0.44 * q, -0.62 - 0.05 * q, 0.50), (78, 0, -10 + 7 * q), r, 0.0, 0.004)
        return r
    if k == "pan":
        r = root((0, 0, 0), 0, 1, p, "PI")
        warmpan((-0.30, -0.10, 0.42), (-8, 14, 0), 1.35, r)
        warmpan((0.42, 0.10, 0.42), (6, -16, 0), 1.35, r)
        return r
    if k == "coffin":
        r, l = coffin3((0, 0, 0.0), -14, 0.98, p)
        l.location.x += 0.20
        l.location.y += 0.24
        l.rotation_euler = (math.radians(24), 0, math.radians(6))
        l.location.z += 0.02
        return r
    if k == "ship":
        return liner((0, 0, 0.12), 52, 0.108, p, "olympic", boats=False)
    if k == "bolt":
        return bolticon((0, 0, 0.0), 1.05, p)
    if k == "plane":
        r = root((0, 0, 0), 0, 1, p, "PL")
        e = root((0, 0, 0.26), -52, 0.17, r, "Tl")
        plane_tail(empty((0, -13.6, 0), "In", e))
        return r
    if k == "crane":
        return papercrane((0, 0, 0), 28, 1.05, p)
    if k == "button":
        return redbutton((0, 0, 0), 1.15, p)[0]
    if k == "you":
        r = root((0, 0, 0), 0, 1, p, "YI")
        text("?", (0, 0.1, 0.1), 2.6, G(), ext=0.12, parent=r)
        return r


def lad4(N, upto=None, items=None, grow=None, heights=None, energy=2.35, sun=(46, 0, -40), dur=26, labels=None, hide=()):
    """ladder world with the steps up to `upto`; grow = {item: frame}. Returns {item: (block, top, thing)}"""
    ladder(N, sun, None, energy)
    H = dict(H4, **(heights or {}))
    L = items or ORD[:ORD.index(upto) + 1]
    out = {}
    for k in L:
        g = (grow or {}).get(k)
        lb = (labels or {}).get(k)
        b, t = column(X4[k], H[k], 0, CW4, CW4, lb, g, dur=dur, lab_h=0.42 if H[k] > 0.7 else 0.18)
        out[k] = (b, t, None if k in hide else item4(k, t))
    S["lad"] = out
    return out
