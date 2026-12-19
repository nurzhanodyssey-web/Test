"""Reusable props: office, screens, buttons, icons."""
import math
import random

import bpy  # noqa: I001
from mathutils import Vector

import lib


def rbox(name, size, loc, color, bevel=0.03, rough=0.4, emission=0.0, parent=None, rot=(0, 0, 0)):
    """Rounded box centred at loc."""
    bpy.ops.mesh.primitive_cube_add(size=1)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        m = o.modifiers.new("bev", "BEVEL")
        m.width = bevel
        m.segments = 5
    o.data.materials.append(lib.material(f"{name}_{color}_{emission}", color, rough=rough, emission=emission))
    bpy.ops.object.shade_smooth()
    o.parent = parent
    o.location = loc
    o.rotation_euler = tuple(math.radians(r) for r in rot)
    return o


def screen_text(text, parent, loc, size=0.06, color=(1, 1, 1), align="CENTER", font=None):
    t = lib.label(text, (0, 0, 0), size=size, color=color, font=font or lib.FONT_BOLD, align=align, depth=0.0)
    t.data.materials[0] = lib.material(f"Glow{color}", color, emission=2.5)
    t.parent = parent
    t.location = loc
    t.rotation_euler = (math.radians(90), 0, 0)
    return t


def monitor(loc, rot_z=0, w=0.62, h=0.38, screen_col=(0.05, 0.08, 0.14), chart=True, name="Mon"):
    """Desk monitor on a stand. Returns (body, screen); screen faces -Y in local space,
    put content at local y = -0.03."""
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot_z))
    body = rbox(name + "_body", (w, 0.04, h), (0, 0, 0.32 + h / 2), (0.06, 0.06, 0.07), 0.015, parent=root)
    rbox(name + "_neck", (0.05, 0.04, 0.3), (0, 0.03, 0.17), (0.1, 0.1, 0.11), 0.01, parent=root)
    rbox(name + "_foot", (0.25, 0.16, 0.02), (0, 0.03, 0.01), (0.1, 0.1, 0.11), 0.008, parent=root)
    scr = rbox(name + "_screen", (w - 0.04, 0.005, h - 0.04), (0, -0.021, 0), screen_col, 0.0,
               emission=1.0, parent=body)
    if chart:
        random.seed(hash(name) % 1000)
        n = 9
        for i in range(n):
            hh = random.uniform(0.04, h * 0.55)
            col = (0.15, 0.85, 0.35) if random.random() > 0.4 else (0.95, 0.2, 0.2)
            rbox(f"{name}_bar{i}", ((w - 0.12) / n * 0.6, 0.004, hh),
                 (-(w - 0.12) / 2 + (i + 0.5) * (w - 0.12) / n, -0.004, -h / 2 + 0.05 + hh / 2),
                 col, 0.0, emission=2.0, parent=scr)
    return root, scr


def desk(loc, w=1.6, d=0.75, rot_z=0, color=(0.75, 0.75, 0.78)):
    root = bpy.data.objects.new("Desk", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot_z))
    rbox("DeskTop", (w, d, 0.05), (0, 0, 0.74), color, 0.015, parent=root)
    for sx in (-1, 1):
        rbox("DeskLeg", (0.05, d * 0.9, 0.72), (sx * (w / 2 - 0.06), 0, 0.36), (0.25, 0.25, 0.27), 0.01, parent=root)
    return root


def chair(loc, rot_z=0):
    root = bpy.data.objects.new("Chair", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (0, 0, math.radians(rot_z))
    c = (0.12, 0.12, 0.14)
    rbox("Seat", (0.48, 0.46, 0.08), (0, 0, 0.47), c, 0.03, parent=root)
    rbox("Back", (0.46, 0.07, 0.55), (0, 0.24, 0.8), c, 0.03, parent=root)
    rbox("Post", (0.05, 0.05, 0.4), (0, 0, 0.24), (0.3, 0.3, 0.32), 0.01, parent=root)
    rbox("Base", (0.5, 0.5, 0.03), (0, 0, 0.03), (0.3, 0.3, 0.32), 0.01, parent=root)
    return root


def keyboard(loc, rot_z=0, scale=1.0):
    root = bpy.data.objects.new("Keyboard", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = (math.radians(4), 0, math.radians(rot_z))
    root.scale = (scale, scale, scale)
    rbox("KbBase", (0.46, 0.16, 0.02), (0, 0, 0.01), (0.08, 0.08, 0.09), 0.006, parent=root)
    keys = []
    for r in range(4):
        for c in range(12):
            keys.append(rbox("Key", (0.03, 0.03, 0.012), (-0.2 + c * 0.0365, -0.055 + r * 0.037, 0.026),
                             (0.18, 0.18, 0.2), 0.004, parent=root))
    return root, keys


def button(text, loc, color=(0.85, 0.08, 0.1), size=(0.5, 0.06, 0.18), parent=None, glow=1.2, text_col=(1, 1, 1)):
    b = rbox("Btn_" + text, size, loc, color, bevel=size[2] * 0.4, emission=glow, parent=parent)
    screen_text(text, b, (0, -size[1] / 2 - 0.003, -size[2] * 0.03), size=size[2] * 0.5, color=text_col)
    return b


def warning_sign(loc, s=1.0, parent=None):
    """Yellow triangle with '!'."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.3 * s, depth=0.04 * s,
                                        rotation=(math.radians(90), 0, 0))
    t = bpy.context.object
    m = t.modifiers.new("bev", "BEVEL")
    m.width = 0.04 * s
    m.segments = 5
    t.data.materials.append(lib.material("Warn", (1.0, 0.78, 0.05), rough=0.3, emission=0.8))
    t.parent = parent
    t.location = loc
    screen_text("!", t, (0, -0.03 * s, -0.04 * s), size=0.32 * s, color=(0.05, 0.05, 0.05))
    t.children[0].data.materials[0] = lib.material("WarnInk", (0.05, 0.05, 0.05), rough=0.5)
    return t


def checkmark(loc, s=1.0, color=(0.15, 0.85, 0.3), parent=None, rot_y=0):
    mat = lib.material(f"Check{color}", color, rough=0.3, emission=1.5)
    root = bpy.data.objects.new("Check", None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    root.rotation_euler = (0, math.radians(rot_y), 0)
    for (L, ang, off) in [(0.22, 45, (-0.12, 0, -0.06)), (0.48, -50, (0.07, 0, 0.04))]:
        b = rbox("CheckBar", (L * s, 0.05 * s, 0.09 * s), (off[0] * s, 0, off[2] * s), color, 0.03 * s,
                 parent=root, rot=(0, ang, 0))
        b.data.materials[0] = mat
    return root


def city_skyline(y=25, count=60, seed=1, x_span=60, lit=(1.0, 0.82, 0.45)):
    """Simple night skyline of boxes with emissive window strips."""
    random.seed(seed)
    win = lib.material(f"Win{lit}", lit, emission=3.0)
    for i in range(count):
        w = random.uniform(1.5, 4)
        h = random.uniform(4, 22)
        x = -x_span / 2 + i * x_span / count + random.uniform(-0.5, 0.5)
        yy = y + random.uniform(0, 12)
        b = rbox(f"Bld{i}", (w, w, h), (x, yy, h / 2), (0.05, 0.06, 0.09), 0.0)
        for k in range(int(h / 1.6)):
            if random.random() < 0.55:
                s = rbox("Win", (w * 0.8, 0.05, 0.25), (0, -w / 2 - 0.03, -h / 2 + 1 + k * 1.6), lit, 0.0, parent=b)
                s.data.materials[0] = win


def server(loc, leds=(0.2, 0.6, 1.0), name="Srv", h=1.9):
    """Server rack: dark cabinet with rows of glowing LEDs. Returns (rack, led_material)."""
    rack = rbox(name, (0.7, 0.8, h), (loc[0], loc[1], h / 2), (0.08, 0.085, 0.1), 0.03)
    led = lib.material(f"{name}_led", leds, emission=4.0)
    for r in range(9):
        z = -h / 2 + 0.2 + r * (h - 0.35) / 8
        rbox(f"{name}_u{r}", (0.62, 0.02, 0.13), (0, -0.4, z), (0.14, 0.15, 0.17), 0.01, parent=rack)
        for c in range(5):
            d = rbox(f"{name}_l{r}{c}", (0.025, 0.012, 0.025), (-0.24 + c * 0.05, -0.415, z), leds, 0.0, parent=rack)
            d.data.materials[0] = led
    return rack, led


def clock(loc, hour=9, minute=30, r=1.0, parent=None, name="Clock"):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    root.parent = parent
    root.location = loc
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=0.12 * r, rotation=(math.radians(90), 0, 0))
    face = bpy.context.object
    face.data.materials.append(lib.material("ClockFace", (0.97, 0.97, 0.96), rough=0.4))
    face.parent = root
    bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.07 * r, rotation=(math.radians(90), 0, 0))
    rim = bpy.context.object
    rim.data.materials.append(lib.material("ClockRim", (0.12, 0.12, 0.13), rough=0.3, spec=0.6))
    rim.parent = root
    bpy.ops.object.shade_smooth()
    for i in range(12):
        a = i * math.pi / 6
        L = 0.14 if i % 3 == 0 else 0.07
        rbox("Tick", (0.03 * r, 0.02, L * r), (math.sin(a) * r * 0.82, -0.07 * r, math.cos(a) * r * 0.82),
             (0.1, 0.1, 0.1), 0.0, parent=root, rot=(0, math.degrees(a), 0))
    hands = {}
    for nm, length, width, ang in [("hour", 0.5, 0.06, (hour % 12 + minute / 60) * 30), ("minute", 0.75, 0.04, minute * 6)]:
        pivot = bpy.data.objects.new(nm, None)
        bpy.context.collection.objects.link(pivot)
        pivot.parent = root
        pivot.location = (0, -0.09 * r, 0)
        rbox(nm + "_m", (width * r, 0.02, length * r), (0, 0, length * r / 2 - 0.05 * r), (0.08, 0.08, 0.09),
             0.01, parent=pivot)
        pivot.rotation_euler = (0, math.radians(ang), 0)
        hands[nm] = pivot
    bpy.ops.mesh.primitive_cylinder_add(radius=0.06 * r, depth=0.05, rotation=(math.radians(90), 0, 0))
    cap = bpy.context.object
    cap.data.materials.append(lib.material("ClockCap", (0.85, 0.1, 0.1)))
    cap.parent = root
    cap.location = (0, -0.11 * r, 0)
    return root, hands


def power_button(loc, s=1.0):
    base = rbox("PwrBase", (0.9 * s, 0.9 * s, 0.25 * s), (loc[0], loc[1], 0.125 * s), (0.95, 0.8, 0.1), 0.05 * s)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.32 * s, depth=0.25 * s, location=(loc[0], loc[1], 0.37 * s))
    b = bpy.context.object
    m = b.modifiers.new("bev", "BEVEL"); m.width = 0.08 * s; m.segments = 6
    b.data.materials.append(lib.material("PwrRed", (0.9, 0.05, 0.08), rough=0.25, spec=0.6, emission=0.4))
    bpy.ops.object.shade_smooth()
    t = lib.label("OFF", (loc[0], loc[1] - 0.46 * s, 0.13 * s), size=0.16 * s, color=(0.05, 0.05, 0.05))
    t.rotation_euler = (math.radians(90), 0, 0)
    return b


def crumble(dims, loc, color, start, end, pieces=(4, 4, 6), seed=0, name="Crumb"):
    """Block made of small cubes that collapse into a heap between frames start..end."""
    random.seed(seed)
    w, d, h = dims
    nx, ny, nz = pieces
    cw, cd, ch = w / nx, d / ny, h / nz
    mat = lib.material(f"Crumb{color}", color, rough=0.35, spec=0.5)
    out = []
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                c = rbox(name, (cw * 0.98, cd * 0.98, ch * 0.98),
                         (loc[0] - w / 2 + (i + 0.5) * cw, loc[1] - d / 2 + (j + 0.5) * cd, (k + 0.5) * ch),
                         color, 0.01)
                c.data.materials[0] = mat
                c.keyframe_insert("location", frame=start)
                c.keyframe_insert("rotation_euler", frame=start)
                delay = int((nz - k) * 1.5 + random.uniform(0, 4))
                fx = c.location.x + random.uniform(-1.2, 1.2) * (1 + k / nz)
                fy = c.location.y + random.uniform(-1.0, 0.6)
                c.location = (fx, fy, ch * 0.5 + random.uniform(0, ch * 0.6) * (k / nz))
                c.rotation_euler = (random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5), random.uniform(-1, 1))
                f = min(end, start + delay + int((end - start) * 0.5))
                c.keyframe_insert("location", frame=f)
                c.keyframe_insert("rotation_euler", frame=f)
                out.append(c)
    return out


def arrow_tick(loc, up=True, s=1.0):
    """Little up/down triangle (stock tick)."""
    col = (0.15, 0.85, 0.35) if up else (0.92, 0.15, 0.15)
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=0.2 * s, depth=0.06 * s,
                                    rotation=(math.radians(90), 0, 0 if up else math.radians(180)))
    t = bpy.context.object
    t.rotation_euler = (math.radians(90), math.radians(0 if up else 180), 0)
    t.data.materials.append(lib.material(f"Tick{col}", col, rough=0.3, emission=1.2))
    t.location = loc
    return t


def starfield(n=900, r=60, seed=7):
    random.seed(seed)
    mat = lib.material("Star", (1, 1, 1), emission=6)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.06)
    proto = bpy.context.object
    proto.data.materials.append(mat)
    for i in range(n):
        o = proto.copy()
        bpy.context.collection.objects.link(o)
        th, ph = random.uniform(0, 2 * math.pi), random.uniform(-1, 1)
        d = Vector((math.cos(th) * math.sqrt(1 - ph * ph), math.sin(th) * math.sqrt(1 - ph * ph), ph))
        o.location = d * r
        o.scale = [random.uniform(0.4, 1.6)] * 3
    proto.hide_render = True


def probe(loc, s=1.0, rot=(0, 0, 0)):
    """Mars Climate Orbiter-ish probe: gold box body, one long solar wing, dish."""
    root = bpy.data.objects.new("Probe", None)
    bpy.context.collection.objects.link(root)
    root.location = loc
    root.rotation_euler = tuple(math.radians(r) for r in rot)
    root.scale = (s, s, s)
    gold = lib.material("Gold", (0.95, 0.72, 0.25), rough=0.25, spec=1.0)
    body = rbox("ProbeBody", (0.8, 0.8, 1.0), (0, 0, 0), (0.95, 0.72, 0.25), 0.04, parent=root)
    body.data.materials[0] = gold
    m = gold.node_tree.nodes["Principled BSDF"]
    m.inputs["Metallic"].default_value = 1.0
    panel = lib.material("Solar", (0.08, 0.15, 0.45), rough=0.2, spec=0.9)
    rbox("Boom", (0.6, 0.05, 0.05), (0.7, 0, 0.2), (0.7, 0.7, 0.72), 0.01, parent=root)
    for i in range(3):
        p = rbox("Panel", (0.75, 0.03, 0.9), (1.4 + i * 0.8, 0, 0.2), (0.08, 0.15, 0.45), 0.01, parent=root)
        p.data.materials[0] = panel
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(0, 0, 0))
    dish = bpy.context.object
    bm_cut = dish.modifiers.new("cut", "BOOLEAN")
    dish.scale = (1, 1, 0.35)
    dish.data.materials.append(lib.material("Dish", (0.9, 0.9, 0.92), rough=0.3))
    dish.modifiers.remove(bm_cut)
    dish.parent = root
    dish.location = (-0.2, 0, 0.75)
    dish.rotation_euler = (0, math.radians(-30), 0)
    bpy.ops.object.shade_smooth()
    thr = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cone_add(radius1=0.12, radius2=0.05, depth=0.25)
        t = bpy.context.object
        t.data.materials.append(lib.material("Nozzle", (0.3, 0.3, 0.32), rough=0.3, spec=0.8))
        t.parent = root
        t.location = (0.25 * sx, -0.2, -0.62)
        thr.append(t)
    return root, thr


def planet(loc, r=3.0, kind="mars"):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r, location=loc)
    p = bpy.context.object
    bpy.ops.object.shade_smooth()
    m = bpy.data.materials.new("Mars")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 3.0
    n.inputs["Detail"].default_value = 10
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.25, 0.05, 0.02, 1)
    ramp.color_ramp.elements[1].color = (0.75, 0.25, 0.08, 1)
    nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85
    p.data.materials.append(m)
    return p


def glow_shell(obj_loc, r, color=(1, 0.3, 0.1), strength=3.0, falloff=4.0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r, location=obj_loc)
    a = bpy.context.object
    bpy.ops.object.shade_smooth()
    am = bpy.data.materials.new("Shell")
    am.use_nodes = True
    an = am.node_tree.nodes
    an.clear()
    out = an.new("ShaderNodeOutputMaterial")
    lw = an.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.3
    pw = an.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = falloff
    em = an.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*color, 1)
    em.inputs["Strength"].default_value = strength
    tr = an.new("ShaderNodeBsdfTransparent")
    mx = an.new("ShaderNodeMixShader")
    L = am.node_tree.links
    L.new(lw.outputs["Facing"], pw.inputs[0]); L.new(pw.outputs[0], mx.inputs[0])
    L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs[0])
    a.data.materials.append(am)
    return a


def door(loc, open_deg=0, s=1.0):
    frame_c = (0.85, 0.85, 0.87)
    rbox("DoorL", (0.12 * s, 0.25 * s, 2.2 * s), (loc[0] - 0.56 * s, loc[1], 1.1 * s), frame_c, 0.02)
    rbox("DoorR", (0.12 * s, 0.25 * s, 2.2 * s), (loc[0] + 0.56 * s, loc[1], 1.1 * s), frame_c, 0.02)
    rbox("DoorT", (1.24 * s, 0.25 * s, 0.12 * s), (loc[0], loc[1], 2.26 * s), frame_c, 0.02)
    hinge = bpy.data.objects.new("Hinge", None)
    bpy.context.collection.objects.link(hinge)
    hinge.location = (loc[0] - 0.5 * s, loc[1], 0)
    d = rbox("Door", (1.0 * s, 0.08 * s, 2.15 * s), (0.5 * s, 0, 1.08 * s), (0.55, 0.32, 0.18), 0.02, parent=hinge)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05 * s)
    k = bpy.context.object
    k.data.materials.append(lib.material("Knob", (0.95, 0.8, 0.3), rough=0.2, spec=1.0))
    k.parent = d
    k.location = (0.38 * s, -0.07 * s, 0)
    hinge.rotation_euler = (0, 0, math.radians(open_deg))
    return hinge


def store(loc, s=1.0, sign="VIDEO"):
    """Small single-storey shop: box, awning, window, sign."""
    b = rbox("Store", (3.0 * s, 2.2 * s, 2.0 * s), (loc[0], loc[1], 1.0 * s), (0.92, 0.9, 0.85), 0.04)
    rbox("Awning", (3.1 * s, 0.6 * s, 0.12 * s), (0, -1.3 * s, 0.35 * s), (0.12, 0.25, 0.65), 0.04, parent=b,
         rot=(-20, 0, 0))
    rbox("SignBoard", (2.2 * s, 0.1 * s, 0.45 * s), (0, -1.12 * s, 0.75 * s), (0.98, 0.8, 0.1), 0.04, parent=b)
    t = lib.label(sign, (0, 0, 0), size=0.3 * s, color=(0.1, 0.15, 0.4))
    t.parent = b
    t.location = (0, -1.18 * s, 0.72 * s)
    t.rotation_euler = (math.radians(90), 0, 0)
    rbox("Window", (1.4 * s, 0.05 * s, 0.9 * s), (-0.6 * s, -1.11 * s, -0.25 * s), (0.5, 0.7, 0.9), 0.01,
         parent=b, emission=0.4)
    rbox("Door", (0.6 * s, 0.05 * s, 1.2 * s), (0.9 * s, -1.11 * s, -0.4 * s), (0.25, 0.3, 0.35), 0.01, parent=b)
    return b
