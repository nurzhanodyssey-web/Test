# doodle.py — вставки «римская мозаика»: mos (обнял слугу, угостил, утром слуги нет) и stars (звёзды называют час) -> frames/<имя>
import os,sys,math,random,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
from meta import M,ph; H_=os.path.dirname(os.path.abspath(__file__)); W,H=720,1280; pi=math.pi; T={a:(b,c) for a,b,c in M}
cl=lambda x,a=0,b=1:max(a,min(b,x)); ss=lambda x,a=0,b=1:(lambda q:q*q*(3-2*q))(cl((x-a)/(b-a))); mx=lambda a,b,k:a+(b-a)*k
def back(t,a,b,s=2.0): q=cl((t-a)/(b-a))-1; return q*q*((s+1)*q+s)+1 if t>a else 0
# ---------------------------------------------------------------- камешки
S=7.4; R=np.random.RandomState(7); gy,gx=np.mgrid[0:int(H/S)+3,0:int(W/S)+3]; CX=((gx-.5)*S+(gy%2)*S*.5*0+R.uniform(-1.2,1.2,gx.shape)).ravel(); CY=((gy-.5)*S+R.uniform(-1.2,1.2,gx.shape)).ravel(); NT=len(CX)
yy,xx=np.mgrid[0:H,0:W]; 
def near2():   # ближайший и второй ближайший камешек по соседним клеткам
    nr,nc=gx.shape; ci=np.clip(np.round(yy/S+.5).astype(int),0,nr-1); cj=np.clip(np.round(xx/S+.5).astype(int),0,nc-1); d1=np.full((H,W),1e9); d2=np.full((H,W),1e9); ix=np.zeros((H,W),int)
    for a in(-1,0,1):
        for b in(-1,0,1):
            k=np.clip(ci+a,0,nr-1)*nc+np.clip(cj+b,0,nc-1); d=np.hypot(xx-CX[k],yy-CY[k]); m=d<d1; d2=np.where(m,d1,np.where((k!=ix)&(d<d2),d,d2)); ix=np.where(m,k,ix); d1=np.where(m,d,d1)
    return ix,d2-d1
IDX,GAP=near2(); MASK=np.clip((GAP-.5)/1.2,0,1)
dx=(xx-CX[IDX])/S; dy=(yy-CY[IDX])/S; tx=R.uniform(-1,1,NT)[IDX]; ty=R.uniform(-1,1,NT)[IDX]; SHD=1+.10*(-dx*.7-dy)+.10*(tx*dx+ty*dy); VAR=1+R.normal(0,.055,(NT,1))+R.normal(0,.018,(NT,3)); GRT=np.array([104,90,76.]); GN=1+.10*np.asarray(Image.fromarray((R.rand(160,90)*255).astype('uint8')).resize((W,H),Image.BICUBIC),float)[...,None]/255-.05
SX=np.clip(CX,0,W-1).astype(int); SY=np.clip(CY,0,H-1).astype(int); GL_=np.exp(-((dx+.18)**2+(dy+.2)**2)*26)
def tiles(im,gone=None,glint=0):   # картинка -> мозаика; gone — маска выпавших камешков
    a=np.asarray(im,float)[SY,SX]*VAR; o=a[IDX]*SHD[...,None]; g=GRT*GN; m=MASK[...,None]
    if gone is not None: m=m*(1-gone[IDX][...,None]*1.0); hole=gone[IDX][...,None]; g=g*(1-hole)+hole*np.array([150,134,112.])*GN*(1-.16*(1-MASK[...,None]))
    o=g*(1-m)+o*m+ (glint[IDX]*GL_*MASK)[...,None]*190 if not np.isscalar(glint) else g*(1-m)+o*m
    return o
VG=np.clip(1.20-.36*(((xx/W-.5)*1.7)**2+((yy/H-.5)*1.5)**2),.5,1.2)[...,None]
INK=(38,26,30); SK=(232,184,142); SK2=(206,146,104); OC=(204,140,52); OC2=(164,104,36); PU=(112,44,128); PU2=(80,28,96); GO=(236,184,62); WH=(246,240,224); RED=(196,42,34); CREAM=(226,206,166); BR=(96,54,34)
class P:
    def __init__(s,im): s.d=ImageDraw.Draw(im); s.st=[(0,0,1,0,1)]
    def push(s,x,y,k=1,r=0,m=1): s.st.append((x,y,k,r,m))
    def pop(s): s.st.pop()
    def tr(s,p):
        x,y=p
        for a,b,k,r,m in reversed(s.st): x,y=x*k*m,y*k; c,q=math.cos(r),math.sin(r); x,y=a+x*c-y*q,b+x*q+y*c
        return x,y
    def k(s):
        k=1
        for q in s.st: k*=abs(q[2])
        return k
    def poly(s,L,c,w=11,ink=INK):
        Q=[s.tr(p) for p in L]; s.d.polygon(Q,fill=c)
        if w: s.line(L+[L[0]],w,ink)
    def line(s,L,w=11,c=INK):
        Q=[s.tr(p) for p in L]; ww=max(6,int(w*s.k())); s.d.line(Q,fill=c,width=ww,joint='curve'); r=ww/2
        for x,y in(Q[0],Q[-1]): s.d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def ell(s,x,y,a,b=None,n=30): b=b or a; return [(x+a*math.cos(2*pi*i/n),y+b*math.sin(2*pi*i/n)) for i in range(n)]
    def arc(s,x,y,a,b,u,v,n=22): return [(x+a*math.cos(u+(v-u)*i/n),y+b*math.sin(u+(v-u)*i/n)) for i in range(n+1)]
def frame_(p,t=0,c1=(150,44,38),c2=GO):   # рамка: меандр
    p.d.rectangle((0,0,W,H),outline=(60,40,44),width=20); p.d.rectangle((20,20,W-21,H-21),outline=c1,width=20); p.d.rectangle((40,40,W-41,H-41),outline=(60,40,44),width=9); u=36
    for i in range(int(H/u)):
        for x in(20,W-40): p.d.rectangle((x+(0 if i%2 else 11),i*u+6,x+(8 if i%2 else 20),i*u+24),fill=c2)
    for i in range(int(W/u)):
        for y in(20,H-40): p.d.rectangle((i*u+6,y+(0 if i%2 else 11),i*u+24,y+(8 if i%2 else 20)),fill=c2)
def head(p,x,y,k,skin,hair,smile=1,lid=0,look=(0,0),wreath=False,ear=False,rot=0,wide=1,mouth=0,sweat=0):
    p.push(x,y,k,rot); p.poly([(-84,-96),(84,-96),(92,20),(70,96),(0,112),(-70,96),(-92,20)],skin)
    p.poly([(-96,-40),(-98,-110),(-50,-134),(0,-142),(50,-134),(98,-110),(96,-40),(80,-74),(40,-90),(0,-94),(-40,-90),(-80,-74)],hair)
    if wreath:
        for s in(-1,1): [p.poly([(s*(14+20*i),-98+3*i*i*.55),(s*(26+20*i),-122+3*i*i*.55),(s*(40+20*i),-94+3*i*i*.55)],GO,5) for i in range(5)]
    for s in(-1,1):
        q=36*wide; p.poly(p.ell(s*38,-18,33,q),WH,9)
        if lid<.95: p.d.ellipse([*p.tr((s*38+look[0]*13-13,-18+look[1]*12-14)),*p.tr((s*38+look[0]*13+13,-18+look[1]*12+14))] if p.k()>0 and abs(rot)<.01 and p.st[-2][4]==1 else [min(a,b) for a,b in zip(p.tr((s*38+look[0]*13-13,-18+look[1]*12-14)),p.tr((s*38+look[0]*13+13,-18+look[1]*12+14)))]+[max(a,b) for a,b in zip(p.tr((s*38+look[0]*13-13,-18+look[1]*12-14)),p.tr((s*38+look[0]*13+13,-18+look[1]*12+14)))],fill=INK)
        if lid>.02: p.poly([(s*38-34,-18-q-2),(s*38+34,-18-q-2),(s*38+34,-18-q+2*q*lid),(s*38-34,-18-q+2*q*lid)],SK2,0); p.line([(s*38-33,-18-q+2*q*lid),(s*38+33,-18-q+2*q*lid)],8)
    p.line([(-8,-6),(-16,30),(6,34)],8,SK2 if skin==SK else (150,92,58))
    if smile>.05: 
        w=26+34*smile; d=14+30*smile; L=p.arc(0,48,w,d,0,pi); p.poly(L+[(-w,48),(0,48+8*smile)],WH,9); [p.line([(x,52+4*smile),(x,48+d*math.sqrt(max(0,1-(x/w)**2))-4)],4) for x in(-w*.5,0,w*.5)]
    elif mouth>0: p.poly(p.ell(0,66,10+14*mouth,8+20*mouth),(80,20,24),8)
    else: p.line(p.arc(0,74,26,12,pi*1.1,pi*1.9),9)
    if ear: p.line(p.ell(-96,44,13,15),8,GO)
    if sweat: [p.poly([(sx,-56+80*((sweat+o)%1)),(sx-8,-38+80*((sweat+o)%1)),(sx,-30+80*((sweat+o)%1)),(sx+8,-38+80*((sweat+o)%1))],(150,204,236),0) for sx,o in((-72,0),(74,.45))]
    p.pop()
def toga(p,x,y,k,c,c2,h=360,sash=None):
    p.push(x,y,k); p.poly([(-86,0),(86,0),(112,h*.55),(122,h),(-122,h),(-112,h*.55)],c); [p.line([(-60+36*i,h*.42),(-74+44*i,h-14)],8,c2) for i in range(4)]
    if sash: p.poly([(-84,4),(-40,2),(104,h*.44),(108,h*.60)],sash,9)
    p.pop()
def arm(p,A,B,C,c,skin,w=54): p.line([A,B,C],w+16); p.line([A,B,C],w,c); p.line([C,C],w*.9+14); p.line([C,C],w*.9,skin)
def sun(p,x,y,r,t,c=GO): [p.poly([(x+r*1.15*math.cos(a-.13),y+r*1.15*math.sin(a-.13)),(x+r*1.75*math.cos(a),y+r*1.75*math.sin(a)),(x+r*1.15*math.cos(a+.13),y+r*1.15*math.sin(a+.13))],c,0) for a in[2*pi*i/12+t*.5 for i in range(12)]]; p.poly(p.ell(x,y,r),(244,206,96),9)
def bg(p,c,fl): p.d.rectangle((0,0,W,H),fill=c); p.d.rectangle((0,980,W,H),fill=fl); [p.d.rectangle((x,980,x+90,1070),fill=tuple(int(q*.80) for q in fl)) for x in range(0,W,180)]; [p.d.rectangle((x+90,1070,x+180,1160),fill=tuple(int(q*.80) for q in fl)) for x in range(-180,W,180)]; [p.d.rectangle((x,1160,x+90,1250),fill=tuple(int(q*.80) for q in fl)) for x in range(0,W,180)]; p.line([(0,980),(W,980)],10)
t0=T['mos'][0]; TB=ph('Угостил')-t0-.12; TC=ph('А утром')-t0-.14; TD=ph('А утром',1)-t0-.62; SV=[None]
def servant(p,x,y,k,t,mode,smile=1,look=(0,0)):   # слуга
    toga(p,x,y,k,OC,OC2,sash=None); p.push(x,y,k); p.line([(-100,150),(100,150)],16,(110,62,30)); [p.line([(s*46,366),(s*46,392)],44,SK2) or p.line([(s*46-22,398),(s*46+26,398)],22,BR) for s in(-1,1)]; p.pop(); head(p,x,y-104*k,k*.96,(214,158,112),(46,32,34),smile,0,look,wide=1.05)
def emper(p,x,y,k,smile=1,look=(0,0),lid=.18,rot=0,sweat=0,mouth=0,wide=1): toga(p,x,y,k,PU,PU2,sash=(150,72,160)); p.push(x,y,k); [p.poly([(sx,sy-20),(sx+7,sy-6),(sx+20,sy),(sx+7,sy+6),(sx,sy+20),(sx-7,sy+6),(sx-20,sy),(sx-7,sy-6)],GO,0) for sx,sy in((40,150),(-50,220),(20,270))]; p.line([(-116,350),(116,350)],16,GO); [p.line([(s*46,366),(s*46,392)],44,SK) or p.line([(s*46-22,398),(s*46+26,398)],22,BR) for s in(-1,1)]; p.pop(); head(p,x,y-104*k,k,SK,(128,70,38),smile,lid,look,True,rot=rot,sweat=sweat,mouth=mouth,wide=wide)
def heart(p,x,y,r): p.poly([(x,y+r),(x-r,y-.1*r),(x-.9*r,y-.7*r),(x-.45*r,y-.85*r),(x,y-.4*r),(x+.45*r,y-.85*r),(x+.9*r,y-.7*r),(x+r,y-.1*r)],RED,0)
def d_mos(t):
    im=Image.new('RGB',(W,H)); p=P(im)
    if t<TB:   # обнял
        a=ss(t,.12,.58); sq=.03*math.sin(t*16)*a; bg(p,CREAM,(196,150,96)); sun(p,560,250,56,t); emx=mx(170,272,a); svx=mx(560,480,a); servant(p,svx,610,1.0-.02*a,t,0,.7+.3*a,(-.6,0) if t<.5 else (-.3,-.5)); emper(p,emx,560,1.12+sq,1,(.6,.1),.18); A=(emx+80,620); arm(p,A,(mx(360,440,a),mx(760,740,a)),(mx(410,590,a),mx(640,690,a)),PU,SK); arm(p,(svx-70,670),(svx-130,mx(800,770,a)),(mx(svx-120,emx+60,a),mx(880,800,a)),OC,(214,158,112),46)
        for i in range(4): q=(t*1.1-.42-.17*i); q>0 and q<1.2 and heart(p,(366,300,440,372)[i]+16*math.sin(q*8+i),430-230*q,(34*math.sin(cl(q/1.2)*pi)+3))
    elif t<TC:   # угостил со своей тарелки
        u=t-TB; bg(p,(214,178,150),(170,84,66)); a=ss(u,.02,.42); b=ss(u,.62,.95); z=.02*math.sin(u*14); servant(p,532,640,.96,t,0,1 if b<.5 else .6+.4*abs(math.sin(u*14)),(-.7,.3 if b<.5 else 0)); emper(p,212,590,1.06+z*.4,1,(.7,.2),.18)
        gx_,gy_=mx(260,400,a),mx(860,800,a); arm(p,(268,660),(300,820),(gx_-30,gy_+16),PU,SK); p.poly(p.ell(gx_+40,gy_,112,30),(214,220,226)); p.line(p.arc(gx_+40,gy_-2,78,17,0,2*pi),6,(150,158,168)); 
        if b<.05: DX,DY=gx_+40,gy_-44
        else: DX,DY=mx(gx_+40,520,b),mx(gy_-44,600,b)
        p.push(DX,DY,.92,-.5*b); p.line([(28,8),(86,34)],17); p.line([(28,8),(86,34)],9,WH); p.poly(p.ell(0,0,56,38),(168,86,40)); p.line(p.arc(-6,-6,34,20,pi*1.1,pi*1.7),8,(214,138,76)); p.pop()
        arm(p,(610,700),(650,mx(800,740,b)),(mx(620,DX+76,ss(u,.40,.70)),mx(850,DY+34,ss(u,.40,.70))),OC,(214,158,112),46); [p.line([(gx_+40+s*(150+20*math.sin(u*9)),gy_-80-20*i),(gx_+40+s*(178+20*math.sin(u*9)),gy_-100-20*i)],8,GO) for s in(-1,1) for i in(0,2)]
    else:   # утро: слуга осыпается
        u=t-TC; g=ss(u,0,1.0); c=tuple(int(mx(a,b,g)) for a,b in zip((214,140,110),(240,206,140))); bg(p,c,(188,120,84)); sun(p,370,mx(520,240,back(u,0,.75,1.2)),70,t); w=u>TD-TC; sh=10*math.exp(-max(0,t-TD)*8)*math.sin((t-TD)*60)*(t>TD); emper(p,212+sh*.4,590,1.06,1,(.7,0) if t<TD+.45 else (0,0),.18+.12*(t>TD+.45)); servant(p,532,640,.96,t,0,1-ss(u,TD-TC-.45,TD-TC-.1),(-.7,0) if u<TD-TC-.3 else (0,-.2))
    return im
def servmask():
    im=Image.new('RGB',(W,H),(0,0,0)); p=P(im); servant(p,532,640,.96,0,0,0,(0,0)); a=np.asarray(im).max(2)>0; return a[SY,SX]&(CY<640+.96*372)&(CX<W-44)
def mosf(t):
    im=d_mos(t); p=P(im); frame_(p); gone=None; FA=[]
    if t>TD:   # камешки слуги падают
        if SV[0] is None: SV[0]=servmask(); rr=np.random.RandomState(2); SV.append(rr.uniform(0,.16,NT)+ (1-(CY-440)/640)*.16); SV.append(rr.uniform(-1,1,NT)); SV.append(rr.uniform(-60,160,NT)); SV.append(np.asarray(d_mos(TD-.02),float)[SY,SX]*VAR)
        gone=np.zeros(NT); e=t-TD; I=np.where(SV[0]&(SV[1]<e))[0]; gone[I]=1; FA=[(i,e-SV[1][i]) for i in I]
    a=tiles(im,gone)
    a=a*VG
    im=Image.fromarray(a.clip(0,255).astype('uint8'))
    if FA:
        d=ImageDraw.Draw(im)
        for i,q in FA:
            y=CY[i]-SV[3][i]*q*.6+1700*q*q; x=CX[i]+SV[2][i]*90*q; fl=1216+18*SV[2][i]
            if y>fl: y=fl-abs(math.sin((y-fl)*.01))*10*math.exp(-(y-fl)*.004); 
            r=SV[2][i]*9*q if y<fl else i; h=S*.56; c=tuple(int(v) for v in np.clip(SV[4][i]*.92,0,255)); d.polygon([(x+h*1.3*math.cos(r+pi/4+j*pi/2),y+h*1.3*math.sin(r+pi/4+j*pi/2)) for j in range(4)],fill=c)
    return im
# ---------------------------------------------------------------- звёзды
s0=T['stars'][0]; TV=ph('Звёзды',1)-s0-1.02; RS_=np.random.RandomState(11); BST=[(RS_.uniform(60,660),RS_.uniform(70,860),RS_.uniform(3,8),RS_.uniform(0,6)) for _ in range(70)]
A0=[(180,330),(230,215),(330,160),(440,170),(520,240),(545,350),(480,450),(462,560),(362,590),(262,560),(244,450),(296,350),(430,350)]; V0=[(200,230),(240,230),(280,230),(262,330),(300,430),(332,530),(362,620),(392,530),(424,430),(462,330),(444,230),(484,230),(524,230)]
def star(p,x,y,r,c,rot=0): p.poly([(x+(r if j%2==0 else r*.36)*math.cos(rot+j*pi/4-pi/2),y+(r if j%2==0 else r*.36)*math.sin(rot+j*pi/4-pi/2)) for j in range(8)],c,0)
def starf(t):
    im=Image.new('RGB',(W,H),(24,34,86)); p=P(im)
    for y in range(0,H,10): k=y/H; p.d.rectangle((0,y,W,y+10),fill=tuple(int(mx(a,b,k)) for a,b in zip((16,20,62),(58,60,130))))
    [star(p,x,y,r*(1+.5*math.sin(t*5+f)),(150,164,216)) for x,y,r,f in BST]; q=ss(t,TV-.42,TV+.10); red=ss(t,TV+.06,TV+.22); zz=1+.22*math.exp(-max(0,t-TV-.08)*6)*(t>TV+.08); D=[]
    for i,(a,b) in enumerate(zip(A0,V0)): z=back(t,.05+.055*i,.24+.055*i,2.2); qq=ss(q,.02*i,.70+.02*i); x=mx(a[0],b[0],qq)+60*math.sin(qq*pi)*(1 if i%2 else -1); y=mx(a[1],b[1],qq); x=362+(x-362)*zz; y=430+(y-430)*zz; D.append((x,y,z))
    G=GO; LC=tuple(int(mx(a,b,red)) for a,b in zip((206,176,96),RED))
    E1=[(i,(i+1)%11) for i in range(11)]+[(11,12),(12,0)] ; n=t*15-1.0
    if q<.15: [p.line([D[a][:2],(mx(D[a][0],D[b][0],cl(n-i)),mx(D[a][1],D[b][1],cl(n-i)))],8,LC) for i,(a,b) in enumerate(E1) if n>i and i<11]
    if q>.85: w=int(26+30*red); L=[D[i][:2] for i in range(1,7)]; L2=[D[i][:2] for i in range(6,12)]; [p.line([a,b],w,LC) for a,b in((D[1],D[6]),(D[6],D[11]))] if 0 else (p.line([D[1][:2],D[6][:2]],w+18,LC),p.line([D[6][:2],D[11][:2]],w,LC),p.line([D[0][:2],D[2][:2]],14,LC),p.line([D[10][:2],D[12][:2]],14,LC))
    if q<.15: [p.line(p.arc(D[j][0],D[j][1],50,54,0,2*pi*cl((n-9.5)/1.5)),8,LC) for j in(11,12) if n>9.5]
    [star(p,x,y,(26+6*math.sin(t*9+i))*z*(1-.55*red),(255,226,130),t*.6) for i,(x,y,z) in enumerate(D) if z>0]
    f=ss(t,TV,TV+.20); p.d.rectangle((0,1130,W,H),fill=(70,34,60)); p.line([(0,1130),(W,1130)],12,GO); emper(p,360,1010+6*f,.92,1-f,(0,-1),.10*(1-f),0,(t*1.4)%1 if f>.5 else 0,.7*f if t<TV+.55 else .15,1+.18*f); frame_(p,c1=(60,60,140))
    gl=np.clip(np.sin(t*4+CX*.013+CY*.009)-.72,0,1)*2.2; a=tiles(im,None,gl)*VG; a=a*(1-.35*red*np.clip((yy[...,None]/H-.55)*2,0,1)); return Image.fromarray(a.clip(0,255).astype('uint8'))
def frame(n,i): t=int(i/2.5)*2.5/60 if n=='mos' else i/60; return {'mos':mosf,'stars':starf}[n](t if n=='stars' else t)
if __name__=='__main__':
    if sys.argv[1]=='test':
        L=[(n,float(q)) for a in sys.argv[2:] for n,b in[a.split(':')] for q in b.split(',')]; S_=Image.new('RGB',(len(L)*400,711))
        for k,(n,q) in enumerate(L): S_.paste(frame(n,int(q*60)).resize((400,711),Image.LANCZOS),(k*400,0))
        S_.save('/tmp/claude-0/s/085225082230/scratchpad/bl/tm/dood.jpg',quality=90)
    else:
        for n in sys.argv[1:]:
            a,b=T[n]; N=int(round((b-a)*60))+2; os.makedirs(f'{H_}/frames/{n}',exist_ok=True)
            for i in range(N): frame(n,i).save(f'{H_}/frames/{n}/{i:04d}.jpg',quality=94)
            print('OK',n,N)
