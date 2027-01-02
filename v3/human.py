"""Realistic human for video 3: CC0 MakeHuman base mesh + CMU mocap, clothes and hair generated in code.

    P = Person("Man", outfit="tshirt")          # builds rig + skinned meshes (facing -Y, feet on z=0)
    P.mocap("81_06", f0=1, f1=120, start=2.0)    # retarget a clip onto frames f0..f1
    P.place((x, y), yaw)                         # put the first frame there, facing yaw (deg, 0 = -Y)
"""
import math
import os
import random

import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector

import bvh
import mhbody

FPS = 24
_BASE = None


def base():
    global _BASE
    if _BASE is None:
        _BASE = mhbody.load()
    return _BASE


# ------------------------------------------------------------------ materials
def srgb(c):
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def new_mat(name, rough=0.6, spec=0.4, sheen=0.0, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    b.inputs["Specular IOR Level"].default_value = spec
    b.inputs["Sheen Weight"].default_value = sheen
    b.inputs["Coat Weight"].default_value = coat
    return m, m.node_tree, b


def flat_mat(name, color, rough=0.6, spec=0.4, metal=0.0, sheen=0.0, coat=0.0):
    m, nt, b = new_mat(name, rough, spec, sheen, coat)
    b.inputs["Base Color"].default_value = (*srgb(color), 1)
    b.inputs["Metallic"].default_value = metal
    return m


def vcol_mat(name, rough=0.5, spec=0.35, bump=0.0, scale=300):
    m, nt, b = new_mat(name, rough, spec)
    a = nt.nodes.new("ShaderNodeVertexColor")
    a.layer_name = "Col"
    nt.links.new(a.outputs[0], b.inputs["Base Color"])
    if bump:
        _bump(nt, b, scale, bump, 0.002)
    return m


def _bump(nt, b, scale, strength, dist, aniso=None, detail=3):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    if aniso:
        mp.inputs["Scale"].default_value = aniso
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    bp.inputs["Distance"].default_value = dist
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    nt.links.new(mp.outputs[0], n.inputs["Vector"])
    nt.links.new(n.outputs[0], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    return n


def cloth_mat(name, color, tex=None, rough=0.85, denim=False, folds=0.5, blotch=1.0):
    """cloth: rest-pose noise folds (UV-free, uses the rest position attribute) + optional front/back texture"""
    m, nt, b = new_mat(name, rough, 0.2, sheen=0.25 if (tex or max(color) > 0.15) else 0.04)
    if tex:
        uv = nt.nodes.new("ShaderNodeUVMap")
        uv.uv_map = "UV"
        im = nt.nodes.new("ShaderNodeTexImage")
        im.image = bpy.data.images.load(tex, check_existing=True)
        im.extension = "EXTEND"
        nt.links.new(uv.outputs[0], im.inputs[0])
        nt.links.new(im.outputs[0], b.inputs["Base Color"])
    else:
        at = nt.nodes.new("ShaderNodeAttribute")
        at.attribute_name = "rest"
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 220 if denim else 14
        n.inputs["Detail"].default_value = 4
        rp = nt.nodes.new("ShaderNodeValToRGB")
        c = np.array(color)
        rp.color_ramp.elements[0].position = 0.35
        rp.color_ramp.elements[1].position = 0.65
        rp.color_ramp.elements[0].color = (*srgb(c * (0.88 if denim else 1 - 0.08 * blotch)), 1)
        rp.color_ramp.elements[1].color = (*srgb(np.clip(c * (1.07 if denim else 1 + 0.04 * blotch), 0, 1)), 1)
        nt.links.new(at.outputs["Vector"], n.inputs["Vector"])
        nt.links.new(n.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
    at2 = nt.nodes.new("ShaderNodeAttribute")
    at2.attribute_name = "rest"
    n2 = nt.nodes.new("ShaderNodeTexNoise")
    n2.inputs["Scale"].default_value = 9
    n2.inputs["Detail"].default_value = 2.5
    n2.inputs["Distortion"].default_value = 1.2
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = folds
    bp.inputs["Distance"].default_value = 0.03
    nt.links.new(at2.outputs["Vector"], n2.inputs["Vector"])
    nt.links.new(n2.outputs[0], bp.inputs["Height"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    return m


# ------------------------------------------------------------------ mesh helpers
def vert_normals(V, F):
    n = np.zeros_like(V)
    F = np.asarray(F)
    fn = np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]])
    for k in range(4):
        np.add.at(n, F[:, k], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)


def edges_of(F):
    F = np.asarray(F)
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]])
    e = e[e[:, 0] != e[:, 1]]
    return np.unique(np.sort(e, 1), axis=0)


def boundary(F):
    F = np.asarray(F)
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]])
    e = np.sort(e[e[:, 0] != e[:, 1]], 1)
    u, c = np.unique(e, axis=0, return_counts=True)
    return np.unique(u[c == 1])


def smooth(V, F, it=5, lam=0.5, keep=None):
    E = edges_of(F)
    V = V.copy()
    deg = np.zeros(len(V))
    np.add.at(deg, E[:, 0], 1)
    np.add.at(deg, E[:, 1], 1)
    deg = np.maximum(deg, 1)
    for _ in range(it):
        s = np.zeros_like(V)
        np.add.at(s, E[:, 0], V[E[:, 1]])
        np.add.at(s, E[:, 1], V[E[:, 0]])
        d = s / deg[:, None] - V
        if keep is not None:
            d = d * (1 - keep)[:, None]
        V += lam * d
    return V


def sstep(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def noise3(P, scale, seed=0):
    """cheap smooth value noise"""
    rng = np.random.default_rng(seed)
    out = np.zeros(len(P))
    for k in range(6):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        out += np.sin((P @ d) * scale * rng.uniform(0.6, 1.6) + rng.uniform(0, 6.28))
    return out / 6


# ------------------------------------------------------------------ mapping mocap -> rig
MAP = {"root": ["Hips"], "spine05": ["Hips", "LowerBack", 0.5], "spine04": ["LowerBack"],
       "spine03": ["LowerBack", "Spine", 0.5], "spine02": ["Spine"], "spine01": ["Spine1"],
       "neck01": ["Neck"], "neck02": ["Neck", "Neck1", 0.5], "neck03": ["Neck1"], "head": ["Head"]}
for s, S in (("L", "Left"), ("R", "Right")):
    MAP.update({f"pelvis.{s}": ["Hips"], f"clavicle.{s}": [S + "Shoulder"], f"shoulder01.{s}": [S + "Shoulder", S + "Arm", 0.35],
                f"upperarm01.{s}": [S + "Arm"], f"upperarm02.{s}": [S + "Arm"],
                f"lowerarm01.{s}": [S + "ForeArm"], f"lowerarm02.{s}": [S + "ForeArm"], f"wrist.{s}": [S + "Hand"],
                f"upperleg01.{s}": [S + "UpLeg"], f"upperleg02.{s}": [S + "UpLeg"],
                f"lowerleg01.{s}": [S + "Leg"], f"lowerleg02.{s}": [S + "Leg"], f"foot.{s}": [S + "Foot"]})


def _align(a, b):
    """minimal rotation taking direction a to direction b"""
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b)
    return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())


def _slerp(Ra, Rb, k):
    qa, qb = Matrix(Ra.tolist()).to_quaternion(), Matrix(Rb.tolist()).to_quaternion()
    return np.array(qa.slerp(qb, k).to_matrix())


# ------------------------------------------------------------------ outfits
OUTFITS = {
    "tshirt": dict(top=("short", (0.86, 0.07, 0.07)), pants=(0.30, 0.31, 0.35), shoes=((0.93, 0.93, 0.93), (0.98, 0.98, 0.98))),
    "thief": dict(top=("long", (0.06, 0.06, 0.07)), pants=(0.09, 0.09, 0.11), shoes=((0.05, 0.05, 0.05), (0.1, 0.1, 0.1)), mask=(0.05, 0.05, 0.055), gloves=(0.05, 0.05, 0.05)),
    "suit": dict(top=("jacket", "suit"), pants=(0.10, 0.11, 0.15), shoes=((0.05, 0.04, 0.03), (0.04, 0.03, 0.02))),
    "police": dict(top=("long", "police"), pants=(0.07, 0.08, 0.14), shoes=((0.03, 0.03, 0.03), (0.03, 0.03, 0.03)), hat="police"),
    "guard": dict(top=("long", "guard"), pants=(0.12, 0.13, 0.17), shoes=((0.03, 0.03, 0.03), (0.03, 0.03, 0.03))),
    "worker": dict(top=("long", "worker"), pants=(0.16, 0.20, 0.33), shoes=((0.45, 0.30, 0.16), (0.2, 0.15, 0.1)), hat="helmet"),
    "hoodie": dict(top=("long", (0.10, 0.10, 0.12)), pants=(0.16, 0.18, 0.24), shoes=((0.2, 0.2, 0.2), (0.9, 0.9, 0.9)), hood=(0.10, 0.10, 0.12)),
    "hero": dict(top=("hoodie", (0.96, 0.64, 0.10)), pants=(0.15, 0.18, 0.27), shoes=((0.94, 0.94, 0.94), (0.98, 0.98, 0.98))),
    "gardener": dict(top=("short", (0.18, 0.48, 0.20)), pants=(0.32, 0.27, 0.20), shoes=((0.3, 0.2, 0.12), (0.2, 0.15, 0.1)), hat="cap"),
    "cardigan": dict(top=("jacket", (0.42, 0.36, 0.27)), pants=(0.27, 0.27, 0.29), shoes=((0.25, 0.15, 0.08), (0.12, 0.08, 0.05))),
    "tourist": dict(top=("short", (0.20, 0.42, 0.75)), pants=(0.55, 0.48, 0.36), shoes=((0.9, 0.9, 0.9), (0.95, 0.95, 0.95))),
}
SKIN = {"light": (0.84, 0.62, 0.51), "tan": (0.74, 0.52, 0.40), "brown": (0.55, 0.36, 0.25), "dark": (0.34, 0.21, 0.14), "asian": (0.82, 0.62, 0.47)}
HAIR = {"brown": (0.13, 0.075, 0.045), "black": (0.035, 0.03, 0.03), "grey": (0.62, 0.61, 0.60), "blond": (0.55, 0.40, 0.20), "darkgrey": (0.30, 0.29, 0.28)}
TEX = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tex3")


def wd_(a, b):
    c = np.cross(a, b)
    return c / (np.linalg.norm(c, axis=1, keepdims=True) + 1e-9)


def _kit_fcurves(o):
    import kit3
    return kit3.fcurves(o) if o.animation_data and o.animation_data.action else []


class Person:
    def __init__(self, name="Man", outfit="tshirt", skin="light", hair="brown", hair_style="short", beard=None,
                 belly=0.0, glasses=False, scale=1.0, sub=1, fingers=0.35, seed=1, chest=1.0, **over):
        self.name = name
        self.d = base()
        self.O = dict(OUTFITS[outfit], **over)
        self.scale = scale
        self.sub = sub
        self.seed = seed
        self.V = self.d["V"].copy()
        self.skin = SKIN.get(skin, skin)
        self.haircol = HAIR.get(hair, hair)
        self.parts = []
        self._chest(chest)
        if belly:
            self._belly(belly)
        self._rig()
        self._weights()
        self._body()
        self._eyes()
        if hair_style and "mask" not in self.O:
            self._hair(hair_style)
        self._brows()
        if beard:
            self._beard(beard)
        self._top()
        self._pants()
        self._hemfix()
        self._shoes()
        if "mask" in self.O:
            self._mask()
        if "hood" in self.O:
            self._hood()
        if self.O.get("hat"):
            self._hat(self.O["hat"])
        if glasses:
            self._glasses(thick=0.0030 if glasses == "round" else 0.0016)
        self.curl(fingers)
        self.lids(-9)

    def lids(self, deg, frame=None):
        """upper eyelids: negative = wider open, about 26 = closed"""
        for s in "LR":
            pb = self.ob.pose.bones[f"orbicularis03.{s}"]
            self._axis_rot(pb, np.array([1.0, 0, 0]), deg)
            if frame:
                pb.keyframe_insert("rotation_quaternion", frame=frame)

    def blink(self, frames, open_=-9):
        for f in frames:
            for df, a in ((-2, open_), (0, 24), (1, 24), (4, open_)):
                self.lids(a, f + df)

    # -------------------------------------------------------------- shape
    def _chest(self, k):
        """the base mesh has the chest of a bodybuilder: bring its front back to a calm, almost straight line (k = 1 full, 0 off)"""
        if not k:
            return
        V = self.V
        arm = np.zeros(len(V))
        for b, ws in self.d["weights"].items():
            if b.startswith(self.ARM):
                for i, w in ws:
                    arm[i] += w
        z = V[:, 2]
        f = np.interp(z, [0.94, 1.02, 1.10, 1.18, 1.24, 1.30, 1.35, 1.40, 1.44, 1.48], [1.0, 0.92, 0.86, 0.80, 0.75, 0.70, 0.72, 0.80, 0.92, 1.0])
        f = 1 - (1 - f) * k * np.clip(1 - arm * 1.2, 0, 1) * (np.abs(V[:, 0]) < 0.26)
        y0 = -0.018
        V[:, 1] = np.where(V[:, 1] < y0, y0 + (V[:, 1] - y0) * f, V[:, 1])

    def _belly(self, k):
        V = self.V
        c = np.array([0, -0.02, 1.08])
        d = V - c
        r2 = (d[:, 0] / 0.19) ** 2 + (d[:, 1] / 0.20) ** 2 + (d[:, 2] / 0.22) ** 2
        g = np.exp(-r2 * 1.1) * k
        front = sstep(-d[:, 1], -0.02, 0.12)
        V[:, 1] -= 0.10 * g * front
        V[:, 0] += d[:, 0] * 0.35 * g
        self.V = V

    # -------------------------------------------------------------- rig
    def _rig(self):
        arm = bpy.data.armatures.new(self.name + "_rig")
        ob = bpy.data.objects.new(self.name, arm)
        bpy.context.collection.objects.link(ob)
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.mode_set(mode="EDIT")
        for n, b in self.d["bones"].items():
            e = arm.edit_bones.new(n)
            e.head, e.tail = b["head"], b["tail"]
            if (e.tail - e.head).length < 1e-4:
                e.tail = e.head + Vector((0, 0, 0.01))
        for n, b in self.d["bones"].items():
            if b["parent"]:
                arm.edit_bones[n].parent = arm.edit_bones[b["parent"]]
        bpy.ops.object.mode_set(mode="OBJECT")
        ob.scale = (self.scale,) * 3
        self.ob = ob
        self.rest = {n: np.array(arm.bones[n].matrix_local.to_3x3()) for n in self.d["bones"]}
        for pb in ob.pose.bones:
            pb.rotation_mode = "QUATERNION"

    def _weights(self):
        self.W = {}
        for b, ws in self.d["weights"].items():
            for i, w in ws:
                self.W.setdefault(i, []).append((b, w))

    def _mesh(self, name, V, F, src=None, mats=(), sub=None, attrs=None, smooth_=True, bone=None, mat_idx=None):
        """create a skinned mesh; src = base-vertex index per vertex (weights), or bone = rigidly attached"""
        me = bpy.data.meshes.new(f"{self.name}_{name}")
        me.from_pydata(np.asarray(V).tolist(), [], [list(map(int, f)) for f in F])
        if smooth_:
            me.shade_smooth()
        for m in mats:
            me.materials.append(m)
        if mat_idx is not None:
            me.polygons.foreach_set("material_index", np.asarray(mat_idx, np.int32))
        for k, a in (attrs or {}).items():
            if k == "UV":
                uv = me.uv_layers.new(name="UV")
                li = np.empty(len(me.loops), np.int32)
                me.loops.foreach_get("vertex_index", li)
                uv.data.foreach_set("uv", np.asarray(a, np.float32)[li].ravel())
            elif k == "UVF":
                uv = me.uv_layers.new(name="UV")
                uv.data.foreach_set("uv", np.asarray(a, np.float32).ravel())
            elif k == "Col":
                c = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
                c.data.foreach_set("color", np.concatenate([a, np.ones((len(a), 1))], 1).astype(np.float32).ravel())
            else:
                at = me.attributes.new(k, "FLOAT_VECTOR", "POINT")
                at.data.foreach_set("vector", np.asarray(a, np.float32).ravel())
        ob = bpy.data.objects.new(f"{self.name}_{name}", me)
        bpy.context.collection.objects.link(ob)
        ob.parent = self.ob
        if bone:
            g = ob.vertex_groups.new(name=bone)
            g.add(list(range(len(V))), 1.0, "REPLACE")
        else:
            by = {}
            for k, i in enumerate(src):
                for b, w in self.W.get(int(i), ()):
                    by.setdefault(b, []).append((k, w))
            for b, ws in by.items():
                g = ob.vertex_groups.new(name=b)
                for k, w in ws:
                    g.add((k,), w, "REPLACE")
        md = ob.modifiers.new("Arm", "ARMATURE")
        md.object = self.ob
        md.use_deform_preserve_volume = True
        s = self.sub if sub is None else sub
        if s:
            sm = ob.modifiers.new("Sub", "SUBSURF")
            sm.levels = sm.render_levels = s
        self.parts.append(ob)
        return ob

    def _region(self, F, keys):
        """per-face weight carried by bones whose name starts with one of keys"""
        if not hasattr(self, "_rw"):
            self._rw = {}
        k = tuple(keys)
        if k not in self._rw:
            a = np.zeros(len(self.V))
            for i, ws in self.W.items():
                a[i] = sum(w for b, w in ws if b.startswith(k)) / max(1e-9, sum(w for _, w in ws))
            self._rw[k] = a
        return self._rw[k][np.asarray(F)].mean(1)

    ARM = ("upperarm", "lowerarm", "wrist", "finger", "metacarpal")

    # -------------------------------------------------------------- body
    def _head(self):
        b = self.d["bones"]
        return b["head"]["head"], b["head"]["tail"], b["eye.L"]["head"], b["eye.R"]["head"]

    def _body(self):
        F = np.array(self.d["groups"]["body"])
        V = self.V
        # drop skin hidden under clothes (torso, legs, feet, covered arms) - cheaper and no poke-through
        c = V[F].mean(1)
        sh, el = self.d["bones"]["upperarm01.L"]["head"], self.d["bones"]["lowerarm01.L"]["head"]
        wr = self.d["bones"]["wrist.L"]["head"]
        ax = np.abs(c[:, 0])
        cm = np.stack([ax, c[:, 1], c[:, 2]], 1)
        t_up = ((cm - sh) @ (el - sh)) / ((el - sh) @ (el - sh))
        t_lo = ((cm - el) @ (wr - el)) / ((wr - el) @ (wr - el))
        arm = self._region(F, self.ARM) > 0.5
        short = self.O["top"][0] == "short"
        keep_arm = arm & ((t_up > 0.45) if short else (t_lo > 0.70))
        hz = self.d["bones"]["neck01"]["head"][2]
        head = (c[:, 2] > hz - 0.045) & (ax < 0.16)
        keep = head | keep_arm
        F = F[keep]
        idx = np.unique(F)
        mp = -np.ones(len(V), int)
        mp[idx] = np.arange(len(idx))
        P = V[idx]
        col = np.repeat(np.array(self.skin)[None], len(P), 0)
        h0, h1, eL, eR = self._head()
        ez = eL[2]
        # mouth / nose landmarks from the rig
        jaw = self.d["bones"]["jaw"]["tail"]
        mz = self.d["bones"]["oris03.L"]["head"][2] - 0.0125
        fy = -P[:, 1]
        front = P[:, 1] < h0[1] - 0.02

        def blob(cx, cz, rx, rz, amt, color, sym=False):
            x = np.abs(P[:, 0]) if sym else P[:, 0]
            r = ((x - cx) / rx) ** 2 + ((P[:, 2] - cz) / rz) ** 2
            k = np.exp(-r * 1.2) * amt * front
            col[:] = col * (1 - k[:, None]) + np.array(color) * k[:, None]
        red = np.clip(np.array(self.skin) * np.array([1.08, 0.72, 0.68]), 0, 1)
        blob(0.036, ez - 0.045, 0.026, 0.024, 0.45, red, True)
        blob(0, ez - 0.040, 0.016, 0.018, 0.40, red)
        blob(0, jaw[2] + 0.01, 0.03, 0.02, 0.18, red)
        blob(0.031, ez - 0.012, 0.022, 0.009, 0.25, np.array(self.skin) * np.array([0.8, 0.66, 0.66]), True)
        ears = np.exp(-(((np.abs(P[:, 0]) - 0.085) / 0.014) ** 2 + ((P[:, 2] - ez + 0.02) / 0.035) ** 2)) * (np.abs(P[:, 0]) > 0.070) * 0.4
        col[:] = col * (1 - ears[:, None]) + red * ears[:, None]
        # stubble shadow
        r = ((P[:, 0]) / 0.062) ** 2 + ((P[:, 2] - (mz - 0.022)) / 0.040) ** 2
        k = np.clip(1.25 - r, 0, 1) * 0.16 * front
        col[:] = col * (1 - k[:, None]) + np.array([0.30, 0.25, 0.24]) * k[:, None]
        # lips
        sm = getattr(self, "smile", 0.0)
        lx = 0.0265 + 0.0055 * sm
        up = np.clip(1 - np.abs(P[:, 0]) / lx, 0, 1) ** 0.5
        dz = P[:, 2] - mz - (0.0105 * np.clip(np.abs(P[:, 0]) / lx, 0, 1.2) ** 2 - 0.0015) * sm
        e = np.where(dz > 0, dz / (0.0080 * up + 1e-4), -dz / (0.0105 * up + 1e-4))
        k = np.clip(1.35 - e, 0, 1) * (np.abs(P[:, 0]) < lx) * front
        lc = np.clip(np.array(self.skin) * np.array([0.90, 0.62, 0.60]), 0, 1)
        col[:] = col * (1 - k[:, None]) + lc * k[:, None]
        # scalp tint under the hair
        self.lip = (lx, mz)
        g = noise3(P, 90, 3) * 0.018
        col = np.clip(col * (1 + g[:, None]), 0, 1)
        lin = np.where(col <= 0.04045, col / 12.92, ((col + 0.055) / 1.055) ** 2.4)
        m = vcol_mat(self.name + "_skin", 0.48, 0.35, bump=0.12, scale=420)
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Sheen Weight"].default_value = 0.0
        self.body = self._mesh("body", P, mp[F], idx, [m], attrs={"Col": lin})
        # lashes
        L = []
        for g_ in ("helper-l-eyelashes-2", "helper-r-eyelashes-2"):
            L += self.d["groups"][g_]
        L = np.array(L)
        idx = np.unique(L)
        mp[:] = -1
        mp[idx] = np.arange(len(idx))
        self._mesh("lash", V[idx], mp[L], idx, [flat_mat(self.name + "_lash", (0.05, 0.035, 0.03), 0.7)], sub=0)

    def _eyes(self, iris=(0.24, 0.13, 0.06)):
        m, nt, b = new_mat(self.name + "_eye", 0.08, 0.5, coat=1.0)
        tc = nt.nodes.new("ShaderNodeAttribute")
        tc.attribute_name = "ang"
        rp = nt.nodes.new("ShaderNodeValToRGB")
        e = rp.color_ramp.elements
        e[0].position, e[0].color = 0.0, (0.004, 0.004, 0.004, 1)
        e[1].position, e[1].color = 1.0, (*srgb((0.88, 0.85, 0.83)), 1)
        for p, c in ((0.165, (0.004, 0.004, 0.004)), (0.19, srgb(np.array(iris) * 1.5)), (0.36, srgb(iris)), (0.415, srgb(np.array(iris) * 0.35)), (0.45, srgb((0.86, 0.84, 0.82)))):
            k = e.new(p)
            k.color = (*c, 1)
        sp = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Vector"], sp.inputs[0])
        nt.links.new(sp.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        for s in ("L", "R"):
            i = np.unique(np.array(self.d["groups"][f"helper-{s.lower()}-eye"]))
            q = self.V[i]
            c = (q.min(0) + q.max(0)) / 2
            r = (q.max(0) - q.min(0))[[0, 2]].mean() / 2
            n, k = 24, 16
            V, F, A = [], [], []
            for a in range(k + 1):
                th = math.pi * a / k
                for j in range(n):
                    ph = 2 * math.pi * j / n
                    V.append(c + r * np.array([math.sin(th) * math.cos(ph), -math.cos(th), math.sin(th) * math.sin(ph)]))
                    A.append((min(1.0, th / 1.35), 0, 0))
            for a in range(k):
                for j in range(n):
                    F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
            self._mesh(f"eye{s}", np.array(V), F, bone=f"eye.{s}", mats=[m], sub=0, attrs={"ang": np.array(A)})

    # -------------------------------------------------------------- hair
    def _scalp(self, low=0.0):
        """faces of the head covered by hair, with a 0..1 'height' weight"""
        F = np.array(self.d["groups"]["body"])
        V = self.V
        h0, h1, eL, eR = self._head()
        c = V[F].mean(1)
        cen = np.array([0, h0[1] + 0.012, eL[2] + 0.02])
        d = c - cen
        az = np.degrees(np.arctan2(np.abs(d[:, 0]), -d[:, 1]))   # 0 front, 90 side, 180 back
        z = c[:, 2] - eL[2]
        # hairline height above the eye line as a function of azimuth
        line = np.interp(az, [0, 25, 42, 55, 66, 76, 90, 100, 125, 180], [0.072, 0.070, 0.060, 0.050, 0.020, -0.012, 0.022, 0.030, -0.045, -0.070]) + low
        ear = (np.abs(c[:, 0]) > 0.0735) & (z < 0.022) & (z > -0.06) & (az > 70) & (az < 125)
        k = (z > line) & ~ear & (c[:, 2] > h0[2] - 0.02)
        return F[k], cen, eL[2]

    def _hair(self, style):
        F, cen, ez = self._scalp({"receding": 0.02}.get(style, 0.0))
        V = self.V
        N = vert_normals(V, np.array(self.d["groups"]["body"]))
        idx = np.unique(F)
        P, Nn = V[idx], N[idx]
        d = P - cen
        az = np.degrees(np.arctan2(np.abs(d[:, 0]), -d[:, 1]))
        top = sstep(P[:, 2] - ez, 0.035, 0.095)
        thick = 0.004 + 0.013 * top
        if style == "receding":
            thick = 0.003 + 0.007 * top
        if style == "fluffy":
            thick = 0.006 + 0.024 * top + 0.007 * top * noise3(P, 28, 5)
        mp = -np.ones(len(V), int)
        mp[idx] = np.arange(len(idx))
        FF = mp[F]
        bd = boundary(FF)
        th = thick.copy()
        th[bd] = 0.0005
        th = smooth(th[:, None], FF, 2)[:, 0]
        H = P + Nn * th[:, None]
        H = smooth(H, FF, 2, 0.4)
        m = self._hairmat()
        hat = self.O.get("hat")
        zlim = ez + {"police": 0.050, "helmet": 0.052, "cap": 0.046, "flatcap": 0.044, "tri": 0.052, "mob": 0.050}.get(hat, 9)
        capF = FF[H[FF][:, :, 2].max(1) < zlim] if hat else FF
        self._mesh("haircap", H, capF, bone="head", mats=[m], sub=1)
        # strands: curved ribbons combed forward/sideways on top, down on the sides
        rng = np.random.default_rng(self.seed)
        A = np.linalg.norm(np.cross(P[FF[:, 2]] - P[FF[:, 0]], P[FF[:, 3]] - P[FF[:, 1]]), axis=1)
        w = A / A.sum()
        n = {"receding": 3200, "fluffy": 7500}.get(style, 5200)
        f = rng.choice(len(FF), n, p=w)
        u, v = rng.random((2, n))
        q = FF[f]
        bl = ((1 - u) * (1 - v))[:, None], (u * (1 - v))[:, None], (u * v)[:, None], ((1 - u) * v)[:, None]
        p0 = sum(b * H[q[:, k]] for k, b in enumerate(bl))
        nn = sum(b * Nn[q[:, k]] for k, b in enumerate(bl))
        nn /= np.linalg.norm(nn, axis=1, keepdims=True)
        tp = sum(b[:, 0] * top[q[:, k]] for k, b in enumerate(bl))
        if hat:
            ok = p0[:, 2] < zlim - 0.012
            p0, nn, tp = p0[ok], nn[ok], tp[ok] * 0.15
            n = len(p0)
        comb_top = np.stack([0.75 * np.ones(n), -0.55 * np.ones(n), 0.05 * np.ones(n)], 1)
        comb_side = np.stack([np.zeros(n), 0.35 * np.ones(n), -1.0 * np.ones(n)], 1)
        comb = comb_top * tp[:, None] + comb_side * (1 - tp)[:, None] + rng.normal(0, 0.22, (n, 3))
        comb -= nn * (comb * nn).sum(1, keepdims=True)
        comb /= np.linalg.norm(comb, axis=1, keepdims=True) + 1e-9
        if style == "fluffy":
            comb = comb + 0.75 * noise3(p0, 30, 11)[:, None] * wd_(nn, comb) + rng.normal(0, 0.18, (n, 3))
            comb -= nn * (comb * nn).sum(1, keepdims=True)
            comb /= np.linalg.norm(comb, axis=1, keepdims=True) + 1e-9
        ln = (0.012 + 0.034 * tp) * rng.uniform(0.6, 1.15, n) * {"receding": 0.7, "fluffy": 1.25}.get(style, 1)
        lift = (0.10 + 0.30 * tp) * ln
        wd = np.cross(nn, comb)
        w0 = rng.uniform(0.0007, 0.0013, n)
        segs = 4
        VV, FF2 = [], []
        for s in range(segs + 1):
            t = s / segs
            c = p0 + comb * (ln * t)[:, None] + nn * (lift * (1.6 * t - 1.5 * t * t))[:, None] - np.array([0, 0, 1]) * (ln * 0.18 * t * t * tp)[:, None]
            ww = (w0 * (1 - 0.8 * t ** 2))[:, None]
            VV.append(c - wd * ww)
            VV.append(c + wd * ww)
        VV = np.stack(VV, 1).reshape(-1, 3)
        k = 2 * (segs + 1)
        b0 = np.arange(n)[:, None] * k
        for s in range(segs):
            FF2.append(np.concatenate([b0 + 2 * s, b0 + 2 * s + 1, b0 + 2 * s + 3, b0 + 2 * s + 2], 1))
        self._mesh("strands", VV, np.concatenate(FF2), bone="head", mats=[m], sub=0)

    def _hairmat(self):
        m, nt, b = new_mat(self.name + "_hair", 0.42, 0.45)
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 55
        tc = nt.nodes.new("ShaderNodeTexCoord")
        rp = nt.nodes.new("ShaderNodeValToRGB")
        c = np.array(self.haircol)
        rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.35, 0.7
        rp.color_ramp.elements[0].color = (*srgb(c * 0.85), 1)
        rp.color_ramp.elements[1].color = (*srgb(np.clip(c * 1.2, 0, 1)), 1)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs[0], rp.inputs[0])
        nt.links.new(rp.outputs[0], b.inputs["Base Color"])
        b.inputs["Anisotropic"].default_value = 0.5
        return m

    def _ribbons(self, name, P0, D, N, L, W, mat, segs=2, bone="head"):
        n = len(P0)
        VV, FF = [], []
        wd = np.cross(N, D)
        for s in range(segs + 1):
            t = s / segs
            c = P0 + D * (L * t)[:, None] + N * (L * 0.12 * math.sin(math.pi * t))[:, None]
            ww = (W * (1 - 0.7 * t))[:, None]
            VV += [c - wd * ww, c + wd * ww]
        VV = np.stack(VV, 1).reshape(-1, 3)
        k = 2 * (segs + 1)
        b0 = np.arange(n)[:, None] * k
        for s in range(segs):
            FF.append(np.concatenate([b0 + 2 * s, b0 + 2 * s + 1, b0 + 2 * s + 3, b0 + 2 * s + 2], 1))
        return self._mesh(name, VV, np.concatenate(FF), bone=bone, mats=[mat], sub=0)

    def _face_project(self, xz):
        """front surface points of the face at (x, z) -> position + normal"""
        F = np.array(self.d["groups"]["body"])
        V = self.V
        h0, h1, eL, eR = self._head()
        c = V[F].mean(1)
        k = (c[:, 2] > h0[2] - 0.10) & (c[:, 1] < h0[1])
        from mathutils.bvhtree import BVHTree
        if not hasattr(self, "_bvh"):
            self._bvh = BVHTree.FromPolygons([Vector(v) for v in V], [tuple(int(i) for i in f) for f in F[k]])
        P, N = [], []
        for x, z in xz:
            h = self._bvh.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
            if h[0] is None:
                P.append((np.nan,) * 3)
                N.append((0, -1, 0))
            else:
                P.append(tuple(h[0]))
                N.append(tuple(h[1] if h[1].y < 0 else -h[1]))
        P, N = np.array(P), np.array(N)
        ok = ~np.isnan(P[:, 0])
        return P, N, ok

    def _brows(self):
        rng = np.random.default_rng(self.seed + 5)
        h0, h1, eL, eR = self._head()
        ez = eL[2]
        n = 520
        xz, D = [], []
        for s in (-1, 1):
            t = rng.random(n)
            x = 0.0125 + 0.040 * t
            wd = 0.0021 * (1 - 0.65 * t) * np.clip(t * 9 + 0.35, 0, 1)
            z = ez + 0.0150 + 0.0050 * np.sin(np.pi * np.clip(t * 0.8 + 0.08, 0, 1)) - 0.005 * t ** 3 + getattr(self, "btilt", 0.0) * 0.008 * (t - 0.45) + max(0.0, getattr(self, "smile", 0.0)) * 0.0025 + rng.normal(0, 1, n).clip(-1.6, 1.6) * wd
            xz += [(s * a, b) for a, b in zip(x, z)]
            D += [(s * 1.0, 0, 0.75 - 1.05 * a + r) for a, r in zip(t, rng.normal(0, 0.18, n))]
        P, N, ok = self._face_project(xz)
        D = np.array(D)
        D -= N * (D * N).sum(1, keepdims=True)
        D /= np.linalg.norm(D, axis=1, keepdims=True)
        m = flat_mat(self.name + "_brow", np.array(self.haircol) * 0.75 + np.array(self.skin) * 0.22, 0.7)
        L = rng.uniform(0.005, 0.009, len(P))
        self._ribbons("brows", (P + N * 0.0004)[ok], D[ok], N[ok], L[ok], np.full(ok.sum(), 0.00032), m)

    def _beard(self, kind):
        rng = np.random.default_rng(self.seed + 9)
        lx, mz = self.lip
        n = 2600 if kind == "full" else 700
        if kind == "full":
            x = rng.uniform(-0.066, 0.066, n)
            z = mz + rng.uniform(-0.055, 0.045, n)
            k = ~((np.abs(x) < 0.027) & (z > mz - 0.012) & (z < mz + 0.007)) & (z < mz + 0.014 + np.abs(x) * 0.75) & (z < mz + 0.055)
        else:  # moustache
            x = rng.uniform(-0.034, 0.034, n)
            z = mz + 0.0135 - np.abs(x) * 0.22 + rng.normal(0, 0.0028, n)
            k = np.ones(n, bool)
        xz = list(zip(x[k], z[k]))
        P, N, ok = self._face_project(xz)
        D = np.stack([np.sign(P[:, 0]) * 0.35, np.zeros(len(P)), -np.ones(len(P))], 1)
        D -= N * (D * N).sum(1, keepdims=True)
        D /= np.linalg.norm(D, axis=1, keepdims=True)
        m = self._hairmat()
        L = rng.uniform(0.009, 0.018, len(P)) if kind == "full" else rng.uniform(0.008, 0.013, len(P))
        self._ribbons("beard", (P + N * 0.0004)[ok], D[ok], N[ok], L[ok], np.full(ok.sum(), 0.0007), m, 3)

    # -------------------------------------------------------------- clothes
    def _tights(self):
        F = np.array(self.d["groups"]["helper-tights"])
        return F, self.V[F].mean(1)

    def _arm_t(self, c):
        sh, el = self.d["bones"]["upperarm01.L"]["head"], self.d["bones"]["lowerarm01.L"]["head"]
        wr = self.d["bones"]["wrist.L"]["head"]
        cm = np.stack([np.abs(c[:, 0]), c[:, 1], c[:, 2]], 1)
        tu = ((cm - sh) @ (el - sh)) / ((el - sh) @ (el - sh))
        tl = ((cm - el) @ (wr - el)) / ((wr - el) @ (wr - el))
        return tu, tl

    def _garment(self, name, F, offset, mat, it=6, keep_b=0.6, tex=False, thickness=0.004, rib=0.0, sub=None, folds=0.0, seed=0):
        V = self.V
        N = vert_normals(V, np.array(self.d["groups"]["helper-tights"]))
        idx = np.unique(F)
        mp = -np.ones(len(V), int)
        mp[idx] = np.arange(len(idx))
        FF = mp[F]
        P, Nn = V[idx], N[idx]
        off = offset(P, Nn) if callable(offset) else np.full(len(P), offset)
        k = np.zeros(len(P))
        k[boundary(FF)] = keep_b
        Q = smooth(P, FF, it, 0.5, k)
        # do not sink below the body
        d = ((Q - P) * Nn).sum(1)
        Q = Q + Nn * (np.maximum(0, -d) + off)[:, None]
        Q = smooth(Q, FF, 2, 0.4, k)
        if folds:
            Q = Q + Nn * (noise3(P * np.array([1, 1, 2.2]), 34, seed) * folds)[:, None]
        attrs = {"rest": P}
        if tex:
            f = np.asarray(FF)
            fc = P[f].mean(1)
            fnn = Nn[f].mean(1)
            back = fnn[:, 1] > 0.05
            uv = np.zeros((len(f), 4, 2))
            u = P[f][:, :, 0] / 1.3 + 0.5
            v = (P[f][:, :, 2] - 0.75) / 0.85
            uv[..., 0] = np.where(back[:, None], 0.5 + (1 - u) * 0.5, u * 0.5)
            uv[..., 1] = v
            attrs["UVF"] = uv.reshape(-1, 2)
        ob = self._mesh(name, Q, FF, idx, [mat], sub=sub, attrs=attrs)
        if thickness:
            so = ob.modifiers.new("Solid", "SOLIDIFY")
            so.thickness = thickness
            so.offset = -1
            ob.modifiers.move(ob.modifiers.find("Solid"), 1)
        return ob

    def _top(self):
        kind, col = self.O["top"]
        F, c = self._tights()
        tu, tl = self._arm_t(c)
        ax = np.abs(c[:, 0])
        neck = self.d["bones"]["neck01"]["head"]
        arm = self._region(F, self.ARM) > 0.5
        hem = self.O.get("hem", {"short": 0.895, "long": 0.905, "jacket": 0.79, "hoodie": 0.880}[kind])
        waist_z = 0.985
        body = (c[:, 2] > waist_z) & ~arm
        nz = c[:, 2] - (neck[2] + 0.026) - (c[:, 1] - neck[1]) * 0.75   # tilted neckline
        body &= (nz < 0) | (ax > 0.095)
        lim = tu < 0.60 if kind == "short" else tl < (0.93 if kind == "jacket" else 0.97)
        F = F[body | (arm & lim)]
        loose = self.O.get("loose", {"short": 0.006, "long": 0.006, "jacket": 0.012, "hoodie": 0.015}[kind])
        V = self.V
        N = vert_normals(V, np.array(self.d["groups"]["helper-tights"]))
        idx = np.unique(F)
        mp = -np.ones(len(V), int)
        mp[idx] = np.arange(len(idx))
        FF = mp[F]
        P, Nn = V[idx], N[idx]
        an = np.abs(P[:, 0])
        inarm = self._vw(idx, self.ARM)
        tu_, tl_ = self._arm_t(P)
        o = np.full(len(P), loose) + np.exp(-((P[:, 2] - 1.07) / 0.09) ** 2) * (1 - inarm) * 0.009
        if kind == "short":
            o += sstep(tu_, 0.25, 0.6) * inarm * 0.012
        elif kind == "long":
            o += inarm * 0.004 * sstep(tl_, 0.0, 0.5)
        elif kind == "hoodie":
            o += inarm * (0.004 + 0.012 * np.exp(-((tl_ - 0.72) / 0.22) ** 2)) - inarm * 0.016 * sstep(tl_, 0.84, 0.92)
            o += (1 - inarm) * 0.010 * np.exp(-((P[:, 2] - 1.02) / 0.07) ** 2)
        else:
            o += inarm * (0.002 if "loose" in self.O else 0.006)
        k = np.zeros(len(P))
        bd = boundary(FF)
        k[bd] = 0.6
        Q = smooth(P, FF, {"jacket": 12, "hoodie": 22}.get(kind, 14), 0.5, k)
        d = ((Q - P) * Nn).sum(1)
        Q = smooth(Q + Nn * (np.maximum(0, -d) + o)[:, None], FF, 2, 0.4, k)
        Q = Q + Nn * (noise3(P * np.array([1, 1, 2.2]), 34, self.seed) * (0.0055 if kind == "hoodie" else 0.0028))[:, None]
        # waist loop -> rings down to the hem, shaped like the skirt helper, weighted like it too
        loop = np.array([i for i in bd if P[i, 2] < waist_z + 0.06 and inarm[i] < 0.5])
        cy = P[loop, 1].mean()
        ang = np.arctan2(P[loop, 0], -(P[loop, 1] - cy))
        loop = loop[np.argsort(ang)]
        n = len(loop)
        sk = np.unique(np.array(self.d["groups"]["helper-skirt"]))
        S = V[sk]
        rings = max(2, int(round((waist_z - hem) / 0.030)))
        QQ, src, rest, newF = [Q], [idx], [P], []
        r0 = np.hypot(Q[loop, 0], Q[loop, 1] - cy)
        a0 = np.arctan2(Q[loop, 0], -(Q[loop, 1] - cy))
        z0 = Q[loop, 2]

        def skr(ang_, z):
            """skirt helper radius at (angle, height)"""
            sa = np.arctan2(S[:, 0], -(S[:, 1] - cy))
            sr = np.hypot(S[:, 0], S[:, 1] - cy)
            out = []
            for a_, z_ in zip(ang_, z):
                da = np.angle(np.exp(1j * (sa - a_)))
                w = np.exp(-(da / 0.14) ** 2 - ((S[:, 2] - z_) / 0.025) ** 2)
                out.append((w * sr).sum() / max(1e-9, w.sum()))
            return np.array(out)
        tz = V[np.unique(np.array(self.d["groups"]["helper-tights"]))]
        tz = tz[(tz[:, 2] < 1.02) & (tz[:, 2] > 0.70) & (np.abs(tz[:, 0]) < 0.26)]
        ta, tr_ = np.arctan2(tz[:, 0], -(tz[:, 1] - cy)), np.hypot(tz[:, 0], tz[:, 1] - cy)

        def tir(ang_, z):
            """outer radius of the legs/hips under the hem"""
            out = []
            for a_, z_ in zip(ang_, z):
                k_ = (np.abs(np.angle(np.exp(1j * (ta - a_)))) < 0.22) & (np.abs(tz[:, 2] - z_) < 0.035)
                out.append(tr_[k_].max() if k_.any() else 0)
            return np.array(out)
        s0 = skr(a0, z0)
        prev = loop
        flare = {"short": 0.004, "long": 0.0, "jacket": 0.012, "hoodie": 0.004}[kind]
        for g in range(1, rings + 1):
            t = g / rings
            z = z0 + (hem + 0.012 * np.cos(a0) * (kind == "jacket") - z0) * t
            r = r0 + (skr(a0, z) - s0) * 0.92 + flare * t
            r = np.maximum(r, tir(a0, z) + 0.017)
            if kind == "hoodie" and g >= rings - 1:                    # ribbed band: pulled in
                r = np.maximum(r - 0.013, tir(a0, z) + 0.013)
            fold = 0.0035 * np.sin(a0 * 9 + 1.3 * self.seed) * t
            p = np.stack([np.sin(a0) * (r + fold), cy - np.cos(a0) * (r + fold), z], 1)
            near = np.array([sk[np.argmin(((S - q) ** 2).sum(1))] for q in p])
            QQ.append(p)
            rest.append(p)
            src.append(near)
            cur = np.arange(n) + sum(len(x) for x in QQ[:-1])
            for j in range(n):
                j2 = (j + 1) % n
                newF.append((prev[j], cur[j], cur[j2], prev[j2]))
            prev = cur
        Q, srcs, rest = np.concatenate(QQ), np.concatenate(src), np.concatenate(rest)
        FF = np.concatenate([FF, np.array(newF)])
        tex = os.path.join(TEX, f"top_{col}.png") if isinstance(col, str) else None
        m = cloth_mat(f"{self.name}_top", col if tex is None else (0.5, 0.5, 0.5), tex=tex, folds=0.45 if kind != "jacket" else 0.25, blotch=0.25 if kind == "hoodie" else 1.0)
        attrs = {"rest": rest}
        if tex:
            fn = np.cross(rest[FF[:, 2]] - rest[FF[:, 0]], rest[FF[:, 3]] - rest[FF[:, 1]])
            back = fn[:, 1] > 0.08 * np.linalg.norm(fn, axis=1)
            uv = np.zeros((len(FF), 4, 2))
            u = rest[FF][:, :, 0] / 1.3 + 0.5
            uv[..., 0] = np.where(back[:, None], 0.5 + (1 - u) * 0.5, u * 0.5)
            uv[..., 1] = (rest[FF][:, :, 2] - 0.75) / 0.85
            attrs["UVF"] = uv.reshape(-1, 2)
        mats, mi = [m], None
        if kind == "hoodie":
            mats.append(self._ribmat(col))
            c_ = rest[FF].mean(1)
            _, tlc = self._arm_t(c_)
            inA = np.array([sum(w for b, w in self.W.get(int(i), ()) if b.startswith(self.ARM)) for i in srcs])[FF].mean(1)
            mi = ((inA > 0.5) & (tlc > 0.885)) | (np.arange(len(FF)) >= len(FF) - 2 * n)
        self.top = self._mesh("top", Q, FF, srcs, mats, attrs=attrs, mat_idx=mi)
        so = self.top.modifiers.new("Solid", "SOLIDIFY")
        so.thickness, so.offset = 0.004, -1
        self.top.modifiers.move(self.top.modifiers.find("Solid"), 1)
        if kind == "hoodie":
            self._hoodie(Q, FF, srcs, m, col)
        elif kind == "short":
            self._collar(m)
        elif kind == "long":
            if tex:
                self._shirt_collar((0.10, 0.11, 0.17) if col == "police" else (0.78, 0.80, 0.84) if col == "guard" else (0.93, 0.45, 0.08))
            elif "hood" not in self.O:
                self._collar(m)
        else:
            self._shirt_collar((0.93, 0.93, 0.95))

    def _ribmat(self, col):
        c = np.array(col) * 0.90
        m, nt, b = new_mat(self.name + "_rib", 0.9, 0.15, sheen=0.2)
        b.inputs["Base Color"].default_value = (*srgb(c), 1)
        at = nt.nodes.new("ShaderNodeAttribute")
        at.attribute_name = "rest"
        w = nt.nodes.new("ShaderNodeTexWave")
        w.bands_direction = "DIAGONAL"
        w.inputs["Scale"].default_value = 42
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1, 1, 0)
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.6
        bp.inputs["Distance"].default_value = 0.004
        nt.links.new(at.outputs["Vector"], mp.inputs[0])
        nt.links.new(mp.outputs[0], w.inputs["Vector"])
        nt.links.new(w.outputs["Fac"], bp.inputs["Height"])
        nt.links.new(bp.outputs[0], b.inputs["Normal"])
        return m

    def _hoodie(self, Q, FF, srcs, m, col):
        """what makes a sweater a hoodie: hood lying on the back, cords, kangaroo pocket"""
        from mathutils.bvhtree import BVHTree
        bv = BVHTree.FromPolygons([Vector(v) for v in Q], [tuple(int(i) for i in f) for f in FF])

        def front(x, z, off):
            h = bv.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
            y = h[0].y if h[0] else -0.12
            return np.array([x, y - off, z])

        def near(P):
            return np.array([srcs[np.argmin(((Q - p) ** 2).sum(1))] for p in P])
        # hood: a soft roll round the neck that grows into a hanging bag at the back
        n, k = 48, 20
        ring = self._neck_ring(0.0, 0.0, n)
        neck = self.d["bones"]["neck01"]["head"]
        V, F = [], []
        for j in range(n):
            a = 2 * math.pi * j / n
            back = (1 - math.cos(a)) / 2
            d = np.array([math.sin(a), -math.cos(a), 0.0])
            c = ring[j] + d * (0.020 + 0.022 * back ** 2) + np.array([0, 0, 0.004 - 0.030 * (1 - back) ** 6 + 0.008 * back])
            for i in range(k):
                ph = 2 * math.pi * i / k
                cs, sn = math.cos(ph), math.sin(ph)
                rr = 0.013 + 0.018 * back ** 1.5
                up = 0.024 + 0.012 * math.sin(math.pi * back)
                dn = 0.026 + 0.120 * back ** 3
                z = up * sn * (1 - 0.55 * math.exp(-((ph - math.pi / 2) / 0.42) ** 2)) if sn > 0 else dn * sn
                q = c + d * (rr * cs * (1 + 0.35 * back * max(0, -sn))) + np.array([0, 0, z])
                if sn < 0:
                    q = q + d * (0.018 * back ** 2 * -sn)
                q = q + d * 0.004 * math.sin(3 * a + 2.2 * ph) * back
                V.append(q)
        for j in range(n):
            for i in range(k):
                F.append((j * k + i, ((j + 1) % n) * k + i, ((j + 1) % n) * k + (i + 1) % k, j * k + (i + 1) % k))
        V = np.array(V)
        self._mesh("hoodback", V, F, bone="spine01", mats=[m], sub=1, attrs={"rest": V})
        # pocket
        nu, nv = 14, 8
        P = []
        for b in range(nv + 1):
            t = b / nv
            z = 0.952 + 0.150 * t
            w = 0.118 - 0.040 * sstep(np.array(t), 0.30, 1.0)
            for a in range(nu + 1):
                u = 2 * a / nu - 1
                e = 0.0035 if (b in (0, nv) or a in (0, nu)) else 0.0085
                P.append(front(float(w) * u, z, e))
        P = np.array(P)
        F = [(b * (nu + 1) + a, b * (nu + 1) + a + 1, (b + 1) * (nu + 1) + a + 1, (b + 1) * (nu + 1) + a) for b in range(nv) for a in range(nu)]
        pk = self._mesh("pocket", P, F, near(P), [m], attrs={"rest": P})
        so = pk.modifiers.new("Solid", "SOLIDIFY")
        so.thickness, so.offset = 0.010, -1
        # cords
        V, F, src, tips = [], [], [], []
        r, ms = 0.0034, 8
        for s, l in ((-1, 0.150), (1, 0.128)):
            pts = [front(s * (0.026 + 0.010 * t), 1.452 - l * t, 0.007 if t > 0.2 else 0.012) for t in np.linspace(0, 1, 12)]
            b0 = len(V)
            for i, p in enumerate(pts):
                rad = r * (1.35 if i >= 10 else 1.0)
                for q in range(ms):
                    an = 2 * math.pi * q / ms
                    V.append(p + np.array([rad * math.cos(an), rad * math.sin(an), 0]))
            for i in range(len(pts) - 1):
                for q in range(ms):
                    F.append((b0 + i * ms + q, b0 + i * ms + (q + 1) % ms, b0 + (i + 1) * ms + (q + 1) % ms, b0 + (i + 1) * ms + q))
            F.append(tuple(b0 + (len(pts) - 1) * ms + q for q in range(4)))
            F.append((b0 + (len(pts) - 1) * ms, b0 + (len(pts) - 1) * ms + 3, b0 + (len(pts) - 1) * ms + 5, b0 + (len(pts) - 1) * ms + 7))
        V = np.array(V)
        self._mesh("cords", V, F, near(V), [flat_mat(self.name + "_cord", (0.95, 0.94, 0.90), 0.8)], sub=0)

    def _hemfix(self):
        """keep the hem of the top outside the moving trousers"""
        me = self.top.data
        n = len(me.vertices)
        r = np.empty(n * 3, np.float32)
        me.attributes["rest"].data.foreach_get("vector", r)
        r = r.reshape(-1, 3)
        arm = [self.top.vertex_groups[g].index for g in self.top.vertex_groups.keys() if g.startswith(self.ARM)]
        inarm = np.array([sum(g.weight for g in v.groups if g.group in arm) for v in me.vertices])
        w = sstep(-r[:, 2], -1.0, -0.955) * (inarm < 0.3)
        g = self.top.vertex_groups.new(name="hem")
        for i in np.nonzero(w > 0.01)[0]:
            g.add((int(i),), float(w[i]), "REPLACE")
        md = self.top.modifiers.new("Hem", "SHRINKWRAP")
        md.target = self.pants
        md.wrap_method, md.wrap_mode, md.offset, md.vertex_group = "NEAREST_SURFACEPOINT", "OUTSIDE", 0.012, "hem"
        self.top.modifiers.move(self.top.modifiers.find("Hem"), 1)

    def _vw(self, idx, keys):
        self._region(np.array([[0, 0, 0, 0]]), keys)
        return self._rw[tuple(keys)][idx]

    def _neck_ring(self, dz, r_extra, n=40):
        neck = self.d["bones"]["neck01"]["head"]
        F = np.array(self.d["groups"]["body"])
        from mathutils.bvhtree import BVHTree
        c = self.V[F].mean(1)
        k = (np.abs(c[:, 2] - neck[2]) < 0.14) & (np.abs(c[:, 0]) < 0.14)
        bv = BVHTree.FromPolygons([Vector(v) for v in self.V], [tuple(int(i) for i in f) for f in F[k]])
        out = []
        for j in range(n):
            a = 2 * math.pi * j / n
            d = Vector((math.sin(a), -math.cos(a), 0))
            z = neck[2] + 0.000 + dz + (0.0 - math.cos(a)) * 0.034
            o = Vector((0, neck[1] + 0.012, z))
            h = bv.ray_cast(o + d * 0.3, -d)
            r = (h[0] - o).length if h[0] else 0.07
            out.append(np.array(o + d * (r + r_extra)))
        return np.array(out)

    def _collar(self, mat):
        R = [self._neck_ring(-0.012, 0.0100), self._neck_ring(0.000, 0.0095), self._neck_ring(0.009, 0.0060), self._neck_ring(0.008, 0.0010)]
        n = len(R[0])
        V = np.concatenate(R)
        F = [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(3) for j in range(n)]
        self._mesh("collar", V, F, bone="neck01", mats=[mat], sub=1, attrs={"rest": V})

    def _shirt_collar(self, col):
        R = [self._neck_ring(0.030, 0.004), self._neck_ring(0.028, 0.010), self._neck_ring(-0.004, 0.022)]
        n = len(R[0])
        V = np.concatenate(R)
        F = [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(2) for j in range(n)]
        self._mesh("collar", V, F, bone="neck01", mats=[flat_mat(self.name + "_col", col, 0.8)], sub=1)

    def _pants(self):
        F, c = self._tights()
        ax = np.abs(c[:, 0])
        sel = (c[:, 2] < 0.965) & (c[:, 2] > 0.075) & (ax < 0.33)
        tu, _ = self._arm_t(c)
        sel &= self._region(F, self.ARM) < 0.5
        an, kn, hp = (self.d["bones"][b]["head"] for b in ("foot.L", "lowerleg01.L", "upperleg01.L"))

        def off(P, N):
            o = np.full(len(P), 0.005)
            leg = P[:, 2] < 0.80
            ax_ = np.where(P[:, 2:3] > kn[2], hp + (kn - hp) * ((hp[2] - P[:, 2:3]) / (hp[2] - kn[2])), kn + (an - kn) * ((kn[2] - P[:, 2:3]) / (kn[2] - an[2])))
            r = np.hypot(np.abs(P[:, 0]) - ax_[:, 0], P[:, 1] - ax_[:, 1])
            want = np.interp(P[:, 2], [0.08, 0.25, 0.5, 0.8], [0.074, 0.070, 0.076, 0.092])
            o = np.where(leg, np.maximum(0.006, want - r), o)
            return np.clip(o, 0.004, 0.05)
        m = cloth_mat(f"{self.name}_pants", self.O["pants"], denim=True, folds=0.5)
        self.pants = self._garment("pants", F[sel], off, m, it=5, folds=0.0035, seed=self.seed + 3)

    def _shoes(self):
        up, sole = self.O["shoes"]
        F, c = self._tights()
        sel = c[:, 2] < 0.125
        mu = flat_mat(self.name + "_shoe", up, 0.55, 0.4)
        ms = flat_mat(self.name + "_sole", sole, 0.7, 0.3)

        def off(P, N):
            return 0.007 + 0.004 * sstep(-P[:, 1], 0.05, 0.16)
        self._garment("shoes", F[sel], off, mu, it=3, thickness=0.0, folds=0.0)
        # soles: footprint hull extruded
        from scipy.spatial import ConvexHull
        for s in (-1, 1):
            Q = self.V[np.unique(F[sel])]
            Q = Q[(np.sign(Q[:, 0]) == s) & (Q[:, 2] < 0.05)]
            h = ConvexHull(Q[:, :2])
            R = Q[h.vertices][:, :2]
            # resample to 40 pts and widen
            R = np.concatenate([R, R[:1]])
            d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]
            t = np.linspace(0, d[-1], 41)[:-1]
            R = np.stack([np.interp(t, d, R[:, k]) for k in (0, 1)], 1)
            cen = R.mean(0)
            R = cen + (R - cen) * np.array([1.16, 1.07])
            for _ in range(2):
                R = 0.5 * R + 0.25 * (np.roll(R, 1, 0) + np.roll(R, -1, 0))
            zs = [(-0.022, 0.96), (-0.020, 1.0), (0.004, 1.0), (0.006, 0.97)]
            V = np.concatenate([np.c_[cen + (R - cen) * k, np.full(len(R), z)] for z, k in zs])
            n = len(R)
            FF = [(a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j) for a in range(len(zs) - 1) for j in range(n)]
            FF += [list(range(n))[::-1], list(range((len(zs) - 1) * n, len(zs) * n))]
            ob = self._mesh(f"sole{s}", V, FF, bone="foot.L" if s > 0 else "foot.R", mats=[ms], sub=0)
            # toe part follows the toes
        self.sole = 0.022

    def _mask(self):
        F = np.array(self.d["groups"]["body"])
        V = self.V
        h0, h1, eL, eR = self._head()
        c = V[F].mean(1)
        neck = self.d["bones"]["neck01"]["head"]
        k = (c[:, 2] > neck[2] + 0.0) & (np.abs(c[:, 0]) < 0.13)
        eye = (np.abs(c[:, 2] - eL[2] - 0.002) < 0.017) & (np.abs(c[:, 0]) < 0.056) & (c[:, 1] < h0[1] - 0.03)
        # drop interior mouth/nostril faces by keeping only outward faces
        N = vert_normals(V, F)
        F = F[k & ~eye]
        idx = np.unique(F)
        mp = -np.ones(len(V), int)
        mp[idx] = np.arange(len(idx))
        FF = mp[F]
        Q = smooth(V[idx], FF, 10, 0.5)
        d = ((Q - V[idx]) * N[idx]).sum(1)
        Q = Q + N[idx] * (np.maximum(0, -d) + 0.0035)[:, None]
        self._mesh("mask", Q, FF, idx, [cloth_mat(self.name + "_mask", self.O["mask"], folds=0.15)], attrs={"rest": V[idx]})

    def _hood(self):
        h0, h1, eL, eR = self._head()
        c = np.array([0, h0[1] + 0.02, eL[2] + 0.01])
        n, k = 32, 14
        V, F = [], []
        for a in range(k + 1):
            th = math.radians(52 + (180 - 52) * a / k)
            for j in range(n):
                ph = 2 * math.pi * j / n
                r = np.array([0.118, 0.135, 0.150])
                p = np.array([math.sin(th) * math.cos(ph) * r[0], -math.cos(th) * r[1], math.sin(th) * math.sin(ph) * r[2]])
                if p[2] < -0.05:
                    p[0] *= 1 + (-0.05 - p[2]) * 2.2
                    p[1] += (-0.05 - p[2]) * 0.2
                V.append(c + p)
        for a in range(k):
            for j in range(n):
                F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
        V = np.array(V)
        ob = self._mesh("hood", V, F, bone="head", mats=[cloth_mat(self.name + "_hood", self.O["hood"], folds=0.4)], attrs={"rest": V})
        so = ob.modifiers.new("Solid", "SOLIDIFY")
        so.thickness = 0.008

    def _hat(self, kind):
        h0, h1, eL, eR = self._head()
        ez = eL[2]
        c = np.array([0, h0[1] + 0.006, ez])

        def rev(prof, sx=1.0, sy=1.12, n=40):
            V, F = [], []
            for r, z in prof:
                for j in range(n):
                    a = 2 * math.pi * j / n
                    V.append(c + np.array([r * sx * math.sin(a), -r * sy * math.cos(a), z]))
            for a in range(len(prof) - 1):
                for j in range(n):
                    F.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j))
            F.append(list(range((len(prof) - 1) * n, len(prof) * n)))
            return np.array(V), F

        def visor(r, w, z, tilt, n=24, span=70, sy=1.12):
            V, F = [], []
            for j in range(n + 1):
                a = math.radians(-span + 2 * span * j / n)
                e = math.cos(a * 90 / span) ** 0.8
                for k in range(3):
                    rr = r + w * e * k / 2
                    V.append(c + np.array([rr * math.sin(a), -rr * sy * math.cos(a), z - tilt * w * e * k / 2]))
            for j in range(n):
                for k in range(2):
                    F.append((j * 3 + k, j * 3 + k + 1, j * 3 + k + 4, j * 3 + k + 3))
            return np.array(V), F
        if kind == "police":
            navy, blk = flat_mat("PolHat", (0.07, 0.09, 0.20), 0.8), flat_mat("PolBlk", (0.02, 0.02, 0.02), 0.25, 0.6, coat=0.6)
            V, F = rev([(0.088, 0.055), (0.090, 0.085), (0.112, 0.112), (0.124, 0.122), (0.118, 0.134), (0.06, 0.140), (0.01, 0.140)])
            self._mesh("hat", V, F, bone="head", mats=[navy])
            V, F = rev([(0.0895, 0.054), (0.0925, 0.056), (0.0935, 0.082), (0.0905, 0.084)])
            self._mesh("hatband", V, F[:-1], bone="head", mats=[blk])
            V, F = visor(0.088, 0.055, 0.058, 0.65)
            o = self._mesh("visor", V, F, bone="head", mats=[blk])
            so = o.modifiers.new("S", "SOLIDIFY")
            so.thickness = 0.004
            g = flat_mat("Badge", (0.95, 0.75, 0.30), 0.25, 0.5, metal=1.0)
            V, F = [], []
            for j in range(10):
                a, r = math.pi * j / 5, 0.016 if j % 2 == 0 else 0.008
                V.append(c + np.array([r * math.sin(a), -0.113 * 1.12 - 0.004, 0.103 + r * math.cos(a)]))
            V.append(c + np.array([0, -0.113 * 1.12 - 0.010, 0.103]))
            F = [(j, (j + 1) % 10, 10) for j in range(10)]
            self._mesh("badge", V, F, bone="head", mats=[g], sub=0, smooth_=False)
        elif kind == "helmet":
            y = flat_mat("Helmet", (0.98, 0.78, 0.05), 0.35, 0.5, coat=0.4)
            V, F = rev([(0.105, 0.060), (0.103, 0.075), (0.098, 0.105), (0.080, 0.135), (0.045, 0.154), (0.01, 0.158)])
            self._mesh("hat", V, F, bone="head", mats=[y])
            V, F = visor(0.100, 0.045, 0.062, 0.25, span=180)
            o = self._mesh("visor", V, F, bone="head", mats=[y])
            so = o.modifiers.new("S", "SOLIDIFY")
            so.thickness = 0.004
        elif kind in ("cap", "flatcap"):
            col = self.O.get("hatcol", (0.16, 0.42, 0.18) if kind == "cap" else (0.35, 0.31, 0.26))
            m = cloth_mat(self.name + "_cap", col, folds=0.15)
            V, F = rev([(0.092, 0.050), (0.095, 0.070), (0.090, 0.100), (0.070, 0.124), (0.035, 0.136), (0.008, 0.138)] if kind == "cap" else
                       [(0.092, 0.050), (0.105, 0.066), (0.108, 0.080), (0.080, 0.098), (0.04, 0.106), (0.008, 0.107)])
            if kind == "flatcap":
                V[:, 2] += (V[:, 1] - c[1]) * 0.18
            self._mesh("hat", V, F, bone="head", mats=[m], attrs={"rest": V})
            V, F = visor(0.090, 0.065 if kind == "cap" else 0.038, 0.052 if kind == "cap" else 0.040, 0.35)
            o = self._mesh("visor", V, F, bone="head", mats=[m], attrs={"rest": V})
            so = o.modifiers.new("S", "SOLIDIFY")
            so.thickness = 0.004

    def _glasses(self, thick=0.0016):
        big = thick > 0.002
        rx, rz = (0.0265, 0.0240) if big else (0.024, 0.019)
        h0, h1, eL, eR = self._head()
        fr = flat_mat(self.name + "_glass", (0.05, 0.04, 0.04), 0.3, 0.5)
        y = min(self.V[np.unique(np.array(self.d["groups"]["helper-l-eye"]))][:, 1]) - (0.019 if big else 0.016)
        V, F = [], []

        def tube(pts, r, closed=False, m=6):
            base_ = len(V)
            n = len(pts)
            for i, p in enumerate(pts):
                q = pts[(i + 1) % n] if (closed or i < n - 1) else pts[i]
                o = pts[i - 1] if (closed or i > 0) else pts[i]
                t = np.array(q) - np.array(o)
                t = t / np.linalg.norm(t)
                a = np.cross(t, [0, 1, 0.01])
                a /= np.linalg.norm(a)
                b = np.cross(t, a)
                for k in range(m):
                    an = 2 * math.pi * k / m
                    V.append(np.array(p) + r * (math.cos(an) * a + math.sin(an) * b))
            for i in range(n if closed else n - 1):
                for k in range(m):
                    F.append((base_ + i * m + k, base_ + i * m + (k + 1) % m, base_ + ((i + 1) % n) * m + (k + 1) % m, base_ + ((i + 1) % n) * m + k))
        for s in (-1, 1):
            cx = eL[0] * s
            tube([(cx + rx * math.cos(a), y, eL[2] - 0.002 + rz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], thick, True, 10)
            tube([(s * (eL[0] + rx), y, eL[2] + 0.004), (s * 0.074, y + 0.02, eL[2] + 0.004), (s * 0.080, h0[1] + 0.0, eL[2] + 0.002)], thick * (0.8 if big else 1))
        g = max(0.004, eL[0] - rx)
        tube([(-g, y, eL[2] + 0.004), (0, y - 0.002, eL[2] + 0.008), (g, y, eL[2] + 0.004)], thick)
        self._mesh("glasses", np.array(V), F, bone="head", mats=[fr], sub=0)
        if big:                                                          # lenses: clear, with a faint reflection
            m = bpy.data.materials.new(self.name + "_lens")
            m.use_nodes = True
            nt = m.node_tree
            nt.nodes.clear()
            o, mx, tr, gl = (nt.nodes.new("ShaderNode" + k) for k in ("OutputMaterial", "MixShader", "BsdfTransparent", "BsdfGlossy"))
            gl.inputs["Roughness"].default_value = 0.05
            mx.inputs[0].default_value = 0.07
            nt.links.new(tr.outputs[0], mx.inputs[1])
            nt.links.new(gl.outputs[0], mx.inputs[2])
            nt.links.new(mx.outputs[0], o.inputs[0])
            V, F = [], []
            for s in (-1, 1):
                b0 = len(V)
                V.append(np.array([eL[0] * s, y - 0.002, eL[2] - 0.002]))
                for a in np.linspace(0, 2 * math.pi, 32, endpoint=False):
                    V.append(np.array([eL[0] * s + rx * math.cos(a), y, eL[2] - 0.002 + rz * math.sin(a)]))
                F += [(b0, b0 + 1 + q, b0 + 1 + (q + 1) % 32) for q in range(32)]
            self._mesh("lens", np.array(V), F, bone="head", mats=[m], sub=0)

    # -------------------------------------------------------------- pose helpers
    def curl(self, k, side="LR", thumb=None, frame=None):
        """k = 0 open hand .. 1 fist"""
        for s in side:
            for f in range(2, 6):
                for j, deg in ((1, 62), (2, 78), (3, 55)):
                    pb = self.ob.pose.bones[f"finger{f}-{j}.{s}"]
                    self._axis_rot(pb, self._curl_axis(f, s), deg * k * (1 + 0.05 * (f - 3)))
                    if frame:
                        pb.keyframe_insert("rotation_quaternion", frame=frame)
            t = k * 0.7 if thumb is None else thumb
            for j, deg in ((1, 15), (2, 35), (3, 45)):
                pb = self.ob.pose.bones[f"finger1-{j}.{s}"]
                self._axis_rot(pb, self._curl_axis(1, s), deg * t)
                if frame:
                    pb.keyframe_insert("rotation_quaternion", frame=frame)

    def _curl_axis(self, f, s):
        b = self.d["bones"]
        a = b[f"finger{f}-1.{s}"]["head"]
        d = b[f"finger{f}-3.{s}"]["tail"] - a
        if f == 1:
            # thumb folds towards the palm centre
            pc = (b[f"finger3-1.{s}"]["head"] + b[f"wrist.{s}"]["head"]) / 2
            ax = np.cross(d, pc - a)
        else:
            across = b[f"finger5-1.{s}"]["head"] - b[f"finger2-1.{s}"]["head"]
            pn = np.cross(across, d) * (1 if s == "L" else -1)   # palm normal
            pn /= np.linalg.norm(pn)
            ax = np.cross(d, -pn if pn[2] > 0 else pn)
        return ax / np.linalg.norm(ax)

    def _axis_rot(self, pb, axis_world, deg):
        ax = self.rest[pb.name].T @ axis_world
        pb.rotation_quaternion = Quaternion(Vector(ax), math.radians(deg))

    # -------------------------------------------------------------- mocap
    def mocap(self, clip, f0=1, f1=100, start=0.0, speed=1.0, loop=None, yaw=0.0, at=(0, 0), mirror=False, inplace=False,
              smooth_s=0.03, fps=None, step=1, ground=0.12, ref="first", face=None, z=0.0, ik=None, look=None, lean=0.0):
        """retarget clip seconds start.. onto frames f0..f1. at = ground position of the hips on f0 (ref='first')
        or of the average (ref='mean'); yaw rotates the whole clip about the vertical through `at`;
        face = facing angle in degrees on f0 (0 = -Y, 90 = +X) instead of a relative yaw. z = floor height.
        ik = {"R": fn(frame) -> (wrist target (world), weight[, finger direction, palm normal[, elbow direction]])}: hands reach for things.
        look = fn(frame) -> (world point, weight): the head turns towards it."""
        fps = fps or FPS
        base_loc = np.array([at[0], at[1], z + getattr(self, "sole", 0) * self.scale])
        D = bvh.load(clip)
        J = {n: i for i, n in enumerate(D["names"])}
        R, pos, dt = D["R"], D["pos"], D["dt"]
        T0 = bvh.fk(D, 0)
        nf = len(R)
        n = f1 - f0 + 1
        ts = start + np.arange(0, n, step) / fps * speed
        if loop:
            ts = start + np.mod(ts - start, loop)
        fr = np.clip(1 + ts / dt, 1, nf - 1)
        # smoothing window
        w = max(0, int(round(smooth_s / dt)))
        rest = self.rest
        bones = self.d["bones"]
        # hips height ratio
        ratio = (bones["upperleg01.L"]["head"][2] - bones["foot.L"]["head"][2]) / (T0[J["LeftUpLeg"]][2] - T0[J["LeftFoot"]][2])
        C = {}

        def jp(n_):
            return T0[J[n_]]
        for s, S in (("L", "Left"), ("R", "Right")):
            fb = np.mean([bones[f"finger{k}-1.{s}"]["head"] for k in (2, 3, 4, 5)], 0)
            C[f"upperarm.{s}"] = _align(bones[f"lowerarm01.{s}"]["head"] - bones[f"upperarm01.{s}"]["head"], jp(S + "ForeArm") - jp(S + "Arm"))
            C[f"lowerarm.{s}"] = _align(bones[f"wrist.{s}"]["head"] - bones[f"lowerarm01.{s}"]["head"], jp(S + "Hand") - jp(S + "ForeArm"))
            C[f"wrist.{s}"] = _align(fb - bones[f"wrist.{s}"]["head"], jp(S + "Hand") - jp(S + "ForeArm"))
            C[f"upperleg.{s}"] = _align(bones[f"lowerleg01.{s}"]["head"] - bones[f"upperleg01.{s}"]["head"], jp(S + "Leg") - jp(S + "UpLeg"))
            C[f"lowerleg.{s}"] = _align(bones[f"foot.{s}"]["head"] - bones[f"lowerleg01.{s}"]["head"], jp(S + "Foot") - jp(S + "Leg"))
        I = np.eye(3)

        def corr(b):
            for k, m in C.items():
                if b.split(".")[0].rstrip("0123456789") == k.split(".")[0] and b.endswith(k[-2:]):
                    return m
            return I
        cor = {b: corr(b) for b in MAP}
        R0inv = np.transpose(R[0], (0, 2, 1))
        # facing of the hips on the first used frame
        i0 = int(round(fr[0]))

        def facing(i):
            v = (R[i, 0] @ R0inv[0]) @ np.array([0, -1, 0])
            return math.atan2(v[0], -v[1])
        yw = math.radians(yaw)
        if face is not None:
            yw = math.radians(face) - np.mean([facing(int(round(x))) for x in fr[:6]])
        # rotation about +Z that adds angle to atan2(x,-y): that's a counter-clockwise turn seen from above
        cz, sz = math.cos(yw), math.sin(yw)
        Y = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1.0]])
        names = list(MAP)
        order = [b for b in bones if b in MAP]  # parents first in file order
        order.sort(key=lambda b: self._depth(b))
        P = []
        arr = []
        for k, x in enumerate(fr):
            a = int(math.floor(x))
            b_ = min(nf - 1, a + 1)
            u = x - a
            Rk = {}
            need = {j for v in MAP.values() for j in v if isinstance(j, str)}
            for j in need:
                q = Matrix(R[a, J[j]].tolist()).to_quaternion().slerp(Matrix(R[b_, J[j]].tolist()).to_quaternion(), u)
                if w:
                    for o in (w // 2, w):
                        for g in (max(1, a - o), min(nf - 1, a + o)):
                            q2 = Matrix(R[g, J[j]].tolist()).to_quaternion()
                            if q2.dot(q) < 0:
                                q2.negate()
                            q = Quaternion([q[m] + 0.35 * q2[m] for m in range(4)]).normalized()
                Rk[j] = np.array(q.to_matrix()) @ R0inv[J[j]]
            lo, hi = max(1, a - w), min(nf, b_ + w + 1)
            p = pos[a] * (1 - u) + pos[b_] * u if not w else pos[lo:hi].mean(0)
            arr.append(Rk)
            P.append(p)
        P = np.array(P)
        if mirror:
            raise NotImplementedError
        base_xy = P[0, :2] if ref == "first" else P[:, :2].mean(0)
        hip0 = T0[0]
        root_rest = bones["root"]["head"]
        pbs = self.ob.pose.bones
        hiprel = (bones["upperleg01.L"]["head"] + bones["upperleg01.R"]["head"]) / 2
        srel = (T0[J["LeftUpLeg"]] + T0[J["RightUpLeg"]]) / 2 - T0[0]
        ank = bones["foot.L"]["head"][2]
        sole_pts = {}
        for s_ in ("L", "R"):
            h = bones[f"foot.{s_}"]["head"]
            d_ = bones[f"foot.{s_}"]["tail"] - h
            d_ = np.array([d_[0], d_[1], 0]) / np.hypot(d_[0], d_[1])
            sole_pts[s_] = [np.array([h[0], h[1], 0]) - d_ * 0.05, np.array([h[0], h[1], 0]) + d_ * 0.13, np.array([h[0], h[1], 0]) + d_ * 0.19]
        RW, low, HC = [], [], []
        for k in range(len(fr)):
            Rk = arr[k]
            Rw = {}
            for b in order:
                src = MAP[b]
                m = Rk[src[0]] if len(src) == 1 else _slerp(Rk[src[0]], Rk[src[1]], src[2])
                Rw[b] = Y @ m @ cor[b]
            RW.append(Rw)
            zz = []
            for s_ in ("L", "R"):
                q = root_rest * 0
                hipj, knee, ankle = (bones[x + s_]["head"] for x in ("upperleg01.", "lowerleg01.", "foot."))
                q = Rw["root"] @ (hipj - root_rest)
                q = q + Rw["upperleg01." + s_] @ (knee - hipj) + Rw["lowerleg01." + s_] @ (ankle - knee)
                zz += [(q + Rw["foot." + s_] @ (g - ankle))[2] for g in sole_pts[s_]]
            low.append(min(zz))
        low = np.array(low)
        if ground:
            g = max(1, int(round(ground * fps / step)))
            pad = np.pad(low, g, mode="edge")
            ker = np.hanning(2 * g + 3)[1:-1]
            low_s = np.convolve(pad, ker / ker.sum(), "valid")
        # dense keys are written at once (much quicker than keyframe_insert) when these curves hold no keys yet
        quick, QK, LK = step == 1 and len(fr) > 2, {b: [] for b in order}, []
        if quick:
            want = {f'pose.bones["{b}"].rotation_quaternion' for b in order} | {'pose.bones["root"].location'}
            quick = not any(c.data_path in want and len(c.keyframe_points) for c in _kit_fcurves(self.ob))
        for k in range(len(fr)):
            f = f0 + k * step
            Rk = arr[k]
            Rw = RW[k]
            pc = P[k] + (Rk["Hips"]) @ srel
            xy = pc[:2] - (P[0] + arr[0]["Hips"] @ srel)[:2] if ref == "first" else pc[:2] - base_xy
            if inplace:
                xy = xy * 0
            zh = (pc[2] - T0[J["LeftFoot"]][2]) * ratio + ank
            tgt = np.array([*(Y[:2, :2] @ xy * ratio), zh])
            # root bone translation: hip centre after root rotation must land on tgt
            now = root_rest + Rw["root"] @ (hiprel - root_rest)
            tr = tgt - now
            if ground:
                tr[2] = -low_s[k] - root_rest[2]
            if ik or look:
                self._reach(Rw, tr, base_loc, f, ik or {}, look)
            for b in order:
                p = bones[b]["parent"]
                while p and p not in Rw:
                    p = bones[p]["parent"]
                Rp = Rw[p] if p else I
                L = rest[b].T @ (Rp.T @ Rw[b]) @ rest[b]
                pb = pbs[b]
                q = Matrix(L.tolist()).to_quaternion()
                if quick:
                    if k and QK[b][-1].dot(q) < 0:
                        q.negate()
                    QK[b].append(q)
                    continue
                if k and pb.rotation_quaternion.dot(q) < 0:
                    q.negate()
                pb.rotation_quaternion = q
                pb.keyframe_insert("rotation_quaternion", frame=f)
            loc = rest["root"].T @ tr
            if quick:
                LK.append(tuple(loc))
                continue
            pbs["root"].location = Vector(loc)
            pbs["root"].keyframe_insert("location", frame=f)
        if quick:
            VAL = {}
            for b in order:
                pbs[b].rotation_quaternion = QK[b][0]
                pbs[b].keyframe_insert("rotation_quaternion", frame=f0)
                VAL[f'pose.bones["{b}"].rotation_quaternion'] = np.array([tuple(q) for q in QK[b]])
            pbs["root"].location = LK[0]
            pbs["root"].keyframe_insert("location", frame=f0)
            VAL['pose.bones["root"].location'] = np.array(LK)
            fx = np.arange(f0, f0 + len(fr))
            for c in _kit_fcurves(self.ob):
                v = VAL.get(c.data_path)
                if v is None:
                    continue
                kp = c.keyframe_points
                kp.add(len(fx) - len(kp))
                co = np.empty(2 * len(fx), np.float32)
                co[::2], co[1::2] = fx, v[:, c.array_index]
                kp.foreach_set("co", co)
                kp.foreach_set("interpolation", np.ones(len(fx), np.int32))
                c.update()
        self.ob.location = tuple(base_loc)
        return self

    # -------------------------------------------------------------- hands and head on targets
    def _chain(self, b):
        out = []
        while b:
            out.append(b)
            b = self.d["bones"][b]["parent"]
        return out[::-1]

    def _fkpos(self, Rw, tr, bone):
        """object-space head position of `bone` for world rotations Rw"""
        B = self.d["bones"]
        ch = self._chain(bone)
        Rp = Rw.get(ch[0], np.eye(3))
        pos = B[ch[0]]["head"] + tr
        for a, b in zip(ch, ch[1:]):
            pos = pos + Rp @ (B[b]["head"] - B[a]["head"])
            Rp = Rw.get(b, Rp)
        return pos

    def hand_frame(self, s):
        """rest-pose hand axes: finger direction and palm normal"""
        B = self.d["bones"]
        w = B[f"wrist.{s}"]["head"]
        fb = np.mean([B[f"finger{k}-1.{s}"]["head"] for k in (2, 3, 4, 5)], 0)
        f = (fb - w) / np.linalg.norm(fb - w)
        ac = B[f"finger5-1.{s}"]["head"] - B[f"finger2-1.{s}"]["head"]
        n = np.cross(ac, f)
        n /= np.linalg.norm(n)
        # the palm looks towards the side the fingers curl to: down / inwards in the rest pose
        tip = np.mean([B[f"finger{k}-3.{s}"]["tail"] for k in (2, 3, 4, 5)], 0)
        side = np.array([-1.0 if s == "L" else 1.0, 0, 0]) * 0.6 + np.array([0, 0, -0.8])
        if n @ side < 0:
            n = -n
        return f, n, w, tip

    def _reach(self, Rw, tr, base, f, ik, look):
        B = self.d["bones"]
        for s, fn in ik.items():
            v = fn(f)
            if v is None or v[1] <= 0:
                continue
            tw, w = v[0], float(min(1, v[1]))
            if isinstance(tw[0], str):                # ("head", offset): the hand stays with that bone (a phone at the ear)
                tw = base + self.scale * self._fkpos(Rw, tr, tw[0]) + np.array(tw[1], float)
            tw = np.array(tw, float)
            t = (tw - base) / self.scale
            sh = self._fkpos(Rw, tr, f"upperarm01.{s}")
            e0 = self._fkpos(Rw, tr, f"lowerarm01.{s}")
            w0 = self._fkpos(Rw, tr, f"wrist.{s}")
            t = w0 + (t - w0) * w
            a, b = np.linalg.norm(e0 - sh), np.linalg.norm(w0 - e0)
            d = np.clip(np.linalg.norm(t - sh), abs(a - b) + 0.02, a + b - 0.004)
            u = (t - sh) / max(1e-6, np.linalg.norm(t - sh))
            out = Rw["root"] @ np.array([1.0 if s == "L" else -1.0, 0.35, 0])
            pole = (e0 - sh) / a * (1 - w * 0.75) + (np.array([0, 0, -1.0]) + 0.55 * out) * w * 0.75
            if len(v) > 4 and v[4] is not None:      # explicit elbow direction
                pole = np.array(v[4], float)
            pole = pole - u * (pole @ u)
            if np.linalg.norm(pole) < 1e-3:
                pole = np.array([0, 0, -1.0]) - u * -u[2]
            pole /= np.linalg.norm(pole)
            ca = np.clip((a * a + d * d - b * b) / (2 * a * d), -1, 1)
            e = sh + u * a * ca + pole * a * math.sqrt(1 - ca * ca)
            tt = sh + u * d
            Du, Dl = _align(e0 - sh, e - sh), _align(w0 - e0, tt - e)
            for q in ("upperarm01.", "upperarm02."):
                Rw[q + s] = Du @ Rw[q + s]
            for q in ("lowerarm01.", "lowerarm02.", "wrist."):
                Rw[q + s] = Dl @ Rw[q + s]
            if len(v) > 2 and v[2] is not None:
                fr, nr, _w, _t = self.hand_frame(s)
                fd, pn = np.array(v[2], float), np.array(v[3], float)
                fd /= np.linalg.norm(fd)
                pn = pn - fd * (pn @ fd)
                pn /= np.linalg.norm(pn)
                Rt = np.stack([fd, pn, np.cross(fd, pn)], 1) @ np.stack([fr, nr, np.cross(fr, nr)], 1).T
                old = Rw["wrist." + s]
                new = _slerp(old, Rt, w)
                Rw["wrist." + s] = new
                # half of the forearm twist goes into the lower half of the forearm
                ax = (tt - e) / np.linalg.norm(tt - e)
                q = Matrix((new @ old.T).tolist()).to_quaternion()
                tw_ = 2 * math.atan2(float(np.dot(ax, (q.x, q.y, q.z))), q.w)
                tw_ = (tw_ + math.pi) % (2 * math.pi) - math.pi
                Rw["lowerarm02." + s] = np.array(Quaternion(Vector(ax), tw_ * 0.6).to_matrix()) @ Rw["lowerarm02." + s]
        if look:
            v = look(f)
            if v is not None and v[1] > 0:
                hp = self._fkpos(Rw, tr, "head") + np.array([0, 0, 0.08])
                d = (np.array(v[0], float) - base) / self.scale - hp
                h = Rw["head"] @ np.array([0, -1.0, 0])
                q = Vector(h).rotation_difference(Vector(d / np.linalg.norm(d)))
                ang = min(q.angle, math.radians(58)) * v[1]
                for b, k in (("neck01", 0.2), ("neck02", 0.4), ("neck03", 0.6), ("head", 1.0)):
                    if b in Rw and ang > 1e-4:
                        Rw[b] = np.array(Quaternion(q.axis, ang * k).to_matrix()) @ Rw[b]

    def grip(self, obj, side="R", loc=(0.035, 0.09, 0.0), rot=(0, 0, 0)):
        """put an object into the hand. Axes in the hand: x out of the palm, y along the fingers, z = x cross y;
        loc is measured from the wrist"""
        f, n, w, _t = self.hand_frame(side)
        G = np.eye(4)
        z = np.cross(n, f)
        G[:3, 0], G[:3, 1], G[:3, 2] = n, f, z
        G[:3, 3] = w + n * loc[0] + f * loc[1] + z * loc[2]
        bone = self.ob.data.bones[f"wrist.{side}"]
        sc = obj.scale.copy()
        obj.parent, obj.parent_type, obj.parent_bone = self.ob, "BONE", bone.name
        obj.matrix_parent_inverse = (bone.matrix_local @ Matrix.Translation((0, bone.length, 0))).inverted()
        M = Matrix(G.tolist()) @ (Quaternion((0, 0, 1), math.radians(rot[2])) @ Quaternion((0, 1, 0), math.radians(rot[1])) @ Quaternion((1, 0, 0), math.radians(rot[0]))).to_matrix().to_4x4()
        obj.matrix_basis = M @ Matrix.Diagonal((*sc, 1))
        return obj

    def _depth(self, b):
        n = 0
        while self.d["bones"][b]["parent"]:
            b = self.d["bones"][b]["parent"]
            n += 1
        return n

    def move(self, x, y, z=None, yaw=None):
        self.ob.location.x, self.ob.location.y = x, y
        if z is not None:
            self.ob.location.z = z + getattr(self, "sole", 0) * self.scale
        if yaw is not None:
            self.ob.rotation_euler.z = math.radians(yaw)
        return self

    def bone_world(self, bone, tail=False):
        pb = self.ob.pose.bones[bone]
        return self.ob.matrix_world @ (pb.tail if tail else pb.head)

    def attach(self, obj, bone, loc=(0, 0, 0), rot=(0, 0, 0)):
        """rigidly attach an object to a bone (world offset given in the bone's rest frame)"""
        obj.parent = self.ob
        obj.parent_type = "BONE"
        obj.parent_bone = bone
        obj.location = loc
        obj.rotation_euler = tuple(math.radians(a) for a in rot)
        return obj

    def look_at(self, target_deg, f0, f1, hold=None):
        """add an extra head turn (degrees, + = to its left) between f0 and f1"""
        raise NotImplementedError


def set_interp(ob, mode="LINEAR"):
    """linear keys: the mocap is sampled every frame"""
    ad = ob.animation_data
    if not ad or not ad.action:
        return
    act = ad.action
    fcs = []
    if hasattr(act, "fcurves"):
        fcs = list(act.fcurves)
    else:
        for la in act.layers:
            for st in la.strips:
                for cb in st.channelbags:
                    fcs += list(cb.fcurves)
    for fc in fcs:
        for k in fc.keyframe_points:
            k.interpolation = mode
