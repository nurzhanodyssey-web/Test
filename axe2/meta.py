# таймлайн «Дровосек 2: на бис» (времена от фраз голоса, phr.json)
import json,os
_P=[r[0] for r in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/phr.json'))]; p=lambda i,d=-.06:round(_P[i]+d,3)
_E=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/phr.json'))[-1][1]
_C=[('roul',0),('axed',p(2,-.11)),('timer',p(3,-.05)),('city',p(4)),('year',p(5,-.03)),('name',p(6,-.16)),('write',p(7)),('paper',p(7,.72)),('tues',p(8,-.05)),('midn',p(8,.47)),('icome',p(9,-.03)),('house',p(10,-.04)),
('play',p(12)),('jazz',p(13,.78)),('trump',p(14)),('piano',p(15,-.04)),('pots',p(16,-.04)),('disc',p(17)),('three',p(18,-.05)),('crank',p(19,.0)),('label',p(21,-.13)),('h1',p(22,.06)),('c1',p(23,-.05)),('h2',p(24,-.24)),('c2',p(25,-.05)),('h3',p(26,-.33)),('snap',p(27,-.36)),
('broke',p(28,-.04)),('needle',p(29)),('five',p(30)),('mute',p(31)),('crack',p(32,-.02)),('step1',p(33,-.13)),('step2',p(34,-.10)),('raise',p(35)),('pot',p(36)),('bam',p(37,-.18)),('freeze',p(38)),('bam1',p(39,-.08)),('bam2',p(41,-.55)),('tap',p(42,-.10)),('likes',p(43)),('faster',p(44,-.05)),('dance1',p(45,-.05)),('dance2',p(45,1.02)),
('clocks',p(46)),('hands',p(48)),('sweep',p(49)),('lbreak',p(51)),('silent',p(52)),('raise2',p(53)),('stomp',p(54)),('clap',p(55,-.04)),('sing',p(56,-.04)),('dawn',p(57)),('hat',p(58)),('bow',p(59)),('leave',p(60)),('morn',p(61)),('news',p(62,-.03)),('wanted',p(63)),('note',p(64)),('note2',p(65)),('last',round(_E+.12,3))]
END=round(_E+3.75,2)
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
