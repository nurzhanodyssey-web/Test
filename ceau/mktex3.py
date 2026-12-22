from mktex2 import *
def rad(n,c,p=1.6,s=256):
    y,x=np.mgrid[0:s,0:s]; d=np.clip(1-np.hypot(x-s/2+.5,y-s/2+.5)/(s/2),0,1)**p; 
    if n=='puff': d=d*np.clip(.35+1.3*noise(s,s,60,3),0,1)
    a=np.zeros((s,s,4),np.uint8); a[...,:3]=c; a[...,3]=(d*255).astype(np.uint8); Image.fromarray(a).save(T+n+'.png')
rad('puff',(214,226,240),1.1); rad('glow',(255,190,110),2.4)
im=Image.new('RGBA',(220,120),(0,0,0,0)); d=ImageDraw.Draw(im); ctext(d,110,58,'40 W',ImageFont.truetype(MB,72),(40,22,10,255)); im.save(T+'w40.png')
save(paint(1024,1024,'#6b1220',33,.2,hatch=.05),'velvet')
im=paint(1200,625,'#e0a860',34,.1); d=ImageDraw.Draw(im); r=random.Random(3)
for j in(210,420): d.rectangle([0,j,1200,j+16],fill=(90,54,30))
for j in(210,420):
    for i in range(9 if j==210 else 5): x=60+i*125+r.randint(-8,8); d.rounded_rectangle([x,j-62,x+96,j],28,fill=r.choice([(150,92,44),(166,104,52)]),outline=(50,28,14),width=5)
for x in(0,400,800,1192): d.rectangle([x-8,0,x+8,625],fill=(60,40,26))
save(im,'shopw')
# макро: «scri» + отдельная буква e
S=205; Y=430; Z=360; f=ImageFont.truetype(MB,Z); im=paperT('d',15,1200,1200,'#d3c8a8'); typed(im,40,Y,'scri',Z,seed=2,dy=0,jump='',sp=S); save(im,'macro_scri')
b=f.getbbox('e'); X=40+4*S; g=Image.new('L',(b[2]-b[0]+20,b[3]-b[1]+20),0); ImageDraw.Draw(g).text((10-b[0],10-b[1]),'e',font=f,fill=235); g=ImageChops.multiply(g,Image.fromarray(np.clip(noise(*g.size,6,2)*255+90,0,255).astype(np.uint8)))
e=Image.new('RGBA',g.size,(34,28,30,255)); e.putalpha(g); e.save(T+'glyph_e.png'); x0=X+b[0]-10; y0=Y+b[1]-10
json_=dict(w=g.size[0]/1000,h=g.size[1]/1000,x=(x0+g.size[0]/2)/1000-.6,y=.6-(y0+g.size[1]/2)/1000,base=.6-(Y+b[3])/1000); import json; json.dump(json_,open(T+'e.json','w')); print(json_)
