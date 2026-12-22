# Сжатие пауз + ускорение + пословные тайминги -> voice_fast.mp3, words.json
import json,subprocess
TEMPO=1.18; GAP=.15; END_GAP=.27
W=[w for w in json.load(open('words_raw.json')) if not w[0].startswith('[') and not w[0].endswith(']') and w[0]!='—']
# особые паузы ПОСЛЕ слова с индексом (в готовых секундах)
idx={}
def after(word,sec,n=1):
    k=[i for i,w in enumerate(W) if w[0]==word][n-1]; idx[k]=sec
after('попал!',1.05); after('Чаушеску.',.55); after('слушают.',.4); after('одно.',.3); after('строчки.',.5); after('ночью.',.35)
after('Тук.',.3,1); after('Тук.',.3,2); after('Тук.',.45,3); after('сдал.',.5); after('толпа…',.45); after('герб.',.45); after('«е»…',.35)
after('прыгает.',.6); after('машинка.',.5,2); after('печатал.',.55); after('чай.',.45)
segs=[];cur=[W[0][1],W[0][2],[0]]
gaps=[]
for i in range(1,len(W)):
    g=W[i][1]-W[i-1][2]; end=W[i-1][0][-1] in '.!?…:'
    want=idx.get(i-1)
    if want is not None or g>.2:
        segs.append(cur); gaps.append((want if want is not None else (END_GAP if end else GAP))*TEMPO); cur=[W[i][1],W[i][2],[i]]
    else: cur[1]=W[i][2]; cur[2].append(i)
segs.append(cur)
f=[];lab=[];t=0;out=[None]*len(W)
for k,(a,b,ids) in enumerate(segs):
    p0=min(.05,(a-segs[k-1][1])/2 if k else a); p1=min(.09,(segs[k+1][0]-b)/2 if k<len(segs)-1 else .1)
    a2,b2=max(0,a-p0),b+p1; f.append(f"[0:a]atrim={a2:.3f}:{b2:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.012,afade=t=out:st={b2-a2-.02:.3f}:d=0.02[p{k}]"); lab.append(f'[p{k}]')
    for i in ids: out[i]=[W[i][0],round((t+W[i][1]-a2)/TEMPO,3),round((t+W[i][2]-a2)/TEMPO,3)]
    t+=b2-a2
    if k<len(segs)-1:
        g=max(.02,gaps[k]-p1-.05); f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{g:.3f}[g{k}]"); lab.append(f'[g{k}]'); t+=g
f.append(''.join(lab)+f"concat=n={len(lab)}:v=0:a=1,atempo={TEMPO},loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100[o]")
subprocess.run(['ffmpeg','-y','-v','error','-i','voice.mp3','-filter_complex',';'.join(f),'-map','[o]','-b:a','192k','voice_fast.mp3'],check=True)
json.dump(out,open('words.json','w'),ensure_ascii=False); print('total',t/TEMPO)
line=[]
for w,a,b in out:
    if not line: s=a
    line.append(w)
    if w[-1] in '.!?…:': print(f'{s:6.2f} {b:6.2f}',' '.join(line)); line=[]
