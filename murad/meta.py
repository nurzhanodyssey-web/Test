# таймлайн: имя, начало, конец (сек)
END=82.9
_C=[('roul',0),('sip',6.60),('crash',7.86),('stam',9.20),('burn',12.16),('city',13.66),('sultan',15.40),('smash',17.30),('talk',18.14),('davul',20.10),('rulebig',21.72),('nwalk',23.60),('disg',25.74),('mace',26.70),('hatch',30.44),('cellar',31.70),('knock',32.92),('five',34.28),('cups5',35.12),('boots',36.16),('giant',37.90),('mumface',38.86),('nodrink',39.62),('cups4',40.86),('three',42.74),('two_',43.68),('pair',44.72),('nod',46.64),('itshim',48.12),('nightst',49.18),('follow',51.02),('run1',52.26),('roofs',52.98),('run2',53.86),('jump',54.60),('run3',55.54),('dead',56.34),('grab',57.18),('mouth',58.30),('guards',59.58),('mute',61.42),('palace',63.54),('knows',64.92),('coal',66.68),('draw',68.52),('eyes',70.84),('isahm',71.62),('lock',72.86),('knock3',74.32),('smile',76.40),('offer',77.82),('last',79.86)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'crash','smash','hatch','run1','roofs','run2','jump','run3','dead','grab','smile','davul','knock'}
D2={'talk','mace','draw'}           # рисованные вставки: кадры делает doodle.py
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
