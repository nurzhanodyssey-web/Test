# Рисованные текстуры серии «Анна Иоанновна»: лёд, иней, мундир, тулуп, платья, шутовской наряд, петербургские фасады, тронный зал
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
src=open(os.path.dirname(os.path.abspath(__file__))+'/../murad/mktex_m.py').read(); exec(src[:src.index("vest('c_me'")])
exec(src[src.index('def plate('):src.index("plate('pl_mu'")]); exec(src[src.index('def skn('):src.index("skn('skin_m1'")])
pi_=math.pi
def crack(d,r,x,y,a,L,c,w=3,dep=0):
    p=[(x,y)]
    for k in range(int(L/26)): a+=r.gauss(0,.32); x+=26*math.cos(a); y+=26*math.sin(a); p.append((x,y)); (dep<2 and r.random()<.16) and crack(d,r,x,y,a+r.choice([-1,1])*r.uniform(.5,1.1),L*.45,c,max(1,w-1),dep+1)
    len(p)>1 and d.line(p,fill=c,width=w,joint='curve')
def ice(n,base='#86bfe0',lt='#e4f6ff',dkc='#2f6f9e',seed=1,nx=4,ny=8,w=1024,h=1024,joint=True,cr=7):   # ледяные блоки: светлые грани, трещины, пузырьки
    im=paint(w,h,base,seed,.20,grain=.03,hatch=.05,cell=200); a=np.asarray(im).astype(np.float32); g=noise(w,h,90,seed+4)[...,None]; a=a*(.78+.5*g)+np.array(col(lt),np.float32)*np.clip((g-.62)*2.2,0,1)*.8; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); r=random.Random(seed); LT=col(lt); DK=col(dkc)
    for _ in range(26): x,y=r.random()*w,r.random()*h; L=r.uniform(60,220); d.line([(x,y),(x+L*.55,y-L)],fill=tuple(int(v*.55+q*.45) for v,q in zip(LT,col(base))),width=r.choice([3,6,12]))
    for _ in range(cr): crack(d,r,r.random()*w,r.random()*h,r.random()*6.28,r.uniform(160,420),LT,3)
    for _ in range(cr): crack(d,r,r.random()*w,r.random()*h,r.random()*6.28,r.uniform(100,300),DK,2)
    for _ in range(60): x,y,q=r.random()*w,r.random()*h,r.uniform(2,8); d.ellipse([x-q,y-q,x+q,y+q],outline=LT,width=2)
    if joint:
        sx,sy=w/nx,h/ny
        for j in range(ny):
            o=(sx/2 if j%2 else 0); y=j*sy; wob(d,[(0,y+3),(w,y+3)],DK,6,r); wob(d,[(0,y+10),(w,y+10)],LT,5,r)
            for i in range(nx+1): x=i*sx+o; d.line([(x,y),(x+r.gauss(0,2),y+sy)],fill=DK,width=5); d.line([(x+6,y+6),(x+6,y+sy-4)],fill=LT,width=4)
    save(im,n)
ice('ice_b',seed=901); ice('ice_s',base='#9fd2ec',seed=902,joint=False,cr=10); ice('ice_d',base='#3d7aa8',lt='#a8dcf4',dkc='#143a5c',seed=903,nx=3,ny=6); ice('ice_f',base='#a9d4e8',lt='#f2fbff',dkc='#5a98bd',seed=904,nx=4,ny=4)
def frost(n,seed,S=1024,c=(236,248,255),edge=True,k=1.0,branches=90):   # морозный узор: папоротники от краёв, с альфой
    im=Image.new('L',(S,S),0); d=ImageDraw.Draw(im); r=random.Random(seed)
    def fern(x,y,a,L,w,dep):
        n=max(3,int(L/15)); px,py=x,y
        for i in range(n):
            a+=r.gauss(0,.05); x+=L/n*math.cos(a); y+=L/n*math.sin(a); d.line([(px,py),(x,y)],fill=int(255*min(1,.55+.12*w)),width=max(1,int(w*(1-i/n)+.8))); px,py=x,y
            if dep and i>0:
                for s in(-1,1): fern(x,y,a+s*r.uniform(.75,1.05),L*(.42)*(1-i/n*.8)*r.uniform(.6,1.1),w*.55,dep-1)
    for i in range(branches):
        e=r.randrange(4); u=r.random()*S; x,y,a=((u,S,-pi_/2),(u,0,pi_/2),(0,u,0),(S,u,pi_))[e]; fern(x,y,a+r.gauss(0,.5),r.uniform(.12,.42)*S*k,r.uniform(2,5),2)
    b=im.filter(ImageFilter.GaussianBlur(10)); a=np.maximum(np.asarray(im).astype(np.float32),np.asarray(b)*1.1)
    yy,xx=np.mgrid[0:S,0:S]/(S-1); q=np.minimum(np.minimum(xx,1-xx),np.minimum(yy,1-yy)); a+=255*np.clip(1-q/.10,0,1)**1.5*.8*(1 if edge else 0); a=np.clip(a,0,255)
    o=np.zeros((S,S,4),np.uint8); o[...,:3]=c; o[...,3]=a; Image.fromarray(o).save(T+n+'.png'); np.save(T+n+'_dist.npy',q.astype(np.float16))
frost('frostw',911); frost('frostp',912,branches=60,k=1.4)
def coat(n,base,lap,seed,cuff=None,trim='#d9b24a',belt=None,strap='#e8e0cc',long_=True,rim=None,w=1024,h=1024,shirt='#ece6d6',lace=False,open_=70):   # мундир/кафтан XVIII века: отвороты, пуговицы, перевязь, пояс
    im=paint(w,h,base,seed,.13,grain=.08,hatch=.11); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; folds(d,base,r,w,h,.5,18)
    d.polygon([(cx-60,0),(cx+60,0),(cx+22,h*.16),(cx-22,h*.16)],fill=col(shirt)); [wob(d,[(cx-34+22*k,4),(cx-14+9*k,h*.14)],dk(shirt,.7),4,r) for k in range(4)]
    for s in(-1,1):
        if lap: P=[(cx+s*24,h*.02),(cx+s*150,h*.03),(cx+s*138,h*.40),(cx+s*26,h*.41)]; d.polygon(P,fill=col(lap)); wob(d,P+[P[0]],INK,5,r)
        for k in range(6): y=h*(.065+.058*k); x=cx+s*(118 if lap else 46); wob(d,[(x,y),(cx+s*(200 if lace else 30),y)],col(trim),(18 if lace else 6),r); d.ellipse([x-13,y-13,x+13,y+13],fill=col(trim),outline=INK,width=4)
    wob(d,[(cx,h*.15),(cx+3,h)],INK,6,r)
    if not lap or lace: [wob(d,[(cx+s*26,h*.16),(cx+s*30,h)],col(trim),20,r) for s in(-1,1)]
    if belt: y0,y1=h*.42,h*.485; d.rectangle([0,y0,w,y1],fill=col(belt)); wob(d,[(0,y0),(w,y0)],INK,5,r); wob(d,[(0,y1),(w,y1)],INK,5,r); d.rectangle([cx-44,y0-8,cx+44,y1+8],fill=col(trim),outline=INK,width=6); d.rectangle([cx-22,y0+12,cx+22,y1-12],fill=col(belt),outline=INK,width=4)
    if strap: P=[(cx-210,0),(cx-130,0),(cx+190,h*.43),(cx+110,h*.43)]; d.polygon(P,fill=col(strap)); wob(d,[P[0],P[3]],INK,5,r); wob(d,[P[1],P[2]],INK,5,r)
    for s in(-1,1): P=[(cx+s*150,h*.60),(cx+s*300,h*.60),(cx+s*290,h*.67),(cx+s*160,h*.67)]; d.polygon(P,fill=dk(base,.9)); wob(d,P+[P[0]],INK,5,r); [d.ellipse([cx+s*(175+48*k)-10,h*.645-10,cx+s*(175+48*k)+10,h*.645+10],fill=col(trim),outline=INK,width=3) for k in range(3)]
    if rim: d.rectangle([0,h*.93,w,h],fill=col(rim)); wob(d,[(0,h*.93),(w,h*.93)],INK,5,r)
    save(im,n)
def slv(n,base,cuff,seed,trim='#d9b24a'):
    im=paint(512,512,base,seed,.12,grain=.08,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(seed)
    if cuff: d.rectangle([0,330,512,512],fill=col(cuff)); wob(d,[(0,330),(512,330)],INK,6,r); [d.ellipse([x-13,362-13,x+13,362+13],fill=col(trim),outline=INK,width=4) for x in range(40,512,86)]
    for k in range(6): x=r.random()*512; d.line([(x,30),(x+16,310)],fill=dk(base,.62),width=4)
    save(im,n)
coat('c_gv','#2c6142','#b3271f',921,belt='#e0d6bc'); slv('c_gvs','#2c6142','#b3271f',922)
coat('c_gvf','#7fa9b4','#a98a94',923,belt='#dfeaf0',trim='#cfdbe0',strap='#e6f0f4'); slv('c_gvfs','#7fa9b4','#a98a94',924,'#cfdbe0')
coat('c_co1','#2b4a86',None,925,strap=None,trim='#e0ba52',lace=True); slv('c_co1s','#2b4a86','#e0ba52',926)
coat('c_co2','#7d2442',None,927,strap=None,trim='#d8c08a',lace=True); slv('c_co2s','#7d2442','#d8c08a',928)
coat('c_co3','#8a6a2c',None,929,strap=None,trim='#f0dfa0',lace=True); slv('c_co3s','#8a6a2c','#5c3a1a',930)
def tulup(n,base,fur,seed,w=1024,h=1024,sl=False):   # овчинный тулуп: кожа наружу, мех по бортам и подолу
    im=paint(w,h,base,seed,.17,grain=.10,hatch=.13); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; F=col(fur)
    def furline(P,W):
        d.line(P,fill=F,width=W,joint='curve')
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            L=math.hypot(x1-x0,y1-y0); 
            for _ in range(int(L*W/260)): t=r.random(); x=x0+(x1-x0)*t+r.uniform(-.5,.5)*W*(abs(y1-y0)>abs(x1-x0)); y=y0+(y1-y0)*t+r.uniform(-.5,.5)*W*(abs(y1-y0)<=abs(x1-x0)); d.arc([x-9,y-9,x+9,y+9],r.uniform(0,180),r.uniform(200,360),fill=dk(fur,r.choice([.66,.78,.88])),width=4)
    if sl: furline([(0,470),(w,470)],96); wob(d,[(0,418),(w,418)],INK,5,r); [d.line([(x,20),(x+14,400)],fill=dk(base,.6),width=4) for x in (90,210,330,440)]; save(im,n); return
    folds(d,base,r,w,h,.45,16); furline([(cx+30,0),(cx+36,h*.5),(cx+40,h)],110); wob(d,[(cx-26,0),(cx-20,h)],INK,6,r); wob(d,[(cx+88,0),(cx+96,h)],INK,5,r); furline([(0,h*.955),(w,h*.955)],92); wob(d,[(0,h*.90),(w,h*.90)],INK,5,r)
    y0,y1=h*.43,h*.49; d.rectangle([0,y0,w,y1],fill=(150,42,34)); [wob(d,[(0,y),(w,y+3)],INK if k in(0,3) else (96,22,20),5 if k in(0,3) else 3,r) for k,y in enumerate(np.linspace(y0,y1,4))]
    P=[(cx-250,h*.60),(cx-120,h*.58),(cx-116,h*.67),(cx-244,h*.69)]; d.polygon(P,fill=dk(base,.8)); wob(d,P+[P[0]],INK,5,r); [d.line([(x,h*.585),(x+6,h*.605)],fill=INK,width=3) for x in range(cx-240,cx-120,20)]
    save(im,n)
tulup('c_tul','#b98a56','#efe4cc',931); tulup('c_tuls','#b98a56','#efe4cc',932,512,512,True); tulup('c_tulm','#8a6a4a','#cfc0a4',933); tulup('c_tulms','#8a6a4a','#cfc0a4',934,512,512,True)
def curly(n,base,seed,S=512):   # овчина мехом наружу
    im=paint(S,S,base,seed,.12,hatch=0); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(900): x,y,q=r.random()*S,r.random()*S,r.uniform(7,16); d.arc([x-q,y-q,x+q,y+q],r.uniform(0,360),r.uniform(360,600),fill=dk(base,r.choice([.62,.75,.86,1.08])),width=3)
    save(im,n)
curly('curl','#efe4cc',935); curly('curlb','#5a4030',936)
def gown(n,base,mot,seed,sash=None,erm=True,w=1024,h=1024):   # парча с узором, лента через плечо, горностай
    im=paint(w,h,base,seed,.13,grain=.06,hatch=.09); d=ImageDraw.Draw(im); r=random.Random(seed); cx=w//2; c=col(mot)
    for j in range(9):
        for i in range(9):
            x=i*128+(64 if j%2 else 0); y=j*124+30; q=dk(mot,.72)
            for a in np.linspace(0,2*pi_,7)[:-1]: X,Y=x+26*math.cos(a),y+26*math.sin(a); d.ellipse([X-13,Y-13,X+13,Y+13],fill=c)
            d.ellipse([x-12,y-12,x+12,y+12],fill=q); d.arc([x-60,y-10,x,y+80],270,90,fill=c,width=7); d.arc([x,y+10,x+60,y+100],90,270,fill=c,width=7)
    folds(d,base,r,w,h,.40,26,.55); d.polygon([(cx-90,0),(cx+90,0),(cx+40,h*.09),(cx-40,h*.09)],fill=(236,206,184)); wob(d,[(cx-90,0),(cx-40,h*.09),(cx+40,h*.09),(cx+90,0)],col('#f4f0e4'),18,r); wob(d,[(cx-90,0),(cx-40,h*.09+9),(cx+40,h*.09+9),(cx+90,0)],INK,4,r)
    if sash: P=[(cx+240,0),(cx+350,0),(cx-190,h*.44),(cx-300,h*.44)]; d.polygon(P,fill=col(sash)); wob(d,[P[0],P[3]],INK,5,r); wob(d,[P[1],P[2]],INK,5,r)
    for s in(-1,1):
        P=[(cx+s*150,h*.44),(cx+s*70,h*.42),(cx+s*190,h),(cx+s*330,h)]; d.polygon(P,fill=(238,234,226) if erm else dk(base,1.15)); wob(d,[P[1],P[2]],INK,5,r); wob(d,[P[0],P[3]],INK,5,r)
        if erm: [d.line([(cx+s*(110+(t*150)+q),h*(.45+.53*t)),(cx+s*(110+(t*150)+q)+2,h*(.45+.53*t)+26)],fill=(28,24,26),width=9) for t in np.linspace(.03,.95,10) for q in((-14,30) if int(t*10)%2 else (8,56))]
    [d.ellipse([cx-13,h*(.13+.05*k)-13,cx+13,h*(.13+.05*k)+13],fill=(224,186,82),outline=INK,width=4) for k in range(6)]
    y=h*.415; wob(d,[(0,y),(w,y)],col('#e0ba52'),22,r); wob(d,[(0,y-12),(w,y-12)],INK,4,r); wob(d,[(0,y+12),(w,y+12)],INK,4,r); save(im,n)
gown('c_an','#4f74a6','#b9cfe6',941,'#1c3f9c'); slv('c_ans','#4f74a6','#ece8dc',942)
gown('c_ld','#a85a72','#e6b9c4',943,None,False); slv('c_lds','#a85a72','#efe6dc',944)
def motley(n,a,b,seed,w=1024,h=1024,sl=False):   # шутовской наряд: половинки, ромбы, бубенцы
    im=paint(w,h,a,seed,.12,grain=.07,hatch=.1); im2=paint(w,h,b,seed+1,.12,grain=.07,hatch=.1); cx=w//2; im.paste(im2.crop((0,0,cx,h)),(0,0)); d=ImageDraw.Draw(im); r=random.Random(seed); A,B=col(a),col(b)
    if sl: [d.rectangle([0,k*86,w,k*86+43],fill=A if k%2 else B) for k in range(6)]; [wob(d,[(0,k*43),(w,k*43)],INK,4,r) for k in range(12)]; save(im,n); return
    for j in range(8):
        for i in range(8):
            x=i*146+(73 if j%2 else 0); y=j*150+10; P=[(x,y-62),(x+44,y),(x,y+62),(x-44,y)]; d.polygon(P,fill=A if x<cx else B); wob(d,P+[P[0]],INK,4,r)
    wob(d,[(cx,0),(cx,h)],INK,6,r); d.rectangle([0,h*.44,w,h*.50],fill=(60,36,70)); [wob(d,[(0,y),(w,y)],INK,5,r) for y in(h*.44,h*.50)]
    for k in range(5): y=h*(.08+.075*k); d.ellipse([cx-20,y-20,cx+20,y+20],fill=(228,190,84),outline=INK,width=5); d.line([(cx-9,y+4),(cx+9,y+4)],fill=INK,width=4)
    save(im,n)
motley('c_kn','#c8a02c','#a82a2c',951); motley('c_kns','#c8a02c','#a82a2c',952,512,512,True)
def folk(n,base,mot,seed,sl=False,w=1024,h=1024):   # свадебный наряд невесты: красный с белой вышивкой
    im=paint(w if not sl else 512,h if not sl else 512,base,seed,.12,grain=.07,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(seed); W,H=im.size; cx=W//2; c=col(mot)
    def band(y,s): [d.polygon([(x,y-s),(x+s,y),(x,y+s),(x-s,y)],fill=c) for x in range(int(s),W,int(s*2.4))]; wob(d,[(0,y-s-9),(W,y-s-9)],c,6,r); wob(d,[(0,y+s+9),(W,y+s+9)],c,6,r)
    if sl: band(440,24); band(360,16); save(im,n); return
    folds(d,base,r,W,H,.45,22); d.polygon([(cx-54,0),(cx+54,0),(cx+40,H*.08),(cx-40,H*.08)],fill=(214,164,126)); wob(d,[(cx-54,0),(cx-40,H*.08),(cx+40,H*.08),(cx+54,0)],c,14,r); wob(d,[(cx,H*.08),(cx+3,H)],INK,5,r); [wob(d,[(cx+s*34,H*.08),(cx+s*40,H)],c,14,r) for s in(-1,1)]
    band(H*.20,20); band(H*.80,34); band(H*.92,26); d.rectangle([0,H*.42,W,H*.48],fill=(222,180,76)); [wob(d,[(0,y),(W,y)],INK,5,r) for y in(H*.42,H*.48)]; save(im,n)
folk('c_bu','#b32a34','#f2ead8',961); folk('c_bus','#b32a34','#f2ead8',962,True)
def fur2(n,base,seed): sleeve(n,base,seed)
caftan('c_mz','#6e6152','#3e2c20',963,'#4a3c30',fur='#a89880'); sleeve('c_mzs','#6e6152',964,'#a89880'); caftan('c_mz2','#4c5560','#7a2a22',965,'#39414a',fur='#8f8474'); sleeve('c_mz2s','#4c5560',966,'#8f8474')
skn('skin_n1','#e6b592',971); skn('skin_n2','#f0cdb4',972); skn('skin_n3','#d3a07a',973); skn('skin_fr','#a9cbdc',974)
def cold(n,src_,k=.55):   # мёрзлая кожа: синева и иней
    im=Image.open(T+src_+'.png').convert('RGB'); a=np.asarray(im).astype(np.float32); g=noise(1024,1024,60,981)[...,None]; b=np.array(col('#a4c8de'),np.float32); a=a*(1-k)+b*k; a=a*(1-np.clip((g-.55)*4,0,1)*.7)+np.array((240,248,252))*np.clip((g-.55)*4,0,1)*.7; save(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),n)
cold('skin_f1','skin_n1',.35); cold('skin_f2','skin_n1',.85)
def baroque(n,base,seed,trim='#f0e8d6',nx=6,W=1536,H=1024,lit=.45,col_=True):   # дворцовый фасад: пилястры, наличники, два ряда окон; _e — свет в окнах
    im=paint(W,H,base,seed,.12,dirt=.25); em=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(im); e=ImageDraw.Draw(em); r=random.Random(seed); s=W/nx; TR=col(trim)
    d.rectangle([0,0,W,70],fill=TR); d.rectangle([0,H-90,W,H],fill=dk(trim,.72)); [wob(d,[(0,y),(W,y)],INK,6,r) for y in(34,70,H-90)]; d.rectangle([0,H*.50-18,W,H*.50+18],fill=TR); [wob(d,[(0,H*.5+q),(W,H*.5+q)],INK,5,r) for q in(-18,18)]
    for i in range(nx):
        x=i*s
        if col_: d.rectangle([x-26,70,x+26,H-90],fill=TR); d.rectangle([x-36,70,x+36,104],fill=dk(trim,.92)); d.rectangle([x-36,H-124,x+36,H-90],fill=dk(trim,.92)); wob(d,[(x-26,104),(x-26,H-124)],INK,5,r); wob(d,[(x+26,104),(x+26,H-124)],INK,5,r); wob(d,[(x-36,104),(x+36,104)],INK,4,r); wob(d,[(x-8,110),(x-8,H-130)],dk(trim,.8),4,r)
        for j,(y0,y1) in enumerate(((H*.17,H*.43),(H*.60,H*.86))):
            a,b=x+s*.30,x+s*.70; L=r.random()<lit; d.rectangle([a-20,y0-20,b+20,y1+20],fill=TR); wob(d,[(a-20,y0-20),(b+20,y0-20),(b+20,y1+20),(a-20,y1+20),(a-20,y0-20)],INK,5,r); c=(240,186,96) if L else (40,56,82); d.rectangle([a,y0,b,y1],fill=c); L and e.rectangle([a,y0,b,y1],fill=(255,182,92))
            if j==0: d.polygon([(a-34,y0-22),((a+b)/2,y0-70),(b+34,y0-22)],fill=TR); wob(d,[(a-34,y0-22),((a+b)/2,y0-70),(b+34,y0-22),(a-34,y0-22)],INK,5,r)
            for g in(d,e): g.line([((a+b)/2,y0),((a+b)/2,y1)],fill=(20,14,14),width=8); [g.line([(a,y0+(y1-y0)*q),(b,y0+(y1-y0)*q)],fill=(20,14,14),width=7) for q in(.33,.66)]
            wob(d,[(a,y0),(b,y0),(b,y1),(a,y1),(a,y0)],INK,5,r); d.rectangle([a-26,y1+14,b+26,y1+30],fill=(232,240,248))
    save(im,n); save(em,n+'_e')
baroque('ba1','#c98f3a',991); baroque('ba2','#5f8f86',992,nx=5); baroque('ba3','#b4574a',993,nx=5,lit=.3)
def damask(n,base,mot,seed):
    im=paint(1024,1024,base,seed,.12,hatch=.08); d=ImageDraw.Draw(im); c=col(mot); r=random.Random(seed)
    for j in range(5):
        for i in range(5):
            x=i*256+(128 if j%2 else 0); y=j*210
            for s in(-1,1): d.arc([x-90 if s<0 else x,y-100,x if s<0 else x+90,y+60],90 if s<0 else 270,270 if s<0 else 90,fill=c,width=10); d.ellipse([x+s*46-20,y-20-8,x+s*46+20,y+20-8],fill=c)
            d.polygon([(x,y-96),(x+24,y-40),(x,y+10),(x-24,y-40)],fill=c); d.line([(x,y+10),(x,y+100)],fill=c,width=8)
    save(im,n)
damask('damr','#5c1a26','#8a2c38',995); damask('damb','#1c2f52','#2f4c7e',996)
def sentry(n,seed=1):   # караульная будка: косые чёрно-белые полосы
    im=paint(512,1024,'#e8e2d4',seed,.10); d=ImageDraw.Draw(im); r=random.Random(seed)
    for k in range(-6,12): P=[(0,k*180),(512,k*180-300),(512,k*180-210),(0,k*180+90)]; d.polygon(P,fill=(30,28,34)); wob(d,[P[0],P[1]],(160,40,34),12,r); wob(d,[P[3],P[2]],(160,40,34),12,r)
    [d.line([(x,0),(x,1024)],fill=(14,10,10),width=5) for x in(0,128,256,384,511)]; hatching(im,seed,.1); save(im,n)
sentry('budka',997)
def eskin(n,base,seed):
    im=paint(1024,1024,base,seed,.18,hatch=.10); d=ImageDraw.Draw(im); r=random.Random(seed)
    for _ in range(90): x,y=r.random()*1024,r.random()*1024; p=[(x+18*q,y+r.gauss(0,5)) for q in range(r.randint(3,8))]; d.line(p,fill=dk(base,.62),width=3)
    save(im,n)
eskin('elsk','#8d8790',998)
def carp(n,base,mot,seed):   # попона слона
    im=paint(1024,1024,base,seed,.12); d=ImageDraw.Draw(im); r=random.Random(seed); c=col(mot); d.rectangle([30,30,994,994],outline=c,width=40); d.rectangle([110,110,914,914],outline=c,width=12)
    for j in range(5):
        for i in range(5): x,y=200+i*156,200+j*156; d.polygon([(x,y-50),(x+50,y),(x,y+50),(x-50,y)],fill=c); d.ellipse([x-18,y-18,x+18,y+18],fill=col(base))
    save(im,n)
carp('popona','#a02a34','#e2b954',999)
plate('pl_an','АННА')

def skirttex(n,src_,erm=False):   # юбка-колокол: нижняя часть платья, лицо в центре
    im=Image.open(T+src_+'.png').convert('RGB'); w,h=im.size; q=im.crop((0,int(h*.44),w,h)).resize((w,h)); L=Image.new('RGB',(w*2,h)); L.paste(q.crop((0,0,w//2,h)).resize((w//2+0,h)),(0,0)); L.paste(q,(w//2,0)); L.paste(q.crop((w//2,0,w,h)),(w+w//2,0)); save(L,n)
skirttex('c_ansk','c_an'); skirttex('c_ldsk','c_ld'); skirttex('c_busk','c_bu')
im=paint(512,512,'#eeeae2',1001,.08); d=ImageDraw.Draw(im); [d.line([(x,y),(x+3,y+34)],fill=(24,20,22),width=12) for j,y in enumerate(range(20,512,86)) for x in range(24+43*(j%2),512,86)]; save(im,'c_erm')
print('текстуры Петербурга готовы')
# голубой луч для тронного зала: beam.png, перекрашенный в (128,172,255)
from PIL import Image as _I
import os as _o
_d=_o.path.dirname(_o.path.abspath(__file__))+'/tex/'; _a=_I.open(_d+'beam.png').convert('RGBA'); _b=_I.new('RGBA',_a.size,(128,172,255,255)); _b.putalpha(_a.getchannel('A')); _b.save(_d+'beamb.png')
