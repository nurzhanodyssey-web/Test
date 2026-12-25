from tk import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def hide(root,v):
    for q in grp(root): q.hide_render=v
def nolight(l,root):   # свет l не падает на root и его детей
    co=bpy.data.collections.new('nl'); l.light_linking.receiver_collection=co
    for o in grp(root):
        if o.type!='EMPTY': co.objects.link(o)
    for q in co.collection_objects: q.light_linking.link_state='EXCLUDE'
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
def shk(t,t0,a=.02,d=9): q=t-t0; return a*math.exp(-q*d)*math.sin(q*88) if q>0 else 0
@shot
def s_tcast():
    sky('#3a3a44',.8); floor(20,20,mat(tex='concrete',rough=.9),(0,0,0),.5); P=[TIM('king'),TIM('old'),TIM('clay'),ME(),ELD1(),ELD2(),SCI(0),SCI(1),SCI(2),WRK(0)]; clayer(P[2]); headonly(P[2])
    for i,p in enumerate(P): p.root.location=((i%5-2)*.95,1.6*(i//5==0),.75*(i//5==0)); p.live(1,(0,0),.12); p.solve()
    light('AREA',(-2,-4,4),300,'#ffffff',1,(0,0,1)); light('AREA',(3,-3,3),120,'#ffd0a0',1,(0,0,1)); c=Cam(28)
    def u(t,k): c.look((0,-5.6,1.8),(0,0,1.45),0)
    return u
@shot
def s_theads():
    sky('#3a3a44',.8); P=[TIM('king'),TIM('old'),TIM('clay')]; clayer(P[2]); headonly(P[2])
    for i,p in enumerate(P): p.root.location=((i-1)*.62,0,0); p.live(1,(0,0),.12); p.solve()
    s,j=skull(None,(0,-.4,.78)); mh,fo=bighand3(); mh.location=(-.62,-.5,.95); mh.scale=(.9,)*3; light('AREA',(-2,-4,3),160,'#ffffff',1,(0,0,1.4)); light('AREA',(3,-3,3),60,'#ffd0a0',1,(0,0,1)); c=Cam(50)
    def u(t,k): c.look((0,-3.6,1.35),(0,0,1.28),0)
    return u
@shot
def s_tgur():
    sky_grad('#f4a95c','#4a5f96',.85,.02,.62); light('SUN',(0,0,20),3.0,'#ffcf96',.04,(8,3,-4)); floor(200,200,mat(tex='dusty',rough=1),(0,0,0),.2); G=gur(); ginst(G,(0,18,0)); C=[shrine(k) for k in range(4)]; [ginst(C[i],(-13+8.6*i,0,0)) for i in range(4)]; T_=treeT(); ginst(T_,(9,-4,0)); c=Cam(26)
    def u(t,k): c.look((0,-26,6),(0,10,8),0)
    return u
@shot
def s_tprops():
    sky('#3a3a44',.7); floor(20,20,mat(tex='concrete',rough=.9),(0,0,0),.5); g,cr,R,d=cine(None,(-1.5,0,1.35)); topchan(); lowtable((0,-.1,.46)); [piala(i,None,(x,-.15,.74)) for i,x in enumerate((-.25,.05,.3))]; teapot(None,(-.02,.12,.74)); samovar((1.9,.4,0)); b,op,lf=book(None,(.0,-1.6,.02),2); lf(.4); horn(None,(1.9,0,1.9),(0,0,.4)); cage((.9,-.3,1.5)); s,_,_=skel((0,-3.0,.05),pi/2); jadeslab(None,(-2.4,-1.4,0)); light('AREA',(-2,-5,5),420,'#ffffff',1,(0,0,.6)); light('AREA',(3,-3,3),120,'#ffd0a0',1,(0,0,1)); c=Cam(30)
    def u(t,k): c.look((.3,-6.4,3.6),(0,-.8,.7),0)
    return u
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','CEw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','TI','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('TI')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='TI': win=TIM('king',hands=('relax','hold')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.90,)*3; mc=saber(win.body,s=1.0)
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
        # выхватывает саблю, упирает остриём в пол; правая рука без двух пальцев ложится на бороду
        z=ss(t,4.40,5.00); y=ss(t,5.50,6.05); w_=ss(t,6.45,6.95); win.R=mix(mix(V((.26,-.10,.74)),V((.30,-.30,1.30)),z),V((.27,-.30,.92)),y); win.L=mix(V((-.27,-.06,.72)),V((-.085,-.285,1.16)),ss(t,4.95,5.45)); win.eh=[V((-.9,.2,-.4)),V((.9,.2,-.4))]; an=mix(mix(.10,pi-.25,z),.0,y); mc.location=V(win.R)+V((0,-.05,.0)); mc.rotation_euler=(-.05,an*(1),0)
        win.live(t,(0,.02),.34-.16*ss(t,5.1,5.5),yaw=.06,pitch=.10*(1-ss(t,4.5,5.2))-.02,k=.35,anger=.0,blink=t>4.4,side=-.05*math.sin(w_*pi),dz=-.03*math.sin(w_*pi)); win.face(smile=-.9+.9*ss(t,6.5,7.1))
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,7.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.95,1.62),z),(-.05,-2.12,1.72),y); tg=mix(mix((0,0,1.52),(0,0,1.60),z),(.0,0,1.60),y); c.look(p,tg,-.01*math.sin(t*1.1))
    return u

# ================================================================ ХУК
def shaft(x,y,z,rx=0,ry=0,L=6,r=.9,a=.10,k=.6): return beam(None,L,r,(x,y,z),(pi/2+rx,ry,0),k,a)   # столб света вниз
@shot
def s_tomb():
    sky('#0a0f1e',.35); hall(); tombs(); railm(2.05,4.2); IK(box((.86,2.3,.16),(0,0,.08),mat(tex='marb',rough=.4),.02,uv=.6),.012); J=jadeslab(None,(0,0,.16)); S=light('SPOT',(-1.2,2.2,5.2),900,'#a8c4ff',.12,(0,0,.4),30,.5); light('AREA',(-2.4,-1.5,2.6),36,'#7f9fff',.9,(0,0,.4)); W_=light('AREA',(1.9,1.4,1.5),42,'#ffb060',.5,(0,.2,.4)); light('AREA',(0,2.6,.5),30,'#ff9a50',.9,(0,3.7,2.6)); BM=beam(None,6.4,.85,(-1.2,2.2,5.2),(.98+.0,0,.50),.5,.055); DU=dusty_(34,((-1.2,1.2),(-1.4,1.4),(.6,2.0)),3,.006,'#cfdcff',1.2); PF=[dustcloud(5,(s*.30,y,.17),.42,i,'#b8b0a0',.32) for i,(s,y) in enumerate(((-1,-.6),(1,-.2),(-1,.5)))]; TH=(1.02,1.50); c=Cam(38)
    def u(t,k):
        DU(t); q=min([t-h for h in TH if t>=h] or [9]); e=.012*math.exp(-q*12)*math.sin(q*75)*(q<1); J.location=(0,0,.16+max(0,.014*math.exp(-q*14)*math.sin(q*40))*(q<1)); J.rotation_euler=(0,.006*math.exp(-q*9)*math.sin(q*60)*(q<1),0); [p(t-TH[i%2]) for i,p in enumerate(PF)]; g=glide(k); c.look((-1.05+1.15*g,-2.55+.75*g,1.22-.28*g+e),(.02,.10+.15*g,.42),-.07+.07*g)
    return u
def leanin(p,t,z=0,yaw=0,k=.4,**a): p.live(t,a.pop('look',(0,-.35)),a.pop('lid',.0),yaw=yaw,lean=.34,pitch=.05,k=k,dz=-.10,**a)
@shot
def s_open_():   # взгляд изнутри: «стена» с дырой = потолок
    sky('#0b0a10',.4); W=mat(tex='brickt',rough=.95,bump=.3,tint='#8a7a70'); [box(sz,l,W,.02,uv=.7) for sz,l in(((3,.3,3),(-2.02,0,1.5)),((3,.3,3),(2.02,0,1.5)),((1.2,.3,1.6),(0,0,.12)),((1.2,.3,1.6),(0,0,2.88)))]; SL=IK(box((1.45,.24,1.75),(0,.02,1.5),mat('#1c352c',tex='jade',rough=.5,tint='#8ab49a'),.02,fit=True),.012); BG=plane(6,6,(0,3.4,1.6),mat(tex='girihd',rough=.8,emit=.16,ecol='#c8803a',scale=1.4)); light('AREA',(-1.2,2.4,3.2),60,'#ffa858',.8,(0,3.4,1.6)); LG=light('AREA',(0,1.9,2.2),0,'#ffd9a0',1.4,(0,-3,1.2)); m=ME(loc=(0,.62,.22),hands=('open','hold')); FL=light('AREA',(.5,-.9,.9),0,'#ffe0b0',.5,(0,.5,1.5)); DU=dustcloud(9,(0,-.35,1.9),.75,4,'#e0c89a',.40); CR=[IK(box((r_,r_,r_),(0,0,-9),W,.01),.005) for r_ in(.05,.035,.06,.03,.045,.028)]; c=Cam(34)
    [IK(sph(.105,(x,-.62,z),mat('#0a0708',rough=1),None,(1,1,s_),14),.004) for x,z,s_ in()]
    def u(t,k):
        a=ss(t,.12,.86)**1.2; SL.location=(1.48*a,.02,1.5+.01*math.sin(t*50)*(t<.86)); SL.rotation_euler=(0,.05*a,0); LG.data.energy=260*a; FL.data.energy=34*ss(t,.45,.95); z=ss(t,.55,1.12); m.root.location=(-.10*(1-z)-.02,.95-.33*z,.10+.14*z); m.L=V((-.27,-.50,1.10)); m.R=V((.27,-.50,1.12)); m.eh=[V((-.5,.4,-.9)),V((.5,.4,-.9))]; w=ss(t,1.05,1.3); m.live(t,(0,-.25),.0,brow=.5+1.0*w,lean=.30,pitch=.10,dz=-.05,k=.4,blink=False); m.face(smile=.2-1.2*w,open=.55*w,w=.85); DU((t-.12)*.8)
        for i,o in enumerate(CR): q=t-.18-.07*i; o.location=(-.35+.14*i,-.25-.10*(i%2),2.25-4.9*q*q-.1) if 0<q<.8 else (0,0,-9); o.rotation_euler=(q*7,q*5,i)
        e=.010*math.sin(t*61)*(1-ss(t,.7,.95)); g=glide(k); c.look((.05-.05*g+e,-2.55+.35*g,1.30+.05*g),(-.02,.4,1.52),.05-.05*g)
    return u
# ================================================================ САМАРКАНД
def day(k=1,sun=(8,3,-4)): sky_grad('#f6c07a','#5f86c4',.95,.0,.55); light('SUN',(0,0,20),3.4*k,'#ffd29a',.03,sun); light('SUN',(0,0,20),.5,'#9fb8ff',.4,(-4,5,-4))
@shot
def s_samar():
    day(1,(7,4,-3.6)); floor(300,300,mat(tex='dusty',rough=1),(0,60,0),.22); ginst(gur(),(0,34,0)); T_=[treeT(i,4.6+.5*i,2.0) for i in range(3)]; r=random.Random(3); [ginst(T_[(i+(s>0))%3],(s*(5.2+r.uniform(0,1.4)),4+i*6.0,0),(0,0,r.random()*6),r.uniform(.85,1.1)) for i in range(4) for s in(-1,1)]; C=[shrine(k,e=.001) for k in(0,2,3)]; [ginst(C[i%3],(s*(17+i*2),26+i*13,0),(0,0,-s*.35)) for i,s in enumerate((-1,1,-1,1))]; H=empty(); IK(box((6,5,3.2),(0,0,1.6),mat(tex='brickt',rough=1,tint='#e0c8a0'),.05,parent=H,uv=.3),.04); box((1,.1,2),(0,-2.5,1),mat(tex='dcarv',rough=.8),0,parent=H,fit=True); H=group(H); [ginst(H,(s*(12.5+r.uniform(0,3)),5+i*8,0),(0,0,s*pi/2),r.uniform(.9,1.2)) for i in range(4) for s in(-1,1)]
    G=[gull(s) for s in(.9,.8,.7,.75,.65)]; P=[ELD2(line=.004),WRK(0,line=.004)]; [setattr(p.root,'location',l) for p,l in zip(P,((-2.0,9,0),(2.3,13,0)))]; DN=Horse((1.75,5.2,0),0,'#8a7a68','#3a3028',.62); bx=[IK(box((.34,.62,.50),(s*.42,0,-.02),mat(tex='kurp',rough=1),.08,parent=DN.body),.008) for s in(-1,1)]; c=Cam(30)
    def u(t,k):
        for i,(g,f) in enumerate(G): f(t,2.6+.2*i,i*1.7); x=(-3.4+1.9*t,2.6-1.6*t,-1.2+1.7*t,3.6-1.9*t,.4+1.2*t)[i]; g.location=(x,(8,11,14,9,17)[i]+1.5*t,(5.2,6.4,7.6,7.0,9.0)[i]+.4*t+.2*math.sin(t*2+i)); g.rotation_euler=(.1,(.25,-.25,.2,-.2,.2)[i],(1.75,-1.8,1.7,-1.7,1.5)[i])
        P[0].root.location=(-2.0,9-1.0*t,0); b=P[0].walk(t*1.4,.20); P[0].live(t,(0,0),.2,dz=b); tuck(P[0]); P[1].root.location=(1.75,6.9-1.1*t,0); b=P[1].walk(t*1.6+.3,.20); P[1].live(t,(0,0),.2,dz=b); DN.root.location=(1.75,5.4-1.1*t,0); DN.walk(t*1.5,.20,t)
        q=ss(k)*.4+.6*glide(k); c.look((-3.6+2.7*q,-7.5+3.4*q,1.5+2.6*q),(.0,30,6.8+1.0*q),.03-.03*q)
    return u
@shot
def s_oper():
    day(1,(6,5,-4)); floor(80,80,mat(tex='dusty',rough=1),(0,10,0),.3); ginst(gur(),(1.5,30,0),(0,0,.0)); T_=treeT(1,4.6,2.0); ginst(T_,(-5.5,9,0)); ginst(T_,(7,14,0),(0,0,2)); g,cr,R,d=cine(None,(.0,-.62,1.46),1.05,1.36); m=ME(loc=(.02,.18,0),hands=('hold','hold')); light('AREA',(-1.8,-2.6,2.6),70,'#ffe0b8',.8,(0,0,1.5)); c=Cam(36); f0=PF_=None
    def u(t,k):
        a=t*2*pi*1.9; cr.rotation_euler=(-a,0,0); [setattr(x,'rotation_euler',(-t*3.2,0,0)) for x in R]; kn=V((.075*1.05,0,.085*1.05)); w=V(g.location)+V((.112*1.05,.06*1.05,-.02*1.05))+Matrix.Rotation(-a,3,'X')@kn; o=back(t,.95,1.30,1.3) if t>.95 else 0
        m.live(t,(mix(0,-.25,o),mix(-.05,-.1,o)),.05,yaw=.10-.22*o,roll=-.16*o,side=-.20*o,lean=.10-.04*o,brow=.3+.7*o,k=.4,blink=t>1.5); m.face(smile=.4+.6*o,open=.22*o,w=1.15); wh(m,1,w+V((.03,.03,.0))); wh(m,0,V(g.location)+V((-.17,.10,-.06))); m.solve(); m.stand(rx=.05,lx=-.05); g.rotation_euler=(0,0,-.55*(1-ss(t,.10,1.15)))
        q=glide(k); c.look((-.95+1.0*q,-3.25+.55*q,1.20+.12*q),(.0,-.2,1.42+.04*q),-.05+.05*q)
    return u
@shot
def s_sci():
    sky('#ffe2b0',1.0); floor(12,30,mat(tex='marb',rough=.25,spec=.5),(0,0,0),.42); archwall(0,9,6,1.45,3.7,.7,'girihd'); T_=treeT(2,4.2,1.9); ginst(T_,(-2.3,13,0)); ginst(T_,(2.6,16,0),(0,0,2)); floor(40,40,mat(tex='dusty',rough=1),(0,12,-.01),.3); ginst(shrine(0,e=.001),(0,30,0),(0,0,0),1.2); P=[SCI(0,hands=('hold','hold')),SCI(1,hands=('relax','hold')),SCI(2,hands=('hold','relax')),WRK(0)]; X=(0,-.85,.85,.30); Y=(1.4,2.2,2.5,3.6); ln,LP,LL=olamp(None,(0,0,0),70,1.0); cs=empty(); IK(box((.16,.46,.32),(0,0,-.20),mat('#5a3420',tex='wood_dark',rough=.6),.02,parent=cs),.006); IK(tube([(0,-.07,-.03),(0,-.05,.02),(0,.05,.02),(0,.07,-.03)],.010,mat('#1a1210'),cs),.003); light('SPOT',(0,9,5.5),2600,'#ffd9a0',.3,(0,0,.6),50,.5); light('AREA',(-1.6,-4.2,2.4),110,'#8fa8ff',1.2,(0,-.5,1.4)); KL=light('AREA',(1.4,-4,2.0),50,'#ffc890',.8,(0,0,1.4)); BM=beam(None,8,1.5,(0,1.2,3.0),(.36,0,0),.6,.09); DU=dusty_(30,((-1.5,1.5),(-3,1),(.4,3)),5,.007); c=Cam(30)
    def u(t,k):
        DU(t); v=1.15*t
        for i,p in enumerate(P):
            y=Y[i]-v; p.root.location=(X[i],y,0); b=p.walk(t*1.55+.27*i,.21,arms=i==3); s=math.sin((t*1.55+.27*i)*2*pi); (setattr(p,'L',V((-.27,-.05+.10*s,.74))),setattr(p,'R',V((.27,-.05-.10*s,.74)))) if i<3 else None
            if i==0: carry(p,ln,LL,b,.08*s,70,t,1.02)
            p.live(t,(.35*math.sin(t*1.3+i*2),.25),.05,dz=b,k=.6,yaw=.25*math.sin(t*1.1+i*2.1),pitch=-.08); p.face(smile=(-.2,-.6,.1,-.3)[i])
            if i==1: p.solve(); h=V(p.L); cs.location=V(p.root.location)+h+V((-.01,-.02,-.02)); cs.rotation_euler=(.12*s,0,0)
        q=glide(k); c.look((-.75+.85*q,-3.35-.25*q,.55+.45*q),(.02,.6-.9*q,1.62),.06-.06*q)
    return u
# ================================================================ КТО ОН
@shot
def s_field():
    sky_grad('#e0572a','#2a1430',.85,-.02,.42); light('SUN',(0,0,20),2.4,'#ff8a4a',.04,(-6,-7,-2.4)); light('SUN',(0,0,20),.7,'#7f7fd0',.3,(5,8,-5)); floor(300,300,mat(tex='dryq',rough=1,tint='#c89070'),(0,60,0),.12); g=empty(); M=mat(tex='heads',rough=.9,bump=.5); IK(loft([(0,1.75,1.75),(5.2,1.12,1.12),(5.5,1.22,1.22),(6.0,1.18,1.18),(6.02,1.0,1.0)],M,g,seg=28,uvr=(1.25,1)),.05); [IK(sph(.30,(.62*math.cos(a)*q,.62*math.sin(a)*q,6.10),mat('#c0ac80',rough=.9),g,(1,1,.9),12),.03) for a,q in((0,1),(1.3,1),(2.6,1),(3.9,1),(5.2,1),(0,0))]; G=group(g); N=[]
    for j in range(7):
        for i in range(4): N.append(((i-1.5)*6.6+(1.8 if j%2 else -1.2),4+j*7.5))
    [ginst(G,(x,y,-.05),(0,0,x+y),1+.10*math.sin(x*3+y)) for x,y in N]; SU=disc(9.5,(-13,150,15),emat('#ffb060',1.9)); H=Horse((2.3,-2.2,0),-.45,'#1c1416','#0a0708',1.05,.010); p=TIM('king',line=.007); p.root.parent=H.body; p.root.location=(0,-.02,-.36); C=[gull(s,'#0c0a0e') for s in(1.0,.9,.8,1.1)]; SM=[Puff(lambda i=i:(-24+16*i,60+10*(i%2),3),5,i*1.1,15,(5,0,22),.40) for i in range(4)]; smoke(SM,.05); K=light('AREA',(-.5,-5.5,2.6),130,'#ffa070',1.0,(2.3,-2.2,2.0)); c=Cam(28)
    def u(t,k):
        [q.u(t+3) for q in SM]; H.walk(0,.0,t); H.nk.rotation_euler=(.05*math.sin(t*1.7),0,.10*math.sin(t*1.1)); p.sitz=0
        for (A_,B_,ft),s in zip(p.legs,(-1,1)): a=V((s*.12,0,.66)); kn=V((s*.34,-.22,.52)); f=V((s*.36,-.10,.20)); aim(A_,a,kn); aim(B_,kn,f); ft.location=(f.x,f.y-.02,f.z-.08); ft.rotation_euler=(0,0,0)
        p.L=V((-.18,-.36,.86)); p.R=V((.14,-.38,.84)); p.live(t,(-.3,.1),.32,yaw=-.35,k=.3,dz=0); p.face(smile=-.8)
        for i,(g_,f) in enumerate(C): f(t,1.8+.2*i,i*1.7); a=t*.45+i*1.6; g_.location=(-2+7*math.cos(a),14+6*math.sin(a),7.4+i*.9); g_.rotation_euler=(.1,.3,a+pi)
        q=ss(k)*.45+.55*glide(k); c.look((3.6-2.1*q,-8.6+1.0*q,1.05+3.5*q),(.7-.9*q,10+8*q,2.9-.3*q),-.05+.05*q)
    return u
@shot
def s_limp():
    sky('#0c0a10',.3); floor(14,14,mat(tex='girih',rough=.16,spec=.6),(0,0,0),.55); [IK(cyl(.22,5,(s*1.9,2.8+i*2.2,2.5),mat(tex='marb',rough=.4),seg=18),.012) for s in(-1,1) for i in range(3)]; box((14,.2,6),(0,8.5,3),mat(tex='girihd',rough=.8),0,uv=.4); p=TIM('king'); cn=cane(None,1.0); p.root.scale=(1,1,1); B=[brazier((s*1.25,1.6,0),70,1.0) for s in(-1,1)]; light('AREA',(-1.4,-2.0,1.4),46,'#ffc890',.5,(0,0,.4)); light('AREA',(1.6,2.8,2.2),120,'#7f9dff',.8,(0,0,.6)); DU=dustcloud(4,(-.12,-.05,.02),.22,2,'#c8b8a0',.35); c=Cam(36)
    def u(t,k):
        [b(t) for b in B]; cy=t/1.02+.02; d=limp(p,cy,.56); y=.62-d; p.root.location=(0,y,0); p.L=V((-.28,-.10,.80)); p.R=V((.34,-.26,.92)); p.live(t,(0,0),.2,k=.2,dz=p._bob,side=p._sd); tuck(p); f=cy%1; cn.location=(.36,y-.30,1.0+p._bob+.06*math.sin(ss(f,.0,.36)*pi)); cn.rotation_euler=(-.05,.02,0); DU(t-.62)
        e=.010*math.exp(-max(0,t-.38)*14)*math.sin((t-.38)*80)*(t>.38); q=glide(k); c.look((-.62+.30*q,-1.62+.08*q+e,.30+.04*q+e),(-.03,y-.05,.17),.05-.05*q)
    return u
@shot
def s_hand3():
    sky('#0a080c',.3); box((8,.2,5),(0,1.9,.2),mat(tex='girihd',rough=.8,tint='#b8a0a8'),0,uv=.45); h,fold=bighand3('c_tims','#e2bd62',(.10,.18),1.25); h.scale=(1.15,)*3; light('AREA',(-1.0,-1.1,.9),34,'#ffd2a0',.35,(0,0,.1)); light('AREA',(1.0,.6,.5),50,'#ff7a38',.35,(0,0,.1)); light('AREA',(-.7,1.0,.8),26,'#7f9dff',.5,(0,0,.1)); light('AREA',(0,.6,-.6),60,'#ff8a40',.8,(0,1.9,.3)); F=Fire([(-.62,1.3,-1.05,.8,1.1),(.66,1.3,-1.05,.8,1.0)],8); RD=light('POINT',(.20,-.35,.32),0,'#ff2a14',.05); MR=tube([(.098+.112*math.cos(a)*(1+.05*math.sin(a*3)),-.075,.200+.085*math.sin(a+.12)) for a in np_(1.9,1.9+2*pi*1.08,40)],.0085,emat('#ff1e14',2.4),smooth=True); MR.data.bevel_factor_end=0; T_=A('hand3',25.72); c=Cam(42)
    def u(t,k):
        F.u(t); a=back(t,.02,.55,1.1); f=ss(t,.62,.95)*(1-ss(t,1.05,1.40)); fold(.10+1.15*f+.05*math.sin(t*3),.18+1.05*f+.06*math.sin(t*3+1)); h.location=(-.02,.0,mix(-.62,-.02,a)); h.rotation_euler=(.05*math.sin(t*1.7),pi+mix(-.35,.0,a)+.05*math.sin(t*2.1),.10*math.sin(t*1.5)); q=ss(t,T_,T_+.36); MR.data.bevel_factor_end=q; MR.hide_render=q<.01; RD.data.energy=7*ss(t,T_,T_+.1); e=shk(t,T_+.02,.010,9); g_=glide(k); c.look((-.26+.26*g_+e,-1.62+.22*g_,.02+.10*g_+e),(.01,0,.13),-.05+.05*g_)
    return u
@shot
def s_rulebig():
    sky('#060a0c',.3); IK(box((1.5,2.3,.30),(0,.1,-.15),mat('#1c352c',rough=.25,spec=.8),.02),.01); TX=obj('jt',mesh([(-.74,-1.0,.001),(.74,-1.0,.001),(.74,1.2,.001),(-.74,1.2,.001)],[(0,1,2,3)],[[(0,.30),(1,.30),(1,.66),(0,.66)]]),mat(tex='jade',rough=.18,spec=.9,bump=.3)); floor(8,8,mat(tex='marb',rough=.5),(0,0,-.30),.5); GL=mat('#30ffb0',tex='jade',rough=.3); me=forearm('c_ops','skin_m1',1,'open',1.25,spin=-1); IK(cyl(.066,1.6,(0,0,1.28),mat(tex='c_ops',rough=.95),me),.004); light('AREA',(-.9,-.8,1.3),22,'#ffd6a0',.35,(0,0,.0)); light('AREA',(1.0,.9,1.1),20,'#7fb8ff',.5,(0,0,0)); RD=light('AREA',(0,.15,.9),0,'#ff1c10',.8,(0,.1,0)); GR=light('POINT',(0,.1,.25),0,'#60ffb0',.2); th=A('rulebig',29.87); DU=dustcloud(9,(0,.05,.03),.62,6,'#b0a890',.42); D2_=dustcloud(6,(-.1,0,.03),.45,8,'#b0a890',.30); R_=random.Random(5); ST=[(IK(box((q,q*.8,q*.7),(0,0,-9),mat('#8a8474',rough=1),.004),.002),R_.uniform(-.55,.55),R_.uniform(-.4,.7),R_.uniform(.6,1.4)) for q in [R_.uniform(.012,.030) for _ in range(16)]]; BH,fold=bighand3('c_u3s','#5d5a48',(.10,.25),1.15); fold(.10,.30); c=Cam(42)
    def u(t,k):
        w=ss(t,.25,1.35); wy=math.sin(t*7.5)*.07*(1-ss(t,1.3,1.6)); j=ss(t,th-.02,th+.16); r=ss(t,.05,.40); me.location=(.42-.52*w*(1)+.30*j,-.62+.58*r+wy-.55*j,.075+.25*j+.12*(1-r)); me.rotation_euler=(pi/2-.10-.4*j,0,.30-.35*w); D2_(t-.35); q=t-th; DU(q)
        for i,(o,x,y,v) in enumerate(ST): o.location=(x,y,.012+max(0,1.5*v*q-4.9*q*q)*(q>0)); o.rotation_euler=(q*9*v*(q>0 and 1.5*v*q-4.9*q*q>0),i,0)
        a=cl((t-(th-.14))/.14)**1.6; b=.018*math.exp(-max(0,q)*12)*math.sin(max(0,q)*50)*(q>0); BH.location=(mix(-.55,-.05,a),mix(.95,.34,a),mix(.85,.075,a)+b); BH.rotation_euler=(mix(-1.05,-1.50,a),0,mix(.4,.10,a)); hide(BH,t<th-.16); RD.data.energy=26*ss(t,th,th+.12); GR.data.energy=1.2*w*(1-ss(t,th-.1,th))
        e=shk(t,th,.024,8); g_=glide(k); c.look((-.14+.16*g_+e,-1.30+.26*g_,1.02-.12*g_+e),(0,.08,.02),-.06+.07*g_)
    return u
#@@2
def carry(p,ln,L,b=0,sw=0,pw=60,t=0,h=.98):   # фонарь в правой (от зрителя) руке
    p.R=V((.32,-.32,h)); p.eh[1]=V((.8,.3,-.5)); p.solve(); w=Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@(Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)@V((.33,-.36,h-.28))*p.root.scale.x)+V(p.root.location); ln.location=w; ln.rotation_euler=(sw,sw*.5,0); L.data.energy=pw*(1+.10*nz(t*8))
def bw(p,v):   # точка в осях тела -> мир
    return Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@(Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None)@V(v)*p.root.scale.x)+V(p.root.location)
def eyeglow(p):   # белки светятся в темноте
    M_=mat('#ffffff',rough=.3,emit=.001,ecol='#cfdcff',name='eg%d'%id(p))
    for e,pu,lid,lo,br in p.eyes: [o for o in e.children if o.type=='MESH' and o not in(lid,lo)][0].data.materials[0]=M_
    def f(k): M_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=k
    return f
# ================================================================ ЧАЙХАНА
SEAT={'e1':(-.80,-.02,.70),'e2':(0,.60,0),'ti':(.80,-.02,-.70)}
def chaiset(who=('e1','e2','ti'),line=None,lights=True,bk=True):
    day(.95,(7,-5,-4)) if lights else sky('#cfcfcf',.8); floor(40,40,mat(tex='dusty',rough=1),(0,6,0),.35); topchan(); lowtable((0,-.12,.46),.80,.56,.26); T_=treeT(4,4.4,2.3); ginst(T_,(-1.7,2.7,0)); ginst(T_,(3.6,4.4,0),(0,0,2)); archwall(0,16,4.6,1.0,2.6,.5,'brickt',.35,loc=(-.2,6.2,0)); box((4,.1,4),(-.2,7.2,2),mat('#1a1420'),0); [ginst(shrine(k,e=.001),(x,17,0),(0,0,0),1.3) for k,x in((0,-7),(2,6))]; samovar((1.72,.35,0),1.15); D={}
    kw={} if line is None else dict(line=line)
    if 'e1' in who: D['e1']=ELD1(hands=('hold','hold'),**kw)
    if 'e2' in who: D['e2']=ELD2(hands=('hold','hold'),**kw)
    if 'ti' in who: D['ti']=TIM('old',hands=('hold','relax'),**kw)
    for n,p in D.items(): x,y,w=SEAT[n]; p.root.location=(x,y,.545); p.root.rotation_euler=(0,0,w); crossleg(p)
    TP=teapot(None,(.02,.02,.735),1.25,2); lepyosh(None,(-.24,-.16,.742),.95); LT=light('AREA',(-1.6,-2.6,2.4),70,'#ffe6c0',.9,(0,.2,1.3)); light('AREA',(2.4,-1.4,1.7),26,'#ffb878',.7,(0,.2,1.2)); return D,TP
def cupin(p,i,c,q,t=0,tilt=.0):   # пиала в руке: q 0 — у груди, 1 — у губ
    s=1 if i else -1; v=mixv((s*.13,-.36,1.02),(s*.045,-.30,1.24),q); h=v+V((s*.055,.045,.0)); (setattr(p,'R',h) if i else setattr(p,'L',h)); p.eh[i]=V((s*.9,.2,-.5)); c.location=bw(p,v+V((0,-.035,-.045))); c.rotation_euler=(-tilt-.75*q,0,p.root.rotation_euler.z)
@shot
def s_chai():
    D,TP=chaiset(); C=[piala(i,None,(0,0,0),1.45) for i in range(3)]; ST=[Steam(lambda i=i:tuple(V(C[i].location)+V((0,0,.08))),2,.07,.16) for i in range(3)]; CG=cage((-1.02,-1.25,1.62),1.0); LV=cage((1.5,-.7,2.0),.8); c=Cam(33)
    def u(t,k):
        for n,p,i in(('e1',D['e1'],0),('e2',D['e2'],1),('ti',D['ti'],2)):
            q=(ss(t,.35,.8)*(1-ss(t,1.35,1.8)) if n=='e2' else 0); lk={'e1':(.25*math.sin(t*1.2),.28),'e2':(-.2+.3*math.sin(t*1.6),.1),'ti':(.5,.05)}[n]; p.live(t,lk,.16 if n!='ti' else .30,dz=p.sitz,k=.6,yaw={'e1':.2,'e2':.12*math.sin(t*1.3),'ti':.25}[n],pitch=.05-.16*q); p.face(smile={'e1':.2,'e2':.6,'ti':-.7}[n]); cupin(p,0 if n!='e1' else 1,C[i],q)
            if n=='e1': p.L=V((-.18,-.40,.90))
            elif n=='e2': p.R=V((.24,-.36,.86))
            else: p.R=V((.20,-.42,.86))
        [s.u(t+2) for s in ST]; CG.rotation_euler=(.05*math.sin(t*2.1),.06*math.sin(t*1.7),.3*math.sin(t*.9)); q=ss(k)*.45+.55*glide(k); c.look((-1.75+1.35*q,-4.0+.75*q,1.25+.55*q),(.02,.15,1.16-.04*q),-.05+.05*q)
    return u
@shot
def s_book():
    D,TP=chaiset(('e1','ti')); e=D['e1']; e.root.location=(-.42,.30,.545); e.root.rotation_euler=(0,0,.30); p2=D['ti']; b,op,lf=book(None,(-.17,-.20,.78),1.55); b.rotation_euler=(.42,0,.16); DU=dustcloud(9,(-.17,-.22,.90),.34,5,'#e8d0a0',.42); DF=dusty_(26,((-.7,.5),(-.7,.0),(.8,1.5)),7,.0045,'#ffe8b8',1.6); LG=light('AREA',(-.17,-.10,.98),0,'#ffd890',.3,(-.3,.2,1.4)); IK(box((.60,.36,.05),(-.17,-.14,.735),mat('#7a2a34',tex='turb',rough=.9,tint='#8a2a3a'),.02),.006); c=Cam(34)
    def u(t,k):
        o=ss(t,.22,.82); f=ss(t,1.15,1.65); op(o); lf(1-f); DU(t-.62); DF(t); LG.data.energy=5*o; e.live(t,(.12,.50),.18,dz=e.sitz,lean=.22,pitch=.10,yaw=.0,brow=.5*o,k=.5); e.face(smile=-.2,open=.10*max(0,math.sin(t*13))*(t<.9)); W_=V(b.location); a=(1-o)*pi*.98; e.L=V((0,0,0)); wh(e,0,W_+V((-.20*math.cos(a)*1.45,-.10+.05,.05+.33*math.sin(a)))); a2=(1-f)*0; wh(e,1,W_+V((mix(.42,-.05,math.sin(f*pi)*.0+f*(1-f)*2),-.06,.06+.34*math.sin(f*pi)))); e.eh=[V((-1,.3,-.4)),V((1,.3,-.4))]; e.solve(); p2.live(t,(.55,.10),.32,dz=p2.sitz,k=.3); p2.face(smile=-.8); p2.L=V((-.16,-.42,.86)); p2.R=V((.16,-.42,.86)); p2.solve()
        q=glide(k); c.look((.45-.35*q,-1.95+.35*q,1.62+.12*q),(-.17,-.02,1.03-.05*q),.05-.05*q)
    return u
@shot
def s_warn():
    D,TP=chaiset(('e1','e2')); e=D['e1']; e.root.location=(-.10,-.25,.545); e.root.rotation_euler=(0,0,0); e.arm; D['e2'].root.location=(.55,.62,.545); fg=forearm('c_u1s','skin_m3',-1,'point',1.12); RK=light('AREA',(-.8,-1.2,.8),16,'#ff8a40',.4,(-.1,-.3,1.5)); c=Cam(40)
    def u(t,k):
        z=ss(t,.0,.45); w=ss(t,.10,.42); e.live(t,(0,.0),-.10,dz=e.sitz,lean=.30*z,pitch=-.10*z,brow=.9,k=.5,blink=False); a=abs(math.sin(t*12.5))*(t<1.1); e.face(smile=-.4,open=.10+.42*a,w=.85); e.L=V((-.20,-.38,.86)); e.R=V((.20,-.40,.86)); fg.location=(-.27,-.86,1.09-.45*(1-w)+.012*math.sin(t*11)); fg.rotation_euler=(pi-.12,.10,-.25+.12*math.sin(t*5)); D['e2'].live(t,(-.4,0),.1,dz=D['e2'].sitz); q=glide(k); c.look((.10-.12*q,-2.02+.30*q,1.36),(-.06,-.45,1.47),.04-.08*q)
    return u
@shot
def s_nod():
    D,TP=chaiset(('e2','ti')); TP.location=(-.44,-.30,.735); e=D['e2']; e.root.location=(-.10,.10,.545); D['ti'].root.location=(.92,.42,.545); D['ti'].root.rotation_euler=(0,0,-.5); cu=piala(1,None,(0,0,0),1.45); S_=Steam(lambda:tuple(V(cu.location)+V((0,0,.09))),2,.08,.18); c=Cam(38)
    def u(t,k):
        n=math.exp(-((t-.36)/.13)**2)+.8*math.exp(-((t-.82)/.13)**2); e.live(t,(0,.1),.18+.62*cl(n),dz=e.sitz,lean=.06+.05*n,pitch=.36*n-.03,k=.5,blink=False,brow=.4); e.face(smile=-.35); cupin(e,1,cu,0,t); e.L=V((-.20,-.38,.86)); S_.u(t+2); p=D['ti']; p.live(t,(.35,.0),.32,dz=p.sitz,k=.3); p.face(smile=-.9); p.L=V((-.16,-.42,.86)); p.R=V((.16,-.42,.86)); q=glide(k); c.look((.38-.30*q,-1.85+.18*q,1.30+.05*q),(.02,.0,1.36),-.04+.04*q)
    return u
@shot
def s_third():
    D,TP=chaiset(('ti',)); TP.location=(.33,-.26,.735); p=D['ti']; p.root.location=(0,.10,.545); p.root.rotation_euler=(0,0,.0); cu=piala(2,None,(0,0,0),1.5); S_=Steam(lambda:tuple(V(cu.location)+V((0,0,.09))),3,.09,.20); LT=light('AREA',(-.7,-1.5,1.0),14,'#ffb060',.4,(0,-.1,1.4)); c=Cam(37); cn=cane(None,.9); cn.location=(.34,-.12,1.32); cn.rotation_euler=(.08,.05,0)
    def u(t,k):
        q=ss(t,.10,1.15); z=ss(t,.95,1.25); p.live(t,(0,.06*(1-z)),mix(.55,.14,z),dz=p.sitz,lean=.04,pitch=mix(.20,-.02,ss(t,.75,1.2)),k=.25,blink=False,anger=.0); p.face(smile=-.9); cupin(p,0,cu,.0,t); p.R=V((.29,-.24,1.03)); S_.u(t+2); g=glide(k); c.look((-.34+.30*g,-1.62+.10*g,1.08+.36*q),(mix(-.09,0,q),-.12,mix(1.02,1.46,q)),-.05+.05*g)
    return u
@shot
def s_laugh():
    day(.95,(7,-5,-4)); floor(40,40,mat(tex='dusty',rough=1),(0,6,0),.35); T_=treeT(4,4.4,2.3); ginst(T_,(-2.6,3.6,0)); ginst(gur(.001),(3.0,24,0)); ginst(T_,(3.4,6,0),(0,0,1)); g,cr,R,d=cine(None,(-.36,-.30,1.40),1.0,1.36); m=ME(loc=(.12,.10,0),hands=('open','hold')); light('AREA',(-1.4,-2.4,2.2),60,'#ffe0b8',.8,(0,0,1.5)); g.rotation_euler=(0,0,-.5); c=Cam(38)
    def u(t,k):
        a=math.sin(t*2*pi*4.6); e=ss(t,.02,.22); m.live(t,(.0,-.05),.24*e,dz=.022*a*e,lean=-.0,pitch=-.20*e+.04*a,roll=.10*math.sin(t*5)*e,k=.4,blink=False,brow=.8); m.face(smile=1.3,open=(1.7+.4*a)*e,w=2.5); m.L=V((-.10,-.27,1.02+.02*a)); m.eh=[V((-1,.2,-.4)),V((1,.1,-.4))]; wh(m,1,V((.30,-.22,1.50))) if 0 else setattr(m,'R',V((.12,-.30,.98+.02*a))); m.solve(); m.stand(rx=.05,lx=-.05); q=glide(k); c.look((.25-.2*q,-2.05+.12*q,1.36),(.03,0,1.42),.05-.06*q)
    return u
def filmset(third=True):
    D,TP=chaiset(('e1','e2','ti') if third else ('e1','e2')); C=[piala(i,None,(0,0,0),1.45) for i in range(3)]; ST=Steam(lambda:tuple(V(C[2].location)+V((0,0,.08))),2,.07,.18); c=Cam(31); return D,C,ST,c
def filmpose(D,C,t,tl,q3=0):
    for n,i,h in(('e1',0,1),('e2',1,0),('ti',2,0)):
        if n not in D: continue
        p=D[n]; p.live(tl,{'e1':(-.30,0),'e2':(0,.02),'ti':(.30,.0)}[n],.10 if n!='ti' else .2,dz=p.sitz,k=.5,yaw={'e1':-.42,'e2':0,'ti':.42}[n]); p.face(smile={'e1':.2,'e2':.7,'ti':-.8}[n]); cupin(p,h,C[i],q3 if n=='ti' else 0)
        if h: p.L=V((-.18,-.40,.88))
        else: p.R=V((.20,-.40,.88))
@shot
def s_film3():
    D,C,ST,c=filmset()
    def u(t,k): filmpose(D,C,t,t+1,.75*ss(t,.95,1.35)); ST.u(t+2); g=glide(k); c.look((.02+.02*math.sin(t*3.1),-3.55+.22*g,1.62+.012*math.sin(t*4.3)),(.01,.15,1.20),.006*math.sin(t*2.7))
    return u
# ================================================================ ВСКРЫТИЕ
def crypt(night=False,box_=True,W_=5.6,front=False):   # подземный склеп: кирпич, свод, плита
    B=mat(tex='brickt',rough=.95,bump=.3,tint='#b89a80'); floor(12,14,mat(tex='marb',rough=.5,tint='#a89c8c'),(0,0,0),.5); box((W_+2,.3,5),(0,3.2,2.5),B,0,uv=.45); [box((.3,9,5),(s*W_/2,0,2.5),B,0,uv=.45) for s in(-1,1)]; [IK(tube([(-W_/2,y,1.9),(-W_/2*.72,y,2.9),(0,y,3.5),(W_/2*.72,y,2.9),(W_/2,y,1.9)],.13,mat(tex='marb',rough=.7,tint='#8a7a68'),smooth=True),.012) for y in(3.0,1.0,-1.0)]; [IK(cyl(.17,1.95,(s*(W_/2-.10),y,.97),mat(tex='marb',rough=.6,tint='#a89a88'),seg=14),.010) for s in(-1,1) for y in(3.0,1.0,-1.0)]; box((W_+2,9,.2),(0,0,3.75),B,0,uv=.45)
    if front: box((W_+2,.3,5),(0,-4.4,2.5),B,0,uv=.45)
def sarc(h=.52,w=.86,L=2.3):   # каменный ящик-гробница, пустой внутри
    M=mat(tex='marb',rough=.5,tint='#c8bca8'); g=empty(); [IK(box((.12,L,h),(s*w/2,0,h/2),M,.012,parent=g,uv=.6),.009) for s in(-1,1)]; [IK(box((w+.12,.12,h),(0,s*L/2,h/2),M,.012,parent=g,uv=.6),.009) for s in(-1,1)]; return g
def tripod(h=3.0,r=1.15): W=mat(tex='wood_dark',rough=.8); [IK(tube([(r*math.sin(a),r*math.cos(a)*1.05,0),(0,0,h)],.045,W),.008) for a in(.52,2.62,4.71)]; IK(tube([(-.03,0,h-.06),(.03,0,h-.06)],.07,mat(tex='rope',rough=1) if os.path.exists('tex/rope.png') else W),.006); IK(cyl(.09,.06,(0,0,h-.20),METAL('#5a5c62',.4),None,(0,pi/2,0),bev=.01),.006)
import os
@shot
def s_lift():
    sky('#1a1420',.35); crypt(); sarc(); J=jadeslab(None,(0,0,.52),2.16,.74,.17); tripod(3.0,1.35); K=METAL('#6a6c72',.4); CH=IK(tube([(0,0,2.8),(0,0,1.0)],.016,K),.004); RP=[IK(tube([(0,0,1),(0,0,1)],.014,mat('#8a6a3a',rough=1)),.004) for _ in range(4)]; WD=empty((-1.30,.55,.95)); IK(cyl(.10,.44,(0,0,0),mat(tex='wood_desk',rough=.8),WD,(0,pi/2,0),bev=.01),.007); [IK(tube([(q*.24,0,-.30),(q*.24,0,.30)],.017,K,WD),.004) for q in(-1,1)]; [IK(box((.06,.06,.92),(-1.30+q*.30,.55,.46),mat(tex='wood_dark',rough=.8),.008),.006) for q in(-1,1)]; CB=tube([(-1.30,.45,.98),(0,0,2.8)],.010,mat('#6a5030')); A_=WRK(0,loc=(-1.42,1.00,0),yaw=.25); B_=WRK(1,loc=(1.05,.35,0),yaw=-1.1); S_=SCI(0,loc=(.72,1.55,0),yaw=-.25); BL,BP=bulb((.55,-.2,3.5),1,150,.75,shade='#2a4a3a',r=.05); light('AREA',(-1.8,-2.6,1.8),60,'#7f96ff',1.0,(0,0,.8)); light('AREA',(1.6,-2.4,1.4),40,'#ffb060',.6,(0,0,.8)); DU=dustcloud(12,(0,-.6,.56),.75,3,'#c8b498',.42); D2_=dustcloud(9,(0,.3,.60),.75,9,'#c8b498',.36); SM=[Puff(lambda i=i:(-.32+.21*i,-1.0+.5*(i%3),.50),1.5,i*.37,.75,(0,-.25,.55),.55) for i in range(5)]; smoke(SM,.03); c=Cam(36); HK=IK(sph(.045,(0,0,0),K,seg=10),.004)
    def u(t,k):
        r=ss(t,.18,1.45); rat=.012*abs(math.sin(t*2*pi*3.2)); z=.52+.62*r+rat*(r<.98); sw=.05*math.sin(t*4.2)*r; J.location=(sw*.5,0,z); J.rotation_euler=(.035*math.sin(t*3.1)*r,.05*math.sin(t*3.7+1)*r,.04*r); top=V((sw*.2,0,z+1.0)); HK.location=top; setpts(CH,[(0,0,2.80),tuple(top)]); [setpts(q,[tuple(top),tuple(V((sx*.33+sw*.5,sy*.80,z+.18)))]) for q,(sx,sy) in zip(RP,((-1,-1),(1,-1),(1,1),(-1,1)))]
        a=t*2*pi*.9; WD.rotation_euler=(a,0,0); A_.live(t,(.3,-.2),.05,lean=.22+.10*math.sin(a),dz=-.03+.03*math.sin(a),k=.4,brow=.4); A_.face(smile=-.9,open=.15); [wh(A_,i,V((-1.30+(-.22,.22)[i],.55+.28*math.sin(a+pi*i),.95+.26*math.cos(a+pi*i)))) for i in(0,1)]; A_.solve(); B_.live(t,(-.3,.3-.5*r),.05,lean=.14,k=.5,brow=.6); [wh(B_,i,V((sw*.5+.40,(.42,.02)[i],z+.10))) for i in(0,1)]; B_.solve(); B_.face(smile=-.6); S_.live(t,(-.1,.35-.3*r),-.05,lean=.10,k=.5,brow=.9); S_.L=V((-.12,-.30,1.18)); S_.R=V((.10,-.30,1.16)); S_.face(smile=.1,open=.25)
        DU(t-.22); D2_(t-.55); [p.u(t) for p in SM]; BL.rotation_euler=(.06*math.sin(t*2.6),.05*math.sin(t*2.1),0); q=ss(k)*.4+.6*glide(k); c.look((1.25-1.55*q,-3.55+.35*q,.75+.75*q),(0,0,.98+.10*q),.06-.07*q)
    return u
@shot
def s_dark():
    sky('#1a1420',.20); bg_=bpy.context.scene.world; crypt(); P=[SCI(0,loc=(-.62,.75,0),yaw=.25),ME(loc=(.02,.35,0),hands=('relax','hold')),SCI(1,loc=(.62,.85,0),yaw=-.3),SCI(2,loc=(-1.05,1.5,0),yaw=.3),WRK(0,loc=(1.10,1.6,0),yaw=-.3)]; EG=[eyeglow(p) for p in P]; BL,BP=bulb((.0,-.75,3.5),1,210,1.05,shade='#2a4a3a',r=.06); BM=[o for o in grp_(BL) if o.type=='MESH' and len(o.data.materials) and o.data.materials[0].node_tree.nodes.get('EM')][0]; ME_=BM.data.materials[0].node_tree.nodes['EM'].inputs[1]; F1=light('AREA',(-1.8,-2.6,1.8),50,'#7f96ff',1.0,(0,0.5,1.2)); TF=light('SPOT',(.30,-.35,.75),0,'#ffe0a8',.05,(.02,.35,1.55),46,.5); TB=light('AREA',(-.5,-.6,.6),0,'#ffd9a0',.3,(-.5,.8,1.5)); NB=light('AREA',(0,-3,2.4),0,'#5f7fff',1.5,(0,.5,1.3)); SP=[(sph(.010,(0,0,-9),emat('#ffd070',20),seg=6),a) for a in np_(0,2*pi,9)[:-1]]; T0_=.27; c=Cam(33); W0=bg_.node_tree.nodes['Background'].inputs[1].default_value if 'Background' in bg_.node_tree.nodes else None
    def u(t,k):
        on=1 if t<T0_ else (0 if t>T0_+.34 else (1 if nz(t*34,2)>.05 else .08)); boom=t-T0_-.34; BP.data.energy=210*on; ME_.default_value=14*on+.02; F1.data.energy=50*(.15+.85*on)*(t<T0_+.34); tr=ss(t,1.08,1.16)*(1 if nz(t*40)>-.2 or t>1.24 else .2); TF.data.energy=190*tr; TB.data.energy=10*tr; NB.data.energy=5*(t>=T0_+.34); 
        if W0 is not None: bg_.node_tree.nodes['Background'].inputs[1].default_value=W0*(1 if t<T0_+.34 else .12)
        for o,a in SP: q=boom; o.location=(.7*math.cos(a)*q*1.6,-.75+.7*math.sin(a)*q*1.6,2.35+.5*q*1.6-4*q*q) if 0<q<.45 else (0,0,-9)
        dk=t>T0_+.34
        for i,p in enumerate(P):
            up=(1-ss(t,.55,.75)); lk=(.05,-.45*up) if t<.9 else ((.6 if i%2 else -.6)*math.sin((t-.9)*9+i)*(t<1.12),0); p.live(t,lk,.0,brow=.9,pitch=-.22*up,k=.4,blink=False,yaw=0); w_=1 if not(dk and .74+.05*i<t<.83+.05*i) else 0; [setattr(o,'hide_render',False) for o in()]; EG[i](1.35*(1-tr)*dk*w_ if i!=1 else 1.35*dk*w_*(1-tr)); p.L=V((-.27,-.06,.74)); p.R=V((.27,-.06,.74)); p.face(smile=-.7,open=.35*(t>T0_),w=.75)
            for e in p.eyes: [setattr(q,'hide_render',(dk and tr<.5 and w_==0)) for q in e[1].children]
        m=P[1]; m.R=V((.20,-.42,.92)); m.solve(); BL.rotation_euler=(.10*math.sin(t*3),.12*math.sin(t*2.6),0); q=glide(k); c.look((-.40+.35*q,-3.15+.55*q,1.32+.10*q),(0,.4,1.62-.10*q),-.03+.03*q)
    return u
def grave(L=1):   # открытая гробница со скелетом: вид сверху
    sky('#0a0c18',.22); M=mat(tex='marb',rough=.5,tint='#a89c8c'); floor(8,8,M,(0,0,0),.5); sarc(.52,.92,2.45); box((.86,2.4,.02),(0,0,.012),mat(tex='dusty',rough=1,tint='#5a4a3a'),0,uv=.5); cf=coffin((0,.06,.03),0); return skel((0,-.05,.13),0)
@shot
def s_skel():
    g,sk,jw=grave(); S=light('SPOT',(.55,-1.7,2.1),520,'#ffe2ac',.05,(0,-.8,.2),17,.35); light('AREA',(-1.6,.8,2.2),26,'#7f9dff',1.0,(0,.2,.2)); K=light('AREA',(.7,1.6,1.2),10,'#ffb060',.4,(0,.6,.3)); DU=dusty_(26,((-.6,.6),(-.9,1.0),(.3,1.3)),4,.005,'#ffe8c0',1.4); SPD=sph(.020,(0,0,0),mat('#120c0c',rough=.5),seg=10); LG=[tube([(0,0,0)]*3,.0035,mat('#120c0c',rough=.5)) for _ in range(8)]; c=Cam(40)
    def u(t,k):
        DU(t); q=ss(t,.0,.62); tg=V((mix(.05,0,q),mix(-.95,.55,q),.2)); S.location=(.45,tg.y-.9,2.0); aimL(S,tg); jw.rotation_euler=(.10+.34*ss(t,.80,.95),0,0); x=ss(t,.86,1.30); p=V((mix(.02,.17,x),mix(.44,.66,x),mix(.235,.20,x)+.05*math.sin(x*pi))); hide(SPD,t<.84); SPD.location=p; SPD.scale=(1,1.3,.8)
        for i,l in enumerate(LG): a=(i%4)*.55-.82; s=1 if i<4 else -1; w=.010*math.sin(t*60+i*2); hide(l,t<.84); setpts(l,[tuple(p),tuple(p+V((s*.035,a*.030,.028+w))),tuple(p+V((s*.058,a*.055,-.014)))])
        g_=ss(k)*.5+.5*glide(k); c.look((-.30+.24*g_,-1.62+1.55*g_,1.55-.30*g_),(0,-.50+.98*g_,.16),.10-.14*g_)
    return u
@shot
def s_knee():
    g,sk,jw=grave(); S=light('SPOT',(-.9,-1.2,1.3),300,'#ffe2ac',.04,(-.17,-.42,.3),24,.4); light('AREA',(1.2,.2,1.5),16,'#7f9dff',.8,(0,-.4,.2)); MG=empty((-.386,-.93,.646)); MG.rotation_euler=(V((-.50,-1.21,.86))-V(MG.location)).to_track_quat('Z','Y').to_euler(); MR=tube([(.062*math.cos(a)*(1+.06*math.sin(a*3)),.055*math.sin(a+.1),0) for a in np_(1.9,1.9+2*pi*1.08,40)],.0028,emat('#ff1e14',2.4),MG,smooth=True); MR.data.bevel_factor_end=0; DU=dusty_(18,((-.5,.4),(-.9,.1),(.3,.8)),6,.004,'#ffe8c0',1.4); c=Cam(38)
    def u(t,k):
        DU(t); w=ss(t,.14,.50); MR.data.bevel_factor_end=w; MR.hide_render=w<.01; S.location=(-.9+.25*k,-1.2,1.3); aimL(S,(-.17,-.42,.3)); q=glide(k); cp=V((-.62+.22*q,-1.30+.16*q,.92-.12*q)); MG.location=cp+(V((-.165,-.43,.24))-cp)*.36; MG.rotation_euler=(cp-V(MG.location)).to_track_quat('Z','Y').to_euler(); c.look(tuple(cp),(-.12,-.44,.25),-.08+.10*q)
    return u
@shot
def s_him():   # из гробницы: головы над краем
    sky('#0a0c18',.25); B=mat(tex='brickt',rough=.95,bump=.3,tint='#8a7466'); box((9,.2,9),(0,3.2,1.5),B,0,uv=.45); [IK(tube([(-3,2.9,z),(3,2.9,z)],.12,mat(tex='marb',tint='#8a7a68'),smooth=True),.01) for z in(.2,3.2)]; P=[SCI(0,hands=('open','point')),ME(hands=('hold','hold')),SCI(1,hands=('open','open')),SCI(2,hands=('open','open'))]; X=(-.36,.33,.96,-1.02); HB=empty((-.05,-.72,.62)); Bn=BON(); K=light('SPOT',(0,-1.9,.35),240,'#ffe0a8',.15,(0,.1,1.5),60,.6); light('AREA',(-2,.5,3.0),50,'#6f8fff',1.0,(0,.2,1.5)); [bone((.02*(i-1),0,.0),(.045*(i-1),-.02,.15+.02*(i==1)),.0085,HB,Bn,.003) for i in range(3)]; [bone((.045*(i-1),-.02,.17+.02*(i==1)),(.052*(i-1),-.035,.27+.02*(i==1)),.0070,HB,Bn,.003) for i in range(3)]; [ink(sph(.013,(-.050-.020*i,0,.008),Bn,HB,seg=8),.003) for i in range(2)]; bone((-.02,.0,-.02),(-.04,.02,-.50),.014,HB,Bn); bone((.02,.0,-.02),(.03,.02,-.50),.012,HB,Bn); ink(sph(.030,(0,0,-.008),Bn,HB,(1.2,.8,.8),10),.003); g,cr,R,d=cine(None,(.44,-.10,1.42),.8,0); c=Cam(32)
    def u(t,k):
        for i,p in enumerate(P):
            z=ss(t,.03*i,.26+.03*i); p.root.location=(X[i],.55-.18*z,-.10*(1-z)+(.03,.0,.06,.10)[i]); p.live(t,((-X[i])*.35,.35),-.10,lean=.34,pitch=.16,yaw=-X[i]*.35,brow=1.0,k=.5,blink=False,dz=-.06); p.face(smile=(.8,-.6,.2,-.1)[i],open=(.35+.35*abs(math.sin(t*9)),.4,.5,.4)[i],w=(1.1,.7,.8,.8)[i]); p.L=V((-.24,-.36,.98)); p.R=V((.24,-.36,.98))
        P[0].R=V((.20,-.46,1.10+.03*math.sin(t*10))); wh(P[1],1,V((.55,-.02,1.36))); wh(P[1],0,V((.30,-.02,1.36))); P[1].solve(); HB.rotation_euler=(.12*math.sin(t*1.3)-.05,0,.4-.3*k); g.rotation_euler=(.38,0,.12); q=glide(k); HB.location=(-.05,-.72,.70+.10*q); c.look((-.18+.24*q,-2.35+.30*q,.68+.06*q),(.02,.1,1.32),.05-.05*q)
    return u
#@@3
# ================================================================ НОЧЬ
def cryptn(k=1):   # склеп ночью: арка-выход, лунный свет по ступеням
    sky('#0e1430',.35); B=mat(tex='brickt',rough=.95,bump=.3,tint='#a08c80'); floor(10,14,mat(tex='marb',rough=.45,tint='#a89c8c'),(0,0,0),.5); archwall(0,7,4,.72,2.25,.7,'brickt',.42,loc=(.0,3.2,0),frame=False); [box((.3,9,4),(s*2.7,0,2),B,0,uv=.42) for s in(-1,1)]; [IK(tube([(-2.7,y,1.9),(-1.9,y,2.8),(0,y,3.3),(1.9,y,2.8),(2.7,y,1.9)],.13,mat(tex='marb',rough=.7,tint='#8a7a68'),smooth=True),.012) for y in(2.4,.4)]; box((7,9,.2),(0,0,3.6),B,0,uv=.45); [box((1.9,.34,.2+.2*i),(0,4.3+.34*i,.1+.1*i),mat(tex='marb',rough=.6),.01,uv=.6) for i in range(9)]; BG=plane(6,6,(0,8.6,3.2),emat('#4a6ac8',.75*k)); BM=beam(None,7,1.0,(0,6.8,3.6),(.44,0,0),.55,.12); BM[1].node_tree.nodes['EM'].inputs[0].default_value=(.35,.48,1,1); light('SPOT',(0,7.4,4.4),1500*k,'#8fabff',.25,(0,1.0,.2),44,.5); light('AREA',(0,5.0,2.4),120*k,'#7f9dff',1.0,(0,3.0,1.0))
@shot
def s_guard():
    cryptn(); g=sarc(); sl=jadeslab(None,(.18,.30,.52),2.16,.74,.13); sl.rotation_euler=(0,.0,.22); m=ME(loc=(-1.05,-.35,-.31),yaw=.55,hands=('relax','relax')); IK(box((.50,.44,.42),(-1.10,-.25,.21),mat(tex='wood_desk',rough=.8),.012,uv=.9),.008); BX=IK(box((.42,.40,.50),(-.42,-1.45,.25),mat(tex='wood_dark',rough=.8),.012,uv=.9),.008); ln,LP,LL=olamp(None,(-.42,-1.45,.64),46,1.35); light('AREA',(-1.9,-2.2,1.7),14,'#ffb870',.6,(-1.0,-.4,1.0)); g2,cr,R,d=cine(None,(1.35,.2,1.35),1.0,1.32); g2.rotation_euler=(0,0,-.5); SH=TIM('old',line=.0002); pupshadow('#04040a')(SH.root); DU=dusty_(26,((-1.5,1.5),(-1,3),(.3,2.6)),6,.006,'#b8c8ff',1.1); MO=[sph(.014,(0,0,0),emat('#ffe0a0',1.6),seg=6) for _ in range(2)]; c=Cam(33)
    def u(t,k):
        DU(t); n=ss(t,.15,.62)*(1-ss(t,.74,.86)); j=back(t,1.62,1.86,1.4); m.live(t,(mix(0,.75,j),mix(.1,-.02,j)),mix(mix(.35,.95,ss(t,.1,.55)),-.10,cl(ss(t,.72,.80)*.45+j*.6)),lean=.10+.10*n-.06*j,pitch=.42*n+.05-.10*j,yaw=.62*j,roll=.12*n,k=.6,blink=False,brow=1.1*j,dz=-.05); m.face(smile=-.4,open=.25*j,w=.7); m.stand(ly=-.40,ry=-.36,lz=.31,rz=.31,hip=.71); m.L=V((-.15,-.42,.80)); m.R=V((.15,-.42,.80)); m.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; m.solve(); LL.data.energy=46*(1+.12*nz(t*7)); [setattr(o,'location',(-.42+.17*math.cos(t*5+i*2.6),-1.45+.17*math.sin(t*5.6+i*2.6),.72+.12*math.sin(t*3.3+i))) for i,o in enumerate(MO)]
        x=mix(-1.6,1.6,ss(t,1.05,2.2)); SH.root.location=(x,5.6,.75); SH.root.rotation_euler=(0,0,pi/2); limp(SH,t/.9,.5); SH.live(t,(0,0),.2,k=.2,dz=SH._bob,side=SH._sd); q=glide(k); c.look((.95-.75*q,-4.0+.75*q,1.75-.35*q),(-.50-.10*q,.05,.90),.03-.04*q)
    return u
@shot
def s_step1():
    cryptn(1.1); m=ME(loc=(-.12,-.30,-.31),yaw=.05); IK(box((.50,.44,.42),(-.14,-.12,.21),mat(tex='wood_desk',rough=.8),.012,uv=.9),.008); ln,LP,LL=olamp(None,(-.70,-.95,.95),30,1.2); K=light('AREA',(-.75,-1.3,1.0),13,'#ffb060',.3,(-.1,-.35,1.2)); SH=TIM('old',line=.0002); pupshadow('#05060c')(SH.root); SW=[sph(.011,(0,0,-9),mat('#bfe0ff',rough=.05,spec=1,emit=.35,ecol='#bfe0ff'),m.head,(1,.7,1.5),10) for _ in range(2)]; T1,T2=A('step1',52.79),A('step1',53.50); c=Cam(44)
    def u(t,k):
        a=ss(t,T1,T1+.10); b=ss(t,T2,T2+.35); j=math.exp(-max(0,t-T1)*7)*(t>T1); fl=1-.7*max(0,nz(t*15,4))*(t>T1)*(t<T1+.5); LL.data.energy=30*fl; K.data.energy=13*fl; m.live(t,(mix(mix(0,-.75,a),.95,b),-.03),-.10,yaw=-.12*a+.30*b,pitch=.02,lean=.05,k=.35,blink=False,brow=1.0*a+.2,dz=-.05+.018*j); m.face(smile=-.6,open=.18*a,w=.6); m.stand(ly=-.40,ry=-.36,lz=.31,rz=.31,hip=.71); m.L=V((-.15,-.42,.80)); m.R=V((.15,-.42,.80)); m.solve()
        for i,o in enumerate(SW): q=cl((t-.55-.4*i)/1.1); o.location=((.128,-.135)[i],m.front(.33-.15*q*q,.12)-.004,.335-.16*q*q); hide(o,q<=0)
        x=mix(-2.0,2.4,cl((t-.1)/1.9)); SH.root.location=(x,5.7,.75); SH.root.rotation_euler=(0,0,pi/2); limp(SH,(t-T1)/.95+.38,.5); SH.live(t,(0,0),.2,k=.2,dz=SH._bob,side=SH._sd); q=glide(k); c.look((.16-.10*q,-2.02+.42*q,1.20),(-.10,-.32,1.17),-.04+.04*q)
    return u
@shot
def s_step2():
    sky('#0a0e20',.3); floor(14,14,mat(tex='marb',rough=.22,spec=.6,tint='#9aa4c0'),(0,0,0),.5); B=mat(tex='brickt',rough=.95,bump=.3,tint='#a08c80'); archwall(0,7,4,.95,2.6,.6,'brickt',.42,loc=(0,2.6,0),frame=False); plane(7,6,(0,6.0,2.6),emat('#5a7ae0',.7)); BM=beam(None,6,1.0,(0,5.0,2.6),(.42,0,0),.5,.11); BM[1].node_tree.nodes['EM'].inputs[0].default_value=(.35,.48,1,1); p=TIM('old',line=.007); cn=cane(None,1.0); light('SPOT',(.2,5.4,2.9),1900,'#9fb8ff',.12,(0,-.6,.0),44,.5); light('AREA',(-1.3,-1.7,.9),22,'#ffb060',.5,(0,0,.2)); light('AREA',(1.6,1.2,.8),34,'#7f9dff',.6,(0,0,.3)); TI=A('step2',54.62); P=1.46; TR=IK(plane(.001,.001,(0,0,-9),mat('#111')),0) if 0 else None; DU=[dustcloud(4,(.12,-.0,.03),.24,2,'#b8c0d8',.35),dustcloud(5,(-.14,.1,.03),.26,5,'#b8c0d8',.30)]; c=Cam(37)
    def u(t,k):
        cy=(t-TI)/P+.38; d=limp(p,cy,.52,.13); y=.70-d; p.root.location=(0,y,0); p.L=V((-.28,-.08,.80)); p.R=V((.34,-.26,.92)); p.live(t,(0,0),.2,k=.2,dz=p._bob,side=p._sd); tuck(p); f=cy%1; cn.location=(.38,y-.28,1.0+p._bob+.07*math.sin(ss(f,.0,.36)*pi)*(f<.36)); cn.rotation_euler=(-.05,.02,0); DU[0](t-TI); DU[1](t-TI-.45*P); e=shk(t,TI,.014,12)+shk(t,TI+P,.014,12); q=glide(k); c.look((.55-.42*q,-1.40+.10*q+e,.14+.04*q+e),(-.02,y-.12,.27),.07-.08*q)
    return u
def necro(seed=0,lp=170,e=1.4,n=6,y0=-6,half=1.75):   # ночной некрополь
    nightsky(1.0,'#34488a','#0a1028'); moonlight(1.7,(5,8,-3)); return zinda(y0,n,half,seed,lp,e,'dusty')
@shot
def s_limper():
    necro(1,60,.9,5,1.5,2.0); g=empty(); archwall(0,9,6.2,1.25,3.5,.8,'girih',.42,loc=(0,3.0,0)); moon((1.2,46,16.5),6.0); p=TIM('old',line=.008); cn=cane(None,1.0); pupshadow('#07080f')(p.root); pupshadow('#07080f')(cn); [setattr(q,'hide_render',False) for q in()]; BK=light('SPOT',(.6,12,5.5),3600,'#9fb8ff',.2,(0,1.2,.6),40,.5); BM=beam(None,11,1.7,(.4,10,4.4),(.38,0,-.04),.6,.10); BM[1].node_tree.nodes['EM'].inputs[0].default_value=(.40,.55,1,1); FL=light('AREA',(-1.2,-1.8,1.4),24,'#7f8fd8',.8,(0,2.6,1.5)); EY=[sph(.019,(q*.060,-.205,.245),emat('#ffcf60',7),p.head,seg=10) for q in(-1,1)]; FG=dustcloud(8,(0,2.4,.05),1.2,4,'#8fa0d0',.22); c=Cam(37)
    def u(t,k):
        P=.86; cy=t/P+.05; d=limp(p,cy,.62,.12); y=4.2-d; p.root.location=(0,y,0); p.L=V((-.27,-.06,.78)); p.R=V((.34,-.24,.94)); p.live(t,(0,0),0,k=.2,dz=p._bob,side=p._sd,blink=False,lean=.06); tuck(p); f=cy%1; cn.location=bw(p,(.36,-.28,1.0)); cn.rotation_euler=(-.05,.02,0); cn.location.z=1.0+p._bob+.07*math.sin(ss(f,0,.36)*pi)*(f<.36); w=ss(t,.92,1.02); FG((t+.3)*.45)
        for o in EY: hide(o,w<.05); o.scale=(1.25,.5,max(.05,.75*w))
        q=ss(k)*.4+.6*glide(k); c.look((-.50+.45*q,-2.9+.85*q,.70+.28*q),(0,2.6-.2*q,1.62-.1*q),-.05+.05*q)
    return u
def limprun(p,cn,t,y,P,x=0,ph=0,L=.62):   # быстрый хромой шаг
    cy=t/P+ph; limp(p,cy,L,.16); p.root.location=(x,y,0); p.L=V((-.24,-.46,1.16)); p.R=V((.34,-.26,.94)); p.live(t,(0,0),.12,k=.25,dz=p._bob,side=p._sd,blink=False,lean=.13,pitch=-.08); tuck(p); f=cy%1; p.face(smile=-.9); cn.location=bw(p,(.36,-.30,1.0)); cn.location.z=1.0+p._bob+.08*math.sin(ss(f,0,.36)*pi)*(f<.36); cn.rotation_euler=(-.05,.02,p.root.rotation_euler.z)
@shot
def s_run1():
    C,O=necro(0,190,1.5,7,-12,1.75); m=ME(hands=('open','open')); p=TIM('old',line=.008); cn=cane(None,1.0); KF=light('AREA',(-.8,-2,1.7),44,'#ffc890',.5); RF=light('SPOT',(0,18,4),2400,'#9fb8ff',.3,(0,6,1),40,.5); moon((3,60,24),7); CAP=m.capg; c=Cam(29)
    def u(t,k):
        y=1.9-4.3*t; ph=t*2.6+.1; m.root.location=(-.12,y,0); runlive(m,t,ph,.26,(0,.05),brow=1.5,blink=False,yaw=.55*math.sin(ss(t,.35,.95)*pi)); m.face(smile=-.8,open=.7,w=.95); KF.location=(-.9,y-2,1.8); aimL(KF,(0,y,1.3)); limprun(p,cn,t,8.6-3.0*t,.52,.32,.1); e=.010*math.sin(ph*4*pi); q=glide(k); c.look((.42-.6*q,y-2.45+.25*q,.62+.20*q+e),(.04,y+.6,1.36),-.08+.11*q)
    return u
@shot
def s_run2():
    C,O=necro(2,190,1.5,7,-12,1.75); m=ME(hands=('open','open')); p=TIM('old',line=.007); cn=cane(None,1.0); L_=light('AREA',(1.2,3.6,1.4),46,'#ffb870',.5,(0,2.0,.8)); R_=light('AREA',(-1.4,.2,1.2),40,'#7f9dff',.6,(0,1.2,.8)); DU=[dustcloud(4,(-.05,2.4,.03),.25,3,'#b0a898',.35),dustcloud(5,(.12,1.6,.03),.28,6,'#b0a898',.35)]; c=Cam(31)
    def u(t,k):
        ph=t*2.6+.3; y0=2.2-1.25*t; limprun(p,cn,t,y0,.66,.10,.16,.56); m.root.location=(-.35,-2.6-4.2*t,0); runlive(m,t,ph,.26,(0,0),brow=1.4,blink=False); L_.location=(1.2,y0+1.5,1.3); aimL(L_,(0,y0,.7)); R_.location=(-1.4,y0-.6,1.1); aimL(R_,(0,y0,.6)); [d(t-.14-.5*i) for i,d in enumerate(DU)]; e=shk(t,.15,.02,12)+shk(t,.81,.02,12); q=glide(k); c.look((-.72+.40*q,y0+2.15-.10*q+e,.24+.12*q+e),(-.06,y0-1.6,.88-.05*q),.08-.09*q)
    return u
@shot
def s_run3():
    C,O=necro(1,0,.35,7,-14,1.75); m=ME(hands=('open','open')); p=TIM('old',line=.007); cn=cane(None,1.0); KF=light('AREA',(-.8,-2,1.7),40,'#ffc890',.5); TL=light('POINT',(0,0,2.7),0,'#ffa040',.10); TB=light('SPOT',(0,18,4),1500,'#9fb8ff',.3,(0,2,1),44,.5); moon((3,60,24),7); TS=(.02,.50,.98); GY=(7.2,3.6,1.55); c=Cam(30)
    def u(t,k):   # фонари гаснут; каждая вспышка — он ближе
        i=max([j for j,q in enumerate(TS) if t>=q] or [0]); q_=t-TS[i]; fl=ss(q_,0,.03)*(1 if q_<.26 else max(0,1-(q_-.26)/.10)) if i<2 else ss(q_,0,.03); fl*=1-.35*max(0,nz(t*22)); y=2.4-4.3*t; ph=t*2.7+.2; m.root.location=(-.16,y,0); runlive(m,t,ph,.27,(0,.05),brow=1.6,blink=False,yaw=.9*ss(t,.72,.95)*(1-ss(t,1.25,1.45))); m.face(smile=-.9,open=.9,w=.95); gy=y+GY[i]-.35*q_; limprun(p,cn,t,gy,.50,.28,.2+.3*i); TL.location=(.10,gy-.9,2.25); TL.data.energy=230*fl; KF.location=(-.9,y-2,1.8); KF.data.energy=26+20*fl; aimL(KF,(0,y,1.3)); e=.010*math.sin(ph*4*pi); q=glide(k); c.look((.36-.42*q,y-2.35+.20*q,.86+.10*q+e),(.06,y+.6,1.38),-.06+.08*q)
    return u
@shot
def s_near():
    C,O=necro(3,190,1.5,7,-12,1.75); m=ME(hands=('open','open')); h,fold=bighand3('c_u3s','#5d5a48',(.05,.15),1.25); h.scale=(1.0,)*3; p=TIM('old',line=.007); p.root.scale=(1.22,)*3; cn=cane(None,1.15); [hide(o,True) for o in p.arm[0]]; KF=light('AREA',(-.8,-2,1.9),42,'#ffc890',.5); RF=light('SPOT',(0,18,4),2400,'#9fb8ff',.3,(0,2,1),40,.5); moon((-3,60,24),7); c=Cam(34)
    def u(t,k):
        y=1.6-4.3*t; ph=t*2.7+.1; m.root.location=(-.10,y,0); w=ss(t,.10,.30); runlive(m,t,ph,.26,(.75*w,.10),brow=1.6,blink=False,yaw=.45*w,roll=-.10*w); m.face(smile=-.9,open=.95,w=.95); a=ss(t,.0,.36); b=ss(t,.42,.54); h.location=(.22,y+mix(.95,.30,a)+.40*b,1.66-.10*a-.08*b); h.rotation_euler=(-pi/2+.02-.05*b,0,-.06); fold(mix(.02,1.05,b),mix(.05,1.2,b)); limprun(p,cn,t,h.location.y+1.22,.50,.56,.35); KF.location=(-.8,y-1.9,1.9); aimL(KF,(0,y,1.4)); e=.012*math.sin(ph*4*pi); q=k; c.look((.42-.20*q,y-1.95+.15*q,1.28+e),(.06,y+.3,1.46),-.08+.09*q)
    return u
def bigdoor(loc=(0,0,0),yaw=0,w=1.5,h=2.6):   # резная дверь, петли слева; возвращает поворотную часть
    g=empty(loc,None,(0,0,yaw)); F=mat(tex='wood_dark',rough=.7); [IK(box((.14,.26,h+.12),(s*(w/2+.07),0,h/2),F,.015,parent=g),.009) for s in(-1,1)]; IK(box((w+.4,.26,.16),(0,0,h+.08),F,.015,parent=g),.009); p=empty((-w/2,0,0),g); IK(box((w,.08,h),(w/2,0,h/2+.02),mat(tex='wood_dark',rough=.7),.01,parent=p),.009); [plane(w-.10,h-.10,(w/2,s*.045,h/2+.02),mat(tex='dcarv',rough=.7,bump=.3),(0,0,0 if s<0 else pi),p) for s in(-1,1)]; [IK(torus(.09,.014,(w-.20,s*.075,1.15),BRASS(.3),p,(pi/2,0,0),20),.004) for s in(-1,1)]; return g,p
@shot
def s_lock():
    sky('#0a0e20',.3); B=mat(tex='brickt',rough=.95,bump=.3,tint='#a08c80'); floor(10,10,mat(tex='marb',rough=.45,tint='#a89c8c'),(0,0,0),.5); [box((3,.4,5),(s*2.39,1.0,2.5),B,0,uv=.45) for s in(-1,1)]; box((2.2,.4,2.4),(0,.985,3.9),B,0,uv=.45); g,D=bigdoor((0,1.0,0),0,1.5,2.6); floor(14,10,mat(tex='dusty',rough=1),(0,6.2,-.01),.4); plane(14,10,(0,9,4),emat('#3a56b0',.55)); MS=light('SPOT',(.6,8.5,3.6),2600,'#a4bcff',.15,(0,1.6,.4),40,.5); BR=empty((0,.80,1.02)); IK(box((1.95,.10,.15),(0,0,0),mat(tex='wood_desk',rough=.8),.015,parent=BR,uv=.8),.008); [IK(box((.10,.14,.26),(s*.86,.83,1.0),METAL('#4a4c52',.5),.01),.006) for s in(-1,1)]; m=ME(hands=('open','open')); ln,LP,LL=olamp(None,(-1.05,.30,1.95),60,1.4); tube([(-1.05,.30,2.25),(-1.05,.30,4)],.008,mat('#1a1a1e')); K=light('AREA',(-1.2,-1.8,1.9),40,'#ffb870',.6,(0,.5,1.2)); light('AREA',(1.6,-1.0,1.4),18,'#7f9dff',.6,(0,.5,1.2)); FT=[IK(box((.13,.30,.10),(0,0,-9),mat('#05060a'),.02),.001) for _ in range(2)]; DU=dustcloud(9,(0,.75,1.5),.8,3,'#c8b498',.38); TA,TB=.34,.78; c=Cam(33)
    def u(t,k):
        o=1-cl((t-.10)/(TA-.10))**2 if t>.10 else 1; b=.05*math.exp(-max(0,t-TA)*10)*abs(math.sin((t-TA)*30))*(t>TA); D.rotation_euler=(0,0,1.25*o+b); r=ss(t,.0,.24); w=ss(t,TB+.02,TB+.36); z=cl((t-.52)/(TB-.52))**2; bz=.02*math.exp(-max(0,t-TB)*12)*abs(math.sin((t-TB)*30))*(t>TB); BR.location=(0,.80-.10*(1-z),1.05+.62*(1-z)+bz); BR.rotation_euler=(0,.35*(1-z),0)
        yw=mix(pi,0,w); m.root.location=(mix(.10,.0,w),mix(-.02+.05*r,.42,w),0); m.root.rotation_euler=(0,0,yw); pn=math.sin(t*17)*w; m.live(t,(mix(0,.5*math.sin(t*4),w),0),-.10*w,lean=mix(.26-.12*r,-.0,w),pitch=mix(0,-.06,w),k=.4,blink=False,brow=1.2,dz=-.01+.010*pn); m.face(smile=-.7,open=.45+.12*pn,w=.8); m.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]
        if w<.5: wh(m,0,V((.30,.70-.0*o,1.45)) if t<.50 else V((.55,.72,BR.location.z+.02))); wh(m,1,V((-.30,.70,1.45)) if t<.50 else V((-.55,.72,BR.location.z+.02)))
        else: m.L=V((-.31,.09,.70)); m.R=V((.31,.09,.70))
        a=ss(t,.46,.56); 
        if t<TB: L0,L1=V((.30,.70,1.45)),V((.55,.70,BR.location.z)); wh(m,0,L0*(1-a)+L1*a); L0,L1=V((-.30,.70,1.45)),V((-.55,.70,BR.location.z)); wh(m,1,L0*(1-a)+L1*a)
        else: vL=V(m.L); vR=V(m.R); wh(m,0,V((.55,.70,1.05))); A0=V(m.L); wh(m,1,V((-.55,.70,1.05))); A1=V(m.R); v=ss(t,TB+.02,TB+.30); m.L=A0*(1-v)+V((-.31,.09,.70))*v; m.R=A1*(1-v)+V((.31,.09,.70))*v
        m.solve(); m.stand(ly=.03,ry=-.06); DU(t-TA); h_=ss(t,1.30,1.45); [setattr(f,'location',((-.16,.20)[i],1.30+.6*(1-h_),.05) if t>1.2 else (0,0,-9)) for i,f in enumerate(FT)]; LL.data.energy=60*(1+.15*nz(t*9)); e=shk(t,TA,.022,9)+shk(t,TB,.012,10); q=ss(k)*.4+.6*glide(k); c.look((.55-.50*q+e,-2.9+.45*q,1.45-.22*q+e),(.0,.6,1.36-.03*q),-.04+.04*q)
    return u
# ================================================================ УТРО
@shot
def s_dawn():
    sky_grad('#ffb46a','#3a4f9a',1.0,-.02,.42); light('SUN',(0,0,20),2.6,'#ffb070',.04,(-7,-4,-2)); light('SUN',(0,0,20),.7,'#8fa8ff',.4,(4,7,-5)); floor(300,300,mat(tex='dusty',rough=1,tint='#c8a890'),(0,60,0),.2); C=[shrine(k,e=.4) for k in range(4)]; r=random.Random(2); [ginst(C[i%4],(-15+5.7*(i%6)+r.uniform(-.6,.6),13+7*(i//6)+r.uniform(-1,1),0),(0,0,r.uniform(-.2,.2)),r.uniform(.8,1.15)) for i in range(18)]; ginst(gur(.4),(5,42,0),(0,0,-.1),1.25); SU=disc(6.5,(-9,120,14),emat('#fff0c0',2.6)); plane(80,80,(-9,122,30),emat('#ffb060',.55,.45,tex='glow',alphatex=True)); G=[gull(s,'#f8f0e4') for s in(1.0,.8,.9,.7)]; T_=treeT(1,4.6,2.0); ginst(T_,(-6.5,-3,0)); ginst(T_,(6.8,-2,0),(0,0,1)); c=Cam(30)
    def u(t,k):
        SU.location=(-9,120,23+9*k); 
        for i,(g,f) in enumerate(G): f(t,2.4+.2*i,i*1.7); g.location=(-5+3.2*t+1.3*i,6+2*i,8.0+.8*i+.5*t+.2*math.sin(t*2+i)); g.rotation_euler=(.1,.2,1.6)
        q=ss(k)*.4+.6*glide(k); c.look((-1.2+1.2*q,-16+1.4*q,3.4+3.2*q),(.4,20,6.2+.6*q),.03-.03*q)
    return u
@shot
def s_nobody():   # сверху: одна цепочка следов, вторая нога волочилась; обрываются у двери
    sky_grad('#ffd9a0','#8fa8e0',.9,0,.5); light('SUN',(0,0,20),3.0,'#ffc890',.03,(-6,-1.5,-3.2)); GR=mat(tex='dusty',rough=1,bump=.3); floor(14,20,GR,(0,-6,0),.42); g,D=bigdoor((0,1.2,0),0,1.5,2.6); B=mat(tex='brickt',rough=.95,bump=.3); [box((3,.4,4),(s*2.39,1.3,2),B,0,uv=.45) for s in(-1,1)]; box((2.2,.4,1.4),(0,1.285,3.4),B,0,uv=.45); IK(box((2.0,.7,.10),(0,.85,.05),mat(tex='marb',rough=.6),.02,uv=.6),.01); DK=mat('#6a4a30',rough=1); 
    for i in range(12): y=-.10-.56*i; o=sph(.075,(.15,y,.002),DK,None,(1,1.9,.10),14); sph(.052,(.15,y+.17,.002),DK,None,(1,1.1,.10),12); q=[(-.15+.012*math.sin(j*1.3+i),y+.30-.42*j/6,.004) for j in range(7)]; tube(q,.050,DK,smooth=True,taper=lambda u:.5+.55*math.sin(min(1,u+.15)*pi)).scale=(1,1,.10); sph(.070,(-.15,y-.16,.002),DK,None,(1,1.7,.10),12); sph(.026,(.38,y+.06,.002),DK,None,(1,1,.2),8)
    m=ME(hands=('open','hold')); c=Cam(34); LF=light('AREA',(-.6,-1.2,1.9),24,'#fff0d8',.6,(0,.9,1.3))
    def u(t,k):
        o=back(t,.0,.34,1.0); D.rotation_euler=(0,0,-1.15*o) if 0 else (0,0,1.25*o); z=ss(t,.08,.36); w=ss(t,.40,.62); m.root.location=(.12,mix(1.65,1.02,z),.10*z); m.live(t,(mix(0,-.1,w),mix(0,.75,w)),-.06,lean=.16*z,pitch=.05+.30*w,k=.5,blink=False,brow=1.1*w,yaw=.35*math.sin(ss(t,.10,.45)*2*pi)*(1-w)); m.face(smile=-.7,open=.35*w,w=.7); m.L=V((-.27,-.06,.74)); m.R=V((.27,-.06,.74)); m.solve(); q=glide(k); c.look((-.75+.55*q,-3.6-.35*q,3.1+.55*q),(0,-.55-.35*q,.45),.05-.05*q)
    return u
@shot
def s_speaker():
    sky_grad('#e8d0b0','#6a86c0',.95,-.1,.5); light('SUN',(0,0,20),2.8,'#ffd8a8',.04,(-6,5,-4)); light('SUN',(0,0,20),.8,'#9fb8ff',.4,(5,6,-3)); PL=IK(cyl(.09,7,(0,.35,3.5),mat(tex='wood_dark',rough=.9),seg=14),.012); IK(box((1.5,.09,.09),(0,.35,5.9),mat(tex='wood_dark',rough=.9),.01),.01); [tube([(s*.6,.35,5.98),(s*5,1.5,6.6)],.012,mat('#1a1a1e')) for s in(-1,1)]; [IK(cyl(.035,.10,(s*.6,.35,5.99),mat('#e8e4d8',rough=.3)),.006) for s in(-1,1)]; h=horn(None,(0,.10,5.15),(-.16,0,.0),1.25); g_=gur(.001); ginst(g_,(4.0,30,0)); DV=[gull(s,'#f4f0ea') for s in(.62,.55,.6,.5,.52)]; S0=((-.62,.33,6.06),(.40,.33,6.06),(.66,.33,6.06),(-.32,.33,6.06),(.12,.33,6.05)); T0_=A('speaker',68.0); RG=[torus(1,.012,(0,0,-9),emat('#fff4dc',1.2,.55).copy(),n=48) for _ in range(4)]; c=Cam(33)
    def u(t,k):
        v=.012*math.sin(t*95)*(.4+.6*abs(math.sin(t*14)))*(t>.18); h.location=(v,.10+v,5.15); h.rotation_euler=(-.16+.5*v,0,v); h.scale=(1.25*(1+.6*abs(v)),)*3
        for i,(g,f) in enumerate(DV): q=t+.10-.03*i; f(t,5.0,i*1.1); d=V(((-1.4,.9,1.6,-.8,.2)[i],-.6-.4*(i%2),1.1+.25*(i%3))); g.location=V(S0[i])+d*(q*1.15+q*q*.9); g.rotation_euler=(.25*(q>0),.0,(2.1,-2.2,-1.9,2.4,-2.9)[i] if q>0 else .4*i)
        for i,o in enumerate(RG): q=((t-.18)/.62-i/4)%1; on=t>.18+.155*i; r=.45+1.5*q; o.location=(0,-.45-1.35*q,5.06-.28*q) if on else (0,0,-9); o.rotation_euler=(pi/2-.16,0,0); o.scale=(r,r,1); o.data.materials[0].node_tree.nodes['MX'].inputs[0].default_value=.55*(1-q)
        g2=glide(k); c.look((-1.15+.75*g2,-3.15+.45*g2,3.65+.35*g2),(.02,0,5.24),-.10+.09*g2)
    return u
@shot
def s_war():
    sky_grad('#c89a80','#3a4668',.8,-.05,.45); SU=light('SUN',(0,0,20),2.0,'#ffc090',.05,(5,3,-4)); light('SUN',(0,0,20),.8,'#8fa8e8',.4,(-4,6,-4)); floor(60,60,mat(tex='dusty',rough=1,tint='#b09a90'),(0,10,0),.35); ginst(gur(.001),(1.0,26,0)); IK(cyl(.08,6.4,(0,4.4,3.2),mat(tex='wood_dark',rough=.9),seg=12),.012); h=horn(None,(0,4.1,5.4),(-.35,0,0),1.35); T_=treeT(1,4.6,2.0); ginst(T_,(-5.5,8,0)); ginst(T_,(6.5,9,0),(0,0,2)); P=[]; r=random.Random(4)
    F=[lambda:WRK(0,line=.006),lambda:SCI(0,line=.006),lambda:ELD2(line=.006),lambda:SCI(1,line=.006),lambda:WRK(1,line=.006),lambda:SCI(2,line=.006)]; XY=((-1.45,.9),(-.55,1.7),(.55,1.5),(1.45,.9),(-1.15,2.7),(1.15,2.8))
    for f,(x,y) in zip(F,XY): p=f(); p.root.location=(x,y,0); p.root.rotation_euler=(0,0,pi+.10*x); P.append(p)
    m=ME(cap=False,loc=(.0,-.10,0),yaw=pi,hands=('hold','relax')); CP=empty(); IK(loft(srings([(0,.150,.15),(.03,.175,.17),(.07,.18,.18),(.10,.14,.14),(.115,.02,.02)],3),mat('#8a6a44',tex='turb_g',rough=1,tint='#a07a50'),CP,seg=26),.005); c=Cam(32); RL=light('AREA',(0,3.4,4.4),0,'#ff3020',1.0,(0,1.5,1.4))
    def u(t,k):
        d=ss(t,.10,.60)
        for i,p in enumerate(P): p.live(t,(0,-.3+.7*d),.1,pitch=-.22+.42*d,k=.4,yaw=.05*math.sin(i)); p.L=V((-.27,-.05,.74)); p.R=V((.27,-.05,.74)); p.solve()
        m.live(t,(0,0),.1,pitch=-.20+.45*ss(t,.35,.95),k=.4,dz=-.012*ss(t,.4,.8)); m.L=mixv((-.20,-.22,1.10),(-.25,-.10,.76),ss(t,.05,.55)); m.R=V((.27,-.05,.74)); m.solve(); CP.location=bw(m,V(m.L)+V((-.0,-.02,-.10))); CP.rotation_euler=(.3,1.2,0); h.scale=(1.35*(1+.01*math.sin(t*90)),)*3; RL.data.energy=60*ss(t,.15,.9); q=ss(k)*.35+.65*glide(k); c.look((-.45+.45*q,-3.5+.45*q,1.05+1.35*q),(0,2.2,2.28+.12*q),-.03+.03*q)
    return u
@shot
def s_dev():
    sky('#1a0404',.35); W=mat(tex='limew2',rough=.95,tint='#a06a5a'); box((6,.2,4),(0,1.35,2),W,0,uv=.4); IK(box((3,.75,.07),(0,-.10,.86),mat(tex='wood_dark',rough=.6),.01,uv=.8),.008); RB,RP=bulb((-.42,.10,2.9),1,34,.72,'#ff2410',shade='#4a1010',r=.05); light('AREA',(1.2,-1.4,2.0),16,'#ff3018',.6,(0,.2,1.3)); light('AREA',(-1.4,-.8,1.4),10,'#ff5028',.5,(0,.4,1.3)); m=ME(loc=(.05,.55,0),hands=('point','point')); T_=[IK(box((.44,.34,.06),(x,-.16,.925),mat(cx,rough=.4),.02),.006) for x,cx in((-.62,'#d8d0c0'),(.66,'#c8a890'))]; [box((.40,.30,.01),(x,-.16,.952),mat('#5a1a14',rough=.05,spec=1),.004) for x in(-.62,.66)]; [IK(cyl(.055,.22,(x,.12,1.0),mat(cc,rough=.15,spec=.8),bev=.02,seg=16),.005) for x,cc in((-1.05,'#4a2010'),(-.90,'#2a3020'),(1.05,'#4a2010'))]; ST=empty(); _s=sheet('filmst',.15,1.0,(0,0,0),(pi/2,0,0),ST,.03,14); _s.data.materials[0]=mat(tex='filmst',rough=.25,emit=.55,etex='filmst'); SF=[(lambda g:(sheet('filmst',.11,.9,(0,0,-.45),(pi/2,0,0),g,.02,10),g)[1])(empty((x,.95,2.35))) for x in(-1.05,-.72,.80,1.12)]; LN=tube([(-2,.95,2.38),(2,.95,2.36)],.006,mat('#1a1010')); CP=[IK(box((.03,.03,.07),(x,.94,2.36),mat('#c8a070',rough=.8),.004),.003) for x in(-1.05,-.72,.80,1.12)]; DR=[sph(.010,(0,0,-9),mat('#ff6040',rough=.05,spec=1,emit=.5,ecol='#ff3010'),None,(1,1,1.4),8) for _ in range(5)]; c=Cam(37)
    def u(t,k):
        r=eo(t,.02,.62); z=.98+.42*r; ST.location=(-.17,-.12+.02*r,z+.08); ST.rotation_euler=(.06*math.sin(t*3),.0,.05*math.sin(t*2.2)); w=ss(t,.85,1.10); m.live(t,(0,.32-.30*r+.05*math.sin(t*5)),.10-.16*w,lean=.12,pitch=.12-.16*r,k=.45,brow=.3+.9*w,blink=t<.8); m.face(smile=-.3,open=.30*w,w=.65); m.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; [wh(m,i,V(((-.27,-.07)[i],-.10,z+(.46 if i==0 else -.10)))) for i in(0,1)]; m.solve(); [setattr(s_,'rotation_euler',(.05*math.sin(t*2+i),0,.06*math.sin(t*1.6+i))) for i,s_ in enumerate(SF)]
        for i,o in enumerate(DR): q=((t+.17*i)*1.4)%1; o.location=((-.05+.025*i),-.13,z-.42-.9*q*q*.5) if z-.42-.45*q*q>.95 else (0,0,-9)
        RB.rotation_euler=(.03*math.sin(t*2.3),.04*math.sin(t*1.9),0); q=glide(k); c.look((.62-.60*q,-2.25+.35*q,1.50+.04*q),(0,.1,1.42),.05-.05*q)
    return u
@shot
def s_two():
    D,C,ST,c=filmset(False)
    def u(t,k): D_=dict(D); filmpose(D,C,t,t+1); P3(C[2],t,0); ST.u(t+2); g=glide(k); c.look((.02+.02*math.sin(t*3.1),-3.55+.22*g,1.62+.012*math.sin(t*4.3)),(.01,.15,1.20),.006*math.sin(t*2.7))
    return u
CUPW3=[None]
def P3(cu,t,q):   # точка, где пиалу держит невидимая рука третьего
    x,y,w=SEAT['ti']; v=mixv((-.13,-.395,1.02-.53),(-.045,-.335,1.24-.53),q); w_=Matrix.Rotation(w,3,'Z')@v+V((x,y,.545)); cu.location=w_+V((0,0,-.045+.008*math.sin(t*3.2))); cu.rotation_euler=(-.75*q,0,w)
@shot
def s_piala():
    D,C,ST,c=filmset(False); DR=[sph(.010,(0,0,-9),mat('#d8a860',rough=.1,spec=1),None,(1,1,1.5),8) for _ in range(6)]
    def u(t,k):
        filmpose(D,C,t,t+3); up=ss(t,.95,1.75)*(1-ss(t,2.35,2.75)); P3(C[2],t,up); ST.u(t+2); x=ss(t,1.35,1.75); L=C[2].location
        for i,o in enumerate(DR): q=((t-1.55)*1.6-.16*i); o.location=(L.x-.02,L.y-.06-.02*q,L.z+.06-1.1*q*q) if 0<q<.62 and up>.8 else (0,0,-9)
        g=ss(t,.05,1.6); h=glide(k); c.look((.02+.55*g+.10*h,-3.33+1.50*g+.20*h,1.62-.22*g+.010*math.sin(t*4)),(mix(.01,.72,g),mix(.15,-.12,g),mix(1.20,1.24,g)),.006*math.sin(t*2.7)+.03*g)
    return u
# ================================================================ ЛИЦО
def studio(k=1):
    sky('#1c1a24',.35*k); box((8,.2,5),(0,2.6,2.5),mat(tex='limew2',rough=.95,tint='#6a6a80'),0,uv=.4); floor(8,8,mat(tex='planks' if os.path.exists('tex/planks.png') else 'wood_dark',rough=.8),(0,0,0),.6); IK(box((2.6,.42,.06),(-.2,2.30,1.75),mat(tex='wood_dark',rough=.7),.01),.007); [(lambda q:setattr(q[0],'scale',(.8,)*3))(skull(None,(x,2.25,1.78),0)) for x in(-1.05,-.62)]; [IK(cyl(.09-.02*i,.20+.04*i,(x,2.25,1.88+.02*i),mat(cc,rough=.6),bev=.02),.006) for i,(x,cc) in enumerate(((-.15,'#8a5a3a'),(.25,'#4a6a6a'),(.60,'#a89a7a')))]
def turn_(loc=(0,0,.0),h=.80):   # подставка скульптора
    g=empty(loc); W=mat(tex='wood_desk',rough=.7); IK(cyl(.20,.05,(0,0,h),W,g,bev=.01),.007); IK(cyl(.03,.50,(0,0,h+.25),METAL('#6a6c72',.4),g),.005); [IK(tube([(.06*math.cos(a),.06*math.sin(a),h-.02),(.34*math.cos(a),.34*math.sin(a),0)],.022,W,g),.006) for a in(.5,2.6,4.7)]; return g
HZ=1.24   # высота подбородка на подставке
def bust(z=HZ,parts=True,hat=False):   # глиняная голова: p, h (узел), s(ck,bd,br,ey)
    p=TIM('clay',line=.006,hat_=hat); clayer(p); headonly(p); p.live(3.3,(0,0),.12,k=0,blink=False); h=empty((0,0,z)); p.root.parent=h; b=p.head; p.root.location=(0,0,0); bpy.context.view_layer.update(); M_=b.matrix_world.translation.copy(); p.root.location=(0,0,-(M_.z-z)); BA=IK(loft(srings([(-.20,.11,.10),(-.12,.07,.07),(-.02,.075,.075),(.06,.09,.09)],3),p.torso.children[0].data.materials[0] if 0 else [o for o in grp_(p.head) if o.type=='MESH'][0].data.materials[0],h,seg=22),.006); 
    EYO=[(e,pu,lid,lo,br) for e,pu,lid,lo,br in p.eyes]
    def s(ck=1,bd=1,br=1,ey=1):
        for o in p.ck: hide(o,ck<.02); o.scale=(1.05*max(.05,ck),.62*max(.05,ck),.60*max(.05,ck))
        for i,o in enumerate(p.bd): q=cl(bd*2.2-.25*(len(p.bd)-1-i) if 0 else bd*1.0); hide(o,q<.02); (setattr(o,'scale',(mix(.5,1,q),mix(.5,1,q),max(.03,q))) if o==p.bmain else (setattr(o.data,'bevel_factor_end',q) if o.type=='CURVE' else None))
        for o in p.wings: hide(o,br<.02); o.data.bevel_factor_end=max(.01,br) if o.type=='CURVE' else 0
        for e,pu,lid,lo,b_ in EYO: hide(lid,ey<.3); hide(lo,ey<.3); [setattr(q,'hide_render',ey<.6 or q.scale[1]>.9) for q in pu.children]
    return p,h,s
@shot
def s_sculpt():
    studio(); turn_((0,.05,0)); s,j=skull(None,(0,.05,HZ-.02),0); s.rotation_euler=(0,0,.45); s.scale=(1.12,)*3; C=mat('#b0805e',tex='bone',rough=.92,bump=.35,tint='#c9a080'); PC=[]
    for i,(x,y,z,sc) in enumerate(((.060,-.105,.115,(1.1,.55,1.0)),(-.060,-.105,.115,(1.1,.55,1.0)),(0,-.125,.060,(1.7,.5,.8)),(.085,-.035,.060,(.7,1.2,1.1)),(-.085,-.035,.060,(.7,1.2,1.1)),(0,-.100,.262,(2.2,.45,.8)),(0,-.128,.140,(.55,.85,1.0)))): o=IK(sph(.042,(x,y,z),C,s,sc,16),.004); PC.append((o,V(sc),.12+.26*i))
    m=SCI(1,loc=(.40,-.40,0),yaw=pi-.62,hands=('hold','relax')); IK(box((1.5,.6,.06),(-1.15,.55,.90),mat(tex='wood_dark',rough=.7),.01),.007); [IK(sph(.10+.02*i,(-.85-.25*i,.5,1.0),C,None,(1.1,1,.75),14),.006) for i in range(3)]; TL=IK(tube([(0,0,-.12),(0,0,.12)],.010,mat(tex='wood_desk',rough=.6),empty()),.003); LP=light('SPOT',(-1.3,-1.2,2.9),620,'#ffd9a0',.12,(0,0,1.35),34,.5); light('AREA',(1.8,.8,2.2),44,'#7f9dff',.8,(0,0,1.4)); light('AREA',(-1.4,1.6,1.5),30,'#ff9a50',.6,(0,2.5,1.9)); BM=beam(None,3.2,.75,(-1.3,-1.2,2.9),(.80,0,.82),.5,.06); DU=dusty_(18,((-.9,.6),(-.8,.6),(1.0,2.2)),3,.004,'#ffe8c0',1.3); c=Cam(37)
    def u(t,k):
        DU(t); s.rotation_euler=(0,0,.45-.55*ss(t,.2,2.1)); 
        for o,sc,a in PC: q=back(t,a,a+.18,1.6); hide(o,q<.02); o.scale=sc*max(.02,q)
        i=min(6,max(0,int((t-.12)/.26))); q=cl((t-.12-.26*i)/.26); ta=V(s.location)+Matrix.Rotation(s.rotation_euler.z,3,'Z')@V(PC[i][0].location)*1.12; 
        tb=V(s.location)+Matrix.Rotation(s.rotation_euler.z,3,'Z')@V(PC[min(6,i+1)][0].location)*1.12; w=ss(q,.45,1); tg=ta*(1-w)+tb*w; back_=V((.10,-.16,.02))*(math.sin(w*pi)*.6+.35); m.live(t,(.0,.12),.15,lean=.16,pitch=.06,k=.6); m.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; wh(m,1,tg+back_*.7); wh(m,0,V((.34,-.10,1.20+.02*math.sin(t*3)))); m.solve(); g=glide(k); c.look((-1.25+.50*g,-2.05+.35*g,1.55+.08*g),(.02,-.08,1.42),-.05+.05*g)
    return u
def facelight(k=1): light('SPOT',(-1.1,-1.5,2.5),420*k,'#ffd9a0',.12,(0,0,HZ+.15),30,.5); light('AREA',(1.3,.5,1.8),36*k,'#7f9dff',.6,(0,0,HZ+.15)); light('AREA',(-1.0,1.7,1.5),26,'#ff9a50',.6,(0,2.5,1.9)); light('AREA',(.8,-1.6,1.2),8*k,'#ffb880',.5,(0,0,HZ+.15))
@shot
def s_cheek():
    studio(); facelight(); turn_(); p,h,S=bust(); H=[forearm('c_sci2s','skin_c',s,'open',1.1,spin=-s) for s in(-1,1)]; c=Cam(48)
    def u(t,k):
        q=back(t,.10,.42,1.4); S(q,0,0,0); pr=math.sin(cl((t-.05)/.55)*pi); w=ss(t,.50,.80); [(setattr(f,'location',(s*(.34-.10*pr+.35*w),-.34-.05*w,HZ+.02-.10*w)),setattr(f,'rotation_euler',(pi-.45,s*.55,0))) for f,s in zip(H,(-1,1))]; h.rotation_euler=(0,0,.30-.25*k); g=glide(k); c.look((-.30+.20*g,-1.70+.10*g,HZ+.24),(0,0,HZ+.17),-.03+.03*g)
    return u
@shot
def s_beard():
    studio(); facelight(); turn_(); p,h,S=bust(HZ+.0); F=forearm('c_sci2s','skin_c',1,'point',1.1,spin=0); c=Cam(46)
    def u(t,k):
        q=eo(t,.06,.66); S(1,q,0,0); F.location=(.20-.16*q+.3*ss(t,.70,.9),-.36,HZ+.10-.40*q); F.rotation_euler=(pi/2+.35,.0,-.45); h.rotation_euler=(0,0,.05-.25*k); g=glide(k); c.look((.32-.16*g,-1.78+.08*g,HZ+.06-.04*g),(.0,0,HZ+.04-.04*g),.04-.04*g)
    return u
@shot
def s_eyes():
    studio(); facelight(); turn_(); p,h,S=bust(); F=forearm('c_sci2s','skin_c',-1,'point',1.0,spin=0); T_=IK(tube([(0,0,-.10),(0,0,-.30)],.008,mat('#c8a060',rough=.5),F),.003); c=Cam(62)
    def u(t,k):
        S(1,1,ss(t,.10,.42),1 if t>.52 else 0); op_=back(t,.60,.80,1.3); p.live(3.3,(0,0),mix(1.0,.10,op_),k=0,blink=False); w=ss(t,.40,.55); F.location=(-.16+.18*ss(t,.10,.42)-.35*w,-.42,HZ+.56+.10*w); F.rotation_euler=(.55,.15,0); h.rotation_euler=(0,0,-.10+.10*k); e=shk(t,.62,.006,9); g=glide(k); c.look((-.10+.10*g+e,-1.66+.22*g,HZ+.26+e),(0,0,HZ+.235),-.03+.03*g)
    return u
@shot
def s_know():
    studio(.8); m=ME(loc=(0,.10,0)); light('SPOT',(-.9,-1.4,1.0),130,'#ffd0a0',.2,(0,0,1.5),40,.5); light('AREA',(1.2,.8,2.0),40,'#7f9dff',.6,(0,.1,1.5)); light('AREA',(-1.0,1.7,1.5),26,'#ff9a50',.6,(0,2.5,1.9)); SW=sph(.012,(0,0,0),mat('#bfe0ff',rough=.05,spec=1,emit=.35,ecol='#bfe0ff'),m.head,(1,.7,1.5),10); c=Cam(35)
    def u(t,k):
        w=ss(t,.10,.40); z=ss(t,.0,1.45); m.live(t,(0,0),.10-.24*w,lean=.03,pitch=.02,k=.35,blink=False,brow=.2+1.3*w); m.face(smile=-.7,open=.12+.42*w,w=.7); pk=1-.42*w
        for e,pu,*_ in m.eyes:
            for q in pu.children:
                if 'bx' not in q: q['bx']=tuple(q.scale)
                q.scale=(q['bx'][0]*pk,q['bx'][1],q['bx'][2]*pk)
        m.L=V((-.27,-.05,.74)); m.R=V((.27,-.05,.74)); q=cl((t-.5)/.9); SW.location=(.125,m.front(.33-.13*q*q,.12)-.004,.335-.14*q*q); hide(SW,q<=0); bpy.context.scene.camera.data.lens=mix(30,60,z); c.look((.10-.10*z,-mix(1.55,2.75,z),1.50),(0,.08,1.48),.04-.04*z)
    return u
@shot
def s_face():
    studio(); facelight(1.1); turn_(); p,h,S=bust(hat=True); S(1,1,1,1); BM=beam(None,3.2,.75,(-1.1,-1.5,2.5),(.68,0,.63),.5,.05); DU=dusty_(18,((-.7,.7),(-.8,.6),(1.0,2.2)),3,.004,'#ffe8c0',1.3); c=Cam(40)
    def u(t,k):
        DU(t); q=ss(t,.05,.95); h.rotation_euler=(0,0,mix(1.35,0,q)); p.live(3.3,(0,.0),mix(.55,.14,ss(t,.85,1.05)),k=0,blink=False); g=ss(k)*.4+.6*glide(k); c.look((-.34+.34*g,-2.10+.62*g,HZ+.20+.02*g),(0,0,HZ+.17),-.05+.05*g)
    return u
@shot
def s_last():
    studio(.55); m=ME(loc=(0,-.05,0)); turn_((-.62,1.35,0)); p,h,S=bust(hat=True); S(1,1,1,1); h.location=(-.62,1.35,HZ); h.rotation_euler=(0,0,.30); light('SPOT',(-1.5,-.2,2.6),130,'#ffd9a0',.15,(-.62,1.35,1.4),22,.6); K=light('SPOT',(.9,-1.7,1.9),120,'#ffd0a0',.2,(0,0,1.4),36,.5); BL=light('AREA',(1.1,1.0,1.9),32,'#7f9dff',.6,(0,-.05,1.4)); H,fold=bighand3('c_u3s','#5d5a48',(.04,.10),1.1); H.scale=(.92,)*3; nolight(BL,H); TH=A('last',86.35); EY=None; SH=TIM('old',line=.0002); pupshadow('#040408')(SH.root); SH.root.location=(.42,.72,0); EY=[sph(.017,(q*.060,-.205,.245),emat('#ffb84a',5),SH.head,seg=10) for q in(-1,1)]; c=Cam(36)
    def u(t,k):
        a=ss(t,TH,TH+.30); w=ss(t,TH+.34,TH+.62); st=ss(t,.32,.40); m.live(t,(mix(mix(0,.45,st),.78,w),mix(0,.42,w)),-.05-.08*w,k=.30,blink=False,brow=.5+.9*w,yaw=.05*st,roll=0,pitch=0,dz=-.014*math.exp(-max(0,t-TH-.28)*8)*(t>TH+.28)); m.face(smile=-.7,open=.14+.10*w,w=.55); m.L=V((-.27,-.05,.74)); m.R=V((.27,-.05,.74)); m.solve(); hide(H,t<TH-.10); hide(SH.root,t<TH-.4); z_=ss(t,TH+.72,TH+.84)*(1-.9*(TH+1.02<t<TH+1.10)); [(hide(o,z_<.05),setattr(o,'scale',(1.25,.5,max(.05,.8*z_)))) for o in EY]; H.location=(mix(.56,.25,a),mix(.95,.36,a),mix(1.60,1.285,a)); H.rotation_euler=(-pi/2+mix(.35,.16,a),0,mix(-.5,-.16,a)); fold(mix(.02,.42,ss(t,TH+.18,TH+.42)),mix(.05,.75,ss(t,TH+.18,TH+.45))); SH.root.location=(.40,mix(1.9,.80,ss(t,.2,1.2)),.02); SH.live(t,(0,0),.2,k=.2,side=-.06*math.sin(t*3)); K.data.energy=120*(1-.45*max(0,nz(t*9))*(t>.3)); g=ss(k)*.35+.65*glide(k); c.look((-.16+.20*g,-2.45+.80*g,1.42),(.03+.03*g,0,1.36+.0*g),.03-.03*g)
    return u
