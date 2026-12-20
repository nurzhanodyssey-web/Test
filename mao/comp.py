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
L=[(0.08,5.0),(5.57,7.72),(8.06,11.52),(11.84,13.84),(14.16,15.28),(15.76,19.36),(19.76,21.68),(22.32,24.88),(25.2,27.52),(27.68,29.68),(30.16,31.84),(32.2,34.56),(34.88,37.2),(37.52,40.08),(40.72,43.6),(44.0,47.2),(47.68,50.64),(50.96,53.44),(53.84,56.32),(56.96,58.8),(59.28,60.8),(61.52,64.48),(64.96,67.64),(68.0,69.6),(70.08,71.36),(71.84,74.24),(74.72,76.08),(76.64,78.24),(78.4,80.88),(81.6,82.4),(82.88,84.56),(85.1,86.16),(86.47,88.2),(88.48,90.48)]
print(json.dumps([[round(mp(a),2),round(mp(b),2)] for a,b in L]))
