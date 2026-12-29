# таймлайн серии «Сбежали все»: планы привязаны к фразам голоса (phrases.json)
import json as _j,os as _o
_d=_o.path.dirname(_o.path.abspath(__file__)); PH=_j.load(open(_d+'/phrases.json'))
def ph(s,e=0,n=0):   # начало (e=1 — конец) n-й фразы, которая начинается с s
    for a,b,t in PH:
        if t.startswith(s):
            if n==0: return b if e else a
            n-=1
    raise KeyError(s)
END=round(ph('заканчивается',1)+1.45,2)
_C=[('h1',0),('h2',ph('Пока')-.12),('h3',ph('Моргнул')-.24),('bed1',ph('Прошлой')-.24),('clk',ph('Три часа')-.10),('bed2',ph('Ты в кровати')-.14),('feed',ph('Лента')-.12),('roul',ph('Один из этих')-.26),
('r2',ph('Листаешь')+.10),('r3',ph('Листаешь',0,1)+.08),('k1',ph('И на кухне')-.30),('k2',ph('За столом')-.22),('smash',ph('Он казнил')-.12),('k3',ph('А на столе')-.18),
('a0',ph('Ты пятишься')-.26),('a1',ph('Там мороз')-.18),('a2',ph('Императрица')-.14),('shootd',ph('У неё за')-.12),('a4',ph('Кофе нельзя')-.20),
('n1',ph('В коридоре')-.24),('n2',ph('Его нельзя')-.14),('n3',ph('Ты моргаешь')-.18),('p1',ph('Сам включ')-.28),('p2',ph('Приказ Павла')-.14),('p3',ph('С его')-.14),
('t1',ph('А вместо')-.22),('lift',ph('Её открыли')-.14),('speaker',ph('И началась')-.10),('t4',ph('Открыть нельзя')-.18),('t5',ph('Не открыть')-.10),
('d1',ph('И тут тебя')-.26),('d2',ph('Домициан')-.18),('mos',ph('Он был ласков')-.14),('e1',ph('Бежать')-.20),('e2',ph('Они со всех')-.06),('e3',ph('Телефон')-.12),('e4',ph('Ты включаешь')-.08),
('e5',ph('Но батарея')-.22),('e6',ph('Ты успеваешь')-.16),('e7',ph('Теперь')-.24),('e8',ph('И пока он')-.22),('e9',ph('Но видео')-.26)]
_C=[(n,round(round(t*60)/60,4)) for n,t in _C]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
# моргания: момент, когда глаза закрыты; в этот миг правители «прыгают»
BLINK=dict(h1=ph('Моргнул')+.22,h2=ph('они ближе')+.30,n1=ph('Ты моргаешь')+.30,n2=ph('и он уже')-.08)
FLK=[ph('Но видео')+.10,ph('Но видео',1)+.12,ph('заканчивается')+.20,ph('заканчивается')+.62]   # свет моргает в финале
HFR={'e1','e3'}
D2={'shootd','mos','lift','speaker','smash','feed'}   # вставки из прошлых серий и лента: кадры берёт post.py
VIRT=set(D2)
RS=1.12
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
_p=_d+'/extra.json'; EXTRA=_j.load(open(_p)) if _o.path.exists(_p) else {}
def todo(n):
    if n in VIRT: return []
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': q=int((RS+.62)*60); L=list(range(0,min(N,q)))+list(range(q,N,2))
    J=[]   # вокруг мгновенных прыжков кадры считаются честно, поток между ними не строится
    for t in list(BLINK.values())+FLK:
        k=round(t*60)-f0
        if 0<k<N: J+=[k-1,k]
    if L[-1]!=N-1: L.append(N-1)
    return sorted(set(L)|set(J)|{k for k in EXTRA.get(n,[]) if k<N})
EXPO={}
if __name__=='__main__':
    for n,a,b in M: print(f'{n:8s} {a:6.2f} {b-a:5.2f}')
    print(len(M),'планов, END',END,'кадров',sum(len(todo(n)) for n,_,_ in M if n not in D2))
