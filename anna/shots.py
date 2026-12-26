from ik import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def nolight(l,root):   # свет l не падает на root и его детей
    co=bpy.data.collections.new('nl'); l.light_linking.receiver_collection=co
    for o in grp(root):
        if o.type!='EMPTY': co.objects.link(o)
    for q in co.collection_objects: q.light_linking.link_state='EXCLUDE'
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
def shk(t,t0,a=.02,d=9): q=t-t0; return a*math.exp(-q*d)*math.sin(q*88) if q>0 else 0
@shot
def s_tcast():
    sky('#3a3a44',.8); floor(20,20,mat(tex='concrete',rough=.9),(0,0,0),.5); P=[GV(),GV(False),GV(frost=True,snow=1),ANN(),KNZ(),BUZ(),SOL(0),OFF(),CRT(0),CRT(1),LDY(),MZ(0)]
    for i,p in enumerate(P): p.root.location=((i%6-2.5)*1.02,1.9*(i//6==0),.85*(i//6==0)); p.live(1,(0,0),.12); p.solve()
    musket(None,(-2.95,1.7,.85)); light('AREA',(-2,-4,4),300,'#ffffff',1,(0,0,1)); light('AREA',(3,-3,3),120,'#ffd0a0',1,(0,0,1)); c=Cam(34)
    def u(t,k): c.look((0,-6.2,1.9),(0,0,1.55),0)
    return u
@shot
def s_theads():
    sky('#3a3a44',.8); P=[GV(),GV(frost=True,snow=1),ANN(),BUZ()]; lashes(P[1])
    for i,p in enumerate(P): p.root.location=((i-1.5)*.60,0,0); p.live(1,(0,0),.12 if i!=1 else .8); p.solve()
    light('AREA',(-2,-4,3),160,'#ffffff',1,(0,0,1.4)); light('AREA',(3,-3,3),60,'#ffd0a0',1,(0,0,1)); c=Cam(50)
    def u(t,k): c.look((0,-3.9,1.45),(0,0,1.42),0)
    return u
@shot
def s_thouse():
    frostair(); moonl(1.6); snowground(120,140,(0,30,0)); g=icehouse(); e=Eleph(icemat('ice_s',.5,.9),(-7.6,-1.5,0),.5,1,tusk=icemat('ice_f',.6,1.0)); e.trunk(1); petersburg(30); light('AREA',(-6,-12,6),900,'#7fb0ff',3,(0,0,2)); c=Cam(30)
    def u(t,k): c.look((-3,-21,3.2),(-.8,0,3.6),0)
    return u
@shot
def s_troom():
    sky('#0a1a30',.5); iceroom(); icebed((0,2.9,0)); f=blueflame((-1.4,3.9,.2),1); light('AREA',(1.2,-.6,2.6),90,'#9fd0ff',1.2,(0,3,.6)); g,fl,l=candle(None,(1.6,1.8,.9)); c=Cam(40)
    def u(t,k): f(t); flick(fl,l,t,16); c.look((0,-1.9,1.9),(0,3,.9),0)
    return u
@shot
def s_thallx():
    sky('#0a1020',.4); thall(); throne((0,13.5,0)); [light('AREA',(-6,-2.2+i*3.2,5),260,'#8fb4ff',1.0,(1,-1.0+i*3.2,0)) for i in range(6)]; p=ANN(); p.root.location=(0,1,0); p.live(1,(0,0),.1); c=Cam(38)
    def u(t,k): c.look((0,-5,1.9),(0,6,2.0),0)
    return u
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','TIw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','AN','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); tm=TIM('king'); tm.look(0,0,.2); tm.solve(); C['TIw']=group(tm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('AN')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='AN': win=ANN(hands=('hold','hold')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.86,)*3; mc=musket(None,bay=False)
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.02); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.8,-1.7,2.2),0,'#fff0d8',.5,(0,0,1.6))
    T1=3.45; x0=-1.6*SPc; x1=-(WINi*SPc)
    def pos(t): u=cl(t/T1); return x0+(x1-x0)*(1-(1-u)**2.6)
    for f in range(-2,420): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33); fk=[(3.52,.12),(3.60,.7),(3.68,.08),(3.76,.45),(3.82,.0),(4.14,.0),(4.17,1.5),(4.30,1.0)]
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; w=1
        if t>=3.52:
            for i,(a,b) in enumerate(fk):
                if t>=a: w=b if i<5 or i>=len(fk)-1 else mix(b,fk[i+1][1],cl((t-a)/(fk[i+1][0]-a)))
        for l,e in zip(LT,E): l.data.energy=e*w
        RL.data.energy=(1-min(1,w))*70 if t<4.17 else 0; KL.data.energy=62*ss(t,4.2,4.7); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        # приподнимает ружьё и бьёт прикладом об пол на слове «императрица»
        y=ss(t,4.45,5.1); z=ss(t,6.30,6.72)*(1-ei(t,6.80,6.94)); h_=.15*z; e_=math.exp(-max(0,t-6.94)*10)*(t>=6.94); d_=V((.115,-.05,1)).normalized(); butt=V((.30,-.34,.16+h_)); mc.parent=win.body; mc.location=butt; mc.rotation_mode='QUATERNION'; mc.rotation_quaternion=V((0,0,1)).rotation_difference(d_); mc.scale=(.92,)*3
        win.R=butt+d_*(.84)+V((.0,-.01,-.01)); win.L=V((-.27,-.20,.90)); win.eh=[V((-.9,.2,-.6)),V((.9,.3,-.5))]
        win.live(t,(-.02,.02),.34-.14*ss(t,4.6,5.0)+.10*ss(t,6.94,7.02),yaw=.05,pitch=.04*(1-y)-.03+.05*e_,roll=.05*ss(t,6.94,7.4),k=.35,anger=.45*ss(t,6.2,6.9),blink=t>4.4 and t<6.2,dz=-.018*e_); win.face(smile=-.7+.75*ss(t,7.05,7.6))
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,7.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.95,1.62),z),(-.05,-2.12,1.72),y); tg=mix(mix((0,0,1.52),(0,0,1.60),z),(.0,0,1.60),y); sh_=.016*math.exp(-max(0,t-6.94)*8)*math.sin((t-6.94)*70)*(t>6.94); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1))
    return u

# ================================================================ ХУК
def night0(k=.9,moonp=(9,70,30),mr=3.2): frostair(k); moonl(1.25,(7,7,-6)); moon(moonp,mr)
def fast(d=1,g=1,mx_=3): c=bpy.context.scene.cycles; c.diffuse_bounces=d; c.glossy_bounces=g; c.max_bounces=mx_
@shot
def s_ice1():
    night0(.95,(10,64,27),4.2); fast(); snowground(140,140,(0,40,0),.12); icehouse(); e=Eleph(icemat('ice_s',.42,.9),(-7.9,-1.6,0),.55,1.05,tusk=icemat('ice_f',.6,1.0)); e.trunk(1); petersburg(34,8,1.4,True,2); light('AREA',(-9,-13,7),1300,'#5f9cff',3,(0,0,2)); W_=light('AREA',(0,-5.2,1.0),70,'#ffb050',2.5,(0,0,2.5)); P=[SOL(i,line=.007) for i in range(2)]; [setattr(p.root,'location',(x,-4.3,0)) for p,x in zip(P,(-.75,.75))]; [(m_:=musket(None,(x+.30,-4.42,0)),setattr(p,'R',V((.30,-.13,1.02)))) for p,x in zip(P,(-.75,.75))]; c=Cam(46)
    def u(t,k):
        [p.live(t,(0,0),.1) for p in P]; e.trunk(1,.3*math.sin(t*2)); q=ss(k)*.35+.65*glide(k); c.look((-5.6+4.2*q,-13.6+3.6*q,.42+1.1*q),(-.5+.4*q,0,3.5+.1*q),-.07+.07*q)
    return u
@shot
def s_icebed0():
    sky('#0a1a34',.5); fast(); iceroom(); icebed((.35,3.05,0)); IK(cyl(.34,.05,(-.62,.72,.80),icemat('ice_f',.5,1.0),seg=32,bev=.015),.008); IK(loft(srings([(0,.20,.20),(.05,.18,.18),(.20,.06,.06),(.55,.05,.05),(.70,.12,.12),(.78,.20,.20)],3),icemat('ice_s',.4,.9),None,(-.62,.72,0),seg=18),.008); g,fl,L_=candle(None,(-.62,.66,.99),.22,15); KA=light('AREA',(1.6,-.6,2.7),24,'#5fa4ff',1.0,(0,2.6,.6)); ML=light('AREA',(0,1.0,2.7),14,'#9fd0ff',1.5,(.3,3,.5)); SM=Puff(lambda:(-.62,.66,1.27),1.4,0,.16,(.03,0,.34),.40); fr=plane(1.5,2.6,(0,0,-9),frostmat('fr0',0)); c=Cam(36); bpy.context.scene.view_settings.exposure=.45
    def u(t,k):
        off=1.62; on=1-ss(t,1.05,off); flick(fl,L_,t,15,on if on>.03 else 0); L_.data.energy=15*on*(.9+.12*math.sin(t*14)); SM.u((t-off)*.9 if t>off else 0); SM.o.hide_render=t<off+.03
        q=glide(k); ps=V((-1.05+.50*q,-1.55+.85*q,1.42-.05*q)); tg=V((-.30+.12*q,1.6,1.06)); c.look(ps,tg,.04-.04*q); d=(tg-ps).normalized(); fr.location=ps+d*1.2; fr.rotation_euler=(math.asin(-d.z)*-1,0,math.atan2(d.y,d.x)-pi/2); fr.scale=(.62,1,.60); setfrost(fr,.10+.34*ss(t,.7,2.4)); ML.data.energy=14*(.35+.65*on); KA.data.energy=24*(.45+.55*on)
    return u
# ================================================================ ПЕТЕРБУРГ, ТЫ
def dayw(k=1.0,sun=(6,8,-3.2),warm=True): sky_grad('#f3c6a2' if warm else '#cfe0f0','#6f93c8',.85*k,.0,.45); light('SUN',(0,0,20),2.5*k,'#ffd2a0' if warm else '#fff0dc',.03,sun); light('SUN',(0,0,20),.45*k,'#8fb0ff',.4,(-4,5,-4))
def chsmoke(P,c=.10): Q=[Puff(lambda p=p,i=i:p,4.5,i*1.3,1.6*s,(1.6,0,4.2),.42) for i,(p,s) in enumerate(P)]; smoke(Q,c); return Q
@shot
def s_pete():
    dayw(1,(8,6,-2.6)); fast(); snowground(200,200,(0,60,0),.16); petersburg(30,8,.5,True,-3,9.8); G=icegates(front=False); ginst(G,(11.5,14,0),(0,0,-.35),.72); SM=chsmoke([((-16,31,9),1.2),((-7.6,31,9),1),((13,31,9),1.1),((22,31,9),1)],.30); H=Horse((0,0,0),0,'#4a2c1c','#120c0a',1.0,.012); sl=empty(); IK(loft(srings([(0,.55,.95,3),(.30,.62,1.05,3),(.42,.64,1.08,3),(.43,.5,.9,3)],2),mat('#8a2a24',rough=.7),sl,(0,0,.28),seg=24),.012); [IK(tube([(s*.42,-1.55,.62),(s*.42,-1.45,.20),(s*.42,-1.0,.05),(s*.42,1.0,.05)],.035,mat('#2a1a14'),sl,smooth=True),.008) for s in(-1,1)]; dr=MZ(0,line=.008); dr.root.parent=sl; dr.root.location=(0,-.1,.22); bk=CRT(0,line=.008); bk.root.parent=sl; bk.root.location=(0,.55,.20); furhat(bk); furcollar(bk,'curlb',.12,.05); PF=[dcloud(4,.8,i,'#eef6ff',.55,.7) for i in range(3)]; B_=[gull(s,'#15131a') for s in(1,.9,.8)]; c=Cam(37)
    def u(t,k):
        [q.u(t+3) for q in SM]; x=-6.8+4.0*t; y=-4.6; H.root.location=(x+2.6,y,0); H.root.rotation_euler=(0,0,pi/2); H.walk(t*2.3,.34,t); sl.location=(x,y,.02*abs(math.sin(t*14))); sl.rotation_euler=(0,0,pi/2); [(p.live(t,(0,0),.15,k=.6),sit_(p)) for p in(dr,bk)]; dr.L=V((-.12,-.42,1.0)); dr.R=V((.12,-.42,1.0)); [f(((t+.23*i)%.7)+.01,(x-.6-4.3*((t+.23*i)%.7),y-.3,.12)) for i,f in enumerate(PF)]
        for i,(g_,f) in enumerate(((b[0],b[1]) for b in B_)): f(t,2.2+.3*i,i*1.7); g_.location=(-6+2.6*t+2.2*i,18+3*i,9.5+.8*i+.3*math.sin(t*2+i)); g_.rotation_euler=(.1,.2,-1.4)
        q=ss(k)*.4+.6*glide(k); c.look((-4.2+3.2*q,-14.0+1.6*q,1.05+1.5*q),(-1.4+2.0*q,24,7.4-.8*q),-.05+.05*q)
    return u
def sit_(p,h=.42): p.body.location.z=-.30; [hide(x,True) for A in p.legs for x in A]; p.sitz=-.30
def guard(p,m,t,x,y,yaw=0,h=None):   # ружьё у правой ноги, рука на стволе
    s=p.root.scale.x; p.root.location=(x,y,0); p.root.rotation_euler=(0,0,yaw); R_=Matrix.Rotation(yaw,3,'Z'); m.location=V((x,y,0))+R_@V((.325*s,-.17*s,0)); m.rotation_euler=(-.03,.02,yaw); p.R=V((.315,-.155,1.02)); p.eh=[V((-.5,.6,-.4)),V((.9,.4,-.4))]
@shot
def s_you():
    dayw(1,(7,6,-3)); fast(); snowground(120,140,(0,40,0),.10); G=icegates(front=True); ginst(G,(-5.2,10,0),(0,0,.12)); petersburg(38,8,.5,False,2); budka((.55,.55,0),-.12); drift(.8,(1.5,.3,0),(1.3,1,.30),2); drift(.7,(-.5,.9,0),(1.3,1,.25),4); p=GV(True); m=musket(); BR=Breath(p,1.45,.36); light('AREA',(-1.6,-2.8,2.4),46,'#ffe2c0',.9,(0,0,1.4)); c=Cam(37)
    def u(t,k):
        guard(p,m,t,.0,-.55); a=ss(t,1.05,1.25)-ss(t,1.75,1.95); p.live(t,(.55*math.sin(t*2.4),-.02),.04,yaw=.16*math.sin(t*2.4-.4),brow=.35+.4*a,k=.6,dz=.006*math.sin(t*23)); p.face(smile=.25); q=ss(k)*.45+.55*glide(k); c.look((-1.85+1.75*q,-4.15+1.05*q,1.00+.42*q),(.02-.02*q,-.35,1.34+.10*q),-.05+.05*q); BR.u(t)
    return u
def crow(c='#1c1a22'):   # птица: тушка, голова, крылья, перья
    g=empty(); M=mat(c,rough=.8); IK(sph(.15,(0,0,0),M,g,(.85,1.35,.85),16),.008); IK(sph(.095,(0,-.21,.06),M,g,seg=14),.007); IK(loft([(0,.034,.030),(.10,.004,.004)],mat('#d99a34',rough=.6),g,(0,-.29,.055),(pi/2+.1,0,0),seg=10),.005)
    for s in(-1,1): sph(.026,(s*.055,-.275,.085),mat('#f3eee2',emit=.05,ecol='#f3eee2'),g,seg=10); [tube([(s*.055-.014*q,-.303,.085+.014),(s*.055+.014*q,-.303,.085-.014)],.0035,mat('#0a0808'),g,res=1) for q in(-1,1)]
    W=[empty((s*.10,0,.04),g) for s in(-1,1)]; [IK(prism([(0,-.10),(s*.22,-.13),(s*.42,-.02),(s*.36,.10),(s*.20,.12),(0,.13)],.03,M,w,(0,0,0),(-pi/2,0,0),bevel=.008),.007) for w,s in zip(W,(-1,1))]; IK(prism([(-.05,0),(.05,0),(.09,.20),(-.09,.20)],.025,M,g,(0,.16,.0),(-pi/2,0,0)),.006); [IK(tube([(s*.04,.02,-.12),(s*.05,.06,-.21)],.008,mat('#d99a34'),g),.003) for s in(-1,1)]; return g,W
@shot
def s_bird():
    dayw(1,(7,6,-3)); fast(); snowground(60,60,(0,20,0),.05); budka((.75,1.5,0),-.12); G=icegates(front=False); ginst(G,(-6.5,13,0),(0,0,.12)); p=GV(True,loc=(.12,.75,0)); m=musket(); g,W=crow(); g.scale=(.98,)*3; P1=dustcloud(9,(-.20,-.55,.06),.62,5,'#f4faff',.75); R=random.Random(4); FT=[IK(prism([(-.012,0),(.012,0),(.016,.05),(0,.09),(-.016,.05)],.003,mat('#1c1a22'),None,(0,0,-9)),.002) for _ in range(9)]; fd=[(R.uniform(-.6,.6),R.uniform(.1,.9),R.uniform(1.2,2.8),R.random()*6) for _ in FT]; hole=drift(.33,(-.20,-.55,-.02),(1.15,1,.22),7); hole.hide_render=False; light('AREA',(-1.8,-2.4,1.6),36,'#ffe2c0',.8,(0,0,.7)); BR=Breath(p,1.45,.36); c=Cam(44); TL=1.16
    def u(t,k):
        z=max(.10,6.4-6.3*(t/TL)**1.5); a=t*9; f=t>=TL; b=.05*math.sin(min(1,(t-TL)/.16)*pi)*(f and t<TL+.16); g.location=(-.20,-.55+.05*(1-min(1,t/TL)),z+.05+b); g.rotation_euler=(-.9*0+(a if not f else TL*9*0+pi+.25),.3*math.sin(a),.5) if not f else (.30,pi+.22,.30); [setattr(w,'rotation_euler',(0,s*(.5+.5*math.sin(t*31+i)) if not f else s*-.5,0)) for i,(w,s) in enumerate(zip(W,(-1,1)))]
        P1(t-TL); hole.scale=(1.15+.1*ss(t,TL,TL+.1),1,.22-.05*ss(t,TL,TL+.1)); guard(p,m,t,.12,.75); up=1-ss(t,TL-.25,TL+.02); p.live(t,(-.12,.55*up-.6*(1-up)),.0,yaw=-.08,pitch=-.30*up+.24*(1-up),brow=.5+.7*(1-up),k=.4,blink=False); p.face(smile=-.4,open=.35*ss(t,TL,TL+.12),w=.8); BR.u(t)
        for o,(x,y,v,q) in zip(FT,fd): tt=t-.10-.05*q; o.location=(-.16+x*.7+.12*math.sin(t*4+q),-.42+y*.6,max(.05,4.2-1.6*v*tt*.8)) if tt>0 else (0,0,-9); o.rotation_euler=(t*3+q,q,t*2)
        e=.030*math.exp(-max(0,t-TL)*10)*math.sin((t-TL)*70)*f; q=glide(k); c.look((-.70+.34*q,-2.95+.25*q,.42+.18*q+e),(.00,.2,mix(1.62,.80,ss(t,.55,1.25))+e),-.08+.06*q)
    return u
def shotflash(par,loc,yaw=0):   # вспышка выстрела + дым
    m=emat('#ffd070',14).copy(); g=empty(loc,par); r=random.Random(3); o=prism([((.34 if i%2==0 else .12)*r.uniform(.8,1.2)*math.cos(i*pi/7),(.34 if i%2==0 else .12)*r.uniform(.8,1.2)*math.sin(i*pi/7)) for i in range(14)],.01,m,g); s=sph(.10,(0,0,0),emat('#fff4d0',20),g,seg=12); return g
@shot
def s_gun():
    dayw(1,(6,7,-3)); fast(); palwall(); box((9,.2,7),(0,3.2,3),mat(tex='damr',rough=.95,emit=.12,ecol='#a03a2a'),0,uv=.4); [drape(s*.72,1.10,.52,2.4,.16,'#8a2230',-s) for s in(-1,1)]; p=ANN(hands=('hold','hold'),loc=(.05,.52,1.12)); m=musket(None,bay=False); light('AREA',(-.6,1.8,3.4),60,'#ffb060',.8,(0,.6,2.4)); light('AREA',(-2.4,-3.0,2.4),110,'#ffe2c4',1.0,(0,.2,2.4)); F_=shotflash(None,(0,0,-9)); FL=light('POINT',(0,-1.2,2.4),0,'#ffc060',.2); SM=dcloud(9,.85,8,'#e8e4e0',.75); c=Cam(36); TS=.80
    def u(t,k):
        r=math.exp(-max(0,t-TS)*8)*(t>=TS); aimv=V((-.66,-.80,.30)).normalized(); but=V((.17,.30+.0*r,2.40))-V((-.66,-.8,.3))*.09*r; m.rotation_mode='QUATERNION'; m.rotation_quaternion=V((0,0,1)).rotation_difference(aimv); m.location=but; m.scale=(.95,)*3; z=ss(t,1.25,1.7)
        p.live(t,(-.22*(1-z)+.10*z,.25*(1-z)),.30*(1-z)+.25*z,yaw=-.42*(1-.4*z),pitch=-.08,roll=.12*(1-z),k=.3,twist=-.30,blink=t>1.1,anger=.3*(1-z),lean=.02-.10*r); p.eyes[0][2].rotation_euler=(-.55+1.35*(.95 if t<TS+.1 else .25),0,0); p.face(smile=-.5+.9*z); wh(p,1,but+aimv*.40+V((.02,.0,-.02))); wh(p,0,but+aimv*.84+V((-.02,0,-.03))); p.solve()
        mz=but+aimv*1.40; f=t-TS; F_.location=mz if 0<=f<.055 else (0,0,-9); F_.rotation_euler=(pi/2-.4,0,.2); F_.scale=(1.6,)*3; FL.location=mz+V((0,-.1,0)); FL.data.energy=260*math.exp(-max(0,f)*26)*(f>=0); SM(f,mz,1,(-.12,-.6,.35))
        e=.02*r*math.sin(t*90); q=glide(k); c.look((.95-.45*q,-4.35+1.15*q,1.75+.35*q+e),(-.10,.1,2.42+.06*q+e),.07-.06*q)
    return u
@shot
def s_bored():
    sky('#2a1410',.35); fast(); box((9,.2,6),(0,2.2,2),mat(tex='damr',rough=.95),0,uv=.5); [drape(s*1.35,-.2,.8,4,1.9,'#8a2230',-s) for s in(-1,1)]; p=ANN(hands=('fist','relax')); IK(box((1.7,.6,.08),(0,-.42,.98),mat(tex='wood_dark',rough=.4),.02),.008); IK(box((1.72,.05,1.0),(0,-.73,.47),mat('#5c1a26',tex='damr',rough=.95),.01,uv=.7),.008); G=[candle(None,(s*.62,-.28,1.18),.20,7) for s in(-1,1)]; KNb=KNZ(line=.004,loc=(-.98,1.35,0)); BL=[IK(sph(.055,(0,0,0),mat(c_,rough=.5),seg=14),.005) for c_ in('#c8a02c','#a82a2c','#2f6a4c')]; light('AREA',(-1.4,-2.2,2.3),60,'#fff0dc',.7,(0,0,1.4)); light('AREA',(1.8,1.0,2.4),30,'#ff9a60',.6,(0,0,1.5)); c=Cam(33)
    def u(t,k):
        [flick(f_,l_,t+i,7) for i,(g_,f_,l_) in enumerate(G)]; a=ss(t,.62,.86); p.live(t,(-.45+.95*a,-.10+.10*a),.50-.20*a,yaw=-.18+.30*a,pitch=.05,roll=-.17+.10*a,side=-.07,k=.25,blink=False,brow=.1+.5*a); p.face(smile=-.7+1.3*ss(t,.80,1.10)); H=p.head.matrix_world; p.L=V((-.17,-.27,1.215)); p.R=V((.22,-.42,1.06)); p.hr[0]=(0,0,0); p.eh=[V((-.8,-.5,-.8)),V((1,.1,-.5))]
        KNb.live(t,(0,.6),.0,pitch=-.2,k=.5); KNb.L=V((-.20,-.34,1.05+.06*math.sin(t*12))); KNb.R=V((.20,-.34,1.05+.06*math.sin(t*12+2)))
        for i,o in enumerate(BL): w=(t*1.35+i/3)%1; x=-.24+.48*w; o.location=(-.98+x*(1 if i%2 else -1),1.05,1.20+1.9*w*(1-w)*.9)
        q=glide(k); c.look((.55-.35*q,-2.55+.50*q,1.56),(-.04,-.05,1.56+.02*q),.04-.03*q)
    return u
@shot
def s_bride():
    sky('#3a2014',.45); fast(); floor(16,12,mat(tex='parquet',rough=.35,tint='#b08a60'),(0,2,0),.5); box((14,.2,6),(0,3.4,3),mat(tex='damb',rough=.95),0,uv=.45); [IK(cyl(.20,5,(x,2.9,2.5),mat(tex='marb',rough=.4),seg=18),.012) for x in(-1.9,1.9)]; k_=KNZ(line=.0055); b=BUZ(); Q=[CRT(0,line=.005),LDY(line=.005),CRT(1,line=.005),CRT(2,line=.005)]; X=(-1.35,-.52,.75,1.55); [setattr(q.root,'location',(x,1.65+.25*(i%2),0)) for i,(q,x) in enumerate(zip(Q,X))]; G=[candle(None,(s*2.0,1.2,1.7),.22,24) for s in(-1,1)]; light('AREA',(-1.8,-2.8,2.9),170,'#ffe6c8',.9,(0,0,1.2)); light('AREA',(2.2,-1.0,2.2),40,'#ff9a60',.8,(0,0,1.2)); light('AREA',(0,2.0,4.2),130,'#ffd0a0',1.6,(0,1.6,1.2)); c=Cam(35)
    def u(t,k):
        [flick(f_,l_,t+i,24) for i,(g_,f_,l_) in enumerate(G)]
        for i,q in enumerate(Q): h=abs(math.sin(t*9+i*1.3)); q.live(t,(.2*(1 if X[i]<0 else -1),-.1),.45,yaw=-.2*(1 if X[i]>0 else -1),k=.5,pitch=-.10-.06*h,dz=.012*h); q.face(smile=1.2,open=.35+.35*h,w=1.2); i in(0,3) and setattr(q,'R',V((.10,-.26,1.02)))
        a=back(t,.42,.92,1.2); b.root.location=(1.95-1.58*a,-.25,0); w=ss(t,.80,.92)*(1-ss(t,1.0,1.3)); b.root.rotation_euler=(0,-.10*(1-ss(t,.8,1.0))*ss(t,.4,.5),0); y=ss(t,1.15,1.40); b.live(t,(-.55*(1-y),.05),.02,yaw=-.35*(1-y),k=.4,brow=.4); b.face(smile=-.4)
        k_.root.location=(-.34-.06*w,-.25,0); k_.live(t,(.60*ss(t,.35,.55)*(1-y),.05),.0,yaw=.40*ss(t,.4,.6)*(1-y),brow=.7,k=.4,side=-.08*w); k_.face(smile=-1.0,open=.25*y,w=.8); k_.L=V((-.26,-.20,.90)); k_.R=V((.24,-.22,.96))
        e=.010*w*math.sin(t*70); q=glide(k); c.look((.75-.75*q,-3.10+.60*q,1.36+e),(-.01,0,1.34+.06*q),.05-.05*q)
    return u
# ================================================================ СВАДЬБА
def torchp(par,loc,power=60,s=1):   # факел: древко + пламя
    g=empty(loc,par); IK(cyl(.022,1.1,(0,0,-.45),mat('#4a3220',rough=.9),g,seg=8),.005); IK(cyl(.045,.12,(0,0,.10),mat('#1c1412',rough=1),g,seg=10),.005); fm=flamemat(loc[0]*3.1+loc[1],8); pl=[plane(.26*s,.42*s,(0,0,.32*s),fm,(0,0,a),parent=g) for a in(0,pi/2)]; L_=light('POINT',(0,-.1,.36),power,'#ff9a3c',.10,parent=g) if power else None
    def u(t): fm.node_tree.nodes['FL'].inputs['Location'].default_value=(loc[0]*4.7+.12*math.sin(t*2),-t*1.3,loc[1]+.35*t); (setattr(L_.data,'energy',power*(.85+.15*math.sin(t*12+loc[0]*5))) if L_ else 0)
    return g,u
@shot
def s_eleph():
    night0(.95,(-9,60,24),3.6); fast(); snowground(90,110,(0,30,0),.08); petersburg(34,8,1.5,False,0); e=Eleph(mat(tex='elsk',rough=.95,bump=.4),(0,0,0),0,.92,car=True); cg=cagebox(e.body,(0,.18,.86),1.45,1.5,1.45); K_=KNZ(line=.007); B_=BUZ(line=.007); [(setattr(p.root,'parent',cg),setattr(p.root,'location',(x,-.10,.06)),setattr(p.root,'scale',(.80,)*3)) for p,x in((K_,-.30),(B_,.32))]; TS=[torchp(None,(x,y,1.55),110) for x,y in((-2.15,-1.2),(2.2,.6))]; P=[SOL(0,line=.007),SOL(1,line=.007)]; PF=[dcloud(4,.5,i,'#e6f0ff',.55,.6) for i in range(4)]; light('AREA',(-4,-7,5),420,'#7fa8ff',2,(0,0,2)); light('AREA',(2.5,-6,1.0),160,'#ffa050',1.2,(0,0,1.8)); c=Cam(50)
    def u(t,k):
        y=2.6-1.25*t; ph=.18+t*.62; e.root.location=(0,y,0); e.walk(ph,.26); e.trunk(.10+.10*math.sin(t*2.2),1.4*math.sin(t*2.6)); [p.live(t,(l,-.2),.0,yaw=l*.5,k=.6,side=.05*math.sin(t*4)) for p,l in((K_,.5),(B_,-.4))]; K_.L=V((-.20,-.62,1.02)); K_.R=V((.16,-.62,1.04)); B_.L=V((-.18,-.62,1.10)); B_.R=V((.18,-.62,1.06)); K_.face(smile=-1,open=.25); 
        for i,(p,x,o) in enumerate(zip(P,(-1.45,1.62),(-1.5,.3))):
            p.root.location=(x,y+o-.6,0); b=p.walk(t*1.7+.5*i,.22); p.live(t,(0,0),.1,dz=b,k=.5); s=(-1,1)[i]; wh(p,i,V((x+s*.42,y+o-.65,1.26))); TS[i][0].location=(x+s*.42,y+o-.68,1.42+b); TS[i][1](t)
        for i,f in enumerate(PF): q=((ph+(0,.5,.75,.25)[i])%1); f(q/.62*.6 if q<.6 else -1,((-.4,.4)[i%2],y+(-.9,.5)[i//2],.05))
        st=.018*math.exp(-((ph*2)%1)*6)*math.sin(t*60); q=glide(k); c.look((-1.35+.9*q,-5.5+.9*q-.35*t,.50+.35*q+st),(.05,y-.3,2.05-.05*q),-.07+.06*q)
    return u
@shot
def s_cage():   # из клетки: прутья, спины, впереди светится ледяной дом
    night0(.95,(8,60,30),4.0); fast(); snowground(120,140,(0,40,0),.10); G=icegates(front=True); ginst(G,(0,24,0),(0,0,0),1.25); e=Eleph(icemat('ice_s',.42,.9),(-10.5,22,0),.5,1.2,tusk=icemat('ice_f',.6,1.0)); e.trunk(1); [torchp(None,(s*(2.6+.5*i),8+4.5*i,1.9),0,2.2)[1](.3+i) for s in(-1,1) for i in range(3)]; g=empty((0,0,2.6)); K=mat('#2c2a30',rough=.5,metal=.5); [IK(cyl(.035,3,(x,1.35,0),K,g,seg=10),.008) for x in np_(-1.4,1.4,7)]; IK(box((3.2,.10,.10),(0,1.35,-1.0),K,.02,parent=g),.008); k_=KNZ(); b=BUZ(); [(setattr(p.root,'parent',g),setattr(p.root,'location',(x,.55,-1.70)),setattr(p.root,'rotation_euler',(0,0,pi+r))) for p,x,r in((k_,-.36,-.10),(b,.36,.10))]; LK=[(light('AREA',(0,-1.6,4.4),46,'#8fb4ff',1.2,(0,.6,2.6)),-1.6),(light('AREA',(0,4.0,2.0),60,'#7fc4ff',1.2,(0,.6,2.6)),4.0)]; c=Cam(40); c.o.parent=None
    def u(t,k):
        sw=.035*math.sin(t*3.9); [setattr(o_.location,'y',y_+3.4*t) for o_,y_ in LK]; g.rotation_euler=(.02*math.sin(t*3.1),sw,.0); g.location=(.05*math.sin(t*3.9+1),3.4*t,2.6+.04*math.sin(t*7.8)); y=ss(t,.40,.75); k_.live(t,(0,0),.05,yaw=.10+.85*y*0+.30*math.sin(t*2),k=.6); b.live(t,(0,0),.05,yaw=-.15-.55*y,k=.6); k_.L=V((-.28,-.72,1.18)); k_.R=V((.12,-.74,1.16)); b.L=V((-.10,-.72,1.16)); b.R=V((.30,-.72,1.18)); q=glide(k); c.look((.05*math.sin(t*3.9),-1.75+3.4*t+.35*q,2.86+.03*math.sin(t*7.8)),(0,24,3.2),sw*.6)
    return u
# ================================================================ ЛЕДЯНОЙ ДОМ
@shot
def s_fire():
    night0(.9,(-12,60,22),3.6); fast(); snowground(90,100,(0,30,0),.08); G=icegates(front=True); ginst(G,(8.2,3.0,0)); petersburg(36,8,1.4,False,0); IM=icemat('ice_s',.42,.9); e=Eleph(IM,(0,0,0),.42,1.10,tusk=icemat('ice_f',.6,1.0)); e.trunk(1); FM=[flamemat(3.1*i,9) for i in range(3)]; F_=empty(); PL=[plane(1.15,2.7,(0,0,1.28),FM[i],(0,0,i*pi/3),parent=F_) for i in range(3)]; L_=light('POINT',(0,0,5),0,'#ff8a30',.5); SP=[sph(.026,(0,0,-9),emat('#ffb040',9),seg=6) for _ in range(26)]; R=random.Random(2); sp=[(R.uniform(-1,1),R.uniform(-1,1),R.uniform(1.6,4.2),R.random()) for _ in SP]; SM=[Puff(lambda i=i:V(e._t)+V((.2*i-.2,0,2.4)),1.5,i*.5,.9,(.5,0,2.4),.35) for i in range(3)]; smoke(SM,.06); light('AREA',(-5,-7,4),420,'#5f9cff',2,(0,0,2)); P=[CRT(0,line=.008),LDY(line=.008),MZ(0,line=.008),CRT(2,line=.008)]; [(setattr(p.root,'location',(x,y,0)),setattr(p.root,'rotation_euler',(0,0,pi+r))) for p,(x,y,r) in zip(P,((-.75,-4.5,-.45),(.05,-4.9,-.2),(1.95,-4.7,.15),(2.75,-4.3,.35)))]; c=Cam(50)
    def u(t,k):
        on=back(t,.42,.80,1.6)*(1-.12*math.sin(t*21)) if t>.42 else 0; e.head.rotation_euler=(-.10*ss(t,.10,.40)+.05*math.sin(t*3),0,.05*math.sin(t*2)); e.trunk(1,.5*math.sin(t*2.4)); tp,d=e.tip(); e._t=tp; F_.location=tp; F_.rotation_mode='QUATERNION'; F_.rotation_quaternion=V((0,0,1)).rotation_difference((d+V((0,0,.5))).normalized()); F_.scale=(max(.001,on),max(.001,on),max(.001,on*(1+.10*math.sin(t*17)))); [setattr(m.node_tree.nodes['FL'].inputs['Location'],'default_value',(i*4.7+.12*math.sin(t*2+i),-t*2.1,i+.35*t)) for i,m in enumerate(FM)]
        L_.location=tp+V((0,-.8,1.1)); L_.data.energy=1500*max(0,on)*(.85+.15*math.sin(t*25)); [q.u(t) for q in SM]; [setattr(q.o,'hide_render',on<.1) for q in SM]
        for o,(x,y,v,ph) in zip(SP,sp): q=((t-.45)*1.1+ph)%1; o.location=tp+V((x*(.25+1.3*q),y*(.25+1.0*q),v*q*(1.4-.5*q)+.3)) if t>.45+.6*ph*0 and on>.1 else (0,0,-9)
        for i,p in enumerate(P): j=ss(t,.46,.60)*(1-ss(t,.62,1.0)); p.live(t,(0,.5),.0,pitch=-.25,k=.4,lean=-.0,dz=.07*j); p.L=mix(V((-.27,-.06,.72)),V((-.30,-.22,1.32)),ss(t,.46,.66)) if i%2 else V((-.27,-.06,.72)); p.R=mix(V((.27,-.06,.72)),V((.30,-.22,1.34)),ss(t,.48,.68))
        e_=.02*max(0,on)*math.sin(t*63)*.5; q=glide(k); c.look((-.9+1.5*q,-9.6+.7*q,.80+.35*q+e_),(.95,-1.6,3.05+.45*q),-.06+.05*q)
    return u
@shot
def s_bed():
    sky('#0a1a34',.45); fast(); iceroom(); icebed((0,2.9,0)); f=blueflame((-1.55,2.0,.30),1.1,5,26); [IK(cyl(.07,.62,(-1.55+dx,2.0+dy,.10+dz),icemat('ice_s',.5,1.0),None,(0,pi/2,r),seg=12),.007) for dx,dy,dz,r in((0,-.06,0,.2),(0,.08,.0,-.2),(0,0,.12,.5))]; light('AREA',(1.4,-.8,2.7),44,'#6fb0ff',1.0,(0,2.8,.6)); light('AREA',(0,3.0,2.05),16,'#cfeaff',1.2,(0,2.9,.5)); c=Cam(44)
    def u(t,k): f(t); q=ss(k)*.4+.6*glide(k); c.look((1.25-1.35*q,-.75+.75*q,2.05-.55*q),(-.05,3.0,.98-.02*q),.06-.06*q)
    return u
@shot
def s_pillow():   # голова падает на ледяную подушку: «дзынь»
    sky('#0a1a34',.5); fast(); W=icemat('ice_d',.36,.45); box((5,.2,4),(0,1.45,1.0),W,0,uv=.5); F_=icemat('ice_f',.42,1.0,rough=.10); IK(box((3.4,2.4,.40),(0,.2,-.20),F_,.09,seg=4,uv=.6),.010); ipillow(None,(.0,.10,.0),1.15,cap=False).scale=(1,1.25,1.25); ipillow(None,(1.05,.55,.0),.70,cap=True,yaw=-.2); p=KNZ(hands=('relax','relax')); HP=empty((0,.02,.0)); p.root.parent=HP; CR=[IK(sph(R_,(0,0,-9),icemat('ice_s',.6,1.0),seg=6),.003) for R_ in(.022,.016,.026,.018,.020,.014,.018,.024)]; light('AREA',(-1.4,-1.8,2.2),52,'#a8d0ff',.8,(0,0,.3)); light('AREA',(1.8,-.4,1.2),26,'#ffb870',.5,(0,0,.3)); BR=Breath(p,1.3,.3); c=Cam(40); TL=.40
    def u(t,k):
        a=ei(t,.0,TL); r=.10*math.exp(-max(0,t-TL)*9)*abs(math.cos((t-TL)*26))*(t>TL); ang=.75*(1-a)+r*1.0; HP.location=(0,0,0); p.root.location=(0,-1.40,.155); p.root.rotation_euler=(-(pi/2-.17)+ang*.9,0,0)
        w=ss(t,TL,TL+.05); p.live(t,(0,.25*w),.55*(1-w),pitch=.0,k=.2,brow=.2+.8*w,blink=False,roll=.05*math.sin(max(0,t-TL)*30)*math.exp(-max(0,t-TL)*5)); p.face(smile=.6-1.7*w,open=.55*w*(1-.4*ss(t,.8,1.2)),w=.9); BR.u(t,1)
        for i,o in enumerate(CR): q=t-TL; an=i*.8; o.location=(.42*math.cos(an)*(.55+1.3*q),.15+.25*math.sin(an),.30+1.5*q*(1+.2*(i%3))-4.6*q*q) if 0<q<.62 else (0,0,-9)
        e=.022*math.exp(-max(0,t-TL)*11)*math.sin((t-TL)*78)*(t>TL); q=glide(k); c.look((-.50+.42*q,-.72+.10*q,2.02-.26*q+e),(.0,-.02,.34+e),-.12+.10*q)
    return u
def chainp(par,x0,x1,y,z): return chain((x0,y,z),(x1,y,z),10,.07)
def doorset(lit=True,snow=True,wk=.6):
    H=icedoor(k=wk); snowground(26,16,(0,-4,0),.04) if snow else 0; return H
def lampside(x=-1.05,y=-.55,z=2.05,power=46):   # фонарь на крюке у двери
    IK(tube([(x,.0,z+.42),(x,-.36,z+.46),(x,y,z+.34)],.018,mat('#2c2a30',rough=.5,metal=.6),smooth=True),.004); return olamp(None,(x,y,z),power,1.0)
@shot
def s_lockd():
    night0(.8,(20,60,30),3); fast(); H=doorset(); box((3,.2,3),(0,3.2,1.5),icemat('ice_d',.6,.5),0,uv=.5); light('AREA',(0,1.6,2.4),44,'#6fb8ff',.9,(0,.8,1.2)); lampside(); light('AREA',(-1.6,-3.2,2.2),66,'#ffc890',.7,(0,0,1.2)); light('AREA',(2.0,-3.0,2.8),50,'#7fa8ff',1,(0,0,1.2)); k_=KNZ(loc=(-.17,.85,0)); b=BUZ(loc=(.24,.72,0)); hs=[IK(torus(.045,.012,(x,-.115,1.12),mat('#5a5560',rough=.35,metal=.75),None,(pi/2,0,0)),.004) for x in(.28,.62)]; ch=chain((.30,-.16,1.12),(.62,-.16,1.12),7,.07,.036); pl=padlock(None,(.46,-.19,1.03),1.45); PH=empty(); SL=SOL(0,loc=(-1.0,-.62,0),yaw=pi-.55); SL2=SOL(1,loc=(1.32,-.60,0),yaw=pi+.6); c=Cam(38); T1=.78; T2=1.12
    def u(t,k):
        a=1-ei(t,.10,T1)**.8 if t<T1 else 0; H.rotation_euler=(0,0,1.45*a+.02*math.exp(-max(0,t-T1)*12)*abs(math.sin((t-T1)*40))*(t>T1)); [p.live(t,(l,-.05),.0,yaw=l*.3,k=.5,brow=.8) for p,l in((k_,.25),(b,-.25))]; k_.R=V((.10,-.34,1.18)); k_.L=V((-.24,-.30,1.10)); b.L=V((-.06,-.30,1.12)); b.R=V((.10,-.30,1.10)); k_.face(smile=-1.1,open=.35)
        z=ss(t,T1+.06,T2); [setattr(o,'location',(0,-.45*(1-z),.75*(1-z))) for o in(ch,)]; pl.location=(.46,-.20-.40*(1-z),1.02+.62*(1-z)-.02*math.exp(-max(0,t-T2)*10)*math.sin((t-T2)*50)*(t>T2)); pl.rotation_euler=(0,.35*math.exp(-max(0,t-T2)*5)*math.sin(max(0,t-T2)*22),0); vis=t<T1+.05; [hide(o,vis) for o in(ch,pl)]
        SL.live(t,(0,0),.1,k=.4); wh(SL,1,V((-.52+.55*math.cos(1.45*a),-.10+.55*math.sin(1.45*a)*(a>0)-.16,1.10))) if t<T1+.1 else 0; SL.solve(); SL2.live(t,(0,0),.1,k=.4); r_=ss(t,T1-.22,T1+.14); wh(SL2,0,mix(V((1.02,-.72,.80)),V((.56,-.26-.40*(1-z)*.6,.90+.40*(1-z))),r_)); SL2.solve()
        e=.018*math.exp(-max(0,t-T1)*12)*math.sin((t-T1)*80)*(t>T1)+.012*math.exp(-max(0,t-T2)*12)*math.sin((t-T2)*80)*(t>T2); q=glide(k); y=ss(t,.70,1.25); c.look((mix(.30-.25*q,.62,y),mix(-3.5+.3*q,-1.72,y),mix(1.45,1.30,y)+e),(mix(.02,.40,y),0,mix(1.25,1.10,y)+e),.04-.05*q)
    return u
def shake_(t,a=.012,f=21): return a*math.sin(t*f*2*pi/6.28*1.0)*(.7+.3*math.sin(t*5))
@shot
def s_post():
    night0(.85,(20,60,30),3); fast(); H=doorset(); ch=chain((.30,-.16,1.12),(.62,-.16,1.12),7,.07,.036); padlock(None,(.46,-.19,1.03),1.3); budka((2.05,.10,0),-.10); W_=lampside(); p=GV(True); m=musket(); o=OFF(); light('AREA',(-1.8,-3.8,2.6),80,'#8fb0ff',1.0,(0,0,1.2)); light('AREA',(1.8,-3.4,1.6),42,'#ffc890',.8,(0.6,0,1.2)); BR=Breath(p,1.45,.34); FTm=mat('#b9cbe4',rough=1); [disc_(FTm,(1.0-.52*i,-1.15-.10*(i%2),.012)) for i in range(6)]; drift(.6,(-1.6,-.2,0),(1.3,.8,.35),3); c=Cam(40)
    def u(t,k):
        a=back(t,.05,.38,1.4); guard(p,m,t,1.55-.60*a,-.62,.0); z=ss(t,.30,.42)*(1-ss(t,.42,.70)); p.live(t,(-.35*(1-ss(t,.75,1.0)),.05),.0,k=.4,brow=.6,side=.06*(1-a),dz=-.02*z); p.face(smile=-.3); BR.u(t)
        y=ss(t,.30,.80); o.root.location=(.35-.30*a*0-1.9*ss(t,.45,1.5),-1.05-.25*ss(t,.5,1.2),0); o.root.rotation_euler=(0,0,mix(1.15,-1.45,y)); b=o.walk(max(0,t-.36)*2.0,.24*ss(t,.36,.75)); o.live(t,(0,0),.2,k=.4,dz=b or 0); 
        o.R=mix(V((.10,-.52,1.18)),V((.27,-.08,.74)),ss(t,.36,.62)); o.solve()
        q=glide(k); c.look((-.65+1.05*q,-4.6+.95*q,.95+.35*q),(.52+.22*q,0,1.34),-.05+.05*q)
    return u
def disc_(m,loc,r=.10): o=obj('ft',mesh([(r*.6*math.cos(a),r*1.3*math.sin(a),0) for a in np_(0,2*pi,15)[:-1]],[tuple(range(14))]),m,None,loc); return o
@shot
def s_rulebig():   # палец офицера перед самым носом
    night0(.75,(9,50,18),2.6); fast(); box((9,.3,6),(0,1.9,3),icemat('ice_b',.36,.6),0,uv=.42); p=GV(True,loc=(.0,.10,0)); H_=armprop('point','c_gvs','skin_n2',1); K=light('AREA',(-1.3,-2.0,2.3),42,'#ffd0a0',.6,(0,0,1.45)); light('AREA',(1.7,-1.2,2.0),36,'#7fa8ff',.7,(0,0,1.4)); RL=light('AREA',(0,-1.6,.6),0,'#ff2018',.8,(0,0,1.4)); BR=Breath(p,1.6,.30); FG=grp_(H_); c=Cam(37)
    OW=OFF(loc=(.98,-.95,0),yaw=pi-.55)
    def u(t,k):
        a=ss(t,.10,.45); z=1.36; w=math.sin(max(0,t-1.45)*2*pi*2.6)*.10*ss(t,1.45,1.6)*(1-ss(t,2.25,2.5)); H_.location=(.215+w*.55,-.60,mix(.70,1.26,a)); H_.rotation_euler=(pi-.10,w*1.1,.25); H_.scale=(1.35,)*3
        p.live(t,(mix(.5,.05,a)+w*2.2,-.02),.0,yaw=.10+w*.8,pitch=-.03,brow=.55+.45*ss(t,1.45,1.7),k=.35,blink=t<1.3); p.face(smile=-.5-.4*ss(t,1.5,1.8)); OW.live(t,(0,0),.2,k=.4); BR.u(t,.7); RL.data.energy=26*ss(t,1.40,1.75); q=ss(k)*.35+.65*glide(k); c.look((-.42+.35*q,-2.35+.62*q,1.40+.03*q),(.02,0,1.42+.03*q),-.05+.05*q)
    return u
@shot
def s_cold1():
    sky('#0a1a34',.38); fast(); iceroom(); icebed((0,2.9,0),posts=True); k_=KNZ(); b=BUZ(); [(setattr(p.root,'location',(x,1.95,0)),p.sit(.70),setattr(p.root,'rotation_euler',(0,0,r))) for p,x,r in((k_,-.24,.10),(b,.25,-.10))]; b.sk.scale=(1,1,.70); light('AREA',(-1.4,-.6,2.6),40,'#8fc0ff',.9,(0,1.9,1.2)); L2=light('AREA',(1.6,.4,1.4),14,'#ffb060',.5,(0,1.9,1.2)); [b.__setattr__('_b',0)]; BR=[Breath(k_,1.2,.24),Breath(b,1.35,.22)]; c=Cam(38)
    def u(t,k):
        for i,(p,l) in enumerate(((k_,.30),(b,-.35))): s_=.010*math.sin(t*2*pi*11+i); p.live(t,(l*.5,-.15),.30+.15*k,yaw=l*.55,pitch=.12+s_*.8,roll=(-.12,.12)[i],k=.4,twist=s_*2.2,side=(.10,-.10)[i],brow=.5); p.face(smile=-1.0,open=.18+.12*math.sin(t*2*pi*11),w=.9); p.L=V((-.02+s_,-.27,1.02)); p.R=V((.10-s_,-.30,1.10)); p.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; p.solve(); BR[i].u(t)
        q=glide(k); c.look((-.85+.75*q,-.55+.55*q,1.62-.08*q),(.0,2.0,1.35),-.05+.05*q)
    return u
# ================================================================ НОЧЬ, РУКА, ТУЛУП
CR_=.62   # щель: створка приоткрыта внутрь на цепи
def gapset(ajar=.34,dark=True,power=46,lx=-1.12):   # дверь на цепи, за ней темно
    night0(.75,(16,60,30),2.8); fast(); H=doorset(); H.rotation_euler=(0,0,ajar); box((3,.2,3),(0,2.6,1.5),mat('#05070d',rough=1),0); [box((.1,2.6,3),(s*1.3,1.4,1.5),mat('#070a12',rough=1),0) for s in(-1,1)]; W_=lampside(lx,power=power); return H,W_
def gapchain(H,ajar,z=1.42): a=V((-.515+.86*math.cos(ajar),-.02+.86*math.sin(ajar)-.07,z)); b=V((.60,-.16,z+.02)); IK(torus(.05,.013,tuple(b),mat('#5a5560',rough=.35,metal=.75),None,(pi/2,0,0)),.004); return chain(a,b,10,.06,.030)
@shot
def s_night():
    fast(); frostair(.8); snowground(120,140,(0,40,0),.10); icehouse(); petersburg(34,8,1.2,True,4); M_=moon((0,64,20),3.6); SL_=moonl(1.5,(6,6,-6)); W_=light('AREA',(0,-5,1.2),60,'#ffb050',2,(0,0,2.5)); CL=[plane(16,5,(0,58,0),emat('#0c1830',.5,.75,tex='puff',alphatex=True)) for _ in range(5)]; p=GV(True,line=.008,loc=(1.3,-.9,0)); m=musket(None,(1.62,-1.05,0)); p.R=V((.30,-.13,1.02)); c=Cam(44)
    def u(t,k):
        a=-.2+1.25*k; M_.location=(-24+46*k,64,14+17*math.sin(a*1.4+.4)); SL_.rotation_euler=(-.75,-.9+1.7*k,0); [setattr(o,'location',(-34+((i*17+52*k*(1+.15*i))%70),57-i,15+3.6*(i%4))) for i,o in enumerate(CL)]; p.live(t,(0,0),.1); q=glide(k); c.look((-1.5+1.2*q,-11.6+1.5*q,.55+.25*q),(.2,0,3.9),-.04+.04*q)
    return u
@shot
def s_whisp():   # ухо к двери
    H,W_=gapset(.02); IK(torus(.05,.013,(.60,-.16,1.44),mat('#5a5560',rough=.35,metal=.75),None,(pi/2,0,0)),.004); p=GV(True,loc=(.98,-.66,0)); m=musket(); light('AREA',(-1.4,-2.6,2.2),46,'#ffc890',.7,(.6,0,1.3)); light('AREA',(2.6,-2.2,2.6),44,'#7fa8ff',.9,(.7,0,1.3)); BR=Breath(p,1.5,.26); GL_=light('AREA',(-.1,.9,1.4),12,'#7fc4ff',.6,(0,-1,1.3)); EY=[sph(.020,(.44+dx,.36,1.44),emat('#dff2ff',2.2),seg=10) for dx in(-.032,.032)]; c=Cam(38)
    def u(t,k):
        o=ss(t,.95,1.6); aj=.03+.24*o+.012*math.sin(t*9)*o; H.rotation_euler=(0,0,aj); GL_.data.energy=3+14*o; bl=1 if (t<1.25 or 1.98<t<2.06) else 0; [setattr(e,'hide_render',bool(bl)) for e in EY]
        a=ss(t,.12,.45); b=ss(t,.50,1.0); guard(p,m,t,.98-.10*b,-.66); p.live(t,(-.75*a,.0),.0,yaw=-.30*a-.55*b,roll=-.10*b,side=-.13*b,k=.35,brow=.4+.5*ss(t,1.4,1.7),blink=t<1); p.face(smile=-.5-.4*b,open=.12*ss(t,1.45,1.7),w=.8); BR.u(t,.7*(1-b)); q=ss(k)*.45+.55*glide(k); c.look((.55-.35*q,-2.95+1.05*q,1.42+.02*q),(.74-.16*q,-.1,1.40+.03*q),-.04+.05*q)
    return u
def handpearls(g):   # нитка жемчуга свисает из кисти
    P=[(.035*math.sin(a)*1.6,-.012,.012-.085*(1-math.cos(a))) for a in np_(0,2*pi,20)[:-1]]; return pearls(g,pts=P,r=.0125)
@shot
def s_hand():
    H,W_=gapset(.44,lx=-1.0,power=40); gapchain(H,.44,1.62); A_=armprop('hold','c_bus','skin_n3',1); A_.rotation_mode='XYZ'; PR=handpearls(None); light('AREA',(-1.2,-2.0,1.9),34,'#ffcf98',.6,(.3,-.2,1.2)); KL=light('AREA',(1.6,-1.8,2.0),30,'#8fb4ff',.6,(.4,-.2,1.2)); p=GV(True,loc=(1.0,-.42,0),yaw=-.75); m=musket(); BR=Breath(p,1.4,.22); c=Cam(38)
    def u(t,k):
        a=back(t,.18,.62,1.1); r=ss(t,.75,1.15); tr=.006*math.sin(t*2*pi*8); hp=V((.425,.46-.72*a,1.17+.05*r+tr)); A_.location=hp; A_.rotation_euler=(-pi/2+.10+.12*r,.0,-.05); A_.rotation_euler=(-(pi/2)+.12,tr*4,.06)
        bpy.context.view_layer.update(); PR.location=hp+V((.0,-.112,-.018)); PR.rotation_euler=(.10*math.sin(t*5)*math.exp(-max(0,t-.6)*1.2),.25*math.sin(t*6.2)*math.exp(-max(0,t-.62)*1.5),.6); PR.scale=(1.25,)*3
        guard(p,m,t,1.02,-.40,-.75); j=ss(t,.20,.34); p.live(t,(-.55,-.45),.0,yaw=-.10-.10*j,pitch=.16,brow=.3+.7*j,k=.35,blink=t>1.2,side=.10*j*(1-ss(t,.6,1.0))); p.face(smile=-.5+.6*ss(t,1.0,1.3),open=.30*j*(1-ss(t,.9,1.2)),w=.8); BR.u(t,.8)
        q=ss(k)*.35+.65*glide(k); c.look((-.20+.42*q,-2.25+.62*q,1.34+.05*q),(.68-.13*q,-.1,1.28-.03*q),-.05+.05*q)
    return u
@shot
def s_tulup():   # невеста в щели смотрит на тулуп
    H,W_=gapset(.42,lx=-1.0,power=34); gapchain(H,.42,1.90); b=BUZ(neck=False,hands=('relax','hold')); b.root.location=(.30,.42,.10); PR=handpearls(None); PR.scale=(1.2,)*3; light('AREA',(.4,-1.7,1.9),30,'#ffd0a0',.5,(.3,.3,1.35)); light('AREA',(-1.4,-2.2,2.4),18,'#8fb4ff',.8,(.3,0,1.3)); sh_=GV(True,loc=(.92,-.98,0),yaw=pi+.55); BR=Breath(b,1.1,.26); c=Cam(40)
    def u(t,k):
        tr=.007*math.sin(t*2*pi*10); a=ss(t,.42,.62); b.live(t,(.15+.25*a,-.05-.55*a),.05,yaw=.18+.10*a,pitch=.02+.10*a,roll=.06+tr,k=.35,brow=.8,side=.06,blink=t>.9); b.face(smile=-.6,open=.18+.14*abs(math.sin(t*13)),w=.8); wh(b,1,V((.44,-.24,1.10+tr))); b.eh[1]=V((.4,.3,-1)); wh(b,0,V((.10,.10,1.12))); b.solve(); PR.location=V((.45,-.30,1.055+tr)); PR.rotation_euler=(.05,.12*math.sin(t*6),.3); BR.u(t); sh_.live(t,(0,0),.1,k=.3); q=glide(k); c.look((-.02+.16*q,-2.25+.42*q,1.50),(.36,.1,1.33),.05-.04*q)
    return u
def coatprop():   # свёрнутый тулуп
    g=empty(); M=mat(tex='c_tul',rough=.9,tint='#e8c89a'); IK(loft(srings([(-.36,.05,.05),(-.33,.15,.11),(-.15,.185,.135),(.10,.17,.13),(.30,.15,.11),(.35,.06,.06)],3),mat('#b98a56',tex='c_tuls',rough=.95),g,(0,0,0),(0,pi/2,0),seg=24),.007); [IK(torus(.145,.042,(x,0,0),mat(tex='curl',rough=1,bump=.5),g,(0,pi/2,0)),.006) for x in(-.30,.30)]; IK(torus(.178,.018,(0,0,0),mat('#96322a',rough=.9),g,(0,pi/2,0)),.004); return g
@shot
def s_give():
    H,W_=gapset(.62,lx=-1.0,power=40); g=coatprop(); b=BUZ(neck=False); b.root.location=(.28,.62,.06); p=GV(False,hands=('hold','hold'),loc=(.80,-.86,0),yaw=pi+.62); light('AREA',(-1.2,-2.4,2.2),52,'#ffcf98',.7,(.3,0,1.3)); light('AREA',(2.2,-2.4,2.6),50,'#7fa8ff',.9,(.6,0,1.3)); SN=dcloud(5,.5,3,'#e6f0ff',.4); c=Cam(42)
    def u(t,k):
        a=ss(t,.08,.55); r=ss(t,.52,.90); d=ss(t,.86,1.12); H.rotation_euler=(0,0,mix(.62,.0,d)+.02*math.exp(-max(0,t-1.12)*14)*(t>1.12)); g.location=(mix(.52,.22,a)+.0*r,mix(-.62,-.02,a)+.55*r,1.12+.04*math.sin(a*pi)); g.rotation_euler=(.2,.10,.30-.20*a); hide(g,t>1.0); G_=V(g.location)
        wa=1-ss(t,.55,.80); p.live(t,(-.2,-.1),.0,yaw=.0,lean=.10*a*wa,k=.4); wh(p,0,mix(V((.55,-.80,.80)),G_+V((.14,-.16,-.04)),1) if 0 else V((.62,-.66,.86))*(1-wa)+(G_+V((.20,-.12,-.05)))*wa); wh(p,1,V((.98,-.62,.86))*(1-wa)+(G_+V((-.16,-.16,-.05)))*wa); p.solve()
        b.live(t,(.1,-.2),.05,k=.4,brow=.7); b.face(smile=.2*r-.2); wh(b,0,G_+V((-.20,.10,0))); wh(b,1,G_+V((.20,.10,0))); b.solve(); SN(t-1.12,(.3,-.2,.1)); e=.014*math.exp(-max(0,t-1.12)*12)*math.sin((t-1.12)*80)*(t>1.12); q=glide(k); z_=ss(t,.78,1.2); p.live(t,(.2,-.1),.0,yaw=.75*z_,lean=.10*a*wa,k=.4,twist=.02*z_*math.sin(t*2*pi*11)); p.solve(); c.look((-.55+.35*q,-2.95+.45*q,1.42+e),(.36+.24*z_,.0,1.24+.05*z_+e),-.04+.04*q)
    return u
# ================================================================ ХОЛОДНО… ТЕПЛО
def wallbg(tint=.36,y=1.4): snowground(16,9,(0,y-4.4,0),.03); box((9,.3,6),(0,y,3),icemat('ice_b',tint,.6),0,uv=.42)
@shot
def s_cold2():
    night0(.7,(9,50,18),2.4); fast(); wallbg(); p=GV(False,hands=('hold','hold')); fr=rime(p,ic=False,brows=True); PR=handpearls(None); PR.scale=(1.2,)*3; light('AREA',(-1.4,-2.0,2.2),44,'#8fb8ff',.7,(0,0,1.45)); light('AREA',(1.7,-1.2,1.8),18,'#cfe4ff',.6,(0,0,1.4)); BR=Breath(p,1.0,.40); c=Cam(37)
    def u(t,k):
        s_=.011*math.sin(t*2*pi*11); p.live(t,(.3*math.sin(t*3),-.1),.12,yaw=.12*math.sin(t*2.2)+s_,pitch=.10,roll=s_*2,k=.4,twist=s_*2.4,brow=.4,dz=-.01+s_*.3); p.face(smile=-1.1,open=.20+.16*math.sin(t*2*pi*11),w=1.0); p.L=V((.06+s_,-.27,1.04)); p.R=V((-.04-s_,-.30,1.13)); p.eh=[V((-1,.2,-.7)),V((1,.2,-.7))]; p.solve(); PR.location=V((-.05-s_,-.34,1.05)); PR.rotation_euler=(0,.2*math.sin(t*9),0); BR.u(t); q=glide(k); c.look((.55-.40*q,-2.25+.40*q,1.42),(.0,0,1.36+.02*q),.05-.05*q)
    return u
@shot
def s_cold3():   # крошечный в метели
    night0(.62,(-13,60,24),3.0); fast(); snowground(90,100,(0,30,0),.16); icehouse(k=.5); petersburg(38,8,.7,True,3); p=GV(False,line=.010,loc=(.92,-1.25,0)); m=musket(None,(1.22,-1.40,0)); light('AREA',(.4,-4.2,3.0),190,'#9fc4ff',.8,(.92,-1.2,1.0)); drift(.9,(2.6,-.8,0),(1.2,.9,.55),3); drift(1.1,(-1.6,-1.2,0),(1.4,.8,.35),5); drift(1.6,(-2.2,-8.6,-.1),(1.5,.8,.45),9); SW=[plane(9,3.4,(0,0,0),emat('#dbe8fa',.45,.12,tex='puff',alphatex=True)) for _ in range(6)]; [setattr(o,'visible_shadow',False) for o in SW]; c=Cam(40)
    def u(t,k):
        s_=.012*math.sin(t*2*pi*11); p.live(t,(0,-.2),.3,pitch=.15,lean=.05,side=-.08+s_,k=.4); p.R=V((.02,-.26,1.12)); p.L=V((.02,-.26,1.02)); p.solve(); [setattr(o,'location',(-9+((i*4.1+t*13*(1+.12*i))%18),-2.2-1.1*i,.9+.8*(i%3))) for i,o in enumerate(SW)]; q=glide(k); c.look((-.1+.4*q,-9.6-3.4*q,1.0+1.7*q),(.70-.2*q,0,2.3+.7*q),.04-.04*q)
    return u
@shot
def s_warm():   # обманчивое тепло
    sky('#3a1c0c',.9); fast(); BG=plane(7,7,(0,2.2,1.6),emat('#ff9a40',.55,tex='glow')); p=GV(False,hands=('relax','hold')); fr=rime(p,ic=False); PR=handpearls(None); PR.scale=(1.2,)*3; K1=light('AREA',(-1.4,-1.8,1.8),0,'#ffb060',.8,(0,0,1.45)); K2=light('AREA',(1.6,-1.3,1.6),0,'#ff8a40',.7,(0,0,1.4)); K0=light('AREA',(-1.4,-2.0,2.2),44,'#8fb8ff',.7,(0,0,1.45)); DU=dusty_(26,((-1,1),(-1.2,.8),(.7,2.2)),3,.008,'#ffd9a0',2.0); BR=Breath(p,1.6,.30); c=Cam(37)
    def u(t,k):
        w=ss(t,.10,.95); K1.data.energy=62*w; K2.data.energy=30*w; K0.data.energy=44*(1-w); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.25+.75*w; BG.data.materials[0].node_tree.nodes['EM'].inputs[1].default_value=.75*w; s_=.010*math.sin(t*2*pi*11)*(1-ss(t,.1,.6)); DU(t); p.live(t,(0,.12*w),.12+.22*ss(t,.6,1.3),yaw=.05*math.sin(t*2),pitch=.08-.13*w,roll=.07*w+s_*2,twist=s_*2,k=.4,brow=.2+.3*w,blink=False,dz=.01*w); p.face(smile=-.9+2.3*w,w=1.05); p.L=mix(V((.06,-.27,1.04)),V((-.22,-.12,.80)),w); p.R=mix(V((-.04,-.30,1.13)),V((.10,-.30,1.06)),w); p.eh=[V((-1,.3,-.6)),V((1,.2,-.7))]; p.solve(); PR.location=V(p.R)+V((-.02,-.045,-.075)); BR.u(t,1-w); q=glide(k); c.look((-.40+.35*q,-2.15+.45*q,1.42+.02*q),(0,0,1.40+.03*q),-.05+.05*q)
    return u
@shot
def s_eyes():
    night0(.6,(9,50,18),2.4); fast(); wallbg(.30); p=GV(False); fr=rime(p,ic=False); LA=lashes(p); K1=light('AREA',(-1.0,-1.6,1.9),16,'#ffb470',.6,(0,0,1.5)); K0=light('AREA',(1.2,-1.6,2.0),20,'#8fb8ff',.6,(0,0,1.5)); FL=[sph(.0055,(0,0,-9),emat('#f2f8ff',1.4),seg=6) for _ in range(26)]; R=random.Random(5); fp=[(R.uniform(-.42,.42),R.uniform(-.75,-.25),R.random(),R.uniform(.20,.34)) for _ in FL]; c=Cam(30)
    def u(t,k):
        a=ss(t,.30,1.02)*.80+.20*ss(t,1.30,1.62); b=.10*math.sin(max(0,t-.2)*4)*(t<.5); p.live(t,(0,.05-.25*a),min(1,.32+.70*a),yaw=.03,pitch=-.03+.12*a,roll=.04+.05*a,k=.25,blink=False,brow=.35-.25*a,low=.3*a); p.face(smile=1.1-.4*ss(t,1.4,2.0),w=1.0); d=ss(t,1.75,2.55); K1.data.energy=16*(1-d); K0.data.energy=20*(1-.80*d); [setattr(o,'location',(x+.03*math.sin(t*2+i),y,2.05-((ph+t*v)%1)*1.1)) for i,(o,(x,y,ph,v)) in enumerate(zip(FL,fp))]; q=ss(k)*.3+.7*glide(k); c.look((-.12+.12*q,-1.95+.62*q,1.52),(.0,0,1.515),-.03+.03*q)
    return u
# ================================================================ УТРО
def morning(k=1): sky_grad('#ffd79a','#7fb2e8',1.0*k,.0,.5); light('SUN',(0,0,20),3.1*k,'#ffdca8',.03,(7,8,-2.6)); light('SUN',(0,0,20),.5*k,'#9fc0ff',.4,(-4,5,-4))
def mound(x=1.42,y=-.52,s=1.0):   # сугроб у двери; из него торчит кончик штыка (подсказка)
    g=empty((x,y,0)); drift(.62,(0,0,.0),(1.05,.85,1.75),11,g); drift(.7,(-.30,-.16,0),(1.1,.8,.62),4,g); drift(.7,(.42,-.05,0),(1.1,.8,.72),6,g); IK(loft([(0,.010,.010),(.05,.013,.010),(.30,.008,.006),(.42,.001,.001)],METAL('#8e959e',.28),g,(.16,-.10,.98),(.10,.14,0),seg=8),.004); return g
def steps_(pts,m=None): m=m or mat('#aebfd8',rough=1); [disc_(m,(x,y,.014)) for x,y in pts]   # чужие следы на снегу
@shot
def s_morn():
    morning(1.0); fast(); snowground(120,140,(0,40,0),.10); icehouse(k=.3); petersburg(34,8,.2,True,4); SU=disc(3.4,(-4.5,70,27.5),emat('#ffe9a8',9)); SG=plane(64,64,(-4.5,69,27.5),emat('#ffb84a',1.9,1.0,tex='glow',alphatex=True)); mound(1.55,-.75); P=[SOL(0,line=.008),SOL(1,line=.008),OFF(line=.008)]; c=Cam(46)
    def u(t,k):
        for i,(p,x) in enumerate(zip(P,(-1.5,-.7,.2))): p.root.location=(x*1.1,-5.2+2.2*t+.3*i,0); p.root.rotation_euler=(0,0,pi); b=p.walk(t*2.2+.3*i,.24); p.live(t,(0,0),.1,dz=b)
        q=glide(k); c.look((-1.6+1.0*q,-11.4+1.4*q,.9+.5*q),(-.4,0,3.6),-.04+.04*q)
    return u
@shot
def s_dooro():
    morning(1.0); fast(); H=doorset(wk=.75); mound(); box((3,.2,3),(0,3.4,1.5),icemat('ice_d',.55,.5),0,uv=.5); light('AREA',(-1.6,-3.4,2.2),80,'#ffe0b0',.8,(0,0,1.2)); a_=SOL(0,loc=(-1.0,-.55,0),yaw=pi-.5); b_=SOL(1,loc=(.85,-.80,0),yaw=pi+.5); BM=beam(None,3.2,.75,(.1,-.6,1.9),(-.35,0,pi),1.0,.16); k_=KNZ(loc=(-.12,2.3,0),yaw=.1); b=BUZ(neck=False,loc=(.30,2.2,0),yaw=-.1); PL_=padlock(None,(.46,-.20,1.03),1.3); SN=dcloud(6,.6,4,'#fff4e0',.45); BR=[Breath(a_,1.2,.3),Breath(b_,1.3,.3)]; steps_([(-1.0+.2*i,-1.1-.45*i) for i in range(5)]+[(.8-.1*i,-1.3-.45*i) for i in range(5)]); c=Cam(42)
    def u(t,k):
        d=back(t,.22,.72,1.0); H.rotation_euler=(0,0,1.40*d); f=t-.05; PL_.location=(.46+.5*f,-.22-1.0*f,1.03+.7*f-4.9*f*f) if 0<f<.62 else ((.46,-.22,1.03) if f<=0 else (.80,-.88,.07)); PL_.rotation_euler=(f*6 if 0<f<.62 else 1.4,.4,0); a_.live(t,(0,0),.1,k=.4,lean=.12*(1-d)); wh(a_,1,V((-.50+.6*math.cos(1.4*min(d,.6)),-.16+.6*math.sin(1.4*min(d,.6)),1.12))); a_.R=mix(V(a_.R),V((.27,-.12,.76)),ss(t,.36,.66)); a_.solve(); b_.live(t,(0,0),.1,k=.4); [p.live(t,(0,.1),.1,k=.5) for p in(k_,b)]; k_.L=V((-.1,-.28,1.05)); k_.R=V((.2,-.28,1.05)); SN(t-.22,(.1,-.3,.1)); [q_.u(t) for q_ in BR]; e=.014*math.exp(-max(0,t-.24)*10)*math.sin((t-.24)*70)*(t>.24); q=glide(k); c.look((-.30+.35*q,-4.1+1.25*q,1.35+e),(.10,0,1.30+e),-.04+.04*q)
    return u
def shawl(p,q=1):   # тулуп на плечах
    M=mat('#b98a56',tex='c_tuls',rough=.95); I=p.I; o=I(loft(srings([(.50,.40,.27,2.3,0,.03),(.80,.37,.25,2.3,0,.03),(1.05,.31,.21,2.3,0,.02),(1.20,.24,.165,2.2,0,.01),(1.27,.15,.12,2.1)],3),M,p.body,seg=30,cap=False),1.1); furcollar(p,z=1.265,R=.135,r=.052); f=I(torus(1,.20,(0,.03,.50),mat(tex='curl',rough=1,bump=.5),p.body),.9); f.scale=(.40,.27,.22); return o
@shot
def s_alive():
    sky('#ffe2b0',.5); fast(); iceroom(); icebed((0,2.9,0)); k_=KNZ(); b=BUZ(neck=False); [(setattr(p.root,'location',(x,1.95,0)),p.sit(.70),setattr(p.root,'rotation_euler',(0,0,r))) for p,x,r in((k_,-.26,.12),(b,.26,-.12))]; b.sk.scale=(1,1,.70); shawl(b); light('AREA',(-.4,-1.8,2.2),150,'#ffdca0',.8,(0,1.9,1.2)); light('AREA',(1.6,.4,2.4),22,'#8fc0ff',.7,(0,1.9,1.2)); BR=[Breath(k_,1.1,.26),Breath(b,1.25,.24)]; BM=beam(None,5,.9,(-.6,-2.2,2.9),(.32,0,pi-.1),1.0,.12); c=Cam(38)
    def u(t,k):
        a=ss(t,.12,.34); [(p.live(t,(l*.3,.05),.55*(1-a),yaw=l*.45,pitch=.20*(1-a)-.02,roll=(-.10,.10)[i]*(1-.4*a),k=.4,brow=.2+.6*a,side=(.10,-.08)[i]),p.face(smile=-.4+1.6*ss(t,.30,.62),open=.30*ss(t,.3,.5),w=1.05)) for i,(p,l) in enumerate(((k_,.35),(b,-.35)))]; k_.L=V((-.02,-.27,1.02)); k_.R=V((.26,-.16,1.08)); b.L=V((-.10,-.28,1.06)); b.R=V((.08,-.29,1.0)); [q_.u(t) for q_ in BR]; q=glide(k); c.look((.70-.60*q,-.50+.55*q,1.60-.06*q),(.0,2.0,1.38),.04-.04*q)
    return u
@shot
def s_shout():   # ты кричишь; пара изо рта нет, следов нет
    morning(1.0); fast(); snowground(60,60,(0,20,0),.04); G=icegates(front=False); ginst(G,(-1.2,2.0,0)); mound(1.30,.55); p=GV(False,hands=('open','open')); hb=[(-1.9,1.05,.3),(-1.25,1.25,.0)]; Q=[SOL(0,line=.006),CRT(0,line=.006)]; [(setattr(q.root,'location',(x,y,0)),setattr(q.root,'rotation_euler',(0,0,pi+r))) for q,(x,y,r) in zip(Q,hb)]; light('AREA',(-1.6,-3.0,2.0),70,'#ffe6c4',.8,(0,0,1.3)); c=Cam(42)
    def u(t,k):
        j=max(0,math.sin(max(0,t-.28)*2*pi*1.55))*(t>.28)*.16; a=ss(t,.12,.42)+.10*math.sin(pi*cl((t-.28)/.32)); p.root.location=(-.10,-.30,j); p.live(t,(0,.2),.0,pitch=-.22*a+.06*math.sin(t*20)*a,k=.4,brow=.4+.6*a,roll=.06*math.sin(t*9),blink=t>1.1,lean=0); p.face(smile=1.6,open=(.55+.45*abs(math.sin(t*7.5)))*ss(t,.14,.30),w=1.15); sw=.10*math.sin(t*14); p.L=mix(V((-.27,-.10,.74)),V((-.42+sw,-.16,1.62)),a); p.R=mix(V((.27,-.10,.74)),V((.42+sw,-.16,1.64)),a); p.eh=[V((-1,.3,0)),V((1,.3,0))]; p.solve(); p.stand(lx=-.03,rx=.03,lz=0); [q.live(t,(0,0),.1,k=.5) for q in Q]; q=glide(k); c.look((.55-.70*q,-2.95+.45*q,1.02+.18*q),(-.04,0,1.46),.05-.06*q)
    return u
@shot
def s_nobody():
    morning(1.0); fast(); snowground(60,60,(0,20,0),.04); G=icegates(front=False); ginst(G,(0,3.2,0)); mound(1.65,1.9); Q=[SOL(0),CRT(0),LDY(),OFF(),CRT(1),SOL(1)]; X=(-1.35,-.78,-.18,.40,.95,1.55); [(setattr(q.root,'location',(x,.75+.16*(i%2),0)),setattr(q.root,'rotation_euler',(0,0,pi+.25*(0-x)))) for i,(q,x) in enumerate(zip(Q,X))]; p=GV(False,hands=('open','open')); light('AREA',(1.8,-3.4,2.4),70,'#ffe6c4',.9,(0,0,1.3)); BR=[Breath(q,1.2+.13*i,.5,fwd=.5,col='#ffffff',e=1.0) for i,q in enumerate(Q)]; steps_([(x*.96+.05*(i%2),.35-.42*i) for x in X for i in range(5)]); c=Cam(42)
    def u(t,k):
        for i,q in enumerate(Q): sh=ss(t,.70,1.04)*(1-ss(t,1.25,1.6)) if i in(2,3) else 0; bz=V((0,-.20*math.sin(pi*sh),0)); q.live(t,(0,0),.1,k=.5,yaw=.05*math.sin(t*1.7+i)); (setattr(q,'R',V(mix(V((.27,-.06,.72)),V((.10,-.16,1.25)),sh))+bz) if i==3 else (setattr(q,'L',mix(V((-.27,-.06,.72)),V((-.05,-.18,1.14)),sh)),setattr(q,'R',mix(V((.27,-.06,.72)),V((.05,-.18,1.10)),sh)))) if i in(2,3) else 0; q.solve()
        [b.u(t) for b in BR]; z=ss(t,.95,1.35); p.root.location=(.10,-.42+.10*ss(t,.0,.5),0); y=mix(pi-.20,.55,z); p.root.rotation_euler=(0,0,y); w=math.sin(t*15)*.10*(1-z); a=1-ss(t,.85,1.20); p.L=mix(V((-.27,-.08,.74)),V((-.36+w,-.22,1.52)),a); bu_=V((0,-.24*math.sin(pi*a),0)); p.L=V(p.L)+bu_; p.R=V(mix(V((.27,-.08,.74)),V((.36+w,-.22,1.54)),a))+bu_; p.eh=[V((-1,.25,-.15)),V((1,.25,-.15))]; p.live(t,(.3*z,-.1*z),.0,yaw=.10*z,k=.4,brow=.3+.5*z,blink=t>1.2); p.face(smile=1.2-2.2*z,open=.5*(1-ss(t,.8,1.1))); p.solve(); q=glide(k); c.look((-.95+1.25*q,-3.55+.65*q,1.62-.08*q),(.08,.1,1.36),-.05+.05*q)
    return u
def FANN(**k): p=ANN(**k); furhat_=None; o=p.I(loft(srings([(.42,.50,.42,2.3,0,.04),(.80,.42,.34,2.3,0,.04),(1.05,.36,.27,2.3,0,.03),(1.20,.30,.21,2.2,0,.02),(1.27,.18,.15,2.1),(1.275,.10,.09,2.1)],3),mat('#5a1a2c',tex='velvet',rough=.95,tint='#7a2438'),p.body,seg=32,cap=False),1.1); p.I(torus(1,.17,(0,.04,.42),mat(tex='c_erm',rough=1),p.body),.9).scale=(.50,.42,.30); return p   # шуба-накидка
@shot
def s_pass_():   # императрица идёт мимо, ты вытянулся
    morning(1.0); fast(); H=doorset(wk=.75); mound(1.62,-.42); p=GV(False,loc=(.92,-.62,0)); m=musket(); an=FANN(); C_=[LDY(),CRT(1)]; light('AREA',(-1.6,-3.6,2.2),80,'#ffe6c4',.9,(0.3,0,1.3)); BR=[Breath(an,.9,.62,col='#ffffff',e=1.0),Breath(C_[0],1.1,.5,col='#ffffff',e=1.0),Breath(C_[1],1.2,.5,col='#ffffff',e=1.0)]; steps_([(2.6-.42*i,-1.52-.16*(i%2)) for i in range(4)]); c=Cam(42)
    def u(t,k):
        guard(p,m,t,.92,-.62); x=-2.0+1.95*t; h=ss(t,.4,.7); p.live(t,(mix(-.7,.75,ss(t,.35,1.55)),0),.0,yaw=mix(-.45,.45,ss(t,.4,1.55)),k=.3,brow=.5+.3*h,blink=t<.3); p.face(smile=.9-1.5*ss(t,1.0,1.5)); 
        for i,(q,dx,dy) in enumerate(((an,0,-1.45),(C_[0],-.95,-1.30),(C_[1],-1.65,-1.55))): b=.012*math.sin((t*1.7+.3*i)*2*pi); q.root.location=(x+dx,dy,b); q.root.rotation_euler=(0,.02*math.sin((t*1.7+.3*i)*pi),pi/2); (q.walk(t*1.7+.3*i,.2) if i==2 else 0); q.live(t,(0,.05),.35 if i==0 else .15,k=.35,dz=0); q.face(smile=-.6 if i==0 else .1); BR[i].u(t,(1-ss(t,.72,.82)+ss(t,1.36,1.42)) if i==0 else 1-ss(t,1.30,1.40) if i==1 else 1)   # чужой пар не должен висеть у рта часового
        an.L=V((-.10,-.34,1.02)); an.R=V((.10,-.34,1.02)); an.solve(); q=glide(k); c.look((.10+.45*q,-4.35+.55*q,1.25+.10*q),(.42+.22*q,-.4,1.36),-.04+.04*q)
    return u
@shot
def s_nolook():
    morning(1.0); fast(); wallbg(.40,1.0); p=GV(False,loc=(.0,.0,0)); an=FANN(); light('AREA',(-1.8,-2.8,2.0),60,'#ffe6c4',.8,(0,0,1.4)); light('AREA',(1.8,-1.6,2.2),22,'#8fb8ff',.7,(0,0,1.4)); BR=Breath(an,.8,.66,col='#ffffff',e=1.0); c=Cam(36)
    def u(t,k):
        x=-.80+1.36*t+.10*ss(t,.85,1.2); an.root.location=(x,-.72,.0+.010*math.sin(t*2*pi*1.8)); an.root.rotation_euler=(0,0,pi/2-.12); s_=ss(t,.40,.52)*(1-ss(t,.72,.95)); an.live(t,(.0,.05),.42,yaw=0,k=.2,side=.0,dz=-.012*s_+.006*s_*math.sin(t*2*pi*12),twist=.03*s_*math.sin(t*2*pi*12),blink=False); an.face(smile=-.9); an.L=V((-.06,-.27,1.16)); an.R=V((.06,-.27,1.16)); an.solve(); BR.u(t+.35,ss(t,.40,.46)); p.live(t,(cl(x*1.4,-.7,.7),-.05),.0,yaw=cl(x*.8,-.4,.5),k=.25,brow=.75,blink=False); p.face(smile=.3-1.3*ss(t,.4,.9),open=.12*ss(t,.5,.8)); q=glide(k); c.look((-.30+.35*q,-2.60+.25*q,1.50),(.04,0,1.47),-.03+.03*q)
    return u
# ================================================================ НОЧИ, ВЕСНА
@shot
def s_nights():   # таймлапс: луна, солнце, луна; снег растёт, часовой не шевелится
    fast(); frostair(.8); sg=snowground(70,80,(0,25,0),.05); H=icedoor(k=.62); budka((-2.0,.10,0),.10); mo=mound(1.38,-.45); G=icegates(front=False); p=GV(False,loc=(.10,-.95,0)); m=musket(); S1=light('SUN',(0,0,20),0,'#a9c6ff',.05); S2=light('SUN',(0,0,20),0,'#ffd9a0',.04); light('AREA',(-1.8,-4.0,2.4),85,'#b4ccff',.9,(0,0,1.3)); bg=bpy.context.scene.world.node_tree; rp=[n for n in bg.nodes if n.type=='VALTORGB'][0].color_ramp.elements; NB,NT,DB,DT=[lin(x) for x in('#22406e','#050a18','#ffd79a','#7fb2e8')]; MO=moon((0,40,9),1.6); SU=disc(1.5,(0,41,9),emat('#fff0c0',5)); c=Cam(44)
    def u(t,k):
        ph=k*2.0; f=ph%1; day=max(0,math.sin((ph-.5)*pi*1.0)) if .5<ph<1.5 else 0; day=ss(day,.05,.5); [setattr(e,'color',(*mix(a,b,day),1)) for e,a,b in((rp[0],NB,DB),(rp[1],NT,DT))]; bg.nodes['Background'].inputs[1].default_value=.8+.25*day
        a1=ph*1.0 if ph<.7 else (ph-1.3); az=-1.0+2.0*cl(a1/.7) ; S1.data.energy=1.7*(1-day); S1.rotation_euler=(-.80,az,0); a2=cl((ph-.5)/1.0); S2.data.energy=3.0*day; S2.rotation_euler=(-.75,1.2-2.4*a2,0); MO.location=(-13+26*cl(a1/.7),42,9.5+2.5*math.sin(cl(a1/.7)*pi)); SU.location=(-14+28*a2,43,7+4.5*math.sin(a2*pi)) if day>.02 else (0,0,-50)
        mo.scale=(1+.14*k,1+.10*k,1+.16*k); guard(p,m,t,.10,-.95); p.live(0,(0,0),.05,k=0,blink=False,yaw=0,brow=.35); p.face(smile=-.2); q=glide(k); c.look((-.30+.35*q,-4.7+.75*q,1.18+.14*q),(.22,0,1.46),-.03+.03*q)
    return u
@shot
def s_nosleep():
    night0(.7,(9,50,18),2.4); fast(); wallbg(.34); p=GV(False); [snowcap(r_,l,q,s_,p.I) for r_,l,q,s_ in((.10,(0,0,.425),p.hatg,(1.1,1,.42)),(.075,(-.19,0,1.20),p.body,(1.25,1,.42)),(.075,(.19,0,1.20),p.body,(1.25,1,.42)),(.05,(.02,-.24,.350),p.hatg,(1.3,.9,.4)))]; light('AREA',(-1.4,-2.0,2.2),40,'#9fc0ff',.7,(0,0,1.45)); light('AREA',(1.7,-1.2,1.8),16,'#cfe4ff',.6,(0,0,1.4)); FL=[sph(.0065,(0,0,-9),emat('#f2f8ff',1.2),seg=6) for _ in range(24)]; R=random.Random(8); fp=[(R.uniform(-.6,.6),R.uniform(-.8,-.2),R.random(),R.uniform(.16,.28)) for _ in FL]; c=Cam(34)
    def u(t,k):
        a=ss(t,.10,.60); r=ss(t,1.10,1.75); p.live(0,(0,0),.42*(1-a)-.10*r,yaw=.0,roll=.0+.16*r,pitch=.05*(1-a),k=0,blink=False,brow=.2+.25*a); p.face(smile=-.2+1.15*r,w=1.05); [setattr(o,'location',(x+.03*math.sin(t*2+i),y,2.1-((ph+t*v)%1)*1.3)) for i,(o,(x,y,ph,v)) in enumerate(zip(FL,fp))]; q=ss(k)*.3+.7*glide(k); c.look((.30-.30*q,-2.35+.75*q,1.46),(.0,0,1.45),.03-.03*q)
    return u
# ================================================================ ВЕСНА
def spring(k=1): sky_grad('#f2ead2','#8ec2ea',1.05*k,.0,.5); light('SUN',(0,0,20),2.9*k,'#fff0d0',.03,(-8,9,-2)); light('SUN',(0,0,20),.5*k,'#9fc0ff',.4,(5,5,-4))
def drops(n,box_,seed=1,r=.022,m=None):   # капель: u(t)
    R=random.Random(seed); (x0,x1),(y0,y1),(z0,z1)=box_; M_=m or icemat('ice_f',.8,1.0); D_=[(IK(sph(r,(0,0,-9),M_,None,(.7,.7,1.5),8),.003),R.uniform(x0,x1),R.uniform(y0,y1),R.random(),R.uniform(.55,.95)) for _ in range(n)]
    def u(t):
        for o,x,y,ph,per in D_: q=((t+ph*per)%per)/per; f=max(0,q-.25)/.75; o.location=(x,y,mix(z1,z0,f*f)); o.scale=(.7*min(1,q*4),.7*min(1,q*4),1.5*min(1,q*4)) if q<.25 else (.7,.7,1.5)
    return u
def star(par,L): o=obj('st',mesh([(L*(1 if i%2==0 else .075)*math.cos(i*pi/4+pi/2)*(1 if i%4 in(0,1,3) else .62),0,L*(1 if i%2==0 else .075)*math.sin(i*pi/4+pi/2)) for i in range(8)],[tuple(range(8))]),emat('#ffffff',9),par); o.visible_shadow=False; o.visible_diffuse=False; return o
def puddle(loc,a,b,seed=0): o=obj('pd',mesh([(a*(1+.18*math.sin(3*q+seed)+.10*math.sin(5*q))*math.cos(q),b*(1+.18*math.sin(3*q+seed)+.10*math.sin(5*q))*math.sin(q),0) for q in np_(0,2*pi,41)[:-1]],[tuple(range(40))]),mat('#5f93bd',rough=.03,spec=1),None,loc); return o
@shot
def s_melt():   # ледяной дом оседает и плачет
    spring(); fast(); sn=snowground(120,140,(0,40,0),.08); g=icehouse(k=.2,front=False,trees=False); petersburg(34,8,.1,True,4); [puddle((x,y,.05),a,b,i) for i,(x,y,a,b) in enumerate(((-1.6,-3.2,1.5,.8),(1.7,-4.4,1.7,.8),(-.4,-6.6,2.0,1.0),(3.4,-2.6,1.1,.6),(-4,-4.4,1.4,.7)))]; mo=mound(1.75,-1.25,1); D1=drops(26,((-5.3,5.3),(-.55,-.35),(.1,3.25)),3,.04); D2_=drops(12,((-1.8,1.8),(-.75,-.6),(.1,3.6)),7,.045); ST=istatue(None,(-2.05,-.5,3.44),.95,m=icemat('ice_s',IT,.9)); SP=dcloud(6,.7,2,'#ffffff',.6); B_=[crow() for _ in range(2)]; IC=[icicle(l,.045,(x,-.36,3.24),g) for x,l in zip(np_(-5.2,5.2,22),[.35+.35*((i*7)%5)/5 for i in range(22)])]; c=Cam(44)
    def u(t,k):
        a=ss(t,.0,2.1); g.scale=(1+.04*a,1,1-.17*a); g.rotation_euler=(0,.040*a,0); mo.scale=(1,1,1-.12*a); D1(t); D2_(t+.3); f=t-.75; ST.location=(-2.05-.25*ss(f,0,.35),-.5-.9*max(0,f),3.44-(4.9*max(0,f-.12)**2)); ST.rotation_euler=(.5*ss(f,.0,.4)+2.4*max(0,f-.12),-.5*ss(f,0,.4),0); hide(ST,f>.93); SP(f-.90,(-2.25,-1.5,.15))
        for i,b in enumerate(B_): [setattr(w_,'rotation_euler',(0,(-1,1)[j]*(.25+.75*math.sin(t*11+i*1.9)),0)) for j,w_ in enumerate(b[1])]; b[0].location=(-5+3.4*t+1.6*i,9,7.2+.7*i+.3*math.sin(t*2)); b[0].rotation_euler=(.1,.2,-1.4); b[0].scale=(1.3,)*3
        e=.02*math.exp(-max(0,f-.90)*9)*math.sin((f-.9)*70)*(f>.9); q=glide(k); c.look((-2.4+2.1*q,-13.4+2.4*q,1.0+.7*q+e),(-.3+.2*q,0,3.2-.15*q+e),-.05+.05*q)
    return u
def frozen(loc=(0,0,0),yaw=0,**k): p=GV(False,frost=True,snow=.8,loc=loc,yaw=yaw,**k); L=lashes(p); return p
def shut(p,t=0): p.live(0,(0,-.2),1,k=0,blink=False,brow=.1,low=.3); p.face(smile=.55,w=.95)
@shot
def s_drift():   # лопаты у сугроба, блеснул штык
    spring(); fast(); snowground(40,30,(0,8,0),.05); H=doorset(wk=.55,snow=False); mo=mound(1.30,-.52); D1=drops(9,((-.7,1.9),(-.55,-.3),(.05,2.5)),4); puddle((-.35,-1.2,.05),.8,.4,2); W1=MZ(0,loc=(.30,-1.15,0),yaw=pi-.75); W2=MZ(1,loc=(2.05,-1.0,0),yaw=pi+.8); S1,S2=shovel(),shovel(); CH=dcloud(5,.35,3,'#ffffff',.55); GL=empty(); star(GL,.34); BR=[Breath(W1,1.1,.4,col='#ffffff',e=.9)]; c=Cam(42)
    def u(t,k):
        for i,(w,s_,ph) in enumerate(((W1,S1,0),(W2,S2,.5))):
            q=(t*1.25+ph)%1; d=math.sin(q*2*pi); st=ss(t,.62,.75); d*=1-st; w.live(t,(0,-.2),.1,k=.4,lean=.16+.10*d,brow=.2+.8*st,dz=-.02+.02*d); hx=(.14 if i==0 else -.14); w.L=V((-.10,-.42,1.06+.10*d)); w.R=V((.10,-.52,.86+.16*d)); w.solve(); bpy.context.view_layer.update(); a_,b_=[(w.body.matrix_world@V(h)) for h in(w.L,w.R)]; v=(b_-a_).normalized(); s_.location=b_+v*.12; s_.rotation_mode='QUATERNION'; s_.rotation_quaternion=V((0,0,-1)).rotation_difference(v)
        CH(t-.18,(1.0,-1.0,.6),1,(-.4,-.3,.5)); D1(t); BR[0].u(t); g=ss(t,.60,.74)*(1-ss(t,.86,1.08)); GL.location=(1.50,-.95,1.40); GL.rotation_euler=(0,.3+t*.8,0); GL.scale=(max(.001,g*1.2),)*3; q=glide(k); c.look((.35+.35*q,-4.05+1.1*q,1.05+.12*q),(1.12+.08*q,-.4,1.20),-.05+.05*q)
    return u
@shot
def s_found():   # снег сползает: под ним стоит человек
    spring(); fast(); snowground(40,30,(0,8,0),.05); H=doorset(wk=.55,snow=False); g=empty((1.22,-.52,0)); drift(.62,(-.40,.18,0),(1.0,.8,1.1),11,g); drift(.6,(.50,.12,0),(1.0,.8,1.3),6,g); p=frozen((1.22,-.60,0)); m=musket(frost=True); SL=drift(.60,(0,0,0),(1.02,.60,1.62),21); LM=[drift(.10+.05*(i%3),(0,0,0),(1,.9,.8),i+30,ik_=.006) for i in range(11)]; LQ=[(-.40+.08*i,.55+.13*((i*5)%9),.10+.03*(i%4),(-1)**i*(.3+.12*(i%4))) for i in range(11)]; W1=MZ(0,loc=(.10,-1.30,0),yaw=pi-1.0); W2=MZ(1,loc=(2.15,-1.35,0),yaw=pi+1.0); CH=dcloud(8,.6,3,'#ffffff',.6); CH2=dcloud(5,.4,9,'#ffffff',.5); light('AREA',(-.4,-3.6,2.2),60,'#fff2dc',.8,(1.2,-.5,1.2)); BR=[Breath(W1,.9,.5,col='#ffffff',e=.9),Breath(W2,1.0,.5,col='#ffffff',e=.9)]; c=Cam(42)
    def u(t,k):
        guard(p,m,0,1.22,-.60); shut(p); p.solve()
        q=max(0,t-.20); SL.location=(1.20+.05*q,-.80-.85*q,.88-3.2*q*q); SL.rotation_euler=(1.0*q,-.25*q,0); SL.hide_render=q>.82; [(hide(o,t<.16+t0),setattr(o,'location',(1.20+x+vx*max(0,t-.16-t0),-1.12-.9*max(0,t-.16-t0),max(.03,z+.9*max(0,t-.16-t0)-4.9*max(0,t-.16-t0)**2))),setattr(o,'rotation_euler',(3*max(0,t-.16-t0),2*vx*max(0,t-.16-t0),0))) for o,(x,z,t0,vx) in zip(LM,LQ)]
        CH(t-.42,(1.1,-1.2,.25),1,(0,-.3,.3)); CH2(t-.22,(1.2,-1.0,1.3),1,(0,-.2,-.4)); r=back(t,.46,.72,1.3)
        for i,w in enumerate((W1,W2)): s_=(-1,1)[i]; w.root.location=((.10,2.15)[i]+s_*.26*r,-1.30-.20*r,0); w.live(t,(.2*-s_,.05),.1*(1-r),k=.4,lean=.10*(1-r),brow=1.0*r,pitch=-.10*r); w.face(open=.45*r,smile=-.4*r); w.L=mix(V((-.12,-.34,1.0)),V((-.30,-.34,1.30)),r); w.R=mix(V((.12,-.34,1.0)),V((.30,-.34,1.32)),r); w.solve(); BR[i].u(t,1)
        q=glide(k); e=.014*math.exp(-max(0,t-.45)*9)*math.sin((t-.45)*70)*(t>.45); c.look((.72+.45*q,-4.5+1.0*q,1.15+.18*q+e),(1.18+.03*q,-.4,1.18+.06*q+e),.05-.05*q)
    return u
@shot
def s_sentry():
    spring(); fast(); snowground(40,30,(0,8,0),.05); wall_=box((9,.3,4.4),(0,1.6,2.2),icemat('ice_b',.36,.6),0,uv=.42); p=frozen((0,.10,0)); m=musket(frost=True); guard(p,m,0,0,.10); drift(.5,(-.5,.3,0),(1.1,.8,.7),4); drift(.5,(.62,.3,0),(1.1,.8,.8),6); W1=MZ(0,loc=(-.86,-.30,0),yaw=pi-1.0); W2=MZ(1,loc=(.98,-.40,0),yaw=pi+1.1); light('AREA',(-1.4,-2.6,1.6),46,'#fff2dc',.7,(0,0,1.2)); D1=drops(5,((-.9,.9),(-.3,.0),(.05,3.0)),5,.018); c=Cam(36)
    def u(t,k): shut(p); p.solve(); [w.live(t,(0,.2),.1,k=.4,brow=.6,pitch=-.12) for w in(W1,W2)]; D1(t); q=glide(k); c.look((-.62+.75*q,-2.75+.20*q,.42+.25*q),(.0,0,1.26+.05*q),-.10+.10*q)
    return u
@shot
def s_pearl():   # крупно: замёрзшая рука, жемчуг, капля
    spring(); fast(); wallbg(.30,1.6); p=frozen((0,.0,0),hands=('relax','hold')); PR=handpearls(None); PR.scale=(1.25,)*3; IK(icicle(.07,.010,(.055,-.40,1.055),None),.001); light('AREA',(-1.2,-2.0,2.0),36,'#fff2dc',.6,(0,-.2,1.1)); light('AREA',(1.4,-1.4,1.4),18,'#bfe0ff',.5,(0,-.2,1.1)); DR=IK(sph(.013,(0,0,-9),icemat('ice_f',.9,1.0),None,(.75,.75,1.4),10),.002); GL=empty(); star(GL,.085); c=Cam(46)
    def u(t,k):
        shut(p); p.L=V((-.27,-.06,.72)); p.R=V((.06,-.34,1.13)); p.eh=[V((-1,.3,-.5)),V((1,.1,-.7))]; p.solve(); PR.location=V((-.03,-.400,1.110)); PR.rotation_euler=(0,.05*math.sin(t*2.4),.10); q=max(0,t-.42); DR.location=(-.03,-.42,.888-(4.9*q*q)) if t<.80 else (0,0,-9); DR.scale=[a*ss(t,.0,.40) for a in(.75,.75,1.4)]; g=math.sin(cl((t-.10)/.7)*pi); GL.location=(-.075,-.44,1.02); GL.rotation_euler=(0,t*.9,0); GL.scale=(max(.001,g),)*3
        e_=glide(k); c.look((-.42+.42*e_,-1.72+.40*e_,1.18-.02*e_),(.03,-.3,1.06),-.06+.06*e_)
    return u
@shot
def s_flash():   # тот же кадр, что и «eyes», но весна и лёд
    spring(.8); fast(); wallbg(.30); p=frozen(); light('AREA',(-1.0,-1.6,1.9),17,'#e8f4ff',.6,(0,0,1.5)); light('AREA',(1.2,-1.6,2.0),12,'#8fb8ff',.6,(0,0,1.5)); D1=drops(3,((-.30,.36),(-.22,-.18),(1.0,1.70)),6,.010); c=Cam(30)
    def u(t,k): shut(p); p.pose(.03,.09,.09,0,0,0,p.body.location.z); p.solve(); D1(t); q=ss(k)*.3+.7*glide(k); c.look((-.06+.06*q,-1.75+.50*q,1.52),(.0,0,1.515),.03*q)
    return u
@shot
def s_face():   # варежка стирает иней: это ты
    spring(.8); fast(); wallbg(.30); a_=frozen(); b_=GV(False,frost=True,snow=.8,skin='n1',hc=GING); lb=lashes(b_); freckles(b_); [setattr(o,'hide_viewport',True) for o in b_.rm if o.parent==b_.head]; W1=MZ(0,loc=(-1.05,-.45,0),yaw=pi-1.1); MT=empty(); M_=mat('#6b4a2c',tex='wool2' if 0 else None,rough=1); IK(loft(srings([(-.17,.03,.05),(-.15,.075,.100),(-.05,.088,.118),(.05,.070,.088),(.08,.074,.092)],3),M_,MT,seg=22),.007); IK(loft(srings([(-.10,.02,.02),(-.08,.036,.036),(.0,.040,.040)],2),M_,MT,(0,-.115,.03),(.6,0,0),seg=14),.006); IK(torus(.080,.030,(0,0,.09),mat(tex='curlb',rough=1,bump=.5),MT),.006); IK(loft([(.09,.066,.066),(.9,.088,.088)],mat(tex='c_mzs',rough=.95),MT,seg=20,cap=False),.006); MT.scale=(1.25,)*3; CH=dcloud(6,.26,3,'#ffffff',.55,.9); light('AREA',(-1.0,-1.8,2.0),24,'#fff0da',.6,(0,0,1.5)); light('AREA',(1.3,-1.5,2.0),13,'#8fb8ff',.6,(0,0,1.5)); c=Cam(32); SW=.47
    def u(t,k):
        for p in(a_,b_): p.pose(.03,.09,.09,0,0,0,p.body.location.z)
        shut(a_); b_.live(0,(0,-.2),1,k=0,blink=False,brow=.25,low=.3); b_.face(smile=.55,w=.95); [(q_.pose(.03,.09,.09,0,0,0,q_.body.location.z),q_.solve()) for q_ in(a_,b_)]; hide(a_.root,t>=SW); hide(b_.root,t<SW); [setattr(o,'hide_render',True) for r_ in b_.rm if r_.parent==b_.head for o in grp(r_)]
        a=ss(t,.04,.32); w=ss(t,.30,.70); z=ss(t,.70,1.02); x=mix(-.80,-.14,a)+.26*w-.72*z; h=mix(1.10,1.60,a)-.13*w+.045*math.sin(w*pi*2)-.52*z; MT.location=(x,-.38-.04*z,h); MT.rotation_mode='QUATERNION'; MT.rotation_quaternion=V((0,0,1)).rotation_difference(V((-.74,-.22,-.62)).normalized()); CH(t-.40,(.02,-.34,1.50),1,(.3,-.1,-.5)); W1.live(t,(.4,.1),.0,k=.4,brow=.5+.5*ss(t,.9,1.1)); W1.face(open=.35*ss(t,1.0,1.2),smile=-.4); q=ss(k)*.3+.7*glide(k); c.look((-.14+.14*q,-1.95+.55*q,1.52),(-.0,0,1.505),-.03+.03*q)
    return u
@shot
def s_ghost():   # ты смотришь на себя; рабочий проходит сквозь тебя
    spring(.9); fast(); snowground(40,30,(0,8,0),.05); wallbg(.36,3.2); fz=frozen((-.62,2.0,0),line=.006); shut(fz); fz.solve(); W=[MZ(0,loc=(-1.25,1.45,0),yaw=pi-.4,line=.006),MZ(1,loc=(.05,1.40,0),yaw=pi+.35,line=.006)]; p=GV(False,hands=('open','open')); X=MZ(1,line=.006); CH=[dcloud(9,.42,i+1,'#ffffff',.75,1.0) for i in range(2)]; FL=[sph(.016,(0,0,-9),emat('#ffffff',1.6),seg=6) for _ in range(46)]; R=random.Random(4); fp=[(R.uniform(-.24,.24),R.uniform(-.2,.2),R.uniform(.3,1.7),R.uniform(.3,1.3),R.uniform(-.7,.7)) for _ in FL]; light('AREA',(1.4,-3.0,2.2),70,'#fff0da',.8,(.2,0,1.3)); c=Cam(40); TP=.40
    def u(t,k):
        p.root.location=(.22,-.10,0); j=ss(t,.0,.20); p.live(t,(-.35,-.05),.0,yaw=-.25,k=.3,brow=.9,blink=False); p.face(smile=-.9,open=.4*j); p.L=mix(V((-.27,-.06,.72)),V((-.13,-.24,1.28)),j); p.R=mix(V((.27,-.06,.72)),V((.13,-.24,1.30)),j); p.solve(); hide(p.root,t>TP); X.root.location=(1.75-3.3*t,-.02,0); X.root.rotation_euler=(0,0,-pi/2); X.walk(t*2.6,.26); X.live(t,(0,0),.1,k=.5); [w.live(t,(0,0),.1,k=.5) for w in W]
        [f(t-TP+.02,(.20-.1*i,-.18,1.35-.65*i),1,(-.5,-.2,.1)) for i,f in enumerate(CH)]
        for o,(x,y,z,v,w) in zip(FL,fp): q=t-TP; o.location=(.22+x+(w-.9)*q,-.15+y-.5*q,z+v*q*1.1-3.2*q*q) if q>0 else (0,0,-9)
        q=glide(k); c.look((.62-.35*q,-2.75+.30*q,1.42),(.10-.05*q,0,1.30),.04-.04*q)
    return u
# ================================================================ ОСЕНЬ, ТРОННЫЙ ЗАЛ
def hallnight(L=16,k=1,thr=True):
    sky('#16284e',1.25); thall(L); throne((0,L-2.6,0)) if thr else 0; d=V((.78,.19,-.60)).normalized(); light('SUN',(0,0,20),11*k,'#9fc0ff',.02,tuple(V((0,0,20))+d*30))
    bpy.context.scene.cycles.transparent_max_bounces=20; nrm=V((-d.z,0,d.x)).normalized()
    for i in range(int(L/3.2)+1):   # лунный луч: одна плоскость вдоль света
        y=-1.4+3.2*i; A_=V((-3.8,y,3.9)); q=.95; P=[A_-nrm*q,A_+nrm*q,A_+d*6.6+nrm*q*1.15,A_+d*6.6-nrm*q*1.15]; o=obj('mb',mesh([tuple(v) for v in P],[(0,1,2,3)],[((0,1),(1,1),(1,0),(0,0))]),emat('#8fb4ff',.8,.30,tex='beamb',alphatex=True)); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    [light('AREA',(-3.1,-.6+3.2*i,3.2),55*k,'#6f9cff',1.2,(1,-.2+3.2*i,.4)) for i in range(int(L/3.2))]
def NANN(**k): p=ANN(night=True,**k); return p   # та же парча, что и зимой
def candlehand(p,t,G,on=1,e=24,h=0):   # подсвечник в правой руке
    p.R=V((.24,-.42,1.20+h)); p.eh=[V((-.5,.6,-.4)),V((.8,.5,-.5))]; p.solve(); bpy.context.view_layer.update(); G[0].location=p.body.matrix_world@V((.24,-.50,1.25+h)); G[0].rotation_euler=(0,0,0); flick(G[1],G[2],t,e,on)
def smokewisp(m0=None):   # дымок погасшей свечи
    P=[plane(1,1,(0,0,-9),emat('#c8d8f0',.5,.4,tex='puff',alphatex=True).copy()) for _ in range(6)]; [setattr(o,'visible_shadow',False) for o in P]
    def u(q,loc):
        for i,o in enumerate(P): a=q-.07*i; w=.03+.12*a; o.location=(loc[0]+.03*math.sin(a*7+i),loc[1]-.02,loc[2]+.03+.36*a) if a>0 else (0,0,-9); o.scale=(w,1,w*1.6); o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=.45*max(0,1-a/1.1)
    return u
@shot
def s_autumn():
    fast(); hallnight(16); an=NANN(hands=('relax','hold')); G=candle(None,(0,0,-9),.20,30); RN=0; c=Cam(38)
    def u(t,k):
        y=-1.6+1.15*t; b=.012*math.sin(t*2*pi*1.55); an.root.location=(.0,y,b); an.root.rotation_euler=(0,.016*math.sin(t*pi*1.55),pi); an.live(t,(.35*math.sin(t*1.6),.05),.10,yaw=.22*math.sin(t*1.6-.4),k=.4,brow=.35); an.L=V((-.22,-.24,.98)); candlehand(an,t,G,1,110); q=glide(k); c.look((1.25-1.35*q,y-3.9+.55*q,1.05+.75*q),(-.0,y+3.6,1.95-.15*q),.05-.05*q)
    return u
@shot
def s_figure():   # вдалеке у трона — белая фигура
    fast(); hallnight(13); fz=frozen((-.75,8.2,0),line=.006); fz.live(0,(0,0),1,k=0,blink=False); fz.solve(); m=musket(frost=True); guard(fz,m,0,-.75,8.2); fz.solve(); LF=light('AREA',(-2.6,6.6,3.4),150,'#a8c8ff',.6,(-.75,8.2,1.1)); an=NANN(hands=('relax','hold')); an.root.location=(.50,.25,0); an.root.rotation_euler=(0,0,pi-.10); G=candle(None,(0,0,-9),.20,20); MI=[plane(3.4,1.5,(0,0,0),emat('#8fb4ff',.35,.16,tex='puff',alphatex=True)) for _ in range(3)]; [setattr(o,'visible_shadow',False) for o in MI]; c=Cam(44)
    def u(t,k):
        s_=ss(t,.95,1.10); an.live(t,(0,0),.05,yaw=.05,k=.4,dz=.018*s_*(1-ss(t,1.1,1.5)),lean=-.03*s_); an.L=V((-.22,-.24,.98)); candlehand(an,t,G,1-.35*s_,60); LF.data.energy=20+170*ss(t,.35,1.15); [setattr(o,'location',(-1.6+1.3*i+.35*t,7.4-.4*i,.25)) for i,o in enumerate(MI)]; q=ss(k)*.5+.5*glide(k); c.look((-.24+.10*q,-3.0+1.35*q,1.62),(-.12-.32*q,6,1.46-.02*q),-.03+.03*q)
    return u
@shot
def s_last():   # свеча гаснет; за плечом открываются глаза
    fast(); hallnight(11); an=NANN(hands=('relax','hold')); an.root.location=(-.10,.0,0); G=candle(None,(0,0,-9),.20,30); PT=light('AREA',(-1.5,-1.8,2.0),0,'#86aeff',.7,(-.1,0,1.4)); RL=light('AREA',(1.4,1.6,2.2),10,'#86aeff',.7,(.2,.5,1.5)); fz=frozen((.40,.62,0),hands=('relax','hold')); PR=handpearls(None); PR.scale=(1.2,)*3; EY=[]
    for e,pu,lid,lo,br in fz.eyes: hl=emat('#dff4ff',.0).copy(); EY.append(hl); IK(sph(.026,(0,-.052,.0),hl,e,(1,.5,1),14),.0001) if 0 else sph(.030,(0,-.046,.0),hl,e,(1,.55,1),14)
    EL=light('POINT',(.40,.30,1.52),0,'#bfe6ff',.06); BR=Breath(an,.95,.24); SW=smokewisp(); FL=[sph(.0055,(0,0,-9),emat('#e6f4ff',1.6),seg=6) for _ in range(30)]; R=random.Random(9); fp=[(R.uniform(-.7,.7),R.uniform(-.5,.9),R.random(),R.uniform(.10,.22)) for _ in FL]; c=Cam(37); T1=.98; T2=1.62
    def u(t,k):
        on=1-ss(t,T1-.10,T1); on=on if t<T1-.22 else on*(.75+.25*math.sin(t*60)); d=1-on; a=ss(t,T2,T2+.16); f=ss(t,T2+.42,T2+.62)
        an.live(t,(.85*ss(t,1.30,1.50)*(1-ss(t,T2+.30,T2+.42))+.95*ss(t,T2+.30,T2+.42),.05),.0,yaw=-.04+.16*f,k=.3,brow=.4+.6*ss(t,T1,T1+.12),blink=t<.8,dz=.010*math.sin(t*2*pi*9)*ss(t,1.1,1.3)*.3); an.face(smile=-.5-.5*d,open=.10+.28*ss(t,1.05,1.25)); an.L=V((-.22,-.24,.98)); candlehand(an,t,G,on,34,-.17); SW(t-T1,V(G[0].location)+V((0,0,.21)))
        hide(fz.root,t<T1); PT.data.energy=(7+19*a)*d+3; RL.data.energy=(8+18*a)*(.3+.7*d); BR.u(t+.35,1)
        op=1-a; fz.live(0,(-.35*a,.0),op,k=0,blink=False,brow=.1+.25*a,yaw=-.22*a); fz.face(smile=.55+.3*f,w=.95); h=ss(t,T2+.10,T2+.50); fz.R=mix(V((.27,-.06,.74)),V((.10,-.36,1.16)),h); fz.eh=[V((-1,.3,-.5)),V((1,.1,-.7))]; fz.solve(); [setattr(m_.node_tree.nodes['EM'].inputs[1],'default_value',0) for m_ in EY if 'EM' in m_.node_tree.nodes]; EL.data.energy=2.2*a; bpy.context.view_layer.update(); PR.location=fz.body.matrix_world@V((.09,-.405,1.105)); PR.rotation_euler=(0,.10*math.sin(t*5),0); hide(PR,h<.05)
        [setattr(o,'location',(x+.03*math.sin(t*2+i),y,2.1-((ph+t*v)%1)*1.3) if t>T1 else (0,0,-9)) for i,(o,(x,y,ph,v)) in enumerate(zip(FL,fp))]
        q=ss(k)*.45+.55*glide(k); c.look((-.34+.24*q,-2.35+.48*q,1.50),(.03+.09*q,0,1.44+.02*q),-.03+.03*q)
    return u
# ---------- отражения ламп на льду позади лица не нужны
for _n in('rulebig','cold2','eyes','nosleep','nolook','flash','face','shout','nobody','whisp','sentry','pearl'):
    def _w(f=SH[_n]):
        u=f(); [setattr(o,'visible_glossy',False) for o in bpy.context.scene.objects if o.type=='LIGHT' and o.data.type=='AREA']; return u
    SH[_n]=_w
