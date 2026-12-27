# Планы серии «Наполеон»
from nk import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
# ================================================================ РУЛЕТКА
ORD=['st','q1','PAw','ca','q2','dr','iv','TIw','ne','st','q2','PAw','ca','q1','dr','iv','CEw','ne','st','q1','PAw','NP','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); tm=TIM('king'); tm.look(0,0,.2); tm.solve(); C['TIw']=group(tm.root); pv=PV(); pv.look(0,0,.2); pv.solve(); C['PAw']=group(pv.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('NP')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()[:2]); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='NP': win=NB(True,True); win.root.parent=g; win.root.location=(-.04,0,.17); win.root.scale=(.96,)*3; spade(g,(.36,.12,.18),(.0,-.05,.5))   # лопата — подсказка
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.02); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.8,-1.7,2.2),0,'#fff0d8',.5,(0,0,1.6))
    GW=[o for o in win.root.parent.children if o.type=='MESH' and GL.name in [m.name for m in o.data.materials if m]]
    for l in LT+[KL]: nolight(l,GW[0])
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
        dm=ss(t,4.17,4.55)
        for l,e,q in zip(LT,E,(.50,.80,.50)): l.data.energy=e*w*(1-(1-q)*dm)
        RL.data.energy=(1-min(1,w))*70 if t<4.17 else 0; KL.data.energy=16*ss(t,4.2,4.7); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        # голова опущена, лица под шляпой не видно; на «Бонапарт» резко поднимает глаза
        y=ss(t,4.35,5.0); z=ss(t,5.10,5.34); e_=math.exp(-max(0,t-5.30)*8)*(t>5.30); tucked(win); win.R=V((.29,-.05,.74+.01*math.sin(t*2)))
        win.live(t,(.03*math.sin(t*1.3),-.35*(1-z)+.05),.52*(1-z)+.10,yaw=.22*(1-y)+.10*z-.08,pitch=.40*(1-z)-.02+.05*e_,k=.3,anger=.25+.55*z,blink=t<5.0,dz=-.012*e_); win.face(smile=-.45+1.0*ss(t,6.05,6.45),w=.95)
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,7.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.85,1.52),z),(-.05,-2.10,1.46),y); tg=mix(mix((0,0,1.52),(0,0,1.44),z),(.0,0,1.38),y); sh_=.014*math.exp(-max(0,t-5.30)*8)*math.sin((t-5.30)*70)*(t>5.30); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1))
    return u
# ================================================================ ОСТРОВ
def seaw(k=1,rough=.14,near=14,far=80,name='sea'):   # вода; вдали рябь гаснет, чтобы не мерцала
    m=water(name,(.03*k,.085*k,.125*k),rough,.5,.6); nt=m.node_tree; cd=nt.nodes.new('ShaderNodeCameraData'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=near; mr.inputs[2].default_value=far; mr.inputs[3].default_value=.6; mr.inputs[4].default_value=.0; nt.links.new(cd.outputs['View Distance'],mr.inputs[0]); b=[n for n in nt.nodes if n.type=='BUMP'][0]; nt.links.new(mr.outputs[0],b.inputs['Strength']); return m
def isl(R=16,h=8):   # скалистый остров: плато с пиками, отвесные берега
    def f(x,y):
        a=math.atan2(y,x); r=math.hypot(x,y); RR=R*(1+.16*nz(math.cos(a)*1.6,math.sin(a)*1.6+3)+.07*nz(math.cos(a)*5,math.sin(a)*5)); q=ss((RR-r)/2.2); return -1.2+q*(1.2+h*(.42+.50*max(0,nz(x*.13+2,y*.13))+.95*math.exp(-((x+3)**2+(y-3)**2)/38)+.5*math.exp(-((x-7)**2+(y-1)**2)/16)))
    return f
@shot
def s_isle():
    sky_grad('#f0c49c','#5b86bd',.95,.0,.5); light('SUN',(0,0,20),3.2,'#ffd6a0',.04,(6,-9,-3)); light('SUN',(0,0,20),.5,'#9ab8ff',.4,(-5,6,-5)); W=seaw(near=20,far=110); floor(500,500,W,(0,100,0),1); F=isl(); hills(44,44,1,(0,0,0),88,'rockb',f=F,uv=.11); CL=cloudp(9,3,60,(14,30),(-60,60),(5,11),'#fff2e0',.95,.6); CR=cloudp(3,8,-2,(8.6,10.5),(-10,10),(2.2,4),'#fff2e0',.95,.5)
    SH=[(ship(None,(0,0,0),0,.34),a,r) for a,r in((-1.86,23.5),(-1.36,26.5),(-.45,25))]; gg=[gull(1.0),gull(.8)]; f,uf=flagmast(None,(1.0,-6.0,F(1.0,-6.0)-.2),3.2,'ujack',fw=2.0,fh=1.2); HS=group(longwood(porch=False)); ginst(HS,(-2.2,-6.6,F(-2.2,-6.6)-.25),(0,0,.0),.22); foam=[]; M=emat('#eef6ff',.9,.55,tex='puff',alphatex=True)
    for i in range(46): a=-pi+pi*i/45; r=16.0*(1+.16*nz(math.cos(a)*1.6,math.sin(a)*1.6+3)+.07*nz(math.cos(a)*5,math.sin(a)*5)); o=plane(2.8,1.5,(r*math.cos(a),r*math.sin(a),.10),M,(-pi/2,0,a+pi/2)); o.visible_shadow=False; foam.append((o,i))
    c=Cam(34)
    def u(t,k):
        W.node_tree.nodes['MV'].inputs['Location'].default_value=(t*.5,t*.8,0); CL(t,1.2); CR(t,-1.0); uf(t)
        for g,a,r in SH: b=a+.045*t; g.location=(r*math.cos(b),r*math.sin(b),-.15+.05*math.sin(t*2+a)); g.rotation_euler=(.03*math.sin(t*1.8+a),.04*math.sin(t*1.5+a),b+pi)
        for o,i in foam: q=1+.18*math.sin(t*3+i*1.7); o.scale=(q,1,q*1.1)
        for i,(g,ug) in enumerate(gg): ug(t,2.4,i*2); g.location=(-3.4+3.2*t+i*1.1,-33+5*t+i*1.5,9.2+.4*math.sin(t*2+i)-i*1.2); g.rotation_euler=(0,0,-2.3)
        q=glide(k); c.look((-7+8*q,-47+9*q,10.5+1.6*q),(0,0,4.6-.4*q),.03-.05*q)
    return u
def cliffbg(y=9,zs=-14):   # море и небо за краем плато
    W=seaw(); floor(500,420,W,(0,y+215,zs),1); return W
def plateau(d=16,tex='grass',y1=7,w=60):
    floor(w,d,mat(tex=tex,rough=1,bump=.3),(0,y1-d/2,0),.35); IK(box((w,3,14),(0,y1+1.2,-7.05),mat(tex='rockb',rough=1,bump=.4),.1,uv=.15),.02)
@shot
def s_sold():
    dayk(sun=(6,8,-3.6)); plateau(); W=cliffbg(); land(hf=ridges(3,30,8,-14),loc=(-40,60,0),w=90); P=[RC(i,hands=('hold','relax')) for i in range(5)]; MK=[musket() for _ in P]; yw=-.55; dx,dy=.80,.42; [(setattr(p.root,'location',(-.5+dx*i,dy*i,0)),setattr(p.root,'rotation_euler',(0,0,yw))) for i,p in enumerate(P)]
    Q=[RC(i) for i in range(3)]; 
    for p in Q: m=musket(); p.live(1,(0,0),.1); shoulderarms(p,m); p.solve(); m.parent=p.root; m.location=(.255,-.13,.80); m.rotation_euler=(.10,.02,0)
    G=[group(p.root) for p in Q]; [ginst(G[(i+r)%3],(-.5+dx*i-.75*r*math.sin(-yw),dy*i+.95*r,0),(0,0,yw)) for r in(1,2,3) for i in range(-1,14)]; [ginst(G[i%3],(-.5+dx*i,dy*i,0),(0,0,yw)) for i in range(5,15)]; f,uf=flagmast(None,(1.6,5.2,0),6.4,'ujack',fw=2.4,fh=1.4); c=Cam(36); T1,T2=A('sold',8.55),A('sold',9.08)
    def u(t,k):
        W.node_tree.nodes['MV'].inputs['Location'].default_value=(t*.5,t*.8,0); uf(t)
        for i,(p,m) in enumerate(zip(P,MK)):
            a=ss(t,T1+.035*i,T1+.17+.035*i); b=ss(t,T2+.03*i,T2+.14+.03*i); e=.018*math.exp(-max(0,t-T2-.14-.03*i)*9)*(t>T2+.14+.03*i); p.live(t,(.10,0),.10,k=.2,pitch=-.06*b,yaw=.25,anger=.5,dz=-e); p.face(smile=-.5)
            # ружьё: к ноге -> на плечо
            sh=ss(t,T1+.035*i,T2+.10+.03*i); m.rotation_mode='XYZ'; R=Matrix.Rotation(yw,3,'Z'); lz=.02+.80*sh+.12*math.sin(sh*pi); q=R@V((.34-.085*sh,-.16+.02*sh,0)); m.location=V(p.root.location)+q+V((0,0,lz-e)); m.rotation_euler=(.03+.07*sh,.02,yw); p.R=V((.30-.05*sh,-.17,.92-.10*sh+.10*math.sin(sh*pi))); p.eh=[V((-.5,.6,-.4)),V((.8,.6,-.4))]; p.L=V((-.27+.30*math.sin(sh*pi),-.06-.20*math.sin(sh*pi),.72+.30*math.sin(sh*pi))); p.solve()
        q=glide(k); c.look((-1.55+.85*q,-2.35+.35*q,1.50+.05*q),(1.0+.7*q,1.0,1.42),-.03+.03*q)
    return u
@shot
def s_guns():
    dayk(sun=(6,6,-3.4),c='#ffd8a0'); plateau(tex='soil',y1=2.6); W=cliffbg(3); G=group(cannon()); yw=pi-.0; [ginst(G,(-1.55+1.75*i,.75,0),(0,0,yw)) for i in range(1,9)]; g0=cannon(None,(-1.55,.75,0),yw); [balls(None,(-.70+1.75*i,-.75,0),.10) for i in range(6)]; P=[RC(1,hands=('hold','relax')),RC(2)]; P[0].root.location=(-1.05,-.65,0); P[0].root.rotation_euler=(0,0,pi-.6); P[1].root.location=(1.0,-.75,0); P[1].root.rotation_euler=(0,0,pi-.2); land(hf=lambda x,y:ridges(2,0,9,-.6)(x,-y-14),loc=(0,-45,0)); LP=group(longwood()); ginst(LP,(6,-16,0),(0,0,pi-.3)); light('AREA',(-4,4,4),120,'#ffe0b0',1.5,(-.5,.5,.9)); lk=empty(); IK(cyl(.012,.9,(0,0,.2),mat('#6a4a2a'),lk,seg=8),.003); EM=sph(.022,(0,0,.66),emat('#ff8a30',14),lk)
    T1=A('guns',9.94); fl=empty((0,0,-9)); fl.rotation_euler=(0,0,-3*pi/4); [prism([((r1 if j%2==0 else r0)*(1+.22*math.sin(j*2.3+i))*math.cos(pi*j/9),(r1 if j%2==0 else r0)*(1+.22*math.sin(j*2.3+i))*math.sin(pi*j/9)) for j in range(18)],.01,emat(cc,kk),fl,(0,-.05*i,0)) for i,(r0,r1,cc,kk) in enumerate(((.46,.92,'#ff4a08',1.1),(.32,.64,'#ffa018',1.7),(.18,.36,'#fff0b8',4.0)))]; FL=light('POINT',(-1.55,2.4,1.1),0,'#ffc070',.2); SM=dcloud(12,1.7,4,'#fff4e0',.55,1.3); SV=ship(None,(9,95,-14),.9,1.2); CL=cloudp(6,5,120,(4,26),(-50,50),(8,14),'#fff2e0',.95,.55); c=Cam(35)
    def u(t,k):
        W.node_tree.nodes['MV'].inputs['Location'].default_value=(t*.5,t*.8,0); CL(t); d=t-T1; r=(.42*eo(d,0,.09)*(1-.85*ss(d,.12,.75))) if d>0 else 0; g0.location=(-1.55,.75-r,0); f=math.exp(-d*16) if d>=0 else 0; fl.location=(-1.55,2.12+.4*min(1,d*9),.86) if 0<=d<.15 else (0,0,-9); s_=max(.02,(.50+.42*min(1,d/.035))*(1-ss(d,.05,.15))); fl.scale=(s_,)*3; fl.rotation_euler=(0,d*5,-3*pi/4); FL.data.energy=2600*f; SM(d-.02,(-1.2,2.3,1.0),.55,(1.6,.7,1.1))
        p=P[0]; a=ss(t,-.1,T1-.02); p.live(t,(-.2,-.1),.1,k=.2,lean=.10,yaw=.2,pitch=.08); p.R=V((.05,-.30,1.0)).lerp(V((.10,-.52,.98)),a); p.L=V((-.18,-.20,1.52)) if d>-.1 else V((-.26,-.1,.8)).lerp(V((-.18,-.20,1.52)),ss(t,0,T1-.1)); p.solve(); bpy.context.view_layer.update(); lk.matrix_world=p.arm[1][2].matrix_world@Matrix.Translation((0,0,-.07))@Matrix.Rotation(1.5,4,'X'); lk.scale=(1,)*3
        P[1].live(t,(0,0),.1,k=.3); P[1].R=V((.17,-.17,1.50)); P[1].L=V((-.17,-.17,1.50)); P[1].solve(); q=glide(k); s2=shk(t,T1,.05,7); c.look((-4.15+.55*q,4.55-.15*q,1.75+.10*q+s2),(-.35+.35*q,.55,.98+s2),.03-.05*q)
    return u
def ringset(n=14,R=3.6,men=True):   # пушки кольцом, дула в центр
    G=group(cannon()); [ginst(G,(R*math.cos(a),R*math.sin(a),0),(0,0,a-pi/2+0)) for a in[2*pi*(i+.5)/n for i in range(n)]]; Q=[RC(i) for i in range(3)]
    for p in Q: m=musket(); p.live(1,(0,-.1),.1); shoulderarms(p,m); p.solve(); m.parent=p.root; m.location=(.255,-.13,.80); m.rotation_euler=(.10,.02,0)
    S=[group(p.root) for p in Q]; [ginst(S[(i+r)%3],((R+1.9+.85*r)*math.cos(a),(R+1.9+.85*r)*math.sin(a),0),(0,0,a-pi/2)) for r in range(3) for i,a in enumerate([2*pi*(j+.5*(r%2))/(26+5*r) for j in range(26+5*r)])]
@shot
def s_aim():
    dayk(sun=(5,6,-5)); floor(60,60,mat(tex='soil',rough=1,bump=.3),(0,0,0),.30); ringset(); p=NB(True,True); c=Cam(30)
    def u(t,k): p.live(t,(0,0),.2,k=.2); tucked(p); p.solve(); q=glide(k); a=-1.35+.35*q; c.look((5.2*math.cos(a)*(1-.10*q),5.2*math.sin(a)*(1-.10*q),13.2-2.6*q),(0,.15,.2),.18-.25*q)
    return u
@shot
def s_one():
    dayk(sun=(5,8,-4)); floor(80,80,mat(tex='soil',rough=1,bump=.3),(0,0,0),.30); ringset(14,3.1); land(hf=ridges(5,26,9,-.6),loc=(0,55,0)); p=NB(True,True); light('AREA',(-1.3,-2.0,2.1),26,'#ffe0b8',.7,(0,0,1.3)); c=Cam(36); T1=A('one',12.55); CL=cloudp(5,6,70,(12,26),(-34,34),(7,12),'#fff2e0',.95,.55)
    def u(t,k):
        CL(t); a=ss(t,T1-.10,T1+.10); b=ss(t,.12,.45)-ss(t,.72,1.0); p.live(t,(.75*b,0),.20+.14*a,k=.25,yaw=.30*b,pitch=.03-.04*a,roll=.05*a,brow=.6*a); p.face(smile=-.4+1.3*a,w=.95); tucked(p); p.R=V((.29,-.04,.73)); p.solve(); q=glide(k); c.look((.55-.75*q,-3.35+1.45*q,1.05+.35*q),(0,0,1.22+.12*q),.02-.03*q)
    return u
# ================================================================ ТВОЯ РАБОТА
@shot
def s_you():
    dayk(sun=(5,8,-3.6)); plateau(y1=6); W=cliffbg(7); p=ME(); f,uf=flagmast(None,(1.35,3.6,0),5.2,'ujack',fw=2.4,fh=1.4); Q=[RC(i) for i in range(4)]; MK=[musket() for _ in Q]; light('AREA',(-1.2,-1.8,2.2),24,'#ffe4c0',.6,(0,0,1.5)); SV=ship(None,(-20,80,-14),1.1,1.1); T1=A('you',18.28); c=Cam(44); CL=cloudp(6,7,120,(2,26),(-46,46),(8,14),'#fff2e0',.95,.55)
    def u(t,k):
        W.node_tree.nodes['MV'].inputs['Location'].default_value=(t*.5,t*.8,0); CL(t); uf(t)
        for i,(q_,m) in enumerate(zip(Q,MK)): b=patrol(q_,t+.02*i,3.0-.95*i+.0+1.2,-6,2.6,2.0); q_.live(t,(0,0),.1,k=.1,dz=b); shoulderarms(q_,m); q_.L=V((-.25,-.04+.18*math.sin(t*2.0*2*pi),.80)); q_.solve()
        a=ss(t,T1-.16,T1); e=.03*math.exp(-max(0,t-T1)*10)*math.sin(max(0,t-T1)*44)*(t>T1); p.live(t,(0,.02),.06,k=.25,pitch=-.06*a,brow=.35*a,dz=.012*a); p.face(smile=.3+.4*a); p.R=V((.27,-.05,.73)); p.L=V((-.27,-.05,.73)).lerp(V((-.175,-.165,1.545+e)),a); p.eh=[V((-1,.25,-.25)),V((.5,.6,-.4))]; p.hr[0]=(0,0,0); p.solve(); q=glide(k); s2=shk(t,T1,.006,9); c.look((-.52+.62*q,-2.15+.40*q,1.42+.03*q+s2),(.02,0,1.46+.05*q),.03-.04*q)
    return u
@shot
def s_job():   # через окно: настоящий император пишет ПРАВОЙ рукой
    dayk(.9,sun=(4,7,-4)); W=Win(1.30,1.62,.84,None,W=(5,3.8),sash=False); W.set(2.45,2.5); study0(); wdesk((0,.98,0),1.25,.62); p=NB(hands=('hold','relax')); p.root.location=(.02,1.62,0); seated(p); chair((.02,1.70,0),0); PG=Page('nb_let',.30,(-.06,.90,.768),-pi/2+.02); Q=quill(None,.34); C=candle(None,(.44,1.05,.93),.17,15); inkwell(None,(-.42,1.05,.76)); light('AREA',(-.7,.20,2.2),26,'#ffe6c4',.7,(0,1.5,1.2)); light('AREA',(1.3,2.0,2.6),14,'#ffb870',.7,(0,2.8,1.6)); T1=A('job',20.02); c=Cam(38)
    def u(t,k):
        a=ss(t,T1,T1+.16); w=1-a; p.live(t,(.10*a,-.55*w),.20*w+.10,k=.2,yaw=.12*a,pitch=.32*w,lean=.10,anger=.3+.5*a); p.face(smile=-.45); p.R=V((.24,-.40,.99)); wt=min(t,T1); tip=V((-.16+.055*((wt*2.2)%1)+.010*math.sin(wt*31),.90+.012*math.sin(wt*23)-.02*math.floor(wt*2.2),.772+.004*max(0,math.sin(wt*31)))); writer(p,0,Q,tip+V((0,0,.03*a)),t); flick(C[1],C[2],t,15)
        q=glide(k); c.look((-.52+.24*q,-2.25+.55*q,1.92-.08*q),(.06,1.2,1.24+.02*q),-.02+.03*q)
    return u
@shot
def s_eyes():   # изнутри: ты прилип носом к стеклу
    dayk(1.0,sun=(-3,-8,-5)); W=Win(1.30,1.62,.84,None,W=(5,3.8),sash='one'); W.set(2.5,2.5); floor(60,60,mat(tex='grass',rough=1),(0,-30,0),.4); land(hf=lambda x,y:ridges(2,-90,9,-.6)(x,-y) if 0 else -.6+max(0,(-y-28)/20)*9*(.55+.75*nz(x*.05,y*.02)+.3*nz(x*.14,y*.05)),loc=(0,-55,0)); p=ME(yaw=pi,hands=('flat','flat')); FG=[disc(1,(0,.085,0),emat('#f4faff',.75,.7,tex='puff',alphatex=True).copy()) for _ in range(2)]; [setattr(o,'visible_shadow',False) for o in FG]; light('AREA',(-.5,1.3,2.1),13,'#ffe0b8',.6,(0,-.3,1.5)); light('AREA',(1.4,-1.6,2.6),40,'#fff0d8',.8,(0,-.3,1.6)); c=Cam(34); T1=A('eyes',20.62); T2=A('eyes',21.16)
    p.nose.scale=(1.25,.55,1.05)
    def u(t,k):
        a=back(t,-.02,.20,1.6); b=ss(t,T2-.06,T2+.06); lx=.85*math.sin(cl((t-.28)/.50)*2*pi)*(t>.28)*(t<T2) ; p.root.location=(0,-.36+.21*a-.0,-.04); p.live(t,(-lx,-.10*b),.02,k=.12,blink=False,brow=1.0,lean=.03); p.face(smile=.15,open=.25+.10*math.sin(t*9),w=.8); [wh(p,i,(s*.42,.045,1.36+.02*math.sin(t*3+i))) for i,s in((0,1),(1,-1))]; p.hr=[(-1.2,0,0),(-1.2,0,0)]; p.eh=[V((-1,.3,-.8)),V((1,.3,-.8))]; p.solve()
        for i,o in enumerate(FG): q=((t+.35*i)%.7)/.7; o.location=(.02*(i*2-1),.083,1.34+.03*i); s=.05+.17*eo(q); o.scale=(s,1,s*.8); o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=.75*ss(q,0,.2)*(1-ss(q,.45,1))
        q=glide(k); c.look((.24-.22*q,1.55-.42*q,1.62),(0,-.1,1.60),-.04+.04*q)
    return u
@shot
def s_slam():   # император захлопывает ставни
    dayk(.95,sun=(4,8,-4)); W=Win(1.30,1.62,.84,None,W=(6,4.2),sash=False); study0(); p=NB(hands=('hold','hold')); p.root.location=(0,.62,.10); y=ME(yaw=pi); floor(30,30,mat(tex='grass',rough=1),(0,-14,-.02),.4); light('AREA',(-1.4,-2.2,2.6),44,'#ffe6c4',.8,(0,.4,1.4)); light('AREA',(0,1.9,2.6),16,'#ffb870',.7,(0,.6,1.5)); DU=dcloud(9,.9,5,'#e8d8b8',.55,1.0); T1=A('slam',22.24); c=Cam(37)
    def u(t,k):
        a=ei(t,T1-.30,T1); q0=ss(t,.0,.22); e=.10*math.exp(-max(0,t-T1)*13)*abs(math.sin(max(0,t-T1)*34))*(t>T1); th=2.35*(1-a)+e; W.set(th,th*.96); W.g.rotation_euler=(0,0,0); p.live(t,(0,-.05),.16,k=.15,anger=.95,lean=.20*q0*(1-a)+.02,pitch=-.05); p.face(smile=-.8); hide(p.root,t>T1+.05)
        for i,(h,sd) in enumerate(W.L): r=.52*(1-.15*a); X=h.location.x+sd*r*math.cos(th); Y=h.location.y-r*math.sin(th); X=cl(X,-.50,.50); wh(p,i,(X,max(Y,-.02),1.62))
        p.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; p.solve(); j=ss(t,T1-.02,T1+.12)-.55*ss(t,T1+.16,T1+.42); y.root.location=(.44,-1.02-.34*j,0); y.live(t,(0,0),k=.3,lean=-.16*j,pitch=-.10*j,dz=.035*math.sin(cl((t-T1)/.22)*pi)); y.L=V((-.36,-.22-.05*j,.95+.30*j)); y.R=V((.36,-.22-.05*j,.95+.30*j)); y.solve(); DU(t-T1,(0,-.18,1.55),.9,(0,-.7,.05)); q=glide(k); s2=shk(t,T1,.030,8); c.look((-.62+.18*q,-3.05+.18*q,1.86+s2),(.03,0,1.55+s2),.03-.03*q)
    return u
def napsil(par,s=1,loc=(0,0,0)):   # чёрный силуэт императора (плоский)
    e=empty(loc,par); e.scale=(s,)*3; B=emat('#07060a',1); prism([(-.30,.60),(-.27,.66),(-.15,.79),(0,.85),(.15,.79),(.27,.66),(.30,.60),(.13,.63),(-.13,.63)],.004,B,e); prism([(-.115,.40),(-.12,.64),(.12,.64),(.115,.40),(.05,.36),(-.05,.36)],.004,B,e); prism([(-.27,-.35),(-.30,.10),(-.24,.32),(-.08,.40),(.08,.40),(.24,.32),(.30,.10),(.27,-.35)],.004,B,e); [prism([(s_*.03,-.90),(s_*.03,-.33),(s_*.17,-.33),(s_*.15,-.90)],.004,B,e) for s_ in(-1,1)]; return e
@shot
def s_rulebig():   # труба раздвигается прямо в камеру; в линзе — силуэт, на «из виду» его нет
    sky('#141a2c',.5); box((9,.1,7),(0,3.2,2.5),mat(tex='limew',rough=.95,tint='#3a4668'),0,uv=.3); p=ME(hands=('hold','hold')); g,U=teleof(p,1,1.0); LN=empty((0,-.262,0),g.children[-1] if 0 else [o for o in g.children if o.type=='EMPTY'][1]); disc(.0318,(0,-.0005,0),emat('#f0c890',1.25),LN); obj('gr',mesh([(.0316*math.cos(a),-.001,.0316*math.sin(a)) for a in np_(pi+.27,2*pi-.27,20)],[tuple(range(20))]),emat('#7a8a4a',.9),LN); S=napsil(LN,.022,(0,-.0022,.001)); rim=torus(.0345,.0048,(0,-.004,0),GOLD(.2),LN,(pi/2,0,0),n=40)
    light('AREA',(-1.5,-2.2,2.6),60,'#ffe0b8',.7,(0,0,1.5)); light('AREA',(1.6,-1.2,1.3),26,'#ff5a4a',.6,(0,0,1.4)); light('AREA',(1.2,1.8,2.6),50,'#7fa8ff',.7,(0,0,1.5)); T=[A('rulebig',x) for x in(23.08,23.30,24.12,25.0)]; c=Cam(42)
    def u(t,k):
        e=.5*eo(t,T[0],T[0]+.10)+.5*eo(t,T[1],T[1]+.10); U(e); p.live(t,(.02,0),.05,k=.12,blink=False,pitch=.0,anger=.4); p.face(smile=-.4); squint(p,0); holdT(p,g,e); p.solve(); o=ss(t,T[3],T[3]+.28); S.location=(-.012*(1-ss(t,.2,1.6))+.006*math.sin(t*2.2)*(1-o)+.075*o,-.0022,.0015+.0006*abs(math.sin(t*7))); hide(S,o>.93)
        bpy.context.view_layer.update(); L=LN.matrix_world.translation; d=(LN.matrix_world.to_3x3()@V((0,-1,0))).normalized(); q=ss(t,.10,1.25); z=glide(cl((t-.10)/2.6)); a=V((-.42,-2.45,1.62)); b=L+d*(.34-.10*z)+V((-.030,0,.010)); c.look(a.lerp(b,q),V((.03,-.3,1.50)).lerp(L+V((.004,0,-.022)),q),.05*(1-q)+.02*math.sin(t))
    return u
# ================================================================ ОН НЕ ВЫХОДИТ
@shot
def s_closed():
    sky_grad(*SKY_D,.85,.0,.45); S=light('SUN',(0,0,20),3.0,'#ffe2b4',.03,(7,6,-4)); light('SUN',(0,0,20),.6,'#9ab8ff',.4,(-5,6,-5)); floor(160,120,mat(tex='grass',rough=1,bump=.2),(0,40,0),.4); longwood(); land(hf=ridges(),loc=(0,60,-.1)); f,uf=flagmast(None,(5.6,-1.6,0),6.2,'ujack'); Q=[RC(0),RC(1)]; MK=[musket() for _ in Q]; [(setattr(p.root,'location',(x,-2.7,0))) for p,x in zip(Q,(-1.25,1.25))]; y=ME(yaw=pi,hands=('relax','hold')); y.root.location=(.35,-6.2,0); CL=cloudp(7,9,80,(12,30),(-60,60),(7,13),'#fff2e0',.95,.55); c=Cam(33); W_=empty(); IK(cyl(.045,.014,(0,0,0),GOLD(.2),W_,(pi/2,0,0),seg=20),.003); disc(.036,(0,-.008,0),mat('#f4eee0',emit=.2),W_)
    def u(t,k):
        CL(t,9); uf(t*1.3); a=-1.15+2.3*k; S.rotation_euler=V((-math.sin(a)*8,5,-5.2*math.cos(a*.9))).to_track_quat('-Z','Y').to_euler(); S.data.energy=3.0*(1-.25*abs(a))
        for i,(p,m) in enumerate(zip(Q,MK)): p.live(t*1.2,(0,0),.12,k=.3); shoulderarms(p,m); p.solve()
        y.live(t,(-.3,-.4),k=.3,pitch=.16,yaw=.2); y.L=V((-.30,-.02,.95)); y.eh=[V((-1,.1,-.1)),V((.6,.5,-.4))]; y.R=V((.14,-.30,1.16)); y.stand(ry=-.10,rz=.05*abs(math.sin(t*14))); y.solve(); bpy.context.view_layer.update(); W_.matrix_world=Matrix.Translation(y.arm[1][2].matrix_world@V((0,-.02,-.10)))@Matrix.Rotation(pi,4,'Z'); q=glide(k); c.look((-1.5+1.0*q,-10.9+1.3*q,2.15),(.1,0,1.95),.0)
    return u
@shot
def s_prowl():   # крадёшься вдоль стены
    dayk(sun=(-5,8,-4)); floor(60,40,mat(tex='grass',rough=1,bump=.2),(0,0,0),.4); L=longwood(); L.location=(3.9,.0,0); p=ME(hands=('hold','hold')); T,U=tele(None); U(.15); land(hf=ridges(),loc=(0,60,-.1)); [leafb(None,(-2.9+1.35*i,-.62,.22),.34+.05*(i%2),i+3,'leafg',(1.15,.8,.9)) for i in range(5)]; c=Cam(38)
    def u(t,k):
        ph=t*2.3; b=p.walk(ph,.22,False); x=1.15-2.05*glide(k); p.root.location=(x,-1.25,-.05); p.root.rotation_euler=(0,0,-pi/2); up=.5+.5*math.sin(ph*4*pi); p.stand(ly=p.legs[0][2].location.y+.03,lz=p.legs[0][2].location.z*1.9,ry=p.legs[1][2].location.y+.03,rz=p.legs[1][2].location.z*1.9,hip=.66+.02*up); p.live(t,(.5*math.sin(t*7),0),.02,k=.2,blink=False,lean=.34,pitch=-.30,yaw=.25*math.sin(t*6.5),dz=-.10+.02*up,brow=.6); p.face(smile=.1,w=.7); p.L=V((-.10,-.34,1.08)); p.R=V((.10,-.40,1.12)); legs(p); p.solve(); bpy.context.view_layer.update(); a=p.arm[0][2].matrix_world@V((0,0,-.07)); bb=p.arm[1][2].matrix_world@V((0,0,-.07)); T.location=a; T.rotation_euler=(-.25,0,-pi/2); q=glide(k); c.look((-.05-1.25*q,-4.7+.25*q,1.12),(x-.28,-1.0,1.10),-.02+.02*q)
    return u
@shot
def s_bush():   # куст с кивером, а рядом — второй такой же
    dayk(sun=(5,8,-4)); floor(60,40,mat(tex='grass',rough=1,bump=.2),(0,0,0),.4); land(hf=ridges(4),loc=(0,60,-.1)); L=longwood(); L.location=(-1.5,9,0); P=[ME(hands=('hold','hold')),RC(3,hands=('hold','hold'))]; TT=[teleof(p,s) for p,s in zip(P,(1,-1))]; [U(1) for T,U in TT]; X=(-.34,.52); B=[]
    for i,(x,y_,r) in enumerate(((-.34,-.38,.62),(.52,-.30,.55),(-1.05,-.05,.55),(1.25,.0,.60),(.10,-.72,.42),(-.8,-.75,.36),(.9,-.80,.38))): B.append((leafb(None,(x,y_,r*.62),r,i+11,'leafg',(1.1,.8,.95)),i))
    tw=[leafb(p.head,(.03*s,-.02,.64),.10,31+s,'leafg',(1.5,1,.7),.004) for p,s in zip(P,(1,2))]; light('AREA',(-1.3,-2.6,2.4),34,'#ffe6c4',.7,(0,0,1.2)); T1,T2=.10,A('bush',28.44); c=Cam(41)
    def u(t,k):
        for i,(p,t0) in enumerate(zip(P,(T1,T2))):
            a=back(t,t0,t0+.20,2.0); z=-1.02+.40*a+.0; p.root.location=(X[i],.02,z+.13); y=(.30*math.sin((t-t0)*8.5) if i==0 else -.35+.30*ss(t,T2+.22,T2+.36)); p.live(t,(0,0),.05,k=.05,yaw=y,blink=False); squint(p,1-0 if i else 0); s=(1,-1)[i]; p.R=V((.13,-.28,1.46)); p.L=V((-.13,-.28,1.46)); p.eh=[V((-.8,.2,-.7)),V((.8,.2,-.7))]; p.face(smile=.0); p.solve()
        for o,i in B: j=[math.exp(-max(0,t-t0)*7)*math.sin(max(0,t-t0)*36)*(t>t0) for t0 in(T1,T2)]; o.rotation_euler=(0,.05*math.sin(t*3+i)+.10*(j[0] if i in(0,2,4,5) else j[1]),0)
        q=glide(k); c.look((.05+.10*q,-3.0+.25*q,1.05),(.08,0,.98),.02-.03*q)
    return u
# ================================================================ САДОВНИК И ШЛЯПА
def gbase(k=1): floor(60,50,mat(tex='grass',rough=1,bump=.2),(0,0,0),.4); land(hf=ridges(6),loc=(0,60,-.1))
@shot
def s_gard():
    dayk(.95,sun=(7,3,-2.6),c='#ffd296',sk=('#f2cfa0','#7a9ac4')); gbase(); L=longwood(hatw=3); L.location=(-2.2,8.5,0); garden(((-.75,2.6,.95),(-2.6,2.8,2.1),(-2.6,2.8,3.2))); bed_soil(-1.9,1.2,-.35); g=GD(); g.root.location=(.42,.05,0); g.root.rotation_euler=(0,0,-.35); S=spade(); y=ME(); m=sph(.09,(0,0,-2),mat(tex='soil',rough=1),None,(1.2,1,.7)); IK(m,.005); light('AREA',(-1.8,-2.6,2.6),44,'#ffe2b8',.8,(0,0,1.2)); T1,T2=A('gard',29.30),A('gard',30.05); c=Cam(35)
    def u(t,k):
        d=max(ei(t,T1-.18,T1)*(1-ss(t,T1+.18,T1+.52)),0)+0; up=ss(t,T1+.18,T1+.52)*(1-ss(t,T1+.95,T1+1.15)); g.live(t,(0,-.7),.22,k=.25,pitch=.16+.08*d,yaw=.10,lean=.10+.06*d,dz=-.03*d); tucked(g); w=V((.62,-.34,.0)); z=.18-.20*d+.26*up; S.location=(w.x,w.y,z); S.rotation_euler=(.16-.5*up,.06,-.35); bpy.context.view_layer.update(); wh(g,1,S.matrix_world@V((0,-.01,1.13))); g.eh[1]=V((1,.1,-.2)); g.solve(); m.location=S.matrix_world@V((0,-.04,.16)) if t>T1+.10 and t<T1+1.0 else ((.45+.5*(t-T1-1.0),-.75,.10) if t>T1 else (0,0,-2))
        q=ss(t,.0,.95); ph=min(t,.95)*2.0; b=y.walk(ph,.26,False)*(1-q*.999); y.root.location=(-1.62+.86*q,-.42+.12*q,0); y.root.rotation_euler=(0,0,1.15-.35*q); 
        if t>.75: y.stand(ly=y.legs[0][2].location.y*(1-ss(t,.75,.98)),ry=y.legs[1][2].location.y*(1-ss(t,.75,.98)))
        y.live(t,(.4,0),k=.3,yaw=.30*q,dz=b); y.L=V((-.24,-.08-.10*math.sin(ph*2*pi)*(1-q),.80)); y.R=V((.24,-.08+.10*math.sin(ph*2*pi)*(1-q),.80)); y.solve(); q=glide(k); c.look((.10+.45*q,-3.75+.35*q,1.50),(-.10+.15*q,.1,1.10),-.02+.04*q)
    return u
@shot
def s_ask():
    dayk(.95,sun=(4,7,-3),c='#ffd296',sk=('#f2cfa0','#7a9ac4')); gbase(); garden(((-3,3,2.2),(-3,3,3.4))); y=ME(); g=GD(tk=False); g.root.location=(.50,-1.02,-.03); g.root.rotation_euler=(0,0,pi+.25); light('AREA',(1.3,-1.9,2.3),26,'#ffe2b8',.6,(0,0,1.5)); T1,T2=A('ask',30.98),A('ask',31.69); c=Cam(46)
    def u(t,k): o=talk(t,T1,T2,3.6); a=ss(t,.0,.2); y.live(t,(.55,-.05),.0,k=.25,brow=.9,yaw=.16,pitch=-.04-.03*a,roll=.05*a,lean=.06*a); y.face(smile=.15,open=o,w=.85); y.R=V((.36,-.24,1.16+.05*math.sin(t*9))); y.eh[1]=V((.8,.1,-.7)); y.hr[1]=(-1.5,0,-.6); y.solve(); g.live(t,(0,0),k=.2,pitch=.10); g.solve(); q=glide(k); c.look((-.28+.10*q,-1.95+.16*q,1.55),(.06,0,1.53),-.03+.04*q)
    return u
@shot
def s_nod():   # садовник молчит и кивает на окно; за ним — дом и шляпа в окне
    dayk(.95,sun=(6,4,-3),c='#ffd296',sk=('#f2cfa0','#7a9ac4')); gbase(); L=longwood(hatw=4,k=1.9); L.location=(-3.6,6.4,-.15); garden(((.5,4.2,2.6),(-4,-.6,2.6))); g=GD(); S=spade(None,(.40,-.10,0),(.0,-.04,-.1)); light('AREA',(-1.3,-1.9,2.0),26,'#ffe2b8',.6,(0,0,1.35)); T1=A('nod',32.86); c=Cam(42)
    def u(t,k):
        a=back(t,T1-.05,T1+.24,1.2); n=.16*math.sin(cl((t-T1-.24)/.20)*pi)*(t>T1+.24); b=ss(t,.10,.30); g.live(t,(.55*a,-.25+.25*a),.34-.10*a,k=.2,yaw=.62*a,pitch=.20-.16*a-n+.05*b,roll=.10*a,blink=t<T1); g.face(smile=-.45+.75*ss(t,T1+.7,T1+1.0),w=.85); tucked(g); wh(g,1,(.40,-.13,1.10)); g.eh[1]=V((1,.2,-.2)); g.solve(); q=ss(t,T1+.05,T1+.85); z=glide(k); c.look((-.10+.26*q,-1.85-.35*q+.10*z,1.36+.06*q),(.03+.44*q,.2*q,1.36+.10*q),.02-.04*z)
    return u
def telecam(c,t,k,p=(0,-6.3,1.62),q=(0,.5,1.52),z0=0,z1=.55): e=glide(k); c.look((p[0]+.05*math.sin(t*1.3),p[1]+z0+(z1-z0)*e,p[2]+.02*math.sin(t*1.7)),(q[0]+.020*math.sin(t*1.9+1),q[1],q[2]+.016*math.sin(t*2.3)),.012*math.sin(t*1.5))
@shot
def s_mon():
    dayk(1.25,sun=(4,6,-4)); W,D=hatwin(); floor(30,20,mat(tex='grass',rough=1),(0,-10,0),.4); [leafb(None,(x,-.45,.25),.42,i+5,'leafg',(1.2,.8,.9)) for i,x in enumerate((-1.7,-1.0,1.1,1.8))]; c=Cam(66); T1=A('mon',35.10); fl=[flower(None,(-.5+.25*i,-.62,0),('#d84a3a','#e8a83a')[i%2],.62+.1*(i%3),i) for i in range(5)]
    def u(t,k): telecam(c,t,k,z0=0,z1=.35+1.3*0); [setattr(f,'rotation_euler',(0,.06*math.sin(t*2.6+i),0)) for i,f in enumerate(fl)]; q=back(t,T1-.10,T1+.10,1.2); c.o.data.lens=66+30*q if hasattr(c,'o') else 66
    return u
def macroj(col='#3a2a22'):   # журнал донесений крупно
    sky('#100a0c',.35); fast(2,1,4); box((3,3,.1),(0,.3,-.055),mat(tex='wood_desk',rough=.4,bump=.12,tint='#8a5c40'),0,uv=.9); L1=light('AREA',(-.8,-.9,1.2),18,'#ffd09a',.35,(0,-.1,0)); L2=light('AREA',(1.1,.5,.8),8,'#8fb4ff',.5,(0,0,0)); inkwell(None,(.52,.34,0),1.3); return L1,L2
def writ(P,tl,t,a,b,h,w=0,shake=0,lift=.10):   # рука ведёт строку tl от a до b, потом отрывается
    k=cl((t-a)/(b-a)); tl.u(k); tip=tl.tip(k,t) if a<=t<=b else tl.tip(k,0); e=ss(t,b,b+.18); e0=1-ss(t,a-.16,a); tip=V(tip)+V((.05*e-.02*e0,-.06*e-.05*e0,(lift*e+.07*e0))); tip+=V((shake*math.sin(t*47),shake*.6*math.sin(t*61),0)); h.u(tip)
@shot
def s_wr1():
    L=macroj(); PG=Page('jr_b',.90,(0,.02,.001),-pi/2); K=TLine('tl_v1',.50,PG.g,(-.05,0,.13)); D=TLine('tl_mon',.34,PG.g,(-.20,0,.27)); D.u(1); h=HandQ('c_ofs','skin_b2',1.25); c=Cam(44); a,b=A('wr1',36.12),A('wr1',36.72)
    def u(t,k): writ(PG,K,t,a,b,h); q=glide(k); c.look((-.14+.10*q,-.74+.04*q,1.00-.10*q),(-.07+.03*q,.12,0),.05-.05*q)
    return u
@shot
def s_wr2():
    L=macroj(); PG=Page('jr_b',.90,(0,.18,.001),-pi/2); K0=TLine('tl_v1',.50,PG.g,(-.05,0,.13)); K0.u(1); D0=TLine('tl_mon',.34,PG.g,(-.20,0,.27)); D0.u(1); D=TLine('tl_tue',.30,PG.g,(-.20,0,-.03)); D.u(1); K=TLine('tl_v2',.50,PG.g,(-.05,0,-.17)); h=HandQ('c_ofs','skin_b2',1.25); c=Cam(44); a,b=A('wr2',38.44),A('wr2',38.82)
    def u(t,k): writ(PG,K,t,a,b,h); q=glide(k); c.look((.04-.08*q,-.74+.04*q,.98-.08*q),(-.05-.02*q,.10,0),-.05+.04*q)
    return u
@shot
def s_tue():   # та же шляпа, тот же наклон, дождь
    sky_grad('#a4b2c6','#62748e',1.25,.0,.5); light('SUN',(0,0,20),1.5,'#c8d8f0',.5,(3,6,-6)); W,D=hatwin(); floor(30,20,mat(tex='grass',rough=.6,tint='#9ab0a8'),(0,-10,0),.4); [leafb(None,(x,-.45,.25),.42,i+5,'leafd',(1.2,.8,.9)) for i,x in enumerate((-1.7,-1.0,1.1,1.8))]; DR=[IK(sph(.012,(0,0,-1),mat('#cfe2f4',rough=.05,spec=1,emit=.2),None,(.7,.7,1.7),8),.002) for _ in range(14)]; c=Cam(66); T1=A('tue',37.86)
    def u(t,k):
        telecam(c,t,k); q=back(t,T1-.08,T1+.10,1.2); c.o.data.lens=66+30*q if hasattr(c,'o') else 66
        for i,o in enumerate(DR): f=((t*1.5+i*.37)%1); x=-.66+1.32*((i*.618)%1); o.location=(x,-.13,2.42-3.2*f*f-.02)
    return u
@shot
def s_wed():
    sky_grad('#d8dce0','#a4b0c0',.95,.0,.5); light('SUN',(0,0,20),1.6,'#fff0d8',.3,(-5,6,-4)); W,D=hatwin(); floor(30,20,mat(tex='grass',rough=1),(0,-10,0),.4); [leafb(None,(x,-.45,.25),.42,i+5,'leafg',(1.2,.8,.9)) for i,x in enumerate((-1.7,-1.0,1.1,1.8))]; b=bird(None,1.7); b[0].location=(1.55,-.95,1.05); IK(tube([(1.05,-.9,.95),(1.6,-.95,1.05),(2.2,-.9,1.25)],.03,mat('#5a4636',rough=1),smooth=True),.006); [leafb(None,(1.9+.2*i,-.92,1.25+.12*i),.16,i+31,'leafg',(1.4,.7,.7)) for i in range(2)]; c=Cam(66); T1=A('wed',39.84)
    def u(t,k): telecam(c,t,k); q=back(t,T1-.08,T1+.10,1.2); c.o.data.lens=66+30*q if hasattr(c,'o') else 66; b[0].rotation_euler=(0,0,-.9+.5*math.sin(math.floor(t*4)*2.1)); b[1].rotation_euler=(.12*math.sin(t*9),0,0)
    return u
@shot
def s_bird():
    sky_grad('#d8dce0','#a4b0c0',.95,.0,.5); light('SUN',(0,0,20),1.8,'#fff0d8',.3,(-5,6,-4)); W,D=hatwin(); W.set(2.75,2.75); g,b,h,Wi=bird(None,1.55); PO=IK(sph(.020,(0,0,-2),mat('#f6f4ea',rough=.4),None,(1.5,.5,1.0),12),.003); PO2=IK(tube([(0,0,0),(0,-.012,-.03),(0,-.02,-.075)],.0065,mat('#f6f4ea',rough=.4),None,smooth=True),.002); PO2.location=(0,0,-2); T1=A('bird',41.12); T2=A('bird',41.86); top=V((.04,.60,1.852)); light('AREA',(-.8,-1.4,2.8),16,'#fff0d8',.6,(0,.4,1.7)); c=Cam(52)
    def u(t,k):
        q=eo(t,T1-.62,T1); p=V((1.5,-1.9,2.5)).lerp(top,q)+V((0,0,.16*math.sin(q*pi))); g.location=p; fl=t<T1+.05; e=math.exp(-max(0,t-T1)*9)*math.sin(max(0,t-T1)*30)*(t>T1); g.scale=(1.55*(1+.10*e),1.55*(1+.10*e),1.55*(1-.16*e)); yw=-2.4*(1-q)+pi*q-.0; hp=ss(t,T1+.10,T1+.24); g.rotation_euler=(0,0,yw if fl else pi*(1-hp)+.55*hp); g.location=p+V((0,0,.07*math.sin(hp*pi)*(not fl)))
        for i,(a,s) in enumerate(zip(Wi,(-1,1))): f=(.9+.9*math.sin(t*46))*(1-ss(t,T1-.02,T1+.08)); a.rotation_euler=(0,-s*f,0); a.scale=(1,1+.3*(f>.05),1+1.3*(f>.02)*(1-ss(t,T1-.02,T1+.08)))
        pk=sum(math.sin(cl((t-x)/.13)*pi) for x in(T1+.30,T1+.46)); b.rotation_euler=(.95*pk-.35*math.sin(cl((t-T2+.10)/.22)*pi),0,0); h.rotation_euler=(.3*pk,0,.7*math.sin(math.floor(t*6)*1.9)*(t>T1+.62)); d=cl((t-T2)/.10); PO.location=(top.x-.03,.49-.02*d,1.90-.09*d*d) if t>T2 else (0,0,-2); PO2.location=(top.x-.03,.475,1.80) if t>T2+.10 else (0,0,-2); PO2.scale=(1,1,ss(t,T2+.10,T2+.40))
        q=glide(k); c.look((.18-.14*q,-1.95+.55*q,1.88+.02*q),(.0,.5,1.66+.05*q),.02-.03*q)
    return u
HOLE=(1,.30,.62,.030)
@shot
def s_near():
    dayk(.95,sun=(5,7,-4)); W=Win(1.24,1.52,.86,HOLE,W=(9,4.6)); floor(30,20,mat(tex='grass',rough=1),(0,-10,0),.4); [leafb(None,(x,-.45,.25),.42,i+5,'leafg',(1.2,.8,.9)) for i,x in enumerate((-1.7,1.8,2.5))]; y=ME(yaw=pi); light('AREA',(-1.6,-2.6,2.6),30,'#ffe6c4',.8,(0,0,1.4)); box((1.4,.02,1.6),(0,.33,1.6),emat('#050305',1),0); c=Cam(40)
    def u(t,k):
        q=ss(t,.0,1.12); ph=q*1.4; b=y.walk(ph,.18,False); u_=.5+.5*math.sin(ph*4*pi); f=1-ss(t,1.05,1.2); y.stand(ly=y.legs[0][2].location.y*f,lz=y.legs[0][2].location.z*2*f+.0,ry=y.legs[1][2].location.y*f,rz=y.legs[1][2].location.z*2*f); y.root.location=(-.22,-2.15+1.05*q,0); y.live(t,(0,0),k=.2,lean=.14*q+.06,pitch=.02,yaw=-.45*q,dz=b); legs(y); y.L=V((-.34,-.12,.96+.03*math.sin(t*9))); y.R=V((.34,-.12,.96+.03*math.sin(t*9+1))); y.eh=[V((-1,.2,.1)),V((1,.2,.1))]; y.solve(); z=glide(k); c.look((.95-.15*z,-3.80+.75*z,1.70-.05*z),(.0+.04*z,-.2,1.42+.05*z),-.03+.04*z)
    return u
@shot
def s_hole():
    dayk(.95,sun=(6,7,-2.6)); W=Win(1.24,1.52,.86,HOLE,W=(5,4.6),shut=SH_); box((1.4,.02,1.6),(0,.20,1.6),emat('#050305',1),0); H=W.hole; light('AREA',(-.9,-1.2,2.1),10,'#ffe6c4',.4,tuple(H)); hd=mat(tex='skin_b2'); y=armprop('point','c_ofs','skin_b2') if 0 else None; c=Cam(46); T1=A('hole',44.16)
    def u(t,k): q=back(t,T1-.14,T1+.12,1.0); z=glide(k); s2=shk(t,T1,.004,9); c.look(H+V((-.30+.16*q+.06*z,-1.05+.62*q+.06*z,.10-.05*q+s2)),H+V((-.10+.10*q,0,.02-.02*q+s2)),.05-.06*z)
    return u
@shot
def s_knife():   # изнутри: он сверлит ставень ножом, потом прикладывает глаз
    sky('#2a241c',.5); W=Win(1.24,1.52,.86,(0,.30,.62,.030),W=(5,4.6),shut=SH_,sash=False); H=W.hole; M=mat(tex='wallst',rough=.95); box((.1,4,4),(-1.75,2.3,2),M,0,uv=.55); p=NB(yaw=0); p.root.location=(H.x-.06,.66,0); KN=knife(None); light('AREA',(.75,1.2,1.9),24,'#ffc080',.4,(H.x,.25,1.45)); light('AREA',(-1.3,1.9,2.2),14,'#8fb4ff',.6,(H.x,.4,1.5)); light('SUN',(0,0,20),2.0,'#fff0d0',.02,(-.6,8,-.7)); g,m=hbeam(tuple(H+V((0,.03,0))),tuple(H+V((.05,2.4,-.22))),.026,.10,1.1,.13,'#fff0c8'); CH=[IK(tube([(.012*math.cos(a),0,.012*math.sin(a)) for a in np_(0,4.2+i%3,7)],.004,mat('#c89a68',rough=.9),smooth=True),.0015) for i in range(9)]; T1,T2=A('knife',45.86),A('knife',46.30); c=Cam(27); LB=light('SPOT',tuple(H+V((0,-.5,.05))),0,'#fff0c8',.02)
    LB.data.spot_size=.5; aimL(LB,H+V((0,1,-.10)))
    def u(t,k):
        w=t*13; pl=ss(t,T1-.06,T1+.10); e=ss(t,T2-.05,T2+.32); in_=.012*math.sin(t*9)*(1-pl); tip=H+V((0,.055+in_+.18*pl,-.10*pl)); HD=(tip+V((.012,.26,.02))).lerp(V((H.x+.30,.46,1.12)),ss(t,T2-.02,T2+.26)); KN.location=HD-V((.012,.145,.008)); KN.rotation_euler=(-pi/2-.06,0,0); KN.rotation_euler.rotate_axis('Z',1.1*math.sin(w)*(1-pl))
        p.live(t,(.0,-.05),.12,k=.12,pitch=.06,lean=.07+.16*e,yaw=.10*(1-e),anger=.45,dz=.0-.02*e); p.face(smile=-.2+.8*e); squint(p,1,e); p.root.location.x=H.x-.06+.0*e; wh(p,1,HD); p.eh[1]=V((1,.4,-.5)); p.hr[1]=(-1.4,0,0); wh(p,0,(H.x-.36,.03,1.44)); p.eh[0]=V((-1,.3,-.4)); p.solve(); m.node_tree.nodes['EM'].inputs[1].default_value=1.1*pl; hide(g,pl<.05); LB.data.energy=26*pl
        for i,o in enumerate(CH): d=(t*1.3+i*.21)%1.1; o.location=H+V((.06*math.sin(i*2.3),.05+.10*d+.03*(i%3),-.9*d*d+.10*d)) if t<T1+.35 else (0,0,-3); o.rotation_euler=(d*7+i,i,d*5)
        q=glide(k); c.look((H.x+.90-.05*q,.36+.02*q,1.42+.02*q),(H.x-.05,.24+.02*q,1.46),-.03+.04*q)
    return u
@shot
def s_peep():
    dayk(.95,sun=(5,7,-4)); W=Win(1.24,1.52,.86,HOLE,W=(9,4.6),shut=SH_); box((1.4,.02,1.6),(0,.20,1.6),emat('#050305',1),0); H=W.hole; y=ME(yaw=pi); light('AREA',(-1.5,-1.0,2.2),18,'#ffe6c4',.5,(H.x,-.4,1.5)); light('AREA',(-.6,-2.2,1.6),8,'#ffd0a0',.5,(H.x,-.5,1.5)); c=Cam(44); T1=A('peep',47.75)
    def u(t,k): q=ss(t,.0,.75); e=ss(t,T1-.1,T1+.06); y.live(t,(0,-.0),k=.12,lean=.02+.16*q,pitch=-.02-.08*q,yaw=.0,blink=False,brow=.6); squint(y,0,e); y.face(smile=.05,open=.14,w=.7); y.root.location=(H.x+.056,-1.02+.48*q,0); wh(y,0,(H.x+.44,-.13,1.40)); wh(y,1,(H.x-.30,-.45-.10*q,1.02)); y.hr[0]=(-1.3,0,0); y.eh=[V((-1,.3,-.4)),V((1,.3,-.1))]; y.solve(); z=glide(k); c.look((H.x-1.40+.12*z,-.30-.03*z,1.54),(H.x-.02,-.36+.06*z,1.51),-.03+.04*z)
    return u
@shot
def s_eye():   # в дырке темно… и открывается глаз
    dayk(.9,sun=(6,7,-2.6)); W=Win(1.24,1.52,.86,HOLE,W=(5,4.6),sash=False); H=W.hole; box((1.4,.02,1.6),(0,.24,1.6),emat('#050305',1),0); E=BigEye(None,tuple(H+V((0,.052,0))),.030,'skin_b1','#5d7288'); L=light('AREA',tuple(H+V((-.16,-.42,.16))),.55,'#fff0dc',.10,tuple(H)); light('AREA',(-.9,-1.2,2.1),6,'#ffe6c4',.4,tuple(H)); T1=A('eye',49.42); T2=A('eye',50.02); c=Cam(58)
    def u(t,k): o=back(t,T1-.02,T1+.13,1.0)*(1-.95*math.sin(cl((t-T2)/.15)*pi)*(T2<t<T2+.15)); E.open(max(0,o)); E.look(.30*(1-ss(t,T1+.18,T1+.26))*1.0-.0+.012*nz(t*9,1),.05*nz(t*7,2)); hide(E.g,t<T1-.45); q=glide(k); z=back(t,T1-.02,T1+.14,.9); s2=shk(t,T1,.0016,9); c.look(H+V((-.05+.05*q,-.44+.07*q+.10*z,.012+s2)),H+V((0,0,0)),.04-.05*q)
    return u
# ================================================================ НОЧЬ
@shot
def s_night():
    nightk(1.0,1.2,(6,7,-6),(9,46,17),3.0); gbase(); L=longwood(hatw=3,k=2.4); g=GD(); g.root.location=(6.2,-1.9,0); g.root.rotation_euler=(0,0,-1.2); lg,ll=lampp(None,(0,0,0),30); ll2=light('POINT',(2.9,-.7,1.8),26,'#ffb860',.3); CL=cloudp(6,4,42,(10,20),(-24,24),(6,11),'#5a78b0',.22,.6); [leafb(None,(x,-1.0,.3),.5,i+5,'leafd',(1.3,.8,.8)) for i,x in enumerate((-5.6,-3.6,4.6))]; c=Cam(33)
    def u(t,k): CL(t,1.5); g.live(t,(0,-.6),.2,pitch=.2); tucked(g); g.R=V((.30,-.26,1.02)); g.solve(); bpy.context.view_layer.update(); lg.location=g.arm[1][2].matrix_world@V((0,-.02,-.08)); q=glide(k); c.look((-.6+1.3*q,-11.5+2.1*q,1.9),(2.3+.3*q,0,2.2),-.02+.03*q)
    return u
@shot
def s_still():
    nightk(.8,1.0,(4,7,-6)); W,D=hatwin(night=True); floor(30,20,mat(tex='grass',rough=1),(0,-10,0),.4); [leafb(None,(x,-.45,.25),.42,i+5,'leafd',(1.2,.8,.9)) for i,x in enumerate((-1.7,-1.0,1.1,1.8))]; M=[]; 
    for i in range(3): g=empty(); [IK(sph(.030,(s*.026,0,0),mat('#e8dcc0',rough=1),g,(1,.25,1.2),10,(0,0,0)),.003) for s in(-1,1)]; M.append(g)
    c=Cam(66)
    def u(t,k):
        telecam(c,t,k,z1=1.2)
        for i,g in enumerate(M): a=t*(5+i)+i*2; g.location=(.30*math.sin(a)+.12*math.sin(a*2.7),.05+.10*math.cos(a*1.3),1.85+.22*math.cos(a*.9+i)+.05*math.sin(a*3)); g.scale=(.35+.65*abs(math.sin(t*34+i)),1,1)
    return u
@shot
def s_hour():   # час… два… три: ты сдаёшься, шляпа — нет; сзади проходит садовник с фонарём
    nightk(.95,1.25,(5,6,-6)); gbase(); L=longwood(hatw=3,k=2.4); L.location=(-2.1,6.2,0); ML_=empty((0,0,0)); m_=[moon(p,2.3) for p in((-8,44,17.5),)] if 0 else None; y=ME(yaw=pi); T,U=tele(None); lg,ll=lampp(None,(0,0,0),30); g=GD(); S=spade(); IK(cyl(.17,.46,(-.66,.10,.23),mat('#8a2f34',rough=.8),seg=22,bev=.01),.007); [IK(torus(.172,.014,(-.66,.10,z),mat('#e8d8a8'),n=28),.004) for z in(.05,.41)]; CS=[candle(None,(.12,-.25,.13),h,10) for h in(.24,.14,.05)]; K1,K2=A('hour',53.42),A('hour',54.05); light('AREA',(-2.0,-1.8,2.2),16,'#8fb0ff',.6,(-.8,.1,1.2)); MO=empty((0,0,0)); mo=sph(1.9,(0,0,0),emat('#dfe8ff',3.0),MO); hal=plane(13,13,(0,.5,0),emat('#8fb0ff',.5,.35,tex='glow',alphatex=True),parent=MO); c=Cam(36)
    def u(t,k):
        s=0 if t<K1 else 1 if t<K2 else 2; tt=t-(0,K1,K2)[s]; MO.location=((-13,48,18),(-2,48,21),(16,48,17.5))[s]; [(hide(C_[0],i!=s),flick(C_[1],C_[2],t,10 if i==s else 0)) for i,C_ in enumerate(CS)]
        if s==0: y.root.location=(-.62,-.18,0); y.stand(); y.live(t,(0,0),k=.2,lean=.03); y.R=V((.14,-.30,1.47)); y.L=V((-.05,-.42,1.46)); y.eh=[V((-.8,.2,-.7)),V((.8,.2,-.7))]
        elif s==1: y.root.location=(-.66,.10,0); y.sit(.46); a=ss(tt,.08,.30); y.live(t,(0,.0),.2,k=.2,pitch=-.36*a,lean=-.04); y.R=V((.10,-.24,1.44)).lerp(V((.12,-.26,1.40)),a); y.L=V((-.16,-.32,.86)); y.eh=[V((-1,.2,-.5)),V((.8,.2,-.6))]
        else: y.root.location=(-.66,.10,0); y.sit(.46); a=ei(tt,.0,.30); b=back(tt,.32,.44,1.5); y.live(t,(0,0),.5*(1-b),k=.1,pitch=.42*a*(1-b)-.02,roll=.22*a*(1-b),lean=.16*a*(1-b)-.03*b); y.L=V((-.16,-.32,.86)); y.R=V((.16,-.32,.86)); y.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]
        y.solve(); bpy.context.view_layer.update()
        if s==0: T.location=y.arm[0][2].matrix_world@V((0,-.02,-.08)); T.rotation_euler=(.02,0,pi); T.location+=V((.03,-.26,.0)); U(1)
        else: U(.0); T.location=(-.35,-.25,.03); T.rotation_euler=(0,0,1.1)
        x=(-9,-1.9+2.6*tt,-9)[s]; ph=t*1.9; bb=g.walk(ph,.24,False); g.root.location=(x+1.6,3.0,0); g.root.rotation_euler=(0,0,pi/2); g.live(t,(0,-.2),.15,k=.1,dz=bb); tucked(g); g.R=V((.30,-.28,1.05)); g.solve(); bpy.context.view_layer.update(); w=g.arm[1][2].matrix_world@V((0,-.02,-.08)); lg.location=w; ll.data.energy=34 if s==1 else 0; S.location=w+V((-.05,.02,-.30)) if s==1 else (0,0,-9); S.rotation_euler=(0,-.9,0); S.location=V(g.root.location)+V((.28,.18,1.0)) if s==1 else (0,0,-9)
        z=glide(cl(tt/.62)); P=(((-.85,-3.2,1.62),(-.06,1.0,1.55)),((-1.0,-2.9,1.42),(-.04,1.0,1.42)),((-1.05,-2.7,1.38),(-.06,1.0,1.40)))[s]; c.look((P[0][0]+.10*z,P[0][1]+.16*z,P[0][2]),P[1],(.02,-.02,.03)[s]*(1-z))
    return u
def doorset(y=0,w=1.06,h=2.14,tex='wallst'):   # стена с дверью; дверь открывается внутрь (к -Y)
    M=mat(tex=tex,rough=.95); [box(q,l,M,0,uv=.55) for q,l in(((2.6,.16,3.2),(-w/2-1.3,y,1.6)),((2.6,.16,3.2),(w/2+1.3,y,1.6)),((w,.16,3.2-h),(0,y,(3.2+h)/2)))]; F=mat('#e8dcc4',rough=.7); [IK(box(q,l,F,.01),.006) for q,l in(((.10,.22,h+.1),(-w/2-.05,y,h/2+.05)),((.10,.22,h+.1),(w/2+.05,y,h/2+.05)),((w+.2,.22,.10),(0,y,h+.05)))]; e=empty((-w/2,y-.02,0)); D=mat(tex='wood_dark',rough=.6,tint='#9a6a48'); IK(box((w-.02,.055,h-.01),(w/2,0,h/2),D,.006,parent=e,uv=.8),.008); [IK(box((w*.68,.02,zz),(w/2,s*.032,z),D,.008,parent=e,uv=.7),.004) for z,zz in((.55,.62),(1.45,.88)) for s in(-1,1)]; IK(sph(.036,(w-.10,-.07,1.02),GOLD(),e,seg=12),.004); return e
@shot
def s_kick():
    nightk(1.4,2.2,(-12,7,-3)); floor(6,6,mat(tex='wood_desk',rough=.6,tint='#8a6448'),(0,-3,0),.6); floor(30,20,mat(tex='grass',rough=1),(0,10.1,-.02),.4); e=doorset(); [box((.1,6,3.2),(s*2.5,-3,1.6),mat(tex='wallst',rough=.95),0,uv=.55) for s in(-1,1)]; D=dummy(None,(-.50,-2.15,0),pi); y=ME(); y.root.location=(0,.52,0); Q=[RC(0),RC(2)]; [setattr(p.root,'location',(x,1.25,0)) for p,x in zip(Q,(-.36,.42))]; ld,ll=lampp(None,(0,0,0),30); SP=splinters(18,3); DU=dcloud(10,1.0,5,'#cfd8ec',.5,1.0); T1=A('kick',54.72); light('AREA',(-.2,2.6,2.6),200,'#9dc0ff',1.0,(0,0,1.0)); light('AREA',(1.6,-2.8,2.4),44,'#ffb468',.7,(0,0,1.1)); c=Cam(34)
    def u(t,k):
        a=eo(t,T1,T1+.16); e.rotation_euler=(0,0,-2.05*a-.12*math.sin(max(0,t-T1-.16)*22)*math.exp(-max(0,t-T1-.16)*7)*(t>T1+.16)); f=1-ss(t,T1+.12,T1+.36); st=ss(t,T1+.18,T1+.52); y.stand(ry=-.48*f-.0,rz=.62*f,ly=.05*f,hip=.74); y.root.location=(0,.52-.52*st,0); y.live(t,(-.2*st,-.05),.0,k=.15,blink=False,lean=-.10*f+.10*st,anger=.7,dz=-.0); y.face(open=.45,w=.8); y.L=V((-.36,-.05,1.02)); y.R=V((.30,-.30,1.24)); y.solve(); bpy.context.view_layer.update(); ld.location=y.arm[1][2].matrix_world@V((0,-.02,-.08)); ld.rotation_euler=(.5*math.sin(t*12)*math.exp(-t*2),0,0)
        for i,p in enumerate(Q): p.live(t,(0,0),k=.2,brow=.8); p.solve()
        flysplit(SP,(.35,-.05,1.0),t-T1,2.4); DU(t-T1,(0,-.4,.4),.9,(0,-1.0,.2)); q=glide(k); s2=shk(t,T1,.04,7); c.look((.30-.20*q,-4.05+.35*q,1.42+s2),(-.12,0,1.22+s2),-.05+.05*q)
    return u
def pillroom():
    M=mat(tex='wallst',rough=.95); floor(6,6,mat(tex='wood_desk',rough=.6,tint='#8a6448'),(0,0,0),.6); [box(s,l,M,0,uv=.55) for s,l in(((6,.1,4.8),(0,2.9,2.4)),((6,.1,4.8),(0,-2.9,2.4)),((.1,6,4.8),(2.9,0,2.4)),((.1,6,4.8),(-2.9,0,2.4)))]
    for y in(-2.80,2.80): IK(box((1.0,.05,.72),(-.2,y,1.80),mat(tex='wood_dark',rough=.5),.01),.006); plane(.90,.62,(-.2,y-math.copysign(.035,y),1.80),mat(tex='mapsh',rough=.9),(0,0,0 if y>0 else pi))
@shot
def s_pill():   # облёт: сзади шинель и шляпа, спереди — подушка с рожицей
    sky('#1a2238',.4); pillroom(); D=dummy(None,(0,0,0),0); y=ME(hat=True); y.root.location=(.66,.62,0); y.root.rotation_euler=(0,0,-.82); ld,ll=lampp(None,(0,0,0),18); C=candle(None,(-.75,-.35,.95),.2,14); IK(cyl(.20,.04,(-.75,-.35,.84),mat(tex='wood_dark',rough=.5),seg=26),.006); IK(cyl(.03,.82,(-.75,-.35,.41),mat(tex='wood_dark',rough=.5),seg=12),.005); light('AREA',(-1.2,-1.8,2.3),34,'#ffc890',.6,(0,0,1.3)); light('AREA',(1.5,1.6,2.3),30,'#8fb4ff',.6,(0,0,1.3)); light('AREA',(-1.5,1.2,2.2),14,'#ffb468',.6,(0,0,1.3)); c=Cam(38)
    def u(t,k):
        q=ss(t,.02,.74); h=back(t,.66,.84,1.4); y.live(t,(.0,-.15),.0,k=.12,blink=False,brow=.3+.7*h,lean=.10*(1-h)-.03*h,pitch=.05,yaw=.25); y.face(open=.12+.42*h,w=.7); wh(y,0,(.27,.10,1.12+.0*h)); y.R=V((.34,-.24,1.18)); y.eh=[V((-1,.2,-.3)),V((.9,.3,-.5))]; y.solve(); bpy.context.view_layer.update(); ld.location=y.arm[1][2].matrix_world@V((0,-.02,-.08)); flick(C[1],C[2],t,14); a=mix(1.95,-1.72,q)-.10*glide(k); r=2.35-.45*q-.18*glide(k); c.look((r*math.cos(a),r*math.sin(a),1.72-.12*q),(.05*q,0,1.38+.04*q),.05*math.sin(q*pi))
    return u
@shot
def s_pill2():
    sky('#1a2238',.4); pillroom(); G,hd,hh=dummy(None,(0,0,0),0); y=ME(); y.root.location=(.74,.10,0); y.root.rotation_euler=(0,0,-.50); light('AREA',(-1.0,-1.6,2.2),24,'#ffc890',.5,(0,0,1.45)); light('AREA',(1.5,-1.0,2.0),12,'#8fb4ff',.6,(0,0,1.4)); FE=[]; R=random.Random(3); T1,T2=A('pill2',57.22),A('pill2',57.72); c=Cam(41)
    for i in range(12): o=IK(prism([(-.012,-.05),(.0,-.065),(.014,-.04),(.012,.03),(0,.055),(-.013,.03)],.003,mat('#f8f4ea',rough=1),None,(0,0,-9)),.0018); o.scale=(.62,)*3; FE.append((o,V((R.uniform(-1,1),R.uniform(-1,.2),R.uniform(.3,1.2))),R.uniform(0,6)))
    def u(t,k):
        a=back(t,T1-.10,T1+.14,1.2); b=ei(t,T2,T2+.24); hh.location=(.10*a,-.02,-.175+.34*a); hh.rotation_euler=(-.03,.30*a,0); hd.rotation_euler=(0,-1.25*b,0); hd.location=(-.10*b,0,1.46-.06*b); y.live(t,(-.75,.0),.0,k=.12,blink=False,brow=1.0,yaw=-.35); y.face(open=.25+.25*ss(t,T2,T2+.1),w=.7); bpy.context.view_layer.update(); wh(y,0,(V((.285,-.05,1.46-.175+.27))+V((.10*a,0,.34*a-.09*a)))); y.eh=[V((-1,.1,.1)),V((.6,.5,-.4))]; y.solve()
        for i,(o,v,p) in enumerate(FE): d=t-T1; o.location=V((0,-.02,1.68))+v*(.55*(1-math.exp(-3*d)))+V((.03*math.sin(t*4+p),0,-.10*d)) if d>0 else (0,0,-9); o.rotation_euler=(t*2+p,p+math.sin(t*3+p),t*1.5+p)
        q=glide(k); s2=shk(t,T1,.006,9); c.look((-.20+.22*q,-1.72+.12*q,1.52+s2),(.10-.03*q,0,1.53),-.04+.05*q)
    return u
@shot
def s_flag():
    nightk(1.0,1.5,(-6,7,-5),(-5.5,40,15.5),2.6); floor(60,40,mat(tex='grass',rough=1),(0,0,0),.4); land(hf=ridges(3),loc=(0,60,-.1)); f,uf=flagmast(None,(0,0,0),6.6,None,'#2f6cf0',2.7,1.75); p=RC(0,hands=('hold','hold')); p.root.location=(-.10,-.46,0); p.root.rotation_euler=(0,0,pi-.25); light('AREA',(-1.7,-3.2,.5),190,'#ffc070',.6,(.8,0,4.6)); light('AREA',(-1.4,-2.2,1.6),26,'#ffb860',.4,(0,-.3,1.2)); CL=cloudp(7,4,38,(8,20),(-20,24),(6,10),'#5a78b0',.20,.6); c=Cam(33); T1=A('flag',58.96); BL=[lampp(None,(1.5+.9*i,6+3*i,1.2),0) for i in range(3)]
    def u(t,k):
        CL(t,2); q=ss(t,.02,1.10); uf(t*1.25,q,1); h=t*2.6; tr=lambda v:(v%1)/.66 if v%1<.66 else 1-ss(v%1,.66,1); fe=ss(t,1.05,1.25); p.live(t,(0,.7),.05,k=.2,pitch=-.30*ss(t,.2,.6),lean=.02+.04*math.sin(h*2*pi)*(1-fe)); p.R=V((.06,-.34,1.62-.40*tr(h))).lerp(V((.06,-.34,1.30)),fe); p.L=V((-.02,-.34,1.62-.40*tr(h+.5))).lerp(V((-.02,-.34,1.16)),fe); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; p.solve(); z=glide(cl((t-.05)/1.15)); w=glide(k); c.look((-1.5+.35*w,-6.2+.5*w,1.0),(.45+.30*z,0,1.6+3.3*z),-.03+.04*w)
        for i,(g,l) in enumerate(BL): g.location=(1.2+.9*i-1.2*t,6+3*i,1.1+.06*abs(math.sin(t*11+i)))
    return u
@shot
def s_can():
    nightk(.9,1.2,(6,7,-5)); plateau(tex='soil',y1=2.6); W=cliffbg(3); g0=cannon(None,(0,0,0),0); g1=cannon(None,(1.7,.5,0),0); balls(None,(-.85,-.2,0),.10); fl=empty((0,0,-9)); [prism([((r1 if j%2==0 else r0)*(1+.22*math.sin(j*2.3+i))*math.cos(pi*j/9),(r1 if j%2==0 else r0)*(1+.22*math.sin(j*2.3+i))*math.sin(pi*j/9)) for j in range(18)],.01,emat(cc,kk),fl,(0,-.05*i,0)) for i,(r0,r1,cc,kk) in enumerate(((.46,.92,'#ff4a08',1.1),(.32,.64,'#ffa018',1.7),(.18,.36,'#fff0b8',4.0)))]; FL=light('POINT',(0,-1.6,1.1),0,'#ffb060',.2); SM=dcloud(12,1.4,4,'#fff4e0',.55,1.0); FR_=[sph(.016,(0,0,-9),emat('#ffb050',12),seg=6) for _ in range(20)]; T1=.10; c=Cam(33); R=random.Random(2); V0=[V((R.uniform(-1,1),-R.uniform(1.4,4),R.uniform(-.3,1.4))) for _ in FR_]; light('AREA',(-2,-2,2.4),40,'#ffb060',.6,(0,0,.8))
    def u(t,k): d=t-T1; r=.40*eo(d,0,.08)*(1-.6*ss(d,.1,.5)) if d>0 else 0; g0.location=(0,r,0); f=math.exp(-d*13) if d>=0 else 0; fl.location=(0,-1.42-1.2*min(.13,max(0,d))*2,.88) if 0<=d<.16 else (0,0,-9); s_=max(.02,(.45+.40*min(1,d/.035))*(1-ss(d,.05,.16))); fl.scale=(s_,)*3; fl.rotation_euler=(0,d*5,-.58); FL.data.energy=2200*f; SM(d-.02,(0,-1.6,.95),.6,(.8,-1.4,.6)); [setattr(o,'location',V((0,-1.1,.88))+v*d*2.6+V((0,0,-3*d*d)) if d>0 else (0,0,-9)) for o,v in zip(FR_,V0)]; s2=shk(t,T1,.09,7); q=glide(k); c.look((-1.55+.1*q,-3.6-.1*q,.95+s2),(.1,0,.86+s2),.07-.04*q)
    return u
@shot
def s_dogs():
    nightk(1.0,1.5,(5,-6,-5)); gbase(); DG=[Dog(band=False,seed=i,s=1.15,eye='#ffb83a') for i in range(3)]; light('AREA',(-1.2,-3.0,1.8),70,'#ffb868',.6,(0,-1,.5)); [leafb(None,(x,1.4+.4*i,.4),.6,i+3,'leafd') for i,x in enumerate((-2.2,2.0,-3.1))]; c=Cam(34); H=[lampp(None,(x,4+i,1.3),0) for i,x in enumerate((-1.2,.3,1.6))]
    def u(t,k):
        for i,(d,x) in enumerate(zip(DG,(-.42,.40,.02))): d.root.location=(x+.05*math.sin(t*5+i),2.0+.75*i-5.0*t,0); d.run(t*2.5+.33*i); d.face(t,(0,0),jaw=.35+.45*abs(math.sin(t*17+i*2)),ear=.4,blink=False)
        for i,(g,l) in enumerate(H): g.location=((-1.2,.3,1.6)[i],5.5+i-2.6*t,1.2+.07*abs(math.sin(t*13+i)))
        q=glide(k); c.look((-.35+.15*q,-2.6-.5*q,.52),(0,0,.52),.06-.05*q)
    return u
@shot
def s_lant():   # по холму бегут огни
    nightk(.9,1.2,(5,6,-5),(5,40,17),2.4); F=lambda x,y:-.2+1.7*ss((y+1)/11)+.12*nz(x*.5,y*.4); hills(40,40,1,(0,14,0),70,'grass',f=lambda x,y:F(x,y),uv=.4); land(hf=ridges(3),loc=(0,64,-.1)); P=[RC(i%4) for i in range(4)]; LM=[lampp(None,(0,0,0),(46,40,0,0)[i]) for i in range(4)]; EX=[lampp(None,(0,0,-9),0) for _ in range(12)]; R=random.Random(4); E=[(R.uniform(-6,6),R.uniform(7,13),R.uniform(0,6)) for _ in EX]; light('AREA',(-1.4,-3,2.6),50,'#8fb4ff',.8,(0,1,1)); c=Cam(37)
    def u(t,k):
        for i,(p,(g,l)) in enumerate(zip(P,LM)): x=(-.75,.55,-.05,1.5)[i]; y=(1.5,2.2,3.5,4.4)[i]-3.6*t; p.root.location=(x,y,F(x,y)); runlive(p,t,t*2.3+i*.31,.22,(0,0),brow=.6); p.face(open=.4,w=.8); p.R=V((.26,-.42,1.42+.05*math.sin(t*14+i))); p.solve(); bpy.context.view_layer.update(); g.location=p.arm[1][2].matrix_world@V((0,-.02,-.08)); g.rotation_euler=(.35*math.sin(t*13+i),.2*math.sin(t*9+i),0)
        for (g,l),(x,y,a) in zip(EX,E): yy=y-2.4*t; g.location=(x+.1*math.sin(t*3+a),yy,F(x,yy)+1.25+.07*abs(math.sin(t*12+a)))
        q=glide(k); c.look((.25-.2*q,-2.7,1.35),(0,2,1.35),-.05+.05*q)
    return u
@shot
def s_point():   # садовник машет ЛЕВОЙ; правая, как всегда, за жилетом
    nightk(1.0,1.3,(-5,7,-5),(4.2,40,14.5),2.2); gbase(); L=longwood(hatw=None,k=2); L.location=(-5.5,8,0); g=GD(); g.root.location=(.42,.10,0); y=ME(); lg,ll=lampp(None,(0,0,0),34); ly,l2=lampp(None,(0,0,0),20); IK(cyl(.035,1.35,(.98,.18,.67),mat(tex='wood_dark',rough=.9),seg=10),.006); lg.location=(.98,.10,1.30); S=spade(None,(.86,.24,0),(-.06,.10,.3)); light('AREA',(-1.3,-2.4,2.2),30,'#ffc890',.6,(.2,0,1.3)); T1,T2=A('point',61.72),A('point',62.42); H=[lampp(None,(0,0,0),0) for i in range(4)]; c=Cam(36)
    def u(t,k):
        q=eo(t,.0,.42); y.root.location=(-1.75+1.18*q,-.55+.22*q,0); y.root.rotation_euler=(0,0,1.25-.15*q); r=1-ss(t,.28,.50); run(y,t*2.4,.30*r+.001,.22*r); y.stand(ly=y.legs[0][2].location.y*r,lz=y.legs[0][2].location.z*r,ry=y.legs[1][2].location.y*r,rz=y.legs[1][2].location.z*r) if t>.28 else None; a=ss(t,T2+.05,T2+.25); y.live(t,(.3-.2*a,0),.0,k=.3,lean=.22*r+.05,brow=.8,yaw=.1+.35*a,dz=.02*r*math.sin(t*28)); y.face(open=.25+.12*math.sin(t*16),w=.8); y.L=V((-.32,-.26,1.22)); y.R=V((.26,-.10,.98)); y.solve(); bpy.context.view_layer.update(); ly.location=y.arm[0][2].matrix_world@V((0,-.02,-.08))
        b=back(t,T1-.32,T1-.08,1.3); w=math.sin(max(0,t-T1+.08)*13)*(1-ss(t,T2-.1,T2))*(t>T1-.08); pt=ss(t,T2-.10,T2+.04); g.live(t,(-.2+.9*pt,0),.15,k=.25,yaw=-.22+.75*pt,brow=.5,lean=.03,side=.05*pt); g.face(smile=-.2,open=.10); tucked(g); g.R=V((.27,-.05,.76)).lerp(V((.50+.12*w,-.22,1.62)),b).lerp(V((.70,-.10,1.36)),pt); g.eh[1]=V((.6,.3,-.7)); g.hr[1]=(-1.2*pt,0,0); g.solve(); lg.rotation_euler=(0,.10*math.sin(t*5),0)
        for i,(h,l) in enumerate(H): h.location=(-3+1.7*i+1.2*t,5.4+1.2*i,1.2+.07*abs(math.sin(t*12+i)))
        z=glide(k); c.look((-.48+.38*z,-3.65+.40*z,1.48),(-.08+.12*z,.1,1.30),-.03+.05*z)
    return u
@shot
def s_runn():
    nightk(1.0,1.4,(-7,6,-4),(-10,34,15),2.2); floor(120,40,mat(tex='grass',rough=1,bump=.2),(0,0,0),.4); land(hf=ridges(3),loc=(0,60,-.1)); R=random.Random(4); [leafb(None,(-9+1.7*i,1.6+R.uniform(0,1.6),.35),R.uniform(.4,.75),i+3,'leafd',(1.2,1,.85)) for i in range(14)]; [IK(box((.10,.10,1.0),(-9+1.4*i,1.15,.5),mat(tex='wood_dark',rough=.95),.01),.007) for i in range(16)]; [IK(tube([(-10,1.12,z),(0,1.10,z-.05),(12,1.12,z)],.028,mat(tex='wood_dark',rough=.95),smooth=True),.006) for z in(.45,.82)]; y=ME(leg='#842c28'); ly,l2=lampp(None,(0,0,0),44); Q=[RC(i,leg='#842c28') for i in(0,2)]; light('AREA',(-1,-2.6,2.2),26,'#ffc890',.7,(0,0,1.2)); LA=light('AREA',(0,-2.6,2.2),24,'#ffc890',.7,(0,0,1.2)); c=Cam(37)
    def u(t,k):
        x=-1.6+4.7*t; y.root.location=(x,0,0); y.root.rotation_euler=(0,0,pi/2); runlive(y,t,t*2.45,.34,(0,0),brow=.7); y.face(open=.5,w=.8); y.R=V((.22,-.44,1.32+.05*math.sin(t*15))); y.eh[1]=V((.7,.4,-.5)); y.solve(); bpy.context.view_layer.update(); ly.location=y.arm[1][2].matrix_world@V((0,-.02,-.08)); ly.rotation_euler=(0,.5+.3*math.sin(t*15),0)
        for i,p in enumerate(Q): p.root.location=(x-1.25-.8*i,.45+.35*i,0); p.root.rotation_euler=(0,0,pi/2); runlive(p,t+i,t*2.4+.4*i,.30); p.solve()
        LA.location=(x-.6,-2.6,2.2); q=glide(k); c.look((x+.45-.35*q,-3.35+.2*q,1.28),(x+.12,0,1.20),.05-.08*q)
    return u
def cliffset(z=-13):   # обрыв, смотрим вниз на прибой
    W=seaw(near=20,far=120); floor(400,300,W,(0,148,z),1); F=[]; M=emat('#dcecff',.55,.5,tex='puff',alphatex=True); R=random.Random(3)
    for i in range(12): x,y,r=R.uniform(-9,9),R.uniform(3.0,9),R.uniform(.5,1.3); o=sph(r,(x,y,z+.1),mat(tex='rockd',rough=1,bump=.4),None,(1,1,.9),14); [setattr(v,'co',v.co*(1+.28*nz(v.co.x*2+i,v.co.y*2+v.co.z*2))) for v in o.data.vertices]; IK(o,.04); 
    for i in range(34): x=-13+26*((i*.618)%1); y=(1.7,3.2,5.2,7.6)[i%4]+R.uniform(-.5,.5); o=plane(2.6,.8,(x,y,z+.12+.02*(i%5)),M,(-pi/2,0,R.uniform(-.4,.4))); o.visible_shadow=False; F.append((o,x,y,R.uniform(0,6)))
    def u(t):
        W.node_tree.nodes['MV'].inputs['Location'].default_value=(t*.4,-t*1.4,0)
        for o,x,y,p in F: q=(t*.55+p/6)%1; o.location.y=y+1.3-2.0*ss(q); s=.5+.9*math.sin(q*pi); o.scale=(s,1,s)
    return u
@shot
def s_cliff():
    nightk(1.1,1.7,(7,-5,-5),(-6,60,13),3.0); IK(box((60,12,16),(0,-6.1,-8.05),mat(tex='rockb',rough=1,bump=.4),.10,uv=.15),.03); floor(60,12,mat(tex='grass',rough=1,bump=.2),(0,-6.2,.0),.4); us=cliffset(); y=ME(yaw=pi); ly,l2=lampp(None,(0,0,0),40); PB=[IK(sph(.03+.02*(i%3),(0,0,-30),mat(tex='rockd',rough=1),None,seg=8),.004) for i in range(9)]; light('AREA',(-1.6,-2.6,2.6),40,'#ffc890',.7,(0,-.3,1.1)); T1=A('cliff',64.26); c=Cam(33)
    def u(t,k):
        us(t); q=eo(t,.0,T1+.02); y.root.location=(0,-1.9+1.45*q,0); r=1-ss(t,T1-.16,T1+.05); run(y,t*2.4,.34*r+.001,.3); y.stand(ly=y.legs[0][2].location.y*r-.12*(1-r),lz=y.legs[0][2].location.z*r,ry=y.legs[1][2].location.y*r+.20*(1-r),rz=y.legs[1][2].location.z*r); w=math.exp(-max(0,t-T1)*4.5)*math.sin(max(0,t-T1)*15)*(t>T1); y.live(t,(0,-.6),k=.2,lean=.30*r+.10*w+.05,pitch=.18*(1-r),dz=.02*math.sin(t*28)*r); legs(y); y.L=V((-.40-.12*w,-.12,1.12+.30*w)); y.R=V((.36,-.36,1.30-.15*w)); y.eh=[V((-.8,.2,-.4)),V((.7,.4,-.5))]; y.solve(); bpy.context.view_layer.update(); ly.location=y.arm[1][2].matrix_world@V((0,-.02,-.08))
        for i,o in enumerate(PB): d=t-T1+.05-.02*i; o.location=(-.3+.09*i,.05+(.6+.12*(i%4))*d,.05+.5*d-5*d*d) if d>0 else (0,0,-30)
        z=ss(t,T1-.05,T1+.72); c.look((1.0-.55*z,-3.3+1.75*z,1.5+1.55*z),(0,.2+3.4*z,1.25-7.5*z),.04-.06*z)
    return u
@shot
def s_waves():
    nightk(1.2,2.0,(5,-4,-7)); us=cliffset(-13); IK(box((60,4,14),(0,-2.7,-7.6),mat(tex='rockb',rough=1,bump=.4),.10,uv=.15),.03); G=[gull(1.2)]; SP=[dcloud(8,2.0,i+2,'#eef6ff',.8,1.2) for i in range(2)]; c=Cam(34)
    def u(t,k): us(t); [sp(t-t0,p,1,(0,0,2.0)) for sp,t0,p in zip(SP,(.10,.62),((-1.6,3.6,-12.6),(2.2,4.4,-12.6)))]; G[0][1](t,2.2,1); G[0][0].location=(-3+4.4*t,4.5+.6*t,-7); G[0][0].rotation_euler=(0,.2,-1.7); q=glide(k); c.look((.3-.3*q,-.2+.3*q,1.6-2.6*q),(0,5.0-.4*q,-13),.10-.16*q)
    return u
# ================================================================ УТРО: ДВОЙНИК
def study2(warm=False):   # кабинет утром: сзади окно в сад, там воткнута лопата, а на ней соломенная шляпа
    M=mat(tex='wallst',rough=.95); W=Win(1.15,1.45,.90,None,wall='wallst',W=(7,4.8),sash='one',loc=(.62,3.0,0),yaw=pi,uv=.55,glass=False); W.set(2.6,2.6); [box((.1,5,4.8),(s*2.7,.9,2.4),M,0,uv=.55) for s in(-1,1)]; floor(7,7,mat(tex='wood_desk',rough=.6,tint='#8a6448'),(0,0,0),.6); IK(box((1.05,.05,.74),(-.78,2.60,1.86),mat(tex='wood_dark',rough=.5),.01),.006); plane(.95,.64,(-.78,2.565,1.86),mat(tex='mapsh',rough=.9)); wdesk((0,.0,0),1.45,.66)
def deskshot(left=True,warm=False):   # один и тот же кадр: справа на экране — левая рука, слева — правая
    sky_grad(*SKY_D,.9,0,.45); study2(); p=NB(hands=('relax','hold') if left else ('hold','relax')); p.root.location=(0,.62,0); p.sit(.45); chair((0,.70,0),0); PG=Page('nb_let',.30,(.10 if left else -.10,-.08,.768),-pi/2+.02); Q=quill(None,.34); inkwell(None,(-.44 if left else .44,.05,.76)); pstack((-.52 if left else .52,.02+.05,.76),7,.20,3) if 0 else None; light('AREA',(-1.2,-1.5,2.2),30,'#ffe6c4' if not warm else '#ffb468',.6,(0,.4,1.2)); light('AREA',(1.4,-.6,2.0),10,'#a8c8ff' if not warm else '#ffcf90',.6,(0,.4,1.1)); sg=1 if left else -1
    if left: inkhand(p)
    return p,PG,Q,sg
def scribble(t,sg,x0=0): n=t*2.2; f=n%1; b=ss(f,.76,1); return V((sg*.10+x0-.075+.13*(f/.76 if f<.76 else 1-b)+.010*math.sin(t*31),-.02-.026*(math.floor(n)+b)+.010*math.sin(t*23),.775+.004*max(0,math.sin(t*31))+.035*math.sin(b*pi)))
def deskpose(p,Q,sg,t,look=(0,-.6),lid=.18,**k): i=1 if sg>0 else 0; p.live(t,look,lid,k=.2,lean=.10,**k); (setattr(p,'L',V((-.27,-.44,.99))) if i else setattr(p,'R',V((.27,-.44,.99)))); p.eh[1-i]=V((-sg*1.0,.2,-.4)); p.hr[1-i]=(-1.2,0,0); writer(p,i,Q,scribble(t,sg),t)
@shot
def s_morn():
    p,PG,Q,sg=deskshot(True); [flower(None,(-.2+.4*i,5.2,0),('#d84a3a','#e8a83a')[i%2],.4,i) for i in range(6)]; floor(40,30,mat(tex='grass',rough=1),(0,18.4,-.02),.4); land(hf=ridges(6),loc=(0,60,-.1)); bed_soil(-.6,2.6,5.2); S=spade(None,(.80,3.95,.16),(.05,.06,.15)); outhat(None,(.86,3.92,1.24),1.0).rotation_euler=(.42,.16,0); light('SUN',(0,0,20),2.6,'#ffe2b4',.04,(-6,-7,-4)); y=ME(yaw=pi); T1=A('morn',66.95); c=Cam(37)
    def u(t,k):
        q=eo(t,.0,.42); e=math.exp(-max(0,t-.42)*7)*math.sin(max(0,t-.42)*20)*(t>.42); y.root.location=(-.50-.05*(1-q),-1.60+.50*q,0); y.live(t,(0,0),k=.3,lean=-.05*q+.05*e,yaw=-.25); y.L=V((-.34,-.05,.90+.10*q)); y.R=V((.34,-.05,.90+.10*q)); y.eh=[V((-1,.2,.0)),V((1,.2,.0))]; y.solve(); lk=ss(t,T1+.35,T1+.5)*(1-ss(t,T1+1.0,T1+1.14)); deskpose(p,Q,sg,t if t<T1+.35 else (T1+.35 if t<T1+1.14 else t-.79),(-.45*lk,-.6*(1-lk)),.18*(1-lk)+.10,yaw=-.20*lk,pitch=.26*(1-lk)-.02); p.face(smile=-.3+.8*lk); z=glide(k); c.look((-.02+.16*z,-3.95+.95*z,1.68),(-.03+.12*z,1.0,1.36-.04*z),.02-.03*z)
    return u
def handcam(c,k,sg): q=glide(k); c.look((sg*.02+sg*.07*q,-1.55+.42*q,1.48-.06*q),(sg*(.02+.07*q),.12,1.02-.07*q),sg*(-.02+.03*q))
@shot
def s_left():
    p,PG,Q,sg=deskshot(True); T1=A('left',69.53); c=Cam(41)
    def u(t,k): a=ss(t,T1,T1+.2); deskpose(p,Q,sg,t,(.25*a,-.7),.16,pitch=.24,yaw=.05*a); p.face(smile=-.35+.5*a); handcam(c,k,1)
    return u
@shot
def s_right():
    p,PG,Q,sg=deskshot(False,True); c=Cam(41)
    def u(t,k): deskpose(p,Q,sg,t+.3,(-.2,-.7),.18,pitch=.24,anger=.2); p.face(smile=-.4); handcam(c,k,-1)
    return u
@shot
def s_wr3():
    L=macroj('#2a1c18'); L[0].data.energy=14; PG=Page('jr_b',.90,(0,.20,.001),-pi/2); 
    for n,x,w,zz in(('tl_mon',-.20,.34,.27),('tl_v1',-.05,.50,.13),('tl_tue',-.20,.30,-.03),('tl_v2',-.05,.50,-.17)): q=TLine(n,w,PG.g,(x,0,zz)); q.u(1)
    K=TLine('tl_v3',.52,PG.g,(-.03,0,-.38)); h=HandQ('c_ofs','skin_b2',1.25); D=IK(sph(.016,(0,0,-1),mat('#cfe6f8',rough=.04,spec=1,emit=.12),None,(1,1,1.2),14),.0015); W_=disc(1,(0,0,-1),mat('#b8a888',rough=.12,spec=.9)); W_.rotation_euler=(-pi/2,0,0); c=Cam(44); a,b=A('wr3',74.62),A('wr3',75.60); T1=A('wr3',75.42)
    def u(t,k):
        stp=.55*ss(t,a,a+.42)+.45*ss(t,a+.56,b); K.u(stp); tip=V(K.tip(stp,t if a<t<b else 0)); e=ss(t,b,b+.2); e0=1-ss(t,a-.3,a); s_=.0022; tip+=V((.04*e+s_*math.sin(t*43)-.02*e0,-.05*e+s_*math.sin(t*57)-.05*e0,.08*e+.07*e0+(.0015 if t<b else 0))); h.u(tip); d=t-T1; D.location=(-.20,.02,.62-1.9*d*d-1.2*d) if 0<d<.36 else (0,0,-1); w=ss(t,T1+.355,T1+.44); W_.location=(-.20,.02,.0035) if w>0 else (0,0,-1); W_.scale=(.040*w,.034*w,1); q=glide(k); c.look((-.03-.08*q,-.70+.08*q,1.00-.11*q),(-.10,.0-.02*q,0),-.06+.07*q)
    return u
# ================================================================ СМЕРТЬ И ПЛИТА БЕЗ ИМЕНИ
@shot
def s_dies():
    sky('#141c30',.45); M=mat(tex='wallst',rough=.95); box((7,.1,4.8),(0,1.75,2.4),M,0,uv=.55); [box((.1,6,4.8),(s*2.3,-.8,2.4),M,0,uv=.55) for s in(-1,1)]; floor(7,7,mat(tex='wood_desk',rough=.6,tint='#6a4c3a'),(0,0,0),.6); SHT=mat('#e8e4da',rough=1); GN=mat('#4f8a66',rough=.95); K=METAL('#3a3a40',.4)
    IK(box((1.9,.95,.16),(.15,1.05,.52),SHT,.05,parent=None,seg=3),.007); IK(box((1.35,1.0,.05),(.42,1.05,.62),GN,.02),.006); IK(box((.50,.62,.17),(-.58,1.08,.70),SHT,.07,seg=4),.007); [IK(cyl(.024,.95+.75*(x<0),(x,y,(.95+.75*(x<0))/2),K,seg=10),.005) for x in(-.86,1.14) for y in(.58,1.52)]; [IK(sph(.038,(x,y,.98+.75*(x<0)),GOLD(.3),seg=12),.004) for x in(-.86,1.14) for y in(.58,1.52)]; IK(tube([(-.86,.58,1.55),(-.86,1.52,1.55)],.016,K),.004); H=bic(None,(-.50,1.00,.60),(-.10,.0,.10),1.0)
    IK(cyl(.24,.04,(-1.18,.45,.70),mat(tex='wood_dark',rough=.5),seg=28),.006); IK(cyl(.03,.70,(-1.18,.45,.34),mat(tex='wood_dark',rough=.5),seg=12),.005); C=candle(None,(-1.18,.42,.87),.13,34); CK=empty((.42,1.66,1.92)); IK(cyl(.21,.09,(0,0,0),mat(tex='wood_dark',rough=.4),CK,(pi/2,0,0),seg=36),.007); disc(.17,(0,-.050,0),mat('#efe6d0',rough=.6),CK); [box((.012,.006,.030),(.145*math.sin(a),-.055,.145*math.cos(a)),mat('#2a221c'),0,(0,a,0),CK) for a in np_(0,2*pi*11/12,12)]; HD=[box((w,.006,l),(0,-.060-.004*i,0),mat('#1a1614'),0,parent=CK) for i,(w,l) in enumerate(((.018,.10),(.011,.14)))]; PD=empty((0,-.01,-.20),CK); IK(cyl(.007,.34,(0,0,-.17),GOLD(.3),PD,seg=8),.002); IK(cyl(.055,.016,(0,0,-.36),GOLD(.25),PD,(pi/2,0,0),seg=24),.004)
    SMK=[plane(1,1,(0,0,-9),emat('#c8d4ea',.35,.5,tex='puff',alphatex=True).copy()) for _ in range(7)]; [setattr(o,'visible_shadow',False) for o in SMK]; light('AREA',(1.8,-1.4,2.8),60,'#7f9fe0',.9,(0,1,.8)); light('AREA',(-1.0,-2.0,1.0),10,'#a8c0ff',.7,(0,1,.4)); T1=A('dies',77.42); c=Cam(38)
    def u(t,k):
        on=1-ss(t,T1,T1+.10); w=1-.5*ss(t,T1-.2,T1); flick(C[1],C[2],t,(34*w)*on,on); a=.24*(1-ss(t,.2,T1+.05)); PD.rotation_euler=(0,a*math.sin(t*6.5),0); q=min(t,T1); 
        for h_,an,l in zip(HD,(2.95,5.02+.12*q),(.10,.14)): h_.rotation_euler=(0,an,0); h_.location=(.5*l*math.sin(an),-.060,.5*l*math.cos(an))
        for i,o in enumerate(SMK): d=t-T1-.07*i; o.location=(-1.18+.05*math.sin(d*5+i),.40,1.02+.55*d) if d>0 else (0,0,-9); s_=.05+.22*max(0,d); o.scale=(s_,1,s_*1.5); o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=.5*max(0,1-d/.75)
        z=glide(k); c.look((-.45+.25*z,-2.75+.55*z,1.62-.10*z),(-.28-.05*z,1.0,1.08),-.02+.03*z)
    return u
@shot
def s_cof4():   # жесть, красное дерево, свинец, снова красное дерево
    sky('#141a28',.5); floor(12,12,mat(tex='concrete',rough=.9,tint='#a8b0c4'),(0,0,0),.5); MT=(TIN(),MAHO(),LEAD(),MAHO()); KS=(.70,.80,.90,1.0); ZS=(.10,.07,.04,.0); HS=(.26,.35,.44,.53); [hexbox(k_,h,m,None,(0,0,z)) for k_,h,m,z in zip(KS,HS,MT,ZS)]; WH=mat('#cdbf9e',rough=.8,sheen=.4); IK(box((.40,1.15,.04),(0,-.05,.17),WH,.02),.005); bic(None,(0,.18,.02),(-.4,0,0),.62); LD=[hexlid(k_*(.985 if i<3 else 1),m,None,(0,0,3),.045,nails=1 if i==3 else 0) for i,(k_,m) in enumerate(zip(KS,MT))]; Z1=[z+h-.0 for z,h in zip(ZS,HS)]; TS=[A('cof4',x) for x in(78.24,78.46,78.68,78.90)]; DU=[dcloud(6,.5,i+3,'#e8dcc8',.22,.6) for i in range(4)]; light('AREA',(-1.8,-1.6,2.8),190,'#ffd9a8',.6,(0,0,.3)); light('AREA',(1.8,1.2,2.4),110,'#8fb4ff',.7,(0,0,.3)); c=Cam(34)
    def u(t,k):
        s2=0
        for i,(l,T) in enumerate(zip(LD,TS)): e=ei(t,T-.17,T); b=.05*math.sin(cl((t-T)/.09)*pi); l.location=(0,0,Z1[i]+1.9*(1-e)+(b if t>T else 0)) if t>T-.17 else (0,0,9); l.rotation_euler=(.35*(1-e),.25*(1-e)*(-1)**i,0); s2+=shk(t,T,.022,13); DU[i](t-T,((-1)**i*.75,-.5,.12),.6,((-1)**i*.5,-.3,.05))
        q=glide(k); c.look((-1.05+.55*q,-2.35+.25*q,2.05+.10*q+s2),(0,-.02,.34+s2),-.10+.14*q)
    return u
def grave(night=False,slab_=True,front=False):
    floor(60,60,mat(tex='grass',rough=1,bump=.2),(0,0,0),.4); land(hf=ridges(8,16,10,-.6),loc=(0,50,-.1)); [setattr(x,'location',x.location) for x in ()]; r=railing(2.4,3.5,None,front=front); w,uw=willow(None,(-1.75,1.55,0),1.0,3); return r,w,uw
@shot
def s_slab():   # плита без имени
    dayk(.8,sun=(5,6,-3.4),c='#ffd8a0',sk=('#e8c4a0','#6a88b8')); r,w,uw=grave(); sb=slab(); p=RC(2); p.root.location=(1.62,.35,0); p.root.rotation_euler=(0,0,-1.25); m=musket(); LF=[IK(prism([(0,-.05),(.016,0),(0,.05),(-.016,0)],.003,mat('#9ab04a',rough=1),None,(0,0,-9)),.002) for _ in range(9)]; T1=A('slab',80.10); c=Cam(36); light('AREA',(-1.6,-2.4,2.6),30,'#ffe2b8',.8,(0,0,.4))
    def u(t,k):
        uw(t,1); p.live(t,(0,-.6),.45,k=.2,pitch=.30); shoulderarms(p,m); p.solve()
        for i,o in enumerate(LF): d=(t*.62+i*.23)%1.6; X=-.9+.26*i; o.location=(X+.55*d+.10*math.sin(t*3+i*2),-.7+.22*((i*5)%7)+.05*math.sin(t*2+i),max(.175 if abs(X+.55*d)<.55 else .02,2.1-1.7*d)); o.rotation_euler=(t*2+i,.6*math.sin(t*3+i),i)
        q=ss(t,.0,T1+.30); z=glide(k); c.look((1.35-1.15*q,-3.7+1.95*q,1.45+1.05*q),(.05-.05*q,.35-.25*q,.80-.70*q),-.04+.10*q-.08*z)
    return u
@shot
def s_nine():   # годы бегут по лицу
    sky_grad(*SKY_D,.9,0,.45); S=light('SUN',(0,0,20),3.0,'#ffe2b4',.03,(4,6,-4)); floor(60,60,mat(tex='grass',rough=1),(0,0,0),.4); land(hf=ridges(3,26,9,-.6),loc=(0,55,0)); P=[ME(),ME(coat='c_old',hat=False,hair='slick' if 0 else 'short',hc='#8a5434',skin='b2'),ME(True,hat=True)]; L=light('AREA',(-1.2,-1.8,2.1),24,'#ffe4c0',.6,(0,0,1.5)); CL=cloudp(7,9,70,(12,30),(-50,50),(7,12),'#fff2e0',.95,.55); TS=[A('nine',81.86),A('nine',82.34)]; c=Cam(45)
    def u(t,k):
        CL(t,26); s=0 if t<TS[0] else 1 if t<TS[1] else 2; d=min(abs(t-x) for x in TS); v=ss(d,.0,.11); a=t*7.5; S.data.energy=3.2*v*(.55+.45*math.sin(a)); S.rotation_euler=V((-9*math.cos(a*.5),5,-5)).to_track_quat('-Z','Y').to_euler(); L.data.energy=26*v+.4
        for i,p in enumerate(P): p.live(t,(0,-.02),(.10,.16,.24)[i],k=.15,blink=False,pitch=(0,.03,.05)[i],roll=.02*i); p.face(smile=(.0,-.3,-.55)[i]); p.solve(); hide(p.root,i!=s)
        q=glide(k); c.look((-.10+.14*q,-1.75+.30*q,1.52),(0,0,1.53),.03-.05*q)
    return u
def gnight(k=1.0,m=1.0,rainy=True): sky_grad('#26364e','#0a1020',k,0,.42); moonl(m,(6,6,-6),'#a8c0e8')
@shot
def s_open():   # 1840: плиту поднимают
    gnight(1.0,1.2); r,w,uw=grave(front=False); box((1.14,2.24,.02),(0,0,.012),emat('#040305',1),0); H=empty((0,1.1,.02)); slab(H,(0,-1.1,0)); P=[FR(0),FR(1),FR(2)]; [(setattr(p.root,'location',l),setattr(p.root,'rotation_euler',(0,0,a))) for p,l,a in zip(P,((-1.02,-.75,0),(1.02,-.70,0),(.95,1.1,0)),(1.5,-1.5,-2.4))]; RP=[IK(tube([(0,0,0)]*5,.018,mat('#c8a468',rough=1),smooth=True),.003) for _ in range(2)]; LM=[lampp(None,l,p_) for l,p_ in(((-1.12,.55,1.05),30),((1.16,-.0,1.02),26))]; DU=dcloud(10,1.0,6,'#c8bca8',.45,1.2); light('AREA',(-1.6,-2.4,2.3),36,'#ffc080',.7,(0,0,.6)); T1=A('open',83.22); c=Cam(37)
    def u(t,k):
        uw(t,1.6); a=.95*ss(t,T1-.18,T1+.62)+.02*math.sin(t*31)*(t>T1-.1)*(t<T1+.6); H.rotation_euler=(-a,0,0); bpy.context.view_layer.update(); DU(t-T1+.12,(0,-.9,.25),.8,(0,-.6,.3))
        for i,(p,rp) in enumerate(zip(P[:2],RP)): sg=(-1,1)[i]; p.live(t,(0,-.3),k=.15,lean=-.16*ss(t,T1-.25,T1+.1),pitch=.12,anger=.6); p.face(smile=-.5,open=.10); e=H.matrix_world@V((sg*.52,-2.15,.10)); wh(p,0,V(p.root.location)+V((sg*(-.30),.05,1.02))); wh(p,1,V(p.root.location)+V((sg*(-.36),-.05,1.10))); p.solve(); bpy.context.view_layer.update(); h=p.arm[1][2].matrix_world@V((0,0,-.05)); setpts(rp,[tuple(e.lerp(h,x)+V((0,0,-.06*math.sin(x*pi)))) for x in np_(0,1,5)])
        P[2].live(t,(-.1,-.5),pitch=.2,k=.2); P[2].solve(); q=glide(k); s2=shk(t,T1-.05,.010,6); c.look((-.95+.55*q,-3.6+.5*q,1.95+s2),(0,-.1,.72+.08*q),-.03+.05*q)
    return u
@shot
def s_called():   # чиновник зовёт тебя к гробу
    gnight(1.1,1.4); floor(40,40,mat(tex='grass',rough=1),(0,0,0),.4); land(hf=ridges(8,16,10,-.6),loc=(0,50,-.1)); y=ME(True); f=FR(1,True); f.root.location=(.62,-.62,0); f.root.rotation_euler=(0,0,pi-.75); lg,ll=lampp(None,(0,0,0),34); light('AREA',(-1.3,-1.8,2.2),24,'#ffc890',.6,(0,0,1.5)); light('AREA',(1.5,1.4,2.4),30,'#8fb4ff',.7,(0,0,1.6)); BL=[lampp(None,(-1.4+.8*i,4+i,1.3),0) for i in range(4)]; w,uw=willow(None,(-1.9,3.6,0),1.0,5); T1=A('called',84.86); c=Cam(41)
    def u(t,k):
        uw(t,1.5); f.live(t,(0,0),k=.3,lean=.12,yaw=.05); f.R=V((.32,-.30,1.22+.05*math.sin(t*10))); f.eh[1]=V((.8,.1,-.5)); f.hr[1]=(-1.3,0,0); f.solve(); a=ss(t,T1-.1,T1+.12); y.live(t,(.55*(1-a),-.05),.10,k=.2,yaw=.26*(1-a),brow=.75*a,pitch=-.03*a,lean=-.05*a); y.face(smile=-.2,open=.18*a); y.R=V((.33,-.30,1.16)); y.solve(); bpy.context.view_layer.update(); lg.location=y.arm[1][2].matrix_world@V((0,-.02,-.08)); q=glide(k); c.look((-.32+.26*q,-2.15+.32*q,1.58),(.05-.03*q,0,1.52),-.03+.04*q)
    return u
@shot
def s_every():   # страницы листаются: Видел. Видел. Видел.
    sky('#100a0c',.35); fast(2,1,4); box((4,4,.1),(0,.3,-.055),mat(tex='wood_desk',rough=.4,bump=.12,tint='#8a5c40'),0,uv=.9); light('AREA',(-.9,-1.0,1.4),24,'#ffd09a',.4,(0,-.1,0)); light('AREA',(1.2,.5,1.0),10,'#8fb4ff',.5,(0,0,0)); W_,H_=.94,1.33; IK(box((W_+.05,H_+.05,.04),(0,0,.0),mat('#6a2a20',rough=.7),.01),.006); IK(box((W_,H_,.05),(0,0,.035),mat('#e0d2aa',rough=.95),.003),.004); N=11; PG=[]; n=12
    def leaf(tex,z):
        vs=[(-W_/2+W_*i/n,y,z) for y in(-H_/2,H_/2) for i in range(n+1)]; fs=[(i,i+1,n+2+i,n+1+i) for i in range(n)]; o=obj('lf',mesh(vs,fs,[[(i/n,0),((i+1)/n,0),((i+1)/n,1),(i/n,1)] for i in range(n)]),mat(tex=tex,rough=.9)); return IK(o,.0022)
    for j in range(N+1): PG.append(leaf('jr_f%d'%(j%3) if j<N else 'jr_f2',.066+.0006*(N-j)))
    T0_,DT=.12,.105; c=Cam(40)
    def u(t,k):
        for j,o in enumerate(PG[:-1]):
            q=ss((t-T0_-DT*j-.03*max(0,j-7)**1.5)/.26); z0=.066+.0006*(N-j)*(1-q)+.0006*j*q
            for iy in(0,1):
                for i in range(n+1): r=W_*i/n; a=pi*q; bend=.9*math.sin(q*pi)*(i/n); an=a-bend*.8; o.data.vertices[iy*(n+1)+i].co=(-W_/2+r*math.cos(an) ,(-H_/2,H_/2)[iy],z0+r*math.sin(an)*(.0 if q in(0,1) else 1))
            o.data.update()
        q=glide(k); c.look((-.06+.12*q,-.98+.12*q,1.30-.28*q),(-.02,.02,0),.10-.16*q)
    return u
@shot
def s_rain():   # полночь, дождь, шатёр над могилой
    gnight(1.15,1.2); floor(60,60,mat(tex='grass',rough=.7,bump=.2,tint='#9ab0a8'),(0,0,0),.4); land(hf=ridges(8,16,11,-.6),loc=(0,50,-.1)); T=tent(None,(0,1.0,0)); light('AREA',(-2.2,-3.4,2.6),110,'#ffc890',1.0,(0,1,.9)); LS=[lampp(None,(x,-.7+1.0,2.35),p_) for x,p_ in((-1.3,40),(1.3,40))]; light('POINT',(0,1.0,2.2),120,'#ffb868',.3); IK(hexbox(1.0,.5,MAHO(),None,(0,1.0,.35)),.0) if 0 else hexbox(1.0,.46,MAHO(),None,(0,.95,.42)); hexlid(1.0,MAHO(),None,(0,.95,.88),nails=1); [IK(box((1.1,.10,.42),(0,y,.21),mat(tex='wood_dark',rough=.9),.01),.007) for y in(.25,1.55)]; P=[FR(1,True),FR(0),FR(2),FR(1),ME(True)]; X=((-1.15,1.3,1.3),(1.15,1.25,-1.3),(-.85,2.2,.5),(.85,2.2,-.5),(-1.05,.1,2.0)); [(setattr(p.root,'location',(x,y,0)),setattr(p.root,'rotation_euler',(0,0,a))) for p,(x,y,a) in zip(P,X)]; w,uw=willow(None,(-3.0,2.6,0),1.25,3); w2,uw2=willow(None,(3.6,3.4,0),1.1,6); SP=light('SUN',(0,0,20),0,'#cfe0ff',.05,(5,6,-6)); T1=A('rain',88.20); c=Cam(35)
    def u(t,k):
        uw(t,2.6); uw2(t+1,2.6); f=max(math.exp(-max(0,t-T1)*14)*(t>T1),.7*math.exp(-max(0,t-T1-.13)*10)*(t>T1+.13)); SP.data.energy=7*f
        for i,p in enumerate(P): p.live(t,(0,-.4),.1,k=.25,pitch=.22); p.solve()
        q=glide(k); c.look((-1.6+1.0*q,-7.4+1.2*q,1.55+.25*q),(-.05,1.0,1.75),-.03+.04*q)
    return u
@shot
def s_lidup():   # глазами из гроба
    sky_grad('#26364e','#0a1020',1.0,0,.42); hexbox(1.0,.50,mat('#cdbf9e',rough=.8,sheen=.4),None,(0,0,0)); H=empty((.36,0,.50)); hexlid(1.02,mat(tex='shutw',rough=.9),H,(-.36,0,0)); P=[ME(True),FR(1,True),FR(0)]; X=((-.05,1.02,0),(1.12,.05,-pi/2),(-1.14,-.05,pi/2)); [(setattr(p.root,'location',(x,y,-.25)),setattr(p.root,'rotation_euler',(0,0,a))) for p,(x,y,a) in zip(P,X)]; T=tent(None,(0,.2,.1),4.2,3.6,3.0); lg,ll=lampp(None,(0,0,0),42); light('AREA',(-.9,-.9,2.0),24,'#ffc890',.6,(0,.9,1.4)); DU=dcloud(8,.6,4,'#d8ccb8',.4,1.2); T1=A('lidup',88.98); c=Cam(24)
    def u(t,k):
        a=2.0*ss(t,T1,T1+.80)+.03*math.sin(t*37)*(t>T1)*(t<T1+.3); H.rotation_euler=(0,a,0); DU(t-T1,(0,0,.45),.6)
        for i,p in enumerate(P): b=ss(t,T1+.40,T1+.85); p.live(t,(0,-.2),.0,k=.12,lean=(.34+.10*b)*(1 if i==0 else .55),pitch=.50 if i==0 else .40,brow=.9*b,blink=False,roll=.06*(1-i)); p.face(open=(.10+.28*b)*(i!=1),w=.7,smile=-.1); p.solve()
        y=P[0]; y.R=V((.34,-.44,1.20)); y.solve(); bpy.context.view_layer.update(); lg.location=y.arm[1][2].matrix_world@V((0,-.02,-.08)); q=glide(k); c.look((.02,-.62+.05*q,.12+.10*q),(.0,.20+.10*q,1.6),pi+.05-.08*q if 0 else .05-.08*q)
    return u
def body():   # он лежит в белом атласе; шляпа на коленях
    sky('#1a2236',.4); WH=mat('#cdbf9e',rough=.8,sheen=.4); hexbox(1.12,.52,WH,None,(0,0,0)); hexbox(1.22,.50,MAHO(),None,(0,0,-.02)); IK(box((.80,2.1,.05),(0,0,.05),WH,.02),.005); IK(box((.52,.40,.14),(0,.66,.12),WH,.06,seg=4),.006); p=NB(hat=False,skin='b1',hands=('flat','flat')); liev(p,0,-.86,.28); inkhand(p); [IK(tube([(.064*math.sin(a)*math.cos(-.30-.22*math.cos(a)),-.064*math.cos(a)*math.cos(-.30-.22*math.cos(a)),.064*math.sin(-.30-.22*math.cos(a))) for a in np_(-1.05,1.05,9)],.0046,mat('#1a1010',rough=.9),e_[0],smooth=True),.0004) for e_ in p.eyes]; bic(None,(0,-.86,.24),(-1.1,0,.0),.88); floor(8,8,mat(tex='soil',rough=1),(0,0,-.03),.4); return p
def rest(p,t=0): p.live(0,(0,0),1.0,k=0,blink=False); p.face(smile=.15); p.L=V((-.02,-.235,.86)); p.R=V((.06,-.262,.98)); p.eh=[V((-1,.3,-.2)),V((1,.3,-.2))]; p.solve()
@shot
def s_alive():
    p=body(); light('AREA',(-1.1,.2,2.0),34,'#ffd0a0',.5,(0,.4,.3)); light('AREA',(1.4,.6,1.8),16,'#8fb4ff',.6,(0,.4,.3)); L=light('POINT',(-.9,.9,1.2),26,'#ffb860',.15); c=Cam(40); T1=A('alive',90.43)
    def u(t,k): rest(p); L.location=(-.9+1.0*k,.95,1.15); q=glide(k); c.look((-.12+.10*q,-.02+.12*q,2.55-.35*q),(0,.14+.10*q,.3),.10-.10*q)
    return u
@shot
def s_ink():
    p=body(); light('AREA',(-1.0,-.4,1.8),26,'#ffd0a0',.4,(0,.1,.4)); light('AREA',(1.3,.4,1.5),12,'#8fb4ff',.5,(0,.1,.4)); L=light('POINT',(.8,-.2,1.1),16,'#ffb860',.12); rest(p); bpy.context.view_layer.update(); T1=A('ink',92.68); c=Cam(44)
    def u(t,k): rest(p); bpy.context.view_layer.update(); H=p.arm[1][2].matrix_world@V((0,0,-.085)); L.location=(.8-.5*k,-.2,1.1); q=ss(t,.1,T1-.1); z=back(t,T1-.10,T1+.12,1.2); s2=shk(t,T1,.003,8); d=1.35-.55*q-.36*z-.05*glide(k); c.look(H+V((.10-.06*q,-.42*d,d*.90+s2)),H+V((.0,.10*(1-q),0)),-.08+.10*q)
    return u
# ================================================================ САДОВНИК
@shot
def s_remem():
    gnight(1.0,1.3); land(hf=ridges(8,16,10,-.6),loc=(0,50,-.1)); y=ME(True); L=light('AREA',(-1.1,-1.6,1.4),20,'#ffb870',.5,(0,0,1.5)); light('AREA',(1.4,1.2,2.2),30,'#8fb4ff',.6,(0,0,1.6)); T1=A('remem',94.35); c=Cam(46)
    def u(t,k): a=ss(t,T1-.1,T1+.15); y.live(t,(.35*(1-a),-.35*(1-a)),.12*(1-a),k=.15,blink=t<T1-.3,brow=1.0*a,pitch=.10*(1-a)-.03*a,yaw=.10*(1-a),lean=-.03*a); y.face(open=.05+.20*a,smile=-.2,w=.75); y.R=V((.30,-.10,.95)); y.solve(); q=glide(k); L.data.energy=20*(1+.10*math.sin(t*19)*math.sin(t*7)); c.look((-.20+.20*q,-1.90+.75*q,1.54),(.0,0,1.53),-.04+.05*q)
    return u
def tuckset(nap):   # одинаковый кадр: садовник, потом — он сам
    dayk(.95,sun=(6,6,-3),c='#ffd296',sk=('#f2cfa0','#7a9ac4')); gbase(); garden(((-3,3,1.9),(-3,3,3.0))); L=longwood(); L.location=(-3,7.5,0); p=NB(True,True) if nap else GD(); S=spade(None,(.44,.06,0),(0,-.03,-.1)); light('AREA',(-1.3,-1.9,2.0),30,'#ffe2b8',.6,(0,0,1.2)); return p,S
@shot
def s_hand():   # всё ближе к руке за жилетом
    p,S=tuckset(False); T1=A('hand',96.55); c=Cam(42)
    def u(t,k): p.live(t,(.1,-.2),.30,k=.15,pitch=.10); tucked(p); wh(p,1,(.44,.03,1.12)); p.eh[1]=V((1,.2,-.2)); p.solve(); q=glide(cl(t/1.35)); c.look((-.15+.17*q,-2.30+1.12*q,1.42-.22*q),(.02+.01*q,0,1.28-.24*q),-.03+.03*q)
    return u
@shot
def s_so():   # …вот так
    p,S=tuckset(True); T1=A('so',97.27); T2=A('so',97.72); c=Cam(42)
    def u(t,k): a=ss(t,T2-.05,T2+.10); p.live(t,(.0,-.1*(1-a)),.34-.10*a,k=.12,pitch=.12*(1-a)-.03*a,blink=False,anger=.35*a); p.face(smile=-.2+1.3*ss(t,T2+.15,T2+.40),w=.95); tucked(p); wh(p,1,(.44,.03,1.12)); p.eh[1]=V((1,.2,-.2)); p.solve(); q=ss(t,T1+.10,T1+.62); z=glide(k); c.look((.02-.02*q,-1.18-.42*q+.05*z,1.20+.24*q),(.03-.03*q,0,1.04+.40*q),.0+.02*z)
    return u
# ================================================================ ДЫРКА В ТВОЕЙ СТАВНЕ
def cottage(open_=0,hole=(1,.30,.62,.030),storm=True):
    W=Win(1.24,1.52,.86,hole,wall='limew',W=(6.4,4.8),tint='#c8a884',shut=('shutwh','shutwh'),sash=False,glass=False,frame_='#8a6a4c'); W.set(open_,open_); M=mat(tex='limew',rough=.95,tint='#c8a884'); box((6.4,.1,4.8),(0,4.6,2.4),M,0,uv=.4); [box((.1,5,4.8),(s*2.5,2.3,2.4),M,0,uv=.4) for s in(-1,1)]; floor(6.4,6,mat(tex='wood_desk',rough=.7,tint='#6a4a36'),(0,2.2,0),.6); [IK(box((.16,5,.18),(x,2.2,3.35),mat(tex='wood_dark',rough=.9),.02),.010) for x in(-1.5,0,1.5)]; return W
@shot
def s_home():
    sky('#141c30',.4); M=mat(tex='limew',rough=.95,tint='#c8a884'); e=doorset(0,1.06,2.14,'limew'); floor(6,6,mat(tex='wood_desk',rough=.7,tint='#6a4a36'),(0,-2.8,0),.6); box((8,.1,6),(0,1.6,2),emat('#1c2c4c',.5),0); [box((.1,6,4.8),(s*2.4,-2.8,2.4),M,0,uv=.4) for s in(-1,1)]; y=ME(True); lg,ll=lampp(None,(0,0,0),46); IK(box((.9,.06,.05),(1.25,-.10,1.78),mat(tex='wood_dark',rough=.8),.01),.005); D=[IK(sph(.010,(0,0,-1),mat('#cfe2f4',rough=.05,spec=1,emit=.2),None,(.7,.7,1.7),8),.002) for _ in range(8)]; light('AREA',(-1.4,-2.6,2.6),26,'#ffc080',.7,(0,-.5,1.3)); light('AREA',(.2,1.2,2.2),50,'#8fb4ff',.6,(0,-.3,1.0)); T1=A('home',98.98); c=Cam(37)
    def u(t,k):
        a=ei(t,T1-.32,T1); e.rotation_euler=(0,0,-1.45*(1-a)-.03*math.exp(-max(0,t-T1)*12)*abs(math.sin(max(0,t-T1)*30))*(t>T1)); y.root.location=(.12,-.78,0); y.root.rotation_euler=(0,0,.12); b=ss(t,T1-.05,T1+.18); y.live(t,(-.3+.3*b,0),.05,k=.4,lean=-.07*b+.05,brow=.8,pitch=-.05*b,yaw=-.35*(1-b),dz=.012*math.sin(t*11)); y.face(open=.18+.10*math.sin(t*11),w=.7); y.R=V((.33,-.26,1.10)); y.L=V((-.36,.10,1.05)).lerp(V((-.40,.22,1.02)),b); y.solve(); bpy.context.view_layer.update(); lg.location=y.arm[1][2].matrix_world@V((0,-.02,-.08))
        for i,o in enumerate(D): d=(t*1.6+i*.31)%1; o.location=(.12+.16*math.sin(i*2.4),-.80-.14*math.cos(i*2.4),1.62-1.6*d*d)
        q=glide(k); s2=shk(t,T1,.014,8); c.look((-.35+.25*q,-3.35+.45*q,1.55+s2),(.08,-.4,1.36+s2),.03-.04*q)
    return u
@shot
def s_lock():
    sky('#0c1020',.4); fast(2,1,4); box((2.4,.08,2.4),(0,.06,0),mat(tex='shutw',rough=.85,tint='#a89078'),0,uv=.9); box((.05,.05,2.4),(.21,.0,0),mat('#120c0a',rough=1),0); IK(box((.40,.10,2.4),(.42,.03,0),mat(tex='limew',rough=.95,tint='#c8a884'),.01),.006); IK(box((.07,.07,.13),(.28,-.04,.0),METAL('#4a4640',.45),.008),.004); g,ub=bolt(None,(0,.0,0)); h=armprop('fist','c_olds','skin_b3',1); light('AREA',(-.8,-1.1,.9),30,'#ffc080',.3,(0,0,0)); light('AREA',(.9,-.7,-.5),12,'#8fb4ff',.4,(0,0,0)); T1=A('lock',99.92); c=Cam(48)
    def u(t,k): a=ei(t,T1-.20,T1); e=.010*math.exp(-max(0,t-T1)*22)*math.sin(max(0,t-T1)*60)*(t>T1); ub(a+e); x=-.10+.20*a-.16; q=ss(t,T1+.16,T1+.38); h.location=(x-.035-.10*q,-.125-.18*q,.045-.05*q); orient(h,(.55,.62,-.30),.6); z=glide(k); s2=shk(t,T1,.006,12); c.look((-.10+.10*z,-1.0+.14*z,.10+s2),(.02,0,.0+s2),.06-.07*z)
    return u
@shot
def s_close():   # закрываешь ставни изнутри
    gnight(1.5,1.6); W=cottage(2.4); floor(40,30,mat(tex='grass',rough=1),(0,-15,-.02),.4); [leafb(None,(x,-7-y_,.9),1.2,i+4,'leafd') for i,(x,y_) in enumerate(((-2,0),(1.6,1),(3.4,0)))]; y=ME(True,hat=False); y.root.location=(0,.66,.06); light('AREA',(-1.4,2.8,2.4),46,'#ffc080',.7,(0,.5,1.4)); light('AREA',(1.5,2.4,1.6),14,'#ff9a50',.6,(0,.5,1.4)); SP=light('SUN',(0,0,20),0,'#cfe0ff',.05,(2,9,-6)); T1=A('close',101.06); T0_=A('close',100.62); c=Cam(37)
    def u(t,k):
        f=math.exp(-max(0,t-.10)*12)*(t>.10); SP.data.energy=9*f; a=ss(t,T0_-.10,T1)**1.3; e=.05*math.exp(-max(0,t-T1)*14)*abs(math.sin(max(0,t-T1)*30))*(t>T1); th=2.3*(1-a)+e; W.set(th,th*.97); y.live(t,(0,0),k=.2,lean=.18*(1-a)+.02,yaw=.25*math.sin(cl(t/T0_)*pi)*(t<T0_)); 
        for i,(h,sd) in enumerate(W.L): r=.50; X=cl(h.location.x+sd*r*math.cos(th),-.50,.50); Y=max(h.location.y-r*math.sin(th),-.30)+.05; wh(y,i,(X,Y,1.42))
        y.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; y.solve(); q=glide(k); s2=shk(t,T1,.010,9); c.look((-1.25+.35*q,2.75-.15*q,1.72+s2),(.05,.2,1.44+s2),-.03+.05*q)
    return u
@shot
def s_hole2():   # лунный луч из ставни — тебе в спину
    gnight(1.0,1.4); W=cottage(0); H=W.hole; y=ME(True,hat=False); y.root.location=(-.34,1.30,0); y.root.rotation_euler=(0,0,pi); cs=candle(None,(-1.05,1.7,.95),.16,16); IK(box((.7,.5,.05),(-1.15,1.75,.76),mat(tex='wood_desk',rough=.6),.01),.006); [IK(box((.05,.05,.74),(-1.15+x,1.75+z,.37),mat(tex='wood_desk',rough=.6),.005),.004) for x in(-.3,.3) for z in(-.2,.2)]; g,m=hbeam(tuple(H+V((0,.03,0))),tuple(H+V((-.62,2.6,-.10))),.026,.075,1.0,.085,'#cfe0ff'); light('AREA',(-1.5,2.9,2.4),26,'#ffc080',.6,(-.2,1.2,1.4)); light('AREA',(1.6,1.8,2.2),10,'#8fb4ff',.7,(0,.6,1.4)); LB=light('SPOT',tuple(H+V((.05,-.3,.01))),60,'#cfe0ff',.01); LB.data.spot_size=.35; aimL(LB,H+V((-.24,1,-.04))); hd=disc(.030,H+V((0,-.03,0)),emat('#dfeaff',6)); hd.rotation_euler=(0,0,pi); T1,T2=A('hole2',102.10),A('hole2',102.83); c=Cam(40)
    def u(t,k):
        a=ss(t,T1-.05,T1+.42); y.live(t,(-.85*a,0),.05,k=.2,yaw=-.85*a,brow=.9*a,blink=t<T1-.2,twist=-.18*a); y.face(open=.05+.12*a,smile=-.3,w=.7); y.solve(); flick(cs[1],cs[2],t,16); q=ei(t,T2-.32,T2+.02)*.86+.14*eo(t,T2+.02,T2+.40); s2=shk(t,T2+.02,.010,8); z=glide(k); p0=V((.12+.10*z,3.35-.20*z,1.60)); p1=H+V((-.01,.50,.02)); c.look(p0.lerp(p1,q)+V((0,0,s2)),V((-.10,.9,1.46)).lerp(H,ss(t,T2-.32,T2-.06)),.03-.04*z)
    return u
@shot
def s_out():   # снаружи под твоим окном — старик в соломенной шляпе, рука за жилетом
    gnight(1.35,1.9); W=Win(1.24,1.52,.86,(1,.30,.62,.030),wall='limew',W=(7,4.2),tint='#a89a8c',shut=('shutwh','shutwh'),sash=False,glass=False,frame_='#8a6a4c'); floor(40,30,mat(tex='grass',rough=.8,bump=.2),(0,-14.9,0),.4); box((1.3,.02,1.6),(0,.30,1.6),emat('#ffb860',1.5),0); H=W.hole; g=GD(hc='#8a8074',skin='b4'); g.root.rotation_euler=(0,0,pi+.0); S=spade(None,(-.62,-.32,0),(-.22,0,.1)); [leafb(None,(x,-.5,.3),.5,i+5,'leafd',(1.2,.8,.9)) for i,x in enumerate((-2.0,2.1,-2.9))]; IK(box((7.4,.8,.14),(0,-.25,3.1),mat(tex='roofq',rough=.9,tint='#5a6478'),.02),.012); light('AREA',(2.4,-2.2,2.4),44,'#9dbcff',.7,(.2,-.7,1.3)); land(hf=lambda x,y:ridges(6)(y-20,-x+22),loc=(-60,-10,0),w=110,d=110); moon((-40,-9.5,14.5),2.6,pi/2+.0); light('POINT',tuple(H+V((.10,-.16,.02))),2.2,'#ffb860',.03); light('SPOT',tuple(H+V((0,.3,0))),12,'#ffb860',.02).rotation_euler=(-pi/2+.0,0,0); T1=A('out',103.95); c=Cam(38)
    def u(t,k):
        q=ss(t,.0,T1+.25); g.root.location=(H.x-.05,-1.12+.50*q,0); g.live(t,(0,0),.15,k=.15,lean=.05+.13*q,pitch=-.04*q); tucked(g); legs(g); g.R=V((.30,-.05,.80)); g.solve(); z=glide(k); c.look((H.x+2.05-.25*z,-.34,1.42),(H.x-.12,-.66+.04*z,1.27),-.02+.03*z)
    return u
@shot
def s_last():   # изнутри: луч гаснет, в дырке открывается старый глаз
    gnight(1.0,1.0); W=cottage(0); H=W.hole; E=BigEye(None,tuple(H+V((0,-.060,0))),.030,'skin_b3','#5d7288',red=1); E.g.rotation_euler=(0,0,pi); L=light('AREA',tuple(H+V((.14,.46,.14))),.95,'#ffc890',.10,tuple(H)); light('AREA',(.2,1.3,2.0),5,'#ffb068',.5,tuple(H)); MN=disc(.045,H+V((0,-.34,0)),emat('#dfeaff',5)); MN.rotation_euler=(0,0,pi); g,m=hbeam(tuple(H+V((0,.03,0))),tuple(H+V((-.10,1.2,-.02))),.026,.05,1.0,.07,'#cfe0ff'); T0_,T1=A('last',104.84),A('last',105.28); c=Cam(56)
    def u(t,k):
        d=ss(t,T0_-.06,T0_+.06); hide(MN,d>.5); hide(g,d>.6); m.node_tree.nodes['MX'].inputs[0].default_value=.07*(1-d); hide(E.g,t<T0_-.02); E.g.location=H+V((.06*(1-ss(t,T0_-.02,T0_+.16)),-.060-.03*(1-ss(t,T0_,T0_+.2)),0)); o=back(t,T1-.02,T1+.12,1.0)*(1-.6*math.sin(cl((t-T1-.42)/.14)*pi)*(T1+.42<t<T1+.56)); E.open(max(0,o)); E.look(-.34*(1-ss(t,T1+.20,T1+.27)),.02*nz(t*7,2)); z=back(t,T1-.02,T1+.12,.9); q=glide(k); s2=shk(t,T1,.002,8); c.look(H+V((.03-.03*q,.50-.06*q-.13*z,.006+s2)),H,-.03+.04*q)
    return u
