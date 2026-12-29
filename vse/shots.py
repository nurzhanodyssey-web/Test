# Планы серии «Сбежали все»
from vk import *
from meta import M as ML, ph, RS, BLINK, FLK
T0={a:b for a,b,c in ML}; DUR={a:c-b for a,b,c in ML}
_shot=shot
import puppet as _pp
_PP=set()
def spk():
    for p in _PP:
        if p._spk: [setattr(o,'hide_render',True) for e in p.eyes for o in e[1].children if abs(o.location.x)>1e-5]
if not hasattr(_pp.Puppet,'_look0'):   # блик зрачка прячется под опущенным веком
    _pp.Puppet._look0=_pp.Puppet.look
    def _look(p,x=0,y=0,lid=.0,low=0,brow=0,anger=0):
        p._look0(x,y,lid,low,brow,anger); h=.55-1.35*lid<.12+.6*y; p._spk=h; _PP.add(p)
        for e in p.eyes: [setattr(o,'hide_render',h) for o in e[1].children if abs(o.location.x)>1e-5]
    _pp.Puppet.look=_look
def shot(f):
    def g():
        CEIL.clear(); NOFL[0]=0; _PP.clear(); u0=f()
        def u(t,k): u0(t,k); spk()
        return u
    g.__name__=f.__name__; return _shot(g)
P_=lambda n,s,e=0,m=0: ph(s,e,m)-T0[n]   # время фразы внутри плана
B_=lambda n,k: round(BLINK[k]*60)/60-T0[n]-1e-4   # миг, когда глаза закрыты
def cam2(c,a,b,ta,tb,q,roll=0,sh=0,**k): z=V((0,0,sh)); c.look(V(a).lerp(V(b),q)+z,V(ta).lerp(V(tb),q)+z,roll,**k); return V(a).lerp(V(b),q)+z
def rimset(k=1,c='#8fa8ff',at=(0,2.4,3.4),tg=(0,0,1.1),s=1.6): return light('AREA',at,130*k,c,s,tg)
def hand_(t,a=.012,f=1.0): return V((a*nz(t*1.6*f,1),a*nz(t*1.4*f,2),a*nz(t*1.5*f,3)))   # живая рука с телефоном
def crew(P): return {k:RUL(k) for k in P}
def setcrew(C,P,t,cam,arm=0,sm=0,hk=.62,**q):   # расставить, повернуть глаза к камере
    for k,p in C.items():
        x,y,yw=P[k][:3]; warp(p,x,y,yw); a=arm*(P[k][3] if len(P[k])>3 else 1)
        if a: reach(p,a); step_(p,a)
        else: side_(p); p.stand()
        mood(p,(sm if k=='DO' else 0)); at(p,t,cam,hk,.12,blink=False,lid=.03,brow=.25 if k!='DO' else .6,lean=.16*a,**q)
QS=[0]
# ================================================================ 1. КРЮЧОК: видео, которое ты смотришь
GP=dict(NA=(-.38,-.05,.10),DO=(.36,.0,-.08),PA=(-.02,.62,0),AN=(-.52,1.05,.10),TI=(.58,1.05,-.12),MU=(.08,1.62,0),QI=(-.62,2.35,.1))
GP2=dict(NA=(-.36,-1.25,.12),DO=(.30,-1.35,-.08),PA=(-.10,-.55,0,.7),AN=(-.55,-.35,.14,.8),TI=(.55,-.45,-.16),MU=(.10,.25,0,.9),QI=(-.52,.95,.1,0))
GP3=dict(DO=(.12,-2.28,-.10,0),NA=(-.40,-2.02,.24,1),PA=(-.36,-1.35,.1,0),AN=(.52,-1.35,-.2,0),TI=(.50,-1.80,-.24,1),MU=(.02,-1.15,0,.6),QI=(-.60,-.4,.1,0))
def flashlit(k=1,at=(.10,-3.3,2.1)):   # вспышка телефона + холодный коридор
    a=light('AREA',at,62*k,'#f4f6ff',.16,(0,.6,1.0)); b=light('AREA',(0,4.6,2.3),60*k,'#7a5cff',1.2,(0,1,1.2)); c=light('AREA',(0,1.2,2.5),20*k,'#ff5a3a',.8,(0,1.0,0)); return a,b,c
@shot
def s_h1():   # все семеро смотрят в твой телефон
    hall(9,1.9,2.65,-3.9,'win',pics=True); C=crew(GP); L=flashlit(); c=Cam(33)
    def u(t,k): q=glide(k); p=cam2(c,(.03,-2.95,2.02),(-.02,-2.62,1.95),(0,.35,1.10),(0,.35,1.14),q,.012*nz(t*1.5,9)); c.o.location+=hand_(t,.014); setcrew(C,GP,.3,p,sm=.85)
    return u
@shot
def s_h2():   # проезд вдоль лиц: глаза идут за тобой
    hall(9,1.9,2.65,-3.9,'win',pics=False); O=('NA','PA','DO','TI','AN','MU'); P={k:(.44+.03*(i%2),-1.7+.80*i,-1.05) for i,k in enumerate(O)}; P['QI']=(-.55,4.1,.3); C=crew(P); c=Cam(30); l=light('AREA',(-.6,-2.2,1.9),24,'#f4f6ff',.18,(.4,-1.0,1.4)); light('AREA',(0,4.6,2.3),70,'#7a5cff',1.2,(0,0,1.2)); light('AREA',(-.75,1.4,2.45),26,'#ff5a3a',1.2,(.4,1.2,1.0))
    def u(t,k): q=glide(k); p=cam2(c,(-.52,-2.55,1.56),(-.52,.55,1.60),(.55,-1.30,1.40),(.46,1.80,1.50),q,-.02); c.o.location+=hand_(t,.010); l.location=p+V((-.05,-.05,.16)); aimL(l,(.45,p.y+1.0,1.45)); setcrew(C,P,.3,p,sm=.85,hk=.45)
    return u
@shot
def s_h3():   # моргнул — ближе; моргнул — у самого лица
    hall(9,1.9,2.65,-3.9,'win',pics=True); C=crew(GP); L=flashlit(); c=Cam(33); b1,b2=B_('h3','h1'),B_('h3','h2')
    def u(t,k):
        s=(t>=b1)+(t>=b2); a=((.0,-2.62,1.95),(.0,-2.95,1.90),(.0,-3.05,1.60))[s]; g=((0,.35,1.14),(0,-.6,1.16),(0,-1.9,1.46))[s]; q=t-(0,b1,b2)[s]; p=V(a)+V((0,-.05*q,0))+hand_(t,.014+.006*s); c.look(p,V(g)+hand_(t+5,.02),.02*nz(t*1.4,4)); L[0].location=(.10,-3.35,2.1); L[0].data.energy=(62,48,17)[s]; setcrew(C,(GP,GP2,GP3)[s],.3,p,arm=(0,1,1)[s],sm=(.85,.95,1)[s],hk=(.62,.6,.7)[s])
    return u
# ================================================================ ЛЕНТА В КРОВАТИ
def inbed(p,x=0,y=.62,z=.42,a=-.95):   # полулёжа, голова к изголовью
    p.root.location=(x,y-.62,z-.42); p.root.rotation_euler=(a,0,0); p.root.location=V((x,y,z))-Matrix.Rotation(a,3,'X')@V((0,.10,.70)); [setattr(q,'hide_render',True) for A,B,ft in p.legs for o in(A,B,ft) for q in grp(o)]
class Bedtime:   # спальня, ты с телефоном
    def __init__(s,light_=1):
        bedr(False); bed2((.35,.86,0)); s.y=YOU(hands=('hold','hold')); inbed(s.y,.35,1.02,.66,-1.00); pillw((.35,1.62,.74),.70,tilt=.95); s.Q=quilt(1.52,1.75,(.35,.20,.60),amp=.035,bump=lambda x,y:.10*math.exp(-((x-.02)/.26)**2)*(1 if y<.75 else .6)-.42*max(0,abs(x)-.62)/.14); nstand((-.62,1.50,0)); alarm_((-.62,1.44,.48),.12,1.0); lampT((-.48,1.60,.48),0)
        s.P=Phn('ph_feed',s.y.body,(0,-.44,1.13),(-.42,0,pi),2.6,1.15); s.L=light('AREA',(0,-.42,1.12),2.6*light_,'#a8c8ff',.12,None,parent=s.y.body); s.L.rotation_euler=(pi*.5+.95,0,0); [pic(n,(x,1.86,z),0,.26) for n,x,z in(('me_nb',.10,2.02),('me_dm',.52,2.06),('me_tm',.94,2.02),('me_dg',1.36,2.05))]
        light('AREA',(-.62,1.2,1.7),30,'#8a86ff',.9,(.4,-.6,.4)); light('AREA',(1.5,-2.2,2.3),36,'#6a78d8',1.6,(.3,.8,.7)); light('AREA',(.5,.9,2.5),14,'#8f9cff',.8,(.4,1.9,1.9))
    def pose(s,t,look=(0,-.55),lid=.18,sw=()):
        y=s.y; f=0
        for a in sw: f+=math.sin(cl((t-a)/.22)*pi)
        y.L=V((-.070,-.405,.995)); y.R=V((.070,-.415,.985+.085*f)); y.eh=[V((-.8,.2,-.7)),V((.8,.2,-.7))]; y.live(t,look,lid,k=.35,pitch=.22,brow=.1); y.face(smile=-.05,w=.75)
@shot
def s_bed1():   # три часа ночи, лицо светится
    b=Bedtime(); c=Cam(30)
    def u(t,k): q=glide(k); b.pose(t,(.0,-.6),.20,(.35,.95,1.45)); cam2(c,(-.42,-.62,1.62),(-.12,-.02,1.46),(.22,1.35,1.22),(.34,1.42,1.20),q,.03-.03*q)
    return u
@shot
def s_clk():
    box((3,.1,2),(0,.7,1),mat(tex='v_bed',rough=.95),0,uv=.55); nstand((0,.18,0)); alarm_((0,.10,.48),.0,1.0); g=lampT((.155,.24,.48),0); light('AREA',(-.8,-.8,1.3),9,'#8a96ff',.5,(0,.1,.55)); light('AREA',(0,-.22,.55),.9,'#ff4a3a',.14,(0,-.6,.5)); c=Cam(40)
    def u(t,k): q=glide(k); cam2(c,(.10,-.62,.66),(.03,-.40,.58),(0,.05,.545),(0,.05,.54),q,-.05+.03*q)
    return u
@shot
def s_bed2():   # сверху
    b=Bedtime(); CEIL and CEIL[0] and setattr(CEIL[0],'hide_render',True); c=Cam(34)
    def u(t,k): q=glide(k); b.pose(t,(0,-.6),.22,(.15,.50)); c.look(V((.35-.1*q,.45+.15*q,3.35-.65*q)),V((.35,.92+.13*q,.6)),.14-.20*q)
    return u
# ================================================================ РУЛЕТКА
ORD=['q2','st','PAw','ca','DMw','dr','iv','TIw','ne','na','q2','ANw','PAw','ca','DMw','X','q1','dr','ne','st','na','q2']
def lab(w=30,y1=2.0,tint='#5a3036'):
    sky('#120608',.35); FL=mat('#241014',tex='tiles_ch',rough=.12,tint=tint,spec=.6); floor(w,14,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((w,.2,6),(0,y1,3),W,0,uv=.4); [tube([(-w/2,y1-.3,z),(w/2,y1-.3,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
@shot
def s_roul():
    lab(); s=bpy.context.scene; C=caps_cast(); [C.__setitem__(a,seven(b)) for a,b in(('TIw','TI'),('PAw','PA'),('DMw','DO'),('ANw','AN'))]; row=empty((0,0,0)); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; X=ORD.index('X')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else {'DMw':'dm'}.get(k,k.lower()[:2])); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        if k=='X': capE(i*SPc,row,'pl_out',True,emat('#ff2a1c',2.6),MT,3); continue
        g=capsule(i*SPc,k); o=ginst(C[k],(0,0,.17),(0,0,0),.98 if k!='ANw' else .92); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); UL=light('POINT',(0,-.05,.55),0,'#ff2a18',.2)
    T1=RS-.10; x0=-1.6*SPc; x1=-(X*SPc); b=RS
    def pos(t): u=cl(t/T1); return x0+(x1-x0)*(1-(1-u)**2.2)
    for f in range(-2,200): row.location.x=pos(f/60); row.keyframe_insert('location',index=0,frame=f)
    for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=1.1; c=Cam(33); fk=[(b,.12),(b+.05,.7),(b+.10,.08),(b+.15,.45),(b+.19,.0),(b+.25,.0),(b+.28,1.2),(b+.40,.55)]
    puffs=dcloud(7,1.1,4,'#ffd0c0',.35,1.3)
    def u(t,k):
        s.frame_set(int(round(t*60))); s.render.use_motion_blur=t<T1+.05; w=1
        if t>=b:
            for i,(a,q) in enumerate(fk):
                if t>=a: w=q if i<5 or i>=len(fk)-1 else mix(q,fk[i+1][1],cl((t-a)/(fk[i+1][0]-a)))
        al=max(0,t-b-.26); beat=.5+.5*math.sin(al*9)
        for l,e in zip(LT,E): l.data.energy=e*w
        RL.data.energy=(1-min(1,w))*60*(t<b+.28)+(26+40*beat)*(t>=b+.28); UL.data.energy=(10+16*beat)*(t>=b+.26); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        puffs(max(0,t-b-.2) if t>b+.2 else 9,(0,.0,.35)); q=glide(cl(t/b)); z=ss(t,b+.18,b+.95); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(p0,(.06,-3.75,1.62),z); tg=mix((0,0,1.52),(0,0,1.50),z); sh_=shk(t,b+.28,.016,8); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1)+.03*z)
    return u
@shot
def s_r2():   # пятеро: проезд вдоль разбитых капсул
    lab(); row=empty((0,0,0)); R=emat('#ff2a1c',2.4).copy(); MT=METAL('#4a4046',.35); [capE(-2.44+1.22*i,row,'pl_out',True,R,MT,10+i) for i in range(5)]; [box((30,.05,.06),(0,1.86,z),emat('#ff1c14',7),0) for z in(.22,3.35)]; A=[light('POINT',(-2.44+1.22*i,-.05,.5),16,'#ff3020',.2) for i in range(5)]; light('AREA',(-1.5,-4.4,3.6),230,'#ffd0b8',1.6,(-1.0,0,1.2)); light('AREA',(2.0,-4.4,3.6),230,'#ffd0b8',1.6,(1.4,0,1.2)); SW=light('SPOT',(0,-3.4,3.8),900,'#ff3a24',.15,(0,0,1.2),38,.6); c=Cam(30); st=[dcloud(5,1.0,20+i,'#ffc8b8',.30,2.6) for i in(0,2,4)]
    def u(t,k): q=glide(k); cam2(c,(-3.5,-3.0,1.30),(1.9,-3.7,1.95),(-2.1,0,1.45),(1.75,.2,1.58),q,-.05+.05*q); SW.location=(3.0*math.sin(t*5.2),-3.4,3.8); aimL(SW,(2.6*math.sin(t*5.2+.4),0,1.2)); [s(t*.9+.35,(-2.44+2.44*i,-.1,.3)) for i,s in enumerate(st)]
    return u
@shot
def s_r3():   # все: коридор пустых капсул, свет гаснет
    sky('#120608',.35); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#6a3036',spec=.6); floor(7,24,FL,(0,7,0),.5); MT=METAL('#4a4046',.35); N=6; Rs=[emat('#ff2a1c',2.6).copy() for _ in range(N)]; W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); [box((.2,24,6),(s*2.35,7,3),W,0,uv=.4) for s in(-1,1)]; box((7,.2,6),(0,14,3),W,0,uv=.4); CEIL.append(box((7,24,.1),(0,7,3.75),W,0,uv=.4)); LG=[]
    for i in range(N):
        for s in(-1,1): h=empty((s*1.45,i*1.75,0),None,(0,0,-s*(pi/2-.55))); capE(0,h,'pl_out',True,Rs[i],MT,30+i*2+(s>0))
        LG.append(light('AREA',(0,i*1.75-.9,3.3),70,'#ff9a78',.8,(0,i*1.75+.2,.8)))
    K=light('AREA',(0,-3.4,3.4),190,'#ffd0b8',1.2,(0,2,1.0)); c=Cam(28); TV=P_('r3','все.')
    def u(t,k):
        q=glide(k); cam2(c,(0,-.4,1.35),(0,-3.0,2.25),(0,5,1.35),(0,4,1.30),q,.02*math.sin(t*1.5)); K.data.energy=190*(1-.30*ss(t,TV,TV+.1))
        for i,l in enumerate(LG): d=TV+.10+.10*(N-1-i); on=0 if t>=d else 1; l.data.energy=70*on*(.75+.25*math.sin(t*13+i)); Rs[i].node_tree.nodes['EM'].inputs[1].default_value=2.6*on+.45
    return u

# ================================================================ КУХНЯ: МУРАД
@shot
def s_k1():   # в тёмном коридоре загорается кухня, на стене тень огромной чалмы
    NOFL[0]=1
    w=3.0; floor(w,3.4,mat(tex='v_lam',rough=.4,bump=.12),(0,-.5,0),.55); y=1.2; U=mat(tex='v_bed',rough=.95); [box(((w-.92)/2,.1,2.65),(s*(.46+(w-.92)/4),y+.05,1.325),U,0,uv=.55) for s in(-1,1)]; box((.92,.1,.60),(0,y+.05,2.35),U,0,uv=.55); [box((.1,3.4,2.65),(s*(w/2+.05),-.5,1.325),U,0,uv=.55) for s in(-1,1)]; CEIL.append(box((w,3.4,.1),(0,-.5,2.7),mat('#b9c2d6',rough=1),0)); F=mat('#efe8da',rough=.55); [IK(box((.09,.16,2.10),(s*.50,y,1.05),F,.01),.006) for s in(-1,1)]; IK(box((1.09,.16,.09),(0,y,2.08),F,.01),.006)
    floor(3.4,4.2,mat(tex='v_lam',rough=.3,spec=.6,bump=.12),(0,y+2.1,0),.55); H_=mat(tex='v_hall',rough=.95); box((3.6,.1,2.65),(0,y+3.4,1.325),H_,0,uv=.55); box((.1,4.2,2.65),(-1.2,y+2.1,1.325),H_,0,uv=.55); CEIL.append(box((3.6,4.2,.1),(0,y+2.1,2.7),mat('#cfcabb',rough=1),0))
    p=RUL('MU'); p.look(0,0,.1); p.L=V((-.30,-.10,.70)); p.R=V((.46,-.16,1.30)); p.eh[1]=V((1,.2,-.6)); p.solve(); K_=mat('#0a0406',rough=1).copy(); m=mace(p.body,(.46,-.20,1.62),.62)
    for o in grp(p.root):
        if o.type in('MESH','CURVE'): [o.modifiers.remove(q) for q in list(o.modifiers) if q.type=='SOLIDIFY']; [o.data.materials.__setitem__(j,K_) for j in range(len(o.data.materials))]
    g=group(p.root); sh=ginst(g,(-.02,y+3.335,.0)); sh.scale=(1.25,.004,1.25)
    L=light('AREA',(1.3,y+1.2,2.3),0,'#ffa040',.5,(-.1,y+3.4,1.2)); L2=light('AREA',(.4,y+.7,.12),0,'#ff9a3c',.8,(0,-1.0,1.6)); you=YOU(); warp(you,.34,-.62,pi); c=Cam(30); light('AREA',(-1.0,-2.6,2.3),46,'#7a88e8',1.2,(.2,0,1.0)); T_=P_('k1','И на кухне')+.70; pl=light('AREA',(1.2,-.1,2.3),16,'#8a9cff',.5,(.42,-.7,1.4))
    def u(t,k):
        q=glide(k); on=0 if t<T_ else (.7 if t<T_+.05 else .15 if t<T_+.10 else 1); L.data.energy=120*on; L2.data.energy=26*on; you.live(t,(0,.1),.05,k=.4,yaw=.25*ss(t,.2,.6)-.25*ss(t,T_,T_+.2)); side_(you); sh.location.x=.04-.16*q; sh.scale=(1.0+.09*q,.004,1.0+.09*q); cam2(c,(-.36,-2.85,1.66),(-.26,-2.30,1.60),(.05,1.0,1.36),(-.02,2.6,1.36),q,.02)
    return u
class Mur:   # султан за крошечным столом
    def __init__(s,qin=True):
        kitch(); NOFL[0]=0; s.t=rtable((0,-.35,0)); s.p=p=RUL('MU'); p.root.scale=(1.12,)*3; warp(p,0,.36,0); p.sit(.40); stool((0,.36,0),.40); [setattr(q,'hide_render',True) for A,B,ft in p.legs for o in(A,B) for q in grp(o)]; s.b=pend(.0,-.42,2.65,'#c8402c',30,'#ffb060',.62); s.K=light('AREA',(-1.1,-1.9,1.9),42,'#ffbe80',.7,(0,.2,1.2)); light('AREA',(1.5,-.4,2.3),26,'#ff8a40',.7,(0,.4,1.3)); s.m=mug(None,(.16,-.52,.76),(0,0,.12),1.15); s.st=Steam(lambda:V((.16,-.52,.90)),3,.12,.26,'#ffe6c8'); s.mc=mace(None,(-.30,-.38,.86),.72,1.0); s.mc.rotation_euler=(1.35,0,.9)
        if qin: g=seven('QI'); o=ginst(g,(-.34,1.60,.60),(0,0,-.05),.72); o.scale=(.72,.03,.72); light('AREA',(-.5,1.35,2.35),7,'#9ab0ff',.3,(-.4,1.6,1.5))
    def hands(s,a=0): p=s.p; p.L=V((-.30,-.46,.86)); p.R=V((.30,-.46,.86)).lerp(V((.20,-.60,.98)),a); p.eh=[V((-1,.1,-.3)),V((1,.1,-.3))]
@shot
def s_k2():
    m=Mur(); c=Cam(31)
    def u(t,k): q=glide(k); m.hands(); p=cam2(c,(.42,-3.35,1.30),(.08,-2.35,1.30),(0,.2,1.16),(0,.3,1.24),q,.03-.03*q); at(m.p,t,p,.5,.4,brow=.0,anger=.6,lid=.12,blink=t<.6); m.p.grin(0); m.st.u(t)
    return u
@shot
def s_k3():   # твоя кружка: он показывает пальцем и смотрит
    m=Mur(False); [setattr(o,'hide_render',True) for o in grp(m.mc)]; c=Cam(36); T1=P_('k3','твоя')
    def u(t,k):
        q=glide(k); a=ss(t,.15,.55); b=ss(t,T1-.05,T1+.25); m.hands(a); p=cam2(c,(.42,-1.55,1.02),(.24,-1.18,.98),(.12,-.4,.92),(.10,-.3,1.06),q,.04-.04*q); at(m.p,t,V((.16,-.52,.86)).lerp(p,b),.55,.3,lid=.10+.10*(1-b),brow=.9*b,anger=.5*(1-b),blink=False); m.p.grin(.9*b); m.st.u(t)
    return u
# ================================================================ СПАЛЬНЯ: АННА
@shot
def s_a0():   # пятишься: оранжевый коридор позади тебя остаётся, спина к нам, под ногами иней
    NOFL[0]=1
    w=3.0; floor(w,4.4,icemat('ice_f',.10,.5),(0,-1.0,0),.55); y=1.2; CEIL.append(box((w,4.4,.1),(0,-1.0,2.70),mat('#7aa8d0',rough=1),0)); CEIL.append(box((3.6,4.2,.1),(0,y+2.1,2.7),mat('#cfcabb',rough=1),0)); U=icemat('ice_b',.20,.5); [box(((w-.92)/2,.1,2.65),(s*(.46+(w-.92)/4),y+.05,1.325),U,0,uv=.55) for s in(-1,1)]; box((.92,.1,.60),(0,y+.05,2.35),U,0,uv=.55); [box((.1,4.4,2.65),(s*(w/2+.05),-1.0,1.325),U,0,uv=.55) for s in(-1,1)]; F=icemat('ice_s',.35,.7); [IK(box((.09,.16,2.10),(s*.50,y,1.05),F,.01),.006) for s in(-1,1)]; IK(box((1.09,.16,.09),(0,y,2.08),F,.01),.006); [IK(loft([(0,r,r),(-L*.4,r*.7,r*.7),(-L,r*.05,r*.05)],F,None,(x,y-.10,2.04),seg=10),.003) for x,L,r in((-.42,.30,.03),(-.28,.46,.04),(-.10,.24,.03),(.08,.36,.035),(.25,.52,.045),(.41,.28,.03))]
    floor(3.4,4.2,mat(tex='v_lam',rough=.3,spec=.6,bump=.12),(0,y+2.1,0),.55); box((3.6,.1,2.65),(0,y+3.4,1.325),mat(tex='v_hall',rough=.95),0,uv=.55); light('AREA',(.2,y+2.2,2.4),110,'#ff9a3c',.8,(0,y+1.6,0)); you=YOU(hands=('open','open')); c=Cam(31); light('AREA',(-1.2,-2.6,2.3),70,'#dcebff',1.0,(0,-.4,1.1)); light('AREA',(1.3,-1.0,2.4),34,'#a8d0ff',.8,(0,-.2,1.2)); br=Breath(you,.9,.5,.35)
    mu=RUL('MU'); warp(mu,.05,y+2.7,0); mu.look(0,0,.1); 
    def u(t,k):
        q=glide(k); yy=1.15-1.55*k; warp(you,.10,yy,pi); you.walk(-t*2.1,.13,False); trn=ss(t,.75,1.15); you.L=V((-.36,-.30,1.02)); you.R=V((.36,-.30,1.0)); you.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; you.live(t,(0,.0),.02,k=.5,yaw=-1.25*trn,twist=-.35*trn,blink=False,brow=.6,lean=-.03,dz=you.body.location.z); you.face(open=.35,w=.6); at(mu,t,(0,yy,1.4),.5,.2,anger=.5); side_(mu); mu.solve(); cam2(c,(-.35,-2.55,1.60),(-.22,-2.10,1.55),(.05,1.2,1.35),(.06,.2,1.38),q,-.03+.03*q); br.u(t)
    return u
class Cold:
    def __init__(s,qin=True):
        bedr(True); s.g=bed2((-.35,.80,0),0,True); [IK(sph(r,(x,y,.62),icemat('ice_f',.35,.7),None,(1.3,1,.45),18),.006) for x,y,r in((-.62,1.45,.24),(-.05,1.45,.24))]; light('AREA',(-1.4,-1.6,2.4),95,'#a8d8ff',1.0,(0,.6,.9)); light('AREA',(1.4,.4,2.4),60,'#5aa8ff',.8,(0,.8,1.0)); light('AREA',(-.6,1.55,1.9),24,'#e8f6ff',.6,(0,-.5,.8))
        if qin: g,P=ward((1.42,1.30,0),-.62,.95); o=ginst(seven('QI'),(1.42,1.36,.08),(0,0,-.62),.98); light('AREA',(.75,.2,1.7),7,'#cfe6ff',.2,(1.42,1.3,1.5))
@shot
def s_a1():
    C_=Cold(); c=Cam(28)
    def u(t,k): q=glide(k); cam2(c,(.25,-2.9,1.75),(.10,-2.1,1.45),(.15,1.0,1.05),(.10,1.0,1.05),q,.05-.05*q)
    return u
@shot
def s_a2():   # Анна у ледяной кровати, пар, ружьё
    C_=Cold(); p=RUL('AN'); warp(p,.02,-.20,0); m=musket(None,(0,0,0)); br=Breath(p,1.3,.6,.40); c=Cam(33); light('AREA',(.9,-1.7,1.9),22,'#eaf6ff',.5,(0,-.2,1.45))
    def u(t,k):
        q=glide(k); p.R=V((.36,-.34,1.06)); p.eh[1]=V((1,.2,-.4)); p.L=V((-.30,-.12,.72)); m.location=(.39,-.58,.0); m.rotation_euler=(0,.03,0); cp=cam2(c,(-.30,-2.95,1.05),(-.05,-2.35,1.50),(.08,-.2,1.05),(.08,-.2,1.36),q,-.04+.04*q); at(p,t,cp,.5,.4,lid=.26,brow=.3,blink=False,anger=.25); br.u(t+.4)
    return u
@shot
def s_a4():   # между кофе и сном: слева жар, справа мороз
    NOFL[0]=1
    floor(4,5,mat(tex='v_lam',rough=.35,bump=.12),(0,0,0),.55); CEIL.append(box((4,5,.1),(0,-1,2.75),mat('#cfcabb',rough=1),0)); [box((2,.1,2.8),(s,1.35,1.4),m,0,uv=.55) for s,m in((-1,mat(tex='v_kit',rough=.6,tint='#e8a050')),(1,icemat('ice_b',.25,.5)))]; IK(box((.10,.14,2.8),(0,1.28,1.4),mat('#efe8da',rough=.6),.01),.008); you=YOU(hands=('open','open')); mu=RUL('MU'); an=RUL('AN'); warp(mu,-.66,.42,.42); warp(an,.68,.42,-.42); warp(you,0,-.55,0); mg=mug(None,(0,0,0),(0,0,-.5),1.1); st=Steam(lambda:V(mg.location)+V((0,0,.14)),2,.10,.3,'#ffe6c8'); wh_=mk.wh
    light('AREA',(-1.7,-1.5,2.2),75,'#ff9238',.7,(-.4,.1,1.3)); light('AREA',(1.7,-1.5,2.2),85,'#62b4ff',.7,(.4,.1,1.3)); light('AREA',(0,-2.4,1.9),12,'#fff2e0',.6,(0,-.5,1.45)); c=Cam(33); T1,T2=P_('a4','Кофе'),P_('a4','Спать'); br=Breath(an,1.4,.5,.34); m=musket(None,(1.12,.02,0))
    def u(t,k):
        q=glide(k); a=ss(t,T1-.02,T1+.18)*(1-ss(t,T2-.12,T2+.06)); b=ss(t,T2-.06,T2+.14); sl=ss(t,.0,.45)*(1-ss(t,T1,T1+.12))+ss(t,T1+.55,T2-.02)*(1-ss(t,T2,T2+.10))*1.0
        you.L=V((-.34,-.30,1.15)); you.R=V((.34,-.30,1.15)); you.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; you.live(t,(-.8*a+.8*b,.1),.05+.62*sl,k=.4,yaw=-.55*a+.55*b,blink=False,brow=.7*(1-sl),pitch=.16*sl); you.face(open=.5*(1-sl)*max(a,b)+.1,w=.7)
        wh_(mu,1,(-.30,-.24,1.30+.06*a)); mu.eh[1]=V((1,.2,-.6)); at(mu,t,(0,-.55,1.5),.6,.3,anger=.6,lid=.1,blink=False); mu.grin(.0); mg.location=(-.24,-.34,1.24+.06*a+.03*a*math.sin(t*30)*math.exp(-max(0,t-T1)*5)); st.u(t); side_(an); wh_(an,0,(.98,.02,1.0)); at(an,t,(0,-.55,1.5),.6,.3,lid=.22,brow=.5*b,blink=False); br.u(t)
        cam2(c,(.0,-3.0,1.50),(0,-2.35,1.46),(0,0,1.28),(0,0,1.34),q,-.045*a+.045*b)
    return u

# ================================================================ КОРИДОР: НАПОЛЕОН
def moonhall(qin=False,k=1):
    hall(9.4,1.9,2.65,-4.0,'win',side=((-1,1.6),(1,3.0))); light('AREA',(0,5.0,2.2),150*k,'#9ab4ff',1.0,(0,0,.4)); light('AREA',(0,1.0,2.55),24*k,'#6a7ae0',1.4,(0,1.2,0)); light('AREA',(-.5,-3.2,2.2),34*k,'#a8b8ff',.8,(0,.4,1.1))
    if qin: o=ginst(seven('QI'),(-.80,2.35,0),(0,0,.9),.98); light('POINT',(-.35,1.9,1.9),1.6,'#cfe0ff',.1)
@shot
def s_n1():
    moonhall(True); p=RUL('NA',tk=True); warp(p,.02,4.25,0); c=Cam(34); light('AREA',(.5,2.9,2.4),16,'#dfe8ff',.4,(0,4.2,1.4))
    def u(t,k): q=glide(k); cp=cam2(c,(.12,-2.6,1.50),(.02,-.75,1.46),(0,3.0,1.25),(0,4.2,1.28),q,.03*math.sin(t*1.2)); nk.tucked(p); p.R=V((.27,-.04,.68)); at(p,.4,cp,.5,.1,blink=False,lid=.10,anger=.4)
    return u
@shot
def s_n2():   # не моргать: глаза красные, пот
    hall(9,1.9,2.65,-4.0,None,pics=True); you=YOU(hands=('point','point')); c=Cam(44); light('AREA',(.5,-2.2,1.9),30,'#c4d2ff',.5,(0,0,1.5)); light('AREA',(-1.2,.6,2.3),40,'#6a7aff',.6,(0,0,1.5)); light('AREA',(.9,.9,2.3),24,'#ffb070',.5,(0,0,1.5)); you.face(open=0); W=mat('#a8dcff',rough=.05,spec=1,emit=.15,ecol='#a8dcff'); D_=[IK(loft([(-.018,.004,.004),(-.010,.012,.010),(.004,.009,.008),(.022,.001,.001)],W,you.head,(x,you.front(z,x)-.006,z),seg=12),.002) for x,z in((-.118,.33),(.105,.36))]; vein=mat('#d8342c',rough=.6)
    for i,(e,*_) in enumerate(you.eyes):
        for a in(2.7,3.3,3.9,-.5,.1,.6): tube([(.0585*math.cos(a)*q,-.0592*math.sqrt(max(0,1-q*q)),.0585*math.sin(a)*q) for q in(.97,.86,.74,.62)],.0016,vein,e,smooth=True)
    def u(t,k):
        q=glide(k); you.live(t,(.05*math.sin(t*37),.03*math.sin(t*31)),-.22-.10*k,blink=False,k=.25,brow=1.25+.10*math.sin(t*41),low=-.5); you.face(smile=-.9,w=.9,open=.0); s=.006*math.sin(t*44)
        f=lambda x:(x*1.0,you.front(.33,x)-.10,1.24+.055+.44); you.L=V((-.170,-.225,1.545+s)); you.R=V((.170,-.225,1.545-s)); you.eh=[V((-1,-.1,-.35)),V((1,-.1,-.35))]; you.solve()
        for i,d in enumerate(D_): w=(t*.55+i*.4)%1; d.location.z=(.33,.36)[i]-.11*w; d.scale=(max(.02,math.sin(pi*w)**.4),)*3
        cam2(c,(.10,-1.55,1.56),(.02,-1.02,1.545),(0,0,1.50),(0,0,1.525),q,.02-.02*q)
    return u
@shot
def s_n3():   # моргнул — посередине; моргнул — вплотную
    moonhall(); p=RUL('NA',tk=True); c=Cam(34); F=light('AREA',(.4,-2.0,1.9),0,'#f0f4ff',.3,(0,0,1.4)); G=light('AREA',(.5,2.9,2.4),16,'#dfe8ff',.4,(0,4.2,1.4)); b1,b2=B_('n3','n1'),B_('n3','n2')
    def u(t,k):
        s=(t>=b1)+(t>=b2); y=(4.25,.95,-1.50)[s]; z=t-(0,b1,b2)[s]; warp(p,.02 if s<2 else .03,y,0); F.data.energy=(0,18,9)[s]; F.location=(.5,y-1.5,1.9); aimL(F,(0,y,1.35)); cp=V((.02,-.75-.10*t,1.46)) if s<2 else V((.03,-2.42-.22*ss(z,.0,.30)-.03*z,1.46)); sh=shk(t,b2,.025,6); h=hand_(t,.012); c.look(cp+h+V((sh,0,sh)),V((0,y,(1.28,1.36,1.40)[s]))+h*.5,.03*math.sin(t*1.2)); nk.tucked(p); p.R=V((.27,-.04,.68)); at(p,.4,cp,.5,.1,blink=False,lid=(.10,.06,.0)[s],anger=(.4,.4,.55)[s],brow=(0,.1,.5)[s])
    return u
# ================================================================ ПРИНТЕР: ПАВЕЛ
@shot
def s_p1():
    box((4,.1,3),(0,.75,1.5),mat(tex='v_hall',rough=.95),0,uv=.55); IK(box((1.3,.62,.05),(0,.20,.72),mat(tex='v_lam',rough=.4),.01),.007); box((1.2,.5,.7),(0,.30,.35),mat(tex='wood_dark',rough=.6),0); P=Printer((0,.18,.745),.0); lampT((-.48,.42,.745),0); [IK(cyl(.045,.12,(.46,.36,.805),mat('#c8402c',rough=.5),seg=20),.004)]; [IK(cyl(.006,.17,(.45+.012*i,.36,.87),mat(q,rough=.5),rot=(.12*i-.1,.15*i-.1,0),seg=8),.002) for i,q in enumerate(('#f0c02c','#2a78d8','#3aa860'))]
    light('AREA',(-1.2,-1.0,2.0),16,'#8a96ff',.8,(0,.2,.8)); A=light('AREA',(0,-.9,1.7),0,'#eaf2ff',.4,(0,.1,.8)); c=Cam(38); T_=.34; pic('me_pv',(.36,.69,1.42),0,.30); K=[P.l,A]; bar=plane(.40,.012,(0,-.02,.248),emat('#e8fbff',10),(-pi/2,0,0),P.g)
    def u(t,k):
        q=glide(k); on=0 if t<T_ else (.8 if t<T_+.05 else .2 if t<T_+.11 else 1); P.l.data.energy=3.2*on; A.data.energy=20*on; P.led.data.materials[0].node_tree.nodes['EM'].inputs[1].default_value=9*on+.02; bar.location.y=-.10+.26*abs(((t-T_)*1.5)%2-1); bar.hide_render=on<.5; w=cl((t-T_-.22)/(DUR['p1']-T_-.22)); st_=(math.floor(w*7)+ss(w*7%1,.0,.75))/7; P.u(st_); z=.004*on*math.sin(t*90); P.g.location.z=.745+z*.3; cam2(c,(-.42,-1.55,1.66),(-.14,-1.16,1.50),(0,.12,.98),(0,-.02,.93),q,-.06+.06*q)
    return u
class Hold:   # твоя рука держит приказ
    def __init__(s,tex='ord_v'):
        s.g=empty((0,0,0)); s.p=sheet(tex,.42,.594,(0,0,0),(pi/2,0,0),s.g,curl=.012); a=armprop('hold','c_hds','skin_r1',1,None); a.parent=s.g; a.location=(.17,-.03,-.265); orient(a,(-.35,.10,1.0)); s.a=a; s.p.data.materials[0]=mat(tex=tex,rough=.9,emit=.06,etex=tex,ecol='#ffffff')
@shot
def s_p2():
    hall(9,1.9,2.65,-4.0,None,pics=True); H=Hold(); c=Cam(40); light('AREA',(-.6,-1.5,1.9),13,'#eaf2ff',.4,(0,0,1.45)); light('AREA',(.6,1.6,2.4),26,'#6a7aff',.8,(0,1.2,1.0)); T_=P_('p2','открыть')
    def u(t,k): q=glide(k); a=ss(t,T_-.34,T_+.02); H.g.location=V((0,0,1.45))+hand_(t,.008); H.g.rotation_euler=(.03*nz(t,3),.02*nz(t*1.3,4)-.03,.05*nz(t*.9,5)); cam2(c,(-.06,-1.12,1.60),(.02,-1.06,1.52),(-.02,0,1.50),(0,0,1.47),q,-.04); c.o.location+=V((.0,.13*a,-.03*a)); c.o.location.z+=shk(t,T_+.03,.006,8)
    return u
@shot
def s_p3():   # лист опускается — за ним сам Павел, трость указывает на дверь
    hall(9,1.9,2.65,-4.0,'win',pics=True); H=Hold(); p=RUL('PA'); warp(p,-.05,.62,0); c=Cam(35); light('AREA',(-.9,-1.3,2.1),56,'#eaf2ff',.5,(0,.6,1.4)); light('AREA',(.7,2.4,2.4),50,'#6a7aff',.8,(0,.6,1.3)); light('AREA',(0,5.0,2.2),60,'#9ab4ff',1.0,(0,0,.4)); st=empty((0,0,0),p.root); IK(tube([(0,0,0),(0,-.95,0)],.016,mat(tex='wood_dark',rough=.5),st),.005); IK(sph(.030,(0,.03,0),GOLD(.2),st,seg=14),.004); T1=P_('p3','С его')+.34; o=ginst(seven('QI'),(.52,2.7,0),(0,0,-.25),.98)
    def u(t,k):
        q=glide(k); d=ss(t,T1-.16,T1+.40); H.g.location=V((.02,-1.05+.05*d,1.45-.80*d))+hand_(t,.006); H.g.rotation_euler=(-.25*d,.10*d,0); pt=sb(t,T1+.46,T1+.86); cp=cam2(c,(.02,-1.95,1.50),(.05,-1.55,1.46),(0,.5,1.44),(.10,.6,1.38),q,.0); p.R=V((.27,-.04,.68)).lerp(V((.38,-.32,1.18)),pt); p.eh[1]=V((1,.2,-.5)); at(p,t,cp,.5,.15,blink=False,lid=.12,anger=.7,brow=-.1,x0=0); M_=Matrix.LocRotScale(p.body.location,p.body.rotation_euler,None); st.location=M_@V(p.R)+V((0,-.04,-.05)); v=V((.10,-.10,-1)).lerp(V((.62,-.75,.10)),pt); st.rotation_mode='QUATERNION'; st.rotation_quaternion=V((0,-1,0)).rotation_difference(v.normalized())
    return u

def sb(x,a,b,o=.07): return ss(x,a,b)+(o*math.exp(-(x-b)*8)*math.sin((x-b)*15) if x>b else 0)   # разгон, остановка, лёгкий отскок
# ================================================================ ДВЕРЬ: ТАМЕРЛАН
class Door:
    def __init__(s,k=1,qin=True):
        s.J=frontd(); hooks(-.84,1.17); s.G=light('AREA',(0,.55,1.2),24*k,'#50ffa0',.9,(0,-2,.9)); light('AREA',(-.7,-1.8,2.35),30,'#dfe6ff',.7,(0,.8,1.0)); light('AREA',(.8,-.2,2.45),18,'#8a9cff',.6,(0,1.0,.8)); [IK(loft([(0,.055,.12,2.6),(.03,.058,.125,2.6),(.07,.048,.085,2.2,0,.02),(.10,.040,.045,2,0,.04)],mat(q,rough=.7),None,(x,.90,0),(0,0,r),seg=16),.005) for x,q,r in((.72,'#e8e4da',.2),(.88,'#e8e4da',-.1))]
        if qin: o=ginst(seven('QI'),(-.98,.88,0),(0,0,.35),.98)
    def crack(s,seed=2):   # светящаяся трещина в плите: u(0..1)
        R=rnd(seed); s.cr=[]; M=emat('#c8ffe0',6)
        for j,(x,z,dx,dz) in enumerate(((.0,.35,.10,.16),(.0,.35,-.13,.12),(.0,.35,.05,-.17),(.0,.35,-.09,-.14),(.0,.35,.16,.01))):
            P=[V((x,-.056,z))]; [P.append(P[-1]+V((dx*R.uniform(.5,1.3)+R.uniform(-.05,.05),0,dz*R.uniform(.5,1.3)+R.uniform(-.05,.05)))) for _ in range(6)]; s.cr.append([(tube([a,b],.0065,M,s.J,res=1),i) for i,(a,b) in enumerate(zip(P,P[1:])) if abs(b.x)<.41 and abs(b.z)<.98])
        def u(k): [setattr(o,'hide_render',k*6.2<i+.6) for L in s.cr for o,i in L]
        return u
@shot
def s_t1():
    d=Door(); you=YOU(); c=Cam(31); warp(you,.42,-.75,pi); T_=P_('t1','плита')
    def u(t,k):
        q=glide(k); d.G.data.energy=10+40*ss(t,T_-.2,T_+.4)+4*math.sin(t*5); w=min(t,.9)+(.15 if t>1.2 else (cl((t-.9)/.3)-.5*cl((t-.9)/.3)**2)*.3); warp(you,.42+.15*w,-.75-.24*w,pi-.15); you.walk(-w*1.3,.08*(1-ss(t,.85,1.2)),False); side_(you); you.live(t,(0,.1),.03,k=.4,yaw=.15,dz=you.body.location.z); z=ss(t,T_-.35,T_+1.2); cam2(c,(-.10,-3.0,1.62),(-.06,-1.55,1.32),(.10,.4,1.42),(0,1.15,1.16),.35*q+.65*z*q,.03-.03*q)
    return u
@shot
def s_t4():   # ладони на плите, трещина светится, он отдёргивает руки
    d=Door(1.2,False); cu=d.crack(); you=YOU(hands=('flat','flat')); c=Cam(33); T_=P_('t4','Открыть',1)-.36; F=light('POINT',(.0,.95,1.40),0,'#a0ffd0',.05); dc=dcloud(7,.8,3,'#b8ffdc',.35,1.0)
    def u(t,k):
        q=glide(k); b=ss(t,T_-.02,T_+.18); warp(you,.05,.42-.42*b,pi+.12); a=V((-.20,-.50,1.24)).lerp(V((-.36,-.26,1.40)),b); you.L=a+V((0,.03*(1-b)*math.sin(t*23),0)); you.R=V((-a.x,a.y,a.z)); you.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; you.live(t,(-.2,.1),.02,k=.3,yaw=.75*(.6+.4*b),blink=False,brow=.8,lean=.05-.05*b,twist=.12); you.face(open=.2+.5*b,w=.7); cu(ss(t,.05,T_+.10)); F.data.energy=10*ss(t,.1,T_)+26*b; d.G.data.energy=16+26*b; s_=shk(t,T_,.022,7); d.J.location.x=.010*math.sin(t*95)*math.exp(-max(0,t-T_)*5)*(t>T_-.2); dc(max(0,t-T_),(0,.9,1.35)); cam2(c,(-1.0,-1.05,1.62),(-.92,-1.45,1.55),(.02,.6,1.42),(.03,.55,1.38),q,.04+s_)
    return u
@shot
def s_t5():   # спиной к плите; слева трость Павла, справа из темноты — Тамерлан
    d=Door(1.0,False); cu=d.crack(); cu(1); you=YOU(hands=('flat','flat')); warp(you,-.10,.72,0); c=Cam(33); p=RUL('TI'); warp(p,.66,.50,-.45); pa=RUL('PA'); warp(pa,-.86,.28,.55); T_=P_('t5','нельзя'); K=light('AREA',(.35,-.9,2.1),0,'#ffd9a0',.4,(.62,.5,1.5)); K2=light('AREA',(-.6,-1.1,2.1),16,'#e6ecff',.4,(-.4,.5,1.4)); G2=light('AREA',(1.05,.9,2.2),30,'#50ffa0',.4,(.6,.5,1.5))
    def u(t,k):
        q=glide(k); on=ss(t,T_-.32,T_-.10); K.data.energy=15*on+1.0; tr=.008*math.sin(t*52); you.L=V((-.41,.05,.80)); you.R=V((.41,.05,.80)); you.eh=[V((-1,-.1,-.4)),V((1,-.1,-.4))]; g=ss(t,T_-.15,T_+.10); you.live(t,(-.75*(1-g)+.85*g,.05),-.05,k=.2,yaw=-.45*(1-g)+.55*g+tr,blink=False,brow=.9,twist=0); you.face(open=.10+.55*g,w=.65); cp=cam2(c,(-.04,-1.95,1.52),(.10,-1.45,1.50),(-.08,.6,1.42),(.18,.6,1.46),q,-.03+.05*q); side_(p); at(p,t,V((-.10,.72,1.5)).lerp(cp,ss(t,T_+.10,T_+.30)),.35,.2,blink=False,lid=.10,anger=.6); side_(pa); at(pa,t,(-.10,.5,1.5),.5,.2,blink=False,anger=.6)
    return u
# ================================================================ ДОМИЦИАН
class Dm:
    def __init__(s):
        hall(9,2.1,2.65,-4.0,None,pics=False,side=((-1,1.3),)); s.y=YOU(hands=('relax','relax')); s.p=RUL('DO'); warp(s.y,.10,-.10,0); warp(s.p,-.32,.34,.16); s.K=light('AREA',(.9,-1.7,2.0),20,'#fff0e0',.5,(.1,-.1,1.45)); light('AREA',(-1.0,1.4,2.4),70,'#c040ff',.8,(0,0,1.4)); light('AREA',(1.0,1.2,2.4),40,'#ff3a50',.8,(0,0,1.4)); s.D=light('AREA',(-.7,-1.5,1.9),0,'#ffe2f0',.35,(-.33,.3,1.55)); nolight(s.K,s.p.root) if 0 else None
    def arm(s,a,t):   # ладонь на твоём плече
        p=s.p; w0=V((-.62,.10,.95)); w1=V((-.10,-.12,1.262)); pt=.016*abs(math.sin(max(0,t)*5.2))*(a>.99); mk.wh(p,1,w0.lerp(w1,a)+V((0,0,.16*math.sin(a*pi)+pt))); p.eh[1]=V((.6,.2,-.5)); p.hr[1]=(0,0,0)
@shot
def s_d1():
    m=Dm(); y,p=m.y,m.p; c=Cam(38); T_=P_('d1','И тут',1)-.62
    def u(t,k):
        q=glide(k); a=ss(t,T_-.65,T_); side_(y); fr=ss(t,T_,T_+.12); y.live(t,(-.85*ss(t,T_+.20,T_+.5),-.35*ss(t,T_+.2,T_+.5)),.10-.16*fr,k=.35*(1-fr)+.05,blink=t<T_-.3,brow=.9*fr,yaw=.0,pitch=.04); y.face(open=.0,smile=-.5*fr,w=.8); side_(p); m.arm(a,t-T_); at(p,t,(.1,-1.9,1.5),.5,.2,lid=.05,blink=False); p.smile(1); m.D.data.energy=.8*ss(t,T_,T_+.5); cam2(c,(.22,-2.15,1.52),(.02,-1.55,1.50),(.10,-.1,1.42),(-.02,-.1,1.44),q,.02)
    return u
@shot
def s_d2():
    m=Dm(); y,p=m.y,m.p; c=Cam(40)
    def u(t,k): q=glide(k); side_(y); y.live(t,(-.9,-.1),-.05,k=.05,blink=False,brow=.9); y.face(smile=-.7,w=.8); side_(p); m.arm(1,t+.5); cp=cam2(c,(-.10,-1.55,1.50),(-.24,-.86,1.50),(-.14,.0,1.46),(-.33,.2,1.50),q,-.06*q); at(p,t,cp,.6,.15,lid=.04+.14*k,blink=False,brow=.6,roll=.10*q); p.smile(.35+.65*ss(t,.05,.6)); m.D.data.energy=4+9*ss(t,.0,.35)
    return u
# ================================================================ ОКРУЖЕНИЕ
RG=('NA','MU','AN','PA','TI','DO')
RC={'NA':'#a0b8ff','MU':'#ff9a3c','AN':'#70c0ff','PA':'#e6f0ff','TI':'#60ffa8','DO':'#c050ff'}
def arena(r=3.4,walls=True):
    floor(9,9,mat(tex='v_lam',rough=.35,bump=.12),(0,0,0),.55); walls and ([wallp(8,2.65,(r*math.sin(a),r*math.cos(a),0),-a) for a in(0,pi/2,pi,-pi/2)],CEIL.append(box((9,9,.1),(0,0,2.70),mat('#cfcabb',rough=1),0)))
@shot
def s_e1():   # твоими глазами: резкий разворот по кругу
    arena(); C=crew(RG); c=Cam(27); R=1.75; P={}
    for i,k in enumerate(RG): a=i*pi/3; x,y=R*math.sin(a),R*math.cos(a); P[k]=(x,y,-a); light('AREA',(x*.35-.3,y*.35,2.35),17,RC[k],.4,(x,y,1.4))
    light('AREA',(0,0,2.6),40,'#fff4e8',.5,(0,0,0))
    def u(t,k): a=-.35+2*pi*(5/6)*ss(k,-.12,1.02)+.35*k; cp=V((.12*math.sin(a),.12*math.cos(a),1.50)); setcrew(C,P,.3,cp,arm=1,sm=1); c.look(cp,cp+V((math.sin(a),math.cos(a),-.04)),.05*math.sin(k*9))
    return u
@shot
def s_e2():   # сверху: круг сжимается
    arena(4,False); C=crew(RG); c=Cam(28); you=YOU(hands=('open','open')); q7=RUL('QI'); light('AREA',(0,-1.0,5.2),230,'#ffeedd',1.0,(0,0,.8)); LL=[light('AREA',(2.9*math.sin(i*pi/3),2.9*math.cos(i*pi/3),1.7),60,RC[k],.6,(0,0,1.0)) for i,k in enumerate(RG)]
    def u(t,k):
        q=glide(k); R=1.95-.92*ss(k,-.1,1.05); P={k_:(R*math.sin(i*pi/3+.12*k),R*math.cos(i*pi/3+.12*k),-(i*pi/3+.12*k)) for i,k_ in enumerate(RG)}; setcrew(C,P,.3,(0,0,1.5),arm=1,sm=1)
        for i,k_ in enumerate(RG): C[k_].walk(t*2.2+i*.37,.12,False); C[k_].solve()
        warp(q7,2.15*math.sin(.55+pi/6),2.15*math.cos(.55+pi/6),-(.55+pi/6)); side_(q7); at(q7,.3,(0,0,1.5),.6,.1,blink=False); warp(you,0,0,2.2*k-.6); you.L=V((-.40,-.16,1.22)); you.R=V((.40,-.16,1.22)); you.live(t,(.4*math.sin(t*14),0),-.05,k=.4,blink=False,brow=1,pitch=-.55,yaw=.4*math.sin(t*9)); you.face(open=.7,w=.8); a=.9*k-.3; c.look(V((.55*math.sin(a),-.75*math.cos(a),5.15-.75*q)),V((0,.0,1.0)),a*.6)
    return u
@shot
def s_e3():   # телефон! вспышка
    arena(); you=YOU(hands=('hold','relax')); C=crew(('MU','AN','TI')); P=dict(MU=(-.60,.95,.35),AN=(.62,.95,-.35),TI=(0,1.5,0)); ph_=Phn('ph_lock',None,sc=1.25); c=Cam(33); light('AREA',(-.9,-1.7,2.2),30,'#ffeedd',.5,(0,0,1.4)); light('AREA',(-1.4,1.0,2.4),46,'#ff9a3c',.6,(0,.6,1.4)); light('AREA',(1.4,1.0,2.4),46,'#70c0ff',.6,(0,.6,1.4)); F=light('POINT',(0,-1,1.5),0,'#ffffff',.02); T_=.40
    def u(t,k):
        a=sb(t,-.05,.32,.05); side_(you); you.R=V((.06,-.49,1.36)).lerp(V((.34,-.10,.80)),1-a) if 0 else you.R; you.L=V((-.27,-.06,.72)).lerp(V((-.10,-.50,1.30)),a); you.eh[0]=V((-1,.1,-.5)); you.live(t,(0,-.1),-.05,k=.15,blink=False,brow=.9); you.face(open=.45,w=.8); you.solve(); bpy.context.view_layer.update(); w=you.root.matrix_world@you.body.matrix_basis@V(you.L); ph_.g.location=w+V((.035,-.045,.075)); ph_.g.rotation_euler=(.05,0,pi+.0); on=ss(t,T_,T_+.05); ph_.flash(60*on+.01); F.location=ph_.g.location+V((.014,-.05,.06)); F.data.energy=5*on; setcrew(C,P,.3,(0,0,1.5),arm=1); q=glide(k); cam2(c,(.12,-2.0,1.48),(.02,-1.42,1.46),(0,0,1.36),(-.02,-.3,1.42),q,.05-.05*q)
    return u
GP0=dict(NA=(-.44,1.1,.10),DO=(.46,1.0,-.12),PA=(-.05,1.9,0),AN=(-.62,2.5,.1),TI=(.62,2.4,-.12),MU=(.10,3.2,0))
GPF=dict(NA=(-.42,-.95,.16,.8),DO=(.36,-1.10,-.12,1),PA=(-.02,-.25,0,1),AN=(-.60,.05,.16,1),TI=(.60,-.05,-.18,1),MU=(.06,.70,0,1))
@shot
def s_e4():   # через камеру телефона: бросок — и замерли
    hall(9,1.9,2.65,-3.9,'win',pics=True); C=crew(GP0); c=Cam(32); L=flashlit(1.0,(.08,-3.0,2.0)); q7=ginst(seven('QI'),(-.60,3.4,0),(0,0,.12),1); T_=P_('e4','и они')-.02
    def u(t,k):
        a=min(1,t/T_); e=.10*a+.90*ss(a,.15,1.0)**1.3; P={}; h=hand_(t,.020*(1-.5*(t>T_)),1.4); cp=V((.02,-2.75-.06*t,1.86))+h; s_=shk(t,T_,.02,8)
        for k_ in GP0: A,B=GP0[k_],GPF[k_]; P[k_]=(A[0]+(B[0]-A[0])*e,A[1]+(B[1]-A[1])*e,A[2]+(B[2]-A[2])*e,B[3])
        setcrew(C,P,.3,cp,arm=ss(a,.1,.8),sm=1)
        [ (C[k_].walk(min(t,T_)*2.6+i*.3,.16,False),C[k_].solve()) for i,k_ in enumerate(GP0)]
        c.look(cp,V((0,-.2,1.22))+hand_(t+3,.03),.03*nz(t*1.6,4)+s_); L[0].data.energy=62*(1+.4*math.exp(-t*9))
    return u
class Pov:   # телефон в твоей руке, за ним застывшие правители
    def __init__(s,tex):
        hall(9,1.9,2.65,-3.9,'win',pics=False,side=()); s.q=[ginst(seven(k),(x,y+.35,0),(0,0,yw),1.1 if k=='MU' else .93 if k=='NA' else 1) for k,(x,y,yw,_) in GPF.items()]; s.g=empty((0,0,0)); s.P=Phn(tex,s.g,(0,0,0),(0,0,0),1.5,1.9); a=armprop('hold','c_hds','skin_r1',1,None); a.parent=s.g; a.scale=(1.25,)*3; a.location=(.118,.062,-.205); orient(a,(-.16,-.12,1.0)); s.a=a; light('AREA',(.3,-3.4,2.4),13,'#dfe8ff',.4,(0,-2.2,1.4)); light('AREA',(0,-1.6,2.5),46,'#ff4a3a',.7,(0,-.4,1.1)); s.S=light('AREA',(0,-2.6,1.55),1.2,'#ff6a5a',.12,(0,-3.2,1.55)); s.c=Cam(38,2.2)
    def put(s,t,z=1.50): s.g.location=V((0,-2.35,z))+hand_(t,.006); s.g.rotation_euler=(-.05+.02*nz(t,7),.02*nz(t*.9,8),.06*nz(t*.8,9))
@shot
def s_e5():
    p=Pov('ph_low'); T_=P_('e5','один')
    def u(t,k): q=glide(k); p.put(t); b=.5+.5*math.cos(max(0,t-T_)*11); p.P.e(1.5*(1 if t<T_ else .55+.6*b)); a=ss(t,T_-.25,T_+.15); cam2(p.c,(.06,-3.22,1.54),(.0,-3.06,1.52),(.0,-2.35,1.49),(0,-2.35,1.50),q,-.04+.04*q,focus=.80); p.c.o.location.y+=.17*a+shk(t,T_,.01,9)
    return u
NUP=30
@shot
def s_e6():   # выложить это видео: палец жмёт кнопку, полоска, готово
    p=Pov('up_00'); T_=P_('e6','выложить')-.04; T2=T_+.95; f=armprop('point','c_hds','skin_r1',-1,None); f.scale=(1.2,)*3
    def u(t,k):
        q=glide(k); p.put(t); i=0 if t<T_ else 1+int((NUP-3)*cl((t-T_-.06)/(T2-T_-.06))**1.25) if t<T2 else NUP-1; p.P.tex('up_%02d'%i); a=ss(t,T_-.50,T_-.03)*(1-ss(t,T_+.10,T_+.45)); f.location=V((-.06,-2.42,1.38)).lerp(V((-.34,-2.65,.95)),1-a)+V((0,.030*ss(t,T_-.06,T_)*(t<T_+.06),0)); orient(f,(.42,.62,.55)); cam2(p.c,(.03,-3.04,1.54),(.0,-3.00,1.51),(0,-2.35,1.50),(0,-2.35,1.50),q,.02-.02*q,focus=.66)
    return u
# ================================================================ ТЕПЕРЬ СМОТРИШЬ ТЫ
@shot
def s_e7():   # тела застыли в броске влево, а глаза медленно съезжают на тебя
    hall(9,1.9,2.65,-3.9,'win',pics=True); G=dict(NA=(-.36,-.70,.10,.9),DO=(.38,-.85,-.05,1),PA=(.0,-.10,.0,1),AN=(-.55,.35,.0,1),TI=(.58,.25,-.05,1),MU=(.08,.95,0,1)); C=crew(G); L=flashlit(.9); c=Cam(33); T_=P_('e7','Теперь')+.62; q7=ginst(seven('QI'),(-.62,2.2,0),(0,0,.12),1)
    def u(t,k):
        q=glide(k); cp=cam2(c,(.10,-2.95,1.90),(.0,-2.60,1.80),(.02,-.2,1.24),(.0,-.2,1.28),q,.02)
        for i,(k_,p) in enumerate(C.items()):
            x,y,yw,a=G[k_]; rr=-.12; hy=-.34 if k_!='NA' else -.22; warp(p,x,y,yw+rr); reach(p,a,sp=.18); step_(p,a); mood(p,1 if k_=='DO' else 0); e=ss(t,T_+.03*i,T_+.42+.03*i); s_=p.root.scale.x; d=cp-V((x,y,1.5*s_)); aa=math.atan2(d.x,-d.y)-(yw+rr)-hy; ee=math.atan2(d.z,d.length); p.live(.3,(cl(-.75*(1-e)+(aa/.62)*e,-.95,.95),-.1*(1-e)+(ee/.6)*e),.05,blink=False,k=.1,yaw=hy,pitch=.05,lean=.15,brow=.3 if k_!='DO' else .6)
    return u
@shot
def s_e8():   # пока он смотрит — они стоят; ты на цыпочках уходишь за их спинами
    arena(3.4); O=('NA','PA','DO','TI','AN','MU'); G={k:(-1.62+.66*i,.02+.10*(i%2),.06*(i-2.5),1) for i,k in enumerate(O)}; C=crew(O); c=Cam(31); you=YOU(hands=('relax','point')); light('AREA',(-1.2,-2.6,2.3),60,'#f4f6ff',.5,(-.4,0,1.3)); light('AREA',(1.4,-2.4,2.3),40,'#f4f6ff',.5,(.6,0,1.3)); light('AREA',(0,2.6,2.4),120,'#7a5cff',1.4,(0,0,1.3)); q7=ginst(seven('QI'),(1.55,2.6,0),(0,0,-.3),1); T_=P_('e8','они стоят')-.10
    def u(t,k):
        q=glide(k); cp=cam2(c,(-1.15,-1.95,1.52),(.85,-2.15,1.56),(-.95,.1,1.40),(.75,.1,1.44),q,.02-.04*q); setcrew(C,G,.3,cp,arm=1,sm=.9,hk=.35); x=-1.45+2.35*k; warp(you,x,.98,pi/2-.5); you.walk(t*1.7,.14,False); b=you.body.location.z; z=ss(t,T_-.3,T_+.05); you.root.location.z=.14+.05*abs(math.sin(t*1.7*2*pi)); you.L=V((-.24,-.36,1.02)); you.R=V((.24,-.36,1.02)).lerp(V((.035,-.255,1.335)),z); you.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; at(you,t,cp,.62*z+.1,.2,blink=False,brow=.8,lid=-.05,dz=b,lean=.10); you.face(open=0,smile=-.4,w=.6)
    return u
GP4=dict(QI=(.02,-2.12,0,0),DO=(.56,-1.55,-.20,0),NA=(-.55,-1.45,.24,0),TI=(.52,-.95,-.2,0),AN=(-.56,-.80,.2,0),PA=(.0,-.90,0,0),MU=(.05,-.45,0,0))
@shot
def s_e9():   # видео заканчивается: свет моргает, каждый раз ближе; последним — седьмой
    hall(9,1.9,2.65,-3.9,'win',pics=True); C=crew(ALL7); L=flashlit(); c=Cam(33); F=[round(x*60)/60-T0['e9']-1e-4 for x in FLK]; S=[(GP,0,.85),(GP2,1,.9),(dict(GP2,**{k:(v[0]*.95,v[1]-.55,*v[2:]) for k,v in GP2.items()}),1,1),(GP3,1,1),(GP4,0,1)]; CP=((0,-2.62,1.95),(0,-2.85,1.92),(0,-3.0,1.86),(0,-3.05,1.60),(0,-3.02,1.60)); TG=((0,.35,1.14),(0,-.6,1.16),(0,-1.2,1.22),(0,-1.9,1.46),(0,-2.1,1.53)); EN=(62,48,34,17,13)
    def u(t,k):
        s=sum(t>=x for x in F); z=t-([0]+F)[s]; G,arm,sm=S[s]; p=V(CP[s])+V((0,(.10 if s==4 else -.05)*z,0))+hand_(t,.010); c.look(p,V(TG[s])+hand_(t+5,.014),.02*nz(t*1.4,4)); L[0].location=(.10,-3.35,2.1 if s<4 else 1.95); L[0].data.energy=EN[s]*(.86+.14*math.sin(t*31)*(s>1)); setcrew(C,G,.3,p,arm=arm,sm=sm,hk=.65); s==4 and C['QI'].sw(t,.05)
        if s==4: e=ss(z,.35,.60); at(C['QI'],.3,p,.65,.05,blink=False,lid=1.0-.96*e,brow=.5*e)
    return u
