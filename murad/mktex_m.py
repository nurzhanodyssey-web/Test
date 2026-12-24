# Рисованные текстуры серии «Мурад IV»: османская одежда, дома с эркерами, черепица, свинец, ковёр, побелка
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tex import *
RO=lambda s: ImageFont.truetype(D+'/fonts/RussoOne-Regular.ttf',s)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c))
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
INK=(16,11,10)
def folds(d,base,r,w,h,y0=.45,n=20,k=.6):
    for i in range(n):
        x=r.random()*w; p=[(x+math.sin(y/150+i)*9,y) for y in range(int(h*r.uniform(y0,y0+.18)),h,30)]
        if len(p)>1: d.line(p,fill=dk(base,k),width=r.choice([3,4,6]))
def vest(n,shirt,vst,sash,seed,trim='#c9a24a',pant=None,open_=150,apron=None,stripes=None,w=1024,h=1024):
    # рубаха, распахнутый жилет, широкий кушак; ниже — шаровары/подол
    im=paint(w,h,shirt,seed,.12,grain=.07,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2
    if stripes:
        for i in range(0,12): d.rectangle([0,i*52+14,w,i*52+36],fill=col(stripes))
    [wob(d,[(cx+x0,r.uniform(150,240)),(cx+x0*.62,h*.31),(cx+x0*.5,h*.42)],dk(shirt,.80),4,r) for x0 in(-104,-70,64,96)]
    d.polygon([(cx-46,0),(cx+46,0),(cx+8,h*.20),(cx-8,h*.20)],fill=(176,122,92)); wob(d,[(cx-46,0),(cx-8,h*.20),(cx+8,h*.20),(cx+46,0)],INK,5,r)
    if vst:
        for s in(-1,1):
            e=[(cx+s*92,0),(cx+s*(open_*.80),h*.16),(cx+s*open_,h*.30),(cx+s*(open_*.86),h*.42)]; d.polygon(e+[(cx+s*560,h*.42),(cx+s*560,0)],fill=col(vst)); q=ImageDraw.Draw(im); [q.line([(cx+s*r.uniform(170,480),r.uniform(20,200)),(cx+s*r.uniform(170,480),h*.40)],fill=dk(vst,.62),width=4) for _ in range(9)]
            wob(d,e,col(trim),20,r); wob(d,[(x-s*12,y) for x,y in e],INK,5,r); wob(d,[(x+s*13,y) for x,y in e],INK,4,r); [d.ellipse([cx+s*(open_*.93+34)-9,h*(.10+.07*k)-9,cx+s*(open_*.93+34)+9,h*(.10+.07*k)+9],fill=col(trim),outline=INK,width=3) for k in range(4)]
            for k in range(3): wob(d,[(cx+s*250,h*.10+k*70),(cx+s*300,h*.13+k*70),(cx+s*250,h*.16+k*70)],col(trim),7,r)
    if pant: d.rectangle([0,h*.50,w,h],fill=col(pant)); folds(d,pant,r,w,h,.52,22); [d.line([(x,h*.52),(x+r.gauss(0,16),h*.62)],fill=dk(pant,.6),width=5) for x in range(20,w,46)]
    if apron: d.polygon([(cx-190,h*.50),(cx+190,h*.50),(cx+220,h*.93),(cx-220,h*.93)],fill=col(apron)); wob(d,[(cx-190,h*.5),(cx-220,h*.93),(cx+220,h*.93),(cx+190,h*.5)],INK,5,r); [d.ellipse([x-q,y-q*.7,x+q,y+q*.7],fill=dk(apron,.62)) for x,y,q in((cx-90,h*.63,34),(cx+70,h*.72,46),(cx-30,h*.82,24),(cx+130,h*.60,16),(cx+20,h*.60,12))]
    y0,y1=h*.40,h*.52; d.rectangle([0,y0,w,y1],fill=col(sash)); wob(d,[(0,y0),(w,y0)],INK,5,r); wob(d,[(0,y1),(w,y1)],INK,5,r)
    for k in range(5): wob(d,[(0,y0+(y1-y0)*(k+.7)/5.4),(w/2,y0+(y1-y0)*(k+.9)/5.4+8),(w,y0+(y1-y0)*(k+.5)/5.4)],dk(sash,.62),4,r)
    d.polygon([(cx+110,y0+30),(cx+170,y0+20),(cx+196,h*.68),(cx+120,h*.70)],fill=dk(sash,.92)); wob(d,[(cx+110,y0+30),(cx+120,h*.70),(cx+196,h*.68),(cx+170,y0+20)],INK,5,r); [d.line([(cx+124+i*14,h*.70),(cx+122+i*14,h*.73)],fill=dk(sash,.8),width=6) for i in range(6)]
    save(im,n)
def caftan(n,base,sash,seed,trim='#c9a24a',motif=None,mc='#d8b04a',fur=None,w=1024,h=1024):
    im=paint(w,h,base,seed,.13,grain=.08,hatch=.11); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; folds(d,base,r,w,h)
    if motif=='tulip':
        for j in range(7):
            for i in range(9):
                x=i*128+(64 if j%2 else 0); y=j*150+40; c=col(mc); d.polygon([(x,y-46),(x-26,y+8),(x,y+30),(x+26,y+8)],fill=c); d.polygon([(x-20,y-30),(x-34,y+4),(x-8,y+26)],fill=dk(mc,.75)); d.polygon([(x+20,y-30),(x+34,y+4),(x+8,y+26)],fill=dk(mc,.75)); d.line([(x,y+30),(x+4,y+62)],fill=c,width=6); wob(d,[(x-26,y+8),(x,y-46),(x+26,y+8)],INK,3,r)
    if motif=='stripe': [d.rectangle([x,0,x+34,h],fill=dk(base,.72)) for x in range(20,w,96)]
    d.polygon([(cx-58,0),(cx+58,0),(cx,h*.13)],fill=(232,224,206)); wob(d,[(cx-58,0),(cx,h*.13),(cx+58,0)],INK,5,r); wob(d,[(cx,h*.13),(cx+4,h)],INK,6,r); d.line([(cx+16,h*.14),(cx+20,h)],fill=col(trim),width=12)
    for k in range(8): y=h*.15+k*h*.075; wob(d,[(cx-80,y),(cx+80,y)],col(trim),15,r); wob(d,[(cx-80,y-9),(cx+80,y-9)],INK,3,r); d.ellipse([cx-12,y-12,cx+12,y+12],fill=col(trim),outline=INK,width=4)
    if sash: 
        y0,y1=h*.41,h*.50; d.rectangle([0,y0,w,y1],fill=col(sash)); [wob(d,[(0,y0+(y1-y0)*k/4),(w,y0+(y1-y0)*k/4+4)],INK if k in(0,4) else dk(sash,.6),5 if k in(0,4) else 3,r) for k in range(5)]
    if fur:
        for s in(-1,1):
            e=[(cx+s*74,0),(cx+s*120,h*.16),(cx+s*130,h*.5),(cx+s*140,h)]
            d.line(e,fill=col(fur),width=84,joint='curve')
            for u in range(130): t=r.random(); k=min(2,int(t*3)); f=t*3-k; x=e[k][0]+(e[k+1][0]-e[k][0])*f+r.uniform(-34,34); y=e[k][1]+(e[k+1][1]-e[k][1])*f; d.line([(x,y),(x+r.gauss(0,5),y+r.uniform(16,34))],fill=dk(fur,r.choice([.80,.86,.92])),width=4)
            for u in range(12): t=(u+.5)/12; k=min(2,int(t*3)); f=t*3-k; x=e[k][0]+(e[k+1][0]-e[k][0])*f+(-1)**u*16; y=e[k][1]+(e[k+1][1]-e[k][1])*f; d.line([(x,y),(x+2,y+30)],fill=(40,32,30),width=8)
            wob(d,[(x-s*40,y) for x,y in e],INK,5,r); wob(d,[(x+s*46,y) for x,y in e],INK,5,r)
    save(im,n)
def sleeve(n,base,seed,trim=None,stripes=None):
    im=paint(512,512,base,seed,.12,grain=.08,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(seed)
    if stripes: [d.rectangle([0,i*52+8,512,i*52+30],fill=col(stripes)) for i in range(10)]
    if trim: d.rectangle([0,430,512,512],fill=col(trim)); wob(d,[(0,430),(512,430)],INK,5,r)
    for k in range(6): x=r.random()*512; d.line([(x,40),(x+20,410)],fill=dk(base,.62),width=4)
    save(im,n)
vest('c_me','#e6dcc4','#7a4422','#b5742c',501,'#d9a44a','#4a3424',150,'#d9c8a4'); sleeve('c_mes','#e6dcc4',502)
vest('c_ahm','#ece4d0','#2f6a4c','#a8322a',503,'#e0b45a','#3a3f52',150); sleeve('c_ahms','#ece4d0',504)
vest('c_sail','#dcd6c6',None,'#a83226',505,pant='#2e3a55',stripes='#35507e'); sleeve('c_sails','#dcd6c6',506,None,'#35507e')
caftan('c_sch','#3f5f86','#d9cba8',507,'#d9cba8','stripe'); sleeve('c_schs','#3f5f86',508,'#2a3f5c')
caftan('c_gnt','#5b5148','#2c2521',509,'#3a312a'); sleeve('c_gnts','#5b5148',510,'#3a312a')
caftan('c_old','#5d3350','#3a2136',511,'#8a5a78'); sleeve('c_olds','#5d3350',512)
caftan('c_jan','#a8261f','#e8dcc0',513,'#e2bd62'); sleeve('c_jans','#a8261f',514,'#1f3a63')
caftan('c_sul','#8d1519','#d9a83a',515,'#e2bd62','tulip','#d9a83a','#e9e0cc'); sleeve('c_suls','#8d1519',516,'#e9e0cc')
caftan('c_pal','#ece3cc','#8d1519',517,'#d9a83a','tulip','#c8b48a'); sleeve('c_pals','#ece3cc',518,'#8d1519')
# платки/тюрбаны
def cloth_(n,base,seed,k=.7):
    im=paint(512,512,base,seed,.10,grain=.06,hatch=.08); d=ImageDraw.Draw(im); r=random.Random(seed); [wob(d,[(0,y),(170,y+r.gauss(0,16)),(340,y+r.gauss(0,16)),(512,y)],dk(base,k),5,r) for y in range(20,512,40)]; save(im,n)
cloth_('turb','#efe7d3',521); cloth_('turb_g','#8c7a5a',522); cloth_('turb_r','#a83a2c',523); cloth_('turb_b','#4c6a94',524)
# деревянные дома с эркером: 4 фасада (низ — камень, верх — доски) + свет окон
def ohouse(n,base,seed,lit):
    w,h=1024,1280; im=paint(w,h,base,seed,.16,hatch=.12,dirt=.35); e=Image.new('RGB',(w,h),0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(e); r=random.Random(seed)
    for y in range(0,int(h*.68),44): wob(d,[(0,y),(w,y)],dk(base,.55),4,r,2)
    st=paint(w,int(h*.32),'#8a7f70',seed+3,.18,hatch=.12); im.paste(st,(0,int(h*.68))); y0=int(h*.68)
    for j in range(5):
        for i in range(-1,9): x=i*128+(64 if j%2 else 0); d.rounded_rectangle([x+4,y0+j*82+4,x+124,y0+j*82+78],14,outline=(40,32,28),width=5)
    d.rectangle([0,y0-26,w,y0],fill=dk(base,.4))
    for j,(ya,yb) in enumerate(((h*.08,h*.29),(h*.40,h*.62))):
        for i in range(3):
            x=150+i*280; W_=170; on=lit[(i+3*j)%len(lit)]; d.rectangle([x,ya,x+W_,yb],fill=(255,186,92) if on else (26,28,40)); on and q.rectangle([x,ya,x+W_,yb],fill=(255,150,58))
            for k in range(1,5): d.line([(x+k*W_/5,ya),(x+k*W_/5,yb)],fill=(48,28,18),width=8); on and q.line([(x+k*W_/5,ya),(x+k*W_/5,yb)],fill=0,width=8)
            for k in range(1,6): yy=ya+(yb-ya)*k/6; d.line([(x,yy),(x+W_,yy)],fill=(48,28,18),width=8); on and q.line([(x,yy),(x+W_,yy)],fill=0,width=8)
            rect(d,x-12,ya-12,x+W_+12,yb+12,r,(36,22,16),16); rect(d,x-26,ya-26,x+W_+26,yb+26,r,INK,5)
    d.rectangle([90,h*.75,300,h],fill=dk('#5a3a24',.9)); rect(d,90,h*.75,300,h,r,INK,9); [d.line([(90+k*52,h*.75),(90+k*52,h)],fill=(34,20,14),width=6) for k in range(1,4)]; d.ellipse([262,h*.88,282,h*.88+20],fill=(210,170,80))
    on=lit[-1]; d.rectangle([560,h*.76,840,h*.90],fill=(255,186,92) if on else (24,24,34)); on and q.rectangle([560,h*.76,840,h*.90],fill=(255,150,58)); rect(d,560,h*.76,840,h*.90,r,INK,10); [d.line([(560+k*56,h*.76),(560+k*56,h*.90)],fill=(34,20,14),width=8) for k in range(1,5)]; on and [q.line([(560+k*56,h*.76),(560+k*56,h*.90)],fill=0,width=8) for k in range(1,5)]
    save(im,n); save(e,n+'_e')
def cumba(n,base,seed,lit):
    w,h=1024,1024; im=paint(w,h,base,seed,.16,hatch=.12,dirt=.3); e=Image.new('RGB',(w,h),0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(e); r=random.Random(seed)
    for y in range(0,h,46): wob(d,[(0,y),(w,y)],dk(base,.55),4,r,2)
    for j in range(2):
        for i in range(3):
            x=70+i*310; W_=250; ya,yb=70+j*490,420+j*490; on=lit[(i+3*j)%len(lit)]; d.rectangle([x,ya,x+W_,yb],fill=(255,186,92) if on else (26,28,40)); on and q.rectangle([x,ya,x+W_,yb],fill=(255,150,58))
            for k in range(1,5): d.line([(x+k*W_/5,ya),(x+k*W_/5,yb)],fill=(48,28,18),width=10); on and q.line([(x+k*W_/5,ya),(x+k*W_/5,yb)],fill=0,width=10)
            for k in range(1,7): yy=ya+(yb-ya)*k/7; d.line([(x,yy),(x+W_,yy)],fill=(48,28,18),width=10); on and q.line([(x,yy),(x+W_,yy)],fill=0,width=10)
            rect(d,x-12,ya-12,x+W_+12,yb+12,r,(36,22,16),18)
    save(im,n); save(e,n+'_e')
cumba('ohc0','#9a5a40',535,(1,0,1,0,1,0)); cumba('ohc1','#5c7a82',536,(0,1,0,0,0,1)); cumba('ohc2','#a88a50',537,(0,0,1,0,0,0)); cumba('ohc3','#7a5868',538,(0,0,0,0,0,0))
ohouse('oh0','#8a4a34',531,(1,0,1,0,0,1)); ohouse('oh1','#4f6a72',532,(0,1,0,0,1,0)); ohouse('oh2','#9a7a44',533,(0,0,1,1,0,0)); ohouse('oh3','#6d4a5a',534,(0,0,0,0,1,0))
# черепица (полукруглая терракота), свинец куполов, песчаник мечетей
im=paint(1024,1024,'#a4512f',541,.20,dirt=.35); a=np.asarray(im).astype(np.float32); x=np.arange(1024); a*=(.60+.55*np.abs(np.sin(x*np.pi/64)))[None,:,None]; r=random.Random(2); im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
for y in range(0,1024,74):
    for i in range(16):
        if r.random()<.14: d.rectangle([i*64+6,y+14,i*64+58,y+70],fill=dk('#a4512f',r.uniform(.55,1.25)))
        d.arc([i*64,y-24,i*64+64,y+28],0,180,fill=INK,width=6)
for i in range(17): d.line([i*64,0,i*64,1024],fill=INK,width=6)
hatching(im,541,.1); save(im,'rooft')
im=paint(1024,1024,'#7f8d97',542,.16,dirt=.3,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(3); [wob(d,[(x,0),(x,1024)],dk('#7f8d97',.5),6,r) for x in range(0,1025,64)]; [wob(d,[(0,y),(1024,y)],dk('#7f8d97',.62),4,r) for y in range(90,1024,230)]; save(im,'lead')
im=paint(1024,1024,'#cbb793',543,.14,dirt=.35,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(4)
for j in range(8):
    wob(d,[(0,j*128),(1024,j*128)],dk('#cbb793',.5),5,r); [wob(d,[(i*256+(128 if j%2 else 0),j*128),(i*256+(128 if j%2 else 0),j*128+128)],dk('#cbb793',.5),5,r) for i in range(5)]
save(im,'sand')
# мечеть: стена с рядами окон
im=paint(1024,1024,'#cbb793',544,.12,dirt=.3,hatch=.1); e=Image.new('RGB',(1024,1024),0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(e); r=random.Random(5)
for j in range(3):
    for i in range(6): x=i*170+48; y=j*330+70; d.rectangle([x,y+50,x+76,y+220],fill=(36,34,50)); d.pieslice([x,y,x+76,y+100],180,360,fill=(36,34,50)); (i+j)%2==0 and (q.rectangle([x+8,y+50,x+68,y+212],fill=(255,150,60)),d.rectangle([x+8,y+50,x+68,y+212],fill=(255,190,100))); wob(d,[(x-8,y+226),(x-8,y+46),(x+38,y-10),(x+84,y+46),(x+84,y+226)],INK,6,r)
    d.line([(0,j*330+10),(1024,j*330+10)],fill=dk('#cbb793',.55),width=12)
save(im,'mosq'); save(e,'mosq_e')
# побелка подвала с выбоинами и кирпичом, доски, ковёр уже есть
def limeb(n,base,seed,k=5):
    im=paint(1024,1024,base,seed,.12,dirt=.45,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(k):
        x,y=r.uniform(100,900),r.uniform(100,900); P=[(x+r.uniform(60,120)*math.cos(a_),y+r.uniform(40,80)*math.sin(a_)) for a_ in np.linspace(0,6.0,12)]; d.polygon(P,fill=(128,72,50)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(P,fill=255); b=paint(1024,1024,'#94583c',seed+9,.2); bd=ImageDraw.Draw(b)
        for j in range(26):
            bd.line([(0,j*40),(1024,j*40)],fill=(60,40,34),width=6); [bd.line([(i*90+(45 if j%2 else 0),j*40),(i*90+(45 if j%2 else 0),j*40+40)],fill=(60,40,34),width=6) for i in range(12)]
        im.paste(b,(0,0),m); d=ImageDraw.Draw(im); wob(d,P+[P[0]],INK,5,r)
    for _ in range(9):
        x,y=r.random()*1024,r.random()*1024; p=[(x,y)]; [p.append((p[-1][0]+r.gauss(0,34),p[-1][1]+r.uniform(10,50))) for _ in range(6)]; d.line(p,fill=dk(base,.45),width=3)
    save(im,n)
limeb('limeb','#c9a878',551,4); limeb('limew2','#ddd2b8',552,1)
# пожарище, мрамор причала, вода: простая
im=paint(1024,1024,'#2c2624',561,.30,cell=120,dirt=.5,hatch=.14); d=ImageDraw.Draw(im); r=random.Random(7)
for _ in range(260): x,y=r.random()*1024,r.random()*1024; q=r.uniform(3,16); d.ellipse([x-q,y-q*.6,x+q,y+q*.6],fill=dk('#2c2624',r.choice([.4,1.6,2.4])))
save(im,'ash')
# ковёр-килим
im=paint(1024,1024,'#8e2a22',571,.10,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(9); C=['#d9a544','#22405c','#e6d6b0','#2f5a46']
for b_ in(0,60,130): rect(d,20+b_,20+b_,1004-b_,1004-b_,r,col(C[b_//60%4]),22 if b_!=60 else 34)
for j in range(5):
    for i in range(5):
        x,y=240+i*136,240+j*136
        for k,z in enumerate((60,40,20)): d.polygon([(x-z,y),(x,y-z),(x+z,y),(x,y+z)],fill=col(C[(i+j+k)%4]))
for i in range(16): x=60+i*60; [d.polygon([(x,y-18),(x+22,y),(x,y+18),(x-22,y)],fill=col(C[i%4])) for y in(98,926)]; [d.polygon([(y-18,x),(y,x+22),(y+18,x),(y,x-22)],fill=col(C[(i+1)%4])) for y in(98,926)]
hatching(im,571,.14); save(im,'kilim')
# чашка: узор (u вдоль окружности)
for i,(b_,c1,c2) in enumerate((('#f0ead8','#2a5a9a','#c0392b'),('#2f6f8f','#f0ead8','#e0b040'),('#b23a2a','#f2e2b8','#2a3f5a'),('#e2b84a','#8a2a20','#2f5a46'),('#3f7a5a','#f0ead8','#e0b040'),('#5a3f7a','#f0ead8','#e0b040'))):
    im=paint(1024,256,b_,580+i,.05,hatch=.04); d=ImageDraw.Draw(im); r=random.Random(i); d.rectangle([0,20,1024,40],fill=col(c1)); d.rectangle([0,206,1024,226],fill=col(c1))
    for k in range(12):
        x=k*86+43; d.polygon([(x,66),(x-26,122),(x,176),(x+26,122)],fill=col(c1 if k%2 else c2)); d.ellipse([x-9,112,x+9,132],fill=col(b_)); d.line([(x+43,90),(x+43,150)],fill=col(c2),width=8)
    save(im,'cup%d'%i)
def plate(n,t):
    w,h=1020,215; im=Image.new('RGB',(w,h),(22,12,14)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,w-8,h-8],18,outline=(214,40,34),width=8); s=130
    while RO(s).getlength(t)>w-110: s-=4
    ct(d,w/2,h/2-2,t,RO(s),(255,120,104)); save(im,n)
plate('pl_mu','МУРАД IV'); plate('pl_qi','ШИХУАНДИ')
def skn(n,base,s,st=False):
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); [q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=80) for k in(-1,1)]; im.paste((176,84,62),(0,0),m.filter(ImageFilter.GaussianBlur(20))); save(im,n)
skn('skin_m1','#dba87e',591); skn('skin_m2','#bd855c',592); skn('skin_m3','#d6a27c',593); skn('skin_m4','#c99872',594)
print('текстуры Стамбула готовы')
def moontex(S=512):
    r=random.Random(4); im=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(im).ellipse((6,6,S-6,S-6),fill=(236,238,228,255)); o=Image.new('RGBA',(S,S),(0,0,0,0)); q=ImageDraw.Draw(o)
    for x,y,a,b in((170,170,85,60),(260,130,60,45),(320,210,90,70),(190,300,60,80),(340,350,50,40),(250,240,60,40)): q.ellipse((x-a,y-b,x+a,y+b),fill=(168,176,190,150))
    im=Image.alpha_composite(im,o.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
    for i in range(16): a=r.uniform(0,6.28); R=r.uniform(40,205); x,y=256+R*math.cos(a),256+R*math.sin(a); k=r.uniform(6,22); d.ellipse((x-k,y-k*.9,x+k,y+k*.9),outline=(150,156,172,255),width=3); d.arc((x-k*.7,y-k*.6,x+k*.7,y+k*.65),200,340,fill=(120,126,145,255),width=2)
    m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse((6,6,S-6,S-6),fill=255); im.putalpha(m.filter(ImageFilter.GaussianBlur(1.5))); im.save(D+'/tex/moon.png')
moontex()
