"""Stanislav Petrov, 26 September 1983."""
from lad4 import *
from lad4 import _mat


def petrov(cap=False, **k):
    P = guy("Petrov", "suit", dict(nose=0.4, jaw=-0.1, chin=0.2, cheeks=0.1), top=("jacket", (0.27, 0.30, 0.20)), pants=(0.17, 0.20, 0.26), hair=(0.32, 0.22, 0.14), hair_style="receding", skin="light", **k)
    return dress(P)


def pt_lad(N):
    """the whole Earth stands on this step"""
    f1 = fr("everybody")
    lad4(N, "you", hide=("button", "you"), grow={"button": 2, "you": 60})
    x0, z0 = X4["button"], H4["button"]
    e = earth((x0 + 0.05, 0.25, z0 + 1.02), 0.92, (0, 0, 0))
    e.rotation_mode = "XYZ"
    anim(e, "rotation_euler", lambda f: (0.32, 0, -0.9 + 0.012 * f), 1, None)
    anim(e, "scale", lambda f: (max(0.001, ease((f - 8) / 20, "back") if f > 8 else 0.001),) * 3, 1, None)
    redbutton((x0 - 0.78, -0.82, z0), 0.42)
    folkv = frozen_ring(x0 + 0.05, 0.25, z0 + 1.02, 0.94, f1, N)  # noqa: F841
    cam([(1, (x0 - 4.8, -11.0, 10.4), (x0 - 2.5, 0, 9.6)), (N, (x0 + 0.4, -5.4, z0 + 1.6), (x0 + 0.05, 0, z0 + 1.0))], 32, "s")


def frozen_ring(x, y, z, r, f0, N):
    """little people pop up all round the globe"""
    ms = folk(7, 11)
    out = []
    n = 26
    for k in range(n):
        th = math.radians(-78 + 156 * k / (n - 1))
        ph = math.radians(28 * math.sin(k * 2.4))
        d = Vector((math.sin(th) * math.cos(ph * 0.6), -math.sin(ph) * 0.55 - 0.25, math.cos(th) * math.cos(ph * 0.6))).normalized()
        e = stand(ms[k % len(ms)], (x + d.x * r, y + d.y * r, z + d.z * r), 0, 0.16)
        q = d.to_track_quat("Z", "Y")
        e.rotation_mode = "QUATERNION"
        e.rotation_quaternion = q
        t = f0 + 1.0 * abs(k - n / 2)
        anim(e, "scale", lambda f, t=t: (0.17 * max(0.001, ease((f - t) / 9, "back") if f > t else 0.001),) * 3, 1, None)
        out.append(e)
    return out


def bunker(N, alarm, dim_=1.0):
    """underground control room; alarm = frame when it goes red (or None = always red)"""
    reset(N)
    world((0.02, 0.03, 0.05), (0.04, 0.05, 0.07), 0.30, (0.60, 0.75, 1.0))
    w = _mat("Conc4", lambda: noise_mat("Conc4", (0.20, 0.22, 0.23), (0.30, 0.32, 0.33), 1.6, 0.85, 0.2, 0.4, 14, dist=0.02))
    box((18, 14, 0.1), (0, 1, -0.05), M("BunkF", (0.12, 0.14, 0.16), 0.25, 0.5, coat=0.5), 0)
    box((18, 0.2, 6), (0, 6.2, 3), w, 0)
    for sx in (-1, 1):
        box((0.2, 14, 6), (sx * 7.2, 1, 3), w, 0)
    for x in np.linspace(-6, 6, 5):
        box((0.3, 13, 0.4), (x, 1, 4.9), M("BeamB", (0.15, 0.16, 0.17), 0.7), 0.02)
    red = lambda f: alarm is None or f >= alarm  # noqa: E731
    bl = lambda f: 0.5 + 0.5 * math.cos((f - (alarm or 1)) * 2 * math.pi / 15)  # noqa: E731
    g = pic_em("war_green.png", 6.6, 3.3, (0, 6.05, 2.75), 1.5)
    r = pic_em("war_red.png", 6.6, 3.3, (0, 6.03, 2.75), 2.1)
    if alarm:
        show(g, None, alarm)
        show(r, alarm)
    box((6.9, 0.12, 3.6), (0, 6.13, 2.75), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), 0.02)
    LG = light("AREA", (0, 5.7, 2.75), 60, 5.0, (0.35, 1.0, 0.62), (0, 0, 1.0), size_y=2.6)
    LR = light("AREA", (0, 5.6, 2.75), 0, 5.0, (1.0, 0.16, 0.10), (0, 0, 1.0), size_y=2.6)
    anim(LG.data, "energy", lambda f: 0 if red(f) else 60, 1, None)
    anim(LR.data, "energy", lambda f: (110 + 90 * bl(f)) if red(f) else 0, 1, None)
    for x in (-3.2, 3.2):                                                    # turning warning lamps
        cyl(0.16, 0.10, (x, 4.6, 4.60), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), n=20)
        b = sphere(0.15, (x, 4.6, 4.48), EM("WarnL", (1.0, 0.10, 0.06), 8), None, 20)
        if alarm:
            show(b, alarm)
        s = light("SPOT", (x, 4.4, 4.4), 0, 0.1, (1.0, 0.12, 0.07), (x, 0, 0), 50, 0.5)
        s.rotation_mode = "XYZ"
        anim(s, "rotation_euler", lambda f, x=x: (math.radians(62), 0, f * 0.34 * (1 if x > 0 else -1)), 1, None)
        anim(s.data, "energy", lambda f: 900 if red(f) else 0, 1, None)
    return red


def pic_em(name, w, h, loc, em):
    m = _mat("E4" + name, lambda: img_mat("E4" + name, os.path.join(R, "assets", "tex4", name), 0.4, 0.2, em))
    return card(w, h, m, loc, (90, 0, 0), None, "PicE")


def console(loc=(0, 0, 0), rz=0, w=1.7, alarm=None, seed=1):
    """steel desk with small screens, lamps and switches; the operator sits on the -y side? no: on the -y side, facing +y"""
    e = root(loc, rz, 1, None, "Cons")
    g, d = M("ConsG", (0.36, 0.42, 0.40), 0.45, 0.4), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4)
    box((w, 0.55, 0.06), (0, 0, 0.76), g, 0.01, parent=e)
    box((w, 0.40, 0.72), (0, 0.10, 0.36), g, 0.01, parent=e)
    q = empty((0, 0.30, 0.79), "Pan", e)
    q.rotation_euler.x = math.radians(-22)
    box((w, 0.10, 0.52), (0, 0.05, 0.26), g, 0.015, parent=q)
    n = max(1, int(w / 0.62))
    for k in range(n):
        x = (k - (n - 1) / 2) * 0.60
        box((0.44, 0.03, 0.34), (x, 0.0, 0.29), d, 0.02, parent=q)
        for c, a, b in ((EM("ScG", (0.20, 0.95, 0.50), 1.4), None, alarm), (EM("ScR", (1.0, 0.12, 0.08), 2.6), alarm or 1, None)):
            if c.name.startswith("ScG") and alarm is None:
                continue
            o = box((0.38, 0.01, 0.28), (x, -0.016, 0.29), c, 0.0, parent=q)
            show(o, a, b)
    rnd = random.Random(seed)
    for k in range(int(w / 0.06)):
        c = rnd.choice(((1.0, 0.25, 0.15), (0.3, 1.0, 0.4), (1.0, 0.8, 0.2), (0.9, 0.9, 0.9)))
        sphere(0.011, (-w / 2 + 0.05 + 0.06 * k, -0.02 + 0.05 * (k % 2), 0.795), EM(f"Lmp{c}", c, 2.2), e, 8)
    return e


def redphone(loc, rz=0, handset=True):
    e = root(loc, rz, 1, None, "Ph")
    m = M("PhoneR", (0.70, 0.08, 0.07), 0.3, coat=0.6)
    box((0.20, 0.18, 0.07), (0, 0, 0.035), m, 0.025, parent=e)
    cyl(0.055, 0.02, (0, -0.02, 0.075), M("Dial", (0.92, 0.90, 0.85), 0.4), (18, 0, 0), e, 28)
    h = empty((0, 0.03, 0.11), "Hs", e)
    tube([(-0.105, 0, -0.02), (-0.07, 0, 0.012), (0.07, 0, 0.012), (0.105, 0, -0.02)], 0.018, m, h, 12)
    for sx in (-1, 1):
        cyl(0.030, 0.03, (sx * 0.105, 0, -0.03), m, parent=h, n=20)
    return e, h


def soldier(name, seed=0, **k):
    return guy(name, "suit", dict(nose=0.2 * seed, jaw=0.3 - 0.2 * seed, cheeks=0.3 * (seed % 2)), top=("jacket", (0.27, 0.30, 0.20)), pants=(0.20, 0.23, 0.15), hair=((0.12, 0.08, 0.05), (0.40, 0.28, 0.16), (0.22, 0.15, 0.09))[seed % 3], skin="light", **k)


def pt_alarm(N):
    """00:15 in a bunker near Moscow; quiet; then red"""
    al = fr("alarms")
    bunker(N, al)
    for k, x in enumerate((-3.4, -1.1, 1.2, 3.5)):
        console((x, 2.2, 0), 0, 1.9, al, k)
        S_ = soldier(f"Sol{k}", k)
        chair((x, 1.35, 0), 180)
        sit(S_, N, (x, 1.42), 180, 0.44, start=2.0 + k, look=lambda f, x=x: (lerp((x, 2.6, 1.0), (0, 6, 3.0), S2(f, al + 1 + k, al + 8 + k)), 0.9), hands=((x - 0.24, 2.02, 0.86), (x + 0.24, 2.02, 0.86)))
    P = petrov()
    P.mocap("77_02", 1, N + 2, start=3.0, face=168, at=(0.05, -0.6), look=lambda f: ((0.0, 6, 2.9), 0.5 + 0.5 * S2(f, al, al + 6)),
            ik={"R": lambda f: ((-0.02, -0.42, 1.16 + 0.004 * math.sin(f * 0.2)), 1 - S2(f, al + 2, al + 10), (0.4, 0.2, 0.75), (-0.3, -0.8, 0.0))})
    c = empty((0, 0, 0), "Mug")
    lathe([(0.035, 0), (0.040, 0.0), (0.042, 0.09), (0.037, 0.09), (0.033, 0.012)], (0, 0, 0), M("Mug", (0.90, 0.88, 0.82), 0.3, coat=0.5), (0, 0, 0), c, 28)
    P.grip(c, "R", (0.045, 0.085, -0.04), (0, 0, 0))
    P.curl(0.7, "R")
    light("AREA", (0.8, -3.2, 3.4), 95, 1.4, (0.72, 0.86, 1.0), (0, 0, 1.2))
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.45, 0.45, 0.7
    cam([(1, (-2.4, -6.8, 2.1), (-0.3, 3.0, 1.9)), (N, (0.5, -4.4, 1.9), (0.02, 3.0, 1.95))], 28, "s", drift=0.006)


def sit(P, N, at, face, z=0.44, start=2.0, look=None, hands=None, lean=0.0):
    """sits on a chair: idle upper body, thighs forward, shins down (bone keys are overwritten for the legs)"""
    a = math.radians(face)
    P.mocap("77_02", 1, N + 2, start=start, face=face, at=at, inplace=True, look=look,
            ik=None if not hands else {"R": lambda f: ((*hands[0][:2], hands[0][2] + 0.45 + 0.006 * math.sin(f * 0.5)), 1.0, (math.sin(a) * 0.9, -math.cos(a) * 0.9, -0.2), (0, 0, -1.0)), "L": lambda f: ((*hands[1][:2], hands[1][2] + 0.45 + 0.006 * math.sin(f * 0.43 + 1)), 1.0, (math.sin(a) * 0.9, -math.cos(a) * 0.9, -0.2), (0, 0, -1.0))})
    ob = P.ob
    pbs = ob.pose.bones
    B = P.d["bones"]
    sc = bpy.context.scene
    sc.frame_set(1)
    for s in ("L", "R"):
        for b, deg in ((f"upperleg01.{s}", -84), (f"lowerleg01.{s}", 86)):
            pb = pbs[b]
            for fc in list(fcurves(ob)):
                if fc.data_path == f'pose.bones["{b}"].rotation_quaternion':
                    fc.mute = True
            M3 = pb.bone.matrix_local.to_3x3()
            ax = M3.inverted() @ Vector((1, 0, 0))                          # the figure's own left-right axis in the bone's frame
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = Quaternion(ax, math.radians(deg))
        for b in (f"foot.{s}", f"upperleg02.{s}", f"lowerleg02.{s}"):
            if b in pbs:
                for fc in list(fcurves(ob)):
                    if fc.data_path == f'pose.bones["{b}"].rotation_quaternion':
                        fc.mute = True
                pbs[b].rotation_quaternion = (1, 0, 0, 0)
    ob.location.z -= 0.45
    return P


def pt_dec(N):
    """close: his face in the red light, a clock runs"""
    bunker(N, None)
    console((0, 1.1, 0), 180, 1.9, None, 3)
    f1 = fr("petrov")
    P = petrov()
    P.mocap("77_02", 1, N + 2, start=6.0, face=0, at=(0, 2.05), look=lambda f: ((0.25 * math.sin(f * 0.05), -0.5, 1.25 + 0.2 * S2(f, f1, f1 + 20)), 0.9),
            ik={"R": lambda f: ((-0.30, 1.55, 0.92), 1.0, (0.1, -0.95, -0.2), (0, 0, -1.0)), "L": lambda f: (lerp((0.30, 1.55, 0.92), (0.10, 1.84, 1.52), S2(f, f1 + 16, f1 + 30)), 1.0, lerp((-0.1, -0.95, -0.2), (-0.45, 0.2, 0.85), S2(f, f1 + 16, f1 + 30)), lerp((0, 0, -1.0), (-0.4, 0.8, 0.0), S2(f, f1 + 16, f1 + 30)))})
    P.curl(0.3)
    P.blink([14, 40, 58, 90])
    k = lambda f: 0.5 + 0.5 * math.cos(f * 2 * math.pi / 15)  # noqa: E731
    L_ = light("AREA", (1.2, -0.6, 1.5), 60, 0.8, (1.0, 0.20, 0.12), (0, 2.0, 1.6))
    anim(L_.data, "energy", lambda f: 34 + 44 * k(f), 1, None)
    light("AREA", (-1.5, -0.2, 2.4), 26, 0.9, (0.62, 0.80, 1.0), (0, 2.0, 1.55))
    light("AREA", (1.4, 3.4, 2.4), 40, 0.8, (1.0, 0.30, 0.18), (0, 2.0, 1.6))
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.5, 0.4, 0.7
    track("pet", (0, 2.05, 1.72))
    cam([(1, (0.55, -1.3, 1.55), (0.12, 2.0, 1.42)), (N, (0.25, -0.15, 1.60), (0.10, 2.0, 1.55))], 34, "s", drift=0.01)


def pt_back(N):
    """the button waits; his hand hangs over the phone"""
    bunker(N, None)
    e = root((0, 0, 0.0), 0, 1)
    box((3.4, 1.2, 0.08), (0, 0.2, 0.76), M("ConsG", (0.36, 0.42, 0.40), 0.45, 0.4), 0.02, parent=e)
    redbutton((0.52, 0.12, 0.80), 0.34, None)
    ph, hs = redphone((-0.34, 0.10, 0.80), 8)
    f1 = fr("soviet")
    P = petrov()
    P.mocap("77_02", 1, N + 2, start=8.0, face=180, at=(0.02, -0.62), look=lambda f: ((lerp((-0.34, 0.1, 0.9), (0.52, 0.12, 1.0), S2(f, f1 - 8, f1 + 8) * (1 - S2(f, N - 20, N - 4)))), 1.0),
            ik={"R": lambda f: ((0.32 + 0.02 * math.sin(f * 0.21), -0.26 + 0.05 * math.sin(f * 0.1), 1.16 - 0.06 * S2(f, f1 - 10, f1 + 14) + 0.004 * math.sin(f * 1.4)), 1.0, (0.18, 0.75, -0.55), (0, -0.3, -0.9)), "L": lambda f: ((-0.33, -0.22, 0.97 + 0.004 * math.sin(f * 1.1)), 1.0, (0.0, 0.85, -0.35), (0, -0.2, -0.95))})
    P.curl(0.15, "R")
    P.curl(0.30, "L")
    k = lambda f: 0.5 + 0.5 * math.cos(f * 2 * math.pi / 15)  # noqa: E731
    L_ = light("AREA", (0.2, 1.6, 2.3), 60, 1.4, (1.0, 0.22, 0.14), (0, 0, 0.8))
    anim(L_.data, "energy", lambda f: 40 + 40 * k(f), 1, None)
    light("AREA", (-1.6, 1.4, 2.5), 60, 1.0, (0.66, 0.82, 1.0), (0, -0.4, 1.2))
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.5, 0.4, 0.7
    cam([(1, (0.25, 2.10, 1.62), (0.02, -0.25, 1.16)), (N, (0.62, 1.55, 1.42), (0.12, -0.25, 1.14))], 30, "s", drift=0.008)


def rocket(loc=(0, 0, 0), s=1.0, parent=None):
    """toy-like missile, standing, 1.9 units"""
    e = root(loc, 0, s, parent, "Rk")
    w, r = M("RkW", (0.88, 0.89, 0.88), 0.35, 0.5), M("RkR", (0.80, 0.08, 0.07), 0.4)
    lathe([(0.17, 0), (0.19, 0.06), (0.19, 1.30), (0.15, 1.56), (0.08, 1.78), (0.01, 1.90)], (0, 0, 0), w, (0, 0, 0), e, 28)
    cyl(0.193, 0.10, (0, 0, 1.18), r, parent=e, n=28)
    cyl(0.193, 0.10, (0, 0, 0.42), r, parent=e, n=28)
    for k in range(4):
        a = k * math.pi / 2 + 0.785
        q = empty((0, 0, 0), "F", e)
        q.rotation_euler.z = a
        extrude([(0.17, 0.0), (0.42, -0.02), (0.42, 0.16), (0.17, 0.46)], 0.03, (0, 0.015, 0), r, (90, 0, 0), q, 0.004)
    return e


def pt_five(N):
    """five against thousands"""
    ladder(N, sun=(46, 0, -36))
    f1, f2 = fr("five"), fr("who")
    P = petrov()
    P.mocap("77_02", 1, N + 2, start=4.0, face=28, at=(-2.35, -0.7), look=lambda f: ((0.6, -0.3, 1.0), 0.85),
            ik={"R": lambda f: ((-2.22, -0.92, 1.42), S2(f, 6, 18), (0.35, 0.0, 0.92), (0.4, 0.8, 0.0)), "L": lambda f: ((-2.02, -0.86, 1.14), S2(f, 6, 18), (-0.8, -0.2, 0.3), (0.1, 0.6, 0.6))})
    P.curl(0.45)
    P.blink([24, 70, 100])
    for k in range(5):
        r = rocket((0, 0, 0), 0.74)
        t = 14 + 7 * k
        anim(r, "location", lambda f, k=k: (-0.75 + 0.72 * k, -0.35, 0), 1, None)
        anim(r, "scale", lambda f, t=t: (0.74 * max(0.001, ease((f - t) / 10, "back") if f > t else 0.001),) * 3, 1, None)
    dg = bpy.context.evaluated_depsgraph_get()
    pr = rocket((0, 0, -30), 1.0)
    ms = []
    bpy.context.view_layer.update()
    for o in [q for q in bpy.data.objects if q.type == "MESH" and (q.parent == pr or (q.parent and q.parent.parent == pr))]:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        me.transform(pr.matrix_world.inverted() @ o.matrix_world)
        ms.append(me)
    G_ = empty((0, 0, 0), "Army")
    for iy in range(26):
        for ix in range(46):
            x, y = (ix - 22.5) * 1.05 + 0.5 * (iy % 2), 7.0 + 1.15 * iy
            for me in ms:
                o = bpy.data.objects.new("rk", me)
                link(o)
                o.parent = G_
                o.location, o.scale = (x, y, 0), (0.95,) * 3
    anim(G_, "location", lambda f: (0, 0, -2.2 * (1 - S2(f, f1 - 30, f1 - 4))), 1, None)
    show_all(G_, f1 - 30)
    track("five", (0.7, -0.35, 1.55))
    cam([(1, (-0.6, -5.4, 1.6), (-0.65, 0, 0.95)), (f1 - 34, (-0.2, -5.9, 1.7), (-0.5, 0, 0.95)), (N, (0.0, -10.5, 4.9), (-0.2, 3.2, 1.0))], 32, "s")


def show_all(e, f0):
    for o in e.children:
        show(o, f0)


def pt_false(N):
    """he picks up the phone: false alarm. then only the clock"""
    bunker(N, None)
    console((1.35, 1.7, 0), 180, 1.7, None, 3)
    box((1.5, 0.9, 0.06), (-0.35, 1.45, 0.74), M("ConsG", (0.36, 0.42, 0.40), 0.45, 0.4), 0.02)
    box((1.4, 0.7, 0.70), (-0.35, 1.45, 0.35), M("ConsG", (0.36, 0.42, 0.40), 0.45, 0.4), 0.02)
    ph, hs = redphone((-0.62, 1.30, 0.77), 170)
    hs.parent = None
    P = petrov()
    P.mocap("77_02", 1, N + 2, start=5.0, face=8, at=(-0.35, 2.35), look=lambda f: ((0.2 - 0.5 * S2(f, 60, 74), -0.6, 1.45 + 0.5 * S2(f, 64, 80)), 0.85),
            ik={"R": lambda f: (("head", (-0.142, -0.085, -0.112)), 1.0, (0.20, 0.10, 0.94), (0.72, 0.66, -0.1)), "L": lambda f: ((-0.02, 1.78, 0.90), 1.0, (-0.1, -0.9, -0.2), (0, 0, -1.0))})
    P.grip(hs, "R", (0.045, 0.085, 0.0), (0, 0, 90))
    P.curl(0.75, "R")
    P.curl(0.2, "L")
    P.blink([10, 34, 70, 84])
    k = lambda f: 0.5 + 0.5 * math.cos(f * 2 * math.pi / 15)  # noqa: E731
    L_ = light("AREA", (1.2, -0.3, 1.6), 50, 0.9, (1.0, 0.22, 0.14), (-0.3, 2.2, 1.5))
    anim(L_.data, "energy", lambda f: 30 + 34 * k(f), 1, None)
    light("AREA", (-1.7, 0.0, 2.4), 34, 0.9, (0.66, 0.82, 1.0), (-0.3, 2.3, 1.5))
    clk = root((1.05, 5.9, 3.0), 0, 1)                                      # wall clock beside the big screen
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.5, 0.4, 0.7
    cam([(1, (0.55, -1.0, 1.65), (-0.15, 2.3, 1.36)), (N, (0.20, -0.2, 1.60), (-0.22, 2.3, 1.45))], 32, "s", drift=0.008)


def pt_sun(N):
    """nothing happens: dawn over the clouds, seen from the satellite"""
    reset(N)
    world((0.002, 0.003, 0.008), (0.002, 0.003, 0.008), 0.10)
    stars(700, 700, 4, 0.9)
    R_ = 60.0
    e = earth((0, 0, -R_ - 6.0), R_, (0, 0, 0))
    haze = sphere(R_ * 1.013, (0, 0, -R_ - 6.0), _atmo("Haze", 0.42), None, 96)          # blue of the air
    haze.visible_shadow = False
    e.rotation_mode = "XYZ"
    anim(e, "rotation_euler", lambda f: (math.radians(52), math.radians(2), math.radians(95) + 0.0009 * f), 1, None)
    atm = sphere(R_ * 1.022, (0, 0, -R_ - 6.0), _atmo(), None, 96)
    atm.visible_shadow = False
    s = light("SUN", (0, 0, 20), 4.2, 0.4, (1.0, 0.93, 0.80))
    s.rotation_euler = (math.radians(80), 0, math.radians(24))
    f1, f2 = fr("sunlight"), fr("end")
    sat = satellite((0, 0, 0), (0, 0, 0), 0.62)
    anim(sat, "location", lambda f: (-1.5 + 0.007 * f, 0, 1.0 + 0.05 * math.sin(f * 0.05)), 1, None)
    anim(sat, "rotation_euler", lambda f: (math.radians(24), math.radians(12), math.radians(20 + 0.12 * f)), 1, None)
    # the glint on the high clouds
    gx, gy = 5.2, 21.0
    g = sphere(1.0, (gx, gy, -R_ - 6.0 + math.sqrt((R_ * 1.016) ** 2 - gx ** 2 - gy ** 2)), EM("Glint", (1.0, 0.90, 0.66), 22), None, 24)
    g.rotation_euler = (-math.asin(gy / R_), math.asin(gx / R_), 0)
    anim(g, "scale", lambda f: tuple(max(0.001, S2(f, f1 - 8, f1 + 14)) * q * (1 + 0.05 * math.sin(f * 0.5)) for q in (2.4, 1.1, 0.06)), 1, None)
    L_ = light("POINT", (gx * 1.03, gy * 1.03 - 1.0, g.location.z + 1.6), 0, 0.5, (1.0, 0.84, 0.55))
    anim(L_.data, "energy", lambda f: 2600 * S2(f, f1 - 8, f1 + 14), 1, None)
    track("glint", g)
    track("sat", sat)
    S["look_vig"], S["look_bloom"], S["look_bloom_th"] = 0.4, 0.6, 0.6
    cam([(1, (3.4, -9.0, 2.6), (0.4, 2.0, 0.6)), (N, (1.0, -7.2, 2.2), (1.2, 2.0, 0.35))], 30, "s", drift=0.003)


def _atmo(name="Atmo", flat=None):
    """thin blue rim; flat = even veil of blue air"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    mx = nt.nodes.new("ShaderNodeMixShader")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    cr = nt.nodes.new("ShaderNodeValToRGB")
    lw.inputs["Blend"].default_value = 0.5
    cr.color_ramp.elements[0].position, cr.color_ramp.elements[0].color = 0.86, (0, 0, 0, 1)
    cr.color_ramp.elements[1].position, cr.color_ramp.elements[1].color = 0.975, (0.62, 0.62, 0.62, 1)
    q = cr.color_ramp.elements.new(1.0)
    q.color = (0, 0, 0, 1)
    em.inputs["Color"].default_value = (0.30, 0.60, 1.0, 1)
    em.inputs["Strength"].default_value = 1.3
    nt.links.new(lw.outputs["Facing"], cr.inputs["Fac"])
    if flat:
        mx.inputs["Fac"].default_value = flat
        em.inputs["Color"].default_value, em.inputs["Strength"].default_value = (0.035, 0.13, 0.36, 1), 1.0
    else:
        nt.links.new(cr.outputs["Color"], mx.inputs["Fac"])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], o.inputs["Surface"])
    return m


def pt_bbc(N):
    """an old man on a bench by his block of flats; ordinary morning, children's swing, sun"""
    reset(N)
    world((0.42, 0.62, 0.90), (0.94, 0.92, 0.86), 0.85, (0.80, 0.88, 1.0))
    s = light("SUN", (0, 0, 20), 3.0, 1.2, (1.0, 0.90, 0.74))
    s.rotation_euler = (math.radians(54), 0, math.radians(-46))
    box((120, 60, 0.1), (0, 20, -0.05), noise_mat("Grass4", (0.24, 0.38, 0.14), (0.44, 0.55, 0.26), 1.2, 0.95, 0.1, 0.8, 14, dist=0.05), 0)
    box((60, 2.2, 0.04), (0, -0.9, 0.02), M("PathP", (0.66, 0.63, 0.58), 0.9), 0)
    pn, wn, bl = M("PanelB", (0.80, 0.78, 0.72), 0.85), M("WinDk2", (0.22, 0.30, 0.40), 0.15, 0.6), M("BalcB", (0.50, 0.62, 0.70), 0.7)
    for bx, by, w, fl in ((-9, 26, 22, 9), (18, 34, 20, 9)):
        box((w, 5, fl * 2.0), (bx, by, fl * 1.0), pn, 0)
        for i in range(int(w / 2.0)):
            for j in range(fl):
                x, z = bx - w / 2 + 1.0 + 2.0 * i, 1.05 + 2.0 * j
                box((0.95, 0.06, 1.05), (x, by - 2.52, z), wn, 0)
                if i % 3 == 1:
                    box((1.7, 0.6, 0.85), (x, by - 2.8, z - 0.55), bl, 0)
    for x, y, q in ((-6.5, 8, 1.2), (5.5, 9.5, 1.4), (9.5, 7, 1.1), (-11, 12, 1.5), (1.2, 15, 1.3)):
        tree_round((x, y, 0), q, int(x * 3) % 7 + 1)
    w = wood("BenchW", (0.40, 0.22, 0.10), (0.58, 0.36, 0.18))
    for z, y in ((0.45, -0.16), (0.45, 0.0), (0.45, 0.16)):
        box((1.9, 0.13, 0.04), (0, y, z), w, 0.01)
    for z in (0.66, 0.84):
        box((1.9, 0.04, 0.13), (0, 0.27, z), w, 0.01, (-8, 0, 0))
    for x in (-0.75, 0.75):
        box((0.06, 0.46, 0.45), (x, 0.03, 0.22), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), 0.01)
        box((0.06, 0.05, 0.55), (x, 0.28, 0.68), M("CamD", (0.07, 0.07, 0.08), 0.45, 0.4), 0.01, (-8, 0, 0))
    P = guy("Petrov", "suit", dict(nose=0.5, jaw=-0.1, chin=0.2, cheeks=0.3), top=("long", (0.34, 0.38, 0.44)), pants=(0.22, 0.22, 0.24), hair=(0.80, 0.79, 0.77), hair_style="receding", skin="light")
    sit(P, N, (0.10, 0.02), 6, 0.44, 7.0, look=lambda f: ((-0.8 + 0.4 * math.sin(f * 0.03), -4.0, 1.4), 0.8), hands=((-0.12, -0.42, 0.62), (0.30, -0.42, 0.62)))
    P.blink([22, 60, 86, 110])
    b = sphere(0.09, (0, 0, 0), M("PigB", (0.50, 0.53, 0.58), 0.7), None, 18, 0.9, 1.5, 0.9) if False else None  # noqa: F841
    puffs(8, (-120, 120, 170, 240), 60, 18, (1.0, 0.99, 0.97), 5)
    cam([(1, (0.7, -4.3, 1.45), (0.35, 0, 1.0)), (N, (0.2, -3.4, 1.35), (0.25, 0, 1.02))], 32, "s", drift=0.008)


SCENES = {k: globals()[k] for k in ("pt_lad", "pt_alarm", "pt_dec", "pt_back", "pt_five", "pt_false", "pt_sun", "pt_bbc")}
