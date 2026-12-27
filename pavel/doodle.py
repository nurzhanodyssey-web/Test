# doodle.py — рисованные «в пейнте» вставки mist (буквы складываются в подпоручика Киже) и ranks (карьера пустого мундира) (720×1280, 60 fps) -> frames/<имя>/NNNN.jpg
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
def f_mist(t,boil):
    im=bg('m',(240,224,180)); IM[0]=im; p=Pen(im,boil); Y1,Y2=450,800; sz=112; jo=2.10; land=2.46; K=2.60; B=2.86; LEG=3.12; sh=10*math.exp(-max(0,t-B)*8)*math.sin((t-B)*60)*(t>B); p.push(sh,abs(sh)*.5,1)
    p.text(360,220,'ПРИКАЗЪ',92,INK,3); p.line([(140,284),(580,280)],7); p.line([(190,300),(530,298)],4)
    [p.line([(70+20*(i%2),y+0),(650-90*(i%3),y+4)],4,(150,136,112),False,5) for i,y in enumerate((1010,1070,1130,1190)) if t<LEG-.1]
    w1='подпоручики'; q_=lambda i,X:(0,(1-back(t,.14+.075*i,.26+.075*i))*-40+3*math.sin(t*5+i),max(.01,back(t,.14+.075*i,.26+.075*i)),3*math.sin(t*4+i),None) if t>.14+.075*i and not(i==10 and t>=jo) else None
    xs=word(p,w1,360,Y1,sz,q_)
    # «же» на второй строке; «и» перепрыгивает к нему, клякса становится «К»
    big=mx(1.0,1.42,back(t,B,B+.22,2.6)) if t>B else 1; f=F(sz); wd={q:f.getlength(q)/SS for q in 'Киже'}; tot=sum(wd.values()); x=360-tot*big/2; pos={}
    for q in 'Киже': pos[q]=x+wd[q]*big/2; x+=wd[q]*big
    yb=Y2+24*(big-1)-26*abs(math.sin((t-LEG)*9))*(t>LEG)*(1-ss(t,3.7,3.9)); col=RED if t>B else INK
    if t>LEG:   # ноги, руки, шляпа
        g=back(t,LEG,LEG+.18); a=math.sin((t-LEG)*18)*(1-ss(t,3.62,3.74)); 
        for s in(-1,1): p.line([(360+s*70,yb+44),(360+s*74+16*a*s,yb+44+96*g),(360+s*74+16*a*s+s*40*g,yb+44+100*g)],13)
        sal=ss(t,3.62,3.76); p.line([(360+190,yb-10),(360+262*g,yb+(46-20*sal)*g),(360+mx(300,214,sal)*g,yb+mx(84,-150,sal)*g)],12); p.shape(p.ell(360+mx(300,214,sal)*g,yb+mx(84,-150,sal)*g,20,20,12),WH,5); p.line([(360-190,yb-10),(360-258*g,yb+44*g),(360-214*g,yb+96*g)],12); p.shape(p.ell(360-214*g,yb+96*g,20,20,12),WH,5)
    if t>1.06:
        for i,q in enumerate('же'): k=back(t,1.06+.10*i,1.20+.10*i); p.text(pos[q],yb+3*math.sin(t*5+i),q,sz*max(.01,k)*big,col,3+(t>B),0)
    if t>=jo:
        u=ss(t,jo,land); X=mx(xs[10],pos['и'],u); Y=mx(Y1,yb,u)-150*math.sin(u*pi)*(1-.0*u); r=-360*u*0+18*math.sin(u*pi*2); p.text(X,Y,'и',sz*big,col if t>B else INK,3+(t>B),r)
        if u<1: [p.line([(X+s*12,Y+30),(X+s*(18+10*math.sin(t*40)),Y+66)],7) for s in(-1,1)]
    if t>K-.10:
        b=back(t,K-.10,K+.02); f_=1-ss(t,K+.06,K+.2); 
        if f_>0: blotd(p,pos['К'],yb,62*b*f_)
        if t>K+.03: p.text(pos['К'],yb,'К',sz*big*max(.01,back(t,K+.03,K+.18)),col,3+(t>B),0)
    if t>LEG+.10: k=back(t,LEG+.10,LEG+.30,2.4); hatd(p,360,yb-100-260*(1-cl(k)),1.55*min(1.1,.6+.4*k),.05*math.sin(t*8)); g=back(t,LEG+.24,LEG+.40); 
    if t>3.72: [p.line([(360+math.cos(a)*250,yb-10+math.sin(a)*210),(360+math.cos(a)*(250+70*back(t,3.72,3.86)),yb-10+math.sin(a)*(210+60*back(t,3.72,3.86)))],8,GO) for a in[-2.7+.36*i for i in range(7)]]
    # сонное перо
    nod=.10*math.sin(t*3); 
    if t<1.30: i=min(10,max(0,int((t-.14)/.075))); fx,fy=xs[i]+30,Y1+30+8*math.sin(t*30); 
    elif t<K-.10: u=ss(t,1.30,1.75); fx,fy=mx(xs[10]+30,560,u),mx(Y1+30,840,u)+10*math.sin(t*4)
    else: u=ss(t,K,K+.3); fx,fy=mx(pos['К'],800,u),mx(yb,300,u)
    if K-.42<t<K-.10: u=ss(t,K-.42,K-.10); fx,fy=mx(560,pos['К'],u),mx(840,yb,u)
    feather(p,fx,fy,.95,.18+nod+(.9*ss(t,1.45,1.95)*(1-ss(t,K-.42,K-.2))))
    if 1.55<t<K-.3: [p.text(600+34*i+8*math.sin(t*3+i),700-74*i-30*((t-1.55)%1),'z',50+16*i,(90,96,140),2) for i in range(3) if t>1.55+.14*i]
    lamp(p,110,960+340*ss(t,LEG-.2,LEG+.1),t); p.pop()
    return im
def uni(p,x,y,k,lv,t,wave=0):   # пустой мундир-каракуля; lv 1..3 — эполеты, ордена, лента
    p.push(x,y,k); a=5*math.sin(t*12)
    for s in(-1,1): p.shape([(s*10,-4),(s*46,-4),(s*44,-60),(s*12,-60)],(34,30,38),5); p.shape([(s*10,0),(s*62,0),(s*58,-18),(s*12,-20)],(34,30,38),5)
    c=(GR,(48,84,150),(40,110,80))[lv-1]; p.shape([(-62,-56),(-48,-150),(-62,-214),(62,-214),(48,-150),(62,-56)],c,6); p.shape([(-24,-60),(-20,-206),(20,-206),(24,-60)],RED if lv<3 else (250,236,190),5); [p.fill(p.ell(0,-80-26*i,5,5,8),GO,(0,0)) for i in range(5)]
    if lv==3: p.fill([(-50,-206),(-22,-206),(52,-84),(46,-62)],(60,110,200),(0,0)); p.line([(-50,-206),(48,-62)],4); p.line([(-22,-206),(54,-88)],4)
    p.shape([(-26,-214),(26,-214),(22,-238),(-22,-238)],RED,5); p.shape(p.ell(0,-238,22,9,16),(14,10,14),4)
    wv=-.9-.25*math.sin(t*14); L_=[(-58,-204),(-104,-160),(-84,-108)]; R_=[(58,-204),(108,-190),(118+a,-268)] if wave else [(58,-204),(104,-160),(84,-108)]
    for Q in(L_,R_): p.line(Q,24,INK); p.line(Q,15,c); p.shape(p.ell(*Q[-1],15,15,12),WH,4)
    e=(16,24,36)[lv-1]
    for s in(-1,1):
        p.shape(p.ell(s*62,-212,e,e*.55,16),GO,5); [p.line([(s*62+(j-2)*e*.38,-206),(s*62+(j-2)*e*.42,-206+e*.9)],4,(190,130,30)) for j in range(5)]
    for j in range((1,3,6)[lv-1]): X=34 if lv<3 else -36; p.shape(p.ell((30,46,30,46,30,46)[j]*(-1 if lv==3 else 1)-(-8 if lv==3 else 0),(-176,-150,-124,-176,-150,-124)[j]-0,9,9,10),GO if j%2==0 else WH,3)
    hatd(p,0,-292+5*math.sin(t*6),(.95,1.05,1.25)[lv-1],.05*math.sin(t*5),((246,240,228),GO,GO)[lv-1])
    if lv==3: [p.shape([(-6+22*(j-1),-352),(-30+36*(j-1),-440),(4+36*(j-1),-452),(16+22*(j-1),-352)],(WH,RED,WH)[j],4) for j in range(3)]
    p.pop()
def f_ranks(t,boil):
    im=bg('k',(246,206,120)); IM[0]=im; p=Pen(im,boil); T_=(.14,1.28,2.44); S=[(150,1010,'капитан'),(360,880,'полковник'),(560,730,'генерал')]
    if t>T_[2]: [p.fill([(560+60*math.cos(a+t*.8),480+60*math.sin(a+t*.8)),(560+1200*math.cos(a-.09+t*.8),480+1200*math.sin(a-.09+t*.8)),(560+1200*math.cos(a+.09+t*.8),480+1200*math.sin(a+.09+t*.8))],(255,226,150),(0,0)) for a in[2*pi*i/12 for i in range(12)]]
    sh=sum(12*math.exp(-max(0,t-a-.22)*8)*math.sin((t-a-.22)*60)*(t>a+.22) for a in T_); p.push(sh*.4,abs(sh),1)
    p.push(0,0,1); [p.shape([(x-112,1300),(x-112,y),(x+112,y),(x+112,1300)],((214,120,90),(226,170,90),(200,60,54))[i],7) for i,(x,y,s) in enumerate(S)]
    for i,(x,y,s) in enumerate(S): k=back(t,T_[i]+.10,T_[i]+.30,2); k>0 and p.text(x,y+70,s,50*max(.02,k),WH if i==2 else INK,2+(i==2))
    lv=1+(t>T_[1]+.10)+(t>T_[2]+.10); j=[ss(t,a-.06,a+.22) for a in T_]
    if t<T_[1]-.06: u=j[0]; X=mx(-120,S[0][0],u); Y=S[0][1]-150*math.sin(u*pi)
    elif t<T_[2]-.06: u=j[1]; X=mx(S[0][0],S[1][0],u); Y=mx(S[0][1],S[1][1],u)-190*math.sin(u*pi)
    else: u=j[2]; X=mx(S[1][0],S[2][0]-10,u); Y=mx(S[1][1],S[2][1],u)-190*math.sin(u*pi)
    sq=1+.16*math.exp(-max(0,t-T_[lv-1]-.22)*9)*math.sin((t-T_[lv-1]-.22)*30)*(t>T_[lv-1]+.22); uni(p,X,Y,(.98,1.08,1.22)[lv-1]*sq,lv,t,wave=t>T_[2]+.4); p.pop()
    for i in range(6):   # толпа офицеров снизу подбрасывает шляпы
        x=60+120*i; y=1240+14*math.sin(t*9+i*1.7); p.shape(p.ell(x,y,46,50),((240,200,158),(222,172,130),(236,190,150))[i%3],6); [p.shape(p.ell(x+s*48,y+8,14,20,12),WH,4) for s in(-1,1)]; eyes(p,x,y-12,12,(X-x)*.012,-4,16); p.shape(p.ell(x,y+20,12,(6+9*abs(math.sin(t*9+i))),14),(120,30,30),4); a=(t*1.1+i*.37)%1; hatd(p,x,y-58-190*math.sin(a*pi)*(t>.4),.62,(a*5 if t>.4 else 0))
    p.pop(); return im
def frame(n,i):
    t=i/60; im={'mist':f_mist,'ranks':f_ranks}[n](t,int(t*9)%4); return im.resize((W,H),Image.LANCZOS)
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
