# Ледяной кит: Петербург 1740 — гвардеец (ты; тулуп; замёрзший), Анна Иоанновна, князь-шут, невеста, солдаты, придворные, мужики; ледяной дом, слон, спальня, дворец, тронный зал, будка, жемчуг, пар
from tk import *
SK.update(n1='skin_n1',n2='skin_n2',n3='skin_n3',f1='skin_f1',f2='skin_f2')
GING='#a34d1c'
def snowm(): return mat(tex='snow',rough=.9,bump=.35,tint='#e8f1fb')
def snowcap(r,loc,parent=None,s=(1,1,.45),I=None): o=sph(r,loc,snowm(),parent,s,14); (I or (lambda q,k=1:ink(q,.004)))(o,.7); return o
def icemat(tex='ice_b',glow=.20,edge=.55,col='#58b4ff',rough=.16,ecol='#d4f0ff',scale=1,tint='#a4c6e4',alpha=1):
    # рисованный лёд: текстура + мягкое свечение изнутри + светлые края (facing)
    key=('ICE',tex,glow,edge,col,rough,ecol,scale,tint,alpha)
    if key in MATS: return MATS[key]
    m=bpy.data.materials.new('ice'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new
    ti=N('ShaderNodeTexImage'); ti.image=image(tex); ti.name='TEX'; out=ti.outputs[0]
    if scale!=1: uv=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); sc=scale if isinstance(scale,tuple) else (scale,scale); mp.inputs['Scale'].default_value=(*sc,1); L(uv.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],ti.inputs[0])
    if tint: mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(out,mx.inputs[6]); mx.inputs[7].default_value=(*lin(tint),1); out=mx.outputs[2]
    L(out,b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.7
    lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; pw=N('ShaderNodeMath'); pw.operation='POWER'; L(lw.outputs['Facing'],pw.inputs[0]); pw.inputs[1].default_value=2.2
    g=N('ShaderNodeMix'); g.data_type='RGBA'; L(pw.outputs[0],g.inputs[0]); mc=N('ShaderNodeMix'); mc.data_type='RGBA'; mc.blend_type='MULTIPLY'; mc.inputs[0].default_value=1; L(out,mc.inputs[6]); mc.inputs[7].default_value=(*[x*glow for x in lin(col)],1); L(mc.outputs[2],g.inputs[6]); g.inputs[7].default_value=(*[x*edge for x in lin(ecol)],1); L(g.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1; b.name='B'
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    MATS[key]=m; return m
IT=.42   # подсветка льда по умолчанию
# ---------------------------------------------------------------- люди
def tricorne(p,c='#17161c',trim='#e6dcc0',cock='#c02a24',w=.152,snow=0,z0=.318,tilt=(-.06,0,0)):
    H=empty((0,0,0),p.head,tilt); I=p.I; M=mat(c,rough=.85); I(loft(srings([(z0,w+.012,.152,2.4),(z0+.05,w+.010,.150,2.3),(z0+.098,w-.022,.118,2.2),(z0+.112,.03,.03)],3),M,H,seg=30),1)
    n=48; prof=lambda a:(lambda k:(.196+.118*k**1.4,z0+.012+.135*(1-k)**1.15))((1+math.cos(3*a))/2); vs=[];fs=[]; rows=6
    for lay in(0,1):
        for j in range(rows):
            u=j/(rows-1)
            for i in range(n):
                a=2*pi*i/n; R,Z=prof(a); r0=w+.010; r=r0+(R-r0)*u; z=z0+.006+(Z-z0-.006)*u**1.6+(.010 if lay else 0); vs.append((r*math.sin(a),-r*.96*math.cos(a),z))
    for lay in(0,1):
        for j in range(rows-1):
            for i in range(n):
                b=lay*rows*n; q=(b+j*n+i,b+j*n+(i+1)%n,b+(j+1)*n+(i+1)%n,b+(j+1)*n+i); fs.append(q if not lay else q[::-1])
    e0=(rows-1)*n; e1=rows*n+(rows-1)*n; fs+=[(e0+i,e0+(i+1)%n,e1+(i+1)%n,e1+i) for i in range(n)]; me=mesh(vs,fs); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); I(obj('br',me,M,H),1)
    T_=mat(trim,rough=.7); tube([((lambda R,Z:(R*math.sin(a),-R*.96*math.cos(a),Z+.006))(*prof(a))) for a in np_(0,2*pi,n+1)[:-1]],.0085,T_,H,cyc=True)
    if cock: a=-1.05; R,Z=prof(a); I(cyl(.030,.012,(R*math.sin(a)*1.06,-R*.96*math.cos(a)*1.06,Z-.035),mat(cock,rough=.7),H,(pi/2,0,a),seg=16),.5); I(sph(.010,(R*math.sin(a)*1.10,-R*.96*math.cos(a)*1.10,Z-.035),GOLD(),H,seg=8),.4)
    if snow: [snowcap(r_,l,H,s,I) for r_,l,s in((.115,(0,.0,z0+.108),(1.1,1,.42)),(.07,(.03,-.235,z0+.035),(1.1,.9,.40)),(.06,(-.20,.10,z0+.040),(1,1,.45)),(.06,(.20,.10,z0+.045),(1,1,.45)))]
    p.hatg=H; return H
def freckles(p,c='#a4582e',n=16,seed=2):
    r=random.Random(seed); f=p.front
    for i in range(n): s=(-1,1)[i%2]; x=s*r.uniform(.030,.108); z=r.uniform(.150,.196); sph(r.uniform(.0030,.0046),(x,f(z,x)-.0012,z),mat(c,rough=.9),p.head,(1,.35,1),8)
def queue_(p,I,col=None):   # косичка с бантом сзади
    M=col or p.HM; I(tube([(0,.150,.20),(0,.172,.12),(0,.170,.02),(0,.160,-.10)],.024,M,p.head,smooth=True,taper=lambda u:1.1-.5*u),.6); I(prism([(-.055,.025),(0,.006),(.055,.025),(.055,-.025),(0,-.006),(-.055,-.025)],.02,mat('#14121a',rough=.8),p.head,(0,.182,.155)),.5)
def ucollar(p,c='#b3271f'): p.I(loft([(1.225,.092,.082),(1.25,.100,.090),(1.290,.092,.084),(1.295,.080,.074)],mat(c,rough=.85),p.body,seg=26,cap=False),.7)
def furcollar(p,tex='curl',R=.118,r=.048,z=1.245): p.I(torus(R,r,(0,-.004,z),mat(tex=tex,rough=1,bump=.5),p.body),1).scale=(1.12,.95,1)
def furhem(p,z,R=(.235,.182),r=.040,tex='curl'): o=p.I(torus(1,r/.21,(0,0,z),mat(tex=tex,rough=1,bump=.5),p.body),.9); o.scale=(R[0],R[1],.21); return o
def furcuffs(p,tex='curl',r=.062): p.cf=[p.I(torus(r,.030,(0,0,-.200),mat(tex=tex,rough=1,bump=.5),p.arm[i][1]),.8) for i in(0,1)]
def GV(tul=True,frost=False,hat=True,snow=0,**k):   # ты — рыжий гвардеец; tul: в тулупе; frost: замёрзший
    a=dict(cloth='c_gvf' if frost else 'c_tul' if tul else 'c_gv',skin='f1' if frost else 'n1',hair='short',hc='#c79a80' if frost else GING,leg='#8fa9b8' if frost else '#d8cdb4',seed=1,brow=1.35,sleeve='c_gvfs' if frost else 'c_tuls' if tul else 'c_gvs',hands=('relax','relax'),kind='dress' if tul and not frost else 'coat',eyeR=.057,nose=.92,fat=1.08 if tul and not frost else 1); a.update(k); p=Puppet(**a); f=p.front; I=p.I
    for s in(-1,1): I(tube([(s*(.158),-.055,.30),(s*(.166),-.05,.23),(s*(.160),-.04,.165)],.020,p.HM,p.head,smooth=True,taper=lambda u:1.1-.4*u),.6)
    freckles(p,'#9a7468' if frost else '#a4582e'); queue_(p,I)
    if hat: tricorne(p,'#5d7480' if frost else '#17161c','#eef6fa' if frost else '#e6dcc0','#b98a90' if frost else '#c02a24',snow=snow)
    if tul and not frost: furcollar(p); furcuffs(p); p.hem=furhem(p,.20); [(hide(A,True),setattr(B_,'scale',(.6,.6,1))) for A,B_,_ in p.legs]
    else: ucollar(p,'#a98a94' if frost else '#b3271f')
    if frost: rime(p)
    return p
def icicle(L,r,loc,parent,I=None,m=None): o=loft([(0,r,r),(-L*.35,r*.72,r*.72),(-L*.75,r*.32,r*.32),(-L,r*.05,r*.05)],m or icemat('ice_s',.35,.8),parent,loc,seg=8); (I or (lambda q,k=1:ink(q,.003)))(o,.45); return o
def rime(p,ic=True,brows=True):   # иней: сосульки на бровях, носу, подбородке, снег на плечах, белые ресницы
    f=p.front; I=p.I; W=mat('#eef7fc',rough=.8,emit=.10,ecol='#cfeaff'); p.rm=[]
    for s in(-1,1):
        x0=s*.056; p.rm+=[I(tube([(x0+s*q,f(.325,x0+s*q)-.012,.322+.010*math.sin((q+.05)*30)) for q in(-.048,-.016,.018,.052)],.013,W,p.head,smooth=True),.5)] if brows else []
        if ic: p.rm+=[icicle(l,.0065,(x0+s*q,f(.31,x0+s*q)-.014,.315),p.head,I) for q,l in((-.03,.030),(.005,.045),(.040,.028))]
        p.rm.append(snowcap(.085,(s*.185,.0,1.205),p.body,(1.25,1.0,.42),I))
    if ic: p.rm+=[icicle(.050,.008,(0,f(.17)-.030,.170),p.head,I)]+[icicle(l,.008,(x,f(.02,abs(x))+.004,.018),p.head,I) for x,l in((-.05,.05),(-.015,.085),(.022,.065),(.055,.045))]
    return p.rm
def lashes(p,c='#eef7fc',k=1):   # иней на веках (сидит на верхнем веке)
    M=mat(c,rough=.8,emit=.12,ecol='#cfeaff'); L=[]
    for e,pu,lid,lo,br in p.eyes:
        for i in range(6): a=-1.05+2.1*i/5; r=.063; L.append(tube([(r*math.sin(a)*.97,-r*math.cos(a)*1.0,.0),(r*math.sin(a)*1.22,-r*math.cos(a)*1.30,-.014)],.0034,M,lid,res=1))
    return L
def SOL(i=0,**k):   # солдат-гвардеец в кафтане
    a=dict(cloth='c_gv',sleeve='c_gvs',skin=('n3','n2','n1')[i%3],hair='short',hc=('#2a1c14','#d8c9a8','#4a3424')[i%3],leg='#d8cdb4',seed=30+i,beard='mustache',brow=1.2,hands=('relax','relax'),kind='coat',fat=(1.05,.98,1.1)[i%3]); a.update(k); p=Puppet(**a); tricorne(p); ucollar(p); queue_(p,p.I); return p
def OFF(**k):   # офицер
    a=dict(cloth='c_gv',sleeve='c_gvs',skin='n2',hair='short',hc='#e2ddd2',leg='#d8cdb4',seed=41,beard='mustache',brow=1.2,hands=('relax','relax'),kind='coat',fat=1.15); a.update(k); p=Puppet(**a); wig(p); tricorne(p,trim='#e2b64a'); ucollar(p); p.I(torus(.125,.018,(0,-.030,1.20),GOLD(),p.body,(.35,0,0)),.6); return p
def wig(p,c='#e9e4da',big=0):   # пудреный парик: букли по бокам
    M=mat(c,rough=.85); I=p.I
    for s in(-1,1):
        for j in range(3+big): I(cyl(.030,.115,(s*.170,-.01,.285-.058*j),M,p.head,(pi/2,0,s*.12),seg=14,bev=.010),.6)
    I(loft(srings([(.300,.166,.120,2.4,0,.034),(.345,.170,.156,2.4,0,.006),(.40,.158,.146,2.3,0,.006),(.436,.10,.09),(.442,.02,.02)],3),M,p.head,seg=30),.9)
    if big: I(loft(srings([(.36,.172,.160,2.3,0,.006),(.46,.160,.150,2.2,0,.01),(.56,.130,.124,2.1,0,.012),(.62,.07,.07,2,0,.012),(.63,.02,.02)],3),M,p.head,seg=28),.9)
def CRT(i=0,**k):   # придворный
    a=dict(cloth=('c_co1','c_co2','c_co3')[i%3],sleeve=('c_co1s','c_co2s','c_co3s')[i%3],skin=('n2','n3','n2')[i%3],hair='short',hc='#e9e4da',leg='#e8e0d0',seed=50+i,brow=1,hands=('relax','relax'),kind='coat',fat=(1.18,.96,1.05)[i%3],nose=(1.1,1.3,.95)[i%3],old=i%3==1); a.update(k); p=Puppet(**a); wig(p); jabot(p); return p
def jabot(p): W=mat('#f4efe4',rough=.9); [p.I(sph(r,(0,-.105-.010*j,1.215-.045*j),W,p.body,(1.15,.55,.75),14),.6) for j,r in enumerate((.050,.056,.046))]
def skirt(p,tex,r0=.165,R=.52,z1=.98,ry=.86,m=None):   # колокол-юбка до пола
    o=p.I(loft(srings([(.015,R,R*ry),(.10,R*1.015,R*ry*1.015),(.40,R*.90,R*ry*.90),(.70,R*.66,R*ry*.66),(.88,r0*1.45,r0*1.20),(z1,r0,r0*.78)],4),m or mat(tex=tex,rough=.85,bump=.2),p.root,seg=44,cap=False),1.1); [hide(x,True) for A in p.legs for x in A]; p.sk=o; return o
def hide(root,v):
    for q in grp_(root): q.hide_render=v
def LDY(i=0,**k):   # фрейлина
    a=dict(cloth='c_ld',sleeve='c_lds',skin='n2',hair=None,hc='#e9e4da',seed=60+i,woman=True,kind='coat',brow=.7,hands=('relax','relax'),nose=.78,detail=False); a.update(k); p=Puppet(**a); skirt(p,'c_ldsk',R=.50); wig(p,big=1); lips(p,'#b03a44'); return p
def lips(p,c='#a8303a',k=1): f=p.front; p.lp=p.I(tube([(x,f(.103,x)-.004,.103+.004*(1-(x/.034)**2)) for x in np_(-.034*k,.034*k,7)],.0075,mat(c,rough=.45),p.head,smooth=True,taper=lambda u:.35+.9*math.sin(u*pi)),.35)
def crown(par,z=.40,s=1):   # малая корона: обод, дуги, камни
    g=empty((0,.0,z),par,(-.10,0,0)); g.scale=(s,)*3; G=GOLD(.22); IK(loft([(0,.112,.105),(.006,.118,.111),(.034,.120,.113),(.040,.112,.105)],G,g,seg=30,cap=False),.004); [IK(tube([(math.sin(a)*.115,-math.cos(a)*.108,.03),(math.sin(a)*.138,-math.cos(a)*.130,.085),(math.sin(a)*.090,-math.cos(a)*.085,.135),(0,0,.142)],.0095,G,g,smooth=True),.003) for a in np_(0,2*pi,9)[:-1]]; IK(sph(.020,(0,0,.158),G,g,seg=12),.003); IK(sph(.095,(0,0,.050),mat('#7d1f2c',rough=.9),g,(1,.94,.78),18),.003)
    [sph(.012,(math.sin(a)*.121,-math.cos(a)*.114,.020),mat(c,rough=.08,spec=1),g,seg=8) for a,c in zip(np_(-1.4,1.4,7),('#c01c30','#eaf4ff','#1c5ac0','#eaf4ff','#1c5ac0','#eaf4ff','#c01c30'))]; return g
def ANN(night=False,**k):   # императрица: крупная, тёмные волосы, корона, парча, лента; молчит
    a=dict(cloth='c_an',sleeve='c_ans',skin='n3',hair='bun',hc='#1a110e',seed=7,woman=True,kind='coat',brow=1.35,hands=('relax','relax'),nose=1.12,fat=1.28,headw=1.12,eyeR=.049); a.update(k); p=Puppet(**a); I=p.I; f=p.front; skirt(p,'c_ansk',r0=.21,R=.64)
    for s in(-1,1): I(tube([(s*.166,-.05,.30),(s*.186,-.02,.20),(s*.176,.0,.08),(s*.150,.02,-.05)],.034,p.HM,p.head,smooth=True,taper=lambda u:.8+.5*math.sin(u*pi*1.0)),.7); [I(sph(.010+.003*j,(s*.180,-.045,.135-.026*j),mat('#f6f0e2',rough=.15,spec=1),p.head,seg=10),.3) for j in range(2)]
    I(loft(srings([(.30,.176,.126,2.4,0,.030),(.36,.178,.160,2.3,0,.008),(.43,.150,.138,2.1,0,.012),(.475,.09,.09,2,0,.014),(.485,.02,.02)],3),p.HM,p.head,seg=30),.9); p.cr=crown(p.head,.448); lips(p,'#a02c36',1.1); sph(.0052,(.074,f(.135,.074)-.002,.135),mat('#1a0f0c'),p.head,seg=8)
    I(sph(.070,(0,-.040,.022),p.S,p.head,(1.25,.95,.62),18),.6)   # второй подбородок
    [I(sph(.0125,(.112*math.sin(a),-.098*math.cos(a)-.012,1.232-.030*math.cos(a)**2),mat('#f6f0e2',rough=.15,spec=1),p.body,seg=10),.3) for a in np_(-1.5,1.5,15)]; e=mat(tex='c_erm',rough=.95); I(torus(.185,.052,(0,.030,1.200),e,p.body,(.10,0,0)),1).scale=(1.28,.86,.9); return p
def KNZ(cap_=True,night=False,**k):   # старый князь-шут
    a=dict(cloth='c_kn',sleeve='c_kns',skin='n2',hair='bald',hc='#d8d4cc',seed=9,old=True,kind='coat',brow=1.3,hands=('relax','relax'),nose=1.35,headw=.92,fat=.92,leg='#a82a2c',eyeR=.054); a.update(k); p=Puppet(**a); I=p.I
    if cap_: jcap(p)
    I(torus(.135,.030,(0,-.004,1.232),mat('#efe8da',rough=.95),p.body),.8).scale=(1.1,.95,.7); return p
def jcap(p):   # шутовской колпак с бубенцами
    H=p.head; I=p.I; A,B=mat('#c8a02c',rough=.85),mat('#a82a2c',rough=.85); I(loft([(.300,.160,.150,2.5),(.318,.170,.160,2.5),(.352,.170,.160,2.5),(.365,.158,.148,2.5)],mat('#3c2446',rough=.85),H,seg=28),.8); p.horn=[]
    for s,M in((-1,A),(1,B)):
        I(tube([(s*.050,0,.360),(s*.135,-.01,.440),(s*.235,-.03,.430),(s*.290,-.05,.330)],.090,M,H,smooth=True,taper=lambda u:1.05-.82*u),.9); I(sph(.028,(s*.296,-.052,.300),GOLD(),H,seg=12),.6)
    I(sph(.110,(0,.0,.385),mat('#c8a02c',rough=.85),H,(1.2,1.15,.62),18),.6)
def pearls(par=None,n=17,R=.105,r=.0125,loc=(0,0,0),pts=None,m=None):   # нитка жемчуга кольцом или по точкам
    g=empty(loc,par); M_=m or mat('#fbf4e4',rough=.12,spec=1,emit=.10,ecol='#ffeecf'); [IK(sph(r*(1.25 if i==n//2 else 1),q,M_,g,seg=12),.0025) for i,q in enumerate(pts or [(R*math.sin(a),-R*math.cos(a),0) for a in np_(0,2*pi,n+1)[:-1]])]; return g
def neckpearls(p): return pearls(p.body,pts=[(.108*math.sin(a),-.090*math.cos(a)-.018,1.226-.038*math.cos(a)**2) for a in np_(-1.45,1.45,15)])
def BUZ(neck=True,veil=True,**k):   # невеста
    a=dict(cloth='c_bu',sleeve='c_bus',skin='n3',hair='bun',hc='#120d0c',seed=11,woman=True,kind='coat',brow=.95,hands=('relax','relax'),nose=.74,eyeR=.057,h=.93,detail=False); a.update(k); p=Puppet(**a); I=p.I; skirt(p,'c_busk',R=.42); lips(p,'#a83a3a',.9)
    for s in(-1,1): I(tube([(s*.150,-.03,.18),(s*.172,-.06,.02),(s*.150,-.115,-.14),(s*.135,-.150,-.32)],.026,p.HM,p.head,smooth=True,taper=lambda u:1.1-.5*u),.6)
    I(loft([(.315,.166,.158,2.4),(.330,.176,.168,2.4),(.405,.186,.176,2.4),(.418,.172,.162,2.4)],mat('#b32a34',rough=.7),p.head,seg=30),.9); [sph(.0105,(.187*math.sin(a),-.177*math.cos(a),.345+.045*(j%2)),mat('#f6f0e2',rough=.15,spec=1),p.head,seg=8) for j,a in enumerate(np_(-1.6,1.6,17))]
    if veil: I(loft(srings([(-.02,.215,.075,2.4,0,.135),(.18,.205,.128,2.4,0,.108),(.36,.182,.172,2.4,0,.050),(.435,.125,.121,2.2,0,.023),(.448,.03,.03)],3),mat('#efe9e0',rough=.95),p.head,seg=30),.8)
    p.pr=neckpearls(p) if neck else None; return p
def MZ(i=0,**k):   # мужик с лопатой
    a=dict(cloth=('c_mz','c_mz2')[i%2],sleeve=('c_mzs','c_mz2s')[i%2],skin=('n3','n1')[i%2],hair='short',hc=('#4a3220','#8a6a44')[i%2],hat='ushanka',seed=70+i,kind='dress',beard='big',brow=1.35,hands=('hold','hold'),leg='#3a3028',fat=(1.1,1.0)[i%2],nose=1.2); a.update(k); p=Puppet(**a); f=p.front; p.I(loft(srings([(-.12,.02,.015),(-.05,.085,.050),(.03,.125,.060),(.075,.115,.03)],3),p.HM,p.head,(0,f(.04)+.035,.0),seg=18),.8); furcollar(p,'curlb',.115,.040); return p
def furhat(p,tex='curlb'): I=p.I; M=mat(tex=tex,rough=1,bump=.6); I(loft(srings([(.300,.176,.166,2.4),(.325,.192,.182,2.4),(.395,.196,.186,2.4),(.425,.172,.162,2.3),(.440,.05,.05)],3),M,p.head,seg=30),1)
def bell_(p): pass
# ---------------------------------------------------------------- вещи
def musket(par=None,loc=(0,0,0),bay=True,frost=False):   # приклад внизу (z=0), ствол вверх, штык
    g=empty(loc,par); W=icemat('ice_s',.25,.5) if frost else mat('#6b3f22',tex='wood_dark',rough=.55); S=mat('#aebfca',rough=.4,emit=.05,ecol='#cfeaff') if frost else METAL('#8e959e',.28); IK(prism([(-.035,0),(.075,-.01),(.062,.13),(.030,.32),(.026,.46),(-.022,.46),(-.018,.30),(-.030,.14)],.036,W,g,(0,0,0),(0,0,pi/2),bevel=.008),.005); IK(loft([(.42,.022,.026),(.60,.021,.024),(1.10,.016,.018),(1.12,.012,.012)],W,g,seg=12),.005); IK(cyl(.0115,1.02,(0,-.016,.93),S,g,seg=12),.004); IK(box((.020,.055,.05),(.022,.0,.475),S,.006,parent=g),.004); IK(tube([(0,-.02,.35),(0,-.062,.36),(0,-.062,.42),(0,-.018,.43)],.006,S,g,smooth=True),.003)
    if bay: IK(loft([(1.44,.013,.013),(1.47,.013,.013),(1.48,.011,.008),(1.80,.007,.005),(1.92,.001,.001)],S,g,seg=8),.004)
    return g
def shako(): pass
def budka(loc=(0,0,0),yaw=0,snow=True):   # полосатая караульная будка
    g=empty(loc,None,(0,0,yaw)); M=mat(tex='budka',rough=.85); D_=mat('#1c1412',rough=1); [IK(box(sz,l,M,.012,parent=g,fit=True),.010) for sz,l in(((.07,.95,2.25),(-.52,0,1.12)),((.07,.95,2.25),(.52,0,1.12)))]; IK(box((1.0,.06,2.25),(0,.46,1.12),mat(tex='wood_dark',rough=.9),.01,parent=g),.010); IK(box((1.11,.10,.32),(0,-.44,2.10),M,.012,parent=g,fit=True),.010); IK(loft([(2.22,.70,.62,8),(2.28,.72,.64,8),(2.72,.05,.05,8)],mat('#8a2a24',rough=.8),g,seg=36),.012)
    if snow: IK(loft([(2.32,.66,.58,6),(2.40,.60,.53,6),(2.76,.07,.07,4),(2.80,.02,.02)],snowm(),g,seg=30),.010)
    return g
def drift(r,loc,s=(1,1,.42),seed=0,parent=None,ik_=.010):   # сугроб с неровностями
    o=sph(r,(0,0,0),snowm(),parent,(1,1,1),30)
    for v in o.data.vertices: c=v.co; q=1+.10*mnoise.noise(V((c.x*1.6/r+seed,c.y*1.6/r,c.z*1.6/r)))+.04*mnoise.noise(V((c.x*5/r,c.y*5/r+seed,c.z*5/r))); v.co=c*q
    o.location=loc; o.scale=s; IK(o,ik_) if ik_ else 0; return o
def shovel(par=None): g=empty((0,0,0),par); IK(cyl(.016,1.15,(0,0,.45),mat('#8a6238',rough=.8),g,seg=10),.004); IK(prism([(-.11,.0),(.11,.0),(.10,-.24),(0,-.30),(-.10,-.24)],.018,mat('#7a5a3a',tex='wood_dark',rough=.8),g,(0,0,-.10),bevel=.004),.005); return g
class Breath:   # пар изо рта: клубы по вдоху
    def __init__(s,p,per=2.1,k=.30,fwd=.42,col='#dfe9f4',n=3,e=.55): s.p=p; s.per=per; s.fwd=fwd; s.k=k; s.L=[(plane(1,1,(0,0,-9),emat(col,e,k,tex='puff',alphatex=True).copy()),i) for i in range(n)]; [setattr(o,'visible_shadow',False) for o,_ in s.L]; s.off=p.seed*.37
    def u(s,t,on=1):
        bpy.context.view_layer.update(); H=s.p.head.matrix_world; m=H@V((0,-.165,.100)); d=(H.to_3x3()@V((0,-1,-.10))).normalized(); cm=bpy.context.scene.camera.location
        for o,i in s.L:
            q=((t+s.off-.10*i)%s.per)/s.per; a=ss(q,.05,.22)*(1-ss(q,.35,.85))*on; w=.05+.40*q+.03*i; o.location=m+d*(.10+s.fwd*(1-math.exp(-3.2*q))+.05*i)+V((.03*math.sin(i*2+q*3),0,.10*q+.02*i)); o.scale=(w,1,w); v=o.location-cm; o.rotation_euler=(math.atan2(v.z,math.hypot(v.x,v.y)),i*1.3+q*.6,math.atan2(v.y,v.x)-pi/2); mm=o.data.materials[0].node_tree.nodes; nd=mm.get('AL'); 
            if nd: nd.inputs[1].default_value=s.k*a
            o.hide_render=a<.02
# ---------------------------------------------------------------- слон
class Eleph:
    def __init__(e,m,loc=(0,0,0),yaw=0,s=1,line=.016,tusk=None,car=False,eyes=True):
        e.root=empty(loc,None,(0,0,yaw)); e.root.scale=(s,)*3; I=lambda o,k=1: ink(o,line*k); e.m=m; e.body=empty((0,0,1.75),e.root); T_=tusk or mat('#efe6cc',rough=.4)
        t=I(loft(srings([(-1.25,.25,.30,2.2,0,.10),(-1.10,.58,.62,2.3,0,.06),(-.55,.78,.80,2.3,0,0),(.10,.80,.84,2.3,0,-.02),(.75,.70,.76,2.3,0,.04),(1.10,.45,.52,2.2,0,.10),(1.20,.15,.18,2,0,.12)],3),m,e.body,(0,0,0),(-pi/2,0,0),seg=32)); e.torso=t
        e.head=empty((0,-1.35,.42),e.body); H=e.head; I(sph(.56,(0,0,0),m,H,(.92,.98,1.08),26)); I(sph(.34,(0,.02,.38),m,H,(1.25,1,.72),20),.7)
        e.ears=[]
        for s_ in(-1,1):
            q=empty((s_*.44,.12,.10),H,(0,0,s_*.35)); I(prism([(0,.42),(s_*.38,.46),(s_*.66,.20),(s_*.62,-.22),(s_*.34,-.56),(s_*.06,-.30)],.07,m,q,(0,0,0),bevel=.03)); e.ears.append(q)
            if eyes: IK(sph(.075,(s_*.33,-.40,.10),mat('#0c0908',rough=.15,spec=1),H,seg=14),.010); sph(.018,(s_*.335,-.470,.135),emat('#ffffff',1.5),H,seg=8)
            I(tube([(s_*.24,-.38,-.28),(s_*.30,-.72,-.46),(s_*.30,-1.05,-.40),(s_*.26,-1.28,-.18)],.075,T_,H,smooth=True,taper=lambda u:1.05-.80*u),.7)
        e.tr=I(tube([(0,0,0)]*7,.20,m,H,smooth=True,taper=lambda u:1.10-.62*u),1); e.trunk(0,0); e.tail=I(tube([(0,1.2,.10),(0,1.42,-.10),(0,1.46,-.55),(0,1.44,-.85)],.045,m,e.body,smooth=True),.7)
        e.leg=[]
        for x,y in((-.42,-.72),(.42,-.72),(-.42,.72),(.42,.72)): q=empty((x,y,1.45),e.root); I(loft(srings([(.25,.20,.22),(0,.30,.32),(-.60,.25,.26),(-1.10,.235,.245),(-1.38,.275,.285),(-1.45,.27,.28)],3),m,q,seg=20)); [I(sph(.055,(.09*(j-1),-.25,-1.38),mat('#d8cfba',rough=.6) if car else m,q,(1,.6,1),8),.4) for j in range(3)]; e.leg.append(q)
        if car: P=mat(tex='popona',rough=.9); I(loft(srings([(-.62,.80,.80,2.3),(-.58,.83,.86,2.3),(.55,.85,.90,2.3),(.60,.80,.82,2.3)],2),P,e.body,(0,0,.0),(-pi/2,0,0),seg=32,uvr=(3,1)),1)
    def trunk(e,up=0,sway=0,curl=0):   # up 0 — висит, 1 — поднят трубой
        D_=[(0,-.42,-.10),(0,-.68,-.30),(sway*.05,-.80,-.62),(sway*.12,-.84,-.98),(sway*.20,-.86,-1.32),(sway*.26,-.94,-1.60),(sway*.30,-1.06,-1.74)]; U=[(0,-.42,-.10),(0,-.80,-.16),(sway*.03,-1.10,.02),(sway*.06,-1.32,.36),(sway*.08,-1.42,.76),(sway*.09,-1.44,1.14),(sway*.10,-1.52+.0*curl,1.46)]; e.tp=[mix(a,b,up) for a,b in zip(D_,U)]; setpts(e.tr,e.tp)
    def tip(e): bpy.context.view_layer.update(); return e.head.matrix_world@V(e.tp[-1]),(e.head.matrix_world.to_3x3()@(V(e.tp[-1])-V(e.tp[-2]))).normalized()
    def walk(e,ph,amp=.20):
        for q,o in zip(e.leg,(0,.5,.75,.25)): u=(ph+o)%1; a=-amp+2*amp*u/.65 if u<.65 else amp-2*amp*ss((u-.65)/.35); q.rotation_euler=(a,0,0); q.location.z=1.45+(.07*math.sin((u-.65)/.35*pi) if u>.65 else 0)
        e.body.location=(.03*math.sin(ph*2*pi),0,1.75+.025*math.cos(ph*4*pi)); e.body.rotation_euler=(0,.022*math.sin(ph*2*pi),.02*math.sin(ph*2*pi)); e.head.rotation_euler=(.05*math.sin(ph*4*pi+1),0,.05*math.sin(ph*2*pi)); [setattr(q,'rotation_euler',(0,0,s*(.35+.22*math.sin(ph*2*pi*1.3+s)))) for q,s in zip(e.ears,(-1,1))]
def cagebox(par,loc,w=1.35,d=1.5,h=1.55,bar=7,seat=True):   # железная клетка
    g=empty(loc,par); K=mat('#2c2a30',rough=.5,metal=.5); G=GOLD(.35); IK(box((w+.10,d+.10,.09),(0,0,0),mat(tex='wood_dark',rough=.8),.01,parent=g),.010)
    for i in range(bar):
        x=-w/2+w*i/(bar-1); [IK(cyl(.022,h,(x,y,h/2),K,g,seg=8),.006) for y in(-d/2,d/2)]
        y=-d/2+d*i/(bar-1); [IK(cyl(.022,h,(x_,y,h/2),K,g,seg=8),.006) for x_ in(-w/2,w/2)] if 0<i<bar-1 else 0
    IK(loft([(h,w*.56,d*.56,8),(h+.07,w*.57,d*.57,8),(h+.42,w*.10,d*.10,4),(h+.46,.03,.03)],mat('#8a2a24',rough=.7),g,seg=36),.012); IK(sph(.07,(0,0,h+.50),G,g,seg=12),.006); return g
# ---------------------------------------------------------------- ледяной дом
def vase(par,loc,s=1,m=None): g=empty(loc,par); g.scale=(s,)*3; m=m or icemat('ice_s',IT,.9); IK(loft(srings([(0,.10,.10),(.05,.10,.10),(.10,.05,.05),(.22,.13,.13),(.34,.10,.10),(.38,.13,.13),(.40,.11,.11)],3),m,g,seg=16),.008); return g
def istatue(par,loc,s=1,yaw=0,m=None):   # ледяная статуя: фигура с кувшином
    g=empty(loc,par,(0,0,yaw)); g.scale=(s,)*3; m=m or icemat('ice_s',IT,.9); IK(loft(srings([(0,.24,.22,2.3),(.20,.20,.18),(.55,.15,.13),(.78,.20,.14),(1.02,.18,.12),(1.12,.07,.07)],3),m,g,seg=18),.010); IK(sph(.115,(0,-.01,1.24),m,g,(.95,1,1.15),14),.008); [IK(tube(P,.045,m,g,smooth=True),.007) for P in([(-.17,0,1.0),(-.30,-.08,1.16),(-.20,-.06,1.40)],[(.17,0,1.0),(.28,-.10,.84),(.16,-.20,.76)])]; IK(sph(.10,(-.16,-.05,1.46),m,g,(1,1,.8),12),.007); return g
def itree(par,loc,h=1.6,birds=2,m=None):   # ледяное деревце в кадке с птицами
    g=empty(loc,par); m=m or icemat('ice_s',IT,.9); m2=icemat('ice_f',IT*1.2,1.0); IK(loft([(0,.20,.20),(.30,.27,.27),(.34,.28,.28),(.36,.22,.22)],m2,g,seg=16),.010); IK(cyl(.035,h*.55,(0,0,.30+h*.25),m,g,seg=8),.007); r=random.Random(int(loc[0]*7)); [IK(sph(.24,(.20*math.sin(i*2.1),.20*math.cos(i*2.1),h*(.72+.09*(i%3))),m,g,(1,1,.85),12),.010) for i in range(6)]; [ibird(g,(.26*s,-.22,h*(.80+.10*i)),.55,s) for i,s in enumerate((-1,1)[:birds])]; return g
def ibird(par,loc,s=1,side=1,m=None): g=empty(loc,par,(0,0,side*.9)); g.scale=(s,)*3; m=m or icemat('ice_f',IT,1.0); IK(sph(.10,(0,0,0),m,g,(.8,1.25,.85),12),.007); IK(sph(.062,(0,-.12,.075),m,g,seg=12),.006); IK(loft([(0,.02,.02),(.055,.003,.003)],m,g,(0,-.175,.075),(pi/2,0,0),seg=8),.004); IK(prism([(-.03,0),(.03,0),(.055,.16),(-.055,.16)],.02,m,g,(0,.10,.0),(-pi/2+.2,0,0)),.005); return g
def balus(par,x0,x1,y,z,h=.62,step=.34,m=None,m2=None,ax='x'):   # балюстрада
    m=m or icemat('ice_s',IT,.9); m2=m2 or icemat('ice_f',IT,.8); L=abs(x1-x0); n=max(2,int(L/step)); P=lambda u,z_: (x0+(x1-x0)*u,y,z_) if ax=='x' else (y,x0+(x1-x0)*u,z_); sz=lambda t,q:(L,t,q) if ax=='x' else (t,L,q)
    IK(box(sz(.16,.09),P(.5,z+.045),m2,.012,parent=par),.010); IK(box(sz(.18,.10),P(.5,z+h),m2,.014,parent=par),.010); [IK(loft([(0,.045,.045),(.10,.032,.032),(.26,.070,.070),(.40,.034,.034),(h-.10,.048,.048)],m,par,P((i+.5)/n,z+.08),seg=10),.007) for i in range(n)]
def iwin(par,loc,w=.80,h=1.25,lit='#ffb45a',k=1.6):   # окно: ледяная рама, тёплый свет за льдом
    g=empty(loc,par); m=icemat('ice_f',IT*1.1,1.0); plane(w,h,(0,0,0),mat(tex='ice_s',rough=.2,emit=k,ecol=lit),parent=g); [IK(box(s_,l,m,.012,parent=g),.009) for s_,l in(((w+.30,.13,.15),(0,-.02,-h/2-.06)),((w+.34,.14,.15),(0,-.02,h/2+.07)),((.14,.12,h),(-w/2-.05,-.01,0)),((.14,.12,h),(w/2+.05,-.01,0)),((.055,.06,h),(0,-.02,0)),((w,.06,.055),(0,-.02,h*.16)),((w,.06,.055),(0,-.02,-h*.18)))]; IK(prism([(-w/2-.20,0),(0,.30),(w/2+.20,0)],.14,m,g,(0,-.02,h/2+.15),bevel=.01),.009); return g
def icehouse(par=None,lit='#ffb45a',k=1.6,front=True,melt=0,trees=True,door_=True):
    # фасад вдоль X, лицом к -Y; тело 11x4, вход в центре под фронтоном
    g=empty((0,0,0),par); B=icemat('ice_b',IT*.75,.75,scale=1); F_=icemat('ice_f',IT,.9); S_=icemat('ice_s',IT,.9)
    IK(box((11,4,3.0),(0,2,1.75),B,.03,parent=g,uv=.36),.020); IK(box((11.5,4.4,.28),(0,2,.14),F_,.03,parent=g,uv=.4),.016); IK(box((11.5,4.4,.24),(0,2,3.32),F_,.04,parent=g,uv=.4),.016)
    for x in(-5.35,-3.6,-1.55,1.55,3.6,5.35): IK(box((.34,.22,2.9),(x,-.06,1.73),F_,.03,parent=g,uv=.6),.012); IK(box((.46,.30,.18),(x,-.08,3.12),S_,.03,parent=g),.010)
    [iwin(g,(x,-.045,1.80),lit=lit,k=k) for x in(-4.5,-2.55,2.55,4.5)]
    IK(prism([(-1.85,0),(0,1.05),(1.85,0)],.42,B,g,(0,-.10,3.46),bevel=.02),.018); IK(prism([(-1.35,.14),(0,.82),(1.35,.14)],.10,S_,g,(0,-.33,3.46),bevel=.01),.010); istatue(g,(0,-.10,4.46),.62)
    if door_: IK(box((1.25,.16,2.25),(0,-.06,1.38),F_,.03,parent=g,uv=.5),.012); D1=mat(tex='ice_d',rough=.25,emit=.35,ecol='#5fb0e0'); [IK(box((.44,.08,1.90),(s*.235,-.16,1.28),D1,.02,parent=g,fit=True),.010) for s in(-1,1)]
    [IK(box((1.9-.3*i,.40,.14),(0,-.50+.18*i-.2,.07+.13*i),F_,.02,parent=g,uv=.6),.010) for i in range(2)]
    balus(g,-5.6,-1.9,-.10,3.44); balus(g,1.9,5.6,-.10,3.44); [istatue(g,(x,-.10,3.98),.78,m=S_) for x in(-5.4,-3.6,3.6,5.4)]
    if front:
        balus(g,-6.6,-1.25,-3.1,.0,.72); balus(g,1.25,6.6,-3.1,.0,.72)
        for x in(-1.25,1.25,-6.6,6.6,-3.9,3.9): IK(box((.40,.40,1.05),(x,-3.1,.52),F_,.03,parent=g,uv=.7),.012); vase(g,(x,-3.1,1.05),1.15)
        for s in(-1,1): dolphin(g,(s*1.95,-3.6,0),s); [icannon(g,(s*(2.9+1.05*i),-3.75,0),-s*.08) for i in range(3)]
        if trees: [itree(g,(x,-1.5,0),1.7,2) for x in(-4.9,-3.2,3.2,4.9)]
    return g
def dolphin(par,loc,side=1,m=None): g=empty(loc,par,(0,0,-side*.35)); m=m or icemat('ice_s',IT,.9); IK(tube([(0,.35,.95),(0,.42,.62),(0,.28,.28),(0,-.05,.22),(0,-.34,.36),(0,-.50,.46)],.17,m,g,smooth=True,taper=lambda u:.35+.85*math.sin(min(1,u*1.05)*pi*.72)),.010); IK(prism([(-.24,.12),(0,.0),(.24,.12),(.10,-.06),(-.10,-.06)],.06,m,g,(0,.33,1.0),(.3,0,0)),.008); IK(box((.55,.95,.14),(0,0,.05),icemat('ice_f',IT,.8),.03,parent=g),.010); return g
def icannon(par,loc,yaw=0,m=None): g=empty(loc,par,(0,0,yaw)); m=m or icemat('ice_s',IT,.9); IK(loft(srings([(0,.05,.05),(.05,.12,.12),(.50,.095,.095),(.95,.075,.075),(1.0,.095,.095),(1.04,.09,.09),(1.05,.05,.05)],2),m,g,(0,.35,.42),(pi/2+.10,0,0),seg=16),.009); [IK(torus(.21,.035,(s*.20,.10,.24),m,g,(0,pi/2,0),n=18),.008) for s in(-1,1)]; [IK(cyl(.012,.40,(s*.20,.10,.24),m,g,(q*pi/3,0,0),seg=6),.005) for s in(-1,1) for q in range(3)]; return g
def icegates(front=True,**k): return group(icehouse(None,front=front,**k))
# ---------------------------------------------------------------- Петербург
def bfac(k,w=9,h=6,d=5,e=1.5):   # барочный дом: фасад, крыша со снегом, трубы
    g=empty(); t=('ba1','ba2','ba3')[k%3]; plane(w,h,(0,-d/2-.01,h/2),mat(tex=t,rough=.95,emit=e,ecol='#000',etex=t+'_e'),parent=g); IK(box((w,d,h),(0,0,h/2),mat(('#a87a34','#4f7a72','#96493e')[k%3],rough=.95),.02,parent=g),.03); IK(box((w+.4,d+.4,.28),(0,0,h+.05),mat('#e8e0cc',rough=.9),.03,parent=g),.025); IK(prism([(-d/2-.25,0),(-d/2+.7,1.3),(d/2-.7,1.3),(d/2+.25,0)],w+.3,snowm(),g,(0,0,h+.18),(0,0,pi/2),bevel=.05),.03); [IK(box((.5,.5,1.1),(x,0,h+1.6),mat('#8a4436',rough=1),.03,parent=g),.02) for x in(-w*.3,w*.28)]; return group(g)
def admir(par=None,loc=(0,0,0),s=1):   # Адмиралтейство: ворота-башня, колоннада, золотая игла, кораблик
    g=empty(loc,par); g.scale=(s,)*3; Y=mat('#cf9a3e',rough=.95); W=mat('#efe8d8',rough=.95); G=GOLD(.30); IK(box((9,6,6),(0,0,3),Y,.05,parent=g),.04); IK(box((9.6,6.6,.5),(0,0,6.1),W,.05,parent=g),.03); IK(box((2.6,.3,3.8),(0,-3.05,1.9),mat('#1c1820'),.05,parent=g),.03); [IK(cyl(.22,3.2,(x,-2.3,8.0),W,g,seg=12),.02) for x in np_(-2.4,2.4,6)]; IK(box((5.4,4.6,3.2),(0,.3,8.0),Y,.05,parent=g),.03); IK(box((6,5.4,.5),(0,0,9.8),W,.05,parent=g),.03); IK(loft([(10.0,1.9,1.9,3),(12.2,1.7,1.7,3),(12.4,2.0,2.0,3),(13.6,1.1,1.1),(14.4,.9,.9),(15.2,.42,.42),(24.5,.05,.05)],G,g,seg=20),.03); IK(prism([(-.7,0),(-.5,-.3),(.5,-.3),(.8,.05)],.18,G,g,(0,0,25.0)),.02); IK(prism([(-.4,0),(.0,1.0),(.45,.05)],.06,G,g,(0,0,25.05)),.02); return g
def petersburg(y=26,n=6,e=1.5,adm=True,x0=0,spread=9.6):   # набережная: дворцы в ряд, шпиль
    F_=[bfac(k,e=e) for k in range(3)]; [ginst(F_[i%3],(x0+(i-(n-1)/2)*spread+(3.0 if i>=n/2 and adm else -3.0 if adm else 0),y+1.0*(i%2),0),(0,0,0),1+.08*(i%3)) for i in range(n)]; 
    if adm: admir(None,(x0,y+4,0),1.05)
    return F_
def snowground(w=60,d=80,loc=(0,0,0),amp=.10,paths=()): o=snowfloor(w,d,amp,loc,80,paths); o.data.materials[0]=mat(tex='snow',rough=.9,bump=.35,tint='#dfeaf8'); return o
def frostair(k=.9,bot='#22406e',top='#050a18'): sky_grad(bot,top,k,0,.40)
def moonl(p=1.5,rot=(6,6,-6),c='#a9c6ff',size=.06): return light('SUN',(0,0,20),p,c,size,rot)
# ---------------------------------------------------------------- ледяная спальня
def iceroom(w=4.4,d=4.6,h=3.0,k=.5,front=False):
    W=icemat('ice_d',IT*.9,.45); F_=icemat('ice_f',IT*.55,.5,rough=.10); box((w,.2,h),(0,d,h/2),W,0,uv=.40); [box((.2,d+2,h),(s*w/2,d/2-1,h/2),W,0,uv=.40) for s in(-1,1)]; box((w,d+2,.2),(0,d/2-1,h+.1),W,0,uv=.4); floor(w,d+2,F_,(0,d/2-1,0),.45); S_=icemat('ice_s',IT,.9); [IK(box((w,.16,.18),(0,d-.14,z),S_,.03),.010) for z in(.12,h-.12)]; [IK(cyl(.15,h,(s*(w/2-.22),d-.28,h/2),S_,seg=14,bev=.02),.012) for s in(-1,1)]
def ipillow(par,loc,w=.62,m=None,cap=True,yaw=0):   # ледяная подушка и ледяной ночной колпак
    g=empty(loc,par,(0,0,yaw)); m=m or icemat('ice_f',IT*1.1,1.0,rough=.10); o=box((w,.44,.20),(0,0,.10),m,.075,parent=g,seg=4,uv=1.3); IK(o,.008)
    if cap: IK(loft(srings([(0,.105,.105),(.05,.110,.110),(.14,.085,.085),(.24,.045,.045),(.30,.012,.012)],3),icemat('ice_s',IT*1.1,1.0),g,(0,-.03,.195),(-.12,.10,0),seg=16),.006); IK(sph(.030,(.03,-.065,.50),icemat('ice_f',IT,1.0),g,seg=10),.005)
    return g
def icebed(loc=(0,0,0),yaw=0,posts=True,pil=True):   # кровать: рама, перина-глыба, балдахин
    g=empty(loc,None,(0,0,yaw)); S_=icemat('ice_s',IT,.95); F_=icemat('ice_f',IT*1.05,1.0,rough=.10); B=icemat('ice_b',IT*.9,.8); IK(box((2.0,2.15,.42),(0,0,.28),B,.04,parent=g,uv=.5),.012); IK(box((1.84,2.0,.22),(0,0,.58),F_,.09,parent=g,seg=4,uv=.6),.010); IK(prism([(-1.05,0),(-1.05,.75),(-.62,.98),(0,1.22),(.62,.98),(1.05,.75),(1.05,0)],.14,B,g,(0,1.10,.30),bevel=.03),.012); IK(torus(.20,.030,(0,1.0,1.02),S_,g,(pi/2,0,0)),.007)
    if posts:
        for x in(-1.0,1.0):
            for y in(-1.05,1.08): IK(loft(srings([(0,.075,.075),(.50,.065,.065),(.62,.095,.095),(.80,.055,.055),(1.70,.045,.045),(2.05,.055,.055),(2.10,.085,.085),(2.16,.04,.04)],2),S_,g,(x,y,.0),seg=14),.008)
        IK(box((2.2,2.35,.12),(0,.0,2.20),S_,.03,parent=g),.010); [IK(tube([(x0,-1.10,2.14),(x0+.17,-1.12,1.99),(x0+.34,-1.10,2.14)],.035,F_,g,smooth=True),.006) for x0 in np_(-1.02,.68,6)]
    if pil: [ipillow(g,(s*.46,.66,.68)) for s in(-1,1)]
    return g
def blueflame(loc,s=1,k=5,power=30):   # нефть горит на ледяных дровах голубым
    m=flamemat(3.3,k,('#1a3cff','#3f9bff','#c8f0ff')); m2=flamemat(5.7,k,('#1a3cff','#3f9bff','#c8f0ff')); g=empty(loc); plane(.62*s,.80*s,(-.08*s,0,.36*s),m,parent=g); plane(.50*s,.62*s,(.14*s,-.05,.28*s),m2,parent=g); L_=light('POINT',(loc[0],loc[1]-.15,loc[2]+.35*s),power,'#5aa8ff',.12)
    def u(t):
        for i,q in enumerate((m,m2)): q.node_tree.nodes['FL'].inputs['Location'].default_value=(i*4.7+.12*math.sin(t*2+i),-t*(1.1+.2*i),i+.35*t)
        L_.data.energy=power*(.85+.18*math.sin(t*11)+.10*math.sin(t*17+1))
    return u
def candle(par=None,loc=(0,0,0),h=.20,power=16,stick=True,col='#ffb050'):
    g=empty(loc,par); IK(cyl(.020,h,(0,0,h/2),mat('#f2ead2',rough=.6,emit=.15,ecol='#ffc070'),g,seg=12),.003); fl=empty((0,0,h),g); sph(.019,(0,0,.036),emat('#ffd070',7),fl,(.62,.62,1.7),10); sph(.010,(0,0,.026),emat('#fff6d8',12),fl,(.7,.7,1.6),8)
    if stick: G=GOLD(.3); IK(loft(srings([(-.16,.075,.075),(-.145,.075,.075),(-.13,.02,.02),(-.05,.018,.018),(-.02,.036,.036),(.012,.030,.030)],2),G,g,seg=16),.003)
    L_=light('POINT',(0,0,h+.10),power,col,.05,parent=g) if power else None; return g,fl,L_
def flick(fl,L_,t,e,on=1): k=(.88+.10*math.sin(t*13)+.06*math.sin(t*23+1)); fl.scale=(on*k,on*k,on*(1.05+.12*math.sin(t*17))) if on>.02 else (.001,)*3; fl.rotation_euler=(.10*math.sin(t*7),.08*math.sin(t*9+1),0); (setattr(L_.data,'energy',e*k*on) if L_ else 0)
# ---------------------------------------------------------------- дверь ледяного дома
def icedoor(w=1.05,h=2.15,wall=True,k=.6):   # петли слева (x=-w/2), створка внутрь (+Y); возвращает пустышку-петлю
    S_=icemat('ice_s',IT*1.0,.9); F_=icemat('ice_f',IT*k*1.6,.9); B=icemat('ice_b',IT*k,.7)
    if wall: [IK(box(sz,l,B,.02,uv=.5),.012) for sz,l in(((3.4,.42,4.2),(-w/2-.18-1.7,0,2.1)),((3.4,.42,4.2),(w/2+.18+1.7,0,2.1)),((w+.4,.42,1.6),(0,0,h+.98)))]
    [IK(box((.20,.54,h+.06),(s*(w/2+.09),-.02,h/2),F_,.03,uv=.7),.010) for s in(-1,1)]; IK(box((w+.58,.60,.24),(0,-.03,h+.12),F_,.03,uv=.7),.010); IK(prism([(-w*.75,0),(0,.42),(w*.75,0)],.34,F_,None,(0,-.10,h+.24),bevel=.02),.010)
    H=empty((-w/2+.01,-.02,0)); P=mat(tex='ice_d',rough=.22,emit=.16,ecol='#5fb0e0'); IK(box((w-.03,.10,h-.02),(w/2-.015,0,h/2),P,.02,parent=H,fit=True),.010); K=mat('#3c3a42',rough=.45,metal=.6); [IK(box((w*.80,.025,.07),(w*.42,-.062,z),K,.008,parent=H),.006) for z in(.42,h-.42)]; [IK(box((w*.60,.03,h*.30),(w/2,-.058,z),icemat('ice_s',IT*.8,.8),.02,parent=H),.007) for z in(h*.36,h*.68)]; IK(torus(.055,.011,(w-.16,-.10,h*.5),GOLD(.3),H,(pi/2,0,0)),.004); return H
def padlock(par=None,loc=(0,0,0),s=1): g=empty(loc,par); g.scale=(s,)*3; K=mat('#5a5560',rough=.35,metal=.75); IK(box((.15,.05,.13),(0,0,-.10),K,.014,parent=g),.005); IK(tube([(-.045,0,-.04),(-.045,0,.03),(0,0,.065),(.045,0,.03),(.045,0,-.04)],.012,K,g,smooth=True),.004); IK(cyl(.016,.010,(0,-.028,-.10),mat('#0c0a0c'),g,(pi/2,0,0),seg=12),.003); return g
def chain(a,b,n=9,sag=.05,r=.026,m=None):   # цепь между точками
    m=m or mat('#5a5560',rough=.35,metal=.75); g=empty(); a,b=V(a),V(b); O=[]
    for i in range(n): u=(i+.5)/n; q=a*(1-u)+b*u+V((0,0,-sag*math.sin(u*pi))); O.append(IK(torus(r,.0075,tuple(q),m,g,(pi/2 if i%2 else 0,0 if i%2 else .2,math.atan2(b.y-a.y,b.x-a.x)),n=14),.003)); O[-1].scale=(1.35,.8,1)
    return g
# ---------------------------------------------------------------- дворец, тронный зал
def palwall(w=9,h=6,y=0,win=(0,2.3),ww=1.5,wh_=2.4):   # стена дворца с большим окном
    Y=mat('#b9812f',tex='limew2',rough=.95,tint='#c98f3e'); W=mat('#efe8d8',rough=.95); x,z=win; [IK(box(sz,l,Y,.02,uv=.35),.012) for sz,l in(((w/2-ww/2,.4,h),(x-ww/2-(w/2-ww/2)/2,y,h/2)),((w/2-ww/2,.4,h),(x+ww/2+(w/2-ww/2)/2,y,h/2)),((ww,.4,z-wh_/2),(x,y,(z-wh_/2)/2)),((ww,.4,h-z-wh_/2),(x,y,z+wh_/2+(h-z-wh_/2)/2)))]
    [IK(box(sz,l,W,.03),.012) for sz,l in(((.22,.56,wh_+.2),(x-ww/2-.08,y-.02,z)),((.22,.56,wh_+.2),(x+ww/2+.08,y-.02,z)),((ww+.7,.66,.22),(x,y-.04,z-wh_/2-.10)),((ww+.7,.62,.22),(x,y-.04,z+wh_/2+.10)))]; IK(prism([(-ww/2-.45,0),(0,.62),(ww/2+.45,0)],.56,W,None,(x,y-.04,z+wh_/2+.20),bevel=.02),.012); IK(box((ww+.6,.30,.10),(x,y-.16,z-wh_/2+.05),snowm(),.05),.008); [IK(box((.42,.24,h),(x+s*(ww/2+1.05),y-.24,h/2),W,.03),.012) for s in(-1,1)]
def drape(x,z,w,h,y,c='#7d1f2c',side=1,n=7): vs=[];fs=[];us=[]; N=n*8; R_=10; [vs.append((side*(w*i/N)*(1-.35*math.sin(j/R_*pi*.55)),.05*math.sin(i/N*n*2*pi),h*(1-j/R_))) or 0 for j in range(R_+1) for i in range(N+1)]; [(fs.append((a:=j*(N+1)+i,a+1,a+N+2,a+N+1)),us.append(((i/N,1-j/R_),((i+1)/N,1-j/R_),((i+1)/N,1-(j+1)/R_),(i/N,1-(j+1)/R_)))) for j in range(R_) for i in range(N)]; o=obj('dr',mesh(vs,fs,us),mat(c,tex='velvet',rough=.95,tint=c),None,(x,y,z)); return IK(o,.008)
def throne(loc=(0,0,0),s=1,yaw=0):   # трон под балдахином
    g=empty(loc,None,(0,0,yaw)); g.scale=(s,)*3; G=GOLD(.30); R_=mat('#7d1f2c',tex='velvet',rough=.9,tint='#a02a38'); [IK(box((2.6-.5*i,1.9-.4*i,.18),(0,-.1+.1*i,.09+.18*i),mat(tex='velvet',tint='#8a2230',rough=.95),.02,parent=g),.012) for i in range(3)]; IK(box((.85,.75,.16),(0,.1,1.0),R_,.05,parent=g),.010); IK(box((.95,.80,.10),(0,.1,.88),G,.02,parent=g),.010); IK(prism([(-.48,0),(-.50,1.15),(-.30,1.42),(0,1.62),(.30,1.42),(.50,1.15),(.48,0)],.12,G,g,(0,.50,.9),bevel=.03),.010); IK(prism([(-.38,.1),(-.40,1.10),(0,1.42),(.40,1.10),(.38,.1)],.05,R_,g,(0,.42,.9),bevel=.02),.007); [IK(box((.10,.70,.10),(s_*.46,.05,1.32),G,.03,parent=g),.008) for s_ in(-1,1)]; [IK(cyl(.05,.50,(s_*.44,-.26,1.08),G,g,seg=10),.007) for s_ in(-1,1)]; [IK(cyl(.045,.40,(s_*.40,y,.70),G,g,seg=10),.007) for s_ in(-1,1) for y in(-.2,.42)]; crown(g,2.52,1.5); return g
def thall(L=16,w=7.4,h=5.6,win=True,k=1.0):   # тёмный тронный зал: окна слева, колонны, паркет
    F_=mat(tex='parquet',rough=.16,spec=.7,tint='#b4b4c4'); floor(w,L+6,F_,(0,L/2-3,0),.45); D_=mat(tex='damr',rough=.95); box((w,.2,h),(0,L,h/2),D_,0,uv=.30); box((.2,L+6,h),(w/2,L/2-3,h/2),D_,0,uv=.30); C=mat('#d8d0c0',tex='marb',rough=.35,tint='#b8b4b0'); G=GOLD(.3)
    n=int(L/3.2); W=mat('#cfc6b4',rough=.9)
    for i in range(n+2):
        y=-2.2+i*3.2; box((.3,1.5,h),(-w/2,y+1.6,h/2),D_,0,uv=.3); box((.3,1.7,1.0),(-w/2,y,.5),D_,0,uv=.3); box((.3,1.7,h-4.6),(-w/2,y,4.6+(h-4.6)/2),D_,0,uv=.3); [IK(box((.36,.06,3.6),(-w/2,y+q,2.8),W,.01),.006) for q in(-.82,0,.82)]; [IK(box((.36,1.7,.06),(-w/2,y,z),W,.01),.006) for z in(1.03,2.2,3.4,4.57)]
    for i in range(n):
        for s in(-1,1): y=1.0+i*3.2; IK(cyl(.22,h-.7,(s*(w/2-.85),y,h/2),C,seg=18),.012); IK(box((.62,.62,.35),(s*(w/2-.85),y,.17),W,.03),.010); IK(loft([(h-.62,.23,.23),(h-.50,.34,.34),(h-.35,.36,.36),(h-.34,.2,.2)],G,None,(s*(w/2-.85),y,0),seg=16),.010)
    box((w,L+6,.2),(0,L/2-3,h+.1),mat('#241a1c'),0)
def mbeam(x,y,z,yaw=0,rx=.55,L=7,r=.75,a=.10,k=.5,c=None): b=beam(None,L,r,(x,y,z),(rx,0,yaw),k,a); return b
# ---------------------------------------------------------------- иней, ползущий от краёв
def frostmat(n='frw',a=0,c='#d9f0ff',k=.55):
    # альфа = узор * порог(рост - расстояние до края - шум)
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; N=nt.nodes.new; o=N('ShaderNodeOutputMaterial'); e=N('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(c),1); e.inputs[1].default_value=k; t=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); uv=N('ShaderNodeTexCoord'); ti=N('ShaderNodeTexImage'); ti.image=image('frostw'); L(uv.outputs['UV'],ti.inputs[0])
    sp=N('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'],sp.inputs[0]); M_=lambda op,a,b=None: (lambda q:(setattr(q,'operation',op),[(L(x,q.inputs[i]) if not isinstance(x,(int,float)) else setattr(q.inputs[i],'default_value',x)) for i,x in enumerate((a,b)) if x is not None],q.outputs[0])[-1])(N('ShaderNodeMath'))
    X=M_('MINIMUM',sp.outputs[0],M_('SUBTRACT',1.0,sp.outputs[0])); Y=M_('MINIMUM',sp.outputs[1],M_('SUBTRACT',1.0,sp.outputs[1])); ds=M_('MINIMUM',X,Y); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=5; L(uv.outputs['UV'],no.inputs['Vector']); g=M_('ADD',ds,M_('MULTIPLY',no.outputs[0],.12)); gr=N('ShaderNodeValue'); gr.name='GR'; gr.outputs[0].default_value=a; d=M_('MULTIPLY',M_('SUBTRACT',gr.outputs[0],g),9.0); cl_=N('ShaderNodeClamp'); L(d,cl_.inputs[0]); al=M_('MULTIPLY',cl_.outputs[0],ti.outputs[1]); L(al,mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def setfrost(o,a): o.data.materials[0].node_tree.nodes['GR'].outputs[0].default_value=a*.62; o.hide_render=a<.01
def dcloud(n,r,seed=1,c='#eef6ff',a=.5,life=1.6):   # облако пыли/снега: u(t от удара, точка, сдвиг)
    R=random.Random(seed); P=[]
    for i in range(n): m=emat(c,1.15 if c in('#ffffff','#fff4e0') else .30,a,tex='puff',alphatex=True).copy(); o=plane(1,1,(0,0,-9),m); o.visible_shadow=False; P.append((o,m,R.uniform(-1,1),R.uniform(-.4,.4),R.uniform(.2,1),R.uniform(.7,1.3)))
    def u(t,loc,k=1,v=(0,0,0)):
        cm=bpy.context.scene.camera.location
        for o,m,x,y,z,s in P:
            q=cl(t/life); e=eo(q); p=V(loc)+V((x*r*(.5+.9*e),y*r*(.4+e),z*r*.55*e))+V(v)*(1-math.exp(-2.5*max(0,t))); o.location=p if t>0 else (0,0,-9); o.rotation_euler=(p-cm).to_track_quat('Y','Z').to_euler(); w=r*s*(.35+.9*e); o.scale=(w,w,w); m.node_tree.nodes['AL'].inputs[1].default_value=a*k*(1-q)**1.2*min(1,t*12) if t>0 else 0
    return u
def armprop(kind='hold',sl='c_bus',skin='skin_n3',side=1,cuff=None,S=None):   # отдельная рука: кисть вниз (-Z), рукав вверх
    g=empty(); S=S or mat('#c99a78',tex=skin,rough=.62,bump=.12); hand(S,side,kind,lambda o,k=1:ink(o,.0045*k)).parent=g; M=sl if not isinstance(sl,str) else mat(tex=sl,rough=.9); IK(loft([(.95,.075,.075),(.40,.062,.062),(.10,.050,.050),(.012,.047,.047),(.008,.03,.03)],M,g,seg=22,cap=False),.005)
    if cuff=='fur': IK(torus(.056,.030,(0,0,.035),mat(tex='curl',rough=1,bump=.5),g),.004)
    return g
