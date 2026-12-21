import subprocess,re,sys
src,dst,tempo=sys.argv[1],sys.argv[2],float(sys.argv[3])
out=subprocess.run(['ffmpeg','-i',src,'-af','silencedetect=noise=-32dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
segs=[];cur=0
for a,b in zip(ss,se):
    if a>cur: segs.append([cur,a])
    cur=b
if cur<dur-0.05: segs.append([cur,dur])
# keep 0.12 of silence padding on each side, gap 0.3 (last gap 0.7)
parts=[];t=0;times=[]
for i,(a,b) in enumerate(segs):
    a2=max(0,a-0.06);b2=min(dur,b+0.08)
    parts.append((a2,b2)); times.append((t+ (a-a2), t+(a-a2)+(b-a)))
    t+=b2-a2
    if i<len(segs)-1:
        g=0.65 if i==len(segs)-2 else 0.22
        parts.append(('sil',g)); t+=g
f=[];inp=[]
lbl=[]
for k,p in enumerate(parts):
    if p[0]=='sil': f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{p[1]}[s{k}]")
    else: f.append(f"[0:a]atrim={p[0]}:{p[1]},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono[s{k}]")
    lbl.append(f"[s{k}]")
f.append("".join(lbl)+f"concat=n={len(lbl)}:v=0:a=1,atempo={tempo}[o]")
subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-filter_complex',';'.join(f),'-map','[o]','-b:a','192k',dst],check=True)
for i,(a,b) in enumerate(times): print(i, round(a/tempo,2), round(b/tempo,2))
print('total', round(t/tempo,2))
import json
def mp(x):
    # raw time -> new time
    tt=0
    for i,(a,b) in enumerate(segs):
        a2=max(0,a-0.06);b2=min(dur,b+0.08)
        if x<a2: return tt/tempo
        if x<=b2: return (tt+x-a2)/tempo
        tt+=b2-a2
        if i<len(segs)-1: tt+=0.65 if i==len(segs)-2 else 0.22
    return tt/tempo
L=[(0.137,5.24),(5.68,8.16),(8.56,12.08),(12.4,15.6),(16.16,19.68),(20.32,23.12),(23.68,25.52),(25.92,27.84),(28.4,30.64),(31.12,33.68),(34.4,37.44),(38.0,41.84),(42.56,46.16),(46.72,48.8),(49.2,50.8),(51.168,53.16),(53.44,56.8),(57.44,59.92),(60.32,62.52),(62.8,66.04),(66.24,68.16),(68.64,71.28),(71.92,73.92),(74.16,76.24),(76.88,78.88),(79.36,80.72),(81.04,82.84),(83.12,84.72),(84.96,87.68),(88.16,91.68),(92.32,94.88),(95.347,96.6),(96.933,98.96),(99.2,103.44)]
print(json.dumps([[round(mp(a),2),round(mp(b),2)] for a,b in L]))
