"""Bench: new models one beside the other"""
import dino
import x6
from x6 import *  # noqa: F401,F403
from x6 import bright, fly, scene, setup
from q7 import *  # noqa: F401,F403
from q7 import balance6, bpy, cycad, magnifier, stamp6


x6.TL["bench"] = dict(id="bench", kind="B", i=0, f0=0, f1=120, n=120, words=[])


@scene("bench")
def bench(N):
    setup(N)
    bright(sun=(48, 0, -36), energy=2.7)
    stamp6((-2.6, -1, 1.0), 1.6)
    cycad((0.3, 0.5, 0), 1.0, 2)
    magnifier(1.0, loc=(-1.1, -2.0, 1.0))
    balance6((2.7, -0.5, 0), [(1, 8)], N)
    d = dino.build(bpy, "D1", (3.5, 9, 0), -50, 1.0)
    dino.live(d, N, walk=lambda f: f * 0.05)
    fly(1, 30, [(1, (-0.4, -6.8, 1.9), (0.2, 0, 1.5), 30, 6.5, 8)])
    fly(30, 60, [(30, (-2.6, -4.2, 1.1), (-2.6, -1, 1.0), 40, 3.2, 8)])
    fly(60, 90, [(60, (0.9, 0.2, 6.2), (5.2, 6.8, 4.0), 32, 7.0, 8)])
    fly(90, 120, [(90, (1.6, -2.6, 2.9), (0.3, 0.5, 2.3), 34, 3.3, 8)])
