"""test bench for people and things:  v6/st6.sh test x 1 2 3"""
import os
from x6 import *  # noqa: F401,F403
import x6
from x6 import S, fly, light, scene, setup, bright  # noqa: F401
import p6
x6.TL["test"] = dict(id="test", kind="B", i=0, f0=0, f1=60, n=60, words=[])


@scene("test")
def test(N):
    setup(N)
    bright()
    k = p6.kid("Tom")
    p6.perform(k, N, [(0, "77_02", 3.0, 1, 0)], (-0.9, 0, 0), look=(-0.7, -3, 1.2))
    d = p6.medic("Doc")
    p6.perform(d, N, [(0, "77_02", 5.0, 1, 0)], (0.1, 0, 0))
    import pr4
    h = pr4.hero()
    p6.perform(h, N, [(0, "77_02", 5.0, 1, 0)], (1.0, 0, 0))
    fly(1, 30, [(1, (0, -5.2, 1.2), (0, 0, 0.95), 35, 5, 11)])
    fly(30, 45, [(30, (-0.7, -1.7, 1.25), (-0.85, 0, 1.15), 40, 1.7, 5)])
    fly(45, 61, [(45, (0.4, -3.0, 1.35), (0.1, 0, 1.0), 40, 3, 5)])
