# Планы серии «Домициан»
from dk import *
from meta import M as ML, ph, RS
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
_shot=shot
import puppet as _pp
_PP=set()
def spk():   # после всех правок плана: где веко опущено — блик спрятан
    for p in _PP:
        if p._spk: [setattr(o,'hide_render',True) for e in p.eyes for o in e[1].children if abs(o.location.x)>1e-5]
if not hasattr(_pp.Puppet,'_look0'):   # блик зрачка прячется под опущенным веком
    _pp.Puppet._look0=_pp.Puppet.look
    def _look(p,x=0,y=0,lid=.0,low=0,brow=0,anger=0):
        p._look0(x,y,lid,low,brow,anger); h=.55-1.35*lid<.12+.6*y; p._spk=h; _PP.add(p)
        for e in p.eyes: [setattr(o,'hide_render',h) for o in e[1].children if abs(o.location.x)>1e-5]
    _pp.Puppet.look=_look
def shot(f):   # у каждого плана — чистые настройки света
    def g():
        CEIL.clear(); NOFL[0]=0; _PP.clear(); u0=f()
        def u(t,k): u0(t,k); spk()
        return u
    g.__name__=f.__name__; return _shot(g)
P_=lambda n,s,e=0: ph(s,e)-T0[n]   # время фразы внутри плана
# ---------------------------------------------------------------- общие помощники
def rest(p,d=0): p.L=V((-.21,-.40+d,.785)); p.R=V((.21,-.40+d,.785)); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]
def side_(p): p.L=V((-.27,-.03,.75)); p.R=V((.27,-.03,.75))
def rimset(k=1,c='#8fa8ff',at=(0,2.4,3.4),tg=(0,0,1.1)): return light('AREA',at,130*k,c,1.6,tg)
def cam2(c,a,b,ta,tb,q,roll=0,sh=0,**k): z=V((0,0,sh)); c.look(V(a).lerp(V(b),q)+z,V(ta).lerp(V(tb),q)+z,roll,**k)
def eyeson(p,k):   # чёрная тень: глаза открываются 0..1
    p._lid=1-k
def shlive(p,t,look=(0,0),op=1,**k): p.live(t,look,1.02-.94*op if op<.98 else .08,blink=op>.98,k=.4,**k); [setattr(o,'hide_render',op<.03) for e in p.eyes for o in[q for q in grp(e[0]) if q!=e[4]]]
class Dine:   # твоё место в чёрной комнате: ты в центре, соседи по бокам, тени за спиной; стол и плита спереди
    def __init__(s,nb=(1,0),sh=True,slab='you',lp=11,wall=2.7,food=True,rim=1,lamp=True,sx=.0,st=True,back=0):
        s.fl=blackroom(8,12+back,4.0,wall-12-back); s.y=ME(); sitdown(s.y,.45,(0,0,0)); rest(s.y); s.P=place(slab,0,-.62,pi,1,True,1,lp,food,lamp); IK(box((.72,.62,.42),(0,.06,.21),BLK(.3),.03),.008)
        if not st: [setattr(o,'hide_render',True) for o in grp(s.P['st'])]
        s.G=[]; s.S=[]; s.Q=[s.P]
        if sh: q=SHD(True); q.root.location=(sx,.66,0); side_(q); s.S.append(q)
        for i,g in enumerate(nb):
            x=(-1,1)[i]*1.32; p=GU(g); sitdown(p,.45,(x,.22,0),(-1,1)[i]*-.18); rest(p); s.G.append(p); s.Q.append(place(('mark','luc')[i],x,-.40,pi-(-1,1)[i]*.18,1,True,3+i,lp*.8,food)); IK(box((.72,.62,.42),(x,.28,.21),BLK(.3),.03),.008)
            if sh: q=SHD(seed=322+i); q.root.location=(x*1.04,.92,0); side_(q); s.S.append(q)
        s.R=rimset(rim,at=(0,wall-.3,3.3),tg=(0,0,1.2)); s.F=light('AREA',(-1.2,-2.4,2.6),26,'#ffd9b0',1.0,(0,0,1.1))
    def flames(s,t,on=1): [q['F'].u(t,on) for q in s.Q if q['F']]
def table_for(y0=-.62): pass
# ================================================================ 1. КРЮЧОК
@shot
def s_hk1():   # лампы, белые глаза в темноте, ты за столом
    d=Dine((1,0),True); y=d.y; L=[]; c=Cam(33)
    for i in range(4):
        for s in(-1,1): q=place(('gai','kv','tit','pub')[i],s*(1.05+.12*i),-1.75-1.05*i,s*pi/2+pi,1,True,10+i*2+(s>0),6 if i<2 else 0); L.append(q)
    def u(t,k):
        d.flames(t); [q['F'].u(t) for q in L]; e=ss(t,.10,.30); y.live(t,(.34*math.sin(t*5.2)*(t<1.2),-.02),.0,blink=False,k=.3,brow=.9,yaw=.22*math.sin(t*4.4),pitch=.04); y.face(smile=-.4,w=.8,open=.08); rest(y)
        for i,p in enumerate(d.S): shlive(p,t,(0,-.12),pop(t,(.34,.62,.84)[i],(.34,.62,.84)[i]+.12,0),pitch=.12)
        for i,p in enumerate(d.G): p.live(t,((.3,-.3)[i],-.1),.02,k=.3,brow=.7); p.face(smile=-.5)
        q=glide(k); cam2(c,(-.10,-3.35,1.42),(.10,-1.78,1.30),(0,0,1.06),(.0,.12,1.24),q,.06*(1-q))
    return u
@shot
def s_hk2():   # через плечо: тёмный силуэт плиты, вдали глаза императора
    NOFL[0]=1
    d=Dine((1,0),False,wall=5.2,rim=.0,back=6); y=d.y; d.F.data.energy=3; E=DOM(); throne((0,-7.0,.30),pi); sitdown(E,.50,(0,-6.95,.30),pi); light('AREA',(0,-9,3.6),150,'#b8a0ff',1.4,(0,-7,1.2)); light('POINT',(0,-5.4,.6),26,'#ff9a50',.1); light('AREA',(1.5,2.6,2.7),12,'#9ab8ff',.8,(.4,0,1.2)); c=Cam(30)
    for i in range(3):
        for s in(-1,1): q=place(('gai','kv','tit')[i],s*1.75,-1.9-1.3*i,-s*pi/2,1,True,20+i*2+(s>0),5 if i<2 else 0); q['F'].u(.3*i)
    def u(t,k):
        d.flames(t); d.P['F'].u(t,.10+.05*math.sin(t*23)); y.live(t,(.2,-.4),.1,yaw=-.10,pitch=.30*ss(t,.0,.5),k=.3); rest(y,-.02); E.live(t,(0,0),.05,k=.2); E.smile(0); q=glide(k); cam2(c,(-.78,1.15,1.72),(-.62,.62,1.46),(-.02,-2.2,1.02),(-.14,-1.6,.98),q,.04-.05*q)
    return u
@shot
def s_hk3():   # вспышка огня: «ТЫ»
    d=Dine((),False,rim=.35,wall=6,food=True); d.y.root.location.y=30; g=d.P['st']; T1=P_('hk3','могильная'); T2=ph('могильная',1)-.50-T0['hk3']; l=light('AREA',(.35,.35,1.55),0,'#ffcf96',.35,(-.30,-.62,.95)); d.F.data.energy=4; light('AREA',(-1.6,-2.2,1.8),40,'#8fa8ff',.7,(-.25,-.65,.95)); c=Cam(38); SP=[]
    R=random.Random(4); K=emat('#ff8a28',5)
    for i in range(16): o=sph(.0045,(0,0,-9),K,seg=6); SP.append((o,R.uniform(-1,1),R.uniform(.4,1.3),R.uniform(-.4,.5),R.uniform(0,.2)))
    def u(t,k):
        a=ss(t,T1-.02,T1+.10); b=ss(t,T2-.01,T2+.05); f=.30+1.05*a+.9*math.exp(-max(0,t-T1-.06)*7)*(t>T1); d.P['F'].u(t,f); l.data.energy=(2+13*a+9*b*math.exp(-max(0,t-T2)*6)); lp=V((-.02,-.52,.62))
        for o,x,v,yy,dl in SP: q=t-T1-dl; o.location=lp+V((x*.22*q,yy*.2*q,v*q-.9*q*q)) if 0<q<.7 else (0,0,-9)
        z=back(t,T2-.03,T2+.11,2.2); sh=shk(t,T2+.02,.012,9); p=mix((.10,.62,1.02),(-.12,.40,.985),z); p=mix(p,(-.16,.31,.975),ss(t,T2+.1,1.45)); c.look(V(p)+V((sh,0,sh)),V(mix((-.20,-.66,.86),(-.285,-.66,.862),z))+V((0,0,sh)),.05*(1-z)-.015)
    return u
# ================================================================ РУЛЕТКА (быстрая)
ORD=['q2','st','PAw','ca','q1','dr','iv','TIw','ne','na','q2','st','PAw','ca','iv','DM','q1','dr','ne','st','na','q2']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); tm=TIM('king'); tm.look(0,0,.2); tm.solve(); C['TIw']=group(tm.root); pv=PV(); pv.look(0,0,.2); pv.solve(); C['PAw']=group(pv.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('DM')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()[:2]); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='DM': win=DOM(hands=('relax','relax')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.98,)*3
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.02); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.8,-1.7,2.2),0,'#fff0d8',.5,(0,0,1.6))
    GW=[o for o in win.root.parent.children if o.type=='MESH' and GL.name in [m.name for m in o.data.materials if m]]
    for l in LT+[KL]: nolight(l,GW[0])
    T1=RS-.10; x0=-1.6*SPc; x1=-(WINi*SPc); b=RS
    def pos(t): u=cl(t/T1); return x0+(x1-x0)*(1-(1-u)**2.5)
    for f in range(-2,380): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33); fk=[(b,.12),(b+.06,.7),(b+.12,.08),(b+.18,.45),(b+.23,.0),(b+.35,.0),(b+.38,1.5),(b+.50,1.0)]; TF=b+.38
    TN=ph('Домициан')-T0['roul']; TS=ph('Он улыбается')-T0['roul']; TE=ph('Значит')-T0['roul']; N=T0['rome']-T0['roul']
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; w=1
        if t>=b:
            for i,(a,q) in enumerate(fk):
                if t>=a: w=q if i<5 or i>=len(fk)-1 else mix(q,fk[i+1][1],cl((t-a)/(fk[i+1][0]-a)))
        dm=ss(t,TF,TF+.4)
        for l,e,q in zip(LT,E,(.50,.80,.50)): l.data.energy=e*w*(1-(1-q)*dm)*(1-.35*ss(t,TE,TE+.5))
        RL.data.energy=(1-min(1,w))*70 if t<TF else 16*ss(t,TE,TE+.4); KL.data.energy=16*ss(t,TF+.05,TF+.5); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w*(1-.5*ss(t,TE,TE+.4))+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        sm=ss(t,TS+.02,TS+.62); y=ss(t,TN-.1,TN+.5); side_(win); hv=ss(t,TS-.1,TS+.35); win.R=V((.27,-.03,.75)).lerp(V((.36+.045*math.sin((t-TS)*9),-.33,1.27)),hv); win.eh[1]=V((1,.2-.1*hv,-.5-.4*hv))
        win.live(t,(0,0),.10+.16*sm,k=.25,yaw=-.22*(1-y),pitch=-.03+.05*sm,roll=.07*sm,brow=.5*sm,blink=t<TS); win.smile(1.0*sm)
        q=glide(cl(t/b)); z=ss(t,TF-.05,TF+.7); y2=ss(t,TS-.2,N); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.10,-2.75,1.54),z),(-.02,-1.62,1.50),y2); tg=mix(mix((0,0,1.52),(0,0,1.46),z),(.0,0,1.47),y2); sh_=shk(t,TN,.012,8); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1)+.03*ss(t,TE,N))
    return u
# ================================================================ РИМ
@shot
def s_rome():
    sky_grad('#ffb070','#3a5a9a',1.0,.0,.5); light('SUN',(0,0,20),3.4,'#ffc890',.03,(8,7,-5)); light('SUN',(0,0,20),.5,'#9ab8ff',.4,(-5,6,-5)); rome(); B=[gull(1.4) for _ in range(3)]; c=Cam(32)
    def u(t,k):
        for i,(g,ug) in enumerate(B): ug(t,2.6,i*2); g.location=(-9+6*t+i*1.6,-24+5*t+i,14.5+.5*math.sin(t*2+i)-i*.9); g.rotation_euler=(0,0,-1.9)
        q=eo(k); cam2(c,(-17,-52,30),(-7,-33,15.5),(0,4,3),(0,2,4.2),q,.10-.12*q)
    return u
def study():   # кабинет императора: мраморный стол, тёмная комната
    floor(12,12,mat(tex='mbf',rough=.3),(0,3,0),.42); plane(12,10,(0,3.6,5),mat(tex='mbp',rough=.6),uv=.4); T_=mat(tex='mbw',rough=.22,spec=.6); IK(box((2.0,1.0,.09),(0,.30,.96),T_,.02,uv=.9),.004); [IK(box((.30,.7,.9),(s*.7,.30,.46),T_,.02,uv=.6),.010) for s in(-1,1)]
@shot
def s_fly():   # муха умывается, сзади — огромный император с иглой
    study(); f=Fly(1.15); f.g.location=(.01,.02,1.005); f.g.rotation_euler=(0,0,.55); e=DOM(hands=('relax','hold')); e.root.location=(-.08,1.12,.10); S=stylus(None,(0,0,0),(0,0,0),1.05); cd,F=candel((-.72,.95,0),1.35,26); light('AREA',(-1.2,-1.1,2.3),26,'#ffe0b8',.5,(0,.1,1.02)); light('AREA',(1.4,2.6,2.7),70,'#ff9a78',.8,(0,1,1.5)); light('AREA',(.9,-.6,1.5),5,'#9ab8ff',.4,(0,0,1.0)); c=Cam(30)
    def u(t,k):
        F.u(t); f.u(t); e.live(t,(-.05,-.42),.22,k=.15,pitch=.30,yaw=-.05,lean=.16,roll=-.06,blink=False,brow=.2); e.smile(.25+.35*k); q=ss(k); tip=V((.015,.03,1.150-.055*q+.002*math.sin(t*40))); S.rotation_euler=(-.30,.62,0); S.location=tip; hp=tip+S.rotation_euler.to_matrix()@V((0,0,.17)); wh(e,1,hp+V((.02,.07,.03))); e.eh[1]=V((1,.1,.1)); e.hr[1]=(-.35,0,0); e.L=V((-.22,-.34,.95)); g=glide(k); cam2(c,(.16,-.235,1.058),(.055,-.175,1.052),(-.01,.10,1.072),(.0,.12,1.095),g,.06-.05*g,focus=.27)
    return u
@shot
def s_fly2():   # глазами мухи: игла летит в камеру
    study(); e=DOM(hands=('relax','hold')); e.root.location=(-.03,.92,.10); S=stylus(None,(0,0,0),(0,0,0),1.5); light('AREA',(-1.1,-.9,2.4),50,'#ffe0b8',.6,(0,.8,1.6)); light('AREA',(1.4,2.4,2.8),70,'#ff9a78',.8,(0,1,1.6)); light('POINT',(.2,.3,1.1),2.2,'#ffd0a0',.1); c=Cam(21); T1=P_('fly2','Император часами',1)-.40
    def u(t,k):
        a=ei(t,T1-.30,T1); w=ss(t,.05,T1-.34); sm=ss(t,.0,.6); e.live(t,(0,-.5),.16,k=.1,pitch=.46,lean=.30,blink=False,brow=.2); e.smile(.3+.7*sm); tip=V((.13,.22,1.36)).lerp(V((.16,.25,1.42)),w).lerp(V((.0,.035,1.075)),a); d=V((.21,.20,.25)); S.rotation_mode='QUATERNION'; S.rotation_quaternion=V((0,0,1)).rotation_difference(d.normalized()); S.location=tip; hp=tip+d.normalized()*.26; wh(e,1,hp+V((.0,.06,.02))); e.eh[1]=V((1,.0,.2)); e.L=V((-.24,-.34,.92)); j=.006*math.sin(t*37)*(1-a); c.look((j,.0,1.03),(.0+j,.46,1.62+.02*math.sin(t*11)),.10*math.sin(t*6))
    return u
@shot
def s_mir():   # зеркальный зал: император идёт, отражения без конца
    deep(9,11); mhall(12,2.5,4.0,-4,2.4,True,True,False); G=GOLD(.3); [IK(box((.05,.07,3.1),(s*1.235,-2.9+2.3*i,2.1),G,.012),.005) for s in(-1,1) for i in range(5)]; e=DOM(); F=[candel((s*1.02,yy,0),1.35,18,i) for i,(s,yy) in enumerate(((1,3.6),(-1,2.6),(-1,5),(1,6)))]; light('AREA',(-.5,-1.4,3.4),60,'#ffe6c4',1.0,(.2,1.6,1.2)); l=light('AREA',(.2,4.4,3.5),90,'#ffb890',1.2,(.2,1.8,1.2)); l.visible_glossy=False; c=Cam(22)
    def u(t,k):
        [f.u(t) for _,f in F]; e.walk(t*1.75+.2,.20); e.root.location=(.30,2.55-.75*t,0); e.live(t,(.55*math.sin(t*3.4+.4),0),.10,k=.2,yaw=.42*math.sin(t*3.4),dz=e.body.location.z,blink=False,brow=.3); e.smile(0); e.face(smile=-.3); q=glide(k); cam2(c,(-1.02,-1.15,1.66),(-.94,-1.45,1.50),(1.16,1.62,1.34),(1.10,1.10,1.32),q,.04-.06*q)
    return u
@shot
def s_mir2():   # стоит спиной, а в зеркале видит, кто за спиной
    deep(4,7); mhall(9,5.2,4.2,-4.5,2.6,False,False,False); mirwall(6,3.7,(0,1.55,2.3),0,.012,'#e8dcc0'); box((6,.12,.45),(0,1.6,.22),mat(tex='mbp',rough=.4),0,uv=.5); IK(box((6,.14,.05),(0,1.52,.45),GOLD(.3),.008),.005); [colm(s*1.35,1.30,4.1) for s in(-1,1)]; plane(7,4.3,(0,-4.4,2.1),mat(tex='mbp',rough=.8),(0,0,pi),uv=.4); [plane(8,4.3,(s*2.6,-1.5,2.1),mat(tex='mbp',rough=.8),(0,0,-s*pi/2),uv=.4) for s in(-1,1)]
    e=DOM(); e.root.location=(-.10,.42,0); e.root.rotation_euler=(0,0,pi); y=ME(); y.root.location=(.95,-2.9,0); y.root.rotation_euler=(0,0,pi); fr=[candel((s*1.15,.75,0),1.45,22,i) for i,s in enumerate((-1,1))]; candel((-1.7,-3.2,0),1.4,24,5)[1].u(.2); fl=light('AREA',(0,1.25,2.5),30,'#ffe6c4',.7,(-.1,.42,1.4)); fl.visible_glossy=False; light('AREA',(0,1.2,3.6),60,'#ffe6c4',.8,(0,.2,1.4)); light('AREA',(1.2,-1.4,3.4),70,'#ffd0a0',.8,(.8,-2.8,1.2)); c=Cam(38); T1=P_('mir2','Стены он',1)-.62; YAW=(pi,)
    def u(t,k):
        [f.u(t) for _,f in fr]; z=ss(t,T1-.10,T1+.10); e.live(t,(.30-.70*z*0+.45*z,.02),.12,k=.15,yaw=-.10-.16*z,brow=.4*z,blink=False); e.smile(ss(t,T1+.12,T1+.5)*.95); y.walk(min(t,T1)*2.2,.13); y.root.location=(1.05-.25*min(t,T1),-3.1+.55*min(t,T1),0); y.live(t,(-.2,0),.0,k=.2,brow=1,dz=y.body.location.z,blink=False); y.face(open=.35*ss(t,T1,T1+.2),w=.7,smile=-.3); y.R=y.R.lerp(V((.30,-.30,1.0)),z); q=glide(k); cam2(c,(.62,-1.15,1.78),(.40,-.92,1.70),(.02,1.55,1.50),(.10,1.55,1.50),q,.0)
    return u
@shot
def s_rulebig():   # «Если он добрый… беги»
    sky('#1a0408',.5); plane(9,7,(0,2.4,2),mat('#5a0f18',tex='mbp',rough=.9),uv=.4); e=DOM(); T1=P_('rulebig','беги'); TD=ph('Если он',1)-.42-T0['rulebig']; K=light('AREA',(-.9,-1.6,2.3),44,'#ffe0c0',.5,(0,0,1.4)); B=light('AREA',(1.2,1.5,2.4),60,'#ff4a30',.8,(0,0,1.4)); U=light('AREA',(0,-1.0,.7),0,'#ff2a1a',.4,(0,0,1.4)); c=Cam(40)
    def u(t,k):
        a=ss(t,TD-.35,TD+.20); b=eo(t,T1-.02,T1+.10); e.live(t,(0,.0),.10+.12*a-.18*b,k=.12,roll=.10*a-.02*b,pitch=.02+.07*b,blink=False,brow=.6*a-.4*b,anger=.35*b); e.smile(.15+.85*a); side_(e); K.data.energy=44-34*b; U.data.energy=14*b; B.data.energy=60+60*b; q=glide(k); p=mix((.10,-2.05,1.46),(.03,-1.55,1.44),ss(t,0,T1)); p=mix(p,(0,-1.02,1.37),b); sh=shk(t,T1,.012,7); c.look(V(p)+V((sh,0,sh)),(0,0,1.375+.0*b),.02*math.sin(t*1.4)+.03*b)
    return u
# ================================================================ ЧЁРНЫЙ УЖИН
@shot
def s_night():   # ночь, ты перед чёрными дверями; факелы гаснут
    sky('#0a1228',.7); moon((-3.2,24,10.5),1.5); g,ud=bigdoor(2.0,1.7,3.2,METAL('#1a171c',.35)); W=mat(tex='mbw',rough=.7,tint='#6a6a86'); [box((5,.3,5.4),(s*(1.07+2.5),2.0,2.7),W,0,uv=.4) for s in(-1,1)]; box((2.14,.3,2.0),(0,2.0,4.5),W,0,uv=.4); floor(14,16,mat(tex='basal',rough=.3,bump=.5,spec=.6),(0,-3,0),.42); [IK(box((4.2,.42,.12),(0,1.35-.40*i,.30-.10*i),mat(tex='mbw',rough=.6,tint='#7a7a94'),.02,uv=.5),.008) for i in range(3)]; box((4,6,.1),(0,5.0,.0),BLK(.1),0); blackroom(3.4,9,3.6,2.3); y=ME(); y.root.rotation_euler=(0,0,pi); G=[PRT(seed=330+i) for i in range(2)]; [(setattr(p.root,'location',(s*1.30,1.25,.12)),setattr(p.root,'rotation_euler',(0,0,-s*.35))) for p,s in zip(G,(-1,1))]; TT=[torchw((s*1.48,1.70,2.75),1,60,i) for i,s in enumerate((-1,1))]; light('AREA',(-3,-5,5),120,'#7f9cff',1.2,(0,0,1)); light('AREA',(2.6,-2.8,3.2),40,'#ffb070',.8,(0,0,1.2)); lm,LF=olamp(None,(0,7.6,.95),(0,0,0),2.2,14); c=Cam(31)
    def u(t,k):
        a=ss(t,.25,1.5); ud(1.32*a); y.walk(t*1.9,.20); y.root.location=(0,-2.4+1.25*t,0); y.live(t,(0,.05),.05,k=.4,dz=y.body.location.z,lean=-.03); LF.u(t,1); [T_.u(t,1-ss(t,.95+.28*i,1.05+.28*i)) for i,T_ in enumerate(TT)]
        for p,s in zip(G,(-1,1)): p.live(t,(s*-.3,-.05),.15,k=.2,anger=.5); p.L=V((-.24,-.22,.86)); p.R=V((.24,-.22,.86))
        q=glide(k); cam2(c,(.75,-5.7,1.0),(.18,-3.5,1.45),(0,1.5,1.9),(0,2.0,1.65),q,-.05+.05*q)
    return u
@shot
def s_walls():   # чёрные стены
    blackroom(2.7,16,3.6,-6.5); y=ME(); L=[olamp(None,(s*1.05,-3.0+1.35*i,1.05),(0,0,-s*pi/2),1.5,9,i) for i in range(6) for s in(-1,1)]; [IK(box((.30,.34,1.04),(s*1.12,-3.0+1.35*i,.52),BLK(.2),.02),.008) for i in range(6) for s in(-1,1)]; light('AREA',(0,5.2,2.3),90,'#9ab0ff',.8,(0,0,1.2)); light('AREA',(-.5,-3.2,2.6),14,'#ffd9b0',.7,(0,0,1.3)); c=Cam(28)
    def u(t,k):
        [f.u(t) for _,f in L]; y.walk(t*1.9+.3,.17); y.root.location=(0,1.1-1.15*t,0); y.live(t,(.75*math.sin(t*6.2+.4),.05),.0,k=.3,yaw=.55*math.sin(t*6.2),dz=y.body.location.z,brow=.8,blink=False); y.face(open=.14,w=.7,smile=-.3); q=glide(k); cam2(c,(-.42,-1.3,1.12),(.30,-2.65,1.45),(0,1.1,1.35),(0,.2,1.25),q,.09-.13*q)
    return u
@shot
def s_ceil():   # чёрный потолок: камера снизу запрокидывается
    blackroom(3.6,9,3.1,-4,gl=.08); y=ME(); y.root.location=(0,.35,0); L=[olamp(None,(s*1.35,-1.0+1.2*i,1.05),(0,0,-s*pi/2),1.6,10,i) for i in range(3) for s in(-1,1)]; [IK(box((.34,.34,1.04),(s*1.42,-1.0+1.2*i,.52),BLK(.2),.02),.008) for i in range(3) for s in(-1,1)]; [olamp(None,(.55*math.cos(a),.35+.55*math.sin(a),2.35),(0,0,a),1.5,7,int(a*3))[1].u(.4) for a in np_(0,2*pi,6)[:-1]]; IK(torus(.55,.018,(0,.35,2.33),METAL('#2a262c',.3)),.005); [tube([(.55*math.cos(a),.35+.55*math.sin(a),2.35),(0,.35,3.1)],.006,METAL('#2a262c',.3)) for a in np_(0,2*pi,6)[:-1]]; light('AREA',(-.6,-1.5,1.0),14,'#ffd0a0',.6,(0,.3,1.4)); c=Cam(23)
    def u(t,k):
        [f.u(t) for _,f in L]; a=ss(t,.10,.55); y.live(t,(0,.65*a),.0,k=.2,pitch=-.42*a,brow=.9,blink=False); y.face(open=.30*a,w=.7,smile=-.2); side_(y); q=glide(k); cam2(c,(.42,-1.55,1.05),(.20,-.95,.62),(0,.30,1.25),(0,.42,2.05),ss(q),.0+.06*q)
    return u
@shot
def s_flr():   # чёрный пол: отражение ног и лица
    blackroom(4.6,10,3.8,-5,gl=.035); y=ME(); y.root.location=(0,.2,0); L=[]
    for i in range(5):
        for s in(-1,1): L.append(olamp(None,(s*(.62+.02*i),-1.35+.85*i,.0),(0,0,-s*pi/2),1.35,6,i))
    light('AREA',(-.8,-2.2,2.6),26,'#ffd9b0',.7,(0,.2,1.2)); light('AREA',(0,3.0,2.8),22,'#9ab0ff',1,(0,0,1)); c=Cam(27)
    def u(t,k):
        [f.u(t) for _,f in L]; y.walk(t*1.5+.1,.15); y.root.location=(0,.75-.62*t,0); y.live(t,(0,-.55),.0,k=.2,pitch=.42,dz=y.body.location.z,brow=.9,blink=False); y.face(open=.2,w=.6,smile=-.4); q=glide(k); cam2(c,(-.20,-2.0,.62),(.12,-1.75,.95),(0,.3,.30),(0,.0,.02),q,.10-.14*q)
    return u
SLN=('mark','luc','gai','kv','tit','pub')
@shot
def s_row():   # у каждого места плита: лампы загораются одна за другой
    blackroom(12,8,3.8,-5); R=[]; 
    for i in range(5):
        x=-1.30*1+1.18*i; p=GU(i); sitdown(p,.45,(x,.62,0)); rest(p); IK(box((.95,.50,.05),(x,0,.52),BLK(.2),.012),.006); [IK(box((.06,.4,.5),(x+q*.42,0,.25),BLK(.25),.008),.005) for q in(-1,1)]; g=stele(SLN[i],False,None,(x+.13,-.02,.55),(0,0,-.05),.86); l,F=olamp(None,(x-.30,-.10,.545),(0,0,.45),1.25,11,i); IK(box((.7,.6,.42),(x,.66,.21),BLK(.3),.03),.006); R.append((p,F,i))
    rimset(1.1,at=(1,3.0,3.3),tg=(1,.5,1.1)); light('AREA',(0,-3,3),14,'#a8b8ff',1.4,(1,0,1)); c=Cam(35)
    def u(t,k):
        for p,F,i in R: a=.12+.26*i; o=ss(t,a,a+.10); F.u(t,o*(1+.9*math.exp(-max(0,t-a-.06)*9))); p.live(t,(-.05,-.55),.0,k=.3,pitch=.26,brow=.9); p.face(smile=-.6,open=.12*o,w=.7)
        q=glide(k); x=-1.12+3.30*ss(q*.92+.04); c.look((x-.18,-2.02+.10*math.sin(q*3),1.22),(x+.12,0,.93),.05-.09*q)
    return u
@shot
def s_yours():   # наклоняешься: читаешь
    d=Dine((1,0),False,lp=12); y=d.y; T1=P_('yours','А на этой'); c=Cam(36); d.F.data.energy=9
    def u(t,k):
        d.flames(t); a=ss(t,.05,.55); y.live(t,(-.30,-.62),.05*(1-a),k=.2,pitch=.30*a,lean=.20*a,yaw=.20*a,brow=.3+.6*a,blink=False); y.face(smile=-.35,open=.10+.10*a,w=.7); rest(y,-.04*a); [p.live(t,(0,-.5),.1,pitch=.25,k=.3) for p in d.G]; q=glide(k); cam2(c,(-.42,-1.95,1.02),(-.16,-1.42,1.03),(.02,0,1.12),(.02,-.10,1.08),q,-.05+.05*q)
    return u
@shot
def s_name():   # палец ведёт по буквам «ТЫ»
    d=Dine((),False,wall=6,rim=.4); d.y.root.location.y=30; H=armprop('point','c_tgs','skin_r1',1); T1=P_('name','твоё имя'); l=light('AREA',(.25,.30,1.50),12,'#ffcf96',.35,(-.28,-.62,.9)); light('AREA',(-1.6,-2.0,1.7),36,'#8fa8ff',.7,(-.25,-.65,.95)); c=Cam(38); H.scale=(1.05,)*3
    def u(t,k):
        d.P['F'].u(t,1.05); q=ss(t,.05,.85); f=V((-.115-.25*q,-.545,.865+.030*math.sin(q*9)*(1-q*.3))); dd=V((.72,-.52,.36)).normalized(); H.location=f-dd*.165; orient(H,dd,2.2); z=ss(t,T1+.35,T1+.5); g=glide(k); cam2(c,(.12,.60,1.16),(-.14,.34,1.00),(-.22,-.66,.86),(-.275,-.66,.862),g,-.05+.05*g)
    return u
@shot
def s_shad():   # из темноты: сначала глаза, потом фигуры
    NOFL[0]=1
    blackroom(8,12,4,-5,gl=.06); S=[]; 
    for i,(x,yy) in enumerate(((0,1.2),(-.95,1.9),(.95,1.9),(-.55,2.9),(.60,2.9),(-1.6,3.1),(1.6,3.1))): p=SHD(i==0,seed=320+i,h=1.10+.02*(i%3)); p.root.location=(x,yy,0); S.append((p,x,yy,i))
    L=[olamp(None,(s*(.78+.30*i),-1.0+.8*i,0),(0,0,0),1.5,7,i) for i in range(3) for s in(-1,1)]; R=rimset(2.2,'#8fa8ff',(0,5.2,3.6),(0,1.5,1.2)); f=light('AREA',(-1.4,-2.0,2.2),0,'#ffd0a0',.9,(0,1,1.2)); light('AREA',(2.6,1.0,2.6),26,'#6a86ff',.6,(0,1.5,1.3)); c=Cam(33)
    def u(t,k):
        [F.u(t) for _,F in L]; g=ss(t,.42,1.4); R.data.energy=20+270*g; f.data.energy=20*g
        for p,x,yy,i in S: a=.03+.055*((i*3)%7); p.walk(max(0,t-.36)*1.45+i*.3,.14*ss(t,.36,.5)); p.root.location=(x,yy-.95*max(0,t-.40)-.0,0); side_(p); shlive(p,t,(0,-.03),pop(t,a,a+.10,0),dz=p.body.location.z,pitch=.10)
        q=glide(k); cam2(c,(.25,-2.75,1.05),(-.10,-2.05,1.30),(0,1.4,1.45),(0,.6,1.42),q,-.04+.05*q)
    return u
@shot
def s_behind():   # тень за твоей спиной
    d=Dine((1,0),True,rim=1.6,sx=.05); y=d.y; h=d.S[0]; c=Cam(37); T1=P_('behind','И встают')
    def u(t,k):
        d.flames(t); a=ss(t,.0,.55); b=ss(t,.62,.86); h.root.location=(.05,1.35-.72*a,0); h.walk(min(t,.55)*2,.12*(1-a)); side_(h); h.live(t,(0,-.35),.06,k=.2,pitch=.24*a,lean=.10*a,blink=t>.9,dz=h.body.location.z); [(q.root.location.__setitem__(1,1.7-.75*ss(t,.1+.08*i,.7+.08*i)),side_(q),shlive(q,t,(0,-.3),1,pitch=.15)) for i,q in enumerate(d.S[1:])]
        y.live(t,(.62*b,.18*b),.0,k=.1,yaw=.12*b,brow=.5+.5*b,blink=False,dz=y.sitz+.010*math.sin(t*46)*b*.4); y.face(smile=-.5,open=.10,w=.7); rest(y); [p.live(t,((.4,-.4)[i]*b,.0),.0,k=.3,brow=.8) for i,p in enumerate(d.G)]; q=glide(k); cam2(c,(-.34,-2.30,1.10),(-.06,-1.95,1.22),(.02,.1,1.18),(.03,.2,1.33),q,.05-.05*q)
    return u
@shot
def s_food():   # чёрная рука ставит чёрное блюдо
    floor(6,6,BLK(.12),(0,0,.545),1); st=stele('you',False,None,(-.30,.10,.545),(0,0,.10),.82); l,F=olamp(None,(.33,.24,.545),(0,0,-.5),1.3,10); P=bplate(None,(0,0,0),1.35,True,seed=4); H=armprop('flat',BLK(.42),None,1,S=BLK(.42)); light('AREA',(-.7,.9,1.7),60,'#a8bcff',1.1,(0,0,.55)); light('AREA',(.8,-.8,1.6),18,'#ffd0a0',.5,(0,0,.55)); gb=goblet(None,(.28,-.10,.545),1.2); c=Cam(37); T1=.34
    def u(t,k):
        F.u(t); a=eo(t,.0,T1); w=ss(t,T1+.16,T1+.55); z=.03*(1-a)+shk(t,T1,.0,9); P.location=(.32*(1-a)**1.5,-.02+.30*(1-a),.548+.16*(1-a)); P.rotation_euler=(.10*math.exp(-max(0,t-T1)*9)*math.sin(t*50)*(t>T1)*.3,0,.6*(1-a)); H.location=V(P.location)+V((.30+.55*w,.10+.45*w,.085+.10*w)); orient(H,(-.80,-.28,-.26),1.3); q=glide(k); cam2(c,(.12,-.62,1.46),(-.05,-.40,1.08),(.0,.03,.56),(-.005,.005,.57),q,.12-.18*q)
    return u
@shot
def s_dead():   # вся комната: столы, плиты, тени за каждым, в конце император
    blackroom(7.4,16,4.4,-3,gl=.07); G=[group((lambda p:(sitdown(p,.45),rest(p),p.live(1,(0,-.5),.05,pitch=.2),p.solve(),p.root)[-1])(GU(i))) for i in range(4)]; sp=SHD(); side_(sp); sp.live(1,(0,0),.08); sp.solve(); SG=group(sp.root); F=[]
    for i in range(4):
        for s in(-1,1): x=s*1.55; yy=.4+1.55*i; ginst(G[(i*2+(s>0))%4],(x,yy,0),(0,0,-s*pi/2)); ginst(SG,(s*2.25,yy,0),(0,0,-s*pi/2),1.12); q=place(SLN[(i*2+(s>0))%6],s*.92,yy,-s*pi/2+pi,1,True,i,8 if i<4 else 0); F.append(q); q['st'].rotation_euler=(0,0,pi*.5*s+.0)
    E=DOM(); thr=throne((0,7.4,.45),0); IK(box((2.6,2.2,.45),(0,7.5,.225),BLK(.12),.03),.010); sitdown(E,.50,(0,7.35,.45)); light('AREA',(0,9.6,4.0),260,'#a890ff',1.4,(0,7.0,1.5)); light('POINT',(0,5.9,.75),40,'#ff9a50',.1); [light('AREA',(s*3.4,3.0,3.6),110,'#8fa8ff',1.4,(s*1.6,2.4,1.2)) for s in(-1,1)]; light('AREA',(0,-2.4,3.4),40,'#ffd0a0',1.2,(0,2,.8)); c=Cam(21)
    def u(t,k):
        [q['F'].u(t) for q in F]; E.live(t,(0,0),.10,k=.2,anger=.2); E.smile(0); E.face(smile=-.3); E.L=V((-.42,-.22,.93)); E.R=V((.42,-.22,.93)); q=glide(k); cam2(c,(.25,-2.5,2.75),(0,-1.15,1.75),(0,5,1.0),(0,6.6,1.50),ss(q),.0+.03*math.sin(t*1.5))
    return u
# ================================================================ ВЫБОР 1
@shot
def s_ch1():   # чёрная ягода у рта: съесть или отказаться
    d=Dine((1,0),True,rim=1.5,sx=.05); y=d.y; h=d.S[0]; g=IK(sph(.030,(0,0,0),mat('#1d1923',rough=.12,spec=.9),None,seg=20),.003); c=Cam(40)
    def u(t,k):
        d.flames(t); a=ss(t,.0,.40); h.root.location=(.05,.62,0); side_(h); h.live(t,(0,-.40),.06,k=.2,pitch=.28,lean=.12,blink=False); [(side_(q),shlive(q,t,(0,-.3),1,pitch=.15)) for q in d.S[1:]]; j=.006*math.sin(t*41); y.L=V((-.21,-.40,.785)); y.R=V((.20,-.42,.80)).lerp(V((.085+j,-.36,1.255)),a); y.eh=[V((-1,.2,-.4)),V((.8,.1,-.9))]; y.hr[1]=(0,0,.2*a); y.live(t,(.12,-.42),.0,k=.1,brow=.9,blink=False,pitch=.03); y.face(smile=-.5,open=.10*a,w=.6); y.solve(); bpy.context.view_layer.update(); g.location=y.arm[1][2].matrix_world@V((0,-.018,-.160)); [p.live(t,((.4,-.4)[i],.0),.0,k=.3,brow=.8) for i,p in enumerate(d.G)]; q=glide(k); cam2(c,(-.30,-2.0,1.20),(-.06,-1.66,1.26),(.02,.05,1.26),(.03,.1,1.36),q,.04-.05*q)
    return u
@shot
def s_c3():   # ТРИ: глаза императора
    blackroom(5,8,4,-4); e=DOM(); throne((0,.12,0),0); sitdown(e,.50,(0,.05,0)); light('AREA',(-.7,-1.2,.5),16,'#ff9a50',.4,(0,0,1.2)); light('AREA',(0,2.6,3.0),90,'#a890ff',1.0,(0,0,1.3)); light('AREA',(-1.0,-1.5,2.0),10,'#ffd9b0',.5,(0,0,1.3)); c=Cam(46)
    def u(t,k): e.live(t,(0,.02),.16+.06*k,k=.05,blink=False,anger=.5,pitch=.06,brow=-.2); e.smile(0); e.face(smile=-.4); q=glide(k); cam2(c,(.10,-1.75,1.18),(.02,-1.22,1.20),(0,0,1.25),(0,0,1.27),q,.05-.05*q)
    return u
@shot
def s_c2():   # ДВА: тень еле заметно качает головой (подсказка)
    blackroom(5,8,4,-4); p=SHD(True); side_(p); light('AREA',(0,2.4,3.1),150,'#8fa8ff',1.0,(0,0,1.5)); light('AREA',(1.3,-1.0,2.0),26,'#8fa8ff',.5,(0,0,1.5)); light('AREA',(-.9,-1.5,.9),16,'#ffb070',.5,(0,0,1.5)); c=Cam(46)
    def u(t,k): p.live(t,(.08*math.sin(t*15),-.10),.06,k=.0,blink=False,yaw=.16*math.sin(t*15)); q=glide(k); cam2(c,(.12,-1.95,1.50),(.06,-1.42,1.52),(0,0,1.56),(.02,0,1.58),q,-.05+.05*q)
    return u
@shot
def s_c1():   # ОДИН: ягода у самых губ
    d=Dine((),False,rim=1.2); y=d.y; g=IK(sph(.032,(0,0,0),mat('#1d1923',rough=.10,spec=.9),None,seg=22),.0025); c=Cam(50)
    def u(t,k):
        d.flames(t); j=.004*math.sin(t*44); y.live(t,(.02,-.55),.02,k=.05,brow=.95,blink=False,pitch=.0); y.face(smile=-.2,open=.12+.35*ss(t,.1,.7),w=.75); y.R=V((.085+j,-.33+.03*k,1.268+.018*k)); y.eh[1]=V((.8,.1,-.9)); y.L=V((-.21,-.40,.785)); y.solve(); bpy.context.view_layer.update(); g.location=y.arm[1][2].matrix_world@V((0,-.018,-.160)); q=glide(k); cam2(c,(-.22,-1.28,1.20),(-.08,-.92,1.20),(.02,0,1.19),(.02,0,1.17),q,.06-.08*q)
    return u
@shot
def s_eat():   # ты ешь: зажмурился, жуёшь, открываешь один глаз
    d=Dine((1,0),True,rim=1.4,sx=.05); y=d.y; h=d.S[0]; c=Cam(42)
    def u(t,k):
        d.flames(t); a=ss(t,.50,.68); h.root.location=(.05,.62,0); side_(h); h.live(t,(0,-.40),.06,k=.2,pitch=.28,lean=.12); [(side_(q),shlive(q,t,(0,-.3),1)) for q in d.S[1:]]; ch=math.sin(t*19); y.live(t,(0,.1),1.0-.95*a,k=.1,brow=-.5+1.3*a,blink=False,roll=.03*ch,pitch=.02+.015*ch); [hide(q[1],a<.25) for q in y.eyes]; y.face(smile=-.2+.5*a,open=.05+.06*abs(ch)*(1-a),w=.6+.16*ch*(1-a)); rest(y); [p.live(t,((.5,-.5)[i],.05),.0,k=.3,brow=.9) for i,p in enumerate(d.G)]; q=glide(k); cam2(c,(.24,-1.55,1.28),(.10,-1.72,1.30),(.02,0,1.22),(.02,.05,1.30),q,-.03+.05*q)
    return u
@shot
def s_talks():   # говорит только он: огромная тень на стене
    blackroom(9,9,6.2,-4,ceil=False); W=plane(9,6.2,(0,2.3,3.1),mat(tex='blkw',rough=.9,tint='#ffffff'),uv=.5); W2=plane(9,6.2,(0,2.28,3.1),mat('#4a2c30',rough=1),uv=.5); e=DOM(hands=('relax','point')); th=throne((0,.12,.0),0); sitdown(e,.50,(0,.05,0)); K=light('SPOT',(.0,-1.55,.25),360,'#ff8a40',.05,(0,.6,1.55),70,.6); light('AREA',(-1.6,-1.8,2.6),14,'#ffd9b0',.6,(0,0,1.3)); light('AREA',(2.2,1.2,3.2),40,'#8f7aff',.8,(0,0,1.3)); q0=olamp(None,(-.55,-1.2,.0),(0,0,.5),1.8,8); T1=P_('talks','Говорит'); TE=ph('Говорит',1)-T0['talks']; c=Cam(30)
    def u(t,k):
        q0[1].u(t); K.data.energy=360*(1+.10*nz(t*6,2)); g=math.sin((t-.1)*8.5); e.live(t,(.25*math.sin(t*3),-.12),.12,k=.4,anger=.55,yaw=.14*math.sin(t*3.3),pitch=.05+.05*g,lean=.06,blink=False); e.smile(0); e.face(smile=-.35,open=talk(t,T1-.05,TE+.2,6.2),w=.85); e.L=V((-.42,-.22,.93)); e.R=V((.34,-.34,1.24+.06*g)); e.eh[1]=V((.9,.1,-.8)); q=glide(k); cam2(c,(.55,-2.75,.55),(.20,-2.35,.72),(0,.5,1.55),(0,.4,1.60),q,-.08+.06*q)
    return u
@shot
def s_death():   # «и только о смерти»: пальцы гасят пламя
    d=Dine((1,0),False,rim=1.0); y=d.y; f=d.P['F']; H=armprop('hold','c_dms','skin_r2',1); T1=P_('death','И только',1)-.42 if 0 else ph('И только',1)-.40-T0['death']; SM=[]; c=Cam(40); l=light('AREA',(.5,-1.6,1.4),12,'#c8a0ff',.4,(0,-.62,.7))
    for i in range(7): m=emat('#b8b4c8',.5,.45,tex='puff',alphatex=True).copy(); o=plane(1,1,(0,0,-9),m); o.visible_shadow=False; SM.append((o,m,i))
    fp=V((-.02,-.52,.63))
    def u(t,k):
        on=1-ss(t,T1-.02,T1+.05); [q['F'].u(t) for q in d.Q[1:]]; f.u(t,on); a=ss(t,T1-.62,T1); b=ss(t,T1+.10,T1+.6); tip=fp+V((.0,-.0,.012)); dd=V((-.62,.20,-.55)).normalized(); H.location=tip-dd*(.150+.34*(1-a)+.10*b); orient(H,dd,.4+.3*a); y.live(t,(-.05,-.55+.2*b),.0,k=.1,pitch=.12,brow=.95,blink=False); y.face(smile=-.6,open=.18,w=.6); rest(y,-.0); [p.live(t,((.4,-.4)[i],-.3),.0,k=.3,brow=.8) for i,p in enumerate(d.G)]
        for o,m,i in SM: q=t-T1-.05*i; o.location=fp+V((.02*math.sin(q*6+i),0,.05+.42*q)) if q>0 else (0,0,-9); w=.05+.22*max(0,q); o.scale=(w,w,w); m.node_tree.nodes['AL'].inputs[1].default_value=.5*max(0,1-q/.9)
        q=glide(k); cam2(c,(.52,-2.16,.98),(.30,-1.92,1.03),(-.02,-.40,.90),(.0,-.2,.99),q,.05-.05*q)
    return u
def lithall(k=1): NOFL[0]=0
@shot
def s_over():   # ужин окончен: двери настежь, свет
    f=blackroom(6,12,4.2,-6,back=False); g,ud=bigdoor(3.2,2.0,3.3,METAL('#1a171c',.35)); W=mat(tex='blkw',rough=.75,bump=.6,spec=.35); [box((4,.3,4.2),(s*(1.22+2.0),3.2,2.1),W,0,uv=.5) for s in(-1,1)]; box((2.44,.3,.8),(0,3.2,3.95),W,0,uv=.5); box((8,.2,8),(0,7.5,3),emat('#ffcf90',2.6),0); S=light('AREA',(0,5.4,2.4),0,'#ffd59a',2.2,(0,-2,.6)); P=[ME(),GU(1),GU(2)]; X=((0,-.2,pi),(-.95,.35,pi+.25),(.98,.15,pi-.2)); [(setattr(p.root,'location',(x,yy,0)),setattr(p.root,'rotation_euler',(0,0,a))) for p,(x,yy,a) in zip(P,X)]; BM=[hbeam((s*.5,3.0,2.2),(s*1.6,-4.5,.0),.5,1.6,.9,.10,'#ffcf90') for s in(-1,1)]; light('AREA',(-1.5,-3.4,2.8),24,'#9ab0ff',1,(0,0,1)); [(IK(cyl(.05,1.0,(s*1.75,-.6+1.4*i,.5),BLK(.2)),.006),olamp(None,(s*1.75,-.6+1.4*i,1.0),(0,0,0),1.4,8,i)[1].u(.2)) for i in range(2) for s in(-1,1)]; c=Cam(30)
    def u(t,k):
        a=eo(t,.06,.55); ud(-1.45*a+.05*math.sin(t*20)*math.exp(-t*5)); S.data.energy=520*a; [setattr(m.node_tree.nodes['MX'].inputs[0],'default_value',.022*a) for _,m in BM]
        for i,p in enumerate(P): b=ss(t,.18+.06*i,.42+.06*i); p.live(t,(0,.1),.0,k=.4,brow=.8,lean=-.14*b*math.exp(-max(0,t-.45)*2.5),dz=.03*b*math.exp(-max(0,t-.5)*4)); side_(p); p.L=V((-.27,-.03,.75)).lerp(V((-.20,-.28,1.46)),b*(1-.6*ss(t,.75,1.1))); p.R=V((.27,-.03,.75)).lerp(V((.36,-.10,.95)),b)
        q=glide(k); cam2(c,(.40,-4.4,1.15),(.05,-3.6,1.45),(0,2.0,1.45),(0,2.4,1.55),q,-.05+.05*q)
    return u
@shot
def s_alive():   # все живы: обнимаются, прыгают
    sky('#2a1c14',.6); blackroom(7,9,4.2,-6); P=[ME(),GU(1),GU(0),GU(3)]; [grinny(p) for p in P[:3]]; X=((0,0),(-.58,.22),(.62,.25),(.05,.85)); [setattr(p.root,'location',(x,yy,0)) for p,(x,yy) in zip(P,X)]; light('AREA',(-1.2,-2.6,2.6),120,'#ffd59a',1.2,(0,0,1.2)); light('AREA',(1.6,-1.6,1.4),30,'#ffb070',.8,(0,0,1.2)); light('AREA',(0,2.6,3.2),90,'#9ab0ff',1.2,(0,0,1.3)); c=Cam(35)
    def u(t,k):
        for i,p in enumerate(P): j=abs(math.sin(t*8.2+i*1.1)); p.root.location.z=.075*j; p.live(t,((0,.5,-.5,0)[i],.05),.10,k=.5,brow=.8,blink=False,roll=.07*math.sin(t*8.2+i),yaw=(0,.45,-.45,0)[i]); (p.smile(1.0) if i<3 else p.face(smile=1.0,open=.4)); a=.10*math.sin(t*8.2+i); p.L=V((-.30,-.12,1.52+a)) if i!=2 else V((-.30,-.22,1.12)); p.R=V((.30,-.12,1.52-a)) if i!=1 else V((.30,-.22,1.12)); p.eh=[V((-1,.2,-.2)),V((1,.2,-.2))]
        q=glide(k); cam2(c,(-.25,-2.9,1.10),(.12,-2.45,1.30),(0,.1,1.22),(0,.1,1.30),q,.05-.09*q)
    return u
# ================================================================ ДОРОГА ДОМОЙ
def carpose(p,sd,t,ph):   # носильщик: внутренняя рука на шесте
    side_(p)
    if sd>0: p.L=V((-.20,-.16,1.24)); p.eh[0]=V((-1,-.1,-.4))
    else: p.R=V((.20,-.16,1.24)); p.eh[1]=V((1,-.1,-.4))
@shot
def s_lit():   # носилки по ночной улице, несут чужие
    nightk(1.6,2.0,(-10,7,-4)); rstreet(-9,7,2.5,2,1.3); [torchw((s*2.38,yy,2.6),1,70,i,-s*pi/2) for i,(s,yy) in enumerate(((-1,1.6),(1,5.2),(-1,9)))]; g=empty((0,0,0)); l,ul=lectica(g,(0,0,1.06)); y=ME(); y.root.parent=g; y.sit(.12); y.sat=True; y.root.location=(.06,-.05,1.10); y.root.scale=(.90,)*3; [setattr(q,'hide_render',True) for A_,B_,f_ in y.legs for z in(A_,B_,f_) for q in grp(z)]; C=[]
    for i,(sx,yy) in enumerate(((-1,-1.55),(1,-1.55),(-1,1.6),(1,1.6))): p=CAR(i); p.root.parent=g; p.root.location=(sx*.80,yy,0); C.append((p,sx,i))
    li=light('POINT',(.0,-.45,2.05),9,'#ffb868',.08); li.parent=g; L2=[light('AREA',(-1.6,-6.5,2.6),90,'#ffb070',1.2,(0,-3,1.3)),light('AREA',(2.6,1.5,4.5),130,'#8fb0ff',1.4,(0,-1.5,1.4)),li]; [setattr(q,'visible_glossy',False) for q in bpy.data.objects if q.type=='LIGHT']; c=Cam(31)
    def u(t,k):
        g.location=(-.1,1.1-1.15*t,0); ul(.62,t); l.location.z=1.06+.018*math.sin(t*11); l.rotation_euler=(0,.018*math.sin(t*5.5),0)
        for p,sx,i in C: p.walk(t*1.8+.5*(i%2),.17); carpose(p,sx,t,i); p.live(t,((.0),-.05),.12,k=.15,dz=p.body.location.z,blink=False)
        y.live(t,(.55*math.sin(t*4),-.1),.0,k=.3,yaw=.35*math.sin(t*4),brow=.9); y.face(smile=-.5,w=.8); y.L=V((-.24,-.25,.86)); y.R=V((.24,-.25,.86)); q=glide(k); cam2(c,(1.55,-5.6,.75),(.75,-4.9,1.25),(0,-.4,1.35),(-.05,-1.0,1.45),q,-.07+.07*q)
    return u
@shot
def s_inlit():   # внутри носилок: из щели смотрят чужие глаза
    sky('#0a1228',.6); y=ME(); y.sit(.45); y.sat=True; y.root.location=(-.16,0,0); M=mat('#5a2030',rough=1); [IK(box((.06,.06,1.6),(x,.55,1.2),mat(tex='wood_dark',rough=.6,tint='#8a5a3a'),.01),.006) for x in(-.62,.62)]; o1,u1=curtain2(.80,1.7,(-.62,.55,.45),M,None,8,.03); o2,u2=curtain2(.20,1.7,(.47,.55,.45),M,None,3,.03); IK(box((1.4,1.2,.07),(0,.1,2.02),mat(tex='wood_dark',rough=.6,tint='#8a5a3a'),.01),.006); p=CAR(1); p.root.location=(.41,1.18,.02); W=light('AREA',(-1.0,-1.2,1.9),26,'#ffb070',.5,(0,0,1.2)); light('AREA',(.8,.2,2.0),7,'#8fb0ff',.4,(0,0,1.2)); light('AREA',(.9,2.2,2.2),70,'#8fb0ff',.7,(.36,1.2,1.4)); light('AREA',(.33,.62,1.25),5,'#9ab8ff',.2,(.41,1.18,1.45)); [setattr(q,'hide_render',True) for A_ in y.legs for z in A_ for q in grp(z)]; c=Cam(38)
    def u(t,k):
        u1(.0,t,.02); u2(.0,t,.02); b=ss(t,.30,.46); W.data.energy=10+22*max(0,math.sin(t*5.5+.5)); y.live(t,(.75*b,.05),.0,k=.1,yaw=.10*b,brow=.9,blink=False,dz=y.sitz+.012*math.sin(t*11)); y.face(smile=-.5,open=.08,w=.7); y.L=V((-.22,-.30,.80)); y.R=V((.22,-.30,.80)); p.live(t,(-.25,-.12),.10,yaw=-.25,k=.0,blink=False,dz=.012*math.sin(t*11+1)); q=glide(k); cam2(c,(-.10,-1.85,1.16),(.02,-1.55,1.20),(.03,0,1.17),(.07,.1,1.20),q,.03-.05*q)
    return u
def house(lp=True): 
    e=rhouse(4.2,5.2,3.2,0); K=[candel((s*1.5,-1.0,0),1.35,30,i) for i,s in enumerate((-1,1))] if lp else []; light('AREA',(-1.3,-3.4,2.8),46,'#ffd0a0',1.0,(0,-.4,1.2)); return e,K
@shot
def s_home():   # влетаешь домой и захлопываешь дверь
    sky('#1a2a50',.8); e,K=house(); y=ME(); l=light('AREA',(-.2,1.9,2.2),70,'#8fb0ff',.8,(0,-.6,.8)); T1=.34; bolt(e,(1.10,-.06,1.25))[1](0); c=Cam(31)
    def u(t,k):
        [f.u(t,1+.4*math.exp(-max(0,t-T1)*6)*(t>T1)) for _,f in K]; a=ei(t,-.05,T1); e.rotation_euler=(0,0,-1.25*(1-a)-.05*abs(math.sin(max(0,t-T1)*26))*math.exp(-max(0,t-T1)*9)); l.data.energy=70*(1-a); b=ss(t,T1-.16,T1+.10); y.root.location=(-.02+.06*b,-.95+.40*b,0); y.root.rotation_euler=(0,0,0); y.stand(ly=.10*(1-b),ry=-.22*(1-b)); y.live(t,(.4*(1-b),.0),.0,k=.3,lean=.16*(1-b)-.10*b,brow=.95,blink=False,yaw=.4*(1-b)); y.face(open=.40,w=.8,smile=-.2); y.L=V((-.34,.04,1.10)).lerp(V((-.36,.10,.92)),b); y.R=V((.36,.10,1.12)).lerp(V((.36,.10,.95)),b); q=glide(k); s2=shk(t,T1,.02,8); cam2(c,(.45,-4.1,1.25),(.12,-3.35,1.40),(0,-.4,1.25),(.03,-.5,1.28),q,-.05+.05*q,s2)
    return u
@shot
def s_bolt():   # засов
    e=empty((0,0,0)); D_=mat(tex='wood_dark',rough=.65,tint='#a8764c'); [IK(box((.30,.06,2.2),(-.45+.31*i,0,1.1),D_,.008,uv=.8),.006) for i in range(4)]; B=BRZ(.4); IK(box((1.3,.03,.10),(0,-.045,1.02),B,.006),.005); g,bu=bolt(None,(0,-.05,1.25)); g.scale=(1.25,)*3; H=armprop('hold','c_tgs','skin_r1',1); IK(box((.14,.10,2.3),(.42,-.03,1.15),mat(tex='wood_dark',rough=.7,tint='#7a5238'),.01,uv=.6),.008); light('AREA',(-.8,-1.4,2.0),34,'#ffc890',.5,(0,0,1.25)); light('AREA',(.8,-.8,.8),8,'#8fb0ff',.4,(0,0,1.25)); T1=.40; DU=dcloud(8,.16,3,'#d8c0a0',.16,.7); SP=splinters(10,5,s=.35); c=Cam(44)
    def u(t,k):
        a=ei(t,.10,T1); bu(a-.03*math.sin(max(0,t-T1)*60)*math.exp(-max(0,t-T1)*14)*(t>T1)); x=(-.10+.20*a-.16)*1.25; j=ss(t,T1+.10,T1+.35); f=V((x,-.05-.140*1.25-.01,1.25)); dd=V((.10,.80,.30)).normalized(); H.location=f-dd*(.075+.10*j)+V((0,0,-.02-.10*j)); orient(H,dd,1.4); DU(t-T1,(.16,-.10,1.25),.8,(0,-.2,-.1)); flysplit(SP,(.18,-.10,1.25),t-T1,.7,3); q=glide(k); s2=shk(t,T1,.010,9); cam2(c,(-.34,-1.25,1.42),(.0,-.98,1.30),(-.02,0,1.25),(.03,0,1.25),q,.08-.09*q,s2)
    return u
@shot
def s_exh():   # спиной к двери: выдох
    e,K=house(); bolt(e,(1.10,-.06,1.25))[1](1); y=ME(); y.root.location=(0,-.30,0); BR=Breath(y,1.4,.13,.40,'#fff0dc'); c=Cam(37)
    def u(t,k):
        [f.u(t) for _,f in K]; a=ss(t,.10,.62); y.stand(ly=-.10,ry=-.13,hip=.76-.05*a); y.live(t,(0,.15*(1-a)),.10+.92*a,k=.2,blink=False,lean=-.05,pitch=-.16*(1-a)+.10*a,dz=-.05*a+.035*(1-a),brow=.4-.8*a); y.face(open=.34*a,w=.45,smile=0); y.L=V((-.32,.06,.80)); y.R=V((.32,.06,.80)); BR.off=-.12; BR.u(t,1); [hide(q[1],a>.80) for q in y.eyes]; q=glide(k); cam2(c,(-.18,-2.65,1.32),(.03,-2.20,1.38),(0,-.3,1.24),(0,-.3,1.30),q,.03-.03*q)
    return u
KN=(.06,.22,.38)
@shot
def s_knock():   # стук за спиной
    e,K=house(); bolt(e,(1.10,-.06,1.25))[1](1); y=ME(); y.root.location=(0,-.30,0); DU=[dcloud(8,.26,3+i,'#d8c0a0',.16,1.0) for i in range(3)]; c=Cam(42)
    def u(t,k):
        z=sum(math.exp(-(t-a)*16)*math.sin((t-a)*70) for a in KN if t>a); [f.u(t,1-.25*abs(z)) for _,f in K]; e.location.y=-.02-.022*z; [D(t-a,((-.35,.4,.05)[i],-.12,2.15),.8,(0,-.1,-.5)) for i,(D,a) in enumerate(zip(DU,KN))]; b=ss(t,KN[0],KN[0]+.10); w=ss(t,.62,.85); y.stand(ly=-.10,ry=-.13,hip=.71); y.live(t,(-.65*w,.10*w),1.0-1.0*b,k=.08,blink=False,lean=-.03,dz=-.05-.012*z,pitch=.10*(1-b),yaw=-.16*w,brow=-.4+1.4*b,roll=.02*z); y.face(open=.30*(1-b)+.16*b,w=.45+.3*b,smile=-.4*b); [hide(q[1],b<.3) for q in y.eyes]; y.L=V((-.34,.10,.86)); y.R=V((.34,.10,.86)); q=glide(k); cam2(c,(.03,-2.02,1.40),(-.05,-1.48,1.40),(0,-.3,1.34),(0,-.3,1.37),q,.0+.05*q,.006*z)
    return u
@shot
def s_ch2():   # открыть или молчать: ухо к двери
    e,K=house(); bl,bu=bolt(e,(1.10,-.06,1.25)); bu(1); y=ME(); y.root.location=(-.12,-.46,0); y.root.rotation_euler=(0,0,.75); light('AREA',(.8,-1.7,2.0),16,'#8fb0ff',.5,(0,-.4,1.4)); c=Cam(40)
    def u(t,k):
        [f.u(t) for _,f in K]; a=ss(t,.0,.30); b=ss(t,.62,.78)-ss(t,.98,1.10); y.live(t,(.15+.5*b,.05-.3*b),.0,k=.08,roll=-.18*a,yaw=-.15,brow=.9,blink=False,lean=.0,dz=.004*math.sin(t*40)); y.face(open=.10,w=.6,smile=-.5); y.L=V((-.06,-.33,1.30)); y.R=V((.30,-.34,1.22)); y.eh=[V((-1,.1,-.7)),V((1,.1,-.6))]; q=glide(k); cam2(c,(.42,-2.3,1.40),(.18,-1.95,1.42),(.02,-.35,1.32),(.0,-.4,1.36),q,-.04+.05*q)
    return u
@shot
def s_ch2b():   # рука тянется к засову
    e=empty((0,0,0)); D_=mat(tex='wood_dark',rough=.65,tint='#a8764c'); [IK(box((.30,.06,2.2),(-.45+.31*i,0,1.1),D_,.008,uv=.8),.006) for i in range(4)]; B=BRZ(.4); IK(box((1.3,.03,.10),(0,-.045,1.02),B,.006),.005); g,bu=bolt(None,(0,-.05,1.25)); g.scale=(1.25,)*3; H=armprop('hold','c_tgs','skin_r1',1); IK(box((.14,.10,2.3),(.42,-.03,1.15),mat(tex='wood_dark',rough=.7,tint='#7a5238'),.01,uv=.6),.008); light('AREA',(-.8,-1.4,2.0),26,'#ffc890',.5,(0,0,1.25)); light('AREA',(.9,-.8,.9),12,'#8fb0ff',.4,(0,0,1.25)); G_=box((.012,.02,2.2),(.335,-.02,1.1),emat('#8fb0ff',2.2),0); T1=.88; c=Cam(44)
    def u(t,k):
        n=T0['sold']-T0['ch2b']; a=ss(t,T1-.02,T1+.13); bu(1-a); x=(-.10+.20*(1-a)-.16)*1.25; z=1-ss(t,.0,.62); j=.007*math.sin(t*47)*(1-a); f=V((x,-.05-.140*1.25-.01,1.25)); dd=V((.10,.80,.30)).normalized(); H.location=f-dd*(.075+.16*z)+V((j,0,-.02-.07*z+j)); orient(H,dd,1.4); q=glide(k); cam2(c,(.26,-1.20,1.10),(.10,-.90,1.22),(.0,0,1.25),(.02,0,1.25),q,-.08+.10*q)
    return u
def soldset(cloth=True,open_=1,far=0):
    sky('#16244a',.9); e=rhouse(4.2,5.2,3.2,0); e.rotation_euler=(0,0,-1.95*open_); p=PRT(); p.root.location=(0,.62,0); floor(14,14,mat(tex='basal',rough=.4,bump=.4),(0,7.1,-.02),.4); box((14,.3,8),(0,9,4),mat(tex='ins1',rough=1,tint='#5a6a9a'),0,uv=.16); TT=torchw((.95,.75,1.95),1.1,46,3); return e,p,TT
def holdslab(p,g,z=1.0,y=-.36):   # плита в руках перед грудью
    p.L=V((-.235,y+.03,z)); p.R=V((.235,y+.03,z)); p.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]
@shot
def s_sold():   # дверь открывается: преторианец
    e,p,TT=soldset(); l=light('AREA',(.2,3.2,3.4),260,'#8fb0ff',1.2,(0,.6,1.4)); light('AREA',(-1.1,-2.6,1.1),20,'#ffc890',.7,(0,.6,1.5)); y=ME(); y.root.location=(.62,-.95,0); y.root.rotation_euler=(0,0,pi-.25); c=Cam(28)
    def u(t,k):
        a=eo(t,.0,.52); e.rotation_euler=(0,0,-1.95*a); TT.u(t); p.live(t,(.05,-.35),.20,k=.12,anger=.7,pitch=.16,brow=-.3,blink=False); p.face(smile=-.5); p.L=V((-.24,-.20,.84)); p.R=V((.24,-.20,.84)); y.live(t,(0,.3),.0,k=.3,pitch=-.12,lean=-.10*a); side_(y); y.L=V((-.30,-.16,1.02)); q=glide(k); cam2(c,(-.36,-2.55,.62),(-.14,-1.75,.88),(.02,.6,1.30),(.0,.6,1.56),q,.07-.05*q)
    return u
def veil(par): 
    M=mat('#241c28',rough=1); g=empty((0,0,0),par); IK(loft([(-.02,.285,.085,6),(.30,.275,.080,6),(.62,.262,.075,6),(.74,.22,.065,4),(.86,.05,.05,2.4),(.875,.01,.02,2)],M,g,seg=44),.006); [IK(tube([(x,-.082+.012*(i%2),.70-.06*(i%2)),(x*1.03,-.095,.35),(x*1.06,-.105,-.03)],.017,M,g,smooth=True),.003) for i,x in enumerate((-.22,-.15,-.07,.0,.08,.16,.23))]; return g
@shot
def s_hands():   # вниз: в руках что-то накрытое
    e,p,TT=soldset(); light('AREA',(.2,3.2,3.4),200,'#8fb0ff',1.2,(0,.6,1.4)); K=light('AREA',(-.9,-1.4,1.9),34,'#ffc890',.6,(0,.2,1.0)); g=empty((0,.24,.74)); v=veil(g); c=Cam(38)
    def u(t,k):
        TT.u(t); p.live(t,(0,-.6),.30,k=.1,anger=.6,pitch=.20,blink=False); p.face(smile=-.4); p.L=V((-.25,-.27,.78)); p.R=V((.25,-.27,.78)); q=ss(k*.96+.02); cam2(c,(-.34,-1.90,1.62),(-.10,-1.50,1.14),(0,.5,1.60),(0,.25,1.10),q,-.04+.05*q)
    return u
@shot
def s_slab2():   # ткань сползает: твоя плита
    e,p,TT=soldset(); light('AREA',(.2,3.2,3.4),160,'#8fb0ff',1.2,(0,.6,1.4)); K=light('AREA',(-.9,-1.6,1.9),15,'#ffb880',.6,(0,.2,1.1)); g=empty((0,.24,.70)); st=stele('you',False,g,(0,.02,0),(0,0,0),1.06); v=veil(g); T1=P_('slab2','твоя плита')+.04; c=Cam(42)
    def u(t,k):
        TT.u(t); a=ei(t,T1-.12,T1+.26); v.location=(0,-.05*a,-1.05*a); v.scale=(1+.25*a,1+.9*a,1-.35*a); hide(v,a>.985); p.live(t,(0,-.6),.30,k=.1,anger=.6,pitch=.20,blink=False); p.face(smile=-.4); p.L=V((-.27,-.27,.78)); p.R=V((.27,-.27,.78)); z=back(t,T1+.18,T1+.36,1.6); K.data.energy=8+22*z; q=glide(k); cam2(c,(.20,-1.62,1.20),(-.02,-1.02,1.08),(0,.2,1.05),(0,.2,1.06),.35*q+.65*z,.04-.05*q,shk(t,T1+.3,.008,8))
    return u
def swp(t,a,b): return cl((t-a)/(b-a))
@shot
def s_silver():   # рукав стирает сажу — серебро
    floor(5,5,mat(tex='tiles_ch',rough=.4,tint='#a89a86'),(0,0,0),.4); plane(8,6,(0,2.2,2),mat(tex='pompr',rough=.9),uv=.38); IK(box((1.6,.8,.07),(0,.05,.54),mat(tex='wood_desk',rough=.5,tint='#b07a50'),.012,uv=.6),.006); g=stele('you',True,None,(0,0,.575),(0,0,0),.84); y=grinny(ME()); y.root.location=(.02,.50,.0); l=light('AREA',(-1.5,-1.4,1.9),40,'#fff4e0',.35,(0,0,1.1)); L2=light('AREA',(1.2,-1.0,2.2),24,'#ffe0b0',.5,(0,.2,1.2)); CD=plane(.5,1.8,(0,-1.4,1.1),emat('#fff6e6',5),(0,0,pi)); CD.visible_camera=False; CD.visible_diffuse=False; kc,F=candel((-.95,.75,0),1.3,30); c=Cam(40); SP=[prism([(math.cos(j*pi/4)*(.05 if j%2==0 else .010),math.sin(j*pi/4)*(.05 if j%2==0 else .010)) for j in range(8)],.001,emat('#ffffff',7),None,(0,0,-9)) for _ in range(5)]
    def u(t,k):
        F.u(t); a=ss(t,.02,.80); CD.location=(-1.8+3.6*a,-1.4,1.1); l.location=(-1.8+3.4*a,-1.5,1.7); aimL(l,(0,0,1.1)); y.live(t,(0,-.5),.0,k=.2,brow=1.0,pitch=.24,blink=False,lean=.10); y.smile(ss(t,.12,.34)); y.L=V((-.235,-.40,.86)); y.R=V((.235,-.40,.86))
        for i,o in enumerate(SP): q=(t-.12-.17*i); z=math.sin(cl(q/.34)*pi); o.location=V(((-.18,.17,-.13,.19,.02)[i],-.065,(1.14,1.06,.86,.70,1.24)[i])) if z>.02 else (0,0,-9); o.scale=(z*1.7,1,z*1.7); o.rotation_euler=(0,q*2,0)
        q=glide(k); cam2(c,(-.30,-1.85,1.06),(.10,-1.52,1.14),(0,.1,1.04),(0,.15,1.14),q,.05-.07*q)
    return u
@shot
def s_gift():   # подарки сыплются на стол
    floor(5,5,mat(tex='tiles_ch',rough=.4,tint='#a89a86'),(0,0,0),.4); plane(8,6,(0,2.2,2),mat(tex='pompr',rough=.9),uv=.38); IK(box((1.9,.95,.07),(0,.05,.54),mat(tex='wood_desk',rough=.5,tint='#b07a50'),.012,uv=.6),.006); S=SILV(.12); y=grinny(ME()); y.root.location=(.0,.72,.0); g=stele('you',True,None,(0,.18,.575),(0,0,0),.86); T1=P_('gift','Это подарок'); T2=P_('gift','И посуда'); R=mat('#c01c22',rough=.6); rb=empty((0,0,0),g); IK(box((.475,.085,.045),(0,0,.20),R,.004,parent=rb),.003); [IK(torus(.055,.016,(s*.055,-.055,.20),R,rb,(pi/2,0,0),n=18),.003) for s in(-1,1)]; IK(sph(.024,(0,-.062,.20),R,rb,seg=10),.003); [IK(tube([(0,-.055,.19),(s*.03,-.075,.10),(s*.055,-.070,.02)],.013,R,rb,smooth=True),.002) for s in(-1,1)]
    IT=[(bplate(None,(0,0,0),1.15,False,S),(-.42,-.12,.575)),(bplate(None,(0,0,0),1.0,False,S),(-.42,-.12,.618)),(goblet(None,(0,0,0),1.25,S),(.36,-.16,.575)),(bplate(None,(0,0,0),1.05,False,S),(.62,.05,.575)),(goblet(None,(0,0,0),1.05,S),(.52,-.24,.575)),(goblet(None,(0,0,0),1.2,S),(-.72,.02,.575)),(goblet(None,(0,0,0),1.1,S),(-.10,-.28,.575)),(bplate(None,(0,0,0),.85,False,S),(-.42,-.12,.658))]; light('AREA',(-1.4,-1.8,2.6),80,'#fff0d8',.9,(0,.2,.9)); light('AREA',(1.6,-1.0,2.0),40,'#ffd0a0',.8,(0,.2,1.0)); CD=plane(3,1.0,(0,-2.4,2.2),emat('#fff6e6',2.4),(.4,0,pi)); CD.visible_camera=False; CD.visible_diffuse=False; candel((-1.0,.95,0),1.35,26)[1].u(.3); c=Cam(34)
    def u(t,k):
        z=pop(t,T1,T1+.16,.10); rb.scale=(max(.01,z),)*3; hide(rb,z<.03); j=abs(math.sin(max(0,t-T1)*9)); y.live(t,(.1*math.sin(t*7),-.35),.06,k=.3,brow=.9,pitch=.10,dz=.035*j); y.smile(1); h=.5+.5*math.sin(t*20); y.L=V((-.14-.04*h,-.34,1.26)); y.R=V((.14+.04*h,-.34,1.26)); y.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]
        for i,(o,p) in enumerate(IT): q=t-(T2-.10+.075*i); v=V(p); f=cl(q/.16); zz=.9*(1-f*f)+(.05*abs(math.sin((q-.16)*17))*math.exp(-(q-.16)*8) if q>.16 else 0); o.location=v+V((0,0,zz)) if q>0 else (0,0,-9); o.rotation_euler=(.12*math.sin(q*30)*math.exp(-max(0,q-.16)*9)*(q>.16),0,i)
        q=glide(k); cam2(c,(.35,-2.35,1.45),(-.15,-1.95,1.28),(0,.3,.98),(0,.3,1.04),q,-.05+.08*q)
    return u
@shot
def s_gshad():   # «и даже тень»: сдёргиваешь чёрное покрывало, а под ним живой человек с той же серьгой
    e,K=house(); a0=SHD(True); b0=grinny(SLV()); T1=P_('gshad','И даже')+.60; [setattr(p.root,'location',(.10,-.62,0)) for p in(a0,b0)]; y=grinny(ME()); y.root.location=(-.86,-1.0,0); y.root.rotation_euler=(0,0,1.05); light('AREA',(1.2,-2.4,2.4),44,'#ffd0a0',.8,(0,-.6,1.3)); BKL=BLK(.55); CK=empty((0,0,0)); NN=26; NJ=12
    vs=[(0,0,0)]*(NN*NJ); fs=[(j*NN+i,j*NN+(i+1)%NN,(j+1)*NN+(i+1)%NN,(j+1)*NN+i) for j in range(NJ-1) for i in range(NN)]; ck=IK(obj('ck',mesh(vs,fs),BKL,CK),.008); DU=dcloud(9,.5,5,'#e8dcc8',.22,.8); c=Cam(33)
    PR=[(0,.29,.22),(.35,.27,.21),(.7,.31,.25),(1.0,.325,.26),(1.25,.30,.26),(1.36,.23,.27),(1.52,.235,.275),(1.68,.22,.24),(1.79,.15,.17),(1.83,.05,.05),(1.835,.03,.03),(1.84,.005,.005)]
    def cloth(f,hd):   # f 0 — на человеке, 1 — в руке
        co=[]
        for jj,(z,rx,ry) in enumerate(PR):
            u=jj/(NJ-1); g=cl(f*1.7-.7*(1-u)); g=g*g*(3-2*g); tz=hd.z+.05-.75*(1-u)*(1-.5*f)
            for n in range(NN): a=2*pi*n/NN; w=1+.10*math.sin(a*6+jj)*g; x0=V((.10+rx*math.cos(a),-.62+ry*math.sin(a),z)); r=.16*(1-u)+.03; x1=V((hd.x+r*math.cos(a)*w+.30*(1-u)*(1-f),hd.y+r*math.sin(a)*w,tz+.03*math.sin(a*4))); co.append(x0.lerp(x1,g)+V((0,0,.16*math.sin(g*pi))))
        for v,p in zip(ck.data.vertices,co): v.co=p
        ck.data.update()
    def u(t,k):
        [f.u(t) for _,f in K]; on=t>=T1-.02; hide(a0.root,on); hide(b0.root,not on); hide(CK,not on)
        for A_,B_,f_ in b0.legs: hide(A_,True)
        for A_,B_,f_ in a0.legs: hide(A_,True)
        w=ss(t,T1-.02,T1+.30); r=ss(t,T1-.34,T1-.06)
        if on: z=ss(t,T1+.16,T1+.48); b0.live(t,(-.45*z,-.05),.9*(1-z)+.06,k=.2,brow=.7*z,roll=.05*z,blink=False,pitch=.10*(1-z)); b0.smile(.75*z); side_(b0); ar=ss(t,T1+.08,T1+.34); b0.L=V((-.20,-.03,.76)).lerp(b0.L,ar); b0.R=V((.20,-.03,.76)).lerp(b0.R,ar); [hide(q[1],z<.2) for q in b0.eyes]; [setattr(o,'hide_render',True) for q in b0.eyes for o in q[1].children if abs(o.location.x)>1e-5 and z<.7]
        else: a0.live(t,(-.25,-.05),.06,k=.2,blink=False); side_(a0); a0.mouth.hide_render=a0.mop.hide_render=a0.teeth.hide_render=True; [setattr(q[4],'hide_render',True) for q in a0.eyes]
        y.live(t,(.3,.05),.08,k=.3,brow=.8,lean=.06*r-.10*w,twist=-.3*w); y.smile(.9); y.L=V((-.24,-.16,.86)); y.R=V((.24,-.14,.86)).lerp(V((.10,-.50,1.42)),r).lerp(V((.42,-.02,1.36)),w); y.eh[1]=V((1,.1,-.4)); y.solve(); bpy.context.view_layer.update(); hd=y.arm[1][2].matrix_world@V((0,0,-.07))
        if on: cloth(w,hd)
        DU(-1,(.1,-.85,.9),1,(0,-.1,0)); q=glide(k); cam2(c,(.42,-3.7,1.25),(.18,-3.0,1.40),(-.16,-.7,1.12),(-.06,-.7,1.22),q,-.05+.05*q)
    return u
@shot
def s_kind():   # «какой он…»: ты в умилении
    floor(5,5,mat(tex='tiles_ch',rough=.4,tint='#a89a86'),(0,0,0),.4); plane(8,6,(0,2.2,2),mat(tex='pompr',rough=.9),uv=.38); IK(box((1.6,.8,.07),(0,.05,.70),mat(tex='wood_desk',rough=.5,tint='#b07a50'),.012,uv=.6),.006); g=stele('you',True,None,(-.16,-.02,.735),(0,0,.22),.92); y=grinny(ME()); y.root.location=(.16,.56,0); light('AREA',(-1.4,-1.8,2.4),60,'#ffe6c4',.9,(0,.2,1.2)); light('AREA',(1.4,-.6,1.8),20,'#ffb070',.6,(0,.3,1.2)); CD=plane(1.6,1.8,(.8,-1.8,1.4),emat('#fff0d8',2.0),(0,0,pi-.4)); CD.visible_camera=False; CD.visible_diffuse=False; candel((-1.0,.95,0),1.35,26)[1].u(.3); c=Cam(41)
    def u(t,k): a=ss(t,0,.4); y.live(t,(-.10,.25),.30+.08*a,k=.2,brow=.7,roll=-.20*a,yaw=-.12,lean=.10,blink=False); y.smile(.85); y.L=V((-.40,-.52,1.06)); y.R=V((.0,-.50,1.02)); q=glide(k); cam2(c,(.25,-1.75,1.30),(.10,-1.45,1.33),(.05,.3,1.26),(.08,.3,1.30),q,-.03+.05*q)
    return u
@shot
def s_dgrin():   # врезка: та самая улыбка
    sky('#1a0408',.5); plane(9,7,(0,2.4,2),mat('#5a0f18',tex='mbp',rough=.9),uv=.4); e=DOM(); light('AREA',(-.9,-1.6,2.3),30,'#ffe0c0',.5,(0,0,1.4)); light('AREA',(1.2,1.5,2.4),90,'#ff4a30',.8,(0,0,1.4)); light('AREA',(0,-1.0,.7),6,'#ff2a1a',.4,(0,0,1.4)); c=Cam(44)
    def u(t,k): e.live(t,(0,.0),.20,k=.1,roll=.10,pitch=.03,blink=False,brow=.6); e.smile(1.0); side_(e); q=glide(k); cam2(c,(.05,-1.62,1.45),(-.04,-1.14,1.42),(0,0,1.40),(0,0,1.37),q,.02+.06*q)
    return u
@shot
def s_run2():   # «Беги»: улыбка сползает, комната уезжает
    floor(5,14,mat(tex='tiles_ch',rough=.4,tint='#a89a86'),(0,4,0),.4); [plane(14,4,(s*1.9,4,2),mat(tex='pompr',rough=.9),(0,0,-s*pi/2),uv=.38) for s in(-1,1)]; plane(5,4,(0,8,2),mat('#0a0608',rough=1)); y=grinny(ME()); K=light('AREA',(-1.0,-1.8,2.3),50,'#ffe6c4',.8,(0,0,1.3)); R=light('AREA',(0,-1.2,.6),0,'#ff2a1a',.5,(0,0,1.3)); B=light('AREA',(1.2,1.4,2.4),50,'#ffb070',.8,(0,0,1.3)); [candel((s*1.4,1.5+1.9*i,0),1.35,16,i)[1].u(.3) for i in range(3) for s in(-1,1)]; T1=P_('run2','Беги'); c=Cam(50)
    def u(t,k):
        a=ss(t,T1-.02,T1+.16); y.live(t,(0,.0),.25*(1-a),k=.1,brow=.6+.4*a,blink=False,roll=-.12*(1-a),pitch=-.03*a); (y.smile(.85*(1-a)) if a<.9 else (y.smile(0),y.face(smile=-.6,open=.26,w=.65))); side_(y); K.data.energy=50-36*a; R.data.energy=13*a; B.data.energy=50*(1-.6*a); z=ss(t,T1-.05,T0['stay']-T0['run2']); lens=52-30*z; d=2.05*lens/52*1.0; c.look((0,-d,1.40),(0,0,1.36),.05*z,lens)
    return u
# ================================================================ НО ТЫ НЕ БЕЖИШЬ
@shot
def s_stay():   # ты и бывшая тень у лампы
    floor(5,5,mat(tex='tiles_ch',rough=.5,tint='#5a5248'),(0,0,0),.4); plane(8,6,(0,2.4,2),mat(tex='pompr',rough=.9,tint='#a08080'),uv=.38); IK(box((1.7,.8,.07),(0,-.05,.62),mat(tex='wood_desk',rough=.5,tint='#8a5a3a'),.012,uv=.6),.006); y=ME(); y.root.location=(0,.42,0); sitdown(y,.45,(0,.42,0)); p=SLV(); p.root.location=(.42,1.05,0); l,F=olamp(None,(.24,-.18,.655),(0,0,.5),1.5,26); g=stele('you',True,None,(-.30,-.10,.655),(-.0,0,.35),.70); light('AREA',(-1.4,-1.2,2.6),12,'#8fb0ff',.8,(0,.3,1.2)); light('AREA',(1.4,2.0,2.8),50,'#8f9aff',.9,(0,.6,1.3)); c=Cam(37)
    def u(t,k):
        F.u(t); a=ss(t,.30,.85); y.live(t,(-.25*(1-a),-.35*(1-a)+.02),.05+.12*a,k=.1,anger=.95*a,brow=-.5*a,pitch=.16*(1-a)+.04,blink=t<.25); y.face(smile=-.35,w=.85); y.L=V((-.22,-.40,.90)); y.R=V((.22,-.40,.90)); side_(p); p.live(t,(-.25,-.3+.3*a),.12,k=.2,pitch=.10,anger=.3*a); p.face(smile=-.2); q=glide(k); cam2(c,(-.42,-2.35,1.05),(-.10,-1.85,1.14),(.06,.4,1.10),(.06,.4,1.16),q,.05-.05*q)
    return u
@shot
def s_band():   # повязка наматывается на руку
    plane(6,4,(0,1.6,1.4),mat(tex='pompr',rough=.9,tint='#806060'),uv=.38);     IK(box((1.9,1.0,.07),(0,0,.62),mat(tex='wood_desk',rough=.5,tint='#8a5a3a'),.012,uv=.6),.006); l,F=olamp(None,(-.34,.26,.655),(0,0,-.6),1.5,16); H=armprop('fist',mat('#efe8da',tex='c_tgs',rough=.9),'skin_r1',1); [setattr(o,'hide_render',False) for o in grp(H)]; M=mat('#e9e0cc',tex='turb',rough=1); LN=.44; ar=IK(loft([(.0,.046,.044),(.10,.052,.050),(.30,.060,.058),(.5,.064,.062)],mat('#c99a78',tex='skin_r1',rough=.62,bump=.12),None,seg=24),.004); O=[]
    for o in [o for o in H.children if o.type=='MESH' and o.data.vertices and max(v.co.z for v in o.data.vertices)>.5]: o.location.z=.42
    ar.parent=H; N=13
    for j in range(N): r=.056+.0008*j; o=IK(torus(r,.0155,(0,0,.02+.030*j),M,H,(.20*(-1)**j,.12,0),n=24),.0035); O.append(o)
    H.location=(.10,-.06,.80); orient(H,(-.86,-.26,-.20),.7); K2=armprop('hold','c_tgs','skin_r1',-1); tp=tube([(0,0,0)]*4,.016,M,None,smooth=True); light('AREA',(-.8,-1.2,2.2),30,'#ffd0a0',.6,(0,0,.8)); light('AREA',(1.0,.9,1.8),16,'#8fb0ff',.6,(0,0,.8)); c=Cam(42)
    def u(t,k):
        F.u(t); w=.75*k+.25*ss(k); n=4+10*w; bpy.context.view_layer.update(); [setattr(o,'hide_render',j>n) for j,o in enumerate(O)]; m=H.matrix_world; z=.02+.030*min(N-1,n); a=2.0+w*2.8*2*pi; e0=m@V((.066*math.cos(a),.066*math.sin(a),z)); hp=m@V((.17*math.cos(a),.17*math.sin(a),z+.02))+V((0,-.10,.05)); K2.location=hp-V((-.55,.35,-.62)).normalized()*.10; orient(K2,(-.55,.35,-.62),.5); setpts(tp,[tuple(e0),tuple(e0.lerp(hp,.35)+V((0,0,-.01))),tuple(e0.lerp(hp,.7)),tuple(hp)]); q=glide(k); cam2(c,(-.10,-1.32,1.46),(.12,-1.12,1.32),(.24,.02,.90),(.28,.02,.92),q,.10-.14*q)
    return u
@shot
def s_week():   # семь дней: одно и то же, меняется только свет
    mhall(14,3.6,4.2,-6,2.6,True,False,True); [plane(14,3.6,(s*1.78,1,2.3),mat(tex='mbp',rough=.6),(0,0,-s*pi/2),uv=.4) for s in(-1,1)]; y=ME(); bandage(y,1); G=[PRT(seed=330+i) for i in range(2)]; [(setattr(p.root,'location',(s*1.25,1.6,0)),setattr(p.root,'rotation_euler',(0,0,-s*.5))) for p,s in zip(G,(-1,1))]; K=light('AREA',(-1.2,-2.8,2.8),0,'#ffe0b0',1.0,(0,0,1.2)); B=light('AREA',(1.2,2.4,3.2),0,'#8fb0ff',1.0,(0,0,1.2)); D=[(150,'#ffe0b0',60,'#ffd0a0'),(40,'#ff9a60',90,'#8f9aff'),(130,'#fff0d8',70,'#ffe0b0'),(60,'#8fb0ff',130,'#8fb0ff'),(170,'#ffd090',50,'#ff9a78'),(50,'#ff8a50',100,'#a890ff'),(140,'#ffe6c4',70,'#8fb0ff')]; c=Cam(32); N=T0['used']-T0['week']
    def u(t,k):
        i=min(6,int(t/N*7)); q=(t/N*7)%1; a,ca,b,cb=D[i]; K.data.energy=a; K.data.color=lin(ca); B.data.energy=b; B.data.color=lin(cb); y.walk(t*2.6+i*.37,.18); y.root.location=(((-.12,.16,-.05,.12,-.16,.06,0)[i]),.5-1.1*t,0); side_(y); y.R=V((.15,-.30,1.02)); y.eh[1]=V((1,.1,-.6)); y.live(t,((.2,-.2,.1,-.3,.25,-.1,0)[i],0),.10,k=.2,dz=y.body.location.z,blink=False,anger=.25); y.face(smile=(.1,-.1,.3,.0,.2,.1,-.1)[i]); [p.live(t,(0,0),.1+.08*i,k=.3) for p in G]; [(setattr(p,'L',V((-.24,-.2,.85))),setattr(p,'R',V((.24,-.2,.85)))) for p in G]; c.look(((.35,-.35,.10,-.25,.3,-.1,0)[i],-2.95+.25*q-.0*i,(1.0,1.5,1.25,1.7,.9,1.45,1.3)[i]),((.02,0,.05,0,.0,.03,0)[i],.3,1.16),(.05,-.05,.03,-.06,.04,-.03,0)[i])
    return u
@shot
def s_used():   # стражник косится на повязку, зевает, пропускает
    mhall(12,3.6,4.2,-5,2.6,True,False,True); [plane(12,4.2,(s*1.78,1,2.1),mat(tex='mbp',rough=.6),(0,0,-s*pi/2),uv=.4) for s in(-1,1)]; p=PRT(); p.root.location=(.42,.55,0); p.root.rotation_euler=(0,0,-.35); y=ME(); bandage(y,1); light('AREA',(-1.5,-2.4,2.8),100,'#ffe0b0',1.0,(0,0,1.3)); light('AREA',(1.4,2.6,3.0),70,'#ff9a78',.9,(0,.5,1.4)); [candel((s*1.35,2.2,0),1.4,20,i)[1].u(.4) for i,s in enumerate((-1,1))]; c=Cam(35)
    def u(t,k):
        y.walk(t*1.9,.18); y.root.location=(-.42,.55-1.0*t,0); y.root.rotation_euler=(0,0,0); side_(y); y.R=V((.13,-.30,1.02)); y.eh[1]=V((1,.1,-.6)); y.live(t,(.30,-.0),.12,k=.1,dz=y.body.location.z,blink=False); y.face(smile=.25); a=ss(t,.10,.22)-ss(t,.40,.52); b=ss(t,.46,.68); p.live(t,(-.55*a,-.50*a+.1*b),.10+.92*b,k=.1,pitch=.10*a-.20*b,yaw=-.15*a,blink=False,brow=.2+.4*b); p.face(open=.85*b,w=.7,smile=-.2); [hide(q[1],b>.8) for q in p.eyes]; p.L=V((-.24,-.2,.85)); p.R=V((.24,-.2,.85)); q=glide(k); cam2(c,(-.25,-2.65,1.20),(.12,-2.45,1.38),(.05,.4,1.22),(.18,.5,1.38),q,.05-.06*q)
    return u
# ================================================================ ПЯТЫЙ ЧАС
def dialset():
    D_=plane(6,6,(0,0,0),mat(tex='dial',rough=.28,spec=.5),(-pi/2,0,0)); return D_
@shot
def s_fifth():   # солнечные часы: тень подползает к V
    plane(9,9,(0,0,0),mat(tex='dial',rough=.30,spec=.5),(-pi/2,0,0)); G=GOLD(.25); IK(cyl(.16,.14,(0,-4.1,.07),G),.01); IK(prism([(-.10,0),(.10,0),(.05,2.0),(0,2.12),(-.05,2.0)],.16,mat(tex='mbp',rough=.5),None,(0,-4.1,.1),bevel=.01),.010); S=light('SUN',(0,0,20),4.2,'#ffcf90',.006,(1,1,-1)); light('AREA',(0,-3,6),60,'#8fa8ff',3,(0,1,0)); RG=IK(torus(.44,.022,(0,0,.02),emat('#ff2418',4),None,n=40),.004); av=pi+pi*4.5/12; ctr=V((0,-4.5*.914,0)); PV_=ctr+V((math.cos(av),-math.sin(av),0))*(1180/2048*9); RG.location=PV_+V((0,0,.02)); c=Cam(34)
    def u(t,k):
        q=ss(t,.0,.42); a=av+.42*(1-q); d=V((math.cos(a),-math.sin(a),0)); aimL(S,V(S.location)+V((d.x,d.y,-.42))); z=pop(t,.30,.42,.2); RG.scale=(max(.01,z*(1+.05*math.sin(t*30))),)*2+(1,); g=glide(k); cam2(c,PV_+V((.9,-3.0,3.6)),PV_+V((.25,-1.5,2.5)),PV_+V((.35,-.4,0)),PV_,ss(g),.12-.10*g)
    return u
def fhall(glow=1):   # зеркальный зал финала
    deep(5,8); mhall(12,3.0,4.2,-6,2.4,True,True,False); G=GOLD(.3); [IK(box((.05,.07,3.3),(s*1.485,-4.9+2.4*i,2.2),G,.012),.005) for s in(-1,1) for i in range(5)]
@shot
def s_asks():   # вспотевший император мечется и спрашивает слугу
    fhall(); e=DOM(hands=('relax','point')); p=SLV(); p.root.location=(.62,.75,0); p.root.rotation_euler=(0,0,-.55); F=[candel((s*1.18,yy,0),1.4,18,i) for i,(s,yy) in enumerate(((-1,2.2),(1,2.6)))]; light('AREA',(-.9,-2.0,2.8),70,'#ffe6c4',.8,(0,.2,1.3)); l=light('AREA',(.4,3.6,3.4),80,'#ffb890',1.0,(0,.5,1.3)); l.visible_glossy=False; SW=[IK(sph(.0125,(0,0,0),mat('#c8e6fa',rough=.04,spec=1,emit=.25),e.head,(.75,.6,1.35),10),.0016) for _ in range(6)]; T1=P_('asks','Он спрашивает'); TE=ph('Он спрашивает',1)-T0['asks']; c=Cam(34)
    def u(t,k):
        [f.u(t) for _,f in F]; a=ss(t,.10,.55); e.root.location=(-.55+.28*a,.15,0); e.root.rotation_euler=(0,0,-.35+1.15*a); e.walk(min(t,.55)*2.2,.16*(1-a)+.001); e.live(t,(.35,.05),.0,k=.3,anger=.25,brow=.8,dz=e.body.location.z+.004*math.sin(t*38),lean=.10*a,blink=False,pitch=-.03); e.smile(0); e.face(smile=-.5,open=talk(t,T1,TE,6.0),w=.85); e.L=V((-.27,-.12,.80)); e.R=V((.27,-.03,.75)).lerp(V((.20,-.44,1.18+.03*math.sin(t*16))),a); e.eh[1]=V((.9,.1,-.8)); side_(p); p.live(t,(.1,-.45),.18,k=.2,pitch=.16,lean=.10); p.face(smile=-.15)
        for i,o in enumerate(SW): q=(t*.75+i*.37)%1; x=(-.11,.12,-.055,.085,-.13,.03)[i]; z=.325-.20*q*q; o.location=(x*(1+.12*q),e.front(z,min(.13,abs(x)))-.004,z)
        q=glide(k); cam2(c,(.10,-3.0,1.30),(.02,-2.35,1.42),(.02,.3,1.24),(.05,.3,1.32),q,.05-.06*q)
    return u
@shot
def s_sixth():   # «Шестой», врёт слуга; серьга блестит
    fhall(); p=grinny(SLV()); side_(p); candel((-1.1,1.9,0),1.4,20,2)[1].u(.3); light('AREA',(-.9,-1.5,2.2),34,'#ffe0b8',.5,(0,0,1.4)); l=light('AREA',(1.0,1.6,2.6),60,'#ff9a78',.8,(0,0,1.4)); l.visible_glossy=False; T1=P_('sixth','«Шестой»'); TE=T1+.46; TV=ph('«Шестой»',1)-.42-T0['sixth']; ST=prism([(math.cos(j*pi/4)*(.05 if j%2==0 else .009),math.sin(j*pi/4)*(.05 if j%2==0 else .009)) for j in range(8)],.001,emat('#fff2c0',8)); c=Cam(44)
    def u(t,k):
        a=ss(t,TV-.12,TV+.10); p.live(t,(-.45*(1-a)+.02,-.25*(1-a)),.16+.10*a,k=.08,pitch=.12*(1-a),blink=False,brow=-.1+.3*a,yaw=-.22*(1-a)); p.smile(.42*a) if a>.05 else (p.smile(0),p.face(smile=-.05,open=talk(t,T1,TE,5.0),w=.7)); p.solve(); bpy.context.view_layer.update(); z=math.sin(cl((t-TV-.05)/.34)*pi); ST.location=p.ear.matrix_world.translation+V((.012,-.05,-.018)) if z>.02 else (0,0,-9); ST.scale=(z*1.2,1,z*1.2); ST.rotation_euler=(0,t*3,0); q=glide(k); cam2(c,(-.16,-1.70,1.42),(.10,-1.22,1.45),(0,0,1.40),(.03,0,1.41),q,-.04+.05*q)
    return u
@shot
def s_relief():   # выдыхает, вытирает лоб
    fhall(); e=DOM(); e.root.location=(0,.1,0); F=[candel((s*1.18,2.0,0),1.4,18,i) for i,s in enumerate((-1,1))]; light('AREA',(-.9,-2.0,2.6),60,'#ffe6c4',.7,(0,.2,1.4)); l=light('AREA',(.8,2.6,3.0),70,'#ffb890',1.0,(0,.2,1.4)); l.visible_glossy=False; c=Cam(40)
    def u(t,k):
        [f.u(t) for _,f in F]; a=ss(t,.14,.62); b=ss(t,.50,.95); e.live(t,(0,.25*(1-a)),.05+.95*a*(1-b)+.12*b,k=.1,blink=False,lean=.04,pitch=-.14*(1-a)+.06*a,dz=.04*(1-a)-.03*a,brow=.6-.6*a+.4*b); e.smile(0) if b<.15 else e.smile(.8*b); (b<.15 and e.face(smile=.0,open=.30*a,w=.5)); [hide(q[1],.35<a and b<.25) for q in e.eyes]; e.L=V((-.27,-.03,.75)); e.R=V((.27,-.03,.75)).lerp(V((.13-.20*b,-.235,1.60)),a); e.eh[1]=V((1,.0,-.2)); q=glide(k); cam2(c,(.20,-2.35,1.36),(.02,-1.90,1.42),(0,.1,1.34),(0,.1,1.40),q,.03-.04*q)
    return u
@shot
def s_enter():   # двери распахиваются: ты
    deep(4,7); mhall(9,3.6,4.4,-5.2,2.6,False,False,True,'mbf',.10); [mirwall(9,3.5,(s*1.80,-.7,2.3),-s*pi/2,.03) for s in(-1,1)]; g,ud=bigdoor(2.6,2.0,3.4); W=mat(tex='mbp',rough=.6); [box((3,.3,4.6),(s*(1.22+1.5),2.6,2.3),W,0,uv=.4) for s in(-1,1)]; box((2.44,.3,1.1),(0,2.6,4.1),W,0,uv=.4); box((9,.2,9),(0,7.0,3),emat('#ffd090',1.7),0); floor(9,5,mat(tex='mbf',rough=.3),(0,5.1,-.01),.42); S=light('AREA',(0,4.9,2.6),0,'#ffd8a0',2.0,(0,-1.5,.4)); y=ME(); bandage(y,1); light('AREA',(-1.2,-3.0,2.8),22,'#8fa8ff',1.0,(0,1,1.2)); T1=.10; BM=[hbeam((s*.45,2.4,2.2),(s*1.3,-3.6,.0),.4,1.3,.9,.02,'#ffdca8') for s in(-1,1)]; sl=stele('dom',True,None,(0,0,0),(0,0,0),.62); c=Cam(31)
    def u(t,k):
        a=eo(t,T1,T1+.40); ud(-1.45*a+.06*math.sin(t*24)*math.exp(-t*5)*a); S.data.energy=560*a; [setattr(m.node_tree.nodes['MX'].inputs[0],'default_value',.022*a) for _,m in BM]; y.walk(max(0,t-.30)*1.7,.18); y.root.location=(0,3.15-1.05*max(0,t-.25),0); side_(y); y.R=V((.13,-.30,1.00)); y.eh[1]=V((1,.1,-.6)); y.L=V((-.30,-.10,.80)); y.live(t,(0,.0),.16,k=.05,dz=y.body.location.z,blink=False,anger=.5); y.face(smile=-.1); y.solve(); bpy.context.view_layer.update(); sl.location=y.arm[0][2].matrix_world.translation+V((-.03,.0,-.42)); sl.rotation_euler=(0,.05,1.35); q=glide(k); cam2(c,(-.35,-3.6,.75),(-.05,-2.5,1.10),(0,2.6,1.55),(0,2.2,1.35),q,.05-.05*q)
    return u
@shot
def s_with():   # идёшь через зеркала с плитой
    deep(7,9); mhall(12,2.5,4.0,-4,2.4,True,True,False); G=GOLD(.3); [IK(box((.05,.07,3.1),(s*1.235,-2.9+2.3*i,2.1),G,.012),.005) for s in(-1,1) for i in range(5)]; y=ME(); bandage(y,1); F=[candel((s*1.02,yy,0),1.35,18,i) for i,(s,yy) in enumerate(((1,3.6),(-1,2.6),(-1,5)))]; light('AREA',(-.5,-1.4,3.4),64,'#ffe6c4',1.0,(.2,1.6,1.2)); l=light('AREA',(.2,4.4,3.5),90,'#ffb890',1.2,(.2,1.8,1.2)); l.visible_glossy=False; sl=stele('dom',True,None,(0,0,0),(0,0,0),.72); c=Cam(27)
    def u(t,k):
        [f.u(t) for _,f in F]; y.walk(t*1.7+.2,.18); y.root.location=(.26,2.6-.85*t,0); y.live(t,(-.1,.02),.18,k=.05,dz=y.body.location.z,blink=False,anger=.5); y.face(smile=-.05); y.L=V((-.19,-.30,.86)); y.R=V((.19,-.30,.86)); y.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]; sl.location=V(y.root.location)+V((0,-.30,.62+y.body.location.z)); sl.rotation_euler=(-.05,0,pi); q=glide(k); cam2(c,(-.95,-.55,1.42),(-.80,-.95,1.30),(.80,2.0,1.20),(.62,1.2,1.16),q,-.03+.05*q)
    return u
@shot
def s_nameon():   # плита поворачивается…
    fhall(); y=ME(); bandage(y,1); y.root.location=(0,.45,0); g=empty((0,.02,.80)); sl=stele('dom',True,g,(0,0,-.10),(0,0,0),.92); K=light('AREA',(-1.0,-1.5,2.2),30,'#fff0d8',.5,(0,0,1.1)); light('AREA',(1.0,-1.2,1.6),14,'#ffb070',.5,(0,0,1.1)); l=light('AREA',(.6,2.6,3.0),70,'#ffb890',1.0,(0,.2,1.4)); l.visible_glossy=False; CD=plane(1.2,1.8,(1.2,-1.9,1.3),emat('#fff0d8',2.4),(0,0,pi+.5)); CD.visible_camera=False; CD.visible_diffuse=False; candel((-1.15,1.8,0),1.4,20,2)[1].u(.3); N=T0['his']-T0['nameon']; c=Cam(38)
    def u(t,k):
        a=ss(t,.30,N+.10); r=pi*(1-.60*a); g.rotation_euler=(0,0,r); y.live(t,(0,.0),.22,k=.05,blink=False,anger=.6,pitch=.04); y.face(smile=.0); hx=.24*abs(math.cos(r))+.05; y.L=V((-hx,-.42-.10*math.sin(r)*0,.98)); y.R=V((hx,-.42,.98)); y.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]; q=glide(k); cam2(c,(.22,-2.05,1.18),(-.02,-1.62,1.14),(0,.1,1.20),(0,.1,1.20),q,-.05+.05*q)
    return u
@shot
def s_his():   # «ДОМИЦИАН»
    fhall(); y=ME(); bandage(y,1); y.root.location=(0,.45,0); g=empty((0,.02,.80)); sl=stele('dom',True,g,(0,0,-.10),(0,0,0),.92); light('AREA',(-1.0,-1.5,2.2),40,'#fff0d8',.5,(0,0,1.1)); R=light('AREA',(.8,-1.0,.6),0,'#ff2a1a',.5,(0,0,1.1)); CD=plane(1.4,1.8,(1.4,-1.9,1.3),emat('#fff0d8',2.6),(0,0,pi+.6)); CD.visible_camera=False; CD.visible_diffuse=False; T1=P_('his','его'); c=Cam(42)
    def u(t,k):
        a=back(t,-.02,T1+.10,1.4); g.rotation_euler=(0,0,pi*.40*(1-a)); y.live(t,(0,.0),.22,k=.05,blink=False,anger=.6,pitch=.04); y.L=V((-.25,-.42,.98)); y.R=V((.25,-.42,.98)); y.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]; z=ss(t,T1-.03,T1+.09); R.data.energy=10*z; q=glide(k); s2=shk(t,T1+.05,.010,8); p=mix((-.02,-1.62,1.14),(.0,-1.02,1.03),z); c.look(V(p)+V((s2,.06*q*-1,s2)),(0,0,mix(1.20,1.035,z)),.03*z)
    return u
@shot
def s_looks():   # он медленно поднимает глаза
    fhall(); e=DOM(); e.root.location=(0,.05,0); sl=stele('dom',True,None,(0,-.42,.62),(-.20,0,pi),.62); l0=light('AREA',(0,-.75,1.0),11,'#dfe8ff',.35,(0,0,1.4)); nolight(l0,sl); K0=light('AREA',(-1.0,-1.6,2.3),24,'#ffe6c4',.6,(0,.1,1.4)); nolight(K0,sl); l=light('AREA',(.7,2.4,2.9),70,'#ff8a68',.9,(0,.1,1.4)); l.visible_glossy=False; [candel((s*1.18,2.2,0),1.4,14,i)[1].u(.3) for i,s in enumerate((-1,1))]; T1=P_('looks','Он поднимает')+.30; c=Cam(43)
    def u(t,k):
        a=ss(t,T1,T1+.55); b=ss(t,.0,T1); e.live(t,(0,-.72*(1-a)+.04*a),.24*(1-a),k=.0,pitch=.22*(1-a)-.02*a,blink=False,brow=.2+.75*a,dz=.003*math.sin(t*44)*a); e.smile(.55*(1-b)) if b<.95 else (e.smile(0),e.face(smile=-.45,open=.04+.20*a,w=.7)); e.L=V((-.17,-.38,.96)); e.R=V((.17,-.38,.96)); q=ss(k); cam2(c,(.10,-1.95,1.40),(.02,-1.38,1.41),(0,0,1.32),(0,0,1.40),q,.04-.05*q)
    return u
@shot
def s_smile():   # а ты… улыбаешься
    fhall(); y=grinny(ME()); y.root.location=(0,.05,0); K=light('AREA',(-.9,-1.5,2.3),42,'#ffe6c4',.5,(0,0,1.4)); B=light('AREA',(1.0,2.0,2.7),70,'#ff5a38',.8,(0,0,1.4)); B.visible_glossy=False; U=light('AREA',(0,-1.0,.6),0,'#ff2a1a',.4,(0,0,1.4)); F=[candel((s*1.15,1.9+.7*i,0),1.4,16,i) for i,s in enumerate((-1,1,-1))]; T1=P_('smile','улыбаешься'); T2=ph('улыбаешься',1)-T0['smile']; c=Cam(44)
    def u(t,k):
        [f.u(t) for _,f in F]; a=ss(t,T1-.10,T2-.02); b=ss(t,T1+.1,T2+.2); y.live(t,(0,.0),.06+.16*a,k=.04,blink=False,brow=.0+.4*a,roll=.11*a,pitch=.03*a); y.smile(a) if a>.03 else (y.smile(0),y.face(smile=-.05,w=.85)); side_(y); K.data.energy=42-26*b; U.data.energy=11*b; q=glide(k); p=mix((.08,-2.05,1.42),(.02,-1.02,1.37),ss(t,.1,T2+.25)*.8+.2*q); c.look(p,(0,0,1.36),.05*a)
    return u
@shot
def s_last():   # отражения: сотня твоих улыбок; повязка падает, блеск; ряды гаснут один за другим
    sky('#050204',.3); floor(14,16,mat(tex='mbf',rough=.10,spec=.6),(0,6,0),.42); y=grinny(ME()); y.root.location=(0,.45,0); G=GOLD(.3); pg=pugio(None,(0,0,0),(0,0,0),1.25); M=mat('#e9e0cc',tex='turb',rough=1); rb=tube([(0,0,0)]*20,.017,M,None,smooth=True); co=bpy.data.collections.new('refl'); [co.objects.link(o) for o in grp(y.root)+grp(pg)]
    ROW=[]; bpy.context.view_layer.update(); base=V((0,.45,0))
    for r,(yy,xs) in enumerate(((1.45,(-.74,.74)),(2.35,(-1.12,0,1.12)),(3.35,(-1.55,-.55,.55,1.55)),(4.5,(-2.0,-1.0,0,1.0,2.0)),(5.9,(-2.6,-1.55,-.5,.5,1.55,2.6)))):
        L=[]
        for x in xs: g=bpy.data.objects.new('ri',None); bpy.context.scene.collection.objects.link(g); g.instance_type='COLLECTION'; g.instance_collection=co; sx=-1 if (r%2)==0 else 1; g.scale=(sx,1,1); g.location=(x,yy-base.y,0); L.append(g)
        xs2=sorted(set([round((a+b)/2,3) for a,b in zip(xs,xs[1:])]+[xs[0]-.45,xs[-1]+.45])); [IK(box((.035,.05,3.6),(x,yy-.35,1.8),G,.01),.006) for x in xs2]
        w=xs[-1]*2+.4; K=light('AREA',(0,yy-1.0,3.1),30+16*r,'#ffc890',max(1.0,w*.6),(0,yy,1.1)); K.visible_glossy=False; F=light('AREA',(0,yy-.9,.25),4+3*r,'#ff2a1a',max(.8,w*.5),(0,yy,1.2)); F.visible_glossy=False; [nolight(q,pg) for q in()]; ROW.append((K,F,L,K.data.energy,F.data.energy))
    K=light('AREA',(-.7,-1.6,2.5),40,'#ffd8b0',.5,(0,.4,1.3)); K.visible_glossy=False; R=light('AREA',(0,-1.1,.4),6,'#ff2a1a',.4,(0,.4,1.2)); R.visible_glossy=False; B=light('AREA',(.8,1.3,2.8),40,'#ff8a58',.6,(0,.45,1.4)); B.visible_glossy=False; ST=prism([(math.cos(j*pi/4)*(.06 if j%2==0 else .010),math.sin(j*pi/4)*(.06 if j%2==0 else .010)) for j in range(8)],.001,emat('#ffffff',9)); c=Cam(33)
    def u(t,k):
        for r,(a,b,L,ea,eb) in enumerate(ROW): z=1-ss(t,.66+.085*(4-r),.72+.085*(4-r)); a.data.energy=ea*z; b.data.energy=eb*z; [setattr(g,'hide_render',z<=0) for g in L]
        d=ss(t,1.12,1.34); K.data.energy=40*(1-.99*d); R.data.energy=6*(1-d); B.data.energy=40*(1-d); y.live(t,(0,0),.20,k=.0,blink=False,brow=.4,roll=.10,pitch=.03); y.smile(1); y.L=V((-.27,-.03,.75)); y.R=V((.29,-.26,1.02)); y.eh[1]=V((1,.3,-.5)); y.solve(); bpy.context.view_layer.update(); m=y.arm[1][2].matrix_world; h=m@V((0,-.01,-.07)); pg.location=h+V((0,-.03,.02)); pg.rotation_euler=(-2.55,0,-.35); f=min(1,max(0,t+.05)/.62); z0=h.z; setpts(rb,[tuple(V((h.x+.04+.10*f+(.06+.03*f)*math.sin(i*1.25+t*4),h.y-.10+.05*math.cos(i*1.25+t*4),max(.03+.012*(i%3),z0-(.0+.036*i)*(1+.3*f)-2.0*f*f)))) for i in range(20)]); bpy.context.view_layer.update(); z=math.sin(cl((t-.42)/.40)*pi); ST.location=pg.matrix_world@V((0,-.02,-.17)) if z>.02 else (0,0,-9); ST.scale=(z*1.5,1,z*1.5); ST.rotation_euler=(0,t*3,0); q=glide(k); cam2(c,(.16,-1.55,1.34),(.0,-1.95,1.36),(0,.5,1.24),(0,.6,1.25),q,.03-.03*q)
    return u
