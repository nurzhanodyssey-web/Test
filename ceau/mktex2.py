from tex import *
MB='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
def F(n,s,w=None): return font(n,s,w)
def ctext(d,x,y,t,f,c): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c)
# клавиши
im=Image.new('RGB',(1100,400),(233,224,198)); d=ImageDraw.Draw(im); L=['1234567890-','qwertyuiopă','asdfghjklșț','zxcvbnm,.?!']; f=ImageFont.truetype(MB,64)
for r,row in enumerate(L):
    for c,ch in enumerate(row): ctext(d,c*100+50,r*100+50,ch.upper(),f,(30,24,22)); 
save(im,'keys')
im=paint(512,512,'#cfcfcf',70,.12); hatching(im,2,.25,ln=24); save(im,'paint_tw')
f_=paint(512,512,'#1c1a20',71,.3,hatch=0); hatching(f_,4,.8,n=5000,ln=20); save(f_,'fur_b')
h=paint(512,512,'#8a8178',72,.2,hatch=0); d=ImageDraw.Draw(h); r=random.Random(1)
for _ in range(420): x=r.random()*512; y=r.random()*512; d.line([x,y,x+r.gauss(0,8),y+r.uniform(30,120)],fill=r.choice([(60,56,54),(150,142,134),(98,92,88)]),width=2)
save(h,'hair')
save(paperT('b',1),'pap_blank'); im=Image.new('RGB',(256,256),(52,53,56)); d=ImageDraw.Draw(im)
for i in range(0,256,14): d.line([i,0,i,256],fill=(18,18,20),width=3); d.line([0,i,256,i],fill=(18,18,20),width=3)
save(im,'mesh')
# окна
def win(n,top,bot,lit,sn=1,frost=True):
    im=Image.new('RGB',(800,900)); a=np.linspace(0,1,900)[:,None,None]; A=np.array(col(top))[None,None]*(1-a)+np.array(col(bot))[None,None]*a; im=Image.fromarray(np.repeat(A,800,1).astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(5)
    for i in range(7):
        x=i*130-40; hh=r.randint(300,620); d.rectangle([x,900-hh,x+118,900],fill=tuple(int(c*.45) for c in col(bot)))
        for yy in range(900-hh+20,890,38):
            for xx in range(x+10,x+108,26):
                if r.random()<lit: d.rectangle([xx,yy,xx+14,yy+18],fill=r.choice([(255,190,96),(240,170,80),(200,210,220)]))
    for _ in range(160*sn): x,y=r.random()*800,r.random()*900; q=r.uniform(1.5,5); d.ellipse([x-q,y-q,x+q,y+q],fill=(214,224,238))
    if frost:
        ov=Image.new('L',(800,900),0); e=ImageDraw.Draw(ov)
        for _ in range(260):
            s=r.randrange(4); x,y={0:(r.random()*800,900),1:(0,900*r.random()),2:(800,900*r.random()),3:(r.random()*800,0)}[s]; a={0:-pi_/2,1:0,2:pi_,3:pi_/2}[s]+r.gauss(0,.5); l=r.uniform(40,170)*(1.2 if s==0 else .6)
            e.line([x,y,x+l*math.cos(a),y+l*math.sin(a)],fill=170,width=3)
            for k in range(5): u=k/5; px,py=x+l*u*math.cos(a),y+l*u*math.sin(a); [e.line([px,py,px+l*.25*math.cos(a+q),py+l*.25*math.sin(a+q)],fill=140,width=2) for q in(-.8,.8)]
        im.paste((222,234,248),(0,0),ov.filter(ImageFilter.GaussianBlur(1)))
    save(im,n)
pi_=math.pi
win('win_night','#0c1424','#243349',.14); win('win_dusk','#33405c','#8a7f8c',.2); win('win_day','#b9c8d6','#e9ecec',0,0,False)
# документы
def doc(n,lines,seed=3,size=44,x=90,y=110,lh=66,stamp=None,base='#d9cfb4',w=1024,h=1448,dy=11,upto=None):
    im=paperT('d',seed,w,h,base); k=0
    for i,t in enumerate(lines):
        if upto is not None: t=t[:max(0,upto-k)]; k+=len(lines[i])
        typed(im,x,y+i*lh,t,size,seed=seed+i,dy=dy)
    if stamp:
        s=Image.new('L',(620,200),0); q=ImageDraw.Draw(s); q.rectangle([8,8,612,192],outline=255,width=10); ctext(q,310,100,stamp,F('RussoOne-Regular.ttf',92),255); s=s.rotate(11,expand=True); s=ImageChops.multiply(s,Image.fromarray((np.clip(noise(*s.size,20,3)*1.7-.1,0,1)*230).astype(np.uint8))); im.paste((150,22,26),(w-s.size[0]-30,h-s.size[1]-120),s)
    save(im,n); return im
AL=['MILIȚIA','PROBĂ DE SCRIS 1989','','a b c d e f g h i','j k l m n o p q r','s t u v w x y z','','a e i o u e a e','1 2 3 4 5 6 7 8 9']
doc('proba',AL,5,70,90,120,110,'ÎNREG.',dy=15)
for i in range(0,28): 
    q='abcdefghijklmnopqrstuvwxyz '; im=paperT('d',5,1024,720)
    typed(im,110,150,' '.join(q[:9])[:max(0,i*2)],78,seed=1,dy=17); typed(im,110,300,' '.join(q[9:18])[:max(0,i*2-18)],78,seed=2,dy=17); typed(im,110,450,' '.join(q[18:26])[:max(0,i*2-36)],78,seed=3,dy=17); save(im,'abc%02d'%i)
im=paperT('d',8,1200,760,'#d8ccab'); p=typed(im,110,250,'ne e frig',160,seed=4,dy=44,sp=112); save(im,'leaflet')
for i in range(10): im=paperT('d',8,1200,760,'#d8ccab'); typed(im,110,250,'ne e frig'[:i],160,seed=4,dy=44,sp=112); save(im,'leaf%d'%i)
NT=['NOTĂ INFORMATIVĂ','','Subsemnatul, informez:','','vecinul meu, Ion,','scrie noaptea la mașină.','Se aude prin perete.','Are multă hîrtie.','','Cred că el a scris','manifestele.','','București, 1989']
doc('nota',NT,6,50,90,120,86,'SECRET',dy=12)
im=paperT('d',12,1400,900,'#d3c8a8'); typed(im,90,120,'vecinul meu, Ion',120,seed=1,dy=22); typed(im,90,350,'scrie noaptea',120,seed=2,dy=22); typed(im,90,580,'se aude prin pe',120,seed=3,dy=22); save(im,'nota_m')
# макро «е»
im=paperT('d',15,1200,1200,'#d3c8a8'); d=ImageDraw.Draw(im); 
typed(im,40,430,'scrie',360,seed=2,dy=0,jump='',sp=232); save(im,'macro_flat')
im=paperT('d',15,1200,1200,'#d3c8a8'); typed(im,40,430,'scrie',360,seed=2,dy=96,sp=232); save(im,'macro_e')
# календарь
im=paint(900,1200,'#e2d9c3',14,.05,hatch=.02); d=ImageDraw.Draw(im); d.rectangle([0,0,900,300],fill=(140,28,30)); ctext(d,450,105,'IANUARIE',F('Montserrat.ttf',104,900),(240,232,214)); ctext(d,450,225,'1989',F('Montserrat.ttf',110,900),(240,232,214)); f=F('Montserrat.ttf',62,800)
for i in range(31): x=70+(i+6)%7*127; y=400+((i+6)//7)*125; ctext(d,x,y,str(i+1),f,(150,28,30) if (i+6)%7==6 else (40,34,32))
for i in range(11): x=70+(i+6)%7*127; y=400+((i+6)//7)*125; r=random.Random(i); wob(d,[(x-38,y-34),(x+38,y+34)],(60,50,90),6,r); wob(d,[(x+38,y-34),(x-38,y+34)],(60,50,90),6,r)
save(im,'calendar')
def sign(n,t,bg,fg,w=1200,h=300,f='RussoOne-Regular.ttf',s=190):
    im=paint(w,h,bg,17,.16,dirt=.5); d=ImageDraw.Draw(im); rect(d,14,14,w-14,h-14,random.Random(2),col(fg),8); ctext(d,w/2,h/2,t,F(f,s),col(fg)); save(im,n)
sign('s_paine','PÎINE','#7a2a22','#e8d9b0'); sign('s_mil','MILIȚIA','#22344f','#e6e2d2'); sign('s_arh','ARHIVĂ','#3a3f3a','#e6e2d2'); sign('s_brand','BUCUR','#d8c89a','#2a2422',400,76,s=54)
for n in '3579': im=Image.new('RGB',(200,200),(190,150,60)); d=ImageDraw.Draw(im); d.ellipse([10,10,190,190],fill=(24,32,54),outline=(230,200,120),width=8); ctext(d,100,98,n,F('Montserrat.ttf',120,900),(236,226,196)); save(im,'num'+n)
# часы 4:00
im=paint(800,800,'#e4dcc6',18,.05,hatch=.02); d=ImageDraw.Draw(im); d.ellipse([6,6,794,794],outline=(24,20,20),width=26); f=F('Montserrat.ttf',84,900)
for i in range(1,13): a=i*pi_/6-pi_/2; ctext(d,400+300*math.cos(a),400+300*math.sin(a),str(i),f,(30,26,26))
for i in range(60): a=i*pi_/30; d.line([400+362*math.cos(a),400+362*math.sin(a),400+378*math.cos(a),400+378*math.sin(a)],fill=(30,26,26),width=6)
save(im,'clock')
# флаг
def flag(n,hole=False,cut=0):
    W,H=1500,1000; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    for i,c in enumerate(('#1f3f94','#e6b91e','#b61f28')): im.paste(paint(500,H,c,20+i,.1,hatch=.06),(i*500,0))
    cx,cy=750,500
    if not hole:
        for s in(-1,1):
            for k in range(16): a=-pi_/2+s*(.35+k*.165); x,y=cx+205*math.cos(a),cy-205*math.sin(a)*-1*-1; y=cy-205*math.sin(-a)*-1; d.ellipse([x-26,y-17,x+26,y+17],fill=(214,160,40),outline=(60,40,10),width=4)
        d.ellipse([cx-150,cy-150,cx+150,cy+150],fill=(90,150,200),outline=(40,30,10),width=6); d.polygon([(cx-140,cy+40),(cx-50,cy-60),(cx+10,cy+10),(cx+70,cy-80),(cx+142,cy+30),(cx+90,cy+118),(cx-90,cy+118)],fill=(52,96,58),outline=(20,30,16)); d.ellipse([cx-34,cy-128,cx+34,cy-60],fill=(240,200,70)); st=[(cx+(46 if k%2==0 else 19)*math.sin(k*pi_/5),cy-206-(46 if k%2==0 else 19)*math.cos(k*pi_/5)) for k in range(10)]; d.polygon(st,fill=(200,30,34),outline=(60,10,10)); d.rectangle([cx-130,cy+165,cx+130,cy+215],fill=(182,30,36),outline=(40,10,10),width=5)
    a=np.array(im)
    if hole:
        yy,xx=np.mgrid[0:H,0:W]; an=np.arctan2(yy-cy,xx-cx); R=238+16*np.sin(an*9)+9*np.sin(an*23+1); a[(np.hypot(xx-cx,yy-cy)<R),3]=0; e=(np.hypot(xx-cx,yy-cy)<R+9)&(np.hypot(xx-cx,yy-cy)>=R); a[e,:3]=(40,26,14)
    Image.fromarray(a).save(T+n+'.png')
flag('flag'); flag('flag_h',True)
# папка, ярлыки, шкаф
im=paint(1000,1400,'#a8804e',24,.1,dirt=.3); d=ImageDraw.Draw(im); r=random.Random(3); rect(d,40,40,960,1360,r,(40,26,16),5); d.rectangle([180,300,820,640],fill=(222,210,180)); rect(d,180,300,820,640,r,(40,26,16),5); ctext(d,500,385,'DOSAR',F('RussoOne-Regular.ttf',110),(40,30,28)); typed(im,300,480,'nr. 1174',84,jump='',seed=3); d=ImageDraw.Draw(im); ctext(d,500,860,'STRICT SECRET',F('RussoOne-Regular.ttf',92),(150,24,28)); save(im,'folder')
im=paint(1024,1024,'#8f7a58',25,.1); d=ImageDraw.Draw(im); r=random.Random(9)
for j in range(4):
    x=0
    while x<1024:
        w=r.randint(34,82); c=r.choice(['#9a7b4e','#7d6243','#8b8468','#6d5a48','#a08d62','#5e6458']); y0=j*256+r.randint(8,40); q=paint(w,256,c,r.randint(0,999),.1,hatch=0); im.paste(q,(x,y0)); d.rectangle([x,y0,x+w,j*256+244],outline=(26,18,12),width=4); d.rectangle([x+7,y0+60,x+w-7,y0+130],fill=(224,214,188)); d.line([x+12,y0+84,x+w-12,y0+84],fill=(50,40,36),width=3); d.line([x+12,y0+104,x+w-16,y0+104],fill=(50,40,36),width=3); x+=w+3
    d.rectangle([0,j*256+242,1024,j*256+256],fill=(46,34,24))
save(im,'files')
# след от машинки в пыли
im=Image.open(T+'wood_desk.png').convert('RGB').resize((1400,1000)); n=noise(1400,1000,60,4); du=np.asarray(im).astype(np.float32); g=np.array([168,158,142],np.float32); m=np.ones((1000,1400),np.float32); mk=Image.new('L',(1400,1000),0); q=ImageDraw.Draw(mk); q.rounded_rectangle([400,230,1000,790],36,fill=255); mk=np.asarray(mk.filter(ImageFilter.GaussianBlur(5)))/255; k=(.5+.25*n)*(1-mk*.93); out=du*(1-k[...,None])+g*k[...,None]; im=Image.fromarray(out.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(4); rect(d,400,230,1000,790,r,(52,34,20),4); save(im,'dust')
# катушка
im=Image.new('RGBA',(600,600),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse([4,4,596,596],fill=(196,190,178,255),outline=(20,16,14),width=10)
for i in range(3): a=i*2.094; x,y=300+150*math.cos(a),300+150*math.sin(a); d.ellipse([x-78,y-78,x+78,y+78],fill=(46,28,20,255),outline=(20,16,14),width=8)
d.ellipse([245,245,355,355],fill=(60,56,54,255),outline=(20,16,14),width=8); im.save(T+'reel.png')
# скатерть / газета / потолок / камень
im=paint(1024,1024,'#c9bfa4',26,.06); d=ImageDraw.Draw(im)
for i in range(0,1024,128): d.rectangle([i,0,i+52,1024],fill=(150,60,56)); 
o=Image.new('RGB',(1024,1024),(201,191,164)); o2=im.rotate(90); im=Image.blend(im,o2,.5); hatching(im,4,.1); save(im,'cloth_t')
tiles('stone','#a8a498','#a19c8f',27,6); save(paint(1024,1024,'#b9b2a0',28,.12,dirt=.35,hatch=.08),'stucco')
im=paint(1200,1600,'#cfc6ae',29,.05,hatch=.02); d=ImageDraw.Draw(im); ctext(d,600,120,'SCÎNTEIA',F('RussoOne-Regular.ttf',170),(150,24,28)); r=random.Random(8)
for c in range(3):
    for y in range(760,1540,26): d.line([70+c*370,y,70+c*370+r.randint(260,330),y],fill=(70,64,60),width=7)
d.rectangle([70,250,1130,700],fill=(120,114,106)); save(im,'gazeta')
