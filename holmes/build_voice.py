# Голос серии «Доктор Холмс»: слова из align.json (DTW voice_raw.mp3 с espeak-ng), свои паузы, темп 1.2 -> voice_fast.mp3, words.json
import subprocess,json,numpy as np
SR=44100; T=1.2; SLOW={10:1.12,11:1.1,19:1.12,27:1.1,31:1.1,51:1.12,52:1.12,68:1.12,69:1.08,70:1.05}
P,W0=json.load(open('align.json'))
ix={}; [ix.setdefault(w[0],[]).append(i) for i,w in enumerate(W0)]
G=[0.06, 0.14, 0.22, 0.1, 0.12, 0.34, 0.08, 0.14, 0.12, 0.16, 0.28, 0.3, 0.4, 0.12, 0.12, 0.3, 0.16, 0.12, 0.2, 0.34, 0.42, 0.18, 0.24, 0.12, 0.28, 0.14, 0.3, 0.34, 0.3, 0.16, 0.38, 0.32, 0.22, 0.4, 0.24, 0.16, 0.2, 0.14, 0.2, 0.2, 0.2, 0.18, 0.5, 0.24, 0.2, 0.44, 0.16, 0.5, 0.24, 0.18, 0.14, 0.28, 0.36, 0.42, 0.12, 0.26, 0.3, 0.24, 0.1, 0.1, 0.14, 0.5, 0.24, 0.08, 0.5, 0.2, 0.16, 0.16, 0.3, 0.45, 0.3]
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_raw.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
B=[(W0[ix[k][0]][2],W0[ix[k][-1]][3]) for k in range(len(P))]
def quiet(lo,hi):   # самая тихая точка между фразами
    lo=max(0,lo); hi=max(hi,lo+.02); q=np.arange(lo,hi,.005); e=[np.abs(raw[int((x-.012)*SR) if x>.012 else 0:int((x+.012)*SR)]).mean() for x in q]; return float(q[int(np.argmin(e))])
def edge(a,b):   # подрезать тишину
    e=lambda x: np.abs(raw[int(x*SR):int((x+.01)*SR)]).max(initial=0)
    while a<b and e(a)<.014: a+=.005
    while b>a and e(b-.01)<.010: b-=.005
    return max(0,a-.012),b+.03
cut=[0]+[quiet(B[k][1]-.10,B[k+1][0]+.10) for k in range(len(P)-1)]+[len(raw)/SR-.02]
X=np.zeros(int(100*SR),np.float32); W=[]; t=0; R=[]
for k in range(len(P)):
    a,b=edge(cut[k],cut[k+1]); T_=T if k not in SLOW else SLOW[k]
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={T_}','-f','f32le','-'],input=raw[int(a*SR):int(b*SR)].tobytes(),capture_output=True).stdout,np.float32).copy()
    act=np.abs(x)>.03; r=np.sqrt((x[act]**2).mean()) if act.any() else .1; x*=min(.125/r,3.2); n=int(.005*SR); x[:n]*=np.linspace(0,1,n); x[-3*n:]*=np.linspace(1,0,3*n)
    t+=G[k]*.92; j=int(t*SR); X[j:j+len(x)]+=x
    ws=[W0[i] for i in ix[k]]
    for i,w in enumerate(ws): p=a if i==0 else w[2]; q=b if i==len(ws)-1 else w[3]; W.append([w[1],round(t+(max(p,a)-a)/T_,3),round(t+(min(q,b)-a)/T_,3)])
    R.append((round(t,2),round(t+len(x)/SR,2),P[k])); t+=len(x)/SR
json.dump(W,open('words.json','w'),ensure_ascii=False)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=60,acompressor=threshold=-26dB:ratio=3:attack=4:release=70:makeup=2.2,alimiter=limit=0.9:level=false','-b:a','192k','voice_fast.mp3'],input=X[:int((t+.3)*SR)].tobytes())
json.dump(R,open('phr.json','w'),ensure_ascii=False)
[print(k,*p) for k,p in enumerate(R)]
