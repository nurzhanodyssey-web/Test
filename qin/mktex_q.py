# Рисованные текстуры серии «Цинь Шихуанди»: ханьфу, доспехи, глина, черепица, лак, утрамбованная земля, свиток, рыба
from tex import *
import sys
RO=lambda s: ImageFont.truetype(D+'/fonts/RussoOne-Regular.ttf',s)
CJ=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',s)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c))
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
INK=(16,11,10)
def tile(im,b=170):   # бесшовно: край плавно подмешивается из сдвинутой копии
    a=np.asarray(im).astype(np.float32); h,w=a.shape[:2]
    for ax,n in((1,w),(0,h)):
        r=np.roll(a,n//2,ax); x=np.minimum(np.arange(n),np.arange(n)[::-1]); k=np.clip(1-x/b,0,1); k=k*k*(3-2*k); k=k[None,:,None] if ax==1 else k[:,None,None]; a=a*(1-k)+r*k
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def robe(n,base,collar,sash,seed,motif=None,mc='#c9a24a',hem=None,w=1024,h=1024):
    # запах «крест-накрест»: левая пола поверх; пояс; кант
    im=paint(w,h,base,seed,.13,grain=.08,hatch=.11); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; C=col(collar); s=h*1.0
    for k in range(20):
        x=r.random()*w; y0=h*r.uniform(.42,.6); p=[(x+math.sin(y/150+k)*9,y) for y in range(int(y0),h,30)]
        if len(p)>1: d.line(p,fill=dk(base,.58),width=r.choice([3,4,6]))
    if motif=='gold':
        for i in range(8):
            for j in range(7):
                x=i*128+(64 if j%2 else 0); y=j*150+60
                d.ellipse([x-34,y-34,x+34,y+34],outline=col(mc),width=5); wob(d,[(x-20,y+8),(x-8,y-14),(x+6,y+4),(x+18,y-12)],col(mc),5,r); d.ellipse([x-5,y+12,x+5,y+22],fill=col(mc))
    if motif=='wave':
        for j in range(6):
            for i in range(17): d.arc([i*64-32,h*.60+j*70,i*64+32,h*.60+j*70+64],180,360,fill=dk(base,1.5),width=4)
    # воротник: полосы от плеч к правому боку
    def band(p,ww):
        q=[]; 
        for (x,y),(nx,ny) in zip(p,[(0,0)]*len(p)): q.append((x,y))
        d.line(q,fill=C,width=ww,joint='curve'); 
    a=[(cx-120,-10),(cx-62,h*.10),(cx+40,h*.27),(cx+150,h*.40)]; b=[(cx+120,-10),(cx+62,h*.10),(cx+5,h*.185)]
    d.polygon([(cx-64,0),(cx+64,0),(cx+24,h*.13),(cx,h*.17)],fill=(236,228,210)); wob(d,[(cx-20,0),(cx,h*.12),(cx+20,0)],INK,3,r)
    band(b,58); wob(d,[(x-30,y+4) for x,y in b],INK,5,r); wob(d,[(x+30,y+6) for x,y in b],INK,5,r)
    band(a,60); wob(d,[(x-26,y+16) for x,y in a],INK,5,r); wob(d,[(x+26,y-14) for x,y in a],INK,5,r)
    y0,y1=h*.40,h*.485; d.rectangle([0,y0,w,y1],fill=col(sash)); wob(d,[(0,y0),(w,y0)],INK,5,r); wob(d,[(0,y1),(w,y1)],INK,5,r)
    for k in range(3): wob(d,[(0,y0+(y1-y0)*(k+1)/4),(w,y0+(y1-y0)*(k+1)/4)],dk(sash,.7),3,r)
    d.rectangle([cx-34,y0-6,cx+34,y1+6],fill=col(mc)); rect(d,cx-34,y0-6,cx+34,y1+6,r,INK,5)
    wob(d,[(cx+70,y1),(cx+96,h)],INK,5,r); d.line([(cx+82,y1),(cx+108,h)],fill=C,width=22); wob(d,[(cx+96,y1),(cx+122,h)],INK,4,r)
    if hem: d.rectangle([0,h*.93,w,h],fill=col(hem)); wob(d,[(0,h*.93),(w,h*.93)],INK,5,r)
    save(im,n); return im
robe('c_emp','#17151b','#8f1a1e','#8f1a1e',301,'gold','#c9992f','#8f1a1e'); robe('c_serv','#b8602c','#ead9b4','#5a2f1c',302,None,'#d8b46a','#7d3d1c'); robe('c_eun','#4a2a55','#17131a','#1d1820',303,'wave','#8d8f92','#241826')
robe('c_of1','#7a2622','#1b1518','#1f1a1c',304,None,'#b08a3c','#3a1614'); robe('c_of2','#2f5346','#1b1518','#1f1a1c',305,None,'#b08a3c','#182a24'); robe('c_of3','#2c3f63','#1b1518','#1f1a1c',306,None,'#b08a3c','#17213a')
def sleeve(n,base,seed,trim=None):
    im=paint(512,512,base,seed,.12,grain=.08,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(seed)
    if trim: d.rectangle([0,430,512,512],fill=col(trim)); wob(d,[(0,430),(512,430)],INK,5,r)
    for k in range(6): x=r.random()*512; d.line([(x,40),(x+20,410)],fill=dk(base,.62),width=4)
    save(im,n)
sleeve('c_emps','#17151b',311,'#8f1a1e'); sleeve('c_servs','#b8602c',312,'#ead9b4'); sleeve('c_euns','#4a2a55',313,'#17131a'); sleeve('c_of1s','#7a2622',314); sleeve('c_of2s','#2f5346',315); sleeve('c_of3s','#2c3f63',316)
def armor(n,plate,lace,under,seed,clay=False):
    w=h=1024; im=paint(w,h,under,seed,.12,grain=.07,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; P=col(plate)
    for j in range(9):
        y=int(h*.17+j*62); n_=16
        for i in range(n_+1):
            x=i*64-(32 if j%2 else 0); k=r.uniform(.82,1.12); d.rounded_rectangle([x+3,y,x+61,y+72],10,fill=dk(P,k),outline=INK,width=4); d.line([(x+10,y+8),(x+52,y+8)],fill=dk(P,1.45),width=3)
            for q in(22,42): d.ellipse([x+q-5,y+20,x+q+5,y+30],fill=col(lace)); d.line([(x+q,y+34),(x+q,y+52)],fill=col(lace),width=5)
    d.rectangle([0,h*.73,w,h*.76],fill=INK)
    d.polygon([(cx-150,0),(cx+150,0),(cx+90,h*.12),(cx,h*.18),(cx-90,h*.12)],fill=col(lace)); wob(d,[(cx-150,0),(cx-90,h*.12),(cx,h*.18),(cx+90,h*.12),(cx+150,0)],INK,6,r); wob(d,[(cx-60,0),(cx+26,h*.15)],INK,5,r)
    d.rectangle([0,h*.13,w,h*.17],fill=dk(P,.7)) if 0 else None
    save(im,n); return im
armor('c_arm','#3b3230','#b3251f','#6b2a24',321); armor('c_armc','#8d6a55','#a78068','#86644f',322)
# глина: терракота с серой землёй, трещинами
def clay(n,base,seed,cr=9,dirt=.5):
    im=paint(1024,1024,base,seed,.20,grain=.10,hatch=.09,cell=200); g=np.clip((noise(1024,1024,230,seed+4)-.50)*4,0,1)[...,None]*dirt; a=np.asarray(im).astype(np.float32); a=a*(1-g)+np.array([150,136,118])*g; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(cr):
        x,y=r.random()*1024,r.random()*1024; p=[(x,y)]; an=r.random()*6.28
        for k in range(r.randint(4,9)): an+=r.gauss(0,.6); x+=34*math.cos(an); y+=34*math.sin(an); p.append((x,y))
        d.line(p,fill=(38,26,20),width=r.choice([3,4,5]))
    for _ in range(70): x,y=r.random()*1024,r.random()*1024; q=r.uniform(2,8); d.ellipse([x-q,y-q,x+q,y+q],fill=dk(base,r.choice([.6,.75,1.2])))
    save(im,n)
clay('clay','#a8745a',331); clay('clay2','#8f7a68',332,14,.7); clay('clayd','#6f4d3c',333)
im=robe('c_servc','#a8745a','#c0917a','#7d5442',334,None,'#b98a72','#7d5442'); sleeve('c_servcs','#a8745a',335,'#c0917a')
# крыша: ряды полукруглой черепицы
im=paint(1024,1024,'#3d4248',341,.14,dirt=.4); a=np.asarray(im).astype(np.float32); x=np.arange(1024); a*=(.62+.55*np.abs(np.sin(x*np.pi/64)))[None,:,None]; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
for y in range(0,1024,86):
    for i in range(16): d.arc([i*64,y-26,i*64+64,y+30],0,180,fill=INK,width=6)
for i in range(17): d.line([i*64,0,i*64,1024],fill=INK,width=6)
hatching(im,341,.1); save(im,'roofq')
# красный лак, чёрный лак с узором, земля слоями, камень
im=paint(1024,1024,'#7c1d1a',342,.14,hatch=.1,dirt=.35); d=ImageDraw.Draw(im); r=random.Random(1); [wob(d,[(x,0),(x,1024)],dk('#7c1d1a',.45),4,r) for x in range(0,1025,128)]; save(im,'lacr')
im=paint(1024,1024,'#1b1517',343,.12,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(2)
for j in range(4):
    y=128+j*256
    for i in range(8):
        x=i*128+64; s=1 if (i+j)%2 else -1; wob(d,[(x-46,y+30*s),(x-46,y-30*s),(x+18,y-30*s),(x+18,y+8*s),(x-14,y+8*s)],(164,30,26),9,r,2); d.ellipse([x+30,y-6,x+44,y+8],fill=(196,150,56))
    [d.line([0,y+q*92,1024,y+q*92],fill=(164,30,26),width=7) for q in(-1,1)]; [d.line([0,y+q*104,1024,y+q*104],fill=(196,150,56),width=4) for q in(-1,1)]
save(im,'lacb')
im=paint(1024,1024,'#9a6c42',344,.18,dirt=.35,hatch=.1); a=np.asarray(im).astype(np.float32).copy(); r=random.Random(3); y=0
while y<1024: h_=r.randint(34,60); a[y:y+h_]*=r.uniform(.78,1.12); y+=h_
im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); y=0; r=random.Random(3)
while y<1024: h_=r.randint(34,60); r.uniform(0,1); wob(d,[(0,y),(1024,y)],dk('#9a6c42',.5),3,r,3); y+=h_
for _ in range(60): x,y=r.random()*1024,r.random()*1024; q=r.uniform(4,15); d.ellipse([x-q,y-q*.7,x+q,y+q*.7],fill=dk('#9a6c42',r.uniform(.5,1.2)),outline=(30,20,14),width=2)
a=np.asarray(im).astype(np.float32); r_=np.roll(a,512,1); x_=np.minimum(np.arange(1024),np.arange(1024)[::-1]); k_=np.clip(1-x_/150,0,1)[None,:,None]; im=Image.fromarray(np.clip(a*(1-k_)+r_*k_,0,255).astype(np.uint8)); save(im,'rammed')
def blocks(n,base,seed,w=256,h=128):
    im=paint(1024,1024,base,seed,.16,dirt=.5,hatch=.12); a=np.asarray(im).astype(np.float32).copy(); r=random.Random(seed)
    for j in range(1024//h):
        for i in range(-1,1024//w+1): x=i*w+(w//2 if j%2 else 0); a[j*h:(j+1)*h,max(0,x):max(0,x+w)]*=r.uniform(.78,1.14)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for j in range(1024//h):
        wob(d,[(0,j*h),(1024,j*h)],INK,7,r); 
        for i in range(-1,1024//w+1): x=i*w+(w//2 if j%2 else 0); wob(d,[(x,j*h),(x,(j+1)*h)],INK,7,r); d.line([(x+10,j*h+9),(x+w-14,j*h+9)],fill=dk(base,1.4),width=3)
    save(im,n)
blocks('stoneq','#56625f',351); blocks('brickq','#7d7468',352,128,64); blocks('floorq','#4a4f52',353,256,256)
# вход-плита гробницы: кольца и маска таотэ
im=paint(1024,1024,'#59605c',354,.18,dirt=.5,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(9); rect(d,30,30,994,994,r,INK,12); rect(d,70,70,954,954,r,(120,130,122),7); wob(d,[(512,70),(512,954)],INK,8,r)
for s in(-1,1):
    cx=512+s*220; d.ellipse([cx-120,330,cx+120,570],outline=(150,120,60),width=16); d.ellipse([cx-120,330,cx+120,570],outline=INK,width=4); d.ellipse([cx-62,392,cx+62,508],fill=(196,150,56),outline=INK,width=8); d.ellipse([cx-24,424,cx+24,476],fill=INK); wob(d,[(cx-s*-130,250),(cx,290),(cx-s*130,240)],(150,120,60),20,r)
    wob(d,[(cx-90,640),(cx-30,700),(cx+40,650),(cx+90,720)],(150,120,60),16,r); [wob(d,[(cx-100+q*50,760),(cx-80+q*50,840)],INK,8,r) for q in range(5)]
save(im,'gateq')
# решётчатое окно (бумага светится)
def lattice(n,k,lit):
    im=paint(512,768,'#e2b878' if lit else '#3a3038',k,.10); e=Image.new('RGB',im.size,(255,176,84) if lit else 0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(e); r=random.Random(k)
    for x in range(0,513,64): d.line([x,0,x,768],fill=(44,20,16),width=12); q.line([x,0,x,768],fill=0,width=12)
    for y in range(0,769,64): d.line([0,y,512,y],fill=(44,20,16),width=12); q.line([0,y,512,y],fill=0,width=12)
    d.rectangle([0,0,511,767],outline=(70,22,18),width=30); q.rectangle([0,0,511,767],outline=0,width=30); save(im,n); save(e,n+'_e')
lattice('latt',361,True)
# экран из бумаги для теней: тёплое пятно света
def screen(n,c0,c1,seed):
    w,h=1024,1536; y,x=np.mgrid[0:h,0:w].astype(np.float32); q=np.clip(1-np.sqrt(((x-w/2)/(w*.75))**2+((y-h*.50)/(h*.62))**2),0,1)**.8; f=noise(w,h,90,seed,4); a=(np.array(col(c1))[None,None]*(1-q[...,None])+np.array(col(c0))[None,None]*q[...,None])*(.82+.36*f[...,None]); r=np.random.RandomState(seed)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); rr=random.Random(seed)
    for _ in range(420): x0,y0=rr.random()*w,rr.random()*h; an=rr.random()*6.28; L=rr.uniform(10,60); d.line([x0,y0,x0+L*math.cos(an),y0+L*math.sin(an)],fill=tuple(int(v*rr.choice([.86,.92,1.08])) for v in im.getpixel((int(x0),int(y0)))),width=1)
    save(im,n)
screen('scr_w','#ffd58c','#7a3512',371); screen('scr_r','#ff5a34','#4a0a08',372)
# знамя с печатью «Цинь»
im=paint(512,1024,'#16131a',381,.12,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(4); d.rectangle([0,0,512,46],fill=(150,28,24)); d.rectangle([0,978,512,1024],fill=(150,28,24)); rect(d,24,24,488,1000,r,(150,28,24),14); d.ellipse([96,300,416,620],fill=(158,30,26)); wob(d,[(256+160*math.cos(a),460+160*math.sin(a)) for a in np.linspace(0,6.3,40)],INK,7,r); ct(d,256,462,'秦',CJ(230),(238,222,190),stroke_width=6,stroke_fill=(238,222,190)); save(im,'bannerq')
# занавеска кареты
im=paint(1024,1024,'#7d1a1c',382,.14,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(6)
for j in range(6):
    for i in range(6): x,y=i*180+(90 if j%2 else 0),j*175+60; d.ellipse([x-30,y-30,x+30,y+30],outline=(190,140,50),width=7); d.ellipse([x-8,y-8,x+8,y+8],fill=(190,140,50))
d.rectangle([0,940,1024,1024],fill=(24,18,20)); save(im,'curtq')
# рыба
im=paint(512,512,'#7f8f94',391,.12); d=ImageDraw.Draw(im)
for j in range(20):
    for i in range(20): x=i*28+(14 if j%2 else 0); y=j*26; d.arc([x-15,y-13,x+15,y+15],300,60,fill=(48,58,64),width=3)
a=np.asarray(im).astype(np.float32); g=np.linspace(0,1,512)[:,None,None]; a=a*(1-.0*g); save(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),'fishq')
# таблички рулетки
def plate(n,t):
    w,h=1020,215; im=Image.new('RGB',(w,h),(22,12,14)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,w-8,h-8],18,outline=(214,40,34),width=8); s=130
    while RO(s).getlength(t)>w-110: s-=4
    ct(d,w/2,h/2-2,t,RO(s),(255,120,104)); save(im,n)
plate('pl_qi','ШИХУАНДИ')
# Китай 1974: синяя куртка, небо, поле
cloth('c_mao','#3f5a80',401,'uniform',acc='#cfd6de'); cloth('c_mao2','#5a6470',402,'uniform',acc='#cfd6de'); cloth('c_mao3','#6d6148',403,'uniform',acc='#cfd6de')
im=paint(1024,1024,'#b98a52',411,.22,cell=130,dirt=.35,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(8)
for _ in range(90): x,y=r.random()*1024,r.random()*1024; p=[(x,y)]; [p.append((p[-1][0]+r.gauss(0,26),p[-1][1]+r.gauss(0,26))) for k in range(3)]; d.line(p,fill=dk('#b98a52',.55),width=3)
a=np.asarray(im).astype(np.float32); m=a.mean((0,1)); im=Image.fromarray(np.clip(m+(a-m)*.72,0,255).astype(np.uint8)); save(tile(im),'dryq')
# кожа постарше, для Ши Хуан-ди и евнуха
def skn(n,base,s):
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); m=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(m); [q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=80) for k in(-1,1)]; im.paste((176,84,62),(0,0),m.filter(ImageFilter.GaussianBlur(20))); save(im,n)
skn('skin_q1','#d8a884',421); skn('skin_q2','#c08a64',422); skn('skin_q3','#e6cdb4',423); skn('skin_dead','#8f9a90',424)
print('текстуры готовы')

# глина: белое исподнее на тёплый обожжённый тон
import numpy as _np
from PIL import Image as _I
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex','c_servc.png'); _a=_np.asarray(_I.open(_f).convert('RGB'),float); _mn=_a.min(2); _sat=(_a.max(2)-_mn)/(_a.max(2)+1e-6); _k=(_np.clip((_mn-120)/50,0,1)*_np.clip((.24-_sat)/.08,0,1))[...,None]; _l=_a.mean(2,keepdims=True)/235; _I.fromarray((_a*(1-_k)+_k*_l*_np.array([190,140,115])).clip(0,255).astype('uint8')).save(_f)
