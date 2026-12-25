#!/bin/bash
# t.sh out.jpg cols shot:k … — тестовые квадраты
export W=${W:-720} H=${H:-720} SPP=${SPP:-6} OUT=/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_; cd "$(dirname "$0")"; out=$1; c=$2; shift 2
printf '%s\n' "$@" | xargs -P4 -I{} sh -c 'python3 render.py test {} 2>&1 | grep -E "^OK|Error:|line .*(shots|tk|mk|qk|hk|props|puppet)"'
python3 - $out $c $W $H "$@" <<'PY'
import sys,os; from PIL import Image,ImageDraw
out,c,w,h=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); L=[f'{n}_{int(float(q)*100):02d}' for a in sys.argv[5:] for n,ks in [a.split(':')] for q in ks.split(',')]; O=os.environ['OUT']
W=Image.new('RGB',(c*w,-(-len(L)//c)*h))
for i,n in enumerate(L):
    if os.path.exists(O+n+'.jpg'): im=Image.open(O+n+'.jpg').resize((w,h)); ImageDraw.Draw(im).text((5,5),n,fill=(255,255,0)); W.paste(im,(i%c*w,i//c*h))
W.save(os.path.dirname(O)+'/'+out,quality=88)
PY
