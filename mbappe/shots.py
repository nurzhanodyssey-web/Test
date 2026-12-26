# Планы серии «Мбаппе-диктатор» (пародия)
from fk import *
from meta import M as ML
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]
def shk(t,t0,a=.02,d=9): q=t-t0; return a*math.exp(-q*d)*math.sin(q*88) if q>0 else 0
def nolight(l,root):   # свет l не падает на root и его детей
    co=bpy.data.collections.new('nl'); l.light_linking.receiver_collection=co
    for o in grp(root):
        if o.type!='EMPTY': co.objects.link(o)
    for q in co.collection_objects: q.light_linking.link_state='EXCLUDE'
SHT=dict(TC=('sh_8','np_8'),GR=('sh_7','np_7'),LL=('sh_1','np_1'),P4=('sh_4','np_4'),PF=('sh_14','np_14'),MB=('sh_10','np_10'))
def room(who=('TC','GR','LL','P4','PF'),x0=0,k=1,ceil=True,lk=1,**kw):
    sky('#0c1024',.5*k); xs=lockers(n=len(who),x0=x0,k=k,shirts=[SHT[w][0] for w in who],plates=[SHT[w][1] for w in who],**kw); rfloor(); ceil and rceil(); return xs,(rlight(lk,x=x0) if lk else None)
def pop(t,a,b,o=.08): d=t-b; return ss(t,a,b)+(o*math.exp(-d*9)*math.sin(d*22) if d>0 else 0)   # рывок с мягким началом и отскоком
_st0=Puppet.stand
def _st1(p,lx=.0,ly=0,rx=0,ry=0,lz=0,rz=0,hip=.76,w=.095):   # помнит последнюю позу ног; p.blend=(поза,вес) подмешивает её
    q=[lx,ly,rx,ry,lz,rz,hip]; b=getattr(p,'blend',None)
    if b and b[1]>0: q=[y+(x-y)*b[1] for x,y in zip(b[0],q)]
    p._st=q; _st0(p,*q,w)
Puppet.stand=_st1
def talk(t,a,b,f=5.2): return cl((t-a)/.06)*cl((b-t)/.08)*(.30+.45*abs(math.sin((t-a)*f*pi))*(.6+.4*math.sin((t-a)*7.3)))
# ================================================================ РАЗДЕВАЛКА: знакомство
@shot
def s_you():
    room(('LL','GR','TC'),ceil=False); p=bench(GRZ(),0); light('AREA',(-.8,-.5,2.0),24,'#ffe8d0',.5,(0,1.3,1.35)); c=Cam(50)
    def u(t,k):
        a=ss(t,.18,.62); b=ss(t,A('you',8.92),A('you',9.22)); q=glide(k); onknees(p); p.live(t,(.35*(1-a),.05-.5*(1-a)),.30-.22*a,yaw=.20*(1-a),pitch=.36*(1-a)-.03*b,brow=.1+.8*b,k=.6,roll=.06*b); p.face(smile=-.25-.35*b); cam_(c,(.40-.22*q,-.55+.42*q,1.38),(.02,1.3,1.30),.025-.035*q,t)
    return u
def mini(c,sk='#c99a78'):   # маленькая фигурка для общего плана стадиона
    g=empty(); K=mat(c,rough=.9); S=mat(sk,rough=.8); loft([(.62,.20,.14),(1.25,.24,.15),(1.45,.09,.08)],K,g,seg=10); sph(.17,(0,0,1.70),S,g,seg=10); [loft([(0,.07,.08),(.68,.09,.09)],S,g,(s*.10,0,0),seg=6) for s in(-1,1)]; return group(g)
@shot
def s_stad():
    stadium(cp=24,ce=.95); flood(1.15); goal((52.5,0,0),-pi/2); goal((-52.5,0,0),pi/2); F=mini('#2f5ad0'); G=mini('#b8e6ff'); R=random.Random(4); P=[]
    for i in range(20): o=ginst(F if i%2 else G,(R.uniform(-34,40),R.uniform(-24,24),0),(0,0,R.uniform(0,6)),1.5); P.append((o,V(o.location),R.uniform(0,6.28),R.uniform(1,2.4)))
    fl=flashes(90,2,(-48,48),50); f2=flashes(60,5,(-30,30),0,(3,38)); c=Cam(27)
    def u(t,k):
        q=glide(k); fl(t); [setattr(o,'location',p+V((math.cos(a),math.sin(a),0))*v*t) for o,p,a,v in P]; cam_(c,(-88+34*q,-16+20*q,40-19*q),(12,0,1),.05-.07*q,t,.05)
    return u
def lineup(ids,xs,**k):
    MK=dict(TC=TCH,GR=GRZ,LL=LLO,P4=P4,PF=P14); return {i:bench(MK[i](**k.get(i,{})),x) for i,x in zip(ids,xs)}
@shot
def s_score():
    xs,L=room(); P=lineup(('TC','GR','LL','P4','PF'),xs); crate((-.52,.72,0),.25); peel((.35,.85,.01),.4,1.1); S=sweat(P['GR'],2); c=Cam(40)
    def u(t,k):
        q=glide(k)
        for i,p in enumerate(P.values()): onknees(p); s=ss(t,.5+.28*i,.9+.28*i)-ss(t,1.2+.28*i,1.6+.28*i); p.live(t+i*.4,(.1*(-1)**i,-.8),.45,yaw=.10*math.sin(t*.8+i*2),pitch=.42+.06*s,lean=.10+.03*s,k=.7); p.face(smile=-.7)
        S(t); cam_(c,(-1.95+2.0*q,-1.55+.12*math.sin(q*pi),1.46-.10*q),(-1.05+1.55*q,1.35,1.12),.03-.05*q,t)
    return u
@shot
def s_orange():
    room(('TC','GR','LL'),x0=0,ceil=False); p=bench(GRZ(hands=('relax','hold')),0); l=bench(LLO(),1.02); O=orange(None,(0,0,0),.062); crate((-.40,.80,0),.2); light('AREA',(-.6,-.4,2.0),20,'#ffe8d0',.5,(0,1.3,1.25)); c=Cam(46); H=V((.23,1.02,1.00))
    def u(t,k):
        q=glide(k); T=.66; w=ss(t,1.28,1.55); ph=min(1,(t%T)/(T*.74)) if t<T*2 else 1; hop=.46*4*ph*(1-ph)*(1-w); z=H+V((-.05*w,.10*w,-.10*w-.025*math.sin(cl(((t%T)/T-.74)/.26)*pi)*(t<T*2)))
        onknees(p); p.live(t,(.30+.45*w,.15+.9*hop*(1-w)),.05,yaw=.16+.26*w,pitch=-.05-.12*hop,k=.4,brow=.4); p.face(smile=.55,w=1.05); wh(p,1,z); p.eh[1]=V((.9,.5,-.6)); O.location=z+V((.0,-.045,.075+hop)); O.rotation_euler=(t*5*(1-w),t*3,0)
        onknees(l); l.live(t,(-.35,-.5),.35,yaw=-.10,pitch=.30,k=.5); cam_(c,(.10+.22*q,-.72+.16*q,1.30),(.16+.12*q,1.3,1.20),-.02+.03*q,t)
    return u
class Duo:   # бросок апельсина: ты слева, Льорис справа; время t идёт от замаха
    RL=.42; DU=.74
    def __init__(s,ceil=False,lk=1,crate_=True):
        s.w,s.L=room(('TC','GR','LL','P4'),x0=.0,ceil=ceil,lk=lk); x=s.w; s.g=bench(GRZ(hands=('relax','open')),-.58); s.l=bench(LLO(),.60); s.t=bench(TCH(),-1.62); s.p=bench(P4(),1.66); s.O=orange(None,(0,0,0),.062); crate_ and crate((-.95,.72,0),.2)
    def pos(s,t):
        a=V((-.13,.93,1.22)); b=V((.60,.985,1.10)); q=(t-s.RL)/s.DU; return a+(b-a)*q+V((0,0,4*.50*q*(1-q)))
    def u(s,t):
        g,l=s.g,s.l; RL,CT=s.RL,s.RL+s.DU; K=[(0,(-.32,1.02,1.00)),(.24,(-.37,1.14,.84)),(RL,(-.17,.94,1.17)),(RL+.18,(-.06,.90,1.12)),(RL+.75,(-.40,1.14,.63))]; h=key(t,K); hd=h+V((0,-.03,.075))
        o=hd if t<RL else s.pos(t) if t<CT else None; f=ss(t,.18,.50); q=cl((t-RL)/s.DU)
        onknees(g); g.live(t,(.55+.2*q,.15+.4*math.sin(q*pi)*(t<CT)),.05,yaw=.32+.10*q,pitch=-.08,lean=.05*ss(t,.1,.4)-.03*ss(t,.6,1),k=.4,brow=.35); g.face(smile=.6); wh(g,1,h); g.eh[1]=V((.9,.5,-.7))
        r=ss(t,.40,.78); cp=ss(t,CT-.09,CT); d=ss(t,CT+.25,CT+.75); gp=mix(.17,.086,cp); m=V((.60,1.0,1.10-.05*math.exp(-max(0,t-CT)*9)*(t>CT))).lerp(V((.60,1.10,.86)),d)
        ox=(o.x if o else .60); onknees(l); l.live(t,(-.75*(1-q)*f+.0,.25*math.sin(q*pi)-.45*(t>=CT)),.25*(1-f)+.02,yaw=-.34*(1-q)*f,pitch=.22*(1-r)-.04*r+.16*d,k=.4,brow=.6*r); l.face(smile=-.3+.75*ss(t,CT+.1,CT+.35))
        for i,s_ in enumerate((-1,1)): wh(l,i,mixv(V((.60+s_*.14,1.14,.63)),m+V((s_*gp,.0,-.02)),r)); l.eh[i]=V((s_*1,.35,-.55))
        s.O.location=o if o else m+V((0,-.012,.0)); s.O.rotation_euler=(t*7*(t<CT)+CT*7*(t>=CT),t*3 if t<CT else CT*3,0)
        for i,p in enumerate((s.t,s.p)): onknees(p); p.live(t+i,(.2-.5*i,-.7),.45,pitch=.40,yaw=.1-.2*i,k=.5); p.face(smile=-.6)
@shot
def s_throw():
    D=Duo(); c=Cam(35)
    def u(t,k): D.u(t); q=glide(k); cam_(c,(-.12+.20*q,-1.95+.10*q,1.42),(.0+.05*q,1.2,1.20),-.02+.03*q,t)
    return u
@shot
def s_throwtv():   # картинка для монитора: горизонтальный кадр того же броска
    D=Duo(); c=Cam(36)
    def u(t,k): D.u(t); c.look((0,-1.05,1.36),(.0,1.3,1.18),0,64)
    return u
@shot
def s_catch():
    D=Duo(lk=1); light('AREA',(.2,-.5,2.0),18,'#ffe8d0',.5,(.6,1.3,1.25)); RL=light('AREA',(2.2,-1.2,2.2),0,'#ff2a1c',.8,(.6,1.3,1.2)); d=T0['catch']-T0['throw']; c=Cam(46)
    def u(t,k):
        D.u(t+d); l=D.l; q=glide(k); a=ss(t,.84,1.02); l.look(.75*a,.12*a-.35*(1-a)*(t>.2),.0+.1*(1-a),0,.7*a); l.head.rotation_euler=(.10*(1-a)-.04*a,0,.30*a); a>.02 and l.face(smile=.45-.95*a); RL.data.energy=55*max(0,math.sin((t-.86)*9))*(t>.86); cam_(c,(.40+.22*q,-.62+.22*q,1.36),(.60,1.3,1.18),.02-.03*q,t)
    return u
# ================================================================ ВХОД
@shot
def s_door():
    sky('#0c1024',.35); op=doorset(); rfloor(12,9,-2); b=beacon((1.32,2.0,2.66),60); p=GEN(); p.root.location=(0,4.4,0); BK=light('AREA',(0,6.2,2.2),260,'#e8f0ff',1.2,(0,2,.8)); light('AREA',(-1.8,-1.5,2.6),60,'#7f9cff',1.2,(0,2,1)); dc=dcloud(9,1.0,3,'#aab8e0',.22,1.8); c=Cam(36)
    def u(t,k):
        o=eo(cl((t-1.12)/.85)); op(o*(1+.05*math.sin(max(0,t-1.9)*18)*math.exp(-max(0,t-1.9)*5))); b(t); p.live(t,(0,.0),.35,k=.2,blink=False,anger=.6); p.face(smile=-.6); dc(t-1.14,(0,1.9,.35),1,(0,-.8,0)); BK.data.energy=260*o; q=glide(k); s=shk(t,1.12,.012,8); cam_(c,(-.25+.25*q,-2.7+.95*q,1.05+.12*q+s),(.02,2.4,1.28),.03-.03*q,t)
    return u
@shot
def s_walkin():
    sky('#0c1024',.35); op=doorset(); op(1); rfloor(12,9,-2); b=beacon((1.32,2.0,2.66),70); p=GEN(); light('AREA',(.8,-.6,.9),26,'#ffd0b0',.7,(0,1.5,.4)); light('AREA',(-1.5,-1.2,2.4),60,'#8fb0ff',1,(0,1.5,1.2)); c=Cam(38)
    def u(t,k):
        ph=t/.62; y=3.15-1.02*t; b(t+.3); bob=march(p,ph*.5+.1,.24); p.root.location=(0,y,0); p.live(t,(0,.05),.30,k=.15,blink=False,anger=.6,dz=bob); p.face(smile=-.6); q=glide(k); z=ss(t,.55,1.36); cam_(c,(.36-.10*q,y-1.62-.34*z,.26+.65*z),(0,y,.34+.98*z),.05-.05*q,t)
    return u
@shot
def s_gen():
    sky('#0c1024',.35); op=doorset(y=2.6); op(1); b=beacon((1.22,2.4,2.66),70); p=GEN(); p.root.location=(0,1.0,0); light('AREA',(-1.0,-.9,1.9),60,'#ffe6cc',.7,(0,1,1.35)); RD=light('AREA',(1.6,.5,1.7),0,'#ff2a1c',.6,(0,1,1.4)); c=Cam(44)
    def u(t,k):
        b(t); a=ss(t,.25,1.35); q=glide(k); RD.data.energy=60*(.12+.88*max(0,math.sin(t*9))**1.5); p.L=V((-.24,-.10,.74)); p.R=mix(V((.24,-.10,.74)),V((.285,-.16,1.66)),ss(t,.75,1.05)-ss(t,1.3,1.62)); p.eh=[V((-1,.5,-.3)),V((1,.1,-.3))]; p.live(t,(-.75+1.5*a,-.25),.30,yaw=-.50+.95*a,pitch=.02,k=.2,anger=.55,brow=-.1); p.face(smile=-.55); cam_(c,(.42-.55*q,-.82+.22*q,1.02+.10*q),(.0,1.0,1.36),-.05+.07*q,t)
    return u
@shot
def s_freeze():
    xs,L=room(('TC','GR','LL'),ceil=False,w=.86); xs=[-.62,0,.62]; P=lineup(('TC','GR','LL'),xs,LL=dict(hands=('open','hold'))); C=[cheeks(p) for p in P.values()]; S=[sweat(p,2) for p in P.values()]; O=orange(None,(0,0,0),.062); SHD=box((.62,.03,2.4),(0,0,1.3),mat('#000000'),0); SHD.visible_camera=False; K_=light('AREA',(0,-2.6,1.9),75,'#ffe6cc',.35,(0,1.4,1.2)); [setattr(l.data,'energy',l.data.energy*.45) for l in L]; c=Cam(32)
    def u(t,k):
        q=glide(k); x=-1.5+3.0*ss(t,.0,1.55)
        for i,(n,p) in enumerate(P.items()): onknees(p); e=cl((x*.9-p.root.location.x)*1.1,-.95,.95); p.live(0,(e,.05),.0,k=0,blink=False,brow=.9,pitch=-.03,yaw=e*.05); p.root.location.x=xs[i]+.0035*math.sin(t*70+i); p.face(smile=-.4,w=.5); C[i](ss(t,.02,.26)*(1+.05*math.sin(t*9+i))); S[i](t*.6+.2*i)
        l=P['LL']; wh(l,0,(xs[2]-.12,1.05,.92)); wh(l,1,(xs[2]+.10,1.05,.92)); O.location=(xs[2]-.01,1.01,.96); SHD.location=(x*.62,-.9,1.3); cam_(c,(-.10+.20*q,-1.75+.35*q,1.36),(0,1.3,1.16),.02-.03*q,t)
    return u
# ================================================================ ТРЕНЕР
@shot
def s_coach1():
    room(('P4','MB','PF'),lk=1); k_=COA(hands=('hold','point')); k_.root.location=(.26,.62,0); B=clipb(); g=GEN(hands=('relax','relax')); g.root.location=(-.37,-.55,0); g.root.rotation_euler=(0,0,pi-.12); S=sweat(k_,2); light('AREA',(.9,-.9,2.0),34,'#ffe8d0',.5,(.26,.6,1.4)); c=Cam(42)
    def u(t,k):
        q=glide(k); a=ss(t,.18,.60); d=ss(t,1.12,1.45); k_.root.location.y=.62-.10*ss(t,0,.5); f=a*(1-.55*d); k_.live(t,(-.45,.12),.05,yaw=-.22,pitch=-.05+.12*d,k=.5,brow=.7-.2*d,dz=.008*math.sin(t*50)*d*.3); k_.face(smile=-.2-.4*d,open=.55*ss(t,.35,.55)*(1-d)*(.7+.3*math.sin(t*16)),w=.8); k_.L=V((-.14,-.27,1.02)); k_.R=mix(V((.26,-.16,.86)),V((.20,-.27,1.44)),f); k_.eh=[V((-1,.2,-.6)),V((1,.1,-.7))]; k_.solve(); k_.hr[1]=(pi,0,0) if 0 else None
        bpy.context.view_layer.update(); B.location=k_.body.matrix_world@V((-.03,-.285,1.06)); B.rotation_euler=(-.25,0,-.15); S(t,d>.3); g.live(t,(0,0),.2,yaw=.10,k=.2); cam_(c,(-.02+.10*q,-2.15+.28*q,1.56),(.10,.6,1.36),.02-.03*q,t)
    return u
@shot
def s_flick():
    room(('P4','MB','PF')); g=GEN(hands=('relax','flat')); g.root.location=(0,.55,0); light('AREA',(-.9,-1.0,1.9),44,'#ffe8d0',.5,(0,.5,1.45)); c=Cam(41)
    def u(t,k):
        w=.5-.5*math.cos(cl((t-.12)/.62)*2*2*pi); g.L=V((-.25,-.08,.74)); g.R=V((.235+.15*w,-.29,1.36-.06*w)); g.eh=[V((-1,.4,-.4)),V((.7,.35,-1))]; g.live(t,(.35,-.12),.50,yaw=.10,pitch=.0,k=.2,anger=.15,brow=.15,blink=False); g.face(smile=-.35); q=glide(k); cam_(c,(.14-.06*q,-1.25+.10*q,1.42),(.11,.55,1.38),-.02+.02*q,t)
    return u
@shot
def s_coach2():
    sky('#0c1024',.35); op=doorset(); op(1); rfloor(12,9,-2); p=COA(hands=('relax','hold')); p.root.rotation_euler=(0,0,pi); B=clipb(p.body,(.0,.0,0)); g=GEN(); g.root.location=(-.56,.45,0); g.root.rotation_euler=(0,0,pi*.80); light('AREA',(-1.3,-1.6,2.5),80,'#c8d8ff',1.1,(0,1.6,1)); dc=dcloud(6,.6,5,'#aab8e0',.18,1.2); c=Cam(38)
    def u(t,k):
        y=1.55+1.95*t+.35*ss(t,.1,.6); bob=march(p,t/.44+.2,.25); p.root.location=(.16*(1-ss(t,0,.6)),y,0); p.live(t,(0,-.3),.2,pitch=.18,lean=.13,k=.4,dz=bob); B.location=(.20,-.12,1.02); B.rotation_euler=(.1,.35,.9); p.R=V((.24,-.16,.98)); w=ss(t,.80,1.20); op(1-w+.05*math.sin(max(0,t-1.18)*30)*math.exp(-max(0,t-1.18)*9)); dc(t-1.18,(0,2.0,.2),1,(0,-.5,0))
        g.live(t,(.3,0),.45,yaw=.35-.25*ss(t,.9,1.3),k=.2); q=glide(k); s=shk(t,1.19,.012); cam_(c,(.30-.12*q,-2.2+.18*q,1.38+s),(.02,2.2,1.20),.02-.02*q,t)
    return u
# ================================================================ ДОСКА
class HandDraw:   # рука генерала с маркером: ведёт кончик маркера
    def __init__(s,s_=1.15): s.g=armprop('hold','c_mgs','skin_k1',1); s.g.scale=(s_,)*3; IK(cyl(.0135,.15,(-.03,-.035,-.13),mat('#f2efe6',rough=.4),s.g,seg=14),.004); IK(cyl(.0145,.05,(-.03,-.035,-.21),mat('#c8242c',rough=.4),s.g,seg=14),.004); s.o=V((-.03,-.035,-.245))*s_
    def u(s,tip,d=(-.45,.62,.42),roll=.2): orient(s.g,d,roll); s.g.location=V(tip)-(s.g.rotation_quaternion@s.o)
def bdwall(y=.72,wood=True):   # стена за доской
    box((9,.1,5),(0,y+.05,1.5),mat(tex='mb_wall',rough=.85),0,uv=.5); [box((9,.012,.07),(0,y-.006,z),mat(c,rough=.8),0) for z,c in((2.52,'#2a4aa0'),(2.45,'#f0ece2'),(2.38,'#c8242c'))]
def bscene(loc=(0,.62,1.42),s=.80,wall=True):
    sky('#0c1024',.5); wall and bdwall(loc[1]+.10); rfloor(); g,MG=board(loc); g.scale=(s,)*3; light('AREA',(-1.5,-2.2,2.9),95,'#fff0dc',1.0,(0,.6,1.4)); light('AREA',(1.8,-1.4,1.6),30,'#7fa8ff',1.0,(0,.6,1.4)); return g,MG
ORDB=[2,3,4,5,6,8,7,9,11,1]
def arrows(g,c='#ffd23a'):
    AR=[]; tgt=V(bpt(*FORM[10],-.040))
    for i,k in enumerate(ORDB):
        a=V(bpt(*FORM[k],-.040)); h=(.16,-.10,.12,-.06,.10,-.05,.10,.16,-.20,.05)[i]; P=curve(a,tgt,h); L=sum((q-p).length for p,q in zip(P,P[1:])); n=max(3,int(len(P)*(1-.150/L))); st=max(1,int(len(P)*(.11/L))); AR.append(Arrow(P[st:n],g,c,.0125,.050))
    return AR
@shot
def s_board1():
    g,MG=bscene(); AR=arrows(g); HD=HandDraw(); c=Cam(34)
    def u(t,k):
        U=[cl(ss(t,.12+.055*i,1.30+.058*i)) for i in range(10)]; [a.k(x) for a,x in zip(AR,U)]; q0=AR[4].at(U[4])[0]; tip=V(g.location)+q0*.8; w=ss(t,1.50,1.95); HD.u(tip+V((.0+.5*w,-.02-.35*w,-.35*w))); [setattr(MG[k_],'scale',(1+.16*math.sin(cl((t-.05-.05*i)/.25)*pi),)*3) for i,k_ in enumerate(ORDB)]
        q=glide(k); cam_(c,(-.22+.36*q,-2.75+.30*q,1.50),(.0+.06*q,.6,1.40),.03-.05*q,t)
    return u
@shot
def s_board2():
    g,MG=bscene(); AR=arrows(g); HD=HandDraw(); m=MG[10]; CR=[(-.105,.075),(-.150,.245),(-.062,.165),(0,.285),(.062,.165),(.150,.245),(.105,.075),(-.105,.075)]; b0=V(bpt(*FORM[10],-.055)); P=[]; [P.extend([b0+V((a[0]+(b[0]-a[0])*i/6,0,a[1]+(b[1]-a[1])*i/6)) for i in range(6)]) for a,b in zip(CR,CR[1:])]; P.append(b0+V((CR[-1][0],0,CR[-1][1]))); K=Arrow(P,g,'#ffcf30',.0135,.001); K.h.scale=(0,0,0); st=[.06+.085*i for i in range(10)]; tr=V(g.location)+b0*.8; c=Cam(42)
    def u(t,k):
        [a.k(.55+.45*ei(t,s-.28,s)) for a,s in zip(AR,st)]; j=sum(math.exp(-(t-s)*16)*math.sin((t-s)*42) for s in st if t>s); m.scale=(1+.10*j,1,1+.10*j); v=ss(t,1.0,1.72); K.k(v); tip=V(g.location)+K.at(v)[0]*.8; a=ss(t,.78,1.0); z=ss(t,1.76,2.05); HD.u(tip+V((.45*(1-a)+.4*z,-.25*(1-a)-.25*z,-.35*(1-a)-.3*z))); q=glide(k); cam_(c,(tr.x-.30+.34*q,-1.05+.42*q,tr.z-.06+.06*q),(tr.x-.04+.04*q,.6,tr.z+.02+.05*q),-.04+.05*q,t)
    return u
@shot
def s_rulebig():
    sky('#0c1024',.3); room(('P4','MB','PF'),lk=0,k=.5,ceil=False); g=GEN(hands=('relax','point')); g.root.location=(0,.5,0); light('AREA',(-.9,-1.0,1.9),52,'#ffe8d0',.5,(0,.5,1.45)); R=light('AREA',(1.4,.7,1.9),60,'#ff2a1c',.5,(0,.5,1.4)); c=Cam(48)
    def u(t,k):
        a=ss(t,.10,.55); b=ss(t,1.05,1.35); g.L=V((-.25,-.08,.74)); h=math.sin(cl((t-.62)/.28)*pi)*.05+math.sin(cl((t-1.12)/.26)*pi)*.05; g.R=mix(V((.26,-.16,.80)),V((.215+h*.4,-.36-h*.5,1.36)),a); g.eh=[V((-1,.4,-.4)),V((1,-.1,-.5))]; g.solve(); g.live(t,(.0,-.05),.30-.12*b,yaw=.03,pitch=.05*b,k=.15,anger=.5,blink=False,brow=.25*b); g.face(smile=-.4+.7*b); q=glide(k); cam_(c,(.12-.10*q,-1.45+.42*q,1.30),(.02,.5,1.20+.02*q),.02-.02*q,t)
    return u
@shot
def s_hugoq():
    room(('GR','LL','P4'),w=.86); xs=[-.62,0,.62]; P=lineup(('GR','LL','P4'),xs); light('AREA',(-.2,-1.0,2.2),26,'#ffe8d0',.5,(0,1.4,1.2)); c=Cam(36)
    def u(t,k):
        a=ss(t,.18,.85); w=.02*math.sin(t*22)*a; e=ss(t,.45,.72); q=glide(k)
        for i,(n,p) in enumerate(P.items()):
            onknees(p); s=(1,0,-1)[i]
            if n=='LL': p.live(t,(.25,.25),.0,yaw=.06,pitch=.02-.05*a,k=.5,brow=.8); p.face(smile=-.35,w=.8); p.R=mix(V((.13,-.35,.812)),V((.27+w,-.18,1.70)),a); p.eh[1]=V((1,.0,-.6))
            else: p.live(t+i,(s*.95*e,.1*e-.5*(1-e)),.05+.3*(1-e),yaw=s*.45*e,pitch=.18*(1-e),k=.4,brow=.8*e,side=-s*-.10*ss(t,.75,1.2)); p.face(smile=-.4,open=.35*ss(t,.70,.85),w=.7)
        cam_(c,(.16-.22*q,-1.78+.32*q,1.42),(0,1.3,1.22),-.02+.03*q,t)
    return u
@shot
def s_goalk():
    room(('GR','LL','P4'),w=.86); xs=[-.62,0,.62]; P=lineup(('GR','LL','P4'),xs); light('AREA',(-.5,-.4,2.1),24,'#ffe8d0',.45,(0,1.4,1.3)); S=sweat(P['LL'],3); c=Cam(46); F=light('AREA',(1.6,-1.6,2.0),0,'#ff2a1c',.8,(0,1.3,1.2)); W=[('А',.09,.17),('если',.23,.42),('удар',.52,.66),('от',.7,.76),('ворот',.8,1.20)]
    def u(t,k):
        q=glide(k); op=max(talk(t,a,b+.05,6) for _,a,b in W); y=ss(t,1.10,1.60)
        for i,(n,p) in enumerate(P.items()):
            onknees(p); s=(1,0,-1)[i]
            if n=='LL': p.live(t,(.10+.3*math.sin(t*3),.20),.0,yaw=.05*math.sin(t*2.2),pitch=-.02,roll=.06*math.sin(t*2.6),k=.5,brow=.95-.2*y); p.face(smile=-.25-.5*y,open=op,w=.82); p.R=V((.27+.018*math.sin(t*20),-.18,1.70-.10*y)); p.eh[1]=V((1,.0,-.6))
            else: p.root.location.x=xs[i]-s*.34*y; p.live(t+i,(s*.95*(1-y)-s*.6*y,.1),.05,yaw=s*.45*(1-y)-s*.25*y,k=.4,brow=.8,side=-s*.10*(1-y)); p.face(smile=-.5+.2*y,open=.2*(1-y),w=.7)
        S(t); cam_(c,(-.20+.24*q,-.92+.30*q,1.42),(.03,1.3,1.32),.02-.03*q,t)
    return u
@shot
def s_longer():   # стрелка не влезает на доску: уходит на стену, обходит её кругом и возвращается к десятке
    g,MG=bscene((0,.62,1.62),.80); k0=V(bpt(*FORM[1],-.040)); X=1.50; Z0,Z1=-1.16,1.20; tx=bpt(*FORM[10]); P0=[k0+V((-.10,0,0)),V((-X,-.040,0)),V((-X,-.040,Z0)),V((X,-.040,Z0)),V((X,-.040,Z1)),V((tx.x,-.040,Z1)),V((tx.x,-.040,tx.z+.17))]; P=[P0[0]]; r=.22
    for a,b,d in zip(P0,P0[1:],P0[2:]):
        u1=(a-b).normalized(); u2=(d-b).normalized(); r_=min(r,(a-b).length*.5,(d-b).length*.5); A1=b+u1*r_; B1=b+u2*r_; n=max(2,int((A1-P[-1]).length/.08)); s=P[-1]; P+=[s.lerp(A1,i/n) for i in range(1,n+1)]; P+=[A1.lerp(b,q).lerp(b.lerp(B1,q),q) for q in np_(.1,1,9)]
    n=8; s=P[-1]; P+=[s.lerp(P0[-1],i/n) for i in range(1,n+1)]; AR=Arrow(P,g,'#ff3a30',.021,.075); HD=HandDraw(1.3); c=Cam(32)
    def u(t,k):
        v=.02+.98*(.10*ss(t,.10,.5)+.90*ss(t,.35,2.42)); tip=AR.k(v); w=V(g.location)+tip*.8; z=ss(t,2.44,2.80); HD.u(w+V((.02+.5*z,-.03-.3*z,-.4*z))); q=ss(t,.25,1.5); f=ss(t,1.9,2.8); j=math.exp(-max(0,t-2.42)*9)*math.sin(max(0,t-2.42)*40)*(t>2.42); MG[10].scale=(1+.35*j,1,1+.35*j)
        C0=V((w.x*.80,.6,w.z)); C1=V((w.x*.34,.6,1.55+.18*(w.z-1.55))); tg=C0.lerp(C1,q).lerp(V((.02,.6,1.58)),f*.7); d=mix(1.15,3.95,q); cam_(c,(tg.x*.9,.6-d-.12*k,tg.z+.02),tuple(tg),.04-.06*k,t)
    return u
# ================================================================ МАТЧ (ворота справа, +X)
def field(k=1,gk=True,far=True,**kw):
    stadium(k,cp=kw.pop('cp',13),ce=kw.pop('ce',.75)); s=flood(1.0*k); g,b=goal((52.5,0,0),-pi/2); return g,b,s
def kick(p,q,amp=1):   # удар правой: q 0 замах назад .. .5 удар .. 1 вынос вперёд
    y=mix(.42,-.46,ss(q,.0,.75))*amp; z=.12+.10*math.cos(q*pi)**2+.34*ss(q,.5,1)*amp; p.stand(ly=.04,ry=y,rz=max(.03,z),hip=.72); p.L=V((-.36,-.26*(1-q)-.02,1.06+.12*q)); p.R=V((.38,.10+.10*q-.2*(1-q),1.0+.1*(1-q))); p.eh=[V((-.7,.7,-.3)),V((.7,.7,-.3))]
def torsoL(p,t,**k): p.live(t,dz=-.04,**k)
@shot
def s_goal1():
    field(cp=30,ce=1.0); B=ball(None,(41.5,0,.115)); p=M10(); light('AREA',(43.6,-1.6,2.2),130,'#fff4e0',1.2,(41,0,1)); a=ARG(); a.root.location=(33.0,2.3,0); a.root.rotation_euler=(0,0,pi/2); fl=flashes(60,3,(-30,30),0); [None]; R=random.Random(7); FL=[(sph(.28,(0,0,-90),emat('#ffffff',14),seg=6),(-58-R.random()*22,R.uniform(-34,34)),R.random()*2,R.uniform(.7,1.7)) for _ in range(60)]; c=Cam(34)
    def u(t,k):
        r=max(0,t-.42); x=36.4+ (3.6*r+1.6*r*r); run_=ss(t,.40,.70); p.root.location=(x,-.25+.10*min(1,r),0); p.root.rotation_euler=(0,0,pi/2)
        POSE=dict(L=(-.24,-.10,.86),R=(.24,-.10,.86)); runlive(p,t,r*2.05+.05,lean=.24,look=(0,-.1),w=1-run_,plean=.02,amp=.34,pose=POSE); p.look(0,-.05,.14,0,0,.7); p.face(smile=-.5)
        a.live(t,(.2,0),k=.6); q=glide(k); B.rotation_euler=(.4,.3,0)
        for o,(X,Y),f,d in FL: o.location=(X,Y,3+(-58-X)*.66*1.0+1.6) if ((t+f)%d)<.05 else (0,0,-90)
        cam_(c,(44.4-.5*q,.62-.30*q,.34+.10*q),(38.5,-.10,.98),.05-.06*q,t,.01)
    return u
@shot
def s_kick1():
    g,b,s=field(); B=ball(None,(41.5,0,.115)); p=M10(); G=ARG(True); L=light('AREA',(38.0,2.2,2.6),160,'#fff4e0',1.2,(41,0,1.2)); c=Cam(30); HT=.30; FT=.50; E=V((54.0,2.35,1.55))
    def u(t,k):
        q=cl((t-.02)/.62); kick(p,q); x=40.95+.35*ss(t,0,.5); ce=ss(t,.98,1.25); jump=.34*math.sin(cl((t-1.02)/.52)*pi); p.root.location=(x,-.18,jump); p.root.rotation_euler=(0,0,pi/2)
        if ce>0: L0,R0=V(p.L),V(p.R); p.L=L0.lerp(V((-.30,-.12,1.72)),ce); p.R=R0.lerp(V((.30,-.12,1.72)),ce); p.stand(ly=.05+.10*ce,lz=.10*ce,ry=mix(-.46,-.10,ce),rz=mix(.40,.14,ce),hip=.74)
        p.live(t,(0,.1),lean=.16-.30*ss(t,.2,.5)+.14*ce,k=.3,dz=-.03); p.face(smile=.6*ce,open=.7*ce)
        f=cl((t-HT)/FT); P=V((41.5,0,.115)).lerp(E,f)+V((0,0,.55*4*f*(1-f)*.6)); d=t-HT-FT
        if d>0: P=V((54.0-.55*(1-math.exp(-d*4)),2.35+.1*d,max(.115,1.55-4.2*d*d))) 
        B.location=P; B.rotation_euler=(0,(t-HT)*22*(t>HT and 1)*(1 if f<1 else 0)+(f>=1)*11,0); b(-2.35,1.55,.62*math.exp(-max(0,d)*2.2)*ss(d,0,.05) if d>0 else 0,.10*math.exp(-max(0,d)*2.4)*(d>0),max(0,d))
        dv=ss(t,HT-.02,HT+.62); G.root.location=(52.0,-1.7*dv,.62*math.sin(dv*pi*.8)*1.0); G.root.rotation_euler=(-1.25*dv*0,1.30*dv,-pi/2); G.stand(ly=.05,ry=-.12*dv,rz=.12*dv); G.L=mix(V((-.36,-.2,1.0)),V((-.16,-.12,1.80)),dv); G.R=mix(V((.36,-.2,1.0)),V((.18,-.12,1.80)),dv); G.live(t,(0,0),k=.2,brow=.8); G.face(open=.5*dv)
        z=ss(t,.22,1.02); q=glide(k); cam_(c,(38.1+4.3*z+.5*q,.50+.45*z,1.12+.04*z),(46+7.6*z,.12+.35*z,1.02+.14*z),-.05+.06*q,t,.012)
    return u
@shot
def s_goal2():   # удар слёта, замедленно
    field(); p=M10(); B=ball(); light('AREA',(40.6,-1.4,2.8),170,'#fff4e0',1.2,(41,2.4,1)); light('AREA',(38.6,.2,1.8),50,'#8fb4ff',1.0,(41,2.4,1)); a=ARG(); a.root.location=(43.2,5.0,0); a.root.rotation_euler=(0,0,-.2); HIT=1.02; c=Cam(36); H=V((41.62,1.62,.98))
    def u(t,k):
        s=ss(t,.30,HT_:=HIT); w=ss(t,HIT-.02,HIT+.38); q=glide(k); up=.10*math.sin(cl((t-.55)/1.0)*pi)
        p.root.location=(41.05,2.35,up); p.root.rotation_euler=(0,-.10-.52*s,.30+.55*s); ky=mix(mix(.10,.46,ss(t,.2,.72)),-.42,ss(t,.70,HIT+.04)); kz=mix(mix(.0,.26,ss(t,.2,.72)),.62,ss(t,.70,HIT+.06)); p.stand(ly=.02,ry=ky,rz=kz,rx=.26*s,hip=.72); p.L=V((-.46,-.10-.12*s,1.12+.18*s)); p.R=V((.44,.16,1.06)); p.eh=[V((-.4,.8,-.4)),V((.4,.8,-.4))]; p.live(t,(.35,.10-.2*s),side=.10*s,lean=.06-.20*w,twist=.22-.62*s,yaw=.12,pitch=.05,k=.3,anger=.4,dz=-.04,blink=False); p.face(smile=-.2,open=.45*ss(t,HIT-.2,HIT)-.2*w)
        if t<HIT: u_=t/HIT; P=V((41.9,.2,2.9)).lerp(H,u_)+V((0,0,.55*u_*(1-u_)))
        else: d=t-HIT; P=H+V((.70*d,-4.1*d,.30*d-.2*d*d))
        B.location=P; B.rotation_euler=(t*5+(t>HIT)*(t-HIT)*12,t*2,0); a.live(t,(-.3,.1),k=.5,brow=.9); a.face(open=.5*w); cam_(c,(42.6-1.5*q,-1.15+.15*q,.72+.18*q),(41.15,2.1,1.02+.06*q),.10-.12*q,t,.01)
    return u
@shot
def s_pen():   # пенальти из-за сетки
    g,b,s=field(cp=30,ce=1.0); p=M10(); G=ARG(True); B=ball(None,(43.6,0,.115)); G.root.rotation_euler=(0,0,-pi/2); light('AREA',(50.6,-1.0,3.0),150,'#fff4e0',1.4,(52.3,0,1)); light('AREA',(45.5,2,3),260,'#fff4e0',1.4,(43,0,1)); HT=.92; FT=.50; E=V((54.20,.72,1.52)); CF=[(plane(.10,.07,(0,0,-9),mat(cc,rough=.8,emit=.3,ecol=cc)),V((R.uniform(-2.6,2.6),R.uniform(-2.4,2.6),R.uniform(2.6,4.4))),R.random()*6) for R in(random.Random(5),) for cc in('#2a4aa0','#f0ece2','#c8242c')*18]; c=Cam(42)
    def u(t,k):
        r=max(0,t-.12); x=min(43.05,40.1+2.2*r+1.9*r*r); q=cl((t-HT+.28)/.60); w=ss(t,HT-.34,HT-.22); p.root.location=(x,-.18,0); p.root.rotation_euler=(0,0,pi/2)
        if w<1: runlive(p,t,r*1.9,lean=.2,amp=.32)
        if w>0:
            h0=(V(p.L),V(p.R)); p.blend=(p._st,1-w); kick(p,q); p.blend=None; p.L=h0[0].lerp(V(p.L),w); p.R=h0[1].lerp(V(p.R),w); p.live(t,(0,0),lean=.2+(-.04-.28*q)*w,k=.3,dz=-.04*w)
        p.face(smile=-.3)
        f=cl((t-HT)/FT); P=V((43.6,0,.115)).lerp(E,f)+V((0,0,.9*f*(1-f))); d=t-HT-FT
        if d>0: P=V((54.20-.62*(1-math.exp(-d*3.2)),.72,max(.115,1.52+.3*d-4.4*d*d)))
        B.location=P; B.rotation_euler=(0,(t-HT)*16*(t>HT) if f<1 else 8,0); b(-.72,1.52,.55*math.exp(-max(0,d)*1.9)*ss(d,0,.05) if d>0 else 0,.09*math.exp(-max(0,d)*2.2)*(d>0),max(0,d))
        dv=ss(t,HT-.05,HT+.62); G.root.location=(52.2,-.52-1.4*dv,.55*math.sin(dv*pi*.8)); G.root.rotation_euler=(0,1.25*dv,-pi/2); G.stand(ly=.05,ry=-.1*dv,rz=.1*dv); G.L=mix(V((-.38,-.2,1.02)),V((-.16,-.12,1.80)),dv); G.R=mix(V((.38,-.2,1.02)),V((.18,-.12,1.80)),dv); G.live(t,(0,0),k=.2)
        for o,v,ph in CF: h=v.z-1.15*max(0,d-.05); o.location=(56.6+v.x*.35-1.2,v.y+.12*math.sin(t*4+ph),h) if d>.05 else (0,0,-9); o.rotation_euler=(t*5+ph,t*3,ph)
        z=glide(k); s_=shk(t,HT+FT,.03,7); cam_(c,(56.8-.30*z,.60-.25*z,1.22+s_),(44,.10,1.22-.10*z),-.03+.04*z,t,.012)
    return u
@shot
def s_sad():
    field(ce=.6); p=M10(); p.root.location=(0,0,0); light('AREA',(-1.2,-1.8,2.6),80,'#e8f0ff',1,(0,0,1.4)); R=random.Random(3); CF=[(plane(.045,.03,(0,0,-9),mat(cc,rough=.8,emit=.35,ecol=cc)),V((R.uniform(-1.5,1.5),R.uniform(-1.2,1.8),R.random()*2.6)),R.random()*6) for i in range(60) for cc in(('#8fd0f4','#ffffff')[i%2],)]; c=Cam(46)
    def u(t,k):
        a=ss(t,.05,.7); p.L=V((-.25,-.12,.88)); p.R=V((.25,-.12,.88)); p.eh=[V((-1,.35,.05)),V((1,.35,.05))]; p.live(t,(-.15,-.6*a),.10+.35*a,yaw=.18-.10*a,pitch=.04+.34*a,lean=.03+.05*a,k=.5,brow=.5*a); p.face(smile=-.9)
        for o,v,ph in CF: o.location=(v.x+.08*math.sin(t*2+ph),v.y,.4+(v.z-.65*t)%2.6); o.rotation_euler=(t*4+ph,t*3+ph,ph)
        q=glide(k); cam_(c,(.55-.30*q,-1.95+.28*q,1.40),(0,0,1.36-.05*q),.02-.03*q,t)
    return u
# ================================================================ ВИДЕОПОВТОР
@shot
def s_bag():
    room(('LL','GR','TC'),ceil=False,lk=1); p=bench(GRZ(hands=('hold','hold')),0); bagb((.02,.72,0),.10); SHM=mat(tex='k_nv',rough=.95,bump=.4); s1=IK(sph(.115,(0,0,0),SHM,None,(1.15,.7,.8),20),.006); s2=IK(sph(.075,(0,0,0),mat('#f0ece2',rough=.95),None,(1.2,.8,.9),16),.005); l=light('AREA',(-.8,-.6,2.2),30,'#ffe8d0',.5,(0,1.2,1.0)); R=light('AREA',(.6,-1.6,2.3),0,'#ff2a1c',.8,(0,1.2,1.2)); c=Cam(42)
    def u(t,k):
        a=ss(t,.10,.55); b=ss(t,.82,.98); q=glide(k); z=1.02-.46*a+.02*math.sin(t*18)*(1-b)*a; m=V((.02,mix(.96,.80,a),z)); legsit(p,0,-.05); legsit(p,1,.05); p.live(t,(.0+.25*b,-.85*(1-b)+.35*b),.30*(1-b),yaw=.12*b,pitch=.42*(1-b)-.06*b,lean=.20*(1-b)+.02,k=.4,brow=.9*b); p.face(smile=-.55,open=.30*b); wh(p,0,m+V((-.13,.0,.04))); wh(p,1,m+V((.13,.0,.04))); p.eh=[V((-1,.4,-.3)),V((1,.4,-.3))]; e=ei(cl((t-.52)/.24)); s1.location=(m+V((0,0,-.02))).lerp(V((-.02,.74,.27)),e); s1.scale=(1.15-.2*e,.7,.8-.1*e); s1.rotation_euler=(.2,.3*math.sin(t*9)*(1-b),0); s2.location=(.10,.70,.30); R.data.energy=70*b*(.6+.4*math.sin(t*20)); l.data.energy=30*(1-.5*b); cam_(c,(.55-.30*q,-.95+.20*q,1.62-.10*q),(.03,1.05,.84+.14*b),-.03+.04*q,t)
    return u
@shot
def s_varr():   # жест «видеоповтор»: чертит в воздухе экран
    sky('#0c1024',.35); op=doorset(y=2.6); op(1); b=beacon((1.22,2.4,2.66),50); p=GEN(hands=('point','point')); p.root.location=(0,1.0,0); light('AREA',(-1.0,-.9,1.9),52,'#ffe6cc',.7,(0,1,1.35)); GL=light('AREA',(0,.40,1.25),0,'#58e0ea',.6,(0,1,1.45)); X,Z0,Z1,Y=.265,1.18,1.55,.52
    LN=[]; M_=emat('#7ff4ff',7)
    for s in(-1,1): P=[V((0,Y,Z1))]+[V((s*X*i/6,Y,Z1)) for i in range(1,7)]+[V((s*X,Y,Z1-(Z1-Z0)*i/8)) for i in range(1,9)]+[V((s*X*(1-i/6),Y,Z0)) for i in range(1,7)]; o=tube([tuple(q) for q in P],.0085,M_,res=2); o.data.bevel_factor_mapping_end='SPLINE'; L=[0]; [L.append(L[-1]+(d-a).length) for a,d in zip(P,P[1:])]; LN.append((o,P,L))
    def at(P,L,u): d=cl(u)*L[-1]; i=max(j for j in range(len(P)-1) if L[j]<=d+1e-9); return P[i].lerp(P[i+1],(d-L[i])/(L[i+1]-L[i]))
    SC=emat('#ffffff',1.5,.92,tex='mb_rew').copy(); s_=plane(2*X-.01,Z1-Z0-.01,(0,Y+.004,(Z0+Z1)/2),SC); c=Cam(42)
    def u(t,k):
        b(t); v=ss(t,.28,1.30); w=ss(t,1.32,1.62); q=glide(k); p.live(t,(0,-.15*(1-w)),.30-.12*w,k=.2,anger=.5,pitch=.03,blink=False); p.face(smile=-.45+.5*ss(t,1.5,1.9))
        for i,(o,P,L) in enumerate(LN): o.data.bevel_factor_end=max(.001,v); o.hide_render=v<.005; h=at(P,L,v)+V((0,-.01,0)); r=mix(V(((-1,1)[i]*.27,.90,.76)),h+V(((-1,1)[i]*.02,.15,-.05)),ss(t,.02,.28)); r=mix(r,V(((-1,1)[i]*.43,.62,1.22)),w); wh(p,i,r); p.eh[i]=V(((-1,1)[i],.3,-.6))
        n=back(t,1.30,1.62,1.4) if t>1.30 else 0; s_.scale=(max(.001,min(1,n)),1,max(.001,n)); s_.hide_render=n<.01; GL.data.energy=5*v+7*w; cam_(c,(.30-.32*q,-.98+.10*q,1.24),(.0,1.0,1.30),.03-.04*q,t)
    return u
@shot
def s_oran2():
    room(('GR','LL','TC'),ceil=False); O=orange(None,(0,.12,1.30),.105); a=armprop('open',mat(tex='k_nv',rough=.9),'skin_k3',1); light('AREA',(-.5,-.4,1.8),10,'#fff0dc',.3,(0,.12,1.3)); light('AREA',(.5,.5,1.7),8,'#8fd0ff',.3,(0,.12,1.3)); c=Cam(46,fstop=1.1)
    def u(t,k):
        q=glide(k); z=1.255+.085*math.sin(q*pi*.62); O.location=(.0,.12,z); O.rotation_euler=(.25,-.2+.5*q,-.6+1.5*q); orient(a,(.10,.25,.90),.5); a.location=(-.05,.10,1.02-.10*q); cam_(c,(.10-.18*q,-.60+.07*q,1.30),(.0,.12,1.275+.02*q),.10-.14*q,t,.004,focus=.70)
    return u
@shot
def s_hugo2():
    D=Duo(lk=1); light('AREA',(.2,-.5,2.0),18,'#ffe8d0',.5,(.6,1.3,1.25)); c=Cam(48)
    def u(t,k): D.u(.78+.44*t); q=glide(k); cam_(c,(.95-.24*q,-.55+.16*q,1.34),(.58,1.3,1.20),-.03+.04*q,t)
    return u
def tumble(r=.15,seed=2):   # перекати-поле
    g=empty(); M_=mat('#a87a42',rough=1); R=random.Random(seed); [IK(torus(r*R.uniform(.72,1),.0075,(R.uniform(-.02,.02),R.uniform(-.02,.02),R.uniform(-.02,.02)),M_,g,(R.uniform(0,3),R.uniform(0,3),0),18),.003) for _ in range(13)]; return g
@shot
def s_alone():   # двери распахиваются: генерал стоит один, руки в стороны, и ждёт паса
    sky('#0c1024',.35); op=doorset(L=9); op(1); rfloor(16,14,-4); p=GEN(hands=('open','open')); p.root.location=(0,3.0,0); T_=tumble(.17); S=light('SPOT',(0,2.4,4.0),420,'#fff4dc',.15,(0,3.0,0),34,.35); light('AREA',(-1.2,-.4,2.2),50,'#ffe6cc',.8,(0,3,1.35)); AW=emat('#ffb400',1.1); g=empty(); IK(prism([(-.13,.20),(.13,.20),(.13,.10),(.24,.10),(0,-.12),(-.24,.10),(-.13,.10)],.04,AW,g,bevel=.01),.010); c=Cam(40)
    def u(t,k):
        o=ss(t,.10,.62); w=.02*math.sin(t*5); p.live(t,(0,.0),.12,k=.35,brow=.7,pitch=-.02,roll=.06*math.sin(t*1.6)); p.face(smile=-.65); p.L=mix(V((-.27,-.10,.80)),V((-.62,-.18,1.24+w)),o); p.R=mix(V((.27,-.10,.80)),V((.62,-.18,1.24-w)),o); p.eh=[V((-.2,.4,-1)),V((.2,.4,-1))]
        g.location=(0,2.9,2.18+.05*math.sin(t*7)-1.0*(1-ss(t,1.30,1.62))*0); s=max(.001,back(t,1.38,1.68,1.8)) if t>1.38 else .001; g.scale=(s,)*3; x=-2.4+1.75*max(0,t-.55); T_.location=(x,1.15,.17+abs(math.sin(x*4.2))*.10); T_.rotation_euler=(0,x/.17*.8,.3); q=ss(k)*.55+.45*glide(k); cam_(c,(.12-.12*q,.85-3.4*q,1.46-.10*q),(.0,3.0,1.42-.22*q),.02-.02*q,t)
    return u
# ---------- пост видеоповтора ----------
TV=D+'/tex/tv/'
class VarRoom:
    def __init__(s,peels=4,n=1,yaw=.42,mx=.40,w=.84,ox=0,cx=0):
        sky('#0c1024',.35); xs=lockers(n=5,y=3.1,shirts=(0,),plates=('np_10',)); rfloor(); vdesk(); s.mon,s.m=monitor((mx,.02,1.215),yaw,w=w,h=w*.59); s.p=GEN(hands=('relax','relax')); s.p.root.location=(-.36,.78,0); R=random.Random(n); s.it=[]
        for i in range(peels): s.it.append((peel((0,0,0),R.uniform(0,6),1.0),V((ox-.92+.13*(i%6)+R.uniform(-.03,.03),-.28+.11*((i//6)%3)+R.uniform(-.03,.03),.822+.018*(i//18))),R.uniform(.7,1.3)))
        for i in range(2+n): s.it.append((orange(None,(0,0,0),.056,i%2==0),V((ox-.95+.115*(i%4),.17+.06*(i%2),.872+.09*(i//4))),R.uniform(.7,1.3)))
        for i in range(1+n//2): s.it.append((coffee((0,0,0),1.05),V((cx+.02+.13*i,-.20-.08*(i%2),.817)),R.uniform(.8,1.3)))
        for o,v,h in s.it: o.location=v
        s.K=[light('AREA',(-1.6,-1.9,2.5),70,'#ffe0c0',.9,(-.2,.5,1.2)),light('AREA',(mx-.25,-.05,1.3),10,'#8fe0f0',.5,(-.36,.7,1.45))]
    def tv(s,t,per=1.75,fps=20):
        i=int((t%per)*fps); f=TV+'%03d.jpg'%i
        if os.path.exists(f): tvset(s.m,f)
        s.K[1].data.energy=10+2.5*math.sin(t*9)+1.5*math.sin(t*23)
@shot
def s_watch1():
    s=VarRoom(3,1); p=s.p; c=Cam(38)
    def u(t,k):
        s.tv(t+.1); q=glide(k); w=(t+.1)%1.75; p.live(t,(.70+.25*ss(w,.45,1.15),-.10),.22,yaw=.52+.14*ss(w,.45,1.15),pitch=.05,lean=.06,k=.35,anger=.35); p.face(smile=-.5); wh(p,0,(-.60,.36,.86)); wh(p,1,(-.20,.34,.86)); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; cam_(c,(-.50+.40*q,-2.50+.25*q,1.60-.06*q),(.04,.35,1.24),.03-.05*q,t)
    return u
@shot
def s_watch2():   # из-за плеча: экран крупно, гора корок растёт
    s=VarRoom(24,5,yaw=.10,mx=.20,w=1.0,ox=.62,cx=.48); p=s.p; p.root.location=(-.34,-1.05,0); p.root.rotation_euler=(0,0,pi); s.mon.location.y=.10; light('AREA',(-1.0,-2.6,2.2),16,'#8fb4ff',.8,(-.2,-1,1.4)); c=Cam(40); IT=[(o,v) for o,v,h in s.it]
    def u(t,k):
        s.tv(t*2.4,1.75); q=glide(k); p.live(t,(0,0),.2,yaw=-.10+.12*math.sin(t*4),pitch=.02,k=.3); n=len(IT)
        for i,(o,v) in enumerate(IT): e=ss(t,.10+1.2*i/n,.24+1.2*i/n); o.location=(v.x+.40*0,v.y,v.z+.42*(1-e)); o.scale=(max(.001,e),)*3
        cam_(c,(-.02+.10*q,-2.35+.34*q,1.74-.04*q),(.05,.1,1.16),-.03+.04*q,t)
    return u
class Smoke_:   # струи пара из ушей
    def __init__(s,p):
        E=lambda sd:(lambda: p.head.matrix_world@V((sd*.175,.01,.215))); s.S=[Steam(E(-1),5,.13,.75,'#f4f6fa',(-.62,-.08,.22),.46),Steam(E(1),5,.13,.75,'#f4f6fa',(.62,-.08,.22),.46)]
    def u(s,t,on):
        bpy.context.view_layer.update()
        for S in s.S:
            S.u(t)
            for P_ in S.P: P_.o.hide_render=not on
@shot
def s_boom17():
    room(('P4','MB','PF'),lk=0,k=.55,ceil=False); p=GEN(); p.root.location=(0,.6,0); K=light('AREA',(-.8,-.8,1.8),13,'#ffe0c8',.5,(0,.6,1.45)); TL=light('AREA',(.75,-.35,1.35),20,'#7fe6f4',.45,(0,.6,1.45)); R=light('AREA',(.0,-.9,1.0),0,'#ff2414',.6,(0,.6,1.45)); ST=Smoke_(p); h0=V(p.hat.location); c=Cam(56); BT=A('boom17',69.02)
    def u(t,k):
        TL.data.energy=(6.5+2.5*math.sin(t*11)+1.3*math.sin(t*27))*(t<BT); a=ss(t,.25,BT); b=ss(t,BT,BT+.12); tr=a*a*(1+.8*b); tw=max(0,math.sin(t*15))*ss(t,.4,.7)*(1-b); p.live(0,(.32*(1-a),-.05),.12+.30*tw-.12*b,k=0,blink=False,yaw=.16*(1-a),pitch=.03-.05*b,anger=.3+.7*a,roll=.012*tr*math.sin(t*61)); p.root.location=(.0045*tr*math.sin(t*73),.6,.003*tr*math.sin(t*81)); p.face(smile=-.5-.3*a,open=(.85+.15*math.sin(t*30))*b,w=1+.35*b)
        y=max(0,t-BT); hop=.17*math.exp(-y*1.2)*abs(math.sin(y*9.5))*(y>0)+.012*a*abs(math.sin(t*34))*(t<BT); p.hat.location=h0+V((0,0,hop)); p.hat.rotation_euler=(.10*math.sin(t*31)*(.15*a*(t<BT)+math.exp(-y*2)*(y>0)),.16*math.sin(t*23)*(math.exp(-y*2.2)*(y>0)),0); R.data.energy=30*a*a+30*b; ST.u(t,t>=BT-.03); q=glide(k); cam_(c,(.20-.18*q+.010*b*math.sin(t*50),-1.02+.36*ss(t,0,BT)-.30*eo(cl((t-BT)/.3)),1.40),(.02,.6,1.45+.02*b),.05-.05*q,t)
    return u
@shot
def s_slam():
    s=VarRoom(14,3,yaw=.5,mx=.52); p=s.p; s.mon.rotation_mode='XYZ'; m0=V(s.mon.location); tvset(s.m,D+'/tex/mb_rew.png'); ST=Smoke_(p); R=light('AREA',(-.6,-1.0,1.0),26,'#ff2a1c',.6,(-.36,.7,1.45)); HIT=.62; DR=drops(20,'#3a2010',.011); c=Cam(36)
    def u(t,k):
        up=ss(t,.0,.34); dn=ei(cl((t-.46)/(HIT-.46))); d=max(0,t-HIT); j=math.exp(-d*7)*(t>HIT)
        for i,sd in enumerate((-1,1)): a=V((-.36+sd*.26,.52,1.42)).lerp(V((-.36+sd*.23,.62,2.02)),up); wh(p,i,a.lerp(V((-.36+sd*.27,.20,.875)),dn)); p.eh[i]=V((sd,.3,-.2+.0*dn))
        p.live(t,(.0,.05-.1*dn),.0,lean=-.02+.26*dn*(1-.25*ss(d,.2,.7)),pitch=-.10*up-.10*dn,k=.25,anger=1,blink=False); p.face(smile=-.8,open=.45*up+.45*dn*(.75+.25*math.sin(t*28))*(1-.6*ss(d,.7,1.1)),w=1.25)
        for i,(o,v,h) in enumerate(s.it): T_=2*2.2*h/9.8; z=max(0,2.2*h*d-4.9*d*d)*(d>0); z2=max(0,.8*h*(d-T_)-4.9*(d-T_)**2) if d>T_ else 0; o.location=v+V((.03*math.sin(i)*min(d,T_)/T_,0,z+z2)); o.rotation_euler=(.5*math.sin(i*2)*math.sin(cl(d/T_)*pi),.6*math.cos(i*3)*math.sin(cl(d/T_)*pi),i*1.3)
        s.mon.rotation_euler=(-.16*j*math.cos(d*16),.05*j*math.sin(d*19),.5); s.mon.location=m0+V((0,0,.05*math.sin(cl(d/.24)*pi)*(d>0))); flydrops(DR,(.05,-.22,.95),d,.8,4,.7); ST.u(t,True); q=glide(k); y=.030*j*math.sin(d*70); cam_(c,(-.60+.34*q,-2.25+.35*q,1.44-.05*q+y),(-.08,.30,1.34+y),-.04+.05*q,t)
    return u
# ================================================================ КОЛЕНИ, ВОДА
def mouthw(p,dy=0,z=.085): bpy.context.view_layer.update(); return p.head.matrix_world@V((0,p.front(z,0)+dy,z))
@shot
def s_kneeR():   # своими глазами: смотришь вниз на колени
    room(('LL','GR','TC'),ceil=False,k=.6,lk=.55); p=bench(GRZ(hands=('relax','relax')),0); [setattr(o,'hide_render',True) for o in grp(p.head)]; light('AREA',(-.5,.1,2.3),20,'#ffe8d0',.5,(0,1.1,.5)); G=GEN(); G.root.location=(-.15,-.62,0); c=Cam(25)
    def u(t,k):
        q=glide(k); a=ss(t,.10,.55); s=abs(math.sin(t*23)); legsit(p,0,-.03+.014*math.sin(t*46)*a,.028*s*a,.055*s*a); legsit(p,1,.05); p.live(t,(0,0),0,lean=-.03,k=.3); g=ss(t,1.0,1.4); wh(p,0,V((-.33,1.16,.62)).lerp(V((-.25,1.05,.70)),g)); wh(p,1,(.33,1.12,.62)); p.eh=[V((-1,.5,.2)),V((1,.5,.2))]; G.live(t,(0,0),.2); y=.004*a*math.sin(t*46); cam_(c,(.02,1.20+y,1.52-.10*q),(-.03-.05*q,1.02,.50+.03*q),.03-.06*q,t,.006)
    return u
def shake2(p,t,aR,aL):   # дрожь: aR правое колено (слева в кадре), aL левое
    for i,a in((0,aR),(1,aL)): s=abs(math.sin(t*23+i)); legsit(p,i,(-.01,.02)[i]+.012*math.sin(t*46+i)*a,.026*s*a,.05*s*a)
def knee(i,dx=0,dz=0,y=1.14): return V(((-.12,.12)[i]+dx,y-.035,SH_+.145+dz))
@shot
def s_press():
    room(('LL','GR','TC'),ceil=False); p=bench(GRZ(hands=('flat','flat')),0); l=bench(LLO(),-1.02); T_=bench(TCH(),1.02); light('AREA',(-.6,-.5,2.1),26,'#ffe8d0',.5,(0,1.2,1.0)); S=sweat(p,2); c=Cam(45); HT=.62
    def u(t,k):
        q=glide(k); d=ss(t,HT-.11,HT); a=1-d; shake2(p,t,a*1.0+.06*d,0); up=ss(t,.05,.38); s=.026*abs(math.sin(t*23))*a; r=ss(t,.95,1.3)
        p.live(t,(-.25*a+.1*r,-.75*(1-r)+.05*r),.25*(1-r)+.05,yaw=-.10*a,pitch=.34*(1-r)-.04*r,lean=.16*d*(1-.4*r)+.02,k=.3,brow=.7*(1-r)+.2); p.face(smile=-.5+.95*r,open=.3*ss(t,1.0,1.1)*(1-ss(t,1.3,1.5)))
        for i in(0,1): wh(p,i,V(((-.36,.34)[i],1.12,.86)).lerp(V(((-.16,-.06)[i],1.02,1.20+.02*i)),up).lerp(knee(0,(-.035,.045)[i],s),d)); p.eh[i]=V(((-1,1)[i],.3,.1))
        for i,o in enumerate((l,T_)): onknees(o); o.live(t+i,((.8,-.8)[i],-.3),.2,yaw=(.25,-.25)[i],pitch=.12,k=.4); o.face(smile=-.4)
        S(t); y=.012*math.exp(-max(0,t-HT)*12)*math.sin((t-HT)*70)*(t>HT); cam_(c,(-.40+.34*q,-1.35+.20*q,1.12+y),(-.02,1.2,.84+y),.03-.04*q,t)
    return u
@shot
def s_kneeL():
    room(('LL','GR','TC'),ceil=False); p=bench(GRZ(hands=('flat','flat')),0); l=bench(LLO(),-1.02); T_=bench(TCH(),1.02); light('AREA',(-.6,-.5,2.1),26,'#ffe8d0',.5,(0,1.2,1.0)); S=sweat(p,3); c=Cam(47)
    def u(t,k):
        q=glide(k); a=ss(t,.08,.35); b=ss(t,.42,.66); m=ss(t,.98,1.12)-0; shake2(p,t,.05+.8*m*(1-0),a); h=ss(t,.80,.98)
        p.live(t,(.30*b*(1-m)-.30*m,.05-.85*b),.05+.2*b*0,yaw=.10*b*(1-m)-.10*m,pitch=-.04+.36*b,lean=.09,k=.3,brow=.2+.7*b); p.face(smile=.45-1.1*b,open=.35*m,w=1-.2*b)
        s0=.026*abs(math.sin(t*23))*.8*m; s1=.026*abs(math.sin(t*23+1))*a
        wh(p,0,knee(0,-.02,s0)); wh(p,1,knee(0,.045,0).lerp(V((.05,1.02,.86)),ss(t,.72,.84)-ss(t,.84,.98)).lerp(knee(1,.02,s1),h)); p.eh=[V((-1,.3,.1)),V((1,.3,.1))]
        for i,o in enumerate((l,T_)): onknees(o); o.live(t+i,((.8,-.8)[i],-.5),.2,yaw=(.25,-.25)[i],pitch=.16,k=.4,brow=.5); o.face(smile=-.4)
        S(t); cam_(c,(.38-.30*q,-1.05-.12*q,1.06),(.03,1.2,.83),-.03+.04*q,t)
    return u
class Pour:   # струя воды из бутылки по дуге
    def __init__(s,n=16): W=mat('#8fdcff',rough=.05,spec=1,emit=.35,ecol='#9fe4ff'); s.D=[sph(.0115,(0,0,-2),W,None,(1,1,1.5),8) for _ in range(n)]
    def u(s,t,a,b,on,T=.24):
        n=len(s.D)
        for i,o in enumerate(s.D): q=((t/T+i/n)%1); p=V(a).lerp(V(b),q)+V((0,0,.05*4*q*(1-q)*.6)); o.location=p if on else (0,0,-2); r=.75+.5*((i*5)%7)/6; o.scale=(r,r,1.5*r)
@shot
def s_water():
    room(('P4','TC','PF'),ceil=False); p=bench(TCH(hands=('relax','hold')),0); b=bottle(None,(0,0,0),1.25,cap=False); light('AREA',(-.6,-.5,2.1),30,'#ffe8d0',.5,(0,1.2,1.1)); S=sweat(p,3); D=drops(10,'#9fe4ff',.008); l=bench(P4(),-1.02); c=Cam(44)
    def u(t,k):
        q=glide(k); r=ss(t,.30,1.45); j=.010+.006*r; J=V((j*math.sin(t*47),0,j*.8*math.sin(t*53+1))); w=V((.17,1.02,.98)).lerp(V((.13,1.08,1.20)),r)+J; onknees(p); p.live(t,(.25*(1-r)+.1*r,-.35+.25*r),.05,yaw=.06,pitch=.10-.12*r,k=.3,brow=.7); p.face(smile=-.3,open=.40*ss(t,1.1,1.6),w=.85); wh(p,1,w); p.eh[1]=V((1,.1,-.5)); b.location=w+V((-.03,-.045,-.10)); b.rotation_euler=(.10+.25*r+.08*math.sin(t*47),-.10-.25*r+.06*math.sin(t*41),0)
        for i,o in enumerate(D): z=((t*1.9+i*.37)%.7); o.location=w+V((-.03+.05*math.sin(i*2.1)-.05*r,-.05,.17))+V((.18*math.sin(i*3)*z,-.12*z*(i%3),1.1*z-4.9*z*z)) if t>.45 else V((0,0,-2))
        onknees(l); l.live(t,(.9,.0),.1,yaw=.3,k=.4); S(t); cam_(c,(-.32+.30*q,-1.00+.25*q,1.28),(.05,1.3,1.16+.04*q),.02-.03*q,t)
    return u
@shot
def s_miss():
    room(('P4','TC','PF'),ceil=False); p=bench(TCH(hands=('relax','hold')),0); b=bottle(None,(0,0,0),1.25,cap=False); light('AREA',(-.6,-.5,2.1),30,'#ffe8d0',.5,(0,1.2,1.1)); W=Pour(20); D=drops(14,'#9fe4ff',.009); c=Cam(54); WET=IK(sph(.05,(0,0,-2),mat('#9fdcf4',rough=.05,spec=1,alpha=.5),None,(1.5,1,.35),16),.002)
    def u(t,k):
        q=glide(k); a=ss(t,.10,.42); J=V((.009*math.sin(t*47),0,.007*math.sin(t*53))); w=V((.255,1.16,1.38)).lerp(V((.27,1.17,1.44)),a)+J; e=ss(t,1.0,1.25); onknees(p); p.live(t,(.25-.05*e,.35*(1-e)+.15*e),.05-.03*e,yaw=-.10+.05*e,pitch=-.14+.05*e,roll=.08,k=.2,brow=.55+.35*e,blink=t<.9); p.face(smile=-.1-.35*e,open=.62-.18*e,w=.9); wh(p,1,w); p.eh[1]=V((1,.1,-.2)); ang=1.45+.45*a; d=V((-math.sin(ang),0,math.cos(ang))); b.location=w+V((0,-.045,0))-d*.10; b.rotation_euler=(.0,-ang,0); tip=b.location+d*.255; sh=V((.215,1.40,1.075)); on=t>.26; W.u(t,tip,sh+V((-.01,0,0)),on,.17)
        for i,o in enumerate(D): z=((t*2.1+i*.31)%.42); an=i*2.4; o.location=sh+V((math.cos(an)*.5*z,-abs(math.sin(an))*.5*z,1.25*z-4.9*z*z)) if t>.45 else V((0,0,-2))
        WET.location=sh+V((0,-.02,-.004)) if t>.40 else (0,0,-2); g=ss(t,.4,1.3); WET.scale=(1.5*g+.01,1*g+.01,.35*g+.01); cam_(c,(-.24+.26*q,-.62+.18*q,1.36),(.07,1.3,1.27),-.03+.04*q,t)
    return u
# ================================================================ ПАЛЕЦ
def whistle(p):   # свисток во рту
    G=mat('#e8b838',rough=.25,metal=.8); g=empty((0,p.front(.085,0)-.018,.082),p.head); IK(box((.030,.045,.018),(0,0,0),G,.004,parent=g),.003); IK(cyl(.021,.026,(0,-.036,-.004),G,g,(0,pi/2,0),seg=18),.003); return g
@shot
def s_point():
    room(('P4','MB','PF'),lk=0,k=.55,ceil=False); g=GEN(hands=('relax','point')); g.root.location=(0,.62,0); light('AREA',(-.8,-.8,1.9),40,'#ffe6cc',.5,(0,.5,1.4)); R=light('AREA',(1.2,-.1,1.2),30,'#ff2a1c',.5,(0,.5,1.4)); c=Cam(23)
    def u(t,k):
        a=pop(t,.06,.46,.08); q=glide(k); j=.012*math.sin(max(0,t-.5)*26)*math.exp(-max(0,t-.5)*4); g.L=V((-.25,-.08,.74)); g.R=mix(V((.27,-.10,.86)),V((.115,-.62,1.38+j)),a); g.eh=[V((-1,.4,-.4)),V((1,.1,-.5))]; g.live(t,(0,-.05),.22-.10*ss(t,.4,.7),yaw=.02,lean=.10*a,pitch=-.02,k=.2,anger=.9,blink=False); g.face(smile=-.7); cam_(c,(.02-.05*q,-.52+.13*q,1.38),(.03,.6,1.38),.06-.07*q,t)
    return u
@shot
def s_standup():
    room(('LL','GR','TC'),ceil=False); p=GRZ(); l=bench(LLO(),-1.02); T_=bench(TCH(),1.02); light('AREA',(-.6,-.7,2.3),30,'#ffe8d0',.5,(0,1.1,1.3)); S=sweat(p,3); c=Cam(36)
    def u(t,k):
        q=glide(k); r=ss(t,.16,.86); rise(p,r); s=.006*math.sin(t*46); p.L=V((-.24,-.10,.80+.05*r)); p.R=V((.24,-.10,.80+.05*r)); p.eh=[V((-1,.3,-.2)),V((1,.3,-.2))]; ln=.38*math.sin(cl((t-.10)/.72)*pi); p.live(t,(0,.15),.0,lean=ln,pitch=-.6*ln,k=.3,brow=.9); p.body.location.x=s; p.face(smile=-.6,w=.7)
        for i,o in enumerate((l,T_)): onknees(o); o.live(t+i,((.7,-.7)[i],.1+.75*r),.0,yaw=(.25,-.25)[i],pitch=-.02-.12*r,k=.4,brow=.7); o.face(smile=-.5,open=.25*r)
        S(t); cam_(c,(.36-.30*q,-1.55+.10*q,1.02+.32*q),(0,1.15,1.02+.34*r),-.02+.03*q,t)
    return u
@shot
def s_finger():   # глазами генерала: палец едет вдоль скамьи
    room(('GR','PF','P4','TC','LL'),w=.90,x0=0); xs=[-1.80,-.90,0,.90,1.80]; MK=[None,P14,P4,TCH,LLO]; P=[bench(m(),x) if m else None for m,x in zip(MK,xs)]; g7=GRZ(); g7.root.location=(xs[0],1.10,0); P[0]=g7; hd=armprop('point','c_mgs','skin_k1',1); hd.scale=(1.25,)*3; light('AREA',(-.3,-2.2,2.0),30,'#ffe6cc',.8,(0,0,1.2)); c=Cam(34)
    def u(t,k):
        e=.10*ss(t,.0,.25)+.90*(cl((t-.10)/1.62)**1.25); x=mix(-1.80,1.80,cl(e)); q=glide(k)
        for i,p in enumerate(P):
            d=x-xs[i]; n=math.exp(-(d/.42)**2); pas=ss(d,.25,.75); s=.16*n*(1 if d<0 else -1)
            if i==0: p.stand(ly=.02,ry=-.02); p.L=V((-.24,-.10,.84)); p.R=V((.24,-.10,.84))
            else: onknees(p)
            p.live(t+i,(cl(d*1.1,-.9,.9),.15),.0+.25*pas,yaw=cl(d*.35,-.35,.35),pitch=-.10*n+.12*pas,lean=-.10*n+.04*pas,k=.4,brow=.95*n+.3*(1-pas)); p.face(smile=-.7+1.2*pas,open=.4*n,w=1-.25*n)
        C=V((x*.80,-1.75,1.52)); T_=V((x,1.2,1.14)); d_=(T_-C).normalized(); tip=C+d_*1.22+V((.03,0,-.12+.010*math.sin(t*7))); D_=V((-.66,.62,.34)).normalized(); orient(hd,D_,-.3); hd.location=tip-D_*.20; cam_(c,tuple(C),tuple(T_),-.03+.05*q,t,.008)
    return u
@shot
def s_hugo3():
    room(('TC','LL','P4'),ceil=False); p=bench(LLO(hands=('hold','hold')),0); O=orange(None,(0,0,0),.060,True); hd=armprop('point','c_mgs','skin_k1',1); hd.scale=(1.05,)*3; light('AREA',(-.7,-.4,2.1),26,'#ffe8d0',.5,(0,1.3,1.3)); S=sweat(p,3); c=Cam(50); DR=A('hugo3',86.02)
    def u(t,k):
        q=glide(k); a=back(t,.0,.24,1.2); p.live(t,(0,.05),.0,pitch=-.03,yaw=.02,k=.25,brow=.95,blink=False); p.L=V((-.10,-.30,.98)); p.R=V((.10,-.30,.98)); p.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; f=ss(t,DR-.05,DR+.10); p.face(smile=-.3,open=.9*(1-f)+.42*f,w=.95)
        for i,s in enumerate((-1,1)): e_=p.eyes[i][1]; e_.rotation_euler=(e_.rotation_euler.x,0,e_.rotation_euler.z-s*.50*ss(t,.18,.36))
        bpy.context.view_layer.update(); m=p.head.matrix_world@V((0,p.front(.085,0)-.018,.078)); z=max(0,t-DR); fz=min(4.9*z*z,max(0,m.z-1.035)); zz=min(1,z/.24); O.location=(m.x*(1-zz),mix(m.y,1.10,zz),m.z-fz+(.035*math.sin(cl((z-.24)/.2)*pi) if z>.24 else 0)); O.rotation_euler=(min(z,.5)*4,0,.4); n=p.head.matrix_world@V((0,p.front(.17,0)-.055,.175)); poke=.022*math.sin(cl((t-.42)/.18)*pi)+.022*math.sin(cl((t-.66)/.18)*pi); D_=V((-.52,.80,.10)).normalized(); orient(hd,D_,-.4); hd.location=n-D_*(.165*1.05-poke+.5*(1-a)); S(t); cam_(c,(-.34+.28*q,-.66+.16*q,1.40),(.02,1.3,1.30),.03-.05*q,t)
    return u
# ================================================================ КРАСНАЯ КАРТОЧКА
@shot
def s_red():
    room(('P4','MB','PF'),lk=0,k=.5,ceil=False); g=GEN(hands=('hold','hold')); g.root.location=(0,.55,0); W=whistle(g); CD=redcard(None,(0,0,0),1.55); setm(CD.children[0],emat('#ff0a10',.62)); light('AREA',(-.9,-.9,1.8),44,'#ffe6cc',.5,(0,.5,1.5)); R=light('AREA',(.5,-.3,2.3),0,'#ff1a14',.5,(0,.5,1.4)); HT=.40; c=Cam(35)
    def u(t,k):
        q=glide(k); a=ss(t,.02,.18); b=pop(t,.16,HT,.10); g.L=V((-.25,-.10,.78)); g.R=mix(mix(V((.27,-.12,.84)),V((.12,-.26,1.10)),a),V((.24,-.22,1.92)),b); g.eh=[V((-1,.4,-.4)),V((1,.1,-.3))]; j=.03*math.exp(-max(0,t-HT)*9)*math.sin((t-HT)*46)*(t>HT); g.live(t,(0,-.05),.20,k=.2,anger=1,pitch=-.03,lean=.05,blink=False,dz=j*.3); g.face(smile=-.2,w=.6); cb=.05*math.sin(t*26)*(t<.9); W.location.x=.002*math.sin(t*90); g.solve(); bpy.context.view_layer.update(); h=g.arm[1][2].matrix_world@V((0,0,-.10)); CD.location=h+V((0,-.02,.115)); CD.rotation_euler=(0,.10+j*2,0); CD.scale=(1.55,)*3; CD.hide_render=False; R.data.energy=(70*b)*(1+.25*math.sin(t*20)) if t>.2 else 0; [setattr(o,'hide_render',b<=0) for o in grp(CD)]; y=shk(t,HT,.02,9); cam_(c,(.30-.24*q,-1.55+.22*q,1.10+y),(.04,.5,1.60),-.04+.05*q,t)
    return u
@shot
def s_handb():
    room(('TC','LL','P4'),ceil=False,k=.4,lk=0); p=bench(LLO(hands=('hold','hold')),0); O=orange(None,(0,0,0),.070); light('AREA',(-.6,-.2,1.9),12,'#fff0dc',.4,(0,1.1,1.0)); R=light('AREA',(.7,.2,1.5),34,'#ff2014',.4,(0,1.1,1.0)); c=Cam(50,fstop=2.8)
    def u(t,k):
        q=glide(k); s=math.exp(-t*4)*.03*math.sin(t*40); m=V((.0,.90,1.04+.02*math.sin(t*3))); p.live(t,(0,-.5),.1,pitch=.15,k=.3,brow=.8); p.face(smile=-.6); [ (wh(p,i,m+V(((-.115,.115)[i],.03,-.01))),p.eh.__setitem__(i,V(((-1,1)[i],.3,-.4)))) for i in(0,1)]; O.location=m+V((0,-.02,.025)); O.rotation_euler=(.2,.1,.3+.5*t); R.data.energy=26+16*math.sin(t*20); cam_(c,(.22-.20*q,-.02-.06*q,1.24-.04*q+s),(0,.92,1.05+s),.05-.06*q,t,.004,focus=.92)
    return u
@shot
def s_gloves():
    room(('TC','LL','P4'),ceil=False); p=bench(LLO(hands=('open','open')),0); light('AREA',(-.7,-.4,2.1),28,'#ffe8d0',.5,(0,1.3,1.3)); l=bench(TCH(),-1.02); r=bench(P4(),1.02); c=Cam(44)
    def u(t,k):
        q=glide(k); a=ss(t,.10,.42); w=.05*(ss(t,.55,.70)-ss(t,.80,.95)+ss(t,1.02,1.15)-ss(t,1.25,1.4)); onknees(p); j=.006*math.sin(t*24)*a; p.L=mix(V((-.13,-.35,.812)),V((-.31,-.20,1.36+w+j)),a); p.R=mix(V((.13,-.35,.812)),V((.31,-.20,1.36+w-j)),a); p.eh=[V((-1,.1,-.8)),V((1,.1,-.8))]; p.live(t,(.15*math.sin(t*3),.20),.0,pitch=-.05,roll=.05*math.sin(t*4.5),dz=w*.25,k=.4,brow=.95); p.face(smile=-.55,open=.22*a+.12*math.sin(t*13)*a,w=.85)
        for i,o in enumerate((l,r)): onknees(o); o.live(t+i,((.8,-.8)[i],0),.05,yaw=(.28,-.28)[i],k=.4,brow=.5); o.face(smile=-.3)
        cam_(c,(-.30+.26*q,-1.18+.24*q,1.36),(0,1.3,1.24),.02-.03*q,t)
    return u
@shot
def s_keeper():   # ты заступаешься
    room(('GR','LL','TC'),w=.92); p=GRZ(hands=('open','point')); p.root.location=(-.42,.98,0); l=bench(LLO(hands=('open','open')),.42); light('AREA',(-.8,-.8,2.2),34,'#ffe8d0',.5,(0,1.1,1.3)); c=Cam(40); W=[(90.76,90.88),(90.90,91.02),(91.06,91.62)]
    def u(t,k):
        q=glide(k); T=t+T0['keeper']; o=max(talk(T,a,b+.06,6.5) for a,b in W); a=ss(t,.02,.22); j=.02*math.sin(t*19)*(.2<t<1.0); p.stand(ly=.03,ry=-.05); p.L=mix(V((-.24,-.10,.84)),V((-.40,-.32,1.16+j)),a); p.R=mix(V((.24,-.10,.84)),V((.50,-.16,1.24-j)),a); p.eh=[V((-1,.3,-.4)),V((.6,.6,-.6))]; e=ss(t,.95,1.25); p.live(t,(.55*(1-e)+.0,.1),.0,yaw=.45*(1-e)-.04,lean=.10-.05*e,pitch=.0,k=.4,brow=.9,anger=.25*(1-e)); p.face(smile=-.4,open=o*1.15,w=1.0); p.head.location.z+=.012*o
        l.L=V((-.30,-.20,1.32)); l.R=V((.30,-.20,1.32)); l.eh=[V((-1,.1,-.8)),V((1,.1,-.8))]; n=.10*math.sin(t*11); l.live(t,(-.5*(1-e),.2),.0,yaw=-.35*(1-e),pitch=n*(t<1.1),k=.4,brow=.9); l.face(smile=-.4,w=.8); cam_(c,(-.28+.24*q,-1.62+.26*q,1.44),(.03,1.1,1.36),-.02+.03*q,t)
    return u
# ================================================================ ОТДАЛЕНИЕ
@shot
def s_dial():
    sky('#0c1024',.4); bdwall(.75); vdesk((0,.30,0)); PN=mat('#1c2036',rough=.5); IK(box((.92,.26,.10),(0,.22,.87),PN,.02,parent=None),.007); K=empty((.0,.10,.965)); IK(cyl(.115,.075,(0,0,.0),mat('#20242e',rough=.4),K,bev=.01,seg=36),.006); IK(cyl(.095,.02,(0,0,.046),mat('#b8bcc8',rough=.25,metal=.8),K,bev=.005,seg=36),.003); IK(box((.018,.075,.012),(0,.045,.060),emat('#ff3a28',4),.002,parent=K),.002); [box((.010,.026,.004),(.165*math.sin(a),.10+.165*math.cos(a)*.80,.922),emat('#8ff0ff',4 if i%3==0 else 1.6),0,rot=(0,0,-a)) for i,a in enumerate(np_(-2.2,2.2,13))]; LP=[IK(sph(.020,(x,.17,.925),emat(cc,3),None,(1,1,.7),12),.003) for x,cc in((-.36,'#ff3a28'),(-.28,'#ffd23a'),(.28,'#58ff8a'),(.36,'#58ff8a'))]; g=armprop('hold','c_mgs','skin_k1',1); g.scale=(1.25,)*3; m_,sm=monitor((0,.62,1.42),0,w=1.05,h=.62); tvset(sm,TV+'022.jpg'); light('AREA',(-.9,-1.2,2.4),44,'#ffe6cc',.7,(0,.2,.95)); GL=light('AREA',(0,.45,1.40),6,'#8ff0ff',.6,(0,0,.95)); c=Cam(40)
    def u(t,k):
        q=glide(k); a=ss(t,.20,1.05); r=-1.9+3.6*a; K.rotation_euler=(0,0,-r); p0=V((.0,.10,1.045)); orient(g,(-.18,.30,-.94),.5-r*.62+.4); g.location=p0+V((.02,-.025,.135)); cam_(c,(-.34+.30*q,-.98+.12*q,1.55-.05*q),(.0,.26,1.06+.05*q),-.05+.07*q,t); tvset(sm,TV+'%03d.jpg'%(22 if t<.35 else 23))
    return u
@shot
def s_zoom():   # вид сверху: раздевалка .. всё поле
    sky('#0a0e1e',.6); grass(118,84,(0,0,0)); lines(); goal((52.5,0,0),-pi/2); light('SUN',(0,0,60),3.0,'#fff4e4',.12,(.35,-.25,0)); DK=mat('#171b33',rough=.95); floor(200,240,DK,(0,0,-.05),1); CR=mat(tex='mb_crowd',rough=1,emit=.35,etex='mb_crowd'); [floor(w_,d_,CR,(x_,y_,.02),1/9) for w_,d_,x_,y_ in((4.6,70,59.2,0),(130,4.5,0,41.5),(130,4.5,0,-41.5))]
    PA=emat('#4dff7a',1.0,.42); PB=floor(16.5,40.3,PA,(44.25,0,.03),1); LG=emat('#5cff88',3); [box((a,b,.05),(x,y,.06),LG,0) for a,b,x,y in((16.5,.5,44.25,20.15),(16.5,.5,44.25,-20.15),(.5,40.8,36,0),(.5,40.8,52.5,0))]
    RX,RY=66.5,8.0; F=mat(tex='mb_floor',rough=.6); floor(6.4,8.0,F,(RX,RY,.05),.5); OW=emat('#ff8a1c',4); [box((a,b,.55),(RX+x,RY+y,.3),mat('#1a2650',rough=.9),0) for a,b,x,y in((.25,8.2,3.2,0),(.25,8.2,-3.2,0),(6.4,.25,0,4.0),(6.4,.25,0,-4.0))]; OL=[box((a,b,.06),(RX+x,RY+y,.62),OW,0) for a,b,x,y in((.30,8.3,3.2,0),(.30,8.3,-3.2,0),(6.7,.30,0,4.0),(6.7,.30,0,-4.0))]
    R0=empty((RX,RY,.05),None,(0,0,-pi/2)); BN=box((6.6,.5,.46),(0,2.2,.23),mat(tex='mb_bench',rough=.8),0,parent=R0,uv=1); P=[(TCH(),-2.0),(GRZ(),-.75),(LLO(),.75),(P4(),2.0)]
    for p,x in P: bench(p,x,2.2); p.root.parent=R0
    g=GEN(hands=('relax','point')); g.root.parent=R0; g.root.location=(.0,-.6,0); g.root.rotation_euler=(0,0,pi); O=orange(R0,(.75,1.72,1.0),.075); LA=plane(15,5.0,(44.4,0,.35),mat(tex='lb_area',rough=1,emit=1.0,etex='lb_area',alphatex=True),(-pi/2,0,-pi/2)); LR=plane(13,3.9,(RX+6.6,RY,.35),mat(tex='lb_room',rough=1,emit=1.0,etex='lb_room',alphatex=True),(-pi/2,0,-pi/2)); c=Cam(36); sc=bpy.context.scene; TZ=ZM=A('zoom',95.0)
    def u(t,k):
        q=ss(t,.35,2.75)*.93+.07*k; z=4.6*(88/4.6)**q; f=(z-4.6)/(88-4.6); x=mix(RX+1.0,58.0,f); y=mix(RY,2.0,f); d=ss(t,.0,.4)
        for i,(p,_) in enumerate(P): onknees(p); p.live(t+i,(.1,.4),.05,pitch=-.05,k=.4,brow=.6)
        P[2][0].L=V((-.09,-.34,.98)); P[2][0].R=V((.09,-.34,.98)); g.R=V((.12,-.52,1.30)); g.live(t,(0,0),.2); PB.hide_render=t<A('zoom',95.0); b=.5+.5*math.sin(t*10); PA.node_tree.nodes['EM'].inputs[1].default_value=.7+.5*b*(t>2.0); OW.node_tree.nodes['EM'].inputs[1].default_value=2.5+3.0*b; s=max(.001,back(t,1.55,1.95,1.6)) if t>1.55 else .001; LA.scale=(s,1,s); s=max(.001,back(t,.95,1.30,1.6)) if t>.95 else .001; LR.scale=(s,1,s)
        c.look((x,y,z),(x+.001,y,0),0); c.o.rotation_quaternion=Quaternion((0,0,1),-pi/2+.16*(1-q)-.02)
    return u
# ================================================================ ФИНАЛ
def glovepair(s=1.0):   # пустые вратарские перчатки
    W=mat('#f2f4f2',tex='k_glove',rough=.8); K=mat('#2f8fc8',rough=.8); out=[]
    for sd in(-1,1): g=empty(); h=hand(W,sd,'flat',lambda o,k=1:ink(o,.0045*k)); h.parent=g; IK(loft([(-.012,.030,.040),(.0,.034,.046),(.040,.038,.048),(.042,.030,.040)],K,g,seg=20),.004); g.scale=(1.75*s,)*3; out.append(g)
    return out
@shot
def s_congr():
    room(('LL','GR','TC'),ceil=False); p=GRZ(hands=('flat','flat')); p.root.location=(0,.95,0); g=GEN(hands=('relax','flat')); g.root.location=(.60,.86,0); g.root.rotation_euler=(0,0,-.55); GL=glovepair(1.0); light('AREA',(-.7,-1.0,2.2),36,'#ffe8d0',.5,(0,1,1.3)); HT=.30; PT=[.98,1.30]; c=Cam(40)
    def u(t,k):
        q=glide(k); h=math.exp(-max(0,t-HT)*7)*math.sin((t-HT)*24)*(t>HT); pt=sum(math.sin(cl((t-a)/.22)*pi) for a in PT); k_=.030*pt
        p.stand(ly=.02,ry=-.02); p.L=V((-.115,-.33,1.00-.05*h)); p.R=V((.115,-.33,1.00-.05*h)); p.eh=[V((-1,.2,-.5)),V((1,.2,-.5))]; a=ss(t,.40,.62)*(1-ss(t,1.42,1.62)); p.live(t,(.55*ss(t,.80,.95)*(1-ss(t,1.42,1.6)),-.75*a+.05),.0+.05*a,yaw=.16*ss(t,.85,1.05)*(1-ss(t,1.42,1.6)),pitch=.26*a*(1-ss(t,.85,1.05)*.6),roll=.05*pt,dz=-k_*.5,k=.3,brow=.9); p.face(smile=-.7,open=.30*ss(t,1.42,1.55),w=.8)
        f=cl(t/HT); z=1.035-.05*h+.75*(1-f)**1.0*(1-f*.0)
        for i,o in enumerate(GL): o.location=(p.root.location.x+(-.075,.085)[i],.70-.02*i,z+.055+.030*i); o.rotation_euler=(-pi/2+.12+(1-f)*(1.4,-1.1)[i],0,(.35,-.30)[i]); o.rotation_euler.x=-1.42+(1-f)*(1.4,-1.1)[i]
        g.L=V((-.25,-.08,.74)); wh(g,1,(0,0,0)); g.live(t,(-.65,-.05),.25,yaw=-.35,pitch=.04,k=.2); w=V((.215,.87,1.165-k_+.10*(1-ss(t,.62,.90))+.05*(pt<.02)*(t>.9)*0)); wh(g,0,w.lerp(V((.45,.60,1.00)),1-ss(t,.55,.90))); g.R=V((.25,-.08,.74)); g.eh=[V((-.6,.3,-.7)),V((1,.4,-.4))]; g.face(smile=.55*ss(t,.6,1.0)-.2); cam_(c,(-.40+.26*q,-1.18+.22*q,1.40),(.10-.04*q,.95,1.26),-.03+.04*q,t)
    return u
def keepr():   # ты в воротах: вратарская форма и огромные перчатки
    p=GRZ(cloth='k_1',sl='k_ye',sock='k_yesock',longs=True,hands=('open','open')); gloves(p,s=1.9); return p
def ngoal(k=1,cp=13): stadium(k,cp=cp,ce=1.0*k); g,b=goal((0,0,0),0); g.location=(-52.5,0,0); g.rotation_euler=(0,0,pi/2); return g,b
@shot
def s_goalie():
    ngoal(.55); flood(.35); p=keepr(); p.root.location=(-51.6,0,0); p.root.rotation_euler=(0,0,pi/2); S=sweat(p,2); light('AREA',(-49.0,-1.6,2.7),75,'#fff4e0',.7,(-51.6,0,1.2)); light('AREA',(-52.2,1.6,2.4),40,'#7fb4ff',.8,(-51.6,0,1.3)); c=Cam(38)
    def u(t,k):
        q=glide(k); a=ss(t,.95,1.25); s=.004*math.sin(t*46); p.stand(lx=-.05,rx=.05,hip=.74); p.L=V((-.40,-.24,1.02+s)); p.R=V((.40,-.24,1.02-s)); p.eh=[V((-1,.3,-.3)),V((1,.3,-.3))]; e=ss(t,.10,.30)-2*ss(t,.45,.65)+ss(t,.85,1.0); p.live(t,(.85*e,.05-.05*a),.0,yaw=.30*e,pitch=.02,dz=-.03,k=.4,brow=.9); p.face(smile=-.55,open=.12*a,w=.8); S(t); cam_(c,(-47.5-1.9*q,.55-.45*q,1.02+.26*q),(-51.6,0,1.12+.10*q),.04-.05*q,t,.008)
    return u
@shot
def s_last():   # без слов: апельсин в перчатках, свет гаснет, генерал всё ближе
    ngoal(.30,13); F=flood(.30); sc=bpy.context.scene; p=keepr(); p.root.location=(-51.6,0,0); p.root.rotation_euler=(0,0,pi/2); O=orange(None,(0,0,0),.078); K=light('AREA',(-49.2,-1.4,2.6),62,'#fff4e0',.6,(-51.6,0,1.2)); RM=light('AREA',(-52.6,.9,2.6),26,'#7fb4ff',.7,(-51.4,0,1.2)); g=GEN(hands=('open','open')); W=whistle(g); g.root.rotation_euler=(0,0,-pi/2); SP=light('SPOT',(-40,0,6),0,'#ff2a1c',.25,(-40,0,0),30,.5); SP.data.use_shadow=True; FK=light('AREA',(-46,0,2),0,'#ff5a3c',.4,(-44,0,1.4)); EM=[m.node_tree.nodes['EM'] for m in bpy.data.materials if m.node_tree and 'EM' in m.node_tree.nodes]; EV=[e.inputs[1].default_value if not e.inputs[1].is_linked else None for e in EM]
    CT=.46; OFF=1.52; POS=[(1.80,-38.5),(2.24,-44.2),(2.66,-48.7)]; c=Cam(34); IKS=[]
    def blk(t):   # между «вспышками» генерала нет
        for i,(a,x) in enumerate(POS):
            b=POS[i+1][0]-.10 if i<2 else 9
            if a<=t<b: return x,a
        return None,0
    def u(t,k):
        q=ss(t,.50,1.62); h=math.exp(-max(0,t-CT)*8)*math.sin((t-CT)*26)*(t>CT); off=ss(t,OFF,OFF+.05); fl=1-off*(1-.25*(math.sin(t*90)>.6)*(t<OFF+.22)); K.data.energy=62*(1-off*.94); RM.data.energy=26*(1+.4*off); F.data.energy=.72*(1-off*.90)
        for e,v in zip(EM,EV):
            if v is not None: e.inputs[1].default_value=v*(1-.985*off)
        p.stand(lx=-.05,rx=.05,hip=.74); z=.055*h; p.L=V((-.105,-.34,1.02-z)); p.R=V((.105,-.34,1.02-z)); p.eh=[V((-1,.2,-.6)),V((1,.2,-.6))]; r=ss(t,1.15,1.45); p.live(t,(0,(.7*(1-ss(t,.2,CT))-.55*ss(t,.3,CT))*(1-r)+.05*r),.0,pitch=(-.12*(1-ss(t,.2,CT))+.22*ss(t,.3,CT))*(1-r)-.02*r,dz=-.02-z*.3,k=.2,brow=.9); p.face(smile=-.5,w=.8); m=V((-51.6+.36,0,1.13-z)); f=cl(t/CT); O.location=m+V((0,0,1.6*(1-f)*(1+.35*f))); O.rotation_euler=(t*6*(t<CT)+CT*6*(t>=CT),.3,0)
        x,a=blk(t); hide(g.root,x is None); d=t-a
        if x is not None:
            yg=-.42-.06*(x<-40)-.10*(x<-47); g.root.location=(x,yg,0); o=1 if a>1.9 else ss(d,.0,.18); g.L=mix(V((-.27,-.10,.80)),V((-.62,-.20,1.26)),o); g.R=mix(V((.27,-.10,.80)),V((.62,-.20,1.26)),o); g.eh=[V((-.2,.4,-1)),V((.2,.4,-1))]; g.live(t,(0,0),.10,k=.1,anger=.7,blink=False,pitch=-.02); g.face(smile=.55 if a>2.5 else -.5); SP.location=(x-.75,yg,5.0); aimL(SP,(x-.05,yg,.6)); FK.location=(x-1.7,yg+.35,1.75); aimL(FK,(x,yg,1.35))
        e=(1 if x is not None else 0)*(.72+.28*(math.sin(d*70)>-.2)) if x is not None else 0; SP.data.energy=5200*e; FK.data.energy=(70 if a>2.5 else 170 if a>2 else 260)*e
        # камера: спереди, потом за спину
        an=mix(0,pi*.915,q); R_=mix(2.05,1.42,q)-.10*ss(t,1.7,3.4); C=V((-51.6+math.cos(an)*R_,-math.sin(an)*R_*.72,1.36+.26*q)); T_=V((-51.5,0,1.24)).lerp(V((-45,-.42,1.26)),ss(t,.95,1.62)); y=.012*math.sin(t*37)*ss(t,2.66,2.7); cam_(c,tuple(C),tuple(T_+V((0,y,0))),.04*math.sin(q*pi)-.03*ss(t,1.7,3.4),t,.007)
    return u
# ================================================================ РУЛЕТКА
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
ORD=['st','q1','na','ca','q2','dr','iv','TIw','ne','st','q2','na','ca','q1','dr','iv','CEw','LL','TC','iv','GR','MB','ne','q2','dr','iv']
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); hm=HIM(sash=True); hm.look(0,0,.2); hm.solve(); C['CEw']=group(hm.root); tm=TIM('king'); tm.look(0,0,.2); tm.solve(); C['TIw']=group(tm.root)
    for n_,f_ in(('LL',LLO),('GR',GRZ),('TC',TCH)): p_=f_(); p_.L=V((-.25,-.10,.88)); p_.R=V((.25,-.10,.88)); p_.look(0,0,.15); p_.face(smile=-.4); p_.solve(); C[n_]=group(p_.root)
    row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); SPc=1.22; WINi=ORD.index('MB')
    def capsule(x,k):
        g=empty((x,0,0),row); q=k[0]=='q'; IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red if q else wht,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red if q else wht,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        n='pl_'+('q' if q else k.lower()); IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=n,rough=.6,emit=.55,ecol='#000',etex=n),parent=g); return g
    for i,k in enumerate(ORD):
        g=capsule(i*SPc,k)
        if k=='MB': win=GEN(hands=('relax','point')); win.root.parent=g; win.root.location=(0,0,.17); win.root.scale=(.86,)*3; W=whistle(win)
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.02); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.8,-1.7,2.2),0,'#fff0d8',.5,(0,0,1.6))
    GW=[o for o in win.root.parent.children if o.type=='MESH' and GL.name in [m.name for m in o.data.materials if m]]
    for l in LT+[KL]: nolight(l,GW[0])   # иначе стекло победителя светлеет и лицо выходит бледным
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
        # «Килиан Мбаппе» — медленный взгляд; «Диктатор» — удар кулаком в ладонь и палец на себя: пасуй только мне
        y=ss(t,4.35,4.95); z=ss(t,5.55,5.86); e_=math.exp(-max(0,t-5.90)*9)*(t>=5.90); f_=ss(t,6.55,6.95); pk=.05*math.sin(cl((t-7.0)/.24)*pi)+.05*math.sin(cl((t-7.34)/.24)*pi)
        win.L=mix(V((-.25,-.10,.76)),V((-.30,-.06,.84)),z); win.R=mix(mix(V((.25,-.10,.76)),V((.17,-.46,1.42)),z),V((.205+pk*.4,-.36-pk*.5,1.34)),f_); win.eh=[V((-1,.4,-.4)),V((1,.0,-.5))]
        win.live(t,(-.30*(1-y)+.0,.0),.42-.24*y-.10*z,yaw=-.22*(1-y)+.02,pitch=.05*(1-y)-.02+.04*e_,lean=.05*z*(1-f_),k=.3,anger=.25+.65*z-.35*f_,blink=t>4.4 and t<5.4,dz=-.016*e_); win.face(smile=-.45+.75*f_)
        q=glide(cl(t/3.5)); z=ss(t,4.10,5.1); y=ss(t,4.9,7.3); p0=(.34-.34*q,-5.05+.35*q,1.62); p=mix(mix(p0,(.14,-2.85,1.56),z),(-.05,-1.98,1.52),y); tg=mix(mix((0,0,1.52),(0,0,1.52),z),(.0,0,1.46),y); sh_=.016*math.exp(-max(0,t-5.90)*8)*math.sin((t-5.90)*70)*(t>5.90); c.look(V(p)+V((0,0,sh_)),V(tg)+V((0,0,sh_)),-.01*math.sin(t*1.1))
    return u

