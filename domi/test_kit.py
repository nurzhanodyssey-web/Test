import sys; from dk import *
def go(n,cam,tg,lens=40,out='k'):
    c=Cam(lens); c.look(cam,tg); s=bpy.context.scene; s.render.filepath='/tmp/claude-0/s/085225082230/scratchpad/bl/%s_%s.jpg'%(out,n); s.render.threads_mode='FIXED'; s.render.threads=2; bpy.ops.render.render(write_still=True)
w=sys.argv[1]
if w=='ppl':
    s=reset(1100,620,8); sky('#5a6478',.8); light('AREA',(-3,-4,4),420,'#ffe8cc',2,(0,0,1)); light('AREA',(3,-2,3),160,'#9ab8ff',1,(0,0,1)); floor(20,20,mat('#6a6460'),(0,0,0))
    P=[ME(),DOM(),GU(0),GU(1),GU(3),SHD(True),SLV(),PRT(),CAR()]; [setattr(p.root,'location',(-3.0+.75*i,0,0)) for i,p in enumerate(P)]; [p.live(1.0,(0,0),.1) for p in P]; P[1].smile(1); [p.solve() for p in P]; go('ppl',(0,-6.2,1.25),(0,0,1.0),44)
if w=='face':
    s=reset(1100,620,8); sky('#5a6478',.8); light('AREA',(-3,-4,4),420,'#ffe8cc',2,(0,0,1)); light('AREA',(3,-2,3),160,'#9ab8ff',1,(0,0,1)); P=[ME(),DOM(),SHD(True),SLV()]; [setattr(p.root,'location',(-1.0+.68*i,0,0)) for i,p in enumerate(P)]; [p.live(1.0,(0,0),.1) for p in P]; P[1].smile(1); [p.solve() for p in P]; go('face',(0,-2.6,1.50),(0,0,1.40),44)
if w=='prop':
    s=reset(1100,620,8); sky('#5a6478',.6); light('AREA',(-2,-3,3),160,'#ffe8cc',1,(0,0,.3)); floor(20,20,mat('#4a4642',rough=.4),(0,0,0)); stele('you',False,None,(-.9,0,0)); stele('dom',True,None,(-.3,0,0)); olamp(None,(.15,-.3,0),(0,0,.5),1.6,3); bplate(None,(.55,-.1,0),1.2); goblet(None,(.9,0,0),1.4); f=Fly(6); f.g.location=(.35,-.7,0); f.g.rotation_euler=(0,0,.5); f.u(.3); stylus(None,(.75,-.6,0),(.3,.4,0),1.6); pugio(None,(1.1,-.3,.4)); go('prop',(0,-2.6,1.0),(0,0,.35),40)
