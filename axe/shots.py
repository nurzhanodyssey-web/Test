# Планы серии «Дровосек, Новый Орлеан 1919»
from ax import *
from meta import M as ML
_mix=mix
def mix(a,b,k): return a+(b-a)*k if isinstance(a,(int,float)) else V(a)*(1-k)+V(b)*k
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
def up(c,p,q,t=0,a=.006,roll=0,lens=None): cam_(c,p,q,roll,t,a,lens)
def lerp(t,a,b,P,Q,e=ss): k=e(t,a,b); return mix(V(P),V(Q),k)
def shk(t,t0,a=.02,f=60,d=9): return a*math.exp(-max(0,t-t0)*d)*math.sin((t-t0)*f) if t>=t0 else 0
def put(p,x,y,yaw=0,z=0): p.root.location=(x,y,z); p.root.rotation_euler=(0,0,yaw); return p
def stand_crank(P,p,a,t,look=(.1,-.1),x=.60,y=1.08,yaw=.80,lean=.10,**k):   # ты у граммофона, рука на ручке
    put(p,x,y,yaw); h=P.G.crank(a); p.stand(-.03,.05,.05,-.08); p.L=V((-.30,.05,.76)); p.live(t,look,lean=lean+.035*math.sin(a),side=.03*math.cos(a),**k); wh(p,1,h); p.solve()
def seated(P,p,t,look=(0,0),**k): put(p,-.02,.33,k.pop('ry',0)); p.sit(.47); p.L=V((-.36,-.27,.80)); p.R=V((.36,-.27,.80)); p.eh=[V((-1,.3,-.2)),V((1,.3,-.2))]; p.live(t,look,**k)
def shadowman(x,y,yaw=0,s=1.0,ax=True):   # силуэт с топором (для окна и двери)
    p=AXM(h=1.13*s); put(p,x,y,yaw); p.L=V((-.27,-.08,.76)); p.R=V((.25,-.26,1.04)); a=None
    if ax: a=axe(p.body,(.25,-.30,.62),(-.12,-.10,-pi*.5),1.0)
    return p
# ================================================================ РУЛЕТКА
ORD=['jr','q1','ho','la','q2','zo','jr','ho','q1','la','zo','q2','jr','ho','la','q1','zo','AX','jr','q2','ho','la']
NM=dict(jr='jr',ho='ho',la='la',zo='zo')
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps9(); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('AX')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='AX': win=AXM(); glint(win,2.6); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(1.02,)*3; ax=axe(win.body,(0,0,0),(0,0,0),1.0)
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.0); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.8,-1.7,2.2),0,'#fff0d8',.5,(0,0,1.6))
    GW=[o for o in win.root.parent.children if o.type=='MESH' and GL.name in [m.name for m in o.data.materials if m]]
    for l in LT+[KL]: nolight(l,GW[0])
    T1=2.88; x0=-1.6*SPc; x1=-(WINi*SPc)
    def pos(t): u=cl(t/T1); return x0+(x1-x0)*(1-(1-u)**2.5)
    for f in range(-2,340): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33); fk=[(2.93,.12),(3.00,.7),(3.07,.08),(3.14,.45),(3.20,.0),(3.46,.0),(3.49,1.5),(3.62,1.0)]
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; w=1
        if t>=2.93:
            for i,(a,b) in enumerate(fk):
                if t>=a: w=b if i<5 or i>=len(fk)-1 else mix(b,fk[i+1][1],cl((t-a)/(fk[i+1][0]-a)))
        dm=ss(t,3.49,3.85)
        for l,e,q in zip(LT,E,(.50,.85,.55)): l.data.energy=e*w*(1-(1-q)*dm)
        RL.data.energy=(1-min(1,w))*70 if t<3.49 else 0; KL.data.energy=22*ss(t,3.5,3.9); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        # Дровосек поднимает голову и кладёт топор на плечо
        y=ss(t,3.62,4.05); z=back(t,3.95,4.35,1.2); win.L=V((-.27,-.12,.78)); win.R=V((mix(.27,.24,z),mix(-.18,-.27,z),mix(.72,1.00,z))); win.eh=[V((-.6,.5,-.4)),V((1,.2,-.5))]
        grip(ax,win,1,(-.05,-.10+.02*z,pi),.30)
        win.live(t,(0,.0),.10,yaw=.02,pitch=.34*(1-y)-.02,k=.3,anger=.7,blink=t>3.8,roll=.10*ss(t,4.4,5.0))
        q=glide(cl(t/2.9)); z=ss(t,3.42,4.2); y=ss(t,4.0,5.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.75,1.58),z),(-.05,-1.95,1.66),y); tg=mix(mix((0,0,1.52),(0,0,1.62),z),(.0,0,1.74),y); c.look(p,tg,-.01*math.sin(t*1.1))
    return u
# ================================================================ ПРАВИЛО
@shot
def s_rule():
    P=Parlor(lampk=.5,h=12); P.dim(.35); R=light('AREA',(.2,-.6,2.0),70,'#ff2a18',.6,(1.25,1.2,.95)); K=light('AREA',(2.3,-.2,1.8),34,'#ffd9a0',.5,(1.25,1.2,1.0)); c=Cam(36)
    def u(t,k):
        P.G.spin(t*8.2); P.G.play(.15+.1*k); P.G.crank(t*7); P.G.glow.data.energy=3+2*math.sin(t*13); R.data.energy=70*(.75+.25*math.sin(t*9)); z=ss(t,0,.5); up(c,mix((.55,-.55,1.55),(.95,-.05-.10*k,1.28),z),mix((1.2,1.2,1.0),(1.2,1.25,1.03),z),t,.004,.10-.08*z)
    return u
# ================================================================ ГОРОД И ОН
def nstreet(k=.6,seed=0,n=6,lp=260,half=2.9,y0=-4): nightsky(k,'#34508c','#0a1026'); fast(1,1,3); ground(40,90); street(y0,n,half,seed,palms=False,lp=lp); moon((3.4,42,19),2.3); return moonlight(1.0)
def folk(cop=False): return [JZ(0),BAB(),ME9(seed=5,beard=None,hc='#a8602a'),JZ(1),COP(0) if cop else JZ(2),ME9(cloth='c_jz2',sleeve='c_jz2s',seed=6,skin='d1',hc='#120d0b')]
@shot
def s_city():
    nstreet(.8); c=Cam(24); tr=empty((0,16,0)); Y=mat('#8a2a20',rough=.5); IK(box((1.9,4.6,1.5),(0,0,1.25),Y,.08,parent=tr),.02); IK(box((2.0,4.8,.16),(0,0,2.55),mat('#e2d2a8',rough=.6),.06,parent=tr),.015); [IK(box((.12,.10,1.0),(x,-2.3,2.0),Y,.01,parent=tr),.01) for x in(-.9,-.3,.3,.9)]; plane(1.7,.55,(0,-2.28,2.12),emat('#ffcf80',3),parent=tr); HL=light('SPOT',(0,-2.5,1.2),900,'#ffe0a0',.1,(0,-12,.2),60,.6,tr); HL.location=(0,-2.5,1.3); sph(.16,(0,-2.36,1.25),emat('#fff2c8',14),tr); [cyl(.02,60,(x,20,.02),mat('#9a9aa0',metal=.8,rough=.2),rot=(pi/2,0,0),seg=6) for x in(-.7,.7)]
    F=folk(); [put(p,x,y,yw) for p,(x,y,yw) in zip(F,((-1.9,5,.7),(-2.3,8,1.2),(2.0,6,-1),(2.2,9.5,-.8),(-2.1,11.5,.4),(2.1,3.6,-1.3)))]
    def u(t,k): tr.location.y=13-5.4*t; [p.live(t) for p in F]; up(c,(mix(-1.3,-.9,k),mix(-3.6,-2.2,k),mix(5.4,1.9,ss(k))),(mix(.3,.2,k),9,mix(2.6,2.2,k)),t,.01,mix(-.10,.03,k))
    return u
@shot
def s_year():
    nstreet(.6,1); W=mat(tex='wood_dark',rough=.8,tint='#a87a54',bump=.3); [IK(box((.34,.05,2.6),(-1.7+.36*i,1.2,1.2),W,.01,rot=(0,.006*(-1)**i,0)),.006) for i in range(10)]; pst=[sheet('poster',.62,.86,(x,1.165-.004*i,1.45+dz),(0,rz,0)) for i,(x,dz,rz) in enumerate(((-.05,0,.04),(-.78,.12,-.06),(.72,-.1,-.05)))]; p=ME9(hat='cap'); light('AREA',(-1.4,-1.4,2.8),90,'#ffb65c',.5,(0,1.2,1.4)); light('AREA',(1.6,-1,2),20,'#6f8cff',.8,(0,.6,1.4)); c=Cam(34); lamp((-1.9,.4,0),80)
    def u(t,k): put(p,.50,.30,pi-.55+.25*k); p.stand(-.02,.05,.03,-.06); p.live(t,(-.3,.1),yaw=.35-1.35*ss(t,.75,1.1),lean=.04,brow=.5+.5*ss(t,.8,1.0),lid=.02); p.face(smile=-.4); z=glide(k); up(c,mix((.62,-2.0,1.45),(-.02,-.95,1.50),z),mix((.1,1.0,1.42),(.06,1.1,1.50),z),t,.006,-.04*(1-z))
    return u
@shot
def s_come():
    nstreet(.5,2,lp=0); p=AXM(); glint(p,3); a=axe(p.body,(.27,-.06,.40),(.5,0,pi*.5),1.0); a.hide_render=True; [setattr(o,'hide_render',True) for o in grp(a)]; light('SPOT',(0,9.5,3.4),2600,'#ffd08a',.12,(0,1,.0),62,.4); sph(.14,(0,9.8,3.5),emat('#ffe2a0',12)); IK(cyl(.05,3.6,(.0,9.9,1.8),mat('#141216'),seg=10),.01); light('AREA',(-1,-3,2.2),6,'#7f9dff',1,(0,2,1.4)); c=Cam(30)
    def u(t,k): ph=t*1.55; put(p,.06*math.sin(ph*2*pi),4.6-1.75*t,.0); b=p.walk(ph,.24); p.live(t,(0,0),.12,anger=.6,dz=b,lean=.05); up(c,(mix(.5,-.15,k),mix(-1.7,-1.1,k),mix(.32,.75,k)),(0,3.4,mix(1.0,1.45,k)),t,.008,mix(.05,-.03,k))
    return u
@shot
def s_chis():
    K=Kitchen(ax=False,lampk=0); K.L[0].data.energy=0; K.fire.data.energy=0; K.L[1].data.energy=0; light('AREA',(-1.0,3.8,1.6),40,'#8fb0ff',.5,(-.2,1.8,.7)); light('AREA',(.8,3.4,2.0),30,'#ffb65c',.3,(-.2,1.8,.7)); bpy.data.objects.remove([o for o in bpy.data.objects if o.name.startswith('plane') and abs(o.location.y-3.8)<.01][0]) if [o for o in bpy.data.objects if o.name.startswith('plane') and abs(o.location.y-3.8)<.01] else None
    p=AXM(); put(p,-.62,2.42,.25); light('AREA',(.9,3.4,1.4),46,'#a8c0ff',.5,(-.3,1.9,.6)); light('AREA',(-1.4,3.2,2.0),40,'#ffb65c',.5,(-.3,1.9,.8)); G=empty(); IK(cyl(.017,.12,(0,0,.11),WD('#c98a4c'),G,seg=12),.003); IK(box((.030,.008,.13),(0,0,-.01),mat('#e8edf2',rough=.12,metal=.7),.001,parent=G),.003); r=random.Random(3); CH=[(IK(box((.03,.006,.012),(0,0,0),mat('#c8a878'),0,rot=(r.random()*3,r.random()*3,0)),.002),r.uniform(-.5,.5),r.uniform(.3,1),r.uniform(.2,1.2)) for _ in range(16)]; IN=light('AREA',(-.2,.9,.8),0,'#ffb050',.3,(-.25,2.6,.7)); c=Cam(38)
    def u(t,k):
        q=cl(t/.55); path=[(-.33,.97),(-.33,.24),(-.07,.24),(-.07,.97)]; s_=q*3; i=min(2,int(s_)); f=s_-i; x=mix(path[i][0],path[i+1][0],f); z=mix(path[i][1],path[i+1][1],f); j=.012*math.sin(t*90); G.location=(x,1.88+j,z); G.rotation_euler=(-1.15,.0,.2); e=ei(t,.40,.62); K.pan.location=(-.195,-.9*e,.60-.5*e); K.pan.rotation_euler=(1.4*e,0,0); IN.data.energy=60*e
        p.live(t,(.1,-.4),lean=.62,dz=-.36); wh(p,0,V((x-.02,1.99,z+.05))); p.R=V((.3,-.2,.6)); p.solve()
        for o,vx,vz,vy in CH: T_=max(0,t-.06); o.location=(x*0-.2+vx*T_,1.9+vy*T_,.65+vz*T_-3*T_*T_)
        up(c,(.62-.12*k,3.35-.25*k,.92),(-.22,1.8,.62),t,.012,.06)
    return u
@shot
def s_eye():
    K=Kitchen(lampk=.35,hole=True); p=AXM(); glint(p,3.2); c=Cam(36); light('AREA',(-.5,.7,.35),7,'#ff9a50',.4,(-.2,2,.6))
    def u(t,k): e=eo(t,.04,.32); put(p,-.20,2.24+.45*(1-e),0); p.live(t,(.55*math.sin(t*7)*(t>.3),-.05),.05,lean=.55,dz=-.72,pitch=-.5,anger=.5,blink=False); up(c,mix((-.02,.10,.62),(-.16,.72,.60),glide(k)),(-.20,1.9,.60),t,.007,-.05+.05*k)
    return u
@shot
def s_noaxe():
    nstreet(.5,1,lp=170); p=AXM(hands=('open','open')); glint(p,3); light('AREA',(-1.5,-1.6,2.6),75,'#ffc27a',.6,(0,0,1.3)); light('AREA',(1.6,1.2,2.2),70,'#6f8cff',.6,(0,0,1.4)); c=Cam(33)
    def u(t,k): e=back(t,.12,.45,1.3); put(p,0,0,0); p.stand(-.03,.02,.03,-.02); p.live(t,(0,.0),.12,anger=.5,yaw=.12*math.sin(t*3.6)); p.L=V((mix(-.27,-.52,e),mix(-.06,-.22,e),mix(.74,1.10,e))); p.R=V((mix(.27,.52,e),mix(-.06,-.22,e),mix(.74,1.10,e))); p.hr=[(0,-1.9*e,.6*e),(0,1.9*e,-.6*e)]; p.solve(); up(c,(mix(.45,-.30,k),mix(-2.9,-2.35,k),1.25),(0,0,1.32),t,.006,mix(.03,-.03,k))
    return u
@shot
def s_yours():
    K=Kitchen(lampk=1); p=AXM(); X0=V((.60,1.42,0)); light('AREA',(-.5,-.6,1.4),26,'#ffd0a0',.5,(.6,1.4,.7)); c=Cam(34); ax=K.axe; r0=Vector(ax.rotation_euler)
    def u(t,k): e=eo(t,.05,.42); l=ss(t,.50,.95); q=X0+V((-.02,-.02,.62+.02)); h=mix(V((-.05,1.0,1.35)),q,e)+V((-.16,-.40,.40))*l; put(p,-.12,1.02,.95); p.live(t,(.3,-.3),lean=.22-.14*l); wh(p,1,h); p.solve(); E_=Euler((r0.x+.05*l,r0.y+.25*l,r0.z-1.2*l)); ax.rotation_euler=E_; ax.location=X0 if l<=0 else h+V((.02,-.02,-.05))-E_.to_matrix()@V((0,0,.62*1.25*(1-.35*l))); up(c,mix((1.35,-.75,.62),(1.05,-.55,1.02),glide(k)),mix((.55,1.35,.62),(.45,1.25,1.02),l),t,.006,.06-.05*k)
    return u
@shot
def s_cops():
    nstreet(.7,3,lp=260); P=[COP(0),COP(1),COP(2)]; [put(p,x,y,yw) for p,(x,y,yw) in zip(P,((-.62,.25,.25),(.0,-.05,0),(.66,.25,-.3)))]; light('AREA',(-1.5,-2.4,2.6),110,'#ffd6a0',.8,(0,0,1.4)); light('AREA',(2,-1,2),40,'#6f8cff',.8,(0,0,1.4)); W=AXM(); glint(W,3); c=Cam(31)
    def u(t,k):
        for i,p in enumerate(P): s=(-1,1,1)[i]; p.stand(-.02,.03,.03,-.03); w=math.sin(t*6.5+i*2); p.live(t,(.9*s*(1 if w>0 else -1),.05),.04,yaw=.65*s*math.sin(t*5.2+i),brow=.9,blink=False); p.face(smile=-.55,open=.15); p.L=V((-.27,-.10,.76)); p.R=V((.27,-.10,.76)); 
        P[1].R=V((.17,-.16,1.60+.015*math.sin(t*22))); P[1].eh[1]=V((1,.2,0)); P[0].R=V((.30,-.46,1.20)); P[2].L=V((-.52,-.30,1.18)); [p.solve() for p in P]; ph=t*1.6; put(W,-2.1+2.6*t,3.2,pi/2); W.walk(ph,.22); W.live(t,(.4,0),.1,yaw=-.5); up(c,(mix(-.35,.35,k),-2.75+.2*k,1.42),(0,.2,1.42),t,.006,mix(-.04,.04,k))
    return u
@shot
def s_write():
    sky('#0a0810',.3); fast(2,1,4); floor(5,5,mat(tex='parquet',rough=.5),(0,0,0),.5); bwall('wall_kt',2.8,[],-2.5,2.5,1.9); IK(box((1.5,.8,.06),(0,0,.75),WD('#6a3c22'),.01),.006); [IK(box((.08,.08,.72),(x,.3,.36),WD('#5a3018'),.01),.004) for x in(-.65,.65)]; o=plane(.36,.48,(.06,-.10,.783),mat(tex='letter',rough=.9),rot=(-pi/2,0,.10)); cd=candle(None,(-.42,.08,.78),.20,30); p=AXM(hands=('flat','hold')); put(p,.02,.52,0); p.sit(.47); pen=empty(); IK(cyl(.006,.20,(0,0,.09),mat('#e8dcc0'),pen,seg=8),.002); IK(prism([(0,.12),(.035,.18),(.045,.30),(.0,.34),(-.02,.24)],.004,mat('#f0ece2'),pen),.002); light('AREA',(.9,-.7,1.7),16,'#7f9dff',.6,(0,.2,.95)); c=Cam(35); axk=axe(None,(.56,.0,.80),(pi/2-.03,0,pi/2+.4),.9)
    def u(t,k): q_=(t*1.9)%1; x=.06+(-.13+.26*(q_/.78 if q_<.78 else 1-ss(q_,.78,1))); y=-.05*(int(t*1.9)+ss(q_,.78,1)); pen.location=(x,y,.79); pen.rotation_euler=(-.35,.45,0); p.live(t,(.0,-.6),lean=.24,pitch=.12,anger=.4); wh(p,1,V((x+.05,y+.02,.885+.008*math.sin(t*40)))); wh(p,0,V((-.18,-.06,.82))); p.solve(); isinstance(cd,tuple) and flick(cd[1],cd[2] if len(cd)>2 else None,t,16) if 0 else None; up(c,mix((.55,-1.25,1.55),(.36,-.95,1.38),k),(.0,.12,1.02),t,.005,.05)
    return u
@shot
def s_paper():
    nstreet(.7,2); o=sheet('np1',.9,1.2,(0,0,1.5)); g=empty((0,0,1.5)); o.parent=g; o.location=(0,0,0); light('AREA',(-1,-3,3),120,'#fff0dc',1,(0,0,1.5)); r=random.Random(2); B=[(sheet('np1',.45,.6,(0,0,0)),r.uniform(-1.4,1.4),r.uniform(1,4),r.uniform(0,6),r.uniform(1,2.4)) for _ in range(9)]; c=Cam(36)
    def u(t,k):
        e=eo(t,0,.40); g.rotation_euler=(0,(1-e)*9.5,0); g.scale=(.05+.95*e,)*3
        for b,x,y,ph,v in B: b.location=(x+.2*math.sin(t*3+ph),y,3.6-v*t-ph*.35); b.rotation_euler=(t*3+ph,t*2+ph,.5)
        z=ss(t,.42,1.12); up(c,mix((0,-2.7,1.5),(.02,-1.55,1.70),z),mix((0,0,1.5),(.0,0,1.74),z),t,.004,.05*k+shk(t,.38,.03))
    return u
def calwall(tex,day,hh=12):
    sky('#1a1630',.4); fast(2,1,4); bwall('wall_ax',2.9,[],-2.5,2.5,1.0); light('AREA',(-1.2,-1.2,2.3),46,'#ffb060',.6,(0,1,1.5)); light('AREA',(1.4,-1,1.6),14,'#6f8cff',.6,(0,1,1.5))
@shot
def s_tues():
    calwall(0,0); IK(box((.50,.03,.66),(0,.975,1.5),mat('#4a2a1c',rough=.7),.01),.006); n=sheet('cal18',.44,.58,(0,.945,1.49)); r=[]
    for i in range(2): g=empty((0,.935-.006*i,1.78)); o=sheet('cal17',.44,.58,(0,0,-.29),parent=g); r.append(g)
    c=Cam(38)
    def u(t,k):
        for i,g in enumerate(r[::-1]): a=.05+.16*i; e=ei(t,a,a+.22); g.rotation_euler=(-2.6*e,.5*e,0); g.location=(-.5*e,.935-1.3*e,1.78-.2*e)
        z=glide(k); up(c,mix((.40,-.62,1.36),(.0,-.02,1.5),z),(0,.95,1.49),t,.004,.10*(1-z)+shk(t,.42,.03))
    return u
@shot
def s_midn():
    calwall(0,0); q,st=wclock(None,(0,.93,1.5),.30,11,30); mn=plane(1.0,.02,(0,3,0),emat('#000',0)); L_=light('AREA',(0,-.6,2.0),0,'#ff2a18',.5,(0,1,1.5)); c=Cam(38)
    def u(t,k): e=ei(t,0,.42); st(11.35+.65*e); L_.data.energy=90*(t>.42)*(.7+.3*math.sin(t*30)); z=glide(k); up(c,mix((-.45,-.75,1.7),(0,-.12,1.5),z),(0,.95,1.5),t,.004,-.16*(1-z)+shk(t,.42,.05,70))
    return u
@shot
def s_icome():
    nstreet(.4,1,lp=90); p=AXM(); glint(p,3.5); K=light('AREA',(-1.0,-1.1,1.9),14,'#ffb870',.4,(0,0,1.8)); light('AREA',(1.2,.8,2.3),60,'#6f8cff',.4,(0,0,1.7)); a=axe(p.body,(0,0,0),(0,0,0),1); c=Cam(40)
    def u(t,k): put(p,0,0,0); e=back(t,.10,.38,1.4); p.R=V((.33,-.27,.78+.30*e)); p.L=V((-.27,-.1,.75)); grip(a,p,1,(-.05,-.10,pi),.42); p.live(t,(0,0),.10,anger=.8,pitch=.20*(1-ss(t,.05,.35)),roll=.10*k,blink=False); p.solve(); up(c,mix((.25,-1.65,1.66),(.02,-.92,1.82),glide(k)),(0,0,1.80),t,.006,.04)
    return u
# ================================================================ ПОЛНОЧЬ
@shot
def s_wait():
    P=Parlor(h=11,m=58); p=ME9(hands=('open','relax')); c=Cam(30)
    def u(t,k): put(p,.42,1.42,pi-.75); p.stand(-.02,.03,.02,-.04); p.live(t,(-.7,.1),.0,yaw=-.35+1.5*ss(t,.38,.60),brow=1,lean=.08*(1-ss(t,.4,.6)),blink=False); p.face(smile=-.7,open=.18*(t>.5)); wh(p,0,V((.60,1.82,1.42))); p.solve(); up(c,mix((-.55,-.9,1.42),(-.25,-.25,1.50),glide(k)),(.38,1.5,1.40),t,.006,-.03)
    return u
@shot
def s_midn2():
    P=Parlor(h=11,m=59); W=shadowman(.95,3.2,-pi/2); glint(W,3); c=Cam(44); light('AREA',(.8,.4,1.8),14,'#ffb060',.4,(1.38,1.95,2.12))
    def u(t,k): P.setc(11.98+.02*(t>.18)); W.live(t,(0,0),.1); up(c,mix((1.0,.15,1.95),(1.25,.72,2.08),glide(k)),(1.38,1.95,2.12),t,.003,.08*(1-k)+shk(t,.18,.05,70))
    return u
@shot
def s_play():
    nstreet(1.0,1,lp=420); F=folk(True); G=[]; r=random.Random(4); F2=folk(); [p.solve() for p in F2]; G=[group(p.root) for p in F2]; I=[ginst(G[i%6],(r.uniform(-2.7,2.7),3.4+.62*i,0),(0,0,r.uniform(-.6,.6))) for i in range(22)]; X=[(-1.25,.7),(.0,.2),(1.15,.75),(-.6,1.9),(.65,2.0),(1.95,1.9)]; T_=trumpet(F[0].body); light('AREA',(-1.8,-2.2,3),170,'#ffc070',1,(0,1,1.2)); light('AREA',(2.2,-1.5,2.4),80,'#ff5a7a',1,(0,1,1.2)); c=Cam(25)
    def u(t,k):
        for i,(p,(x,y)) in enumerate(zip(F,X)): put(p,x,y,-.22*x); dance(p,t,i*.5,rate=3.2,look=(0,.1)); p.face(smile=1,open=.45*abs(math.sin(t*9+i)))
        p=F[0]; p.L=V((-.06,-.30,1.36)); p.R=V((.05,-.36,1.38)); T_.location=(0,-.17,1.41); T_.rotation_euler=(-.35+.12*math.sin(t*10),0,0); p.face(smile=0,open=0,w=.6); p.solve()
        for i,o in enumerate(I): b=abs(math.sin(t*3.2*pi+i*.7)); o.location.z=.13*b; o.rotation_euler.x=.05*math.sin(t*10+i); o.rotation_euler.y=.10*math.sin(t*3.2*pi+i)
        up(c,(mix(-.7,.6,k),mix(-2.2,-1.7,k),mix(2.9,1.3,ss(k))),(0,2.0,1.35),t,.01,mix(-.09,.05,k))
    return u
@shot
def s_trump():
    nstreet(1.0,2,lp=300); p=JZ(0,hands=('hold','hold')); T_=trumpet(p.body); light('AREA',(-1.2,-1.6,2.4),90,'#ffd08a',.6,(0,0,1.5)); light('AREA',(1.4,-1,1.4),40,'#ff4a6a',.6,(0,0,1.5)); c=Cam(24)
    def u(t,k): e=eo(t,0,.22); put(p,0,0,0); p.live(t,(0,.1),.25,pitch=-.16*e,lean=-.10*e,brow=1,blink=False); ch=1+.2*abs(math.sin(t*30)); p.face(open=0,w=.6); T_.location=(0,-.185,1.385+.02*e); T_.rotation_euler=(-.16*e,0,.04*math.sin(t*20)); p.L=V((-.05,-.36,1.36)); p.R=V((.05,-.42,1.42)); p.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; p.solve(); up(c,(mix(.62,.50,k),mix(-1.65,-1.25,k),1.52),(0,-.1,1.47),t,.006,.14*math.sin(t*14)*.4)
    return u
@shot
def s_piano():
    sky('#241420',.5); fast(2,1,4); floor(6,6,mat(tex='parquet',rough=.35),(0,0,0),.5); bwall('wall_ax',3,[],-3,3,1.5); Bk=mat('#17131a',rough=.2,spec=.6); IK(box((1.5,.55,.10),(0,-.05,.74),Bk,.02),.008); IK(box((1.5,.34,1.26),(0,.36,.63),Bk,.02),.008); IK(box((1.6,.42,.05),(0,.34,1.28),Bk,.015),.008); K1=mat('#f4efe2',rough=.35); KY=[IK(box((.058,.24,.03),(-.67+.0609*i,-.19,.80),K1,.003),.002) for i in range(23)]; [IK(box((.030,.14,.03),(-.64+.0609*i,-.13,.826),Bk,.003),.002) for i in range(22) if i%7 not in(2,6)]; p=JZ(1,skin='d2',hands=('type','type')); fed(p,'#7a2a26','#f0d8a0',k=.55); c=Cam(28); light('AREA',(-1.4,-1.6,2.4),80,'#ffc070',.6,(0,-.2,1)); light('AREA',(1.6,-1.2,1.8),40,'#ff4a6a',.6,(0,-.2,1.2)); IK(cyl(.2,.06,(0,-.86,.47),mat('#7a2a26',rough=.8),seg=24),.006)
    def u(t,k): put(p,0,-.80,pi-.0); p.sit(.47); x1=.30+.16*math.sin(t*9); x2=-.28+.14*math.sin(t*11+1); p.live(t,(0,.1),0,yaw=-1.25,twist=-.15,roll=.12*math.sin(t*14),lean=.10,brow=1,blink=False); p.face(smile=1,open=.3); wh(p,0,V((x1,-.24,.92+.045*abs(math.sin(t*24))))); wh(p,1,V((x2,-.24,.92+.045*abs(math.cos(t*24))))); p.solve(); [setattr(o.location,'z',.80-.014*(abs(o.location.x-x1)<.06 and math.sin(t*24)>0 or abs(o.location.x-x2)<.06 and math.cos(t*24)>0)) for o in KY]; up(c,(mix(1.55,1.35,k),mix(-1.05,-1.35,k),mix(1.72,1.45,k)),(.05,-.55,1.10),t,.006,-.10+.06*math.sin(t*12))
    return u
@shot
def s_pots():
    K=Kitchen(lampk=1.6,ax=False); p=BAB(); a,b=pot(p.body),ladle(p.body); light('AREA',(-1.0,-2,2.2),60,'#ffd6a0',.7,(0,0,1.3)); c=Cam(30)
    def u(t,k): h=abs(math.sin(t*15)); put(p,0,0,0); p.stand(-.02,0,.02,0); p.live(t,(0,0),0,roll=.10*math.sin(t*15),brow=1,blink=False,dz=.02*h); p.face(smile=1,open=.7); p.L=V((-.30,-.34,1.06)); p.R=V((.30,-.36,1.02+.10*h)); a.location=p.L+V((.17,.0,-.02)); a.rotation_euler=(.9,0,pi); b.location=p.R; b.rotation_euler=(.55,-1.15+.45*h,0); p.solve(); up(c,(mix(.4,-.25,k),mix(-1.75,-1.45,k),1.45),(0,0,1.36),t,.008,.10*math.sin(t*15)*.5)
    return u
# ================================================================ ГРАММОФОН
@shot
def s_you():
    P=Parlor(h=12,m=6); p=ME9(hands=('open','open')); c=Cam(30)
    def u(t,k): put(p,.52,.98,.35); p.stand(-.02,.02,.03,-.03); e=back(t,.22,.50,1.3); p.live(t,(.7*ss(t,.15,.35)-.5*ss(t,.85,1.0),-.1),.05,yaw=.55*ss(t,.15,.4)-.75*ss(t,.80,1.05),brow=.8,roll=.06); p.face(smile=-.5+.3*k); p.L=V((-.27,-.12,.78)); wh(p,1,V((mix(.8,.98,e),.86,.86+.25*e))); p.solve(); P.G.spin(0); up(c,mix((.55,-1.75,1.45),(.95,-1.25,1.35),glide(k)),(.92,1.1,1.14),t,.006,.04)
    return u
@shot
def s_disc():
    P=Parlor(h=12,m=7); p=ME9(hands=('hold','hold')); d=empty(); o=disc(.17,(0,0,0),mat(tex='record',rough=.2,spec=.8),d); IK(cyl(.172,.006,(0,.006,0),mat('#0c0a0c',rough=.3),d,rot=(pi/2,0,0),seg=40),.004); c=Cam(36); light('AREA',(-.4,-1.6,2.2),24,'#ffd6a0',.5,(.3,.6,1.3))
    def u(t,k): put(p,.45,.80,.12); p.stand(); e=back(t,0,.28,1.2); p.live(t,(0,-.45+.45*ss(t,.45,.65)),.05,brow=.6,pitch=.04); p.face(smile=-.2); p.L=V((-.185,-.34,1.12*e)); p.R=V((.185,-.34,1.12*e)); p.solve(); d.location=p.root.location+Matrix.Rotation(.12,3,'Z')@V((0,-.40,1.12*e)); d.rotation_euler=(-.15,2.6*(1-ss(t,0,.8)),.12); up(c,mix((.62,-1.15,1.36),(.52,-.70,1.30),glide(k)),(.47,.6,1.27),t,.005,-.05*(1-k))
    return u
@shot
def s_three():
    P=Parlor(h=12,m=8); P.G.nohorn(); L_=light('AREA',(.7,.2,1.9),26,'#ffd09a',.4,(1.25,1.2,.9)); c=Cam(40)
    def u(t,k): P.G.spin(t*8.2); d=ss(t,.0,.30); P.G.play(.02+.80*ss(t,.35,1.25)); P.G.arm.location.z=.262+.05*(1-d); P.G.crank(-.6); z=glide(k); up(c,mix((.90,.42,1.42),(1.05,.62,1.22),z),(1.22,1.20,.92),t,.003,.10-.14*z)
    return u
@shot
def s_crank():
    P=Parlor(h=12,m=9); p=ME9(hands=('relax','hold')); c=Cam(33); light('AREA',(.2,-.6,1.9),18,'#ffd09a',.4,(.8,1.1,1.0))
    def u(t,k): P.G.spin(t*8.2); P.G.play(.4); a=t*11; stand_crank(P,p,a,t,(.3,-.45),brow=.4,yawh=0) if 0 else stand_crank(P,p,a,t,(.3,-.45),brow=.4); p.face(smile=.2); up(c,mix((.95,-.45,1.30),(.86,.02,1.18),glide(k)),(.84,1.15,1.02),t,.005,.06-.08*k)
    return u
def hourclk(h):
    def f():
        P=Parlor(h=h-1,m=20,lampk=.8); c=Cam(46); light('AREA',(.7,.3,1.9),16,'#ffb060',.4,(1.38,1.95,2.12)); 
        def u(t,k): e=eo(t,0,.30); P.setc(h-1+e); z=glide(k); up(c,mix((1.15,.35,1.98),(1.30,.80,2.08),z),(1.38,1.95,2.12),t,.003,(.10 if h%2 else -.10)*(1-z)+shk(t,.28,.03,70))
        return u
    return f
SH['h1']=None
def _h(n,h): 
    f=hourclk(h); f.__name__='s_'+n; shot(f)
_h('h1',1); _h('h2',2); _h('h3',3)
@shot
def s_c1():
    P=Parlor(h=1,m=2,lampk=.85); p=ME9(hands=('relax','hold')); W=shadowman(-.02,2.52,.15,.98); glint(W,2.6); [l for l in()]; c=Cam(29)   # силуэт за окном
    def u(t,k): P.G.spin(t*8); P.G.play(.5); stand_crank(P,p,t*13,t,(.3,-.45),lid=.25); p.face(smile=-.2); W.live(t,(.3,0),.05,blink=False); up(c,mix((.05,-1.55,1.42),(.18,-1.30,1.40),k),(.55,1.3,1.30),t,.006,-.03)
    return u
@shot
def s_c2():
    P=Parlor(h=2,m=2,lampk=.7); p=ME9(hands=('relax','hold')); W=shadowman(-1.52,2.42,.45,1.0,False); glint(W,3); c=Cam(28)   # силуэт в конце коридора
    def u(t,k): P.G.spin(t*8); P.G.play(.5); stand_crank(P,p,t*10,t,(.3,-.5),lid=.45,roll=.10*math.sin(t*3)); p.face(smile=-.5,open=.25); W.live(t,(.3,0),.05,blink=False); up(c,mix((.55,-1.95,1.42),(.35,-1.75,1.44),k),(-.24,1.3,1.32),t,.006,.03)
    return u
@shot
def s_tired():
    P=Parlor(h=3,m=3,lampk=.65); p=ME9(hands=('relax','relax')); c=Cam(33); light('AREA',(-.2,-1.2,1.8),16,'#ffc890',.4,(.6,1,1.3)); SW=[sph(.011,(0,0,0),mat('#bfe4ff',rough=.05,alpha=.8,spec=1),None,(.8,.8,1.4),10) for _ in range(5)]
    def u(t,k):
        P.G.spin(t*8); P.G.play(.45); a=t*6; f=ss(t,.42,.62); stand_crank(P,p,a if t<.5 else 3.0,t,(.1,-.3),lid=.40+.1*f,yaw=-.35,pitch=.10*f,brow=.6); p.face(smile=-.9,open=.4+.2*math.sin(t*12)); 
        if f>0: sw=.35*math.exp(-(t-.45)*3)*math.sin((t-.45)*11); wh(p,1,mix(P.G.hp(3.0),V(p.root.location)+V((.30+sw*.5,.10,.66)),f)); p.solve()
        H=p.head.matrix_world
        for i,o in enumerate(SW): q=((t*1.3+i*.23)%1); o.location=H@V(((-.12,-.05,.04,.10,.13)[i],-.15-.02*q,.34-.25*q))
        up(c,mix((.55,-.55,1.36),(.72,-.25,1.30),glide(k)),(.66,1.05,1.24),t,.006,.05*math.sin(t*3))
    return u
@shot
def s_sit():
    P=Parlor(h=3,m=4,lampk=.7); p=ME9(hands=('relax','relax')); c=Cam(30)
    def u(t,k): e=ei(t,.0,.30); seated(P,p,t,(0,-.1),lid=.5,pitch=.15*e,lean=-.16*e,k=.4); b=.05*math.exp(-max(0,t-.30)*9)*math.sin(max(0,t-.30)*24); p.body.location.z+=.38*(1-e)-b; p.root.location.y-=.0; p.face(smile=.1,open=.3); p.solve(); up(c,mix((.35,-2.3,1.42),(.30,-1.85,1.22),glide(k)),(.30,.5,1.02),t,.006,.03+shk(t,.30,.02))
    return u
@shot
def s_doze():
    P=Parlor(h=3,m=5,lampk=.6); p=ME9(hands=('relax','relax')); c=Cam(44)
    def u(t,k): f=ss(t,.15,1.0); seated(P,p,t,(0,-.2),lid=.35+.65*f,blink=False,pitch=.05+.22*f,roll=.14*f,k=.3,lean=-.12); p.face(smile=.1,open=.15*f); shut(p,f>.42); P.dim(1-.45*f); up(c,mix((.18,-1.25,1.16),(.05,-.72,1.12),glide(k)),(-.02,.2,1.14-.03*f),t,.005,.10*f)
    return u
@shot
def s_needle():
    P=Parlor(h=3,m=8,lampk=.6); P.G.nohorn(); light('AREA',(.7,.2,1.6),22,'#ffc890',.3,(1.25,1.2,.9)); c=Cam(46); st={'a':0}
    def u(t,k): v=lambda x: 8*x if x<.35 else 8*.35+8*((x-.35)-(x-.35)**2/1.5)*(x<1.1)+(x>=1.1)*8*.375; P.G.spin(v(t)); P.G.play(.93+.07*ss(t,0,.3)); P.G.arm.rotation_euler.z+=.012*math.sin(t*22)*(t<.8); up(c,mix((.98,.55,1.22),(1.10,.80,1.06),glide(k)),(1.20,1.17,.92),t,.002,-.12+.10*k)
    return u
@shot
def s_quiet():
    P=Parlor(h=3,m=9,lampk=.5); P.dim(.55); p=ME9(hands=('relax','relax')); c=Cam(24)
    def u(t,k): o=ss(t,.50,.60); seated(P,p,t,(0,.0),lid=1-o,blink=False,pitch=.22*(1-o),roll=.12*(1-o),brow=o,k=.4,lean=-.12*(1-o)); shut(p,o<.15); p.face(smile=-.6*o,open=.12); P.G.play(1); up(c,mix((0,-2.35,1.75),(.05,-1.75,1.25),glide(k)),(.05,.6,1.22),t,.004,0)
    return u
# ================================================================ ОН В ДОМЕ
@shot
def s_crack():
    K=Kitchen(lampk=.3,ax=True); K.L[1].data.energy=110; c=Cam(32); r=random.Random(6); CH=[(IK(box((.05,.010,.014),(0,0,0),mat('#c8a878'),0),.002),r.uniform(-.7,.7),r.uniform(-.2,1.0),r.uniform(1,2.6),r.uniform(-9,9)) for _ in range(22)]; BL=IK(box((.030,.16,.05),(0,0,0),mat('#eef2f6',rough=.12,metal=.7,emit=.2,ecol='#cfe0ff'),.002),.003); R=light('AREA',(-.2,2.7,.6),0,'#8fb0ff',.4,(-.2,0,.2)); p=AXM(); glint(p,3.2); put(p,-.2,2.78,0); light('AREA',(-1.0,-.4,1.9),40,'#8fa8ff',.6,(-.1,1.8,.8)); light('AREA',(.9,.2,1.0),16,'#ff9a50',.4,(-.1,1.8,.6))
    def u(t,k):
        hit=[.12,.40,.70,.92]; n=sum(t>=h for h in hit); j=sum(shk(t,h,.020,70,12) for h in hit); e=ei(t,.92,1.18); K.pan.location=(-.195,j-1.0*e,.60-.42*e); K.pan.rotation_euler=(1.5*e,.3*e,.0); BL.location=(-.30+.09*min(n,3),1.78-.06*max(0,1-abs((t-hit[min(3,max(0,n-1))])/.12)),.45+.17*(n%3)); BL.location.y+=9*(t>1.0 or n==0)
        for o,vx,vz,vy,w in CH: T_=t-.92; o.location=(-.2+vx*T_,1.72-vy*T_,.62+vz*T_-3.5*T_*T_) if T_>0 and .62+vz*T_-3.5*T_*T_>.01 else (0,9,0) if T_<=0 else (o.location.x,o.location.y,.012); o.rotation_euler=(w*t,w*.7*t,0)
        R.data.energy=50*e; p.live(t,(0,0),.0,lean=.5,dz=-.62,pitch=-.45,blink=False); p.root.hide_render=False; z=glide(k); up(c,mix((.42,-1.35,1.25),(.10,-.55,.85),z),mix((-.05,1.8,.95),(-.18,1.8,.66),z),t,.006,.05+j)
    return u
def bootsman(p,ph,x,y,yaw,amp=.26): put(p,x,y,yaw); b=p.walk(ph,amp); return b
@shot
def s_step1():
    K=Kitchen(lampk=.25,ax=False,hole=True); K.L[1].data.energy=130; p=AXM(); a=axe(p.body,(0,0,0),(0,0,0),1.05); light('AREA',(-.9,-.2,1.5),30,'#8fa8ff',.6,(0,.9,.4)); c=Cam(26)   # топора у плиты уже нет
    def u(t,k): e=ei(t,.05,.30); put(p,-.10,.95-.10*t,.10); p.stand(-.02,.10,.05,mix(.35,-.32,ss(t,.0,.30)),0,.16*math.sin(pi*cl(t/.30))); p.live(t,(0,0),dz=0); p.R=V((.30,-.14,.62)); p.solve(); grip(a,p,1,(pi-.55,.10,pi*.5),.50); up(c,(mix(.55,.42,k),mix(-1.10,-.95,k),.16),(.0,.75,.40),t,.004,.05+shk(t,.30,.05,60))
    return u
@shot
def s_step2():
    P=Parlor(h=3,m=10,lampk=.3); P.dim(.35); P.cor_l.data.energy=60; p=AXM(); a=axe(p.body,(0,0,0),(0,0,0),1.05); c=Cam(30); light('AREA',(-1.5,2.3,1.6),14,'#8fb0ff',.3,(-1.5,3.4,0))
    def u(t,k): q=ss(t,.02,.32); put(p,-1.48,3.75-.40*q,0); p.stand(-.02,mix(.25,-.12,q),.02,mix(-.2,.18,q),.14*math.sin(pi*cl(t/.32)),0); p.live(t,(0,0),dz=0); p.R=V((.30,-.14,.62)); p.solve(); grip(a,p,1,(pi-.55,.10,pi*.5),.50); up(c,(mix(-1.62,-1.50,k),mix(2.05,2.2,k),mix(.20,.28,k)),(-1.46,3.6,.36),t,.004,-.06+shk(t,.32,.05,60))
    return u
@shot
def s_corr():
    P=Parlor(h=3,m=10,lampk=.4); P.dim(.45); P.cor_l.data.energy=130; P.cor_l.location=(-1.5,5.1,2.2); p=AXM(); glint(p,4); a=axe(p.body,(0,0,0),(0,0,0),1.05); me=ME9(hands=('open','open')); c=Cam(30); light('AREA',(-.9,1.2,1.9),12,'#ff9a50',.3,(-1.5,2.9,1.5))
    def u(t,k): ph=.1+t*1.5; b=bootsman(p,ph,-1.5,3.75-1.15*t,0,.20); p.R=V((.26,-.28,.98)); p.L=V((-.25,-.12,.76)); p.live(t,(0,0),.05,anger=.8,dz=b,blink=False); grip(a,p,1,(-.05,-.08,pi),.42); seated(P,me,t,(-.9,.05),lid=-.05,brow=1,yaw=-1.1,twist=-.3,blink=False); me.face(smile=-.9,open=.5); z=glide(k); up(c,mix((.35,-1.0,1.35),(-.60,.10,1.42),z),mix((-.7,2.0,1.2),(-1.42,2.6,1.45),z),t,.008,-.06*k)
    return u
@shot
def s_grab():
    P=Parlor(h=3,m=11,lampk=.6); P.dim(.7); p=ME9(hands=('open','hold')); c=Cam(26); light('AREA',(.3,-.8,1.8),18,'#ffb870',.4,(.8,1,1.0)); W=shadowman(-1.45,2.75,.45); glint(W,4)
    def u(t,k): e=ei(t,.0,.36); ph=t*3; put(p,mix(.10,.58,e),mix(.10,1.02,e),mix(2.0,.80,ss(t,.2,.45))); p.walk(ph,.26*(1-e)); p.live(t,(.4,-.3),0,lean=.42-.25*e,brow=1,blink=False,yaw=.2); p.face(smile=-1,open=.8); P.G.play(.9); h=P.G.crank(0); wh(p,1,mix(V(p.root.location)+V((.3,.1,1.2)),h,e)); wh(p,0,V(p.root.location)+V((-.35,-.2,1.25-.3*e))); p.solve(); W.live(t,(.4,0),.05,blink=False); up(c,mix((.75,-1.35,1.05),(.62,-.75,1.22),glide(k)),(.55,1.15,1.10),t,.02,.10-.12*e+shk(t,.36,.04))
    return u
@shot
def s_spin():
    P=Parlor(h=3,m=11,lampk=.6); P.dim(.8); p=ME9(hands=('open','hold')); c=Cam(40); light('AREA',(.4,-.2,1.6),22,'#ffb870',.4,(.9,1.2,.9)); bpy.context.scene.render.use_motion_blur=False
    def u(t,k): a=t*30; P.G.spin(3*t*t); P.G.play(.9); stand_crank(P,p,a,t,(.3,-.5)); up(c,mix((.98,.25,1.12),(.96,.48,1.02),k),(.95,1.22,.84),t,.02,.12*math.sin(t*20)*.4)
    return u
@shot
def s_sweat():
    P=Parlor(h=3,m=12,lampk=.6); P.dim(.75); p=ME9(hands=('open','hold')); SW=[sph(.012,(0,0,0),mat('#bfe4ff',rough=.05,alpha=.8,spec=1),None,(.8,.8,1.4),10) for _ in range(6)]; W=shadowman(-1.42,1.95,.85,1.0,False); a=axe(W.body,(0,0,0),(0,0,0),1.05); glint(W,4); c=Cam(38); light('AREA',(.4,-.7,1.6),20,'#ffb870',.35,(.62,1,1.4)); light('AREA',(-.7,.6,1.4),14,'#ff8a40',.4,(-1.4,1.9,1.5))
    def u(t,k):
        e=ss(t,.05,.60); P.G.spin(t*5); P.G.play(.9); stand_crank(P,p,t*30,t,(-.9*ss(t,.1,.25),.05),yaw=-.65,brow=1,blink=False,lid=-.05); p.face(smile=-1,open=.7+.2*math.sin(t*40)); W.R=V((.18,-.20,1.20+.42*e)); W.L=V((-.02,-.24,1.10+.42*e)); W.eh=[V((-1,.2,0)),V((1,.2,0))]; grip(a,W,1,(-.30,.12,pi*.5),.25); W.live(t,(.3,-.2),.05,anger=1,blink=False,k=.3); bpy.context.view_layer.update(); H=p.head.matrix_world.copy()
        for i,o in enumerate(SW): q=((t*2+i*.19)%1); o.location=H@V(((-.13,-.08,.02,.07,.12,.14)[i],-.15-.02*q,.36-.26*q))
        up(c,mix((1.27,-.38,1.44),(1.15,-.15,1.46),glide(k)),(-.10,1.43,1.50),t,.014,.05)
    return u
@shot
def s_jazz():
    P=Parlor(h=3,m=12,lampk=.8); c=Cam(24); r=random.Random(7); NT=[]; NM_=[emat(x,1.6) for x in('#ffd070','#ff7a4a','#fff2d0')]
    for i in range(11):
        g=empty(); m=NM_[i%3]; IK(sph(.045,(0,0,0),m,g,(1.25,.6,.9),14),.004); IK(cyl(.010,.22,(.045,0,.11),m,g,seg=8),.003); IK(prism([(.045,.22),(.12,.15),(.13,.09),(.10,.13),(.045,.15)],.012,m,g),.003); NT.append((g,r.uniform(-.75,.6),r.uniform(.05,.8),r.uniform(0,.3),r.uniform(-3,3)))
    L_=light('AREA',(.4,-.3,1.7),30,'#ffc060',.5,(1.2,1.1,1.1))
    def u(t,k):
        P.G.spin(t*9); P.G.play(.05); P.G.glow.data.energy=22*math.exp(-t*2.4)+5; b=1+.07*math.exp(-((t*3.2)%1)*5); P.G.g.scale=(b,2-b if 0 else b,1/b+.0); 
        for g,vx,vz,d,w in NT: q=max(0,t-d); g.location=(1.10+vx*q*1.8,.92-1.7*q,1.18+vz*q); g.scale=(min(1,q*9)+.001,)*3; g.rotation_euler=(0,.5*math.sin(w+t*6),0)
        up(c,mix((1.02,-.62,1.12),(1.00,-.30,1.16),eo(k)),(1.16,1.0,1.14),t,.012,.10*math.sin(t*20)*math.exp(-t*3))
    return u
@shot
def s_halt():
    P=Parlor(h=3,m=13,lampk=.7); P.cor_l.data.energy=60; p=AXM(); a=axe(None,(-.98,1.62,.02),(-.1,.02,pi*.5),1.1); light('AREA',(-.6,.2,1.2),12,'#ffb060',.4,(-1.4,1.8,.3)); c=Cam(30)
    def u(t,k): q=ss(t,0,.20); put(p,-1.48,2.02-.02*q,.12); p.stand(0,-.02,.02,mix(.10,-.30,q),0,.12*math.sin(pi*cl(t/.20))+.055*(t>.22)); p.live(t,(0,0),dz=0); up(c,mix((-1.05,.35,.30),(-1.16,.62,.22),glide(k)),(-1.40,1.8,.24),t,.004,.05+shk(t,.20,.03))
    return u
@shot
def s_hush():
    P=Parlor(h=3,m=13,lampk=.7); P.cor_l.data.energy=90; p=AXM(); glint(p,4); a=axe(p.body,(0,0,0),(0,0,0),1.05); me=ME9(hands=('open','hold')); c=Cam(30)
    def u(t,k): e=ss(t,.05,.70); put(p,-1.52-.28*e,2.12+.95*e,.65); p.walk(.1+t*1.6,.16); p.R=V((.26,-.28,.98)); p.live(t,(0,0),.1,anger=.4,dz=0,blink=False); grip(a,p,1,(-.05,-.08,pi),.42); P.cor_l.data.energy=90*(1-.85*e); stand_crank(P,me,1.0+t*3,t,(-.9,0),yaw=-1.0,brow=1,blink=False); me.face(smile=-.6,open=.2); up(c,mix((1.30,-.75,1.48),(1.15,-.45,1.48),glide(k)),(-.25,1.45,1.42),t,.005,.0)
    return u
@shot
def s_fall():
    P=Parlor(h=3,m=14,lampk=.8); p=ME9(hands=('relax','relax')); c=Cam(28)
    def u(t,k): e=ei(t,.02,.34); seated(P,p,t,(0,.3),lid=.2,pitch=-.22*e,lean=-.22*e,k=.4,blink=t>.5); b=.06*math.exp(-max(0,t-.34)*8)*math.sin(max(0,t-.34)*22); p.body.location.z+=.40*(1-e)-b; p.L=V((-.46,-.10,.86)); p.R=V((.46,-.10,.86)); p.face(smile=.3,open=.5+.2*math.sin(t*9)); p.solve(); P.G.spin(t*8); P.G.play(.1); up(c,mix((-.30,-2.05,1.62),(-.10,-1.60,1.30),glide(k)),(.25,.55,1.02),t,.006,-.05+shk(t,.34,.03))
    return u
@shot
def s_asleep():
    P=Parlor(h=3,m=16,lampk=.55); P.dim(.55); p=ME9(hands=('relax','relax')); ax=axe(None,(.93,1.80,.0),(-.13,.0,pi*.5+.25),1.12); c=Cam(28); Z=light('AREA',(-.4,-1.4,1.8),7,'#ffb870',.4,(0,.3,1.1))   # топор уже стоит у стены рядом с граммофоном
    def u(t,k): br=math.sin(t*3); seated(P,p,t,(0,-.2),lid=1,blink=False,pitch=.24+.03*br,roll=.20,lean=-.14,k=.25); p.face(smile=.1,open=.22+.12*br); shut(p,1); P.G.spin(t*8); P.G.play(.25); up(c,mix((-.10,-1.55,1.22),(.25,-1.85,1.34),glide(k)),mix((.10,.4,1.10),(.52,.8,1.06),k),t,.005,.02)
    return u
# ================================================================ УТРО
@shot
def s_morn():
    P=Parlor(night=False,h=7,m=0); p=ME9(hands=('fist','fist')); ax=axe(None,(.93,1.80,.0),(-.13,.0,pi*.5+.25),1.12); c=Cam(28)
    def u(t,k): o=ss(t,.12,.24); e=back(t,.45,.78,1.2); seated(P,p,t,(0,.1),lid=(1-o)+.05,blink=t>.9,brow=o,pitch=.20*(1-o)-.12*e,lean=-.10-.10*e,k=.5); p.L=mix(V((-.36,-.27,.80)),V((-.44,-.02,1.62)),e); p.R=mix(V((.36,-.27,.80)),V((.44,-.02,1.62)),e); p.eh=[V((-1,-.2,.2)),V((1,-.2,.2))] if e>.3 else p.eh; shut(p,o<.15); p.face(smile=.9*o,open=.55*ss(t,.4,.6)*(1-.4*k)); p.solve(); P.G.spin(t*8); P.G.play(.3); up(c,mix((.05,-1.35,1.16),(.05,-1.95,1.32),glide(k)),(.12,.4,1.16),t,.006,.02)
    return u
@shot
def s_news():
    P=Parlor(night=False,h=7,m=1); p=ME9(hands=('hold','hold')); n=sheet('np2',.56,.74,(0,0,0)); g=empty(); n.parent=g; n.location=(0,0,0); c=Cam(34)
    def u(t,k): seated(P,p,t,(.4*math.sin(t*4),-.15),lid=.05,brow=.7,k=.5,lean=.02); d=ss(t,1.1,1.4); p.face(smile=.9); p.L=V((-.27,-.44,.98-.05*d)); p.R=V((.27,-.44,.98-.05*d)); p.solve(); g.location=p.root.location+V((0,-.47,.905-.05*d)); g.rotation_euler=(-.10,0,0); P.G.spin(t*8); P.G.play(.3); z=glide(k); up(c,mix((.05,-1.15,1.10),(.02,-1.70,1.18),z),mix((0,-.15,.98),(.05,.1,1.10),z),t,.004,.03)
    return u
@shot
def s_wanted():
    sky_grad('#ffd9a8','#7fb4e0',.9,0,.4); light('SUN',(0,0,20),2.4,'#ffdca8',.04,(5,7,-4)); fast(1,1,3); ground(40,90,wet=False); street(-4,6,2.9,2,palms=False,lp=0); W=mat(tex='wood_dark',rough=.8,tint='#c89a6c',bump=.3); [IK(box((.34,.05,2.4),(-1.9+.36*i,.9,1.1),W,.01),.006) for i in range(5)]; sheet('poster',.62,.86,(-1.18,.865,1.50),(0,.04,0)); F=folk(True); r=[(.2,2.6,.9),(1.2,3.4,-.7),(-.3,4.8,.5),(1.7,2.2,-.9),(.7,5.8,.2),(1.0,1.5,-.4)]; light('AREA',(-.6,-2.4,2.6),120,'#ffe6c0',.8,(-.8,.8,1.4)); X=AXM(); glint(X,1.4); c=Cam(30)
    def u(t,k):
        for i,(p,(x,y,v)) in enumerate(zip(F,r)): put(p,x+v*.9*t,y,pi/2 if v>0 else -pi/2); b=p.walk(t*1.3+i*.3,.18); p.live(t,(0,0),dz=b); p.face(smile=.6)
        put(X,-1.55+1.05*t,.42,pi/2-.55*ss(t,.75,1.1)); b=X.walk(t*1.5,.2); X.live(t,(-.6,0),.05,yaw=-.65*ss(t,.6,.95),dz=b,blink=False); z=glide(k); up(c,mix((-1.10,-.95,1.52),(-.45,-2.35,1.50),z),mix((-1.14,.9,1.50),(-.30,.9,1.45),z),t,.006,-.03*z)
    return u
@shot
def s_still():
    P=Parlor(night=False,h=7,m=1); p=ME9(hands=('relax','relax')); ax=axe(None,(.93,1.80,.0),(-.13,.0,pi*.5+.25),1.12); c=Cam(30)
    def u(t,k): seated(P,p,t,(0,0),lid=.45,roll=.09*math.sin(t*6.6),k=.4,lean=-.12); p.face(smile=.8); p.R=V((.40,-.27,.80+.03*max(0,math.sin(t*13)))); p.solve(); P.G.spin(t*8); P.G.play(.45); P.G.crank(1.2); z=glide(k); up(c,mix((1.55,-.55,1.40),(.95,-1.25,1.28),z),mix((1.25,1.2,1.10),(.72,.8,1.08),z),t,.005,.05-.06*z)
    return u
@shot
def s_stopf():
    P=Parlor(night=False,h=7,m=1); p=ME9(hands=('relax','relax')); c=Cam(40)
    def u(t,k): o=ss(t,.04,.16); seated(P,p,t,(0,0),lid=.40*(1-o)-.05*o,blink=False,brow=o,k=.2,lean=-.12*(1-o)); p.face(smile=.8-1.5*o,open=.12*o); P.G.spin(t*8); P.G.play(.45); P.dim(1-.30*o); z=eo(t,.02,.45); up(c,mix((.10,-1.70,1.24),(.0,-.95,1.20),z),(-.02,.2,1.20),t,.003,-.06*z)
    return u
@shot
def s_label():
    P=Parlor(night=False,h=7,m=1); P.G.nohorn(); light('AREA',(.7,.2,1.9),24,'#ffe0b0',.4,(1.25,1.2,.9)); c=Cam(50)
    def u(t,k): P.G.spin(t*5.4+2.4); P.G.play(.5); P.G.arm.location.z=.262; z=glide(k); up(c,mix((1.10,.72,1.50),(1.20,.98,1.28),z),(1.245,1.21,.915),t,.002,.0)
    return u
@shot
def s_clk3():
    P=Parlor(h=3,m=0,lampk=.7); p=ME9(hands=('relax','hold')); c=Cam(30)
    def u(t,k): P.G.spin(t*8); P.G.play(.05); P.setc(3); stand_crank(P,p,t*12,t,(.3,-.45),lid=.3); p.face(smile=-.5); z=glide(k); up(c,mix((1.05,-1.15,1.72),(1.15,-.55,1.85),z),mix((1.0,1.6,1.45),(1.22,1.8,1.85),z),t,.005,.04)
    return u
@shot
def s_clk7():
    P=Parlor(night=False,h=7,m=0); c=Cam(44); light('AREA',(.7,.3,1.9),10,'#ffe0b0',.4,(1.38,1.95,2.12)); R=light('AREA',(1.2,.2,1.6),0,'#ff2a18',.4,(1.38,1.95,2.12))
    def u(t,k): P.setc(3+4*eo(t,.0,.60)); R.data.energy=26*ss(t,.55,.65); z=glide(k); up(c,mix((1.0,.10,1.92),(1.32,.85,2.10),z),(1.38,1.95,2.12),t,.003,-.10*(1-z)+shk(t,.60,.04,70))
    return u
def endroom(): P=Parlor(night=False,h=7,m=2); ax=axe(None,(.93,1.80,.0),(-.13,.0,pi*.5+.25),1.12); return P,ax
@shot
def s_who():
    P,ax=endroom(); p=ME9(hands=('relax','relax')); c=Cam(30)
    def u(t,k): seated(P,p,t,(.95*ss(t,.35,.75),.02),lid=-.05,blink=False,brow=1,k=.2); p.face(smile=-.9,open=.10); P.G.spin(t*8); P.G.play(.5); d=1-.62*ss(t,.2,1.8); P.dim(d); P.cor_l.data.energy=40*d; sky('#ffe6c0',.8*d); up(c,mix((.05,-1.55,1.24),(.12,-1.18,1.22),glide(k)),(.05,.3,1.18),t,.003,.0)
    return u
@shot
def s_last():
    P,ax=endroom(); [setattr(o,'hide_render',True) for o in grp(ax)]; p=ME9(hands=('relax','relax')); W=AXM(hands=('hold','hold')); WE=whites(W); aw=axe(None,(.60,1.02,.0),(.0,-.22,pi*.5+.2),1.12); c=Cam(30); gm=emat('#fff3d6',.02).copy()
    for o in WE: setm(o,gm)
    KL=light('AREA',(.9,.3,1.9),0,'#ff9a50',.3,(.85,1.5,1.4)); HL=light('SPOT',(.55,.35,1.7),0,'#ffd09a',.06,(.92,1.25,.80),30,.5)
    def u(t,k):
        a=.6+t*4.2; h=P.G.crank(a); P.G.spin(t*8); P.G.play(.5); d=.38-.20*ss(t,.0,1.2); P.dim(d); P.cor_l.data.energy=8; sky('#8fa0d0',.22); 
        seated(P,p,t,(1.0,.0),lid=-.05,blink=False,brow=1,yaw=.25*ss(t,.2,.9)+.75*ss(t,1.5,2.4),k=.15); p.face(smile=-1,open=.12+.35*ss(t,2.2,2.6))
        e=ss(t,1.75,2.15); put(W,.86,1.63,-.10); W.stand(-.04,.02,.04,-.02,0,.05*max(0,math.sin(t*2*pi*1.55))); W.live(t,(-.5*e,-.25*e),.10,anger=.6,blink=False,lean=.16,roll=.10*math.sin(t*pi*1.55),pitch=.26*(1-e)-.02,k=.2); wh(W,0,h); W.R=V((.30,-.08,.80)); W.solve(); gm.node_tree.nodes['EM'].inputs[1].default_value=.02+5*e; KL.data.energy=7*ss(t,.9,1.9); HL.data.energy=130*ss(t,.10,.6)
        z=ss(t,.2,3.0); up(c,mix((.12,-1.18,1.22),(.80,-.95,1.36),z),mix((.05,.3,1.18),(.68,1.2,1.18),z),t,.003,.0)
    return u
