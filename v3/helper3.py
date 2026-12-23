"""Fills the gaps of the render queue: python3 v3/helper3.py
While a job of queue3.py only rebuilds frames (one core), there is room for one more render. This script takes jobs from the end of
project3/queue.txt (the line is taken out first, so that queue3.py does not start the same shot), one at a time."""
import os as _os, sys as _sys  # noqa: E401
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from vid import PROJ, REN, V, VID  # noqa: E402,F401
import os
import subprocess
import sys
import time

V3 = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(V3)
Q, OUT = os.path.join(R, PROJ, "queue.txt"), os.path.join(R, REN)
log = open(f"{OUT}/queue.log", "a")


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, file=log, flush=True)


def busy():
    """(running shots, how many of them are rendering right now)"""
    P = [x.split(None, 2) for x in subprocess.run(["ps", "-eo", "pid,ppid,args"], capture_output=True, text=True).stdout.splitlines()[1:]]
    r = {p[0]: p[2].split("r3.py ")[1].split()[0] for p in P if "v3/r3.py " in p[2] and "--still" not in p[2] and "nice " not in p[2]}
    post = {p[1] for p in P if "v3/post3.py " in p[2]}
    return set(r.values()), sum(k not in post for k in r)


def take(ids):
    L = [x.strip() for x in open(Q) if x.strip() and x.split()[0] != ids or "!" in x]
    open(Q + ".tmp2", "w").write("\n".join(L) + "\n")
    os.replace(Q + ".tmp2", Q)


while not os.path.exists(f"{OUT}/STOPH"):
    on, n = busy()
    todo = [i for i in (x.strip() for x in open(Q) if x.strip() and "!" not in x) if i not in on and not os.path.exists(f"{OUT}/b/{i}.mp4")]
    todo = [i for i in todo if not i.endswith("__p") or os.path.exists(f"{OUT}/b/{i[:-3]}.mp4")]
    parts = [i for i in todo if i.endswith("__p")]
    if n < 2 and len(on) < 4 and (parts or len(todo) > 3):
        i = parts[0] if parts else todo[-1]
        take(i)
        say(i, "start (helper)")
        t = time.time()
        p = subprocess.run(["nice", "-n", "13", sys.executable, f"{V3}/r3.py", i], stdout=open(f"{OUT}/log_{i}.txt", "w"), stderr=subprocess.STDOUT)
        ok = p.returncode == 0 and os.path.exists(f"{OUT}/b/{i}.mp4")
        say(i, "ok" if ok else f"FAILED {p.returncode}", f"{time.time() - t:.0f}s (helper)")
        if not ok:                                                       # back to the end of the queue, queue3.py tries it again
            open(Q, "a").write(i + "\n")
            time.sleep(20)
    time.sleep(2)
say("helper stopped")
