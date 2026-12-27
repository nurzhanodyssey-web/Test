# таймлайн серии «Лифт в прошлое: Страсбург, 1518»: имя, начало, конец (сек)
END=83.2
_C=[('drop',0),('shaft',1.0),('p1912',2.0),('p1793',2.62),('p1666',3.24),('land',3.95),('rule',8.25),('sil',9.7),('july',12.2),('heat',13.2),('out',14.28),('nomus',17.55),('face',18.86),('night',20.5),('day3',23.25),('w34',25.85),('w400',28.3),('cry',30.75),('legs',32.9),('doc',34.9),('stage',37.6),('worse',40.7),('fall',42.7),('lying',44.0),('ban',46.95),('late',48.65),('cart',49.8),('shoes',51.65),('crowd',54.35),('hear',57.45),('foot',59.25),('beat',61.25),('grab',63.25),('whisp',65.1),('run',66.35),('lift',67.25),('inn',70.1),('quiet',73.3),('music',76.1),('last',80.1)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'p1912','p1793','p1666','run','shaft','drop'}
D2={'stage'}; VIRT=set()
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={n:.85 for n in('july','heat','out','nomus','face','day3','w34','w400','cry','legs','worse','fall','lying','ban','late','cart','crowd','hear','foot','beat','grab','whisp','run','lift','rule')}|{'land':.75}
