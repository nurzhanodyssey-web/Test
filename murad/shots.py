from mk import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def hide(root,v):
    for q in grp(root): q.hide_render=v
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
def shk(t,t0,a=.02,d=9): q=t-t0; return a*math.exp(-q*d)*math.sin(q*88) if q>0 else 0
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','CEw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','MU','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('MU')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='MU': win=AHM(True,hands=('relax','hold')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.90,)*3; mc=mace(win.body,s=.62)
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
        # одной рукой раскручивает булаву, потом кладёт на плечо
        r=ss(t,4.35,4.85); z=ss(t,5.55,6.0); win.R=mix(mix(V((.27,-.10,.74)),V((.26,-.42,1.10)),r),V((.20,-.27,1.02)),z); win.L=mix(V((-.27,-.06,.72)),V((-.16,-.24,.86)),r); win.eh=[V((-.9,.2,-.4)),V((.9,.2,-.4))]; an=mix(.15,2*pi*2+.62,ss(t,4.55,5.85)); h=V(win.R)+V((0,-.05,0)); L_=.42*.62; mc.rotation_euler=(0,pi+an,0) ; d=Matrix.Rotation(pi+an,3,'Y')@V((0,0,1)); mc.location=h-d*(.62*.62)
        win.live(t,(0,.04*ss(t,4.6,5.2)),.52-.26*ss(t,5.0,5.4),yaw=.08-.08*r,pitch=.12*(1-ss(t,4.5,5.3))-.02,k=.35,anger=.55,blink=t>4.3); win.face(smile=-.5+1.0*ss(t,5.3,5.9))
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,6.7); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.95,1.62),z),(-.05,-2.12,1.72),y); tg=mix(mix((0,0,1.52),(0,0,1.60),z),(.0,0,1.60),y); c.look(p,tg,-.01*math.sin(t*1.1))
    return u
# ================================================================ ХУК
@shot
def s_sip():
    cellar(lamps=((-.95,1.2),(1.0,1.5)),power=34); shelf(-.75,2.05,1.35,.9); shelf(.85,2.05,1.62,.9); p=ME(hands=('hold','hold')); cu=cup(0,p.body,(0,-.255,1.335),1.45); K=light('AREA',(-.9,-1.5,1.9),30,'#ffc68a',.35,(0,0,1.5)); R_=light('AREA',(1.0,.8,2.1),36,'#ff9a50',.4,(0,0,1.5)); st=Steam(lambda:(0,-.27,1.46),4,.12,.26); c=Cam(50); K2=light('AREA',(.8,-1.2,1.3),6,'#8fb0ff',.4,(0,0,1.45))
    def u(t,k):
        q=ss(t,.05,.45)*(1-.55*ss(t,.92,1.12)); e=ss(t,.90,1.02); z=1.335+.045*q-.02; y=-.285+.045*q; cu.location=(0,y,z); cu.rotation_euler=(.62*q,0,0); p.L=V((-.068,y-.005,z+.045)); p.R=V((.068,y-.005,z+.045)); p.eh=[V((-.9,.2,-.7)),V((.9,.2,-.7))]; p.live(t,(0,.32*e),mix(.60,-.15,e),brow=.6+1.2*e,yaw=.06,pitch=-.10*q+.02,k=.3,dz=0,blink=False,lean=-.02*q); p.face(smile=.7-1.4*e,w=.7); st.u(t+1)
        d=ss(t,.92,1.16); K.data.energy=30*(1-.80*d); R_.data.energy=36*(1-.5*d); g=glide(k); c.look((-.30+.30*g,-1.62+.42*g,1.50-.02*g),(0,0,1.455),.04-.04*g)
    return u
def boots(p,t,y0,y1,ta,tb):   # пара сапог входит и встаёт
    k=ss(t,ta,tb); y=mix(y0,y1,k); p.root.location.y=y; n=(tb-ta)*2.0; b=p.walk(cl((t-ta)/(tb-ta))*n,.22*(1-ss(t,tb-.12,tb)),arms=False) if t<tb else 0
    if t>=tb: p.stand()
    p.live(t,(0,-.3),.3,dz=b or 0,k=.2)
@shot
def s_crash():
    sky('#140a08',.3); floor(12,12,mat(tex='stoneq',rough=.35,bump=.35,spec=.6),(0,2,0),.55); box((12,.2,5),(0,5.0,2.5),mat(tex='limeb',rough=1),0,uv=.4); P=[JAN(0,loc=(-.46,2.4,0),yaw=.12),JAN(1,loc=(.50,2.8,0),yaw=-.10)]; cu=cup(0,None,(0,0,.6),1.55); O=shards(0,1.55); D_=drops(26); pd=puddle(); pd.location=(0,0,.004); mc=mace(None,(0,0,-3),1.05,1.3); DU=dustcloud(6,(.33,.12,.06),.42,3,'#b09a7a',.4); light('AREA',(-1.6,-1.6,2.2),90,'#ffcf98',.5,(0,.2,.1)); light('AREA',(1.6,1.4,2.0),110,'#ff7a40',.6,(0,.3,.3)); light('AREA',(.4,-1.8,.8),10,'#8fb0ff',.5,(0,0,.2)); c=Cam(38); th=.33; tm=.70
    def u(t,k):
        z=max(0,.545-4.9*(t+.0)**2); cu.location=(0,0,z); cu.rotation_euler=(.9*t,1.6*t,0); hide(cu,t>=th); flyshards(O,(0,0,.02),t-th,v0=.62,seed=5); flydrops(D_,(0,0,.03),t-th,.95); s=.05+.17*eo((t-th)/.35) if t>th else .001; pd.scale=(s,s*.9,1); pd.hide_render=t<th
        boots(P[0],t,2.4,.72,-.25,.62); boots(P[1],t,3.0,1.02,-.05,.80)
        m=cl((t-(tm-.13))/.13); q=t-tm; mc.location=(.33,.12,.135+1.5*(1-m**1.4)+(.05*max(0,math.sin(q*14))*math.exp(-q*9) if q>0 else 0)); mc.rotation_euler=(-.55,.30,0); DU(q if q>0 else -1)
        e=shk(t,th,.008)+shk(t,tm,.030,8); g=glide(k); c.look((-.42+.46*g+e,-1.62+.22*g,.30+.10*g+e*.7),(.06,.10,.20+.05*g),.05-.06*g)
    return u
# ================================================================ СТАМБУЛ 1633
def hillf(x,y): 
    k=cl((y-26)/34); k=k*k*(3-2*k); return -1.2+k*(9+4.5*math.sin(x*.045+1.2)+2.5*math.sin(x*.11+.4))+.5*nz(x*.1,y*.1)
@shot
def s_stam():
    sky_grad('#f4a95c','#4a5f96',.85,.02,.62); light('SUN',(0,0,20),3.0,'#ffcf96',.04,(8,3,-2.2)); light('SUN',(0,0,20),.6,'#8fa8ff',.3,(-4,5,-4)); W=water('sea',(.03,.06,.075),.16,.5,.6); fl=floor(260,130,W,(0,0,0),1); hills(260,150,0,(0,85,0),110,f=hillf,uv=.10,tex='dryq'); MQ=mosque(1,.5); BM=mosque(1,.4,4)
    [ginst(BM if i==1 else MQ,(x,y,hillf(x,y)-.5),(0,0,r_),s) for i,(x,y,r_,s) in enumerate(((-30,66,.1,.9),(8,64,-.08,1.05),(44,78,.1,1.0)))]; H=[ohouse(k,e=.8) for k in range(4)]; r=random.Random(5)
    for j in range(7):
        for i in range(24):
            x=-68+i*6.0+r.uniform(-1.4,1.4)+(3 if j%2 else 0); y=28+j*5.2+r.uniform(-1,1)
            if any(abs(x-a)<12 and y>b-14 for a,b in((-30,66),(8,64),(44,78))): continue
            ginst(H[r.randrange(4)],(x,y,hillf(x,y)-.6),(0,0,r.choice([0,0,.3,-.3])),r.uniform(.72,.95))
    B=[ginst(boat(True),(0,0,0),(0,0,0),s) for s in(1.5,1.1,1.0)]; PB=[(-7,6,-.9,1.2),(11,14,1.9,.9),(-20,19,1.2,.7)]; G=[gull(s) for s in(1.0,.8,.7,.75)]; SM=[Puff(lambda i=i:(-18+10*(i%3)+4*(i//3),58+3*(i%2),14+2*(i%2)),4.5,i*.75,9,(3,0,16),.42) for i in range(6)]; smoke(SM,.16); c=Cam(31)
    def u(t,k):
        flow(W,t,(.10,-.35,.25)); [p.u(t+2) for p in SM]
        for i,(o,(x,y,a,v)) in enumerate(zip(B,PB)): o.location=(x+math.sin(a)*v*t,y-math.cos(a)*v*t,.05+.12*math.sin(t*1.6+i)); o.rotation_euler=(.03*math.sin(t*1.9+i),.05*math.sin(t*1.5+i),a)
        q=ss(k)*.4+.6*k; cx,cy,cz=-9+10*q,-26+12*q,3.2+4.2*q
        for i,(g,f) in enumerate(G): f(t,1.9+.2*i,i*1.7); d=(6.5,9.5,12,8)[i]; x=(-3.2+2.7*t,3.4-2.2*t,-4+1.9*t,2.0+1.2*t)[i]; g.location=(cx+x,cy+d,cz+(1.5,2.6,.4,-.2)[i]+.25*math.sin(t*2+i)); g.rotation_euler=(.1,(.25,-.25,.2,.2)[i],(1.75,-1.8,1.7,1.5)[i])
        c.look((cx,cy,cz),(-1+4*q,50,9.5+1.0*q),.03-.03*q)
    return u
def firelight(pts,p=900): 
    L=[(light('POINT',q,p,'#ff7a28',.5),i) for i,q in enumerate(pts)]
    def u(t): [setattr(l.data,'energy',p*(1+.22*nz(t*6,i)+.12*nz(t*14,i+5))) for l,i in L]
    return u
@shot
def s_burn():
    C,Hs=alley(1,5,2.3,1,0,False,False,2.6); sky_grad('#a83a12','#160a10',.8,0,.45); F=Fire([(s*(4.1 if z>3 else 2.5),y,z,w,h) for s in(-1,1) for y,z,w,h in((4.5,6.2,4.6,4.6),(9.8,6.2,5.0,5.6),(15,6.2,5,6.5),(6.6,.02,1.5,2.6),(12.5,.02,2.0,3.6))]+[(0,24,0,8,9),(-2.6,19,0,4,7),(3.0,21,0,4,8)],8); FL=firelight([(-1.6,3.5,3.4),(1.6,8.5,3.6),(-1.2,14,3.5)],620); r=random.Random(2); BM=[IK(box((.16,.16,r.uniform(1.4,2.6)),(r.uniform(-1.6,1.6),r.uniform(3,9),.12),mat(tex='ash',rough=1),.02,(pi/2+r.uniform(-.2,.2),r.uniform(-.4,.4),r.random()*3)),.012) for _ in range(9)]; F2=Fire([(-1.15,3.4,.05,.6,.7),(1.2,6.6,.05,.9,1.0),(.2,8.6,.05,1.0,1.2)],8); beamf=IK(box((.22,.22,3.4),(0,0,-9),mat(tex='wood_dark',rough=1),.02),.014); BF=Fire([(.80,1.15,0,.62,.80),(-.98,.62,0,.62,.85)],8); c=Cam(28); EMBs=[sph(.022,(0,0,-1),emat('#ffb040',14),seg=6) for _ in range(30)]; m=ME(cap=False,hands=('open','open')); LK=light('AREA',(0,-2,2.4),40,'#ff9a50',.6)
    def u(t,k):
        F.u(t); F2.u(t); FL(t); y=5.4-3.0*t; ph=t*2.2; m.root.location=(.12,y,0); runlive(m,t,ph,.24,(0,0),brow=1.6,blink=False,yaw=.5*math.sin(t*3)); m.L=V((-.24,-.10,1.52)); m.R=V((.24,-.10,1.52)); m.eh=[V((-1,.1,.1)),V((1,.1,.1))]; m.solve(); m.face(smile=-1,open=.45); LK.location=(.0,y-2.0,2.3); aimL(LK,(0.1,y,1.2)); q=cl((t-.35)/.42); beamf.location=(.9,8.2,.25+4.2*(1-q*q)); beamf.rotation_euler=(1.2,.5+.5*q,.4); BF.u(t+2); 
        for i,o in enumerate(EMBs): v=(i*.37+t*.55)%1; o.location=(-1.8+3.6*((i*.618)%1)+.25*math.sin(t*3+i),3+7*((i*.41)%1),.2+5*v)
        g=glide(k); c.look((-.30+.35*g,1.4-2.3*g,.85+.25*g),(.05,6-1.2*g,2.1-.5*g),-.05+.05*g)
    return u
@shot
def s_city():
    sky_grad('#6a2414','#0a0710',.6,-.3,.4); floor(300,300,mat(tex='ash',rough=1),(0,60,0),.08); H=[ohouse(k,e=1.0) for k in range(4)]; r=random.Random(8); O=[]; it=[]; Kb=mat(tex='ash',rough=1)
    for j in range(17):
        for i in range(13):
            x=(i-6)*7.4+(3.7 if j%2 else 0)+r.uniform(-.9,.9); y=-14+j*7.2+r.uniform(-.8,.8); q=r.random(); a=r.choice([0,pi/2,0,pi])
            if q<.55: ginst(H[r.randrange(4)],(x,y,0),(0,0,a),r.uniform(.85,1.05))
            else: [box((w,d,h),(x+dx,y+dy,h/2),Kb,0,uv=.3) for w,d,h,dx,dy in((5,.4,r.uniform(1,3),0,-2),(.4,5,r.uniform(1,3.4),2.2,0),(.5,.5,r.uniform(3,5),-1.2,.6))]
            if q>.30: it.append((x,y-2.4,1.5+3.0*(q<.55),r.uniform(3.4,5.8),r.uniform(4.0,7.5)))
    F=Fire(it,8); [m.node_tree.nodes['FL'] for m,_,_ in F.P]; FP=[o for o in bpy.data.objects if o.name.startswith('pl')]; [light('POINT',(x,y-2,z+3),900,'#ff6a20',1.0) for x,y,z,_,_ in it[::4]]; MQ=mosque(1,.6); ginst(MQ,(-26,92,0),(0,0,.1),1.2); ginst(MQ,(30,104,0),(0,0,-.1),1.3); SM=[Puff(lambda i=i:(-22+15*(i%4),20+22*(i//4),8),3.4,i*.43,16,(4,3,24),.40) for i in range(8)]; smoke(SM,.045); light('SUN',(0,0,30),.5,'#8fa6ff',.3,(3,5,-6)); c=Cam(30)
    def u(t,k):
        F.u(t); [p.u(t+1) for p in SM]; q=ss(k)*.35+.65*k; P=V((-10+9*q,-34+20*q,20+15*q)); c.look(P,(-1+3*q,30+16*q,2),-.07+.08*q)
        for o in FP: d=P-V(o.location); o.rotation_euler=(-math.atan2(d.z,math.hypot(d.x,d.y))*.55,0,math.atan2(d.x,-d.y)*-1+0) if 0 else (-.35,0,0)
    return u
# ================================================================ СУЛТАН
def niche(back=True):   # тронная: изразцовая арка, занавеси, подушки
    sky('#07050a',.25); floor(20,30,mat(tex='tiles_ch',rough=.18,spec=.6,tint='#8a6a5a'),(0,-6,0),.5); W=mat(tex='c_pal',rough=.8,tint='#5a7fa0'); box((12,.3,8),(0,3.2,4),mat(tex='tiles_ch',rough=.4,tint='#28506a'),0,uv=.7); [IK(cyl(.20,5.4,(s*1.75,2.4,2.7),mat(tex='sand',rough=.6),seg=20),.012) for s in(-1,1)]
    P=[(-1.75,3.6),(-1.75,4.0),(-1.55,4.5),(-1.1,5.0),(-.5,5.35),(0,5.75),(.5,5.35),(1.1,5.0),(1.55,4.5),(1.75,4.0),(1.75,3.6)]; IK(tube([(x,2.4,z) for x,z in P],.17,GOLD(.35),None),.012); IK(box((3.2,1.6,.50),(0,2.0,.25),mat(tex='kilim',rough=.9),.03,fit=True),.014); [cushion((s*.62,2.35,.52),('#2a5a7a','#2f6a4c')[s>0],.36) for s in(-1,1)]; back and IK(loft(srings([(0,.62,.20),(.35,.70,.22),(.75,.62,.20),(.95,.30,.16)],4),mat('#7a1a1c',tex='velvet',rough=.9),None,(0,2.62,.52),seg=30),.012)
    return [brazier((s*2.3,.9,0),80,1.15,h=1.05) for s in(-1,1)]
@shot
def s_sultan():
    B=niche(); p=AHM(True,hands=('relax','point')); headdark(p); p.root.location=(0,2.02,.52); crossleg(p); mc=mace(None,(-.78,1.62,.66),1.0,1.2); mc.rotation_euler=(-.10,-.12,0); J=[JAN(i,loc=(s*1.35,-.55,0),yaw=s*-.95) for i,s in enumerate((-1,1))]; K=light('SPOT',(-.5,-2.2,1.1),520,'#ffd9a0',.10,(0,1.9,.88),13,.35); T_=light('SPOT',(0,2.75,4.8),700,'#ffc27a',.12,(0,2.25,1.9),22,.5); [light('AREA',(s*1.2,1.2,3.6),70,'#ffb060',.8,(s*.6,3.2,3.4)) for s in(-1,1)]; light('AREA',(0,1.3,4.3),90,'#5f9fe0',1.4,(0,3.2,2.4)); light('AREA',(-2.4,2.95,2.0),40,'#6f8fff',.6,(0,2.1,1.6)); light('AREA',(2.4,2.95,2.0),40,'#6f8fff',.6,(0,2.1,1.6)); c=Cam(33)
    bl=box((1.4,.02,.62),(0,.2,1.92),mat('#000'),0); bl.visible_camera=False; bl.visible_diffuse=False; bl.visible_glossy=False
    def u(t,k):
        [b(t) for b in B]; a=back(t,.42,.72,1.5) if t>.42 else 0; w=.03*math.sin(t*9)*(t>.7); p.L=V((-.34,-.30,.80)); p.R=mix(V((.30,-.34,.80)),V((.10,-.56,1.12+w)),a); p.eh=[V((-.9,.2,-.4)),V((.9,.2,-.5))]; p.live(t,(0,0),.42,yaw=-.05,k=.25,anger=.9,dz=p.sitz,blink=False,lean=.05*a); p.face(smile=-.9); [j.live(t,(.5*(1 if i==0 else -1),0),.2,k=.3,dz=0) for i,j in enumerate(J)]
        q=ss(k)*.4+.6*glide(k); c.look((.55-.55*q,-4.2+3.4*q,.95+.45*q),(0,1.9,1.60-.08*q),-.03+.03*q)
    return u
def khtable(x=0,y=0,cups=((-.22,.1,2),(.24,.05,3),(0,-.22,4))): g=sofra((x,y,0)); return g,[cup(i,g,(cx,cy,.325),1.35) for cx,cy,i in cups]
@shot
def s_smash():
    cellar(2.6,2.6,2.6,((-1.1,.9),(1.1,1.3)),60); shelf(-.9,2.45,1.5,1.0); shelf(.9,2.45,1.7,1.0); W=mat(tex='wood_desk',rough=.6); H1=empty((0,.1,.33)); H2=empty((0,.1,.33)); 
    for g,s in((H1,-1),(H2,1)): P=[(0,-.40),(s*.24,-.34),(s*.38,-.14),(s*.41,.05),(s*.34,.24),(s*.16,.38),(0,.41),(s*.05,.2),(-s*.03,.0),(s*.04,-.2)]; o=prism(P,.05,W,g,(0,0,0),(-pi/2,0,0),bevel=.006); IK(o,.010)
    IK(cyl(.16,.28,(0,.1,.14),mat(tex='wood_dark',rough=.7),seg=8),.008); CU=[cup(i,None,(0,0,0),1.6) for i in range(5)]; J=[JAN(0,loc=(-.55,1.25,0),yaw=.45,hands=('hold','hold')),JAN(1,loc=(.85,1.6,0),yaw=-.3)]; mc=mace(None,(0,0,-4),1.15,1.15); D_=drops(40); DU=dustcloud(8,(0,.1,.2),.8,5,'#b8a080',.4); light('AREA',(-1.6,-2.2,2.4),80,'#ffd0a0',.6,(0,.4,.9)); light('AREA',(1.8,.8,2.4),90,'#ff8a50',.6,(0,.4,1)); c=Cam(30); th=.20
    def u(t,k):
        a=ei(cl(t/th)); q=t-th; hd=V((-.02,-.05,.36)); mc.location=mix((-.30,.75,2.05),tuple(hd),a) if t<th else hd-V((0,0,.12*eo(q/.25))); mc.rotation_euler=mix((1.9,0,.1),(-.62,-.32,0),a) if t<th else (-.62,-.32,0)
        for g,s in((H1,-1),(H2,1)): e=eo(q/.30) if q>0 else 0; g.location=(s*.16*e,.1,.33-.10*e+.10*math.sin(min(1,max(0,q)/.3)*pi)); g.rotation_euler=(0,s*.95*e,s*.10*e)
        for i,o in enumerate(CU):
            an=i*1.26+.3; x0,y0=.26*math.cos(an),.1+.24*math.sin(an); v=max(0,q); o.location=(x0*(1+3.2*v),y0-.05+(y0-.1)*2.4*v-.5*v,max(.02,.355+(2.9+.5*(i%3))*v-4.9*v*v)); o.rotation_euler=(v*(7-i*2),v*(5+i*2),v*4)
        flydrops(D_,(0,.05,.40),q,1.3,life=1.0); DU(q if q>0 else -1)
        R_=mc.matrix_basis.to_3x3()@V((0,0,1)); 
        for i,d in enumerate((.62,.95)): w=mc.location+R_*d*1.15; j=J[0]; v=Matrix.Rotation(-j.root.rotation_euler.z,3,'Z')@(w-j.root.location); (setattr(j,'L',v) if i==0 else setattr(j,'R',v))
        J[0].live(t,(0,-.35),.05,anger=1,k=.2,lean=.18*a,dz=0,blink=False,twist=-.3+.4*a); J[0].face(smile=-1,open=.45); J[1].live(t,(-.4,-.2),.2,anger=.8,k=.3,dz=0); e=shk(t,th,.045,7); g=glide(k); c.look((.42-.25*g+e,-2.55+.25*g,.62+.10*g+e*.8),(-.04,.35,.92),.05-.08*g)
    return u
@shot
def s_davul():
    sky_grad('#8a4a34','#1b1c34',.55,0,.4); alleyC=[ohouse(k,e=1.6) for k in range(4)]; ground(30,40,(0,8,0),False,'cobble',.42); [ginst(alleyC[i%4],(-9+6*i,9.5,0),(0,0,0),1.1) for i in range(4)]; J=[JAN(1,loc=(-1.35,2.6,0),yaw=.2),JAN(2,loc=(1.45,2.8,0),yaw=-.2)]; g=empty((0,0,.72)); g.scale=(.62,)*3; SK_=mat('#e6d6b0',tex='limew',rough=.8); RD=mat('#9a2420',tex='c_jans',rough=.7); IK(loft([(-.42,.74,.74),(-.40,.77,.77),(.40,.77,.77),(.42,.74,.74)],RD,g,(0,0,0),(pi/2,0,0),seg=48),.014); [IK(torus(.77,.035,(0,s*.40,0),mat(tex='wood_desk',rough=.6),g,(pi/2,0,0),44),.008) for s in(-1,1)]; sk=disc(.74,(0,-.428,0),SK_,g,56); torus(.52,.010,(0,-.432,0),mat('#7a2a20',rough=.9),g,(pi/2,0,0),40)
    n=14; [tube([(.79*math.cos(2*pi*i/n),-.40,.79*math.sin(2*pi*i/n)),(.79*math.cos(2*pi*(i+.5)/n),.40,.79*math.sin(2*pi*(i+.5)/n)),(.79*math.cos(2*pi*(i+1)/n),-.40,.79*math.sin(2*pi*(i+1)/n))],.012,mat('#e6d6b0',rough=.9),g) for i in range(n)]
    d=JAN(0,loc=(.16,.72,0),yaw=-.06,hands=('hold','hold')); m=empty(); IK(tube([(0,0,-.62),(0,0,-.2),(.02,0,.1)],.024,mat(tex='wood_desk',rough=.5),m,smooth=True),.006); IK(sph(.080,(0,0,-.66),mat('#c8a878',tex='turb',rough=.9),m,(1,1,.9),16),.007); T_=(A('davul',20.52),A('davul',21.02)); light('AREA',(-1.9,-2.8,2.8),130,'#ffd0a0',.7,(0,0,1.4)); light('AREA',(2.2,2.0,3.0),200,'#ff8a50',.8,(0,.4,1.6)); light('AREA',(-2.6,3.0,3.0),160,'#7f9dff',.8,(0,.6,1.5)); DP=[sph(.013,(0,0,-1),mat('#e8d8b0',emit=.3),seg=6) for _ in range(28)]; c=Cam(34)
    def u(t,k):
        q=min([t-h for h in T_ if t>=h] or [9]); nx=[h-t for h in T_ if h>t]; pull=0
        if t<T_[0]: pull=math.sin(cl(t/T_[0])**1.5*pi)**1.0 if t>0 else 0
        elif t<T_[1]: pull=math.sin(cl((t-T_[0])/(T_[1]-T_[0]))*pi)*.8
        else: pull=ss(t,T_[1],T_[1]+.35)*.6
        hit=V((.09,-.35,.84)); m.location=(.46+.10*pull,-.44-.26*pull,1.16+.26*pull); dr=(hit-V(m.location)).normalized(); an=1.15*pull; dr=Matrix.Rotation(an,3,V((.8,.0,.6)).normalized())@dr; m.rotation_euler=dr.to_track_quat('-Z','Y').to_euler()
        w=math.exp(-q*9)*math.sin(q*60)*.05; sk.scale=(1,1,1); sk.location.y=-.428+min(.0045,w*.5); g.rotation_euler=(-.05*math.exp(-q*5)*math.cos(q*20)*(q<3),0,0); g.location.y=.05*math.exp(-q*7)*(q<3)
        v=Matrix.Rotation(-d.root.rotation_euler.z,3,'Z')@(V(m.location)+V((0,.08,.02))-V(d.root.location)); d.R=v; d.L=V((-.40,-.40,.98)); d.live(t,(-.1,-.05),.12,anger=.8,dz=0,k=.4,lean=.12,twist=.12*pull); d.face(smile=-1,open=.35*(q<.25)); [j.live(t,(0,0),.2,k=.3,dz=0) for j in J]
        for i,o in enumerate(DP): a=i*.2244; r_=.15+.6*((i*5)%7)/6; o.location=(r_*.72*math.cos(a)*(1+.3*q),-.36-(.8+.5*(i%3)/2)*q,(.72+r_*.62*math.sin(a)*(1+.4*q)+.4*q-4.0*q*q)) if q<.6 else (0,0,-1)
        e=.035*math.exp(-q*6)*math.sin(q*85)*(q<2); z=glide(k); c.look((-.80+.72*z+e,-3.35+.80*z,.95+.25*z+e),(.04,.2,1.16),.05-.05*z)
    return u
@shot
def s_rulebig():
    sky('#140a08',.3); g=sofra((0,0,-.325),1.1,.30); floor(8,8,mat(tex='kilim',rough=.9),(0,0,-.34),.5); cu=cup(0,None,(0,0,0),2.2); cz,_=cezve(None,(.40,.30,0),1.5); [cup(i,None,(x,y,0),1.7) for i,x,y in((3,-.46,.34),(4,-.12,.52))]; st=Steam(lambda:(0,0,.16),4,.12,.30,'#e8e2d8',(.02,-.05,.30),1.2); me=forearm('c_mes','skin_m1',1,'relax',1.05,spin=-1); th=A('rulebig',22.80); from_=bighand('c_jans','#e2bd62'); light('AREA',(-.8,-.7,1.2),20,'#ffcf98',.3,(0,0,.1)); light('AREA',(.9,.7,1.1),30,'#ff8a48',.35,(0,0,.1)); K=light('AREA',(0,1.0,1.3),12,'#8fa8ff',.5,(0,0,.1)); D_=drops(16,r=.007); RD=light('POINT',(0,-.6,.6),0,'#ff2010',.3); CR=[cup(3,None,(0,0,-3),1.7)]; c=Cam(42)
    def u(t,k):
        r=ss(t,.10,.85)*.92-.30*ss(t,th+.02,th+.16); me.location=(.17+.10*(1-r)+.10*ss(t,th+.02,th+.3),-.62+.42*r-.22*ss(t,th+.02,th+.3),.095+.03*math.sin(t*3)); me.rotation_euler=(pi/2-.12,0,.24)
        a=cl((t-(th-.12))/.12)**1.6; q=t-th; b=.020*math.exp(-max(0,q)*12)*math.sin(max(0,q)*50)*(q>0); from_.location=(mix(-.30,-.004,a),mix(.66,.150,a),mix(.80,.200,a)+b); from_.rotation_euler=(mix(-1.10,-1.52,a),mix(.3,0,a),mix(.5,.06,a)); st.u(t+1) if q<0 else [p.o.__setattr__('location',(0,0,-9)) for p in st.P]; flydrops(D_,(0,0,.14),q,.75,life=.6)
        cu.scale=(2.2,2.2,2.2*(1-.03*math.exp(-max(0,q)*10)*(q>0))); RD.data.energy=9*ss(t,th,th+.2); e=shk(t,th,.020,8); g_=glide(k); c.look((-.10+.12*g_+e,-1.16+.20*g_,.80-.10*g_+e),(.0,.06,.09),-.05+.06*g_)
    return u
# ================================================================ ОН ХОДИТ ПО НОЧАМ
@shot
def s_nwalk():
    C,Hs=alley(-7,6,1.9,2,120,True,True,1.6); nightsky(.95,'#34488a','#0a1028'); moonlight(1.4,(5,8,-3)); p=AHM(True,line=.007); pupshadow('#0a070c')(p.root); ln,LP,LL=olamp(None,(0,0,0),150,1.35); hz=light('SPOT',(0,11,3.4),1500,'#ffb060',.3,(0,0,1.2),46,.6); BG=plane(7,7,(0,12.5,3.2),emat('#ffb468',.9,.55,tex='glow',alphatex=True)); BG.visible_shadow=False; J=[JAN(i,loc=(s*.95,6.4,0),line=.006) for i,s in enumerate((-1,1))]; [pupshadow('#0a070c')(j.root) for j in J]; c=Cam(30)
    def u(t,k):
        y=4.6-1.35*t; p.root.location=(0,y,0); b=p.walk(t*1.65,.20,arms=False); sw=.10*math.sin(t*1.65*2*pi); p.R=V((.34,-.36,.98+b)); p.eh[1]=V((.8,.3,-.5)); p.L=V((-.28,-.08+sw*.6,.76)); p.live(t,(0,0),.2,dz=b,k=.3); p.solve(); tuck(p); ln.location=(.36,y-.38,.70+b); ln.rotation_euler=(sw,0,0); LL.data.energy=150*(1+.08*nz(t*7))
        for i,j in enumerate(J): j.root.location.y=y+1.9; bb=j.walk(t*1.65+.5*i,.20); j.live(t,(0,0),.2,dz=bb,k=.2)
        q=ss(k)*.35+.65*k; c.look((-.55+.6*q,-2.3+.35*q,.32+.18*q),(0,y,1.35-.02*q),.05-.05*q)
    return u
@shot
def s_disg():
    sky('#0a0608',.25); floor(8,8,mat(tex='wood_dark',rough=.5),(0,0,0),.5); box((7,.2,5),(0,1.6,2.5),mat(tex='limeb',rough=1,tint='#7a5a48'),0,uv=.4); plane(1.9,2.6,(0,1.48,1.75),mat(tex='latt',rough=.6,emit=1.5,ecol='#ffb050',etex='latt_e')); IK(box((2.1,.08,.12),(0,1.44,3.1),mat(tex='wood_dark',rough=.8),.01),.01); IK(box((2.1,.08,.12),(0,1.44,.42),mat(tex='wood_dark',rough=.8),.01),.01); p=AHM(tb=True,loc=(0,.2,0),yaw=pi,hands=('open','open')); BT=empty(); q_=Puppet.__new__(Puppet); q_.I=lambda o,k=1: ink(o,.0055*k); q_.head=BT; sultanturban(q_,BT); BT.rotation_euler=(0,0,pi); light('AREA',(-1.4,-1.6,2.3),14,'#7f9aff',.5,(0,.2,1.5)); light('AREA',(1.4,-1.2,2.5),16,'#ff9a50',.5,(0,.2,1.6)); BK=light('AREA',(0,1.2,2.2),46,'#ffb050',1.0,(0,0,1.6)); c=Cam(40)
    def u(t,k):
        a=ss(t,.08,.62); z=1.295+.62*a; BT.location=(.0+.05*a,.2,z); BT.rotation_euler=(-.10*a,.22*math.sin(a*pi)*.6+.20*a,pi); h=z+.42; w=.255; p.L=V((-w-.02*a,.02,h)); p.R=V((w-.06*a,.02,h)); p.eh=[V((-1,.2,-.1)),V((1,.2,-.1))]; p.live(t,(0,0),.2,dz=0,k=.4,yaw=.30*ss(t,.45,.85)); g=glide(k); c.look((.35-.35*g,-2.35+.30*g,1.62),(0,.2,1.62+.10*g),-.03+.03*g)
    return u
# ================================================================ ПОДВАЛ
@shot
def s_hatch():
    sky('#0c1020',.35); floor(9,9,mat(tex='wood_dark',rough=.7,bump=.2),(0,1,-.002),.55); box((9,.2,4),(0,2.6,2),mat(tex='limeb',rough=1,tint='#9a8a90'),0,uv=.4); pit=box((1.0,1.0,.02),(0,-.05,.004),emat('#ffb45a',2.2),0); [IK(box((1.24,.09,.05),(0,y,.02),mat(tex='wood_desk',rough=.8),.008,uv=.8),.007) for y in(.52,-.62)]; [IK(box((.09,1.24,.05),(x,-.05,.02),mat(tex='wood_desk',rough=.8),.008,uv=.8),.007) for x in(-.57,.57)]; h,r=hatchlid(1.06,1.06); h.location=(0,.48,.02); m=ME(loc=(-.66,-.10,0),yaw=.95,hands=('hold','hold')); a=AHM(loc=(.84,.05,0),yaw=-.95,hands=('hold','relax')); BL=light('SPOT',(0,-.05,-.4),0,'#ffb050',.25,(0,-.05,2),95,.6); UP=light('AREA',(0,-.05,.05),0,'#ffb050',.8,(0,-.2,2)); light('AREA',(-1.4,-2.4,2.4),105,'#a8bcff',.6,(0,0,.9)); light('AREA',(1.8,1.6,2.4),95,'#ff9a58',.6,(0,0,1.1)); DU=dustcloud(5,(0,-.55,.1),.5,2,'#c0a888',.35); BM=beam(None,2.6,.62,(0,-.05,.05),(-pi/2,0,0),.5,.10); c=Cam(28); T1=.52
    def u(t,k):
        tug=.045*max(0,math.sin(t*26))*(t<T1); q=back(t,T1,.98,1.2) if t>T1 else 0; an=tug+1.32*q; h.rotation_euler=(-an,0,0); rw=V((0,.48,.02))+Matrix.Rotation(-an,3,'X')@V((0,-.86,.135)); r.rotation_euler=(-.9*min(1,an*3)+.2,0,0)
        l=ss(t,T1,T1+.35); pit.hide_render=q<.04; UP.data.energy=60*l; BL.data.energy=160*l; BM[1].node_tree.nodes['AL'].inputs[1].default_value=.13*l if 'AL' in BM[1].node_tree.nodes else 0
        w=ss(t,T1-.04,T1+.14); m.live(t,(.5,-.35+.6*w),.10-.15*w,brow=-.2+1.4*w,anger=.8*(1-w),yaw=.05,lean=.62-.50*w,dz=-.10+.10*w,k=.3,blink=False); m.face(smile=-1+.4*w,open=.35*w,w=.8); wh(m,0,mix(tuple(rw+V((-.06,-.04,.02))),(-.72,-.42,1.15),w)); wh(m,1,mix(tuple(rw+V((.02,-.05,.02))),(-.42,-.30,1.15),w)); m.solve(); m.stand(ly=-.02,ry=.12,hip=.70+.06*w)
        g=ss(t,.20,.46); d_=.55*g*(1-ss(t,T1+.05,.95)); a.root.location=(.92-.18*g,.05,0); a.live(t,(-.7,-.25+.2*q),.22,yaw=-.05,lean=d_,dz=-.06*d_,k=.3); a.face(smile=.7); wh(a,0,mix((.62,-.25,.85),tuple(rw+V((.05,-.03,.02))),g)); a.R=V((.30,.10,.98)); a.eh=[V((-.5,.2,-.8)),V((.9,.5,-.1))]; a.solve(); DU(t-T1); z=glide(k); c.look((.28-.30*z,-3.25+.40*z,1.02+.14*z),(.05,.0,.86+.08*z),-.03+.03*z)
    return u
def cellarset(who=('me','ah','old','sail','sch'),front=60,ks=(0,1,2,3,4),lampk=46,**k):
    L=cellar(power=lampk); P,C,b=party(who,**k); N=nailwall(ks,x0=-1.0,y=2.17,z=1.62,dx=.22,s=1.25); shelf(1.25,2.08,1.35,1.2); shelf(1.25,2.08,1.80,1.2); [sack((x,1.85,0),1.0,True,i) for i,x in enumerate((-2.05,-1.5))]; K=light('AREA',(-.9,-2.0,2.0),front,'#ffd0a0',.8,(0,.8,.7)); light('AREA',(2.0,.2,1.9),24,'#ff8a48',.5,(0,.8,.7)); return P,C,b,L,N,K
def chat(P,t,talk=None,look=None):
    for i,(k,p) in enumerate(P.items()):
        sd={'me':.3,'ah':-.3,'old':.15,'sail':0,'sch':-.15}[k]; o=0
        if talk==k: o=max(0,math.sin(t*16))*.45
        lk=(look[0]-SEAT[k][0]*.35,look[1]) if look else (.5*math.sin(t*1.7+i*2),-.1); p.live(t+i*.4,lk,.16,yaw=sd+.25*math.sin(t*1.2+i*1.9)*(look is None),k=.6,dz=p.sitz); p.face(smile=.7 if look is None else -.6,open=o)
@shot
def s_cellar():
    P,C,b,L,N,K=cellarset(); st=[Steam(lambda k=k:V(C[k].location)+V((0,0,.12)),2,.09,.20) for k in('me','sail','sch')]; c=Cam(35)
    def u(t,k):
        b(t); chat(P,t,'sail'); [s.u(t+i*.4) for i,s in enumerate(st)]
        for i,(kk,p) in enumerate(P.items()): handsrest(p); q=.5+.5*math.sin(t*2.2+i*1.7); p.L=mix((-.17,-.40,.87),(-.08,-.30,1.28),ss(q,.35,.95)) if kk in('sail','sch','old') else p.L; p.L=V(p.L); p.solve(); C[kk].hide_render=False
        for kk in('sail','sch','old'):
            p=P[kk]; h=V(p.L); w=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)@h; w=V(p.root.location)+Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@(w*p.root.scale.x); C[kk].location=w+V((.0,-.05,-.03))
        q=ss(k)*.35+.65*glide(k); c.look((.95-.80*q,-3.6+1.0*q,2.05-.55*q),(.0,.85,.74),.05-.05*q)
    return u
@shot
def s_knock():
    sky('#0a1024',.4); h,r=hatchlid(1.3,1.3); h.location=(0,.65,0); r.location.x=.38; floor(6,6,mat(tex='wood_dark',rough=.8,bump=.2),(0,0,-.005),.6); f=forearm('c_sails','skin_m2',1,'fist',1.15,spin=-1); TK=[A('knock',x) for x in(33.60,33.86,34.12)]; light('AREA',(-1.0,-.9,1.3),46,'#a8bcff',.4,(0,0,.1)); light('AREA',(1.0,.7,1.0),46,'#ffa050',.35,(0,0,.1)); GL=light('POINT',(0,0,-.3),8,'#ffb050',.1); [setattr(box((.012,1.24,.004),((i-1.5)*.26,0,-.001),emat('#ffb860',2.5),0),'name','slit') for i in range(4)]; DP=[[sph(.007,(0,0,-1),mat('#d8c4a0',emit=.3),seg=6) for _ in range(9)] for _ in TK]; c=Cam(44)
    def u(t,k):
        z=.34; 
        for th in TK:
            q=t-th
            if -.13<q<=0: z=min(z,.34-.235*ei((q+.13)/.13))
            elif 0<q<.13: z=min(z,.105+.235*eo(q/.13)*.9)
        z=mix(.62,z,ss(t,0,.30)); f.location=(-.06,-.05,z+.03); f.rotation_euler=(.35+(.34-z)*.5,.10,.25); q=min([t-x for x in TK if t>=x] or [9]); h.location.z=-.006*math.exp(-q*20)*(q<1)
        for j,(L_,th) in enumerate(zip(DP,TK)):
            for i,o in enumerate(L_): a=i*.7+j; v=t-th; o.location=(-.06+.25*math.cos(a)*(.3+1.6*v),-.08+.25*math.sin(a)*(.3+1.6*v),.11+(.9+.3*(i%3))*v-4.9*v*v) if 0<v<.24 else (0,0,-1)
        e=.007*math.exp(-q*12)*math.sin(q*95)*(q<1); g=glide(k); c.look((-.62+.40*g+e,-1.10+.10*g,.62-.10*g+e),(-.02,-.02,.17),.06-.06*g)
    return u
@shot
def s_five():
    sky('#140a08',.35); g=sofra((0,0,-.45),1.0,.30); floor(6,6,mat(tex='kilim',rough=.95),(0,0,-.47),.42); SK_=(('c_mes','skin_m1'),('c_ahms','skin_m2'),('c_schs','skin_m1'),('c_sails','skin_m2'),('c_olds','skin_m3')); IX=(0,1,4,3,2); AN=[-.62,.62,1.90,3.14,-1.90]; F=[forearm(a,b,1,'hold',1.0,spin=-1) for a,b in SK_]; C=[cup(i,None,(0,0,0),1.7) for i in IX]; D_=drops(20,r=.007); th=.40; light('AREA',(-.8,-.8,1.4),30,'#ffd0a0',.4,(0,0,0)); light('AREA',(.9,.7,1.2),34,'#ff9048',.4,(0,0,0)); cz,_=cezve(None,(.05,.62,-.13),1.3); c=Cam(40)
    def u(t,k):
        r=.44-.30*ss(t,.02,th)+.035*math.sin(cl((t-th)/.3)*pi)+.02*ss(t,th+.2,.84); tw=.14*(1-ss(t,0,.6))
        for f,o,a in zip(F,C,AN): R_=Matrix.Rotation(a+tw,3,'Z'); d=R_@V((0,-1,0)); p=d*r; o.location=(p.x,p.y,-.02+.03*math.sin(t*5+a)); o.rotation_euler=(0,.10*math.sin(t*6+a),a+tw+1.2); hp=d*(r+.125)+V((0,0,.035)); f.location=(hp.x,hp.y,hp.z); f.rotation_euler=(pi/2-.18,0,a+tw)
        flydrops(D_,(0,0,.10),t-th,.62,life=.5); z=glide(k); e=shk(t,th,.008); c.look((-.10+.12*z+e,-.62+.16*z,1.42-.16*z),(0,.02,0),-.16+.20*z)
    return u
def wallclose(ks,base=1.0):
    sky('#140c08',.3); W=mat(tex='limew2',rough=.95,bump=.25,tint='#d8b078'); box((8,.3,5),(0,.30,1.5),W,0,uv=.42); N=nailwall(ks,y=.14,z=1.55,s=1.75); K=light('AREA',(-1.2,-1.6,2.3),30*base,'#ffd2a0',.35,(0,.1,1.45)); R_=light('AREA',(1.5,-.6,1.2),12*base,'#ff8a48',.4,(0,.1,1.5)); return N,K,R_
def swing(N,t,amp=.10,w=7,t0=0,dec=1.2):
    for i,g,h in N:
        if h: q=t-t0; h.rotation_euler=(0,amp*math.exp(-max(0,q)*dec)*math.sin(q*w+i*1.1),0)
@shot
def s_cups5():
    N,K,R_=wallclose((0,1,2,3,4)); hd=forearm('c_mes','skin_m1',1,'hold',1.05,spin=-1); c=Cam(30)
    def u(t,k): swing(N,t,.16,8,0,1.4); a=ss(t,.10,.55); hd.location=(.60+.7*a,-.16-.3*a,1.44-.45*a); hd.rotation_euler=(1.0,0,.55); K.data.energy=30*(1+.05*nz(t*8)); q=glide(k); c.look((-.70+.70*q,-1.45-1.0*q,1.50),(-.22+.22*q,.1,1.48),.05-.05*q)
    return u
def stairs(n=6,y0=1.4,w=1.7):
    for i in range(n): IK(box((w,.42,.24),(0,y0+.40*i,.12+.24*i-.0),mat(tex='stoneq',rough=.85,bump=.3),.02,uv=.7),.010); box((w,.42,.24*i+.01),(0,y0+.40*i,.12*i),mat(tex='stoneq',rough=.9),0,uv=.7) if i else None
@shot
def s_boots():
    sky('#0c1020',.3); W=mat(tex='limeb',rough=.95,bump=.25); [box((1.2,7,5),(s*1.50,3.0,2.5),W,0,uv=.42) for s in(-1,1)]; floor(9,9,mat(tex='stoneq',rough=.8,bump=.3),(0,-2.5,0),.5); stairs(9); g=GNT(hands=('fist','fist'),line=.005); BK=light('AREA',(0,6.6,5.2),420,'#7f9fff',1.2,(0,1.6,1.2)); LW=light('AREA',(-1.0,-1.6,1.5),0,'#ffb060',.5,(0,1,1.4)); LF=light('AREA',(.8,.0,1.0),44,'#ffa050',.4,(0,2.0,.7)); box((3,.1,3.4),(0,6.9,4.6),emat('#3a559a',1.1),0); DU=[dustcloud(5,(x,y,z),.40,i,'#a8a0a8',.4) for i,(x,y,z) in enumerate(((-.12,2.10,.74),(.12,1.70,.50),(-.12,1.28,.27),(.12,.72,.03)))]; TS=(.12,.54,.96,1.38); c=Cam(36)
    def u(t,k):
        n=(t-TS[0])/.42; i=math.floor(n); f=n-i; s=ss(f,.25,1.0); Y=2.62-.42*(i+s); z=max(0,(Y-1.19)/.40)*.24+.24*0; zc=lambda y: max(0,math.floor((y-1.19)/.40)+1)*.24 if y>1.19 else 0
        def foot(j):   # j-я ступня: стоит, потом переносится
            a=2.62-.42*j; b=a-.84; e=ss(f,.12,.98); return a,b,e
        g.root.location=(0,Y,z); hs=1.34; st_=[]
        for sd in(0,1):
            j=i if (i%2)==sd else i-1; mv=(i%2)!=sd
            y0=2.62-.42*j; y1=y0-.84
            yy=mix(y0,y1,ss(f,.10,.95)) if mv else y0; zz=mix(zc(y0),zc(y1),ss(f,.35,.95))+.13*math.sin(cl((f-.10)/.85)*pi) if mv else zc(y0); st_.append(((yy-Y)/hs,(zz-z)/hs))
        g.stand(ly=st_[0][0],lz=st_[0][1],ry=st_[1][0],rz=st_[1][1],hip=.74); g.L=V((-.30,-.06+.12*math.sin(n*pi),.78)); g.R=V((.30,-.06-.12*math.sin(n*pi),.78)); g.live(t,(0,-.5),.30,lean=.10,pitch=.14,k=.3,dz=-.02,side=.03*math.sin(n*pi)); legs(g,hip=.72); g.face(smile=-.8); [d(t-x) for d,x in zip(DU,TS)]; LW.data.energy=48*ss(t,.75,1.5)
        q=min([t-x for x in TS if t>=x] or [9]); e=.012*math.exp(-q*11)*math.sin(q*80)*(q<1); a=ss(t,.70,1.74); c.look((.42-.36*k+e,-.10-1.55*a,.42+.16*a+e),(0,mix(Y,1.5,a),mix(z+.22,1.62,a)),.05-.05*k)
    return u
@shot
def s_giant():
    P,C,b,L,N,K=cellarset(('me','ah','old','sch'),30); g=GNT(loc=(.0,-.62,0),yaw=pi,hands=('relax','relax'),line=.005); LL=L[1]; light('AREA',(-1.4,-2.2,1.7),20,'#ffb060',.5,(0,-.6,1.6)); RR=light('AREA',(1.5,1.6,2.0),30,'#ffb060',.4,(0,-.6,1.8)); c=Cam(24)
    def u(t,k):
        b(t); chat(P,t,None,(0,.55)); [handsrest(p) for p in P.values()]; [p.solve() for p in P.values()]; [p.face(smile=-1,open=.35,w=.7) for p in P.values()]; g.live(t,(0,-.4),.3,lean=.14,pitch=.34,k=.3,dz=0); g.solve(); legs(g); q=glide(k); s=.30*math.exp(-t*1.5)*math.sin(t*6); LL[0].rotation_euler=(0,s,0); c.look((.92-.35*q,-2.15-.20*q,.42+.06*q),(-.05,.35,1.18),-.09+.05*q)
    return u
@shot
def s_mumface():
    cellar(power=26); g=GNT(loc=(0,.5,0)); K=light('AREA',(-.8,-1.0,1.7),24,'#ffb868',.35,(0,.4,2.0)); R_=light('AREA',(1.1,1.4,2.2),42,'#7f9dff',.4,(0,.5,2.0)); R2=light('AREA',(-1.1,1.4,2.1),20,'#ff8a48',.4,(0,.5,2.0)); c=Cam(50)
    def u(t,k): g.live(t+.75,(.5-1.0*ss(t,.18,.42),-.32),.30,yaw=.12-.24*ss(t,.24,.6),lean=.10,pitch=.10,k=.25,dz=0,anger=.25); g.face(smile=-.7); q=glide(k); c.look((.16-.14*q,-1.55+.36*q,1.72+.05*q),(0,.34,1.97),-.03+.03*q)
    return u
@shot
def s_nodrink():
    sky('#140a08',.3); g=sofra((0,0,-.325),1.1,.30); floor(8,8,mat(tex='kilim',rough=.9),(0,0,-.34),.5); C={i:cup(i,None,(x,y,0),1.75,i==1) for i,x,y in((0,-.40,.05),(1,.27,-.20),(2,-.32,.50),(4,.36,.46))}; cu=cup(5,None,(0,.18,0),1.55); hd=bighand('c_gnts','#3a312a',(.10,.35),.7); ah=forearm('c_ahms','skin_m2',-1,'relax',1.0,spin=-1); light('AREA',(-.9,-.8,1.2),20,'#ffcf98',.3,(0,0,.1)); light('AREA',(.9,.8,1.1),30,'#ff8a48',.35,(0,0,.1)); light('AREA',(0,1.1,1.3),12,'#8fa8ff',.5,(0,0,.1)); st=Steam(lambda:V(cu.location)+V((0,0,.14)),3,.10,.26); s2=Steam(lambda:V((.27,-.20,.14)),2,.10,.22); c=Cam(42)
    def u(t,k):
        a=ss(t,.06,.34); p=ss(t,.36,.92); y=.18-.30*p; cu.location=(0,y,0); cu.rotation_euler=(0,0,-.5*p); hd.location=(.03,mix(.92,y+.50,a),mix(.26,.135,a)); hd.rotation_euler=(-pi/2+.10,0,.05); hd.scale=(.82,)*3; ah.location=(.47,-.42,.055+.004*math.sin(t*3)); ah.rotation_euler=(pi/2-.05,0,.62); st.u(t+1); s2.u(t+1.3); q=glide(k); c.look((-.30+.34*q,-1.20+.16*q,.80-.06*q),(.03,.06,.08),.05-.05*q)
    return u
@shot
def s_cups4():
    N,K,R_=wallclose((0,1,2,3,4)); SUN=light('SPOT',(-2.4,-2.6,3.4),0,'#ffe2b0',.10,(.0,.1,1.5),26,.12); V2=N[2]; b=beam(None,4.4,.55,(-2.4,-2.6,3.4),(0,0,0),.5,.10); tg=V((0,.1,1.5)); b[0].rotation_euler=(tg-V(b[0].location)).to_track_quat('-Y','Z').to_euler(); c=Cam(30)
    def u(t,k):
        d=ss(t,.10,.30)*(1-ss(t,.42,.80)); day=ss(t,.40,.85); gone=t>.36; hide(V2[2],gone); swing([n for n in N if n[0]!=2],t,.05,6,.4,1.0); swing([V2],t,.10,7,0,.5); K.data.energy=mix(26,12,day)*(1-.86*d); R_.data.energy=12*(1-.86*d)*(1-.4*day); SUN.data.energy=420*day; b[1].node_tree.nodes['AL'].inputs[1].default_value=.16*day
        q=ss(k)*.5+.5*glide(k); c.look((.36-.36*q,-2.75+1.20*q,1.52),(.02-.02*q,.1,1.48+.03*q),-.04+.04*q)
    return u
def vanish(who,drop,T_,cam0,cam1,tgt):
    P,C,b,L,N,K=cellarset(('me','ah')+((who,) if who=='sch' else ('sail','sch')),54,(0,1,3,4) if who=='sail' else (0,1,4)); x,y,a=SEAT[who]; o=empty((x,y,-3)); o.scale=(1.35,)*3 if drop=='glass' else (1,)*3; kind,mk=drop,None
    if drop=='band': R_=mat(tex='turb_r',rough=.9); IK(loft(srings([(0,.168,.158),(.03,.174,.166),(.085,.160,.150),(.125,.10,.10),(.137,.02,.02)],3),R_,o,seg=28)); IK(sph(.030,(.150,.075,.02),R_,o,seg=10),.004); [IK(prism([(0,0),(.045,-.02),(.10,-.09),(.05,-.09)],.01,R_,o,(.150,.09,.02),(0,0,.5+q)),.004) for q in(0,.6)]; torus(.03,.005,(-.10,-.20,.01),GOLD(.2),o)
    else: g_=mat('#17100d',rough=.4); [IK(torus(.072,.0105,(s*.078,0,.01),g_,o),.003) for s in(-1,1)]; [disc(.070,(s*.078,0,.01),mat('#cfe6f2',rough=.05,alpha=.55,spec=1),o).__setattr__('rotation_euler',(-pi/2,0,0)) for s in(-1,1)]; tube([(-.008,0,.012),(.008,0,.012)],.006,g_,o); [tube([(s*.150,0,.012),(s*.158,.10,.03),(s*.150,.17,.05)],.005,g_,o) for s in(-1,1)]
    PF=dustcloud(9,(x,y-.05,.62),.62,4,'#d8c8b0',.42); d_=V((x,y-.62,0)).normalized(); LX,LY=d_.x*.30,.62+d_.y*.30; c=Cam(30)
    def u(t,k):
        b(t); g=t>=T_; chat({n:p for n,p in P.items()},t,None,(0,-.1)); [handsrest(p) for p in P.values()]; sg=1 if x>0 else 0
        for n in('me','ah'): p=P[n]; e=ss(t,T_+.06,T_+.26); p.live(t,(mix(0,.85*(1 if n=='me' else -1),e),-.1+.1*e),.10-.12*e*(n=='me'),yaw=mix(0,(.42 if n=='me' else -.35)*(.6 if who=='sail' else (1 if n=='me' else .4)),e),brow=.9*e,k=.4,dz=p.sitz,blink=False); p.face(smile=-.8,open=.3*e if n=='me' else 0,w=.8)
        [p.solve() for p in P.values()]; hide(P[who].root,g); hide(C[who],g); q=t-T_; z0=1.05; tl=.332 if drop=='band' else .345; z=max(tl,z0-4.9*q*q) if q>0 else -3; B=math.sqrt((z0-tl)/4.9); bb=.05*abs(math.sin((q-B)*13))*math.exp(-(q-B)*8) if q>B else 0; o.location=(LX,LY,(z+bb) if q>0 else -3); o.rotation_euler=(.10+(.5*(1-cl(q/B))),.0,.3*cl(q/B)+a); PF(q*1.25 if q>0 else -1); w=glide(k); c.look(mix(cam0,cam1,w),tgt,.03-.03*w)
    return u
@shot
def s_three(): return vanish('sail','band',.18,(.55,-2.55,1.30),(.25,-1.95,1.18),(0,.95,.72))
@shot
def s_two_(): return vanish('sch','glass',.16,(-.55,-2.45,1.30),(-.20,-1.85,1.16),(.18,.85,.70))
def duoset(ha='relax'):
    L=cellar(power=40); kilim(3.0,2.8,(0,.65,.008)); g=sofra((0,.35,0),.50,.30); m=ME(hands=('relax','relax')); a=AHM(hands=(ha,'relax')); seat(m,-.46,.95,.36); seat(a,.46,.95,-.36); [cushion((x,y,0),cc,.36) for x,y,cc in((-.46,.95,'#8a2a24'),(.46,.95,'#2f6a4c'))]; c0=cup(0,None,(-.22,.22,.325),1.45,False); c1=cup(1,None,(.24,.22,.325),1.45,True); return L,m,a,c0,c1
@shot
def s_pair():
    L,m,a,c0,c1=duoset(); N=nailwall((),x0=0,y=2.17,z=1.78,dx=.27,s=1.4); st=Steam(lambda:(.24,.22,.45),3,.10,.24); light('AREA',(-1.0,-1.6,1.9),34,'#ffd0a0',.6,(0,.9,.8)); light('AREA',(1.6,1.6,1.9),26,'#ff8a48',.5,(0,.9,.8)); light('AREA',(-1.6,1.7,1.9),24,'#7f9dff',.5,(0,.9,.9)); c=Cam(37)
    def u(t,k):
        s=.16*math.sin(t*2.6); [setattr(l[0],'rotation_euler',(0,s,0)) for l in L]; st.u(t+1); r=ss(t,.55,1.05); handsrest(m); handsrest(a); m.live(t,(.55*ss(t,.2,.5),-.25+.3*ss(t,.2,.5)),.05,yaw=.20*ss(t,.25,.7),brow=1.1,k=.5,dz=m.sitz,blink=False); m.face(smile=-1,w=.85); a.live(t,(-.55,-.05),.26,yaw=-.25-.10*r,k=.4,dz=a.sitz,lean=.02); a.face(smile=.35); wh(a,0,mix((.26,.55,.42),(-.20,.82,.72),r)); a.eh[0]=V((-.5,.4,-.8)); a.solve(); q=ss(k)*.4+.6*glide(k); c.look((-.42+.46*q,-1.85+.35*q,1.12-.10*q),(.0,.85,.86),.03-.03*q)
    return u
@shot
def s_nod():
    L,m,a,c0,c1=duoset('point'); g=GNT(hands=('fist','fist')); seat(g,.18,1.62,.0); g.root.location=(.02,1.70,0); light('AREA',(-1.1,-1.4,1.7),26,'#ffd0a0',.5,(0,.7,.8)); light('AREA',(1.6,1.6,1.9),16,'#ff8a48',.5,(0,1.2,.9)); m.root.location=(-.62,.42,0); a.root.location=(.60,.46,0); m.root.rotation_euler=(0,0,.9); a.root.rotation_euler=(0,0,-.75); c0.location=(-.26,.18,.325); c1.location=(.26,.20,.325); KG=light('SPOT',(0,.2,2.3),60,'#ffb060',.1,(0,1.7,.8),34,.6); c=Cam(29)
    def u(t,k):
        handsrest(m); handsrest(a); q=ss(t,.10,.42); n=.16*max(0,math.sin(cl((t-.62)/.55)*2*pi)); a.live(t,(mix(-.7,.75,ss(t,.34,.52)),0),.30,yaw=mix(-.35,.62,ss(t,.36,.66)),pitch=n,k=.3,dz=a.sitz,lean=.05); a.face(smile=-.25); wh(a,0,mix((.36,.12,.42),(.26,.92,.90),ss(t,.42,.74))); a.eh[0]=V((-.7,.1,-.6)); a.solve()
        m.live(t,(mix(.6,.9,ss(t,.62,.85)),.05),.0,yaw=mix(.10,.72,ss(t,.66,.98)),brow=1.0,k=.4,dz=m.sitz,blink=False); m.face(smile=-1,open=.25*ss(t,.8,1.0),w=.8); g.L=V((-.24,-.34,.72)); g.R=V((.24,-.34,.72)); g.live(t,(0,-.35),.42,pitch=.10,k=.25,dz=g.sitz); g.face(smile=-.7); w=ss(k)*.4+.6*k; c.look((.30-.32*w,-1.90+.50*w,1.20+.06*w),(.0,1.0,.84+.10*w),-.04+.04*w)
    return u
@shot
def s_itshim():
    cellar(power=9,lamps=((-1.6,.2),(1.7,.0))); g=GNT(hands=('fist','fist')); seat(g,0,1.55,0); K=light('SPOT',(.35,-.6,.35),70,'#ff9a50',.06,(0,1.5,1.25),30,.6); light('AREA',(-1.2,1.9,1.9),20,'#7f9dff',.4,(0,1.5,1.3)); light('AREA',(1.2,1.9,1.9),14,'#ff5a30',.4,(0,1.5,1.3)); E=light('AREA',(0,.55,1.35),0,'#fff0d0',.12,(0,1.4,1.42)); c=Cam(40)
    def u(t,k):
        e=ss(t,.40,.58); g.L=V((-.24,-.34,.72)); g.R=V((.24,-.34,.72)); g.live(t,(0,-.5*(1-e)+.0),mix(.55,.16,e),pitch=mix(.20,-.03,e),k=.15,dz=g.sitz,anger=.7*e,blink=False); g.face(smile=-.9); E.data.energy=2.2*e; q=1-(1-cl(k/.62))**2.6; c.look((.12*(1-q),-1.15+1.62*q+.10*k,1.08+.20*q),(0,1.5,1.25+.08*q),.10*(1-q)-.02*k)
    return u
# ================================================================ НОЧЬ, ПОГОНЯ
def olm(): return olamp(None,(0,0,0),60,1.0)
def carry(p,ln,L,b=0,sw=0,pw=60,t=0,h=.98):   # фонарь в правой (от зрителя) руке
    p.R=V((.32,-.32,h)); p.eh[1]=V((.8,.3,-.5)); p.solve(); w=Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@(Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)@V((.33,-.36,h-.28))*p.root.scale.x)+V(p.root.location); ln.location=w; ln.rotation_euler=(sw,sw*.5,0); L.data.energy=pw*(1+.10*nz(t*8))
def gwalk(g,t,y,sp=1.15,x=0,amp=.24,look=(0,0),ph=0):
    g.root.location=(x,y,0); b=g.walk(t*sp+ph,amp,arms=False); q=(t*sp+ph)*2*pi; g.L=V((-.33,-.10-.14*math.sin(q),.78)); g.R=V((.33,-.10+.14*math.sin(q),.78)); g.eh=[V((-.8,.5,-.3)),V((.8,.5,-.3))]; g.live(t,look,.22,dz=b,k=.3,lean=.05,side=.03*math.sin(q),anger=.4); legs(g); g.face(smile=-.8); return b
@shot
def s_nightst():
    C,Hs=alley(-9,8,1.9,1,130,True,True,1.5); nightsky(.95,'#34488a','#0a1028'); moonlight(1.6,(5,8,-3)); m=ME(hands=('relax','hold')); ln,LP,LL=olm(); g=GNT(line=.007); pupshadow('#0c0a10')(g.root); BK=light('SPOT',(0,17.5,3.6),2600,'#ffb060',.3,(0,6,1.2),40,.6); BG=plane(8,8,(0,19,3.2),emat('#ffb468',.9,.6,tex='glow',alphatex=True)); BG.visible_shadow=False; KF=light('AREA',(-.8,-2,1.9),26,'#ffc890',.4,(0,0,1.4)); c=Cam(34)
    def u(t,k):
        y=1.1-1.05*t; m.root.location=(-.12,y,0); b=m.walk(t*1.45,.18,arms=False); m.L=V((-.27,-.06+.1*math.sin(t*9),.74)); s_=ss(t,.92,1.15); m.live(t,(mix(.2*math.sin(t*3),.9,s_),0),.05-.15*s_,yaw=.35*s_,brow=1.2*s_,k=.4,dz=b,blink=t<.8); m.face(smile=-.5,open=.2*s_,w=.8); carry(m,ln,LL,b,.12*math.sin(t*9),60,t); KF.location=(-.9,y-1.9,1.9); aimL(KF,(-.1,y,1.35))
        x=mix(3.4,.62,eo(t,.45,1.25)); gy=9.5-1.0*t; gwalk(g,t,gy,1.1,x); g.root.rotation_euler=(0,0,-1.2*(1-ss(t,.8,1.35))); q=ss(k)*.35+.65*k; c.look((-.35+.30*q,y-2.35+.15*q,1.10+.12*q),(.10,y+1.2,1.36),.03-.03*q)
    return u
@shot
def s_follow():
    C,Hs=alley(-6,7,1.9,3,40,True,True,1.2); nightsky(.9,'#34488a','#0a1028'); moonlight(1.2,(5,8,-3)); g=GNT(hands=('fist','fist')); g_,P_,LMP=olamp(None,(.0,3.35,3.35),420,1.9); tube([(-1.9,3.35,3.9),(1.9,3.35,3.9)],.02,mat('#1c1b20')); BK=light('AREA',(0,8.5,3.2),260,'#7f9dff',1.0,(0,3,1.2)); LF=light('AREA',(-.9,-1.6,.8),0,'#ffb060',.5,(0,1,1.6)); DU=[dustcloud(4,(x,y,.04),.36,i,'#8a90a8',.35) for i,(x,y) in enumerate(((-.14,3.5),(.14,2.75),(-.14,2.0),(.14,1.3)))]; c=Cam(30); SP=1.30
    def u(t,k):
        y=3.9-1.95*t; b=gwalk(g,t,y,SP,0,.30,(0,0),.1); fl=1-.75*max(0,nz(t*17,3))*(t<.5); LMP.data.energy=420*fl; P_.node_tree.nodes['EM'].inputs[1].default_value=2.6*fl; LF.data.energy=40*ss(t,.4,1.0); [d(t-.10-.385*i) for i,d in enumerate(DU)]
        e=.018*math.exp(-((t-.10)%.385)*12)*math.sin(((t-.10)%.385)*80)*(t>.10); q=ss(k)*.4+.6*k; c.look((.48-.42*q+e,-1.35+.10*q,.28+.10*q+e),(0,y-.4*q,1.46+.18*q),-.06+.06*q)
    return u
@shot
def s_run1():
    C,Hs=alley(-9,8,1.8,0,150,True,True,1.6); nightsky(.95,'#34488a','#0a1028'); moonlight(1.6,(5,8,-3)); m=ME(hands=('open','hold')); ln,LP,LL=olm(); g=GNT(hands=('open','open'),line=.007); KF=light('AREA',(-.8,-2,1.7),40,'#ffc890',.5); BK=light('AREA',(0,8,3),300,'#7f9dff',1,(0,2,1.2)); c=Cam(28)
    def u(t,k):
        y=1.6-3.9*t; ph=t*2.5+.1; m.root.location=(-.15,y,0); runlive(m,t,ph,.24,(0,.05),brow=1.5,blink=False); m.face(smile=-.8,open=.45,w=.9); carry(m,ln,LL,0,.4*math.sin(ph*4*pi),60,t,1.05); KF.location=(-.9,y-2,1.8); aimL(KF,(0,y,1.3)); gy=y+2.5-.5*t; pg=t*1.9+.3; g.root.location=(.35,gy,0); runlive(g,t,pg,.20,(0,-.1),amp=.36); g.L=V((-.24,-.44-.08*math.sin(pg*2*pi),1.18)); g.R=V((.24,-.44+.08*math.sin(pg*2*pi),1.18)); g.solve(); legs(g,hip=.72); g.face(smile=-1,open=.2)
        q=glide(k); c.look((.40-.55*q,y-2.35+.25*q,.72+.16*q),(.05,y+.6,1.30),-.08+.10*q)
    return u
def roofset(mp=(-16,80,34),ms=((-30,85,2,1.0),(26,100,4,1.2)),k=1.0,z=-4,xs=(-4,5),ys=(-3,12),skip=lambda x,y:abs(x)<4.2):
    MQ=nightcity(z,mp,ms,k); ML_=light('SUN',(0,0,30),2.3,'#a4bcff',.04,(5,6,-5)); D_=domefield(3,xs,ys,z=z-.3,skip=skip); return D_
def guardlights(P): return [light('POINT',p,160,'#ff8a30',.3) for p in P]
@shot
def s_roofs():
    roofset((-9,95,40)); ridge(34,3.0,1.7,.42,(0,8,0)); m=ME(hands=('open','hold')); ln,LP,LL=olm(); g=GNT(hands=('open','open'),line=.007); KF=light('AREA',(1.6,-2,1.8),46,'#ffc890',.6); RB=light('AREA',(-2.0,4,2.5),160,'#9ab8ff',.8); [ginst(group(gull(.8)[0]),(x,y,z),(0,0,a)) for x,y,z,a in((5,20,4,1),(-7,26,6,2))]; c=Cam(27)
    def u(t,k):
        y=7.4-4.1*t; ph=t*2.45; m.root.location=(0,y,.0); runlive(m,t,ph,.22,(0,-.25),brow=1.4,blink=False); m.L=V((-.42,-.10,1.16+.08*math.sin(ph*2*pi))); m.face(smile=-.8,open=.4,w=.9); carry(m,ln,LL,0,.4*math.sin(ph*4*pi),60,t,1.10); gy=y+3.1-.4*t; pg=t*1.9+.2; g.root.location=(0,gy,0); runlive(g,t,pg,.20,(0,-.1)); g.L=V((-.24,-.44,1.18)); g.R=V((.24,-.44,1.12)); g.solve(); legs(g,hip=.72); KF.location=(1.6,y-2,1.9); aimL(KF,(0,y,1.2)); RB.location=(-1.8,y+2.5,2.6); aimL(RB,(0,y,1.2)); q=ss(k)*.3+.7*k; c.look((3.0-1.9*q,y-4.3+.7*q,.10+1.25*q),(-.35+.3*q,y+2.0,1.70-.15*q),.10-.10*q)
    return u
@shot
def s_run2():
    nightsky(1.05,'#3a5298','#0a1028'); moon((-40,.9,9.5),7.2,pi/2); light('SUN',(0,0,30),1.6,'#a4bcff',.04,(8,0,-3)); ridge(40,3.0,1.7,.42,(0,0,0),0); D_=domefield(5,(-7,-1),(-4,5),z=-4.2); MQ=mosque(1,.5); ginst(MQ,(-62,26,-8),(0,0,.4),1.1); ginst(MQ,(-60,-32,-8),(0,0,-.3),1.0); m=ME(hands=('open','hold'),line=.007); ln,LP,LL=olm(); g=GNT(hands=('open','open'),line=.008); c=Cam(33); KL=light('AREA',(4,0,2.4),70,'#8fa4e8',1.2)
    def u(t,k):
        y=1.6-4.2*t; ph=t*2.5+.3; m.root.location=(0,y,0); runlive(m,t,ph,.26,(0,0),brow=1.4,blink=False); m.face(smile=-.8,open=.45); carry(m,ln,LL,0,.4*math.sin(ph*4*pi),60,t,1.08); gy=y+2.05-.35*t; pg=t*1.95+.1; g.root.location=(0,gy,0); runlive(g,t,pg,.22,(0,0)); g.L=V((-.22,-.50,1.20)); g.R=V((.22,-.46,1.12)); g.solve(); legs(g,hip=.72); KL.location=(4,y,2.4); aimL(KL,(0,y+.8,1.2)); q=k; c.look((6.6-.5*q,y+.95-.3*q,.55+.25*q),(0,y+.85,1.42),.03-.05*q)
    return u
@shot
def s_jump():
    nightsky(1.05,'#3a5298','#0a1028'); moon((2.2,26,15.5),4.6); light('SUN',(0,0,30),1.5,'#a4bcff',.04,(3,5,-4)); C=[ohouse(k,e=1.8) for k in range(4)]
    for i in range(3): ginst(C[i],(-5.0,1.5+5.3*i,-6.6),(0,0,pi/2),1.0); ginst(C[(i+2)%4],(5.0,1.5+5.3*i,-6.6),(0,0,-pi/2),1.0)
    m=ME(hands=('open','hold')); ln,LP,LL=olm(); g=GNT(hands=('open','open'),line=.007); KF=light('AREA',(0,-2.2,-2.6),60,'#ffb878',1.2,(0,1,.8)); UL=light('AREA',(0,.5,-3.6),50,'#ff9a48',.8,(0,1.0,1)); T_=[(IK(box((.24,.34,.05),(0,0,-20),mat(tex='rooft',rough=.9),.01),.008),i) for i in range(9)]; c=Cam(30)
    def u(t,k):
        q=cl((t-.02)/.80); x=-2.0+4.1*q; z=.20+1.25*4*q*(1-q)*.72; m.root.location=(x,1.6,z); m.root.rotation_euler=(0,0,pi/2-.35); r=math.sin(q*pi); runlive(m,t*.5,.10+q*.55,.20,(0,-.2*r),brow=1.6,blink=False); m.L=V((-.46,-.10,1.35+.12*r)); m.face(smile=-1,open=.5,w=.9); carry(m,ln,LL,0,.7*r,60,t,1.25)
        gq=cl((t-.36)/.80); g.root.location=(-3.4+4.1*gq,1.9,.10+1.0*4*gq*(1-gq)*.72 if t>.36 else .10); g.root.rotation_euler=(0,0,pi/2-.35); runlive(g,t*.6,.15+gq*.5+min(t,.36)*.6,.24,(0,-.3)); g.L=V((-.30,-.50,1.25)); g.R=V((.30,-.50,1.2)); g.solve(); legs(g,hip=.72); g.face(smile=-1,open=.3)
        for o,i in T_: v=t-.06-.02*i; a=i*1.3; o.location=(-2.15+.5*v+.12*(i%3),1.5+.18*(i%4)-.2,.10+.5*v-4.9*v*v) if v>0 else (0,0,-20); o.rotation_euler=(a+v*(5+i),v*4,a)
        w=glide(k); c.look((.55-.45*w,-3.7+.3*w,-3.3+.25*w),(mix(-.35,.55,k),1.6,.85),-.05+.08*w)
    return u
@shot
def s_run3():
    roofset((12,95,38),((-34,90,2,1.1),(30,105,4,1.0)),1.0,-1.8,(-4,5),(-2,12),lambda x,y:abs(x)<2.2); ridge(34,2.6,1.2,.55,(0,10,0)); m=ME(hands=('open','hold')); ln,LP,LL=olm(); g=GNT(hands=('open','open'),line=.006); KF=light('AREA',(-1.6,-2,1.8),50,'#ffc890',.6); RB=light('AREA',(2.0,4,2.5),160,'#9ab8ff',.8); DU=dustcloud(8,(0,3.0,.15),1.0,3,'#c08a6a',.45); T_=[(IK(box((.24,.34,.05),(0,0,-20),mat(tex='rooft',rough=.9),.01),.008),i) for i in range(14)]; c=Cam(29); th=.24
    def u(t,k):
        y=1.7-4.1*t; ph=t*2.5+.2; m.root.location=(-.05,y,0); s_=ss(t,.20,.34)*(1-ss(t,.6,.8)); runlive(m,t,ph,.24,(.6*s_,0),yaw=.55*s_,brow=1.6,blink=False); m.L=V((-.40,-.12,1.12)); m.face(smile=-1,open=.5,w=.9); carry(m,ln,LL,0,.4*math.sin(ph*4*pi),60,t,1.08); KF.location=(-1.5,y-2,1.9); aimL(KF,(0,y,1.3)); RB.location=(1.8,y+3,2.6); aimL(RB,(0,y+1.2,1.3))
        a=cl(t/th); gy=mix(5.2,3.1,a)-2.9*max(0,t-th); gz=2.1*(1-a**2.0); cr=math.exp(-max(0,t-th)*8)*cl((t-th)/.07); pg=.1+1.9*max(0,t-th); g.root.location=(.12,gy,gz-.10*cr); runlive(g,t,pg if t>=th else .1,.20+.12*cr,(0,-.1),pose=dict(hip=.70),w=.0); g.L=V((-.34,-.46,1.15+.25*(1-a))); g.R=V((.34,-.46,1.15+.25*(1-a))); g.solve(); legs(g,hip=.72); g.face(smile=-1,open=.35); DU(t-th)
        for o,i in T_: v=t-th; an=i*.45; o.location=(.12+(.25+1.7*v)*math.cos(an),3.05+(.25+1.4*v)*math.sin(an),.05+(1.6+.25*(i%4))*v-4.9*v*v) if v>0 else (0,0,-20); o.rotation_euler=(an+v*(6+i%5),v*5,an)
        e=shk(t,th,.035,8); q=glide(k); c.look((.60-.65*q+e,y-2.55+.30*q,.80+.30*q+e),(.02,y+1.0,1.28),.07-.08*q)
    return u
@shot
def s_dead():
    nightsky(1.0,'#34488a','#0a1028'); light('SUN',(0,0,30),2.2,'#a4bcff',.04,(-3,5,-5)); ridge(14,2.6,1.2,.55,(0,-7.0,0)); W=water('sea',(.02,.05,.09),.10,.5,.5); fl=floor(120,120,W,(0,50,-9),1); C=[ohouse(k,e=1.8) for k in range(4)]; [ginst(C[i%4],(x,y,-9),(0,0,a),1.0) for i,(x,y,a) in enumerate(((-6.2,4,pi/2),(6.2,3,-pi/2),(-7,10,pi/2),(6.6,9,-pi/2)))]; B=ginst(boat(False),(.4,7.5,-8.9),(0,0,.5),1.1); LB=light('POINT',(.4,7.2,-7.6),240,'#ff9a40',.2); sph(.13,(.4,7.2,-7.7),emat('#ffc060',14)); m=ME(yaw=pi,hands=('open','hold')); ln,LP,LL=olm(); KF=light('AREA',(-1.6,-3,2.2),50,'#ffc890',.6,(0,-.4,1.1)); T_=[(IK(box((.24,.34,.05),(0,0,-20),mat(tex='rooft',rough=.9),.01),.008),i) for i in range(6)]; c=Cam(30)
    def u(t,k):
        flow(W,t,(.1,-.4,.3)); a=eo(t,0,.30); y=-1.25+1.0*a; w=math.exp(-max(0,t-.22)*2.6)*(t>.18); s=math.sin((t-.2)*17); m.root.location=(0,y,0); m.stand(ly=.10,ry=-.14,hip=.70); m.live(t,(0,-.6),-.1,lean=.34*ss(t,.18,.34)*(1-.55*ss(t,.45,.8))+.05*w*s,k=.3,brow=1.6,blink=False,dz=-.05,pitch=.15); m.L=V((-.50,-.05+.18*w*s,1.32-.16*w*s)); m.R=V((.48,-.10-.18*w*s,1.30+.16*w*s)); m.eh=[V((-.3,.6,-.8)),V((.3,.6,-.8))]; m.solve(); h=Matrix.Rotation(pi,3,'Z')@(Matrix.LocRotScale(m.body.location,m.body.rotation_euler,None)@V(m.R))+V(m.root.location); ln.location=h+V((0,.05,-.28)); ln.rotation_euler=(.5*w*s,.3*w,0); LL.data.energy=60
        for o,i in T_: v=t-.24-.03*i; o.location=(-.3+.12*i,.12+.7*v,.0+.3*v-4.9*v*v) if v>0 else (0,0,-20); o.rotation_euler=(v*(6+i),v*5,i)
        q=glide(k); c.look((.75-.55*q,-2.35+.55*q,2.55+.30*q),(.03,1.0+.6*q,-.55-.9*q),-.06+.05*q)
    return u
def edgeset(mp=(-6,60,20)):   # край крыши, белёная стенка-надстройка, труба
    roofset(mp,((-26,85,2,1.0),(24,95,4,1.1)),1.0,-3.4,(-4,5),(2,12),lambda x,y:False); IK(box((7,3.2,.3),(0,.4,-.15),mat(tex='stoneq',rough=.9,bump=.3),.02,uv=.5),.012); IK(box((7,.25,.42),(0,2.05,.20),mat(tex='sand',rough=.95),.02,uv=.5),.012)
@shot
def s_grab():
    edgeset((4,70,22)); m=ME(loc=(0,.9,0),yaw=pi,hands=('open','open')); H_=[bighand('c_gnts','#3a312a',(.35,.75),1.25),bighand('c_gnts','#3a312a',(.35,.75),1.25)]; H_[1].scale=(-1.35,1.35,1.35); H_[0].scale=(1.35,)*3; K=light('AREA',(-1.3,-1.2,2.3),60,'#ffc890',.5,(0,.9,1.4)); RB=light('AREA',(1.6,2.4,2.4),90,'#9ab8ff',.6,(0,.9,1.4)); c=Cam(37); th=.55
    def u(t,k):
        r=ss(t,.04,.34); m.root.rotation_euler=(0,0,pi*(1-r)); a=ei(cl((t-.28)/(th-.28))); q=t-th; j=math.exp(-max(0,q)*7)*(q>0); up=.10*ss(t,th,th+.18); m.root.location=(0,.9-.10*r,up); m.stand(ly=-.03*up*10,lz=0,hip=.74); m.L=mix(V((-.40,-.10,1.05)),V((-.30,-.34,1.40)),ss(t,.30,.48)); m.R=mix(V((.40,-.10,1.05)),V((.30,-.34,1.40)),ss(t,.30,.48)); m.eh=[V((-.9,.3,-.5)),V((.9,.3,-.5))]; m.live(t,(0,.15+.25*r),-.15*r,brow=1.6*r,k=.3,dz=.0,blink=False,lean=-.03*r,pitch=-.05*r,side=.05*j*math.sin(q*30)); m.face(smile=-1,open=.55*ss(t,.32,.5),w=.95)
        for i,(h,s) in enumerate(zip(H_,(-1,1))): h.location=(mix(s*.80,s*.315,a),mix(-1.5,.60-.02*ss(t,th,th+.2),a),mix(1.75,1.15+up,a)); h.rotation_euler=(mix(-1.0,-1.62,a),0,mix(-s*.40,-s*.12,a)); h.scale=(1.2*(1 if s<0 else -1),1.2,1.2)
        K.data.energy=60*(1-.6*ss(t,.26,.5)); e=shk(t,th,.03,8); w=glide(k); c.look((.18-.18*w+e,-1.55+.34*w,1.62-.02*w+e),(0,.9,1.40+.5*up),.05-.05*w)
    return u
@shot
def s_mouth():
    edgeset((-5,60,17)); m=ME(loc=(0,.5,0),hands=('relax','relax')); g=GNT(loc=(.13,.92,-.36),yaw=-.05); hd=bighand('c_gnts','#3a312a',(.10,.28),.85); hd.scale=(.80,)*3; K=light('AREA',(-1.0,-1.0,1.5),26,'#ffb878',.35,(0,.4,1.5)); RB=light('AREA',(1.3,1.8,2.2),80,'#9ab8ff',.5,(0,.6,1.6)); R2=light('AREA',(-1.3,1.7,2.0),40,'#9ab8ff',.5,(0,.6,1.6)); UP=light('AREA',(.3,-1.4,.1),0,'#ff8a30',.5,(0,.5,1.6)); c=Cam(44)
    def u(t,k):
        a=eo(t,0,.13); j=math.exp(-max(0,t-.13)*9)*math.sin(max(0,t-.13)*40)*.02; hd.location=(mix(-.75,-.125,a),mix(.10,.300,a),mix(1.06,1.338,a)); hd.rotation_euler=(0,-pi/2+.12*(1-a)+.04,.08); lk=ss(t,.50,.68); m.live(t,(.75*(1-ss(t,.34,.46)),mix(.5,-.45,lk)),-.18,brow=1.7-.4*lk,k=.3,dz=j-.02,blink=False,yaw=.03,pitch=.10*lk); m.face(open=0); m.L=V((-.20,-.24,1.18)); m.R=V((.13,-.30,1.24)); m.solve(); g.live(t,(mix(-.15,-.3,lk),-.55),.22,pitch=.26+.04*lk,yaw=-.05,k=.25,dz=0,lean=.05); g.face(smile=-.55); UP.data.energy=22*ss(t,.6,1.1)*(1+.25*nz(t*7)); q=glide(k); c.look((-.26+.26*q+j,-1.42+.24*q,1.60),(.06,.5,1.615),.05-.05*q)
    return u
@shot
def s_guards():
    C,Hs=alley(-4,6,1.75,2,0,False,True,1.5); nightsky(.9,'#34488a','#0a1028'); moonlight(1.0,(4,6,-6)); J=[JAN(i,line=.008,hands=('relax','hold')) for i in range(3)]; G=[]
    def tor(p): f=empty((0,0,0),p.body); IK(cyl(.026,.8,(0,0,.1),mat(tex='wood_dark',rough=.8),f),.006); IK(cyl(.055,.14,(0,0,.52),mat('#2a2220',rough=.8),f,r2=.07),.006); F=Fire([(0,0,.54,.42,.62)],8); F.P[0]; fo=[o for o in bpy.data.objects if o.name.startswith('pl') and o.data.materials and o.data.materials[0]==F.P[0][0]][0]; fo.parent=f; l=light('POINT',(0,-.05,.85),240,'#ff8a30',.15,parent=f); return f,F,fo,l
    TT=[tor(p) for p in J]; W=mat(tex='rooft',rough=.9); IK(box((6,.5,.4),(0,-4.55,6.2),mat(tex='sand',rough=.95),.03,uv=.5),.02); h1=ME(loc=(-.36,-4.95,5.12),yaw=pi,hands=('open','open'),line=.006); g1=GNT(loc=(.40,-5.0,4.70),yaw=pi,line=.005,hands=('open','open')); light('AREA',(-1.5,-6.5,8.6),60,'#8fa8ff',.6,(0,-5,6.6)); FU=light('AREA',(0,-3.0,5.2),20,'#ff9040',.8,(0,-5,6.4)); c=Cam(32)
    def u(t,k):
        for i,(p,(f,F,fo,l)) in enumerate(zip(J,TT)):
            x=(-.55,.55,0)[i]; y=5.2+(0,.5,1.9)[i]-1.55*t; p.root.location=(x,y,0); b=p.walk(t*1.7+.5*i,.22,arms=False); p.L=V((-.27,-.06+.1*math.sin(t*10+i),.74)); p.R=V((.34,-.34,1.12)); p.eh[1]=V((.8,.3,-.6)); p.live(t,(.8*math.sin(t*2.4+i*2),.15),.1,yaw=.55*math.sin(t*2.2+i*2),k=.3,dz=b); f.location=(.34,-.38,1.16); f.rotation_euler=(.18+.05*math.sin(t*6+i),0,0); F.u(t+i); l.data.energy=240*(1+.2*nz(t*8,i)); cm=c.o.location; wf=V((x+.34,y-.38,1.9)); d=V(cm)-wf; fo.rotation_euler=(-.55,0,0)
        h1.live(t,(0,-.5),.0,lean=.22,dz=0,k=.4,pitch=.1); h1.L=V((-.24,-.42,1.13)); h1.R=V((.24,-.42,1.13)); h1.solve(); g1.live(t,(0,-.5),.2,lean=.20,dz=0,k=.3,pitch=.15); g1.L=V((-.24,-.40,1.12)); g1.R=V((.24,-.40,1.12)); g1.solve(); q=ss(k)*.4+.6*k; c.look((.25-.25*q,-7.1+.25*q,8.6+.05*q),(.0,1.6-.8*q,2.0),.04-.04*q)
    return u
@shot
def s_mute():
    edgeset((-6,60,18)); g=GNT(loc=(0,.7,-.34),yaw=.0,hands=('relax','point')); g.hoodm; K=light('AREA',(-1.0,-1.2,1.5),34,'#ffb878',.4,(0,.5,1.6)); RB=light('AREA',(1.3,1.9,2.2),80,'#9ab8ff',.5,(0,.6,1.6)); R2=light('AREA',(-1.4,1.8,2.0),50,'#9ab8ff',.5,(0,.6,1.6)); c=Cam(44)
    def u(t,k):
        r=ss(t,.10,.46)*(1-ss(t,1.80,2.12)); op=ss(t,1.02,1.24)*(1-ss(t,1.72,1.95)); sh=.26*math.sin(cl((t-.34)/.72)*2*pi*1.5)*ss(t,.30,.42)*(1-ss(t,.98,1.10)); g.L=V((-.27,-.06,.80)); g.R=mix(V((.30,-.10,.78)),V((.10,-.30,1.29)),r); g.eh[1]=V((.9,.3,-.5)); g.live(t,(0,-.12),.10,yaw=sh,brow=1.15+.4*op,anger=-.7,k=.3,dz=0,pitch=.04-.08*op,blink=True); g.face(smile=-.5,open=.62*op,w=1.05); q=ss(k)*.35+.65*glide(k); c.look((-.34+.36*q,-1.36+.44*q,1.60+.05*q),(.0,.55,1.65),.04-.04*q)
    return u
# ---------------- память немого: двор
def memory(back=True): B=niche(back); light('AREA',(0,.6,4.2),150,'#ffc890',1.6,(0,2.8,1.8)); [light('AREA',(s*1.6,-.6,2.6),80,'#ffd8a0',.7,(0,1.6,1.2)) for s in(-1,1)]; return B
@shot
def s_palace():
    B=memory(); p=AHM(True); p.root.location=(0,2.02,.52); crossleg(p); pupshadow('#120c0e')(p.head) ; g=GNT(court=True,hands=('hold','hold')); tr,_=tray(None,(0,0,0)) if isinstance(tray(None,(0,0,-9)),tuple) else (tray(None,(0,0,0)),None); cu=cup(5,tr,(0,0,.03),1.7); J=[JAN(i,loc=(s*1.35,.55,0),yaw=s*-.95) for i,s in enumerate((-1,1))]; c=Cam(32)
    def u(t,k):
        [b(t) for b in B]; handsrest(p); p.live(t,(0,0),.3,k=.2,dz=p.sitz); y=-.9+.95*ss(t,0,1.1); g.root.rotation_euler=(0,0,pi-.35); g.root.location=(.42,y,0); b=g.walk(t*1.3,.14*(1-ss(t,.9,1.1)),arms=False); g.L=V((-.17,-.40,1.02)); g.R=V((.17,-.40,1.02)); g.live(t,(0,-.4),.4,dz=b,k=.2,lean=.10*ss(t,.6,1.2),pitch=.2); legs(g); g.solve(); w=Matrix.Rotation(g.root.rotation_euler.z,3,'Z')@((Matrix.LocRotScale(g.body.location,g.body.rotation_euler,None)@V((0,-.46,1.03)))*1.34)+V(g.root.location); tr.location=w; [j.live(t,(0,0),.2,k=.3,dz=0) for j in J]; q=ss(k)*.4+.6*k; c.look((-.75+.45*q,-3.7+1.0*q,1.35+.10*q),(.10,1.2,1.42),.02-.02*q)
    return u
@shot
def s_knows():
    B=memory(False); light('AREA',(0,-3.2,4.4),200,'#e8a860',1.6,(0,-5.4,1.6)); W=mat(tex='tiles_ch',rough=.5,tint='#5a4a3a'); box((14,.3,8),(0,-5.5,4),W,0,uv=.5); [IK(cyl(.24,6,(s*1.6,-4.4,3),mat(tex='sand',rough=.7),seg=18),.012) for s in(-1,1)]; p=AHM(True); p.root.location=(.24,1.78,.50); crossleg(p); pupshadow('#0c0808')(p.root); g=GNT(court=True,loc=(-.10,.35,-.52),yaw=pi,hands=('hold','hold')); K=light('AREA',(-1.1,2.2,2.2),30,'#ffc880',.4,(-.1,.5,1.45)); light('AREA',(1.4,-1.2,2.4),44,'#ff9a50',.5,(-.1,.4,1.4)); light('AREA',(-1.4,-1.2,2.4),30,'#7f9dff',.5,(-.1,.4,1.4)); c=Cam(38)
    def u(t,k):
        handsrest(p); e=ss(t,.62,.86); p.live(t,(0,0),.3,k=.2,dz=p.sitz,yaw=.0); g.L=V((-.17,-.36,.98)); g.R=V((.17,-.36,.98)); g.live(t,(0,mix(-.6,.55,e)),mix(.55,-.12,e),pitch=mix(.42,-.02,e),brow=mix(-.2,1.4,e),k=.2,dz=0,blink=False); g.face(smile=-.6,open=.25*ss(t,.9,1.1),w=.7); q=ss(k)*.35+.65*glide(k); c.look((-.30+.20*q,3.05-.62*q,1.66-.02*q),(-.02-.06*q,.45,1.42+.05*q),.03-.03*q)
    return u
# ---------------- уголь
def wallset():
    nightsky(.9,'#34488a','#0a1028'); moon((-8,40,20),2.6); light('SUN',(0,0,30),1.4,'#a4bcff',.04,(-4,5,-5)); W=mat(tex='limew2',rough=.95,bump=.25); IK(box((4.2,.4,3.0),(.9,1.25,1.3),W,.03,uv=.26),.014); IK(box((4.6,.8,.10),(.9,1.25,2.85),mat(tex='rooft',rough=.9),.02,uv=.6),.012); floor(12,8,mat(tex='stoneq',rough=.9,bump=.3),(0,-1,0),.5); domefield(3,(-4,2),(3,8),z=-3)
@shot
def s_coal():
    wallset(); g=GNT(loc=(.60,.10,-.10),yaw=pi-.45,hands=('relax','hold')); m=ME(loc=(-.70,.34,0),yaw=1.9,hands=('relax','hold')); ln,LP,LL=olm(); K=light('AREA',(-1.3,-1.9,2.0),26,'#ffb878',.5,(.2,.8,1.4)); RB=light('AREA',(2.4,-.6,2.6),40,'#9ab8ff',.6,(.4,.4,1.4)); KM=mat('#0c0a0a',rough=.95); co=IK(box((.05,.05,.09),(0,0,-3),KM,.012),.004); PTS=[(.02+.30*math.sin(a)*(1+.06*math.sin(3*a)),1.035,1.66+.20*math.cos(a)) for a in np_(-2.0,2.2,40)]; ln1=tube([(0,0,-9)]*40,.013,KM,res=2); c=Cam(37); T1=A('coal',67.70)
    def u(t,k):
        d=cl((t-T1)/(1.84-T1)); n=max(1,int(d*39)); q=d*39; i=min(38,int(q)); tip=V(PTS[i])+(V(PTS[i+1])-V(PTS[i]))*(q-i); setpts(ln1,[PTS[min(j,i)] if j<=i else tuple(tip) for j in range(40)]); ln1.hide_render=t<T1
        a=ss(t,.10,T1-.06); pk=V((.62,.55,.55)); h=mix(tuple(V((.40,.62,.72))),tuple(tip+V((.03,-.09,.02))),a); g.live(t,(.2,.1),.2,lean=.05,k=.3,dz=0,yaw=.25); wh(g,1,h); g.eh[1]=V((.7,.4,-.7)); g.L=V((-.30,-.06,.80)); g.solve(); co.location=mix((.40,.70,.72),tuple(tip+V((0,-.03,0))),a); co.rotation_euler=(.7,.3,.4+.6*math.sin(t*22)*(t>T1)*.2); m.live(t,(.35,.10),-.05,brow=.8,yaw=-.35,k=.5,dz=0,blink=False); m.face(smile=-.4,open=.15,w=.7); carry(m,ln,LL,0,.05*math.sin(t*5),90,t,1.12); w=ss(k)*.35+.65*glide(k); c.look((-.95+.85*w,-2.75+.85*w,1.50+.10*w),(.04,.9,1.40+.12*w),.03-.03*w)
    return u
@shot
def s_eyes():
    nightsky(.9,'#34488a','#0a1028'); domefield(3,(-4,5),(2,8),z=-3); m=ME(loc=(0,.4,0)); K=light('AREA',(-.5,-.9,1.0),20,'#ffb060',.25,(0,.3,1.5)); light('AREA',(1.1,1.4,2.1),60,'#9ab8ff',.4,(0,.4,1.5)); light('AREA',(-1.1,1.4,2.1),40,'#9ab8ff',.4,(0,.4,1.5)); c=Cam(52)
    def u(t,k): e=ss(t,.05,.30); m.live(t,(.10*math.sin(t*22)*e,.05),mix(.12,-.22,e),brow=mix(.2,1.8,e),k=.2,dz=0,blink=False,lean=-.02*e); m.face(smile=-1,open=.40*e,w=.65); K.data.energy=20*(1+.35*nz(t*13)*e); q=eo(k); c.look((.06-.06*q,-1.30+.56*q,1.50),(0,.4,1.52),.05*(1-q)-.03*q)
    return u
# ================================================================ ФИНАЛ
def ahlook(a,t,sm=.9,**k): a.live(t,(0,0),k.pop('lid',.16),k=k.pop('kk',.25),blink=k.pop('blink',False),**k); a.face(smile=sm,w=1.15)
@shot
def s_isahm():
    L=cellar(power=26); a=AHM(loc=(0,.6,0),hands=('relax','relax')); K=light('AREA',(-.7,-1.0,1.25),24,'#ffb060',.3,(0,.5,1.5)); light('AREA',(1.1,1.5,2.0),40,'#ff7a40',.4,(0,.6,1.5)); light('AREA',(-1.1,1.5,2.0),30,'#7f9dff',.4,(0,.6,1.5)); c=Cam(48)
    def u(t,k):
        s=ss(t,.10,.75); a.live(t,(0,.0),mix(.40,.14,ss(t,.0,.30)),k=.12,blink=False,dz=0,pitch=.10*(1-ss(t,0,.35))-.02,anger=.35); a.face(smile=mix(-.3,1.0,s)); a.grin(s); q=ss(k)*.3+.7*k; c.look((0,-1.02+.26*q,1.56),(0,.6,1.555+.01*q),.03*q)
    return u
@shot
def s_lock():
    sky('#0c0a10',.3); W=mat(tex='limeb',rough=.95,bump=.25); box((6,.3,4),(0,1.6,1.6),W,0,uv=.42); WD=mat(tex='wood_dark',rough=.9); [IK(box((1.6,.18,.16),(s*1.38,.4,2.13),WD,.02,uv=.8),.010) for s in(-1,1)]; [box((3,2,.05),(s*2.1,.4,2.24),WD,0,uv=.6) for s in(-1,1)]; h,r=hatchlid(1.12,1.12); h.location=(0,1.02,2.12); r.location=(0,-.80,-.03); BO=IK(box((.95,.085,.06),(0,0,0),METAL('#4a4650',.35),.01),.006); [IK(box((.07,.15,.10),(x,-.02,2.045),METAL('#2a282e',.4),.008),.006) for x in(-.40,.40,.70)]; kn=IK(cyl(.022,.12,(0,0,0),METAL('#4a4650',.35)),.004); [IK(tube([(s*.30,.95,0),(s*.30,.75,2.2)],.035,mat(tex='wood_desk',rough=.8)),.008) for s in(-1,1)]; [IK(tube([(-.30,.93-.09*i,.25+.3*i),(.30,.93-.09*i,.25+.3*i)],.028,mat(tex='wood_desk',rough=.8)),.007) for i in range(6)]; m=ME(loc=(0,.25,.30),hands=('hold','hold')); K=light('AREA',(-1.1,-1.3,1.4),44,'#ffb060',.4,(0,.2,1.8)); light('AREA',(1.3,-.6,1.6),14,'#8fa8ff',.4,(0,.2,1.8)); MO=light('AREA',(0,.5,3.4),120,'#9ab8ff',.8,(0,.3,1.6)); DU=dustcloud(6,(0,.3,2.0),.6,3,'#c8b090',.35); c=Cam(35); t1,t2=.40,1.02
    def u(t,k):
        a=ei(cl(t/t1)); an=.95*(1-a); h.rotation_euler=(-an,0,0); s=ei(cl((t-(t2-.20))/.20)); bx=mix(-.42,.16,s); BO.location=(bx,-.02,2.045); kn.location=(bx-.12,-.09,2.045); kn.rotation_euler=(pi/2,0,0); DU(t-t1); MO.data.energy=120*(1-a)
        hr=V((0,1.02,2.12))+Matrix.Rotation(-an,3,'X')@V((0,-.86,-.05)); m.live(t,(0,.55),.0,brow=1.2,k=.3,dz=0,blink=False,pitch=-.16,lean=.03); m.face(smile=-1,open=.18,w=.8); g_=ss(t,t1+.02,t2-.22); wh(m,0,mix(tuple(hr+V((-.12,-.03,0))),(bx-.13,-.13,2.03),g_)); wh(m,1,mix(tuple(hr+V((.12,-.03,0))),(.26,-.10,1.98),g_)); m.eh=[V((-.8,.2,-.7)),V((.8,.2,-.7))]; m.solve(); e=shk(t,t1,.012)+shk(t,t2,.014); q=glide(k); c.look((.34-.32*q+e,-1.95+.38*q,1.55+.05*q+e),(.02,.2,1.82),.05-.05*q)
    return u
@shot
def s_knock3():
    L=cellar(power=14,lamps=((-1.6,.4),(1.7,.6))); N=nailwall((0,1),x0=.0,y=2.17,z=1.86,dx=.24,s=1.6); m=ME(loc=(0,1.72,0),hands=('fist','fist')); K=light('AREA',(-.9,-.6,1.2),24,'#ffb060',.4,(0,1.6,1.4)); light('AREA',(1.5,.6,1.8),16,'#7f9dff',.5,(0,1.6,1.4)); UP=light('SPOT',(0,.35,2.35),110,'#9ab8ff',.10,(0,.6,0),40,.5); b=beam(None,2.4,.42,(0,.55,2.36),(pi/2,0,0),.5,.10); DU=[dustcloud(5,(x,.55,2.15),.42,i,'#d8c8a8',.45) for i,x in enumerate((-.1,.12,0))]; DP=[sph(.007,(0,0,-1),mat('#e0d0b0',emit=.4),seg=6) for _ in range(36)]; TK=(.30,.64,.98); c=Cam(37)
    def u(t,k):
        q=min([t-x for x in TK if t>=x] or [9]); n=sum(t>=x for x in TK); j=math.exp(-q*9)*(q<1); [d(t-x) for d,x in zip(DU,TK)]; swing(N,t,.10*(n>0)*math.exp(-q*3),22,0,0)
        for i,o in enumerate(DP): th=TK[i%3]; v=t-th-.01*(i%5); o.location=(.5*math.sin(i*2.4),.55+.35*math.cos(i*1.7),2.2-1.2*v-2.0*v*v) if 0<v<.75 else (0,0,-1)
        w=ss(t,1.15,1.45); m.live(t,(.12*math.sin(t*5),.45-.35*w),-.12-.06*j,brow=1.3+.4*j,k=.4,dz=.025*j,blink=t>1.2,pitch=-.10+.10*w); m.face(smile=-1,open=.12+.30*j,w=.75); m.L=V((-.10,-.27,1.19+.02*j)); m.R=V((.10,-.27,1.17+.02*j)); m.eh=[V((-.7,.2,-.8)),V((.7,.2,-.8))]; m.solve(); K.data.energy=24*(1+.10*nz(t*8)); e=.010*j*math.sin(q*85); z=ss(k)*.35+.65*k; c.look((-.30+.30*z+e,-1.55+1.05*z,1.30+.10*z+e),(0,1.6,1.52),.03-.03*z)
    return u
@shot
def s_smile():   # взгляд из подвала вверх: «стена» с люком = потолок
    nightsky(1.1,'#3a5298','#142048'); moon((-3.2,20,8.5),1.5); WD=mat(tex='wood_dark',rough=.85); W2=mat(tex='wood_desk',rough=.8); [IK(box((3,.2,.30),(0,0,z),WD,.02,uv=.7),.012) for z in(-.35,-.05,2.45,2.75,3.05)]; [box((2.2,.2,4.6),(s*1.72,0,1.2),WD,0,uv=.6) for s in(-1,1)]; [IK(box((3,.16,.16),(0,.02,z),WD,.02,uv=.7),.010) for z in(.10,.27,.44)]; [IK(box((.14,.26,2.5),(s*.62,-.02,1.2),W2,.02,uv=.8),.010) for s in(-1,1)]; IK(box((1.4,.26,.14),(0,-.02,2.38),W2,.02,uv=.8),.010); IK(box((1.4,.26,.14),(0,-.02,.60),W2,.02,uv=.8),.010); LID=empty((0,.06,2.30)); [IK(box((.22,.08,1.62),((i-2)*.225,0,-.82),W2,.008,parent=LID,uv=.9),.010) for i in range(5)]; [IK(box((1.08,.03,.10),(0,-.055,z),METAL('#2a282e',.4),.006,parent=LID),.006) for z in(-.30,-1.35)]; BO=IK(box((1.45,.07,.09),(0,-.16,1.15),METAL('#4a4650',.35),.012),.007); a=AHM(loc=(.04,.62,0),hands=('open','relax')); ln,LP,LL=olm(); K=light('AREA',(-.6,-1.6,.9),0,'#ffb060',.4,(0,.5,1.5)); RB=light('AREA',(1.2,1.8,2.2),70,'#9ab8ff',.5,(0,.6,1.5)); light('AREA',(-1.2,1.8,2.2),50,'#9ab8ff',.5,(0,.6,1.5)); DU=dustcloud(9,(0,-.1,1.3),.9,3,'#c8b090',.42); FL=light('AREA',(0,-1.8,1.4),30,'#8fa0e0',.8,(0,0,1.2)); c=Cam(37); th=.17
    def u(t,k):
        q=t-th; o_=eo(q/.26) if q>0 else 0; LID.rotation_euler=(-1.75*o_-.05*max(0,math.sin(t*60))*(t<th),0,0); BO.location=(.0+1.4*max(0,q),-.16-1.9*max(0,q),1.15+1.2*max(0,q)-5*max(0,q)**2); BO.rotation_euler=(6*max(0,q),-5*max(0,q),3*max(0,q)); hide(BO,q>.8); DU(q if q>0 else -1); ln.location=(.52,.30,.86); ln.rotation_euler=(.10*math.sin(t*5),0,0); K.data.energy=30*ss(t,th,th+.25); s=ss(t,.45,.95)
        a.root.location=(.02,.85-.32*ss(t,th,.75),0); a.live(t,(0,-.05),.18,k=.2,dz=0,blink=False,pitch=.05,anger=.35,lean=.05*s); a.face(smile=mix(.2,1.0,s)); a.grin(s); a.L=mix(V((-.26,-.10,1.62)),V((-.40,-.06,1.55)),ss(t,.2,.5)); a.eh[0]=V((-1,.2,-.3)); a.R=V((.40,-.26,1.10)); a.solve(); e=shk(t,th,.035,7); z=ss(k)*.3+.7*k; c.look((-.22+.22*z+e,-3.35+1.25*z,.92+.30*z+e),(.02,.5,1.30+.14*z),.07-.09*z)
    return u
@shot
def s_offer():
    L=cellar(power=22,lamps=((-1.3,1.0),(1.4,1.4))); a=AHM(loc=(0,.75,0),hands=('relax','hold')); cu=cup(0,None,(0,0,0),1.75); st=Steam(lambda:V(cu.location)+V((0,0,.14)),4,.10,.30); K=light('AREA',(-.8,-.9,1.1),24,'#ffb060',.3,(0,.4,1.4)); light('AREA',(1.1,1.6,2.0),40,'#ff7a40',.4,(0,.7,1.5)); light('AREA',(-1.1,1.6,2.0),26,'#7f9dff',.4,(0,.7,1.5)); c=Cam(38)
    def u(t,k):
        r=ss(t,.05,1.05); q=ss(k)*.35+.65*k; a.live(t,(0,.05),.14,k=.2,dz=0,blink=1.25<t<1.55,anger=.35,pitch=.03,lean=.06*r,yaw=.05*math.sin(t*1.5)); a.face(smile=1); a.grin(1); tgt=mix((.24,.45,1.02),(.06,.02,1.20),r); wh(a,1,V(tgt)+V((.055,.06,.03))); a.eh[1]=V((.9,.2,-.6)); a.L=V((-.27,-.08,.76)); a.solve(); cu.location=V(tgt)+V((0,0,.006*math.sin(t*3))); cu.rotation_euler=(.10*r,0,.9); st.u(t+1); c.look((-.12+.12*q,-.98+.10*q,1.52-.02*q),(.0,.6,1.415),.03-.05*q)
    return u
@shot
def s_last():
    sky('#0c0808',.25); W=mat(tex='limew2',rough=.95,bump=.25,tint='#d8a878'); box((9,.3,6),(1.0,2.35,2),W,0,uv=.24); floor(9,9,mat(tex='stoneq',rough=.8),(0,0,0),.5); a=AHM(loc=(-.66,1.02,0),yaw=.30,hands=('relax','hold')); cu=cup(0,None,(0,0,0),1.6); st=Steam(lambda:V(cu.location)+V((0,0,.14)),3,.10,.26); K=light('AREA',(-1.3,-.9,.9),30,'#ff9a48',.25,(-.4,1.2,1.4)); W1=light('SPOT',(.1,-1.6,1.3),260,'#ffa050',.25,(.35,2.2,1.75),58,.8); N=nailwall((1,),x0=-.86,y=2.17,z=1.25,dx=.24,s=1.6)
    SM_=bpy.data.materials.new('shadow'); SM_.use_nodes=True; nt=SM_.node_tree; nt.nodes.clear(); o_=nt.nodes.new('ShaderNodeOutputMaterial'); e_=nt.nodes.new('ShaderNodeBsdfDiffuse'); e_.inputs[0].default_value=(.012,.006,.005,1); nt.links.new(e_.outputs[0],o_.inputs[0])
    sh=AHM(True,line=.0002,hands=('relax','hold')); root=empty((.46,2.175,-.26)); sh.root.parent=root; root.scale=(1.38,.012,1.38); mc=mace(sh.body,s=1.0,L=.9)
    for o in grp(root):
        if o.type in('MESH','CURVE'):
            for j in range(len(o.data.materials)): o.data.materials[j]=SM_
            o.visible_shadow=False
            for md in o.modifiers:
                if md.type=='SOLIDIFY': md.show_render=md.show_viewport=False
    c=Cam(34); T2=2.56
    def u(t,k):
        a.live(t,(.35*ss(t,.0,.3),.02),.16,k=.15,dz=0,blink=False,anger=.35); a.face(smile=1); a.grin(1); tgt=V((-.30,.62,1.16)); wh(a,1,tgt+V((.05,.07,.03))); a.eh[1]=V((.9,.2,-.6)); a.solve(); cu.location=tgt; cu.rotation_euler=(0,0,.9); st.u(t+1)
        r=ss(t,.95,2.05); hit=ei(cl((t-T2)/.16)); an=mix(.45,-.35,r)+1.9*hit; sh.R=mix(V((.34,-.05,.86)),V((.42,-.02,1.52)),r); sh.R=mix(V(sh.R),V((.10,-.05,1.10)),hit); sh.L=V((-.30,-.05,.80)); sh.eh=[V((-1,0,-.4)),V((1,0,-.4))]; sh.live(t*.6,(0,0),.2,k=.3,dz=0); hh=V(sh.R)+V((.02,0,-.04)); mc.rotation_euler=(0,pi+an+0,0) if 0 else (0,an+pi,0); d=Matrix.Rotation(an+pi,3,'Y')@V((0,0,1)); mc.location=hh-d*.80
        sw=.03*math.sin(t*2.1); root.rotation_euler=(0,sw*.4,0); W1.data.energy=260*(1+.07*nz(t*7)); g=ss(t,.0,2.3); z=g*.75+.25*k; c.look((-.62+.72*z,-1.35+.02*z-.35*z,1.42+.08*z),(-.52+.92*z,1.6,1.46+.32*z),.02-.03*z)
    return u
