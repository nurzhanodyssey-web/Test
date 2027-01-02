"""Scenes r1-r5: the two rhinos, their bodyguards, Sudan's profile, the thermos"""
import rhino
import pr2
import s3
import x6
from x6 import *  # noqa: F401,F403
from x6 import T, bright, ease, empty, fly, hide, hideP, ink, key, math, number, popin, popout, pr4, pr5, scene, setup, track, vis  # noqa: F401
from q6 import *  # noqa: F401,F403
from q6 import (Quaternion, Vector, bpy, bubble, cell, curtain, dewar, flat_mat, glass6, icecube, island, medic, number, swimmer, thermos6, torus, vapor, pebble, sphere, cyl, box, dust, goldm, grassmat, heart6, np, phone6, ruler6, scale6, tuft, hopseg, kit3, mat6, path, perform, ranger6, rhdrive, savanna, say, sexsign, soldier, stairs)  # noqa: F401


@scene("r1")
def r1(N):
    setup(N)
    bright(sun=(48, 0, -30), energy=2.6)
    two = T("Two.")
    jump = 10
    stairs(N, things=(0, 1), cloth=True, lit={0: -30, 1: two - 4})
    A, B = (s3.X(0) + 0.55, -1.35, s3.H[0]), (s3.X(1) - 0.10, -1.35, s3.H[1])
    P = pr4.hero()
    way = path([(0, A), (jump, A), (jump + 15, B, "hop", 1.25)])
    perform(P, N, [(0, "77_02", 2.0, 1, 50), hopseg(jump, 88), (jump + 26, "77_02", 4.0, 1, 24)], way, lambda f: ((s3.X(1), -0.6, s3.H[1] + 1.2), 0.85) if f < jump + 18 else ((s3.X(1) - 0.8, 0.0, s3.H[1] + 1.1), 0.8))
    dust((B[0], B[1], B[2]), jump + 14, 18, 0.7, 0.20, 4)
    fly(1, N + 1, [
        (1, (1.2, -8.6, 3.3), (2.9, -1.0, 2.6), 29, 8.0, 7),
        (jump, (2.6, -9.6, 4.3), (4.4, -1.0, 3.6), 29, 9.0, 8),
        (jump + 16, (5.3, -9.4, 5.4), (6.55, -0.8, 4.7), 30, 8.4, 7),
        (two + 4, (6.3, -7.9, 5.1), (6.75, -1.0, 4.05), 31, 7.0, 7),
        (N, (6.9, -7.3, 5.0), (6.78, -0.9, 3.98), 32, 6.4, 7),
    ], smooth=4.5, seed=3, shakes=((jump + 15, 0.05, 12),), full=[(jump - 4, jump + 22)])


@scene("r2")
def r2(N):
    setup(N)
    bright(sun=(44, 0, -48), energy=3.0, amb=0.55)
    naj, dau, fat, last, earth_, kenya, bod, rif, day_, nig = T("Najin."), T("And this"), T("Fatu."), T("They're the last"), T("Earth."), T("They live"), T("bodyguards."), T("With rifles."), T("Day"), T("night.")
    k1, k2, k3 = round(last - 4), round(kenya - 4), round(T("bodyguards.") - 14)

    @x6.part(None, k1)
    def _():
        savanna(clear=((0, 0, 1.5), (4.6, 1.6, 1.5), (-1.3, -1.9, 1.2), (-0.3, -2.1, 1.1), (0.8, -1.9, 1.1), (-1.2, -3.3, 1.3), (0.2, -3.2, 1.1), (3.5, -0.7, 1.1), (4.5, -0.8, 1.1), (5.4, -0.7, 1.1), (3.0, -2.2, 1.1), (3.6, -3.2, 1.2)), seed=2, n=6500)
        a = rhino.build(bpy, "RhA_", (0, 0, 0), 28, 1.0)
        b = rhino.build(bpy, "RhB_", (4.5, 1.5, 0), -22, 0.95)
        rhdrive(a, N, lambda f: 0.55 * ease((f - 24) / 20) * (1 - ease((f - 60) / 16)) - 0.7 * ease((f - 62) / 18), down=lambda f: 0.8 * (1 - ease((f - 8) / 16)), seed=3)
        rhdrive(b, N, lambda f: 0.25 - 0.9 * ease((f - 74) / 16), down=lambda f: 0.6 * (1 - ease((f - 66) / 14)), ph=1.0, seed=5)
        popin(say("NAJIN", (-0.25, -1.75, 0.03), 0.58, ink(), rot=(90, 0, 6), depth=0.12), naj - 2)
        popin(say("FATU", (4.35, -0.35, 0.03), 0.58, ink(), rot=(90, 0, -4), depth=0.12), fat - 2)
        fly(1, k1, [
            (1, (-0.55, -4.6, 0.62), (0.45, -1.0, 0.95), 30, 3.2, 5),
            (naj + 10, (-1.5, -5.4, 0.95), (0.1, -0.6, 0.85), 31, 4.3, 6),
            (dau, (0.2, -6.2, 1.15), (1.2, 0, 0.90), 31, 5.2, 7),
            (fat + 4, (3.5, -4.7, 1.0), (4.35, 0.4, 0.88), 32, 4.5, 6),
            (k1, (2.9, -6.2, 1.3), (2.9, 0.5, 0.95), 31, 6.0, 8),
        ], smooth=5)

    @x6.part(k1, k2)
    def _():
        R_ = 5.0
        G = empty((0, 0, 7.5), "Globe")
        # Kenya on the top of the ball, north away from the camera
        e = pr5.earth((0, 0, 0), R_, (0, 0, 0), G, clouds=False)
        orient(e, 16.0, 30.0 - 90.0)
        for nm, lo, tl, rz, s, sd in (("RhC_", -0.95, 3, 30, 0.92, 7), ("RhD_", 1.10, -4, -28, 0.86, 9)):
            a = lo / R_
            c = empty((R_ * math.sin(a), -0.15, R_ * math.cos(a)), "On", G)
            c.rotation_euler = (0, a, 0)
            o = rhino.build(bpy, nm, (0, 0, -0.03), rz, s)
            o.parent = c
            rhdrive(o, N, 0.5, 0.045, sd * 1.0, seed=sd)
        track(G, lambda f: dict(loc=(0, 0, 7.5 + 0.12 * math.sin(f * 0.05)), rot=(34 * ease((f - k1 - 14) / 56), 0, 0)))
        fly(k1, k2, [
            (k1, (-0.3, -5.6, 13.75), (0.08, 0, 13.3), 31, 5.4, 8),
            (k1 + 26, (-1.5, -7.2, 14.2), (0.05, 0, 12.9), 31, 7.2, 9),
            (earth_ - 4, (-5.2, -19.5, 13.6), (0, 0, 8.6), 30, 19, 11),
            (k2, (-5.6, -21.5, 13.2), (0, 0, 8.3), 30, 21, 11),
        ], smooth=5, full=[(k1 + 30, k2)])

    @x6.part(k2, k3)
    def _():
        af = mat6("Africa", (0.80, 0.68, 0.42), 0.7, 0.2)
        C = ["Kenya", "Ethiopia", "Somalia", "United Republic of Tanzania", "Uganda", "South Sudan", "Sudan", "Rwanda", "Burundi", "Democratic Republic of the Congo", "Zambia", "Malawi", "Mozambique", "Madagascar", "Zimbabwe", "Botswana", "South Africa", "Namibia", "Angola", "Congo", "Gabon", "Cameroon", "Central African Republic", "Chad", "Egypt", "Libya", "Eritrea", "Djibouti"]
        import json
        pr2.relief([c for c in C if c != "Kenya" and has(c)], 37.5, 0.4, 0.42, 0.35, af, bevel=0.05)
        k = pr2.relief(["Kenya"], 37.5, 0.4, 0.42, 0.95, mat6("Kenya", (0.10, 0.52, 0.24), 0.45, 0.4, coat=0.3), bevel=0.07)
        key(k, "scale", [(k2, (1, 1, 0.35), "LINEAR"), (kenya + 6, (1, 1, 0.35), "BACK_OUT"), (kenya + 17, (1, 1, 1))])
        o = say("KENYA", (0.2, -1.62, 1.0), 0.52, mat6("Wh", (0.97, 0.97, 0.97), 0.4), rot=(62, 0, 0), depth=0.10)
        popin(o, kenya + 12)
        for nm, at, rz, f in (("RhE_", (-0.45, 0.15, 0.96), 24, 12), ("RhF_", (0.72, 0.45, 0.96), -20, 17)):
            q = rhino.build(bpy, nm, at, rz, 0.42)
            f = kenya + f
            key(q, "location", [(f - 9, (at[0], at[1], 8), "QUAD_IN"), (f, at)])
            hide(q, f - 9)
            rhdrive(q, N, 0.3, 0.05, f, seed=f)
        fly(k2, k3, [
            (k2, (-3.4, -15.0, 15.0), (-0.8, 0.2, 0), 31, 20, 11),
            (k2 + 12, (-2.2, -9.0, 8.4), (-0.1, -0.2, 0.3), 31, 12, 9),
            (k3, (0.3, -6.1, 4.4), (0.15, -0.3, 0.75), 32, 7, 7),
        ], smooth=4, full=[(k2, k2 + 16)], seed=4)

    @x6.part(k3, None)
    def _():
        savanna(clear=((0, 0, 1.6), (-2.6, 1.4, 1.5), (2.4, 1.6, 1.5), (-3.2, -1.6, 0.6), (-1.6, -2.1, 0.6), (0, -2.35, 0.7), (1.6, -2.1, 0.6), (3.2, -1.6, 0.6)), seed=4, n=6500, trees=((-7, 12, 1.0), (9, 17, 1.1), (-20, 34, 1.2), (24, 40, 1.3), (2, 56, 1.3), (-44, 70, 1.5), (40, 84, 1.5)))
        a = rhino.build(bpy, "RhG_", (-1.55, 0.35, 0), 22, 1.0)
        b = rhino.build(bpy, "RhH_", (1.55, 0.65, 0), -18, 0.95)
        rhdrive(a, N, 0.35, 0.05, 1, down=lambda f: 0.9 * ease((f - nig - 6) / 16), seed=11)
        rhdrive(b, N, 0.35, 0.045, 3, down=lambda f: 0.7 * ease((f - nig - 10) / 16), seed=13)
        r_ = rif + 3
        for i, (x, y, fc, h) in enumerate(((-3.1, -1.5, -34, "beret"), (-1.55, -2.0, -12, "hat"), (0.0, -2.2, 0, "beret"), (1.55, -2.0, 12, "hat"), (3.1, -1.5, 34, "beret"))):
            p = ranger6(f"Rg{i}", i, h)
            soldier(p, N, (x, y, 0), fc, [(1, "low"), (r_ + 2 * abs(i - 2), "port")], (lambda f, i=i, x=x: ((x * 2.2 + 3.0 * math.sin(f * 0.045 + i * 1.3), -9, 1.6), 0.8)), start=1.5 + 1.9 * i)
        night(N, round(nig - 3), 12)
        fly(k3, N + 1, [
            (k3, (-5.6, -4.6, 1.25), (-1.6, -1.2, 1.25), 30, 4.3, 6),
            (rif - 4, (-2.9, -5.6, 1.35), (-0.6, -1.4, 1.25), 30, 4.6, 6),
            (rif + 16, (0.3, -5.5, 1.35), (0.15, -1.6, 1.28), 31, 3.5, 6),
            (day_ + 4, (2.6, -6.6, 1.35), (0.35, -1.0, 1.30), 30, 5.3, 7),
            (N, (1.3, -8.3, 1.75), (0.1, -0.4, 1.62), 29, 7.2, 8),
        ], smooth=5, seed=5, full=[(rif - 4, rif + 12), (nig - 4, nig + 12)])


def has(c):
    import io
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        return bool(len(pr2.country_polys([c])))


def orient(e, lat, lon):
    """turns the globe so that the point lies on top and north points away from the camera"""
    from mathutils import Matrix, Vector
    la, lo = math.radians(lat), math.radians(lon)
    up = Vector((math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)))
    no = Vector((-math.sin(la) * math.cos(lo), -math.sin(la) * math.sin(lo), math.cos(la)))
    ea = no.cross(up)
    M_ = Matrix((ea, no, up))                                                  # rows: world x = east, y = north, z = up
    e.rotation_mode = "QUATERNION"
    e.rotation_quaternion = M_.to_quaternion()


def night(N, f0, d=14, moon=True):
    """day turns into night from the frame f0 on"""
    w = bpy.context.scene.world.node_tree
    rp = next(n for n in w.nodes if n.type == "VALTORGB").color_ramp
    bg = [n for n in w.nodes if n.type == "BACKGROUND"]
    amb = next(b for b in bg if not b.inputs[0].is_linked)
    sg = kit3.srgb
    for el, c in ((rp.elements[0], (0.13, 0.19, 0.34)), (rp.elements[1], (0.025, 0.045, 0.12))):
        el.keyframe_insert("color", frame=f0)
        el.color = (*sg(c), 1)
        el.keyframe_insert("color", frame=f0 + d)
    for sock, v in ((amb.inputs[1], 0.34), (amb.inputs[0], (*sg((0.45, 0.60, 1.0)), 1))):
        sock.keyframe_insert("default_value", frame=f0)
        sock.default_value = v
        sock.keyframe_insert("default_value", frame=f0 + d)
    s = x6.S["sun"]
    for pth, v in (("energy", 1.5), ("color", sg((0.55, 0.70, 1.0)))):
        s.data.keyframe_insert(pth, frame=f0)
        setattr(s.data, pth, v)
        s.data.keyframe_insert(pth, frame=f0 + d)
    r0 = tuple(s.rotation_euler)
    key(s, "rotation_euler", [(f0, r0), (f0 + d, (math.radians(50), 0, math.radians(38)))])
    for n in ("PeakA", "PeakB"):
        m = bpy.data.materials.get(n)
        if m:
            for q in m.node_tree.nodes:
                if q.type == "EMISSION":
                    q.inputs[1].keyframe_insert("default_value", frame=f0)
                    q.inputs[1].default_value = 0.16
                    q.inputs[1].keyframe_insert("default_value", frame=f0 + d)
    st = pr5.stars(420, 300, 3, 0.55)
    hide(st, f0 + d // 2)
    if moon:
        o = kit3.sphere(9.0, (-46, 210, 62), kit3.emit("Moon6", (1.0, 0.98, 0.90), 1.5), None, 40)
        key(o, "location", [(f0, (-46, 210, -16), "CUBIC_OUT"), (f0 + d + 16, (-46, 210, 62))])
        hide(o, f0)


@scene("r3")
def r3(N):
    setup(N)
    bright(sun=(44, 0, -46), energy=3.0, amb=0.55)
    sud, y17, tin, jok, prof, mean, fate, lit, six, five, grs = T("Sudan."), T("In 2017,"), T("Tinder."), T("I'm not joking."), T("His profile"), T("don't mean"), T("but the fate"), T("literally"), T("Six feet"), T("Five thousand"), T("Loves grass.")
    cut = round(six - 5)
    AT = (-1.5, 1.35, 0)

    @x6.part(None, cut)
    def _():
        savanna(clear=((-1.5, 1.3, 1.7), (-1.5, -0.6, 1.5), (-0.4, -1.3, 1.2), (1.3, 0.2, 1.7), (1.4, -1.5, 1.5), (-2.6, -2.2, 1.2), (-0.8, -3.0, 1.3), (0.9, -3.4, 1.3), (3.4, -0.4, 1.6), (4.6, -0.6, 1.2), (2.6, -2.6, 1.3)), seed=9, n=6500, trees=((-8, 14, 1.0), (8, 19, 1.1), (-20, 34, 1.2), (24, 40, 1.3), (2, 56, 1.3), (-44, 70, 1.5)))
        o = rhino.build(bpy, "RhS_", AT, 20, 1.08)
        land = round(tin - 3)
        rhdrive(o, N, lambda f: 0.35 * ease((f - 40) / 14) * (1 - ease((f - 62) / 12)) - 0.75 * ease((f - land) / 8) * (1 - ease((f - jok) / 20)) + 0.1 * math.sin(f * 0.05), down=lambda f: 0.7 * (1 - ease((f - 10) / 16)) - 0.55 * ease((f - 82) / 12) * (1 - ease((f - 120) / 12)), seed=8)
        sq = o.data.shape_keys.key_blocks["squash"]
        x6.curves(sq, "value", list(range(0, N + 3)), [0.5 * math.exp(-(f - land) / 5) * math.cos((f - land) * 0.9) if f >= land else 0 for f in range(0, N + 3)])
        s = say("SUDAN", (-1.55, -0.45, 0.03), 0.72, goldm(), rot=(90, 0, 3), depth=0.14)
        popin(s, sud - 2)
        popout(s, y17 + 4)
        q = say("2017", (-2.75, -1.0, 0.03), 0.70, ink(), rot=(90, 0, 10), depth=0.14)
        popin(q, y17 + 8)
        popout(q, land - 14)
        # the keeper takes his picture
        k = ranger6("Keeper", 1, "hat", glasses=False)
        kx, ky = 0.95, -0.35
        hp = ((0.02, 0.40, 1.50), 1.0, (-0.15, 0.25, 0.95), (-0.9, 0.35, 0.1))
        way = lambda f: (kx + 3.4 * (1 - ease((f - y17 - 2) / 30, "out")) + 4.2 * ease((f - land + 30) / 28, "in"), ky, 0)  # noqa: E731
        perform(k, N, [(0, "104_19", 1.5, 1.2, -75), (y17 + 24, "77_02", 4.0, 1, -128), (land - 30, "104_19", 1.5, 1.35, 88)], way, lambda f: ((AT[0] + 0.9, AT[1] - 1.3, 1.25), 0.9) if f < land - 28 else ((9, 0, 1.5), 0.6),
                R=[(1, "down"), (y17 + 22, "down"), (y17 + 34, hp), (land - 34, hp), (land - 24, "down")], L=[(1, "down"), (y17 + 22, "down"), (y17 + 34, hp), (land - 34, hp), (land - 24, "down")])
        hideP(k, y17 - 2, land + 2)
        a = math.radians(-128)
        fw = Vector((math.sin(a), -math.cos(a), 0))
        sp = phone6((0, 0, 0), 0.165, "profile.png", glow=0.2)
        pos = Vector((kx, ky, 1.50)) + fw * 0.50
        sp.location = tuple(pos + Vector((0, 0, -0.03)))
        sp.rotation_euler = (0, math.radians(0), math.radians(-128 + 180))
        hide(sp, y17 + 34, land - 30)
        for j, ff in enumerate((y17 + 46, y17 + 62)):
            l_ = kit3.light("AREA", tuple(pos + fw * 0.06), 0, 0.3, (1, 1, 1))
            l_.rotation_euler = (math.radians(90), 0, math.radians(-128))
            for f, v in ((ff - 1, 0), (ff, 900), (ff + 2, 500), (ff + 5, 0)):
                l_.data.energy = v
                l_.data.keyframe_insert("energy", frame=f)
            fl = kit3.sphere(0.05, tuple(pos + fw * 0.03 + Vector((0, 0, 0.10))), kit3.emit("Flash6", (1, 1, 1), 18), None, 16)
            key(fl, "scale", [(ff - 1, (0.01,) * 3), (ff, (2.6,) * 3), (ff + 5, (0.01,) * 3)])
            hide(fl, ff, ff + 5)
        # the giant phone
        H_ = 3.35
        px, py = 1.30, -0.05
        ph = phone6((px, py, 0.0), H_, "profile.png")
        key(ph, "location", [(land - 9, (px, py, 9.5), "QUAD_IN"), (land, (px, py, 0.0), "LINEAR")])
        key(ph, "rotation_euler", [(land, (0, 0, math.radians(-7)), "SINE_OUT"), (land + 3, (math.radians(4), 0, math.radians(-7)), "SINE_IN_OUT"), (land + 8, (math.radians(-2), 0, math.radians(-7)), "SINE_IN_OUT"), (land + 13, (0, 0, math.radians(-7)))])
        hide(ph, land - 9)
        dust((px, py, 0.02), land, 26, 1.3, 0.34, 5)
        # our hero comes out from behind it
        he = pr4.hero("Hero")
        wy = path([(land + 4, (2.0, 1.0, 0)), (jok - 4, (2.85, 0.05, 0)), (jok + 6, (3.0, -0.25, 0))])
        perform(he, N, [(0, "104_19", 1.5, 1.0, 65), (jok - 2, "77_02", 3.0, 1, -14)], wy, lambda f: ((2.1, -8, 1.7), 0.85) if f < prof - 6 else ((px, py - 0.6, 2.2), 0.8),
                R=[(1, "down"), (jok + 1, "down"), (jok + 11, "shrug"), (prof - 10, "shrug"), (prof + 6, "down")], L=[(1, "down"), (jok + 1, "down"), (jok + 11, "shrug"), (prof - 10, "shrug"), (prof + 6, "down")])
        hideP(he, land + 2)
        # his words
        Y = -0.55
        for s, z, f in ((["I don't mean to be", "too forward,"], 2.42, mean - 3), (["but the fate", "of the species"], 1.28, fate - 1), (["literally", "depends on me."], 0.14, lit - 1)):
            b = bubble(s, (-2.36, Y, z), 0.25, tail=1, mat=mat6("BubP", (0.96, 0.30, 0.46), 0.4, 0.4, coat=0.3) if z < 1 else None, tm=mat6("BubT", (0.99, 0.99, 0.99), 0.5) if z < 1 else None)
            b.rotation_euler.z = math.radians(7)
            popin(b, f, 1.0, 10)
        fly(1, cut, [
            (1, (1.5, -3.2, 0.85), (-0.55, 0.2, 1.05), 32, 3.6, 5),
            (sud + 6, (-0.3, -5.2, 1.0), (-1.45, 0.4, 0.98), 31, 5.2, 7),
            (y17 + 26, (-0.2, -6.0, 1.35), (-0.75, 0.3, 1.12), 30, 6.0, 8),
            (y17 + 58, (2.05, -2.15, 1.90), (-0.35, 0.5, 1.22), 30, 3.0, 6),
            (land - 8, (0.9, -7.4, 1.5), (0.1, 0, 1.45), 29, 7, 8),
            (land + 12, (0.9, -7.2, 1.35), (0.55, 0, 1.62), 29, 7, 8),
            (jok + 14, (2.0, -6.2, 1.55), (1.75, 0, 1.50), 30, 6.0, 8),
            (prof + 14, (0.2, -6.9, 1.75), (-0.55, 0, 1.76), 30, 6.3, 9),
            (mean + 10, (-0.9, -7.0, 1.80), (-1.25, 0, 1.80), 30, 6.3, 9),
            (fate, (-1.15, -6.9, 1.80), (-1.45, 0, 1.80), 30, 6.2, 9),
            (lit + 10, (-1.15, -6.6, 1.68), (-1.50, 0, 1.74), 30, 6.0, 9),
            (cut, (-1.1, -6.2, 1.50), (-1.48, 0, 1.68), 30, 5.6, 9),
        ], smooth=5, shakes=((land, 0.07, 14),), full=[(land - 12, land + 10)])

    @x6.part(cut, None)
    def _():
        d = round(five - 1)
        e, pl = scale6((0, 0, 0), [(0, 0), (d, 5000)], w=3.9, d=2.4, N=N)
        fs = list(range(0, N + 3))
        dz = [0.0 if f < d else -0.055 * (1 - math.exp(-(f - d) / 3.0) * math.cos((f - d) * 0.75)) for f in fs]
        x6.curves(pl, "location", fs, [(0, 0, z) for z in dz])
        o = rhino.build(bpy, "RhT_", (0, 0, 0), 62, 1.0)
        # he hangs a hand's breadth above the plate until the word, then comes down with his whole weight
        zz = [0.28 + dz[f] + (0.0 if f >= d else 0.42 * min(1.0, max(0.0, 1 - ((f - d + 6) / 6) ** 2)) if f >= d - 6 else 0.42) for f in fs]
        x6.curves(o, "location", fs, [(-0.15, 0, z) for z in zz])
        rhdrive(o, N, lambda f: -0.25 + 0.55 * ease((f - six - 6) / 12) + 0.05 * math.sin(f * 0.1), down=lambda f: 1.35 * ease((f - grs - 2) / 12), seed=4)
        sq = o.data.shape_keys.key_blocks["squash"]
        x6.curves(sq, "value", fs, [1.0 * math.exp(-(f - d) / 5) * math.cos((f - d) * 0.8) if f >= d else 0 for f in fs])
        for x, y in ((-1.2, -0.5), (-1.0, 0.6), (0.7, -0.6), (0.8, 0.5)):
            dust((x, y, 0.28), d, 9, 0.6, 0.2, int(20 + x * 5))
        r = ruler6((-2.35, 0.25, 0), 7, k=1.0)
        r.scale = (1.25, 1.25, 1.0)
        key(r, "location", [(cut - 1, (-2.35, 0.25, -2.3), "BACK_OUT"), (six + 9, (-2.35, 0.25, 0))])
        n6 = say("6 ft", (-2.55, 0.15, 2.45), 0.62, ink(), depth=0.12)
        popin(n6, six + 3)
        n5 = say("5,000 lb", (0.30, 0.9, 2.95), 0.58, ink(), depth=0.12)
        popin(n5, d + 3)
        g = np.random.default_rng(3)
        f0 = round(grs - 2)
        for i in range(3):
            gm = grassmat("GrassF", (0.16, 0.36, 0.06), (0.46, 0.72, 0.18))
            src = tuft(f"Fresh{i}", 26, 0.62, 0.16, 40 + i, gm, 0.014)
            for j in range(13):
                a = g.uniform(0, 6.28)
                p = (1.35 + 0.75 * math.cos(a) * g.random() ** 0.5 if j % 3 else -1.6 + 3.2 * g.random(), -0.95 + 0.45 * math.sin(a) if j % 3 else -1.15, 0.28 - 0.05)
                t = x6.link(bpy.data.objects.new("Fr", src.data))
                t.location, t.rotation_euler = p, (0, 0, a)
                popin(t, f0 + int(6 * g.random()), float(g.uniform(0.7, 1.15)), 9)
        for i in range(9):
            h = heart6((0, 0, 0), float(g.uniform(0.26, 0.46)))
            x0, y0, t0 = 1.35 + g.uniform(-0.5, 0.5), -0.9 + g.uniform(-0.3, 0.3), grs + 12 + 3.2 * i
            track(h, lambda f, x0=x0, y0=y0, t0=t0, i=i: dict(loc=(x0 + 0.16 * math.sin((f - t0) * 0.16 + i), y0, 1.25 + 0.042 * (f - t0)), rot=(90, 12 * math.sin((f - t0) * 0.2 + i), 18 * math.sin((f - t0) * 0.1)), scale=float(min(1, max(0.001, (f - t0) / 7)) * (1 - ease((f - t0 - 26) / 12)) + 0.001)))
            hide(h, t0, t0 + 38)
        fly(cut, N + 1, [
            (cut, (-3.6, -5.6, 1.9), (-1.25, 0, 1.25), 30, 5.9, 8),
            (six + 16, (-2.7, -6.2, 2.0), (-0.85, 0, 1.45), 30, 6.2, 8),
            (five + 10, (0.6, -7.2, 2.2), (0.55, 0, 1.55), 30, 7.0, 8),
            (grs - 2, (1.5, -6.7, 2.1), (0.75, 0, 1.45), 30, 6.6, 8),
            (grs + 18, (2.5, -4.3, 1.35), (0.95, -0.35, 1.02), 32, 4.0, 6),
            (N, (2.4, -4.0, 1.35), (1.0, -0.35, 1.08), 32, 3.9, 6),
        ], smooth=4.5, seed=7, shakes=((d, 0.06, 14),), full=[(d - 8, d + 12)])


def sunset(N):
    """low sun behind the scene, orange air"""
    sg = kit3.srgb
    kit3.world((0.40, 0.46, 0.70), (1.0, 0.72, 0.46), 0.60, (1.0, 0.86, 0.80))
    s = kit3.light("SUN", (0, 0, 30), 3.6, 1.5, (1.0, 0.66, 0.38))
    s.rotation_euler = (math.radians(74), 0, math.radians(152))
    f = kit3.light("SUN", (0, 0, 30), 0.9, 20, (1.0, 0.84, 0.74))             # soft light from the side of the camera
    f.rotation_euler = (math.radians(55), 0, math.radians(-35))
    x6.S.update(sun=s, sun0=3.6)
    o = sphere(15.0, (118, 300, 20), kit3.emit("SunD", (1.0, 0.86, 0.60), 3.0), None, 48)
    o.visible_shadow = False
    del sg
    return s


def fadeable(o):
    """gives the object its own materials that fade with the alpha of its colour"""
    for sl in o.material_slots:
        m = sl.material.copy()
        nt = m.node_tree
        out = nt.nodes["Material Output"]
        src = out.inputs[0].links[0].from_socket
        mx, tr, oi, em, ad = (nt.nodes.new("ShaderNode" + n) for n in ("MixShader", "BsdfTransparent", "ObjectInfo", "Emission", "AddShader"))
        del em, ad
        nt.links.new(oi.outputs["Alpha"], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(src, mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs[0])
        sl.link = "OBJECT"
        sl.material = m


@scene("r4")
def r4(N):
    setup(N, bounces=(5, 2, 3, 6, 24))
    sunset(N)
    yr, died, two, fem = T("A year"), T("died."), T("two."), T("female.")
    savanna(clear=((-3.3, 0.2, 1.7), (0, 0.5, 1.8), (3.3, 0.2, 1.7), (-1.5, -1.6, 1.4), (0, -1.9, 1.4), (1.5, -1.6, 1.4), (0, -3.4, 1.3)), seed=12, n=6500, trees=((-10, 15, 1.1), (12, 21, 1.2), (-22, 38, 1.2), (27, 42, 1.3), (-3, 58, 1.3), (-44, 70, 1.5)), mountain=False)
    A = [rhino.build(bpy, nm, at, rz, s) for nm, at, rz, s in (("Rh1_", (-3.2, 0.1, 0), 34, 1.0), ("Rh2_", (0, 0.7, 0), 4, 1.08), ("Rh3_", (3.2, 0.3, 0), -34, 0.95))]
    f0 = round(died - 2)
    g = lambda f: ease((f - f0 - 10) / 26)                                    # noqa: E731
    rhdrive(A[0], N, lambda f: 0.15 * math.sin(f * 0.05) + 0.75 * g(f) * (1 - 0.55 * ease((f - fem + 2) / 14)), down=lambda f: 0.5 * ease((f - f0 - 20) / 20) * (1 - ease((f - two - 4) / 14)), ph=1, seed=2)
    rhdrive(A[1], N, lambda f: 0.12 * math.sin(f * 0.05), down=lambda f: 0.35 * ease((f - 4) / 24), seed=6)
    rhdrive(A[2], N, lambda f: 0.15 * math.sin(f * 0.045) - 0.75 * g(f) * (1 - 0.55 * ease((f - fem + 2) / 14)), down=lambda f: 0.5 * ease((f - f0 - 24) / 20) * (1 - ease((f - two - 4) / 14)), ph=2, seed=3)
    o = A[1]
    fadeable(o)
    fs = list(range(0, N + 3))
    x6.curves(o, "color", fs, [(1, 1, 1, 1 - ease((f - f0) / 26)) for f in fs])
    hide(o, None, f0 + 27)
    # he goes up in little golden lights
    r = np.random.default_rng(5)
    me = o.data
    V = np.array([v.co for v in me.vertices]) * 1.08
    a = math.radians(4)
    V = np.stack([V[:, 0] * math.cos(a) - V[:, 1] * math.sin(a), V[:, 0] * math.sin(a) + V[:, 1] * math.cos(a) + 0.7, V[:, 2]], 1)
    gl = kit3.emit("Mote6", (1.0, 0.74, 0.30), 5.0)
    src = sphere(0.022, (0, 0, -70), gl, None, 10).data
    for i in r.choice(len(V), 170, False):
        p = V[i]
        b = f0 + 2 + 20 * r.random()
        L = 46 + 26 * r.random()
        fr = np.arange(0, int(L) + 1)
        u = fr / L
        ph, am, hh = r.uniform(0, 6.28), r.uniform(0.1, 0.35), r.uniform(1.6, 3.8)
        q = x6.link(bpy.data.objects.new("Mote", src))
        x6.curves(q, "location", fr + round(b), np.stack([p[0] * (1 + 0.15 * u) + am * np.sin(ph + 5 * u), p[1] - 0.1 * u + am * np.cos(ph + 4 * u), p[2] + hh * u ** 1.5], 1))
        sz = np.maximum(0.001, np.minimum(1, u * 7) * (1 - u) ** 0.7 * r.uniform(0.6, 1.5))
        x6.curves(q, "scale", fr + round(b), np.stack([sz] * 3, 1))
        vis(q, round(b), round(b) + int(L))
    n = say("2018", (0, -1.55, 0.03), 0.62, mat6("Wh", (0.97, 0.97, 0.97), 0.4), depth=0.14)
    popin(n, yr + 6)
    popout(n, two - 16)
    n = number("2", (0, 0.35, 0.03), 1.75, goldm("Gold2", 0.26, 0.35), 0.30)
    popin(n, two - 2)
    dust((0, 0.3, 0.02), two, 14, 0.9, 0.2, 6)
    for x, y, i in ((-3.05, 0.15, 0), (3.05, 0.35, 1)):
        e = sexsign("f", (x, y - 0.55, 1.72), 0.7)
        track(e, lambda f, x=x, y=y, i=i: dict(loc=(x, y - 0.55, 1.72 + 0.05 * math.sin(f * 0.16 + i)), rot=(0, 0, 16 * math.sin(f * 0.09 + i))))
        popin(e, fem - 4 + 5 * i, 0.7)
    fly(1, N + 1, [
        (1, (-0.9, -8.2, 1.05), (0, 0, 1.15), 31, 8.4, 8),
        (f0 + 10, (-0.35, -7.2, 1.10), (0, 0, 1.30), 31, 7.6, 8),
        (two - 4, (0.15, -7.5, 1.15), (0, 0, 1.30), 31, 7.6, 8),
        (fem, (0.5, -8.3, 1.25), (0, 0, 1.42), 30, 8.4, 9),
        (N, (0.8, -7.9, 1.25), (0, 0, 1.45), 30, 8.0, 9),
    ], smooth=6, seed=3)


@scene("r5")
def r5(N):
    setup(N, bounces=(6, 2, 4, 8, 32))
    bright(sun=(46, 0, -36), energy=2.7)
    end_, but, froz, last, coll, fatu, far, t39, wait, for_, now, ther = T("the end"), T("But"), T("frozen"), T("the last males"), T("They collected"), T("Fatu."), T("And so far,"), T("thirty-nine"), T("They're waiting"), T("for another"), T("So right now"), T("a thermos.")
    k1, k2, k3, k4 = round(coll - 4), round(far - 4), round(wait - 4), round(now - 4)
    lab = pr2.checker("LabT", (0.92, 0.94, 0.95), (0.80, 0.86, 0.89), 0.6, 0.2, 0)

    @x6.part(None, k1)
    def _():
        W_, H_ = 8.4, 4.3
        st = kit3.noise_mat("Stg", (0.36, 0.20, 0.10), (0.50, 0.30, 0.16), 3, 0.45, 0.3, 0.1, 20, dist=0.01)
        box((W_ + 1.2, 3.0, 0.5), (0, -0.4, 0.25), st, 0.03)
        c = curtain((0, 0, 0.5), W_, H_, [(1, 0.12), (8, 0.12), (end_ - 2, 1.0), (but + 1, 1.0), (but + 15, 0.0)], N)
        for sx in (-1, 1):
            cyl(0.22, H_ + 1.0, (sx * (W_ / 2 + 0.35), 0, 0), goldm("GoldSoft", 0.34, 0.05), n=32, origin="b")
            sphere(0.34, (sx * (W_ / 2 + 0.35), 0, H_ + 1.2), goldm(), None, 28)
        t = say("THE END", (0, -0.75, 2.15), 1.0, goldm(), depth=0.18)
        popin(t, end_ - 1)
        key(t, "location", [(but, (0, -0.75, 2.15), "BACK_IN"), (but + 9, (0, -0.75, 8.5))])
        hide(t, None, but + 9)
        # the rhinos on the stage before the curtain falls
        for nm, x, rz in (("Re1", -1.5, 28), ("Re2", 1.5, -28)):
            o = rhino.build(bpy, nm, (x * 1.1, 2.15, 0.5), rz * 1.3, 0.72)
            rhdrive(o, N, 0.3, 0.05, x, seed=3)
            hide(o, None, end_ + 8)
        # the laboratory behind it
        island(9.5, 6.0, (0, 4.6, 0), 0.5, tiles=lab)
        z = 0.5
        st_ = x6.Stage(end_ + 5, None)
        wl = mat6("LabW", (0.84, 0.90, 0.93), 0.8)
        box((9.3, 0.14, 4.0), (0, 7.3, z + 2.0), wl, 0.02)
        for x in (-3.4, 3.4):
            dewar((x, 6.3, z), 1.25)
            dewar((x * 0.72, 6.5, z), 0.95)
        D = Vector((0, 3.6, z))
        e, lid = dewar(tuple(D), 1.35)
        lf = round(but + 20)
        key(lid, "location", [(lf, (0, 0, 1.30), "BACK_IN_OUT"), (lf + 12, (0.62, 0.0, 1.62))])
        key(lid, "rotation_euler", [(lf, (0, 0, 0)), (lf + 12, (0, math.radians(38), 0))])
        vapor((D.x, D.y, z + 1.30 * 1.35), lf + 2, k1 + 4, N, 1.5, 0.34, 0.75, life=36, seed=2, rim=0.34)
        m = medic("Doc", look=dict(nose=0.3, cheeks=0.6, smile=0.9))
        perform(m, N, [(0, "77_02", 3.0, 1, -38)], (1.55, 3.75, z), lambda f: ((0, 3.2, z + 2.2), 0.85), R=[(1, "hips")], L=[(1, "down"), (lf + 4, "down"), (lf + 18, "present")])
        # the ice with the frozen swimmers
        ice = empty((0, 0, 0), "Ice")
        icecube((0, 0, 0), 1.0, ice)
        for i, (x, y_, zz, a) in enumerate(((0.10, -0.08, 0.24, 8), (-0.02, 0.05, -0.02, 176), (0.12, -0.05, -0.27, -6))):
            s_ = swimmer((x, y_, zz), 0.62, N, i, ice, True, wag=False)
            s_.rotation_euler = (0, math.radians(a), 0)
            fs = list(range(0, N + 3))
            x6.curves(s_, "location", fs, [(x + 0.008 * math.sin(f * 2.3 + i), y_, zz + 0.006 * math.sin(f * 1.9 + 2 * i)) for f in fs])   # they shiver
        up = lf + 8
        P0, P1 = Vector((0, 3.6, z + 1.1)), Vector((-0.35, 2.3, z + 2.35))
        track(ice, lambda f: dict(loc=tuple(P0.lerp(P1, ease((f - up) / 26, "s")) + Vector((0, 0, 0.45 * math.sin(math.pi * min(1, max(0, (f - up) / 26))) + 0.03 * math.sin(f * 0.1)))), rot=(7 * math.sin(f * 0.05), 5 * math.sin(f * 0.07), -14 + 20 * math.sin(f * 0.035)), scale=0.30 + 0.75 * ease((f - up) / 26, "s")))
        hide(ice, up)
        st_.end()
        sg = sexsign("m", (0, 0, 0), 0.55)
        popin(sg, last - 2, 0.55)
        track(sg, lambda f: dict(loc=(0.72, 2.0, z + 2.05 + 0.04 * math.sin(f * 0.12)), rot=(0, 0, 14 * math.sin(f * 0.08))))
        fly(1, k1, [
            (1, (-1.2, -8.2, 2.5), (0, 0, 2.35), 29, 8.4, 8),
            (end_ + 6, (-0.3, -7.4, 2.5), (0, 0, 2.45), 30, 7.2, 8),
            (but + 2, (0, -6.9, 2.5), (0, 0, 2.45), 30, 6.6, 8),
            (but + 20, (0.1, -2.6, 2.35), (0.1, 3.4, 1.95), 30, 6.0, 7),
            (froz + 8, (0.3, -1.35, 2.70), (0.05, 3.0, 2.45), 32, 3.9, 5),
            (k1, (0.55, -0.9, 2.85), (0.05, 2.9, 2.70), 33, 3.4, 5),
        ], smooth=5, full=[(but, but + 22)])

    @x6.part(k1, k2)
    def _():                                                                    # noqa: F811
        island(8.6, 5.2, (0, 0, 0), 0.16, tiles=lab)
        o = rhino.build(bpy, "RhF1", (-1.5, 0.5, 0.17), 48, 0.95)
        rhdrive(o, N, lambda f: 0.25 * math.sin(f * 0.06) + 0.3 * ease((f - fatu) / 10), seed=9)
        m = medic("Vet", look=dict(nose=0.2, cheeks=0.8, smile=0.8), hair=(0.05, 0.035, 0.03), style="short", skin="brown")
        hx, hy = 1.95, -0.15
        bw = ((0.06, 0.44, 1.08), 1.0, (-0.25, 0.95, 0.0), (0, 0, 1.0))
        perform(m, N, [(0, "77_02", 5.0, 1, -66)], (hx, hy, 0.17), lambda f: ((0.6, -0.7, 1.7), 0.8), R=[(1, bw)], L=[(1, bw)])
        a = math.radians(-66)
        C = Vector((hx + math.sin(a) * 0.52, hy - math.cos(a) * 0.52, 0.17 + 1.13))
        gm = glass6("Dish6", (0.96, 0.985, 1.0), (0.62, 0.80, 0.93), 2.0, 0.7)
        kit3.lathe([(0.001, 0.0), (0.20, 0.0), (0.25, 0.02), (0.28, 0.13), (0.275, 0.13), (0.24, 0.03), (0.20, 0.012), (0.001, 0.012)], tuple(C), gm, (0, 0, 0), None, 48)
        sh = mat6("EggM", (1.0, 0.76, 0.56), 0.35, 0.4, coat=0.5)
        for i in range(6):
            e = empty((0, 0, 0), "Egg")
            sphere(0.085, (0, 0, 0), glass6("CellG", (1.0, 0.95, 0.90), (1.0, 0.72, 0.52), 2.0, 0.5), e, 32)
            sphere(0.050, (0, 0, 0), sh, e, 24)
            P0 = Vector((-1.2, -0.25, 1.15))
            aa = i * 2.39
            P1 = C + Vector((0.105 * math.sqrt(i) * 0.75 * math.cos(aa), 0.105 * math.sqrt(i) * 0.75 * math.sin(aa), 0.10 + 0.0 * i))
            b = coll + 8 + 5.0 * i

            def eg(f, P0=P0, P1=P1, b=b, i=i):
                u = min(1, max(0, (f - b) / 24))
                q = ease(u)
                p = P0.lerp(P1, q) + Vector((0, -0.35 * math.sin(math.pi * q), (0.75 + 0.07 * i) * math.sin(math.pi * q)))
                return dict(loc=tuple(p), rot=(f * 3, f * 4, 0), scale=(0.3 + 1.7 * math.sin(math.pi * min(1, u * 1.0)) ** 0.7 * (u < 0.999) + 0.72 * u))
            track(e, eg)
            hide(e, b)
        s = sexsign("f", (-1.5, 0.75, 2.05), 0.62)
        popin(s, fatu - 2)
        n = say("FATU", (-1.55, -0.95, 0.17), 0.42, ink(), rot=(90, 0, 6), depth=0.10)
        popin(n, fatu - 2)
        fly(k1, k2, [
            (k1, (-1.9, -5.4, 1.5), (-0.55, 0, 1.15), 31, 5.2, 7),
            (fatu, (0.2, -5.0, 1.65), (0.15, 0, 1.20), 31, 4.8, 7),
            (k2, (1.1, -3.6, 1.75), (0.95, -0.2, 1.22), 33, 3.4, 5),
        ], smooth=5, seed=2)

    @x6.part(k2, k3)
    def _():                                                                    # noqa: F811
        # swimmers meet eggs, a bright dot, and there is one embryo more
        L = []
        for j in range(3):
            for i in range(13):
                L.append(((i - 6) * 0.50, 0.25 * j, 2.62 - 0.52 * j))
        g = random.Random(6)
        order = list(range(39))
        g.shuffle(order)
        t0, t1 = k2 + 20, t39 + 12
        T_ = {}
        for n, i in enumerate(order):
            T_[i] = t0 + (t1 - t0) * (n / 38) ** 0.80
        big = (L[19][0], L[19][1], L[19][2])
        for i, p in enumerate(L):
            e = empty(p, "Spot")
            eg = empty((0, 0, 0), "EggE", e)
            sphere(0.17, (0, 0, 0), glass6("CellG", (1.0, 0.95, 0.90), (1.0, 0.72, 0.52), 2.0, 0.5), eg, 32)
            sphere(0.090, (0, 0, 0), mat6("EggM", (1.0, 0.76, 0.56), 0.35, 0.4, coat=0.5), eg, 24)
            f = round(T_[i])
            hide(eg, None, f)
            c = cell((0, 0, 0), 0.215, 8 if i % 3 else 12, i, e)
            key(c, "scale", [(f, (0.55,) * 3, "BACK_OUT"), (f + 9, (1, 1, 1))])
            hide(c, f)
            fl = sphere(0.20, (0, 0, 0), kit3.emit("Flash7", (1.0, 0.93, 0.78), 9), e, 20)
            key(fl, "scale", [(f - 1, (0.2,) * 3, "QUAD_OUT"), (f + 1, (1.1,) * 3, "QUAD_IN"), (f + 4, (0.01,) * 3)])
            hide(fl, f - 1, f + 4)
            s = swimmer((0, 0, 0), 0.46, N, i, None, True)
            a0 = g.uniform(-0.9, 0.9) + (math.pi if g.random() < 0.5 else 0)
            b = f - 34

            def sw(q, p=p, a0=a0, f=f, i=i):
                u = min(1, max(0, (q - f + 34) / 34))
                d = (1 - u) * 3.4
                y = 0.16 * math.sin(q * 0.28 + i) * min(1, d)
                aa = a0 + 0.35 * math.sin(i + 2.0 * (1 - u))
                return dict(loc=(p[0] - (d + 0.12) * math.cos(aa) - y * math.sin(aa) * 0.3, p[1] - 0.45 * (1 - u), p[2] - (d + 0.12) * math.sin(aa) + y), rot=(0, -math.degrees(aa) + 14 * math.cos(q * 0.28 + i), 0))
            track(s, sw)
            hide(s, b, f)
        del big
        # the counter
        ts = sorted(round(v) for v in T_.values())
        at = (0, 0.3, 0.06)
        k = 0
        prev = k2
        for v in sorted(set(ts)) + [None]:
            if v is None:
                break
            k_ = sum(1 for q in ts if q <= v)
            nx = min([q for q in ts if q > v] or [None], default=None) if any(q > v for q in ts) else None
            o = number(str(k_), at, 1.18, ink() if k_ < 39 else goldm(), 0.20)
            vis(o, v, nx)
            if k_ == 39:
                key(o, "scale", [(v, tuple(x * 1.5 for x in o.scale), "BACK_OUT"), (v + 9, tuple(o.scale))])
            k = k_
        del k, prev
        fly(k2, k3, [
            (k2, (-2.1, -3.4, 2.5), (-0.6, 0.2, 2.25), 30, 3.6, 6),
            (k2 + 26, (-1.3, -5.6, 2.15), (-0.2, 0.2, 1.75), 30, 5.9, 7),
            (t39 + 8, (0.7, -6.2, 1.85), (0, 0.2, 1.50), 30, 6.2, 8),
            (k3, (0.9, -5.7, 1.80), (0, 0.2, 1.52), 30, 5.7, 8),
        ], smooth=5, seed=3)

    @x6.part(k3, k4)
    def _():                                                                    # noqa: F811
        island(11.5, 5.6, (1.9, 0, 0), 0.16, tiles=lab)
        z = 0.17
        D = Vector((-1.35, 0, z))
        e, lid = dewar(tuple(D), 1.45)
        cl = round(for_ - 8)
        key(lid, "location", [(k3, (0.66, 0.12, 1.66)), (cl - 14, (0.66, 0.12, 1.66), "SINE_IN_OUT"), (cl - 5, (0, 0, 1.52), "QUAD_IN"), (cl, (0, 0, 1.30))])
        key(lid, "rotation_euler", [(k3, (0, math.radians(36), 0)), (cl - 14, (0, math.radians(36), 0), "SINE_IN_OUT"), (cl - 5, (0, 0, 0))])
        top = D + Vector((0, 0, 1.28 * 1.45))
        vapor(tuple(top), k3 - 30, cl - 2, N, 1.5, 0.36, 0.9, life=36, seed=4, rim=0.36)
        g = random.Random(8)
        for i in range(39):
            c = cell((0, 0, 0), 0.115, 8 if i % 3 else 12, i)
            a0, f = i * 2.39996, k3 + 2 + (cl - 34 - k3) * i / 38
            r0, h0 = 0.75 + 0.85 * g.random(), 1.0 + 0.9 * g.random()

            def cs(q, a0=a0, f=f, r0=r0, h0=h0):
                u = min(1, max(0, (q - f) / 20))
                w = ease(u)
                r_ = (r0 + 0.06 * math.sin(q * 0.07 + a0)) * (1 - w) ** 1.1 + 0.05 * w
                a = a0 + 0.028 * (q - k3) + 3.2 * w
                zz = h0 * (1 - w) + 0.5 * math.sin(math.pi * w) - 0.75 * max(0, u - 0.6) / 0.4
                return dict(loc=(top.x + r_ * math.cos(a), top.y + r_ * math.sin(a), top.z + zz), rot=(q * 2, q * 3, 0))
            track(c, cs)
            hide(c, None, f + 20)
        # the other kind of rhino, waiting
        from human import flat_mat as _fm                                      # noqa: F401
        o = rhino.build(bpy, "RhW_", (3.45, 0.45, z), -52, 1.18)
        sk = o.data.materials[0].copy()
        for nd in sk.node_tree.nodes:
            if nd.type == "VALTORGB":
                nd.color_ramp.elements[0].color = (*kit3.srgb((0.36, 0.30, 0.26)), 1)
                nd.color_ramp.elements[1].color = (*kit3.srgb((0.52, 0.44, 0.37)), 1)
                break
        o.data.materials[0] = sk
        rhdrive(o, N, lambda f: 0.2 * math.sin(f * 0.05) - 0.4 * ease((f - for_ - 10) / 14), seed=12)
        # thinks of a calf
        ca = T("carry")
        B = Vector((3.35, 0.2, 3.25))
        for i, (p, r) in enumerate((((2.55, -0.15, 2.35), 0.075), ((2.75, -0.05, 2.58), 0.12))):
            popin(sphere(r, p, mat6("BubW", (0.97, 0.97, 0.98), 0.4, 0.4), None, 24), ca - 8 + 3 * i)
        bb = empty(tuple(B), "Think")
        for i, (x, zz, r) in enumerate(((0, 0, 0.62), (-0.52, -0.08, 0.44), (0.55, -0.05, 0.47), (-0.28, 0.30, 0.42), (0.30, 0.32, 0.44), (-0.22, -0.28, 0.42), (0.28, -0.28, 0.42))):
            sphere(r, (x, 0.35, zz), mat6("BubW", (0.97, 0.97, 0.98), 0.4, 0.4), bb, 40)
        popin(bb, ca - 1)
        cf = rhino.build(bpy, "RhCalf", (0, 0, 0), 62, 0.27)
        cf.parent = bb
        cf.location = (0.0, -0.45, -0.30)
        rhdrive(cf, N, 0.5, 0.14, 1, ears=1.0, seed=3)
        fly(k3, k4, [
            (k3, (-3.0, -3.3, 4.7), (-1.35, 0, 2.15), 30, 4.2, 6),
            (k3 + 34, (-2.2, -4.0, 4.1), (-1.25, 0, 1.95), 30, 4.6, 6),
            (for_ - 2, (-0.2, -6.3, 2.6), (0.2, 0, 1.55), 30, 6.4, 8),
            (ca, (2.0, -6.6, 2.15), (2.15, 0, 1.78), 30, 6.5, 8),
            (k4, (2.5, -6.4, 2.1), (2.35, 0, 1.88), 30, 6.4, 8),
        ], smooth=5, seed=4)

    @x6.part(k4, None)
    def _():                                                                    # noqa: F811
        savanna((0, 0, 0), clear=((0, -1.0, 1.0), (-0.4, -2.2, 1.0), (0.5, -2.2, 1.0), (0, -3.3, 1.0), (-2.5, 2.5, 1.6), (2.4, 2.8, 1.6)), seed=14, n=6500, trees=((-7, 15, 1.0), (9, 20, 1.1), (-20, 34, 1.2), (24, 40, 1.3), (3, 56, 1.3), (-44, 70, 1.5)))
        for nm, at, rz, s in (("RhL1", (-2.3, 2.5, 0), 42, 1.0), ("RhL2", (2.3, 2.8, 0), -42, 0.95)):
            q = rhino.build(bpy, nm, at, rz, s)
            rhdrive(q, N, 0.18, 0.05, s * 9, down=0.35, seed=int(s * 20))
        b = pebble((0, -1.0, 0.20), 0.62, 4, flat=0.42)
        b.rotation_euler = (0, 0, 0.6)
        h0 = 0.44
        T0 = Vector((0, -1.0, h0))
        e, cup, sp = thermos6(tuple(T0), 1.15)
        e.rotation_euler = (0, 0, math.radians(-28))
        cl = round(T("a thermos.", True) - 17)
        for o_, z0, d in ((sp, 0.80, 0), (cup, 0.735, 7)):
            key(o_, "location", [(k4, (0, 0, 4.0)), (cl - 10 + d, (0, 0, 4.0), "QUAD_IN"), (cl + d, (0, 0, z0))])
            hide(o_, cl - 10 + d)
        track(cup, lambda f: dict(rot=(0, 0, -720 * (1 - ease((f - cl - 2) / 18, "out")))), loc=False)
        top = T0 + Vector((0, 0, 0.80 * 1.15))
        vapor(tuple(top), k4 - 20, cl - 8, N, 1.1, 0.15, 0.34, life=32, seed=7, rim=0.13, up=0.18)
        g = random.Random(4)
        for i in range(39):
            c = cell((0, 0, 0), 0.062, 8, i)
            a0, f = i * 2.39996, now + 14 + (cl - 40 - now) * (i / 38) ** 0.9
            r0, h1 = 0.55 + 1.0 * g.random() ** 0.7, 0.25 + 1.0 * g.random()

            def cs(q, a0=a0, f=f, r0=r0, h1=h1):
                u = min(1, max(0, (q - f) / 26))
                w = ease(u)
                r_ = (r0 + 0.04 * math.sin(q * 0.08 + a0)) * (1 - w) ** 1.15
                a = a0 + 0.022 * (q - k4) + 4.0 * w
                zz = h1 * (1 - w) + 0.32 * math.sin(math.pi * w) - 0.35 * max(0, u - 0.7) / 0.3
                return dict(loc=(top.x + r_ * math.cos(a), top.y + r_ * math.sin(a), top.z + zz), rot=(q * 2, q * 3, 0), scale=1.0 if u < 0.6 else 1.0 - 0.45 * (u - 0.6) / 0.4)
            track(c, cs)
            hide(c, None, f + 26)
        fly(k4, N + 1, [
            (k4, (-2.9, -6.0, 2.2), (-0.15, 0.2, 1.25), 30, 5.4, 6),
            (now + 50, (-1.4, -4.9, 1.95), (0, -0.4, 1.35), 31, 4.0, 5),
            (cl - 6, (0.2, -4.1, 1.55), (0, -0.8, 1.15), 33, 3.1, 4.5),
            (cl + 12, (0.55, -3.9, 1.30), (0, -0.8, 1.05), 34, 2.9, 4.5),
            (N, (0.75, -3.6, 1.25), (0, -0.8, 1.05), 34, 2.7, 4.5),
        ], smooth=5, seed=6)
