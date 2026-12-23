#!/bin/bash
# test stills, three at a time:  v4/st.sh out.jpg "id frame [frame ...]" ...
cd /home/user/Test; export VID=4 PCT=${PCT:-40} SPP=${SPP:-2} OMP_NUM_THREADS=2
out=$1; shift
printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 'set -- {}; i=$1; shift; timeout 105 python3 v3/r3.py $i --still "$@" 2>&1 | grep -E "Error|error|line [0-9]+|no scene" | grep -v CUEW | tail -4'
python3 - "$out" "$@" <<'P'
import sys,cv2,numpy as np,os,json
o,items=sys.argv[1],sys.argv[2:]
TL={s["id"]:s for s in json.load(open("project4/timeline.json"))}
C=[]
for it in items:
    i,*F=it.split()
    for f in F:
        p=f"renders4/test/{i}_{int(f):04d}.jpg"
        im=cv2.imread(p) if os.path.exists(p) else None
        if im is None: im=np.zeros((432,768,3),np.uint8)
        im=cv2.resize(im,(768,432)); cv2.putText(im,f"{i} {f}/{TL.get(i,dict(n=0))['n']}",(8,20),0,0.55,(255,0,255),1,cv2.LINE_AA); C.append(im)
while len(C)%2: C.append(np.zeros((432,768,3),np.uint8))
cv2.imwrite(o,np.vstack([np.hstack(C[k:k+2]) for k in range(0,len(C),2)]),[1,88])
P
