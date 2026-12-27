# Кит серии «Павел I» (1800): Павел, ты — полковой писарь, гренадеры в латунных шапках, офицеры, пустой мундир Киже, канцелярия, перо, проявляющиеся строчки, гроб, кибитка, шлагбаум, Михайловский замок, следы
from ik import *
import numpy as np
from PIL import Image as PImg
SK.update(p1='skin_p1',p2='skin_p2',p3='skin_p3',p4='skin_p4')
GLV='#f1ece0'
def grp(o): return [o]+[q for c in o.children for q in grp(c)]
def orient(o,d,roll=0): o.rotation_mode='QUATERNION'; o.rotation_quaternion=V((0,0,-1)).rotation_difference(V(d).normalized())@Quaternion((0,0,1),roll)
def cam_(c,p,q,roll=0,t=0,a=.006,lens=None,focus=None): h=lambda s,a:V((a*nz(t*.9,s),a*nz(t*.8,s+1),a*nz(t*.85,s+2))); c.look(V(p)+h(0,a),V(q)+h(5,a*.6),roll,lens,focus)
def key(t,K):   # плавный ход по точкам [(время, вектор)]
    if t<=K[0][0]: return V(K[0][1])
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b: return V(p).lerp(V(q),ss(t,a,b))
    return V(K[-1][1])
def shk(t,t0,a=.02,d=9): q=t-t0; return a*math.exp(-q*d)*math.sin(q*88) if q>0 else 0
def pop(t,a,b,o=.08): d=t-b; return ss(t,a,b)+(o*math.exp(-d*9)*math.sin(d*22) if d>0 else 0)
def nolight(l,root):
    co=bpy.data.collections.new('nl'); l.light_linking.receiver_collection=co
    for o in grp(root):
        if o.type!='EMPTY': co.objects.link(o)
    for q in co.collection_objects: q.light_linking.link_state='EXCLUDE'
def aimL(l,tg): l.rotation_euler=(V(tg)-V(l.location)).to_track_quat('-Z','Y').to_euler()
def talk(t,a,b,f=5.2): return cl((t-a)/.06)*cl((b-t)/.08)*(.30+.45*abs(math.sin((t-a)*f*pi))*(.6+.4*math.sin((t-a)*7.3)))
def fast(d=1,g=1,mx_=3): c=bpy.context.scene.cycles; c.diffuse_bounces=d; c.glossy_bounces=g; c.max_bounces=mx_
def setm(o,m): o.data.materials[0]=m
# ---------------------------------------------------------------- люди
def boots(p,c='#15110f',cuff=False):   # высокие чёрные сапоги
    for A,B,f in p.legs: setm(B,mat(c,rough=.30)); cuff and p.I(loft([(.045,.062,.064,2.2),(.03,.074,.076,2.2),(-.05,.066,.068,2.2),(-.055,.05,.05)],mat('#2a211c',rough=.35),B,seg=16),.7)
def gloves(p,c=GLV,cuff=True):
    G=mat(c,rough=.8)
    for i in(0,1):
        for o in grp(p.arm[i][2]):
            if o.type=='MESH' and o.data.materials: setm(o,G)
        if cuff: p.I(loft([(-.155,.052,.052),(-.165,.074,.070),(-.235,.056,.054),(-.24,.04,.04)],G,p.arm[i][1],seg=18),.7)
def cplate(w,z0,z1,tex,par,y0=-.166,bend=1.6,lean=-.03,I=None,th=.014,shape=2.4):   # выпуклый латунный налобник
    nx,nz_=12,16; F=[];uv=[];vs=[]
    hw=lambda u: w*(1-.10*u)*(1-max(0,(u-.50)/.50)**shape)**.5+.004
    for lay in(0,1):
        for j in range(nz_+1):
            u=j/nz_
            for i in range(nx+1): x=(2*i/nx-1)*hw(u); vs.append((x,y0+lean*u+bend*x*x+lay*th,z0+(z1-z0)*u))
    N=(nx+1); L=(nz_+1)*N; f=lambda i:(cl(vs[i][0]/(2*w)+.5),(vs[i][2]-z0)/(z1-z0))
    for j in range(nz_):
        for i in range(nx): a=j*N+i; q=(a,a+1,a+N+1,a+N); F.append(q); uv.append([f(k) for k in q]); b=[k+L for k in q][::-1]; F.append(tuple(b)); uv.append([f(k) for k in b])
    E=[i for i in range(nx+1)]+[j*N+nx for j in range(1,nz_+1)]+[nz_*N+i for i in range(nx-1,-1,-1)]+[j*N for j in range(nz_-1,0,-1)]
    for a,b in zip(E,E[1:]+E[:1]): q=(b,a,a+L,b+L); F.append(q); uv.append([(.02,.02)]*4)
    me=mesh(vs,F,uv); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return (I or (lambda o,k=1:ink(o,.005*k)))(obj('cp',me,mat(tex=tex,rough=.30,metal=.35,spec=.6),par),1)
def mitre(p):   # гренадерская шапка
    H=empty((0,0,0),p.head,(-.05,0,0)); I=p.I; w=.152; I(loft(srings([(.300,w+.012,.150,2.4),(.36,w+.014,.152,2.4),(.48,w-.012,.122,2.2),(.60,w-.060,.080),(.70,.036,.030),(.71,.02,.02)],3),mat('#b3322a',rough=.9),H,seg=28),1); I(loft([(.292,w+.014,.152,2.4),(.297,w+.020,.158,2.4),(.350,w+.022,.160,2.4),(.355,w+.014,.152,2.4)],mat('#efe8d8',rough=.9),H,seg=28),.7); I(sph(.036,(0,-.03,.715),mat('#efe8d8',rough=1),H,seg=12),.7); cplate(.158,.305,.715,'mitre',H,I=I); p.hatg=H; return H
def GRN(i=0,hat=True,**k):   # гренадер
    a=dict(cloth='c_gr',sleeve='c_grs',skin=('p3','p4','n1')[i%3],hair='short',hc=('#4a2c1a','#8a6238','#1c1512')[i%3],leg='#285844',seed=130+i,beard='mustache',brow=1.25,hands=('relax','relax'),kind='coat',fat=(1.04,.96,1.12)[i%3],nose=(1.1,.95,1.25)[i%3]); a.update(k); p=Puppet(**a)
    if hat: mitre(p)
    ucollar(p); queue_(p,p.I); boots(p); return p
def OFP(i=0,hat=True,tail=True,**k):   # офицеры: 0 — старый генерал в белом, 1 — толстый, 2 — молодой худой, 3 — дежурный
    a=dict(cloth=('c_op3','c_op2','c_op1','c_op1')[i],sleeve=('c_op3s','c_op2s','c_op1s','c_op1s')[i],skin=('n2','p1','p3','p4')[i],hair='short',hc='#e9e4da',leg=('#d8d0bc','#23314f','#1d4334','#1d4334')[i],seed=150+i,brow=(1.35,1.0,.95,1.3)[i],hands=('relax','relax'),kind='coat',fat=(.98,1.26,.90,1.06)[i],nose=(1.35,.95,1.1,1.2)[i],old=i==0,headw=(1,1.10,.95,1.02)[i],beard='mustache' if i==0 else None); a.update(k); p=Puppet(**a); wig2(p,'#e9e4da',not hat); tail and queue_(p,p.I,mat('#e9e4da',rough=.85))
    if hat: tricorne(p,trim=('#e2b64a','#e2b64a','#dfe3ea','#dfe3ea')[i])
    ucollar(p); p.I(torus(.125,.017,(0,-.030,1.20),METAL('#cfd6de',.35),p.body,(.35,0,0)),.6); boots(p); return p
def PV(hat=True,**k):   # Павел: курносый, пудреные букли, большая треуголка, белые перчатки; молчит
    a=dict(cloth='c_pv',sleeve='c_pvs',skin='p1',hair='short',hc='#e9e4da',leg='#1f4b38',seed=121,brow=1.05,hands=('relax','relax'),kind='coat',fat=1.04,nose=1.25,eyeR=.055,headw=1.05,h=.94); a.update(k); p=Puppet(**a); I=p.I; f=p.front; wig2(p,'#efeae0',not hat); queue_(p,I,mat('#efeae0',rough=.85)); ucollar(p); boots(p,cuff=True); gloves(p)
    p.nose.scale=(1.18,1.05,.62); p.nose.location=(0,f(.185)-.006,.198); p.nose.rotation_euler=(-.42,0,0); [sph(.0078,(s*.0135,f(.18)-.034,.184),mat('#5a241c',rough=1),p.head,(1,.8,.9),10) for s in(-1,1)]   # вздёрнутый нос с ноздрями
    I(sph(.030,(0,f(.080)+.010,.078),p.S,p.head,(1.25,.8,.55),14),.5); [tube([(s*.050,f(.150,s*.05)-.002,.150),(s*.060,f(.110,s*.06)-.002,.108),(s*.052,f(.075,s*.05)-.002,.072)],.0018,mat('#7a3a2a',rough=1),p.head,smooth=True) for s in(-1,1)]
    [setm(e[-1],mat('#7a6a5a',rough=.8)) for e in p.eyes]
    if hat: tricorne(p,trim='#e2b64a',w=.160)
    return p
def PIS(qe=True,**k):   # ты — полковой писарь: худой, лохматый, круглые очки, кляксы, перо за ухом
    a=dict(cloth='c_ps',sleeve='c_pss',skin='p2',hair='short',hc='#6b4424',leg='#4a463c',seed=101,brow=1.15,hands=('relax','relax'),kind='coat',fat=.88,nose=1.18,eyeR=.055,glasses=True,headw=.97); a.update(k); p=Puppet(**a); I=p.I; r=random.Random(6); w=.147
    for i in range(11): a_=-1.5+3*i/10; x=.135*math.sin(a_); y=-.095*math.cos(a_); I(tube([(x*.75,y*.4,.405),(x*.98+r.uniform(-.02,.02),y*.95,.425+r.uniform(0,.03)),(x*1.12+r.uniform(-.03,.03),y*1.30-.02,.365+r.uniform(-.02,.03))],.026,p.HM,p.head,smooth=True,taper=lambda u:1.1-.75*u),.55)
    I(tube([(-.02,.02,.415),(-.045,-.01,.455),(-.10,-.05,.462)],.020,p.HM,p.head,smooth=True,taper=lambda u:1.1-.75*u),.5); I(tube([(.05,.02,.415),(.085,.01,.445),(.13,-.02,.440)],.020,p.HM,p.head,smooth=True,taper=lambda u:1.1-.75*u),.5)
    if qe: p.qe=quill(p.head,.30); p.qe.location=(.166,-.145,.235); p.qe.rotation_euler=(-1.28,0,-.10)
    return p
def KIZ(gen=True,hat=True,hands=('relax','relax'),**k):   # Киже: мундир, перчатки и шляпа, внутри никого
    a=dict(cloth='c_kz' if gen else 'c_ko',sleeve='c_kzs' if gen else 'c_kos',skin='n2',hair=None,leg='#e6decb',seed=171,hands=hands,kind='coat',fat=1.05); a.update(k); p=Puppet(**a)
    for o in grp(p.neckb): o.hide_render=True
    p.eyes_off=1; ucollar(p); B=mat('#040304',rough=1); cyl(.084,.012,(0,0,1.286),B,p.body,seg=26); p.I(loft([(1.262,.080,.072),(1.302,.086,.078),(1.306,.076,.068),(1.270,.070,.062)],mat('#f4efe4',rough=.9),p.body,seg=26,cap=False),.6); gloves(p); boots(p)
    if hat: H=tricorne(p,trim='#f6f2e6' if gen else '#dfe3ea',w=.158 if gen else .152); sph(.150,(0,0,.330),B,H,(1,.95,.22),18); p.hatk=H
    if gen: p.I(torus(.125,.018,(0,-.030,1.20),GOLD(),p.body,(.35,0,0)),.6)
    return p
def hatfeather(H,c='#f6f2e6'): [IK(tube([(-.05+.03*j,.02,.40),(-.10+.05*j,.03,.54),(-.16+.08*j,.06,.60)],.030,mat(c,rough=1),H,smooth=True,taper=lambda u:.6+.7*math.sin(u*pi)),.004) for j in range(3)]
def GEN1(i=0,**k):   # щёголь в круглой шляпе
    a=dict(cloth='c_gn1',sleeve='c_gn1s',skin='p1',hair='short',hc='#3a2418',leg='#3d3a52',seed=141,brow=1,hands=('relax','relax'),fat=1.02,nose=1.1); a.update(k); p=Puppet(**a); jabot(p); boots(p); return p
def roundhat(par=None,c='#1a181e'): g=empty((0,0,0),par); IK(loft(srings([(0,.262,.262),(.018,.262,.262),(.030,.160,.158),(.20,.150,.148),(.235,.166,.164),(.245,.15,.15),(.246,.02,.02)],3),mat(c,rough=.6),g,seg=34),.006); IK(loft([(.030,.163,.161),(.075,.160,.158)],mat('#8a2a24',rough=.6),g,seg=34,cap=False),.003); return g
def wig2(p,c='#e9e4da',top=False):   # букли по бокам и валик над лбом; top — без шляпы
    M=mat(c,rough=.85); I=p.I
    for s in(-1,1):
        for j in range(3): I(cyl(.029,.112,(s*(.166 if p is not None else 0),-.012,.268-.056*j),M,p.head,(pi/2,0,s*.12),seg=14,bev=.010),.6)
    I(loft(srings([(.285,.160,.110,2.4,0,.040),(.318,.166,.140,2.4,0,.018),(.334,.160,.136,2.4,0,.016)],3),M,p.head,seg=30),.7)
    if top: I(loft(srings([(.300,.166,.120,2.4,0,.034),(.345,.170,.156,2.4,0,.006),(.40,.158,.146,2.3,0,.006),(.436,.10,.09),(.442,.02,.02)],3),M,p.head,seg=30),.9); [I(tube([(-.10+.05*k,-.150,.345),(-.10+.05*k,-.140,.40),(-.09+.045*k,-.06,.440)],.024,M,p.head,smooth=True,taper=lambda u:.8+.4*math.sin(u*pi)),.4) for k in range(5)]
# ---------------------------------------------------------------- перо, бумага, строчки
def quill(par=None,L=.34,c='#f7f2e6',s=1,tip='#1a1c34'):   # кончик в нуле, перо вверх (+Z), опахало в XZ
    g=empty((0,0,0),par); g.scale=(s,)*3; ax=lambda u:(.10*L*u*u,0,L*u); IK(tube([ax(u) for u in np_(0,1,9)],.0042,mat('#e8dcc0',rough=.5),g,taper=lambda u:.45+1.0*math.sin(min(1,u*1.6+.12)*pi*.5)-.75*u),.0016); tube([ax(0),ax(.045)],.0030,mat(tip,rough=.3),g)
    W=lambda u:.115*L*(math.sin(cl((u-.26)/.74)**.72*pi)**.75 if .26<u<1 else 0); U=np_(.27,.995,22); A=[(ax(u)[0]+W(u)*(1.0 if i%6 else .62),ax(u)[2]+.03*L) for i,u in enumerate(U)]; B=[(ax(u)[0]-W(u)*(.80 if i%7 else .50),ax(u)[2]+.03*L) for i,u in enumerate(U)]; IK(prism([(ax(.26)[0],ax(.26)[2])]+A+[(ax(1)[0]+.01*L,1.04*L)]+B[::-1],.0035,mat(c,rough=.95),g),.0022); return g
def inkwell(par=None,loc=(0,0,0),s=1): g=empty(loc,par); g.scale=(s,)*3; IK(loft(srings([(0,.055,.055),(.012,.058,.058),(.05,.050,.050),(.066,.026,.026),(.085,.030,.030),(.088,.022,.022)],3),mat('#2e4a5a',rough=.15,spec=.8),g,seg=20),.0035); cyl(.021,.004,(0,0,.086),mat('#0c0e20',rough=.1),g,seg=16); return g
def sheetp(tex,w,loc,yaw=0,par=None,flat=True,ar=1.414,tilt=0): return plane(w,w*ar,loc,mat(tex=tex,rough=.9,name='pap'+tex),((-pi/2+tilt) if flat else 0,0,yaw) if flat else (tilt,0,yaw),par)
def pstack(loc,n=9,w=.24,seed=1,par=None,top='pr_text'):   # стопка бумаг
    r=random.Random(seed); g=empty(loc,par); z=0
    for i in range(n): h=.010; IK(box((w,w*1.36,h),(r.uniform(-.012,.012),r.uniform(-.012,.012),z+h/2),mat(('#e6d6b0','#dccba2','#efe2c2')[i%3],rough=.95),.002,(0,0,r.uniform(-.10,.10)),g),.002); z+=h
    sheetp(top,w*.98,(0,0,z+.002),r.uniform(-.08,.08),g,ar=1.36); g['h']=z; return g
TLJ=None
def rmat(tex,c='#1a1c36',rough=.32):   # чернила проявляются слева направо; ползунок PR (0..1)
    m=bpy.data.materials.new('ink_'+tex); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new; b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.25
    ti=N('ShaderNodeTexImage'); ti.image=image(tex); uv=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'],ti.inputs[0]); L(uv.outputs['UV'],sp.inputs[0]); pr=N('ShaderNodeValue'); pr.name='PR'; pr.outputs[0].default_value=0
    a=N('ShaderNodeMath'); a.operation='SUBTRACT'; L(pr.outputs[0],a.inputs[0]); L(sp.outputs[0],a.inputs[1]); q=N('ShaderNodeMath'); q.operation='MULTIPLY'; q.use_clamp=True; L(a.outputs[0],q.inputs[0]); q.inputs[1].default_value=60; z=N('ShaderNodeMath'); z.operation='MULTIPLY'; L(q.outputs[0],z.inputs[0]); L(ti.outputs[1],z.inputs[1]); L(z.outputs[0],b.inputs['Alpha']); return m
class TLine:   # рукописная строка на листе: u(k) проявляет долю k; tip(k) — где сейчас кончик пера (мировые координаты)
    def __init__(s,tex,w,par,loc,c='#1a1c36',up=.0015):
        import json; global TLJ; TLJ=TLJ or json.load(open(T+'tl.json')); im=PImg.open(T+tex+'.png').getchannel('A'); s.ar=im.width/im.height; s.w=w; s.h=w/s.ar; s.o=plane(w,s.h,(loc[0],loc[1]-up,loc[2]),rmat(tex,c),parent=par); s.o.visible_shadow=False; a=np.asarray(im.resize((160,int(160/s.ar))),float)/255; ys=np.arange(a.shape[0])[:,None]; m=a.sum(0); s.C=np.where(m>.5,(a*ys).sum(0)/np.maximum(m,1e-3),np.nan); s.E=np.array([(np.ptp(np.where(a[:,i]>.4)[0]) if (a[:,i]>.4).any() else 0) for i in range(160)],float); idx=np.arange(160); ok=~np.isnan(s.C); s.C=np.interp(idx,idx[ok],s.C[ok]); kg=np.hanning(39); kg/=kg.sum(); s.C=np.convolve(np.pad(s.C,19,'edge'),kg,'valid'); k=np.ones(7)/7; s.E=np.convolve(np.pad(s.E,3,'edge'),k,'valid'); s.H=a.shape[0]; s.x0=idx[ok][0]/160; s.x1=(idx[ok][-1]+1)/160; s.u(0)
    def pr(s,k): return s.x0+(s.x1-s.x0)*cl(k)
    def u(s,k): s.o.data.materials[0].node_tree.nodes['PR'].outputs[0].default_value=s.pr(k)+(0 if k>0 else -.1); s.o.hide_render=k<=0
    def tip(s,k,t=0,lift=0):
        q=s.pr(k); i=cl(q*159,0,159); c=np.interp(i,np.arange(160),s.C); e=np.interp(i,np.arange(160),s.E); y=c+.24*min(e,.42*s.H)*math.sin(2*pi*4.4*t);   # перо качается не чаще 4,4 раза в секунду, иначе рука прыгает между кадрами
        bpy.context.view_layer.update(); return s.o.matrix_world@V(((q-.5)*s.w,-.002-lift,(.5-y/s.H)*s.h))
class HandQ:   # рука с пером: ведёт кончик; qd — куда смотрит верх пера, d — куда смотрят пальцы
    def __init__(s,sl='c_pss',skin='skin_p2',sc=1.0,glove=False,L=.36,side=1,c='#f7f2e6'):
        s.g=armprop('hold',sl,skin,side,S=mat(GLV,rough=.8) if glove else None); s.sc=sc; s.g.scale=(sc,)*3; s.q=quill(None,L*sc,c); s.q.rotation_mode='QUATERNION'; s.o=V((-.040*side,-.030,-.128))*sc
        if glove: IK(loft([(.085,.052,.052),(.075,.078,.074),(.005,.054,.052),(.0,.04,.04)],mat(GLV,rough=.8),s.g,seg=18),.004)
    def u(s,tip,qd=(.34,-.30,.90),d=(-.62,.52,-.42),roll=0,tw=0):
        q=V(qd).normalized(); s.q.location=tip; s.q.rotation_quaternion=V((0,0,1)).rotation_difference(q)@Quaternion((0,0,1),tw); orient(s.g,d,roll); s.g.location=V(tip)+q*.085*s.sc-(s.g.rotation_quaternion@s.o)
class Page:   # лист на столе: группа в плоскости XZ (лицом -Y), наклонена на стол
    def __init__(s,tex,w=.62,loc=(0,0,0),tilt=-1.15,yaw=0,ar=1.414): s.g=empty(loc,None,(tilt,0,yaw)); IK(box((w,.004,w*ar),(0,.0025,0),mat('#dccba2',rough=.95),.0,parent=s.g),.002); s.p=plane(w,w*ar,(0,0,0),mat(tex=tex,rough=.92,name='pap'+tex),parent=s.g); s.w=w; s.h=w*ar
    def P(s,x,z,up=0): bpy.context.view_layer.update(); return s.g.matrix_world@V((x*s.w,-up,z*s.h))
# ---------------------------------------------------------------- деньги
def coin(par=None,loc=(0,0,0),rot=(0,0,0),r=.021): return IK(cyl(r,.0052,loc,GOLD(.28),par,rot,seg=18,bev=.001),.0016)
def coins(loc,n,par=None,seed=0,r=.021): R=random.Random(seed); g=empty(loc,par); [coin(g,(R.uniform(-.0022,.0022),R.uniform(-.0022,.0022),.003+.0054*i),r=r) for i in range(n)]; return g
def coinpile(loc,n=40,R0=.11,seed=2,par=None): R=random.Random(seed); g=empty(loc,par); [coin(g,(R0*q*math.cos(a),R0*q*math.sin(a),.004+.062*(1-q)*R.uniform(.5,1)),(R.uniform(-.5,.5),R.uniform(-.5,.5),0)) for q,a in[(math.sqrt(R.random()),R.random()*6.28) for _ in range(n)]]; return g
def pouch(par=None,loc=(0,0,0),s=1,c='#7a3a2c'): g=empty(loc,par); g.scale=(s,)*3; M=mat(c,tex='velvet',rough=.95,tint=c); IK(loft(srings([(0,.045,.040),(.012,.068,.060),(.055,.072,.064),(.095,.040,.036),(.108,.022,.020),(.130,.044,.040),(.138,.040,.036)],3),M,g,seg=20),.004); IK(torus(.024,.006,(0,0,.108),GOLD(),g,n=16),.002); return g
# ---------------------------------------------------------------- мебель, канцелярия
def wdesk(loc=(0,0,0),w=1.5,d=.74,h=.76,yaw=0,cloth=None):   # стол писаря: глухая передняя доска
    g=empty(loc,None,(0,0,yaw)); M=mat(tex='wood_desk',rough=.55,bump=.12,tint='#a88058'); D_=mat(tex='wood_dark',rough=.7); IK(box((w,d,.05),(0,0,h-.025),M,.012,parent=g,uv=.9),.007); IK(box((w-.12,.05,h-.16),(0,-d/2+.07,h/2),D_,.012,parent=g,uv=.8),.007); [IK(box((.08,.08,h-.05),(sx*(w/2-.07),sy*(d/2-.07),(h-.05)/2),D_,.012,parent=g),.006) for sx in(-1,1) for sy in(-1,1)]; [IK(box((w*.40,.03,h*.42),(sx*w*.225,-d/2+.035,h*.47),M,.010,parent=g,uv=.9),.005) for sx in(-1,1)]; return g
def nwin(loc,w=1.05,h=1.45,night=True,snow=True,par=None,yaw=0):   # окно с рамой: ночь и луна или утро
    g=empty(loc,par,(0,0,yaw)); plane(w,h,(0,.022,0),emat('#33528f' if night else '#d9e6f4',.60 if night else 1.5),parent=g); W=mat('#8f7a5c',rough=.8)
    if night: disc(.15,(w*.17,.018,h*.20),emat('#eaf1ff',2.6),g)
    [IK(box(s_,l,W,.012,parent=g),.006) for s_,l in(((w+.24,.16,.12),(0,0,-h/2-.05)),((w+.24,.16,.12),(0,0,h/2+.05)),((.12,.16,h),(-w/2-.05,0,0)),((.12,.16,h),(w/2+.05,0,0)),((.05,.10,h),(0,.02,0)),((w,.10,.05),(0,.02,h*.12)),((w,.10,.05),(0,.02,-h*.22)))]
    if snow: IK(box((w+.05,.12,.05),(0,.05,-h/2+.03),snowm(),.02,parent=g),.004); [snowcap(.10,(s*w*.34,.05,-h/2+.05),g,(1.5,.5,.6),lambda q,k=1:q) for s in(-1,1)]
    return g
def shelfb(loc,w=1.5,n=3,yaw=0,dz=.44): g=empty(loc,None,(0,0,yaw)); D_=mat(tex='wood_dark',rough=.8); [IK(box((w,.30,.045),(0,0,i*dz),D_,.008,parent=g,uv=.8),.006) for i in range(n+1)]; [IK(box((.05,.30,n*dz+.05),(s*w/2,0,n*dz/2),D_,.008,parent=g),.006) for s in(-1,1)]; [plane(w-.08,dz-.05,(.0,-.04+.02*(i%2),i*dz+dz/2),mat(tex='dela',rough=.95,scale=(1 if i%2 else .92,1)),parent=g) for i in range(n)]; return g
def portrait(loc,w=.62,yaw=0,par=None,k=0,tex='port_pv'): 
    g=empty(loc,par,(0,0,yaw)); h=w*1.28; IK(box((w+.14,.05,h+.14),(0,0,0),GOLD(.4),.02,parent=g),.008); plane(w,h,(0,-.028,0),mat(tex=tex,rough=.6,emit=k,ecol='#000',etex=tex) if k else mat(tex=tex,rough=.6),parent=g); return g
def office(win=(-1.25,1.72),port=(.70,1.95),shelf=1.75,k=1,hook=None,back=2.05,ceil=True,wallc='#b8a27c'):   # канцелярия: ночь
    sky('#2a3450',.8*k); W=mat(tex='limew',rough=.95,tint=wallc); floor(7,7,mat(tex='wood_desk',rough=.55,tint='#7a5a40'),(0,0,0),.6); box((7,.12,3.4),(0,back+.06,1.7),W,0,uv=.4); [box((.12,7,3.4),(s*2.75,-.6,1.7),W,0,uv=.4) for s in(-1,1)]; IK(box((7,.06,.9),(0,back-.03,.45),mat(tex='wood_dark',rough=.8),.01,uv=.6),.006); IK(box((7,.09,.06),(0,back-.04,.92),mat(tex='wood_dark',rough=.8),.01),.005)
    if ceil: box((7,7,.12),(0,-.6,3.2),mat(tex='wood_dark',rough=1),0,uv=.5); [IK(box((.20,7,.22),(x,-.6,3.06),mat(tex='wood_dark',rough=.9),.02),.010) for x in(-1.6,0,1.6)]
    if win: nwin((win[0],back-.03,win[1])); light('AREA',(win[0],back-.35,win[1]),22*k,'#7fa8ff',.9,(win[0]*.3,-.5,.8))
    if port: portrait((port[0],back-.05,port[1]))
    if shelf: shelfb((shelf,back-.20,1.05),1.35,3)
    if hook: hook_(hook,back)
def hook_(x,back=2.05,z=1.86): IK(box((.70,.04,.10),(x,back-.03,z),mat(tex='wood_dark',rough=.7),.01),.005); [IK(tube([(x+q,back-.04,z),(x+q,back-.13,z-.02),(x+q,back-.14,z+.05)],.010,METAL('#6a6660',.4),smooth=True),.003) for q in(-.22,0,.22)]
def cset(dz=.76,cx=0,cy=.35,papers=True,cpower=18,cloc=(-.44,-.10),ink_=(.36,-.12),seed=1):   # предметы на столе: свеча, чернильница, стопки
    C=candle(None,(cx+cloc[0],cy+cloc[1],dz+.165),.17,cpower); inkwell(None,(cx+ink_[0],cy+ink_[1],dz)); st=[]
    if papers: st=[pstack((cx+.56,cy+.14,dz),11,.22,seed+2),pstack((cx-.60,cy+.20,dz),16,.21,seed+5)]
    return C,st
# ---------------------------------------------------------------- гроб
HX=[(-.25,1.00),(-.37,.52),(-.24,-1.00),(.24,-1.00),(.37,.52),(.25,1.00)]
def hexring(k=1,d=0): return [(x-math.copysign(d,x),y-math.copysign(d,y)) for x,y in HX]
def grob(par=None,loc=(0,0,0),h=.40,yaw=0,pillow=True):   # гроб вдоль Y, голова к +Y; крышка отдельно
    g=empty(loc,par,(0,0,yaw)); C=mat('#4a2c3c',tex='velvet',rough=.95,tint='#6a4058'); G=GOLD(.3); O,I_=hexring(),hexring(d=.045); n=6; vs=[(x*.90,y*.95,0) for x,y in O]+[(x,y,h) for x,y in O]+[(x,y,h) for x,y in I_]+[(x*.88,y*.93,.05) for x,y in I_]; fs=[tuple(range(n))[::-1]]; us=[[(.5,.5)]*n]
    for a,b in((0,1),(1,2),(2,3)):
        for i in range(n): j=(i+1)%n; q=(a*n+i,a*n+j,b*n+j,b*n+i); fs.append(q); us.append([(vs[k][1]*.5+vs[k][0]*.5,vs[k][2]) for k in q])
    fs.append(tuple(3*n+i for i in range(n))); us.append([(.5,.5)]*n); me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); IK(obj('gr',me,C,g,smooth=False),.008); [IK(tube([(x*1.005,y*1.005,z) for x,y in O],.012,G,g,cyc=True),.003) for z in(h-.02,.10)]
    W=mat('#efe9dc',rough=1); vs=[];fs=[]; nx,ny=12,30
    for j in range(ny+1):
        y=-.92+1.84*j/ny; hw=(.30+(.22-.30)*cl((y-.5)/.45)) if y>.5 else (.20+(.30-.20)*cl((y+.92)/1.42))
        for i in range(nx+1): x=(2*i/nx-1)*hw; vs.append((x,y,.075+.015*math.sin(x*26+y*3)+.012*nz(x*8,y*5)+.11*abs(x/hw)**5))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; fs.append((a,a+1,a+nx+2,a+nx+1))
    obj('cl',mesh(vs,fs),W,g)
    if pillow: IK(box((.38,.27,.10),(0,.70,.16),W,.045,parent=g,seg=4),.004)
    for s in(-1,1):
        for y in(-.55,.15): IK(torus(.055,.011,(s*(.345 if y>0 else .295),y,h*.52),G,g,(0,pi/2,0),n=16),.003)
    return g
def lid(par=None,loc=(0,0,0)):   # крышка: центр внизу
    g=empty(loc,par); C=mat('#4a2c3c',tex='velvet',rough=.95,tint='#6a4058'); G=GOLD(.3)
    def slab_(k0,k1,z0,z1): R=[(z0,k0),(z1,k1)]; vs=[(x*k,y*(1-(1-k)*.45),z) for z,k in R for x,y in HX]; fs=[tuple(range(6))[::-1],tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)]; me=mesh(vs,fs,[[(vs[k][0],vs[k][1]*.5) for k in f] for f in fs]); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return IK(obj('ld',me,C,g,smooth=False),.008)
    slab_(1.05,1.05,0,.06); slab_(1.0,.52,.06,.20); IK(tube([(x*1.055,y*1.03,.03) for x,y in HX],.012,G,g,cyc=True),.003); IK(box((.055,1.10,.02),(0,.0,.208),G,.006,parent=g),.003); IK(box((.30,.055,.02),(0,.24,.208),G,.006,parent=g),.003); return g
def trestle(y,h=.52): W=mat(tex='wood_dark',rough=.8); IK(box((.92,.09,.07),(0,y,h-.035),W,.01),.006); [IK(box((.06,.06,h),(s*.38,y+q*.10,h/2-.03),W,.008,(q*.20,0,0)),.005) for s in(-1,1) for q in(-1,1)]
# ---------------------------------------------------------------- улица, заставы, замок
def shlag(loc=(0,0,0),L=4.6,yaw=0):   # шлагбаум: поворот вокруг столба; a — угол подъёма
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='budka',rough=.85); IK(box((.24,.24,1.25),(0,0,.62),mat(tex='wood_dark',rough=.8),.02,parent=g),.008); H=empty((0,-.16,1.02),g); IK(cyl(.060,L,(L/2-.55,0,0),W,H,(0,pi/2,0),seg=14),.007); IK(box((.34,.22,.30),(-.62,0,-.02),mat('#5a5a62',rough=.7),.03,parent=H),.007); IK(box((.16,.16,.95),(L-.75,-.05,.47),mat(tex='wood_dark',rough=.8),.02,parent=g),.007); return g,H
def verstp(loc=(0,0,0),yaw=0): g=empty(loc,None,(0,0,yaw)); IK(box((.26,.26,2.5),(0,0,1.25),mat(tex='verst',rough=.85),.02,parent=g,fit=True),.010); IK(box((.36,.36,.10),(0,0,2.54),mat('#8a2a24',rough=.8),.02,parent=g),.008); IK(box((1.60,.09,.58),(.30,-.19,2.02),mat(tex='sibir',rough=.85),.0,parent=g,fit=True),.010); snowcap(.20,(0,0,2.60),g,(1,1,.5),lambda q,k=1:ink(q,.006)); snowcap(.16,(.55,-.19,2.31),g,(3.0,.5,.5),lambda q,k=1:ink(q,.006)); return g
def kibitka(loc=(0,0,0),yaw=0,hood=True,horse=1,driver=True,c='#6a4428'):   # сани с верхом, едут в -Y
    g=empty(loc,None,(0,0,yaw)); W=mat(tex='wood_desk',rough=.8,tint=c); D_=mat('#2a1a14',rough=.7); IK(loft(srings([(0,.46,.92,3),(.06,.52,1.0,3),(.40,.58,1.08,3),(.46,.58,1.08,3),(.47,.50,1.0,3)],2),W,g,(0,0,.24),seg=26),.010); [IK(tube([(s*.44,-1.55,.66),(s*.44,-1.45,.20),(s*.44,-1.0,.05),(s*.44,1.1,.05)],.035,D_,g,smooth=True),.007) for s in(-1,1)]
    if hood:
        n=10; vs=[];fs=[]
        for q,y in((1,-.05),(1,1.02),(.93,1.02),(.93,-.05)):
            for i in range(n+1): a=pi*i/n; vs.append((-.60*q*math.cos(a),y,.68+.78*q*math.sin(a)))
        for j in range(4):
            for i in range(n): b=((j+1)%4)*(n+1); fs.append((j*(n+1)+i,j*(n+1)+i+1,b+i+1,b+i))
        me=mesh(vs,fs); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); IK(obj('hd',me,mat('#5a4632',tex='fur_b',rough=1,tint='#8a6a4a'),g),.010); plane(1.14,.76,(0,1.0,1.02),mat('#1c1410',rough=1),(0,0,0),g); [snowcap(.26,(x,.45,1.44+.02*math.cos(x)),g,(1.3,1.7,.28),lambda q,k=1:ink(q,.006)) for x in(-.12,.15)]
    H=None
    if horse: H=Horse((0,-2.55,0),0,'#4a2c1c','#120c0a',1.0,.010); H.root.parent=g; IK(tube([(-.42,-1.0,.55),(-.42,-2.3,.85),(-.36,-3.2,1.05)],.025,W,g,smooth=True),.005); IK(tube([(.42,-1.0,.55),(.42,-2.3,.85),(.36,-3.2,1.05)],.025,W,g,smooth=True),.005); IK(tube([(-.36,-3.15,1.05),(-.34,-3.17,1.7),(0,-3.2,2.02),(.34,-3.17,1.7),(.36,-3.15,1.05)],.032,mat('#b3322a',rough=.6),g,smooth=True),.006); IK(loft([(0,.05,.05),(.05,.035,.035),(.09,.012,.012)],GOLD(.3),g,(0,-3.2,1.86),seg=12),.004)
    d_=None
    if driver: d_=MZ(0,line=.007); d_.root.parent=g; d_.root.location=(0,-.72,.16); d_.body.location.z=-.30; [hide(x,True) for A in d_.legs for x in A]; d_.sitz=-.30
    return g,H,d_
def castle(par=None,loc=(0,0,0),s=1,e=1.4,tex='zamok'):   # Михайловский замок: красно-розовый, портик, обелиски, золотой шпиль
    g=empty(loc,par); g.scale=(s,)*3; C=mat('#c9694c',rough=.95); W=mat('#e9dcc4',rough=.95); G=GOLD(.30); Z=mat(tex=tex,rough=.95,emit=e,ecol='#000',etex=tex+'_e'); IK(box((24,8,9),(0,4,4.5),C,.05,parent=g),.04); [plane(8.6,8.6,(sx*7.7,-.03,4.5),Z,parent=g) for sx in(-1,1)]; IK(box((6.6,1.4,9.6),(0,-.3,4.8),C,.05,parent=g),.04); plane(4.0,4.6,(0,-1.03,6.6),mat(tex=tex,rough=.95,emit=e,ecol='#000',etex=tex+'_e',scale=(.43,.5)),parent=g); IK(box((2.2,.3,3.6),(0,-1.05,1.8),mat('#1a141a'),.05,parent=g),.03); IK(loft([(0,1.1,.2),(.01,1.1,.2)],mat('#1a141a'),g,(0,-1.1,3.6),(pi/2,0,0),seg=24),.02)
    [IK(cyl(.24,5.2,(sx*q,-1.25,6.4),W,g,seg=14),.02) for sx in(-1,1) for q in(2.1,2.75)]; IK(prism([(-3.6,0),(0,1.7),(3.6,0)],1.5,W,g,(0,-.4,9.6),bevel=.04),.035); IK(prism([(-2.8,.22),(0,1.35),(2.8,.22)],.2,mat('#b3322a',rough=.9),g,(0,-1.16,9.6)),.02); [IK(loft([(0,.55,.55,8),(.3,.55,.55,8),(.4,.34,.34,8),(5.2,.20,.20,8),(5.8,.02,.02)],W,g,(sx*4.3,-1.6,0),seg=16),.03) for sx in(-1,1)]; IK(box((24.6,8.6,.5),(0,4,9.2),W,.05,parent=g),.03)
    IK(cyl(1.7,2.2,(-8.2,3.0,10.4),C,g,seg=20),.03); IK(loft([(11.5,1.9,1.9),(11.7,1.9,1.9),(12.6,1.2,1.2),(13.4,.5,.5),(21,.04,.04)],G,g,(-8.2,3.0,0),seg=18),.03); [IK(box((24.8/12-.3,.5,.30),(-12.2+24.8*(i+.5)/12,-.15,9.55),snowm(),.10,parent=g),.012) for i in range(12) if abs(i-5.5)>2]; return g
def sole(par=None,loc=(0,0,0),yaw=0,s=1,m=None,rim=True,left=1):   # след сапога на снегу, носком к -Y
    g=empty(loc,par,(0,0,yaw)); g.scale=(s*left,s,s); M=m or mat('#6d86b4',rough=1); P=[(.052*math.cos(a),-.055+.090*math.sin(a)) for a in np_(pi,2*pi,12)]+[(.050,-.02),(.036,.03)]+[(-.036,.03),(-.050,-.02)]; H_=[(.036*math.cos(a),.075+.040*math.sin(a)) for a in np_(0,2*pi,15)[:-1]]
    for Q in(P,H_): obj('so',mesh([(x,y,.004) for x,y in Q],[tuple(range(len(Q)))]),M,g); rim and obj('r',tube([(x*1.10,y+(y-.0)*.05,.004) for x,y in Q],.011,snowm(),g,cyc=True).data,None,g) if 0 else (rim and tube([(x*1.13,y*1.05,.003) for x,y in Q],.010,snowm(),g,cyc=True))
    return g
def steps2(pts,yaw=0,s=1.0,dx=.10,rim=True):   # дорожка следов: чередует ноги
    c1=group(sole(None,rim=rim)); return [ginst(c1,(x+(dx if i%2 else -dx)*math.cos(yaw),y+(dx if i%2 else -dx)*math.sin(yaw),.012),(0,0,yaw),s) for i,(x,y) in enumerate(pts)]
def marching(p,t,rate=2.2,amp=.26,arm=1):   # строевой шаг: прямая нога, отмашка
    ph=t*rate; b=p.walk(ph,amp,False); a=math.sin(ph*2*pi)*arm; p.L=V((-.25,-.04+.20*a,.78+.05*abs(a))); return b
def shoulderarms(p,m,yaw=0):   # ружьё на левое плечо (в кадре справа), рука под приклад
    s=p.root.scale.x; R_=Matrix.Rotation(p.root.rotation_euler.z,3,'Z'); L=p.root.location; b=p.body.location.z; m.rotation_mode='XYZ'; m.location=V(L)+R_@V((.255*s,-.13*s,(.80+b)*s)); m.rotation_euler=(.10,.02,p.root.rotation_euler.z); p.R=V((.25,-.17,.80)); p.eh=[V((-.5,.6,-.4)),V((.8,.6,-.4))]
class Scroll:   # разворачивающийся свиток: u(длина развёрнутого); верх в нуле, вниз по -Z, лицом к -Y
    def __init__(s,tex,w,H,par=None,loc=(0,0,0),r=.026,n=72):
        s.H,s.r,s.n,s.w=H,r,n,w; s.g=empty(loc,par); vs=[(x*w/2,0,0) for i in range(n+1) for x in(-1,1)]; fs=[(2*i+2,2*i+3,2*i+1,2*i) for i in range(n)]; us=[[(0,1-(i+1)/n),(1,1-(i+1)/n),(1,1-i/n),(0,1-i/n)] for i in range(n)]; s.o=obj('scr',mesh(vs,fs,us),mat(tex=tex,rough=.9,name='scroll'),s.g); G=GOLD(.3); s.rod=IK(cyl(.013,w+.07,(0,.004,.006),G,s.g,(0,pi/2,0),seg=12),.003); [IK(sph(.022,(q*(w/2+.04),.004,.006),G,s.g,seg=12),.003) for q in(-1,1)]; s.b=IK(cyl(.012,w+.05,(0,0,0),G,s.g,(0,pi/2,0),seg=12),.003); s.u(.05)
    def u(s,U,sw=0):
        me=s.o.data
        for i in range(s.n+1):
            a=i/s.n*s.H
            if a<=U: y,z=-sw*(a/s.H)**2,-a
            else: q=min((a-U)/s.r,40); rr=s.r*(1-.010*q); y,z=-sw*(U/s.H)**2-rr*(1-math.cos(q)),-U-rr*math.sin(q)
            me.vertices[2*i].co=(-s.w/2,y,z); me.vertices[2*i+1].co=(s.w/2,y,z)
        me.update(); s.b.location=(0,-sw*(U/s.H)**2-s.r*.9,-U); k=max(.012,s.r*(1-.8*U/s.H))/.012; s.b.scale=(k*.8,k*.8,1)
