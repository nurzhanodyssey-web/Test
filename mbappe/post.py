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
RED=set('сбежал мундире дышит уходит десять десятому правило забивает ворот проигрывает видеоповтор апельсин уго один взрывается столу дрожит дрожать рот палец красная карточка вратарь раздевалка пределами штрафной стрелку'.split()); REDT={(100.45,101.2),(82.9,83.0)}
isred=lambda w: norm(w[0]) in RED or any(a<=w[1]<b for a,b in REDT)
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(you=1500,orange=1620,throw=1600,catch=1600,door=1620,walkin=1520,gen=1560,freeze=1580,coach1=1600,flick=1520,coach2=1600,board1=1560,board2=1640,hugoq=1600,goalk=1620,longer=1640,goal1=1660,kick1=1580,goal2=1660,pen=1600,sad=1660,lose=1740,score=1580,stad=1500,bag=1720,varr=1580,rew=1500,oran2=1560,hugo2=1600,alone=1620,watch1=1520,watch2=1620,boom17=1600,slam=1640,kneeR=1700,press=1660,kneeL=1660,water=1620,miss=1620,point=1620,standup=1640,finger=1660,hugo3=1360,red=1600,gloves=1620,keeper=1640,dial=1660,zoom=1650,congr=1640,goalie=1640,rule=1745)
def norm(w): return w.lower().strip('.,!?:—…')
i=0
while i<len(WD):
    if 3.9<=WD[i][1]<8.0 or 32.9<=WD[i][1]<35.8 or 88.0<=WD[i][1]<89.0: i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0][-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0][-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=101.40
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
GRADE=dict(roul=dict(sat=.92,con=1.08),rule=dict(sat=1.04),lose=dict(sat=1.04),last=dict(lift=.006),point=dict(sat=.94),red=dict(sat=.96),handb=dict(sat=.95))
DUST={'gen','walkin','watch1','watch2','boom17','last','dial'}; CDUST=set()
EMB={}; FOG=dict(door=.10,walkin=.07,alone=.07,last=.05,coach2=.06)
SNOW={}
# иней по краям кадра: ширина в долях ширины, от -> до за план (warm: отступает)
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
FLASH=dict(you=((255,255,255),.55),stad=((255,255,255),.35),door=((0,0,0),.35),gen=((255,60,40),.22),rulebig=((0,0,0),.45),goal1=((255,255,255),.50),goal2=((255,255,255),.32),pen=((255,255,255),.32),sad=((0,0,0),.30),varr=((120,240,255),.30),oran2=((120,240,255),.45),alone=((255,255,255),.22),watch1=((0,0,0),.35),boom17=((255,60,40),.26),kneeR=((0,0,0),.30),point=((255,50,30),.30),red=((255,40,30),.50),handb=((255,40,30),.38),congr=((255,255,255),.40),goalie=((0,0,0),.40),last=((0,0,0),.25))   # немного и мягко
WHIP={'score','orange','coach2','hugoq','bag','slam','water','finger','keeper'}   # смазанный вход (хлыст)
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
SHK=((5.90,13,6),(19.22,9,7),(23.44,4,8),(28.55,10,7),(30.84,5,9),(31.10,5,9),(31.35,5,9),(31.6,6,9),(34.25,9,7),(34.80,12,6),(41.46,7,8),(43.76,8,8),(44.26,8,7),(46.08,12,6),(48.08,8,8),(48.58,11,6),(55.12,5,8),(62.38,5,8),(69.02,14,5),(70.38,24,5),(74.34,7,8),(80.92,11,6),(85.30,6,8),(86.96,14,6),(88.08,12,6),(88.44,14,6),(97.80,8,7),(101.96,5,8),(103.02,8,6),(103.30,7,7),(103.74,9,7),(104.16,14,5))   # удары: время, сила, затухание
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
# ---------- перемотка: кадры других планов задом наперёд ----------
RW=((0,.44,'sad',.80,.10,('ПЕНАЛЬТИ',2,4)),(.44,1.02,'pen',.92,.30,('118′',3,3)),(1.02,1.46,'goal2',.92,.30,('81′',2,2)),(1.46,1.86,'kick1',.80,.05,('80′',1,2)),(1.86,2.20,'coach2',.95,.10,('ПЕРЕРЫВ',0,2)),(2.20,2.86,'dt',1,0,('ПЕРЕРЫВ',0,2)))
def rw(lt):
    for a,b,n,u0,u1,lab in RW:
        if a<=lt<b or (n=='dt' and lt>=b): break
    q=cl((lt-a)/(b-a)); u=u0+(u1-u0)*q
    if n=='dt': T0={m[0]:m[1] for m in M}; tt=(T0['catch']+.70)+(T0['throw']+.12-T0['catch']-.70)*q; n='catch' if tt>=T0['catch'] else 'throw'; return n,round((tt-T0[n])*FPS),lab,lt-a
    return n,round(u*TODO[n][-1]),lab,lt-a
def vhs(a,t,k=1.0):   # полосы плёнки, сдвиг цвета, шум
    r=np.random.default_rng(int(t*30)); h=a.shape[0]; dx=np.zeros(h,np.float32); Y=np.arange(h)
    for i in range(3): c=((t*(1.1+.35*i)+i*.37)%1.15)*h; w=26+30*i; dx+=70*k*np.exp(-((Y-c)/w)**2)*(1 if i%2 else -1)
    dx+=3*k*np.sin(Y*.31+t*60); mx=np.arange(W,dtype=np.float32)[None]+dx[:,None]; my=np.broadcast_to(Y[:,None].astype(np.float32),(h,W)); f=lambda c,o: cv2.remap(c,np.clip(mx+o,0,W-1).astype(np.float32),my,cv2.INTER_LINEAR)
    b=np.stack([f(a[...,0],9*k),f(a[...,1],0),f(a[...,2],-9*k)],-1)
    for i in range(2): c=int(((t*(.9+.5*i)+i*.5)%1.1)*h); w=int(34+20*i); y0,y1=max(0,c),min(h,c+w); b[y0:y1]=b[y0:y1]*.55+.45*(np.repeat(r.random((max(0,y1-y0+3)//4+1,W//6)),4,0)[:max(0,y1-y0)].repeat(6,1)[:,:W,None]>.62) if y1>y0 and W%6==0 else b[y0:y1]
    b*=(1-.10*k*(Y%4<2))[:,None,None]; lum=b.mean(2,keepdims=True); return b*(1-.22*k)+(lum*np.array([.62,1.0,1.06],np.float32))*.22*k
# ---------- табло, видеоповтор ----------
def bug(lab,a_,b_,hot=None):   # плашка счёта; hot: 0/1 — чья цифра подсвечена
    k=('bug',lab,a_,b_,hot)
    if k in _c: return _c[k]
    w,h=760,250; o=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle([30,34,w-30,154],26,fill=(8,12,34,235),outline=(240,244,255,255),width=5); fl=lambda x,c,v: [d.rectangle([x+(i*32 if v else 0),64+(0 if v else i*20),x+((i+1)*32 if v else 96),64+(60 if v else (i+1)*20)],fill=q) for i,q in enumerate(c)]
    fl(62,((32,66,160),(255,255,255),(214,36,40)),1); fl(w-158,((120,196,240),(255,255,255),(120,196,240)),0); [d.rectangle([x,64,x+96,124],outline=(10,10,20),width=4) for x in(62,w-158)]; f=F('RussoOne-Regular',98); 
    for t_,x,c in((str(a_),w/2-86,hot==0),(':',w/2,False),(str(b_),w/2+86,hot==1)): d.text((x,92),t_,font=f,fill=(255,214,60) if c else (255,255,255),anchor='mm')
    f=F('Montserrat',46,900); L=f.getlength(lab); d.rounded_rectangle([w/2-L/2-30,144,w/2+L/2+30,212],18,fill=(214,30,34,255),outline=(255,255,255,255),width=4); d.text((w/2,179),lab,font=f,fill=(255,255,255),anchor='mm'); _c[k]=o; return o
def hud(im,t,lt,lab=None,box=None):   # рамка видеоповтора; box=(x0,y0,x1,y1) — захват цели
    d=ImageDraw.Draw(im,'RGBA'); C=(120,246,255); 
    for sx,x in((1,60),(-1,W-60)):
        for sy,y in((1,250),(-1,1840)): d.line([(x,y+sy*110),(x,y),(x+sx*110,y)],fill=C+(235,),width=9,joint='curve')
    f=F('Montserrat',58,900); 
    if int(t*3)%2==0 or 1: d.polygon([(110,330),(152,304),(152,356)],fill=C+(255,)); d.polygon([(156,330),(198,304),(198,356)],fill=C+(255,))
    d.text((222,330),'VAR',font=f,fill=(255,255,255,255),anchor='lm',stroke_width=5,stroke_fill=(6,20,30,255)); g=F('Montserrat',40,900); d.text((W-100,330),f'45:{int(t*10)%60:02d}.{int(t*60)%60:02d}',font=g,fill=C+(255,),anchor='rm',stroke_width=4,stroke_fill=(6,20,30,255))
    if box:
        q=bk(lt,.12,.36,1.4); cx,cy=(box[0]+box[2])/2,(box[1]+box[3])/2; k=1+1.2*(1-q); hw,hh=(box[2]-box[0])/2*k,(box[3]-box[1])/2*k; al=int(255*cl((lt-.10)/.08))
        for sx in(-1,1):
            for sy in(-1,1): x,y=cx+sx*hw,cy+sy*hh; L=58; d.line([(x-sx*L,y),(x,y),(x,y-sy*L)],fill=(255,214,60,al),width=10,joint='curve')
        if lab and lt>.30: put(im,title(lab,'RussoOne-Regular',58,(255,214,60),None,2,8),cx,cy-hh-46,1,cl((lt-.30)/.08))
def pill(im,tx,y,c=(214,30,34),s=62,a=1,z=1):
    k=('pill',tx,c,s)
    if k not in _c: f=F('Montserrat',s,900); L=int(f.getlength(tx)); o=Image.new('RGBA',(L+130,s+90),(0,0,0,0)); d=ImageDraw.Draw(o); d.rounded_rectangle([20,20,L+110,s+70],24,fill=c+(255,),outline=(255,255,255,255),width=6); d.text((L/2+65,s/2+45),tx,font=f,fill=(255,255,255),anchor='mm'); _c[k]=o
    put(im,_c[k],W/2,y,z,a)
GOAL=((44.28,45.02),(46.52,47.12),(48.60,49.46))
def overlays(im,name,lt,t,n):
    e=n/FPS
    if name=='stad' and lt>.08: q=ss(lt,.10,.36); o=1-ss(lt,e-.22,e-.04); put(im,title('ЛУСАИЛ','Oswald',160,(255,255,255),(10,24,60),16),W/2,300+22*(1-q),1,q*o); q=ss(lt,.36,.62); put(im,title('18 ДЕКАБРЯ 2022','Oswald',86,(150,212,255),(10,24,60),10),W/2,456+18*(1-q),1,q*o)
    if name=='score': q=bk(lt,.10,.34,1.6); put(im,bug('ПЕРЕРЫВ',0,2,1),W/2,330,.6+.4*q,cl((lt-.10)/.08)) if lt>.10 else None
    B={'goal1':('80′',0,2,None),'kick1':('80′',0,2,None),'goal2':('81′',1,2,None),'pen':('118′',2,3,None),'sad':('ПЕНАЛЬТИ',2,4,1)}.get(name)
    if B:
        for g0,g1 in GOAL:
            if name in('kick1','goal2','pen') and g0<=t<g1+.5: B=(B[0],B[1]+1,B[2],0); z=1+.22*math.exp(-(t-g0)*7)*math.cos((t-g0)*20); break
        else: z=1
        a_=cl((lt-.02)/.10) if name in('goal1','goal2','pen','sad') else 1; a_*=1-ss(lt,1.18,1.30) if name=='goal1' else 1; put(im,bug(*B),W/2,330,z*(.92 if name!='sad' else 1.0),a_)
    for i,(g0,g1) in enumerate(GOAL):
        if g0<=t<g1: q=bk(t,g0,g0+.16,2.2); put(im,title('ГОЛ!','RussoOne-Regular',230,(255,220,60),(200,90,0),6,16),W/2+6*math.sin(t*50)*math.exp(-(t-g0)*6),620,(1.5-.5*q)+.05*(t-g0),cl((t-g0)/.05)*(1-ss(t,g1-.10,g1)),(-5,5,-4)[i])
    if name=='rew':
        d=ImageDraw.Draw(im,'RGBA'); lab=rw(lt)[2]; put(im,bug(*lab),W/2,330,1)
        if int(lt*7)%3<2: [d.polygon([(x-88,900),(x+62,800),(x+62,1000)],fill=(255,255,255,225),outline=(8,20,30,255)) for x in(W/2-80,W/2+76)]
    if name=='oran2': hud(im,t,lt,'АПЕЛЬСИН',(265,470,815,1230))
    if name=='hugo2': hud(im,t,lt,'УГО',(300,450,800,1160))
    if name=='alone': hud(im,t,lt); q=lt-1.42; put(im,title('СВОБОДЕН','RussoOne-Regular',92,(255,214,60),(120,60,0),2,12),W/2,560+8*math.sin(t*7),1.4-.4*bk(q,0,.18,1.8),cl(q/.06)) if q>0 else None
    if name in('watch1','watch2','boom17'):
        N=1 if name=='watch1' else 2+int(14.99*ss(lt,.0,1.55)**1.0) if name=='watch2' else 17; tk=(lt*9)%1 if name=='watch2' and lt<1.5 else 1; a_=cl(lt/.08) if name=='watch1' else 1; hot=name=='boom17'; pill(im,f'ПОВТОР {N}',330,(214,30,34) if hot else (22,60,120),84 if hot else 70,a_,1+.10*(1-tk)+(.35*math.exp(-lt*8) if hot else 0))
def compose(f,frdir=None):
    t=f/FPS; name,k,n=shot_at(f); lt=k/FPS; fr=frdir or os.environ.get('FR',D+'/frames'); p=f'{fr}/{name}/{k:04d}.jpg'
    im=None; nm0,lt0,n0=name,lt,n
    if name in VIRT: name,k,_,segt=rw(lt); p=f'{fr}/{name}/{k:04d}.jpg'
    if not STILL: im=load(fr,name,k,n)
    elif not os.path.exists(p):
        import glob; L=sorted(glob.glob(f'{fr}/{name}/0*.jpg'),key=lambda q:abs(int(q[-8:-4])-k)) or sorted(glob.glob(f'/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_{name}_[0-9][0-9].jpg'),key=lambda q:abs(int(q[-6:-4])/100-k/n)) or sorted(glob.glob('/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_you_*.jpg')); p=L[0]
    if im is None: im=Image.open(p).convert('RGB')
    if nm0 in VIRT: name=nm0; k=round(lt*FPS)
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
    if name=='rew': a=vhs(np.clip(a,0,1),t,1.0); a=a+(1-a)*.55*max(0,1-segt*14)
    if name in('oran2','hugo2','alone'): a=a*np.array([.93,1.0,1.04],np.float32)*(1-.05*((np.arange(H)//3)%2))[:,None,None]
    if name=='last' and 0<=t-104.16<.10: a=a+(1-a)*np.array([.5,.10,.06],np.float32)*(1-(t-104.16)/.10)
    if name=='roul' and 4.13<=t<4.45: q=.9*(1-(t-4.13)/.32)**1.6; a=a*(1-q)+q
    if t>=104.58: a=a*(1-ss(t,104.58,104.62))
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    overlays(im,name,lt,t,n)
    # большая надпись правила
    if 34.20<=t<36.02:
        for i,(tx,t0,c,z_) in enumerate((('ПАСУЙ',34.23,(255,255,255),170),('ТОЛЬКО ЕМУ',34.80,(255,44,38),190))):
            if t>=t0: q=bk(t,t0,t0+.18,1.6); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,10)),W/2,1440+i*190,(.7+.3*q if i==0 else 1.5-.5*q)+.03*(t-t0),cl((t-t0)/.06))
    elif 88.04<=t<89.14:
        for i,(tx,t0,c,z_) in enumerate((('ИГРА',88.06,(255,255,255),200),('РУКОЙ',88.42,(255,44,38),240))):
            if t>=t0: q=bk(t,t0,t0+.18,1.6); put(im,title(tx,'RussoOne-Regular',z_,c,(200,10,10)),W/2,1450+i*212,(1.5-.5*q)+.03*(t-t0),cl((t-t0)/.06))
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
        q=bk(t,4.20,4.38); put(im,title('КИЛИАН МБАППЕ','RussoOne-Regular',124,(255,255,255),(120,0,0)),W/2,1420,1.5-.5*q,cl((t-4.20)/.08))
        if t>5.88: q=bk(t,5.88,6.06); put(im,title('ДИКТАТОР','RussoOne-Regular',182,(255,40,34),(190,0,0)),W/2+7*math.sin((t-5.88)*60)*math.exp(-(t-5.88)*7),1584,1.6-.6*q,cl((t-5.88)/.08))
        if t>6.95: q=ss(t,6.95,7.20); put(im,title('ПАСУЙ ТОЛЬКО ЕМУ','Oswald',74,(255,240,225),(80,0,0),12,6),W/2,1752+20*(1-q),1,q)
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
