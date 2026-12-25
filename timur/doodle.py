# doodle.py — рисованные «в пейнте» вставки talk, mace и draw (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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

SKN=(240,200,158); RED=(196,36,30)
def turban(p,x,y,k=1,c=(250,246,232),top=(196,44,38)):   # каракуля-чалма
    p.push(x,y,k); p.shape(p.ell(0,-40,22,20),top,5); p.shape(p.ell(0,-14,58,28),c,6); [p.line([(-50+8*i,-8-4*i),(-10+14*i,-34+6*i),(34+8*i,-24+8*i)],3) for i in range(3)]; p.pop()
def eyes(p,x,y,r=13,lx=0,ly=0,gap=17): [p.shape(p.ell(x+s*gap,y,r,r*1.15,14),(255,255,255),4) or p.fill(p.ell(x+s*gap+lx,y+ly,r*.42,r*.42,8),INK,(0,0)) for s in(-1,1)]
def stash(p,x,y,k=1,up=0): p.push(x,y,k); p.shape([(-44,6-up),(-24,-10),(0,-2),(24,-10),(44,6-up),(20,6),(0,8),(-20,6)],INK,3); p.pop()
def smoker(p,t,x,y,k,rob,vst,fl,mouth=0,puff=0,look=0):   # сидит по-турецки с трубкой
    p.push(x,y,k); p.k; f=fl; p.shape([(-92,-8),(-60,-46),(60,-46),(92,-8),(60,10),(-60,10)],rob); p.shape([(-50,-34),(-42,-128),(42,-128),(52,-34)],vst); p.line([(0,-126),(0,-40)],4)
    hx=f*(62+4*math.sin(t*6)); p.line([(f*36,-116),(f*70,-84),(hx,-104)],8); p.line([(f*30,-150),(hx,-106),(f*128,-60)],6,(120,72,40)); p.shape([(f*118,-78),(f*142,-70),(f*138,-48),(f*114,-54)],(176,96,50),4); g=.5+.5*math.sin(t*10); p.fill(p.ell(f*130,-72,9,5,10),(255,int(120+90*g),50),(0,0))
    p.shape(p.ell(0,-172,42,42),SKN); eyes(p,0,-180,11,look,-3); turban(p,0,-206); stash(p,0,-154,.8,3*math.sin(t*14)*mouth); p.fill(p.ell(0,-140,9,3+7*mouth,12),(90,24,20),(0,0)); p.pop()
def cloud(p,x,y,r,c=(236,234,228),w=5,seed=0,n=9):
    P=[]
    for i in range(n*6): a=2*pi*i/(n*6); q=r*(1+.13*abs(math.sin(n*a/2+seed))); P.append((x+q*math.cos(a),y+q*.80*math.sin(a)))
    p.shape(P,c,w,INK,1.2)
def f_talk(t,boil):
    im=bg('t',(240,214,164)); IM[0]=im; p=Pen(im,boil); p.fill([(-10,1070),(730,1060),(730,1290),(-10,1290)],(200,92,60),(0,0)); [p.line([(-10,1100+60*i),(730,1094+60*i)],7,(240,196,90) if i%2 else (60,110,90)) for i in range(4)]; p.line([(-10,1068),(730,1060)],6)
    T2=.86; k1=back(t,0,.18,1.8); k2=back(t,.05,.24,1.8); b=back(t,T2,T2+.24,1.7); tl=max(0,math.sin(t*22))*(t>T2)
    smoker(p,t,196,1160,1.62*k1,(70,96,150),(150,60,52),-1 if 0 else 1,tl,0,6*(t>T2)); smoker(p,t+.6,528,1168,1.62*k2,(92,64,110),(60,120,88),-1,max(0,math.sin(t*22+2.6))*(t>T2),0,-6*(t>T2))
    for i in range(9):   # клубы дыма
        t0=.10+.085*i; q=(t-t0)/1.0
        if q>0: e=1-(1-min(1,q))**2; sx=(330 if i%2 else 392); x=sx+(360+90*math.sin(i*2.1)-sx)*e; y=1010-(460+34*(i%4))*e; r=(18+58*e)*(1-.45*b); cloud(p,x,y,r,(238,236,230),4.5,i,7)
    if t<T2+.1: kk=back(t,.12,.28,2.6)*(1-ss(t,T2-.06,T2+.06)); p.push(360,250,max(.01,kk),-.05); p.text(0,0,'пых-пых',128,RED,2.6); p.pop()
    if b>0:   # в дыму — он сам, с ослиными ушами
        p.push(360,440,b,.02*math.sin(t*5)); cloud(p,0,0,262,(246,244,238),7,.6,11); p.push(0,150,1.25); h=.12*math.sin(t*13)
        for s in(-1,1): p.push(s*40,-226,1,s*(.34+h)); p.shape([(-15,0),(-19,-62),(0,-104),(19,-62),(15,0)],(150,138,128),5); p.fill([(-7,-8),(-8,-56),(0,-82),(8,-56),(7,-8)],(236,170,160),(0,0)); p.pop()
        p.shape([(-74,4),(-50,-84),(50,-84),(74,4)],RED); p.line([(0,-84),(0,2)],6,(224,176,60)); p.shape(p.ell(0,-126,50,50),SKN); eyes(p,0,-136,13,0,0,18); p.line([(-34,-160),(-14,-152),(0,-157),(14,-152),(34,-160)],10); turban(p,0,-168,1.18); stash(p,0,-104,.95); p.shape([(-10,-92),(12,-92),(10,-62-4*math.sin(t*16)),(-6,-62-4*math.sin(t*16))],(226,92,96),4); p.pop(); p.pop()
        for i,(x,y,s_,r) in enumerate(((104,716,80,8),(574,704,68,-7),(362,790,70,3))): kk=back(t,T2+.16+.15*i,T2+.32+.15*i,2.4); (p.push(x,y+6*math.sin(t*9+i),max(.01,kk)),p.text(0,0,('бла','бла-бла','бла!')[i],s_,INK,1.8,rot=r),p.pop()) if kk>0 else None
    return im
def bulava(p,x,y,k,r,lab=0,rl=0):   # булава: головка в 0,0, рукоять вверх
    p.push(x,y,k,r); p.shape([(-9,-250),(9,-250),(9,-40),(-9,-40)],(120,70,40),6); p.shape(p.ell(0,-258,16,14),(224,176,60),5)
    for i in range(8): a=i*pi/4+.2; p.shape([(52*math.cos(a-.18),52*math.sin(a-.18)),(88*math.cos(a),88*math.sin(a)),(52*math.cos(a+.18),52*math.sin(a+.18))],(236,190,80),5)
    p.shape(p.ell(0,0,60,60),(224,170,52),6)
    if lab: p.push(0,2,lab,-r-rl); p.text(0,-14,'60',70,INK,2.2); p.text(0,32,'кг',44,INK,1.6); p.pop()
    p.pop()
def sultan(p,t,arm=(96,-210),mad=0,st=0,lean=0):   # каракуля-султан, 0,0 — между ног
    a=12*math.sin(st*2*pi); p.line([(-18,-60),(-24-a,-6),(-42-a,-3)],9); p.line([(18,-60),(24+a,-6),(42+a,-3)],9); p.shape([(-62,-52),(-42,-168),(42,-168),(62,-52)],RED); p.line([(0,-168),(0,-54)],7,(240,200,90)); [p.line([(-20,-150+24*i),(20,-150+24*i)],5,(240,200,90)) for i in range(4)]; p.shape([(-52,-98),(52,-98),(54,-82),(-54,-82)],(250,246,232),4); p.line([(-40,-156),(-74,-120),(-46,-92)],9); p.line([(40,-156),((40+arm[0])/2+10,(-156+arm[1])/2+16),arm],9)
    p.shape(p.ell(0,-212,46,46),SKN); eyes(p,0,-220,12,4,-4,17); p.line([(-34,-244+6*mad),(-14,-236+6*mad),(0,-240+6*mad),(14,-236+6*mad),(34,-244+6*mad)],10); turban(p,0,-250,1.12); [p.line([(s*4,-316),(s*16,-352),(s*30,-372)],6,(250,246,232) if 0 else INK) for s in(-1,1)]; stash(p,0,-194,.95,4); p.shape([(-34,-186),(0,-178),(34,-186),(20,-152),(0,-142),(-20,-152)],INK,3)
def guard(p,t,x,y,k,f,push=0,r=0):
    p.push(x,y,k,r); p.line([(-14,-56),(-20,0),(-34,2)],8); p.line([(14,-56),(20,0),(34,2)],8); p.shape([(-40,-52),(-30,-134),(30,-134),(40,-52)],(60,96,160)); p.shape([(-42,-86),(42,-86),(42,-72),(-42,-72)],(240,200,90),4); [p.line([(s*26,-124),(f*(56+14*s),-112),(f*92,-118-14*s)],8) for s in(-1,1)]; p.shape(p.ell(0,-168,36,36),SKN); eyes(p,0,-174,10,f*4,0,13); p.shape([(-30,-196),(30,-196),(26,-268),(-22,-268)],(250,246,232),5); p.shape([(-32,-206),(32,-206),(32,-192),(-32,-192)],(224,176,60),4); stash(p,0,-156,.6); p.line([(-10,-144),(0,-148),(10,-144)],5); 
    for i in range(3):
        q=(t*1.9+i/3)%1; p.fill(p.ell(-f*(40+36*q),-196-30*math.sin(q*pi)+30*q,5,8,10),(90,160,220),(0,0))
    p.pop()
def f_mace(t,boil):
    im=bg('c',(238,220,178)); IM[0]=im; p=Pen(im,boil); G=1060; p.fill([(-10,G),(730,G-6),(730,1290),(-10,1290)],(196,168,120),(0,0)); p.line([(-10,G),(240,G+6),(480,G-6),(730,G)],6)
    for i in range(5): x=70+150*i; p.shape([(x-36,300),(x+36,300),(x+36,250),(x,206),(x-36,250)],(150,190,196),5); p.line([(x,300),(x,226)],4); p.line([(x-34,262),(x+34,262)],4)
    A,B=2.02,2.62; gr=ss(t,A,A+.30); spin=0 if t<A+.26 else .5*(cl((t-A-.26)/1.0)**2)*30+ (max(0,t-A-1.26))*30; fly=ss(t,2.98,3.74); wob=5*math.sin(t*46)*(t<A)*(t>.2); up=250*fly*fly*1.3
    kb=back(t,.02,.22,1.6); bl=ss(t,2.72,3.16)
    for s in(-1,1): guard(p,t+s,360+s*(168+bl*430),G+4-bl*190+6*math.sin(t*23+s)*(t<A),1.22*kb,-s,1,s*(.16*(t<A)+bl*3.2))
    if t<A: bulava(p,360+wob,G-66,1.25*kb,.05*math.sin(t*38)*(t>.3),back(t,1.28,1.48,2.6))
    else:
        x0=360; p.push(x0,G+2-up,1.30,.05*math.sin(t*20)*fly); k=back(t,A-.02,A+.20,1.6); ax,ay=44,-330; h=(92+(ax-92)*gr,-250+(ay+250)*gr); p.push(0,0,k); sultan(p,t,h,.6,t*3*(fly>0)); p.pop(); 
        a=pi*(1-gr)*.0+spin; bl_=ss(t,2.75,3.05)
        if bl_>.4: 
            for j in range(3): p.line(p.ell(h[0],h[1]-6,150+60*j,20+9*j,26),4,(150,120,80),True)
        p.push(h[0],h[1],.86,0,1-.72*bl_); aa=pi*gr+spin; p.push(0,0,1,aa); bulava(p,0,250*.55+0,1,0,1-bl_,aa); p.pop(); p.pop(); p.pop()
    k=back(t,1.28,1.48,2.4)*(1-ss(t,A-.02,A+.12))
    if k>0: p.push(360,480,k,-.05); p.text(0,0,'60 кило!',150,RED,3); p.pop(); [p.line([(360+q*20,720),(360+q*46,650)],7,RED) for q in(-3,-1,1,3)] if 1.34<t<1.9 else None
    k=back(t,2.66,2.84,2.4)
    if k>0: p.push(360,140,k,.03*math.sin(t*20)); p.text(0,0,'одной рукой!',120,RED,2.6); p.pop()
    if t>3.0:
        for i in range(8): q=((t*2.2+i/8)%1); s=1 if i%2 else -1; p.line([(360+s*(60+260*q),G-10-20*(i%3)),(360+s*(120+300*q),G-16-24*(i%3))],6,(170,140,96))
    return im
def grow(P,q): 
    n=len(P)-1; m=q*n; i=int(m); 
    if q<=0: return []
    if i>=n: return P
    a,b=P[i],P[i+1]; f=m-i; return P[:i+1]+[(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)]
def arc(x,y,rx,ry,a,b,n=24): return [(x+rx*math.cos(a+(b-a)*i/n),y+ry*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
CN=[None]
def f_draw(t,boil):   # уголь на штукатурке
    if CN[0] is None:
        base=Image.open(H_+'/tex/limew2.png').convert('RGB').resize((W*SS,W*SS)); q=Image.new('RGB',(W*SS,H*SS)); q.paste(base,(0,0)); q.paste(base.transpose(Image.FLIP_TOP_BOTTOM),(0,W*SS)); y,x=np.mgrid[0:H*SS,0:W*SS]; g=np.exp(-(((x/SS-250)/420)**2+((y/SS-760)/560)**2)); a=np.asarray(q,float)*np.stack([.30+.86*g,.24+.66*g,.24+.44*g],-1); CN[0]=(a,np.random.RandomState(5).rand(H*SS//2,W*SS//2).repeat(2,0).repeat(2,1))
    a,nz=CN[0]; m=Image.new('L',(W*SS,H*SS),0); p=Pen(m,0); X,Y=360,700; D=[]
    def st(P,t0,t1,w,c=255,am=2.2):
        q=ss(t,t0,t1); Q=grow(P,q)
        if len(Q)>1: p.line(Q,w,c,False,am); (q<1 and D.append((Q[-1],t0)))
        else: p.n+=1
    # чалма
    A=.10; st(arc(X,Y-190,200,86,pi*.92,pi*2.08),A,A+.20,17); st(arc(X,Y-190,200,74,pi*2.06,pi*2.94),A+.14,A+.32,17); st([(X-180,Y-170),(X-60,Y-262),(X+110,Y-250)],A+.26,A+.38,10,220); st([(X-150,Y-140),(X+20,Y-236),(X+176,Y-206)],A+.32,A+.46,10,220); st([(X-80,Y-124),(X+60,Y-190),(X+186,Y-166)],A+.38,A+.52,10,220)
    # лицо
    st([(X-142,Y-130),(X-148,Y+40),(X-110,Y+190),(X,Y+262),(X+110,Y+190),(X+148,Y+40),(X+142,Y-130)],A+.40,A+.70,11,235)
    B=.80; st([(X-128,Y-62),(X-90,Y-92),(X-40,Y-74),(X,Y-58)],B,B+.13,30); st([(X,Y-58),(X+40,Y-74),(X+90,Y-92),(X+128,Y-62)],B+.10,B+.23,30); st([(X-120,Y-56),(X-60,Y-74),(X+60,Y-74),(X+120,Y-56)],B+.20,B+.33,18)
    [st(arc(X+s*64,Y-8,38,28,0,2*pi),B+.30+.05*(s>0),B+.44+.05*(s>0),8,230) for s in(-1,1)]; [st(arc(X+s*64,Y-8,9,9,0,4*pi,30),B+.44,B+.52,12) for s in(-1,1)]; st([(X-10,Y-20),(X-30,Y+58),(X+16,Y+64)],B+.40,B+.54,9,220); st([(X-104,Y+118),(X-60,Y+86),(X,Y+98),(X+60,Y+86),(X+104,Y+118)],B+.46,B+.60,26)
    for i in range(9): u=-1+i/4; st([(X+u*112,Y+150+26*(1-abs(u))),(X+u*92,Y+206+40*(1-u*u)),(X+u*108,Y+180+40*(1-u*u))],B+.52+.012*i,B+.62+.012*i,12,215)
    C=1.49; st([(X+92,Y-140),(X+70,Y-40),(X+58,Y+60),(X+42,Y+120)],C,C+.16,17,255,3); [st([(X+60-4*i,Y+44*i-94+14),(X+104-6*i,Y+44*i-110+14)],C+.18+.05*i,C+.24+.05*i,10) for i in range(5)]
    p2=np.asarray(m,float)/255; gr=np.clip(p2*1.35-nz*.62*(p2<.999)-(nz>.80)*.34,0,1); al=np.asarray(Image.fromarray((gr*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)),float)/255*.93; out=a*(1-al[...,None])+np.array([22,16,16])*al[...,None]; im=Image.fromarray(out.clip(0,255).astype('uint8')); IM[0]=im; q=Pen(im,boil)
    for (x,y),t0 in D[-1:]:   # уголёк и крошка
        q.shape([(x-6,y+2),(x+16,y-34),(x+40,y-22),(x+14,y+10)],(34,28,28),4); r=random.Random(int(t*60)); [q.fill(q.ell(x+r.uniform(-22,22),y+r.uniform(4,60),2.4,2.4,6),(30,24,24),(0,0)) for _ in range(7)]
    z=1.02+.07*t/2.32+.018*math.exp(-max(0,t-C)*9)*(t>C)*math.sin((t-C)*70); w,h=W*SS/z,H*SS/z; cx,cy=W*SS/2,H*SS*.52; x0=min(max(0,cx-w/2),W*SS-w); y0=min(max(0,cy-h/2),H*SS-h); return im.transform((W*SS,H*SS),Image.EXTENT,(x0,y0,x0+w,y0+h),Image.BICUBIC)
def frame(n,i):
    t=i/60; im={'talk':f_talk,'mace':f_mace,'draw':f_draw}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
