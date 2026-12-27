# Гаити-кит: собака, макуты, дома, хижины, пальмы, дворец, огонь, дождь-поверхности
from props import *
from ceau_shots import *
SH.clear()
SK.update(d1='skin_d1',d2='skin_d2',d3='skin_d3')
# ---------------------------------------------------------------- материалы
def washmat(ref,name,white='limew',tex='fur_b'):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new; N=nt.nodes.new
    tc=N('ShaderNodeTexCoord'); tc.object=ref; mp=N('ShaderNodeMapping'); mp.name='MP'; L(tc.outputs['Object'],mp.inputs[0]); no=N('ShaderNodeTexNoise'); no.name='NO'; no.inputs['Scale'].default_value=1; no.inputs['Detail'].default_value=2.5; L(mp.outputs[0],no.inputs['Vector'])
    sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0]); my=N('ShaderNodeMath'); my.operation='MULTIPLY'; my.name='KY'; L(sp.outputs[1],my.inputs[0]); my.inputs[1].default_value=0; mz=N('ShaderNodeMath'); mz.operation='MULTIPLY'; mz.name='KZ'; L(sp.outputs[2],mz.inputs[0]); mz.inputs[1].default_value=0
    kn=N('ShaderNodeMath'); kn.operation='MULTIPLY'; kn.name='KN'; L(no.outputs[0],kn.inputs[0]); kn.inputs[1].default_value=1
    a1=N('ShaderNodeMath'); L(my.outputs[0],a1.inputs[0]); L(mz.outputs[0],a1.inputs[1]); a2=N('ShaderNodeMath'); L(a1.outputs[0],a2.inputs[0]); L(kn.outputs[0],a2.inputs[1])
    th=N('ShaderNodeMath'); th.operation='SUBTRACT'; th.name='TH'; th.inputs[0].default_value=-9; L(a2.outputs[0],th.inputs[1]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=14; mu.inputs[2].default_value=.5; mu.use_clamp=True; L(th.outputs[0],mu.inputs[0])
    t1=N('ShaderNodeTexImage'); t1.image=image(tex); t2=N('ShaderNodeTexImage'); t2.image=image(white); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(mu.outputs[0],mx.inputs[0]); 
    br=N('ShaderNodeMix'); br.data_type='RGBA'; br.blend_type='MULTIPLY'; br.inputs[0].default_value=1; L(t1.outputs[0],br.inputs[6]); br.inputs[7].default_value=(1.1,1.05,1.35,1); L(br.outputs[2],mx.inputs[6]); L(t2.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    rm=N('ShaderNodeMath'); rm.operation='MULTIPLY_ADD'; rm.inputs[1].default_value=.18; rm.inputs[2].default_value=.58; L(mu.outputs[0],rm.inputs[0]); L(rm.outputs[0],b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.5
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.02; L(t1.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def flamemat(seed=0,k=9,cols=('#c81a02','#ff5a08','#ffb428')):
    k=min(k,9)*.16
    # мультяшное пламя: ступенчатые языки, маска ползёт вверх (узел FL.location.y)
    m=bpy.data.materials.new('flame'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new; N=nt.nodes.new
    o=N('ShaderNodeOutputMaterial'); e=N('ShaderNodeEmission'); t=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); uv=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.name='FL'; mp.inputs['Scale'].default_value=(3.2,1.5,1); mp.inputs['Location'].default_value=(seed*3.7,0,seed); no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=2; L(uv.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],no.inputs['Vector'])
    sp=N('ShaderNodeSeparateXYZ'); L(uv.outputs['UV'],sp.inputs[0]); cx=N('ShaderNodeMath'); cx.operation='SUBTRACT'; L(sp.outputs[0],cx.inputs[0]); cx.inputs[1].default_value=.5; ax=N('ShaderNodeMath'); ax.operation='ABSOLUTE'; L(cx.outputs[0],ax.inputs[0]); px=N('ShaderNodeMath'); px.operation='MULTIPLY'; L(ax.outputs[0],px.inputs[0]); px.inputs[1].default_value=1.15
    h=N('ShaderNodeMath'); h.operation='MULTIPLY_ADD'; L(sp.outputs[1],h.inputs[0]); h.inputs[1].default_value=.95; L(px.outputs[0],h.inputs[2]); f=N('ShaderNodeMath'); f.operation='SUBTRACT'; n2=N('ShaderNodeMath'); n2.operation='MULTIPLY_ADD'; L(no.outputs[0],n2.inputs[0]); n2.inputs[1].default_value=1.7; n2.inputs[2].default_value=-.16; L(n2.outputs[0],f.inputs[0]); L(h.outputs[0],f.inputs[1])
    rp=N('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; E=rp.color_ramp.elements; E[0].position=0; E[0].color=(*lin(cols[0]),1); E[1].position=.16; E[1].color=(*lin(cols[1]),1); q=E.new(.34); q.color=(*lin(cols[2]),1); L(f.outputs[0],rp.inputs[0]); L(rp.outputs[0],e.inputs[0]); e.inputs[1].default_value=k
    al=N('ShaderNodeMath'); al.operation='MULTIPLY'; al.inputs[1].default_value=22; al.use_clamp=True; L(f.outputs[0],al.inputs[0]); L(al.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
class Fire:
    def __init__(s,items,k=8,face=0):   # items: (x,y,z,w,h)
        s.P=[]
        for i,(x,y,z,w,h) in enumerate(items):
            m=flamemat(i*1.31,k); o=plane(w,h,(x,y,z+h/2),m,(0,0,face)); s.P.append((m,1.05+.35*((i*7)%5)/5,i))
    def u(s,t):
        for m,v,i in s.P: m.node_tree.nodes['FL'].inputs['Location'].default_value=(i*4.7+.12*math.sin(t*2+i),-t*v,i+.35*t)
# ---------------------------------------------------------------- собака
class Dog:
    # мордой к -Y; root на земле
    def __init__(p,loc=(0,0,0),yaw=0,band=True,s=1,line=.0055,seed=0,eye='#d99a26'):
        p.root=empty(loc,None,(0,0,yaw)); p.root.scale=(s,)*3; p.body=empty((0,0,.5),p.root); p.seed=seed; p.ref=empty((0,0,0),p.body); M=p.M=washmat(p.ref,'dogfur'); I=lambda o,k=1: ink(o,line*k); K=mat('#060506',rough=.12,spec=.8)
        R=[(-.37,.05,.06,2.2,0,.03),(-.33,.10,.115,2.3,0,.02),(-.22,.128,.14,2.4,0,.0),(-.02,.118,.125,2.4,0,.012),(.16,.142,.17,2.4,0,-.012),(.28,.128,.165,2.3,0,.0),(.36,.08,.10,2.2,0,.03),(.385,.03,.04,2,0,.04)]
        t=I(loft(R,M,p.body,(0,0,0),(pi/2,0,0),seg=28)); t.modifiers.new('ss','SUBSURF').render_levels=1; t.modifiers.move(1,0); p.torso=t
        p.nk=empty((0,-.27,.07),p.body); n=I(loft([(-.06,.095,.115,2.2),(.08,.085,.10,2.2),(.20,.078,.088,2.2),(.27,.05,.06,2)],M,p.nk,(0,0,0),(.52,0,0),seg=20)); H=p.head=empty((0,-.125,.24),p.nk)
        # череп-«брусок», как у людей серии
        HR=[]
        for i in range(13): u=i/12; k=(1-abs(2*u-1)**3.2)**(1/2.4) if 0<u<1 else .02; HR.append((-.09+.235*u,.125*k*(1.04-.10*u),.118*k,2.6))
        I(loft(HR,M,H,seg=30),1.1); I(loft([(-.02,.074,.066,2.5),(.05,.078,.070,2.5),(.15,.068,.058,2.6),(.215,.060,.050,2.5),(.232,.035,.028,2.2),(.236,.01,.01)],M,H,(0,-.075,-.012),(pi/2+.06,0,0),seg=24)); I(sph(.036,(0,-.306,.040),K,H,(1.2,.7,.85),16),.7)
        p.jaw=empty((0,-.09,-.055),H); I(loft([(0,.050,.020,2.4),(.12,.046,.017,2.4),(.165,.03,.012,2.2),(.17,.01,.006)],M,p.jaw,(0,0,0),(pi/2,0,0),seg=16),.7); p.tong=I(box((.05,.12,.012),(0,-.12,.016),mat('#c9525c',rough=.35),.006,parent=p.jaw),.5)
        tube([(0,-.300,.018),(0,-.298,-.012),(.028,-.27,-.030),(.05,-.2,-.036)],.003,K,H); tube([(0,-.298,-.012),(-.028,-.27,-.030),(-.05,-.2,-.036)],.003,K,H)
        p.eyes=[]; white=mat('#f3eee2',rough=.3,emit=.06,ecol='#f3eee2')
        for x in(-1,1):
            e=empty((x*.058,-.108,.072),H); e.scale=(1,.6,1.05); er=.042; I(sph(er,(0,0,0),white,e,seg=20),.9); pu=empty((0,0,0),e); sph(er*.64,(0,-er*.66,0),mat(eye,rough=.25,emit=.12,ecol=eye),pu,(1,.6,1),16); sph(er*.40,(0,-er*.90,0),K,pu,(1,.55,1),14); sph(er*.14,(-er*.18,-er*1.12,er*.22),emat('#ffffff',1.6),pu,seg=8)
            lid=I(sph(er*1.1,(0,0,0),M,e,seg=18,half=True),.7); lid.rotation_euler=(-.7,0,0); p.eyes.append((e,pu,lid)); I(tube([(x*(-.028),0,.0),(x*.0,0,.010),(x*.03,0,-.002)],.010,M,H,(x*.058,-.120,.128)),.5)
        p.ears=[]
        for x in(-1,1):
            g=empty((x*.088,.015,.115),H); I(loft([(0,.045,.026,2.2),(.05,.047,.022,2.2),(.12,.032,.015,2.1),(.168,.012,.009,2)],M,g,(0,0,0),(0,x*.30,0),seg=14),.9); prism([(-.022,.02),(.022,.02),(.004,.13)],.006,mat('#5a3a3c',rough=.8),g,(x*.008,-.021,.0),(0,x*.30,0)); p.ears.append(g)
        p.tail=I(tube([(0,.0,0)]*7,.026,M,p.body,(0,.35,.05),smooth=True,taper=lambda u:1.15-.75*u),.9); p.tailp(0)
        p.leg=[]
        for i,(x,y) in enumerate(((-.085,-.235),(.085,-.235),(-.085,.255),(.085,.255))):
            f=i<2; A=I(loft([(.05,.03,.04),(.02,.055 if f else .062,.070 if f else .088,2.2),(-.12,.044,.052 if f else .06,2.2),(-.25,.034,.036,2.1),(-.265,.02,.02)],M,p.root,seg=16),.9); B=I(loft([(.02,.02,.02),(0,.033,.036,2.1),(-.18,.028,.029,2.1),(-.215,.024,.024)],M,p.root,seg=14),.9); F=I(loft([(0,.036,.052,2.4),(.02,.038,.056,2.4),(.045,.03,.04,2.2,0,.008),(.06,.018,.02,2,0,.012)],M,p.root,seg=16),.8); p.leg.append((A,B,F,V((x,y,-.02 if f else .0)),f))
        p.band=None
        if band:
            C=mat('#c41c22',rough=.8,emit=.05,ecol='#c41c22'); g=p.band=empty((0,-.055,.10),p.nk,(.52,0,0)); I(torus(.098,.021,(0,0,0),C,g),.7); I(prism([(-.085,.0),(.085,0),(.0,-.15)],.014,C,g,(0,-.118,.0),(-.42,0,0),bevel=.003),.7); g.scale=(1,1.12,1)
        p.stand(0); p.wash(-9)
    def wash(p,th,ky=0,kz=0,kn=1,scale=(6,6,6),off=0):
        n=p.M.node_tree.nodes; n['TH'].inputs[0].default_value=th; n['KY'].inputs[1].default_value=ky; n['KZ'].inputs[1].default_value=kz; n['KN'].inputs[1].default_value=kn; n['MP'].inputs['Scale'].default_value=scale; n['MP'].inputs['Location'].default_value=(off,0,0)
    def tailp(p,sw=0,up=.6,cur=.5):
        pts=[]; x=y=z=0
        for i in range(7): u=i/6; pts.append((sw*.16*u**1.3*1.5,y,z)); a=up+cur*u; y+=.075*math.cos(a); z+=.075*math.sin(a)
        setpts(p.tail,pts)
    def place(p,feet):   # feet: (x,y,z) в осях root
        B=Matrix.Translation(p.body.location)@p.body.rotation_euler.to_matrix().to_4x4()
        for (A,Bq,F,h,fr),(fx,fy,fz) in zip(p.leg,feet):
            a=B@h; f=V((fx,fy,fz+.055)); d=f-a; l1,l2=.245,.215; L=min(d.length,(l1+l2)*.998); d=d.normalized()*L; f=a+d; k=(l1*l1-l2*l2+L*L)/(2*L); hh=math.sqrt(max(0,l1*l1-k*k)); e=V((0,1,.0)) if fr else V((0,-1,0)); dn=d.normalized(); e=(e-dn*e.dot(dn)).normalized(); E=a+dn*k+e*hh; aim(A,a,E); aim(Bq,E,f); F.location=(f.x,f.y-.016,f.z-.055); F.rotation_euler=(cl(fz*5,0,1.1)*(1 if fr else 1),0,0)
    def stand(p,t,h=.5):
        p.hp=0; p.nk.rotation_euler=(0,0,0); p.body.location=(0,0,h+.004*math.sin(t*3)); p.body.rotation_euler=(0,0,0); p.place([(-.088,-.245,0),(.088,-.245,0),(-.088,.285,0),(.088,.285,0)])
    def sit(p,t=0):
        p.body.location=(0,.06,.375+.003*math.sin(t*3)); p.body.rotation_euler=(-.82,0,0); p.nk.rotation_euler=(.62,0,0); p.hp=.22; B=Matrix.Translation(p.body.location)@p.body.rotation_euler.to_matrix().to_4x4(); p.place([(-.075,-.20,0),(.075,-.20,0),(-.15,.02,0),(.15,.02,0)]); p.tailp(.5*math.sin(t*6),.75,-.2)
    def run(p,ph,amp=.27,k=1,w=0):
        # галоп: ph в циклах
        q=ph*2*pi; bob=.055*math.sin(q+.6); pit=.17*math.sin(q+2.2); k*=1-w; pit*=k; p.hp=0; p.body.location=(0,0,.50+bob*k); p.body.rotation_euler=(pit,0,.03*math.sin(q)*k); p.torso.scale=(1,1,1+.05*math.sin(q+.5)) 
        def ft(o,cy):
            u=(ph+o)%1
            if u<.38: return cy-amp+2*amp*(u/.38),0
            v=(u-.38)/.62; return cy+amp-2*amp*ss(v),.17*math.sin(v*pi)**.8
        F=[]
        for i,(x,cy,o) in enumerate(((-.085,-.27,.0),(.085,-.27,.10),(-.085,.27,.52),(.085,.27,.62))): y,z=ft(o,cy); F.append(mix(V((x,y,z)),V((x*1.03,-.245 if cy<0 else .285,0)),w))
        p.place(F); p.nk.rotation_euler=(.30*(1-w)-pit*.8,0,0); p.head.rotation_euler=(-.12*(1-w)-pit*.35,0,0); fl=.45+.35*math.sin(q-.9); [setattr(g,'rotation_euler',(mix(-.55-fl*.6,-.4,w),0,0)) for g in p.ears]; p.tailp(.25*math.sin(q)*(1-w),mix(.25+.35*math.sin(q+1),.6,w),.45); p.jaw.rotation_euler=((.38+.1*math.sin(q*2))*(1-w),0,0)
    def trot(p,ph,amp=.15):
        q=ph*2*pi; p.body.location=(0,0,.50+.014*math.cos(q*2)); p.body.rotation_euler=(.02*math.sin(q*2),0,.03*math.sin(q)); F=[]
        for x,cy,o in((-.085,-.25,0),(.085,-.25,.5),(-.085,.28,.5),(.085,.28,0)):
            u=(ph+o)%1; F.append((x,cy-amp+2*amp*u/.55,0) if u<.55 else (x,cy+amp-2*amp*ss((u-.55)/.45),.09*math.sin((u-.55)/.45*pi)))
        p.place(F); p.tailp(.3*math.sin(q),.6,.4); p.nk.rotation_euler=(.05+.04*math.sin(q*2),0,0)
    def face(p,t,look=(0,0),yaw=0,pitch=0,roll=0,lid=.0,jaw=0,ear=0,blink=True):
        b=0
        if blink: per=1.9; q=(t+p.seed*.63+.4)%per; b=max(0,1-abs(q-.09)/.075) if q<.18 else 0
        for e,pu,L in p.eyes: pu.rotation_euler=(look[1]*.6,0,look[0]*.62); L.rotation_euler=(-.7+max(lid,b)*1.5,0,0)
        p.head.rotation_euler=(pitch+getattr(p,'hp',0)+.03*nz(t*.7,p.seed),roll+.04*nz(t*.5,p.seed+2),yaw+.05*nz(t*.6,p.seed+1)); p.jaw.rotation_euler=(jaw+.0,0,0); tw=max(0,nz(t*2.3,p.seed+5)-.35)*1.2
        for i,g in enumerate(p.ears): g.rotation_euler=(ear+tw*(i==0),0,0)
# ---------------------------------------------------------------- люди
STAND=dict(ly=0,lz=0,ry=0,rz=0,hip=.76,L=(-.30,-.22,1.0),R=(.30,-.22,1.0),z=0)
def run(p,ph,amp=.36,lean=.30,pose=None,w=0):
    # w: 0 — бег, 1 — поза pose; всё смешивается непрерывно
    q=ph*2*pi; pose={**STAND,**(pose or {})}
    def foot(u):
        u%=1
        if u<.36: return -amp*.95+2*amp*.95*(u/.36),0
        v=(u-.36)/.64; return amp*.95-1.90*amp*ss(v)+.10*amp*math.sin(v*2*pi)*-1,.33*math.sin(v**.85*pi)**1.5
    l=foot(ph); r=foot(ph+.5); bob=.045*math.sin(q*2+.9); m=lambda x,y: mix(x,y,w)
    p.stand(ly=m(l[0],pose['ly']),lz=m(l[1],pose['lz']),ry=m(r[0],pose['ry']),rz=m(r[1],pose['rz']),hip=m(.73+bob,pose['hip'])); p._bob=m(bob-.03,pose['z']); p.body.location.z=p._bob
    c=math.sin(q+.35); p.L=mix(V((-.25,-.12-.30*c,1.00+.10*c)),V(pose['L']),w); p.R=mix(V((.25,-.12+.30*c,1.00-.10*c)),V(pose['R']),w); p.eh=[V((-.35,.9,-.35)),V((.35,.9,-.35))]
def runlive(p,t,ph,lean=.30,look=(0,0),yaw=0,pose=None,w=0,plean=0,**k):
    run(p,ph,k.pop('amp',.36),lean,pose,w); q=ph*2*pi; L=mix(lean,plean,w); p.live(t,look,k.pop('lid',.02),yaw=yaw,lean=L,twist=.16*math.sin(q+.35)*(1-w),side=.03*math.sin(q)*(1-w),pitch=-L*.75+.03*math.sin(q*2)*(1-w),dz=p._bob,k=.35,**k)
def strawhat(p,w=.152,sc=1):
    g=empty((0,0,0),p.head); c=mat('#cfa85c',tex='straw',rough=.9,bump=.3); I=lambda o,k=1: ink(o,p.line*k); I(loft(srings([(.350,.02,.02),(.349,.20,.20),(.338,.305,.30),(.352,.315,.31),(.366,.215,.21),(.372,w+.022,.165),(.43,w+.004,.150),(.475,w-.018,.135),(.488,w-.07,.09),(.490,.02,.02)],3),c,g,seg=34)); cyl(w+.019,.034,(0,0,.388),mat('#8e161c',rough=.8),g,seg=30).scale=(1,.95,1); g.rotation_euler=(-.07,0,0); g.scale=(sc,)*3; p.hatg=g; return g
def shades(p,k=1.0,rough=.03):
    ez=p.ez; f=p.front; G=mat('#050508',rough=rough,spec=1.0); F=mat('#0a090a',rough=.35); I=lambda o,q=1: ink(o,p.line*q); g=empty((0,0,0),p.head)
    for s in(-1,1):
        o=I(loft([(-.004,.050,.040,2.7),(.0,.060,.049,2.7),(.012,.061,.050,2.7),(.018,.054,.043,2.7)],G,g,(s*.064,f(ez)-.036,ez-.002),(pi/2,0,s*.10),seg=24),.6); I(tube([(s*.122,f(ez)-.030,ez+.014),(s*.160,-.05,ez+.018),(s*.162,.04,ez+.01)],.007,F,g),.4)
    I(tube([(-.016,f(ez)-.048,ez+.016),(.016,f(ez)-.048,ez+.016)],.008,F,g),.4); p.shg=g; return g
def MAC(i=0,**k):
    a=dict(cloth='c_mac',skin=('d2','d1','d3')[i%3],hair='short',hc='#0d0a09',kind='uniform',leg='#2c4569',seed=11+i,beard=('mustache',None,None)[i%3],scarf='#b01c22',brow=1.2,hands=('fist','fist')); a.update(k); p=Puppet(**a); strawhat(p); shades(p); return p
def ME(**k): a=dict(cloth='c_hyou',skin='d1',hair='short',hc='#120d0b',seed=1,kind='uniform',leg='#4a4238',collar='#e2b45a',eyeR=.054); a.update(k); return Puppet(**a)
def DOC(hat=True,**k):
    a=dict(cloth='c_doc',skin='d2',hair='grey',hc='tex',brow=1.25,old=True,seed=4,eyeR=.046,collar='#efeadf',headw=1.0,line=.006,glasses=True,hands=('relax','relax')); a.update(k); p=Puppet(**a); H=p.head
    [setattr(q.material_slots[0],'material',mat(tex='c_docs',rough=.85)) for A_ in p.arm for q in A_[:2]]
    p.tuft=[o for o in H.children_recursive if o.type in('CURVE','MESH') and any(sl.material==p.HM for sl in o.material_slots) and max((o.matrix_basis@V(q)).z for q in o.bound_box)>.405 and max(abs((o.matrix_basis@V(q)).x) for q in o.bound_box)>.05]
    if hat:
        c=mat('#121116',rough=.75); g=p.hatg=empty((0,0,0),H); I=lambda o,q=1: ink(o,p.line*q); I(loft(srings([(.362,.02,.02),(.361,.17,.17),(.352,.238,.235),(.366,.248,.245),(.378,.18,.178),(.384,.166,.166),(.46,.160,.156),(.535,.158,.152),(.560,.145,.138),(.566,.02,.02)],3),c,g,seg=34)); cyl(.170,.038,(0,0,.402),mat('#5a0f16',rough=.6),g,seg=30).scale=(1,.99,1)
    return p
def BARBO(hat=False,sh=False,**k):
    a=dict(cloth='c_barbo',skin='d3',hair='short',hc='#15100e',beard='mustache',seed=7,collar='#d9d2c0',brow=1.35,eyeR=.047,hands=('relax','relax'),nose=1.1); a.update(k); p=Puppet(**a); H=p.head; S=mat('#e0a58c',rough=.7); tube([(.082,p.front(.33,.082)-.004,.325),(.090,p.front(.27,.09)-.006,.285),(.086,p.front(.20,.086)-.004,.205),(.074,p.front(.15,.074)-.003,.155)],.0042,S,H,taper=lambda u:.5+math.sin(u*pi)); 
    [ink(prism([(-.016,0),(.016,0),(.010,-.045),(-.010,-.045)],.02,p.HM,H,(0,p.front(.05)-.004,.055),bevel=.004),.003)]
    if sh: shades(p)
    return p
# ---------------------------------------------------------------- город
def ghouse(k,w=5.2,d=5,h=5.4,e=2.2):
    g=empty(); n='gh%d'%k; M=mat(tex=n,rough=.9,emit=e,ecol='#000',etex=n+'_e',bump=.05); T_=mat(tex='tin',rough=.55,bump=.2); W=mat('#e9dfc6',rough=.8)
    o=box((w,d,h),(0,0,h/2),M,0,parent=g,fit=True); ink(o,.03); ink(prism([(-w/2-.5,h-.02),(w/2+.5,h-.02),(0,h+2.1)],d+.9,T_,g,bevel=0),.03); ink(prism([(-w/2+.1,h),(w/2-.1,h),(0,h+1.72)],.08,mat(tex='shack_b' if k%2 else 'shack_r',rough=.9),g,(0,-d/2-.28,0)),.02)
    B=box((w+.3,1.35,.14),(0,-d/2-.66,h*.505),W,.02,parent=g); ink(B,.02)
    for x in np_(-w/2+.08,w/2-.08,4): ink(cyl(.055,h*.5,(x,-d/2-1.25,h*.25),W,g,seg=8),.012); ink(cyl(.045,h*.46,(x,-d/2-1.25,h*.74),W,g,seg=8),.012)
    box((w+.1,.06,.07),(0,-d/2-1.25,h*.505+.85),W,.01,parent=g); 
    for x in np_(-w/2+.1,w/2-.1,19): box((.045,.03,.8),(x,-d/2-1.25,h*.505+.44),W,0,parent=g)
    ink(prism([(-w/2-.3,h*.98),(w/2+.3,h*.98),(w/2+.3,h*.955)]+[(w/2+.3-(w+.6)*(i+.5)/12,h*.955-(.18 if i%2 else 0)) for i in range(12)]+[(-w/2-.3,h*.955)],.06,W,g,(0,-d/2-1.28,0)),.012); return group(g)
def np_(a,b,n): return [a+(b-a)*i/(n-1) for i in range(n)]
def shack(k=0,lit=True,w=3.4,d=3,h=2.5):
    g=empty(); M=mat(tex=('shack','shack_b','shack_r')[k%3],rough=.95,bump=.2); D_=mat(tex='planksd' if 0 else 'wood_dark',rough=.7); ink(box((w,d,h),(0,0,h/2),M,0,parent=g,uv=.42),.022); r=ink(box((w+.7,d+.9,.07),(0,-.1,h+.17),mat(tex='tin',rough=.5,bump=.25),0,rot=(.10,0,0),parent=g,uv=.45),.022); ink(box((.86,.06,1.9),(-.65,-d/2-.02,.95),D_,.01,parent=g),.014); ink(box((.92,.08,.80),(.85,-d/2-.0,1.42),mat('#cbbb95',rough=.8),.01,parent=g),.012); box((.74,.02,.62),(.85,-d/2-.045,1.42),emat('#ffb052',3.0) if lit else mat('#14161c',rough=.3),0,parent=g); [box((.05,.03,.64),(.85+q,-d/2-.06,1.42),mat('#3a2a1e'),0,parent=g) for q in(-.18,.0,.18)]
    [ink(box((.26,.3,.16),(x,-.3+.5*x,h+.33),mat('#6a6662',rough=1),.03,parent=g),.012) for x in(-.8,.7)]; return group(g)
def palm(h=6,seed=0,lean=.8):
    g=empty(); r=random.Random(seed); T_=mat('#5b4634',tex='wood_dark',rough=1); G=mat('#2f5a34',rough=.65); G2=mat('#3f7340',rough=.65); P=[(lean*(u**1.8),0,h*u) for u in np_(0,1,7)]; ink(tube(P,.13,T_,g,smooth=True,taper=lambda u:1.25-.55*u),.025)
    for i in range(11):
        a=i/11*2*pi+r.uniform(-.2,.2); L=r.uniform(2.0,2.7); dr=r.uniform(.7,1.25); vs=[];fs=[]; n=9
        for j in range(n+1):
            u=j/n; R=L*(u-.10*u*u); z=.75*math.sin(u*1.5)*L*.28-dr*u*u*1.25; w=.30*math.sin(min(1,u*1.08+.04)*pi)**.7*(1 if j%2 else .62)+.01; cx,cy=math.cos(a)*R,math.sin(a)*R; nx,ny=-math.sin(a),math.cos(a); vs+=[(cx+nx*w,cy+ny*w,z-.14*w/.3),(cx,cy,z),(cx-nx*w,cy-ny*w,z-.14*w/.3)]
        for j in range(n): b=j*3; fs+=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
        o=obj('fr',mesh(vs,fs),G if i%2 else G2,g,(lean,0,h),smooth=False); ink(o,.02)
    return group(g)
def lamp(loc,power=260,color='#ffb35c',h=3.6,on=1,yaw=0):
    g=empty(loc,None,(0,0,yaw)); M=mat('#1c1b20',rough=.5); ink(cyl(.05,h,(0,0,h/2),M,g,seg=10),.012); tube([(0,0,h),(.25,0,h+.18),(.5,0,h+.10)],.03,M,g); ink(loft([(-.10,.17,.17),(0,.05,.05),(.02,.02,.02)],M,g,(.5,0,h+.10),seg=16),.01); sph(.075,(.5,0,h-.02),emat(color,22) if on else M,g)
    if on: light('POINT',(.5,0,h-.12),power,color,.12,parent=g)
    return g
def moon(loc,r=1.6): sph(r,loc,emat('#dfe8ff',3.2)); plane(r*7,r*7,(loc[0],loc[1]+.5,loc[2]),emat('#8fb0ff',.5,.35,tex='glow',alphatex=True))
def nightsky(k=.5,bot='#2a3f74',top='#070b1c'): sky_grad(bot,top,k,0,.42)
def moonlight(p=1.3,rot=None,c='#9db9ff'): return light('SUN',(0,0,20),p,c,.05,rot or (6,5,0))
def ground(w=60,d=80,loc=(0,0,0),wet=True,tex='cobble',uv=.38): return floor(w,d,mat(tex=tex,rough=.30 if wet else .8,bump=.55,spec=.6 if wet else .3),loc,uv)
def street(y0=-6,n=5,half=3.4,seed=0,lamps=True,palms=True,gap=6.1,lp=300,sh=0):
    r=random.Random(seed); C=[ghouse(k) for k in(1,2,3,4)]; S=[shack(0),shack(1,False),shack(2)] if sh else []; Pm=palm(7,1) if palms else None; Hx=[]
    for i in range(n):
        for s in(-1,1):
            y=y0+i*gap; 
            if sh and r.random()<sh: ginst(S[r.randrange(3)],(s*(half+1.8),y,0),(0,0,-s*pi/2+0),1.12)
            else: ginst(C[(i+(s>0)*2+seed)%4],(s*(half+4.0),y,0),(0,0,-s*pi/2*-1*-1))
            if palms and (i+(s>0))%2==0: ginst(Pm,(s*(half+.9),y+gap/2,0),(0,0,r.uniform(0,6)),r.uniform(.8,1.05))
            if lamps and (i+(s>0))%2: lamp((s*half,y+gap/2,0),lp,yaw=0 if s<0 else pi)
    return C
def beam(parent,L=6,r=1.1,loc=(0,0,0),rot=(0,0,0),k=.55,a=.16,power=0,spot=30):
    # луч фонаря: конус-объём из скрещённых плоскостей + SPOT; светит вдоль -Y
    g=empty(loc,parent,rot); m=emat('#ffe8b8',k,a,tex='beam',alphatex=True).copy()
    for q in range(3): o=plane(r*2,L,(0,0,0),m,parent=empty((0,-L/2,0),g,(0,q*pi/3,0)),rot=(-pi/2,0,0)); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    l=light('SPOT',(0,.0,0),power,'#ffe3ac',.04,None,spot,.35,parent=g) if power else None
    if l: l.rotation_euler=(pi/2,0,pi)
    return g,m,l
def torch(parent,loc=(0,0,0),rot=(0,0,0),power=220,L=6,r=1.1,a=.16,spot=30):
    g=empty(loc,parent,rot); M=mat('#3a3c42',rough=.3,metal=.7); ink(cyl(.022,.16,(0,.04,0),M,g,(pi/2,0,0),bev=.004),.004); ink(cyl(.036,.05,(0,-.06,0),M,g,(pi/2,0,0),bev=.008),.004); cyl(.029,.006,(0,-.087,0),emat('#fff0c8',45),g,(pi/2,0,0)); beam(g,L,r,(0,-.1,0),a=a,power=power,spot=spot); return g
def hold(p,i,o,off=(0,-.03,0)):   # предмет в кисти: повторяет точку кисти в осях body
    def u(d): h=p.L if i==0 else p.R; o.location=V(h)+V(off); o.rotation_euler=(V(d)-V(h)).to_track_quat('-Y','Z').to_euler()
    return u
def palacehaiti(loc=(0,0,0)):
    g=empty(loc); M=mat(tex='palais',rough=.7,emit=1.6,ecol='#000',etex='palais_e'); W=mat('#e8e4d8',rough=.7); B=lambda s,l,m=M,f=True: ink(box(s,l,m,0,parent=g,fit=f),.05)
    B((34,9,8.6),(0,0,4.3)); [B((7.5,11,9.4),(x,-.6,4.7),mat(tex='palais',rough=.7,emit=1.6,ecol='#000',etex='palais_e',scale=(.25,1))) for x in(-15,15)]; B((9,12,10),(0,-1.2,5),mat(tex='palais',rough=.7,emit=1.6,ecol='#000',etex='palais_e',scale=(.25,1)))
    for x,r,z in((-15,3.1,9.4),(0,4.0,10),(15,3.1,9.4)): ink(cyl(r*1.02,1.1,(x,-.8,z+.5),W,g,seg=30),.05); ink(sph(r,(x,-.8,z+1.0),W,g,(1,1,1.0),28),.06); ink(cyl(r*.24,1.0,(x,-.8,z+1.0+r+.3),W,g,seg=14),.04); ink(sph(r*.25,(x,-.8,z+1.8+r),W,g,seg=14),.04); cyl(.05,2.6,(x,-.8,z+3+r),mat('#444'),g,seg=6)
    [ink(cyl(.42,7.6,(x,-8.2,4.4),W,g,seg=14),.04) for x in(-3.4,-1.15,1.15,3.4)]; ink(box((9.4,3.2,.9),(0,-8.1,8.6),W,.05,parent=g),.04); ink(prism([(-5,9.0),(5,9.0),(0,11.3)],3.4,W,g,(0,-8.1,0)),.05); [box((10+i*.9,1.0+i*.8,.24),(0,-9.6-i*.4,.86-i*.24),W,.02,parent=g) for i in range(4)]
    return g
