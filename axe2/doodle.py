# doodle.py — рисованная вставка house («не трону дом, где играет джаз») (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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
def head(p,x,y,c,t,i,hat=None,look=0,op=.0,sad=0):
    p.shape(p.ell(x,y,46,50),c,6); [p.shape(p.ell(x+s*48,y+6,12,16,12),c,4) for s in(-1,1)]; eyes(p,x,y-10,13,look,2,18); p.shape(p.ell(x,y+22,13,5+12*op,14),(120,30,30),4); [p.line([(x+s*8,y-32+(s*0)),(x+s*32,y-34+(-7 if sad else 3))],5) for s in(-1,1)]
    if hat: p.shape([(x-54,y-34),(x-40,y-70),(x+40,y-70),(x+54,y-34)],hat,6)
def planks(p,x,y,w,h,c=WD): p.shape([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,7); [p.line([(x+20,y+h*.5),(x+w-24,y+h*.45)],3,(120,76,40)),p.fill(p.ell(x+16,y+h/2,5),INK,(0,0)),p.fill(p.ell(x+w-16,y+h/2,5),INK,(0,0))]
def note(p,x,y,k=1,r=0,c=INK): p.push(x,y,k,r); p.fill(p.ell(0,0,20,15),c,(0,0)); p.fill(p.ell(62,-10,20,15),c,(0,0)); p.line([(18,-4),(18,-92),(80,-104),(80,-14)],8,c); p.line([(18,-76),(80,-88)],8,c); p.pop()
def f_stage(t,boil):   # город строит сцену (0–1.5), нанимает музыкантов (1.5–3.1)
    im=bg('s',(250,214,140)); IM[0]=im; p=Pen(im,boil); H1=(.10,.30,.50,.70,.90,1.10); sh=sum(9*math.exp(-max(0,t-a-.16)*10)*math.sin((t-a-.16)*70)*(t>a+.16) for a in H1); p.push(sh*.3,sh)
    for i,(x,h_,c) in enumerate(((-20,430,(222,150,110)),(150,520,(236,222,184)),(330,460,(176,196,160)),(520,540,(226,170,120)))):   # фахверк-каракули
        y=760; p.shape([(x,y),(x,y-h_*.6),(x+90,y-h_*.95),(x+180,y-h_*.6),(x+180,y)],c,6); [p.line(q,8,(96,58,34)) for q in([(x+10,y-h_*.58),(x+170,y-h_*.58)],[(x+90,y-h_*.9),(x+90,y-h_*.58)],[(x+20,y-h_*.3),(x+160,y-h_*.3)])]; [p.shape([(x+q,y-h_*.5),(x+q+34,y-h_*.5),(x+q+34,y-h_*.38),(x+q,y-h_*.38)],(70,84,104),4) for q in(34,112)]
    # доски сцены падают на место
    for i,a in enumerate(H1):
        u=back(t,a,a+.18,1.0)
        if t<a: continue
        if i<3: x=(90,330,560)[i]; p.push(0,(1-u)*-500,1,(1-u)*(.5-.4*i)); planks(p,x,900,64,330); p.pop()
        else: j=i-3; p.push(0,(1-u)*-560,1,(1-u)*(.4-.3*j)); planks(p,40,830+j*62-62,640,60,((206,146,84),WD,(172,112,60))[j]); p.pop()
        if a+.12<t<a+.42: [p.line([(360+150*math.cos(q),900+90*math.sin(q)),(360+(190+260*(t-a-.12))*math.cos(q),900+(120+160*(t-a-.12))*math.sin(q))],7,(255,250,230)) for q in[2*pi*k/9 for k in range(9)]]
    # флажки
    g=back(t,1.28,1.50,1.4)
    if g>0: Y=lambda x:430+70*math.sin((x-40)/640*pi); p.line([(40+640*g*k/20,Y(40+640*g*k/20)) for k in range(21)],6); [p.shape([(x-22,Y(x)),(x+22,Y(x)),(x+4*math.sin(t*9+x),Y(x)+58)],(RD,YL,GN)[k%3],5) for k in range(10) for x in[70+66*k] if x<40+640*g]
    # музыканты выпрыгивают: барабан, скрипка, дудка
    for i,(a,x,c,hat) in enumerate(((1.62,170,(236,190,150),RD),(1.92,362,(222,172,130),GN),(2.22,556,(242,204,164),BL))):
        u=back(t,a,a+.24,2.2)
        if t<a: continue
        b=14*abs(math.sin((t-a)*2.15*2*pi)) if t>a+.24 else 0; y=766-(u*200)+0-b; Y0=700; sway=6*math.sin(t*13+i)
        p.push(x+sway,mx(1000,700,u)-b); p.shape([(-60,64),(-72,-60),(0,-86),(72,-60),(60,64)],((176,64,50),(84,120,70),(92,82,140))[i],7); head(p,0,-130,c,t,i,hat,4*math.sin(t*4),.3+.4*(math.sin(t*13+i)>0)*(i!=2)); q=math.sin(t*2.15*2*pi*(2 if i==0 else 1))
        if i==0: p.shape([(-58,-10),(58,-10),(52,70),(-52,70)],RD,7); p.shape(p.ell(0,-10,58,17),WH,6); [p.line([(s*70,-52),(s*24,-22-44*max(0,s*q))],9,(120,76,40)) for s in(-1,1)]; [p.line([(-54+k*27,64),(-40+k*27,2)],4,YL) for k in range(4)]
        if i==1: p.push(26,-52,1,-.5); p.shape(p.ell(0,0,50,30),(170,92,40),6); p.shape([(44,-7),(120,-7),(120,7),(44,7)],(90,50,26),5); p.pop(); p.line([(-60+34*q,-20),(96+34*q,-86)],7,(70,40,24))
        if i==2: p.line([(0,-104),(20,-20)],17,(214,164,80)); [p.fill(p.ell(4+k*5,-84+k*20,3),INK,(0,0)) for k in range(4)]
        p.pop()
    if t>1.6: planks(p,40,768,640,66,(206,146,84))
    for k in range(8):   # ноты разлетаются
        a=1.9+k*.14; q=(t-a)/1.1
        if 0<q<1: note(p,130+((k*197)%470)+50*math.sin(q*5+k),620-430*q,(.5+.4*q)*(1-max(0,q-.8)*5),.3*math.sin(t*6+k),(INK,RD,BL)[k%3])
    # толпа снизу
    for i in range(6): x=60+120*i; e=ss(t,.2,.6); y=1230+14*math.sin(t*9+i*1.7)-(30*abs(math.sin(t*2.15*pi+i*.5)) if t>1.7 else 0); head(p,x,y,((240,200,158),(222,172,130),(236,190,150))[i%3],t,i,(WH,None,RD,None,GN,WH)[i],0,.2+.5*abs(math.sin(t*7+i)),1)
    p.pop(); return im
NIG=(58,70,120)
def dhouse(p,x,y,k,c,lit=True,note_=0):
    p.push(x,y,k); p.shape([(-120,0),(-120,-250),(0,-350),(120,-250),(120,0)],c,8); p.shape([(-30,0),(-30,-110),(30,-110),(30,0)],(110,64,40),6); [p.shape([(s*72-28,-190),(s*72+28,-190),(s*72+28,-124),(s*72-28,-124)],(255,214,96) if lit else (52,58,84),6) for s in(-1,1)]; [p.line([(s*72,-190),(s*72,-124)],4) for s in(-1,1)]; p.fill(p.ell(18,-54,5),INK,(0,0)); p.pop()
def axeman(p,x,y,k,t,st=0,cov=0,flip=1):   # st — шаги, cov — затыкает уши
    p.push(x,y,k); a=st; K=(26,24,32); [p.line([(s*18,-70),(s*18+26*math.sin(a+(s>0)*pi),-2)],15,K) for s in(-1,1)]; p.shape([(-52,-60),(-40,-210),(40,-210),(52,-60)],K,6); p.shape(p.ell(0,-245,40,44),(40,38,50),6); [p.fill(p.ell(s*15,-250,9,11),(255,255,255),(0,0)) for s in(-1,1)]; [p.fill(p.ell(s*15+5*flip,-248,4),INK,(0,0)) for s in(-1,1)]; p.shape([(-70,-280),(70,-280),(60,-270),(-60,-270)],K,6); p.shape([(-40,-280),(-34,-336),(34,-336),(40,-280)],K,6); p.line([(-37,-290),(37,-290)],8,RD)
    if cov: [p.line([(s*40,-190),(s*86,-216),(s*46,-246)],14,K) for s in(-1,1)]; p.line([(-14,-222),(0,-228),(14,-222)],4,(255,255,255))
    else: p.line([(-40,-190),(-64,-140)],14,K); p.line([(40,-190),(78,-150)],14,K); p.line([(78,-92),(78,-262)],9,(176,116,62)); p.shape([(80,-262),(126,-286),(134,-226),(80,-236)],RD,5)
    p.pop()
def f_house(t,boil):   # 0–.65 идёт мимо; из дома бьют ноты; затыкает уши и убегает
    im=bg('n',NIG); IM[0]=im; p=Pen(im,boil); j=4*math.sin(t*20); p.shape(p.ell(560,250,62),(250,244,214),6); [p.fill(p.ell(80+(i*173)%600,120+(i*97)%300,4),(250,244,214),(0,0)) for i in range(16)]
    p.fill([(0,960),(720,930),(720,1280),(0,1280)],(76,66,84),(0,0)); dhouse(p,96,950,.72,(120,110,130),False); b=1+.05*abs(math.sin(t*11)); dhouse(p,470,985,1.45*b,(196,96,70),True)
    for i in range(12):
        a=.30+.12*i; q=(t-a)/.9
        if 0<q<1: note(p,470-60*math.cos(i*2.1)-(330 if i%2 else 60)*q,700-(120 if i%2 else 330)*q+30*math.sin(q*6+i),(.7+.7*q)*(1-max(0,q-.8)*5),.3*math.sin(t*7+i),((255,214,96),(255,120,96),(255,255,255))[i%3])
    s_=ss(t,0,.62); g=ss(t,1.02,1.95); x=mx(-60,210,s_)-g*g*420; cv=t>.72; y=1150-(26*abs(math.sin((t-.72)*14))*math.exp(-(t-.72)*2) if cv else 0); axeman(p,x,y,1.12,t,st=t*13 if t<.62 or t>1.0 else 0,cov=cv,flip=1 if t<1 else -1)
    if t>.62: e=back(t,.62,.86,1.6); p.push(362,150,e*.88); p.text(0,0,'играет джаз?',104,(255,224,110),1.2,3); p.pop()
    if t>1.02: e=back(t,1.02,1.24,1.8); p.push(330,275,e*.92); p.text(0,0,'не трону!',118,(255,96,84),1.6,-3); p.pop()
    return im
def frame(n,i):
    t=i/60; im={'house':f_house}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
