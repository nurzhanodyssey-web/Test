# таймлайн: имя, начало, конец (сек)
END=91.6
_C=[('roul',0),('ice1',8.18),('icebed0',10.02),('pete',12.44),('you',15.44),('bird',17.72),('gun',19.44),('bored',21.42),('cluck',22.62),('bride',25.16),('eleph',27.24),('cage',29.32),('fire',30.72),('bed',32.74),('pillow',33.88),('lockd',35.14),('post',36.66),('rulebig',38.12),('cold1',40.66),('shootd',42.56),('night',44.80),('whisp',45.76),('hand',48.28),('tulup',50.34),('give',51.54),('cold2',52.80),('cold3',53.88),('warm',55.24),('eyes',56.74),('morn',59.46),('dooro',60.28),('alive',61.40),('shout',62.44),('nobody',64.06),('pass_',65.84),('nolook',67.54),('nights',68.72),('nosleep',70.90),('melt',72.96),('drift',75.12),('found',76.22),('sentry',77.60),('pearl',78.48),('flash',79.64),('face',81.54),('ghost',83.12),('autumn',84.00),('figure',86.78),('last',88.74)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'bird','fire','dooro','shout','found','ghost','pillow','last'}
D2={'cluck','shootd'}           # рисованные вставки: кадры делает doodle.py
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': L=list(range(0,216))+list(range(216,N,2))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={}
