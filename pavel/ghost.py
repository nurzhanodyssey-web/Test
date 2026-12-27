# ghost.py [порог] — где досчитанный по оптическому потоку кадр двоится (два соседа не сходятся): пишет их в extra.json, todo() добавит их к рендеру (./runall.sh ещё раз)
import sys,cv2,numpy as np
from multiprocessing import Pool
from meta import *
cv2.setNumThreads(1); _x,_y=np.meshgrid(np.arange(360,dtype=np.float32),np.arange(640,dtype=np.float32))
def pair(a):
    n,i,j=a; D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); A,B=[cv2.imread(f'frames/{n}/{q:04d}.jpg',cv2.IMREAD_REDUCED_COLOR_2) for q in(i,j)]; g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(A,B)]; f,b=D.calc(g[0],g[1],None),D.calc(g[1],g[0],None)
    r=lambda I,F: cv2.remap(I,_x-F[...,0]*.5,_y-F[...,1]*.5,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); d=np.abs(r(A,f)-r(B,b)).mean(2); return n,i,j,float(cv2.resize(d,(18,32),interpolation=cv2.INTER_AREA).max())
if __name__=='__main__':
    th=float(sys.argv[1]) if len(sys.argv)>1 else 48; P=[(n,a,b) for n,_,_ in M if n not in D2 for L in[todo(n)] for a,b in zip(L,L[1:]) if b-a==2]; R={}
    with Pool(4) as p:
        for n,i,j,e in p.imap_unordered(pair,P,16): R.setdefault(n,[]).append((i,e))
    import json,os; E=json.load(open('extra.json')) if os.path.exists('extra.json') else {}
    for n in R: E[n]=sorted(set(E.get(n,[]))|{i+1 for i,e in R[n] if e>th})
    E={n:v for n,v in E.items() if v}; json.dump(E,open('extra.json','w')); print('досчитать кадров:',sum(map(len,E.values())),{n:len(v) for n,v in E.items()})
