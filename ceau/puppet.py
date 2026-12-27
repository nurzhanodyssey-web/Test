from kit import *
SK={'light':'skin_a','tan':'skin_b','pale':'skin_c'}
class Puppet:
    # лицом к -Y, рост ~1.75
    def __init__(p,cloth='c_coat',skin='light',hair='short',hc='#1c1512',hat=None,beard=None,brow=1,kind='coat',leg='#22222a',loc=(0,0,0),yaw=0,h=1.0,line=.0055,fat=1,glasses=False,hands=('open','open'),eyeR=.05,sleeve=None,woman=False,collar=None,nose=1,old=False,scarf=None,sash=False,seed=0,wrinkle=False,detail=True,headw=1):
        p.seed=seed; p.line=line; p.root=empty(loc); p.root.rotation_euler=(0,0,yaw); p.root.scale=(h,)*3; p.body=empty((0,0,0),p.root); p.woman=woman
        S=mat('#c99a78',tex=SK[skin],rough=.62,bump=.12); p.S=S; I=lambda o,k=1: ink(o,line*k) if line else o; C=mat(tex=cloth,rough=.9,bump=.25,name=cloth); p.C=C; p.I=I
        HM=mat('#b4aea4',rough=.75,sheen=.3) if hc=='tex' else mat(hc,rough=.62); dark=mat('#120d0c',rough=.6); p.HM=HM
        # торс
        f=fat; low=.44 if kind=='coat' else (.18 if kind=='dress' else .66); 
        R=[(low,.215*f,.15*f,3),(low+.03,.222*f,.158*f,3),(.74,.198*f,.142*f,3),(.92,.192*f,.135*f,2.8),(1.08,.215*f,.135*f,2.8),(1.18,.225*f,.125*f,2.7),(1.235,.17*f,.105*f,2.4),(1.262,.085,.075,2)]
        if woman: R=[(low,.225*f,.17*f,2.4),(low+.03,.23*f,.175*f,2.4),(.74,.182*f,.135*f,2.4),(.92,.15*f,.115*f,2.3),(1.08,.18*f,.125*f,2.4),(1.17,.19*f,.112*f,2.5),(1.225,.14*f,.095*f,2.3),(1.255,.075,.07,2)]
        p.torso=I(loft(R,C,p.body,seg=36)); p.torso.modifiers.new('ss','SUBSURF').levels=1; p.torso.modifiers.move(1,0); p.torso.modifiers[0].render_levels=1
        p.neckb=empty((0,0,1.24),p.body); I(cyl(.062,.13,(0,0,.02),S,p.neckb),.8)
        p.head=empty((0,0,.055),p.neckb); H=p.head
        if collar: 
            for s in(-1,1): I(prism([(0,0),(s*.085,.035),(s*.1,-.03),(s*.03,-.075)],.012,mat(collar,rough=.8),p.body,(s*.004,-.088,1.245),(-.35,0,0)),.8)
        # голова: вытянутый «брусок» со скруглением; z=0 подбородок, .40 макушка
        w=.152*headw; HR=[]
        for i in range(15):
            u=i/14; z=.41*u; k=(1-abs(2*u-1)**3.6)**(1/2.4) if 0<u<1 else .02; jaw=1+.05*math.sin((1-u)*pi)-.03*u; HR.append((z,w*k*jaw,.142*k,2.7))
        p.hm=I(loft(HR,S,H,seg=36),1.15)
        def front(z,x=0):
            u=z/.41; k=(1-abs(2*u-1)**3.6)**(1/2.4); rx=w*k*(1+.05*math.sin((1-u)*pi)-.03*u); return -.142*k*(1-abs(x/rx)**2.7)**(1/2.7)
        p.front=front
        for s in(-1,1): I(sph(.036,(s*(w+.004),.01,.205),S,H,(.45,.75,1.15),14),.8)
        # глаза
        p.eyes=[]; ez=.245; p.ez=ez; white=mat('#f3eee2',rough=.35,emit=.05,ecol='#f3eee2'); blk=mat('#050404',rough=.3)
        for s in(-1,1):
            ex=s*.056; e=empty((ex,front(ez,ex)-.002,ez),H); e.scale=(1,.55,1.06)
            I(sph(eyeR,(0,0,0),white,e,seg=22),.95)
            pu=empty((0,0,0),e); sph(eyeR*.46,(0,-eyeR*.80,0),blk,pu,(1,.5,1),14); sph(eyeR*.13,(-eyeR*.15,-eyeR*1.06,eyeR*.18),emat('#ffffff',1.3),pu,seg=8)
            lid=I(sph(eyeR*1.09,(0,0,0),S,e,seg=20,half=True),.7); lid.rotation_euler=(-.55,0,0)
            lo=I(sph(eyeR*1.07,(0,0,0),S,e,seg=20,half=True),.5); lo.rotation_euler=(pi+.95,0,0)
            br=I(tube([(-.045*s*-1 if 0 else x*s,-.0-abs(x)*.0,zz) for x,zz in((-.044,-.004),(-.015,.008),(.02,.009),(.05,-.004))],.0098*brow,HM if hair!='scarf' else dark,H,(ex,front(ez+.075,ex)-.006,ez+.078),taper=lambda u:.75+.5*math.sin(u*pi)),.6)
            p.eyes.append((e,pu,lid,lo,br))
            if old or wrinkle:
                for k in range(2): tube([(x*s,-.002,-.055-.012*k-.012*math.sin((x+.035)/.07*pi)) for x in(-.035,-.015,.005,.025,.04)],.0016,dark,H,(ex,front(ez-.06,ex)-.002,ez))
        nz_=.0; p.nose=I(loft([(-.028*nose,.021*nose,.012,2),(-.02*nose,.03*nose,.026*nose,2),(0,.026*nose,.03*nose,2,0,-.002),(.03*nose,.016*nose,.018*nose,2),(.055*nose,.009,.008,2)],S,H,(0,front(.185)-.006,.19),seg=18),.8); p.nose.modifiers.new('s','SUBSURF').render_levels=1; p.nose.modifiers.move(1,0)
        if detail:
            for s in(-1,1): tube([(s*(.034+.02*math.sin(k/4*pi*.7)),front(.17-.018*k,s*.045)-.0015,.172-.018*k) for k in range(5)],.0014,mat('#5a3423',rough=1),H,taper=lambda u:.4+math.sin(u*pi))
        # рот
        p.mz=.103; p.mouth=tube([(0,0,0)]*9,.0042,dark,H); p.mop=sph(.03,(0,front(p.mz)-.0,p.mz),mat('#2a0b0b',rough=.5),H,(.9,.25,.02),16); p.teeth=box((.036,.01,.009),(0,front(p.mz)-.008,p.mz+.006),mat('#e8e2d0'),.003,parent=H); p.mus=None; p.face()
        if beard=='mustache' or beard=='big':
            k=1.35 if beard=='big' else 1; I(prism([(-.058*k,-.022*k),(-.05*k,.004),(-.02,.017*k),(0,.012),(.02,.017*k),(.05*k,.004),(.058*k,-.022*k),(.03,-.012*k),(0,-.008),(-.03,-.012*k)],.026,HM,H,(0,front(.135)-.006,.134),bevel=.004),.8)
        if beard=='stubble': pass
        p.hairdo(hair,HM,w,I,seed)
        p.puthat(hat,w,I)
        if glasses:
            g=mat('#1a1512',rough=.4); 
            for s in(-1,1): torus(.056,.0045,(s*.06,front(ez)-.045,ez-.004),g,H,(pi/2,0,0)); tube([(s*.116,front(ez)-.045,ez),(s*(w+.012),-.02,ez+.004),(s*(w+.01),.03,ez)],.0035,g,H)
            tube([(-.006,front(ez)-.047,ez),(.006,front(ez)-.047,ez)],.004,g,H)
        if scarf: 
            sm=mat(tex=scarf,rough=.95,bump=.3) if scarf.startswith('t_') else mat(scarf,rough=.95)
            I(torus(.088,.036,(0,-.005,1.262),sm,p.body)); I(box((.075,.03,.3),(.055,-.142,1.12),sm,.012,(.12,0,.06),p.body))
        if sash:   # трёхцветная лента через плечо
            for k,c in enumerate(('#1d3f94','#e3b521','#b81f26')):
                pts=[]
                for q in range(13):
                    u=q/12; z=1.225-.42*u; x=-.15+.31*u; rx=.215*f; ry=.138*f; yy=-ry*(1-min(.98,abs(x/rx))**2.8)**(1/2.8)-.006; pts.append((x+.02*(k-1),yy,z+.018*(k-1)))
                tube(pts,.011,mat(c,rough=.6),p.body)
        # руки
        SL=C if not sleeve else mat(tex=sleeve,rough=.9) if sleeve.startswith('c_') else mat(sleeve,rough=.9); sw=.178 if woman else .212; p.sh=[V((-sw*f,0,1.165)),V((sw*f,0,1.165))]; p.la,p.lb=.27,.25; p.arm=[]
        for i,s in enumerate((-1,1)):
            k=.86 if woman else 1; U=I(loft([(.03,.03*k,.03*k,2),(.012,.056*k,.056*k,2),(-.04,.06*k,.06*k,2),(-.14,.053*k,.053*k,2),(-p.la-.01,.049*k,.049*k,2),(-p.la-.035,.028*k,.028*k,2)],SL,p.body,seg=20)); F=I(loft([(.03,.026*k,.026*k,2),(.01,.048*k,.048*k,2),(-.1,.047*k,.047*k,2),(-p.lb+.03,.044*k,.044*k,2),(-p.lb+.012,.046*k,.046*k,2),(-p.lb+.008,.03*k,.03*k,2)],SL,p.body,seg=20))
            hd=hand(S,s,hands[i],I); hd.parent=F; hd.location=(0,0,-p.lb+.005); p.arm.append([U,F,hd])
        # ноги
        p.legs=[]; LM=mat(leg,rough=.9) if not woman else mat(leg,rough=.7); SH=mat('#15100e',rough=.35)
        for s in(-1,1):
            A=I(loft([(.02,.03,.03),(0,.066,.066,2.2),(-.36,.056,.058,2.2),(-.385,.03,.03)],LM,p.root,seg=16)); B=I(loft([(.02,.03,.03),(0,.055,.057,2.2),(-.33,.05,.052,2.2),(-.34,.03,.03)],LM,p.root,seg=16)); ft=I(loft([(0,.045,.1,2.6),(.02,.05,.108,2.6),(.055,.042,.075,2.2,0,.02),(.075,.03,.04,2,0,.04)],SH,p.root,seg=18)); p.legs.append((A,B,ft))
        p.L=V((-.27*f,-.06,.72)); p.R=V((.27*f,-.06,.72)); p.eh=[V((-.5,.6,-.4)),V((.5,.6,-.4))]; p.hr=[None,None]; p.stand(); p.pose()
    def hairdo(p,hair,HM,w,I,seed):
        H=p.head; r=random.Random(seed+5)
        if hair in('short','grey','bun','slick','flat'):
            R=[(.245,w+.012,.10,2.7,0,.052),(.30,w+.014,.115,2.7,0,.04),(.345,w+.012,.142,2.6,0,.012),(.385,w*.93,.132,2.5,0,.008),(.418,w*.66,.095,2.2,0,.008),(.428,w*.25,.04,2,0,.008)]
            I(loft([(.13,w*.86,.06,2.4,0,.088),(.18,w+.006,.085,2.6,0,.068)]+R,HM,H,seg=32))
            for s in(-1,1): I(box((.022,.045,.075),(s*(w+.002),-.035,.262),HM,.008,parent=H),.6)
            if hair=='short':
                for i in range(7):
                    x=-w*.86+i*w*.287; I(loft([(-.03,.004,.004),(-.012,.018,.012),(.02,.026,.02),(.045,.02,.02)],HM,H,(x,p.front(.345,min(.13,abs(x)))+.0,.352),(.0,r.uniform(-.25,.25),0),seg=10),.6)
            if hair=='slick':
                for i in range(9):
                    x=-w*.92+i*w*.23; a=[(x,p.front(.35,min(.12,abs(x)))-.004,.345+.01*(i%2)),(x*1.02,-.10,.405),(x*.95,-.02,.432+.008*(i%3)),(x*.9,.07,.415),(x*.85,.13,.35)]; I(tube(a,.021,HM,H,smooth=True,taper=lambda u:.75+.4*math.sin(u*pi)),.6)
            if hair=='grey':   # пышная седая волна, зачёсанная назад и набок
                I(loft([(.335,w*.98,.135,2.5,0,.012),(.36,w+.014,.158,2.5,0,.004),(.395,w+.016,.158,2.3,0,.006),(.43,w*.86,.128,2.1,0,.012),(.452,w*.5,.08,2,0,.016),(.458,.02,.02,2,0,.016)],HM,H,seg=36)).modifiers.new('ss','SUBSURF').render_levels=1
                for i in range(6):
                    v=i/5; x=-.128+.236*v; z=.350+.012*math.sin(v*pi); a=[(x,p.front(.34,min(.13,abs(x)))+.002,z-.004),(x+.016,p.front(.36,min(.12,abs(x)))-.008,z+.030),(x+.044,-.085,z+.066+.012*math.sin(v*pi)),(x*.9+.058,.0,z+.086+.014*math.sin(v*pi)),(x*.85+.05,.09,z+.058)]; I(tube(a,.033,HM,H,smooth=True,taper=lambda u:.62+.5*math.sin(min(1,u*1.2)*pi*.9)),.45)
                for s in(-1,1): I(tube([(s*(w+.004),-.075,.30),(s*(w+.016),-.01,.335),(s*(w+.012),.07,.33),(s*w*.9,.12,.27)],.020,HM,H,smooth=True),.45)
        if hair=='bun':
            I(sph(.07,(0,.13,.36),HM,H)); 
            for s in(-1,1): I(tube([(0,-.128,.385),(s*.07,-.142,.345),(s*.125,-.105,.29),(s*.158,-.03,.24)],.02,HM,H,smooth=True),.6)
        if hair=='bald':
            for s in(-1,1): I(loft([(.15,.02,.06,2.2),(.2,.03,.085,2.2),(.27,.024,.07,2.2),(.29,.01,.03,2)],HM,H,(s*(w-.004),.045,0),seg=14),.7)
            I(loft([(.15,w*.8,.03),(.2,w*.9,.04),(.27,w*.85,.03)],HM,H,(0,.12,0),seg=16),.7)
    def puthat(p,hat,w,I):
        H=p.head; p.hat=None
        if not hat: return
        g=p.hat=empty((0,0,0),H)
        if hat=='militia' or hat=='officer':
            c=mat(tex='c_mil',rough=.9) if hat=='militia' else mat('#4a4632',rough=.9); I(loft([(.33,w+.016,.155,2.4),(.375,w+.018,.158,2.4),(.40,w+.07,.21,2.1,0,-.012),(.425,w+.085,.225,2.1,0,-.016),(.455,w+.02,.16,2,0,-.0),(.462,.03,.03)],c,g,seg=32)); I(cyl(w+.0185,.03,(0,0,.352),mat('#8a1a1e' if hat=='militia' else '#231d14',rough=.7),g,seg=32),.5).scale=(1,.93,1)
            I(prism([(-.11,.0),(-.07,-.05),(0,-.065),(.07,-.05),(.11,0)],.012,mat('#0c0a0a',rough=.18),g,(0,-.165,.335),(-1.05,0,0),bevel=.003)); I(sph(.02,(0,-.178,.392),mat('#d9a92c',rough=.3,metal=.9),g,(1,.5,1.1),12),.5)
        if hat=='fedora':
            c=mat('#2a2723',rough=.9); I(loft([(.345,w+.09,.235,2),(.352,w+.1,.245,2),(.36,w+.01,.155,2.1),(.44,w-.01,.135,2.1),(.475,w-.045,.10,2),(.47,.02,.02)],c,g,seg=32)); cyl(w+.013,.028,(0,0,.372),mat('#0f0d0c'),g).scale=(1,.95,1)
        if hat=='ushanka':
            c=mat('#4b3a2b',tex='fur',rough=1,bump=.8); I(loft([(.31,w+.03,.17,2.4),(.33,w+.045,.185,2.4),(.40,w+.045,.185,2.4),(.425,w+.02,.16,2.3),(.47,w-.03,.12,2),(.478,.02,.02)],c,g,seg=28)); I(box((.2,.035,.085),(0,-.168,.375),c,.02,(-.08,0,0),g))
            for s in(-1,1): I(box((.035,.11,.2),(s*(w+.022),.01,.225),c,.018,(0,s*.05,0),g))
        if hat=='beanie': c=mat('#5b2f2c',tex='t_knit',rough=1,bump=.5); I(loft([(.31,w+.014,.15,2.4),(.315,w+.022,.16,2.4),(.36,w+.022,.16,2.4),(.365,w+.012,.15,2.4),(.43,w-.03,.12,2.1),(.47,.05,.05)],c,g,seg=28)); 
        if hat=='kerchief':
            c=mat(tex='t_flower',rough=.9,bump=.2); I(loft([(-.01,w*.72,.10,2.3,0,.045),(.06,w+.018,.13,2.5,0,.04),(.16,w+.026,.138,2.6,0,.03),(.25,w+.026,.138,2.6,0,.022),(.31,w+.024,.15,2.5,0,.01),(.37,w+.012,.155,2.4),(.42,w-.03,.115,2.2),(.445,.03,.03)],c,g,seg=30)); I(sph(.03,(0,-.09,-.012),c,g,(1.2,.8,.8),12)); 
            for s in(-1,1): I(prism([(0,0),(s*.06,-.05),(s*.03,-.1)],.014,c,g,(0,-.098,-.015)),.7)
        if hat=='cap': c=mat('#3d3a34',rough=1); I(loft([(.33,w+.014,.152,2.4),(.36,w+.03,.17,2.2,0,-.01),(.405,w+.035,.175,2.1,0,-.012),(.435,w-.03,.12,2)],c,g,seg=26)); I(prism([(-.1,.0),(-.06,-.045),(0,-.055),(.06,-.045),(.1,0)],.012,c,g,(0,-.158,.34),(-1.15,0,0),bevel=.003))
    # ---- управление ----
    def face(p,smile=0,open=0,w=1,z=0):
        W=.042*w; pts=[]
        for i in range(9):
            u=i/4-1; x=u*W; zz=p.mz+z+smile*.016*(u*u-.35)-open*.0; pts.append((x,p.front(max(.03,zz),x)-.003,zz))
        setpts(p.mouth,pts); p.mop.scale=(.9*w,.3,max(.001,open*.75)); p.mop.location.z=p.mz-open*.008; p.mop.hide_render=open<.05; p.teeth.hide_render=open<.25; p.mouth.hide_render=open>.3
    def look(p,x=0,y=0,lid=.0,low=0,brow=0,anger=0):
        # x>0 — вправо для зрителя; lid 0..1 веко; brow подъём; anger наклон
        for i,(e,pu,L,lo,br) in enumerate(p.eyes):
            s=-1 if i==0 else 1; pu.rotation_euler=(-y*.6*-1*-1,0,x*.62); L.rotation_euler=(-.55+lid*1.35,0,0); lo.rotation_euler=(pi+.95-low*.5,0,0); br.location.z=p.ez+.078+brow*.02-abs(anger)*.004; br.rotation_euler=(0,s*anger*-.38*-1,0)
    def pose(p,yaw=0,pitch=0,roll=0,lean=0,side=0,twist=0,dz=0):
        p.head.rotation_euler=(pitch,roll,yaw); p.body.rotation_euler=(lean,side,twist); p.body.location.z=dz; p.solve()
    def solve(p):
        for i,h in enumerate((p.L,p.R)):
            S=p.sh[i]; h=V(h); d=h-S; L=min(d.length,(p.la+p.lb)*.999); d=d.normalized()*L; H=S+d; a=(p.la**2-p.lb**2+L*L)/(2*L); hh=math.sqrt(max(0,p.la**2-a*a)); e=p.eh[i]; e=(e-d.normalized()*e.dot(d.normalized())); e=e.normalized() if e.length>1e-4 else V((0,1,0)); E=S+d.normalized()*a+e*hh
            aim(p.arm[i][0],S,E); aim(p.arm[i][1],E,H)
            if p.hr[i] is not None: p.arm[i][2].rotation_euler=p.hr[i]
    def stand(p,lx=.0,ly=0,rx=0,ry=0,lz=0,rz=0,hip=.76,w=.095):
        for (A,B,ft),s,y,z,x in((p.legs[0],-1,ly,lz,lx),(p.legs[1],1,ry,rz,rx)):
            a=V((s*w,0,hip)); f=V((s*w+x,y,z+.07)); d=f-a; L=min(d.length,.70); d=d.normalized()*L; m=a+d*.5; b=math.sqrt(max(0,.36**2-(L/2)**2)); k=m+V((0,-1,0))*b; aim(A,a,k); aim(B,k,a+d); ft.location=(f.x,f.y-.03,z); ft.rotation_euler=(-z*2.2,0,0)
    def walk(p,ph,amp=.2,arms=True):
        # ph в шагах; возвращает подскок
        def foot(q): q%=1; return (-amp+2*amp*(q/.55),0) if q<.55 else (amp-2*amp*ss((q-.55)/.45),.09*math.sin((q-.55)/.45*pi))
        l=foot(ph); r=foot(ph+.5); bob=.018*math.cos(ph*4*pi); p.stand(ly=l[0],lz=l[1],ry=r[0],rz=r[1],hip=.76+bob); p.body.location.z=bob
        if arms: p.L=V((-.27,-l[0]*-1.0*-.9-.04,.74)); p.R=V((.27,-r[0]*-1.0*-.9-.04,.74))
        return bob
    def sit(p,h=.45):   # колени вперёд, h — высота сиденья
        p.body.location.z=h-.66; 
        for (A,B,ft),s in zip(p.legs,(-1,1)):
            a=V((s*.1,0,h+.08)); k=V((s*.12,-.36,h+.06)); f=V((s*.12,-.36,.07)); aim(A,a,k); aim(B,k,f); ft.location=(f.x,f.y-.03,0); ft.rotation_euler=(0,0,0)
        p.sitz=h-.66
    def live(p,t,look=(0,0),lid=.12,blink=True,k=1,brow=0,anger=0,yaw=0,pitch=0,roll=0,lean=0,side=0,twist=0,dz=None,low=0):
        # дыхание, микроповороты, моргание, саккады
        s=p.seed; b=0
        if blink:
            per=1.7+.5*((s*37)%5)/5; q=(t+s*.63)%per; b=max(0,1-abs(q-.09)/.075) if q<.18 else 0
        sx=round(nz(math.floor(t*1.3+s)*1.7,s)*3)/3*.12; p.look(look[0]+sx*k,look[1]+nz(t*.7,s+3)*.05,max(lid,b),low,brow+nz(t*.9,s+8)*.12*k,anger)
        p.torso.scale=(1+.006*math.sin(t*2.6+s),1+.016*math.sin(t*2.6+s),1)
        if dz is None: dz=getattr(p,'sitz',p.body.location.z)
        p.pose(yaw+nz(t*.55,s)*.07*k,pitch+nz(t*.6,s+1)*.05*k+.012*math.sin(t*2.6+s),roll+nz(t*.45,s+2)*.05*k,lean+nz(t*.4,s+4)*.02*k,side+nz(t*.35,s+5)*.018*k,twist+nz(t*.3,s+6)*.03*k,dz)
def hand(S,side,kind='open',I=lambda o,k=1:o,scale=1,sleeve=None):
    # манекенная кисть: ладонь + пальцы из фаланг; пальцы вниз (-Z), ладонь к корпусу (x)
    g=empty(); g.scale=(scale,)*3
    if kind=='none': return g
    pal=I(loft([(0,.02,.022,2.4),(-.012,.024,.034,2.6),(-.05,.025,.044,2.8),(-.085,.021,.043,2.8),(-.094,.014,.036,2.4)],S,g,seg=16),.8)
    curl={'open':(.12,.18),'relax':(.35,.45),'fist':(1.45,1.5),'hold':(.95,1.0),'point':(1.45,1.5),'flat':(.02,.03),'type':(.55,.7)}[kind]
    for i in range(4):
        c0,c1=curl
        if kind=='point' and i==0: c0,c1=.02,.04
        if kind=='type': c0+=(i%2)*.12
        l1=.036*(1,1.08,1.02,.85)[i]; l2=l1*.85; y=-.031+i*.0205; sg=-side
        a=empty((0,y,-.088),g,(0,-sg*c0*-1,0)); f=lambda l,r:[(.004,r*.7,r*.7),(0,r,r),(-l*.5,r*.96,r*.96),(-l+.003,r*.9,r*.9),(-l-.003,r*.5,r*.5)]
        I(loft(f(l1,.0108),S,a,seg=10),.6); b=empty((0,0,-l1),a,(0,sg*c1,0)); I(loft(f(l2,.0098),S,b,seg=10),.6); I(sph(.0098,(0,0,-l2),S,b,seg=10),.6)
    t=empty((-side*.004,-.036,-.03),g,(.75 if kind in('open','flat','relax','type') else .35,side*(.25 if kind in('open','flat','relax','type') else .9),0)); I(loft([(.004,.009,.009),(0,.0135,.0135),(-.03,.012,.012),(-.036,.008,.008)],S,t,seg=10),.6); t2=empty((0,0,-.034),t,(0,-side*-.4,0)); I(loft([(.004,.009,.009),(0,.0118,.0118),(-.024,.0105,.0105),(-.032,.006,.006)],S,t2,seg=10),.6)
    return g
