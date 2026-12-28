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
T={a:b for a,b,c in M}; T1_={a:c for a,b,c in M}
RED=set('маньяков сбежал дверей двери дверь холмса ключ закрывай закрываешь щёлк ручки кирпич шипение газ носок глаз ждёт уснёшь первая вторая третья четвёртая пятая потолок комната шаги пол подвал печь чемоданы чемоданов имя заперта подходит спасён пропало потайные комнаты тишина'.split()); REDT=[]
isred=lambda w: norm(w[0]) in RED or any(a<=w[1]<b for a,b in REDT)
PHS=[r[0] for r in json.load(open(D+'/phr.json'))]; CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(d3c=1640,roul=1400,key=1560,polite=1500,handsome=1500,smile=1560,scr1=1560,scr2=1640,click=1500,eye=1560,peep=1740,plug=1560,sock=1640,tag=1560,tag2=1640,cases2=1500,steps=1560,keyin=1620,full=1560,street1=1640,saved=1640,police=1660,police2=1640,count=1660,hotel2=1640,host2=1660,key2=1640,close2=1640,quiet=1600,d2c=1560,plan=1600,air=1560)
def norm(w): return w.lower().strip('.,!?:—…«»')
i=0
while i<len(WD):
    if any(WD[i][0].startswith(q) and abs(WD[i][1]-r)<.9 for q,r in(('сбежал',1.1),('Щёлк',T['click']),('Чикаго',T['fair']),('Ты',T['saved']),('спас',T['saved']+.2))): i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and not any(abs(WD[i+len(g)][1]-q)<.02 for q in PHS) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0].rstrip('»')[-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0].rstrip('»')[-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').replace('«','').replace('»','').strip('.,—').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=min(CAP[-1][0]+.9,T['last']-.02)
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
GRADE=dict(click=dict(sat=.9),nohand=dict(sat=.9,shake=2),gas=dict(sat=1.1),eye=dict(sat=.95),d1=dict(shake=3),d2=dict(shake=3),d3=dict(shake=3),d4=dict(shake=3),d5=dict(shake=4),locked=dict(shake=4,sat=.95),turn=dict(shake=2),fall=dict(shake=5),fall2=dict(shake=4),out=dict(sat=1.12,lift=.02),people=dict(sat=1.1),air=dict(sat=1.1),saved=dict(sat=1.08),fair=dict(sat=1.1),year=dict(sat=1.1),crowd=dict(sat=1.1),last=dict(sat=.95,lift=.012),smile=dict(sat=.95))

DUST={'scr1','scr2','hiss','lamp','peep','waits','steps','cellar','cases','cases2','tag','tag2','police','police2','count','quiet','last','draft','d3b','d2b'}; CDUST=set()
EMB=dict(furn=50,cellar=20,cases=14,fall2=30); FOG=dict(cellar=.08,cases2=.06,police2=.06)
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
FLASH={n:((255,255,255),.42) for n in('doors5','fair','crowd','enter','window','d1','d2','d3','d4','saved','hotel2')}|{n:((255,40,30),.36) for n in('smile','eye','cellar','tag2','d5','steps')}|{n:((0,0,0),.6) for n in('click','lamp','cases2')}|{'out':((255,244,214),1.0),'police':((0,0,0),.8),'run2':((0,0,0),.7),'last':((0,0,0),.4)}
WHIP={'year','full','place','close','nohand','sock','d1b','d2b','d3b','d2c','walks','fall2','keyin','people','key2','host2','plug','waits','furn'}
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
SHK=tuple((T[n]+o,a_,d_) for n,o,a_,d_ in(('roul',1.30,24,6),('doors5',.05,10,9),('doors5',1.40,14,7),('full',.22,22,7),('smile',.10,8,8),('close',.72,14,8),('click',.14,22,7),('window',.50,12,8),('plug',.46,14,8),('plug',.74,12,8),('eye',.08,18,7),('d1',.42,14,8),('d1b',.05,16,8),('d2',.22,14,8),('d2c',.22,22,7),('d3',.18,14,8),('d4',.25,14,8),('fall',.02,18,7),('cellar',.14,30,6),('tag2',.24,16,8),('d5',.45,14,8),('turn',.44,16,8),('out',.02,14,8),('police',.36,24,6),('close2',.42,12,8),('last',.34,18,7),('last',2.66,20,6)))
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
DOOR=dict(d1=1,d1b=1,d2=2,d2b=2,d2c=2,d3=3,d3b=3,d3c=3,steps=3,walks=3,d4=4,fall=4,fall2=4,cellar=4,furn=4,cases=4,cases2=4,d5=5,locked=5,keyin=5,turn=5,out=5,people=5)
CROSS=dict(d1b=.08,d2c=.22,d3c=.10,fall=.16)      # когда крестик ложится на дверь
NEW={'d1','d2','d3','d4','d5'}
AIR=dict(hiss=(100,86),gas=(86,64),sock=(64,44),plug=(44,28),peep=(28,26),eye=(26,25),waits=(25,20),draft=(20,16))
BM=lambda t,r: abs(math.sin(t*r*math.pi))**.6
def panel(w,h,col): 
    k=('pn',w,h,col)
    if k in _c: return _c[k]
    o=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); g=Image.new('L',o.size,0); ImageDraw.Draw(g).rounded_rectangle([30,30,w+30,h+30],h//2,fill=170); gl=Image.new('RGBA',o.size,col+(255,)); gl.putalpha(g.filter(ImageFilter.GaussianBlur(14))); o.alpha_composite(gl); ImageDraw.Draw(o).rounded_rectangle([30,30,w+30,h+30],h//2,fill=(18,8,10,235),outline=col+(255,),width=6); _c[k]=o; return o
GRN,YLW,RDD=(70,220,110),(255,206,70),(255,44,36)
def cross(d,x,y,r,q,c=(255,50,42,255),w=9):
    a=cl(q*2); b=cl(q*2-1); d.line([(x-r,y-r),(x-r+2*r*a,y-r+2*r*a)],fill=c,width=w)
    if b>0: d.line([(x+r,y-r),(x+r-2*r*b,y-r+2*r*b)],fill=c,width=w)
def doorpan(txt,cur,bad,col,q=1,ok=False,six=0):   # «ДВЕРЬ 3/5» и ряд дверок с крестиками
    n=6 if six else 5; w,h=640,176; o=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); g=Image.new('L',o.size,0); ImageDraw.Draw(g).rounded_rectangle([30,30,w+30,h+30],34,fill=170); gl=Image.new('RGBA',o.size,col+(255,)); gl.putalpha(g.filter(ImageFilter.GaussianBlur(14))); o.alpha_composite(gl); d=ImageDraw.Draw(o); d.rounded_rectangle([30,30,w+30,h+30],34,fill=(18,8,10,235),outline=col+(255,),width=6)
    d.text((30+w/2,30+48),txt,font=F('RussoOne-Regular',66),fill=(255,255,255) if not six else (255,60,50),anchor='mm'); s=88 if n==6 else 100; x0=30+w/2-(n-1)*s/2
    for i in range(1,n+1):
        x=x0+(i-1)*s; y=30+126; c=(94,54,32,255) if i!=cur else ((70,170,90,255) if ok else (226,150,40,255)); ln=(255,60,50,255) if i==6 else (250,232,200,255); c=(120,16,14,255) if i==6 else c; k=1+.0*i
        d.rectangle([x-19,y-32,x+19,y+32],fill=c,outline=ln,width=4); d.ellipse([x+8,y-3,x+15,y+4],fill=(255,220,120,255))
        if i in bad: cross(d,x,y,26,bad[i])
        if ok and i==cur: d.line([(x-24,y-2),(x-6,y+20),(x+30,y-30)],fill=(120,255,150,255),width=10,joint='curve')
    return o
def hud(im,name,lt,t,n):
    y=215
    if name=='doors5' and lt>.55: q=bk(lt,.55,.72); put(im,doorpan('ВЫХОД ОДИН',0,{},YLW),W/2,y,1.6-.6*q,cl((lt-.55)/.07))
    if name in DOOR:
        c=DOOR[name]; bad={i:1 for i in range(1,c)}; L=[k for k,v in DOOR.items() if v==c and k in CROSS]
        if L: t0=T[L[0]]+CROSS[L[0]]; bad[c]=cl((t-t0)/.16) if t>t0 else 0
        if not bad.get(c): bad.pop(c,None)
        ok=name in('out','people') or (name=='turn' and lt>.44); s=1.0
        if name in NEW: s=1.45-.45*bk(lt,.0,.18)
        if L and 0<=t-t0<.4: s+=.12*math.exp(-(t-t0)*12)
        if ok: s+=.18*math.exp(-max(0,t-T['turn']-.44)*8)
        a=1-ss(lt,.35,.6) if name=='people' else 1
        if name not in('furn','cases','cases2'): put(im,doorpan('ВЫХОД!' if ok else f'ДВЕРЬ {c}/5',c,bad,GRN if ok else RDD if bad.get(c) else YLW,ok=ok),W/2,y,s,a)
    if name in AIR:
        a0,b0=AIR[name]; v=a0+(b0-a0)*lt/(n/FPS); hot=v<50; col=RDD if hot else (140,230,90); w,h=640,120; k=1+.035*hot*BM(t,2.4)
        if name=='hiss': k*=1.5-.5*bk(lt,.05,.24)
        if not(name=='hiss' and lt<.05):
            o=panel(w,h,col).copy(); d=ImageDraw.Draw(o); d.text((64,30+h/2),'ВОЗДУХ',font=F('RussoOne-Regular',50),fill=(255,255,255),anchor='lm'); x0,x1=292,560; d.rounded_rectangle([x0,30+36,x1,30+h-36],10,fill=(60,40,40,255)); d.rounded_rectangle([x0,30+36,x0+max(20,(x1-x0)*v/100),30+h-36],10,fill=col+(255,)); d.text((30+w-20,30+h/2),f'{int(round(v))}',font=F('RussoOne-Regular',46),fill=(255,90,80) if hot else (255,255,255),anchor='rm'); put(im,o,W/2,y,k)
    if name=='last' and lt>1.75:   # счётчик возвращается… и в ряду шестая дверь
        X=2.66
        if lt<X: put(im,doorpan('ДВЕРЬ 5/5',5,{1:1,2:1,3:1,4:1},GRN,ok=True),W/2,y+60,1.0,ss(lt,1.75,1.95)*(0 if (int(lt*22)%3==0 and lt>2.3) else 1))
        else: q=bk(lt,X,X+.20); put(im,doorpan('ДВЕРЬ 6',6,{1:1,2:1,3:1,4:1,5:1},RDD,six=1),W/2+7*math.sin((lt-X)*60)*math.exp(-(lt-X)*6),y+60,1.7-.55*q,1)
def slam(im,tx,size,col,y,t,b,glow=(200,10,10)):
    if t>=b: q=bk(t,b,b+.17); put(im,title(tx,'RussoOne-Regular',size,col,glow),W/2+7*math.sin((t-b)*60)*math.exp(-(t-b)*7),y,1.6-.6*q,cl((t-b)/.07))
def overlays(im,name,lt,t,n):
    d=ImageDraw.Draw(im,'RGBA')
    if name=='roul':
        if t<1.28:
            put(im,title('РУЛЕТКА МАНЬЯКОВ','RussoOne-Regular',92,(255,46,40),(150,0,0),2),W/2,190,1); w=5; x=W/2; j=6*math.sin(t*50); d.line([(x,330),(x,1560)],fill=(255,206,40,60),width=22); d.line([(x,330),(x,1560)],fill=(255,212,52,255),width=w); d.polygon([(x-36+j,300),(x+36+j,300),(x,372)],fill=(255,212,52,255),outline=(20,10,0,255)); d.polygon([(x-36-j,1590),(x+36-j,1590),(x,1520)],fill=(255,212,52,255),outline=(20,10,0,255))
        else: slam(im,'СБЕЖАЛ!',190,(255,40,34),1390,lt,1.36)
    if name=='rent': slam(im,'ДОКТОР ХОЛМС',150,(255,255,255),250,lt,.30,(170,0,0)); slam(im,'НЕ ЗАКРЫВАЙ ДВЕРЬ',88,(255,46,40),400,lt,.75,(120,0,0))
    if name=='fair': slam(im,'ЧИКАГО',210,(255,255,255),280,lt,.06,(120,60,0))
    if name=='year': slam(im,'1893',300,(255,40,34),330,lt,.05)
    if name=='click': slam(im,'ЩЁЛК!',300,(255,214,60),1400,lt,.12,(220,30,10))
    if name=='saved': slam(im,'ТЫ СПАСЁН!',160,(110,255,140),165,lt,.08,(0,90,30))
    hud(im,name,lt,t,n)
a_=lambda x:x
def ban():
    if 'ban' in _c: return _c['ban']
    f=F('RussoOne-Regular',104); L=int(f.getlength('ЗАПРЕЩЕНО')); o=Image.new('RGBA',(L+150,230),(0,0,0,0)); d=ImageDraw.Draw(o); C=(226,26,30,255); d.rounded_rectangle([20,20,L+130,210],20,fill=(255,246,236,215),outline=C,width=14); d.rounded_rectangle([42,42,L+108,188],12,outline=C,width=5); d.text((L/2+75,113),'ЗАПРЕЩЕНО',font=f,fill=C,anchor='mm')
    r=np.random.default_rng(4); n=np.asarray(Image.fromarray(r.normal(0,1,(58,(L+150)//4)).astype(np.float32),mode='F').resize(o.size,Image.BICUBIC)); a=np.asarray(o).copy(); a[...,3]=(a[...,3]*np.clip(1.25-.55*(n>1.15)-.1*n,0,1)).clip(0,255).astype(np.uint8); _c['ban']=Image.fromarray(a); return _c['ban']
def compose(f,frdir=None):
    t=f/FPS; name,k,n=shot_at(f); lt=k/FPS; fr=frdir or os.environ.get('FR',D+'/frames'); p=f'{fr}/{name}/{k:04d}.jpg'
    im=None
    if not STILL: im=load(fr,name,k,n)
    elif not os.path.exists(p):
        import glob; L=sorted(glob.glob(f'{fr}/{name}/0*.jpg'),key=lambda q:abs(int(q[-8:-4])-k)) or sorted(glob.glob(f'/tmp/claude-0/s/485687136820/scratchpad/bl/tm/h_{name}_[0-9][0-9].jpg'),key=lambda q:abs(int(q[-6:-4])/100-k/n)) or sorted(glob.glob('/tmp/claude-0/s/485687136820/scratchpad/bl/tm/h_you_*.jpg')); p=L[0]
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
    if name=='roul' and 1.28<=lt<1.48: q=.9*(1-(lt-1.28)/.20)**1.6; a=a*(1-q)+np.array([1,.25,.2],np.float32)*q
    if t>=END-.24: a=a*(1-ss(t,END-.24,END-.16))
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    overlays(im,name,lt,t,n)
    for a0,b0,ws in CAP:
        if a0<=t<b0: q=bk(t,a0-.01,a0+.13,2.4); put(im,capimg(ws),W/2,CAPY.get(name,1345),.72+.28*q,cl((t-a0)/.035+.35)); break
    return im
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
