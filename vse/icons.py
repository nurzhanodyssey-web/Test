# icons.py — портреты правителей для значков счётчика: tex/ic_XX.png (прозрачный фон)
import sys; from shots import *
for k in sys.argv[1:]:
    s=reset(300,300,24); s.view_settings.exposure=.45; NOFL[0]=0
    p=RUL(k); side_(p); mood(p,1 if k=='DO' else 0); c=Cam({'MU':78,'TI':92}.get(k,104)); h={'MU':1.72,'TI':1.66,'AN':1.56,'NA':1.50,'PA':1.56,'DO':1.52,'QI':1.62}[k]*p.root.scale.x; cp=V((0,-2.0,h-.02)); c.look(cp,V((0,0,h+{'MU':.055,'TI':.015,'AN':.04,'NA':.04,'PA':.04,'QI':.02}.get(k,0)-.06)),0); p.live(.3,(0,.0),.04,blink=False,k=.1,brow=.1); light('AREA',(-.9,-1.6,2.3),34,'#fff4e6',.6,(0,0,1.5)); light('AREA',(1.0,-1.2,1.6),14,'#dfe8ff',.6,(0,0,1.5))
    s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.threads_mode='FIXED'; s.render.threads=1; s.render.filepath='/home/user/Test/vse/tex/ic_%s.png'%k; bpy.ops.render.render(write_still=True)
