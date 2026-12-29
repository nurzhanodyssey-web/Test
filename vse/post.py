# post.py f0 f1 out.mp4 — досчёт кадров до 60 к/с, цвет, дождь, искры, туман, субтитры, титры, вспышки -> 1080x1920
# post.py still sec1,sec2 out.jpg — проверка кадров
import sys,os,json,math,random,subprocess,functools
import numpy as np,cv2
cv2.setNumThreads(1)
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from meta import *
D=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920
WD=json.load(open(D+'/words.json'))
def F(n,s,wt=None):
    f=ImageFont.truetype(f'{D}/fonts/{n}.ttf',s)
    if wt: f.set_variation_by_axes([wt])
    return f
cl=lambda x,a=0,b=1:max(a,min(b,x))
def ss(x,a=0,b=1): x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def bk(x,a,b,k=2.0): x=cl((x-a)/(b-a))-1; return 1+(k+1)*x**3+k*x*x
T0_=lambda n:[b for a,b,c in M if a==n][0]
# ---------- субтитры ----------
RED=set('сбежал листай моргнул ближе казнил кофе мороз анна расстрел спать мурад наполеон моргаешь тут приказ павла спорят тамерлана война нельзя домициан казнью бежать сторон замерли процент другой смотрит'.split()); NOTRED={(1.0,2.2),(70.0,71.2)}; REDT=set()
isred=lambda w: (norm(w[0]) in RED and not any(a<=w[1]<b for a,b in NOTRED)) or any(a<=w[1]<b for a,b in REDT)
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(roul=1640,k2=1640,k3=1690,p3=1690,smash=1660,shootd=1690,lift=1690,speaker=1690,mos=1690,p1=1690,p2=1690,e5=1690,e6=1700,t1=1560,n3=1560,a1=1560)
def norm(w): return w.lower().strip('.,!?:—…«»')
i=0
while i<len(WD):
    if any(a<=WD[i][1]<b for a,b in((0,.9),(12.5,13.5),(14.75,16.2))): i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0].rstrip('»')[-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0].rstrip('»')[-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').replace('«','').replace('»','').strip('.,—:').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=75.3
_c={}
def capimg(ws):
    k=str(ws)
    if k in _c: return _c[k]
    s=104; f=F('Montserrat',s,900); sp=f.getlength(' '); w=sum(f.getlength(x) for x,_ in ws)+sp*(len(ws)-1)
    if w>960: s=int(s*960/w); f=F('Montserrat',s,900); sp=f.getlength(' '); w=sum(f.getlength(x) for x,_ in ws)+sp*(len(ws)-1)
    cw,ch=int(w)+160,int(s*1.3)+160; x=80; base=Image.new('RGBA',(cw,ch),(0,0,0,0)); fill=Image.new('RGBA',(cw,ch),(0,0,0,0)); m=Image.new('L',(cw,ch),0); gl=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(fill); dm=ImageDraw.Draw(m); dg=ImageDraw.Draw(gl)
    for t,r in ws:
        dm.text((x,80),t,font=f,fill=255,stroke_width=9); c=(255,44,38) if r else (255,255,255); d.text((x,80),t,font=f,fill=c+(255,)); dg.text((x,80),t,font=f,fill=((255,30,24) if r else (255,244,225))+(255,),stroke_width=6); x+=f.getlength(t)+sp
    sh=Image.new('RGBA',(cw,ch),(0,0,0,0)); sh.putalpha(ImageChops.offset(m,0,9).filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.85))); base.alpha_composite(sh)
    g=gl.filter(ImageFilter.GaussianBlur(20)); g.putalpha(g.getchannel('A').point(lambda v:int(v*(.62)))); base.alpha_composite(g)
    o=Image.new('RGBA',(cw,ch),(14,8,8,255)); o.putalpha(m); base.alpha_composite(o); base.alpha_composite(fill); _c[k]=base; return base
def put(im,ov,cx,cy,s=1,a=1,rot=0):
    if s!=1: ov=ov.resize((max(1,int(ov.width*s)),max(1,int(ov.height*s))),Image.BILINEAR)
    if rot: ov=ov.rotate(rot,Image.BICUBIC,expand=True)
    if a<1: ov=ov.copy(); ov.putalpha(ov.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(ov,(0,0)) if 0 else im.paste(ov,(int(cx-ov.width/2),int(cy-ov.height/2)),ov)
def title(t,font,size,col,glow,sp=0,stroke=10,maxw=1000):
    k=('T',t,font,size,col,sp)
    if k in _c: return _c[k]
    wt=800 if font=='Montserrat' else None; f=F(font,size,wt); adv=lambda f:sum(f.getlength(c)+sp for c in t)-sp
    while adv(f)>maxw: size-=4; f=F(font,size,wt)
    w=int(adv(f)); cw,ch=w+200,int(size*1.35)+200; o=Image.new('RGBA',(cw,ch),(0,0,0,0)); m=Image.new('L',(cw,ch),0); x=100; dm=ImageDraw.Draw(m); fl=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(fl)
    for c in t: dm.text((x,100),c,font=f,fill=255,stroke_width=stroke); d.text((x,100),c,font=f,fill=col+(255,)); x+=f.getlength(c)+sp
    if glow: g=Image.new('RGBA',(cw,ch),glow+(255,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(30)).point(lambda v:int(v*.9))); o.alpha_composite(g)
    b=Image.new('RGBA',(cw,ch),(12,4,4,255)); b.putalpha(m); o.alpha_composite(b); o.alpha_composite(fl); _c[k]=o; return o
# ---------- фактура ----------
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R2=((xx/W-.5)/.62)**2+((yy/H-.5)/.66)**2
VIG=np.clip(1.06-.62*np.clip(R2,0,2)**1.25,.18,1.06)[...,None]
rg=np.random.default_rng(5)
def grain(k): 
    n=rg.normal(0,1,(H//2+40,W//2+40)).astype(np.float32); im=Image.fromarray(n,mode='F').resize((W+80,H+80),Image.BICUBIC); return np.asarray(im)
GR=[grain(i) for i in range(6)]
# бумага-карандаш: тонкая диагональная штриховка, статичная на план
def pencil(seed):
    r=np.random.default_rng(seed); n=Image.fromarray(r.normal(0,1,(H//2+300,W//2+300)).astype(np.float32),mode='F').rotate(38,Image.BICUBIC); a=np.asarray(n)[150:150+H//2,150:150+W//2]; k=np.ones(9)/9
    a=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),1,np.asarray(Image.fromarray(a).rotate(0))); return np.array(Image.fromarray(a.astype(np.float32),mode="F").resize((W,H),Image.BICUBIC))
PEN=pencil(3); PEN/=PEN.std()
GRADE=dict(h1=dict(gain=1.06),h2=dict(gain=1.04),h3=dict(gain=1.06),bed1=dict(gain=1.10),r3=dict(gain=1.25,lift=.010),roul=dict(sat=.95,con=1.08,gain=1.22,lift=.004),clk=dict(gain=1.30,lift=.006),bed2=dict(gain=1.08),r2=dict(gain=1.20,lift=.004),k1=dict(gain=1.30,lift=.006),k2=dict(gain=1.14),k3=dict(gain=1.08),n1=dict(gain=1.10),n2=dict(gain=1.08),p1=dict(gain=1.08),p3=dict(gain=1.22,lift=.004),d1=dict(gain=1.12),d2=dict(gain=1.10),e5=dict(sat=.96),e8=dict(gain=1.12),e9=dict(gain=1.06),lift=dict(gain=1.12),speaker=dict(gain=1.10))
DUST={'bed1','k2','k3','t1','t5','d1','e8','k1','n1'}; CDUST={'a1','a2','a0','a4'}
EMB=dict(roul=20,r2=22,r3=26,e2=18,e1=18); FOG=dict(r3=.05,n1=.08,n3=.06,t1=.05,a2=.10)
SNOW=dict(a0=26,a1=46,a2=46)
FROST=dict(a0=(.0,.09),a1=(.075,.06),a2=(.06,.035))
_fr=None
def frost(am,seed):
    global _fr
    if _fr is None:
        A=np.asarray(Image.open(D+'/tex/frostw.png').convert('RGBA').resize((1920,1920),Image.LANCZOS),np.float32)/255; A=A[:,420:1500]; n=np.random.default_rng(4).normal(0,1,(26,15)).astype(np.float32); n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
        e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)*.80)/W+n*.030; _fr=(A[...,:3].mean(2)*.35+.65,A[...,3],e)
    c,al,e=_fr; m=np.clip((am-e)/.085,0,1); return (np.clip(m*(.30+.95*al),0,.94)[...,None],c[...,None])
RAIN={}
def dots(kind,name,t,n,seed):
    o=Image.new('L',(W//2,H//2),0); d=ImageDraw.Draw(o); r=random.Random(seed)
    for i in range(n):
        x,y,z,p=r.random(),r.random(),r.random(),r.random()*6.28
        if kind=='snow': v=.22+.55*z; yy_=((y+t*v)%1.1-.05)*H/2; xx_=((x+.03*math.sin(t*1.7+p)+t*(.05+.08*z))%1.1-.05)*W/2; q=.8+3.6*z**3; a=int(110+130*z)
        elif kind=='emb': v=.10+.30*z; yy_=((y-t*v)%1.05)*H/2; xx_=((x+.05*math.sin(t*1.4+p)+.03*math.sin(t*3.1+p*2))%1)*W/2; q=.7+2.4*z**2; a=int((90+165*z)*(.65+.35*math.sin(t*7+p*3)))
        else: yy_=((y-t*.02*(.4+z)+.02*math.sin(t*.8+p))%1)*H/2; xx_=((x+.025*math.sin(t*.6+p*2))%1)*W/2; q=.5+1.3*z**2; a=int((40+90*z)*(.6+.4*math.sin(t*1.5+p)))
        d.ellipse([xx_-q,yy_-q,xx_+q,yy_+q],fill=a)
    return o.filter(ImageFilter.GaussianBlur(1.1)).resize((W,H),Image.BILINEAR)
FLASH=dict(h2=((255,60,40),.22),h3=((0,0,0),.30),clk=((0,0,0),.25),k1=((0,0,0),.55),k2=((255,170,70),.45),smash=((255,255,255),.35),k3=((0,0,0),.30),a1=((230,245,255),.75),a2=((255,255,255),.25),shootd=((255,255,255),.40),a4=((255,160,80),.35),n1=((0,0,0),.45),n2=((255,255,255),.22),p1=((0,0,0),.45),p2=((255,255,255),.30),p3=((0,0,0),.25),t1=((0,0,0),.40),lift=((120,255,180),.45),speaker=((255,40,26),.40),t4=((120,255,180),.30),t5=((0,0,0),.35),d1=((0,0,0),.55),d2=((255,40,60),.40),mos=((255,240,210),.45),e1=((255,40,26),.40),e2=((0,0,0),.25),e4=((255,255,255),.95),e5=((255,30,20),.40),e7=((0,0,0),.45),e8=((255,255,255),.22),e9=((0,0,0),.35))
WHIP={'k3','a0','p3','e1','e3','t4'}
CALM={'roul','r2','r3','bed2','feed','e9','e7'}
EV=dict(stop=T0_('roul')+RS,five=ph('Сбежали пятеро'),five2=ph('Сбежали пятеро')+.36,esc=ph('Сбежали',0,1),all=ph('все.'),light=ph('И на кухне')+.70,smash=T0_('smash')+.46,cup=ph('твоя'),cof=ph('Кофе нельзя'),slp=ph('Спать нельзя'),b1=BLINK['h1'],b2=BLINK['h2'],b3=BLINK['n1'],b4=BLINK['n2'],led=T0_('p1')+.34,door=ph('открыть дверь'),cane=ph('С его')+1.14,slab=ph('плита'),liftd=T0_('lift')+.10,war=ph('И началась')+.30,crack=ph('Открыть нельзя',1)-.36,tim=ph('нельзя.')-.10,hand=ph('И тут',1)-.62,dom=ph('Домициан'),turn=ph('Он был',1)-.35,run=ph('Бежать'),phone=T0_('e3')+.40,freeze=ph('и они')-.02,one=ph('один процент'),post=ph('выложить')-.04,done=ph('выложить')+.91,look=ph('Теперь')+.62,qin=FLK[3]+.46,off=END-.30)
# туман: мягкий шум, ползёт
_fg=np.random.default_rng(9).normal(0,1,(24,40)).astype(np.float32); _fg=cv2.resize(np.concatenate([_fg,_fg[:,:8]],1),(W*3,H//2),interpolation=cv2.INTER_CUBIC); _fg=np.clip((_fg-_fg.min())/(_fg.max()-_fg.min())*1.5-.45,0,1); _fm=np.clip((np.arange(H//2)/(H//2)-.30)/.45,0,1)[:,None]**1.3
def fog(t,seed):
    a=int((t*46+seed*311)%(W*3-W)); b=int((t*-27+seed*177)%(W*3-W)); return cv2.resize((_fg[:,a:a+W]*.6+_fg[::-1,b:b+W]*.5)*_fm,(W,H))
# дождь: три слоя косых штрихов + всплески внизу
def rain(t,k,seed):
    o=np.zeros((H//2,W//2),np.uint8)
    for lay,(n,L,v,w,a) in enumerate(((150,34,1.9,1,70),(80,62,2.6,1,120),(int(26*k),120,3.6,2,150))):
        r=np.random.default_rng(seed*10+lay); X=r.random(n)*1.3; Y=r.random(n); S=.85+.3*r.random(n); T=t*v*S+Y; y=(T%1.2-.1)*H/2; jx=(np.floor(T/1.2)*.377)%1.3; x=((X+jx)%1.3-.05)*W/2-(T%1.2)*.16*W/2
        for q,p,s_ in zip(x,y,S): cv2.line(o,(int(q*8),int(p*8)),(int((q-L*.13)*8),int((p+L)*8)),int(a*s_),w,cv2.LINE_AA,3)
    r=np.random.default_rng(seed+77)
    for i in range(int(34*k)):
        c=r.random()*.4; T=t*3.2+r.random(); g=T%1; rr=np.random.default_rng(int(T)*97+i); x=rr.random()*W/2; y=(.66+.33*rr.random())*H/2; q=(2+9*g)*(.5+y/(H/2)); cv2.ellipse(o,(int(x),int(y)),(int(q),max(1,int(q*.32))),0,0,360,int(120*(1-g)),1,cv2.LINE_AA)
    return cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)[...,None]/255
SHK=((.02,9,7),(EV['b1']+.07,13,7),(EV['b2']+.07,20,6),(EV['stop'],12,6),(EV['five'],8,8),(EV['esc'],7,8),(EV['all'],14,6),(EV['light'],6,9),(EV['smash'],18,6),(EV['cof'],10,8),(EV['slp'],10,8),(EV['b3']+.07,11,7),(EV['b4']+.07,18,6),(EV['door']+.03,9,8),(EV['cane'],6,9),(EV['slab'],11,7),(EV['war'],14,6),(EV['crack'],13,7),(EV['tim'],12,7),(EV['hand'],8,9),(EV['dom'],10,7),(EV['turn'],8,8),(EV['run'],12,7),(EV['freeze'],12,8),(EV['one'],8,8),(EV['post'],7,9),(EV['done'],8,8),(EV['look'],5,8))+tuple((x+.05,9+4*i,7) for i,x in enumerate(FLK))
STILL=len(sys.argv)>1 and sys.argv[1]=='still'
HAZE={}
def shot_at(f):
    for a,b,c in M:
        fa,fb=round(b*FPS),round(c*FPS)
        if fa<=f<fb: return a,f-fa,fb-fa
    a,b,c=M[-1]; return a,round(c*FPS)-round(b*FPS)-1,round(c*FPS)-round(b*FPS)
@functools.lru_cache(12)
def raw(p): return cv2.imread(p)
TODO={m[0]:todo(m[0]) for m in M}; DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _gx,_gy=np.meshgrid(np.arange(720,dtype=np.float32),np.arange(1280,dtype=np.float32))
def load(fr,name,k,n):
    # готовый кадр или кадр посередине между соседями (по оптическому потоку)
    import bisect; L=TODO[name]; i=bisect.bisect_left(L,k); g=lambda q: raw(f'{fr}/{name}/{q:04d}.jpg')
    if L[i]==k: a=g(k)
    else:
        A,B=g(L[i-1]),g(L[i]); u=(k-L[i-1])/(L[i]-L[i-1]); h=lambda q: cv2.cvtColor(cv2.resize(q,(360,640),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); a1,b1=h(A),h(B); S=lambda f: cv2.resize(f,(720,1280))*2
        fab,fba=S(DIS.calc(a1,b1,None)),S(DIS.calc(b1,a1,None)); wa=cv2.remap(A,_gx-fab[...,0]*u,_gy-fab[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); wb=cv2.remap(B,_gx-fba[...,0]*(1-u),_gy-fba[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        a=np.clip(wa*(1-u)+wb*u,0,255).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
# ---------- вставки из прошлых серий и лента ----------
import bisect
INS=dict(smash=('murad','smash',0,99),shootd=('anna','shootd',0,135),lift=('timur','lift',0,86),speaker=('timur','speaker',0,84),mos=('domi','mos',40,290))
FEED=[('pavel','you'),('napo','bed' if 0 else 'eye'),('qin','faces'),('anna','eyes'),('timur','hand3'),('mbappe','red'),('domi','smile')]
@functools.lru_cache(64)
def flist(ep,sh): return sorted(int(x[:4]) for x in os.listdir(f'{D}/../{ep}/frames/{sh}') if x.endswith('.jpg') and x[:4].isdigit())
def flow_(A,B,u):
    h=lambda q: cv2.cvtColor(cv2.resize(q,(360,640),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); a1,b1=h(A),h(B); S=lambda f: cv2.resize(f,(720,1280))*2; fab,fba=S(DIS.calc(a1,b1,None)),S(DIS.calc(b1,a1,None))
    wa=cv2.remap(A,_gx-fab[...,0]*u,_gy-fab[...,1]*u,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); wb=cv2.remap(B,_gx-fba[...,0]*(1-u),_gy-fba[...,1]*(1-u),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return np.clip(wa*(1-u)+wb*u,0,255).astype(np.uint8)
def old(ep,sh,x):   # кадр прошлой серии с дробным номером
    L=flist(ep,sh); x=max(L[0],min(L[-1],x)); i=bisect.bisect_right(L,x)-1; a=raw(f'{D}/../{ep}/frames/{sh}/{L[i]:04d}.jpg')
    if i+1<len(L):
        u=(x-L[i])/(L[i+1]-L[i])
        if u>.08: b=raw(f'{D}/../{ep}/frames/{sh}/{L[i+1]:04d}.jpg'); a=b if u>.92 else flow_(a,b,u)
    return Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB))
def feedim(u):   # лента: быстрое листание прошлых серий
    n=len(FEED); p=(n-1)*(u*u*(3-2*u)*.55+u*.45); i=int(p); v=p-i; v=v*v*(3-2*v); g=lambda j: np.asarray(old(*FEED[min(j,n-1)],30),np.uint8); a=np.concatenate([g(i),g(i+1)],0); y=int(v*1280); o=a[y:y+1280]; sp=abs(6*v*(1-v))*(n-1)/ (T1_('feed')-T0_('feed'))/FPS*1280*.55; L=int(min(150,sp/2))
    if L>3: c=np.cumsum(np.concatenate([np.repeat(o[:1],L,0),o,np.repeat(o[-1:],L,0)],0).astype(np.float32),0); o=((c[2*L:]-c[:-2*L])/(2*L))[:1280].clip(0,255).astype(np.uint8)
    return Image.fromarray(o)
T1_=lambda n:[c for a,b,c in M if a==n][0]
def insert_(name,k,n):
    if name=='feed': return feedim(k/max(1,n-1))
    ep,sh,a,b=INS[name]; return old(ep,sh,a+(b-a)*k/max(1,n-1))
# ---------- заряд, время и семь значков ----------
BV=[(-9,1),(T0_('bed1'),9),(EV['five'],8),(EV['all'],7),(T0_('k2'),6),(T0_('a1'),5),(T0_('n1'),4),(T0_('p1'),3),(T0_('t1'),3),(T0_('t5'),2),(EV['freeze'],1),(T0_('e5')-.0,1),(T0_('e9'),1),(EV['off'],0)]
WHO=[('MU',T0_('k2')+.45,'#ff9a3c'),('AN',ph('Императрица')+.10,'#70c0ff'),('NA',ph('В коридоре')+.55,'#8fa4ff'),('PA',ph('Приказ Павла')+.55,'#dfe8ff'),('TI',ph('плита')+.35,'#50e898'),('DO',EV['dom']+.05,'#c86aff'),('QI',EV['qin'],'#ff3a30')]
HUDON=lambda t: t>=T0_('bed1')
RECON=lambda t: t<T0_('bed1') or T0_('e4')<=t<T0_('e5') or t>=T0_('e7')
hx=lambda c:tuple(int(c[i:i+2],16) for i in(1,3,5))
def batimg(v,red):
    k=('B',v,red)
    if k in _c: return _c[k]
    q=3; o=Image.new('RGBA',(330*q,110*q),(0,0,0,0)); d=ImageDraw.Draw(o); col=(255,58,44) if red else (255,255,255); d.rounded_rectangle([18*q,26*q,128*q,84*q],14*q,fill=(14,8,10,235)); d.rounded_rectangle([24*q,32*q,122*q,78*q],10*q,outline=col+(255,),width=6*q); d.rounded_rectangle([126*q,44*q,138*q,66*q],4*q,fill=col+(255,)); w=max(8,int(80*v/12)); v and d.rounded_rectangle([33*q,41*q,(33+w)*q,69*q],5*q,fill=col+(255,)); d.text((154*q,55*q),f'{v} %',font=F('Montserrat',54*q,900),fill=col+(255,),stroke_width=6*q,stroke_fill=(14,8,10,255),anchor='lm'); o=o.resize((330,110),Image.LANCZOS); _c[k]=o; return o
def icon(key,on):
    k=('I',key,on)
    if k in _c: return _c[k]
    q=3; S_=132; o=Image.new('RGBA',(S_*q,S_*q),(0,0,0,0)); d=ImageDraw.Draw(o); c=S_*q//2; R=56*q; d.ellipse([c-R-6*q,c-R-6*q,c+R+6*q,c+R+6*q],fill=(14,8,10,255))
    if on:
        col=hx(dict((a,b) for a,_,b in WHO)[key]); d.ellipse([c-R,c-R,c+R,c+R],fill=(255,206,70,255)); r=R-6*q; d.ellipse([c-r,c-r,c+r,c+r],fill=tuple(int(x*.55) for x in col)+(255,)); f=Image.open(f'{D}/tex/ic_{key}.png').convert('RGBA'); f=f.resize((2*r+12*q,2*r+12*q),Image.LANCZOS); m=Image.new('L',f.size,0); ImageDraw.Draw(m).ellipse([6*q,6*q,2*r+6*q,2*r+6*q],fill=255); f.putalpha(ImageChops.multiply(f.getchannel('A'),m)); o.alpha_composite(f,(c-r-6*q,c-r-6*q))
    else: d.ellipse([c-R,c-R,c+R,c+R],fill=(120,112,124,255)); d.ellipse([c-R+6*q,c-R+6*q,c+R-6*q,c+R-6*q],fill=(44,38,48,255)); d.text((c,c+2*q),'?',font=F('Montserrat',70*q,900),fill=(214,206,216,255),anchor='mm')
    o=o.resize((S_,S_),Image.LANCZOS); _c[k]=o; return o
def _hsh():
    if 'HS' not in _c: a=np.zeros((400,W,4),np.uint8); a[...,3]=(135*np.clip(1-(np.arange(400)/400),0,1)**1.1).astype(np.uint8)[:,None]; _c['HS']=Image.fromarray(a,'RGBA')
    return _c['HS']
def hud(im,t):
    v,t0=[(b,a) for a,b in BV if t>=a][-1]; red=v<=1; f=math.exp(-(t-t0)*5) if t0>0 else 0; bl=.55+.45*math.cos(t*9) if red else 1
    put(im,_hsh(),W/2,200,1,1)
    if HUDON(t):
        put(im,batimg(v,red),W-196,170,1+.22*f,bl if red else 1); put(im,title(f"03:0{0 if t<T0_('k1') else 3 if t<T0_('p1') else 5 if t<T0_('e4') else 7}",'Montserrat',60,(255,255,255),None,0,8),178,170,1,1)
        T=EV['all']+.20
        if t>=T:
            for i,(k,ti,_) in enumerate(WHO):
                on=t>=ti; a=T+.05*i; q=bk(t,a,a+.18,2.0)
                if t<a: continue
                z=.4+.6*q; 
                if on: u=t-ti; z*=1+.75*math.exp(-u*7)*math.cos(u*20)*(u<.8); 
                y=306+(4*math.sin(t*5+i) if k=='QI' and not on and t>T0_('e7') else 0); x=W/2+(i-3)*138
                if on and t-ti<.45: R=int(60+150*ss(t-ti,0,.45)); ImageDraw.Draw(im,'RGBA').ellipse([x-R,y-R,x+R,y+R],outline=(255,220,90,int(220*(1-(t-ti)/.45))),width=9)
                put(im,icon(k,on),x,y,z,1)
    if RECON(t):
        d=ImageDraw.Draw(im,'RGBA'); L=74; m=44; y0_=(392 if HUDON(t) else 250); y1_=H-250
        for x,y,sx,sy in((m,y0_,1,1),(W-m,y0_,-1,1),(m,y1_,1,-1),(W-m,y1_,-1,-1)):
            for w_,c in((13,(10,6,8,200)),(7,(255,255,255,235))): d.line([(x,y+sy*L),(x,y),(x+sx*L,y)],fill=c,width=w_,joint='curve')
        if not HUDON(t): put(im,batimg(1,True),W-196,170,1,bl); 
        x,y=(150,170) if not HUDON(t) else (150,y0_+58)
        if math.sin(t*7.2)>-.45: d.ellipse([x-66,y-19,x-28,y+19],fill=(255,44,38,255),outline=(10,6,8,255),width=4)
        put(im,title('REC','Montserrat',56,(255,255,255),None,1,8),x+42,y,1,1)
# ---------- таблички правил ----------
RL=[(1,'НЕ ПЕЙ КОФЕ',EV['cup']-.02,T1_('k3'),1190),(2,'НЕ ЗАСЫПАЙ',ph('У неё')+.95,T1_('shootd'),1500),(3,'НЕ ТЕРЯЙ ИЗ ВИДУ',ph('Его нельзя')+.10,T1_('n2'),470),(4,'НЕ СПОРЬ С ПРИКАЗОМ',ph('С его')+.10,T1_('p3'),470),(5,'НЕ ОТКРЫВАЙ',ph('Её открыли')+.25,T1_('lift'),1500),(6,'ОН ДОБРЫЙ? БЕГИ',ph('Он был')+.10,T1_('mos'),1500),(7,'НЕ ЛИСТАЙ',ph('И пока он')+.10,T1_('e8'),470)]
def plate(n,tx):
    k=('P',n)
    if k in _c: return _c[k]
    q=2; f=F('RussoOne-Regular',76*q); f2=F('Oswald',42*q); w=int(f.getlength(tx)/q)+96; h=172; o=Image.new('RGBA',((w+60)*q,(h+60)*q),(0,0,0,0)); g=Image.new('RGBA',o.size,(0,0,0,0)); d=ImageDraw.Draw(g); d.rounded_rectangle([30*q,38*q,(30+w)*q,(38+h)*q],26*q,fill=(0,0,0,200)); o.alpha_composite(g.filter(ImageFilter.GaussianBlur(10*q))); d=ImageDraw.Draw(o); d.rounded_rectangle([30*q,30*q,(30+w)*q,(30+h)*q],26*q,fill=(16,8,10,255)); d.rounded_rectangle([38*q,38*q,(22+w)*q,(22+h)*q],20*q,fill=(206,30,28,255)); d.rounded_rectangle([38*q,38*q,(22+w)*q,(88)*q],20*q,fill=(150,16,20,255)); d.rectangle([38*q,70*q,(22+w)*q,88*q],fill=(150,16,20,255)); d.text(((30+w/2)*q,63*q),f'ПРАВИЛО {n}',font=f2,fill=(255,214,92,255),anchor='mm'); d.text(((30+w/2)*q,140*q),tx,font=f,fill=(255,255,255,255),stroke_width=5*q,stroke_fill=(16,8,10,255),anchor='mm'); o=o.resize((w+60,h+60),Image.LANCZOS)
    if o.width>1000: o=o.resize((1000,int(o.height*1000/o.width)),Image.LANCZOS)
    _c[k]=o; return o
def crossed(kind):   # кружка или кровать под запретом
    k=('X',kind)
    if k in _c: return _c[k]
    q=3; o=Image.new('RGBA',(300*q,300*q),(0,0,0,0)); d=ImageDraw.Draw(o); B=(16,8,10,255); E_=lambda a,b,c,e:[a*q,b*q,c*q,e*q]; d.ellipse(E_(18,18,282,282),fill=B); d.ellipse(E_(28,28,272,272),fill=(255,255,255,255))
    if kind=='cup': d.rounded_rectangle(E_(88,112,184,206),16*q,fill=B); d.arc(E_(160,126,222,186),-90,90,fill=B,width=13*q); [d.line([((x+6*math.sin(j*.9))*q,(100-j*5)*q) for j in range(9)],fill=B,width=8*q,joint='curve') for x in(112,136,160)]
    else: d.rounded_rectangle(E_(70,150,230,186),6*q,fill=B); d.rectangle(E_(70,96,82,212),fill=B); d.rectangle(E_(218,150,230,212),fill=B); d.ellipse(E_(88,118,126,152),fill=B); d.rounded_rectangle(E_(128,122,226,156),14*q,fill=B)
    d.ellipse(E_(28,28,272,272),outline=(226,34,30,255),width=26*q); d.line([(66*q,66*q),(234*q,234*q)],fill=(226,34,30,255),width=26*q); o=o.resize((300,300),Image.LANCZOS); _c[k]=o; return o
def lids(im,t):   # веки: закрылись, миг темноты, открылись
    c=0
    for b in BLINK.values(): c=max(c,ss(t,b-.085,b-.012)*(1-ss(t,b+.045,b+.17)))
    if abs(t-T0_('bed1'))<.3: b=T0_('bed1'); c=max(c,ss(t,b-.09,b-.012)*(1-ss(t,b+.05,b+.24)))
    if c<=.003: return im
    q=(xx/W-.5); up=H*(.62*c)-(1-c)*30-q*q*340*(1-c)*1.0+q*q*180*c; dn=H*(1-.40*c)+(1-c)*30+q*q*200*(1-c); m=np.clip(np.maximum(up-yy,yy-dn)/26+.5,0,1)[...,None]; e=np.exp(-((np.maximum(up-yy,yy-dn)-6)/22)**2)[...,None]; a=np.asarray(im,np.float32); sk=np.array([20,9,12],np.float32); return Image.fromarray((a*(1-m)*(1-.35*c)+sk*m+e*np.array([60,26,22],np.float32)*c).clip(0,255).astype(np.uint8))
def overlays(im,name,lt,t,n):
    e=n/FPS; o=1-ss(lt,e-.10,e-.01)
    if name in('h1',):
        for tx,t0,c,z_,y in(('НЕ',.04,(255,255,255),230,1290),('ЛИСТАЙ',.20,(255,44,38),250,1510)):
            if t>=t0: q=bk(t,t0,t0+.13,1.7); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,10),4,15),W/2+7*math.sin(t*66)*math.exp(-(t-t0)*5),y,(1.5-.5*q)+.04*(t-t0),cl((t-t0)/.03+.4)*o)
    if name=='r2' and t>=EV['five']-.02:
        for tx,t0,c,z_,y in(('СБЕЖАЛИ',EV['five']-.02,(255,255,255),190,1330),('ПЯТЕРО',EV['five2'],(255,206,70),210,1530)):
            if t>=t0: q=bk(t,t0,t0+.15,1.7); put(im,title(tx,'RussoOne-Regular',z_,c,(150,10,0),4,14),W/2,y,1.5-.5*q,cl((t-t0)/.04)*o)
    if name=='r3' and t>=EV['esc']-.02:
        for tx,t0,c,z_,y in(('СБЕЖАЛИ',EV['esc']-.02,(255,255,255),168,910),('ВСЕ',EV['all']-.02,(255,44,38),400,1180)):
            if t>=t0: q=bk(t,t0,t0+.16,1.7); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,0),6,17),W/2+8*math.sin(t*66)*math.exp(-(t-t0)*4),y,(1.6-.6*q)+.03*(t-t0),cl((t-t0)/.04)*o)
    TT=dict(smash='СТАМБУЛ, 1633',lift='САМАРКАНД, 1941',mos='РИМ, I ВЕК')
    if name in TT: q=bk(lt,.03,.18,1.6); put(im,title(TT[name],'Oswald',92,(255,255,255),(40,16,0),6,9),W/2,464,1.3-.3*q,cl(lt/.08)*o)
    if name=='speaker': q=bk(t,EV['war']-.02,EV['war']+.14,1.6); t>=EV['war']-.02 and put(im,title('22 ИЮНЯ 1941','RussoOne-Regular',120,(255,58,44),(150,10,0),3,12),W/2,470,1.4-.4*q,cl((t-EV['war'])/.06+.3)*o)
    if name=='shootd': q=bk(lt,.03,.18,1.6); put(im,title('ПЕТЕРБУРГ, 1740','Oswald',92,(255,255,255),(10,20,50),6,9),W/2,464,1.3-.3*q,cl(lt/.08)*o)
    if name=='a4':
        for kd,t0,x in(('cup',EV['cof'],250),('bed',EV['slp'],W-250)):
            if t>=t0: q=bk(t,t0,t0+.16,2.2); put(im,crossed(kd),x,1190,(1.7-.7*q)*(1+.03*math.sin(t*9)),cl((t-t0)/.05)*o,10*math.exp(-(t-t0)*6)*math.sin((t-t0)*30))
    for n_,tx,t0,t1,y in RL:
        if t0<=t<t1: q=bk(t,t0,t0+.18,1.9); o_=1-ss(t,t1-.12,t1-.01); put(im,plate(n_,tx),W/2,y,(.5+.5*q),cl((t-t0)/.05)*o_)
SWIPE={'feed','roul','r2','r3'}
def compose(f,frdir=None):
    name,k,n=shot_at(f)
    if name in SWIPE and k<14:
        q=(k+1)/14; q=1-(1-q)**3; A,B=compose_(f-k-1,frdir),compose_(f,frdir); y=int(round(q*H)); o=np.concatenate([np.asarray(A),np.asarray(B)],0)[y:y+H]; sp=3*(1-(k+1)/14)**2/14*H; L=int(min(110,sp/2))
        if L>3: c=np.cumsum(np.concatenate([np.repeat(o[:1],L,0),o,np.repeat(o[-1:],L,0)],0).astype(np.float32),0); o=((c[2*L:]-c[:-2*L])/(2*L))[:H].clip(0,255).astype(np.uint8)
        return Image.fromarray(o)
    return compose_(f,frdir)
def compose_(f,frdir=None):
    t=f/FPS; name,k,n=shot_at(f); lt=k/FPS; fr=frdir or os.environ.get('FR',D+'/frames'); p=f'{fr}/{name}/{k:04d}.jpg'
    im=None
    if name in VIRT: im=insert_(name,k,n)
    elif not STILL: im=load(fr,name,k,n)
    elif not os.path.exists(p):
        import glob; L=sorted(glob.glob(f'{fr}/{name}/0*.jpg'),key=lambda q:abs(int(q[-8:-4])-k)) or sorted(glob.glob(f'/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_{name}_[0-9][0-9].jpg'),key=lambda q:abs(int(q[-6:-4])/100-k/n)) or sorted(glob.glob('/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_h1_*.jpg')); p=L[0]
    if im is None: im=Image.open(p).convert('RGB')
    G=GRADE.get(name,{}); z=1.035; dx=dy=0
    if 'shake' in G: s=G['shake']; dx=s*(math.sin(t*61)+.6*math.sin(t*97+1)); dy=s*(math.cos(t*53)+.6*math.sin(t*83)); z=1.05
    for q0,am,dc in SHK:
        if 0<=t-q0<1.2: q=am*math.exp(-(t-q0)*dc); dx+=q*math.sin((t-q0)*58); dy+=q*math.cos((t-q0)*47)
    if 'punch' in G: q=math.exp(-abs(lt-.10)*14)*(lt>=.07); z+=.035*q; dy+=14*q*math.sin(lt*90)
    # лёгкий толчок на склейке
    z+=.042*math.exp(-lt*8)*(name not in CALM)
    w0,h0=im.size; cw,ch=w0/z,h0/z; x0=(w0-cw)/2+dx*w0/W; y0=(h0-ch)/2+dy*w0/W; im=im.resize((W,H),Image.LANCZOS,box=(max(0,x0),max(0,y0),min(w0,x0+cw),min(h0,y0+ch)))
    im=im.filter(ImageFilter.UnsharpMask(2.2,55,2))
    if name in HAZE:
        am,y0_,y1_=HAZE[name]; Y=np.arange(H,dtype=np.float32)[:,None]; w=np.clip((Y-y0_)/220,0,1)*np.clip((y1_-Y)/220,0,1); mx=np.arange(W,dtype=np.float32)[None]+w*am*(np.sin(Y*.045-t*7)+.6*np.sin(Y*.083-t*11+1)); im=Image.fromarray(cv2.remap(np.asarray(im),np.broadcast_to(mx,(H,W)).astype(np.float32),np.broadcast_to(Y,(H,W)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
    if name in WHIP and k<7:
        a=np.asarray(im,np.float32); L=(120,88,60,38,22,12,5)[k]; c=np.cumsum(np.concatenate([np.repeat(a[:,:1],L,1),a,np.repeat(a[:,-1:],L,1)],1),1); a=(c[:,2*L:]-c[:,:-2*L])/(2*L); im=Image.fromarray(a[:,:W].clip(0,255).astype(np.uint8))
    a=np.asarray(im,np.float32)/255
    # цвет: подъём теней, спад насыщенности, тёплый свет / холодная тень
    a=np.clip(a*G.get('gain',1.0),0,None)+G.get('lift',.0); lum=(a@np.array([.3,.59,.11],np.float32))[...,None]; sat=G.get('sat',.98); a=lum+(a-lum)*sat; a=np.clip(a,0,1)**.84; a=.012+a*.99; a=a+(np.array([-.012,.0,.020],np.float32))*(1-lum)**3+(np.array([.012,.004,-.010],np.float32))*lum
    a=a*(1+.030*PEN[...,None]*(.35+.65*(1-lum)))          # карандашная фактура
    if name in FOG: s=fog(t,len(name))[...,None]*FOG[name]; a=a+(np.array([.42,.50,.66])-a)*s
    if name in EMB: s=np.asarray(dots('emb',name,t,EMB[name],len(name)*7),np.float32)[...,None]/255; a=a+np.array([1.0,.52,.14])*s*1.1
    if name in DUST: s=np.asarray(dots('dust',name,t,46,len(name)*11+3),np.float32)[...,None]/255; a=a+np.array([1,.9,.72])*s*.30
    if name in CDUST: s=np.asarray(dots('dust',name,t,40,len(name)*11+3),np.float32)[...,None]/255; a=a+np.array([.72,.88,1.0])*s*.34
    if name in SNOW: s=np.asarray(dots('snow',name,t*(2.6 if name=='cold3' else 1),SNOW[name],len(name)*13),np.float32)[...,None]/255; a=a+(np.array([.90,.95,1.0])-a)*s*.62
    if name in FROST:
        f0,f1=FROST[name]; q=f0+(f1-f0)*(ss(lt,.10,.95) if name=='warm' else ss(lt,1.1,2.3) if name=='last' else k/n); 
        if q>.004: m,c=frost(q,0); a=a*(1-m)+c*np.array([.80,.90,1.0],np.float32)*(.62 if name in('last','cold3','whisp') else 1)*m
    rd=G.get('red',0)
    if rd: q=rd*(ss(lt,.6,1.9) if name=='smile' else 1); a=a*(1-q*np.array([.0,.55,.62]))+q*np.array([.05,0,0])
    g_=f//2; a=a*VIG; g=GR[g_%6]; ox,oy=(g_*37)%79,(g_*53)%79; a=a+g[oy:oy+H,ox:ox+W,None]*.017
    if name in FLASH:
        c,s=FLASH[name]; q=s*max(0,1-k/(18 if c!=(0,0,0) else 14))**1.6
        if q>0: a=a*(1-q)+np.array(c,np.float32)/255*q
    for i,x in enumerate(FLK):   # лампа моргает: темно ровно в момент прыжка
        if name=='e9' and -.085<t-x<.10: q=(1 if -.034<t-x<.034 else .55 if (int(t*60)%3) else .1); a=a*(1-.93*q)
    if t>=EV['off']:   # батарея села: экран схлопывается в полоску
        u=(t-EV['off'])/(END-EV['off']); h_=max(.004,(1-ss(u,0,.42))) if u<.75 else 0; w_=1-ss(u,.40,.72); m=np.clip((h_*.5-np.abs(yy/H-.46))*H/6,0,1)*np.clip((w_*.5-np.abs(xx/W-.5))*W/14,0,1) if h_ else np.zeros((H,W),np.float32); a=(a+ss(u,.0,.42)*np.array([.85,.92,1.0],np.float32))*m[...,None]
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    im=lids(im,t)
    if t<EV['off']: hud(im,t); overlays(im,name,lt,t,n)
    if t<75.3:
        for a0,b0,ws in CAP:
            if a0<=t<b0: q=bk(t,a0-.01,a0+.13,2.4); put(im,capimg(ws),W/2,CAPY.get(name,1430),.72+.28*q,cl((t-a0)/.035+.35)); break
    return im
def roul(im,t):
    d=ImageDraw.Draw(im,'RGBA'); b=EV['stop']; T=T0_('roul'); o=1-ss(t,b+.05,b+.25); x=W/2; j=6*math.sin(t*50)*(t<b-.1)*(1-(t-T)/RS)
    if o>0: put(im,title('ДЕНЬ ИЗ ИСТОРИИ','RussoOne-Regular',92,(255,46,40),(150,0,0),4),W/2,330,1+.008*math.sin(t*5),o); A=int(255*o); d.line([(x,440),(x,1530)],fill=(255,206,40,int(60*o)),width=22); d.line([(x,440),(x,1530)],fill=(255,212,52,A),width=5); d.polygon([(x-36+j,410),(x+36+j,410),(x,482)],fill=(255,212,52,A),outline=(20,10,0,A)); d.polygon([(x-36-j,1560),(x+36-j,1560),(x,1490)],fill=(255,212,52,A),outline=(20,10,0,A))
pi=math.pi
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=[float(x) for x in sys.argv[2].split(',')]; c=min(len(L),6); s=.42; O=Image.new('RGB',(int(W*s)*c,int(H*s)*(-(-len(L)//c))))
        for i,t in enumerate(L): O.paste(compose(round(t*FPS)).resize((int(W*s),int(H*s)),Image.LANCZOS),(i%c*int(W*s),i//c*int(H*s)))
        O.save(sys.argv[3],quality=92)
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(compose(f).tobytes())
        p.stdin.close(); p.wait(); print('OK',a,b)
