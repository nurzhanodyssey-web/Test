# Кит «Отель доктора Холмса»: герой в жёлтом пиджаке, Холмс, комната-ловушка, дверь без ручки, коридоры, подвал, печь, чемоданы, Чикаго и колесо обозрения
from ax import *
WH=lambda: mat(tex='wall_hh',rough=.95,bump=.12)
HTL='#6a3c26'
def HE(**k): a=dict(cloth='c_hh',sleeve='c_hhs',skin='light',hair='short',hc='#b0602a',seed=1,kind='uniform',leg='#3a4a5c',eyeR=.056,nose=1.0,brow=1.2,hands=('open','open')); a.update(k); return Puppet(**a)
def bowler(p,c='#2a211c',par=None):
    H=empty((0,0,0),par or p.head); IK(loft(srings([(.318,.02,.02),(.318,.225,.225),(.335,.232,.232),(.342,.17,.163),(.42,.168,.160),(.49,.11,.10),(.505,.02,.02)],3),mat(c,rough=.7),H,seg=32),.006); cyl(.172,.035,(0,0,.362),mat('#8a1a1e',rough=.6),H,seg=32); return H
def hmst(p): f=p.front; p.mst=p.I(prism([(x*1.25,z*1.35) for x,z in((-.064,-.012),(-.034,.016),(0,.010),(.034,.016),(.064,-.012),(.086,-.006),(.094,.012),(.090,-.030),(.052,-.034),(0,-.018),(-.052,-.034),(-.090,-.030),(-.094,.012),(-.086,-.006))],.028,p.HM,p.head,(0,f(.140)-.008,.140),bevel=.005),.8)
def HO(hat=True,**k): a=dict(cloth='c_ho',sleeve='c_hos',skin='light',hair='slick',hc='#4a2a16',beard=None,seed=3,brow=1.3,collar='#ece4d2',eyeR=.052,h=1.08,line=.006,hands=('open','open')); a.update(k); p=Puppet(**a); hmst(p); p.bow=bowler(p) if hat else None; return p
def sockoff(p,i=0):   # босая нога: ступня цвета кожи
    ft=p.legs[i][2]; ft.data.materials[0]=p.S
def case(c='#7a4a2a',w=.62,h=.42,d=.20,par=None,tag=None,lid=False):   # чемодан стоит, лицом к -Y
    g=empty((0,0,0),par); M=mat(c,rough=.55,tex='wood_dark',tint=dkh(c,1.6) if max(int(c[i:i+2],16) for i in(1,3,5))<150 else c,bump=.1) if 0 else mat(c,rough=.6); K=mat(dkh(c,.55),rough=.6); IK(box((w,d,h),(0,0,h/2),M,.035,parent=g),.007); [IK(box((.05,d+.02,h+.012),(s*w*.30,0,h/2),K,.008,parent=g),.004) for s in(-1,1)]; [IK(box((.045,.02,.05),(s*w*.30,-d/2-.012,h*.72),BRS(),.004,parent=g),.003) for s in(-1,1)]; IK(tube([(-.09,0,h),(-.08,0,h+.06),(.08,0,h+.06),(.09,0,h)],.014,K,g,smooth=True),.004)
    if tag: IK(box((.27,.008,.17),(0,-d/2-.014,h*.40),mat('#cdbb8c'),.003,parent=g),.004); plane(.26,.16,(0,-d/2-.020,h*.40),mat(tex=tag,rough=.9),parent=g)
    return g
def key(par=None,s=1,tag='key13'):   # ключ вниз бородкой (-Z), кольцо в нуле, бирка
    g=empty((0,0,0),par); g.scale=(s,)*3; B=BRS(); IK(torus(.034,.009,(0,0,.0),B,g,(pi/2,0,0)),.003); IK(cyl(.009,.13,(0,0,-.10),B,g,seg=10),.003); [IK(box((.036,.010,.014),(.022,0,z),B,.002,parent=g),.002) for z in(-.150,-.126)]
    t=empty((-.03,-.004,.0),g); IK(box((.10,.010,.10),(-.045,0,-.075),mat('#e6d3a0',rough=.8),.008,parent=t),.003); plane(.094,.094,(-.045,-.007,-.075),mat(tex=tag,rough=.8,emit=.12,ecol='#000',etex=tag),parent=t); tube([(0,0,0),(-.03,0,-.02)],.003,mat('#2a1a12'),t); return g,t
def door(par=None,w=.92,h=2.08,c='#7c4428',num=None,knob=True,inside=False,peep=False,scr=False,hinge=-1,scrw=.70):   # петля в нуле; полотно вдоль +X (hinge=-1), лицо к -Y
    g=empty((0,0,0),par); M=mat('#a05a34',rough=.55,tex='wood_dark',tint=dkh('#c87a48',1.0) if c=='#7c4428' else c,bump=.3); D=mat(dkh(c,.62),rough=.7); x=-hinge*w/2
    IK(box((w,.05,h),(x,0,h/2),M,.008,parent=g),.006)
    if not scr:
        for xx in(-.2,.2):
            for z0,z1 in((.18,.86),(1.02,1.92)): IK(box((.30,.062,z1-z0),(x+xx,0,(z0+z1)/2),D,.015,parent=g),.004)
    else:
        for z0,z1 in((.14,.58),): IK(box((.70,.062,z1-z0),(x,0,(z0+z1)/2),D,.015,parent=g),.004)
        plane(scrw,scrw*1.1,(x,-.030,1.10),mat(tex='scr',rough=.9,alphatex=True,emit=.25,ecol='#000',etex='scr'),parent=g)
    kx=x-hinge*(w/2-.09);
    if knob: IK(cyl(.034,.015,(kx,-.032,1.0),BRS(),g,rot=(pi/2,0,0),seg=18),.003); IK(sph(.036,(kx,-.075,1.0),BRS(),g),.004); IK(cyl(.012,.05,(kx,-.045,1.0),BRS(),g,rot=(pi/2,0,0),seg=8),.002)
    if inside: IK(cyl(.045,.02,(kx,-.030,1.0),mat('#3a3438',rough=.4,metal=.6),g,rot=(pi/2,0,0),seg=18),.004); [IK(cyl(.008,.012,(kx+.028*math.cos(a),-.044,1.0+.028*math.sin(a)),mat('#8a868a',metal=.8,rough=.3),g,rot=(pi/2,0,0),seg=6),.002) for a in(.8,2.9,5)]
    if num: IK(box((.34,.02,.22),(x,-.036,1.50 if not peep else 1.36),BRS(),.006,parent=g),.004); plane(.32,.20,(x,-.048,1.50 if not peep else 1.36),mat(tex=num,rough=.5,emit=.15,ecol='#000',etex=num),parent=g)
    if peep: IK(torus(.040,.012,(x,-.034,1.66),BRS(),g,(pi/2,0,0)),.003); disc(.034,(x,-.030,1.66),mat('#050404',rough=.3),g)
    return g
class Eye:   # глаз в глазке: set(x,y,веко 0..1)
    def __init__(s,par,loc,r=.031):
        g=s.g=empty(loc,par); disc(r,(0,0,0),mat('#f3e6c8',rough=.2,emit=.5,ecol='#f3e6c8'),g); s.p=empty((0,-.002,0),g); disc(r*.52,(0,0,0),mat('#6a3a14',rough=.2,emit=.35,ecol='#8a4a1a'),s.p); disc(r*.27,(0,-.001,0),mat('#040202'),s.p); disc(r*.10,(r*.2,-.002,r*.22),emat('#ffffff',4),s.p); K=mat('#b98262',rough=.7); s.r=r; s.l=[obj('lid',mesh([(0,-.006,0)]*26,[tuple(range(26))]),K,g) for _ in(0,1)]; s.set()
    def set(s,x=0,y=0,k=0):
        s.p.location=(x*s.r*.42,-.002,y*s.r*.3)
        for o,sg,h in((s.l[0],1,mix(.62,-.62,k)),(s.l[1],-1,.72)):
            a0=math.asin(max(-1,min(1,h))); [setattr(v,'co',(s.r*1.04*math.cos(a),-.006,sg*s.r*1.04*math.sin(a))) for v,a in zip(o.data.vertices,[a0+(pi-2*a0)*i/25 for i in range(26)])]; o.data.update()
def gaslamp(par,loc,on=1,side=1):   # газовый рожок на стене
    g=empty(loc,par); B=BRS(); IK(cyl(.045,.02,(0,.0,0),B,g,rot=(pi/2,0,0),seg=18),.003); IK(tube([(0,-.01,0),(0,-.12,-.03),(0,-.17,.0),(0,-.17,.05)],.011,B,g,smooth=True),.003); IK(cyl(.05,.012,(0,-.17,.055),B,g,seg=18),.003); gl=IK(loft(srings([(.06,.04,.04),(.10,.07,.07),(.17,.05,.05),(.21,.06,.06)],3),mat('#fff0c8',rough=.2,alpha=.35,emit=.4*on),g,(0,-.17,0),seg=20,cap=False),.004); f=sph(.022,(0,-.17,.125),emat('#ffc060',22),g,(1,1,2),12); l=light('POINT',(0,-.30,.12),40*on,'#ffa850',.10,parent=g); 
    def set_(k): l.data.energy=40*on*k; f.scale=(max(.001,k),max(.001,k),2*max(.001,k)); f.hide_render=k<.02
    set_(1); return g,set_
def pipe(par,loc,bare=True):   # газовая труба из стены, раструб к -Y
    g=empty(loc,par); M=mat('#a8784a',rough=.3,metal=.7); IK(tube([(0,.06,0),(0,-.10,0),(0,-.16,-.0)],.034,M,g),.005); IK(torus(.040,.012,(0,-.16,0),M,g,(pi/2,0,0)),.003); disc(.030,(0,-.163,0),mat('#050404'),g); IK(cyl(.055,.018,(0,.0,0),M,g,rot=(pi/2,0,0),seg=18),.003); return g
class Gas:   # зелёное облако из мягких пятен
    def __init__(s,n=16,seed=0,k=.9,a=.30,col_='#9ad860',tx='puffg'): r=random.Random(seed); s.o=[]; [s.o.append((plane(1,1,(0,0,0),emat(col_,k,a,tex=tx,alphatex=True).copy()),r.random(),r.uniform(-1,1),r.uniform(-1,1),r.uniform(.6,1.4),r.uniform(0,6))) for _ in range(n)]; [(setattr(o[0],'visible_shadow',False),setattr(o[0],'visible_diffuse',False)) for o in s.o]; s.a=a
    def jet(s,t,p,d,L=1.0,sp=.6,k=1,grow=.55,cam=None):
        for o,ph,x,z,sz,q in s.o:
            u=(t*sp+ph)%1; o.location=V(p)+V(d)*L*u+V((x*.22*u*L,0,z*.18*u*L+.25*u*u*L)); w=(.05+grow*u)*sz; o.scale=(w,w,w); o.rotation_euler=(0,q+t*.6,0); n=o.data.materials[0].node_tree.nodes; m=n.get('AL') or None
            v=s.a*k*min(1,u*6)*(1-u)**.8
            if m: m.inputs[1].default_value=v
    def fill(s,t,c,size,k=1,w=1.1):
        for o,ph,x,z,sz,q in s.o: o.location=V(c)+V((x*size[0]+.15*math.sin(t*.7+q),(ph-.5)*size[1],z*size[2]+.10*math.sin(t*.9+q*2))); o.scale=(w*sz,)*3; o.rotation_euler=(0,q+t*.25,0); o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=s.a*k
def bed(loc=(0,0,0),yaw=0):
    g=empty(loc,None,(0,0,yaw)); B=BRS(); IK(box((1.0,2.0,.20),(0,0,.40),mat('#e8dcc4',rough=.95),.06,parent=g),.007); IK(box((1.04,1.35,.10),(0,-.32,.50),mat('#8a2a34',rough=.95,sheen=.3),.045,parent=g),.007); IK(box((.7,.36,.14),(0,.72,.56),mat('#f2ead8',rough=.95),.06,parent=g),.006)
    for y,h in((1.0,1.15),(-1.0,.8)):
        [IK(cyl(.025,h,(s*.5,y,h/2),B,g,seg=10),.004) for s in(-1,1)]; [IK(sph(.04,(s*.5,y,h+.02),B,g),.004) for s in(-1,1)]; IK(cyl(.02,1.0,(0,y,h-.08),B,g,rot=(0,pi/2,0),seg=10),.004); [IK(cyl(.012,h-.5,(x,y,(h-.08+.42)/2),B,g,seg=8),.003) for x in(-.3,-.1,.1,.3)]
    return g
def wardrobe(loc=(0,0,0),yaw=0):
    g=empty(loc,None,(0,0,yaw)); W=WD('#9a5a34'); D=WD('#6a3a20'); IK(box((1.05,.55,1.95),(0,0,1.02),W,.02,parent=g),.008); IK(box((1.16,.62,.12),(0,0,2.03),D,.02,parent=g),.007); IK(box((1.10,.58,.12),(0,0,.08),D,.01,parent=g),.006); [IK(box((.42,.03,1.55),(s*.24,-.285,1.05),D,.015,parent=g),.005) for s in(-1,1)]; [IK(sph(.022,(s*.05,-.32,1.05),BRS(),g),.003) for s in(-1,1)]; return g
class Room:   # комната 13: дверь слева в задней стене, окно с кирпичом в центре-справа, рожок, труба над полом, шкаф справа, кровать
    def __init__(s,lampk=1,gas=False,curt=0,shut_=True,secret=False,fill=1,scr=True,dopen=0):
        sky('#1a1e30',.35); fast(2,1,4); floor(5.2,5,mat(tex='parquet',rough=.35,bump=.15),(0,-.2,0),.55); H=[(-1.55,-.61,0,2.10),(.12,.92,.95,2.12)]; bwall('wall_hh',2.75,H,-2.5,2.5,1.8); W=WH(); [box((.1,5,2.75),(x,-.4,1.375),W,0,uv=.5) for x in(-2.35,)]
        s.rw=box((.1,5,2.75),(2.35,-.4,1.375),W,0,uv=.5); box((5.2,5,.1),(0,-.4,2.80),mat(tex='plaster',rough=1,tint='#a89880'),0,uv=.4); casing(-1.55,-.61,0,2.10,1.8,sill=False); casing(.12,.92,.95,2.12,1.8); box((4.6,.03,.16),(.9,1.785,.08),WD('#5a3420'),.006); box((.75,.03,.16),(-1.98,1.785,.08),WD('#5a3420'),.006)
        s.door=door(None,.94,2.10,scr=scr,inside=True,knob=False,peep=True); s.door.location=(-1.55,1.80,0); s.door.rotation_euler=(0,0,dopen); s.eye=Eye(s.door,(.47,-.032,1.66)); [setattr(o,'hide_render',True) for o in grp(s.eye.g)]
        plane(1.0,1.3,(.52,1.90,1.54),mat(tex='brick_r',rough=.95,bump=.5)); s.br=light('AREA',(.52,1.45,2.05),0,'#ffd9a8',.3,(.52,1.9,1.5))
        s.cu=[curtain_(0,0,.93,.62,1.36,sd,'#7a2430') for sd in(-1,1)]; s.curt(curt)
        s.lamp,s.setl=gaslamp(None,(-.22,1.79,1.72),lampk); s.pipe=pipe(None,(1.28,1.79,.62)); s.bed=bed((1.55,-.15,0),0) 
        s.w=wardrobe((1.98,1.42,0),0) if not secret else None; blanket(1.7,1.4,(-.5,.3,.012),'carpet')
        s.L=[light('AREA',(-1.2,-2.0,2.4),52*fill,'#ffc48a',1.2,(0,1.0,.9)),light('AREA',(1.9,-1.4,2.3),26*fill,'#7f9dff',1.0,(0,.9,1.0))]; s.E=[l.data.energy for l in s.L]
        s.cor=light('AREA',(-1.08,3.0,1.9),0,'#ffb060',.7,(-1.08,1.0,1)); s.gas=Gas(18,2) if gas else None
    def curt(s,k):   # 0 закрыто, 1 раздвинуто
        for o,sd in zip(s.cu,(-1,1)): o.location=(.52+sd*(.27+.28*k),1.70,0); o.scale=(1-.55*k,1,1)
    def dim(s,k): [setattr(l.data,'energy',e*k) for l,e in zip(s.L,s.E)]
def corridor(n=4,L=9,lamps=True,k=1,doors=True,w=1.5,end='wall_hh',nums=True,seed=0,lampe=26):   # коридор вдоль +Y, x=±w/2
    sky('#12161c',.25); fast(2,1,4); floor(w,L,mat(tex='parquet',rough=.35,bump=.1),(0,L/2-1.5,0),.55); W=WH(); [box((.08,L,2.6),(s*(w/2+.04),L/2-1.5,1.3),W,0,uv=.5) for s in(-1,1)]; box((w,L,.08),(0,L/2-1.5,2.62),mat(tex='plaster',rough=1,tint='#8a7a68'),0,uv=.4); box((w,.08,2.6),(0,L-1.5,1.3),mat(tex=end,rough=.95),0,uv=.5) if end else None; o=floor(w*.55,L,mat('#7a2028',rough=.95),(0,L/2-1.5,.006)); D=[]
    if doors:
        for i in range(n):
            for s in(-1,1): d=door(None,.86,2.04,num='n%d'%((i*2+(s>0))%6+1) if nums else None); d.location=(s*(w/2-.0),.6+i*1.75+(-.43 if s<0 else .43),0); d.rotation_euler=(0,0,-s*pi/2 if s>0 else pi/2); D.append(d)
    S=[]
    if lamps:
        for i in range(n): g,f=gaslamp(None,((1 if i%2 else -1)*(w/2-.02),-.32+1.75*i+ .0,1.85),k); g.rotation_euler=(0,0,(-1 if i%2 else 1)*pi/2*1); S.append(f)
    return D,S
def desk(par=None):   # стойка портье
    g=empty((0,0,0),par); W=WD('#8a4c2a'); D=WD('#5a3018'); IK(box((2.3,.55,1.0),(0,0,.5),W,.015,parent=g),.008); IK(box((2.44,.68,.07),(0,0,1.03),D,.02,parent=g),.007); [IK(box((.62,.03,.66),(x,-.285,.52),D,.02,parent=g),.005) for x in(-.75,0,.75)]
    b=IK(sph(.075,(.62,-.12,1.065),BRS(),g,half=True),.004); IK(cyl(.012,.03,(.62,-.12,1.15),BRS(),g,seg=8),.002); IK(box((.46,.32,.05),(-.55,-.02,1.09),mat('#6a1a1c',rough=.7),.008,parent=g),.004); plane(.42,.28,(-.55,-.02,1.118),mat(tex='letter',rough=.95),(-pi/2,0,0),g); return g
def keyrack(par,loc):   # доска с ключами, номера 1..12, 13-й отдельно
    g=empty(loc,par); IK(box((1.5,.05,.95),(0,0,0),WD('#5a3018'),.012,parent=g),.006); s=[]
    for j in range(3):
        for i in range(5): q=empty((-.56+i*.28,-.035,.32-j*.30),g); IK(cyl(.007,.03,(0,0,0),BRS(),q,rot=(pi/2,0,0),seg=6),.002); k_,t=key(q,.85); k_.location=(0,-.02,-.02); s.append(k_)
    return g,s
class Furnace:
    def __init__(s,loc=(0,0,0),yaw=0,k=1):
        g=s.g=empty(loc,None,(0,0,yaw)); I_=mat('#3a3438',rough=.5,metal=.3); IK(box((1.5,1.0,1.7),(0,0,.85),mat(tex='brick_d',rough=.95,bump=.4),.02,parent=g,uv=.8),.012); IK(loft([(0,.75,.5,4),(.35,.30,.28,2.4),(1.6,.28,.26,2)],I_,g,(0,0,1.7),seg=24),.01); IK(torus(.40,.05,(0,-.50,.85),I_,g,(pi/2,0,0)),.008); s.f=emat('#ff7a1c',9*k).copy(); disc(.38,(0,-.505,.85),s.f,g); [box((.035,.035,.74),(-.26+.13*i,-.53,.85),I_,0,parent=g) for i in range(5)]
        s.fl=[plane(.22,.5,(-.2+.1*i,-.515,.78),emat('#ffd060',9,.9,tex='beam',alphatex=True),parent=g) for i in range(5)]; s.l=light('POINT',(0,-1.0,.9),110*k,'#ff7428',.22,parent=g); s.k=k
    def live(s,t): q=1+.18*math.sin(t*17)+.12*math.sin(t*29+1); s.l.data.energy=110*s.k*q; s.f.node_tree.nodes['EM'].inputs[1].default_value=8*s.k*q; [setattr(o,'scale',(1,1,.8+.35*math.sin(t*(11+i*2)+i))) for i,o in enumerate(s.fl)]
class Cellar:
    def __init__(s,k=1,cases_=True,seed=1,furn=(-.9,2.6,0)):
        sky('#0c0a10',.3); fast(2,1,4); floor(7,7,mat(tex='cobble',rough=.6,bump=.4,tint='#a89a90'),(0,.8,0),.5); B=mat(tex='brick_d',rough=.95,bump=.4); box((7,.1,3.2),(0,3.6,1.6),B,0,uv=.45); [box((.1,7,3.2),(x,.8,1.6),B,0,uv=.45) for x in(-2.7,2.7)]; [IK(box((.22,7,.22),(x,.8,3.05),WD('#4a2c1a'),.01),.008) for x in(-1.8,0,1.8)]; box((7,7,.1),(0,.8,3.25),mat('#1c1412'),0); s.F=Furnace(furn,.0,k); s.C=[]
        r=random.Random(seed); CC=['#8a4a26','#3a5a4a','#6a2a2c','#4a4a6a','#a0703a','#5a3a2a']
        if cases_:
            for i in range(26): c=case(CC[r.randrange(6)],r.uniform(.5,.66),r.uniform(.34,.44),tag='tag%d'%r.randrange(6) if r.random()<.6 else None); row=i%7; c.location=(.45+(row%4)*.60+r.uniform(-.05,.05)-(.1 if i>=14 else 0),3.1-.30*(row//4)-r.uniform(0,.05),.43*(i//7)); c.rotation_euler=(0,0,r.uniform(-.12,.12)); s.C.append(c)
        s.L=[light('AREA',(1.6,-1.6,2.8),40,'#6f8cff',1.0,(.6,2.4,.8)),light('AREA',(-1.4,-1.8,2.4),22,'#ffb070',.8,(.6,2.0,.8))]
def fbuild(k,night=True): 
    key_=('fb',k,night)
    if key_ in MATS: return MATS[key_]
    g=empty(); n=('fch%d' if night else 'fcd%d')%k; box((6,4,8.2),(0,0,4.1),mat('#3a2a26',rough=1),0,parent=g); m=mat(tex=n,rough=.9,emit=.55 if night else 0,ecol='#000',etex=n) if night else mat(tex=n,rough=.9); plane(6,8.2,(0,-2.02,4.1),m,parent=g); IK(box((6.3,.5,.35),(0,-2.05,8.3),mat('#d8c49a',rough=.9),.03,parent=g),.02); c=group(g); MATS[key_]=c; return c
def chicago(night=True,half=3.3,n=5,y0=-3,lp=260):   # улица вдоль +Y
    if night: nightsky(.8,'#3a4a80','#0a1026')
    else: sky_grad('#ffe0b0','#7fb4e0',1.0,0,.45)
    fast(1,1,3); ground(40,90,wet=night)
    for i in range(n):
        for s in(-1,1): ginst(fbuild((i+(s>0)*2)%4,night),(s*(half+2.0),y0+i*6.05,0),(0,0,-s*pi/2)); 
    if night: [lamp((s*(half-.5),y0+3+i*6.05*1,0),lp,yaw=0 if s<0 else pi) for i in range(n-1) for s in(-1,1) if (i+(s>0))%2]
    [box((1.0,90,.14),(s*(half-.45),30,.07),mat(tex='stone',rough=.8),0,uv=.5) for s in(-1,1)]
    return moonlight(1.0) if night else light('SUN',(0,0,20),4.2,'#ffe6c0',.05,(-7,11,0))
class Ferris:   # колесо обозрения: ось Y, лицом к -Y
    def __init__(s,loc,R=9,n=16):
        s.root=empty(loc); s.w=empty((0,0,R+1.6),s.root); K=mat('#c8ccd8',rough=.4,metal=.4); Y_=emat('#ffd070',7)
        for y in(-.7,.7): tube([(R*math.cos(2*pi*i/48),y,R*math.sin(2*pi*i/48)) for i in range(48)],.13,K,s.w,cyc=True); tube([(R*.8*math.cos(2*pi*i/48),y,R*.8*math.sin(2*pi*i/48)) for i in range(48)],.07,K,s.w,cyc=True); [tube([(0,y,0),(R*math.cos(2*pi*i/n),y,R*math.sin(2*pi*i/n))],.05,K,s.w) for i in range(n)]
        [sph(.13,(R*math.cos(2*pi*i/48),-.9,R*math.sin(2*pi*i/48)),Y_,s.w,seg=8) for i in range(48)]; cyl(.5,1.8,(0,0,0),K,s.w,rot=(pi/2,0,0)); s.c=[]
        for i in range(n): c=empty((R*math.cos(2*pi*i/n),0,R*math.sin(2*pi*i/n)),s.w); IK(box((1.5,1.3,1.1),(0,0,-.75),mat(('#b3302a','#2a5a7a','#c08a2c')[i%3],rough=.6),.08,parent=c),.03); plane(1.2,.5,(0,-.68,-.62),emat('#ffd890',4),parent=c); s.c.append(c)
        for y in(-1.3,1.3): [IK(tube([(sx*4.6,y,0),(0,y,R+1.6)],.24,K,s.root),.03) for sx in(-1,1)]
    def spin(s,a): s.w.rotation_euler=(0,a,0); [setattr(c,'rotation_euler',(0,-a,0)) for c in s.c]

class Hall:   # короткий коридор с дверью в торце (y=2.0): номер n, петля слева; open_(a): a<0 — на зрителя, a>0 — от себя
    def __init__(s,n,k=1,w=1.9,hinge=-1,knob=True,col_='#ffb060',inner=None,c='#7c4428'):
        sky('#10141a',.25); fast(2,1,4); floor(w,6,mat(tex='parquet',rough=.35,bump=.1),(0,-.9,0),.55); bwall('wall_hh',2.7,[(-.46,.46,0,2.06)],-w/2,w/2,2.0); W=WH(); [box((.08,6,2.7),(q*(w/2+.04),-.9,1.35),W,0,uv=.5) for q in(-1,1)]; box((w,6,.08),(0,-.9,2.72),mat(tex='plaster',rough=1,tint='#8a7a68'),0,uv=.4); casing(-.46,.46,0,2.06,2.0,sill=False); floor(w*.5,6,mat('#7a2028',rough=.95),(0,-.9,.006))
        s.d=door(None,.91,2.05,num='n%d'%n if n else None,hinge=hinge,knob=knob,c=c); s.d.location=(hinge*.455,2.0,0); s.l,s.setl=gaslamp(None,(.72,1.98,1.78),k); s.l2,s.setl2=gaslamp(None,(-.93,.2,1.85),k); s.l2.rotation_euler=(0,0,pi/2)
        s.K=light('AREA',(-.5,-1.6,2.3),30*k,'#ffc890',.8,(0,1.6,1.1)); s.B=light('AREA',(.6,-.8,2.2),10*k,'#7f9dff',.6,(0,1.8,1.0))
    def open_(s,a): s.d.rotation_euler=(0,0,a)
