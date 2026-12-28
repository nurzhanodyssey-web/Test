# python3 timing_full.py <out.wav> <timing.js> <1.mp3> <2.mp3> <3.mp3>: join the parts, tighten pauses, speed up a little. Time key = part*1000 + seconds in that part
import sys,re,subprocess,json
from concurrent.futures import ThreadPoolExecutor as TP
o,j,*vs=sys.argv[1:];SP=1.07;KEEP=.26;TAIL=8.5;n=0;m=[];tmp=[]
for q,v in enumerate(vs,1):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','silencedetect=n=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]+[d]
    seg=[];p=0
    for a,b in zip(st,en):
        k=min(b-a,max(KEEP,(b-a)*(.5 if b-a<1.1 else .75)))
        if a<=.05:p=b-.05;continue
        if b>d-.1:seg.append((p,min(d,a+.3)));p=None;break
        seg.append((p,a+k*.5));p=b-k*.5
    if p is not None:seg.append((p,d))
    n0=n
    for a,b in seg:m.append([round(q*1000+a,4),round(q*1000+b,4),round(n,5)]);n+=(b-a)/SP
    f=''.join(f'[0]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.008,afade=t=out:st={b-a-.008}:d=0.008[s{i}];' for i,(a,b) in enumerate(seg))
    w=f'{o}.{q}.wav';tmp.append(w)
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-filter_complex',f+''.join(f'[s{i}]' for i in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1,atempo={SP},apad,atrim=0:{n-n0}','-ac','1','-ar','44100',w],check=True)
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',w] for w in tmp],[])+['-filter_complex',f'concat=n={len(tmp)}:v=0:a=1',o],check=True)
open(j,'w').write('const MAP='+json.dumps(m)+',SP='+str(SP)+',END='+str(round(n+TAIL,3))+';\n');print('voice',round(n,2),'total',round(n+TAIL,2))
