"""Things of video 6 on top of the older kits: clear gems, tipping truck, billboard, steps"""
from x6 import *  # noqa: F401,F403
from x6 import M, S, Quaternion, Vector, bpy, box, cyl, emit6, empty, flat_mat, goldm, hide, ink, key, kit3, light, link, mat6, math, mesh, np, number, pr4, random, sphere, srgb, text, track, tube  # noqa: F401
import pr
import s1
import x6


def gemlook(name, front=(0.97, 0.985, 1.0), back=(0.90, 0.95, 1.0), ior=2.0, refl=0.55, glow=0.0):
    """refracting stone, as the amber crystal of the hook but of any colour"""
    m = bpy.data.materials.get(name)
    if m:
        return m
    k = dict(s1.GEMC)
    s1.GEMC.update(front=front, back=back, ior=ior, refl=refl, glow=glow)
    m = s1.gemmat()
    s1.GEMC.update(k)
    m.name = name
    return m


def brilliant(r=1.0, loc=(0, 0, 0), parent=None, clear=True, name="Brill", tint=(0.86, 0.93, 1.0)):
    """brilliant cut; clear = real refraction (close shots), otherwise toned facets (heaps)"""
    o = pr.diamond(loc, r, parent=parent, tint=tint, name=name)
    if clear:
        o.data.materials.clear()
        o.data.materials.append(gemlook("Clear6"))
    return o


def fire(at, s=1.0):
    """what a clear stone shows in its facets: grey cards and a few coloured sparks around it, not seen by the camera itself"""
    g = mat6("Card6", (0.20, 0.25, 0.36), 0.9, 0.0)
    for dx, dy, dz, w, h, m in ((-.17, .02, .04, .030, .12, g), (.16, .10, .05, .035, .12, g), (-.02, -.10, -.16, .10, .07, emit6("FireX", (0.80, 0.88, 1.0), 0.85)), (.10, -.17, -.02, .03, .05, emit6("FireX", (0.80, 0.88, 1.0), 0.85)),
                                (-.10, -.12, .12, .022, .022, emit6("FireA", (1.0, 0.45, 0.12), 3.0)), (.13, -.10, -.06, .020, .020, emit6("FireB", (0.15, 0.55, 1.0), 3.0)),
                                (.05, -.14, .15, .018, .018, emit6("FireC", (0.55, 1.0, 0.45), 2.0)), (-.14, .10, -.10, .020, .020, emit6("FireD", (0.85, 0.30, 1.0), 2.4)), (.0, -.06, .19, .05, .05, emit6("FireW", (1, 1, 1), 3.5))):
        q = mesh("Card", [(-w * s, 0, -h * s), (w * s, 0, -h * s), (w * s, 0, h * s), (-w * s, 0, h * s)], [(0, 1, 2, 3)], m)
        q.location = (at[0] + dx * s, at[1] + dy * s, at[2] + dz * s)
        q.rotation_euler = Vector((dx, dy, dz)).to_track_quat("Y", "Z").to_euler()
        q.visible_camera = q.visible_shadow = q.visible_diffuse = False


def cone(src, at, rb, h, n, r, seed=1, pw=1.15, name="Cone"):
    """a heap: copies of src on (and just under) a cone that stands at `at`; scale.z of the object lets it grow"""
    g = np.random.default_rng(seed)
    rho = rb * np.sqrt(g.uniform(0, 1, n))
    a = g.uniform(0, 2 * math.pi, n)
    wob = 1 + 0.10 * np.sin(a * 3 + seed) + 0.06 * np.sin(a * 7 + 2 * seed)
    z = h * np.clip(1 - rho / (rb * wob), 0, 1) ** pw - g.uniform(0, r * 1.2, n)
    o = x6.scatter(src, np.stack([rho * np.cos(a), rho * np.sin(a), np.maximum(z, r * 0.4)], 1), g.uniform(0.8, 1.2, n), g.uniform(0, 6.28, n), name, seed)
    ax = g.normal(size=(n, 3))
    o.data.attributes["ax"].data.foreach_set("vector", (ax / np.linalg.norm(ax, axis=1)[:, None]).astype(np.float32).ravel())
    o.location = at
    return o


def tipper(loc, rz=0, s=1.5, col=(0.96, 0.68, 0.08)):
    """dump truck whose bed tips: returns (root, bed, gate); tip(f) in degrees through tipkeys()"""
    t = pr.dump_truck(loc, rz, s, col, None)
    bed = next(c for c in t.children if c.name.startswith("Bed"))
    gate = min(bed.children, key=lambda c: abs(c.location.y - 5.3) + abs(c.location.x) + abs(c.dimensions.y - 0.08) * 5)
    return t, bed, gate


def tipkeys(bed, gate, seq, N):
    """seq = [(frame, angle)]"""
    hy, hz = 5.3, 1.0

    def a(f):
        q = np.interp(f, [s[0] for s in seq], [s[1] for s in seq])
        return math.radians(q)
    fs = range(0, N + 3)
    L, Ro, G, Gl = [], [], [], []
    gz = gate.location.z
    for f in fs:
        t = -a(f)                                                              # front goes up
        c, s_ = math.cos(t), math.sin(t)
        L.append((0, hy - (c * hy - s_ * hz), hz - (s_ * hy + c * hz)))
        Ro.append((t, 0, 0))
        g = -min(1.0, max(0.0, a(f) - 0.03) * 5) * (0.97 * math.pi - a(f))     # the gate falls open and hangs from its lower edge
        d = gz - hz
        G.append((g, 0, 0))
        Gl.append((0, hy - d * math.sin(g), hz + d * math.cos(g)))
    x6.curves(bed, "location", list(fs), L)
    x6.curves(bed, "rotation_euler", list(fs), Ro)
    x6.curves(gate, "rotation_euler", list(fs), G)
    x6.curves(gate, "location", list(fs), Gl)


def say(s, loc, h, mat=None, rot=(90, 0, 0), depth=0.06, name="Say", parent=None):
    """solid letters (Inter), h = height of a capital"""
    o = number(s, loc, h, mat, depth, rot, name=name)
    o.data.space_character = 0.98
    if parent:
        o.parent = parent
    return o
