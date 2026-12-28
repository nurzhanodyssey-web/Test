import subprocess,numpy as np,json,wave,io
SR=16000
P="""Один из этих маньяков сбежал!|И он уже сдал тебе комнату.|Пять дверей.|Выход…|за одной.|Чикаго,|тысяча восемьсот девяносто третий.|Всемирная выставка!|Миллионы гостей!|Все гостиницы забиты.|А у доктора Холмса…|есть место.|Вежливый.|Красивый.|Улыбается.|Ты берёшь ключ.|Заходишь.|Закрываешь дверь.|А на ней, изнутри, нацарапано:|не закрывай дверь.|Щёлк!|Ручки нет.|Окно?|За шторой кирпич.|Лампа гаснет.|А шипение…|осталось.|Это газ.|Снимаешь носок!|Затыкаешь трубу!|А в глазке…|глаз.|Он ждёт, когда ты уснёшь.|За шкафом сквозняк.|Первая дверь!|Кирпич.|Вторая!|Лестница…|в потолок.|Третья!|Твоя же комната.|Вон твой носок.|Шаги.|Он не бежит.|Он сам строил этот дом.|Четвёртая!|Пол уходит из-под ног!|Подвал.|Печь.|И чемоданы.|Десятки чемоданов.|На последнем…|твоё имя.|Пятая!|Заперта!|Ключ от комнаты…|подходит!|Улица!|Люди!|Воздух!|Ты спасён!|Полиция потом правда нашла там потайные комнаты.|А сколько людей пропало,|спорят до сих пор.|Ты бежишь на другой конец города.|Новая гостиница.|Новый хозяин.|Новый ключ.|Ты закрываешь дверь.|Наконец-то…|тишина.""".split('|')
def rd(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def say(w):
    b=subprocess.run(['espeak-ng','-v','ru','-p','25','-s','150','--stdout',w],capture_output=True).stdout; x=np.frombuffer(b[44:],np.int16).astype(np.float32)/32768; x=np.interp(np.arange(0,len(x),22050/SR),np.arange(len(x)),x); a=np.where(np.abs(x)>.01)[0]; return x[a[0]:a[-1]+1].astype(np.float32)
raw=rd('voice_raw.mp3'); y=[];tm=[];n=0
sil=np.zeros(int(.30*SR),np.float32)
for i,p in enumerate(P):
    for w in p.split(): x=say(w.strip('.,!?:…')); tm.append((i,w,n,n+len(x))); y.append(x); n+=len(x)
    y.append(sil); n+=len(sil)
syn=np.concatenate(y)
hop=160
def mf(x):
    N=400; x=np.append(x[0],x[1:]-.95*x[:-1]); fr=np.lib.stride_tricks.sliding_window_view(np.pad(x,(200,200)),N)[::hop]*np.hanning(N); S=np.abs(np.fft.rfft(fr,512))**2
    m=lambda f:2595*np.log10(1+f/700); fb=np.linspace(m(80),m(7000),29); fz=m(np.fft.rfftfreq(512,1/SR)); B=np.stack([np.clip(np.minimum((fz-fb[k])/(fb[k+1]-fb[k]),(fb[k+2]-fz)/(fb[k+2]-fb[k+1])),0,1) for k in range(27)]); L=np.log(S@B.T+1e-6); e=L.mean(1); 
    c=L@np.cos(np.pi/27*(np.arange(27)[:,None]+.5)*np.arange(1,13)[None]); v=e>np.percentile(e,98)-7.5; c=(c-c[v].mean(0))/c[v].std(0); c[~v]=0; return np.concatenate([c,(v*1.0)[:,None]*5],1).astype(np.float32),v
A,va=mf(raw); B,vb=mf(syn); print(len(A),len(B))
C=np.sqrt(((A[:,None]-B[None])**2).sum(2)); n,m=C.shape; D=np.full((n+1,m+1),1e9,np.float32); D[0,0]=0; T=np.zeros((n,m),np.int8)
for i in range(n):
    d=D[i,:-1]+C[i]*1.0; u=D[i,1:]+C[i]*.9; row=np.where(d<=u,d,u); t=np.where(d<=u,0,1).astype(np.int8); c=C[i]*.9; pr=1e9
    for j in range(m):
        q=pr+c[j]
        if q<row[j]: row[j]=q; t[j]=2
        pr=row[j]
    D[i+1,1:]=row; T[i]=t
i,j=n-1,m-1; mp=np.zeros(m); mn=np.full(m,1e9)
while i>=0 and j>=0:
    mp[j]=max(mp[j],i); mn[j]=min(mn[j],i); t=T[i,j]
    if t==0:i-=1;j-=1
    elif t==1:i-=1
    else:j-=1
W=[[a,w,round(float(mn[min(m-1,s//hop)])*hop/SR,2),round(float(mp[min(m-1,e//hop-1)])*hop/SR,2)] for a,w,s,e in tm]
json.dump([P,W],open('align.json','w'),ensure_ascii=False)
for k,p in enumerate(P): q=[w for w in W if w[0]==k]; print(k,q[0][2],q[-1][3],' '.join(f'{w[1]}@{w[2]}' for w in q))
