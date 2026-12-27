# таймлайн: имя, начало, конец (сек)
END=106.4
_C=[('roul',0),('isle',6.86),('sold',8.4),('guns',9.64),('aim',10.76),('one',11.6),('elba',13.46),('you',17.7),('job',19.12),('eyes',20.46),('slam',21.75),('rulebig',22.94),('closed',25.66),('prowl',27.0),('bush',28.0),('gard',29.02),('ask',30.9),('nod',31.92),('mon',34.16),('wr1',35.92),('tue',37.06),('wr2',38.36),('wed',39.02),('bird',40.52),('near',42.2),('hole',43.56),('knife',44.78),('peep',47.14),('eye',48.42),('night',50.5),('still',51.28),('hour',52.78),('kick',54.56),('pill',55.62),('pill2',56.84),('flag',58.06),('can',59.86),('dogs',60.32),('lant',60.78),('point',61.36),('runn',63.14),('cliff',64.0),('waves',65.06),('morn',66.42),('left',68.56),('right',70.52),('court',71.98),('wr3',74.14),('dies',76.02),('cof4',78.02),('slab',79.14),('nine',81.36),('open',82.88),('called',84.02),('every',85.42),('rain',87.16),('lidup',88.8),('alive',90.2),('ink',91.42),('remem',93.62),('hand',95.62),('so',97.16),('home',98.46),('lock',99.3),('close',100.34),('hole2',101.62),('out',103.46),('last',104.66)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'guns','hour','pill','dogs','lant','runn','can','rulebig','cof4','every','nine','cliff'}
D2={'elba','court'}           # рисованные вставки: кадры делает doodle.py
VIRT=set()
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
import json as _j,os as _o
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'extra.json'); EXTRA=_j.load(open(_p)) if _o.path.exists(_p) else {}   # кадры, которые ghost.py велел досчитать честно
def todo(n):
    if n in VIRT: return []
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': L=list(range(0,216))+list(range(216,N,2))
    if L[-1]!=N-1: L.append(N-1)
    return sorted(set(L)|{k for k in EXTRA.get(n,[]) if k<N})
EXPO={}
