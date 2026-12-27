# Стамбул-кит: ты, Ахмед/султан, немой великан, гости, янычары, мечети, дома с эркерами, крыши, подвал-кофейня, посуда
from qk import *
SH.clear()
SK.update(m1='skin_m1',m2='skin_m2',m3='skin_m3',m4='skin_m4')
BRASS=lambda r=.28: METAL('#c08a3e',r)
COPPER=lambda r=.30: METAL('#b4623a',r)
# ---------------------------------------------------------------- люди
def turban(p,tex='turb',r=.205,h=.17,z0=.315,cap='#a8261f',n=6,fold=.62,par=None,top=None):
    H=par or p.head; I=p.I; g=empty((0,0,0),H); M=mat(tex=tex,rough=.9,bump=.25); pr=lambda u:(.30+.70*math.sin(cl(.12+u*.88)*pi)**.55)   # профиль
    R=[(z0-.012,.150,.140)]+[(z0+h*u,max(.03,r*pr(u)),max(.03,r*pr(u)*.95)) for u in np_(0,1,13)]; I(loft(R,M,g,seg=34),1)
    if cap: I(loft(srings([(z0+h*.80,.095,.095),(z0+h*(1.12 if top is None else top),.080,.080),(z0+h*(1.22 if top is None else top+.10),.030,.030)],4),mat(cap,rough=.8),g,seg=20),.8)
    for i in range(n):
        P=[]; ph=i*2.4
        for a in np_(0,2*pi,30)[:-1]: u=cl(.16+.66*(i+.5)/n+.13*math.sin(a+ph)+.05*math.sin(2*a+ph),.05,.93); rr=r*pr(u); P.append((rr*math.sin(a),-rr*.95*math.cos(a),z0+h*u))
        I(tube(P,h/n*fold,M,g,cyc=True,res=2),.75)
    p.turb=g; return g
def curls(p,n=15,z=(.27,.36),r=.036,seed=3):
    R=random.Random(seed)
    for i in range(n):
        a=(-2.45+4.9*i/(n-1)); q=R.uniform(*z); w=.158; p.I(sph(R.uniform(.8,1.15)*r,(w*math.sin(a)*1.02,.012-.140*math.cos(a)*(.98),q),p.HM,p.head,seg=10),.6)
def ME(cap=True,**k):   # ты — хозяин тайной кофейни
    a=dict(cloth='c_me',skin='m1',hair='short',hc='#2a1a12',leg='#4a3424',seed=1,brow=1.15,sleeve='c_mes',hands=('relax','relax'),kind='uniform',eyeR=.056); a.update(k); p=Puppet(**a); curls(p)
    if cap: turban(p,'turb_r',.176,.075,.355,'#8a2a20',3,.8,top=1.35)
    f=p.front; [p.I(tube([(s*.006,f(.135)-.006,.137),(s*.030,f(.135,.03)-.006,.131),(s*.054,f(.135,.054)-.004,.139)],.0062,p.HM,p.head,smooth=True,taper=lambda u:1.25-.8*u),.4) for s in(-1,1)]; return p
def ahface(p,big=1.0):   # густые сросшиеся брови, шрам через левый глаз, короткая чёрная борода
    f=p.front; H=p.head; I=p.I; B=p.HM
    p.uni=I(tube([(-.030,f(.322,.03)-.008,.324),(0,f(.318)-.010,.316),(.030,f(.322,.03)-.008,.324)],.0135,B,H,smooth=True),.6)
    SC=mat('#7c2a20',rough=.8); x0=.074; I(tube([(x0+.012,f(.372,x0+.012)-.006,.372),(x0+.004,f(.335,x0)-.016,.338)],.0060,SC,H),.0) ; tube([(x0+.004,f(.176,x0)-.006,.182),(x0-.004,f(.140,x0)-.005,.140),(x0-.012,f(.108,x0-.012)-.004,.110)],.0060,SC,H,smooth=True); [tube([(x0-.018,f(z,x0)-.006,z+.004),(x0+.016,f(z,x0)-.006,z-.004)],.0036,SC,H) for z in(.168,.146,.124)]
    p.mst=I(prism([(-.064,-.012),(-.034,.016),(0,.010),(.034,.016),(.064,-.012),(.080,-.05),(.052,-.030),(0,-.016),(-.052,-.030),(-.080,-.05)],.026,B,H,(0,f(.135)-.006,.134),bevel=.005),.8)
    I(loft(srings([(-.075*big,.012,.012),(-.055*big,.050,.040),(-.01,.098,.060),(.035,.118,.050),(.062,.112,.030)],4),B,H,(0,f(.035)+.040,.0),seg=20),.9)
    for s in(-1,1): I(tube([(s*.156,-.036,.235),(s*.154,-.056,.16),(s*.140,-.082,.085),(s*.098,-.112,.022)],.022,B,H,smooth=True),.7)
def AHM(sultan=False,tb=True,**k):
    a=dict(cloth='c_sul' if sultan else 'c_ahm',skin='m2',hair='slick',hc='#0c0a0b',leg='#3a3f52',seed=7,brow=1.75,sleeve='c_suls' if sultan else 'c_ahms',hands=('relax','relax'),kind='dress' if sultan else 'uniform',fat=1.08 if not sultan else 1.14,nose=1.12,eyeR=.051); a.update(k); p=Puppet(**a); ahface(p); grinrig(p)
    if sultan and tb: sultanturban(p); wide(p,'c_suls',1.2)
    elif tb: turban(p,'turb',.194,.115,.362,'#2f6a4c',4,.75)
    return p
def sultanturban(p,par=None):
    g=turban(p,'turb',.285,.36,.352,'#b3251f',9,.56,par); I=p.I; G=GOLD(.2); q=empty((0,-.268,.535),g); I(sph(.040,(0,-.012,0),G,q,(1,.45,1.35),14),.5); I(sph(.022,(0,-.034,0),mat('#c01c22',rough=.08,spec=1),q,(1,.6,1.3),12),.4); [sph(.010,(.045*math.sin(a),-.018,.058*math.cos(a)),JADE(),q,seg=8) for a in np_(0,2*pi,9)[:-1]]
    W=mat('#f4efe2',rough=.9); K=mat('#141216',rough=.9)
    for i,s in enumerate((-.10,0,.10)): I(tube([(s*.1,-.01,.05),(s*.6,-.02,.16),(s*1.3,-.0,.28),(s*2.0,.05,.37)],.021,W if i!=1 else K,q,smooth=True,taper=lambda u:.5+1.1*math.sin(min(1,u*1.05)*pi*.86)),.6)
    p.bigt=g; return g
def GNT(hood=True,court=False,**k):   # немой великан
    a=dict(cloth='c_gnt' if not court else 'c_pal',skin='m4',hair='bald',hc='#3a2d24',seed=9,brow=1.45,sleeve='c_gnts' if not court else 'c_pals',hands=('relax','relax'),kind='coat' if not court else 'dress',leg='#2c2521',h=1.34,fat=1.18,headw=1.06,nose=1.35,eyeR=.047,line=.0050); a.update(k); p=Puppet(**a); f=p.front; H=p.head; I=p.I
    [I(tube([(s*.004,f(.137)-.012,.140),(s*.040,f(.135,.04)-.012,.134),(s*.074,f(.11,.074)-.010,.098),(s*.084,f(.06,.08)-.004,.040)],.0135,p.HM,H,smooth=True,taper=lambda u:1.2-.55*u),.6) for s in(-1,1)]; w=.152*1.06
    if hood and not court:
        M=mat('#4a4139',tex='c_gnts',rough=.95,bump=.3); I(loft([(-.055,w+.030,.120,2.3,0,.055),(.05,w+.050,.128,2.4,0,.060),(.17,w+.054,.134,2.5,0,.062),(.28,w+.050,.142,2.5,0,.050),(.36,w+.042,.168,2.4,0,.018),(.43,w+.006,.150,2.2,0,.014),(.475,w-.06,.095,2,0,.030),(.485,.02,.02,2,0,.04)],M,H,seg=36),1); p.hoodm=M; I(loft([(-.10,.20,.150,2.2,0,.03),(-.06,.23,.165,2.2,0,.03),(.0,.205,.14,2.2,0,.045),(.03,.15,.10,2,0,.06)],M,p.neckb,seg=26),.9)
    if court: I(loft(srings([(.325,w+.012,.150),(.34,w+.022,.160),(.42,w+.0,.150),(.56,w-.03,.125),(.66,w-.06,.095),(.675,.02,.02)],4),mat('#a8261f',rough=.85),H,seg=30)); I(cyl(w+.024,.045,(0,0,.350),GOLD(),H,seg=30),.5).scale=(1,.95,1)
    p.look(0,0,.30); return p
def OLDW(**k):   # старуха
    a=dict(cloth='c_old',skin='m3',hair='bun',hc='#c9c2b4',hat='kerchief',woman=True,kind='dress',seed=12,old=True,sleeve='c_olds',brow=.8,nose=1.45,h=.90,hands=('relax','relax')); a.update(k); return Puppet(**a)
def SAIL(**k):   # моряк
    a=dict(cloth='c_sail',skin='m2',hair='short',hc='#5a3420',seed=14,beard='big',sleeve='c_sails',kind='uniform',leg='#2e3a55',fat=1.06,nose=1.15); a.update(k); p=Puppet(**a); I=p.I; R=mat(tex='turb_r',rough=.9); I(loft(srings([(.318,.168,.158),(.345,.174,.166),(.40,.160,.150),(.44,.10,.10),(.452,.02,.02)],3),R,p.head,seg=28)); I(sph(.030,(.150,.075,.335),R,p.head,seg=10),.7); [I(prism([(0,0),(.045,-.02),(.075,-.12),(.03,-.10)],.01,R,p.head,(.150,.09,.335),(0,0,.5+q)),.6) for q in(0,.6)]; torus(.026,.0045,(-.162,-.01,.140),GOLD(.2),p.head,(0,pi/2,0),16)
    I(loft(srings([(-.05,.03,.03),(-.03,.085,.055),(.03,.125,.06),(.075,.12,.03)],3),p.HM,p.head,(0,p.front(.04)+.045,.0),seg=18),.8); return p
def SCH(**k):   # книжник
    a=dict(cloth='c_sch',skin='m1',hair='slick',hc='#dcd6c8',seed=16,old=True,glasses=True,sleeve='c_schs',kind='dress',nose=1.2,brow=1.2); a.update(k); p=Puppet(**a); longbeard(p,.20); turban(p,'turb_b',.215,.20,.325,'#22304a',6); return p
GUESTS=[OLDW,SAIL,SCH]
def JAN(i=0,**k):   # янычар в белом бёрке
    a=dict(cloth='c_jan',skin=('m2','m1','m4')[i%3],hair='slick',hc=('#15100e','#3a2416','#22160f')[i%3],seed=40+i,beard=('big','mustache','big')[i%3],sleeve='c_jans',kind='coat',leg='#22355a',brow=(1.4,1.1,1.6)[i%3],hands=('relax','fist'),nose=(1.1,1.3,.95)[i%3],headw=(1,.94,1.05)[i%3]); a.update(k); p=Puppet(**a); H=p.head; I=p.I; W=mat(tex='turb',rough=.95)
    I(loft([(.318,.166,.156,2.4),(.36,.170,.162,2.4),(.50,.172,.150,2.6),(.66,.178,.110,2.8),(.70,.172,.080,2.6),(.715,.12,.04,2)],W,H,seg=30)); I(loft([(.69,.176,.080,2.6,0,.02),(.62,.180,.050,2.6,0,.115),(.40,.176,.038,2.6,0,.185),(.12,.150,.032,2.6,0,.215),(.0,.10,.02,2.4,0,.22)],W,H,seg=26)); I(loft([(.322,.176,.166,2.4),(.392,.178,.168,2.4)],GOLD(.3),H,seg=30,cap=False),.8); I(loft([(-.03,.022,.014),(.13,.026,.016),(.17,.012,.010)],BRASS(),H,(0,-.176,.40),seg=12),.6); p.look(0,0,.12); p.face(smile=(-.6,-.9,-.4)[i%3]); p.solve(); return p
def crossleg(p,z=.0):   # по-турецки
    p.sitz=-.53+z; p.body.location.z=p.sitz
    for (A,B,ft),s in zip(p.legs,(-1,1)): a=V((s*.10,.02,.16+z)); k=V((s*.36,-.20,.13+z)); f=V((-s*.02,-.34-.05*(s>0),.09+z)); aim(A,a,k); aim(B,k,f); B.scale=(1,1,min(1.15,(f-k).length/.335)); ft.location=(f.x,f.y-.02,z+.02); ft.rotation_euler=(0,0,-s*1.1)
def tuck(p,w=.082):
    Mb=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)
    for (A,B,ft),s in zip(p.legs,(-1,1)):
        an=V(ft.location)+V((0,.03,.07)); top=Mb@V((s*w,max(-.055,min(.055,an.y*.30)),.452)); A.hide_render=True; [setattr(c,'hide_render',True) for c in A.children]; aim(B,top,an); B.scale=(1,1,max(.35,(an-top).length/.335))
# ---------------------------------------------------------------- предметы
CUPW=6
def cup(i=0,parent=None,loc=(0,0,0),s=1,full=True,handle=True):
    g=empty(loc,parent); g.scale=(s,)*3; M=mat(tex='cup%d'%(i%CUPW),rough=.22,spec=.7); W=mat('#efe8d6',rough=.3); IK(loft(srings([(0,.022,.022),(.006,.024,.024),(.012,.021,.021),(.028,.032,.032),(.052,.0395,.0395),(.066,.042,.042)],3)+[(.066,.0385,.0385)],M,g,seg=30,uvr=(1,1),cap=False),.0032); loft([(.066,.0385,.0385),(.050,.036,.036),(.026,.029,.029),(.008,.012,.012)],W,g,seg=26,cap=False); cyl(.022,.004,(0,0,.010),W if full else mat('#4a2a16',rough=.9),g)
    if full: c=disc(.0372,(0,0,.056),mat('#2a1409',rough=.12,spec=.9),g,28); c.rotation_euler=(-pi/2,0,0); torus(.0355,.0022,(0,0,.0565),mat('#a8683a',rough=.5),g)
    if handle: IK(tube([(.036,0,.052),(.060,0,.052),(.066,0,.036),(.056,0,.020),(.031,0,.020)],.0052,M,g,smooth=True),.0026)
    return g
def cezve(parent=None,loc=(0,0,0),s=1,L=.26,foam=True):
    g=empty(loc,parent); g.scale=(s,)*3; C=COPPER(.24); IK(loft(srings([(0,.055,.055),(.012,.064,.064),(.05,.060,.060),(.088,.042,.042),(.105,.046,.046),(.115,.054,.054)],3),C,g,seg=28),.004); IK(tube([(.040,0,.098),(.10,0,.112),(.04+L,0,.150)],.0085,mat('#4a2a18',tex='wood_desk',rough=.6),g),.0035)
    if foam: f=IK(sph(.046,(0,0,.108),mat('#8a5228',rough=.6),g,(1,1,.42),18),.003); return g,f
    return g,None
def olamp(parent=None,loc=(0,0,0),power=30,s=1,col='#ffb050'):   # османский фонарь: стекло + медная клетка
    g=empty(loc,parent); g.scale=(s,)*3; P=emat('#ffb648',2.6).copy(); K=BRASS(.35); o=IK(cyl(.070,.17,(0,0,0),P,g,seg=20,bev=.02),.004); [IK(tube([(.076*math.cos(a),.076*math.sin(a),-.09),(.076*math.cos(a),.076*math.sin(a),.09)],.0055,K,g),.002) for a in np_(0,2*pi,7)[:-1]]; [IK(cyl(.085,.018,(0,0,z),K,g,seg=20),.003) for z in(-.095,.095)]; IK(loft(srings([(.10,.080,.080),(.14,.050,.050),(.18,.022,.022),(.20,.012,.012)],3),K,g,seg=18),.003); torus(.028,.0045,(0,0,.228),K,g,(pi/2,0,0),16); L=light('POINT',(0,0,0),power,col,.08,parent=g); o.visible_shadow=False; return g,P,L
def cushion(loc,c='#8a2a24',r=.34,s=1): IK(loft(srings([(0,r*.86,r*.86),(.05,r,r),(.10,r*.92,r*.92),(.125,r*.5,r*.5)],3),mat(c,tex='turb',rough=.95,tint=c),None,loc,seg=26),.008)
def sofra(loc=(0,0,0),r=.56,h=.30): W=mat(tex='wood_desk',rough=.6); g=empty(loc); IK(cyl(r,.045,(0,0,h),W,g,seg=40,bev=.012),.008); torus(r-.03,.008,(0,0,h+.024),BRASS(),g,n=40); d_=disc(r-.035,(0,0,h+.0232),mat(tex='wood_desk',rough=.42,spec=.5,bump=.1),g,44); d_.rotation_euler=(-pi/2,0,0); IK(cyl(.20,h-.02,(0,0,h/2-.01),mat(tex='wood_dark',rough=.7),g,seg=8),.008); return g
def sack(loc,s=1,open_=True,seed=0):
    M=mat(tex='straw',rough=1,tint='#c8a878'); g=empty(loc); g.scale=(s,)*3; g.rotation_euler=(0,0,seed); IK(loft(srings([(0,.18,.16),(.10,.24,.21),(.30,.22,.20),(.44,.17,.16),(.50,.20,.19)],3),M,g,seg=22),.007)
    if open_: IK(sph(.175,(0,0,.475),mat('#3a2012',tex='ash',rough=.8,tint='#a86a40'),g,(1,.95,.38),16),.004)
def chain_lamp(x,y,z,power=60,h=.5): g,P,L=olamp(None,(x,y,z),power,1.0); tube([(x,y,z+.25),(x,y,z+h+.4)],.006,BRASS(.4)); return g,P,L
def cellar(back=2.2,side=2.4,h=2.35,lamps=((-.9,.7),(1.0,1.2)),power=46,front=False,fl=True):
    sky('#1a0f0a',.30); W=mat(tex='limeb',rough=.95,bump=.25); box((side*2+.4,.3,h),(0,back+.15,h/2),W,0,uv=.42); [box((.3,9,h),(s*(side+.15),back-4.5,h/2),W,0,uv=.42) for s in(-1,1)]
    if fl: floor(side*2+1,10,mat(tex='stoneq',rough=.8,bump=.3),(0,back-4.5,0),.5)
    WD=mat(tex='wood_dark',rough=.85); box((side*2+.4,9,.06),(0,back-4.5,h+.17),mat(tex='wood_dark',rough=.95),0,uv=.6); [IK(box((side*2+.3,.16,.18),(0,back-.6-1.05*i,h+.02),WD,.02,uv=.8),.012) for i in range(5)]
    return [chain_lamp(x,y,h-.62,power) for x,y in lamps]
def kilim(w=2.6,d=2.0,loc=(0,0,.008),rot=0): o=obj('kl',mesh([(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]),mat(tex='kilim',rough=.95,bump=.15),None,loc,(0,0,rot)); return o
def shelf(x,y,z,w=1.0): W=mat(tex='wood_desk',rough=.7); IK(box((w,.20,.035),(x,y,z),W,.006,uv=.9),.006); C=('#b4623a','#c08a3e','#7a8a6a','#b4623a','#8a5a3a'); [IK(loft(srings([(0,.045,.045),(.05,.065,.065),(.11,.050,.050),(.15,.030,.030),(.17,.038,.038)],3),METAL(C[i%5],.3) if i%2 else mat(C[i%5],rough=.35,spec=.6),None,(x-w/2+.12+i*(w-.24)/max(1,int(w/.22)-1),y,z+.018),seg=18),.005) for i in range(int(w/.22))]
def brazierM(loc,power=60,pot=True):
    g=empty(loc); K=BRASS(.35); IK(loft(srings([(0,.10,.10),(.03,.06,.06),(.14,.05,.05),(.18,.16,.16),(.26,.21,.21),(.28,.22,.22)],3),K,g,seg=24),.007); [sph(.035,(.13*math.cos(a)*q,.13*math.sin(a)*q,.275),mat('#2a1a16',rough=1,emit=1.6,ecol='#ff4a12'),g,seg=8) for a,q in((0,.5),(1.2,1),(2.4,.9),(3.7,1),(5,.95),(.6,1.1),(4.3,.4))]; L=light('POINT',(0,-.05,.40),power,'#ff6a2a',.10,parent=g); cz=cezve(g,(0,0,.29),1.0) if pot else (None,None)
    def u(t): L.data.energy=power*(1+.12*nz(t*5,loc[0])+.06*nz(t*13,2))
    return u,cz
# ---------------------------------------------------------------- город
def ohouse(k,w=5.0,d=5.2,h=6.0,e=2.4,ov=.75):
    g=empty(); M=mat(tex='oh%d'%k,rough=.9,emit=e,ecol='#000',etex='oh%d_e'%k,bump=.05); C=mat(tex='ohc%d'%k,rough=.9,emit=e,ecol='#000',etex='ohc%d_e'%k,bump=.05); R=mat(tex='rooft',rough=.85,bump=.3); W=mat(tex='wood_dark',rough=.85); IK(box((w,d,h),(0,0,h/2),M,0,parent=g,fit=True),.03)
    IK(box((w*.56,ov*2,h*.56),(0,-d/2,h*.68),C,0,parent=g,fit=True),.025); [IK(prism([(0,0),(0,-.62),(-ov,0)],.12,W,g,(x,-d/2-.0,h*.40),(0,0,-pi/2*-1)),.014) for x in(-w*.22,w*.22)]
    IK(frust([(0,w/2+.55,d/2+.85),(.06,w/2+.6,d/2+.9),(1.25,w*.22,.12)],R,g,(0,0,h),uv=.55),.03); IK(box((.5,.5,1.3),(w*.26,.5,h+.9),mat(tex='brickq',rough=1,tint='#c08a70'),.0,parent=g,uv=.8),.02); return group(g)
def mosque(s=1,e=1.6,mins=2):
    g=empty(); M=mat(tex='mosq',rough=.9,emit=e,ecol='#000',etex='mosq_e'); L=mat(tex='lead',rough=.55,spec=.5); SD=mat(tex='sand',rough=.9); G=GOLD(.3); IK(box((18,18,8),(0,0,4),M,0,parent=g,fit=True),.08); IK(box((13,13,3.4),(0,0,9.4),SD,0,parent=g,uv=.12),.07); D_=lambda r,l,sc=(1,1,.86): IK(sph(r,l,L,g,sc,26,half=False),.07)
    IK(cyl(6.2,1.6,(0,0,11.6),SD,g,seg=30),.06); D_(6.0,(0,0,12.2)); [D_(3.6,(x*7.2,y*7.2,8.0),(1,1,.95)) for x,y in((1,0),(-1,0),(0,1),(0,-1))]; [D_(1.8,(x*7.6,y*7.6,8.2)) for x in(-1,1) for y in(-1,1)]; IK(cyl(.12,2.0,(0,0,18.2),G,g),.03); sph(.35,(0,0,17.8),G,g)
    for x,y in((-1,-1),(1,-1),(-1,1),(1,1))[:mins]:
        X,Y=x*11.2,y*10.6; IK(cyl(.95,20,(X,Y,10),SD,g,r2=.80,seg=12),.06); [IK(cyl(1.5,.5,(X,Y,z),SD,g,r2=1.6,seg=14),.05) for z in(13.6,19.8)]; IK(cyl(.70,3.4,(X,Y,21.6),SD,g,seg=12),.05); IK(cyl(.95,5.2,(X,Y,25.8),mat('#5a6a78',rough=.5),g,r2=.04,seg=14),.05); sph(.22,(X,Y,28.6),G,g)
    c=group(g); return c
def water(name='sea',base=(.012,.045,.075),rough=.10,sc=.55,str_=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new; b.inputs['Base Color'].default_value=(*base,1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.9
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.name='MV'; mp.inputs['Scale'].default_value=(1,2.2,1); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sc; no.inputs['Detail'].default_value=3; bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=str_; bp.inputs['Distance'].default_value=.35; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],no.inputs['Vector']); L(no.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def gull(s=1,c='#f2efe6'):
    g=empty(); g.scale=(s,)*3; M=mat(c,rough=.9,emit=.12,ecol=c); IK(loft([(-.30,.02,.02),(-.1,.09,.08),(.12,.08,.08),(.26,.03,.03)],M,g,(0,0,0),(pi/2,0,0),seg=12),.012); W=[]
    for sd in(-1,1): a=empty((sd*.06,0,.03),g); IK(prism([(0,-.10),(sd*.42,-.06),(sd*.42,.08),(0,.12)],.02,M,a,(0,0,0),(-pi/2,0,0)),.010); b=empty((sd*.42,0,0),a); IK(prism([(0,-.06),(sd*.50,.08),(sd*.40,.12),(0,.08)],.02,mat('#8a929a',rough=.9),b,(0,0,0),(-pi/2,0,0)),.010); W.append((a,b,sd))
    def u(t,f=2.2,ph=0): w=math.sin(t*f*2*pi+ph); [(setattr(a,'rotation_euler',(0,-sd*(.10+.42*w),0)),setattr(b,'rotation_euler',(0,sd*(.28-.42*math.cos(t*f*2*pi+ph)),0))) for a,b,sd in W]
    return g,u
def boat(sail=True,c='#5a3a24'):
    g=empty(); W=mat(c,tex='wood_desk',rough=.8,tint='#a87850'); IK(loft([(-3.2,.05,.4,2,0,.35),(-2.4,.55,.45,2.2,0,.12),(0,.85,.50,2.4),(2.4,.6,.5,2.2,0,.15),(3.3,.05,.5,2,0,.5)],W,g,(0,0,.35),(pi/2,0,0),seg=20),.03)
    if sail: IK(cyl(.07,5.2,(0,-.3,2.9),W,g),.02); IK(prism([(0,0),(0,4.4),(-.2,4.6),(-3.0,.5)],.05,mat('#e8dcc0',tex='turb',rough=.95),g,(0,-.3,.9),(0,0,pi/2)),.03)
    return group(g)
def ridge(L=40,W=3.0,rise=1.5,cap=.45,loc=(0,0,0),yaw=0,uv=.55,wall=6):   # двускатная крыша, конёк вдоль Y
    M=mat(tex='rooft',rough=.85,bump=.4); g=empty(loc,None,(0,0,yaw)); sl=math.hypot(W-cap,rise)
    for s in(-1,1):
        a=[(s*cap,-L/2,0),(s*cap,L/2,0),(s*W,L/2,-rise),(s*W,-L/2,-rise)]; o=obj('rd',mesh(a,[(0,1,2,3) if s<0 else (3,2,1,0)],[[(-L/2*uv,0),(L/2*uv,0),(L/2*uv,-sl*uv),(-L/2*uv,-sl*uv)] if s<0 else [(-L/2*uv,-sl*uv),(L/2*uv,-sl*uv),(L/2*uv,0),(-L/2*uv,0)]]),M,g,smooth=False); IK(o,.02)
    IK(box((cap*2+.06,L,.10),(0,0,-.05),mat(tex='sand',rough=.9),.02,parent=g,uv=.5),.014); wall and box((W*2-.5,L-.3,wall),(0,0,-rise-wall/2),mat(tex='sand',rough=.95,tint='#a89a8a'),0,parent=g,uv=.25); return g
def domefield(seed=3,xs=(-4,4),ys=(-3,9),sx=5.2,sy=5.2,z=0,skip=lambda x,y:False):   # купола Большого базара + крыши
    L=mat(tex='lead',rough=.5,spec=.5); SD=mat(tex='sand',rough=.95); G1=empty(); IK(box((5.1,5.1,3),(0,0,-1.5),SD,0,parent=G1,uv=.3),.03); IK(cyl(1.75,.5,(0,0,.2),SD,G1,seg=16),.03); IK(sph(1.65,(0,0,.4),L,G1,(1,1,.82),22),.035); IK(cyl(.05,.5,(0,0,1.95),GOLD(.3),G1),.012); g1=group(G1)
    G2=empty(); R=mat(tex='rooft',rough=.85,bump=.3); IK(box((5.0,5.0,3),(0,0,-1.5),SD,0,parent=G2,uv=.3),.03); IK(frust([(0,2.75,2.75),(1.35,.5,.12)],R,G2,(0,0,.0),uv=.55),.03); IK(box((.5,.5,1.3),(1.1,.6,1.0),mat(tex='brickq',rough=1,tint='#c08a70'),0,parent=G2,uv=.8),.02); box((.5,.03,.6),(-1.0,-2.54,-.9),emat('#ffb050',2.2),0,parent=G2); g2=group(G2); r=random.Random(seed); O=[]
    for j in range(*ys):
        for i in range(*xs):
            x,y=i*sx+(sx/2 if j%2 else 0),j*sy
            if skip(x,y): continue
            O.append(ginst(g1 if r.random()<.62 else g2,(x,y,z+r.uniform(-.7,.5)),(0,0,r.choice([0,pi/2]))))
    return O
def nightcity(z=-2,moonp=(14,90,34),mos=((-34,95,0,1.0),(40,120,0,1.15)),k=.55):
    nightsky(k,'#33497e','#070b1c'); moon(moonp,5.2); MQ=mosque(); [ginst(MQ,(x,y,z+zz),(0,0,.15),s) for x,y,zz,s in mos]; return MQ
def alley(y0=-3,n=5,half=2.1,seed=0,lp=170,lampn=True,wet=True,e=2.4):   # узкая улица: дома с эркерами с двух сторон, по Y
    C=[ohouse(k,e=e) for k in range(4)]; r=random.Random(seed); ground(40,90,(0,20,0),wet,'cobble',.42); Hs=[]
    for i in range(n):
        for s in(-1,1): Hs.append(ginst(C[(i*2+(s>0)+seed)%4],(s*(half+2.6),y0+i*5.3+(1.2 if s>0 else 0),0),(0,0,s*pi/2*-1),1.0+r.uniform(-.06,.08)))
        if lampn and i%2==seed%2: x=(half-.12)*(1 if (i//2)%2 else -1); g,P,L=olamp(None,(x,y0+i*5.3+2.7,2.75),lp,1.5); IK(tube([(x+(.5 if x>0 else -.5),y0+i*5.3+2.7,3.05),(x,y0+i*5.3+2.7,3.12)],.03,mat('#1c1b20',rough=.5)),.008)
    return C,Hs

def mace(parent=None,loc=(0,0,0),s=1,L=1.05):   # булава-гюрз: рукоять вверх от головы, центр — навершие
    g=empty(loc,parent); g.scale=(s,)*3; G=GOLD(.22); W=mat('#3a2016',tex='wood_dark',rough=.5); IK(cyl(.024,L,(0,0,L/2+.08),W,g,seg=16),.005); [IK(cyl(.031,.05,(0,0,z),G,g,seg=16),.004) for z in(.16,.55,L+.05)]; IK(sph(.045,(0,0,L+.10),G,g,seg=14),.004); IK(sph(.125,(0,0,0),G,g,(1,1,1.05),26),.007)
    for i in range(8): a=i*pi/4; IK(prism([(.09,-.13),(.165,-.06),(.180,0),(.165,.06),(.09,.13)],.022,G,g,(0,0,0),(0,0,a),bevel=.004),.004)
    IK(cyl(.05,.05,(0,0,.135),G,g,seg=16),.004); IK(sph(.03,(0,0,-.14),mat('#b81f26',rough=.1,spec=1),g,seg=12),.003); return g
def shards(i=0,s=1.35,n=7):   # черепки чашки: секторы стенки + дно; ставятся на место целой чашки
    M=mat(tex='cup%d'%i,rough=.22,spec=.7); O=[]; PR=[(.012,.021),(.028,.032),(.052,.0395),(.066,.042)]
    for k in range(n):
        a0,a1=2*pi*k/n,2*pi*(k+1)/n; vs=[];fs=[];us=[]; am=(a0+a1)/2; c=V((.030*math.sin(am),-.030*math.cos(am),.04))*s
        for j,(z,r) in enumerate(PR):
            for q in range(4): a=a0+(a1-a0)*q/3+(.10*(-1)**j*(q in(0,3))); v=V((r*math.sin(a),-r*math.cos(a),z))*s-c; vs.append(tuple(v)); 
        for j in range(3):
            for q in range(3): b=j*4+q; fs.append((b,b+1,b+5,b+4)); us.append([((k+qq/3)/n,(PR[jj][0])/.066) for qq,jj in((q,j),(q+1,j),(q+1,j+1),(q,j+1))])
        o=obj('sh',mesh(vs,fs,us),M); sm=o.modifiers.new('s','SOLIDIFY'); sm.thickness=.0045*s; ink(o,.0035); O.append((o,c,am))
    b=IK(cyl(.024*s,.014*s,(0,0,0),M),.0035); O.append((b,V((0,0,.006)),0)); h=IK(tube([(.0,0,.016*s),(.024*s,0,.016*s),(.030*s,0,0),(.020*s,0,-.016*s),(0,0,-.016*s)],.0052*s,M,smooth=True),.003); O.append((h,V((.05,0,.05)),pi/2)); return O
def flyshards(O,p0,t,yaw=0,v0=1.0,seed=1,fl=.006,frame=0):   # t — от удара
    r=random.Random(seed)
    for o,c,a in O:
        sp=v0*r.uniform(.55,1.25); up=r.uniform(1.2,2.6)*v0; an=a+r.uniform(-.4,.4); w=V((r.uniform(-14,14),r.uniform(-14,14),r.uniform(-8,8))); d=V((math.sin(an),-math.cos(an),0)); z0=p0[2]+c.z; T_=(up+math.sqrt(up*up+2*9.8*max(0,z0-fl)))/9.8; q=max(0,t); 
        if q<T_: p=V(p0)+c+d*sp*q; p.z=z0+up*q-4.9*q*q; ro=w*q
        else:   # один отскок и скольжение
            q2=q-T_; up2=up*.28; T2=2*up2/9.8; e=min(q2,T2); p=V(p0)+c+d*sp*(T_+.35*(1-math.exp(-q2*5))/2.2); p.z=fl+max(0,up2*e-4.9*e*e); ro=w*T_+w*.35*(1-math.exp(-q2*6))/6
        o.location=p; o.rotation_euler=ro; o.hide_render=t<0
def puddle(seed=1,c='#1c0c06'):
    r=random.Random(seed); n=60; P=[]; 
    for i in range(n): a=2*pi*i/n; k=1+.13*math.sin(a*3+seed)+.09*math.sin(a*5+2)+.05*math.sin(a*9)+(.30*max(0,math.sin(a*2+1))**3); P.append((k*math.cos(a),k*math.sin(a),0))
    return obj('pd',mesh(P,[tuple(range(n))]),mat(c,rough=.06,spec=1))
def drops(n=22,c='#2a1409',r=.010): return [sph(r*(.6+.8*((i*7)%5)/4),(0,0,-2),mat(c,rough=.1,spec=1),seg=8) for i in range(n)]
def flydrops(D,p0,t,v=1.0,seed=2,life=.8):
    r=random.Random(seed)
    for o in D:
        a=r.random()*2*pi; h=r.uniform(.3,1.1)*v; u_=r.uniform(1.0,3.0)*v; p=V(p0)+V((math.cos(a)*h*t,math.sin(a)*h*t,u_*t-4.9*t*t)); o.location=p if 0<t<life and p.z>0 else (0,0,-2)
def pupshadow(cols='#060408'):   # превратить куклу в чёрный силуэт
    K=mat(cols,rough=1,spec=0)
    def f(root):
        for o in grp_(root):
            if o.type in('MESH','CURVE'):
                for j in range(len(o.data.materials)): o.data.materials[j]=K
    return f
def grp_(o): return [o]+[q for c in o.children for q in grp_(c)]
def nailwall(ks=(0,1,2,3,4),dx=.27,z=1.55,y=2.14,x0=0,s=1.75):   # доска с гвоздями, чашки висят за ручку
    W=mat(tex='wood_desk',rough=.7); w=dx*5+.20; IK(box((w,.05,.17),(x0,y,z+.02),W,.012,uv=.9),.008); O=[]
    for i in range(5):
        x=x0+(i-2)*dx; n=IK(tube([(x,y+.02,z+.02),(x,y-.085,z+.035),(x,y-.095,z+.055)],.0085,mat('#2a2624',rough=.35,metal=.7)),.003); g=empty((x,y-.075,z+.040)); g.rotation_euler=(0,0,.85)
        if i in ks: h=empty((0,0,0),g); c=cup(i,h,(.036*s,0,-.060*s),s,False); c.rotation_euler=(0,-pi/2,0); O.append((i,g,h))
        else: O.append((i,None,None))
    return O
def seat(p,x,y,yaw): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,yaw); crossleg(p); return p
def sip(p,i=1,q=0,c=None):   # рука с чашкой: q 0 — у стола, 1 — у рта
    v=mix(V((.16*(1 if i else -1),-.40,.90)),V((.05*(1 if i else -1),-.26,1.33)),q)
    if i: p.R=V(v)
    else: p.L=V(v)

def smoke(P,k=.05):   # дым вместо пара: тёмный
    for p in P: p.m.node_tree.nodes['EM'].inputs[1].default_value=k

def wh(p,i,w):   # поставить кисть в мировую точку (после live), потом p.solve()
    h=p.root.scale.x; v=Matrix.Rotation(-p.root.rotation_euler.z,3,'Z')@(V(w)-V(p.root.location))/h; b=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None).inverted()@v
    if i: p.R=b
    else: p.L=b
def hatchlid(w=1.1,d=1.1):   # люк: шарнир в начале координат (задний край), доски вдоль Y к -Y, кольцо спереди
    g=empty(); W=mat(tex='wood_desk',rough=.8,tint='#b89878'); [IK(box((w/5-.012,d,.09),((i-2)*w/5,-d/2,.045),W,.008,parent=g,uv=.9),.008) for i in range(5)]; K=mat('#26242a',rough=.45,metal=.7); [IK(box((w*.96,.09,.02),(0,y,.10),K,.004,parent=g),.005) for y in(-.22,-d+.20)]; r=empty((0,-d+.30,.115),g); IK(torus(.085,.016,(0,-.075,0),K,r),.005); return g,r
def bighand(sl='c_gnts',cuff='#3a312a',curl=(.20,.62),spread=1,skin='skin_m4'):   # огромная рука: пальцы -Z, тыл -Y
    g=empty(); S=mat('#b98a66',tex=skin,rough=.6,bump=.25); I=lambda o,k=1: ink(o,.0045*k); I(loft([(.16,.058,.046,2.4),(.02,.062,.048,2.4),(-.04,.086,.046,2.6),(-.12,.108,.046,2.8),(-.170,.104,.040,2.8),(-.192,.080,.028,2.4)],S,g,seg=26)); IK(loft([(1.3,.17,.17),(.30,.125,.12),(.09,.110,.105),(.08,.095,.09),(.30,.05,.05)],mat(tex=sl,rough=.9),g,seg=28,cap=False),.006); IK(loft([(.165,.122,.116),(.155,.126,.120),(.085,.122,.116),(.08,.115,.108)],mat(cuff,rough=.7),g,seg=28,cap=False),.005)
    for n,(x,x1,L,r) in enumerate(((-.080,-.118,.155,.0265),(-.028,-.036,.188,.0290),(.028,.040,.182,.0280),(.078,.112,.140,.0245))):
        x1=x+(x1-x)*spread; c0,c1=curl; a=V((x,0,-.160)); d1=V(((x1-x)*.5,math.sin(c0)*L*.42,-math.cos(c0)*L*.42)); d2=V(((x1-x)*.3,math.sin(c0+c1)*L*.32,-math.cos(c0+c1)*L*.32)); d3=V(((x1-x)*.2,math.sin(c0+c1*1.8)*L*.26,-math.cos(c0+c1*1.8)*L*.26)); P=[a,a+d1,a+d1+d2,a+d1+d2+d3]; I(tube([tuple(p) for p in P],r,S,g,smooth=True,taper=lambda u:1.08-.16*u)); [tube([(p[0]-r*.5,p[1]-r*.98,p[2]+.005*q),(p[0]+r*.5,p[1]-r*.98,p[2]+.005*q)],.0015,mat('#5a3a28'),g,res=1) for p in P[1:3] for q in(-1.2,1.2)]
        e=d3.normalized(); up=V((0,-math.cos(c0+c1*1.8),-math.sin(c0+c1*1.8))); I(tube([tuple(P[3]-e*.018+up*r*.62),tuple(P[3]+e*.004+up*r*.70)],r*.52,mat('#d8b89a',rough=.4),g),.4)
    I(tube([(.086,-.004,-.045),(.134,-.002,-.095),(.150,.020,-.142),(.146,.046,-.182)],.030,S,g,smooth=True,taper=lambda u:1.1-.2*u)); return g
SEAT=dict(me=(-.84,.16,1.05),ah=(.84,.16,-1.05),old=(-.70,1.20,.50),sail=(0,1.50,.0),sch=(.72,1.20,-.50))
MK=dict(me=lambda:ME(hands=('hold','relax')),ah=lambda:AHM(hands=('hold','relax')),old=lambda:OLDW(hands=('hold','relax')),sail=lambda:SAIL(hands=('hold','relax')),sch=lambda:SCH(hands=('hold','relax')))
CI=dict(me=0,ah=1,old=2,sail=3,sch=4)
def party(who=('me','ah','old','sail','sch'),cy=.62,cups=True,cols=None):   # гости вокруг столика; чашка у каждого
    kilim(3.0,2.8,(0,.65,.008)); g=sofra((0,cy,0),.56,.30); P={}; C={}
    for i,k in enumerate(SEAT): x,y,a=SEAT[k]; cushion((x,y,.0),('#8a2a24','#2f6a4c','#5d3350','#35507e','#7a6a3a')[i],.36)
    for k in who: p=MK[k](); seat(p,*SEAT[k]); P[k]=p
    if cups:
        for k in who: x,y,a=SEAT[k]; d=V((x,y-cy,0)).normalized(); C[k]=cup(CI[k],None,(d.x*.36,cy+d.y*.36,.325),1.35)
    b,cz=brazierM((1.85,1.55,0),40); return P,C,b
def handsrest(p,L=(-.17,-.40,.87),R=(.17,-.40,.87)): p.L=V(L); p.R=V(R); p.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]

def legs(p,w=.095,hip=.75):   # ноги идут за наклонённым телом (без прокола полы)
    Mb=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)
    for (A,B,ft),s in zip(p.legs,(-1,1)):
        a=Mb@V((s*w,.0,hip)); f=V(ft.location)+V((0,.03,.07)); d=f-a; L=min(d.length,.705); d=d.normalized()*L; b=math.sqrt(max(0,.36**2-(L/2)**2)); k=a+d*.5+V((0,-1,0))*b; aim(A,a,k); aim(B,k,a+d)

def grinrig(p):   # зубастая улыбка под усами: p.grin(0..1)
    f=p.front; H=p.head; N=13; W=.078; z0=p.mz
    D=sheet_(p,mat('#120606',rough=.6),N); T=sheet_(p,mat('#efe6cf',rough=.35,spec=.5),N); L=[tube([(0,0,0)]*3,.0014,mat('#3a2016'),H,res=1) for _ in range(6)]; mv=[tuple(v.co) for v in p.mst.data.vertices]
    def shape(u,v,s,g):   # u -1..1, v 0 верх..1 низ
        x=W*u*(.62+.38*s)*(1+g*.10); top=z0+.024*u*u*s-.006+g*.006; bot=z0+.024*u*u*s-.006-.036*s*(1-abs(u)**2.4)-g*.006; z=top+(bot-top)*v; return x,z
    def grin(s):
        for o in(D,T): o.hide_render=s<.05
        for l in L: l.hide_render=s<.05
        p.mouth.hide_render=s>.05 or p.mouth.hide_render
        for o,g,dy in((D,1,.012),(T,0,.015)):
            for j in range(5):
                for i in range(N): x,z=shape(i/(N-1)*2-1,j/4,s,g); o.data.vertices[j*N+i].co=(x,f(max(.02,z),x)-dy,z)
            o.data.update()
        for q,l in enumerate(L):
            u=(q-2.5)*.30; P=[]
            for v in(0,.5,1): x,z=shape(u,v,s,0); P.append((x,f(max(.02,z),x)-dy-.0012,z))
            setpts(l,P)
        for v,c in zip(p.mst.data.vertices,mv): a=min(1,abs(c[0])/.07); v.co=(c[0]*(1+.06*s*a),c[1]-.004*s,c[2]+s*(.030*a**1.6+.004))
        p.mst.data.update()
    p.grin=grin; grin(0)
def sheet_(p,m,N):
    vs=[(0,0,0)]*(5*N); fs=[(j*N+i,(j+1)*N+i,(j+1)*N+i+1,j*N+i+1) for j in range(4) for i in range(N-1)]; return obj('grin',mesh(vs,fs),m,p.head)
def headdark(p,c='#2b1912'):   # лицо в тени: кожа головы тёмная, блестят глаза
    M_=mat(c,rough=.8)
    for o in [o for o in bpy.data.objects if o.parent==p.head and o.data and getattr(o.data,'materials',None)]:
        for j,x in enumerate(o.data.materials):
            if x==p.S: o.data.materials[j]=M_

def moon(loc,r=1.6,yaw=0):   # рисованная луна: диск + ореол, лицом к -Y (yaw=pi/2 — к +X)
    g=empty(loc); g.rotation_euler=(0,0,yaw); a=plane(r*2,r*2,(0,0,0),emat('#ffffff',2.1,1,tex='moon',alphatex=True),parent=g); b=plane(r*7,r*7,(0,.5,0),emat('#8fb0ff',.5,.35,tex='glow',alphatex=True),parent=g)
    for o in(a,b): o.visible_shadow=False
    return g
def mirrortex():   # стены без швов
    for M_ in bpy.data.materials:
        if M_.use_nodes:
            for n in M_.node_tree.nodes:
                if n.type=='TEX_IMAGE' and n.image and any(k in n.image.name+n.image.filepath for k in('lime','sand')): n.extension='MIRROR'
