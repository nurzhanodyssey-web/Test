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
# ---------- субтитры ----------
RED=set('сбежал пушек пленника сбежал! францию императора своими глазами правило одно видел шляпа шляпа… птица дырка ножом глаз ночь шевелится три выбиваешь подушка синий флаг исчез садовник обрыву бежишь волны левой правой под суд умирает четыре гроба имени открывают опознать каждый полночь живой чернила рука руку вспоминаешь запираешь ставни ставне'.split()); REDT={(85.9,86.95)}
isred=lambda w: norm(w[0]) in RED or any(a<=w[1]<b for a,b in REDT)
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(guns=1660,aim=1640,one=1660,elba=1725,you=1660,job=1660,eyes=1640,closed=1660,prowl=1660,bush=1660,gard=1660,ask=1660,nod=1680,mon=1660,tue=1660,wed=1660,wr1=1640,wr2=1640,bird=1660,near=1660,hole=1600,knife=1660,peep=1660,eye=1640,night=1660,still=1660,hour=1680,kick=1660,pill=1660,pill2=1690,flag=1660,can=1660,dogs=1660,lant=1690,point=1690,runn=1690,cliff=1660,waves=1660,morn=1660,left=1690,right=1690,court=1730,wr3=1640,dies=1640,cof4=1660,slab=1640,nine=1690,open=1690,called=1690,every=1640,rain=1660,lidup=1700,alive=1680,ink=1660,remem=1690,hand=1690,so=1690,home=1690,lock=1560,close=1690,hole2=1640,sold=1660)
def norm(w): return w.lower().strip('.,!?:—…«»')
i=0
while i<len(WD):
    if 3.9<=WD[i][1]<8.35 or 24.05<=WD[i][1]<25.5 or any(a<=WD[i][1]<a+.15 for a in(34.30,37.10,39.05)): i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0].rstrip('»')[-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0].rstrip('»')[-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').replace('«','').replace('»','').strip('.,—').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=103.40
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
GRADE=dict(roul=dict(sat=.92,con=1.08),elba=dict(sat=1.04),court=dict(sat=1.04),right=dict(sat=.55),hand=dict(sat=.90),last=dict(lift=.004),eye=dict(sat=.94),still=dict(sat=.90),slab=dict(sat=.90),cliff=dict(shake=2.0),runn=dict(shake=2.4),near=dict(sat=.96))
DUST={'eyes','slam','near','hole','peep','eye','pill','morn','left','right','dies','lock','hole2','last','knife','home'}; CDUST=set()
EMB=dict(flag=26,lant=30); FOG=dict(wed=.16,night=.07,still=.06,lant=.06,cliff=.05,waves=.07,rain=.06,called=.06,open=.05,out=.09,bush=.03)
SNOW={}
FROST={}
_fr=None
def frost(am,seed):
    global _fr
    if _fr is None:
        A=np.asarray(Image.open(D+'/tex/frostw.png').convert('RGBA').resize((1920,1920),Image.LANCZOS),np.float32)/255; A=A[:,420:1500]; n=np.random.default_rng(4).normal(0,1,(26,15)).astype(np.float32); n=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC)
        e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy)*.80)/W+n*.030; _fr=(A[...,:3].mean(2)*.35+.65,A[...,3],e)
    c,al,e=_fr; m=np.clip((am-e)/.085,0,1); return (np.clip(m*(.30+.95*al),0,.94)[...,None],c[...,None])
RAIN=dict(tue=1,rain=2.2,lidup=.6)
def dots(kind,name,t,n,seed):
    o=Image.new('L',(W//2,H//2),0); d=ImageDraw.Draw(o); r=random.Random(seed)
    for i in range(n):
        x,y,z,p=r.random(),r.random(),r.random(),r.random()*6.28
        if kind=='snow': v=.22+.55*z; yy_=((y+t*v)%1.1-.05)*H/2; xx_=((x+.03*math.sin(t*1.7+p)+t*(.05+.08*z))%1.1-.05)*W/2; q=.8+3.6*z**3; a=int(110+130*z)
        elif kind=='emb': v=.10+.30*z; yy_=((y-t*v)%1.05)*H/2; xx_=((x+.05*math.sin(t*1.4+p)+.03*math.sin(t*3.1+p*2))%1)*W/2; q=.7+2.4*z**2; a=int((90+165*z)*(.65+.35*math.sin(t*7+p*3)))
        else: yy_=((y-t*.02*(.4+z)+.02*math.sin(t*.8+p))%1)*H/2; xx_=((x+.025*math.sin(t*.6+p*2))%1)*W/2; q=.5+1.3*z**2; a=int((40+90*z)*(.6+.4*math.sin(t*1.5+p)))
        d.ellipse([xx_-q,yy_-q,xx_+q,yy_+q],fill=a)
    return o.filter(ImageFilter.GaussianBlur(1.1)).resize((W,H),Image.BILINEAR)
FLASH=dict(isle=((255,255,255),.60),guns=((255,230,180),.40),elba=((255,255,255),.35),you=((0,0,0),.40),slam=((0,0,0),.30),rulebig=((0,0,0),.40),closed=((255,255,255),.22),mon=((0,0,0),.40),tue=((0,0,0),.40),wed=((0,0,0),.40),hole=((0,0,0),.30),eye=((0,0,0),.45),night=((0,0,0),.45),kick=((255,255,255),.30),pill2=((255,50,30),.26),flag=((90,140,255),.34),can=((255,220,160),.60),waves=((0,0,0),.30),morn=((255,255,255),.55),left=((255,50,30),.22),court=((255,60,40),.26),dies=((0,0,0),.45),slab=((255,255,255),.26),open=((0,0,0),.40),rain=((200,220,255),.40),lidup=((0,0,0),.45),ink=((255,50,30),.24),remem=((0,0,0),.35),so=((255,255,255),.34),home=((0,0,0),.45),out=((0,0,0),.40),last=((0,0,0),.35))
WHIP={'sold','aim','job','prowl','ask','wr1','wr2','dogs','runn','every'}   # смазанный вход (хлыст)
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
SHK=((5.26,13,6),(6.88,6,8),(9.70,10,6),(9.94,12,6),(12.55,6,8),(13.46,6,9),(20.62,5,10),(22.24,13,6),(24.10,12,7),(24.62,14,6),(35.10,4,9),(41.12,5,9),(44.16,8,8),(48.42,5,9),(49.42,12,6),(52.88,5,9),(53.49,5,9),(54.12,6,9),(54.72,15,6),(57.22,8,8),(57.72,9,7),(59.94,15,6),(60.32,6,9),(65.10,8,7),(69.53,9,7),(72.98,6,9),(73.44,11,7),(77.42,7,8),(78.24,9,9),(78.46,10,9),(78.68,11,9),(78.90,13,8),(83.22,7,7),(88.20,8,6),(89.02,9,7),(90.43,8,7),(92.68,12,6),(97.27,12,6),(98.98,11,7),(99.92,8,9),(101.06,12,7),(102.83,14,6),(105.28,12,6))   # удары: время, сила, затухание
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
DAYS=dict(mon=('ПОНЕДЕЛЬНИК',34.30),tue=('ВТОРНИК',37.12),wed=('СРЕДА',39.08))
def overlays(im,name,lt,t,n):
    e=n/FPS; o=1-ss(lt,e-.22,e-.04)
    if name=='isle':
        q=ss(lt,.08,.34); put(im,title('ОСТРОВ','Oswald',118,(255,255,255),(10,24,60),14),W/2,250+22*(1-q),1,q*o); q=ss(lt,.26,.52); put(im,title('СВЯТОЙ ЕЛЕНЫ','Oswald',150,(255,255,255),(10,24,60),12),W/2,404+22*(1-q),1,q*o)
        q=ss(lt,.86,1.06); lt>.86 and put(im,title('1819 ГОД','Oswald',92,(255,214,120),(40,20,0),12),W/2,560+18*(1-q),1,q*o)
    if name in DAYS:
        tx,t0=DAYS[name]; q=bk(t,t0,t0+.16,1.8); t>=t0 and put(im,title(tx,'Oswald',150,(255,255,255),(20,20,30),10),W/2,205,1.5-.5*q,cl((t-t0)/.06)*o)
    if name=='nine': y=int(1821+19*ss(t,81.46,82.70)); f_=(19*ss(t,81.46,82.70))%1*(y<1840); b=1+.10*max(0,1-abs(t-82.72)/.12); put(im,title(str(y),'Oswald',230,(255,214,120) if y==1840 else (255,255,255),(40,20,0),8),W/2,230-26*(f_-.5)*(y<1840),b,o)
    if name=='open': q=ss(lt,.08,.34); put(im,title('1840 ГОД','Oswald',150,(255,214,120),(40,20,0),14),W/2,260+20*(1-q),1,q*o)
def scope(a,t,name):   # подзорная труба: круг с мягким краем и латунным ободком
    u={'mon':0,'tue':1.7,'wed':3.1,'still':4.4}[name]; cx=W/2+13*math.sin(t*1.9+u); cy=H*.47+11*math.sin(t*2.6+u); r=np.hypot(xx-cx,yy-cy); R_=498; m=np.clip((R_-r)/10,0,1)[...,None]; v=np.clip(1.10-.55*(r/R_)**5,0,1.1)[...,None]
    g=np.exp(-((r-R_-9)/8)**2)[...,None]*(.30+.35*np.clip((-(xx-cx)-(yy-cy))/R_*.7,-.6,1))[...,None]; b=np.stack([a[...,0],a[...,1],a[...,2]],-1); k=np.clip((r/R_-.80)/.2,0,1)[...,None]; b=b*(1+k*np.array([.10,-.03,-.10],np.float32))
    return b*m*v+g*np.array([1,.72,.34],np.float32)+(1-m)*.006
FCUT=((.20,.40,'gard',.55),(.66,.84,'ask',.55),(1.06,1.24,'hour',.60),(1.46,1.66,'point',.60))
def insert(name,u,q):
    k0=round(u*(TODO[name][-1]))+int(q*60); L=TODO[name]; k1=min(L,key=lambda v:abs(v-k0)); p=f'{D}/frames/{name}/{k1:04d}.jpg'
    if not os.path.exists(p): import glob; p=sorted(glob.glob(f'/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_{name}_*.jpg'))[0]
    a=np.asarray(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)/255; a=np.clip(a,0,1)**.84; l=(a@np.array([.3,.59,.11],np.float32))[...,None]; return (l+(a-l)*.45)*np.array([1.08,1.0,.84],np.float32)*VIG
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
    z+=.03*math.exp(-lt*7)*(name in WHIP or name in FLASH)
    w0,h0=im.size; cw,ch=w0/z,h0/z; x0=(w0-cw)/2+dx*w0/W; y0=(h0-ch)/2+dy*w0/W; im=im.resize((W,H),Image.LANCZOS,box=(max(0,x0),max(0,y0),min(w0,x0+cw),min(h0,y0+ch)))
    im=im.filter(ImageFilter.UnsharpMask(2.2,55,2))
    if name in HAZE:
        am,y0_,y1_=HAZE[name]; Y=np.arange(H,dtype=np.float32)[:,None]; w=np.clip((Y-y0_)/220,0,1)*np.clip((y1_-Y)/220,0,1); mx=np.arange(W,dtype=np.float32)[None]+w*am*(np.sin(Y*.045-t*7)+.6*np.sin(Y*.083-t*11+1)); im=Image.fromarray(cv2.remap(np.asarray(im),np.broadcast_to(mx,(H,W)).astype(np.float32),np.broadcast_to(Y,(H,W)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
    if name in WHIP and k<7:
        a=np.asarray(im,np.float32); L=(120,88,60,38,22,12,5)[k]; c=np.cumsum(np.concatenate([np.repeat(a[:,:1],L,1),a,np.repeat(a[:,-1:],L,1)],1),1); a=(c[:,2*L:]-c[:,:-2*L])/(2*L); im=Image.fromarray(a[:,:W].clip(0,255).astype(np.uint8))
    a=np.asarray(im,np.float32)/255
    # цвет: подъём теней, спад насыщенности, тёплый свет / холодная тень
    a=a+G.get('lift',.0); lum=(a@np.array([.3,.59,.11],np.float32))[...,None]; sat=G.get('sat',.98); a=lum+(a-lum)*sat; a=np.clip(a,0,1)**.84; a=.012+a*.99; a=a+(np.array([-.012,.0,.020],np.float32))*(1-lum)**3+(np.array([.012,.004,-.010],np.float32))*lum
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
    if name in('mon','tue','wed','still'): a=scope(a,t,name)
    if name=='remem':
        for q0,q1,nm,u in FCUT:
            if q0<=lt<q1: a=insert(nm,u,lt-q0); a=a+(1-a)*.45*max(0,1-(lt-q0)*18); break
    if name=='roul' and 4.13<=t<4.45: q=.9*(1-(t-4.13)/.32)**1.6; a=a*(1-q)+q
    if t>=END-.20: a=a*(1-ss(t,END-.20,END-.12))
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    overlays(im,name,lt,t,n)
    # большая надпись правила
    if 24.08<=t<25.66:
        for i,(tx,t0,c,z_) in enumerate((('НЕ ТЕРЯЙ',24.10,(255,255,255),190),('ЕГО ИЗ ВИДУ',24.62,(255,44,38),190))):
            if t>=t0: q=bk(t,t0,t0+.18,1.6); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,10)),W/2,1440+i*200,(1.5-.5*q)+.03*(t-t0),cl((t-t0)/.06))
    else:
        for a0,b0,ws in CAP:
            if a0<=t<b0: q=bk(t,a0-.01,a0+.13,2.4); put(im,capimg(ws),W/2,CAPY.get(name,1345),.72+.28*q,cl((t-a0)/.035+.35)); break
    return im
def roul(im,t):
    d=ImageDraw.Draw(im,'RGBA')
    if t<3.55 or 4.13<t: put(im,title('ДЕНЬ ИЗ ИСТОРИИ','RussoOne-Regular',92,(255,46,40),(150,0,0),4),W/2,190,1+.008*math.sin(t*5),1-ss(t,4.14,4.3) if t>4 else 1)
    if t<4.16:   # жёлтый указатель
        w=5; x=W/2; j=6*math.sin(t*50)*(t<3.4)*(1-t/3.6); d.line([(x,330),(x,1560)],fill=(255,206,40,60),width=22); d.line([(x,330),(x,1560)],fill=(255,212,52,255),width=w); d.polygon([(x-36+j,300),(x+36+j,300),(x,372)],fill=(255,212,52,255),outline=(20,10,0,255)); d.polygon([(x-36-j,1590),(x+36-j,1590),(x,1520)],fill=(255,212,52,255),outline=(20,10,0,255))
    if t>4.2:   # линии скорости
        r=random.Random(int(t*20)); q=.8*ss(t,4.2,4.6)*(1-.35*ss(t,5.6,6.5))
        for i in range(64):
            a=r.random()*2*pi; rr=r.uniform(.70,.98); L=r.uniform(.12,.42); ca,sa=math.cos(a),math.sin(a); X=W/2+ca*W*.62*rr; Y=H*.47+sa*H*.60*rr; nx,ny=-sa,ca; w=r.uniform(3,10); d.polygon([(X,Y),(X+ca*L*1100+nx*w,Y+sa*L*1500+ny*w),(X+ca*L*1100-nx*w,Y+sa*L*1500-ny*w)],fill=(255,30+r.randint(0,40),26,int(170*q)))
        q=bk(t,4.20,4.38); put(im,title('НАПОЛЕОН','RussoOne-Regular',160,(255,255,255),(120,0,0)),W/2,1420,1.5-.5*q,cl((t-4.20)/.08))
        if t>5.26: q=bk(t,5.26,5.44); put(im,title('БОНАПАРТ','RussoOne-Regular',160,(255,40,34),(190,0,0)),W/2+7*math.sin((t-5.26)*60)*math.exp(-(t-5.26)*7),1590,1.6-.6*q,cl((t-5.26)/.08))
        if t>5.70: q=ss(t,5.70,5.94); put(im,title('НЕ ТЕРЯЙ ЕГО ИЗ ВИДУ','Oswald',74,(255,240,225),(80,0,0),12,6),W/2,1752+20*(1-q),1,q)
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
