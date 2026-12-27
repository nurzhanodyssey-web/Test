# Рисованные текстуры серии «Лифт»: фахверк, одежда 1518 года, худи, табло лифта, кнопки, песчаник собора
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
import tex; from tex import *; T=tex.T=H_+'/tex/'
def save(im,n): im.save(T+n+'.png'); return im
tex.save=save
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10); PX=1024
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
_m=open(H_+'/../murad/mktex_m.py').read(); exec(_m[_m.index('def folds('):_m.index('def vest(')])
def beam(d,a,b,w,r,c='#4a2c1a'):
    (x0,y0),(x1,y1)=a,b; L=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/L*w/2,(x1-x0)/L*w/2; P=[(x0+nx,y0+ny),(x1+nx,y1+ny),(x1-nx,y1-ny),(x0-nx,y0-ny)]
    d.polygon(P,fill=col(c)); [d.line([(x0+nx*k,y0+ny*k),(x1+nx*k,y1+ny*k)],fill=dk(c,.62),width=3) for k in(-.4,.1,.5)]; wob(d,P+[P[0]],INK,5,r)
def fw(n,base,wood,seed,lit,shut):   # фасад: низ камень, два этажа фахверка, окна
    w,h=1024,1280; im=paint(w,h,base,seed,.12,dirt=.35,hatch=.09); e=Image.new('RGB',(w,h),0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(e); r=random.Random(seed); y0=int(h*.68)
    im.paste(paint(w,h-y0,'#9a8468',seed+3,.16,hatch=.1),(0,y0))
    for j in range(5):
        for i in range(-1,9): x=i*128+(64 if j%2 else 0); d.rounded_rectangle([x+4,y0+j*82+4,x+124,y0+j*82+78],14,outline=(62,50,40),width=5)
    B=lambda a,b,W=34: beam(d,a,b,W,r,wood)
    for ya,yb in((0,.34),(.34,.68)):
        ya*=h; yb*=h
        for i in range(4): x=20+i*328; (i<3) and B((x+30,yb-10),(x+95,ya+20),26) if (i+int(ya>0))%2 else (i<3 and B((x+300,yb-10),(x+235,ya+20),26))
        [B((20+i*328,ya),(20+i*328,yb)) for i in range(4)]; B((0,ya+12),(w,ya+12),40); B((0,yb-8),(w,yb-8),40)
    k=0
    for ya,yb in((.075,.25),(.415,.59)):
        for i in range(3):
            x=20+i*328+164-72; a,b=ya*h,yb*h; on=lit[k%len(lit)]; k+=1; d.rectangle([x,a,x+144,b],fill=(255,190,98) if on else (34,40,52)); on and q.rectangle([x,a,x+144,b],fill=(255,150,60))
            for z in(1,2): d.line([(x+z*48,a),(x+z*48,b)],fill=(40,24,16),width=7); on and q.line([(x+z*48,a),(x+z*48,b)],fill=0,width=7)
            for z in(1,2,3): yy=a+(b-a)*z/4; d.line([(x,yy),(x+144,yy)],fill=(40,24,16),width=7); on and q.line([(x,yy),(x+144,yy)],fill=0,width=7)
            for s in(-1,1): X=x-46 if s<0 else x+144; d.rectangle([X,a-8,X+46,b+8],fill=col(shut)); rect(d,X,a-8,X+46,b+8,r,INK,5); [d.line([(X+6,yy),(X+40,yy)],fill=dk(shut,.6),width=4) for yy in range(int(a)+8,int(b),18)]
            rect(d,x-6,a-10,x+150,b+10,r,INK,8); d.rectangle([x-40,b+10,x+184,b+26],fill=dk(wood,1)); [d.ellipse([x-36+g*26,b-12+r.randint(-6,6),x-8+g*26,b+14],fill=r.choice([(200,44,40),(70,112,56),(226,170,60)])) for g in range(8)]
    d.rectangle([110,h*.76,320,h],fill=dk(wood,1.15)); rect(d,110,h*.76,320,h,r,INK,9); [d.line([(110+z*42,h*.76),(110+z*42,h)],fill=dk(wood,.6),width=6) for z in range(1,5)]; d.ellipse([282,h*.88,302,h*.88+20],fill=(200,160,70))
    on=lit[-1]; d.rectangle([540,h*.76,880,h*.90],fill=(255,190,98) if on else (30,32,40)); on and q.rectangle([540,h*.76,880,h*.90],fill=(255,150,60)); rect(d,540,h*.76,880,h*.90,r,INK,10); [d.line([(540+z*68,h*.76),(540+z*68,h*.90)],fill=(40,24,16),width=8) for z in range(1,5)]
    save(im,n); save(e.filter(ImageFilter.GaussianBlur(2)),n+'_e')
    g=paint(1024,1024,base,seed+7,.12,dirt=.3,hatch=.09); d=ImageDraw.Draw(g); [beam(d,(x,0),(x,1024),36,r,wood) for x in(180,346,678,844)]; beam(d,(0,560),(1024,560),40,r,wood); beam(d,(0,1004),(1024,1004),44,r,wood); beam(d,(346,1000),(180,560),28,r,wood); beam(d,(678,1000),(844,560),28,r,wood); d.rectangle([430,640,594,880],fill=(30,34,44)); rect(d,430,640,594,880,r,INK,12); d.line([(512,640),(512,880)],fill=INK,width=8); d.line([(430,760),(594,760)],fill=INK,width=8); save(g,n+'g')
fw('fw0','#ead9b4','#5a3420',2001,(0,0,1,0,1,0,1),'#7a3a2c'); fw('fw1','#d98f5e','#43261a',2002,(1,0,0,0,0,1,0),'#3f6a5c'); fw('fw2','#c9d0b0','#5a3a22',2003,(0,1,0,1,0,0,1),'#8a5a2c'); fw('fw3','#c86a52','#3a2218',2004,(0,0,0,1,0,0,0),'#d8b060')
def tun(n,base,shirt,belt,seed,lace=True,apron=None,w=1024,h=1024):   # крестьянская куртка/лиф
    im=paint(w,h,base,seed,.15,grain=.09,hatch=.13); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; folds(d,base,r,w,h,.5,18); P=[(cx-92,0),(cx+92,0),(cx+34,h*.30),(cx-34,h*.30)]; d.polygon(P,fill=col(shirt)); wob(d,[P[0],P[3],P[2],P[1]],INK,6,r)
    if lace:
        for k in range(5): y=h*(.05+.05*k); q=80-13*k; d.line([(cx-q,y),(cx+q-10,y+38)],fill=INK,width=6); d.line([(cx+q,y),(cx-q+10,y+38)],fill=INK,width=6)
    if apron: P=[(cx-200,h*.50),(cx+200,h*.50),(cx+240,h),(cx-240,h)]; d.polygon(P,fill=col(apron)); wob(d,P+[P[0]],INK,5,r)
    d.rectangle([0,h*.46,w,h*.52],fill=col(belt)); [wob(d,[(0,y),(w,y)],INK,5,r) for y in(h*.46,h*.52)]
    for _ in range(3): x,y=r.uniform(100,w-160),r.uniform(h*.58,h*.85); d.rectangle([x,y,x+90,y+80],fill=dk(base,r.choice([.72,1.3]))); rect(d,x,y,x+90,y+80,r,INK,4); [d.line([(x+z*18,y-7),(x+z*18,y+8)],fill=INK,width=3) for z in range(6)]
    save(im,n); s=paint(512,512,base,seed+1,.13,grain=.08,hatch=.12); d=ImageDraw.Draw(s); d.rectangle([0,390,512,512],fill=col(shirt)); wob(d,[(0,390),(512,390)],INK,6,r); save(s,n+'s')
def sk(n,base,hem,seed,apron=None):
    im=paint(1024,1024,base,seed,.15,grain=.08,hatch=.13); d=ImageDraw.Draw(im); r=random.Random(seed)
    for i in range(22): x=i*47+r.randint(-8,8); d.line([(x+6*math.sin(y/90+i),y) for y in range(60,1024,40)],fill=dk(base,.6),width=r.choice([4,6]))
    if apron: P=[(400,0),(624,0),(690,930),(334,930)]; d.polygon(P,fill=col(apron)); wob(d,P+[P[0]],INK,6,r); [d.line([(420+i*40,40),(400+i*52,900)],fill=dk(apron,.8),width=4) for i in range(5)]
    d.rectangle([0,930,1024,1024],fill=col(hem)); wob(d,[(0,930),(1024,930)],INK,5,r); r2=random.Random(seed+5); [d.polygon([(x,1024),(x+20,980-r2.randint(0,20)),(x+40,1024)],fill=dk(base,.35)) for x in range(0,1024,46)]; save(im,n)
tun('c_fr','#2f6f7c','#f0e6d0','#6a3a24',2011); sk('sk_fr','#2f6f7c','#e0c27a',2012,'#efe4cc')
tun('c_p1','#8a5a2e','#e6d8b8','#3a2418',2013); tun('c_p2','#a83c30','#efe2c6','#e0b050',2014,apron='#eadfc6'); tun('c_p3','#50703c','#e2d2ac','#5a3420',2015); tun('c_p4','#5a4a7c','#efe2c6','#c08a3c',2016,apron='#d8c8a0'); tun('c_p5','#c08a34','#f0e6d0','#5a2a20',2017); tun('c_p6','#6a5a4a','#d8c8a8','#8a2a24',2018)
sk('sk_a','#a83c30','#6a2420',2021,'#eadfc6'); sk('sk_b','#5a4a7c','#c8a04a',2022,'#d8c8a0'); sk('sk_c','#7a5a34','#e0d0a8',2023)
# худи: кенгурушка, шнурки, логотип-стрелка вниз
im=paint(1024,1024,'#e8aa24',2031,.10,grain=.07,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(3); folds(d,'#e8aa24',r,1024,1024,.5,14); [wob(d,[(512+s*34,0),(512+s*40,250)],(250,244,230),13,r) for s in(-1,1)]; [d.ellipse([512+s*40-11,244,512+s*40+11,276],fill=(240,234,220),outline=INK,width=3) for s in(-1,1)]
P=[(380,650),(644,650),(720,890),(304,890)]; d.polygon(P,fill=dk('#e8aa24',.88)); wob(d,P+[P[0]],INK,7,r); d.rectangle([0,950,1024,1024],fill=dk('#e8aa24',.75)); wob(d,[(0,950),(1024,950)],INK,6,r); P=[(486,360),(538,360),(538,450),(580,450),(512,540),(444,450),(486,450)]; d.polygon(P,fill=(30,26,28)); save(im,'c_hood')
s=paint(512,512,'#e8aa24',2032,.1,hatch=.1); d=ImageDraw.Draw(s); d.rectangle([0,440,512,512],fill=dk('#e8aa24',.72)); wob(d,[(0,440),(512,440)],INK,6,r); save(s,'c_hoods')
tun('c_md','#23202a','#efe8d8','#8a6a2c',2033,lace=False); tun('c_md2','#7c1f26','#efe8d8','#c8a04a',2034,lace=False)
# табло
YRS=[2026,2019,2003,1987,1969,1953,1945,1937,1929,1921,1916,1912,1880,1840,1815,1793,1760,1720,1690,1666,1644,1612,1590,1571,1553,1540,1530,1524,1520,1519,1518]
def led(n,t,c=(255,46,30),a=None):
    im=Image.new('RGB',(720,300),(16,8,8)); g=Image.new('RGB',(720,300),0); d=ImageDraw.Draw(g); f=RO(200); ct(d,(400 if a else 360),150,t,f,c)
    if a: s=1 if a=='v' else -1; d.polygon([(40,150-60*s),(140,150-60*s),(90,150+60*s)],fill=c)
    im=ImageChops.lighter(im,ImageChops.add(g,g.filter(ImageFilter.GaussianBlur(14)))); d=ImageDraw.Draw(im); [d.line([(x,0),(x,300)],fill=(10,4,4),width=2) for x in range(0,720,12)]; [d.line([(0,y),(720,y)],fill=(10,4,4),width=2) for y in range(0,300,12)]; save(im,n)
[led('yr_%d'%y,str(y),a='v') for y in YRS]; led('yr_off','- - - -')
# панель кнопок-годов
im=paint(512,1100,'#5a5458',2041,.1); d=ImageDraw.Draw(im); e=Image.new('RGB',(512,1100),0); q=ImageDraw.Draw(e); r=random.Random(4)
for i,y in enumerate((2026,1912,1793,1666,1518)): Y=130+i*200; on=y==1518; [p.ellipse([176,Y-80,336,Y+80],fill=c,outline=INK if p is d else None,width=8) for p,c in((d,(255,70,50) if on else (214,204,186)),)]; ct(d,256,Y,str(y),RO(56),(40,10,8) if on else (40,34,34)); on and q.ellipse([176,Y-80,336,Y+80],fill=(255,40,24))
save(im,'btns'); save(e,'btns_e')
# стены лифта: шлифованный металл с царапинами, панели
a=np.asarray(paint(1024,1024,'#7c6a66',2042,.10,dirt=.3,hatch=.03)).astype(np.float32); n_=np.random.RandomState(1).normal(0,1,(1024,1)); n_=np.convolve(n_[:,0],np.ones(3)/3,'same'); a+=n_[:,None,None]*9; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(6)
for x in(0,512): d.line([(x,0),(x,1024)],fill=INK,width=12); d.line([(x+10,0),(x+10,1024)],fill=(170,150,144),width=4)
for y in(0,512): d.line([(0,y),(1024,y)],fill=INK,width=12)
[d.ellipse([x-9,y-9,x+9,y+9],fill=(170,154,148),outline=INK,width=3) for x in(44,468,556,980) for y in(44,468,556,980)]
for _ in range(40): x,y=r.random()*1024,r.random()*1024; L=r.uniform(20,150); g=r.uniform(-.6,.6); d.line([(x,y),(x+L*math.cos(g),y+L*math.sin(g))],fill=r.choice([(180,164,158),(52,42,42)]),width=2)
save(im,'lfwall')
# песчаник собора: стрельчатые окна
im=paint(1024,1024,'#b0705a',2051,.14,dirt=.35,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(5)
for i in range(4):
    x=i*256+128; [d.line([(x+s*110,0),(x+s*110,1024)],fill=dk('#b0705a',.5),width=16) for s in(-1,1)]; d.rectangle([x-56,300,x+56,900],fill=(34,28,38)); d.polygon([(x-56,302),(x,170),(x+56,302)],fill=(34,28,38)); wob(d,[(x-62,900),(x-62,300),(x,160),(x+62,300),(x+62,900)],INK,9,r); d.line([(x,190),(x,900)],fill=dk('#b0705a',.8),width=10); [d.line([(x-56,y),(x+56,y)],fill=dk('#b0705a',.7),width=6) for y in(450,600,750)]
[wob(d,[(0,y),(1024,y)],INK,8,r) for y in(40,960)]; save(im,'dom')
# тёплая брусчатка, красный занавес-башмак, горная дорога, сукно
_h=open(H_+'/../haiti/mktex_h.py').read(); exec(_h[_h.index('def cobble('):_h.index("cobble('cobble'")]); cobble('cob18','#a08a70',2061,82)
save(paint(1024,1024,'#6f8a4a',2062,.25,cell=120,dirt=.3,hatch=.14),'grass18')
def cloth_(n,base,seed,k=.7):
    im=paint(512,512,base,seed,.10,grain=.06,hatch=.08); d=ImageDraw.Draw(im); r=random.Random(seed); [wob(d,[(0,y),(170,y+r.gauss(0,16)),(340,y+r.gauss(0,16)),(512,y)],dk(base,k),5,r) for y in range(20,512,40)]; save(im,n)
im=paint(1024,1024,'#a4512f',541,.20,dirt=.35); d=ImageDraw.Draw(im); r=random.Random(2)
for y in range(0,1024,64):
    for i in range(-1,17): x=i*64+(32 if (y//64)%2 else 0); c=dk('#a4512f',r.uniform(.6,1.25)); d.rounded_rectangle([x+2,y-20,x+62,y+62],26,fill=c,outline=INK,width=5)
save(im,'rooft')
def notice():
    im=paint(700,900,'#e6d6ac',2071,.1,dirt=.3); d=ImageDraw.Draw(im); r=random.Random(8); MS=ImageFont.truetype(H_+'/fonts/Playfair.ttf',96); ct(d,350,120,'ЗАПРЕЩЕНО',ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',88),(150,20,20)); ct(d,350,235,'играть и плясать',ImageFont.truetype(H_+'/fonts/Playfair.ttf',68),(40,26,20)); [wob(d,[(80,y),(620-r.randint(0,140),y)],(70,52,40),7,r) for y in range(340,640,52)]; d.ellipse([260,680,440,860],fill=(168,26,28),outline=INK,width=7); ct(d,350,770,'1518',ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',56),(90,8,12)); save(im,'ban18')
notice()
_t=open(H_+'/../timur/mktex_t.py').read(); GLD='#d9a83a'
im=paint(1024,1400,'#5a2418',813,.2,hatch=.14); d=ImageDraw.Draw(im); [d.rectangle([q,q,1024-q,1400-q],outline=col(GLD),width=w_) for q,w_ in((50,12),(90,5))]; save(im,'bkc'); [save(im,'bk%d'%q) for q in range(8)]
_m2=open(H_+'/../murad/mktex_m.py').read(); D=H_; exec(_m2[_m2.index('def moontex('):_m2.index('moontex()\n')]); moontex()
print('ok')
