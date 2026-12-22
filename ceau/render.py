# render.py test NAME k1 k2 ...   |  render.py run NAME [f0 f1]
import sys,os,time
from shots import *
from meta import *
def setup(name,w,h,spp):
    s=reset(w,h,spp); u=SH[name](); return s,u
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='test':
        out=os.environ.get('OUT','/tmp/claude-0/s/085225082230/scratchpad/bl/')
        for a in sys.argv[2:]:
            name,ks=a.split(':'); f0,f1=frames(name); n=f1-f0; s,u=setup(name,int(os.environ.get('W',288)),int(os.environ.get('H',512)),int(os.environ.get('SPP',5)))
            try: bpy.context.scene.render.threads_mode='FIXED'; bpy.context.scene.render.threads=int(os.environ.get('TH',1))
            except Exception: pass
            for k in ks.split(','): 
                k=float(k); t0=time.time(); u(k*n/FPS,k); s.render.filepath=out+f'{name}_{int(k*100):02d}.jpg'; bpy.ops.render.render(write_still=True); print('OK',name,k,round(time.time()-t0,2),flush=True)
