"""the shorts of video 6; same notation as plan5.py (clips: renders6/c/<scene>.mkv, 30 frames a second)"""
F6 = "What's The Rarest Thing On Earth?"
SQ = 0.5625


def k(*a):
    if not isinstance(a[0], tuple):
        return [(0, a[0], a[1] if len(a) > 1 else SQ)]
    return [(q[0], q[1], q[2] if len(q) > 2 else SQ) for q in a]


S6 = {
    "s6_01_golden_blood": dict(
        v=6, hook=["FEWER THAN 50 PEOPLE", "HAVE THIS BLOOD"], hook_end=3.2, full=F6,
        shots=[
            ("b1", k((0, 0.55), (0.11, 0.49), (0.25, 0.46), (0.45, 0.50), (0.60, 0.50), (0.68, 0.62), (0.73, 0.45), (0.80, 0.50), (1, 0.50)), []),
            ("b2", k((0, 0.51), (0.10, 0.50), (0.17, 0.45), (0.27, 0.45), (0.34, 0.57, 0.66), (0.50, 0.55, 0.66), (0.57, 0.47), (0.68, 0.45), (0.80, 0.42), (1, 0.42)), []),
        ],
        sub={"ten-year-old": "10-year-old"}),
}
