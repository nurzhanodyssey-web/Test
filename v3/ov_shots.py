"""Overlay text per 3D shot."""
from ov3 import *  # noqa: F401,F403
import ov3
from ov3 import ov  # noqa


@ov("choc")
def _(c):
    p = c.p("slab")
    c.price("$2", p[0], p[1] - 190, c.w("chocolate") + 0.1, 120)


@ov("push1b")
def _(c):
    p = c.p("cube")
    c.text("$1B", p[0], p[1] - 0.42 * p[3], 0.62 * p[3], ov3.RED, "B", c.w("billion") - 0.1)
