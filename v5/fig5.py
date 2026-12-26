"""The ten liars of the ladder as real 3D figures (they stand on the green steps of lad5.py and move)."""
import importlib
import math

import bpy

from kit3 import empty, show  # noqa: F401
import k5 as K
from k5 import *  # noqa: F401,F403


def mod(n):
    return importlib.import_module(n)


def _lustig(N):
    P = lustig("L_Lus")
    act(P, N, (-0.52, 0.30), 6, [(1, "hips")], "present", look=lambda f: ((0.6 * math.sin(f * 0.05), -6, 1.5), 0.9), start=3)
    eiffel((0.62, 0.42, 0), 2.35)


def _demara(N):
    P = mod("b_demara").demara("L_Dem")
    sq = [(1, "pointup")]
    act(P, N, (0.10, 0.10), 0, "hips", sq, look=lambda f: ((0.7 * math.sin(f * 0.06), -6, 1.55), 0.9), start=5)
    P.curl(0.75, "L")
    s = empty((0, 0, 0), "Scalpel")
    cyl(0.011, 0.17, (0, 0, 0.02), ST(), parent=s, n=14)
    extrude([(-0.011, 0), (0.011, 0), (0.013, 0.05), (0.002, 0.13), (-0.008, 0.07)], 0.004, (0, 0.002, 0.10), M("Blade5", (0.86, 0.90, 0.95), 0.08, metal=1.0), (90, 0, 0), s, 0)
    s.scale = (1.25,) * 3
    held(s, "L", (0.10, 0.10), 0, sq, (0.0, -0.05, 0.11), (12, -14, 0))
    w = mod("b_demara").warship((0.05, 0.78, 0.26), -90, 0.205)
    for x in (-0.62, 0.72):
        box((0.10, 0.34, 0.24), (x, 0.78, 0.11), wood("StdW", (0.30, 0.16, 0.08), (0.44, 0.26, 0.14), 0.4, 0.3), 0.01)
    return w


def _macg(N):
    P = macg("L_Mac", hatted=True)
    act(P, N, (0.10, 0.25), 4, "hips", [(1, "present")], look=lambda f: ((0.6 * math.sin(f * 0.055 + 1), -6, 1.6), 0.9), start=7)
    flagpole((0.84, 0.42, 0), 2.35, 0.86, None, (0.95, 0.95, 0.93), cross=(0.08, 0.48, 0.22), amp=0.10, N=N)


def _turk(N):
    D = mod("d_turk")
    e, _ = D.cabinet((0.18, 0.40, 0), 0, N=N)
    _, P, sq = D.board5(e)
    c = 0.62 / 8.89
    a = [(1, (0.30, 0.02, 1.30)), (26, (c * 1.5, -0.02 + c * 0.5, 1.33)), (52, (c * 0.5, -0.02 - c * 1.5, 1.33)), (80, (0.30, 0.02, 1.30)), (112, (-c * 1.5, -0.02 - c * 0.5, 1.33)), (150, (0.30, 0.02, 1.30))]
    D.turk_at(e, N, [x for x in a if x[0] <= N + 20])


def _ponzi(N):
    P = ponzi("L_Pon")
    act(P, N, (0.16, 0.42), 0, [(1, "present"), (40, "shrug"), (84, "present")], [(1, "present"), (52, "shrug"), (96, "present")], look=lambda f: ((0.8 * math.sin(f * 0.07), -6, 1.6), 0.9), start=4)
    r = random.Random(5)
    for cx, cy, nx, ny, nz in ((-0.70, 0.45, 2, 3, 15), (0.90, 0.45, 2, 3, 19), (-0.60, -0.02, 2, 2, 8), (0.86, -0.02, 2, 2, 10)):
        for i in range(nx):
            for j in range(ny):
                for k in range(nz - r.randint(0, 3)):
                    bundle((cx + 0.262 * (i - (nx - 1) / 2) + r.uniform(-0.006, 0.006), cy + 0.112 * (j - (ny - 1) / 2) + r.uniform(-0.004, 0.004), 0.0231 * k), r.uniform(-2, 2), 1.65)
    m = bpy.data.materials.get("Bundle")                                     # greener notes: the light of the ladder world is very bright
    if m and not m.get("tint"):
        nt = m.node_tree
        b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        lk = b.inputs["Base Color"].links[0]
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
        mx.inputs[0].default_value = 1.0
        mx.inputs[7].default_value = (0.17, 0.44, 0.19, 1)
        nt.links.new(lk.from_socket, mx.inputs[6])
        nt.links.new(mx.outputs[2], b.inputs["Base Color"])
        m["tint"] = 1


def _moon(N):
    F = mod("f_moon")
    F.moonball((0.05, 0.62, 1.12), 1.05, 4)
    P = F.batman(0, 0.88)
    act(P, N, (0, 0), 0, "present", [(1, "up"), (46, "present"), (90, "up")], look=lambda f: ((0.5 * math.sin(f * 0.06), -6, 1.4), 0.9), start=3)
    e = empty((0, 0, 0), "Fly")
    P.ob.parent = e
    F.wings(e, (0, 0), 1.20, 0.4, 0.66, 0.40)
    anim(e, "location", lambda f: (0.02, -0.62, 0.36 + 0.10 * math.sin(f * 0.40 + 1.6)), 1, None)


def _spag(N):
    g = mod("g_spaghetti")
    g.pasta_tree((-0.12, 0.34, 0), 0.66, 3, 120, N, 1.05)
    g.basket((0.72, 0.10, 0), 0.72)


def _pilt(N):
    p = mod("i_piltdown")
    s = 0.86
    sk = p.skull5((0, 0.30, 1.14), s)
    j, _ = p.jaw5((0, 0.30, 1.055), s, hs=0.13)
    j.rotation_mode = "XYZ"
    ch = lambda f: max(0.0, math.sin(f * 0.62)) * (1 if (f // 30) % 2 == 0 else 0.0)  # noqa: E731  the jaw rattles now and then
    anim(j, "rotation_euler", lambda f: (math.radians(7 * ch(f)), 0, 0), 1, None)
    anim(sk, "location", lambda f: (0, 0.30, 1.14 + 0.035 * ch(f)), 1, None)


def _minc(N):
    c = empty((0, 0, 0), "CaseB")
    case5((0, 0.28, 0), 0, c, (0.36, 0.19, 0.09), 3.35)
    for x, z, rz, k in ((-0.20, 1.18, -8, 0), (0.26, 1.10, 7, 1)):
        q = empty((x, 0.36 + 0.05 * k, z), "Pap", c)
        q.rotation_euler = (math.radians(-5), math.radians(rz), 0)
        card(0.62, 0.86, tex("secret.png" if k == 0 else "letter.png", 0.9), (0, 0, 0.14), (90, 0, 0), q, bend=0.05, n=8)
        card(0.62, 0.86, tex("news_back.png", 0.9), (0, 0.005, 0.14), (90, 0, 180), q, "PgB", -0.05, 8)


def _dona(N):
    P = pope("L_Pop")
    act(P, N, (-0.46, 0.34), 8, "waist", [(1, "present")], look=lambda f: (lerp((0.8, -0.6, 1.5), (-0.3, -6, 1.6), 0.5 + 0.5 * math.sin(f * 0.06)), 0.85), start=4)
    e = mod("n_donation").scroll5(None, (0.56, 0.34, 1.36), 0.66, 0.92)
    e.rotation_euler = (math.radians(-6), 0, math.radians(-8))
    gd = G()
    lathe([(0.24, 0), (0.25, 0.04), (0.05, 0.10), (0.032, 0.30), (0.032, 0.88), (0.0, 0.90)], (0.56, 0.42, 0), gd, (0, 0, 0), None, 32)


FIG = dict(lustig=_lustig, demara=_demara, macg=_macg, turk=_turk, ponzi=_ponzi, moon=_moon, spag=_spag, pilt=_pilt, minc=_minc, dona=_dona)


def figure(k, parent, N, s=1.0):
    """the 3D figure of step k under `parent` (its foot in the middle of the step)"""
    e = empty((0, 0, 0), "Fig_" + k, parent)
    e.scale = (s,) * 3
    old = set(bpy.data.objects)
    FIG[k](N)
    for o in [o for o in bpy.data.objects if o not in old and o.parent is None]:
        o.parent = e
    return e
