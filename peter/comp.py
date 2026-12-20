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
L=[(0.137,4.96),(5.511,6.92),(7.424,9.92),(10.56,12.24),(12.48,14.32),(14.96,17.92),(18.48,21.52),(22.16,24.24),(24.72,26.4),(26.8,30.32),(30.72,32.72),(33.12,35.44),(35.92,37.56),(37.9,41.16),(41.6,44.4),(44.8,46.56),(47.12,50.08),(50.72,53.12),(53.76,56.08),(56.4,60.0),(60.64,62.96),(63.2,65.52),(66.16,68.56),(68.96,71.04),(71.6,73.28),(73.52,74.88),(75.44,78.24),(78.72,81.92),(82.16,83.32),(83.6,84.96),(85.5,86.68),(87.04,89.52)]
print(json.dumps([[round(mp(a),2),round(mp(b),2)] for a,b in L]))
