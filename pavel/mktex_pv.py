# Рисованные текстуры серии «Павел I»: мундиры, гренадерки, замок, приказы, рукописные строчки, ассигнации, столб «Сибирь»
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from tex import *
import tex; T=tex.T=H_+'/tex/'; import numpy as np; pi_=math.pi
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)      # не писать сквозь ссылку в чужую серию
    im.save(p); return im
tex.save=save
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s); MS=lambda s: ImageFont.truetype(H_+'/fonts/MarckScript-Regular.ttf',s); PF=lambda s: ImageFont.truetype(H_+'/fonts/Playfair.ttf',s)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10)
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
_m=open(H_+'/../murad/mktex_m.py').read(); exec(_m[_m.index('def folds('):_m.index('def vest(')])
_a=open(H_+'/../anna/mktex_an.py').read(); exec(_a[_a.index('def coat('):_a.index("coat('c_gv'")]); exec(_a[_a.index('def baroque('):_a.index("baroque('ba1'")])
def skn(n,base,s,blush=(176,84,62),bl=80,ink_=False):
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); [q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=bl) for k in(-1,1)]; im.paste(blush,(0,0),m.filter(ImageFilter.GaussianBlur(20)))
    if ink_: d=ImageDraw.Draw(im); [d.ellipse([x-r,y-r*.8,x+r,y+r*.8],fill=(34,38,74)) for x,y,r in((640,690,20),(668,664,9),(612,722,7))]; d.line([(596,560),(642,600)],fill=(44,48,84),width=9)
    save(im,n)
skn('skin_p1','#ecc3a4',1101,(190,86,66),120); skn('skin_p2','#e8c7a8',1102,(180,96,72),60,True); skn('skin_p3','#dfae88',1103); skn('skin_p4','#cf9a72',1104)
def star(d,x,y,R,c=(226,230,238),c2=(196,60,50)):   # орденская звезда
    P=[(x+(R if i%2==0 else R*.52)*math.cos(i*pi_/8),y+(R if i%2==0 else R*.52)*math.sin(i*pi_/8)) for i in range(16)]; d.polygon(P,fill=c); d.line(P+[P[0]],fill=INK,width=5); d.ellipse([x-R*.34,y-R*.34,x+R*.34,y+R*.34],fill=c2,outline=INK,width=4)
def embr(n,k,c='#e2b64a',pocket=True):   # золотое шитьё: дубовые листья вдоль борта
    im=Image.open(T+n+'.png'); d=ImageDraw.Draw(im); w,h=im.size; cx=w//2; C=col(c)
    for s in(-1,1):
        for j in range(16):
            y=h*(.05+.057*j); x=cx+s*(64+6*math.sin(j)); [d.ellipse([x+s*q*20-15,y+v-11,x+s*q*20+15,y+v+11],fill=C,outline=INK,width=3) for q,v in((0,0),(1.2,-13),(1.2,13))][:k]
        d.line([(cx+s*34,h*.02),(cx+s*36,h)],fill=C,width=10)
    save(im,n)
# мундиры
coat('c_pv','#1f4b38','#b3322a',1111,strap=None,trim='#e2b64a',belt=None); im=Image.open(T+'c_pv.png'); d=ImageDraw.Draw(im); star(d,690,250,74); P=[(cx_,0) for cx_ in(470,554)]; d.polygon([(462,0),(562,0),(524,96),(500,96)],fill=(24,22,26)); d.polygon([(512,70),(560,118),(512,166),(464,118)],fill=(244,240,230)); d.line([(512,70),(512,166)],fill=(24,22,26),width=6); d.line([(464,118),(560,118)],fill=(24,22,26),width=6); save(im,'c_pv')
slv('c_pvs','#1f4b38','#b3322a',1112,'#e2b64a')
coat('c_gr','#2c6048','#b3322a',1113,strap='#efe8d8',trim='#d8b04a',belt='#efe8d8'); im=Image.open(T+'c_gr.png'); d=ImageDraw.Draw(im); r=random.Random(4); P=[(512+210,0),(512+130,0),(512-190,440),(512-110,440)]; d.polygon(P,fill=col('#efe8d8')); wob(d,[P[0],P[3]],INK,5,r); wob(d,[P[1],P[2]],INK,5,r); d.rounded_rectangle([462,180,562,268],12,fill=col('#d8b04a'),outline=INK,width=6); save(im,'c_gr'); slv('c_grs','#2c6048','#b3322a',1114)
coat('c_op1','#1d4334','#b3322a',1115,strap=None,trim='#cfd6de',belt='#dfe3ea',lace=False); slv('c_op1s','#1d4334','#b3322a',1116,'#cfd6de')
coat('c_op2','#23314f','#b3322a',1117,strap=None,trim='#e2b64a',belt='#dfe3ea'); slv('c_op2s','#23314f','#b3322a',1118)
coat('c_op3','#efe8d6','#2c6b8a',1119,strap=None,trim='#e2b64a',belt='#dfe3ea'); slv('c_op3s','#efe8d6','#2c6b8a',1120)
coat('c_kz','#1a3f33','#b3322a',1121,strap=None,trim='#e8bc4e',belt=None,lace=True); embr('c_kz',3); im=Image.open(T+'c_kz.png'); d=ImageDraw.Draw(im); star(d,700,262,70); star(d,690,392,50,(236,200,110),(60,90,170)); save(im,'c_kz'); slv('c_kzs','#1a3f33','#e2b64a',1122)
coat('c_ko','#1f4a3a','#b3322a',1123,strap=None,trim='#cfd6de',belt=None); slv('c_kos','#1f4a3a','#b3322a',1124,'#cfd6de')
def clerk(n,base,seed,w=1024,h=1024):   # потёртый сюртук писаря: заплаты, кляксы, шейный платок
    im=paint(w,h,base,seed,.16,grain=.10,hatch=.13); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; folds(d,base,r,w,h,.45,18); d.polygon([(cx-84,0),(cx+84,0),(cx+26,h*.26),(cx-26,h*.26)],fill=col('#ece4d2')); d.polygon([(cx-60,h*.0),(cx+60,h*.0),(cx+34,h*.09),(cx-34,h*.09)],fill=col('#8a3a34')); d.polygon([(cx-20,h*.08),(cx+30,h*.08),(cx+44,h*.22),(cx-4,h*.20)],fill=col('#7c322e')); wob(d,[(cx-60,0),(cx-34,h*.09),(cx+34,h*.09),(cx+60,0)],INK,5,r)
    for s in(-1,1): P=[(cx+s*84,0),(cx+s*26,h*.26),(cx+s*60,h*.27),(cx+s*170,h*.13),(cx+s*160,0)]; d.polygon(P,fill=dk(base,.82)); wob(d,P,INK,5,r)
    wob(d,[(cx+20,h*.26),(cx+22,h)],INK,6,r); [d.ellipse([cx-24-13,h*(.31+.075*k)-13,cx-24+13,h*(.31+.075*k)+13],fill=col('#b89a5a'),outline=INK,width=4) for k in range(5)]
    for x,y,a,b,c in((cx+190,h*.52,70,60,'#8a7a52'),(cx-250,h*.70,64,72,'#5a5f70')):
        P=[(x-a,y-b),(x+a,y-b*.9),(x+a*.95,y+b),(x-a*.96,y+b*.92)]; d.polygon(P,fill=col(c)); wob(d,P+[P[0]],INK,5,r); [d.line([(x-a+i*a*.4,y-b-9),(x-a+i*a*.4+4,y-b+12)],fill=(230,220,196),width=5) for i in range(6)]; [d.line([(x-a+i*a*.4,y+b-12),(x-a+i*a*.4+4,y+b+9)],fill=(230,220,196),width=5) for i in range(6)]
    for x,y,q in((cx+120,h*.40,22),(cx+150,h*.43,10),(cx-120,h*.36,14),(cx-90,h*.80,26)): d.ellipse([x-q,y-q*.8,x+q,y+q],fill=(30,34,62))
    save(im,n)
clerk('c_ps','#75704f',1131); im=paint(512,512,'#75704f',1132,.16,grain=.10,hatch=.13); d=ImageDraw.Draw(im); r=random.Random(3); d.rectangle([0,400,512,512],fill=col('#20202a')); wob(d,[(0,400),(512,400)],INK,6,r); [d.line([(x,30),(x+16,390)],fill=dk('#75704f',.62),width=4) for x in(60,190,300,440)]; [d.ellipse([x-q,y-q,x+q,y+q],fill=(30,34,62)) for x,y,q in((120,330,16),(150,356,8),(390,300,12))]; save(im,'c_pss')
coat('c_gn1','#3d3a52',None,1133,strap=None,trim='#b8a26a'); slv('c_gn1s','#3d3a52','#2c2a3c',1134)
# гренадерка: латунный налобник с орлом и вензелем
def mitre(n):
    im=paint(512,640,'#d8a83e',1141,.16,grain=.06,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(2); C=dk('#d8a83e',.52); L=dk('#f4d27a',1.0)
    d.rounded_rectangle([18,18,494,622],30,outline=C,width=12); d.rounded_rectangle([34,34,478,606],24,outline=L,width=6)
    for s in(-1,1):   # крылья орла
        for k in range(5): a=.35+.28*k; x0,y0=256+s*34,300; P=[(x0,y0),(x0+s*170*math.cos(a-.3),y0-170*math.sin(a-.3)+40),(x0+s*150*math.cos(a),y0-150*math.sin(a)+50)]; d.polygon(P,fill=dk('#b07c22',1)); wob(d,P+[P[0]],INK,4,r)
        d.ellipse([256+s*42-22,150,256+s*42+22,200],fill=dk('#b07c22',1),outline=INK,width=4); d.polygon([(256+s*60,170),(256+s*92,180),(256+s*60,190)],fill=L)
    d.polygon([(200,220),(312,220),(300,390),(256,440),(212,390)],fill=dk('#b07c22',1)); wob(d,[(200,220),(312,220),(300,390),(256,440),(212,390),(200,220)],INK,5,r); d.polygon([(216,130),(236,90),(256,118),(276,90),(296,130)],fill=L); wob(d,[(216,130),(236,90),(256,118),(276,90),(296,130),(216,130)],INK,4,r)
    ct(d,256,318,'П',PF(120),L); d.rounded_rectangle([90,480,422,590],14,fill=dk('#b07c22',1),outline=INK,width=5); ct(d,256,532,'ПАВЕЛЪ I',PF(66),L); save(im,n)
mitre('mitre')
baroque('zamok','#c9694c',1151,'#e9dcc4',nx=7,lit=.22); baroque('zamokd','#c9694c',1152,'#e9dcc4',nx=7,lit=0)
# ---------- бумаги
def sheet(n,w=1024,h=1448,seed=1,c='#ead9b2',edge=True):
    im=paint(w,h,c,seed,.10,grain=.05,hatch=.03,cell=260); a=np.asarray(im).astype(np.float32); y,x=np.mgrid[0:h,0:w]; q=np.minimum(np.minimum(x,w-x)/w,np.minimum(y,h-y)/h); a*=(.72+.28*np.clip(q/.07,0,1))[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))
INKB=(28,30,58)
def scr(d,x0,x1,y,r,h=15,c=INKB,w=5):   # неразборчивая строка скорописью
    x=x0
    while x<x1-20:
        L=r.uniform(50,150); P=[]; n=int(L/8)
        for i in range(n): P.append((x+i*8,y+math.sin(i*1.9+r.random()*.5)*h*r.uniform(.5,1)-(h*1.5 if r.random()<.10 else 0)))
        if len(P)>1: d.line([(min(px,x1),py) for px,py in P],fill=c,width=w,joint='curve')
        x+=L+24
def sigp(x,y,s):   # росчерк
    P=[]
    for i in range(80): u=i/79; P.append((x+s*(u*3.1+.35*math.sin(u*9)),y+s*(.22*math.sin(u*15)*(1-u)+.30*math.sin(u*5+2))))
    return P
def seal(im,x,y,R,seed=3):   # сургуч
    d=ImageDraw.Draw(im); r=random.Random(seed); P=[(x+R*(1+.10*math.sin(i*1.7+seed)+.05*r.random())*math.cos(i*pi_/18),y+R*(1+.10*math.sin(i*1.7+seed)+.05*r.random())*math.sin(i*pi_/18)) for i in range(36)]; d.polygon(P,fill=(166,26,30)); d.line(P+[P[0]],fill=(70,10,14),width=8); d.ellipse([x-R*.7,y-R*.7,x+R*.7,y+R*.7],outline=(108,14,20),width=8); ct(d,x,y-4,'П',PF(int(R*.95)),(222,86,76))
def head(d,w,t='ПРИКАЗЪ',y=120): ct(d,w/2,y,t,PF(120),(30,26,34)); d.line([(150,y+84),(w-150,y+84)],fill=(30,26,34),width=6); d.line([(230,y+102),(w-230,y+102)],fill=(30,26,34),width=3)
r=random.Random(5)
im=sheet('x',seed=1161); save(im,'pr_blank'); im=im.copy(); d=ImageDraw.Draw(im); head(d,1024); save(im,'pr_head')
imt=im.copy(); dt=ImageDraw.Draw(imt); [scr(dt,110,914-(260 if k==3 else 0),300+k*88,random.Random(40+k)) for k in range(4)]; save(imt,'pr_top'); imm=sheet('x',seed=1163); dm=ImageDraw.Draw(imm); head(dm,1024,'МАНИФЕСТЪ'); [scr(dm,110,914-(260 if k==3 else 0),300+k*88,random.Random(60+k)) for k in range(4)]; save(imm,'pr_man'); [scr(d,110,914-(200 if k%4==3 else 0),300+k*92,r) for k in range(8)]; save(im,'pr_text')                               # текст без подписи
im2=im.copy(); d=ImageDraw.Draw(im2); ct(d,640,1150,'Павелъ',MS(190),INKB); d.line(sigp(400,1250,150),fill=INKB,width=9,joint='curve'); seal(im2,240,1200,110); save(im2,'pr_sign')   # подписанный
im=sheet('x',seed=1162); d=ImageDraw.Draw(im); head(d,1024,y=110); [scr(d,110,914,270+k*80,r) for k in range(3)]; ct(d,512,585,'Подпоручикъ Киже',MS(112),INKB); [scr(d,110,914,730+k*80,r) for k in range(3)]; ct(d,650,1160,'Павелъ',MS(180),INKB); d.line(sigp(410,1260,150),fill=INKB,width=9,joint='curve'); seal(im,240,1210,105); save(im,'pr_kije')
def tline(n,t,size,w,h,c=INKB,u=0,x=24):   # рукописная строка с альфой для «проявления»
    im=Image.new('RGBA',(w,h),c+(0,)); d=ImageDraw.Draw(im); f=MS(size)
    while f.getlength(t)>w-2*x: size-=2; f=MS(size)
    b=d.textbbox((0,0),t,font=f); d.text((x,h/2-(b[1]+b[3])/2),t,font=f,fill=c+(255,),stroke_width=2,stroke_fill=c+(255,)); save(im,n); return (f.getlength(t)+2*x)/w
S={}
for n,t,s,w,h in(('tl_alive','Генералъ Киже — живъ.',210,1500,300),('tl_dead1','Умеръ…',250,900,340),('tl_dead2','писарь.',250,900,340),('tl_umer','умеръ',300,1000,400),('tl_ud1','умеръ отъ',190,1000,300),('tl_ud2','удара.',260,1000,360),('tl_kije','подпоручикъ Киже',190,1500,300),('tl_gen','Генералъ Киже',200,1400,300)): S[n]=(tline(n,t,s,w,h),w/h)
im=Image.new('RGBA',(1200,520),INKB+(0,)); d=ImageDraw.Draw(im); ct(d,600,200,'Павелъ',MS(280),INKB+(255,),stroke_width=3,stroke_fill=INKB+(255,)); d.line([(x,y) for x,y in sigp(120,400,300)],fill=INKB+(255,),width=14,joint='curve'); save(im,'tl_sign')
import json; json.dump(S,open(T+'tl.json','w'))
im=Image.new('RGBA',(512,512),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(9); P=[(256+R*math.cos(a),256+R*math.sin(a)) for a,R in[(i*pi_/24,130+50*math.sin(i*2.3)+r.uniform(-24,40)*(i%3==0)) for i in range(48)]]; d.polygon(P,fill=(22,24,48,255)); [d.ellipse([256+R*math.cos(a)-q,256+R*math.sin(a)-q,256+R*math.cos(a)+q,256+R*math.sin(a)+q],fill=(22,24,48,255)) for a,R,q in[(r.random()*6.28,r.uniform(190,240),r.uniform(5,16)) for _ in range(14)]]; d.ellipse([200,190,240,214],fill=(120,130,170,255)); save(im,'blot')
im=paint(1024,560,'#c9b78e',1171,.12,hatch=.05); d=ImageDraw.Draw(im); d.rectangle([30,30,994,530],outline=(60,52,44),width=10); d.rectangle([52,52,972,508],outline=(60,52,44),width=4); ct(d,512,150,'АССИГНАЦІЯ',PF(96),(44,36,40)); ct(d,512,300,'25 рублей',MS(150),INKB); scr(d,150,860,430,random.Random(3)); d.ellipse([800,340,940,480],outline=(150,40,36),width=9); save(im,'assig')
im=paint(420,1024,'#e8e2d4',1181,.12); d=ImageDraw.Draw(im); r=random.Random(3); [d.polygon([(0,k*170),(420,k*170-190),(420,k*170-105),(0,k*170+85)],fill=(30,28,34)) for k in range(-2,9)]; save(im,'verst')
im=paint(1024,360,'#ded2b4',1182,.14); d=ImageDraw.Draw(im); d.rectangle([14,14,1010,346],outline=(30,24,24),width=16); ct(d,512,150,'СИБИРЬ',RO(190),(28,24,28)); ct(d,512,292,'4000 вёрстъ',PF(72),(150,34,30)); save(im,'sibir')
def plate(n,t):
    w,h=1020,215; im=Image.new('RGB',(w,h),(22,12,14)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,w-8,h-8],18,outline=(214,40,34),width=8); s=130
    while RO(s).getlength(t)>w-110: s-=4
    ct(d,w/2,h/2-2,t,RO(s),(255,120,104)); save(im,n)
plate('pl_pa','ПАВЕЛ I')
# чёрная ткань гроба с крестом-галуном, корешки дел
im=paint(512,1024,'#3a2430',1191,.12,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(4); wob(d,[(40,20),(40,1004)],col('#d8b04a'),16,r); wob(d,[(472,20),(472,1004)],col('#d8b04a'),16,r); d.rectangle([232,140,280,820],fill=col('#d8b04a')); d.rectangle([130,300,382,348],fill=col('#d8b04a')); save(im,'cofl')
im=paint(1024,512,'#6a4a30',1192,.18); d=ImageDraw.Draw(im); r=random.Random(8); x=8
while x<1010:
    w=r.randint(34,80); h=r.randint(300,470); c=r.choice(['#d9c79c','#c9b184','#e6d8b4','#8a3a34','#3f5a4c','#b49a68']); d.rectangle([x,500-h,x+w,500],fill=col(c),outline=INK,width=5); [d.line([(x+8,500-h+q),(x+w-8,500-h+q)],fill=dk(c,.6),width=5) for q in(50,66,h-60)]; x+=w+3
save(im,'dela')
print('текстуры готовы',S)
im=Image.new('RGB',(256,256),(166,26,30)); d=ImageDraw.Draw(im); ct(d,128,120,'П',PF(210),(224,92,82)); save(im,'sealp')
