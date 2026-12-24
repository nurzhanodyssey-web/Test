# doodle.py — рисованные «в пейнте» вставки map и elix (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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
def emperor(p,t,face='sly',pillow=False,skin=(247,214,176),mouth=0,arm=None,step=0):
    # каракуля-император, 0,0 — между ног, рост ~260
    a=10*math.sin(step*2*pi); p.line([(-16,-62),(-20-a,-6),(-34-a,-3)],8); p.line([(16,-62),(20+a,-6),(34+a,-3)],8)
    p.shape([(-44,-60),(-34,-150),(34,-150),(46,-60)],(60,50,78)); p.line([(-8,-148),(16,-62)],9,(196,44,38)); p.line([(-40,-86),(42,-84)],9,(214,170,60))
    if pillow: p.line([(-34,-140),(-66,-104),(-48,-84)],8); p.push(-66,-96,1,-.35); p.shape([(-30,-46),(30,-42),(34,42),(-32,40)],(250,250,245),5); [p.line([(-20+16*i,-30),(-18+16*i,28)],3,(120,150,210)) for i in range(3)]; p.pop()
    else: p.line([(-34,-140),(-62,-110),(-56,-78)],8)
    if arm: p.line([(34,-140),(66,-128),arm],8)
    else: p.line([(34,-140),(62,-108),(54,-78)],8)
    p.shape(p.ell(0,-196,46,50),skin); p.shape([(-62,-252),(62,-256),(60,-240),(-60,-236)],(40,34,40),5); p.line([(0,-254),(0,-272)],8)
    for i in range(6): x=-50+20*i; q=6*math.sin(t*9+i); p.line([(x,-238),(x+q,-206)],3); p.fill(p.ell(x+q,-204,5,5,10),(196,44,38),(0,0)); p.fill(p.ell(x+q*.5,-221,5,5,10),(70,150,110),(0,0))
def palace(p,on=True,q=False):
    p.shape([(-30,0),(30,0),(28,-26),(-28,-26)],(236,196,120) if on else (92,84,110),5); p.shape([(-44,-24),(44,-24),(24,-50),(-24,-50)],(178,48,40) if on else (70,46,66),5); p.line([(-44,-24),(-52,-32)],5); p.line([(44,-24),(52,-32)],5); p.fill([(-7,0),(7,0),(7,-16),(-7,-16)],(255,236,150) if on else (40,34,50),(0,0))
def paper(boil,c=(238,220,178)):
    r=np.random.RandomState(3); n=r.randn(40,24); n=np.asarray(Image.fromarray((n*40+128).clip(0,255).astype('uint8')).resize((W*SS,H*SS),Image.BICUBIC),float)/255-.5; a=np.zeros((H*SS,W*SS,3)); a[:]=c; a+=n[...,None]*26; y,x=np.mgrid[0:H*SS,0:W*SS]; v=((x/(W*SS)-.5)**2+(y/(H*SS)-.5)**2)*1.1; a*=(1-v*.75)[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))
BG={}
def bg(k,c):
    if k not in BG: BG[k]=paper(0,c)
    return BG[k].copy()
r0=random.Random(7); PAL=[]
for j in range(9):
    for i in range(6): PAL.append((62+i*119+(j%2)*18-9+r0.uniform(-16,16),300+j*112+r0.uniform(-14,14)))
ORDR=sorted(range(len(PAL)),key=lambda i:(PAL[i][0]-360)**2+(PAL[i][1]-560)**2+r0.uniform(0,60000))
HOP=[ORDR[i] for i in(3,20,9)]+[min(range(len(PAL)),key=lambda i:(PAL[i][0]-330)**2+(PAL[i][1]-655)**2)]
def f_map(t,boil):
    im=bg('m',(238,220,178)); IM[0]=im; p=Pen(im,boil); p.line([(-10,196),(90,160),(180,206),(290,150),(400,200),(520,140),(620,190),(740,150)],20,(150,140,130)); 
    for i in range(16): x=-10+i*50; y=178+24*math.sin(i*1.9); p.line([(x,y-12),(x,y-34)],12,(150,140,130))
    p.line([(-10,780),(120,730),(260,800),(400,740),(560,830),(740,770)],30,(130,176,214)); p.line([(-10,780),(120,730),(260,800),(400,740),(560,830),(740,770)],5,(80,120,170))
    dark=ss(t,1.18,1.40); L=len(PAL); HT=[.52,.80,1.06,1.32]
    for n,i in enumerate(ORDR):
        t0=.02+.78*(n/L)**.8; k=back(t,t0,t0+.16,2.6)
        if k<=0: continue
        x,y=PAL[i]; bump=0
        for h,hi in zip(HT,HOP):
            if hi==i and t>h: bump=max(bump,.22*math.exp(-(t-h)*9)*math.cos((t-h)*30))
        p.push(x,y,1.06*k*(1+.0*bump),.05*math.sin(i*2.3),1-bump); palace(p,dark<.5); p.pop()
        if t>1.42+.010*n and n%3==0 and i not in HOP[-1:]: kk=back(t,1.42+.010*n,1.56+.010*n,3); p.push(x+6,y-78,kk,.18*math.sin(i+t*5)); p.text(0,0,'?',74,(196,36,30),2.5); p.pop()
    # маршрут и прыжки
    pts=[(-60,520)]+[(PAL[i][0],PAL[i][1]-50) for i in HOP]; TT=[.22]+HT
    for a in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[a],pts[a+1]; q=cl((t-TT[a])/(TT[a+1]-TT[a])); hh=150
        for d in range(9):
            u=(d+.5)/9
            if u<q: x=x0+(x1-x0)*u; y=y0+(y1-y0)*u-4*hh*u*(1-u); p.fill(p.ell(x,y-30,7,7,10),(196,36,30),(0,0))
    if .22<t<HT[-1]+.12:
        a=max(0,min(len(HT)-1,sum(t>=h for h in HT))); a=min(a,len(HT)-1); (x0,y0),(x1,y1)=pts[a],pts[a+1]; q=cl((t-TT[a])/(TT[a+1]-TT[a])); e=q; x=x0+(x1-x0)*e; y=y0+(y1-y0)*e-4*150*e*(1-e); k=1-ss(t,HT[-1],HT[-1]+.12); fl=1 if x1>x0 else -1
        p.push(x,y+4+40*(1-k),.92*max(.01,k),.10*fl*math.sin(q*pi)); emperor(p,t,pillow=True,step=q); p.shape(p.ell(-17,-200,12,14,14),(255,255,255),4); p.shape(p.ell(17,-200,12,14,14),(255,255,255),4); lk=6*math.sin(t*14); [p.fill(p.ell(s*17+lk,-200,5,5,8),INK,(0,0)) for s in(-1,1)]; p.line([(-30,-172),(-12,-182),(0,-176),(12,-182),(30,-172)],9); p.pop()
    if t>1.50:   # выглядывает и «тсс»
        k=back(t,1.50,1.72,1.8); X,Y=PAL[HOP[-1]]; X=cl(X,170,550); p.push(X,Y-10,1.9*k); p.shape(p.ell(0,-34,44,42),(247,214,176),5); p.shape([(-60,-84),(60,-88),(58,-72),(-58,-68)],(40,34,40),4)
        for i in range(6): x=-50+20*i; p.line([(x,-70),(x+3*math.sin(t*8+i),-48)],2.5); p.fill(p.ell(x+3*math.sin(t*8+i),-46,4.5,4.5,8),(196,44,38),(0,0))
        lk=7*math.sin((t-1.5)*9); [p.shape(p.ell(s*16,-38,11,13,12),(255,255,255),3.5) or p.fill(p.ell(s*16+lk,-38,5,5,8),INK,(0,0)) for s in(-1,1)]; p.line([(-26,-10),(-10,-18),(0,-13),(10,-18),(26,-10)],7); p.line([(30,30),(16,8),(4,-14)],9,(247,214,176)); p.line([(36,30),(22,6),(9,-15)],3.5); p.line([(24,34),(10,10),(-1,-13)],3.5); p.shape([(-74,4),(74,4),(66,40),(-66,40)],(178,48,40),5); p.pop(); p.push(cl(X+170,120,590),Y-215,k); p.shape(p.ell(0,4,112,58),(255,252,240),6); p.text(0,0,'т-с-с…',78,INK,1.6,rot=8); p.pop()
    n=int(270*ss(t,.02,.80)); kk=1+.18*math.exp(-max(0,t-.8)*8)*(t>.8); p.push(360,82,kk,-.03); p.text(0,0,f'{n} дворцов',104,(196,36,30),2.4); p.pop(); return im
GL=[.30,.58,.86]
def f_elix(t,boil):
    bad=ss(t,.86,1.10); im=bg('e',(238,220,178)); IM[0]=im; p=Pen(im,boil); g=sum(ss(t,a,a+.14) for a in GL)/3; hp=1-.94*g; dz=bad
    for i in range(12): a=i*pi/6+t*.35; p.line([(360+300*math.cos(a),640+300*math.sin(a)),(360+760*math.cos(a),640+760*math.sin(a))],26,(232,196,120) if bad<.5 else (178,196,120))
    j=6*math.exp(-min([t-a for a in GL if t>=a] or [9])*10)*math.sin(t*70); sk=tuple(int(a+(b-a)*bad) for a,b in zip((247,214,176),(150,190,110))); k=back(t,0,.20,1.6); sway=.10*math.sin(t*9)*bad
    p.push(360+j,1010,2.75*k,sway); gu=max([math.sin(cl((t-a+.10)/.26)*pi) for a in GL]); ax=(58+(8-58)*0,-150); hx=86-52*gu; hy=-132-42*gu; emperor(p,t,skin=sk,arm=(hx,hy))
    p.push(hx,hy,1,-.9*gu); p.shape([(-22,-34),(24,-34),(14,-4),(-12,-4)],(214,170,60),4.5); p.line([(1,-4),(1,14)],7); p.line([(-13,15),(15,15)],7); p.fill(p.ell(1,-34,20,6,14),(168,180,192),(0,0)); p.line(p.ell(1,-34,21,7,14),3.5,INK,True); p.pop()
    if bad<.5: [p.shape(p.ell(s*17,-202,12,14-5*gu,14),(255,255,255),4) or p.fill(p.ell(s*17+3,-202+2*gu,5,5,8),INK,(0,0)) for s in(-1,1)]
    else:
        for s in(-1,1): p.shape(p.ell(s*18,-202,16,17,16),(255,255,255),4); p.line([(s*18+(1.0+.62*i)*math.cos(i*.75+t*13*s),-202+(1.0+.62*i)*math.sin(i*.75+t*13*s)) for i in range(20)],3,INK,False,.3)
    if bad>.5: p.line([(-22,-170),(-8,-160),(6,-163),(22,-172)],6); p.shape([(-6,-162),(10,-163),(9,-142),(-3,-141)],(214,70,80),4)
    p.line([(-32,-172),(-13,-183),(0,-177),(13,-183),(32,-172)],10)
    for i in range(3):
        q=((t*1.5+i/3)%1)
        if bad>.3: p.line(p.ell(-40+40*i+8*math.sin(t*8+i),-268-60*q,5+7*q,None,10),3,(90,130,60),True)
    p.pop(); kb=back(t,.05,.25,1.8); p.push(360,190,kb); p.text(0,-74,'ЖИЗНЬ ВЕЧНАЯ',62,INK,2); X=[(-250,-22),(250,-22),(250,38),(-250,38)]; p.fill(X,(250,244,226),(0,0)); c=(80,170,80) if hp>.6 else ((232,170,50) if hp>.3 else (206,40,34)); p.fill([(-246,-18),(-246+492*max(.03,hp),-18),(-246+492*max(.03,hp),34),(-246,34)],c,(0,0)); p.line(X,8,INK,True)
    hs=1+.12*math.sin(t*(12+20*g)); p.push(-284,8,1.5*hs); p.shape([(0,26),(-28,-4),(-24,-24),(-8,-24),(0,-12),(8,-24),(24,-24),(28,-4)],(206,40,34),4); p.pop(); p.pop()
    for n,a in enumerate(GL):
        q=(t-a)/.5
        if 0<q<1: p.push(104+10*n,540-150*q,1); p.text(0,0,('-20 лет','-30 лет','ой')[n],60,(206,40,34),2,rot=10-6*n); p.pop()
    if t<.92: ka=back(t,.16,.34,2); p.push(596,850,ka); p.text(0,44,'ртуть',84,(70,84,104),2,rot=6); p.line([(10,0),(16,-40),(4,-84)],7,(70,84,104)); p.line([(-14,-58),(4,-86),(26,-62)],7,(70,84,104)); p.pop()
    return im
def frame(n,i):
    t=i/60; im={'map':f_map,'elix':f_elix}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=[(n,float(q)) for a in sys.argv[2:] for n,b in[a.split(':')] for q in b.split(',')]; S=Image.new('RGB',(len(L)*300,533))
        for k,(n,q) in enumerate(L): S.paste(frame(n,int(q*60)).resize((300,533)),(k*300,0))
        S.save('/tmp/claude-0/s/085225082230/scratchpad/bl/dood.jpg')
    else:
        for n in sys.argv[1:]:
            a,b=T[n]; N=int(round((b-a)*60))+2; os.makedirs(f'{H_}/frames/{n}',exist_ok=True)
            for i in range(N): frame(n,i).save(f'{H_}/frames/{n}/{i:04d}.jpg',quality=95)
            print('OK',n,N)
