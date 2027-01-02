"""Ordinary people for the crowd, each frozen into ONE mesh with its joints:  python3 v6/people6.py <k> [k ...] -> assets/blend6/p<k>.blend"""
import json
import os
import random
import sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v5", f"{R}/v4/scenes", f"{R}/v4", f"{R}/v3"]
OUT = f"{R}/assets/blend6"
#  sex, top, colour, trousers/skirt, skin, hair colour, hair, extra
W = [("m", "long", (0.16, 0.34, 0.62), (0.17, 0.18, 0.23), "light", (0.20, 0.11, 0.06), "fluffy", {}),
     ("f", "long", (0.74, 0.16, 0.14), (0.15, 0.16, 0.20), "tan", (0.10, 0.06, 0.04), "bob", {}),
     ("m", "short", (0.84, 0.82, 0.77), (0.17, 0.22, 0.34), "brown", (0.04, 0.035, 0.03), "short", {}),
     ("f", "jacket", (0.20, 0.46, 0.34), (0.20, 0.20, 0.24), "light", (0.42, 0.28, 0.14), "bun", {}),
     ("m", "jacket", (0.19, 0.21, 0.27), (0.12, 0.13, 0.17), "asian", (0.05, 0.04, 0.035), "short", {}),
     ("f", "long", (0.84, 0.60, 0.20), (0.18, 0.20, 0.32), "dark", (0.04, 0.03, 0.03), "bob", {}),
     ("m", "long", (0.46, 0.25, 0.50), (0.30, 0.26, 0.20), "tan", (0.45, 0.44, 0.43), "receding", dict(beard="full")),
     ("f", "jacket", (0.38, 0.58, 0.68), (0.35, 0.18, 0.16), "asian", (0.05, 0.04, 0.035), "bun", {}),
     ("m", "short", (0.80, 0.42, 0.18), (0.17, 0.18, 0.23), "light", (0.42, 0.28, 0.14), "fluffy", dict(beard="moustache", belly=0.6)),
     ("m", "long", (0.25, 0.27, 0.30), (0.17, 0.22, 0.34), "dark", (0.04, 0.03, 0.03), "short", {})]


def make(k):
    import kit3
    import pr4
    import bpy
    kit3.reset(4, 1)
    sx, top, c, c2, skin, hc, hs, ex = W[k]
    r = random.Random(40 + k)
    if sx == "f":
        p = pr4.lady(f"P{k}", c, c2, hc, hs, top, 0.06, skin=skin)
    else:
        p = pr4.guy(f"P{k}", "suit", dict(nose=r.uniform(-0.3, 0.9), jaw=r.uniform(-0.3, 0.8), cheeks=r.uniform(-0.5, 0.8), chin=r.uniform(-0.2, 0.8), smile=(1.0, 0.5, 0.3, 0.8)[k % 4], brow=-0.2), top=(top, c), pants=c2, skin=skin, hair=hc, hair_style=hs, fingers=0.35, **ex)
    p.mocap("77_02", 1, 2, start=2 + 2.3 * k, face=0, at=(0, 0), inplace=True, look=lambda f: ((0, -8, 1.62), 0.9))
    me = pr4.frozen(p)
    J = {b.name: [tuple(p.ob.matrix_world @ b.head), tuple(p.ob.matrix_world @ b.tail)] for b in p.ob.pose.bones}
    M = p.ob.matrix_world.copy()
    pr4.drop(p)
    obs = []
    for m in me:
        o = bpy.data.objects.new("x", m)
        bpy.context.collection.objects.link(o)
        for mod in list(o.modifiers):
            o.modifiers.remove(mod)
        m.transform(M)
        o.select_set(True)
        obs.append(o)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    o.name = o.data.name = f"P{k}"
    o["joints"] = json.dumps(J)
    o.data.use_fake_user = True
    os.makedirs(OUT, exist_ok=True)
    bpy.data.libraries.write(f"{OUT}/p{k}.blend", {o}, fake_user=True, compress=True)
    print("person", k, len(o.data.vertices), [round(x, 2) for x in o.dimensions], len(o.data.materials), flush=True)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        make(int(a))
