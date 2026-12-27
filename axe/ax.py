# Кит «Дровосек»: граммофон, топор, гостиная, кухня с дверью, часы, люди 1919 года, оркестр, капсулы маньяков
from lk import *
BRS=lambda: mat('#d9a23c',rough=.24,metal=.75)
WD=lambda c='#8a5230': mat(c,tex='wood_dark',rough=.45,bump=.2,tint=c)
GLV_='#141216'
def axe(par=None,loc=(0,0,0),rot=(0,0,0),s=1):   # топорище вдоль Z (0 — низ), лезвие к -X
    g=empty(loc,par,rot); g.scale=(s,)*3; IK(loft(srings([(0,.026,.019),(.03,.030,.021),(.10,.021,.015),(.40,.019,.014),(.66,.021,.016),(.80,.020,.015)],3),mat('#c98a4c',rough=.6),g,seg=14),.005)
    IK(prism([(.045,.70),(.045,.80),(-.03,.80),(-.16,.855),(-.185,.76),(-.16,.645),(-.03,.70)],.046,mat('#b3231c',rough=.45),g,bevel=.006),.006); IK(prism([(-.128,.843),(-.172,.862),(-.198,.76),(-.172,.638),(-.128,.658),(-.142,.755)],.049,mat('#eef2f6',rough=.12,metal=.6,emit=.12,ecol='#cfe0ff'),g,bevel=.003),.004); return g
class Gram:   # граммофон: корпус .38, раструб к зрителю, ручка слева (-X)
    def __init__(s,loc=(0,0,0),yaw=0,par=None,k=1):
        g=s.g=empty(loc,par,(0,0,yaw)); g.scale=(k,)*3; W=WD('#b06a3c'); IK(box((.42,.42,.05),(0,0,.025),W,.012,parent=g),.006); IK(box((.37,.37,.16),(0,0,.125),W,.01,parent=g),.006); IK(box((.41,.41,.035),(0,0,.215),W,.012,parent=g),.006); IK(box((.22,.012,.08),(0,-.188,.125),BRS(),.004,parent=g),.004)
        s.pl=empty((0,-.01,.236),g); IK(cyl(.165,.018,(0,0,0),mat('#3a1418',rough=.9),s.pl,seg=40),.005); s.rec=disc(.158,(0,0,.0115),mat(tex='record',rough=.22,spec=.7),s.pl); s.rec.rotation_euler=(-pi/2,0,0); cyl(.006,.03,(0,0,.016),mat('#e8e8e8',rough=.2,metal=.8),s.pl,seg=10)
        H=s.horn=empty((.02,.17,.44),g,(-.95+pi/2+.2,0,-.12)); H.rotation_euler=(pi/2-.42,0,-.10)
        n=48; R=[(0,.022),(.10,.032),(.20,.052),(.29,.085),(.36,.135),(.41,.20),(.435,.262),(.440,.285)]; R=srings([(a,b,b) for a,b in R],4); vs=[];fs=[]
        for (z,r,_) in R:
            for i in range(n): a=2*pi*i/n; q=r*(1+(.075*abs(math.cos(a*4))-.03)*ss(z,.12,.42)); vs.append((q*math.cos(a),q*math.sin(a),z+.02*ss(z,.3,.44)*abs(math.cos(a*4))))
        for j in range(len(R)-1): fs+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
        o=obj('horn',mesh(vs,fs),mat('#c8882c',rough=.28,metal=.55),H); o.modifiers.new('so','SOLIDIFY').thickness=.006; IK(o,.006); [tube([vs[j*n+i*6] for j in range(6,len(R))],.0022,mat('#4a2a10',rough=.7),H) for i in range(8)]; s.glow=light('POINT',(0,0,.22),0,'#ffd070',.05,parent=H)
        s.elb=[IK(tube([(.02,.17,.45),(.02,.20,.36),(.02,.20,.24)],.024,BRS(),g,smooth=True),.005)]
        A=s.arm=empty((.13,.13,.262),g); IK(tube([(0,0,0),(-.01,-.05,.045),(-.02,-.13,.045),(-.03,-.17,.018)],.0095,BRS(),A,smooth=True),.003); q=IK(cyl(.026,.018,(-.03,-.175,.010),BRS(),A,seg=20),.003); q.rotation_euler=(pi/2-.3,0,0); s.needle=cyl(.0025,.03,(-.03,-.178,-.014),mat('#ffffff',metal=.8,rough=.2),A,seg=8); s.play(0)
        C=s.cr=empty((-.185,-.02,.125),g); S=mat('#c9c4bc',rough=.25,metal=.7); IK(tube([(0,0,0),(-.10,0,0)],.010,S,C),.003); IK(tube([(-.10,0,-.01),(-.10,0,.115)],.010,S,C),.003); IK(cyl(.017,.085,(-.148,0,.108),mat('#1a1210',rough=.4),C,rot=(0,pi/2,0),seg=14,bev=.004),.003)
    def play(s,k): s.arm.rotation_euler=(.0,0,.18-.62*cl(k))   # 0 — край, 1 — конец пластинки
    def nohorn(s): [setattr(o,'hide_render',True) for o in grp(s.horn)+s.elb]
    def spin(s,a): s.pl.rotation_euler=(0,0,-a)
    def crank(s,a): s.cr.rotation_euler=(a,0,0); return s.hp(a)
    def hp(s,a):
        g=s.g; p=V((-.185-.15,-.02-.108*math.sin(a),.125+.108*math.cos(a)))*g.scale.x; return V(g.location)+Matrix.Rotation(g.rotation_euler.z,3,'Z')@p
def armchair(loc=(0,0,0),yaw=0,c='#4f6b46'):
    g=empty(loc,None,(0,0,yaw)); C=mat(c,tex='velvet',rough=.95,tint='#7fb06a',bump=.1) if 0 else mat(c,rough=.95,sheen=.4); K=mat(dkh(c,.7),rough=.95); IK(box((.86,.74,.26),(0,.0,.27),C,.05,parent=g),.008); IK(box((.60,.62,.12),(0,-.06,.41),K,.045,parent=g),.006)
    b=IK(loft(srings([(.30,.42,.10,3.2),(.75,.43,.11,3.2),(1.02,.42,.115,3),(1.13,.34,.10,2.6),(1.16,.08,.03,2)],3),C,g,(0,.32,0),(-.10,0,0),seg=30),.008)
    for s in(-1,1): IK(loft([(-.36,.10,.12,2.6),(-.33,.115,.135,2.4),(.30,.115,.135,2.4),(.33,.10,.12,2.6)],C,g,(s*.41,-.02,.52),(pi/2,0,0),seg=24),.008); [IK(cyl(.03,.14,(s*.36,y,.07),WD('#6a3a20'),g,r2=.04,seg=10),.004) for y in(-.3,.3)]
    [IK(sph(.014,(x,.205-.0*z,z),K,g,seg=8),.002) for x in(-.2,0,.2) for z in(.72,.90)]; return g
dkh=lambda c,k: '#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*k) for i in(1,3,5))
def wclock(par,loc,r=.17,h=12,m=0,rot=(0,0,0)):   # настенные часы; .set(час)
    g=empty(loc,par,rot); IK(cyl(r*1.18,.07,(0,.02,0),WD('#7a4426'),g,rot=(pi/2,0,0),seg=40,bev=.012),.006); disc(r,(0,-.022,0),mat(tex='clock',rough=.6,emit=.15,ecol='#000',etex='clock'),g); K=mat('#141010',rough=.5); a=empty((0,-.032,0),g); b=empty((0,-.038,0),g); IK(prism([(-r*.05,-r*.12),(r*.05,-r*.12),(r*.03,r*.52),(0,r*.62),(-r*.03,r*.52)],.006,K,a),.002); IK(prism([(-r*.035,-r*.15),(r*.035,-r*.15),(0,r*.90)],.006,mat('#b3231c',rough=.5),b),.002); cyl(r*.07,.02,(0,-.04,0),K,g,rot=(pi/2,0,0),seg=14)
    def set_(x): a.rotation_euler=(0,2*pi*x/12,0); b.rotation_euler=(0,2*pi*(x%1),0)
    g_=(g,set_); set_(h+m/60); return g_
# ---------------------------------------------------------------- люди
def ME9(**k):
    a=dict(cloth='c_me9',sleeve='c_me9s',skin='light',hair='slick',hc='#3a2014',beard='mustache',seed=1,kind='uniform',leg='#4a3a2c',eyeR=.055,nose=1.15,hands=('relax','relax'),brow=1.15); a.update(k); return Puppet(**a)
def fed(p,c='#17151a',band='#5a1418',w=.152,k=1.0,tilt=-.03):   # широкополая шляпа
    g=p.hat=empty((0,0,.0),p.head,(tilt,0,0)); M=mat(c,rough=.85); p.I(loft(srings([(.318,.02,.02),(.318,(w+.13)*k,.27*k,2),(.330,(w+.14)*k,.28*k,2),(.338,w+.02,.165,2.1),(.40,w+.012,.158,2.2),(.50,w-.012,.130,2.2),(.525,w-.06,.08,2),(.512,.02,.02)],3),M,g,seg=36),1); cyl(w+.021,.04,(0,0,.366),mat(band,rough=.7),g,seg=36).scale=(1,1.0,1); return g
def AXM(dark=True,ax=False,**k):   # Дровосек: чёрное пальто, шляпа, лицо в тени, блестят глаза
    a=dict(cloth='c_ax',sleeve='c_axs',skin='pale',hair='short',hc='#0c0a0a',seed=7,kind='dress',leg='#121014',eyeR=.050,fat=1.12,h=1.13,hands=('hold','hold'),line=.006); a.update(k); p=Puppet(**a); fed(p); gloves(p,GLV_); p.I(loft([(1.17,.150,.118,2.4),(1.25,.128,.112,2.3),(1.325,.140,.126,2.3),(1.330,.10,.09)],mat('#121116',rough=.9),p.body,seg=26),.8)
    if dark: shadehead(p); [setattr(e[0],'scale',(.92,.55,.92)) for e in p.eyes]
    return p
def shadehead(p):   # лицо — чистая тень: видны только глаза
    K=mat('#07070b',rough=.7,name='shade'); W=set(whites(p))
    for o in grp(p.head):
        if o.type in('MESH','CURVE') and o not in W and o.data.materials and not any(o in grp(e[1]) for e in p.eyes) and not (p.hat and o in grp(p.hat)): o.data.materials[0]=K
    for o in grp(p.neckb):
        if o.type=='MESH' and o.parent==p.neckb: o.data.materials[0]=K
def shut(p,on):   # закрытые глаза: прячем зрачки, чтобы блик не торчал сквозь веко
    for e in p.eyes: [setattr(o,'hide_render',bool(on)) for o in grp(e[1])]
def grip(a,p,i,rot,off,s=1): a.rotation_euler=rot; a.location=(p.R if i else p.L)+V((0,-.035,-.03))-Euler(rot).to_matrix()@V((0,0,off*s))   # топор в кисти (в осях body)
def glint(p,k=2.2):   # глаза чуть светятся
    w=emat('#fff3d6',k); [setm(o,w) for o in whites(p)]
def whites(p): W=mat('#f3eee2',rough=.35,emit=.05,ecol='#f3eee2'); return [o for e in p.eyes for o in e[0].children if o.type=='MESH' and o.data.materials[0]==W]
def sheet(tex,w,h,loc,rot=(0,0,0),parent=None): return plane(w,h,loc,mat('#e6dfca',tex=tex,rough=.95),rot,parent)
def COP(i=0,**k): a=dict(cloth='c_cop',sleeve='c_cops',skin=('light','tan','pale')[i%3],hair='short',hc=('#6a3a1c','#1c1512','#a8602a')[i%3],beard=('big','mustache',None)[i%3],seed=11+i,leg='#1c2440',fat=(1.2,.95,1.05)[i%3],nose=(1.4,1.1,.9)[i%3],eyeR=.056,hands=('point','relax')); a.update(k); p=Puppet(**a); bobby(p); disc(.034,(.10,-.142*a['fat'],1.09),BRS(),p.body); return p
def bobby(p): g=p.hat=empty((0,0,0),p.head); p.I(loft(srings([(.315,.02,.02),(.315,.20,.20),(.327,.205,.205),(.34,.172,.166),(.42,.168,.160),(.50,.12,.11),(.525,.03,.03)],3),mat('#1b2848',rough=.8),g,seg=30),.9); o=disc(.036,(0,-.172,.40),BRS(),g)
def JZ(i=0,**k): a=dict(cloth=('c_jz1','c_jz2')[i%2],sleeve=('c_jz1s','c_jz2s')[i%2],skin=('d1','d2','tan')[i%3],hair='short',hc='#120d0b',seed=14+i,kind='uniform',leg='#241c1c',eyeR=.056,hands=('hold','hold')); a.update(k); p=Puppet(**a); flatcap(p,('#7a2a26','#2a4a3c','#4a3a24')[i%3]) if k.get('cap',1) and i!=1 else None; return p
def BAB(**k): a=dict(cloth='c_wife',skin='pale',hair='bun',hc='#b8b2a8',woman=True,old=True,seed=19,kind='dress',hands=('hold','hold'),eyeR=.056); a.update(k); p=Puppet(**a); return p
def trumpet(par=None): g=empty((0,0,0),par); B=BRS(); IK(loft(srings([(0,.014,.014),(.02,.010,.010),(.36,.013,.013),(.46,.030,.030),(.52,.075,.075),(.535,.095,.095)],4),B,g,rot=(pi/2,0,0),seg=28,cap=False),.004); IK(tube([(0,-.10,-.0),(0,-.09,-.075),(0,-.34,-.075),(0,-.36,0)],.011,B,g,smooth=True),.003); [IK(cyl(.013,.11,(0,-.18-.035*i,-.02),B,g,seg=10),.003) for i in range(3)]; return g   # раструб к -Y
def pot(par=None,r=.13): g=empty((0,0,0),par); M=mat('#9aa2ac',rough=.3,metal=.6); IK(loft([(0,r*.94,r*.94),(.015,r,r),(.15,r,r)],M,g,seg=28,cap=True),.005); IK(tube([(r,0,.12),(r+.18,0,.13)],.013,mat('#1a1614',rough=.5),g),.004); return g
def ladle(par=None): g=empty((0,0,0),par); IK(tube([(0,0,0),(0,0,.32)],.010,WD('#c08a50'),g),.004); IK(sph(.045,(0,0,.34),WD('#c08a50'),g,(1,.5,1.2),14),.004); return g
# ---------------------------------------------------------------- места
def bwall(tex,h,holes,x0,x1,y,uv=.5,par=None):   # стена с проёмами [(xa,xb,za,zb)]
    W=mat(tex=tex,rough=.95,bump=.12); xs=sorted({x0,x1}|{a for q in holes for a in q[:2]})
    for a,b in zip(xs,xs[1:]):
        zs=[(0,h)]
        for (c,d,e,f) in holes:
            if a>=c-1e-6 and b<=d+1e-6: zs=[(0,e),(f,h)]
        for e,f in zs:
            if f-e>.001: obj('w',mesh([(a,0,e),(b,0,e),(b,0,f),(a,0,f)],[(0,1,2,3)],[[(p*uv+.5,q*uv+.5) for p,q in((a,e),(b,e),(b,f),(a,f))]]),W,par,(0,y,0))
def casing(x0,x1,z0,z1,y,par=None,c='#5a3420',sill=True):
    M=WD(c); [IK(box((.10,.16,z1-z0+.1),(x,y,(z0+z1)/2),M,.01,parent=par),.005) for x in(x0-.03,x1+.03)]; IK(box((x1-x0+.26,.18,.12),((x0+x1)/2,y,z1+.04),M,.012,parent=par),.005); sill and IK(box((x1-x0+.26,.24,.07),((x0+x1)/2,y-.02,z0-.03),M,.012,parent=par),.005)
class Parlor:   # гостиная: дверь в коридор слева, окно в центре, часы, граммофон справа, кресло
    def __init__(s,night=True,h=3,m=0,lampk=1,win=True,sh=True,moonk=1):
        s.night=night; sky('#1a1630' if night else '#ffe6c0',.35 if night else .8); fast(2,1,4); floor(5.6,5,mat(tex='parquet',rough=.35,bump=.15),(0,-.1,0),.55); bwall('wall_ax',2.9,[(-1.95,-1.05,0,2.12),(-.28,.62,.95,2.25)],-2.8,2.8,2.0)
        W=mat(tex='wall_ax',rough=.95,bump=.12); [box((.1,5,2.9),(x,-.3,1.45),W,0,uv=.5) for x in(-2.65,2.65)]; box((5.6,5,.1),(0,-.3,2.95),mat(tex='plaster',rough=1,tint='#a89880'),0,uv=.4); casing(-1.95,-1.05,0,2.12,2.0,sill=False); casing(-.28,.62,.95,2.25,2.0)
        IK(box((5.4,.05,.80),(0,2.0,.40),WD('#7a4628'),.004),.004) if 0 else None; box((3.6,.03,.14),(1.0,1.985,.07),WD('#5a3420'),.006); plane(1.5,1.7,(.17,2.75,1.65),emat('#ffffff',1.5 if night else 2.0,tex='win_no' if night else 'win_mo')); F=WD('#c9b08a'); box((.045,.05,1.3),(.17,2.0,1.6),F,.004); box((.9,.05,.04),(.17,2.0,1.78),F,.004)
        for sd in(-1,1): curtain_(.17+sd*.53,1.93,.9,.30,1.52,sd)
        # коридор
        s.cor=empty(); K=mat(tex='wall_kt',rough=.95,tint='#6a7a7a'); [box((.08,3.4,2.6),(x,3.75,1.3),K,0,uv=.5) for x in(-2.15,-.85)]; floor(1.4,3.4,mat(tex='parquet',rough=.4),(-1.5,3.75,.0),.55); box((1.4,.08,2.6),(-1.5,5.4,1.3),K,0,uv=.5)
        s.cl,s.setc=wclock(None,(1.38,1.95,2.12),.21,h,m); IK(cyl(.03,.62,(1.25,1.25,.31),WD('#6a3a20'),seg=12,bev=0),.004); IK(cyl(.40,.045,(1.25,1.25,.64),WD('#8a4c2a'),seg=36,bev=.01),.006); IK(cyl(.24,.04,(1.25,1.25,.03),WD('#6a3a20'),r2=.10,seg=24),.005); s.G=Gram((1.25,1.22,.665),-.12); s.ch=armchair((-.02,.28,0),0.0); blanket(2.6,1.7,(.1,-.3,.012),'carpet')
        frame('port_an' if 0 else 'np1',.34,.45,(2.1,1.96,1.62),k=0) if 0 else None
        # торшер
        g=s.lamp=empty((-2.28,1.35,0)); IK(cyl(.14,.03,(0,0,.015),BRS(),g,seg=24),.005); IK(cyl(.014,1.5,(0,0,.76),BRS(),g,seg=10),.004); s.sh=emat('#ffb25a',(2.0 if night else .5)*lampk+.02).copy(); IK(loft([(1.40,.20,.20),(1.70,.11,.11)],s.sh,g,seg=28,cap=False),.006)
        s.L=[light('POINT',(-.86,1.25,1.72),62*lampk,'#ffa04a',.16),light('AREA',(-1.3,-2.3,2.5),52 if night else 60,'#ffb878' if night else '#ffe2b8',1.3,(.2,.6,.9)),light('AREA',(2.2,-1.4,2.3),16 if night else 24,'#6f8cff' if night else '#ffd8a8',1.1,(.6,.8,1)),light('AREA',(.17,2.4,1.9),(36 if night else 150)*moonk,'#7f9dff' if night else '#ffe0a8',.7,(.3,.2,.5))]; s.E=[l.data.energy for l in s.L]
        s.cor_l=light('AREA',(-1.5,4.9,2.2),10 if night else 40,'#6f8cff' if night else '#ffe0b0',.6,(-1.5,2,.6))
    def dim(s,k,all_=True): 
        for i,(l,e) in enumerate(zip(s.L,s.E)): l.data.energy=e*(k if all_ or i==0 else 1)
        s.sh.node_tree.nodes['EM'].inputs[1].default_value=2.0*k+.02
def curtain_(x,y,z,w,h,sd,c='#5c2434'): vs=[];fs=[]; N=36;R_=8; [vs.append((x+(i/N-.5)*w*(1-.25*math.sin(j/R_*pi)),y+.035*math.sin(i/N*5*2*pi),z+h*(1-j/R_))) for j in range(R_+1) for i in range(N+1)]; [fs.append((j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i)) for j in range(R_) for i in range(N)]; o=obj('cu',mesh(vs,fs),mat(c,rough=.95,sheen=.3)); return IK(o,.004)
class Kitchen:   # кухня: плита, топор у плиты, дверь на улицу с филёнками; нижняя левая вылетает
    def __init__(s,ax=True,night=True,hole=False,lampk=1):
        sky('#141a30',.35); fast(2,1,4); floor(4.6,5,mat(tex='tiles_ch',rough=.22,bump=.1),(0,0,0),.55); bwall('wall_kt',2.8,[(-.52,.40,0,2.10)],-2.3,2.3,1.8); K=mat(tex='wall_kt',rough=.95); [box((.1,5,2.8),(x,-.6,1.4),K,0,uv=.5) for x in(-2.0,2.0)]; box((4.6,5,.1),(0,-.6,2.85),mat(tex='plaster',rough=1,tint='#8a8878'),0,uv=.4); casing(-.52,.40,0,2.10,1.8,c='#4a3a2c',sill=False)
        s.door=empty((-.06,1.80,0)); D_=mat('#7f9a7a',rough=.7,tex='wood_dark',tint='#a8c49a',bump=.3); D2_=mat('#6a8466',rough=.7); [IK(box((.12,.06,2.06),(x,0,1.04),D_,.006,parent=s.door),.004) for x in(-.39,0,.39)]; [IK(box((.90,.058,z1-z0),(0,0,(z0+z1)/2),D_,.006,parent=s.door),.004) for z0,z1 in((.01,.22),(.98,1.16),(1.94,2.07))]; s.p=[]
        for x in(-.195,.195):
            for z0,z1 in((.22,.98),(1.16,1.94)): q=empty((x,0,(z0+z1)/2),s.door); IK(box((.29,.024,z1-z0+.02),(0,0,0),D2_,.004,parent=q),.003); IK(box((.20,.034,z1-z0-.12),(0,0,0),D2_,.012,parent=q),.003); s.p.append(q)
        IK(sph(.035,(.39,-.06,1.07),BRS(),s.door),.004); s.pan=s.p[0]; hole and setattr(s.pan,'location',(99,0,0)); plane(4,4,(0,3.8,1.4),emat('#2c4478',.9)); 
        # плита
        g=empty((1.30,1.32,0)); I_=mat('#3a3438',rough=.45,metal=.3); IK(box((.95,.66,.62),(0,0,.45),I_,.03,parent=g),.008); IK(box((1.04,.74,.06),(0,0,.80),I_,.015,parent=g),.008); [IK(cyl(.035,.16,(x,y,.08),I_,g,r2=.05,seg=10),.004) for x in(-.4,.4) for y in(-.25,.25)]; IK(box((.36,.03,.26),(-.18,-.335,.48),mat('#2a2428',rough=.5),.01,parent=g),.005); plane(.26,.12,(-.18,-.353,.50),emat('#ff7a20',4 if night else .1),parent=g); [box((.012,.012,.13),(-.29+.055*i,-.357,.50),I_,0,parent=g) for i in range(5)]; IK(cyl(.09,1.9,(.28,.18,1.78),I_,g,seg=20),.006); pt=pot(g,.13); pt.location=(-.22,.0,.83); s.fire=light('POINT',(1.12,.80,.50),16 if night else 0,'#ff7a28',.08)
        s.axe=axe(None,(.60,1.42,.0),(-.16,.05,pi*.5+.35),1.25) if ax else None
        g=empty((-1.45,1.45,0)); T_=WD('#8a5230'); IK(box((.8,.6,.05),(0,0,.76),T_,.01,parent=g),.006); [IK(box((.05,.05,.74),(x,y,.37),T_,.006,parent=g),.004) for x in(-.35,.35) for y in(-.25,.25)]; [IK(loft(srings([(0,.05,.05),(.02,.07,.07),(.12,.075,.075),(.16,.04,.04),(.19,.045,.045)],2),mat(c,rough=.4),g,(x,.05,.785),seg=16),.004) for x,c in((-.2,'#a84a3a'),(0,'#d8c8a0'),(.2,'#4a6a8a'))]; [IK(box((.9,.18,.03),(-1.40,1.70,z),T_,.006),.004) for z in(1.55,)]; [disc(.10,(-1.7+.24*i,1.70,1.68),mat('#e8e0cc',rough=.4)) for i in range(3)]
        s.L=[light('AREA',(-1.0,-1.8,2.4),40*lampk,'#7f9dff',1.2,(.1,1.2,.9)),light('AREA',(-.06,3.0,2.2),70,'#8fb0ff',.8,(0,1.2,.4)),light('POINT',(.3,-.2,2.35),30*lampk,'#ffa650',.15)]
# ---------------------------------------------------------------- капсулы
def caps9():
    P={}
    p=Puppet('c_ax','pale',sleeve='c_axs',hair='slick',hc='#15100e',beard='mustache',seed=1,kind='dress',brow=1.3,hands=('fist','relax')); H=empty((0,0,0),p.head); M=mat('#17151c',rough=.5); IK(loft([(.318,.255,.25),(.334,.262,.257),(.340,.165,.16),(.62,.172,.166),(.632,.16,.155)],M,H,seg=36),.006); cyl(.170,.05,(0,0,.375),mat('#8a1a1e',rough=.6),H,seg=36); IK(torus(.105,.05,(0,-.01,1.27),mat('#8a1a1e',rough=.9),p.body),.005); P['jr']=p
    p=Puppet('c_zo','pale',seed=2,kind='uniform',leg='#17161a',hands=('fist','fist'),sleeve='c_axs'); HK=mat('#121116',rough=.8); IK(loft([(-.07,.19,.16,4),(.0,.185,.17,5),(.40,.185,.17,5),(.46,.17,.155,5),(.468,.10,.09,4)],HK,p.head,seg=36),.006); [IK(torus(.056,.011,(s*.066,-.172,.235),mat('#3a383c',rough=.3,metal=.5),p.head,(pi/2,0,0)),.003) for s in(-1,1)]; [disc(.050,(s*.066,-.175,.235),mat('#e9e2d2',rough=.3,emit=.3),p.head) for s in(-1,1)]; [disc(.018,(s*.066,-.178,.235),mat('#0a0808'),p.head) for s in(-1,1)]; P['zo']=p
    p=Puppet('c_ho','light',sleeve='c_hos',hair='short',hc='#4a2a16',beard='big',seed=3,brow=1.3,collar='#ece4d2'); H=empty((0,0,0),p.head); IK(loft(srings([(.318,.02,.02),(.318,.225,.225),(.335,.232,.232),(.342,.17,.163),(.42,.168,.160),(.49,.11,.10),(.505,.02,.02)],3),mat('#2a211c',rough=.7),H,seg=32),.006); P['ho']=p
    p=Puppet('c_la','tan',sleeve='c_las',hair='bald',hc='#1c1412',beard='mustache',seed=4,brow=1.6,collar='#ece4d2'); beardmesh(p.head,p,'#1c1412',.24); P['la']=p
    for k,p in P.items(): p.look(0,0,.22,0,0,.6); p.face(smile=-.3); p.solve()
    out={k:group(p.root) for k,p in P.items()}; K=mat('#050406',rough=.9)
    for i in(0,1):
        p=Puppet('c_ax','tan',hair='short',seed=8+i,line=.004,detail=False,kind=('coat','dress')[i]); (fed(p) if i else None)
        for o in grp(p.root):
            if o.type in('MESH','CURVE'): [o.data.materials.__setitem__(j,K) for j in range(len(o.data.materials))]
        w=emat('#ffffff',3); [sph(.016,(s*.056,-.16,.245),w,p.head,seg=10) for s in(-1,1)]; p.solve(); out['q%d'%(i+1)]=group(p.root)
    return out
