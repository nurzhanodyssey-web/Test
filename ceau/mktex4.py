from mktex2 import *
# костюмы для рулетки + таблички имён
cloth('c_stal','#6b6a4e',51,'uniform',acc='#d9b04a'); cloth('c_nap','#27407c',52,'uniform',acc='#e2c05a'); cloth('c_cal','#e4dccb',53); cloth('c_drac','#7a1a22',54,'uniform',acc='#e2c05a'); cloth('c_ivan','#8a5a1c',55,'dress',acc='#d8b04a'); cloth('c_nero','#6a2a78',56)
for n in('c_cal','c_nero'):   # тога: драпировка и кайма
    im=paint(1024,1024,'#e6dfd0' if n=='c_cal' else '#6b2c7a',57,.12,grain=.08,hatch=.1); d=ImageDraw.Draw(im); r=random.Random(5); dk=(120,108,92) if n=='c_cal' else (44,14,52)
    for k in range(18): x0=r.randint(-300,900); d.line([(x0+t*7+20*math.sin(t/9),t*11) for t in range(95)],fill=dk,width=r.choice([3,5,8]))
    b=[(200+t*6,t*11) for t in range(95)]; d.line(b,fill=(122,22,44) if n=='c_cal' else (214,170,60),width=54); wob(d,b,(20,10,12),4,r); d.rectangle([0,955,1024,1000],fill=(122,22,44) if n=='c_cal' else (214,170,60)); save(im,n)
RO=lambda s: ImageFont.truetype(D+'/fonts/RussoOne-Regular.ttf',s)
for k,t in dict(st='СТАЛИН',na='НАПОЛЕОН',ca='КАЛИГУЛА',dr='ДРАКУЛА',iv='ИВАН IV',ne='НЕРОН',ce='ЧАУШЕСКУ',q='? ? ?').items():
    im=paint(900,190,'#17131a',60,.12,hatch=.05); d=ImageDraw.Draw(im); f=RO(118 if len(t)<8 else 112); b=d.textbbox((0,0),t,font=f); d.rectangle([8,8,892,182],outline=(196,24,30),width=12); d.text((450-(b[0]+b[2])/2,95-(b[1]+b[3])/2),t,font=f,fill=(245,240,232) if k!='ce' else (255,60,52)); save(im,'pl_'+k)
im=Image.new('RGB',(64,512)); im.putdata([(int(255*max(0,1-abs(y/511-.0)*1.1)),)*3 for y in range(512) for x in range(64)]); im.save(T+'vgrad.png')
