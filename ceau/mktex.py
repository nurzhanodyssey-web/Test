from tex import *
wallpaper('wall_flat','#8f7f55','#6d4a34',3); wallpaper('wall_ion','#5f6f68','#39504a',9)
save(paint(1024,1024,'#b9ab8c',4,.14,dirt=.3),'plaster'); save(paint(1024,1024,'#6d7a78',5,.18,dirt=.5),'plaster_g'); save(paint(1024,1024,'#8d8b88',6,.16,dirt=.5,hatch=.09),'concrete'); save(paint(1024,1024,'#dfe4ea',7,.05,hatch=.02),'snow')
planks('parquet','#7a4e2c',11,8); planks('wood_dark','#4a2c1b',12,5); planks('wood_desk','#8a5a32',13,4,True)
tiles('tiles_ch','#c9c2b0','#3b3a3c',14,8); tiles('tiles_w','#b7c0b8','#a9b4ae',15,8)
facade('fac_a','#a19c94',21); facade('fac_b','#8f959c',22,lit=.16); facade('fac_c','#a8957f',23,lit=.07)
cloth('c_you','#5b4a3a',31); cloth('c_wife','#6e2f36',32,acc='#d8b86a'); cloth('c_ion','#6d6a4a',33,'knit'); cloth('c_mil','#3d4a5e',34,'uniform'); cloth('c_sec','#1f1d1f',35); cloth('c_suit','#23262f',36,'suit'); cloth('c_q1','#4a5148',37); cloth('c_q2','#5e4a55',38); cloth('c_q3','#3e4552',39); cloth('c_dress','#4f6a5c',40,'dress'); cloth('c_vest','#7d6b4f',41,'knit'); cloth('c_vest2','#5c3f46',42,'knit'); cloth('c_him','#20242e',43,'suit')
skin('skin_a','#c98f6b',51); skin('skin_b','#b27a55',52); skin('skin_c','#d5a688',53)
f=paint(512,512,'#4b3a2b',61,.35,hatch=0); hatching(f,3,.5,n=4000,ln=16); save(f,'fur')
def knit(n,c,s):
    im=paint(512,512,c,s,.1); d=ImageDraw.Draw(im); k=tuple(int(q*.5) for q in col(c))
    for y in range(0,512,18):
        for x in range(0,512,18): d.line([x,y,x+9,y+12,x+18,y],fill=k,width=2)
    save(im,n)
knit('t_knit','#6b3532',62); knit('t_scarf','#8c6f3a',63)
im=paint(512,512,'#7c2430',64,.1); d=ImageDraw.Draw(im); r=random.Random(4)
for _ in range(60):
    x,y=r.random()*512,r.random()*512; c=r.choice([(222,184,90),(214,205,190),(60,110,80)])
    for a in range(5): d.ellipse([x+11*math.cos(a*1.257)-7,y+11*math.sin(a*1.257)-7,x+11*math.cos(a*1.257)+7,y+11*math.sin(a*1.257)+7],fill=c)
    d.ellipse([x-5,y-5,x+5,y+5],fill=(40,20,14))
save(im,'t_flower')
# ковёр
im=paint(1024,1448,'#6d1e22',65,.12); d=ImageDraw.Draw(im); r=random.Random(2)
for k,(c,w) in enumerate((('#1d2440',34),('#c9a45a',12),('#1f3b34',30),('#c9a45a',8))): q=30+k*44; d.rectangle([q,q,1024-q,1448-q],outline=col(c),width=w)
for i in range(3):
    cy=360+i*364; 
    for k,c in enumerate(('#c9a45a','#1d2440','#b8432f','#d9cdb0')): R=170-k*38; d.polygon([(512,cy-R),(512+R*1.2,cy),(512,cy+R),(512-R*1.2,cy)],fill=col(c))
hatching(im,1,.12,ln=20); save(im,'carpet')
