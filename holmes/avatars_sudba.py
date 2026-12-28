# аватарки «Рулетка судьбы»: python3 avatars_sudba.py имя [размер] [сэмплы]; потом avatars_sudba.py post
import sys
from avatars import *
pl=lambda r,a:(r*math.sin(a),r*math.cos(a))
def crown(g,m,s=1): 
    P=[(-.5,-.32),(.5,-.32),(.60,.30),(.27,.02),(0,.46),(-.27,.02),(-.60,.30)]; IK(prism([(x*s,z*s) for x,z in P],.05,m,g,bevel=.008),.006); [IK(sph(.085*s,(x*s,-.02,z*s),m,g,seg=14),.004) for x,z in((.60,.33),(0,.50),(-.60,.33))]; [sph(.055*s,(x*s,-.03,-.19*s),mat('#e02a20',rough=.15,emit=.4),g,(1,.5,1),12) for x in(-.27,0,.27)]
def skull(g,m,s=1):
    H=[(.50*math.cos(a)*s,(.12+.44*math.sin(a))*s) for a in[pi*i/18-.25 for i in range(22)]]; P=H+[(-.30*s,-.20*s),(-.27*s,-.48*s),(.27*s,-.48*s),(.30*s,-.20*s)]; IK(prism(P,.05,m,g,bevel=.006),.006); K=mat('#0a0406',rough=.8); [disc(.145*s,(q*.21*s,-.032,.08*s),K,g) for q in(-1,1)]; prism([(-.06*s,-.16*s),(.06*s,-.16*s),(0,-.04*s)],.066,K,g); [box((.022*s,.066,.16*s),(x*s,0,-.40*s),K,0,parent=g) for x in(-.13,0,.13)]
def wheel3(par=None,R=1.0,N=8,turn=0,hub=.30,ic=.21,icons=True):
    g=empty((0,0,0),par); W=empty((0,0,0),g,(0,turn,0)); G=mat('#e8ae3c',rough=.22,metal=.7,emit=.06,ecol='#ffb040'); C=(mat('#d01a18',rough=.35),mat('#17131a',rough=.35)); IV=mat('#fff2dc',rough=.4,emit=.10,ecol='#ffe8c8'); GD=mat('#ffb01e',rough=.2,metal=.35,emit=.16,ecol='#ff9a10')
    for i in range(N):
        a0,a1=2*pi*(i-.5)/N,2*pi*(i+.5)/N; prism([(0,0)]+[pl(R*.9,a0+(a1-a0)*k/14) for k in range(15)],.08,C[i%2],W); IK(tube([(pl(hub,a0)[0],-.05,pl(hub,a0)[1]),(pl(R*.9,a0)[0],-.05,pl(R*.9,a0)[1])],.016,G,W),.005)
        if icons: x,z=pl(R*.655,2*pi*i/N); h=empty((x,-.075,z),W,(0,2*pi*i/N,0)); (skull if i%2==0 else crown)(h,IV if i%2==0 else GD,ic*(2.0 if i%2==0 else 1.75))
    IK(torus(R*.95,.07,(0,-.02,0),G,g,(pi/2,0,0),n=72),.012); [sph(.027,(pl(R*.95,2*pi*i/24)[0],-.09,pl(R*.95,2*pi*i/24)[1]),emat('#fff0b0',9),g,seg=12) for i in range(24)]; return g,W,G
def pointer(g,R,G,s=1): IK(prism([(-.13*s,R+.10*s),(.13*s,R+.10*s),(0,R-.23*s)],.09,mat('#ffca1e',rough=.25,emit=.22,ecol='#ffb010'),g,(0,-.16,0),bevel=.012),.014); IK(sph(.05*s,(0,-.21,R+.03*s),mat('#e02018',rough=.15,emit=.6),g,seg=16),.006)
def lit(z=0,e=1): light('AREA',(-1.4,-3.2,z+1.8),62*e,'#fff0dc',1.2,(0,0,z)); light('AREA',(1.8,-2.2,z-.8),22*e,'#ff5a30',.8,(0,0,z))
def bg(z=0,e=260): sky('#140406',.3); box((10,.1,10),(0,1.4,z),mat('#a01c16',rough=.95),0); light('POINT',(0,.75,z),e,'#ff2010',.3)
def oko():   # колесо судеб, в центре живой глаз
    bg(0,34); g,W,G=wheel3(turn=0,hub=.34); pointer(g,1.0,G); IK(torus(.335,.062,(0,-.10,0),G,g,(pi/2,0,0),n=60),.010); k=empty((0,-.13,0),g); k.scale=(9.6,)*3; E=Eye(k,(0,0,0)); hide(E.g,0); E.set(0,.0,.14); lit(); c=Cam(80); c.look((0,-5.0,0),(0,0,.02),0)
def glyadit():   # тень в шляпе выглядывает из-за колеса, держит его руками
    bg(.5,45); g,W,G=wheel3(turn=2*pi/8*0,hub=.10); IK(cyl(.13,.14,(0,-.06,0),G,g,rot=(pi/2,0,0),seg=36),.01); p=AXM(hands=('hold','hold')); glint(p,4); p.root.scale=(1.75,)*3; p.root.location=(0,.42,-1.42); p.stand(); p.live(.3,(0,-.25),.06,blink=False,k=0,pitch=.10); p.solve(); lit(.2)
    for s in(-1,1):
        for j in range(4): a=s*(.50+.115*j); x,z=pl(.95,a); o=IK(sph(.055,(x,-.075,z),mat(GLV_,rough=.5),g,(1,1.15,1.9),14,(0,a,0)),.007)
    light('AREA',(-1.6,.9,2.2),80,'#ff3018',.6,(0,.4,1.3)); light('AREA',(1.6,.9,2.2),80,'#ff5a20',.6,(0,.4,1.3)); c=Cam(68); c.look((0,-5.0,.65),(0,0,.52),-.04)
def ostrie():   # крупно: стрелка застыла между короной и черепом
    bg(.6,34); g,W,G=wheel3(turn=pi/8,hub=.2); pointer(g,1.0,G,1.15); lit(.6,1.1); c=Cam(128); c.look((0,-5.0,.62),(0,0,.66),.0)
def hozyain():   # Холмс-крупье, за головой колесо как нимб
    bg(1.7,22); H=empty((0,1.15,1.70)); g,W,G=wheel3(H,.86,N=8,hub=.1,turn=0,ic=.155); g.location=(0,0,0); pointer(g,.86,G,.9); p=HO(); moust(p); put(p,0,-.05,0,.04); p.stand(); p.live(.3,(0,0),.02,blink=False,k=0,pitch=.08,roll=.05); smirk(p,1.15); p.solve(); light('AREA',(-.6,-1.4,2.4),30,'#ffe8c8',.5,(0,-.05,1.65)); light('AREA',(0,-1.5,2.9),20,'#fff0dc',.8,(0,1.1,1.75)); c=Cam(56); c.look((0,-1.75,1.55),(0,1.1,1.74),0)
if __name__=='__main__':
    n=sys.argv[1]
    if n=='post':
        from avatars_post import base,ring,A,S; from PIL import Image,ImageDraw
        L=[(k,ring(base(k,1.08,1.08)) if k!='oko' else base(k,1.08,1.08)) for k in('oko','glyadit','ostrie','hozyain')]; O=Image.new('RGB',(4*380,520),(18,18,20))
        for k,(n,i) in enumerate(L):
            i.save(f'{A}sudba_{k+1}_{n}.png')
            for s,x,y in((350,15+k*380,15),(110,135+k*380,390)): m=Image.new('L',(4*s,4*s),0); ImageDraw.Draw(m).ellipse([0,0,4*s-1,4*s-1],fill=255); O.paste(i.resize((s,s),Image.LANCZOS),(x,y),m.resize((s,s),Image.LANCZOS))
        O.save(f'{A}sudba_preview.png'); sys.exit()
    Sz=int(sys.argv[2]); s=reset(Sz,Sz,int(sys.argv[3])); s.cycles.use_light_tree=False; s.view_settings.exposure=.45; globals()[n](); bpy.context.view_layer.update(); s.render.threads_mode='FIXED'; s.render.threads=1; s.render.filepath=f'{D}/../assets/avatars/raw_{n}.png'; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
