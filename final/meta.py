# таймлайн финала «Рулетка судьбы: Монте-Карло, 1913» (времена от фраз голоса, phr.json)
import json,os
_J=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/phr.json')); _P=[r[0] for r in _J]; _E=_J[-1][1]; p=lambda i,d=-.05:round(_P[i]+d,3)
_C=[('roul',0),('you',p(3,-.12)),('fall',p(3,.60)),('monte',p(4,-.08)),('year',p(5,.35)),('hall',p(6,-.06)),('nums',p(7,-.08)),('sum',p(9,-.08)),('rule1',p(10,-.10)),('rule2',p(11,-.04)),
('ball1',p(12,-.12)),('blk1',p(13,-.10)),('ball2',p(14,-.10)),('blk2',p(15,-.10)),('ten',p(16,-.08)),('shout',p(17,-.06)),('allin',p(19,-.12)),('blk3',p(20,-.30)),
('fift',p(21,-.10)),('rings',p(22,-.06)),('twen',p(23,-.12)),('house',p(24,-.08)),('blk4',p(25,-.28)),('rake',p(25,.52)),
('coin',p(26,-.10)),('whisp',p(27,-.12)),('turn',p(29,-.10)),('holm',p(30,-.12)),('axm',p(31,-.10)),('jr',p(32,-.10)),('emp',p(33,-.10)),('all',p(34,-.14)),('croup',p(35,-.12)),('noface',p(36,-.10)),
('recall',p(37,-.14)),('put',p(38,-.06)),('jump',p(39,-.20)),('red1',p(40,-.08)),('blkh',p(41,-.08)),('red2',p(42,-.08)),('b26',p(43,-.34)),('b26b',p(44,-.06)),('win',p(45,-.06)),
('stand',p(46,-.18)),('clap',p(47,-.08)),('hatoff',p(48,-.20)),('man',p(49,-.10)),('smile',p(50,-.12)),('hatdn',p(52,-.12)),('shade',p(52,1.02)),('hands',p(53,-.18)),('now',p(54,-.14)),('last',round(_E+.12,3))]
END=round(_E+3.7,2)
M=[(n,t,(_C[i+1][1] if i+1<len(_C) else END)) for i,(n,t) in enumerate(_C)]
FPS=60
HFR={'roul','fall','jump','blk1','blk2','blk3','blk4','red1','blkh','red2','b26','clap','rings'}
D2=set(); VIRT=set(); OLD={}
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
