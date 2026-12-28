# doodle.py — рисованная вставка plan («он сам строил этот дом») (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
import os,sys,math,random,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
from meta import M; H_=os.path.dirname(os.path.abspath(__file__)); W,H=720,1280; SS=2; pi=math.pi
T={a:(b,c) for a,b,c in M}; F=lambda s:ImageFont.truetype(H_+'/fonts/MarckScript-Regular.ttf',max(2,int(s*SS)))
cl=lambda x,a=0,b=1:max(a,min(b,x)); ss=lambda x,a=0,b=1:(lambda q:q*q*(3-2*q))(cl((x-a)/(b-a)))
def back(t,a,b,s=2.2): q=cl((t-a)/(b-a))-1; return q*q*((s+1)*q+s)+1 if t>a else 0
INK=(28,22,24)
class Pen:
    def __init__(s,im,boil): s.d=ImageDraw.Draw(im); s.b=boil; s.n=0; s.st=[(0,0,1,0,1)]
    def push(s,x,y,k=1,r=0,ky=1): s.st.append((x,y,k,r,ky))
    def pop(s): s.st.pop()
    def tr(s,p):
        x,y=p
        for (a,b,k,r,ky) in reversed(s.st): x,y=x*k,y*k*ky; c,q=math.cos(r),math.sin(r); x,y=a+x*c-y*q,b+x*q+y*c
        return x*SS,y*SS
    def k(s): 
        k=1
        for q in s.st: k*=abs(q[2])
        return k
    def path(s,P,closed=False,amp=1.6,step=14):
        s.n+=1; r=random.Random(s.b*1000+s.n); out=[]; Q=P+[P[0]] if closed else P
        for (x0,y0),(x1,y1) in zip(Q,Q[1:]):
            n=max(1,int(math.hypot(x1-x0,y1-y0)/step)); out+=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n) for i in range(n)]
        out.append(Q[-1]); ph=[r.random()*6 for _ in range(4)]; res=[]
        for i,(x,y) in enumerate(out): res.append((x+amp*math.sin(i*.9+ph[0])+amp*.6*math.sin(i*2.1+ph[1]),y+amp*math.sin(i*.8+ph[2])+amp*.6*math.sin(i*1.9+ph[3])))
        return res
    def fill(s,P,c,off=(3,-2),amp=1.2): s.d.polygon([s.tr((x+off[0],y+off[1])) for x,y in s.path(P,True,amp)],fill=c)
    def line(s,P,w=6,c=INK,closed=False,amp=1.6):
        Q=[s.tr(p) for p in s.path(P,closed,amp)]; ww=max(1,int(w*SS*s.k())); s.d.line(Q,fill=c,width=ww,joint='curve'); r=ww/2
        for x,y in(Q[0],Q[-1]): s.d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def shape(s,P,c,w=6,ink=INK,amp=1.6): s.fill(P,c); s.line(P,w,ink,True,amp)
    def ell(s,x,y,rx,ry=None,n=22): ry=ry or rx; return [(x+rx*math.cos(2*pi*i/n),y+ry*math.sin(2*pi*i/n)) for i in range(n)]
    def text(s,x,y,t,size,c=INK,w=0,rot=0):
        f=F(size*s.k()); X,Y=s.tr((x,y)); b=f.getbbox(t,stroke_width=int(w*SS)); L=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20),(0,0,0,0)); ImageDraw.Draw(L).text((10-b[0],10-b[1]),t,font=f,fill=c,stroke_width=int(w*SS),stroke_fill=c); 
        if rot: L=L.rotate(rot,expand=True,resample=Image.BICUBIC)
        IM[0].paste(L,(int(X-L.width/2),int(Y-L.height/2)),L)
IM=[None]
def paper(boil,c=(238,220,178)):
    r=np.random.RandomState(3); n=r.randn(40,24); n=np.asarray(Image.fromarray((n*40+128).clip(0,255).astype('uint8')).resize((W*SS,H*SS),Image.BICUBIC),float)/255-.5; a=np.zeros((H*SS,W*SS,3)); a[:]=c; a+=n[...,None]*26; y,x=np.mgrid[0:H*SS,0:W*SS]; v=((x/(W*SS)-.5)**2+(y/(H*SS)-.5)**2)*1.1; a*=(1-v*.75)[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))
BG={}
def bg(k,c):
    if k not in BG: BG[k]=paper(0,c)
    return BG[k].copy()

RED=(200,40,34); GR=(44,104,78); GO=(232,184,70); WH=(250,248,240)
def eyes(p,x,y,r=13,lx=0,ly=0,gap=17): [p.shape(p.ell(x+s*gap,y,r,r*1.15,14),(255,255,255),4) or p.fill(p.ell(x+s*gap+lx,y+ly,r*.42,r*.42,8),INK,(0,0)) for s in(-1,1)]
def arc(x,y,rx,ry,a,b,n=24): return [(x+rx*math.cos(a+(b-a)*i/n),y+ry*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
mx=lambda a,b,k:a+(b-a)*k
def hatd(p,x,y,k=1,r=0,trim=(246,240,228)): p.push(x,y,k,r); p.shape([(-40,-14),(-28,-52),(28,-52),(40,-14)],(34,30,38),6); p.shape([(-84,-38),(-40,-14),(40,-14),(84,-38),(52,16),(0,24),(-52,16)],(34,30,38),6); p.line([(-82,-36),(-40,-14),(40,-14),(82,-36)],6,trim); p.shape(p.ell(-50,-4,10,10,10),RED,3); p.pop()
def feather(p,x,y,k=1,r=0): p.push(x,y,k,r); p.shape([(0,0),(16,-60),(44,-120),(66,-210),(60,-290),(28,-250),(2,-190),(-8,-110)],(250,248,240),6); p.line([(0,0),(20,-120),(52,-270)],4); [p.line([(24,-120-28*i),(44+5*i,-134-28*i)],3) for i in range(4)]; p.line([(0,0),(-6,26)],7,(30,34,70)); p.pop()
def word(p,s,cx,y,size,fn,c=INK):   # буквы по одной: fn(i,x) -> (dx,dy,масштаб,поворот°,цвет) или None
    f=F(size); w=[f.getlength(q)/SS for q in s]; x=cx-sum(w)/2; out=[]
    for i,(q,a) in enumerate(zip(s,w)):
        X=x+a/2; x+=a; out.append(X); v=fn(i,X)
        if v: dx,dy,k,r,cc=v; p.text(X+dx,y+dy,q,size*k,cc or c,3,r)
    return out
def blotd(p,x,y,r,c=(28,30,58)): p.fill([(x+r*(1+.28*math.sin(i*2.4))*math.cos(2*pi*i/26),y+r*(1+.28*math.sin(i*2.4))*math.sin(2*pi*i/26)) for i in range(26)],c,(0,0),1.5)
def lamp(p,x,y,t): p.shape([(x-34,y),(x+34,y),(x+26,y-16),(x-26,y-16)],GO,5); p.shape([(x-14,y-16),(x+14,y-16),(x+13,y-120),(x-13,y-120)],WH,5); h=8*math.sin(t*13); p.shape([(x-14,y-134),(x+h*.4,y-186-h),(x+14,y-134),(x,y-124)],(255,190,60),5)

WH=(252,246,232); RD=(206,48,40); WD=(188,128,70); YL=(240,196,80); GN=(74,128,84); BL=(70,110,150)
def mx(a,b,u): return a+(b-a)*u
def man(p,x,y,k,t,flip=1):   # бегущий человечек в жёлтом, одна нога босая
    q=t*19; p.push(x,y-abs(math.sin(q))*5,k*1); f=flip
    for s in(0,pi): a=.75*math.sin(q+s); p.line([(0,-34),(f*16*math.sin(a),-16),(f*(16*math.sin(a)-10*max(0,-math.cos(q+s))),0)],8,(50,70,110)); p.line([(0,-62),(f*22*math.sin(a+pi),-46)],7,YL)
    p.shape([(-12,-72),(12,-72),(15,-32),(-15,-32)],YL,4); p.shape(p.ell(0,-90,17,19),(240,200,158),4); p.fill(arc(0,-94,18,17,pi,2*pi),(190,96,40),(0,0)); [p.fill(p.ell(f*7+s*5,-90,3),INK,(0,0)) for s in(-1,1)]; p.fill(p.ell(f*7,-79,4,5),(120,30,30),(0,0)); p.pop()
def bricks(p,x,y,w,h): p.shape([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],(190,84,60),5); [p.line([(x+3,y+h*j/4),(x+w-3,y+h*j/4)],3,(250,226,196)) for j in(1,2,3)]; [p.line([(x+w*(.33+.3*(j%2)),y+h*j/4),(x+w*(.33+.3*(j%2)),y+h*(j+1)/4)],3,(250,226,196)) for j in range(4)]
ROUTE=[(150,980),(560,980),(560,820),(170,820),(170,660),(410,660),(410,500),(560,500)]
def along(u):
    L=[math.dist(a,b) for a,b in zip(ROUTE,ROUTE[1:])]; d=u*sum(L)
    for a,b,l in zip(ROUTE,ROUTE[1:],L):
        if d<=l: return a[0]+(b[0]-a[0])*d/l,a[1]+(b[1]-a[1])*d/l,(1 if b[0]>=a[0] else -1)
        d-=l
    return *ROUTE[-1],1
def f_plan(t,boil):   # Холмс-великан держит дом-лабиринт, человечек мечется внутри
    im=bg('p',(196,214,206)); IM[0]=im; p=Pen(im,boil); up=back(t,.0,.30,1.3); mxx,myy,fl=along(cl(t/1.5)*.98)
    p.push(0,(1-up)*520); br=5*math.sin(t*6)
    # великан: котелок, глаза следят, усы, улыбка растёт
    X,Y=360,280+br; p.shape([(120,1300),(90,560),(210,430),(510,430),(630,560),(600,1300)],(66,50,42),9); p.shape(p.ell(X,Y,150,165,30),(236,190,150),9); p.shape([(150,Y-86),(180,Y-104),(540,Y-104),(570,Y-86),(540,Y-70),(180,Y-70)],(44,34,30),8); p.shape(arc(X,Y-100,132,128,pi,2*pi),(44,34,30),8); p.shape([(X-132,Y-128),(X+132,Y-128),(X+132,Y-102),(X-132,Y-102)],RD,5)
    lx=cl((mxx-360)/200,-1,1)*13; ly=9; bl=.12 if .62<t<.70 else 1; eyes(p,X,Y-22,36*1,lx,ly*bl,58); [p.line([(X+s*20,Y-66),(X+s*92,Y-78+(6 if s>0 else 0))],10) for s in(-1,1)]
    g=ss(t,.5,1.1); p.shape([(X-20-70*g,Y+72)]+arc(X,Y+72,20+70*g,16+44*g,pi,0)[::-1]*0+[(X+20+70*g,Y+72)]+arc(X,Y+72,20+70*g,14+44*g,0,pi)[1:-1],WH,6); [p.line([(X+k*26*g,Y+74),(X+k*26*g,Y+80+30*g*(1-abs(k)/4))],4) for k in range(-2,3)] if g>.2 else 0; p.shape([(X-118,Y+40),(X-60,Y+36),(X,Y+52),(X+60,Y+36),(X+118,Y+40),(X+96,Y+74),(X,Y+70),(X-96,Y+74)],(84,46,26),6)
    # дом в разрезе
    hx0,hx1,hy0,hy1=80,640,410,1000; p.shape([(50,hy0),(360,hy0-0),(670,hy0),(640,hy0-46),(80,hy0-46)],(120,56,48),8); p.shape([(hx0,hy0),(hx1,hy0),(hx1,hy1),(hx0,hy1)],(246,226,176),9)
    for k,y in enumerate((510,670,830)): a=ss(t,.06+.05*k,.22+.05*k); p.line([(hx0,y),(hx0+(hx1-hx0)*a,y)],8)
    for k,(x,y0,y1) in enumerate(((260,420,510),(470,510,670),(300,670,830),(430,830,1000),(500,420,510))): a=ss(t,.12+.04*k,.26+.04*k); p.line([(x,y0),(x,y0+(y1-y0)*a)],7) if a>0 else 0
    q=lambda k: back(t,.16+.07*k,.32+.07*k,2)
    for k,f in enumerate((lambda:bricks(p,-34,-88,68,88),lambda:[p.line([(-50+22*j,-22*j),(-50+22*j,-22*(j+1)),(-28+22*j,-22*(j+1))],7,(150,90,50)) for j in range(5)],lambda:(p.shape([(-34,-88),(34,-88),(34,0),(-34,0)],GN,5),p.fill(p.ell(22,-42,5),YL,(0,0))),lambda:(p.shape(p.ell(0,-52,44,26),WH,6),p.fill(p.ell(lx*.9,-52,14),(120,70,30),(0,0)),p.fill(p.ell(lx*.9,-52,7),INK,(0,0))),lambda:(p.shape([(-46,-80),(46,-80),(46,0),(-46,0)],(90,84,90),6),[p.shape([(-30+24*j,0),(-22+24*j,-40-14*math.sin(t*15+j*2)),(-10+24*j,0)],(250,140,40),4) for j in range(3)]),lambda:bricks(p,-30,-70,60,70))):
        x,y=((130,666),(560,668),(210,826),(370,664),(560,996),(170,508))[k]; s=q(k)
        if t>.16+.07*k: p.push(x,y,max(.01,s)); f(); p.pop()
    # маршрут пунктиром и человечек
    N=60; P=[along(cl(t/1.5)*.98*i/N) for i in range(N+1)]
    for i in range(0,N,2): p.line([P[i][:2],P[i+1][:2]],6,RD,amp=.6)
    man(p,mxx,mxx*0+myy+4,1.05,t,fl)
    # руки на доме
    for s in(-1,1):
        x=360+s*292; [p.shape([(x-s*6,y-17),(x-s*74,y-15),(x-s*82,y),(x-s*74,y+15),(x-s*6,y+17)],(236,190,150),6) for y in(700,738,776,814)]; p.shape([(x-20*1,676),(x+34*1,676),(x+34,850),(x-20,850)],(236,190,150),7); p.shape([(x-30,850),(x+44,850),(x+60,1010),(x-40,1010)],(66,50,42),8)
    p.pop(); return im
def frame(n,i):
    t=i/60; im={'plan':f_plan}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=[(n,float(q)) for a in sys.argv[2:] for n,b in[a.split(':')] for q in b.split(',')]; S=Image.new('RGB',(len(L)*300,533))
        for k,(n,q) in enumerate(L): S.paste(frame(n,int(q*60)).resize((300,533)),(k*300,0))
        S.save('/tmp/claude-0/s/485687136820/scratchpad/bl/tm/dood.jpg')
    else:
        for n in sys.argv[1:]:
            a,b=T[n]; N=int(round((b-a)*60))+2; os.makedirs(f'{H_}/frames/{n}',exist_ok=True)
            for i in range(N): frame(n,i).save(f'{H_}/frames/{n}/{i:04d}.jpg',quality=95)
            print('OK',n,N)
