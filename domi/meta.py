# таймлайн: планы привязаны к фразам голоса (phrases.json)
import json as _j,os as _o
_d=_o.path.dirname(_o.path.abspath(__file__)); PH=_j.load(open(_d+'/phrases.json'))
def ph(s,e=0):   # начало (e=1 — конец) фразы, которая начинается с s
    for a,b,t in PH:
        if t.startswith(s): return b if e else a
    raise KeyError(s)
END=round(ph('улыбаешься',1)+1.75,2)
_C=[('hk1',0),('hk2',ph('А на твоём')-.05),('hk3',ph('могильная')-.10),('roul',ph('Смотрим')-.10),
('rome',ph('Рим.')-.32),('fly',ph('Император часами')-.10),('fly2',ph('Император часами')+.96),('mir',ph('Стены он')-.14),('mir2',ph('Стены он')+1.32),
('mos',ph('Вчера он')-.20),('rulebig',ph('Если он')-.22),('night',ph('Ночь.')-.30),('walls',ph('Чёрные стены')-.18),('ceil',ph('Чёрный потолок')-.10),('flr',ph('Чёрный пол.')-.08),
('row',ph('И у каждого')-.16),('yours',ph('А на этой')-.20),('name',ph('твоё имя')-.10),('shad',ph('Из темноты')-.24),('behind',ph('И встают')-.08),('food',ph('Еда тоже')-.18),('dead',ph('Так в Риме')-.12),
('ch1',ph('Ешь или')-.18),('c3',ph('Три!')-.08),('c2',ph('Два!')-.08),('c1',ph('Один!')-.08),('eat',ph('Ты ешь')-.22),('talks',ph('Говорит')-.14),('death',ph('И только')-.10),('over',ph('Ужин окончен')-.22),('alive',ph('Все живы')-.08),
('lit',ph('Но домой')-.18),('inlit',ph('Молча.')-.16),('home',ph('Дом.')-.24),('bolt',ph('Засов.')-.12),('exh',ph('Ты выдыхаешь')-.14),('knock',ph('И тут стук')-.62),('ch2',ph('Открыть')-.14),('ch2b',ph('Открыть',1)+.14),
('sold',ph('За дверью')-.22),('hands',ph('А в руках')-.10),('slab2',ph('твоя плита')-.10),('silver',ph('Она серебряная')-.22),('gift',ph('Это подарок')-.08),('gshad',ph('И даже тень')-.10),('kind',ph('Какой он')-.24),('dgrin',ph('добрый.')-.06),('run2',ph('Беги.')-.14),
('stay',ph('Но ты не')-.30),('band',ph('Ты неделю')-.14),('week',ph('Ты неделю')+.72),('used',ph('Все привыкли')-.10),('stars',ph('Звёзды')-.22),('fifth',ph('Пятый.')-.12),('asks',ph('Он спрашивает')-.18),('sixth',ph('«Шестой»')-.12),('relief',ph('Он выдыхает')-.18),
('enter',ph('И тут входишь')-.20),('with',ph('С той самой')-.10),('nameon',ph('Только имя')-.12),('his',ph('его.')-.10),('looks',ph('Он поднимает')-.30),('smile',ph('А ты...')-.16),('last',ph('улыбаешься',1)+.22)]
_C=[(n,round(round(t*60)/60,4)) for n,t in _C]
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'fly2','hk3','knock','gift','week','bolt'}
D2={'mos','stars'}           # рисованные вставки-мозаики: кадры делает doodle.py
VIRT=set()
RS=2.35   # рулетка: до этой секунды плана — быстрая прокрутка, все кадры честно
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
_p=_d+'/extra.json'; EXTRA=_j.load(open(_p)) if _o.path.exists(_p) else {}   # кадры, которые ghost.py велел досчитать честно
def todo(n):
    if n in VIRT: return []
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if n=='roul': q=int((RS+.75)*60); L=list(range(0,q))+list(range(q,N,2))
    if L[-1]!=N-1: L.append(N-1)
    return sorted(set(L)|{k for k in EXTRA.get(n,[]) if k<N})
EXPO={}
if __name__=='__main__':
    for n,a,b in M: print(f'{n:8s} {a:6.2f} {b-a:5.2f}')
    print(len(M),'планов, END',END,'кадров',sum(len(todo(n)) for n,_,_ in M if n not in D2))
