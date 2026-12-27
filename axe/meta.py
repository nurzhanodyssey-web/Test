# таймлайн серии «Дровосек, Новый Орлеан 1919»: имя, начало (сек)
END=68.4
_C=[('roul',0),('rule',5.12),('city',7.5),('year',8.65),('come',10.15),('chis',11.5),('eye',12.15),('noaxe',12.88),('yours',14.15),('cops',15.25),('write',16.4),('paper',17.2),('tues',18.32),('midn',19.15),('icome',20.05),('house',20.82),('wait',22.85),('midn2',23.66),('play',24.25),('trump',25.58),('piano',26.1),('pots',26.9),('you',27.55),('disc',28.7),('three',29.7),('crank',31.02),
('h1',32.2),('c1',32.88),('h2',33.42),('c2',33.92),('h3',34.6),('tired',35.08),('sit',36.35),('doze',37.14),('needle',38.55),('quiet',39.75),('crack',40.85),('step1',42.3),('step2',43.12),('corr',43.86),('grab',45.05),('spin',45.86),('sweat',46.46),('jazz',47.16),('halt',47.95),('hush',48.8),('fall',49.55),('asleep',50.64),('morn',51.62),('news',52.95),('wanted',54.85),('still',56.2),('stopf',57.8),('label',58.62),('clk3',60.2),('clk7',61.68),('who',62.8),('last',64.75)]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'spin','grab','jazz','trump'}
D2={'house'}; VIRT=set()
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={n:.85 for n in('city','come','play','wait','corr','step1','step2','quiet','crack','asleep','last')}
