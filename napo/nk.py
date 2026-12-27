# Кит серии «Наполеон» (остров Святой Елены, 1819 и 1840): Наполеон, садовник, ты — английский офицер (молодой и седой), солдаты, двууголка, дом Лонгвуд, окно со ставнями и дыркой, кукла из подушки, подзорная труба, пушки, корабли, обрыв, могила в долине, четыре гроба
import os
from pk import *
SK.update({k:'skin_'+k for k in('b1','b2','b3','b4','b5','ik','ikd')})
def mirrortex():
    for M_ in bpy.data.materials:
        if M_.use_nodes:
            for n in M_.node_tree.nodes:
                if n.type=='TEX_IMAGE' and n.image and any(k in n.image.name+n.image.filepath for k in('lime','sand','ochre','rockb','rockd','grass','soil','leaf','shutw')): n.extension='MIRROR'
O_='#d9a860'; GR_='#3f7a56'; SKY_D=('#e8c8a8','#6d93c4')
NP_BOOT='#17120f'
# ---------------------------------------------------------------- головные уборы
def bic(par=None,loc=(0,0,0),rot=(0,0,0),s=1,c='#1d1b23',I=None,z=.318,cock=True):   # двууголка поперёк: полумесяц, петля и кокарда
    g=empty(loc,par,rot); g.scale=(s,)*3; I=I or (lambda o,k=1:ink(o,.0062*k)); H=.262
    R=[(z,.205,.150),(z+.006,.285,.182),(z+.030,.318,.186),(z+.085,.302,.158),(z+.145,.252,.118),(z+.200,.178,.080),(z+.240,.100,.050),(z+.258,.045,.026),(z+H,.01,.01)]
    o=loft(srings(R,4),mat(c,rough=.88,sheen=.4),g,seg=56)
    for v in o.data.vertices:
        a=min(1.05,abs(v.co.x)/.318); u=(v.co.z-z)/H; v.co.z-=.060*a**2.1*(1-.5*u); v.co.y*=1-.28*a**2; v.co.y+=-.012*math.sin(cl(u)*pi)*(1 if v.co.y<0 else -1)
    o.data.update(); I(o,1.1)
    for q in(-1,1):   # край отворота
        P=[]; 
        for i in range(25): x=-.300+.600*i/24; a=abs(x)/.318; zt=z+.006+.236*(1-a**2.0)**.62; yy=(.030+.030*(1-a))*1; P.append((x,q*(yy+.012)*(1-.28*a*a),zt-.060*a**2.1*(1-.25)))
        tube(P,.0055,mat('#34303c',rough=.7),g)
    if cock:
        x=-.105; I(prism([(-.011,-.085),(.011,-.085),(.013,.085),(-.013,.085)],.010,mat('#0f0d12',rough=.4),g,(x,-.166,z+.095),(-.22,-.10,.16)),.6)
        for r_,cc,d_ in((.034,'#c0282a',0),(.024,'#f0ece0',.006),(.013,'#2a4a9a',.012)): I(cyl(r_,.010,(x-.002,-.166-d_,z+.098),mat(cc,rough=.7),g,(pi/2-.22,0,.16),seg=20),.35)
    return g
def shako(p,w=.152,plume='#f2ede0',tip='#c22c26',cord='#f0e6c8'):
    H=empty((0,0,0),p.head,(-.05,0,0)); I=p.I; K=mat('#1b1a20',rough=.55,sheen=.2); G=GOLD(.28)
    I(loft([(.300,w+.012,.164,2.4),(.306,w+.020,.172,2.4),(.345,w+.018,.170,2.4),(.400,w+.013,.164,2.4),(.545,w-.004,.138,2.3),(.558,w+.004,.146,2.3),(.572,w+.002,.144,2.3),(.580,w-.010,.132,2.3),(.583,.02,.02)],K,H,seg=30),1.05); I(loft([(.304,w+.023,.175,2.4),(.336,w+.023,.175,2.4)],mat(cord,rough=.7),H,seg=30,cap=False),.5)
    I(prism([(-.128,.01),(-.095,-.052),(0,-.082),(.095,-.052),(.128,.01)],.011,mat('#0b0a0d',rough=.14,spec=.8),H,(0,-.156,.306),(-1.18,0,0),bevel=.003),.8)
    I(loft([(-.066,.026,.012,2),(-.045,.050,.016,2),(.0,.058,.018,2),(.045,.046,.014,2),(.070,.020,.010,2)],G,H,(0,-.158,.440),(.10,0,0),seg=22),.6); [I(sph(.011,(x,-.148,.522+.006*(x==0)),G,H,seg=10),.4) for x in(-.024,0,.024)]; I(torus(.026,.006,(0,-.177,.440),mat('#8a5a1c',rough=.5),H,(pi/2,0,0),n=18),.2)
    [I(tube([(s*(w+.010),-.02,.535),(s*.125,-.136,.420),(s*.06,-.172,.372),(0,-.181,.360)],.0085,mat(cord,rough=.8),H,smooth=True),.4) for s in(-1,1)]
    M1,M2=mat(plume,rough=1),mat(tip,rough=1); I(loft(srings([(.560,.012,.012),(.585,.026,.024),(.650,.034,.030)],3),M1,H,(0,-.105,0),seg=14),.6); I(loft(srings([(.645,.034,.030),(.70,.034,.030),(.755,.022,.020),(.775,.005,.005)],3),M2,H,(0,-.105,0),seg=14),.6); p.hatg=H; return H
def tophat(p,w=.152,c='#1a1a20'):
    H=empty((0,0,0),p.head,(-.07,0,0)); I=p.I; I(loft(srings([(.330,.02,.02),(.328,.18,.18),(.334,.222,.236),(.344,.226,.240),(.350,w+.018,.160),(.42,w+.004,.148),(.55,w+.006,.150),(.590,w+.014,.158),(.598,w+.002,.146),(.600,.02,.02)],3),mat(c,rough=.35,sheen=.4),H,seg=34),1); I(loft([(.352,w+.022,.164),(.392,w+.013,.156)],mat('#2e2a34',rough=.8),H,seg=34,cap=False),.4); p.hatg=H; return H
# ---------------------------------------------------------------- люди
def shoulders(p,c=None):   # эполеты
    G=c or GOLD(.3); f=.225*getattr(p,'fk',1)
    for s in(-1,1):
        g=empty((s*f,0,1.198),p.body,(0,s*.22,0)); p.I(sph(.066,(s*.012,0,.012),G,g,(1.05,.95,.34),16),.6)
        for j in range(9): a=-1.35+2.7*j/8; x,y=s*(.012+.064*math.cos(a)),.060*math.sin(a); p.I(tube([(x,y,.010),(x+s*.012*math.cos(a),y*1.12,-.030),(x+s*.012*math.cos(a),y*1.14,-.062)],.0075,G,g,smooth=True),.25)
def bakes(p,k=1.0):   # бакенбарды
    [p.I(loft([(-.075,.010,.022,2.2),(-.055,.016,.036,2.3),(.0,.014,.034,2.3),(.075,.012,.026,2.3),(.08,.006,.01)],p.HM,p.head,(s*(.152*p.hw+.002),-.052,.185),(0,0,0),seg=12),.6) for s in(-1,1)]
def tuck(p,c,z=.985,x=.055):   # правая рука за бортом жилета (на экране слева)
    [setattr(o,'hide_render',True) for o in grp(p.arm[0][2])]; M=mat(c,rough=.9); f=p.fk; y=-.143*f
    p.I(loft([(-.055,.040,.018),(-.040,.080,.034),(.0,.096,.044),(.038,.082,.036),(.052,.045,.018)],M,p.body,(x,y+.010,z),(.04,0,0),seg=22),.9); p.I(tube([(x-.088,y-.012,z-.060),(x-.094,y-.034,z-.02),(x-.092,y-.038,z+.02),(x-.080,y-.014,z+.062)],.0085,M,p.body,smooth=True),.6); p.tk=V((x-.062,y-.016,z))
def tucked(p): p.L=p.tk; p.eh[0]=V((-1,.22,-.42))
def NB(hat=True,tk=False,coat='c_nb',**k):   # Наполеон: полный, чёлка запятой, двууголка поперёк; молчит
    a=dict(cloth=coat,sleeve=coat+'s',skin='b1',hair='slick' if 0 else 'short',hc='#3e2618',leg='#ece4d2',seed=201,brow=1.0,hands=('relax','relax'),kind='coat',fat=1.16,nose=1.10,eyeR=.053,headw=1.07,h=.93); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=a['headw']; I=p.I
    I(tube([(.01,-.10,.415),(-.012,-.150,.385),(-.040,-.158,.345),(-.036,-.160,.318),(-.016,-.158,.312)],.0135,p.HM,p.head,smooth=True,taper=lambda u:1.25-.75*u),.5); [I(tube([(x0,-.135,.375),(x0*1.15,-.150,.345),(x0*1.22,-.148,.322)],.015,p.HM,p.head,smooth=True,taper=lambda u:1.1-.6*u),.4) for x0 in(-.095,.075,.115)]
    ucollar(p,'#b8322c' if coat=='c_nb' else '#6a6a70'); boots(p,NP_BOOT,cuff=True); I(sph(.034,(0,p.front(.075)+.012,.062),p.S,p.head,(1.35,.8,.62),14),.5)
    if hat: p.hatg=bic(p.head,I=I,s=1.03,rot=(-.05,0,0))
    if tk: tuck(p,'#f2ecdc')
    return p
def GD(hat=True,tk=True,**k):   # садовник: то же лицо, щетина, соломенная шляпа по брови, рука за жилетом, белые лосины и хорошие сапоги
    a=dict(cloth='c_gd',sleeve='c_gds',skin='b4',hair='short',hc='#3e2618',leg='#ece4d2',seed=202,brow=1.0,hands=('relax','relax'),kind='coat',fat=1.14,nose=1.10,eyeR=.053,headw=1.07,h=.93); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=a['headw']; I=p.I; boots(p,NP_BOOT,cuff=True)
    I(torus(.092,.026,(0,-.004,1.262),mat('#8a3a30',rough=.95),p.body),.8); I(prism([(-.05,.01),(.05,.01),(.012,-.105),(-.02,-.09)],.016,mat('#7c322a',rough=.95),p.body,(.02,-.118,1.225),(-.22,0,.1)),.6)
    if hat: strawhat(p,.160,1.12); p.hatg.location=(0,-.012,-.052); p.hatg.rotation_euler=(.10,0,0)
    if tk: tuck(p,'#7a5a38')
    return p
def ME(old=False,hat=True,coat=None,**k):   # ты — английский офицер: рыжий, веснушки, бакенбарды; через 19 лет — седой, в морщинах
    c=coat or ('c_old' if old else 'c_of'); a=dict(cloth=c,sleeve=c+'s',skin='b3' if old else 'b2',hair=('short' if hat else 'grey') if old else 'short',hc='#c9c4ba' if old else '#a34e22',leg='#3a3f4c' if old else '#8b90a0',seed=211,brow=1.15 if old else 1.05,hands=('relax','relax'),kind='coat',fat=.98 if old else .92,nose=1.22,eyeR=.054,headw=.98,old=old,h=.97 if old else 1.0); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=a['headw']; bakes(p); boots(p)
    if old: p.I(torus(.092,.024,(0,-.004,1.262),mat('#e8e2d2',rough=.95),p.body),.7); hat and tophat(p,.150)
    else: ucollar(p,'#2c4f86'); shoulders(p); hat and shako(p)
    return p
def RC(i=0,hat=True,**k):   # солдат в красном
    a=dict(cloth='c_rc',sleeve='c_rcs',skin=('p3','n1','p4','b2')[i%4],hair='short',hc=('#4a2c1a','#1c1512','#8a6238','#6a3a1c')[i%4],leg='#8b90a0',seed=220+i,beard=('mustache',None,None,'mustache')[i%4],brow=(1.25,1,1.1,.9)[i%4],hands=('relax','relax'),kind='coat',fat=(1.04,.94,1.14,.98)[i%4],nose=(1.1,.95,1.3,1.05)[i%4],headw=(1,.96,1.06,1)[i%4]); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=a['headw']; ucollar(p,'#e8c85a'); boots(p); hat and shako(p,tip='#f2ede0'); return p
def FR(i=0,off=False,**k):   # 1840: французские рабочие; off — чиновник в цилиндре
    a=dict(cloth='c_nvy' if off else 'c_fr',sleeve='c_nvys' if off else 'c_frs',skin=('p3','n1','p1')[i%3],hair='short',hc=('#2a1c14','#5a3a22','#1c1512')[i%3],leg='#4a4640',seed=240+i,beard=('mustache','big',None)[i%3],brow=1.1,hands=('relax','relax'),kind='coat',fat=(1.0,1.12,.94)[i%3],nose=(1.15,1.0,1.25)[i%3],hat=None if off else 'cap'); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=1; boots(p); off and tophat(p); return p
# ---------------------------------------------------------------- предметы
def spade(par=None,loc=(0,0,0),rot=(0,0,0)):   # остриё в нуле, черенок вверх
    g=empty(loc,par,rot); W=mat('#9a7044',tex='wood_desk',rough=.8,tint='#c09060'); M=METAL('#6a6c72',.4); IK(prism([(-.095,.30),(.095,.30),(.088,.06),(0,0),(-.088,.06)],.014,M,g,bevel=.003),.005); IK(cyl(.017,.86,(0,0,.70),W,g,seg=12),.004); IK(cyl(.015,.17,(0,0,1.13),W,g,(0,pi/2,0),seg=12),.004); return g
def tele(par=None,loc=(0,0,0),rot=(0,0,0),s=1,glass=None):   # подзорная труба вдоль -Y: u(e) — раздвинута 0..1
    g=empty(loc,par,rot); g.scale=(s,)*3; G=GOLD(.22); L_=mat('#4a2a1a',tex='wood_dark',rough=.5); S=[]
    IK(cyl(.020,.16,(0,-.08,0),G,g,(pi/2,0,0),seg=18),.0035); IK(cyl(.028,.018,(0,-.008,0),G,g,(pi/2,0,0),seg=18),.003)
    a=empty((0,0,0),g); IK(cyl(.027,.20,(0,-.10,0),G,a,(pi/2,0,0),seg=20),.0035); IK(cyl(.031,.016,(0,-.010,0),G,a,(pi/2,0,0),seg=20),.003)
    b=empty((0,0,0),g); IK(cyl(.036,.26,(0,-.13,0),L_,b,(pi/2,0,0),seg=22),.004); [IK(cyl(.040,.022,(0,y,0),G,b,(pi/2,0,0),seg=22),.003) for y in(-.012,-.250)]; IK(torus(.036,.006,(0,-.262,0),G,b,(pi/2,0,0)),.002); cyl(.033,.004,(0,-.255,0),glass or mat('#27405a',rough=.03,spec=1.0,emit=.15,ecol='#6fa0d8'),b,(pi/2,0,0),seg=22)
    def u(e): a.location.y=-.13*e-.01; b.location.y=-.30*e-.02
    u(1); return g,u
def cannon(par=None,loc=(0,0,0),yaw=0,s=1):   # гарнизонная пушка, дуло к -Y
    g=empty(loc,par,(0,0,yaw)); g.scale=(s,)*3; B=METAL('#33353c',.42); W=mat('#7a3a26',tex='wood_dark',rough=.8,tint='#b06a48'); H=empty((0,0,.74),g,(.07,0,0)); IK(loft(srings([(-.98,.03,.03),(-.93,.062,.062),(-.87,.035,.035),(-.83,.14,.14),(-.80,.185,.185),(-.30,.165,.165),(-.28,.18,.18),(-.22,.18,.18),(-.20,.158,.158),(.72,.112,.112),(.80,.110,.110),(.86,.150,.150),(.94,.152,.152),(.98,.12,.12)],2),B,H,rot=(pi/2,0,0),seg=22),.010); cyl(.078,.006,(0,-.985,0),mat('#050405',rough=1),H,(pi/2,0,0),seg=18); IK(cyl(.05,.50,(0,.02,-.02),B,H,(0,pi/2,0),seg=12),.006)
    for q in(-1,1): IK(prism([(-.62,.18),(.86,.18),(.86,.34),(.52,.36),(.50,.52),(.18,.54),(.16,.72),(-.52,.72),(-.62,.60)],.10,W,g,(q*.24,0,0),(0,0,pi/2),bevel=.01),.008)
    [IK(cyl(.17,.09,(q*.36,y,.17),W,g,(0,pi/2,0),seg=18,bev=.01),.007) for q in(-1,1) for y in(-.42,.62)]; IK(box((.50,.10,.12),(0,-.42,.20),W,.01,parent=g),.005); IK(box((.50,.10,.12),(0,.62,.20),W,.01,parent=g),.005); g['mz']=1; return g
def balls(par=None,loc=(0,0,0),r=.09): g=empty(loc,par); [IK(sph(r,(x*r*2,y*r*2,r+z*r*1.55),METAL('#2a2b30',.4),g,seg=14),.005) for z,L in enumerate(([(-1,-.6),(0,-.6),(1,-.6),(-.5,.27),(.5,.27),(0,1.1)],[(-.5,-.3),(.5,-.3),(0,.5)],[(0,0)])) for x,y in L]; return g
def ship(par=None,loc=(0,0,0),yaw=0,s=1,flag=True):   # трёхмачтовик, нос к -Y
    g=empty(loc,par,(0,0,yaw)); g.scale=(s,)*3; W=mat('#2a2024',rough=.8); Y=mat('#d8b060',rough=.8); IK(loft(srings([(-5.2,.10,1.0),(-4.6,.9,1.25),(-2,1.5,1.35),(2.4,1.5,1.45),(4.4,1.25,1.6),(4.8,1.0,1.5)],3),W,g,(0,0,.8),(pi/2,0,0),seg=22),.05); [IK(box((.06,7.6,.34),(q*1.50,.4,1.25),Y,.01,parent=g),.02) for q in(-1,1)]; [box((.09,.30,.26),(q*1.52,-2.6+1.0*i,1.25),mat('#0c0a0c'),0,parent=g) for q in(-1,1) for i in range(7)]; IK(cyl(.09,3.0,(0,-6.2,2.5),W,g,(pi/2+.35,0,0),seg=8),.03); C=mat('#efe4c8',tex='turb',rough=.95)
    for y,h in((-2.8,8.6),(.4,10),(3.4,7.6)):
        IK(cyl(.12,h,(0,y,h/2+1.2),W,g,seg=10),.03)
        for j,(w,z0,z1) in enumerate(((2.5,2.5,.42*h+1),(2.1,.42*h+1.3,.70*h+1),(1.5,.70*h+1.3,.92*h+1.0))): o=IK(prism([(-w,z0),(w,z0),(w*.82,z1),(-w*.82,z1)],.05,C,g,(0,y-.35,0)),.03); IK(cyl(.06,w*1.8,(0,y-.30,z1+.06),W,g,(0,pi/2,0),seg=8),.02)
    if flag: IK(plane(1.9,1.0,(.0,5.4,4.4),mat(tex='ujack',rough=.9),(0,0,pi/2+.3),g),.02); cyl(.05,3.2,(0,4.7,3.4),W,g,seg=8)
    return g
def tree(par=None,loc=(0,0,0),s=1,seed=1,h=2.6,lean=.5,tex='leafd'):   # кривое дерево, пригнутое ветром
    g=empty(loc,par); g.scale=(s,)*3; R=random.Random(seed); IK(tube([(0,0,0),(.1*lean,0,h*.4),(.5*lean,.05,h*.75),(1.0*lean,.05,h)],.13,mat('#5a4636',tex='wood_dark',rough=1),g,smooth=True,taper=lambda u:1.3-.75*u),.012)
    for i in range(6): leafb(g,(1.0*lean+R.uniform(-.7,.9),R.uniform(-.6,.6),h+R.uniform(-.25,.6)),R.uniform(.45,.75),seed*7+i,tex,(1.25,1,.62))
    return g
def leafb(par=None,loc=(0,0,0),r=.5,seed=1,tex='leafg',sc=(1,1,.85),th=.010,nb=.22):   # лохматый куст-шар
    o=sph(r,loc,mat(tex=tex,rough=1,bump=.4),par,sc,26)
    for v in o.data.vertices: d=v.co.normalized(); q=1+nb*nz(d.x*2.6+seed*3.1,d.y*2.6+d.z*3+seed)+nb*.6*nz(d.x*6.5+seed,d.z*6.5+d.y*5); v.co=d*r*q
    o.data.update(); return ink(o,th)
def flower(par,loc,c='#d84a3a',h=.30,seed=0): g=empty(loc,par); R=random.Random(seed); IK(tube([(0,0,0),(.02,0,h*.6),(.01,0,h)],.007,mat('#4a7a3a'),g,smooth=True),.002); [IK(sph(.030,(.01+.034*math.cos(a),-.01,h+.034*math.sin(a)),mat(c,rough=.9),g,(1,.6,1),10),.003) for a in np_(0,2*pi*.8,5)]; IK(sph(.022,(.01,-.02,h),mat('#f0c84a'),g,seg=10),.002); [IK(sph(.05,(q*.05,0,h*.35),mat('#4a8040',rough=1),g,(1,.3,.5),10,(0,q*.6,0)),.003) for q in(-1,1)]; return g
def bird(par=None,s=1,c='#6a6470'):   # пташка (бюльбюль-«проволочная птица»): u(t) — клюёт, вертит головой
    g=empty((0,0,0),par); g.scale=(s,)*3; B=mat(c,rough=.95); W=mat('#efe6d2',rough=.95); K=mat('#17141a',rough=.6); b=empty((0,0,.085),g); IK(sph(.060,(0,0,0),B,b,(.86,1.15,.92),20),.0035); IK(sph(.046,(0,-.022,-.012),W,b,(.86,1.05,.85),16),.0028); IK(prism([(-.022,0),(.022,0),(.030,.12),(-.030,.12)],.010,K,b,(0,.055,.0),(-1.15,0,0)),.003); h=empty((0,-.048,.052),b); IK(sph(.038,(0,0,0),B,h,seg=18),.0032); IK(loft([(0,.012,.010),(.034,.002,.002)],mat('#e0a030',rough=.5),h,(0,-.034,-.004),(pi/2,0,0),seg=8),.0022); [IK(sph(.0095,(q*.026,-.022,.008),K,h,seg=10),.0) if 0 else sph(.0095,(q*.026,-.022,.008),K,h,seg=10) for q in(-1,1)]; [sph(.003,(q*.030,-.031,.012),emat('#ffffff',1.5),h,seg=6) for q in(-1,1)]; IK(sph(.020,(0,.004,.034),K,h,(.9,1.3,.5),12),.002); W_=[]
    for q in(-1,1): a=empty((q*.046,.0,.012),b); IK(sph(.052,(q*.004,.022,-.006),mat('#54505c',rough=.95),a,(.22,1.2,.62),14),.0028); W_.append(a)
    [IK(tube([(q*.02,0,.036),(q*.022,-.006,.0),(q*.022,-.026,.0)],.0035,mat('#d08a30'),g),.0012) for q in(-1,1)]
    return g,b,h,W_
def journal(loc=(0,0,.0),yaw=0,tex='jr_b',w=.62,tilt=-pi/2): return Page(tex,w,loc,tilt,yaw)
# ---------------------------------------------------------------- окно, ставни, дырка
def board(w,h,hole,par,side=1,th=.045,tf='shutb',tb='shutw',uv=.62):   # ставень из досок с настоящей дыркой; от петли (x=0) внутрь; side: 1 — вправо, -1 — влево
    hx,hz,hr=hole if hole else (w/2,h/2,0); n=30; CR=[math.atan2(y-hz,x-hx)%(2*pi) for x,y in((0,0),(w,0),(w,h),(0,h))]; A=sorted([a for a in[2*pi*i/n for i in range(n)] if min(abs(a-q) for q in CR)>.06]+CR); Q=[];Pi=[]
    for a in A:
        c,s=math.cos(a),math.sin(a); k=min([((w-hx)/c if c>1e-9 else (-hx/c if c<-1e-9 else 1e9)),((h-hz)/s if s>1e-9 else (-hz/s if s<-1e-9 else 1e9))]); Q.append((hx+c*k,hz+s*k)); r_=hr*(1+.10*math.sin(a*5+1)+.07*math.sin(a*9)) if hr else .0005; Pi.append((hx+c*r_,hz+s*r_))
    N=len(A); vs=[(side*x,y,z) for y in(-th/2,th/2) for L in(Pi,Q) for x,z in L]; F=[];U=[]; uvf=lambda i:((vs[i][0])*uv+.5,vs[i][2]*uv)
    fr=[];bk_=[]
    for i in range(N):
        j=(i+1)%N; fr.append((i,j,N+j,N+i)); bk_.append((2*N+i,3*N+i,3*N+j,2*N+j)); bk_.append((i,2*N+i,2*N+j,j)); fr.append((N+i,N+j,3*N+j,3*N+i))
    fs=fr+bk_; me=mesh(vs,fs,[[uvf(k) for k in f] for f in fs]); me.materials.append(mat(tex=tf,rough=.8,bump=.3)); me.materials.append(mat(tex=tb,rough=.95,bump=.3)); 
    for i,p in enumerate(me.polygons): p.material_index=0 if i<len(fr) else 1
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=obj('bd',me,None,par,smooth=False); ink(o,.006)
    B=mat(tex=tb,rough=.95,tint='#d8b890'); K=METAL('#3a3a40',.5)
    for z in(.16,h-.16): IK(box((w*.92,.035,.10),(side*w/2,th/2+.018,z),B,.008,parent=par,uv=.8),.005); IK(box((w*.62,.012,.045),(side*w*.31,-th/2-.007,z),K,.004,parent=par),.004); [IK(sph(.012,(side*x,-th/2-.014,z),K,par,seg=8),.002) for x in(.06,w*.54)]
    return o
class Win:   # окно в стене y=0..t; фасад к -Y; ставни снаружи; внутри комната
    def __init__(s,w=1.10,h=1.50,z0=.90,hole=(1,.30,.86,.030),wall='ochre',W=(4.4,3.6),tint=None,th=.34,loc=(0,0,0),yaw=0,frame_='#efe6d2',glass=True,uv=.4,shut=('shutb','shutw'),sash=True):
        g=s.g=empty(loc,None,(0,0,yaw)); M=mat(tex=wall,rough=.95,tint=tint,bump=.2); X,Z=W; s.w,s.h,s.z0=w,h,z0; T_=th
        for sz,l in(((X/2-w/2,T_,Z),(-(X+w)/4,T_/2,Z/2)),((X/2-w/2,T_,Z),((X+w)/4,T_/2,Z/2)),((w,T_,z0),(0,T_/2,z0/2)),((w,T_,Z-z0-h),(0,T_/2,(Z+z0+h)/2))): box(sz,l,M,0,parent=g,uv=uv)
        F=mat(frame_,rough=.7); y=.10; [IK(box(q,l,F,.010,parent=g),.006) for q,l in(((w+.20,.10,.10),(0,-.02,z0+h+.05)),((w+.30,.20,.08),(0,-.06,z0-.04)),((.09,.08,h),(-w/2-.045,-.015,z0+h/2)),((.09,.08,h),(w/2+.045,-.015,z0+h/2)),*((((.055,.05,h),(0,y,z0+h/2)),((w,.042,.045),(0,y,z0+h*.34)),((w,.042,.045),(0,y,z0+h*.67))) if sash is True else (((w,.042,.05),(0,y,z0+h*.30)),) if sash else ()),((.06,.07,h),(-w/2+.03,y,z0+h/2)),((.06,.07,h),(w/2-.03,y,z0+h/2)),((w,.062,.06),(0,y,z0+.03)),((w,.062,.06),(0,y,z0+h-.03)))]
        if glass: s.gl=plane(w,h,(0,y+.01,z0+h/2),mat('#bcd8ea',rough=.03,alpha=.07,spec=1.0),parent=g)
        s.L=[]
        for i,sd in enumerate((1,-1)): e=empty((-sd*(w/2+.03),-.075,z0),g); board(w/2+.02,h,hole[1:] if hole and hole[0]==i else None,e,sd,tf=shut[0],tb=shut[1]); s.L.append((e,sd))
        s.hole=None
        if hole: i=hole[0]; sd=(1,-1)[i]; s.hole=V((-sd*(w/2+.03)+sd*hole[1],-.075,z0+hole[2]))
    def set(s,a,b): [setattr(e,'rotation_euler',(0,0,-sd*q)) for (e,sd),q in zip(s.L,(a,b))]
def dummy(par=None,loc=(0,0,0),yaw=0,hat=True,face=True):   # кукла: стул, шинель, подушка, двууголка; «лицо» к -Y
    g=empty(loc,par,(0,0,yaw)); W=mat(tex='wood_dark',rough=.5); C=mat('#84868f',rough=.95); IK(box((.52,.50,.07),(0,0,.46),mat('#8a2f34',tex='velvet',tint='#b04048',rough=.9),.025,parent=g),.006); [IK(cyl(.024,.46,(x*.22,y*.21,.23),W,g,seg=10),.005) for x in(-1,1) for y in(-1,1)]; IK(box((.50,.05,.62),(0,.24,.80),W,.02,parent=g),.006); [IK(tube([(x*.25,.22,.72),(x*.27,-.02,.74),(x*.26,-.20,.70),(x*.25,-.21,.47)],.022,W,g,smooth=True),.005) for x in(-1,1)]
    IK(loft(srings([(.50,.27,.22),(.62,.29,.22),(.86,.27,.19),(1.06,.285,.165),(1.17,.265,.145),(1.235,.18,.12),(1.26,.10,.09)],3),C,g,(0,.02,0),seg=34),.007); IK(loft([(1.20,.125,.115),(1.26,.145,.130),(1.35,.150,.135),(1.352,.13,.115)],C,g,(0,.03,0),seg=28,cap=False),.006); [IK(tube([(s*.25,.02,1.15),(s*.335,-.02,.95),(s*.30,-.18,.78)],.060,C,g,smooth=True),.007) for s in(-1,1)]; [IK(sph(.014,(.02,-.185+.012*abs(i-1.5),1.10-.13*i),GOLD(.3),g,seg=8),.002) for i in range(4)]
    n=22; vs=[]; 
    for th in(0,.018):
        for z,r in((1.19,.150),(1.30,.170),(1.42,.186),(1.545,.200)):
            for i in range(n+1): a=-.38+(pi+.76)*i/n; h_=z-(.10*(1-math.sin(cl(i/n)*pi))**2 if z>1.5 else 0); vs.append(((r+th)*1.02*math.cos(a),.035+(r+th)*.92*math.sin(a),h_))
    N=n+1; q=lambda l,j,i:l*4*N+j*N+i; fs=[(q(l,j,i),q(l,j,i+1),q(l,j+1,i+1),q(l,j+1,i)) for l in(0,1) for j in range(3) for i in range(n)]+[(q(0,3,i),q(0,3,i+1),q(1,3,i+1),q(1,3,i)) for i in range(n)]+[(q(0,j,e),q(0,j+1,e),q(1,j+1,e),q(1,j,e)) for e in(0,n) for j in range(3)]; me=mesh(vs,fs); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); IK(obj('clr',me,C,g),.006)   # поднятый воротник: сзади подушки не видно
    hd=empty((0,0,1.46),g); P=mat('#f1eadb',tex='limew',tint='#fff6e4',rough=1); o=box((.37,.22,.42),(0,0,0),P,.085,parent=hd,seg=6,uv=.6)
    for v in o.data.vertices: v.co.y*=1+.35*(1-min(1,abs(v.co.x)/.20)**2)*(1-min(1,abs(v.co.z)/.23)**2); v.co.x*=1+.10*math.sin(v.co.z*16)*.3; v.co.z+=.010*math.sin(v.co.x*30)
    IK(o,.007); [IK(sph(.022,(sx*.185,0,sz*.205),P,hd,(1.3,.6,1.3),10,(0,sx*sz*.7,0)),.004) for sx in(-1,1) for sz in(-1,1)]
    if face: q=plane(.30,.325,(0,-.158,-.015),mat(tex='pilface',rough=1,alphatex=True),parent=hd,n=8); 
    if face:
        for v in q.data.vertices: v.co.y+=.050*(abs(v.co.x)/.185)**2+.045*(abs(v.co.z)/.21)**2
    h=bic(hd,(0,0,-.175),(-.03,0,.0),1.03) if hat else None; return g,hd,h
def cloudn(*a,**q): q.setdefault('k',.16); return cloudp(*a,**q)
def cloudp(n=7,seed=1,y=60,z=(12,24),x=(-30,30),r=(4,8),c='#ffffff',k=.9,a=.55):   # мягкие облака-плоскости; u(t) плывут
    R=random.Random(seed); L=[]
    for i in range(n): X,Z,q=R.uniform(*x),R.uniform(*z),R.uniform(*r); o=plane(q*2.4,q,(X,y+R.uniform(-4,8),Z),emat(c,k,a,tex='puff',alphatex=True)); o.visible_shadow=False; L.append((o,X,R.uniform(.3,.8)))
    return lambda t,v=1: [setattr(o.location,'x',X+v*q*t) for o,X,q in L]
def dayk(k=1.0,sun=(7,-7,-3),c='#ffe2b4',p=3.0,sk=SKY_D): sky_grad(sk[0],sk[1],.85*k,.0,.45); light('SUN',(0,0,20),p*k,c,.04,sun); light('SUN',(0,0,20),.55*k,'#9ab8ff',.4,(-5,6,-5))
def nightk(k=.9,m=1.35,d=(6,7,-6),mp=None,mr=3.2): sky_grad('#23426e','#060c1e',k,0,.42); moonl(m,d); mp and moon(mp,mr)
def mount(x):   # гребень вулканических гор
    return lambda X,Y: 0
def land(w=120,d=90,loc=(0,45,0),hf=None,n=60,tex='rockb',uv=.10): return hills(w,d,1,loc,n,tex,f=hf,uv=uv)[0]
def ridges(seed=0,y0=34,h=11,base=-1.0): return lambda x,y: base+max(0,(y-y0)/26)*h*(.55+.75*nz(x*.050+seed,y*.018+seed)+.35*nz(x*.14+seed,y*.05+3))*(1 if y<y0+40 else 1)
# ---------------------------------------------------------------- дом Лонгвуд
def longwood(lit=None,porch=True,shutc=True,k=1.6,hatw=None,par=None,loc=(0,0,0),hatc=True):   # длинный низкий дом охряного цвета, зелёные ставни, крыльцо с решёткой; фасад к -Y
    g=empty(loc,par); O=mat(tex='ochre',rough=.95,bump=.2); WH=mat('#efe6d2',rough=.8); GN=mat('#3f7a56',rough=.8); RF=mat('#4d5464',tex='roofq',tint='#7f8aa0',rough=.9); IK(box((15.4,5.6,3.1),(0,2.8,1.55),O,.03,parent=g,uv=.35),.022); IK(box((15.6,5.8,.35),(0,2.8,.175),mat('#8a7a68',rough=1),.03,parent=g),.018); IK(box((15.9,6.1,.16),(0,2.8,3.14),WH,.03,parent=g),.018)
    vs=[(-8.1,-.35,3.2),(8.1,-.35,3.2),(8.1,5.95,3.2),(-8.1,5.95,3.2),(-6.2,2.8,4.85),(6.2,2.8,4.85)]; fs=[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)]; IK(obj('rf',mesh(vs,fs,[[(vs[i][0]*.30,(vs[i][2]*.9+vs[i][1]*.0)*.5) for i in f] for f in fs]),RF,g,smooth=False),.03); [(IK(box((.7,.7,1.3),(x,2.8,5.1),mat('#a86a4a',tex='brickt' if 0 else None,rough=1),.03,parent=g),.018),IK(box((.86,.86,.14),(x,2.8,5.8),WH,.02,parent=g),.012)) for x in(-3.6,3.6)]
    S=mat(tex='shut',rough=.85)
    for j,x in enumerate((-6.5,-4.7,-2.9,2.9,4.7,6.5)):
        IK(box((1.24,.10,1.74),(x,-.03,1.80),WH,.015,parent=g),.012); op=(hatw==j)
        if op:
            plane(1.0,1.5,(x,-.09,1.80),emat('#ffb860',k),parent=g); [box(q,(x+a,-.095,1.80+b),WH,0,parent=g) for q,a,b in(((.05,.02,1.5),0,0),((1.0,.02,.04),0,.24),((1.0,.02,.04),0,-.26))]
            if hatc: B=emat('#0a0608',1); e=empty((x,-.10,1.24),g); prism([(-.30,.62),(-.26,.66),(-.14,.78),(0,.84),(.14,.78),(.26,.66),(.30,.62),(.13,.63),(-.13,.63)],.01,B,e); box((.24,.01,.34),(0,0,.48),B,0,parent=e); prism([(-.36,-.20),(-.33,.24),(-.14,.36),(.14,.36),(.33,.24),(.36,-.20)],.01,B,e)
            [IK(box((.50,.05,1.52),(x+s*.86,-.10,1.80),S,.01,parent=g,fit=True),.010) for s in(-1,1)]
        else: [IK(box((.53,.06,1.52),(x+s*.27,-.09,1.80),S,.01,(0,0,0),g,fit=True),.010) for s in(-1,1)]
    if porch:
        [IK(box((.12,.12,2.5),(x,-1.7,1.5),GN,.015,parent=g),.010) for x in(-1.7,-.75,.75,1.7)]; IK(box((3.9,2.0,.14),(0,-.9,2.82),WH,.02,parent=g),.014); IK(prism([(-2.1,0),(0,.85),(2.1,0)],2.1,RF,g,(0,-.9,2.9),bevel=.02),.018); IK(box((3.7,1.9,.30),(0,-.9,.15),mat('#8a7a68',rough=1),.03,parent=g),.012); [IK(box((1.5,.34,.15),(0,-1.98-.3*i,.22-.13*i),mat('#9a8a76',rough=1),.02,parent=g),.010) for i in range(2)]
        for s in(-1,1): [IK(tube([(s*(.78+.90*a),-1.7,.32+2.3*b),(s*(.78+.90*c_),-1.7,.32+2.3*d)],.020,GN,g),.004) for a,b,c_,d in((0,0,1,.40),(0,.33,1,.73),(0,.66,1,1),(1,0,0,.40),(1,.33,0,.73),(1,.66,0,1))]
        IK(box((1.0,.10,2.1),(0,-.02,1.35),mat('#2f5a42',rough=.6),.015,parent=g),.010); IK(sph(.045,(.36,-.10,1.35),GOLD(),g,seg=10),.004)
    return g
def flagmast(par=None,loc=(0,0,0),h=7,tex=None,c='#2456c8',fw=1.9,fh=1.15):   # мачта с флагом: u(t, up 0..1)
    g=empty(loc,par); W=mat('#e8e0cc',rough=.8); IK(cyl(.06,h,(0,0,h/2),W,g,seg=12),.012); IK(sph(.11,(0,0,h+.06),GOLD(.3),g,seg=12),.010); n,m=18,6; F=empty((0,0,0),g); o=IK(obj('fl',mesh([(x/n*fw,0,z/m*fh) for z in range(m+1) for x in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)],[[(i/n,j/m),((i+1)/n,j/m),((i+1)/n,(j+1)/m),(i/n,(j+1)/m)] for j in range(m) for i in range(n)]),mat(tex=tex,rough=.9) if tex else mat(c,rough=.9,emit=.10,ecol=c),F),.014); tube([(.09,-.03,.3),(.09,-.03,h-.1)],.010,mat('#8a7a5a'),g)
    def u(t,up=1,w=1):
        F.location.z=.4+(h-fh-.55)*up
        for i,v in enumerate(o.data.vertices): q=(i%(n+1))/n; zz=(i//(n+1))/m; v.co.y=w*(.24*q*math.sin(q*7.5-t*9+zz*.8)+.07*q*math.sin(t*4+zz*3)); v.co.x=.06+q*fw*(.94+.03*math.sin(t*7+zz*2)); v.co.z=zz*fh-.16*q*q+.05*w*q*math.sin(q*6-t*8)
        o.data.update()
    return g,u
# ---------------------------------------------------------------- могила, гробы
def hexbox(k=1,h=.42,m=None,par=None,loc=(0,0,0),inn=None,th=.035):   # открытый ящик-шестигранник
    g=empty(loc,par); O=[(x*k,y*k) for x,y in HX]; I_=[(x-math.copysign(th,x),y-math.copysign(th,y)) for x,y in O]; n=6; vs=[(x,y,0) for x,y in O]+[(x,y,h) for x,y in O]+[(x,y,h) for x,y in I_]+[(x,y,.03) for x,y in I_]; fs=[tuple(range(n))[::-1]]; us=[[(.5,.5)]*n]
    for a,b in((0,1),(1,2),(2,3)):
        for i in range(n): j=(i+1)%n; q=(a*n+i,a*n+j,b*n+j,b*n+i); fs.append(q); us.append([((vs[t_][0]+vs[t_][1])*.8,vs[t_][2]*.8) for t_ in q])
    fs.append(tuple(3*n+i for i in range(n))); us.append([(vs[3*n+i][0],vs[3*n+i][1]) for i in range(n)]); me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); IK(obj('hx',me,m,g,smooth=False),.009); return g
def hexlid(k=1,m=None,par=None,loc=(0,0,0),h=.05,nails=0,cross=None):
    g=empty(loc,par); P=[(x*k*1.03,y*k*1.015) for x,y in HX]; vs=[(x,y,0) for x,y in P]+[(x,y,h*.6) for x,y in P]+[(x*.93,y*.965,h) for x,y in P]; fs=[tuple(range(6))[::-1],tuple(range(12,18))]+[(a*6+i,a*6+(i+1)%6,a*6+6+(i+1)%6,a*6+6+i) for a in(0,1) for i in range(6)]; me=mesh(vs,fs,[[((vs[t_][0]),vs[t_][1]*.5) for t_ in f] for f in fs]); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); IK(obj('hl',me,m,g,smooth=False),.009)
    if nails: [IK(sph(.017,(x*.955,y*.975,h),METAL('#c8c2b4',.3),g,(1,1,.6),8),.003) for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]) for q in(.15,.5,.85) for x,y in[(x0+(x1-x0)*q,y0+(y1-y0)*q)]]
    return g
MAHO=lambda:mat('#8a3e26',tex='wood_dark',rough=.4,tint='#ff9a68',spec=.5); TIN=lambda:METAL('#aeb6c0',.25); LEAD=lambda:METAL('#565c68',.55)
def slab(par=None,loc=(0,0,0),w=1.10,d=2.2,h=.16): g=empty(loc,par); IK(box((w,d,h),(0,0,h/2),mat(tex='rockd',rough=.95,tint='#cfc6b8'),.02,parent=g,uv=.6),.010); o=obj('st',mesh([(-w/2+.02,-d/2+.02,h+.002),(w/2-.02,-d/2+.02,h+.002),(w/2-.02,d/2-.02,h+.002),(-w/2+.02,d/2-.02,h+.002)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]),mat(tex='slabt',rough=.9,bump=.35),g); return g
def railing(w=2.6,d=3.6,par=None,loc=(0,0,0),front=True,h=.95):   # кованая ограда
    g=empty(loc,par); K=METAL('#2c2f36',.5); S=[((-w/2,d/2),(w/2,d/2)),((-w/2,-d/2),(-w/2,d/2)),((w/2,-d/2),(w/2,d/2))]+([((-w/2,-d/2),(w/2,-d/2))] if front else [])
    for (x0,y0),(x1,y1) in S:
        n=int(math.hypot(x1-x0,y1-y0)/.22); [IK(tube([(x0,y0,z),(x1,y1,z)],.014,K,g),.005) for z in(.18,h-.10)]; [IK(tube([(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,0),(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,h)],.010,K,g),.004) for i in range(n+1)]; [IK(loft([(0,.02,.02),(.04,.026,.026),(.10,.002,.002)],K,g,(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,h-.01),seg=6),.003) for i in range(n+1)]
    return g
def willow(par=None,loc=(0,0,0),s=1,seed=1,n=46,L=2.6):   # плакучая ива; u(t) качает ветви
    g=empty(loc,par); g.scale=(s,)*3; R=random.Random(seed); IK(tube([(0,0,0),(.12,0,1.0),(-.05,.05,2.0),(.10,0,3.0)],.20,mat('#5c4a38',tex='wood_dark',rough=1),g,smooth=True,taper=lambda u:1.25-.7*u),.014); M=mat('#5d7a3c',rough=1); M2=mat('#74913f',rough=1); B=[]
    for i in range(n):
        a=R.uniform(0,6.28); r=R.uniform(.35,1.75); z=3.55-.50*(r/1.7)**2+R.uniform(-.1,.15); l=L*R.uniform(.6,1.0); o=tube([(r*.35*math.cos(a),r*.35*math.sin(a),z-.05)]+[(r*math.cos(a)*(1+.10*q),r*math.sin(a)*(1+.10*q),z-l*q) for q in np_(.05,1,6)],.026,(M,M2)[i%2],g,smooth=True,taper=lambda u:.9+.7*math.sin(u*pi*3)*.3); IK(o,.006); B.append((o,R.uniform(0,6),l,[tuple(p.co[:3]) for p in o.data.splines[0].points]))
    leafb(g,(0,0,3.45),1.0,seed,'leafg',(1.5,1.5,.45))
    def u(t,k=1):
        for o,ph,l,P in B: setpts(o,[(x+k*.13*(j/6)**1.5*math.sin(t*1.7+ph+j*.35),y+k*.07*(j/6)*math.sin(t*1.3+ph),z) for j,(x,y,z) in enumerate(P)])
    return g,u
def lampp(par=None,loc=(0,0,0),power=60,s=1,col='#ffb050'):   # фонарь-«летучка» в руке (кольцо в нуле)
    g=empty(loc,par); g.scale=(s,)*3; K=METAL('#3a3128',.5); IK(torus(.035,.006,(0,0,0),K,g,(pi/2,0,0),n=14),.002); IK(loft([(-.09,.02,.02),(-.13,.070,.070),(-.135,.05,.05)],K,g,seg=14),.004); [IK(cyl(.006,.17,(.052*math.cos(a),.052*math.sin(a),-.215),K,g,seg=6),.002) for a in np_(.4,.4+2*pi*.75,4)]; cyl(.040,.15,(0,0,-.215),emat(col,5).copy(),g,seg=14); IK(cyl(.066,.03,(0,0,-.31),K,g,seg=16),.004); L_=light('POINT',(0,0,-.21),power,col,.06,parent=g) if power else None; return g,L_
def muzzle(seed=3): return dcloud(9,1.2,seed,'#fff4e0',.75,1.3)
def hbeam(p0,p1,r0,r1,k=.8,a=.20,c='#bcd4ff'):   # луч из дырки: конус из скрещённых плоскостей
    d=V(p1)-V(p0); L=d.length; g=empty(p0); g.rotation_mode='QUATERNION'; g.rotation_quaternion=V((0,1,0)).rotation_difference(d.normalized()); m=emat(c,k,a).copy(); O=[]
    for q in range(3): e=empty((0,0,0),g,(0,q*pi/3,0)); o=obj('bm',mesh([(-r0,0,0),(r0,0,0),(r1,L,0),(-r1,L,0)],[(0,1,2,3)]),m,e); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; O.append(o)
    return g,m

def holdT(p,T,e=1,side=1):   # труба у глаза (side 1 — правый на экране), руки на трубе, второй глаз зажмурен
    b=.30*e; p.R=V((.075*side+.03,-.30-.13*e,1.475)); p.L=V((.03*side-.05,-.24,1.455)); p.eh=[V((-.8,.2,-.7)),V((.8,.2,-.7))]
def squint(p,i,k=1): p.eyes[i][2].rotation_euler=(-.55+1.35*k,0,0); p.eyes[i][3].rotation_euler=(pi+.95-.55*k,0,0)
def teleof(p,side=1,s=1): T,u=tele(p.head,(side*.056,p.front(p.ez,.056)-.055,p.ez),s=s); return T,u
def writer(p,i,Q,tip,t,up=(.0,.0,0),d=None):   # кисть i держит перо, кончик в мировой точке tip (вызывать после live)
    sg=1 if i else -1; q=V(d or (.20*sg,.34,.92)).normalized(); Q.location=tip; Q.rotation_mode='QUATERNION'; Q.rotation_quaternion=V((0,0,1)).rotation_difference(q); wh(p,i,V(tip)+q*.075+V((.030*sg,.075,.045))+V(up)); p.eh[i]=V((sg*1.0,.25,-.45)); p.solve()
def seated(p,h=.45): p.sit(h)
def patrol(p,t,x0,x1,y,rate=1.9,yaw=None): u=t*rate*.52; s=1 if x1>x0 else -1; p.root.location=(x0+s*u,y,0); p.root.rotation_euler=(0,0,(pi/2 if s>0 else -pi/2) if yaw is None else yaw); return p.walk(t*rate,.24,False)
def shoulderm(p,m): return shoulderarms(p,m)

class BigEye:   # глаз для макро: open(0..1), look(x,z)
    def __init__(s,par=None,loc=(0,0,0),r=.034,skin='skin_b1',iris='#5a6f86',red=0):
        g=s.g=empty(loc,par); W=mat('#efe4d2' if not red else '#ecd0bc',rough=.12,spec=.7,emit=.05,ecol='#efe4d2'); K=mat('#060507',rough=.08,spec=.9); IK(sph(r,(0,0,0),W,g,seg=40),r*.05); pu=s.pu=empty((0,0,0),g); IK(sph(r*.56,(0,-r*.56,0),mat(iris,rough=.2,emit=.10,ecol=iris),pu,(1,.86,1),32),r*.03); sph(r*.32,(0,-r*.86,0),K,pu,(1,.62,1),24); s.hl=[sph(r*.085,(-r*.17,-r*1.05,r*.17),emat('#ffffff',5),pu,(1,.4,1),12),sph(r*.045,(r*.15,-r*1.05,-r*.13),emat('#ffffff',2.5),pu,(1,.4,1),10)]
        V_=mat('#b8483a',rough=.4); R=random.Random(4)
        for i in range(9 if red else 5): a=R.choice((0,pi))+R.uniform(-.6,.6); P=[]; [P.append(V((math.cos(a+.10*R.uniform(-1,1))*math.sin(b),-math.cos(b),math.sin(a+.10*R.uniform(-1,1))*math.sin(b)))*r*1.003) for b in(1.35,1.12,.92,.78)]; tube(P,r*.010,V_,g,smooth=True)
        S=mat(tex=skin,rough=.7); s.up=IK(sph(r*1.10,(0,0,0),S,g,seg=36,half=True),r*.05); s.lo=IK(sph(r*1.09,(0,0,0),S,g,seg=36,half=True),r*.05); f=plane(r*7,r*7,(0,r*.55,0),mat('#8a5a44',rough=.9),parent=g); [IK(tube([(r*1.02*math.cos(a),-r*.55*abs(math.sin(a)) -.1*r,r*1.02*math.sin(a)*1.0),(r*1.20*math.cos(a),-r*.9*abs(math.sin(a))-.45*r,r*1.18*math.sin(a))],r*.030,K,s.up),0.0002) if 0 else None for a in np_(.4,pi-.4,7)]; s.open(1)
    def open(s,k): s.up.rotation_euler=(.82-1.45*k,0,0); s.lo.rotation_euler=(pi+.80-(-.42)*k-.22,0,0)
    def look(s,x,z): s.pu.rotation_euler=(z,0,x)
def knife(par=None,loc=(0,0,0),L=.15): g=empty(loc,par); IK(prism([(-.011,.0),(.011,0),(.011,-L*.72),(.002,-L),(-.011,-L*.80)],.004,METAL('#c8ccd4',.18),g,bevel=.001),.002); IK(cyl(.013,.10,(0,0,.05),mat('#f0e6d0',tex='bone',rough=.5),g,seg=12),.003); IK(cyl(.015,.012,(0,0,.002),GOLD(.3),g,seg=12),.002); return g
def bed_soil(x0,x1,y,h=.10,par=None): o=IK(box((x1-x0,.62,h),((x0+x1)/2,y,h/2),mat(tex='soil',rough=1,bump=.5),.05,parent=par,uv=.9,seg=3),.006); return o
def garden(rows=((-1.7,1.9,1.2),(-1.9,2.1,2.3)),seed=2,x0=-9):
    R=random.Random(seed); C=('#d84a3a','#e8a83a','#e8e2f0','#c25a8a')
    for a,b,y in rows: bed_soil(a,b,y); [flower(None,(x,y+R.uniform(-.16,.16),.09),C[R.randrange(4)],R.uniform(.24,.40),i) for i,x in enumerate(np_(a+.15,b-.15,int((b-a)/.30)))]
def hatwin(night=False,hole=None,k=1,cand=True,W_=(9,4.6),w=1.24,h=1.52):   # окно кабинета: спиной к нам «он» — воротник и двууголка
    W=Win(w,h,.86,hole,W=W_,sash='one' if not hole else True,glass=False); W.set(2.62,2.62); study0(map_=False); D=dummy(None,(0,.60,-.02),pi); L1=light('AREA',(-.9,1.7,2.4),(26 if night else 34)*k,'#ffb468',.6,(0,.8,1.4)); L2=light('AREA',(1.2,1.5,2.0),(20 if night else 26)*k,'#ffc890',.6,(0,.8,1.5)); return W,D
def splinters(n=16,seed=1,c='#8a5a38',s=1): R=random.Random(seed); return [(IK(box((.02*s,.014*s,R.uniform(.05,.14)*s),(0,0,-9),mat(c,tex='wood_dark',rough=.9,tint='#c08a60'),.002),.002),V((R.uniform(-1,1),R.uniform(-.2,1.6),R.uniform(-.1,1.5))),R.uniform(3,14),V((R.uniform(-1,1),R.uniform(-1,1),R.uniform(-1,1))).normalized()) for _ in range(n)]
def flysplit(S,p0,d,v=1.6,g=5):
    for i,(o,q,w,ax) in enumerate(S):
        if d<=0: o.location=(0,0,-9); continue
        p=V(p0)+V((ax.x*.25,0,ax.z*.5))+q*v*d+V((0,0,-.5*g*d*d)); p.z=max(p.z,.015); o.location=p; o.rotation_mode='AXIS_ANGLE'; o.rotation_axis_angle=(w*min(d,.8),*ax)
def study0(back=3.0,k=1,map_=True):   # комната за окном: обои в полоску, карта, свет свечи
    M=mat(tex='wallst',rough=.95); box((5,.1,3.2),(0,back,1.6),M,0,uv=.55); [box((.1,back,3.2),(s*2.2,back/2+.3,1.6),M,0,uv=.55) for s in(-1,1)]; floor(5,back+.6,mat(tex='wood_desk',rough=.6,tint='#8a6448'),(0,back/2+.2,0),.6); box((5,back,.1),(0,back/2+.3,3.2),mat('#4a4038',rough=1),0); IK(box((5,.05,.10),(0,back-.06,1.0),mat('#efe6d2',rough=.8),.01),.005)
    if map_: IK(box((1.26,.04,.90),(.52,back-.08,1.86),mat(tex='wood_dark',rough=.5),.01),.006); plane(1.16,.80,(.52,back-.105,1.86),mat(tex='mapsh',rough=.9))

SH_=('shutbh','shutwh')
def alarmsky(k=.9): nightk(k,1.15,(6,8,-5))
def dogpair(): return [Dog(band=False,seed=i,s=1.0+.12*i,eye='#e8a83a') for i in range(2)]
def tray_(par=None,loc=(0,0,0)): g=empty(loc,par); return g
def outhat(par=None,loc=(0,0,0),s=1):   # соломенная шляпа отдельно (на черенке лопаты)
    g=empty(loc,par); g.scale=(s,)*3; M=mat(tex='straw',rough=.95) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex','straw.png')) else mat('#d9b56a',rough=.95); IK(loft(srings([(0,.30,.29),(.012,.31,.30),(.030,.175,.165),(.12,.165,.155),(.155,.13,.12),(.165,.02,.02)],3),M,g,seg=36),.007); IK(loft([(.030,.182,.172),(.070,.176,.166)],mat('#b8261f',rough=.8),g,seg=36,cap=False),.003); return g

def inkhand(p,dead=False,i=1):   # левая кисть в чернилах
    M=mat('#c99a78',tex='skin_ikd' if dead else 'skin_ik',rough=.62,bump=.12); I=mat('#1a1c36',rough=.35,spec=.7)
    for o in grp(p.arm[i][2]):
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==p.S: o.data=o.data.copy(); o.data.materials[0]=M
def liev(p,x=0,y=0,z=0): p.root.rotation_euler=(-pi/2,0,0); p.root.location=(x,y,z)
def bolt(par=None,loc=(0,0,0)):   # засов: u(k) 0 открыт, 1 закрыт
    g=empty(loc,par); K=METAL('#4a4640',.45); [IK(box((.05,.05,.11),(x,-.02,0),K,.008,parent=g),.004) for x in(-.16,.10)]; b=empty((0,0,0),g); IK(cyl(.021,.42,(-.10,-.03,0),METAL('#7a7468',.35),b,(0,pi/2,0),seg=16),.004); IK(cyl(.013,.09,(-.16,-.075,.0),METAL('#7a7468',.35),b,(pi/2,0,0),seg=12),.003); IK(sph(.022,(-.16,-.122,0),METAL('#7a7468',.35),b,seg=12),.003); return g,lambda k: setattr(b.location,'x',-.10+.20*k)
def tent(par=None,loc=(0,0,0),w=4.2,d=3.6,h=2.7,c='#d8ceb4'):   # полосатый навес на столбах
    g=empty(loc,par); C=mat(c,rough=1,tex='turb',tint=c); [IK(cyl(.05,h,(x*w/2,y*d/2,h/2),mat(tex='wood_dark',rough=.9),g,seg=10),.010) for x in(-1,1) for y in(-1,1)]; vs=[(-w/2-.2,-d/2-.2,h),(w/2+.2,-d/2-.2,h),(w/2+.2,d/2+.2,h),(-w/2-.2,d/2+.2,h),(0,-d/2-.2,h+1.0),(0,d/2+.2,h+1.0)]; IK(obj('tn',mesh(vs,[(0,4,5,3),(1,2,5,4),(0,1,4),(2,3,5)],[[(0,0),(1,0),(1,1),(0,1)],[(0,0),(1,0),(1,1),(0,1)],[(0,0),(1,0),(.5,1)],[(0,0),(1,0),(.5,1)]]),C,g,smooth=False),.016); [IK(prism([(x*.42,0),(x*.42+.42,0),(x*.42+.21,-.26)],.02,C,g,(-w/2-.2,-d/2-.21,h),bevel=.002),.007) for x in range(int((w+.4)/.42))]; return g
