# Кит «Казино Монте-Карло»: колесо с шариком, стол, зал, крупье, гости, злодеи, фишки, кольца, домик, фасад
from hh import *
EU=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26]
GLD=lambda r=.22: mat('#dca63e',rough=r,metal=.75)
TZ=.86; WC=(0,1.05,TZ); RED_=V((-.386,-1.29,TZ)); BLK_=V((.386,-1.29,TZ))
def lathe(R,m,par,uv,n=74,ik_=0):   # тело вращения с плоской развёрткой сверху
    vs=[];fs=[];us=[]
    for r,z in R: vs+=[(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z) for i in range(n)]
    for j in range(len(R)-1):
        for i in range(n): f=(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i); fs.append(f); us.append([uv(vs[q]) for q in f])
    o=obj('lt',mesh(vs,fs,us),m,par); ik_ and IK(o,ik_); return o
class Wheel:   # R=.50 ротор, .70 чаша; ось Z
    def __init__(s,loc=WC,par=None,k=1):
        g=s.g=empty(loc,par); g.scale=(k,)*3; W=mat('#8a4a22',tex='wood_dark',rough=.22,tint='#c07a42',spec=.6); u1=lambda p:(p[0]*1.2+.5,p[1]*1.2+.5)
        lathe([(.735,-.06),(.735,.13),(.715,.155),(.690,.155),(.672,.135),(.600,.075),(.512,.040),(.505,.0)],W,g,u1,ik_=.006); IK(torus(.735,.012,(0,0,.10),GLD(),g,n=72),.003); [IK(prism([(-.035,0),(0,.012),(.035,0),(0,-.012)],.012,GLD(),empty((.60*math.cos(a),.60*math.sin(a),.083),g,(0,0,a+pi/2)),(0,0,0),(.6,0,0),bevel=.003),.002) for a in [2*pi*i/8+.2 for i in range(8)]]
        r=s.r=empty((0,0,0),g); uv=lambda p:(.5+p[0]/.5*1010/2048,.5+p[1]/.5*1010/2048); lathe([(.500,.046),(.385,.034),(.374,.030),(.366,.006),(.262,.006),(.250,.030),(.16,.060),(.07,.085),(.01,.088)],mat(tex='rwheel',rough=.25,spec=.5),r,uv)
        for i in range(37): a=pi/2-2*pi*(i-.5)/37; box((.118,.006,.030),(.314*math.cos(a),.314*math.sin(a),.020),GLD(),.0,(0,0,a),r)
        [IK(torus(q,.006,(0,0,z),GLD(),r,n=72),.002) for q,z in((.503,.047),(.380,.035),(.252,.031))]
        IK(loft(srings([(.075,.075,.075),(.095,.060,.060),(.13,.030,.030),(.17,.040,.040),(.20,.024,.024),(.225,.030,.030),(.25,.008,.008)],4),GLD(.15),r,seg=28),.003)
        for a in(0,pi/2,pi,3*pi/2): IK(tube([(.02*math.cos(a),.02*math.sin(a),.165),(.12*math.cos(a),.12*math.sin(a),.165)],.009,GLD(.15),r),.002); IK(sph(.018,(.135*math.cos(a),.135*math.sin(a),.165),GLD(.15),r,seg=14),.002)
        s.b=IK(sph(.024,(0,0,0),mat('#fbf7ee',rough=.08,spec=1,emit=.25,ecol='#fff6e0'),g,seg=22),.0028); s.k=k
    def th(s,n): return pi/2-2*pi*EU.index(n)/37
    def rot(s,a): s.r.rotation_euler=(0,0,a); s.a=a
    def at(s,a,r=.314,z=.031): s.b.location=(r*math.cos(a),r*math.sin(a),z)
    def bw(s): return V(s.g.location)+V(s.b.location)*s.k if not s.g.parent else s.g.matrix_world@V(s.b.location)
    def land(s,n,t,T,a1=-pi/2,w=.9,v=7.0):   # к моменту T шарик в ячейке n у мирового угла a1
        s.rot(a1-s.th(n)+w*(t-T)); q=T-t; a=a1+w*(t-T)
        if q<=0: h=.022*abs(math.sin(-q*22))*math.exp(q*13); s.at(a,.314,.031+h); return
        d=-(v*q*.45+v*.9*q*q)-w*q*0; x=ss(q,.0,.75); r=.314+(.60-.314)*x; h=(.035*abs(math.sin(q*19))*ss(q,0,.12)*(1-ss(q,.35,.6))); s.at(a+d,r,(.031+.055*x)+h)
    def orbit(s,t,w=.9,v=-7.5,r=.625,a0=0): s.rot(w*t); s.at(a0+v*t,r,.092+.14*(r-.60))
def table(par=None):
    g=empty((0,0,0),par); W=WD('#7a3a20'); plane_=obj('felt',mesh([(-.85,-1.8,TZ),(.85,-1.8,TZ),(.85,1.8,TZ),(-.85,1.8,TZ)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]),mat(tex='felt_fn',rough=.95,bump=.1),g); IK(box((1.78,3.68,.10),(0,0,TZ-.055),W,.01,parent=g),.006)
    for x in(-.90,.90): IK(box((.13,3.86,.09),(x,0,TZ+.005),mat('#5c1a1c',rough=.45),.035,parent=g),.006)
    for y in(-1.87,1.87): IK(box((1.93,.13,.09),(0,y,TZ+.005),mat('#5c1a1c',rough=.45),.035,parent=g),.006)
    IK(box((1.5,3.2,.5),(0,0,TZ-.36),W,.02,parent=g),.006); [IK(loft(srings([(0,.10,.10),(.08,.06,.06),(.30,.10,.10),(.46,.07,.07)],3),W,g,(x,y,0),seg=16),.005) for x in(-.6,.6) for y in(-1.4,1.4)]; return g
def chandelier(loc,k=1,lp=60):
    g=empty(loc); G=GLD(.2); IK(torus(.62*k,.03*k,(0,0,0),G,g,n=36),.006); IK(torus(.32*k,.024*k,(0,0,.30*k),G,g,n=28),.005); IK(tube([(0,0,-.25*k),(0,0,1.6)],.018,G,g),.004); IK(sph(.09*k,(0,0,-.25*k),G,g,seg=16),.005); e=emat('#ffd48a',11); C=mat('#fff6e0',rough=.05,spec=1,emit=.6,ecol='#ffe2b0')
    for i in range(12): a=2*pi*i/12; x,y=.62*k*math.cos(a),.62*k*math.sin(a); cyl(.014*k,.10*k,(x,y,.07*k),mat('#f6eeda'),g,seg=8); sph(.022*k,(x,y,.15*k),e,g,(1,1,1.7),8); tube([(x,y,0),(x*.55,y*.55,.30*k)],.006,G,g,res=1); [sph(.018*k,(x*q,y*q,-.06*k-.02*j),C,g,(1,1,1.6),6) for j,q in enumerate((1,.8,.6))]
    lp and light('POINT',(0,0,-.35),lp,'#ffcf8c',.35,parent=g); return g
def casino(k=1,ch=True,red=0,front=True):   # зал
    sky('#1a0a0c',.35); fast(2,1,4); floor(7.4,11,mat(tex='carpet_fn',rough=.95),(0,.4,0),.42); S=mat(tex='silk_fn',rough=.75,sheen=.3); G=GLD(); D_=WD('#5a2a1a')
    box((7.4,.1,4.4),(0,5.2,2.2),S,0,uv=.55); [box((.1,11,4.4),(x,.4,2.2),S,0,uv=.55) for x in(-3.55,3.55)]; front and box((7.4,.1,4.4),(0,-5.0,2.2),S,0,uv=.55); box((7.4,11,.1),(0,.4,4.4),mat('#6a4a30',rough=.9),0); IK(box((7.2,.12,.95),(0,5.12,.48),D_,.01),.006); IK(box((7.2,.16,.10),(0,5.10,.98),G,.01),.005); [IK(box((.12,10,.95),(x,.4,.48),D_,.01),.006) for x in(-3.47,3.47)]
    for x,y in((-2.9,4.7),(2.9,4.7),(-1.15,4.85),(1.15,4.85),(-3.2,1.5),(3.2,1.5),(-3.2,-1.6),(3.2,-1.6)): IK(cyl(.15,3.7,(x,y,1.95),mat('#e9dcc2',rough=.3),seg=20),.008); IK(cyl(.23,.18,(x,y,.09),G,seg=20,bev=.03),.006); IK(cyl(.17,.26,(x,y,3.86),G,r2=.27,seg=20),.006)
    for x in(-2.02,0,2.02):   # окна-арки с ночью
        w=.62; pts=[(-w,0),(w,0),(w,1.7)]+[(w*math.cos(a),1.7+w*math.sin(a)) for a in np_(0,pi,13)[1:-1]]+[(-w,1.7)]; IK(prism([(a*1.13,b*1.03-.03) for a,b in pts],.10,G,None,(x,5.13,1.10)),.006); prism(pts,.06,emat('#1b2a5e',.55),None,(x,5.09,1.10)); [box((.03,.03,2.2),(x+q,5.045,2.2),G,0) for q in(-.2,.2)]; [curtain_(x+sd*.60,4.98,1.05,.42,2.5,sd,'#8c1c26') for sd in(-1,1)]
    if ch: chandelier((0,.9,3.35),1.0,70*k)
    s=type('H',(),{})(); s.L=[light('AREA',(0,.2,3.7),120*k,'#ffd9a0',2.0,(0,.2,.8)),light('AREA',(-2.6,-3.2,3.0),80*k,'#ffc890',1.6,(0,.4,1.1)),light('AREA',(2.8,3.6,2.8),70*k,'#ff7a50',1.4,(0,.2,1.2)),light('AREA',(-2.8,3.6,2.8),60*k,'#ff8a5a',1.4,(0,.2,1.2))]; s.E=[l.data.energy for l in s.L]
    def dim(q,a=None): [setattr(l.data,'energy',e*q) for l,e in zip(s.L,s.E)]
    s.dim=dim; return s
# ---------------------------------------------------------------- люди
WHT='#f4f0e6'
def KR(dark=True,hat=True,**k):   # крупье: фрак, красный жилет, белые перчатки, лицо в тени
    a=dict(cloth='c_kr',sleeve='c_krs',skin='light',hair='grey' if not dark else 'short',hc='tex' if not dark else '#0c0a0a',seed=9,kind='uniform',leg='#14131a',eyeR=.052,h=1.10,hands=('open','open'),line=.006,brow=1.1,old=not dark); a.update(k); p=Puppet(**a); hat and fed(p,'#15131a','#b01c20'); gloves(p,WHT)
    if dark: shadehead(p); [setattr(e[0],'scale',(.92,.55,.92)) for e in p.eyes]
    return p
def HEK(dark=False,hat=True,**k):   # ты в шляпе крупье
    p=HE(**k); hat and fed(p,'#15131a','#b01c20'); hat and setattr(p.hat,'scale',(1.10,1.10,1)); gloves(p,WHT)
    if dark: shadehead(p); [setattr(e[0],'scale',(.92,.55,.92)) for e in p.eyes]
    return p
def tophat(p,c='#17151c'): H=p.hat=empty((0,0,0),p.head); p.I(loft([(.318,.245,.24),(.334,.252,.247),(.340,.165,.16),(.60,.172,.166),(.612,.16,.155)],mat(c,rough=.45),H,seg=34),1); cyl(.170,.05,(0,0,.375),mat('#2e2a34',rough=.6),H,seg=34); return H
def GU(i=0,**k):   # господа во фраках
    a=dict(cloth=f'c_g{i%4}',sleeve=f'c_g{i%4}s',skin=('light','tan','pale','light')[i%4],hair=('slick','bald','slick','short')[i%4],hc=('#3a2014','#6a5a4c','#a8652c','#17110f')[i%4],beard=(None,'big','mustache','mustache')[i%4],seed=30+i,kind='uniform',leg='#1a1820',eyeR=.056,nose=(1.0,1.25,.9,1.15)[i%4],fat=(1,1.22,.95,1.08)[i%4],hands=('open','open')); a.update(k); p=Puppet(**a); i in(0,2) and tophat(p); return p
def LA(i=0,**k):   # дама в вечернем платье
    a=dict(cloth='c_ldy',skin='pale',hair='bun',hc=('#7a2a1a','#d9a24a')[i%2],woman=True,seed=40+i,kind='coat',brow=.7,nose=.8,eyeR=.056,hands=('open','open')); a.update(k); p=Puppet(**a); skirt(p,'c_ldy',R=.46); lips(p,'#b8202c'); p.pr=neckpearls(p); return p
def RIP(**k):   # Потрошитель
    a=dict(cloth='c_ax',skin='pale',sleeve='c_axs',hair='slick',hc='#15100e',beard='mustache',seed=1,kind='dress',brow=1.3,hands=('fist','relax')); a.update(k); p=Puppet(**a); tophat(p); p.I(torus(.105,.05,(0,-.01,1.27),mat('#8a1a1e',rough=.9),p.body),.8); return p
SEATS=[('ho',-1.24,-.95),('ax',-1.26,.02),('su',-1.26,1.02),('jr',1.24,-.80),('em',1.28,.18),('an',1.34,1.18)]
MKV=dict(ho=lambda:HO(),ax=lambda:AXM(),su=lambda:AHM(sultan=True),jr=lambda:RIP(),em=lambda:EMP(),an=lambda:ANN())
def villains(ks=None):
    P={}
    for n,x,y in SEATS:
        if ks and n not in ks: continue
        p=MKV[n](); n=='ho' and grinrig(p); n=='ax' and glint(p,3); put_(p,x,y,(pi/2 if x<0 else -pi/2)); P[n]=p
    return P
def put_(p,x,y,yaw=0,z=0): p.root.location=(x,y,z); p.root.rotation_euler=(0,0,yaw); return p
def tight(P):   # злодеи теснее к столу для кадра 9:16
    for n,x,y in(('ho',-1.02,-.40),('ax',-1.10,.42),('su',-1.22,1.12),('jr',1.02,-.35),('em',1.10,.46),('an',1.26,1.18)): n in P and put_(P[n],x,y,pi/2 if x<0 else -pi/2)
def rest(p,q=0):   # руки на краю стола
    s=p.root.scale.x; z=(TZ+.09-p.root.location.z)/s; p.L=V((-.20,-.30,z)); p.R=V((.20,-.30,z)); p.eh=[V((-1,.3,-.3)),V((1,.3,-.3))]
def crowd_(seed=0,skip=(),n=10):   # публика по краям (застывшая, но разная)
    P=[GU(0),GU(1),GU(2),GU(3),LA(0),LA(1)]; R=random.Random(seed)
    for i,p in enumerate(P): p.stand(); p.live(.4+i,(0,-.2),.05,blink=False,lean=.05); p.L=V((-.24,-.12,.80)); p.R=V((.18,-.30,1.05+.1*(i%2))); p.solve()
    G=[group(p.root) for p in P]; O=[]
    for i,(x,y) in enumerate([(-1.25,-.9),(1.25,-.75),(-1.28,.05),(1.28,.2),(-1.30,1.0),(1.32,1.15),(-1.9,.5),(1.95,-.2),(-2.0,1.6),(2.0,1.7),(-1.9,-.8),(1.95,.8)][:n+2]):
        if i in skip: O.append(None); continue
        o=ginst(G[(i*5+seed)%6 if i<6 else (i*3+1)%6],(x,y,0),(0,0,(pi/2 if x<0 else -pi/2)+R.uniform(-.2,.2)),1.0+.05*R.random()); o['b']=(x,y); O.append(o)
    return O
def bob(O,t,a=.012):
    for i,o in enumerate(O):
        if o: o.location.z=a*abs(math.sin(t*5+i*1.7)); o.rotation_euler.y=.02*math.sin(t*2.3+i)
# ---------------------------------------------------------------- вещи
CHC=('#c81e1c','#1d1a22','#e2ad3a','#2a56a8','#f1eadb')
def chipg(c):   # фишка (группа)
    g=empty(); IK(cyl(.046,.016,(0,0,.008),mat(c,rough=.4),g,seg=24,bev=.003),.0025); W=mat('#f6efdf' if c!='#f1eadb' else '#c81e1c',rough=.5); [box((.014,.018,.0168),(.040*math.cos(a),.040*math.sin(a),.008),W,0,(0,0,a),g) for a in np_(0,2*pi,7)[:-1]]; cyl(.026,.0175,(0,0,.008),W,g,seg=18); return group(g)
class Rain:   # предметы падают на точку и остаются кучкой
    def __init__(s,G,c,n,R0=.17,seed=1,h=.9,dt=.03,z0=0,stack=.016,s_=1.0):
        r=random.Random(seed); s.I=[]; H={}
        for i in range(n):
            a=r.random()*2*pi; q=R0*math.sqrt(r.random()); x,y=q*math.cos(a)*1.25,q*math.sin(a)*.8; k=(round(x/.075),round(y/.075)); z=H.get(k,0); H[k]=z+1; o=ginst(G[r.randrange(len(G))],(0,0,-5),(0,0,0),s_); s.I.append((o,V(c)+V((x+r.uniform(-.008,.008),y+r.uniform(-.008,.008),z0+z*stack)),V((r.uniform(-.5,.5),r.uniform(-.8,.1),h*(.8+.5*r.random()))),i*dt+r.random()*dt,r.uniform(-9,9),r.uniform(0,6)))
    def u(s,t,T=.30):
        for o,p,d,t0,w,a in s.I:
            q=(t-t0)/T
            if q<0: o.location=(0,0,-9); continue
            u=min(1,q); b=.03*abs(math.sin((q-1)*9))*math.exp(-(q-1)*4) if q>1 else 0; o.location=p+V((d.x*(1-u),d.y*(1-u),d.z*(1-u*u)+b)); o.rotation_euler=(w*(1-u)*.6,w*(1-u)*.4,a)
def ringg(c='#d01a34'): g=empty(); IK(torus(.034,.0075,(0,0,.010),GLD(.12),g,n=22),.002); IK(sph(.017,(0,-.036,.020),mat(c,rough=.03,spec=1,emit=.35),g,(1,1,.8),8),.002); return group(g)
def pearlg(): return group(pearls(None,16,.075,.010))
def watchg(): g=empty(); IK(cyl(.040,.014,(0,0,.008),GLD(.15),g,seg=26,bev=.004),.002); cyl(.033,.0155,(0,0,.008),mat('#f7f0dc',rough=.2),g,seg=24); box((.003,.022,.017),(0,.010,.008),mat('#141010'),0,parent=g); box((.018,.003,.017),(.008,0,.008),mat('#141010'),0,parent=g); IK(torus(.011,.003,(0,.050,.008),GLD(),g,n=12),.0015); return group(g)
def coing(r=.035): g=empty(); IK(cyl(r,.007,(0,0,.0035),GLD(.16),g,seg=26,bev=.0015),.002); cyl(r*.76,.0082,(0,0,.0035),mat('#f2c65a',rough=.2,metal=.6),g,seg=24); return g
def house(par=None,k=1):   # домик: стены, крыша, труба, светятся окна
    g=empty((0,0,0),par); g.scale=(k,)*3; W=mat('#f0dcb0',rough=.8); R_=mat('#b8321f',rough=.7); IK(box((.30,.24,.20),(0,0,.10),W,.004,parent=g),.004); IK(prism([(-.185,0),(0,.15),(.185,0)],.30,R_,g,(0,0,.20),bevel=.006),.004); IK(box((.045,.045,.12),(.08,.03,.33),mat('#8a4a34',rough=.9),.003,parent=g),.003); IK(box((.062,.012,.11),(0,-.122,.055),mat('#5a3018',rough=.6),.003,parent=g),.002); e=emat('#ffc860',3.5)
    for x in(-.095,.095): plane(.055,.065,(x,-.1212,.115),e,parent=g); IK(box((.070,.008,.010),(x,-.123,.078),mat('#ffffff',rough=.7),0,parent=g),.0015); box((.005,.004,.065),(x,-.123,.115),W,0,parent=g)
    return g
def rake(par=None): g=empty((0,0,0),par); IK(tube([(0,0,.03),(0,1.7,.22)],.011,WD('#a86a34'),g),.003); IK(box((.42,.022,.075),(0,0,.038),WD('#6a3018'),.005,parent=g),.003); return g
def monte(k=1):   # площадь казино ночью
    sky_grad('#5a3a7a','#0a0c26',.8*k,0,.45); fast(2,1,4); floor(80,80,mat(tex='cob18',rough=.45,tint='#b89a86',bump=.3),(0,10,0),.35); F=mat(tex='casino',rough=.9,emit=1.5,ecol='#000',etex='casino_e'); W=mat('#e2c896',rough=.85); G=mat('#3d7a6a',rough=.45,metal=.2)
    def bl(w,d,h,x,y,z=0): o=box((w,d,h),(x,y,z+h/2),F,0); me=o.data; uv=me.uv_layers[0].data; [setattr(uv[l],'uv',((me.vertices[me.loops[l].vertex_index].co.x/w+.5)*w/16,me.vertices[me.loops[l].vertex_index].co.z/h+.5)) for p_ in me.polygons for l in p_.loop_indices]; IK(o,.03); return o
    bl(20,8,7,0,22); bl(7,3,8.5,0,17.2); IK(box((20.6,8.4,.4),(0,22,7.2),W,.05),.02); IK(box((7.6,3.4,.45),(0,17.2,8.7),W,.05),.02)
    for x in(-5.4,5.4):
        bl(3.0,3.0,11.5,x,17.4); IK(box((3.6,3.6,.4),(x,17.4,11.7),W,.05),.02); IK(loft(srings([(0,1.35,1.35),(.6,1.5,1.5),(1.6,1.15,1.15),(2.4,.45,.45),(2.7,.28,.28),(3.4,.24,.24),(3.7,.4,.4),(4.2,.05,.05)],4),G,None,(x,17.4,11.9),seg=24),.02); IK(tube([(x,17.4,15.9),(x,17.4,17.6)],.04,GLD()),.01)
    IK(sph(1.9,(0,17.4,8.9),G,None,(1.2,.8,.75),26),.02); s_=plane(5.2,1.13,(0,15.60,7.55),mat(tex='sg_cas',rough=.5,emit=2.6,ecol='#000',etex='sg_cas')); IK(box((5.5,.1,1.35),(0,15.68,7.55),GLD(),.02),.015)
    for i in range(4): IK(box((8-.5*i,.5,.18),(0,14.2+.45*i,.09+.18*i),W,.02),.012)
    [box((1.5,.06,3.0),(x,15.62,2.2),emat('#ffc36a',3.2),0) for x in(-2.1,0,2.1)]; P=[palm(6.5,i,.7) for i in(1,2)]; [ginst(P[i%2],(x,y,0),(0,0,a),1.0) for i,(x,y,a) in enumerate(((-4.6,8.5,.4),(4.8,9.2,2.6),(-7.5,12.5,1.2),(7.8,13,2.0),(-3.9,2.5,.9),(4.3,3.4,2.4)))]
    [lamp((x,y,0),200*k,'#ffb860') for x,y in((-2.6,9),(2.6,9),(-2.6,3.5),(2.6,3.5))]; blanket_=box((2.6,13,.02),(0,8.2,.012),mat('#a01c22',rough=.95),0); light('AREA',(0,9,7),900*k,'#ffbe78',5,(0,17,4)); light('AREA',(-8,0,9),500*k,'#8f7cff',4,(0,10,3)); moon((-6.2,60,29),2.6)
    R=random.Random(4); [sph(.06+.06*R.random(),(R.uniform(-26,26),58,R.uniform(17,46)),emat('#fff2d8',3),seg=6) for _ in range(60)]
