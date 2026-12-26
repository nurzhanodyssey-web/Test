# mix.py — сведение серии 19: голос + клавесин, стеклянная шкатулка, стон и треск льда, дробь, слон, выстрелы -> mix.wav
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
# ================= фон
dr=s('my/drone'); L=len(dr); t=6.6
while t<END-1.0: put(dr,t,.16,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(st(np.sin(2*np.pi*41*tt(END))*(.6+.4*np.sin(2*np.pi*.11*tt(END)))),0,.05,fi=1,bus=bed)
for a,b,g in((8.0,10.1,.30),(12.4,19.5,.20),(27.2,32.8,.18),(35.1,40.7,.17),(44.7,52.9,.22),(53.80,55.4,.34),(55.2,58.6,.10),(59.4,68.8,.10),(68.7,73.0,.30),(84.0,91.4,.13)):
    x=a
    while x<b-.3: d=min(3.6,b-x); put(s('rob/wind'),x,g,d=d,fi=min(.3,d/3),fo=min(.5,d/3),bus=bed); x+=max(.6,d-.5)
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); march(0,3.42,126,.20); beat(.0,3.42,126,.30,'L...L.L.L...L.LL',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9); timp(4.22,.6); put(choir(1.6),4.25,.16,fo=.6)
put(whoosh(.34,900,7000,.5),4.52,.22); roll(5.10,5.95,.22,20); put(icecrack(),5.98,.50); put(sub(.8),5.98,.7); put(DG,5.98,1.0); box(6.0,[15,16,17],.10,.07); roll(6.35,6.90,.20,24); put(whoosh(.3,150,1800,.8),6.62,.28); put(s('ivan/impact'),6.94,.62,d=.8,fo=.5); put(woodknock(1,95),6.94,.8); put(DG,6.94,1.1); put(sub(.9),6.94,.8); timp(6.94,.6,55); put(choir(1.1,(110,146.8,174.6)),6.96,.14,fo=.5); put(whoosh(.42,200,3200),7.95,.34)
# ================= хук: ледяной дом
put(sub(.9),8.18,.5); box(8.24,[11,None,13,15,None,14,13,None,10,11],.13,.19); put(icecreak(1.3,3),8.5,.16); hc(8.24,[0,None,None,None,1,None,None,None,2],.16,.19); [sstep(.10,x,.4) for x in(8.6,9.1,9.6)]
put(whoosh(.4,400,4000),9.80,.18); put(icecreak(1.2,5),10.2,.22); box(10.10,[11,None,10,None,8],.09,.24); put(whoosh(.30,500,3000,.4),11.54,.26); put(breath(.30,900,4500),11.55,.26); put(tick(500,.1),11.64,.2); put(sting(.9,(73.4,77.8,110,155.6)),11.66,.22); put(DG,11.66,.9); put(sub(.8,70,30),11.66,.6); [put(icecrack(.5,3600+500*i),11.75+.13*i,.10,pan=.3*(-1)**i) for i in range(4)]
# ================= Петербург
W('pete',.36,d=.6,lo=200,hi=2600); hc(12.50,[4,6,8,11,8,6,10,None,8,6,4,None,2,4,6,8,11,None],.22,.158); put(s('ivan/hooves'),12.5,.26,d=2.6,fo=.4,rate=1.25); [put(bell(1900+60*(i%3),.25,14),12.5+.145*i,.045*(1+.3*(i%2)),pan=.3*math.sin(i*.4)) for i in range(20)]; put(drag(2.4,3000),12.55,.13); [put(crow(.3,f),x,.10,pan=p) for x,f,p in((13.3,520,-.5),(14.2,480,.4))]; [put(bell(262*k,2.6,1.4),14.0,g) for k,g in((1,.16),(1.5,.08))]; march(13.4,15.4,126,.06)
W('you',.30); march(15.50,17.60,100,.13,'X.x.X.xxX.x.Xxxx'); hc(15.5,[4,None,4,6,None,4,2,None,4],.14,.22); teeth(16.0,.5,.05); [put(breath(.35,700,3200),x,.12) for x in(15.7,17.0)]; put(gulp(260),17.25,.10); sstep(.16,16.5)
TB=T0['bird']+1.16
[put(crow(.28,560-40*i),17.76+.33*i,.17,pan=.3) for i in range(2)]; put(tone(.75,900)*np.linspace(1,.35,int(.75*SR))[:,None],17.80,.0); m_=tt(TB-17.85); put(st(np.sin(2*np.pi*np.cumsum(1700-900*m_/m_[-1])/SR)*np.minimum(1,m_*8)),17.85,.06); put(splat(),TB,.24,lp=900); put(crunch(.35,120,900),TB,.40); put(sub(.5),TB,.6); put(DG,TB,.7); put(boing(210,.3),TB+.04,.16); [put(pop(500+120*i),TB+.35+.16*i,.06) for i in range(3)]
TG=T0['gun']+.80; put(s('my/creak'),19.46,.10,d=.4,rate=1.6,fo=.1); put(tick(1300,.05),19.86,.3); put(tick(900,.06),20.02,.35); shot(.75,TG); put(drag(.3),20.6,.08); hc(20.75,[8,11,15],.10,.10); [put(crow(.22,600),20.45+.18*i,.10,pan=.5) for i in range(3)]; put(shatter(.4),TG+.18,.12)
W('bored',.18); hc(21.46,[8,None,7,None,6,None],.17,.19); put(breath(.6,300,1500),21.50,.20); put(boing(240,.35),22.20,.14); [put(pop(420),x,.08) for x in(21.7,21.95,22.2)]
# рисунок: князь-наседка
put(s('my/paper'),22.60,.30,a=1.5,d=.4,fo=.2); hc(22.70,[11,8,11,8,13,11,8,6,7,8,11,None,15,None],.15,.155); beat(22.7,25.0,130,.10,'L...H...L...H...'); cluck(22.84,.30); cluck(23.46,.24,640); cluck(23.62,.20,600); cluck(24.08,.32,600,True); [put(pop(380+90*(i%4)),22.80+.21*i,.13,pan=(-.4,.4)[i%2]) for i in range(10)]; laugh(22.95,5,330,.09,.4); laugh(23.9,5,340,.08,.4); put(tick(2300,.05),24.24,.35); put(shatter(.3),24.24,.14); put(gull(.16,2900),24.32,.12); put(gull(.14,3100),24.52,.10); put(boing(500,.2),24.58,.12)
# ================= свадьба
W('bride',.30); hc(25.20,[4,6,8,11,10,11,8,6,4,None],.20,.19); laugh(25.25,6,250,.06,-.4); laugh(25.5,6,360,.055,.4); laugh(26.3,5,280,.05,-.2); put(whoosh(.4,200,2200),25.52,.22); put(woodknock(1,150),26.02,.34); put(boing(280,.2),26.05,.10); put(gulp(240),26.55,.26); put(DG,26.02,.6); put(crowd(1.6),25.3,.05)
put(sub(.8),27.24,.5); put(trumpet(1.15),28.52-1.30,.40,pan=-.1,fo=.3); beat(27.24,29.32,104,.62,'L...S.H.L...S.HH'); march(27.24,29.32,104,.12); [(put(DG,27.24+.807*i+.12,.95),put(sub(.45,80,34),27.24+.807*i+.12,.7),put(crunch(.3,200,2500),27.24+.807*i+.12,.25)) for i in range(3)]; chainfx(27.3,1.9,.06); [put(s('st/fire'),27.25,.12,d=2.0,fo=.4)]
W('cage',.24); put(s('my/creak'),29.34,.09,d=.8,rate=.9,fo=.2); put(s('my/creak'),30.05,.15,d=.6,rate=1.1,fo=.2); chainfx(29.4,1.3,.07); box(29.62,[11,13,15,14,None,13],.10,.19); put(choir(1.4,(146.8,174.6,220)),29.42,.06); [put(DG,x,.5) for x in(29.36,30.16)]
TF=30.72+.42; put(whoosh(.45,80,900,.8),30.74,.34); put(whoosh(.35,300,5000,.7),TF-.18,.50); put(flame(1.62),TF,.62,fo=.3); put(sub(.9),TF,.7); put(DG,TF,.8); put(trumpet(.9,380),TF+.10,.22,fo=.2,lp=3000); [put(breath(.32,500,2800),TF+.06+.1*i,.16,pan=(-.4,.4)[i%2]) for i in range(3)]; put(s('mao/bang'),TF,.10,d=.6,fo=.3); [put(icecrack(.4,4200),x,.07,pan=.3) for x in(31.9,32.3)]
put(whoosh(.5,300,2500),32.52,.18); box(32.82,[8,None,11,None,10],.13,.21); put(flame(1.1),32.78,.07,lp=1200); put(icecreak(1.1,7),32.8,.22)
TP=33.88+.40; put(whoosh(.24,300,3000,.9),TP-.24,.30); put(woodknock(1,260),TP,.8); ding(TP,.30,1975); put(icecrack(.6),TP+.01,.42); put(DG,TP,.5); [put(clink(2600+300*i,.25),TP+.18+.09*i,.09,pan=.3*(-1)**i) for i in range(5)]; put(boing(320,.35),TP+.06,.14); teeth(34.62,.5,.09)
put(s('my/creak'),35.18,.26,d=.7,rate=1.0,fo=.1); put(icecreak(.7,9),35.2,.16); put(s('ivan/impact'),35.92,.50,d=.6,fo=.4); put(woodknock(1,90),35.92,.8); put(sub(.7),35.92,.6); put(DG,35.92,.8); chainfx(36.0,.24,.20); lockclick(36.26,.8); put(DG,36.26,.6)
# ================= пост и правило
W('post',.22); [sstep(.26,x,p) for x,p in((36.72,.1),(36.90,.15),(37.25,-.1),(37.62,-.25),(37.98,-.4))]; put(woodknock(1,130),37.0,.40); put(DG,37.0,.6); march(36.7,38.1,100,.10,'X.x.X.xxX.x.Xxxx'); put(gulp(250),37.7,.14)
put(s('pet/heart'),38.15,.42,d=1.45,fo=.2); roll(38.9,39.62,.17,22); put(whoosh(.30,250,2600,.9),39.41,.40); put(s('ivan/impact'),39.63,.62,d=.7,fo=.5,lp=900); put(DG,39.66,1.0); put(sub(1.2,110,30),39.68,.95); put(icecrack(1.0),40.40,.34); timp(39.68,.6,55); put(sting(.9,(73.4,77.8,110,155.6)),39.98,.12)
W('cold1',.20); teeth(40.7,1.7,.17); [put(shiv(.45),x,.18) for x in(40.75,41.35,41.95)]; box(40.80,[8,None,7,None,6,None,4],.09,.24); put(icecreak(1.4,11),41.0,.18); put(frz(1.3) if 0 else icecrack(.7,3800),41.66,.22)
# рисунок: уснувший часовой
B=T0['shootd']; put(s('my/paper'),B-.04,.28,a=1.5,d=.3,fo=.1); [put(breath(.42,160,700),B+.05+.44*i,.28) for i in range(2)]; [put(boing(200,.36),B+.30+.44*i,.05) for i in range(2)]; put(whoosh(.3,300,3500,.6),B+.80,.34); [sstep(.26,B+.92+.07*i,-.3) for i in range(3)]; roll(B+.92,B+1.36,.26,26,.5); [put(tick(1200,.05),B+1.10+.05*i,.24,pan=-.3) for i in range(3)]; shot(.62,B+1.40,-.2); shot(.45,B+1.46,-.1); shot(.45,B+1.51,0); put(whoosh(.6,400,2400,.3),B+1.48,.18); put(boing(300,.3),B+1.62,.10); put(splat(),B+2.03,.34); put(crunch(.2),B+2.03,.24)
# ================= ночь, шёпот, рука
put(s('q/gong'),44.84,.20,d=1.6,fo=1.2,rate=.7,lp=1500); [put(bell(196*k,3,1.2),45.06,g) for k,g in((1,.20),(1.5,.09),(2,.06))]; put(whoosh(.9,150,1800,.6),44.82,.22); put(DG,45.07,.6)
put(whisp(1.3,31),46.0,.20,pan=-.4); put(whisp(1.4,33),46.75,.24,pan=-.45); sstep(.16,45.98); put(s('my/creak'),46.72,.20,d=.8,rate=.7,fo=.3); put(sting(1.3,(82,87,123,174)),46.8,.13,fi=.3); put(s('pet/heart'),46.6,.34,d=1.6,fo=.2); put(shiv(.6),47.4,.12,pan=-.3); put(DG,47.45,.5)
put(sting(.7,(92,98,138,196)),48.50,.26); put(DG,48.50,.9); put(whoosh(.25,300,3800,.8),48.28,.30); put(s('ivan/impact'),48.50,.30,d=.5,fo=.3); put(breath(.3,700,3300),48.58,.24); chainfx(48.45,.3,.13); [put(clink(2900+260*i,.35),49.06+.10*i,.11,pan=.2*(-1)**i) for i in range(6)]; box(49.30,[15,None,13,None,11],.12,.17)
W('tulup',.18); teeth(50.4,1.0,.10); box(50.45,[8,None,7,None],.08,.26); put(breath(.4,600,2800),50.5,.12); put(DG,50.85,.5)
put(whoosh(.45,120,1200,.5),51.60,.30); put(CR(.4),51.62,.26); put(CR(.35),52.05,.24); put(s('my/creak'),52.38,.18,d=.28,rate=1.5,fo=.05); put(woodknock(1,100),52.66,.7); put(DG,52.66,.7); chainfx(52.67,.16,.16)
# ================= холодно… тепло
teeth(52.85,1.0,.20,21); [put(shiv(.4),x,.24) for x in(52.9,53.4)]; put(icecreak(1.0,13),52.9,.20); box(52.9,[8,None,6,None],.08,.26)
put(whoosh(1.4,250,4500,.35),53.70,.30); put(icecreak(1.2,15),54.6,.14); put(sub(1.0,60,28),53.88,.5); put(sting(1.4,(65.4,69.3,98,138.6)),54.0,.14,fi=.4); teeth(54.0,1.0,.10)
put(choir(3.3,(146.8,185,220,293.7)),55.35,.22,fi=.8,fo=.8); box(55.45,[11,None,15,None,13,None,11,None,8,None,11,None,None,None,8],.13,.21); put(s('st/fire'),55.4,.10,d=3.0,fi=.6,fo=1.0,lp=1800); put(breath(.7,300,1300),55.9,.12); [put(s('pet/heart'),56.7,.40,d=.9,rate=.85,fo=.2),put(s('pet/heart'),57.75,.32,d=.95,rate=.70,fo=.3)]; put(whoosh(1.0,60,700,.7),57.8,.30); put(sub(1.2,60,24),58.50,.7); put(tone(.9,1800)*np.linspace(1,0,int(.9*SR))[:,None],58.55,.012)
# ================= утро (дыхания у тебя больше нет — и звука шагов тоже)
put(riser(.35),59.12,.24); put(sub(.6),59.46,.4); [put(bell(f,2.2,2.2),x,.13) for x,f in((59.48,587),(59.58,880),(59.70,1174))]; hc(59.50,[4,8,11,13,15,None],.18,.13); [snowsteps(59.5,60.25,5.2,.20)]; [put(s('mao/chirp'),59.5,.12,d=.8,fo=.4)]
lockclick(60.33,.55); put(s('my/creak'),60.42,.26,d=.6,rate=1.2,fo=.1); put(icecreak(.6,17),60.5,.14); put(whoosh(.5,150,2200,.6),60.42,.30); put(clang(.4),60.94,.26); put(crunch(.2),60.94,.24); hc(60.45,[8,None,11,None,13],.13,.19)
W('alive',.18); hc(61.45,[11,13,15,None,13,15,16,None],.18,.13); [put(breath(.35,600,2600),x,.18) for x in(61.55,62.0)]; put(CR(.4),61.5,.14)
W('shout',.26); hc(62.50,[15,13,15,16,15,13,11,13,15,None,16,15],.17,.13); [put(whoosh(.2,300,2400,.4),62.44+.28+.645*i,.12) for i in range(2)]; put(s('ky/crowd'),62.5,.05,d=1.5,fo=.4) if os.path.exists(D+'/../kylian/sfx/crowd.mp3') else None
put(sub(.8),64.06,.4); put(crowd(1.6),64.1,.07); hc(64.1,[15,None,14,None,13],.12,.24); put(whoosh(.35,200,1800),64.98,.18); put(sting(1.0,(82,87,123,174)),65.05,.14,fi=.2); put(shiv(.45),64.88,.14); put(DG,65.10,.6)
[(sstep(.24,65.95+.294*i,-.4+.14*i),put(CR(.3),65.92+.294*i,.10,pan=-.4+.14*i)) for i in range(6)]; [put(breath(.45,500,2400),x,.26,pan=p) for x,p in((66.0,-.3),(66.9,.1))]; hc(65.9,[4,None,3,None,2,None,0],.15,.24); timp(65.95,.4)
put(breath(.4,500,2400),67.6,.26,pan=-.2); put(shiv(.5),67.94,.26); put(icecrack(.5,3300),67.96,.16); put(sting(.9,(92,98,138,196)),67.96,.20); [sstep(.22,x,p) for x,p in((67.65,-.2),(67.95,0),(68.35,.3))]; put(DG,67.96,.7)
# ================= ночи
[put(bell(196*k,2.2,1.6),x,g) for x in(68.78,70.18) for k,g in((1,.18),(1.5,.08))]; put(whoosh(.8,120,900,.7),69.0,.22); put(whoosh(.8,120,900,.7),70.1,.24); [put(tick(1500,.04),68.8+.115*i,.10*(1+(i%2)),pan=.2*(-1)**i) for i in range(18)]; box(68.8,[8,None,7,None,6,None,4,None,3],.09,.23); put(icecreak(1.2,19),70.55,.12); put(riser(.7),70.2,.12)
put(sting(1.8,(65.4,69.3,98,138.6)),70.95,.18,fi=.4); put(DG,70.98,.7); put(sub(.9,60,26),70.98,.6); box(71.0,[11,None,None,10,None,None,8],.09,.26); put(tone(1.7,2640),71.1,.008,fo=.4); put(icecrack(.5,3000),72.1,.12)
# ================= весна
W('melt',.22); hc(73.0,[4,8,11,8,13,11,8,None,6,8,11,None],.15,.17); [put(drip(700+500*rg.random(),.35),73.0+2.1*rg.random(),.15,pan=rg.uniform(-.5,.5)) for _ in range(17)]; put(s('mao/chirp'),73.0,.20,d=1.6,fo=.5); [put(crow(.25,540),73.4+.6*i,.08,pan=.4) for i in range(2)]; put(icecreak(1.4,21),73.3,.22); put(icecrack(.8),73.74,.34); put(whoosh(.35,200,1600,.8),74.30,.14); put(shatter(.7),74.61,.40); put(s('ivan/impact'),74.61,.34,d=.5,fo=.3); put(crunch(.4),74.61,.4)
[(put(s('q/shovel'),x,.30,d=.30,fo=.12,pan=p),put(crunch(.25),x+.02,.20,pan=p)) for x,p in((75.14,-.3),(75.48,.3))]; ding(75.98,.24,2637); put(sting(.8,(82,87,123,174)),75.98,.14); [put(drip(900,.3),x,.12) for x in(75.3,75.9)]; put(DG,75.76,.7)
put(icecreak(.35,23),76.22,.20); put(crunch(.7,120,2600),76.42,.75); put(bandn(.9,60,700)*np.sin(np.linspace(0,np.pi,int(.9*SR)))[:,None],76.40,.55); put(sub(.9),76.70,.8); put(DG,76.70,.9); put(crumbs(.7,26),76.8,.34); [put(breath(.3,500,3000),x,.26,pan=p) for x,p in((76.70,-.4),(76.76,.4))]; put(sting(1.0,(92,98,138,196)),76.75,.26)
put(s('q/gong'),77.60,.24,d=1.2,fo=.8,rate=.65,lp=1500); timp(77.62,.6,55); put(DG,77.62,.8); put(s('rob/wind'),77.6,.18,d=1.0,fo=.4); put(icecreak(.8,25),77.7,.14)
[put(clink(2900+260*i,.35),78.56+.07*i,.10,pan=.2*(-1)**i) for i in range(5)]; box(78.80,[15,None,13,None,11],.13,.17); put(drip(1000,.35),78.94,.24); put(drip(760,.4),79.30,.18); put(s('pet/heart'),78.5,.26,d=1.1,rate=.8,fo=.2)
put(choir(1.9,(146.8,174.6,220)),79.66,.20,fi=.2,fo=.4); box(79.70,[11,None,15,None,13,None,11],.10,.21); [(put(whoosh(.16,500,6000,.5),x-.06,.24),put(DG,x,.7),put(s('pet/heart'),x,.34,d=.3)) for x in (80.30,80.74,81.12)]; put(sting(.9,(73.4,77.8,110,155.6)),81.12,.16)
put(whoosh(.35,200,2200,.7),81.58,.26); put(scratch(.42,91),81.84,.36); put(crunch(.25,900,6000),81.96,.30); put(CR(.3),81.84,.18); put(riser(.5),81.84,.20); put(s('ivan/impact'),82.36,.72,d=.7,fo=.5); put(DG,82.36,1.0); put(sub(1.0,110,28),82.36,.9); put(sting(1.0,(92,98,138,196)),82.38,.32); timp(82.36,.5,55)
put(breath(.22,700,3400),83.13,.12); put(whoosh(.30,200,3400,.8),83.22,.40); put(whoosh(.6,900,9000,.15),83.50,.42); put(glass(1174,1.0),83.52,.14); put(glass(1760,1.0),83.58,.10); put(sub(.5),83.52,.6); [sstep(.18,x) for x in(83.2,83.45,83.75)]
# ================= осень, тёмный зал
put(s('q/gong'),84.02,.18,d=2.0,fo=1.4,rate=.6,lp=1300); [(put(step(1500,.12),84.12+.645*i,.34,pan=-.1*(-1)**i),put(step(1200,.12),84.12+.645*i+.22,.09,pan=.4,lp=1500),put(CR(.34),84.05+.645*i,.12)) for i in range(5)]; box(84.2,[11,None,None,10,None,None,8,None,None,7],.09,.27,1); put(thunder(2.2),85.2,.10,lp=600)
put(sting(1.6,(65.4,69.3,98,138.6)),87.45,.17,fi=.3); put(s('pet/heart'),86.85,.44,d=1.7,fo=.2); put(icecreak(1.0,27),87.62,.12); put(DG,87.86,.8); put(sub(.8,70,30),87.86,.6); put(breath(.3,700,3200),87.92,.24); box(86.70,[8],.05,.3,1)
# ================= финал без слов
B=T0['last']; put(s('pet/heart'),B+.05,.46,d=1.9,rate=1.1,fo=.1); [put(breath(.4,500,2600),B+x,.30) for x in(.12,.62)]; put(shiv(.5),B+1.15,.22); put(whoosh(.30,500,3200,.4),B+.84,.34); put(breath(.28,900,4500),B+.88,.34); put(tick(500,.1),B+.98,.3); put(icecrack(.8),B+1.02,.36); put(sub(1.0,64,28),B+.98,.7); teeth(B+1.15,.45,.10)
put(icecreak(.55,29),B+1.42,.34,pan=.3); put(DG,B+1.66,1.0); put(sting(1.1,(92,98,138,196)),B+1.66,.34,fo=.2); put(sub(.9,80,26),B+1.66,.8); put(whisp(.6,41),B+1.85,.16,pan=.4); [put(clink(2900+260*i,.35),B+2.04+.07*i,.14,pan=.4) for i in range(5)]; box(B+2.02,[15,13,11,10],.12,.13); put(riser(.72),B+1.68,.40,fo=.01); put(s('ivan/impact'),91.15,.85,d=.44,fo=.26); put(sub(.6,120,30),91.15,1.0,d=.44,fo=.2); put(DG,91.15,1.0,d=.44,fo=.24)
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
