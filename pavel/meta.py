# таймлайн: имя, начало, конец (сек)
END=100.3
_C=[('roul',0),('piter',7.44),('hats',9.84),('waltz',11.80),('ten',13.40),('cash',15.34),('siber',17.28),('signq',20.00),('rulebig',21.20),('you',23.10),('stack',24.68),('sleep',26.86),('bump',28.16),('mist',29.46),('hook',33.98),('sign',35.48),('dare',37.08),('guard',39.36),('none',41.46),('exile',42.62),('escort',44.52),('tracks',47.08),('pardon',49.82),('ranks',51.22),('pay',55.08),('want',57.80),('died',59.92),('coffin',62.05),('carry',63.36),('count',66.52),('hear',68.12),('quillw',69.44),('line',71.00),('alive',74.18),('dead1',76.20),('sig',78.10),('yell',80.14),('readp',82.04),('look',83.86),('noarg',85.44),('ready',86.70),('spring',89.22),('bedr',90.74),('udar',92.36),('nobdy',94.88),('last',96.66)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'hats','siber','rulebig','bump','tracks','none','ready','last','ten'}
D2={'mist','ranks'}           # рисованные вставки: кадры делает doodle.py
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
