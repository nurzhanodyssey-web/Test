# таймлайн «Дровосек 2: на бис» (черновые времена до озвучки)
_N='roul axed timer city year name write paper tues midn icome house play trump piano pots disc three crank h1 c1 h2 c2 h3 snap broke needle five mute crack step1 step2 raise pot bam freeze bam1 bam2 tap likes faster dance1 dance2 clocks hands sweep lbreak silent raise2 stomp clap sing dawn hat bow leave morn news wanted note note2 last'.split()
_C=[(n,1.2*i) for i,n in enumerate(_N)]; END=1.2*len(_N)+2.6
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'faster','bam','dance1'}
D2={'house'}; VIRT=set(); OLD={}
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={n:.85 for n in('city','come','play','wait','corr','step1','step2','quiet','crack','asleep','last','dawn')}
