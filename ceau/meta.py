# таймлайн: имя, начало, конец (сек), эффекты для пост-обработки
END=82.3
M=[('roul',0,6.55),('desk',6.55,7.45),('hero',7.45,8.85),('milit',8.85,10.82),('city',10.82,11.72),('calend',11.72,13.62),('thermo',13.62,14.90),('bed',14.90,16.38),('bulb',16.38,18.28),('queue',18.28,19.22),('clock',19.22,20.24),('tvroom',20.24,21.97),('tvhim',21.97,23.34),('him',23.34,24.56),('scept',24.56,25.50),('dog',25.50,27.47),('phone',27.47,28.60),('listen',28.60,29.75),('rule',29.75,30.93),('finger',30.93,32.85),('store',32.85,34.72),('carry',34.72,36.68),('abc',36.68,38.38),('magn',38.38,39.98),('jump',39.98,41.80),('cut',41.80,43.24),('ion',43.24,44.60),('hit1',44.60,45.20),('awake',45.20,45.90),('hit2',45.90,46.83),('ionpap',46.83,48.15),('leaf',48.15,49.26),('stair',49.26,51.47),('car',51.47,52.99),('empty',52.99,54.49),('dust',54.49,56.02),('who',56.02,57.33),('square',57.33,58.68),('balc',58.68,60.04),('silent',60.04,61.10),('whist',61.10,61.62),('himeyes',61.62,61.98),('roof',61.98,62.95),('heli',62.95,63.88),('sciss',63.88,64.88),('flaghole',64.88,65.82),('arch',65.82,68.20),('give',68.20,69.56),('nota',69.56,71.24),('text',71.24,72.68),('jump2',72.68,74.90),('mine',74.90,76.46),('old',76.46,77.98),('tea',77.98,80.09),('smile',80.09,82.30)]
FPS=30
def frames(n):
    if n in('tvsrc','portrait','wedding'): n='tvhim'
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
# экспозиция по планам (по умолчанию .45)
EXPO=dict(desk=1.0,hero=.85,milit=.65,calend=.9,thermo=.5,bed=.75,bulb=.3,queue=.5,tvroom=.75,tvhim=.8,dog=.65,phone=.6,listen=.65,rule=.7,finger=.65,store=.95,abc=.85,magn=.55,cut=1.0,ion=.85,hit1=.85,hit2=.85,awake=.7,ionpap=.7,leaf=.85,stair=.55,empty=1.0,dust=.75,who=.85,arch=.6,text=.6,mine=.75,old=.8,tea=.85,smile=.6,city=.6,car=.5,clock=.5,sciss=.35,flaghole=.3,silent=.35,whist=.35,himeyes=.3,square=.4,balc=.4,roof=.4,heli=.35,jump=.45,jump2=.4,give=.5,nota=.4,roul=.35)
