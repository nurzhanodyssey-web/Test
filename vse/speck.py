# рябь после шумоподавления («червяки»): python3 speck.py [планы] — план, худший кадр, доля площади
import cv2,os,sys,numpy as np
def sp(p):
    g=cv2.imread(p,0).astype(np.float32); d=g-cv2.GaussianBlur(g,(0,0),1.6); a=np.abs(d); m=cv2.blur(((a>2.2)&(a<14)).astype(np.float32),(41,41)); return float((m>.42).mean()*100)
if __name__=='__main__':
    for n in sys.argv[1:] or sorted(os.listdir('frames')):
        L=sorted(x for x in os.listdir('frames/'+n) if x[0]=='0')
        if len(L)<2: continue
        K=L[::4]; v=np.array([sp(f'frames/{n}/{f}') for f in K]); print(n,'мед %.1f макс %.1f @%s'%(np.median(v),v.max(),K[int(v.argmax())][:4]))
