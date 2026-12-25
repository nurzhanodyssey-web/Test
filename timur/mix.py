# mix.py — сведение серии 17: голос + дарбука, давул, уд, зурна + ~300 звуков -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',my='../ceau/sfx/',ner='../nero/sfx/',q='../qin/sfx/',m='sfx/')
OFF={'my/key':.05,'q/shovel':.24,'m/cup':.15,'m/tiles':.19}
def s(n):
    if n not in C:
        a,b=n.split('/'); x=load(f'{D}/{P[a]}{b}.mp3'); C[n]=x[int(OFF.get(n,0)*SR):]/max(1e-4,np.abs(x).max())
    return C[n]
fx=np.zeros((N,2),np.float32); bed=np.zeros((N,2),np.float32); rg=np.random.default_rng(3)
def put(x,t,g=1,a=0,d=None,fi=.004,fo=.08,rate=1,pan=0,bus=fx,rev=False,lp=None,hp=None):
    x=x[int(a*SR):]; 
    if rate!=1: n=int(len(x)/rate); i=np.linspace(0,len(x)-1.01,n); j=i.astype(int); f=(i-j)[:,None]; x=x[j]*(1-f)+x[j+1]*f
    if d: x=x[:int(d*SR)]
    x=x.astype(np.float32).copy()
    if rev: x=x[::-1].copy()
    if lp or hp: 
        X=np.fft.rfft(x,axis=0); fr=np.fft.rfftfreq(len(x),1/SR)[:,None]
        if lp: X/=np.sqrt(1+(fr/lp)**6)
        if hp: X*=1/np.sqrt(1+(hp/np.maximum(fr,1))**6)
        x=np.fft.irfft(X,len(x),axis=0).astype(np.float32)
    n=len(x); k=min(int(fi*SR),n); x[:k]*=np.linspace(0,1,k)[:,None]; k=min(int(fo*SR),n); x[n-k:]*=np.linspace(1,0,k)[:,None]
    x*=g*np.array([min(1,1-pan),min(1,1+pan)],np.float32); i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    m=min(len(x),N-i); 
    if m>0: bus[i:i+m]+=x[:m]
tt=lambda d:np.arange(int(d*SR))/SR
st=lambda x:np.stack([x,x],1).astype(np.float32)
def bandn(d,lo,hi):
    n=int(d*SR); X=np.fft.rfft(rg.normal(0,1,(n,2)),axis=0); f=np.fft.rfftfreq(n,1/SR)[:,None]; X*=np.exp(-((np.log(np.maximum(f,1))-math.log(math.sqrt(lo*hi)))/(math.log(hi/lo)*.5))**2); x=np.fft.irfft(X,n,axis=0); return (x/np.abs(x).max()).astype(np.float32)
def whoosh(d=.45,lo=300,hi=3000,pk=.6):
    a=bandn(d,lo,hi); u=np.linspace(0,1,len(a)); e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6); return a*e[:,None]
def sub(d=.9,f0=95,f1=34): t=tt(d); ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*11))/SR; x=np.tanh(1.8*np.sin(ph))*np.exp(-t*4.2); return st(x)
def tick(f=2600,d=.05): t=tt(d); return st((np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.53*t))*np.exp(-t*130)+rg.normal(0,.3,len(t))*np.exp(-t*400))
def riser(d=1.2): t=tt(d); u=t/d; x=np.sin(2*np.pi*np.cumsum(180+900*u**2.4)/SR)*.35; return (st(x)+bandn(d,800,6000)*.8)*(u**2.6)[:,None]
def buzz(d): t=tt(d); x=np.sign(np.sin(2*np.pi*100*t))*.3+np.sin(2*np.pi*200*t)*.3+rg.normal(0,.05,len(t)); return st(x)
def tone(d,f): t=tt(d); return st(np.sin(2*np.pi*f*t)*np.minimum(1,t*3))
def sting(d=1.6,fs=(110,116.5,155.6,233)):   # диссонансный «струнный» аккорд
    t=tt(d); x=sum(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*5.5*t+i)*.12)+.5*np.sin(4*np.pi*f*t)+.33*np.sin(6*np.pi*f*t) for i,f in enumerate(fs)); return st(np.tanh(x*.5)*np.minimum(1,t*22)*np.exp(-t*1.6))

# ================= синтез
def drum(f0=150,f1=78,d=.42,dec=9,slap=.25): t=tt(d); ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*38))/SR; x=np.sin(ph)*np.exp(-t*dec)+.35*np.sin(ph*1.59)*np.exp(-t*dec*2.2); return st(np.tanh(1.5*x))*.9+bandn(d,900,5000)*slap*np.exp(-t*85)[:,None]
LOW,MID,HI,SLP=drum(),drum(290,205,.26,17,.35),drum(420,330,.18,24,.45),drum(520,400,.12,38,1.1)
def shaker(d=.07): t=tt(d); return bandn(d,5000,12000)*(np.exp(-t*55)*np.minimum(1,t*300))[:,None]
SHK=shaker()
def beat(t0,t1,bpm,g,pat,sh=.0,ramp=0,bus=None):
    # шаблон на 16 шестнадцатых: L M H S . ; барабаны «тамбу»
    q=60/bpm/4; i=0; t=t0
    while t<t1-.02:
        k=g*(1-ramp+ramp*(t-t0)/(t1-t0)); c=pat[i%len(pat)]; jt=rg.normal(0,.0025)
        if c!='.': put(dict(L=LOW,M=MID,H=HI,S=SLP)[c],t+jt,k*dict(L=1.0,M=.62,H=.5,S=.42)[c]*(1+.12*rg.normal()),pan=dict(L=0,M=-.25,H=.25,S=.1)[c],bus=fx if bus is None else bus)
        if sh and i%2==0: put(SHK,t+jt,k*sh*(1.3 if i%4==0 else .7),pan=.3)
        t+=q; i+=1
def thunder(d=2.6): t=tt(d); a=bandn(d,28,150)*(np.minimum(1,t*30)*np.exp(-t*1.5))[:,None]*1.2; b=bandn(d,300,4500)*(np.exp(-t*9)*.6+.18*np.exp(-t*2.2)*(np.sin(t*37)*np.sin(t*23+1)>.1))[:,None]; return np.tanh(1.4*(a+b)).astype(np.float32)
def rainfx(d,g=1):
    x=bandn(d,900,9000)*.5+bandn(d,250,1400)*.35; n=int(d*70)
    for _ in range(n): p=int(rg.random()*(len(x)-900)); m=np.arange(700)/SR; x[p:p+700]+=(np.sin(2*np.pi*(1400+3200*rg.random())*m)*np.exp(-m*420)*(.05+.16*rg.random()))[:,None]*np.array([rg.random(),rg.random()])
    return (x*g).astype(np.float32)
def whistle(d=.62): t=tt(d); f=2350+90*np.sign(np.sin(2*np.pi*27*t)); x=np.sin(2*np.pi*np.cumsum(f)/SR)*(.55+.45*np.sin(2*np.pi*27*t)); return st(x*np.minimum(1,t*40)*np.minimum(1,(d-t)*14))*.8+bandn(d,2000,5000)*.12
def pant(d,rate=4.6): t=tt(d); u=(t*rate)%1; e=np.where(u<.5,np.sin(u*2*np.pi)**2,.55*np.sin((u-.5)*2*np.pi)**2); return bandn(d,700,3600)*e[:,None]
def drip(f=900,d=.45): t=tt(d); ph=2*np.pi*np.cumsum(f*(1+.9*np.minimum(1,t*16)))/SR; return st(np.sin(ph)*np.exp(-t*24))+bandn(d,1500,6000)*.25*np.exp(-t*110)[:,None]
def echo(x,t,g,n=3,dt=.17,k=.42,**kw): [put(x,t+i*dt,g*k**i,lp=(None if i==0 else 2600/(i)),pan=(0,.4,-.4,.2)[i%4],**kw) for i in range(n)]
def growl(d=1.4,f=62): t=tt(d); f_=f*(1+.05*np.sin(t*9)); ph=2*np.pi*np.cumsum(f_)/SR; x=sum(np.sin(ph*k+k)/k**.7 for k in range(1,14))*(.5+.5*np.abs(np.sin(2*np.pi*13.5*t+2*np.sin(t*5))))**1.5; return st(np.tanh(x*.6)*np.minimum(1,t*5)*np.minimum(1,(d-t)*8))
def step(lp=900,d=.10): t=tt(d); return bandn(d,90,lp)*(np.exp(-t*48)*np.minimum(1,t*900))[:,None]
def runsteps(t0,t1,r,g,off=0,wet=0,lp=1100):
    t=t0+off; i=0
    while t<t1: put(step(lp),t,g*(1+.2*rg.normal()),pan=-.15 if i%2 else .15); wet and put(bandn(.14,1500,7000)*np.exp(-tt(.14)*32)[:,None],t+.01,g*wet); t+=1/r; i+=1
def breath(d,lo=500,hi=2600): t=tt(d); return bandn(d,lo,hi)*(np.sin(np.minimum(1,t/d)*np.pi)**1.4)[:,None]
W=lambda n,g=.30,**k: put(whoosh(**k),T0[n]-.24,g)
H=lambda n,g=.5,dt=0,**k: put(sub(**k),T0[n]+dt,g)
HAVE=lambda n: os.path.exists(f'{D}/sfx/{n}.mp3')
def pluck(f,d=1.6,br=.5):   # струна (Карплус — Стронг): гуцинь
    n=int(SR/f); x=rg.uniform(-1,1,n); k=max(1,int((1-br)*12)); x=np.convolve(np.tile(x,3),np.ones(k)/k,'same')[n:2*n]; o=[]
    for _ in range(int(d*SR/n)+1): o.append(x); x=.4985*(x+np.roll(x,1))
    y=np.concatenate(o)[:int(d*SR)]; return st(y/np.abs(y).max()*np.minimum(1,(d-tt(d)[:len(y)])*6))
def bell(f=520,d=2.4,dec=2.0): t=tt(d); return st(sum(g*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*dec*(1+.7*i)) for i,(r,g) in enumerate(((1,.8),(1.5,.35),(2.0,.5),(2.74,.35),(3.76,.22),(5.1,.12))))*np.minimum(1,t*600)*.5)
def clang(d=.9): t=tt(d); return st(sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*(5+i*2.2)) for i,f in enumerate((1180,1745,2610,3320,4870,6100)))*.22)+bandn(d,2500,9000)*.7*np.exp(-t*60)[:,None]
def dagu(f0=128,f1=58,d=.9): t=tt(d); ph=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*26))/SR; x=np.sin(ph)*np.exp(-t*4.6)+.45*np.sin(ph*1.6)*np.exp(-t*9)+.2*np.sin(ph*2.3)*np.exp(-t*14); return st(np.tanh(1.7*x))+bandn(d,500,3200)*.30*np.exp(-t*60)[:,None]
DG=dagu(); LOW=DG
def flies(d,seed=1):
    t=tt(d); o=np.zeros((len(t),2),np.float32); r=np.random.default_rng(seed)
    for i in range(5):
        f=170+60*r.random()+18*np.sin(2*np.pi*(1.2+r.random())*t+i*2); ph=np.cumsum(f)/SR; x=(2*(ph%1)-1)*(.15+.85*np.maximum(0,np.sin(2*np.pi*(.5+.6*r.random())*t+r.random()*6))**2); p=np.sin(2*np.pi*(.4+.5*r.random())*t+r.random()*6); o[:,0]+=x*(.5-.5*p); o[:,1]+=x*(.5+.5*p)
    return o/np.abs(o).max()
def cartfx(d,v=1):   # телега: гул + деревянный стук
    x=bandn(d,40,200)*.55+bandn(d,300,1500)*.10; t=0
    while t<d-.1: k=drum(520+120*rg.random(),300,.09,50,.6)*(.25+.35*rg.random()); i=int(t*SR); n=min(len(k),len(x)-i); x[i:i+n]+=k[:n]; t+=(.07+.10*rg.random())/v
    return x.astype(np.float32)
def crunch(d=.30,lo=300,hi=4200): t=tt(d); g=(rg.random(len(t))>.985)*rg.normal(0,1,len(t)); g=np.convolve(g,np.exp(-np.arange(200)/40),'same'); return bandn(d,lo,hi)*(np.exp(-t*13)*np.minimum(1,t*140))[:,None]+st(g*np.exp(-t*10))*.22
def crumbs(d=1.0,n=26):
    x=np.zeros((int(d*SR),2),np.float32)
    for _ in range(n): k=bandn(.03,900,6000)*np.exp(-tt(.03)*150)[:,None]*rg.random(); i=int(rg.random()**1.5*(d-.05)*SR); x[i:i+len(k)]+=k*np.array([rg.random(),rg.random()])
    return x
def gulp(f=260): t=tt(.20); ph=2*np.pi*np.cumsum(f*(1.0-.55*np.sin(np.minimum(1,t/.12)*np.pi)))/SR; return st(np.sin(ph)*np.exp(-t*13)*np.minimum(1,t*120))+bandn(.20,200,900)*.25*np.exp(-t*20)[:,None]
def boing(f=330,d=.26): t=tt(d); return st(np.sin(2*np.pi*np.cumsum(f*(1+.7*np.sin(np.minimum(1,t/d)*np.pi)))/SR)*np.exp(-t*7)*np.minimum(1,t*200))
def pop(f=700): t=tt(.06); return st(np.sin(2*np.pi*np.cumsum(f*(1+2.2*t/.06))/SR)*np.exp(-t*60)*np.minimum(1,t*900))
def whisp(d,seed=2):   # шёпот: шум по слогам с формантами
    t=tt(d); r=np.random.default_rng(seed); e=np.zeros(len(t)); q=0
    while q<d-.08: L=.05+.10*r.random(); i,j=int(q*SR),int((q+L)*SR); j=min(j,len(e)); e[i:j]=np.sin(np.linspace(0,np.pi,j-i))*(.4+.6*r.random()); q+=L+.02+.05*r.random()
    return (bandn(d,1800,5200)+.5*bandn(d,700,1500))*e[:,None]
def grind(d): t=tt(d); a=1+.5*np.sin(2*np.pi*11*t)+.3*np.sin(2*np.pi*17.3*t+1); return np.tanh((bandn(d,45,260)*1.1+bandn(d,300,1600)*.22)*a[:,None]*1.3).astype(np.float32)
def bow(x,g,p,seed):   # выстрел арбалета + пролёт + удар
    t_=tt(.12); put(st(np.sin(2*np.pi*190*t_)*np.exp(-t_*45))+bandn(.12,800,5000)*np.exp(-t_*70)[:,None],x,g*.8,pan=p); put(whoosh(.24,900,7000,.45),x+.03,g*.85,pan=0); put(drum(300,150,.14,30,.9),x+.22,g*.55,pan=-p)
PEN=[110*2**(k/12) for k in(0,3,5,7,10,12,15,17,19,22,24)]
def qin(t0,notes,g=.2,dt=.3,bus=None):   # фраза гуциня: ступени пентатоники
    for i,n in enumerate(notes):
        if n is not None: put(pluck(PEN[n],1.8,.45),t0+i*dt,g*(1+.1*rg.normal()),pan=(-.2,.2)[i%2],bus=fx if bus is None else bus,fo=.3)

# ================= Стамбул: уд (хиджаз), дарбука, давул
def oud(f,d=1.3): x=pluck(f,d,.30); y=pluck(f*1.004,d,.30); return x*.6+y*.45
HJ=[146.83*2**(k/12) for k in(-12,-7,-5,0,1,4,5,7,8,10,12,13,16,17,19)]
def ud(t0,notes,g=.2,dt=.2,bus=None,trem=False):
    for i,n in enumerate(notes):
        if n is not None: put(oud(HJ[n]),t0+i*dt,g*(1+.12*rg.normal()),pan=(-.2,.2)[i%2],bus=fx if bus is None else bus,fo=.3)
DUM,TEK,KA=drum(190,92,.34,13,.18),drum(620,470,.10,48,1.2),drum(760,600,.07,70,.9)
def darb(t0,t1,bpm,g,pat='D.TKD.T.D.TKT.TK',ramp=0,bus=None):
    q=60/bpm/4; i=0; t=t0
    while t<t1-.02:
        c=pat[i%len(pat)]; k=g*(1-ramp+ramp*(t-t0)/(t1-t0))
        if c!='.': put(dict(D=DUM,T=TEK,K=KA)[c],t+rg.normal(0,.002),k*dict(D=1.0,T=.50,K=.32)[c]*(1+.12*rg.normal()),pan=dict(D=0,T=.22,K=-.22)[c],bus=fx if bus is None else bus)
        t+=q; i+=1
def zurna(d,f): t=tt(d); v=1+.012*np.sin(2*np.pi*6.2*t)*np.minimum(1,t*4); ph=2*np.pi*np.cumsum(f*v)/SR; x=sum(np.sin(ph*k)*w for k,w in((1,.5),(2,.8),(3,1),(4,.7),(5,.6),(6,.35),(7,.3))); return st(np.tanh(x*.6)*np.minimum(1,t*40)*np.minimum(1,(d-t)*20))
def shatter(d=.9):   # чашка о камень: звон черепков
    t=tt(d); x=bandn(d,2200,12000)*np.exp(-t*38)[:,None]*1.1; r=np.random.default_rng(7)
    for i in range(16): f=2200+5200*r.random(); a=.0 if i<6 else r.random()**1.6*.42; j=int(a*SR); m=np.arange(len(t)-j)/SR; x[j:]+=(np.sin(2*np.pi*f*m)*np.exp(-m*(26+30*r.random()))*(.42 if i<6 else .20*r.random()))[:,None]*np.array([r.random()*.6+.4,r.random()*.6+.4])
    return x.astype(np.float32)
def clink(f=2700,d=.5): t=tt(d); return st((np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t+1)+.4*np.sin(2*np.pi*f*2.37*t))*np.exp(-t*16)*np.minimum(1,t*2000)*.5)
def bubble(d=.9,seed=5):
    x=np.zeros((int(d*SR),2),np.float32); r=np.random.default_rng(seed)
    for i in range(int(d*26)): k=drip(380+520*r.random(),.12)*(.3+.7*r.random()); j=int(r.random()*(d-.13)*SR); x[j:j+len(k)]+=k
    return x
def tiles(d=.8,n=9,seed=3):   # черепица: глухой стук с призвоном
    x=np.zeros((int(d*SR),2),np.float32); r=np.random.default_rng(seed)
    x=np.zeros((int(max(d,.20)*SR),2),np.float32); d=max(d,.20)
    for i in range(n): f=420+520*r.random(); m=tt(.16); k=st((np.sin(2*np.pi*f*m)+.6*np.sin(2*np.pi*f*2.3*m))*np.exp(-m*34))*.6+bandn(.16,700,5000)*np.exp(-m*50)[:,None]*.6; j=int((r.random()**1.3)*(d-.17)*SR); x[j:j+len(k)]+=k*(.4+.6*r.random())*np.array([r.random()*.6+.4,r.random()*.6+.4])
    return x
def woodknock(g=1,f=170): t=tt(.30); return (st(np.sin(2*np.pi*f*(1+.35*np.exp(-t*60))*t)*np.exp(-t*20)+.45*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*34)+.25*np.sin(2*np.pi*f*4.4*t)*np.exp(-t*60))+bandn(.30,500,3600)*.55*np.exp(-t*80)[:,None])*g
def scratch(d,seed=1): t=tt(d); r=np.random.default_rng(seed); e=.55+.45*np.abs(np.sin(2*np.pi*(4.2+r.random())*t+r.random()*6)); return bandn(d,1500,6500)*e[:,None]*(np.minimum(1,t*30)*np.minimum(1,(d-t)*20))[:,None]
def gull(d=.55,f=1500): t=tt(d); u=t/d; g=f*(1+.45*np.sin(np.minimum(1,u*1.15)*np.pi)); ph=2*np.pi*np.cumsum(g)/SR; return st((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(u*np.pi)**.6*.5)+bandn(d,2000,5000)*.10*np.sin(u*np.pi)[:,None]
def crowd(d,seed=4): return sum(whisp(d,seed+i)*(.6+.1*i) for i in range(4))/2.4
def splat(): return bandn(.35,250,2200)*np.exp(-tt(.35)*18)[:,None]
CR=lambda d=.8: bandn(d,900,5200)*np.sin(np.linspace(0,np.pi,int(d*SR)))[:,None]
KN=[33.60,33.86,34.12]; KF=[74.62,74.96,75.30]
# ================= фон
dr=s('my/drone'); L=len(dr); t=6.4
while t<END-1.0: put(dr,t,.18,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(st(np.sin(2*np.pi*41*tt(END))*(.6+.4*np.sin(2*np.pi*.11*tt(END)))),0,.05,fi=1,bus=bed)
def crick(d): t=tt(d); return st(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*((t*1.7)%1<.55)*.5+np.sin(2*np.pi*3650*t+1)*(np.sin(2*np.pi*24*t)>.2)*((t*1.25+.3)%1<.4)*.4)
for a,b,g in((23.6,25.7,.026),(30.44,31.7,.022),(49.18,52.2,.030),(58.3,63.5,.024),(66.7,71.6,.020)): put(crick(b-a),a,g,fi=.2,fo=.3,lp=6500,bus=bed)
for a,b,g in((9.2,12.2,.16),(23.6,25.8,.20),(49.18,57.2,.26),(57.18,63.5,.20),(66.68,68.5,.14)): put(s('rob/wind'),a,g,d=b-a,fi=.3,fo=.4,bus=bed)
for a,b,g in((31.7,33.0,.16),(37.9,42.7,.15),(42.74,49.18,.12),(71.6,82.5,.13),(6.6,9.2,.12)): put(s('st/fire'),a,g,d=min(b-a,3.9),fi=.2,fo=.4,lp=2600,bus=bed); b-a>3.9 and put(s('st/fire'),a+3.6,g,d=min(b-a-3.6,3.9),fi=.3,fo=.4,lp=2600,bus=bed)
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); darb(.0,3.42,118,.42,'D.TKD.T.D.TKTKTK',.5); beat(.0,3.42,118,.16,'L.......L...L...',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9); put(s('q/gong'),5.16,.45,d=2.0,fo=1.2); put(sub(.8),5.16,.7); put(DG,5.16,1.0); ud(5.62,[7,6,5,4,3],.26,.11); put(whoosh(.5,200,2000),6.38,.36)
# ================= завязка: глоток, булава, осколки
put(bubble(.6),6.66,.12); put(CR(.45),6.92,.16); put(gulp(250),7.22,.60); put(gulp(230),7.44,.45); put(breath(.4,300,1500),7.52,.16); ud(6.66,[3,None,4,5],.14,.16)
put(whoosh(.42,250,3000,.85),8.14,.50); put(s('ivan/impact'),8.56,.60,d=.8,fo=.5); put(sub(1.0,110,30),8.56,.9); put(DG,8.56,1.0); put(shatter(1.0),8.555,.85); put(s('m/cup'),8.54,.75,d=1.6,fo=.5) if HAVE('cup') else None; put(splat(),8.58,.30); put(clang(.7),8.56,.10)
# ================= Стамбул, пожар
W('stam',.34,d=.8,lo=120,hi=1400); put(s('rob/splash'),9.3,.10,d=1.4,rate=.55,fo=.6,lp=1300); [put(gull(.5,f),x,g,pan=p) for x,f,g,p in((9.32,1450,.13,-.5),(10.05,1650,.10,.5),(10.62,1500,.09,-.1),(11.62,1700,.08,.6))]; ud(9.30,[3,4,5,7,None,8,7,5,4,None,3],.20,.17); darb(9.30,12.1,92,.22,'D...T...D.D.T...'); put(s('m/gulls'),9.2,.32,d=2.9,fi=.2,fo=.6) if HAVE('gulls') else None
put(whoosh(.7,120,1800,.6),11.90,.40); put(s('st/fire'),12.16,.55,d=3.3,fi=.06,fo=.3); put(bandn(3.3,60,420),12.16,.30,fi=.1,fo=.3); H('burn',.6); [put(crunch(.22,150,1800),x,.30,pan=p) for x,p in((12.5,-.5),(12.95,.4),(13.35,-.2),(14.1,.5),(14.7,-.4))]; put(crowd(3.0),12.2,.22,fi=.1,fo=.4); put(s('my/fall'),13.10,.30,d=.6,fo=.3)
W('city',.36); put(DG,13.70,.7); [put(tick(1700+25*i,.03),13.68+i*.050,.055,pan=(-.4,.4)[i%2]) for i in range(20)]; put(DG,14.68,.8); put(s('q/gong'),14.68,.16,d=.9,fo=.6,lp=1800)
# ================= султан, погром
H('sultan',.7); put(DG,15.44,.9); put(sting(1.7,(73.4,77.8,110,155.6)),15.5,.13,fi=.2); ud(15.6,[0,None,1,None,0],.20,.16); put(whoosh(.26,500,3500,.7),15.76,.30); put(drum(300,150,.2,22,.9),16.0,.55); put(clang(.6),16.02,.05); put(riser(.7),16.62,.24)
put(whoosh(.34,250,3000,.9),17.16,.46); put(s('ivan/impact'),17.50,.70,d=.7,fo=.4); put(sub(.9),17.50,.8); put(DG,17.50,1.0); put(shatter(.7),17.50,.60); put(crunch(.30,150,2400),17.50,.55); [put(clink(2300+400*i,.25),17.58+.09*i,.12,pan=(-.5,.5)[i%2]) for i in range(5)]; put(s('m/cup'),17.5,.45,d=.6,fo=.3) if HAVE('cup') else None
# рисунок: курильщики
put(s('my/paper'),18.10,.30,a=1.5,d=.4,fo=.2); [put(pop(420+60*i),18.16+.05*i,.20,pan=(-.4,.4)[i%2]) for i in range(2)]; [put(breath(.16,400,1800),18.24+.17*i,.22,pan=(-.4,.4)[i%2]) for i in range(4)]; put(bubble(.7,8),18.24,.10); put(s('my/marker'),18.2,.20,d=.6,fo=.2)
put(boing(300,.26),18.98,.22); put(pop(520),19.02,.24)
def blab(t0,d,f,g,pan):   # «бла-бла» мультяшным голосом
    t=t0; r=np.random.default_rng(int(f))
    while t<t0+d: m=tt(.075); q=f*(1+.35*(r.random()-.4)); ph=2*np.pi*q*m; put(st(np.tanh(2*np.sin(ph))*np.sin(m/.075*np.pi)+.5*np.sin(ph*3.2)*np.sin(m/.075*np.pi)),t,g,pan=pan,lp=2600); t+=.085+.05*r.random()
blab(19.1,.8,210,.055,-.5); blab(19.18,.8,150,.060,.5); [put(boing(240+90*(i%2),.18),19.86+.10*i,.08) for i in range(2)]
# давул
for x in(20.12+.02,20.52,20.94,21.36): put(DG,x,.95); put(drum(110,52,.8,5,.4),x,.6)
[put(TEK,20.12+.42*i+j,.30) for i in range(4) for j in(.21,.315)]; [put(zurna(d,f),x,.060,lp=5200) for x,d,f in((20.12,.36,587),(20.50,.18,622),(20.68,.20,740),(20.90,.36,622),(21.28,.34,587))]; put(crowd(1.5,9),20.15,.12,fi=.1,fo=.3)
# ================= правило
put(s('pet/heart'),21.74,.42,d=.95,fo=.2); put(DG,21.94,.8); put(sub(.7),21.94,.5); put(CR(.3),22.16,.12); put(whoosh(.30,250,2600,.9),22.52,.44); put(s('ivan/impact'),22.80,.75,d=.9,fo=.6); put(DG,22.80,1.0); put(sub(1.2,110,30),22.80,.95); put(woodknock(1,120),22.80,.8); put(clink(2100,.4),22.82,.22); put(s('q/gong'),22.80,.30,d=1.4,fo=1.0,rate=.8,lp=1800)
# ================= ночной обход
[put(step(700,.16),x,.44,pan=p) for x,p in zip(np.arange(23.72,25.7,.40),(-.12,.12)*4)]; [put(step(900,.12),x,.20,pan=.4) for x in np.arange(23.86,25.7,.37)]; put(sting(1.6,(82,87,123,174)),23.66,.12,fi=.1); ud(23.8,[3,None,4,None,3,None,1],.15,.24); put(s('my/creak'),24.6,.08,d=.8,rate=.8,fo=.3)
put(CR(.55),25.80,.34); put(whoosh(.5,250,1800,.6),25.86,.26); put(bell(1174,.8,8),26.34,.10)
# рисунок: булава 60 кило
put(s('my/paper'),26.66,.30,a=1.5,d=.4,fo=.2); put(s('my/marker'),26.76,.22,d=.7,fo=.2); [put(s('my/creak'),x,.16,d=.4,rate=1.9,fo=.1) for x in(26.95,27.40,27.85)]; [put(breath(.22,250,1000),x,.24,pan=p) for x,p in((27.05,-.5),(27.30,.5),(27.6,-.5),(27.86,.5))]; [put(drip(1400,.14),x,.08) for x in(27.2,27.6,28.1)]
put(DG,27.98,.9); put(pop(300),27.98,.30); put(clang(.5),27.98,.12); put(s('ivan/impact'),27.98,.28,d=.4,fo=.3); put(whoosh(.35,200,1600,.7),28.66,.34); put(boing(200,.3),28.72,.18)
t=29.0; q=.30
while t<30.40: put(whoosh(.16,300,2600,.5),t-.06,.32,pan=.6*math.sin(t*9)); t+=q; q=max(.055,q*.80)
[put(boing(420-60*i,.22),29.44+.12*i,.12,pan=(-.6,.6)[i]) for i in(0,1)]; put(riser(.8),29.66,.20); put(pop(640),29.42,.24)
# ================= подвал
[put(s('my/creak'),x,.22,d=.22,rate=1.5,fo=.06) for x in(30.50,30.70,30.88)]; [put(breath(.16,250,1100),x,.26,pan=-.3) for x in(30.56,30.80)]; put(s('my/creak'),30.98,.09,d=.45,rate=.95,fo=.2); put(whoosh(.40,150,900,.5),30.86,.07); put(woodknock(1,95),31.40,.60); put(DG,31.40,.35); put(bell(784,1.2,4),31.44,.08); put(boing(300,.24),31.27,.05)
W('cellar',.24); ud(31.74,[3,4,5,7,8,7,5,7],.15,.15); darb(31.74,32.92,104,.34); put(bubble(1.1,3),31.8,.08); [put(clink(f,.3),x,.05,pan=p) for x,f,p in((32.05,2900,-.4),(32.42,2500,.4),(32.75,3100,.1))]; put(crowd(1.1,14),31.8,.14,fi=.1,fo=.2); [put(gulp(240),x,.14) for x in(32.3,32.6)]
for i,x in enumerate(KN): put(woodknock(1,150),x,1.0); put(sub(.35,90,45),x,.45); put(crumbs(.35,8),x+.02,.16)
put(whoosh(.3,300,2600,.7),34.42,.24); put(clink(2650,.7),34.68,.40); [put(clink(2400+260*i,.5),34.685+.012*i,.22,pan=(-.4,.4)[i%2]) for i in range(4)]; put(splat(),34.72,.14); ud(34.72,[8,7],.22,.14); put(DUM,34.68,.6)
[put(clink(2100+230*i,.4),35.20+.13*i,.16,pan=-.6+.3*i) for i in range(5)]; put(s('my/creak'),35.5,.05,d=.5,rate=1.6,fo=.2); ud(35.2,[3,5,7],.14,.2)
# ================= шестой
for i,x in enumerate((36.28,36.70,37.12,37.54)): put(DG,x,.85+.08*i); put(woodknock(1,80),x,.42); put(step(420,.24),x,.75); put(crumbs(.4,12),x+.03,.22)
put(sting(1.7,(65.4,69.3,98,138.6)),36.2,.17,fi=.2); put(s('pet/heart'),36.2,.30,d=1.7,fo=.2)
H('giant',.55); put(s('my/creak'),37.95,.28,d=.8,rate=.7,fo=.3); [put(clink(2500,.2),x,.05) for x in(38.1,38.3,38.5)]; put(breath(.9,150,700),37.95,.26); H('mumface',.35); put(breath(.6,150,800),38.95,.30); put(bandn(.10,500,3000)*np.exp(-tt(.10)*40)[:,None],39.10,.16); put(whoosh(.2,200,900),39.62-.1,.10)
put(step(500,.12),39.72,.26); put(CR(.50)*.8,40.10,.30); put(clink(1900,.3),40.12,.16); put(clink(2300,.35),40.66,.14); put(sting(1.0),40.12,.10)
# ================= чашки исчезают
put(whoosh(.35,120,900,.7),40.94,.40); put(sub(.8,70,30),41.10,.6); put(s('mao/chirp'),41.55,.16,d=1.0,fo=.4,lp=6500); put(bell(1568,1.2,5),41.60,.10); put(clink(2500,.6),41.56,.20); put(DG,41.97,.7); ud(41.9,[1,0],.18,.2)
for n,x in (('three',42.92),('two_',43.84)): put(whoosh(.24,400,5000,.9),x-.20,.40); put(s('ivan/impact'),x,.42,d=.5,fo=.4); put(sub(.7),x,.7); put(DG,x,.8); put(sting(.7,(92,98,138,196)),x,.18)
put(step(400,.18),43.30,.40); put(clink(1700,.4),44.22,.28); put(tick(1300,.06),44.22,.3); put(tick(1250,.05),44.31,.16)
W('pair',.16); put(s('my/creak'),44.8,.10,d=1.2,rate=.7,fo=.4); put(s('pet/heart'),44.8,.24,d=1.8,fo=.3); ud(44.9,[3,None,1,None,0],.14,.34); put(step(500,.10),45.75,.24); put(bandn(.3,600,3000)*np.sin(np.linspace(0,np.pi,int(.3*SR)))[:,None],45.5,.16)
put(CR(.35),47.04,.18); put(whoosh(.25,300,2000),47.08,.18); [put(step(500,.08),x,.12) for x in(47.32,47.6)]; put(sting(1.0,(82,87,123,174)),47.4,.14); put(riser(.7),47.44,.26)
put(whoosh(.5,120,1800,.8),48.02,.42); put(s('ivan/impact'),48.54,.55,d=.6,fo=.4); put(sub(1.0),48.54,.85); put(DG,48.54,1.0); put(sting(.9,(92,98,138,196)),48.54,.26)
# ================= ночь, погоня
put(s('q/gong'),49.20,.28,d=1.8,fo=1.2,rate=.8,lp=1800); [put(step(1000,.10),x,.24,pan=(-.1,.1)[i%2]) for i,x in enumerate(np.arange(49.26,50.9,.345))]; put(s('my/creak'),49.5,.05,d=1.0,rate=2.1,fo=.3)
for i,x in enumerate((50.03,50.48,50.92)): put(DG,x,.50+.12*i,lp=700); put(step(380,.22),x,.42+.10*i,pan=.3)
put(sting(1.0,(92,98,138,196)),50.12,.18); put(breath(.35),50.62,.22)
for i,x in enumerate((51.12,51.505,51.89,52.27)): put(DG,x,.95); put(step(420,.24),x,.70); put(woodknock(1,75),x,.22)
put(s('pet/heart'),51.05,.50,d=1.25,rate=1.15,fo=.1); put(riser(1.1),51.18,.36); [put(buzz(.05),x,.07,fo=.02) for x in(51.08,51.20,51.44)]
darb(52.26,56.34,150,.62,'D.TKD.TKDKTKD.TK',.35); beat(52.26,56.34,150,.42,'L...L..LL...L.H.',.0); [put(zurna(.18,f),x,.050,lp=5200) for x,f in((52.98,587),(53.18,622),(53.38,740),(53.86,784),(54.06,740),(54.6,880),(55.54,740),(55.74,622),(55.94,587))]
runsteps(52.28,52.96,5.0,.42,lp=1300); put(pant(4.0,5.2),52.3,.20,fi=.05,fo=.2)
for a,b in((52.98,54.58),(55.54,56.40)): runsteps(a,b,4.9,.30,lp=1600); [put(tiles(.18,2,int(x*100)),x,.24,pan=(-.3,.3)[i%2]) for i,x in enumerate(np.arange(a+.02,b,.204))]
[(put(DG,x,.45),put(step(380,.2),x,.35)) for x in np.arange(53.05,54.5,.263)]
[W(n,.42) for n in('roofs','run2','jump','run3')]; put(whoosh(.85,200,2600,.45),54.62,.46); put(tiles(.9,9),54.64,.42); put(CR(.5),54.7,.16); put(breath(.4,600,3000),54.62,.24); put(s('mao/flock'),53.9,.14,d=1.2,fo=.4)
put(s('ivan/impact'),55.78,.60,d=.7,fo=.4); put(sub(.9),55.78,.85); put(DG,55.78,1.0); put(tiles(.9,16,6),55.79,.62); put(s('m/tiles'),55.76,.55,d=1.6,fo=.4) if HAVE('tiles') else None
put(bandn(.30,500,4000)*np.exp(-tt(.30)*9)[:,None],56.40,.40); put(sting(.9,(92,98,138,196)),56.44,.24); [put(tiles(.2,1,40+i),56.60+.09*i,.30) for i in range(4)]; [put(tiles(.16,1,50+i),57.02+.06*i,.10,lp=1500) for i in range(3)]; put(whoosh(.6,80,600,.4),56.5,.34); put(gulp(300),56.98,.18)
put(riser(.5),57.20,.34); put(whoosh(.26,150,2000,.85),57.48,.46); put(s('ivan/impact'),57.73,.70,d=.7,fo=.4); put(sub(1.1,110,28),57.73,1.0); put(DG,57.73,1.0); put(CR(.25),57.74,.30); put(sting(.8,(92,98,138,196)),57.73,.28)
put(splat(),58.42,.50); put(step(500,.15),58.42,.50); put(sub(.5),58.42,.4); put(breath(.5,900,3600),58.55,.20); put(s('pet/heart'),58.45,.55,d=1.4,rate=1.2,fo=.2); put(breath(.40,2600,7000),59.12,.12)
# стража внизу
for i,x in enumerate(np.arange(59.62,61.4,.30)): put(s('pet/boots'),x,.0) if 0 else None; put(step(800,.12),x,.34,pan=-.3); put(step(700,.12),x+.05,.28,pan=.3); put(step(900,.10),x+.11,.20)
put(s('st/fire'),59.58,.30,d=1.9,fi=.05,fo=.3); [put(clang(.25),x,.035,pan=p) for x,p in((59.8,-.4),(60.35,.4),(60.95,-.2))]; put(crowd(1.6,21),59.7,.12,fi=.1,fo=.3,lp=1500); put(s('pet/heart'),59.6,.30,d=1.7,rate=1.1,fo=.3)
# ================= немой
put(sub(.8,60,30),61.44,.40); put(CR(.3),61.6,.12); ud(61.5,[3,None,None,5,None,4,None,3,None,None,1],.17,.18); [put(whoosh(.2,150,800),61.84+.24*i,.08) for i in range(3)]; put(breath(.45,350,1400),62.50,.22); put(bandn(.22,300,900)*np.exp(-tt(.22)*12)[:,None],62.58,.16)
put(whoosh(.8,300,4000,.55),63.30,.30); put(bell(587,1.8,2.5),63.56,.12); put(bell(880,1.6,2.8),63.60,.07); [put(step(1400,.10),x,.20) for x in(63.75,64.13,64.51)]; ud(63.7,[7,8,10,8,7,5],.13,.2); put(clink(2300,.3),64.05,.05); put(clink(2500,.3),64.42,.04)
put(sting(1.6,(73.4,77.8,110,155.6)),65.0,.16,fi=.3); put(DG,65.46,.5); put(sub(.9,64,28),65.98,.6); put(DG,65.98,.8); put(breath(.3,500,2600),66.06,.20); put(riser(.5),66.16,.14)
# ================= уголь
put(tick(800,.06),66.98,.26); put(crunch(.14,800,5000),67.0,.18); put(CR(.3),66.8,.12); put(scratch(.80,2),67.72,.40); put(crumbs(.5,14),68.0,.12)
for a,d,i in((68.62,.30,3),(68.78,.24,4),(68.96,.16,5),(69.06,.26,6),(69.32,.20,7),(69.46,.20,8),(69.62,.18,9),(69.80,.14,10),(69.92,.10,11)): put(scratch(d,i),a,.46,pan=(-.25,.25)[i%2])
[put(DG,x,g) for x,g in((68.64,.55),(69.34,.70),(70.02,.95))]; put(sub(.6),70.02,.6); put(scratch(.20,12),70.0,.80); [put(scratch(.07,20+i),70.19+.05*i,.55) for i in range(5)]; ud(68.6,[3],.18); ud(69.3,[4],.20); ud(70.0,[5],.24); put(s('pet/heart'),69.6,.40,d=1.2,rate=1.1,fo=.1); put(riser(.75),70.10,.36)
put(sub(.9,70,28),70.86,.75); put(breath(.4,700,3600),70.90,.26); put(tone(.7,2700),70.92,.014,fo=.3); put(s('pet/heart'),70.95,.55,d=.75,rate=1.3,fo=.05); put(whoosh(.6,150,2600,.9),71.08,.34)
put(s('ivan/impact'),71.66,.75,d=.9,fo=.6); put(sub(1.15,110,26),71.66,1.0); put(DG,71.66,1.0); put(s('q/gong'),71.66,.36,d=1.35,fo=.9,rate=.65,lp=1500); put(sting(1.5,(92,98,138,196)),71.66,.28); put(bandn(.35,1800,5200)*np.sin(np.linspace(0,np.pi,int(.35*SR)))[:,None],72.0,.06)
# ================= запер
put(whoosh(.30,150,1000,.9),72.96,.04); put(woodknock(1,85),73.26,1.0); put(DG,73.26,.8); put(crumbs(.6,20),73.28,.30); put(s('my/creak'),72.80,.07,d=.30,rate=1.2,fo=.08)
put(scratch(.22,31)*.6+grind(.22),73.66,.34); put(clang(.7),73.88,.34,lp=3800); put(woodknock(1,130),73.88,.60); put(breath(.4,500,2600),74.02,.26)
put(tone(.45,2600)*np.linspace(.2,1,int(.45*SR))[:,None],74.20,.010,fo=.05)
for x in KF: put(woodknock(1,150),x,1.15); put(sub(.5,90,38),x,.70); put(crumbs(.5,16),x+.02,.26); [put(clink(2400,.15),x+.03+.05*i,.05) for i in range(3)]
put(s('pet/heart'),75.45,.60,d=.95,rate=1.0,fo=.05); put(breath(.4,500,2600),75.95,.24); put(riser(.42),76.14,.22)
put(s('ivan/impact'),76.57,.80,d=.9,fo=.5); put(sub(1.2,110,28),76.57,1.0); put(DG,76.57,1.0); put(crunch(.35,150,2600),76.57,.70); put(whoosh(.4,200,2000,.3),76.57,.42); put(clang(.5),76.92,.16,pan=.5); put(clang(.3),77.12,.08,pan=.6); put(s('rob/wind'),76.6,.26,d=1.3,fi=.05,fo=.5); put(sting(1.4,(82,87,123,174)),77.1,.12)
# ================= кофе
ud(77.86,[7,None,5,None,4,None,3,None,None,1],.11,.21); put(CR(.6),77.95,.18); put(bubble(1.0,17),78.3,.05); put(s('pet/heart'),77.9,.34,d=2.0,fo=.3); put(clink(2350,.8),79.62,.26); put(DUM,79.60,.5)
# тень
put(sting(2.6,(65.4,69.3,98,138.6)),79.95,.24,fi=.7,fo=.3); put(s('q/gong'),80.0,.16,rate=.55,d=2.3,fo=1.2,lp=900); [put(DG,x,.35+.12*i,lp=900) for i,x in enumerate((80.2,80.8,81.4,81.9))]; put(CR(1.0),80.86,.22); put(whoosh(1.1,80,900,.7),80.80,.36); put(s('my/creak'),81.2,.14,d=1.0,rate=.65,fo=.3); put(s('pet/heart'),80.2,.40,d=2.2,rate=1.1,fo=.05); put(riser(1.6),80.98,.42,fo=.01); [put(bandn(.09,1500,5200)*np.sin(np.linspace(0,np.pi,int(.09*SR)))[:,None],80.1+.16*i,.07) for i in range(5)]
put(whoosh(.24,250,4500,.95),82.34,.70); put(s('ivan/impact'),82.575,.85,d=.32,fo=.12); put(sub(.32,120,40),82.575,1.0); put(DG,82.575,1.0,d=.32,fo=.1); put(shatter(.32),82.58,.85,fo=.1)
v=load(D+'/voice_fast.mp3'); V=np.zeros((N,2),np.float32); V[:min(N,len(v))]=v[:N]
env=np.abs(V).max(1); k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same'); q=np.minimum(1,env/.045); al=math.exp(-1/(.16*SR)); 
b=np.maximum.reduceat(q,np.arange(0,N,441)); e=np.zeros(len(b)); c=0
for i,x in enumerate(b): c=max(x,c*math.exp(-441/SR/.32)); e[i]=c
duck=np.interp(np.arange(N),np.arange(len(b))*441,e)[:,None]
def sband(x):   # речевая полоса 300–4000 Гц (под голосом глушится сильнее остального)
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR); g=1/(1+(300/np.maximum(f,1))**6)/(1+(f/4000)**6); return np.fft.irfft(X*g[:,None],len(x),axis=0).astype(np.float32)
fs=sband(fx); FX=((fx-fs)*(1-.60*duck)+fs*(1-.82*duck))*.80
mix=V*1.0+FX+bed*(1-.30*duck)
e_=int(END*SR); mix[e_-int(.02*SR):]*=0
import wave
x=np.tanh(mix*1.05)*.93; w=wave.open(D+'/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('mix.wav',len(x)/SR,'пик',np.abs(x).max())
import sys
if 'check' in sys.argv:   # запас голоса над эффектами в речевой полосе по словам, дБ
    import json
    def band(x): X=np.fft.rfft(x.mean(1)); f=np.fft.rfftfreq(len(x),1/SR); X[(f<300)|(f>4000)]=0; return np.fft.irfft(X,len(x))
    vb=band(V); nb=band(FX+bed*(1-.30*duck)); L=[]
    for w,a,b in json.load(open(D+'/words.json')): i,j=int(a*SR),int(b*SR); r=lambda z: np.sqrt((z[i:j]**2).mean()+1e-12); j>i+400 and L.append((round(20*math.log10(r(vb)/r(nb)),1),w,round(a,2)))
    print('медиана',sorted(L)[len(L)//2][0]); print(sorted(L)[:22])
