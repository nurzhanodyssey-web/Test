# suspicious rebuilt (even) frames: python3 mid.py id ... -> id frame area ; compares the frame with a flow blend of its rendered neighbours
import subprocess, numpy as np, cv2, sys, os
from concurrent.futures import ProcessPoolExecutor
B=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'renders'+os.environ.get('VID','5'),'b')
W,H=480,270
G=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def f(i):
    cv2.setNumThreads(1); D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
    p=f'{B}/{i}.mp4'
    r=subprocess.run(["ffmpeg","-loglevel","error","-threads","1","-i",p,"-vf",f"scale={W}:{H}:flags=area","-pix_fmt","bgr24","-f","rawvideo","-"],capture_output=True).stdout
    x=np.frombuffer(r,np.uint8).reshape(-1,H,W,3); o=[]
    g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in x]
    for k in range(1,len(x)-1,2):
        A,M,B=x[k-1],x[k],x[k+1]
        c=[]
        for n in (k-1,k+1):
            v=D.calc(g[k],g[n],None); c.append(cv2.remap(x[n],G[0]+v[...,0],G[1]+v[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32))
        lo=np.minimum(*c); hi=np.maximum(*c); m=M.astype(np.float32)
        d=np.maximum(m-hi,lo-m).max(2); e=np.abs(m-(c[0]+c[1])/2).max(2)
        a=int((cv2.blur(np.maximum(d,0),(5,5))>16).sum()); b=int((cv2.blur(e,(7,7))>40).sum())
        # brightness that jumps back: the frame differs from the mean of both the same way over a wide area
        s=cv2.blur((m-(c[0]+c[1])/2).mean(2),(9,3)); w=int((np.abs(s)>5).sum())
        o.append((k+1,a,b,w))
    return i,o
if __name__=="__main__":
    ids=sys.argv[1:] or sorted(q[:-4] for q in os.listdir(os.path.join(B)) if q.endswith('.mp4') and '__' not in q)
    with ProcessPoolExecutor(2) as ex:
        for i,o in ex.map(f,ids):
            z=[(k,a,b,w) for k,a,b,w in o if b>900 or (w>3000 and b<50 and a<120)]
            if z: print(i,z,flush=True)
    print('done',len(ids))
