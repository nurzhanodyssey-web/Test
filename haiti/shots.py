from hk import *
from meta import M as ML
T0={a:b for a,b,c in ML}
A=lambda n,x: x-T0[n]          # абсолютная секунда ролика -> время внутри плана
def rig3(key=60,rim=70,cy=0,cz=1.2,kc='#ffd6a0',rc='#7f9dff',x=1.5):
    return light('AREA',(-x,cy-2.2,cz+1.0),key,kc,.5,(0,cy,cz)),light('AREA',(x+.1,cy+1.5,cz+1.1),rim,rc,.6,(0,cy,cz)),light('AREA',(-x-.2,cy+1.6,cz+.8),rim*.6,rc,.5,(0,cy,cz))
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def hide(root,v):
    for q in grp(root): q.hide_render=v
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','CEw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','DO','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('DO')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='DO': win=DOC(hands=('open','relax')); [setattr(q,'hide_render',True) for q in win.tuft]; win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.97,)*3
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
        r=ss(t,4.45,4.95)*(1-ss(t,5.5,6.0)); win.L=V((-.27+.04*r,-.06-.17*r,.72+.96*r)); win.eh=[V((-.95,.1,-.3)),V((.7,.4,-.4))]; win.hatg.location.z=.028*r*ss(t,4.9,5.1); win.live(t,(0,-.05),.42-.25*ss(t,4.2,4.6),yaw=.10-.10*r,pitch=.10*(1-r)-.02,k=.4,anger=.45,blink=t>4.3); win.face(smile=-.2+.9*ss(t,5.1,5.7))
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,6.7); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.12,-2.85,1.68),z),(-.06,-1.95,1.74),y); tg=mix(mix((0,0,1.52),(0,0,1.64),z),(.0,0,1.56),y); c.look(p,tg,-.01*math.sin(t*1.1))
    return u
# ================================================================ ЗАВЯЗКА
def hutyard(lit=True,fence=True):
    nightsky(.9); moonlight(1.0,(7,-6,0)); ground(40,40,wet=False,tex='dirt',uv=.3); ginst(shack(0,lit),(1.25,2.6,0),(0,0,0),1.05); ginst(shack(1,False),(-3.6,4.2,0),(0,0,.35),1.05); ginst(shack(2),(5.2,4.6,0),(0,0,-.3),1.05); P=palm(6.5,3); ginst(P,(-1.7,3.6,0),(0,0,2.6)); ginst(P,(3.9,6.5,0),(0,0,.4),1.1); ginst(P,(-6,8,0),(0,0,1),1.2); moon((-7,40,17))
    if fence:
        F=mat(tex='shack',rough=1); 
        for i in range(26):
            x=-4+i*.32; o=IK(box((.24,.05,1.25+.12*nz(i*1.7)),(x,-3.4,.62),F,.012,rot=(0,.03*nz(i*2.1),0),uv=.5),.010)
        IK(box((8.6,.05,.10),(0,-3.36,.9),F,.01),.01)
@shot
def s_yard():
    hutyard(); d=Dog((0,0,0),.15,seed=1); IK(cyl(.16,.09,(.55,-.25,.045),METAL('#8f8a80'),bev=.02),.006); light('AREA',(1.3,-.6,1.9),46,'#ffb56a',.35,(0,0,.6)); light('AREA',(-1.5,1.4,1.7),60,'#7fa0ff',.5,(0,0,.6)); light('AREA',(-1.2,-2.0,1.3),16,'#9db6ff',.6,(0,0,.6)); c=Cam(34)
    def u(t,k): q=ss(k*.94+.03)*.6+.4*glide(k); a=ss(t,.75,1.15); d.sit(t); d.face(t,(.8*(1-a),0),yaw=.75*(1-a)-.46*a,pitch=-.03,ear=-.25*(1-a)); p=mix((-2.3,-6.0,3.3),(-.42,-1.55,.78),q); c.look(p,mix((.4,1.2,1.5),(.02,-.12,.70),q),.05-.05*q)
    return u
@shot
def s_boots():
    nightsky(.7); ground(40,60); street(2,4,sh=.3,lamps=False,palms=False,half=3.2); P=[MAC(i,loc=(x,y,0)) for i,(x,y) in enumerate(((0,0),(-1.05,.9),(1.05,1.1)))]; Y=[p.root.location.y for p in P]; TR=[torch(p.body,power=0,L=4,r=.6,a=.10) for p in P]
    light('AREA',(0,7,3.0),150,'#8fb0ff',2.2,(0,0,1)); light('AREA',(-2.4,-1.5,1.2),46,'#ffb56a',.6,(0,0,.9)); light('SPOT',(0,-3.5,.7),60,'#ffdca0',.2,(0,0,.9),70); c=Cam(28)
    def u(t,k):
        y=-1.45*t
        for i,(p,tr) in enumerate(zip(P,TR)):
            p.root.location.y=Y[i]+y; b=p.walk(t*1.55+i*.22,.24); p.R=V((.24,-.34,1.0)); p.eh[1]=V((.7,.5,-.5)); p.live(t+i,(0,0),.1,pitch=.12,dz=b,k=.3); tr.location=V(p.R)+V((0,-.06,0)); tr.rotation_euler=(.10+.05*math.sin(t*2+i),0,.16*math.sin(t*1.7+i*2))
        q=glide(k); s=ss(k,.25,.95); c.look((.50-.4*q,y-1.25-1.55*s,.14+.42*s),mix((.05,y,.20),(0,y+.2,1.30),s),-.05+.05*q)
    return u
@shot
def s_palace():
    sky_grad('#e07a3a','#3a2a63',1.0,0,.34); light('SUN',(0,0,20),1.9,'#ffb070',.1,(9,14,-7)); light('SUN',(0,0,20),.7,'#8fa0ff',.3,(-6,12,-10)); ground(160,160,wet=False,tex='dirt',uv=.12); floor(12,60,mat(tex='cobble',rough=.35,bump=.4),(0,-34,.02),.3); palacehaiti(); P=palm(8,2); [ginst(P,(x,y,0),(0,0,x),z) for x,y,z in((-8,-15,1.1),(8,-15,1.05),(-9,-25,1.15),(9,-24,1.1),(-13,-34,1.0),(12.5,-32,1.2),(-20,-12,1.2),(20,-13,1.1))]; F=wflag('ce_dummy',.1,.1,None,(0,-900,0)) if 0 else None; car((2.2,-22,.02),0,'#0c0c0f',1,False,500); c=Cam(30)
    def u(t,k): q=glide(k); c.look((-11+8*q,-52+8*q,2.4+8.2*q),(0,0,8.6-.6*q),.03-.04*q)
    return u
@shot
def s_doc():
    sky('#1a0c10',.3); box((6,.2,5),(0,1.15,2),mat(tex='velvet',rough=.8),0,uv=.4); p=DOC(hands=('hold','hold')); light('SPOT',(-.35,-2.4,.55),120,'#ffcf98',.06,(0,.4,1.75),62); light('AREA',(-1.5,-1.4,2.2),26,'#ffd9b0',.4,(0,0,1.5)); light('AREA',(1.5,.7,1.9),44,'#ff4a3a',.4,(0,0,1.5)); c=Cam(46)
    def u(t,k):
        a=eo(t,.0,.62); z=.34*(1-a); p.hatg.location.z=z; p.hatg.rotation_euler=(-.18*(1-a),0,0); [setattr(q,'hide_render',z<.075) for q in p.tuft]; d=ss(t,.75,1.15); hz=1.295+.37+z; p.L=mix(V((-.255,-.03,hz)),V((-.25,-.16,1.05)),d); p.R=mix(V((.255,-.03,hz)),V((.25,-.16,1.05)),d); p.eh=[V((-1,.1,-.4)),V((1,.1,-.4))]; p.live(t,(0,.2*(1-a)),.32,pitch=.10*(1-a),k=.25,anger=.5,blink=False); p.face(smile=.15); q=k; c.look((.0,-2.55+.62*q,1.62),(0,0,1.545),.0)
    return u
@shot
def s_baron():
    sky('#0c0a14',.3); box((7,.2,7),(0,.3,2),mat(tex='plaster_g',rough=1),0,uv=.3); plane(1.62,2.27,(0,.19,1.40),mat(tex='baron',rough=.9)); ey=[sph(.030,(s*.168,.17,1.575),emat('#ff2a14',14),None,(1,.4,1)) for s in(-1,1)]; [ (cyl(.03,.18+.05*(i%2),(x,-.05,.42),mat('#e8dcc0',rough=.4)),) for i,x in enumerate((-.55,-.38,.36,.52))]; L=[light('POINT',(x,-.35,.66),9,'#ff9a48',.05) for x in(-.45,.45)]; light('AREA',(-1.4,-1.6,2.6),24,'#8a7cff',.5,(0,.2,1.6)); light('AREA',(1.0,-1.6,2.4),20,'#ffb070',.5,(0,.2,1.7)); c=Cam(46)
    def u(t,k): [setattr(l.data,'energy',9*(1+.35*nz(t*6,i))) for i,l in enumerate(L)]; [setattr(e,'scale',(z,z*.4,z)) for e in ey for z in(.35+1.0*ss(t,.1,.5),)]; c.look((.0,-1.98+.45*k,1.60),(0,0,1.545))
    return u
@shot
def s_cars():
    nightsky(.8); moonlight(1.0); ground(60,120); street(-10,8,half=3.5,seed=1,lp=420,sh=.15); moon((-10,90,34),3); g=car((0,30,.0),0,'#0b0b0f',1,False,700); g2=car((0,37,.0),0,'#0b0b0f',1,False,500); bl=[beam(q,9,1.7,(s*.6,-2.15,.62),(.05,0,0),a=.15)[0] for q in(g,g2) for s in(-1,1)]; c=Cam(30)
    def u(t,k):
        s=k; y=30-32.5*(s*.35+.65*ss(s,-.15,1.15)*1.0); g.location=(-.25,y,.02+.012*math.sin(t*17)); g.rotation_euler=(.008*math.sin(t*13),0,.03*math.sin(t*2)); g2.location=(-.05,y+7.5,.02+.012*math.sin(t*16+1)); q=glide(k); c.look((2.35-.35*q,-2.6+.6*q,.62+.5*q),(-.25+.2*q,mix(y+1.5,y+4,ss(k,.6,1)),.95),.05-.09*q)
    return u
@shot
def s_macs():
    nightsky(.7); ground(40,60); street(6,3,half=3.6,seed=2,lamps=False,palms=False); car((0,4.6,0),0,'#0b0b0f',1,False,260); [beam(None,7,1.5,(s*.6,2.4,.62),(-.03,0,0),a=.06) for s in(-1,1)]; P=[MAC(i,loc=(x,y,0),yaw=z) for i,(x,y,z) in enumerate(((0,0,0),(-.70,.75,.16),(.70,.8,-.16)))]; L=[light('AREA',(-1.9,-2.2,2.0),52,'#ffbf80',.5,(0,0,1.4)),light('AREA',(1.8,-1.8,1.2),18,'#7f9dff',.6,(0,0,1.3))]; light('AREA',(0,3.2,2.6),150,'#a8c0ff',1.2,(0,0,1.3)); gl=light('AREA',(0,-2.6,1.75),0,'#ffffff',.12,(0,0,1.6)); c=Cam(38)
    def u(t,k):
        for i,p in enumerate(P): a=ss(t,A('macs',17.15)+i*.14,A('macs',17.55)+i*.14); p.L=V((-.26,-.10,.76)); p.R=V((.26,-.10,.76)); p.live(t+i,(0,0),.1,pitch=.52*(1-a)-.03,k=.4); p.face(smile=-.7)
        gl.data.energy=34*math.sin(cl((t-A('macs',17.5))/.6)*pi); q=glide(k); c.look((-1.25+1.15*q,-2.9+.65*q,.80+.45*q),(-.12+.12*q,0,1.30+.08*q),.06-.06*q)
    return u
@shot
def s_barbo():
    nightsky(.6); ground(30,40); street(3,3,half=3.4,seed=3,lamps=True,palms=False,lp=200); p=BARBO(sh=True); strawhat(p); light('AREA',(-1.2,-1.6,2.1),30,'#ffc48a',.35,(0,0,1.5)); light('AREA',(1.3,.9,2.0),70,'#ff5a3a',.4,(0,0,1.5)); light('AREA',(-1.4,1.0,2.0),46,'#7f9dff',.4,(0,0,1.5)); c=Cam(54); b0=V(p.shg.location)
    def u(t,k):
        a=ss(t,.42,.88); r=ss(t,.10,.42); p.shg.location=b0+V((.05*a,-.05*a,-.30*a)); p.shg.rotation_euler=(.25*a,0,-.2*a); p.R=mix(V((.27,-.1,.75)),V((.20+.05*a,-.24-.03*a,1.52-.30*a)),r); p.eh[1]=V((.9,.2,-.6)); p.hr[1]=(0,0,1.2*r); p.live(t,(0,0),.12,anger=1.0,brow=-.2,yaw=.16*(1-a),k=.3,blink=False); p.face(smile=-.8); q=k; c.look((-.35+.33*q,-1.75+.42*q,1.50),(0.02,0,1.50),.04-.04*q)
    return u
def canefield(x0,x1,y0,y1,n,seed=1,h=3.2):
    r=random.Random(seed); G=[mat(c,rough=.8) for c in('#46713a','#5d8446','#3a5c3a')]; S=[]
    for k in range(3):
        g=empty(); 
        for i in range(5):
            a=r.random()*6.28; q=r.uniform(.05,.28); X,Y=q*math.cos(a),q*math.sin(a); hh=h*r.uniform(.8,1.1); tube([(X,Y,0),(X+.05*math.cos(a),Y+.05*math.sin(a),hh*.6),(X+.22*math.cos(a),Y+.22*math.sin(a),hh)],.022,G[k],g,smooth=True,res=1)
            for j in range(4): b=r.random()*6.28; z=hh*r.uniform(.45,.95); L=r.uniform(.6,1.0); obj('lf',mesh([(X+.03*math.sin(b),Y-.03*math.cos(b),z),(X-.03*math.sin(b),Y+.03*math.cos(b),z),(X+L*.5*math.cos(b)-.045*math.sin(b),Y+L*.5*math.sin(b)+.045*math.cos(b),z+.28),(X+L*.5*math.cos(b)+.045*math.sin(b),Y+L*.5*math.sin(b)-.045*math.cos(b),z+.28),(X+L*math.cos(b),Y+L*math.sin(b),z-.1)],[(0,1,2,3),(3,2,4)]),G[(k+1)%3],g,smooth=False)
        S.append(group(g))
    for i in range(n): ginst(S[i%3],(r.uniform(x0,x1),r.uniform(y0,y1),0),(0,0,r.random()*6.28),r.uniform(.85,1.1))
@shot
def s_cane():
    nightsky(1.0); moonlight(1.6,(-4,-7,0)); ground(60,60,wet=False,tex='dirt',uv=.3); canefield(.75,5.5,-9,9,150,1); canefield(-1.7,-1.15,-9,9,17,2,3.0); p=BARBO(hands=('fist','fist'),leg='#2a2523'); Bm=[beam(None,16,1.6,(3+i*1.2,11,2.2),(0,0,0),a=.20)[0] for i in range(2)]; L=[light('AREA',(-1.8,0,1.9),44,'#8fb0ff',.6),light('AREA',(1.2,2.2,2.2),90,'#ffcf90',.5)]; c=Cam(32)
    def u(t,k):
        y=3-5.4*t; p.root.location=(0,y,0); runlive(p,t,t*1.75,.34,(0,0),yaw=.0,anger=.8); p.face(open=.35,w=.8)
        for i,(l,o) in enumerate(zip(L,((-1.8,-.7,1.9),(1.2,2.2,2.2)))): l.location=(o[0],y+o[1],o[2]); l.rotation_euler=(V((0,y,1.1))-V(l.location)).to_track_quat('-Z','Y').to_euler()
        for i,b in enumerate(Bm): b.rotation_euler=(-.03,0,-.22+.25*math.sin(t*2.6+i*2))
        q=glide(k); c.look((-2.75,y-1.5+1.0*q,1.05+.15*q),(0,y-.35+.3*q,1.12),.03-.05*q)
    return u
def burnhut(k=11):
    sky_grad('#3a1a1c','#07060e',.8,0,.4); ground(40,40,wet=True,tex='dirt',uv=.3); B=mat('#1c1512',tex='shack',rough=1,tint='#4a3a30')
    [IK(box((w,.12,h),(x,0,z),B,0,uv=.42),.02) for w,h,x,z in((1.35,2.7,-1.25,1.35),(1.35,2.7,1.25,1.35),(1.3,.65,0,2.38))]; [IK(box((.12,3,2.7),(s*1.9,1.5,1.35),B,0,uv=.42),.02) for s in(-1,1)]; R=[IK(box((.14,3.6,.14),(x,1.3,2.85+.12*nz(x)),B,.01,rot=(.05*nz(x*3),.1*nz(x*5),0)),.014) for x in(-1.7,-.9,0,.9,1.7)]; IK(box((4.3,.16,.18),(0,-.1,2.78),B,.01),.02); box((3.6,.1,2.6),(0,3.0,1.3),emat('#c22a04',.55),0)
    F=Fire([(-1.3,-.18,0,1.3,1.9),(1.35,-.16,0,1.25,1.7),(-.9,.8,1.9,1.9,2.6),(.9,.9,1.8,2.0,2.9),(0,1.6,1.9,2.6,3.4),(-1.9,-.25,1.0,.9,2.0),(1.95,-.22,1.1,.9,1.9),(-.55,1.6,0,1.3,1.6),(.5,1.9,0,1.4,1.9)],k); L=[light('POINT',(0,-.7,2.6),520,'#ff7a24',.5),light('POINT',(0,1.0,1.2),420,'#ff8a30',.5)]
    def f(t): F.u(t); [setattr(l.data,'energy',e*(1+.22*nz(t*5,i)+.10*nz(t*11,i))) for i,(l,e) in enumerate(zip(L,(520,420)))]
    return f
@shot
def s_fire():
    f=burnhut(); P=palm(6.5,3); ginst(P,(-3.6,1.5,0),(0,0,2)); ginst(P,(4.0,3,0),(0,0,.4)); M_=[MAC(i,loc=(x,y,0),yaw=pi+z) for i,(x,y,z) in enumerate(((-.78,-4.2,-.12),(.80,-3.7,.16)))]; light('AREA',(0,-8,3),90,'#5f7fd8',2,(0,-3.6,1.2)); c=Cam(32)
    def u(t,k): f(t); [m.live(t+i,(0,0),k=.6) for i,m in enumerate(M_)]; q=glide(k); c.look((1.5-1.7*q,-8.4+1.0*q,.7+1.6*q),(0,0,1.75),-.05+.06*q)
    return u
@shot
def s_door():
    f=burnhut(10); box((1.5,.05,2.2),(0,.62,1.1),emat('#120503',1),0); e=[]
    for s in(-1,1): e.append(sph(.034,(s*.075,.5,.72),emat('#ff9408',1.3),None,(1,.5,1)))
    c=Cam(40)
    def u(t,k): f(t); z=ss(t,A('door',22.95),A('door',23.2)); [setattr(o,'scale',(1,.5,.02+.98*z)) for o in e]; q=ss(k)*.5+k*.5; c.look((.25-.25*q,-4.6+2.1*q,1.35-.35*q),(0,.4,1.10-.30*q),.03-.03*q)
    return u
@shot
def s_dogfire():
    f=burnhut(10); d=Dog((0,.3,0),0,band=False,seed=2); light('AREA',(-1.4,-3.4,1.2),20,'#6f8fff',.7,(0,-1.2,.5)); K=light('AREA',(.9,-3.2,1.2),40,'#ffb070',.5,(0,-1.2,.6)); pf=[Puff(lambda i=i:(d.root.location.x+(-.1+.1*i),d.root.location.y+.1*i,.72),1.1,i*.35,.26,(.05,.1,.5),.18) for i in range(3)]; c=Cam(42)
    def u(t,k): f(t); y=.35-.98*t; d.root.location=(0,y,0); d.trot(t*1.45,.17); d.face(t,(0,0),pitch=.10,ear=-.1,blink=False); [p.u(t) for p in pf]; q=glide(k); c.look((-.55+.45*q,y-2.35+.45*q,.34+.16*q),(0,y,.66+.05*q),.04-.05*q)
    return u
@shot
def s_order():
    sky('#1a1210',.3); floor(4,4,mat(tex='wood_dark',rough=.45,bump=.15),(0,0,0),.8); sheet('ordre0',.60,.84,(0,0,.004),(0,0,.05)); m=mat('#fff',tex='stampf',alphatex=True,rough=.9); pr=plane(.29,.29,(.175,-.235,.0075),m,(-pi/2,0,-.25)); g=empty((.175,-.235,0)); WD_=mat(tex='wood_desk',rough=.35); IK(cyl(.135,.05,(0,0,.035),mat('#2a1a18',rough=.4),g,bev=.008),.005); IK(loft(srings([(.06,.07,.07),(.10,.035,.035),(.17,.035,.035),(.22,.055,.055),(.27,.05,.05),(.30,.01,.01)]),WD_,g),.005); hd=hand(mat('#8a5638',tex='skin_d2',rough=.62,bump=.1),1,'fist',lambda o,k=1: ink(o,.004*k),1.55); hd.parent=g; hd.location=(.0,.03,.36); IK(cyl(.068,.42,(0,.06,.55),mat(tex='c_mac',rough=.9),g,(-.25,0,0)),.005); light('AREA',(-.7,.5,1.3),12,'#ffd29a',.15,(0,0,0)); light('AREA',(.8,-.4,1.0),6,'#ff5a4a',.3,(0,0,0)); c=Cam(40); th=.42
    def u(t,k): z=.55*(1-ei(t,.05,th)) if t<th else .62*eo(t,th+.10,.87); g.location.z=z; pr.hide_render=t<th; h=math.exp(-max(0,t-th)*9)*(t>=th); q=glide(k); c.look((-.16+.22*q,-.52+.14*q,1.62-.30*q-.03*h),(.05,-.05,0),.12-.12*q)
    return u
@shot
def s_posters():
    nightsky(.6); W=mat(tex='shack_b',rough=1,bump=.2); IK(box((24,.12,4),(4,0,2),W,0,uv=.35),.02); ground(40,14); r=random.Random(3); [sheet('ordre',.92,1.29,(-3.2+i*1.13,-.075,1.62+.05*nz(i*3.3)),(pi/2,.045*nz(i*2.7),0),None,.012) for i in range(9)]; p=ME(loc=(6.35,-.85,0),yaw=2.6,scarf=None); [light('AREA',(x,-2.4,2.9),70,'#ffc27a',.4,(x+.2,0,1.5)) for x in(-2.5,1.2,5.0)]; light('AREA',(7.7,-1.8,2.0),50,'#7f9dff',.5,(6.3,-.8,1.4)); light('AREA',(6.0,-3.0,1.8),30,'#ffc890',.5,(6.3,-.8,1.5)); c=Cam(36)
    def u(t,k):
        e=k*.35+.65*ss(k); X=-3.0+8.95*e; a=ss(t,1.30,1.72); p.root.rotation_euler=(0,0,2.75-2.55*a); p.live(t,(.2*(1-a),0),.0,brow=.9*a,yaw=.25*(1-a),k=.4); p.face(smile=-.6,open=.25*a); s=ss(k,.55,1); c.look((X-.9*(1-s)+.30*s,-2.45-.45*s,1.60),(X+.35*(1-s)+.50*s,-.4*s,1.58-.02*s),.05*(1-s))
    return u
def redset(bg=2.2):
    sky('#1a0204',.4); plane(9,7,(0,3,2),emat('#c4121a',bg)); floor(12,12,mat('#1a0406',rough=.12,spec=.8),(0,0,0))
@shot
def s_rule():
    redset(.62); d=Dog((0,0,0),1.25,seed=3); d.band.hide_render=False; light('AREA',(-1.6,1.3,1.8),60,'#ff3a30',.5,(0,0,.6)); light('AREA',(1.5,1.6,1.6),70,'#ff5a48',.4,(0,0,.6)); light('AREA',(0,-2.4,1.6),4,'#ffb0a0',.6,(0,0,.6)); c=Cam(44)
    def u(t,k): d.sit(t*.5); a=ss(t,.55,1.15); d.face(t,(.0,0),yaw=-.85*a,pitch=.02,blink=False); q=glide(k); an=-.35+.42*q; R=2.75-.35*q; c.look((R*math.sin(an),-R*math.cos(an),.50+.12*q),(0,-.05,.60),0)
    return u
@shot
def s_rulebig():
    redset(.50); d=Dog((0,.0,0),0,seed=3); light('AREA',(-1.1,-1.7,1.5),24,'#ffd0b0',.4,(0,-.3,.8)); light('AREA',(1.4,.9,1.6),60,'#ff4030',.4,(0,0,.8)); light('AREA',(-1.4,1.0,1.6),60,'#ff4030',.4,(0,0,.8)); c=Cam(46)
    def u(t,k): d.sit(t*.4); a=ss(t,.9,1.5); d.face(t+.8,(.0,0),roll=.30*math.sin(a*pi/1.0)*1.0+.0,pitch=-.04,ear=-.12*a); q=glide(k); c.look((.20-.28*q,-2.25+.50*q,.86),(0,-.1,.92+.02*q),.03-.04*q)
    return u
# ================================================================ ТВОЯ СОБАКА
def hutroom(w=4,d=4,h=2.55,door=True,dx=0,fl='floorh',back=True):
    W=mat(tex='shack',rough=1,bump=.2); floor(w,d,mat(tex=fl,rough=.5,bump=.2),(0,0,0),.6); box((w,d,.08),(0,0,h+.04),mat(tex='tin',rough=.8),0,uv=.4); [box((.1,d,h),(s*(w/2+.05),0,h/2),W,0,uv=.42) for s in(-1,1)]
    if back:
        if door: a,b=dx-.5,dx+.5; box((a+w/2,.1,h),((a-w/2)/2,d/2+.05,h/2),W,0,uv=.42); box((w/2-b,.1,h),((b+w/2)/2,d/2+.05,h/2),W,0,uv=.42); box((1,.1,h-2.05),(dx,d/2+.05,(h+2.05)/2),W,0,uv=.42); F=mat('#33251c',rough=.8); [IK(box((.09,.18,2.1),(dx+s*.54,d/2,1.05),F,.01),.008) for s in(-1,1)]; IK(box((1.2,.18,.09),(dx,d/2,2.09),F,.01),.008)
        else: box((w,.1,h),(0,d/2+.05,h/2),W,0,uv=.42)
def pdoor(loc,w=.98,h=2.03,side=1):   # дощатая дверь, петля слева (side=1)
    g=empty(loc); W=mat(tex='shack_r',rough=.9,bump=.2); IK(box((w,.055,h),(side*w/2,0,h/2),W,.006,parent=g,uv=.5),.008); [IK(box((w*.92,.03,.11),(side*w/2,s*.04,z),mat('#4a3426',rough=.9),.006,parent=g),.006) for z in(.4,1.0,1.65) for s in(-1,1)]; return g
@shot
def s_came():
    hutroom(4,4,2.55,True,0); sky_grad('#6a2c1c','#0b0d1e',.9,0,.30); floor(40,40,mat(tex='dirt',rough=.9),(0,22.2,-.02),.3); D_=pdoor((-.5,2,0)); p=ME(loc=(.50,.75,0),yaw=pi-.25,line=.006); d=Dog((0,2.75,0),0,band=False,seed=4); ginst(palm(6,3),(-2.4,9,0)); ginst(shack(0,False),(3.2,10,0),(0,0,.3)); F=Fire([(-.6,24,0,3,4.5),(1.0,25,0,3,3.6)],7); light('AREA',(-1.0,6,2.2),260,'#ff8a3c',.8,(0,2.7,.6)); light('AREA',(1.2,5,1.8),120,'#ff7a30',.6,(0,2.7,.6)); light('AREA',(-1.0,.4,1.9),44,'#ffc07a',.35,(0,2.4,.7)); light('AREA',(1.2,-1.2,2.0),13,'#7f9dff',.6,(.5,.4,1.2)); pf=[Puff(lambda i=i:(-.08+.09*i,2.95,.82),1.2,i*.4,.22,(.03,.1,.5),.16) for i in range(3)]; c=Cam(32)
    def u(t,k):
        a=eo(t,.02,.62); D_.rotation_euler=(0,0,1.75*a); F.u(t); p.L=V((-.30,-.40*(1-a)-.1,1.05-.2*a)); p.live(t,(0,-.3),k=.4,pitch=.10); d.sit(t); d.face(t,(.05,.1),pitch=-.02,ear=-.15*ss(t,.9,1.2)); d.tailp(.5*math.sin(t*9)*ss(t,.8,1.0),.75,-.2); [q.u(t) for q in pf]; q=ss(k)*.6+.4*glide(k); c.look((-.35+.15*q,-1.9+2.35*q,1.45-.60*q),(.0,2.6,.95-.28*q),.02)
    return u
@shot
def s_night():
    nightsky(1.0,'#7a3a2c','#0a0d22'); moonlight(1.1,(6,-7,0)); ground(90,120,wet=False,tex='dirt',uv=.2); S=[shack(0),shack(1),shack(2,False)]; P=palm(7,4); r=random.Random(5)
    for j in range(5):
        for i in range(-3,4): 
            if j==0 and abs(i)<1: continue
            ginst(S[r.randrange(3)],(i*5.4+r.uniform(-.8,.8)+(2.7 if j%2 else 0),5+j*6.2,0),(0,0,r.uniform(-.25,.25)),r.uniform(1.0,1.2)); 
            if r.random()<.4: ginst(P,(i*5.4+2.8,7+j*6.2,0),(0,0,r.random()*6),r.uniform(.8,1.1))
    d=Dog((0,0,0),pi+.12,band=False,seed=4); F=Fire([(-1.5,42,0,6,9),(1.5,43,0,6.5,11),(4,44,0,5,7)],9); light('POINT',(1,40,6),9000,'#ff7a28',2); plane(26,26,(1.5,46,8),emat('#ff6a20',1.3,.6,tex='glow',alphatex=True)); [setattr(plane(9+5*i,9+4*i,(2+2.2*i,47+i*1.5,13+6.0*i),emat('#5a3a34',.07,.75,tex='puff',alphatex=True)),'visible_shadow',False) for i in range(3)]; light('AREA',(1.2,2.2,1.6),44,'#ff9a50',.6,(0,0,.6)); light('AREA',(-1.6,-1.6,1.8),20,'#86a2ff',.7,(0,0,.6)); c=Cam(30)
    def u(t,k): F.u(t*.8); d.sit(t*.5); d.face(t,(0,0),yaw=.5*(1-ss(t,.2,.8)),ear=.05); q=ss(k)*.65+.35*k; c.look((-.55+.3*q,-1.9-1.6*q,.62+5.2*q),(.2+.5*q,8+14*q,.9+2.4*q),.02-.02*q)
    return u
def bucket(loc,parent=None,lv=.24):
    g=empty(loc,parent); M=METAL('#8b9298',.38); IK(loft([(0,.135,.135),(.02,.14,.14),(.29,.185,.185),(.30,.195,.195),(.31,.195,.195)],M,g,cap=False),.006); cyl(.137,.01,(0,0,.005),M,g); s=disc(.172,(0,0,lv),mat('#efeadd',tex='limew',rough=.18),g); s.rotation_euler=(-pi/2,0,0); tube([(-.19,0,.29),(-.17,.0,.10),(0,.04,.02+.0),(.17,0,.10),(.19,0,.29)],.006,M,g).rotation_euler=(1.9,0,0); return g,s
def brush(parent=None,s=1):
    g=empty((0,0,0),parent); g.scale=(s,)*3; IK(box((.16,.045,.05),(0,0,.0),mat(tex='wood_desk',rough=.5),.01,parent=g),.004); IK(cyl(.016,.24,(0,0,.14),mat(tex='wood_desk',rough=.5),g,bev=.005),.004); IK(loft([(-.13,.078,.024,3),(-.10,.082,.028,3),(-.02,.074,.02,3)],mat('#e6e0d2',tex='limew',rough=.4),g),.004); return g
def brushhand(parent=None,s=1):
    g=empty((0,0,0),parent); b=brush(g,s); hd=hand(mat('#c99a78',tex='skin_d1',rough=.62,bump=.1),1,'fist',lambda o,k=1: ink(o,.004*k),1.15*s); hd.parent=g; hd.location=(.0,.0,.27*s); IK(cyl(.052*s,.5*s,(0,0,.52*s),mat(tex='c_hyou',rough=.9),g),.005); return g
@shot
def s_lime():
    nightsky(.7); ground(20,20,wet=False,tex='dirt',uv=.5); bucket((0,0,0)); g=brushhand(None,1.0); g.rotation_euler=(.15,.30,0); [sph(random.Random(i).uniform(.008,.03),(.34*math.cos(i*1.9),.34*math.sin(i*1.9),.004),mat('#efeadd',rough=.3),None,(1,1,.25),10) for i in range(9)]; Dp=[sph(.011,(0,0,-1),mat('#f4f0e4',rough=.15),None,(1,1,1.4),10) for i in range(4)]; light('AREA',(-.9,-1.0,1.3),26,'#ffc27a',.3,(0,0,.25)); light('AREA',(1.0,.7,1.2),16,'#7f9dff',.4,(0,0,.3)); c=Cam(42)
    def u(t,k):
        z=mix(.56,.30,ss(t,.0,.34)); z=mix(z,.74,ss(t,.46,1.0)); g.location=(.02+.02*math.sin(t*5),0,z); g.rotation_euler=(.15,.30-.2*ss(t,.4,1.0),.5*t)
        for i,o in enumerate(Dp): q=t-.60-i*.09; o.location=(.02+.03*math.sin(i*2),.02*math.cos(i*3),max(.25,mix(.50+.08*i,.25,cl(q/.22)**2))) if q>0 else (0,0,-1)
        q=glide(k); c.look((-.42+.36*q,-1.05+.06*q,.98-.12*q),(.0,0,.30+.12*q),.06-.07*q)
    return u
@shot
def s_paint():
    nightsky(.7); ground(20,20,wet=False,tex='dirt',uv=.4); d=Dog((0,0,0),pi/2,seed=1); g=brushhand(None,1.05); light('AREA',(-.9,-1.5,1.7),30,'#ffc68a',.4,(0,0,.5)); light('AREA',(1.0,1.2,1.6),44,'#7f9dff',.5,(0,0,.5)); c=Cam(44)
    def u(t,k):
        # собака боком: перед (-Y) смотрит на +X; кисть идёт от хвоста (-X) к голове
        s=k*.3+.7*ss(k,.0,1.0); X=-.42+1.10*s; d.stand(t); d.face(t,(.0,0),yaw=-.55+.25*s,pitch=.05,ear=-.2); d.tailp(.35*math.sin(t*8),.7,.3); d.wash(X+.13,-1,.0,.16,(7,7,7),3); g.location=(X,-.20-.02*math.sin(t*9),.62+.055*math.sin(t*8.5)); g.rotation_euler=(-.75,.35,.1); q=glide(k); c.look((X*.45-.12,-1.98+.12*q,.90),(X*.62+.02,0,.62),.04-.06*q)
    return u
@shot
def s_shake():
    nightsky(.8); ground(20,20,wet=False,tex='dirt',uv=.4); ginst(shack(1),(.9,3.4,0),(0,0,.1),1.05); d=Dog((0,0,0),.25,seed=1); d.wash(9); p=ME(loc=(-.74,.85,0),yaw=.40); bucket((.55,.35,0)); Dp=[sph(.010+.008*(i%3),(0,0,-1),mat('#f4f0e4',rough=.2),None,seg=8) for i in range(34)]; r=random.Random(2); DV=[(r.uniform(-1,1)*2.2,r.uniform(-1.6,.6)*1.4,r.uniform(.4,2.2),r.uniform(0,.45)) for _ in Dp]; light('AREA',(-1.3,-2.0,1.9),44,'#ffcf98',.4,(0,0,.6)); light('AREA',(1.4,1.2,1.7),60,'#7f9dff',.5,(0,0,.6)); c=Cam(38)
    def u(t,k):
        d.stand(t); e=math.sin(cl(t/.75)*pi)**.7; w=math.sin(t*2*pi*5.2); d.body.rotation_euler=(0,.30*w*e,0); d.face(t,(0,0),roll=-.55*w*e,lid=.9*e,ear=-.9*e*abs(w)); d.tailp(.6*math.sin(t*34)*e,.7,.3)
        for o,(a,b,z,s) in zip(Dp,DV): q=t-s; o.location=(a*q*1.0,-.1+b*q,.62+z*q-4.2*q*q) if 0<q<.7 else (0,0,-1)
        p.L=V((-.18,-.30,1.42)); p.R=V((.12,-.32,1.44)); p.live(t,(.2,-.5),.6,k=.3,lean=-.08); p.face(smile=.8,open=.2); q=glide(k); c.look((.45-.4*q,-2.25+.25*q,.74),(-.12,.1,.66),-.03+.04*q)
    return u
# ================================================================ ОБЛАВА
@shot
def s_huts():
    nightsky(1.0); moonlight(2.6,(5,-8,0)); ground(60,40,wet=False,tex='dirt',uv=.3); H=[]; G=mat('#14161c',rough=.3)
    for i in range(6):
        x=-9+i*4.4; ginst(shack(i%3,False),(x,2.6,0),(0,0,.06*nz(i*3)),1.1); m=emat('#ffb052',3.2).copy(); o=box((.80,.02,.68),(x+.935,2.6-1.72,1.56),m,0); l=light('AREA',(x+.93,.70,1.5),26,'#ffa850',.6,(x+.93,-2,0)); H.append((x,m,l))
    P=palm(6.2,2); [ginst(P,(x,y,0),(0,0,x),z) for x,y,z in((-6.6,-2.6,1.0),(5.2,-2.9,.95),(9.5,-2.4,1.0),(-2,6,1.2),(6,7,1.2))]; m=MAC(0,yaw=pi/2); tr=torch(m.body,power=520,L=5,r=1.0,a=.30,spot=36); ml=light('AREA',(0,-2,2.2),120,'#a9c0ff',.7); c=Cam(36)
    def u(t,k):
        X=-6.6+3.75*t; m.root.location=(X,-.35,0); b=m.walk(t*1.9,.26); m.R=V((.24,-.38,1.05)); m.live(t,(0,0),dz=b,yaw=-.35*math.sin(t*2.2),k=.3); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(.12,0,.35+.45*math.sin(t*2.4)); ml.location=(X-.6,-2.4,2.4); ml.rotation_euler=(V((X,-.3,1.1))-V(ml.location)).to_track_quat('-Z','Y').to_euler()
        for x,mm,l in H: w=1-ss(X,x-1.0,x-.2); mm.node_tree.nodes['EM'].inputs[1].default_value=.03+3.2*w; l.data.energy=26*w
        q=glide(k); c.look((X-1.2+1.2*q,-7.0+.9*q,1.15+.5*q),(X+.7-.4*q,1.0,1.75),.02-.03*q)
    return u
@shot
def s_inside():
    sky('#0a0f22',.25); hutroom(4,3.4,2.5,False); p=ME(loc=(-.12,.95,0),yaw=.18,hands=('relax','open')); p.sit(.10); d=Dog((.42,.62,0),.35,seed=5); d.wash(9); d.sit(0); W=mat('#1c1410',rough=1); [box((.115,.04,3),(-2.6+i*.155,-1.35,1.3),W,0) for i in range(34)]; tl=light('SPOT',(-3.0,-4.6,1.35),1500,'#ffe2a8',.015,(0,.6,.8),46,.2); light('AREA',(1.5,.0,2.1),12,'#6f8fff',.6,(0,.8,.7)); light('AREA',(-1.5,.4,2.2),7,'#6f8fff',.6,(0,.8,.7)); c=Cam(36)
    def u(t,k):
        s=ss(t,.0,1.22); X=-4.4+4.3*s; tl.location=(X,-4.4,1.35); tl.rotation_euler=(V((X*.25,.7,.85))-V(tl.location)).to_track_quat('-Z','Y').to_euler(); a=ss(t,1.53,1.78); p.eh=[V((-.9,.1,-.3)),V((.9,-.2,-.5))]; p.L=V((-.10,-.36,.78)); p.R=V((.40,-.30,.92+.0)); p.live(t,(-.7+1.0*s,.05),.0,brow=.5+.5*a,yaw=-.25+.35*s,k=.3,dz=p.sitz); p.face(smile=-.5,open=.18*a); d.sit(t*.4); d.face(t,(-.6+.6*s,0),yaw=-.3+.3*s,ear=-.35*a); q=glide(k); c.look((.62-.44*q,-1.38+.14*q,1.12-.12*q),(.15,.8,.82),.04-.05*q)
    return u
@shot
def s_burst():
    nightsky(.95); moonlight(1.2,(-5,-6,0)); ground(40,40,wet=False,tex='dirt',uv=.35); W=mat(tex='shack',rough=1,bump=.2); [IK(box((w,.12,h),(x,1.2,z),W,0,uv=.42),.018) for w,h,x,z in((3.6,2.9,-2.35,1.45),(3.6,2.9,2.35,1.45),(1.12,.85,0,2.48))]; box((1.3,.05,2.2),(0,2.4,1.1),emat('#ffb050',1.1),0); D_=pdoor((-.53,1.14,0),1.04); p=ME(); d=Dog((0,0,0),0,seed=5); d.wash(9); light('SPOT',(0,3.6,1.5),900,'#ffdca0',.1,(0,-2,.6),70); FLW=[(light('AREA',(0,0,0),75,'#8fb0ff',.6),(-1.7,-2.6,2.2),(0,0,.9)),(light('AREA',(0,0,0),50,'#ffb878',.5),(1.8,-1.9,1.7),(0,0,.9))]; r=random.Random(4); CH=[(IK(box((.05,.02,r.uniform(.15,.4)),(0,0,-3),W,.003,uv=.5),.004),r.uniform(-1.6,1.6),r.uniform(-4,-1.5),r.uniform(.5,2.6),r.uniform(-9,9)) for _ in range(12)]; c=Cam(28)
    def u(t,k):
        a=eo(t,.06,.34); D_.rotation_euler=(0,0,-2.15*a); yd=1.9-4.7*max(0,t-.02); yp=2.5-4.9*max(0,t-.05); d.root.location=(.36,yd,.30*math.sin(cl((t-.10)/.55)*pi)); d.run(t*2.1+.1); p.root.location=(-.28,yp,0); runlive(p,t,t*1.8+.2,.34,(0,0),brow=.8); p.face(open=.5,w=.8); follow(FLW,yp)
        for o,vx,vy,vz,w in CH: q=t-.08; o.location=(vx*q+.2*vx,1.0+vy*q,1.2+vz*q-4.9*q*q) if q>0 else (0,0,-3); o.rotation_euler=(w*q,w*.7*q,0)
        q=glide(k); c.look((1.05-.5*q,-3.0-1.9*q,.55+.15*q),(0,mix(1.2,yp-.1,ss(k,.1,.8)),1.0),-.06+.07*q)
    return u
def runpair(p,d,y,t,x=(-.3,.42),dy=-.75,v=0,sp=1.8,rain=0,**k):
    p.root.location=(x[0],y,0); d.root.location=(x[1],y+dy,0); runlive(p,t,t*sp+.1,.32,k.pop('look',(0,0)),brow=.6,**k); p.face(open=.42,w=.8); d.run(t*2.15+.3)
def follow(L,y):
    for l,o,tg in L: l.location=(o[0],y+o[1],o[2]); l.rotation_euler=(V((tg[0],y+tg[1],tg[2]))-V(l.location)).to_track_quat('-Z','Y').to_euler()
@shot
def s_chase1():
    nightsky(1.0); moonlight(1.3,(-6,-5,0)); ground(60,120); street(-24,9,half=3.0,seed=1,lp=520,sh=.2); p=ME(); d=Dog(seed=5); d.wash(9); L=[(light('AREA',(0,0,0),66,'#9ab4ff',.7),(-2.6,-1.6,2.2),(0,0,1)),(light('AREA',(0,0,0),95,'#ffb060',.5),(1.8,1.6,2.0),(0,-.4,.9)),(light('AREA',(0,0,0),36,'#ffd0a0',.6),(-1.6,-3.2,1.3),(0,-.6,.8))]; r=random.Random(3); [IK(box((.42,.42,.42),(-1.9,-18+i*4.7,.21),mat(tex='shack_r',rough=1),.01,(0,0,r.random()),uv=.7),.012) for i in range(8)]; c=Cam(30)
    def u(t,k): y=8-6.6*t; runpair(p,d,y,t,x=(.28,-.40),dy=-.55); follow(L,y); q=glide(k); c.look((-3.45+.5*q,y+.6-1.7*q,.62+.35*q),(.1,y-.42-.15*q,.98),.04-.06*q)
    return u
@shot
def s_chase2():
    nightsky(1.0); moonlight(1.2,(5,-6,0)); ground(60,120); street(-20,9,half=3.0,seed=2,lp=420,sh=.2); p=ME(); d=Dog(seed=5); d.wash(9); P=[MAC(i) for i in range(3)]; TR=[torch(m.body,power=0,L=7,r=1.1,a=.20) for m in P]; L=[(light('AREA',(0,0,0),60,'#ffbe80',.5),(-1.6,-2.4,1.3),(0,-.5,.8)),(light('AREA',(0,0,0),70,'#8fb0ff',.6),(1.9,-1.4,1.9),(0,-.4,.9)),(light('AREA',(0,0,0),70,'#ffe0a8',.9),(0,5.2,2.2),(0,0,.9))]; c=Cam(26)
    def u(t,k):
        y=6-6.4*t; runpair(p,d,y,t+.4,x=(-.42,.22),dy=-1.15); follow(L,y)
        for i,(m,tr,x) in enumerate(zip(P,TR,(-1.5,.2,1.7))): m.root.location=(x,y+4.3+.7*(i%2)-.5*t,0); runlive(m,t+i,t*1.8+i*.37,.28); m.R=V((.22,-.40,1.12)); m.solve(); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(.06,0,.25*math.sin(t*5+i*2))
        q=glide(k); c.look((.75-.8*q,y-3.15-.15*q,.30+.14*q),(-.05,y-.2,.86),.05-.08*q)
    return u
@shot
def s_chase3():
    nightsky(1.2); moonlight(2.4,(4,-6,0)); ground(80,80,uv=.3); S=[shack(0),shack(1),shack(2)]; r=random.Random(7)
    for i in range(-3,4):
        for j in range(-3,4):
            if i==0 or j==0: continue
            ginst(S[(i*2+j)%3],(i*5.0+(-1.2 if i>0 else 1.2),j*5.0+(-1.2 if j>0 else 1.2),0),(0,0,r.choice([0,pi/2,pi,-pi/2])),1.12)
    P0=palm(5,3); ginst(P0,(-2.3,-6.4,0),(0,0,2)); ginst(P0,(5.4,3.0,0),(0,0,1)); p=ME(); d=Dog(seed=5); d.wash(9); P=[MAC(i) for i in range(2)]; TR=[torch(m.body,power=420,L=7,r=1.4,a=.22,spot=40) for m in P]; L=light('AREA',(0,0,6),160,'#a9c0ff',1.5); lamp((-1.8,1.9,0),500,yaw=0); lamp((8,-1.8,0),400,yaw=pi/2); c=Cam(34)
    def path(s):   # вниз по -Y, на перекрёстке поворот на +X
        R=1.5; a=6.5-R; q=R*pi/2
        if s<a: return V((0,6.5-s,0)),0
        if s<a+q: b=(s-a)/R; return V((R-R*math.cos(b),R-R*math.sin(b)-0,0)),b
        return V((R+(s-a-q),0,0)),pi/2
    def u(t,k):
        s=1.8+7.2*t; a,ya=path(s); b,yb=path(s+1.0); p.root.location=a+V((-.2,0,0)); p.root.rotation_euler=(0,0,ya); runlive(p,t,t*1.9,.34); d.root.location=b; d.root.rotation_euler=(0,0,yb); d.run(t*2.2)
        for i,(m,tr) in enumerate(zip(P,TR)): q,yq=path(max(0,s-2.6-1.5*i)); m.root.location=q+V((.5*(i*2-1),0,0)); m.root.rotation_euler=(0,0,yq); runlive(m,t+i,t*1.8+i*.4,.28); m.R=V((.22,-.40,1.1)); m.solve(); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(.10,0,.2*math.sin(t*6+i))
        m_=a*.75+V((.4,.2,0)); L.location=m_+V((-1,-1,6)); q=glide(k); c.look((m_.x-.6+.6*q,m_.y-2.8+.4*q,10.6-1.6*q),(m_.x+.1,m_.y+.2,0),.30-.42*q)
    return u
def deadend(lit=0):
    nightsky(.8); ground(40,40); W=mat(tex='concrete',rough=.95,bump=.2); IK(box((7,.3,4.2),(0,-1.2,2.1),W,0,uv=.35),.02); [IK(box((.3,9,3.4),(s*2.3,3,1.7),mat(tex='shack_b' if s<0 else 'shack_r',rough=1,bump=.2),0,uv=.4),.02) for s in(-1,1)]; [sheet('ordre',.66,.92,(x,-1.03,1.75),(pi/2,.05*x,pi)) for x in(-1.2,.95)]; IK(cyl(.3,.85,(1.75,-.62,.42),mat(tex='tin',rough=.6),bev=.02),.012); IK(box((.6,.5,.5),(-1.8,-.7,.25),mat(tex='shack_r',rough=1),.01,(0,0,.2),uv=.7),.012)
@shot
def s_chase4():
    deadend(); p=ME(); d=Dog(seed=5); d.wash(9); light('AREA',(-1.2,2.0,3.2),60,'#8fb0ff',.8,(0,-.4,.9)); light('AREA',(1.5,.6,2.4),34,'#ffb070',.5,(0,-.4,1)); T_=light('SPOT',(0,7.5,1.5),0,'#ffe6b0',.08,(0,-.6,1.1),40); c=Cam(28)
    def u(t,k):
        b=eo(t,.0,.62); y=3.6-3.45*b; a=ss(t,.60,.98); sp=1-ss(t,.35,.62)
        p.root.location=(-.22,y,0); d.root.location=(.45,y-.35*(1-a)+.0*a,0); p.root.rotation_euler=(0,0,pi*a)
        w=1-sp; runlive(p,t,1.15*eo(t,0,.95)+.2,.32,w=w,plean=-.10*math.sin(cl((t-.25)/.6)*pi),brow=.6+.4*w,yaw=.35*math.sin(a*pi)); d.run(1.3*eo(t,0,.95)+.1,.27,1,w)
        d.root.rotation_euler=(0,0,(pi-.25)*a); p.face(open=.4,w=.8); T_.data.energy=1500*ss(t,.86,1.2); q=ss(k)*.5+k*.5; c.look((.75-.65*q,y+3.3+.35*a,1.35+.05*q),(0,mix(y-1.6,y,a),1.12),.04-.05*q)
    return u
@shot
def s_light():
    deadend(); p=ME(loc=(-.18,.1,0),yaw=pi); d=Dog((.42,.22,0),pi-.2,seed=5); d.wash(9); T_=light('SPOT',(.25,4.2,1.55),1500,'#fff0cf',.05,(0,0,1.15),44); light('AREA',(-1.7,.6,2.4),30,'#7f9dff',.5,(0,0,1.1)); c=Cam(40)
    def u(t,k): a=ss(t,.10,.38)*(1-.45*ss(t,.8,1.2)); p.R=mix(V((.28,-.10,.8)),V((.10,-.34,1.56)),a); p.eh[1]=V((.9,-.1,-.5)); p.hr[1]=(0,0,-1.3*a); p.L=V((-.30,-.14,.84)); p.live(t,(.0,0),.42*a+.1,brow=.7,yaw=.16*a,lean=-.10*a,k=.4,dz=0); p.face(smile=-.9,open=.12); T_.location=(.25-.3*k,4.2-.3*k,1.55); d.stand(t); d.face(t,(-.3,0),lid=.45*a,ear=-.45,pitch=.06); d.tailp(0,-.5,-.6); q=glide(k); c.look((-.45+.5*q,3.15-.45*q,1.28),(.13,0,1.08+.03*q),-.03+.04*q)
    return u
@shot
def s_mcface():
    nightsky(.7); m=MAC(0); ground(30,30); ginst(palm(6,3),(-2.5,5,0)); m.shg.children; ez=m.ez
    for s in(-1,1): o=disc(.046,(s*.064,m.front(ez)-.0575,ez-.002),emat('#ffffff',1.15,tex='dogref'),m.head,30); o.scale=(1,1,.82); o.rotation_euler=(0,0,s*.10)
    light('AREA',(-.8,-1.4,1.0),16,'#ffe0b0',.3,(0,0,1.5)); light('AREA',(1.2,.9,2.1),60,'#7f9dff',.4,(0,0,1.5)); light('AREA',(-1.3,.9,2.1),50,'#ff9a50',.4,(0,0,1.5)); c=Cam(50)
    def u(t,k): a=ss(t,.1,1.2); m.live(t,(0,0),lean=.05+.20*a,pitch=.02+.03*a,k=.3,yaw=.06-.06*a,dz=0); m.face(smile=-.9); q=glide(k); c.look((.30-.26*q,-1.72+.08*q,1.20+.02*q),(.0,-.16*a,1.50-.02*a),.05-.05*q)
    return u
@shot
def s_dogrefsrc():
    sky('#20202a',.6); floor(12,12,mat('#3a3634',tex='cobble',rough=.4),(0,0,0),.5); box((9,.2,6),(0,1.6,3),mat(tex='concrete',rough=1),0,uv=.4); d=Dog(seed=5); d.wash(9); d.stand(0); d.face(.7,(0,.1),blink=False,ear=-.3); light('AREA',(0,-2.4,2),70,'#fff0d0',.4,(0,0,.5)); c=Cam(34)
    def u(t,k): c.look((0,-2.1,1.25),(0,-.1,.55))
    return u
@shot
def s_white2():
    deadend(); d=Dog((0,.2,0),pi,seed=5); d.wash(9); T_=light('SPOT',(-1.0,3.2,1.7),620,'#fff0cf',.04,(-.5,.2,.7),19,.18); light('AREA',(1.2,-.2,1.5),16,'#7f9dff',.5,(0,.2,.6)); light('AREA',(-.7,2.2,1.2),4,'#ffe0b0',.4,(0,.2,.6)); c=Cam(50)
    def u(t,k): a=ss(t,.0,.38); T_.rotation_euler=(V((.75*(1-a),.0,.70))-V(T_.location)).to_track_quat('-Z','Y').to_euler(); d.sit(t*.4); e=ss(t,.45,.6)-ss(t,.8,.95); d.face(t+1.0,(.75*e,.1*e),yaw=.0,pitch=-.03,ear=-.35,blink=True); d.root.rotation_euler=(0,0,pi); q=glide(k); c.look((-.35+.28*q,2.15-.22*q,.80),(0,.3,.68),.03-.03*q)
    return u
@shot
def s_passby():
    nightsky(.9); moonlight(1.0,(5,-6,0)); ground(40,60); street(2,4,half=3.0,seed=0,lp=360); m=MAC(0,loc=(.72,1.0,0),yaw=-.55); tr=torch(m.body,power=0,L=4,r=.7,a=.16); p=ME(); d=Dog(seed=5); d.wash(9); light('AREA',(-1.6,-3.0,1.7),46,'#ffc890',.6,(0,-.4,1.1)); light('AREA',(1.7,-1.0,2.2),40,'#8fb0ff',.6,(0,0,1.1)); light('AREA',(0,5,3),160,'#ffcf90',1,(0,0,1.2)); c=Cam(34)
    def u(t,k):
        a=ss(t,.05,.45); m.R=mix(V((.22,-.42,1.12)),V((.46,-.16,.98)),a); m.eh[1]=V((.7,.5,-.4)); m.live(t,(0,0),yaw=-.1-.55*ss(t,.4,1.2),pitch=.03,k=.4,dz=0); m.face(smile=-.6); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(.25,0,.2+1.1*a); y=1.3-1.55*t; p.root.location=(-.40,y,0); b=p.walk(t*1.75,.22); p.live(t,(.55*(1-ss(t,.6,1)),0),.05,yaw=.25*(1-ss(t,.6,1.0)),dz=b,k=.3,brow=.5); p.face(smile=-.2,open=.12*ss(t,.75,1)); d.root.location=(.06,y-.50,0); d.trot(t*1.9); d.face(t,(-.2,0),ear=-.3); d.tailp(0,-.4,-.4); q=glide(k); c.look((-.95+.55*q,-3.15-.05*q,.92+.1*q),(.02,mix(.5,-.2,q),1.08),-.03+.04*q)
    return u
@shot
def s_drop():
    nightsky(.9); ground(30,40); street(4,3,half=3.0,seed=0,lp=300,palms=False); d=Dog((0,0,0),.62,seed=5); G=mat('#dfefff',rough=.02,spec=1,emit=.35,ecol='#a8ccff'); dr=IK(loft(srings([(-.020,.004,.004),(-.014,.015,.015),(0,.019,.019),(.016,.012,.012),(.036,.003,.003)]),G),.0016); SP=[sph(.0055,(0,0,-2),G,seg=8) for _ in range(12)]; light('AREA',(-.9,-1.3,1.5),16,'#ffd0a0',.35,(0,0,.8)); light('AREA',(1.0,.9,1.6),46,'#86a6ff',.4,(0,0,.8)); light('AREA',(-.9,.9,1.4),30,'#86a6ff',.4,(0,0,.8)); th=A('drop',56.36); c=Cam(56); bk=[sph(.032,(0,0,0),mat('#0b0a0f',rough=.3),d.head,(1,.8,.7),16)]; bk[0].location=(.0,-.20,.052)
    def u(t,k):
        d.stand(t*.3); d.wash(9); up=ss(t,.2,.9)*(1-.25*ss(t,th,th+.3)); d.face(t,(-.1,.65*up),pitch=-.20*up,ear=-.1,blink=t>th+.02,lid=.0); bpy.context.view_layer.update(); hit=d.head.matrix_world@V((0,-.20,.075)); s=cl(t/th); z=.66*(1-(.62*s+.38*s*s)); dr.location=hit+V((0,0,z+.03)); dr.hide_render=t>=th; q=t-th
        for i,o in enumerate(SP): a=i*2*pi/12; kk=.7+.6*((i*5)%7)/6; o.location=hit+V((.34*kk*q*math.cos(a),.34*kk*q*math.sin(a),(.55+.45*((i*3)%5)/4)*q-2.4*q*q+.01)) if 0<q<.30 else V((0,0,-2))
        b=bk[0]; w=ss(t,th,th+.10)*.8+.5*ss(t,th+.1,th+.36); b.scale=(max(.001,1.0*w),max(.001,1.1*w),max(.001,.7*w)); e=ss(s,.25,1.0); tg=V(hit)+V((0,0,.30*(1-e)-.0)); g=glide(k); c.look((hit.x-.10-.30*(1-g),hit.y-1.22+.18*g,hit.z+.10+.26*(1-e)),tg+V((.02,.04,.02)),.05-.05*g)
    return u
@shot
def s_rain():
    nightsky(1.0); moonlight(1.2,(-5,-6,0)); ground(30,40); street(4,3,half=3.0,seed=0,lp=300,palms=False); d=Dog((0,0,0),.9,seed=5); pd=plane(1.9,1.9,(0,0,.012),mat('#eee9dc',tex='splat',alphatex=True,rough=.12),(-pi/2,0,0)); light('AREA',(-1.4,-1.8,1.6),36,'#ffcf9a',.4,(0,0,.5)); light('AREA',(1.4,1.2,1.7),66,'#86a6ff',.5,(0,0,.5)); light('AREA',(-1.4,1.3,1.4),40,'#86a6ff',.5,(0,0,.5)); c=Cam(40)
    def u(t,k): s=ss(t,.0,1.25); d.stand(t); d.wash(1.02-1.05*s,0,.95,.85,(15,15,1.6),2); d.face(t,(.0,-.3),pitch=.12,ear=-.75,yaw=-.5); d.tailp(0,-.7,-.5); z=.15+.95*s; pd.scale=(z,1,z*.8); q=glide(k); an=-.55+.75*q; R=2.40-.15*q; c.look((R*math.sin(an)+.08,-R*math.cos(an),.44+.10*q),(.13,-.02,.50+.06*q),.03-.04*q)
    return u
@shot
def s_turn():
    nightsky(.9); ground(40,50); street(2,4,half=3.2,seed=2,lp=260); m=MAC(0,yaw=pi); tr=torch(m.body,power=0,L=4,r=.7,a=.18); light('AREA',(-1.3,-1.8,2.0),34,'#ffc890',.4,(0,0,1.5)); light('AREA',(1.4,.8,2.1),66,'#86a6ff',.4,(0,0,1.5)); fl=light('SUN',(0,0,20),0,'#cfe0ff',.02,(-3,8,0)); c=Cam(46)
    def u(t,k): a=ss(t,.18,.52); m.root.rotation_euler=(0,0,pi-(pi-.12)*a); m.R=V((.24,-.40,1.10)); m.live(t,(0,0),yaw=-.45*math.sin(a*pi),k=.3,dz=0,lean=.06); m.face(open=.65*ss(t,.48,.62),w=.9); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(-.1,0,-.2); fl.data.energy=9*max(0,1-abs(t-.55)/.09)+6*max(0,1-abs(t-.70)/.07); q=glide(k); c.look((-.30+.28*q,-2.2+.52*q,1.40),(0,0,1.44),.03-.03*q)
    return u
@shot
def s_run2():
    nightsky(1.0); moonlight(1.5,(-6,-5,0)); ground(60,120); street(-24,9,half=3.0,seed=3,lp=420,sh=.2); p=ME(); d=Dog(seed=5); d.wash(.42,0,.95,.85,(15,15,1.6),2); P=[MAC(i) for i in range(2)]; TR=[torch(m.body,power=0,L=8,r=1.2,a=.22) for m in P]; L=[(light('AREA',(0,0,0),66,'#a6c0ff',.7),(-2.4,-2.0,2.1),(0,-.3,1)),(light('AREA',(0,0,0),100,'#ffb060',.5),(1.7,1.8,2.0),(0,-.4,.9)),(light('AREA',(0,0,0),34,'#ffd0a0',.6),(-1.4,-3.2,1.3),(0,-.6,.8))]; c=Cam(28)
    def u(t,k):
        y=9-6.9*t; runpair(p,d,y,t+.2,x=(-.40,.40),dy=-.45,sp=1.9); follow(L,y); [setattr(g,'rotation_euler',(-.9,0,0)) for g in d.ears]
        for i,(m,tr,x) in enumerate(zip(P,TR,(-.9,1.4))): m.root.location=(x,y+5.0+1.0*i,0); runlive(m,t+i,t*1.8+i*.4,.28); m.R=V((.22,-.40,1.12)); m.solve(); tr.location=V(m.R)+V((0,-.08,0)); tr.rotation_euler=(.05,0,.22*math.sin(t*5+i*2))
        q=glide(k); c.look((-1.5+1.3*q,y-3.35+.1*q,.40+.30*q),(.0,y-.30,.95),.05-.08*q)
    return u
def picket(y,h=1.15,x0=-4,n=26,m='shack'):
    F=mat(tex=m,rough=1); [IK(box((.24,.05,h+.10*nz(i*1.7)),(x0+i*.32,y,h/2),F,.012,rot=(0,.03*nz(i*2.1),0),uv=.5),.010) for i in range(n)]; IK(box((n*.32+.3,.05,.10),(x0+n*.16,y-.04,h*.72),F,.01),.01)
@shot
def s_fence():
    nightsky(1.15); moonlight(1.6,(-6,-3,0)); ground(40,50,wet=True,tex='dirt',uv=.3); g=empty(); F=mat(tex='shack',rough=1); [IK(box((.05,.24,1.10+.10*nz(i*1.7)),(0,-1.25+i*.32,.55),F,.012,uv=.5),.010) for i in range(26)]; moon((6.5,17,8.5),1.5); ginst(palm(6.5,3),(4.2,8,0)); ginst(shack(1),(-4.2,8,0),(0,0,.2),1.1); p=ME(yaw=-pi/2); d=Dog(yaw=-pi/2,seed=5); d.wash(.12,0,.95,.85,(15,15,1.6),2); light('AREA',(-1.6,-4.0,2.4),170,'#a6c0ff',.9,(0,0,1.3)); light('AREA',(2.6,2.4,3.2),160,'#8fb0ff',.7,(0,0,1.3)); light('AREA',(-3.2,2.2,2.0),80,'#ffb060',.7,(0,0,1.3)); c=Cam(32)
    def u(t,k):
        # бег по X слева направо, прыжок через забор x=0
        def arc(q,H): return H*math.sin(cl(q)*pi)
        X=2.5-5.2*t if 0 else -2.55+5.0*t; zp=arc((X+1.15)/2.3,.92); Xd=X+.95; zd=arc((Xd+1.05)/2.1,1.0); p.root.location=(X,.25,zp); d.root.location=(Xd,-.45,zd); p.root.rotation_euler=(0,0,pi/2); d.root.rotation_euler=(0,0,pi/2)
        ta,tb=.28,.74; ph=.62+(1.9*(t-ta) if t<ta else .22*(t-ta)/(tb-ta) if t<tb else .22+1.9*(t-tb)); a=ss(zp,.0,.55); runlive(p,t,ph,.32,w=a,plean=.34,pose=dict(ly=-.42,lz=.30,ry=.46,rz=.26,hip=.74,L=(-.34,-.38,1.22),R=(.36,.24,1.18)))
        ta,tb=.11,.53; d.run(.80+(2.1*(t-ta) if t<ta else .22*(t-ta)/(tb-ta) if t<tb else .22+2.1*(t-tb)),.30); p.face(open=.5,w=.8)
        q=glide(k); c.look((mix(-.9,.7,q),-4.35+.3*q,.62+.15*q),(mix(-.95,1.0,q),0,1.28),.03-.05*q)
    return u
@shot
def s_home():
    nightsky(1.0); moonlight(1.3,(5,-6,0)); ground(40,40,wet=True,tex='dirt',uv=.3); W=mat(tex='shack',rough=1,bump=.2); [IK(box((w,.12,h),(x,0,z),W,0,uv=.42),.018) for w,h,x,z in((2.0,2.6,-1.5,1.3),(2.0,2.6,1.5,1.3),(1.0,.5,0,2.35))]; IK(box((5.4,3.6,.08),(0,1.4,2.78),mat(tex='tin',rough=.5,bump=.2),0,(.08,0,0),uv=.45),.02); box((3.6,.05,3.0),(0,2.8,1.5),emat('#ffa040',.9),0); floor(4,3,mat(tex='floorh',rough=.5),(0,1.5,.01),.6); D_=pdoor((-.5,-.06,0)); ginst(palm(6.5,3),(-2.9,2,0)); p=ME(yaw=pi); d=Dog(yaw=pi,seed=5); d.wash(.02,0,.95,.85,(15,15,1.6),2); light('POINT',(0,1.2,1.9),190,'#ffb060',.1); light('AREA',(-2,-5,3),110,'#8fb0ff',.8,(0,-1.5,1)); c=Cam(30)
    def u(t,k):
        y=-3.3+4.9*t; p.root.location=(-.15,min(y,1.9),0); runlive(p,t,t*1.9,.32); d.root.location=(.22,min(y+1.2,2.2),0); d.run(t*2.15); a=ss(t,.86,1.18); D_.rotation_euler=(0,0,-1.7*(1-a)); q=ss(k)*.4+.6*k; c.look((.55-.5*q,-6.6+3.9*q,.55+.65*q),(0,0,1.02+.05*q),.04-.04*q)
    return u
# ================================================================ РАЗВЯЗКА
@shot
def s_bolt():
    sky('#0a0d1a',.25); hutroom(4,4,2.55,False); D_=pdoor((-.5,1.95,0)); F=mat('#33251c',rough=.8); [IK(box((.10,.14,2.1),(s*.55,1.95,1.05),F,.01),.008) for s in(-1,1)]; M_=METAL('#6b6e76',.4); br=IK(box((.92,.045,.10),(0,1.84,1.12),mat(tex='wood_desk',rough=.6),.01),.006); [IK(box((.05,.11,.17),(s*.40,1.86,1.10),M_,.008),.005) for s in(-1,1)]; S=mat('#c99a78',tex='skin_d1',rough=.62,bump=.1); H=[]
    for s in(-1,1): g=empty(); h=hand(S,s,'hold',lambda o,k=1: ink(o,.004*k),1.25); h.parent=g; h.rotation_euler=(-pi/2,0,s*.2); IK(cyl(.062,1.3,(s*.18,-.74,-.17),mat(tex='c_hyou',rough=.9),g,(pi/2-.2,0,s*.25)),.005); H.append(g)
    light('AREA',(-1.0,.3,1.9),16,'#ffb870',.3,(0,1.8,1.1)); light('AREA',(1.2,.4,1.6),12,'#7f9dff',.5,(0,1.8,1.1)); c=Cam(40); th=A('bolt',64.08)
    def u(t,k):
        z=.55*(1-ei(t,.42,th))if t<th else 0; j=.012*math.exp(-max(0,t-th)*10)*math.sin(max(0,t-th)*40)*(t>th); br.location=(.0,1.84,1.12+z+j); br.rotation_euler=(0,.10*(1-ss(t,.6,th)),0); o=ss(t,th+.08,1.42)
        for s,g in zip((-1,1),H): g.location=(s*.24,1.80-.30*o,1.12+z+.0-.10*o)
        q=glide(k); c.look((.50-.42*q,.05+.28*q,1.42-.12*q),(0,1.85,1.16+z*.22),.05-.05*q)
    return u
def hutnight(cand=True):
    sky('#0a0d1a',.25); hutroom(4.6,5,2.55,False); D_=pdoor((-.5,2.44,0)); IK(box((.92,.045,.10),(0,2.33,1.12),mat(tex='wood_desk',rough=.6),.01),.006)
@shot
def s_relief():
    hutnight(); p=ME(loc=(0,2.05,0),yaw=0); light('AREA',(-1.2,.2,1.5),18,'#ffb870',.4,(0,2,1.0)); light('AREA',(1.4,.5,1.9),15,'#7f9dff',.5,(0,2,1.0)); c=Cam(42)
    def u(t,k): a=ss(t,.0,.8); h=.60-.42*a; p.sit(h); p.L=V((-.24,-.30,.86)); p.R=V((.24,-.30,.86)); p.live(t,(0,.1),.15+.85*ss(t,.25,.5)*(1-ss(t,.95,1.08)),pitch=-.12*ss(t,.2,.6),k=.3,brow=.4,dz=p.sitz); p.face(smile=.5,open=.35*math.sin(cl(t/.9)*pi)); q=glide(k); c.look((-.35+.30*q,-.20+.30*q,1.25-.32*a),(0,2,1.34-.42*a),.03-.03*q)
    return u
@shot
def s_nodog():
    hutnight(); p=ME(loc=(-.25,2.05,0),yaw=0); p.sit(.18); plane(.8,.8,(.62,1.35,.012),mat('#eee9dc',tex='splat',alphatex=True,rough=.15),(-pi/2,0,0)); Q=mat('#eee9dc',tex='pawp',alphatex=True,rough=.2); [plane(.15,.15,(.78+.16*(i%2)+.10*i,1.05-.30*i,.011),Q,(-pi/2,0,-.35)) for i in range(4)]; light('AREA',(-1.4,.0,1.5),18,'#ffb870',.4,(0,2,.9)); light('AREA',(1.5,.3,1.9),20,'#7f9dff',.5,(.4,1.6,.4)); c=Cam(40)
    def u(t,k): a=ss(t,.08,.42); p.L=V((-.24,-.30,.86)); p.R=V((.24+.12*a,-.30,.86-.1*a)); p.live(t,(.9*a,-.5*a),.05,yaw=.62*a,pitch=.14*a,k=.3,brow=.2+.8*ss(t,.4,.7),dz=p.sitz); p.face(smile=.5-1.2*a,open=.22*ss(t,.45,.7)); q=ss(k,.25,.92); g=glide(k); c.look((-.18+.55*q,-.12+.05*g,.98-.0*q),mix((-.25,2,.92),(.62,1.35,.22),q),.02-.05*q)
    return u
def trail():
    # следы белой известью: лапы -> босые ступни; дальше приоткрытая кухня со светом
    sky('#0a0d1a',.25); W=mat(tex='shack',rough=1,bump=.2); floor(4,16,mat(tex='floorh',rough=.32,bump=.2,spec=.5),(0,4,0),.6); [box((.1,16,2.6),(s*1.6,4,1.3),W,0,uv=.42) for s in(-1,1)]; Q=mat('#eee9dc',tex='pawp',alphatex=True,rough=.2,emit=.05,ecol='#eee9dc'); R=mat('#eee9dc',tex='footp',alphatex=True,rough=.2,emit=.05,ecol='#eee9dc'); r=random.Random(2)
    for i in range(15): plane(.17,.17,((-.10 if i%2 else .10)+.05*math.sin(i*.7),-1.6+i*.29,.006),Q,(-pi/2,0,.08*nz(i*2.3)))
    for i in range(8): o=plane(.17*(1 if i%2 else -1),.34,((-.13 if i%2 else .13)+.03*math.sin(i),2.85+i*.46,.007),R,(-pi/2,0,.05*nz(i*1.9)))
    for i in range(46): q=r.uniform(.006,.022); sph(q,(r.gauss(0,.22),r.uniform(-2,6.5),.002),mat('#eee9dc',rough=.2),None,(1,1,.2),8)
    [box((w,.1,2.6),(x,7.0,1.3),W,0,uv=.42) for w,x in((1.1,-1.05),(1.1,1.05))]; box((1.0,.1,.6),(0,7,2.3),W,0,uv=.42); g=pdoor((-.5,6.92,0)); g.rotation_euler=(0,0,-.95); light('AREA',(.2,8.6,1.6),190,'#ff9c48',.7,(0,4.5,0)); box((3,.05,2.6),(0,9.6,1.3),emat('#ff9a48',.8),0); light('AREA',(-1.2,-1.5,2.2),18,'#7f9dff',.7,(0,1,0)); light('AREA',(1.2,3.0,2.3),18,'#7f9dff',.7,(0,3,0)); light('AREA',(-1.2,1.2,2.2),9,'#ffb870',.4,(0,1.6,0))
@shot
def s_prints():
    trail(); c=Cam(30,2.2)
    def u(t,k): q=ss(k)*.4+.6*k; y=-2.7+2.2*q; c.look((.42-.30*q,y,.20+.05*q),(0,y+1.7,.05),.05-.05*q,focus=.95)
    return u
def trailcam(c,x):   # сквозной проезд paws+feet: x 0..1 по обоим планам
    e=x*.55+.45*ss(x); y=.35+4.35*e; z=1.55-.50*ss(x,.55,1); up=ss(x,.62,1.0); c.look((0,y-.42-.55*up,z),(0,y+.05+2.2*up,.0+.62*up),.10-.10*x)
@shot
def s_paws():
    trail(); c=Cam(34); a,b=T0['paws'],T0['feet']; e=[m for m in ML if m[0]=='feet'][0][2]
    return lambda t,k: trailcam(c,t/(e-a))
@shot
def s_feet():
    trail(); c=Cam(34); a,b=T0['paws'],T0['feet']; e=[m for m in ML if m[0]=='feet'][0][2]
    return lambda t,k: trailcam(c,(b-a+t)/(e-a))
def kitch():
    sky('#0a0d1a',.3); hutroom(4.4,5,2.55,False); IK(box((1.5,.75,.05),(0,.75,.74),mat(tex='wood_desk',rough=.4,bump=.15),.01,uv=.8),.008); [IK(box((.06,.06,.72),(x,y,.36),mat(tex='wood_dark',rough=.6),.006),.006) for x in(-.68,.68) for y in(.45,1.05)]; cyl(.035,.16,(.42,.78,.85),mat('#eadfc4',rough=.4)); fl=IK(loft([(0,.004,.004),(.02,.016,.016),(.05,.010,.010),(.075,.002,.002)],emat('#ffd890',26),None,(.42,.78,.935)),.0); L=light('POINT',(.42,.78,1.08),58,'#ff9c40',.05); plane(.9,1.0,(-1.1,2.48,1.55),emat('#fff',.55,tex='win_haiti')); [IK(box((.05,.06,1.1),(-1.1+x,2.45,1.55),mat('#33251c'),.006),.005) for x in(-.48,0,.48)]; IK(box((1.3,.25,.04),(1.2,2.32,1.6),mat(tex='wood_dark'),.006),.006); [IK(cyl(.06,.16,(.8+i*.24,2.32,1.70),mat(('#a3322c','#3f6394','#cf9a35','#5d7f4a')[i],rough=.4),bev=.01),.005) for i in range(4)]; return L,fl
def THEMAN(**k):
    p=BARBO(hands=('relax','relax'),**k); p.sit(.46); C=mat('#c41c22',rough=.8,emit=.05,ecol='#c41c22'); IK(torus(.094,.024,(0,-.005,1.262),C,p.body)); IK(prism([(-.115,.0),(.115,0),(.0,-.21)],.016,C,p.body,(0,-.158,1.250),(-.16,0,0),bevel=.003)); hr,hb=empty((0,0,0),p.head),empty((0,0,0),p.body); WH=washmat(hr,'washhair'); WC=washmat(hb,'washcloth',tex='c_barbo'); CM=bpy.data.materials
    for m,ref,th,kz in((WH,'h',.70,.95),(WC,'c',1.30,.95)):
        n=m.node_tree.nodes; n['TH'].inputs[0].default_value=th; n['KZ'].inputs[1].default_value=kz; n['KN'].inputs[1].default_value=.85; n['MP'].inputs['Scale'].default_value=(15,15,1.6); n['MP'].inputs['Location'].default_value=(2,0,0)
    for o in grp(p.root):
        if o.type not in('MESH','CURVE'): continue
        for sl in o.material_slots:
            if sl.material==p.HM and o.matrix_world is not None: sl.material=WH if o not in [e[4] for e in p.eyes] else sl.material
            elif sl.material and any(nd.type=='TEX_IMAGE' and nd.image and 'c_barbo' in nd.image.filepath for nd in (sl.material.node_tree.nodes if sl.material.use_nodes else [])) and sl.material is not WC: sl.material=WC
    return p
@shot
def s_man():
    L,fl=kitch(); chair((0,.05,0),pi); p=THEMAN(loc=(0,.08,0),yaw=pi); W=mat(tex='shack',rough=1,bump=.2); [box((1.7,.1,2.6),(s*1.38,-1.9,1.3),W,0,uv=.42) for s in(-1,1)]; [IK(box((.10,.16,2.1),(s*.54,-1.95,1.05),mat('#33251c',rough=.8),.01),.008) for s in(-1,1)]; box((1.1,.1,.5),(0,-1.9,2.32),W,0,uv=.42); light('AREA',(-1.5,-.6,2.2),20,'#6f8fff',.6,(0,0,1.0)); light('AREA',(1.2,-1.4,1.2),7,'#6f8fff',.6,(0,0,1.0)); floor(4,4,mat(tex='floorh',rough=.4),(0,-4.4,0),.6); R=mat('#eee9dc',tex='footp',alphatex=True,rough=.2); [plane(.17*(1 if i%2 else -1),.34,(-.12 if i%2 else .12,-2.7+i*.45,.007),R,(-pi/2,0,0)) for i in range(5)]; c=Cam(36)
    def u(t,k): L.data.energy=58*(1+.14*nz(t*6)); fl.scale=(1,1,1+.2*nz(t*7)); p.L=V((-.24,-.38,.80)); p.R=V((.34,-.05,.66)); p.live(t,(0,0),k=.5,pitch=.16,dz=p.sitz); q=ss(k)*.45+.55*k; c.look((.30-.38*q,-3.7+1.75*q,1.05+.10*q),(0,.1,1.02),.02-.02*q)
    return u
@shot
def s_hand():
    sky('#0a0d1a',.3); floor(4,4,mat(tex='floorh',rough=.28,bump=.2,spec=.5),(0,0,0),.7); box((5,.1,2.6),(0,1.8,1.3),mat(tex='shack',rough=1,bump=.2),0,uv=.42); S=mat('#8a5638',tex='skin_d3',rough=.45,bump=.1); W=mat('#f2eee2',tex='limew',rough=.18); g=empty((0,0,.66)); I=lambda o,k=1: ink(o,.0045*k)
    I(loft([(.10,.050,.036,2.4),(.02,.052,.037,2.4),(-.04,.074,.036,2.6),(-.12,.092,.036,2.8),(-.165,.090,.032,2.8),(-.185,.070,.022,2.4)],S,g,seg=26)); IK(cyl(.098,.8,(0,0,.44),mat(tex='c_barbo',rough=.9),g),.006); IK(cyl(.085,.05,(0,0,.035),mat('#d9d2c0',rough=.8),g,bev=.01),.005); FT=[]
    for x,x1,L,r in((-.068,-.092,.150,.0205),(-.023,-.028,.190,.0225),(.024,.032,.180,.0215),(.066,.088,.135,.019)):
        P=[(x,0,-.150),(x+(x1-x)*.35,-.012,-.150-L*.38),(x+(x1-x)*.7,-.012,-.150-L*.72),(x1,.004,-.150-L)]; I(tube(P,r,S,g,smooth=True,taper=lambda u:1.08-.16*u)); c0=.35+.12*math.sin(x*60); Q=[tuple(V(P[1]).lerp(V(P[2]),c0)),P[2],P[3],(x1,.004,-.150-L-.008)]; I(tube(Q,r*1.13,W,g,smooth=True,taper=lambda u:1.0-.10*u),.8); FT.append((x1,.004,-.150-L-.02))
        for j in(-1,1): z=-.150-L*.38; tube([(x+(x1-x)*.35+j*r*.6,-.012-r*.75,z+.030+.018*j),(x+(x1-x)*.45+j*r*.6,-.012-r*.8,z-.03)],r*.36,W,g,res=1)
    I(tube([(.078,-.004,-.055),(.120,-.02,-.110),(.128,-.026,-.165),(.118,-.022,-.205)],.0235,S,g,smooth=True,taper=lambda u:1.1-.2*u)); I(tube([(.127,-.026,-.150),(.128,-.026,-.170),(.118,-.022,-.212)],.0262,W,g,smooth=True),.8)
    for x,z,q in((-.045,-.02,.10),(.012,-.05,.13),(.050,.0,.07)): tube([(x,-.038,z),(x+.004,-.040,z-q*.5),(x-.002,-.038,z-q)],.0065,W,g,res=1,taper=lambda u:.6+.9*u)
    tip=V(FT[1])+V((0,0,.66)); dr=[IK(sph(.0125,(0,0,-1),W,None,(1,1,1.35),12),.002) for _ in range(3)]; pd=plane(.6,.6,(tip.x,tip.y,.006),mat('#eee9dc',tex='splat',alphatex=True,rough=.12),(-pi/2,0,0)); SP=[sph(.006+.003*(i%2),(0,0,-1),W,seg=8) for i in range(9)]
    light('AREA',(-.9,-.9,1.0),18,'#ffa858',.25,(0,0,.5)); light('AREA',(.9,.6,1.1),24,'#7f9dff',.4,(0,0,.5)); light('AREA',(-.8,.9,.9),14,'#ff8a40',.4,(0,0,.5)); c=Cam(50,3.0); TD=[A('hand',x) for x in(73.97,74.58,75.18)]
    def u(t,k):
        ri=-1
        for o,t0 in zip(dr,TD):
            q=t-t0+.25
            if q<0: w=cl((q+.40)/.40); o.location=tip+V((0,0,-.006-.010*w)); o.scale=(w+.001,w+.001,1.35*w+.001)
            else: z=tip.z-.016-4.9*q*q*1.1; o.scale=(.9,.9,1.6); o.location=(tip.x,tip.y,z if z>.01 else -1)
            if t>t0: ri=t-t0
        for i,o in enumerate(SP): a=i*.698; q=ri; v=.5+.5*((i*5)%7)/6; o.location=(tip.x+.5*v*q*math.cos(a),tip.y+.5*v*q*math.sin(a),.01+1.5*v*q-4.9*q*q) if 0<q<.31*v else (0,0,-1)
        w=.45+.55*ss(t,0,2); pd.scale=(w,1,w); g.rotation_euler=(.02*math.sin(t*1.7),.02*math.sin(t*1.3),.10*math.sin(t*.9)); q=ss(k)*.5+.5*k; c.look((-.30+.24*q,-1.35+.12*q,.70-.34*q),(tip.x+.02,0,.52-.24*q),.04-.04*q,focus=1.3)
    return u
@shot
def s_end():
    L,fl=kitch(); chair((0,.05,0),pi); p=THEMAN(loc=(0,.08,0),yaw=pi); light('AREA',(-1.5,-.9,2.1),24,'#7f9dff',.5,(0,0,1.45)); K=light('AREA',(.75,-1.35,1.35),20,'#ffb06a',.3,(0,0,1.45)); fs=light('SUN',(0,0,20),0,'#cfe0ff',.02,(-4,-7,0)); c=Cam(48)
    for e,pu,l,lo,br in p.eyes: er=.047; sph(er*.66,(0,-er*.68,0),mat('#d99a26',rough=.25,emit=.35,ecol='#ffae20'),pu,(1,.62,1),18); sph(er*.38,(0,-er*.98,0),mat('#040303',rough=.15,spec=.8),pu,(1,.5,1),14); sph(er*.13,(-er*.18,-er*1.18,er*.22),emat('#ffffff',2),pu,seg=8)
    def u(t,k):
        L.data.energy=58*(1+.14*nz(t*6)); a=ss(t,.10,1.15); b=ss(t,1.15,1.65); p.L=mix(V((-.24,-.38,.80)),V((-.34,-.02,.66)),a); p.R=mix(V((.24,-.38,.80)),V((.34,-.08,.70)),a); p.root.rotation_euler=(0,0,pi-2.15*a); p.live(t,(.45*(1-b),0),.30-.16*b,yaw=-.82*a,twist=-.20*a,pitch=.10*(1-a),k=.25,anger=.3,blink=False,dz=p.sitz); p.face(smile=-.3+1.5*b,w=1+.2*b); fs.data.energy=8*max(0,1-abs(t-1.32)/.08)+5*max(0,1-abs(t-1.50)/.07); q=ss(k)*.4+.6*k; c.look((.12+.05*q,-2.05+.62*q,1.24+.10*q),(.02,.05,1.18+.12*q),.03-.03*q)
    return u
