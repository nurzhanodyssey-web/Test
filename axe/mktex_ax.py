# Рисованные текстуры серии «Дровосек»: таблички, обои, газета, письмо, пластинка, плакат, окна, одежда 1919 года
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
import tex; from tex import *; T=tex.T=H_+'/tex/'
def save(im,n): im.save(T+n+'.png'); return im
tex.save=save
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s)
PF=lambda s,w=800: font('Playfair.ttf',s,w)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10)
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
_m=open(H_+'/../murad/mktex_m.py').read(); exec(_m[_m.index('def folds('):_m.index('def vest(')]); exec(_m[_m.index('def plate('):_m.index("plate('pl_mu'")])
for n,t in(('jr','ПОТРОШИТЕЛЬ'),('zo','ЗОДИАК'),('ho','ДОКТОР ХОЛМС'),('la','ЛАНДРЮ'),('ax','ДРОВОСЕК'),('q','? ? ?')): plate('pl_'+n,t)
r=random.Random(5)
# обои: бордовый дамаск
im=paint(1024,1024,'#64323a',3001,.13,dirt=.35,hatch=.08); d=ImageDraw.Draw(im); c=dk('#64323a',1.30); c2=dk('#64323a',.72)
for j in range(5):
    for i in range(5):
        x=i*256+(128 if j%2 else 0); y=j*256
        for s in(-1,1): d.polygon([(x,y-86),(x+s*30,y-40),(x+s*52,y),(x+s*26,y+34),(x,y+70),(x+s*10,y)],fill=c); d.arc([x+s*58-34,y-46,x+s*58+34,y+30],0 if s>0 else 180,180 if s>0 else 360,fill=c,width=8)
        d.ellipse([x-12,y-14,x+12,y+14],fill=c2); d.ellipse([x-8,y+88,x+8,y+104],fill=c)
hatching(im,7,.08); save(im,'wall_ax')
im=paint(1024,1024,'#5f7466',3002,.14,dirt=.45,hatch=.09); d=ImageDraw.Draw(im)
for i in range(16): d.line([(i*64,0),(i*64,1024)],fill=dk('#5f7466',.62),width=5); d.line([(i*64+6,0),(i*64+6,1024)],fill=dk('#5f7466',1.18),width=3)
save(im,'wall_kt')
# рубашка с подтяжками и бабочкой
def shirt(n,base,sus,tie,seed):
    im=paint(1024,1024,base,seed,.07,grain=.05,hatch=.08); d=ImageDraw.Draw(im); q=random.Random(seed); folds(d,base,q,1024,1024,.5,14); cx=512; d.line([(cx,60),(cx,700)],fill=dk(base,.55),width=5); [d.ellipse([cx-9,y-9,cx+9,y+9],fill=dk(base,.4)) for y in(190,310,430,550)]
    for s in(-1,1): P=[(cx+s*120,0),(cx+s*164,0),(cx+s*150,720),(cx+s*108,720)]; d.polygon(P,fill=col(sus)); wob(d,P+[P[0]],INK,6,q); d.ellipse([cx+s*130-20,560,cx+s*130+20,600],fill=(214,170,70),outline=INK,width=4)
    d.polygon([(cx-70,0),(cx,46),(cx+70,0)],fill=dk(base,1.05))
    if tie: P=[(cx-78,14),(cx-8,46),(cx+78,14),(cx+78,92),(cx+8,60),(cx-78,92)]; d.polygon(P,fill=col(tie)); wob(d,P+[P[0]],INK,6,q)
    d.rectangle([0,720,1024,1024],fill=col('#4a3a2c')); wob(d,[(0,720),(1024,720)],INK,6,q); d.rectangle([0,720,1024,770],fill=col('#2a1c14')); d.rectangle([cx-34,722,cx+34,768],outline=(214,170,70),width=9); save(im,n)
    s=paint(512,512,base,seed+1,.07,hatch=.08); d=ImageDraw.Draw(s); [wob(d,[(q.uniform(0,480),q.uniform(0,400)),(q.uniform(0,480),q.uniform(60,470))],dk(base,.7),3,q) for _ in range(9)]; d.rectangle([0,440,512,512],fill=dk(base,.9)); wob(d,[(0,440),(512,440)],INK,6,q); save(s,n+'s')
shirt('c_me9','#e6dcc4','#8a2c26',None,3011); shirt('c_jz1','#f0e8d8','#1f3a5c','#b8231f',3012); shirt('c_jz2','#d9b65a','#3a2418','#1f4a3c',3013)
def coat(n,base,seed,lap=.7,btn=(170,140,80)):
    im=paint(1024,1024,base,seed,.10,grain=.05,hatch=.10); d=ImageDraw.Draw(im); q=random.Random(seed); folds(d,base,q,1024,1024,.5,16); cx=512
    for s in(-1,1): P=[(cx+s*20,0),(cx+s*170,0),(cx+s*190,150),(cx+s*120,190),(cx+s*4,470)]; d.polygon(P,fill=dk(base,1.35)); wob(d,P+[P[0]],INK,6,q)
    d.line([(cx,470),(cx,1024)],fill=INK,width=6); [d.ellipse([cx+s*70-15,y-15,cx+s*70+15,y+15],fill=btn,outline=INK,width=4) for s in(-1,1) for y in(520,640,760)]; save(im,n); save(paint(512,512,base,seed+1,.1,hatch=.1),n+'s')
coat('c_ax','#1b1a20',3021); coat('c_cop','#26365c',3022,btn=(226,180,70)); coat('c_ho','#3a3028',3023); coat('c_la','#2c3a34',3024)
# капюшон зодиака
im=paint(1024,1024,'#17161a',3031,.1,hatch=.1); d=ImageDraw.Draw(im); d.ellipse([402,210,622,430],outline=(236,232,224),width=17); d.line([(512,160),(512,480)],fill=(236,232,224),width=17); d.line([(352,320),(672,320)],fill=(236,232,224),width=17); save(im,'c_zo')
# газета
def paper(n,head,sub,seed,w=900,h=1200,pic=True,dt='16'):
    im=paint(w,h,'#e2d6b8',seed,.06,dirt=.25,hatch=.05); d=ImageDraw.Draw(im); q=random.Random(seed); K=(30,22,18); ct(d,w/2,70,'ВЕСТНИК НОВОГО ОРЛЕАНА',PF(54,900),K); d.line([(40,118),(w-40,118)],fill=K,width=6); ct(d,w/2,146,dt+' МАРТА 1919 · ЦЕНА 2 ЦЕНТА',PF(28,600),K); d.line([(40,174),(w-40,174)],fill=K,width=3)
    y=190
    for l in head: s=170; 
    for l in head:
        s=170
        while RO(s).getlength(l)>w-90: s-=4
        ct(d,w/2,y+s*.52,l,RO(s),(150,20,18) if l==head[-1] else K); y+=int(s*1.08)
    ct(d,w/2,y+30,sub,PF(40,700),K); y+=76; d.line([(40,y),(w-40,y)],fill=K,width=4); y+=20
    if pic:
        x0,x1=300,600; d.rectangle([x0,y,x1,y+400],fill=(150,140,120),outline=K,width=7); cx=450; d.ellipse([cx-66,y+110,cx+66,y+270],fill=K); d.ellipse([cx-120,y+118,cx+120,y+156],fill=K); d.rectangle([cx-68,y+50,cx+68,y+136],fill=K); d.polygon([(cx-140,y+396),(cx-100,y+280),(cx+100,y+280),(cx+140,y+396)],fill=K); [d.ellipse([cx+s*26-9,y+180,cx+s*26+9,y+196],fill=(236,226,200)) for s in(-1,1)]
    for c in range(3):
        for i in range(60):
            yy=y+10+i*17; xa=44+c*280; 
            if yy>h-40 or (pic and c==1 and yy<y+420): continue
            d.line([(xa,yy),(xa+q.randint(200,250),yy)],fill=(90,78,66),width=5)
    save(im,n)
paper('np1',('ПИСЬМО','ДРОВОСЕКА'),'«Я приду во вторник после полуночи»',3041); paper('np2',('НИКТО','НЕ ПОГИБ'),'Город играл джаз до утра',3042,pic=False,dt='19')
# плакат
im=paint(800,1100,'#d9c79a',3051,.09,dirt=.4,hatch=.06); d=ImageDraw.Draw(im); K=(34,22,16); ct(d,400,110,'РОЗЫСК',RO(150),(150,20,18)); d.rectangle([150,210,650,790],fill=(168,150,116),outline=K,width=10); cx=400; d.ellipse([cx-210,360,cx+210,430],fill=K); d.rectangle([cx-112,240,cx+112,400],fill=K); d.ellipse([cx-104,340,cx+104,620],fill=K); d.polygon([(cx-236,784),(cx-170,620),(cx+170,620),(cx+236,784)],fill=K); ct(d,cx,500,'?',RO(190),(217,199,154)); ct(d,400,870,'ИМЯ НЕИЗВЕСТНО',RO(74),K); ct(d,400,970,'ЛИЦО НЕИЗВЕСТНО',RO(66),K); save(im,'poster')
# письмо от руки
im=paint(900,1200,'#e6dabb',3061,.07,dirt=.4,hatch=.05); d=ImageDraw.Draw(im); f=ImageFont.truetype(H_+'/fonts/MarckScript-Regular.ttf',96)
for i,l in enumerate(('Жители Нового','Орлеана!','Во вторник после','полуночи я приду.','Но не трону дом,','где играет джаз.','','        Дровосек')): d.text((70,90+i*128),l,font=f,fill=(120,14,14) if i==7 else (26,20,34))
save(im,'letter')
# пластинка
im=Image.new('RGB',(1024,1024),(14,12,14)); d=ImageDraw.Draw(im)
for i in range(46): q=500-i*7; d.ellipse([512-q,512-q,512+q,512+q],outline=(34,30,34) if i%3 else (58,50,54),width=3)
d.pieslice([12,12,1012,1012],250,274,fill=(46,42,46)); d.pieslice([12,12,1012,1012],70,94,fill=(46,42,46)); [d.ellipse([512-q,512-q,512+q,512+q],outline=(24,20,22),width=3) for q in range(180,500,9)]
d.ellipse([342,342,682,682],fill=(186,34,30),outline=(230,180,90),width=8); ct(d,512,432,'ДЖАЗ',RO(74),(250,226,170)); ct(d,512,606,'3 МИНУТЫ',RO(36),(250,226,170)); d.polygon([(360,512),(430,488),(430,536)],fill=(250,226,170)); d.ellipse([498,498,526,526],fill=(220,220,220)); save(im,'record')
# окна
def win(n,top,bot,night):
    im=Image.new('RGB',(700,800)); a=np.linspace(0,1,800)[:,None,None]; im=Image.fromarray((np.array(col(top))*(1-a)+np.array(col(bot))*a).repeat(700,1).astype(np.uint8)); d=ImageDraw.Draw(im); q=random.Random(8)
    if night: d.ellipse([430,90,560,220],fill=(232,238,255)); [d.ellipse([x,y,x+4,y+4],fill=(200,214,255)) for x,y in((q.randint(0,700),q.randint(0,420)) for _ in range(50))]
    else: d.ellipse([380,250,560,430],fill=(255,244,200))
    x=-30
    while x<720:
        w=q.randint(90,170); h=q.randint(200,400); C=(16,18,34) if night else dk('#a8785a',q.uniform(.7,1.1)); d.rectangle([x,800-h,x+w,800],fill=C,outline=INK,width=5); d.polygon([(x-10,800-h),(x+w/2,730-h),(x+w+10,800-h)],fill=dk(C,.8),outline=INK)
        for yy in range(800-h+30,790,66):
            for xx in range(int(x)+18,int(x+w)-24,46): d.rectangle([xx,yy,xx+22,yy+34],fill=(255,190,90) if night and q.random()<.6 else (40,40,60))
        x+=w+q.randint(-6,10)
    save(im,n)
win('win_no','#0c1434','#2c3a6c',True); win('win_mo','#8fc4e8','#ffe0a8',False)
im=paint(1024,1024,'#5a4632',3071,.14,dirt=.3,hatch=.12); save(im,'iron_ax'); im=paint(512,512,'#b9b6b2',3072,.14,hatch=.12); save(im,'steel_ax')
for n,w,dd in(('cal17','ПОНЕДЕЛЬНИК','17'),('cal18','ВТОРНИК','18')):
    im=paint(660,870,'#efe6cf',3081+int(dd),.05,dirt=.2,hatch=.04); d=ImageDraw.Draw(im); d.rectangle([0,0,660,130],fill=(150,20,18)); ct(d,330,64,'МАРТ 1919',RO(88),(250,240,220)); ct(d,330,430,dd,RO(430),(24,18,16) if dd=='17' else (178,24,20)); ct(d,330,760,w,RO(76),(24,18,16)); save(im,n)
print('ok')
