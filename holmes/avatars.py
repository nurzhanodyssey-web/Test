# аватарки канала: python3 avatars.py имя [размер] [сэмплы] -> ../assets/avatars/raw_имя.png (потом avatars_post.py)
import sys
from shots import *
def back(c='#ff2010',e=420,z=1.75):   # тёмная стена с красным заревом за головой
    sky('#140406',.25); box((8,.1,8),(0,2.6,1.5),mat('#a02a20',rough=.95),0); light('POINT',(0,1.75,z),e,c,.25)
def rim(x=0,y=.6,z=1.7,e=70): [light('AREA',(s*1.15,y+.55,z+.25),e,c,.5,(x,y,z)) for s,c in((-1,'#ff3018'),(1,'#ff5a20'))]
def grin():
    back(e=34); p=HO(); moust(p); put(p,0,.6,0); p.stand(); p.live(.3,(0,0),.02,blink=False,k=0,pitch=.10,roll=.06); smirk(p,1.15); p.solve(); rim(e=45); A_(26,-.5,-1.2,2.3,.5,'#ffe0b8',(0,.6,1.65)); A_(5,.5,-1.0,.9,.3,'#ff4020',(0,.6,1.6)); c=Cam(80); c.look((0,-1.05,1.52),(0,.6,1.655),.05)
def shade():
    back(e=60); p=AXM(); glint(p,5); put(p,0,.6,0); p.stand(); p.live(.3,(0,0),.12,blink=False,k=0,pitch=.08); p.solve(); rim(e=60,z=1.75); c=Cam(70); c.look((0,-1.05,1.60),(0,.6,1.71),-.06)
def eye():
    sky('#140406',.3); d=door(None,1.6,2.4,inside=True,knob=False); d.location=(-.8,.5,0); g=empty((0,.40,1.6)); g.scale=(6,6,6); B=BRS(); IK(torus(.044,.0125,(0,-.012,0),B,g,(pi/2,0,0)),.0022); E=Eye(g,(0,-.004,0)); hide(E.g,0); E.set(0,0,.10); [setattr(o,'location',o.location) for o in E.l]; light('AREA',(-.7,-1.2,2.4),16,'#ffe0b0',.4,(0,.4,1.6)); light('AREA',(.8,-1.0,1.0),20,'#ff2410',.4,(0,.4,1.6)); c=Cam(58); c.look((0,-1.0,1.6),(0,.4,1.6),0)
def capsule():
    s,row,pos,LT,wn,O=rouset(1); row.location.x=pos(9); O['door'].rotation_euler=(0,0,-.0); O['key'].hide_render=True; hide(O['key'],1); K=mat('#050406',rough=.9); p=HO(hat=True); hide(p.mst,1) if hasattr(p.mst,"children") else None
    for o in grp(p.root):
        if o.type in('MESH','CURVE'): [o.data.materials.__setitem__(j,K) for j in range(len(o.data.materials))]
    w=emat('#ff2a18',9); [sph(.030,(q*.066,-.165,.245),w,p.head,seg=14) for q in(-1,1)]; put(p,0,0,0,.17); p.stand(); p.live(.3,(0,0),0,blink=False,k=0); p.solve(); hide(O['door'],1); wn.node_tree.nodes['EM'].inputs[1].default_value=7; light('POINT',(0,1.2,1.7),260,'#ff2412',.3); c=Cam(42); c.look((0,-2.6,1.66),(0,0,1.55),0)
def scared():
    back(e=48); h=HO(); moust(h); put(h,.20,1.25,0,.20); h.stand(); h.live(.3,(-.3,-.2),.02,blink=False,k=0,pitch=.05); smirk(h,1.1); h.solve(); rim(.2,1.2,1.85,30); m=HE(hands=('open','open')); put(m,-.16,.35,.12); m.stand(); m.live(.3,(.9,.1),-.05,brow=1,blink=False,k=0); m.face(smile=-1,open=1); m.L=V((-.19,-.17,1.30)); m.R=V((.19,-.17,1.30)); m.eh=[V((-1,.2,-.4)),V((1,.2,-.4))]; m.solve(); A_(24,-.7,-1.3,2.1,.5,'#ffe0b8',(-.1,.4,1.5)); A_(16,.6,-.4,2.3,.3,'#ff6a40',(.2,1.2,1.8)); c=Cam(58); c.look((0,-1.25,1.52),(.03,.6,1.56),.05)
if __name__=='__main__':
    n=sys.argv[1]; S=int(sys.argv[2]) if len(sys.argv)>2 else 1080; s=reset(S,S,int(sys.argv[3]) if len(sys.argv)>3 else 24); s.cycles.use_light_tree=False; s.view_settings.exposure=.45; globals()[n](); bpy.context.view_layer.update(); s.render.threads_mode='FIXED'; s.render.threads=1; s.render.filepath=f'{D}/../assets/avatars/raw_{n}.png'; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)
