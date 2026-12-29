# Рисованные текстуры финала: колесо, сукно, красный шёлк, ковёр, фраки, фасад Монте-Карло, таблички
import os,sys; H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_)
import tex; from tex import *; T=tex.T=H_+'/tex/'
def save(im,n):
    p=T+n+'.png'
    if os.path.islink(p): os.unlink(p)
    im.save(p); return im
tex.save=save
RO=lambda s: ImageFont.truetype(H_+'/fonts/RussoOne-Regular.ttf',s); PF=lambda s,w=800: font('Playfair.ttf',s,w)
dk=lambda c,k: tuple(max(0,min(255,int(v*k))) for v in (col(c) if isinstance(c,str) else c)); INK=(16,11,10)
def ct(d,x,y,t,f,c,**k): b=d.textbbox((0,0),t,font=f); d.text((x-(b[2]+b[0])/2,y-(b[3]+b[1])/2),t,font=f,fill=c,**k)
EU=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]; REDN={1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
kc=lambda n: (24,120,60) if n==0 else (200,26,24) if n in REDN else (22,18,24)
GD=(232,184,78)
# --- колесо сверху: номер i по часовой стрелке от верха
S=2048; im=Image.new('RGB',(S,S),(70,34,18)); d=ImageDraw.Draw(im); C=S/2; A=360/37
def ringseg(r0,r1,fn):
    d.ellipse([C-r1,C-r1,C+r1,C+r1],fill=(0,0,0))
    for i,n in enumerate(EU): a=-90+A*(i-.5); d.pieslice([C-r1,C-r1,C+r1,C+r1],a,a+A,fill=fn(n))
ringseg(0,1010,kc); d.ellipse([C-770]*2+[C+770]*2,fill=GD); r=760; 
for i,n in enumerate(EU): a=-90+A*(i-.5); d.pieslice([C-r,C-r,C+r,C+r],a,a+A,fill=dk(kc(n),.72))
for i in range(37):
    a=math.radians(-90+A*(i-.5)); d.line([(C+500*math.cos(a),C+500*math.sin(a)),(C+1010*math.cos(a),C+1010*math.sin(a))],fill=GD,width=9)
d.ellipse([C-1016]*2+[C+1016]*2,outline=GD,width=16); d.ellipse([C-778]*2+[C+778]*2,outline=GD,width=14)
f=font('Oswald.ttf',118,700) if os.path.exists(H_+'/fonts/Oswald.ttf') else RO(104)
for i,n in enumerate(EU):
    q=Image.new('RGBA',(220,220),(0,0,0,0)); ct(ImageDraw.Draw(q),110,110,str(n),f,(255,248,232)); q=q.rotate(-A*i,Image.BICUBIC); a=math.radians(-90+A*i); im.paste(q,(int(C+892*math.cos(a)-110),int(C+892*math.sin(a)-110)),q)
w_=paint(S,S,'#8a4a22',61,.2,hatch=.2); m=Image.new('L',(S,S),0); ImageDraw.Draw(m).ellipse([C-500]*2+[C+500]*2,fill=255); im.paste(w_,(0,0),m)
for i in range(8): a=math.radians(45*i); d.line([(C+120*math.cos(a),C+120*math.sin(a)),(C+490*math.cos(a),C+490*math.sin(a))],fill=(60,28,12),width=10)
d.ellipse([C-500]*2+[C+500]*2,outline=GD,width=18); save(im,'rwheel')
# --- сукно 1.7 x 3.6 м (низ = ближний край)
w,h=1190,2520; im=paint(w,h,'#1c6a44',62,.10,grain=.10,hatch=.10); d=ImageDraw.Draw(im); L=(238,226,190)
def rc(x0,y0,x1,y1,wd=7): d.rectangle([x0,y0,x1,y1],outline=L,width=wd)
X0,Y0=235,1000; cw,ch=240,78
for j in range(12):
    for i in range(3):
        n=j*3+i+1; x,y=X0+i*cw,Y0+j*ch; rc(x,y,x+cw,y+ch,5); d.ellipse([x+cw/2-52,y+6,x+cw/2+52,y+ch-6],fill=kc(n)); ct(d,x+cw/2,y+ch/2,str(n),RO(46),(255,248,232))
Y=Y0+12*ch+30; 
for x0,c,t in((70,(206,26,24),'КРАСНОЕ'),(610,(20,16,20),'ЧЁРНОЕ')):
    rc(x0,Y,x0+510,Y+400,9); cx,cy=x0+255,Y+170; d.polygon([(cx-225,cy),(cx,cy-140),(cx+225,cy),(cx,cy+140)],fill=c,outline=L); d.line([(cx-225,cy),(cx,cy-140),(cx+225,cy),(cx,cy+140),(cx-225,cy)],fill=L,width=8); ct(d,cx,Y+350,t,RO(70),L)
d.rectangle([24,24,w-24,h-24],outline=L,width=8); save(im,'felt_fn')
# --- красный шёлк с дамаском
im=paint(1024,1024,'#7a1420',63,.08,hatch=.10); d=ImageDraw.Draw(im)
def fleur(x,y,s,c):
    d.ellipse([x-16*s,y-60*s,x+16*s,y+20*s],fill=c); [d.pieslice([x+q*34*s-34*s,y-40*s,x+q*34*s+34*s,y+30*s],180 if q<0 else 270,270 if q<0 else 360,fill=c) for q in(-1,1)]; [d.ellipse([x+q*52*s-14*s,y-6*s,x+q*52*s+14*s,y+22*s],fill=c) for q in(-1,1)]; d.polygon([(x-26*s,y+26*s),(x+26*s,y+26*s),(x,y+80*s)],fill=c)
for j in range(-1,6):
    for i in range(-1,6): fleur(i*205+(102 if j%2 else 0),j*205+90,1.15,(152,42,40)); fleur(i*205+(102 if j%2 else 0),j*205+92,.55,(214,150,70))
save(im,'silk_fn')
im=paint(1024,1024,'#5a1018',64,.10,hatch=.14); d=ImageDraw.Draw(im)
for j in range(5):
    for i in range(5):
        x,y=i*256+(128 if j%2 else 0)-128,j*256; d.polygon([(x-118,y),(x,y-118),(x+118,y),(x,y+118)],outline=(196,140,60)); d.line([(x-118,y),(x,y-118),(x+118,y),(x,y+118),(x-118,y)],fill=(190,132,56),width=9); d.ellipse([x-34,y-34,x+34,y+34],fill=(210,156,70)); d.ellipse([x-16,y-16,x+16,y+16],fill=(90,16,24))
save(im,'carpet_fn')
# --- фрак крупье и гости
def tail(n,base,seed,vest,bow,front=True,gold=False):
    im=paint(1024,1024,base,seed,.12,hatch=.14); d=ImageDraw.Draw(im); c=512
    if front:
        d.polygon([(c-150,0),(c+150,0),(c+70,520),(c-70,520)],fill=(244,240,228),outline=INK); d.polygon([(c-118,240),(c,420),(c+118,240),(c+96,640),(c-96,640)],fill=vest,outline=INK); d.line([(c-118,240),(c,420),(c+118,240)],fill=INK,width=7)
        [d.ellipse([c-10,y,c+10,y+20],fill=GD,outline=INK,width=3) for y in(110,190,270,350)]; [d.ellipse([c-13,y,c+13,y+26],fill=GD,outline=INK,width=3) for y in(450,520,590)]
        d.polygon([(c,60),(c-84,16),(c-84,112)],fill=bow,outline=INK); d.polygon([(c,60),(c+84,16),(c+84,112)],fill=bow,outline=INK); d.rectangle([c-17,42,c+17,82],fill=dk(bow,.75),outline=INK,width=4)
        for s in(-1,1): P=[(c+s*150,0),(c+s*235,80),(c+s*180,200),(c+s*214,240),(c+s*96,640)]; d.polygon([(c+s*150,0)]+P[1:]+[(c+s*72,520)],fill=dk(base,1.7),outline=INK); d.line(P,fill=INK,width=7); gold and d.line([(x-s*10,y) for x,y in P],fill=GD,width=7)
        d.line([(c,640),(c,1024)],fill=INK,width=6)
    save(im,n)
tail('c_kr','#1c1a22',71,(178,24,26),(200,26,28),gold=True); tail('c_krs','#1c1a22',72,0,0,False)
for i,(b,v,bw) in enumerate((('#22222c',(236,230,214),(240,236,226)),('#2c3a56',(196,160,90),(120,26,30)),('#3c2a24',(110,40,40),(30,28,34)),('#2e4238',(226,216,190),(150,40,36)))): tail(f'c_g{i}',b,73+i*2,v,bw); tail(f'c_g{i}s',b,74+i*2,0,0,False)
im=paint(1024,1024,'#7a2f5e',90,.12,hatch=.14); d=ImageDraw.Draw(im); [d.ellipse([x*64+(32 if y%2 else 0)-6,y*50,x*64+(32 if y%2 else 0)+6,y*50+12],fill=(238,196,120)) for x in range(17) for y in range(21)]; save(im,'c_ldy')
# --- фасад казино
def fac(n,emi):
    w,h=2048,1024; im=paint(w,h,'#d9b98a' if not emi else '#000000',95,.10,hatch=.10) if not emi else Image.new('RGB',(w,h),(0,0,0)); d=ImageDraw.Draw(im); o=lambda c:c if not emi else (0,0,0)
    if not emi:
        for y in(60,480,540,980): d.rectangle([0,y,w,y+34],fill=(236,214,170),outline=INK,width=5)
        for i in range(17): x=i*128; d.rectangle([x-16,94,x+16,480],fill=(240,222,184),outline=INK,width=4); d.rectangle([x-16,574,x+16,980],fill=(240,222,184),outline=INK,width=4)
    for i in range(16):
        x=i*128+64
        for y0,y1 in((170,460),(640,970)):
            k=1 if (i*7+y0)%5 else .6; c=tuple(int(v*k) for v in (255,196,96)); d.rectangle([x-36,y0+36,x+36,y1],fill=c if not emi else c,outline=INK,width=6); d.pieslice([x-36,y0,x+36,y0+72],180,360,fill=c,outline=INK,width=6); 
            d.line([(x,y0),(x,y1)],fill=INK,width=6); d.line([(x-36,(y0+y1)/2),(x+36,(y0+y1)/2)],fill=INK,width=6)
    save(im,n)
fac('casino',False); fac('casino_e',True)
def plate(n,t):
    w,h=1020,215; im=Image.new('RGB',(w,h),(22,12,14)); d=ImageDraw.Draw(im); d.rounded_rectangle([8,8,w-8,h-8],18,outline=(214,40,34),width=8); s=130
    while RO(s).getlength(t)>w-110: s-=4
    ct(d,w/2,h/2-2,t,RO(s),(255,120,104)); save(im,n)
plate('pl_kr','КРУПЬЕ'); plate('pl_ty','ТЫ'); plate('pl_em','ИМПЕРАТОР')
im=Image.new('RGB',(1200,260),(40,10,12)); d=ImageDraw.Draw(im); d.rounded_rectangle([10,10,1190,250],24,outline=GD,width=12); ct(d,600,126,'CASINO',PF(190),(255,226,150)); save(im,'sg_cas')
print('ok')
