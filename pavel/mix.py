# mix.py — сведение серии 21: голос + флейта с барабаном (тема Киже), клавесин, перо, печати, снег, монеты, гвозди -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',mu='../murad/sfx/',my='../ceau/sfx/',ner='../nero/sfx/',q='../qin/sfx/',an='../anna/sfx/',tm='../timur/sfx/')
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
# ================= Павел: флейта-пикколо, тема Киже, бубенцы, шаги строем, печать, перо, монеты
def fife(f,d=.2): t=tt(d); v=1+.006*np.sin(2*np.pi*6*t)*np.minimum(1,t*6); ph=2*np.pi*np.cumsum(f*v*(1+.03*np.exp(-t*60)))/SR; return st((np.sin(ph)+.22*np.sin(2*ph)+.08*np.sin(3*ph))*np.minimum(1,t*70)*np.minimum(1,(d-t)*28)*.6)+bandn(d,2500,7000)*(.05+.18*np.exp(-t*50))[:,None]
def ff(t0,notes,g=.1,dt=.14,oct=4,leg=.92,lp=None,bus=None):
    for i,n in enumerate(notes):
        if n is not None: x=fife(DM[n]*oct,dt*leg*(1+(i+1<len(notes) and notes[i+1] is None))); put(x,t0+i*dt,g*(1+.06*rg.normal()),fo=.02,lp=lp,bus=fx if bus is None else bus); put(x,t0+i*dt+.16,g*.22,pan=.5,lp=3200,bus=fx if bus is None else bus)
KJ=[8,11,None,12,13,12,11,None,10,12,11]      # тема Киже
def kije(t0,g=.1,dt=.14,n=None,**k): ff(t0,KJ[:n],g,dt,**k)
def kbox(t0,g=.1,dt=.24,n=None,rate=1): box(t0,KJ[:n],g,dt,2,None,rate)
def sleigh(t0,d,g=.1,r=7.5): [put(clink(3300+260*(i%4),.22),t0+i/r,g*(.6+.4*(i%2)),pan=.25*(-1)**i,hp=2200) for i in range(int(d*r))]
def gren(t0,t1,r,g,lp=None): 
    t=t0; i=0
    while t<t1: [put(crunch(.16,300,3800),t+.012*rg.random(),g*.42,pan=p,lp=lp) for p in(-.35,.1,.35)]; put(woodknock(1,92),t,g*.42,lp=1500); put(step(520,.12),t,g*.8); t+=1/r; i+=1
def stamp(x,g=1): put(whoosh(.24,250,2600,.92),x-.24,.30*g); put(s('ivan/impact'),x,.62*g,d=.7,fo=.5,lp=1500); put(DG,x,1.0*g); put(sub(1.0,110,30),x,.8*g); put(splat(),x+.01,.40*g,d=.2,fo=.12); put(woodknock(1,120),x,.5*g)
def quil(t0,d,g=.26,seed=3): put(scratch(d,seed),t0,g,hp=1300); put(bandn(d,3500,9000)*(np.abs(np.sin(2*np.pi*(5.5+seed%3)*tt(d)))**2)[:,None],t0,g*.22); [put(tick(1500+400*rg.random(),.02),t0+x,g*.5) for x in np.arange(0,d-.03,.13)]
def coin(t0,g=.2,p=0): put(clink(3400+1500*rg.random(),.34),t0,g,pan=p); put(tick(4200,.02),t0,g*.5,pan=p)
def nail(x,g=1): put(woodknock(1,150),x,.95*g); put(clang(.28),x,.22*g); put(sub(.35,95,45),x,.55*g); put(step(700,.12),x,.7*g)
def pap(t0,g=.26,d=.32,a=1.5): put(s('my/paper'),t0,g,a=a,d=d,fo=.12); put(whoosh(d,1200,7000,.45),t0,g*.45)
def wind(a,b,g=.16): 
    x=a; w=s('rob/wind'); L=len(w)/SR
    while x<b-.2: d=min(L-.1,b-x); put(w,x,g,d=d,fi=min(.4,d/3),fo=min(.6,d/3),bus=bed); x+=max(.4,d-.6)
def snore(t0,g=.2): put(bandn(.5,120,900)*((.5+.5*np.sin(2*np.pi*24*tt(.5)))*np.sin(tt(.5)/.5*np.pi))[:,None],t0,g); put(breath(.4,500,1900),t0+.52,g*.6)
# ================= фон
dr=s('my/drone'); L=len(dr); t=8.0
while t<END-1.0: put(dr,t,.10,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
wind(7.4,11.9,.10); wind(15.3,20.0,.10); wind(39.3,51.2,.12); wind(63.3,66.5,.10); wind(89.2,90.8,.20); wind(68.4,71.2,.10)
[put(flame(3.2)*.5,t_,.05,fi=.5,fo=.8,bus=bed,lp=900) for t_ in np.arange(23.1,28.0,2.6)]
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); march(0,3.42,126,.20); beat(.0,3.42,126,.30,'L...L.L.L...L.LL',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9)
ff(4.24,[11,11,15,None,15,14,13,12],.12,.13); march(4.24,7.35,112,.22); put(whoosh(.34,900,7000,.5),4.52,.20); roll(4.95,5.44,.20,24); put(whoosh(.3,300,3000,.8),5.18,.30); put(s('ivan/impact'),5.46,.62,d=.8,fo=.5); put(DG,5.46,1.1); put(sub(.9),5.46,.8); hn(5.46,(0,4,8),.20,.7,1.3); ff(6.62,[15,13,11,None,18],.10,.11); put(CR(.30),5.68,.16); put(woodknock(1,170),5.99,.30); [timp(x,.40) for x in(6.70,7.02)]; put(whoosh(.42,200,3200),7.22,.34)
# ================= Петербург
B=T['piter']; put(sub(.9),B,.6); put(DG,B+.02,.7); march(B,T['hats'],116,.20); gren(B+.05,T['hats']-.05,1.93,.42); ff(B+.12,[11,12,13,None,15,None,13,None,12,11,10,None,11,None,8,None],.085,.13); timp(B+.02,.5); put(s('ivan/hooves'),B+.9,.12,d=1.3,fo=.4,lp=2500)
B=T['hats']; W('hats',.22); X=B+.78; put(whoosh(.28,400,4200,.85),X-.26,.40); pat(X,.9,230); put(drum(230,120,.18,24,.8),X,.8); put(boing(300,.34),X+.02,.16); put(whoosh(.5,500,3500,.4),X+.05,.18,pan=.4); put(breath(.28,700,3600),X+.06,.26); sstep(.5,B+.12); sstep(.5,B+.40); put(crunch(.25,400,4000),B+1.42,.32,pan=.4); ff(B+.95,[13,12,11,10],.08,.11)
B=T['waltz']; [put(harps(f,.9),B+x,g,fo=.2) for x,f,g in((0,146.8,.30),(.17,349.2,.16),(.17,440,.14),(.34,349.2,.16),(.34,440,.14),(.51,110,.30),(.62,349.2,.14),(.62,392,.14))]; ff(B+.0,[15,16,15,13],.07,.16,2,1.0); put(whoosh(.6,500,3000),B+.05,.12); X=B+.72; put(woodknock(1,95),X,.9); put(DG,X,.9); put(sub(.7),X,.6); put(sting(.8,(146.8,155.6,207,311)),X+.01,.20); put(CR(.25),X+.02,.24); put(slide(700,180,.5),X+.05,.08); [put(gulp(260),X+.42,.15,pan=p) for p in(-.4,.4)]
B=T['ten']; [(put(tick(900,.05),B+.20+.20*i,.42,pan=(-.5,.4,-.2,.5,0,-.4,.3)[i]),put(woodknock(1,330-24*i),B+.20+.20*i,.30,pan=(-.5,.4,-.2,.5,0,-.4,.3)[i]),put(glass(DM[18-2*i]*2,.5),B+.20+.20*i,.08),put(breath(.14,900,4000),B+.21+.20*i,.12)) for i in range(7)]; [put(bell(392,1.8),B+.05+.62*i,.13) for i in range(3)]; sstep(.4,B+.30); put(sq(620,.12),B+1.50,.10); put(whoosh(.2,500,3500),B+1.44,.12)
# ================= деньги за пазухой, Сибирь
B=T['cash']; W('cash',.18); pap(B+.25,.24,.4,.2); [(pat(B+x,.42,280),put(CR(.16),B+x,.22)) for x in(1.2,1.5)]; coin(B+1.22,.10); coin(B+1.52,.10); pz(B+.1,[8,None,7,None,5,None,4,None],.12,.16); put(whisp(.5,11),B+.55,.06,pan=.4)
B=T['siber']; X=18.71; [sstep(.42,B+.06+.30*i,-.1) for i in range(3)]; march(B,B+.85,116,.14); put(s('ivan/hooves'),X-.95,.50,d=2.0,fi=.5,fo=.8); sleigh(X-.8,1.9,.13); put(whoosh(1.1,150,3200,.62),X-.72,.62); put(s('q/cart'),X-.4,.18,d=1.1,fi=.2,fo=.5); put(sub(.7),X,.6); put(breath(.3,700,3600),X+.12,.22); put(whoosh(.5,500,2500,.4),X+.25,.12); put(crunch(.22,400,4200),X+.98,.46); put(step(600,.12),X+.98,.5); put(boing(230,.24),X+1.0,.07); wah(X+.55,.05,196)
B=T['signq']; put(DG,B,.7); put(sting(1.2,(73.4,77.8,110,155.6)),B+.02,.20,fi=.06); put(s('pet/heart'),B+.1,.42,d=1.1,fo=.2); put(sq(480,.16),B+.42,.07); timp(B+.02,.5,55)
[stamp(x,g) for x,g in((21.37,.85),(21.94,1.10))]; roll(21.55,21.92,.16,26); hn(21.95,(0,3,4,8),.20,.9,1.3); put(CR(.4),B+1.25,.10)
# ================= писарь ночью
B=T['you']; quil(B+.10,1.35,.24,5); hc(B+.05,[4,6,8,11,8,6,7,5],.11,.19); put(sq(700,.10),B+.95,.05); put(s('my/creak'),B+.5,.10,d=.5,rate=1.5,fo=.2)
B=T['stack']; put(bell(196,2.2,1.4),B+.04,.16); [put(step(1300,.09),B+.10+.24*i,.42,pan=.3) for i in range(3)]; X=B+.86; put(whoosh(.3,300,2600,.9),X-.28,.32); put(s('ivan/impact'),X,.50,d=.6,fo=.4,lp=2200); put(woodknock(1,85),X,.95); put(sub(.6),X,.7); put(CR(.5),X+.02,.30); [put(CR(.12),X+.18+.13*i,.12,pan=rg.uniform(-.4,.4)) for i in range(4)]; [put(clink(2100+400*i,.2),X+.03+.05*i,.07) for i in range(3)]; put(breath(.5,300,1400),X+.45,.20); put(gulp(210),X+1.0,.14)
B=T['sleep']; kbox(B+.05,.09,.22,6,.94); snore(B+.30,.20); [put(tick(1200,.04),B+.1+.40*i,.12,pan=.4) for i in range(4)]; put(slide(360,150,.9),B+.25,.05); put(s('my/creak'),B+.75,.08,d=.4,rate=.8,fo=.2)
B=T['bump']; quil(B+.02,.42,.20,8); X=B+.60; pat(X-.06,.9,170); put(splat(),X,.90); put(drip(420,.4),X+.01,.34); put(DG,X,.8); put(sub(.6),X,.6); [put(drip(700+350*rg.random(),.2),X+.10+.06*i,.16*(1-.1*i),pan=rg.uniform(-.5,.5)) for i in range(6)]; put(boing(210,.5),X+.03,.12); put(breath(.24,900,4200),X+.18,.24)
# ================= рисованная вставка: буквы
B=T['mist']; pap(B-.04,.28,.3); quil(B+.10,1.15,.16,4); [put(pop(420+34*i),B+.14+.075*i,.13,pan=-.4+.08*i) for i in range(11)]; [put(pop(330+90*i),B+1.06+.10*i,.20) for i in range(2)]; [put(slide(520-60*i,430-60*i,.14),B+1.58+.15*i,.05,pan=.4) for i in range(3)]; put(slide(300,900,.20),B+2.10,.14); put(slide(900,360,.18),B+2.28,.14); put(boing(420,.24),B+2.44,.20); put(whoosh(.24,500,4500,.7),B+2.28,.18); put(splat(),B+2.56,.60); put(drip(500,.3),B+2.56,.26); pat(B+2.60,.5,200)
X=B+2.86; put(DG,X,.9); put(sub(.7),X,.6); put(s('ivan/impact'),X,.32,d=.5,fo=.3,lp=1800); [(put(pop(260+80*i),B+3.12+.05*i,.24)) for i in range(4)]; [put(woodknock(1,240),B+3.16+.115*i,.24,pan=.12*(-1)**i) for i in range(4)]; put(whoosh(.22,500,2500),B+3.20,.14); pat(B+3.40,.6,240); put(whoosh(.18,900,6500,.7),B+3.56,.28); put(tick(1400,.05),B+3.74,.4); ding(B+3.74,.22,2349); kije(X+.02,.105,.115); march(X,B+4.45,130,.14)
# ================= такого человека нет
B=T['hook']; put(s('rob/wind'),B,.26,d=1.5,fi=.1,fo=.4); put(s('my/creak'),B+.15,.22,d=.9,rate=.8,fo=.3); put(choir(1.3,(146.8,155.6,220)),B+.05,.10); put(s('pet/heart'),B+.30,.30,d=1.0,rate=.9,fo=.2); kbox(B+.62,.06,.22,4,.94)
B=T['sign']; put(whoosh(.24,300,3000,.8),B-.12,.20); quil(B+.12,1.02,.34,9); put(whoosh(.24,900,6000,.5),B+1.02,.18); ding(B+1.16,.16,1568); timp(B+1.16,.42); hn(B+1.17,(4,8,12),.09,.4)
B=T['dare']; [(pap(B+x-.10,.26,.34),put(gulp(230+30*i),B+x+.22,.20,pan=(-.3,.3)[i])) for i,x in enumerate((.78,1.44))]; put(whisp(1.1,21),B+.10,.05,pan=-.4); put(whisp(.9,22),B+.9,.05,pan=.4); [put(tick(1100,.05),B+.1+.5*i,.16) for i in range(5)]; tb(B+.05,[4,None,3,None,2],.12,.4); [put(sq(700,.09),B+x,.06) for x in(.62,1.28,1.95)]
# ================= караул, ссылка
B=T['guard']; gren(B+.05,B+.56,3.0,.55); X=B+.62; put(whoosh(.2,900,6000,.8),X-.16,.30); put(woodknock(1,260),X,.60); put(clang(.25),X,.12); kije(B+.75,.09,.115,n=8); march(B+.70,B+1.9,130,.12); put(breath(.4,500,2400),B+1.35,.12); put(s('rob/wind'),B+1.0,.18,d=1.1,fi=.3,fo=.4)
B=T['none']; put(whoosh(.2,300,3500,.8),B-.02,.36); put(boing(360,.2),B+.12,.14); put(DG,B+.12,.8); X=B+.50; put(growl(.7,74),X,.24,lp=2600); hn(X,(0,1,4),.20,.6,1.4); put(sub(.6),X,.6); [put(woodknock(1,110),X+.10+.14*i,.40) for i in range(4)]; roll(X,B+1.12,.16,24,.4)
B=T['exile']; put(s('my/creak'),B+.12,.42,d=.65,rate=.95,fo=.1); put(drag(.6,1500),B+.12,.24); put(woodknock(1,130),B+.74,.60); put(clang(.3),B+.74,.12); put(crow(.34,480),B+.92,.17,pan=.5); put(crow(.26,520),B+1.24,.11,pan=.4); put(s('rob/wind'),B+.05,.34,d=1.8,fi=.2,fo=.5); timp(B+.02,.5); timp(B+1.02,.42,55); put(whoosh(.5,300,3000),B+.15,.16)
B=T['escort']; snowsteps(B+.05,T['tracks'],2.9,.46,-.18); snowsteps(B+.07,T['tracks'],2.9,.46,.18); march(B,T['tracks'],87,.12,'X...x.x.X...x...'); ff(B+.12,KJ[:7],.055,.27,2,.95,2600); put(crow(.3,470),B+1.95,.12,pan=-.5)
B=T['tracks']; [(put(crunch(.20,350,4200),B+.10+i/2.9,.50,pan=(-.3,.3)[i%2]),put(crunch(.20,300,3600),B+.10+i/2.9+.09,.44,pan=0)) for i in range(8)]; X=48.17; put(choir(1.5,(146.8,155.6,220)),X-.05,.13,fo=.5); put(DG,X,.55); put(sting(1.2,(92,98,138,196)),X,.14,fi=.1); put(s('pet/heart'),X,.34,d=1.4,fo=.3); [put(glass(DM[n]*2,1.4),X+.10+.34*i,.09) for i,n in enumerate((8,11,10))]
# ================= прощён, карьера
B=T['pardon']; put(s('ky/crowd'),B,.26,d=1.4,fi=.05,fo=.3); [put(whoosh(.34,500,3800,.4),B+.05+.18*i,.16,pan=(-.4,.4)[i%2]) for i in range(5)]; put(s('ivan/hooves'),B,.32,d=1.4,fo=.3); sleigh(B,1.4,.11); ff(B+.04,[11,13,15,None,15,16,15,None,18],.11,.13); march(B,B+1.38,138,.20); hn(B+.03,(8,12,16),.12,.5)
B=T['ranks']; pap(B-.04,.26,.28)
for i,(a,c,g) in enumerate(((.14,(4,8,12),.13),(1.28,(4,8,12,15),.17),(2.44,(4,8,11,12,16,20),.22))):
    X=B+a+.22; put(slide(260+90*i,640+160*i,.26),B+a-.06,.12); put(whoosh(.28,400,4500,.6),B+a-.06,.24); pat(X,.8,190); put(woodknock(1,120),X,.6); put(DG,X,.55+.2*i); put(sub(.6),X,.4+.15*i); hn(X+.01,c,g,.55+.35*i,1.2+.1*i); ding(X+.02,.10+.05*i,(1568,1976,2349)[i]); [put(clink(2800+300*j,.2),X+.05+.05*j,.06) for j in range(1+2*i)]
[put(pop(500+60*(i%5)),B+.45+.155*i,.08,pan=rg.uniform(-.6,.6)) for i in range(21)]; put(s('ky/crowd'),B+.40,.14,d=1.0,fo=.2); put(s('ky/crowd'),B+1.5,.20,a=.5,d=1.2,fo=.2); put(s('ky/crowd'),B+2.62,.34,d=1.2,fo=.3); march(B+.02,T['pay'],138,.16); ff(B+.42,[11,12,13,15,None,None],.09,.12); ff(B+1.56,[13,15,16,18,None],.09,.12); ff(B+2.70,[18,17,18,None,18,18,18],.12,.115)
B=T['pay']; [coin(B+.12+.055*i,.20*(.7+.6*rg.random()),rg.uniform(-.5,.5)) for i in range(26)]; put(s('pet/coins'),B+.10,.34,d=1.5,fo=.4); X=55.95; put(drag(.5,2400),X,.36); [coin(X+.06*i,.13) for i in range(8)]; put(breath(.3,500,2400),B+1.35,.14); hc(B+.05,[11,12,13,15,16,15,18,None,18],.12,.17); put(sq(900,.12),B+1.75,.07); [put(gulp(260),B+2.2,.12) for _ in(0,)]
# ================= император хочет видеть, «умер»
B=T['want']; [(put(woodknock(1,105),B+.10+.34*i,.52*(.45+.18*i)),put(step(1500,.1),B+.10+.34*i,.36*(.5+.15*i)),put(woodknock(1,340),B+.24+.34*i,.30*(.5+.15*i)),put(woodknock(1,105),B+.22+.34*i,.10,lp=900,pan=.5)) for i in range(4)]; put(s('pet/heart'),B+.05,.36,d=1.2,fo=.1); put(riser(1.2),B+.10,.14); X=B+1.30; put(whoosh(.24,300,4000,.85),X-.20,.36); put(DG,X,1.0); put(s('ivan/impact'),X,.32,d=.6,fo=.4); put(sting(.9,(73.4,77.8,110,155.6)),X,.17); hn(X,(0,3,4),.14,.6,1.3); put(gulp(230),X+.52,.24)
B=T['died']; put(breath(.4,600,2600),B+.02,.16); [put(tick(1100,.05),B+.14+.44*i,.18,pan=.4) for i in range(3)]; quil(61.02,.52,.36,2); X=61.54; put(tick(700,.06),X,.40); put(DG,X,.8); put(sub(.7,80,34),X,.6); put(bell(147,2.4,1.5),X+.03,.24); put(pap and whoosh(.2,900,6000),X+.10,.14)
B=T['coffin']; put(s('my/creak'),B-.04,.34,d=.9,rate=.7,fo=.3); put(choir(1.4,(110,130.8,164.8)),B+.05,.11); put(whoosh(.9,120,1500,.5),B+.1,.20); put(woodknock(1,75),B+.62,.44); put(woodknock(1,75),B+.80,.14,lp=600,pan=.4); put(bell(196,2.0,1.6),B+.05,.12)
B=T['carry']; [timp(B+.05+.52*i,.44,(73.4,55)[i%2]) for i in range(6)]; snowsteps(B+.05,B+3.1,1.93,.50,-.22); snowsteps(B+.10,B+3.1,1.93,.50,.22); march(B,B+3.1,58,.12,'X..xX...X..xXxxx'); ff(B+.12,[8,None,7,None,6,5,4,None],.045,.26,2,1.0,2200); put(s('my/creak'),B+.9,.14,d=.6,rate=.7,fo=.2); X=65.00; put(s('my/creak'),X,.42,d=.6,rate=.6,fo=.2); put(sub(.6,70,34),X,.6); [put(breath(.4,250,1500),X+.02+.06*i,.20,pan=(-.4,.3,0)[i]) for i in range(3)]; [put(crunch(.3,250,3600),X+.04+.05*i,.36) for i in range(3)]; put(slide(260,120,.5),X,.08); [(put(woodknock(1,118),65.94+x,.85),put(sub(.25,90,45),65.94+x,.36),put(woodknock(1,118),65.94+x+.14,.12,lp=700,pan=.4)) for x in(0,.18,.36)]
# ================= скрипит перо
B=T['count']; [coin(B+.08+i/2.1,.30,.15) for i in range(4)]; [put(clink(2500,.18),B+.12+i/2.1,.12,pan=-.2) for i in range(4)]; hc(B+.05,[4,8,11,8,5,8,12,8],.11,.19); kbox(B+.10,.05,.30,5); put(sq(820,.1),B+1.2,.05)
B=T['hear']; X=B+.18; coin(X-.02,.26); put(tone(1.1,2300),X+.05,.012,fi=.1,fo=.2); put(s('pet/heart'),X+.10,.44,d=.95,fo=.1); put(breath(.26,800,3800),X+.10,.28); put(DG,X,.45); quil(B+.62,.62,.10,6); [put(sq(560,.12),B+.45,.08)]
B=T['quillw']; quil(B+.02,1.48,.44,3); put(scratch(1.4,13),B+.05,.10,pan=.5,lp=3500); put(sting(1.5,(73.4,77.8,116.5,155.6)),B+.10,.17,fi=.3); put(choir(1.5,(146.8,155.6,207.7)),B+.05,.08); kbox(B+.10,.07,.33,5,.94); put(s('rob/wind'),B,.18,d=1.5,fi=.2,fo=.4)
B=T['line']; put(whoosh(.3,300,3000,.7),B-.10,.18); pap(B+.10,.26,.4,.3); put(s('pet/heart'),B+.05,.38,d=1.7,rate=1.1,fo=.1); put(breath(.4,500,2600),B+.50,.20); put(breath(.35,600,3000),B+1.15,.22); put(riser(1.6),B+.18,.14); X=72.80; put(whoosh(.24,300,3500,.8),X-.16,.30); put(DG,X,.8); put(sting(1.2,(92,98,138,196)),X,.20); put(sub(.7),X,.5); teeth(X+.35,.8,.07)
B=T['alive']; quil(74.34,1.40,.40,7); [put(pluck(CM[c]*2,.6,.12),B+.18+.24*i,.10,fo=.3) for i,c in enumerate((4,5,4,3,2,1))]; kbox(B+.20,.09,.24,7,.94); put(s('pet/heart'),B+.1,.26,d=1.7,fo=.1)
B=T['dead1']; quil(76.33,.34,.42,4); quil(77.10,.36,.48,2); put(riser(.8),76.28,.16); X=77.48; put(s('ivan/impact'),X,.60,d=.8,fo=.5); put(DG,X,1.1); put(sub(1.1,110,30),X,.9); put(splat(),X,.5); put(bell(110,2.6,1.2),X,.32); put(sting(1.0,(65.4,69.3,98,138.6)),X,.26); [put(drip(520+240*rg.random(),.24),X+.12+.07*i,.12,pan=rg.uniform(-.4,.4)) for i in range(4)]
B=T['sig']; stamp(B+.06,.75); put(sq(260,.3),B+.22,.10); put(whoosh(.3,600,4200,.4),B+.34,.24); put(CR(.3),B+.30,.14); timp(B+.92,.46,55); kije(B+.75,.05,.17,n=8,oct=2,lp=2200); put(s('pet/heart'),B+1.0,.36,d=1.0,fo=.1); put(breath(.4,700,3200),B+1.35,.26)
# ================= «я живой!»
B=T['yell']; put(whoosh(.26,300,4000,.8),B-.12,.30); [put(step(1600,.09),B+.06+.16*i,.40) for i in range(3)]; X=80.95; put(breath(.3,800,4000),X-.28,.30); echo(whoosh(.55,500,3200,.3),X,.26,4,.19,.5); put(s('ivan/impact'),X,.26,d=.7,fo=.5,lp=1200); put(sub(.7),X,.5); put(tone(.9,1900),X+.55,.010,fi=.2,fo=.2); [put(tick(1100,.05),B+1.42+.25*i,.22) for i in range(2)]
B=T['readp']; pap(B+.02,.30,.45,.1); put(CR(.3),B+.75,.16); [put(tick(1100,.05),B+.20+.42*i,.24,pan=.4) for i in range(4)]; tb(B+.05,[4,None,3,None],.12,.44,.4); put(breath(.35,400,1700),B+1.05,.16); put(s('pet/heart'),B+.1,.30,d=1.6,fo=.1)
B=T['look']; X=B+.16; [put(sq(640,.12),X,.12)]; put(DG,X,.8); put(sub(.7,70,32),X,.6); put(sting(1.2,(73.4,77.8,110,155.6)),X+.02,.18,fi=.08); put(s('pet/heart'),B+.40,.48,d=1.1,fo=.1); put(tone(1.2,2100),X+.1,.010,fo=.3)
B=T['noarg']; [(put(whoosh(.36,400,3200,.6),B+.10+.10*i,.26,pan=(-.4,0,.4)[i]),pat(B+.50+.09*i,.34,250)) for i in range(3)]; timp(B+.06,.5,55); timp(B+.72,.5,73.4); roll(B+.66,B+1.22,.12,22,.3); put(bell(147,2.0,1.6),B+.70,.20)
# ================= внутри гроба
B=T['ready']; put(breath(.42,500,2600),B+.05,.30); put(breath(.40,500,2600),B+.62,.30); X0,X1=87.30,88.02; put(grind(.72),X0,.62,fi=.05,fo=.05); put(drag(.72,1500),X0,.36); put(s('my/creak'),X0,.28,d=.7,rate=.7,fo=.1); put(sub(.9,90,30),X1,.9); put(woodknock(1,70),X1,1.0); put(DG,X1,.9); [nail(x,g) for x,g in((88.32,.9),(88.62,1.0),(88.92,1.12))]; put(s('pet/heart'),B+.20,.44,d=2.2,rate=1.25,fo=.1); [put(breath(.20,700,3400),88.10+.24*i,.26) for i in range(4)]
# ================= весна 1801
B=T['spring']; [snowsteps(B+.04+.05*k,T['bedr'],2.5,.28,p) for k,p in enumerate((-.35,0,.35))]; [put(crow(d,f),B+x,g,pan=p) for x,d,f,g,p in((.10,.32,480,.24,-.5),(.42,.26,540,.20,-.2),(.80,.34,460,.22,.4),(1.18,.24,560,.16,.6))]; [put(whoosh(.18,300,1500),B+.05+.13*i,.12,pan=-.6+.12*i) for i in range(9)]; put(bell(98,2.6,1.1),B+.03,.30); put(sting(1.5,(73.4,87.3,110,130.8)),B+.05,.14,fi=.2); [put(clang(.18),B+.6+.4*i,.05,pan=.4) for i in range(2)]
B=T['bedr']; put(s('my/creak'),B+.10,.50,d=.8,rate=.65,fo=.1); put(whoosh(.8,120,1500,.5),B+.10,.24); put(s('pet/heart'),B+.05,.50,d=1.5,rate=1.2,fo=.05); [put(step(1300,.1),B+.30+.22*i,.38,pan=-.3+.15*i) for i in range(4)]; X=B+1.05; put(clang(.4),X,.24); put(woodknock(1,300),X,.40); [put(clink(1500+180*i,.2),X+.10+.09*i,.10*.8**i) for i in range(4)]; put(breath(.22,900,4200),X+.06,.30); put(sub(.6,80,30),X+.10,.7); put(riser(.9),B+.60,.20)
B=T['udar']; quil(92.72,.72,.38,6); quil(93.88,.40,.44,2); X=94.30; put(DG,X,1.0); put(sub(.9,100,30),X,.8); put(tick(600,.08),X,.4); put(bell(110,2.2,1.4),X,.28); hc(B+.05,[4,None,6,None,5,None,3,None],.09,.18); put(whoosh(.2,900,6000),X+.12,.12)
B=T['nobdy']; [(pap(B+x-.10,.28,.34),put(gulp(230+30*i),B+x+.20,.18,pan=(-.3,.3)[i])) for i,x in enumerate((.44,.98))]; tb(B+.05,[4,None,3,None,2,None],.11,.28,.24); put(whisp(.7,31),B+.05,.05,pan=-.4); X=B+1.25; [put(sq(600,.1),X,.07)]; put(choir(.9,(146.8,155.6,220)),B+.98,.08); [put(glass(DM[n]*2,1.0),B+1.02+.20*i,.08) for i,n in enumerate((8,11,12,13))]
# ================= финал без слов
B=T['last']; quil(B-.05,1.10,.42,3); kbox(B+.04,.11,.31,9,.94); put(s('pet/heart'),B+.60,.42,d=2.2,rate=.9,fo=.2); put(sting(1.5,(73.4,77.8,116.5,155.6)),B+1.08,.20,fi=.15); put(DG,B+1.08,.6); put(CR(.2),B+1.10,.12); put(s('my/creak'),B+1.15,.22,d=.6,rate=.8,fo=.2); put(whoosh(.4,300,2400,.6),B+1.80,.18)
t_=tt(.62); put(bandn(.62,3200,9500)*(np.minimum(1,t_*18)*np.minimum(1,(.62-t_)*5))[:,None],B+2.26,.36)            # «тсс»
put(breath(.26,300,2200),B+2.86,.50); put(powerdown(.5),B+2.95,.26); put(sub(.8,70,26),B+2.95,.8); quil(B+3.24,.38,.46,2)
fx[int((END-.04)*SR):]*=np.exp(-np.arange(N-int((END-.04)*SR))/SR*120)[:,None]; bed[int((END-.05)*SR):]*=0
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
