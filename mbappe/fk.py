# Футбол-кит: сборная-пародия (генерал Мбаппе, Гризманн, Льорис, Чуамени, тренер), раздевалка, дверь с коридором, стадион, ворота, доска со стрелками, пост видеоповтора
from ik import *
SK.update({f'k{i}':f'skin_k{i}' for i in range(1,7)})
GO='#e2b23e'
def setm(o,m): o.data.materials[0]=m
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def chest(x,z=1.05,rx=.212,ry=.137): return -ry*(1-min(.985,abs(x/rx))**2.8)**(1/2.8)
def buzz(p,c='#17100d',side='#241710',w=.152):   # ёжик с «фейдом»
    H=p.head; M=mat(c,tex='curl',tint='#4a3a34',rough=1,bump=.5) if 0 else mat(c,rough=.95); p.I(loft([(.14,w*.90,.05,2.4,0,.090),(.19,w+.003,.078,2.6,0,.066),(.255,w+.0035,.092,2.7,0,.052)],mat(side,rough=1),H,seg=32),.35)
    return p.I(loft([(.250,w+.005,.092,2.7,0,.052),(.30,w+.007,.110,2.7,0,.040),(.338,w+.007,.139,2.7,0,.0085),(.385,w*.925,.130,2.5,0,.006),(.416,w*.66,.095,2.2,0,.006),(.425,w*.25,.04,2,0,.006)],M,H,seg=34),.8)
def mbface(p):   # брови тонкие, губы, скулы
    lips(p,'#7a4034',1.12)
def jawbeard(p,k=1.0,must=True):
    f=p.front; H=p.head; I=p.I; B=p.HM; w=.152
    I(loft(srings([(-.050*k,.030,.026),(-.030*k,.092,.052),(.008,.132,.070),(.040,.142,.062),(.066,.140,.034)],4),B,H,(0,-.075,.0)),.8)
    for s in(-1,1): I(loft([(-.02,.012,.050,2.3),(.05,.017,.060,2.4),(.14,.016,.040,2.4),(.235,.010,.022,2.2)],B,H,(s*(w-.004),-.046,.03),seg=14),.7)
    if must: I(prism([(-.066,-.030),(-.052,.004),(-.022,.013),(0,.008),(.022,.013),(.052,.004),(.066,-.030),(.050,-.022),(.022,-.006),(0,-.009),(-.022,-.006),(-.050,-.022)],.022,B,H,(0,f(.135)-.004,.134),bevel=.004),.7)
def curlmop(p,c='#120c0a',n=58,seed=4):
    R=random.Random(seed); M=mat(c,rough=.9); H=p.head; w=.152; p.I(loft([(.15,w*.88,.06,2.4,0,.086),(.20,w+.004,.085,2.6,0,.062),(.27,w+.006,.100,2.7,0,.046),(.33,w+.006,.134,2.6,0,.012),(.39,w*.88,.124,2.4,0,.008),(.415,w*.4,.06,2,0,.008)],M,H,seg=30),.6)
    for i in range(n):
        a=2*pi*i*.618; q=(i+.5)/n; z=.300+.125*(1-q**1.5); r=(.045+.115*q); y=-r*math.cos(a)*.98; 
        if y<-.10 and z<.33: z+=.03
        p.I(sph(R.uniform(.026,.038),(r*1.06*math.sin(a),y+.004,z),M,H,seg=9),.45)
def gloves(p,c='#f2f4f2',cuff='#2f8fc8',s=1.30):
    W=mat(c,tex='k_glove',rough=.8)
    for i in(0,1):
        U,F,hd=p.arm[i]; hd.scale=(s,)*3
        for o in grp(hd):
            if o.type=='MESH' and o.data.materials and o.data.materials[0]==p.S: setm(o,W)
        p.I(loft([(-.200,.050,.050),(-.202,.058,.058),(-.246,.062,.062),(-.250,.045,.045)],mat(cuff,rough=.8),F,seg=20),.7)
def PL(n='10',skin='k1',hc='#17110e',sl='k_nv',sock='k_nvsock',boot='#e0b23a',longs=False,short=None,num=None,**k):   # игрок в форме
    a=dict(cloth='k_'+n,skin=skin,hair='none',hc=hc,kind='uniform',hands=('relax','relax'),eyeR=.049,seed=len(n)*3+int(n[:1]) if n[:1].isdigit() else 5); a.update(k); p=Puppet(**a); I=p.I
    SL=mat(tex=sl,rough=.9,bump=.2); SO=mat(tex=sock,rough=.9); BO=mat(boot,rough=.35); SHO=mat(tex=short or sl,rough=.9); p.shorts=[]
    for i in(0,1):
        U,F,hd=p.arm[i]
        if longs: setm(U,SL); setm(F,SL)
        else: setm(U,p.S); setm(F,p.S); I(loft([(.038,.03,.03),(.018,.063,.063),(-.05,.071,.069),(-.165,.075,.073),(-.168,.058,.058)],SL,U,seg=20),.8)
        A,B,ft=p.legs[i]; setm(A,p.S); setm(B,SO); setm(ft,BO); p.shorts.append(I(loft([(.035,.05,.05),(.012,.088,.088,2.3),(-.10,.094,.094,2.3),(-.225,.100,.100,2.3),(-.23,.07,.07)],SHO,A,seg=20),.9))
    return p
def GRZ(**k):   # ты: светлые волосы назад, усики
    a=dict(n='7',skin='k3',hair='slick',hc='#dcc07a',boot='#c8322c',brow=.85,seed=1); a.update(k); p=PL(**a); f=p.front; M=mat('#b08a4c',rough=.8)
    p.I(tube([(-.040,f(.128,.04)-.004,.124),(-.018,f(.134,.018)-.007,.134),(0,f(.132)-.007,.131),(.018,f(.134,.018)-.007,.134),(.040,f(.128,.04)-.004,.124)],.0062,M,p.head,smooth=True,taper=lambda u:.45+.75*math.sin(u*pi)),.4)
    for s in(-1,1): p.I(loft([(.16,.010,.040,2.2),(.21,.013,.055,2.3),(.29,.012,.060,2.3),(.32,.006,.04,2)],mat('#8d6b3a',rough=.9),p.head,(s*.150,.018,0),seg=12),.4)
    lips(p,'#b8705c',.92); return p
def LLO(gl=True,**k):   # Льорис: жёлтая форма, борода, перчатки, повязка
    a=dict(n='1',skin='k4',hair='short',hc='#1f1512',sl='k_ye',sock='k_yesock',boot='#e8e6de',brow=1.2,longs=True,seed=2,hands=('open','open')); a.update(k); p=PL(**a); jawbeard(p)
    if gl: gloves(p)
    p.I(loft([(-.085,.050,.050),(-.087,.0605,.0605),(-.150,.0585,.0585),(-.152,.048,.048)],mat('#38a8e0',rough=.7),p.arm[1][0],seg=20),.6); return p
def TCH(**k): a=dict(n='8',skin='k2',boot='#d8d8d0',brow=1.05,seed=4,nose=1.15); a.update(k); p=PL(**a); curlmop(p); lips(p,'#5e3028',1.15); return p
def P4(**k): a=dict(n='4',skin='k5',hc='#1a1210',boot='#3a9ad0',seed=6,nose=1.05); a.update(k); p=PL(**a); buzz(p,'#1a1210','#4a3222'); lips(p,'#8a5040',1.0); return p
def P14(**k): a=dict(n='14',skin='k6',hair='short',hc='#5a3a22',boot='#3cb06a',seed=8); a.update(k); return PL(**a)
def M10(**k): a=dict(n='10',skin='k1',boot='#e0b23a',brow=.9,seed=3,nose=1.16); a.update(k); p=PL(**a); buzz(p); mbface(p); return p
def ARG(gk=False,**k):
    a=dict(n='gk' if gk else 'ar',skin='k6',hair='short',hc='#33231a',sl='k_grn' if gk else 'k_arsl',sock='k_grn' if gk else 'k_arsl',short='k_grn' if gk else None,longs=gk,boot='#e07a20',seed=9); a.update(k); p=PL(**a); gk and gloves(p,cuff='#f2f2ea'); return p
def COA(**k): a=dict(cloth='c_mbc',skin='k6',hair='grey',hc='tex',kind='coat',leg='#2c3040',glasses=True,old=True,seed=7,hands=('hold','relax'),brow=1.1); a.update(k); return Puppet(**a)
def gencap(p,w=.152):   # фуражка с золотым мячом
    g=p.hat=empty((0,.0,-.012),p.head); I=p.I; C=mat('#4d5a34',rough=.95); G=GOLD(.28)
    I(loft([(.318,w+.013,.152,2.4),(.322,w+.019,.158,2.4),(.374,w+.021,.160,2.4)],mat('#a81e28',rough=.85),g,seg=34)); I(loft([(.370,w+.022,.161,2.4),(.376,w+.026,.166,2.4),(.385,w+.026,.166,2.4)],G,g,seg=34),.5)
    I(loft(srings([(.383,w+.024,.164),(.410,w+.066,.214),(.440,w+.092,.246),(.462,w+.076,.232),(.478,w+.018,.172),(.486,.05,.05)],3),C,g,(0,-.016,0),seg=36))
    I(prism([(-.128,.0),(-.095,-.062),(-.04,-.086),(.04,-.086),(.095,-.062),(.128,0)],.012,mat('#0c0a0c',rough=.12,spec=.8),g,(0,-.150,.330),(-1.02,0,0),bevel=.003)); I(tube([(-.150,-.060,.338),(-.10,-.146,.342),(0,-.176,.340),(.10,-.146,.342),(.150,-.060,.338)],.0085,G,g,smooth=True),.5)
    b=empty((0,-.232,.432),g,(-.28,0,0)); I(torus(.046,.0095,(0,0,0),G,b,(pi/2,0,0)),.5); I(sph(.038,(0,0,0),mat(tex='mb_ball',rough=.3),b,(1,.55,1),18),.5); [I(sph(.013,(.074*math.sin(a),.012,-.074*math.cos(a)),G,b,(.7,.5,1.4),8,rot=(0,a+.9*(1 if a>0 else -1),0)),.35) for a in(-1.9,-1.35,-.8,-.35,.35,.8,1.35,1.9)]
    return g
def epaul(p,G):
    I=p.I
    for s in(-1,1):
        g=empty((s*.196,.0,1.196),p.body,(0,s*.20,0)); I(loft([(0,.078,.074,2.6),(.012,.082,.078,2.6),(.020,.076,.072,2.6)],G,g,seg=24),.7); I(torus(.066,.0085,(0,0,.020),GOLD(.4),g),.4); I(loft([(.018,.026,.026),(.026,.024,.024),(.028,.01,.01)],mat('#a81e28',rough=.7),g,seg=14),.4)
        for a in np_(-1.95,1.95,17):
            x,y=s*.080*math.cos(a),.076*math.sin(a); I(tube([(x,y,.008),(x*1.10,y*1.10,-.022),(x*1.10,y*1.10,-.066)],.0075,G,g,res=2),.32)
def GEN(cap=True,**k):   # генерал: мундир, эполеты, аксельбанты, ордена
    a=dict(cloth='c_mg',sleeve='c_mgs',skin='k1',hair='none',hc='#17110e',kind='coat',leg='#3b4526',brow=1.0,seed=3,nose=1.16,hands=('relax','relax')); a.update(k); p=Puppet(**a); I=p.I; G=GOLD(.30); buzz(p); mbface(p); epaul(p,G)
    for j,(sg,x1,z1) in enumerate(((.085,-.022,1.090),(.115,-.030,1.075),(.150,-.045,1.055))): I(tube([(-.175,chest(-.175)*.9,1.185),(-.150,chest(-.15)-.012,1.185-sg*.8),(-.095,chest(-.095)-.016,1.12-sg*.75),(x1,chest(x1)-.012,z1)],.0072,G,p.body,smooth=True),.4)
    for i,(x,z) in enumerate(((.088,.948),(.122,.940),(.156,.948),(.105,.888),(.142,.886))):
        y=chest(x)-.010; I(box((.022,.006,.036),(x,y,z+.030),mat(('#b3222c','#2a4aa0','#e8e2d0','#3a8a4a','#7a2f8a')[i],rough=.8),.002,parent=p.body,rot=(0,0,x*2.4)),.3)
        if i in(1,3): I(sph(.019,(x,y-.004,z-.004),mat(tex='mb_ball',rough=.3),p.body,(1,.6,1),14),.35); I(torus(.020,.0038,(x,y-.002,z-.004),G,p.body,(pi/2,0,x*2.4)),.2)
        else: I(prism([(.022*(1 if q%2==0 else .5)*math.sin(q*pi/5),.022*(1 if q%2==0 else .5)*math.cos(q*pi/5)) for q in range(10)],.008,G,p.body,(x,y-.004,z-.004),(0,0,x*2.4)),.35)
    for s in(-1,1): I(prism([(0,0),(s*.075,.028),(s*.088,-.024),(s*.03,-.058)],.012,mat('#efeadd',rough=.8),p.body,(s*.005,-.080,1.262),(-.35,0,0)),.6)
    for A,B,ft in p.legs: setm(B,mat('#17120f',rough=.25)); setm(ft,mat('#17120f',rough=.2))   # сапоги
    if cap: gencap(p)
    return p
# ---------- реквизит ----------
def orange(par=None,loc=(0,0,0),r=.052,leaf=True):
    g=empty(loc,par); IK(sph(r,(0,0,0),mat(tex='mb_orange',rough=.45,spec=.5,bump=.25),g,seg=26),r*.085); L=mat('#3f9a3c',rough=.6)
    if leaf: IK(tube([(0,0,r*.95),(0,0,r*1.25)],r*.09,mat('#4a5a2a'),g),r*.05); IK(prism([(0,0),(r*.35,r*.28),(r*.95,r*.18),(r*1.25,-.10*r),(r*.7,-.22*r)],r*.07,L,g,(0,0,r*1.12),(.3,-.25,.5),bevel=r*.02),r*.06)
    return g
def peel(loc,yaw=0,s=1,par=None): g=empty(loc,par,(0,0,yaw)); g.scale=(s,)*3; [IK(tube([(0,0,.004),(.035*math.cos(a),.035*math.sin(a),.010),(.066*math.cos(a+.2),.066*math.sin(a+.2),.026)],.013,mat(tex='mb_orange',rough=.6),g,smooth=True,taper=lambda u:1.1-.7*u),.003) for a in np_(0,2*pi,6)[:-1]]; return g
def bottle(par=None,loc=(0,0,0),s=1,c='#3aa0c8',cap=True):
    g=empty(loc,par); g.scale=(s,)*3; IK(loft(srings([(0,.030,.030),(.01,.036,.036),(.07,.034,.034),(.09,.030,.030),(.11,.035,.035),(.160,.034,.034),(.185,.018,.018),(.200,.015,.015)],3),mat(c,rough=.12,spec=.8,alpha=.9),g,seg=20),.004); cap and IK(cyl(.017,.026,(0,0,.212),mat('#f4f4ee',rough=.5),g,seg=14),.003); IK(loft([(.095,.0365,.0365),(.135,.0365,.0365)],mat('#f2f2ea',rough=.7),g,seg=20,cap=False),.001); return g
def coffee(loc,s=1,par=None): g=empty(loc,par); g.scale=(s,)*3; IK(loft([(0,.030,.030),(.004,.032,.032),(.100,.042,.042)],mat('#b3222c',rough=.6),g,seg=20),.004); IK(loft([(.098,.045,.045),(.110,.045,.045),(.116,.036,.036)],mat('#f2efe6',rough=.5),g,seg=20),.003); IK(loft([(.036,.0375,.0375),(.070,.0405,.0405)],mat('#e8e2d0',rough=.8),g,seg=20,cap=False),.001); return g
def ball(par=None,loc=(0,0,0),r=.115): o=IK(sph(r,loc,mat(tex='mb_ball',rough=.35),par,seg=30),r*.07); return o
def clipb(par=None,loc=(0,0,0)): g=empty(loc,par); IK(box((.22,.012,.30),(0,0,0),mat('#6b4028',rough=.7),.004,parent=g),.004); box((.19,.004,.25),(0,-.009,-.012),mat('#efe9da',rough=.9),0,parent=g); IK(box((.07,.018,.03),(0,-.012,.142),mat('#b8bcc4',rough=.3,metal=.8),.004,parent=g),.003); [box((.13,.002,.004),(0,-.012,.08-.03*i),mat('#4a5a8a'),0,parent=g) for i in range(6)]; return g
def redcard(par=None,loc=(0,0,0),s=1): g=empty(loc,par); g.scale=(s,)*3; IK(box((.085,.006,.125),(0,0,0),mat('#e0141c',rough=.45,emit=.9,ecol='#ff1a18'),.008,parent=g),.005); return g
def bagb(loc=(0,0,0),yaw=0,open_=1):   # спортивная сумка
    g=empty(loc,None,(0,0,yaw)); N=mat('#1c2a52',tex='mb_wall',tint='#8a9ad0',rough=.9); IK(loft(srings([(0,.27,.13),(.02,.31,.16),(.16,.32,.17),(.26,.30,.15),(.29,.27,.12)],3),N,g,seg=34,cap=False),.007); disc(.1,(0,0,-1),N,g); IK(loft([(.268,.285,.135),(.285,.262,.112),(.24,.25,.10)],mat('#0c1024',rough=1),g,seg=34,cap=False),.001); 
    for c,z in(('#2a4aa0',.150),('#f0ece2',.125),('#c8242c',.100)): IK(loft([(z,.3235,.1735),(z+.024,.3240,.1740)],mat(c,rough=.8),g,seg=34,cap=False),.001)
    [IK(tube([(x,s*.15,.20),(x*.8,s*.19,.36),(-x*.8,s*.19,.36),(-x,s*.15,.20)],.013,mat('#e8e2d0',rough=.8),g,smooth=True),.004) for s in(-1,1) for x in(.13,)]; return g
# ---------- раздевалка ----------
LED='#8fd0ff'
def lockers(n=5,w=1.0,y=1.7,shirts=('sh_8','sh_7','sh_1','sh_4','sh_14'),plates=('np_8','np_7','np_1','np_4','np_14'),x0=0,k=1,h=2.75):
    WD=mat(tex='mb_wood',rough=.55,spec=.4); NVY=mat(tex='mb_wall',rough=.85); LE=emat(LED,3.2*k); LW=emat('#ffe6c0',3.0*k); L=n*w; xs=[x0+(i-(n-1)/2)*w for i in range(n)]
    box((L+6,.10,h+.6),(x0,y+.62,h/2+.2),NVY,0,uv=.6); IK(box((L+6,.62,.62),(x0,y+.32,h-.20),NVY,.02,uv=.6),.008); box((L+6,.01,.05),(x0,y-.004,h-.47),LW,0)
    for z,c in((h-.10,'#2a4aa0'),(h-.17,'#f0ece2'),(h-.24,'#c8242c')): box((L+6,.012,.07),(x0,y+.004,z),mat(c,rough=.8),0)
    for i in range(n+1):
        x=xs[0]-w/2+i*w; IK(box((.13,.60,h-.45),(x,y+.32,(h-.45)/2),WD,.012,uv=1),.008)
        for s in(-1,1): box((.016,.012,h-.98),(x+s*.040,y+.012,(h-.45)/2+.26),LE,0)
    for i,x in enumerate(xs):
        IK(box((w-.13,.52,.04),(x,y+.34,2.02),WD,.008,uv=1),.005); plane(.44,.130,(x,y+.06,2.105),mat(tex=plates[i%len(plates)],rough=.6,emit=.35,etex=plates[i%len(plates)])); tube([(x-w/2+.06,y+.30,1.88),(x+w/2-.06,y+.30,1.88)],.012,mat('#c8ccd4',rough=.25,metal=.9))
        s=shirts[i%len(shirts)]
        if s: tube([(x-.20,y+.30,1.70),(x-.05,y+.30,1.77),(x,y+.30,1.79),(x+.05,y+.30,1.77),(x+.20,y+.30,1.70)],.011,mat('#c89a5a',rough=.6)); tube([(x,y+.30,1.79),(x,y+.30,1.86),(x+.02,y+.30,1.89)],.006,mat('#c8ccd4',metal=.9,rough=.3)); plane(.78,.78,(x,y+.27,1.36),mat(tex=s,rough=.9,alphatex=True))
    B=mat(tex='mb_bench',rough=.5,spec=.4); IK(box((L+6,.56,.07),(x0,y-.10,.44),B,.02,uv=.8),.009); IK(box((L+6,.44,.38),(x0,y-.02,.20),NVY,.01,uv=.6),.006); box((L+6,.01,.02),(x0,y-.245,.385),emat(LED,1.6*k),0)
    return xs
def rfloor(w=14,d=14,y=0): F=mat(tex='mb_floor',rough=.22,spec=.6); floor(w,d,F,(0,y,0),.5); [floor(w,.07,mat(c,rough=.4),(0,y_,.004+.001*i),1) for i,(c,y_) in enumerate((('#2a4aa0',.62),('#f0ece2',.53),('#c8242c',.44)))]
def rceil(y0=-5,y1=2,z=2.95,w=9,n=4,k=5): box((w,y1-y0,.1),(0,(y0+y1)/2,z+.08),mat('#10142a',rough=.9),0); [box((w*.8,.16,.03),(0,y0+(y1-y0)*(i+.5)/n,z),emat('#fff2dc',k),0) for i in range(n)]
def rlight(k=1,y=1.4,key=(-1.6,-2.6,2.7),x=0): return [light('AREA',(x+key[0],key[1],key[2]),150*k,'#fff0dc',1.2,(x,y-.3,.9)),light('AREA',(x+2.2,-1.6,2.2),50*k,'#6f9cff',1.2,(x,y,.9)),light('AREA',(x,y+.05,2.15),16*k,'#9fd4ff',1.2,(x,y-.6,.3))]
SH_=.475
def bench(p,x,y=1.50,h=SH_,yaw=0): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,yaw); p.sit(h); [setattr(l[1],'scale',(1,1,1.36)) for l in p.legs]; onknees(p); return p
def onknees(p): p.L=V((-.13,-.35,.812)); p.R=V((.13,-.35,.812)); p.eh=[V((-1,.2,-.2)),V((1,.2,-.2))]
def legsit(p,i,dx=0,dz=0,heel=0):   # колено сидящего: сдвиг вбок, вверх, пятка
    s=(-1,1)[i]; A,B,ft=p.legs[i]; a=V((s*.1,0,SH_+.08)); k=V((s*.12+dx,-.36,SH_+.06+dz)); f=V((s*.12+dx*.25,-.36,.07+heel)); aim(A,a,k); aim(B,k,f); ft.location=(f.x,f.y-.03,heel); ft.rotation_euler=(heel*3.2,0,0)
def rise(p,q,yf=1.14):   # встаёт со скамьи: 0 сидит .. 1 стоит, ступни на месте
    hz,hy=mix(SH_+.08,.76,q),.36*(1-q); p.root.location.y=yf; p.body.location.y=hy; p.sitz=mix(SH_-.66,0,q); lb=mix(.465,.36,q); la=.36
    for i,s in enumerate((-1,1)):
        A,B,ft=p.legs[i]; a=V((s*.1,hy,hz)); f=V((s*.12,0,.07)); d=f-a; L=min(d.length,la+lb-.002); x=(la*la-lb*lb+L*L)/(2*L); h=math.sqrt(max(0,la*la-x*x)); n=d.normalized(); fw=V((0,-1,0)); fw=(fw-n*fw.dot(n)).normalized(); k=a+n*x+fw*h; aim(A,a,k); aim(B,k,f); B.scale=(1,1,mix(1.36,1.05,q)); ft.location=(f.x,f.y-.03,0); ft.rotation_euler=(0,0,0)
def cheeks(p):   # надутые щёки: u(0..1)
    C=[p.I(sph(.052,(s*.080,p.front(.12,.08)+.020,.120),p.S,p.head,(1,1,1),16),.7) for s in(-1,1)]
    def u(k): [(setattr(o,'scale',(max(.01,k)*1.05,max(.01,k),max(.01,k)*.95)),setattr(o,'hide_render',k<.05)) for o in C]
    u(0); return u
def crate(loc,yaw=0,n=9,seed=2):   # ящик апельсинов на перерыв
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='mb_bench',rough=.8); [IK(box((.46,.02,.055),(0,s*.15,z),W,.004,parent=g,uv=2),.004) for s in(-1,1) for z in(.05,.12,.19)]; [IK(box((.02,.30,.055),(s*.23,0,z),W,.004,parent=g,uv=2),.004) for s in(-1,1) for z in(.05,.12,.19)]; box((.44,.28,.02),(0,0,.02),W,0,parent=g); R=random.Random(seed); [orange(g,(-.16+.105*(i%4)+R.uniform(-.01,.01),-.09+.09*(i//4),.16+.05*(i%2)),.052,i%3==0) for i in range(n+3)]; return g
def sweat(p,n=2):   # капли пота на лице
    D=[sph(.0105,(0,0,0),mat('#bfe6ff',rough=.05,spec=1,emit=.25,ecol='#bfe6ff'),p.head,(1,.8,1.5),10) for _ in range(n)]
    def u(t,on=1):
        for i,o in enumerate(D): q=((t*.55+i*.47)%1); x=(-.118,.112,-.09)[i%3]; z=.31-.22*q**1.6; o.location=(x,p.front(z,x)-.007,z); o.hide_render=on<.5
    return u
def cam_(c,p,q,roll=0,t=0,a=.006,lens=None,focus=None): h=lambda s,a:V((a*nz(t*.9,s),a*nz(t*.8,s+1),a*nz(t*.85,s+2))); c.look(V(p)+h(0,a),V(q)+h(5,a*.6),roll,lens,focus)
def key(t,K):   # плавный ход по точкам [(время, вектор)]
    if t<=K[0][0]: return V(K[0][1])
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b: return V(p).lerp(V(q),ss(t,a,b))
    return V(K[-1][1])
def march(p,ph,amp=.24,arms=True):   # шаг без отрыва голени от ступни
    def foot(q): q%=1; return (-amp+2*amp*(q/.55),0) if q<.55 else (amp-2*amp*ss((q-.55)/.45),.10*math.sin((q-.55)/.45*pi))
    l=foot(ph); r=foot(ph+.5); bob=.016*math.cos(ph*4*pi); p.stand(ly=l[0],lz=l[1],ry=r[0],rz=r[1],hip=.715+bob); p.body.location.z=bob-.040
    if arms: p.L=V((-.27,l[0]*.9-.04,.74)); p.R=V((.27,r[0]*.9-.04,.74))
    return bob-.040
def orient(o,d,roll=0): o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((0,0,-1)).rotation_difference(V(d).normalized())@Quaternion((0,0,1),roll)
def doorset(y=2.2,w=1.9,h=2.45,L=7,k=1,bk=True,corr=True):   # стена с двойной дверью, за ней коридор; op(k) открывает створки в коридор
    N=mat(tex='mb_wall',rough=.85); DM=mat(tex='mb_door',rough=.6); W=12
    for s in(-1,1): box(((W-w)/2,.24,4),(s*(w/2+(W-w)/4),y,2),N,0,uv=.5)
    box((w,.24,4-h),(0,y,h+(4-h)/2),N,0,uv=.5); FR=emat('#ff3a2c',1.6*k); [IK(box((.07,.30,h),(s*(w/2+.03),y,h/2),mat('#c8ccd4',rough=.3,metal=.8),.01),.006) for s in(-1,1)]; IK(box((w+.2,.30,.08),(0,y,h+.04),mat('#c8ccd4',rough=.3,metal=.8),.01),.006)
    H=[]
    for s in(-1,1):
        g=empty((s*w/2,y+.02,0)); IK(box((w/2-.012,.07,h-.03),(-s*w/4,0,h/2),DM,.01,parent=g,uv=.8),.007)
        for q,(z,c) in enumerate(((1.42,'#c8242c'),(1.34,'#f0ece2'),(1.26,'#2a4aa0'))): box((w/2-.014,.076,.08),(-s*w/4,0,z),mat(c,rough=.6),0,parent=g)
        IK(tube([(-s*(w/2-.12),-.04,1.02),(-s*(w/2-.12),-.10,1.02),(-s*(w/2-.12),-.10,1.62),(-s*(w/2-.12),-.04,1.62)],.018,mat('#c8ccd4',rough=.25,metal=.9),g),.005); IK(box((w/2-.30,.08,.22),(-s*w/4,0,.20),mat('#8a90a4',rough=.35,metal=.7),.006,parent=g),.004); H.append(g)
    if corr:
        FL=mat(tex='mb_floor',rough=.16,spec=.7); floor(w+1.6,L,FL,(0,y+L/2,.002),.5); [box((.1,L,3.2),(s*(w/2+.75),y+.12+L/2,1.6),N,0,uv=.5) for s in(-1,1)]; box((w+1.6,L,.1),(0,y+.12+L/2,3.0),mat('#10142a',rough=.9),0); box((w+1.6,.1,3.2),(0,y+L,1.6),N,0,uv=.5); [box((w+1.2,.20,.03),(0,y+.6+i*(L-.8)/7,2.93),emat('#fff2dc',5.5*k),0) for i in range(8)]; [box((.012,L-.4,.05),(s*(w/2+.69),y+L/2,1.9),emat(LED,3*k),0) for s in(-1,1)]; [box((w+1.4,.012,.09),(0,y+L-.06,z),emat(c,1.4),0) for z,c in((2.2,'#4a78e0'),(2.1,'#f0ece2'),(2.0,'#e0303a'))]; CL=[light('AREA',(0,y+1.2+2.2*i,2.85),90*k,'#fff0dc',1.0,(0,y+1.2+2.2*i,0)) for i in range(3)]
    def op(q): H[0].rotation_euler=(0,0,1.75*q); H[1].rotation_euler=(0,0,-1.75*q)
    op(0); return op
def beacon(loc,k=40):   # красная мигалка
    g=empty(loc); IK(cyl(.075,.05,(0,0,0),mat('#3a3a44',rough=.5),g),.005); M=emat('#ff2418',4).copy(); IK(loft([(.02,.06,.06),(.07,.058,.058),(.11,.035,.035),(.12,.01,.01)],M,g,seg=18),.004); l=light('POINT',(loc[0],loc[1]-.16,loc[2]+.06),k,'#ff2418',.06); hal=plane(.9,.9,(loc[0],loc[1]-.12,loc[2]+.06),emat('#ff3020',.9,.5,tex='glow',alphatex=True).copy())
    def u(t,on=1): q=on*(.12+.88*max(0,math.sin(t*9))**1.5); l.data.energy=k*q; M.node_tree.nodes['EM'].inputs[1].default_value=.3+6*q; hal.scale=(.001+q,)*3
    return u
# ---------- стадион ----------
def grass(w=170,d=130,loc=(0,0,0),yaw=0): return floor(w,d,mat(tex='mb_grass',rough=.95),loc,1/11)
def lines(z=.006,X=52.5,Y=34):
    W=mat('#f4f6ee',rough=.9,emit=.25,ecol='#ffffff'); q=.13; ln=lambda x0,y0,x1,y1: floor(abs(x1-x0)+q,abs(y1-y0)+q,W,((x0+x1)/2,(y0+y1)/2,z),1)
    ln(-X,-Y,X,-Y); ln(-X,Y,X,Y); ln(-X,-Y,-X,Y); ln(X,-Y,X,Y); ln(0,-Y,0,Y)
    for s in(-1,1): ln(s*X,-20.16,s*(X-16.5),-20.16); ln(s*X,20.16,s*(X-16.5),20.16); ln(s*(X-16.5),-20.16,s*(X-16.5),20.16); ln(s*X,-9.16,s*(X-5.5),-9.16); ln(s*X,9.16,s*(X-5.5),9.16); ln(s*(X-5.5),-9.16,s*(X-5.5),9.16); disc(.16,(s*(X-11),0,z+.002),W).rotation_euler=(-pi/2,0,0); a=math.acos(5.5/9.15); tube([(s*(X-11-9.15*math.cos(b)),9.15*math.sin(b),z) for b in np_(-a,a,20)],.065,W).scale=(1,1,.05)
    torus(9.15,.065,(0,0,z),W,n=60).scale=(1,1,.05)
def bowl(bands,n=4.2,N=176):   # чаша: bands=(a0,b0,z0,a1,b1,z1,материал,период u м,период v)
    for a0,b0,z0,a1,b1,z1,m,pu,pv in bands:
        P=lambda a,b,i:(a*math.copysign(abs(math.cos(2*pi*i/N))**(2/n),math.cos(2*pi*i/N)),b*math.copysign(abs(math.sin(2*pi*i/N))**(2/n),math.sin(2*pi*i/N))); vs=[];fs=[];us=[];l=[0]
        for i in range(N+1): x,y=P(a0,b0,i); X,Y=P(a1,b1,i); vs+=[(x,y,z0),(X,Y,z1)]; i and l.append(l[-1]+math.hypot(x-vs[-4][0],y-vs[-4][1]))
        h=math.hypot(math.hypot(a1-a0,b1-b0)*.7,z1-z0)/pv; [(fs.append((2*i,2*i+2,2*i+3,2*i+1)),us.append(((l[i]/pu,0),(l[i+1]/pu,0),(l[i+1]/pu,h),(l[i]/pu,h)))) for i in range(N)]; obj('bw',mesh(vs,fs,us),m)
def stadium(k=1,near=True,o=0,ce=.62,led=1.5,cp=13):
    sky_grad('#1a2350','#05070f',.9*k,0,.5); C=mat(tex='mb_crowd',rough=1,emit=ce*k,etex='mb_crowd'); F=mat(tex='mb_led',rough=.7,emit=led*k,etex='mb_led'); D_=mat('#14121e',rough=1); RL=emat('#f4f8ff',9*k); RD=mat('#23263a',rough=.9)
    if near: grass()
    lines(); bowl([(57+o,39+o,0,57+o,39+o,1.0,F,8,1),(58+o,40+o,1.2,73+o,55+o,10,C,cp,cp),(73+o,55+o,10,73+o,55+o,11.6,F,13,1.6),(73+o,55+o,11.6,74+o,56+o,13.4,D_,8,8),(74+o,56+o,13.4,89+o,71+o,24,C,cp,cp),(89+o,71+o,24,89+o,71+o,25.6,F,13,1.6),(89+o,71+o,25.6,90+o,72+o,27.5,D_,8,8),(90+o,72+o,27.5,106+o,88+o,42,C,cp,cp),(106+o,88+o,42,106+o,88+o,47,D_,8,8),(106+o,88+o,47,74+o,56+o,43,RD,8,8),(74+o,56+o,43,74+o,56+o,44.6,RL,8,8),(74+o,56+o,44.6,106+o,88+o,50,D_,8,8)])
def flood(k=1,rot=(.62,.35,0),c='#f2f6ff'): return light('SUN',(0,0,40),2.4*k,c,.25,rot)
def flashes(n=70,seed=1,xr=(-60,60),y=58,z=(3,38)):   # вспышки фотоаппаратов на дальней трибуне
    R=random.Random(seed); P=[(sph(.30,(0,0,-90),emat('#ffffff',14),seg=6),(R.uniform(*xr),0,R.uniform(*z)),R.random()*3,R.uniform(1.1,2.6)) for _ in range(n)]
    def u(t): [setattr(o,'location',(p[0],y+p[2]*.62,p[2]) if ((t+f)%d)<.05 else (0,0,-90)) for o,p,f,d in P]
    return u
def goal(loc=(0,0,0),yaw=0,w=7.32,h=2.44,d=2.2):   # ворота: проём к -Y; bulge(x,z,амплитуда)
    g=empty(loc,None,(0,0,yaw)); W=mat('#f6f6f0',rough=.35); [IK(cyl(.06,h,(s*w/2,0,h/2),W,g,seg=16),.018) for s in(-1,1)]; IK(cyl(.06,w+.12,(0,0,h),W,g,(0,pi/2,0),seg=16),.018); [tube([(s*w/2,0,h),(s*w/2,d*.45,h),(s*w/2,d,.0)],.025,W,g) for s in(-1,1)]; NM=mat(tex='mb_net',rough=.9,alphatex=True,emit=.15,etex='mb_net',scale=(1,1)); nx,nz_=36,14; b=plane(w,h*1.02,(0,d*.82,h/2),NM,parent=g,uv=1.7,n=1); me=b.data
    vs=[];fs=[];us=[]
    for j in range(nz_+1):
        for i in range(nx+1): vs.append(((i/nx-.5)*w,0,(j/nz_-.5)*h))
    f=lambda i,j:(i/nx*w*1.7,j/nz_*h*1.7)
    for j in range(nz_):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1)); us.append((f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)))
    b.data=mesh(vs,fs,us); b.data.materials.append(NM); base=[tuple(v.co) for v in b.data.vertices]
    [plane(d*.82,h,(s*w/2,d*.41,h/2),NM,(0,0,pi/2),g,uv=1.7) for s in(-1,1)]; r=plane(w,d*.82,(0,d*.41,h),NM,(-pi/2,0,0),g,uv=1.7)
    def bulge(x,z,A,wv=0,t=0):
        co=[]
        for X,Y,Z in base: q=math.hypot(X-x,(Z+h/2)-z); co+=[X,A*math.exp(-(q/.75)**2)+wv*math.sin(q*5-t*22)*math.exp(-q*.7),Z]
        b.data.vertices.foreach_set('co',co); b.data.update()
    return g,bulge
# ---------- доска ----------
BW,BH=2.4,1.8
def bpt(px,py,y=-.02): return V(((px/1536-.5)*BW,y,(.5-py/1152)*BH))
FORM={1:(118,576),2:(420,930),5:(330,690),4:(330,450),3:(420,220),8:(600,576),6:(720,380),7:(900,640),11:(1080,930),9:(1290,600),10:(1130,230)}
def board(loc=(0,0,1.45),mags=True):
    g=empty(loc); IK(box((BW+.14,.07,BH+.14),(0,.04,0),mat('#c8ccd4',rough=.35,metal=.7),.02,parent=g),.010); plane(BW,BH,(0,-.001,0),mat(tex='mb_board',rough=.55,spec=.4),parent=g); [IK(tube([(s*.7,.08,-BH/2),(s*.95,.35,-loc[2])],.025,mat('#8a90a4',rough=.4,metal=.7),g),.006) for s in(-1,1)]; MG={}
    if mags:
        for k,(x,y) in FORM.items(): e=empty(bpt(x,y,-.018),g); r=.088 if k!=10 else .112; IK(cyl(r,.026,(0,0,0),mat('#d9e021' if k==1 else '#d02a2a' if k==10 else '#2a46a0',rough=.4),e,(pi/2,0,0),seg=28),.006); plane(2*r,2*r,(0,-.0145,0),mat(tex=f'mg_{k}',rough=.5,alphatex=True),parent=e); MG[k]=e
    return g,MG
class Arrow:   # растущая стрелка по точкам
    def __init__(s,pts,par,c='#ffd23a',r=.0105,tip=.052):
        s.p=[V(q) for q in pts]; s.L=[0]
        for a,b in zip(s.p,s.p[1:]): s.L.append(s.L[-1]+(b-a).length)
        M=mat(c,rough=.5,emit=.5,ecol=c); s.o=tube([tuple(q) for q in s.p],r,M,par,res=2); s.o.data.bevel_factor_mapping_end='SPLINE'; s.h=IK(prism([(-tip*.62,0),(0,tip*1.25),(tip*.62,0),(0,tip*.22)],.014,M,par,bevel=.003),.003); s.k(0)
    def at(s,u):
        d=cl(u)*s.L[-1]
        for i in range(len(s.p)-1):
            if d<=s.L[i+1] or i==len(s.p)-2: q=(d-s.L[i])/max(1e-6,s.L[i+1]-s.L[i]); return s.p[i].lerp(s.p[i+1],q),(s.p[i+1]-s.p[i]).normalized()
    def k(s,u):
        s.o.data.bevel_factor_end=cl(u); s.o.hide_render=s.h.hide_render=u<=.01; q,d=s.at(u); s.h.location=q; s.h.rotation_euler=(0,math.atan2(d.x,d.z),0); return q
def curve(a,b,h=.0,n=22,y=None): a,b=V(a),V(b); d=b-a; q=V((-d.z,0,d.x)).normalized(); return [a+d*(i/n)+q*h*math.sin(i/n*pi) for i in range(n+1)]
# ---------- пост видеоповтора ----------
def vdesk(loc=(0,0,0),w=2.1,d=.80,h=.78):
    g=empty(loc); W=mat(tex='mb_bench',rough=.35,spec=.5,tint='#c89080'); IK(box((w,d,.07),(0,0,h),W,.02,parent=g,uv=.7),.009); IK(box((w-.16,d-.12,h-.04),(0,.02,(h-.04)/2),mat(tex='mb_wood',rough=.5),.02,parent=g,uv=.8),.009); G=GOLD(.3); [IK(box((w-.10,.03,.03),(0,-d/2+.045,z),G,.004,parent=g),.004) for z in(.12,h-.10)]; IK(torus(.18,.016,(0,-d/2+.03,.42),G,g,(pi/2,0,0)),.005); IK(sph(.155,(0,-d/2+.05,.42),mat(tex='mb_ball',rough=.3),g,(1,.35,1),26),.007); return g
def monitor(loc,yaw=0,w=1.02,h=.60,tex='mb_rew',k=1.25,par=None,rx=0):
    g=empty(loc,par,(rx,0,yaw)); IK(box((w+.07,.05,h+.07),(0,.03,0),mat('#15161f',rough=.4),.018,parent=g),.008); m=emat('#ffffff',k,tex=tex).copy(); s=plane(w,h,(0,-.001,0),m,parent=g); IK(box((.10,.06,.20),(0,.06,-h/2-.10),mat('#23242f',rough=.4),.01,parent=g),.005); IK(box((.36,.22,.025),(0,.05,-h/2-.205),mat('#23242f',rough=.4),.01,parent=g),.005); return g,m
def tvset(m,path): m.node_tree.nodes['TEX'].image=bpy.data.images.load(path,check_existing=True)
