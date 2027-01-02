"""python3 v6/names.py : names that are used in the scene files and exist nowhere"""
import builtins, dis, glob, importlib, os, sys, types
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [f"{R}/v6", f"{R}/v5", f"{R}/v4", f"{R}/v3"]


def walk(c, m, d):
    g = {i.argval for i in dis.get_instructions(c) if i.opname in ("LOAD_GLOBAL", "LOAD_NAME")}
    for n in sorted(g):
        if n not in d and not hasattr(builtins, n):
            print(m, c.co_name, c.co_firstlineno, n)
    for k in c.co_consts:
        if isinstance(k, types.CodeType):
            walk(k, m, d)


import x6  # noqa
for p in sorted(glob.glob(f"{R}/v6/c_*.py") + [f"{R}/v6/p6.py", f"{R}/v6/q6.py", f"{R}/v6/q7.py", f"{R}/v6/dino.py"]):
    m = os.path.basename(p)[:-3]
    walk(compile(open(p).read(), p, "exec"), m, vars(importlib.import_module(m)))
