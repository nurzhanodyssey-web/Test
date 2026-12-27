# Blender-кит (bpy, Cycles): сцена, материалы, геометрия, обводка, персонажи-«манекены», свет, камера
import bpy, bmesh, math, random, os, sys
from mathutils import Vector, Matrix, Euler, Quaternion, noise as mnoise
D=os.path.dirname(os.path.abspath(__file__)); T=D+'/tex/'
V=Vector; pi=math.pi
MATS={}; IMGS={}
def reset(w=576,h=1024,spp=14):
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); IMGS.clear()
    s=bpy.context.scene; r=s.render; r.engine='CYCLES'; r.resolution_x=w; r.resolution_y=h; r.resolution_percentage=100
    c=s.cycles; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    try: c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'
    except Exception as e: print(e)
    c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=10; c.volume_bounces=0
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=2; c.sample_clamp_direct=6; c.seed=7; c.use_light_tree=True; c.blur_glossy=1
    r.use_persistent_data=True; r.image_settings.file_format='JPEG'; r.image_settings.quality=96; r.film_transparent=False
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e: print(e)
    s.view_settings.exposure=.45
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; sky('#0a0c12',.3)
    return s
def lin(c):
    if isinstance(c,(tuple,list)): return tuple(c)[:3]
    c=c.lstrip('#'); c=''.join(x*2 for x in c) if len(c)==3 else c; v=[int(c[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def sky(c,k=1):
    n=bpy.context.scene.world.node_tree.nodes; bg=n.get('Background'); bg.inputs[0].default_value=(*lin(c),1); bg.inputs[1].default_value=k
def sky_grad(bot,top,k=1,lo=-.05,hi=.5):
    nt=bpy.context.scene.world.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
    e=rp.color_ramp.elements; e[0].position=max(0,lo); e[0].color=(*lin(bot),1); e[1].position=hi; e[1].color=(*lin(top),1); bg.inputs[1].default_value=k
def image(n):
    if n not in IMGS: IMGS[n]=bpy.data.images.load(n if n.startswith('/') else T+n+('' if '.' in n else '.png'),check_existing=True)
    return IMGS[n]
def mat(color='#808080',tex=None,rough=.75,metal=0,emit=0,ecol=None,etex=None,alpha=1,bump=.0,tint=None,scale=1,name=None,trans=0,ior=1.45,spec=.3,alphatex=False,sheen=0):
    key=str((color,tex,rough,metal,emit,ecol,etex,alpha,bump,tint,scale,trans,ior,spec,alphatex,sheen,name))
    if key in MATS: return MATS[key]
    m=bpy.data.materials.new(name or 'm'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
    b.inputs['Base Color'].default_value=(*lin(color),1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if trans: b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior
    if sheen: b.inputs['Sheen Weight'].default_value=sheen
    if tex:
        ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=image(tex); ti.name='TEX'; out=ti.outputs[0]
        if scale!=1:
            uv=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); sc=scale if isinstance(scale,tuple) else (scale,scale); mp.inputs['Scale'].default_value=(*sc,1); L(uv.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],ti.inputs[0])
        if tint:
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(out,mx.inputs[6]); mx.inputs[7].default_value=(*lin(tint),1); out=mx.outputs[2]
        L(out,b.inputs['Base Color'])
        if alphatex: L(ti.outputs[1],b.inputs['Alpha'])
        if bump:
            bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; L(ti.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    if emit:
        b.inputs['Emission Strength'].default_value=emit; b.inputs['Emission Color'].default_value=(*lin(ecol or color),1)
        if etex:
            te=nt.nodes.new('ShaderNodeTexImage'); te.image=image(etex); te.name='ETEX'; L(te.outputs[0],b.inputs['Emission Color'])
            if scale!=1: L(mp.outputs[0],te.inputs[0])
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    MATS[key]=m; return m
def emat(color,k=1,alpha=1,tex=None,alphatex=False):
    key=('E',color,k,alpha,tex,alphatex); 
    if key in MATS: return MATS[key]
    m=bpy.data.materials.new('e'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new
    o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.name='EM'; e.inputs[0].default_value=(*lin(color),1); e.inputs[1].default_value=k
    if tex:
        ti=nt.nodes.new('ShaderNodeTexImage'); ti.image=image(tex); ti.name='TEX'; L(ti.outputs[0],e.inputs[0])
    if alpha<1 or alphatex:
        t=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); mx.name='MX'; mx.inputs[0].default_value=alpha; L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0])
        if alphatex:
            if alpha<1:
                mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.name='AL'; mu.inputs[1].default_value=alpha; L(ti.outputs[1],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0])
            else: L(ti.outputs[1],mx.inputs[0])
    else: L(e.outputs[0],o.inputs[0])
    MATS[key]=m; return m
def inkmat():
    if 'INK' in MATS: return MATS['INK']
    m=bpy.data.materials.new('ink'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); L=nt.links.new
    o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.004,.003,.003,1); e.inputs[1].default_value=1
    t=nt.nodes.new('ShaderNodeBsdfTransparent'); mx=nt.nodes.new('ShaderNodeMixShader'); g=nt.nodes.new('ShaderNodeNewGeometry'); lp=nt.nodes.new('ShaderNodeLightPath'); s=nt.nodes.new('ShaderNodeMath'); s.operation='SUBTRACT'
    L(lp.outputs['Is Camera Ray'],s.inputs[0]); L(g.outputs['Backfacing'],s.inputs[1]); s.use_clamp=True; L(s.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); MATS['INK']=m; return m
def ink(o,th=.006):
    if not o.data.materials: o.data.materials.append(mat())
    n=len(o.data.materials); o.data.materials.append(inkmat()); md=o.modifiers.new('ink','SOLIDIFY'); md.thickness=th; md.offset=1; md.use_flip_normals=True; md.use_rim=False; md.material_offset=n; md.use_quality_normals=False; return o
# ---------- геометрия ----------
def obj(name,me,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),smooth=True):
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if parent: o.parent=parent
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def empty(loc=(0,0,0),parent=None,rot=(0,0,0)):
    o=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if parent: o.parent=parent
    return o
def mesh(verts,faces,uvs=None):
    me=bpy.data.meshes.new('m'); me.from_pydata(verts,[],faces)
    if uvs:
        uv=me.uv_layers.new(name='UV'); uv.data.foreach_set('uv',[c for f in uvs for p in f for c in p])
    me.update(); return me
def box(size,loc=(0,0,0),m=None,bevel=.01,rot=(0,0,0),parent=None,uv=1.0,fit=False,seg=2):
    x,y,z=[s/2 for s in size]; bm=bmesh.new(); vs=[bm.verts.new(p) for p in [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]]
    L=bm.loops.layers.uv.new('UV')
    for f,(a,b) in (((0,1,5,4),(0,2)),((2,3,7,6),(0,2)),((1,2,6,5),(1,2)),((3,0,4,7),(1,2)),((4,5,6,7),(0,1)),((3,2,1,0),(0,1))):
        fc=bm.faces.new([vs[i] for i in f])
        for l in fc.loops:
            co=l.vert.co; ex=(x,y,z); l[L].uv=((co[a]/(2*ex[a])+.5,co[b]/(2*ex[b])+.5) if fit else (co[a]*uv+.5,co[b]*uv+.5))
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bevel,min(size)*.45),segments=seg,profile=.5,affect='EDGES')
    me=bpy.data.meshes.new('box'); bm.to_mesh(me); bm.free(); o=obj('box',me,m,parent,loc,rot,smooth=False)
    if bevel: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); md=o.modifiers.new('wn','WEIGHTED_NORMAL'); md.keep_sharp=False
    return o
def plane(w,h,loc=(0,0,0),m=None,rot=(0,0,0),parent=None,uv=None,n=1):
    # плоскость XZ, «лицом» к -Y; uv=None — картинка целиком, иначе метры*uv
    vs=[];fs=[];us=[]
    for j in range(n+1):
        for i in range(n+1): vs.append(((i/n-.5)*w,0,(j/n-.5)*h))
    f=lambda i,j:((i/n,j/n) if uv is None else (i/n*w*uv,j/n*h*uv))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1)); us.append((f(i,j),f(i+1,j),f(i+1,j+1),f(i,j+1)))
    return obj('pl',mesh(vs,fs,us),m,parent,loc,rot)
def floor(w,d,m,loc=(0,0,0),uv=1): 
    return obj('fl',mesh([(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)],[(0,1,2,3)],[((-w/2*uv,-d/2*uv),(w/2*uv,-d/2*uv),(w/2*uv,d/2*uv),(-w/2*uv,d/2*uv))]),m,None,loc)
def sph(r,loc=(0,0,0),m=None,parent=None,scale=(1,1,1),seg=20,rot=(0,0,0),half=None):
    vs=[];fs=[];us=[];nr=seg//2
    for j in range(nr+1):
        p=pi*j/nr
        for i in range(seg+1): a=2*pi*i/seg; vs.append((r*math.sin(p)*math.sin(a),-r*math.sin(p)*math.cos(a),r*math.cos(p)))
    lim=nr if not half else nr//2
    for j in range(lim):
        for i in range(seg): a=j*(seg+1)+i; fs.append((a,a+seg+1,a+seg+2,a+1)); us.append(((i/seg,1-j/nr),(i/seg,1-(j+1)/nr),((i+1)/seg,1-(j+1)/nr),((i+1)/seg,1-j/nr)))
    me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if not half else None; bm.to_mesh(me); bm.free()
    o=obj('sph',me,m,parent,loc,rot); o.scale=scale; return o
def loft(rings,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),seg=28,cap=True,uvr=(1,1)):
    # rings: (z, rx, ry, n, cx, cy); перед = -Y, u=0.5 спереди
    vs=[];fs=[];us=[]; N=len(rings); zs=[r[0] for r in rings]; z0,z1=min(zs),max(zs)
    for r in rings:
        z,rx,ry=r[:3]; n=r[3] if len(r)>3 else 2; cx=r[4] if len(r)>4 else 0; cy=r[5] if len(r)>5 else 0
        for i in range(seg+1):
            a=2*pi*i/seg; s,c=math.sin(a),math.cos(a); e=2/n
            vs.append((cx-rx*math.copysign(abs(s)**e,s),cy+ry*math.copysign(abs(c)**e,c),z))
    w=seg+1; vv=lambda z:(z-z0)/(z1-z0+1e-9)*uvr[1]
    for j in range(N-1):
        for i in range(seg):
            a=j*w+i; q=(a,a+1,a+w+1,a+w); u=((i/seg*uvr[0],vv(zs[j])),((i+1)/seg*uvr[0],vv(zs[j])),((i+1)/seg*uvr[0],vv(zs[j+1])),(i/seg*uvr[0],vv(zs[j+1])))
            fs.append(q); us.append(u)
    if cap:
        fs.append(tuple(range(seg-1,-1,-1))); us.append(tuple((.05,.02) for _ in range(seg))); b=(N-1)*w; fs.append(tuple(b+i for i in range(seg))); us.append(tuple((.05,.98) for _ in range(seg)))
    me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    return obj('loft',me,m,parent,loc,rot)
def cyl(r,h,loc=(0,0,0),m=None,parent=None,rot=(0,0,0),r2=None,seg=24,bev=0):
    r2=r if r2 is None else r2; b=min(bev,h*.45)
    R=[(-h/2,r-b,r-b),(-h/2+b,r,r),(h/2-b,r2,r2),(h/2,r2-b,r2-b)] if b else [(-h/2,r,r),(h/2,r2,r2)]
    o=loft(R,m,parent,loc,rot,seg)
    if not b: o.data.polygons.foreach_set('use_smooth',[len(p.vertices)==4 for p in o.data.polygons])
    return o
def tube(pts,r,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),cyc=False,res=3,smooth=False,taper=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True
    if smooth:
        s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u=4; s.use_endpoint_u=True; c.resolution_u=6
    else: s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,(p,q) in enumerate(zip(s.points,pts)): p.co=(*q,1); p.radius=taper(i/(len(pts)-1)) if taper else 1
    s.use_cyclic_u=cyc; s.use_smooth=True
    o=bpy.data.objects.new('tube',c); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: c.materials.append(m)
    if parent: o.parent=parent
    return o
def setpts(o,pts):
    for p,q in zip(o.data.splines[0].points,pts): p.co=(*q,1)
def torus(R,r,loc=(0,0,0),m=None,parent=None,rot=(0,0,0),n=28): return tube([(R*math.cos(2*pi*i/n),R*math.sin(2*pi*i/n),0) for i in range(n)],r,m,parent,loc,rot,cyc=True)
def prism(pts,d,m=None,parent=None,loc=(0,0,0),rot=(0,0,0),bevel=.0):
    # выдавливание контура (x,z) по Y
    n=len(pts); vs=[(x,-d/2,z) for x,z in pts]+[(x,d/2,z) for x,z in pts]; fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    xs=[p[0] for p in pts]; zs=[p[1] for p in pts]; f=lambda i:((vs[i][0]-min(xs))/(max(xs)-min(xs)+1e-9),(vs[i][2]-min(zs))/(max(zs)-min(zs)+1e-9)); us=[[f(i) for i in q] for q in fs]
    me=mesh(vs,fs,us); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=2,profile=.5,affect='EDGES')
    bm.to_mesh(me); bm.free(); return obj('prism',me,m,parent,loc,rot,smooth=False)
def aim(o,a,b,up='Y'):
    d=V(b)-V(a); o.location=a; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('-Z',up)
def inst(src,loc,rot=(0,0,0),scale=1,parent=None):
    o=src.copy(); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3 if isinstance(scale,(int,float)) else scale
    if parent: o.parent=parent
    return o
def group(root):  # все дети -> коллекция для инстансов
    c=bpy.data.collections.new('g'); 
    def add(o):
        c.objects.link(o); [add(k) for k in o.children]
        try: bpy.context.scene.collection.objects.unlink(o)
        except Exception: pass
    add(root); return c
def ginst(c,loc,rot=(0,0,0),scale=1):
    o=bpy.data.objects.new('gi',None); o.instance_type='COLLECTION'; o.instance_collection=c; bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(scale,)*3; return o
# ---------- свет / камера ----------
def light(kind,loc,power,color='#ffffff',size=.3,target=None,spot=60,blend=.5,parent=None):
    l=bpy.data.lights.new('l',kind); l.energy=power; l.color=lin(color)
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    if kind=='SPOT': l.spot_size=math.radians(spot); l.spot_blend=blend
    o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    if parent: o.parent=parent
    if target is not None: o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
    return o
class Cam:
    def __init__(s,lens=35,fstop=None):
        c=bpy.data.cameras.new('c'); s.o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(s.o); bpy.context.scene.camera=s.o; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.lens=lens; c.clip_start=.01; c.clip_end=400; s.c=c
        if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop*2.6; c.dof.focus_distance=2
    def look(s,p,t,roll=0,lens=None,focus=None):
        s.o.location=p; q=(V(t)-V(p)).to_track_quat('-Z','Y'); s.o.rotation_mode='QUATERNION'; s.o.rotation_quaternion=q@Quaternion((0,0,1),roll)
        if lens: s.c.lens=lens
        if focus: s.c.dof.focus_distance=focus
# ---------- математика движения ----------
def cl(x,a=0,b=1): return max(a,min(b,x))
def ss(x,a=0,b=1): x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def eo(x,a=0,b=1): x=cl((x-a)/(b-a)); return 1-(1-x)**3
def ei(x,a=0,b=1): x=cl((x-a)/(b-a)); return x**3
def back(x,a=0,b=1,k=1.7): x=cl((x-a)/(b-a))-1; return 1+(k+1)*x**3+k*x**2
def mix(a,b,k): return a+(b-a)*k if isinstance(a,(int,float)) else tuple(x+(y-x)*k for x,y in zip(a,b))
def nz(t,s=0): return mnoise.noise(V((t,s*7.31+.5,s*3.1)))   # -1..1 плавный шум
def glide(u): return u*.72+.28*(1-(1-u)**2.4)   # камера: чуть быстрее в начале, никогда не стоит

def disc(r,loc=(0,0,0),m=None,parent=None,n=48):   # круг, лицом к -Y, uv как у картинки
    P=[(math.cos(2*pi*i/n),math.sin(2*pi*i/n)) for i in range(n)]; return obj('disc',mesh([(r*a,0,r*b) for a,b in P],[tuple(range(n))],[[(.5+.5*a,.5+.5*b) for a,b in P]]),m,parent,loc)
def srings(R,n=5):   # сглаживание колец лофта (Catmull-Rom)
    out=[]; L=len(R)
    for i in range(L-1):
        p=[R[max(0,i-1)],R[i],R[i+1],R[min(L-1,i+2)]]
        for j in range(n):
            t=j/n; out.append(tuple(max(.001,v) if k else v for k,v in enumerate(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(*[q[:3] for q in p]))))
    return out+[tuple(R[-1][:3])]
