# тройки кадров вокруг подозрительных: python3 trip.py out.jpg план:кадр …
import sys,os,cv2,numpy as np
R=[]
for a in sys.argv[2:]:
    n,f=a.split(':'); f=int(f); F=sorted(int(x[:4]) for x in os.listdir('frames/'+n) if x[0]!='t'); i=F.index(f); r=[]
    for j in (i-1,i,i+1):
        im=cv2.resize(cv2.imread(f'frames/{n}/{F[min(len(F)-1,max(0,j))]:04d}.jpg'),(216,384)); cv2.putText(im,f'{n} {F[min(len(F)-1,max(0,j))]}',(4,16),0,.5,(0,255,255),1); r.append(im)
    R.append(np.hstack(r+[np.zeros((384,8,3),np.uint8)]))
while len(R)%3: R.append(R[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]))
