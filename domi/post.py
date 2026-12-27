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
RED=set('плита плита. конец иглой зеркальными спиной казнили добрый беги чёрные чёрный чёрная тени мёртвых смерти живы чужие стук солдат серебряная подарок тень пятый шестой врёт имя его глаза улыбаешься твоя твоё повязкой'.split()); REDT={(8.94,9.95)}; NOTRED={(.7,1.2),(23.9,24.8),(47.4,48.0)}
isred=lambda w: (norm(w[0]) in RED and not any(a<=w[1]<b for a,b in NOTRED)) or any(a<=w[1]<b for a,b in REDT)
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(roul=1640,stars=1700,silver=1670,kind=1670,stay=1650,name=1640,sold=1660,hands=1660,slab2=1690,hk3=1690)
def norm(w): return w.lower().strip('.,!?:—…«»')
i=0
while i<len(WD):
    if any(a<=WD[i][1]<b for a,b in((6.95,7.6),(21.05,22.6),(37.8,41.1),(41.5,42.1),(53.7,54.7))): i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0].rstrip('»')[-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0].rstrip('»')[-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').replace('«','').replace('»','').strip('.,—').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=86.05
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
    f=F(font,size); adv=lambda f:sum(f.getlength(c)+sp for c in t)-sp
    while adv(f)>maxw: size-=4; f=F(font,size)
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
GRADE=dict(hk1=dict(gain=1.35),hk2=dict(gain=1.4),roul=dict(sat=.92,con=1.08),mos=dict(sat=1.06),stars=dict(sat=1.08),dgrin=dict(red=.16),run2=dict(shake=1.4),last=dict(lift=.004),his=dict(sat=.94),slab2=dict(sat=.94),week=dict(lift=.006),fly=dict(sat=1.0))
DUST={'hk1','hk2','hk3','walls','row','yours','name','food','eat','death','stay','band','nameon','looks','mir','with','ch1'}; CDUST=set()
EMB=dict(dgrin=26,over=18,enter=22,smile=20,last=24); FOG=dict(night=.10,shad=.10,dead=.10,lit=.10,sold=.12,hands=.10,over=.05,enter=.05)
SNOW={}
FROST={}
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
FLASH=dict(hk2=((0,0,0),.35),hk3=((0,0,0),.40),rome=((255,240,210),.55),fly2=((0,0,0),.30),mir=((0,0,0),.80),mos=((255,255,255),.35),rulebig=((0,0,0),.45),night=((0,0,0),.40),walls=((0,0,0),.45),ceil=((0,0,0),.45),flr=((0,0,0),.45),name=((255,255,255),.26),behind=((0,0,0),.35),dead=((0,0,0),.35),eat=((120,255,150),.22),over=((0,0,0),.45),alive=((255,250,230),.60),home=((0,0,0),.35),bolt=((255,255,255),.22),sold=((160,190,255),.42),slab2=((0,0,0),.30),silver=((255,255,255),.62),gift=((255,240,190),.30),dgrin=((255,40,26),.45),run2=((0,0,0),.40),stay=((0,0,0),.40),used=((0,0,0),.25),stars=((255,255,255),.30),fifth=((255,50,30),.34),sixth=((0,0,0),.30),enter=((255,240,210),.35),his=((255,255,255),.30),looks=((0,0,0),.30),smile=((0,0,0),.40),last=((255,255,255),.42))
WHIP={'hk2','fly2','mir2','yours','c3','c2','c1','lit','ch2b','kind','asks','with'}   # смазанный вход (хлыст)
CALM={'roul','mos','stars','exh','relief','looks','last'}
EV=dict(slab=3.62,stop=T0_('roul')+RS,flash=T0_('roul')+RS+.38,strike=ph('Император часами',1)-.40,run=ph('беги'),name=ph('твоё имя'),beh=ph('И встают')+.05,door=T0_('home')+.34,bolt=T0_('bolt')+.40,knock=T0_('knock'),slab2=ph('твоя плита')+.30,run2=ph('Беги.'),his=ph('его.')+.05,smile=ph('улыбаешься'))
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
SHK=((EV['slab'],15,6),(EV['stop'],12,6),(EV['flash'],14,6),(7.95,6,8),(EV['strike'],16,7),(EV['run'],15,6),(25.11,9,8),(26.07,9,8),(27.01,10,8),(EV['name'],13,7),(EV['beh'],9,7),(39.14,8,9),(39.89,9,9),(40.64,11,9),(45.02,10,7),(EV['door'],11,8),(EV['bolt'],12,8),(EV['knock']+.06,14,9),(EV['knock']+.22,14,9),(EV['knock']+.38,17,8),(55.02,5,9),(55.36,6,9),(55.70,7,9),(EV['slab2'],12,7),(61.52,4,9),(61.75,4,9),(65.08,12,7),(EV['run2'],14,6),(73.46,9,7),(EV['his'],17,6),(EV['smile'],7,7))   # удары: время, сила, затухание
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
# ---------- счётчик «шанс выжить» с масляной лампой ----------
HV=[(.12,100),(1.80,64),(3.00,21),(EV['slab'],3), (23.10,90),(25.11,72),(26.07,56),(27.01,41),(28.30,33),(EV['name'],14),(EV['beh'],8),(36.60,5),(41.66,30),(43.72,17),(45.10,12),(46.06,95),(47.10,40),(48.86,21),(EV['bolt'],99),(EV['knock']+.06,62),(EV['knock']+.22,33),(EV['knock']+.38,9),(56.24,5),(EV['slab2'],1),(59.62,100),(65.08,1), (73.34,100),(73.62,13),(76.22,100),(78.40,62),(79.46,41),(80.70,24),(EV['his'],4),(EV['smile'],1),(86.72,0)]
HS=[(-.6,4.20,0),(23.10,37.58,0),(41.42,53.56,0),(56.05,66.50,0),(73.34,99,1)]   # когда виден; 1 — это уже шанс императора
def lampimg(v,ph_):   # глиняная лампа; пламя гаснет вместе с шансом
    k=('L',round(v*24),ph_)
    if k in _c: return _c[k]
    q=3; OX,OY=70,60; o=Image.new('RGBA',(330*q,330*q),(0,0,0,0)); d=ImageDraw.Draw(o); P=lambda L:[((x+OX)*q,(y+OY)*q) for x,y in L]; E_=lambda a,b,c,e:[(a+OX)*q,(b+OY)*q,(c+OX)*q,(e+OY)*q]; h=(26+88*v) if v>.004 else 0; w=(13+15*v); sx=5*math.sin(ph_*2.1); fx,fy=44,140
    if h:
        g=Image.new('RGBA',o.size,(0,0,0,0)); ImageDraw.Draw(g).ellipse(E_(fx-34-40*v,fy-h*.5-44-40*v,fx+34+40*v,fy-h*.5+44+40*v),fill=(255,150,40,int(90+80*v))); o.alpha_composite(g.filter(ImageFilter.GaussianBlur(16*q)))
        for m_,c in((1.0,(22,10,8)),(.80,(255,120,24)),(.56,(255,206,70)),(.30,(255,250,220))):
            H_=h*m_; w_=w*m_+(4 if m_==1 else 0); d.polygon(P([(fx+w_*math.sin(a)*(1-.0),fy-H_*.32+H_*.32*math.cos(a)) if abs(a)<1.75 else (fx+sx*(.5 if m_<1 else .5)+w_*.0,fy-H_) for a in[-1.75+3.5*i/18 for i in range(19)]]+[(fx+sx*.6,fy-H_-(6 if m_==1 else 0))]),fill=c+(255,))
    else: d.line(P([(fx+7*math.sin(i*.7+ph_),fy-4-7*i) for i in range(12)]),fill=(190,190,200,150),width=5*q,joint='curve')
    for g_,c in((6,(22,12,10)),(0,(198,112,64))):
        d.ellipse(E_(62-g_,138-g_,172+g_,204+g_),fill=c+(255,)); d.polygon(P([(30-g_,140-g_),(56,134-g_),(96,150),(90,196+g_),(44-g_,170+g_)]),fill=c+(255,)); d.ellipse(E_(156-g_,134-g_,196+g_,174+g_),outline=c+(255,),width=(12+g_*2)*q)
    d.ellipse(E_(92,146,146,164),fill=(120,58,34,255)); d.arc(E_(76,150,160,196),20,120,fill=(236,160,104,255),width=5*q); o=o.resize((330,330),Image.LANCZOS); _c[k]=o; return o
def hudv(t):   # значение и свежесть изменения
    p=None
    for i,(a,v) in enumerate(HV):
        if t>=a: p=i
    if p is None: return 100,99,0
    a,v=HV[p]; v0=HV[p-1][1] if p and not any(abs(a-h[0])<.01 for h in HS) else v; q=ss(t,a,a+(.42 if abs(v-v0)>30 else .26)); return v0+(v-v0)*q,t-a,v-v0
def _hsh():
    if 'HS' not in _c: a=np.zeros((420,W,4),np.uint8); a[...,3]=(150*np.clip(1-(np.arange(420)/420),0,1)**1.1).astype(np.uint8)[:,None]; _c['HS']=Image.fromarray(a,'RGBA')
    return _c['HS']
def hud(im,t):
    S=[h for h in HS if h[0]<=t<h[1]]
    if not S: return
    a,b,k=S[0]; v,dt,dv=hudv(t); o=cl((t-a)/.12)*(1-ss(t,b-.16,b)); y0=-26*(1-bk(t,a,a+.24,1.6)); n=int(round(v)); f=math.exp(-dt*3.4)*(abs(dv)>0); col=(255,255,255) if n>50 else (255,206,70) if n>25 else (255,58,44)
    if n>=95: col=(104,240,130)
    if 59.6<=t<65.05: col=(255,214,92)
    if f>.45: col=(255,60,44) if dv<0 else (96,244,128)
    sh_=_hsh(); put(im,sh_,W/2,210,1,o); jx=7*f*math.sin(t*70)*(dv<0); s=1+.16*f+(.03*math.sin(t*14) if n<=10 else 0); put(im,title('ШАНС ИМПЕРАТОРА' if k else 'ШАНС ВЫЖИТЬ','Oswald',56,(255,214,92) if k else (255,240,225),(60,6,0),7,7),W/2,176+y0,1,o)
    T_=title(f'{n}%','RussoOne-Regular',150,col,(150,10,0) if col[1]<80 else (40,24,0),2,11); put(im,T_,W/2+64+jx,302+y0,s,o); L=lampimg(n/100,int(t*12)%6); put(im,L,W/2+64+jx-(T_.width-200)/2*s-94,290+y0,1.0,o)
# ---------- выбор ----------
CH=[dict(a=37.86,b=38.27,c=39.14,n=(39.14,39.89,40.64),e=41.40,pick=0,t=('ЕШЬ','ОТКАЖЕШЬСЯ')),dict(a=53.77,b=54.30,c=54.92,n=(54.98,55.34,55.70),e=56.02,pick=0,t=('ОТКРЫТЬ','МОЛЧАТЬ'))]
def button(tx,c,glow=0):
    k=('B',tx,c,glow)
    if k in _c: return _c[k]
    q=2; w,h=760,128; o=Image.new('RGBA',((w+80)*q,(h+90)*q),(0,0,0,0)); g=Image.new('RGBA',o.size,(0,0,0,0)); d=ImageDraw.Draw(g); d.rounded_rectangle([40*q,45*q,(40+w)*q,(45+h)*q],40*q,fill=(c if glow else (0,0,0))+(210,)); o.alpha_composite(g.filter(ImageFilter.GaussianBlur((20 if glow else 10)*q))); d=ImageDraw.Draw(o)
    d.rounded_rectangle([40*q,45*q,(40+w)*q,(45+h)*q],40*q,fill=(16,8,8,255)); d.rounded_rectangle([49*q,54*q,(31+w)*q,(36+h)*q],33*q,fill=tuple(int(v*.72) for v in c)+(255,)); d.rounded_rectangle([49*q,54*q,(31+w)*q,(22+h)*q],33*q,fill=c+(255,)); d.rounded_rectangle([66*q,62*q,(14+w)*q,(82)*q],12*q,fill=tuple(int(v+(255-v)*.35) for v in c)+(255,))
    f=F('Montserrat',78*q,900); d.text(((40+w/2)*q,(43+h/2)*q),tx,font=f,fill=(255,255,255,255),stroke_width=7*q,stroke_fill=(16,8,8,255),anchor='mm'); o=o.resize((w+80,h+90),Image.LANCZOS); _c[k]=o; return o
GC,RC_=(48,176,84),(214,48,40)
def choice(im,t):
    for h in CH:
        if not h['a']-.02<=t<h['e']+.62: continue
        done=t>=h['e']; q=t-h['e']
        for i,(tx,c,t0,y) in enumerate(((h['t'][0],GC,h['a'],1390),(h['t'][1],RC_,h['b'],1548))):
            if t<t0: continue
            z=.55+.45*bk(t,t0,t0+.17,2.2); o=cl((t-t0)/.05); x=W/2; r=0
            if not done and t>=h['c']: z*=1+.028*math.sin((t-h['c'])*2*pi*2.6+i*pi)
            if done:
                if i==h['pick']: z*=1+.16*math.exp(-q*7); o=1-(ss(q,.30,.44) if h is CH[0] else ss(q,.12,.24))
                else: y+=900*q*q+30*q; r=-28*q; o=1-(ss(q,.18,.36) if h is CH[0] else ss(q,.04,.14))
            put(im,button(tx,c,int(done and i==h['pick'])),x,y,z,o,r)
        if not done and t>=h['c']-.1:
            d=ImageDraw.Draw(im,'RGBA'); k=1-cl((t-h['c'])/(h['e']-h['c'])); d.rounded_rectangle([160,1262,920,1292],15,fill=(16,8,8,230)); d.rounded_rectangle([166,1268,166+max(18,748*k),1286],9,fill=((104,240,130) if k>.66 else (255,206,70) if k>.33 else (255,58,44))+(255,))
            for n,t0 in zip((3,2,1),h['n']):
                if t0<=t<t0+(.70 if h is CH[0] else .33):
                    u=t-t0; q_=bk(t,t0,t0+.15,1.8); a_=1-ss(u,.50,.68) if h is CH[0] else 1-ss(u,.24,.33); R_=int(150+520*ss(u,0,.42)); al=int(170*max(0,1-u/.42)); al and d.ellipse([W/2-R_,300-R_,W/2+R_,300+R_],outline=(255,80,50,al),width=int(16*(1-u/.42))+2); put(im,title(str(n),'RussoOne-Regular',330,(255,58,44) if n==1 else (255,206,70) if n==2 else (255,255,255),(160,10,0),0,15),W/2,300,1.7-.7*q_,a_)
# ---------- глаз мухи ----------
def hexmap(r=74):
    h=r*math.sqrt(3); best=np.full((H,W),1e9,np.float32); cx=np.zeros((H,W),np.float32); cy=np.zeros((H,W),np.float32); d2=np.full((H,W),1e9,np.float32)
    for ox,oy in((0,0),(1.5*r,h/2)):
        for sx,sy in((0,0),):
            X=np.round((xx-ox)/(3*r))*3*r+ox; Y=np.round((yy-oy)/h)*h+oy; d=np.hypot(xx-X,yy-Y); m=d<best; d2=np.where(m,best,np.minimum(d2,d)); best=np.where(m,d,best); cx=np.where(m,X,cx); cy=np.where(m,Y,cy)
    return cx,cy,best,d2
HX=None
def flyeye(a,q):
    global HX
    if HX is None: HX=hexmap()
    cx,cy,b,d2=HX; k=1+2.4*q; mx_=np.clip(cx+(xx-cx)*k+(cx-W/2)*-.10*q,0,W-1).astype(np.float32); my_=np.clip(cy+(yy-cy)*k+(cy-H/2)*-.10*q,0,H-1).astype(np.float32); o=cv2.remap(a.astype(np.float32),mx_,my_,cv2.INTER_LINEAR); e=np.clip((d2-b)/16,0,1)[...,None]; o=o*(1-.85*q*(1-e))*(1+.35*q*np.clip(1-b/60,0,1)[...,None]); return o*(1-.25*q)+o*np.array([1.25,.80,.55],np.float32)*.25*q
def flydie(a,u):   # удар: глаз мухи раскалывается, соты гаснут от центра к краям
    global HX
    if HX is None: HX=hexmap()
    cx,cy,b,d2=HX; rnd=np.modf(np.abs(np.sin(cx*12.9898+cy*78.233)*43758.5453))[0]; ds=np.hypot(cx-W*.52,cy-H*.42)/1100; dead=.05+.30*ds+.12*rnd; o=flyeye(a,1.0); l=np.clip(1-(u-dead)/.045,0,1)[...,None]
    o=o*(1-.55*ss(u,.02,.30)*np.array([.1,1,1],np.float32)); fl=np.clip(1-np.abs(u-dead)/.03,0,1)[...,None]*.55*(u>.03); o=o*l+fl*l*np.array([1,.45,.30],np.float32); return o+max(0,1-u/.06)*.75*(1-o)
def overlays(im,name,lt,t,n):
    e=n/FPS; o=1-ss(lt,e-.14,e-.02)
    if name=='rome': q=bk(lt,.10,.30,1.6); put(im,title('ДРЕВНИЙ РИМ','Oswald',132,(255,255,255),(60,24,0),10),W/2,250,1.35-.35*q,cl((lt-.10)/.08)*o); q=ss(lt,.34,.50); lt>.34 and put(im,title('I ВЕК Н. Э.','Oswald',80,(255,214,120),(40,20,0),10),W/2,396,1,q*o)
    if name=='week':
        i=min(6,int(lt/e*7)); u=lt-i*e/7; q=bk(u,0,.09,1.6); put(im,title(f'ДЕНЬ {i+1}','RussoOne-Regular',170,(255,255,255) if i<6 else (255,58,44),(40,10,0),4,12),W/2,250,1.22-.22*q); d=ImageDraw.Draw(im,'RGBA')
        for j in range(7): x=W/2+(j-3)*78; d.ellipse([x-22,390-22,x+22,390+22],fill=(16,8,8,255)); d.ellipse([x-15,390-15,x+15,390+15],fill=(255,206,70,255) if j<=i else (96,84,80,255))
    if name=='rulebig':
        TR=ph('Если он'); 
        for i,(tx,t0,c,z_,y) in enumerate((('ЕСЛИ ОН',TR,(255,255,255),150,250),('ДОБРЫЙ',ph('Если он',1)-.44,(255,214,92),200,420),('БЕГИ',ph('беги'),(255,44,38),330,1470))):
            if t>=t0: q=bk(t,t0,t0+.16,1.7); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,10) if i==2 else (70,20,0),4,14),W/2+(6*math.sin(t*66)*math.exp(-(t-t0)*4) if i==2 else 0),y,(1.55-.55*q)+.03*(t-t0),cl((t-t0)/.05)*o)
def compose(f,frdir=None):
    t=f/FPS; name,k,n=shot_at(f); lt=k/FPS; fr=frdir or os.environ.get('FR',D+'/frames'); p=f'{fr}/{name}/{k:04d}.jpg'
    im=None
    if not STILL: im=load(fr,name,k,n)
    elif not os.path.exists(p):
        import glob; L=sorted(glob.glob(f'{fr}/{name}/0*.jpg'),key=lambda q:abs(int(q[-8:-4])-k)) or sorted(glob.glob(f'/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_{name}_[0-9][0-9].jpg'),key=lambda q:abs(int(q[-6:-4])/100-k/n)) or sorted(glob.glob('/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_you_*.jpg')); p=L[0]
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
    if name=='fly2': q=1-ss(lt,.10,.55); a=flyeye(a,q) if q>.01 else a; a=flydie(a,t-EV['strike']) if t>=EV['strike'] else a
    if name=='roul' and 0<=t-EV['flash']<.32: q=.9*(1-(t-EV['flash'])/.32)**1.6; a=a*(1-q)+q
    if t>=END-.17: a=a*(1-ss(t,END-.17,END-.10))
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    overlays(im,name,lt,t,n)
    hud(im,t); choice(im,t)
    if not(name=='rulebig') and t<86.05:
        for a0,b0,ws in CAP:
            if a0<=t<b0: q=bk(t,a0-.01,a0+.13,2.4); put(im,capimg(ws),W/2,CAPY.get(name,1430),.72+.28*q,cl((t-a0)/.035+.35)); break
    return im
def roul(im,t):
    d=ImageDraw.Draw(im,'RGBA'); b=EV['stop']; tf=EV['flash']; pi=math.pi; e=T0_('rome')
    if t<b+.1 or tf<t: put(im,title('ДЕНЬ ИЗ ИСТОРИИ','RussoOne-Regular',92,(255,46,40),(150,0,0),4),W/2,190,1+.008*math.sin(t*5),1-ss(t,tf+.01,tf+.17) if t>b+.1 else 1)
    if t<tf+.03:   # жёлтый указатель
        w=5; x=W/2; j=6*math.sin(t*50)*(t<b-.1)*(1-(t-T0_('roul'))/RS); d.line([(x,330),(x,1530)],fill=(255,206,40,60),width=22); d.line([(x,330),(x,1530)],fill=(255,212,52,255),width=w); d.polygon([(x-36+j,300),(x+36+j,300),(x,372)],fill=(255,212,52,255),outline=(20,10,0,255)); d.polygon([(x-36-j,1560),(x+36-j,1560),(x,1490)],fill=(255,212,52,255),outline=(20,10,0,255))
    if t>tf+.07:   # линии скорости
        u=t-tf; r=random.Random(int(t*20)); q=.8*ss(u,.07,.47)*(1-.35*ss(u,1.5,2.4))
        for i in range(64):
            a=r.random()*2*pi; rr=r.uniform(.70,.98); L=r.uniform(.12,.42); ca,sa=math.cos(a),math.sin(a); X=W/2+ca*W*.62*rr; Y=H*.47+sa*H*.60*rr; nx,ny=-sa,ca; w=r.uniform(3,10); d.polygon([(X,Y),(X+ca*L*1100+nx*w,Y+sa*L*1500+ny*w),(X+ca*L*1100-nx*w,Y+sa*L*1500-ny*w)],fill=(255,30+r.randint(0,40),26,int(170*q)))
        T1=7.02; q=bk(t,T1,T1+.17); t>=T1 and put(im,title('ИМПЕРАТОР','RussoOne-Regular',150,(255,255,255),(120,0,0)),W/2,1290,1.5-.5*q,cl((t-T1)/.07)); T2=7.24
        if t>T2: q=bk(t,T2,T2+.17); put(im,title('ДОМИЦИАН','RussoOne-Regular',172,(255,40,34),(190,0,0)),W/2+7*math.sin((t-T2)*60)*math.exp(-(t-T2)*7),1460,1.6-.6*q,cl((t-T2)/.07))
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
