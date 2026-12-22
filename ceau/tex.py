# Рисованные текстуры (PIL + numpy): штукатурка, обои, дерево, ткань, бумага, фасады
import numpy as np, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
D=os.path.dirname(os.path.abspath(__file__)); T=D+'/tex/'
def font(name,size,w=None):
    f=ImageFont.truetype(D+'/fonts/'+name,size)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f
def noise(w,h,cell,seed=0,oct=3):
    r=np.random.RandomState(seed); out=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(oct):
        c=max(2,cell>>o); g=r.rand(max(2,h//c+2),max(2,w//c+2)).astype(np.float32)
        im=Image.fromarray(g).resize((w,h),Image.BICUBIC); out+=amp*np.asarray(im); tot+=amp; amp*=.55
    return out/tot
def col(c): 
    c=c.lstrip('#'); return tuple(int(c[i:i+2],16) for i in (0,2,4))
def paint(w,h,base,seed=0,blot=.16,grain=.05,cell=160,hatch=.05,dirt=.0):
    b=np.array(col(base),np.float32)[None,None]/255
    n=noise(w,h,cell,seed)-.5; n2=noise(w,h,cell//5+2,seed+1)-.5
    a=1+n*blot*2+n2*blot*.7+(np.random.RandomState(seed+2).rand(h,w)-.5)*grain
    # заметные «мазки»: ступенчатые пятна как акварель
    st=np.floor(noise(w,h,cell,seed+5)*7)/7-.5; a+=st*blot*.7
    img=np.clip(b*a[...,None],0,1)
    if dirt: 
        d=np.clip((noise(w,h,cell*2,seed+9)-.55)*4,0,1)*dirt; img*=1-d[...,None]
    im=Image.fromarray((img*255).astype(np.uint8))
    if hatch: hatching(im,seed,hatch)
    return im
def hatching(im,seed=0,k=.05,n=None,ln=60):
    w,h=im.size; r=random.Random(seed); ov=Image.new('L',(w,h),0); d=ImageDraw.Draw(ov)
    for _ in range(n or w*h//2600):
        x,y=r.random()*w,r.random()*h; l=r.uniform(.3,1)*ln; a=r.gauss(1.15,.12)
        d.line([x,y,x+l*math.cos(a),y+l*math.sin(a)],fill=int(255*k*r.uniform(.5,1.6)),width=1)
    ov=ov.filter(ImageFilter.GaussianBlur(.6)); im.paste((8,6,6),(0,0),ov)
def wob(d,p,fill,width,r,amp=1.2):
    # линия «от руки»
    out=[]
    for (x0,y0),(x1,y1) in zip(p[:-1],p[1:]):
        L=max(1,int(math.hypot(x1-x0,y1-y0)/14))
        for i in range(L): 
            u=i/L; out.append((x0+(x1-x0)*u+r.gauss(0,amp*.4),y0+(y1-y0)*u+r.gauss(0,amp*.4)))
    out.append(p[-1]); d.line(out,fill=fill,width=width,joint='curve')
def rect(d,x0,y0,x1,y1,r,fill=(20,15,14),width=3): wob(d,[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],fill,width,r)
def save(im,n): im.save(T+n+'.png'); return im

def wallpaper(name,base,pat,seed):
    im=paint(1024,1024,base,seed,.13,dirt=.35); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov); c=col(pat)
    for i in range(9):
        for j in range(9):
            x=i*128+(64 if j%2 else 0); y=j*128
            for k in range(6):
                a=k*math.pi/3; d.ellipse([x+16*math.cos(a)-9,y+16*math.sin(a)-9,x+16*math.cos(a)+9,y+16*math.sin(a)+9],fill=c+(105,))
            d.ellipse([x-6,y-6,x+6,y+6],fill=(230,200,140,110)); d.line([x,y+22,x+4,y+56],fill=c+(90,),width=4)
            d.ellipse([x+4,y+36,x+24,y+46],fill=c+(80,)); d.ellipse([x-22,y+44,x-2,y+54],fill=c+(80,))
    im.paste(ov,(0,0),ov); d=ImageDraw.Draw(im); r=random.Random(seed)
    for i in range(0,1025,256): wob(d,[(i,0),(i,1024)],(40,30,24),2,r,1)
    for _ in range(3):
        x=r.random()*1024;y=0;p=[(x,y)]
        while y<700: y+=r.uniform(20,60); x+=r.gauss(0,16); p.append((x,y))
        d.line(p,fill=(48,36,28),width=2)
    save(im,name)
def planks(name,base,seed,n=6,horiz=False):
    im=paint(1024,1024,base,seed,.16); d=ImageDraw.Draw(im); r=random.Random(seed); w=1024/n
    a=np.asarray(im).astype(np.float32)
    for i in range(n): a[:,int(i*w):int((i+1)*w)]*=r.uniform(.78,1.12)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    dk=tuple(int(c*.45) for c in col(base))
    for i in range(n):
        x=i*w; d.line([x,0,x,1024],fill=(18,12,9),width=5)
        for k in range(9):
            gx=x+r.uniform(10,w-10); p=[(gx+math.sin(y/90+k)*5,y) for y in range(0,1025,32)]; d.line(p,fill=dk,width=r.choice([1,1,2]))
        for k in range(2):
            y=r.random()*1024; d.line([x,y,x+w,y],fill=(18,12,9),width=4)
        kx,ky=x+w*.5,r.random()*1024
        for q in range(3): d.ellipse([kx-14-q*7,ky-26-q*12,kx+14+q*7,ky+26+q*12],outline=dk,width=2)
    if horiz: im=im.rotate(90)
    save(im,name)
def tiles(name,a,b,seed,n=8,checker=True):
    im=paint(1024,1024,a,seed,.12); d=ImageDraw.Draw(im); im2=paint(1024,1024,b,seed+7,.12); s=1024//n; r=random.Random(seed)
    for i in range(n):
        for j in range(n):
            if (i+j)%2 and checker: im.paste(im2.crop((i*s,j*s,i*s+s,j*s+s)),(i*s,j*s))
    for i in range(n+1): d.line([i*s,0,i*s,1024],fill=(30,26,24),width=4); d.line([0,i*s,1024,i*s],fill=(30,26,24),width=4)
    for _ in range(14):
        x,y=r.random()*1024,r.random()*1024; p=[(x,y)]
        for k in range(4): x+=r.gauss(0,26); y+=r.gauss(0,26); p.append((x,y))
        d.line(p,fill=(40,34,30),width=2)
    hatching(im,seed,.08); save(im,name)
def facade(name,base,seed,nx=6,ny=9,lit=.1,night=False):
    W,H=1152,1728; im=paint(W,H,base,seed,.14,dirt=.55); em=Image.new('RGB',(W,H),0); d=ImageDraw.Draw(im); e=ImageDraw.Draw(em); r=random.Random(seed)
    sx,sy=W/nx,H/ny
    for j in range(ny):
        for i in range(nx):
            x,y=i*sx,j*sy; rect(d,x+2,y+2,x+sx-2,y+sy-2,r,(38,36,38),3)
            wx0,wy0,wx1,wy1=x+sx*.2,y+sy*.2,x+sx*.8,y+sy*.72; L=r.random()<lit
            c=(222,170,92) if L else r.choice([(34,40,50),(44,50,58),(28,32,42)])
            d.rectangle([wx0,wy0,wx1,wy1],fill=c); 
            if L: e.rectangle([wx0,wy0,wx1,wy1],fill=(255,176,84)); 
            cc=r.choice([(110,92,80),(90,96,100),(120,80,70)]) if not L else (170,110,60)
            d.polygon([(wx0,wy0),(wx0+22,wy0),(wx0+14,wy1),(wx0,wy1)],fill=cc); d.polygon([(wx1,wy0),(wx1-22,wy0),(wx1-14,wy1),(wx1,wy1)],fill=cc)
            rect(d,wx0,wy0,wx1,wy1,r,(196,192,184),7); rect(d,wx0-4,wy0-4,wx1+4,wy1+4,r,(24,22,24),3)
            d.line([(wx0+wx1)/2,wy0,(wx0+wx1)/2,wy1],fill=(190,186,178),width=6)
            if (i+seed)%3==1:   # балкон
                d.rectangle([x+8,y+sy*.6,x+sx-8,y+sy*.95],fill=tuple(int(q*r.uniform(.6,.9)) for q in col(base))); rect(d,x+8,y+sy*.6,x+sx-8,y+sy*.95,r,(24,22,24),3)
                for k in range(9): d.line([x+16+k*(sx-32)/8,y+sy*.62,x+16+k*(sx-32)/8,y+sy*.93],fill=(40,38,40),width=2)
                e.rectangle([x+8,y+sy*.6,x+sx-8,y+sy*.95],fill=0)
            for k in range(r.randint(0,2)):  # потёки
                px=r.uniform(wx0,wx1); d.line([px,wy1+6,px+r.gauss(0,3),wy1+r.uniform(18,60)],fill=(60,56,54),width=3)
    hatching(im,seed,.09); save(im,name); save(em.filter(ImageFilter.GaussianBlur(1)),name+'_e')
def cloth(name,base,seed,kind='coat',w=1024,h=1024,acc='#c8b070'):
    # u по окружности (перед = середина), v сверху вниз
    im=paint(w,h,base,seed,.12,grain=.09,hatch=.12); d=ImageDraw.Draw(im); r=random.Random(seed); dk=tuple(int(c*.3) for c in col(base)); lt=tuple(min(255,int(c*1.35+14)) for c in col(base))
    cx=w//2
    for k in range(16):  # складки
        x=r.random()*w; p=[(x+math.sin(y/140+k)*8,y) for y in range(int(h*r.uniform(.3,.7)),h,30)]
        if len(p)>1: d.line(p,fill=tuple(int(c*.62) for c in col(base)),width=r.choice([2,3,5]))
    if kind in('coat','suit','uniform'):
        wob(d,[(cx+8,h*.24),(cx+10,h)],dk,5,r)
        for s in(-1,1):   # лацканы
            lap=[(cx,h*.28),(cx+s*30,h*.02),(cx+s*105,h*.0),(cx+s*92,h*.13),(cx+s*66,h*.12)]
            d.polygon(lap,fill=lt if kind!='suit' else tuple(int(c*1.15) for c in col(base))); wob(d,lap+[lap[0]],dk,4,r)
        for s in(-1,1):
            y=h*.62 if kind!='uniform' else h*.3; x=cx+s*120
            d.rectangle([x-48,y,x+48,y+(26 if kind!='uniform' else 90)],fill=tuple(int(c*.9) for c in col(base))); rect(d,x-48,y,x+48,y+(26 if kind!='uniform' else 90),r,dk,4)
            if kind=='uniform': wob(d,[(x-48,y+30),(x,y+42),(x+48,y+30)],dk,3,r); d.ellipse([x-6,y+32,x+6,y+44],fill=col(acc))
        for k in range(4):
            y=h*(.36+k*.13); bx=cx-22; d.ellipse([bx-10,y-10,bx+10,y+10],fill=col(acc) if kind=='uniform' else dk); d.ellipse([bx-10,y-10,bx+10,y+10],outline=(10,8,8),width=3)
    if kind=='suit':
        d.polygon([(cx-30,0),(cx+30,0),(cx,h*.28)],fill=(226,222,212)); d.polygon([(cx-9,h*.02),(cx+9,h*.02),(cx+13,h*.2),(cx,h*.27),(cx-13,h*.2)],fill=(120,26,28)); wob(d,[(cx-30,0),(cx,h*.28),(cx+30,0)],(14,12,12),4,r)
    if kind=='uniform':
        d.rectangle([0,h*.52,w,h*.57],fill=(44,28,18)); d.rectangle([cx-26,h*.51,cx+26,h*.58],outline=col(acc),width=7)
    if kind=='dress':
        for i in range(24):
            for j in range(14):
                x=i*44+(22 if j%2 else 0);y=j*76+20; q=col(acc); d.ellipse([x-6,y-6,x+6,y+6],fill=q); d.ellipse([x-2,y-2,x+2,y+2],fill=(230,220,180))
    if kind=='knit':
        for y in range(0,h,16):
            for x in range(0,w,16): d.line([x,y,x+8,y+10,x+16,y],fill=dk,width=1)
        for k in range(5): d.ellipse([cx-9,h*(.2+k*.16)-9,cx+9,h*(.2+k*.16)+9],fill=(60,40,28),outline=(12,10,8),width=3)
        wob(d,[(cx+14,0),(cx+14,h)],dk,4,r)
    save(im,name)
def skin(name,base,seed):
    im=paint(1024,1024,base,seed,.07,grain=.04,hatch=.07,cell=220); d=ImageDraw.Draw(im,'RGBA')
    for s in(-1,1): 
        ov=Image.new('L',(1024,1024),0); ImageDraw.Draw(ov).ellipse([512+s*95-46,600,512+s*95+46,680],fill=90); ov=ov.filter(ImageFilter.GaussianBlur(20)); im.paste((190,80,60),(0,0),ov)
    save(im,name)
def paperT(name,seed=0,w=1024,h=1448,base='#d9cfb4'): 
    im=paint(w,h,base,seed,.06,hatch=.02,dirt=.15,cell=300); return im
def typed(im,x,y,text,size=54,sp=None,jump='е',dy=9,seed=1,fill=(34,28,30)):
    # машинопись: моноширинный шаг, лёгкий разнобой, буква «е» выскакивает вверх
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',size) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf') else font('Oswald.ttf',size)
    r=random.Random(seed); sp=sp or size*.64; ov=Image.new('L',im.size,0); d=ImageDraw.Draw(ov); pos=[]
    for i,ch in enumerate(text):
        yy=y+r.gauss(0,size*.012)-(dy if ch in jump else 0); d.text((x+i*sp,yy),ch,font=f,fill=int(255*r.uniform(.72,1))); pos.append((x+i*sp,yy))
    n=noise(im.size[0],im.size[1],6,seed)*255; ov=ImageChops.multiply(ov,Image.fromarray(np.clip(n*1.0+90,0,255).astype(np.uint8))); im.paste(fill,(0,0),ov); return pos
