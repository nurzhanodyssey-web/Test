#!/bin/bash
# sheet.sh out.jpg name:k,k name:k ... — тест-кадры в 4 процесса и общий лист
O=/tmp/claude-0/s/085225082230/scratchpad/bl/h_; out=$1; shift
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python3 render.py test {} 2>&1 | grep -E "^OK|Error|line .*shots|line .*props|line .*puppet"'
python3 - "$out" "$@" <<'PY'
import sys; from PIL import Image,ImageDraw; import os
O='/tmp/claude-0/s/085225082230/scratchpad/bl/h_'; L=[]
for a in sys.argv[2:]:
    n,k=a.split(':'); L+=[f'{n}_{int(float(q)*100):02d}' for q in k.split(',')]
c=min(8,len(L)); W=Image.new("RGB",(c*230,-(-len(L)//c)*409))
for i,n in enumerate(L):
    if os.path.exists(O+n+'.jpg'): im=Image.open(O+n+'.jpg').resize((230,409)); ImageDraw.Draw(im).text((5,5),n,fill=(255,255,0)); W.paste(im,(i%c*230,i//c*409))
W.save("/tmp/claude-0/s/085225082230/scratchpad/bl/"+sys.argv[1])
PY
