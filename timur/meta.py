# таймлайн: имя, начало, конец (сек)
END=88.1
_C=[('roul',0),('tomb',7.46),('open_',9.45),('samar',11.22),('oper',13.62),('sci',15.76),('towers',18.38),('field',20.52),('limp',23.30),('hand3',24.45),('rulebig',26.96),('chai',30.98),('book',32.95),('warn',35.00),('wars',36.30),('nod',37.60),('third',38.78),('laugh',40.66),('film3',41.76),('lift',43.46),('dark',44.92),('skel',46.45),('knee',47.86),('him',48.84),('guard',50.24),('step1',52.46),('step2',54.30),('limper',56.20),('run1',57.68),('run2',58.96),('run3',60.30),('near',61.95),('lock',62.66),('dawn',64.62),('nobody',65.72),('speaker',66.82),('war',68.24),('dev',70.06),('two',71.60),('piala',73.26),('sculpt',76.20),('cheek',78.46),('beard',79.38),('eyes',80.30),('know',81.38),('face',82.86),('last',85.16)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'lift','dark','run1','run2','run3','near','lock','speaker','step2','limper','open_'}
D2={'towers','wars'}           # рисованные вставки: кадры делает doodle.py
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
