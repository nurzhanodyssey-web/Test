# Рисованные текстуры серии «Тамерлан»: изразцы, ребристый купол, порталы, нефритовая плита, книга, халаты, дверь
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.dirname(os.path.abspath(__file__))+'/../murad/mktex_m.py').read(); exec(src[:src.index("vest('c_me'")])   # помощники: vest, caftan, sleeve, folds, dk, INK
exec(src[src.index('def plate('):src.index("plate('pl_mu'")]); exec(src[src.index('def skn('):src.index("skn('skin_m1'")]); exec(src[src.index('def cloth_('):src.index("cloth_('turb',")])
NAVY,TURQ,WHT,GLD,SND='#17346e','#1f9aa6','#ece6d2','#d9a63c','#c9a26a'
def star(d,x,y,R,n,k,c,rot=0,out=None,w=4,r=None):
    P=[(x+(R if i%2==0 else R*k)*math.cos(rot+pi_*i/n),y+(R if i%2==0 else R*k)*math.sin(rot+pi_*i/n)) for i in range(2*n)]; d.polygon(P,fill=col(c)); out and d.line(P+[P[0]],fill=col(out),width=w)
pi_=math.pi
def script(d,x0,y,x1,h,c,r,w=9):   # узор «под вязь»: петли, хвосты и точки, не настоящие буквы
    x=x0
    while x<x1-20:
        k=r.random(); L=r.uniform(.5,1.4)*h; y0=y+h*.25
        if k<.4: P=[(x+L*u,y0+h*.28*math.sin(u*pi_*1.0)+h*.10*math.sin(u*9)) for u in np.linspace(0,1,14)]
        elif k<.7: P=[(x,y0),(x+L*.10,y-h*.55),(x+L*.16,y0+h*.05),(x+L*.6,y0+h*.02)]
        else: P=[(x+L*.3+L*.28*math.cos(a),y0-h*.12+h*.26*math.sin(a)) for a in np.linspace(.3,6.0,14)]+[(x+L*.8,y0+h*.1)]
        P=[(a,b) for a,b in P if a<x1]
        if len(P)>1: d.line(P,fill=c,width=w,joint='curve')
        if r.random()<.6: q=w*.8; a,b=x+L*r.uniform(.2,.7),y+r.choice([-h*.42,h*.62]); d.polygon([(a,b-q),(a+q,b),(a,b+q),(a-q,b)],fill=c)
        x+=L*r.uniform(.72,.95)
def gir(n,bg,c1,c2,c3,seed,k=4,w=1024,line='#0d1628'):   # гирих: восьмиконечные звёзды и кресты
    im=paint(w,w,bg,seed,.10,hatch=.08); d=ImageDraw.Draw(im); s=w/k; r=random.Random(seed)
    for j in range(k+1):
        for i in range(k+1):
            x,y=i*s,j*s; star(d,x,y,s*.50,8,.76,c1,pi_/8,line,6); star(d,x,y,s*.30,8,.60,c2,0,line,5); d.ellipse([x-s*.08,y-s*.08,x+s*.08,y+s*.08],fill=col(c3),outline=col(line),width=4)
            X,Y=x+s/2,y+s/2; star(d,X,Y,s*.30,4,.45,c3,0,line,5); star(d,X,Y,s*.15,4,.5,c1,pi_/4,line,4)
            for a in range(4): q=pi_/4+a*pi_/2; px,py=x+s*.5*math.cos(q),y+s*.5*math.sin(q); d.ellipse([px-9,py-9,px+9,py+9],fill=col(c2))
    hatching(im,seed,.10); a=np.asarray(im).astype(np.float32); st=noise(w,w,64,seed+3); a*=(.86+.28*st)[...,None]; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); save(im,n); return im
gir('girih',NAVY,TURQ,WHT,GLD,701); gir('girihd','#101c3a','#1d3f7a',GLD,'#8a2a20',702,3); gir('girihw','#d8ceb4',TURQ,NAVY,'#c87a3a',703,4)
# ребро купола: u — одно ребро, v — снизу вверх; ромбы бирюза/синий/белый
im=paint(512,1024,'#2296a4',711,.14,hatch=.08); d=ImageDraw.Draw(im); r=random.Random(1)
for j in range(12):
    for i in range(3):
        x,y=(i+.5*(j%2))*256,j*86+43
        for z,c in((62,NAVY),(44,'#46c0c6'),(24,WHT if (i+j)%3 else GLD)): d.polygon([(x-z*1.3,y),(x,y-z*.70),(x+z*1.3,y),(x,y+z*.70)],fill=col(c))
for y in range(0,1024,43): d.line([(0,y),(512,y)],fill=(14,70,84),width=2)
a=np.asarray(im).astype(np.float32)*(.80+.34*noise(512,1024,40,5))[...,None]; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); hatching(im,712,.09); save(im,'ribd')
# барабан: крупный «куфи»-лабиринт
im=paint(2048,512,SND,721,.16,hatch=.10,dirt=.25); d=ImageDraw.Draw(im); r=random.Random(4)
for y in range(0,512,22): d.line([(0,y),(2048,y)],fill=dk(SND,.74),width=2)
for q in range(16):
    x=q*128; c=col(NAVY if q%2 else '#15808e'); H=[(0,0,0,300),(0,0,70,0),(70,0,70,190),(0,300,100,300),(35,60,35,230),(100,120,100,300)] if q%3==0 else [(0,300,100,300),(0,60,0,300),(50,0,50,240),(50,0,100,0),(100,0,100,180)] if q%3==1 else [(0,0,100,0),(0,0,0,120),(0,120,60,120),(60,60,60,300),(100,0,100,300),(0,180,0,300)]
    for a_,b_,c_,e_ in H: d.line([(x+14+a_,100+b_),(x+14+c_,100+e_)],fill=col(WHT),width=30); 
    for a_,b_,c_,e_ in H: d.line([(x+14+a_,100+b_),(x+14+c_,100+e_)],fill=c,width=21)
for y0,y1 in((14,60),(440,494)): d.rectangle([0,y0,2048,y1],fill=col(NAVY),outline=INK,width=5); [star(d,i*52+26,(y0+y1)/2,19,4,.45,GLD if i%2 else '#46c0c6') for i in range(40)]
save(im,'kufic')
# кирпич Самарканда
im=paint(1024,1024,'#c49a63',731,.20,dirt=.35,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(5)
for j in range(24):
    y=j*42.7; d.line([(0,y),(1024,y)],fill=dk('#c49a63',.48),width=5)
    for i in range(9):
        x=i*128+(64 if j%2 else 0); d.line([(x,y),(x,y+42)],fill=dk('#c49a63',.48),width=5)
        if r.random()<.16: d.rectangle([x+5,y+5,x+122,y+38],fill=dk('#c49a63',r.choice([.68,.80,1.12])))
        if r.random()<.035: d.rectangle([x+5,y+5,x+122,y+38],fill=col('#2a8f9a'))
save(im,'brickt')
# порталы-фасады: рамка из изразцов, стрельчатая арка, тёмная/светящаяся глубина
def arch(x0,x1,yb,yt,n=18):   # стрельчатая
    cx=(x0+x1)/2; w=(x1-x0)/2; L=[]
    for i in range(n+1): u=i/n; L.append((x0+w*u,yb-(yb-yt)*(math.sin(u*pi_/2)**.80)))
    return L+[(2*cx-x,y) for x,y in L[::-1][1:]]
def port(n,seed,bandc,lit,base='#c49a63',fill=NAVY):
    w,h=1024,1536; im=paint(w,h,base,seed,.14,hatch=.10,dirt=.3); d=ImageDraw.Draw(im); e=Image.new('RGB',(w,h),0); q=ImageDraw.Draw(e); r=random.Random(seed)
    for y in range(0,h,30): d.line([(0,y),(w,y)],fill=dk(base,.7),width=2)
    tile=Image.open(T+('girih' if seed%2 else 'girihw')+'.png').resize((420,420))
    m=Image.new('L',(w,h),0); md=ImageDraw.Draw(m); md.rectangle([40,40,w-40,h],fill=255); md.rectangle([200,220,w-200,h],fill=0); L=Image.new('RGB',(w,h)); [L.paste(tile,(x,y)) for x in range(0,w,420) for y in range(0,h,420)]; im.paste(L,(0,0),m); d=ImageDraw.Draw(im)
    d.rectangle([110,112,w-110,196],fill=col(NAVY),outline=INK,width=6); script(d,128,150,w-128,50,col(WHT),r,8)
    for s0,s1 in((104,190),(w-190,w-104)): d.rectangle([s0,196,s1,h],fill=col(bandc),outline=INK,width=6); [star(d,(s0+s1)/2,250+k*92,36,8,.62,GLD if k%2 else WHT,0,'#0d1628',3) for k in range(15)]
    d.rectangle([214,226,w-214,h],fill=col(fill)); [star(d,250+(i+.5*(j%2))*88,262+j*70,30,8,.58,'#46c0c6' if (i+j)%3 else GLD) for i in range(7) for j in range(6)]
    A=arch(262,w-262,h*.52,h*.24); P=A+[(w-262,h),(262,h)]; d.polygon(P,fill=(16,14,24)); wob(d,A,col(GLD),22,r); wob(d,[(262,h*.52),(262,h)],col(GLD),20,r); wob(d,[(w-262,h*.52),(w-262,h)],col(GLD),20,r)
    B=arch(300,w-300,h*.56,h*.31); d.polygon(B+[(w-300,h),(300,h)],fill=(28,24,40)); 
    for j in range(5):   # сталактиты в нише
        for i in range(9-j): x=326+i*46+j*23; y=h*.33+j*38+90*abs(i-(8-j)/2)/5; d.pieslice([x-22,y-20,x+22,y+30],180,360,fill=dk('#46c0c6',.35+.08*j),outline=INK,width=3)
    X0,X1=392,w-392; d.rectangle([X0,h*.66,X1,h],fill=(255,190,100) if lit else (58,34,22)); C=arch(X0,X1,h*.66+2,h*.59); d.polygon(C,fill=(255,190,100) if lit else (58,34,22)); lit and (q.rectangle([X0,h*.66,X1,h],fill=(255,150,58)),q.polygon(C,fill=(255,150,58)))
    if not lit: [d.line([(X0+k*(X1-X0)/4,h*.62),(X0+k*(X1-X0)/4,h)],fill=(26,14,10),width=6) for k in range(1,4)]
    wob(d,C,INK,8,r); wob(d,[(X0,h*.66),(X0,h)],INK,8,r); wob(d,[(X1,h*.66),(X1,h)],INK,8,r)
    rect(d,40,40,w-40,h+20,r,INK,8); rect(d,200,214,w-200,h+20,r,INK,7)
    for _ in range(26): x,y=r.random()*w,r.random()*h; a_=r.uniform(8,34); d.polygon([(x+a_*r.uniform(.6,1)*math.cos(t),y+a_*r.uniform(.6,1)*math.sin(t)) for t in np.linspace(0,5.6,7)],fill=dk(base,r.uniform(.7,.95)))   # выпавшие изразцы
    save(im,n); save(e,n+'_e')
port('port0',741,'#15808e',False); port('port1',742,NAVY,True,fill='#15607e'); port('port2',743,'#15808e',False,fill='#0f5a66'); port('port3',744,NAVY,False)
# нефритовая плита: 512 x 2048
im=paint(512,2048,'#1c352c',751,.30,cell=260,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(7); C_=(132,170,140)
for _ in range(16): x,y=r.random()*512,r.random()*2048; p=[(x,y)]; [p.append((p[-1][0]+r.gauss(0,40),p[-1][1]+r.uniform(20,80))) for _ in range(7)]; d.line(p,fill=dk('#1c352c',r.choice([1.7,.5])),width=3)
for q,w_ in((18,8),(92,6)): d.rectangle([q,q,512-q,2048-q],outline=C_,width=w_)
for y in range(120,1940,92): d.polygon([(55,y-30),(76,y),(55,y+30),(34,y)],outline=C_,width=4); d.polygon([(457,y-30),(478,y),(457,y+30),(436,y)],outline=C_,width=4)
[script(d,118,y,398,60,C_,r,8) for y in range(210,1900,132)]
p=[(0,1240),(90,1216),(170,1262),(270,1228),(360,1270),(440,1238),(512,1256)]; d.line(p,fill=(6,12,10),width=12); d.line([(x,y-8) for x,y in p],fill=(120,150,130),width=3)
save(im,'jade'); im.crop((0,0,512,512)).save(T+'jadec.png'); sd=paint(1024,256,'#1c352c',752,.28,hatch=.1); d=ImageDraw.Draw(sd); script(d,20,120,1010,110,C_,r,10); d.rectangle([4,18,1020,238],outline=C_,width=5); save(sd,'jades')
# оникс-панель, мрамор
im=paint(1024,1024,'#8a9a86',761,.22,cell=220,hatch=.08); d=ImageDraw.Draw(im); r=random.Random(8)
for _ in range(26): x,y=r.random()*1024,r.random()*1024; p=[(x,y)]; [p.append((p[-1][0]+r.uniform(20,80),p[-1][1]+r.gauss(0,30))) for _ in range(6)]; d.line(p,fill=dk('#8a9a86',r.choice([.6,1.3])),width=r.choice([3,5]))
R_=128
for j in range(7):
    for i in range(6): x=i*R_*1.732+(R_*.866 if j%2 else 0); y=j*R_*1.5; P=[(x+R_*math.sin(a),y+R_*math.cos(a)) for a in np.linspace(0,2*pi_,7)]; d.line(P,fill=col(GLD),width=10); d.line(P,fill=(40,34,20),width=3)
save(im,'onyx')
im=paint(1024,1024,'#d9d2c0',762,.12,cell=260,hatch=.07,dirt=.2); d=ImageDraw.Draw(im); r=random.Random(9)
for _ in range(20): x,y=r.random()*1024,r.random()*1024; p=[(x,y)]; [p.append((p[-1][0]+r.gauss(20,40),p[-1][1]+r.uniform(10,70))) for _ in range(8)]; d.line(p,fill=(140,136,128),width=r.choice([2,3]))
for i in range(5): d.line([(i*256,0),(i*256,1024)],fill=(70,62,54),width=7); d.line([(0,i*256),(1024,i*256)],fill=(70,62,54),width=7)
save(im,'marb')
# одежда
caftan('c_tim','#1b2f63','#d9a83a',771,'#e2bd62','tulip','#d9a83a','#3a2a20'); sleeve('c_tims','#1b2f63',772,'#d9a83a')
caftan('c_u3','#2b3140','#4a4238',773,'#8a7a50','tulip','#5d5a48'); sleeve('c_u3s','#2b3140',774,'#5d5a48')
def ikat(n,cs,seed,sash):
    im=paint(1024,1024,cs[0],seed,.10,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(seed); cx=512
    for i in range(14):
        x=i*76+8; c=col(cs[1+i%(len(cs)-1)]); L=[(x+r.uniform(-7,3),y) for y in range(0,1040,22)]; R=[(x+38+r.uniform(-3,7),y) for y in range(1034,-10,-22)]; d.polygon(L+R,fill=c)
        for y in range(40+60*(i%2),1024,150): d.polygon([(x+19,y-34),(x+36,y),(x+19,y+34),(x+2,y)],fill=col(cs[0]))
    folds(d,cs[0],r,1024,1024,.5,14); d.polygon([(cx-60,0),(cx+60,0),(cx+4,430),(cx-4,430)],fill=(232,226,210)); wob(d,[(cx-60,0),(cx-4,430),(cx+4,1024)],INK,7,r); wob(d,[(cx+60,0),(cx+4,430)],INK,7,r); d.rectangle([0,410,1024,500],fill=col(sash)); [wob(d,[(0,y),(1024,y+5)],INK if y in(410,500) else dk(sash,.6),5 if y in(410,500) else 3,r) for y in(410,434,466,500)]; d.polygon([(cx-20,440),(cx+120,430),(cx+60,620)],fill=dk(sash,1.15)); wob(d,[(cx-20,440),(cx+60,620),(cx+120,430)],INK,5,r)
    save(im,n); im.crop((512,0,1024,512)).save(T+n+'s.png')
ikat('c_u1',('#e9dfc8','#2f6f8f','#8a2a3a'),775,'#c08a34'); ikat('c_u2',('#7a2f4a','#e0b04a','#2f7a5a'),776,'#e2dcc8'); ikat('c_wk',('#6a6250','#3f4a50','#8a7a58'),777,'#7a3428')
# ты: белая рубаха, подтяжки, коричневые брюки
im=paint(1024,1024,'#e4dcc8',781,.10,hatch=.09); d=ImageDraw.Draw(im); r=random.Random(11); cx=512; d.rectangle([0,560,1024,1024],fill=col('#5b4634')); folds(d,'#5b4634',r,1024,1024,.58,18); d.polygon([(cx-52,0),(cx+52,0),(cx,150)],fill=(206,154,120)); wob(d,[(cx-52,0),(cx,150),(cx+52,0)],INK,6,r); wob(d,[(cx,150),(cx+2,560)],INK,5,r); [d.ellipse([cx-8,y-8,cx+8,y+8],fill=(250,246,236),outline=INK,width=3) for y in range(200,560,86)]
for s in(-1,1): d.polygon([(cx+s*120,0),(cx+s*158,0),(cx+s*176,560),(cx+s*138,560)],fill=col('#8a3a24')); wob(d,[(cx+s*120,0),(cx+s*138,560)],INK,5,r); wob(d,[(cx+s*158,0),(cx+s*176,560)],INK,5,r); d.rectangle([cx+s*157-22,470,cx+s*157+22,500],fill=col(GLD),outline=INK,width=4)
d.rectangle([0,548,1024,600],fill=(38,24,16)); d.rectangle([cx-34,542,cx+34,606],outline=col(GLD),width=9); [wob(d,[(x,180+20*(i%3)),(x+r.gauss(0,20),520)],dk('#e4dcc8',.78),4,r) for i,x in enumerate((60,190,300,420,640,760,860,980))]; save(im,'c_op'); sleeve('c_ops','#e4dcc8',782)
cloth('c_sci','#a8946a',783,'uniform',acc='#4a3a24'); cloth('c_sci2','#4a4f58',784,'suit'); cloth('c_sci3','#6e7a68',785,'suit'); sleeve('c_scis','#a8946a',786); sleeve('c_sci2s','#4a4f58',787); sleeve('c_sci3s','#6e7a68',788)
skn('skin_t1','#c08c62',791); skn('skin_t2','#cfa07a',792)
# тюбетейка: чёрная с белым перцем
im=paint(1024,512,'#15131a',793,.10,hatch=.05); d=ImageDraw.Draw(im); [d.arc([i*256+30,150,i*256+226,420],190,350,fill=col(WHT),width=16) for i in range(4)]; [d.ellipse([i*256+100,170,i*256+156,330],outline=col(WHT),width=12) for i in range(4)]; [d.rectangle([i*64+18,40,i*64+46,70],fill=col(WHT)) for i in range(16)]; [d.arc([i*128,60,i*128+128,150],180,360,fill=col(WHT),width=7) for i in range(8)]; save(im,'tubet')
cloth_('turb_k','#3d4254',794,.6)
# курпача: полосатый икат
im=paint(1024,1024,'#a02a3a',801,.10,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(12)
for i,c in enumerate(['#e0b04a','#22506e','#e9dfc8','#2f7a5a']*4): x=i*64; L=[(x+r.uniform(-5,5),y) for y in range(0,1040,20)]; d.polygon(L+[(x+34+r.uniform(-5,5),y) for y in range(1034,-10,-20)],fill=col(c))
save(im,'kurp')
# книга: страницы (1024x1400) и переплёт
def pg(n,seed,mini):
    im=paint(1024,1400,'#e2cf9c',seed,.12,hatch=.07,dirt=.4,cell=260); d=ImageDraw.Draw(im); r=random.Random(seed); d.rectangle([90,90,934,1310],outline=col('#a8322a'),width=10); d.rectangle([112,112,912,1288],outline=col(GLD),width=14); d.rectangle([136,136,888,1264],outline=col(NAVY),width=6); y0=220
    if mini:   # миниатюра: гроб-ящик, из него чёрный дым с копьями
        d.rectangle([170,190,854,760],fill=col('#e8b45a'),outline=INK,width=8); d.polygon([(170,620),(854,600),(854,760),(170,760)],fill=col('#7a8a4a')); d.polygon([(330,680),(700,680),(660,590),(370,590)],fill=col('#5a3a24')); wob(d,[(330,680),(700,680),(660,590),(370,590),(330,680)],INK,8,r)
        for i in range(26): a=i/25; x=512+180*math.sin(a*7)*(.3+a)+r.gauss(0,20); y=590-360*a; q=40+46*a; d.ellipse([x-q,y-q*.8,x+q,y+q*.8],fill=dk('#2a2028',1+.3*(i%2)))
        for i in range(11): x=300+i*42; y=250+30*math.sin(i*2); d.line([(x,y+150),(x+16,y)],fill=(20,14,14),width=9); d.polygon([(x+6,y+4),(x+18,y-34),(x+28,y+6)],fill=col('#c8ccd0'),outline=INK)
        [d.ellipse([410+i*110-12,330-12,410+i*110+12,330+12],fill=(240,60,30)) for i in range(3)]; y0=850
    [script(d,176,y,850,56,(44,26,22) if k%5 else (168,40,32),r,8) for k,y in enumerate(range(y0,1240,84))]; 
    for _ in range(9): x,y=r.random()*1024,r.random()*1400; q=r.uniform(14,60); d.ellipse([x-q,y-q,x+q,y+q],outline=dk('#e2cf9c',.8),width=5)
    save(im,n)
pg('bk0',811,True); pg('bk1',812,False)
im=paint(1024,1400,'#5a2418',813,.2,hatch=.14); d=ImageDraw.Draw(im); [d.rectangle([q,q,1024-q,1400-q],outline=col(GLD),width=w_) for q,w_ in((50,12),(90,5))]; star(d,512,700,250,8,.72,'#8a3a22',0,GLD,12); star(d,512,700,150,8,.6,GLD,0.2,'#2a100a',8); save(im,'bkc')
# резная дверь
im=paint(1024,2048,'#6a4226',821,.18,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(14)
for y in range(0,2048,20): d.line([(0,y),(1024,y+r.gauss(0,4))],fill=dk('#6a4226',r.uniform(.8,1.1)),width=2)
for j in range(3): y=90+j*650; rect(d,90,y,934,y+570,r,dk('#6a4226',.35),18); star(d,512,y+285,230,8,.74,'#7a5030',0,'#22120a',10); star(d,512,y+285,150,8,.62,'#4a2c18',0,'#22120a',8); star(d,512,y+285,70,8,.6,'#9a6a40',0,'#22120a',6); [star(d,x,yy,60,4,.5,'#4a2c18',0,'#22120a',6) for x in(190,834) for yy in(y+100,y+470)]
save(im,'dcarv')
# кость, трава двора
im=paint(1024,1024,'#d9c79c',831,.18,dirt=.45,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(15); [d.line([(x:=r.random()*1024,y:=r.random()*1024),(x+r.gauss(0,50),y+r.gauss(0,50))],fill=(120,96,64),width=3) for _ in range(40)]; save(im,'bone')
im=paint(1024,1024,'#4f7a3a',832,.34,cell=70,hatch=.2); d=ImageDraw.Draw(im); r=random.Random(16)
for _ in range(900): x,y=r.random()*1024,r.random()*1024; q=r.uniform(8,20); d.ellipse([x-q,y-q*.6,x+q,y+q*.6],fill=dk(r.choice(['#4f7a3a','#6f9a48','#37602c','#8aa850']),r.uniform(.7,1.15)))
save(im,'leafc')
im=paint(1024,1024,'#c8a878',833,.18,cell=200,dirt=.3,hatch=.08); d=ImageDraw.Draw(im); r=random.Random(17); [d.ellipse([(x:=r.random()*1024)-(q:=r.uniform(2,7)),(y:=r.random()*1024)-q*.7,x+q,y+q*.7],fill=dk('#c8a878',r.choice([.6,.75,1.15]))) for _ in range(260)]; save(im,'dusty')
# плёнка: перфорация (альфа), кадры зальём отдельно
im=Image.new('RGB',(2048,512),(24,14,10)); d=ImageDraw.Draw(im)
for i in range(32): [d.rounded_rectangle([i*64+18,y,i*64+48,y+38],8,fill=(196,70,40)) for y in(22,452)]
for i in range(8): d.rectangle([i*256+12,84,i*256+244,428],fill=(150,60,40)); d.rectangle([i*256+12,330,i*256+244,428],fill=(90,34,26)); [(d.ellipse([i*256+x-22,190,i*256+x+22,240],fill=(230,130,90)),d.polygon([(i*256+x-38,350),(i*256+x-24,236),(i*256+x+24,236),(i*256+x+38,350)],fill=(210,110,80))) for x in(70,190)]
save(im,'filmst')
# башня голов: ряды черепов-«кирпичей»
im=paint(1024,1024,'#2a1d1a',841,.2,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(18)
for j in range(9):
    for i in range(-1,9):
        x=i*128+(64 if j%2 else 0)+64+r.uniform(-6,6); y=j*114+56+r.uniform(-5,5); q=r.uniform(.92,1.08); c=dk('#cdb98c',r.uniform(.72,1.08)); d.ellipse([x-58*q,y-60,x+58*q,y+40],fill=c,outline=INK,width=6); d.rounded_rectangle([x-32,y+20,x+32,y+58],12,fill=c,outline=INK,width=5); [d.ellipse([x+s*24-17,y-14,x+s*24+17,y+20],fill=(14,8,8)) for s in(-1,1)]; d.polygon([(x-7,y+30),(x,y+16),(x+7,y+30)],fill=(14,8,8)); [d.line([(x+k*13,y+38),(x+k*13,y+56)],fill=INK,width=4) for k in(-1,0,1)]
save(im,'heads')
plate('pl_ti','ТАМЕРЛАН')
print('текстуры Самарканда готовы')
