from lk import *
from meta import M as ML
import os,random
exec(open(D+'/ik.py').read()[open(D+'/ik.py').read().index('def dcloud('):open(D+'/ik.py').read().index('def armprop(')])
T0={a:b for a,b,c in ML}; A=lambda n,x: x-T0[n]

def up(c,p,q,t=0,a=.006,roll=0,lens=None): cam_(c,p,q,roll,t,a,lens)
def lerp(t,a,b,P,Q,e=ss): k=e(t,a,b); return mix(V(P),V(Q),k)
def dcl(n,r,**k): return dcloud(n,r,**k)
def sunset(c='#ff5a2a'): sky_grad('#ff7a30','#4a1020',1.0,0,.45); light('SUN',(0,0,20),1.2,c,.05,(5,-8,-2)); fast()
def sq(n=0,half=7.5,e=0,seed=1):   # площадь: дома по периметру, собор
    C=[fhouse(k,e=e) for k in range(4)]
    for i in range(4): ginst(C[(i+seed)%4],((i-1.5)*5.4+(0 if i<2 else 0),17.5,0)) if i not in(1,2) else None
    for i in range(5): [ginst(C[(i+(s>0)+seed)%4],(s*(half+2.7),-3+i*5.3,0),(0,0,-s*pi/2)) for s in(-1,1)]
    cathedral((2.0,30,0),1.0)
# ================================================================ ХУК: ПАДЕНИЕ СКВОЗЬ ГОДЫ
@shot
def s_drop():
    sky('#140808',.35); L=Lift(power=60); L.doors(0); h=HERO(hands=('open','open')); c=Cam(24); SL=light('AREA',(0,-.70,2.2),0,'#fff2e0',.9,(0,.4,1.2)); [setattr(o,'hide_render',True) for g in [d for d,q in L.D] for o in g.children]
    def u(t,k):
        i=min(11,int(t*12)); L.year(YRS[i]); f=ss(t,.10,.45); h.root.location=(-.24+.03*math.sin(t*9),.12,.05+.24*f+.05*math.sin(t*7)); w=math.sin(t*15)
        h.stand(-.10,-.16-.06*w,.12,.02+.06*w,.10*f,.02,hip=.76); h.L=V((-.52,-.12,1.42+.22*f+.05*w)); h.R=V((.46,-.22,1.02-.10*w)); h.eh=[V((-.4,.5,-.8)),V((.4,.5,-.8))]
        h.live(t,(.2*w,-.3+.5*(t>.6)),0,blink=False,brow=1,yaw=.08*w,pitch=-.05,roll=.12*math.sin(t*8),k=.6); h.face(smile=-.4,open=.75+.2*math.sin(t*22),w=1.0)
        q=(t*3.4)%1; SL.location=(0,-.72,-.2+2.8*q); SL.data.energy=60*math.sin(q*pi); L.lit(.35+.45*(math.sin(t*37)>-.3),34); up(c,(.10*math.sin(t*13),-1.55-.0*t,.95+.05*math.sin(t*31)),(0,.1,1.28),t,.010,.10*math.sin(t*5)); c.c.lens=21+3*t
    return u
@shot
def s_shaft():
    sky('#0a0608',.3); L=Lift(shell=True,power=80); L.doors(.18); L.lit(1,20); W=mat('#6a4a42',tex='concrete',rough=.95,tint='#a8705c'); [box((.3,5,70),(s*2.0,0,0),W,0,uv=.35) for s in(-1,1)]; box((5,.3,70),(0,1.9,0),W,0,uv=.35); R=[]; red=emat('#ff3a20',14); wh=emat('#fff0d0',12); K=mat('#2a2224',rough=.4,metal=.6)
    for i in range(12): g=empty((0,0,0)); [IK(box((.22,3.6,.34),(s*1.78,0,0),K,.02,parent=g),.012) for s in(-1,1)]; IK(box((3.8,.22,.34),(0,1.66,0),K,.02,parent=g),.012); [plane(.7,.16,(s*1.0,1.52,0),red if i%3 else wh,parent=g) for s in(-1,1)]; R.append(g)
    P=light('AREA',(0,-3.2,4.6),260,'#ff8a60',2.4,(0,0,1.4)); SP=[sph(.022,(0,0,0),emat('#ffc040',30),None,(1,1,5),8) for _ in range(44)]; r=random.Random(3); Q=[(r.choice((-1,1)),r.random(),r.uniform(-.7,.7),r.uniform(2,6)) for _ in SP]; c=Cam(26)
    def u(t,k):
        v=-13; [setattr(g,'location',(0,0,((i*2.6-v*t)%31.2)-17)) for i,g in enumerate(R)]; L.g.location=(.05*math.sin(t*41),0,.35*math.sin(t*4)); L.g.rotation_euler=(.03*math.sin(t*23),.055*math.sin(t*17),0); L.year(YRS[min(12,8+int(t*9))])
        for o,(s,a,y,w) in zip(SP,Q): z=(a+t*w*.6)%1; o.location=(s*(1.42-.55*z*(y+.2)),y-.9*z,.2+6*z); o.scale=(1,1,5*(1-z)+.01)
        up(c,(mix(-.8,.7,k),-4.4+.7*k,mix(5.6,3.0,k)),(0,0,mix(.4,1.1,k)),t,.02,mix(-.16,.12,k))
    return u
def peek(L,h,c,t,e):   # двери рывком открылись и захлопнулись
    o=eo(t,.03,.17)*(1-ei(t,e-.16,e-.02)); L.doors(o); h.root.location=(-.44,-.02,0); h.root.rotation_euler=(0,0,pi-.30); h.stand(); h.L=V((-.30,-.40,1.25)); h.R=V((.30,-.40,1.25)); h.live(t,(0,0),0,yaw=.2,lean=-.06); up(c,(.24,-1.12+.16*t,1.46+.05*math.exp(-t*8)*math.sin(t*60)),(.10,2,1.46),t,.008,.03*math.sin(t*20))
@shot
def s_p1912():
    sky_grad('#2a4a74','#060c20',.8,0,.4); fast(); L=Lift(yaw=pi,back=False,power=26); L.year(1912); h=HERO(hands=('open','open')); w=plane(300,300,(0,140,-1.2),water(),(-pi/2,0,0)); 
    S=empty((1.5,26,-1)); S.rotation_euler=(0,-.42,0); H_=mat('#16161c',rough=.5); IK(loft(srings([(-16,.3,.3),(-10,2.4,2.0),(10,2.6,2.4),(15,1.4,1.8),(16.5,.2,1.2)],3),H_,S,(0,0,2),(0,pi/2,0),seg=24),.08); IK(box((20,2.6,1.7),(0,0,4.8),mat('#e8e0d0',rough=.7),.05,parent=S),.06); wn=emat('#ffc460',9); [plane(.42,.32,(-9.2+i*.8,-1.33 if z>3 else -2.52,z),wn,parent=S) for i in range(24) for z in(4.5,5.1,2.6)]; [IK(cyl(.8,4.2,(x,0,7.4),mat('#d0843c',rough=.6),S,seg=18),.06) for x in(-6,-2,2,6)]
    r=random.Random(5); [IK(box((r.uniform(.5,1.6),r.uniform(.5,1.2),.35),(r.uniform(-6,6),r.uniform(5,18),-1.1),mat('#dff0ff',rough=.3),.08,(r.uniform(-.1,.1),r.uniform(-.1,.1),r.random())),.015) for _ in range(16)]; [sph(.05,(r.uniform(-30,30),70,r.uniform(5,45)),emat('#ffffff',6),None,(1,1,1),6) for _ in range(80)]; light('SUN',(0,0,20),.8,'#9db9ff',.1,(3,8,-3)); light('AREA',(0,3,3),130,'#8fc0ff',2,(0,0,1.2)); c=Cam(23)
    return lambda t,k: peek(L,h,c,t,.62)
@shot
def s_p1793():
    sky_grad('#ff8a4a','#3a1420',1.0,0,.4); fast(); L=Lift(yaw=pi,back=False,power=26); L.year(1793); h=HERO(hands=('open','open')); cobb(); B=mat('#160c10',rough=.9); IK(box((5,4,1.1),(0,19,.55),B,.03),.02); [IK(box((.24,.24,5.2),(s*.62,19,3.7),B,.02),.02) for s in(-1,1)]; IK(box((1.7,.3,.3),(0,19,6.3),B,.02),.02); bl=IK(prism([(-.5,0),(.5,.35),(.5,.85),(-.5,.85)],.06,mat('#d8dce4',rough=.2,metal=.7),None,(0,19,5.0)),.015); IK(box((1.0,.3,.5),(0,19,1.5),B,.03),.02)
    r=random.Random(2); g=[FK(i,line=.009) for i in(0,2,5,7)]; [p.solve() for p in g]; G=[group(p.root) for p in g]; [ginst(G[i%4],((i%7-3)*.75+r.uniform(-.2,.2),5+1.1*(i//7),0),(0,0,pi)) for i in range(21)]; [IK(cyl(.03,3.4,(r.uniform(-3,3),r.uniform(5,8),1.7),B,None,(0,r.uniform(-.1,.1),0)),.008) for _ in range(9)]; light('AREA',(0,3,4),220,'#ff7a50',2,(0,6,1)); c=Cam(23)
    def u(t,k): bl.location.z=5.0-3.1*ei(t,.26,.40); peek(L,h,c,t,.62)
    return u
@shot
def s_p1666():
    sky_grad('#ff7a20','#2a0c0c',1.0,0,.45); fast(); L=Lift(yaw=pi,back=False,power=26); L.year(1666); h=HERO(hands=('open','open')); cobb(); fstreet(4,3,2.4,e=3); r=random.Random(4); F=Fire([(r.choice((-1,1))*r.uniform(1.6,3.2),5+i*1.1,r.choice((0,3,5.6)),2.6,3.6) for i in range(13)]+[(0,17,0,8,9)],7); [light('POINT',(s*1.6,6+4*i,2.6),500,'#ff7a28',.5) for i in range(2) for s in(-1,1)]; bm=IK(box((3.6,.35,.35),(0,0,0),mat('#2a1410',tex='wood_dark',rough=.9),.03),.02); c=Cam(23)
    def u(t,k): F.u(t); q=ei(t,.16,.42); bm.location=(.3,4.2,4.8-4.5*q); bm.rotation_euler=(0,.5-.35*q,.2); peek(L,h,c,t,.71)
    return u
# ================================================================ СТРАСБУРГ 1518: раскрытие
@shot
def s_land():
    day(sun=(3,-7,-5),half=3.2,y0=4); L=Lift(yaw=pi,back=False,power=40); h=HERO(hands=('open','relax')); f=FRAU(); f.root.location=(.35,9.5,0); c=Cam(23); GL=light('AREA',(0,1.7,1.5),0,'#ffe0a8',1.4,(0,-.5,1.2)); f0=A('land',4.42)
    def u(t,k):
        n=len(YRS)-1; q=cl(t/f0); L.year(YRS[int(19+(n-19)*(1-(1-q)**2.2))] if q<1 else 1518); w=(math.sin(t*50)>0) if t<f0 else 1; o=ss(t,f0+.06,f0+.75); L.doors(o); L.lit(.12+.5*w*(t<f0)+.75*(t>=f0),50*(t<f0)); GL.data.energy=90*o*(1-ss(t,f0+.8,2.4)*.7)
        h.root.location=(-.40,.02,0); h.root.rotation_euler=(0,0,pi-.12); h.stand(); a=1-ss(t,f0+.2,f0+.9); h.L=V((-.24-.05*a,-.10-.3*a,.86+.45*a)); h.R=V((.24+.05*a,-.10-.3*a,.86+.45*a)); h.live(t,(0,.1),.05,yaw=-.18,lean=.03,dz=.04*math.exp(-max(0,t-f0)*7)*math.sin(max(0,t-f0)*40)*(t>f0)); dance(f,t,0)
        j=math.exp(-max(0,t-f0)*6)*(t>f0)*.05*math.sin(t*70); up(c,V((.22,-1.05,1.48+j))+V((-.02,2.0,-.02))*ss(t,1.5,4.3),(.24,8,1.34),t,.007,.05*math.sin(t*16)*(t<f0)); c.c.lens=23+17*ss(t,1.7,4.3)
    return u
@shot
def s_rule():
    day(); L=Lift((0,2.0,0),shell=True); L.doors(1); L.year(1518); h=HERO(); c=Cam(30)
    def u(t,k):
        q=ss(t,.10,1.15); h.root.location=(0,1.75-1.15*q,.04*(1-ss(t,.6,.9))); h.walk(min(t,1.3)*1.25+.2,.24*(1-ss(t,.9,1.3))); h.live(t,(0,-.2),.05); up(c,lerp(t,0,1.45,(-.75,-1.15,.30),(-.55,-1.0,.24)),(.0,.75,.36),t,.005)
    return u
@shot
def s_sil():
    sunset(); cobb(); C=Crowd(line=.007); r=random.Random(3); [C.put(i,(i-3.5)*.78+r.uniform(-.1,.1),3.2+1.5*(i%2),r.uniform(-.6,.6)) for i in range(8)]; [C.put(i*3,(i-5.5)*.95,7+1.2*(i%3),r.uniform(-1,1)) for i in range(12)]; BK=mat('#0c0406',rough=1)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and any(q is not None for q in [o.parent]) and not o.name.startswith('fl'): 
            for i in range(len(o.data.materials)): o.data.materials[i]=BK
    plane(16,16,(0,40,7),emat('#ffb050',2.6,.9,tex='glow',alphatex=True)); disc(3.6,(0,39,6.6),emat('#ffd080',3.0)); c=Cam(30)
    def u(t,k): C.u(t,1.15,.3); up(c,(mix(-.5,.4,k),-2.6+.7*k,.55),(0,6,1.75),t,.006)
    return u
# ================================================================ ИЮЛЬ
@shot
def s_july():
    day(1.1); C=Crowd((0,3)); c=Cam(30); plane(9,9,(-9,45,31),emat('#fff0b0',3,.9,tex='glow',alphatex=True)); disc(1.5,(-9,44.5,31),emat('#fff4c8',9)); P=[FK(5),FK(2)]
    for p,x,y,a in zip(P,(-1.4,1.2),(3.4,6),(.4,-.5)): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,a)
    def u(t,k): [p.live(t,(0,.1),.5,lean=.10,pitch=.2) for p in P]; up(c,(0,-3+1.6*k,mix(6.6,3.4,ss(k))),(-1.0,24,mix(12.5,6.0,ss(k))),t,.004)
    return u
@shot
def s_heat():
    day(1.1,st=True); p=FK(5,hands=('open','relax')); M=mat('#d8f0ff',rough=.04,spec=1,emit=.3,ecol='#cfeaff'); f=p.front; D=[(sph(.013,(0,0,0),M,p.head,(1,.6,1.4),10),x,z,i*.23) for i,(x,z) in enumerate(((-.09,.30),(.04,.315),(.10,.27),(-.03,.25),(-.125,.18),(.125,.16)))]; c=Cam(46)
    def u(t,k):
        for o,x,z,a in D: q=(t*.7+a)%1; zz=z-.13*q*q; o.location=(x,f(zz,abs(x))-.008,zz)
        w=math.sin(t*9); p.L=V((-.24+.02*w,-.36,1.42+.05*w)); p.live(t,(0,.5),.45,brow=.7,pitch=.04,yaw=.06*math.sin(t*2)); p.face(-.4,.42+.1*math.sin(t*7),.9); up(c,(.22-.12*k,-1.55+.15*k,1.58),(0,0,1.50),t,.004)
    return u
@shot
def s_out():
    day(half=3.2); f=FRAU(); P=[FK(0),FK(3)]; P[0].root.location=(1.9,6.5,0); P[1].root.location=(-1.9,8.5,0); [setattr(p.root,'rotation_euler',(0,0,a)) for p,a in zip(P,(-.8,.7))]; c=Cam(34); t1=A('out',16.25)
    def u(t,k):
        q=ss(t,0,t1-.15); x=mix(-2.35,.10,q); y=mix(4.4,2.7,q); f.root.location=(x,y,0); a=mix(1.0,.0,ss(t,.9,t1)); f.root.rotation_euler=(0,0,a)
        if t<t1: w=1-ss(t,t1-.35,t1-.1); f.walk(t*1.7,.24*w); f.live(t,(0,.1),.15,yaw=-.15*(1-w),dz=0)
        else: d=ss(t,t1,t1+.35); dance(f,t-t1,0,amp=d,arms=d); f.L=mix(V((-.25,-.10,.86)),f.L,d); f.R=mix(V((.25,-.10,.86)),f.R,d); f.root.rotation_euler=(0,0,.5*math.sin((t-t1)*2.2))
        [p.live(t,(0,0),.1) for p in P]; up(c,lerp(t,0,3.2,(1.25,-1.6,1.35),(-.1,-1.3,1.0)),lerp(t,0,1.7,(-1.2,4.0,1.15),(.08,2.7,1.0)),t,.006)
    return u
@shot
def s_nomus():
    day(half=3.2); f=FRAU(); f.root.location=(-.15,5.2,0); P=[FK(5,hands=('relax','relax')),FK(3),FK(7)]
    for p,x,y,a in zip(P,(-.52,.60,.98),(1.3,1.5,2.7),(2.75,-2.7,-2.4)): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,a)
    c=Cam(38)
    def u(t,k):
        dance(f,t+.9,0); [(p.live(t+i,(0,0),.05,brow=.8,yaw=s*(-.9+1.5*ss(t,.25+.1*i,.6+.1*i))),) for i,(p,s) in enumerate(zip(P,(1,-1,-1)))]; up(c,(mix(.25,-.05,k),-1.5+.35*k,1.55),(-.05,4,1.25),t,.005)
    return u
@shot
def s_face():
    day(half=3.2); f=FRAU(); T=tears(f,1); c=Cam(50)
    def u(t,k): b=dance(f,t+2,.0,amp=.75,look=(.25*math.sin(t*3),-.05),lid=.0); f.face(-.75,.22+.10*math.sin(t*5),.8); T(t); up(c,(.18-.25*k,-1.75+.35*k,1.55),(.0,0,1.50+b*.5),t,.004)
    return u
@shot
def s_night():
    nightc(half=3.2,moonp=(-1.6,60,19),dom=False); f=FRAU(); f.root.location=(.1,3.1,0); light('SPOT',(-3.2,9,6.4),1500,'#a8c4ff',.12,(.1,3,.6),46,.6); K=light('AREA',(2.4,-.6,3.0),55,'#ffb060',.7,(.1,3,1.1)); c=Cam(32); w=FK(5); w.root.location=(2.15,4.6,0); w.root.rotation_euler=(0,0,-1.0); cd=candle(w.body,(-.24,-.42,1.02),.12,14)
    def u(t,k): dance(f,t+3,0,lid=.35); f.root.rotation_euler=(0,0,.6*math.sin(t*1.6)); w.L=V((-.24,-.38,1.00)); w.live(t,(0,.05),.2,brow=.9,yaw=.05); flick(cd[1],cd[2],t,14); up(c,(mix(-.55,.35,ss(k)),-2.2+.5*k,1.0),(.25,3.4,1.30),t,.005)
    return u
@shot
def s_day3():
    day(half=3.2); f=FRAU(); 
    for A_,B,q in f.legs: setm(q,mat('#5a3420',rough=.95)); IK(loft(srings([(.0,.030,.028),(.05,.036,.036),(.055,.030,.03)],2),mat('#caa284',tex='skin_d1',rough=.6,tint='#f0c8a8'),q,(0,-.085,.0),seg=14),.002); [tube([(-.045,y,.050),(.045,y+.02,.055)],.005,mat('#d8c8a0'),q,res=1) for y in(-.03,.0,.03)]
    DC=dcl(9,.30,seed=2,c='#e8d0a0',a=.35,life=.5); c=Cam(36)
    def u(t,k): dance(f,t+5,0,amp=1.05); i=int(t*2.15); DC(t-i/2.15,(.1*(-1)**i,-.1,.03)); up(c,lerp(t,.5,2.4,(-.55,-1.25,.16),(.45,-2.35,.55)),lerp(t,.9,2.4,(0,0,.24),(0,0,1.12)),t,.006)
    return u
@shot
def s_w34():
    day(half=3.6); C=Crowd(); C.ring(33,0,5.4,4,lambda x,y:abs(x)>3.2 or(abs(x)<.6 and y<4),.80,0,5.2); f=FRAU(); f.root.location=(.05,1.9,0); c=Cam(32)
    def u(t,k): C.u(t); dance(f,t,0); f.root.rotation_euler=(0,0,.4*math.sin(t*2)); up(c,(mix(.7,-.5,ss(k)),-2.4+.5*k,mix(1.1,2.3,ss(k))),(0,5,mix(1.3,1.0,k)),t,.006)
    return u
@shot
def s_w400():
    day(1.1,st=False,dom=False); sq(); C=Crowd(line=.012); C.ring(400,0,12,6,lambda x,y:abs(x)>7.0 or y>15 or y<-6,.62,0,4.5); f=FRAU(line=.010); f.root.location=(0,-.4,0); c=Cam(30)
    def u(t,k): C.u(t); dance(f,t,0); up(c,lerp(t,0,2.4,(.3,-4.2,1.8),(-1.0,-9.2,9.6)),lerp(t,0,2.4,(0,4,1.5),(0,6.5,.5)),t,.006)
    return u
@shot
def s_cry():
    day(half=3.6); C=Crowd((0,2,4,5)); C.ring(14,3,7,9,lambda x,y:abs(x)>3 or y<2.4,.9,0,3); a,b=FK(3),FK(7,hands=('open','open')); b.hatg.scale=(.001,)*3; T1,T2=tears(a,2),tears(b,2); c=Cam(33); t1=A('cry',31.86)
    def u(t,k):
        C.u(t); a.root.location=(-.32,0,0); b.root.location=(.42,.35,0); dance(a,t+1,0,amp=.7,look=(.2,-.1)); dance(b,t+1.3,.4,amp=.7,look=(-.1,0)); q=ss(t,t1-.05,t1+.4); b.R=mix(b.R,V((.10,-.72,1.36+.03*math.sin(t*12))),q); a.L=mix(a.L,V((-.12,-.66,1.30+.03*math.sin(t*11))),q); a.face(-.9,.35+.2*math.sin(t*9),.9); b.face(-.9,.45+.25*math.sin(t*8),.9); T1(t); T2(t+.4); up(c,(.10-.12*k,-2.35+.35*k,1.55),(.04,0,1.44),t,.006)
    return u
@shot
def s_legs():
    day(half=3.6); P=[FK(i) for i in(1,0,3,2,7)]; c=Cam(32); [setattr(p.root,'location',((i-2)*.62,.25*(i%2),0)) for i,p in enumerate(P)]; C=Crowd((4,5)); [C.put(i,(i-4)*.75,2.4+.8*(i%2),0) for i in range(9)]
    def u(t,k):
        C.u(t); [dance(p,t,i*.0+(.5 if i%2 else 0),amp=1.15) for i,p in enumerate(P)]; up(c,(mix(-.9,.75,ss(k)),-2.25,.24),(mix(-.45,.35,ss(k)),0,.34),t,.006)
    return u
# ================================================================ ЛЕКАРИ, СЦЕНА
@shot
def s_doc():
    sky('#3a2a20',.5); W=mat(tex='limew2' if os.path.exists(D+'/tex/limew2.png') else 'limew',rough=.95,tint='#c8a070'); box((7,.2,4),(0,2.3,2),W,0,uv=.4); floor(8,8,mat(tex='wood_desk',rough=.6),(0,0,0),.6); WD=mat(tex='wood_dark',rough=.85); [IK(box((.22,.22,4),(x,2.15,2),WD,.02),.012) for x in(-1.7,1.7)]; [IK(box((3.2,.36,.07),(0,2.0,z),WD,.01),.008) for z in(1.75,2.35)]
    r=random.Random(3); [(flask(None,(x,1.95,z+.11),r.choice(('#e8b020','#4aa060','#c03a2c','#5a80c0'))) if i%3 else book(None,(x,1.95,z+.06),.8)) for z in(1.79,2.39) for i,x in enumerate(np_(-1.4,1.4,9))]; IK(box((2.6,.9,.10),(0,-.15,.80),WD,.02),.012); P=[DR(1),DR(0,hands=('point','hold')),DR(2)]
    for p,x,y,a in zip(P,(-.72,.02,.76),(.62,.72,.62),(.45,0,-.45)): p.root.location=(x,y,0); p.root.rotation_euler=(0,0,a)
    fl=flask(); cd=candle(None,(-.55,-.15,.86),.22,22); cd2=candle(None,(.62,-.2,.86),.16,16); light('AREA',(-1.8,-2.4,3.0),90,'#ffc890',1.0,(0,.4,1.2)); light('AREA',(2.4,-1.2,2.2),30,'#8ab0ff',1.0,(0,.4,1.2)); c=Cam(38); t1=A('doc',36.05)
    def u(t,k):
        q=ss(t,t1-.12,t1+.10); p=P[1]; p.L=mix(V((-.22,-.40,.98)),V((-.26,-.30,1.72)),q); p.R=V((.24,-.42,1.06)); p.live(t,(0,.1*(1-q)),.18,brow=-.2+.9*q,anger=.2,pitch=-.05*q,k=.5); p.face(.2,talk(t,.2,1.05)+talk(t,1.18,2.48),.9); fl.location=(p.root.matrix_world@p.R)+V((0,-.03,.05))
        for i in(0,2): s=1 if i==0 else -1; P[i].L=V((-.18,-.42,1.0)); P[i].R=V((.18,-.42,1.0)); n=.13*max(0,math.sin((t-1.3)*8))*(t>1.3); P[i].live(t+i,(.35*s*(1-0*q),.0),.25,yaw=.35*s,pitch=n)
        for a_ in(cd,cd2): flick(a_[1],a_[2],t,20)
        up(c,(mix(.35,-.10,ss(k)),-2.55+.55*ss(t,1.0,1.6),1.45),(.0,.6,1.38),t,.004)
    return u
def fiddler(i=2): p=FK(i,hands=('hold','hold')); W=mat('#a8622c',rough=.3,spec=.7); g=empty((0,0,0),p.body); IK(loft(srings([(0,.03,.03),(.03,.085,.03),(.10,.095,.034),(.16,.060,.030),(.22,.080,.032),(.28,.05,.03),(.30,.02,.02)],3),W,g,seg=20),.004); IK(box((.028,.026,.30),(0,0,.42),mat('#2a1810'),.004,parent=g),.003); b=empty((0,0,0),p.body); IK(cyl(.008,.62,(0,0,0),mat('#5a3018'),b),.002); return p,g,b
def fid_u(p,g,b,t,rate=2.15):
    q=math.sin(t*rate*2*pi); p.L=V((-.40,-.36,1.28)); p.R=V((.26+.10*q,-.42,1.20-.05*q)); g.location=(-.13,-.20,1.21-.98 if 0 else 1.21); g.rotation_euler=(1.35,-.0,.75); b.location=(.10+.10*q,-.40,1.26-.05*q); b.rotation_euler=(.2,1.15,0); p.live(t,(0,.1),.3,roll=.12,pitch=.08*q,side=.03*q); p.face(.4,0,.8)
def drummer(i=0): p=FK(i,hands=('hold','hold')); d=drumk(p.body,(0,-.36,.82),.21,.28); S=[empty((0,0,0),p.body) for _ in(0,1)]; [IK(cyl(.012,.34,(0,-.12,.03),mat('#d8b070'),s,(pi/2-.2,0,0)),.003) for s in S]; return p,d,S
def drum_u(p,S,t,rate=2.15):
    for k,s in enumerate(S): z=abs(math.sin((t*rate+k*.5)*pi)); v=V(((-.17,.17)[k],-.26,1.02+.20*z)); setattr(p,'LR'[k],v); s.location=v; s.rotation_euler=(-.5*z+.15,0,(-.25,.25)[k])
    p.live(t,(0,.05),.15,pitch=.08*math.sin(t*rate*2*pi),dz=.01*math.sin(t*rate*2*pi)); p.face(.3,0,.8)
def stage3(y=7,h=.95):
    W=mat(tex='wood_desk',rough=.85); [IK(box((.40,3.0,.10),((i-6.5)*.42,y,h),W,.01,uv=.6),.008) for i in range(14)]; [IK(box((.16,.16,h),(x,y-1.4,h/2),W,.01),.010) for x in np_(-2.7,2.7,6)]; [IK(box((.14,.14,3.0),(s*2.8,y+1.3,h+1.5),W,.01),.010) for s in(-1,1)]; [prism([(-.22,0),(.22,0),(0,-.38)],.02,mat(('#c8342c','#e8c050','#3f7a6a')[i%3],rough=.9),None,(-2.6+i*.4,y+1.3,h+2.95-.35*math.sin(i/13*pi)),bevel=0) for i in range(14)]
@shot
def s_worse():
    day(st=False,dom=False); sq(half=8.5); stage3(5.6); F,g,b=fiddler(2); D_,d,S=drummer(0); F2,g2,b2=fiddler(4)
    for p,x in((F,-1.35),(D_,0),(F2,1.4)): p.root.location=(x,5.4,1.0)
    C=Crowd(rate=2.6); C.ring(46,0,5,12,lambda x,y:y>3.7 or(abs(x)<.4 and y<1),.72,0,1.4); [setattr(o,"hide_render",True) for o,x,y,a,j in C.I if y<-1.2 and j%8==4]; c=Cam(32)
    def u(t,k): C.u(t,1.3,.9); fid_u(F,g,b,t,2.6); fid_u(F2,g2,b2,t+.2,2.6); drum_u(D_,S,t,2.6); up(c,(mix(-1.0,.8,ss(k)),-4.1+.8*k,mix(2.5,2.1,k)),(0,5,1.55),t,.008,.04*math.sin(t*4))
    return u
@shot
def s_fall():
    day(half=3.6); C=Crowd((0,1,2,3)); C.ring(16,2.0,6.5,8,lambda x,y:abs(x)>3 or y<1.6,.9,0,3); p=FK(4); p.root.location=(-.1,.2,0); DC=dcl(16,.8,seed=5,c='#e8d0a0',a=.5,life=.9); c=Cam(36); t1=.62
    def u(t,k):
        C.u(t); q=ei(t,.18,t1); dance(p,min(t,.30)+2,0,amp=1-ss(t,.1,.3),lid=.5+.5*q); p.root.rotation_euler=(0,1.45*q-.05*math.exp(-max(0,t-t1)*8)*math.sin(max(0,t-t1)*30)*(t>t1),0); p.root.location=(.10-.60*q,.2,.17*q); p.L=V((-.40,-.25,1.35)); p.face(-.3,.4,.8); DC(t-t1+.02,(.25,.1,.05)); up(c,(mix(.3,.05,k),-2.7,mix(1.1,.55,ss(t,.1,.7))),(.10,.3,mix(1.0,.45,ss(t,.1,.65))),t,.006+.02*math.exp(-max(0,t-t1)*8)*(t>t1))
    return u
@shot
def s_lying():
    day(half=3.6,sun=(5,-7,-3)); C=Crowd((0,1,2,3,6)); C.ring(16,2,7,18,lambda x,y:abs(x)>3 or y<2.3,.9,0,4.2); P=[FK(4),FK(7)]
    for p,x,y,a in zip(P,(-.95,1.25),(.35,1.25),(0,2.7)): p.root.rotation_euler=(0,1.5,a); p.root.location=(x,y,.18); p.stand(0,.05,0,-.05,.05,.0); p.L=V((-.35,-.35,1.25)); p.R=V((.2,-.35,1.15)); p.live(0,(0,.2),1.0,blink=False); p.face(-.1,.15,.6)
    P[1].hatg.scale=(.001,)*3; X_=FK(7,detail=False); H_=X_.hatg; H_.parent=None; X_.root.location=(0,-30,-30); c=Cam(34); t1=A('lying',45.55)
    def u(t,k):
        C.u(t); w=(1-ss(t,t1-.5,t1)); P[0].stand(0,.05-.07*math.sin(t*13)*w,0,-.05+.07*math.sin(t*13)*w,.05,.0); P[0].live(t,(0,.2),1.0,blink=False); H_.scale=(1,1,1); a=t*1.1*(1-.5*k); H_.location=(1.1-.75*ss(t,0,2.2),-.25,.05); H_.rotation_euler=(.12*math.sin(t*4)*(1-k),0,a); up(c,(mix(.65,.15,ss(k)),-2.5+.45*k,.42),(-.05,.5,.42),t,.004)
    return u
@shot
def s_ban():
    day(half=3.2); IK(box((3.4,.2,4),(0,1.2,2),mat(tex='wood_desk',rough=.9,tint='#b08a68'),0,uv=.5),.01); n=empty((0,1.06,1.55)); IK(box((.92,.02,1.18),(0,0,0),mat('#d8c494'),.004,parent=n),.006); plane(.90,1.16,(0,-.014,0),mat(tex='ban18',rough=.9),parent=n); K=[sph(.028,(s*.38,-.03,.52),mat('#3a3036',rough=.3,metal=.7),n) for s in(-1,1)]; [IK(o,.004) for o in K]; dr=drumk(None,(.50,.55,.36),.24,.36); dr.rotation_euler=(1.15,.2,.5); H=empty((0,0,0)); IK(box((.12,.12,.24),(0,0,0),mat('#4a4448',rough=.35,metal=.7),.015,parent=H),.006); IK(cyl(.022,.5,(0,-.25,0),mat(tex='wood_desk'),H,(pi/2,0,0)),.004); DC=dcl(10,.5,seed=3,c='#e8d0a0',a=.4,life=.6); c=Cam(40)
    def u(t,k):
        q=eo(t,.0,.16); n.location=(0,1.06,1.55+.0*q); n.scale=(1.5-.5*q,)*3; n.rotation_euler=(0,.05*math.exp(-t*7)*math.sin(t*30),0); w=.34*abs(math.cos(cl((t-.12)/.42)*pi)); H.location=(-.38-.02,.94-w-.10*ss(t,.6,.9),2.07+.25*w+1.2*ss(t,.6,.95)); H.rotation_euler=(-.6*w-.2,0,0); DC(t-.14,(0,.9,1.5)); up(c,(mix(-.2,.10,k),-1.25+.25*k,1.42),(.03,1.0,1.36),t,.004)
    return u
@shot
def s_late():
    day(half=3.6,sun=(5,6,-3)); C=Crowd(); C.ring(34,0,6,21,lambda x,y:abs(x)>3.2 or y<2.2,.78,0,5); dr=drumk(None,(.42,.15,.19),.24,.36); [IK(cyl(.012,.36,(-.2+.1*i,-.05-.12*i,.02),mat('#d8b070'),None,(pi/2,0,.6+.5*i)),.003) for i in(0,1)]; tube([(-.14+.42,.05+.15-.12,.376),(.42,.13,.378),(.52,.22,.376),(.60,.18,.376)],.012,mat('#1a0e0c'),res=1); c=Cam(32)
    def u(t,k): C.u(t,1.2); up(c,(mix(.5,-.1,ss(k)),-1.9,.62),(.05,4,.95),t,.005)
    return u
@shot
def s_cart():
    sky_grad('#ffc890','#5a78b0',1.0,0,.45); light('SUN',(0,0,20),3,'#ffc070',.03,(6,6,-3)); fast(); hills(70,60,.9,(0,18,-.8),tex='grass18'); M=mat('#5a6a80',rough=1); M2=mat('#7a90ac',rough=1); r=random.Random(2); [IK(loft([(0,q*.9,q*.9),(q*.55,q*.42,q*.42),(q,.05,.05)],m,None,(x,y,-1),seg=7),.10) for x,y,q,m in((-14,46,17,M),(0,58,24,M2),(13,48,19,M),(24,60,25,M2),(-27,58,23,M2))]; floor(5,80,mat(tex='dirt',rough=1),(0,20,.10),.4)
    K=[]; e=empty((0,0,-50)); sph(.01,(0,0,0),M,e); G=group(e)
    for y,ids in((2.2,(1,0,3)),(8.6,(4,6,2)),(15,(5,1,7))): g,b,cu=cart(G,(.2,y,.1),.0,True,0); P=[FK(i) for i in ids]; [(setattr(p.root,'parent',b),setattr(p.root,'location',((-.22,.24,-.12)[j],-.62+.6*j,.78))) for j,p in enumerate(P)]; K.append((g,cu,P,y))
    [IK(sph(1.6,(s*r.uniform(4.5,8),4+3.2*i,2.4),mat('#3f6a3a',rough=1),None,(1,1,1.4),14),.03) for i in range(9) for s in(-1,1)]; [IK(cyl(.2,2.4,(0,0,-40)),.01) for _ in(0,)] ; c=Cam(34)
    def u(t,k):
        for g,cu,P,y in K: g.location=(.2,y-1.25*t,.1); cu(t,1.3); [dance(p,t+y,j*.4,amp=.75) for j,p in enumerate(P)]
        up(c,(mix(-2.9,-2.5,k),-4.6,mix(1.3,1.7,k)),(.2,3.4,1.75),t,.006)
    return u
@shot
def s_shoes():
    sky('#1a1420',.5); fast(2,2,4); floor(14,14,mat(tex='cob18',rough=.7,tint='#8a7a80'),(0,0,0),.4); box((12,.3,5),(0,3.0,2.5),mat(tex='concrete',rough=.95,tint='#8a7068'),0,uv=.4); P=[FK(i) for i in(1,0,3,2)]
    for i,p in enumerate(P): p.root.location=((i-2.0)*.62,1.25,0); shoes(p,'#d0161e','red')
    S=slipper(None,(.94,.60,.0),-.75,1.15); S2=slipper(None,(1.10,.52,.0),-.62,1.15); CD=[candle(None,(x,y,0),h,14,False) for x,y,h in((-1.5,1.9,.35),(-1.32,2.0,.22),(1.75,1.7,.40),(1.92,1.55,.24),(.2,2.4,.3))]; SP=light('SPOT',(1.0,-.2,3.2),0,'#ffd8a0',.10,(1.02,.55,0),20,.5); light('AREA',(-1.6,-2.2,2.2),150,'#ffc898',.8,(0,1,.3)); c=Cam(36)
    def u(t,k):
        for i,p in enumerate(P): q=max(0,math.sin((t*2.15+i*.5)*pi)); p.stand(-.02,0,.02,-.03,.0,.07*q); p.live(t,(0,.2),.3)
        SP.data.energy=170*ss(t,1.2,2.0); [flick(a[1],a[2],t+i,13) for i,a in enumerate(CD)]; q=ss(t,.2,2.3); up(c,mix(V((-1.35,-.75,.30)),V((.92,-.50,.62)),q),mix(V((-.75,1.1,.14)),V((1.0,.55,.04)),q),t,.004)
    return u
# ================================================================ ТЫ
@shot
def s_crowd():
    day(half=3.6,sun=(4,6,-3)); C=Crowd(); C.ring(40,1.1,6,31,lambda x,y:abs(x)>3.2 or(abs(x)<.75 and y<2.4),.80,0,2.4); h=HERO(); h.root.location=(0,1.6,0); c=Cam(34); t1=A('crowd',56.2)
    def u(t,k): C.u(t,1-.0*t); h.stand(); h.L=V((-.25,-.10,.86)); h.R=V((.25,-.10,.86)); h.live(t,(.5*math.sin(t*2.2),0),.02,yaw=.45*math.sin(t*1.8),brow=.7,k=.6); h.face(-.2,.12,.7); up(c,lerp(t,0,3.1,(.9,-3.4,2.6),(.05,-1.0,1.55)),(0,1.6,1.32),t,.005)
    return u
@shot
def s_hear():
    day(half=3.6,sun=(4,6,-3)); C=Crowd((1,2,4,5)); C.ring(18,2,6,33,lambda x,y:abs(x)>3 or y<1.6,.85,0,3); h=HERO(); RL=light('AREA',(1.2,.9,1.9),0,'#ff2a18',.6,(0,0,1.45)); c=Cam(50); B=[A('hear',57.55)+i*.465 for i in range(5)]
    def u(t,k): C.u(t); p=sum(math.exp(-(t-b)*7) for b in B if t>=b); RL.data.energy=60*min(1,p); h.live(t,(-.7+.9*ss(t,.5,.7)-.9*ss(t,1.1,1.25),-.05),0,brow=.95,yaw=-.35+.25*ss(t,.4,.9),roll=-.08,k=.4,blink=False); h.face(-.25,.18+.08*p,.6); up(c,(.42-.22*k,-1.62+.25*k-.05*p,1.54),(0,0,1.49),t,.004)
    return u
def tapfoot(h,t,B,amp=.14):   # носок отбивает ритм: пятка на месте
    q=max([0]+[math.sin(cl((t-b+.20)/.24)*pi)**1.0 for b in B]); f=h.legs[1][2]; return q
@shot
def s_foot():
    day(half=3.6,sun=(4,6,-3)); C=Crowd((0,1,2,3)); C.ring(12,2,6,33,lambda x,y:abs(x)>3 or y<2.2,.85,0,3); h=HERO(); c=Cam(42); B=[A('foot',59.42)+i*.465 for i in range(5)]
    def u(t,k): C.u(t); q=tapfoot(h,t,B[1:]); h.stand(-.02,0,.03,-.03,0,.01+.075*q); h.live(t,(0,.8),.1,pitch=.3); h.legs[1][2].rotation_euler.x=-.38*q; up(c,(.62-.18*k,-1.05+.12*k,.20),(.08,0,.13),t,.003+.004*q)
    return u
@shot
def s_beat():
    day(half=3.6,sun=(4,6,-3)); C=Crowd(); C.ring(26,1.8,6,35,lambda x,y:abs(x)>3 or y<1.7,.82,0,3); h=HERO(hands=('open','open')); c=Cam(34); b1,b2=A('beat',61.40),A('beat',62.34)
    def u(t,k):
        C.u(t); a=math.sin(cl((t-b1+.05)/.55)*pi); b=math.sin(cl((t-b2+.05)/.60)*pi); h.stand(-.02-.12*b,-.34*b,.02+.12*a,-.34*a,.34*b,.34*a,hip=.73); h.L=V((-.36-.2*a,-.20,1.0+.25*a)); h.R=V((.36+.2*b,-.20,1.0+.25*b)); h.eh=[V((-.4,.6,-.8)),V((.4,.6,-.8))]
        h.live(t,(0,.85),0,brow=1,pitch=.22,roll=.10*(b-a),side=.06*(b-a),k=.4,blink=False,dz=-.02); h.face(-.5,.35+.4*max(a,b),.85); up(c,(mix(-.35,.35,ss(k)),-2.75,mix(.9,1.1,k)),(0,0,.95),t,.004+.010*max(a,b)); c.c.lens=34+5*max(a,b)
    return u
@shot
def s_grab():
    day(half=3.6,sun=(4,6,-3)); C=Crowd((1,2,3,5)); C.ring(18,1.8,6,37,lambda x,y:abs(x)>3 or y<1.7,.82,0,3); h=HERO(hands=('hold','hold')); c=Cam(36)
    def u(t,k):
        C.u(t); q=ss(t,.12,.42); s=math.sin(t*21)*(.5+.5*math.sin(t*5)); l=.55*q; z=.12+.03*s; h.stand(-.04,.03,.04,-.10,0,z*(.4+.6*q),hip=.70); h.live(t,(0,.7),0,lean=l,brow=1,anger=-.5,pitch=-.12*q,roll=.05*s,k=.3,blink=False,dz=-.05*q+.006*s); Mi=(h.body.matrix_basis).inverted(); kn=V((.09,-.40,.47+.02*s)); h.L=mix(V((-.25,-.2,.9)),kn+V((-.075,-.02,.03)),q); h.R=mix(V((.25,-.2,.9)),kn+V((.075,-.02,.05)),q); h.eh=[V((-.7,.5,-.2)),V((.7,.5,-.2))]
        h.face(-.8,.28,.9); legs(h,hip=.70); up(c,(mix(-.95,-.6,k),-2.05+.2*k,.88+.01*s),(.0,-.15,.86),t,.005)
    return u
@shot
def s_whisp():
    day(half=3.6,sun=(4,6,-3)); C=Crowd(); C.ring(26,1.6,6,39,lambda x,y:abs(x)>3 or y<1.5,.8,0,3); h=HERO(hands=('open','open')); c=Cam(50)
    def u(t,k):
        C.u(t,1,.1); h.L=V((-.235,.0,1.47)); h.R=V((.235,.0,1.47)); h.eh=[V((-.9,.1,-.3)),V((.9,.1,-.3))]; h.live(t,(0,0),1-ss(t,.62,.74),brow=.9,pitch=.08*(1-ss(t,.6,.8)),k=.3,blink=False); h.face(-.5,.10+.16*(math.sin(t*16)>0)*(t<.9),.6); up(c,(.05,-1.75+.35*ei(k),1.52),(0,0,1.50),t,.004)
    return u
@shot
def s_run():
    day(half=3.6,sun=(3,6,-4)); C=Crowd(); C.ring(46,1.0,9,41,lambda x,y:abs(x)>3 or abs(x)<1.05,.85,0,2); h=HERO(hands=('open','open')); c=Cam(30)
    def u(t,k): C.u(t,1.1); y=2.8-5.2*t; h.root.location=(.10*math.sin(t*6),y,0); runlive(h,t,t*2.7,look=(0,0),brow=1); h.face(-.5,.6+.2*math.sin(t*14),.9); up(c,(-.25+.3*k,y-2.35,.85),(0,y,1.12),t,.016)
    return u
@shot
def s_lift():
    day(half=3.6,sun=(3,6,-4),y0=-3,n=6); L=Lift((0,11.5,0),shell=True,power=90); L.year(1518); C=Crowd((0,1,2,3,4,5)); C.ring(30,1.5,9,43,lambda x,y:abs(x)>3 or abs(x)<.95 or y>10,.85,0,4); h=HERO(hands=('open','open')); c=Cam(30); GL=light('AREA',(0,9.9,1.3),60,'#fff0d0',1.2,(0,3,.6))
    def u(t,k):
        C.u(t,1.1); y=mix(-.2,11.7,cl(t/2.75)**1.05); h.root.location=(.12*math.sin(t*5)*(1-k),y,0); h.root.rotation_euler=(0,0,pi); runlive(h,t,t*2.7,brow=1); L.doors(1-.62*ss(t,.75,2.85)); q=ss(t,0,2.75); up(c,V((.45*(1-q),y-2.45+.25*q,1.55-.1*q)),(0,y+2.5,1.25),t,.016,.03*math.sin(t*9))
    return u
@shot
def s_inn():
    day(half=3.2,y0=4,sun=(3,-7,-5)); L=Lift(yaw=pi,back=False,power=44); L.year(1518); h=HERO(hands=('open','open')); C=Crowd((0,1,2,5)); [C.put(i,(i-2.5)*.7,2.9+.9*(i%2),0) for i in range(6)]; c=Cam(22); t1=A('inn',71.9)
    def u(t,k):
        q=ss(t,t1-.25,t1+1.0); L.doors(.45*(1-q)); C.u(t); b=math.sin(t*9); e=ss(t,0,.5); h.root.location=(-.34,-.02+.32*(1-e),0); a=mix(.2,pi-.5,ss(t,.5,1.2)); h.root.rotation_euler=(0,0,a); h.stand(); h.L=V((-.26,-.28,.80)); h.R=V((.26,-.28,.80)); h.live(t,(0,.1),.1,lean=.16-.05*b,brow=.8,pitch=-.10,dz=.008*b,k=.5); h.face(-.2,.35+.15*b,.8); up(c,(.36-.1*k,-1.02,1.40),(.05,2,1.32),t,.005)
    return u
@shot
def s_quiet():
    sky('#140c0c',.3); L=Lift(power=44,bx=0,bz=2.2); L.doors(0); [setattr(o,'hide_render',True) for g in [d for d,q in L.D] for o in g.children]; L.year('off'); h=HERO(); c=Cam(30); t1=A('quiet',74.75)
    def u(t,k):
        b=math.sin(t*4.2); q=ss(t,t1-.1,t1+.7); h.root.location=(0,.42,0); h.stand(-.02,-.10,.02,-.10,hip=.72); h.L=V((-.25,-.12,.85)); h.R=V((.25,-.12,.85)); h.live(t,(0,-.1),.35+.65*(ss(t,.3,.6)-ss(t,1.1,1.35)),lean=-.10,pitch=-.14*(1-q),brow=.4-.3*q,dz=-.03+.008*b,k=.5,blink=False); h.face(.75*q,.16*(1-q)+.05,.8); up(c,(.10-.10*k,-1.62+.42*ss(k),1.40+.06*k),(0,.4,1.38),t,.002)
    return u
@shot
def s_music():
    sky('#140c0c',.3); L=Lift(power=44,bx=0,bz=2.2); L.doors(0); [setattr(o,'hide_render',True) for g in [d for d,q in L.D] for o in g.children]; L.year('off'); h=HERO(); c=Cam(30); t0,t1,t2=A('music',76.45),A('music',77.45),A('music',79.72)
    def u(t,k):
        f=(1-.8*(abs(t-1.02)<.05 or abs(t-1.16)<.04)) if t<t2 else .35+.12*math.sin((t-t2)*13); L.lit(f,30*ss(t,t2,t2+.1)); q=ss(t,t0,t0+.5); h.root.location=(0,.42,0); h.stand(-.02,-.10,.02,-.10,hip=.72); h.L=V((-.25,-.12,.85)); h.R=V((.25,-.12,.85)); h.live(t,(0,-.1-.8*q),.02,lean=-.10,pitch=-.05-.24*ss(t,t0+.2,t0+.9),brow=.2+.75*q,dz=-.03,k=.4,blink=t<.3); h.face(.7*(1-q)-.3*q,.05+.22*q,.75)
        q2=ss(t,t1-.35,t1+.75); P0,Q0=V((0,-1.20,1.46)),V((0,.4,1.40)); up(c,V(mix(P0,V((.0,-.50,1.42)),q2))+V((0,.12,.22))*ss(t,t1+.4,3.9),mix(Q0,V((0,.02,2.55)),q2),t,.002); c.c.lens=30+18*ss(t,t1,3.9)
    return u
@shot
def s_last():
    sky('#140606',.3); L=Lift(power=20,bx=0,bz=2.2); L.doors(0); [setattr(o,'hide_render',True) for g in [d for d,q in L.D] for o in g.children]; L.year('off'); h=HERO(red=True); c=Cam(34); R=light('AREA',(.7,-1.0,1.2),16,'#ff5a30',.4,(0,.2,.1)); K=light('AREA',(-.5,-1.2,.8),9,'#ffe0c0',.3,(0,.3,.1)); B=[.93+i*.465 for i in range(6)]
    def u(t,k):
        L.lit(.45+.2*math.sin(t*13),24); h.root.location=(0,.40,0); q=tapfoot(h,t,B); q2=tapfoot(h,t,B[3:]) if t>2.2 else 0; h.stand(-.02,-.06,.03,-.10,.0,.01+.075*q,hip=.73); h.L=V((-.25,-.12,.85)); h.R=V((.25,-.12,.85)); h.live(t,(0,.95),.0,pitch=.34,brow=1,k=.3,blink=False); h.face(-.6,.35,.8); h.legs[1][2].rotation_euler.x=-.38*q
        z=ss(t,.35,1.05); up(c,mix(V((0,-1.35,1.50)),V((.34,-.72,.30)),z),mix(V((0,.35,1.44)),V((.07,.28,.09)),z),t,.002); c.c.lens=36+8*ss(t,1.1,3.1)
    return u
