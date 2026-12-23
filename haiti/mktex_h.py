# Рисованные текстуры серии «Папа Док»: деревянные дома, жесть, булыжник, афиши, ткань, кожа
from tex import *
import sys
RO=lambda s: ImageFont.truetype(D+'/fonts/RussoOne-Regular.ttf',s)
PF=lambda s: font('PlayfairDisplay.ttf',s,900) if os.path.exists(D+'/fonts/PlayfairDisplay.ttf') else RO(s)
OS=lambda s: font('Oswald.ttf',s,700)
def ct(d,x,y,t,f,c): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c)
dk=lambda c,k: tuple(int(v*k) for v in (col(c) if isinstance(c,str) else c))
def boards(im,base,seed,h=34):
    d=ImageDraw.Draw(im); r=random.Random(seed); W,H=im.size
    a=np.asarray(im).astype(np.float32).copy(); 
    for y in range(0,H,h): a[y:y+h]*=r.uniform(.84,1.10)
    im.paste(Image.fromarray(np.clip(a,0,255).astype(np.uint8))); d=ImageDraw.Draw(im)
    for y in range(0,H,h):
        d.line([0,y,W,y],fill=dk(base,.35),width=3); 
        for _ in range(3): x=r.random()*W; d.line([x,y,x,y+h],fill=dk(base,.4),width=2)
    for _ in range(70): x,y=r.random()*W,r.random()*H; d.line([x,y,x+r.uniform(20,90),y+r.gauss(0,2)],fill=dk(base,r.choice([.55,.7,1.2])) ,width=2)
    for _ in range(26):   # облупленная краска
        x,y=r.random()*W,r.random()*H; p=[(x+r.uniform(6,30)*math.cos(k)*1.6,y+r.uniform(4,14)*math.sin(k)) for k in np.linspace(0,6.0,9)]; d.polygon(p,fill=(120,98,74)); 
def shut(d,e,x0,y0,x1,y1,c,trim,r,lit,door=False):
    d.rectangle([x0-14,y0-14,x1+14,y1+(0 if door else 14)],fill=col(trim)); rect(d,x0-14,y0-14,x1+14,y1+(0 if door else 14),r,(18,14,14),5)
    if lit:
        d.rectangle([x0,y0,x1,y1],fill=(255,190,96)); e.rectangle([x0,y0,x1,y1],fill=(255,168,72)); m=(x0+x1)/2; w=(x1-x0)*.30
        for a,b in((x0,x0+w),(x1-w,x1)): lou(d,e,a,y0,b,y1,c,r)
        d.line([m,y0,m,y1],fill=dk(c,.6),width=7); e.line([m,y0,m,y1],fill=0,width=7); d.line([x0,y0+(y1-y0)*.4,x1,y0+(y1-y0)*.4],fill=dk(c,.6),width=7); e.line([x0,y0+(y1-y0)*.4,x1,y0+(y1-y0)*.4],fill=0,width=7)
    else:
        m=(x0+x1)/2; lou(d,e,x0,y0,m,y1,c,r); lou(d,e,m,y0,x1,y1,c,r)
def lou(d,e,a,y0,b,y1,c,r):
    d.rectangle([a,y0,b,y1],fill=col(c)); e.rectangle([a,y0,b,y1],fill=0)
    y=y0+12
    while y<y1-10: d.line([a+9,y,b-9,y],fill=dk(c,.42),width=5); d.line([a+9,y+5,b-9,y+5],fill=dk(c,1.25),width=2); y+=15
    rect(d,a,y0,b,y1,r,(18,14,14),4)
def house(n,base,sh,trim,seed,lit):
    W=1024; im=paint(W,W,base,seed,.12,dirt=.45); boards(im,base,seed); em=Image.new('RGB',(W,W),0); d=ImageDraw.Draw(im); e=ImageDraw.Draw(em); r=random.Random(seed)
    for i in range(3):
        cx=170+i*342; shut(d,e,cx-78,120,cx+78,400,sh,trim,r,(0,i) in lit); 
        if i==1: shut(d,e,cx-92,600,cx+92,1024,sh,trim,r,(1,i) in lit,True)
        else: shut(d,e,cx-80,630,cx+80,880,sh,trim,r,(1,i) in lit)
    d.rectangle([0,478,W,512],fill=col(trim)); wob(d,[(0,478),(W,478)],(18,14,14),5,r); wob(d,[(0,512),(W,512)],(18,14,14),5,r)
    for x in range(0,W,46): d.polygon([(x,512),(x+46,512),(x+23,548)],fill=col(trim)); wob(d,[(x,512),(x+23,548),(x+46,512)],(18,14,14),3,r)
    for s in(0,W-26): d.rectangle([s,0,s+26,W],fill=col(trim)); rect(d,s,0,s+26,W,r,(18,14,14),4)
    hatching(im,seed,.10); save(im,n); save(em.filter(ImageFilter.GaussianBlur(2)),n+'_e')
house('gh1','#2f8f8a','#c9622e','#e8dcc0',101,{(0,0)}); house('gh2','#c4573f','#2f6f66','#efe2c4',102,{(1,2)}); house('gh3','#cf9a35','#3a5f86','#f0e6cf',103,{(0,2),(1,0)}); house('gh4','#5d7f4a','#a33a34','#e9dcc0',104,set())
def planksv(n,base,seed,w=78):
    im=paint(1024,1024,base,seed,.18,dirt=.5); a=np.asarray(im).astype(np.float32).copy(); r=random.Random(seed); X=list(range(0,1024,w))
    for x in X: a[:,x:x+w]*=r.uniform(.72,1.15)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for x in X:
        d.line([x,0,x,1024],fill=(12,9,8),width=7)
        for k in range(5): gx=x+r.uniform(8,w-8); d.line([(gx+4*math.sin(y/80+k),y) for y in range(0,1030,30)],fill=dk(base,.5),width=2)
        for y in(90,930): d.ellipse([x+w/2-4,y-4,x+w/2+4,y+4],fill=(20,16,14))
    hatching(im,seed,.1); save(im,n)
planksv('shack','#6d5a48',111); planksv('shack_b','#4d6a70',112); planksv('shack_r','#7d4a3a',113)
def tin(n,base,seed):
    im=paint(1024,1024,base,seed,.16,dirt=.4); a=np.asarray(im).astype(np.float32); x=np.arange(1024); a=a*(.80+.28*np.sin(x*2*np.pi/40))[None,:,None]; ru=np.clip((noise(1024,1024,130,seed+3)-.52)*5,0,1)[...,None]; a=a*(1-ru*.8)+np.array([124,62,34])*ru*.8; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for x in range(10,1024,40): d.line([x,0,x,1024],fill=(24,20,20),width=2)
    for y in(340,690): d.line([0,y,1024,y],fill=(20,16,16),width=5)
    save(im,n)
tin('tin','#7c8488',121)
# булыжник / мокрая земля
def cobble(n,base,seed,cell=74):
    r=random.Random(seed); im=paint(1024,1024,'#1c1a1c',seed,.1); d=ImageDraw.Draw(im); m=1024//cell+1; cell=1024/round(1024/cell)
    for j in range(int(1024/cell)):
        for i in range(-1,int(1024/cell)+1):
            x=i*cell+(cell/2 if j%2 else 0)+r.gauss(0,3); y=j*cell+r.gauss(0,3); k=r.uniform(.7,1.2); w=cell*.45; h=cell*.42
            p=[(x+cell/2+w*math.copysign(abs(math.cos(a))**.7,math.cos(a))+r.gauss(0,1.5),y+cell/2+h*math.copysign(abs(math.sin(a))**.7,math.sin(a))+r.gauss(0,1.5)) for a in np.linspace(0,2*math.pi,15)[:-1]]
            for ox in(0,1024 if x<0 else -1024): d.polygon([(a+ox,b) for a,b in p],fill=dk(base,k),outline=(8,7,8)); d.line([(a+ox,b-0) for a,b in p[8:13]],fill=dk(base,k*1.45),width=4)
    hatching(im,seed,.12); save(im,n)
cobble('cobble','#5a5657',131); save(paint(1024,1024,'#5c4636',132,.24,cell=120,dirt=.5,hatch=.12),'dirt')
planks('floorh','#6a4830',133,7)
# кожа, ткань
def skn(n,base,s): 
    im=paint(1024,1024,base,s,.07,grain=.04,hatch=.06,cell=220); d=Image.new('L',(1024,1024),0); q=ImageDraw.Draw(d)
    for k in(-1,1): q.ellipse([512+k*95-46,600,512+k*95+46,680],fill=70)
    im.paste((150,64,48),(0,0),d.filter(ImageFilter.GaussianBlur(20))); save(im,n)
skn('skin_d1','#8a5638',141); skn('skin_d2','#6f4229',142); skn('skin_d3','#9a6544',143)
cloth('c_hyou','#d39a34',151); cloth('c_mac','#3f6394',152,'uniform',acc='#b9c4d4'); cloth('c_doc','#1b1b22',153,'suit'); cloth('c_barbo','#4b3f3a',154,'suit'); cloth('c_q5','#7a3b4c',155,'dress')
im=paint(1024,1024,'#1b1b22',153,.12,grain=.09,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(3); cx=512   # чёрный фрак Барона: белая рубашка, чёрный галстук
d.polygon([(cx-62,0),(cx+62,0),(cx+30,360),(cx,420),(cx-30,360)],fill=(236,232,222)); d.polygon([(cx-10,10),(cx+10,10),(cx+20,300),(cx,360),(cx-20,300)],fill=(14,13,16)); d.polygon([(cx-16,0),(cx+16,0),(cx+9,34),(cx-9,34)],fill=(14,13,16))
for s in(-1,1): lap=[(cx,430),(cx+s*36,350),(cx+s*66,0),(cx+s*140,0),(cx+s*118,160),(cx+s*86,150)]; d.polygon(lap,fill=(34,33,42)); wob(d,lap+[lap[0]],(6,5,6),5,r)
wob(d,[(cx,430),(cx+6,1024)],(6,5,6),5,r); [d.ellipse([cx-24,470+k*110,cx-4,490+k*110],fill=(70,70,84)) for k in range(4)]; d.ellipse([cx-150,250,cx-120,290],fill=(190,24,30)); save(im,'c_doc')
im=paint(512,512,'#cfa85c',161,.14); d=ImageDraw.Draw(im)
for i in range(0,512,16):
    for j in range(0,512,16): d.line([(i,j),(i+16,j+16)] if (i//16+j//16)%2 else [(i+16,j),(i,j+16)],fill=(120,84,36),width=4)
save(im,'straw')
im=paint(512,512,'#e9e4d8',162,.08,hatch=.05); d=ImageDraw.Draw(im); r=random.Random(5)
for _ in range(120): x,y=r.random()*512,r.random()*512; d.line([x,y,x+r.uniform(30,120),y+r.gauss(0,5)],fill=r.choice([(206,200,186),(250,248,242),(188,182,170)]),width=r.choice([2,3,5]))
save(im,'limew')
# афиша-приказ
def paperP(w,h,s,base='#d8c9a2'): return paint(w,h,base,s,.08,hatch=.03,dirt=.35,cell=260)
def dogsil(d,cx,cy,k,c):
    P=[(-150,40),(-168,-30),(-190,-86),(-176,-92),(-150,-40),(-110,-52),(40,-56),(84,-92),(92,-150),(118,-122),(150,-120),(176,-92),(214,-78),(210,-54),(160,-44),(140,-10),(128,40),(122,150),(94,150),(92,60),(70,50),(-60,48),(-92,70),(-84,150),(-112,150),(-128,70)]
    d.polygon([(cx+x*k,cy+y*k) for x,y in P],fill=c)
def order(n,stamp=True,w=900,h=1260):
    im=paperP(w,h,171); d=ImageDraw.Draw(im); r=random.Random(1); rect(d,34,34,w-34,h-34,r,(40,26,22),7); rect(d,50,50,w-50,h-50,r,(40,26,22),3)
    ct(d,w/2,120,'RÉPUBLIQUE D’HAÏTI',OS(58),(40,26,22)); ct(d,w/2,245,'ORDRE',RO(190),(30,20,18)); d.line([90,350,w-90,350],fill=(40,26,22),width=6)
    dogsil(d,w/2-10,560,1.55,(16,13,15)); d.ellipse([w/2+190,418,w/2+206,434],fill=(216,190,120))
    ct(d,w/2,880,'CHIENS NOIRS',RO(104),(150,22,24)); ct(d,w/2,985,'À ABATTRE',RO(104),(30,20,18)); [d.line([130,1070+i*30,w-130-(i==3)*220,1070+i*30],fill=(90,74,60),width=5) for i in range(4)]
    if stamp:
        s=Image.new('L',(430,430),0); q=ImageDraw.Draw(s); q.ellipse([10,10,420,420],outline=255,width=14); q.ellipse([44,44,386,386],outline=255,width=6); ct(q,215,215,'1963',RO(120),255); s=s.rotate(-17); s=ImageChops.multiply(s,Image.fromarray((np.clip(noise(430,430,18,3)*1.8-.1,0,1)*235).astype(np.uint8))); im.paste((160,20,24),(w-450,h-470),s)
    hatching(im,2,.05); save(im,n)
order('ordre'); order('ordre0',False)
s=Image.new('RGBA',(430,430),(160,20,24,0)); q=Image.new('L',(430,430),0); e=ImageDraw.Draw(q); e.ellipse([10,10,420,420],outline=255,width=14); e.ellipse([44,44,386,386],outline=255,width=6); ct(e,215,215,'1963',RO(120),255); s.putalpha(q); s.save(T+'stampf.png')
# фреска: Барон Суббота
im=paint(1000,1400,'#2b1f4a',181,.22,dirt=.5); d=ImageDraw.Draw(im); r=random.Random(4)
for i in range(26): a=i/26*2*math.pi; d.polygon([(500,620),(500+1200*math.cos(a),620+1200*math.sin(a)),(500+1200*math.cos(a+.12),620+1200*math.sin(a+.12))],fill=(92,32,84) if i%2 else (56,28,80))
BL=(14,11,16)
d.polygon([(120,1400),(170,1130),(400,1040),(600,1040),(830,1130),(880,1400)],fill=BL); d.polygon([(420,1040),(580,1040),(540,1300),(500,1360),(460,1300)],fill=(232,226,210)); d.polygon([(486,1060),(514,1060),(526,1260),(500,1310),(474,1260)],fill=BL)
sk=[(300,560),(310,430),(380,350),(500,330),(620,350),(690,430),(700,560),(676,690),(640,740),(628,870),(560,930),(440,930),(372,870),(360,740),(324,690)]; d.polygon(sk,fill=(236,229,208)); wob(d,sk+[sk[0]],BL,14,r)
for s in(-1,1): d.ellipse([500+s*104-84,520,500+s*104+84,680],fill=BL); d.ellipse([500+s*104-22,584,500+s*104+22,628],fill=(232,44,36)); d.arc([500+s*104-98,506,500+s*104+98,694],0,360,fill=(20,16,18),width=10)
d.line([402,600,340,590],fill=BL,width=12); d.line([660,590,598,600],fill=BL,width=12); d.polygon([(500,690),(470,762),(530,762)],fill=BL); d.rectangle([392,806,608,884],fill=BL)
for i in range(8): d.rectangle([398+i*26,812,420+i*26,844],fill=(236,229,208)); d.rectangle([398+i*26,850,420+i*26,880],fill=(236,229,208))
d.ellipse([190,330,810,450],fill=BL); d.polygon([(318,390),(330,60),(500,40),(670,60),(682,390)],fill=BL); d.polygon([(322,330),(326,268),(674,268),(678,330)],fill=(180,30,34)); hatching(im,5,.22); 
nn=np.clip((noise(1000,1400,120,9)-.60)*6,0,1); a=np.asarray(im).astype(np.float32); a=a*(1-nn[...,None])+np.array([150,132,108])*nn[...,None]; save(Image.fromarray(a.astype(np.uint8)),'baron')
# дворец
im=paint(2048,640,'#e6e2d6',191,.07,dirt=.25); d=ImageDraw.Draw(im); em=Image.new('RGB',(2048,640),0); e=ImageDraw.Draw(em); r=random.Random(2)
for f,(y0,y1) in enumerate(((70,270),(370,600))):
    for i in range(16):
        x=64+i*128; L=(i*7+f*3)%5==0; d.rounded_rectangle([x-30,y0,x+30,y1],30,fill=(255,196,110) if L else (40,48,62),outline=(24,22,26),width=6); 
        if L: e.rounded_rectangle([x-30,y0,x+30,y1],30,fill=(255,180,90))
        d.line([x,y0,x,y1],fill=(220,214,200),width=5); d.rectangle([x+48,y0-30,x+80,y1+20],fill=(244,241,232)); rect(d,x+48,y0-30,x+80,y1+20,r,(60,56,58),3)
for y in(20,310,625): d.rectangle([0,y-12,2048,y+12],fill=(250,247,240)); wob(d,[(0,y+12),(2048,y+12)],(40,36,40),4,r)
hatching(im,3,.06); save(im,'palais'); save(em,'palais_e')
# следы: лапа и босая ступня
def rgba(n,w,h,f,c=(238,233,220)):
    m=Image.new('L',(w,h),0); f(ImageDraw.Draw(m)); m=m.filter(ImageFilter.GaussianBlur(2)); m=ImageChops.multiply(m,Image.fromarray((np.clip(noise(w,h,26,7)*1.9-.12,.15,1)*255).astype(np.uint8))); o=Image.new('RGBA',(w,h),c+(0,)); o.putalpha(m); o.save(T+n+'.png')
def pawf(d):
    d.ellipse([78,120,182,216],fill=250); d.ellipse([62,150,120,214],fill=250); d.ellipse([140,150,198,214],fill=250)
    for x,y in((52,84),(98,42),(162,42),(208,84)): d.ellipse([x-24,y-32,x+24,y+32],fill=250)
def footf(d):
    d.ellipse([66,330,176,470],fill=250); d.polygon([(74,390),(84,250),(60,150),(200,130),(190,250),(172,390)],fill=250); d.ellipse([48,90,212,230],fill=250)
    for x,y,q in((74,62,27),(118,40,20),(152,42,18),(182,54,16),(206,76,14)): d.ellipse([x-q,y-q*1.3,x+q,y+q*1.3],fill=250)
rgba('pawp',256,256,pawf); rgba('footp',256,512,footf)
def splf(d):
    r=random.Random(3); d.ellipse([170,170,342,342],fill=250)
    for i in range(34): a=r.random()*6.28; q=r.uniform(60,230); z=r.uniform(5,26)*(1.2-q/260); d.ellipse([256+q*math.cos(a)-z,256+q*math.sin(a)-z,256+q*math.cos(a)+z,256+q*math.sin(a)+z],fill=250); 
rgba('splat',512,512,splf)
# таблички рулетки
for k,t in dict(do='ДЮВАЛЬЕ',ce='ЧАУШЕСКУ').items():
    im=paint(900,190,'#17131a',60,.12,hatch=.05); d=ImageDraw.Draw(im); d.rectangle([8,8,892,182],outline=(196,24,30),width=12); ct(d,450,95,t,RO(118 if k=='do' else 112),(255,60,52) if k=='do' else (245,240,232)); n='pl_'+k+('' if k=='do' else 'w'); save(im,n)
# пламя-пятно, луч
s=256; y,x=np.mgrid[0:512,0:s]; v=1-y/511; w=(1-v)*.98+.02; a=np.clip(1-np.abs((x-s/2)/(s/2))/w,0,1)**.8*np.clip(v*1.0,0,1)**1.5; o=np.zeros((512,s,4),np.uint8); o[...,:3]=(255,232,190); o[...,3]=(a*255).astype(np.uint8); Image.fromarray(o).save(T+'beam.png')
save(paint(512,512,'#1b1b22',154,.12,grain=.09,hatch=.12),'c_docs')
# окно кухни: тропическая ночь, пальмы, дождь по стеклу
im=paint(800,900,'#1c2c55',201,.12); d=ImageDraw.Draw(im); r=random.Random(8); d.ellipse([500,120,620,240],fill=(214,224,250)); d.polygon([(0,900),(0,640),(130,610),(260,660),(420,600),(560,650),(800,610),(800,900)],fill=(12,16,28))
for x,y,k in((190,330,1.0),(620,430,.8)):
    d.line([(x+30*k,760),(x+12*k,560),(x,y)],fill=(9,11,18),width=int(22*k))
    for i in range(9): a=-2.9+i*.36; L=190*k; P=[(x+L*u*math.cos(a),y+L*u*math.sin(a)*.8+150*k*u*u) for u in np.linspace(0,1,8)]; d.line(P,fill=(9,11,18),width=int(20*k)); [d.line([p,(p[0]+6,p[1]+40*k)],fill=(9,11,18),width=5) for p in P[2:]]
for i in range(3): x=60+i*270; d.rectangle([x,690,x+130,800],fill=(16,18,28)); d.polygon([(x-20,690),(x+150,690),(x+65,640)],fill=(10,12,20)); d.rectangle([x+45,720,x+75,755],fill=(255,186,90))
for i in range(90): x,y=r.random()*800,r.random()*900; L=r.uniform(20,90); d.line([x,y,x-L*.12,y+L],fill=(120,144,200),width=2)
save(im,'win_haiti')
print('ok')
