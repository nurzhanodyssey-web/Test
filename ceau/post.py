# post.py f0 f1 out.mp4 — цвет, зерно, снег, пылинки, субтитры, титры, вспышки -> 1080x1920
# post.py still sec1,sec2 out.jpg — проверка кадров
import sys,os,json,math,random,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from meta import *
D=os.path.dirname(os.path.abspath(__file__)); W,H=1080,1920
WD=json.load(open(D+'/words.json'))
def F(n,s,wt=None):
    f=ImageFont.truetype(f'{D}/fonts/{n}.ttf',s)
    if wt: f.set_variation_by_axes([wt])
    return f
cl=lambda x,a=0,b=1:max(a,min(b,x))
def ss(x,a=0,b=1): x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def bk(x,a,b,k=2.0): x=cl((x-a)/(b-a))-1; return 1+(k+1)*x**3+k*x*x
# ---------- субтитры ----------
RED={'диктаторов','сбежал','милиция','холодно','пальто','сорок','ватт','четырёх','утра','скипетр','королю','пса','тайная','полиция','слушают','не','печатай','строчки','учёте','милицию','почерк','прыгает','«е»','«е»…','ночью','тук','«нам','холодно»','листовки','чёрная','пуста','след','сдал','балкон','свистит','бежит','вырезают','герб','архивы','донос','иона','твоя','печатал','жена','улыбается'}
CAP=[]; PREP={'в','с','на','из','к','и','у','не','за','от','о','ни','со'}
CAPY=dict(ionpap=1500,awake=1590,jump2=1530,hit1=1420,hit2=1420)
def norm(w): return w.lower().strip('.,!?:—')
i=0
while i<len(WD):
    if WD[i][1]>=4.0 and WD[i][1]<6.6: i+=1; continue      # имя показывает титр
    g=[WD[i]]; 
    while i+len(g)<len(WD) and WD[i+len(g)][1]-g[-1][2]<.16 and g[-1][0][-1] not in '.!?…:,' and len(' '.join(x[0] for x in g+[WD[i+len(g)]]))<=(16 if norm(g[0][0]) in PREP else 13) and len(g)<3: g.append(WD[i+len(g)])
    while len(g)>1 and norm(g[-1][0]) in PREP and i+len(g)<len(WD) and g[-1][0][-1] not in '.!?…:,': g.pop()   # предлог уходит к следующему слову
    CAP.append([g[0][1],g[-1][2],[(x[0].strip('.,—').upper(),norm(x[0]) in RED or abs(x[1]-22.88)<.02) for x in g]]); i+=len(g)
for a,b in zip(CAP,CAP[1:]): a[1]=min(a[1]+.28,b[0]-.0) if b[0]-a[1]<.5 else a[1]+.22
CAP[-1][1]=END-.45
_c={}
def capimg(ws):
    k=str(ws)
    if k in _c: return _c[k]
    s=104; f=F('Montserrat',s,900); sp=f.getlength(' '); w=sum(f.getlength(x) for x,_ in ws)+sp*(len(ws)-1)
    if w>960: s=int(s*960/w); f=F('Montserrat',s,900); sp=f.getlength(' '); w=sum(f.getlength(x) for x,_ in ws)+sp*(len(ws)-1)
    cw,ch=int(w)+160,int(s*1.3)+160; x=80; base=Image.new('RGBA',(cw,ch),(0,0,0,0)); fill=Image.new('RGBA',(cw,ch),(0,0,0,0)); m=Image.new('L',(cw,ch),0); gl=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(fill); dm=ImageDraw.Draw(m); dg=ImageDraw.Draw(gl)
    for t,r in ws:
        dm.text((x,80),t,font=f,fill=255,stroke_width=9); c=(255,44,38) if r else (255,255,255); d.text((x,80),t,font=f,fill=c+(255,)); dg.text((x,80),t,font=f,fill=((255,30,24) if r else (255,244,225))+(255,),stroke_width=6); x+=f.getlength(t)+sp
    sh=Image.new('RGBA',(cw,ch),(0,0,0,0)); sh.putalpha(ImageChops.offset(m,0,9).filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.85))); base.alpha_composite(sh)
    g=gl.filter(ImageFilter.GaussianBlur(20)); g.putalpha(g.getchannel('A').point(lambda v:int(v*(.62)))); base.alpha_composite(g)
    o=Image.new('RGBA',(cw,ch),(14,8,8,255)); o.putalpha(m); base.alpha_composite(o); base.alpha_composite(fill); _c[k]=base; return base
def put(im,ov,cx,cy,s=1,a=1,rot=0):
    if s!=1: ov=ov.resize((max(1,int(ov.width*s)),max(1,int(ov.height*s))),Image.BILINEAR)
    if rot: ov=ov.rotate(rot,Image.BICUBIC,expand=True)
    if a<1: ov=ov.copy(); ov.putalpha(ov.getchannel('A').point(lambda v:int(v*a)))
    im.alpha_composite(ov,(0,0)) if 0 else im.paste(ov,(int(cx-ov.width/2),int(cy-ov.height/2)),ov)
def title(t,font,size,col,glow,sp=0,stroke=10,maxw=1000):
    k=('T',t,font,size,col,sp)
    if k in _c: return _c[k]
    f=F(font,size); adv=lambda f:sum(f.getlength(c)+sp for c in t)-sp
    while adv(f)>maxw: size-=4; f=F(font,size)
    w=int(adv(f)); cw,ch=w+200,int(size*1.35)+200; o=Image.new('RGBA',(cw,ch),(0,0,0,0)); m=Image.new('L',(cw,ch),0); x=100; dm=ImageDraw.Draw(m); fl=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(fl)
    for c in t: dm.text((x,100),c,font=f,fill=255,stroke_width=stroke); d.text((x,100),c,font=f,fill=col+(255,)); x+=f.getlength(c)+sp
    if glow: g=Image.new('RGBA',(cw,ch),glow+(255,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(30)).point(lambda v:int(v*.9))); o.alpha_composite(g)
    b=Image.new('RGBA',(cw,ch),(12,4,4,255)); b.putalpha(m); o.alpha_composite(b); o.alpha_composite(fl); _c[k]=o; return o
# ---------- фактура ----------
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R2=((xx/W-.5)/.62)**2+((yy/H-.5)/.66)**2
VIG=np.clip(1.06-.62*np.clip(R2,0,2)**1.25,.18,1.06)[...,None]
rg=np.random.default_rng(5)
def grain(k): 
    n=rg.normal(0,1,(H//2+40,W//2+40)).astype(np.float32); im=Image.fromarray(n,mode='F').resize((W+80,H+80),Image.BICUBIC); return np.asarray(im)
GR=[grain(i) for i in range(6)]
# бумага-карандаш: тонкая диагональная штриховка, статичная на план
def pencil(seed):
    r=np.random.default_rng(seed); n=Image.fromarray(r.normal(0,1,(H//2+300,W//2+300)).astype(np.float32),mode='F').rotate(38,Image.BICUBIC); a=np.asarray(n)[150:150+H//2,150:150+W//2]; k=np.ones(9)/9
    a=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),1,np.asarray(Image.fromarray(a).rotate(0))); return np.array(Image.fromarray(a.astype(np.float32),mode="F").resize((W,H),Image.BICUBIC))
PEN=pencil(3); PEN/=PEN.std()
GRADE=dict(roul=dict(sat=.92,con=1.08),listen=dict(lift=.02),whist=dict(shake=7),himeyes=dict(shake=4),roof=dict(shake=6),heli=dict(shake=5),hit1=dict(punch=1),hit2=dict(punch=1),square=dict(sat=.72),balc=dict(sat=.74),silent=dict(sat=.70),smile=dict(red=.35),mine=dict(red=.12),jump2=dict(red=.10),rule=dict(red=.06),old=dict(red=.05))
SNOW={'city':150,'queue':110,'clock':90,'carry':120,'car':120,'dog':70,'thermo':0}; DUST={'desk','hero','milit','store','finger','rule','who','empty','dust','arch','give','nota','mine','tea','smile','listen','ion','cut','leaf','abc','old','tvhim','phone'}
def dots(kind,name,t,n,seed):
    o=Image.new('L',(W//2,H//2),0); d=ImageDraw.Draw(o); r=random.Random(seed)
    for i in range(n):
        x,y,z,p=r.random(),r.random(),r.random(),r.random()*6.28
        if kind=='snow': v=.22+.55*z; yy_=((y+t*v)%1.1-.05)*H/2; xx_=((x+.03*math.sin(t*1.7+p)+t*(.05+.08*z))%1.1-.05)*W/2; q=.8+3.6*z**3; a=int(110+130*z)
        else: yy_=((y-t*.02*(.4+z)+.02*math.sin(t*.8+p))%1)*H/2; xx_=((x+.025*math.sin(t*.6+p*2))%1)*W/2; q=.5+1.3*z**2; a=int((40+90*z)*(.6+.4*math.sin(t*1.5+p)))
        d.ellipse([xx_-q,yy_-q,xx_+q,yy_+q],fill=a)
    return o.filter(ImageFilter.GaussianBlur(1.1)).resize((W,H),Image.BILINEAR)
FL={'roul':0}   # вспышки на склейках: имя -> (цвет, сила)
FLASH=dict(desk=((0,0,0),.0),milit=((255,255,255),.25),phone=((255,40,30),.45),rule=((0,0,0),1),finger=((255,30,20),.35),car=((255,240,210),.55),whist=((255,255,255),.6),himeyes=((255,40,30),.5),roof=((255,255,255),.35),jump2=((0,0,0),.6),mine=((255,30,20),.55),old=((0,0,0),.5),tea=((0,0,0),.7),square=((255,255,255),.5),arch=((0,0,0),1),hit1=((255,255,255),.3),hit2=((255,255,255),.3),empty=((0,0,0),.6),him=((255,220,170),.35))
WHIP={'city','calend','queue','tvroom','store','carry','stair','heli','sciss','give'}   # смазанный вход
STILL=len(sys.argv)>1 and sys.argv[1]=='still'
def shot_at(f):
    for a,b,c in M:
        fa,fb=round(b*FPS),round(c*FPS)
        if fa<=f<fb: return a,f-fa,fb-fa
    a,b,c=M[-1]; return a,round(c*FPS)-round(b*FPS)-1,round(c*FPS)-round(b*FPS)
def compose(f,frdir=None):
    t=f/FPS; name,k,n=shot_at(f); lt=k/FPS; fr=frdir or os.environ.get('FR',D+'/frames'); p=f'{fr}/{name}/{k:04d}.jpg'
    if not os.path.exists(p) and STILL:
        import glob; L=sorted(glob.glob(f'{fr}/{name}/0*.jpg'),key=lambda q:abs(int(q[-8:-4])-k)) or sorted(glob.glob(f'/tmp/claude-0/s/085225082230/scratchpad/bl/{name}_[0-9][0-9].jpg'),key=lambda q:abs(int(q[-6:-4])/100-k/n)); p=L[0]
    im=Image.open(p).convert('RGB'); G=GRADE.get(name,{}); z=1.035; dx=dy=0
    if 'shake' in G: s=G['shake']; dx=s*(math.sin(t*61)+.6*math.sin(t*97+1)); dy=s*(math.cos(t*53)+.6*math.sin(t*83)); z=1.05
    if 'punch' in G: q=math.exp(-abs(lt-.10)*14)*(lt>=.07); z+=.035*q; dy+=14*q*math.sin(lt*90)
    # лёгкий толчок на склейке
    z+=.05*math.exp(-lt*11)*(name in WHIP or name in FLASH)
    w0,h0=im.size; cw,ch=w0/z,h0/z; x0=(w0-cw)/2+dx*w0/W; y0=(h0-ch)/2+dy*w0/W; im=im.resize((W,H),Image.LANCZOS,box=(max(0,x0),max(0,y0),min(w0,x0+cw),min(h0,y0+ch)))
    im=im.filter(ImageFilter.UnsharpMask(2.2,55,2))
    if name in WHIP and k<3:
        a=np.asarray(im,np.float32); L=(70,34,12)[k]; c=np.cumsum(np.concatenate([np.repeat(a[:,:1],L,1),a,np.repeat(a[:,-1:],L,1)],1),1); a=(c[:,2*L:]-c[:,:-2*L])/(2*L); im=Image.fromarray(a[:,:W].clip(0,255).astype(np.uint8))
    a=np.asarray(im,np.float32)/255
    # цвет: подъём теней, спад насыщенности, тёплый свет / холодная тень
    a=a+G.get('lift',.0); lum=(a@np.array([.3,.59,.11],np.float32))[...,None]; sat=G.get('sat',.80); a=lum+(a-lum)*sat; a=np.clip(a,0,1)**.86; a=.018+a*.985; a=a+(np.array([-.012,.0,.020],np.float32))*(1-lum)**3+(np.array([.012,.004,-.010],np.float32))*lum
    a=a*(1+.030*PEN[...,None]*(.35+.65*(1-lum)))          # карандашная фактура
    if name in SNOW and SNOW[name]: s=np.asarray(dots('snow',name,t,SNOW[name],hash(name)%999 if 0 else len(name)*7),np.float32)[...,None]/255; a=a+(np.array([.9,.95,1.0])-a)*s*.85
    if name in DUST: s=np.asarray(dots('dust',name,t,46,len(name)*11+3),np.float32)[...,None]/255; a=a+np.array([1,.9,.72])*s*.30
    rd=G.get('red',0)
    if rd: q=rd*(ss(lt,.6,1.9) if name=='smile' else 1); a=a*(1-q*np.array([.0,.55,.62]))+q*np.array([.05,0,0])
    a=a*VIG*(1+.012*math.sin(t*37)); g=GR[f%6]; ox,oy=(f*37)%79,(f*53)%79; a=a+g[oy:oy+H,ox:ox+W,None]*.020
    if name in FLASH:
        c,s=FLASH[name]; q=s*max(0,1-k/(5 if c!=(0,0,0) else 6))**1.4
        if q>0: a=a*(1-q)+np.array(c,np.float32)/255*q
    if name=='roul' and 4.13<=t<4.45: q=.9*(1-(t-4.13)/.32)**1.6; a=a*(1-q)+q
    if name=='smile' and lt>1.98: a=a*0
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)); 
    if name=='roul': roul(im,t)
    # большая надпись правила
    if 31.01<=t<32.80:
        for i,(tx,t0,c) in enumerate((('НЕ ПЕЧАТАЙ',31.01,(255,255,255)),('НИ СТРОЧКИ',31.69,(255,44,38)))):
            if t>=t0: q=bk(t,t0,t0+.16); put(im,title(tx,'RussoOne-Regular',132,c,(200,10,10)),W/2,1290+i*150,.6+.4*q+.03*(t-t0),cl((t-t0)/.06)*(1-ss(t,32.66,32.80)))
    else:
        for a0,b0,ws in CAP:
            if a0<=t<b0: q=bk(t,a0-.01,a0+.13,2.4); put(im,capimg(ws),W/2,CAPY.get(name,1345),.72+.28*q,cl((t-a0)/.035+.35)); break
    return im
def roul(im,t):
    d=ImageDraw.Draw(im,'RGBA')
    if t<3.55 or 4.13<t: put(im,title('ДЕНЬ ИЗ ИСТОРИИ','RussoOne-Regular',92,(255,46,40),(150,0,0),4),W/2,190,1+.008*math.sin(t*5),1-ss(t,4.14,4.3) if t>4 else 1)
    if t<4.16:   # жёлтый указатель
        w=5; x=W/2; j=6*math.sin(t*50)*(t<3.4)*(1-t/3.6); d.line([(x,330),(x,1560)],fill=(255,206,40,60),width=22); d.line([(x,330),(x,1560)],fill=(255,212,52,255),width=w); d.polygon([(x-36+j,300),(x+36+j,300),(x,372)],fill=(255,212,52,255),outline=(20,10,0,255)); d.polygon([(x-36-j,1590),(x+36-j,1590),(x,1520)],fill=(255,212,52,255),outline=(20,10,0,255))
    if t>4.2:   # линии скорости
        r=random.Random(int(t*30)); q=ss(t,4.2,4.5)*(1-.35*ss(t,5.6,6.5))
        for i in range(64):
            a=r.random()*2*pi; rr=r.uniform(.70,.98); L=r.uniform(.12,.42); ca,sa=math.cos(a),math.sin(a); X=W/2+ca*W*.62*rr; Y=H*.47+sa*H*.60*rr; nx,ny=-sa,ca; w=r.uniform(3,10); d.polygon([(X,Y),(X+ca*L*1100+nx*w,Y+sa*L*1500+ny*w),(X+ca*L*1100-nx*w,Y+sa*L*1500-ny*w)],fill=(255,30+r.randint(0,40),26,int(170*q)))
        q=bk(t,4.18,4.36); put(im,title('НИКОЛАЕ','RussoOne-Regular',150,(255,255,255),(120,0,0)),W/2,1300,1.5-.5*q,cl((t-4.18)/.08))
        if t>4.96: q=bk(t,4.96,5.14); put(im,title('ЧАУШЕСКУ','RussoOne-Regular',176,(255,40,34),(190,0,0)),W/2+8*math.sin(t*80)*math.exp(-(t-4.96)*7),1460,1.6-.6*q,cl((t-4.96)/.08))
        if t>5.45: q=ss(t,5.45,5.8); put(im,title('НЕ ПЕЧАТАЙ НИ СТРОЧКИ','Oswald',54,(255,240,225),(80,0,0),10,6),W/2,1612+20*(1-q),1,q)
pi=math.pi
if __name__=='__main__':
    if sys.argv[1]=='still':
        L=[float(x) for x in sys.argv[2].split(',')]; c=min(len(L),6); s=.42; O=Image.new('RGB',(int(W*s)*c,int(H*s)*(-(-len(L)//c))))
        for i,t in enumerate(L): O.paste(compose(round(t*FPS)).resize((int(W*s),int(H*s)),Image.LANCZOS),(i%c*int(W*s),i//c*int(H*s)))
        O.save(sys.argv[3],quality=92)
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(compose(f).tobytes())
        p.stdin.close(); p.wait(); print('OK',a,b)
