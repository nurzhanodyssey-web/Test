# Голос серии «Дровосек»: слова из align.json (DTW voice_raw.mp3 с espeak-ng), свои паузы, темп 1.2 -> voice_fast.mp3, words.json
import subprocess,json,numpy as np
SR=44100; T=1.2; SLOW={2:1.08,36:1.12,37:1.05,46:1.1,55:1.05,58:1.12,59:1.0}
P,W0=json.load(open('align.json'))
def seg(k,a,b): W0[k][2:]=[a,b]
ix={}; [ix.setdefault(w[0],[]).append(i) for i,w in enumerate(W0)]
seg(ix[21][0],29.23,29.80); seg(ix[22][0],29.82,30.42); seg(ix[23][0],30.44,30.99)
G={0:.06,1:.12,2:.42,3:.50,4:.12,5:.42,6:.14,7:.30,8:.14,9:.28,10:.26,11:.26,12:.14,13:.26,14:.10,15:.12,16:.24,17:.06,18:.34,19:.14,20:.14,21:.10,22:.08,23:.08,24:.26,25:.12,26:.16,27:.12,28:.26,29:.10,30:.24,31:.08,32:.24,33:.10,34:.24,35:.16,36:.42,37:.34,38:.44,39:.34,40:.34,41:.16,42:.12,43:.08,44:.08,45:.14,46:.40,47:.32,48:.30,49:.12,50:.40,51:.12,52:.26,53:.14,54:.30,55:.32,56:.34,57:.16,58:.30,59:.50}
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_raw.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
B=[(W0[ix[k][0]][2],W0[ix[k][-1]][3]) for k in range(len(P))]
def quiet(lo,hi):   # самая тихая точка между фразами
    lo=max(0,lo); hi=max(hi,lo+.02); q=np.arange(lo,hi,.005); e=[np.abs(raw[int((x-.012)*SR) if x>.012 else 0:int((x+.012)*SR)]).mean() for x in q]; return float(q[int(np.argmin(e))])
def edge(a,b):   # подрезать тишину
    e=lambda x: np.abs(raw[int(x*SR):int((x+.01)*SR)]).max(initial=0)
    while a<b and e(a)<.014: a+=.005
    while b>a and e(b-.01)<.010: b-=.005
    return max(0,a-.012),b+.03
cut=[0]+[quiet(B[k][1]-.10,B[k+1][0]+.10) for k in range(len(P)-1)]+[71.3]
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
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=60,alimiter=limit=0.9:level=false','-b:a','192k','voice_fast.mp3'],input=X[:int((t+.3)*SR)].tobytes())
[print(k,*p) for k,p in enumerate(R)]
