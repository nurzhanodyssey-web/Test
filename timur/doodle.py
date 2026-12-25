# doodle.py — рисованные «в пейнте» вставки towers и wars (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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
def f_towers(t,boil):
    im=bg('t',(238,216,170)); IM[0]=im; p=Pen(im,boil); G=1070; z=1-.44*ss(t,1.10,1.75); p.push(360+40*(1-z),G+90*(1-z),z,-.02*math.sin(t*3)); p.fill([(-1200,0),(1200,-6),(1200,700),(-1200,700)],(196,160,110),(0,0)); p.line([(-1200,0),(-300,6),(300,-4),(1200,2)],6)
    R_=random.Random(4); [p.shape([(x-70,0),(x-52,-h),(x+52,-h),(x+70,0)],(206,176,130),5) or [p.shape(p.ell(x-30+30*q+(15 if j%2 else 0),-24-44*j,17,17,10),(222,196,150),4) for j in range(int(h/44)) for q in range(3)] for x,h in((-760,420),(-560,300),(560,330),(780,460),(980,260))] if z<.995 else None
    n=0; X0=70
    for row in range(11):   # ряды голов: сначала по одной, потом лавиной
        w=3
        for q in range(w):
            t0=.10+.115*n if n<9 else 1.05+.030*(n-9); n+=1; x=X0+(q-1)*96+(24 if row%2 else -24); y=-46-row*80; f=(t-t0)/.17
            if f<=0: continue
            e=min(1,f)**2; sq=.18*math.exp(-max(0,f-1)*5)*math.cos(max(0,f-1)*9)*(f>1); p.push(x,y-(900*(1-e)),1,(1-e)*.6*(-1)**n,1-sq); head(p,0,0,1,0,n,t); p.pop()
            if f>1: p.line([(x-44,y+42),(x-14,y+47),(x+16,y+42),(x+44,y+46)],9,(150,136,120))
    kb=back(t,.0,.20,1.6); h=.5+.5*math.sin(t*17); p.push(-196,0,1.22*kb,.03*math.sin(t*8.5)); ax,ay=112-14*h,-196+54*h; ctim(p,t,(ax,ay),(-92,-134+8*math.sin(t*6)),.6); p.push(ax+4,ay-4,1,.5-.7*h); p.line([(-4,8),(8,-14)],9,(120,70,40)); p.shape([(4,-16),(64,-34),(26,18)],(190,196,204),5); p.pop()
    p.push(-92,-134+8*math.sin(t*6),1); p.shape([(-40,8),(34,8),(24,50),(-30,50)],(150,110,70),5); p.shape([(-44,8),(-10,-16),(20,-8),(38,8)],(170,158,142),4); p.pop(); p.pop()
    for i in range(4): q=(t*3+i/4)%1; p.fill(p.ell(-40+30*i,-90-row*0-150*q*(1-q)*2,5,5,8),(150,136,120),(0,0)) if t<1.1 else None
    p.pop(); return im
def f_wars(t,boil):
    im=bg('t',(238,216,170)); IM[0]=im; p=Pen(im,boil); d_=ss(t,.22,.95); G=1130
    if d_>0: A=Image.new('RGB',im.size,(120,30,22)); IM[0]=im=Image.blend(im,A,.60*d_); p.d=ImageDraw.Draw(im)
    p.fill([(-10,G-70),(730,G-76),(730,1290),(-10,1290)],(170,128,86),(0,0)); p.line([(-10,G-70),(300,G-64),(730,G-76)],6); b=back(t,.20,.46,1.5); jt=8*math.sin(t*70)*(t<.24)
    def spear(x,y,r,k,fl): p.push(x,y,k,r); p.line([(0,120),(0,-150)],8,(90,54,30)); p.shape([(-13,-146),(0,-196),(13,-146)],(190,196,204),5); p.shape([(6,-128),(70,-112+6*math.sin(t*20+x)),(6,-84)],fl,4); p.pop()
    if b>0:
        K=(40,30,34); e=1-(1-cl((t-.22)/.75))**2
        for i in range(9): a=-1.15+2.3*i/8; r=(330+90*(i%2))*e; spear(360+math.sin(a)*r*.86,820-math.cos(a)*r*1.18-60*e,a*.75+.06*math.sin(t*14+i),1.05*b,(RED,(236,190,80),(40,72,150))[i%3])
        for i in range(13): a=i*2.4; q=cl((t-.22-.02*i)/.6); q=1-(1-q)**2; r=(60+92*(i%3)*.8+60)*q; cloud(p,360+math.cos(a)*r*1.12,790-math.sin(a)*r*.9-90*q,(40+74*q)*(1+.04*math.sin(t*12+i)),K,5,i,8)
        cloud(p,360,700-40*e,40+200*e,K,7,.4,11)
        for s in(-1,1):   # всадники вылетают из дыма
            q=back(t,.42+.10*(s>0),.72+.10*(s>0),1.4); p.push(360+s*(70+175*q),770-150*q+10*math.sin(t*16+s),s*.92*max(.01,q),0,1) if 0 else p.push(360+s*(70+175*q),770-150*q+10*math.sin(t*16+s),.92*max(.01,q)); f=s; p.shape([(-f*70,-10),(-f*56,-52),(f*36,-56),(f*78,-116),(f*112,-104),(f*122,-72),(f*92,-70),(f*66,-12)],(24,18,20),5,(236,190,80)); [p.line([(x*f,-14),((x+22*math.sin(t*22+x))*f,44)],9,(24,18,20)) for x in(-52,-34,40,56)]; p.shape([(-22,-56),(-14,-126),(18,-126),(24,-56)],(196,36,30),5); p.shape(p.ell(2,-148,22,22),SKN,5); p.shape([(-24,-156),(28,-156),(2,-206)],(170,178,190),5); eyes(p,2+f*5,-148,6,0,0,8); p.line([(f*14,-112),(f*62,-140),(f*116,-196)],7,(200,206,214)); p.pop()
        k=back(t,.40,.62,2.2); p.push(360,628-40*e,max(.01,k),.03*math.sin(t*15)); [p.shape([(s*30,-24),(s*112,-66),(s*100,10),(s*44,16)],(255,210,60),6) or p.fill(p.ell(s*72,-18,9,20),(20,10,10),(0,0)) for s in(-1,1)]; p.shape([(-104,52),(-52,72),(0,60),(52,72),(104,52),(74,132),(30,112),(0,140),(-30,112),(-74,132)],(255,96,40),6); p.pop()
    p.shape([(150,G-150),(570,G-150),(540,G+30),(180,G+30)],(128,84,50),7); [p.line([(170,G-110+44*i),(552,G-106+44*i)],4,(90,56,34)) for i in range(3)]; p.shape([(330,G-120),(390,G-120),(390,G-60),(330,G-60)],(236,190,80),5); p.fill([(166,G-150),(554,G-150),(540,G-172),(180,G-172)],(20,12,14),(0,0)) if b>0 else None
    lx=360+jt; q=b; p.push(lx+250*q,G-162-330*q+260*max(0,q-.6)*0,1,1.15*q); p.shape([(-222,-14),(222,-14),(206,-50),(-206,-50)],(150,100,60),7); p.line([(-190,-30),(190,-32)],4,(90,56,34)); p.pop()
    [p.line([(360+s*(190+30*r),G-190-24*r),(360+s*(230+50*r),G-230-40*r)],7,RED) for s in(-1,1) for r in(0,1)] if .20<t<.55 else None
    return im
def grow(P,q): 
    n=len(P)-1; m=q*n; i=int(m); 
    if q<=0: return []
    if i>=n: return P
    a,b=P[i],P[i+1]; f=m-i; return P[:i+1]+[(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)]
def arc(x,y,rx,ry,a,b,n=24): return [(x+rx*math.cos(a+(b-a)*i/n),y+ry*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
def frame(n,i):
    t=i/60; im={'towers':f_towers,'wars':f_wars}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
