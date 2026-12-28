# таймлайн «Доктор Холмс: пять дверей» (времена от фраз голоса, phr.json)
import json,os
_J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/phr.json')); _P=[r[0] for r in _J]; _E=_J[-1][1]; p=lambda i,d=-.05:round(_P[i]+d,3)
_C=[('roul',0),('rent',p(1,-.03)),('doors5',p(2,-.08)),('fair',p(5)),('year',p(6,.55)),('crowd',p(8,-.25)),('full',p(9,-.10)),('street1',p(10,-.12)),('place',p(11,-.08)),
('polite',p(12,-.10)),('handsome',p(13,-.03)),('smile',p(14,-.03)),('key',p(15,-.10)),('enter',p(16,-.05)),('close',p(17,-.05)),('scr1',p(18,-.03)),('scr2',p(19,-.20)),
('click',p(20,-.10)),('nohand',p(21,-.05)),('window',p(22,-.08)),('lamp',p(24,-.10)),('hiss',p(25,.02)),('gas',p(27,-.10)),('sock',p(28,-.12)),('plug',p(29,-.05)),('peep',p(30,-.12)),('eye',p(31,-.13)),('waits',p(32,-.05)),
('draft',p(33,-.14)),('d1',p(34,-.10)),('d1b',p(35,-.10)),('d2',p(36,-.08)),('d2b',p(37,-.06)),('d2c',p(38,-.05)),('d3',p(39,-.08)),('d3b',p(40,-.10)),('d3c',p(41,-.05)),
('steps',p(42,-.18)),('walks',p(43,-.05)),('plan',p(44,-.05)),('d4',p(45,-.16)),('fall',p(46,-.05)),('fall2',p(46,.66)),('cellar',p(47,-.24)),('furn',p(48,-.05)),('cases',p(49,-.05)),('cases2',p(50,-.04)),('tag',p(51,-.05)),('tag2',p(52,-.08)),
('d5',p(53,-.16)),('locked',p(54,-.05)),('keyin',p(55,-.08)),('turn',p(56,-.06)),('out',p(57,-.10)),('people',p(58,-.03)),('air',p(59,-.04)),('saved',p(60,-.05)),
('police',p(61,-.20)),('police2',p(61,1.28)),('count',p(62,-.10)),('run2',p(64,-.18)),('hotel2',p(65,-.06)),('host2',p(66,-.06)),('key2',p(67,-.06)),('close2',p(68,-.10)),('quiet',p(69,-.16)),('last',round(_E+.10,3))]
END=round(_E+3.9,2)
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'locked','tag2','roul','click','fall','fall2','out','d1'}
D2={'plan'}; VIRT=set(); OLD={}
def frames(n):
    for a,b,c in M:
        if a==n: return round(b*FPS),round(c*FPS)
def step(n): return 1 if n in HFR or n in D2 else 2
def todo(n):
    f0,f1=frames(n); N=f1-f0; L=list(range(0,N,step(n)))
    if L[-1]!=N-1: L.append(N-1)
    return L
EXPO={}
if __name__=='__main__': [print(n,a,round(b-a,2)) for n,a,b in M]; print(END,len(M),sum(len(todo(n)) for n,_,_ in M if n not in D2))
