# записка Дровосека для версии 2
exec(open('../axe/mktex_ax.py').read().split('# ----')[0].split("paper('np1'")[0]) if 0 else None
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import random
q=random.Random(4); im=Image.new('RGB',(900,1200),(232,220,188)); d=ImageDraw.Draw(im)
for _ in range(900): x,y=q.randint(0,900),q.randint(0,1200); d.line([(x,y),(x+q.randint(8,60),y+q.randint(-3,3))],fill=(218,204,168),width=2)
for e in range(26): d.rectangle([e,e,899-e,1199-e],outline=(150+e*3,128+e*3,92+e*3))
f=lambda s: ImageFont.truetype('fonts/MarckScript-Regular.ttf',s)
def ct(y,t,s,c,a=0):
    w=f(s).getlength(t); L=Image.new('RGBA',(900,400),(0,0,0,0)); ImageDraw.Draw(L).text((450-w/2,60),t,font=f(s),fill=c); L=L.rotate(a,resample=3,center=(450,150)); im.paste(L,(0,y),L)
ct(60,'Мне',190,(24,18,30)); ct(250,'понравилось!',170,(24,18,30),2); d.line([(120,560),(780,548)],fill=(150,20,18),width=9)
ct(560,'Завтра',210,(150,16,14),-2); ct(770,'на бис',250,(150,16,14),3); ct(1010,'Дровосек',90,(24,18,30))
im.save('tex/note2.png'); print('ok')
