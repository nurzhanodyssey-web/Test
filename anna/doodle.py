# doodle.py — рисованные «в пейнте» вставки cluck (князь-наседка) и shootd (уснувший часовой) (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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
BRD=(150,66,34)
def ctim(p,t,arm=(96,-150),arm2=(-84,-120),mad=0,st=0):   # каракуля-Тамерлан: шлем, клин бороды, прямая хромая нога; 0,0 — между ног
    p.line([(-20,-60),(-30,-4),(-54,-2)],10); p.line([(22,-60),(40,-30),(28,-4),(50,-2)],10); [p.line([(-38,-40+13*i),(-14,-44+13*i)],5,(240,234,220)) for i in range(3)]
    p.shape([(-66,-50),(-46,-176),(46,-176),(66,-50)],(40,72,150)); p.line([(0,-176),(0,-52)],6,(236,190,80)); [p.line([(-24,-158+26*i),(24,-158+26*i)],5,(236,190,80)) for i in range(4)]; p.shape([(-58,-104),(58,-104),(60,-86),(-60,-86)],(236,190,80),4)
    p.line([(-42,-162),((-42+arm2[0])/2-14,(-162+arm2[1])/2+18),arm2],10); p.line([(42,-162),((42+arm[0])/2+14,(-162+arm[1])/2+20),arm],10)
    p.shape(p.ell(0,-222,48,50),SKN); eyes(p,0,-230,13,5,3,18); [p.line([(s*4,-244+8*mad),(s*26,-252),(s*50,-272)],9,BRD) for s in(-1,1)]; p.shape([(-34,-196),(0,-188),(34,-196),(20,-140),(0,-96),(-20,-140)],BRD,5); p.shape([(0,-206),(-24,-200),(-44,-170),(-20,-190),(0,-196),(20,-190),(44,-170),(24,-200)],BRD,4)
    p.shape([(-56,-256),(56,-256),(44,-300),(14,-336),(0,-376),(-14,-336),(-44,-300)],(170,178,190),6); p.shape([(-60,-256),(60,-256),(58,-276),(-58,-276)],(236,190,80),5); p.shape([(0,-374),(26,-404),(56,-392),(40,-366),(14,-362)],RED,5)
def head(p,x,y,k,r,i,t):   # голова-«кирпич»: глаза крестиками, язык
    c=((240,200,158),(222,176,132),(246,214,176),(206,160,120))[i%4]; p.push(x,y,k,r); p.shape(p.ell(0,0,50,46,18),c,6)
    for s in(-1,1): [p.line([(s*19-9*q,-14),(s*19+9*q,4)],5) for q in(-1,1)]
    if i%3==0: p.shape([(-46,-14),(46,-14),(34,-44),(0,-54),(-34,-44)],((196,44,38),(60,110,90),(70,96,150))[i//3%3],5)
    if i%3==1: p.shape([(-18,18),(18,18),(8,50),(-8,50)],(120,72,44),4)
    p.line([(-16,20),(0,15),(16,20)],5); p.shape([(2,18),(14,20),(12,34),(4,33)],(232,110,110),3) if i%2 else None; p.pop()
def hen(p,t,k=1):   # старый князь-шут на корзине с яйцами: 0,0 — край корзины
    fl=math.sin(t*22); b=8*abs(math.sin(t*11)); p.push(0,-b,k,.05*math.sin(t*11)); Y=(226,176,48); R=(176,42,44)
    for s in(-1,1): a=.55+.55*fl; ex,ey=s*(74+40*math.cos(a)),-104-54*math.sin(a); p.line([(s*44,-150),(ex,ey),(s*52,-96)],24,INK); p.line([(s*44,-150),(ex,ey),(s*52,-96)],14,Y if s>0 else R); [p.line([(s*(118+24*q),-150-26*q+30*math.sin(t*22+q)),(s*(138+26*q),-138-30*q+34*math.sin(t*22+q))],5,INK) for q in(0,1)]
    p.shape([(-62,0),(-50,-160),(50,-160),(62,0)],R); p.fill([(0,-156),(46,-156),(58,-4),(0,-4)],Y,(0,0)); [p.shape([(x,-120+36*i-16),(x+13,-120+36*i),(x,-120+36*i+16),(x-13,-120+36*i)],Y if x<0 else R,3) for i in range(3) for x in(-26,27)]; p.shape([(-60,-160),(-40,-138),(-20,-158),(0,-136),(20,-158),(40,-138),(60,-160),(0,-176)],(246,240,228),5)
    o=.5+.5*math.sin(t*19); p.push(6*fl,-212+4*fl,1,.10*fl); p.shape(p.ell(0,0,46,50),SKN); p.line([(-34,-34),(-10,-24)],6,(150,146,140)); p.line([(34,-34),(10,-24)],6,(150,146,140)); eyes(p,0,-10,14,0,-4,19); p.shape([(-13,14-6*o),(13,14-6*o),(34,20-7*o),(13,24-4*o)] if 0 else [(-15,14),(0,8-5*o),(15,14),(0,20)],(232,150,40),4); p.shape([(-13,17),(13,17),(0,26+18*o)],(232,150,40),4)
    for s,c in((-1,Y),(1,R)): p.shape([(s*4,-42),(s*50,-40),(s*96,-66+10*fl),(s*112,-26+14*fl),(s*92,-40+10*fl),(s*56,-86),(s*4,-84)],c,6); p.shape(p.ell(s*112,-16+14*fl,11,11,12),(236,190,80),4)
    p.pop(); p.pop()
def egg(p,x,y,r=0,k=1,cr=0): p.push(x,y,k,r); p.shape([(24*math.cos(a)*(1-.12*math.sin(-a)*(-1)),-32*math.sin(a)*(1.08 if math.sin(a)>0 else .92)) for a in[2*pi*i/20 for i in range(20)]],(252,248,238),5); p.line([(-22,-2),(-12,-12),(-4,2),(6,-10),(14,2),(22,-6)],4) if cr else None; p.pop()
def chick(p,x,y,t,k=1): p.push(x,y,k); p.shape(p.ell(0,0,30,28),(252,214,70),5); eyes(p,0,-6,8,0,-4,11); p.shape([(-7,4),(7,4),(0,14)],(232,130,40),3); [p.line([(q*7,-28),(q*11,-42)],4) for q in(-1,0,1)]; p.pop()
def anna_(p,t,x,y,k,lau=1):   # каракуля-императрица: хохочет
    o=.5+.5*math.sin(t*24); B=(92,138,206); p.push(x,y+5*o,k,.03*math.sin(t*12)); p.shape([(-190,330),(-120,-20),(-70,-96),(70,-96),(120,-20),(190,330)],B); p.shape([(-34,-90),(34,-90),(70,330),(-70,330)],(246,240,228),5); [p.shape([(x_-7,y_),(x_,y_-14),(x_+7,y_),(x_,y_+8)],INK,1) for y_ in range(-40,320,56) for x_ in(-18,20)]; p.shape([(-118,-84),(-60,-122),(60,-122),(118,-84),(60,-56),(-60,-56)],(246,240,228),5)
    p.line([(100,-60),(150,-6),(94,30)],30,INK); p.line([(100,-60),(150,-6),(94,30)],20,B); p.shape(p.ell(86,34,18,16,12),SKN,4); p.line([(-100,-60),(-164,-30),(-150+10*o,-120)],30,INK); p.line([(-100,-60),(-164,-30),(-150+10*o,-120)],20,B); p.shape(p.ell(-150+10*o,-132,18,18,12),SKN,4)
    p.shape([(-92,-120),(-96,-250),(-50,-312),(50,-312),(96,-250),(92,-120),(70,-180),(-70,-180)],(32,22,20),6); p.shape(p.ell(0,-190,72,74),SKN); [p.line([(s*46,-222),(s*30,-212),(s*14,-222)],6) for s in(-1,1)]; [p.line([(s*56,-250),(s*18,-242)],9,(32,22,20)) for s in(-1,1)]; p.shape([(-40,-182),(40,-182),(26,-150+22*o),(0,-140+26*o),(-26,-150+22*o)],(120,24,26),5); p.fill([(-30,-180),(30,-180),(28,-170),(-28,-170)],(255,255,255),(0,0)); [p.fill(p.ell(s*50,-186,11,8,10),(236,140,120),(0,0)) for s in(-1,1)]
    p.shape([(-58,-300),(-70,-366),(-36,-336),(0,-384),(36,-336),(70,-366),(58,-300)],(236,190,80),6); [p.shape(p.ell(x_,y_,9,9,10),(200,36,40),3) for x_,y_ in((-70,-370),(0,-390),(70,-370))]; p.pop()
def f_cluck(t,boil):
    im=bg('c',(244,206,190)); IM[0]=im; p=Pen(im,boil); G=1010; p.fill([(-20,G),(740,G-8),(740,1300),(-20,1300)],(196,140,104),(0,0)); p.line([(-10,G),(300,G+5),(730,G-8)],6); [p.line([(80+140*i,G+6),(-60+170*i,1290)],3,(160,106,78)) for i in range(6)]
    [p.shape([(x,250),(x+120,250),(x+120,620),(x,620)],(204,226,240),6) or p.line([(x+60,250),(x+60,620)],5) or p.line([(x,430),(x+120,430)],5) for x in(66,534)]; p.shape([(-10,150),(730,150),(730,196),(-10,196)],(236,190,80),5)
    anna_(p,t,556,770,.92*back(t,.0,.16,1.2) if t<.2 else .92); z=1+.10*ss(t,0,2.4); p.push(250,960,1.28*z)
    hen(p,t); [egg(p,-92+37*i,-14-6*(i%2),.2*(i-2.5)) for i in range(6)]; p.shape([(-134,-20),(134,-20),(104,84),(-104,84)],(206,150,82),7); [p.line([(-126+10*i,2+26*i),(-90+8*i,-8+26*i),(-54+6*i,2+26*i),(-18,-8+26*i),(18,2+26*i),(54-6*i,-8+26*i),(90-8*i,2+26*i),(126-10*i,-8+26*i)],4,(140,92,44)) for i in range(4)]
    for i in range(3):   # яйца выпрыгивают
        q=((t*1.15+.33*i)%1); x=(-1,1,-1)[i]*(120+150*q); y=-40-330*q*(1-q)*1.6+120*q; egg(p,x,y,6*q*(-1)**i,.9) if q<.97 else None
    p.pop()
    for i,(x,y,tx) in enumerate(((150,420,'КО!'),(330,360,'КО-КО!'),(236,560,'КУ-ДАХ!'))):
        t0=.22+.62*i; q=back(t,t0,t0+.14,2.4); e=1-ss(t,t0+.62,t0+.80)
        if q>0 and e>0: p.text(x+10*math.sin(t*20),y-40*(t-t0),tx,86*q*e+1,(200,34,30),3,8*(-1)**i)
    for i in range(3): q=(t*2+i/3)%1; p.text(640-10*i,470-120*q,'ха',44*math.sin(q*pi)+1,(120,40,40),2,-12)
    q=back(t,1.62,1.80,1.8); 
    if t>1.30: p.push(470,1040,1.3); egg(p,0,0,.08*math.sin(t*60)*(t<1.62),1,1) if t<1.62 else (chick(p,0,-16-14*q,t,.6+.4*q),p.shape([(-26,-4),(-14,-14),(-4,-2),(6,-14),(16,-2),(26,-10),(22,22),(0,32),(-22,22)],(252,248,238),5)); p.pop()
    if t>1.95: p.text(520,950,'?',90*back(t,1.95,2.1,2),INK,3,-10)
    return im
def sold(p,x,y,k,f=1,aim=0,t=0,slp=0,kick=0):   # каракуля-гвардеец: 0,0 — между ног
    p.push(x,y,k,0); G_=(46,112,74); [p.shape([(s*8,-60),(s*34,-60),(s*32,-6),(s*10,-6)],(240,234,220),5) for s in(-1,1)]; [p.shape([(s*6,-14),(s*46,-10),(s*46,4),(s*6,4)],INK,3) for s in(-1,1)]; p.push(-10*kick*f,0,1,.10*math.sin(t*3)*slp-.05*kick*f); p.shape([(-52,-50),(-42,-176),(42,-176),(52,-50)],G_); p.shape([(-26,-170),(26,-170),(20,-84),(-20,-84)],RED,4); [p.line([(-20,-156+20*i),(20,-156+20*i)],4,(236,190,80)) for i in range(4)]; p.shape([(-50,-92),(50,-92),(51,-76),(-51,-76)],(246,240,228),4)
    if aim:
        p.line([(f*34,-160),(f*84,-150)],13); p.push(f*30,-176-4*kick,1,0); p.shape([(-f*30,-4),(f*26,-12),(f*40,10),(-f*26,22)],(120,72,40),4); p.line([(f*30,-2),(f*170,-10)],12,(120,72,40)); p.line([(f*30,-10),(f*184,-18)],7,(120,126,134)); p.pop()
    p.push(8*slp*math.sin(t*3),-218+4*slp*math.sin(t*3),1,.22*slp+.08*slp*math.sin(t*3)); p.shape(p.ell(0,0,44,46),SKN)
    if slp: [p.line(arc(s*18,-8,12,9,.15,pi-.15,8),5) for s in(-1,1)]; p.line(arc(0,14,12,7,.3,pi-.3,8),4); q=.5+.5*math.sin(t*5); p.shape(p.ell(20+8*q,16,8+13*q,8+13*q,14),(214,236,250),3)
    elif aim: p.line([(-24,-12),(-8,-6)] if f>0 else [(24,-12),(8,-6)],6); p.shape(p.ell(f*16,-8,11,12,12),(255,255,255),4); p.fill(p.ell(f*20,-8,5,5,8),INK,(0,0)); p.line([(f*2,20),(f*22,18)],5)
    p.shape([(-46,-26),(46,-26),(40,-12),(-40,-12)],(206,104,44) if not aim else (90,60,40),4); hatd(p,0,-26); p.pop(); p.pop(); p.pop()
def hatd(p,x,y,k=1,r=0,hole=0): p.push(x,y,k,r); p.shape([(-78,-30),(-34,-14),(0,2),(34,-14),(78,-30),(40,6),(0,18),(-40,6)] if 0 else [(-80,-34),(-40,-16),(40,-16),(80,-34),(50,14),(0,22),(-50,14)],(34,30,38),6); p.shape([(-40,-16),(-26,-52),(26,-52),(40,-16)],(34,30,38),6); p.line([(-78,-32),(-40,-14),(40,-14),(78,-32)],5,(246,240,228)); p.shape(p.ell(-46,-6,9,9,10),RED,3); [p.fill(p.ell(x_,y_,8,8,10),(250,250,250),(0,0)) or p.line(p.ell(x_,y_,8,8,10),3,INK,True) for x_,y_ in((12,-36),(-10,2),(30,0))] if hole else None; p.pop()
def f_shootd(t,boil):
    im=bg('s',(206,220,238)); IM[0]=im; p=Pen(im,boil); G=960; TB=1.40; sh=18*math.exp(-max(0,t-TB)*7)*math.sin((t-TB)*70)*(t>TB); p.push(sh,abs(sh)*.5,1)
    p.fill([(-40,G),(760,G-10),(760,1320),(-40,1320)],(246,250,255),(0,0)); p.line([(-40,G),(200,G+8),(420,G-4),(760,G-10)],6); R_=random.Random(3); [p.fill(p.ell((R_.random()*760+20*math.sin(t+i))%760-20,((R_.random()+t*(.10+.12*R_.random()))%1)*960,5,5,8),(255,255,255),(0,0)) for i in range(46)]
    pan=ss(t,.80,1.08); p.push(-0*pan,0,1)
    z=mix_(1.75,1.0,pan); p.push(mix_(360,556,pan),G+mix_(150,60,pan),z)
    if t<TB+.03:
        [p.shape([(s*66,0),(s*66,-300),(s*54,-300),(s*54,0)],RED if s>0 else (240,240,240),5) for s in(-1,1)] if 0 else None; p.line([(66,0),(70,-330)],9,(120,72,40)); p.line([(70,-330),(71,-400)],7,(120,126,134)); sold(p,0,0,1,1,0,t,1)
        for i in range(3):
            q=(t*.9+i/3)%1; p.text(70+60*q+14*math.sin(q*9),-290-210*q,'Z',(34+50*q)*math.sin(min(1,q*3)*pi/2)+1,(60,84,150),3,-14+20*math.sin(q*6)) if t<.95 else None
    p.pop()
    if pan>0:
        for i in range(3): kq=math.exp(-max(0,t-TB)*9)*(t>TB); sold(p,mix_(-260,60+72*i,back(t,.80+.05*i,1.06+.05*i,1.1)),G+30+44*i,.98+.08*i,1,1 if t>1.0+.04*i else 0,t,0,kq)
        if 1.02<t<TB: p.text(210,430,'ПЛИ!',120*back(t,1.20,1.30,2),(200,34,30),5,6) if t>1.20 else None
    if t>TB:
        q=t-TB; 
        if q<.10: [p.shape([(x+a*math.cos(b),y+a*math.sin(b)) for j in range(16) for a,b in[((92 if j%2 else 40)*(1+q*4),j*pi/8)]],(255,214,70),6) for x,y in((290,770),(366,812),(446,850))]
        for i in range(9): e=1-(1-cl(q/.55))**2; a=i*2.4; cloud(p,mix_(330,430,e)+math.cos(a)*(40+130*e),800+math.sin(a)*(30+80*e)-90*e,(26+66*e)*(1+.03*math.sin(t*10+i))*(1-.55*ss(q,.45,.84)),(236,234,232),5,i,8)
        for i in range(8): e=1-(1-cl(q/.5))**2; a=i*2.4; cloud(p,560+math.cos(a)*(30+90*e),900+math.sin(a)*(30+80*e)-40*e,(20+58*e)*(1-.75*ss(q,.40,.84)),(250,252,255),5,i+4,8)
        y=G-160-640*q+1260*q*q if q<.62 else G+30; y=min(y,G+30); hatd(p,556,y,1.35,0 if q>.62 else 7*q*(1-ss(q,.4,.62)),1)
    p.pop(); p.pop(); return im
mix_=lambda a,b,q:a+(b-a)*q
def grow(P,q): 
    n=len(P)-1; m=q*n; i=int(m); 
    if q<=0: return []
    if i>=n: return P
    a,b=P[i],P[i+1]; f=m-i; return P[:i+1]+[(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)]
def arc(x,y,rx,ry,a,b,n=24): return [(x+rx*math.cos(a+(b-a)*i/n),y+ry*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
def frame(n,i):
    t=i/60; im={'cluck':f_cluck,'shootd':f_shootd}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
