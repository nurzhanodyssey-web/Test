# Планы серии «Павел I»
from pk import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
@shot
def s_tcast():
    sky('#3a3a44',.8); floor(20,20,mat(tex='concrete',rough=.9),(0,0,0),.5); P=[PV(),PIS(),GRN(0),GRN(1),KIZ(True),KIZ(False),OFP(0),OFP(1),OFP(2),OFP(3),GEN1(),LDY()]
    for i,p in enumerate(P): p.root.location=((i%6-2.5)*1.02,1.9*(i//6==0),.85*(i//6==0)); p.live(1,(0,0),.12); p.solve()
    H=roundhat(P[10].head); H.location=(0,0,.335); light('AREA',(-2,-4,4),300,'#ffffff',1,(0,0,1)); light('AREA',(3,-3,3),120,'#ffd0a0',1,(0,0,1)); c=Cam(34)
    def u(t,k): c.look((0,-6.2,1.9),(0,0,1.55),0)
    return u
@shot
def s_theads():
    sky('#3a3a44',.8); P=[PV(),PIS(),GRN(2),KIZ()]
    for i,p in enumerate(P): p.root.location=((i-1.5)*.60,0,0); p.live(1,(0,0),.12); p.solve()
    light('AREA',(-2,-4,3),160,'#ffffff',1,(0,0,1.4)); light('AREA',(3,-3,3),60,'#ffd0a0',1,(0,0,1)); c=Cam(46)
    def u(t,k): c.look((0,-3.9,1.55),(0,0,1.46),0)
    return u
@shot
def s_tprops():
    sky('#3a3a44',.8); floor(20,20,mat(tex='concrete',rough=.9),(0,0,0),.5); wdesk((-.6,0,0)); C,st=cset(cx=-.6,cy=0); PG=Page('pr_text',.34,(-.55,-.12,.80),-1.35); q=quill(None,.34); q.location=(-.2,-.1,.76); TL=TLine('tl_gen',.28,PG.g,(0,0,-.10)); TL.u(.6); HQ=HandQ(sc=1); HQ.u(TL.tip(.6)); coins((.0,-.2,.76),8); coinpile((-.95,-.22,.76),40,.08); pouch(None,(.05,.1,.76)); g=grob(None,(1.3,.2,.5),yaw=.5); l=lid(None,(1.9,.9,.4)); l.rotation_euler=(0,.3,.5); trestle(.7); sole(None,(.4,-1.2,.02),0,2)
    light('AREA',(-2,-4,3),160,'#ffffff',1,(0,0,.8)); light('AREA',(3,-3,3),60,'#ffd0a0',1,(0,0,1)); c=Cam(36)
    def u(t,k): c.look((.1,-3.0,2.2),(.2,0,.75),0)
    return u
@shot
def s_tcity():
    sky_grad('#9db4d8','#3f5f98',.8,0,.45); light('SUN',(0,0,20),2.0,'#ffe0b8',.03,(7,5,-3)); snowground(120,140,(0,40,0),.1); castle(None,(4,22,0),e=.6); kibitka((-3.0,3,0),.7); shlag((1.2,1,0))[1].rotation_euler=(0,-.5,0); verstp((-.4,.6,0)); steps2([(.3,-3+.3*i) for i in range(8)]); c=Cam(34)
    def u(t,k): c.look((-1,-9,2.2),(1,6,2.8),0)
    return u
# ================================================================ РУЛЕТКА
ORD=['st','q1','na','ca','q2','dr','iv','TIw','ne','st','q2','na','ca','q1','dr','iv','CEw','ne','st','q1','na','PA','ca','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); tm=TIM('king'); tm.look(0,0,.2); tm.solve(); C['TIw']=group(tm.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('PA')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='PA': win=PV(hands=('hold','hold')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.90,)*3; SC=Scroll('pr_sign',.40,.62,win.body,(0,-.345,1.10))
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
        # медленный взгляд исподлобья; на «человек-приказ» свиток с хлопком разворачивается вниз
        y=ss(t,4.35,4.95); z=ss(t,5.36,5.62); f_=eo(t,5.66,5.98); e_=math.exp(-max(0,t-6.01)*8)*ss(t,5.90,6.01); hz=.90+.21*z; hy=-.24-.10*z; sp=.17
        win.L=V((-sp,hy,hz)); win.R=V((sp,hy,hz)); win.eh=[V((-1,.3,-.5)),V((1,.3,-.5))]; SC.g.location=(0,hy-.012,hz+.004); SC.u(.07+(.60-.07)*f_,.05*e_*math.sin((t-5.98)*30)+.03)
        win.live(t,(-.30*(1-y)+.04*ss(t,6.2,6.6),.0),.40-.20*y-.18*z,yaw=-.22*(1-y)+.02,pitch=.05*(1-y)-.03+.05*e_,k=.3,anger=.30+.55*z,blink=t>4.4 and t<5.3,dz=-.014*e_); win.face(smile=-.55+.10*ss(t,6.6,7.0),w=.9)
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,7.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.85,1.52),z),(-.05,-2.10,1.46),y); tg=mix(mix((0,0,1.52),(0,0,1.44),z),(.0,0,1.38),y); sh_=.014*math.exp(-max(0,t-5.98)*8)*math.sin((t-5.98)*70)*(t>5.98); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1))
    return u
# ================================================================ МИР
def dayw(k=1.0,sun=(6,8,-3.2),warm=True): sky_grad('#f3c6a2' if warm else '#cfe0f0','#6f93c8',.85*k,.0,.45); light('SUN',(0,0,20),2.5*k,'#ffd2a0' if warm else '#fff0dc',.03,sun); light('SUN',(0,0,20),.45*k,'#8fb0ff',.4,(-4,5,-4))
def night0(k=.9,moonp=(9,70,30),mr=3.2): frostair(k); moonl(1.25,(7,7,-6)); moon(moonp,mr)
def flagp(par=None,loc=(0,0,0),c='#c02a2a',h=3.2):   # знамя: древко и полотнище волной
    g=empty(loc,par); IK(cyl(.03,h,(0,0,h/2),mat('#d8c8a0',rough=.7),g,seg=10),.006); IK(loft([(0,.02,.02),(.06,.05,.05),(.20,.01,.01)],GOLD(.3),g,(0,0,h),seg=10),.005); n=14; o=IK(obj('fl',mesh([(x/n*1.35,0,z) for z in(0,.95) for x in range(n+1)],[(i,i+1,i+n+2,i+n+1) for i in range(n)]),mat(c,rough=.9),g,(0,0,h-1.05)),.008)
    def u(t):
        for i,v in enumerate(o.data.vertices): q=(i%(n+1))/n; v.co.y=.16*q*math.sin(q*7-t*7)+.05*q*math.sin(t*3); v.co.z=(i//(n+1))*.95-.10*q*q+.03*math.sin(q*6-t*6)
        o.data.update()
    return g,u
@shot
def s_piter():
    dayw(1,(7,6,-3.4)); fast(); snowground(200,200,(0,60,0),.12); castle(None,(1.0,25,0),1.0,.35); petersburg(40,8,.4,False,0); G=[]
    for i in range(2): p=GRN(i,line=.008); m=musket(line_) if 0 else musket(); G.append((p,m)); 
    CC=[]
    for p,m in G: m.parent=p.root; CC.append(group(p.root))
    I=[(ginst(CC[(r+q)%2],((q-2)*1.02,3.0*r,0)),r) for r in range(5) for q in range(5)]; F,fu=flagp(None,(-3.3,2.2,0)); F2,fu2=flagp(None,(3.3,2.2,0),'#2f5fa0'); F2.scale=(-1,1,1); PF=dcloud(8,1.5,3,'#eef6ff',.5,1.2); c=Cam(38)
    def u(t,k):
        for p,m in G: b=marching(p,t,1.55,.30); p.live(t,(0,0),.10,k=.15,dz=b,pitch=-.03); m.location=V((.255,-.13,.80+b)); m.rotation_euler=(.10,.02,0); p.R=V((.25,-.17,.80)); p.eh=[V((-.5,.6,-.4)),V((.8,.6,-.4))]; p.face(smile=-.4)
        y=4.2-1.55*t; [setattr(o,'location',(o.location.x,y+3.0*r,0)) for o,r in I]; fu(t); fu2(t+1); F.location.y=y+1.5; F2.location.y=y+1.5; PF((t*1.55%1)*.65,(0,y-.2,.05),.8)
        q=glide(k); c.look((-.9+.9*q,-7.2+.9*q,.55+.85*q),(.6-.6*q,6,5.6-3.6*q),-.05+.05*q)
    return u
@shot
def s_hats():
    dayw(1,(6,7,3.0)); fast(); snowground(120,140,(0,40,0),.10); petersburg(16,6,.3,False,1.5,9.4); p=GEN1(); H=roundhat(); g=GRN(1); c=Cam(38); TH=.78; ST=dcloud(6,.35,2,'#ffffff',.6,.6)
    def u(t,k):
        w=ss(t,0,.55); b=p.walk(1.0*cl(t/.62),.18*(1-ss(t,.36,.62))+.001); p.root.location=(-.62+.34*w,-.05,0); p.root.rotation_euler=(0,0,.30-.18*w); s_=ss(t,TH,TH+.10)
        p.L=mix(V((-.27,-.10,.80)),V((-.30,-.22,1.42)),s_); p.R=mix(V((.24,-.24,1.05)),V((.30,-.22,1.44)),s_); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; p.live(t,(.35-.35*s_+.2*ss(t,.35,.6)*(1-s_),.0-.75*s_),.18*(1-s_),brow=1.0*s_,k=.3,pitch=-.06-.16*s_,dz=(b or 0)-.05*math.exp(-max(0,t-TH)*7)*(t>TH),blink=t<TH-.2); p.face(smile=.75*(1-s_),open=.9*s_,w=1-.25*s_)
        a=ei(t,TH-.16,TH)-.75*ss(t,TH+.06,TH+.5); r=ss(t,.30,TH-.16); g.root.location=(.62,-.02,0); g.root.rotation_euler=(0,0,-.30); g.stand(lx=-.12,rx=.12); g.L=mix(mix(V((-.26,-.10,.80)),V((-.20,-.42,1.24)),r),V((-.70,-.30,1.72)),a); g.R=V((.27,-.05,.80)); g.eh=[V((-.4,.4,-1)),V((1,.3,-.4))]; g.live(t,(-.55,.15),.16,k=.2,anger=.8,yaw=-.35,lean=.05*a); g.face(smile=-.7)
        q=t-TH; p.root.rotation_euler
        if q<0:
            bpy.context.view_layer.update(); M=p.head.matrix_world@Matrix.Translation((0,0,.335)); H.location=M.translation; H.rotation_euler=M.to_euler(); u.h=(M.translation.copy(),M.to_euler())
        else:
            if not hasattr(u,'h'): H0=V((-.30,-.08,1.66))
            else: H0=u.h[0]
            H.location=H0+V((-.30*q+.20*q,-2.1*q,2.9*q-3.0*q*q)); H.rotation_euler=(9.5*q,2.0*q,3*q)
        ST(q,(-.25,-.15,1.75),1); q2=glide(k); s2=shk(t,TH,.022,7); c.look((.02+.10*q2,-3.35+.35*q2,1.42+s2),(.10,0,1.50+.05*q2+s2),-.03+.05*q2)
    return u
@shot
def s_waltz():
    sky('#2a1a14',.6); fast(); thall(14,8.4,5.2); [light('AREA',(-1.5,1+3.2*i,4.9),150,'#ffd090',1.5,(0,1+3.2*i,0)) for i in range(3)]; light('AREA',(-1.4,-3.4,2.8),60,'#ffe6c4',1,(0,0,1.2)); m_=CRT(0); l_=LDY(); g=GRN(1); T1=.72; PF=dcloud(6,.55,5,'#fff4e0',.16,.7); CD=[candle(None,(x,6.0,2.3),.22,None) for x in np_(-2.4,2.4,7)]; IK(tube([(-2.6,6,2.12),(2.6,6,2.12)],.03,GOLD(.3)),.006); [l2.root.__setattr__('location',(9,9,0)) for l2 in []]; c=Cam(37)
    def u(t,k):
        a=1.1+5.0*t; s_=ss(t,T1-.05,T1+.13); e=.20*math.exp(-max(0,t-T1)*6)*math.sin(max(0,t-T1)*15)
        for p,sg in((m_,-1),(l_,1)):
            o=V((sg*.31*math.cos(a),sg*.31*math.sin(a)*.9,0)); x=V((sg*.70,-.02,0)); p.root.location=o.lerp(x,s_); y0=a+(pi/2 if sg<0 else -pi/2); y0=math.atan2(math.sin(y0),math.cos(y0)); p.root.rotation_euler=(0,sg*(.16*s_+.0*e),mix(y0,sg*-.15,s_))
            p.L=V((-.16,-.44,1.12)).lerp(V((-.34,-.16,1.30+.04*math.sin(t*22))),s_); p.R=V((.18,-.44,1.16)).lerp(V((.34,-.16,1.30-.04*math.sin(t*22))),s_)
            p.eh=[V((-1,.1,-.4)),V((1,.1,-.4))]; p.live(t,(-sg*.75*s_,0),.55*(1-s_),k=.2,brow=.9*s_,side=0,pitch=-.05); p.face(smile=.8*(1-s_)-.2*s_,open=.75*s_,w=1-.2*s_)
        m_.stand(lx=-.10,rx=.10); z=eo(t,T1-.14,T1+.05); g.root.location=(0,.30-.32*z,0); hide(g.root,z<.02); g.root.scale=(1,1,1); g.stand(lx=-.12,rx=.12); g.L=mix(V((-.24,-.20,1.05)),V((-.60,-.18,1.36)),z); g.R=mix(V((.24,-.20,1.05)),V((.60,-.18,1.36)),z); g.eh=[V((-.3,.4,-1)),V((.3,.4,-1))]; g.live(t,(0,0),.20,k=.1,anger=.9,blink=False,dz=-1.0*(1-z)-.03*e); g.face(smile=-.75)
        PF(t-T1,(0,-.1,.10),1); [flick(q[1],None,t+i,0) for i,q in enumerate(CD)]; q=glide(k); s2=shk(t,T1,.022,7); c.look((.30-.34*q,-4.75+.55*q,1.30+s2),(0,.2,1.16+.10*q+s2),.03-.04*q)
    return u
@shot
def s_ten():
    night0(1.0,(-7.5,60,25),2.6); fast(); snowground(160,160,(0,50,0),.12); E=[]; N=7
    for i in range(N): t_=('ba1','ba2','ba3')[i%3]; g=empty((-15+5.1*i+.0,9+.7*(i%2)+(2 if i%3==0 else 0),0)); w,h,d=4.9,(5.6,6.6,6.0)[i%3],4; m=mat(tex=t_,rough=.95,emit=2.0,ecol='#000',etex=t_+'_e',name=f'nb{i}').copy(); E.append((g,m,d)); plane(w,h,(0,-d/2-.01,h/2),m,parent=g); IK(box((w,d,h),(0,0,h/2),mat(('#a87a34','#4f7a72','#96493e')[i%3],rough=.95),.02,parent=g),.02); IK(prism([(-d/2-.2,0),(-d/2+.6,1.0),(d/2-.6,1.0),(d/2+.2,0)],w+.2,snowm(),g,(0,0,h),(0,0,pi/2),bevel=.05),.02); [IK(box((.45,.45,.9),(x,0,h+1.2),mat('#8a4436',rough=1),.03,parent=g),.015) for x in(-w*.3,w*.28)]
    LG=[(light('AREA',(g.location.x,g.location.y-d/2-1.0,2.0),60,'#ffb050',2.6,(g.location.x,g.location.y-6,0))) for g,m,d in E]; em=[next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'] for g,m,d in E]
    gr=GRN(1,hands=('hold','relax')); LF=flant(None); LP=light('POINT',(0,0,0),26,'#ffc070',.05); budka((-2.6,2.6,0),.35); drift(.8,(2.9,2.2,0),(1.6,1,.32),4); c=Cam(37); BR=Breath(gr,1.5,.3)
    def u(t,k):
        for i,(e,l) in enumerate(zip(em,LG)): a=.20+.20*i+.02*(i%2); on=1-ss(t,a,a+.05); e.default_value=2.0*on; l.data.energy=60*on
        s_=ss(t,1.42,1.60); gr.root.location=(.15,-.1,0); gr.root.rotation_euler=(0,0,-.10); x=mix(-.9,.9,ss(t,.15,1.40)); b=gr.stand(lx=-.12,rx=.12); gr.L=V((-.34,-.40,1.36+.02*math.sin(t*5))); gr.R=V((.27,-.06,.80)); gr.eh=[V((-1,.1,-.7)),V((1,.3,-.4))]; gr.live(t,(x*(1-s_),-.12*(1-s_)),.12+.10*s_,yaw=.34*x*(1-s_),k=.2,anger=.65,pitch=-.04*(1-s_)); gr.face(smile=-.5); gr.solve(); bpy.context.view_layer.update(); q=gr.root.matrix_world@V((-.34,-.42,1.29)); LF.location=q; LF.rotation_euler=(.10*math.sin(t*3),.14*math.sin(t*2.4),0); LP.location=q+V((.02,-.06,-.26)); BR.u(t)
        q=glide(k); c.look((1.1-1.0*q,-5.6+2.1*q,1.0+.40*q),(.35-.25*q,3.0,3.1-1.25*q),.04-.04*q)
    return u
def flant(par=None,s=1.0):   # ручной фонарь со свечой
    g=empty((0,0,0),par); g.scale=(s,)*3; M=mat('#2a241e',rough=.5); IK(torus(.035,.005,(0,0,-.01),M,g,(pi/2,0,0),n=16),.002); IK(loft([(0,.02,.02,4),(-.06,.075,.075,4),(-.075,.08,.08,4)],M,g,(0,0,-.045),seg=16),.004); IK(box((.15,.15,.02),(0,0,-.355),M,.004,parent=g),.004); [IK(box((.012,.012,.23),(x*.066,y*.066,-.235),M,0,parent=g),.003) for x in(-1,1) for y in(-1,1)]; cyl(.018,.09,(0,0,-.30),mat('#f2ead2',rough=.6),g,seg=10); sph(.024,(0,0,-.225),emat('#ffd070',11),g,(.7,.7,1.7),10); return g
def wadp(par,loc,rot=(0,0,0),n=5,s=.15): g=empty(loc,par,rot); [IK(box((s,.004,s*.55),(.004*(i%2),.007*i,.004*i),mat(tex='assig',rough=.95),0,(0,.03*(i%3-1),0),g,fit=True),.0022) for i in range(n)]; return g
@shot
def s_cash():
    dayw(1,(7,6,-3.0)); fast(); snowground(120,140,(0,40,0),.10); g_=castle(None,(4.5,20,0),.9,.3); P=[OFP(1,hands=('open','hold')),OFP(2,hands=('open','hold')),OFP(0,hands=('open','hold'))]; W=[]; light('AREA',(-1.6,-3.0,2.6),46,'#ffe6c4',1,(0,0,1.3)); pc=pouch(None,s=.9); c=Cam(37)
    for i,p in enumerate(P): p.root.location=((i-1)*.72,.10+.25*(i!=1)-.35*(i==0),0); W.append(wadp(p.body,(0,0,0)))
    P[0].root.location=(0,-.30,0); P[1].root.location=(-.74,.35,0); P[2].root.location=(.76,.35,0)
    def u(t,k):
        for i,(p,w) in enumerate(zip(P,W)):
            d=.10*i; a=ss(t,.10+d,.42+d); b=ss(t,.55+d,.95+d); e=ss(t,1.18+d,1.26+d)-ss(t,1.30+d,1.42+d)+(ss(t,1.50+d,1.56+d)-ss(t,1.60+d,1.72+d)); h=V((.30,-.20,.92)).lerp(V((.20,-.52,1.18)),a).lerp(V((.085,-.235,1.12)),b); p.R=h+V((0,.030*e,.0)); p.L=mix(V((-.27,-.08,.80)),V((-.11,-.255,1.10)),ss(t,.35+d,.6+d)); p.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; p.stand(lx=-.11,rx=.11)
            q=h+V((-.03,-.075,.055)); z=V((.075,-.150-.03*p.torso.scale.x,1.115)); w.location=q.lerp(V((.07,-.158 if i else -.20,1.135)),b); w.rotation_euler=(-.15*b,.25-.45*b,.1); w.scale=(1,)*3
            s_=math.sin(t*4.2+i*1.7); p.live(t,(.75*(1 if s_>0 else -1)*(1-ss(t,1.05,1.2)),.05),.10,yaw=.22*s_*(1-ss(t,1.0,1.2)),k=.3,brow=.4,dz=-.008*e); p.face(smile=-.15+.75*ss(t,1.1,1.3))
        q=glide(k); pc.location=(0,9,-5); c.look((.55-.65*q,-2.75+.55*q,1.34+.04*q),(.0,0,1.27+.03*q),.03-.05*q)
    return u
@shot
def s_siber():
    dayw(1,(7,6,3.0)); fast(); snowground(160,160,(0,50,0),.10); castle(None,(-7,24,0),1,.3); petersburg(34,6,.3,False,12); P=[OFP(1),OFP(3),OFP(2),OFP(0)]; H=[OFP(0,hat=False) for _ in range(0)]; X=(-.90,-.30,.32,.92); [setattr(p.root,'location',(x,0,0)) for p,x in zip(P,X)]; V_=P[2]; HT=[o for o in V_.head.children if o.type=='EMPTY']; HF=tricorne_free(); g,HR,d_=kibitka(None and 0 or (9,-1.05,0),pi/2*1.0,c='#6a2a20'); PF=[dcloud(5,.9,i,'#eef6ff',.7,.8) for i in range(6)]; steps2([(.32,-.02),(.32,.08)],0,1.0,.09); light('AREA',(-2,-4,3),60,'#ffe6c4',1,(0,0,1.2)); t0=A('siber',18.44); vx=-13.0; tc=t0+.27; c=Cam(38)
    def u(t,k):
        x=.6+vx*(t-tc); g.location=(x,-1.0,.05*(.5-.5*math.cos(t*16))); g.rotation_euler=(.02*math.sin(t*17),0,-pi/2); HR.walk(t*3.6,.42,t); 
        if d_: d_.live(t,(0,0),.1,k=.3); d_.L=V((-.12,-.42,1.0)); d_.R=V((.12,-.42,1.0)); d_.face(smile=.5)
        gone=t>=tc-.03; hide(V_.root,gone); hide(HF,not gone); q=max(0,t-tc); zf=1.62+.95*q-2.6*q*q; f=q-1.0; HF.location=(.32+.10*math.sin(min(q,.98)*5),-.05,max(.06,zf)); af=1-ss(q,.80,.98); HF.rotation_euler=(.5*math.sin(q*6)*af,.3*math.sin(q*5)*af,3*min(q,.98))
        [f_(t-tc+.18-.05*i,(1.8-.75*i,-1.0,.25),1,(-3,0,.3)) for i,f_ in enumerate(PF)]
        for i,p in enumerate(P):
            sw=ss(t,tc+.05,tc+.25)*(1-ss(t,tc+.9+.1*i,tc+1.05+.1*i)); sg=(1,1,0,-1)[i]; n0=ss(t,tc+1.15,tc+1.3); p.stand(lx=-.07,rx=.07); wb=math.exp(-max(0,t-tc)*4)*(t>tc); p.L=V((-.26,-.06,.80)); p.R=V((.26,-.06,.80)); p.live(t,(sg*.85*sw,-.05-.35*sw*0),.08,yaw=.12*sg*sw,brow=.2+.7*sw,k=.15,blink=t<tc-.3 or t>tc+1.2,lean=-.0,side=-.05*wb*math.sin(t*20)); p.face(smile=-.25-.3*sw,w=1-.2*sw)
        q=glide(k); s2=shk(t,tc,.018,6); c.look((-.15+.30*q,-4.35+.75*q,1.18+s2),(.02+.12*q,0,1.10+.02*q+s2),-.03+.04*q)
    return u
def tricorne_free(trim='#dfe3ea'):   # отдельная треуголка: низ в нуле
    f=type('F',(),{})(); g=empty(); f.head=empty((0,0,-.318),g); f.I=lambda o,k=1:ink(o,.006*k); tricorne(f,trim=trim,tilt=(0,0,0)); return g
# ================================================================ ПРАВИЛО
@shot
def s_signq():
    sky('#0c0a10',.35); W=mat(tex='damr',rough=.95); box((6,.1,4),(0,1.6,2),W,0,uv=.4); p=PV(); light('AREA',(-.75,-1.15,1.95),13,'#ffd6a0',.35,(0,0,1.45)); light('AREA',(1.3,.5,2.2),30,'#ff5a3a',.5,(0,0,1.5)); light('AREA',(.9,-1.4,1.0),2.2,'#6f9cff',.6,(0,0,1.4)); c=Cam(46)
    def u(t,k):
        a=ss(t,.10,.62); p.root.rotation_euler=(0,0,.75*(1-a)); p.live(t,(-.55*(1-a),.05),.30-.16*a,yaw=.20*(1-a),pitch=.10-.12*a,k=.2,anger=.55+.35*a,blink=t<.3); p.face(smile=-.7,w=.9); q=glide(k); c.look((.05-.05*q,-1.42+.42*q,1.45),(.0,0,1.455+.01*q),.05-.05*q)
    return u
@shot
def s_rulebig():
    sky('#0a0608',.3); Dk=mat(tex='wood_desk',rough=.4,bump=.12,tint='#6a4030'); box((4,3,.1),(0,.4,-.05),Dk,0,uv=.9); PG=Page('pr_blank',1.0,(0,.05,.004),-pi/2+.001); T1,T2=.17,.74; h=armprop('fist','c_pvs','skin_p1',1,S=mat(GLV,rough=.8)); IK(loft([(.085,.052,.052),(.075,.078,.074),(.005,.054,.052),(.0,.04,.04)],mat(GLV,rough=.8),h,seg=18),.004); h.scale=(2.3,)*3; st=empty(); G=GOLD(.3); IK(loft(srings([(0,.115,.115),(.03,.118,.118),(.05,.085,.085),(.09,.040,.040),(.20,.034,.034),(.30,.052,.052),(.34,.03,.03)],3),G,st,seg=26),.005); W=mat('#a61a1e',rough=.35,spec=.6); BL=[]
    for x,y,s_ in((-.20,.24,1.0),(.20,-.14,1.0)): b=empty((x,y,.006)); r=random.Random(int(x*100)); pts=[((.15+.025*math.sin(i*1.9)+r.uniform(-.008,.008))*math.cos(i*pi/14),(.15+.025*math.sin(i*1.9)+r.uniform(-.008,.008))*math.sin(i*pi/14)) for i in range(28)]; IK(prism(pts,.028,W,b,(0,0,.014),(pi/2,0,0),bevel=.010),.005); IK(torus(.100,.010,(0,0,.030),W,b,n=30),.002); plane(.13,.13,(0,0,.032),mat(tex='sealp',rough=.35),(-pi/2,0,0),b) if os.path.exists(T+'sealp.png') else None; BL.append(b)
    light('AREA',(-1.0,-.9,1.5),34,'#ffd8a8',.4,(0,.1,0)); light('AREA',(1.3,.9,.9),30,'#ff4030',.5,(0,0,0)); DS=[dcloud(5,.5,i,'#ffcfa0',.30,.6) for i in range(2)]; c=Cam(38)
    def u(t,k):
        K=[(0,(-.20,.24,.55)),(T1-.05,(-.20,.24,.46)),(T1,(-.20,.24,.03)),(T1+.14,(-.20,.24,.03)),(T1+.36,(.20,-.05,.62)),(T2-.06,(.20,-.14,.52)),(T2,(.20,-.14,.03)),(T2+.22,(.20,-.14,.03)),(T2+.75,(.55,-.55,.85)),(3,(.9,-1.2,1.1))]; q=key(t,K)
        if T1-.05<t<T1: q=V(K[1][1]).lerp(V(K[2][1]),ei(t,T1-.05,T1))
        if T2-.06<t<T2: q=V(K[5][1]).lerp(V(K[6][1]),ei(t,T2-.06,T2))
        st.location=q; st.rotation_euler=(.05*q.z,.15*q.z,0); orient(h,(-.62,.30,-.45),.35); h.location=q+V((0,0,.225))-(h.rotation_quaternion@(V((-.020,-.020,-.095))*2.3)); [setattr(b,'scale',((1.0 if t>=a else .001),)*3) for b,a in zip(BL,(T1,T2))]; [d(t-a,(b.location.x,b.location.y,.03),1) for d,a,b in zip(DS,(T1,T2),BL)]
        g=glide(k); s2=shk(t,T1,.030,8)+shk(t,T2,.034,8); c.look((.03-.05*g,-.62+.12*g,1.62-.18*g+s2),(0,.06+s2*.6,0),-.04+.07*g)
    return u
# ================================================================ КАНЦЕЛЯРИЯ
def pisdesk(st,win=(-1.25,1.72),port=(.80,1.98),shelf=1.75,hook=None,cp=15,dz=.76,**k):   # писарь за столом: стол, свеча, чернильница; st — позы кистей
    office(win,port,shelf,hook=hook,**k); p=PIS(hands=st); p.root.location=(0,.50,0); p.sit(.46); chair((0,.66,0),pi,'wood_dark'); wdesk((0,0,0)); C,S=cset(dz=dz,cx=0,cy=-.02,cpower=cp); return p,C,S
def bl(p,w): return V(w)-p.root.location-V((0,0,getattr(p,'sitz',0)))   # мировая точка -> кисть (кукла без поворота)
def kl(k=1,c='#ffc98a',loc=(-1.0,-1.8,2.1),to=(0,.4,1.2),s=.7): return light('AREA',loc,34*k,c,s,to)
@shot
def s_portsrc():   # портрет Павла для стен
    sky('#5a4a3a',.7); box((4,.1,4),(0,1.2,1.6),mat('#4a3226',tex='concrete',rough=1,tint='#8a6446'),0); p=PV(); light('AREA',(-1.2,-1.6,2.3),44,'#ffe0b8',.5,(0,0,1.4)); light('AREA',(1.4,-.6,1.6),10,'#8fb0ff',.5,(0,0,1.4)); c=Cam(52)
    def u(t,k): p.root.rotation_euler=(0,0,.22); p.live(1,(-.1,.05),.20,k=0,yaw=-.12,anger=.35,blink=False,pitch=-.05); p.face(smile=-.35,w=.8); c.look((0,-1.85,1.42),(0,0,1.36))
    return u
@shot
def s_you():
    fast(2,1,4); p,C,S=pisdesk(('fist','fist'),cp=14); kl(1.1); light('AREA',(1.3,.9,1.9),12,'#6f9cff',.5,(0,.4,1.2)); PG=sheetp('pr_text',.26,(.0,.02,.764),.04); sheetp('pr_blank',.26,(-.03,.04,.762),-.25); Q=quill(None,.34); [pstack((x,y,0),n,.30,i) for i,(x,y,n) in enumerate(((1.15,-.35,52),(-1.25,.1,64),(1.32,.35,70)))]; c=Cam(37)
    def u(t,k):
        r=ss(t,.10,.42); w=(1-r); a=t*13; tip=V((.045+.05*math.sin(a*.23),.03+.008*math.sin(a),.768+.05*r)); Q.location=tip; Q.rotation_euler=(-.35,.30,.2); g=ss(t,.50,.70)-ss(t,1.02,1.2); p.R=bl(p,tip+V((.045,.035,.075))); p.L=bl(p,(-.17,.13,.785)).lerp(V((-.075,-.275,1.425)),g); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]
        p.live(t,(0,-.75*w+.03),.10+.30*w,pitch=.26*w-.02,k=.3,brow=.55*r,low=.0,dz=None,blink=t>.5); p.face(smile=.15*r,w=1); flick(C[1],C[2],t,14); q=glide(k); c.look((.62-.55*q,-2.35+.68*q,1.62-.18*q),(.02,.35,1.17+.04*q),.04-.05*q)
    return u
@shot
def s_stack():
    fast(2,1,4); p,C,S=pisdesk(('flat','flat'),win=(-.95,1.80),port=None,shelf=1.6,cp=14); kl(1.0); g=GRN(1,hands=('flat','flat')); g.root.location=(.98,.42,0); g.root.rotation_euler=(0,0,-1.15); B=empty(); pstack((0,0,0),34,.30,5,B); T1=.86; D_=dcloud(7,.4,3,'#ffe6bc',.35,.8); FP=[sheetp('pr_text',.20,(0,0,0),i) for i in range(4)]; light('AREA',(1.6,-1.2,2.2),16,'#ffc98a',.5,(.9,.4,1.3)); c=Cam(36)
    def u(t,k):
        a=ei(t,T1-.24,T1); hh=mix(1.32,.762,a) if t<T1 else .762; hz=hh+(.06*math.sin(cl((t-.1)/.5)*pi) if t<T1 else 0); x=mix(.46,.13,ss(t,.18,T1-.12)); B.location=(x,-.08,hz); B.rotation_euler=(0,0,.05); W=g.root.matrix_world.inverted(); bpy.context.view_layer.update(); W=g.root.matrix_world.inverted(); r=ss(t,T1+.12,T1+.42)
        for i,s_ in enumerate((-1,1)):
            h=W@V((x+.17,-.08+s_*.13,hz+.10)); h0=V((s_*.27,-.08,.80)); v=V(mix(tuple(h),tuple(h0),r)); 
            if i==0: g.L=v
            else: g.R=v
        # руки гренадера: левая ближе к зрителю
        g.L,g.R=(g.L,g.R) if (W@V((x,-.08-.13,hz))).x<(W@V((x,-.08+.13,hz))).x else (g.R,g.L); g.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; g.live(t,(0,-.2),.2,k=.2,anger=.6,lean=.10*a*(1-r)); g.face(smile=-.6)
        j=math.exp(-max(0,t-T1)*8)*math.sin(max(0,t-T1)*30)*(t>T1); up=ss(t,T1+.25,T1+.62); p.L=bl(p,(-.27,.13,.79+.03*j)); p.R=bl(p,(.32,.13,.79+.03*j)); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]; b=ss(t,T1-.02,T1+.06)*(1-ss(t,T1+.10,T1+.22)); p.live(t,(.55*(1-ss(t,T1,T1+.1)),.35*(1-ss(t,T1,T1+.1))-.1),max(.10,b),brow=.9*ss(t,.3,.6),k=.2,blink=False,dz=p.sitz-.02*j+.06*up-.05*ss(t,.6,T1),roll=.10*up); p.face(smile=-.6*ss(t,.5,.8),w=.8)
        D_(t-T1,(x,-.10,.80),1)
        for i,f in enumerate(FP): q=max(0,t-T1-.02*i); a_=i*1.7+.5; f.location=(x+math.cos(a_)*(.25+.62*(1-math.exp(-3*q))),-.15-.22*abs(math.sin(a_))-.25*(1-math.exp(-2.5*q)),1.05+.45*(1-math.exp(-4*q))-.42*q*q*(.7+.2*i)) if t>T1 else (0,5,-3); f.rotation_euler=(-pi/2+.7*math.sin(q*5+i),.6*math.sin(q*4+i*2),i+q*2)
        flick(C[1],C[2],t,14*(1-.5*math.exp(-max(0,t-T1)*6)*(t>T1))); q=glide(k); s2=shk(t,T1,.018,7); c.look((-.30+.30*q,-3.05+.35*q,1.62-.05*q+s2),(.26-.12*q,.30,1.16+s2),-.03+.04*q)
    return u
@shot
def s_sleep():
    fast(2,1,4); p,C,S=pisdesk(('fist','fist'),win=(-1.05,1.85),port=(.86,1.95),cp=12); kl(.7); B=pstack((.52,-.12,.76),20,.26,5); Q=quill(None,.34); BR=[plane(1,1,(0,0,-5),emat('#fff',1.5,1)) for _ in range(0)]; c=Cam(40)
    def u(t,k):
        d=ss(t,.0,.42)*.55; n=ss(t,.40,.52)*(1-ss(t,.62,.98)); f=d*(1-.75*n)+.55*ss(t,.70,1.25); lid=.45+.30*ss(t,0,.3)-.45*n+.60*ss(t,.70,1.0); p.live(t,(.05,-.35+.3*n),cl(lid),pitch=.42*f,roll=.12*f,k=.3,blink=False,brow=.5*n-.2,dz=p.sitz-.05*f); p.face(smile=-.05,open=.22*ss(t,.75,1.1)*(1+.4*math.sin(t*6)),w=.9); tip=V((.06+.01*math.sin(t*2),.03,.768)); Q.location=tip; Q.rotation_euler=(-.35+.25*f,.30+.35*f,.2); p.R=bl(p,tip+V((.045,.035,.075))); p.L=bl(p,(-.18,.12,.785)); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]; flick(C[1],C[2],t,12); q=glide(k); c.look((-.42+.30*q,-1.72+.30*q,1.42-.08*q),(.02,.32,1.22-.05*q),-.04+.03*q)
    return u
@shot
def s_bump():
    sky('#0c0a12',.35); fast(2,1,4); box((3,3,.1),(0,.3,-.055),mat(tex='wood_desk',rough=.4,bump=.12,tint='#8a5c40'),0,uv=.9); PG=Page('pr_text',.86,(.02,.10,.001),-pi/2); h=HandQ(sc=1.25); TB=.60; bl=plane(1,1,(0,0,.0045),(lambda m:m)(mat(tex='blot',alphatex='blot',rough=.12,spec=.8) if 0 else rmat('blot')),(-pi/2,0,0)); bl.data.materials[0].node_tree.nodes['PR'].outputs[0].default_value=2; bl.visible_shadow=False; ln=tube([(0,0,0),(1,0,0)],.0045,mat('#1a1c36',rough=.3)); inkwell(None,(.42,.52,0),1.3); light('AREA',(-.8,-.5,1.1),16,'#ffc07a',.35,(0,.1,0)); light('AREA',(1.0,.9,.7),7,'#6f9cff',.5,(0,0,0)); DR=[IK(sph(.010+.004*(i%3),(0,0,-1),mat('#14162c',rough=.1,spec=.8)),.001) for i in range(7)]; P0=V((-.10,.02,.006)); P1=V((.10,-.05,.006)); c=Cam(42)
    def u(t,k):
        j=ss(t,TB-.16,TB); b=back(t,TB,TB+.16,2.2) if t>TB else 0; tip=P0+V((.055*ss(t,0,.38),.010*math.sin(t*30)*(t<.38),0)); tip=tip.lerp(P1,j); tip+=V((.0,0,.0+.10*ss(t,TB+.18,TB+.40))) ; h.u(tip,(.34-.25*j,-.30,.90),(-.62,.52,-.42),0); setpts(ln,[tuple(P0+V((.055,0,-.001))),tuple((P0+V((.055,0,-.001))).lerp(tip if t<TB else P1,1 if j>0 else 0))]); ln.hide_render=j<=0
        s_=.34*max(0,b)*(1+.25*ss(t,TB+.1,1.3)); bl.scale=(s_+1e-4,)*3; bl.location=(P1.x,P1.y,.0055); bl.hide_render=t<TB
        for i,o in enumerate(DR): q=t-TB; a=i*.9+.3; o.location=(P1.x+math.cos(a)*.55*q,P1.y+math.sin(a)*.45*q,.01+1.6*q-6.5*q*q) if 0<q and .01+1.6*q-6.5*q*q>0 else (0,0,-1)
        q=glide(k); s2=shk(t,TB,.010,8); c.look((.02+.05*q,-.62+.14*q,.86-.22*q+s2),(.02+.06*q,-.02,.02+s2),.05-.08*q)
    return u
# ================================================================ КИЖЕ
def kiz_hook(x,back=2.05,gen=False,z=.02,yaw=0):   # пустой мундир на вешалке, шляпа сверху
    p=KIZ(gen); p.root.location=(x,back-.30,z); p.root.rotation_euler=(0,0,yaw); return p
@shot
def s_hook():
    fast(2,1,4); office(win=(-.98,1.75),port=None,shelf=None,hook=.10); p=kiz_hook(.10,z=.10); kl(.55,loc=(-.9,-.9,1.0),to=(.1,1.8,1.3),s=.4); C=candle(None,(-.62,1.05,.98),.17,9); IK(box((.5,.4,.96),(-.62,1.10,.40),mat(tex='wood_dark',rough=.7),.02,uv=.8),.006); light('AREA',(1.4,.9,2.3),16,'#6f9cff',.5,(.1,1.8,1.3)); c=Cam(37)
    def u(t,k):
        w=.035*math.sin(t*2.6+.4); p.stand(lx=-.075,rx=.075); p.root.rotation_euler=(0,w,.05*math.sin(t*1.7)); a=ss(t,.62,1.05); p.L=V((-.235+.02*math.sin(t*2.6),-.02,.79)); p.R=V((.235+.02*math.sin(t*2.6),-.02-.05*a,.79+.03*a)); p.live(t,(0,0),k=.0,blink=False,yaw=.55*a,dz=0); p.hatk.rotation_euler=(-.06,0,0); flick(C[1],C[2],t,9); q=glide(k); c.look((-.42+.34*q,-1.35+.72*q,1.30+.10*q),(.08,1.7,1.24+.10*q),-.04+.05*q)
    return u
@shot
def s_sign():
    sky('#100a0c',.35); fast(2,1,4); box((3,3,.1),(0,.3,-.055),mat(tex='velvet',rough=.9,tint='#7a2430'),0,uv=1.2); PG=Page('pr_top',.92,(0,.14,.001),-pi/2); K1=TLine('tl_kije',.70,PG.g,(0,0,.0)); K1.u(1); S_=TLine('tl_sign',.62,PG.g,(.06,0,-.30)); h=HandQ('c_pvs','skin_p1',1.3,glove=True,c='#fff8ea'); inkwell(None,(.50,.34,0),1.3); [coin(None,(.52+.05*i,.05+.03*i,.004),r=.035) for i in range(0)]; light('AREA',(-.8,-.9,1.2),17,'#ffd6a0',.35,(0,-.2,0)); light('AREA',(1.1,.5,.8),9,'#ff5a4a',.5,(0,-.1,0)); c=Cam(42)
    def u(t,k):
        r=cl((t-.12)/1.02); r=.85*r+.15*ss(r,0,1); S_.u(r); tp=S_.tip(r,t,0); l_=.09*(1-ss(t,.02,.12))+.16*ss(t,1.18,1.42); h.u(tp+V((.10*ss(t,1.18,1.5),-.02*ss(t,1.18,1.5),l_)),(.34,-.30,.90),(-.62,.52,-.42),0,0); q=glide(k); c.look((-.06+.12*q,-.92+.14*q,1.22-.16*q),(.02+.03*q,-.05,.0),-.05+.06*q)
    return u
def three(P,xs=(-.55,.0,.55),ys=(0,.12,0)):
    for p,x,y in zip(P,xs,ys): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,-x*.18)
def corridor_(k=1):   # приёмная: штоф, портрет, канделябры
    sky('#241a18',.5*k); floor(8,8,mat(tex='parquet',rough=.2,spec=.6),(0,0,0),.45); D_=mat(tex='damb',rough=.95); box((8,.12,3.6),(0,1.5,1.8),D_,0,uv=.30); W=mat('#e6dcc4',rough=.8); IK(box((8,.10,.85),(0,1.44,.42),W,.01),.008); IK(box((8,.13,.07),(0,1.42,.88),W,.01),.006); portrait((0,1.42,2.28),.72); return [candle(None,(s*1.05,1.30,1.72),.18,7*k) for s in(-1,1)]
def readers(P,t,TT,shd,holdy=-.40):   # лист переходит из рук в руки: TT — моменты [взял, передал]
    n=len(P); X=[p.root.location.x for p in P]; i=0
    seg=[(TT[j],TT[j+1]) for j in range(n)]; pos=None
    for j,(a,b) in enumerate(seg):
        if a<=t or j==0: i=j
    a,b=seg[i]; me=V((X[i]+.02,P[i].root.location.y+holdy,1.10)); nx=V((X[i+1]+.02,P[i+1].root.location.y+holdy,1.10)) if i+1<n else me+V((.42,.02,-.02)); g=ss(t,b-.20,b); pos=me.lerp(nx,g); pos.z+=.05*math.sin(g*pi); shd.location=pos; shd.rotation_euler=(-.55,.05*math.sin(t*9),(-.10 if g<.5 else .1)*math.sin(g*pi))
    for j,p in enumerate(P):
        aj,bj=seg[j]; on=ss(t,aj-.24,aj-.02)*(1-ss(t,bj+.02,bj+.22)); L0=V((-.26,-.06,.80)); R0=V((.26,-.06,.80)); bpy.context.view_layer.update(); W=p.root.matrix_world.inverted(); l_=W@(pos+V((-.165,.02,.0))); r_=W@(pos+V((.165,.02,.0))); p.L=L0.lerp(l_,on*(1-ss(t,bj-.16,bj+.04))); p.R=R0.lerp(r_,on*(1-ss(t,bj-.16,bj+.02))); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]
        rd=ss(t,aj,aj+.10)*(1-ss(t,bj-.22,bj-.08)); gu=ss(t,bj-.05,bj+.06)*(1-ss(t,bj+.16,bj+.30)); yield j,p,rd,gu,(aj,bj)
@shot
def s_dare():
    fast(2,1,4); CD=corridor_(); P=[OFP(1,hands=('hold','hold')),OFP(0,hands=('hold','hold')),OFP(2,hands=('hold','hold'))]; three(P); sh_=sheetp('pr_kije',.30,(0,0,0),0,None,False); sb=plane(.30,.424,(0,.004,0),mat('#d8c8a0',rough=.95),(0,0,pi),sh_); light('AREA',(-1.3,-2.6,2.4),44,'#ffe0b8',.9,(0,0,1.3)); light('AREA',(1.8,-1.0,2.0),16,'#8fb0ff',.7,(0,0,1.3)); TT=(.12,.78,1.44,9); c=Cam(37)
    def u(t,k):
        for j,p,rd,gu,(a,b) in readers(P,t,TT,sh_):
            w=ss(t,a+.22,a+.32); fin=ss(t,b+.02,b+.16) if b<5 else ss(t,1.86,2.0); p.stand(lx=-.08,rx=.08); wait=1-ss(t,a-.2,a); p.live(t,((.75 if j==0 else -.0)*0+(-.7*wait if j else 0)+.0,-.62*rd*(1-(fin if b>5 else 0))),.14*rd,brow=.85*w*(1-.4*fin),k=.15,pitch=.10*rd*(1-(fin if b>5 else 0))-.05*gu,yaw=-.18*wait*(j>0),dz=-.018*gu,blink=rd<.2); p.face(smile=-.25-.35*w,open=.35*w*(1-fin),w=1-.25*w); p.nose.location.x=0
        [flick(f,l,t+i,7) for i,(g,f,l) in enumerate(CD)]; q=glide(k); c.look((-.30+.60*q,-3.45+.30*q,1.42),(-.10+.20*q,0,1.20),-.03+.05*q)
    return u

# ================================================================ КАРАУЛ, СИБИРЬ
@shot
def s_guard():
    dayw(1,(7,6,-3.0)); fast(); snowground(120,140,(0,40,0),.10); castle(None,(-5.5,24,0),1,.3); petersburg(34,6,.3,False,10); budka((.42,.45,0),-.10); drift(.7,(1.7,.4,0),(1.3,1,.30),2); m=musket(None,(.70,.02,0)); m.rotation_euler=(-.10,.06,0); g=GRN(1,hands=('flat','relax')); BR=Breath(g,1.5,.3); steps2([(-.95+.0*i,-2.2+.32*i) for i in range(5)],pi,1.0); steps2([(.30,-1.5),(.30,-1.1),(.30,-.7)],pi*0,.95) if 0 else None; light('AREA',(-2,-3.4,2.6),50,'#ffe6c4',1,(0,0,1.2)); c=Cam(37)
    def u(t,k):
        w=ss(t,0,.50); b=g.walk(.25+.75*cl(t/.5),.17*(1-ss(t,.26,.50))+.001); g.root.location=(-.62+0*w,-.55+.45*w,0) if 0 else (-.80+.24*w,-.42+.12*w,0); g.root.rotation_euler=(0,0,mix(1.45,1.05,w)); s_=ss(t,.62,.80); d_=ss(t,1.45,1.62); h=V((-.195,-.13,1.69)); g.L=mix(V((-.26,-.06,.80)),h,s_*(1-d_)); g.R=V((.26,-.05,.80)); g.eh=[V((-1,-.1,-.2)),V((1,.2,-.5))]; g.live(t,(.0+.7*ss(t,1.62,1.75)*0,.02),.12,k=.12,anger=.35,yaw=-.15,dz=(b or 0)+.012*math.sin(cl((t-.62)/.2)*pi)); g.face(smile=-.35); BR.u(t)
        q=glide(k); c.look((.95-.75*q,-4.0+.55*q,1.10+.25*q),(-.08+.05*q,0,1.18+.06*q),.04-.05*q)
    return u
@shot
def s_none():   # изнутри будки: Павел заглядывает, а там пусто
    sky('#cfe0f0',.9); fast(2,1,4); W=mat(tex='wood_desk',rough=.9,bump=.3,tint='#6a5240'); [box((.10,3.2,3.2),(s*.62,1.4,1.5),W,0,uv=.7) for s in(-1,1)]; box((1.5,3.2,.1),(0,1.4,2.42),W,0,uv=.7); box((1.5,3.2,.1),(0,1.4,.02),W,0,uv=.7); [IK(box((.12,.14,2.6),(s*.60,-.16,1.2),mat(tex='budka',rough=.9),.01),.010) for s in(-1,1)]; IK(prism([(-.60,0),(-.40,.26),(0,.36),(.40,.26),(.60,0),(.60,.6),(-.60,.6)],.14,mat(tex='wood_dark',rough=.9),None,(0,-.16,1.98)),.010); snowground(60,60,(0,-32,0),.08); q_=group(castle(None,(0,0,0),.8,.2)); ginst(q_,(2.5,-20,0),(0,0,pi)); p=PV(); p.root.rotation_euler=(0,0,pi); BR=Breath(p,.9,.18); light('AREA',(.5,1.5,2.0),16,'#ffe6c4',.6,(0,-.4,1.5)); light('AREA',(-1.4,-1.8,2.8),40,'#fff0dc',.8,(0,-.4,1.5)); c=Cam(33)
    def u(t,k):
        a=back(t,.0,.24,1.6); f=ss(t,.40,.62); x=.36*math.sin((t-.18)*9)*(1-ss(t,.40,.55))*ss(t,.14,.2); p.root.location=(.0,-.95+.38*a,0); p.live(t,(-1.6*x*(1-f),-.05),.0+.14*f,yaw=1.0*x*(1-f),lean=.12*a,k=.15,brow=.95*(1-f),anger=1.0*f,blink=False,pitch=.03-.05*f,dz=.006*math.sin(t*70)*f); p.face(smile=-.8,open=.15*(1-f)+.35*f,w=.9+.2*f,z=0); p.L=V((-.40,-.16,1.24)); p.R=V((.40,-.16,1.24)); p.eh=[V((-.6,.4,-.8)),V((.6,.4,-.8))]; BR.u(t); q=glide(k); s2=.010*math.sin(t*61)*f; c.look((.06*q,1.95-.55*q,1.34+s2),(0,-.5,1.38+s2),.05-.07*q)
    return u
def roadsib(x=0): [IK(box((.10,.10,1.2),(s*2.2+x,4+7*i,.5),mat(tex='verst',rough=.85),.01,fit=True),.012) for s in(-1,1) for i in range(5)]
def firs(P,seed=2): F=pine_g(); R=random.Random(seed); [ginst(F,(x,y,0),(0,0,R.random()*6),s*R.uniform(.8,1.2)) for x,y,s in P]
def pine_g():   # ёлка в снегу
    g=empty(); M=mat('#2c4a3c',rough=1); IK(cyl(.14,.9,(0,0,.4),mat('#4a3020',rough=1),g,seg=8),.015)
    for j in range(5): z=.6+.72*j; r=1.35-.24*j; IK(loft([(z,r,r),(z+.10,r*.92,r*.92),(z+1.05,.06,.06)],M,g,seg=11),.02); IK(loft([(z+.12,r*.88,r*.88,2,0,0),(z+.24,r*.76,r*.76),(z+1.08,.07,.07)],snowm(),g,(0,0,.02),seg=11),.0)
    return group(g)
@shot
def s_exile():
    sky_grad('#c8d4e4','#7d97c0',.95,.0,.40); light('SUN',(0,0,20),1.5,'#ffe4c8',.08,(7,6,3)); light('SUN',(0,0,20),.45,'#8fb0ff',.4,(-4,5,-4)); fast(); snowground(200,220,(0,80,0),.16,paths=()); roadsib(); firs([(s*(4.2+2.1*(i%3)+.35*i),6+3.4*i,1.15) for i in range(11) for s in(-1,1)]); G,H_=shlag((-1.45,0,0),4.0); VP=verstp((.10,3.4,0),-.05); VP.scale=(1.35,)*3; P=[GRN(0),GRN(2)]; [setattr(p.root,'location',(x,-.35,0)) for p,x in zip(P,(-.90,.95))]; ms=[musket() for _ in P]; drift(1.4,(3.2,2.0,0),(1.6,1,.34),2); drift(1.2,(-3.4,1.5,0),(1.6,1,.34),5); c=Cam(37)
    def u(t,k):
        H_.rotation_euler=(0,-1.12*pop(t,.06,.74,.05),0)
        for i,(p,m) in enumerate(zip(P,ms)): guard(p,m,t,p.root.location.x,-.35,(-.35,.35)[i]); a=ss(t,.60,1.2); p.live(t,((.8 if i==0 else -.8)*mix(-.2,1,a)*.9,.0),.12,yaw=(.30 if i==0 else -.30)*a,k=.2,brow=.3*a); p.face(smile=-.4); p.stand(lx=-.08,rx=.08)
        q=glide(k); c.look((-.25+.30*q,-6.4+1.6*q,1.25+.20*q),(.08,2.0,1.60-.02*q),-.03+.04*q)
    return u
def guard(p,m,t,x,y,yaw=0,h=None): s=p.root.scale.x; p.root.location=(x,y,0); p.root.rotation_euler=(0,0,yaw); R_=Matrix.Rotation(yaw,3,'Z'); m.location=V((x,y,0))+R_@V((.325*s,-.17*s,0)); m.rotation_euler=(-.03,.02,yaw); p.R=V((.315,-.155,1.02)); p.eh=[V((-.5,.6,-.4)),V((.9,.4,-.4))]
def marchers(P,ms,t,rate,x=.62):
    for i,(p,m) in enumerate(zip(P,ms)): m.parent=p.root; b=marching(p,t,rate,.26,.55); m.location=V((.255,-.13,.80+b)); m.rotation_euler=(.10,.02,0); p.R=V((.25,-.17,.80)); p.eh=[V((-.5,.6,-.4)),V((.8,.6,-.4))]; yield i,p,b
@shot
def s_escort():
    dayw(.95,(7,6,-3.2),False); fast(); snowground(200,220,(0,60,0),.14); roadsib(); firs([(s*(3.6+2.0*(i%3)+.3*i),5+3.2*i,1.1) for i in range(10) for s in(-1,1)]); P=[GRN(1),GRN(0)]; ms=[musket() for _ in P]; g,HR,d_=kibitka((0,9,0),0,c='#5a4030') if 0 else (None,None,None); PF=dcloud(6,.7,3,'#eef6ff',.4,.8); BR=[Breath(p,1.4,.3) for p in P]; SN=[]; light('AREA',(-1.6,-3.4,2.4),40,'#ffe6c4',1,(0,0,1.2)); c=Cam(37); TT=A('escort',46.02)
    def u(t,k):
        s_=ss(t,TT,TT+.16)*(1-ss(t,TT+.52,TT+.66)); y=2.0-.95*t
        for i,p,b in marchers(P,ms,t,1.45): p.root.location=((-.54,.54)[i],y,0); sg=(1,-1)[i]; p.live(t,(sg*.95*s_,-.02),.12,k=.12,yaw=sg*.24*s_,brow=.15+.7*s_,dz=b); p.face(smile=-.35-.3*s_,w=1-.2*s_); BR[i].u(t)
        PF((t*1.45%1)*.7,(0,y,.05),.6); q=glide(k); c.look((.30-.34*q,y-4.55+.75*q,1.02+.42*q),(0,y,1.22+.02*q),.03-.04*q)
    return u
@shot
def s_tracks():
    sky_grad('#f3c6a2','#6f93c8',.85,.0,.45); light('SUN',(0,0,20),2.7,'#ffcf9c',.03,(5,8,7.0)); light('SUN',(0,0,20),.45,'#8fb0ff',.4,(-4,5,-4)); fast(); snowground(200,220,(0,60,0),.10); firs([(s*(5.0+2.0*(i%3)+.3*i),9+3.2*i,1.1) for i in range(10) for s in(-1,1)]); P=[GRN(1),GRN(0)]; ms=[musket() for _ in P]; rate=1.45; sp=.95; X=(-.50,0,.50); S=[]
    for a in range(-14,12):   # отпечатки: шаг каждые 1/(2*rate) с
        ts=a/(2*rate)+.10; y=-1.05+sp*ts+.06; f=a%2; 
        for j,x in enumerate(X): S.append((sole(None,(x+(.10 if f else -.10),y,.012),pi,1.22,left=1 if f else -1),ts,j))
    DS=[dcloud(3,.16,i,'#ffffff',.6,.45) for i in range(4)]; c=Cam(40)
    def u(t,k):
        y=-1.05+sp*t+.28
        for i,p,b in marchers(P,ms,t,rate): p.root.location=((-.50,.50)[i],y,0); p.root.rotation_euler=(0,0,pi); p.live(t,(0,0),.1,k=.1,dz=b)
        for g,ts,j in S:
            on=t>=ts; hide(g,not on); q=ss(t,ts,ts+.07); g.scale=(1.22*(.90+.10*q)*(1 if g.scale.x>0 else -1),1.22*(.9+.1*q),1)
        mid=[(g,ts) for g,ts,j in S if j==1 and ts<=t][-4:]
        for f_,(g,ts) in zip(DS,mid): f_(t-ts+.01,(g.location.x,g.location.y,.03),1)
        q=glide(k); c.look((.50-.46*q,y-3.35+.05*q,1.00+.85*q),(.0,y-.75+.15*q,.34+.02*q),-.06+.07*q)
    return u
@shot
def s_pardon():
    dayw(1,(7,6,-3.0)); fast(); snowground(160,180,(0,50,0),.12); castle(None,(-3,28,0),1,.3); petersburg(38,8,.3,False,6); g,HR,d_=kibitka((0,0,0),0,hood=False,c='#8a2a24'); BL=[IK(sph(.028,(x,-3.18,z),GOLD(.25),g,seg=10),.003) for x,z in((-.10,1.88),(.10,1.88))]; H=tricorne_free('#dfe3ea'); H.parent=g; H.location=(0,.62,.96); H.rotation_euler=(.10,.08,.2); IK(prism([(-.52,0),(-.56,.62),(-.30,.82),(.30,.82),(.56,.62),(.52,0)],.12,mat('#8a2a24',tex='velvet',rough=.9,tint='#b03a34'),g,(0,1.02,.66),(.18,0,0),bevel=.04),.008); IK(sph(.40,(0,.42,.62),mat(tex='curl',rough=1,bump=.5,tint='#a08060'),g,(1.2,1.0,.55)),.008); PF=[dcloud(4,.7,i,'#eef6ff',.6,.7) for i in range(5)]; HTS=[tricorne_free(('#e2b64a','#dfe3ea')[i%2]) for i in range(5)]; c=Cam(38)
    def u(t,k):
        yw=-.55; r_=5.6-4.6*t; g.location=(-.62*r_-.15,.85*r_+1.0,.03*(.5-.5*math.cos(t*15))); y=g.location.y; g.rotation_euler=(.012*math.sin(t*16),.010*math.sin(t*13),-yw*1.15); HR.walk(t*3.0,.40,t); d_.live(t,(0,0),.1,k=.3); d_.L=V((-.12,-.42,1.0+.05*math.sin(t*14))); d_.R=V((.12,-.42,1.0+.05*math.sin(t*14))); d_.face(smile=.8,open=.3); [f(((t+.2*i)%.7)+.01,(g.location.x-.6*(.6+3.2*((t+.2*i)%.7))+.4*(1 if i%2 else -1),y+.8*(.6+3.2*((t+.2*i)%.7)),.2),1) for i,f in enumerate(PF)]
        for i,h in enumerate(HTS): q=max(0,t-.12*i); h.location=((-1.5,1.25,-1.0,1.6,.9)[i],.4+.5*i,.3+3.6*q-2.6*q*q); h.rotation_euler=(q*5+i,q*3,q*4)
        q=glide(k); c.look((1.55-.30*q,-3.5+.4*q,2.30+.25*q),(g.location.x*.8+.15,y*.8-.1,.85),.05-.06*q)
    return u
# ================================================================ ДЕНЬГИ, «УМЕРЪ»
@shot
def s_pay():
    fast(2,1,4); p,C,S=pisdesk(('hold','hold'),win=(-1.05,1.85),port=(.86,1.95),cp=18); kl(1.1); light('AREA',(1.2,-.6,1.7),10,'#ffcf6a',.5,(0,.2,1.0)); T1=A('pay',55.95); ST=[]
    for i in range(9): r=i/9; n=5+(i*5)%9; g=coins((-.17+.075*(i%5)+.02*(i//5),-.20+.085*(i//5),.762),n,None,i,.026); ST.append((g,.12+.055*i))
    PU=[pouch(None,(x,y,.762),s_) for x,y,s_ in((.21,-.02,1.25),(.28,-.17,1.1))]; W=wadp(None,(.0,-.22,.80),(-.9,0,.1),6,.20); c=Cam(37)
    def u(t,k):
        for g,a in ST: q=ss(t,a,a+.13); g.location.z=.762+.55*(1-ei(t,a,a+.13)); hide(g,t<a); 
        r=ss(t,T1,T1+.50); dy=.18*r
        for j,(g,a) in enumerate(ST): g.location.y=(-.20+.085*(j//5))+dy
        W.location=(.0,-.29+dy,.80); [setattr(q,'location',(x,y+dy,.762)) for q,(x,y) in zip(PU,((.21,-.02),(.28,-.17)))]
        o=ss(t,T1-.35,T1-.05); hx=.24-.02*r; p.L=bl(p,V((-.27,.12,.80)).lerp(V((-hx,-.20+dy,.82)),o)); p.R=bl(p,V((.27,.12,.80)).lerp(V((hx+.10,-.17+dy,.84)),o)); p.eh=[V((-1,.2,-.3)),V((1,.2,-.3))]; s_=ss(t,T1+.62,T1+.80)-2*ss(t,T1+1.05,T1+1.22); g_=ss(t,T1+.1,T1+.5); p.live(t,(.85*s_,-.55*(1-ss(t,T1+.5,T1+.65))),.10+.16*g_,yaw=.20*s_,pitch=.10*(1-ss(t,T1+.5,T1+.7)),lean=.10*o,k=.25,brow=.5*(1-g_)+.2,blink=False); p.face(smile=.10+.85*g_,w=1+.15*g_); flick(C[1],C[2],t,18)
        q=glide(k); c.look((-.42+.44*q,-2.15+.42*q,1.62-.10*q),(.03,.20,1.08+.05*q),-.04+.05*q)
    return u
@shot
def s_want():
    sky('#1a2440',.9); fast(); thall(14); throne((0,11.2,0)); [light('AREA',(-6,-2.2+i*3.2,5),240,'#8fb4ff',1.0,(1,-1.0+i*3.2,0)) for i in range(5)]; [light('AREA',(-.6,1.2+2.6*i,4.2),110,'#ffc88a',1.2,(0,.6+2.6*i,0)) for i in range(2)]; p=PV(hands=('fist','point')); y=PIS(False); y.root.location=(.24,-1.35,0); y.root.rotation_euler=(0,0,pi); light('AREA',(-1.5,-2.2,2.2),60,'#ffd6a0',.6,(-.1,.6,1.2)); LK=light('AREA',(1.3,.6,2.4),34,'#ff7a5a',.6,(0,0,1.4)); T1=1.30; c=Cam(35); CN=empty(); IK(cyl(.014,.92,(0,0,.46),mat('#1c120e',rough=.3),CN,seg=10),.004); IK(sph(.030,(0,0,.94),GOLD(.2),CN),.003)
    def u(t,k):
        w=ss(t,.0,1.12); d=3.4*(1-w); b=p.walk(2.0*cl(t/1.12),.25*(1-ss(t,.86,1.12))+.001); p.root.location=(-.10,-.10+d,0); a=ss(t,T1-.12,T1+.06); e=.02*math.exp(-max(0,t-T1)*9)*math.sin(max(0,t-T1)*40)*(t>T1); R0=V((.26,-.10+.14*math.sin(t*9.7),.86)); p.R=R0.lerp(V((.22,-.50,1.36+e)),a); cx=V((-.30,-.24,.92+.05*max(0,math.sin(t*9.7)))); p.L=cx; p.eh=[V((-1,.2,-.6)),V((1,.1,-.6))]; bpy.context.view_layer.update(); CN.location=p.root.matrix_world@V((cx.x,cx.y,cx.z-.90)); p.live(t,(.12,-.02),.06,k=.15,anger=.95,brow=.0,pitch=.02+e*2,lean=.08*a,dz=b or 0); p.face(smile=-.8,w=.9)
        y.live(t,(0,.2),k=.5,pitch=-.08-.05*a,dz=-.05*a+.004*math.sin(t*50)*a); y.L=V((-.25,-.08,.80)); y.R=V((.25,-.08,.80)); q=glide(k); s2=shk(t,T1,.012,7); c.look((-.46-.06*q,-3.05+.45*q,1.50+.08*q+s2),(-.06,0,1.34+s2),.04-.05*q)
    return u
@shot
def s_died():
    sky('#100a0c',.35); fast(2,1,4); box((3,3,.1),(0,.3,-.055),mat(tex='wood_desk',rough=.4,bump=.12,tint='#8a5c40'),0,uv=.9); PG=Page('pr_top',.92,(0,.14,.001),-pi/2); K1=TLine('tl_gen',.60,PG.g,(-.02,0,.02)); K1.u(1); U=TLine('tl_umer',.52,PG.g,(.02,0,-.24)); h=HandQ(sc=1.3); inkwell(None,(.50,.10,0),1.3); light('AREA',(-.8,-.9,1.2),17,'#ffc98a',.35,(0,-.2,0)); light('AREA',(1.1,.5,.8),7,'#6f9cff',.5,(0,-.1,0)); T1=A('died',61.02); c=Cam(42)
    def u(t,k):
        r=cl((t-T1)/.50); U.u(r); tp=U.tip(r,t); tr=V((.006*math.sin(t*41),.005*math.sin(t*37),0))*(1-ss(t,T1-.05,T1)); a=1-ss(t,T1-.34,T1); l_=V((.10*a,.10*a,.10*a+.012*math.sin(t*5)*a))+V((.10,-.04,.14))*ss(t,T1+.62,T1+.95); h.u(tp+l_+tr,(.34,-.30,.90)); q=glide(k); c.look((-.10+.09*q,-.98+.20*q,1.20-.22*q),(.02,-.05-.05*q,.0),-.05+.07*q)
    return u
def chapel(k=1):   # отпевальная: тёмный зал, свечи, снег в окне
    sky('#1a2034',.6*k); floor(8,10,mat(tex='tiles_ch',rough=.35,tint='#8a7a70'),(0,2,0),.5); W=mat(tex='limew',rough=.95,tint='#7a7488'); box((8,.12,4),(0,3.2,2),W,0,uv=.4); [box((.12,10,4),(s*2.6,0,2),W,0,uv=.4) for s in(-1,1)]; nwin((-.95,3.10,2.2),.8,1.7); light('AREA',(-.95,2.7,2.3),40,'#7fa8ff',.8,(0,.2,.8))
    CS=[]
    for x,y in((-1.15,1.3),(1.15,1.3),(-1.15,-.4),(1.15,-.4)): IK(cyl(.022,1.15,(x,y,.57),GOLD(.35),seg=10),.004); IK(cyl(.13,.03,(x,y,.015),GOLD(.35),seg=16),.004); CS.append(candle(None,(x,y,1.31),.24,9*k))
    return CS
@shot
def s_coffin():
    fast(2,1,4); CS=chapel(); [trestle(y) for y in(-.55,.62)]; g=grob(None,(0,0,.52),.40); L_=lid(None,(1.05,1.55,.98)); L_.rotation_euler=(0,-1.30,.35); P=[OFP(0,hat=False),OFP(3,hat=False)]; [setattr(p.root,'location',l) for p,l in zip(P,((-.62,1.62,0),(.55,1.90,0)))]; light('AREA',(-.8,-1.2,2.8),60,'#ffd6a0',.7,(0,.1,.6)); c=Cam(36)
    def u(t,k):
        for i,p in enumerate(P): p.live(t,(0,-.6),.30,k=.2,pitch=.18); p.face(smile=-.5); p.stand(lx=-.08,rx=.08); p.L=V((-.10,-.26,.86)); p.R=V((.10,-.26,.88)); p.eh=[V((-1,.1,-.4)),V((1,.1,-.4))]
        [flick(f,l,t+i,9) for i,(q_,f,l) in enumerate(CS)]; q=glide(k); c.look((.30-.24*q,-1.95+.75*q,1.55+.95*q),(.0,.22+.05*q,.72),-.06+.07*q)
    return u
@shot
def s_carry():
    sky_grad('#c8d4e4','#7d97c0',.95,.0,.40); light('SUN',(0,0,20),1.9,'#ffe4c8',.06,(7,6,-3)); light('SUN',(0,0,20),.45,'#8fb0ff',.4,(-4,5,4)); fast(); snowground(200,200,(0,60,0),.12); castle(None,(6,26,0),1,.3); petersburg(36,8,.3,False,-6); P=[GRN(i) for i in range(6)]; g=empty(); grob(g,(0,0,0),.36,0,False); LD=lid(g,(0,0,.36)); T1=A('carry',65.00); TK=A('carry',65.92); BR=[Breath(P[i],.7,.4) for i in(0,1)]; SW=[IK(sph(.014,(0,0,-1),mat('#bfe0ff',rough=.05,spec=1,emit=.2,ecol='#bfe0ff'),None,(.8,.8,1.3)),.001) for _ in range(6)]; light('AREA',(-1.6,-4.2,2.6),50,'#ffe6c4',1,(0,-1,1.2)); PF=dcloud(5,.6,3,'#eef6ff',.4,.8); c=Cam(37)
    def u(t,k):
        st=ss(t,TK-.05,TK+.02); y=.55*t if t<TK else .55*TK; Y=1.0-y; sg=ss(t,T1-.05,T1+.25); dz=-.10-.13*sg-.02*abs(math.sin(t*6)); roll=.05*math.sin(t*3.1)*(1-st)+.05*sg*math.sin(t*2)
        g.location=(0,Y,1.31+dz); g.rotation_euler=(.02*math.sin(t*3),roll,0); kn=[TK+.02,TK+.20,TK+.38]; LD.location=(0,0,.36+sum(.055*math.sin(cl((t-a)/.12)*pi) for a in kn)); LD.rotation_euler=(sum(.03*math.sin(cl((t-a)/.12)*pi) for a in kn),0,0)
        for i,p in enumerate(P):
            s_=(-1,1)[i%2]; row_=i//2; p.root.location=(s_*.60,Y-.72+.72*row_,0); j=.012*math.sin(t*31+i*2)*(1-st); b=p.walk(min(t,TK)*.95+.13*i+.5*(i%2),.13)*(t<TK); p.live(t,((-s_*.75)*st,.35*st+.1),.02 if st>.5 else .30,k=.2,anger=.0,brow=.9*st,dz=dz*.95+(b or 0)*.5+j,pitch=.06*(1-st),roll=s_*.12*(1-st),blink=st<.1); p.face(smile=-.75*(1-st)-.3*st,open=.30*(1-st)*(1+.4*math.sin(t*9+i))+.0*st,w=1.15 if st<.5 else .75); hh=V((-s_*.27,-.06,1.27-dz*.9)); a_=V((-s_*.10,-.14,1.32)); 
            if s_<0: p.R=hh; p.L=V((.20,-.25,1.17-dz*.9))
            else: p.L=hh; p.R=V((-.20,-.25,1.17-dz*.9))
            p.eh=[V((-1,-.2,-.6)),V((1,-.2,-.6))]
        for i,o in enumerate(SW): q=((t*1.5+i*.37)%1); s_=(-1,1)[i%2]; o.location=(s_*(.60+.16),Y-.72-.10,1.52+dz-.55*q*q) if t<TK else (0,0,-1)
        [b.u(t) for b in BR]; q=glide(k); s2=sum(shk(t,a,.010,14) for a in kn); c.look((-.75+.70*q,-4.55+.15*q,1.05+.42*q+s2),(0,Y-.5,1.20+s2),-.04+.05*q)
    return u

# ================================================================ НОЧЬ: ПЕРО ПИШЕТ САМО
def nightdesk(st,hookx=-.62,coat=True,port=(.86,1.98),cp=16,**k):   # тот же стол; сзади на крюке уже генеральский мундир
    office(None,port,1.95,hook=hookx,**k); p=PIS(hands=st); p.root.location=(0,.50,0); p.sit(.46); chair((0,.66,0),pi,'wood_dark'); wdesk((0,0,0)); C=candle(None,(-.42,-.06,.925),.17,cp); kz=kiz_hook(hookx,z=.12,gen=True) if coat else None; return p,C,kz
def pileg(dy=0): return [coins((-.10+.062*(i%5)+.02*(i//5),-.12+.075*(i//5)+dy,.762),3+(i*5)%9,None,i,.024) for i in range(10)]+[pouch(None,(.36,.0+dy,.762),1.25),pouch(None,(.45,-.15+dy,.762),1.05)]
@shot
def s_count():
    fast(2,1,4); p,C,kz=nightdesk(('hold','relax'),cp=17); kl(.75); light('AREA',(-1.5,.6,2.3),14,'#6f9cff',.5,(-.6,1.8,1.3)); pileg(); cn=[coin(None,(0,0,-1),r=.026) for _ in range(4)]; c=Cam(37); AB=Vector((-.30,-.10,.79)) if 0 else V((-.24,-.10,.79))
    def u(t,k):
        q=(t*2.1)%1; n=int(t*2.1); hx=mix(.12,-.20,ss(q,.12,.62)) if q<.62 else mix(-.20,.12,ss(q,.66,1)); h=V((hx,-.06,.84+.10*math.sin(cl(q/.62)*pi)+.02)); p.L=bl(p,(-.27,.08,.785)); p.R=bl(p,h+V((.03,.05,.05))) ; p.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]
        for i,o in enumerate(cn): o.location=tuple(h+V((0,-.02,-.02))) if i==n and q<.62 else ((-.235,-.10,.765+.0054*i) if i<n or (i==n and q>=.62) else (0,0,-1)); o.rotation_euler=(1.2,0,0) if i==n and q<.62 else (0,0,0)
        p.live(t,(cl(hx*2.2,-.6,.6),-.55),.18,k=.15,pitch=.12,yaw=hx*.5,brow=.15,blink=q>.7); p.face(smile=.65,w=1.05,open=.10*max(0,math.sin(t*9))); kz.stand(lx=-.07,rx=.07); kz.L=V((-.235,-.02,.79)); kz.R=V((.235,-.02,.79)); kz.live(t,(0,0),k=0,blink=False,dz=0); flick(C[1],C[2],t,17); q=glide(k); c.look((.55-.40*q,-2.15+.30*q,1.52-.02*q),(-.10+.03*q,.30,1.20),.04-.05*q)
    return u
@shot
def s_hear():   # крюк пуст
    fast(2,1,4); p,C,kz=nightdesk(('hold','relax'),coat=False,cp=14); kl(.6); light('AREA',(-1.5,.6,2.3),16,'#6f9cff',.5,(-.6,1.8,1.3)); pileg(.0); c=Cam(44); T1=.18
    def u(t,k):
        a=ss(t,T1,T1+.10); b=ss(t,.62,.80); p.L=bl(p,(-.20,.05,.785)); p.R=bl(p,(.17,.02,.86-.03*a)); p.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; p.live(t,(.0+.95*b,-.45*(1-a)+.02),.16*(1-a)+.0,k=.08,pitch=.10*(1-a)-.02,yaw=.16*b,brow=.75*a,blink=False,dz=p.sitz+.006*a); p.face(smile=.55*(1-a)-.35*a,w=1-.2*a,open=.12*b); flick(C[1],C[2],t+1,14*(1-.35*a*abs(math.sin(t*17)))); q=glide(k); c.look((.10-.10*q,-1.62+.44*q,1.36),(-.04+.03*q,.35,1.31),-.02+.03*q)
    return u
def quillself(Q,tl,r,t,lift=0,lean=(.16,-.25,.95)): tp=tl.tip(r,t,lift); q=V(lean)+V((.06*math.sin(t*19),.05*math.sin(t*23),0)); Q.location=tp; Q.rotation_mode='QUATERNION'; Q.rotation_quaternion=V((0,0,1)).rotation_difference(q.normalized()); return tp
@shot
def s_quillw():   # соседний стол: перо скрипит само, стул отодвинут
    fast(2,1,4); office((-.9,1.9),None,None,k=.9); wdesk((0,.55,0),1.35,.70); ch=chair((.10,1.30,0),pi-.35,'wood_dark'); PG=Page('pr_top',.40,(-.02,.50,.767),-1.50); K1=TLine('tl_gen',.27,PG.g,(-.01,0,.01)); Q=quill(None,.36); C=candle(None,(-.44,.60,.925),.17,13); inkwell(None,(.34,.66,.76)); pstack((.50,.40,.76),12,.20,3); light('AREA',(.9,1.5,2.2),18,'#6f9cff',.5,(0,.6,.8)); light('AREA',(-.6,-1.6,1.2),7,'#7f9cff',.8,(0,.3,.5)); c=Cam(37); FL=[sheetp('pr_blank',.20,(.9+.1*i,.2+.4*i,.01+.002*i),i*1.3) for i in range(3)]
    def u(t,k):
        r=cl(t/1.5)*.92; K1.u(r); quillself(Q,K1,r,t); flick(C[1],C[2],t,13*(1-.25*abs(math.sin(t*9)))); q=glide(k); c.look((.46-.16*q,-1.75+.95*q,1.60-.02*q),(.02,.52,.88),.03-.03*q)
    return u
@shot
def s_line():   # поднёс лист к свече: лист просвечивает, лицо над ним
    fast(2,1,4); office((-1.15,1.85),(.95,1.98),None,k=.9); p=PIS(hands=('hold','hold')); C=candle(None,(-.36,-.62,1.02),.17,13); IK(box((.42,.36,.10),(-.36,-.62,.80),mat(tex='wood_dark',rough=.7),.01),.006); IK(box((.36,.30,.76),(-.36,-.62,.38),mat(tex='wood_dark',rough=.7),.01),.006); sh_=empty(); plane(.33,.466,(0,0,0),mat(tex='pr_blank',rough=.95,emit=.25,ecol='#000',etex='pr_blank'),(0,0,0),sh_); plane(.33,.466,(0,.004,0),mat(tex='pr_text',rough=.95),(0,0,pi),sh_); light('AREA',(-1.0,-1.6,1.5),22,'#ffc07a',.5,(0,0,1.5)); light('AREA',(1.2,.6,2.2),16,'#6f9cff',.5,(0,0,1.4)); c=Cam(42); T1=A('line',72.80)
    def u(t,k):
        r=ss(t,.10,.50); b=ss(t,T1-.10,T1+.12); e=ss(t,T1+.85,T1+1.05); pos=V((.05,-.37,mix(.92,1.10,r)-.05*b)); sh_.location=pos; sh_.rotation_euler=(-.30-.10*b,.02*math.sin(t*9),0); j=.004*math.sin(t*47)*b; p.L=pos+V((-.175,.03,.0+j)); p.eh=[V((-1,.1,-.7)),V((1,.1,-.7))]
        g=b; h1=V((.25,-.34,1.24)); p.R=mix(pos+V((.175,.03,.0)),h1,g*(1-0*e)); x=mix(-.35+.7*cl((t-.55)/1.1),.62,b); p.live(t,(x*(1-e),-.62*(1-e)+.05*e),.06*(1-b),k=.08,pitch=.12*(1-e)-.02,yaw=.14*b*(1-e),brow=.25+.65*b,blink=.4<t<1.0,dz=.003*math.sin(t*50)*b); p.stand(-.06,0,.06); p.face(smile=-.15-.5*b,open=.30*b,w=1-.25*b); flick(C[1],C[2],t,13); q=glide(k); c.look((-.32+.30*q,-1.95+.55*q,1.50-.02*q),(.04,0,1.36+.05*q),-.03+.04*q)
    return u
def macro(tl='#8a5c40'): sky('#100a0c',.35); fast(2,1,4); box((3,3,.1),(0,.3,-.055),mat(tex='wood_desk',rough=.4,bump=.12,tint=tl),0,uv=.9); L1=light('AREA',(-.8,-.9,1.2),17,'#ffc98a',.35,(0,-.2,0)); L2=light('AREA',(1.1,.5,.8),4,'#6f9cff',.5,(0,-.1,0)); return L1,L2
@shot
def s_alive():
    L1,L2=macro(); PG=Page('pr_top',.92,(0,.14,.001),-pi/2); K1=TLine('tl_alive',.66,PG.g,(0,0,-.02)); Q=quill(None,.46); inkwell(None,(.50,.10,0),1.3); c=Cam(42); t0=A('alive',74.34); t1=A('alive',75.75)
    def u(t,k):
        r=cl((t-t0)/(t1-t0)); K1.u(r); quillself(Q,K1,r,t,.10*(1-ss(t,0,t0+.02))+.06*ss(t,t1+.05,t1+.25)); L1.data.energy=17*(1-.25*abs(math.sin(t*11))*(math.sin(t*3)>.2)); q=glide(k); c.look((-.09+.14*q,-1.0+.12*q,1.18-.14*q),(-.03+.05*q,-.02,.0),-.04+.06*q)
    return u
@shot
def s_dead1():
    L1,L2=macro('#6a4636'); PG=Page('pr_top',.92,(0,.30,.001),-pi/2); K0=TLine('tl_alive',.66,PG.g,(0,0,-.02)); K0.u(1); K1=TLine('tl_dead1',.40,PG.g,(-.20,0,-.22)); K2=TLine('tl_dead2',.42,PG.g,(.17,0,-.34)); Q=quill(None,.46); c=Cam(42); T1,T2=A('dead1',76.33),A('dead1',77.10); DR=[IK(sph(.005+.002*(i%3),(0,0,-1),mat('#14162c',rough=.1,spec=.8)),.001) for i in range(6)]
    def u(t,k):
        r1=cl((t-T1)/.30); r2=cl((t-T2)/.36); K1.u(r1); K2.u(r2); w=ss(t,T1+.34,T2-.14)
        if t<T2-.02: a=K1.tip(r1,t); b=K2.tip(0,t); q_=V((.02*math.sin(t*9),0,.09))*(ss(t,T1+.32,T1+.45)) ; tp=a.lerp(b,w)+q_*(1-ss(t,T2-.10,T2)); tp.z+=.10*(1-ss(t,0,T1))
        else: tp=K2.tip(r2,t); tp.z+=.05*ss(t,T2+.42,T2+.6)
        q=V((.16+.06*math.sin(t*19),-.25,.95)); Q.location=tp; Q.rotation_mode='QUATERNION'; Q.rotation_quaternion=V((0,0,1)).rotation_difference(q.normalized())
        e=K2.tip(1); 
        for i,o in enumerate(DR): d=t-T2-.38; a=i*1.05; z=.01+1.1*d-5*d*d; o.location=(e.x+(.022+.42*d)*math.cos(a),e.y+(.022+.42*d)*math.sin(a),z) if d>0 and z>0 else (0,0,-1)
        L1.data.energy=17*(1-.35*ss(t,T2-.1,T2+.1)); g=glide(k); s2=shk(t,T2+.36,.008,8); z=ss(t,T1+.3,T2+.1); c.look((-.10+.20*z,-.78+.16*g,.98-.30*z-.06*g+s2),(-.12+.24*z,.07-.09*z,.0),-.05+.09*g)
    return u
@shot
def s_sig():
    L1,L2=macro(); PG=Page('pr_top',.92,(0,.42,.001),-pi/2); K0=TLine('tl_alive',.60,PG.g,(0,0,.035)); K0.u(1); K1=TLine('tl_dead1',.24,PG.g,(-.17,0,-.09)); K1.u(1); K2=TLine('tl_dead2',.25,PG.g,(.08,0,-.09)); K2.u(1); S_=TLine('tl_sign',.42,PG.g,(.10,0,-.32)); S_.u(1); W=mat('#a61a1e',rough=.25,spec=.8); b=empty((-.21,.42-.34,.004)); r=random.Random(4); pts=[((.105+.018*math.sin(i*1.9)+r.uniform(-.006,.006))*math.cos(i*pi/14),(.105+.018*math.sin(i*1.9)+r.uniform(-.006,.006))*math.sin(i*pi/14)) for i in range(28)]; IK(prism(pts,.020,W,b,(0,0,.010),(pi/2,0,0),bevel=.008),.004); IK(torus(.068,.007,(0,0,.021),W,b,n=30),.0015); plane(.088,.088,(0,0,.0235),mat(tex='sealp',rough=.3,emit=.25,ecol='#ff2a10'),(-pi/2,0,0),b); SM=[plane(1,1,(0,0,-1),emat('#ffd8c0',.35,.3,tex='puff',alphatex=True).copy()) for _ in range(4)]; g=glove_lift(); c=Cam(42)
    def u(t,k):
        q=glide(k); cm=V((.06-.08*q,-.66+.04*q,1.14-.28*q)); g.location=V((-.21,.08,.03))+V((.55,-.75,1.1))*ei(t+.08,.0,.42); hide(g,t>.40)
        c.look(cm,(-.01-.01*q,.30-.20*q,.0),.04-.07*q)
        for i,o in enumerate(SM): f=((t*.6+i*.25)%1); p_=V((-.21+.03*math.sin(t*3+i*2),.08,.03+.24*f)); o.location=p_; o.rotation_euler=(p_-cm).to_track_quat('Y','Z').to_euler(); z=.06+.13*f; o.scale=(z,z,z); o.data.materials[0].node_tree.nodes['AL'].inputs[1].default_value=.30*math.sin(f*pi)
    return u
def glove_lift():   # рука с печатью
    g=empty(); st=empty((0,0,0),g); G=GOLD(.3); IK(loft(srings([(0,.075,.075),(.02,.078,.078),(.035,.055,.055),(.06,.026,.026),(.14,.022,.022),(.20,.034,.034),(.225,.02,.02)],3),G,st,seg=26),.004); h=armprop('fist','c_pvs','skin_p1',1,S=mat(GLV,rough=.8)); IK(loft([(.085,.052,.052),(.075,.078,.074),(.005,.054,.052),(.0,.04,.04)],mat(GLV,rough=.8),h,seg=18),.004); h.scale=(1.5,)*3; h.parent=g; orient(h,(-.62,.30,-.45),.35); bpy.context.view_layer.update(); h.location=V((0,0,.15))-(h.rotation_quaternion@(V((-.020,-.020,-.095))*1.5)); return g

# ================================================================ НИКТО НЕ СПОРИТ
@shot
def s_yell():
    fast(2,1,4); CD=corridor_(); P=[OFP(1),OFP(0),OFP(2)]; three(P,(-.52,.02,.55),(.25,.45,.25)); p=PIS(hands=('open','open')); p.root.location=(0,-1.05,0); light('AREA',(-1.3,-3.0,2.4),50,'#ffe0b8',.8,(0,-.8,1.3)); light('AREA',(1.8,-1.6,2.0),18,'#8fb0ff',.7,(0,-.5,1.3)); T1,T2=A('yell',80.95),A('yell',81.55); c=Cam(35)
    def u(t,k):
        o=ss(t,T1-.14,T1+.04); m=talk(t,.10,.70,5)+0; j=.010*math.sin(t*53)*o*(1-ss(t,T2,T2+.3)); y=ss(t,T2+.05,T2+.35); p.L=mix(V((-.20,-.34,1.10)),V((-.52,-.22,1.46+j)),o); p.R=mix(V((.20,-.34,1.10)),V((.52,-.22,1.46-j)),o); p.eh=[V((-.8,.3,-.8)),V((.8,.3,-.8))]; op=max(m*.6*(t<T1-.1),(1.35+.45*math.sin((t-T1)*14)**2)*o*(1-ss(t,T2-.04,T2+.06)),.18*y)
        p.live(t,(.5*math.sin(t*2)*(1-o)-.75*y,.05),.0,k=.1,brow=.95,anger=-.35*o,pitch=-.10*o*(1-y),yaw=-.40*y,lean=.10*o,blink=False,dz=.03*o*(1-y)); p.face(smile=-.45,open=op,w=1+.45*o,z=-.012*o); p.stand(-.09,0,.09)
        for i,q_ in enumerate(P): q_.live(t,(0,.03),.24,k=.05,blink=(t>1.0)); q_.face(smile=-.25); q_.stand(-.07,0,.07); q_.L=V((-.26,-.06,.80)); q_.R=V((.26,-.06,.80))
        [flick(f,l,t+i,7) for i,(g,f,l) in enumerate(CD)]; q=glide(k); s2=.008*math.sin(t*47)*o*(1-ss(t,T2,T2+.2)); c.look((.34-.30*q,-4.15+.55*q,1.30+.05*q+s2),(.0,-1.05,1.34+s2),.05-.06*q)
    return u
@shot
def s_readp():
    fast(2,1,4); CD=corridor_(); p=OFP(0,hands=('hold','hold')); p.root.location=(.10,-.10,0); y=PIS(hands=('fist','fist')); y.root.location=(-.62,.10,0); y.root.rotation_euler=(0,0,1.05); sh_=sheetp('pr_blank',.32,(0,0,0),0,None,False,ar=1.36); sb=plane(.32,.435,(0,.004,0),mat(tex='pr_sign',rough=.95),(0,0,pi),sh_); light('AREA',(-1.3,-2.8,2.4),46,'#ffe0b8',.8,(0,0,1.3)); light('AREA',(1.8,-1.2,2.0),16,'#8fb0ff',.7,(0,0,1.3)); c=Cam(40)
    def u(t,k):
        e=(t*1.15)%1; x=mix(-.55,.55,ss(e,0,.82)) if e<.82 else mix(.55,-.55,(e-.82)/.18); ln=int(t*1.15); pos=V((.06,-.52,1.16)); sh_.location=pos; sh_.rotation_euler=(-.42,.01*math.sin(t*5),0); p.L=V((-.24,-.38,1.16)); p.R=V((.24,-.38,1.16)); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]; b=ss(t,1.35,1.55); p.live(t,(x,-.70),.22-.10*b,k=.03,yaw=x*.10,pitch=.12,brow=.10+.75*b,blink=False); p.face(smile=-.45,open=.06*abs(math.sin(t*11))); p.stand(-.08,0,.08)
        y.live(t,(.55,.05),.0,k=.3,brow=.9,pitch=-.02,dz=.006*math.sin(t*43),lean=.08); y.L=V((-.08,-.30,1.20)); y.R=V((.08,-.30,1.20)); y.face(smile=-.4,open=.15,w=.8); [flick(f,l,t+i,7) for i,(g,f,l) in enumerate(CD)]; q=glide(k); c.look((.42-.34*q,-2.35+.40*q,1.42),(-.05+.05*q,0,1.33),-.03+.03*q)
    return u
@shot
def s_look():
    fast(2,1,4); CD=corridor_(); p=OFP(0,hands=('hold','hold')); sh_=sheetp('pr_blank',.32,(0,0,0),0,None,False,ar=1.36); plane(.32,.435,(0,.004,0),mat(tex='pr_sign',rough=.95),(0,0,pi),sh_); light('AREA',(-1.0,-2.2,2.2),30,'#ffd6a0',.6,(0,0,1.45)); light('AREA',(1.4,-.6,2.0),16,'#8fb0ff',.6,(0,0,1.4)); c=Cam(50); T1=A('look',84.02)
    def u(t,k):
        a=ss(t,T1,T1+.16); d=ss(t,T1+.55,T1+1.25); pos=V((0,-.34,1.265-.10*d)); sh_.location=pos; sh_.rotation_euler=(-.10,0,.006*math.sin(t*3)); p.L=pos+V((-.175,.02,-.02)); p.R=pos+V((.175,.02,-.02)); p.eh=[V((-1,.1,-.6)),V((1,.1,-.6))]; b=max(0,1-abs(t-T1-.80)/.09); p.live(t,(.10*(1-a),-.65*(1-a)+.02*a),max(.26-.10*a,b),k=.0,pitch=.08*(1-a)-.0,brow=.55*a*(1-.6*d),blink=False); p.face(smile=-.35); [flick(f,l,t+i,7) for i,(g,f,l) in enumerate(CD)]; q=glide(k); c.look((.03-.03*q,-1.75+.50*q,1.47),(0,0,1.47+.02*q),-.02+.02*q)
    return u
@shot
def s_noarg():   # снимают шляпы — как по покойнику
    fast(2,1,4); CD=corridor_(); P=[OFP(1,hat=False,hands=('hold','relax')),OFP(0,hat=False,hands=('hold','relax')),OFP(2,hat=False,hands=('hold','relax'))]; three(P); HH=[tricorne_free(('#e2b64a','#e2b64a','#dfe3ea')[i]) for i in range(3)]; light('AREA',(-1.3,-2.8,2.6),50,'#ffe0b8',.9,(0,0,1.3)); light('AREA',(1.8,-1.0,2.0),16,'#8fb0ff',.7,(0,0,1.3)); c=Cam(37); T1=.10
    def u(t,k):
        r=ss(t,.02,.34); d=ss(t,.34,.76); b=ss(t,.68,1.08)
        for i,(p,H) in enumerate(zip(P,HH)):
            up=V((-.14,-.16,1.72)); ch=V((-.02,-.30,1.10)); p.L=V((-.26,-.06,.80)).lerp(up,r).lerp(ch,d); p.R=V((.25,-.07,.79)); p.eh=[V((-1,.1,-.5)),V((1,.2,-.6))]; p.stand(-.07,0,.07); p.live(t,(0,-.0-.55*b),.20+.50*b,k=.05,pitch=.26*b,brow=.25*(1-b),blink=False); p.face(smile=-.45); p.solve(); bpy.context.view_layer.update(); M0=p.head.matrix_world@Matrix.Translation((0,0,.325)); a=M0.translation; L_=p.root.matrix_world@p.body.matrix_local; q1=p.root.location+Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@(p.L+V((.02,-.05,.02))); w=ss(t,.34,.76); H.location=a.lerp(q1,w)+V((0,-.10*math.sin(w*pi),.16*math.sin(w*pi))); H.rotation_euler=(mix(M0.to_euler().x,1.35,w),0,p.root.rotation_euler.z)
        [flick(f,l,t+i,7) for i,(g,f,l) in enumerate(CD)]; q=glide(k); c.look((.24-.30*q,-3.40+.30*q,1.38+.04*q),(.0,0,1.18),.03-.04*q)
    return u
@shot
def s_ready():   # глазами из гроба
    sky('#1a2034',.7); fast(2,1,4); W=mat(tex='limew',rough=.95,tint='#7a7488'); box((9,.12,6),(0,-4.2,2.5),W,0,uv=.4); [box((.12,9,6),(s*3.0,0,2.5),W,0,uv=.4) for s in(-1,1)]; box((9,9,.12),(0,0,4.6),mat(tex='wood_dark',rough=1),0,uv=.5); [IK(box((9,.22,.24),(0,y,4.42),mat(tex='wood_dark',rough=.9),.02),.010) for y in(-3,-1.7,-.4)]; nwin((1.1,-4.10,3.0),.9,1.7,yaw=pi); g=grob(None,(0,0,.52),.40,pillow=False); L_=lid(None,(0,-2.4,.93)); P=[OFP(1),OFP(0),OFP(2)]; Z=((-.66,-.86,pi/2+.45),(.0,-1.50,pi),(.66,-.86,-pi/2-.45)); [(setattr(p.root,'location',(x,y,0)),setattr(p.root,'rotation_euler',(0,0,r))) for p,(x,y,r) in zip(P,Z)]; light('AREA',(-.5,-.2,2.9),40,'#ffd6a0',.6,(0,-1.3,1.5)); light('AREA',(0,-1.0,3.0),40,'#8fb0ff',1.2,(0,-1.4,4.6)); light('AREA',(0,.2,1.5),16,'#ffd6a0',.4,(0,-1.4,1.7)); LB=light('AREA',(.9,-3.0,3.0),34,'#7fa8ff',.8,(0,-.6,1.2)); IN=light('POINT',(0,-.2,.80),1.6,'#ffb070',.10); EDG=[tube([(s*x,y,.918) for x,y in((.215,.94),(.330,.52),(.205,-.94))],.0045,emat('#ffb060',5).copy()) for s in(-1,1)]+[tube([(-.205,-.945,.918),(.205,-.945,.918)],.0045,emat('#ffb060',5).copy())]; T1,T2=A('ready',87.30),A('ready',88.02); KN=[A('ready',x) for x in(88.32,88.62,88.92)]; c=Cam(21)
    def u(t,k):
        for i,p in enumerate(P): p.live(t,((.25,0,-.25)[i],-.55),.22,k=.10,pitch=.20,lean=.10,blink=(i==1),brow=.2); p.face(smile=-.45); p.L=V((-.08,-.26,.90)); p.R=V((.08,-.26,.92)); p.eh=[V((-1,.1,-.4)),V((1,.1,-.4))]; p.stand(-.07,0,.07)
        a=ss(t,T1,T2-.12)*.80+.20*ei(t,T2-.16,T2); L_.location=(0,-2.45+2.45*a,.93+.03*(1-ss(t,T2-.05,T2))); cd=ss(t,T2-.06,T2); kk=sum(math.exp(-(t-x)*16)*(t>=x) for x in KN); IN.data.energy=1.6*(1-.95*cd)+.35*kk*cd; [hide(e,cd<.99) for e in EDG]; [setattr(e.data.materials[0].node_tree.nodes['EM'].inputs[1],'default_value',2.6+9*kk) for e in EDG]
        for l in(LB,): l.data.energy=34*(1-.0*cd)
        s2=.010*math.exp(-max(0,t-T2)*8)*math.sin((t-T2)*60)*(t>T2)+sum(.007*math.exp(-(t-x)*18)*math.sin((t-x)*80) for x in KN if t>x); q=glide(cl(t/(T2-0))); c.look((.03*math.sin(t*1.3),.80-.02*q,.80+.02*q+s2),(0,-.80,1.52-.03*q+s2),.02*math.sin(t*1.1))
    return u
# ================================================================ ВЕСНА 1801
def cloak(p,c): p.I(loft(srings([(.34,.36,.30,2.3,0,.03),(.60,.33,.27,2.3,0,.03),(.95,.27,.22,2.3,0,.02),(1.16,.21,.17,2.3,0,.01),(1.24,.15,.13,2.2,0,.02),(1.30,.165,.150,2.2,0,.03),(1.42,.200,.180,2.2,0,.04),(1.43,.18,.16,2.2,0,.04)],3),mat(c,rough=1,bump=.2,tex='velvet',tint=c),p.body,seg=36,cap=False),1.1)
@shot
def s_spring():
    night0(1.0,(6.5,70,27),3.0); fast(); snowground(200,200,(0,60,0),.10); castle(None,(-1.0,22,0),1.05,1.5,'zamokd'); wn=plane(1.0,1.6,(-4.6,21.35,6.6),emat('#ffb050',3.2)); P=[OFP(1,line=.008,tail=False),OFP(2,line=.008,tail=False),OFP(0,line=.008,tail=False)]; G=[]
    for i,p in enumerate(P): p.root.rotation_euler=(0,0,pi); cloak(p,('#3a4258','#4a343a','#34504a')[i]); G.append(group(p.root))
    IN=[(ginst(G[i%3],((-1.05,.15,1.2,-.5,.75,-1.5,1.7)[i],(-.6,.0,-.35,1.3,1.6,2.6,2.8)[i],0)),i) for i in range(7)]; LF=[flant(None,1.15) for _ in range(2)]; LP=[light('POINT',(0,0,0),40,'#ffb060',.05) for _ in LF]; light('AREA',(-2.5,-4.5,3.0),70,'#7fa0ff',1.5,(0,0,1)); CR=[]
    for i in range(7): g=empty(); M=mat('#07080c',rough=1); prism([(-.18,0),(0,.07),(.20,0),(0,-.06)],.05,M,g); W_=[prism([(0,-.08),(.55,.0),(.10,.12)],.02,M,empty((0,0,0),g)) for _ in range(2)]; CR.append((g,W_))
    [IK(tube([(x,9,0),(x+.1,9,2.2),(x+.5*s,9.1,3.6),(x+1.1*s,9,4.6)],.13,mat('#1a1620'),None,smooth=True,taper=lambda u:1.2-.95*u),.0) for x,s in((-4.4,1),(4.6,-1))]; c=Cam(37)
    def u(t,k):
        for i,p in enumerate(P): b=p.walk(t*1.5+.23*i,.22); p.live(t,(0,0),.2,k=.2,dz=b,lean=.08)
        for o,i in IN: o.location.y=(-.6,.0,-.35,1.3,1.6,2.6,2.8)[i]+.9*t
        for f,l,i in zip(LF,LP,(0,2)): q=V(((.60,0,-.40)[i],(.05,0,-.30)[i]+.9*t,1.02+.02*math.sin(t*9+i))); f.location=q; f.rotation_euler=(.2*math.sin(t*5+i),.1,0); l.location=q+V((.0,-.05,-.27))
        for i,(g,W_) in enumerate(CR): g.location=(-4+1.5*i+2.6*t,9+.8*(i%3),4.0+.5*(i%3)+2.0*t+.3*math.sin(i*2)); g.rotation_euler=(0,-.3,.2*i); a=.7*math.sin(t*15+i*1.3); W_[0].rotation_euler=(0,-a,0); W_[1].rotation_euler=(0,pi+a,0)
        q=glide(k); c.look((.9-.6*q,-5.0+.8*q,.75+.45*q),(-.3+.2*q,6,3.0-.4*q),-.05+.05*q)
    return u
@shot
def s_bedr():   # спальня: полоса света от двери, тени, ширма, босые ноги
    sky('#1c2848',.9); fast(2,1,4); floor(8,9,mat(tex='parquet',rough=.28,spec=.6,tint='#8a7a70'),(0,0,0),.5); D_=mat(tex='damb',rough=.95); box((8,.12,3.8),(0,2.6,1.9),D_,0,uv=.30); box((.12,9,3.8),(2.6,0,1.9),D_,0,uv=.30); b_=bed((1.35,1.35,0),0,1.25); IK(box((1.3,.9,.12),(1.30,.95,.60),mat('#b8c4dc',rough=1),.05,(.0,.05,.2)),.008); IK(box((.6,.36,.14),(1.35,1.95,.62),mat('#e6eaf4',rough=1),.06),.006); SC=mat(tex='damr',rough=.9,tint='#c89a7a')
    for i,(x,y,r) in enumerate(((-1.05,1.42,.30),(-.42,1.42,-.30),(.21,1.42,.30))): g=empty((x,y,.0),None,(0,0,r)); IK(box((.66,.04,1.55),(0,0,1.0),SC,.01,parent=g,uv=.7),.008); IK(box((.72,.06,.06),(0,0,.24),GOLD(.35),.01,parent=g),.006); IK(box((.72,.06,.06),(0,0,1.80),GOLD(.35),.01,parent=g),.006); [IK(box((.05,.05,.24),(s*.32,0,.12),GOLD(.35),.0,parent=g),.005) for s in(-1,1)]
    SK_=mat('#dfae88',tex='skin_p1',rough=.7); FT=[]
    for s in(-1,1): f=empty((-.42+s*.10,1.62,0),None,(0,0,-s*.12)); IK(loft([(0,.050,.105,2.4,0,-.05),(.03,.052,.105,2.4,0,-.05),(.065,.040,.07,2.2,0,-.02),(.10,.036,.038,2,0,.02),(.34,.040,.042,2,0,.03)],SK_,f,seg=18),.005); [IK(sph(.016-.0016*j,(-.034*s+.017*s*j,-.150+.006*j,.018),SK_,f,seg=10),.003) for j in range(5)]; IK(loft([(.30,.10,.10),(.70,.13,.12)],mat('#e8ecf6',rough=1),f,seg=18,cap=False),.006); FT.append(f)
    KEY=light('SPOT',(-.42,-7.0,2.15),0,'#ffc070',.06,(-.42,1.4,.75),24,.10); AR=[]; Pm=mat('#050507',rough=1)
    for i,(x,y) in enumerate(((-.92,-1.6),(-1.75,-1.9),(.10,-1.7))): p=OFP(i); p.root.location=(x,y-1.4,0); p.root.rotation_euler=(0,0,pi-.3); p.live(0,(0,0)); p.solve(); AR.append(p)
    light('AREA',(2.2,-1.0,2.8),40,'#6f9cff',1.0,(0,1.4,.6)); CN,fl,LC=candle(None,(.62,1.02,.18),.17,10); c=Cam(37); T1=.34
    def u(t,k):
        a=ss(t,.12,.85); KEY.data.energy=3400*a; r=ss(t,.80,1.12); CN.rotation_euler=(0,1.45*ei(t,.80,1.05),.5); CN.location=(.62+.30*r,1.02,.18-.12*r); flick(fl,LC,t,10,1-ss(t,1.02,1.14))
        for i,p in enumerate(AR): p.root.location.y=(-1.6,-1.9,-1.7)[i]-1.7+.45*t
        for i,f in enumerate(FT): s=(-1,1)[i]; f.location=(-.42+s*.10+.05*ss(t,.45,.62)*(i==1),1.62+.10*ss(t,.60+.12*i,.75+.12*i),.012*abs(math.sin(t*34+i))*(t>.45)*(t<1.0))
        q=glide(k); c.look((.05-.15*q,-2.35+1.25*q,1.25-.55*q),(-.20-.18*q,1.45,.86-.44*q),.04-.04*q)
    return u
@shot
def s_udar():
    L1,L2=macro('#6a4636'); PG=Page('pr_man',.92,(0,.16,.001),-pi/2); K1=TLine('tl_ud1',.40,PG.g,(-.06,0,-.03)); K2=TLine('tl_ud2',.50,PG.g,(.02,0,-.23)); h=HandQ('c_op3s','skin_p1',1.3,glove=True,c='#fff8ea'); inkwell(None,(.50,.10,0),1.3); T1,T2=A('udar',92.72),A('udar',93.88); c=Cam(42); S_=[]
    def u(t,k):
        r1=cl((t-T1)/.72); r2=cl((t-T2)/.40); K1.u(r1); K2.u(r2); w=ss(t,T1+.80,T2-.03); tp=K1.tip(r1,t).lerp(K2.tip(r2 if t>=T2 else 0,t),w) if t<T2 else K2.tip(r2,t); tp=tp+V((0,0,.07*math.sin(w*pi)*(t<T2)+.10*(1-ss(t,.10,T1))))+V((.12,-.05,.12))*ss(t,T2+.46,T2+.85); h.u(tp,(.34,-.30,.90)); q=glide(k); s2=shk(t,T2+.40,.006,8); c.look((-.08+.11*q,-.92+.20*q,1.14-.22*q+s2),(.02,-.02-.05*q,.0),-.05+.07*q)
    return u
@shot
def s_nobdy():   # та же очередь — только в конце строя стоит он
    fast(2,1,4); CD=corridor_(.9); P=[OFP(2,hands=('hold','hold')),OFP(0,hands=('hold','hold')),KIZ(True,hands=('hold','hold'))]; three(P); sh_=sheetp('pr_top',.30,(0,0,0),0,None,False); plane(.30,.424,(0,.004,0),mat('#d8c8a0',rough=.95),(0,0,pi),sh_); light('AREA',(-1.3,-2.6,2.4),40,'#ffe0b8',.9,(0,0,1.3)); light('AREA',(1.8,-1.0,2.0),18,'#8fb0ff',.7,(0,0,1.3)); TT=(-.05,.44,.98,9); c=Cam(37)
    def u(t,k):
        for j,p,rd,gu,(a,b) in readers(P,t,TT,sh_):
            fin=ss(t,b+.02,b+.16) if b<5 else 0; p.stand(-.08,0,.08); wait=1-ss(t,a-.2,a)
            if j<2: p.live(t,(-.7*wait*(j>0)-.6*fin*(j==0)*0,-.62*rd+.02*fin),.16+.10*rd,k=.08,pitch=.10*rd-.04*gu,yaw=-.15*wait*(j>0),dz=-.014*gu,brow=.2*rd,blink=rd<.2); p.face(smile=-.40)
            else: n=ss(t,1.18,1.42)-ss(t,1.46,1.68); p.live(t,(0,0),k=.0,blink=False,pitch=.16*rd+.10*n,yaw=-.35*wait,dz=0)
        [flick(f,l,t+i,6) for i,(g,f,l) in enumerate(CD)]; q=glide(k); w=ss(t,.55,1.35); c.look((-.42+.72*w,-3.05+.55*q,1.42),(-.20+.52*w,0,1.24+.03*w),-.02+.04*q)
    return u
@shot
def s_last():   # без слов: за твоим столом сидит мундир; на крюке — твой сюртук
    fast(2,1,4); office((-1.15,1.88),(.98,1.98),None,hook=.46); chair((0,.66,0),pi,'wood_dark'); wdesk((0,0,0)); C=candle(None,(-.40,-.10,.925),.17,17); inkwell(None,(.36,-.04,.76)); pstack((.56,.12,.76),12,.21,4); PG=sheetp('pr_text',.27,(.05,.02,.764),.05); Q=quill(None,.34); p=KIZ(True,hands=('point','hold')); p.root.location=(0,.50,0); p.sit(.46); y=KIZ(False,hat=False,cloth='c_ps',sleeve='c_pss',leg='#4a463c'); p.hatk.location.z-=.05; y.root.location=(.46,1.76,.12); [hide(a[2],True) for a in y.arm]; KL_=kl(.75); BL=light('AREA',(-1.5,.4,2.5),14,'#6f9cff',.6,(0,.8,1.3)); GLS=empty((.24,-.20,.768),None,(-1.50,0,.35)); GLS.scale=(.8,)*3; [IK(torus(.045,.0045,(s*.056,0,0),mat('#1a1614',rough=.3,metal=.5),GLS,(pi/2,0,0),n=26),.002) for s in(-1,1)]; IK(tube([(-.014,0,.01),(0,0,.018),(.014,0,.01)],.004,mat('#1a1614'),GLS,smooth=True),.0015); T1,T2,T3=1.05,1.85,2.95; c=Cam(38)
    def u(t,k):
        w=1-ss(t,T1-.15,T1+.05); a=t*13; tip=V((.075+.055*math.sin(a*.23),.03+.008*math.sin(a)*w,.768)); Q.location=tip if t<T1 else (.10,.03,.768); Q.rotation_euler=(-.35,.30,.2) if t<T1+.0 else (-.35,.30+.0,.2); p.R=bl(p,V(Q.location)+V((.045,.035,.075))); up=ss(t,T2,T2+.45); f=V((-.012,-.285,1.405)); p.L=bl(p,(-.20,.10,.79)).lerp(f,up); p.eh=[V((-1,.2,-.6)).lerp(V((-.35,-.15,-1)),up),V((1,.1,-.6))]; r=ss(t,T1,T1+.55); p.live(t,(0,0),k=.0,blink=False,pitch=.24*(1-r)-.02*r,yaw=.05*math.sin(t*1.2)+.10*(1-r),roll=.10*ss(t,T2+.1,T2+.5),dz=p.sitz); y.stand(-.06,0,.06); y.L=V((-.235+.02*math.sin(t*2.2),-.02,.79)); y.R=V((.235+.02*math.sin(t*2.2),-.02,.79)); y.live(t,(0,0),k=0,blink=False,dz=0); y.root.rotation_euler=(0,.03*math.sin(t*2.2),0)
        on=1-ss(t,T3,T3+.10); gst=1-.35*math.exp(-((t-T3+.25)/.10)**2); flick(C[1],C[2],t,17,on*gst); KL_.data.energy=34*.75*(.04+.96*on); BL.data.energy=14*(.55+.45*on); q=glide(cl(t/3.0)); z=ss(t,.0,1.5); c.look((.34-.30*z,-1.62-.10*z+.42*ss(t,1.5,3.6),1.30+.10*z),(.05-.03*z,.20,.94+.34*z+.04*ss(t,1.6,3.4)),.05-.05*z)
    return u
