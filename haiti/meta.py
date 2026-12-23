# таймлайн: имя, начало, конец (сек)
END=77.9
M=[('roul',0,6.65),('yard',6.65,8.80),('boots',8.80,10.45),('palace',10.45,11.78),('doc',11.78,12.98),('baron',12.98,13.85),('cars',13.85,16.20),('macs',16.20,18.45),('barbo',18.45,19.62),('cane',19.62,20.90),('fire',20.90,22.42),('door',22.42,23.55),('dogfire',23.55,25.45),('order',25.45,26.32),('posters',26.32,28.30),('rule',28.30,29.72),('rulebig',29.72,32.15),('came',32.15,33.86),('night',33.86,35.45),('lime',35.45,36.50),('paint',36.50,37.75),('shake',37.75,38.62),('huts',38.62,41.25),('inside',41.25,43.42),('burst',43.42,44.55),('chase1',44.55,46.65),('chase2',46.65,47.95),('chase3',47.95,48.98),('chase4',48.98,50.22),('light',50.22,51.52),('mcface',51.52,53.02),('white2',53.02,54.02),('passby',54.02,55.36),('drop',55.36,57.00),('rain',57.00,58.42),('turn',58.42,59.35),('run2',59.35,60.70),('fence',60.70,61.70),('home',61.70,62.95),('bolt',62.95,64.42),('relief',64.42,65.50),('nodog',65.50,66.95),('prints',66.95,68.72),('paws',68.72,70.12),('feet',70.12,71.52),('man',71.52,73.32),('hand',73.32,75.45),('end',75.45,77.90)]
FPS=60                      # итоговая частота
HFR={'burst','chase1','chase2','chase3','chase4','run2','fence','home','shake','cane','posters','cars'}   # рендерим честные 60 к/с, остальное 30 + досчёт кадра по движению
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR else 2
def todo(n):                 # номера кадров (от начала плана), которые рендерим
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': L=list(range(0,216))+list(range(216,N,2))   # прокрутка капсул честно в 60 к/с
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO=dict(huts=1.0,nodog=.85,relief=.75,bolt=.7,prints=.6,paws=.7,feet=.7,man=.7,hand=.6,night=.65,came=.65,lime=.6,cane=.7,fence=.65)
