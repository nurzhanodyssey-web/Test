# Кит серии «Лифт»: лифт-машина времени, герой в худи, Страсбург 1518, танцующие, лекари, красные туфли
from pk import *
def steel(c='#8a7f7c'): return mat(tex='lfwall',rough=.38,metal=.25,spec=.6,tint=c)
# ---------------------------------------------------------------- люди
SNK='#f4f1ea'
def shoes(p,c,kind='snk'):   # перекрасить обувь: кеды или туфли
    p.shoem=mat(c,rough=.55 if kind=='snk' else .18,spec=.4 if kind=='snk' else .9,name='shoe'+c)
    for A,B,f in p.legs:
        setm(f,p.shoem)
        if kind=='snk': IK(loft([(-.004,.053,.112,2.6),(.020,.054,.114,2.6),(.024,.045,.10,2.6)],mat('#2a2a30',rough=.6),f,seg=18),.003); [IK(tube([(-.026,y,z),(.026,y,z)],.0045,mat('#d8382c',rough=.6),f),.0015) for y,z in((-.040,.066),(-.018,.074),(.004,.080))]
        else: IK(torus(.036,.007,(0,.030,.066),mat('#ffcf6a',rough=.25,metal=.8),f,n=14),.002); IK(sph(.014,(0,-.040,.066),mat('#ffcf6a',rough=.25,metal=.8),f,seg=10),.002)
def HERO(red=False,**k):   # ты: подросток из 2026 года, жёлтое худи, растрёпанные волосы
    a=dict(cloth='c_hood',sleeve='c_hoods',skin='light',hair='short',hc='#3a2218',leg='#2f4668',seed=7,brow=1.15,hands=('relax','relax'),kind='uniform',fat=.98,nose=.80,eyeR=.058,detail=False); a.update(k); p=Puppet(**a); I=p.I; r=random.Random(3)
    for i in range(12): q=-1.6+3.2*i/11; x=.135*math.sin(q); y=-.10*math.cos(q); I(tube([(x*.7,y*.3,.408),(x*1.0,y*.95,.432+r.uniform(0,.03)),(x*1.14+r.uniform(-.02,.02),y*1.32-.015,.372+r.uniform(-.02,.02))],.028,p.HM,p.head,smooth=True,taper=lambda u:1.1-.75*u),.55)
    H=mat('#c98f1c',rough=.95); I(torus(.112,.042,(0,.022,1.232),H,p.body,(.12,0,0)),.9).scale=(1.14,1.02,.85); I(sph(.105,(0,.125,1.165),H,p.body,(1.15,.55,1.0),16),.8)
    shoes(p,'#c4161c','red') if red else shoes(p,SNK); return p
def dskirt(p,tex,R=.43,z0=.24,z1=1.0,r0=.165):   # юбка до щиколоток, качается вместе с телом
    g=empty((0,0,.98),p.body); o=p.I(loft(srings([(z0-.98,R,R*.86),(z0-.90,R*1.01,R*.87),(-.42,R*.84,R*.72),(-.18,R*.62,R*.52),(-.04,r0*1.35,r0*1.10),(z1-.98,r0,r0*.80)],4),mat(tex=tex,rough=.9,bump=.2),g,seg=40,cap=False),1.1); p.sk=g; return o
def coif(p,c='#f2ead8'):   # белый чепец
    I=p.I; M=mat(c,rough=.95); I(loft(srings([(.10,.150,.070,2.4,0,.085),(.22,.174,.110,2.4,0,.052),(.32,.176,.140,2.4,0,.020),(.40,.150,.135,2.3,0,.012),(.442,.08,.08),(.448,.02,.02)],3),M,p.head,seg=30),.9); I(tube([(-.150,-.050,.10),(-.166,-.075,.24),(-.120,-.128,.375),(0,-.150,.402),(.120,-.128,.375),(.166,-.075,.24),(.150,-.050,.10)],.020,M,p.head,smooth=True),.6)
def FRAU(**k):   # первая танцовщица: рыжая, белый чепец, синее платье
    a=dict(cloth='c_fr',sleeve='c_frs',skin='pale',hair='bun',hc='#a8481c',seed=12,woman=True,kind='dress',brow=.95,hands=('open','open'),nose=.85,eyeR=.060,leg='#e8dcc4',detail=False); a.update(k); p=Puppet(**a); coif(p); dskirt(p,'sk_fr'); lips(p,'#a04038',.9); I=p.I
    for s in(-1,1): I(tube([(s*.140,-.09,.34),(s*.172,-.10,.20),(s*.158,-.09,.05),(s*.170,-.07,-.06)],.020,p.HM,p.head,smooth=True,taper=lambda u:1.15-.7*u),.5)
    for A,B,f in p.legs: setm(f,mat('#6a4026',rough=.7))
    return p
def flatcap(p,c='#7a2a26'): I=p.I; I(loft(srings([(.330,.160,.150,2.4),(.345,.215,.205,2.2),(.395,.225,.215,2.1),(.425,.15,.14),(.432,.02,.02)],3),mat(c,rough=1),p.head,(0,0,0),(-.06,.08,0),seg=30),1)
def FK(i=0,**k):   # горожане 1518 года, 8 видов
    i%=8; W=i in(1,3,6); a=[dict(cloth='c_p1',skin='tan',hc='#2a1a12',beard='mustache',leg='#5a4a3a'),dict(cloth='c_p2',skin='light',hc='#6a3a1c',leg='#e0d4bc'),dict(cloth='c_p3',skin='pale',hc='#c08a4a',leg='#6a4a34'),dict(cloth='c_p4',skin='light',hc='#3a2418',leg='#e0d4bc'),dict(cloth='c_p5',skin='tan',hc='#8a8278',hair='bald',old=True,beard='big',leg='#4a3a4a'),dict(cloth='c_p6',skin='light',hc='#7a4a24',leg='#8a3a2c',beard='big'),dict(cloth='c_fr',skin='tan',hc='#201410',leg='#e0d4bc'),dict(cloth='c_p3',skin='tan',hc='#4a2c1a',leg='#7a6a4a')][i].copy()
    a.setdefault('hair','bun' if W else 'short'); a.update(sleeve=a['cloth']+'s',seed=20+i,woman=W,kind='dress' if W else 'coat',brow=(1.2,.85,1.0,.8,1.4,1.3,.9,1.1)[i],hands=('open','open'),fat=(1.05,1.05,.88,.98,1.0,1.18,1.12,.94)[i],nose=(1.2,.85,1.05,.8,1.4,1.2,.95,1.1)[i],eyeR=.055,detail=not W); a.update(k); p=Puppet(**a)
    if W: dskirt(p,('','sk_a','','sk_b','','','sk_c')[i],R=.43*(1.08 if i==6 else 1)); lips(p,'#a04a3c',.9)
    if i==3: coif(p,'#efe4cc')
    if i==1: coif(p,'#e8d2a0')
    if i in(0,5): flatcap(p,('#50703c','','','','','#7a2a26')[i])
    if i==7: strawhat(p) if 'straw' else None
    for A,B,f in p.legs: setm(f,mat('#5a3622',rough=.75))
    return p
def DR(i=0,**k):   # лекари: длинные мантии, чёрные шапочки, колба
    a=dict(cloth=('c_md','c_md2','c_md')[i%3],sleeve=('c_mds','c_md2s','c_mds')[i%3],skin=('pale','light','tan')[i%3],hair='grey' if i==1 else 'short',hc=('#d8d4cc','#e8e4dc','#8a8278')[i%3],beard=('big','mustache',None)[i%3],old=True,seed=40+i,brow=1.35,hands=('hold','relax'),kind='dress',nose=(1.45,1.2,1.35)[i%3],fat=(.95,1.25,1.02)[i%3],headw=(.96,1.1,1.0)[i%3],glasses=i==2,leg='#1a181c'); a.update(k); p=Puppet(**a); I=p.I
    I(loft(srings([(.300,.166,.152,2.4),(.36,.172,.158,2.4),(.44,.150,.140,2.3),(.475,.08,.08),(.480,.02,.02)],3),mat(('#1c1a20','#5c161c','#1c1a20')[i%3],rough=.95),p.head,seg=28),1); I(torus(.150,.045,(0,-.004,1.215),mat('#6a4a34',tex='fur',rough=1,bump=.6),p.body),.9).scale=(1.25,.92,.8)
    if i==0: I(loft(srings([(-.20,.02,.015),(-.10,.075,.045),(.03,.120,.060),(.075,.112,.03)],3),p.HM,p.head,(0,p.front(.04)+.035,0),seg=18),.8)
    return p
def flask(par=None,loc=(0,0,0),c='#e8b020'): g=empty(loc,par); IK(sph(.075,(0,0,0),mat(c,rough=.05,spec=1,emit=.25,ecol=c),g,seg=18),.004); IK(cyl(.022,.12,(0,0,.11),mat('#dff0ea',rough=.05,spec=1),g,seg=12),.003); return g
# ---------------------------------------------------------------- танец
def dance(p,t,ph=0,rate=2.15,amp=1.0,look=(0,0),lid=.10,sad=1,arms=1,lean=0,yaw=0,hop=1,**k):   # ноги живут своей жизнью, тело едва поспевает
    s=p.seed; c=t*rate+ph; f=c%1; i=int(math.floor(c)); b=.085*amp*hop*abs(math.sin(c*pi)); sd=1 if i%2 else -1
    kick=math.sin(f*pi); lx=rx=.02; ly=ry=0; lz=rz=0
    if sd>0: rz=(.26*kick)*amp; ry=-.30*kick*amp; rx=.10*kick; lz=max(0,b*.55)
    else: lz=(.26*kick)*amp; ly=-.30*kick*amp; lx=-.10*kick; rz=max(0,b*.55)
    if hasattr(p,'sk'): rx=lx=.02; ly*=.55; ry*=.55; rz*=.62; lz*=.62
    p.stand(lx-.02,ly,rx+.02,ry,lz,rz,hip=.735+b); w=math.sin(c*pi); w2=math.sin(c*pi*.5+s)
    p.L=V((-.46-.08*w2,-.18-.08*w,1.22+arms*(.26*w+.10*w2))); p.R=V((.46+.08*w2,-.18+.08*w,1.22+arms*(-.26*w+.10*w2))); p.eh=[V((-.4,.6,-.8)),V((.4,.6,-.8))]
    p.live(t,look,lid,k=.6,brow=.55*sad,anger=-.75*sad,yaw=yaw+.18*w2,pitch=.05+.06*math.cos(c*2*pi),roll=.16*w,lean=lean+.03,side=.10*w*amp,twist=.22*w2*amp,dz=b-.025,**k); p.face(smile=-.7*sad,open=.32+.20*math.sin(t*3+s),w=.85)
    if hasattr(p,'sk'): p.sk.rotation_euler=(.10*math.sin(c*pi+1),-.20*w*amp,.10*w2)
    return b
def tears(p,n=2):   # дорожки слёз и катящиеся капли
    M=mat('#cfeaff',rough=.04,spec=1,emit=.35,ecol='#bfe4ff'); f=p.front; D=[]
    for s in(-1,1): tube([(s*.062,f(z,.062)-.0035,z) for z in(.200,.175,.150,.120,.090)],.0045,M,p.head,smooth=True); D+=[(sph(.0105,(0,0,0),M,p.head,(1,.6,1.35),10),s,j/n) for j in range(n)]
    def u(t):
        for o,s,q0 in D: q=(t*.85+q0+.3*(s>0))%1; z=.205-.15*q*q-.02*q; o.location=(s*.062,f(max(.03,z),.062)-.006,z); o.scale=(cl(q*6),.6*cl(q*6),1.35*cl(q*6))
    return u
class Crowd:   # толпа: N кукол-образцов танцуют каждый в своём такте, остальное — копии
    def __init__(s,idx=(0,1,2,3,4,5,6,7),line=.009,rate=2.15): s.P=[FK(i,line=line) for i in idx]; s.G=[group(p.root) for p in s.P]; s.rate=rate; s.I=[]
    def put(s,j,x,y,yaw=0,sc=1): o=ginst(s.G[j%len(s.G)],(x,y,0),(0,0,yaw),sc); s.I.append((o,x,y,yaw,j)); return o
    def ring(s,n,r0,r1,seed=1,skip=lambda x,y:False,dmin=.75,cx=0,cy=0):
        R=random.Random(seed); Q=[]; z=0
        while len(Q)<n and z<n*60:
            z+=1; a=R.random()*2*pi; q=math.sqrt(R.uniform(r0*r0,r1*r1)); x,y=cx+q*math.cos(a),cy+q*math.sin(a)
            if skip(x,y) or any((x-u)**2+(y-v)**2<dmin*dmin for u,v in Q): continue
            Q.append((x,y)); s.put(R.randrange(99),x,y,R.uniform(-1.2,1.2),R.uniform(.92,1.06))
    def u(s,t,amp=1,turn=.5,**k):
        for i,p in enumerate(s.P): dance(p,t,i*.37,s.rate*(1+.03*((i*5)%3-1)),amp,look=(.3*math.sin(i*2.1),-.25),**k)
        for o,x,y,a,j in s.I: o.rotation_euler=(0,0,a+turn*math.sin(t*.9+j*1.3)); o.location=(x+.10*math.sin(t*1.7+j),y+.08*math.cos(t*1.4+j*2),0)
# ---------------------------------------------------------------- лифт: двери к -Y, внутри 1.8×1.6×2.45
class Lift:
    def __init__(s,loc=(0,0,0),yaw=0,inside=True,w=1.8,d=1.6,h=2.45,shell=False,power=46,front=True,back=True,bx=.36,bz=2.08):
        s.g=g=empty(loc,None,(0,0,yaw)); W=steel(); K=mat('#2a2426',rough=.35,metal=.6); s.w,s.d,s.h=w,d,h; t=.08; dw=.56
        back and box((w+.16,t,h),(0,d/2+t/2,h/2),W,0,parent=g,uv=.55); [box((t,d,h),(q*(w/2+t/2),0,h/2),W,0,parent=g,uv=.55) for q in(-1,1)]; box((w+.16,d+.16,t),(0,0,h+t/2),mat('#3a3234',rough=.6),0,parent=g); box((w+.16,d+.16,t),(0,0,-t/2),mat('#4a3a3a',tex='tiles_ch',rough=.25,tint='#8a5a58'),0,parent=g,uv=1.1)
        back and [IK(box((w,.05,.08),(0,d/2-.03,z),K,.01,parent=g),.004) for z in(.06,1.0)]; [IK(box((.05,d-.1,.08),(q*(w/2-.03),0,z),K,.01,parent=g),.004) for q in(-1,1) for z in(.06,1.0)]
        back and IK(tube([(-w/2+.15,d/2-.10,1.0),(w/2-.15,d/2-.10,1.0)],.022,mat('#d8cfc4',rough=.2,metal=.9),g),.005)
        if front:
            fw=(w-2*dw)/2; [IK(box((fw+.08,.10,h),(q*(dw+fw/2+.04),-d/2-.02,h/2),W,.01,parent=g,uv=.55),.006) for q in(-1,1)]; IK(box((w+.16,.10,h-2.05),(0,-d/2-.02,2.05+(h-2.05)/2),W,.01,parent=g,uv=.55),.006)
            s.D=[]; DM=mat(tex='lfwall',rough=.30,metal=.35,spec=.7,tint='#b8a09a')
            for q in(-1,1): o=empty((q*dw/2,-d/2+.045,0),g); IK(box((dw,.045,2.06),(0,0,1.03),DM,.006,parent=o,uv=.9),.005); IK(box((.02,.05,2.06),(-q*(dw/2-.008),0,1.03),mat('#0e0c0e',rough=.9),0,parent=o),.0); s.D.append((o,q))
            IK(box((dw*2,.16,.03),(0,-d/2-.02,.0),mat('#c8a860',rough=.3,metal=.8),.005,parent=g),.004)
            s.panel=IK(box((.24,.03,.56),(dw+fw/2+.01,-d/2+.055,1.28),mat('#1c181a',rough=.5),.01,parent=g),.004); plane(.21,.47,(dw+fw/2+.01,-d/2+.074,1.28),mat(tex='btns',rough=.5,emit=2.2,ecol='#000',etex='btns_e'),(0,0,pi),g)
        s.mled=emat('#ffffff',2.4,tex='yr_2026').copy(); 
        def disp(loc,yaw,sc=1): e=empty(loc,g,(0,0,yaw)); e.scale=(sc,)*3; IK(box((.66,.06,.30),(0,.02,0),K,.015,parent=e),.006); plane(.58,.242,(0,-.014,0),s.mled,parent=e)
        back and disp((bx,d/2-.06,bz),0,1.15); disp((0,-d/2+.10,2.24),pi,.95); disp((0,-d/2-.12,2.28),0,1.05)
        s.lm=emat('#fff0dc',7).copy(); [IK(box((.60,.16,.03),(0,y,h-.03),K,.006,parent=g),.004) for y in(-.45,.45)]; [plane(.54,.11,(0,y,h-.048),s.lm,(pi/2,0,0),g) for y in(-.45,.45)]
        s.sp=empty((0,0,h-.02),g); IK(cyl(.17,.03,(0,0,-.01),K,s.sp,seg=28,bev=.006),.005); s.cone=IK(cyl(.12,.012,(0,0,-.030),mat('#120e10',rough=.8),s.sp,seg=24),.002); [cyl(.008,.004,(q*math.cos(a),q*math.sin(a),-.038),mat('#c8b8a8',rough=.4,metal=.6),s.sp,seg=6) for q,n in((.035,6),(.07,11),(.103,16)) for a in[2*pi*j/n for j in range(n)]]
        s.L=light('AREA',(0,0,h-.12),power,'#ffe8cc',.9,(0,0,0),parent=g); s.L.rotation_euler=(0,0,0); s.P=power; s.R=light('POINT',(0,d/2-.30,2.05),0,'#ff2a18',.12,parent=g); s.yr=None
        if shell: M=mat('#4a3c3c',tex='lfwall',rough=.5,metal=.3,tint='#8a6a66'); [IK(box((.10,d+.3,h+.3),(q*(w/2+.17),0,h/2),M,.02,parent=g,uv=.5),.012) for q in(-1,1)]; IK(box((w+.5,d+.36,.14),(0,0,h+.16),M,.02,parent=g),.012); IK(cyl(.05,14,(0,0,h+7.2),K,g,seg=8),.01)
    def doors(s,k): [setattr(o,'location',(q*(.28+.55*k),o.location.y,0)) for o,q in s.D]   # k: 0 закрыто, 1 открыто
    def year(s,y):
        n='yr_%s'%y
        if n!=s.yr: s.yr=n; s.mled.node_tree.nodes['TEX'].image=image(n)
    def lit(s,k,red=0): s.L.data.energy=s.P*k; s.lm.node_tree.nodes['EM'].inputs[1].default_value=7*k+.03; s.R.data.energy=red
YRS=[2026,2019,2003,1987,1969,1953,1945,1937,1929,1921,1916,1912,1880,1840,1815,1793,1760,1720,1690,1666,1644,1612,1590,1571,1553,1540,1530,1524,1520,1519,1518]
# ---------------------------------------------------------------- Страсбург
def fhouse(k,w=5.0,d=5.4,h=6.4,e=0):   # фахверк с крутой крышей, щипцом на улицу
    g=empty(); n='fw%d'%(k%4); M=mat(tex=n,rough=.92,emit=e,ecol='#000',etex=n+'_e',bump=.05) if e else mat(tex=n,rough=.92,bump=.05); W=mat(tex='wood_dark',rough=.85); R_=mat(tex='rooft',rough=.85,bump=.3)
    IK(box((w,d,h),(0,0,h/2),M,0,parent=g,fit=True),.03); IK(box((w+.24,.3,.16),(0,-d/2-.05,h*.66),W,.02,parent=g),.014); H=3.6; IK(prism([(-w/2,0),(w/2,0),(0,H)],d-.1,mat(tex=n+'g',rough=.92),g,(0,0,h)),.03)
    for s in(-1,1): L=math.hypot(w/2+.45,H*(w/2+.45)/(w/2)); a=math.atan2(H,w/2); IK(box((L,d+.9,.12),(s*(w/4+.10),-.05,h+H/2-.10),R_,.0,(0,s*a,0),g,uv=.32),.03)
    IK(box((.55,.55,1.7),(w*.24,.9,h+H*.72),mat('#8a5a44',tex='concrete',rough=1,tint='#c08a70'),.02,parent=g),.02); return group(g)
def cathedral(loc=(0,0,0),s=1):   # один шпиль, как у Страсбургского собора
    g=empty(loc); g.scale=(s,)*3; M=mat(tex='dom',rough=.95,tint='#d8c4bc'); IK(box((15,9,17),(0,5,8.5),M,0,parent=g,fit=True),.10); IK(box((5.4,5.4,27),(-4.8,0,13.5),M,0,parent=g,uv=.07),.10); IK(box((5.4,5.4,20),(4.8,0,10),M,0,parent=g,uv=.07),.10); IK(box((4.4,5,20),(0,.4,10),M,0,parent=g,uv=.07),.10); S_=mat('#a8705c',rough=.95)
    IK(loft([(27,2.6,2.6,2),(32,1.9,1.9,2),(38,1.0,1.0,2),(45,.08,.08,2)],S_,g,(-4.8,0,0),seg=8),.09); [IK(loft([(q,.5,.5),(q+4.5,.03,.03)],S_,g,(x,y,0),seg=6),.05) for x,y,q in((-7.2,-2.4,27),(-2.4,-2.4,27),(2.4,-2.4,20),(7.2,-2.4,20))]; torus(1.9,.22,(0,-2.2,12.2),mat('#d8a890',rough=.9),g,(pi/2,0,0)); disc(1.8,(0,-2.18,12.2),mat('#2c3a5c',rough=.4),g); [tube([(0,-2.25,12.2),(1.8*math.cos(a),-2.25,12.2+1.8*math.sin(a))],.07,mat('#d8a890'),g) for a in np_(0,2*pi,13)[:-1]]
    IK(prism([(-1.4,0),(-1.4,3),(0,5),(1.4,3),(1.4,0)],.3,mat('#2a1c1c',rough=.9),g,(0,-2.2,0)),.06); return g
def fstreet(y0=-4,n=5,half=3.0,gap=5.3,e=0,seed=0):
    C=[fhouse(k,e=e) for k in range(4)]
    for i in range(n):
        for s in(-1,1): ginst(C[(i*2+(s>0)+seed)%4],(s*(half+2.7),y0+i*gap,0),(0,0,-s*pi/2))
    return C
def dsky(k=1.0,sun=(3,7,-5),c='#ffd9a0',p=3.0): sky_grad('#f6d9a4','#7fa8d0',1.25*k,0,.5); light('SUN',(0,0,20),p*k,c,.03,sun); light('SUN',(0,0,20),.5*k,'#9ab8ff',.4,(-5,5,3)); fast()
def cobb(w=70,d=110,loc=(0,20,0)): return floor(w,d,mat(tex='cob18',rough=.85,bump=.5),loc,.42)
def day(k=1,sun=(3,7,-5),st=True,half=3.0,dom=True,seed=0,y0=-1,n=5): dsky(k,sun); cobb(); st and fstreet(y0,n,half,seed=seed); dom and cathedral((2.0,34,0),1.0)
def nightc(k=1,half=3.0,y0=-1,n=5,seed=0,moonp=(-7,50,26),dom=True): sky_grad('#2c4478','#0a1230',.75*k,0,.45); light('SUN',(0,0,20),1.2*k,'#9db9ff',.04,(6,6,3)); fast(); cobb(); fstreet(y0,n,half,e=2.4,seed=seed); dom and cathedral((2.0,34,0),1.0); moon(moonp,2.6)
def slipper(par=None,loc=(0,0,0),yaw=0,s=1.0,c='#d0161e'):   # красная туфля с золотой пряжкой, носком к -Y
    g=empty(loc,par,(0,0,yaw)); g.scale=(s,)*3; M=mat(c,rough=.14,spec=1); IK(loft(srings([(0,.044,.112,2.5),(.018,.050,.120,2.5),(.045,.046,.104,2.4,0,.010),(.070,.036,.060,2.2,0,.042)],3),M,g,seg=26),.004); cyl(.030,.006,(0,.046,.0735),mat('#1a0608',rough=1),g,seg=16).scale=(1,1.5,1); G=GOLD(.25); IK(torus(.021,.0055,(0,-.026,.060),G,g,(.35,0,0),n=16),.002); IK(box((.036,.040,.034),(0,.088,.017),M,.006,parent=g),.003); return g
def drumk(par=None,loc=(0,0,0),r=.24,h=.34): g=empty(loc,par); IK(cyl(r,h,(0,0,0),mat('#a83028',rough=.6),g,seg=26),.007); [IK(torus(r+.006,.016,(0,0,z),mat('#e2b64a',rough=.5),g),.004) for z in(-h/2+.02,h/2-.02)]; IK(cyl(r-.006,.02,(0,0,h/2),mat('#f0e2c0',rough=.8),g,seg=26),.004); tube([(r*1.01*math.cos(a),r*1.01*math.sin(a),(h/2-.03)*(1 if i%2 else -1)) for i,a in enumerate(np_(0,2*pi,17))],.006,mat('#f2ead8'),g); return g
