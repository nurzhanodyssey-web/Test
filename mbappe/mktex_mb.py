# Рисованные текстуры серии «Мбаппе-диктатор»: форма с номерами, генеральский мундир, трибуны, газон, доска, экраны
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from tex import *
import tex; T=tex.T=H_+'/tex/'
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c))
INK=(16,11,10)
def sv(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)      # не писать сквозь ссылку в чужую серию
    im.save(p); return im
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
def skn(n,base,s,blush=(176,84,62),bl=80):
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); [q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=bl) for k in(-1,1)]; im.paste(blush,(0,0),m.filter(ImageFilter.GaussianBlur(20))); sv(im,n)
skn('skin_k1','#8b583a',1001,(120,58,38),60); skn('skin_k2','#5f3a26',1002,(96,46,32),50); skn('skin_k3','#e2b795',1003); skn('skin_k4','#d2a27e',1004); skn('skin_k5','#a06e49',1005,(130,66,44),60); skn('skin_k6','#dcb394',1006)
def folds(d,base,r,w,h,y0=.45,n=20,k=.6):
    for i in range(n):
        x=r.random()*w; p=[(x+math.sin(y/150+i)*9,y) for y in range(int(h*r.uniform(y0,y0+.18)),h,30)]
        if len(p)>1: d.line(p,fill=dk(base,k),width=r.choice([3,4,6]))
def num(im,x,y,t,w,h,c,ink=INK,st=9,wrap=False):   # цифра, сжатая под развёртку торса
    f=RO(300); b=f.getbbox(t,stroke_width=st*2); q=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20),(0,0,0,0)); ImageDraw.Draw(q).text((10-b[0],10-b[1]),t,font=f,fill=col(c)+(255,),stroke_width=st*2,stroke_fill=ink+(255,)); q=q.resize((w,h),Image.LANCZOS)
    im.paste(q,(int(x-w/2),int(y-h/2)),q)
    if wrap: im.paste(q,(int(x-w/2)+im.width,int(y-h/2)),q)
def kit(n,base,t,ncol,seed,trim=('#ffffff','#d42a34'),short=None,stripes=None,w=1024,h=1024,bib=True):
    im=paint(w,h,base,seed,.11,grain=.07,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; lt=dk(base,1.35)
    if stripes:
        for i in range(12): x=i*w/12; d.rectangle([x,0,x+w/24,h],fill=col(stripes)); wob(d,[(x,0),(x,h)],dk(stripes,.6),3,r); wob(d,[(x+w/24,0),(x+w/24,h)],dk(stripes,.6),3,r)
    else:
        for i in range(-10,26): d.line([(i*56,h*.05),(i*56+h*.5,h*.85)],fill=dk(base,1.10),width=10)
    folds(d,base,r,w,h*.86.__float__() if 0 else h,.42,16)
    sh=short or base; d.rectangle([0,h*.865,w,h],fill=dk(sh,.92)); wob(d,[(0,h*.865),(w,h*.865)],INK,7,r); wob(d,[(0,h*.85),(w,h*.85)],col(trim[0]),5,r)
    for k in range(18): x=r.random()*w; wob(d,[(x,h*.70),(x+r.gauss(0,18),h*.85)],dk(base,.62),4,r)
    d.rectangle([0,0,w,h*.050],fill=col(trim[0])); d.rectangle([0,h*.050,w,h*.074],fill=col(trim[1])); wob(d,[(0,h*.076),(w,h*.076)],INK,5,r)
    d.polygon([(cx-52,0),(cx+52,0),(cx,h*.125)],fill=dk(base,.7)); wob(d,[(cx-54,h*.0),(cx,h*.13),(cx+54,h*.0)],col(trim[0]),12,r); wob(d,[(cx-64,h*.0),(cx,h*.148),(cx+64,h*.0)],INK,4,r)
    for s in(-1,1): wob(d,[(cx+s*256,h*.1),(cx+s*256,h*.86)],col(trim[0]),14,r); wob(d,[(cx+s*266,h*.1),(cx+s*266,h*.86)],col(trim[1]),8,r)
    if bib: x,y=cx+118,h*.24; d.polygon([(x-30,y-44),(x+30,y-44),(x+30,y+16),(x,y+56),(x-30,y+16)],fill=col(ncol),outline=INK,width=5); d.ellipse([x-17,y-26,x+17,y+20],fill=(245,240,230),outline=INK,width=4); d.ellipse([x-6,y-10,x+6,y+5],fill=INK)
    if t:
        W=118 if len(t)==1 else 196; num(im,cx,h*.46,t,W,270,ncol); num(im,0,h*.42,t,int(W*1.5),400,ncol,wrap=True); num(im,cx-122,h*.935,t,40 if len(t)==1 else 62,74,ncol,st=8)
    sv(im,n)
NV='#1d2f5e'; GO='#e8c364'
kit('k_7',NV,'7',GO,1011); kit('k_8',NV,'8',GO,1012); kit('k_10',NV,'10',GO,1013); kit('k_4',NV,'4',GO,1014); kit('k_14',NV,'14',GO,1015); kit('k_1','#d9e021','1','#1c1c1c',1016,('#1c1c1c','#3a9ad0')); kit('k_1b','#d9e021','1','#1c1c1c',1019,('#1c1c1c','#3a9ad0'))
kit('k_gk','#2f9d57','23','#f2f2ea',1017,('#f2f2ea','#17492a')); kit('k_ar','#eef2f4','',GO,1018,('#6fb7e6','#6fb7e6'),'#22262e','#7cc0ea')
def flat(n,base,seed,bands=(),w=512,h=512,hh=.1):
    im=paint(w,h,base,seed,.12,grain=.08,hatch=hh); d=ImageDraw.Draw(im); r=random.Random(seed)
    for k in range(7): x=r.random()*w; d.line([(x,30),(x+16,h*.8)],fill=dk(base,.62),width=4)
    for a,b,c in bands: d.rectangle([0,h*a,w,h*b],fill=col(c)); wob(d,[(0,h*a),(w,h*a)],INK,4,r); wob(d,[(0,h*b),(w,h*b)],INK,4,r)
    sv(im,n)
flat('k_nv',NV,1021,((.80,.88,'#ffffff'),(.88,.95,'#d42a34'))); flat('k_nvsock',NV,1022,((.06,.12,'#ffffff'),(.12,.18,'#d42a34'))); flat('k_ye','#d9e021',1023,((.86,.95,'#1c1c1c'),)); flat('k_yesock','#d9e021',1024,((.06,.14,'#1c1c1c'),)); flat('k_grn','#2f9d57',1025,((.86,.95,'#f2f2ea'),)); flat('k_arsl','#eef2f4',1026,((.10,.24,'#7cc0ea'),(.40,.54,'#7cc0ea'),(.70,.84,'#7cc0ea'))); flat('k_glove','#eef0ee',1027,(),hh=.05)
# ---------- генеральский мундир ----------
def genuni(n,base,seed,w=1024,h=1024):
    im=paint(w,h,base,seed,.13,grain=.08,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; folds(d,base,r,w,h,.52,20); G=(226,178,62); g2=(150,104,26)
    d.polygon([(cx-62,0),(cx+62,0),(cx,h*.215)],fill=(236,232,222)); d.polygon([(cx-13,h*.012),(cx+13,h*.012),(cx+17,h*.15),(cx,h*.20),(cx-17,h*.15)],fill=(22,20,26)); wob(d,[(cx-62,0),(cx,h*.215),(cx+62,0)],INK,6,r)
    for s in(-1,1):
        L=[(cx+s*4,h*.222),(cx+s*46,h*.02),(cx+s*122,h*.008),(cx+s*128,h*.095),(cx+s*96,h*.118),(cx+s*118,h*.135)]; d.polygon(L,fill=dk(base,1.28)); wob(d,L+[L[0]],INK,6,r); wob(d,[(cx+s*56,h*.05),(cx+s*108,h*.035),(cx+s*112,h*.088)],G,9,r)   # лацканы с шитьём
        for k in range(4): y=h*(.27+.065*k); x=cx+s*52; d.ellipse([x-17,y-21,x+17,y+21],fill=G,outline=INK,width=5); d.ellipse([x-6,y-9,x+2,y-1],fill=(255,236,170))
        P=[(cx+s*92,h*.62),(cx+s*214,h*.62),(cx+s*206,h*.665),(cx+s*152,h*.69),(cx+s*98,h*.665)]; d.polygon(P,fill=dk(base,1.12)); wob(d,P+[P[0]],INK,5,r); d.ellipse([cx+s*152-11,h*.655-13,cx+s*152+11,h*.655+13],fill=G,outline=INK,width=4)
    wob(d,[(cx+30,h*.215),(cx+34,h)],INK,6,r)
    # лента через плечо: от правого плеча зрителя вниз влево — триколор
    A,B=(cx+190,h*-.02),(cx-215,h*.545); dx,dy=B[0]-A[0],B[1]-A[1]; q=math.hypot(dx,dy); nx,ny=-dy/q,dx/q
    for a,b,c in((-52,-18,(34,62,140)),(-18,18,(240,236,226)),(18,52,(196,34,40))): d.polygon([(A[0]+nx*a,A[1]+ny*a),(B[0]+nx*a,B[1]+ny*a),(B[0]+nx*b,B[1]+ny*b),(A[0]+nx*b,A[1]+ny*b)],fill=c)
    for a in(-52,-18,18,52): wob(d,[(A[0]+nx*a,A[1]+ny*a),(B[0]+nx*a,B[1]+ny*a)],INK,6 if abs(a)>20 else 3,r)
    y0,y1=h*.525,h*.575; d.rectangle([0,y0,w,y1],fill=(52,32,20)); wob(d,[(0,y0),(w,y0)],INK,5,r); wob(d,[(0,y1),(w,y1)],INK,5,r); d.rectangle([cx-46,y0-10,cx+46,y1+10],fill=G,outline=INK,width=6); d.ellipse([cx-20,y0+4,cx+20,y1-4],fill=(245,240,230),outline=INK,width=4); d.ellipse([cx-7,(y0+y1)/2-8,cx+7,(y0+y1)/2+8],fill=INK)
    # планки орденов на груди справа от зрителя
    C=((190,40,40),(40,80,170),(230,190,70),(60,140,80),(236,232,222),(120,50,130))
    for j in range(3):
        for i in range(4):
            x=cx+92+i*36; y=h*(.232+.030*j); a=r.choice(C); d.rectangle([x,y,x+33,y+26],fill=a,outline=INK,width=3); d.rectangle([x+12,y+3,x+21,y+23],fill=r.choice(C))
    d.rectangle([0,h*.955,w,h*.985],fill=G); wob(d,[(0,h*.955),(w,h*.955)],INK,5,r)
    sv(im,n)
genuni('c_mg','#4d5a34',1031); flat('c_mgs','#4d5a34',1032,((.70,.76,'#e2b23e'),(.80,.86,'#e2b23e'),(.90,.99,'#e2b23e')))
cloth('c_mbc','#2c3040',1033,'suit')
# ---------- газон и трибуны ----------
g=paint(1024,1024,'#3f9a45',1041,.12,grain=.10,hatch=.16,cell=120); a=np.asarray(g).astype(np.float32); a[:,512:]*=.80; r=random.Random(5); g=Image.fromarray(a.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(g)
for _ in range(9000): x,y=r.random()*1024,r.random()*1024; q=r.uniform(5,14); d.line([(x,y),(x+r.gauss(0,3),y-q)],fill=(r.randint(30,86),r.randint(110,176),r.randint(44,80)) if x<512 else (r.randint(24,60),r.randint(88,140),r.randint(36,64)),width=2)
sv(g,'mb_grass')
def crowd(n,seed,cols,w=1024,h=1024,rows=16,e=False):
    im=Image.new('RGB',(w,h),(18,16,26)); d=ImageDraw.Draw(im); r=random.Random(seed); H=h/rows; SKN=((232,190,156),(206,160,126),(150,102,70),(98,64,44),(240,204,176))
    for j in range(rows):
        y=j*H; d.rectangle([0,y+H*.86,w,y+H],fill=(30,26,40)); n_=26
        for i in range(n_):
            if r.random()<.05: continue
            x=(i+.5*(j%2))*w/n_+r.gauss(0,3); c=r.choice(cols); y_=y+H*.95+r.gauss(0,3); s=H*.32
            for dx in(0,w): 
                X=x-dx if dx else x
                if r.random()<.0: continue
                d.ellipse([X-s*.62,y_-s*1.45,X+s*.62,y_+s*.6],fill=c,outline=INK,width=2)
                if (i*7+j*3)%5==0: [d.line([(X+q*s*.5,y_-s*.9),(X+q*s*.95,y_-s*2.2)],fill=SKN[(i+j)%5],width=5) for q in(-1,1)]
                d.ellipse([X-s*.42,y_-s*2.35,X+s*.42,y_-s*1.35],fill=SKN[(i*3+j)%5],outline=INK,width=2); d.pieslice([X-s*.44,y_-s*2.4,X+s*.44,y_-s*1.4],180,360,fill=((30,22,20),(60,40,26),(150,110,60),(24,20,24))[(i+j*2)%4])
    sv(im,n)
crowd('mb_crowd',1051,((238,242,246),(124,192,234),(238,242,246),(124,192,234),(34,52,104),(200,46,50),(226,190,90),(60,60,74))); crowd('mb_crowdf',1052,((34,52,104),(30,46,92),(238,240,244),(200,46,50),(34,52,104),(200,46,50),(60,60,74)))
im=paint(1024,128,'#7a1230',1053,.10,hatch=.08); d=ImageDraw.Draw(im)
for i in range(8): x=i*128+64; d.polygon([(x-40,64),(x,28),(x+40,64),(x,100)],outline=(240,196,90),width=8); d.ellipse([x-10,54,x+10,74],fill=(240,196,90))
sv(im,'mb_led')
# ---------- раздевалка ----------
planks('mb_wood','#6b3f28',1061,5); planks('mb_bench','#8c5433',1062,4,True)
im=paint(1024,1024,'#232c52',1063,.14,grain=.05,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(3); [wob(d,[(x,0),(x,1024)],(14,16,34),6,r) for x in range(0,1025,256)]; sv(im,'mb_wall')
im=paint(1024,1024,'#343a5e',1064,.16,grain=.05,hatch=.08); d=ImageDraw.Draw(im); [d.ellipse([x-q,y-q,x+q,y+q],fill=(58,64,96)) for x,y,q in((r.random()*1024,r.random()*1024,r.uniform(2,6)) for _ in range(260))]; sv(im,'mb_floor')
im=paint(1024,1024,'#1c2140',1065,.14,hatch=.10); d=ImageDraw.Draw(im); [wob(d,[(0,y),(1024,y)],(10,12,28),6,r) for y in range(0,1025,128)]; sv(im,'mb_door')
def shirt(n,base,t,nc,seed,trim=(255,255,255)):   # футболка на вешалке, спиной
    im=Image.new('RGBA',(768,768),(0,0,0,0)); q=paint(768,768,base,seed,.12,hatch=.1); m=Image.new('L',(768,768),0); P=[(250,60),(330,96),(438,96),(518,60),(690,170),(630,310),(560,276),(556,720),(212,720),(208,276),(138,310),(78,170)]; ImageDraw.Draw(m).polygon(P,fill=255); im.paste(q,(0,0),m); d=ImageDraw.Draw(im); r=random.Random(seed)
    [wob(d,[(x,330),(x+r.gauss(0,24),710)],dk(base,.6),5,r) for x in(250,320,470,530)]
    if t: num(im,384,400,t,150 if len(t)==1 else 250,270,nc)
    wob(d,[(250,60),(330,96),(438,96),(518,60)],trim,16,r); wob(d,P+[P[0]],INK,13,r); sv(im,n)
shirt('sh_7',NV,'7',GO,1071); shirt('sh_8',NV,'8',GO,1072); shirt('sh_10',NV,'10',GO,1073); shirt('sh_4',NV,'4',GO,1074); shirt('sh_1','#d9e021','1','#1c1c1c',1075,(28,28,28)); shirt('sh_14',NV,'14',GO,1076)
def num_plate(n,t): im=Image.new('RGB',(512,150),(20,24,48)); d=ImageDraw.Draw(im); d.rectangle([6,6,506,144],outline=(232,195,100),width=6); ct(d,256,74,t,RO(74),(240,232,214)); sv(im,n)
[num_plate(a,b) for a,b in(('np_7','7 · ТЫ'),('np_1','1 · УГО'),('np_8','8 · ЧУА'),('np_10','10 · ОН'),('np_4','4'),('np_14','14'))]
# ---------- доска ----------
W_,H__=1536,1152; im=paint(W_,H__,'#1f6a42',1081,.12,grain=.06,hatch=.14); d=ImageDraw.Draw(im); r=random.Random(8); L=(232,238,226)
for x in range(0,W_,192): d.rectangle([x,0,x+96,H__],fill=None); 
def rl(p,w=8): wob(d,p,L,w,r,1.6)
rl([(60,60),(W_-60,60),(W_-60,H__-60),(60,H__-60),(60,60)]); rl([(W_/2,60),(W_/2,H__-60)]); d.ellipse([W_/2-150,H__/2-150,W_/2+150,H__/2+150],outline=L,width=8)
for s,x in((1,60),(-1,W_-60)): rl([(x,H__/2-270),(x+s*230,H__/2-270),(x+s*230,H__/2+270),(x,H__/2+270)]); rl([(x,H__/2-130),(x+s*90,H__/2-130),(x+s*90,H__/2+130),(x,H__/2+130)])
sv(im,'mb_board')
def mag(n,t,c,tc=(255,255,255)):
    im=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse([6,6,250,250],fill=col(c),outline=INK,width=10); d.ellipse([22,22,234,234],outline=dk(c,1.5),width=6); ct(d,128,126,t,RO(116),tc); sv(im,n)
for k in(2,3,4,5,6,7,8,9,11): mag(f'mg_{k}',str(k),'#2a46a0')
mag('mg_1','1','#d9e021',(20,20,20)); mag('mg_10','10','#d02a2a')
# ---------- монитор, значки ----------
im=paint(1024,640,'#0d5560',1091,.12,hatch=.05); d=ImageDraw.Draw(im); [d.line([(0,y),(1024,y)],fill=(9,66,76),width=3) for y in range(0,640,16)]
for x in(330,540): d.polygon([(x,320),(x+200,170),(x+200,470)],fill=(226,246,248),outline=INK)
sv(im,'mb_rew')
im=paint(512,512,'#f07a12',1092,.12,grain=.10,hatch=.05,cell=90); d=ImageDraw.Draw(im); r=random.Random(4); [d.ellipse([x-3,y-3,x+3,y+3],fill=(196,88,8)) for x,y in((r.random()*512,r.random()*512) for _ in range(420))]; sv(im,'mb_orange')
def ball(n,seed=1):   # мяч: чёрные пятиугольники по развёртке сферы
    W,H=1024,512; X,Y=np.meshgrid((np.arange(W)+.5)/W*2*np.pi,(np.arange(H)+.5)/H*np.pi); P=np.stack([np.sin(Y)*np.sin(X),-np.sin(Y)*np.cos(X),np.cos(Y)],-1); ph=(1+5**.5)/2; C=np.array([v for a in(-1,1) for b in(-ph,ph) for v in((0,a,b),(a,b,0),(b,0,a))],float); C/=np.linalg.norm(C[0]); q=(P@C.T); s=np.sort(q,-1)[...,::-1]; o=np.full((H,W,3),(244,242,234),np.float32); o[s[...,0]-s[...,1]<.010]=(60,56,56); o[s[...,0]>.945]=(24,22,26); sv(Image.fromarray(o.astype(np.uint8)),n)
ball('mb_ball')
def plate(n,t):
    w,h=1020,215; im=Image.new('RGB',(w,h),(22,12,14)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,w-8,h-8],18,outline=(214,40,34),width=8); s=130
    while RO(s).getlength(t)>w-110: s-=4
    ct(d,w/2,h/2-2,t,RO(s),(255,120,104)); sv(im,n)
plate('pl_mb','МБАППЕ'); plate('pl_gr','ГРИЗМАНН'); plate('pl_ll','ЛЬОРИС'); plate('pl_tc','ЧУАМЕНИ')
print('текстуры футбола готовы')
im=Image.new('RGBA',(512,512),(0,0,0,0)); d=ImageDraw.Draw(im)
for i in range(0,513,128): d.line([(i,0),(i,512)],fill=(240,244,250,255),width=9); d.line([(0,i),(512,i)],fill=(240,244,250,255),width=9)
sv(im,'mb_net')
def lab(n,t,c,s=150):
    f=RO(s); w=int(f.getlength(t))+80; im=Image.new('RGBA',(w,int(s*1.5)),(0,0,0,0)); d=ImageDraw.Draw(im); ct(d,w/2,s*.75,t,f,c,stroke_width=14,stroke_fill=INK); sv(im,n)
lab('lb_area','ШТРАФНАЯ',(120,255,140)); lab('lb_room','РАЗДЕВАЛКА',(255,170,60)); lab('lb_free','СВОБОДЕН',(255,220,80))
