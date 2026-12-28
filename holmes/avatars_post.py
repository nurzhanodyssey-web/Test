# доводка аватарок: цвет, свечение, рамка; кружковый предпросмотр
import math,sys,random
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance,ImageChops
A='../assets/avatars/'; S=1080
def base(n,sat=1.12,br=1.12):
    im=Image.open(f'{A}raw_{n}.png').convert('RGB').resize((S,S),Image.LANCZOS); im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(sat); im=ImageEnhance.Contrast(im).enhance(1.06)
    gl=im.filter(ImageFilter.GaussianBlur(26)); return ImageChops.screen(im,ImageEnhance.Brightness(gl).enhance(.28)).filter(ImageFilter.UnsharpMask(2,60,2))
def ring(im,c=(255,40,30)):
    o=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(o).ellipse([14,14,S-14,S-14],outline=c+(255,),width=26); im=im.convert('RGBA'); im.alpha_composite(o.filter(ImageFilter.GaussianBlur(26))); im.alpha_composite(o); return im.convert('RGB')
def wheel(n):   # колесо рулетки, злодей в центре
    K=2; Z=S*K; im=Image.new('RGB',(Z,Z),(20,3,5)); d=ImageDraw.Draw(im); c=Z/2; P=lambda r,a:(c+r*math.cos(a),c+r*math.sin(a)); B=lambda r:[c-r,c-r,c+r,c+r]
    d.ellipse(B(530*K),fill=(255,206,90)); d.ellipse(B(505*K),fill=(60,20,10)); N=16
    for i in range(N): a=360/N*(i-.5)-90; d.pieslice(B(496*K),a,a+360/N,fill=(214,30,28) if i%2 else (24,18,24)); d.line([P(300*K,math.radians(a)),P(496*K,math.radians(a))],fill=(255,206,90),width=7*K)
    for i in range(N): x,y=P(517*K,math.radians(360/N*i-90)); d.ellipse([x-10*K,y-10*K,x+10*K,y+10*K],fill=(255,250,220))
    d.ellipse(B(404*K),fill=(255,206,90)); im=im.resize((S,S),Image.LANCZOS); r=388; f=base(n).crop((60,40,S-60,S-80)).resize((2*r,2*r),Image.LANCZOS); m=Image.new('L',(4*r,4*r),0); ImageDraw.Draw(m).ellipse([0,0,4*r-1,4*r-1],fill=255); im.paste(f,(S//2-r,S//2-r),m.resize((2*r,2*r),Image.LANCZOS))
    o=Image.new('RGBA',(Z,Z),(0,0,0,0)); ImageDraw.Draw(o).polygon([(c-62*K,14*K),(c+62*K,14*K),(c,170*K)],fill=(255,216,60,255),outline=(20,8,0,255),width=9*K); im=im.convert('RGBA'); im.alpha_composite(o.resize((S,S),Image.LANCZOS)); return im.convert('RGB')
if __name__=='__main__':
    L=[('1_ulybka',ring(base('grin'))),('2_ruletka',wheel('grin')),('3_glaz',ring(base('eye',1.2,1.3))),('4_ten',ring(base('shade'))),('5_za_spinoy',ring(base('scared'))),('6_kolba',ring(base('capsule')))]
    for n,i in L: i.save(f'{A}avatar_{n}.png')
    O=Image.new('RGB',(3*380,2*380+130),(18,18,20)); q=lambda i,s:(i.resize((s,s),Image.LANCZOS),(lambda m:(ImageDraw.Draw(m).ellipse([0,0,4*s-1,4*s-1],fill=255),m.resize((s,s),Image.LANCZOS))[1])(Image.new('L',(4*s,4*s),0)))
    for k,(n,i) in enumerate(L): a,m=q(i,350); O.paste(a,(15+k%3*380,15+k//3*380),m); a,m=q(i,96); O.paste(a,(47+k*190,775),m)
    O.save(f'{A}preview.png')
