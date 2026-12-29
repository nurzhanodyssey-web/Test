# render.py test NAME:k1,k2 …  |  render.py run NAME i0 i1 (индексы в списке todo)
import sys,os,time
from shots import *
from meta import *
def setup(name,w,h,spp):
    s=reset(w,h,spp); s.cycles.use_light_tree=False; s.cycles.denoising_quality='FAST'; s.view_settings.exposure=EXPO.get(name,.45); u=SH[name](); mirrortex(); return s,u
if __name__=='__main__':
    mode=sys.argv[1]; TH=int(os.environ.get('TH',1))
    if mode=='test':
        out=os.environ.get('OUT','/tmp/claude-0/s/485687136820/scratchpad/bl/h_'); os.makedirs(os.path.dirname(out),exist_ok=True)
        for a in sys.argv[2:]:
            name,ks=a.split(':')
            try: f0,f1=frames(name); n=f1-f0
            except TypeError: n=120
            s,u=setup(name,int(os.environ.get('W',288)),int(os.environ.get('H',512)),int(os.environ.get('SPP',5))); s.render.threads_mode='FIXED'; s.render.threads=TH
            for k in ks.split(','):
                k=float(k); t0=time.time(); u(k*n/FPS,k); u(k*n/FPS,k); s.render.filepath=out+f'{name}_{int(k*100):02d}.jpg'; bpy.ops.render.render(write_still=True); print('OK',name,k,round(time.time()-t0,2),flush=True)
    if mode=='run':
        name=sys.argv[2]; W,H,SPP=int(os.environ.get('W',720)),int(os.environ.get('H',1280)),int(os.environ.get('SPP',3)); SPP=min(SPP,2) if name not in('last','quiet','click') else SPP; SPP=9 if name in('gas','sock','air','out') else SPP; f0,f1=frames(name); n=f1-f0; L=todo(name); a=int(sys.argv[3]) if len(sys.argv)>3 else 0; b=int(sys.argv[4]) if len(sys.argv)>4 else len(L); O=D+'/frames/'+name; os.makedirs(O,exist_ok=True)
        Q=[f for f in L[a:b] if not os.path.exists(O+'/%04d.jpg'%f)]
        if Q:
            s,u=setup(name,W,H,SPP); s.render.threads_mode='FIXED'; s.render.threads=TH; t0=time.time(); t1=t0
            for i,f in enumerate(Q):
                u(f/FPS,f/max(1,n-1)); (i==0 and [(bpy.context.view_layer.update(),u(f/FPS,f/max(1,n-1))) for _ in(0,1)]); tmp=O+'/t%04d_%d.jpg'%(f,os.getpid()); s.render.filepath=tmp; bpy.ops.render.render(write_still=True); os.replace(tmp,O+'/%04d.jpg'%f)
                if i==0: t1=time.time()
            print('DONE',name,len(Q),'кадров; 1-й',round(t1-t0,1),'далее',round((time.time()-t1)/max(1,len(Q)-1),2),'с/кадр',flush=True)
    if mode=='tv':   # кадры броска для монитора: 640x376, 20 к/с, 1.75 с
        O=D+'/tex/tv/'; os.makedirs(O,exist_ok=True); a,b=int(sys.argv[2]),int(sys.argv[3]); s,u=setup('throwtv',640,376,4); s.render.threads_mode='FIXED'; s.render.threads=TH
        for i in range(a,b): u(i/20,i/35); u(i/20,i/35); s.render.filepath=O+'%03d.jpg'%i; bpy.ops.render.render(write_still=True)
