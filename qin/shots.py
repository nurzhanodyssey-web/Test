from qk import *
from meta import M as ML
T0={a:b for a,b,c in ML}
A=lambda n,x: x-T0[n]
def rig3(key=60,rim=70,cy=0,cz=1.2,kc='#ffd6a0',rc='#7f9dff',x=1.5):
    return light('AREA',(-x,cy-2.2,cz+1.0),key,kc,.5,(0,cy,cz)),light('AREA',(x+.1,cy+1.5,cz+1.1),rim,rc,.6,(0,cy,cz)),light('AREA',(-x-.2,cy+1.6,cz+.8),rim*.6,rc,.5,(0,cy,cz))
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def hide(root,v):
    for q in grp(root): q.hide_render=v
def day(sun=3.6,dr=(5,8,-1),k=.95): sky_grad('#f0bd7c','#4a7fae',k,0,.40); return light('SUN',(0,0,20),sun,'#ffdfae',.03,dr)
def dusk(k=.8,sun=1.6,dr=(4,6,-1)): sky_grad('#d9713c','#1a2348',k,0,.42); return light('SUN',(0,0,20),sun,'#ffb070',.06,dr)
def night(k=1.0): nightsky(k,'#2c3560','#070a18')
def earth(w=60,d=60,uv=.22,y=0,t='dryq'): return floor(w,d,mat(tex=t,rough=1,bump=.3),(0,y,0),uv)
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','CEw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','QI','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('QI')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='QI': win=EMP(hands=('open','relax')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.96,)*3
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
        r=ss(t,4.45,5.1); win.L=mix(V((-.27,-.06,.72)),V((-.10,-.36,1.02)),r); win.R=mix(V((.27,-.06,.72)),V((.12,-.36,1.02)),r); win.eh=[V((-.9,.2,-.4)),V((.9,.2,-.4))]; win.sw(t,.05+.16*(1-ss(t,4.3,5.6))); win.live(t,(0,-.08+.10*ss(t,4.6,5.2)),.46-.20*ss(t,5.0,5.4),yaw=.10-.10*r,pitch=.16*(1-ss(t,4.5,5.3))-.02,k=.35,anger=.5,blink=t>4.3); win.face(smile=-.7+.9*ss(t,5.5,6.1))
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,6.7); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.85,1.70),z),(-.05,-1.92,1.80),y); tg=mix(mix((0,0,1.52),(0,0,1.68),z),(.0,0,1.62),y); c.look(p,tg,-.01*math.sin(t*1.1))
    return u
# ================================================================ КАРАВАН
def marchers(n=3,yaw=0,**k):
    P=[SOL(i,loc=(0,0,0),**k) for i in range(n)]; G=[group(p.root) for p in P]
    def u(t,sp=.85,a=.20):
        for i,p in enumerate(P): b=p.walk(t*sp,a,arms=False); p.L=V((-.27,-.06+.10*math.sin(t*sp*2*pi),.74)); p.spr.location.z=b; p.R=V((.30,-.235,1.0+b)); p.look(0,0,.12); p.pose(0,0,0,.02,0,.05*math.sin(t*sp*2*pi),b)
    return G,u
@shot
def s_road():
    day(); hills(150,90,7,(0,75,-1.2),44); earth(80,80); G,mu=marchers(3); g,b,cu,C=carriage((.55,1.2,0),0,2); FG=fishgroups(); fg,fb,fu=cart(FG,(-1.75,1.7,0),0,True,60); fl=Flies(16,(-1.75,1.7,1.55),(.75,.8,.4)); BN=[banner(None,(2.55,-1.0+3.4*i,0),3.4) for i in range(2)]; S=[]
    for i in range(12): S.append((ginst(G[i%3],(2.55 if i%2 else -2.9,-3.4+1.55*i,0)),2.55 if i%2 else -2.9,-3.4+1.55*i))
    light('AREA',(-3,-6,3),120,'#ffe2b8',1.5,(0,0,1.2)); du=[Puff(lambda i=i:(-2.2+1.1*i,2.2+.5*(i%2),.15),1.3,i*.31,1.3,(.1,1.2,.35),.22) for i in range(5)]; [p.m.node_tree.nodes['EM'].inputs[0].__setattr__('default_value',(*lin('#e0b884'),1)) for p in du]; c=Cam(33)
    def u(t,k):
        v=1.35; mu(t); cu(t,v,1); fu(t,v,1); fl.u(t); [f(t+i) for i,(_,f) in enumerate(BN)]; [p.u(t) for p in du]; q=ss(k)*.4+.6*k
        c.look((-3.3+2.1*q,-8.2+1.5*q,.85+1.75*q),(.15-.25*q,.2+.4*q,1.45-.05*q),-.04+.05*q)
    return u
@shot
def s_fish():
    day(2.8,(3,6,-2)); hills(120,60,7,(0,60,-1.4),30); earth(60,60); FG=fishgroups(); fb=empty(); r=random.Random(4); W2=mat(tex='wood_desk',rough=.85); IK(box((2.2,.07,.16),(0,-.62,.02),W2,.012,parent=fb,uv=.8),.008); IK(box((2.2,.07,.14),(0,-.62,-.26),W2,.012,parent=fb,uv=.8),.008); pile(FG,70,2.1,1.3,.30,(0,.1,.0),fb,3,1.3); hero=fish(1); hero.parent=fb; hero.scale=(1.7,)*3; hero.location=(-.20,-.52,.30); hero.rotation_euler=(.10,-.30,-.42); g2,b2,cu,C=carriage((1.0,3.0,-1.25),0,0); fl=Flies(14,(0,-.35,.52),(.45,.35,.22),.0075); fb.location=(0,0,0); light('AREA',(-1.2,-1.8,1.6),26,'#fff0d0',.5,(0,-.4,.2)); light('AREA',(1.3,.8,1.3),30,'#9ec4ff',.5,(0,-.2,.2)); W=Steam(lambda:(.05+.2*math.sin(7),-.3,.4),4,.35,.20,'#9cbf5a',(.05,-.05,.45),1.3); c=Cam(46)
    def u(t,k):
        fb.location=(0,0,.012*nz(t*5.5,2)); fb.rotation_euler=(.012*nz(t*4,3),.022*nz(t*4.6,7),0); cu(t,1.3); fl.u(t); W.u(t); q=glide(k); c.look((-.62+.62*q,-1.95+.42*q,.62-.10*q),(.10*q,-.35,.30),.07-.08*q)
    return u
@shot
def s_ask():
    day(2.6,(4,6,-2)); hills(120,60,7,(0,60,-1.4),30); earth(60,60); g,b,cu,C=carriage((.6,3.9,0),0,0); FG=fishgroups(); fg,fb,fu=cart(FG,(-1.7,2.6,0),0,False,50); m=ME(loc=(-.42,.05,0),yaw=.75,hands=('relax','point')); s=SOL(0,loc=(.52,.15,0),yaw=-.25); fl=Flies(8,(-.9,1.2,1.5),(.8,.6,.35)); light('AREA',(-1.2,-2.2,2.1),46,'#ffe6c0',.5,(0,0,1.4)); light('AREA',(1.7,1.0,2.2),60,'#a8c8ff',.5,(0,0,1.4)); c=Cam(42)
    def u(t,k):
        cu(t,0,.3); fu(t,0,.2); fl.u(t); a=ss(t,.0,.45); m.R=mix(V((.27,-.06,.8)),V((.52,.12,1.28)),a); m.eh[1]=V((.4,.3,-.8)); m.L=V((-.18,-.30,1.02)); talk=max(0,math.sin(t*15))*.45*(t<.98); m.live(t,(.75-.2*a,.1),.02,brow=.8*a,yaw=.35-.10*a,k=.5,lean=-.02+.05*a,dz=0); m.face(open=.12+talk,w=.8)
        b_=ss(t,.40,1.0); s.live(t,(-.75*b_,-.05),.18+.16*b_,yaw=-.95*b_+.1,pitch=.05,k=.3,anger=.6*b_,dz=0); s.face(smile=-.8); q=glide(k); c.look((-.55+.40*q,-2.55+.30*q,1.42),(.06,.1,1.40),-.03+.03*q)
    return u
@shot
def s_blade():
    day(2.2,(4,6,-2),.8); hills(120,60,7,(0,60,-1.4),30); earth(60,60); m=ME(loc=(0,.1,0),yaw=.05,hands=('open','open')); S=[SOL(1,loc=(-1.02,.75,0),yaw=.35,sp=False),SOL(0,loc=(1.02,.75,0),yaw=-.35,sp=False)]; SP=[spear(None,2.3),spear(None,2.3)]; SPK=[sph(.010,(0,0,-1),emat('#ffd070',14),seg=6) for _ in range(14)]; light('AREA',(-1.0,-2.0,2.0),40,'#ffe6c0',.4,(0,0,1.5)); light('AREA',(1.4,1.2,2.1),70,'#a8c8ff',.5,(0,0,1.5)); FLS=light('POINT',(0,-.42,1.42),0,'#ffd090',.05); c=Cam(44); X=V((0,-.36,1.40))
    def u(t,k):
        a=1-(1-cl(t/.13))**2.2; e=.05*math.exp(-max(0,t-.13)*11)*math.sin(max(0,t-.13)*60)*(t>.13)
        for i,(g,sx) in enumerate(zip(SP,(-1,1))):
            an=sx*(-.18+ .98*a+e); L=1.72; d=V((-math.sin(an),0,math.cos(an))); y=-.36-.035*i; base=X+V((sx*1.35*(1-a),y-X.y,0))-d*L; g.location=base; g.rotation_euler=(0,-an,0)
            p=S[i]; h1,h2=base+d*.62,base+d*1.02; M_=p.body.matrix_world.inverted() if t>1e9 else None; ro=p.root; Ri=Matrix.Rotation(-ro.rotation_euler.z,4,'Z'); w=lambda q: Ri@(V(q)-V(ro.location)); p.L,p.R=(w(h1),w(h2)) if i==0 else (w(h2),w(h1)); p.live(t,(0,0),.2,k=.2,anger=.7,dz=0,yaw=.15*-sx); p.face(smile=-.9,open=.0)
        j=ss(t,.10,.22); m.L=mix(V((-.27,-.06,.8)),V((-.26,-.26,1.38)),j); m.R=mix(V((.27,-.06,.8)),V((.26,-.26,1.38)),j); m.eh=[V((-.8,.3,-.6)),V((.8,.3,-.6))]; m.live(t+.5,(0,0),-.12*j,brow=1.6*j,k=.4,lean=-.02*j,pitch=-.05*j,dz=0,blink=False); m.face(smile=-1,open=.45*j,w=.75)
        for i,o in enumerate(SPK): q=t-.13; a_=i*.449; v=1.6+1.2*((i*7)%5)/5; o.location=X+V((v*q*math.cos(a_),-.1*v*q-.03,v*q*math.sin(a_)-3*q*q)) if 0<q<.28 else (0,0,-1)
        FLS.data.energy=60*max(0,1-abs(t-.15)/.08); sh=.018*math.exp(-max(0,t-.13)*9)*(t>.13); q=glide(k); c.look((.10*(1-q)+sh*math.sin(t*95),-2.25+.62*q,1.46+sh*math.cos(t*83)),(0,0,1.44),.03-.03*q)
    return u
def ridge(x,y): px=9*math.sin(y*.050)+3.2*math.sin(y*.13+1); return 7*nz(x*.04+3,y*.0055)+3*nz(x*.10,y*.013+5)+(9+3*math.sin(y*.06))*math.exp(-((x-px)/7.5)**2)-2.5
@shot
def s_china():
    dusk(.95,3.2,(7,7,-1.2)); hills(190,210,0,(0,85,0),120,f=ridge,uv=.10); O=greatwall(lambda s: None if s>150 else (9*math.sin((s-14)*.050)+3.2*math.sin((s-14)*.13+1),s-14),ridge,1.4,1.7,2.0,9); [setattr(plane(60+20*i,16,(-30+30*i,150+12*i,6+4*i),emat('#e89a62',.55,.35,tex='puff',alphatex=True)),'visible_shadow',False) for i in range(3)]; r=random.Random(3); FI=[Fire([(O[i].x,O[i].y,O[i].z+4.9,1.0,1.6)],8) for i in(1,3,5)]; [light('POINT',O[i]+V((0,-1,6)),900,'#ff8a3a',.4) for i in(1,3)]; c=Cam(30)
    def u(t,k):
        [f.u(t) for f in FI]; q=ss(k)*.45+.55*k; y=-20+17*q; px=9*math.sin(y*.05)+3.2*math.sin(y*.13+1); c.look((px-7.0+4.0*q,y,ridge(px,y)+4.2+3.4*q),(9*math.sin((y+24)*.05)+1,y+27,ridge(9*math.sin((y+24)*.05)+1,y+24)+4.2),.05-.05*q)
    return u
def citygrid(seed=4,nx=9,ny=13,sx=17,sy=15,dark=.42):
    H=[group(hall(8,5,2.4,2,2.6)),group(hall(6.5,4.4,2.3,1,2.6)),group(hall(8,5,2.4,2,0,dark=True)),group(hall(6.5,4.4,2.3,1,0,dark=True)),group(hall(9,5.5,2.4,3,2.6))]; r=random.Random(seed); out=[]
    for j in range(ny):
        for i in range(nx):
            x=(i-nx//2)*sx+r.uniform(-1.5,1.5)+(sx/2 if j%2 else 0); y=j*sy+r.uniform(-1,1); k=r.choice([0,1,4,0,1]) if r.random()>dark else r.choice([2,3]); out.append((ginst(H[k],(x,y,0),(0,0,r.choice([0,0,0,pi/2]) if k%2 else 0),1.0),x,y,k))
    return H,out
@shot
def s_pal():
    dusk(.75,.9,(5,7,-1)); earth(260,300,.10,90); H,O=citygrid(); W=mat(tex='lacr',rough=.6); RF=mat(tex='roofq',rough=.7); cv=empty(); IK(box((17,.9,1.9),(0,0,.95),W,0,parent=cv,uv=.3),.03); IK(frust([(0,8.6,1.1),(.05,8.6,1.15),(.6,8.5,.08)],RF,cv,(0,0,1.9),uv=.45),.03); CV=group(cv)
    for i,(o,x,y,k) in enumerate(O):
        if i%2==0: ginst(CV,(x+8.5,y-.2,0),(0,0,0))
        if i%3==0: ginst(CV,(x,y+7.5,0),(0,0,pi/2))
    hills(300,60,16,(0,235,-2),40); light('SUN',(0,0,30),.9,'#8fa6ff',.3,(-3,4,-4)); [setattr(plane(70,18,(-40+40*i,120+20*i,8),emat('#c8764e',.45,.40,tex='puff',alphatex=True)),'visible_shadow',False) for i in range(3)]; c=Cam(28)
    def u(t,k): q=ss(k)*.45+.55*k; c.look((-7+11*q,-25+34*q,10+13*q),(1+3*q,24+42*q,3.5-1.5*q),-.05+.06*q)
    return u

# ================================================================ СТРАХ
def throneroom(br=1):
    sky('#07060a',.25); floor(26,40,mat(tex='floorq',rough=.22,spec=.6),(0,-4,0),.35); W=mat(tex='lacb',rough=.5); box((14,.3,9),(0,4.2,4.5),W,0,uv=.25); [pillar(sx*2.3,y,7,.30) for sx in(-1,1) for y in(2.4,-1.0,-4.4,-7.8)]
    for i in range(4): IK(box((3.4-.5*i,2.6-.45*i,.20),(0,1.4+.15*i,.10+.20*i),mat(tex='lacr',rough=.4),.015,uv=.6),.012)
    IK(box((1.5,.22,1.9),(0,2.55,1.7),mat(tex='lacb',rough=.35,spec=.6),.03,uv=.8),.012); IK(torus(.42,.045,(0,2.42,2.95),GOLD(),None,(pi/2,0,0)),.008); disc(.41,(0,2.44,2.95),mat('#7d1512',rough=.4,emit=.3,ecol='#c0201a')); IK(box((1.25,.75,.40),(0,2.05,1.0),mat(tex='lacr',rough=.4),.03,uv=.8),.010); [IK(box((.12,.75,.34),(s*.66,2.05,1.35),GOLD(.35),.03),.008) for s in(-1,1)]
    return [brazier((s*1.55,.35,0),110*br,1.15,h=1.05) for s in(-1,1)]+[brazier((s*1.75,-5.2,0),90*br,1.1,h=1.05) for s in(-1,1)]
def seated(p,h=.45):
    p.sit(h); return p
@shot
def s_throne():
    B=throneroom(); p=EMP(loc=(0,1.98,.78)); p.sit(.45); K=light('SPOT',(0,-1.8,5.2),1100,'#ffd9a0',.15,(0,2,1.8),24,.6); light('AREA',(-3.5,1.6,3.4),60,'#6f8fff',.8,(0,2,2)); light('AREA',(3.5,1.6,3.4),60,'#6f8fff',.8,(0,2,2)); c=Cam(30)
    def u(t,k):
        [b(t) for b in B]; p.sw(t,.05); p.L=V((-.42,-.30,.93)); p.R=V((.42,-.30,.93)); p.eh=[V((-.9,.2,-.2)),V((.9,.2,-.2))]; e=ss(t,.35,.55)-2*ss(t,1.02,1.20); p.live(t,(.85*e,0),.12,yaw=.22*(ss(t,.45,.75)-2*ss(t,1.12,1.45)),k=.4,anger=.35,dz=p.sitz,blink=False); p.face(smile=-.8); q=ss(k)*.45+.55*glide(k); c.look((-.5+.5*q,-8.6+6.6*q,.75+.95*q),(0,1.8,1.75+.20*q),.02-.02*q)
    return u
def candle(loc,h=.3,power=16):
    g=empty(loc); IK(cyl(.030,h,(0,0,h/2),mat('#d8c8a8',rough=.6,emit=.12,ecol='#ffb060'),g,bev=.008),.004); f=IK(loft([(0,.004,.004),(.022,.017,.017),(.055,.011,.011),(.085,.002,.002)],emat('#ffd890',22),g,(0,0,h+.008)),.0); L=light('POINT',(0,-.03,h+.08),power,'#ff9c40',.04,parent=g); sm=Puff(lambda:V(loc)+V((0,0,h+.03)),1.0,0,.17,(.03,0,.30),.15); return f,L,sm,power
@shot
def s_death():
    sky('#05060c',.25); box((6,.2,4),(0,2.0,1.6),mat(tex='lacb',rough=.5),0,uv=.4); p=EMP(loc=(0,.0,0)); CA=[candle((x,.95+.10*(i%2),z),.24,11) for i,(x,z) in enumerate(((-.52,1.44),(-.36,1.30),(.0,1.75),(.36,1.30),(.52,1.44)))]; [IK(cyl(.05,.03,(x,.95+.10*(i%2),z-.01),GOLD()),.004) for i,(x,z) in enumerate(((-.52,1.44),(-.36,1.30),(.0,1.75),(.36,1.30),(.52,1.44)))]; KW=light('AREA',(-.8,-1.4,1.9),16,'#ffb468',.35,(0,0,1.5)); KB=light('AREA',(.9,-1.2,1.75),3,'#86a6ff',.4,(0,0,1.5)); RB=light('AREA',(-1.0,.9,2.0),20,'#86a6ff',.5,(0,0,1.6)); c=Cam(52)
    def u(t,k):
        g=ss(t,.02,.2)*(1-ss(t,.7,1.0)); p.sw(t*1.6,.05+.22*g); n=0
        for i,(f,L,sm,pw) in enumerate(CA):
            q=ss(t,.10+.085*i,.17+.085*i); f.scale=(max(.001,1-q),max(.001,1-q),max(.001,(1-q)*(1+.2*nz(t*9+i)))); f.rotation_euler=(0,.5*g,0); L.data.energy=pw*(1-q); n+=q; sm.u(t-(.17+.085*i)) if q>=1 else sm.o.__setattr__('location',(0,0,-9))
        d=n/5; KW.data.energy=16*(1-.88*d); KB.data.energy=3+20*d; e=ss(t,.12,.45); p.live(t,(-.9*e+.9*ss(t,.60,.72),0),.10-.22*e,yaw=-.10*e,k=.3,brow=1.2*e,dz=0,blink=False); p.face(smile=-.9,open=.22*ss(t,.3,.6)); p.L=V((-.2,-.3,.9)); p.R=V((.2,-.3,.9)); q=glide(k); c.look((.20-.18*q,-1.95+.55*q,1.50),(0,0,1.50),.04-.04*q)
    return u
def goblet(loc,parent=None):
    g=empty(loc,parent); G=GOLD(.22); IK(loft(srings([(0,.085,.085),(.012,.088,.088),(.03,.05,.05),(.06,.028,.028),(.10,.034,.034),(.13,.075,.075),(.17,.108,.108),(.23,.118,.118),(.245,.121,.121)],3)+[(.245,.112,.112),(.22,.108,.108),(.20,.02,.02)],G,g,seg=34,cap=True),.005); torus(.116,.007,(0,0,.185),mat('#8f1a1e',rough=.3),g); [sph(.013,(.119*math.cos(a),.119*math.sin(a),.205),JADE(),g,seg=10) for a in [i*pi/4 for i in range(8)]]; return g
@shot
def s_merc():
    sky('#0a0508',.35); IK(box((3,1.2,.08),(0,0,-.04),mat(tex='lacb',rough=.3,spec=.6),.01,uv=1),.006); box((5,.1,3),(0,1.7,1),mat(tex='lacr',rough=.6),0,uv=.5); goblet((0,0,0)); M=mercury('mc',2); sf=disc(.110,(0,0,.21),M); sf.rotation_euler=(-pi/2,0,0); ld=empty((.0,.0,.62)); G=METAL('#7d8b84',.35); IK(loft(srings([(-.08,.045,.045),(-.05,.082,.082),(.02,.092,.092),(.08,.06,.06),(.11,.052,.052),(.13,.066,.066)],3),G,ld,seg=24),.005); torus(.058,.006,(0,0,.105),GOLD(),ld); n=16; st=tube([(0,0,0)]*n,.013,M,res=4); BL=[sph(.010+.007*((i*3)%4)/3,(0,0,-1),M,seg=14) for i in range(14)]; BS=[(-.62,.55,.0),(.70,.50,.0),(-.95,.35,0)]
    for i,(x,y,z) in enumerate(BS): IK(loft(srings([(0,.10,.10),(.12,.15,.15),(.24,.11,.11),(.30,.055,.055),(.34,.07,.07)],3),mat(('#3f6b5c','#6e2a22','#4a4a5e')[i],rough=.25,spec=.6),None,(x,y,z),seg=22),.006)
    F=Fire([(-.35,1.2,-.34,.62,1.02),(.45,1.25,-.34,.68,1.12)],8); W=Steam(lambda:(0,0,.25),3,.20,.22,'#b8c8d8',(.02,-.02,.3),1.2); light('AREA',(-.8,-1.0,1.0),16,'#ffb070',.35,(0,0,.3)); light('AREA',(.9,-.5,1.0),14,'#9ec4ff',.4,(0,0,.3)); light('AREA',(0,.9,1.0),30,'#ff5a30',.5,(0,0,.35)); box((1.2,.02,.5),(-.4,-2.6,1.1),emat('#ffffff',1.2),0); c=Cam(50)
    def u(t,k):
        F.u(t); flow(M,t,(.2,-.6,.7)); W.u(t); a=ss(t,.0,.30); ld.location=(.20,.0,.60+.03*math.sin(t*2)); ld.rotation_euler=(0,-1.95*a-.1,0); lip=ld.location+Matrix.Rotation(-1.95*a-.1,3,'Y')@V((-.05,0,.13)); e=cl((t-.22)/.20); lv=.203+.026*ss(t,.40,1.4); sf.hide_render=t<.40; sf.location=(0,0,lv); sc=(.108+(.112-.108)*1)/.110; sf.scale=(sc,1,sc); P=[]
        for i in range(n): v=i/(n-1)*e; z=lip.z-(lip.z-lv)*v**1.6; P.append((mix(lip.x,.0,min(1,v*1.6)**.8)+.006*math.sin(v*14-t*30),.004*math.sin(v*17+t*26),z))
        setpts(st,P); st.hide_render=t<.2; st.data.bevel_depth=.014+.002*math.sin(t*17)
        for i,o in enumerate(BL):
            q=(t-.45-i*.075); per=.55; q=q%per if q>0 else -1; an=i*2.39; v=.55+.25*(i%3); o.location=(v*.55*q*math.cos(an),v*.55*q*math.sin(an)-.02,lv+v*2.1*q-4.9*q*q) if q>=0 else (0,0,-1)
            if q>=0 and (v*.55*q)>.125 and o.location.z<.262: o.location=(0,0,-1)
        q=glide(k); c.look((-.62+.75*q,-1.45+.10*q,.66-.16*q),(.02,0,.34),.06-.08*q)
    return u
# ================================================================ ПРАВИЛО
def redroom():
    sky('#160204',.6); floor(20,20,mat('#2a0a0a',tex='floorq',rough=.25,tint='#a03028'),(0,0,0),.35); box((16,.2,9),(0,3.4,4.5),mat(tex='lacr',rough=.7),0,uv=.25)
@shot
def s_gong():
    redroom(); W=mat(tex='lacb',rough=.4); [IK(box((.14,.16,3.3),(s*1.22,0,1.65),W,.02,uv=.8),.012) for s in(-1,1)]; IK(box((3.1,.18,.18),(0,0,3.15),W,.02,uv=.8),.012); [IK(box((.7,.7,.12),(s*1.22,0,.06),W,.02),.012) for s in(-1,1)]; [IK(prism([(0,0),(s*.32,.10),(s*.30,.30),(s*.08,.18)],.14,GOLD(),None,(s*1.50,0,3.10)),.008) for s in(-1,1)]
    g=empty((0,0,3.05)); [tube([(s*.45,0,0),(s*.42,0,-.72)],.014,mat('#b3251f'),g) for s in(-1,1)]; B=METAL('#b0803a',.30); IK(loft([(-.07,.98,.98),(-.05,1.0,1.0),(.06,1.0,1.0),(.07,.95,.95),(.045,.88,.88),(.04,.40,.40),(.07,.30,.30),(.10,.16,.16),(.105,.02,.02)],B,g,(0,0,-1.45),(pi/2,0,0),seg=56),.012); [torus(r,.012,(0,-.045-.03*(r<.4),-1.45),GOLD(.2),g,(pi/2,0,0),n=44) for r in(.80,.62,.33)]
    m=empty((0,0,0)); IK(cyl(.032,1.7,(0,0,-.85),mat(tex='wood_desk',rough=.5),m),.006); IK(cyl(.13,.34,(0,0,-1.7),mat('#d8c39a',tex='limew',rough=.9),m,(pi/2,0,0),bev=.05),.008); [torus(.132,.012,(0,s*.10,-1.7),mat('#b3251f'),m,(pi/2,0,0)) for s in(-1,1)]; th=A('gong',25.62); light('AREA',(-1.8,-2.8,2.6),160,'#ffc080',.7,(0,0,1.6)); light('AREA',(2.0,-1.6,1.4),70,'#ff4030',.7,(0,0,1.6)); light('AREA',(0,2.6,3.6),120,'#ff3a28',1,(0,0,1.8)); BR=[brazier((s*2.0,.6,0),80,1.2) for s in(-1,1)]; DP=[sph(.012,(0,0,-1),mat('#e0b070',emit=.3),seg=6) for _ in range(26)]; c=Cam(34)
    def u(t,k):
        [b(t) for b in BR]; q=t-th; a=ei(t,.0,th) if t<th else 1; back_=1-ss(t,th+.02,th+.8)*.55; m.location=(1.15,-1.25,2.75); hit=V((.18,-.20,1.60)); base=V((1.15,-1.25,2.75)); an=mix(-1.25,.0,a)*1.0 if t<th else -.75*(1-back_); d=(hit-base).normalized(); r0=d.to_track_quat('-Z','Y').to_matrix().to_4x4(); m.matrix_world=Matrix.Translation(base)@Matrix.Rotation(an,4,V((1,.35,0)))@r0
        w=math.exp(-max(0,q)*2.2)*(q>0); g.rotation_euler=(-.16*w*math.sin(q*7)-.012*w*math.sin(q*75),.01*w*math.sin(q*61),0)
        for i,o in enumerate(DP): an=i*.2417; v=.7+.5*((i*5)%7)/6; o.location=(math.cos(an)*(1.0+v*.9*q),-.1-.9*v*q,1.6+math.sin(an)*(1.0+v*.9*q)-2.2*q*q) if 0<q<.7 else (0,0,-1)
        s=.03*math.exp(-max(0,q)*5)*(q>0); z=glide(k); c.look((-.75+.7*z+s*math.sin(t*90),-5.1+.9*z,1.25+.3*z+s*math.cos(t*77)),(0,0,1.66),.05-.05*z)
    return u
def bighand(kind='young',sleeve='c_emps',curl=(.35,.45),rest=False,ring=True,spread=1):
    # крупная кисть: пальцы -Z, тыльная сторона -Y; kind old/young
    old=kind=='old'; g=empty(); S=mat('#caa27c' if old else '#e0b08c',tex='skin_q2' if old else 'skin_q1',rough=.55 if old else .38,bump=.35 if old else .08); I=lambda o,k=1: ink(o,.0045*k); f=.80 if old else 1.0
    I(loft([(.12,.046*f,.036*f,2.4),(.02,.050*f,.038*f,2.4),(-.04,.074,.036,2.6),(-.12,.094,.036,2.8),(-.165,.092,.032,2.8),(-.185,.070,.022,2.4)],S,g,seg=26)); IK(loft([(.86,.20,.20),(.20,.165,.180),(.06,.155,.175),(.045,.158,.180),(.05,.135,.150),(.30,.05,.05)],mat(tex=sleeve,rough=.9),g,seg=28,cap=False),.006); IK(loft([(.105,.160,.182),(.095,.163,.186),(.045,.161,.184),(.040,.156,.178)],mat('#8f1a1e' if sleeve=='c_emps' else '#17131a',rough=.8),g,seg=28,cap=False),.005)
    N=mat('#cdb98a' if old else '#f0d0bc',rough=.35); RG=None
    for n,(x,x1,L,r) in enumerate(((-.068,-.092,.150,.0205),(-.023,-.028,.188,.0225),(.024,.032,.180,.0215),(.066,.088,.135,.019))):
        x1=x+(x1-x)*spread; r*=.86 if old else 1.05; c0,c1=curl; a=V((x,0,-.150)); d1=V(((x1-x)*.5,math.sin(c0)*L*.42,-math.cos(c0)*L*.42)); d2=V(((x1-x)*.3,math.sin(c0+c1)*L*.32,-math.cos(c0+c1)*L*.32)); d3=V(((x1-x)*.2,math.sin(c0+c1*1.8)*L*.26,-math.cos(c0+c1*1.8)*L*.26)); P=[a,a+d1,a+d1+d2,a+d1+d2+d3]
        I(tube([tuple(p) for p in P],r,S,g,smooth=not old,taper=lambda u:1.08-.18*u)); e=d3.normalized(); up=V((0,-math.cos(c0+c1*1.8),-math.sin(c0+c1*1.8)))
        nl=.034 if old else .013; I(tube([tuple(P[3]-e*.018+up*r*.62),tuple(P[3]+e*.004+up*r*.74),tuple(P[3]+e*nl+up*r*.45)],r*.52,N,g,taper=lambda u:1-.45*u),.4)
        if old: [I(sph(r*1.22,tuple(p),S,g,(1,1,.9),12),.5) for p in P[1:3]]; [tube([(p[0]-r*.7,p[1]-r*1.02,p[2]+.004*q),(p[0]+r*.7,p[1]-r*1.02,p[2]+.004*q)],.0014,mat('#6a4632'),g,res=1) for p in P[1:3] for q in(-1.2,1.2)]
        if n==1 and ring:
            RG=empty(tuple(a+d1*.55),g); RG.rotation_euler=(-c0,0,0); o=IK(torus(r*1.22 if old else r*1.65,.0085,(0,0,0),JADE(),RG),.003); IK(sph(.017,(0,-r*(1.3 if old else 1.7),0),mat('#b3201c',rough=.12,spec=.9),RG,(1,.6,1),14),.003)
    I(tube([(.074,-.004,-.045),(.112,-.016,-.100),(.122,-.024,-.152),(.112,-.024,-.198)],.0235*(.86 if old else 1.04),S,g,smooth=True,taper=lambda u:1.1-.2*u))
    if old:
        [tube([(x+.012*math.sin(z0*90),-.036,.0-.01),(x*1.2,-.0385,-.06),(x*1.35+.004,-.037,-.13)],.0038,mat('#8f8a86',rough=.6),g,smooth=True) for x,z0 in((-.045,1),(-.008,2),(.034,3))]; rr=random.Random(5); [sph(rr.uniform(.004,.009),(rr.uniform(-.07,.07),-.0365,rr.uniform(-.15,0)),mat('#8a5a3c',rough=.8),g,(1,.12,1),10) for _ in range(12)]
    return g,RG
@shot
def s_rulebig():
    redroom(); m=ME(loc=(0,.35,0),yaw=.0,hands=('open','open')); g,_=bighand('old','c_euns',(.12,.20),ring=False,spread=.9); g.scale=(1.08,)*3; g.rotation_mode='XYZ'; light('AREA',(-1.3,-1.6,2.2),34,'#ffb898',.35,(0,0,1.45)); light('AREA',(1.4,.9,2.0),90,'#ff3a28',.5,(0,.3,1.4)); light('AREA',(-1.4,1.1,1.8),70,'#ff3a28',.5,(0,.3,1.4)); c=Cam(46)
    def u(t,k):
        a=eo(t,.0,.24); X=mix(.95,.205,a)+.006*math.sin(t*9); g.location=(X,.35-.235,1.335+.02*(1-a)); g.rotation_euler=(-.06,pi/2+.10,0); j=ss(t,.10,.32); m.L=mix(V((-.27,-.06,.8)),V((-.20,-.30,1.16)),j); m.R=mix(V((.27,-.06,.8)),V((.27,-.26,1.12)),j); m.live(t+.35,(.75*ss(t,.45,.6)-1.5*ss(t,1.05,1.2),0),-.14*j,brow=1.5*j,yaw=.04,k=.35,dz=0,blink=t>1.4); m.face(smile=-.5,open=0); q=ss(k)*.4+.6*glide(k); c.look((.34-.36*q,-2.45+.78*q,1.42),(0,.2,1.26-.03*q),.05-.05*q)
    return u
# ================================================================ ТЕАТР ТЕНЕЙ
def sil(o,K):
    for q in grp(o):
        if q.type in('MESH','CURVE'):
            for j in range(len(q.data.materials)): q.data.materials[j]=K
            for md in list(q.modifiers):
                if md.type=='SOLIDIFY': q.modifiers.remove(md)
def screenset(red=False):
    sky('#040203',.1); m=mat('#000000',tex='scr_w',rough=1,emit=1.55,ecol='#ffffff',etex='scr_w').copy(); plane(4.6,6.9,(0,1.0,2.2),m); m2=emat('#ffffff',1.6,.99,tex='scr_r').copy(); r=plane(4.6,6.9,(0,.99,2.2),m2); m2.node_tree.nodes['MX'].inputs[0].default_value=0; FRM=mat(tex='lacb',rough=.4); [IK(box((.34,.3,7),(s*1.72,-.35,2.2),FRM,.02,uv=.6),.014) for s in(-1,1)]; IK(box((4,.3,.36),(0,-.35,4.55),FRM,.02,uv=.6),.014); IK(box((4,.4,.5),(0,-.35,.02),FRM,.02,uv=.6),.014); cur=mat(tex='curtq',rough=.9); C=[curtain2(1.0,4.6,(s*1.72,-.62,.1),cur,None,6,.05,-s,(0,0,0),6) for s in(-1,1)]; light('AREA',(-1.5,-3.2,3.4),50,'#ff9a50',.8,(0,-.4,2.4)); light('AREA',(1.8,-3,1.2),16,'#7f9dff',.8,(0,-.4,1.8))
    return m,m2,C
K0=lambda: emat('#050202',1)
def stick(p,K,x=0): tube([(x,.0,.9),(x*1.6,.0,-1.6)],.013,K,p.root)
@shot
def s_leak():
    m,m2,C=screenset(); K=K0(); a=EUN(loc=(-.52,.55,.55),yaw=pi/2-.25,h=1.12,hands=('open','point')); b=SOL(2,loc=(.55,.55,.55),yaw=-pi/2+.25,h=1.10,sp=False); [stick(p,K) for p in(a,b)]; sil(a.root,K); sil(b.root,K); bb=empty((.0,.45,3.05)); IK2=lambda o:o; P0=[(.60*math.cos(q),.42*math.sin(q)) for q in np_lin(0,2*pi,26)[:-1]]; prism(P0,.02,K,bb); [sph(r,(x,0,z),K,bb,(1,.2,1)) for r,x,z in((.075,-.34,-.50),(.048,-.44,-.66))]; LT=emat('#ffd58c',1.5); h=empty((0,-.03,-.02),bb); [prism(p,.012,LT,h) for p in([(-.30,-.20),(.30,-.20),(.30,-.14),(-.30,-.14)],[(-.24,-.14),(-.20,-.14),(-.20,.06),(-.24,.06)],[(.20,-.14),(.24,-.14),(.24,.06),(.20,.06)],[(-.06,-.14),(.06,-.14),(.06,.03),(-.06,.03)],[(-.38,.06),(.38,.06),(.26,.15),(.20,.27),(-.20,.27),(-.26,.15)])]; c=Cam(47)
    def u(t,k):
        [f(.72,t+i,.02) for i,(o,f) in enumerate(C)]; e=ss(t,.12,.55); w=.05*math.sin(t*7); a.root.location.x=-.62+.20*e; a.R=V((.20,-.42,1.42)); a.eh[1]=V((.3,.3,-.8)); a.L=V((-.2,-.3,.95)); a.pose(.0,.12*e+.03*math.sin(t*17)*e,0,.20*e,0,0,0); a.face(open=.3+.4*abs(math.sin(t*14)),w=1.2); b.pose(-.1,-.05-.10*ss(t,.6,.9),0,-.02,0,0,0); b.L=mix(V((-.27,-.06,.74)),V((-.22,-.36,1.32)),ss(t,.75,1.05)); b.R=mix(V((.27,-.06,.74)),V((.22,-.36,1.32)),ss(t,.75,1.05)); s=back(t,.62,.90,2.2) if t>.62 else .001; bb.scale=(s,)*3; bb.location=(.05,.45,3.05+.03*math.sin(t*3)); bb.rotation_euler=(0,.04*math.sin(t*4),0); q=glide(k); c.look((-.35+.40*q,-6.3+.7*q,2.0),(0,.5,2.22),.03-.03*q)
    return u
def np_lin(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def rowsil(K):
    P=[]
    for i,(x,z) in enumerate(((-1.12,0),(-.56,.06),(0,0),(.56,.06),(1.12,0))):
        p=[EUN,lambda **k:SOL(0,sp=False,**k),lambda **k:ME(**k),lambda **k:SOL(2,sp=False,**k),EUN][i](loc=(x,.58+.02*i,.42+z),yaw=.0,h=.92); stick(p,K); sil(p.root,K); P.append(p)
    e=EMP(loc=(0,.80,1.75),yaw=0,h=1.6); sil(e.root,K); return P,e
@shot
def s_deny():
    m,m2,C=screenset(); K=K0(); P,e=rowsil(K); c=Cam(40); EY=[sph(.055,(s*.10,.05,4.30),emat('#ff3a20',7),None,(1.25,.3,.6),14) for s in(-1,1)]
    def u(t,k):
        [f(.72,t+i,.02) for i,(o,f) in enumerate(C)]
        for i,p in enumerate(P): q=t-.08*i; a=ss(q,.05,.2); p.root.location.y=.58; p.pose(.55*math.sin(q*12.5)*a,.16,0,.06,0,.10*math.sin(q*12.5)*a,0); p.L=V((-.30,-.30,1.05+.12*a)); p.R=V((.30,-.30,1.05+.12*a)); p.solve()
        z=ss(t,.0,.9); e.root.location=(0,.80,1.35+.20*z); e.pose(.12*math.sin(t*2),.22,0,.12,0,0,0); e.sw(t,.08); hz=e.root.location.z+1.6*1.535; bl=ss(t,.40,.55); [setattr(o,'location',(s*.105+.21*math.sin(t*2)*.55,.02,hz-.06)) or setattr(o,'scale',(1.25*bl+.001,.3,.6*bl+.001)) for o,s in zip(EY,(-1,1))]; q=glide(k); c.look((.30-.34*q,-6.2+.5*q,2.05),(0,.5,2.32),-.03+.03*q)
    return u
@shot
def s_exec():
    m,m2,C=screenset(); K=K0(); P,e=rowsil(K); sw=empty((0,.30,1.9)); prism([(-2.1,-.05),(-.5,-.085),(1.15,-.07),(1.42,0),(1.15,.07),(-.5,.085),(-2.1,.05)],.02,K,sw); prism([(-2.2,-.22),(-2.06,-.22),(-2.06,.22),(-2.2,.22)],.03,K,sw); EY=[sph(.055,(s*.10,.05,4.30),emat('#ff3a20',7),None,(1.25,.3,.6),14) for s in(-1,1)]; c=Cam(40); tr=A('exec',32.50); tk=[A('exec',x) for x in(33.02,33.16,33.30,33.44,33.72)]
    def u(t,k):
        [f(.72,t+i,.02) for i,(o,f) in enumerate(C)]; r=ss(t,tr-.05,tr+.22); m2.node_tree.nodes['MX'].inputs[0].default_value=r; m2.node_tree.nodes['EM'].inputs[1].default_value=1.7+.8*math.exp(-max(0,t-tr)*5)*(t>tr)
        s1=ss(t,tk[0]-.22,tk[3]+.10); sw.location=(-4.2+8.6*s1,.30,1.75+.22*math.sin(s1*pi)); sw.rotation_euler=(0,.10-.2*s1,0); sw.location.x=sw.location.x if t<tk[3]+.2 else 9
        O=[0,1,3,4,2]
        for n,i in enumerate(O):
            p=P[i]; q=max(0,t-tk[n]); a=ss(t,tr,tr+.25); p.L=V((-.30,-.30,1.10)); p.R=V((.30,-.30,1.10)); p.root.location.z=.42+(.06 if i%2 else 0)-4.6*q*q-.5*q; p.root.rotation_euler=(0,(.55*q if i<2 else -.55*q)*(i!=2),0); p.pose(.05*math.sin(t*22+i)*a,-.10*a,0,0,0,0,0)
        z=ss(k); e.root.location=(0,.80,1.55+.10*z); e.pose(.0,.22+.05*z,0,.12,0,0,0); e.sw(t,.07); hz=e.root.location.z+1.6*1.535; [setattr(o,'location',(s*.105,.02,hz-.06)) or setattr(o,'scale',(1.25,.3,.6)) for o,s in zip(EY,(-1,1))]; q=glide(k); c.look((-.25+.25*q,-5.8+.55*q,2.08),(0,.5,2.30),.03-.03*q)
    return u

# ================================================================ УЖИН
def camp(front=True):
    night(1.0); moonlight(1.2,(6,-6,0)); earth(70,70); hills(150,60,8,(0,62,-1),36); moon((-6,38,17),1.9)
def tent(loc,yaw=0,s=1):
    g=empty(loc,None,(0,0,yaw)); g.scale=(s,)*3; IK(frust([(0,1.7,1.7),(1.5,1.35,1.35),(2.5,.12,.12)],mat(tex='bannerq',tint='#c9a080',rough=.95),g,uv=.0+.2),.02); plane(.8,1.35,(0,-1.62,.70),emat('#ff9a48',1.6),(-.22,0,0),g); return g
def TR(p,t=0,food=True,gold=False):   # поднос с миской в руках
    g=tray(p.body,(0,-.46,1.03)); b=bowl(g,(0,0,.012),gold); return g,b
def carrytray(p,g,z=1.03,y=-.46,b=0,x=0): g.location=(x,y,z+b); p.L=V((x-.215,y+.03,z-.005+b)); p.R=V((x+.215,y+.03,z-.005+b)); p.eh=[V((-.7,.5,-.7)),V((.7,.5,-.7))]
@shot
def s_supper():
    camp(); [tent((x,y,0),r_,1.1) for x,y,r_ in((-4.2,7,.3),(4.4,8.5,-.3),(-3.4,13,.2),(3.6,15,-.2))]; p=ME(hands=('hold','hold')); g,bw=TR(p); G=[SOL(i%3) for i in range(3)]; G=[group(q.root) for q in G]; [ginst(G[i%3],(s*1.35,-7+2.6*i,0),(0,0,-s*(pi/2-.35))) for i in range(6) for s in(-1,1)]; B=[brazier((s*1.95,-5.6+3.9*i,0),95,1.1) for i in range(3) for s in(-1,1)]; LK=light('AREA',(-.9,-1.6,1.5),16,'#ffb870',.4); LR=light('AREA',(1.0,1.2,2.0),50,'#86a6ff',.4); st=Steam(lambda:V((0,p.root.location.y-.46,1.22)),3,.17,.18); c=Cam(38)
    def u(t,k):
        y=.6-1.25*t; p.root.location=(0,y,0); b=p.walk(t*1.55,.20,arms=False); carrytray(p,g,b=b*.6); p.live(t,(-.5+1.0*ss(t,.75,1.05),-.1+.0),.05,brow=.5,yaw=-.28+.56*ss(t,.75,1.15),k=.35,dz=b,lean=.02); tuck(p); p.face(smile=-.5); [f(t+i) for i,f in enumerate(B)]; LK.location=(-.9,y-1.6,1.5); aimL(LK,(0,y,1.3)); LR.location=(1.0,y+1.2,2.0); aimL(LR,(0,y,1.4)); st.u(t); q=glide(k); c.look((.45-.40*q,y-2.75+.30*q,1.18+.14*q),(0,y,1.26),.03-.03*q)
    return u
@shot
def s_tocar():
    camp(); car,b,cu,C=carriage((0,2.6,0),pi/2,0); p=ME(loc=(0,0,0),yaw=pi,hands=('hold','hold')); g,bw=TR(p); [tent((x,9,0),r_,1.2) for x,r_ in((-4.5,.3),(4.6,-.3))]; S=[SOL(i,loc=(s*1.55,1.05,0),yaw=s*-.35) for i,s in enumerate((-1,1))]; B=[brazier((s*1.25,.2,0),85,1.0) for s in(-1,1)]; light('AREA',(0,-2.4,2.4),30,'#86a6ff',.7,(0,.5,1.2)); IL=light('POINT',(0,2.9,1.5),30,'#ff8a3a',.2); c=Cam(32)
    def u(t,k):
        cu(t,0,.4); y=.15+.95*k; p.root.location=(.12,y,0); b_=p.walk(t*1.5,.17,arms=False); carrytray(p,g,1.05,b=b_*.6); p.live(t,(0,.1),.05,dz=b_,k=.3); [f(t+i) for i,f in enumerate(B)]; [q.live(t+i,(.5*(1-2*i),0),.2,k=.3,dz=0) for i,q in enumerate(S)]; q=ss(k)*.4+.6*glide(k); c.look((-.85+.45*q,-3.6+1.55*q,1.75+.05*q),(.05,1.6,1.42),-.03+.03*q)
    return u
def cside(yday=False):
    # стенка кареты крупно: проём с шторкой, поднос снизу, рука изнутри
    night(.8); earth(20,20); RD=mat(tex='lacr',rough=.35,spec=.5); BL=mat(tex='lacb',rough=.3,spec=.6); [IK(box((.9,.12,2.4),(s*.98,.05,1.4),BL,.01,uv=.9),.008) for s in(-1,1)]; [IK(box((.10,.16,1.5),(s*.53,.0,1.45),RD,.015),.008) for s in(-1,1)]; [IK(box((1.16,.16,.10),(0,.0,z),RD,.015),.008) for z in(.76,2.18)]; [IK(sph(.022,(s*.53,-.09,.90+.28*i),GOLD(),None,(1,.5,1),10),.003) for s in(-1,1) for i in range(5)]; box((3,.1,3),(0,1.5,1.4),mat('#050304',rough=1),0); box((4,.12,1.0),(0,.12,.12),mat('#0b0708',rough=1),0); cm=mat(tex='curtq',rough=.9,bump=.15); return [curtain2(.52,1.36,(s*.50,.03,.81),cm,None,5,.026,-s,(0,0,0),12) for s in(-1,1)]
def armpose(g,p,tg_x,rot): g.location=p; g.rotation_euler=rot
@shot
def s_hand1():
    C=cside(); g,RG=bighand('young','c_emps',(.30,.42),spread=1.05); g.scale=(.86,)*3; RG.location=V(RG.location)+V((-.002,.010,-.034)); ty=tray(None,(0,-.78,1.10)); bw=bowl(ty,(0,.0,.012),s=1.05); S=mat('#c99a78',tex='skin_q1',rough=.6); H=[]
    for s in(-1,1): h=hand(S,s,'hold',lambda o,k=1: ink(o,.004*k),1.2); h.parent=ty; h.location=(s*.23,.02,.03); h.rotation_euler=(-.35,s*.25,0); IK(loft([(0,.05,.05),(-.05,.075,.09),(-.7,.10,.12)],mat(tex='c_servs',rough=.9),ty,(s*.255,-.02,-.03),(.55,s*-.25,0),seg=20,cap=False),.005)
    st=Steam(lambda:(0,-.78,1.24),3,.15,.30); light('AREA',(-1.0,-1.9,2.0),24,'#ffbf80',.35,(0,-.3,1.25)); light('AREA',(1.2,-1.3,2.1),16,'#86a6ff',.4,(0,-.3,1.3)); c=Cam(42); tm=A('hand1',38.40)
    def u(t,k):
        o=ss(t,.40,.95); a=ss(t,.62,1.32); w=.006*math.sin(t*2.6); C[0][1](.05+.30*o,t,.010); C[1][1](.05+.42*o,t+2,.010); ty.location=(.0+w,-.78,1.10+.006*math.sin(t*3.1)); p0,p1=V((.05,.60,1.62)),V((.035,-.40,1.485)); g.location=p0.lerp(p1,a)+V((.004*math.sin(t*5),0,.05*math.sin(a*pi))); g.rotation_euler=(-1.40+.18*a,.06*(1-a),.05*(1-a)); st.u(t); q=ss(k)*.4+.6*glide(k); c.look((-.52+.44*q,-2.35+.42*q,1.66-.06*q),(0,-.2,1.42-.05*q),.05-.05*q)
    return u
@shot
def s_take():
    C=cside(); g,RG=bighand('young','c_emps',(.50,.62),spread=1.05); g.scale=(.86,)*3; RG.location=V(RG.location)+V((-.002,.020,-.034)); ty=tray(None,(0,-.78,1.10)); bw=bowl(None,(0,0,0),s=1.05); S=mat('#c99a78',tex='skin_q1',rough=.6)
    for s in(-1,1): h=hand(S,s,'hold',lambda o,k=1: ink(o,.004*k),1.2); h.parent=ty; h.location=(s*.23,.02,.03); h.rotation_euler=(-.35,s*.25,0); IK(loft([(0,.05,.05),(-.05,.075,.09),(-.7,.10,.12)],mat(tex='c_servs',rough=.9),ty,(s*.255,-.02,-.03),(.55,s*-.25,0),seg=20,cap=False),.005)
    light('AREA',(-1.0,-1.9,2.0),24,'#ffbf80',.35,(0,-.3,1.25)); light('AREA',(1.2,-1.3,2.1),16,'#86a6ff',.4,(0,-.3,1.3)); c=Cam(46)
    def u(t,k):
        d=ss(t,.0,.26); l=ss(t,.26,.90); cl_=ss(t,.72,1.0); C[0][1](.35-.34*cl_,t,.012+.03*cl_*(1-cl_)*4); C[1][1](.47-.45*cl_,t+2,.012+.03*cl_*(1-cl_)*4); ty.location=(0,-.78,1.10-.015*ss(t,.24,.34)+.010*ss(t,.34,.6)); B0=V((0,-.78,1.112)); B1=V((.03,.72,1.38)); bp=B0.lerp(B1,ss(l)**1.0); bp.z+=.10*math.sin(l*pi*.9); bw.location=bp; bw.rotation_euler=(-.08*math.sin(l*pi),0,0); g.location=bp+V((.01,.305,.250+.075*(1-d))); g.rotation_euler=(-1.10-.10*(1-d),0,0); hide(bw,l>.985); hide(g,l>.985); q=glide(k); c.look((-.10+.12*q,-1.98-.10*q,1.62-.02*q),(0,-.2,1.38),.0+.02*q)
    return u
def macro(kind):
    sky('#0a0706',.3); C=cside(kind=='old') if 0 else None; cm=mat(tex='curtq',rough=.9,bump=.15); cu=[curtain2(1.0,1.6,(s*.95,.55,.55),cm,None,7,.04,-s,(0,0,0),6) for s in(-1,1)]; bw=bowl(None,(0,0,.60),s=1.55); g,RG=bighand(kind,'c_emps',(.62,.55) if kind!='old' else (.55,.60),spread=1.12); g.location=(.02,.315,.985); g.rotation_euler=(-1.02,0,0); st=Steam(lambda:(0,-.05,.80),2,.16,.16); return cu,bw,g,RG,st
@shot
def s_oldh():
    cu,bw,g,RG,st=macro('old'); light('AREA',(-.8,-1.1,1.7),16,'#ffe0b0',.3,(0,0,.85)); light('AREA',(.9,-.3,1.5),10,'#c0d0ff',.4,(0,0,.85)); c=Cam(50)
    def u(t,k): [f(.30,t+i,.01) for i,(o,f) in enumerate(cu)]; st.u(t); g.rotation_euler=(-1.02+.012*math.sin(t*23)*.6+.01*math.sin(t*3),.012*math.sin(t*19),.02*math.sin(t*1.7)); q=glide(k); c.look((-.34+.30*q,-1.12+.16*q,1.30-.04*q),(.0,.02,.755),.04-.04*q)
    return u
@shot
def s_newh():
    cu,bw,g,RG,st=macro('young'); light('AREA',(-.8,-1.1,1.7),16,'#ffcf98',.3,(0,0,.85)); light('AREA',(.9,-.3,1.5),16,'#86a6ff',.4,(0,0,.85)); c=Cam(50); b0=V(RG.location); tm=A('newh',42.68)
    def u(t,k): [f(.30,t+i,.01) for i,(o,f) in enumerate(cu)]; st.u(t); a=ss(t,.55,.80); g.rotation_euler=(-1.02-.10*math.sin(cl((t-.45)/.45)*pi),0,.02*math.sin(t*1.7)); RG.location=b0+V((-.004,.030,-.034))*back(t,.56,.92,1.6)*(t>.56); RG.rotation_euler=(-.62+.25*a,.35*a,0); q=glide(k); e=ss(t,tm-.15,tm+.35); c.look((-.04-.02*q,-.96+.10*q-.0*e-.16*e,1.26-.03*q),(.0-.015*e,.02,.755+.03*e),.0)
    return u

# ================================================================ ЖАРА
def sunhaze(): sky_grad('#f6c06a','#7a8a9c',1.05,0,.45); return light('SUN',(0,0,20),4.2,'#ffdca0',.03,(4,9,-3))
@shot
def s_heat():
    sky_grad('#ff9a3c','#a8462a',1.0,0,.5); o,H=hills(260,160,5,(0,90,-2),60); floor(200,60,mat('#5a2c18',rough=1),(0,-8,-.02),1); s_=disc(19,(5,170,17),emat('#ffe9a8',3.6),None,64); disc(27,(5,171,17),emat('#ffb050',1.2,.45),None,64); car,b,cu,C=carriage((0,14,0),-pi/2,2,lit=False); G,mu=marchers(2); S=[(ginst(G[i%2],(0,0,0),(0,0,-pi/2)),x,y) for i,(x,y) in enumerate(((-3.2,13.4),(-4.6,14.6),(-6.0,13.2),(5.2,13.0),(6.4,14.4),(7.6,13.2)))]; FG=fishgroups(); fg,fb,fu=cart(FG,(0,14,0),-pi/2,True,40); BN=[banner(None,(0,13.6,0),3.6) for _ in range(2)]; light('SUN',(0,0,20),1.2,'#ffb060',.05,(-2,-9,-3)); c=Cam(40)
    def u(t,k):
        X=-2.6+1.5*t; car.location=(X,14,0); cu(t,1.5); fg.location=(X-6.6,14,0); fu(t,1.5); mu(t); [setattr(o,'location',(X+x*1.0+(.8 if x>0 else 0),y,0)) for o,x,y in S]; [f(t+i,1) or setattr(g,'location',(X+x,13.4,0)) for i,((g,f),x) in enumerate(zip(BN,(4.4,-2.6)))]; q=glide(k); c.look((.4-.5*q,-6.5+1.0*q,1.0),(.3,14,4.6),.02-.02*q)
    return u
def yard(cx=1.0,cy=2.9,night_=False,horses=0):
    sunhaze(); hills(140,60,7,(0,60,-1.4),34); earth(70,70); return carriage((cx,cy,0),.35,horses)
@shot
def s_smell():
    car,b,cu,C=yard(.75,2.8); m=ME(loc=(-.08,0,0),yaw=.12,hands=('open','open')); fl=Flies(10,(.05,-.12,1.62),(.36,.22,.20),.006); W=[Steam((lambda x=x,z=z:(x,.5,z)),3,.34,.36,'#8fb04a',(-.45,-.35,.12),1.4) for x,z in((.75,1.25),(.55,1.05))]; DR=[sph(.0085,(0,0,0),mat('#dff0ff',rough=.05,spec=1,emit=.2,ecol='#cfe8ff'),m.head,(1,.6,1.5),10) for _ in range(4)]; light('AREA',(-1.0,-1.9,1.9),24,'#fff0d0',.4,(0,0,1.5)); light('AREA',(1.3,.9,2.0),50,'#a8c8ff',.4,(0,0,1.5)); c=Cam(48)
    def u(t,k):
        cu(t,0,.3); fl.u(t); [w.u(t+i*.2) for i,w in enumerate(W)]; a=ss(t,.55,.85); m.R=mix(V((.27,-.06,.8)),V((.045,-.245,1.44)),a); m.eh[1]=V((.9,.1,-.6)); m.hr[1]=(0,0,1.3*a); m.L=V((-.27,-.06,.75)); sn=max(0,math.sin(t*16))*(t<.6); m.live(t,(.75*ss(t,.15,.35),-.1),.25*(1-a)+.55*a,yaw=.30*ss(t,.1,.4)-.35*a,pitch=-.12*(1-a)-.05*sn+.05*a,k=.4,brow=-.6*a+.6*(1-a),anger=.55*a,dz=0,blink=False); m.face(smile=-1.0,open=.1*sn*(1-a),w=.8); m.nose.scale=(1+.12*sn,1,1)
        for i,o in enumerate(DR): z=.36-((t*.16+i*.09)%.26); x=(-.115,.10,-.05,.125)[i]; o.location=(x,m.front(z,x)-.004,z)
        q=glide(k); c.look((-.50+.42*q,-1.95+.42*q,1.48),(.04,0,1.50),.05-.05*q)
    return u
@shot
def s_fcart():
    car,b,cu,C=yard(1.05,2.2); FG=fishgroups(); fg,fb,fu=cart(FG,(-.95,0,0),-.0,False,80); fg.rotation_euler=(0,0,.35+pi); S=[SOL(i,sp=False,hands=('fist','fist')) for i in range(2)]; fl=Flies(18,(0,0,0),(.7,.7,.4)); m=ME(loc=(.35,-.55,0),yaw=pi-.5); du=[Puff((lambda i=i:(fg.location.x+.5*(i%2)-.2,fg.location.y+.3*i-.3,.12)),.9,i*.2,.7,(.2,-.7,.3),.25) for i in range(4)]; [p.m.node_tree.nodes['EM'].inputs[0].__setattr__('default_value',(*lin('#e0b884'),1)) for p in du]; light('AREA',(-2.0,-3.5,2.6),130,'#fff0d0',.8,(-.4,.4,1)); c=Cam(33)
    def u(t,k):
        cu(t,0,.3); e=eo(t,.0,1.45); D_=V((math.sin(.35),-math.cos(.35),0)); P=V((-.62,1.05,0))+D_*(-4.4*(1-e))*-1*-1; v=4.4*3*(1-cl(t/1.45))**2/1.45; fg.location=P; dist=4.4*e; [setattr(w,'rotation_euler',(-dist/.6,0,0)) for w in fg.children if 0]; fu(dist/1.0,1.0,1-.7*e); j=.05*math.exp(-max(0,t-1.3)*6)*math.sin(max(0,t-1.3)*18)*(t>1.3); fb.rotation_euler=(j,0,0)
        for i,s in enumerate(S): off=V((math.cos(.35),math.sin(.35),0))*(-.45+.9*i); s.root.location=P+D_*-1.62+off; s.root.rotation_euler=(0,0,.35); w=ss(t,1.1,1.5); ph=dist*.75+i*.5; s.stand(ly=-.18+.0,ry=.1) if w>=1 else s.walk(ph,.24*(1-w)+.02,arms=False); s.L=V((-.22,-.50,1.02)); s.R=V((.22,-.50,1.02)); s.eh=[V((-.8,.3,-.4)),V((.8,.3,-.4))]; s.live(t+i,(0,-.2),.2,lean=.24*(1-w)+.03,k=.3,anger=.4,pitch=-.15*(1-w)); s.face(smile=-.8,open=.15)
        fl.c=P+V((0,0,1.55)); fl.u(t); [p.u(t) for p in du]; m.live(t,(0,0),.05,yaw=.4-.5*ss(t,.3,1.2),k=.4,dz=0); q=ss(k)*.4+.6*k; c.look((-2.7+1.5*q,-5.0+.4*q,.95+.65*q),(-.1+.1*q,.9,1.12),-.04+.04*q)
    return u
@shot
def s_real():
    car,b,cu,C=yard(1.15,2.4); FG=fishgroups(); fg,fb,fu=cart(FG,(-1.25,1.9,0),.2,False,70); m=ME(loc=(0,0,0),yaw=0); fl=Flies(9,(0,.6,1.6),(.7,.4,.35)); light('AREA',(-1.0,-1.8,1.9),22,'#fff0d0',.4,(0,0,1.5)); LB=light('AREA',(1.2,.9,2.0),44,'#a8c8ff',.4,(0,0,1.5)); c=Cam(30)
    def u(t,k):
        cu(t,0,.2); fu(t,0,.1); fl.u(t); a=ss(t,.10,.24)-2*ss(t,.38,.52)+ss(t,.72,.84); e=ss(t,.68,.92); m.live(t+.4,(-.95*a,0),.12-.30*e,brow=.2+1.5*e,yaw=-.24*(ss(t,.12,.34)-2*ss(t,.40,.62)+ss(t,.72,.95)),k=.25,dz=0,blink=False,pitch=-.05*e); m.face(smile=-.7,open=.32*e,w=.8); m.L=V((-.27,-.06,.75)); m.R=V((.27,-.06,.75)); q=ss(k)*.6+.4*k; d=mix(3.4,1.05,q); L=mix(62,24,q); c.look((.12-.12*q,-d,1.50+.02*q),(0,0,1.52),.0,lens=L)
    return u
# ================================================================ МЁРТВ
@shot
def s_dead():
    sky('#0a0808',.3); BL=mat(tex='lacb',rough=.4); box((2.6,.1,2.6),(0,1.25,1.2),BL,0,uv=.7); [box((.1,2.6,2.6),(s*1.12,0,1.2),mat(tex='lacr',rough=.5),0,uv=.6) for s in(-1,1)]; box((2.4,2.6,.1),(0,0,2.38),mat(tex='c_emp',rough=.8),0,uv=.8); box((2.4,1.0,.46),(0,.82,.23),mat(tex='curtq',rough=.9),.05,uv=.9); floor(3,4,mat(tex='lacr',rough=.4),(0,0,0),.6); W=mat(tex='latt',rough=.7,emit=1.6,ecol='#ffd9a0',etex='latt_e'); plane(.62,.60,(-.40,1.19,1.72),W)
    e=EMP(loc=(-.36,.62,0),skin='dead',seed=7); e.sit(.44); y=EUN(loc=(.46,.62,0),skin='q1',hc='#101014',old=False,beard=None,hands=('hold','hold'),eyeR=.048,yaw=-.12); y.sit(.44); bw=bowl(y.body,(0,0,0),s=1.0); cu=[curtain2(.62,2.3,(s*.98,-1.2,.0),mat(tex='curtq',rough=.9),None,5,.04,-s,(0,0,0),6) for s in(-1,1)]; fl=Flies(12,(-.36,.30,1.60),(.34,.26,.26),.0062); W2=Steam(lambda:(-.36,.35,1.5),3,.30,.24,'#8fb04a',(.05,-.2,.35),1.4); light('SPOT',(-.2,-3.4,2.0),260,'#ffe2b0',.1,(-.2,.6,1.1),44); KE=light('AREA',(-.9,-.6,1.9),26,'#c8e8b8',.3,(-.36,.6,1.5)); light('AREA',(.95,-.5,2.0),22,'#ffc080',.3,(.46,.6,1.4)); c=Cam(38); td=A('dead',49.84)
    def u(t,k):
        [f(.18+.45*ss(t,.0,.45),t+i,.02) for i,(o,f) in enumerate(cu)]; q=t-td; n=ss(t,td-.04,td+.26); bn=n+.10*math.exp(-max(0,q-.2)*5)*math.sin(max(0,q-.2)*14)*(q>.2); e.sw(t,.02+.22*math.exp(-max(0,q)*2.2)*(q>0)); e.look(0,-.15,.50+.10*n); e.L=V((-.24,-.34,.90)); e.R=V((.24,-.34,.90)); e.pose(-.08,.02+.16*bn,.34*bn,.05*bn,.05*bn,0,e.sitz); e.face(smile=-.6,open=.22+.25*n,w=.8)
        ch=.5+.5*math.sin(t*13); up=.5+.5*math.sin(t*6.5); y.L=V((-.05,-.30,1.20)); y.R=V((.10,-.26,1.27+.10*up)); bw.location=(-.02,-.30,1.19); y.live(t,(-.55+1.4*ss(t,1.35,1.5),.2),.10,yaw=.30-.22*ss(t,1.38,1.65),pitch=.12-.12*ss(t,1.38,1.6),k=.3,dz=y.sitz,blink=False); y.face(open=.30*ch*(1-ss(t,1.35,1.5)),w=.85,smile=-.2); fl.u(t); W2.u(t); q2=ss(k)*.5+.5*glide(k); c.look((.28-.24*q2,-3.15+1.55*q2,1.36+.06*q2),(-.02-.10*q2,.6,1.20),.03-.03*q2)
    return u
# ================================================================ «ЧЕМ ПАХНЕТ?»
def nyard(cx=1.2,cy=2.6): camp(); r=carriage((cx,cy,0),.35,0); return r
@shot
def s_steps():
    car,b,cu,C=nyard(-1.5,3.0); m=ME(loc=(-.24,-.9,0),yaw=.0,line=.007); y=EUN(loc=(.42,3.6,0),yaw=.0,hands=('relax','hold')); ln,LP,LL=lantern(None,(0,0,0),70); FG=fishgroups(); r=random.Random(2); [ginst(FG[i%3],(r.uniform(-1,1.1),r.uniform(-.6,2.2),.05),(pi/2,0,r.random()*6),1.1) for i in range(5)]; light('AREA',(-1.0,-2.6,1.0),9,'#86a6ff',.5,(-.2,-.9,.4)); c=Cam(34)
    def u(t,k):
        y_=3.7-1.35*t*1.35; y.root.location=(.42,y_,0); b_=y.walk(t*1.55,.17); y.R=V((.34,-.30,.86)); y.eh[1]=V((.8,.3,-.4)); y.L=V((-.27,-.06,.74)); y.live(t,(0,0),.4,dz=b_,k=.3); sw=.12*math.sin(t*1.55*2*pi); ln.location=(.42+.36,y_-.32,.56); ln.rotation_euler=(sw,0,0); LL.data.energy=70*(1+.08*nz(t*7)); m.live(t,(0,0),.05,dz=0,k=.2); m.stand(); q=ss(k)*.4+.6*k; c.look((.42-.44*q,-2.45+.12*q,.22+.10*q),(-.02,.6,.40+.12*q),.05-.05*q)
    return u
def duo(yz=1.16):
    car,b,cu,C=nyard(-1.7,3.0); m=ME(loc=(-.12,0,0),yaw=.0); y=EUN(loc=(.30,.44,0),yaw=-.16,h=yz,hands=('relax','hold')); ln,LP,LL=lantern(None,(.52,-.20,1.12),26,s=.95); return cu,m,y,ln,LP,LL
@shot
def s_whatsm():
    cu,m,y,ln,LP,LL=duo(); light('AREA',(-1.2,-1.4,1.8),9,'#86a6ff',.4,(-.1,0,1.5)); light('AREA',(-1.2,1.4,2.2),30,'#86a6ff',.4,(0,.3,1.6)); c=Cam(44)
    def u(t,k):
        cu(t,0,.2); a=ss(t,.0,.42); y.root.location=(.62-.33*a,.62-.20*a,0); tk=(t>.10)*(t<.80); y.R=V((.20,-.52,.92+.08*a)); y.L=V((-.27,-.06,.74)); y.live(t,(-.72,-.18),.34,yaw=-.42*a,pitch=.18*a,roll=-.12*a,lean=.10*a,k=.3,dz=0,anger=.4,blink=False); y.face(smile=.9,open=(.18+.30*abs(math.sin(t*13)))*tk,w=1.05); ln.location=(.62-.33*a+.27,-.22,1.02+.16*a); ln.rotation_euler=(.06*math.sin(t*5),.05*math.sin(t*4),0); LL.data.energy=26*(1+.10*nz(t*7)); m.live(t,(.95*ss(t,.10,.22),.0),-.12,brow=1.2,yaw=.0,k=.25,dz=0,blink=False,lean=-.01); m.face(smile=-.8,open=.06); q=glide(k); c.look((-.30+.26*q,-2.05+.36*q,1.52),(.08,.1,1.56),-.04+.04*q)
    return u
@shot
def s_fishy():
    cu,m,y,ln,LP,LL=duo(); light('AREA',(-1.0,-1.6,1.8),16,'#ffc890',.35,(-.1,0,1.5)); light('AREA',(-1.2,1.4,2.2),30,'#86a6ff',.4,(0,.3,1.6)); f=fish(1); f.parent=m.body; f.scale=(1.05,)*3; c=Cam(46); DR=[sph(.0085,(0,0,0),mat('#dff0ff',rough=.05,spec=1,emit=.2,ecol='#cfe8ff'),m.head,(1,.6,1.5),10) for _ in range(3)]
    def u(t,k):
        cu(t,0,.2); y.R=V((.20,-.52,1.00)); y.L=V((-.27,-.06,.74)); y.live(t+1,(-.72,-.18),.40,yaw=-.42,pitch=.18,roll=-.12,lean=.10,k=.3,dz=0,anger=.4); y.face(smile=.5); ln.location=(.56,-.22,1.18); ln.rotation_euler=(.05*math.sin(t*5),.05*math.sin(t*4),0); LL.data.energy=24*(1+.10*nz(t*7)); a=back(t,.02,.36,1.2) if t>.02 else 0; h=V((-.10,-.38,mix(.80,1.14,a))); m.L=h; m.eh[0]=V((-.8,.2,-.6)); m.R=V((.27,-.06,.75)); f.location=h+V((.04,-.05,.02)); f.rotation_euler=(.10,-1.15+.10*math.sin(t*11)*math.exp(-t*2.0),-.15); tk=(.18<t<.48)*1.0+(.70<t<1.20)*.6; sm=ss(t,.50,.72); m.live(t,(0,0),.02,brow=1.1,yaw=.05,k=.35,dz=0,blink=t>1); m.face(smile=.9*sm-.4*(1-sm),open=.40*abs(math.sin(t*12))*tk,w=.95)
        for i,o in enumerate(DR): z=.36-((t*.14+i*.09)%.22); x=(-.115,.10,-.05)[i]; o.location=(x,m.front(z,x)-.004,z)
        q=glide(k); c.look((.14-.20*q,-1.72+.16*q,1.45),(.03,0,1.46),.03-.03*q)
    return u
@shot
def s_smart():
    camp(); y=EUN(loc=(0,0,0),yaw=.0,h=1.12,hands=('relax','hold')); ln,LP,LL=lantern(None,(.05,-.44,1.30),18,s=.95); RB=light('AREA',(-1.0,1.0,2.1),22,'#86a6ff',.4,(0,0,1.7)); RC=light('AREA',(1.0,1.0,2.1),22,'#86a6ff',.4,(0,0,1.7)); c=Cam(54); pf=Puff(lambda:(.05,-.48,1.45),1.2,0,.30,(.05,.0,.3),.4)
    def u(t,k):
        o=ss(t,.62,.72); ln.location=(.06,-.46,1.20+.10*ss(t,.0,.5)); LL.data.energy=18*(1-o)*(1+.1*nz(t*8)); LP.node_tree.nodes['EM'].inputs[1].default_value=2.0*(1-.985*o); y.R=V((.10,-.40,1.24)); y.L=V((-.27,-.06,.74)); w=ss(t,.18,.45); y.live(t+.2,(0,-.05),.28+.12*w,yaw=.10-.10*w,pitch=.06+.05*ss(t,.52,.64),k=.25,dz=0,anger=.25,blink=False,brow=.2*w); y.face(smile=.2+1.5*w,open=.20*(.05<t<.30)*abs(math.sin(t*14))+.16*ss(t,.55,.62)*(1-ss(t,.70,.78)),w=1.0+.30*w*(1-ss(t,.54,.62)*(1-ss(t,.70,.8)))); pf.u(t-.68) if t>.68 else pf.o.__setattr__('location',(0,0,-9)); q=glide(k); c.look((.22-.20*q,-1.70+.22*q,1.66),(.0,0,1.70),.03-.03*q)
    return u
@shot
def s_trust():
    camp(); car,b,cu,C=carriage((0,4.2,0),pi/2,0); y=EUN(loc=(.62,0,0),yaw=-pi/2+.42,h=1.10,hands=('hold','hold')); m=ME(loc=(-.56,0,0),yaw=pi/2-.42,hands=('hold','hold')); g=tray(None,(0,0,1.1)); bw=bowl(g,(0,0,.012),True,s=1.15); st=Steam(lambda:(g.location.x,g.location.y,1.38),3,.18,.30,'#ffe2a8'); S=[SOL(i,loc=(x,1.9,0),yaw=-.1*x) for i,x in enumerate((-1.15,1.2))]; B=[brazier((s*1.5,.9,0),70,1.0) for s in(-1,1)]; GL=light('POINT',(0,-.25,1.40),9,'#ffd070',.08); light('AREA',(0,-2.6,2.4),34,'#ffcf98',.7,(0,0,1.3)); light('AREA',(-1.5,1.3,2.3),40,'#86a6ff',.5,(0,0,1.4)); light('AREA',(1.5,1.3,2.3),40,'#86a6ff',.5,(0,0,1.4)); c=Cam(32)
    def tohand(p,w): Ri=Matrix.Rotation(-p.root.rotation_euler.z,3,'Z'); q=Ri@(V(w)-V(p.root.location)); return q/p.root.scale[0]
    def u(t,k):
        a=ss(t,.30,.95); X=mix(.16,-.10,a); g.location=(X,-.16,1.10+.02*math.sin(a*pi)); [f(t+i) for i,f in enumerate(B)]; [q.live(t+i,(.3*(1-2*i),0),.2,k=.2,dz=0) for i,q in enumerate(S)]; cu(t,0,.2); r=ss(t,1.0,1.3); y.R=mix(tohand(y,(X+.14,-.30,1.10)),V((.2,-.28,.95)),r); y.L=mix(tohand(y,(X+.14,.00,1.10)),V((-.2,-.28,.95)),r); m.L=mix(V((-.2,-.25,.95)),tohand(m,(X-.17,-.30,1.09)),ss(t,.1,.35)); m.R=mix(V((.2,-.25,.95)),tohand(m,(X-.17,.00,1.09)),ss(t,.1,.35)); y.live(t,(.0,-.1),.35,k=.3,dz=0,pitch=.08+.10*math.sin(cl((t-.5)/.6)*pi),anger=.2); y.face(smile=.9); m.live(t,(0,-.5+.5*ss(t,1.0,1.2)),.05,brow=.8,k=.4,dz=0,pitch=.12-.12*ss(t,1.0,1.3)); m.face(smile=-.6); st.u(t); GL.location=(X,-.35,1.42); q=glide(k); c.look((.35-.45*q,-3.0+.42*q,1.62-.10*q),(.02,0,1.32),-.03+.03*q)
    return u

# ================================================================ ГРОБНИЦА
def stars(xr,yr,z,n=70,seed=4,s=.02):
    r=random.Random(seed); E=emat('#dff0ff',9)
    for i in range(n): sph(s*r.uniform(.6,1.7),(r.uniform(-xr,xr),r.uniform(*yr),z+r.uniform(-.25,.1)),E,seg=6)
def gateway(yg,w=1.5,h=2.4,zb=2.4,out=True,beyond=-1,pw=260):
    S=mat(tex='stoneq',rough=.95,bump=.4); [IK(box((2.6,1.0,4.8),(s*(w/2+1.3),yg,2.4),S,.03,uv=.5),.018) for s in(-1,1)]; IK(box((w+.02,1.0,2.4),(0,yg,h+1.2),S,.02,uv=.5),.016); [IK(box((.22,1.14,h+.1),(s*(w/2+.09),yg,h/2),mat(tex='gateq',rough=.9,bump=.3),.02,uv=.6),.014) for s in(-1,1)]; IK(box((w+.62,1.16,.34),(0,yg,h+.16),mat(tex='gateq',rough=.9,bump=.3),.02,uv=.6),.014)
    sl=slab(w-.02,h+.2,(0,yg,0),.42); L=None
    if out: plane(5,5,(0,yg+beyond*2.6,1.5),emat('#5f8fe8',1.15)); L=light('AREA',(0,yg+beyond*1.6,2.0),pw,'#8fb4ff',1.2,(0,yg-beyond*3,.2))
    def z(b): sl.location.z=b+(h+.2)/2
    z(zb); return z,L,sl
def corridor(G,y0,y1,step=1.15,cols=(1.42,2.25,3.1),yaw=0,skip=None,H=4.6,st=True,seed=3,rv=True):
    sky('#04070b',.45); floor(14,y1-y0+14,mat(tex='brickq',rough=.7,bump=.35,spec=.4),(0,(y0+y1)/2,0),.45); R=mat(tex='rammed',rough=1); [box((.4,y1-y0+14,H+.6),(s*4.3,(y0+y1)/2,(H+.6)/2),R,0,uv=.3) for s in(-1,1)]; box((9,y1-y0+14,.2),(0,(y0+y1)/2,H+.35),mat('#0a0c12',rough=1),0); W=mat(tex='lacb',rough=.6)
    for i in range(int((y1-y0)/3.4)+2): IK(box((8.8,.26,.30),(0,y0+3.4*i,H+.05),W,.02,uv=.6),.012)
    if st: stars(3.8,(y0,y1),H-.25,70)
    M=None
    if rv: M=mercury('rv',.8); [ribbon(lambda u,s=s:(s*.86,y0-3+(y1-y0+6)*u),.34,M,.012,40) for s in(-1,1)]; [IK(box((.06,y1-y0+6,.07),(x*s,(y0+y1)/2,.03),mat(tex='stoneq',rough=.9),.01,uv=.6),.006) for s in(-1,1) for x in(.66,1.06)]
    ys=[y0+step*i for i in range(int((y1-y0)/step)+1)]; army(G,[s*c for c in cols for s in(-1,1)],ys,0,yaw,skip or (lambda i,j:False),seed); return M
def bolt(): g=empty(); IK(cyl(.009,.62,(0,0,0),mat('#8a6a44',rough=.6),g,(0,pi/2,0),seg=8),.003); IK(loft([(0,.016,.016),(.09,.001,.001)],METAL('#aeb8c0',.25),g,(.31,0,0),(0,pi/2,0),seg=8),.002); [prism([(-.31,0),(-.20,0),(-.22,s*.035),(-.32,s*.035)],.004,mat('#b3251f'),g) for s in(-1,1)]; tr=emat('#dfeaff',1.3,.30); o=cyl(.006,1.3,(-.95,0,0),tr,g,(0,pi/2,0),seg=6); o.visible_shadow=False; return g
@shot
def s_tomb():
    night(.9); moonlight(1.5,(-5,5,-5)); earth(120,120); moon((9,60,33),5.5); IK(frust([(0,26,20),(9,15,11),(17,6,4),(18.5,3.0,2)],mat(tex='dryq',tint='#7a7f9a',rough=1,bump=.3),None,(0,27,0),uv=.12),.05); zz,LO,sl=gateway(6.6,2.0,3.0,2.35,False); IK(box((9.4,1.1,.5),(0,6.6,5.0),mat(tex='gateq',rough=.9,bump=.3),.03,uv=.5),.02); IK(frust([(5.2,5.0,.95),(5.7,4.9,.9),(6.5,3.6,.25)],mat(tex='roofq',rough=.8),None,(0,6.6,0),uv=.4,lift=.18),.02); box((4,.2,4),(0,12.5,1.5),emat('#ff8a30',1.5),0); [box((.2,6,4),(s*1.1,9.8,1.5),mat(tex='rammed',rough=1),0,uv=.4) for s in(-1,1)]; light('AREA',(0,8.5,2.2),420,'#ff8a34',1.0,(0,2,0)); m=ME(yaw=pi,hands=('hold','hold')); g,bw=TR(m,gold=True); GG=[group(SOL(i).root) for i in range(3)]; [ginst(GG[i%3],(s*1.75,-2.4+1.9*i,0),(0,0,-s*(pi/2-.25))) for i in range(4) for s in(-1,1)]; B=[brazier((s*2.7,5.4-3.6*i,0),180,1.35) for i in range(2) for s in(-1,1)]; EM=[sph(.02,(0,0,-1),emat('#ffb050',8),seg=6) for _ in range(20)]; light('AREA',(-.8,-3.6,3.0),26,'#8fa8ff',.6,(0,0,1)); c=Cam(30)
    def u(t,k):
        y=-.4+1.15*t; m.root.location=(0,y,0); b=m.walk(t*1.45,.20,arms=False); carrytray(m,g,b=b*.6); m.live(t,(0,.5),.0,dz=b,pitch=-.18*ss(t,.2,.9),k=.3); [f(t+i) for i,f in enumerate(B)]
        for i,o in enumerate(EM): q=((t*.5+i*.137)%1); s=(-1,1)[i%2]; o.location=(s*2.7+.5*math.sin(i*3+q*5),5.4-3.6*((i//2)%2)+.2*math.sin(i),1.6+2.6*q)
        q=glide(k); c.look((.55-.55*q,-4.4+1.2*q,.65+1.55*q),(0,6.0,3.6-.35*q),.03-.03*q)
    return u
@shot
def s_rivers():
    sky('#04070c',.5); M=mercury('rv',1.2); P=lambda u:(1.5*math.sin(u*7.0)+.5*math.sin(u*15+1),-6+44*u); ribbon(P,lambda u:2.2+.5*math.sin(u*19),M,.02,150); floor(60,90,mat(tex='rammed',rough=1,bump=.5),(0,20,0),.18); r=random.Random(6); HM=mat(tex='rammed',rough=1); HL=[hall(1.7,1.2,.7,2,2.6,.25,4,.012) for _ in range(1)]; HG=group(HL[0][0] if isinstance(HL[0],tuple) else HL[0])
    for i in range(18):
        u=.10+i*.048; x,y=P(u); s=(-1,1)[i%2]; ginst(HG,(x+s*r.uniform(2.6,3.6),y,.05),(0,0,r.uniform(-.4,.4)),r.uniform(.8,1.3))
    for i in range(26): u=r.random(); x,y=P(u); s=(-1,1)[i%2]; h=r.uniform(.5,1.5); IK(loft([(0,h*1.1,h*.9),(h*.6,h*.5,h*.42),(h*1.1,h*.06,h*.05)],HM,None,(x+s*r.uniform(4.4,8),y,0),(0,0,r.random()*6),seg=7),.014)
    stars(9,(-4,40),6.0,190,8,.035); box((40,90,.1),(0,20,7),mat('#070b16',rough=1),0); BT=[]
    for i,u in enumerate((.20,.34,.50,.66)): g=empty((0,0,0)); IK(loft([(0,.02,.02),(.02,.14,.36),(.10,.18,.46),(.11,.16,.44),(.05,.10,.32)],mat(tex='lacb',rough=.4),g,seg=18),.006); sph(.05,(0,0,.22),emat('#ffb050',16),g,seg=10); light('POINT',(0,0,.34),26,'#ff9a40',.05,parent=g); BT.append((g,u))
    light('AREA',(0,2,5.6),220,'#7fb4ff',3,(0,8,0)); light('AREA',(-5,18,5),240,'#6fe0d0',3,(0,20,0)); light('AREA',(4,8,5),160,'#a08fff',3,(0,12,0)); c=Cam(26)
    def u(t,k):
        flow(M,t,(0,-.9,.35)); q=.55*k+.45*glide(k); a=.045+.13*q; x,y=P(a); x2,y2=P(a+.13); 
        for i,(g,uu) in enumerate(BT): xx,yy=P(uu-.012*t); g.location=(xx,yy,.02+.015*math.sin(t*3+i)); g.rotation_euler=(0,0,.2*math.sin(uu*30))
        c.look((x,y,.60+.35*q),(x2,y2,.62-.10*q),.10*math.sin(q*3-1))
    return u
@shot
def s_army():
    G=claygroups(6); sky('#04070b',.5); floor(60,80,mat(tex='brickq',rough=.8,bump=.35),(0,20,0),.40); xs=[-7.4+1.05*i for i in range(15)]; ys=[1.4*j for j in range(17)]; army(G,xs,ys,0,0,lambda i,j:i in(4,10)); R=mat(tex='rammed',rough=1); [box((.42,40,.95),(xs[i],12,.47),R,0,uv=.4) for i in(4,10)]; box((40,.3,12),(0,27,6),R,0,uv=.2); stars(14,(0,26),7.6,120,3,.035); [light('SPOT',(x,-3+7*i,7.4),1700,'#8fc4ff' if (i+j)%2 else '#ffb870',.4,(x*.8,0+7*i,0),52,.7) for i in range(3) for j,x in enumerate((-4.2,0,4.2))]; light('AREA',(0,-5,3),260,'#ffc890',2,(0,2,1)); c=Cam(28); mt=[plane(9,3,(0,4+6*i,1.2),emat('#7fa8d8',.25,.07,tex='puff',alphatex=True)) for i in range(3)]; [setattr(o,'visible_shadow',False) for o in mt]
    def u(t,k): q=ss(k)*.45+.55*glide(k); [setattr(o.location,'x',.6*math.sin(t*.7+i*2)) for i,o in enumerate(mt)]; c.look((-.55+.85*q,-3.2+1.4*q,1.25+3.3*q),(.10+.2*q,4.6+5*q,1.30-.75*q),-.05+.05*q)
    return u
@shot
def s_faces():
    sky('#04070b',.5); floor(30,20,mat(tex='brickq',rough=.8,bump=.35),(0,3,0),.45); box((30,.3,5),(0,5.6,2.5),mat(tex='rammed',rough=1),0,uv=.3); st=.92; P=[SOL(i,True,sp=False,loc=(i*st,0,0),yaw=.0) for i in range(5)]; G=claygroups(5); army(G,[i*st+.4 for i in range(-3,10)],[1.25,2.4,3.5],0,0,lambda i,j:False,5); [ginst(G[i%5],(i*st,0,0)) for i in(-2,-1,6,7,8)]; IK(box((.72,.60,.07),(5*st,0,.035),mat(tex='stoneq',rough=.9),.015),.012); m=ME(loc=(5*st,-1.0,0),yaw=pi-.25,hands=('relax','hold')); ln,LP,LL=lantern(None,(0,0,0),45,s=.8); K=light('AREA',(-1.2,-1.9,2.2),46,'#ffd2a0',.4,(0,0,1.4)); R_=light('AREA',(1,1.0,2.4),46,'#6fb4ff',.6,(0,0,1.4)); SP=light('SPOT',(5*st,-.2,4.2),260,'#a8d4ff',.10,(5*st,0,0),20,.5); c=Cam(46); DU=[sph(.007,(0,0,-1),emat('#ffe0b0',2.5),seg=6) for _ in range(30)]
    def u(t,k):
        q=mix(ss(k),k,.35); x=-.35+(5*st+.15)*q; x=mix(x,5*st+.0,ss(k,.80,1)); K.location=(x-1.0,-1.9,2.2); aimL(K,(x+.2,0,1.4)); R_.location=(x+1.0,1.0,2.4); aimL(R_,(x,0,1.4)); mx=5*st+.95-.33*ss(k,.55,.95); ay=-pi/2-.30; m.root.location=(mx,-.42,0); m.root.rotation_euler=(0,0,ay); m.R=V((.20,-.40,1.22)); m.live(t,(-.5,-.35*ss(k,.8,1)),.0,brow=1.2,k=.4,dz=0,yaw=-.15); rz=Matrix.Rotation(ay,3,'Z')@V((.20,-.44,1.00)); ln.location=V((mx,-.42,0))+rz; LL.data.energy=45*(1+.08*nz(t*7))
        for i,o in enumerate(DU): o.location=(i*.17+.1*math.sin(t+i),-.5-.4*((i*7)%5)/5,1.0+((i*.37+t*.05)%.8))
        [p.live(0,(0,0),.2,blink=False,k=0,dz=0) for p in P] if t<.02 and 0 else None; q2=ss(k,.62,1); c.look((x-.30*(1-q2)+.05*q2,-1.30-2.2*q2,1.50+.10*q2),(x+.10*(1-q2)+.24*q2,0,1.46-.26*q2),-.04*(1-q2))
    return u
def altar(y=0):
    S=mat(tex='gateq',rough=.9,bump=.3); IK(box((1.7,.8,.86),(0,y,.43),S,.03,uv=.7),.014); IK(box((1.9,.95,.10),(0,y,.91),mat(tex='stoneq',rough=.9),.02,uv=.8),.012); IK(box((3.0,1.3,.35),(0,y+2.2,.5),S,.03,uv=.6),.014); IK(frust([(0,1.35,.55),(.75,1.35,.55),(.80,1.42,.62),(1.02,1.30,.50)],mat(tex='lacb',rough=.3,spec=.6),None,(0,y+2.2,.67),uv=.8),.014); IK(cyl(.21,.03,(0,y+1.63,1.05),GOLD(.3),None,(pi/2,0,0),seg=30),.008); IK(torus(.15,.018,(0,y+1.60,1.05),JADE(),None,(pi/2,0,0)),.004); sph(.05,(0,y+1.60,1.05),mat('#b3201c',rough=.15,spec=.9)); [candle((s*.62,y+.1,.96),.24,14) for s in(-1,1)]
@shot
def s_put():
    G=claygroups(4); corridor(G,-6,6,1.15,(2.3,3.1),st=False,rv=False); altar(0); m=ME(loc=(0,-.92,0),yaw=pi); bw=bowl(None,(0,0,0),True,s=1.25); st=Steam(lambda:(0,-.12,1.12),3,.16,.24,'#ffe2a8'); GL=light('POINT',(0,-.3,1.42),14,'#ffd070',.08); light('AREA',(-1.4,-1.8,2.4),30,'#ffb878',.5,(0,-.4,1.1)); light('AREA',(1.6,1.2,2.6),70,'#6fb4ff',.6,(0,0,1.1)); light('AREA',(-1.6,2.8,3.0),60,'#6fe0d0',.6,(0,2,1)); S=mat('#c99a78',tex='skin_q1',rough=.6); HH=[]
    for s in(-1,1): h=hand(S,s,'hold',lambda o,k=1: ink(o,.004*k),1.25); e=empty(); IK(loft([(.02,.040,.040),(-.04,.066,.074),(-.30,.085,.098),(-1.0,.12,.14)],mat(tex='c_servs',rough=.9),e,seg=22,cap=False),.005); IK(loft([(.012,.062,.068),(-.03,.070,.078),(-.035,.05,.05)],mat('#e8d8bc',rough=.9),e,seg=22,cap=False),.004); HH.append((h,e))
    m.root.hide_render=True; hide(m.root,True); c=Cam(40)
    def u(t,k):
        a=ss(t,.0,.42); z=mix(1.16,.965,a); y=mix(-.62,-.20,a); r=ss(t,.50,.95); bw.location=(0,y,z)
        for s,(h,e) in zip((-1,1),HH): h.location=(s*(.185+.10*r),y-.05-.40*r,z+.05+.05*r); h.rotation_euler=(1.15,0,s*.30); e.location=h.location; e.rotation_euler=(-.95,s*-.30,0)
        st.u(t); GL.location=(0,y-.12,z+.42); q=ss(k)*.4+.6*glide(k); c.look((-.30+.30*q,-1.75+.24*q,1.72-.02*q),(0,.55,1.04),.03-.03*q)
    return u
@shot
def s_gate():
    G=claygroups(5); M=corridor(G,1.3,17,1.15,(1.42,2.25,3.1),yaw=pi); zz,LO,sl=gateway(18.6,1.7,2.6,2.6,True,1,900); [light('AREA',(s*2.2,6+5*i,3.6),60,('#ffb060','#6fb4ff')[(i+(s>0))%2],.8,(s*1.6,6+5*i,0)) for i in range(3) for s in(-1,1)]; m=ME(loc=(.10,0,0),yaw=.0,hands=('relax','hold')); ln,LP,LL=lantern(None,(0,0,0),26,s=.8); light('AREA',(-1.1,-1.8,2.0),20,'#ffc890',.4,(0,0,1.5)); light('AREA',(1.3,1.2,2.2),46,'#7fb4ff',.5,(0,0,1.5)); D=dustcloud(9,(0,18.2,2.4),1.6,3,'#a8b8d8',.5); c=Cam(42); tg=A('gate',66.80); GR=[sph(.02+.02*((i*7)%5)/5,(0,0,-1),mat('#4c4034',rough=1),seg=6) for i in range(22)]
    def u(t,k):
        flow(M,t,(0,-.6,.3)); s=max(0,t-tg); zz(2.6-.05*ss(s,0,.10)-.95*max(0,s-.06)); D(t-tg); j=.012*math.exp(-s*3.0)*(s>0)+.004*(s>0); a=ss(t,tg+.02,tg+.30); b=ss(t,tg+.62,tg+.92); m.R=V((.30,-.24,.98)); ln.location=(.10+.33,-.30,.72); LL.data.energy=26*(1+.1*nz(t*8))
        e=ss(t,.10,.22); m.live(t,(.85*e*(1-b)-.0,.0),.10-.25*a,yaw=(.12*e+1.10*a)*(1-b)+.0,brow=1.3*max(e*.6,b),k=.35,dz=0,twist=.45*a*(1-b),blink=False); m.face(smile=-.8,open=.05+.42*b,w=.85)
        for i,o in enumerate(GR): q=s-.03*i; o.location=(-.8+1.7*((i*5)%11)/11,18.1,2.6-2.2*q*q-.2*q) if q>0 and 2.6-2.2*q*q>0 else (0,0,-1)
        q=ss(k)*.5+.5*k; c.look((-.46+.16*q+j*math.sin(t*80),-1.95-.10*q,1.62+j*math.cos(t*67)),(.10,3,1.46),.03-.03*q)
    return u
def tuck(p,w=.082):   # колени прячем в халат: бедро скрыто, голень тянется от подола к стопе (иначе колено пробивает ткань)
    Mb=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)
    for (A,B,ft),s in zip(p.legs,(-1,1)):
        an=V(ft.location)+V((0,.03,.07)); top=Mb@V((s*w,max(-.055,min(.055,an.y*.30)),.452)); A.hide_render=True; [setattr(c,'hide_render',True) for c in A.children]; aim(B,top,an); B.scale=(1,1,max(.35,(an-top).length/.335))
def runner(): m=ME(hands=('open','hold')); ln,LP,LL=lantern(None,(0,0,0),46,s=.8); return m,ln,LL
def rl(m,ln,LL,t,y,ph,x=0,**k):
    m.root.location=(x,y,0); runlive(m,t,ph,.26,k.pop('look',(0,.0)),brow=1.5,blink=False,pose=None,**k); m.R=V((.34,-.42+.10*math.sin(ph*2*pi),1.12+.05*math.sin(ph*4*pi))); m.eh[1]=V((.8,.4,-.4)); m.solve(); tuck(m); ln.location=(x+.36,y-.46+.10*math.sin(ph*2*pi),.86+.05*math.sin(ph*4*pi)); ln.rotation_euler=(.35*math.sin(ph*4*pi+1),.2*math.sin(ph*2*pi),0); LL.data.energy=46*(1+.12*nz(t*9))
@shot
def s_run1():
    G=claygroups(5); M=corridor(G,-9,11,1.15); m,ln,LL=runner(); LK=light('AREA',(-.8,-2,1.9),22,'#ffc890',.4); LR=light('AREA',(.9,1.4,2.3),70,'#6fb4ff',.6); [light('AREA',(s*2.4,-6+5*i,4.0),40,('#ffb060','#6fb4ff')[(i+(s>0))%2],.8,(s*1.7,-6+5*i,.6)) for i in range(4) for s in(-1,1)]; c=Cam(32)
    def u(t,k): flow(M,t); y=2.2-4.4*t; rl(m,ln,LL,t,y,t*2.35+.1,look=(0,.05)); m.face(smile=-.6,open=.40,w=.9); LK.location=(-.8,y-2,1.9); aimL(LK,(0,y,1.3)); LR.location=(.9,y+1.4,2.3); aimL(LR,(0,y,1.4)); q=glide(k); c.look((.55-.45*q,y-2.9+.45*q,.95+.10*q),(.03,y,1.10),-.07+.09*q)
    return u
@shot
def s_run2():
    G=claygroups(5); M=corridor(G,-13,6,1.15); zz,LO,sl=gateway(-14.4,1.7,2.6,1.5,True,-1,900); m,ln,LL=runner(); LR=light('AREA',(0,3,2.6),40,'#ffb878',.6); [light('AREA',(s*2.4,-11+5*i,4.0),40,('#ffb060','#6fb4ff')[(i+(s>0))%2],.8,(s*1.7,-11+5*i,.6)) for i in range(4) for s in(-1,1)]; BO=[bolt() for _ in range(8)]; D=dustcloud(8,(0,-13.6,.6),1.4,4,'#a8b8d8',.4); c=Cam(30)
    def u(t,k):
        flow(M,t); y=-3.2-4.4*t; rl(m,ln,LL,t,y,t*2.35+.4,look=(0,0)); zz(1.62-.50*t); D(.25+t); LR.location=(0,y+3,2.6); aimL(LR,(0,y,1.1))
        for i,o in enumerate(BO): t0=.06+.085*i; s=(-1,1)[i%2]; q=(t-t0)/.20; yy=-3.2-4.4*(t0+.1)-(1.0+.5*((i*3)%4)); o.location=(s*(-3.6+7.6*q),yy,1.05+.16*((i*5)%4)-.1*q*q) if -.2<q<1.2 else (0,0,-3); o.rotation_euler=(0,.03,0 if s>0 else pi)
        q=glide(k); j=.006; c.look((-.30+.40*q+j*math.sin(t*70),y+2.75-.25*q,1.72-.35*q+j*math.cos(t*61)),(0,y-3.2,1.12),.06-.09*q)
    return u
@shot
def s_run3():
    G=claygroups(5); M=corridor(G,-10,8,1.15,(1.42,2.25),skip=lambda i,j:i==0); m,ln,LL=runner(); LK=light('AREA',(-1.6,-1,2.2),30,'#ffc890',.5); LR=light('AREA',(1.2,.8,2.4),50,'#6fb4ff',.6); [light('AREA',(2.6,-7+4*i,4.0),40,('#ffb060','#6fb4ff')[i%2],.8,(1.7,-7+4*i,.6)) for i in range(4)]; BO=[bolt() for _ in range(5)]; c=Cam(30)
    def u(t,k):
        flow(M,t); y=1.4-4.6*t; rl(m,ln,LL,t,y,t*2.35+.2,look=(-.5*ss(t,.3,.42),0)); m.face(smile=-.7,open=.5,w=.9); LK.location=(-1.3,y-1.2,2.2); aimL(LK,(0,y,1.2)); LR.location=(1.2,y+.8,2.4); aimL(LR,(0,y,1.3))
        for i,o in enumerate(BO): q=(t-.04-.14*i)/.22; yy=y-.55-.35*(i%3)+ (4.6*0); o.location=(3.6-7.4*q,1.4-4.6*(.15+.14*i)-1.02-.25*(i%2),1.46-.17*(i%3)) if -.2<q<1.2 else (0,0,-3); o.rotation_euler=(0,-.03,pi)
        q=glide(k); c.look((-1.12,y-.75-.5*q,1.12+.08*q),(.9,y+.10-.25*q,1.10),.05-.07*q,lens=24)
    return u
@shot
def s_run4():
    G=claygroups(5); M=corridor(G,1.6,14,1.15); zz,LO,sl=gateway(0,1.7,2.6,1.0,False); floor(8,6,mat(tex='brickq',rough=.7,bump=.35),(0,-3.4,.004),.45); m,ln,LL=runner(); light('AREA',(-.8,-2.4,1.3),60,'#8fb4ff',.5,(0,.8,.5)); LK=light('AREA',(.5,-1.4,.5),14,'#cfe0ff',.3,(0,1,.6)); [light('AREA',(s*2.4,4+4*i,4.0),50,('#ffb060','#6fb4ff')[(i+(s>0))%2],.8,(s*1.7,4+4*i,.6)) for i in range(3) for s in(-1,1)]; light('AREA',(0,3.2,2.4),70,'#ffb060',.6,(0,1.2,.6)); GR=[sph(.012+.016*((i*7)%5)/5,(0,0,-1),mat('#4c4034',rough=1),seg=6) for i in range(26)]; c=Cam(26)
    def u(t,k):
        flow(M,t); d=ss(t,.16,.52); y=4.0-5.2*t+.9*max(0,t-.35)**1.0; zb=.98-.86*ss(t,0,.80)-.0; zz(zb); m.root.rotation_euler=(0,0,0); rl(m,ln,LL,t,y,t*2.35+.3); m.face(smile=-.7,open=.6*(1-.3*d),w=.95); m.root.rotation_euler=(1.33*d,0,0); m.root.location=(0,y+.55*d,.17*d+.18*math.sin(d*pi)); 
        if d>0: m.L=mix(V((-.25,-.42,1.12)),V((-.16,-.30,1.98)),d); m.R=mix(V((.34,-.42,1.12)),V((.20,-.26,1.94)),d); m.head.rotation_euler=(-.85*d-.15,0,0); m.eh=[V((-.9,.2,.1)),V((.9,.2,.1))]; m.solve(); hide(ln,d>.55)
        for i,o in enumerate(GR): q=((t*1.5+i*.137)%1); o.location=(-.8+1.6*((i*5)%13)/13,-.24,zb-.02-.9*q*q) if zb-.9*q*q>0 else (0,0,-1)
        q=k; j=.008; c.look((.24-.16*q+j*math.sin(t*75),-1.55+.18*q,.40-.08*q+j*math.cos(t*66)),(0,1.2,.52-.10*q),.05-.06*q)
    return u
@shot
def s_late():
    G=claygroups(5); M=corridor(G,1.8,12,1.15); zz,LO,sl=gateway(0,1.7,2.6,.12,True,-1,500); m,ln,LL=runner(); m.root.location=(0,1.35,0); light('AREA',(0,5,3.4),40,'#6fb4ff',.8,(0,1,.6)); RB=light('AREA',(-1.6,1.2,2.0),10,'#6fb4ff',.4,(0,1.2,.6)); D=dustcloud(16,(0,.5,.15),1.5,5,'#c8b498',.55); th=A('late',71.16); KN=light('AREA',(1.2,3.2,1.6),22,'#ffb878',.4,(0,1,.6)); ln.location=(.72,1.7,.19); ln.rotation_euler=(1.45,0,.6); c=Cam(30); GR=[sph(.014+.02*((i*7)%5)/5,(0,0,-1),mat('#4c4034',rough=1),seg=6) for i in range(30)]
    def u(t,k):
        s=t-th; zz(.12*(1-ei(cl(t/th)))) if t<th else zz(0); LO.data.energy=500*(1-ss(t,th-.02,th+.05)); D(s); a=ss(t,.18,.75); m.root.rotation_euler=(mix(1.33,.0,a),0,0); m.root.location=(0,mix(1.62,.82,a),mix(.17,.0,a)-.0); z=ss(t,.45,.85); m.sit(.28) if 0 else None; m.stand(ly=.10,ry=.18); hit=abs(math.sin(max(0,t-.8)*9)); m.L=mix(V((-.16,-.30,1.95)),V((-.20,-.40+.10*hit,1.46)),a); m.R=mix(V((.20,-.26,1.92)),V((.20,-.30-.10*hit,1.50)),a); m.live(t,(0,0),.0,k=.3,pitch=-.8*(1-a)-.12*a,lean=.10*a,dz=0,blink=False); tuck(m); LL.data.energy=36*(1+.25*nz(t*11))
        for i,o in enumerate(GR): q=s-.012*i; z=2.4-3.0*q*q; o.location=(-1.4+2.8*((i*5)%13)/13,.62+.3*((i*3)%5)/5,z) if q>0 and z>0 else (0,0,-1)
        j=.05*math.exp(-max(0,s)*4.5)*(s>0); q=glide(k); c.look((.42-.42*q+j*math.sin(t*85),4.4+.35*q,.95+.45*q+j*math.cos(t*73)),(0,.6,1.02),.04-.04*q)
    return u
@shot
def s_inside():
    G=claygroups(5); M=corridor(G,1.6,9,1.15,(1.42,2.25),yaw=0,skip=lambda i,j:False); zz,LO,sl=gateway(0,1.7,2.6,0,False); FS=[SOL(i,True,sp=False,loc=(s*.36,3.45+.12*i,0),yaw=s*.05) for i,s in enumerate((-1,1))]; m=ME(loc=(0,.72,0),yaw=pi,hands=('open','hold')); ln,LP,LL=lantern(None,(-.34,1.10,.98),60,s=.85); light('AREA',(0,3.4,3.6),16,'#6fb4ff',.6,(0,.8,1.2)); light('AREA',(1.3,1.9,2.0),12,'#ffc890',.4,(0,.7,1.4)); c=Cam(36)
    def u(t,k):
        flow(M,t); fl=1-.75*(.5+.5*math.sin(t*31))*(math.sin(t*7)>.55); LL.data.energy=60*fl*(1+.1*nz(t*9)); LP.node_tree.nodes['EM'].inputs[1].default_value=2.0*(.3+.7*fl); m.R=V((.33,-.36,1.24)); m.L=V((-.30,-.02,.95)); ln.location=(-.36,1.12,1.02); e=ss(t,.18,.34)-2*ss(t,.55,.72); m.live(t,(.95*e,.0),-.05,brow=1.6,yaw=.32*e,k=.4,dz=0,blink=False,lean=-.0); m.face(smile=-.8,open=.18,w=.85); q=glide(k); c.look((.02,4.7-.75*q,1.62-.05*q),(0,.7,1.36),.0)
    return u
@shot
def s_last():
    sky('#04070b',.42); floor(30,20,mat(tex='brickq',rough=.8,bump=.35),(0,3,0),.45); box((30,.3,5),(0,5.6,2.5),mat(tex='rammed',rough=1),0,uv=.3); st=.92; G=claygroups(5); army(G,[i*st for i in range(-6,7)],[0],0,0,lambda i,j:i==6,5); army(G,[i*st+.4 for i in range(-7,7)],[1.25,2.4,3.5],0,0,lambda i,j:False,9); IK(box((.72,.60,.07),(0,0,.035),mat(tex='stoneq',rough=.9),.015),.012); m=ME(loc=(0,0,.07),yaw=0,hands=('relax','hold')); ln,LP,LL=lantern(None,(.33,-.38,.86),40,s=.85); K=light('AREA',(-1.2,-2.2,2.2),40,'#ffd2a0',.5,(0,0,1.3)); R_=light('AREA',(0,1.0,3.2),40,'#6fb4ff',1.0,(0,0,1.3)); c=Cam(40); td=A('last',74.45)
    def u(t,k):
        d=ss(t,td-.35,td+.22); f=1-d; fl=f*(1-.6*(math.sin(t*33)>.3)*(td-.35<t<td+.1)); LL.data.energy=40*fl; K.data.energy=40*fl; LP.node_tree.nodes['EM'].inputs[1].default_value=2.0*fl+.01; R_.data.energy=40*(1-.72*d); m.R=V((.31,-.30,1.12)); m.L=V((-.27,-.06,.74)); ln.location=(.33,-.38,.92); e=ss(t,.25,.38)-2*ss(t,.62,.76)+ss(t,.98,1.08); m.live(t,(.95*e,0),-.05+.05*d,brow=1.4*(1-.5*d),k=.4*(1-d),dz=0,blink=False,yaw=.15*e); m.face(smile=-.7,open=.05); q=ss(k)*.4+.6*k; c.look((.0,-1.9-1.9*q,1.50+.10*q),(0,0,1.42-.12*q),.0)
    return u

# ================================================================ 1974
def shovel(L=1.05,parent=None):
    g=empty(None or (0,0,0),parent); IK(cyl(.016,L,(0,0,L/2+.20),mat('#a8804c',tex='wood_desk',rough=.7,tint='#c8a070'),g,seg=10),.004); IK(prism([(-.085,.24),(.085,.24),(.095,.08),(.06,-.02),(0,-.07),(-.06,-.02),(-.095,.08)],.012,METAL('#7f8890',.35),g),.004); IK(cyl(.024,.12,(0,0,.24),METAL('#5a5f66',.4),g,seg=10),.003); return g
def rmesh(name,F,xs,zs,m,uv=.55,hole=None):   # рельефная стена: F(x,z)->y
    vs=[(x,F(x,z),z) for z in zs for x in xs]; n=len(xs); fs=[];us=[]
    for j in range(len(zs)-1):
        for i in range(n-1): a=j*n+i; q=(a,a+1,a+n+1,a+n); fs.append(q); us.append([(vs[v][0]*uv,vs[v][2]*uv) for v in q])
    o=obj(name,mesh(vs,fs,us),m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def clod(r,loc,m,seed=0,parent=None):
    R=random.Random(seed); o=sph(r,loc,m,parent,(R.uniform(.8,1.2),R.uniform(.6,1),R.uniform(.7,1.1)),9); [setattr(v,'co',v.co*R.uniform(.74,1.16)) for v in o.data.vertices]; o.rotation_euler=(R.random()*3,R.random()*3,R.random()*3); return o
SOIL=lambda: mat(tex='dryq',tint='#9a6a48',rough=1,bump=.5)
def bucketrig(x=0,y=0):
    W=mat('#8a6238',tex='wood_desk',rough=.8,tint='#a87c50'); [IK(tube([(x+s*.95,y-.3,0),(x+s*.62,y,1.75)],.035,W),.008) for s in(-1,1)]; [IK(tube([(x+s*.95,y+.3,0),(x+s*.62,y,1.75)],.035,W),.008) for s in(-1,1)]; IK(cyl(.075,1.5,(x,y,1.66),W,None,(0,pi/2,0)),.008); d=cyl(.10,.5,(x,y,1.66),mat(tex='straw',rough=.9),None,(0,pi/2,0)); IK(d,.006); r=tube([(x,y-.09,1.66),(x,y-.09,.1)],.010,mat('#c8a868',rough=.9)); return r
@shot
def s_well():
    sky_grad('#f3e2b8','#5f9fd0',1.0,0,.42); light('SUN',(0,0,20),4.0,'#ffe8bc',.03,(5,7,-4)); floor(160,160,mat(tex='dryq',tint='#d8a878',rough=1,bump=.3),(0,40,0),.20); IK(frust([(0,34,20),(8,19,12),(15,7,5),(16,4,3)],mat(tex='dryq',tint='#8fa05a',rough=1),None,(5,82,-.5),uv=.06),.06); hills(220,60,6,(0,130,-2),40); r=random.Random(3); LF=mat('#6f8f3a',rough=.9); BR=mat('#5a4030',rough=.9)
    for i in range(7):
        x=(-1)**i*r.uniform(5,14); y=r.uniform(14,38); h=r.uniform(1.6,2.6); IK(tube([(x,y,0),(x+.1,y,h*.6),(x-.05,y,h)],.10,BR),.014); [IK(sph(r.uniform(.6,.95),(x+r.uniform(-.7,.7),y+r.uniform(-.4,.4),h+r.uniform(-.1,.8)),LF,None,(1,1,.8),12),.02) for _ in range(5)]
    [floor(3.2,36,mat(tex='dryq',tint='#7f9a48',rough=1),(x,26,.01),.5) for x in(-7.5,8.5,14)]; HO=disc(.88,(0,0,.012),mat('#1a0f0a',rough=1)); HO.rotation_euler=(-pi/2,0,0); IK(torus(.95,.13,(0,0,.02),SOIL(),n=34),.012); rr=random.Random(8); [clod(rr.uniform(.05,.12),(1.05*math.cos(a)*rr.uniform(.95,1.4),1.05*math.sin(a)*rr.uniform(.95,1.3),.05),SOIL(),i) for i,a in enumerate([k_*.33 for k_ in range(19)])]; IK(loft([(0,.75,.6),(.28,.40,.32),(.46,.05,.05)],SOIL(),None,(1.75,.7,0),seg=16),.014); RP=bucketrig(0,.25); bk=empty((0,.16,.5)); IK(loft([(0,.12,.12),(.24,.16,.16),(.24,.14,.14),(.05,.10,.10)],mat(tex='straw',rough=.9),bk,seg=18),.006); [clod(.06,(.05*(i-1),.03*(i%2),.24),SOIL(),i,bk) for i in range(3)]
    F=[FARM(0,loc=(-1.10,-.15,0),yaw=.75),FARM(1,loc=(1.12,-.1,0),yaw=-.8),FARM(2,loc=(.35,1.35,0),yaw=-.15)]; sh=shovel(); sh.parent=F[0].body; CL=[clod(.035+.015*(i%3),(0,0,-1),SOIL(),i) for i in range(9)]; light('AREA',(-1.5,-3.5,2.0),60,'#fff0d8',1,(0,0,1)); c=Cam(33)
    def u(t,k):
        z=.35+.42*t; bk.location=(.02*math.sin(t*3),.16,z); setpts(RP,[(0,.16,1.66),(.01*math.sin(t*3),.16,z+.24)])
        q=(t*1.15)%1; a=ss(q,0,.34)-ss(q,.45,.95); F[0].L=mix(V((-.02,-.42,.95)),V((.10,-.52,.72)),a); F[0].R=mix(V((.12,-.38,1.18)),V((.16,-.40,.98)),a); sh.location=mix(V((.10,-.46,.12)),V((.12,-.62,-.12)),a); sh.rotation_euler=(.10+.20*a,-.06,0); F[0].live(t,(0,-.5),.25,lean=.16+.12*a,pitch=.05,k=.3,dz=0)
        F[1].L=V((-.10,-.36,1.06+.10*math.sin(t*6))); F[1].R=V((.10,-.36,1.06+.10*math.sin(t*6+pi))); F[1].live(t+1,(0,-.4),.2,lean=.10,k=.3,dz=0,pitch=.08); F[2].R=V((.10,-.26,1.40)); F[2].L=V((-.26,-.10,.82)); F[2].live(t+2,(0,-.4),.3,k=.4,dz=0,pitch=.06)
        for i,o in enumerate(CL): qq=t*1.15-.42-.0; ph=(qq%1); T=ph*.87; o.location=(-.55+(.3+.12*(i%4))*-1.2*T*2,-.55+.2*(i%3)*T,.35+2.6*T-4.9*T*T+.03*(i%3)) if qq>0 and 2.6*T-4.9*T*T>-.35 else (0,0,-1)
        w=ss(k)*.4+.6*glide(k); c.look((-1.9+1.7*w,-7.0+2.4*w,2.9-1.0*w),(.05,.6,1.25-.10*w),.03-.03*w)
    return u
@shot
def s_dig():
    sky_grad('#cfe6f5','#7fb8e0',1.1,-.2,.9); S=SOIL(); N=30; r=random.Random(4); R=lambda a,z:1.0+.10*math.sin(a*3+z*2)+.07*math.sin(a*7+z*5)+.05*math.sin(a*13+z*9); vs=[];fs=[];us=[]; Z=[.2*i for i in range(15)]
    for z in Z:
        for i in range(N): a=2*pi*i/N; vs.append((R(a,z)*math.cos(a),R(a,z)*math.sin(a),z))
    for j in range(len(Z)-1):
        for i in range(N): i2=(i+1)%N; fs.append((j*N+i2,j*N+i,(j+1)*N+i,(j+1)*N+i2)); us.append([((i+1)/N*4,Z[j]*.7),(i/N*4,Z[j]*.7),(i/N*4,Z[j+1]*.7),((i+1)/N*4,Z[j+1]*.7)])
    o=obj('pit',mesh(vs,fs,us),mat(tex='dryq',tint='#a87850',rough=1,bump=.6)); IK(torus(1.10,.13,(0,0,2.80),S,n=34),.014); [clod(r.uniform(.05,.11),(R(a,2)*math.cos(a)*.98,R(a,2)*math.sin(a)*.98,r.uniform(1.2,2.7)),S,i) for i,a in enumerate([k_*.45 for k_ in range(14)])]
    P=[FARM(0,loc=(-.62,1.0,2.80),yaw=pi*.5-.6+pi*0),FARM(1,loc=(.62,1.02,2.80),yaw=0),FARM(2,loc=(0,-1.25,2.80),yaw=pi)]; P[0].root.rotation_euler=(0,0,.45); P[1].root.rotation_euler=(0,0,-.45); SH=[shovel() for _ in range(2)]; CL=[clod(.03+.03*((i*7)%5)/5,(0,0,-9),S,i) for i in range(34)]; light('SUN',(0,0,20),3.4,'#fff0d0',.05,(3,4,-7)); light('AREA',(0,0,.4),10,'#e8c8a0',.8,(0,.8,3.6)); light('AREA',(0,-.4,2.2),26,'#fff0d8',.6,(0,1,4.0)); c=Cam(20); ts=[.10,.48,.86,1.24,1.62]
    def u(t,k):
        for i,p in enumerate(P): a=.9 if i<2 else 1.0; p.live(t+i,(0,-.6),.05,lean=.55,pitch=.40,k=.4,dz=0,brow=.5+.8*ss(t,1.3,1.6)); p.face(smile=-.2,open=.05+.35*ss(t,1.35,1.6),w=.9); 
        for n,sh in enumerate(SH):
            T=[x for x in ts if int(round((x-.10)/.38))%2==n]; q=min([(abs(t-x),t-x) for x in T])[1]; d=ss(q,-.16,.0)*(1-ss(q,.06,.26)); s=-1 if n==0 else 1; sh.location=(s*(.60-.06*d),.62-.10*d,2.35-.62*d); sh.rotation_euler=(-.30+.14*d,s*-.18,s*.3); p=P[n]; M=Matrix.Rotation(p.root.rotation_euler.z,3,'Z'); H=lambda h:(M.transposed()@(V(sh.location)+sh.rotation_euler.to_matrix()@V((0,0,h))-V(p.root.location)))
            Bi=p.body.rotation_euler.to_matrix().transposed(); p.L=Bi@(H(.78)-V(p.body.location)); p.R=Bi@(H(1.10)-V(p.body.location)); p.solve()
        for i,o in enumerate(CL): n=i%5; q=t-ts[n]-.012*(i//5); s=-1 if n%2==0 else 1; z=1.75-.4*q-4.2*q*q; o.location=(s*.52-s*.35*q*((i//5)%3)*.8+.05*math.sin(i),.50-.5*q*((i*3)%5)/5,z) if q>0 and z>-.3 else (0,0,-9)
        j=sum(.010*math.exp(-(t-x)*12) for x in ts if t>x); q=ss(k)*.4+.6*k; c.look((.05-.10*q+j*math.sin(t*80),-.42+.10*q,.10+.30*q+j*math.cos(t*70)),(0,.62-.05*q,3.0),.10-.16*q)
    return u
def niche(lo=1.02):
    # вертикальный срез земли, из которого торчат плечи и голова глиняного «тебя»
    def d2(x,z): h=max(0,math.hypot(x/.215,(z-1.545)/.295)-1); s=max(0,math.hypot(x/.36,max(0,(z-1.13))/.17)-1) if z>1.0 else 0; return min(h,s*1.2)
    F=lambda x,z:.015-.20*ss(d2(x,z),.05,1.1)+.035*math.sin(x*9+z*4)*math.sin(z*11-x*3)+.018*math.sin(x*23+1)*math.sin(z*27)+.010*math.sin(x*51)*math.sin(z*47+2)
    a=lambda p,q,n:[p+(q-p)*i/(n-1) for i in range(n)]; o=rmesh('soil',F,a(-1.8,1.8,120),a(.2,3.0,96),mat(tex='dryq',tint='#b07a50',rough=1,bump=.6),.6); r=random.Random(12); S=SOIL()
    for i in range(46):
        x,z=r.uniform(-1,1),r.uniform(.8,2.4)
        if d2(x,z)>.25: clod(r.uniform(.015,.045),(x,F(x,z)-.005,z),S,i)
    m=ME(clay=True,loc=(0,.06,0),hands=('relax','relax')); m.look(0,0,1.05); m.pose(0,0,0,0,0,0,0); m.face(smile=-.55); m.solve(); IK(clod(.10,(-.30,-.06,1.22),S,3),.006); IK(clod(.08,(.28,-.05,1.24),S,5),.006); [setattr(q,'hide_render',True) for e in m.eyes for q in e[1].children]; return m,F
@shot
def s_face():
    m,F=niche(); S=SOIL(); sky_grad('#f3e2b8','#a8c8e0',.55,0,.5); K=light('AREA',(-1.1,-1.5,2.6),40,'#fff0d0',.35,(0,0,1.5)); light('AREA',(1.2,-1.2,1.4),7,'#a8c8ff',.5,(0,0,1.5)); r=random.Random(5); CV=[]
    XZ=[(r.uniform(-.165,.165),1.545+r.uniform(-.21,.22)) for _ in range(105)]+[(s_*.055+dx,1.545+dz) for s_ in(-1,1) for dx,dz in((0,0),(.03,.02),(-.03,.02),(0,-.03),(.0,.04),(.04,-.02),(-.04,-.02))]
    for i,(x,z) in enumerate(XZ):
        if (x/.17)**2+((z-1.545)/.24)**2>1: continue
        o=IK(clod(r.uniform(.018,.044),(x,0,z),S,i),.003); fy=m.front(max(.06,z-1.30),x*.92); y=.06+(fy if isinstance(fy,float) else -.03)-.008; o.location=(x,y,z); CV.append((o,V((x,y,z)),r.random()))
    h=hand(mat('#a8744c',tex='skin_q1',rough=.7,tint='#c89068'),1,'open',lambda o,k=1: ink(o,.004*k),1.35); e=empty(); IK(loft([(.0,.055,.055),(.05,.075,.08),(.9,.12,.13)],mat(tex='c_mao',rough=.95),e,seg=20,cap=False),.005); c=Cam(50)
    PT=[(.0,(.62,-.34,1.86)),(.22,(.17,-.24,1.70)),(.55,(-.18,-.235,1.62)),(.78,(-.12,-.24,1.50)),(1.10,(.18,-.235,1.46)),(1.32,(.12,-.24,1.38)),(1.58,(-.16,-.235,1.36)),(1.90,(-.55,-.50,1.10)),(2.4,(-.95,-.7,.9))]
    def hp(t):
        for (a,p),(b,q) in zip(PT,PT[1:]):
            if t<=b: return V(p).lerp(V(q),ss(t,a,b))
        return V(PT[-1][1])
    def u(t,k):
        p=hp(t); v=hp(t+.03)-hp(t-.03); h.location=p+V((.05,0,.10)); h.rotation_euler=(.35,-.55+v.x*1.2,.25); e.location=h.location; e.rotation_euler=(.55,.62+v.x*.5,0)
        for o,q,w in CV:
            tt=None
            for i in range(0,64):
                a=i*.03
                if (V((hp(a).x,0,hp(a).z))-V((q.x,0,q.z))).length<.085+.02*w: tt=a; break
            if tt is None: tt=1.45+.2*w
            s=t-tt; sg=hp(tt+.05).x-hp(tt).x; o.location=q if s<=0 else q+V((sg*7*s*(.6+w),-.35*s*(.5+w),.25*s-4.0*s*s)); o.hide_render=o.location.z<.4
        q=ss(k)*.4+.6*glide(k); c.look((.34-.30*q,-1.62+.36*q,1.62-.08*q),(.0,0,1.50),-.05+.05*q)
    return u
@shot
def s_yours():
    m,F=niche(); S=SOIL(); sky_grad('#f3e2b8','#a8c8e0',.45,0,.5); K=light('AREA',(-1.1,-1.5,2.6),36,'#fff0d0',.35,(0,0,1.5)); FL=light('AREA',(1.2,-1.2,1.4),7,'#a8c8ff',.5,(0,0,1.5)); RD=light('AREA',(.7,-.9,1.0),0,'#ff3a20',.4,(0,0,1.5)); to=A('yours',83.02); te=A('yours',84.55); CR=[clod(.008+.010*((i*7)%5)/5,(0,0,-1),mat('#a8745a',rough=1),i) for i in range(26)]; c=Cam(50)
    def u(t,k):
        a=ss(t,to-.10,to+.26); [setattr(q,'hide_render',t<to-.08) for e in m.eyes for q in e[1].children]; tr=.02*math.sin(t*46)*ss(t,to-.42,to-.12)*(1-a); d=t-to; sac=1.2*(ss(d,.42,.47)-1.9*ss(d,.72,.78)+.9*ss(d,.98,1.03)); m.pose(.012*math.sin(t*50)*(0<d<.12),0,0,0,0,0,0); m.look(sac*.9,0,mix(1.05+tr,-.10,a),brow=.9*a); m.face(smile=-.55)
        for i,o in enumerate(CR): s=(-1,1)[i%2]; t0=to-.38+.028*(i//2)+(.12 if i>16 else 0); q=t-t0; x=s*(.060+.05*math.sin(i*3)); z=1.60-.02*math.sin(i)-3.6*q*q; o.location=(x+s*.05*q,.06+m.front(.25,x)-.012-.10*q,z) if q>0 and z>.6 else (0,0,-1)
        dk=ss(t,to+.35,te); K.data.energy=36*(1-.72*dk); FL.data.energy=7*(1-.5*dk); RD.data.energy=11*dk; q=.75*k+.25*ss(k); z2=ss(d,-.1,1.4)*(d>-.1); c.look((.04-.04*q,-1.55+.50*q-.16*z2,1.55),(0,0,1.515+.045*z2),.0)
    return u
