# скачки картинки внутри плана: резкий рост разницы соседних кадров. python3 pops.py [планы]
import sys,os,cv2,numpy as np
from multiprocessing import Pool
from meta import *
cv2.setNumThreads(1)
def chk(n):
    d='frames/'+n
    if not os.path.isdir(d): return n,[]
    F=sorted(f for f in os.listdir(d) if f[0]!='t'); I=[cv2.resize(cv2.imread(d+'/'+f,cv2.IMREAD_REDUCED_COLOR_4),(90,160),interpolation=cv2.INTER_AREA).astype(np.float32) for f in F]
    if len(I)<6: return n,[]
    D=np.array([np.abs(a-b).mean() for a,b in zip(I,I[1:])]); out=[]
    for i,x in enumerate(D):
        nb=np.r_[D[max(0,i-4):i],D[i+1:i+5]]; m=np.median(nb)
        if x>9 and x>2.6*m+2: out.append((F[i+1][:4],round(float(x),1),round(float(m),1)))
    B=lambda a,b: cv2.resize(np.abs(a-b).mean(2),(9,16),interpolation=cv2.INTER_AREA)   # одиночный битый кадр: отличается от обоих соседей, а соседи похожи
    for i in range(1,len(I)-1):
        if int(F[i+1][:4])-int(F[i-1][:4])>4: continue
        q=(np.minimum(B(I[i],I[i-1]),B(I[i],I[i+1]))-1.2*B(I[i-1],I[i+1])).max()
        if q>14: out.append(('кадр',F[i][:4],round(float(q),1)))
    return n,out
if __name__=='__main__':
    N=sys.argv[1:] or [m[0] for m in M]
    with Pool(2) as p:
        for n,o in p.imap(chk,N):
            if o: print(n,o)
