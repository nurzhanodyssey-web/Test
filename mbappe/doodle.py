# doodle.py — рисованные «в пейнте» вставки rule (все пасуют десятке) и lose (плачущий петух) (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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

SKN=(240,200,158); SK2=(150,98,64); RED=(200,40,34); BL=(48,84,170)
def eyes(p,x,y,r=13,lx=0,ly=0,gap=17): [p.shape(p.ell(x+s*gap,y,r,r*1.15,14),(255,255,255),4) or p.fill(p.ell(x+s*gap+lx,y+ly,r*.42,r*.42,8),INK,(0,0)) for s in(-1,1)]
def cloud(p,x,y,r,c=(236,234,228),w=5,seed=0,n=9):
    P=[]
    for i in range(n*6): a=2*pi*i/(n*6); q=r*(1+.13*abs(math.sin(n*a/2+seed))); P.append((x+q*math.cos(a),y+q*.80*math.sin(a)))
    p.shape(P,c,w,INK,1.2)
def dball(p,x,y,r=22,a=0):   # мячик каракулей
    p.push(x,y,1,a); p.shape(p.ell(0,0,r,r,18),(252,252,248),5); p.fill([(r*.42*math.cos(q),r*.42*math.sin(q)) for q in[2*pi*i/5-pi/2 for i in range(5)]],INK,(0,0),.5); [p.line([(r*.42*math.cos(q),r*.42*math.sin(q)),(r*.92*math.cos(q),r*.92*math.sin(q))],3) for q in[2*pi*i/5-pi/2 for i in range(5)]]; p.pop()
def crown(p,x,y,k=1,r=0): p.push(x,y,k,r); p.shape([(-50,0),(-60,-58),(-30,-30),(0,-74),(30,-30),(60,-58),(50,0)],(246,200,70),6); [p.shape(p.ell(a,b,9,9,10),RED,3) for a,b in((-60,-62),(0,-78),(60,-62))]; p.pop()
def man(p,x,y,k,f,c,num,q,skn=SKN,hair=(40,28,24),gk=0):   # игрок-каракуля: q 0 замах .. 1 удар
    p.push(x,y,k); ang=(-.9+1.9*q)*f; hx=f*(-6+10*q); kx,ky=62*math.sin(ang),-66+62*math.cos(ang)
    p.line([(-f*8,-66),(-f*12,-2),(-f*12+18*f,0)],10); p.line([(f*6,-66),(f*6+kx*.55,-66+(ky+66)*.5),(f*6+kx,ky)],10); p.line([(f*6+kx,ky),(f*6+kx+20*f*math.cos(ang*.6),ky-12*math.sin(abs(ang)))],10)
    p.shape([(-36+hx,-62),(-30+hx,-148),(30+hx,-148),(36+hx,-62)],c); p.text(hx,-106,num,44,(255,255,255) if not gk else INK,1); p.line([(-28+hx,-140),(-62+hx,-106-20*q),(-86+hx,-120-34*q)],9); p.line([(28+hx,-140),(62+hx,-112+10*q),(84+hx,-90-10*q)],9)
    p.shape(p.ell(hx*1.3,-190,38,40),skn); eyes(p,hx*1.3,-194,11,5*f,2,14); p.line(arc(hx*1.3,-176,11,7,pi+.4,2*pi-.4,8),4); p.shape([(-38+hx*1.3,-196),(-34+hx*1.3,-232),(0+hx*1.3,-242),(34+hx*1.3,-232),(38+hx*1.3,-196),(14+hx*1.3,-214),(-14+hx*1.3,-214)],hair,4); p.pop()
def dog(p,x,y,k,f,q): p.push(x,y,k); p.shape(p.ell(0,-44,50,26),(206,150,90),5); [p.line([(s,-26),(s+(6*q if s>0 else -6*q),0)],7) for s in(-34,-20,22,36)]; p.line([(-f*48,-54),(-f*76,-86+14*math.sin(q*20))],7); p.shape(p.ell(f*58,-74-10*q,26,24),(206,150,90),5); p.fill(p.ell(f*82,-76-10*q,8,7,10),INK,(0,0)); p.fill(p.ell(f*60,-82-10*q,5,6,8),INK,(0,0)); p.shape([(f*42,-94-10*q),(f*34,-66-10*q),(f*52,-72-10*q)],(150,98,54),4); p.pop()
def f_rule(t,boil):
    im=bg('r',(150,206,128)); IM[0]=im; p=Pen(im,boil); W_=(250,252,244); p.line([(40,330),(680,330),(680,1240),(40,1240)],7,W_,True); p.line(p.ell(360,800,190,170,40),7,W_,True); p.line([(40,800),(680,800)],7,W_); p.line([(200,330),(200,450),(520,450),(520,330)],7,W_)
    q=back(t,.02,.20,1.6); p.push(360,190,max(.01,q),-.04); p.text(0,0,'ПРАВИЛО № 1',80,(28,22,24),5,3); p.line([(-250,66),(0,74),(250,60)],8,RED); p.pop()
    PL=[(130,1130,1,BL,'7',(236,214,130),0),(590,1130,-1,BL,'8',INK,0),(118,600,1,BL,'4',INK,0),(606,600,-1,(236,214,60),'1',INK,1)]; C=(360,905)
    for i,(x,y,f,c,n,h,gk) in enumerate(PL):
        t0=.10+.09*i; q=back(t,t0,t0+.16,1.8); K=t0+.30
        if q>0: man(p,x,y,.92*q,f,c,n,ss(t,K-.12,K+.06),SKN if n in'71' else SK2,h,gk)
    q=back(t,.42,.58,1.6)
    if q>0: dog(p,360,1218,.92*q,1,ss(t,.70,.84))
    b=6*abs(math.sin(t*14)); q=back(t,.06,.26,1.5)
    if q>0:
        p.push(360,905-b,1.32*q); [p.line([(s*12,-62),(s*18,-2),(s*36,0)],10) for s in(-1,1)]; p.shape([(-38,-58),(-32,-150),(32,-150),(38,-58)],BL); p.text(0,-106,'10',46,(255,255,255),1); o=8*math.sin(t*12); [p.line([(s*30,-142),(s*72,-128),(s*112,-152+s*o)],10) for s in(-1,1)]; p.shape(p.ell(0,-194,40,42),SK2); eyes(p,0,-200,12,0,-2,15); p.line(arc(0,-180,14,9,.2,pi-.2,8),5); p.shape([(-40,-204),(-34,-234),(0,-242),(34,-234),(40,-204),(0,-218)],INK,3); crown(p,0,-232,.72*back(t,.30,.46,2),.06*math.sin(t*10)); p.pop()
    for i,(x,y,f,*_) in enumerate(PL+[(400,1160,1)]):   # все мячи летят к десятке, след пунктиром
        K=(.10+.09*i+.32) if i<4 else .78; e=cl((t-K)/.34); x0,y0=x+70*f,y-24; x1,y1=C[0]+(-60,64,-34,38,4)[i],C[1]-(6,8,58,60,-2)[i]
        if t>K:
            for j in range(1,int(e*11)): u=j/11; p.fill(p.ell(x0+(x1-x0)*u,y0+(y1-y0)*u-150*u*(1-u),6,6,8),RED,(0,0))
            dball(p,x0+(x1-x0)*e,y0+(y1-y0)*e-150*e*(1-e)-10*abs(math.sin((t-K)*9))*(e>=1),25,(t-K)*9*(e<1))
        elif t>.10+.09*i+.1: dball(p,x0-10*f,y0,25,0)
    return im
def f_lose(t,boil):
    im=bg('l',(186,206,230)); IM[0]=im; p=Pen(im,boil); G=1090; R_=random.Random(5); p.fill([(-20,G),(740,G-8),(740,1300),(-20,1300)],(120,176,104),(0,0)); p.line([(-10,G),(300,G+5),(730,G-8)],6)
    q=back(t,.02,.22,1.5); p.push(360,310,max(.01,q),.03*math.sin(t*9)); p.shape([(-270,-110),(270,-110),(270,104),(-270,104)],(44,52,84),8); [p.shape([(s*200-46,-52),(s*200+46,-52),(s*200+46,28),(s*200-46,28)],(255,255,255),4) for s in(-1,1)]; [p.fill([(-246+31*i,-52),(-215+31*i,-52),(-215+31*i,28),(-246+31*i,28)],c,(0,0)) for i,c in enumerate((BL,(255,255,255),RED))]; [p.fill([(154,a),(246,a),(246,a+27),(154,a+27)],c,(0,0)) for a,c in((-52,(130,196,236)),(-25,(255,255,255)),(2,(130,196,236)))]; [p.line([(s*200-46,-52),(s*200+46,-52),(s*200+46,28),(s*200-46,28)],5,INK,True) for s in(-1,1)]; p.text(0,-14,'2 : 4',104,(255,226,90),5); p.pop()
    ln=1-(1-cl((t-.05)/.5))**2; z=1+.07*ss(t,0,1.5); sb=6*math.sin(t*26)
    P=[(360+(250*(.35+.65*ln))*math.cos(a)*(1+.05*math.sin(5*a+1)),G+80+44*(.4+.6*ln)*math.sin(a)) for a in[2*pi*i/36 for i in range(36)]]; p.shape(P,(140,200,240),5)
    p.push(360,G+40,1.5*z,.02*math.sin(t*13)); p.shape([(-104,-8),(-70,-46),(60,-52),(108,-10),(70,12),(-80,14)],(250,250,246),6); [p.fill(p.ell(x,y,18,11,9),INK,(0,0)) for x,y in((-50,-22),(10,-30),(62,-16))]
    for i,c in enumerate((BL,(250,250,246),RED,BL)): p.shape([(74,-70),(120+16*i,-150-26*i+6*math.sin(t*8+i)),(160-4*i,-120-34*i),(150-12*i,-66-10*i),(84,-50)],c,5)   # хвост-триколор
    p.shape([(-70,-58),(-84,-120),(-46,-176+sb*.3),(20,-168),(86,-118),(92,-66),(30,-34),(-40,-36)],BL,7); p.shape([(-6,-120),(48,-132),(84,-92),(46,-66),(4,-78)],(250,250,246),5); p.line([(20,-108),(62,-100)],4); [p.line([(s,-40),(s-6,-6),(s-24,0)],6,(230,150,50)) for s in(-20,18)]
    hy=-222+sb; p.shape([(-78,-138),(-70,hy+20),(0,hy+20),(6,-140),(-36,-112)],RED,6); p.shape(p.ell(-40,hy,52,50),(250,250,246),6); [p.shape(p.ell(-62+24*i,hy-52-8*(i==1),17,20,14),RED,5) for i in range(3)]; p.shape([(-84,hy-2),(-128,hy+10+3*math.sin(t*24)),(-86,hy+22)],(240,176,60),5); p.shape([(-84,hy+24),(-116,hy+28+8*abs(math.sin(t*13))),(-80,hy+38)],(240,176,60),4); p.shape(p.ell(-84,hy+48,12,20,12),RED,4)
    for x in(-62,-22): p.line([(x-15,hy-10),(x,hy-2),(x+15,hy-10)],7); p.line([(x-14,hy-30),(x+14,hy-24)] if x<-40 else [(x-14,hy-24),(x+14,hy-30)],5)
    for s,x0 in((-1,-70),(1,-12)):   # слёзы фонтаном
        for i in range(9): u=(t*1.6+i/9)%1; X=x0+s*(18+150*u); Y=hy-4-150*u*(1-u)*1.5+230*u*u; p.shape([(X,Y-13),(X+9,Y+4),(X,Y+13),(X-9,Y+4)],(120,196,250),4) if Y<20 else None
    p.pop()
    for i in range(26): c=((130,196,236),(255,255,255))[i%2]; x=R_.random()*720; y=((R_.random()+t*(.22+.2*R_.random()))%1)*1280; w=10*abs(math.sin(t*7+i))+3; p.fill([(x-w,y-7),(x+w,y-9),(x+w,y+7),(x-w,y+9)],c,(0,0))
    q=back(t,.55,.72,2); e=.5+.5*math.sin(t*16)
    if q>0: p.text(190,590,'КУ-КА-',74*q,INK,3,12); 
    q=back(t,.80,.98,2)
    if q>0: p.text(520,600,'РЕ-Е-Е…',(74+8*e)*q,(60,84,150),3,-10)
    return im
mix_=lambda a,b,q:a+(b-a)*q
def grow(P,q): 
    n=len(P)-1; m=q*n; i=int(m); 
    if q<=0: return []
    if i>=n: return P
    a,b=P[i],P[i+1]; f=m-i; return P[:i+1]+[(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)]
def arc(x,y,rx,ry,a,b,n=24): return [(x+rx*math.cos(a+(b-a)*i/n),y+ry*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
def frame(n,i):
    t=i/60; im={'rule':f_rule,'lose':f_lose}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
