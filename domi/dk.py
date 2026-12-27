# Кит серии «Домициан» (Рим, 89 и 96 гг.): Домициан, ты — сенатор, гости, чёрные тени, слуга с серьгой, преторианец, носильщики; надгробия (камень/серебро), масляные лампы, чёрная комната, зеркальный дворец, дом, улица, Колизей, муха и стилус, повязка, кинжал
from nk import *
SK.update({k:'skin_'+k for k in('r1','r2','r3','r4','r5')})
SILV=lambda r=.13: METAL('#d5dce4',r); BRZ=lambda r=.35: METAL('#a8743a',r); BLK=lambda r=.22: mat('#0c0a0f',rough=r,spec=.6)
def fy(p,x,z=1.0): f=p.fk; rx=.226*f; ry=.146*f; return -ry*(1-min(.985,abs(x/rx))**2.8)**(1/2.8)
# ---------------------------------------------------------------- тога: валик через грудь, складки
def drape(p,c,edge,w=1):   # с плеча на экране слева на бедро справа + конец ткани на плече
    M=mat(c,rough=.95); E=mat(edge,rough=.9); f=p.fk; I=p.I
    for j,(dz,r,m) in enumerate(((0,.034,M),(-.052,.028,M),(-.098,.024,M),(-.132,.013,E))):
        P=[(-.205*f,.06,1.215+dz*.45),(-.185*f,-.045*f,1.235+dz*.6)]+[(x*f,fy(p,x*f)-.020-.006*(j==0),1.20-.40*((x+.16)/.36)**.85+dz) for x in(-.13,-.07,0,.07,.13,.18)]+[(.222*f,-.01,.770+dz),(.19*f,.10*f,.80+dz)]
        I(tube(P,r*w,m,p.body,smooth=True,taper=lambda u:.72+.42*math.sin(u*pi)),.7)
    I(loft([(-.40,.050,.012,2.4),(-.10,.066,.018,2.4),(.0,.060,.024,2.4),(.03,.03,.012)],M,p.body,(-.150*f,-.120*f-.012,1.200),(.05,.0,.10),seg=18),.7)
def sandals(p,c='#6a4226'):
    for A,B,ft in p.legs:
        for o in(B,ft):
            for j,m in enumerate(o.data.materials):
                if m and m.name!='ink': o.data.materials[j]=p.S
        S_=mat(c,rough=.8); p.I(loft([(-.004,.050,.112,2.6),(.012,.052,.114,2.6),(.018,.04,.1,2.6)],S_,ft,seg=18),.5); [p.I(tube([(-.050,y,.018),(-.030,y-.004,.062),(0,y-.006,.076),(.030,y-.004,.062),(.050,y,.018)],.009,S_,ft,smooth=True),.4) for y in(-.055,-.005)]
def tgfix(p):   # тога до щиколоток: голень выходит из подола, колени не протыкают ткань; сидя — ткань на коленях
    if getattr(p,'sat',False): return
    Mb=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)
    for (A,B,ft),s in zip(p.legs,(-1,1)):
        an=V(ft.location)+V((0,.03,.07)); top=Mb@V((s*.082,max(-.06,min(.06,an.y*.35)),.33)); [setattr(q,'hide_render',True) for q in grp(A)]; aim(B,top,an); B.scale=(1,1,max(.30,(an-top).length/.335))
def sitdown(p,h=.45,loc=None,yaw=None,c=None):   # сесть; колени под тканью
    p.sit(h); p.sat=True; f=p.fk; M=mat(c,rough=.95) if c else p.C
    if loc is not None: p.root.location=loc
    if yaw is not None: p.root.rotation_euler=(0,0,yaw)
    for A,B,ft in p.legs: [setattr(q,'hide_render',True) for q in grp(A)]
    p.lap=p.I(loft([(-.02,.205*f,.10,3),(.12,.215*f,.105,3),(.30,.200*f,.100,3),(.40,.185*f,.085,3),(.44,.15*f,.05,2.6)],M,p.root,(0,0,h+.05),(pi/2,0,0),seg=30),.9); p.I(loft([(.13,.205*f,.075,3),(.20,.205*f,.070,3),(h-.02,.190*f,.075,3),(h+.10,.170*f,.055,3)],M,p.root,(0,-.375,0),seg=30),.8); return p
def ROM(cl='c_tg',edge='#7a1f4a',base='#efe8da',dr=True,**k):
    a=dict(cloth=cl,sleeve=cl+'s',skin='r1',hair='short',hc='#5a2c16',leg='#b98a66',seed=301,hands=('relax','relax'),kind='dress',eyeR=.054); a.update(k); p=Puppet(**a); p.fk=a.get('fat',1); p.hw=a.get('headw',1); sandals(p); dr and drape(p,base,edge); s0=p.solve; p.sat=False
    def solve(): s0(); tgfix(p)
    p.solve=solve; return p
def ME(**k):   # ты: молодой рыжеватый сенатор, большие уши, веснушки
    a=dict(brow=1.1,nose=1.12,fat=.94,headw=.97,eyeR=.057); a.update(k); p=ROM(**a); curls(p,13,(.30,.37),.034,5); [p.I(sph(.034,(s*(p.hw*.152+.018),.012,.215),p.S,p.head,(.42,.95,1.25),14),.7) for s in(-1,1)]; return p
def grinny(p,line='#7a3a2c'):   # широкая улыбка с зубами: p.smile(0..1)
    p.mst=obj('nm',mesh([],[]),None,p.head); grinrig(p); p.crs=[(tube([(0,0,0)]*5,.0020,mat(line,rough=1),p.head),s) for s in(-1,1)]; g0=p.grin
    def smile(s,o=0):
        p.face(smile=.2+1.0*s,open=o if s<.05 else 0,w=1); g0(max(0,s)); f=p.front
        for q,sd in p.crs: q.hide_render=s<.25; setpts(q,[(sd*(.083+.014*math.sin(v*pi)),f(.150-.075*v,.085)-.005,.158-.075*v) for v in(0,.25,.5,.75,1)])
    p.smile=smile; smile(0); return p
def DOM(**k):   # император: розовые щёки, лавровый венок, пурпур с золотом, очень добрая улыбка
    a=dict(cl='c_dm',edge='#d9a63c',base='#6a2286',skin='r2',hair='short',hc='#7a4a28',seed=302,fat=1.17,brow=.95,nose=1.12,headw=1.06,eyeR=.053,h=1.0); a.update(k); p=ROM(**a); leaves(p.head,.160,.350,11,'#e2ac34'); p.I(torus(.030,.008,(-.150*p.fk,-.150*p.fk,1.195),GOLD(.2),p.body,(pi/2,0,0),n=16),.4)
    p.mst=obj('nm',mesh([],[]),None,p.head); grinrig(p); p.crs=[]
    for s in(-1,1): o=tube([(0,0,0)]*5,.0022,mat('#7a3a2c',rough=1),p.head); p.crs.append((o,s))
    g0=p.grin
    def smile(s,o=0):   # 0 — спокоен, 1 — широкая сладкая улыбка (складки у рта)
        p.face(smile=.2+1.0*s,open=o if s<.05 else 0,w=1); g0(max(0,s)); f=p.front
        for q,sd in p.crs: q.hide_render=s<.15; setpts(q,[(sd*(.083+.014*math.sin(v*pi)),f(.150-.075*v,.085)-.005,.158-.075*v) for v in(0,.25,.5,.75,1)])
    p.smile=smile; smile(0); return p
def GU(i=0,**k):   # гости: старик, толстяк, бородач, тощий, лысый
    a=[dict(cl='c_tg2',edge='#8a2a2a',base='#e4d8bd',skin='r3',hair='grey',hc='#d6d2c8',old=True,fat=.98),dict(cl='c_tg',skin='r5',hair='short',hc='#2a1c14',fat=1.28,headw=1.10,nose=1.2),dict(cl='c_tg3',edge='#6a2458',base='#d9dcdd',skin='r5',hair='short',hc='#3a2418',beard='big',fat=1.08),dict(cl='c_tg2',edge='#8a2a2a',base='#e4d8bd',skin='r1',hair='slick',hc='#1c1412',fat=.84,headw=.96,nose=1.45,h=1.06),dict(cl='c_tg3',edge='#6a2458',base='#d9dcdd',skin='r3',hair='bald',hc='#8a7a68',fat=1.06,old=True)][i%5]; a.update(seed=310+i); a.update(k); return ROM(**a)
def blackout(p,K=None,keep=()):   # чёрная тень: всё чёрное, кроме белков и зрачков
    K=K or BLK(.42); ok={'m_eye'}
    for o in grp(p.root):
        if o.type in('MESH','CURVE') and o not in keep:
            for j,m in enumerate(o.data.materials):
                if m is None or m.name.startswith('ink'): continue
                if o.parent in[e[0] for e in p.eyes] and o not in[x for e in p.eyes for x in(e[2],e[3])]: continue
                if o.parent in[e[1] for e in p.eyes]: continue
                o.data.materials[j]=K
    E=emat('#fff6e2',1.15)
    for e,pu,L,lo,br in p.eyes:
        w=[o for o in e.children if o.type=='MESH' and o not in(L,lo)][0]; w.data.materials[0]=E; br.hide_render=True
    p.mouth.hide_render=p.mop.hide_render=p.teeth.hide_render=True
def ring_(p,s=1): return p.I(torus(.024,.0062,(s*(p.hw*.152+.014),-.012,.142),GOLD(.16),p.head,(pi/2,0,s*.45),n=18),.35)
def SHD(ear=False,**k):   # чёрная тень: человек, с головой закутанный в чёрное; у «твоей» — золотая серьга поверх ткани
    a=dict(cl='c_sv',dr=False,skin='r4',hair='bald',hc='#0c0a0f',seed=320,fat=1.0,detail=False,h=1.10,eyeR=.050); a.update(k); p=ROM(**a); r=p.I(torus(.030,.0075,(.216,-.062,.085),GOLD(.14),p.head,(pi/2,0,.45),n=18),.35) if ear else None; blackout(p,keep=grp(r) if r else ()); H=p.head; K=BLK(.42); I=p.I
    I(loft([(-.07,.165,.12,2.3,0,.045),(.08,.196,.165,2.5,0,.03),(.24,.196,.172,2.5,0,.028),(.36,.172,.166,2.4,0,.02),(.44,.12,.12,2.1,0,.03),(.485,.03,.03,2,0,.06)],K,H,(0,.030,0),seg=30),.8); I(torus(1,.10,(0,-.130,.20),K,H,(pi/2,0,0),n=30),.5).scale=(.168,.222,.19)
    [I(tube([(-.19,.02,1.21-.05*j),(-.13,fy(p,-.13)-.018,1.17-.07*j),(0,fy(p,0)-.022,1.10-.095*j),(.13,fy(p,.13)-.018,1.17-.07*j),(.19,.02,1.21-.05*j)],.022,K,p.body,smooth=True),.5) for j in range(3)]; return p
def SLV(**k):   # тот же слуга, отмытый: серьга выдаёт
    a=dict(cl='c_sv',edge='#5a3c22',base='#8a6a44',dr=False,skin='r4',hair='short',hc='#15100e',seed=321,fat=.98,h=1.04,brow=1.15,eyeR=.054); a.update(k); p=ROM(**a); p.I(torus(.205*p.fk,.020,(0,0,.93),mat('#4a2c18',rough=.8),p.body),.6).scale=(1,.72,1); p.ear=ring_(p); return p
def galea(p,crest='#b81f1a'):
    H=empty((0,0,0),p.head,(-.04,0,0)); I=p.I; B=BRZ(.28); w=.152*p.hw; G=GOLD(.25)
    I(loft(srings([(.300,w+.026,.170),(.340,w+.026,.172),(.40,w+.014,.160),(.45,w-.03,.122),(.485,.05,.05),(.490,.01,.01)],4),B,H,seg=34),1); I(loft([(.298,w+.032,.178),(.330,w+.034,.180)],G,H,seg=34,cap=False),.6); I(loft([(-.02,.10,.02,2.2,0,.150),(.06,w+.02,.05,2.4,0,.118),(.18,w+.030,.060,2.6,0,.100),(.305,w+.028,.066,2.6,0,.095)],B,H,seg=26),.8)
    [I(loft([(-.115,.018,.010,2.2),(-.07,.034,.012,2.4),(.0,.040,.012,2.4),(.055,.034,.011,2.4)],B,H,(s*(w+.012),-.070,.215),(0,0,s*1.15),seg=14),.6) for s in(-1,1)]; R=mat(crest,rough=1); P=[]
    for i in range(19): a=.02+2.70*i/18; P.append((-(.200+.0)*math.cos(a)*.88,.300+.200*math.sin(a)*.92))
    Q=[(-(.305)*math.cos(.04+2.62*i/18)*.88,.315+.300*math.sin(.04+2.62*i/18)*.93) for i in range(19)]; g=empty((0,.012,.0),H,(0,0,pi/2)); I(prism(P+Q[::-1],.050,R,g,bevel=.008),.9); [tube([(P[i][0],s*.0265,P[i][1]),(Q[i][0],s*.0265,Q[i][1])],.0022,mat('#6a100e',rough=1),g,res=1) for i in range(1,18) for s in(-1,1)]; return H
def PRT(**k):   # преторианец: шлем с гребнем, бронзовый панцирь, красный плащ
    a=dict(cl='c_pr',edge='#6a1410',base='#a8261f',dr=False,skin='r5',hair='short',hc='#1c1512',seed=330,fat=1.12,h=1.14,brow=1.4,nose=1.25,headw=1.02,hands=('hold','hold')); a.update(k); p=ROM(**a); f=p.fk; B=BRZ(.25); I=p.I
    I(loft([(.80,.206*f,.150*f,2.8),(.90,.200*f,.150*f,2.8),(1.05,.222*f,.160*f,2.7),(1.16,.226*f,.146*f,2.7),(1.215,.18*f,.12*f,2.4)],B,p.body,seg=36),.9); [I(tube([(s*.02,-.166*f,1.12),(s*.075*f,-.170*f,1.06),(s*.13*f,-.158*f,1.10)],.010,B,p.body,smooth=True),.4) for s in(-1,1)]; [I(tube([(-.05,-.158*f,z),(0,-.163*f,z-.006),(.05,-.158*f,z)],.007,B,p.body,smooth=True),.3) for z in(.98,.92,.86)]
    [I(box((.052,.016,.20),(.212*f*math.sin(a_),-.156*f*math.cos(a_),.70),mat('#5a1a14',rough=.9),.008,(.06*math.cos(a_),0,a_),p.body),.5) for a_ in np_(-1.5,1.5,9)]; [I(sph(.062,(s*.215*f,0,1.19),B,p.body,(1,1,.62),16),.6) for s in(-1,1)]; I(loft([(.22,.30,.03,2.2,0,.235),(.70,.27,.035,2.3,0,.205),(1.20,.21,.04,2.4,0,.135),(1.235,.12,.03,2.2,0,.115)],mat('#8a1c18',rough=1),p.body,seg=26),.9); galea(p); return p
def CAR(i=0,**k):   # чужой носильщик: тёмный плащ с капюшоном, лица не видно, блестят глаза
    a=dict(cl='c_sv',dr=False,skin='r4',hair='bald',hc='#100c0c',seed=340+i,fat=1.06,h=1.04,sleeve='#2a2730',hands=('hold','hold')); a.update(k); p=ROM(**a); M=mat('#2c2933',rough=1); K=mat('#120e10',rough=.9)
    for o in grp(p.root):
        if o.type=='MESH':
            for j,m in enumerate(o.data.materials):
                if m==p.C: o.data.materials[j]=M
                if m==p.S and o.parent==p.head: o.data.materials[j]=K
    for e,pu,L,lo,br in p.eyes: [o.data.materials.__setitem__(0,K) for o in(L,lo)]; br.hide_render=True
    H=p.head; p.I(loft([(-.06,.17,.13,2.3,0,.05),(.08,.200,.175,2.5,0,.03),(.24,.200,.180,2.5,0,.030),(.36,.176,.172,2.4,0,.02),(.44,.12,.12,2.1,0,.03),(.485,.03,.03,2,0,.06)],M,H,(0,.045,0),seg=30),.8); p.I(torus(1,.10,(0,-.128,.20),M,H,(pi/2,0,0),n=30),.5).scale=(.172,.225,.19); return p
# ---------------------------------------------------------------- надгробие, лампа, посуда
def stele(k='you',silver=False,par=None,loc=(0,0,0),rot=(0,0,0),s=1):   # лицом к -Y, низ z=0; 0.46 x 0.80
    g=empty(loc,par,rot); g.scale=(s,)*3; M=mat(tex='rockd',rough=.9,tint='#a39d94',bump=.2) if not silver else SILV(.14); I=lambda o,k_=1: ink(o,.0055*k_)
    I(box((.46,.075,.655),(0,0,.3275),M,.010,parent=g,uv=1.2)); I(prism([(-.24,0),(.24,0),(.225,.045),(0,.165),(-.225,.045)],.082,M,g,(0,0,.655),bevel=.006)); I(cyl(.036,.018,(0,-.044,.710),M,g,(pi/2,0,0),seg=18),.5); [I(sph(.026,(s_*.215,0,.715),M,g,(1,.9,1.2),12),.6) for s_ in(-1,1)]
    T_=mat(tex=('ss_' if silver else 'sl_')+k,rough=.88 if not silver else .20,metal=0 if not silver else .78,bump=.5,spec=.3 if not silver else .6); o=plane(.435,.628,(0,-.0385,.327),T_,parent=g); I(box((.54,.13,.05),(0,0,.0),M,.010,parent=g,uv=1.2)); return g
class Flame:
    def __init__(s,par,loc,sc=1,power=12,col='#ffb060',seed=1,lit=True):
        s.g=empty(loc,par); s.g.scale=(sc,)*3; s.sd=seed; s.p=power; s.a=loft(srings([(0,.004,.004),(.014,.013,.013),(.034,.012,.012),(.062,.005,.005),(.085,.0006,.0006)],4),emat('#ff9a30',7).copy(),s.g,seg=12); s.b=loft(srings([(.004,.003,.003),(.014,.008,.008),(.030,.006,.006),(.045,.001,.001)],4),emat('#fff2c4',16),s.g,(0,0,.001),seg=10); s.b.scale=(1.12,1.12,1); s.h=plane(.50,.50,(0,.02,.035),emat('#ff9a40',.55,.5,tex='glow',alphatex=True).copy(),parent=s.g); s.h.visible_shadow=False; s.h.visible_diffuse=False; s.h.visible_glossy=False; s.L=light('POINT',(0,-.02,.06),power,col,.03,parent=s.g) if power else None
        for o in(s.a,s.b): o.visible_shadow=False
        s.u(0,1)
    def u(s,t,on=1,lean=0):
        f=1+.10*nz(t*6,s.sd)+.06*nz(t*13,s.sd+3); z=max(.001,on); s.a.scale=(.6+.4*z,.6+.4*z,z*f*(1+.12*nz(t*8,s.sd+7))); s.b.scale=(1.12*z,1.12*z,z*f); s.g.rotation_euler=(.10*nz(t*3,s.sd+1),lean+.14*nz(t*3.4,s.sd+2),0); [setattr(o,'hide_render',on<.02) for o in(s.a,s.b,s.h)]; s.h.scale=(z*f,)*3
        if s.L: s.L.data.energy=s.p*z*f
def olamp(par=None,loc=(0,0,0),rot=(0,0,0),s=1,power=12,seed=1,m=None):   # римская масляная лампа-лодочка
    g=empty(loc,par,rot); g.scale=(s,)*3; M=m or mat('#8a4a2c',rough=.7); IK(loft(srings([(0,.034,.034),(.008,.050,.050),(.028,.058,.058),(.044,.046,.046),(.048,.014,.014)],3),M,g,seg=24),.004); IK(loft([(0,.018,.013),(.05,.020,.014),(.062,.013,.010)],M,g,(0,-.040,.026),(pi/2-.12,0,0),seg=14),.003); IK(torus(.024,.007,(0,.066,.034),M,g,(0,pi/2,0),n=14),.002); F=Flame(g,(0,-.098,.040),1.25,power,seed=seed); return g,F
def bplate(par=None,loc=(0,0,0),s=1,food=True,m=None,seed=1):   # чёрное блюдо: виноград, рыба, яйцо, хлеб
    g=empty(loc,par); g.scale=(s,)*3; M=m or BLK(.16); R=random.Random(seed); IK(loft([(0,.09,.09),(.010,.095,.095),(.016,.150,.150),(.030,.180,.180),(.034,.176,.176),(.020,.140,.140),(.016,.03,.03)],M,g,seg=36),.004); torus(.177,.0045,(0,0,.032),mat('#4a4656',rough=.2,spec=.8) if not m else m,g); GR=[]
    if food:
        F_=mat('#1d1923',rough=.14,spec=.8)
        for i in range(17): a=R.random()*2*pi; q=R.uniform(0,.045); o=IK(sph(.0165,(-.055+q*math.cos(a),-.035+q*math.sin(a),.034+.020*(i%3)),F_,g,seg=12),.002); GR.append(o)
        IK(tube([(-.055,-.03,.09),(-.045,-.01,.125),(-.02,0,.13)],.004,F_,g),.001); f=empty((.035,.062,.040),g,(0,0,.35)); IK(loft(srings([(-.085,.002,.012),(-.06,.012,.030),(-.02,.022,.036),(.03,.018,.026),(.06,.006,.010),(.072,.004,.020),(.092,.002,.034)],3),F_,f,rot=(0,pi/2,0),seg=16),.003); sph(.0055,(-.062,-.020,.010),emat('#e8e2d0',.8),f,seg=8)
        IK(sph(.030,(.070,-.045,.048),F_,g,(1,1,1.22),16),.002); IK(loft(srings([(0,.045,.036),(.018,.050,.040),(.036,.034,.026),(.040,.004,.004)],3),F_,g,(.005,-.085,.026),seg=20),.003)
    return g
def goblet(par=None,loc=(0,0,0),s=1,m=None): g=empty(loc,par); g.scale=(s,)*3; IK(loft(srings([(0,.040,.040),(.008,.038,.038),(.020,.010,.010),(.060,.009,.009),(.080,.034,.034),(.120,.046,.046),(.160,.044,.044),(.158,.040,.040),(.100,.02,.02)],3),m or BLK(.14),g,seg=24),.003); return g
# ---------------------------------------------------------------- чёрная комната
CEIL=[]
_light0=light
NOFL=[0]
def light(kind,loc,power,color='#ffffff',size=.3,target=None,spot=60,blend=.5,parent=None):   # в чёрной комнате площадной свет не пачкает потолок (и пол, если NOFL)
    l=_light0(kind,loc,power,color,size,target,spot,blend,parent)
    if kind=='AREA' and CEIL:
        try:
            e=empty((0,0,0)); co=bpy.data.collections.new('nl'); l.light_linking.receiver_collection=co
            for o in CEIL[:1+NOFL[0]]: co.objects.link(o)
            for q in co.collection_objects: q.light_linking.link_state='EXCLUDE'
        except ReferenceError: CEIL.clear()
    return l
def blackroom(w=7.2,d=11,h=4.2,y0=-4,ceil=True,back=True,gl=.10):
    W=mat(tex='blkw',rough=.75,bump=.6,spec=.35); fl=floor(w+2,d+2,mat(tex='blkm',rough=gl,spec=.75),(0,y0+d/2,0),.55)
    if back: plane(w+2,h,(0,y0+d,h/2),W,uv=.5)
    [plane(d+2,h,(s*w/2,y0+d/2,h/2),W,(0,0,-s*pi/2),uv=.5) for s in(-1,1)]
    if ceil: CEIL[:]=[box((w+2,d+2,.1),(0,y0+d/2,h+.05),mat(tex='blkm',rough=.5,spec=.4),0,uv=.4),fl]
    return fl
def place(k,x,y,yaw,s=1,tb=True,seed=1,power=9,food=True,lamp=True):   # место гостя: низкий чёрный столик, блюдо, надгробие с лампой; yaw — куда смотрит
    g=empty((x,y,0),None,(0,0,yaw)); T_=BLK(.25); r={}
    if tb: IK(box((.98,.50,.05),(0,0,.52),T_,.012,parent=g),.008); [IK(box((.06,.06,.50),(a*.42,b*.18,.25),T_,.008,parent=g),.006) for a in(-1,1) for b in(-1,1)]
    r['st']=stele(k,False,g,(.30,.06,.55),(0,0,-.10),.82*s); r['lp'],r['F']=olamp(g,(.02,-.10,.545),(0,0,.25),1.05,power,seed) if lamp else (None,None); r['pl']=bplate(g,(-.24,-.06,.545),.92,food,seed=seed); r['g']=g; return r
def throne(loc,yaw=0,m=None):
    g=empty(loc,None,(0,0,yaw)); M=m or BLK(.2); G=GOLD(.25); IK(box((1.0,.80,.12),(0,.0,.40),M,.02,parent=g),.010); IK(box((1.0,.12,1.55),(0,.40,.85),M,.03,parent=g),.012); [IK(box((.12,.82,.10),(s*.50,0,.72),M,.02,parent=g),.008) for s in(-1,1)]; [IK(cyl(.045,.70,(s*.50,-.36,.36),M,g,seg=14),.006) for s in(-1,1)]; [IK(sph(.055,(s*.50,.40,1.66),G,g,seg=14),.005) for s in(-1,1)]; [tube([(s*.46,.335,.50),(s*.46,.335,1.58),(0,.335,1.58)],.012,G,g) for s in(-1,1)]; return g
# ---------------------------------------------------------------- дворец с зеркальными стенами
def deep(g=7,m=9): c=bpy.context.scene.cycles; c.glossy_bounces=g; c.max_bounces=m
def mirwall(w,h,loc,yaw,rough=.025,tint='#e6d6b0',parent=None):   # «фенгит»: полированный камень-зеркало с прожилками
    return plane(w,h,loc,mat(tex='pheng',rough=rough,metal=1,tint=tint),(0,0,yaw),parent,uv=.42)
def colm(x,y,h=4.0,r=.19,m=None): M=m or mat(tex='mbw',rough=.35); G=GOLD(.3); IK(cyl(r,h-.6,(x,y,h/2),M,seg=26),.012); IK(box((r*2.9,r*2.9,.14),(x,y,.07),M,.02),.010); IK(torus(r*1.12,.05,(x,y,.19),M),.008); IK(loft(srings([(h-.32,r*.98,r*.98),(h-.20,r*1.15,r*1.15),(h-.06,r*1.6,r*1.6)],3),G,seg=26),.010).location=(x,y,0); IK(box((r*3.3,r*3.3,.10),(x,y,h-.04),G,.015),.008)
def mhall(L=16,w=4.6,h=4.4,y0=-3,st=2.6,end=True,sides=True,cols=True,fl='mbf',fr=.14):
    f=floor(w+1,L,mat(tex=fl,rough=fr,spec=.6),(0,y0+L/2,0),.42); box((w+1,L,.1),(0,y0+L/2,h+.05),mat('#4a1820',tex='mbp',rough=.8),0,uv=.4)
    if sides: [mirwall(L,h-.9,(s*w/2,y0+L/2,(h-.9)/2+.55),-s*pi/2) for s in(-1,1)]; [box((.10,L,.55),(s*(w/2+.02),y0+L/2,.275),mat(tex='mbp',rough=.4),0,uv=.5) for s in(-1,1)]; [IK(box((.12,L,.38),(s*(w/2-.02),y0+L/2,h-.18),mat(tex='mbw',rough=.6),.01,uv=.5),.008) for s in(-1,1)]; [IK(box((.14,L,.05),(s*(w/2-.03),y0+L/2,.57),GOLD(.3),.008),.005) for s in(-1,1)]
    if cols: [colm(s*(w/2-.20),y0+.8+i*st,h-.35) for s in(-1,1) for i in range(int((L-.6)//st)+1)]
    if end: plane(w+1,h,(0,y0+L,h/2),mat(tex='mbp',rough=.6),uv=.4)
    return f
def bigdoor(y,w=2.0,h=3.3,m=None,parent=None):   # двустворчатая бронзовая дверь; u(a) — открыть
    g=empty((0,y,0),parent); B=m or METAL('#6a4a2a',.40); M=mat(tex='mbw',rough=.6); [IK(box((.22,.30,h+.22),(s*(w/2+.11),0,(h+.22)/2),M,.02,parent=g),.010) for s in(-1,1)]; IK(box((w+.7,.34,.26),(0,0,h+.13),M,.02,parent=g),.010); E=[]
    for s in(-1,1):
        e=empty((s*w/2,0,0),g); IK(box((w/2-.01,.07,h-.02),(-s*w/4,0,h/2),B,.008,parent=e),.008); [IK(box((w/2-.26,.03,.70),(-s*w/4,sd*.045,z),B,.012,parent=e),.005) for z in(.62,1.55,2.48) for sd in(-1,1)]; [IK(sph(.030,(-s*(w/4+a*(w/4-.09)),sd*.045,zz),GOLD(.3),e,(1,.6,1),10),.003) for a in(-1,1) for zz in(.16,1.08,2.02,2.96) for sd in(-1,1)]; IK(torus(.10,.018,(-s*(w/2-.16),-.075,1.36),GOLD(.2),e,(pi/2,0,0),n=20),.004); E.append((e,s))
    def u(a): [setattr(e,'rotation_euler',(0,0,s*a)) for e,s in E]
    return g,u
# ---------------------------------------------------------------- твой дом
def rhouse(w=4.4,d=5,h=4.6,y=0,dw=1.10,dh=2.20,side=True,fl='tiles_ch',ftint='#a89a86'):   # комната к -Y от стены y с дверью наружу; дверь открывается внутрь
    M=mat(tex='pompr',rough=.9); [plane(ww,h,(x,y,h/2),M,uv=.38) for ww,x in(((w-dw)/2+.0,-(w+dw)/4),((w-dw)/2,(w+dw)/4))]; plane(dw,h-dh,(0,y,(h+dh)/2),M,uv=.38); [box((.14,.16,dh),(s*(dw/2+.0),y+.08,dh/2),mat('#2a1c18'),0) for s in(-1,1)]
    if side: [plane(d,h,(s*w/2,y-d/2,h/2),M,(0,0,-s*pi/2),uv=.38) for s in(-1,1)]
    floor(w+2,d+2,mat(tex=fl,rough=.35,tint=ftint),(0,y-d/2,0),.42); F=mat(tex='wood_dark',rough=.7,tint='#b08a68'); [IK(box((.12,.16,dh+.1),(s*(dw/2+.05),y-.02,dh/2+.05),F,.012),.008) for s in(-1,1)]; IK(box((dw+.34,.18,.14),(0,y-.02,dh+.06),F,.012),.008)
    e=empty((-dw/2,y-.02,0)); D_=mat(tex='wood_dark',rough=.65,tint='#a8764c'); [IK(box((dw/4-.008,.06,dh-.02),(dw/8+dw/4*i,0,dh/2),D_,.008,parent=e,uv=.8),.007) for i in range(4)]; B=BRZ(.4); [IK(box((dw-.06,.022,.10),(dw/2,-.040,z),B,.006,parent=e),.005) for z in(.40,1.75)]; [IK(sph(.024,(.12+.17*i,-.058,z),B,e,(1,.6,1),10),.003) for i in range(6) for z in(.40,1.75)]; return e
def candel(loc,h=1.25,power=20,seed=1): g=empty(loc); B=BRZ(.3); [IK(tube([(0,0,.10),(.09*math.cos(a),.09*math.sin(a),.05),(.17*math.cos(a),.17*math.sin(a),.0)],.014,B,g,smooth=True),.004) for a in(.5,2.6,4.7)]; IK(cyl(.014,h-.1,(0,0,h/2),B,g,seg=10),.004); IK(loft([(h-.02,.03,.03),(h,.075,.075),(h+.012,.075,.075)],B,g,seg=20),.004); l,F=olamp(g,(0,0,h+.012),(0,0,.0),1.1,power,seed); return g,F
# ---------------------------------------------------------------- улица, носилки, Рим
def insula(k,w=5,d=5,h=7,e=1.1):
    g=empty(); IK(box((w,d,h),(0,0,h/2),mat(tex='ins%d'%k,rough=.95,emit=e,ecol='#000',etex='ins%d_e'%k),0,parent=g,fit=True),.03); IK(prism([(-w/2-.35,0),(w/2+.35,0),(0,1.25)],d+.6,mat('#a04a2c',tex='ribd' if 0 else 'concrete',rough=.95,tint='#b8583a'),g,(0,0,h)),.03); return g
def rstreet(y0=-4,n=5,half=2.3,seed=1,e=1.1):
    floor(16,60,mat(tex='basal',rough=.34,bump=.5,spec=.6),(0,y0+24,0),.36); G=[group(insula(k,5,5,h,e)) for k,h in((0,7),(1,8.2),(2,6.4))]; R=random.Random(seed)
    for i in range(n): [ginst(G[(i+q)%3],(s*(half+2.5+R.uniform(0,.3)),y0+5.05*i,0),(0,0,-s*pi/2)) for q,s in((0,-1),(1,1))]
    [IK(box((.55,60,.16),(s*(half-.1),y0+24,.08),mat(tex='rockd',rough=.9,tint='#6a6872'),.03,uv=.6),.012) for s in(-1,1)]
def torchw(loc,s=1,power=60,seed=1,yaw=0): g=empty(loc,None,(0,0,yaw)); W=mat(tex='wood_dark',rough=.9); IK(tube([(0,.16,-.30),(0,0,0)],.028,W,g),.006); IK(cyl(.055,.12,(0,-.02,.05),METAL('#3a2c22',.5),g,(-.45,0,0),seg=14),.005); return Flame(g,(0,-.03,.09),3.4*s,power,seed=seed)
def lectica(par=None,loc=(0,0,0)):   # носилки: короб, шторки, шесты; u(op,t)
    g=empty(loc,par); W=mat(tex='wood_dark',rough=.6,tint='#8a5a3a'); G=GOLD(.3); IK(box((.98,1.55,.10),(0,0,0),W,.015,parent=g),.010); [IK(box((.06,.06,1.15),(sx*.46,sy*.74,.60),W,.010,parent=g),.007) for sx in(-1,1) for sy in(-1,1)]; IK(box((1.12,1.70,.07),(0,0,1.20),W,.015,parent=g),.010); IK(loft([(1.23,.52,.82,5),(1.36,.30,.55,4),(1.42,.05,.10,2)],mat('#6a2a3a',rough=.95),g,seg=28),.010); [IK(sph(.035,(sx*.54,sy*.83,1.26),G,g,seg=10),.004) for sx in(-1,1) for sy in(-1,1)]; [IK(cyl(.030,4.0,(sx*.56,0,.12),W,g,(pi/2,0,0),seg=12),.006) for sx in(-1,1)]; M=mat('#5a2030',rough=1); C=[]
    for sx in(-1,1):
        for q in(-1,1): o,u=curtain2(.74,1.06,(sx*.50,q*.74,.08),M,g,6,.025,1,(0,0,-pi/2 if q>0 else pi/2)); C.append((u,sx))
    def u(op,t): [f(op,t,.010) for f,_ in C]
    return g,u
def rome(sunset=True):   # Рим с воздуха: Колизей, дома, холмы
    G=[group(insula(k,4,4,h,.9)) for k,h in((0,4.6),(1,5.4),(2,4.0))]; R=random.Random(4); floor(300,300,mat('#8a7458',tex='soil',rough=1),(0,60,0),.1); g=empty((0,0,0)); C=mat(tex='colos',rough=.95)
    IK(loft([(0,12.5,10.3),(7.6,12.3,10.1)],C,g,seg=72,cap=False,uvr=(4,1)),.05); IK(loft([(7.6,10.6,8.4),(7.7,12.4,10.2)],mat('#c8b48c',rough=1),g,seg=72,cap=False),.03); ST=mat('#d9c49a',rough=1); ST2=mat('#a8906a',rough=1)
    for q in range(7): z0=1.2+.92*q; a=5.6+.72*q; b=4.0+.64*q; loft([(z0,a,b),(z0+.92,a,b),(z0+.92,a+.72,b+.64)],(ST,ST2)[q%2],g,seg=60,cap=False)
    land(hf=ridges(4,70,4,-1),loc=(0,150,0),w=300); cyl(1,.1,(0,0,1.22),mat('#f0cf96',rough=1),g,seg=60).scale=(5.7,4.1,1); 
    for i in range(-9,10):
        for j in range(-5,20):
            x,y=i*5.0+R.uniform(-.9,.9),j*5.0+R.uniform(-.9,.9)
            if (x/16.5)**2+(y/14.5)**2<1 or R.random()<.12: continue
            ginst(G[R.randrange(3)],(x,y,-.4*R.random()),(0,0,R.choice((0,pi/2))+R.uniform(-.08,.08)),R.uniform(.62,.95))
    return g
# ---------------------------------------------------------------- муха, стилус, повязка, кинжал
class Fly:
    def __init__(s,sc=1):
        s.g=empty(); s.g.scale=(sc,)*3; K=mat('#1c1a26',rough=.25,spec=.8); K2=mat('#26304a',rough=.18,spec=.9,metal=.4); I=lambda o,k=1: ink(o,.0012*k); I(sph(.0125,(0,.004,.016),K,s.g,(1,1.25,.95),18)); I(sph(.0145,(0,.026,.015),K2,s.g,(.95,1.45,.85),20)); s.h=empty((0,-.0135,.017),s.g); I(sph(.0082,(0,0,0),K,s.h,(1.2,.8,1),16)); s.ey=[I(sph(.0062,(q*.0066,-.0022,.0022),mat('#a8221c',rough=.18,spec=.9),s.h,(.85,.9,1.15),16)) for q in(-1,1)]; [sph(.0012,(q*.0066-.002,-.0078,.0052),emat('#ffffff',2.2),s.h,seg=8) for q in(-1,1)]; [tube([(q*.0018,-.0066,-.002),(q*.0032,-.0105,-.0048)],.0006,K,s.h) for q in(-1,1)]
        s.w=[]
        for q in(-1,1): e=empty((q*.006,.004,.0245),s.g); o=plane(.036,.018,(q*.018*0,.018,0),mat(tex='flyw',rough=.15,alphatex=True,spec=.8),(-pi/2,0,pi/2),e); s.w.append((e,q))
        s.lg=[[tube([(0,0,0)]*3,.00095,K,s.g,res=1),q,j] for q in(-1,1) for j in range(3)]; s.u(0)
    def u(s,t,rub=1,dead=0,fl=0):
        for e,q in s.w: e.rotation_euler=(.10+.05*math.sin(t*31)*(fl>0),0,q*(.24+.9*fl*abs(math.sin(t*70)))+q*.4*dead)
        for o,q,j in s.lg:
            y=-.006+.010*j; a=V((q*.008,y,.012)); k=V((q*(.022+.002*j),y-.010+.012*j,.022)); f=V((q*(.030+.003*j),y-.016+.020*j,0))
            if j==0 and rub: w=.0045*math.sin(t*26); k=V((q*.013,-.026,.024)); f=V((q*.0022,-.0365+q*w,.017+q*w*.4))
            if dead: k=V((q*.030,y-.012+.016*j,.006)); f=V((q*.044,y-.018+.026*j,.003))
            setpts(o,[tuple(a),tuple(k),tuple(f)])
        s.h.rotation_euler=(.10*math.sin(t*5.3)*(1-dead),0,.35*nz(t*2.2,4)*(1-dead))
def stylus(par=None,loc=(0,0,0),rot=(0,0,0),s=1): g=empty(loc,par,rot); g.scale=(s,)*3; G=GOLD(.18); IK(loft(srings([(0,.0004,.0004),(.03,.0022,.0022),(.06,.0040,.0040),(.17,.0046,.0046),(.185,.0062,.0062),(.20,.0062,.0030),(.225,.0110,.0016)],3),G,g,seg=14),.0012); [torus(.0050,.0011,(0,0,z),G,g,n=14) for z in(.066,.074,.166)]; return g
def bandage(p,i=0,n=11,dirty=True):   # повязка на предплечье и кисти; w(0..1) — сколько намотано
    F=p.arm[i][1]; M=mat('#e9e0cc',tex='turb' if os.path.exists(T+'turb.png') else None,rough=1); O=[]
    for j in range(n): z=.004-(p.lb+.012)*j/(n-1); r=.0515-.004*(j/(n-1)); o=IK(torus(r,.0125,(0,0,z),M,F,(.16*(-1)**j,.12,0),n=20),.0032); O.append(o)
    h=IK(loft([(.005,.036,.046,2.4),(-.03,.036,.052,2.6),(-.062,.034,.052,2.6),(-.066,.02,.04)],M,p.arm[i][2],seg=18),.004); tl=IK(tube([(-.03,-.045,-.10),(-.045,-.062,-.15),(-.040,-.060,-.21)],.010,M,F,smooth=True),.003)
    def w(k): [setattr(o,'hide_render',j/(n-1)>k) for j,o in enumerate(O)]; h.hide_render=k<.98; tl.hide_render=k<.98
    w(1); p.bw=w; return O
def pugio(par=None,loc=(0,0,0),rot=(0,0,0),s=1): g=empty(loc,par,rot); g.scale=(s,)*3; IK(prism([(-.022,0),(.022,0),(.030,-.07),(.020,-.13),(0,-.23),(-.020,-.13),(-.030,-.07)],.007,METAL('#dfe6ee',.10),g,bevel=.003),.0025); tube([(0,-.005,-.01),(0,-.005,-.19)],.002,METAL('#8a929c',.2),g); IK(box((.085,.022,.018),(0,0,.004),GOLD(.25),.005,parent=g),.002); IK(cyl(.012,.085,(0,0,.052),mat('#3a2016',rough=.6),g,seg=12),.002); IK(sph(.018,(0,0,.102),GOLD(.25),g,(1.2,.7,1),12),.002); return g
def doorset2(*a): return rhouse(*a)
