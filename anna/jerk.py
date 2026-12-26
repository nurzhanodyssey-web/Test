# jerk.py имена… — ищет рывки: резкие скачки ускорения объектов и камеры при 60 к/с (без рендера)
import sys,numpy as np
from shots import *
from meta import *
for name in sys.argv[1:]:
    reset(64,64,1); u=SH[name](); f0,f1=frames(name); n=f1-f0; dg=bpy.context.evaluated_depsgraph_get(); O=[o for o in bpy.data.objects if o.type in('MESH','CURVE','CAMERA') and not o.hide_render]; P=np.zeros((n,len(O),3)); [setattr(md,'show_viewport',False) for o in O for md in o.modifiers]
    for i in range(n):
        u(i/FPS,i/max(1,n-1)); bpy.context.view_layer.update()
        for j,o in enumerate(O): P[i,j]=o.matrix_world.translation
    A=np.linalg.norm(P[2:]-2*P[1:-1]+P[:-2],axis=2)          # м/кадр²
    mv=A.max(0); out=[]
    for j,o in enumerate(O):
        if o.parent is None and o.type!='CAMERA' and (o.name[:2]=='pl' or mv[j]>1.5): mv[j]=0      # частицы и появление/исчезновение
    for j in np.argsort(-mv)[:400]:
        a=A[:,j]; b=np.sort(a); med=b[int(len(b)*.8)]; 
        if mv[j]>.035 and mv[j]>6*med+.01: out.append((round(float(mv[j]),3),O[j].name if O[j].type!='CAMERA' else 'CAM',int(a.argmax())+1,round(float(med),3)))
    print(name,'OK' if not out else out[:5],flush=True)
