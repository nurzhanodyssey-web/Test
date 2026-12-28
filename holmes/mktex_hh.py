# Рисованные текстуры серии «Доктор Холмс»: обои с глазами, кирпич, царапины, номера, фасады Чикаго, вывески, бирки, газета
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
import tex; from tex import *; T=tex.T=H_+'/tex/'
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)
    im.save(p); return im
tex.save=save
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s)
PF=lambda s,w=800: font('Playfair.ttf',s,w)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10)
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
# обои: дамаск, в котором прячутся глаза
B='#2f6a62'; im=paint(1024,1024,B,4001,.13,dirt=.35,hatch=.08); d=ImageDraw.Draw(im); c=dk(B,1.36); c2=dk(B,.62); g=(196,160,84)
for i in range(8): d.line([(i*128+64,0),(i*128+64,1024)],fill=dk(B,.82),width=10)
for j in range(5):
    for i in range(5):
        x=i*256+(128 if j%2 else 0); y=j*256
        for s in(-1,1): d.polygon([(x,y-104),(x+s*24,y-62),(x+s*84,y-20),(x+s*88,y+6),(x+s*30,y+58),(x,y+104),(x+s*8,y)],fill=c); d.arc([x+s*74-30,y-70,x+s*74+30,y-10],0,360,fill=g,width=6)
        d.polygon([(x-62,y),(x-24,y-28),(x+24,y-28),(x+62,y),(x+24,y+28),(x-24,y+28)],fill=g,outline=c2); d.ellipse([x-24,y-24,x+24,y+24],fill=c2); d.ellipse([x-8,y-14,x+6,y],fill=g)
hatching(im,7,.08); save(im,'wall_hh')
# кирпич
def brick(n,base,seed,mort='#6d625c'):
    im=paint(1024,1024,mort,seed,.10,dirt=.3); d=ImageDraw.Draw(im); q=random.Random(seed); bh=64
    for j in range(16):
        for i in range(-1,8):
            x=i*128+(64 if j%2 else 0); y=j*bh; k=q.uniform(.74,1.18); a=[q.uniform(-3,3) for _ in range(8)]; d.polygon([(x+5+a[0],y+5+a[1]),(x+123+a[2],y+5+a[3]),(x+123+a[4],y+59+a[5]),(x+5+a[6],y+59+a[7])],fill=dk(base,k),outline=INK); d.line([(x+10,y+11),(x+112,y+10)],fill=dk(base,k*1.25),width=4)
            if q.random()<.3: d.line([(x+30,y+20),(x+60,y+44)],fill=dk(base,.5),width=3)
    hatching(im,seed,.10); save(im,n)
brick('brick_r','#a2432e',4002); brick('brick_d','#5c4640',4003,'#3a3230')
# царапины на двери (альфа)
im=Image.new('RGBA',(1000,1100),(0,0,0,0)); d=ImageDraw.Draw(im); q=random.Random(5); f=ImageFont.truetype(H_+'/fonts/Oswald.ttf',250) if os.path.exists(H_+'/fonts/Oswald.ttf') else RO(210)
def scratch(txt,y,fs):
    ff=RO(fs); m=Image.new('L',(1000,330),0); ct(ImageDraw.Draw(m),500,160,txt,ff,255); a=np.array(m)>120
    for _ in range(5200):
        x0=q.randint(0,999); y0=q.randint(0,329)
        if not a[y0,x0]: continue
        an=q.uniform(1.15,1.75) if q.random()<.75 else q.uniform(-.3,.3); L=q.uniform(18,46); P=[(x0+math.cos(an)*L*t,y0+math.sin(an)*L*t) for t in(-.5,-.25,0,.25,.5)]; P=[p for p in P if 0<=int(p[0])<1000 and 0<=int(p[1])<330 and a[int(p[1]),int(p[0])]]
        if len(P)>1: d.line([(p[0],p[1]+y) for p in P],fill=q.choice([(244,214,158,255),(226,188,126,255),(120,60,30,255),(250,228,180,255)]),width=q.randint(3,7))
import math
scratch('НЕ',20,300); scratch('ЗАКРЫВАЙ',350,164); scratch('ДВЕРЬ',670,250)
for x in(180,230,280,330): d.line([(x,960),(x-20+q.randint(-9,9),1080)],fill=(230,196,140,255),width=9)
save(im,'scr')
# номер, бирка ключа, бирка чемодана
def tag(n,w,h,base,L):
    im=paint(w,h,base,4010+len(n),.07,dirt=.3,hatch=.05); d=ImageDraw.Draw(im); d.rectangle([14,14,w-14,h-14],outline=(60,34,18),width=8)
    for t,y,s,c,ff in L: ct(d,w/2,y,t,(RO if ff else PF)(s),c)
    save(im,n)
tag('n13',512,300,'#d8a83c',[('13',150,240,(40,22,12),1)]); tag('key13',512,512,'#e6d3a0',[('№',110,110,(90,40,20),0),('13',310,280,(150,22,18),1)])
for i in range(1,7): tag('n%d'%i,300,300,'#d8a83c',[(str(i),150,250,(40,22,12),1)])
tag('tag_you',900,560,'#ead9ac',[('ПОСТОЯЛЕЦ',110,104,(60,34,18),1),('ТЫ',345,330,(176,20,18),1)])
for i,t in enumerate(('ЭММА','ДЖОН','МИННИ','№ 7','№ 9','№ 12')): tag('tag%d'%i,600,380,'#cdbb8c',[(t,190,150,(60,34,18),1)])
tag('tagq',600,380,'#cdbb8c',[('?',190,300,(150,22,18),1)])
# вывески
def sign(n,w,h,base,L,fg=(250,226,170)):
    im=paint(w,h,base,4030+len(L[0][0]),.10,dirt=.3,hatch=.08); d=ImageDraw.Draw(im); d.rectangle([16,16,w-16,h-16],outline=fg,width=10); [ct(d,w/2,y,t,RO(s),fg) for t,y,s in L]; save(im,n)
sign('sg_full',1000,460,'#8e1c1a',[('МЕСТ НЕТ',230,160)]); sign('sg_hot',1200,300,'#1e3a4a',[('ГОСТИНИЦА',150,170)]); sign('sg_holm',1200,460,'#2a1a18',[('ДОКТОР ХОЛМС',150,130),('ЕСТЬ МЕСТА',320,130)]); sign('sg_fair',1400,420,'#a8281e',[('ВСЕМИРНАЯ ВЫСТАВКА',140,100),('ЧИКАГО 1893',300,120)]); sign('sg_new',1200,400,'#3a2350',[('НОВАЯ ГОСТИНИЦА',200,122)])
# фасады
def fac(n,base,seed,night,trim):
    im=paint(1024,1400,base,seed,.12,dirt=.4,hatch=.10); d=ImageDraw.Draw(im); q=random.Random(seed)
    for y in range(0,1400,28): d.line([(0,y),(1024,y)],fill=dk(base,.80),width=3)
    for y in range(0,1400,28): [d.line([(x+(24 if (y//28)%2 else 0),y),(x+(24 if (y//28)%2 else 0),y+28)],fill=dk(base,.80),width=2) for x in range(0,1024,72)]
    for j in range(3):
        for i in range(4):
            x=60+i*240; y=110+j*330; lit=q.random()<(.45 if night else 0); C=(255,196,96) if lit else ((30,36,58) if night else (120,160,180)); d.rectangle([x-14,y-30,x+174,y+226],fill=dk(trim,.9),outline=INK,width=6); d.rectangle([x,y,x+160,y+200],fill=C,outline=INK,width=7); d.line([(x+80,y),(x+80,y+200)],fill=INK,width=8); d.line([(x,y+90),(x+160,y+90)],fill=INK,width=8); d.rectangle([x-24,y+206,x+184,y+232],fill=col(trim),outline=INK,width=5)
            if lit and q.random()<.4: d.ellipse([x+30,y+100,x+80,y+150],fill=(60,30,30)); d.rectangle([x+20,y+140,x+92,y+198],fill=(60,30,30))
    d.rectangle([0,0,1024,56],fill=col(trim),outline=INK,width=8); [d.rectangle([x,56,x+36,84],fill=col(trim),outline=INK,width=4) for x in range(10,1024,78)]
    d.rectangle([0,1090,1024,1400],fill=dk(base,.55),outline=INK,width=8)
    for i in range(3): x=50+i*330; d.rectangle([x,1140,x+260,1380],fill=(255,206,120) if night else (150,176,180),outline=INK,width=9); d.polygon([(x-16,1130),(x+276,1130),(x+290,1190),(x-30,1190)],fill=col(('#b3231c','#2a5a4a','#c08a2c')[(i+seed)%3]),outline=INK)
    save(im,n)
for i,(b,t) in enumerate((('#8a3f2e','#d8c49a'),('#7a6a54','#e2d2a8'),('#5a4a5c','#c8b48c'),('#99603a','#dccca6'))): fac('fch%d'%i,b,4040+i,True,t); fac('fcd%d'%i,b,4050+i,False,t)
# газета
im=paint(900,1200,'#ddd2b4',4061,.07,dirt=.4,hatch=.05); d=ImageDraw.Draw(im); K=(24,18,16); ct(d,450,80,'ЧИКАГСКИЕ ВЕСТИ',PF(84),K); d.line([(40,140),(860,140)],fill=K,width=8); ct(d,450,260,'ПРОПАЛИ',RO(150),(150,20,18)); ct(d,450,410,'ПОСТОЯЛЬЦЫ',RO(112),K)
for x in(50,470): [d.line([(x,y),(x+(380 if (y//24)%5 else 240),y)],fill=(90,80,70),width=6) for y in range(520,1160,24)]
d.rectangle([50,520,430,900],fill=(150,138,112),outline=K,width=8); ct(d,240,710,'?',RO(300),K); save(im,'np_hh'); save(im.crop((0,0,900,640)),'np_hh2')
# одежда: дорожный пиджак героя, жёлтый в клетку; рукав
def plaid(n,base,seed,front):
    im=paint(1024,1024,base,seed,.07,hatch=.08); d=ImageDraw.Draw(im); L=dk(base,.72); H=dk(base,1.22)
    for i in range(0,1024,128): d.line([(i,0),(i,1024)],fill=L,width=12); d.line([(0,i),(1024,i)],fill=L,width=12); d.line([(i+64,0),(i+64,1024)],fill=H,width=5); d.line([(0,i+64),(1024,i+64)],fill=H,width=5)
    if front:
        c=512; d.polygon([(c-110,0),(c+110,0),(c+14,330),(c-14,330)],fill=(240,232,212),outline=INK); d.polygon([(c-26,30),(c+26,30),(c+40,250),(c,300),(c-40,250)],fill=(176,30,26),outline=INK)
        for s in(-1,1): d.polygon([(c+s*90,0),(c+s*190,60),(c+s*150,150),(c+s*180,180),(c+s*12,350)],fill=dk(base,.86),outline=INK); d.line([(c+s*90,0),(c+s*190,60),(c+s*150,150),(c+s*180,180),(c+s*12,350)],fill=INK,width=6)
        d.line([(c,340),(c,1024)],fill=INK,width=6); [d.ellipse([c+16,y,c+46,y+30],fill=(70,40,20),outline=INK,width=4) for y in(390,510,630)]
        for s in(-1,1): d.rectangle([c+s*150-60,690,c+s*150+60,730],fill=dk(base,.6),outline=INK,width=5)
    save(im,n)
plaid('c_hh','#d9982e',4071,1); plaid('c_hhs','#d9982e',4072,0)
im=Image.open(T+'puff.png').convert('RGBA'); a=np.array(im).astype(float); a[...,:3]*=np.array([.62,.92,.36]); save(Image.fromarray(a.clip(0,255).astype(np.uint8)),'puffg')
print('ok')
