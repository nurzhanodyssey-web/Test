# Планы финала «Рулетка судьбы: Монте-Карло, 1913»
from fn import *
SH.clear()
from meta import M as ML, p as PT
def mix(a,b,k): return a+(b-a)*k if isinstance(a,(int,float)) else V(a)*(1-k)+V(b)*k
A_=lambda e,x,y,z,l=.5,c='#ffd8a8',to=(0,0,1): light('AREA',(x,y,z),e,c,l,to)
T_={a:b for a,b,c in ML}; T1_={a:c for a,b,c in ML}
def up(c,p,q,t=0,a=.006,roll=0,lens=None): cam_(c,p,q,roll,t,a,lens)
def shk(t,t0,a=.02,f=60,d=9): return a*math.exp(-max(0,t-t0)*d)*math.sin((t-t0)*f) if t>=t0 else 0
put=put_
def hide(root,h): [setattr(o,'hide_render',bool(h)) for o in grp(root)]
# ================================================================ ХУК
def rouset(win,plate='pl_kr',gl=True):
    sky('#120608',.35); C=caps9(); a=AXM(); glint(a,2.6); a.solve(); C['ax']=group(a.root); e_=EMP(); e_.live(0,(0,0),.1,blink=False); e_.solve(); C['em']=group(e_.root); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); wn=emat('#ff2a1c',5).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SP=1.22; R_=['la','zo','em','jr','ax','ho','q1','zo','ax','jr','em','la','zo','ho','q2','jr','ax','WIN','em','ho','la','zo']; WI=R_.index('WIN')
    for i,k in enumerate(R_):
        g=empty((i*SP,0,0),row); q=k[0]=='q'; X=k=='WIN'; e=wn if X else red if q else wht; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),e,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),e,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]; n=plate if X else 'pl_em' if k=='em' else 'pl_'+('q' if q else k); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g)
        IK(loft([(.18,.505,.505),(2.28,.505,.505)],mat('#cfeaf6',rough=.05,alpha=.07,spec=1),g,seg=36,cap=False),.003) if X and gl else None
        if X: win and (setattr(win.root,'parent',g),setattr(win.root,'location',(0,0,.17)))
        else: o=ginst(C[k],(0,0,.17)); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]
    return row,-WI*SP,LT,wn,(red,wht)
def keyrow(row,pos,n=330):
    s=bpy.context.scene
    for f in range(-2,n): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.0
@shot
def s_roul():   # крутится, останавливается на тёмной колбе: внутри силуэт
    T1=PT(2,-.12); me=HE(hands=('open','open')); row,x1,LT,wn,mm=rouset(me); E=[l.data.energy for l in LT]; pos=lambda t:-.35+(x1+.35)*(1-(1-cl(t/T1))**2.25); s=bpy.context.scene; keyrow(row,pos); c=Cam(33); em=[m.node_tree.nodes['EM'].inputs[1] for m in mm]; e0=[e.default_value for e in em]; K=light('AREA',(0,1.2,2.0),0,'#ff2a18',.8,(0,0,1.4))
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1; b=ss(t,T1,T1+.12); fl=.5+.5*(math.sin(t*47)*math.sin(t*31)>-.1); q=glide(cl(t/T1)); z=ss(t,T1+.1,T1+1.5)
        for l,e in zip(LT,E): l.data.energy=e*(1-.996*b)
        [setattr(a,'default_value',v*(1-.93*b)) for a,v in zip(em,e0)]; K.data.energy=130*b*(.75+.25*fl); wn.node_tree.nodes['EM'].inputs[1].default_value=(4 if b<.5 else .5+.9*fl)
        me.stand(); me.live(t,(0,0),.1,blink=False,k=0,pitch=.35); me.L=V((-.25,-.05,.75)); me.R=V((.25,-.05,.75)); me.solve(); up(c,mix(mix((-.45,-4.4,1.35),(.10,-3.9,1.5),q),(.0,-2.35,1.62),z),mix(mix((-.1,0,1.5),(0,0,1.55),q),(0,0,1.62),z),t,.006,.05*(1-q)-.02*z)
    return u
@shot
def s_you():   # свет: это ты, бьёшь ладонями в стекло
    me=HE(hands=('flat','flat')); row,x1,LT,wn,mm=rouset(me,gl=False); row.location.x=x1; c=Cam(40); wn.node_tree.nodes['EM'].inputs[1].default_value=4; K=light('AREA',(-.5,-2.0,2.2),34,'#ffe4c0',.5,(0,0,1.6)); [setattr(l.data,'energy',l.data.energy*.42) for l in LT]
    def u(t,k): me.stand(); h=.5-.5*math.cos(t*17); me.live(t,(0,.05),-.05,brow=1.1,blink=False,lean=.08*h,pitch=-.03); me.face(smile=-1,open=.55+.3*h); me.L=V((-.25,-.36-.05*h,1.24+.03*h)); me.R=V((.25,-.36-.05*(1-h),1.24+.03*(1-h))); me.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; me.solve(); up(c,mix((.0,-2.15,1.70),(.02,-1.60,1.66),eo(t,0,.7)),mix((0,0,1.78),(0,0,1.66),k),t,.004,-.03+.05*k)
    return u
@shot
def s_fall():   # пол исчезает: падаешь на огромную рулетку
    sky('#1a0508',.5); fast(1,1,3); W=Wheel((0,0,-9.5),None,7.5); me=HE(hands=('open','open')); light('AREA',(-2,-2.5,3.5),240,'#ffe4c0',1.2,(0,0,0)); light('AREA',(5,-5,-1),1500,'#ffcf90',3,(0,0,-9.5)); light('AREA',(-6,4,-3),900,'#ff5030',3,(0,0,-9.5)); c=Cam(24)
    def u(t,k):
        z=.9-4.2*ei(t,0,1.0)-.8*t; W.rot(1.8*t); W.at(1.4-6*t,.60,.09); me.root.location=(0,-.62,z); me.root.rotation_euler=(-1.25-.2*t,.1*math.sin(t*5),.5*t); me.stand(.10,.16*math.sin(t*15),-.10,-.16*math.sin(t*15)); me.live(t,(0,.1),-.06,brow=1.1,blink=False,pitch=-.35); me.face(smile=-1,open=1)
        for i,q in((0,-1),(1,1)): a=t*13+i*2; v=V((q*(.42+.06*math.cos(a)),-.12+.16*math.sin(a),1.42+.10*math.cos(a))); (setattr(me,'L',v) if i==0 else setattr(me,'R',v))
        me.eh=[V((-.5,.6,-.4)),V((.5,.6,-.4))]; me.solve(); up(c,(.15,-.05,mix(3.0,2.3,k)),(0,.35,-3),t,.010,.4*t)
    return u
# ================================================================ МОНТЕ-КАРЛО
@shot
def s_monte():
    monte(); c=Cam(27)
    def u(t,k): g=glide(k); up(c,mix((-1.6,-3.2,1.0),(.4,-1.0,5.4),g),mix((0,17,8.4),(0,17,5.6),g),t,.02,-.05+.05*k)
    return u
@shot
def s_year():   # ты на дорожке перед входом
    monte(); me=HE(); put(me,0,3.0,pi); A_(60,-1.6,.8,3,.7,'#ffd8a8',(0,3,1.2)); c=Cam(24)
    def u(t,k): b=me.walk(t*1.7,.15); put(me,0,2.9+.9*t,pi); me.live(t,(0,.3),0,dz=b,pitch=-.15); me.solve(); up(c,mix((.45,.6,.55),(.18,1.35,.85),glide(k)),mix((0,8,3.6),(0,10,4.4),k),t,.01,.04-.04*k)
    return u
@shot
def s_hall():   # от люстры вниз к столу
    H=casino(); table(); W=Wheel(); O=crowd_(1); kr=KR(); put(kr,0,2.22,0); CG=[group(coing()) for _ in(0,)]; G=[chipg(x) for x in CHC]; [Rain(G,V((x,y,TZ)),9,.10,i+2).u(9) for i,(x,y) in enumerate(((-.4,-1.2),(.35,-1.1),(.1,-.2),(-.2,-.6)))]; c=Cam(22)
    def u(t,k): W.orbit(t); bob(O,t); kr.stand(); kr.live(t,(0,-.4),.1,pitch=.12); rest(kr); kr.solve(); g=ss(k,-.05,1.0); up(c,mix((.5,-3.3,3.75),(.0,-2.75,1.75),g),mix((0,1.6,3.0),(0,1.0,1.12),ss(k,0,.75)),t,.008,.12*(1-g))
    return u
def wheelset(k=1,red=0):   # только колесо: макро, тёплый свет
    sky('#160708',.35); fast(2,2,4); table(); floor(9,9,mat(tex='carpet_fn',rough=.95),(0,0,0),.42); box((9,.1,4),(0,5.0,2),mat(tex='silk_fn',rough=.8),0,uv=.5); W=Wheel(); K=[light('AREA',(-.9,.1,2.3),34*k,'#ffe6c4',.6,WC),light('AREA',(1.2,2.2,1.7),26*k,'#ff9a5a',.5,WC)]; red and light('AREA',(0,2.6,1.6),40*red,'#ff1a10',.8,WC); return W,K
@shot
def s_nums():   # сверху на числа
    W,K=wheelset(1.15); c=Cam(46)
    def u(t,k): W.rot(.5*t+.3); W.orbit(t,.5,-5,.625,1); up(c,mix((0,.95,2.55),(.0,.80,1.92),glide(k)),V(WC)+V((0,0,.02)),t,.004,-.25+.32*k)
    return u
@shot
def s_sum():   # красный свет, за колесом тень в шляпе
    W,K=wheelset(.8,1.6); kr=KR(); glint(kr,4); put(kr,0,2.25,0); R=light('AREA',(0,3.6,1.9),120,'#ff1a0c',1.0,(0,2.2,1.6)); c=Cam(36); E=[l.data.energy for l in K]
    def u(t,k): d=ss(t,0,.35); [setattr(l.data,'energy',e*(1-.72*d)) for l,e in zip(K,E)]; W.orbit(t+3,.6,-5); kr.stand(); kr.live(t,(0,-.1),.05,blink=False,pitch=.10-.10*d,k=.2); rest(kr); kr.solve(); up(c,mix((.10,-.35,1.12),(.0,-.12,1.22),glide(k)),mix((0,1.7,1.30),(0,1.9,1.42),k),t,.004,.04-.05*k)
    return u
@shot
def s_rule1():   # палец в белой перчатке
    H=casino(.55); kr=KR(hands=('open','point')); glint(kr,3.4); put(kr,0,2.22,0); table(); W=Wheel(); W.rot(.4); W.at(1,.3); A_(20,-.7,.6,2.3,.4,'#ffe0b8',(0,2.2,1.5)); c=Cam(44)
    def u(t,k): e=back(t,.02,.30,1.4); kr.stand(); kr.live(t,(0,0),.08,blink=False,k=.3,pitch=.05); rest(kr); kr.R=mix((.24,-.28,1.0),(.17,-.36,1.33+.012*math.sin(t*6)),e); kr.eh=[V((-1,.3,-.3)),V((.8,.1,-1))]; kr.solve(); up(c,mix((.05,.25,1.62),(.02,.62,1.70),glide(k)),mix((.04,2.1,1.60),(.05,2.1,1.70),k),t,.004,-.03)
    return u
@shot
def s_rule2():   # фишка падает на красное и вспыхивает
    H=casino(.55,ch=False); table(); g=ginst(chipg('#e2ad3a'),(0,0,0),(0,0,0),2.6); F=Fire([(-.386,-1.27,TZ+.02,.30,.55),(-.45,-1.20,TZ+.02,.26,.42),(-.31,-1.22,TZ+.02,.26,.46)],8); FL=light('POINT',(-.386,-1.36,TZ+.35),0,'#ff6a1c',.12); A_(16,.5,-2.4,2.0,.5,'#ffe0b8',(-.3,-1.3,.9)); c=Cam(40)
    def u(t,k):
        q=cl(t/.26); g.location=RED_+V((0,0,.9*(1-q*q)+(.03*abs(math.sin((t-.26)*18))*math.exp(-(t-.26)*8) if t>.26 else 0))); g.rotation_euler=((1-q)*5,(1-q)*3,t); f=ss(t,.42,.62); F.u(t); [(setattr(o,'hide_render',f<.02)) for o in FO]; [setattr(o,'scale',(f,1,f)) for o in FO]; FL.data.energy=8*f*(.85+.15*math.sin(t*31)*math.sin(t*17)); up(c,mix((-.05,-2.25,1.72),(-.22,-2.02,1.40),glide(k)),mix((-.25,-1.28,.92),(-.36,-1.25,1.02),k),t,.004,-.06+.05*k)
    FO=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('flame')]; return u
# ================================================================ ЧЁРНОЕ ПОДРЯД
@shot
def s_ball1():   # камера несётся за шариком по кругу
    W,K=wheelset(1.15); c=Cam(30); C_=V(WC)
    def u(t,k): W.orbit(t,.9,-4.6,.625,2.6); a=2.6-4.6*t; r=lambda q,rr,z: C_+V((rr*math.cos(q),rr*math.sin(q),z)); up(c,r(a+.62,.80,.30),r(a-.10,.56,.06),t,.003,-.10)
    return u
def landing(n,a1,T,cam0,cam1,tg,w=.9,lens=44,k_=1.15,red=0,v=7.0,roll=(.06,-.03)):
    W,K=wheelset(k_,red); c=Cam(lens); C_=V(WC)
    def u(t,k): W.land(n,t,T,a1,w,v); a_=a1+w*max(0,t-T); b=C_+V((.314*math.cos(a_),.314*math.sin(a_),.03)); up(c,mix(C_+V(cam0),C_+V(cam1),glide(k)),mix(b,b+V(tg),ss(t,0,T)),t,.003,mix(roll[0],roll[1],k)+shk(t,T,.02,70,12))
    return u
@shot
def s_blk1(): return landing(13,-pi/2+.05,.16,(.12,-.86,.52),(.04,-.66,.34),(0,.03,0),.5)
@shot
def s_ball2():   # крупье снова пускает шарик
    H=casino(.8); table(); W=Wheel(); kr=KR(hands=('open','hold')); glint(kr,3); put(kr,.10,2.22,0); A_(22,-.8,.4,2.2,.4,'#ffe0b8',(0,1.9,1.2)); c=Cam(34)
    def u(t,k): W.rot(1.2*t); e=ss(t,.05,.34); a=1.75-1.9*e; r=.60; p=V(WC)+V((r*math.cos(a),r*math.sin(a),.10)); W.at(a-(6*(t-.34) if t>.34 else 0),r,.092); kr.stand(); kr.live(t,(.1,-.7),.12,lean=.18,pitch=.18); rest(kr); wh(kr,1,p+V((0,.02,.13))); kr.solve(); up(c,mix((-.75,-.05,1.62),(-.45,-.10,1.48),glide(k)),mix((.05,1.5,1.12),(.12,1.35,1.02),k),t,.005,.08-.05*k)
    return u
@shot
def s_blk2(): return landing(22,-pi*.12,.14,(.86,-.52,.72),(.68,-.34,.46),(0,0,.0),.5,46,roll=(-.10,.04))
def faces(fn,y=0,k=1):   # крупный план гостя: зал позади
    H=casino(k,front=False); table(); p=fn(); return H,p
@shot
def s_ten():   # толпа наваливается на стол, чёрное за чёрным
    H=casino(1.05); table(); W=Wheel(); P=[GU(1,hands=('open','open')),GU(2,hands=('open','open')),LA(0),GU(3)]; XY=[(-.62,-.45,.35),(.55,-.35,-.35),(-.05,-.02,.05),(1.0,.15,-.6)]
    c=Cam(28); O=crowd_(3,skip=(0,1,2,3)); [put(p,x,y+2.6,a) for p,(x,y,a) in zip(P,XY)]
    def u(t,k):
        bob(O,t)
        for i,p in enumerate(P): j=abs(math.sin(t*4.1+i*1.3)); p.stand(); p.live(t+i,(.1*(i-1),-.35),-.02,brow=.9,blink=False,lean=.12+.04*j); p.face(smile=-.8,open=.35+.35*j); p.L=V((-.22,-.26,1.28+.06*j)); p.R=V((.22,-.26,1.28+.06*j)); p.solve()
        W.orbit(t); up(c,mix((.0,-.10,1.22),(.05,.42,1.42),glide(k)),mix((0,2.2,1.45),(0,2.3,1.52),k),t,.012,-.05+.10*k)
    return u
@shot
def s_shout():   # усач кричит: точно красное!
    H,p=faces(lambda:GU(1,hands=('open','point')),k=1.0); O=crowd_(5,skip=(0,)); put(p,-.15,-.10,.12); W=Wheel(); A_(26,-.8,-1.8,2.2,.5,'#ffe4c0',(-.1,-.1,1.6)); c=Cam(40); T=T1_['shout']-T_['shout']
    def u(t,k): bob(O,t); on=1-ss(t,1.35,1.6); op=mix(.15,.35+.5*abs(math.sin(t*15)),on); p.stand(); p.live(t,(0,-.05),-.02,brow=.7,anger=.3,lean=.10+.05*math.sin(t*9)*on,pitch=.03); p.face(smile=.3,open=op); e=ss(t,.05,.30); p.R=mix((.26,-.2,.95),(.24,-.52+.05*math.sin(t*12),1.24),e); p.L=V((-.30,-.16,1.12+.05*math.sin(t*8))); p.eh=[V((-1,.2,-.4)),V((1,.2,-.3))]; p.solve(); up(c,mix((.18,-2.05,1.42),(-.02,-1.50,1.58),glide(k)),mix((-.12,0,1.52),(-.14,0,1.62),k),t,.008,.05-.08*k)
    return u
@shot
def s_allin():   # фишки градом летят на красное
    H=casino(.9,ch=False); table(); G=[chipg(x) for x in CHC]; R=Rain(G,RED_,64,.26,3,.9,.016); P=[GU(0),GU(3),LA(1)]; [put(p,x,y,a) for p,(x,y,a) in zip(P,((-1.18,-1.05,pi/2),(1.18,-.7,-pi/2),(-1.2,-.3,pi/2)))]; A_(24,.2,-2.6,2.4,.6,'#ffe4c0',(-.2,-1.2,.9)); c=Cam(34)
    def u(t,k):
        R.u(t)
        for i,p in enumerate(P): j=math.sin(t*9+i*2); p.stand(); p.live(t,(.3 if i!=1 else -.3,-.6),0,lean=.22,brow=.6); p.L=V((-.15,-.46,1.0+.06*j)); p.R=V((.15,-.50,1.0-.06*j)); p.solve()
        up(c,mix((.42,-2.45,1.85),(.10,-2.15,1.42),glide(k)),mix((-.15,-1.1,.95),(-.36,-1.25,.94),k),t,.005,.10-.10*k)
    return u
@shot
def s_blk3(): return landing(26,-pi/2,.36,(-.30,-.80,.62),(-.03,-.52,.20),(0,.04,.0),.45,46,1.1,.5)
def sweaty(p):   # капли пота
    M=mat('#dff2ff',rough=.05,spec=1,alpha=.75); return [IK(sph(.010,(x,p.front(z,x)-.006,z),M,p.head,(1,.6,1.4),10),.0015) for x,z in((-.10,.33),(.09,.315),(.03,.345),(-.118,.20),(.12,.17))]
def drip(D,t,z0=(.33,.315,.345,.20,.17)): [setattr(d.location,'z',z-.05*((t*.55+i*.37)%1)) for i,(d,z) in enumerate(zip(D,z0))]
@shot
def s_fift():   # лицо, пот, глаз дёргается
    H,p=faces(lambda:GU(2,hands=('open','open')),k=.9); D_=sweaty(p); put(p,0,.1,0); A_(22,-.7,-1.2,2.2,.4,'#ffe0b8',(0,.1,1.6)); R=light('AREA',(1.2,.9,1.8),24,'#ff3a1c',.4,(0,.1,1.6)); c=Cam(56)
    def u(t,k): drip(D_,t); p.stand(); p.live(t,(.5*math.sin(t*11),-.35),-.04,brow=1,blink=False,pitch=.05,roll=.03*math.sin(t*17)); p.face(smile=-1,open=.25); p.L=V((-.20,-.20,1.36)); p.R=V((.20,-.20,1.36)); p.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; p.solve(); up(c,mix((.18,-1.35,1.60),(.04,-1.02,1.62),glide(k)),(0,0,1.62),t,.005,-.06+.05*k)
    return u
@shot
def s_rings():   # кольца, жемчуг, часы падают на красное
    H=casino(.9,ch=False); table(); G=[chipg(x) for x in CHC]; Rain(G,RED_,40,.26,3).u(9); X=[ringg(),ringg('#2a6ae0'),ringg('#20b070'),watchg(),pearlg()]; R=Rain(X,RED_+V((.02,-.03,.05)),22,.17,9,.8,.045,0,.012,1.5); A_(26,.3,-2.4,2.2,.4,'#fff0d8',(-.35,-1.3,.9)); A_(12,-1.2,-.4,1.6,.4,'#ff8a4a',(-.35,-1.3,.9)); c=Cam(46)
    def u(t,k): R.u(t,.26); up(c,mix((.16,-2.45,1.75),(-.16,-2.22,1.45),glide(k)),mix((-.36,-1.26,.96),(-.38,-1.27,.93),k),t,.004,.10-.14*k)
    return u
@shot
def s_twen():   # дама в ужасе, руки к щекам
    H,p=faces(lambda:LA(0,hands=('flat','flat')),k=.95); O=crowd_(7,skip=(0,1)); put(p,0,0,0); A_(22,.7,-1.3,2.2,.4,'#ffe4c0',(0,0,1.6)); c=Cam(50)
    def u(t,k): bob(O,t); p.stand(); p.live(t,(0,-.1),-.06,brow=1.2,blink=False,pitch=-.04); p.face(smile=-1,open=.4+.6*ss(t,.05,.3)); p.L=V((-.15,-.17,1.385)); p.R=V((.15,-.17,1.385)); p.eh=[V((-1,.1,-.5)),V((1,.1,-.5))]; p.solve(); up(c,mix((-.22,-1.75,1.50),(-.04,-1.28,1.56),glide(k)),(0,0,1.56),t,.005,.06-.06*k)
    return u
@shot
def s_house():   # чья-то рука ставит домик
    H=casino(.85,ch=False); table(); G=[chipg(x) for x in CHC]; Rain(G,RED_+V((-.05,.10,0)),36,.24,3).u(9); h=house(None,1.0); p=GU(3,hands=('hold','hold')); put(p,-.42,-.32,.05); A_(26,.4,-2.6,2.1,.5,'#ffe6c8',(-.35,-1.2,1.0)); c=Cam(38); L=light('POINT',(-.3,-1.6,1.05),3,'#ffb850',.05)
    def u(t,k): e=ss(t,.05,.42); q=mix((-.42,-1.02,1.24),(-.386,-1.33,TZ+.055),e); q.z+=.03*abs(math.sin((t-.42)*16))*math.exp(-(t-.42)*9)*(t>.42); h.location=q; w=ss(t,.55,1.0); p.stand(); p.live(t,(0,-.6),0,lean=.42-.10*w,brow=.9,blink=False,pitch=.05); p.face(smile=-1,open=.1); a=q+V((0,.10,.20))+V((0,.25,.18))*w; wh(p,0,a+V((-.17,0,0))); wh(p,1,a+V((.17,0,0))); p.eh=[V((-1,.2,.2)),V((1,.2,.2))]; p.solve(); up(c,mix((.30,-2.75,1.75),(.02,-2.6,1.50),glide(k)),mix((-.38,-.9,1.28),(-.40,-1.1,1.18),k),t,.005,-.06+.07*k)
    return u
@shot
def s_blk4(): return landing(35,-pi*.42,.32,(.75,-.55,.95),(.32,-.62,.30),(0,.02,0),.5,44,1.1,1.0,roll=(.20,-.05))
@shot
def s_rake():   # лопатка сгребает всё
    H=casino(.85,ch=False); table(); G=[chipg(x) for x in CHC]; R=Rain(G,V((0,0,0)),46,.24,3); R.u(9); g=empty(RED_); [setattr(o,'parent',g) for o,*_ in R.I]; h=house(g,1.0); h.location=(-.13,.0,.03); X=Rain([ringg(),pearlg(),watchg()],V((0,0,0)),9,.2,8,s_=1.5); X.u(9); [setattr(o,'parent',g) for o,*_ in X.I]; k_=rake(); A_(26,.4,-2.6,2.1,.5,'#ffe6c8',(-.35,-1.0,1.0)); c=Cam(32)
    def u(t,k): e=ei(t,.0,.62)*.6+.4*ss(t,.0,.7); d=V((.10,1.35,0))*e; g.location=RED_+d; h.rotation_euler=(.12*math.sin(t*30),.10*math.sin(t*23),.5*e); k_.location=RED_+V((0,-.27,.01))+d; k_.rotation_euler=(0,0,-.05); up(c,mix((.25,-2.55,1.75),(.12,-2.35,1.62),k),mix((-.30,-1.15,.95),(-.2,.1,.95),ss(t,.05,.7)),t,.005,.05)
    return u
# ================================================================ ТЫ
def meseat(me,y=-2.12): return put(me,0,y,pi)
def myset(k=.8,look=None):   # зеркальная сторона: камера от стола к тебе, позади тёмный зал
    H=casino(k); table(); return H
@shot
def s_coin():   # последняя монета в пальцах
    H=myset(.7); me=HE(hands=('relax','hold')); meseat(me); q=coing(.050); A_(24,.6,-.8,2.2,.4,'#ffe2ba',(0,-2.1,1.4)); c=Cam(42)
    def u(t,k): z=ss(t,.35,.9); me.stand(); me.live(t,(.12,-.55+.35*z),.10,brow=1.0,blink=False,pitch=.16-.12*z,lean=.05); me.face(smile=-1,open=.0); p=V((-.05,-1.70,1.17+.10*z+.006*math.sin(t*5))); q.location=p+V((0,0,.045)); q.rotation_euler=(pi/2,0,.55*math.sin(t*2.2)); wh(me,1,p+V((-.04,-.07,-.075))); me.eh=[V((-1,.3,-.3)),V((1,.2,-.8))]; me.hr=[None,(pi*.8,0,0)]; me.solve(); up(c,mix((.10,-.70,1.36),(.03,-.90,1.46),glide(k)),mix((0,-1.9,1.26),(0,-2.05,1.44),z),t,.004,-.05+.05*k)
    return u
@shot
def s_whisp():   # у самого уха — усы под полями котелка, лица не видно
    H=myset(.30); me=HE(); meseat(me); h=HO(hands=('flat','open')); shadehead(h); moust(h); [setattr(o,'hide_render',True) for e in h.eyes for o in grp(e[0])]; put(h,.43,-2.22,pi/2-.5+pi*0); A_(14,-.7,-.9,2.1,.35,'#ffd8a8',(-.05,-2.1,1.55)); R=light('AREA',(1.0,-3.0,2.0),46,'#ff2a14',.5,(.3,-2.2,1.6)); c=Cam(50)
    def u(t,k): z=ss(t,.0,.5); me.stand(); me.live(t,(-.55*ss(t,.6,.75),0),-.03,brow=.9,blink=False,k=.3,yaw=.0); me.face(smile=-.8,open=.08); me.solve(); put(h,mix(.80,.60,z),-2.34,pi*1.5-.55); h.stand(); h.live(t,(0,-.2),.45,k=.3,lean=.16,pitch=.08,roll=.0); smirk_(h,.25+.25*abs(math.sin(t*13))*(t<1.25)); h.L=V((-.26,-.05,.8)); h.R=V((.26,-.05,.8)); h.eh=[V((-1,.2,-.6)),V((1,.3,-.3))]; h.solve(); up(c,mix((-.10,-1.02,1.56),(.10,-1.18,1.58),glide(k)),mix((.09,-2.1,1.58),(.20,-2.15,1.60),k),t,.003,.04-.07*k)
    return u
def moust(p):
    try: grinrig(p); return True
    except Exception as e: p.grin=lambda s:p.face(smile=s); return False
def smirk_(p,s): p.grin(s)
@shot
def s_turn():   # медленно поворачиваешь голову
    H=myset(.42); me=HE(); meseat(me); D_=sweaty(me); A_(20,.9,-1.2,2.2,.4,'#ffd8a8',(0,-2.1,1.6)); R=light('AREA',(1.4,-2.6,1.7),40,'#ff2a14',.5,(0,-2.1,1.6)); c=Cam(58)
    def u(t,k): e=ss(t,.22,1.05); drip(D_,t); me.stand(); me.live(t,(mix(0,-.85,ss(t,.08,.35)),0),-.05,brow=1,blink=False,k=.2,yaw=-.62*e); me.face(smile=-1,open=.12+.15*e); me.solve(); up(c,mix((-.05,-.92,1.58),(.22,-.72,1.58),glide(k)),(0,-2.12,1.62),t,.003,-.03)
    return u
def portrait_(n,cam0,cam1,tg,lens=52,key=26,pose=None,snap=.10):
    H=casino(.55); table(); P=villains((n,)); p=P[n]; x,y=p.root.location.x,p.root.location.y; sx=1 if x>0 else -1; K=light('AREA',(x-sx*1.0,y-.9,2.3),key,'#ffe2ba',.4,(x,y,1.5)); R=light('AREA',(x+sx*.7,y+.9,2.1),50,'#ff2a14',.4,(x,y,1.5)); c=Cam(lens); E=[l.data.energy for l in H.L]
    def u(t,k): f=ss(t,snap-.05,snap+.02)*(1-.6*(snap+.05<t<snap+.09)); K.data.energy=key*f; H.dim(.35+.65*f); put(p,x,y,(pi/2 if x<0 else -pi/2)*(1-.62*ss(t,.0,.55))); p.stand(); pose(p,t,k); p.solve(); up(c,V((x,y,0))+mix(cam0,cam1,glide(k)),V((x,y,0))+V(tg),t,.004,-.04+.05*k)
    return u
@shot
def s_holm():
    def ps(p,t,k): p.live(t,(0,0),.10,blink=False,pitch=.05,k=.3); rest(p); e=ss(t,.30,.95); p.R=mix(p.R,V((.26,-.14,1.72)),e); p.eh=[V((-1,.3,-.3)),V((1,.1,-.5))]; smirk_(p,.4+.75*ss(t,.15,.6))
    return portrait_('ho',(.62,-1.35,1.55),(.46,-.98,1.62),(0,0,1.62),50,24,ps)
@shot
def s_axm():
    a=[None]
    def ps(p,t,k):
        if a[0] is None: a[0]=axe(p.body,(0,0,0),(0,0,0),1.05)
        p.live(t,(0,0),.05,blink=False,pitch=.08,k=.3); rest(p); e=ss(t,.12,.5); p.R=mix(V((.24,-.32,1.0)),V((.26,-.36,1.40)),e); p.solve(); grip(a[0],p,1,(-.15,.12,-pi*.5),.42)
    return portrait_('ax',(.72,-1.75,1.45),(.58,-1.35,1.58),(-.06,0,1.60),44,30,ps)
@shot
def s_jr():
    def ps(p,t,k): e=ss(t,.12,.4); p.live(t,(0,0),.16,blink=False,anger=.5,k=.3,pitch=.10*(1-e)); rest(p); p.R=mix(p.R,V((.16,-.20,1.66)),e); p.eh=[V((-1,.3,-.3)),V((1,.1,.1))]; p.face(smile=.6)
    return portrait_('jr',(-.55,-1.35,1.40),(-.42,-1.02,1.56),(0,0,1.60),50,28,ps)
@shot
def s_emp():
    def ps(p,t,k): p.live(t,(0,0),.14,blink=False,k=.3,pitch=.03,yaw=.2*(1-ss(t,.1,.5))); rest(p); p.sw(t); p.face(smile=-.4)
    return portrait_('em',(-.60,-1.45,1.50),(-.46,-1.15,1.60),(0,0,1.62),46,28,ps)
@shot
def s_all():   # твоими глазами: все злодеи смотрят на тебя
    H=casino(.75); table(); W=Wheel(); P=villains(); tight(P); kr=KR(); glint(kr,.8); put(kr,0,2.25,0); c=Cam(23); K=A_(60,0,-2.6,3.0,.9,'#ffe0b8',(0,.4,1.4)); [light('AREA',(sx*2.3,.6,2.5),50,'#ff3018',1.0,(sx*1.2,.2,1.4)) for sx in(-1,1)]
    def u(t,k):
        W.rot(.6*t); W.at(.6*t+1,.314)
        for i,(n,p) in enumerate(P.items()):
            x,y=p.root.location.x,p.root.location.y; e=ss(t,.05+.07*i,.45+.07*i); a0=pi/2 if x<0 else -pi/2; put(p,x,y,a0*(1-.50*e)); p.stand(); p.live(t,(0,0),.08,blink=False,k=.3,yaw=(-.45 if x<0 else .45)*e,pitch=.03); rest(p); n=='ho' and smirk_(p,1.0); n=='em' and p.sw(t); p.solve()
        kr.stand(); kr.live(t,(0,-.4),.2,pitch=.25,blink=False); rest(kr); kr.solve(); up(c,mix((0,-3.15,1.80),(0,-2.65,1.68),glide(k)),mix((0,0,1.32),(0,.2,1.40),k),t,.006,.03-.05*k)
    return u
def krset(k=.5,**kw): H=casino(k); table(); W=Wheel(); kr=KR(**kw); put(kr,0,2.22,0); return H,W,kr
@shot
def s_croup():   # от белых перчаток вверх к шляпе
    H,W,kr=krset(.6); A_(22,-.7,.7,2.2,.4,'#ffe0b8',(0,2.2,1.3)); light('AREA',(0,3.6,2.3),60,'#ff2412',.7,(0,2.2,1.7)); c=Cam(42)
    def u(t,k): W.orbit(t,.7,-4); kr.stand(); kr.live(t,(0,-.8),.75,blink=False,k=.2,pitch=.42); rest(kr); kr.solve(); g=ss(k,.0,1); up(c,mix((.30,.55,1.25),(.0,.75,1.50),g),mix((0,2.0,1.0),(0,2.1,1.72),g),t,.004,.05*(1-g))
    return u
@shot
def s_noface():   # поднимает голову: под шляпой пусто, загораются глаза
    H,W,kr=krset(.45); W.rot(.3); w=emat('#fff3d6',.02).copy(); [setm(o,w) for o in whites(kr)]; EM=w.node_tree.nodes['EM'].inputs[1]; A_(10,-.7,.7,2.2,.4,'#ffe0b8',(0,2.2,1.3)); light('AREA',(0,3.6,2.3),90,'#ff2412',.7,(0,2.2,1.7)); c=Cam(58)
    def u(t,k): e=ss(t,.05,.42); g=ss(t,.42,.50)*(1-.7*(.53<t<.58)); EM.default_value=.02+6*g; hide_pup(kr,g<.3); kr.stand(); kr.live(t,(0,0),.0,blink=False,k=.1,pitch=.42*(1-e)-.02); rest(kr); kr.solve(); up(c,mix((.0,.72,1.50),(.0,1.08,1.66),glide(k)),mix((0,2.1,1.72),(0,2.1,1.73),k),t,.003,-.03*k)
    return u
def hide_pup(p,h): [setattr(o,'hide_render',bool(h)) for e in p.eyes for o in grp(e[1])]; [setattr(o,'hide_render',bool(h)) for o in whites(p)] if 0 else None
@shot
def s_recall():   # решаешься: взгляд твёрдый
    H=myset(.55); me=HE(); meseat(me); D_=sweaty(me); A_(24,.8,-1.0,2.2,.4,'#ffe2ba',(0,-2.1,1.6)); light('AREA',(-1.2,-2.8,1.9),36,'#ff3a1c',.5,(0,-2.1,1.6)); c=Cam(54)
    def u(t,k): z=ss(t,.55,.95); drip(D_,t); me.stand(); me.live(t,(.0,-.35*(1-z)),.02+.12*z,brow=.9*(1-z)-.3*z,anger=.7*z,k=.2,pitch=.12*(1-z)); me.face(smile=mix(-1,-.2,z)); me.solve(); up(c,mix((.22,-.75,1.52),(.02,-1.15,1.60),glide(k)),(0,-2.12,1.61),t,.003,.05-.05*k)
    return u
@shot
def s_put():   # монета зависла над красным… и бьёт по чёрному
    H=casino(.85,ch=False); table(); me=HE(hands=('relax','hold')); meseat(me,-2.28); q=coing(.052); A_(26,-.5,-2.5,2.3,.5,'#ffe6c8',(0,-1.3,.9)); c=Cam(34); X=.72
    def u(t,k): e=ss(t,.42,X-.08); d=ei(t,X-.10,X); p=mix(RED_,BLK_,e)+V((0,-.02,.26*(1-d)+.02*(1-d)*math.sin(t*20))); w=ss(t,X+.12,1.25); q.location=(p.x,p.y,max(TZ+.002,p.z)); me.stand(); me.live(t,(0,-.7),.1,lean=.38,pitch=.1); wh(me,1,p+V((0,-.05,.13))+V((-.05,-.25,.22))*w); me.L=V((-.26,-.2,.9)); me.solve(); up(c,mix((-.30,-.02,1.85),(.18,-.28,1.50),glide(k)),mix((-.15,-1.35,.95),(.34,-1.30,.90),ss(t,.35,X+.1)),t,.004,.10-.12*k+shk(t,X,.04,80,9))
    return u
# ================================================================ ДВАДЦАТЬ ШЕСТОЙ
@shot
def s_jump():   # шарик скачет по ячейкам, замедленно
    W,K=wheelset(1.1,.7); c=Cam(48); C_=V(WC)
    def u(t,k): W.rot(.5*t); a=-.9-1.35*t; q=(t*2.6)%1; W.at(a,.36-.03*math.sin(t*5),.05+.20*4*q*(1-q)*(1-.35*k)); b=C_+V(W.b.location); up(c,C_+V((.62*math.cos(a+.25),.80*math.sin(a+.25)-.20,.30)),mix(b,C_+V((.32*math.cos(a),.32*math.sin(a),.06)),.55),t,.003,.10-.12*k)
    return u
def hop(n,a1,cam,lens=60,red=0,k_=1.1,T=.10,out=.30,roll=0,dst=(.10,-.04,.16)):   # упал в ячейку и выпрыгнул
    W,K=wheelset(k_,red); c=Cam(lens); C_=V(WC)
    def u(t,k):
        W.rot(a1-W.th(n)+.35*(t-T)); b=V((.314*math.cos(a1+.35*(t-T)),.314*math.sin(a1+.35*(t-T)),.031)); q=t-T
        if q<0: v=b+V((-.10,.06,.22))*(-q/T)+V((0,0,.02))*(-q/T)
        elif t<out: v=b+V((0,0,.012*abs(math.sin(q*26))*math.exp(-q*8)))
        else: j=t-out; v=b+V(dst)*j*2.2+V((0,0,1.15*j-2.6*j*j)) if j<.44 else b+V(dst)*.97+V((0,0,.003))+V((dst[0],dst[1],0))*(j-.44)
        W.b.location=v; g=mix(b,v,.30); up(c,C_+V(cam)*(1-.12*glide(k)),C_+g,t,.002,roll+.04*k)
    return u
@shot
def s_red1(): return hop(27,-pi/2,(.06,-.80,.42),52,1.6,.9,roll=.08)
@shot
def s_blkh(): return hop(6,-pi/2+.1,(-.30,-.74,.38),54,0,1.1,roll=-.10,dst=(-.10,.02,.16))
@shot
def s_red2():   # замер в красной… качается на перегородке
    W,K=wheelset(.9,1.8); c=Cam(66); C_=V(WC); n=36; a1=-pi/2; L=T1_['red2']-T_['red2']
    def u(t,k): w=.30; W.rot(a1-W.th(n)+w*(t-.1)); a=a1+w*(t-.1); da=2*pi/37; j=ss(t,.12,.5); s_=.42*math.sin(t*9)*j; z=.031+.022*j; a2=a+da*(.5*ss(t,.55,L)+.10*s_); W.at(a2,.314,z+.030*ss(t,.45,L)+.05*max(0,1-t/.10)); b=V((.314*math.cos(a),.314*math.sin(a),.04)); up(c,C_+mix((.10,-.80,.36),(.03,-.62,.24),glide(k)),C_+b,t,.002,.06-.10*k)
    return u
@shot
def s_b26():   # падает в чёрную 13
    W,K=wheelset(1.25); c=Cam(58); C_=V(WC); n=13; a1=-pi/2; T=.34
    def u(t,k): w=.30; W.rot(a1-W.th(n)+w*(t-T)); a=a1+w*(t-T); da=2*pi/37; e=ss(t,0,T); h=.075*math.sin(e*pi)*(t<T)+(.012*abs(math.sin((t-T)*24))*math.exp(-(t-T)*9) if t>=T else 0); W.at(a+da*.5*(1-e),.314,.031+.022*(1-e)+h); b=V((.314*math.cos(a),.314*math.sin(a),.04)); z=eo(t,T,T+.5); up(c,C_+mix((.02,-.60,.24),(.0,-.76,.52),z),C_+b+V((0,.05*z,0)),t,.002,-.04+shk(t,T,.05,80,8))
    return u
@shot
def s_b26b():   # табло «26», зал немеет
    H=casino(1.1); table(); W=Wheel(); P=villains(('ho','jr','em','ax')); tight(P); me=HE(); meseat(me); kr=KR(); glint(kr,3); put(kr,0,2.25,0); c=Cam(25); A_(40,.8,-3.2,2.8,.6,'#ffe2ba',(0,-1.0,1.4))
    def u(t,k):
        W.rot(.5*t); W.at(.5*t-pi/2,.314)
        for n,p in P.items(): p.stand(); p.live(t,(0,-.2),0,blink=False,k=.3); rest(p); n=='ho' and smirk_(p,.1); n=='em' and p.sw(t); p.solve()
        kr.stand(); kr.live(t,(0,0),.05,blink=False,k=.2); rest(kr); kr.solve(); j=ss(t,.10,.32); me.stand(); me.live(t,(0,0),0,brow=1,blink=False,lean=-.05*j); me.L=mix(V((-.26,-.2,.9)),V((-.34,-.06,1.56)),j); me.R=mix(V((.26,-.2,.9)),V((.34,-.06,1.56)),j); me.solve(); up(c,mix((.35,-3.75,2.05),(.0,-3.4,1.80),glide(k)),mix((0,0,1.42),(0,.4,1.55),k),t,.006,-.05+.05*k)
    return u
@shot
def s_win():   # золотой дождь, прыгаешь от радости
    H=myset(1.15); me=HE(hands=('fist','fist')); meseat(me); G=[group(coing(.034))]; A_(30,.6,-.6,2.4,.5,'#ffe8c0',(0,-2.1,1.5)); r=random.Random(5); I=[(ginst(G[0],(0,0,-9)),r.uniform(-.75,.75),r.uniform(-2.9,-1.2),r.uniform(0,1),r.uniform(1.4,2.2),r.uniform(5,14),r.uniform(0,6)) for _ in range(90)]; c=Cam(34)
    def u(t,k):
        for o,x,y,p0,v,w,a in I: q=(p0+t*v*.62)%1; o.location=(x,y,2.9-2.7*q); o.rotation_euler=(w*t+a,w*.7*t,a)
        j=.13*(math.sin(t*7.5)**2); put(me,0,-2.12,pi,j); me.stand(); me.live(t,(0,.1),.02,brow=.8,blink=False,pitch=-.08); me.face(smile=1,open=.85); a=.05*math.sin(t*15); me.L=V((-.30,-.12,1.66+a)); me.R=V((.30,-.12,1.66-a)); me.eh=[V((-1,.1,-.2)),V((1,.1,-.2))]; me.solve(); up(c,mix((.25,-.35,1.25),(-.05,-.62,1.45),glide(k)),(0,-2.1,1.62),t,.006,.06-.10*k)
    return u
# ================================================================ РАСПЛАТА
VSIT=.30
@shot
def s_stand():   # поднимаются все разом
    H=casino(.62); table(); W=Wheel(); W.rot(.2); W.at(-pi/2+.05,.314); P=villains(); tight(P); kr=KR(); glint(kr,3); put(kr,0,2.25,0); c=Cam(24); A_(46,0,-2.6,2.9,.8,'#ffe0b8',(0,.4,1.4)); [light('AREA',(sx*2.3,.6,2.5),70,'#ff2412',1.0,(sx*1.2,.2,1.4)) for sx in(-1,1)]; Z={n:p.root.scale.x for n,p in P.items()}
    def u(t,k):
        for i,(n,p) in enumerate(P.items()): x,y=p.root.location.x,p.root.location.y; e=ss(t,.10+.05*i,.62+.05*i); put(p,x,y,(pi/2 if x<0 else -pi/2)*.62,-.42*(1-e)); p.stand(); p.live(t,(0,0),.10,blink=False,k=.2,yaw=(-.25 if x<0 else .25)); rest(p); n=='ho' and smirk_(p,.9); n=='em' and p.sw(t); p.solve()
        kr.stand(); kr.live(t,(0,0),.05,blink=False,k=.2); rest(kr); kr.solve(); up(c,mix((0,-3.0,1.42),(0,-2.55,1.24),glide(k)),mix((0,0,1.25),(0,.2,1.48),ss(k)),t,.005,-.04+.05*k)
    return u
@shot
def s_clap():   # хлопают в такт, медленно
    H=casino(.62); table(); P=villains(('ho','ax','jr','em')); c=Cam(30); A_(46,0,-1.0,2.6,.7,'#ffe0b8',(0,2.2,1.4)); [light('AREA',(sx*1.9,3.0,2.3),70,'#ff2412',.8,(sx*.6,2.2,1.4)) for sx in(-1,1)]; XY=dict(ho=(-.42,.10,.10),ax=(-.78,.85,.15),jr=(.40,.05,-.10),em=(.80,.80,-.15))
    for n,p in P.items(): put(p,XY[n][0],XY[n][1]+2.15,XY[n][2])
    def u(t,k):
        s=abs(math.sin((t-.02)*pi/.40)) if t>.02 else 0
        for n,p in P.items(): p.stand(); p.live(t,(0,0),.08,blink=False,k=.2,pitch=.02+.03*(1-s)); g=.045+.29*s; p.L=V((-g,-.38,1.15+.05*s)); p.R=V((g,-.38,1.17+.05*s)); p.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; n=='ho' and smirk_(p,1.1); n=='em' and p.sw(t); p.solve()
        up(c,mix((0,-.40,1.62),(0,.0,1.66),glide(k)),(0,2.25,1.52),t,.005,.03-.05*k)
    return u
@shot
def s_hatoff():   # шляпа поднимается вместе с тенью
    H,W,kr=krset(.5,hands=('open','hold')); W.rot(.3); glint(kr,3); hg=kr.hat; A_(12,-.7,.7,2.2,.4,'#ffe0b8',(0,2.2,1.5)); light('AREA',(0,3.6,2.3),70,'#ff2412',.7,(0,2.2,1.7)); c=Cam(46); h0=V(hg.location); r0=V(hg.rotation_euler); S=light('SPOT',(0,.9,3.0),0,'#fff0d8',.1,(0,2.2,1.7),24,.5)
    def u(t,k): r=ss(t,.10,.62); e=ss(t,.70,1.55); hg.location=h0+V((.10*e,-.05*e,.30*e)); hg.rotation_euler=(r0.x,.35*e,0); kr.stand(); kr.live(t,(0,-.1),.1+.5*e,blink=False,k=.2,pitch=.10*(1-r)+.05*e); rest(kr); ho=V((.235,-.03,1.655)); kr.R=mix(V((.20,-.30,1.0)),ho,r)+V((.10,-.04,.27))*e; kr.eh=[V((-1,.3,-.3)),V((1,.1,-.1))]; kr.solve(); S.data.energy=60*e; up(c,mix((-.05,.55,1.62),(.02,.92,1.74),glide(k)),mix((.02,2.1,1.70),(.03,2.1,1.86),k),t,.003,.03-.04*k)
    return u
def manset(k=.8,**kw): H,W,m=krset(k,dark=False,hat=False,**kw); return H,W,m
@shot
def s_man():   # под шляпой — уставший обычный человек
    H,W,m=manset(.75,hands=('open','hold')); W.rot(.3); hb=empty((0,0,0)); I=type('Q',(),{})(); g=empty((0,0,0),hb); q=type('P',(),dict(head=g,I=lambda s,o,k=1:ink(o,.006*k)))(); fed(q,'#15131a','#b01c20'); A_(24,-.7,.7,2.2,.4,'#ffecd0',(0,2.2,1.6)); c=Cam(54)
    def u(t,k): e=ss(t,.30,.85); m.stand(); m.live(t,(0,-.30*(1-e)),.62-.40*e if t<1.2 else .22,brow=.4,blink=t>1.0,k=.4,pitch=.16*(1-e)); m.face(smile=-.3); rest(m); m.R=mix(V((.30,-.20,1.5)),V((.16,-.30,1.12)),ss(t,.0,.6)); m.solve(); p=m.body.matrix_world; bpy.context.view_layer.update(); w=m.root.matrix_world@m.R; hb.location=w+V((-.20,-.03,-.36)); hb.rotation_euler=(.25,.0,0); up(c,mix((-.16,.70,1.62),(.0,.98,1.68),glide(k)),mix((0,2.1,1.66),(0,2.1,1.70),k),t,.003,-.04+.04*k)
    return u
@shot
def s_smile():   # «Наконец-то»: слеза и улыбка
    H,W,m=manset(.85); W.rot(.3); TR=tears(m,2) if 0 else None; d=IK(sph(.011,(0,0,0),mat('#dff2ff',rough=.05,spec=1,alpha=.8),m.head,(1,.7,1.5),10),.0015); A_(26,.6,.6,2.2,.4,'#ffecd0',(0,2.2,1.6)); c=Cam(66); m.p_=0
    def u(t,k): z=ss(t,.85,1.25); m.stand(); m.live(t,(0,.0),.16+.12*z,brow=.7,blink=False,k=.3,pitch=-.03); m.face(smile=.2+1.1*z,open=(.10+.18*abs(math.sin(t*14))) if .12<t<.85 else 0); rest(m); m.solve(); zz=.20-.09*ss(t,.3,1.7); d.location=(.062,m.front(zz,.062)-.005,zz); d.hide_render=t<.3; up(c,mix((.10,.92,1.70),(.0,1.12,1.70),glide(k)),(0,2.1,1.70),t,.003,.03-.03*k)
    return u
@shot
def s_hatdn():   # белые руки опускают шляпу на тебя
    H=myset(.8); me=HE(); meseat(me); m=KR(dark=False,hat=False,hands=('hold','hold')); put(m,0,-2.62,pi); hb=empty((0,0,0)); q=type('P',(),dict(head=hb,I=lambda s,o,k=1:ink(o,.006*k)))(); fed(q,'#15131a','#b01c20'); A_(26,.7,-.8,2.2,.4,'#ffe2ba',(0,-2.1,1.6)); c=Cam(46)
    def u(t,k): e=ss(t,.08,.92); me.stand(); me.live(t,(0,.45*(1-.4*e)),-.05,brow=1,blink=False,k=.2,pitch=-.06*(1-e)); me.face(smile=-1,open=.3); me.solve(); bpy.context.view_layer.update(); H0=me.head.matrix_world.translation; hb.location=H0+V((0,0,.62*(1-e)+.004)); hb.rotation_euler=(0,0,pi); m.stand(); m.live(t,(0,-.5),.1,k=.2,pitch=.1); m.face(smile=.8); wh(m,0,hb.location+V((.27,-.02,.36))); wh(m,1,hb.location+V((-.27,-.02,.36))); m.eh=[V((-1,.1,-.1)),V((1,.1,-.1))]; m.solve(); up(c,mix((.10,-.62,1.66),(.0,-.92,1.66),glide(k)),mix((0,-2.1,1.80),(0,-2.1,1.66),e),t,.003,.03-.03*k)
    return u
@shot
def s_shade():   # тень стекает с полей, глаза загораются
    H=myset(.7); me=HEK(False); meseat(me); md=HEK(True); meseat(md); w=emat('#fff3d6',.02).copy(); [setm(o,w) for o in whites(md)]; EM=w.node_tree.nodes['EM'].inputs[1]; K=A_(26,.7,-.8,2.2,.4,'#ffe2ba',(0,-2.1,1.6)); R=light('AREA',(0,-3.5,2.2),0,'#ff2412',.7,(0,-2.1,1.7)); c=Cam(54); X=.42
    def u(t,k):
        d=ss(t,.02,X); H.dim(1-.80*d); K.data.energy=26*(1-.98*d); R.data.energy=80*d; on=t>=X; [setattr(o,'hide_render',on) for o in grp(me.root) if o.type!='LIGHT']; [setattr(o,'hide_render',not on) for o in grp(md.root) if o.type!='LIGHT']; g=ss(t,X+.12,X+.22); EM.default_value=.02+6*g
        for p in(me,md): p.stand(); p.live(t,(0,0),-.03 if p is me else .02,brow=1 if p is me else 0,blink=False,k=.1,pitch=.14*d); p.solve()
        me.face(smile=-1,open=.0 if on else .25); on and hide_mouth(md,g<.2); on or [setattr(o,'hide_render',True) for o in(me.mouth,)]; on and hide_mouth(me,True,True); up(c,mix((.0,-.92,1.64),(.0,-1.12,1.62),glide(k)),(0,-2.1,1.66),t,.003,.02*k)
    return u
def hide_mouth(p,noeye,allm=False):
    for o in(p.mop,p.teeth,p.mouth): o.hide_render=True
    if not allm: hide_pup(p,noeye)
@shot
def s_hands():   # руки сами тянутся к шарику
    W,K=wheelset(1.0,.6); me=HE(hands=('hold','hold')); gloves(me,WHT); put(me,.30,2.24,0); W.rot(.4); hb=W.b; hb.parent=None; c=Cam(44); P0=V((.56,1.58,TZ+.026)); A_(22,-.3,.7,2.1,.35,'#ffe6c4',(.5,1.7,1.0))
    def u(t,k): W.rot(.4+.25*t); e=ss(t,.10,.72); l=ss(t,.88,1.65); j=.006*math.sin(t*41)*(1-l); hb.location=P0+V((-.10,.03,.32))*l; hb.scale=(1.25,)*3; me.stand(); me.live(t,(0,-.8),0,lean=.34,k=.3); h=mix(P0+V((.10,.26,.34)),P0+V((.01,.05,.115)),e)+V((-.10,.06,.24))*l+V((j,0,j)); wh(me,1,h); wh(me,0,mix(V((-.05,1.95,1.22)),V((.24,1.72,1.10)),e)+V((j,j,0))); me.eh=[V((-1,.3,.1)),V((1,.3,.1))]; me.solve(); up(c,mix((.38,.42,1.86),(.40,.60,1.52),glide(k)),mix((.46,1.66,1.02),(.42,1.75,1.14),k),t,.003,-.06+.06*k)
    return u
@shot
def s_now():   # ты за столом вместо крупье; прежний уходит в дверь света
    H,W,kr=krset(.55); hide(kr.root,1); me=HEK(True); glint(me,3.6); put(me,0,2.22,0); m=KR(dark=False,hat=False); A_(22,-.7,.6,2.3,.4,'#ffe2ba',(0,2.2,1.4)); light('AREA',(0,3.7,2.4),70,'#ff2412',.7,(0,2.2,1.7)); c=Cam(36); D_=plane(1.0,2.5,(-1.62,5.0,1.25),emat('#fff2d0',5)); light('AREA',(-1.95,4.6,1.4),70,'#fff0d0',.8,(-1.6,2.5,1.0))
    def u(t,k): put(m,-.85-.30*t,3.1+.85*t,pi+.33); b=m.walk(t*1.9,.16); m.live(t,(0,0),0,dz=b); m.solve(); W.rot(1.6*t); e=ss(t,.15,.55); a=2.0-2.3*e; W.at(a-(7*(t-.55) if t>.55 else 0),.60,.092); me.stand(); me.live(t,(0,mix(-.6,0,ss(t,.8,1.2))),.05,blink=False,k=.2,pitch=.16*(1-ss(t,.8,1.2)),lean=.10*(1-ss(t,.8,1.2))); rest(me); wh(me,1,mix(V(WC)+V((.60*math.cos(a),.60*math.sin(a),.22)),V((.34,1.86,1.02)),ss(t,.55,.95))); me.solve(); hide_mouth(me,False); up(c,mix((.55,-.95,1.62),(.12,-.45,1.50),glide(k)),mix((-.32,1.9,1.32),(-.16,2.0,1.42),k),t,.004,.05-.05*k)
    return u
@shot
def s_last():   # колбы за спиной полны, пустая загорается: «ТЫ»
    row,x1,LT,wn,mm=rouset(None,'pl_ty',gl=False); row.location=(x1,.75,0); [setattr(l.data,'energy',l.data.energy*.30) for l in LT]; E=[l.data.energy for l in LT]; g=table(); g.location=(0,-2.75,0); g.rotation_euler=(0,0,0); W=Wheel((0,-1.70,TZ)); me=HEK(True); w=emat('#fff3d6',4).copy(); [setm(o,w) for o in whites(me)]; EM=w.node_tree.nodes['EM'].inputs[1]; put(me,0,-.62,0); K=A_(16,-.6,-2.6,2.2,.4,'#ffe2ba',(0,-.7,1.3)); WL=light('AREA',(0,-2.0,2.6),26,'#ffe2ba',.5,(0,-1.7,.9)); c=Cam(30); X=1.55; em=[m.node_tree.nodes['EM'].inputs[1] for m in mm]; e0=[e.default_value*.45 for e in em]; Y=2.75; IN=light('POINT',(0,.75,2.1),0,'#ff4a30',.2)
    def u(t,k):
        W.orbit(t,1.3,-6.5+1.1*t); on=0 if t<X else (1 if t<X+.08 or t>X+.18 else .1); wn.node_tree.nodes['EM'].inputs[1].default_value=.03+8*on; IN.data.energy=95*on; off=ss(t,Y,Y+.06)
        for l,e in zip(LT,E): l.data.energy=e*(1-.45*on)*(1-off)
        [setattr(a,'default_value',v*(1-off)) for a,v in zip(em,e0)]; K.data.energy=16*(1-off); WL.data.energy=26*(1-off); r=ss(t,.55,1.15); s_=ss(t,X+.25,X+.60); me.stand(); me.live(t,(0,-.75*(1-r)),.05,blink=False,k=.15,pitch=.34*(1-r)-.02*r,roll=.10*s_); rest(me); me.L=V((-.24,-.32,.92)); me.R=mix(V((.24,-.32,.92)),V((.17,-.62,1.20)),s_); me.eh=[V((-1,.3,-.3)),V((1,.2,-.5))]; me.solve(); hide_mouth(me,False); EM.default_value=4+3*off; z=glide(k); up(c,mix((0,-2.70,1.22),(0,-3.55,1.74),ss(t,0,1.5))+V((0,.50*ss(t,1.7,3.6),0)),mix((0,-1.4,1.05),(0,-.2,1.78),ss(t,0,1.4)),t,.004,.05*(1-z))
    return u
