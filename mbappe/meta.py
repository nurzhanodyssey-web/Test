# таймлайн: имя, начало, конец (сек)
END=105.0
_C=[('roul',0),('you',8.02),('stad',10.36),('score',11.86),('orange',14.30),('throw',15.90),('catch',16.96),('door',18.10),('walkin',20.40),('gen',21.76),('freeze',23.44),('coach1',24.94),('flick',26.50),('coach2',27.36),('board1',28.80),('board2',30.76),('rule',32.86),('rulebig',34.12),('hugoq',36.02),('goalk',37.38),('longer',39.04),('goal1',42.00),('kick1',43.46),('goal2',45.06),('pen',47.16),('sad',49.50),('lose',50.64),('bag',52.16),('varr',53.50),('rew',55.80),('oran2',58.66),('hugo2',59.76),('alone',60.98),('watch1',63.70),('watch2',65.66),('boom17',67.34),('slam',69.76),('kneeR',71.80),('press',73.72),('kneeL',75.26),('water',76.88),('miss',78.72),('point',80.46),('standup',82.22),('finger',83.36),('hugo3',85.14),('red',86.56),('handb',87.96),('gloves',89.14),('keeper',90.66),('dial',92.10),('zoom',93.20),('congr',97.50),('goalie',99.32),('last',101.50)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'throw','catch','kick1','pen','slam'}
D2={'rule','lose'}           # рисованные вставки: кадры делает doodle.py
VIRT={'rew'}                 # перемотка собирается в post.py из кадров других планов задом наперёд
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    if n in VIRT: return []
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': L=list(range(0,216))+list(range(216,N,2))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={}
