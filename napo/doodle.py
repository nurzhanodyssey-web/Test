# doodle.py — рисованные «в пейнте» вставки elba (побег с Эльбы и двадцать дней до Парижа) и court (тебя под суд) (720×1280, 60 fps) -> frames/<имя>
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
NAVY=(34,30,38); SKN=(246,214,184); GRN=(60,122,84); SEA=(150,192,206); LAND=(236,214,150)
def bich(p,x,y,k=1,r=0): p.push(x,y,k,r); p.shape(arc(0,4,78,66,pi*1.02,pi*1.98,16)+[(80,20),(40,8),(0,6),(-40,8),(-80,20)],NAVY,6); p.line(arc(0,14,62,44,pi*1.08,pi*1.92,12),3,(110,104,118)); [p.shape(p.ell(-22,-26,a,a,10),c,3) for a,c in((14,RED),(8,(250,248,240)),(4,(50,80,160)))]; p.pop()
def nap(p,x,y,k=1,t=0,walk=0,look=0,tuck=True,wink=0,hat=True):   # маленький император; ноги семенят
    a=math.sin(t*16)*walk; p.push(x,y-abs(math.cos(t*16))*5*walk*k,k,.05*a); [p.line([(s*15,-6),(s*15+16*a*s,34)],15,NAVY) for s in(-1,1)]; p.shape([(-44,8),(-40,-70),(-22,-92),(22,-92),(40,-70),(44,8)],GRN,6); p.shape([(-20,6),(-22,-60),(-10,-90),(10,-90),(22,-60),(20,6)],(250,246,236),4); p.line([(0,-84),(0,0)],3)
    p.line([(-38,-66),(-56,-40),(-10,-34)],15,GRN) if tuck else p.line([(-38,-66),(-74,-96-14*math.sin(t*14))],15,GRN); p.line([(38,-66),(54,-34),(48,-8)],15,GRN)
    p.shape(p.ell(0,-122,33,36),SKN,6); eyes(p,0,-122,9,look*4,0,12); p.line([(-9,-101),(0,-98),(11,-103)],4); p.line([(-16,-140),(-4,-134)],4); p.line([(16,-140),(4,-134)],4)
    if hat: bich(p,0,-146,.78)
    p.pop()
def sold(p,x,y,k=1,t=0,ph=0,walk=1,c=(70,100,170)):
    a=math.sin(t*16+ph)*walk; p.push(x,y-abs(math.cos(t*16+ph))*5*k*walk,k); [p.line([(s*12,-4),(s*12+14*a*s,32)],12,NAVY) for s in(-1,1)]; p.shape([(-30,4),(-28,-66),(28,-66),(30,4)],c,5); p.line([(-26,-62),(24,0)],7,(250,246,236)); p.shape(p.ell(0,-88,24,25,16),SKN,5); eyes(p,2,-90,6,2,0,8); p.shape([(-26,-104),(-30,-146),(30,-146),(26,-104)],NAVY,5); p.line([(34,20),(34,-150)],6,(110,74,46)); p.line([(34,-150),(34,-186)],4,(130,134,144)); p.pop()
def wavel(p,y,t,n=5,c=(96,150,176),w=5): [p.line([(x-40,y+8*math.sin(t*3+x)),(x-14,y-10+8*math.sin(t*3+x)),(x+12,y+6*math.sin(t*3+x)),(x+38,y-8+8*math.sin(t*3+x))],w,c) for x in range(60,720,150)]
def boatd(p,x,y,t,k=1):
    p.push(x,y+7*math.sin(t*5),k,.05*math.sin(t*4)); nap(p,0,-18,.82,t,0,1); p.shape([(-120,-20),(120,-20),(84,42),(-84,42)],(168,108,62),6); a=.5*math.sin(t*9); p.line([(30,-26),(30+110*math.cos(.9+a),-26+110*math.sin(.9+a)*.9)],9,(120,78,46)); p.pop()
FRP=[(250,300),(330,250),(420,262),(500,330),(560,420),(548,520),(520,600),(560,700),(540,800),(470,860),(400,820),(330,850),(230,830),(200,740),(230,640),(200,540),(120,480),(110,430),(200,410)]
ROUTE=[(500,820),(470,740),(495,650),(440,580),(450,490),(385,430)]
def along(P,q):
    L=[math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(P,P[1:])]; s=q*sum(L)
    for (a,b),l in zip(zip(P,P[1:]),L):
        if s<=l: return (a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l)
        s-=l
    return P[-1]
def f_elba(t,boil):
    if t<1.86:   # побег с Эльбы
        im=bg('s',(172,208,216)); IM[0]=im; p=Pen(im,boil); z=1+.05*ss(t,0,1.86); p.push(360*(1-z),640*(1-z),z); [wavel(p,y,t+i) for i,y in enumerate((250,360,960,1070,1180))]
        p.shape(p.ell(250,690,230,96,26),LAND,7); p.shape([(120,640),(180,520),(250,470),(310,560),(380,640)],(190,150,96),6); p.line([(400,640),(400,540)],9,(120,78,46)); p.shape([(330,470),(480,462),(484,540),(334,548)],(250,246,236),6); p.text(407,503,'ЭЛЬБА',44)
        zz=int(t*3)%3+1; p.push(130,650,1,-1.35); sold(p,0,0,.72,0,0,0,(200,56,46)); p.pop(); [p.text(190+34*i,560-38*i,'z',44+12*i) for i in range(zz)]
        a=ss(t,.05,.62); b=ss(t,.80,1.84); 
        if t<.72: nap(p,mx(250,430,a),mx(700,742,a),.80,t,1,1); boatd_(p,520,800,t)
        else: boatd(p,520+300*b*b,800-20*b,t); [p.line([(470+300*b*b-60*i,846+8*(i%2)),(430+300*b*b-60*i,846+8*(i%2))],5,(250,250,246)) for i in range(3)]
        p.pop(); return im
    if t<3.56:   # двадцать дней: армия растёт
        im=bg('m',(196,214,206)); IM[0]=im; p=Pen(im,boil); u=t-1.86; z=1+.05*ss(u,0,1.7); p.push(360*(1-z),600*(1-z),z); p.shape([(x,y+40) for x,y in FRP],LAND,8); q=ss(u,.05,1.45); Q=[(x,y+40) for x,y in ROUTE]
        n=max(2,int(26*q)); 
        for i in range(0,n-1,2): p.line([along(Q,q*i/n),along(Q,q*(i+1)/n)],9,RED,amp=.6)
        p.shape(p.ell(385,470,16,16,12),RED,5); p.text(330,424,'ПАРИЖ',46); [p.shape([(385+s*16,468),(385+s*4,350)],INK,4) if 0 else None for s in(-1,1)]
        N=int(13*q)
        for i in range(N,0,-1): x,y=along(Q,max(0,q-.055*((i+1)//2)-.03)); sold(p,x+(26 if i%2 else -30)+8*math.sin(i*3),y+14+(i%3)*8,.42,u,i)
        x,y=along(Q,q); nap(p,x,y,.62,u,1,0,False); d=max(1,int(round(20*ss(u,.05,1.35)))); b=1+.16*max(0,1-((u*14)%1)*2)*(d<20)+.30*back(u,1.36,1.52)*(d>=20)*max(0,1-(u-1.52)*2 if u>1.52 else 1); p.pop(); p.push(360,1010,b); p.shape([(-190,-70),(190,-76),(196,70),(-186,76)],(250,246,236),7); p.text(0,-2,f'день {d}',92,RED if d>=20 else INK,3); p.pop(); return im
    im=bg('r',(226,190,170)); IM[0]=im; p=Pen(im,boil); u=t-3.56; sh=9*math.exp(-u*7)*math.sin(u*70); p.push(sh,0,1); p.shape([(0,900),(720,900),(720,1280),(0,1280)],(176,96,84),7); p.shape([(190,900),(190,420),(250,350),(360,320),(470,350),(530,420),(530,900)],(190,50,44),8); p.shape([(230,900),(230,470),(490,470),(490,900)],(224,92,80),5); p.shape([(160,900),(160,700),(220,690),(220,900)],GO,7); p.shape([(500,900),(500,690),(560,700),(560,900)],GO,7); p.shape(p.ell(360,316,34,34,16),GO,6)
    j=back(u,.02,.20,1.6); nap(p,360,mx(300,846,j),1.70,t,0,0); q=u/.62; X=mx(480,900,q); p.push(X,1040-26*abs(math.sin(u*17)),1.15,.12); [p.line([(s*16,20),(s*16+26*math.sin(u*20)*s,66)],16,NAVY) for s in(-1,1)]; p.shape(p.ell(0,-36,66,70),(90,110,180),6); p.shape(p.ell(4,-126,38,36),SKN,6); eyes(p,10,-128,8,3,0,12); p.shape(p.ell(12,-104,8,11,10),(120,40,40),3); p.shape([(-58,-30),(-116,-40),(-110,30),(-54,34)],(140,90,54),6); p.pop(); cx=mx(560,640,ss(u,0,.5)); cy=640-560*u+1400*u*u; p.push(cx,min(1130,cy),1,u*9); p.shape([(-46,24),(-56,-30),(-26,-4),(0,-42),(26,-4),(56,-30),(46,24)],GO,6); p.pop(); p.pop(); return im
def boatd_(p,x,y,t): p.push(x,y+7*math.sin(t*5),1,.05*math.sin(t*4)); p.shape([(-120,-20),(120,-20),(84,42),(-84,42)],(168,108,62),6); p.line([(30,-26),(120,50)],9,(120,78,46)); p.pop()
def judge(p,x,y,k,t,i,mad=0): p.push(x,y,k,.03*math.sin(t*5+i)); p.shape([(-80,120),(-66,-16),(66,-16),(80,120)],(150,30,36),7); p.shape([(-20,-14),(20,-14),(14,50),(-14,50)],WH,5); p.shape(p.ell(0,-72,44,50),SKN,6); [p.shape(p.ell(s*50,-92+30*j,20,18,12),(244,240,230),5) for s in(-1,1) for j in range(4)]; p.shape(arc(0,-96,56,52,pi,2*pi,14)+[(56,-88),(-56,-88)],(244,240,230),6); eyes(p,0,-74,11,0,4+0*mad,17); p.line([(-32,-100+0),(-8,-88)],7); p.line([(32,-100),(8,-88)],7); o=.35+.65*abs(math.sin(t*17+i))*mad; p.shape(p.ell(0,-42,13,5+9*o,12),(110,36,40),4); p.pop()
def f_court(t,boil):
    im=bg('c',(222,206,170)); IM[0]=im; p=Pen(im,boil); T1=.80; T2=1.46; sh=sum(12*math.exp(-max(0,t-a)*9)*math.sin((t-a)*70)*(t>a) for a in(.34,.60,T2)); z=1+.06*ss(t,0,2.16); p.push(360*(1-z)+sh,640*(1-z)+abs(sh)*.4,z); p.shape([(0,560),(720,560),(720,1280),(0,1280)],(196,168,124),4)
    for i,x in enumerate((150,360,570)): judge(p,x,330-(26 if i==1 else 0),1.12 if i==1 else 1.0,t,i,ss(t,T1-.2,T1))
    p.shape([(20,440),(700,432),(706,620),(14,628)],(140,86,52),8); [p.line([(30+170*i,450),(28+170*i,618)],5) for i in range(1,4)]
    g=-1.0*(1-ss(t%.26/.10)) if t<.62 else -1.0*(1-ss(t,1.36,T2)) if t>1.1 else 0; p.push(470,436,1,g); p.line([(0,0),(-96,0)],14,(110,66,40)); p.shape([(-130,-36),(-92,-36),(-92,34),(-130,34)],(110,66,40),6); p.pop()
    q=ss(t,T1-.1,T1+.3); p.push(360,980,1.0-.10*q); s_=4*math.sin(t*46); p.push(s_,0,1); p.shape([(-60,130),(-52,-26),(52,-26),(60,130)],RED,7); p.line([(-46,-20),(40,120)],10,WH); p.shape(p.ell(0,-76,46,50),SKN,6); eyes(p,0,-80,15,0,-5,20); [p.line([(s*14,-118),(s*32,-108+0)],6) for s in(-1,1)]; p.line([(-12,-44),(-4,-50),(5,-43),(14,-49)],5); p.shape([(-50,-112),(-56,-196),(56,-196),(50,-112)],NAVY,6); p.shape(p.ell(0,-152,16,20,12),GO,4); p.line([(0,-196),(0,-236)],12,WH); p.line([(0,-232),(0,-262)],14,RED); [p.shape(p.ell(sx*62,-96+30*((t*3+f)%1),5,8,8),(150,200,226),3) for sx,f in((-1,0),(1,.5))]; p.pop()
    p.shape([(-170,60),(170,56),(174,90),(-174,94)],(140,86,52),7); [p.line([(x,92),(x,270)],14,(140,86,52)) for x in(-150,-90,-30,30,90,150)]; p.shape([(-176,256),(176,252),(180,290),(-180,294)],(140,86,52),7); p.pop()
    for i,(x0,y0,a) in enumerate(((60,760,.30),(660,750,pi-.30))):   # пальцы-указки
        e=back(t,T1-.05+.07*i,T1+.13+.07*i,1.4)*(1-ss(t,T2-.06,T2+.02)); L=mx(-140,(110,110)[i],e); p.push(x0+math.cos(a)*L,y0+math.sin(a)*L,1.0,a); p.shape([(-260,-30),(-60,-34),(-60,34),(-260,30)],(150,30,36),6); p.shape([(-60,-32),(0,-30),(4,-14),(74,-14),(76,10),(6,14),(0,34),(-60,32)],SKN,6); p.pop()
    if t>T2-.10:
        k=mx(2.2,1,ss(t,T2-.10,T2)); p.push(360,700,k,-.16); p.line([(-290,-84),(290,-88),(296,84),(-286,88)],13,(196,26,26),True); p.text(0,-4,'ПОД СУД',118,(196,26,26),4,9.0); p.pop()
    p.pop(); return im
def frame(n,i):
    t=i/60; im={'elba':f_elba,'court':f_court}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=[(n,float(q)) for a in sys.argv[2:] for n,b in[a.split(':')] for q in b.split(',')]; S=Image.new('RGB',(len(L)*300,533))
        for k,(n,q) in enumerate(L): S.paste(frame(n,int(q*60)).resize((300,533)),(k*300,0))
        S.save('/tmp/claude-0/s/085225082230/scratchpad/bl/tm/dood.jpg')
    else:
        for n in sys.argv[1:]:
            a,b=T[n]; N=int(round((b-a)*60))+2; os.makedirs(f'{H_}/frames/{n}',exist_ok=True)
            for i in range(N): frame(n,i).save(f'{H_}/frames/{n}/{i:04d}.jpg',quality=95)
            print('OK',n,N)
