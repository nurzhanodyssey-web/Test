# Самарканд-кит: ты (оператор), Тамерлан (царь / третий старик / глина), старики, учёные, Гур-Эмир, порталы, зал, плита, скелет, кинокамера, чайхана, репродуктор
from mk import *
SH.clear()
# после каждого кадра руки всех кукол дорешиваются ещё раз — без отставания на кадр
_PU=[]; _pi=Puppet.__init__
def _init(p,*a,**k): _pi(p,*a,**k); _PU.append(p)
if not getattr(Puppet,'_w',0): Puppet.__init__=_init; Puppet._w=1
def shot(f):
    def g():
        _PU.clear(); u=f(); P=list(_PU)
        def w(t,k): u(t,k); [p.solve() for p in P]
        return w
    SH[f.__name__[2:]]=g; return f
SK.update(t1='skin_t1',t2='skin_t2')
def mixv(a,b,k): return V(a)*(1-k)+V(b)*k
BR='#7c4326'
def cloneI(p): return p.I
# ---------------------------------------------------------------- люди
def ME(cap=True,**k):   # ты — кинооператор
    a=dict(cloth='c_op',skin='m1',hair='short',hc='#2a1a12',leg='#5b4634',seed=1,brow=1.15,sleeve='c_ops',hands=('relax','relax'),kind='uniform',eyeR=.056); a.update(k); p=Puppet(**a); curls(p); w=.152; f=p.front
    if cap:   # кепка козырьком назад
        g=empty((0,0,0),p.head,(-.10,0,0)); C=mat('#8a6a44',tex='turb_g',rough=1,tint='#a07a50'); p.I(loft(srings([(.335,w+.012,.152),(.352,w+.034,.172),(.395,w+.052,.190),(.430,w+.012,.152),(.448,.08,.08),(.452,.02,.02)],3),C,g,seg=30),1); p.I(sph(.014,(0,0,.455),C,g,seg=8),.5); p.I(prism([(-.11,.0),(-.07,.05),(0,.064),(.07,.05),(.11,0)],.014,mat('#5a4026',rough=.9),g,(0,.150,.345),(-pi/2+.42,0,0),bevel=.004),.7); p.capg=g
    [p.I(tube([(s*.006,f(.135)-.006,.137),(s*.030,f(.135,.03)-.006,.131),(s*.050,f(.135,.05)-.004,.137)],.0052,p.HM,p.head,smooth=True,taper=lambda u:1.25-.8*u),.4) for s in(-1,1)]; return p
def tubet(p,w=.152,h=.115):
    p.I(loft([(.318,w+.012,.150,2.6),(.325,w+.018,.158,2.6),(.325+h*.8,w+.004,.146,2.8),(.325+h,w-.035,.108,2.6),(.325+h*1.03,.02,.02)],mat(tex='tubet',rough=.95),p.head,seg=32),.9); return p
def timface(p,clay=False):   # скулы, брови-крылья, длинные усы, клин бороды
    f=p.front; H=p.head; I=p.I; B=p.HM; p.ck=[]; p.wings=[]; p.bd=[]; G=mat('#c4b6a2',rough=.75)
    for s in(-1,1): p.ck.append(I(sph(.052,(s*.100,f(.190,.100)+.010,.188),p.S,H,(1.05,.62,.60),16,(0,s*.38,0)),.40))
    for i,s in enumerate((-1,1)):
        br=p.eyes[i][4]; br.data.bevel_depth=.0001; br.hide_render=True; y0=f(.322,.056); wk=.55 if clay else 1; q=[(s*.012-s*.056,f(.29,.012)-y0-.016,-.030),(s*.045-s*.056,f(.31,.045)-y0-.018,-.012),(s*.088-s*.056,f(.330,.088)-y0-.012,.022),(s*.126-s*.056,-.098-y0,.058*wk),(s*.152-s*.056,-.066-y0,.092*wk)]; o=I(tube(q,.0165,B,br,smooth=True,taper=lambda u:.62+.62*math.sin(min(1,u*1.25)*pi*.72)-.62*max(0,u-.72)*2.4),.6); p.wings.append(o)
    for s in(-1,1): p.bd.append(I(tube([(s*.006,f(.139)-.014,.142),(s*.044,f(.132,.044)-.016,.130),(s*.084,f(.095,.084)-.010,.078),(s*.098,-.108,-.005),(s*.092,-.118,-.095)],.0155,B,H,smooth=True,taper=lambda u:1.2-.95*u**1.5),.6))
    p.bmain=I(loft(srings([(-.30,.006,.006),(-.235,.030,.020),(-.13,.060,.034),(-.03,.094,.050),(.030,.112,.050),(.060,.106,.034)],4),B,H,(0,f(.035)+.018,0),(-.25,0,0),seg=20),.9); p.bd.append(p.bmain)
    for s in(-1,1): p.bd.append(I(tube([(s*.154,-.036,.225),(s*.152,-.058,.15),(s*.138,-.082,.08),(s*.092,-.110,.022)],.020,B,H,smooth=True),.7))
    if not clay: [p.bd.append(tube([(x,-.046,.020),(x*.9,-.043,-.06),(x*.6,-.032,-.14),(x*.3,-.020,-.235)],.0085,G,p.bmain,smooth=True,taper=lambda u:1.1-.85*u)) for x in(-.034,.026)]
    if not clay:   # янтарная радужка
        for e,pu,*_ in p.eyes: r=p.eyeR_; sph(r*.62,(0,-r*.70,0),mat('#c07a1c',rough=.3,emit=.10,ecol='#c07a1c'),pu,(1,.5,1),16)
def maim(p,i=0):   # правая кисть без двух пальцев
    hd=p.arm[i][2]; E=sorted([c for c in hd.children if c.type=='EMPTY' and c.location.z<-.08],key=lambda c:c.location.y)
    for a in E[-2:]: [setattr(q,'hide_render',True) for q in grp_(a)]; p.I(sph(.0125,(0,a.location.y,-.090),p.S,hd,(1,1,.9),10),.6)
def TIM(mode='old',**k):
    hat=k.pop('hat_',False); king=mode=='king'; cl_=mode=='clay'; a=dict(cloth='c_tim' if king else 'c_u3',skin='t1',hair='slick' if king else 'bald',hc=BR,leg='#241c18',seed=7,brow=1,sleeve='c_tims' if king else 'c_u3s',hands=('hold','relax'),kind='dress',fat=1.10,nose=1.28,eyeR=.049,headw=1.04,old=not king,detail=True); a.update(k); p=Puppet(**a); p.eyeR_=a['eyeR']; timface(p,cl_); maim(p)
    if king: helm(p); wide(p,'c_tims',1.2)
    if hat: turban(p,'turb_k',.214,.19,.318,'#20242e',6)
    if mode=='old': turban(p,'turb_k',.214,.19,.318,'#20242e',6); wide(p,'c_u3s',1.15)
    return p
def helm(p):
    H=p.head; I=p.I; S=METAL('#8f98a4',.28); G=GOLD(.22); w=.158; I(loft(srings([(.318,w+.012,.155),(.36,w+.018,.162),(.43,w+.002,.150),(.51,.118,.112),(.58,.066,.064),(.64,.026,.026),(.76,.010,.010),(.77,.003,.003)],4),S,H,seg=32),1); I(loft([(.316,w+.020,.164),(.322,w+.026,.170),(.362,w+.027,.171),(.368,w+.018,.163)],G,H,seg=34,cap=False),.7)
    [tube([(math.sin(a)*(w+.020)*u0,-math.cos(a)*.166*u0,z) for z,u0 in((.365,1),(.44,.93),(.52,.70),(.60,.32),(.645,.16))],.0055,G,H,smooth=True) for a in np_(0,2*pi,9)[:-1]]; I(sph(.030,(0,-.178,.352),mat('#c01c22',rough=.08,spec=1),H,(1,.55,1.2),14),.5); [sph(.013,(math.sin(a)*(w+.028),-math.cos(a)*.172,.343),JADE(),H,seg=8) for a in np_(.5,2*pi-.5,9)]
    I(tube([(0,.0,.755),(.02,.05,.80),(.03,.13,.78),(.03,.19,.68),(.02,.21,.56)],.030,mat('#a8261f',rough=.95),H,smooth=True,taper=lambda u:.35+1.1*math.sin(min(1,u*1.1)*pi*.86)),.6)
    I(loft([(.33,w+.022,.050,2.6,0,.118),(.18,w+.034,.050,2.6,0,.112),(.04,w+.040,.052,2.6,0,.106),(.03,w+.020,.03,2.6,0,.10)],mat(tex='mesh',rough=.5,tint='#8a929c'),H,seg=26),.8)
def saber(parent=None,loc=(0,0,0),s=1):   # кривая сабля: рукоять в 0, клинок вниз
    g=empty(loc,parent); g.scale=(s,)*3; S=METAL('#c8d0d8',.16); G=GOLD(.25); P=[(-.018,0),(.018,0),(.022,-.25),(.045,-.50),(.095,-.74),(.170,-.95),(.105,-.86),(.045,-.68),(.004,-.48),(-.014,-.24)]; IK(prism(P,.010,S,g,bevel=.003),.0035); IK(box((.13,.03,.024),(0,0,.008),G,.006,parent=g),.003); IK(tube([(0,0,.01),(0,0,.09),(-.015,0,.15),(-.04,0,.17)],.016,mat('#2a1a14',rough=.6),g,smooth=True),.003); IK(sph(.020,(-.042,0,.172),G,g,seg=10),.003); return g
def cane(parent=None,L=1.0): g=empty((0,0,0),parent); W=mat(tex='wood_dark',rough=.6); IK(tube([(0,0,-L),(.01,0,-.5*L),(0,0,0),(.0,-.02,.05),(0,-.07,.08),(0,-.12,.05)],.016,W,g,smooth=True),.004); return g
def ELD1(**k):   # с книгой
    a=dict(cloth='c_u1',skin='m3',hair='bald',hc='#ece6d8',seed=12,old=True,kind='dress',nose=1.25,brow=1.5,sleeve='c_u1s',hands=('hold','relax'),headw=.95); a.update(k); p=Puppet(**a); longbeard(p,.28); turban(p,'turb',.205,.17,.318,'#2f6a4c',5); return p
def ELD2(**k):   # толстый, кивает
    a=dict(cloth='c_u2',skin='t2',hair='bald',hc='#d6cfc0',seed=14,old=True,fat=1.22,kind='dress',beard='big',nose=1.1,brow=1.35,sleeve='c_u2s',hands=('hold','relax'),headw=1.08); a.update(k); p=Puppet(**a); f=p.front
    p.I(loft(srings([(-.06,.03,.03),(-.03,.090,.060),(.03,.135,.065),(.08,.125,.03)],3),p.HM,p.head,(0,f(.04)+.045,.0),seg=18),.8); [p.I(tube([(s*.162,-.036,.235),(s*.160,-.056,.16),(s*.144,-.080,.085),(s*.10,-.108,.03)],.020,p.HM,p.head,smooth=True),.7) for s in(-1,1)]; tubet(p,.164); return p
def SCI(i=0,**k):
    a=[dict(cloth='c_sci',sleeve='c_scis',skin='light',hair='slick',hc='#5a4430',seed=21,glasses=True,nose=1.1,brow=1.1,leg='#5a4c38'),dict(cloth='c_sci2',sleeve='c_sci2s',skin='pale',hair='grey',hc='#b8b2a6',seed=22,beard='mustache',brow=1.2,leg='#33363e',fat=1.06),dict(cloth='c_sci3',sleeve='c_sci3s',skin='t2',hair='slick',hc='#17120f',seed=23,beard='mustache',brow=1.3,leg='#444a42')][i]; a.update(kind='uniform',hands=('relax','relax')); a.update(k); p=Puppet(**a)
    if i==0: f=p.front; p.I(loft(srings([(-.035,.02,.018),(-.01,.045,.030),(.035,.050,.026),(.055,.035,.02)],3),p.HM,p.head,(0,f(.04)+.020,.0),seg=14),.6)
    if i==2: tubet(p)
    return p
def WRK(i=0,**k):
    a=dict(cloth='c_wk',skin=('m2','t1')[i%2],hair='short',hc='#1c1410',seed=30+i,beard=('mustache',None)[i%2],brow=1.4,sleeve='c_wks',kind='uniform',leg='#3a342c',hands=('hold','hold'),fat=(1.08,.98)[i%2]); a.update(k); p=Puppet(**a); tubet(p); return p
def clayer(p,c='#c9a080'):   # всю фигуру в глину
    C=mat('#b0805e',tex='bone',rough=.92,bump=.35,tint=c); K=mat('#4a3024',rough=1); done=set()
    for q in grp_(p.root):
        if q.type in('MESH','CURVE') and len(q.data.materials): q.data.materials[0]=C
    for e,pu,lid,lo,br in p.eyes:
        for q in pu.children: q.data.materials[0]=K if q.scale[1]<.9 else C
        for q in pu.children:
            if q.scale[1]>.9: q.hide_render=True
    for o in(p.mop,p.mouth): o.data.materials[0]=K
    D=mat('#a07050',tex='bone',rough=.95,bump=.4,tint='#94694a')
    for o in p.bd+p.wings: o.data.materials[0]=D
    f=p.front; [p.bd.append(tube([(x,-.0475+.10*abs(x),.030),(x*.9,-.044+.10*abs(x),-.06),(x*.55,-.033,-.15),(x*.25,-.020,-.24)],.0030,K,p.bmain,smooth=True)) for x in(-.062,-.022,.018,.058)]
    return C
def headonly(p):   # оставить только голову с шеей
    for q in [p.torso]+[x for A in p.arm for y in A for x in grp_(y)]+[x for A in p.legs for x in A]: q.hide_render=True
# ---------------------------------------------------------------- кости
def BON(): return mat(tex='bone',rough=.8,bump=.2)
def skull(parent=None,loc=(0,0,0),jaw=0):   # лицом к -Y, z=0 — подбородок, .33 — темя
    g=empty(loc,parent); B=BON(); K=mat('#060404',rough=1,spec=0); I=lambda o,k=1: ink(o,.0048*k)
    I(loft(srings([(.115,.060,.070),(.150,.098,.112),(.215,.118,.138),(.285,.108,.130),(.335,.070,.085),(.350,.015,.015)],4),B,g,(0,.030,0),seg=30),1); I(loft(srings([(.055,.040,.036),(.085,.056,.046),(.130,.078,.060),(.180,.092,.064),(.215,.090,.058)],4),B,g,(0,-.055,0),seg=26),.9)
    for s in(-1,1): I(sph(.036,(s*.044,-.108,.170),K,g,(1,.42,.95),16),.5); I(tube([(s*.050,-.108,.118),(s*.088,-.075,.128),(s*.108,-.010,.150)],.0105,B,g,smooth=True),.6); I(tube([(s*.010,-.121,.205),(s*.045,-.121,.213),(s*.082,-.098,.198)],.0095,B,g,smooth=True),.4)
    I(prism([(-.017,-.02),(0,.026),(.017,-.02),(.004,-.012),(-.004,-.012)],.02,K,g,(0,-.117,.118)),.2); T=mat('#eadfbe',rough=.45)
    for i in range(8): x=-.035+i*.010; y=-.098+.55*x*x*9; I(box((.0092,.012,.018),(x,y,.066),T,.003,parent=g),.35)
    j=empty((0,.02,.10),g); I(loft(srings([(-.100,.026,.022),(-.090,.046,.030),(-.066,.056,.034),(-.050,.052,.030)],3),B,j,(0,-.092,0),seg=22),.9); [I(tube([(s*.050,-.098,-.074),(s*.082,-.045,-.060),(s*.094,-.010,.010),(s*.096,.0,.045)],.013,B,j,smooth=True),.7) for s in(-1,1)]; [I(box((.0092,.012,.016),(-.033+i*.0095,-.117+.5*(-.033+i*.0095)**2*9,-.045),T,.003,parent=j),.35) for i in range(8)]; return g,j

def bone(a,b,r,g,B,k=.004): a,b=V(a),V(b); d=(b-a).normalized(); ink(tube([tuple(a),tuple(mix(tuple(a),tuple(b),.5)),tuple(b)],r,B,g,taper=lambda u:.85+.5*abs(2*u-1)**3),k); [ink(sph(r*1.45,tuple(q),B,g,seg=12),k*.8) for q in(a+V((r*.6,0,0)),a-V((r*.6,0,0)),b+V((r*.6,0,0)),b-V((r*.6,0,0)))]
def skel(loc=(0,0,0),yaw=0):   # лежит лицом вверх, голова к +Y; правая сторона -X: колено сросшееся, на руке нет двух пальцев
    g=empty(loc,None,(0,0,yaw)); B=BON(); sg=empty((0,.60,.10),g,(-pi/2,0,0)); s,j=skull(sg,(0,0,0)); j.rotation_euler=(.10,0,0)
    [ink(sph(.024,(0,.58-.045*i,.035+.018*math.sin(i*.4)),B,g,(1.2,.75,1),10),.003) for i in range(15)]
    for i in range(8):
        y=.44-.048*i; rx=.115+.045*math.sin((i+1)/9*pi); [ink(tube([(0,y+.01,.03),(q*rx*.75,y+.012,.035),(q*rx,y-.010,.085),(q*rx*.80,y-.035,.145),(q*.026,y-.045,.165)],.0085,B,g,smooth=True),.003) for q in(-1,1)]
    ink(tube([(0,.42,.172),(0,.10,.168)],.016,B,g),.003); [bone((q*.02,.455,.150),(q*.165,.470,.095),.0085,g,B,.003) for q in(-1,1)]
    [ink(tube([(q*.02,-.06,.04),(q*.10,-.02,.10),(q*.135,-.09,.09),(q*.09,-.17,.05),(q*.03,-.16,.07)],.020,B,g,smooth=True),.0035) for q in(-1,1)]
    bone((.175,.455,.09),(.225,.18,.07),.0125,g,B); bone((.225,.17,.07),(.205,-.08,.075),.0105,g,B); [bone((.205+.012*(i-2),-.10,.07),(.200+.018*(i-2),-.205-.010*(2-abs(i-2)),.06),.0052,g,B,.0022) for i in range(5)]
    bone((-.175,.455,.09),(-.260,.20,.07),.0125,g,B); bone((-.260,.19,.07),(-.170,-.03,.120),.0105,g,B); [bone((-.160+.013*(i-1),-.045,.125),(-.135+.030*(i-1),-.150-.012*(1-abs(i-1)),.120),.0058,g,B,.0022) for i in range(3)]; [ink(sph(.0085,(-.196-.013*i,-.055,.115),B,g,seg=8),.002) for i in range(2)]
    bone((.105,-.12,.06),(.115,-.52,.06),.0165,g,B); bone((.115,-.55,.06),(.110,-.90,.05),.0135,g,B); ink(sph(.030,(.115,-.535,.085),B,g,(1,1,.6),12),.003)
    kn=V((-.175,-.42,.225)); bone((-.105,-.12,.06),tuple(kn),.0175,g,B); bone(tuple(kn),(-.120,-.72,.045),.0140,g,B); [ink(sph(r,tuple(kn+V(o)),B,g,seg=12),.0035) for r,o in((.040,(0,0,.004)),(.028,(.022,.018,.012)),(.030,(-.020,-.012,-.004)),(.024,(.006,-.030,-.018)),(.020,(-.012,.028,.018)))]
    for x,y in((.110,-.93),(-.120,-.75)): [bone((x+.010*(i-1.5),y,.05),(x+.016*(i-1.5),y-.10,.075),.0055,g,B,.002) for i in range(4)]
    return g,s,j
def coffin(loc=(0,0,0),yaw=0,L=2.15,w=.66,h=.44,lid=False):
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='wood_dark',rough=.8,bump=.3,tint='#b09880'); [IK(box((.05,L,h),(s*w/2,-.10,h/2),W,.008,parent=g,uv=.8),.007) for s in(-1,1)]; [IK(box((w,.05,h),(0,-.10+s*L/2,h/2),W,.008,parent=g,uv=.8),.007) for s in(-1,1)]; box((w,L,.04),(0,-.10,.02),W,0,parent=g,uv=.8)
    R=random.Random(3); vs=[];fs=[];us=[]; n,m=12,30   # истлевшая парча
    for j in range(m+1):
        for i in range(n+1): x=(i/n-.5)*(w-.06); y=-.10+(j/m-.5)*(L-.08); vs.append((x,y,.075+.035*nz(x*7,y*3)+.05*abs(x/(w/2))**3)); 
    for j in range(m):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1)); us.append([(q/n,p/m*3) for q,p in((i,j),(i+1,j),(i+1,j+1),(i,j+1))])
    obj('cl',mesh(vs,fs,us),mat(tex='c_tim',rough=.95,tint='#8a7a60'),g); return g
def jadeslab(parent=None,loc=(0,0,0),L=1.95,w=.52,h=.34):   # плита вдоль Y
    g=empty(loc,parent); S=mat(tex='jades',rough=.20,spec=.8,tint='#a8c8b4'); IK(box((w,L,h),(0,0,h/2),mat('#1c352c',rough=.22,spec=.8),.018,parent=g),.008); o=obj('jt',mesh([(-w/2+.02,-L/2+.02,h+.002),(w/2-.02,-L/2+.02,h+.002),(w/2-.02,L/2-.02,h+.002),(-w/2+.02,L/2-.02,h+.002)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]),mat(tex='jade',rough=.16,spec=.9,bump=.25),g)
    for s,r,l in((1,(0,0,pi/2),L),(-1,(0,0,-pi/2),L)): plane(l-.06,h-.05,(s*(w/2+.002),0,h/2),S,r,g)
    for s,r in((-1,(0,0,0)),(1,(0,0,pi))): plane(w-.05,h-.05,(0,s*(L/2+.002),h/2),S,r,g)
    return g
# ---------------------------------------------------------------- предметы
def cine(parent=None,loc=(0,0,0),s=1,legs=1.35):   # кинокамера 1941: корпус, две кассеты «уши», ручка
    g=empty(loc,parent); g.scale=(s,)*3; K=mat('#201e24',rough=.38,spec=.6); W=mat(tex='wood_desk',rough=.5,tint='#c89868'); B=BRASS(.3); S=METAL('#7a7c84',.35)
    IK(box((.20,.36,.24),(0,0,0),K,.018,parent=g),.005); [IK(box((.012,.30,.18),(s_*.103,0,0),W,.006,parent=g,uv=2),.003) for s_ in(-1,1)]; IK(cyl(.060,.10,(0,-.225,.02),S,g,(pi/2,0,0),bev=.01),.004); IK(cyl(.050,.10,(0,-.30,.02),K,g,(pi/2,0,0),r2=.060,bev=.006),.004); d=disc(.047,(0,-.352,.02),mat('#16263e',rough=.04,spec=1),g,30); torus(.050,.005,(0,-.352,.02),B,g,(pi/2,0,0),24); IK(box((.05,.09,.05),(-.075,-.22,.095),K,.008,parent=g),.003)
    R=[]
    for y in(-.075,.115): m=empty((0,y,.215),g); IK(cyl(.112,.075,(0,0,0),K,m,(0,pi/2,0),bev=.012,seg=30),.005); [torus(.080,.004,(s_*.040,0,0),B,m,(0,pi/2,0),24) for s_ in(-1,1)]; [box((.006,.018,.17),(s_*.041,0,0),S,.002,(a,0,0),m) for s_ in(-1,1) for a in(0,pi/3,2*pi/3)]; IK(cyl(.020,.10,(0,0,0),B,m,(0,pi/2,0)),.003); R.append(m)
    cr=empty((.112,.06,-.02),g); IK(cyl(.022,.03,(.012,0,0),B,cr,(0,pi/2,0)),.003); IK(tube([(.03,0,0),(.034,0,.085)],.0085,S,cr),.003); IK(cyl(.014,.055,(.062,0,.085),mat('#7a2418',rough=.5),cr,(0,pi/2,0),bev=.004),.003)
    if legs: IK(cyl(.055,.06,(0,0,-.150),S,g),.004); [IK(tube([(.02*math.sin(a),-.02*math.cos(a),-.16),(.42*math.sin(a),-.42*math.cos(a),-legs)],.018,W,g),.005) for a in(.5,2.6,4.6)]
    return g,cr,R,d
def piala(i=0,parent=None,loc=(0,0,0),s=1.5,full=True):
    g=empty(loc,parent); g.scale=(s,)*3; M=mat(tex='cup%d'%(i%6),rough=.2,spec=.7); W=mat('#efe8d6',rough=.3); IK(loft(srings([(0,.020,.020),(.005,.023,.023),(.010,.020,.020),(.022,.036,.036),(.040,.052,.052),(.052,.060,.060)],3)+[(.052,.0565,.0565)],M,g,seg=30,cap=False),.0028); loft([(.052,.0565,.0565),(.036,.047,.047),(.016,.028,.028),(.007,.010,.010)],W,g,seg=26,cap=False); cyl(.018,.004,(0,0,.008),W,g)
    if full: c=disc(.050,(0,0,.043),mat('#7a4a16',rough=.10,spec=.9),g,28); c.rotation_euler=(-pi/2,0,0)
    return g
def teapot(parent=None,loc=(0,0,0),s=1.4,i=0):
    g=empty(loc,parent); g.scale=(s,)*3; M=mat(tex='cup%d'%i,rough=.2,spec=.7); IK(loft(srings([(0,.050,.050),(.012,.066,.066),(.055,.088,.088),(.105,.070,.070),(.130,.040,.040),(.138,.042,.042)],4),M,g,seg=30),.004); IK(loft(srings([(.136,.044,.044),(.150,.030,.030),(.158,.010,.010)],3),M,g,seg=20),.003); IK(sph(.013,(0,0,.168),M,g,seg=10),.003); IK(tube([(-.070,0,.045),(-.120,0,.070),(-.132,0,.115),(-.158,0,.138)],.016,M,g,smooth=True,taper=lambda u:1.35-.75*u),.0035); IK(tube([(.060,0,.110),(.120,0,.125),(.135,0,.075),(.082,0,.040)],.0085,M,g,smooth=True),.003); return g
def samovar(loc=(0,0,0),s=1):
    g=empty(loc); g.scale=(s,)*3; B=METAL('#d09a4a',.18); K=mat('#2a1a14',rough=.5); IK(box((.24,.24,.04),(0,0,.02),B,.01,parent=g),.005); IK(loft(srings([(.04,.06,.06),(.10,.05,.05),(.14,.10,.10),(.24,.165,.165),(.40,.175,.175),(.50,.13,.13),(.54,.15,.15),(.56,.12,.12),(.62,.06,.06),(.66,.055,.055)],4),B,g,seg=30),.007); [IK(tube([(q*.16,0,.42),(q*.23,0,.44),(q*.24,0,.36),(q*.17,0,.32)],.013,K,g,smooth=True),.004) for q in(-1,1)]; IK(tube([(0,-.165,.22),(0,-.25,.22),(0,-.27,.19)],.014,B,g),.004); IK(box((.05,.012,.012),(0,-.235,.25),B,.004,parent=g),.003); IK(cyl(.052,.05,(0,0,.69),B,g),.004); return g
def topchan(w=2.7,d=2.1,h=.46,rail=True):   # помост чайханы
    W=mat(tex='wood_desk',rough=.7,tint='#a8785a'); D_=mat(tex='wood_dark',rough=.8); K=mat(tex='kurp',rough=.95,bump=.15); IK(box((w,d,.10),(0,0,h-.05),W,.015,uv=.7),.012); [IK(cyl(.055,h-.06,(x*(w/2-.12),y*(d/2-.12),(h-.06)/2),D_,seg=12),.008) for x in(-1,1) for y in(-1,1)]
    if rail:
        zt=h+.46; [IK(box(sz,l,D_,.01),.008) for sz,l in(((w,.06,.06),(0,d/2-.03,zt)),((.06,d*.72,.06),(-w/2+.03,d*.14,zt)),((.06,d*.72,.06),(w/2-.03,d*.14,zt)))]
        for i in range(15): x=-w/2+.10+i*(w-.2)/14; IK(loft(srings([(0,.016,.016),(.10,.030,.030),(.22,.014,.014),(.33,.028,.028),(.44,.014,.014)],2),W,None,(x,d/2-.03,h),seg=10),.004)
        for s in(-1,1): [IK(loft(srings([(0,.016,.016),(.10,.030,.030),(.22,.014,.014),(.33,.028,.028),(.44,.014,.014)],2),W,None,(s*(w/2-.03),d/2-.20-i*.19,h),seg=10),.004) for i in range(7)]
    IK(box((w-.18,.62,.085),(0,d/2-.40,h+.04),K,.03,uv=.55),.009); [IK(box((.62,d-.95,.085),(s*(w/2-.40),-.28,h+.04),K,.03,uv=.55),.009) for s in(-1,1)]
    [IK(box((.52,.17,.24),(x,d/2-.15,h+.19),mat(c,tex='turb',rough=.95,tint=c),.07,(-.12,0,0)),.008) for x,c in((-.78,'#8a2a3a'),(0,'#22506e'),(.78,'#c08a34'))]; return h
def lowtable(loc,w=.86,d=.62,h=.26): W=mat(tex='wood_desk',rough=.5); g=empty(loc); IK(box((w,d,.04),(0,0,h),W,.012,parent=g,fit=True),.007); [IK(box((.05,.05,h),(x*(w/2-.06),y*(d/2-.06),h/2),W,.008,parent=g),.006) for x in(-1,1) for y in(-1,1)]; return g
def lepyosh(parent,loc,s=1): g=empty(loc,parent); g.scale=(s,)*3; IK(loft(srings([(0,.10,.10),(.022,.125,.125),(.034,.105,.105),(.020,.06,.06),(.018,.01,.01)],4),mat('#d9a052',tex='clay',rough=.8,tint='#f0b868'),g,seg=26),.004); return g
def book(parent=None,loc=(0,0,0),s=1):   # раскрывающаяся книга: обложки + стопки страниц; open(0..1)
    g=empty(loc,parent); g.scale=(s,)*3; C=mat(tex='bkc',rough=.6); P=mat('#d8c490',rough=.95); H=[]
    for q,tx in((-1,'bk0'),(1,'bk1')): h=empty((0,0,0),g); IK(box((.24,.34,.012),(q*.122,0,.006),C,.003,parent=h,fit=True),.0035); IK(box((.225,.32,.030),(q*.113,0,.027),P,.004,parent=h),.0025); sheet(tx,.222,.316,(q*.113,0,.0435),(0,0,0),h,.004,4); H.append(h)
    lf=empty((0,0,.046),g); sheet('bk1',.22,.312,(.112,0,0),(0,0,0),lf,.010,6); b=sheet('bk1',.22,.312,(.112,0,-.0008),(pi,0,0),lf,-.010,6)
    def op(k): H[0].rotation_euler=(0,(1-k)*pi*.985,0); H[0].location=(0,0,(1-k)*.09); H[1].rotation_euler=(0,0,0)
    def leaf(k): lf.rotation_euler=(0,-k*pi*.98,0); lf.location=(0,0,.046+.004*math.sin(k*pi))
    op(1); leaf(0); g.scale=(s,)*3; return g,op,leaf
def cage(loc,s=1): g=empty(loc); g.scale=(s,)*3; W=mat('#a8783a',rough=.8); [IK(tube([(.04*math.cos(a),.04*math.sin(a),.30),(.13*math.cos(a),.13*math.sin(a),.16),(.12*math.cos(a),.12*math.sin(a),.0)],.0045,W,g,smooth=True),.002) for a in np_(0,2*pi,13)[:-1]]; [torus(r,.006,(0,0,z),W,g,n=20) for r,z in((.12,0),(.128,.10),(.10,.22))]; IK(cyl(.12,.012,(0,0,0),W,g),.003); tube([(0,0,.30),(0,0,.75)],.004,W,g); IK(sph(.045,(0,0,.06),mat('#7a5a3a',rough=.9),g,(1,1.3,.9),12),.003); IK(sph(.024,(0,-.055,.09),mat('#8a6a44',rough=.9),g,seg=10),.003); return g
def horn(parent=None,loc=(0,0,0),rot=(0,0,0),s=1):   # репродуктор-«колокол», раструбом к -Y
    g=empty(loc,parent,rot); g.scale=(s,)*3; M=METAL('#7d8a86',.42); IK(loft(srings([(0,.05,.05),(.10,.055,.055),(.24,.10,.10),(.38,.20,.20),(.47,.34,.34),(.49,.36,.36)],4)+[(.49,.345,.345),(.38,.18,.18),(.24,.085,.085),(.22,.01,.01)],M,g,(0,0,0),(pi/2,0,0),seg=36,cap=False),.012); IK(cyl(.085,.16,(0,.06,0),mat('#2a2c30',rough=.5),g,(pi/2,0,0),bev=.02),.009); IK(sph(.05,(0,-.30,0),mat('#3a3e40',rough=.4),g,seg=14),.006); IK(tube([(0,.0,-.05),(0,.08,-.24),(0,.18,-.30)],.022,mat('#2a2c30'),g),.006); return g
def treeT(seed=0,h=5.2,r=2.3,n=26):
    g=empty(); T_=mat(tex='wood_dark',rough=.95,bump=.5); L=mat(tex='leafc',rough=.95,bump=.4,emit=.10,ecol='#3a5a24'); R=random.Random(seed); IK(tube([(0,0,0),(.10,.05,h*.35),(-.08,0,h*.62),(.05,0,h*.85)],.26,T_,g,smooth=True,taper=lambda u:1.25-.7*u),.03); [IK(tube([(0,0,h*.55),(math.cos(a)*r*.45,math.sin(a)*r*.45,h*.80),(math.cos(a)*r*.8,math.sin(a)*r*.8,h*.95)],.10,T_,g,smooth=True,taper=lambda u:1.2-.8*u),.02) for a in(.4,2.1,3.7,5.2)]
    for i in range(n): a=R.random()*2*pi; q=R.uniform(.1,1)**.6*r; z=h*.92+R.uniform(-.5,1.5)*(1-.45*q/r); k=R.uniform(.65,1.15); IK(sph(k,(q*math.cos(a),q*math.sin(a),z),L,g,(1,1,.72),14,(R.random(),R.random(),R.random()*3)),.03)
    return group(g)
# ---------------------------------------------------------------- Самарканд
def ribdome(R0,H,z0,parent,nr=40,tex='ribd',ik=.05,seg=6,rough=.35):
    PR=srings([(0,.90,.90),(.05,.975,.975),(.17,1.0,1.0),(.34,.955,.955),(.55,.79,.79),(.73,.53,.53),(.87,.27,.27),(.96,.09,.09),(1.0,.02,.02)],3); vs=[];fs=[];us=[]; N=nr*seg; sl=[0]
    for a,b in zip(PR,PR[1:]): sl.append(sl[-1]+math.hypot((b[0]-a[0])*H,(b[1]-a[1])*R0))
    for z,r,_ in PR:
        for i in range(N+1): a=2*pi*i/N; f=abs(math.sin(pi*i/seg))**.7; q=R0*r*(1+.055*f-.030); vs.append((q*math.sin(a),-q*math.cos(a),z*H))
    for j in range(len(PR)-1):
        for i in range(N): a=j*(N+1)+i; fs.append((a,a+1,a+N+2,a+N+1)); us.append([(u/seg,v/(R0*.55)) for u,v in((i,sl[j]),(i+1,sl[j]),(i+1,sl[j+1]),(i,sl[j+1]))])
    return IK(obj('rd',mesh(vs,fs,us),mat(tex=tex,rough=rough,spec=.55),parent,(0,0,z0)),ik)
def oct_(r,h,z,m,parent,uvr,ik=.05): o=loft([(0,r,r),(h,r,r)],m,parent,(0,0,z),(0,0,pi/8),seg=8,uvr=uvr); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons)); return IK(o,ik)
def gur(e=0,portal=True,mins=True,k=1):   # Гур-Эмир: восьмерик, барабан, ребристый купол, портал, минареты; фасад к -Y
    g=empty(); B=mat(tex='brickt',rough=.9,bump=.2); oct_(6.0,5.4,0,B,g,(18,2.4)); oct_(6.12,.55,5.2,mat(tex='girihw',rough=.6),g,(40,.55)); IK(loft([(0,4.35,4.35),(3.3,4.25,4.25)],mat(tex='kufic',rough=.6),g,(0,0,5.7),seg=48,uvr=(3,1)),.05); IK(cyl(4.55,.35,(0,0,9.1),mat(tex='girih',rough=.5),g,seg=48),.05); ribdome(4.75,7.0,9.25,g); G=GOLD(.25); [IK(sph(r,(0,0,z),G,g,seg=14),.03) for r,z in((.26,16.4),(.18,16.85),(.11,17.2))]; IK(cyl(.04,.9,(0,0,17.6),G,g),.02)
    if portal:
        IK(box((7.6,1.8,8.4),(0,-9.6,4.2),B,.05,parent=g,uv=.30),.06); plane(7.3,8.2,(0,-10.53,4.15),mat(tex='port1',rough=.55,emit=e+.001,ecol='#000',etex='port1_e'),parent=g); [IK(box((9.5,.6,4.2),(s*8.4,-9.9,2.1),B,.04,parent=g,uv=.30),.05) for s in(-1,1)]; [plane(1.7,3.3,(s*(5.6+i*2.3),-10.21,1.9),mat(tex='port0',rough=.6),parent=g) for s in(-1,1) for i in range(3)]
    if mins:
        for s in(-1,1): IK(loft([(0,1.0,1.0),(17,.72,.72)],mat(tex='girihw',rough=.6),g,(s*7.4,-4.4,0),seg=26,uvr=(5,13)),.05); [IK(cyl(1.15,.5,(s*7.4,-4.4,z),mat(tex='girih',rough=.5),g,r2=1.25,seg=22),.04) for z in(16.8,)]; IK(cyl(.62,1.6,(s*7.4,-4.4,17.9),B,g,seg=18),.04); IK(sph(.75,(s*7.4,-4.4,18.7),mat(tex='ribd',rough=.4),g,(1,1,1.1),18),.04)
    return group(g)
def shrine(k=0,w=5.2,h=7.2,d=4.4,e=1.6,dome=True):   # мавзолей некрополя, портал к -Y
    g=empty(); B=mat(tex='brickt',rough=.9,bump=.2); IK(box((w,d*.35,h),(0,-d*.32,h/2),B,.04,parent=g,uv=.30),.045); IK(box((w*.86,d,h*.70),(0,.1,h*.35),B,.04,parent=g,uv=.30),.045); plane(w-.16,h-.10,(0,-d*.32-d*.175-.012,h/2-.02),mat(tex='port%d'%k,rough=.5,emit=e,ecol='#000',etex='port%d_e'%k,bump=.08),parent=g)
    if dome: IK(cyl(w*.33,1.3,(0,.4,h*.70+.6),mat(tex='kufic',rough=.6),g,seg=24),.04); (ribdome(w*.35,2.9,h*.70+1.2,g,20) if k%2 else IK(sph(w*.35,(0,.4,h*.70+1.2),mat(tex='ribd',rough=.35),g,(1,1,1.15),26),.045))
    return group(g)
def zinda(y0=-4,n=5,half=1.9,seed=0,lp=150,e=1.6,tex='dusty',wet=False):   # улица мавзолеев вдоль Y
    C=[shrine(k,e=e) for k in range(4)]; r=random.Random(seed); ground(40,90,(0,20,0),wet,tex,.42); [ginst(C[(i*2+(s>0)+seed)%4],(s*(half+2.25),y0+i*5.5+(1.6 if s>0 else 0),0),(0,0,-s*pi/2),1.0+r.uniform(-.06,.08)) for i in range(n) for s in(-1,1)]; O=[]
    for i in range(n):
        if i%2==seed%2: x=(half-.10)*(1 if (i//2)%2 else -1); y=y0+i*5.5+2.75; g,P,L=olamp(None,(x,y,2.65),lp,1.5); IK(tube([(x+(.6 if x>0 else -.6),y,2.95),(x,y,3.02)],.03,mat('#1c1b20',rough=.5)),.008); O.append((g,P,L))
    return C,O
def hall(w=7.6,d=7.4,h=5.6,back=True,side=True,k=1,front=False):   # зал Гур-Эмира: оникс, фриз, гирих, арка
    FL=mat(tex='marb',rough=.22,spec=.5); floor(w+2,d+6,FL,(0,-1.5,0),.42); ON=mat(tex='onyx',rough=.30,spec=.5); GI=mat(tex='girihd',rough=.6); KU=mat(tex='kufic',rough=.6,tint='#7a86b0'); G=GOLD(.35); B=d/2
    def wall(cx,cy,L,rz):
        q=empty((cx,cy,0),None,(0,0,rz)); IK(box((L,.16,1.35),(0,.08,.675),ON,0,parent=q,uv=.55),.012); IK(box((L,.20,.09),(0,.06,1.39),G,.012,parent=q),.008); plane(L,.62,(0,.0,1.76),KU,parent=q,uv=.55); IK(box((L,.20,.07),(0,.06,2.10),G,.012,parent=q),.008); plane(L,h-2.1,(0,.02,(h+2.1)/2),GI,parent=q,uv=.42); box((L+.4,.2,h+.4),(0,.2,h/2),mat('#14182a'),0,parent=q); return q
    Q=[]
    if back: q=wall(0,B,w,0); Q.append(q)
    if side: [Q.append(wall(s*w/2,0,d,-s*pi/2)) for s in(-1,1)]
    if back:   # ниша с аркой
        A=[(-1.25,0),(-1.25,2.5),(-1.12,3.1),(-.80,3.62),(-.40,3.95),(0,4.22),(.40,3.95),(.80,3.62),(1.12,3.1),(1.25,2.5),(1.25,0)]; prism(A,.02,mat('#0b1020',rough=.9),Q[0],(0,-.03,0)); IK(tube([(x,-.05,z) for x,z in A],.085,G,Q[0]),.012); [IK(sph(.16,(-.92+.46*i+.23*(j%2),-.05,2.75+.28*j),mat('#2a5a8a' if (i+j)%2 else '#b8863a',rough=.5),Q[0],(1,.6,1),12),.008) for j in range(4) for i in range(5-j)]
    return Q
def railm(y,w=3.2,h=.62,n=9):   # мраморная решётка
    M=mat('#d9d2c0',tex='marb',rough=.4); [IK(box((w,.09,.08),(0,y,z),M,.012),.008) for z in(.06,h)]; [IK(box((.07,.08,h),(-w/2+.05+i*(w-.1)/(n-1),y,h/2),M,.012),.007) for i in range(n)]; [IK(prism([(-.10,0),(0,.17),(.10,0),(0,-.17)],.05,M,None,(-w/2+.05+(i+.5)*(w-.1)/(n-1),y,h/2+.02),bevel=.008),.006) for i in range(n-1)]
def tombs(jade=True):   # мраморные надгробия рядом с плитой
    M=mat(tex='marb',rough=.35); [IK(box((.55,1.8,.40),(x,y,.20),M,.02,uv=.6),.012) for x,y in((-1.35,.35),(1.35,.25),(-2.45,.55),(2.45,.5))]; [IK(box((.72,1.98,.08),(x,y,.04),M,.02,uv=.6),.010) for x,y in((-1.35,.35),(1.35,.25))]
def dusty_(n=24,box_=((-1.5,1.5),(-1,2),(.2,2.6)),seed=1,r=.006,c='#ffe2b0',k=1.5):   # пылинки в луче (3D)
    R=random.Random(seed); P=[(sph(r*R.uniform(.6,1.4),(0,0,-3),emat(c,k),seg=6),[R.uniform(*q) for q in box_],R.random()*9) for _ in range(n)]
    def u(t): [setattr(o,'location',(p[0]+.10*math.sin(t*.7+f),p[1]+.08*math.sin(t*.5+f*2),p[2]-.03*t+.05*math.sin(t*.9+f*3))) for o,p,f in P]
    return u
def clay_(p): return clayer(p)
def bighand3(sl='c_u3s',cuff='#5d5a48',curl=(.20,.62),spread=1,skin='skin_t1',miss=(0,1),curls=None):   # огромная правая кисть, пальцы -Z, тыл -Y; двух пальцев нет
    g=empty(); S=mat('#b98a66',tex=skin,rough=.6,bump=.25); I=lambda o,k=1: ink(o,.0045*k); I(loft([(.16,.058,.046,2.4),(.02,.062,.048,2.4),(-.04,.086,.046,2.6),(-.12,.108,.046,2.8),(-.170,.104,.040,2.8),(-.192,.080,.028,2.4)],S,g,seg=26)); IK(loft([(1.3,.17,.17),(.30,.125,.12),(.09,.110,.105),(.08,.095,.09),(.30,.05,.05)],mat(tex=sl,rough=.9),g,seg=28,cap=False),.006); IK(loft([(.165,.122,.116),(.155,.126,.120),(.085,.122,.116),(.08,.115,.108)],mat(cuff,rough=.7),g,seg=28,cap=False),.005); F=[]
    for n,(x,x1,L,r) in enumerate(((-.080,-.118,.155,.0265),(-.028,-.036,.188,.0290),(.028,.040,.182,.0280),(.078,.112,.140,.0245))):
        if n in miss:   # обрубок: круглый конец и шрам
            q=I(loft([(-.020,.010,.010),(-.014,r*.9,r*.9),(.02,r*1.05,r*1.05),(.05,r,r)],S,g,(x,0,-.178),seg=16),.8); [tube([(x-r*.55,-r*.72,-.186+z),(x,-r*.95,-.190+z),(x+r*.55,-r*.72,-.186+z)],.0022,mat('#7a3a2c',rough=1),g,res=1) for z in(0,.009)]; continue
        x1=x+(x1-x)*spread; c0,c1=curl; a=V((x,0,-.160)); T_=tube([(0,0,0)]*4,r,S,g,smooth=True,taper=lambda u:1.08-.16*u); I(T_); N_=I(tube([(0,0,0)]*2,r*.52,mat('#d8b89a',rough=.4),g),.4); F.append((T_,N_,x,x1,L,r))
    I(tube([(.086,-.004,-.045),(.134,-.002,-.095),(.150,.020,-.142),(.146,.046,-.182)],.030,S,g,smooth=True,taper=lambda u:1.1-.2*u)); W_=S
    def fold(c0,c1):
        for i,(T_,N_,x,x1,L,r) in enumerate(F):
            c0_=c0+.10*i; a=V((x,0,-.160)); d1=V(((x1-x)*.5,math.sin(c0_)*L*.42,-math.cos(c0_)*L*.42)); d2=V(((x1-x)*.3,math.sin(c0_+c1)*L*.32,-math.cos(c0_+c1)*L*.32)); d3=V(((x1-x)*.2,math.sin(c0_+c1*1.8)*L*.26,-math.cos(c0_+c1*1.8)*L*.26)); P=[a,a+d1,a+d1+d2,a+d1+d2+d3]; setpts(T_,[tuple(p) for p in P]); e=d3.normalized(); up=V((0,-math.cos(c0_+c1*1.8),-math.sin(c0_+c1*1.8))); setpts(N_,[tuple(P[3]-e*.018+up*r*.62),tuple(P[3]+e*.004+up*r*.70)])
    fold(*curl); g_=g; return g,fold

def archwall(y=0,w=9,h=6,aw=1.15,ah=3.1,t=.5,tex='girihd',uv=.42,frame=True,loc=(0,0,0),yaw=0,base='onyx'):   # стена со сквозной стрельчатой аркой, лицом к -Y
    g=empty(loc,None,(0,0,yaw)); n=14; A=[(-aw,0)]+[(-aw+aw*i/n,ah*.62+ah*.38*math.sin(i/n*pi/2)**.85) for i in range(n+1)]+[(aw*i/n,ah*.62+ah*.38*math.sin((1-i/n)*pi/2)**.85) for i in range(1,n+1)]+[(aw,0)]; M=mat(tex=tex,rough=.7)
    O=[(-w/2,0)]+[(max(-w/2,min(w/2,x*w/2/aw)),h) for x,z in A[1:-1]]+[(w/2,0)]; O[1]=(-w/2,h); O[-2]=(w/2,h); vs=[(x,y,z) for x,z in A]+[(x,y,z) for x,z in O]; N=len(A); fs=[(i,i+1,N+i+1,N+i) for i in range(N-1)]; us=[[(vs[k][0]*uv,vs[k][2]*uv) for k in f] for f in fs]; me=mesh(vs,fs,us); obj('aw',me,M,g,smooth=False)
    vs=[(x,y,z) for x,z in A]+[(x,y+t,z) for x,z in A]; fs=[(i,N+i,N+i+1,i+1) for i in range(N-1)]; us=[[(k/N*4,0 if k<N else 1) for k in(i,N+i,N+i+1,i+1)] for i in range(N-1)]; obj('ar',mesh(vs,fs,[[(a*1.0,b*.5) for a,b in u] for u in us]),mat(tex='marb',rough=.6,tint='#b8a890'),g,smooth=False)
    if frame: IK(tube([(x,y-.02,z) for x,z in A],.075,GOLD(.35),g),.012)
    return g
def limp(p,c,L=.50,lift=.10):   # хромой шаг: левая (x>0) шагает, правая (x<0) волочится. c — циклы. Возвращает пройденный путь; тело — p._sd, p._bob
    n=math.floor(c); f=c-n; a=ss(f,.02,.38); b=ss(f,.46,.96); h=p.root.scale.x; d=L*(n+.46*a+.54*b); lf=.13+L*(n+a); rf=-.15+L*(n+b); q=math.sin(a*pi)*(a<1); p.stand(ly=-(rf-d)/h,lz=0,ry=-(lf-d)/h,rz=lift*q,hip=.755-.02*q); p.legs[0][2].rotation_euler=(0,0,-.45); p._bob=-.055*q-.012*math.sin(b*pi); p._sd=-.13*q+.05*math.sin(b*pi)*(b<1); return d
def thud(c): f=c%1; return f   # фаза внутри цикла: ~.38 — удар здоровой ноги, .46–.96 — шорох
