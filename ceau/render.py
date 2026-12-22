# render.py test NAME k1 k2 ...   |  render.py run NAME [f0 f1]
import sys,os,time
from shots import *
from meta import *
def setup(name,w,h,spp):
    s=reset(w,h,spp); s.view_settings.exposure=EXPO.get(name,.45); u=SH[name](); return s,u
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

    if mode=='tv':
        from PIL import Image,ImageFilter
        import numpy as np
        a,b=int(sys.argv[2]),int(sys.argv[3]); s,u=setup('tvsrc',480,400,6); s.render.threads_mode='FIXED'; s.render.threads=1; os.makedirs(T+'tv',exist_ok=True)
        for f in range(a,b):
            u(f/FPS,f/41); s.render.filepath=T+'tv/raw%03d.jpg'%f; bpy.ops.render.render(write_still=True)
            g=np.asarray(Image.open(T+'tv/raw%03d.jpg'%f).convert('L').resize((640,533)),float)/255; r=np.random.default_rng(f); g=np.clip((g-.02)*1.5,0,1)**.85; y=np.arange(533)[:,None]
            g=g*(.80+.20*(y%4<2))+r.normal(0,.05,g.shape)+.10*np.exp(-((y-((f*23)%700-80))/26.)**2); yy,xx=np.mgrid[-1:1:533j,-1:1:640j]; g*=np.clip(1.25-.55*(xx**2+yy**2),0,1)
            c=np.stack([g*.86,g*.96,g*1.08],-1); Image.fromarray((np.clip(c,0,1)*255).astype('uint8')).save(T+'tv/%03d.png'%f)
    if mode=='run':   # run NAME f0 f1 — кадры в frames/NAME/0000.jpg (номер от начала плана), готовые пропускает
        name=sys.argv[2]; W,H,SPP=int(os.environ.get('W',720)),int(os.environ.get('H',1280)),int(os.environ.get('SPP',5)); f0,f1=frames(name); n=f1-f0
        a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=min(n,int(sys.argv[4])) if len(sys.argv)>4 else n; O=D+'/'+os.environ.get('FR','frames')+'/'+name; os.makedirs(O,exist_ok=True)
        todo=[f for f in range(a,b) if not os.path.exists(O+'/%04d.jpg'%f)]
        if todo:
            s,u=setup(name,W,H,SPP); s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('TH',1)); t0=time.time()
            for i,f in enumerate(todo):
                u(f/FPS,f/max(1,n-1)); tmp=O+'/t%04d_%d.jpg'%(f,os.getpid()); s.render.filepath=tmp; bpy.ops.render.render(write_still=True); os.replace(tmp,O+'/%04d.jpg'%f)
                if i==0: t1=time.time()
            print('DONE',name,len(todo),'кадров; 1-й',round(t1-t0,1),'далее',round((time.time()-t1)/max(1,len(todo)-1),2),'с/кадр',flush=True)
