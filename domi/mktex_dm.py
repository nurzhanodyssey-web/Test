# Рисованные текстуры серии «Домициан»: тоги, надгробия с именами (камень и серебро), чёрная комната, мраморный дворец, помпейская стена, Рим
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from tex import *
import tex; T=tex.T=H_+'/tex/'; import numpy as np; pi_=math.pi
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)
    im.save(p); return im
tex.save=save; R_=random.Random; INK=(16,11,10)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c))
_n=open(H_+'/../napo/mktex_nb.py').read(); exec(_n[_n.index('def skn('):_n.index("skn('skin_b1'")])
_p=open(H_+'/../pavel/mktex_pv.py').read(); exec(_p[_p.index('RO=lambda'):_p.index('dk=lambda')]); exec(_p[_p.index('def ct('):_p.index('_m=open')]); exec(_p[_p.index('def plate('):_p.index("plate('pl_pa'")])
skn('skin_r1','#eec7a2',3301,(206,96,70),110,freck=26); skn('skin_r2','#f0bfa2',3302,(224,84,70),170); skn('skin_r3','#dcae8c',3303,(190,84,66),100,wr=1); skn('skin_r4','#b98558',3304,(160,74,50),70); skn('skin_r5','#e2b48e',3305,(190,84,66),80,stub=1)
# ---------- тоги: складки по диагонали с левого плеча + пурпурная полоса
def toga(n,base,stripe,seed,gold=False,stars=False,w=1024,h=1024):
    im=paint(w,h,base,seed,.09,grain=.05,hatch=.05,cell=200); r=R_(seed); sh=Image.new('L',(w,h),0); q=ImageDraw.Draw(sh)
    for i in range(26):   # мягкие тени складок
        x0=r.uniform(-500,w); q.line([(x0+t*7,t*12+r.uniform(-6,6)) for t in range(0,100,4)],fill=r.randint(60,130),width=r.randint(8,26))
    im.paste(dk(base,.62),(0,0),sh.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
    for i in range(20): x0=-520+i*80+r.uniform(-24,24); a=r.randint(0,30); wob(d,[(x0+t*7+10*math.sin(t*.15+i),t*12) for t in range(a,a+r.randint(34,60),4)],dk(base,.40),r.choice([3,4,5]),r)
    sc=col(stripe)
    for off,wd in((0,64),):   # кайма через грудь (u=.5 спереди)
        b=[(300+t*6.2+off,t*10.8) for t in range(98)]; d.line(b,fill=sc,width=wd)
        for s_ in(-1,1): wob(d,[(x+s_*wd*.52,y) for x,y in b[::3]],INK,5,r)
        if gold: [d.line([(x-10,y),(x+10,y-14),(x+10,y+14)],fill=(236,186,74),width=5) for x,y in b[4::7]]
    d.rectangle([0,h-66,w,h-22],fill=sc); wob(d,[(x,h-68) for x in range(0,w+1,50)],INK,5,r); wob(d,[(x,h-20) for x in range(0,w+1,50)],INK,4,r)
    if stars:
        for i in range(46): x,y=r.uniform(0,w),r.uniform(20,h-90); d.polygon([(x+(9 if j%2 else 20)*math.cos(j*pi_/4),y+(9 if j%2 else 20)*math.sin(j*pi_/4)) for j in range(8)],fill=(222,172,66))
    save(im,n)
def slv(n,base,edge,seed):
    im=paint(512,512,base,seed,.08,grain=.05,hatch=.05); r=R_(seed); d=ImageDraw.Draw(im); [wob(d,[(x+8*math.sin(y/60+i),y) for y in range(0,470,30)],dk(base,.55),3,r) for i,x in enumerate(range(20,512,70))]; d.rectangle([0,0,512,54],fill=col(edge)); wob(d,[(x,58) for x in range(0,513,40)],INK,5,r); save(im,n)
toga('c_tg','#efe8da','#7a1f4a',3310); slv('c_tgs','#efe8da','#7a1f4a',3311); toga('c_tg2','#e4d8bd','#8a2a2a',3312); slv('c_tg2s','#e4d8bd','#8a2a2a',3313); toga('c_tg3','#d9dcdd','#6a2458',3314); slv('c_tg3s','#d9dcdd','#6a2458',3315)
toga('c_dm','#6a2286','#d9a63c',3316,gold=True,stars=True); slv('c_dms','#6a2286','#d9a63c',3317); toga('c_sv','#8a6a44','#5a3c22',3318); slv('c_svs','#8a6a44','#5a3c22',3319); toga('c_pr','#a8261f','#6a1410',3320); slv('c_prs','#a8261f','#6a1410',3321)
# ---------- надгробие: D·M, венок, имя
CAPF=lambda s: font('Playfair.ttf',s,900)
def stele(n,name,silver=False,seed=1,w=720,h=1040):
    base='#9a958c' if not silver else '#d7dde4'; ln=(38,34,32) if not silver else (58,66,82); im=paint(w,h,base,seed,.16 if not silver else .05,grain=.12 if not silver else .03,hatch=.08 if not silver else .02,cell=140); d=ImageDraw.Draw(im); r=R_(seed)
    def carve(p,wd,c=ln): d.line([(x+3,y+4) for x,y in p],fill=dk(base,1.28),width=wd); wob(d,p,c,wd,r,.8)
    for q,wd in((34,9),(58,4)): carve([(q,q),(w-q,q),(w-q,h-q),(q,h-q),(q,q)],wd)
    cx,cy=w/2,286   # венок
    for i in range(22):
        a=pi_*(.5+.13)+i*(2*pi_-.26*pi_)/21; x,y=cx+118*math.cos(a),cy+118*math.sin(a); s_=1 if i%2 else -1; b=a+pi_/2+s_*.6; L=46; P=[(x,y),(x+L*.5*math.cos(b)-11*math.sin(b),y+L*.5*math.sin(b)+11*math.cos(b)),(x+L*math.cos(b),y+L*math.sin(b)),(x+L*.5*math.cos(b)+11*math.sin(b),y+L*.5*math.sin(b)-11*math.cos(b))]; d.polygon(P,fill=dk(base,.80)); wob(d,P+[P[0]],ln,4,r,.6)
    f=CAPF(110); ct(d,cx+3,cy+4,'D·M',f,dk(base,1.3)); ct(d,cx,cy,'D·M',f,ln)
    s=330 if len(name)<=2 else 190
    while CAPF(s).getlength(name)>w-150: s-=4
    y=640 if len(name)<=2 else 610; f=CAPF(s); ct(d,cx+4,y+6,name,f,dk(base,1.32)); ct(d,cx,y,name,f,(24,20,18) if not silver else (34,40,54))
    for i,yy in enumerate((800,846,892)): carve([(130+20*i,yy),(w-130-20*i,yy)],4)
    if not silver: [wob(d,[(x,y_),(x+r.uniform(-40,40),y_+r.uniform(20,60)),(x+r.uniform(-60,60),y_+r.uniform(60,130))],(60,54,50),3,r) for x,y_ in((90,90),(600,760),(120,820),(640,300))]
    save(im,n)
NM=[('you','ТЫ'),('mark','МАРК'),('luc','ЛУЦИЙ'),('gai','ГАЙ'),('kv','КВИНТ'),('tit','ТИТ'),('pub','ПУБЛИЙ'),('dom','ДОМИЦИАН')]
for i,(k,t) in enumerate(NM): stele('sl_'+k,t,False,3330+i)
stele('ss_you','ТЫ',True,3340); stele('ss_dom','ДОМИЦИАН',True,3341)
# ---------- чёрная комната
im=paint(1024,1024,'#17151b',3350,.2,grain=.1,hatch=.05,cell=200); d=ImageDraw.Draw(im); r=R_(5)
for i in range(16): x=i*64+r.uniform(-8,8); wob(d,[(x+7*math.sin(y/170+i),y) for y in range(0,1025,40)],(4,3,6),9,r); wob(d,[(x+20+7*math.sin(y/170+i),y) for y in range(0,1025,40)],(42,38,52),4,r)
save(im,'blkw')
im=paint(1024,1024,'#121016',3351,.25,grain=.05,hatch=.03,cell=170); d=ImageDraw.Draw(im); r=R_(6)
for _ in range(16): x,y=r.uniform(0,1024),r.uniform(0,1024); wob(d,[(x+i*24,y+18*math.sin(i*.6+_)+i*r.uniform(-9,9)) for i in range(r.randint(5,14))],(58,54,68),r.choice([2,3]),r)
for q in(0,512,1023): d.line([(q,0),(q,1024)],fill=(3,2,4),width=9); d.line([(0,q),(1024,q)],fill=(3,2,4),width=9)
save(im,'blkm')
# ---------- мрамор
def marb(n,base,vein,seed,k=22,wd=(2,3,5)):
    im=paint(1024,1024,base,seed,.10,grain=.03,hatch=.02,cell=260); d=ImageDraw.Draw(im); r=R_(seed)
    for _ in range(k):
        x,y=r.uniform(-200,1024),r.uniform(-100,1024); a=r.uniform(.3,.9); P=[(x,y)]
        for i in range(r.randint(8,20)): x+=34*math.cos(a)+r.uniform(-12,12); y+=34*math.sin(a)+r.uniform(-12,12); P.append((x,y))
        d.line(P,fill=dk(vein,1),width=r.choice(wd))
    return im
save(marb('mbw','#e9dfcf',(168,150,134),3352),'mbw'); save(marb('mbp','#7a2c3a',(150,84,92),3353),'mbp')
im=marb('phg','#e2d2ae',(196,170,122),3354,30); save(im,'pheng')
im=Image.new('RGB',(1024,1024)); A,B,C=marb('a','#e6dcca',(170,152,136),3355),marb('b','#8a3844',(156,92,98),3356),marb('c','#3e5a4c',(98,130,112),3357)
for i in range(4):
    for j in range(4): S=(A,B,A,C)[(i+j*2)%4] if (i+j)%2 else A; im.paste(S.crop((i*256,j*256,i*256+256,j*256+256)),(i*256,j*256))
d=ImageDraw.Draw(im); [(d.line([(q,0),(q,1024)],fill=(40,30,26),width=7),d.line([(0,q),(1024,q)],fill=(40,30,26),width=7)) for q in range(0,1025,256)]; save(im,'mbf')
# ---------- солнечные часы на полу: веер с римскими цифрами
im=marb('dl','#e6dcca',(176,158,140),3358,16).resize((2048,2048)); d=ImageDraw.Draw(im); r=R_(8); cx,cy=1024,1960; N='I II III IV V VI VII VIII IX X XI XII'.split(); GO=(150,96,24)
for R1,wd in((820,16),(1500,16),(1560,7)): d.arc([cx-R1,cy-R1,cx+R1,cy+R1],180,360,fill=GO,width=wd)
for i in range(13): a=pi_+pi_*i/12; d.line([(cx+820*math.cos(a),cy+820*math.sin(a)),(cx+1500*math.cos(a),cy+1500*math.sin(a))],fill=GO,width=11)
f=CAPF(190)
for i,t in enumerate(N):
    a=pi_+pi_*(i+.5)/12; g=Image.new('RGBA',(420,420),(0,0,0,0)); q=ImageDraw.Draw(g); ct(q,210,210,t,f,(150,24,20,255) if t=='V' else (52,34,24,255)); g=g.rotate(-math.degrees(a+pi_/2),Image.BICUBIC); im.paste(g,(int(cx+1180*math.cos(a)-210),int(cy+1180*math.sin(a)-210)),g)
save(im,'dial')
# ---------- помпейская стена
im=paint(1024,1024,'#a12a20',3360,.16,grain=.07,hatch=.06,cell=190); d=ImageDraw.Draw(im); r=R_(9); d.rectangle([0,760,1024,1024],fill=(26,20,22)); 
for x in(0,341,683,1024): d.rectangle([x-26,0,x+26,1024],fill=(30,22,24)); [wob(d,[(x+s_*30,y) for y in range(0,1025,60)],(226,176,84),5,r) for s_ in(-1,1)]
for y,c_,wd in((752,(226,176,84),10),(778,(226,176,84),4),(60,(226,176,84),7),(86,(232,214,176),4)): wob(d,[(x,y) for x in range(0,1025,60)],c_,wd,r)
for cx in(170,512,854):   # медальон с птицей
    for R1 in(74,66): d.ellipse([cx-R1,370-R1,cx+R1,370+R1],outline=(226,176,84),width=4)
    d.ellipse([cx-62,308,cx+62,432],fill=(44,60,70)); wob(d,[(cx-40,380),(cx-10,356),(cx+18,366),(cx+44,344)],(238,226,200),9,r); wob(d,[(cx-4,362),(cx-20,334),(cx+4,350)],(238,226,200),7,r)
    [wob(d,[(cx-110+i*22,560+20*math.sin(i*.9)) for i in range(11)],(214,150,66),5,r)]; [d.ellipse([cx-110+i*22-7,552+20*math.sin(i*.9),cx-110+i*22+7,566+20*math.sin(i*.9)],fill=(70,110,60)) for i in range(0,11,2)]
save(im,'pompr')
# ---------- улица: базальт, фасады инсул
im=paint(1024,1024,'#23242c',3361,.2,grain=.08,hatch=.04); d=ImageDraw.Draw(im); r=R_(10); P=[(x*128+r.uniform(-38,38)+(64 if y%2 else 0),y*128+r.uniform(-34,34)) for y in range(-1,10) for x in range(-1,10)]
px=np.array(P); yy,xx=np.mgrid[0:1024:2,0:1024:2]; D_=((xx[...,None]-px[:,0])**2+(yy[...,None]-px[:,1])**2)**.5; o=np.argsort(D_,-1); d1=np.take_along_axis(D_,o[...,:1],-1)[...,0]; d2=np.take_along_axis(D_,o[...,1:2],-1)[...,0]; id_=o[...,0]; g=np.array([r.uniform(.75,1.35) for _ in P])[id_]; e=np.clip((d2-d1)/16,0,1); im2=np.asarray(im.resize((512,512)),np.float32)*(.18+.82*e)[...,None]*g[...,None]*2.0; save(Image.fromarray(np.clip(im2,0,255).astype(np.uint8)).resize((1024,1024),Image.LANCZOS),'basal')
def insula(k,base,seed):
    w,h=1024,1280; im=paint(w,h,base,seed,.2,grain=.08,hatch=.07,dirt=.3); em=Image.new('RGB',(w,h),(0,0,0)); d=ImageDraw.Draw(im); de=ImageDraw.Draw(em); r=R_(seed)
    for j in range(4):
        y=120+j*250
        for i in range(4):
            x=130+i*255; lit=r.random()<.34; bw,bh=74,118
            d.rectangle([x-bw/2-9,y-9,x+bw/2+9,y+bh+9],fill=dk(base,.55)); d.rectangle([x-bw/2,y,x+bw/2,y+bh],fill=(255,190,96) if lit else (22,18,24)); 
            if lit: de.rectangle([x-bw/2,y,x+bw/2,y+bh],fill=(255,170,76)); [ (d.line([(x+q,y),(x+q,y+bh)],fill=(60,34,20),width=6),de.line([(x+q,y),(x+q,y+bh)],fill=(0,0,0),width=6)) for q in(-18,18)]
            for s_ in(-1,1): d.rectangle([x+s_*(bw/2+30)-20,y-6,x+s_*(bw/2+30)+20,y+bh+6],fill=(94,48,30)); [d.line([(x+s_*(bw/2+30)-18,y+t),(x+s_*(bw/2+30)+18,y+t)],fill=(52,26,18),width=4) for t in range(6,bh,16)]; rect(d,x+s_*(bw/2+30)-20,y-6,x+s_*(bw/2+30)+20,y+bh+6,r,INK,4)
        d.rectangle([0,y+186,w,y+204],fill=dk(base,.7)); wob(d,[(q,y+184) for q in range(0,w+1,60)],INK,4,r)
    d.rectangle([0,1130,w,h],fill=(96,34,28)); wob(d,[(q,1128) for q in range(0,w+1,60)],INK,6,r)
    for _ in range(5):   # отбитая штукатурка, кирпич
        x,y=r.uniform(40,900),r.uniform(40,1080); [d.rectangle([x+i*34+(17 if j%2 else 0),y+j*16,x+i*34+30+(17 if j%2 else 0),y+j*16+12],fill=dk('#a05a3a',r.uniform(.8,1.1))) for j in range(4) for i in range(r.randint(1,3))]
    save(im,'ins%d'%k); save(em,'ins%d_e'%k)
insula(0,'#c79a6a',3362); insula(1,'#b8b0a0',3363); insula(2,'#c8785a',3364)
# ---------- Колизей: ярус арок (по кругу 20 арок на 2048)
im=paint(2048,1024,'#d8c4a0',3365,.18,grain=.08,hatch=.05,dirt=.2); d=ImageDraw.Draw(im); r=R_(12)
for j in range(4):
    y0=j*256
    d.rectangle([0,y0,2048,y0+26],fill=dk('#d8c4a0',.82)); wob(d,[(q,y0+28) for q in range(0,2049,64)],INK,5,r)
    for i in range(16):
        x=64+i*128
        if j==0: d.rectangle([x-18,y0+110,x+18,y0+170],fill=(40,28,26)); rect(d,x-18,y0+110,x+18,y0+170,r,INK,4)
        else: d.rectangle([x-38,y0+110,x+38,y0+256],fill=(34,24,26)); d.pieslice([x-38,y0+72,x+38,y0+148],180,360,fill=(34,24,26)); wob(d,[(x-38,y0+256),(x-38,y0+110)]+[(x-38*math.cos(a),y0+110-38*math.sin(a)) for a in np.linspace(0,pi_,9)]+[(x+38,y0+256)],INK,5,r)
        d.rectangle([x+52,y0+30,x+76,y0+256],fill=dk('#d8c4a0',1.1)); wob(d,[(x+52,y0+30),(x+52,y0+256)],INK,3,r); wob(d,[(x+76,y0+30),(x+76,y0+256)],INK,3,r)
save(im,'colos')
# ---------- крыло мухи, плашка рулетки
im=Image.new('RGBA',(512,256),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse([6,28,506,228],fill=(206,222,236,96),outline=(30,26,30,255),width=7); r=R_(3)
for p in([(10,128),(200,70),(480,96)],[(10,128),(240,128),(500,140)],[(10,130),(200,186),(440,190)],[(200,72),(230,186)],[(340,82),(350,190)]): wob(d,p,(40,34,40,255),5,r)
save(im,'flyw'); plate('pl_dm','ДОМИЦИАН')
