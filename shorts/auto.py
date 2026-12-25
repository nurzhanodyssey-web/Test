"""python3 shorts/auto.py <short id…>: waits until all clips of a short exist, then renders and packs it, one at a time"""
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402

todo = sys.argv[1:]
while todo:
    ready = None
    for s in todo:
        P = [d["path"] for d in build.Short(s).shots if d["kind"] != "photo"]
        if all(p and os.path.exists(p) and time.time() - os.path.getmtime(p) > 5 for p in P):
            ready = s
            break
    if not ready:
        time.sleep(20)
        continue
    t = time.time()
    r = [subprocess.run([sys.executable, build.__file__, *a, ready], stdout=subprocess.DEVNULL).returncode for a in ([], ["--pack"])]
    todo.remove(ready)
    print(time.strftime("%H:%M:%S"), "SHORT", ready, "ok" if not any(r) else f"FAILED {r}", f"{time.time() - t:.0f}s", len(todo), "left", flush=True)
