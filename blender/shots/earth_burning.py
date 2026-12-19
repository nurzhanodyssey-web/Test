"""Procedural Earth on black: left half healthy, right half scorched and burning.
Used for the cover ($100T panel) and the finale shots."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import lib  # noqa: E402
import bpy  # noqa: E402

W, H = int(os.environ.get("W", 1080)), int(os.environ.get("H", 1080))
BURN = float(os.environ.get("BURN", 1.0))  # 0 = healthy planet, 1 = burning half
OUT = os.environ.get("OUT", os.path.join(lib.ROOT, "renders", "earth_burning.png"))

lib.reset("black", res=(W, H), samples=int(os.environ.get("SAMPLES", 64)))
sc = bpy.context.scene

bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1)
earth = bpy.context.object
bpy.ops.object.shade_smooth()
earth.rotation_euler = (math.radians(15), 0, math.radians(-30))

m = bpy.data.materials.new("Earth")
m.use_nodes = True
nt = m.node_tree
N, L = nt.nodes, nt.links
bsdf = N["Principled BSDF"]
tc = N.new("ShaderNodeTexCoord")
# continents
land = N.new("ShaderNodeTexNoise")
land.inputs["Scale"].default_value = 1.6
land.inputs["Detail"].default_value = 12
land.inputs["Roughness"].default_value = 0.62
L.new(tc.outputs["Object"], land.inputs["Vector"])
ramp = N.new("ShaderNodeValToRGB")
el = ramp.color_ramp.elements
el[0].position, el[0].color = 0.485, (0.008, 0.045, 0.22, 1)      # deep ocean
el[1].position, el[1].color = 0.50, (0.05, 0.22, 0.05, 1)       # coast green
e = el.new(0.58); e.color = (0.18, 0.15, 0.06, 1)                # dry land
e = el.new(0.66); e.color = (0.30, 0.26, 0.18, 1)                # mountains
L.new(land.outputs["Fac"], ramp.inputs["Fac"])
# shallow water tint
shallow = N.new("ShaderNodeValToRGB")
shallow.color_ramp.elements[0].position = 0.45
shallow.color_ramp.elements[0].color = (0, 0, 0, 1)
shallow.color_ramp.elements[1].position = 0.52
shallow.color_ramp.elements[1].color = (1, 1, 1, 1)
L.new(land.outputs["Fac"], shallow.inputs["Fac"])
# clouds
cl = N.new("ShaderNodeTexNoise")
cl.inputs["Scale"].default_value = 4.5
cl.inputs["Detail"].default_value = 8
cl.inputs["Distortion"].default_value = 0.8
L.new(tc.outputs["Object"], cl.inputs["Vector"])
clr = N.new("ShaderNodeValToRGB")
clr.color_ramp.elements[0].position = 0.55
clr.color_ramp.elements[0].color = (0, 0, 0, 1)
clr.color_ramp.elements[1].position = 0.75
clr.color_ramp.elements[1].color = (1, 1, 1, 1)
L.new(cl.outputs["Fac"], clr.inputs["Fac"])
mixc = N.new("ShaderNodeMix")
mixc.data_type = "RGBA"
L.new(clr.outputs["Color"], mixc.inputs["Factor"])
L.new(ramp.outputs["Color"], mixc.inputs["A"])
mixc.inputs["B"].default_value = (0.9, 0.92, 0.95, 1)

# burn mask: right side of the planet in camera view (+X world)
geo = N.new("ShaderNodeNewGeometry")
sep = N.new("ShaderNodeSeparateXYZ")
L.new(geo.outputs["Position"], sep.inputs[0])
bn = N.new("ShaderNodeTexNoise")
bn.inputs["Scale"].default_value = 3.0
bn.inputs["Detail"].default_value = 10
L.new(tc.outputs["Object"], bn.inputs["Vector"])
add = N.new("ShaderNodeMath"); add.operation = "ADD"
L.new(sep.outputs["X"], add.inputs[0])
mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
L.new(bn.outputs["Fac"], mul.inputs[0]); mul.inputs[1].default_value = 0.9
L.new(mul.outputs[0], add.inputs[1])
mask = N.new("ShaderNodeMapRange")
mask.inputs["From Min"].default_value = 0.35 + (1 - BURN) * 2.0
mask.inputs["From Max"].default_value = 0.65 + (1 - BURN) * 2.0
L.new(add.outputs[0], mask.inputs["Value"])

scorch = N.new("ShaderNodeMix"); scorch.data_type = "RGBA"
L.new(mask.outputs["Result"], scorch.inputs["Factor"])
L.new(mixc.outputs["Result"], scorch.inputs["A"])
scorch.inputs["B"].default_value = (0.03, 0.012, 0.006, 1)  # charred
L.new(scorch.outputs["Result"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.6

# fire: thin glowing veins (voronoi edges) only inside the burn mask
vor = N.new("ShaderNodeTexVoronoi")
vor.feature = "DISTANCE_TO_EDGE"
vor.inputs["Scale"].default_value = 16
warp = N.new("ShaderNodeVectorMath"); warp.operation = "ADD"
L.new(tc.outputs["Object"], warp.inputs[0]); L.new(bn.outputs["Color"], warp.inputs[1])
L.new(warp.outputs[0], vor.inputs["Vector"])
veins = N.new("ShaderNodeMapRange")
veins.inputs["From Min"].default_value = 0.0
veins.inputs["From Max"].default_value = 0.03
veins.inputs["To Min"].default_value = 1.0
veins.inputs["To Max"].default_value = 0.0
L.new(vor.outputs["Distance"], veins.inputs["Value"])
glow = N.new("ShaderNodeMath"); glow.operation = "MULTIPLY"
L.new(veins.outputs["Result"], glow.inputs[0]); L.new(mask.outputs["Result"], glow.inputs[1])
glow2 = N.new("ShaderNodeMath"); glow2.operation = "MULTIPLY"
L.new(glow.outputs[0], glow2.inputs[0]); glow2.inputs[1].default_value = 6.0
fire_col = N.new("ShaderNodeValToRGB")
fire_col.color_ramp.elements[0].color = (1.0, 0.12, 0.0, 1)
fire_col.color_ramp.elements[1].color = (1.0, 0.65, 0.1, 1)
L.new(bn.outputs["Fac"], fire_col.inputs["Fac"])
L.new(fire_col.outputs["Color"], bsdf.inputs["Emission Color"])
L.new(glow2.outputs[0], bsdf.inputs["Emission Strength"])
# water specular only on healthy oceans
inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"
inv.inputs[0].default_value = 1.0
L.new(shallow.outputs["Color"], inv.inputs[1])
earth.data.materials.append(m)

# atmosphere shell: blue rim, orange on the burning side
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.035)
atm = bpy.context.object
bpy.ops.object.shade_smooth()
am = bpy.data.materials.new("Atmo")
am.use_nodes = True
an = am.node_tree.nodes
an.clear()
out = an.new("ShaderNodeOutputMaterial")
lw = an.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.25
em = an.new("ShaderNodeEmission")
tr = an.new("ShaderNodeBsdfTransparent")
mx = an.new("ShaderNodeMixShader")
g2 = an.new("ShaderNodeNewGeometry")
s2 = an.new("ShaderNodeSeparateXYZ")
mr = an.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = -0.2 + (1 - BURN) * 2
mr.inputs["From Max"].default_value = 0.5 + (1 - BURN) * 2
col = an.new("ShaderNodeMix"); col.data_type = "RGBA"
col.inputs["A"].default_value = (0.25, 0.55, 1.0, 1)
col.inputs["B"].default_value = (1.0, 0.35, 0.05, 1)
al = am.node_tree.links
al.new(g2.outputs["Position"], s2.inputs[0])
al.new(s2.outputs["X"], mr.inputs["Value"])
al.new(mr.outputs["Result"], col.inputs["Factor"])
al.new(col.outputs["Result"], em.inputs["Color"])
em.inputs["Strength"].default_value = 2.0
pw = an.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 4.0
al.new(lw.outputs["Facing"], pw.inputs[0]); al.new(pw.outputs[0], mx.inputs[0])
al.new(tr.outputs[0], mx.inputs[1])
al.new(em.outputs[0], mx.inputs[2])
al.new(mx.outputs[0], out.inputs[0])
am.blend_method = "BLEND" if hasattr(am, "blend_method") else None
atm.data.materials.append(am)

# sun from the left
bpy.ops.object.light_add(type="SUN", location=(-5, -3, 2))
sun = bpy.context.object
sun.data.energy = 3.0
lib.look_at(sun, (0, 0, 0))
cam = lib.camera((0, -float(os.environ.get("DIST", 4.6)), 0), (0, 0, 0), lens=50)
sc.render.film_transparent = False

sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
