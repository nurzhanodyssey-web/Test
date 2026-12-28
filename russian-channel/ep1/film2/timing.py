# python3 timing.py <voice.mp3> <out.wav> <timing.js>: tighten the pauses, speed the voice up a little, save the time map
import sys,re,subprocess,json
v,o,j=sys.argv[1:];SP=1.07;KEEP=.26
e=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','silencedetect=n=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
seg=[];p=0
for a,b in zip(st,en):
    if a>44:break
    k=max(KEEP,(b-a)*.5);seg.append((p,a+k*.5));p=b-k*.5
seg.append((p,44.75));n=0;m=[]
for a,b in seg:m.append([a,b,n]);n+=(b-a)/SP
f=''.join(f'[0]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.008,afade=t=out:st={b-a-.008}:d=0.008[s{i}];' for i,(a,b) in enumerate(seg))
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-filter_complex',f+''.join(f'[s{i}]' for i in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1,atempo={SP}','-ar','44100',o],check=True)
open(j,'w').write('const MAP='+json.dumps(m)+',SP='+str(SP)+',END='+str(round(n+.9,3))+';\n');print('length',round(n,2))
