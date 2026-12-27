# «Дровосек 2: на бис» — новые планы; старые берутся из shots_old.py
import shots_old as SO
from shots_old import *
from shots_old import _mix
T0={a:b for a,b,c in ML}
def keep(new,old): SH[new]=SH[old]
keep('timer','rule'); keep('name','icome')
KSH=lambda t,a,b: max(0,1-abs((t-a)/b))
def body_axe(W,rot,off,s=1.05): a=axe(W.body,(0,0,0),(0,0,0),s); return a
def room(h=3,m=20,k=.75,dim=.85,chair=(2.05,-.6,0),**kw): P=Parlor(h=h,m=m,lampk=k,**kw); P.dim(dim); P.ch.location=chair; [setattr(o,'hide_render',True) for o in grp(P.G.cr)]; return P
def redl(e=26,loc=(1.9,-1.6,2.2),to=(0,.8,1.2)): return light('AREA',loc,e,'#ff3a24',.6,to)
def warm(e=30,loc=(-.6,-1.8,2.2),to=(0,.8,1.2)): return light('AREA',loc,e,'#ffc890',.6,to)
class Drum:   # ты с кастрюлей и половником; hit(фаза 0..1 удар)
    def __init__(s,p,lad=True): s.p=p; s.a=pot(p.body); s.b=ladle(p.body) if lad else None
    def go(s,h,x=0,z=1.06,up_=.16,y=-.34):   # h=1 — половник у дна
        p=s.p; p.L=V((-.29+x,y,z)); p.R=V((.27+x+.05*(1-h),y-.05,z-.06+up_*(1-h))); p.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; s.a.location=p.L+V((.17,0,-.02)); s.a.rotation_euler=(.9,0,pi); 
        if s.b: s.b.location=p.R; s.b.rotation_euler=(.55,-1.15-.40*(1-h),0)
        p.solve()
beat_=lambda t,r: abs(math.sin(t*r*pi))**.6
# ================================================================ РУЛЕТКА: колба пуста
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps9(); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); win=emat('#ff2a1c',5).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); GB=mat('#cfeaf6',rough=.05,alpha=.35,spec=1,emit=.12,ecol='#9fd0ff'); MT=METAL('#4a4046',.35); SPc=1.22; R_=ORD[6:]; WINi=R_.index('AX'); r=random.Random(5)
    for i,k in enumerate(R_):
        g=empty((i*SPc,0,0),row); q=k[0]=='q'; X=k=='AX'; e=win if X else red if q else wht; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),e,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),e,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); pb=empty((-.45 if X else 0,-.56,2.80 if X else 2.74),g); dx=.45 if X else 0; dz=-.06 if X else 0; IK(box((1.06,.05,.235),(dx,0,dz),MT,.01,parent=pb),.008); plane(1.02,.215,(dx,-.03,dz),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=pb)
        if X:   # разбитое стекло: рваный край и осколки
            WG=g; PB=pb
            for z0,z1,sg in((.18,.62,1),(2.30,1.80,-1)):
                for j in range(18): a=2*pi*j/18; h=(z1-z0)*r.uniform(.35,1.0)*(1.25 if math.sin(a)>.2 else .9); w=.505*pi/18; IK(prism([(-w,0),(w,0),(w*r.uniform(-.7,.7),h)],.012,GB,g,(.505*math.cos(a),.505*math.sin(a),z0),(0,0,a-pi/2)),.004)
            for j in range(34): a=r.uniform(pi,2*pi); d=r.uniform(.55,1.5); u=r.uniform(.03,.10); IK(prism([(-u,-u*.6),(u,-u*.3),(u*.2,u)],.010,GB,g,(d*math.cos(a),d*math.sin(a)*1.1,.014),(-pi/2+r.uniform(-.2,.2),0,r.uniform(0,6))),.003)
            hat_=None
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.0); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; SPK=[(sph(.012,(0,9,0),emat('#ffe08a',20),None,seg=8),r.uniform(-.8,.8),r.uniform(.2,1.8),r.uniform(0,.35)) for _ in range(14)]
    AXp=AXM(); glint(AXp,5); EY=light('AREA',(-.5,.0,1.9),0,'#ff5a40',.3,(.0,1.15,1.25)); PF=[o for o in grp(AXp.root)]
    T1=1.62; x0=-.4*SPc; x1=-(WINi*SPc)
    def pos(t): u=cl(t/T1); return x0+(x1-x0)*(1-(1-u)**2.3)
    for f in range(-2,260): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33)
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; q=glide(cl(t/T1)); b=ss(t,T1,T1+.12); fl=1 if t<T1 else (.25+.75*(math.sin(t*47)*math.sin(t*31)>-.1))
        for l,e in zip(LT,E): l.data.energy=e*(1-.45*b)*(1 if t<T1 else .6+.4*fl)
        win.node_tree.nodes['EM'].inputs[1].default_value=.4+6*fl; PB.rotation_euler=(0,(1.05+.30*math.exp(-max(0,t-T1)*1.8)*math.cos((t-T1)*9)-.30*math.exp(-max(0,t-T1)*8))*ss(t,T1-.1,T1+.15) ,0)
        sh=t>2.35; [setattr(o,'hide_render',not sh) for o in PF]; e_=ei(t,2.45,2.95); put(AXp,.95-.85*glide(cl((t-2.35)/.75)),1.12,-.10); AXp.root.location.z=-.62; AXp.stand(); AXp.live(t,(0,-.1),.05,roll=.12*e_,anger=.9,blink=False,k=.2); EY.data.energy=26*e_
        for o,vx,vz,d in SPK: T_=(t-T1-d)%.8 if t>T1+d else -1; o.location=(-.3+vx*T_,-.55-.3*T_,2.72+vz*T_-4*T_*T_) if T_>0 else (0,99,0)
        z=ss(t,T1-.15,T1+.35); y=ss(t,T1+.3,3.6); p0=(.34-.34*q,-4.4+.30*q,1.62); c.look(mix(mix(p0,(.10,-2.7,1.45),z),(-.10,-1.75,1.15),y),mix(mix((0,0,1.50),(0,0,1.45),z),(.05,0,1.05),y),-.01*math.sin(t*1.1)+shk(t,T1,.03))
    return u
# ================================================================ УЖЕ У ДВЕРИ
@shot
def s_axed():   # топор вылетает сквозь дверь прямо в камеру, в дыре — глаза
    K=Kitchen(lampk=.5,ax=False); pn=K.p[2] if len(K.p)>2 else K.p[1]; pn=K.p[1]; p=AXM(); glint(p,4); put(p,-.255,2.30,0); a=axe(None,(0,9,0),(0,0,0),1.25); BL=light('AREA',(-.2,3.0,1.9),0,'#8fb0ff',.5,(-.25,.4,1.4)); light('AREA',(.9,-.2,1.9),32,'#ff9a50',.4,(-.2,1.8,1.5)); r=random.Random(3); CH=[(IK(prism([(-.05,-.012),(.06,-.004),(.02,.016)],.012,mat('#a8c49a' if i%3 else '#c8a878'),None),.003),r.uniform(-1.3,1.3),r.uniform(-.4,1.6),r.uniform(1.5,4.5),r.uniform(-14,14)) for i in range(40)]; c=Cam(31)
    def u(t,k):
        h1,h2=.10,.46; e=ei(t,h2-.06,h2); j=shk(t,h1,.05,66,10)+shk(t,h2,.07,66,8); pn.location=(-.195,-1.6*max(0,t-h2)*4,1.55-1.2*max(0,t-h2)) if t>h2 else (-.195,j*.5,1.55); pn.rotation_euler=(9*max(0,t-h2),4*max(0,t-h2),0)
        w1=ss(t,h1-.05,h1)*(1-ss(t,h1+.16,h1+.28)); w2=ei(t,h2-.08,h2+.02)*(1-ss(t,h2+.26,h2+.46)); w=max(w1*.62,w2); a.location=(-.16-.05*w,3.45-1.15*w,1.42+.06*w); a.rotation_euler=(pi/2-.08,1.0,.10); hide=w<=.02; [setattr(o,'hide_render',hide) for o in grp(a)]
        BL.data.energy=170*e; p.live(t,(0,-.05),.05,dz=-.02,lean=.42*ss(t,h2+.30,h2+.62),pitch=-.30*ss(t,h2+.3,h2+.6),anger=.9,blink=False,k=.2)
        for o,vx,vz,vy,wv in CH: T_=t-h2; o.location=(-.2+vx*T_,1.70-vy*T_,1.55+vz*T_-3.6*T_*T_) if T_>0 else (0,9,0); o.rotation_euler=(wv*t,wv*.7*t,wv*.4*t)
        z=ss(t,h2+.25,h2+.8); up(c,mix((.10,.15,1.42),(-.16,.85,1.55),z),mix((-.18,1.8,1.45),(-.24,1.95,1.60),z),t,.006,.10-.12*z+j)
    return u
# ================================================================ РУЧКА СЛОМАЛАСЬ
@shot
def s_snap():
    P=room(3,0,.7,.8); p=ME9(hands=('open','hold')); G=P.G; S=mat('#c9c4bc',rough=.25,metal=.7); kids=grp(G.cr); BR=empty(); IK(tube([(.02,0,-.01),(.02,0,.115)],.010,S,BR),.003); IK(cyl(.017,.085,(-.03,0,.108),mat('#1a1210',rough=.4),BR,rot=(0,pi/2,0),seg=14,bev=.004),.003); [setattr(o,'hide_render',True) for o in grp(BR)]; warm(20,(.5,-.4,1.7),(.95,1.2,.85)); c=Cam(40); r=random.Random(2); SP=[(sph(.006,(0,9,0),emat('#ffe08a',25),None,seg=6),r.uniform(-1,1),r.uniform(-1.5,-.2),r.uniform(.2,1.6)) for _ in range(16)]; h0=[None]; X=.42
    def u(t,k):
        b=t>=X; a=t*13 if not b else X*13; stand_crank(P,p,a,t,(.3,-.5),brow=.4); h=P.G.hp(X*13); [setattr(o,'hide_render',b and i>1) for i,o in enumerate(kids)]; [setattr(o,'hide_render',not b) for o in grp(BR)]
        q=max(0,t-X); y=ss(t,X,X+.35); hh=h+V((-.03*y,-.22*y,.15*y)); 
        if b: wh(p,1,hh); p.solve(); BR.location=hh+V((.0,-.02,-.10)); BR.rotation_euler=(.3*y+.12*math.sin(q*40)*math.exp(-q*6),.5*y,.4*y)
        for o,vx,vy,vz in SP: o.location=V(h)+V((vx*q,vy*q,vz*q-3*q*q)) if 0<q<.5 else (0,9,0)
        P.G.spin(t*8); P.G.play(.6); up(c,mix((.97,.40,1.08),(1.02,.10,1.14),ss(t,X,X+.4)),mix((.94,1.2,.84),(.95,1.1,.96),y),t,.004,.05+shk(t,X,.05,70))
    return u
@shot
def s_broke():   # смотрит на обломок в руке, потом в камеру
    P=room(3,1,.75,.85); p=ME9(hands=('open','hold')); S=mat('#c9c4bc',rough=.25,metal=.7); BR=empty((0,0,0),p.body); IK(tube([(0,0,-.13),(0,0,.0)],.011,S,BR),.003); IK(cyl(.019,.09,(0,0,.0),mat('#1a1210',rough=.4),BR,rot=(0,pi/2,0),seg=14,bev=.004),.003); warm(34,(.2,-1.2,2.0),(.6,.9,1.4)); c=Cam(38)
    def u(t,k): put(p,.55,.85,.05); p.stand(-.02,.02,.03,-.02); l=ss(t,.50,.62); p.live(t,(.35*(1-l),-.35*(1-l)),lid=.05,yaw=.22*(1-l),pitch=.14*(1-l),brow=1,blink=.2<t<.45,k=.2); p.face(smile=-.9,open=.0+.22*l); p.R=V((.17,-.38,1.24+.012*math.sin(t*50))); p.L=V((-.27,-.12,.78)); p.solve(); BR.location=p.R+V((-.0,-.03,.06)); BR.rotation_euler=(pi+.2,.3*math.sin(t*4),0); P.G.spin(t*7); up(c,mix((.50,-.85,1.38),(.55,-.40,1.44),glide(k)),(.57,.85,1.36),t,.005,.03*k)
    return u
@shot
def s_five():   # лицо и замирающая пластинка
    P=room(3,2,.6,.7); p=ME9(hands=('open','open')); warm(26,(.0,-.9,1.9),(.6,.9,1.4)); c=Cam(36); SW=[sph(.012,(0,0,0),mat('#bfe4ff',rough=.05,alpha=.8,spec=1),None,(.8,.8,1.4),10) for _ in range(5)]
    def u(t,k):
        put(p,.35,.78,.45); p.stand(-.02,.02,.03,-.02); p.live(t,(.8,-.3),lid=-.05,yaw=.45,brow=1,blink=False,k=.2,lean=.12); p.face(smile=-1,open=.25+.1*math.sin(t*30)); p.L=V((-.14,-.24,1.20)); p.R=V((.14,-.24,1.20)); p.solve(); P.G.spin(3.5*t-1.4*t*t); P.G.play(.95); bpy.context.view_layer.update(); H=p.head.matrix_world.copy()
        for i,o in enumerate(SW): q=((t*1.2+i*.23)%1); o.location=H@V(((-.12,-.05,.03,.09,.13)[i],-.155-.015*q,.34-.24*q))
        up(c,mix((.30,-.80,1.42),(.55,-.40,1.44),glide(k)),(.62,.95,1.32),t,.004,-.04)
    return u
@shot
def s_mute():   # тишина: общий план, свет гаснет, ты замер
    P=room(3,3,.8,.9); p=ME9(hands=('open','open')); c=Cam(28); K_=warm(12,(-.4,-1.6,2.0),(.5,.9,1.2))
    def u(t,k): P.dim(.7-.45*ss(t,.1,.5)); put(p,.48,.75,.10); p.stand(-.03,.02,.03,-.02); p.live(t,(-.9*ss(t,.45,.6),.0),lid=-.05,yaw=-.75*ss(t,.52,.75),brow=1,blink=False,k=.1); p.face(smile=-.9,open=.08); p.L=V((-.27,-.14,.86)); p.R=V((.27,-.14,.86)); p.solve(); P.G.spin(0); P.G.play(1); up(c,mix((.10,-2.6,1.75),(.15,-1.9,1.40),glide(k)),(.25,.9,1.22),t,.003,0)
    return u
# ================================================================ ОН И ТЫ
VX,VY=-.72,.92   # где стоит Дровосек
def villain(P,hands=('hold','hold'),gl=4,axs=1.1): W=AXM(hands=hands); glint(W,gl); a=axe(W.body,(0,0,0),(0,0,0),axs); return W,a
def raise_axe(W,a,e,back_=.0):   # e=0 у пояса, 1 над головой
    W.R=V((mix(.20,.10,e),mix(-.32,-.36+back_,e),mix(.95,1.70,e))); W.L=V((mix(-.10,-.08,e),mix(-.36,-.38+back_,e),mix(.88,1.62,e))); W.eh=[V((-1,.1,.1)),V((1,.1,.1))]; a.rotation_euler=(mix(.0,.12,e),mix(-.35,-.25,e),mix(pi*.5,.5,e)); W.solve(); a.location=(W.R+W.L)*.5+V((0,-.035,-.03))-Euler(a.rotation_euler).to_matrix()@V((0,0,.16))
@shot
def s_raise():
    P=room(3,4,.55,.6); W,a=villain(P); redl(46,(-1.9,.2,.5),(VX,.9,1.6)); warm(16,(.4,-1.2,1.2),(VX,.9,1.6)); P.cor_l.data.energy=120; p=ME9(hands=('open','open')); c=Cam(24)
    def u(t,k): e=ss(t,.08,.55); put(W,VX,VY+.1,.72); W.stand(-.05,-.10,.06,.08); W.live(t,(.3,-.45),.0,anger=1,blink=False,k=.2,lean=-.10*e,pitch=.10); raise_axe(W,a,e); put(p,.45,.55,-1.05); p.stand(-.03,.04,.03,-.04); p.live(t,(-.5,.5),lid=-.05,brow=1,blink=False,yaw=-.2,pitch=-.22,lean=-.16*e); p.face(smile=-1,open=.8); p.L=V((-.22,-.34,1.22)); p.R=V((.22,-.34,1.22)); p.solve(); up(c,mix((.62,-1.25,.62),(.52,-.95,.52),k),mix((-.35,.9,1.35),(-.35,.9,1.62),e),t,.012,.06-.10*k)
    return u
@shot
def s_pot():   # рука хватает кастрюлю со столика
    P=room(3,4,.7,.8); p=ME9(hands=('hold','open')); a=pot(); b=ladle(); redl(16); warm(26,(.6,-.6,1.9),(.9,.9,.8)); c=Cam(34)
    def u(t,k): e=ei(t,0,.26); l=ss(t,.30,.62); put(p,.42,.62,.35); p.stand(-.03,.02,.06,-.10); p.live(t,(.7,-.5),lid=0,brow=1,blink=False,yaw=.35,lean=.34-.20*l,twist=.25); p.face(smile=-.9,open=.6); q0=V((.98,.92,.80)); h=mix(V((.62,.30,1.15)),q0,e)+V((-.32,-.30,.42))*l; wh(p,0,h); wh(p,1,V((.80,.55,1.05))+V((0,-.1,.25))*l); p.solve(); A_=V((1.08,.96,.69)); a.location=A_ if t<.28 else mix(A_,h+V((.10,.02,-.10)),1) ; a.rotation_euler=(0,0,pi) if t<.28 else (.7*l,.3*l,pi); b.location=(1.36,.98,.72) if t<.40 else V(p.root.location)+V((.40,-.18,1.25)); b.rotation_euler=(pi/2-.1,0,.6) if t<.40 else (.3,-.6,0); up(c,mix((.55,-.62,1.32),(.62,-.70,1.36),k),mix((.95,.95,.82),(.62,.70,1.24),l),t,.012,-.08+.10*k)
    return u
@shot
def s_bam():   # БАМ в камеру
    P=room(3,4,.8,.9); p=ME9(hands=('hold','hold')); D_=Drum(p); warm(46,(-.6,-1.3,2.0),(.4,.7,1.3)); redl(20); c=Cam(28); X=.20; RG=[torus(.10,.012,(0,9,0),emat('#ffe9a0',4),None,(pi/2,0,0)) for _ in range(2)]
    def u(t,k): h=ss(t,.02,X)**2 if t<X else 1-.75*ss(t,X+.05,X+.4); put(p,.40,.75,-.10); p.stand(-.05,.02,.05,-.02); j=shk(t,X,.05,80,7); p.live(t,(-.1,.0),lid=-.05 if t<X else .8*math.exp(-(t-X)*9),brow=1,blink=False,roll=j*2,k=.2); p.face(smile=-1,open=.9); D_.go(h,.02,1.16,.42); 
        
    def u2(t,k):
        u(t,k); q=t-X; W_=V((.42,.36,1.20))
        for i,o in enumerate(RG): T_=q-.07*i; o.location=W_ if 0<T_<.28 else (0,9,0); o.scale=(1+9*max(0,T_),)*3
        up(c,mix((.30,-.95,1.30),(.36,-.55,1.28),eo(t,0,.35)),(.40,.7,1.30),t,.004,.10+shk(t,X,.07,70,7))
    return u2
def duel(h=3,m=5,k=.8,dim=.9,red=26,hand=('hold','hold'),lad=True): P=room(h,m,k,dim); W,a=villain(P); p=ME9(hands=hand); D_=Drum(p,lad); R=redl(red); K_=warm(34); return P,W,a,p,D_,R,K_
HX,HY=.42,.70
@shot
def s_freeze():   # топор замер в сантиметре над головой
    P,W,a,p,D_,R,K_=duel(); c=Cam(28)
    def u(t,k): put(W,VX+.30,VY,1.25); W.stand(-.04,-.12,.06,.10); W.live(t,(.35,-.30),.05,anger=.8-1.0*ss(t,.35,.6),brow=ss(t,.35,.6),blink=False,k=.1,lean=.10); w=.004*math.sin(t*38); W.R=V((.10,-.42,1.60+w)); W.L=V((-.10,-.36,1.54+w)); W.solve(); a.rotation_euler=(-.95+w,0,pi*.5); a.location=(W.R+W.L)*.5+V((0,-.035,-.03))-Euler(a.rotation_euler).to_matrix()@V((0,0,.16)); put(p,HX+.08,HY+.05,-.35); p.stand(-.03,.02,.03,-.02); p.live(t,(-.2,.95),lid=-.05,brow=1,blink=False,pitch=.06,dz=-.06,k=.1); p.face(smile=-.9,open=.10); D_.go(.9,0,1.02); up(c,mix((.10,-2.1,1.45),(.16,-1.45,1.62),glide(k)),mix((-.05,.8,1.34),(.18,.8,1.60),k),t,.003,-.03)
    return u
@shot
def s_bam1():   # робко стучишь: Бам… Бам-бам
    P,W,a,p,D_,R,K_=duel(m=6); c=Cam(34); HT=[.10,.84,1.18]
    def u(t,k): h=max([KSH(t,x,.13) for x in HT]); put(p,HX,HY,-.10); p.stand(-.03,.02,.03,-.02); p.live(t,(-.9 if .28<t<.62 else -.2,.35),lid=-.02,brow=1,blink=False,k=.2,pitch=-.04,dz=-.02*h); p.face(smile=-.7,open=.12+.2*h); D_.go(h,0,1.08,.22); put(W,-.95,1.15,1.1); W.stand(); raise_axe(W,a,.85); W.live(t,(.4,-.2),.05,brow=.4,blink=False,k=.2); raise_axe(W,a,.85); up(c,mix((.55,-.95,1.36),(.42,-.62,1.36),glide(k)),(.32,.72,1.30),t,.004,.05+sum(shk(t,x,.018,70,14) for x in HT))
    return u
@shot
def s_bam2():   # он: голова дёргается в такт
    P,W,a,p,D_,R,K_=duel(m=6); light('AREA',(-.2,-.6,2.0),18,'#ffb870',.4,(VX,.9,1.7)); c=Cam(36)
    def u(t,k): b=beat_(t,2.2); put(W,VX,VY,.35); W.stand(-.04,.02,.04,-.02); W.live(t,(.4*(1-k),-.15),.05+.25*k,brow=.7,anger=.2,blink=False,k=.2,pitch=.10*b*ss(t,.15,.4),roll=.08*math.sin(t*2.2*pi)*ss(t,.15,.4)); W.R=V((.36,-.20,1.50-.16*k)); W.L=V((-.28,-.12,.80)); W.eh=[V((-1,.2,0)),V((1,.2,0))]; W.solve(); grip(a,W,1,(-.10,.12,pi),.36); up(c,mix((-.40,-.75,1.62),(-.52,-.35,1.66),glide(k)),(VX+.02,.9,1.66),t,.004,-.05)
    return u
@shot
def s_tap():   # крупно: ботинок отбивает такт
    P=room(3,7,.9,1.0); W,a=villain(P); warm(40,(-.2,-1.0,1.3),(VX,.8,.1)); redl(14,(.9,-.4,.6),(VX,.8,.1)); c=Cam(42); p=ME9(); put(p,.55,1.3,-1.2)
    def u(t,k): b=abs(math.sin((t-.05)*2.3*pi)); on=ss(t,.12,.2); put(W,VX,VY,.40); W.stand(-.02,.02,.04,-.10); f=W.legs[1][2]; f.rotation_euler=(-.62*b*on,0,0); f.location.z=.02*b*on; W.live(t,(0,0),dz=0); raise_axe(W,a,.1); up(c,mix((-.10,-.15,.30),(-.28,.18,.20),glide(k)),(VX+.05,.80,.10+.10*(1-k)),t,.003,.04+.02*b)
    return u
@shot
def s_likes():   # довольная морда: глаза-полумесяцы, качает головой, топор на плече
    P=room(3,8,1.0,1.0); W,a=villain(P,gl=3); warm(30,(-.1,-.9,2.1),(VX,.9,1.6)); redl(30,(-1.6,-.4,1.2),(VX,.9,1.5)); c=Cam(34)
    def u(t,k): b=math.sin(t*2.6*2*pi/2); put(W,VX,VY,.18); W.stand(-.03,.02,.03,-.02); W.live(t,(.25*b,.1),.42,low=.55,brow=1.1,blink=False,k=.1,roll=.20*b,pitch=.10*abs(b),yaw=.15*b,side=.05*b); W.R=V((.25,-.26,1.00+.02*abs(b))); W.L=V((-.40,-.24,1.10+.10*b)); W.solve(); grip(a,W,1,(-.05,-.10,pi),.36); up(c,mix((-.55,-.75,1.45),(-.70,-.30,1.62),eo(k)),(VX,.9,1.62),t,.004,.10*b*.6)
    return u
@shot
def s_faster():   # ты молотишь изо всех сил
    P,W,a,p,D_,R,K_=duel(m=12); c=Cam(32); SW=[sph(.011,(0,0,0),mat('#bfe4ff',rough=.05,alpha=.8,spec=1),None,(.8,.8,1.4),8) for _ in range(8)]; [setattr(o,'hide_render',True) for o in grp(W.root)+grp(a)]
    def u(t,k):
        h=abs(math.sin(t*7*pi)); put(p,HX,HY,0); p.stand(-.05,.02,.05,-.02,.04*h,0); p.live(t,(-.7,.1),lid=-.05,brow=1,blink=False,k=.2,roll=.12*math.sin(t*7*pi),dz=.02*h); p.face(smile=-1,open=.75); D_.go(h,.01*math.sin(t*50),1.08,.20); bpy.context.view_layer.update(); H=p.head.matrix_world.copy()
        for i,o in enumerate(SW): q=((t*2.4+i*.13)%1); sx=1 if i%2 else -1; o.location=H@V((sx*(.17+.30*q),-.05,.36+.22*q-.55*q*q))
        up(c,mix((.25,-1.25,1.10),(.55,-.95,1.42),k),(HX,.7,1.25),t,.016,.10*math.sin(t*9))
    return u
def groove(W,a,t,rate=2.6,amp=1.0,x=VX,y=VY,yaw=.1,look=(0,.1),axm=0):   # Дровосек танцует: топор над головой, как трость
    b=math.sin(t*rate*pi); put(W,x+.10*math.sin(t*rate*pi*.5),y,yaw+.25*math.sin(t*rate*pi*.5)); dance(W,t,0,rate=rate,amp=amp,look=look,sad=-.7,arms=.6,lid=.30); W.R=V((.30+.10*b,-.20,1.42+.12*b)); W.L=V((-.46,-.18,1.10-.16*b)); W.solve(); grip(a,W,1,(-.10,.30*b+(pi*0),pi),.42)
@shot
def s_dance1():   # ОН ТАНЦУЕТ! общий план
    P,W,a,p,D_,R,K_=duel(m=20,k=1.1,dim=1.1,red=50); L2=light('AREA',(-1.8,-1.2,2.4),40,'#ffc040',.5,(VX,.9,1.2)); P.cl.rotation_euler=(0,0,0); c=Cam(23)
    def u(t,k): h=abs(math.sin(t*5.2*pi)); groove(W,a,t); put(p,HX+.12,HY+.10,-.35); p.stand(-.04,.02,.04,-.02); p.live(t,(-.8,.0),lid=-.05,brow=1,blink=False,yaw=-.35,roll=.08*math.sin(t*5.2*pi),k=.3); p.face(smile=-.3,open=.5); D_.go(h,0,1.06,.18); f=int(t*5.2)%2; R.data.energy=30+50*f; L2.data.energy=60-40*f; up(c,(mix(-.55,.30,k),mix(-2.1,-1.6,k),mix(.75,1.15,k)),(-.18,.85,1.14),t,.006,.07*math.sin(t*2.6*pi))
    return u
@shot
def s_dance2():   # ноги и полы пальто снизу вверх
    P,W,a,p,D_,R,K_=duel(m=30,k=1.1,dim=1.1,red=50); [setattr(o,'hide_render',True) for o in grp(p.root)+grp(D_.a)+grp(D_.b)]; c=Cam(30)
    def u(t,k): groove(W,a,t+.3,2.9,1.15,yaw=-.15); f=int(t*5.8)%2; R.data.energy=30+50*f; up(c,(mix(-.15,-.95,k),mix(-1.35,-1.1,k),mix(.22,1.75,ss(k))),(VX,.9,mix(.35,1.62,ss(k))),t,.008,.10*math.sin(t*2.9*pi))
    return u
@shot
def s_clocks():   # часы летят, на стене тени танца
    P=room(3,30,1.0,1.0); warm(40,(.2,-1.0,2.0),(.5,1.2,1.4)); c=Cam(24); W,a=villain(P); SP=light('SPOT',(-.35,-1.7,.9),420,'#ffb050',.03,(1.05,2.0,1.65),60,.3); p=ME9(hands=('hold','hold')); D_=Drum(p)
    def u(t,k): P.setc(3.5+2.4*ss(t,.0,1.5)); groove(W,a,t,3.0,1.0,x=.30,y=1.05,yaw=.25); put(p,-.35,1.25,.5); p.stand(); p.live(t,(0,0),k=.3); D_.go(abs(math.sin(t*6*pi)),0,1.06,.2); up(c,mix((.55,-1.15,1.45),(.75,-.85,1.60),k),(.78,1.6,1.72),t,.004,.05*math.sin(t*3*pi))
    return u
@shot
def s_hands():   # руки горят
    P,W,a,p,D_,R,K_=duel(m=50); HOT=light('POINT',(.35,.22,1.12),2,'#ff3a10',.05); c=Cam(40); SM=[(sph(.03,(0,0,0),mat('#e8e0e0',rough=1,alpha=.16),None,seg=12),i/7) for i in range(7)]; [setattr(o,'hide_render',True) for o in grp(W.root)+grp(a)]
    def u(t,k):
        h=abs(math.sin(t*4.4*pi)); put(p,HX,HY,0); p.stand(); p.live(t,(0,-.6),lid=.2,brow=1,blink=False,pitch=.12,k=.3,roll=.05*math.sin(t*4.4*pi)); p.face(smile=-1,open=.4); D_.go(h,0,1.10,.14); HOT.data.energy=2+3*abs(math.sin(t*11))
        for i,(o,f) in enumerate(SM): q=(t*1.1+f)%1; o.location=((HX-.28,HX+.28)[i%2]+.04*math.sin(q*6+i),.32,1.14+.38*q); o.scale=(.4+1.3*q,)*3; 
        up(c,mix((.45,-.55,1.42),(.38,-.25,1.34),glide(k)),(HX-.02,.45,1.18),t,.008,.05)
    return u
@shot
def s_sweep():   # пляшет и невзначай проводит топором у твоего горла
    P,W,a,p,D_,R,K_=duel(m=55,red=44); c=Cam(30)
    def u(t,k): e=ss(t,.10,.62); b=math.sin(t*2.6*pi); put(W,VX+.18,VY,1.05); W.stand(-.04,.03,.04,-.03,0,.05*abs(b)); W.live(t,(.45,-.05),.25,low=.4,anger=.5,blink=False,roll=.10*b,k=.1); W.R=V((mix(.42,.05,e),-.50,1.20+.02*b)); W.L=V((-.36,-.16,1.10-.1*b)); W.solve(); a.rotation_euler=(pi/2-.05,0,mix(.7,.0,e)); a.location=W.R+V((0,-.035,-.03))-Euler(a.rotation_euler).to_matrix()@V((0,0,.26)); put(p,HX+.22,HY+.02,-.30); p.stand(); p.live(t,(-.4,-.75),lid=-.05,brow=1,blink=False,pitch=-.20*e,lean=-.10*e,k=.1); p.face(smile=-1,open=.12); D_.go(abs(math.sin(t*4*pi)),0,1.00,.14); up(c,mix((.15,-1.55,1.40),(.32,-1.10,1.46),glide(k)),(.18,.75,1.36),t,.005,.05*b)
    return u
@shot
def s_lbreak():   # половник ломается
    P,W,a,p,D_,R,K_=duel(m=58); c=Cam(36); X=.42; HD=empty(); IK(sph(.050,(0,0,0),WD('#c08a50'),HD,(1,.5,1.2),14),.004); IK(tube([(0,0,-.05),(0,0,-.12)],.011,WD('#c08a50'),HD),.004); [setattr(o,'hide_render',True) for o in grp(W.root)+grp(a)]; ST=IK(tube([(0,0,0),(0,0,.16)],.011,WD('#c08a50'),p.body),.004); r=random.Random(4); CH=[(IK(box((.03,.008,.010),(0,9,0),mat('#e0b070'),0),.002),r.uniform(-1,1),r.uniform(-1.2,-.2),r.uniform(0,1.6)) for _ in range(12)]
    def u(t,k):
        b=t>=X; h=abs(math.cos((t-X)*5*pi)) if not b else 1-.6*ss(t,X,X+.3); put(p,HX,HY,0); p.stand(); p.live(t,((.25,-.4) if b else (-.6,0)),lid=-.05,brow=1,blink=False,k=.2); p.face(smile=-1,open=.7 if not b else .25); D_.go(h,0,1.10,.22); [setattr(o,'hide_render',b) for o in grp(D_.b)]; ST.hide_render=not b; ST.location=p.R; ST.rotation_euler=(.4,-.5,0)
        q=max(0,t-X); HD.location=(HX+.05-.3*q,.32-1.5*q,1.18+1.7*q-3.2*q*q) if b else (0,9,0); HD.rotation_euler=(9*q,14*q,0)
        for o,vx,vy,vz in CH: o.location=(HX+.05+vx*q,.32+vy*q,1.18+vz*q-3*q*q) if b else (0,9,0); o.rotation_euler=(9*q,5*q,vx*9)
        up(c,mix((.30,-.80,1.42),(.42,-.45,1.38),glide(k)),(HX,.6,1.27),t,.005,shk(t,X,.05,70))
    return u
@shot
def s_silent():   # он застыл на одной ноге, улыбка погасла; медленно поворачивает голову
    P,W,a,p,D_,R,K_=duel(m=59,red=30); D_.b and [setattr(o,'hide_render',True) for o in grp(D_.b)]; c=Cam(27)
    def u(t,k): P.dim(.9-.5*ss(t,0,.4)); put(W,VX,VY,.35); W.stand(-.02,.0,.10,-.30,0,.24,hip=.75); y=ss(t,.40,.75); W.live(t,(.9*y,-.1),.02,anger=.9*y,blink=False,yaw=.75*y,roll=.14*(1-y),k=0); W.R=V((.42,-.20,1.36)); W.L=V((-.46,-.18,1.20)); W.solve(); grip(a,W,1,(-.10,.25,pi),.42); put(p,HX+.15,HY+.05,-.30); p.stand(); p.live(t,(-.8,.1),lid=-.05,brow=1,blink=False,yaw=-.2,k=.05); p.face(smile=-1,open=.08); D_.go(.3,0,1.02); up(c,mix((-.05,-2.2,1.30),(-.05,-1.7,1.40),glide(k)),(-.15,.85,1.25),t,.002,0)
    return u
@shot
def s_raise2():
    P=room(3,59,.4,.45); W,a=villain(P,gl=6); redl(70,(-1.5,-.6,.3),(VX,.9,1.7)); warm(10,(.4,-1.0,1.0),(VX,.9,1.6)); c=Cam(28)
    def u(t,k): e=ss(t,.05,.80); put(W,VX,VY,.30); W.stand(-.05,-.10,.06,.08); W.live(t,(.1,-.55),.0,anger=1.1,blink=False,k=.1,pitch=.12,lean=-.08*e); raise_axe(W,a,e); up(c,mix((-.35,-.85,.75),(-.45,-.55,.60),k),mix((VX,.9,1.35),(VX+.02,.9,1.72),e),t,.006,-.10+.12*k)
    return u
@shot
def s_stomp():   # топаешь
    P=room(4,0,1.0,1.0); p=ME9(hands=('fist','fist')); warm(44,(-.2,-1.2,1.2),(HX,.7,.2)); redl(18,(1.6,-.6,.8),(HX,.7,.2)); c=Cam(38)
    def u(t,k): b=math.sin(t*3.6*pi); put(p,HX,HY,-.1); p.stand(-.03,-.06*(b>0),.03,-.06*(b<0),.20*max(0,b),.20*max(0,-b)); p.live(t,(0,0),dz=0); up(c,(mix(.75,.35,k),mix(-.75,-.55,k),.26),(HX,.65,.22),t,.004,.05+.025*abs(b))
    return u
@shot
def s_clap():
    P=room(4,1,1.0,1.0); p=ME9(hands=('flat','flat')); warm(44,(-.4,-1.2,2.0),(HX,.7,1.3)); redl(20); c=Cam(34)
    def u(t,k): b=abs(math.sin(t*3.8*pi)); put(p,HX,HY,.05); p.stand(-.04,.02,.04,-.02,.05*b,0); p.live(t,(-.6,.1),lid=-.05,brow=1,blink=False,roll=.12*math.sin(t*3.8*pi),k=.3); p.face(smile=-.4,open=.7); d=.03+.24*b; p.L=V((-d,-.36,1.24)); p.R=V((d,-.36,1.24)); p.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; p.hr=[(0,-.0,0),(0,.0,0)]; p.solve(); up(c,mix((.75,-.85,1.30),(.40,-.70,1.36),eo(k)),(HX,.7,1.30),t,.010,.08*math.sin(t*3.8*pi))
    return u
@shot
def s_sing():   # поёшь: рот во весь экран, а он уже снова пляшет за спиной
    P,W,a,p,D_,R,K_=duel(h=4,m=3,k=1.1,dim=1.1,red=44,hand=('open','open')); [setattr(o,'hide_render',True) for o in grp(D_.a)+grp(D_.b)]; light('AREA',(.1,-.8,1.9),20,'#ffe0b0',.4,(HX,.6,1.5)); c=Cam(30)
    def u(t,k): groove(W,a,t+.2,2.8,1.0,x=-.62,y=1.25); put(p,HX,.35,-.05); p.stand(); b=math.sin(t*8); p.live(t,(0,.6),lid=.05,brow=1.2,blink=False,pitch=-.22,roll=.10*b,k=.2,lean=-.06); p.face(smile=.2,open=2.5+.8*math.sin(t*23),w=1.35); p.L=V((-.48,-.24,1.34+.08*b)); p.R=V((.48,-.24,1.34-.08*b)); p.hr=[(0,-1.6,.5),(0,1.6,-.5)]; p.solve(); up(c,mix((.10,-1.45,1.28),(.22,-1.05,1.36),glide(k)),(.15,.45,1.42),t,.006,.09*math.sin(t*2.8*pi))
    return u
# ================================================================ РАССВЕТ
def mroom(m=0): P=room(6,m,.5,.9,night=False); return P
@shot
def s_dawn():   # солнце в окне, оба еле стоят
    P=mroom(0); W,a=villain(P,gl=1.5); p=ME9(hands=('open','open')); S_=light('AREA',(.17,2.5,2.0),0,'#ffb860',.7,(-.1,.0,.6)); warm(20); c=Cam(25)
    def u(t,k): S_.data.energy=220*ss(t,0,.5); put(W,VX,VY,.15); b=math.sin(t*1.3*pi*2); W.stand(-.03,.02,.03,-.02,0,.05*max(0,b)); W.live(t,(0,.1),.55,low=.4,blink=False,roll=.12*b,side=.05*b,k=.2); W.R=V((.30,-.20,.98)); W.L=V((-.30,-.10,.80)); W.solve(); grip(a,W,1,(-.05,-.10,pi),.36); put(p,HX,HY+.05,-.1); p.stand(-.05,.02,.06,-.02); p.live(t,(0,-.2),lid=.62,roll=-.16*b,lean=.16,pitch=.12,side=-.05*b,k=.5); p.face(smile=-.6,open=.45); d=.05+.12*abs(b); p.L=V((-d,-.34,1.00)); p.R=V((d,-.34,1.00)); p.solve(); up(c,mix((-.2,-2.7,1.45),(-.05,-2.15,1.35),glide(k)),(-.12,.9,1.20),t,.004,.02)
    return u
@shot
def s_hat():   # снимает шляпу — под ней три волосинки
    P=mroom(1); W,a=villain(P,gl=1.8); H=W.hat; TF=empty((0,0,0),W.head); K_=mat('#050507',rough=.7); [IK(tube([(x,0,.318),(x*1.4,.0,.40),(x*2.6,-.01,.47)],.006,K_,TF),.002) for x in(-.03,.004,.035)]; light('AREA',(-.2,-1.0,2.1),46,'#ffd8a0',.5,(VX,.9,1.6)); light('AREA',(.4,2.0,2.1),40,'#ffc880',.5,(VX,.9,1.7)); c=Cam(32)
    def u(t,k): e=back(t,.12,.48,1.1); put(W,VX,VY,.25); W.stand(-.02,.02,.03,-.02); W.live(t,(.3,.0),.12,low=.2,brow=.8,blink=t>.3,k=.3,roll=.06*e); H.location=(-.30*e,-.10*e,.20*math.sin(min(1,max(0,e))*pi*.75)); H.rotation_euler=(-.03+.2*e,-.55*e,0); W.L=V((mix(-.20,-.42,e),mix(-.26,-.26,e),mix(1.62,1.62,e))); W.R=V((.30,-.20,.98)); W.eh=[V((-1,.2,0)),V((1,.2,-.3))]; W.solve(); grip(a,W,1,(-.05,-.10,pi),.36); up(c,mix((-.45,-.95,1.50),(-.62,-.65,1.66),glide(k)),(VX-.04,.9,1.70),t,.004,.03)
    return u
@shot
def s_bow():
    P=mroom(2); W,a=villain(P,gl=1.8); H=W.hat; p=ME9(hands=('relax','relax')); warm(36); c=Cam(28)
    def u(t,k): e=ss(t,.05,.40)*(1-.35*ss(t,.75,1.1)); put(W,VX,VY,.65); W.stand(-.02,.08,.03,-.10); W.live(t,(.2,.0),.3,low=.3,blink=False,k=.1,lean=.75*e,pitch=.25*e); H.hide_render=False; H.location=(-.42,-.36,.02); H.rotation_euler=(.5,-1.0,0); W.L=V((-.52,-.34,1.16)); W.R=V((.34,.06,.86)); W.solve(); grip(a,W,1,(.25,.15,pi),.36); put(p,HX+.12,HY+.1,-.7); p.stand(); p.live(t,(-.6,-.1),lid=.0,brow=1,blink=.4<t<.7,k=.4,yaw=-.2,lean=.16*ss(t,.55,.8)); p.face(smile=-.3,open=.3); p.L=V((-.27,-.08,.76)); p.R=V((.27,-.08,.76)); p.solve(); up(c,mix((.25,-1.95,1.40),(.05,-1.55,1.30),glide(k)),(-.18,.85,1.16),t,.004,-.03)
    return u
@shot
def s_leave():   # уходит по улице в рассвет, пританцовывая
    sky_grad('#ffb870','#7f9fd8',1.0,0,.5); light('SUN',(0,0,20),3.0,'#ffc080',.04,(-3,-9,-2.2)); fast(1,1,3); ground(40,90,wet=False); street(-4,7,2.9,3,palms=False,lp=0); W,a=villain(None,gl=1.5); sph(1.5,(.3,46,4.6),emat('#fff0c0',9),None,seg=24); light('AREA',(-1.4,-2,2.4),70,'#a8b8ff',.8,(0,1.5,1.2)); c=Cam(30)
    def u(t,k): ph=t*1.7; y=1.0+1.5*t; put(W,.10*math.sin(ph*2*pi),y,pi+.25*math.sin(ph*2*pi)); b=W.walk(ph,.24); W.live(t,(0,0),.1,dz=b+.05*abs(math.sin(ph*2*pi)),roll=.10*math.sin(ph*2*pi)); W.R=V((.25,-.24,1.02)); W.solve(); grip(a,W,1,(-.55,-.10,pi),.30); up(c,(mix(-.45,-.15,k),mix(-1.7,-1.4,k),mix(.55,.95,k)),(.05,3.5,1.45),t,.005,-.02)
    return u
# ================================================================ ЗАПИСКА И ФИНАЛ
@shot
def s_note():   # топор воткнут в столик, под ним листок
    P=room(20,30,.8,.95); n=plane(.24,.32,(1.06,.97,.668),mat(tex='note2',rough=.95),(-pi/2,0,.25)); p=ME9(hands=('open','open')); warm(30,(.4,-.6,2.0),(1.1,1,.7)); c=Cam(34)
    def u(t,k): put(p,.42,.78,.75); p.stand(); p.live(t,(.4,-.55),lid=-.03,brow=1,yaw=.1,pitch=.16,lean=.14,k=.4); p.face(smile=-.6,open=.25); p.L=V((-.27,-.02,.76)); p.R=V((.27,.06,.76)); p.solve(); up(c,mix((1.02,-.75,1.50),(1.05,.25,1.40),glide(k)),mix((.90,.9,1.15),(1.05,1.0,.72),glide(k)),t,.004,.04)
    return u
@shot
def s_note2():   # крупно: «Завтра на бис»
    sky('#1a1210',.4); fast(2,1,4); plane(3,3,(0,0,0),mat(tex='wood_dark',rough=.5,tint='#8a4c2a'),(-pi/2,0,0)); n=plane(.6,.8,(0,0,.012),mat(tex='note2',rough=.95),(-pi/2,0,0)); L_=light('AREA',(-.8,-.6,1.2),16,'#ffc890',.4,(0,0,0)); R=light('AREA',(.9,.4,.9),3,'#ff2a18',.4,(0,0,0)); a=axe(None,(0,0,0),(0,0,0),.8); SHD=box((.5,.3,.02),(1.8,.9,1.0),mat('#000'),0); c=Cam(44)
    def u(t,k): z=ss(t,.0,1.9); a.location=(.62,.30,.05); a.rotation_euler=(pi/2-.02,.0,2.6); R.data.energy=3+22*ss(t,.9,1.3); L_.data.energy=16*(1-.4*ss(t,.9,1.3))*(1 if math.sin(t*40)*math.sin(t*23)<.8 else .5); SHD.location=(mix(1.6,.30,ss(t,.7,1.9)),.25,.8); up(c,mix((.02,-.42,1.45),(.0,-.22,1.30),z),mix((0,.04,0),(0,-.05,0),z),t,.002,.10-.12*z)
    return u
@shot
def s_last():   # ты оборачиваешься: в комнате весь зал — вся рулетка пришла на концерт
    P=Parlor(h=12,m=0,lampk=.55); P.dim(.5); P.ch.location=(-.55,.95,0); P.ch.rotation_euler=(0,0,.12); C=caps9(); W=AXM(hands=('hold','relax')); glint(W,3.5); a=axe(None,(0,0,0),(0,0,0),1.1); p=ME9(hands=('hold','hold')); D_=Drum(p); G=[(ginst(C[k],(x,y,0),(0,0,yw),s),x,y,z) for k,x,y,yw,s,z in(('jr',.42,1.55,-.10,1.0,0),('zo',-1.22,1.62,.20,1.0,.3),('ho',.95,1.05,-.30,.97,.6),('la',-1.42,.78,.45,.97,.2),('q1',-.42,1.78,0,1.08,.8))]; KL=light('AREA',(-.6,-1.6,2.3),0,'#ffb060',.7,(-.2,1.2,1.2)); RL=redl(10,(1.8,-.6,.6),(0,1.2,1.2)); c=Cam(25)
    def u(t,k):
        KL.data.energy=8+42*ss(t,.75,1.0); RL.data.energy=10+20*ss(t,.75,1.0); put(p,.62,-.62,.35+2.35*ss(t,.10,.62)); p.stand(-.03,.02,.03,-.02); p.live(t,(0,.0),lid=-.05,brow=1,blink=False,k=.1); D_.go(.2,0,1.02); 
        put(W,-.55,.98,.12); W.sit(.47); b=max(0,math.sin((t-.9)*2*pi*1.9))*ss(t,1.0,1.2); f=W.legs[1][2]; W.live(t,(.35,-.05),.12,low=.25*ss(t,1.2,1.5),anger=.3,blink=False,k=.2,lean=.02,roll=.06*math.sin(t*1.9*pi)*ss(t,1,1.3)); f.rotation_euler=(-.5*b,0,0); W.R=V((.30,-.34,.98)); W.L=V((-.34,-.24,.86)); W.solve(); h=V(W.root.location)+Matrix.Rotation(.12,3,'Z')@V((.30,-.40,.0)); a.location=h+V((0,0,.02)); a.rotation_euler=(-.05,.06,pi*.5+.4)
        for i,(o,x,y,z) in enumerate(G): o.location=(x,y,.02*abs(math.sin((t+z)*1.9*pi))*ss(t,1.0,1.2)); o.rotation_euler.y=.04*math.sin((t+z)*1.9*pi)*ss(t,1,1.2)
        z=ss(t,.30,2.4); up(c,mix((.95,-1.95,1.55),(.10,-1.80,1.45),z),mix((.35,.0,1.30),(-.22,1.1,1.18),ss(t,.35,1.2)),t,.003,.0)
    return u

@shot
def s_jazz():
    P=Parlor(h=12,m=2,lampk=.8); c=Cam(24); r=random.Random(7); NT=[]; NM_=[emat(x,1.6) for x in('#ffd070','#ff7a4a','#fff2d0')]
    for i in range(11):
        g=empty(); m=NM_[i%3]; IK(sph(.045,(0,0,0),m,g,(1.25,.6,.9),14),.004); IK(cyl(.010,.22,(.045,0,.11),m,g,seg=8),.003); IK(prism([(.045,.22),(.12,.15),(.13,.09),(.10,.13),(.045,.15)],.012,m,g),.003); NT.append((g,r.uniform(-.75,.6),r.uniform(.05,.8),r.uniform(0,.3),r.uniform(-3,3)))
    L_=light('AREA',(.4,-.3,1.7),30,'#ffc060',.5,(1.2,1.1,1.1))
    def u(t,k):
        P.G.spin(t*9); P.G.play(.05); P.G.glow.data.energy=22*math.exp(-t*2.4)+5; b=1+.07*math.exp(-((t*3.2)%1)*5); P.G.g.scale=(b,2-b if 0 else b,1/b+.0); 
        for g,vx,vz,d,w in NT: q=max(0,t-d); g.location=(1.10+vx*q*1.8,.92-1.7*q,1.18+vz*q); g.scale=(min(1,q*9)+.001,)*3; g.rotation_euler=(0,.5*math.sin(w+t*6),0)
        up(c,mix((1.02,-.62,1.12),(1.00,-.30,1.16),eo(k)),(1.16,1.0,1.14),t,.012,.10*math.sin(t*20)*math.exp(-t*3))
    return u
