from puppet import *
import json
def IK(o,k=.004): return ink(o,k)
METAL=lambda c='#8d8f92',r=.35: mat(c,rough=r,metal=.85)
LET='1234567890-qwertyuiopasdfghjkl;zxcvbnm,.e?!'
class Typewriter:
    def __init__(s,loc=(0,0,0),yaw=0,color='#4d6f5e',paper='pap_blank',parent=None,lite=False,ph=.20,pw=.2):
        s.root=g=empty(loc,parent,(0,0,yaw)); B=mat(color,tex='paint_tw',rough=.38,bump=.05,tint=color,spec=.5); blk=mat('#141213',rough=.45); s.keys=[]
        IK(prism([(-.165,.012),(-.165,.045),(-.03,.082),(-.005,.128),(.10,.142),(.165,.10),(.165,.012)],.36,B,g,(0,0,0),(0,0,pi/2),bevel=.012))
        for x in(-.14,.14):
            for y in(-.13,.13): cyl(.014,.014,(x,y,.007),blk,g)
        # корзина рычагов
        cyl(.082,.012,(0,-.012,.118),blk,g,(.38,0,0)); 
        if not lite:
            for i in range(21): 
                a=pi*(i/20); tube([(.074*math.cos(a),-.012-.058*math.sin(a)*.9,.121-.012*math.sin(a)),(.022*math.cos(a),.006-.012*math.sin(a),.127)],.0017,METAL(),g)
        for x in(-.1,.1): IK(cyl(.036,.012,(x,.055,.142),METAL('#5b5c60'),g,(.12,0,0)),.003); cyl(.026,.016,(x,.055,.145),mat('#7c1a1e',rough=.6),g,(.12,0,0))
        IK(box((.12,.006,.022),(0,-.0235,.098),mat('#d8c89a',rough=.5),.002,(-1.05+pi/2-.5,0,0),g),.002)
        # клавиши
        kt=mat('#efe6cf',tex='keys',rough=.35); ring=METAL('#b9b2a2',.3)
        for r in range(4):
            for c in range(11):
                i=r*11+c; x=(c-5)*.0285+(r-1.5)*.007; y=-.147+(3-r)*.0295; z=.062+(3-r)*.0135
                k=empty((x,y,z),g); s.keys.append(k); cyl(.0035,.03,(0,0,-.012),METAL(),k,seg=8)
                cap=cyl(.0118,.007,(0,0,.004),ring,k,seg=16); IK(cap,.0022)
                q=.0098; me=mesh([(q*math.cos(2*pi*j/14),q*math.sin(2*pi*j/14),0) for j in range(14)],[tuple(range(14))],[[((c%11+.5+.42*math.cos(2*pi*j/14))/11,1-(r+.5-.42*math.sin(2*pi*j/14))/4) for j in range(14)]]); obj('kc',me,kt,k,(0,0,.0082))
        s.space=IK(box((.17,.017,.01),(0,-.17,.05),mat('#26211f',rough=.4),.004,parent=g),.0025)
        # каретка
        s.car=c=empty((0,0,0),g); IK(cyl(.0235,.36,(0,.075,.172),mat('#19181a',rough=.6),c,(0,pi/2,0)),.003)
        for x in(-.198,.198): IK(cyl(.021,.03,(x,.075,.172),blk,c,(0,pi/2,0),bev=.005),.003)
        IK(box((.37,.05,.016),(0,.098,.143),METAL('#6d6f73'),.004,parent=c),.003); tube([(-.18,.05,.17),(-.21,.0,.176),(-.215,-.03,.18)],.004,METAL('#c9c9c9',.2),c)
        tube([(-.15,.045,.19),(.15,.045,.19)],.0022,METAL('#d8d8d8',.2),c)
        s.pap=None
        if paper: s.setpaper(paper,ph,pw)
        s.bar=empty((0,.004,.122),g); IK(box((.004,.004,.056),(0,0,.028),METAL(),.001,parent=s.bar),.0015); box((.007,.012,.01),(0,.002,.056),METAL('#c9c9c9'),.001,parent=s.bar); s.bar.rotation_euler=(1.45,0,0)
    def setpaper(s,tex,ph=.2,pw=.2):
        n=10; vs=[];fs=[];us=[]
        for j in range(n+1):
            u=j/n; a=-1.35+min(1,u*2.2)*1.35; 
            if u<.2: y=.075-.0245*math.cos((u/.2)*1.2-.5); z=.172+.0245*math.sin((u/.2)*1.2-.5)
            else: k=(u-.2)/.8; y=.075-.0245*math.cos(.7)+k*ph*.32; z=.172+.0245*math.sin(.7)+k*ph*.94
            for x in(-pw/2,pw/2): vs.append((x,y,z))
        for j in range(n): a=j*2; fs.append((a,a+1,a+3,a+2)); us.append(((0,j/n),(1,j/n),(1,(j+1)/n),(0,(j+1)/n)))
        s.pm=mat('#e6dfca',tex=tex,rough=.9,name='paper_tw'); s.pap=obj('pap',mesh(vs,fs,us),s.pm,s.car); return s.pap
    def press(s,i,k): s.keys[i].location.z=.062+(3-i//11)*.0135-.009*k
    def strike(s,k): s.bar.rotation_euler=(1.45-1.62*k,0,0)
def swap(m,tex): m.node_tree.nodes['TEX'].image=image(tex)
def room(wall='wall_flat',w=4.4,d=4,h=2.7,win=0,wtex='win_night',we=1.2,floorm='parquet',ceil=True,side=True,uv=.5,trim=True,wc='#d9d2c2'):
    W=mat(tex=wall,rough=.95,bump=.12); floor(w,d,mat(tex=floorm,rough=.45,bump=.15),(0,0,0),.55); g={}
    if win is None: box((w,.1,h),(0,d/2+.05,h/2),W,0,uv=uv)
    else:
        ww,wh,wz=1.15,1.25,1.5; x0=win-ww/2;x1=win+ww/2
        for a,b,c,e in((-w/2,x0,0,h),(x1,w/2,0,h),(x0,x1,0,wz-wh/2),(x0,x1,wz+wh/2,h)): 
            me=mesh([(a,0,c),(b,0,c),(b,0,e),(a,0,e)],[(0,1,2,3)],[[(p*uv+.5,q*uv+.5) for p,q in((a,c),(b,c),(b,e),(a,e))]]); obj('w',me,W,None,(0,d/2,0))
        plane(ww+.3,wh+.3,(win,d/2+.22,wz),emat('#ffffff',we,tex=wtex)); F=mat(wc,rough=.6)
        for s in(-1,1): box((.07,.14,wh+.1),(win+s*ww/2,d/2,wz),F,.01); box((ww+.1,.14,.07),(win,d/2,wz+s*wh/2),F,.01)
        box((.05,.08,wh),(win,d/2,wz),F,.008); box((ww,.08,.045),(win,d/2,wz+.22),F,.008); box((ww+.26,.3,.045),(win,d/2-.08,wz-wh/2-.03),F,.01)
    if side:
        for s in(-1,1): box((.1,d,h),(s*(w/2+.05),0,h/2),W,0,uv=uv)
    if ceil: box((w+.2,d+.2,.1),(0,0,h+.05),mat(tex='plaster',rough=1,tint='#b8ad98'),0,uv=.4)
    if trim: box((w,.03,.1),(0,d/2-.015,.05),mat('#4d3a28',rough=.6),.006); box((w,.05,.05),(0,d/2-.02,h-.03),mat('#c0b294',rough=.8),.01)
    return g
def curtain(x,y,z,w,h,tex='#6d4a3a',side=1,k=1):
    n=40; vs=[];fs=[];us=[]
    for j in(0,1):
        for i in range(n+1): u=i/n; vs.append((x+side*u*w,y+.035*math.sin(u*w*46)*(1 if j else .7),z-h/2+h*j))
    for i in range(n): fs.append((i,i+1,i+n+2,i+n+1)); us.append(((i/n,0),((i+1)/n,0),((i+1)/n,1),(i/n,1)))
    return obj('cur',mesh(vs,fs,us),mat(tex,rough=.95) if tex.startswith('#') else mat(tex=tex,rough=.95))
def desk(loc=(0,0,0),w=1.25,d=.62,h=.72,tex='wood_desk',parent=None):
    g=empty(loc,parent); M=mat(tex=tex,rough=.45,bump=.12); IK(box((w,d,.04),(0,0,h-.02),M,.008,parent=g,uv=.9)); 
    IK(box((w-.12,.03,.12),(0,d/2-.06,h-.1),M,.006,parent=g))
    for x in(-1,1):
        for y in(-1,1): IK(box((.055,.055,h-.04),(x*(w/2-.06),y*(d/2-.06),(h-.04)/2),M,.008,parent=g))
    return g
def bulb(loc,on=1,power=26,cord=.6,color='#ffb765',parent=None,shade=None,r=.034):
    p=empty(loc,parent); tube([(0,0,0),(0,0,-cord)],.0045,mat('#16110e'),p); cyl(.019,.05,(0,0,-cord-.02),mat('#2a2320',rough=.5),p,bev=.006)
    em=emat(color,14*on+.001) if on else mat('#b8b0a0',rough=.1,spec=.8); s=sph(r,(0,0,-cord-.078),em,p,(1,1,1.18)); L=None
    if on: s.visible_shadow=False; L=light('POINT',(0,0,-cord-.08),power*on,color,.04,parent=p)
    if shade: IK(loft([(-.10,.17,.17),(-.095,.172,.172),(0,.05,.05),(.004,.02,.02)],mat(shade,rough=.6),p,(0,0,-cord+.02)))
    return p,L
def chair(loc,yaw=0,col='wood_dark'):
    g=empty(loc,None,(0,0,yaw)); M=mat(tex=col,rough=.5); IK(box((.42,.42,.035),(0,0,.44),M,.008,parent=g))
    for x in(-1,1):
        for y in(-1,1): IK(box((.036,.036,.44 if y<0 else .92),(x*.18,y*.18,.22 if y<0 else .46),M,.006,parent=g))
    for z in(.62,.74,.86): IK(box((.34,.022,.05),(0,.18,z),M,.006,parent=g))
    return g
def bed(loc,yaw=0,w=1.35):
    g=empty(loc,None,(0,0,yaw)); M=mat(tex='wood_dark',rough=.5); IK(box((w+.08,2,.22),(0,0,.24),M,.01,parent=g)); IK(box((w,1.92,.18),(0,0,.42),mat('#bdb29c',rough=1),.05,parent=g)); IK(box((w+.1,.06,1.0),(0,1.0,.5),M,.015,parent=g)); return g
def blanket(w,l,loc,tex,rot=(0,0,0),amp=.02,seed=0,bump=None):
    n=36; vs=[];fs=[];us=[]
    for j in range(n+1):
        for i in range(n+1):
            x=(i/n-.5)*w;y=(j/n-.5)*l; z=amp*(nz(x*3+seed,y*3)+.6*nz(x*7,y*6+seed))+(bump(x,y) if bump else 0); vs.append((x,y,z))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1)); us.append(((i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)))
    return obj('bl',mesh(vs,fs,us),mat(tex=tex,rough=1,bump=.3),None,loc,rot)
def tv(loc,yaw=0,tex='tv_him',k=2.4,parent=None):
    g=empty(loc,parent,(0,0,yaw)); M=mat(tex='wood_dark',rough=.4); IK(box((.62,.42,.48),(0,0,.24),M,.02,parent=g)); IK(box((.44,.03,.38),(-.065,-.205,.25),mat('#1a1817',rough=.3),.05,parent=g)); s=plane(.39,.32,(-.065,-.224,.25),emat('#ffffff',k,tex=tex),parent=g); 
    for z in(.36,.27): IK(cyl(.024,.03,(.235,-.215,z),METAL('#c9c2ae'),g,(pi/2,0,0),bev=.005),.003)
    for i in range(6): box((.09,.006,.006),(.235,-.212,.08+i*.018),mat('#0d0b0a'),0,parent=g)
    for s2 in(-1,1): tube([(0,.05,.48),(s2*.2,.05,.82)],.004,METAL('#c9c9c9'),g)
    return g,s
def radiator(loc,n=9,col='#b8b2a2'):
    g=empty(loc); M=mat(col,rough=.5)
    for i in range(n): IK(box((.055,.1,.52),((i-(n-1)/2)*.068,0,.36),M,.022,parent=g))
    cyl(.018,.068*n+.1,(0,0,.14),M,g,(0,pi/2,0)); return g
def frame(tex,w,h,loc,rot=(0,0,0),col='#b08a3c',parent=None,k=0):
    g=empty(loc,parent,rot); plane(w,h,(0,0,0),mat(tex=tex,rough=.6) if not k else emat('#fff',k,tex=tex),parent=g); M=mat(col,rough=.45,metal=.35,bump=0)
    for s in(-1,1): IK(box((.05,.04,h+.09),(s*(w/2+.02),0,0),M,.012,parent=g)); IK(box((w+.09,.04,.05),(0,0,s*(h/2+.02)),M,.012,parent=g))
    return g
def phone(loc,yaw=0,col='#1b191a',parent=None,s=1):
    g=empty(loc,parent,(0,0,yaw)); g.scale=(s,)*3; M=mat(col,rough=.25,spec=.6); IK(loft([(0,.10,.085,4),(.012,.105,.09,4),(.05,.085,.07,3.4,0,.01),(.075,.05,.04,3,0,.022),(.08,.045,.035,3,0,.022)],M,g)); d=empty((0,-.045,.048),g,(.62,0,0)); IK(cyl(.044,.008,(0,0,0),METAL('#c9c2b2',.4),d,bev=.002),.002)
    for i in range(10): a=.6+i*.52; cyl(.0068,.009,(.031*math.cos(a),.031*math.sin(a),.001),mat('#0c0b0b'),d,seg=12)
    h=empty((0,.02,.1),g); IK(tube([(-.10,0,0),(-.07,0,.022),(0,0,.03),(.07,0,.022),(.10,0,0)],.013,M,h,smooth=True),.003)
    for x in(-1,1): IK(cyl(.027,.03,(x*.10,0,-.008),M,h,(0,x*.25,0),bev=.007),.003)
    return g,h
def coil(a,b,n=12,r=.012,m=None,parent=None):
    pts=[]; A,B=V(a),V(b)
    for i in range(n*8+1): u=i/(n*8); p=A+(B-A)*u; t=u*n*2*pi; pts.append((p.x+r*math.cos(t),p.y+r*math.sin(t),p.z-.05*math.sin(u*pi)))
    return tube(pts,.0028,m or mat('#1b191a',rough=.4),parent)
def block(tex,w,h,d,loc,yaw=0,e=1.6,nx=1,roof=True,ek=1):
    g=empty(loc,None,(0,0,yaw)); M=mat(tex=tex,rough=1,emit=e,ecol='#000000',etex=tex+'_e',bump=.05,scale=(nx,1)) if e else mat(tex=tex,rough=1,scale=(nx,1))
    box((w,d,h),(0,0,h/2),M,0,parent=g,fit=True)
    if roof: box((w+.3,d+.3,.5),(0,0,h+.1),mat('#cfd6de',rough=1),.12,parent=g)
    return g
def pole(loc,on=1,h=5,yaw=0,power=160,arm=1.0,color='#ffb25a'):
    g=empty(loc,None,(0,0,yaw)); M=mat('#3c3f42',rough=.7); cyl(.07,h,(0,0,h/2),M,g,r2=.045,seg=12); tube([(0,0,h-.05),(arm*.5,0,h+.25),(arm,0,h+.22)],.035,M,g); box((.42,.16,.09),(arm+.05,0,h+.18),M,.03,parent=g); 
    if on: box((.32,.12,.03),(arm+.05,0,h+.125),emat(color,18),0,parent=g); light('SPOT',(arm+.05,0,h+.08),power,color,.12,None,118,.9,parent=g)
    return g
def snowfloor(w,d,amp=.06,loc=(0,0,0),n=60,paths=()):
    vs=[];fs=[];us=[]
    for j in range(n+1):
        for i in range(n+1):
            x=(i/n-.5)*w;y=(j/n-.5)*d; z=amp*(nz(x*.7,y*.7)+.5*nz(x*2.3+9,y*2.1)); 
            for px,pw,pd in paths: z-=pd*math.exp(-((x-px)/pw)**2)
            vs.append((x,y,z))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1)); us.append([(p[0]*w*.25,p[1]*d*.25) for p in((i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n))])
    return obj('snow',mesh(vs,fs,us),mat(tex='snow',rough=.85,bump=.4),None,loc)
def car(loc=(0,0,0),yaw=0,col='#0c0c0f',lights=1,snow=True,power=300):
    # перед = -Y
    g=empty(loc,None,(0,0,yaw)); P=mat(col,rough=.22,spec=.7); G=mat('#0a0e14',rough=.08,spec=.9); ch=METAL('#b9bcc0',.25)
    IK(prism([(-2.05,.32),(-2.08,.62),(-1.95,.76),(-.95,.86),(1.25,.88),(1.95,.82),(2.05,.6),(2.0,.32)],1.6,P,g,(0,0,0),(0,0,pi/2),bevel=.05),.012)
    IK(prism([(-.98,.84),(-.42,1.36),(.95,1.38),(1.42,.86)],1.42,P,g,(0,0,0),(0,0,pi/2),bevel=.05),.012)
    for s in(-1,1): prism([(-.84,.9),(-.4,1.29),(.18,1.31),(.18,.9)],.012,G,g,(s*.712,0,0),(0,0,pi/2)); prism([(.25,.9),(.25,1.31),(.86,1.31),(1.2,.9)],.012,G,g,(s*.712,0,0),(0,0,pi/2))
    a=math.atan2(.52,.56); box((1.24,.012,.66),(0,-.725,1.10),G,.004,(-(pi/2-a),0,0),g)
    for s in(-1,1):
        for y in(-1.3,1.3): IK(cyl(.31,.2,(s*.74,y,.31),mat('#121112',rough=.8),g,(0,pi/2,0),bev=.04),.008); cyl(.17,.21,(s*.745,y,.31),ch,g,(0,pi/2,0))
    box((1.56,.08,.1),(0,-2.1,.42),ch,.02,parent=g); box((.9,.03,.14),(0,-2.075,.62),mat('#16171a',rough=.4),.01,parent=g)
    for s in(-1,1):
        cyl(.105,.05,(s*.6,-2.075,.62),emat('#fff0c8',30) if lights else mat('#cfd2d0',rough=.1),g,(pi/2,0,0))
        if lights: light('SPOT',(s*.6,-2.15,.62),power,'#ffe6b0',.08,None,62,.6,parent=g).rotation_euler=(pi/2-.06,0,0)
    if snow: box((1.25,1.2,.07),(0,.28,1.41),mat('#dfe5ee',rough=1),.035,parent=g)
    return g
def dog(loc=(0,0,0),yaw=0,parent=None,s=1):
    g=empty(loc,parent,(0,0,yaw)); g.scale=(s,)*3; M=mat('#17151a',tex='fur_b',rough=.55,bump=.3); K=mat('#060506',rough=.15,spec=.8); 
    IK(loft([(0,.17,.2,2.2),(.2,.17,.2,2.2),(.38,.13,.15,2.1),(.52,.10,.11,2),(.6,.09,.1,2)],M,g)); h=empty((0,-.05,.66),g); IK(sph(.135,(0,0,.05),M,h,(1,1.05,.95),24)); IK(loft([(.02,.078,.066,2.3),(.10,.074,.062,2.3),(.2,.066,.052,2.4),(.225,.05,.038,2.2),(.23,.02,.02)],M,h,(0,-.06,.02),(pi/2+.08,0,0)))
    IK(sph(.03,(0,-.292,.055),K,h,(1.15,.7,.8),14),.003); 
    for x in(-1,1):
        e=empty((x*.055,-.118,.085),h); sph(.024,(0,0,0),mat('#f0e8d8',rough=.3),e); sph(.0165,(0,-.012,.0),mat('#2c1509',rough=.2),e); sph(.005,(-.004,-.027,.007),emat('#fff',2),e,seg=8)
        IK(loft([(.0,.02,.045,2.2),(-.03,.024,.062,2.2),(-.11,.018,.055,2.1),(-.16,.008,.022,2)],M,h,(x*.128,.0,.125),(0,x*-.22,0)),.005)
    t=IK(box((.055,.1,.014),(0,-.235,-.045),mat('#b8525a',rough=.35),.006,(.35,0,0),h),.003); torus(.112,.017,(0,-.0,.545),mat('#8a1b1f',rough=.5),g); cyl(.03,.008,(0,-.125,.50),mat('#d9a92c',rough=.25,metal=.9),g,(pi/2,0,0)); return g,h,t
def heli(loc=(0,0,0),yaw=0):
    g=empty(loc,None,(0,0,yaw)); W=mat('#d8d5cb',rough=.35); G=mat('#121820',rough=.06,spec=.9); IK(loft([(-1.9,.25,.3,2.2),(-1.6,.75,.75,2.4),(-.8,.95,.98,2.6),(.6,.92,.95,2.6),(1.5,.5,.55,2.3),(1.9,.2,.24,2)],W,g,(0,0,1.35),(-pi/2,0,0)),.02)
    sph(.9,(0,-1.25,1.45),G,g,(.93,.85,.75)); box((1.88,1.5,.1),(0,.0,1.35),mat('#8f1f22',rough=.5),.02,parent=g)
    for s in(-1,1):
        for y in(-.3,.45): box((.02,.5,.42),(s*.93,y,1.72),G,.02,parent=g)
        tube([(s*.8,-1.6,.12),(s*.85,-1.4,.05),(s*.85,1.1,.05)],.045,mat('#2a2b2d'),g); [tube([(s*.6,y,.8),(s*.85,y,.06)],.035,mat('#2a2b2d'),g) for y in(-.8,.6)]
    IK(loft([(0,.28,.28),(3.2,.12,.14)],W,g,(0,1.7,1.65),(-pi/2-.06,0,0)),.015); prism([(4.4,1.8),(5.1,2.9),(5.35,2.9),(5.0,1.8)],.08,W,g,rot=(0,0,pi/2)); cyl(.09,.5,(0,0,2.5),METAL('#4a4a4c'),g); r=empty((0,0,2.72),g)
    for i in range(4): box((.24,4.3,.03),(0,2.15,0),mat('#26272a',rough=.6),.008,parent=empty((0,0,0),r,(0,0,i*pi/2)))
    d=cyl(4.3,.01,(0,0,2.74),emat('#30343c',1,.16),g,seg=40); tr=empty((.12,4.95,2.55),g)
    for i in range(3): box((.02,.09,.62),(0,0,.31),mat('#26272a'),.004,parent=empty((0,0,0),tr,(i*2.094,0,0)))
    return g,r,tr
def sceptre(parent=None,loc=(0,0,0),rot=(0,0,0)):
    g=empty(loc,parent,rot); G=mat('#d9a227',rough=.24,metal=.9); W=mat('#e8e0cc',rough=.3); IK(cyl(.017,.95,(0,0,0),W,g,bev=.004),.003)
    for z in(-.46,-.2,.2,.42): IK(cyl(.026,.035,(0,0,z),G,g,bev=.01),.003)
    IK(loft(srings([(.46,.02,.02),(.5,.04,.04),(.53,.028,.028),(.56,.062,.062),(.62,.075,.075),(.68,.062,.062),(.72,.02,.02),(.75,.03,.03),(.78,.008,.008)],4),G,g),.004)
    for i in range(8): a=i*pi/4; sph(.012,(.074*math.cos(a),.074*math.sin(a),.62),mat('#a11a22',rough=.15,spec=.9),g,seg=10)
    return g
def sheet(tex,w,h,loc,rot=(0,0,0),parent=None,curl=.0,n=10,emit=0):
    vs=[];fs=[];us=[]
    for j in range(n+1):
        for i in range(n+1): x=(i/n-.5);y=(j/n-.5); vs.append((x*w,y*h,curl*((x*2)**2*.5+(y*2)**3*.5+.25*nz(x*4,y*4))))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1)); us.append(((i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)))
    o=obj('sheet',mesh(vs,fs,us),mat('#e6dfca',tex=tex,rough=.95,emit=emit),parent,loc,rot); return o   # лежит в XY, верх = +Y
def door(loc,yaw=0,col='#5e3b26',num='7',open_=0,w=.86,h=2.05):
    g=empty(loc,None,(0,0,yaw)); F=mat('#3a2718',rough=.6); 
    for s in(-1,1): IK(box((.08,.16,h+.08),(s*(w/2+.04),0,h/2+.02),F,.01,parent=g))
    IK(box((w+.24,.16,.08),(0,0,h+.06),F,.01,parent=g)); p=empty((-w/2,0,0),g,(0,0,open_)); M=mat(col,tex='wood_dark',tint=None,rough=.45,bump=.1); IK(box((w,.05,h),(w/2,0,h/2),M,.006,parent=p,uv=.8))
    for z,hh in((.5,.7),(1.42,.85)): IK(box((w-.24,.02,hh),(w/2,-.028,z),M,.008,parent=p,uv=.7),.003)
    sph(.028,(w-.09,-.07,1.0),METAL('#b08a3c'),p); cyl(.012,.02,(w/2,-.035,1.52),METAL('#b08a3c'),p,(pi/2,0,0)); plane(.09,.09,(w/2,-.032,1.72),mat(tex='num'+num,rough=.4),parent=p); return g,p
def mic(loc,h=.35,parent=None,yaw=0):
    g=empty(loc,parent,(0,0,yaw)); cyl(.05,.02,(0,0,.01),mat('#1a1a1c'),g,bev=.005); tube([(0,0,0),(0,.0,h*.7),(0,.05,h)],.007,METAL('#2a2a2c'),g); IK(loft([(0,.018,.018),(.03,.028,.028),(.075,.028,.028),(.095,.012,.012)],mat('#3a3b3e',tex='mesh',rough=.5),g,(0,.04,h),(-.9,0,0)),.003); return g
def spool(loc,r=.09,parent=None,tex='reel'):
    g=empty(loc,parent); IK(cyl(r,.012,(0,0,0),mat('#cfcac0',tex=tex,rough=.4),g,seg=32),.002); f=plane(r*2,r*2,(0,0,.0075),mat('#c9c4ba',tex=tex,rough=.4,alphatex=True),(-pi/2,0,0),g); return g
