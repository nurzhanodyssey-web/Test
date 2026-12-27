# Рисованные текстуры серии «Наполеон»: мундиры, журнал «Видел», подушка с рожицей, ставни, камень, флаги, листья
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from tex import *
import tex; T=tex.T=H_+'/tex/'; import numpy as np; pi_=math.pi
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)      # не писать сквозь ссылку в чужую серию
    im.save(p); return im
tex.save=save
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10)
_m=open(H_+'/../murad/mktex_m.py').read(); exec(_m[_m.index('def folds('):_m.index('def vest(')])
_a=open(H_+'/../anna/mktex_an.py').read(); exec(_a[_a.index('def coat('):_a.index("coat('c_gv'")])
_p=open(H_+'/../pavel/mktex_pv.py').read(); exec(_p[_p.index('RO=lambda'):_p.index('dk=lambda')]); exec(_p[_p.index('def ct('):_p.index('_m=open')]); exec(_p[_p.index('def star('):_p.index('def embr(')]); exec(_p[_p.index('def sheet('):_p.index('def seal(')]); exec(_p[_p.index('def tline('):_p.index('S={}')]); exec(_p[_p.index('def plate('):_p.index("plate('pl_pa'")])
R_=random.Random
# ---------- кожа
def skn(n,base,s,blush=(176,84,62),bl=80,freck=0,stub=0,wr=0,ink_=0,shade=0):
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); [q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=bl) for k in(-1,1)]; im.paste(blush,(0,0),m.filter(ImageFilter.GaussianBlur(20))); d=ImageDraw.Draw(im); r=R_(s)
    for _ in range(freck): x,y=r.gauss(512,105),r.gauss(585,32); q=r.uniform(3,7); d.ellipse([x-q,y-q,x+q,y+q],fill=(178,104,66))
    if stub:
        m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); q.polygon([(330,560),(400,700),(624,700),(694,560),(760,1024),(264,1024)],fill=150); m=m.filter(ImageFilter.GaussianBlur(26)); im.paste((104,84,72),(0,0),m.point(lambda v:int(v*.62))); [d.line([(x,y),(x+r.uniform(-3,3),y+9)],fill=(74,56,46),width=3) for x,y in[(512+r.gauss(0,105),r.uniform(640,1010)) for _ in range(1100)] if m.getpixel((int(max(0,min(1023,x))),int(y)))>60+r.random()*70]
    if wr:
        for y0,a in((330,14),(372,12),(414,9)): wob(d,[(392+20*i,y0+a*math.sin(i*.9)) for i in range(13)],(140,92,72),4,r)
        for s_ in(-1,1):
            for j in range(3): wob(d,[(512+s_*190,470+j*20),(512+s_*232,455+j*34)],(140,92,72),4,r)
            wob(d,[(512+s_*80,640),(512+s_*110,720),(512+s_*96,790)],(140,92,72),5,r)
    if ink_:
        for _ in range(ink_): x,y=r.uniform(0,1024),r.uniform(380,1024); q=r.uniform(12,95); P=[(x+q*(1+.25*math.sin(i*2.3+_))*math.cos(i*pi_/10),y+q*.8*(1+.25*math.sin(i*2.3+_))*math.sin(i*pi_/10)) for i in range(20)]; d.polygon(P,fill=(26,30,66))
        im=im.filter(ImageFilter.GaussianBlur(2.2))
    save(im,n)
skn('skin_b1','#ecc9a6',2201,(196,104,80),70); skn('skin_b2','#f0c4a4',2202,(206,84,62),130,freck=60); skn('skin_b3','#e2b494',2203,(190,84,66),110,wr=1); skn('skin_b4','#d6a47c',2204,(176,84,58),80,stub=1); skn('skin_b5','#d9d2bd',2205,(170,150,130),30); skn('skin_ik','#e6c8a8',2206,(196,104,80),40,ink_=16); skn('skin_ikd','#d2ccb6',2207,(170,150,130),20,ink_=15)
# ---------- мундиры
coat('c_rc','#a82a26','#e8c85a',2211,strap='#f0eadc',trim='#f2ecdc',belt=None,lace=True); im=Image.open(T+'c_rc.png'); d=ImageDraw.Draw(im); r=R_(4); P=[(722,0),(642,0),(322,440),(402,440)]; d.polygon(P,fill=col('#f0eadc')); wob(d,[P[0],P[3]],INK,5,r); wob(d,[P[1],P[2]],INK,5,r); d.rounded_rectangle([462,186,562,262],12,fill=col('#d8b04a'),outline=INK,width=6); d.rectangle([0,480,1024,1024],fill=None); save(im,'c_rc'); slv('c_rcs','#a82a26','#e8c85a',2212,'#f2ecdc')
coat('c_of','#b3302a','#2c4f86',2213,strap=None,trim='#e8c04e',belt='#7a1f34',lace=True); slv('c_ofs','#b3302a','#2c4f86',2214,'#e8c04e')
coat('c_old','#3a3f4c',None,2215,strap=None,trim='#8a8270',belt=None,shirt='#e8e2d2'); slv('c_olds','#3a3f4c','#2a2e38',2216,'#8a8270')
coat('c_nvy','#26304a',None,2217,strap=None,trim='#d8b04a',belt=None); slv('c_nvys','#26304a','#1c2438',2218,'#d8b04a')
def nap(n,base='#2f5a45',lap='#b8322c',seed=2221):   # распахнутый егерский мундир, белый жилет и лосины, звезда и крестики
    w=h=1024; im=paint(w,h,base,seed,.13,grain=.08,hatch=.11); d=ImageDraw.Draw(im); r=R_(seed); cx=512; folds(d,base,r,w,h,.5,18); W=col('#f2ecdc')
    V=[(cx-74,0),(cx+74,0),(cx+92,h*.16),(cx+150,h*.52),(cx+226,h),(cx-226,h),(cx-150,h*.52),(cx-92,h*.16)]; d.polygon(V,fill=W); [wob(d,[(cx-60+30*k,h*(.10+.02*k)),(cx-70+34*k,h*.50)],dk(W,.86),4,r) for k in range(5)]; wob(d,[(cx-150,h*.52),(cx-60,h*.55),(cx,h*.535),(cx+60,h*.55),(cx+150,h*.52)],INK,6,r); wob(d,[(cx,h*.55),(cx,h)],dk(W,.7),5,r); wob(d,[(cx+4,h*.06),(cx+4,h*.53)],INK,4,r); [d.ellipse([cx-16-9,h*(.10+.062*k)-9,cx-16+9,h*(.10+.062*k)+9],fill=col('#e0b048'),outline=INK,width=3) for k in range(7)]
    d.polygon([(cx-46,0),(cx+46,0),(cx+20,h*.075),(cx-20,h*.075)],fill=(26,24,30))
    for s in(-1,1): P=[(cx+s*74,0),(cx+s*92,h*.16),(cx+s*150,h*.52),(cx+s*196,h*.50),(cx+s*188,h*.16),(cx+s*150,0)]; d.polygon(P,fill=dk(base,1.16)); wob(d,[(cx+s*74,0),(cx+s*92,h*.16),(cx+s*150,h*.52),(cx+s*226,h)],col(lap),12,r); wob(d,P+[P[0]],INK,5,r); [d.ellipse([cx+s*(136+8*k)-12,h*(.08+.085*k)-12,cx+s*(136+8*k)+12,h*(.08+.085*k)+12],fill=col('#e0b048'),outline=INK,width=4) for k in range(5)]
    star(d,770,270,66); [((d.rectangle([700+36*j,120,718+36*j,164],fill=((180,40,40),(50,90,160))[j])),star(d,709+36*j,184,24,(236,200,110),(240,240,240))) for j in range(2)]; save(im,n)
nap('c_nb'); slv('c_nbs','#2f5a45','#b8322c',2222,'#e0b048')
def garden(n,base='#7a5a38',seed=2231):   # жилетка поверх рубахи, заплаты, земля
    w=h=1024; im=paint(w,h,'#e6dcc4',seed,.12,grain=.08,hatch=.10); d=ImageDraw.Draw(im); r=R_(seed); cx=512; d.rectangle([0,int(h*.50),w,h],fill=col('#ddd2b6')); folds(d,'#ddd2b6',r,w,h,.5,14)
    for s in(-1,1): P=[(cx+s*70,0),(cx+s*24,h*.24),(cx+s*28,h*.56),(cx+s*120,h*.60),(cx+s*420,h*.56),(cx+s*420,0)]; d.polygon(P,fill=col(base)); wob(d,P+[P[0]],INK,6,r)
    [d.ellipse([cx-30-11,h*(.27+.075*k)-11,cx-30+11,h*(.27+.075*k)+11],fill=col('#3a2a1c'),outline=INK,width=4) for k in range(4)]; P=[(690,300),(800,310),(792,410),(686,400)]; d.polygon(P,fill=col('#5c6a4a')); wob(d,P+[P[0]],INK,5,r); [d.line([(690+i*24,290),(692+i*24,312)],fill=(230,220,196),width=5) for i in range(5)]
    [d.ellipse([x-q*1.6,y-q,x+q*1.6,y+q],fill=(96,70,46)) for x,y,q in[(r.uniform(0,1024),r.uniform(560,1000),r.uniform(6,30)) for _ in range(26)]]; save(im,n)
garden('c_gd'); im=paint(512,512,'#e6dcc4',2232,.12,grain=.08,hatch=.1); d=ImageDraw.Draw(im); r=R_(3); [d.line([(x,30),(x+16,480)],fill=dk('#e6dcc4',.66),width=4) for x in(60,170,300,430)]; [d.ellipse([x-q,y-q*.7,x+q,y+q*.7],fill=(110,82,54)) for x,y,q in((120,430,30),(330,470,36),(420,380,16))]; save(im,'c_gds')
coat('c_fr','#4a6484',None,2241,strap=None,trim='#c8b890',belt='#5a4632',shirt='#d8d0bc'); slv('c_frs','#4a6484','#3c5270',2242)
# ---------- журнал офицера
INKB=(28,30,58)
def page(n,rows=0,title=None,seed=1,full=False):
    im=sheet('x',seed=seed,c='#ecdcb6'); d=ImageDraw.Draw(im); [wob(d,[(70,170+k*104),(954,172+k*104)],(188,164,120),3,R_(k)) for k in range(12)]; d.line([(190,60),(192,1390)],fill=(196,96,80),width=4)
    if title: ct(d,560,110,title,PF(76),(44,36,40))
    if full:
        r=R_(seed)
        for k in range(12): f=MS(86); t='Видел.'; [d.text((214+i*250+r.uniform(-9,9),92+k*104+r.uniform(-7,7)),t,font=f,fill=INKB) for i in range(3)]; d.text((84,108+k*104),str(k+1+seed%7),font=MS(64),fill=(150,60,50))
    save(im,n)
page('jr_b',title='ДОНЕСЕНИЯ',seed=2251); page('jr_n',seed=2252); [page(f'jr_f{i}',seed=2260+i,full=True) for i in range(3)]
import json; S=json.load(open(T+'tl.json'))
for n,t,s,w,h in(('tl_v1','Видел.',260,900,340),('tl_v2','Видел.',250,900,340),('tl_v3','Видел…',250,960,340),('tl_mon','Понедельник',150,1000,260),('tl_tue','Вторник',150,760,260),('tl_nap','Napoléon',240,1100,340)): S[n]=(tline(n,t,s,w,h),w/h)
if os.path.islink(T+'tl.json'): os.unlink(T+'tl.json')
json.dump(S,open(T+'tl.json','w'))
# письмо императора: французская скоропись
im=sheet('x',seed=2270,c='#f0e4c4'); d=ImageDraw.Draw(im); [scr(d,110,914-(240 if k%4==3 else 0),190+k*100,R_(80+k)) for k in range(6)]; save(im,'nb_let')
# рожица на подушке: уголь
im=Image.new('RGBA',(700,760),(0,0,0,0)); d=ImageDraw.Draw(im); r=R_(7); K=(38,30,34,255)
for s in(-1,1): wob(d,[(350+s*150+62*math.cos(a),300+50*math.sin(a)) for a in np.linspace(pi_,2*pi_,14)],K,17,r); d.ellipse([350+s*150-17,300-6,350+s*150+17,300+32],fill=K); wob(d,[(350+s*230,196),(350+s*90,214+0*s)],K,20,r)
wob(d,[(350,330),(318,440),(366,452)],K,15,r); wob(d,[(350+190*math.cos(a),470+110*math.sin(a)) for a in np.linspace(.35,pi_-.35,22)],K,19,r); wob(d,[(300,20),(330,120),(300,150),(270,120),(310,96),(360,110)],K,18,r); [wob(d,[(350+s*214,430),(350+s*246,414)],K,10,r) for s in(-1,1)]; save(im,'pilface')
# ---------- мир
def leaf(n,base,seed): im=paint(512,512,base,seed,.26,grain=.10,hatch=.10,cell=90); d=ImageDraw.Draw(im); r=R_(seed); [d.polygon([(x,y),(x+q*math.cos(a)+q*.32*math.sin(a),y+q*math.sin(a)-q*.32*math.cos(a)),(x+1.9*q*math.cos(a),y+1.9*q*math.sin(a)),(x+q*math.cos(a)-q*.32*math.sin(a),y+q*math.sin(a)+q*.32*math.cos(a))],fill=dk(base,r.choice((.62,.78,1.2,1.38))),outline=dk(base,.35)) for x,y,q,a in[(r.uniform(0,512),r.uniform(0,512),r.uniform(12,26),r.uniform(0,6.28)) for _ in range(330)]]; save(im,n)
leaf('leafg','#4a6a34',2281); leaf('leafd','#3a5a3c',2282)
def soil(n,base,seed): im=paint(1024,1024,base,seed,.22,grain=.12,hatch=.10,cell=120); d=ImageDraw.Draw(im); r=R_(seed); [d.ellipse([x-q*1.5,y-q,x+q*1.5,y+q],fill=dk(base,r.choice((.6,.75,1.2,1.35))),outline=dk(base,.4)) for x,y,q in[(r.uniform(0,1024),r.uniform(0,1024),r.uniform(4,15)) for _ in range(420)]]; save(im,n)
soil('soil','#6a4a32',2283)
def grass(n,base,seed): im=paint(1024,1024,base,seed,.22,grain=.10,hatch=.06,cell=170); d=ImageDraw.Draw(im); r=R_(seed); [d.line([(x,y),(x+r.uniform(-9,9),y-r.uniform(12,34))],fill=dk(base,r.choice((.62,.78,1.18,1.35))),width=4) for x,y in[(r.uniform(0,1024),r.uniform(0,1024)) for _ in range(1900)]]; save(im,n)
grass('grass','#6f7a40',2284)
def rock(n,base,seed): im=paint(1024,1024,base,seed,.24,grain=.08,hatch=.14,cell=200); d=ImageDraw.Draw(im); r=R_(seed); [wob(d,[(x,y),(x+r.uniform(-40,40),y+r.uniform(50,130)),(x+r.uniform(-60,60),y+r.uniform(140,260))],dk(base,.42),r.choice((3,5,7)),r,2) for x,y in[(r.uniform(0,1024),r.uniform(-60,1000)) for _ in range(64)]]; [d.polygon([(x,y),(x+a,y-b*.4),(x+a*1.1,y+b*.4),(x+a*.2,y+b*.6)],fill=dk(base,k)) for x,y,a,b,k in[(r.uniform(0,1024),r.uniform(0,1024),r.uniform(30,90),r.uniform(20,60),r.choice((.8,1.14,1.24))) for _ in range(70)]]; save(im,n)
rock('rockb','#80664e',2285); rock('rockd','#5c5662',2286)
im=paint(512,1024,'#3f7a56',2291,.12,grain=.08,hatch=.12); d=ImageDraw.Draw(im); r=R_(5)      # ставень-жалюзи
rect(d,20,20,492,1004,r,INK,8); [(d.rectangle([64,y0+j*46,448,y0+j*46+36],fill=dk('#3f7a56',.80)),wob(d,[(64,y0+j*46+36),(448,y0+j*46+36)],INK,6,r),wob(d,[(64,y0+j*46+3),(448,y0+j*46+3)],dk('#3f7a56',1.35),5,r)) for y0 in(70,560) for j in range(9)]; save(im,'shut')
im=paint(1024,1024,'#3f7a56',2292,.16,grain=.10,hatch=.16,cell=240); d=ImageDraw.Draw(im); r=R_(6)   # крупно: крашеные доски, облупленная краска
for x in(0,256,512,768): wob(d,[(x+4,0),(x+4,1024)],INK,12,r); wob(d,[(x+18,0),(x+18,1024)],dk('#3f7a56',1.3),5,r)
[wob(d,[(x,y),(x+r.uniform(-8,8),y+r.uniform(80,300))],dk('#3f7a56',.66),4,r) for x,y in[(r.uniform(0,1024),r.uniform(0,900)) for _ in range(46)]]
for _ in range(26): x,y,q=r.uniform(0,1024),r.uniform(0,1024),r.uniform(10,40); P=[(x+q*(1+.4*math.sin(i*1.9+_))*math.cos(i*pi_/7)*.6,y+q*1.5*(1+.3*math.sin(i*2.7+_))*math.sin(i*pi_/7)) for i in range(14)]; d.polygon(P,fill=(168,128,84)); wob(d,P+[P[0]],dk('#3f7a56',.4),4,r)
save(im,'shutb')
im=paint(1024,1024,'#6a4a30',2293,.18,grain=.10,hatch=.18,cell=240); d=ImageDraw.Draw(im); [wob(d,[(x+4,0),(x+4,1024)],INK,12,r) for x in(0,256,512,768)]; [wob(d,[(x,y),(x+r.uniform(-8,8),y+r.uniform(80,300))],dk('#6a4a30',.6),4,r) for x,y in[(r.uniform(0,1024),r.uniform(0,900)) for _ in range(50)]]; save(im,'shutw')   # тёмная некрашеная изнанка
im=paint(1024,2048,'#a59c8c',2294,.18,grain=.10,hatch=.10,cell=260); d=ImageDraw.Draw(im); r=R_(8); [wob(d,[(x,y),(x+r.uniform(-60,60),y+r.uniform(60,170))],dk('#a59c8c',.55),3,r) for x,y in[(r.uniform(0,1024),r.uniform(0,2000)) for _ in range(20)]]; rect(d,26,26,998,2022,r,dk('#a59c8c',.5),8); [d.ellipse([x-q,y-q*.8,x+q,y+q*.8],fill=(96,104,62)) for x,y,q in[(r.choice((r.uniform(0,90),r.uniform(934,1024),r.uniform(0,1024))),r.choice((r.uniform(0,120),r.uniform(1900,2048),r.uniform(0,2048))),r.uniform(6,34)) for _ in range(70)]]; save(im,'slabt')
im=paint(1200,600,'#24407c',2295,.10); d=ImageDraw.Draw(im); W=(240,236,224); RD=(190,38,40)   # британский флаг
[d.line(p,fill=W,width=120) for p in([(0,0),(1200,600)],[(0,600),(1200,0)])]; [d.line(p,fill=RD,width=44) for p in([(0,0),(1200,600)],[(0,600),(1200,0)])]; d.rectangle([500,0,700,600],fill=W); d.rectangle([0,200,1200,400],fill=W); d.rectangle([540,0,660,600],fill=RD); d.rectangle([0,240,1200,360],fill=RD); hatching(im,3,.12); save(im,'ujack')
im=paint(1024,700,'#d9c89c',2296,.14,hatch=.06); d=ImageDraw.Draw(im); r=R_(12); P=[(512+(250+60*math.sin(a*3)+30*math.sin(a*7))*math.cos(a),350+(170+40*math.sin(a*4))*math.sin(a)) for a in np.linspace(0,6.28,60)]; d.polygon(P,fill=col('#b7a267')); wob(d,P,(70,48,30),7,r); [wob(d,[(x,y),(x+22,y-26),(x+44,y)],(90,64,40),5,r) for x,y in((420,330),(480,300),(540,340),(600,310),(500,400),(440,420))]; [wob(d,[(x,y),(x+16,y-9),(x+34,y)],(70,100,130),5,r) for x,y in((90,120),(130,520),(860,140),(900,560),(200,300),(830,360))]; ct(d,512,640,'ST. HELENA',PF(62),(70,48,30)); save(im,'mapsh')
im=Image.new('RGB',(512,512),col('#c9b088')); im=paint(512,512,'#cbb48c',2297,.14,hatch=.06); d=ImageDraw.Draw(im); [d.rectangle([x,0,x+34,512],fill=col('#8a9c86')) for x in range(0,512,102)]; [d.rectangle([x+48,0,x+52,512],fill=col('#8a5a44')) for x in range(0,512,102)]; hatching(im,4,.10); save(im,'wallst')   # обои в полоску
im=paint(1024,512,'#c8a46a',2298,.16,grain=.10,hatch=.14); d=ImageDraw.Draw(im); save(im,'ochre')
plate('pl_np','НАПОЛЕОН')
print('готово')
# крупные ставни (3072): shutbh, shutwh — для макропланов дырки
from PIL import ImageFilter
import numpy as np
for n in('shutb','shutw'):
    im=Image.open(f'tex/{n}.png').convert('RGB').resize((3072,3072),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4.2)).filter(ImageFilter.UnsharpMask(9,260,0)); a=np.asarray(im).astype(np.float32); q=np.random.default_rng(3)
    g=np.asarray(Image.fromarray(q.normal(0,1,(48,3072)).astype(np.float32)).resize((3072,3072),Image.BICUBIC)); f=np.asarray(Image.fromarray(q.normal(0,1,(1536,1536)).astype(np.float32)).resize((3072,3072),Image.BICUBIC)); a=a*(1+.050*g[...,None]+.022*f[...,None]); im=Image.fromarray(a.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im,'RGBA'); R=random.Random(5)
    for _ in range(420): x=R.uniform(0,3072); y=R.uniform(0,3072); l=R.uniform(60,420); d.line([(x+3*np.sin(i*.9+x),y+l*i/6) for i in range(7)],fill=(10,20,12,R.randrange(30,80)),width=R.choice((2,2,3)))
    im.save(f'tex/{n}h.png')
