# mix.py — сведение серии 20: голос + марш генерала (туба, медь, малый барабан), пиццикато, стадион, удары, свисток, перемотка -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',mu='../murad/sfx/',my='../ceau/sfx/',ner='../nero/sfx/',q='../qin/sfx/',m='sfx/')
OFF={'my/key':.05,'q/shovel':.24,'mu/cup':.15,'m/eleph':.14,'mu/tiles':.19}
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
# ================= Петербург 1740: клавесин, стеклянная шкатулка, лёд, барабан, слон
DM=[146.83*2**(k/12) for k in(-12,-7,-5,-2,0,2,3,5,7,8,11,12,14,15,17,19,20,23,24)]   # ре минор: 0=ре низ,4=ре,6=фа,8=ля,10=до#,11=ре
def drag(d=.55,lp=1700): t=tt(d); u=t/d; e=np.sin(np.minimum(1,u*1.02)*np.pi)**.8*(.62+.38*np.abs(np.sin(2*np.pi*15*t+3*u))); return (bandn(d,180,lp)*.8+bandn(d,1500,5200)*.22)*e[:,None]
def harps(f,d=.9): return pluck(f,d,.02)*.62+pluck(f*2.003,d,.02)*np.exp(-2*tt(d))[:,None]*.34+bandn(d,2500,7000)*np.exp(-tt(d)*160)[:,None]*.25
def hc(t0,notes,g=.2,dt=.16,bus=None):
    for i,n in enumerate(notes):
        if n is not None: put(harps(DM[n]),t0+i*dt,g*(1+.08*rg.normal()),pan=(-.18,.18)[i%2],bus=fx if bus is None else bus,fo=.25)
def glass(f,d=1.8): t=tt(d); return st((np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*14))*np.exp(-t*3.0)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*7)+.18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*15))*np.minimum(1,t*500)*.6)
def box(t0,notes,g=.12,dt=.22,oct=2,bus=None,rate=1):
    for i,n in enumerate(notes):
        if n is not None: put(glass(DM[n]*oct*rate),t0+i*dt,g*(1+.10*rg.normal()),pan=(-.3,.3)[i%2],bus=fx if bus is None else bus,fo=.4); put(glass(DM[n]*oct*rate),t0+i*dt+.21,g*.28,pan=(.4,-.4)[i%2],lp=3000,bus=fx if bus is None else bus)
def icecrack(d=.9,f=5200):   # лёд лопнул: щелчок и «пиу» вниз
    t=tt(d); q=260+f*np.exp(-t*34); return st(np.sin(2*np.pi*np.cumsum(q)/SR)*np.exp(-t*13)*.8)+bandn(d,1500,9000)*(np.exp(-t*110)+.10*np.exp(-t*12))[:,None]+st(np.sin(2*np.pi*np.cumsum(80+q*.12)/SR)*np.exp(-t*9)*.35)
def icecreak(d=1.1,seed=1):   # протяжный стон льда
    t=tt(d); r=np.random.default_rng(seed); f=(240+160*r.random())*(1+.35*np.sin(2*np.pi*(.7+.6*r.random())*t+r.random()*6)+.10*np.sin(2*np.pi*7*t)); ph=2*np.pi*np.cumsum(f)/SR; a=(.35+.65*np.abs(np.sin(2*np.pi*(17+9*np.sin(2*np.pi*.8*t))*t)))*np.sin(np.minimum(1,t/d)*np.pi)**.8
    return st((np.sin(ph)+.6*np.sin(2.76*ph)+.4*np.sin(5.4*ph))*a*.45)+bandn(d,900,4200)*(a*.25)[:,None]
def snare(d=.16): t=tt(d); return bandn(d,1200,9000)*np.exp(-t*30)[:,None]*.9+st(np.sin(2*np.pi*205*t)*np.exp(-t*34))*.6
SN=snare()
def roll(t0,t1,g,r=22,ramp=.8):   # дробь
    t=t0
    while t<t1: put(SN,t,g*(1-ramp+ramp*(t-t0)/(t1-t0))*(.8+.4*rg.random()),pan=rg.uniform(-.15,.15)); t+=1/r*(1+.06*rg.normal())
def march(t0,t1,bpm,g,pat='X.xxX.x.X.xxXxxx',bus=None):
    q=60/bpm/4; i=0; t=t0
    while t<t1-.02: c=pat[i%len(pat)]; c!='.' and put(SN,t+rg.normal(0,.002),g*dict(X=1.0,x=.42)[c],pan=.1,bus=fx if bus is None else bus); t+=q; i+=1
def shot(g,t0,pan=0): put(bandn(.9,120,7000)*(np.exp(-tt(.9)*26)+.12*np.exp(-tt(.9)*5))[:,None]*1.2,t0,g,pan=pan); put(sub(.8,150,40),t0,g*.8); [put(bandn(.5,150,1800)*np.exp(-tt(.5)*9)[:,None],t0+.16*k,g*.30*.6**k,pan=(-.5,.5)[k%2]) for k in(1,2,3)]
def trumpet(d=1.1,f=430):   # слон
    if HAVE('eleph'): x=s('m/eleph'); return x[:int(d*1.25*SR)]
    t=tt(d); u=t/d; f_=f*(1+.75*np.sin(np.minimum(1,u*1.1)*np.pi)**.7)*(1+.03*np.sin(2*np.pi*31*t)); ph=2*np.pi*np.cumsum(f_)/SR; x=sum(np.sin(ph*k+k)*w for k,w in((1,1),(2,.9),(3,.7),(4,.6),(5,.45),(6,.3),(7,.22)))+.5*rg.normal(0,1,len(t)); return st(np.tanh(x*.9)*(.75+.25*np.sin(2*np.pi*47*t))*np.minimum(1,t*18)*np.minimum(1,(d-t)*9)*.6)
def sstep(g,t0,pan=0): put(crunch(.17,500,5200),t0,g,pan=pan); put(step(420,.10),t0,g*.7,pan=pan)
def snowsteps(t0,t1,r,g,pan=0):
    t=t0; i=0
    while t<t1: sstep(g*(1+.15*rg.normal()),t,pan+(-.12,.12)[i%2]); t+=1/r; i+=1
def teeth(t0,d,g=.12,r=19): [put(tick(2100+500*rg.random(),.02),t0+i/r,g*(.7+.5*rg.random())*(.5+.5*math.sin(i*.9)**2),pan=rg.uniform(-.1,.1)) for i in range(int(d*r))]
def shiv(d): t=tt(d); return bandn(d,600,2600)*((.5+.5*np.sin(2*np.pi*11*t))*np.sin(t/d*np.pi))[:,None]
def flame(d): t=tt(d); return (bandn(d,60,420)*1.1+bandn(d,500,3000)*.45)*(np.minimum(1,t*9)*np.minimum(1,(d-t)*5)*(.7+.3*np.sin(2*np.pi*13*t)*np.sin(2*np.pi*3.3*t)))[:,None]
def laugh(t0,n,f,g,pan=0):
    for i in range(n): m=tt(.10); q=f*(1.1-.04*i)*(1+.25*np.sin(m/.10*np.pi)); ph=2*np.pi*np.cumsum(q)/SR; put(st(np.tanh(2.2*np.sin(ph)+.8*np.sin(2*ph))*np.sin(m/.10*np.pi)),t0+.14*i,g*(1-.05*i),lp=2600,pan=pan)
def cluck(t0,g,f=620,long=False):   # «ко!» / «ку-дах!»
    for a,d,q in(((0,.10,1),) if not long else ((0,.09,.95),(.13,.09,1.0),(.27,.30,1.55))): m=tt(d); u=m/d; ph=2*np.pi*np.cumsum(f*q*(1+.35*np.sin(np.minimum(1,u)*np.pi)))/SR; put(st(np.tanh(1.8*np.sin(ph)+1.2*np.sin(2*ph)+.7*np.sin(3*ph))*np.sin(np.minimum(1,u)*np.pi)**.6)*.7+bandn(d,1200,4200)*.2*np.sin(u*np.pi)[:,None],t0+a,g)
def crow(d=.32,f=520): t=tt(d); ph=2*np.pi*np.cumsum(f*(1-.2*t/d))/SR; x=sum(np.sin(ph*k+k*k) for k in range(1,10))/5; return st(np.tanh(x*1.6)*(.6+.4*np.sin(2*np.pi*62*t))*np.sin(np.minimum(1,t/d)*np.pi)**.5*.6)+bandn(d,1200,3800)*.25*np.sin(t/d*np.pi)[:,None]
def ding(t0,g=.2,f=2349): put(glass(f,1.4),t0,g); put(glass(f*1.5,1.0),t0+.03,g*.5)
def lockclick(t0,g): put(clang(.35),t0,g*.5,lp=5200); put(woodknock(1,420),t0,g*.6); put(tick(1700,.05),t0+.02,g)
def chainfx(t0,d,g): [put(clang(.22),t0+d*rg.random(),g*(.5+.5*rg.random()),pan=rg.uniform(-.3,.3),hp=900) for _ in range(int(d*22))]
def timp(t0,g,f=73.4): t=tt(1.2); put(st(np.sin(2*np.pi*f*t*(1+.02*np.exp(-t*20)))*np.exp(-t*3.4)+.5*np.sin(2*np.pi*f*1.5*t)*np.exp(-t*5))+bandn(1.2,200,1500)*.25*np.exp(-t*50)[:,None],t0,g)
def choir(d,fs=(146.8,174.6,220)): t=tt(d); x=sum(np.sin(2*np.pi*f*t+2.4*np.sin(2*np.pi*4.6*t+i)*.10+i)+.4*np.sin(4*np.pi*f*t+i)+.18*np.sin(6*np.pi*f*t) for i,f in enumerate(fs)); return st(x*.28*np.minimum(1,t*1.4)*np.minimum(1,(d-t)*1.8))+bandn(d,700,2600)*.10*(np.minimum(1,t*1.4)*np.minimum(1,(d-t)*1.8))[:,None]

# ================= футбол: туба, медь, пиццикато, свисток, мяч, сетка, перемотка
CM=[65.41*2**(k/12) for k in(0,2,3,5,7,8,10,11,12,14,15,17,19,20,22,23,24,26,27,29,31,32,34,35,36)]   # до минор: 0=до,4=соль,8=до,12=соль,16=до
def tuba(f,d=.24): t=tt(d); ph=2*np.pi*f*t; x=sum(np.sin(ph*k)*w for k,w in((1,1),(2,.8),(3,.55),(4,.3),(5,.18))); return st(np.tanh(x*.7)*np.minimum(1,t*70)*np.minimum(1,(d-t)*22))
def horn(fs,d=.5,br=1.0): 
    t=tt(d); o=0
    for f in fs: ph=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5.5*t)))/SR; o=o+sum(np.sin(ph*k+k*.3)*(1/k**.8)*np.exp(-k*(1.1-np.minimum(1,t*18)*.75)/br*.35) for k in range(1,10))
    return st(np.tanh(o/len(fs)*.8)*np.minimum(1,t*45)*np.minimum(1,(d-t)*14))
def tb(t0,notes,g=.2,dt=.24,d=.2): [put(tuba(CM[n],d),t0+i*dt,g) for i,n in enumerate(notes) if n is not None]
def hn(t0,ch,g=.15,d=.5,br=1): put(horn([CM[c] for c in ch],d,br),t0,g,fo=.05)
def pz(t0,notes,g=.16,dt=.16): [put(pluck(CM[n]*2,.42,.18),t0+i*dt,g*(1+.1*rg.normal()),pan=(-.2,.2)[i%2],fo=.15) for i,n in enumerate(notes) if n is not None]
def slide(f0,f1,d=.5): t=tt(d); u=t/d; f=f0*(f1/f0)**(u**.9); return st(np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*7*t)))/SR)*np.minimum(1,t*40)*np.minimum(1,(d-t)*18)*.7)+bandn(d,1500,5000)*.05
def wah(t0,g=.16,f=233): [put(horn([f*2**(-k/12)*(1 if k<3 else 1)],d,.8),t0+a,g,fo=.08) for k,a,d in((0,0,.26),(1,.28,.26),(2,.56,.26),(3,.84,.75))]
def ref(d=.5,g=.3,t0=0): put(whistle(d),t0,g); put(whistle(d),t0+.09,g*.22,pan=.5,lp=3500); put(whistle(d),t0+.19,g*.12,pan=-.5,lp=2600)
def kickb(t0,g=1): put(drum(210,70,.22,22,1.1),t0,g); put(bandn(.07,700,6000)*np.exp(-tt(.07)*70)[:,None],t0,g*.8); put(sub(.35,120,45),t0,g*.7)
def net(t0,g=.5): put(bandn(.55,1800,9000)*(np.exp(-tt(.55)*9)*np.minimum(1,tt(.55)*60))[:,None],t0,g); put(bandn(.3,200,900)*np.exp(-tt(.3)*16)[:,None],t0,g*.9)
def roar(t0,d,g,lp=None): x=t0; [put(s('ky/crowd'),t0+o,g*k,a=a,d=min(4-a,d),fi=.12,fo=min(1.0,d*.5),rate=r,pan=p,lp=lp) for o,a,r,k,p in((0,0,1,.8,-.3),(.03,.35,.87,.7,.3),(.06,.2,1.12,.5,0))]; put(bandn(d,250,1900)*np.minimum(1,tt(d)*8)[:,None]*np.minimum(1,(d-tt(d))*2.2)[:,None]*(.8+.2*np.sin(2*np.pi*3.1*tt(d)))[:,None],t0,g*.8,lp=lp)
def rewind(d): t=tt(d); f=900+1500*np.abs(np.sin(2*np.pi*(5.3+2*np.sin(t*3))*t))+500*np.sin(2*np.pi*23*t); x=np.sin(2*np.pi*np.cumsum(f)/SR)*(.4+.6*(np.sin(2*np.pi*13*t)>-.3)); return st(x*.35)+bandn(d,1500,8000)*(.35+.25*np.sin(2*np.pi*17*t))[:,None]
def steam(d): t=tt(d); return bandn(d,2500,12000)*(np.minimum(1,t*30)*np.minimum(1,(d-t)*5))[:,None]+st((np.sin(2*np.pi*1180*t)+.7*np.sin(2*np.pi*1420*t)+.5*np.sin(2*np.pi*1790*t))*.22*np.minimum(1,t*12)*np.minimum(1,(d-t)*6))
def rattle(t0,t1,g,f=190,r=7.32,ph=0):   # колени стучат
    t=t0+ph
    while t<t1: put(woodknock(1,f*(1+.05*rg.normal())),t,g*(.8+.4*rg.random()),d=.09,fo=.05,pan=rg.uniform(-.15,.15)); put(tick(1500,.02),t+.012,g*.22); t+=1/r
def beep(t0,f=1320,g=.12,d=.07): t=tt(d); put(st(np.sin(2*np.pi*f*t)*np.minimum(1,t*300)*np.minimum(1,(d-t)*200)),t0,g)
def boot(t0,g=.7,p=0): put(woodknock(1,105),t0,g*.8,pan=p); put(step(1600,.12),t0,g*.7,pan=p); put(sub(.35,85,40),t0,g*.6); put(woodknock(1,105),t0+.10,g*.14,pan=-p,lp=1200)
def pat(t0,g=.3,f=300): put(pop(f),t0,g*.5); put(splat(),t0,g*.5,d=.10,fo=.07,lp=1400)
def powerdown(d=.7): t=tt(d); return st(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(50+260*np.exp(-t*6))/SR))*np.exp(-t*4)*.6)+bandn(d,900,6000)*np.exp(-t*60)[:,None]
def sq(f=1500,d=.12): t=tt(d); return st(np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(t/d*np.pi)))/SR)*np.sin(t/d*np.pi)*.6)   # писк резины
def pomp(t0,t1,g=.2,bpm=116,n=(0,4,0,4,2,4,-1,4)):   # марш генерала: туба «ум-па» и малый барабан
    q=60/bpm/2; t=t0; i=0
    while t<t1-.05: put(tuba(CM[n[i%len(n)]] if n[i%len(n)]>=0 else CM[4]/2,.17) if i%2==0 else horn([CM[8],CM[10],CM[12]],.10,.7),t,g*(1 if i%2==0 else .38),pan=(-.1,.2)[i%2]); i+=1; t+=q
    march(t0,t1,bpm,g*.5)
T=T0
# ================= фон: гул раздевалки, далёкий стадион за стеной
dr=s('my/drone'); L=len(dr); t=8.0
while t<END-1.0: put(dr,t,.10,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
def far(a,b,g,lp=520):
    x=a
    while x<b-.2: d=min(3.9,b-x); put(s('ky/crowd'),x,g,d=d,fi=min(.4,d/3),fo=min(.5,d/3),lp=lp,bus=bed); x+=max(.5,d-.5)
far(8.0,10.4,.16); far(10.3,11.95,.34,6000); far(11.8,29.0,.10); far(34.1,42.0,.07); far(41.9,47.5,.26,4000); far(47.0,50.7,.18,3000); far(52.1,55.8,.08); far(63.7,92.0,.06); far(94.6,97.6,.14,2200); far(97.5,99.4,.06); far(99.3,100.75,.10,1200); far(100.4,103.0,.30,3500)
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); march(0,3.42,126,.20); beat(.0,3.42,126,.30,'L...L.L.L...L.LL',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9)
pomp(4.30,7.95,.20,112); hn(4.22,(8,12,16),.16,.9); put(whoosh(.34,900,7000,.5),4.52,.22); roll(5.0,5.84,.20,24); put(whoosh(.3,300,3000,.8),5.62,.30); put(s('ivan/impact'),5.90,.66,d=.8,fo=.5); put(DG,5.90,1.1); put(sub(.9),5.90,.8); hn(5.90,(4,8,10,12),.26,.8,1.4); ref(.42,.22,6.98); [put(woodknock(1,150),x,.22) for x in(7.12,7.46)]; put(whoosh(.42,200,3200),7.80,.34)
# ================= раздевалка
put(sub(.6),8.02,.4); put(sting(.9,(73.4,87.3,110,130)),8.05,.12); pz(8.10,[8,None,10,None,7,None,8,None,4],.15,.21); [put(tick(1500,.04),8.2+.5*i,.10,pan=.3) for i in range(4)]; put(breath(.5,400,1800),8.75,.12); put(drip(900,.3),9.85,.14)
B=T['stad']; put(whoosh(.5,300,5000,.7),B-.30,.34); roar(B-.02,.95,.30); roar(B+.80,.75,.13); put(sub(.9),B,.6); hn(B+.02,(4,8,12,16),.12,1.1); [put(s('ky/flash'),B+.1+.4*i,.14,a=.1*i,d=.35,fo=.2,pan=(-.4,.4)[i%2]) for i in range(3)]
W('score',.30,d=.4); put(pop(500),T['score']+.12,.26); put(DG,T['score']+.12,.4); pz(12.05,[8,7,None,6,None,5,None,4],.13,.25); [put(breath(.36,350,1500),12.4+.30*i,.16,pan=-.4+.2*i) for i in range(4)]; wah(13.42,.12)
B=T['orange']; W('orange',.22); [(put(whoosh(.18,500,2500),B+.02+.66*i,.12),pat(B+.50+.66*i,.40)) for i in range(2)]; pz(B+.05,[8,10,12,None,10,12,15,None],.13,.17)
B=T['throw']; put(whoosh(.30,300,2200,.4),B+.12,.18); put(whoosh(.75,500,4500,.45),B+.36,.32); put(slide(500,900,.36),B+.42,.07); put(slide(900,520,.36),B+.78,.07); pz(B+.05,[4,8,10,12,15,16],.13,.10); pat(B+1.16,.8,240); ding(B+1.18,.14,1568)
B=T['catch']; put(breath(.3,500,2200),B+.40,.12); put(sting(.9,(73.4,77.8,110,155.6)),B+.86,.16,fi=.1); put(s('ky/alarm'),B+.80,.10,d=2.2,fi=.1,fo=.4,lp=2500)
B=T['door']; put(s('ky/alarm'),B,.12,a=.2,d=1.2,fo=.3,lp=4000); put(s('pet/heart'),B+.1,.30,d=1.0,fo=.2); put(s('ivan/impact'),B+1.12,.66,d=.9,fo=.6); put(s('my/creak'),B+1.14,.22,d=.6,rate=1.3,fo=.2); put(DG,B+1.12,1.0); put(sub(1.1,110,30),B+1.12,.8); hn(B+1.14,(0,4,8,11),.22,1.0,1.3); put(bandn(.9,1500,8000)*np.exp(-tt(.9)*4)[:,None],B+1.14,.14); [boot(B+1.55+.40*i,.24) for i in range(2)]
B=T['walkin']; [boot(B+.12+.62*i,.85,.1*(-1)**i) for i in range(3)]; [put(clink(2600+300*(i%3),.18),B+.16+.62*(i//3)+.05*(i%3),.06) for i in range(9)]; pomp(B+.12,T['gen'],.16,97)
B=T['gen']; pomp(B,T['freeze']-.05,.24,112); hn(B+.02,(8,12,15),.18,.4); hn(B+.55,(8,12,16),.18,.7); put(whoosh(.26,600,5000,.7),B+.80,.26); put(woodknock(1,240),B+1.05,.34); put(clang(.3),B+1.05,.08); [put(clink(2700+260*i,.2),B+.35+.06*i,.07) for i in range(4)]
B=T['freeze']; put(breath(.26,700,3800),B+.02,.34); put(sq(700,.2),B+.20,.10); [put(tick(1800,.05),B+.35+.30*i,.24,pan=.3*(-1)**i) for i in range(4)]; put(tone(1.2,2200),B+.3,.010,fo=.3); [put(sq(900+140*i,.09),B+.55+.33*i,.06,pan=(-.4,0,.4)[i]) for i in range(3)]; put(drip(1000,.25),B+1.05,.14)
B=T['coach1']; tb(B+.05,[4,None,3,None],.12,.18); put(pop(640),B+.50,.30); put(slide(620,190,.55),B+1.10,.13); put(breath(.35,300,1300),B+1.18,.14)
B=T['flick']; [put(whoosh(.20,900,6500,.5),B+.10+.31*i,.30) for i in range(2)]; tb(B+.12,[8,4],.18,.31)
B=T['coach2']; W('coach2',.16); [put(step(1900,.07),B+.05+.115*i,.40*(1-.07*i),pan=.05*(-1)**i) for i in range(9)]; put(slide(420,900,.9),B+.05,.05); put(s('my/creak'),B+.80,.18,d=.35,rate=1.6,fo=.1); put(s('ivan/impact'),B+1.19,.62,d=.5,fo=.4); put(woodknock(1,90),B+1.19,.8); put(DG,B+1.19,.7); [put(woodknock(1,130),B+1.26+.06*i,.16*.6**i) for i in range(3)]
# ================= доска
B=T['board1']; put(s('my/marker'),B+.10,.24,d=1.0,fo=.2,rate=1.15); put(scratch(1.45,11),B+.12,.10); [(put(pluck(CM[8+i]*2,.5,.12),B+.18+.115*i,.17,pan=-.3+.06*i,fo=.2),put(whoosh(.14,900,5200,.5),B+.12+.115*i,.09)) for i in range(10)]; pomp(B+.05,T['board2'],.13,112)
B=T['board2']; [(put(woodknock(1,190+22*i),B+.06+.085*i,.46*(.55 if i in(3,4,6,7) else 1)),put(pop(380+60*i),B+.06+.085*i,.11)) for i in range(10)]; put(scratch(.74,13),B+1.0,.24); put(s('my/marker'),B+1.0,.20,d=.7,fo=.1); pz(B+1.0,[8,10,12,13,15,16,18,20],.12,.085); ding(B+1.74,.24,2093); hn(B+1.74,(8,12,16),.14,.34)
B=T['rule']; put(s('my/paper'),B-.04,.28,a=1.5,d=.3,fo=.1); [put(pop(420+70*i),B+.10+.09*i,.18,pan=(-.3,.3,-.3,.3)[i]) for i in range(4)]; [kickb(B+.42+.09*i,.22) for i in range(4)]; put(s('my/dog'),B+.66,.20,d=.35,fo=.1); [pat(B+.78+.09*i,.26,340) for i in range(5)]; pz(B+.08,[8,12,16,12,15,19,16],.12,.15)
B=T['rulebig']; put(whoosh(.25,250,2600,.9),B-.14,.34); [(put(s('ivan/impact'),x,g,d=.7,fo=.5,lp=1200),put(DG,x,1.0),put(sub(1.0,110,30),x,.8)) for x,g in((34.23,.42),(34.80,.62))]; hn(34.82,(0,4,8,11),.18,.9,1.3); [put(woodknock(1,150),B+x,.30) for x in(.66,1.16)]; pomp(35.1,36.0,.12,112)
B=T['hugoq']; put(slide(300,760,.62),B+.18,.10); put(sq(1300,.1),B+.84,.10); [put(breath(.26,900,4200),B+.52,.26,pan=p) for p in(-.5,.5)]; put(tone(1.0,2100),B+.3,.008,fo=.2)
B=T['goalk']; pz(B+.05,[8,None,7,None,8,None,6],.09,.2); put(drag(.45,2200),B+1.12,.24,pan=-.4); put(drag(.45,2200),B+1.15,.24,pan=.4); [put(tick(1700,.04),B+1.25+.18*i,.12) for i in range(2)]
B=T['longer']; put(scratch(2.35,17),B+.12,.20); put(s('my/marker'),B+.15,.20,d=1.4,fo=.2); put(s('my/marker'),B+1.40,.20,d=1.0,fo=.1,rate=1.2); put(slide(260,1500,2.0),B+.42,.065); pz(B+.10,[0,2,4,5,8,10,12,13,15,16,18,19,20,22,24,None],.12,.15); [put(whoosh(.35,400,3500),B+x,.18,pan=p) for x,p in((.55,-.4),(1.15,.3),(1.75,.4))]; put(woodknock(1,320),B+2.42,.50); ding(B+2.42,.26,2093); hn(B+2.43,(8,12,16),.13,.4)
# ================= матч
B=T['goal1']; put(whoosh(.4,300,4000,.7),B-.24,.30); roar(B,1.5,.16); put(s('pet/heart'),B+.05,.34,d=.7,fo=.1); beat(B+.42,T['kick1']+.28,150,.34,'L.H.L.H.L.H.LHLH',.0,.6); [put(step(1500,.08),B+.48+.245*i*(1-.03*i),.42,pan=.1*(-1)**i) for i in range(5)]; put(riser(.9),B+.85,.20)
def goalfx(k,n,g=1): kickb(k,.9*g); put(whoosh(.45,500,5000,.3),k+.02,.36*g); net(n,.55*g); put(DG,n,.8*g); put(sub(.9),n,.6*g); roar(n+.03,1.5,.42*g); hn(n+.02,(4,8,12,16),.17*g,.7,1.2)
goalfx(43.76,44.26); [put(s('ky/flash'),44.4+.3*i,.12,a=.2*i,d=.3,fo=.1,pan=(-.4,.4)[i%2]) for i in range(2)]
B=T['goal2']; put(whoosh(.95,80,1200,.8),B+.02,.40); put(s('pet/heart'),B+.12,.34,d=.8,rate=.8,fo=.1); put(riser(.8),B+.22,.16); kickb(46.08,1.0); put(sub(.9,110,30),46.08,.7); put(whoosh(.5,300,6000,.3),46.10,.42); roar(46.62,.62,.34); net(46.50,.35); hn(46.52,(4,8,12,18),.18,.6,1.2); put(DG,46.52,.7)
B=T['pen']; put(s('pet/heart'),B+.02,.34,d=.8,fo=.1); [put(step(1500,.08),B+.32+.17*i,.22,pan=.1*(-1)**i,lp=1500) for i in range(5)]; ref(.16,.08,B-.10); goalfx(48.08,48.58,1.05)
B=T['sad']; put(powerdown(.6),B,.30); put(s('my/boo'),B+.05,.12,d=1.2,fo=.4); wah(B+.12,.13,220)
B=T['lose']; put(s('my/paper'),B-.04,.28,a=1.5,d=.3,fo=.1); [put(drip(900+260*rg.random(),.2),B+.1+.085*i,.09,pan=rg.uniform(-.5,.5)) for i in range(15)]; [put(crow(d,f),B+x,.20) for x,d,f in((.55,.12,640),(.70,.12,700),(.84,.62,820))]; put(boing(180,.4),B+.12,.08); tb(B+.05,[4,None,3,None,2,None,0],.15,.2)
B=T['bag']; put(CR(.35),B+.05,.32); put(CR(.3),B+.36,.28); put(crunch(.2,200,1800),B+.74,.26); pz(B+.05,[4,None,3,None,0],.10,.18); put(sting(.6,(92,98,138,196)),B+.86,.22); put(DG,B+.86,.5)
# ================= видеоповтор
B=T['varr']; ref(.34,.30,B+.0); [put(whoosh(.5,900,7000,.6),B+.30+.42*i,.20,pan=(-.3,.3)[i]) for i in range(2)]; t_=tt(1.05); put(st(np.sin(2*np.pi*np.cumsum(420+620*(t_/1.05))/SR)*np.minimum(1,t_*20)*.5+np.sin(2*np.pi*np.cumsum(840+1240*(t_/1.05))/SR)*.2),B+.28,.10,fo=.1); put(s('my/tv'),B+1.34,.18,d=.7,fo=.3); [beep(B+1.62+.12*i,1568,.11) for i in range(2)]; put(sub(.6),B+1.34,.4); pomp(B+.3,B+1.3,.10,112)
B=T['rew']; put(tick(700,.08),B,.4); put(rewind(2.72),B+.02,.20,fi=.05,fo=.10); [(put(whoosh(.30,600,8000,.5),B+x-.08,.26,pan=(-.3,.3)[i%2]),put(tick(900,.05),B+x,.22)) for i,x in enumerate((.44,1.02,1.46,1.86,2.20))]; put(s('ky/crowd'),B,.16,d=1.8,rate=1.8,rev=True,fo=.4,lp=3500); [put(tick(2600,.03),B+.05+.09*i,.08) for i in range(30)]; put(slide(1400,240,.34),B+2.42,.16); put(woodknock(1,150),B+2.80,.50); put(tick(600,.08),B+2.80,.4)
B=T['oran2']; ding(B+.04,.24,1318); put(glass(659,2.0),B+.05,.12); [beep(B+.14+.09*i,1760,.10) for i in range(3)]; put(sub(.8,70,34),B,.5); put(choir(1.1,(130.8,196,261.6)),B+.02,.10,fo=.3)
B=T['hugo2']; [beep(B+.14+.09*i,1760,.10) for i in range(3)]; put(whoosh(.9,120,1100,.7),B+.0,.30); pat(B+.86,.7,150); put(sub(.6,70,34),B+.86,.5); tb(B+.05,[2,None,0,None],.12,.28)
B=T['alone']; put(s('rob/wind'),B+.05,.34,d=2.7,fi=.2,fo=.6); [put(slide(CM[a]*8,CM[b]*8,d),B+x,.075,fi=.05) for a,b,x,d in((4,8,.35,.20),(8,4,.56,.20),(4,8,.77,.20),(8,4,.98,.18),(4,5,1.20,.75))]; [put(crunch(.16,700,4500),B+.7+.26*i,.12,pan=-.6+.12*i) for i in range(8)]; ding(B+1.42,.18,1760); beep(B+.12,1760,.10); put(s('my/creak'),B+.05,.12,d=.5,rate=.8,fo=.2); tb(B+2.05,[0],.12,.3,.5)
B=T['watch1']; put(tick(1100,.05),B+.05,.40); beep(B+.06,1200,.10); put(s('my/tv'),B+.05,.10,d=1.8,fo=.3); put(whoosh(.4,500,3500,.5),B+.42,.09,lp=2500); pat(B+1.06,.34,260); pomp(B+.10,T['watch2'],.10,100); put(tick(1100,.05),B+1.68,.30)
B=T['watch2']; [(put(tick(1000+40*i,.04),B+.05+1.5*(1-(1-i/14)**.9),.30),beep(B+.06+1.5*(1-(1-i/14)**.9),900+55*i,.06,.05)) for i in range(15)]; put(rewind(1.5),B+.05,.07,fo=.2); pz(B+.04,[0,2,4,5,7,8,10,11,12,13,15,16,18,19,20,22],.12,.10); [put(crunch(.12,600,4500),B+.15+.17*i,.10,pan=-.3) for i in range(8)]
B=T['boom17']; put(DG,B+.02,.8); put(buzz(.12),B+.02,.18); hn(B+.02,(0,1,4),.13,.8,1.2); [put(tick(2300,.03),B+.42+.42*i,.22) for i in range(3)]; put(riser(1.45),B+.22,.34); put(bubble(1.1,7),B+.62,.26); put(s('pet/heart'),B+.25,.34,d=1.35,rate=1.3,fo=.1); X=69.02; put(steam(.80),X,.34,fo=.2); put(s('my/boom'),X-.50,.60); put(DG,X,1.0); put(sub(.9,120,34),X,.8); [put(boing(300+60*i,.22),X+.34*i+.02,.14*.8**i) for i in range(3)]
B=T['slam']; put(steam(.5),B,.12); put(whoosh(.40,250,2500,.8),B+.02,.30); X=70.38; put(s('ivan/impact'),X,.95,d=.9,fo=.5); put(s('mao/bang'),X,.42,d=.7,fo=.4); put(DG,X,1.2); put(sub(1.1,130,30),X,1.0); put(woodknock(1,85),X,.9); put(shatter(.6),X+.03,.16); [put(tiles(.3,4,20+i),X+.30+.13*i,.22,pan=.3*(-1)**i) for i in range(4)]; put(crumbs(.7,26),X+.35,.24); [put(clink(1500+200*i,.2),X+.42+.09*i,.07) for i in range(4)]; put(buzz(.5)*np.exp(-tt(.5)*6)[:,None],X+.05,.10)
# ================= колени, вода
B=T['kneeR']; rattle(B+.36,T['press']+.55,.36,205); [put(tick(1700,.04),B+.2+.5*i,.10,pan=.4) for i in range(4)]; pz(B+.10,[4,None,None,3,None,None,4],.08,.2); put(teeth(B+1.3,.5,.05),0,0) if 0 else teeth(B+1.25,.5,.05)
B=T['press']; put(whoosh(.24,300,3000,.8),B+.38,.24); put(bandn(.12,500,5000)*np.exp(-tt(.12)*50)[:,None],B+.62,.60); put(woodknock(1,150),B+.62,.5); put(sub(.4),B+.62,.4); put(breath(.6,300,1500),B+1.0,.26)
B=T['kneeL']; rattle(B+.12,B+1.62,.40,235); rattle(B+.98,B+1.62,.34,195,7.32,.05); put(boing(420,.2),B+.12,.14); [put(bandn(.1,500,5000)*np.exp(-tt(.1)*50)[:,None],B+x,.34) for x in(.84,.98)]; pz(B+.10,[8,7,8,7,None,8,7,8],.09,.12)
B=T['water']; W('water',.18); put(bubble(1.5,9),B+.35,.20); teeth(B+.3,1.2,.09); [put(drip(800+300*rg.random(),.25),B+.5+.14*i,.10,pan=rg.uniform(-.3,.3)) for i in range(9)]; pz(B+.1,[4,None,5,None,4,None,7,None],.09,.2)
B=T['miss']; x_=bandn(1.45,500,5200); put(x_*(.6+.4*np.sin(2*np.pi*11*tt(1.45)))[:,None],B+.26,.20,fi=.05,fo=.15); put(bubble(1.4,12),B+.26,.30); [put(splat(),B+.42+.21*i,.10,d=.12,fo=.08) for i in range(6)]; put(sq(500,.3),B+1.15,.08); tb(B+1.15,[4,2],.13,.22)
# ================= палец
B=T['point']; put(whoosh(.32,250,3800,.85),B+.10,.42); X=80.92; put(s('ivan/impact'),X,.56,d=.7,fo=.5); put(DG,X,1.0); put(sub(.9),X,.7); hn(X,(0,3,4,8),.20,1.1,1.3); put(s('pet/heart'),B+.85,.30,d=.9,fo=.2)
B=T['standup']; put(s('my/creak'),B+.18,.20,d=.6,rate=1.3,fo=.1); put(slide(240,480,.62),B+.18,.06); rattle(B+.1,B+1.1,.14,215); put(gulp(240),B+.95,.20)
B=T['finger']; W('finger',.18); put(riser(1.6),B+.08,.10); [(put(whoosh(.24,500,4200),B+x-.12,.15,pan=p),put(breath(.34,350,1700),B+x+.14,.24,pan=p-.3),put(tick(1500,.04),B+x,.22,pan=p)) for x,p in((.49,-.1),(.95,.1),(1.35,.2))]; tb(B+.05,[0,None,1,None,2,None,3,None],.14,.2)
B=T['hugo3']; put(boing(260,.3),B+.18,.18); put(DG,B+.16,.6); [put(sq(1250,.11),B+x,.24) for x in(.47,.71)]; put(sting(.7,(92,98,138,196)),B+.20,.12); put(pop(260),B+.86,.60); pat(B+1.10,.5,230)
B=T['red']; ref(.55,.40,B+.02); put(whoosh(.24,500,6000,.8),B+.18,.36); X=86.96; put(s('ivan/impact'),X,.60,d=.7,fo=.5); put(DG,X,1.0); put(sub(.9),X,.7); hn(X,(0,4,8,11),.22,.9,1.4); roll(B+.55,B+1.35,.09,22,.2)
[(put(s('ivan/impact'),x,g,d=.6,fo=.4,lp=1400),put(DG,x,1.0),put(sub(.9,110,30),x,.8)) for x,g in((88.06,.46),(88.42,.60))]; put(sting(.8,(73.4,77.8,110,155.6)),88.42,.16); put(buzz(.1),87.98,.12)
B=T['gloves']; [put(sq(900+200*i,.10),B+x,.14,pan=(-.3,.3)[i%2]) for i,x in enumerate((.16,.22,.62,1.08))]; pz(B+.10,[12,10,8,7,None,8,None,4],.10,.17); put(breath(.3,700,2600),B+.30,.12)
B=T['keeper']; W('keeper',.20); put(boing(330,.2),B+.12,.12); pz(B+.12,[8,8,10,12,None,12,12,None],.12,.12); put(DG,B+.42,.5); put(gulp(250),B+1.20,.18)
# ================= отдаление
B=T['dial']; [put(tick(1300,.04),B+.24+.062*i,.36,pan=-.1+.015*i) for i in range(14)]; [put(woodknock(1,420),B+.24+.062*i,.12) for i in range(14)]; put(slide(180,420,.85),B+.22,.06); put(sub(.5),B+.0,.3)
B=T['zoom']; put(whoosh(2.6,120,3200,.72),B+.20,.50); put(slide(160,900,2.3),B+.35,.07); put(s('rob/wind'),B+1.2,.20,d=3.0,fi=.8,fo=.6); [(put(pop(520),B+x,.34),ding(B+x+.02,.18,f)) for x,f in((1.00,1568),(1.60,2093))]; hn(B+1.62,(4,8,12,16),.13,1.6); put(choir(2.4,(130.8,196,261.6,311)),B+1.6,.10,fo=.8); [beep(B+2.3+.31*i,1760,.05) for i in range(6)]; [put(timp,0,0) for _ in()]; timp(B+3.2,.4,65.4)
B=T['congr']; put(whoosh(.26,400,2600,.8),B+.05,.20); [put(bandn(.14,300,3600)*np.exp(-tt(.14)*34)[:,None],B+.30+.03*i,.50) for i in range(2)]; [(put(bandn(.12,250,2200)*np.exp(-tt(.12)*36)[:,None],B+x,.50),put(woodknock(1,120),B+x,.24)) for x in(1.09,1.41)]; hn(B+.42,(8,),.09,.14); hn(B+.58,(8,),.09,.14); hn(B+.74,(8,12,16),.11,.5); put(gulp(230),B+1.60,.22)
B=T['goalie']; put(sub(1.0),B,.6); put(DG,B,.7); put(s('rob/wind'),B+.05,.16,d=1.2,fo=.4); put(s('pet/heart'),B+.3,.34,d=.85,fo=.2); put(s('pet/heart'),B+1.62,.44,d=.55,fo=.1); rattle(B+.2,B+1.05,.10,215); put(sting(1.0,(65.4,69.3,98,138.6)),B+1.62,.24,fi=.05); timp(B+1.64,.55,55)
# ================= финал без слов
B=T['last']; put(slide(1500,520,.42),B+.03,.13); pat(B+.46,1.0,210); put(sub(.4),B+.46,.4); put(whoosh(1.1,120,1800,.6),B+.50,.34); put(breath(.3,600,2600),B+.62,.20); put(s('pet/heart'),B+.60,.40,d=.9,rate=1.2,fo=.05)
put(woodknock(1,80),B+1.52,.8); put(powerdown(.8),B+1.52,.60); put(sub(.9,90,26),B+1.52,.8); put(breath(.22,800,3600),B+1.60,.30); put(tone(1.5,2300),B+1.6,.010)
[(put(tick(500,.1),x,.5),put(s('ivan/impact'),x,g,d=.40,fo=.25),put(DG,x,.7+g*.5),put(sub(.5,110,30),x,.6+g*.4),put(buzz(.16),x,.16),hn(x,c,.12+.12*g,.34,1.4)) for x,g,c in((103.30,.34,(0,4)),(103.74,.52,(0,4,8)),(104.16,.90,(0,3,4,8,11)))]; ref(.40,.46,104.18); put(riser(.8),103.35,.26,fo=.01)
fx[int(104.60*SR):]*=np.exp(-np.arange(N-int(104.60*SR))/SR*26)[:,None]; bed[int(104.58*SR):]*=0
v=load(D+'/voice_fast.mp3'); V=np.zeros((N,2),np.float32); V[:min(N,len(v))]=v[:N]
env=np.abs(V).max(1); k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same'); q=np.minimum(1,env/.045); al=math.exp(-1/(.16*SR)); 
b=np.maximum.reduceat(q,np.arange(0,N,441)); e=np.zeros(len(b)); c=0
for i,x in enumerate(b): c=max(x,c*math.exp(-441/SR/.32)); e[i]=c
e=np.roll(e,-7); e[-7:]=0   # приглушение начинается за 70 мс до слова
duck=np.interp(np.arange(N),np.arange(len(b))*441,e)[:,None]
def sband(x):   # речевая полоса 300–4000 Гц (под голосом глушится сильнее остального)
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR); g=1/(1+(300/np.maximum(f,1))**6)/(1+(f/4000)**6); return np.fft.irfft(X*g[:,None],len(x),axis=0).astype(np.float32)
fs=sband(fx)
import json; G=np.zeros(len(b))   # автоподстройка: где слово тонет в эффектах — речевая полоса эффектов ещё тише (до −13 дБ)
_v=sband(V); _n=fs*(1-.82*duck)*.80+sband(bed)*(1-.30*duck); _r=lambda z,i,j: math.sqrt(float((z[i:j]**2).mean())+1e-12)
for w,a0,b0 in json.load(open(D+'/words.json')): i,j=int(a0*SR),int(b0*SR); q=9-20*math.log10(_r(_v,i,j)/_r(_n,i,j)) if j>i+400 else 0; i1,j1=max(0,i//441-4),j//441+3; G[i1:j1]=np.maximum(G[i1:j1],min(13,max(0,q)))
G=np.convolve(np.pad(G,7,'edge'),np.hanning(9)/np.hanning(9).sum(),'same')[7:-7]; dk=10**(-np.interp(np.arange(N),np.arange(len(G))*441,G)/20)[:,None]
FX=((fx-fs)*(1-.60*duck)+fs*(1-.82*duck)*dk)*.80; bed=bed*(.35+.65*dk)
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
