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
RED=set('сбежал приказ человек-приказ запрещены запрещён спать деньги сибирь правило одно ночь засыпаешь ошибаешься киже нет подписал никто караул ссылают пустоту три пары следов прощают получаешь видеть умер пустой еле несут скрипит перо почерком жив писарь подпись императора живой спорит гроб убьют спальне удар'.split()); REDT={(57.14,57.3)}
isred=lambda w: norm(w[0]) in RED or any(a<=w[1]<b for a,b in REDT)
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(piter=1640,hats=1640,waltz=1600,ten=1640,cash=1660,siber=1640,signq=1600,you=1640,stack=1640,sleep=1620,bump=1660,mist=1560,hook=1660,sign=1640,dare=1640,guard=1640,none=1640,exile=1640,escort=1660,tracks=1560,pardon=1640,ranks=1545,pay=1660,want=1660,died=1560,coffin=1640,carry=1660,count=1660,hear=1620,quillw=1600,line=1700,alive=1600,dead1=1600,sig=1640,yell=1660,readp=1660,look=1690,noarg=1660,ready=1620,spring=1640,bedr=1560,udar=1600,nobdy=1660)
def norm(w): return w.lower().strip('.,!?:—…«»')
i=0
while i<len(WD):
    if 3.9<=WD[i][1]<9.6 or 21.2<=WD[i][1]<22.8: i+=1; continue      # эти слова показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0].rstrip('»')[-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0].rstrip('»')[-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').replace('«','').replace('»','').strip('.,—').upper(),isred(x)) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=96.64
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
GRADE=dict(roul=dict(sat=.92,con=1.08),mist=dict(sat=1.04),ranks=dict(sat=1.04),last=dict(lift=.008),quillw=dict(sat=.90),look=dict(sat=.92),bedr=dict(sat=.96))
DUST={'you','stack','sleep','hook','count','hear','quillw','line','want','bedr','last','coffin'}; CDUST=set()
EMB={}; FOG=dict(want=.06,quillw=.05,ten=.07,spring=.10,last=.05,exile=.06,tracks=.05,bedr=.05)
SNOW=dict(piter=80,hats=60,cash=60,siber=90,guard=80,none=70,exile=110,escort=130,tracks=120,pardon=70,carry=100,ten=70,spring=46)
FROST=dict(exile=(.05,.10),escort=(.08,.12),tracks=(.10,.15))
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
FLASH=dict(piter=((255,255,255),.60),waltz=((0,0,0),.30),signq=((255,50,30),.34),rulebig=((0,0,0),.40),you=((0,0,0),.40),hook=((0,0,0),.40),guard=((255,255,255),.35),none=((255,60,40),.24),pardon=((255,255,255),.45),died=((0,0,0),.30),coffin=((0,0,0),.40),carry=((255,255,255),.26),quillw=((0,0,0),.45),dead1=((255,50,30),.22),yell=((255,255,255),.26),look=((255,50,30),.22),ready=((0,0,0),.45),spring=((0,0,0),.35),bedr=((0,0,0),.30),last=((0,0,0),.40))   # немного и мягко
WHIP={'hats','cash','siber','stack','exile','pay','sig','readp','nobdy'}   # смазанный вход (хлыст)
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
SHK=((5.46,13,6),(10.62,7,8),(12.52,9,7),(18.71,8,5),(21.37,10,7),(21.94,14,6),(25.54,12,6),(28.76,8,8),(32.32,9,7),(41.58,7,8),(41.96,8,6),(43.36,6,9),(48.17,5,8),(51.58,6,9),(52.72,8,8),(53.88,12,6),(59.10,9,7),(61.54,6,9),(65.0,7,8),(65.94,7,10),(66.12,7,10),(66.30,7,10),(72.80,8,8),(77.48,13,6),(78.16,8,8),(80.95,8,5),(84.02,6,8),(88.02,12,7),(88.32,9,11),(88.62,10,11),(88.92,11,11),(91.79,6,9),(94.30,9,7))   # удары: время, сила, затухание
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
def overlays(im,name,lt,t,n):
    e=n/FPS
    if name=='piter' and lt>.10: q=ss(lt,.12,.40); o=1-ss(lt,e-.24,e-.04); put(im,title('ПЕТЕРБУРГ','Oswald',150,(255,255,255),(10,24,60),14),W/2,300+22*(1-q),1,q*o); q=ss(lt,1.02,1.28); put(im,title('1800 ГОД','Oswald',92,(255,214,120),(40,20,0),12),W/2,452+18*(1-q),1,q*o) if lt>1.0 else None
    if name in('hats','waltz') and lt>(.78 if name=='hats' else .72):   # печать «запрещено»
        t0=.78 if name=='hats' else .72; q=bk(lt,t0,t0+.16,1.8); put(im,ban(),W/2,360,1.7-.7*q,cl((lt-t0)/.05)*(1-ss(lt,e-.10,e)),-7 if name=='hats' else 6)
    if name=='spring': q=ss(lt,.10,.40); put(im,title('МАРТ 1801','Oswald',104,(220,232,255),(10,20,60),12),W/2,300+18*(1-q),1,q*(1-ss(lt,e-.24,e-.04)))
def ban():
    if 'ban' in _c: return _c['ban']
    f=F('RussoOne-Regular',104); L=int(f.getlength('ЗАПРЕЩЕНО')); o=Image.new('RGBA',(L+150,230),(0,0,0,0)); d=ImageDraw.Draw(o); C=(226,26,30,255); d.rounded_rectangle([20,20,L+130,210],20,fill=(255,246,236,215),outline=C,width=14); d.rounded_rectangle([42,42,L+108,188],12,outline=C,width=5); d.text((L/2+75,113),'ЗАПРЕЩЕНО',font=f,fill=C,anchor='mm')
    r=np.random.default_rng(4); n=np.asarray(Image.fromarray(r.normal(0,1,(58,(L+150)//4)).astype(np.float32),mode='F').resize(o.size,Image.BICUBIC)); a=np.asarray(o).copy(); a[...,3]=(a[...,3]*np.clip(1.25-.55*(n>1.15)-.1*n,0,1)).clip(0,255).astype(np.uint8); _c['ban']=Image.fromarray(a); return _c['ban']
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
    if name=='roul' and 4.13<=t<4.45: q=.9*(1-(t-4.13)/.32)**1.6; a=a*(1-q)+q
    if t>=END-.24: a=a*(1-ss(t,END-.24,END-.16))
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    overlays(im,name,lt,t,n)
    # большая надпись правила
    if 21.34<=t<23.10:
        for i,(tx,t0,c,z_) in enumerate((('НЕ СПОРЬ',21.37,(255,255,255),190),('С ПРИКАЗОМ',21.94,(255,44,38),190))):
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
        q=bk(t,4.20,4.38); put(im,title('ПАВЕЛ ПЕРВЫЙ','RussoOne-Regular',132,(255,255,255),(120,0,0)),W/2,1420,1.5-.5*q,cl((t-4.20)/.08))
        if t>5.46: q=bk(t,5.46,5.64); put(im,title('ЧЕЛОВЕК-ПРИКАЗ','RussoOne-Regular',132,(255,40,34),(190,0,0)),W/2+7*math.sin((t-5.46)*60)*math.exp(-(t-5.46)*7),1584,1.6-.6*q,cl((t-5.46)/.08))
        if t>6.66: q=ss(t,6.66,6.90); put(im,title('НЕ СПОРЬ С ПРИКАЗОМ','Oswald',74,(255,240,225),(80,0,0),12,6),W/2,1752+20*(1-q),1,q)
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
