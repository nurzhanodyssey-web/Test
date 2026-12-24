# Цинь-кит: слуга, император, евнух, солдаты, глиняное войско, конь, карета, рыба, дворцы, гробница, 1974-й
from hk import *
from PIL import ImageFont
SH.clear()
SK.update(q1='skin_q1',q2='skin_q2',q3='skin_q3',dead='skin_dead',clay='clay',clay2='clay2')
GOLD=lambda r=.28: METAL('#d0a044',r)
JADE=lambda: mat('#5fae86',rough=.12,spec=.8)
# ---------------------------------------------------------------- люди
def knot(p,hc=None,rib='#b3251f',x=0,s=1,pin=True):
    HM=p.HM; H=p.head; I=p.I; g=empty((x,.045,.415),H,(-.18,0,x*1.6)); g.scale=(s,)*3
    I(loft(srings([(-.01,.045,.045),(.02,.040,.040),(.045,.062,.058),(.085,.066,.062),(.118,.045,.044),(.128,.012,.012)],3),HM,g,seg=18),.8); I(torus(.045,.014,(0,0,.022),mat(rib,rough=.8),g),.6)
    if pin: I(cyl(.008,.21,(0,0,.026),GOLD() if pin is True else mat(pin,rough=.8),g,(0,pi/2,0),seg=8),.4)
    if rib and pin is True: [I(prism([(-.012,0),(.012,0),(.018,-.13),(0,-.115),(-.016,-.13)],.004,mat(rib,rough=.8),g,(sx*.03,.052,.02),(.25,sx*-.22,0)),.4) for sx in(-1,1)]
    p.knot=g; return g
def wide(p,tex,k=1.0,trim=None):   # широкие рукава ханьфу
    M=mat(tex=tex,rough=.9,bump=.2); p.wd=[]
    for i in range(2):
        F=p.arm[i][1]; o=p.I(loft([(.02,.040,.040),(-.02,.054,.056),(-.12,.062*k,.074*k),(-.215,.072*k,.100*k),(-.222,.072*k,.101*k),(-.218,.064*k,.090*k),(-.10,.03,.03)],M,F,seg=22,cap=False),.8); p.wd.append(o)
def scar(p,c='#6a3022'):
    f=p.front; [tube([(.082+dx,f(.17,.082+dx)-.003,.175),(.070+dx,f(.13,.07+dx)-.004,.128)],.0045,mat(c,rough=.8),p.head) for dx in(0,)]; [tube([(.064+.0*j,f(.15,.06)-.004,.140+.017*j),(.090,f(.15,.09)-.003,.146+.017*j)],.0032,mat(c,rough=.8),p.head) for j in range(2)]
def ME(clay=False,**k):
    a=dict(cloth='c_serv',skin='q1',hair='slick',hc='#17110f',leg='#4a3122',seed=1,brow=1.35,sleeve='c_servs',hands=('relax','relax'),kind='coat')
    if clay: a.update(cloth='c_servc',skin='clay',hc='#8d6049',leg='#8d6049',sleeve='c_servcs')
    a.update(k); p=Puppet(**a); knot(p,rib='#c0281f' if not clay else '#a56f55',s=1.12,pin=True if not clay else '#a56f55'); scar(p,'#7a3324' if not clay else '#5d3b2c')
    I=p.I; f=p.front; I(prism([(-.020,.012),(.020,.012),(.012,-.030),(0,-.046),(-.012,-.030)],.022,p.HM,p.head,(0,f(.045)-.004,.048),bevel=.003),.6)   # бородка
    if clay:
        for e,pu,lid,lo,br in p.eyes: pu.children
    return p
def mian(p,black='#121014',col='#d0a044'):   # корона с нитями бусин
    H=p.head; I=p.I; g=empty((0,0,0),H); K=mat(black,rough=.45); G=GOLD(); I(loft([(.33,.168,.160,2.4),(.39,.170,.162,2.4),(.47,.150,.144,2.3),(.475,.02,.02)],K,g,seg=30)); I(cyl(.172,.022,(0,0,.345),G,g,seg=30),.4).scale=(1,.95,1); I(cyl(.012,.44,(0,.0,.42),G,g,(0,pi/2,0),seg=10),.4)
    b=empty((0,-.01,.505),g,(.10,0,0)); I(box((.34,.60,.026),(0,0,0),K,.006,parent=b),.9); I(box((.348,.608,.008),(0,0,-.012),G,.002,parent=b),.3); p.beads=[]; J=(mat('#d9423a',rough=.2,spec=.8),mat('#e8dcc0',rough=.2,spec=.8),JADE())
    for y,sg in((-.29,-1),(.29,1)):
        for i in range(9):
            q=empty((-.148+i*.037,y,-.012),b); tube([(0,0,0),(0,0,-.205)],.0014,G,q,res=1); [sph(.0092,(0,0,-.018-.0235*j),J[(j+i)%3],q,seg=8) for j in range(8)]; p.beads.append((q,i,sg))
    for s in(-1,1): tube([(s*.17,0,.36),(s*.175,-.02,.20),(s*.11,-.09,.0),(s*.03,-.12,-.08)],.004,mat('#b3251f',rough=.7),g,smooth=True); sph(.016,(s*.176,-.01,.24),JADE(),g,seg=10)
    p.board=b; p.sw=lambda t,a=.06,ph=0:[setattr(q,'rotation_euler',(-.10+a*math.sin(t*3.1+i*.22+ph+sg),a*.6*math.sin(t*2.3+i*.31+ph),0)) for q,i,sg in p.beads]; p.sw(0); return p
def longbeard(p,l=.24):
    M=p.HM; f=p.front; I=p.I; I(prism([(-.058,.0),(-.03,.018),(0,.010),(.03,.018),(.058,.0),(.075,-.075),(.055,-.06),(0,-.018),(-.055,-.06),(-.075,-.075)],.022,M,p.head,(0,f(.135)-.006,.134),bevel=.004),.7); I(loft(srings([(-l,.008,.008),(-l*.7,.034,.024),(-l*.3,.062,.036),(.0,.085,.045),(.03,.080,.03)],3),M,p.head,(0,f(.03)+.026,.045),seg=16),.8)
    for s in(-1,1): I(tube([(s*.128,-.062,.13),(s*.120,-.085,.07),(s*.085,-.112,.02)],.017,M,p.head,smooth=True),.6)
def EMP(crown=True,**k):
    a=dict(cloth='c_emp',skin='q2',hair='slick',hc='#141012',kind='dress',seed=7,brow=1.5,sleeve='c_emps',old=True,fat=1.12,hands=('relax','relax'),nose=1.15,eyeR=.046); a.update(k); p=Puppet(**a); wide(p,'c_emps',1.25); longbeard(p)
    if crown: mian(p)
    else: knot(p,s=1.1,rib='#8f1a1e')
    p.I(tube([(-.10,-.115,1.225),(-.05,-.150,1.10),(0,-.158,1.05),(.05,-.150,1.10),(.10,-.115,1.225)],.010,GOLD(),p.body,smooth=True),.4); p.I(sph(.030,(0,-.165,1.035),JADE(),p.body,(1,.5,1)),.4); return p
def EUN(**k):   # безымянный придворный
    a=dict(cloth='c_eun',skin='q3',hair='slick',hc='#101014',kind='dress',seed=9,brow=.62,sleeve='c_euns',old=True,hands=('hold','relax'),nose=1.25,eyeR=.043,line=.0055,headw=.95); a.update(k); p=Puppet(**a); wide(p,'c_euns',1.15); H=p.head; I=p.I; K=mat('#0d0c10',rough=.35,spec=.6)
    I(loft([(.325,.158,.152,2.4),(.345,.165,.158,2.4),(.43,.150,.142,2.3),(.455,.10,.09,2.2),(.46,.02,.02)],K,H,seg=30)); I(box((.17,.05,.20),(0,.085,.50),K,.02,(-.16,0,0),H)); [I(prism([(0,0),(s*.03,-.01),(s*.05,-.24),(s*.015,-.25)],.006,K,H,(s*.10,.13,.42),(.1,0,0)),.5) for s in(-1,1)]; I(sph(.016,(0,-.166,.375),JADE(),H,(1,.5,1)),.4)
    for s in(-1,1): tube([(s*.030,p.front(.085,.03)-.002,.088),(s*.062,p.front(.12,.062)-.002,.135)],.0016,mat('#5a3a3a'),H)
    return p
def spear(p=None,h=2.5,loc=(0,0,0),parent=None):
    g=empty(loc,parent); IK(cyl(.016,h,(0,0,h/2),mat('#5a2a1c',rough=.6),g,seg=10),.005); IK(prism([(-.035,0),(-.018,.05),(0,.23),(.018,.05),(.035,0),(0,-.05)],.016,METAL('#b8a068',.25),g,(0,0,h)),.004); IK(loft([(-.13,.045,.045),(-.06,.05,.05),(.0,.018,.018)],mat('#b3251f',rough=.95),g,(0,0,h-.05),seg=12),.004); return g
def shoulder(p,tex,c):   # наплечники
    M=mat(tex=tex,rough=.8,scale=(.35,.35))
    for i,s in enumerate((-1,1)): p.I(loft([(.045,.045,.045),(.035,.080,.078),(-.05,.092,.088),(-.15,.088,.084),(-.158,.06,.06)],M,p.arm[i][0],seg=20),.8)
def SOL(i=0,clay=False,sp=True,**k):
    a=dict(cloth='c_arm',skin=('q2','q1','q3')[i%3],hair='slick',hc='#141010',kind='coat',leg='#3a2622',seed=30+i,beard=('mustache',None,'big','mustache',None)[i%5],brow=(1.3,1.0,1.5,.9,1.2)[i%5],hands=('relax','fist'),sleeve='#7d2620',nose=(1,1.3,.85,1.15,1.05)[i%5],headw=(1,.92,1.07,.96,1.03)[i%5])
    if clay: a.update(cloth='c_armc',skin=('clay','clay2')[i%2],hc=('#8a5f48','#75665a')[i%2],leg=('#8a5f48','#75665a')[i%2],sleeve=('#96694f','#80705f')[i%2],old=i%3==2)
    a.update(k); p=Puppet(**a); knot(p,rib='#b3251f' if not clay else '#8f6650',x=(.045,-.045,.0)[i%3],s=(.9,1.05,1.2)[i%3],pin=False); shoulder(p,a['cloth'],0)
    if clay:   # глиняные глаза: без зрачков
        E=mat('#9a745e' if i%2==0 else '#857767',rough=.9)
        for e,pu,lid,lo,br in p.eyes: w=[o for o in e.children if o.type=='MESH' and o not in(lid,lo)][0]; w.data.materials[0]=E; [setattr(o,'hide_render',True) for o in pu.children]; w.scale=(1,.8,.9)
        p.C.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95
    if sp: p.spr=spear(p,2.35,(.30,-.26,0),p.root); p.R=V((.30,-.235,1.0)); p.eh[1]=V((.6,.5,-.5))
    p.look(0,0,.12 if not clay else .2); p.face(smile=(-.4,-.7,-.2,0,-.9)[i%5]); p.solve(); return p
def clayeyes(p,E):
    for e,pu,lid,lo,br in p.eyes: [o for o in e.children if o.type=='MESH' and o not in(lid,lo)][0].data.materials[0]=E
def FARM(i=0,**k):
    a=dict(cloth=('c_mao','c_mao2','c_mao3')[i%3],skin=('q2','q1','q2')[i%3],hair='short',hc='#16120f',leg=('#33466a','#3b434c','#453c2a')[i%3],seed=60+i,beard=(None,'mustache',None)[i%3],brow=(1,1.3,.9)[i%3],hat=('cap',None,'cap')[i%3],hands=('fist','fist'),old=i==1); a.update(k); p=Puppet(**a)
    if i%3==1: strawhat(p)
    return p
# ---------------------------------------------------------------- конь
class Horse:
    def __init__(p,loc=(0,0,0),yaw=0,c='#6a4430',mane='#1a120e',s=1,line=.007,seed=0,tack='#b3251f',parent=None):
        p.seed=seed; p.root=empty(loc,parent,(0,0,yaw)); p.root.scale=(s,)*3; p.body=empty((0,0,1.18),p.root); I=lambda o,k=1: ink(o,line*k); M=mat(c,tex='fur_b' if 0 else None,rough=.65); MM=mat(mane,rough=.8); TK=mat(tack,rough=.6); G=GOLD(); K=mat('#060505',rough=.2)
        t=I(loft([(-.72,.10,.12,2.2,0,.06),(-.64,.24,.24,2.3,0,.03),(-.42,.29,.30,2.4,0,.0),(-.05,.27,.29,2.4,0,-.03),(.30,.26,.30,2.4,0,-.01),(.52,.24,.30,2.3,0,.04),(.68,.15,.20,2.2,0,.10),(.72,.05,.08,2,0,.12)],M,p.body,(0,0,0),(pi/2,0,0),seg=28)); t.modifiers.new('ss','SUBSURF').render_levels=1; t.modifiers.move(1,0); p.torso=t
        p.nk=empty((0,-.55,.12),p.body); I(loft([(-.15,.19,.26,2.2),(.10,.155,.22,2.2),(.38,.125,.17,2.2),(.58,.11,.13,2.2),(.66,.05,.07,2)],M,p.nk,(0,0,0),(.62,0,0),seg=22)); H=p.head=empty((0,-.40,.52),p.nk)
        I(loft([(-.16,.05,.05,2.3),(-.12,.115,.125,2.5),(.02,.13,.14,2.6),(.18,.108,.115,2.5),(.36,.092,.088,2.5),(.44,.085,.075,2.4),(.475,.05,.045,2.2),(.48,.01,.01)],M,H,(0,0,0),(pi/2+.95,0,0),seg=26))   # вниз-вперёд
        for s in(-1,1):
            e=empty((s*.105,-.075,.02),H,(0,0,s*.95)); e.scale=(1,.6,1.05); er=.055; I(sph(er,(0,0,0),mat('#f3eee2',rough=.35,emit=.05,ecol='#f3eee2'),e,seg=18),.7); pu=empty((0,0,0),e); sph(er*.56,(0,-er*.76,0),K,pu,(1,.5,1),14); sph(er*.14,(-er*.15,-er*1.05,er*.2),emat('#ffffff',1.3),pu,seg=8); lid=I(sph(er*1.1,(0,0,0),M,e,seg=18,half=True),.6); lid.rotation_euler=(-.35,0,0)
            I(loft([(0,.035,.022),(.06,.034,.018),(.14,.008,.006)],M,H,(s*.07,.06,.10),(.15,s*.25,0),seg=12),.7); sph(.016,(s*.045,-.325,-.245),K,H,seg=8)
        tube([(-.075,-.300,-.335),(0,-.355,-.325),(.075,-.300,-.335)],.006,K,H)
        for q,r in((.30,.103),(.05,.148)): I(torus(r,.012,(0,-q*.79,-q*.60+.0),TK,H,(pi/2-.62,0,0)),.4)
        [I(sph(.02,(s*.10,-.24,-.18),G,H,seg=10),.3) for s in(-1,1)]; I(loft([(0,.03,.03),(.10,.045,.045),(.20,.012,.012)],TK,H,(0,.0,.13),seg=12),.5)
        for i in range(9): u=i/8; I(box((.05,.13,.17),(0,-.07-.40*u+.17*(1-u)+.02,-.08+.63*u+.17*(1-u)*.6),MM,.02,(.62,0,.1*math.sin(i*3)),p.nk),.6)
        p.tail=I(tube([(0,.0,0)]*6,.055,MM,p.body,(0,.70,.12),smooth=True,taper=lambda u:.7+.6*math.sin(u*pi)),.8)
        I(torus(.31,.03,(0,-.28,-.01),TK,p.body,(pi/2,0,0)),.5).scale=(.95,1.03,1); I(torus(.235,.045,(0,-.60,.10),TK,p.body,(pi/2-.6,0,0)),.6); [I(sph(.028,(s*.245,-.60,.02),G,p.body,seg=10),.3) for s in(-1,1)]
        p.leg=[]
        for x,y in((-.15,-.46),(.15,-.46),(-.16,.50),(.16,.50)):
            f=y<0; A=I(loft([(.10,.05,.07),(.04,.085 if f else .10,.11 if f else .15,2.2),(-.22,.066,.078 if f else .09,2.2),(-.50,.046,.05,2.1),(-.53,.03,.03)],M,p.root,seg=16),.9); B=I(loft([(.03,.03,.03),(0,.048,.052,2.1),(-.30,.036,.04,2.1),(-.44,.042,.048,2.1),(-.47,.03,.03)],M,p.root,seg=14),.9); F=I(loft([(0,.062,.075,2.4),(.03,.060,.072,2.4),(.085,.045,.052,2.2,0,.01),(.10,.03,.03)],K,p.root,seg=16),.7); p.leg.append((A,B,F,V((x,y,-.12)),f))
        p.walk(0)
    def place(p,feet):
        B=Matrix.Translation(p.body.location)@p.body.rotation_euler.to_matrix().to_4x4()
        for (A,Bq,F,h,fr),(fx,fy,fz) in zip(p.leg,feet):
            a=B@h; f=V((fx,fy,fz+.10)); d=f-a; l1,l2=.51,.47; L=min(d.length,(l1+l2)*.999); d=d.normalized()*L; f=a+d; k=(l1*l1-l2*l2+L*L)/(2*L); hh=math.sqrt(max(0,l1*l1-k*k)); e=V((0,-1,0)) if fr else V((0,1,0)); dn=d.normalized(); e=(e-dn*e.dot(dn)).normalized(); E=a+dn*k+e*hh; aim(A,a,E); aim(Bq,E,f); F.location=(f.x,f.y-.02,f.z-.10); F.rotation_euler=(cl(fz*3,0,1.0),0,0)
    def walk(p,ph,amp=.26,t=0,nod=.06):
        q=ph*2*pi; p.body.location=(0,0,1.18+.018*math.cos(q*2)); p.body.rotation_euler=(.015*math.sin(q*2),0,.02*math.sin(q)); F=[]
        for x,cy,o in((-.15,-.46,0),(.15,-.46,.5),(-.16,.52,.75),(.16,.52,.25)):
            u=(ph+o)%1; F.append((x,cy-amp+2*amp*u/.62,0) if u<.62 else (x,cy+amp-2*amp*ss((u-.62)/.38),.17*math.sin((u-.62)/.38*pi)))
        p.place(F); p.nk.rotation_euler=(nod*math.sin(q*2+.5),0,.04*math.sin(q)); p.head.rotation_euler=(-.10+nod*math.sin(q*2+1.6),0,0); sw=.25*math.sin(q+1); setpts(p.tail,[(sw*.5*(i/5)**1.5,.05+.13*math.sin(i/5*1.6),-.17*i+.02*i) for i in range(6)])
# ---------------------------------------------------------------- карета, телега, рыба
def wheel(r,parent,loc,n=14,hub=.09,col='#6e1a18',t=.05):
    w=empty(loc,parent); W=mat(col,tex='lacr' if col=='#6e1a18' else 'wood_dark',rough=.5); IK(torus(r,t,(0,0,0),W,w,(0,pi/2,0),n=36),.009); torus(r+t*.75,t*.45,(0,0,0),METAL('#7a6a4a',.4),w,(0,pi/2,0),n=36); IK(cyl(hub,.26,(0,0,0),W,w,(0,pi/2,0),bev=.02),.008); IK(cyl(hub*.6,.34,(0,0,0),GOLD(),w,(0,pi/2,0),bev=.02),.006)
    for i in range(n): a=2*pi*i/n; IK(box((.035,.05,r),(0,-math.sin(a)*r/2,math.cos(a)*r/2),W,.01,(a,0,0),w),.006)
    return w
def curtain2(w,h,loc,m,parent=None,n=9,amp=.03,side=1,rot=(0,0,0),nz_=8):
    # гофрированная шторка из полосок: возвращает (объект, функция раздвижки u: open 0..1, кач)
    N=n*6; vs=[(0,0,0)]*((N+1)*(nz_+1)); fs=[]; us=[]
    for j in range(nz_):
        for i in range(N): a=j*(N+1)+i; fs.append((a,a+1,a+N+2,a+N+1)); us.append(tuple((x/N*w*.9,y/nz_*h*.9) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))))
    o=obj('cur',mesh([(i/N*w,0,j/nz_*h) for j in range(nz_+1) for i in range(N+1)],fs,us),m,parent,loc,rot)
    def u(op=0,t=0,sway=.012,hand=None):
        W=w*(1-.72*op); A=amp*(1+2.2*op); co=[]
        for j in range(nz_+1):
            z=j/nz_*h; f=1-j/nz_
            for i in range(N+1):
                s=i/N; x=s*W; y=A*math.sin(s*n*2*pi)*(.75+.5*f)+sway*math.sin(t*2.1+s*3)*f*f
                if hand: hx,hz,hr,hp=hand; q=math.exp(-(((x-hx)/hr)**2+((z-hz)/hr)**2)); y-=hp*q; 
                co+=[side*x,y,z]
        o.data.vertices.foreach_set('co',co); o.data.update()
    u(); return o,u
def carriage(loc=(0,0,0),yaw=0,horses=2,lit=True,cur=True):
    # ход: -Y. Лаковый короб, купол, два колеса, шторка с обеих сторон
    g=empty(loc,None,(0,0,yaw)); b=empty((0,0,0),g); BL=mat(tex='lacb',rough=.35,spec=.6); RD=mat(tex='lacr',rough=.4,spec=.5); G=GOLD(); I=IK
    I(box((1.36,2.1,.14),(0,0,.80),RD,.02,parent=b,uv=.6),.010); [I(box((.10,.10,1.12),(sx*.63,sy,1.42),RD,.015,parent=b),.008) for sx in(-1,1) for sy in(-.95,-.42,.42,.95)]
    for sx in(-1,1):
        [I(box((.06,.50,1.10),(sx*.62,sy*.68,1.42),BL,.01,parent=b,uv=.8),.007) for sy in(-1,1)]; I(box((.09,2.0,.12),(sx*.63,0,1.92),RD,.015,parent=b),.008); I(box((.075,.86,.16),(sx*.62,0,.94),BL,.01,parent=b),.006)
    I(box((1.2,.06,1.1),(0,-.95,1.42),BL,.01,parent=b,uv=.8),.007); I(box((1.2,.06,1.1),(0,.95,1.42),BL,.01,parent=b,uv=.8),.007); W=mat(tex='latt',rough=.7,emit=1.2 if lit else .25,ecol='#ffb050',etex='latt_e'); [plane(.62,.60,(0,sy*.99,1.50),W,(0,0,0 if sy<0 else pi),b) for sy in(-1,1)]
    R=mat(tex='roofq',rough=.6,scale=(6,1.2)); I(loft([(0,.98,1.32,3.2),(.05,1.0,1.34,3.2),(.16,.84,1.14,3),(.34,.50,.70,2.6),(.44,.20,.30,2.2),(.46,.05,.05)],mat(tex='c_emp',rough=.6,tint='#ffffff'),b,(0,0,1.98),seg=40),.012); I(torus(1,.035,(0,0,2.02),G,b,n=44),.006).scale=(.985,1.325,1); I(loft(srings([(0,.05,.05),(.05,.07,.07),(.12,.045,.045),(.2,.012,.012)],3),G,b,(0,0,2.43),seg=14),.005)
    T=[]; 
    for i in range(18):
        a=2*pi*i/18; q=empty((.98*math.copysign(abs(math.sin(a))**.62,math.sin(a)),1.31*math.copysign(abs(math.cos(a))**.62,math.cos(a)),1.98),b); tube([(0,0,0),(0,0,-.13)],.010,mat('#b3251f',rough=.8),q); sph(.022,(0,0,-.05),G,q,seg=8); T.append((q,i))
    C=[]; CM=mat(tex='curtq',rough=.9)
    if cur:
        for sx in(-1,1):
            for sd in(-1,1): C.append(curtain2(.42,.92,(sx*.60,sd*.42,.98),CM,b,4,.022,-sd,(0,0,pi/2 if sx>0 else pi/2),4))
    WL=[wheel(.66,g,(sx*.88,.18,.71)) for sx in(-1,1)]; I(cyl(.05,1.7,(0,.18,.71),RD,g,(0,pi/2,0)),.006); [I(tube([(sx*.0,-.9,.78),(sx*.0,-2.0,.86),(sx*.0,-3.1,1.12)],.05,RD,g,smooth=True),.008) for sx in(0,)]; I(cyl(.035,1.9,(0,-2.85,1.42),RD,g,(0,pi/2,0)),.006)
    H=[]
    if horses:
        cols=[('#7a4a30','#17100c'),('#cfc6b4','#3a332c'),('#4a3026','#100c0a'),('#8a5a38','#1c1410')]
        for i,x in enumerate((-.52,.52) if horses==2 else (-1.5,-.52,.52,1.5)): c,m=cols[i]; h=Horse((x,-2.75,0),0,c,m,.98,seed=i,parent=g); H.append(h); tube([(x*.35,-1.0,1.05),(x*.9,-2.0,1.12),(x,-2.7,1.20)],.012,mat('#2a1612'),g,smooth=True)
    def u(t,v=1.0,bump=1):   # v: скорость м/с
        for w in WL: w.rotation_euler=(-v*t/.71*-1,0,0)
        b.rotation_euler=(.006*nz(t*3.1)*bump,.012*nz(t*2.3,2)*bump,0); b.location.z=.012*nz(t*4.7,4)*bump
        for q,i in T: q.rotation_euler=(.18*math.sin(t*4+i*.7)*bump,.14*math.sin(t*3.3+i)*bump,0)
        for i,(o,f) in enumerate(C): f(0,t+i,.02*bump)
        for i,h in enumerate(H): h.walk(t*v*.72+i*.21)
    u(0)
    return g,b,u,C
def fish(c=1,eye=True):
    g=empty(); M=mat('#8d9a9e',tex='fishq',rough=.28,spec=.7,tint=('#ffffff','#c8d0b0','#e0c8b8')[c%3]); IK(loft(srings([(-.21,.008,.012),(-.16,.018,.036),(-.05,.036,.072),(.08,.040,.078),(.16,.030,.055),(.205,.010,.016)],3),M,g,(0,0,0),(0,pi/2,0),seg=16),.004); F=mat('#59666a',rough=.5); IK(prism([(-.17,0),(-.28,.085),(-.25,0),(-.28,-.085)],.010,F,g),.003); IK(prism([(-.06,.06),(.02,.115),(.07,.065)],.008,F,g),.003); IK(prism([(.0,-.05),(-.03,-.10),(.06,-.055)],.008,F,g),.003)
    for s in(-1,1): sph(.017,(.145,s*.030,.018),mat('#e9e4cc',rough=.2),g,seg=10); sph(.009,(.147,s*.042,.018),mat('#0a0808',rough=.2),g,seg=8); tube([(.10,s*.040,.045),(.092,s*.044,.0),(.10,s*.036,-.045)],.002,mat('#2c1a1a'),g)
    tube([(.20,-.012,-.008),(.175,-.026,-.022),(.165,-.03,-.03)],.0022,mat('#1a1010'),g); return g
def fishgroups(): return [group(fish(i)) for i in range(3)]
def pile(G,n,w,d,h,loc,parent=None,seed=1,s=1.25):
    r=random.Random(seed); 
    for i in range(n):
        a=r.random()*6.28; q=r.random()**.6; x,y=q*w/2*math.cos(a),q*d/2*math.sin(a); z=h*(1-q*q)*r.uniform(.75,1)+.03; o=ginst(G[i%3],(loc[0]+x,loc[1]+y,loc[2]+z),(pi/2*r.choice([1,-1])+r.gauss(0,.35),r.gauss(0,.35),r.random()*6.28),s*r.uniform(.85,1.2)); 
        if parent: o.parent=parent
def cart(G,loc=(0,0,0),yaw=0,horse=True,n=70):
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='wood_dark',rough=.85); W2=mat(tex='wood_desk',rough=.85); b=empty((0,0,0),g); IK(box((1.25,2.0,.08),(0,0,.72),W2,.01,parent=b,uv=.8),.009); [IK(box((.05,2.0,.13),(s*.62,0,z),W2,.01,parent=b,uv=.8),.008) for s in(-1,1) for z in(.86,1.04)]; [IK(box((1.25,.05,.13),(0,s*1.0,z),W2,.01,parent=b,uv=.8),.008) for s in(-1,1) for z in(.86,1.04)]; [IK(box((.07,.07,.42),(sx*.63,sy,.95),W,.01,parent=b),.007) for sx in(-1,1) for sy in(-.99,-.33,.33,.99)]; box((1.2,1.95,.2),(0,0,.86),mat('#2a2f30',rough=.6),.02,parent=b)
    pile(G,n,1.12,1.85,.42,(0,0,.92),b); WL=[wheel(.55,g,(s*.80,.1,.60),8,.08,'#4a3426',.055) for s in(-1,1)]; [IK(cyl(.035,2.4,(s*.42,-2.0,.86),W,g,(pi/2-.08,0,0)),.006) for s in(-1,1)]; h=Horse((0,-2.35,0),0,'#7d6a52','#2a2018',.95,seed=5,tack='#5a3a22',parent=g) if horse else None
    def u(t,v=1.0,bump=1):
        for w in WL: w.rotation_euler=(v*t/.6,0,0)
        b.rotation_euler=(.012*nz(t*3.3,1)*bump,.022*nz(t*2.7,2)*bump,0); b.location.z=.016*nz(t*5.1,4)*bump
        if h: h.walk(t*v*.72,.24)
    return g,b,u
class Flies:
    def __init__(s,n,c,r=(.5,.5,.35),z=.0065,seed=1):
        K=mat('#08070a',rough=.5); s.c=V(c); s.r=r; s.P=[(sph(z,(0,0,0),K,None,(1,1.5,.9),8),random.Random(seed*97+i).random()*50) for i in range(n)]
    def u(s,t):
        for o,p in s.P: v=lambda t: s.c+V((s.r[0]*1.7*nz(t*1.05+p,1),s.r[1]*1.7*nz(t*.95+p,5),s.r[2]*1.7*nz(t*1.25+p,9))); o.location=v(t)
# ---------------------------------------------------------------- посуда, фонарь
def bowl(parent=None,loc=(0,0,0),gold=False,food=True,s=1):
    g=empty(loc,parent); g.scale=(s,)*3; M=mat(tex='lacr',rough=.25,spec=.7) if not gold else GOLD(.22); IK(loft([(0,.05,.05),(.012,.052,.052),(.02,.045,.045),(.04,.082,.082),(.075,.108,.108),(.088,.112,.112),(.088,.103,.103),(.05,.080,.080),(.035,.02,.02)],M,g,seg=30,cap=True),.004); torus(.108,.005,(0,0,.087),GOLD(),g)
    if food: IK(sph(.095,(0,0,.055),mat('#ece4cf',tex='limew',rough=.8),g,(1,1,.62),22),.002); [IK(cyl(.0045,.26,(.05+.016*i,.02,.115),mat('#3a1a14',rough=.4),g,(.25,1.12,.3),seg=8),.002) for i in range(2)]; [sph(.014,(.04*math.cos(a),.04*math.sin(a)-.02,.108),mat('#4f8a3c',rough=.5),g,(1.3,1,.6),8) for a in(0,2,4)]
    return g
def lantern(parent=None,loc=(0,0,0),power=30,col='#ffa646',s=1):
    g=empty(loc,parent); g.scale=(s,)*3; P=emat('#ff9a3a',2.0).copy(); o=IK(loft(srings([(-.15,.06,.06),(-.12,.10,.10),(0,.125,.125),(.12,.10,.10),(.15,.06,.06)],3),P,g,seg=20),.005); [torus(r,.005,(0,0,z),mat('#5a1a14',rough=.6),g) for r,z in((.066,-.148),(.127,0),(.066,.148),(.110,-.09),(.110,.09))]; K=mat('#1c1012',rough=.5); IK(cyl(.07,.03,(0,0,.165),K,g),.004); IK(cyl(.07,.03,(0,0,-.165),K,g),.004); tube([(-.06,0,.17),(0,0,.27),(.06,0,.17)],.006,K,g); [tube([(x,0,-.18),(x*1.3,0,-.30)],.005,mat('#b3251f',rough=.8),g) for x in(-.02,0,.02)]
    L=light('POINT',(0,0,0),power,col,.10,parent=g); o.visible_shadow=False; return g,P,L
def tray(parent=None,loc=(0,0,0)):
    g=empty(loc,parent); IK(box((.40,.27,.022),(0,0,0),mat(tex='lacb',rough=.3,spec=.6),.006,parent=g,fit=True),.005); [IK(box((.40,.018,.045),(0,s*.13,.014),mat(tex='lacr',rough=.3),.004,parent=g),.004) for s in(-1,1)]; [IK(box((.018,.27,.045),(s*.195,0,.014),mat(tex='lacr',rough=.3),.004,parent=g),.004) for s in(-1,1)]; return g
class Steam:
    def __init__(s,get,n=3,r=.13,a=.20,col='#e8e2d8',d=(.03,.02,.34),per=1.7): s.P=[Puff(get,per,i*per/n,r*1.3,d,a*.5) for i in range(n)]
    def u(s,t): [p.u(t) for p in s.P]
# ---------------------------------------------------------------- дворцы
def frust(R,m,parent=None,loc=(0,0,0),uv=.5,lift=0,n=1,cap=True,rot=(0,0,0),vs0=None):
    # пирамидальный короб: кольца (z,hx,hy[,подъём углов 0..1]); u — метры вдоль стены, v — вдоль ската
    vs=[];fs=[];us=[]; q=[0]
    for a,b in zip(R,R[1:]): q.append(q[-1]+math.hypot(b[0]-a[0],max(abs(b[1]-a[1]),abs(b[2]-a[2]))*.8 or 0))
    for sd,(ax,ay,bx,by) in enumerate(((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))):
        b0=len(vs)
        for j,r in enumerate(R):
            z,hx,hy=r[:3]; l=(r[3] if len(r)>3 else 0)*lift
            for i in range(n+1):
                t=i/n; x=mix(ax*hx,bx*hx,t); y=mix(ay*hy,by*hy,t); e=abs(2*t-1)**3.5; vs.append((x*(1+.04*l*e),y*(1+.04*l*e),z+l*e))
        for j in range(len(R)-1):
            for i in range(n):
                a=b0+j*(n+1)+i; f=(a,a+1,a+n+2,a+n+1); fs.append(f); g=lambda k:((vs[k][0]*(bx-ax)/2+vs[k][1]*(by-ay)/2)*uv,q[(k-b0)//(n+1)]*uv+(0 if vs0 is None else vs0)); us.append(tuple(g(k) for k in f))
    if cap:
        for j in(0,len(R)-1): z,hx,hy=R[j][:3]; b0=len(vs); vs+=[(-hx,-hy,z),(hx,-hy,z),(hx,hy,z),(-hx,hy,z)]; f=(b0,b0+1,b0+2,b0+3); fs.append(f if j else f[::-1]); us.append(tuple((vs[k][0]*uv,vs[k][1]*uv) for k in fs[-1]))
    me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return obj('fr',me,m,parent,loc,rot,smooth=False)
def lattmat(k): return mat(tex='latt',rough=.7,emit=k,ecol='#ffb050',etex='latt_e')
def hall(w=6,d=4,h=2.2,tiers=1,lit=2.2,plat=.8,ncol=6,ik=.03,dark=False):
    g=empty(); IK(frust([(0,w/2+1.1,d/2+1.1),(plat,w/2+.8,d/2+.8)],mat(tex='rammed',rough=.95),g,uv=.35),ik); z=plat; W=lattmat(lit) if not dark else mat('#1c1416',rough=.8); R=mat(tex='lacr',rough=.45); RF=mat(tex='roofq',rough=.7)
    for k in range(tiers):
        f=1-.26*k; ww,dd,hh=w*f,d*f,h*(1-.20*k); frust([(0,ww/2-.35,dd/2-.35),(hh,ww/2-.35,dd/2-.35)],W,g,(0,0,z),uv=1/1.25*(1/(hh/1.25))*.9 if hh<1.4 else .5,cap=False); n=max(3,int(ncol*f)); [IK(cyl(.10,hh,(-ww/2+.12+i*(ww-.24)/(n-1),sy*(dd/2-.12),z+hh/2),R,g,seg=10),ik*.7) for i in range(n) for sy in(-1,1)]; [IK(cyl(.10,hh,(sx*(ww/2-.12),y,z+hh/2),R,g,seg=10),ik*.7) for sx in(-1,1) for y in(-dd/6,dd/6)]; IK(box((ww,dd,.18),(0,0,z+hh),R,.02,parent=g),ik*.7); [IK(box((ww+.02 if sy else .06,.06 if sy else dd+.02,.10),(0 if sy else sx*ww/2,sy*dd/2,z+.45),R,.01,parent=g),ik*.4) for sx,sy in((0,1),(0,-1),(1,0),(-1,0))]; z+=hh
        e=.85; top=k==tiers-1; Q=[(0,ww/2+e,dd/2+e,1),(.05,ww/2+e+.05,dd/2+e+.05,1),(.22,ww/2+.35,dd/2+.35,.35),(.55,ww/2*.92,dd/2*.70,.05)]+([(1.0,ww/2*.74,dd/2*.32,0),(1.35,ww/2*.64,.06,0)] if top else [(.72,ww/2*.82,dd/2*.55,0)]); IK(frust(Q,RF,g,(0,0,z+.03),uv=.42,lift=.30,n=10),ik)
        if top: IK(box((ww*.68,.20,.24),(0,0,z+1.42),mat('#2c3036',rough=.6),.03,parent=g),ik*.7); [IK(prism([(0,0),(s*.28,.06),(s*.34,.44),(s*.12,.26)],.14,mat('#2c3036',rough=.6),g,(s*ww*.31,0,z+1.44)),ik*.7) for s in(-1,1)]
        z+=.42
    return g
def steps(w,n,loc,d=.32,h=.16,m='stoneq'):
    M=mat(tex=m,rough=.9); [IK(box((w,d*(n-i),h),(loc[0],loc[1]+d*(n-i)/2*0+d*i*.5,loc[2]+h*i+h/2),M,.01,uv=.5),.012) for i in range(n)]
def hills(w,d,amp,loc=(0,0,0),n=70,tex='dryq',seed=0,f=None,uv=.12):
    vs=[];fs=[];us=[]
    H=f or (lambda x,y: amp*(.6*nz(x*.045+seed,y*.0062+seed)+.3*nz(x*.11,y*.014+seed+5)))
    for j in range(n+1):
        for i in range(n+1): x,y=(i/n-.5)*w,(j/n-.5)*d; vs.append((x,y,H(x+loc[0],y+loc[1])))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; q=(a,a+1,a+n+2,a+n+1); fs.append(q); us.append(tuple((vs[k][0]*uv,vs[k][1]*uv) for k in q))
    return obj('hl',mesh(vs,fs,us),mat(tex=tex,rough=1,bump=.3),None,loc),H
def greatwall(path,H,step=1.5,w=1.5,h=2.0,tower=9):
    # path(s)->(x,y); сегменты стены по рельефу
    M=mat(tex='rammed',rough=.95); seg=empty(); IK(box((w,step*1.12,h+3),(0,0,h/2-1.5),M,0,parent=seg,uv=.35),.03); [IK(box((.22,.52,.42),(sx*(w/2-.11),sy*.38,h+.2),M,.0,parent=seg,uv=.5),.025) for sx in(-1,1) for sy in(-1,1)]; G=group(seg); tw=empty(); IK(frust([(-3,1.7,1.7),(3.3,1.35,1.35)],mat(tex='rammed',rough=.95),tw,uv=.35),.04); [IK(box((.5,.3,.5),(1.15*sx if sy==0 else x,1.15*sy if sy else x,3.5),M,0,(0,0,0 if sy else pi/2),tw,uv=.5),.03) for sx,sy in((1,0),(-1,0),(0,1),(0,-1)) for x in(-.9,0,.9)]; IK(box((1.6,1.6,1.1),(0,0,3.8),mat(tex='lacr',rough=.6),.02,parent=tw),.03); IK(frust([(0,1.45,1.45,1),(.06,1.5,1.5,1),(.35,1.0,1.0,.2),(.85,.55,.06,0)],mat(tex='roofq',rough=.7),tw,(0,0,4.3),uv=.6,lift=.2,n=8),.03); TW=group(tw); s=0; i=0; O=[]
    while True:
        p=path(s); 
        if p is None: break
        q=path(s+.05) or p; x,y=p; a=math.atan2(q[1]-y,q[0]-x)-pi/2; z=H(x,y); z2=H(q[0],q[1]); sl=math.atan2(z2-z,.05) if q!=p else 0; ginst(G,(x,y,z),(cl(sl,-.5,.5),0,a)); 
        if i%tower==4: ginst(TW,(x,y,z),(0,0,a)); O.append(V((x,y,z)))
        s+=step; i+=1
    return O
def banner(parent=None,loc=(0,0,0),h=3.2,w=.75,l=1.5,sw=True):
    g=empty(loc,parent); IK(cyl(.022,h,(0,0,h/2),mat('#4a2018',rough=.6),g,seg=10),.006); IK(cyl(.016,w+.12,(0,0,h-.10),mat('#4a2018'),g,(0,pi/2,0),seg=8),.005); IK(sph(.045,(0,0,h+.03),GOLD(),g,seg=10),.004); n=10; vs=[];fs=[];us=[]
    for j in range(n+1):
        for i in range(5): vs.append(((i/4-.5)*w,-.03,-j/n*l))
    for j in range(n):
        for i in range(4): a=j*5+i; fs.append((a+5,a+6,a+1,a)); us.append(((i/4,1-(j+1)/n),((i+1)/4,1-(j+1)/n),((i+1)/4,1-j/n),(i/4,1-j/n)))
    o=obj('bn',mesh(vs,fs,us),mat(tex='bannerq',rough=.9),g,(0,0,h-.11)); IK(o,.006)
    def u(t,k=1): o.data.vertices.foreach_set('co',[c for j in range(n+1) for i in range(5) for c in((i/4-.5)*w+.03*k*math.sin(t*3+j*.5)*(j/n),-.03+(.20*math.sin(t*4.2-j*.62+i*.35)+.22*k)*(j/n)**1.3*k,-j/n*l*(1-.03*k))]); o.data.update()
    u(0); return g,u
# ---------------------------------------------------------------- гробница
def mercury(name='merc',k=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new; b.inputs['Base Color'].default_value=(.62,.68,.74,1); b.inputs['Metallic'].default_value=1; b.inputs['Roughness'].default_value=.07; b.inputs['Emission Color'].default_value=(.45,.62,.8,1); b.inputs['Emission Strength'].default_value=.05*k
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.name='MV'; no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=1.5; no.inputs['Distortion'].default_value=.8; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.12; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],no.inputs['Vector']); L(no.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def flow(m,t,v=(0,-.5,.25)): m.node_tree.nodes['MV'].inputs['Location'].default_value=(v[0]*t,v[1]*t,v[2]*t)
def ribbon(path,w,m,z=.02,n=80):
    vs=[];fs=[];us=[]
    for i in range(n+1):
        u=i/n; x,y=path(u); x2,y2=path(u+.01); d=V((x2-x,y2-y,0)).normalized(); q=V((-d.y,d.x,0))*(w(u) if callable(w) else w)/2; vs+=[(x-q.x,y-q.y,z),(x+q.x,y+q.y,z)]
    for i in range(n): a=2*i; fs.append((a,a+1,a+3,a+2)); us.append(((0,i/n),(1,i/n),(1,(i+1)/n),(0,(i+1)/n)))
    o=obj('rib',mesh(vs,fs,us),m); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
    return o
def claygroups(n=5): 
    out=[]
    for i in range(n): p=SOL(i,True); out.append(group(p.root))
    return out
def army(G,xs,ys,z=0,yaw=0,skip=lambda i,j:False,seed=3,s=1):
    r=random.Random(seed)
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            k=r.randrange(len(G)); a=r.gauss(0,.03)
            if not skip(i,j): ginst(G[k],(x,y,z),(0,0,yaw+a),s*r.uniform(.97,1.04))
def pillar(x,y,h=4,r=.24,m='lacr'): IK(cyl(r,h,(x,y,h/2),mat(tex=m,rough=.6),seg=20),.014); IK(box((r*3,r*3,.2),(x,y,.1),mat(tex='stoneq',rough=.9),.03),.012); IK(box((r*3.4,r*3.4,.24),(x,y,h-.12),mat(tex='lacb',rough=.5),.03),.012)
def brazier(loc,power=120,s=1,parent=None,h=.95):
    g=empty(loc,parent); g.scale=(s,)*3; M=METAL('#6a5a3a',.45); IK(cyl(.03,h-.1,(0,0,(h-.1)/2),M,g),.006); [IK(tube([(0,0,.22),(.16*math.cos(a),.16*math.sin(a),.08),(.22*math.cos(a),.22*math.sin(a),0)],.018,M,g),.005) for a in(0,2.1,4.2)]; IK(loft([(0,.06,.06),(.05,.15,.15),(.14,.21,.21),(.15,.22,.22),(.15,.18,.18),(.08,.05,.05)],M,g,(0,0,h-.12),seg=22),.006); F=Fire([(loc[0],loc[1]-.02,loc[2]+(h-.03)*s,.40*s,.62*s),(loc[0]+.06*s,loc[1]+.03,loc[2]+(h-.04)*s,.30*s,.44*s)],8); L=light('POINT',(loc[0],loc[1]-.05,loc[2]+(h+.25)*s),power,'#ff9440',.12); L.data.use_shadow=True
    def u(t): F.u(t+loc[0]); L.data.energy=power*(1+.13*nz(t*6,loc[0])+.07*nz(t*13,loc[1]))
    return u
def slab(w,h,loc,t=.45,parent=None): return IK(box((w,t,h),loc,mat(tex='gateq',rough=.9,bump=.3),.02,parent=parent,fit=True),.02)
def dustcloud(n,loc,r,seed=1,c='#8a7a66',a=.35):
    R=random.Random(seed); P=[]
    for i in range(n): m=emat(c,.25,a,tex='puff',alphatex=True).copy(); o=plane(1,1,(0,0,-9),m); o.visible_shadow=False; P.append((o,m,R.uniform(-1,1),R.uniform(-.4,.4),R.uniform(.2,1),R.uniform(.7,1.3)))
    def u(t,k=1):   # t — от удара
        cm=bpy.context.scene.camera.location
        for o,m,x,y,z,s in P:
            q=cl(t/1.6); e=eo(q); p=V(loc)+V((x*r*(.5+.9*e),y*r*(.4+e),z*r*.55*e)); o.location=p if t>0 else (0,0,-9); o.rotation_euler=(p-cm).to_track_quat('Y','Z').to_euler(); w=r*s*(.35+.9*e); o.scale=(w,w,w); m.node_tree.nodes['AL'].inputs[1].default_value=a*k*(1-q)**1.2*min(1,t*12) if t>0 else 0
    return u
