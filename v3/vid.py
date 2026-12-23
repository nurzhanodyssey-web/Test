"""which video is being made: VID=4 in the environment (default 3) -> project4 / renders4 / v4"""
import os
import sys

VID = os.environ.get("VID", "3")
PROJ, REN = f"project{VID}", f"renders{VID}"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(ROOT, f"v{VID}")
for _d in (os.path.join(V, "scenes"), V):                    # the folder of the video first, then v3
    if _d not in sys.path:
        sys.path.insert(0, _d)
