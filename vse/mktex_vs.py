# Рисованные текстуры серии «Сбежали все»: худи, обои, окно, экраны телефона, приказ, кружка, плита в двери, портреты прошлых «ты»
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
from tex import *
import tex; T=tex.T=H_+'/tex/'; import numpy as np; pi_=math.pi
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)
    im.save(p); return im
tex.save=save; R_=random.Random; INK=(16,11,10)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c))
_p=open(H_+'/../pavel/mktex_pv.py').read(); exec(_p[_p.index('RO=lambda'):_p.index('dk=lambda')]); exec(_p[_p.index('def ct('):_p.index('_m=open')]); exec(_p[_p.index('def plate('):_p.index("plate('pl_pa'")])
_t=open([H_+'/../timur/'+f for f in os.listdir(H_+'/../timur') if f.startswith('mktex')][0]).read(); i=_t.index('def script('); exec(_t[i:_t.index('\n',_t.index('\n',i)+1)] if 0 else _t[i:_t.index('\ndef ',i+5)].split('\n# ')[0])
MO=lambda s,w=900: font('Montserrat.ttf',s,w)
# ---------- худи: карман, шнурки, капсула на груди
def hoodie(n,base,seed):
    w=h=1024; im=paint(w,h,base,seed,.09,grain=.07,hatch=.10); d=ImageDraw.Draw(im); r=R_(seed); K=dk(base,.30); cx=512
    for i in range(18): x=r.uniform(0,w); p=[(x+9*math.sin(y/120+i),y) for y in range(int(h*r.uniform(.2,.6)),h-90,30)]; len(p)>1 and d.line(p,fill=dk(base,.66),width=r.choice([3,5]))
    P=[(cx-120,560),(cx+120,560),(cx+190,790),(cx-190,790)]; d.polygon(P,fill=dk(base,.92)); wob(d,P+[P[0]],K,6,r)
    d.rectangle([0,860,w,1024],fill=dk(base,.80)); [d.line([(x,866),(x,1020)],fill=dk(base,.58),width=5) for x in range(0,w,22)]; wob(d,[(x,858) for x in range(0,w+1,50)],K,6,r)
    d.rounded_rectangle([cx-62,250,cx+62,470],56,fill=(250,238,222),outline=INK,width=8); d.rectangle([cx-62,250,cx+62,292],fill=(214,40,34),outline=INK,width=6); d.rectangle([cx-62,432,cx+62,470],fill=(214,40,34),outline=INK,width=6); ct(d,cx,362,'?',RO(110),(214,40,34))
    save(im,n)
hoodie('c_hd','#e9b02c',4001); im=paint(512,512,'#e9b02c',4002,.09,grain=.07,hatch=.10); d=ImageDraw.Draw(im); r=R_(2); d.rectangle([0,430,512,512],fill=dk('#e9b02c',.8)); [d.line([(x,434),(x,510)],fill=dk('#e9b02c',.58),width=5) for x in range(0,512,24)]; [wob(d,[(x+8*math.sin(y/50+i),y) for y in range(0,420,30)],dk('#e9b02c',.68),4,r) for i,x in enumerate(range(30,512,90))]; save(im,'c_hds')
# ---------- стены
def wallv(n,base,line,seed,kind='stripe',low=None):
    im=paint(1024,1024,base,seed,.10,grain=.05,hatch=.06,cell=220); d=ImageDraw.Draw(im); r=R_(seed)
    if kind=='stripe':
        for i in range(8): x=i*128; d.rectangle([x,0,x+56,1024],fill=None); wob(d,[(x+6*math.sin(y/150+i),y) for y in range(0,1025,40)],col(line),5,r); wob(d,[(x+18+6*math.sin(y/150+i),y) for y in range(0,1025,40)],dk(line,.85),3,r)
    if kind=='star':
        for i in range(8):
            for j in range(8): x,y=i*128+(64 if j%2 else 0)+20,j*128+40; q=13 if (i+j)%3 else 22; d.polygon([(x+(q if k%2==0 else q*.42)*math.sin(k*pi_/5),y-(q if k%2==0 else q*.42)*math.cos(k*pi_/5)) for k in range(10)],fill=col(line))
    if kind=='tile':
        for j in range(16):
            for i in range(8): x=i*128+(64 if j%2 else 0); d.rectangle([x+4,j*64+4,x+124,j*64+60],fill=dk(base,r.uniform(.88,1.10)),outline=dk(base,.62),width=3); d.rectangle([x-124,j*64+4,x-4,j*64+60],outline=dk(base,.62),width=3) if i==0 else None; r.random()<.2 and d.line([(x+16,j*64+16),(x+50,j*64+16)],fill=dk(base,1.2),width=4)
    save(im,n)
wallv('v_hall','#8b93a8','#a7b0c4',4010); wallv('v_bed','#46598a','#e8d38a',4011,'star'); wallv('v_kit','#d8d3c4','#fff',4012,'tile'); wallv('v_low','#39445e','#4c5876',4013)
planks('v_lam','#a8835a',4014,7)
# ---------- ночной город в окне
im=Image.new('RGB',(1024,1280)); a=np.linspace(0,1,1280)[:,None,None]; g=np.array([[[16,22,58]]])*(1-a)+np.array([[[96,74,132]]])*a; im=Image.fromarray(np.broadcast_to(g,(1280,1024,3)).astype(np.uint8).copy()); d=ImageDraw.Draw(im); r=R_(5)
[d.ellipse([x,y,x+q,y+q],fill=(230,236,255)) for x,y,q in((r.uniform(0,1024),r.uniform(0,620),r.choice([3,4,6])) for _ in range(70))]; d.ellipse([660,120,860,320],fill=(248,240,206),outline=INK,width=7); [d.ellipse([x-q,y-q,x+q,y+q],fill=(222,212,176)) for x,y,q in((720,190,22),(790,250,16),(770,170,10))]
for j,(c,y0) in enumerate((('#2c2c5c',560),('#1a1a3c',720))):
    x=-30
    while x<1024:
        w=r.randint(110,200); h=y0+r.randint(-120,130); d.rectangle([x,h,x+w,1280],fill=col(c),outline=INK,width=6)
        for yy in range(h+30,1260,58):
            for xx in range(x+20,x+w-30,44): d.rectangle([xx,yy,xx+22,yy+32],fill=(255,202,104) if r.random()<.26 else dk(c,.7))
        x+=w+r.randint(-8,24)
save(im,'v_win')
# ---------- экраны телефона 9:19
def scr(bg): im=Image.new('RGB',(720,1520),bg); return im,ImageDraw.Draw(im)
def batt(d,x,y,pc,s=1,c=(255,255,255)):
    q=(255,48,40) if pc<=10 else c; d.rounded_rectangle([x,y,x+64*s,y+32*s],8,outline=c,width=int(4*s)); d.rectangle([x+66*s,y+10*s,x+71*s,y+22*s],fill=c); d.rectangle([x+7*s,y+7*s,x+7*s+50*s*max(.10,pc/100),y+25*s],fill=q)
im,d=scr((14,16,40)); a=np.asarray(im).astype(np.float32); yy=np.linspace(0,1,1520)[:,None,None]; a=a*(1-yy)+np.array([[[92,40,120]]])*yy; im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im); ct(d,360,430,'03:00',MO(230),(255,255,255)); ct(d,360,590,'НОЧЬ',MO(64,600),(214,206,236)); batt(d,590,60,9,1.4); save(im,'ph_lock')
im,d=scr((8,8,10)); d.rounded_rectangle([90,250,630,1130],40,fill=(60,14,18),outline=(214,40,34),width=10); [d.rounded_rectangle([140+i*160,420,260+i*160,900],50,fill=(28,18,22),outline=(230,220,220),width=6) for i in range(3)]; ct(d,360,1220,'СБЕЖАЛИ ВСЕ',MO(76),(255,255,255)); save(im,'ph_feed')
im,d=scr((4,4,5)); d.rounded_rectangle([130,610,540,850],40,outline=(255,255,255),width=18); d.rectangle([548,690,580,770],fill=(255,255,255)); d.rounded_rectangle([160,640,196,820],14,fill=(255,40,34)); ct(d,350,980,'1 %',MO(190),(255,48,40)); save(im,'ph_low')
# ---------- приказ, кружка, будильник, коврик, плита в двери
im=paint(1000,1414,'#f4f1e6',4020,.03,grain=.02,hatch=.01); d=ImageDraw.Draw(im); r=R_(6); ct(d,500,180,'ПРИКАЗЪ',font('Playfair.ttf',150,900),(26,24,34)); wob(d,[(140,290),(860,290)],(26,24,34),7,r); wob(d,[(140,306),(860,306)],(26,24,34),3,r)
for y in(390,460): x=150; [ (wob(d,[(x+i*46+q*7,y+8*math.sin(q*2.2+i)) for q in range(6)],(60,58,74),4,r)) for i in range(15)]
ct(d,500,650,'ОТКРЫТЬ',RO(158),(196,24,24)); ct(d,500,820,'ДВЕРЬ',RO(196),(196,24,24)); x,y=230,1150; d.ellipse([x-92,y-92,x+92,y+92],fill=(170,26,26),outline=INK,width=6); ct(d,x,y,'П',font('Playfair.ttf',110,900),(240,150,130)); ct(d,620,1130,'Павелъ',font('MarckScript-Regular.ttf',190),(30,40,110)); wob(d,[(380,1230),(520,1262),(700,1226),(880,1250)],(30,40,110),7,r); save(im,'ord_v')
im=paint(2048,700,'#f3efe6',4021,.04,grain=.02,hatch=.02); d=ImageDraw.Draw(im); 
for k in(0,1,2):
    x=k*1024; ct(d,x-250,250,'Я',MO(230),(26,22,26)); s=11; H=[(16*math.sin(t)**3*s,-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*s) for t in np.linspace(0,2*pi_,50)]; d.polygon([(x+20+a,250+b) for a,b in H],fill=(222,36,34)); d.line([(x+20+a,250+b) for a,b in H],fill=INK,width=10); ct(d,x,500,'КОФЕ',MO(210),(26,22,26))
save(im,'mug_v')
im=Image.new('RGB',(900,420),(14,10,12)); d=ImageDraw.Draw(im); SG={'0':'abcdef','3':'abgcd'}
def seg(d,x,y,c,on,s=1):
    L,W=110*s,26*s; G={'a':(x,y,1),'g':(x,y+L+W*.4,1),'d':(x,y+2*L+W*.8,1),'f':(x-W*.5,y+W*.4,0),'b':(x+L-W*.5+W*.4,y+W*.4,0),'e':(x-W*.5,y+L+W*.9,0),'c':(x+L-W*.5+W*.4,y+L+W*.9,0)}
    for k,(a,b,h_) in G.items(): d.rounded_rectangle([a+W*.3,b,a+L-W*.1,b+W] if h_ else [a,b+W*.6,a+W,b+L-W*.1],8,fill=on if k in SG[c] else (44,14,16))
[seg(d,x,66,c,(255,56,40)) for x,c in((80,'0'),(262,'3'),(516,'0'),(698,'0'))]; [d.ellipse([428,y,460,y+32],fill=(255,56,40)) for y in(150,250)]; save(im,'clk_v')
im=paint(900,2050,'#24604a',4022,.26,cell=260,hatch=.08); d=ImageDraw.Draw(im); r=R_(7); C_=(176,226,184)
for _ in range(20): x,y=r.random()*900,r.random()*2050; p=[(x,y)]; [p.append((p[-1][0]+r.gauss(0,50),p[-1][1]+r.uniform(20,90))) for _ in range(8)]; d.line(p,fill=dk('#24604a',r.choice([1.6,.5])),width=4)
for q,w_ in((26,12),(128,8)): d.rectangle([q,q,900-q,2050-q],outline=C_,width=w_)
for y in range(170,1930,108): [d.polygon([(x-24,y),(x,y-36),(x+24,y),(x,y+36)],outline=C_,width=5) for x in(77,823)]
[script(d,180,y,720,110,C_,r,13) for y in range(300,1840,210)]; save(im,'jdoor')
im=paint(1024,512,'#5a4438',4023,.12,grain=.12,hatch=.12); d=ImageDraw.Draw(im); d.rectangle([26,26,998,486],outline=(214,190,150),width=12); ct(d,512,250,'НЕТ ДОМА',RO(150),(226,204,166)); save(im,'mat_v')
plate('pl_out','СБЕЖАЛ'); plate('pl_out2','ПУСТО')
# ---------- мои прошлые жизни в рамках
def port_(n,ep,sh,q,box):
    p=H_+f'/../{ep}/frames/{sh}'; F=sorted(f for f in os.listdir(p) if f[0]!='t'); im=Image.open(p+'/'+F[int(q*(len(F)-1))]).convert('RGB'); W,H=im.size; im=im.crop([int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)]).resize((420,520),Image.LANCZOS); im=Image.eval(im,lambda v:min(255,int((v/255)**.72*255))); save(im,n)
port_('me_nb','napo','you',.3,(.18,.22,.88,.71)); port_('me_pv','pavel','sleep',.8,(.12,.22,.84,.72)); port_('me_tm','timur','laugh',.3,(.16,.26,.92,.79)); port_('me_dm','domi','eat',.8,(.14,.28,.86,.78)); port_('me_mu','murad','grab',.3,(.16,.28,.84,.76)); port_('me_dg','haiti','white2',.8,(.08,.05,.94,.66)); port_('me_an','anna','you',.8,(.32,.30,.84,.68))

# одеяло: клетка
im=paint(1024,1024,'#c8463a',4030,.08,hatch=.08); d=ImageDraw.Draw(im); r=R_(8)
for i in range(8):
    for j in range(8):
        if (i+j)%2: d.rectangle([i*128,j*128,i*128+128,j*128+128],fill=dk('#e8dcc4',r.uniform(.94,1.04)))
        rect(d,i*128,j*128,i*128+128,j*128+128,r,dk('#5a1c18',1),4)
save(im,'v_quilt')

# ---------- экран публикации: 30 состояний (кнопка, полоска, готово)
def upl():
    import glob
    f=(sorted(glob.glob(H_+'/frames/h1/00[0-9][0-9].jpg')) or ['/tmp/claude-0/s/085225082230/scratchpad/bl/tm/h_h1_50.jpg'])[0]; th=Image.open(f).convert('RGB'); w,h=th.size; th=th.resize((500,889),Image.LANCZOS)
    for i in range(30):
        im,d=scr((18,16,24)); batt(d,600,44,1,1.3); d.text((44,40),'03:07',font=MO(44,800),fill=(255,255,255)); m_=Image.new('L',(500,889),0); ImageDraw.Draw(m_).rounded_rectangle([0,0,499,888],46,fill=255); im.paste(th,(110,130),m_); d=ImageDraw.Draw(im); d.rounded_rectangle([110,130,609,1018],46,outline=(255,255,255),width=7); f_=MO(84); [d.text((360,y),t,font=f_,fill=(255,255,255) if t=='НЕ' else (255,48,40),stroke_width=9,stroke_fill=(10,6,8),anchor='mm') for t,y in(('НЕ',850),('ЛИСТАЙ',940))]
        if i==0: d.rounded_rectangle([60,1130,660,1310],60,fill=(236,40,34)); ct(d,360,1218,'ВЫЛОЖИТЬ',MO(82),(255,255,255))
        elif i<29:
            k=(i-1)/27; ct(d,360,1120,'ВЫКЛАДЫВАЮ...',MO(58,800),(255,255,255)); d.rounded_rectangle([60,1180,660,1256],38,fill=(58,54,70)); d.rounded_rectangle([60,1180,60+max(76,600*k),1256],38,fill=(236,40,34)); ct(d,360,1350,f'{int(100*k)} %',MO(110),(255,255,255))
        else: d.rounded_rectangle([60,1130,660,1310],60,fill=(40,170,84)); ct(d,360,1218,'ГОТОВО',MO(100),(255,255,255))
        save(im,'up_%02d'%i)
upl()
