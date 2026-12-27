from props import *
SH={}
def shot(f): SH[f.__name__[2:]]=f; return f
def YOU(**k): 
    a=dict(cloth='c_you',beard='mustache',collar='#d8cfb8',seed=1); a.update(k); return Puppet(**a)
def WIFE(**k):
    a=dict(cloth='c_dress',skin='pale',hair='bun',hc='#4a2a1c',woman=True,seed=2,brow=.7,kind='dress'); a.update(k); return Puppet(**a)
def ION(**k):
    a=dict(cloth='c_ion',skin='tan',hair='bald',hc='#6a5a4c',glasses=True,seed=3,collar='#c9c2ae',nose=1.2); a.update(k); return Puppet(**a)
def HIM(**k):
    a=dict(cloth='c_him',skin='light',hair='grey',hc='tex',brow=1.25,nose=1.45,old=True,seed=4,eyeR=.041,collar='#e8e4da',headw=1.02,hands=('relax','relax'),line=.006); a.update(k); return Puppet(**a)
def MIL(**k):
    a=dict(cloth='c_mil',skin='tan',hair='slick',hc='#1a1412',hat='militia',kind='uniform',seed=5,beard=None); a.update(k); return Puppet(**a)
def SEC(**k):
    a=dict(cloth='c_sec',skin='pale',hair='short',hat='fedora',seed=6,collar='#d9d4c8'); a.update(k); return Puppet(**a)
FOLK=[dict(cloth='c_q1',hat='ushanka',skin='tan',beard='mustache'),dict(cloth='c_q2',hat='kerchief',hair='bun',woman=True,skin='pale',hc='#5a4636'),dict(cloth='c_q3',hat='beanie',skin='light',scarf='#8c6f3a'),dict(cloth='c_you',hat='cap',skin='tan',old=True,hair='bald',hc='#8f877c'),dict(cloth='c_wife',hat='beanie',hair='bun',woman=True,skin='light',scarf='#c9b48a'),dict(cloth='c_vest2',hat='cap',skin='pale',beard='mustache',hc='#6a5a48'),dict(cloth='c_sec',hat='ushanka',skin='light',scarf='#6e2f36')]
def folk(i,**k): a=dict(FOLK[i%7]); a.update(seed=20+i); a.update(k); return Puppet(**a)
class Puff:   # пар изо рта
    def __init__(s,get,per=1.9,ph=0,r=.16,d=(0,-.3,.08),a=.3):
        s.g,s.per,s.ph,s.r,s.d,s.a=get,per,ph,r,d,a; s.m=emat('#cfdcec',.8,a,tex='puff',alphatex=True).copy(); s.o=plane(1,1,(0,0,0),s.m)
    def u(s,t):
        q=((t+s.ph)%s.per)/s.per; k=cl(q/.7); p=V(s.g())+V(s.d)*eo(k); s.o.location=p; c=bpy.context.scene.camera.location; s.o.rotation_euler=(p-c).to_track_quat('Y','Z').to_euler(); z=s.r*(.25+1.1*eo(k)); s.o.scale=(z,z,z); s.m.node_tree.nodes['AL'].inputs[1].default_value=s.a*math.sin(min(1,k)*pi)**.7 if k<1 else 0
def typing(p,t,y=-.36,z=.86,sp=9,x=.0):
    for i,s in enumerate((-1,1)):
        h=max(0,math.sin(t*sp+i*pi))**2; v=V((s*.075+x+.02*math.sin(t*4.1+i*2),y,z+.02-.03*h+.012)); 
        if i==0: p.L=v
        else: p.R=v
    p.eh=[V((-.7,.35,-.5)),V((.7,.35,-.5))]
def presskeys(tw,t,sp=9,seed=0):
    for i in range(44): tw.press(i,0)
    for q in range(2):
        n=int(t*sp/pi+q*.5); r=random.Random(n*7+q+seed); h=max(0,math.sin(((t*sp/pi+q*.5)%1)*pi)); tw.press(r.randrange(11,43),h)
    n=int(t*sp/pi); h=max(0,math.sin(((t*sp/pi)%1)*pi)); tw.strike(ss(h,.35,1))
def night_int(win=0,key=1): 
    sky('#10182a',.25)
    if win is not None: light('AREA',(win,1.8,1.6),26,'#7fa2e6',1.1,(win*.5,-.6,.6))
def lampglow(loc,power,color='#ffb765'): return light('POINT',loc,power,color,.08)
# ---------------------------------------------------------------- комната
def myroom(win=1.0,wife=None,typew=True,old=False):
    room('wall_flat' if not old else 'wall_flat',4.6,4,2.65,win=win,wtex='win_night' if not old else 'win_dusk'); curtain(win-.95,1.86,1.45,.42,1.75,'#7a5a3a'); curtain(win+.95,1.86,1.45,.42,1.75,'#7a5a3a',-1); radiator((win,1.86,0))
@shot
def s_desk():
    night_int(1.15); myroom(1.15); desk((0,.15,0),1.3,.66); tw=Typewriter((0,.12,.72),pi); y=YOU(loc=(0,.82,0)); y.sit(.45); w=WIFE(loc=(-1.25,1.35,0),yaw=.35,scarf='t_knit'); w.L=V((-.1,-.3,.95)); w.R=V((.1,-.3,.95)); cyl(.045,.09,(-1.25+.1,1.35-.3,1.0),mat('#c9bfa4'))
    plane(1.5,.95,(-1.2,1.93,1.75),mat(tex='carpet',rough=1)); b,L=bulb((0,.25,2.62),power=30,cord=.55); light('AREA',(-1.8,-1.6,2),14,'#ffcf9a',1,(0,.4,1)); chair((0,1.0,0)); c=Cam(30)
    def u(t,k):
        b.rotation_euler=(.05*math.sin(t*2.2),.04*math.cos(t*1.8),0); typing(y,t,-.55,.88,3); y.live(t,(0,-.75),.25,pitch=.18); w.live(t,(.4,0),.3); q=glide(k); c.look((.55-.35*q,-2.75+.55*q,1.45-.05*q),(.0,.5,1.1),-.02)
    return u
@shot
def s_hero():
    sky('#1a1410',.3); desk((0,0,.0),2.4,1.6,.72); tw=Typewriter((0,0,.72)); box((4,.1,3),(0,1.5,1.4),mat(tex='wall_flat',rough=1),0,uv=.5); light('AREA',(-.8,-.5,1.7),9,'#ffc98a',.35,(0,0,.8)); light('AREA',(.9,.5,1.3),7,'#6f93e0',.4,(0,0,.8)); [sph(.05,(x,1.2,z),emat('#ffb35a',9)) for x,z in((-.5,1.25),(.55,1.42),(.1,1.6))]
    sheet('gazeta',.3,.4,(-.38,-.12,.7225),(0,0,.4)); m=cyl(.04,.085,(.33,-.1,.765),mat('#d8d0bc',rough=.3)); ink(m,.003); c=Cam(50,2.2)
    def u(t,k): q=glide(k); presskeys(tw,t,0); c.look((-.36+.5*q,-.66+.08*q,1.14-.04*q),(0,.0,.80),-.03+.05*q,focus=.74); tw.press(24,ss(t,.75,.85)*(1-ss(t,.95,1.05)))
    return u
@shot
def s_milit():
    sky('#0c1220',.3); room('plaster_g',4,4,2.8,win=None); m=MIL(loc=(0,0,0),hands=('fist','fist')); box((.9,.03,.24),(0,1.92,2.12),mat(tex='s_mil',rough=.6),0,fit=True); IK(box((1.6,.5,.06),(0,-.42,.98),mat(tex='wood_dark',rough=.4),.01)); sheet('proba',.22,.31,(.18,-.42,1.012),(0,0,.2)); light('SPOT',(-.7,-1.1,2.5),75,'#ffd8a0',.1,(0,0,1.4),50); light('AREA',(1.3,.6,2),18,'#5f86dd',.5,(0,0,1.5)); c=Cam(48)
    def u(t,k): a=ss(t,.35,.8); m.L=V((-.25,-.36,1.03)); m.R=V((.25,-.36,1.03)); m.live(t,(.9-1*a,-.2+.2*a),.38,yaw=.75*(1-a),anger=.7,k=.6); m.face(smile=-.7); q=glide(k); c.look((.12-.14*q,-1.75+.42*q,1.42+.03*q),(0,0,1.44),.03-.04*q)
    return u
def cityscape(e=1.4):
    r=random.Random(4)
    for i in range(-3,4):
        for j in range(5):
            if i==0: continue
            w=r.choice([12,14]); block(r.choice(['fac_a','fac_b','fac_c']),w,20+r.randint(-3,6),9,(i*15+(2 if i<0 else -2),j*17,0),r.choice([0,0,pi/2]) if abs(i)>1 else pi/2*(1 if i>0 else -1),e)
    snowfloor(120,130,.2,(0,30,0),40)
@shot
def s_city():
    sky_grad('#6b7284','#3a4358',.75,0,.35); cityscape(3); light('SUN',(0,0,9),1.0,'#a9b8d8',.4,(3,6,0)); [pole((s*3.6,y,0),1,6,0 if s<0 else pi,420) for y in(2,16,30) for s in(-1,1)]; car((-1.6,10,.02),pi,'#5a2a26',0); car((1.9,20,.02),0,'#33424a',0); c=Cam(30)
    def u(t,k): q=glide(k); c.look((-1.2+1.0*q,-13+3.4*q,9.5-1.8*q),(0,16,7.5),-.02)
    return u
@shot
def s_calend():
    night_int(None); room('wall_flat',3,3,2.7,win=1.12); g=empty((-.12,1.46,1.5)); s=sheet('calendar',.42,.56,(0,0,0),(pi/2,0,0),g,.012); sph(.008,(0,-.01,.295),METAL()); 
    light('AREA',(-.7,.2,2.1),7,'#ffc27a',.3,(-.1,1.5,1.5)); light('AREA',(1.3,.9,1.8),7,'#86a8ff',.5,(-.1,1.5,1.4)); c=Cam(50,3)
    def u(t,k): q=glide(k); g.rotation_euler=(.03+.03*math.sin(t*2),0,.02*math.sin(t*1.4)); c.look((-.42+.28*q,-.10+.26*q,1.52),(-.12,1.5,1.5),.05-.06*q,focus=1.45)
    return u
@shot
def s_thermo():
    night_int(None); sky('#1b2a48',.5); plane(3,3,(0,.9,1),emat('#fff',.9,tex='win_night')); g=empty((0,0,1)); IK(box((.15,.03,.56),(0,0,0),mat(tex='wood_desk',rough=.5,scale=(.3,1)),.012,parent=g,fit=True)); IK(box((.098,.006,.46),(0,-.018,.02),mat('#e8e0ca',rough=.5),.006,parent=g),.002); blk=mat('#1a1614')
    for i in range(23): z=-.17+i*.018; box((.022 if i%5 else .036,.002,.0024),(-.03,-.0225,z),blk,0,parent=g); box((.022 if i%5 else .036,.002,.0024),(.03,-.0225,z),blk,0,parent=g)
    red=mat('#c5161c',rough=.25,emit=.35,ecol='#c5161c'); sph(.02,(0,-.026,-.205),red,g); col=cyl(.0052,1,(0,-.026,0),red,g,seg=12); ink(tube([(0,-.026,-.2),(0,-.026,.24)],.0095,mat('#cfe0ee',rough=.05,alpha=.22,spec=.9),g),.002)
    fr=mat('#dfe9f5',rough=.9); r=random.Random(1); [sph(r.uniform(.006,.02),(r.uniform(-.08,.08),-.012,.285+r.uniform(-.012,.012)),fr,g,(1.4,.8,.7),8) for _ in range(26)]
    light('AREA',(-.5,-.6,1.5),5,'#cfe0ff',.3,(0,0,1)); light('AREA',(.7,-.3,.8),4,'#ffb870',.3,(0,0,1)); c=Cam(60,2.4)
    def u(t,k): h=mix(.33,.135,ss(t,.1,1.0))+.004*math.sin(t*9); col.scale=(1,1,h); col.location.z=-.2+h/2; q=glide(k); c.look((.16-.2*q,-.92+.16*q,1.02-.04*q),(0,0,1.0),.09-.1*q,focus=.85)
    return u
@shot
def s_bed():
    night_int(None); sky('#1a2438',.3); floor(5,5,mat(tex='parquet',rough=.5),uv=.55); bed((0,0,0)); a=YOU(hat='ushanka',loc=(-.31,-.98,.62)); b=WIFE(cloth='c_wife',kind='coat',hat='kerchief',scarf='t_knit',loc=(.31,-.98,.62))
    for p in(a,b): p.root.rotation_euler=(-pi/2,0,0)
    IK(box((.6,.36,.12),(-.32,.66,.55),mat('#cfc6b2',rough=1),.05)); IK(box((.6,.36,.12),(.32,.66,.55),mat('#cfc6b2',rough=1),.05)); bl=blanket(1.62,1.35,(0,-.42,.73),'carpet',(0,0,0),.02,2,lambda x,y:.10*(math.exp(-((x+.31)/.2)**2)+math.exp(-((x-.31)/.2)**2))-.35*max(0,abs(x)-.66)/.15)
    a.L=V((-.18,-.27,1.02)); a.R=V((.12,-.27,.98)); b.L=V((-.1,-.27,1.0)); b.R=V((.16,-.27,.96)); light('AREA',(1.9,1.2,2.6),40,'#86a6f0',.8,(0,.2,.6)); light('AREA',(-1.7,-.6,2.2),14,'#ffb56a',.4,(0,.3,.6)); c=Cam(38); pf=[Puff(lambda:(-.31,.66,.86),1.5,.2,.3,(.0,.02,.35)),Puff(lambda:(.31,.63,.84),1.5,.9,.28,(0,.02,.35))]
    def u(t,k): q=glide(k); c.look((.0,-.45+.12*q,3.1-.35*q),(0,.12+.05*q,.6),.10-.12*q); a.live(t,(.55 if t>.7 else 0,0),.35,yaw=.25*ss(t,.6,1.0),k=.5); b.live(t,(0,0),.95 if t<.9 else .5,k=.5); a.face(smile=-.5); bl.location.z=.73+.006*math.sin(t*2.6); [p.u(t) for p in pf]
    return u
@shot
def s_bulb():
    sky('#0d0a08',.3); box((4,.1,4),(0,1.6,1.4),mat(tex='wall_flat',rough=1),0,uv=.5); p=empty((0,0,2.2)); tube([(0,0,0),(0,0,-.7)],.008,mat('#1b1512'),p); M=METAL('#b9a06a',.35); IK(cyl(.034,.06,(0,0,-.72),mat('#1d1816',rough=.35),p,bev=.008),.003)
    for i in range(4): IK(cyl(.0275,.011,(0,0,-.757-.0115*i),M,p,bev=.005),.002)
    IK(loft(srings([(-.965,.012,.012),(-.955,.034,.034),(-.925,.058,.058),(-.89,.064,.064),(-.86,.058,.058),(-.825,.036,.036),(-.80,.027,.027)]),mat('#ffe2b0',rough=.05,alpha=.045,spec=1,emit=.05,ecol='#ff8a2c'),p,seg=32),.003); f=emat('#ffcf85',40); fil=tube([(-.02,0,-.87),(-.014,0,-.885),(-.007,0,-.868),(0,0,-.885),(.007,0,-.868),(.014,0,-.885),(.02,0,-.87)],.0016,f,p); [tube([(s*.006,0,-.81),(s*.02,0,-.87)],.0012,METAL(),p) for s in(-1,1)]
    plane(.055,.03,(0,-.0615,-.905),mat(tex='w40',alphatex=True,rough=.6),(-.12,0,0),p); L=light('POINT',(0,-.0,-.88),5,'#ffb055',.02,parent=p); L2=light('AREA',(-.5,-.7,1.6),1.2,'#ffcf9a',.3,(0,0,1.33)); glow=plane(.5,.5,(0,.08,-.885),emat('#ffb055',.8,.35,tex='glow',alphatex=True),parent=p); moth=empty(); mm=mat('#8a7455',rough=1); mm2=mat('#5a4630',rough=1); wg=[]; WS=[(0,.006),(.010,.013),(.024,.017),(.027,.012),(.022,.003),(.018,-.002),(.019,-.010),(.013,-.017),(.005,-.013),(0,-.004)]
    for s in(-1,1): w=empty((0,0,0),moth); obj('w',mesh([(s*x,0,z) for x,z in WS],[tuple(range(len(WS)))]),mm,w); obj('w2',mesh([(s*(.012+.55*(x-.012)),-.0006,.002+.5*z) for x,z in WS],[tuple(range(len(WS)))]),mm2,w); wg.append(w)
    sph(.0032,(0,-.001,0),mm2,moth,scale=(1,1,3.6)); [tube([(0,-.001,.010),(s*.004,-.002,.018)],.0004,mm2,moth) for s in(-1,1)]; moth.scale=(.62,)*3; c=Cam(55,2.0)
    def u(t,k):
        fl=1 if not(1.02<t<1.10 or 1.16<t<1.20) else .12; f.node_tree.nodes['EM'].inputs[1].default_value=40*fl; L.data.energy=5*fl*(1+.05*nz(t*9)); glow.scale=(fl,)*3; p.rotation_euler=(.03*math.sin(t*2.0+.6),.075*math.sin(t*2.3),0); a=t*7; moth.location=(.13*math.cos(a),.09*math.sin(a),1.32+.05*math.sin(a*1.7)); F=.15+1.0*(.5+.5*math.sin(t*44)); wg[0].rotation_euler=(0,0,F); wg[1].rotation_euler=(0,0,-F); moth.rotation_euler=(.2,.9*math.sin(a*1.3),0); q=glide(k); c.look((.1-.16*q,-.62+.13*q,1.30+.02*q),(.88*.75*math.sin(-p.rotation_euler.y),0,1.335),-.05+.07*q,focus=.56)
    return u
@shot
def s_queue():
    sky('#141c30',.6); snowfloor(16,14,.03); W=mat(tex='concrete',rough=1,bump=.1); box((14,.3,3.4),(0,1.5,1.7),W,0,uv=.4); box((2.3,.1,.52),(-1.0,1.3,2.62),mat(tex='s_paine',rough=.6,emit=.25,ecol='#000',etex='s_paine'),.02,fit=True); plane(2.4,1.25,(-1.4,1.33,1.5),emat('#ffca80',2.2,tex='shopw')); light('AREA',(-1.4,1.1,1.6),45,'#ffc070',1.4,(-1.2,-1,.8)); pole((3.0,-1.6,0),1,4.4,pi*.75,220); P=[]
    for i in range(7): p=folk(i,loc=(-2.0+i*.74,.42+.06*(i%2),0),yaw=-1.0+.25*(i%3)); P.append(p)
    light('AREA',(0,-3.5,2.6),60,'#8fa8e6',2,(0,.5,1)); c=Cam(36); pf=[Puff(lambda i=i:(-2.0+i*.74-.16,.2,1.36),1.8,i*.43,.3,(-.25,-.15,.16)) for i in range(0,7)]
    def u(t,k):
        q=glide(k); c.look((-1.5+1.3*q,-4.3+.3*q,1.5),(-1.25+1.1*q,.6,1.55),-.02)
        for i,p in enumerate(P): p.stand(rz=.02*max(0,math.sin(t*5+i))); p.live(t+i*.37,(-.4,-.1),.4,yaw=.2*nz(i*3.3),pitch=.08); p.face(smile=-.7); p.L=V((-.13,-.2,.88)); p.R=V((.13,-.2,.9))
        [p.u(t) for p in pf]
    return u
@shot
def s_clock():
    sky('#141d33',.7); block('fac_b',14,20,6,(-4,14,-6),.2,3); block('fac_a',14,24,6,(9,20,-6),-.2,3); g=empty((0,0,3)); IK(cyl(.44,.16,(0,0,0),mat('#23262b',rough=.4),g,(pi/2,0,0),bev=.03,seg=40),.012); disc(.41,(0,-.083,0),mat(tex='clock',rough=.5,emit=.35,ecol='#000',etex='clock'),g); cyl(.05,4,(0,0,-2.4),mat('#23262b'),g); b=mat('#120f0f'); hh=empty((0,-.095,0),g,(0,2*pi/12*4-.02,0)); IK(box((.032,.01,.2),(0,0,.085),b,.006,parent=hh),.003); mh=empty((0,-.105,0),g); IK(box((.022,.01,.31),(0,0,.135),b,.006,parent=mh),.003); cyl(.02,.03,(0,-.1,0),mat('#8a1a1e'),g,(pi/2,0,0)); r=random.Random(2); [sph(.1+.04*r.random(),(-.32+i*.08,0,.41-.5*(i*.08-.32)**2),mat('#e2e9f2',rough=1),g,(1,1.1,.55),12) for i in range(9)]
    light('AREA',(-1.4,-1.6,3.9),55,'#ffc27a',.6,(0,0,3)); light('AREA',(1.6,-.6,3.3),26,'#7fa0ee',.8,(0,0,3)); c=Cam(50,2.8)
    def u(t,k): mh.rotation_euler=(0,-.105*(1-back(t,.42,.6,3)),0); hh.rotation_euler=(0,2*pi/3,0); q=glide(k); c.look((-.35+.4*q,-2.5+.45*q,2.85+.1*q),(0,0,3.02),-.07+.08*q,focus=2.2)
    return u
@shot
def s_tvroom():
    sky('#0a1020',.25); room('wall_flat',4.6,4,2.65,win=None); plane(1.9,1.15,(0,1.92,1.62),mat(tex='carpet',rough=1),(0,pi/2*0,0)); S=mat('#5c4a34',tex='t_scarf',rough=1); IK(box((1.9,.75,.42),(0,.95,.24),S,.08)); IK(box((1.9,.22,.95),(0,1.32,.5),S,.08)); [IK(box((.2,.8,.62),(s*1.0,.95,.31),S,.07)) for s in(-1,1)]
    a=YOU(loc=(-.36,1.0,0),scarf='#8c6f3a'); b=WIFE(cloth='c_wife',kind='dress',loc=(.36,1.0,0),scarf='t_knit'); [p.sit(.46) for p in(a,b)]; g,s=tv((.72,-.95,.55),pi+.28,k=0.6); IK(box((.9,.55,.55),(.72,-.95,.275),mat(tex='wood_dark',rough=.5),.01)); L=light('AREA',(.55,-.72,1.0),40,'#86b0ff',.42,(0,1.1,1.05)); light('AREA',(-1.9,.2,2.3),6,'#ffb060',.3,(-.3,1,1)); c=Cam(32,4)
    def u(t,k):
        L.data.energy=36*(1+.35*nz(t*7)+.2*math.sin(t*23)); 
        for p,s,pi_ in((a,-1,.0),(b,1,.5)): p.L=V((-.12,-.33,.74)); p.R=V((.12,-.33,.74)); p.live(t+pi_,(.45*(1 if s<0 else .3),-.05),.12,yaw=.18 if s<0 else .05); p.face(smile=-.4)
        q=glide(k); c.look((-.75+.3*q,-1.9+.25*q,1.22),(.05,.8,.98),.02-.03*q,focus=2.8)
    return u
def himset(back='#7a1218'):
    sky('#140a0a',.3); n=60; vs=[];fs=[]
    for i in range(n+1): x=-2.4+4.8*i/n; y=1.1+.07*math.sin(x*22)+.03*math.sin(x*51); vs+=[(x,y,-.2),(x,y,3.6)]
    for i in range(n): fs.append((2*i,2*i+2,2*i+3,2*i+1))
    obj('drape',mesh(vs,fs),mat(back,rough=.75,sheen=.4))
@shot
def s_tvsrc():
    himset('#5a5a5a'); h=HIM(sash=False); light('AREA',(-1,-1.6,2.3),45,'#ffffff',.5,(0,0,1.4)); light('AREA',(1.4,.4,2),22,'#ffffff',.5,(0,0,1.5)); mic((.12,-.42,.84),.32); mic((-.1,-.42,.84),.3,yaw=.4); IK(box((1.1,.3,.9),(0,-.46,.42),mat(tex='wood_dark',rough=.4),.02)); c=Cam(50)
    def u(t,k): h.L=V((-.27,-.4,.93)); h.R=V((.27+.05*math.sin(t*5),-.42,1.05+.18*max(0,math.sin(t*4.4)))); o=.5+.5*math.sin(t*13); h.live(t,(0,-.05),.45,yaw=.18*math.sin(t*1.9),pitch=.03*math.sin(t*6),anger=.4); h.face(open=o*.7,w=.8); q=glide(k); c.look((0,-1.85+.35*q,1.38),(0,0,1.36))
    return u
@shot
def s_portrait():
    sky('#3a4458',.6); plane(4,4,(0,1.2,1.4),emat('#5f7796',.55)); h=HIM(sash=True); light('AREA',(-1,-1.6,2.3),40,'#fff0d8',.6,(0,0,1.4)); light('AREA',(1.4,.2,2),16,'#ffe0b0',.6,(0,0,1.5)); c=Cam(62)
    def u(t,k): h.live(.6,(0,.05),.35,pitch=-.03,k=.2,blink=False); h.face(smile=.6); c.look((.0,-2.0,1.42),(0,0,1.37))
    return u
@shot
def s_wedding():
    sky('#6a6258',.7); plane(4,4,(0,1.0,1.4),mat('#8a7f6e',tex='plaster',rough=1)); a=YOU(cloth='c_suit',loc=(-.24,0,0)); b=WIFE(cloth='c_vest2',loc=(.24,-.02,0)); light('AREA',(-1,-1.6,2.3),45,'#ffffff',.6,(0,0,1.4)); light('AREA',(1.4,-.4,2),22,'#ffffff',.6,(0,0,1.5)); IK(loft([(-.05,.17,.15,2.3,0,.06),(.10,.175,.16,2.3,0,.05),(.30,.17,.165,2.3,0,.02),(.42,.13,.13,2.2,0,.01),(.455,.03,.03)],mat('#f2efe8',rough=1),b.head)).scale=(1.02,.96,1); [IK(sph(.02,(.24-.10+i*.04,-.165,1.665),mat('#ffffff'),None,seg=10),.002) for i in range(6)]; c=Cam(58)
    def u(t,k): a.live(.6,(.1,0),.1,k=.2,blink=False,yaw=.06); b.live(.6,(-.1,0),.12,k=.2,blink=False,yaw=-.06); a.face(smile=.8); b.face(smile=1.0); c.look((0,-2.0,1.40),(0,0,1.33))
    return u
@shot
def s_tvhim():
    sky('#0a1020',.25); room('wall_flat',4,3.4,2.65,win=None); IK(box((1.0,.55,.62),(0,.55,.31),mat(tex='wood_dark',rough=.5),.01)); g,s=tv((0,.55,.62),0,tex='tv/000',k=1.5); g.scale=(1.35,)*3; pl=cyl(.05,.12,(-.40,.5,1.33),mat('#a3322c',rough=.4)); L=light('AREA',(-.09,.0,.95),9,'#9dbdff',.4,(0,-1.5,.7)); light('AREA',(-1.2,-.4,1.9),16,'#ffb870',.4,(0,.5,.9)); light('AREA',(1.2,-.6,1.5),7,'#6f93e0',.5,(0,.5,.9)); m=s.data.materials[0]; frame('portrait',.42,.56,(.0,1.67,1.95)); c=Cam(44)
    def u(t,k): swap(m,'tv/%03d'%min(40,int(t*30))); q=glide(k); c.look((.42-.42*q,-1.35+.62*q,1.12-.06*q),(-.06*q,.4,.98-.02*q),-.04+.05*q)
    return u
@shot
def s_him():
    himset(); h=HIM(sash=True,hands=('hold','fist')); s=sceptre(); light('SPOT',(-1.0,-2,2.9),170,'#ffd9a0',.15,(0,0,1.3),46); light('AREA',(1.5,-.2,2.2),26,'#ff7a4a',.5,(0,0,1.4)); light('AREA',(0,.8,2.6),20,'#ffe0b0',.4,(0,0,1.5)); box((3,2.4,.3),(0,0,-.15),mat(tex='wood_dark',rough=.3),.02); IK(box((.07,.07,2.6),(-1.0,.8,1.3),METAL('#d9a92c',.3),.01)); IK(box((.07,.07,2.6),(1.0,.8,1.3),METAL('#d9a92c',.3),.01)); c=Cam(38)
    def u(t,k): a=back(t,.05,.5,1.2); h.R=V((.38,-.30,.75+.33*a)); h.L=V((-.24,-.16,.78)); h.eh=[V((-.8,.5,-.2)),V((.8,.3,-.5))]; h.live(t,(0,.1),.5,pitch=-.10,anger=.35,k=.6); h.face(smile=.5); s.location=(.38,-.335,.72+.33*a+.12); s.rotation_euler=(.05,.10+.05*math.sin(t*3),0); q=glide(k); c.look((-.35+.3*q,-2.35+.4*q,.95+.05*q),(.10,0,1.28),-.05+.05*q)
    return u
@shot
def s_scept():
    sky('#160808',.3); blanket(2.2,1.6,(0,.1,0),'velvet',(0,0,0),.05,3); g=sceptre(None,(0,0,.1),(0,pi/2-.08,.5)); light('AREA',(.2,-.9,1.1),34,'#ffd9a0',.25,(.4,.2,.1)); L=light('AREA',(.8,.4,.7),7,'#ffb060',.1,(.2,0,.1)); light('AREA',(0,.9,.5),5,'#ff5a3a',.4,(0,0,.1)); c=Cam(62,2.2)
    def u(t,k): q=glide(k); L.location.x=.9-1.6*q; g.rotation_euler=(.6*q,pi/2-.08,.5); bpy.context.view_layer.update(); a_=g.matrix_world@V((0,0,.18+.42*q)); c.look((a_.x+.22-.20*q,a_.y-.95,1.02-.1*q),tuple(a_),.35-.25*q,focus=1.25)
    return u
@shot
def s_dog():
    sky('#0d1424',.5); snowfloor(16,16,.03,(0,3,0)); block('fac_c',18,18,5,(0,11,0),0,3); P=mat('#0c0c10',rough=.18,spec=.8); G=empty(); IN=mat('#3a1a1a',rough=.8)
    IK(box((3.4,.12,.62),(0,0,.56),P,.04,parent=G),.009); IK(box((3.4,.14,.09),(0,0,1.62),P,.03,parent=G),.009); [IK(box((.09,.13,.80),(x,0,1.24),P,.02,(0,r,0),G),.008) for x,r in((-1.15,.32),(-.12,0),(1.12,-.28))]; box((3.2,.08,.05),(0,-.05,.80),METAL('#c9ccd0',.2),.01,parent=G); box((.16,.05,.03),(.25,-.08,.72),METAL('#c9ccd0',.2),.01,parent=G); box((3.4,.05,1.5),(0,1.25,1.0),mat('#0a0d14'),0,parent=G); box((3.4,1.3,.05),(0,.6,1.68),IN,0,parent=G); IK(box((.9,.3,.9),(.75,.85,.8),IN,.08,parent=G)); IK(box((.7,.3,.9),(-.62,.7,.8),IN,.08,parent=G))
    d,h,tg=dog((.42,.42,.58),.12,G,1.12); m=SEC(loc=(-.62,.62,-.28),yaw=.5,line=.005); m.root.parent=G; m.sit(.55); light('AREA',(.4,-1.5,2.1),80,'#ffc98a',.5,(.3,.3,1.2)); L=light('AREA',(-2,-1.2,1.7),60,'#7fa0ee',.7,(0,.3,1.2)); light('POINT',(.05,.25,1.55),9,'#ffcf9a',.05); ps=[pole((x,4.5,0),1,4.4,-pi/2,150) for x in(-6,0,6,12)]; c=Cam(40)
    def u(t,k): 
        for i,p in enumerate(ps): p.location.x=-7+((i*6-t*7)%24)
        G.location.z=.012*math.sin(t*17)+.008*math.sin(t*29); h.rotation_euler=(.04*math.sin(t*9)-.05,.10*math.sin(t*2.1),.30*math.sin(t*1.5)-.05); tg.rotation_euler=(.35+.14*math.sin(t*15),0,0); m.live(t,(.6,0),.5,yaw=.2,k=.5); q=glide(k); c.look((.45-.4*q,-2.9+.35*q,1.38),(-.08+.05*q,.3,1.22),.03-.05*q)
    return u
@shot
def s_phone():
    sky('#0c1018',.3); desk((0,0,0),1.6,.9,.72); box((4,.1,3),(0,.8,1.4),mat(tex='wall_flat',rough=1),0,uv=.5); g,h=phone((0,.06,.72),.35,s=1.25); h.parent=None; h.location=(0,0,0); h.scale=(1.35,)*3; led=emat('#ff1a12',1).copy(); y=empty((-.05,-.16,.80)); h.parent=y; 
    for s in(-1,1):
        cp=empty((s*.10,0,-.0245),h); 
        for i in range(7): a=i*pi/3; rr=0 if i==6 else .013; cyl(.0032,.002,(rr*math.cos(a),rr*math.sin(a),0),led if s>0 else mat('#000'),cp,seg=10)
    LL=light('POINT',(.09,-.18,.80),.6,'#ff2a18',.02); w=coil((-.18,-.12,.74),(-.05,.08,.735),12,.011); light('AREA',(-.8,-.5,1.7),9,'#ffc98a',.25,(0,0,.75)); light('AREA',(.8,.2,1.4),7,'#6f93e0',.4,(0,0,.75)); c=Cam(58,2.0)
    def u(t,k): on=1 if t>.12 and math.sin(t*17)>-.35 else 0; led.node_tree.nodes['EM'].inputs[1].default_value=1+26*on; LL.data.energy=1.1*on; y.rotation_euler=(-2.25,.02*math.sin(t*2),.30); q=glide(k); c.look((.28-.2*q,-1.05+.14*q,1.28-.06*q),(-.03,-.08,.80),-.10+.1*q,focus=.95)
    return u
@shot
def s_listen():
    sky('#0a0c12',.25); room('plaster_g',4,3.4,2.7,win=None); m=SEC(hat=None,loc=(0,.55,0),hair='slick',hands=('relax','relax')); m.sit(.46); D=desk((0,-.05,0),1.5,.62,.74); H=m.head; M=mat('#141316',rough=.35)
    ink(tube([(-.175,.0,.2),(-.17,0,.34),(-.09,0,.455),(0,0,.475),(.09,0,.455),(.17,0,.34),(.175,0,.2)],.012,M,H,smooth=True),.004); [ink(cyl(.06,.05,(s*.175,0,.2),M,H,(0,pi/2,0),bev=.014),.004) for s in(-1,1)]
    IK(box((.62,.36,.13),(0,-.12,.805),mat('#6f7468',tex='paint_tw',tint='#7d8274',rough=.4),.02)); r=[spool((s*.155,-.14,.885),.115) for s in(-1,1)]; [IK(cyl(.014,.02,(x,-.30,.82),METAL(),None,(pi/2,0,0)),.002) for x in(-.2,-.12,-.04,.04)]; vu=box((.1,.006,.05),(.2,-.302,.82),emat('#ffcf70',5),.002); tube([(-.175,.55,1.45),(-.3,.3,1.0),(-.2,.05,.8)],.006,M,smooth=True); light('SPOT',(-.55,-.35,1.9),38,'#ffcf8a',.05,(0,.1,.85),60); light('POINT',(0,-.02,1.05),2.4,'#ffb765',.1); light('AREA',(1.4,.9,2),12,'#4f7ae0',.4,(0,.5,1.3)); c=Cam(42)
    def u(t,k): r[0].rotation_euler=(0,0,-t*3.2); r[1].rotation_euler=(0,0,-t*3.2); m.L=V((-.24,-.5,.86)); m.R=V((.17,-.12+.02*math.sin(t*2),1.42)); m.eh=[V((-.8,.3,-.3)),V((.9,.1,-.4))]; a=ss(t,.55,.85); m.live(t,(0,-.8+.85*a),.45-.2*a,pitch=.2-.2*a,k=.5,anger=.5); m.face(smile=.35*a-.3); q=glide(k); c.look((.4-.3*q,-1.85+.35*q,1.52-.06*q),(0,.35,1.13),.04-.05*q)
    return u
@shot
def s_rule():
    sky('#000000',0); desk((0,0,0),3,2,.72,'wood_dark'); tw=Typewriter((0,0,.72)); light('SPOT',(0,-.1,2.6),60,'#ffe0b8',.05,(0,0,.75),26,.5); light('AREA',(0,1.2,1.0),14,'#ff1f14',.7,(0,0,.8)); light('AREA',(-1,-.7,.9),2.5,'#ff3a24',.4,(0,0,.8)); c=Cam(46)
    def u(t,k): q=glide(k); c.look((0,-1.45+.35*q,1.42-.1*q),(0,.02,.80)); tw.car.location.x=.0
    return u
@shot
def s_finger():
    sky('#0a0202',.2); desk((0,0,0),3,2,.72,'wood_dark'); tw=Typewriter((0,0,.72)); S=mat('#c99a78',tex='skin_a',rough=.62,bump=.1); h=empty(); hd=hand(S,1,'point',lambda o,k=1:ink(o,.0032*k)); hd.parent=h; hd.scale=(.72,)*3; hd.rotation_euler=(0,0,0); sl=IK(cyl(.036,.4,(0,0,.21),mat(tex='c_you',rough=.95),h,r2=.05),.004); cyl(.024,.05,(0,0,.01),S,h)
    light('AREA',(-.45,-.6,1.5),5,'#ffb87a',.15,(0,0,.8)); light('AREA',(.7,.3,1.1),7,'#ff2216',.35,(0,0,.8)); c=Cam(62,2.4); kx=(1+0-5)*.0285  # клавиша E: ряд 1, колонка 2
    kp=V(((2-5)*.0285-.5*.007,-.147+2*.0295,.72+.062+2*.0135+.012))
    def u(t,k): z=mix(.13,.012,eo(t,0,.55))+.0035*nz(t*14)+.002*math.sin(t*38); tip=kp+V((0,0,z)); ax=Euler((.30,.62,0)).to_matrix(); h.rotation_euler=(.30,.62,0); h.location=tip+ax@V((0,.022,.112)); q=glide(k); c.look((.17-.13*q,-.55+.07*q,1.05-.045*q),(-.075,-.075,.825),.12-.14*q,focus=.50)
    return u
@shot
def s_store():
    sky('#0c1016',.3); floor(5,30,mat(tex='tiles_w',rough=.35,tint='#8a958f'),(0,11,0),.35); box((5,30,.1),(0,11,3.1),mat(tex='plaster_g'),0,uv=.3); [box((.1,30,3.1),(s*2.0,11,1.5),mat(tex='plaster_g',rough=1),0,uv=.3) for s in(-1,1)]; box((5,.1,3.1),(0,17.5,1.5),mat(tex='plaster_g'),0,uv=.3)
    cs=[]; 
    for col in('#4d6f5e','#6d3b34','#55606e'): t_=Typewriter((0,0,0),0,col,paper=None,lite=True); 
    # три цвета — отдельные коллекции
    roots=[o for o in bpy.context.scene.objects if o.type=='EMPTY' and o.parent is None]; cs=[group(o) for o in roots]; MM=METAL('#565a5e',.5); r=random.Random(3); tg=mat('#e2d7b8',rough=.9)
    for s in(-1,1):
        for lv in range(5):
            z=.28+lv*.52; box((.5,17.5,.03),(s*1.6,8.5,z),MM,.004)
            for j in range(26 if lv<5 else 0): ginst(cs[r.randrange(3)],(s*1.55,.2+j*.62,z+.015),(-s*pi/2)*-1+pi*0+r.gauss(0,.05)*0 if 0 else (0,0,s*pi/2),1.15); box((.004,.07,.1),(s*1.335,.1+j*.62,z-.03),tg,0,(0,s*.12,0))
        for j in range(12): box((.04,.04,2.8),(s*1.36,j*1.5,1.4),MM,.004)
    for j in range(5): box((.18,1.1,.05),(0,1+j*3.4,3.0),emat('#dfe8d8',9),.01); light('AREA',(0,1+j*3.4,2.9),46,'#e2ecd2',.8,(0,1+j*3.4,0))
    m=MIL(loc=(0,8.2,0),h=1.05); c=Cam(28)
    def u(t,k): q=glide(k); m.walk(t*1.5,.17); m.root.location=(0,8.2-1.1*t,0); m.live(t,(0,0),.4,k=.5,dz=m.body.location.z); c.look((-.12+.2*q,-1.6+2.3*q,1.42),(0,7,1.25),.0+.02*math.sin(t*1.7))
    return u
@shot
def s_carry():
    sky_grad('#8d95a6','#5a6478',.8,0,.5); snowfloor(26,60,.05,(0,16,0),70,[(0,.7,.05)]); [block(a,16,22,8,(s*11,8+i*18,0),-s*pi/2,2.4) for i in range(3) for s,a in((-1,'fac_a'),(1,'fac_c'))]; block('fac_b',22,24,8,(0,52,0),0,2.4); y=YOU(hat='ushanka',scarf='#8c6f3a',hands=('hold','hold')); tw=Typewriter((0,-.34,.93),0,parent=y.body,paper=None,lite=True); light('SUN',(0,0,9),1.6,'#c9d6ee',.6,(2,5,0)); light('AREA',(-2,-3,3),50,'#ffcf9a',1.2,(0,0,1.2)); [pole((s*3.4,y0,0),1,5,0 if s<0 else pi,120) for s in(-1,1) for y0 in(6,16)]; car((-3.6,9,0),0,'#5a2a26',0); f=[folk(1,loc=(1.7,7,0),yaw=pi),folk(3,loc=(-1.6,11,0),yaw=0)]; c=Cam(36); L=light('AREA',(-1.2,-2.5,2.2),18,'#ffd9b0',.6,(0,0,1.3)); pf=Puff(lambda:(y.root.location.x+.0,y.root.location.y-.25,1.34),1.0,.1,.3,(.12,.1,.16))
    def u(t,k): yy=-t*1.15; y.root.location=(0,yy,-.03); y.L=V((-.2,-.36,.96)); y.R=V((.2,-.36,.96)); y.walk(t*1.7,.19,False); y.eh=[V((-.9,.3,-.4)),V((.9,.3,-.4))]; a=math.sin(t*2.3); y.live(t,(.7*a,0),.15,yaw=.25*a,lean=.06,dz=y.body.location.z,k=.6,side=.03*math.sin(t*1.7*2*pi)); y.face(smile=-.6); q=glide(k); L.location.y=yy-2.5; c.look((.55-.75*q,yy-2.15-.1*q,1.15+.15*q),(0,yy,1.12),-.02+.03*math.sin(t*1.7*2*pi)*.25); [p.live(t) for p in f]; pf.u(t)
    return u
@shot
def s_abc():
    sky('#1a1410',.3); desk((0,0,0),2.4,1.6,.72); box((4,.1,3),(0,1.5,1.4),mat(tex='plaster_g',rough=1),0,uv=.5); tw=Typewriter((0,0,.72),paper='abc00',ph=.17,pw=.21); light('AREA',(-.6,-.5,1.6),7,'#ffd29a',.2,(0,0,.9)); light('AREA',(.8,.3,1.3),6,'#6f93e0',.4,(0,0,.85)); sph(.06,(.4,1.2,1.3),emat('#ffb35a',9)); c=Cam(58,3)
    def u(t,k): l,p=divmod(t*2,1); m=min(1,p/.70); on=l<3 and p<.70; n=min(27,int(l)*9+min(9,int(m*9)+0)) if l<3 else 27; swap(tw.pm,'abc%02d'%n); f=(m*9)%1 if on else 1; tw.car.location.x=.05-.1*(m*(1-ss(p,.70,1)) if l<3 else 0); presskeys(tw,t,28); tw.strike(max(0,1-f*1.6)); q=glide(k); c.look((-.2+.26*q,-.42+.03*q,1.17-.03*q),(0,.1,.955),-.06+.08*q,focus=.6)
    return u
@shot
def s_magn():
    sky('#1a1410',.3); desk((0,0,0),2.4,1.8,.72); W,H=.42,.594; pap=sheet('proba',W,H,(0,0,.723)); g=empty((0,0,.79)); R=.095; me=mesh([(R*math.cos(2*pi*i/40),R*math.sin(2*pi*i/40),0) for i in range(40)],[tuple(range(40))],[[(math.cos(2*pi*i/40),math.sin(2*pi*i/40)) for i in range(40)]]); lm=mat('#fff',tex='proba',rough=.35,scale=(.5001,.5002),name='lens'); obj('lens',me,lm,g); IK(torus(R+.004,.008,(0,0,0),METAL('#c9a24a',.25),g,n=40),.0025); IK(cyl(.012,.17,(.0,-(R+.09),0),mat('#1d1512',rough=.3),g,(pi/2,0,0),bev=.004),.003); S=mat('#c99a78',tex='skin_b',rough=.62,bump=.1); hd=hand(S,1,'fist',lambda o,k=1:ink(o,.0032*k),1.0); hd.parent=g; hd.location=(.0,-(R+.21),.03); hd.rotation_euler=(pi/2,.0,pi/2*0); IK(cyl(.05,.3,(0,-(R+.37),.045),mat(tex='c_mil',rough=.95),g,(pi/2+.1,0,0)),.004); mp=lm.node_tree.nodes; mp=[n for n in mp if n.type=='MAPPING'][0]
    light('AREA',(-.6,.3,1.7),8,'#ffd29a',.15,(0,0,.72)); light('AREA',(.8,-.3,1.4),4,'#7fa0ee',.4,(0,0,.72)); c=Cam(50)
    def u(t,k): q=glide(k); x=-.10+.20*ss(k,.0,.9); y=.05-.05*k; g.location=(x,y,.80); g.rotation_euler=(0,0,.25-.15*k); mg=2.1; a=g.rotation_euler.z; sx=R/mg/W; sy=R/mg/H; mp.inputs['Scale'].default_value=(sx,sy,1); mp.inputs['Location'].default_value=(.5+x/W,.5+y/H,0); mp.inputs['Rotation'].default_value=(0,0,a); c.look((x*.5+.0,-.36,1.36-.08*q),(x*.7,.0,.73),.10-.12*q)
    return u
EJ=json.load(open(T+'e.json')); EX,EY=EJ['x'],EJ['y']
def macroe(end=False):
    sky('#1a1410',.3); g=empty(); pap=sheet('macro_scri',1.2,1.2,(0,0,0)); e=plane(EJ['w'],EJ['h'],(0,0,0),mat(tex='glyph_e',alphatex=True,rough=.95)); e.rotation_euler=(-pi/2,0,0); circ=torus(.17,.008,(0,0,.006),mat('#c4161c',rough=.6,emit=.35,ecol='#c4161c'),n=48); cc=circ.data; cc.splines[0].use_cyclic_u=False; bl=[tube([(-.6,EJ['base']-.012,.002),(.6,EJ['base']-.012,.002)],.0022,mat('#c4161c',rough=.7,emit=.2,ecol='#c4161c'))]; box((4,4,.02),(0,0,-.03),mat(tex='wood_desk',rough=.5),0,uv=.6); return e,cc,bl,circ
@shot
def s_jump():
    e,cc,bl,ci=macroe(); light('AREA',(-.7,.6,1.1),9,'#ffd29a',.18,(.1,0,0)); light('AREA',(.9,-.6,.8),5,'#7fa0ee',.4,(.1,0,0)); ci.location=(EX,EY+.09,.006); c=Cam(50,2.4)
    def u(t,k): j=back(t,.62,.78,3.2); e.location=(EX,EY+.10*j,.004+.05*math.sin(cl((t-.62)/.22)*pi)); cc.bevel_factor_end=ss(t,.95,1.45); ci.hide_render=t<.95; bl[0].data.bevel_factor_end=ss(t,.05,.5); q=glide(k); z=ss(t,.55,1.3); c.look((mix(-.12,.22,z)+.05*q,-.42+.1*q,mix(1.35,1.12,z)-.06*q),(mix(.0,.30,z),.0,0),.12-.16*q,focus=mix(1.4,1.2,z))
    return u
@shot
def s_cut():
    sky('#0a0f1c',.25); f=mat(tex='parquet',rough=.5); 
    for x,w in((-1.55,'wall_flat'),(1.55,'wall_ion')): box((2.9,.1,2.6),(x,1.3,1.3),mat(tex=w,rough=1,bump=.1),0,uv=.5); floor(2.9,2.6,f,(x,0,.0),.55); box((2.9,2.6,.1),(x,0,2.65),mat(tex='plaster'),0,uv=.4)
    IK(box((.2,2.7,2.7),(0,0,1.3),mat(tex='concrete',rough=1,bump=.2),.01,uv=.8),.01); box((6.4,2.7,.22),(0,0,-.12),mat(tex='concrete',rough=1),0,uv=.8); box((6.4,2.7,.22),(0,0,2.8),mat(tex='concrete',rough=1),0,uv=.8)
    y=YOU(loc=(-.55,.45,0),yaw=1.0); D=desk((1.05,.1,0),1.05,.6); tw=Typewriter((1.05,.08,.72),pi,'#6d3b34',ph=.16); i=ION(loc=(1.05,.78,0)); i.sit(.45); chair((1.05,.95,0)); plane(1.0,.7,(-1.8,1.24,1.6),mat(tex='carpet',rough=1)); frame('win_night',.7,.8,(1.85,1.22,1.6),k=.8); L=lampglow((.62,.2,1.2),13); IK(loft([(0,.12,.12),(.1,.06,.06)],mat('#2f5a48',rough=.4,emit=.8,ecol='#3f8a68'),None,(.62,.2,1.18))); tube([(.62,.2,.74),(.62,.2,1.2)],.01,METAL()); light('AREA',(-1.5,-1.1,2.1),42,'#6f93e6',.6,(-.8,.6,1)); light('AREA',(1.4,-1.6,2.2),22,'#ffc890',.6,(1.05,.6,1)); light('AREA',(-.4,-2,1.6),16,'#8aa4e8',.5,(-.5,.4,1.4)); c=Cam(31)
    def u(t,k): y.R=V((.05,-.30,1.45)); y.L=V((-.27,-.1,.75)); y.eh=[V((-.5,.6,-.4)),V((.9,-.2,-.5))]; y.live(t,(.9,0),.0,yaw=-.35,side=.0,k=.6,brow=.6); y.face(open=.25,w=.6); typing(i,t,-.55,.88,16); i.live(t,(.0,-.7),.3,pitch=.18,k=.6); presskeys(tw,t,16); q=ss(k)*.75+.25*k; c.look((-.85+1.9*q,-2.75,1.28),(-.68+1.75*q,.4,1.16),0)
    return u
@shot
def s_ion():
    sky('#0a0f1c',.25); room('wall_ion',3.6,3.2,2.6,win=.95); desk((0,-.1,0),1.2,.62); tw=Typewriter((0,-.12,.72),pi,'#6d3b34',ph=.15,pw=.2); i=ION(loc=(0,.55,0)); i.sit(.45); L=lampglow((-.42,.0,1.16),11); IK(loft([(0,.12,.12),(.1,.06,.06)],mat('#2f5a48',rough=.4,emit=1.0,ecol='#3f8a68'),None,(-.42,.0,1.14))); tube([(-.42,0,.74),(-.42,0,1.2)],.01,METAL()); light('AREA',(.9,1.2,1.7),26,'#6f93e6',.6,(0,.5,1.2)); light('AREA',(.7,-1.5,1.7),16,'#ffc890',.5,(0,.5,1.2)); c=Cam(40)
    def u(t,k): g=ss(t,.7,.85)*(1-ss(t,1.2,1.3)); typing(i,t if t<.72 else .72+ (t-.72)*.15,-.58,.88,17); presskeys(tw,min(t,.72),17); i.live(t,(.95*g,-.7*(1-g)),.28*(1-g),pitch=.2*(1-g),yaw=.35*g,brow=.5*g); i.face(smile=-.3); q=glide(k); c.look((.45-.3*q,-1.75+.3*q,1.38),(0,.35,1.16),-.03+.05*q)
    return u
def hitset(n,color='#6d3b34'):
    sky('#120c0a',.2); desk((0,0,0),2.4,1.6,.72,'wood_dark'); box((4,.1,3),(0,1.5,1.4),mat(tex='wall_ion',rough=1),0,uv=.5); tw=Typewriter((0,0,.72),0,color,paper=n,ph=.15,pw=.23); light('AREA',(-.45,-.35,1.35),6,'#ffc07a',.12,(0,.05,.9)); light('AREA',(.7,.4,1.2),7,'#5a80e0',.3,(0,0,.9)); return tw
@shot
def s_hit1():
    tw=hitset('leaf2'); c=Cam(70,2.2)
    def u(t,k): h=ei(t,0,.10)*(1-ss(t,.13,.32)); tw.strike(h); swap(tw.pm,'leaf2' if t<.1 else 'leaf4'); tw.press(24,h); tw.car.location.x=.04-.02*ss(t,.2,.3); q=glide(k); c.look((.17-.03*q,-.24+.02*q,1.05),(0,.05,.915),.12-.04*q,focus=.33)
    return u
@shot
def s_hit2():
    tw=hitset('leaf6'); c=Cam(75,2.2)
    def u(t,k): h=ei(t,0,.10)*(1-ss(t,.13,.34)); tw.strike(h); swap(tw.pm,'leaf6' if t<.1 else 'leaf9'); tw.car.location.x=-.02-.02*ss(t,.2,.3); q=glide(k); c.look((-.15+.03*q,-.22+.0*q,.99+.02*q),(0,.06,.925),-.14+.05*q,focus=.31)
    return u
@shot
def s_awake():
    sky('#0b1222',.25); floor(5,5,mat(tex='parquet'),uv=.5); bed((0,0,0)); a=YOU(hat='ushanka',loc=(0,-.98,.62)); a.root.rotation_euler=(-pi/2,0,0); IK(box((.8,.4,.14),(0,.66,.55),mat('#cfc6b2',rough=1),.05)); blanket(1.5,1.35,(0,-.42,.72),'carpet',amp=.02,bump=lambda x,y:.09*math.exp(-(x/.24)**2)); a.L=V((-.16,-.28,1.12)); a.R=V((.16,-.28,1.12)); light('AREA',(1.1,.9,1.8),10,'#86a6f0',.12,(0,.6,.8)); light('AREA',(-1.4,.2,1.6),2.5,'#ffb56a',.4,(0,.5,.7)); c=Cam(50)
    def u(t,k): a.live(t,(-.9+1.8*ss(t,.25,.4),0),0,k=.4,blink=False,brow=.8); a.face(smile=-.6); q=glide(k); c.look((.0,.42,2.1-.22*q),(0,.58,.7),.06-.08*q)
    return u
@shot
def s_ionpap():
    sky('#0a0f1c',.25); room('wall_ion',3.6,3.2,2.6,win=-.95); i=ION(loc=(0,.3,0),hands=('hold','hold')); g=empty(); sheet('leaflet',.52,.33,(0,0,0),(pi/2,0,0),g,.006); lampglow((-.55,-.25,1.25),13); light('AREA',(1.1,.9,1.9),14,'#6f93e6',.6,(0,.3,1.3)); light('AREA',(.8,-1.3,1.5),12,'#ffc890',.5,(0,.3,1.2)); c=Cam(44)
    def u(t,k): a=back(t,0,.35,1); z=.9+.17*a; g.location=(0,-.05,z); g.rotation_euler=(-.12,0,.03*math.sin(t*3)); i.L=V((-.27,-.32,z-.12)); i.R=V((.27,-.32,z-.12)); i.eh=[V((-.9,.3,-.5)),V((.9,.3,-.5))]; b=ss(t,.7,.9); i.live(t,(0,-.8*(1-b)),.25*(1-b),pitch=.16*(1-b),k=.6,brow=.5*b); i.face(smile=.3); q=glide(k); c.look((-.25+.2*q,-1.65+.3*q,1.36),(0,.2,1.24),.03-.03*q)
    return u
@shot
def s_leaf():
    sky('#120c0a',.2); desk((0,0,0),2.4,1.8,.72,'wood_dark'); p=sheet('leaflet',.42,.266,(0,0,.73),(0,0,.06),None,.012); light('SPOT',(-.35,.35,1.6),22,'#ffc98a',.06,(0,0,.72),44,.7); light('AREA',(.8,-.3,1.3),3,'#6f93e0',.4,(0,0,.72)); sheet('leaflet',.42,.266,(.33,.26,.725),(0,0,-.5),None,.01); sheet('leaflet',.42,.266,(-.36,-.27,.7255),(0,0,.7),None,.01); c=Cam(50)
    def u(t,k): q=glide(k); c.look((.05-.04*q,-.24,1.95-.16*q),(0,.0,.73),-.10+.12*q)
    return u
@shot
def s_stair():
    sky('#0f1622',.3); box((5.2,.1,3),(0,1.2,1.5),mat(tex='plaster',rough=1,bump=.1),0,uv=.45); box((5.2,.02,1.35),(0,1.14,.67),mat(tex='plaster_g',rough=.6,tint='#7fae98'),0,uv=.45); floor(5.2,4,mat(tex='tiles_w',rough=.35),(0,0,0),.4); box((5.2,4,.1),(0,0,2.95),mat(tex='plaster'),0,uv=.4); D=[door((-1.35,1.12,0),0,'#5e3b26','3'),door((0,1.12,0),0,'#4a3b2c','5'),door((1.35,1.12,0),0,'#5e3b26','7')]
    r=random.Random(3); 
    for x in(-1.35,0,1.35): sheet('leaflet',.26,.165,(x+.02,1.055,1.22),(pi/2,r.uniform(-.12,.12),0),None,.004)
    for i in range(16): sheet('leaflet',.26,.165,(r.uniform(-2,2),r.uniform(-1,.9),.012+i*.002),(0,0,r.uniform(0,6)),None,.012)
    w=folk(1,loc=(-.62,.62,0),yaw=.35,hands=('hold','hold'),hat='kerchief'); pp=sheet('leaflet',.26,.165,(0,0,0),(pi/2,0,0),empty(),.004); P=[(sheet('leaflet',.26,.165,(0,0,0),(0,0,0),None,.015),r.uniform(-1.6,1.6),r.uniform(-.7,.7),r.uniform(0,2)) for _ in range(7)]; bulb((.3,.0,2.9),power=60,cord=.35,shade='#2f3a34'); light('AREA',(.8,-2.0,2.2),40,'#ffd9a0',.8,(0,.8,1)); light('AREA',(-2,-1.6,2),40,'#8fb0f0',.8,(0,.8,1)); c=Cam(32)
    def u(t,k):
        w.L=V((-.12,-.33,1.0)); w.R=V((.12,-.33,1.0)); a=ss(t,1.1,1.4); w.live(t,(-.0+.9*a,-.8*(1-a)),.2*(1-a),pitch=.2*(1-a),yaw=.5*a,brow=.6); w.face(open=.4*a,w=.7); g=pp.parent; g.location=(-.62-.12,.62-.36,1.02); g.rotation_euler=(-.5,0,.35+pi)
        for i,(o,x,y,p) in enumerate(P): z=2.7-((t*.95+p)%2.75); o.location=(x+.16*math.sin(t*3+i*2),y+.1*math.cos(t*2.6+i),max(.03,z)); o.rotation_euler=(.6*math.sin(t*3.4+i),.6*math.cos(t*3+i*1.7),t*1.2+i)
        q=glide(k); c.look((.9-.95*q,-2.5+.35*q,1.0+.5*q),(.05-.1*q,1,1.12),-.04+.05*q)
    return u
@shot
def s_car():
    sky('#0c1322',.5); snowfloor(24,40,.05,(0,10,0),60,[(-.8,.22,.05),(.8,.22,.05)]); block('fac_a',30,24,8,(0,24,0),0,3); block('fac_c',16,22,8,(-11,8,0),pi/2,3); block('fac_b',16,22,8,(11,8,0),-pi/2,3); C=car((0,0,.0),0,power=420); pole((-3.4,5,0),1,5,0,260); pole((3.6,-1.0,0),1,5,pi,260); light('AREA',(2,-4,4),40,'#6f8fe0',2,(0,2,.5)); c=Cam(34)
    def u(t,k): d=eo(t,0,1.15); C.location=(0,11-9.2*d,-.02); C.rotation_euler=(.018*math.exp(-max(0,t-1.0)*5)*math.sin(max(0,t-1.0)*16),0,.02*math.sin(t*2)); q=glide(k); c.look((-1.15+.35*q,-4.3-.2*q,.62+.12*q),(.05,1.2,.95),-.05+.05*q)
    return u
@shot
def s_empty():
    sky('#0a0f1c',.25); room('wall_ion',4,3.6,2.6,win=-.95); desk((.35,.75,0),1.15,.6); ch=chair((-.35,.1,.2),0); ch.rotation_euler=(pi/2*.98,.0,.6); ch.location=(-.25,.35,.2); g,p=door((1.98,.2,0),pi/2,'#5e3b26','5',1.1); 
    r=random.Random(5); [sheet('pap_blank',.21,.297,(r.uniform(-1,1.1),r.uniform(-.9,.9),.006+i*.001),(0,0,r.uniform(0,6)),None,.012) for i in range(9)]; IK(box((.5,.42,.16),(-1.2,1.35,.08),mat(tex='wood_dark'),.01)); b,L=bulb((.1,.4,2.55),power=20,cord=.5); light('SPOT',(1.7,-1.4,2.0),70,'#ffd49a',.1,(-.3,.7,.2),46,.4); light('AREA',(-.9,1.6,1.6),14,'#6f93e6',.8,(0,0,.6)); light('AREA',(0,-1.7,1.6),18,'#a8b8e0',1,(0,.6,.8)); w=curtain(-1.65,1.68,1.45,.5,1.7,'#5a6a62'); c=Cam(28)
    def u(t,k): b.rotation_euler=(.10*math.sin(t*3),.28*math.sin(t*3.1+.5),0); p.rotation_euler=(0,0,1.1+.12*math.sin(t*1.7)); w.scale=(1+.08*math.sin(t*2),1,1); q=glide(k); c.look((-.55+.45*q,-2.6+.45*q,1.25+.1*q),(.15,.9,.92),.05-.05*q)
    return u
@shot
def s_dust():
    sky('#0a0c12',.25); pl=obj('d',mesh([(-.56,-.4,.72),(.56,-.4,.72),(.56,.4,.72),(-.56,.4,.72)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]),mat(tex='dust',rough=.7,bump=.1)); box((3,3,.02),(0,0,.4),mat(tex='parquet'),0); L=light('SPOT',(-.7,-.3,1.5),40,'#ffdca8',.04,(-.2,0,.72),46,.6); light('AREA',(.6,.6,1.3),7,'#7fa0ee',.5,(0,0,.72)); S=mat('#c99a78',tex='skin_a',rough=.62,bump=.1); h=empty((0,0,0)); hd=hand(S,1,'point',lambda o,k=1:ink(o,.0032*k)); hd.parent=h; IK(cyl(.045,.4,(0,0,.2),mat(tex='c_you',rough=.95),h,r2=.06),.004); c=Cam(42)
    def u(t,k): q=glide(k); a=ss(t,0,1.5); L.rotation_euler=(V((-.25+.5*a,.02,.72))-V((-.7,-.3,1.5))).to_track_quat('-Z','Y').to_euler(); x=.36-.36*ss(t,.35,1.35); tip=V((x,-.10,.728)); h.rotation_euler=(.95,.30,0); h.location=tip+h.rotation_euler.to_matrix()@V((0,.031,.156)); c.look((.05-.06*q,-.40,2.25-.18*q),(0,.0,.72),.09-.12*q)
    return u
def kitchen(old=False):
    room('wall_flat',4.2,3.6,2.6,win=-1.05,wtex='win_night'); curtain(-1.95,1.66,1.45,.4,1.7,'#8a5a3a'); curtain(-.15,1.66,1.45,.4,1.7,'#8a5a3a',-1); IK(box((1.5,.55,.86),(1.15,1.45,.43),mat(tex='wood_dark',rough=.5),.012,uv=.7)); st=IK(box((.6,.52,.05),(.85,1.45,.89),mat('#2a2a2c',rough=.4),.01)); IK(box((1.6,.3,.7),(1.15,1.6,1.95),mat(tex='wood_desk',rough=.5),.012,uv=.8)); [IK(cyl(.035,.12,(.7+i*.16,1.4,1.0),mat(c_,rough=.4),bev=.01),.003) for i,c_ in enumerate(('#7a2a22','#c9b48a','#2f5a48'))]; IK(box((1.5,.85,.045),(0,-.1,.73),mat(tex='cloth_t',rough=.95),.012,uv=.9)); [box((.06,.06,.7),(x,y,.35),mat(tex='wood_dark'),.006) for x in(-.65,.65) for y in(-.42,.2)]
def cup(loc,parent=None): g=empty(loc,parent); IK(cyl(.038,.07,(0,0,.035),mat('#e4dccb',rough=.3),g,r2=.046,bev=.006),.003); IK(cyl(.068,.01,(0,0,.004),mat('#e4dccb',rough=.3),g,bev=.003),.003); cyl(.041,.002,(0,0,.066),mat('#5a2a10',rough=.1),g); torus(.022,.006,(.055,0,.036),mat('#e4dccb',rough=.3),g,(pi/2,0,0)); return g
def kettle(parent=None): g=empty((0,0,0),parent); M=mat('#a3322c',rough=.25,spec=.7); IK(loft([(-.07,.085,.085),(-.06,.095,.095),(0,.098,.098),(.05,.075,.075),(.07,.04,.04),(.075,.03,.03)],M,g)); sph(.014,(0,0,.088),mat('#15100e'),g); IK(tube([(-.07,0,-.01),(-.13,0,.03),(-.165,0,.075)],.016,M,g,smooth=True,taper=lambda u:1.3-.5*u),.003); IK(tube([(-.05,0,.075),(-.035,0,.14),(.035,0,.14),(.05,0,.075)],.008,mat('#15100e'),g,smooth=True),.003); return g
@shot
def s_who():
    night_int(-1.05); kitchen(); y=YOU(loc=(-.36,.55,0)); w=WIFE(loc=(.42,.6,0),yaw=-.1); y.sit(.45); w.sit(.45); b,L=bulb((0,.1,2.55),power=24,cord=.45,shade='#8a5a2a'); cup((-.25,-.12,.755)); cc=cup((.36,-.12,.755)); light('AREA',(.2,-1.8,1.6),7,'#ffc890',.7,(0,.5,1.2)); c=Cam(38,4)
    def u(t,k): a=ss(t,.25,.5); y.L=V((-.18,-.6,.79)); y.R=V((.1,-.6,.79)); y.live(t,(1.0*a,0),.05,yaw=.55*a,brow=.5,k=.6); y.face(smile=-.5); d=ss(t,.6,.85); w.L=V((-.12,-.58,.80)); w.R=V((.02,-.58,.80)); w.live(t,(-.5*(1-d)+.35*d,-.9*d),.12+.4*d,pitch=.2*d,yaw=-.2+.25*d,k=.5); w.face(smile=.25*d-.2); b.rotation_euler=(0,.04*math.sin(t*2.2),0); q=glide(k); c.look((-.25+.4*q,-2.05+.3*q,1.4),(.03,.4,1.12),-.02+.03*q,focus=2.3)
    return u
def palace(loc=(0,0,0),s=1):
    g=empty(loc); M=mat(tex='stone',rough=1,tint='#d8cdb8'); K=mat('#1a2028',rough=.15); box((40,8,16),(0,4,8),mat(tex='stucco',rough=1,scale=6),0,parent=g,fit=True); [IK(box((1.0,.9,11),(x,-.4,7.4),M,.06,parent=g,uv=.3),.03) for x in range(-18,19,4)]; box((41,1.6,1.0),(0,-.3,13.4),M,.08,parent=g,uv=.3); box((41,1.4,1.6),(0,-.2,16.2),M,.08,parent=g,uv=.3); [box((1.7,.2,2.6),(x+2,-.02,z),K,.03,parent=g) for x in range(-18,18,4) for z in(3.6,8,11.2)]
    IK(box((7.4,2.2,.4),(0,-1.4,5.6),M,.06,parent=g,uv=.3),.03); IK(box((7.4,.25,1.05),(0,-2.4,6.3),M,.05,parent=g,uv=.3),.03); [IK(box((.25,2.1,1.05),(x,-1.4,6.3),M,.05,parent=g,uv=.3),.03) for x in(-3.6,3.6)]; [box((.7,1.4,1.6),(x,-1.0,4.6),M,.1,parent=g) for x in(-2.8,2.8)]; box((2.2,.2,3.3),(0,-.05,7.6),K,.03,parent=g); return g
def crowdcols(arms=False):
    out=[]
    for i in range(7):
        p=folk(i,detail=False,line=.009); 
        if arms: p.R=V((.3,-.12,1.75)); p.eh[1]=V((1,0,0))
        else: p.L=V((-.2,-.05,.75))
        p.look(0,.2); p.pose(pitch=-.12); p.face(smile=-.5,open=.8 if arms else 0); out.append(group(p.root))
    return out
@shot
def s_square():
    sky_grad('#a9adb4','#79828f',.95,0,.5); palace((0,24,0)); floor(120,120,mat(tex='stone',rough=.9,tint='#8f8f90'),(0,0,0),.3); cs=crowdcols(); r=random.Random(3); G=[]
    for j in range(26):
        for i in range(-17,18): x=i*.82+r.gauss(0,.12); y=-5+j*.95+r.gauss(0,.12); o=ginst(cs[r.randrange(7)],(x,y,0),(0,0,pi+r.gauss(0,.15)),r.uniform(.93,1.06)); G.append((o,r.random()*6))
    F=[]
    for i in range(9): x=r.uniform(-9,9); y=r.uniform(0,16); g=empty((x,y,1.4)); tube([(0,0,0),(0,0,2.9)],.03,mat('#7a5a3a'),g); F.append((wflag('flag',1.6,1.06,g,(.8,0,2.35)),r.random()*5))
    box((3.2,.12,4.4),(-9,23.2,9),mat(tex='portrait',rough=.8),0,fit=True); box((3.2,.12,4.4),(9,23.2,9),mat(tex='portrait',rough=.8),0,fit=True); light('SUN',(0,0,9),1.9,'#eef0ff',.6,(3,7,0)); c=Cam(32)
    def u(t,k):
        for o,p in G: o.location.z=.03*math.sin(t*5+p)
        for f,p in F: f(t+p)
        q=glide(k); c.look((-1.5+1.7*q,-12+3.4*q,6.4-1.3*q),(0,16,5.6),-.02)
    return u
def wflag(tex,w,h,parent,loc,n=24,emit=.0):
    vs=[((i/n-.5)*w,0,(j/12-.5)*h) for j in range(13) for i in range(n+1)]; fs=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(12) for i in range(n)]; us=[((i/n,j/12),((i+1)/n,j/12),((i+1)/n,(j+1)/12),(i/n,(j+1)/12)) for j in range(12) for i in range(n)]
    o=obj('flag',mesh(vs,fs,us),mat(tex=tex,rough=.8,alphatex=True,emit=emit,ecol='#000',etex=tex if emit else None),parent,loc); base=[V(v) for v in vs]
    def up(t):
        co=[]
        for b in base: u=b.x/w+.5; u=max(0,u); a=.11*w*u**.7; co+=[b.x-.03*w*u*math.sin(t*5-u*7)**2,a*math.sin(t*6-u*8+b.z*1.2),b.z+.05*h*u*math.sin(t*4-u*5)]
        o.data.vertices.foreach_set('co',co); o.data.update()
    up(0); return up
@shot
def s_balc():
    sky_grad('#a9adb4','#79828f',.95,0,.5); palace((0,2.4,-5.8)); h=HIM(cloth='c_sec',loc=(0,.75,0)); a=SEC(loc=(-.95,1.0,0),yaw=.1); b=SEC(loc=(.95,1.0,0),yaw=-.1,seed=9,skin='tan'); [mic((x,.12,1.02),.24,yaw=y) for x,y in((-.22,.2),(-.08,0),(.08,0),(.22,-.2))]; light('SUN',(0,0,9),1.7,'#eef0ff',.6,(2.5,6,0)); light('AREA',(-1.5,-2.5,2.6),50,'#fff0dc',1,(0,.7,1.4)); L=[wflag('flag',1.5,1,empty((s*2.6,1.2,1.4)),(.0,0,1.0)) for s in(-1,1)]; [tube([(s*2.6-.75,1.2,1),(s*2.6-.75,1.2,3.0)],.03,mat('#7a5a3a')) for s in(-1,1)]; c=Cam(38)
    def u(t,k): r=back(t,.25,.65,1.1); h.R=V((.27+.13*r,-.1-.12*r,.75+.85*r)); h.eh[1]=V((.9,.1,-.5)); h.hr[1]=None; h.L=V((-.24,-.36,1.0)); h.arm[1][2].rotation_euler=(0,0,pi/2); h.live(t,(0,-.2),.45,yaw=.1*math.sin(t*2),k=.6); h.face(open=.35+.35*math.sin(t*12),w=.8); a.live(t,(.6*math.sin(t*3),0),.4); b.live(t,(-.6*math.sin(t*2.6),0),.4); [f(t+i) for i,f in enumerate(L)]; q=glide(k); c.look((.55-.4*q,-1.75+.3*q,1.18+.05*q),(0,.75,1.42),.03-.03*q)
    return u
def crowdnear(n=13,arms=False):
    sky_grad('#a9adb4','#79828f',.95,0,.5); block('fac_c',30,22,6,(0,22,0),0,0); cs=crowdcols(arms); r=random.Random(7); G=[]
    for j in range(4,14):
        for i in range(-8,9): o=ginst(cs[r.randrange(7)],(i*.8+r.gauss(0,.12),j*.85+r.gauss(0,.1),0),(0,0,r.gauss(0,.15)),r.uniform(.94,1.06)); G.append((o,r.random()*6))
    P=[]
    for i,(x,y) in enumerate(((-.62,.0),(.1,-.15),(.78,.05),(-1.0,.95),(-.28,.9),(.46,.95),(1.15,.9),(-.7,1.9),(.1,1.9),(.85,1.95))): P.append(folk(i+2,loc=(x,y,0),yaw=-x*.12,seed=30+i))
    light('SUN',(0,0,9),1.7,'#eef0ff',.6,(2.5,6,0)); light('AREA',(-1.5,-3,2.8),40,'#e8ecff',1.2,(0,.4,1.4)); return P,G
@shot
def s_silent():
    P,G=crowdnear(); c=Cam(40)
    def u(t,k):
        for i,p in enumerate(P): a=ss(t,.4+.05*i,.6+.05*i); s=(-1 if i%2 else 1); p.live(t+i*.4,(.7*s*a,.35),.12,yaw=.3*s*a,pitch=-.1,k=.4,brow=-.2,anger=.5*a); p.face(smile=-.7); p.L=V((-.2,-.12,.78)); p.R=V((.2,-.12,.78))
        q=glide(k); c.look((.1-.1*q,-2.0+.35*q,1.55),(.05,.6,1.38),.02-.02*q)
    return u
@shot
def s_whist():
    P,G=crowdnear(arms=True); F=[wflag('flag',1.3,.86,empty((x,y,1.2)),(.65,0,1.3)) for x,y in((-1.2,2.4),(.9,2.8))]; c=Cam(38)
    def u(t,k):
        for i,p in enumerate(P):
            s=.5+.5*math.sin(t*19+i*1.9); p.eh=[V((-1,0,0)),V((1,0,0))]
            if i%3==1: p.L=V((-.045,-.21,1.40)); p.R=V((.045,-.21,1.40)); p.eh=[V((-1,-.2,-.4)),V((1,-.2,-.4))]; p.face(open=.35,w=.4)
            else: p.R=V((.3,-.16,1.55+.28*s)); p.L=V((-.25,-.2,.85)); p.face(open=.75+.4*s,w=1.1)
            p.live(t+i*.4,(0,.35),.0,pitch=-.14,k=1.2,anger=.9,dz=.03*s)
        for o,q in G: o.location.z=.07*abs(math.sin(t*9+q))
        [f(t+i) for i,f in enumerate(F)]; q=glide(k); c.look((-.2+.3*q+.03*nz(t*16),-1.95+.3*q,1.42+.03*nz(t*17,2)),(0,.6,1.45),.03*nz(t*9,4))
    return u
@shot
def s_himeyes():
    himset('#4a4d52'); sky('#8a92a0',.4); h=HIM(cloth='c_sec',hands=('open','open')); light('AREA',(-.8,-1.4,2.2),32,'#eef0ff',.4,(0,0,1.45)); light('AREA',(1,.3,1.8),16,'#ff5a3a',.4,(0,0,1.4)); c=Cam(55)
    def u(t,k): h.R=V((.33,-.24,1.5)); h.eh[1]=V((.9,.1,-.5)); a=ss(t,.03,.16); h.live(t,(-.5+.9*ss(t,.16,.22),0),.4*(1-a),brow=1.2*a,k=.3,blink=False); h.face(open=.45*a,w=.6); q=glide(k); c.look((0,-1.15+.2*q,1.47),(0,0,1.46),.02)
    return u
@shot
def s_roof():
    sky_grad('#b0b2b6','#7b8594',.95,0,.5); floor(30,30,mat(tex='concrete',rough=.9,tint='#b8bcc4'),(0,6,0),.25); [box((30,.5,1.1),(0,20,.5),mat(tex='stone',rough=1),.05,uv=.3)]; [block(a,12,14,8,(x,40,-6),0,0) for x,a in((-14,'fac_a'),(2,'fac_b'),(17,'fac_c'))]; g,r,tr=heli((.7,9.5,0),2.3); h=HIM(cloth='c_sec',loc=(-.2,0,0),yaw=pi-.08); e=SEC(loc=(.75,-.5,0),yaw=pi-.05); light('SUN',(0,0,9),1.8,'#eef0ff',.6,(3,6,0)); light('AREA',(-2,-3,3),30,'#fff0dc',1,(0,2,1)); IK(box((2.2,1.4,2.3),(-3.2,6,1.15),mat(tex='stucco',rough=1),.03,uv=.4)); c=Cam(34)
    def u(t,k): 
        r.rotation_euler=(0,0,t*31); tr.rotation_euler=(t*40,0,0)
        for p,x,o in((h,-.25,0),(e,.52,.45)): yy=t*3.0+(0 if p is h else -.5); p.root.location=(x+.05*t,yy,0); p.walk(t*3.1+o,.3); p.live(t,(0,0),.2,lean=.16,dz=p.body.location.z,k=.6); p.eh=[V((-.5,.8,-.2)),V((.5,.8,-.2))]
        q=k; c.look((-.5+.02*nz(t*9),-2.5+2.4*t,1.35+.05*math.sin(t*19)),(.3,6,1.35),.03*math.sin(t*9.5))
    return u
@shot
def s_heli():
    sky_grad('#c2b8a8','#6f7b8e',1.0,-.0,.45); palace((0,14,-13)); g,r,tr=heli((0,0,0),.5); light('SUN',(0,0,9),2.0,'#ffe8cc',.4,(4,6,0)); light('AREA',(-6,-8,1),500,'#cfe0ff',5,(0,0,5)); wf=wflag('flag',3.2,2.1,empty((-7,13,4)),(1.6,0,4)); tube([(-7,13,3),(-7,13,9.2)],.06,mat('#4a4a4a')); c=Cam(32)
    def u(t,k): r.rotation_euler=(0,0,t*31); tr.rotation_euler=(t*40,0,0); a=t+.2; g.location=(-1.5+1.5*a+2.2*a*a,2-1.2*a*a,4.0+1.7*a+1.0*a*a); g.rotation_euler=(.18*ss(a,0,.8),.12*math.sin(a*2),.5+.35*a); wf(t*1.6); q=glide(k); c.look((-1.5,-13,2.5+.4*q),(-.6+1.6*q,2,5.4+1.5*q),-.04+.02*nz(t*8))
    return u
@shot
def s_sciss():
    sky('#8a92a0',.5); desk((0,0,0),4,3,.70,'wood_desk'); f=sheet('flag',1.5,1.0,(0,0,.712),(0,0,.0),None,.03,24); hole=obj('cutline',mesh([(0,0,0)],[]),None); M=METAL('#cfd2d6',.18); g=empty((0,0,.75)); B=[]
    for s in(-1,1): b=empty((0,0,0),g); IK(prism([(-.013,0),(.013,0),(.010,.12),(0,.21)],.004,M,b,(0,0,s*.003),(-pi/2,0,0)),.0025); IK(torus(.036,.0085,(s*.03,-.115,s*.003),mat('#16130f',rough=.3),b,n=24),.003); IK(tube([(0,0,s*.003),(s*.014,-.075,s*.003)],.008,M,b),.0025); B.append(b)
    cyl(.009,.02,(0,0,0),M,g); S=mat('#c99a78',tex='skin_b',rough=.62,bump=.1); hd=hand(S,1,'fist',lambda o,k=1:ink(o,.0032*k),1.15); hd.parent=g; hd.location=(.03,-.22,.035); hd.rotation_euler=(pi/2,0,pi*.5); IK(cyl(.055,.4,(.03,-.42,.05),mat(tex='c_q2',rough=.95),g,(pi/2+.08,0,0)),.004)
    n=40; R=.245; arc=tube([(R*math.cos(-2.2+a*4.2/n),R*math.sin(-2.2+a*4.2/n),0) for a in range(n+1)],.0065,mat('#0a0605'),None,(0,0,.735)); light('AREA',(-.8,.5,1.8),16,'#fff0dc',.3,(0,0,.7)); light('AREA',(.8,-.5,1.5),7,'#8fb0f0',.5,(0,0,.7)); c=Cam(48)
    def u(t,k): a=mix(-1.5,.75,ss(k)*.6+.4*k); arc.data.bevel_factor_end=(a+2.2)/4.2; o=.16+.16*math.sin(t*17); B[0].rotation_euler=(0,0,o); B[1].rotation_euler=(0,0,-o); p=V((R*math.cos(a),R*math.sin(a),.755)); d=a+pi/2; g.rotation_euler=(0,0,d-pi/2); g.location=p-V((math.cos(d)*.14,math.sin(d)*.14,0)); q=glide(k); c.look((.05,-.62,2.15-.14*q),(.05,-.05,.72),.12-.16*q)
    return u
@shot
def s_flaghole():
    sky_grad('#e8d2ae','#7f93b4',1.1,0,.55); g=empty((0,0,2)); f=wflag('flag_h',3.0,2.0,g,(0,0,1.0),36,.12); tube([(-1.53,0,-2),(-1.53,0,2.3)],.04,mat('#5a4230'),g); light('SUN',(0,0,9),1.6,'#ffe6c0',.4,(2,5,0)); light('AREA',(-2,-4,3),70,'#fff0dc',2,(0,0,3)); [block(a,16,18,8,(x,42,-6),0,0) for x,a in((-20,'fac_a'),(0,'fac_b'),(20,'fac_c'))]; cs=crowdcols(True); r=random.Random(2); G=[(ginst(cs[r.randrange(7)],(i*.85+r.gauss(0,.1),4+j*1.0,.0),(0,0,r.gauss(0,.3)),1),r.random()*6) for i in range(-9,10) for j in range(6)]; c=Cam(38)
    def u(t,k): 
        f(t*1.1)
        for o,p in G: o.location.z=.08*abs(math.sin(t*8+p))
        q=glide(k); c.look((.3-.35*q,-4.7+.7*q,1.5+.25*q),(-.05,0,2.7),-.05+.06*q)
    return u
@shot
def s_arch():
    sky('#0a0c10',.25); floor(6,40,mat(tex='tiles_ch',rough=.25,tint='#8f8f88'),(0,14,0),.4); box((6,40,.1),(0,14,3.3),mat(tex='plaster_g'),0,uv=.3); F=mat(tex='files',rough=.95,bump=.2); 
    for s in(-1,1):
        for j in range(9): box((.6,2.1,2.7),(s*1.55,.6+j*2.45,1.42),F,0,uv=.62); IK(box((.66,.09,2.95),(s*1.55,-.52+j*2.45,1.47),mat(tex='wood_dark',rough=.5),.01),.008); IK(box((.7,2.2,.08),(s*1.55,.6+j*2.45,2.84),mat(tex='wood_dark',rough=.5),.01),.008)
    for j in range(7): L_=box((.2,.9,.05),(0,1.5+j*3,3.2),emat('#fff0c8',10),.01); light('AREA',(0,1.5+j*3,3.1),50,'#ffe2ae',.6,(0,1.5+j*3,0))
    box((6,.1,3.4),(0,22.4,1.6),mat(tex='plaster_g'),0,uv=.3); DD=[]
    for s in(-1,1): p=empty((s*.92,-1.9,0)); IK(box((.9,.06,2.7),(-s*.45,0,1.35),mat(tex='wood_dark',rough=.4,tint='#a08468'),.012,parent=p,uv=.7),.008); [IK(box((.56,.03,.95),(-s*.45,-.035,z),mat(tex='wood_dark',rough=.4,tint='#a08468'),.01,parent=p,uv=.7),.005) for z in(.72,1.9)]; sph(.035,(-s*.8,-.08,1.25),METAL('#c9a24a'),p); DD.append((p,s)); box((3,.3,3.4),(s*2.45,-1.9,1.7),mat(tex='stucco',rough=1),0,uv=.4)
    box((2,.3,.7),(0,-1.9,3.05),mat(tex='stucco',rough=1),0,uv=.4); box((1.5,.05,.38),(0,-2.08,3.0),mat(tex='s_arh',rough=.5),.01,fit=True); a=Puppet('c_vest2','pale',hair='bun',hc='#8a8178',woman=True,kind='dress',glasses=True,loc=(-.2,7.5,0),seed=11); light('AREA',(-1.2,-4.4,2.8),40,'#9fb6e8',1,(0,-1.9,1.5)); c=Cam(30)
    def u(t,k): 
        o=ss(t,.12,1.05); [setattr(p,'rotation_euler',(0,0,s*-1.75*o*-1)) for p,s in DD]; a.walk(t*1.4,.15); a.root.location.y=7.5-.7*t; a.live(t,(0,0),.3,dz=a.body.location.z,k=.6); a.L=V((-.12,-.3,1.0)); a.R=V((.12,-.3,1.0)); q=ss(k)*.6+k*.4; c.look((.12*(1-q),-4.9+5.0*q,1.5),(0,8,1.42),.03*(1-q))
    return u
def tableset(tex='wood_desk',cool=5): 
    sky('#141210',.3); desk((0,0,0),2.6,2.0,.72,tex); light('SPOT',(-.5,.35,1.9),60,'#ffd6a0',.07,(0,0,.72),48,.7); light('AREA',(.9,-.4,1.5),cool,'#7fa0ee',.5,(0,0,.72))
def forearm(cl_,skin,side,kind,sc=1.15,spin=0):
    h=empty(); S=mat('#c99a78',tex=skin,rough=.62,bump=.1); hd=hand(S,side,kind,lambda o,k=1:ink(o,.0032*k),sc); hd.parent=h; hd.rotation_euler=(0,0,spin*side*pi/2); IK(cyl(.05,.5,(0,0,.27),mat(tex=cl_,rough=.95),h,r2=.065,bev=.008),.004); cyl(.032,.06,(0,0,.01),S,h); return h
@shot
def s_give():
    tableset(); f=empty((0,0,.735)); IK(box((.36,.50,.018),(0,0,0),mat(tex='folder',rough=.85,bump=.1),.004,parent=f,fit=True),.003); a=forearm('c_vest2','skin_c',1,'flat',spin=-1); b=forearm('c_vest2','skin_c',-1,'flat',spin=-1); m1=forearm('c_vest','skin_a',1,'relax',spin=1); m2=forearm('c_vest','skin_a',-1,'relax',spin=1); IK(box((.5,.08,.05),(0,.75,.74),mat('#2a2522'),.01)); c=Cam(42)
    def u(t,k): s=eo(t,0,.75); y=.55-.52*s; f.location=(0,y,.735); f.rotation_euler=(0,0,-.10+.13*s); r=ss(t,.8,1.2)*.5 ; a.location=(.13,y+.27+r,.785); a.rotation_euler=(-pi/2+.12,0,0) ; b.location=(-.13,y+.27+r,.785); b.rotation_euler=(-pi/2+.12,0,0) ; z=ss(t,.7,1.15); m1.location=(-.19,-.50+.17*z,.80); m1.rotation_euler=(pi/2-.15,0,-.12); m2.location=(.19,-.50+.17*z,.80); m2.rotation_euler=(pi/2-.15,0,.12); q=glide(k); c.look((.03,-.50+.08*q,1.60-.1*q),(0,.02,.72),-.03+.04*q)
    return u
@shot
def s_nota():
    tableset(); IK(box((.36,.50,.012),(0,0,.73),mat(tex='folder',rough=.85,tint='#d8c8a8'),.003,fit=True),.003); [sheet('pap_blank',.33,.466,(.004*i,.002*i,.738+.0012*i),(0,0,.015*i),None,.002) for i in range(3)]; sheet('nota',.33,.466,(0,0,.7425),(0,0,-.012),None,.004); cv=empty((-.18,0,.7535)); IK(box((.36,.50,.004),(.18,0,.004),mat(tex='folder',rough=.85),.001,parent=cv,fit=True),.003); m2=forearm('c_vest','skin_a',-1,'relax',spin=1); c=Cam(46)
    def u(t,k): o=ss(t,.08,.62); cv.rotation_euler=(0,-2.95*o,0); e=V((-.18+.36*math.cos(2.95*o),-.1,.745+.36*math.sin(2.95*o))); g=1-ss(t,.55,.8); m2.location=(e.x+.05+.30*(1-g),e.y-.13-.25*(1-g),e.z+.035); m2.rotation_euler=(pi/2-.2,0,.3); q=glide(k); z=ss(t,.5,1.5); c.look((.02,-.30+.06*z,1.52-.22*z-.05*q),(.0,.0+.06*z,.735),.05-.07*q)
    return u
@shot
def s_text():
    sky('#141210',.3); sheet('nota_m',1.4,.9,(0,0,0)); box((4,4,.02),(0,0,-.02),mat(tex='folder',rough=.9),0); light('AREA',(-.6,.6,.9),7,'#ffd29a',.15,(0,.1,0)); light('AREA',(.8,-.5,.7),3,'#7fa0ee',.4,(0,0,0)); c=Cam(50,2)
    def u(t,k): q=glide(k); c.look((-.42+.72*q,-.32,.52),(-.34+.72*q,.07,0),.10-.05*q,focus=.62)
    return u
@shot
def s_jump2():
    e,cc,bl,ci=macroe(); light('AREA',(-.7,.6,1.1),8,'#ffcf9a',.18,(.1,0,0)); L=light('AREA',(.9,-.4,.9),.1,'#ff2216',.4,(.3,0,0)); ci.location=(EX,EY+.09,.006); c=Cam(50,2.4)
    def u(t,k): j=back(t,1.12,1.28,3.4); e.location=(EX,EY+.10*j,.004+.06*math.sin(cl((t-1.12)/.22)*pi)); cc.bevel_factor_end=ss(t,1.45,1.85); ci.hide_render=t<1.45; bl[0].data.bevel_factor_end=1; L.data.energy=.1+8*ss(t,1.1,1.5); q=glide(k); z=ss(t,.2,1.1); y=ss(t,1.1,2.2); c.look((mix(.02,.36,z)+.02*q,-.36+.08*z,mix(.95,.58,z)-.10*y),(mix(.12,.385,z),.06,0),-.10+.16*q,focus=mix(1.0,.66,z)-.09*y)
    return u
@shot
def s_mine():
    sky('#120606',.25); room('wall_flat',4,3,2.6,win=None); IK(box((1.2,.5,.9),(0,1.15,.45),mat(tex='wood_dark',rough=.5),.012,uv=.7)); tw=Typewriter((0,1.1,.9)); [IK(box((.02,.02,.02),(0,0,-9),mat('#fff'),0))]; frame('wedding',.30,.38,(-.44,1.36,1.10),(-.12,0,.12)); cup((.42,1.05,.9)); light('SPOT',(-.7,-.7,2.3),130,'#ffcf96',.08,(0,1.1,.95),40,.7); L=light('AREA',(1.1,.3,1.4),8,'#ff2216',.4,(0,1.1,1)); light('AREA',(-1.4,.2,1.2),3,'#7fa0ee',.5,(0,1.1,1)); c=Cam(46)
    def u(t,k): q=glide(k); L.data.energy=5+14*q; c.look((.28-.26*q,-.55+.62*q,1.42-.1*q),(-.03,1.1,1.0),.08-.09*q); tw.press(13,ss(t,.85,.95)*(1-ss(t,1.05,1.2)))
    return u
def OLDY(**k): return YOU(cloth='c_vest',hc='#a39c92',old=True,glasses=True,**k)
def OLDW(**k): return WIFE(cloth='c_vest2',hc='#8a8178',old=True,**k)
@shot
def s_old():
    night_int(-1.05); kitchen(); y=OLDY(loc=(0,.5,0),hands=('hold','hold')); y.sit(.45); b,L=bulb((-.1,.0,2.55),power=22,cord=.45,shade='#8a5a2a'); light('AREA',(.9,-1.0,1.3),7,'#ff4a2a',.4,(0,.5,1.4)); light('AREA',(-.8,-1.2,1.6),5,'#ffd0a0',.4,(0,.5,1.3)); dr=[sph(.008,(x,0,0),mat('#dcecf6',rough=.05,spec=1),y.head,(1,.6,1.4),10) for x in(-.11,.10,.04)]; c=Cam(52,4)
    def u(t,k):
        a=ss(t,.75,1.05); y.L=V((-.2,-.5,.84)); y.R=V((.2,-.5,.84)); y.live(t,(1.0*a,-.6*(1-ss(t,.2,.4))),0,yaw=.22*a,brow=.9,k=.5,blink=t<.3); y.face(open=.18,w=.6)
        for i,(d,x) in enumerate(zip(dr,(-.115,.105,.05))): z=.36-.10*((t*.45+i*.37)%1); d.location=(x,y.front(z,x)-.004,z)
        b.rotation_euler=(0,.03*math.sin(t*2),0); q=glide(k); c.look((.06-.06*q,-1.05+.28*q,1.31),(.0,.45,1.27),.03-.04*q,focus=1.35-.25*q)
    return u
def teaset():
    night_int(-1.05); kitchen(); y=OLDY(loc=(-.22,.30,0),hands=('hold','hold')); y.sit(.45); w=OLDW(loc=(.42,1.0,0),hands=('relax','hold')); b,L=bulb((.05,.45,2.55),power=26,cord=.42,shade='#8a5a2a'); return y,w,b
@shot
def s_tea():
    y,w,b=teaset(); pp=sheet('nota',.26,.367,(0,0,0),(pi/2,0,0),empty(),.004); sheet('pap_blank',.26,.367,(0,.003,0),(pi/2,0,0),pp.parent,.004); K=kettle(); cp=cup((.30,.10,.755)); light('AREA',(-.9,-1.5,1.7),8,'#ffd0a0',.6,(0,.5,1.2)); light('AREA',(1.6,.0,1.8),6,'#ff5a3a',.5,(.3,.9,1.3)); st=tube([(0,0,0),(0,0,-.1)],.005,mat('#6a3412',rough=.1,emit=.2,ecol='#6a3412')); pf=[Puff(lambda i=i:(.30+.012*(i%3-1),.08,.825),1.3,i*.26,.085,(.02*(i%2*2-1),0,.15+.02*(i%3)),.11) for i in range(5)]; c=Cam(36,2.8)
    def u(t,k):
        y.L=V((-.15,-.5,.86)); y.R=V((.13,-.5,.86)); y.live(t,(.9,.0),.0,yaw=.12,k=.4,brow=.9); y.face(open=.15,w=.6); g=pp.parent; g.location=(-.22,-.17,.93); g.rotation_euler=(-.55,0,pi); a=ss(t,.25,.7)*(1-ss(t,1.55,1.85)); w.R=V((.05,-.48,1.20)); w.L=V((-.22,-.2,.9)); w.eh=[V((-.8,.4,-.4)),V((.9,.3,-.2))]; w.live(t,(-.2,-.7),.35,pitch=.16,yaw=-.15,lean=.10,k=.5); w.face(smile=.35)
        kp=V((.42+.02,1.0-.62,1.02)); K.location=kp; K.rotation_euler=(0,-.62*a,.35); m=K.matrix_basis@V((-.165,0,.075)); setpts(st,[tuple(m),(.30,.10,.82)]); st.hide_render=a<.85
        b.rotation_euler=(0,.03*math.sin(t*2),0); [p_.u(t) for p_ in pf]; q=glide(k); f=ss(t,.35,.9); c.look((-.35+.28*q,-1.7+.18*q,1.36),(.08+.06*q,.55,1.13),-.02+.03*q,focus=mix(1.75,2.45,f))
    return u
@shot
def s_smile():
    y,w,b=teaset(); w.root.location=(.0,.95,0); y.root.location=(-.62,.25,0); light('AREA',(-.7,-.3,1.7),6,'#ffcf9a',.3,(0,.95,1.4)); L=light('AREA',(.8,.3,1.2),2,'#ff1a10',.4,(0,.95,1.4)); c=Cam(50,2.6)
    def u(t,k): a=ss(t,.35,.95); e=ss(t,1.0,1.2); y.L=V((-.15,-.4,.86)); y.live(t,(1,0),0,yaw=.3,k=.3); w.R=V((.12,-.34,1.0)); w.L=V((-.12,-.34,1.0)); w.live(t,(-.8*(1-a),-.35*(1-a)),.42-.32*e,yaw=-.28*(1-a),pitch=.05*(1-a),roll=.10*e,k=.35,blink=t<.8,brow=-.1); w.face(smile=.2+1.6*ss(t,.15,1.2),w=1+.5*ss(t,.2,1.2)); L.data.energy=2+22*ss(t,.5,1.7); b.rotation_euler=(0,.03*math.sin(t*2),0); q=glide(k); c.look((.06-.06*q,-.55+.50*q,1.42+.01*q),(0,.95,1.43),-.02+.06*q,focus=1.30-.44*q)
    return u

# ---------------------------------------------------------------- рулетка
def leaves(H,w,z=.33,n=11,c='#d9a92c'):   # лавровый венок
    G=mat(c,rough=.3,metal=.7)
    for i in range(n):
        for s in(-1,1): a=.18+i*.24; IK(sph(.03,(s*(w+.02)*math.sin(a),-.165*math.cos(a),z+.012*(i%2)),G,H,(.45,1.0,.5),10,(0,.5*(1 if i%2 else -1),s*a+pi/2)),.003)
def beardmesh(H,p,c,l=.16,w=.125):
    M=mat(c,rough=.9); IK(loft([(-l,.02,.03,2),(-l*.75,w*.6,.06,2.2),(-.02,w*1.12,.09,2.4),(.07,w*1.2,.09,2.5),(.115,w*1.22,.05,2.5,0,.01)],M,H,(0,-.085,.0)),.005); 
def caps_cast():
    P={}
    p=Puppet('c_stal','tan',hair='slick',hc='#2a2220',beard='big',seed=1,brow=1.3,hands=('fist','relax')); p.R=V((.1,-.24,1.02)); P['st']=p
    p=Puppet('c_nap','pale',hair='short',hc='#3a2a1c',seed=2,collar='#e8e2d2'); g=p.head; B=mat('#15151a',rough=.8); IK(prism([(-.30,.35),(-.24,.40),(-.15,.52),(0,.58),(.15,.52),(.24,.40),(.30,.35),(.15,.335),(0,.33),(-.15,.335)],.16,B,g,(0,.0,.0),bevel=.03),.006); IK(tube([(-.29,-.085,.36),(-.15,-.09,.50),(0,-.09,.56),(.15,-.09,.50),(.29,-.085,.36)],.008,mat('#d9a92c',rough=.3,metal=.7),g),.002); IK(disc(.035,(.0,-.095,.45),mat('#b81f26',rough=.6),g,20),.004); p.L=V((-.04,-.17,1.02)); P['na']=p
    p=Puppet('c_cal','light',hair='short',hc='#8a5a2a',seed=3,kind='dress',brow=.9); leaves(p.head,.152); p.L=V((-.36,-.2,1.35)); p.eh[0]=V((-.9,.1,-.4)); P['ca']=p
    p=Puppet('c_drac','pale',hair='slick',hc='#15100e',beard='big',seed=4,brow=1.2); H=p.head; HM=mat('#15100e',rough=.6); [IK(loft([(-.12,.03,.07,2.2),(0,.045,.1,2.3),(.2,.04,.1,2.3),(.3,.02,.05,2)],HM,H,(s*.165,.04,.0)),.005) for s in(-1,1)]; IK(loft([(.34,.17,.165,2.2),(.40,.175,.17,2.2),(.46,.14,.14,2.1),(.50,.05,.05)],mat('#8a1a22',rough=.9),H),.006); IK(torus(.168,.018,(0,0,.355),mat('#e0d6c0',rough=.4),H),.003); IK(sph(.026,(0,-.175,.385),mat('#d9a92c',rough=.2,metal=.8),H),.003); P['dr']=p
    p=Puppet('c_ivan','tan',hair='slick',hc='#3a2a20',beard='mustache',seed=5,old=True,kind='dress',brow=1.3); beardmesh(p.head,p,'#4a3426',.2); H=p.head; IK(loft([(.325,.18,.175,2.2),(.40,.185,.18,2.2)],mat('#4b3a2b',tex='fur',rough=1,bump=.8),H),.006); IK(loft([(.40,.155,.15,2.1),(.47,.12,.12,2),(.53,.05,.05),(.55,.015,.015)],mat('#d9a227',rough=.3,metal=.8),H),.005); IK(sph(.02,(0,0,.57),mat('#b81f26',rough=.2),H),.003); [sph(.016,(.158*math.sin(a),-.153*math.cos(a),.43),mat(c,rough=.15,spec=.9),H) for a,c in((-.6,'#1c7a3a'),(0,'#b81f26'),(.6,'#1c4a9a'))]; P['iv']=p
    p=Puppet('c_nero','pale',hair='bald',hc='#a8602a',seed=6,kind='dress',fat=1.18,brow=.9); C=mat('#a8602a',rough=.8); r=random.Random(3); [IK(sph(.036,(p.front(.33,.0)*0+(-.135+.27*i/6),p.front(.35,abs(-.13+.26*i/6))-.0,.355+.02*(i%2)),C,p.head,seg=12),.003) for i in range(7)]; [IK(sph(.04,(-.13+.26*r.random(),-.11+.22*r.random(),.41),C,p.head,seg=12),.003) for i in range(12)]; [IK(sph(.032,(s*.15,-.05+.03*(i%2),.03+.05*i),C,p.head,seg=12),.003) for s in(-1,1) for i in range(6)]; [IK(sph(.03,(-.1+.2*i/5,p.front(.06,.05)-.0,.0+.012*abs(i-2.5)),C,p.head,seg=12),.003) for i in range(6)]; leaves(p.head,.158,.375); P['ne']=p
    for k,p in P.items(): p.look(0,0,.18,0,0,.5); p.face(smile=-.25); p.solve()
    out={k:group(p.root) for k,p in P.items()}
    K=mat('#050406',rough=.9)
    for i,k in enumerate(('q1','q2')):
        p=Puppet('c_sec','tan',hair='short',hat=(None,'fedora')[i],seed=8+i,line=.004,detail=False)
        def black(o):
            if o.type in('MESH','CURVE'):
                for j in range(len(o.data.materials)): o.data.materials[j]=K
            [black(q) for q in o.children]
        black(p.root); out[k]=group(p.root)
    return out
ORDER=['st','q1','na','ca','q2','dr','iv','q1','ne','st','q2','na','ca','q1','dr','iv','q2','ne','st','q1','na','CE','ca','q2','dr','iv']
SP=1.22; WIN=ORDER.index('CE')
@shot
def s_roul():
    sky('#120608',.35); s=bpy.context.scene; C=caps_cast(); row=empty((0,0,0)); FL=mat('#241014',tex='tiles_ch',rough=.12,tint='#5a3036',spec=.6); floor(30,9,FL,(0,1,0),.5); W=mat('#2c1216',tex='concrete',rough=.9,tint='#5c2a2e'); box((30,.2,6),(0,2.0,3),W,0,uv=.4); red=emat('#ff1c14',9).copy(); wht=emat('#ffe9d0',7).copy(); [box((30,.05,.06),(0,1.86,z),red,0) for z in(.22,3.35)]; [tube([(-15,1.7,z),(15,1.7,z)],.07,mat('#3a2024',rough=.4,metal=.6)) for z in(3.7,3.95)]
    GL=mat('#cfe6f2',rough=.04,alpha=.03,spec=1); MT=METAL('#4a4046',.35); gold=METAL('#c9a24a',.3)
    def capsule(x,k):
        g=empty((x,0,0),row); IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),wht if k[0]!='q' else red,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),wht if k[0]!='q' else red,g,seg=36); cyl(.505,2.12,(0,0,1.24),GL,g,seg=36); [IK(cyl(.03,2.1,(sx*.535,0,1.24),MT,g,seg=10),.006) for sx in(-1,1)]
        IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex='pl_'+('q' if k[0]=='q' else k.lower()),rough=.6,emit=.55,ecol='#000',etex='pl_'+('q' if k[0]=='q' else k.lower())),parent=g)
        return g
    winner=None
    for i,k in enumerate(ORDER):
        g=capsule(i*SP,k)
        if k=='CE': winner=HIM(sash=True,hands=('open','hold'),h=1.02); winner.root.parent=g; winner.root.location=(0,0,.17); st=sceptre(winner.body); 
        else: o=ginst(C[k],(0,0,.17),(0,0,0),1.02); o.parent=g
    LT=[light('AREA',(-1.6,-3.4,3.4),190,'#ffe8cc',1.2,(0,0,1.3)),light('AREA',(1.8,-3.2,2.0),70,'#ff6a4a',1.0,(0,0,1.3)),light('AREA',(0,-.2,4.4),90,'#ffd9b0',2.0,(0,0,1))]; E=[l.data.energy for l in LT]; RL=light('AREA',(0,-2.6,3.0),0,'#ff120a',1.4,(0,0,1.2)); KL=light('AREA',(-.7,-1.5,2.3),0,'#fff0d8',.35,(0,0,1.7))
    T1=3.45; x0=-1.6*SP; x1=-(WIN*SP)
    def pos(t): u=cl(t/T1); e=1-(1-u)**2.5; ov=.035*math.exp(-max(0,t-T1)*9)*math.sin(max(0,t-T1)*30); return x0+(x1-x0)*e+ov
    for f in range(-1,200): row.location.x=pos(f/FPS_); row.keyframe_insert('location',index=0,frame=f)
    try:
        for fc in row.animation_data.action.layers[0].strips[0].channelbags[0].fcurves: [setattr(kp,'interpolation','LINEAR') for kp in fc.keyframe_points]
    except Exception as e: print('fc',e)
    s.render.use_motion_blur=True; s.render.motion_blur_shutter=.55; c=Cam(33)
    def u(t,k):
        s.frame_set(int(round(t*FPS_))); s.render.use_motion_blur=t<T1+.1
        fk=[(3.52,.12),(3.60,.7),(3.68,.08),(3.76,.45),(3.82,.0),(4.14,.0),(4.17,1.5),(4.30,1.0)]; w=1
        if t>=3.52:
            for i,(a,b) in enumerate(fk):
                if t>=a: w=b if i<5 or i>=len(fk)-1 else mix(b,fk[i+1][1],cl((t-a)/(fk[i+1][0]-a)))
        for l,e in zip(LT,E): l.data.energy=e*w*(1+.05*math.sin(t*40)*(t<3.5))
        RL.data.energy=(1-min(1,w))*70*(.75+.25*math.sin(t*46)) if t<4.17 else 0; KL.data.energy=45*ss(t,4.2,4.7); wht.node_tree.nodes['EM'].inputs[1].default_value=7*w+.05; red.node_tree.nodes['EM'].inputs[1].default_value=9*(1+.8*(w<.3))
        a=ss(t,4.3,4.9); hx=.33; hz=.80+.22*a; winner.R=V((hx,-.26,hz)); r=ss(t,4.45,4.8)*(1-ss(t,6.0,6.4)); winner.L=V((-.27-.06*r,-.06-.2*r,.72+.85*r)); winner.eh=[V((-.9,.2,-.5)),V((.8,.3,-.4))]; winner.hr[0]=(0,0,-pi/2*r+ .0); wv=.22*math.sin((t-4.4)*11)*r; winner.L.x+=wv*.35; st.location=(hx+.0,-.295,hz+.10); st.scale=(.8,)*3; st.rotation_euler=(.04,.06,0)
        winner.live(t,(0,-.05+.05*a),.45-.2*a,yaw=-.1*(1-a),pitch=-.04*a,k=.6,anger=.4); winner.face(smile=-.3+1.0*ss(t,4.6,5.1))
        q=glide(cl(t/3.5)); z=ss(t,4.16,5.0); y=cl((t-5.0)/1.6); tk=.012*math.exp(-max(0,t-4.17)*6)*(t>4.17)
        p0=(.30-.30*q,-5.05+.35*q,1.62); p1=(.10,-2.75,1.66); p2=(-.05,-1.95,1.66); p=mix(mix(p0,p1,z),p2,y) if t>3.5 else p0; tg=mix((0,0,1.52),(0,0,1.60),z); tg=mix(tg,(.02,0,1.46),y) if t>5 else tg; c.look((p[0]+tk*math.sin(t*90),p[1],p[2]+tk*math.cos(t*77)),tg,-.012*math.sin(t*1.3))
    return u
FPS_=30
