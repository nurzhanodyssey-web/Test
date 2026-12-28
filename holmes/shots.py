# Планы серии «Доктор Холмс: пять дверей», Чикаго 1893
import shots_old as SO
from shots_old import up,lerp,shk,put,ORD
from hh import *
import hh
SH.clear()
from meta import M as ML
def mix(a,b,k): return a+(b-a)*k if isinstance(a,(int,float)) else V(a)*(1-k)+V(b)*k
A_=lambda e,x,y,z,l=.5,c='#ffc890',to=(0,1,1.2): light('AREA',(x,y,z),e,c,l,to)
def runner(p,t,x,y,yaw,ph,**k): put(p,x,y,yaw); runlive(p,t,ph,**k)
def shk(t,t0,a=.02,f=60,d=9): return a*math.exp(-max(0,t-t0)*d)*math.sin((t-t0)*f) if t>=t0 else 0
def hide(root,h): [setattr(o,'hide_render',bool(h)) for o in grp(root)]
def arms(p,L=None,R=None,e=None):
    if L: p.L=V(L)
    if R: p.R=V(R)
    if e: p.eh=[V(e[0]),V(e[1])]
SCARE=dict(lid=-.05,brow=1,blink=False,k=.2)
def smirk(p,s=.8): p.grin(s)
def moust(p):
    try: grinrig(p); return True
    except Exception as e: print('grin',e); p.grin=lambda s: p.face(smile=s); return False
def keyhand(p,i=1,s=1.0): k,t=key(p.body,s); return k
def putkey(k,p,i=1,sw=0,off=(0,-.035,-.05)): k.location=(p.R if i else p.L)+V(off); k.rotation_euler=(0,sw,0)
# ================================================================ РУЛЕТКА: колба пуста, внутри качается ключ
def rouset(T1,win_k='ho'):
    sky('#120608',.35); s=bpy.context.scene; C=caps9(); a=AXM(); glint(a,2.6); a.solve(); C['ax']=group(a.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); wn=emat('#ff2a1c',5).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SP=1.22; R_=['la','zo','q2','jr','ax','la','q1','zo','ax','jr','q2','la','zo','WIN','jr','q1','ax','zo','la']; WI=R_.index('WIN'); O={}
    for i,k in enumerate(R_):
        g=empty((i*SP,0,0),row); q=k[0]=='q'; X=k=='WIN'; e=wn if X else red if q else wht; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),e,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),e,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]; n='pl_'+('q' if q else 'ho' if X else k); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g)
        if X:   # дверца открыта, внутри на крючке ключ № 13
            dg=O['door']=empty((-.505,0,0),g); IK(loft([(.18,.505,.505),(2.28,.505,.505)],mat('#cfeaf6',rough=.05,alpha=.12,spec=1),empty((.505,0,0),dg),seg=36,cap=False),.004); [IK(torus(.507,.018,(.505,0,z),MT,dg),.004) for z in(.24,2.24)]; O['key'],_=key(g,2.6); O['key'].location=(.06,-.05,1.95); tube([(.06,-.05,2.32),(.06,-.05,2.02)],.008,MT,g); O['g']=g
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.0); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; x0=-.4*SP; x1=-(WI*SP)
    pos=lambda t: x0+(x1-x0)*(1-(1-cl(t/T1))**2.3)
    return s,row,pos,LT,wn,O
@shot
def s_roul():
    T1=1.30; s,row,pos,LT,wn,O=rouset(T1); E=[l.data.energy for l in LT]
    for f in range(-2,160): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33)
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; q=glide(cl(t/T1)); b=ss(t,T1,T1+.1); fl=1 if t<T1 else (.3+.7*(math.sin(t*47)*math.sin(t*31)>-.1))
        for l,e in zip(LT,E): l.data.energy=e*(1-.35*b)*(1 if t<T1 else .6+.4*fl)
        wn.node_tree.nodes['EM'].inputs[1].default_value=.4+6*fl; O['door'].rotation_euler=(0,0,-1.9*ss(t,T1-.25,T1+.12)); O['key'].rotation_euler=(.1*math.sin(t*9),.45*math.exp(-max(0,t-T1)*1.2)*math.cos(t*8),0)
        z=ss(t,T1-.2,T1+.45); p0=(.34-.34*q,-4.3+.3*q,1.62); c.look(mix(p0,(.0,-2.1,1.62),z),mix((0,0,1.50),(.04,0,1.72),z),-.01+shk(t,T1,.03))
    return u
@shot
def s_rent():   # он сзади: рука в перчатке протягивает ключ прямо в камеру
    s,row,pos,LT,wn,O=rouset(1); row.location.x=pos(9); O['door'].rotation_euler=(0,0,-1.9); O['key'].location=(0,9,0); [setattr(l.data,'energy',l.data.energy*.55) for l in LT]; p=HO(hands=('relax','fist')); moust(p); k_=keyhand(p,1,1.55); K=light('AREA',(-.9,-3.0,2.3),36,'#fff0d8',.5,(.1,-1.0,1.55)); R=light('AREA',(1.3,-.2,1.9),60,'#ff2a18',.5,(.1,-1.0,1.55)); c=Cam(33)
    def u(t,k):
        e=ss(t,0,.42); z=ss(t,.62,1.10); put(p,mix(.95,.10,e),mix(-.55,-1.05,e),mix(-.5,0,e)); p.stand(-.03,.03,.03,-.03); p.live(t,(0,.0),.12,blink=t>1.2,yaw=.0,pitch=.10*(1-z)-.02,roll=.10*z,k=.3,lean=.06*z); smirk(p,.15+.85*z); p.L=V((-.26,-.10,.78)); p.R=V((mix(.26,.17,z),mix(-.16,-.50,z),mix(.80,1.22,z))); p.eh=[V((-.6,.5,-.4)),V((1,.2,-.6))]; p.solve(); putkey(k_,p,1,.30*math.sin(t*8)*math.exp(-max(0,t-1)*1.2)); up(c,mix((-.10,-3.1,1.52),(.02,-2.72,1.50),glide(k)),(.10,-1.0,1.56),t,.005,-.03+.05*k)
    return u
@shot
def s_doors5():   # зал с пятью дверьми полукругом; лампы гаснут, у одной дверь дышит светом
    sky('#10141a',.3); fast(2,1,4); floor(9,9,mat(tex='parquet',rough=.25,bump=.1),(0,0,0),.5); N=5; Ds=[]; Lt=[]; R=3.3
    for i in range(N):
        a=(i-2)*.395; g=empty((R*math.sin(a),R*math.cos(a)-.6,0),None,(0,0,-a)); bw=bwall('wall_hh',3.2,[(-.47,.47,0,2.08)],-.70,.70,0,par=g); d=door(g,.92,2.06,num='n%d'%(i+1)); d.location=(-.46,0,0); IK(box((.10,.14,2.14),(-.50,0,1.07),WD('#5a3420'),.01,parent=g),.006); IK(box((.10,.14,2.14),(.50,0,1.07),WD('#5a3420'),.01,parent=g),.006); IK(box((1.2,.16,.12),(0,0,2.13),WD('#5a3420'),.01,parent=g),.006); plane(1.2,2.4,(0,.55,1.1),mat(tex='brick_r',rough=.95,emit=.25,ecol='#000',etex='brick_r') if i!=3 else emat('#fff0c0',3),parent=g); l=light('SPOT',(0,-1.0,3.0),900,'#ffb060',.08,None,60,.6,parent=g); l.rotation_euler=(-.35,0,0) ; l.rotation_euler=(V((0,.3,.9))-V((0,-1.0,3.0))).to_track_quat('-Z','Y').to_euler(); Ds.append(d); Lt.append(l)
    p=HE(); sockless=0; IK(box((9,.2,.4),(0,3.2,3.3),WD('#4a2c1a')),.01); A_(120,0,-3,2.8,1.2); box((9,9,.1),(0,0,3.2),mat(tex='plaster',rough=1,tint='#8a7a68'),0,uv=.4); c=Cam(17); X=light('POINT',(0,0,0),0,'#ffe8a0',.1); ty=[.05,.17,.29,.41,.53]
    def u(t,k):
        put(p,0,.55,pi); p.stand(-.03,.02,.03,-.02); w=.9*math.sin(t*5.2); p.live(t,(w,0),0,yaw=w*.9,twist=w*.25,brow=1,blink=False,k=.2); p.L=V((-.32,-.14,.95)); p.R=V((.32,-.14,.95)); p.solve()
        for i,(d,l) in enumerate(zip(Ds,Lt)): on=ss(t,ty[i],ty[i]+.06); g=ss(t,1.55,1.85) if i!=3 else 0; l.data.energy=1300*on*(1-.85*g); d.rotation_euler=(0,0,-(1.5 if i!=3 else .0)*back(t,1.38+.05*i,1.62+.05*i,1.4)*(t>1.38)-(.16+.05*math.sin(t*9))*(i==3)*ss(t,1.6,1.9))
        up(c,mix((-.45,-2.75,2.2),(.15,-2.45,1.40),glide(k)),mix((0,1.6,1.35),(.05,1.9,1.35),k),t,.006,-.05+.08*k+shk(t,1.5,.02))
    return u
# ================================================================ ЧИКАГО
def fairset(R=9):
    nightsky(.9,'#5a4a86','#101436'); fast(1,1,3); ground(60,90); F=Ferris((2.6,30,0),R); [ginst(fbuild(i%4),(x,24+abs(x)*.5,0),(0,0,0)) for i,x in enumerate((-16,-9.5,14,20.5))]; g=empty((-1.9,9,0)); [IK(cyl(.12,4.6,(s*2.4,0,2.3),mat('#d8c49a',rough=.8),g,seg=12),.02) for s in(-1,1)]; IK(box((5.4,.2,1.5),(0,0,4.6),mat('#a8281e'),.03,parent=g),.03); plane(5.2,1.35,(0,-.12,4.6),mat(tex='sg_fair',rough=.7,emit=.7,ecol='#000',etex='sg_fair'),parent=g); [sph(.07,(-2.6+.4*i,-.16,5.45),emat('#ffe08a',14),g,seg=8) for i in range(14)]; r=random.Random(3); BL=[(sph(.32,(r.uniform(-7,7),r.uniform(8,22),r.uniform(3,9)),mat(('#c8302a','#e0a030','#3a6aa8')[i%3],rough=.3),None,(1,1,1.2),14),r.uniform(0,6)) for i in range(12)]; [IK(o,.012) for o,_ in BL]; moonlight(1.3); A_(900,-3,2,6,4,'#ffb870',(-1,16,3)); return F,BL
def crowd(n,ys,xs,seed=0):   # гуляющие гости: 12 живых кукол, остальные — их копии
    r=random.Random(seed); K=[]; J=[('c_you',0,'light','#a8602a'),('c_wife',1,'pale','#3a2014'),('c_suit',0,'tan','#1c1512'),('c_dress',1,'light','#a8602a'),('c_cop',0,'pale','#6a3a1c'),('c_vest2',0,'light','#b8b2a8'),('c_q5',1,'tan','#1c1512'),('c_q3',0,'light','#6a3a1c'),('c_suit',0,'pale','#a8602a'),('c_wife',1,'tan','#1c1512'),('c_you',0,'tan','#1c1512'),('c_dress',1,'pale','#3a2014')]
    for i,(cl_,w,sk,hc) in enumerate(J): p=Puppet(cl_,sk,hair='bun' if w else 'short',hc=hc,seed=30+i,woman=bool(w),kind='dress' if w else 'uniform',line=.009,beard='mustache' if i in(0,5) else None); (bowler(p,'#2a211c') if not w and i%3==0 else flatcap(p,'#4a3a24') if not w else None); K.append((p,group(p.root),i*.37))
    return [(ginst(K[i%12][1],(r.uniform(*xs),r.uniform(*ys),0),(0,0,r.choice((0,0,pi))+r.uniform(-.4,.4)),r.uniform(.94,1.08)),K[i%12],0) for i in range(n)]
def stepc(C,t):
    for p,_,ph in {id(k[0]):k for _,k,_ in C}.values(): b=p.walk(ph+t*1.15,.18); p.live(t,(0,0),.1,dz=b); p.face(smile=.8); p.solve()
@shot
def s_fair():
    F,BL=fairset(); C=crowd(34,(7,22),(-6,6),2); c=Cam(24); fl=[box((.10,.10,.02),(0,0,0),emat(('#ffd050','#ff5a4a','#7ad0ff')[i%3],3),0) for i in range(40)]; r=random.Random(1); Q=[(r.uniform(-4,4),r.uniform(2,12),r.uniform(0,8),r.uniform(1,2)) for _ in fl]; Y=[o.location.copy() for o,_,_ in C]; Z=[o.rotation_euler.z for o,_,_ in C]
    def u(t,k):
        F.spin(t*.55); [setattr(o,'location',(o.location.x,o.location.y,5+q+2.2*t*(1+.1*q)%6)) for o,q in BL]; stepc(C,t)
        for (o,_,_),y,z in zip(C,Y,Z): o.location=y+V((math.sin(z),-math.cos(z),0))*.8*t
        for o,(x,y,z,v) in zip(fl,Q): o.location=(x+.2*math.sin(t*3+z),y,(z-t*v)%8); o.rotation_euler=(t*5+z,t*3,z)
        up(c,mix((-3.4,-1.5,8.2),(-1.2,-.6,2.0),ss(k)),mix((3.2,30,9.5),(1.6,22,5.4),k),t,.02,mix(.12,-.03,k))
    return u
@shot
def s_year():
    F,BL=fairset(); C=crowd(26,(5,18),(-5,5),5); c=Cam(26); p=HE(hands=('hold','relax')); flatcap(p,'#4a6a4a'); cs=case('#8a3a26',par=p.body); Y=[o.location.copy() for o,_,_ in C]; Z=[o.rotation_euler.z for o,_,_ in C]; A_(60,-1.6,-1.2,2.6,.8,'#ffd0a0',(0,2,1.3)); A_(50,2.2,3.4,2.6,.6,'#ff9a50',(0,2,1.3))
    def u(t,k):
        F.spin(.7+t*.55); stepc(C,t)
        for (o,_,_),y,z in zip(C,Y,Z): o.location=y+V((math.sin(z),-math.cos(z),0))*.8*t
        ph=t*1.5; put(p,.35,2.6-.55*t,0); b=p.walk(ph,.18); w=ss(t,.5,.9)-ss(t,1.4,1.8); p.live(t,(.7*w,.5*w),.0,yaw=.7*w,pitch=-.18*w,brow=.8,dz=b,k=.3); p.face(smile=1,open=.35); p.L=V((-.30,-.02,.70)); p.solve(); cs.location=p.L+V((0,-.02,-.50)); up(c,mix((-.95,-1.3,.80),(-.35,-1.15,1.25),glide(k)),mix((.35,3.0,2.0),(.3,2.4,1.55),k),t,.008,.05-.08*k)
    return u
@shot
def s_crowd():   # толпа несёт тебя к дверям
    F,BL=fairset(); C=crowd(46,(.2,14),(-3.6,3.6),9); c=Cam(25); p=HE(hands=('open','open')); flatcap(p,'#4a6a4a'); [setattr(o,'location',(o.location.x+(.75 if o.location.x>=0 else -.75) if abs(o.location.x)<.7 and o.location.y<4 else o.location.x,o.location.y,0)) for o,_,_ in C]; Y=[o.location.copy() for o,_,_ in C]; cs=case('#8a3a26',par=p.body); A_(60,-1.6,-2.2,2.6,.8,'#ffd0a0',(0,1,1.3))
    def u(t,k):
        F.spin(2+t*.55); stepc(C,t)
        for i,((o,_,_),y) in enumerate(zip(C,Y)): o.location=y+V((0,-.9*t,0)); o.rotation_euler.z=.15*math.sin(i); 
        put(p,.12*math.sin(t*4),1.0-.3*t,.2*math.sin(t*5)); p.walk(t*2,.12); p.live(t,(math.sin(t*6),.1),0,brow=1,blink=False,roll=.12*math.sin(t*5),k=.3); p.face(smile=-.5,open=.4); p.L=V((-.22,-.20,1.72)); p.R=V((.22,-.20,1.72)); p.solve(); cs.location=V((0,-.20,1.66)); cs.rotation_euler=(0,.12*math.sin(t*5),0); up(c,mix((0,-1.2,1.75),(0,-1.9,2.9),ss(k)),mix((0,1,1.45),(0,3.0,1.2),k),t,.015,.10*math.sin(t*3))
    return u
@shot
def s_full():   # «МЕСТ НЕТ» падает прямо перед носом
    chicago(True,lp=200); g=empty((0,2.2,0)); ginst(fbuild(0),(0,4.2,0)); IK(box((1.2,.12,2.3),(0,2.12,1.15),WD('#6a3a20'),.02),.01); p=HE(hands=('hold','relax')); flatcap(p,'#4a6a4a'); cs=case('#8a3a26',par=p.body); S=empty((0,1.95,2.2)); IK(box((1.75,.05,.80),(0,0,-.55),mat('#8e1c1a'),.02,parent=S),.01); plane(1.70,.76,(0,-.03,-.55),mat(tex='sg_full',rough=.6,emit=.35,ecol='#000',etex='sg_full'),parent=S); [tube([(x,0,-.15),(x*.6,0,.6)],.012,mat('#2a2020'),S) for x in(-.6,.6)]; A_(90,-1.6,-1.8,3.0,.8,'#ffb870',(0,1.8,1.6)); c=Cam(27); X=.22
    def u(t,k):
        e=ei(t,0,X); q=t-X; S.location=(0,1.95,2.55+2.2*(1-e)); S.rotation_euler=(-.10*math.exp(-max(0,q)*4)*math.sin(q*20) if q>0 else 0,.12*math.exp(-max(0,q)*2.4)*math.cos(q*13) if q>0 else 0,0); put(p,-.35,1.15,pi-.5+1.7*ss(t,.75,1.15)); p.stand(-.03,.02,.03,-.02); p.live(t,(.2,.5),0,brow=1,lean=-.12*ss(t,X,X+.1)*(1-ss(t,.5,.9)),yaw=.0,pitch=.25*ss(t,1.0,1.3)); p.face(smile=-1,open=.25); p.L=V((-.30,-.02,.70)); p.solve(); cs.location=p.L+V((0,-.02,-.50)); up(c,mix((.55,-1.9,1.05),(.25,-1.5,1.35),glide(k)),mix((0,2,1.75),(-.10,1.8,1.60),k),t,.008,-.05+shk(t,X,.05))
    return u
@shot
def s_street1():   # пустая улица, единственная вывеска горит: ДОКТОР ХОЛМС
    chicago(True,half=2.9,lp=150); ginst(fbuild(2),(0,13,0),(0,0,0),1.0); D_=empty((0,10.85,0)); IK(box((2.9,.14,1.10),(0,0,3.0),mat('#2a1a18'),.02,parent=D_),.02); sg=mat(tex='sg_holm',rough=.6,emit=1.6,ecol='#000',etex='sg_holm'); plane(2.8,1.02,(0,-.09,3.0),sg,parent=D_); IK(box((1.3,.10,2.35),(0,0,1.17),WD('#4a2c1a'),.02,parent=D_),.02); plane(.9,1.9,(0,-.06,1.05),emat('#ffc060',4),parent=D_); w=HO(); put(w,0,10.5,0); [w.L.__init__((-.26,-.1,.78))]; w.solve(); light('SPOT',(0,11,2.0),2600,'#ffb050',.2,(0,4,0),70,.8); p=HE(hands=('hold','relax')); flatcap(p,'#4a6a4a'); cs=case('#8a3a26',par=p.body); light('AREA',(-1.4,-.6,2.6),70,'#8fa8ff',.8,(.2,2,1.2)); r=random.Random(4); RN=[(cyl(.004,.32,(0,0,0),emat('#a8c0ff',.8,.5),seg=4),r.uniform(-3,3),r.uniform(0,9),r.uniform(0,5)) for _ in range(90)]; c=Cam(27)
    def u(t,k):
        b=0; ph=t*1.4; put(p,.45,2.0+.6*t,pi); b=p.walk(ph,.18); p.live(t,(0,.3),0,dz=b); p.L=V((-.30,-.02,.70)); p.solve(); cs.location=p.L+V((0,-.02,-.50)); w.live(t,(0,0),.1,roll=.12*ss(t,.6,1.0)); [setattr(o,'location',(x,y,(z-t*9)%5)) for o,x,y,z in RN]; sg.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6*(.35 if math.sin(t*37)>.72 else 1); up(c,mix((-.75,-1.1,2.1),(-.35,.35,1.45),glide(k)),mix((.1,9,2.0),(.05,10,2.1),k),t,.008,-.04)
    return u
# ================================================================ СТОЙКА
def lobby(k=1,desk_=True,tex_='wall_hh'):
    sky('#1c1612',.35); fast(2,1,4); floor(6,6,mat(tex='tiles_ch',rough=.2,bump=.1),(0,0,0),.6); W=mat(tex=tex_,rough=.95,bump=.12); box((6,.1,3),(0,2.6,1.5),W,0,uv=.5); [box((.1,6,3),(x,0,1.5),W,0,uv=.5) for x in(-2.6,2.6)]; box((6,.03,.18),(0,2.53,.09),WD('#5a3420'),.006); R,ks=keyrack(None,(0,2.52,1.85)); d=desk(); d.location=(0,.95,0); g1,f1=gaslamp(None,(-1.25,2.54,1.9),k); g2,f2=gaslamp(None,(1.25,2.54,1.9),k); A_(46*k,-1.4,-2.0,2.6,1.0,'#ffc48a',(0,1.2,1.3)); A_(24*k,2.0,-1.0,2.2,.8,'#7f9dff',(0,1.2,1.3)); return ks,d
@shot
def s_place():   # Холмс выкладывает ключ на стойку
    ks,d=lobby(); hide(ks[12],1); p=HO(hands=('relax','hold')); moust(p); k_=keyhand(p,1,1.35); c=Cam(30)
    def u(t,k): z=ss(t,.05,.45); put(p,0,1.62,0); p.stand(); p.live(t,(0,-.1),.12,lean=.10+.12*z,pitch=-.06,roll=.10*z,k=.35,brow=.5*z); smirk(p,.25+.45*z); p.L=V((-.32,-.30,1.02)); p.R=V((.14,mix(-.20,-.62,z),mix(1.10,1.42,z))); p.eh=[V((-1,.3,-.2)),V((1,.3,-.4))]; p.solve(); putkey(k_,p,1,.30*math.sin(t*9)*math.exp(-t*.8)); up(c,mix((.45,-1.15,1.32),(.20,-.62,1.46),glide(k)),mix((0,1.4,1.45),(.03,1.3,1.52),k),t,.005,.04-.05*k)
    return u
def hclose(k=1): ks,d=lobby(k); p=HO(hands=('relax','open')); moust(p); return ks,d,p
@shot
def s_polite():   # снимает котелок
    ks,d,p=hclose(); H=p.bow; c=Cam(34)
    def u(t,k): z=ss(t,.02,.26); put(p,0,1.62,0); p.stand(); p.live(t,(0,0),.25*z,pitch=.24*z*(1-ss(t,.55,.8)),lean=.10*z,k=.2,blink=False); smirk(p,.25); h=V((.21,-.12,1.62))+V((.16,-.12,.10))*z; p.R=h; p.L=V((-.20,-.24,1.05)); p.eh=[V((-1,.2,-.3)),V((1,.2,-.1))]; p.solve(); H.location=(.20*z,-.10*z,.10*z); H.rotation_euler=(-.35*z,.55*z,0); up(c,mix((-.25,-.55,1.55),(-.05,-.30,1.60),k),(.05,1.55,1.58),t,.004,.05*k)
    return u
@shot
def s_handsome():   # подкручивает ус, блеск
    ks,d,p=hclose(); hide(p.bow,0); c=Cam(46); S=[plane(.20,.016,(0,0,0),emat('#fff6d0',12)) for _ in range(2)]
    def u(t,k): put(p,0,1.62,.30); p.stand(); p.live(t,(-.5,.0),.20,yaw=-.15,roll=-.10,brow=.9*ss(t,.1,.3),k=.2,blink=False); smirk(p,.35); a=t*13; p.R=V((.135+.012*math.cos(a),-.20,1.415+.012*math.sin(a))); p.L=V((-.2,-.2,1.0)); p.eh=[V((-1,.2,-.3)),V((1,.1,-.5))]; p.solve(); q=max(0,1-abs(t-.42)/.18); [(setattr(o,'location',(.16,1.30,1.70)),setattr(o,'rotation_euler',(0,pi/2*i+t*2,0)),setattr(o,'scale',(q+.001,1,q+.001))) for i,o in enumerate(S)]; up(c,mix((.25,-.25,1.62),(.12,.05,1.63),k),(.03,1.6,1.63),t,.003,-.06)
    return u
@shot
def s_smile():   # улыбка слишком широкая, свет сползает
    ks,d,p=hclose(.7); c=Cam(46); R=light('AREA',(.0,.7,.7),0,'#ff3a1c',.3,(0,1.6,1.65)); T=light('SPOT',(-.2,-.5,2.2),40,'#ffd8a8',.1,(0,1.5,1.65),30,.6)
    def u(t,k): z=ss(t,.10,.95); put(p,0,1.62,0); p.stand(); p.live(t,(0,.0),.16-.22*z,pitch=.02+.08*z,k=.15,blink=False,brow=-.3*z,anger=.0); smirk(p,.25+.9*z); p.R=V((.24,-.2,1.0)); p.L=V((-.24,-.2,1.0)); p.solve(); R.data.energy=22*z; T.data.energy=40*(1-.7*z); up(c,mix((0,-.15,1.56),(0,.42,1.62),glide(k)),(0,1.6,1.645),t,.003,.05*z)
    return u
@shot
def s_key():   # твоя рука забирает ключ
    ks,d,p=hclose(); hide(p.bow,0); me=HE(hands=('relax','hold')); kk,_=key(None,1.25); A_(22,-.6,-.6,2.0,.4,'#ffd8a8',(.05,.8,1.15)); c=Cam(38)
    def u(t,k): e=ss(t,.0,.26); l=ss(t,.42,.78); put(p,0,1.62,0); p.live(t,(0,-.4),.15,lean=.12); smirk(p,.6); p.R=V((.10,-.52,1.10)); p.L=V((-.3,-.3,1.05)); p.solve(); put(me,-.32,-.22,pi-.25); me.stand(); me.live(t,(0,-.3),.05,lean=.18); q=V((.06,.72,1.135)); h=mix(V((.05,.15,.95)),q,e)+V((-.08,-.42,.20))*l; wh(me,1,h); me.solve(); kk.location=V((.07,.74,1.10)) if t<.40 else h+V((0,.02,-.05)); kk.rotation_euler=(-pi/2*.92*(1-l),.25*math.sin(t*9)*l,.4*(1-l)); up(c,mix((.75,-.30,1.72),(.62,-.45,1.62),k),mix((.05,.85,1.12),(.0,.62,1.25),l),t,.005,.08-.05*k)
    return u
@shot
def s_enter():   # коридор: ты у двери 13, Холмс вдалеке кланяется
    D,S=corridor(4,L=9,w=1.7,nums=True); d=D[1]; me=HE(hands=('hold','hold')); cs=case('#8a3a26',par=me.body); h=HO(); put(h,-.35,5.6,0); A_(26,.1,-1.3,2.3,.6,'#ffc890',(0,1.0,1.1)); o=plane(.26,.15,(0,-.055,1.52),mat(tex='n13',rough=.5,emit=.3,ecol='#000',etex='n13'),parent=empty((.43,0,0),d)); c=Cam(24); X=light('AREA',(1.9,.65,1.6),60,'#ffb060',.6,(.4,.6,1.0))
    def u(t,k): d.rotation_euler=(0,0,-pi/2-1.3*ss(t,.05,.45)); q=ss(t,.12,.75); put(me,mix(.20,.62,q),mix(.05,.55,q),pi+mix(.2,-1.0,q)); b=me.walk(t*2,.14); me.live(t,(.3,0),0,dz=b); me.L=V((-.30,-.02,.70)); me.R=V((.26,-.3,.98)); me.solve(); cs.location=me.L+V((0,-.02,-.50)); h.stand(); h.live(t,(0,0),.1,pitch=.3*ss(t,.3,.6),lean=.3*ss(t,.3,.6)); up(c,mix((-.35,-2.1,1.7),(-.42,-1.35,1.5),k),mix((.15,2.0,1.25),(.25,1.6,1.25),k),t,.008,.05-.06*k)
    return u
# ================================================================ КОМНАТА 13
DX=-1.08
@shot
def s_close():   # дверь закрывается (изнутри), щёлк ещё впереди
    P=Room(scr=False,dopen=-1.2); P.cor.data.energy=90; me=HE(hands=('hold','open')); plane(1.6,2.5,(DX,3.4,1.2),mat(tex='wall_hh',rough=.95,emit=.35,ecol='#000',etex='wall_hh')); c=Cam(26)
    def u(t,k): e=ss(t,.10,.72); P.door.rotation_euler=(0,0,-1.25*(1-e)); put(me,-.62,.92,pi-.5*(1-e)+.25); me.stand(-.03,.03,.03,-.03); me.live(t,(-.3,.1),.1,lean=.10); a=1.25*(1-e); h=V((-1.55+.82*math.cos(a),1.72-.82*math.sin(a),1.02)); wh(me,1,h); me.L=V((-.27,-.1,.8)); me.solve(); P.cor.data.energy=90*(1-e); up(c,mix((.75,-1.35,1.45),(.35,-1.0,1.42),glide(k)),mix((-.85,1.4,1.2),(-.95,1.6,1.25),k),t,.005,.03)
    return u
def scrlight(e=60): return light('SPOT',(-.35,.25,2.1),e,'#ffd8a0',.05,(DX,1.8,1.15),46,.5)
@shot
def s_scr1():   # пальцы ползут по царапинам снизу вверх
    P=Room(); P.dim(.55); L=scrlight(70); me=HE(hands=('point','point')); c=Cam(30)
    def u(t,k): z=ss(k,.0,1); put(me,-1.72,1.02,pi-.45+.8); me.stand(); me.live(t,(-.3,-.2+.4*z),0,brow=.8,lean=.12,blink=False); h=mix(V((-1.40,1.70,.80)),V((-1.02,1.70,1.04)),z); h.z+=.03*math.sin(t*7); wh(me,0,h); me.R=V((.27,-.1,.8)); me.solve(); L.data.energy=70*(.8+.2*math.sin(t*23)*math.sin(t*9)); up(c,mix((-.95,.52,.72),(-1.10,.30,.98),glide(k)),mix((-1.20,1.8,.80),(-1.02,1.8,1.00),z),t,.004,.10-.12*k)
    return u
@shot
def s_scr2():   # надпись целиком + лицо в профиль
    P=Room(); P.dim(.45); L=scrlight(95); c=Cam(30); me=HE()
    def u(t,k): L.data.energy=95*(1-.5*(math.sin(t*41)>.86)); put(me,-.50,.62,pi-.55); me.stand(); me.live(t,(-.5,-.2),-.05,brow=1,blink=False,yaw=-.25); me.face(smile=-1,open=.3); up(c,mix((-1.0,-.55,1.20),(-1.04,.10,1.18),glide(k)),(-1.02,1.8,1.17),t,.003,.02-.03*k)
    return u
@shot
def s_click():   # макро: засов защёлкивается сам
    sky('#101014',.3); fast(2,1,4); d=door(None,1.6,2.4,inside=False,knob=False,scr=True,scrw=.01); d.location=(-1.35,.4,-.2); IK(box((.5,.12,2.6),(.52,.40,1.1),WD('#5a3420'),.02),.006); M=mat('#8a8a94',rough=.25,metal=.8); IK(box((.40,.05,.24),(.02,.34,1.0),mat('#3a363c',rough=.4,metal=.6),.012),.005); [IK(cyl(.014,.02,(x,.31,z),M,rot=(pi/2,0,0),seg=8),.003) for x in(-.14,.16) for z in(.91,1.09)]; b=IK(box((.30,.055,.09),(0,.32,1.0),BRS(),.012),.005); IK(box((.10,.09,.18),(.40,.33,1.0),mat('#3a363c',rough=.4,metal=.6),.012),.005); A_(20,-.5,-.6,1.8,.4,'#ffd8a8',(.1,.3,1)); A_(14,.9,-.3,1.4,.3,'#8fa8ff',(.1,.3,1)); r=random.Random(1); DS=[(sph(.0032,(0,9,0),emat('#ffd890',10),None,seg=8),r.uniform(-.6,.6),r.uniform(-.2,.9)) for _ in range(14)]; c=Cam(42)
    def u(t,k):
        e=ei(t,.02,.14); q=t-.14; b.location=(-.10+.27*e+shk(t,.14,.012,90,14),.32,1.0)
        for o,x,z in DS: o.location=(.34+x*q,.25-.4*q,1.0+z*q-3*q*q) if 0<q<.45 else (0,9,0)
        up(c,mix((.02,-.75,1.10),(.10,-.50,1.03),eo(t,0,.5)),(.12,.33,1.0),t,.002,-.10+shk(t,.14,.05,80,9))
    return u
@shot
def s_nohand():   # ладони ощупывают место, где должна быть ручка
    P=Room(); P.dim(.7); scrlight(50); me=HE(hands=('open','open')); c=Cam(32)
    def u(t,k): put(me,-.30,.95,pi-.55); me.stand(); me.live(t,(-.4,-.2),-.05,brow=1,blink=False,lean=.15); j=.06*math.sin(t*24); wh(me,1,V((-.80,1.68,1.00+j))); wh(me,0,V((-.62,1.68,1.10-j))); me.solve(); up(c,mix((-1.35,.45,1.32),(-1.22,.70,1.18),glide(k)),mix((-.66,1.6,1.05),(-.70,1.78,1.02),k),t,.006,.05)
    return u
@shot
def s_window():   # срываешь штору: кирпич
    P=Room(); P.dim(.9); me=HE(hands=('hold','hold')); c=Cam(26); X=.50; r=random.Random(2)
    def u(t,k): e=ei(t,X-.12,X+.10); P.curt(e); P.br.data.energy=26*e; w=ss(t,X+.12,X+.35); put(me,.52-.55*w,.95-.10*w,pi-.45*w); me.stand(-.04,.03,.04,-.03); me.live(t,(0,.1),0,lean=.12*(1-w)-.10*w,brow=1,yaw=0,blink=False); wh(me,0,mix(V((.45,1.60,1.45)),V((.06,1.52,1.42)),e)); wh(me,1,mix(V((.60,1.60,1.45)),V((.98,1.52,1.42)),e)); me.solve(); z=ss(t,X+.25,1.6); up(c,mix(mix((.95,-.75,1.75),(.80,-.35,1.85),cl(t/X)),(.78,-.05,1.62),z),mix((.52,1.6,1.45),(.52,1.8,1.52),z),t,.006,.06-.08*k+shk(t,X+.05,.03))
    return u
@shot
def s_lamp():
    P=Room(gas=False); me=HE(); c=Cam(34)
    def u(t,k): on=1 if t<.30 else (.7 if .36<t<.42 else .35 if .48<t<.53 else 0); on*=1-.3*math.sin(t*31)**2; P.setl(on); P.dim(.25+.65*on); put(me,-.02,.95,.9); me.stand(); me.live(t,(-.5,.6),0,brow=1,blink=False,yaw=-.5,pitch=-.15); me.face(smile=-1,open=.35); up(c,mix((.45,-.30,1.45),(.25,.20,1.62),glide(k)),mix((-.15,1.4,1.62),(-.18,1.6,1.76),k),t,.004,-.05)
    return u
@shot
def s_hiss():   # камера ползёт к трубе, свист
    P=Room(gas=True); hide(P.bed,1); P.setl(0); P.dim(.40); G=light('AREA',(.85,.6,1.2),16,'#a8f070',.4,(1.28,1.7,.6)); me=HE(); c=Cam(30)
    def u(t,k): P.gas.jet(t+3,(1.28,1.60,.62),(-.12,-1,.10),1.15,.85,min(1,t*2),.42); put(me,.35,1.15,.9); me.stand(); me.live(t,(.9,-.5),-.05,brow=1,blink=False,yaw=.5,pitch=.15); me.face(smile=-.9,open=.2); up(c,mix((.05,-.75,1.25),(.72,.22,.72),ss(k)),mix((.8,1.5,1.05),(1.27,1.75,.64),ss(k,0,.7)),t,.004,.06*k)
    return u
@shot
def s_gas():   # зелёный туман ползёт, лицо
    P=Room(gas=True); P.setl(0); P.dim(.35); G=light('AREA',(.8,.2,.5),26,'#98f060',.5,(.1,.7,1.4)); me=HE(hands=('open','open')); c=Cam(34)
    def u(t,k): P.gas.fill(t,(.1,.75,.65+.25*k),(.9,.9,.30),1.0,.9); put(me,.10,.95,.0); me.stand(); me.live(t,(.4,-.5),-.05,brow=1,blink=False,lean=-.05,pitch=.05); q=ss(t,.35,.6); me.face(smile=-1,open=.6*(1-q)); me.L=mix(V((-.26,-.2,1.1)),V((-.03,-.22,1.42)),q); me.R=mix(V((.26,-.2,1.1)),V((.04,-.24,1.41)),q); me.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; me.solve(); up(c,mix((-.15,-1.05,1.10),(.02,-.65,1.38),glide(k)),(.10,.9,1.45),t,.004,-.06+.08*k)
    return u
def sock(par=None,s=1):   # полосатый носок: свисает вниз от нуля
    g=empty((0,0,0),par); g.scale=(s,)*3; A=mat('#e8e0cc',rough=1); B=mat('#c2332b',rough=1); n=7
    for i in range(n): IK(cyl(.045-.002*(i%2),.036,(0,0,-.018-.034*i),(A,B)[i%2],g,seg=16),.003)
    IK(sph(.050,(0,-.045,-.26),B,g,(.95,1.9,.9),14),.004); return g
@shot
def s_sock():   # срываешь носок, смешной прыжок на одной ноге
    P=Room(gas=True); P.setl(0); P.dim(.62); A_(26,-.9,-.9,1.9,.5,'#ffd8a8',(.1,.7,.7)); me=HE(hands=('fist','fist')); sockoff(me,1); S=sock(None,1.0); boot=me.legs[0][2]; c=Cam(28); X=.52
    def u(t,k):
        P.gas.fill(t+1,(.1,.9,.35),(1.0,.8,.2),.7,.9); e=ei(t,.10,X); hop=.05*abs(math.sin(t*11)); put(me,.10,.80,-.35,hop); up_=1-ss(t,X+.05,X+.35); me.stand(-.02,.0,.05,-.34*up_,0,.42*up_); me.live(t,(.2,-.6),0,brow=1,blink=False,lean=.38*up_,pitch=.10,roll=.12*math.sin(t*11)); legs(me); me.face(smile=-.4,open=.5); f=V((.17,-.46-.10*e,.62+.10*e)); q=ss(t,X,X+.3); me.R=mix(f,V((.30,-.35,1.62)),q); me.L=mix(f+V((-.06,0,.02)),V((-.34,-.2,1.2)),q); me.solve(); bpy.context.view_layer.update(); h=me.body.matrix_world@me.R; S.location=h; S.rotation_euler=(mix(-1.2,.25*math.sin(t*14),q),mix(.2,.3*math.sin(t*16),q),0); up(c,mix((.55,-1.35,.62),(.40,-1.20,1.15),ss(t,.3,.9)),mix((.15,.6,.62),(.22,.7,1.30),ss(t,.3,.9)),t,.008,.10-.10*k)
    return u
@shot
def s_plug():   # носок в трубу
    P=Room(gas=True,secret=True); hide(P.bed,1); P.setl(0); P.dim(.62); G=light('AREA',(.70,.5,1.3),30,'#d8f0a0',.4,(1.28,1.7,.62)); me=HE(hands=('fist','fist')); sockoff(me,1); S=sock(None,.95); X=.46; c=Cam(32)
    def u(t,k):
        e=ei(t,.05,X); j=shk(t,X,.02,60,8)+shk(t,X+.28,.015,60,8); P.gas.jet(t+3,(1.28,1.60,.62),(-.12,-1,.10),1.0,.9,1-ss(t,X-.1,X+.15),.35); h=mix(V((1.25,1.0,.95)),V((1.27,1.50,.63)),e)+V((0,-.05*max(0,1-abs(t-X-.20)/.08),0)); put(me,1.72,.98,pi*1.25); me.stand(-.02,-.10,.05,.10); me.live(t,(.2,-.5),0,lean=.55,brow=.6,anger=.5,blink=False); legs(me); wh(me,1,h); wh(me,0,V((1.75,1.55,.95))); me.solve(); S.location=h+V((0,.05,.0)); S.rotation_euler=(mix(.2,-1.35,e),0,0); S.scale=(.95,.95,mix(.95,.55,e)); up(c,mix((.25,.30,1.05),(.55,.62,.82),glide(k)),mix((1.2,1.5,.72),(1.26,1.65,.62),k),t,.005,-.08+j)
    return u
@shot
def s_peep():   # наезд на глазок
    P=Room(); P.setl(0); P.dim(.35); scrlight(46); c=Cam(30); me=HE(); sockoff(me,1)
    def u(t,k): put(me,-.30,.95,pi/2+.45); me.stand(); me.live(t,(-.8,.3),-.05,brow=1,blink=False,yaw=-.35); me.face(smile=-1,open=.25); up(c,mix((-.80,.05,1.42),(-1.05,.80,1.62),ei(k,0,1)),mix((-1.0,1.75,1.45),(-1.08,1.77,1.66),ss(k)),t,.003,.08-.08*k)
    return u
@shot
def s_eye():   # глаз
    P=Room(); hide(P.eye.g,0); P.setl(0); P.dim(.30); A_(3.5,-.9,1.1,1.75,.12,'#ffd8a0',(DX,1.77,1.66)); c=Cam(52)
    def u(t,k): b=max(0,1-abs(t-.42)/.07); P.eye.set(-.7+1.4*ss(t,.50,.62) if t>.45 else 0,0,max(1-ss(t,.04,.14),b)); up(c,mix((-1.08,1.28,1.66),(-1.08,1.42,1.66),glide(k)),(-1.08,1.77,1.66),t,.0012,.05*k)
    return u
@shot
def s_waits():   # коридор: Холмс на стуле у двери 13, часы на цепочке
    D,S=corridor(4,L=9,w=1.9,k=.75); d=D[1]; plane(.26,.15,(.43,-.055,1.52),mat(tex='n13',rough=.5,emit=.3,ecol='#000',etex='n13'),parent=d); p=HO(hands=('hold','relax')); moust(p); ch=empty((.30,.62,0),None,(0,0,-.9)); W=WD('#6a3a20'); IK(box((.46,.46,.05),(0,0,.45),W,.01,parent=ch),.006); IK(box((.46,.05,.6),(0,.21,.78),W,.01,parent=ch),.006); [IK(box((.045,.045,.45),(x,y,.22),W,.005,parent=ch),.004) for x in(-.2,.2) for y in(-.2,.2)]; wt=empty((0,0,0),p.body); IK(cyl(.055,.018,(0,0,-.10),BRS(),wt,rot=(pi/2,0,0),seg=24),.004); disc(.046,(0,-.011,-.10),mat(tex='clock',rough=.4,emit=.4,ecol='#000',etex='clock'),wt); tube([(0,0,0),(0,0,-.05)],.004,BRS(),wt); K=A_(32,-.6,-1.3,2.1,.6,'#ffc890',(.2,.6,1.0)); c=Cam(30)
    def u(t,k): put(p,.30,.62,-.9); p.sit(.47); p.live(t,(.1,-.35),.15,yaw=.35*ss(t,.75,1.05)+.0,pitch=.16*(1-ss(t,.75,1.05)),k=.3,blink=t<.7); p.look(.4*ss(t,.75,1.0),-.4*(1-ss(t,.75,1.0)),.12); smirk(p,.15+.6*ss(t,.9,1.3)); p.L=V((-.10,-.40,1.10)); p.R=V((.22,-.34,.78)); p.eh=[V((-1,.2,-.4)),V((1,.3,-.3))]; p.solve(); wt.location=p.L+V((0,-.03,-.03)); wt.rotation_euler=(0,.30*math.sin(t*6),0); up(c,mix((-.62,-1.75,1.55),(-.55,-1.10,1.30),glide(k)),mix((.25,.8,1.05),(.22,.6,1.18),k),t,.004,-.04)
    return u
# ================================================================ ДВЕРИ
@shot
def s_draft():   # шкаф отъезжает, за ним чёрный лаз
    P=Room(secret=True); P.setl(0); P.dim(.6); hole=plane(.86,1.7,(1.72,1.785,.86),emat('#04060a',1)); W=WD('#4a2c1a'); [IK(box((.09,.06,1.8),(1.72+s*.45,1.77,.9),W,.01),.005) for s in(-1,1)]; IK(box((1.0,.06,.10),(1.72,1.77,1.76),W,.01),.005); w=wardrobe((1.72,1.42,0)); hide(P.bed,1); GL_=light('AREA',(1.72,1.55,1.2),0,'#8fd0ff',.5,(.6,-.2,1.2)); r=random.Random(3); DU=[(plane(.3,.3,(0,0,0),emat('#a8c8e0',.4,.10,tex='puff',alphatex=True)),r.uniform(-.4,.4),r.uniform(.2,1.6),r.random()) for _ in range(10)]; me=HE(hands=('open','open')); sockoff(me,1); c=Cam(26)
    def u(t,k): e=ss(t,.10,.62); w.location=(1.72-1.05*e,1.40,0); w.rotation_euler=(0,.02*math.sin(t*30)*(e<1),0); put(me,2.10-.62*e,1.08,-pi/2-.15); q=t*2.4; me.stand(-.0,.20*math.sin(q*3),.0,.20*math.cos(q*3)); me.live(t,(.2,0),0,lean=.45*(1-ss(t,.62,.9)),brow=.8,anger=.5*(t<.6),blink=False,yaw=-1.1*ss(t,.7,.95)); me.face(smile=-.5,open=.4); me.L=V((-.18,-.50,1.12)); me.R=V((.18,-.50,1.12)); me.solve(); GL_.data.energy=40*e; [setattr(o,'location',(1.72+x-.5*((t*1.1+ph)%1),1.6-1.6*((t*1.1+ph)%1),z)) for o,x,z,ph in DU]; hide_=e<.3; [setattr(o,'hide_render',hide_) for o,_,_,_ in DU]; up(c,mix((.55,-1.55,1.35),(1.10,-.95,1.25),glide(k)),mix((1.4,1.4,1.05),(1.65,1.7,1.05),k),t,.008,.05-.07*k)
    return u
def hero_run(me,t,y0,v,ph0=0,**k): runner(me,t,.0,y0+v*t,pi,ph0+t*2.7,**{**dict(lean=.28,brow=1,blink=False),**k})
@shot
def s_d1():
    H=Hall(1); box((1.1,.06,2.3),(0,2.16,1.1),mat(tex='brick_r',rough=.95,bump=.5),0,uv=.5); me=HE(hands=('open','hold')); sockoff(me,1); BL=light('AREA',(.2,1.2,2.2),0,'#ffb880',.4,(0,2.2,1.2)); c=Cam(24)
    def u(t,k): e=ss(t,.42,.70); H.open_(-1.7*e); w=ss(t,.18,.42); put(me,.10-.28*0,mix(-.60,1.10,ss(t,0,.40)),pi); runlive(me,t,t*2.7,lean=.28,brow=1,blink=False,w=w,pose=dict(L=(-.3,-.2,1.2),R=(.26,-.4,1.02)),plean=.05-.25*ss(t,.6,.75)); me.solve(); BL.data.energy=30*e; up(c,mix((-.35,-2.0,1.35),(-.30,-.35,1.75),ss(t,0,.75)),(0,1.8,1.25),t,.012,.08-.10*k+shk(t,.70,.04))
    return u
@shot
def s_d1b():   # шлёп ладонями по кирпичу
    H=Hall(1); H.open_(-1.7); box((1.1,.06,2.3),(0,2.06,1.1),mat(tex='brick_r',rough=.95,bump=.5),0,uv=.5); me=HE(); sockoff(me,1); A_(26,.3,.3,2.0,.4,'#ffc890',(0,2,1.3)); c=Cam(34); r=random.Random(5); DS=[(sph(.018,(0,9,0),mat('#a8604a',rough=1),None,seg=6),r.uniform(-.6,.6),r.uniform(.1,1.4),r.uniform(-1.4,-.4)) for _ in range(18)]
    def u(t,k):
        put(me,.12,1.36,pi); me.stand(-.03,.05,.03,-.05); me.live(t,(-.5,.0),-.05,brow=1,blink=False,yaw=-1.0*ss(t,.2,.45),lean=.10); me.face(smile=-1,open=.6); e=ei(t,0,.09); me.L=V((-.24,-.30-.18*e,1.42)); me.R=V((.24,-.30-.18*e,1.42)); me.solve()
        for o,x,z,y in DS: o.location=(x*.6+x*t,1.95+y*t,1.5+z*t-4*t*t)
        up(c,mix((-.75,.35,1.55),(-.55,.62,1.58),k),(.02,1.7,1.50),t,.008,-.08+shk(t,.09,.05))
    return u
def stairset(H):   # лестница в потолок за дверью 2
    W=WD('#8a5230'); [IK(box((1.0,.26,.06),(0,2.35+.24*i,.20+.22*i),W,.008),.006) for i in range(12)]; [IK(box((1.0,.03,.20),(0,2.24+.24*i,.10+.22*i),WD('#6a3a20'),.004),.004) for i in range(12)]; K=WH(); [box((.08,4.6,3.6),(x,4.3,1.8),K,0,uv=.5) for x in(-.56,.56)]; C=box((1.2,4.6,.10),(0,4.3,2.75),mat(tex='plaster',rough=1,tint='#c8b89a'),0,uv=.5); [IK(cyl(.02,.9,(-.48,2.5+.48*i,.75+.44*i),BRS(),seg=8),.003) for i in range(5)]; IK(tube([(-.48,2.4,1.12),(-.48,4.5,3.05)],.028,BRS()),.004); return C
@shot
def s_d2():
    H=Hall(2); stairset(H); L=light('AREA',(0,2.5,2.6),50,'#ffd090',.5,(0,3.4,.8)); me=HE(hands=('open','hold')); sockoff(me,1); c=Cam(24)
    def u(t,k): e=eo(t,.20,.46); H.open_(1.75*e); hero_run(me,t,.25,2.2); me.solve(); up(c,mix((.45,-1.5,1.0),(.30,.10,1.35),ss(k)),mix((0,1.9,1.3),(0,2.8,1.35),k),t,.014,-.08+.12*k+shk(t,.22,.03))
    return u
@shot
def s_d2b():   # вверх через ступеньку
    H=Hall(2); H.open_(1.75); stairset(H); A_(40,.1,1.6,2.0,.5,'#ffd090',(0,3.4,1.6)); me=HE(); sockoff(me,1); c=Cam(24)
    def u(t,k): s=ss(t,0,.69); y=2.5+1.5*t; put(me,0,y,pi,max(0,(y-2.25)*.92)); q=t*3.4; me.stand(0,.22*math.sin(q*2*pi),0,-.22*math.sin(q*2*pi),.16*max(0,math.cos(q*2*pi)),.16*max(0,-math.cos(q*2*pi))); me.live(t,(0,.4),0,lean=.35,pitch=-.3,blink=False); me.L=V((-.28,-.3-.2*math.sin(q*6.28),1.05)); me.R=V((.28,-.3+.2*math.sin(q*6.28),1.05)); me.solve(); up(c,mix((.12,1.15,.75),(.05,1.75,1.35),k),mix((0,3.2,1.4),(0,4.0,2.1),k),t,.012,.08-.12*k)
    return u
@shot
def s_d2c():   # макушкой в потолок
    H=Hall(2); H.open_(1.75); stairset(H); A_(13,.3,2.4,2.0,.4,'#ffd090',(0,3.6,2.4)); me=HE(); sockoff(me,1); c=Cam(28); r=random.Random(7); DS=[(IK(sph(.022,(0,9,0),mat('#d8c8a8',rough=1),None,seg=6),.003),r.uniform(-.5,.5),r.uniform(-.7,.5),r.uniform(0,.8)) for _ in range(20)]; ST=[plane(.09,.09,(0,0,0),emat('#ffe060',5)) for _ in range(3)]; X=.22
    def u(t,k):
        e=ei(t,0,X); q=t-X; z0=mix(.62,1.00,e)-.10*ss(t,X,X+.25); put(me,.02,3.42,.0,z0); me.stand(-.02,0,.05,-.10,0,.14); me.live(t,(0,.7*(q<.3)),.1+(.5 if .02<q<.25 else 0),brow=1,blink=False,pitch=-.05+.20*math.exp(-max(0,q)*6)*(q>0),roll=.12*ss(t,X,X+.2),dz=-.03*(q>0)); me.face(smile=-1,open=.5); hh_=ss(t,X+.1,X+.35); me.L=mix(V((-.26,-.2,1.1)),V((-.14,-.06,1.80)),hh_); me.R=V((.27,-.2,1.05)); me.eh=[V((-1,-.1,.1)),V((1,.2,-.3))]; me.solve()
        for o,x,y,z in DS: T_=max(0,q); o.location=(x*(.4+T_),3.40+y*(.3+T_),2.66+z*T_-4.5*T_*T_) if q>0 else (0,99,0)
        for i,o in enumerate(ST): a=t*7+i*2.1; o.location=(.02+.24*math.cos(a),3.42+.24*math.sin(a),z0+1.72) if q>.05 else (0,99,0); o.rotation_euler=(0,t*6,0)
        up(c,mix((.12,2.12,1.78),(.06,2.22,1.92),k),mix((0,3.4,z0+1.45),(0,3.4,2.45),.4),t,.006,.05+shk(t,X,.06))
    return u
@shot
def s_d3():
    H=Hall(3); K=light('AREA',(0,2.9,2.0),40,'#a8e080',.6,(0,0,1)); plane(1.4,2.6,(0,3.2,1.2),mat(tex='wall_hh',rough=.95,emit=.3,ecol='#000',etex='wall_hh')); me=HE(hands=('open','hold')); sockoff(me,1); c=Cam(24)
    def u(t,k): e=eo(t,.16,.42); H.open_(1.7*e); hero_run(me,t,.35,2.4); me.solve(); K.data.energy=60*e; up(c,mix((-.50,-1.4,1.75),(-.25,.20,1.45),ss(k)),mix((0,1.9,1.15),(0,2.6,1.2),k),t,.014,.10-.14*k+shk(t,.18,.03))
    return u
@shot
def s_d3b():   # влетаешь в свою же комнату 13 (через лаз): застыл
    P=Room(gas=True); P.setl(0); P.dim(.62); scrlight(60); me=HE(); sockoff(me,1); c=Cam(23); L=A_(26,.4,-1.2,1.9,.6,'#ffd0a0',(-.2,.8,1.2))
    def u(t,k): P.gas.fill(t+2,(.2,1.0,.28),(1.2,.7,.15),.6,.9); e=eo(t,0,.42); put(me,mix(.75,.05,e),mix(-.35,.55,e),mix(pi*.75,.10,ss(t,.40,.85))); me.stand(-.04,.05*(1-e),.04,-.05*(1-e)); w=-.9+1.8*ss(t,.45,.85); me.live(t,(w,.1),-.05,brow=1,blink=False,yaw=w*.8,lean=.25*(1-e)); me.face(smile=-1,open=.45); me.L=V((-.32,-.18,1.0)); me.R=V((.32,-.18,1.0)); me.solve(); up(c,mix((.95,-1.65,1.75),(.35,-2.0,1.50),glide(k)),mix((-.2,1.4,1.25),(-.15,1.4,1.20),k),t,.008,-.08+.09*k)
    return u
@shot
def s_d3c():   # носок торчит из трубы
    P=Room(gas=True); hide(P.bed,1); P.setl(0); P.dim(.6); G=light('AREA',(.85,.7,1.1),18,'#e8ffc0',.3,(1.28,1.7,.6)); S=sock(None,.95); S.location=(1.27,1.60,.64); S.scale=(.95,.95,.8); c=Cam(34); me=HE(); sockoff(me,1)
    def u(t,k): S.rotation_euler=(-.55+.14*math.sin(t*9),.10*math.sin(t*7),0); P.gas.jet(t+3,(1.28,1.60,.66),(-.05,-1,.35),.6,.9,.35,.22); up(c,mix((.55,.05,1.05),(.98,.80,.72),ss(k)),mix((1.2,1.6,.72),(1.27,1.62,.55),k),t,.004,.10-.12*k)
    return u
@shot
def s_steps():   # ботинки Холмса, спокойные
    D,S=corridor(4,L=9,w=1.9,k=.6); p=HO(hands=('relax','relax')); c=Cam(30); A_(24,-.5,-.6,1.0,.4,'#ffb070',(0,1.2,.2)); BK=light('AREA',(0,5,1.6),90,'#ffb060',.7,(0,0,.4))
    def u(t,k): ph=.05+t*.95; b=0; put(p,.05,1.45-.75*t,0); b=p.walk(ph,.22); p.live(t,(0,0),.1,dz=b); up(c,mix((-.34,.10,.16),(-.26,-.10,.13),k),mix((.03,1.3,.24),(.03,.9,.20),k),t,.003,.05)
    return u
@shot
def s_walks():   # он идёт, гасит лампы одну за другой
    D,S=corridor(5,L=11,w=1.9,k=1); p=HO(hands=('hold','relax')); moust(p); k_=empty((0,0,0),p.body); IK(torus(.06,.008,(0,0,0),BRS(),k_,(pi/2,0,0)),.003); [setattr(key(k_,.7)[0],'rotation_euler',(0,a,0)) for a in(-.5,-.1,.3)]; c=Cam(32); K=A_(26,-.5,-.8,2.1,.5,'#ffc890',(0,2,1.5))
    def u(t,k):
        ph=t*.95; put(p,0,2.7-.75*t,0); b=p.walk(ph,.2); p.live(t,(0,0),.12,dz=b,k=.2,blink=False); smirk(p,.55); p.L=V((-.24,-.30,1.05)); p.R=V((.27,-.05,.76)); p.solve(); k_.location=p.L+V((0,-.03,-.06)); k_.rotation_euler=(0,.35*math.sin(t*7),0)
        [f(1-ss(t,.55-.17*i,.60-.17*i)) for i,f in zip(range(2,5),S[2:][::-1])]; up(c,mix((.10,-.65,1.10),(.05,-.95,1.22),k),(0,2.0,1.35),t,.004,-.03)
    return u
@shot
def s_d4():   # четвёртая: темнота за дверью
    H=Hall(4); me=HE(hands=('open','hold')); sockoff(me,1); box((1.4,.1,3),(0,4.2,1.2),mat('#080808'),0); [box((.08,2.2,3),(x,3.1,1.2),mat(tex='brick_d',rough=.95),0,uv=.5) for x in(-.6,.6)]; c=Cam(25)
    def u(t,k): e=eo(t,.22,.50); H.open_(1.7*e); hero_run(me,t,-.25,2.6,0,look=(0,.1)); me.solve(); up(c,mix((.55,-1.9,1.15),(.35,-.10,1.30),ss(k)),mix((0,1.6,1.2),(0,2.6,1.0),k),t,.014,-.10+.14*k+shk(t,.25,.03))
    return u
@shot
def s_fall():   # снизу: люк распахивается, ты летишь на камеру
    sky('#0a0c12',.3); fast(2,1,4); B=mat(tex='brick_d',rough=.95,bump=.4); [box((.1,2.2,6),(x,0,3),B,0,uv=.5) for x in(-.95,.95)]; [box((2,.1,6),(0,y,3),B,0,uv=.5) for y in(-.95,.95)]; F=mat(tex='parquet',rough=.5); fl=[]
    for s in(-1,1): g=empty((s*.95,0,5.0)); IK(box((.95,1.9,.08),(-s*.475,0,0),F,.01,parent=g,uv=.5),.01); fl.append(g)
    light('AREA',(0,0,7.5),260,'#ffb060',1.2,(0,0,0)); light('POINT',(.4,-.4,2.0),130,'#ffb070',.2); light('POINT',(-.3,.3,.8),20,'#8fa8ff',.2); me=HE(); sockoff(me,1); c=Cam(20)
    def u(t,k): e=ei(t,0,.14); [setattr(g,'rotation_euler',(0,s*(-1.5)*e*-1,0)) for g,s in zip(fl,(-1,1))]; q=max(0,t-.05); z=4.55-3.2*q-2.2*q*q; put(me,.05,.10,.25+1.2*q,z); me.root.rotation_euler=(-.55*ss(t,.05,.4),.2*q,.25+1.0*q); a=t*22; me.stand(-.08,.12*math.sin(a),.08,-.12*math.sin(a),.1,.1); me.live(t,(0,-.8),-.05,brow=1,blink=False,pitch=.45); me.face(smile=-1,open=1); me.L=V((-.45,-.1+.12*math.sin(a),1.55)); me.R=V((.45,-.1-.12*math.sin(a),1.55)); me.solve(); up(c,(.05,-.10,.5),(0,.02,5),t,.02,.5*k)
    return u
@shot
def s_fall2():   # сверху: летишь вниз в темноту
    sky('#0a0c12',.3); fast(2,1,4); B=mat(tex='brick_d',rough=.95,bump=.4); [box((.1,2.2,12),(x,0,-6),B,0,uv=.5) for x in(-.95,.95)]; [box((2,.1,12),(0,y,-6),B,0,uv=.5) for y in(-.95,.95)]; plane(2.2,2.2,(0,0,-11.8),emat('#ff6a20',2.2),(-pi/2,0,0)); light('AREA',(0,-.3,1.4),110,'#ffb060',.7,(0,0,-3)); light('POINT',(0,0,-10.8),500,'#ff6a20',.5); me=HE(); sockoff(me,1); c=Cam(20)
    def u(t,k): z=-1.9-3.0*t-3.6*t*t; put(me,.0,.05,0,z); me.root.rotation_euler=(-.25,0,pi+1.6*t); a=t*24; me.stand(-.08,.14*math.sin(a),.08,-.14*math.sin(a),.08,.08); me.live(t,(0,.9),-.05,brow=1,blink=False,pitch=-.75); me.face(smile=-1,open=1); me.L=V((-.28,-.30+.08*math.sin(a),1.75)); me.R=V((.28,-.30-.08*math.sin(a),1.75)); me.solve(); up(c,(.04,-.12,.9-.5*t),(0,.03,-4),t,.02,-.5*k)
    return u
# ================================================================ ПОДВАЛ
@shot
def s_cellar():   # шлёп на груду чемоданов
    K=Cellar(1); A_(30,-.2,-1.0,1.9,.5,'#ffc090',(.1,1.0,.8)); me=HE(); sockoff(me,1); c=Cam(23); r=random.Random(2); P=[(plane(.5,.5,(0,0,0),emat('#c8a888',.5,.35,tex='puff',alphatex=True).copy()),r.uniform(0,6.28),r.uniform(.6,1.3)) for _ in range(12)]; X=.14; pl=[case(c_) for c_ in('#8a4a26','#3a5a4a','#6a2a2c')]; [(setattr(o,'location',(.15+.35*(i-1),1.15+.12*i,.0)),setattr(o,'rotation_euler',(pi/2*.96,0,.4*i-.3))) for i,o in enumerate(pl)]
    def u(t,k):
        K.F.live(t); e=ei(t,0,X); b=.08*math.exp(-max(0,t-X)*7)*abs(math.sin((t-X)*12)) if t>X else 0; put(me,.15,1.05,.15,mix(1.3,.16,e)+b); me.sit(.16); s=ss(t,.45,.75); me.live(t,(-.8+1.4*s,.1),-.05 if t>.2 else .9,brow=1,blink=False,yaw=-.7+1.3*s,lean=.05); me.face(smile=-1,open=.5); me.L=V((-.42,-.05,.62)); me.R=V((.42,-.05,.62)); me.solve()
        for o,a,v in P: q=max(0,t-X); o.location=(.15+math.cos(a)*v*q*1.2,1.0+math.sin(a)*v*q*.8,.15+.3*q); o.scale=(1+2*q,)*3; o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=.35*max(0,1-q*1.3)*(t>X)
        up(c,mix((.9,-1.75,.75),(.55,-1.45,1.15),glide(k)),mix((.1,1.3,.8),(-.05,1.8,1.0),k),t,.006,.06+shk(t,X,.07))
    return u
@shot
def s_furn():
    K=Cellar(1.3,cases_=False,furn=(0,2.6,0)); c=Cam(30); r=random.Random(3); SP=[(sph(.012,(0,0,0),emat('#ffb040',18),None,seg=6),r.uniform(-.5,.5),r.uniform(.4,1.3),r.random()) for _ in range(24)]
    def u(t,k): K.F.live(t); [setattr(o,'location',(x*(1+.5*q),2.0-1.2*q,.8+v*q+.05*math.sin(t*9+x*9))) for o,x,v,ph in SP for q in[(t*1.2+ph)%1]]; up(c,mix((.35,.05,1.35),(.05,.75,.95),ei(k)),mix((0,2.4,1.2),(0,2.2,.88),k),t,.006,.10-.10*k)
    return u
@shot
def s_cases():
    K=Cellar(1); me=HE(); sockoff(me,1); c=Cam(26); A_(20,.0,.2,2.2,.5,'#ff9a50',(1.2,2.8,.6))
    def u(t,k): K.F.live(t); put(me,.05,1.15,pi+.7); me.stand(); me.live(t,(.4,0),-.05,brow=1,yaw=.3,blink=False); me.solve(); up(c,mix((-.55,-.9,1.7),(-.25,-.55,1.55),k),mix((.6,2.2,1.0),(1.1,2.9,.75),k),t,.006,-.05+.06*k)
    return u
@shot
def s_cases2():   # проезд вдоль бесконечных полок
    sky('#0c0a10',.3); fast(2,1,4); floor(5,16,mat(tex='cobble',rough=.6,bump=.4,tint='#a89a90'),(0,6,0),.5); r=random.Random(5); CC=['#8a4a26','#3a5a4a','#6a2a2c','#4a4a6a','#a0703a','#5a3a2a']; G=[]
    for i in range(6): e=empty(); case(CC[i],.58,.40,tag='tag%d'%i,par=e); G.append(group(e))
    for s in(-1,1):
        box((.1,16,3.4),(s*1.55,6,1.7),mat(tex='brick_d',rough=.95,bump=.4),0,uv=.45)
        for z in(.0,.62,1.24,1.86): 
            if z: IK(box((.46,16,.05),(s*1.28,6,z-.03),WD('#5a3420'),.004),.006)
            [ginst(G[r.randrange(6)],(s*1.26,-1.6+i*.68+r.uniform(-.04,.04),z),(0,0,-s*pi/2+r.uniform(-.14,.14)),r.uniform(.9,1.05)) for i in range(20) if r.random()<.92]
    [light('POINT',(0,-.5+3*i,2.6),42,'#ff9a50',.15) for i in range(4)]; box((5,.1,3.4),(0,13,1.7),mat('#050404'),0); me=HE(); sockoff(me,1); c=Cam(24)
    def u(t,k): hero=t; put(me,.0,3.0+1.0*t,pi); b=me.walk(t*1.6,.2); me.live(t,(0,0),0,yaw=.9*math.sin(t*3.6),dz=b,brow=1); me.solve(); up(c,mix((-.35,-1.1,1.0),(.25,1.5,1.75),glide(k)),mix((.2,4,1.1),(-.05,5.5,1.15),k),t,.01,-.10+.16*k)
    return u
def tagcase(P=(0,2.0,.0)): cs=case('#c08a2c',.80,.54,.26); cs.location=P; return cs
@shot
def s_tag():   # новый жёлтый чемодан, бирка отвёрнута; рука тянется
    K=Cellar(.9,furn=(-1.5,2.7,0)); cs=tagcase((.05,1.95,0)); T_=empty((0,-.16,.56),cs); IK(box((.40,.010,.25),(0,0,-.13),mat('#ead9ac'),.004,parent=T_),.005); plane(.39,.243,(0,-.008,-.13),mat(tex='tag_you',rough=.9,emit=.1,ecol='#000',etex='tag_you'),(0,0,pi),T_) if 0 else None; me=HE(hands=('relax','point')); sockoff(me,1); L=light('SPOT',(.0,.4,2.4),110,'#ffd8a0',.06,(.05,1.9,.3),34,.5); c=Cam(30)
    def u(t,k): K.F.live(t); put(me,-.32,.95,pi-.25); me.stand(-.02,-.02,.03,.10); me.live(t,(.2,-.6),-.05,lean=.52,brow=1,blink=False,pitch=.2); legs(me); e=ss(t,.2,.8); wh(me,1,mix(V((-.10,1.15,.80)),V((.10,1.62,.46)),e)); wh(me,0,V((-.55,1.1,.62))); me.solve(); up(c,mix((.75,.10,1.45),(.52,.55,.95),glide(k)),mix((.0,1.7,.6),(.05,1.8,.40),k),t,.004,.08-.05*k)
    return u
@shot
def s_tag2():   # бирка переворачивается: ТЫ
    K=Cellar(.8,furn=(-1.5,2.7,0)); cs=tagcase((.05,1.95,0)); T_=empty((0,-.20,.44),cs); IK(box((.52,.012,.33),(0,0,-.17),mat('#ead9ac'),.004,parent=T_),.006); plane(.505,.315,(0,-.009,-.17),mat(tex='tag_you',rough=.9,emit=.22,ecol='#000',etex='tag_you'),parent=T_); tube([(0,.03,.10),(0,0,0)],.006,mat('#2a1a12'),T_); L=light('SPOT',(.2,.5,1.7),46,'#ffe0b0',.06,(.05,1.8,.3),34,.6); R=light('AREA',(-.7,1.0,.7),0,'#ff2a18',.3,(.05,1.8,.3)); c=Cam(32)
    def u(t,k): K.F.live(t); e=back(t,.0,.24,1.6); T_.rotation_euler=(0,0,pi*(1-e)); R.data.energy=16*ss(t,.3,.5); up(c,mix((.05,.70,.42),(.05,1.02,.30),eo(t,0,1.0)),(.05,1.75,.275),t,.002,-.05+.06*k+shk(t,.28,.03))
    return u
# ================================================================ ПЯТАЯ
def d5(k=.9,**kw): H=Hall(5,k=k,c='#8a2a24',**kw); IK(box((.13,.05,.20),(.325,1.955,1.0),mat('#3a363c',rough=.4,metal=.6),.01,parent=None),.004); return H
@shot
def s_d5():
    H=d5(); me=HE(hands=('open','hold')); sockoff(me,1); R=light('AREA',(-.3,-3.2,1.8),50,'#ff5a30',.6,(0,1,1)); c=Cam(24)
    def u(t,k): hero_run(me,t,-.75,2.9); me.solve(); up(c,mix((-.55,-2.3,1.0),(-.40,-.75,1.30),ss(k)),(0,1.9,1.2),t,.016,.10-.14*k)
    return u
@shot
def s_locked():   # дёргаешь ручку; сзади появляется тень в котелке
    H=d5(.7); me=HE(hands=('hold','open')); sockoff(me,1); h=HO(line=.004); put(h,.25,-3.2,pi); BL=light('SPOT',(.35,-5.5,1.7),1500,'#ffb060',.06,(.1,2,1.1),40,.5); c=Cam(22); A_(12,-.6,1.5,1.9,.25,'#ffd8a8',(-.1,1.2,1.4))
    def u(t,k): j=.03*math.sin(t*38); put(me,-.12,1.32,pi-.15); me.stand(-.04,.02,.04,-.02); w=ss(t,.58,.78); me.live(t,(.9*w,0),-.05,brow=1,blink=False,lean=.05-.10*abs(math.sin(t*19)),yaw=1.15*w); me.face(smile=-1,open=.6); wh(me,1,V((.33,1.90+j,1.02))); wh(me,0,V((-.18,1.88,1.35))); me.solve(); H.open_(-.02*abs(math.sin(t*19))); h.location=0 if 0 else None; put(h,.42,-2.9+1.0*t,pi); h.walk(t,.15); h.solve(); up(c,mix((-.72,1.80,1.52),(-.62,1.84,1.50),k),mix((.02,1.0,1.38),(.10,.4,1.38),k),t,.006,.06+j*.4)
    return u
@shot
def s_keyin():   # макро: ключ № 13 входит в замок
    H=d5(.8,knob=False); IK(cyl(.036,.012,(.325,1.926,1.02),BRS(),rot=(pi/2,0,0),seg=20),.003); disc(.013,(.325,1.918,1.025),mat('#020202')); box((.012,.004,.035),(.325,1.918,1.005),mat('#020202'),0); K_,tg=key(None,1.25); me=HE(hands=('open','fist')); sockoff(me,1); A_(9,.0,1.1,1.6,.25,'#ffe0b0',(.32,1.9,1.0)); c=Cam(44)
    def u(t,k): e=ss(t,.12,.62); y=mix(1.42,1.70,e)+.008*math.sin(t*46)*(1-e); K_.location=(.325,y,1.02); K_.rotation_euler=(pi/2*1.0,0,0); K_.rotation_euler=(pi/2,0,pi) if 0 else (pi/2,pi/2,0); put(me,.78,.98,pi+.35); me.live(t,(0,-.3),0,lean=.1); wh(me,1,V((.325,y-.05,1.01))); me.L=V((-.3,-.1,.8)); me.solve(); up(c,mix((-.20,1.12,1.22),(-.06,1.25,1.12),glide(k)),(.32,1.80,1.02),t,.003,.06)
    return u
@shot
def s_turn():   # поворот — свет из щели
    H=d5(.6); me=HE(hands=('open','fist')); sockoff(me,1); plane(1.4,2.6,(0,2.9,1.2),emat('#fff2c8',7)); L=light('AREA',(0,2.7,1.4),0,'#ffe8b0',.7,(0,0,1.1)); h=HO(hands=('open','open')); moust(h); c=Cam(26); X=.44
    def u(t,k): e=ss(t,X,.92); H.open_(1.2*e); L.data.energy=420*e; put(h,.42,-.45+.35*t,pi-.2); h.walk(.1+t*.8,.14); h.live(t,(-.1,0),.1,lean=.1); h.R=V((.18,-.55,1.35)); h.L=V((-.2,-.2,1.0)); h.solve(); put(me,-.12,1.25+1.1*ei(t,X+.1,.95),pi-.1); me.stand(-.04,.02,.04,-.02); me.live(t,(0,.1),0,brow=1,blink=False,lean=.12); wh(me,1,V((.33,1.86,1.02))); me.R=mix(me.R,V((.28,-.4,1.1)),ss(t,X+.05,X+.35)); me.L=V((-.25,-.4,1.2)); me.solve(); up(c,mix((-.62,-1.25,1.62),(-.45,-.70,1.50),k),(.02,1.7,1.25),t,.010,-.06+shk(t,X,.03))
    return u
# ================================================================ УЛИЦА
def daystreet(n=26,seed=3): chicago(False,half=3.4); C=crowd(n,(2,16),(-3,3),seed); return C,[o.location.copy() for o,_,_ in C],[o.rotation_euler.z for o,_,_ in C]
def flow(C,Y,Z,t):
    stepc(C,t)
    for (o,_,_),y,z in zip(C,Y,Z): o.location=y+V((math.sin(z),-math.cos(z),0))*.9*t
@shot
def s_out():   # вылетаешь из двери на свет
    C,Y,Z=daystreet(); ginst(fbuild(0,False),(0,3.2,0)); IK(box((1.2,.10,2.3),(0,1.18,1.15),mat('#2a1412'),.01),.01); d=door(None,.92,2.1,c='#8a2a24'); d.location=(-.46,1.10,0); d.rotation_euler=(0,0,-2.0); me=HE(); sockoff(me,1); c=Cam(23); [setattr(o,'location',(9,99,0)) for o,_,_ in C]
    def u(t,k): put(me,0,1.0-2.4*t,0,.30*math.sin(cl(t/.5)*pi)); runlive(me,t,.2+t*2.4,lean=.25,look=(0,.2),blink=False,brow=1); me.face(smile=1,open=.9); me.L=V((-.62,-.15,1.45)); me.R=V((.62,-.15,1.45)); me.solve(); up(c,mix((.3,-2.4,.45),(.15,-2.9,.80),k),mix((0,.9,1.2),(0,-.3,1.25),k),t,.015,-.10+.14*k)
    return u
@shot
def s_people():
    C,Y,Z=daystreet(30,4); me=HE(); sockoff(me,1); c=Cam(25); [setattr(y,'x',y.x+(1.0 if y.x>0 else -1.0)) for y in Y if abs(y.x)<.9 and y.y<5]
    def u(t,k): flow(C,Y,Z,t); put(me,0,2.0-.5*t,2.0+6*t); me.stand(); me.live(t,(0,.1),0,brow=1,blink=False); me.face(smile=1,open=.7); me.L=V((-.60,-.10,1.35)); me.R=V((.60,-.10,1.35)); me.solve(); up(c,mix((-.9,-1.4,1.1),(.5,-1.2,1.75),k),(0,2.2,1.3),t,.01,.06-.10*k)
    return u
@shot
def s_air():   # вдох, руки в небо
    C,Y,Z=daystreet(18,6); me=HE(); sockoff(me,1); c=Cam(28); [setattr(y,'y',y.y+3) for y in Y]
    def u(t,k): flow(C,Y,Z,t); q=ss(t,0,.35); put(me,0,1.6,.1); me.stand(); me.live(t,(0,.5),.9*q,blink=False,pitch=-.25*q,lean=-.12*q,dz=.02*q); shut(me,q>.85); me.face(smile=.8,open=.5); me.torso.scale=(1+.05*q,1+.10*q,1); me.L=V((-.50,-.12,mix(1.1,1.75,q))); me.R=V((.50,-.12,mix(1.1,1.75,q))); me.solve(); up(c,mix((.25,-.9,.70),(.15,-.70,.62),k),(0,1.6,1.62),t,.006,.04)
    return u
@shot
def s_saved():   # общий: дома, ты маленький машешь; в окне второго этажа — котелок
    C,Y,Z=daystreet(22,8); ginst(fbuild(0,False),(0,8.3,0)); D_=empty((0,6.1,0)); IK(box((2.9,.14,1.0),(0,0,3.05),mat('#2a1a18'),.02,parent=D_),.02); plane(2.8,.95,(0,-.09,3.05),mat(tex='sg_holm',rough=.6,emit=.3,ecol='#000',etex='sg_holm'),parent=D_); w=HO(line=.008); put(w,.50,6.45,0,3.62); box((1.05,.05,1.25),(.50,6.24,4.75),emat('#ffcf80',1.6),0) ; w.root.location=(.50,6.10,3.55); [setattr(o,'hide_render',True) for l in w.legs for o in l]; me=HE(); sockoff(me,1); [setattr(y,'x',y.x+(1.2 if y.x>0 else -1.2)) for y in Y if abs(y.x)<1.0]; c=Cam(28)
    def u(t,k): flow(C,Y,Z,t); put(me,0,2.3-.4*t,0); b=me.walk(t*1.6,.2); me.live(t,(0,0),.1,dz=b); me.face(smile=1,open=.5); me.L=V((-.3,-.1,.85)); me.R=V((.34+.08*math.sin(t*16),-.14,1.68)); me.solve(); w.live(t,(0,-.6),.1,pitch=.2); up(c,mix((0,-.8,1.35),(.1,-1.9,2.4),glide(k)),mix((0,2.4,1.45),(.15,5.5,3.05),ss(k)),t,.008,.02)
    return u
# ================================================================ ПОЛИЦИЯ
@shot
def s_police():   # полицейские ломают стену: за обоями лестница
    H=Hall(0,w=2.4,knob=False); hide(H.d,1); box((1.0,.1,2.9),(0,4.5,1.3),mat('#1a1410'),0); light('AREA',(0,2.5,2.0),40,'#ffd090',.4,(0,3,.4)); [IK(box((.7,.16,.05),(-.05,2.4+.16*i,.15+.24*i),WD('#8a5230'),.005),.005) for i in range(8)]; a=COP(0,hands=('hold','point')); b=COP(1,hands=('hold','hold')); lt=[]
    for p in(a,): g=empty((0,0,0),p.body); IK(cyl(.06,.16,(0,0,-.12),BRS(),g,seg=14),.004); sph(.045,(0,0,-.12),emat('#ffe0a0',16),g); lt.append((g,light('POINT',(0,-.1,-.12),30,'#ffd090',.06,parent=g)))
    pc=[(IK(box((.30,.03,.34),(0,0,0),mat(tex='wall_hh',rough=.95),.005),.006),x,z,vx,vz) for x,z,vx,vz in((-.28,1.7,-.8,.8),(.25,1.8,.9,.6),(-.25,1.2,-1.0,.2),(.28,1.2,.8,.3),(0,.7,.2,.1),(-.3,.6,-.6,.0),(.3,.6,.7,.1),(0,1.5,.1,.9))]; X=.36; c=Cam(25); cv=box((.93,.04,2.06),(0,1.98,1.03),WH(),0,uv=.5)
    def u(t,k):
        q=t-X; hide(cv,q>0); 
        for o,x,z,vx,vz in pc: o.location=(x+vx*q,1.9-1.7*q,max(.03,z+vz*q-3.4*q*q)) if q>0 else (0,99,0); o.rotation_euler=(q*5*vx,q*4,q*3) if o.location.z>.04 else (pi/2,0,vx)
        put(b,.50,1.10,pi-.35); b.stand(-.04,-.1,.05,.1); hb=ss(t,X-.22,X); b.live(t,(0,.1),.05,lean=.1+.25*hb); b.R=V((.20,-.55*hb-.2,1.45-.25*hb)); b.L=V((-.10,-.55*hb-.2,1.40-.25*hb)); b.solve(); put(a,-.55,.95,pi+.45); a.stand(); a.live(t,(.2,.2),.0,brow=ss(t,X,X+.2),lean=.14*ss(t,.8,1.1)); a.L=V((-.25,-.42,1.42)); a.R=V((.27,-.1,.8)); a.solve(); [setattr(g,'location',a.L+V((0,-.03,-.03))) for g,_ in lt]; up(c,mix((.05,-1.9,1.55),(-.05,-.95,1.45),glide(k)),mix((0,1.9,1.2),(0,2.4,1.15),k),t,.008,.04+shk(t,X,.04))
    return u
@shot
def s_police2():   # потайной ход между комнатами, глазки с обратной стороны
    sky('#0c0e14',.3); fast(2,1,4); floor(1.3,12,mat(tex='wood_desk',rough=.7),(0,4,0),.6); W=mat(tex='wood_dark',rough=.9,tint='#8a6a4a',bump=.4); [box((.08,12,2.8),(s*.62,4,1.4),W,0,uv=.6) for s in(-1,1)]; r=random.Random(3)
    for i in range(6):
        for s in(-1,1): disc(.045,(s*.575,.4+i*1.3+(.6 if s>0 else 0),1.62),emat('#ffd070',14)).rotation_euler=(0,0,-s*pi/2); plane(.24,.15,(s*.57,.4+i*1.3+(.6 if s>0 else 0),1.86),mat(tex='n%d'%(1+(i*2+(s>0))%6),rough=.5,emit=.4,ecol='#000',etex='n%d'%(1+(i*2+(s>0))%6)),(0,0,-s*pi/2)); light('SPOT',(s*.55,.4+i*1.3+(.6 if s>0 else 0),1.62),18,'#ffd070',.02,(-s*.6,.4+i*1.3+(.6 if s>0 else 0),1.2),22,.4)
    p=COP(1,hands=('hold','relax')); g=empty((0,0,0),p.body); IK(cyl(.06,.16,(0,0,-.12),BRS(),g,seg=14),.004); sph(.045,(0,0,-.12),emat('#ffe0a0',16),g); light('POINT',(0,-.25,-.05),60,'#ffd090',.08,parent=g); A_(26,0,-1.0,2.3,.5,'#ffc890',(0,2,1.4)); c=Cam(25)
    def u(t,k): put(p,0,2.9-.7*t,0); b=p.walk(t*1.3,.16); p.live(t,(-.9+1.8*ss(t,.5,.8),0),0,yaw=-.7+1.4*ss(t,.5,.8),brow=1,dz=b); p.L=V((-.18,-.42,1.40)); p.solve(); g.location=p.L+V((0,-.03,-.03)); up(c,mix((.10,-.70,1.75),(-.05,-1.1,1.45),k),(0,2.4,1.45),t,.006,-.05+.06*k)
    return u
@shot
def s_count():   # стена с бирками: их всё больше, свет уползает
    sky('#101018',.3); fast(2,1,4); box((6,.1,5),(0,2,2.0),mat('#7a5a3a',tex='wood_desk',rough=.9,tint='#c89a68'),0,uv=.6); r=random.Random(8); T_=[]
    for i in range(54): x=(i%6-2.5)*.42+r.uniform(-.05,.05); z=3.35-.31*(i//6)+r.uniform(-.03,.03); g=empty((x,1.93,z),None,(0,r.uniform(-.14,.14),0)); IK(box((.36,.008,.23),(0,0,0),mat('#cdbb8c',rough=.9),.003,parent=g),.004); (plane(.35,.22,(0,-.006,0),mat(tex='tag%d'%r.randrange(6),rough=.9),parent=g) if i<9 or r.random()<.25 else plane(.35,.22,(0,-.006,0),mat(tex='pl_blank' if 0 else 'tagq',rough=.9),parent=g)); IK(sph(.012,(0,-.012,.09),mat('#c2332b',rough=.3),g,seg=8),.002); T_.append((g,(i*37)%54))
    A_(60,-1.2,-.6,3.0,.7,'#ffd0a0',(0,2,2.0)); a=COP(0,hands=('point','relax')); c=Cam(28); R=light('AREA',(1.2,.2,1.0),14,'#ff4a28',.5,(0,2,1.8))
    def u(t,k):
        n=6+48*ss(t,.15,1.9)
        for g,o in T_: e=back(t,.15+1.75*o/54,.27+1.75*o/54,2) if o>=6 else 1; g.scale=(max(.001,e),)*3
        put(a,-.75,1.05,pi-.55); a.stand(); w=ss(t,1.3,1.7); a.live(t,(.2,.6),0,brow=1,pitch=-.15,yaw=1.4*w,roll=.1*w); wh(a,0,V((-.35+.5*ss(t,.2,1.2),1.80,1.65+.3*ss(t,.2,1.0)))); a.solve(); up(c,mix((.15,-.35,1.85),(.10,-1.55,1.95),glide(k)),mix((.05,1.9,2.2),(0,1.9,1.95),k),t,.005,-.05+.06*k)
    return u
# ================================================================ НОВАЯ ГОСТИНИЦА
@shot
def s_run2():   # ночь, бежишь босой по лужам
    chicago(True,half=2.9,n=6,lp=260); me=HE(); sockoff(me,1); c=Cam(25); A_(40,-1.2,0,2.4,.8,'#8fa8ff',(0,3,1.2)); L=light('AREA',(1.3,1.0,2.0),40,'#ffb060',.6,parent=me.root); r=random.Random(4); RN=[(cyl(.004,.34,(0,0,0),emat('#a8c0ff',.8,.5),seg=4),r.uniform(-3,3),r.uniform(-1,9),r.uniform(0,5)) for _ in range(90)]
    def u(t,k): y=11-3.6*t; put(me,.15*math.sin(t*2),y,0); w=math.sin(t*4); runlive(me,t,t*2.1,lean=.26,look=(.5*w,0),yaw=.35*w,brow=1,blink=False); me.face(smile=-.8,open=.6); me.solve(); [setattr(o,'location',(x,y-4+yy,(z-t*9)%5)) for o,x,yy,z in RN]; up(c,(mix(-.8,.5,k),y-mix(3.4,2.5,k),mix(.55,1.25,k)),(0,y,1.15),t,.02,mix(.08,-.05,k))
    return u
@shot
def s_hotel2():
    chicago(True,half=3.0,lp=200); ginst(fbuild(3),(0,8.3,0)); D_=empty((0,6.15,0)); IK(box((2.9,.14,1.0),(0,0,3.05),mat('#3a2350'),.02,parent=D_),.02); plane(2.8,.93,(0,-.09,3.05),mat(tex='sg_new',rough=.6,emit=1.4,ecol='#000',etex='sg_new'),parent=D_); IK(box((1.3,.10,2.35),(0,0,1.17),WD('#4a2c1a'),.02,parent=D_),.02); plane(.9,1.9,(0,-.06,1.05),emat('#ffd890',5),parent=D_); light('SPOT',(0,6.0,2.0),1400,'#ffc070',.2,(0,1,0),80,.8); me=HE(); sockoff(me,1); A_(40,-1.2,-.6,2.4,.8,'#8fa8ff',(0,2,1.2)); c=Cam(26)
    def u(t,k): put(me,.25,1.8+1.2*t,pi); b=me.walk(t*1.7,.2); me.live(t,(0,.4),0,pitch=-.1,dz=b); me.solve(); up(c,mix((-.6,-1.2,.9),(-.35,-.3,1.2),glide(k)),mix((.1,5,2.0),(.05,5.5,2.3),k),t,.008,.05-.07*k)
    return u
@shot
def s_host2():   # новый хозяин закрыт газетой; из-под газеты торчат те же усы, котелок на крючке
    ks,d=lobby(1); p=HO(hat=False,cloth='c_la',sleeve='c_las',hands=('hold','hold')); N=empty((0,0,0),p.body); IK(box((.74,.012,.52),(0,0,0),mat('#ddd2b4'),.002,parent=N),.004); plane(.73,.51,(0,-.010,0),mat(tex='np_hh2',rough=.95),parent=N); g=empty((.92,2.45,1.62)); H=bowler(None,par=g); H.location=(0,-.10,-.35); H.rotation_euler=(-.35,.15,0); c=Cam(30)
    def u(t,k): z=ss(t,.50,.74); put(p,0,1.60,0); p.stand(); p.live(t,(0,0),.1,blink=False,k=.3); q=-.23*z; p.L=V((-.33,-.34,1.40+q)); p.R=V((.33,-.34,1.40+q)); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; p.solve(); N.location=(0,-.37,1.50+q); N.rotation_euler=(.10,.015*math.sin(t*9),0); up(c,mix((-.45,-1.05,1.42),(-.12,-.70,1.50),glide(k)),mix((.15,1.5,1.52),(.12,1.4,1.55),k),t,.005,.04)
    return u
@shot
def s_key2():   # ключ скользит по стойке: снова № 13
    ks,d=lobby(1); kk,t_=key(None,1.55); A_(18,-.5,-.5,1.9,.35,'#ffd8a8',(.0,.8,1.1)); p=HO(hat=False,cloth='c_la',sleeve='c_las',hands=('relax','open')); c=Cam(36)
    def u(t,k): e=eo(t,.02,.40); h=mix(V((.10,1.12,1.14)),V((.04,.86,1.13)),e); put(p,0,1.62,0); p.live(t,(0,-.4),.1,lean=.2); l=ss(t,.42,.7); wh(p,1,h+V((.02,.10+.35*l,.02+.06*l))); p.L=V((-.32,-.3,1.05)); p.solve(); kk.location=h+V((0,-.04,-.045)); kk.rotation_euler=(-pi/2*.94,0,.35-.25*e); up(c,mix((.30,-.05,1.78),(.02,.28,1.75),glide(k)),mix((.04,.85,1.10),(-.03,.72,1.08),k),t,.003,-.10+.12*k)
    return u
@shot
def s_close2():   # закрываешь дверь и прислоняешься спиной
    P=Room(curt=0); P.dim(1.1); P.cor.data.energy=50; me=HE(); sockoff(me,1); c=Cam(27); 
    def u(t,k): e=ss(t,.0,.42); P.door.rotation_euler=(0,0,-.9*(1-e)); P.cor.data.energy=60*(1-e); w=ss(t,.40,.75); put(me,mix(-.50,DX+.02,w),mix(1.0,1.50,w),mix(pi-.4,0,w)); me.stand(-.03,.02+.1*w,.03,-.02-.12*w); me.live(t,(0,.1),.1+.75*ss(t,.85,1.1),blink=False,lean=-.06*w,pitch=-.12*w); shut(me,t>1.03); me.face(smile=.3*w,open=.3); me.L=V((-.30,-.02+.05*w,.90)); me.R=V((.30,-.02+.05*w,.90)); Lq=V(me.L); wh(me,0,V((-.85,1.66,1.05))); me.L=mix(me.L,Lq,ss(t,.30,.62)); me.solve(); up(c,mix((.35,-1.0,1.42),(-.75,-.75,1.40),ss(k)),mix((-.8,1.4,1.2),(-1.05,1.5,1.32),k),t,.005,.03)
    return u
@shot
def s_quiet():   # медленно к лицу: выдох
    P=Room(); P.dim(.9); me=HE(); sockoff(me,1); c=Cam(36); A_(12,-1.6,.2,1.9,.4,'#ffd8a8',(DX,1.4,1.5))
    def u(t,k): put(me,DX+.02,1.50,0); me.stand(-.03,.12,.03,-.14); b=ss(t,.2,.8)-ss(t,1.0,1.7); me.live(t,(0,.1),.9,blink=False,lean=-.06,pitch=-.12+.05*b,dz=.015*b); shut(me,1); me.face(smile=.5,open=.18+.2*b); me.L=V((-.30,.03,.90)); me.R=V((.30,.03,.90)); me.solve(); P.setl(1); up(c,mix((-.80,-.10,1.42),(-.95,.42,1.50),glide(k)),(DX+.02,1.4,1.52),t,.003,.02)
    return u
@shot
def s_last():   # без слов: шипение; ручки нет; та же надпись; лампа гаснет; глаз
    P=Room(gas=True); me=HE(); sockoff(me,1); c=Cam(32); S=scrlight(0); G=light('AREA',(.1,.9,.4),0,'#98f060',.5,(DX,1.5,1.3)); E_=light('AREA',(-.95,1.1,1.75),0,'#ffd8a0',.12,(DX,1.77,1.66)); C2=light('AREA',(-.9,-.3,1.9),14,'#ffd8a8',.4,(DX,1.4,1.5))
    def u(t,k):
        o=ss(t,.30,.38); m=ss(t,.95,1.45); off=ss(t,2.02,2.06) if not(2.12<t<2.18) else .4; P.setl(1-off); P.dim(.9-.72*off); C2.data.energy=14*(1-.75*off); S.data.energy=60*ss(t,1.0,1.5)*(1-.45*off); G.data.energy=24*ss(t,.4,1.6); P.gas.fill(t+4,(-.4,1.15,.12+.18*k),(1.1,.5,.14),ss(t,.35,1.4),.9)
        put(me,mix(DX+.02,-.56,m),mix(1.50,1.10,m),mix(0,pi/2+.55,ss(t,1.0,1.5))); me.stand(-.03,.12*(1-m),.03,-.14*(1-m)); g=ss(t,.42,.60); me.live(t,(.8*g*(1-m)-.5*m,-.4*g*(1-m)),.9*(1-o)-.05*o,brow=o,blink=False,yaw=.35*g*(1-m)-.25*m,lean=-.06*(1-m),k=.12); shut(me,o<.15); me.face(smile=.5-1.5*o,open=.18+.25*ss(t,1.4,1.7)); me.L=V((-.30,-.05,.90)); me.R=V((.30,-.05,.90)); me.solve()
        e=ss(t,2.62,2.72); b=max(0,1-abs(t-3.22)/.07); P.eye.set(.6*ss(t,2.95,3.02),0,max(1-e,b)); hide(P.eye.g,t<2.60); E_.data.energy=2.6*e
        z1=ss(t,.95,1.7); z2=ss(t,2.1,3.7); up(c,mix(mix((-.95,.42,1.50),(-1.00,-.35,1.22),z1),(-1.08,1.36,1.645),z2),mix(mix((DX+.02,1.4,1.52),(-1.02,1.8,1.17),z1),(-1.08,1.78,1.655),ss(t,2.1,2.9)),t,.0025,.02*(1-z2))
    return u
