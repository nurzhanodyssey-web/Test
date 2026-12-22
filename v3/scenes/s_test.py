from kit3 import *


def push(N):
    sc = ladder(N)
    m = flat_mat("G", GREEN, 0.5, 0.25)
    P = Person("Man", "tshirt")
    P.mocap("81_06", 1, N + 2, start=3.0, face=90)
    b = box((2.2, 2.2, 2.2), (2.0, 0, 0), m, 0.0, origin="b")
    anim(b, "location", lambda f: (1.62 + 0.45 * (f - 1) / 24, 0, 0))
    text("$1B", (0.0, -1.0, 2.3), 0.8, flat_mat("Red", (0.80, 0.08, 0.12), 0.6), parent=b)
    cam([(1, (0.6, -10, 2.2), (1.2, 0, 1.25)), (N, (1.6, -9, 2.0), (1.8, 0, 1.25))], 45)


SCENES = {"test_push": push}
