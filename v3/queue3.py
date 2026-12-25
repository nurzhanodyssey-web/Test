"""Background render queue: python3 v3/queue3.py [workers]
Reads shot ids from project3/queue.txt (one per line, may grow while it runs), renders each one that has no clip yet
or whose line was marked for a re-render ("id !"). Stops when renders3/STOP exists and nothing is running;
with --end also when every shot of the list has its clip."""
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
K = int(sys.argv[1]) if len(sys.argv) > 1 else 2
run, failed = {}, {}
log = open(f"{OUT}/queue.log", "a")


def say(*a):
    print(time.strftime("%H:%M:%S"), *a, file=log, flush=True)


while True:
    for sid, (p, t) in list(run.items()):
        if p.poll() is not None:
            ok = os.path.exists(f"{OUT}/b/{sid}.mp4") and p.returncode == 0
            say(sid, "ok" if ok else f"FAILED {p.returncode}", f"{time.time() - t:.0f}s")
            if not ok:
                failed[sid] = failed.get(sid, 0) + 1
            del run[sid]
    ids = [x.split()[0] for x in open(Q) if x.strip() and not x.startswith("#")] if os.path.exists(Q) else []
    todo = [i for i in dict.fromkeys(ids) if i not in run and failed.get(i, 0) < 2 and not os.path.exists(f"{OUT}/b/{i}.mp4")]
    stop = os.path.exists(f"{OUT}/STOP")
    while todo and len(run) < K and not stop:
        i = todo.pop(0)
        run[i] = (subprocess.Popen(["nice", "-n", "12", sys.executable, f"{V3}/r3.py", i], stdout=open(f"{OUT}/log_{i}.txt", "w"), stderr=subprocess.STDOUT), time.time())
        say(i, "start")
    if stop and not run:
        say("stopped")
        break
    if "--end" in sys.argv and not run and not todo:                         # everything in the list is rendered
        say("all done" if not failed else f"done, failed: {' '.join(failed)}")
        break
    time.sleep(3)
