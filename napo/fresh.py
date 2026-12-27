# fresh.py планы… — зависит ли кадр от предыдущих вызовов: поза после прогона подряд против «свежего» кадра (как на стыке кусков)
import sys; NM=sys.argv[1:]; from shots import *
from meta import *
import numpy as np
def pose(): bpy.context.view_layer.update(); return {o.name:np.array(o.matrix_world.translation) for o in bpy.data.objects if o.type=='MESH' and not o.hide_render}
for n in NM:
    f0,f1=frames(n); N=f1-f0; L=[k for k in todo(n)]; J=L[24::24][:14]; A={}
    reset(64,64,1); u=SH[n]()
    for k in L: u(k/FPS,k/max(1,N-1)); (k in J and A.update({k:pose()}))
    bad=[]
    for k in J:
        reset(64,64,1); u=SH[n](); u(k/FPS,k/max(1,N-1)); u(k/FPS,k/max(1,N-1)); B=pose(); d=sorted(((float(np.linalg.norm(A[k][o]-B[o])),o) for o in B if o in A[k]),reverse=True)[:1]
        if d and d[0][0]>.004: bad.append((k,round(d[0][0],3),d[0][1]))
    print(n,'ok' if not bad else bad,flush=True)
