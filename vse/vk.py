# Квартира-кит: ты в худи, телефон, кружка, принтер, холодильник, коридор, кухня, спальня, дверь-плита, пустые капсулы, семеро правителей
from dk import *
import dk,mk,tk,qk,ik,nk,pk,hk
rnd=random.Random
# ---------------------------------------------------------------- герои
def YOU(**k):
    a=dict(cloth='c_hd',sleeve='c_hds',skin='r1',hair='short',hc='#8a3c18',kind='uniform',leg='#5566a0',seed=404,brow=1.15,nose=1.12,fat=.95,headw=.97,eyeR=.059,hands=('relax','relax')); a.update(k); p=Puppet(**a); p.fk=a['fat']; p.hw=a['headw']; I=p.I
    curls(p,13,(.30,.38),.036,5); [I(sph(.034,(s*(p.hw*.152+.018),.012,.215),p.S,p.head,(.42,.95,1.25),14),.7) for s in(-1,1)]; ik.freckles(p); R_=rnd(6)
    for i in range(26): a=R_.uniform(1.9,4.4); z=R_.uniform(.20,.40); w_=.150*(1-max(0,z-.33)*2.2); I(sph(R_.uniform(.030,.042),(w_*math.sin(a),.012-.142*math.cos(a)*(1-max(0,z-.33)*2.2),z),p.HM,p.head,seg=10),.6)
    for i in range(9): a=i*.7; q=.075*(i%3)/2+.01; I(sph(.044,(q*math.cos(a)*1.3,.02+q*math.sin(a)*1.3,.405-.25*q),p.HM,p.head,seg=10),.6)
    H=mat('#d79c1e',tex='c_hds',rough=.95); h=I(torus(.115,.050,(0,.030,1.235),H,p.body,(.22,0,0),22),1); h.scale=(1.12,1.0,.95); I(loft([(-.20,.045,.030),(-.14,.105,.052),(-.04,.120,.060),(.03,.085,.045)],H,p.body,(0,.150,1.20),(-.12,0,0),seg=22),.9)
    W=mat('#f4efe2',rough=.8); [(I(tube([(s*.050,-.135,1.215),(s*.062,-.160,1.13),(s*.058,-.162,1.02)],.0062,W,p.body,smooth=True),.4),I(sph(.010,(s*.058,-.163,1.015),W,p.body,seg=8),.4)) for s in(-1,1)]
    for A,B,ft in p.legs:
        for j,m in enumerate(ft.data.materials):
            if m and m.name!='ink': ft.data.materials[j]=mat('#efe9dd',rough=1)
    return p
def side_(p,w=0): w=w or p.sh[1].x+.045; p.L=V((-w,-.04,.675)); p.R=V((w,-.04,.675)); p.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]
def RUL(k,**q):   # семеро; у каждого p.big — рост, p.gr — улыбка
    p={'MU':lambda:mk.AHM(sultan=True,**q),'AN':lambda:ik.ANN(**q),'NA':lambda:nk.NB(True,q.pop('tk',False),**q),'PA':lambda:pk.PV(**q),'TI':lambda:tk.TIM('king',**q),'DO':lambda:dk.DOM(**q),'QI':lambda:qk.EMP(True,**q)}[k](); p.key=k; side_(p)
    if k=='MU': p.root.scale=(1.10,)*3
    return p
ALL7=('NA','DO','PA','AN','TI','MU','QI')
def at(p,t,pt,hk=.62,k=.5,y0=0,x0=0,**q):   # смотреть в точку pt: часть — головой, часть — глазами
    s=p.root.scale.x; hp=V(p.root.location)+Matrix.Rotation(p.root.rotation_euler.z,3,'Z')@V((0,-.05,1.53*s+getattr(p,'sitz',0)*s)); d=Matrix.Rotation(-p.root.rotation_euler.z,3,'Z')@(V(pt)-hp); a=math.atan2(d.x,-d.y); e=math.atan2(d.z,math.hypot(d.x,d.y)); yw=max(-1.15,min(1.15,a*hk)); pt_=max(-.5,min(.5,-e*hk)); lx=max(-.95,min(.95,(a-yw)/.62)); ly=max(-.9,min(.9,(e+pt_)/.6))
    p.live(t,(lx+x0,ly+y0),k=k,yaw=yw+q.pop('yaw',0),pitch=pt_+q.pop('pitch',0),**q)
def reach(p,a=1,sp=.20,z=1.22,d=.46):   # руки тянутся вперёд
    w=p.sh[1].x+.045; L0,R0=V((-w,-.04,.675)),V((w,-.04,.675)); p.L=L0.lerp(V((-sp,-d,z)),a); p.R=R0.lerp(V((sp,-d,z-.06)),a); p.eh=[V((-1,.2,-.55)),V((1,.2,-.55))]
def step_(p,a=.5): p.stand(ly=-.20*a,ry=.16*a,lz=.0,rz=.05*a)
def mood(p,s):   # выражение: улыбка у Домициана и Мурада, остальные строгие
    if p.key=='DO': p.smile(s)
    elif p.key=='MU': p.grin(s)
def warp(p,x,y,yaw=0,z=0): p.root.location=(x,y,z); p.root.rotation_euler=(0,0,yaw)
# ---------------------------------------------------------------- вещи
class Phn:   # телефон: экран к -Y, верх +Z, центр в нуле
    def __init__(s,tex='ph_lock',par=None,loc=(0,0,0),rot=(0,0,0),e=2.2,sc=1,col='#16161c'):
        g=s.g=empty(loc,par,rot); g.scale=(sc,)*3; IK(box((.082,.011,.168),(0,0,0),mat(col,rough=.25,spec=.8),.006,parent=g,seg=4),.0028); s.m=emat('#ffffff',e,tex=tex).copy(); s.o=plane(.074,.156,(0,-.0062,0),s.m,parent=g); B=mat('#0a0a0e',rough=.2,spec=1); IK(box((.030,.006,.030),(-.018,.0075,.058),B,.005,parent=g),.0014); [IK(cyl(.0062,.004,(-.018+x,.0115,.058+z),METAL('#8a909c',.2),g,(pi/2,0,0),seg=12),.0008) for x,z in((-.007,.007),(.007,.007),(-.007,-.007))]; s.fl=sph(.0036,(-.011,.0112,.051),emat('#fffbe8',.01).copy(),g,seg=8)
    def tex(s,n): s.m.node_tree.nodes['TEX'].image=image(n)
    def e(s,k): s.m.node_tree.nodes['EM'].inputs[1].default_value=k
    def flash(s,k): s.fl.data.materials[0].node_tree.nodes['EM'].inputs[1].default_value=k
def mug(par=None,loc=(0,0,0),rot=(0,0,0),s=1):
    g=empty(loc,par,rot); g.scale=(s,)*3; M=mat(tex='mug_v',rough=.22,spec=.7); W=mat('#f0ebe0',rough=.22,spec=.7); IK(loft([(0,.040,.040),(.004,.046,.046),(.100,.047,.047)],M,g,seg=40,cap=False),.0032); IK(torus(.045,.0040,(0,0,.101),W,g,n=30),.0012); cyl(.041,.003,(0,0,.084),mat('#2a130a',rough=.08,spec=1),g,seg=30); cyl(.044,.004,(0,0,.003),W,g,seg=30); IK(tube([(.044,0,.082),(.078,0,.086),(.088,0,.052),(.074,0,.022),(.044,0,.020)],.0078,W,g,smooth=True),.0028); return g
def seven(k,scale=1.0): p=RUL(k); p.look(0,0,.15); p.solve(); return group(p.root)
def alarm_(loc,yaw=0,s=1): g=empty(loc,None,(0,0,yaw)); g.scale=(s,)*3; IK(box((.22,.10,.115),(0,0,.0575),mat('#1c1a20',rough=.35,spec=.6),.022,parent=g),.004); plane(.185,.086,(0,-.0512,.060),emat('#fff',3.2,tex='clk_v'),parent=g); return g
def lampT(loc,on=1,power=10,col='#ffc27a'): g=empty(loc); IK(cyl(.055,.015,(0,0,.008),mat('#2a2a34',rough=.4),g),.003); IK(cyl(.008,.20,(0,0,.11),METAL('#8a8a94'),g,seg=10),.002); IK(loft([(.17,.090,.090),(.175,.092,.092),(.31,.058,.058),(.312,.05,.05)],emat(col,1.5*on+.02),g,cap=False),.004); on and light('POINT',(0,0,.24),power,col,.05,parent=g); return g
def pic(tex,loc,yaw=0,w=.36,col='#c89a3e'): return frame(tex,w,w*1.238,loc,(0,0,yaw),col)
# ---------------------------------------------------------------- комнаты
def wallp(w,h,loc,yaw,up='v_hall',low='v_low',lh=.95,uv=.55,rail='#e6dccb'):   # стена лицом к -Y (до поворота): обои, панель, рейка, плинтус
    g=empty(loc,None,(0,0,yaw)); U=mat(tex=up,rough=.95,bump=.10); box((w,.08,h-lh),(0,.04,lh+(h-lh)/2),U,0,parent=g,uv=uv)
    if lh: box((w,.08,lh),(0,.04,lh/2),mat(tex=low,rough=.9),0,parent=g,uv=uv); R=mat(rail,rough=.6); IK(box((w,.05,.05),(0,-.015,lh),R,.008,parent=g),.004)
    IK(box((w,.045,.11),(0,-.012,.055),mat(rail,rough=.6),.008,parent=g),.004); return g
def hall(L=9,w=1.9,h=2.65,y0=-3.5,end='win',side=((-1,1.3),(1,2.9)),pics=True,low='v_low'):   # коридор вдоль Y
    y1=y0+L; ym=y0+L/2; floor(w,L,mat(tex='v_lam',rough=.35,spec=.5,bump=.12),(0,ym,0),.55); CEIL.append(box((w+.2,L+.2,.1),(0,ym,h+.05),mat('#cfcabb',rough=1),0))
    for s in(-1,1): wallp(L,h,(s*w/2,ym,0),-s*pi/2,low=low)
    for s,y in side: ddoor((s*(w/2-.005),y,0),-s*pi/2)
    if end=='win':
        wallp(w,h,(0,y1,0),0); plane(1.05,1.40,(0,y1-.018,1.62),emat('#fff',1.25,tex='v_win')); F=mat('#efe8da',rough=.6); [IK(box((.06,.07,1.46),(s*.54,y1-.03,1.62),F,.008),.005) for s in(-1,0,1)]; [IK(box((1.14,.07,.06),(0,y1-.03,1.62+q*.71),F,.008),.005) for q in(-1,1)]
    elif end: wallp(w,h,(0,y1,0),0)
    if pics: [pic(n,(s*(w/2-.03),y,1.62),-s*pi/2,.32) for n,s,y in(('me_nb',1,-1.6),('me_an',-1,-.5),('me_dg',1,.1),('me_tm',1,1.5),('me_mu',-1,3.0),('me_dm',1,4.4)) if y0+.4<y<y1-.4]
def ddoor(loc,yaw=0,col='#e9e2d4',open_=0,w=.82,h=2.05,dark=True):   # белая межкомнатная дверь, петля слева; возвращает створку
    g=empty(loc,None,(0,0,yaw)); F=mat(col,rough=.55); [IK(box((.09,.07,h+.09),(s*(w/2+.045),-.02,h/2+.04),F,.01,parent=g),.006) for s in(-1,1)]; IK(box((w+.18,.07,.09),(0,-.02,h+.045),F,.01,parent=g),.006); dark and plane(w,h,(0,-.004,h/2),mat('#050509',rough=1),parent=g); p=empty((-w/2,-.02,0),g,(0,0,open_)); M=mat('#d6cfc0',rough=.5); IK(box((w,.04,h),(w/2,0,h/2),M,.006,parent=p),.006); [IK(box((w-.26,.014,hh),(w/2,-.022,z),mat('#c6beae',rough=.5),.01,parent=p),.004) for z,hh in((.52,.70),(1.45,.86))]; K=METAL('#c8a24a',.25); IK(sph(.030,(w-.08,-.06,1.0),K,p,seg=14),.004); return p
def pend(x,y,z,col='#c8402c',power=60,c='#ffb765',cord=1.0): return bulb((x,y,z),1,power,cord,c,None,col,.045)
def fridge(loc,yaw=0):
    g=empty(loc,None,(0,0,yaw)); M=mat('#dfe6ea',rough=.28,spec=.6); IK(box((.72,.66,1.24),(0,0,.66),M,.035,parent=g),.010); IK(box((.72,.66,.56),(0,0,1.60),M,.035,parent=g),.010); S=METAL('#8a919c',.25); [IK(box((.028,.045,l),(-.29,-.36,z),S,.010,parent=g),.004) for z,l in((1.00,.44),(1.55,.28))]; plane(.20,.25,(.10,-.336,1.02),mat(tex='me_pv',rough=.8),(0,.06,0),g); plane(.17,.21,(-.05,-.336,1.62),mat(tex='me_dg',rough=.8),(0,-.08,0),g); [IK(sph(.017,(x,-.340,z),mat(c,rough=.3),g,(1,.5,1),10),.002) for x,z,c in((.10,1.15,'#d8302a'),(-.05,1.74,'#2a78d8'),(.22,1.60,'#f0c02c'))]; return g
def kitch(k=1):   # кухня: плитка, окно, шкафчики, плита с чайником, холодильник, лампа над столом
    w,d,h=3.7,3.6,2.65; floor(w,6,mat(tex='tiles_ch',rough=.22,spec=.5,tint='#d8c8b0'),(0,-.6,0),.42); T_=mat(tex='v_kit',rough=.45,spec=.4,bump=.15); y=1.65; box((w,.1,h),(0,y+.05,h/2),T_,0,uv=.55); [box((.1,6,h),(s*(w/2+.05),-.6,h/2),mat(tex='v_hall',rough=.95),0,uv=.55) for s in(-1,1)]; CEIL.append(box((w+.2,6.2,.1),(0,-.6,h+.05),mat('#cfc4ae',rough=1),0))
    C=mat('#3f7f78',rough=.5); W=mat(tex='v_lam',rough=.35); x0,x1=-1.80,.72; IK(box((x1-x0,.58,.80),((x0+x1)/2,y-.29,.46),C,.012),.008); IK(box((x1-x0+.02,.62,.05),((x0+x1)/2,y-.31,.885),W,.01),.007)
    for i in range(4): xx=x0+.315+i*.63; IK(box((.56,.02,.62),(xx,y-.585,.46),mat('#4a9088',rough=.5),.012),.005); IK(sph(.017,(xx+.20,y-.61,.70),METAL('#d8b050',.25),seg=10),.003)
    for i in range(2): xx=(-1.48,.36)[i]; IK(box((.62,.34,.66),(xx,y-.17,1.95),C,.012),.008); IK(box((.54,.02,.58),(xx,y-.35,1.95),mat('#4a9088',rough=.5),.012),.005)
    plane(1.05,1.0,(-.56,y-.012,1.72),emat('#fff',1.0,tex='v_win')); F=mat('#efe8da',rough=.6); [IK(box((.06,.07,1.08),(-.56+s*.53,y-.03,1.72),F,.008),.005) for s in(-1,0,1)]; [IK(box((1.14,.09,.06),(-.56,y-.03,1.72+q*.52),F,.008),.005) for q in(-1,1)]
    g=empty((-1.42,y-.32,.915)); K=mat('#c8322a',rough=.25,spec=.7); IK(loft(srings([(0,.105,.105),(.02,.115,.115),(.10,.095,.095),(.16,.050,.050),(.165,.02,.02)],3),K,g),.005); IK(sph(.016,(0,0,.178),mat('#1a1518'),g,seg=10),.003); IK(tube([(.09,0,.07),(.15,0,.10),(.17,0,.16)],.014,K,g,smooth=True),.004); IK(tube([(-.08,0,.14),(-.06,0,.25),(.06,0,.25),(.08,0,.14)],.009,mat('#1a1518'),g,smooth=True),.003)
    fridge((1.36,1.22,0),-.06)
def rtable(loc=(0,0,0),r=.42,h=.74): g=empty(loc); IK(cyl(r,.035,(0,0,h),mat(tex='v_lam',rough=.35),g,seg=40,bev=.006),.006); IK(cyl(.035,h,(0,0,h/2),mat('#2a2a30',rough=.4),g,seg=16),.005); IK(cyl(.22,.03,(0,0,.015),mat('#2a2a30',rough=.4),g,seg=28),.005); return g
def stool(loc,h=.45): g=empty(loc); IK(cyl(.17,.05,(0,0,h),mat('#c8402c',rough=.7),g,seg=28,bev=.012),.006); [IK(tube([(.12*math.cos(a),.12*math.sin(a),h),(.17*math.cos(a),.17*math.sin(a),0)],.014,mat('#d8d2c6',rough=.4),g),.004) for a in(.8,2.4,3.9,5.5)]; return g
def ward(loc,yaw=0,op=.34): 
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='wood_dark',rough=.55,tint='#8a6a50'); w,d,h=1.10,.56,2.20; box((.04,d,h),(-w/2,0,h/2),W,0,parent=g); box((.04,d,h),(w/2,0,h/2),W,0,parent=g); IK(box((w+.08,d+.06,.06),(0,0,h),W,.01,parent=g),.006); box((w,.04,h),(0,d/2,h/2),mat('#08070b',rough=1),0,parent=g); IK(box((w+.04,d,.10),(0,0,.05),W,.01,parent=g),.006); P=[]
    for s in(-1,1): p=empty((s*w/2,-d/2,0),g,(0,0,-s*op*(1 if s<0 else .25))); IK(box((w/2-.01,.035,h-.14),(-s*(w/4),0,h/2+.03),W,.008,parent=p),.006); IK(sph(.020,(-s*(w/2-.08),-.035,1.05),METAL('#d8b050',.25),p,seg=10),.003); P.append(p)
    return g,P
def bedr(ice=False,k=1,win=(-.62,1.62),wd=True):   # спальня; ice — всё во льду
    w,h=3.9,2.65; y=1.9; IM=lambda t,g=.30:icemat(t,g,.6)
    floor(w,6.2,IM('ice_f',.12) if ice else mat(tex='v_lam',rough=.4,bump=.12),(0,-.9,0),.5); U=IM('ice_b',.22) if ice else mat(tex='v_bed',rough=.95); box((w,.1,h),(0,y+.05,h/2),U,0,uv=.55); [box((.1,6.2,h),(s*(w/2+.05),-.9,h/2),U,0,uv=.55) for s in(-1,1)]; CEIL.append(box((w+.2,6.4,.1),(0,-.9,h+.05),mat('#b9c2d6' if not ice else '#6a9ac8',rough=1),0))
    x,z=win; plane(1.05,1.25,(x,y-.012,z),emat('#fff',1.1,tex='v_win')); F=mat('#efe8da',rough=.6); [IK(box((.06,.07,1.32),(x+s*.53,y-.03,z),F,.008),.005) for s in(-1,0,1)]; [IK(box((1.14,.10,.06),(x,y-.03,z+q*.64),F,.008),.005) for q in(-1,1)]
    if ice: [IK(loft([(0,r,r),(-L*.4,r*.7,r*.7),(-L,r*.05,r*.05)],IM('ice_s',.5),None,(xx,yy,h),seg=10),.003) for xx,yy,L,r in((rnd(i).uniform(-1.8,1.8),rnd(i+50).uniform(.6,1.8),rnd(i+90).uniform(.15,.62),rnd(i).uniform(.03,.06)) for i in range(26))]
def bed2(loc=(0,0,0),yaw=0,ice=False,w=1.3):   # кровать, изголовье у +Y
    g=empty(loc,None,(0,0,yaw)); W=icemat('ice_s',.30,.6) if ice else mat(tex='wood_dark',rough=.5,tint='#9a7a5c'); IK(box((w+.10,2.0,.24),(0,0,.24),W,.02,parent=g),.008); IK(box((w,1.94,.20),(0,0,.44),mat('#e6e2da',rough=1) if not ice else icemat('ice_f',.3,.6),.06,parent=g),.008); IK(box((w+.12,.08,.72),(0,1.02,.62),W,.03,parent=g),.010); return g
def quilt(w,l,loc,par=None,c='c_q',amp=.03,bump=None,seed=0,col='#3f6fb0'): o=blanket(w,l,loc,'v_quilt',amp=amp,seed=seed,bump=bump); IK(o,.008); par and setattr(o,'parent',par); return o
def pillw(loc,w=.62,yaw=0,par=None,c='#f2eee6',tilt=.5): g=empty(loc,par,(tilt,0,yaw)); IK(loft(srings([(-.075,.05,.03),(-.05,w*.42,.15),(0,w*.50,.20),(.05,w*.42,.15),(.075,.05,.03)],4),mat(c,rough=1),g,seg=28),.007); return g
def nstand(loc): IK(box((.42,.36,.48),(loc[0],loc[1],.24),mat(tex='wood_dark',rough=.5,tint='#9a7a5c'),.012),.007); IK(box((.36,.02,.18),(loc[0],loc[1]-.185,.34),mat(tex='wood_dark',rough=.5,tint='#b8947a'),.008),.004)
def frontd(slab=True,y=1.2,w=2.3):   # прихожая: вместо двери нефритовая плита, вешалка, коврик, ботинки
    h=2.65; floor(w,6,mat(tex='v_lam',rough=.35,bump=.12),(0,y-3,0),.55); wallp(w,h,(0,y,0),0); [wallp(6,h,(s*w/2,y-3,0),-s*pi/2) for s in(-1,1)]; CEIL.append(box((w+.2,6.2,.1),(0,y-3,h+.05),mat('#cfcabb',rough=1),0)); F=mat('#efe8da',rough=.55); [IK(box((.12,.12,2.18),(s*.51,y-.04,1.09),F,.012),.007) for s in(-1,1)]; IK(box((1.14,.12,.12),(0,y-.04,2.16),F,.012),.007)
    S=mat(tex='jdoor',rough=.18,spec=.9,bump=.35,emit=.10,etex='jdoor',ecol='#58e6a0'); J=empty((0,y-.05,1.05)); IK(box((.90,.14,2.09),(0,.02,0),mat('#163a2c',rough=.2,spec=.8),.02,parent=J),.010); plane(.86,2.05,(0,-.0515,0),S,parent=J); o=plane(.9,.48,(0,y-.62,.012),mat(tex='mat_v',rough=1),(-pi/2,0,0)); return J
def hooks(x,y,z=1.72,yaw=0): g=empty((x,y,z),None,(0,0,yaw)); IK(box((.62,.03,.10),(0,0,0),mat(tex='wood_dark',rough=.6),.01,parent=g),.005); [IK(tube([(q,-.01,0),(q,-.06,-.02),(q,-.07,.03)],.007,METAL('#d8b050',.25),g,smooth=True),.003) for q in(-.2,0,.2)]; M=mat('#a8402c',tex='c_ion',rough=.95,tint='#c86a4a'); IK(loft(srings([(-.95,.20,.07),(-.5,.19,.08),(-.08,.13,.06),(0,.03,.03)],3),M,g,(-.2,-.08,0),seg=20),.008); IK(tube([(.2,-.05,-.02),(.17,-.07,-.25),(.24,-.07,-.55)],.030,mat('#3a78a8',rough=1),g,smooth=True),.005); return g
class Printer:   # u(k): лист выезжает 0..1
    def __init__(s,loc,yaw=0,tex='ord_v'):
        g=s.g=empty(loc,None,(0,0,yaw)); W=mat('#dfe2e8',rough=.4,spec=.5); K=mat('#22242c',rough=.4); IK(box((.52,.40,.17),(0,0,.105),W,.022,parent=g),.007); IK(box((.46,.32,.06),(0,.03,.215),K,.012,parent=g),.005); IK(box((.40,.05,.030),(0,-.195,.088),K,.004,parent=g),.003); s.tr=IK(box((.36,.26,.012),(0,-.32,.045),K,.004,parent=g,rot=(.10,0,0)),.004); s.led=sph(.011,(.19,-.203,.150),emat('#50ff80',6).copy(),g,(1,.5,1),8); plane(.09,.034,(-.16,-.2015,.150),emat('#8fe0ff',2),parent=g); IK(box((.30,.012,.26),(0,.19,.33),W,.006,parent=g,rot=(-.25,0,0)),.005); s.sh=[sheetp('ord_v' if i==2 else 'pr_blank',.30,(0,0,0),0,g) for i in range(1)]; s.p=s.sh[0]; s.p.data.materials[0]=mat(tex=tex,rough=.9); s.l=light('AREA',(0,-.22,.10),0,'#cfe6ff',.25,None,parent=g); s.l.rotation_euler=(-pi*.42,0,0)
    def u(s,k): s.p.location=(0,-.02-.40*k,.075-.022*k); s.p.rotation_euler=(-pi/2+.05,0,0)
# ---------------------------------------------------------------- пустые капсулы
def jag(r,z0,h,up,m,par,seed=1,n=40):   # кольцо стекла с рваным краем
    R=rnd(seed); vs=[];fs=[]; 
    for i in range(n): a=2*pi*i/n; e=h*(R.uniform(.15,1) if i%2 else R.uniform(.05,.5)); vs+=[(r*math.sin(a),-r*math.cos(a),z0),(r*math.sin(a),-r*math.cos(a),z0+(e if up else -e))]
    for i in range(n): a,b=i*2,((i+1)%n)*2; fs.append((a,b,b+1,a+1) if up else (b,a,a+1,b+1))
    return obj('jag',mesh(vs,fs),m,par)
def capE(x,par,plate='pl_out',broken=True,red=None,MT=None,seed=1):   # капсула без жильца: разбитое стекло, осколки
    MT=MT or METAL('#4a4046',.35); red=red or emat('#ff1c14',9); GL=mat('#cfe6f2',rough=.04,alpha=.16,spec=1); g=empty((x,0,0),par); IK(cyl(.56,.16,(0,0,.08),MT,g,bev=.03,seg=36),.012); cyl(.50,.03,(0,0,.17),red,g,seg=36); IK(cyl(.56,.22,(0,0,2.42),MT,g,bev=.05,seg=36),.012); cyl(.44,.03,(0,0,2.30),red,g,seg=36); [IK(cyl(.03,2.1,(s*.535,0,1.24),MT,g,seg=10),.006) for s in(-1,1)]
    if broken: IK(jag(.505,.18,.75,True,GL,g,seed),.004); IK(jag(.505,2.30,.55,False,GL,g,seed+5),.004); R=rnd(seed); S=mat('#dff2fa',rough=.05,alpha=.5,spec=1); [IK(prism([(-.05*q,-.03*q),(.05*q,-.01*q),(.0,.06*q)],.008,S,g,(R.uniform(-.6,.6),R.uniform(-1.1,-.5),.012),(pi/2,0,R.uniform(0,6))),.003) for q in(1,1.4,.8,1.2,.7,1.5)]
    else: cyl(.505,2.12,(0,0,1.24),mat('#cfe6f2',rough=.04,alpha=.03,spec=1),g,seg=36)
    IK(box((1.06,.05,.235),(0,-.56,2.74),MT,.01,parent=g),.008); plane(1.02,.215,(0,-.59,2.74),mat(tex=plate,rough=.6,emit=.55,ecol='#000',etex=plate),parent=g); return g
