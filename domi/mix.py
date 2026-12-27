# mix.py — сведение серии 23: голос + тема улыбки (кифара), медь, барабаны, муха, счётчик шансов, обратный отсчёт, стук, засов, серебро -> mix.wav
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
# ================= Наполеон: море, пушка, ставни, нож, крышки гробов, тема шляпы, тема императора
def cannon(t0,g=1,p=0): put(bandn(1.6,45,1100)*(np.exp(-tt(1.6)*7)+.18*np.exp(-tt(1.6)*2.2))[:,None],t0,g,pan=p); put(sub(1.4,130,26),t0,g*1.1); put(bandn(.12,900,8000)*np.exp(-tt(.12)*45)[:,None],t0,g*.8,pan=p); [put(bandn(.9,60,600)*np.exp(-tt(.9)*5)[:,None],t0+.24*k,g*.34*.6**k,pan=(-.5,.5)[k%2]) for k in(1,2,3)]
def sea(a,b,g=.2,lp=2600,r=.42):   # волны: шум дышит
    d=b-a; t=tt(d); put(bandn(d,90,1100)*(.45+.55*np.sin(2*np.pi*r*t+.6)**2)[:,None]+bandn(d,1200,6500)*(.10+.55*np.maximum(0,np.sin(2*np.pi*r*t+.1))**3)[:,None]*.6,a,g,lp=lp,fi=min(.3,d/3),fo=min(.4,d/3),bus=bed)
def crash(t0,g=.6,d=1.4): t=tt(d); put(bandn(d,120,5200)*(np.minimum(1,t*9)*np.exp(-t*2.6))[:,None],t0,g); put(bandn(d,2500,9000)*(np.minimum(1,t*4)*np.exp(-t*3.2))[:,None],t0+.10,g*.5); put(sub(.9,70,30),t0+.04,g*.7)
def shut(t0,g=1): put(woodknock(1,140),t0,g); put(woodknock(1,190),t0+.025,g*.7); put(bandn(.18,300,4200)*np.exp(-tt(.18)*30)[:,None],t0,g*.7); put(sub(.45,105,45),t0,g*.6); put(woodknock(1,140),t0+.12,g*.16,lp=900,pan=.4)
def lid(t0,kind,g=1):   # жесть / красное дерево / свинец
    if kind=='tin': put(clang(.7),t0,g*.55); put(bandn(.3,700,6000)*np.exp(-tt(.3)*22)[:,None],t0,g*.5); put(woodknock(1,320),t0,g*.4)
    elif kind=='lead': put(woodknock(1,62),t0,g*1.1); put(sub(.9,90,28),t0,g*1.1); put(bell(92,1.2,3.2),t0,g*.30); put(bandn(.3,80,900)*np.exp(-tt(.3)*16)[:,None],t0,g*.8)
    else: put(woodknock(1,112),t0,g); put(woodknock(1,168),t0+.012,g*.6); put(sub(.6,100,38),t0,g*.8); put(bandn(.2,200,3600)*np.exp(-tt(.2)*26)[:,None],t0,g*.6)
def carve(t0,d,g=.3): put(scratch(d,8),t0,g,lp=3800); put(bandn(d,250,1500)*(np.abs(np.sin(2*np.pi*4.1*tt(d)))**1.4)[:,None],t0,g*.9); [put(tick(900+500*rg.random(),.03),t0+x,g*.7) for x in np.arange(.1,d,.21)]
def bootrun(t0,t1,r=6.4,g=.4): runsteps(t0,t1,r,g,0,.25,1000); [put(clink(1900+400*rg.random(),.12),x,g*.12,pan=.3) for x in np.arange(t0+.08,t1,1/r)]
def dogs_(t0,g=.4,p=0,rate=1): put(s('my/dog'),t0,g,rate=rate,d=.9,fo=.2,pan=p)
def alarm(t0,n,g=.3,r=4.2): [put(bell(690,1.1,4.0),t0+i/r,g*(1-.03*i),pan=(-.15,.15)[i%2]) for i in range(n)]
SH=[8,None,9,8,7,None,5,4]          # тема шляпы: одна и та же фраза каждый день
def hatm(t0,g=.13,dt=.17,n=None): 
    for i,k in enumerate(SH[:n]):
        if k is not None: put(pluck(DM[k]*2,.5,.15),t0+i*dt,g*(1+.06*rg.normal()),pan=(-.2,.2)[i%2],fo=.2); put(pluck(DM[max(0,k-4)],.6,.10),t0+i*dt,g*.6,fo=.25)
def emp(t0,g=.18,dt=.16,br=1.2):   # тема императора: четыре ноты меди
    for i,(c,l) in enumerate((((0,4,8),.9),((3,8),.9),((4,8,11),.9),((0,4,8,12),3.2))): hn(t0+i*dt,c,g*(1+.15*(i==3)),dt*l,br)
brit=lambda t0,g=.09,dt=.115,n=None: ff(t0,[11,13,12,14,13,None,11,8,9,11,10,12,11][:n],g,dt)     # английская флейта
# ================= Рим: тема улыбки, счётчик, отсчёт, муха, плита, двери зеркального зала
import post as PO
HV,EV,HS,CH=PO.HV,PO.EV,PO.HS,PO.CH
SMN=(0,4,7,12,9,7,4,11,12)   # тема улыбки: ласковый мажор (ре), играет всякий раз, когда он добрый
def smile_(t0,g=.13,dt=.15,n=None,rate=1,oct=2,gl=.45,bad=0):   # bad — фальшивит
    for i,k in enumerate(SMN[:n]): f=146.83*oct*rate*2**((k-(bad if i%3==2 else 0))/12); put(pluck(f,1.1,.12),t0+i*dt,g*(1+.06*rg.normal()),pan=(-.2,.2)[i%2],fo=.4); gl and put(glass(f*2,1.0),t0+i*dt,g*gl,pan=(.25,-.25)[i%2])
def cnt(t0,dv,g=.16):   # счётчик бежит
    n=max(3,min(13,int(abs(dv)/5)+2)); d=.40 if abs(dv)>30 else .25
    for i in range(n): f=(1500-70*i) if dv<0 else (1000+110*i); put(tick(f,.035),t0+d*i/n,g*(.6+.4*i/n),hp=700)
    if dv<0: put(st(np.sin(2*np.pi*np.cumsum(330*np.exp(-tt(.34)*3.2))/SR)*np.exp(-tt(.34)*7)),t0+d-.03,g*1.5); abs(dv)>25 and put(sub(.5,90,38),t0+d-.03,g*2.6)
    else: ding(t0+d-.02,g*.95,1760 if dv>40 else 1396)
def clock(t0,g=.5,hi=0): put(tick(1900 if hi else 1300,.06),t0,g); put(woodknock(1,560 if hi else 430),t0,g*.7); put(tick(900,.05),t0+.10,g*.35,pan=.3)
def bang(t0,g=1,f=84,p=0): put(woodknock(1,f),t0,g*1.1,pan=p); put(woodknock(1,f*1.7),t0+.006,g*.6,pan=p); put(drum(150,60,.4,11,.5),t0,g*.9); put(sub(.5,95,36),t0,g*.8); put(bandn(.25,250,3000)*np.exp(-tt(.25)*24)[:,None],t0,g*.5); put(woodknock(1,f),t0+.13,g*.18,lp=900,pan=.4)
def slam(t0,g=1): put(s('ivan/impact'),t0,.60*g,d=.9,fo=.6); put(DG,t0,1.05*g); put(sub(1.1,120,28),t0,.95*g)
def onefly(d,f=205,seed=1,dop=0): t=tt(d); u=t/d; fr=f*(1+.05*np.sin(2*np.pi*3.1*t+seed)+.03*np.sin(2*np.pi*11*t)+dop*(u-.5)); ph=np.cumsum(fr)/SR; x=(2*(ph%1)-1)*.6+.5*np.sin(4*np.pi*ph)+.3*np.sin(8*np.pi*ph); p=.7*np.sin(2*np.pi*.9*t+seed); a=.65+.35*np.sin(2*np.pi*1.7*t+seed*2); x=x*a; return np.stack([x*(1-p)*.5,x*(1+p)*.5],1).astype(np.float32)
def shing(t0,g=.4): t=tt(1.3); x=sum(np.sin(2*np.pi*f*t*(1+.004*np.exp(-t*5)))*np.exp(-t*(2.6+i*.9)) for i,f in enumerate((2093,3140,4312,5570,7030))); put(st(x*.2*np.minimum(1,t*60)),t0,g); put(bandn(.28,3000,12000)*(np.minimum(1,tt(.28)*14)*np.exp(-tt(.28)*8))[:,None],t0-.05,g*.7)
def estep(t0,g=.4,p=0,wet=1): put(woodknock(1,190),t0,g*.45,pan=p); put(step(1900,.10),t0,g*.9,pan=p); [put(step(1300,.10),t0+.11*k,g*.30*.55**k*wet,pan=(-.5,.5)[k%2],lp=1800) for k in(1,2,3)]
def sandal(t0,g=.3,p=0): put(step(1500,.09),t0,g,pan=p); put(pop(260),t0,g*.2,pan=p)
def puff(t0,g=.4): put(breath(.22,400,3400),t0,g); put(steam(.5),t0+.08,g*.10,lp=5200)
def pulse(t0,t1,bpm,g,f=73.4,ramp=.5):   # низкий струнный пульс
    q=60/bpm/2; t=t0; i=0
    while t<t1-.05: d=min(.20,q*.85); m=tt(d); x=sum(np.sin(2*np.pi*f*(1.0 if i%8<6 else 1.0595)*k*m+k)/k for k in range(1,9)); put(st(np.tanh(x*.7)*np.minimum(1,m*90)*np.exp(-m*9)),t,g*(1-ramp+ramp*(t-t0)/(t1-t0))*(1.25 if i%4==0 else .85),pan=(-.12,.12)[i%2],lp=1500); t+=q; i+=1
def ovo(t0,fs=(73.4,77.8,110),d=2.0,g=.10): put(choir(d,fs),t0,g,bus=bed)
HT=lambda t0,d=1.4,g=.4,r=1: put(s('pet/heart'),t0,g,d=d,rate=r,fo=.08)
# ================= фон
dr=s('my/drone'); L=len(dr); t=10.0
while t<END-1.2: put(dr,t,.085,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(tone(4.2,58),0,.06,fi=.02,fo=.2,bus=bed); [put(flame(2.2)*.5,x,.06,fi=.3,fo=.6,bus=bed,lp=1100) for x in(.1,28.0,30.0,33.4,37.6,41.4,49.6,51.4,66.6,79.3)]
[put(CR(d),x,g*.5,bus=bed) for x,d,g in((10.1,1.6,.10),(46.8,2.2,.10))]
# ================= счётчик
for i,(a,v) in enumerate(HV):
    if i and not any(abs(a-h[0])<.01 for h in HS) and a<86.5: cnt(a,v-HV[i-1][1],.15)
for h in HS: put(pop(480),h[0],.22); put(whoosh(.22,900,6000,.6),h[0]-.12,.16)
# ================= крючок
B=0; put(DG,.0,1.0); put(sub(1.1,110,30),0,.9); put(sting(1.4,(73.4,77.8,110,155.6)),.0,.15); HT(.25,1.5,.36); put(choir(1.7,(110,116.5,164.8)),.05,.12); put(flame(.6),0,.22,fo=.4)
B=T['hk2']; put(whoosh(.5,150,2400,.55),B-.26,.34); put(DG,B+.02,.7); HT(B+.05,1.1,.40,1.1); put(riser(1.05),B+.06,.20); put(whisp(1.0,3),B+.1,.05,lp=5200)
B=T['hk3']; put(flame(.5),B+.02,.30,fo=.3); put(tick(900,.05),B+.05,.4); put(s('tm/stone'),B+.05,.30,d=.6,fo=.3); put(riser(.62),B+.14,.26); slam(EV['slab'],1.0); hn(EV['slab'],(0,3,4,8),.20,.9,1.3); put(crumbs(.6,20),EV['slab']+.03,.26); put(whoosh(.34,300,3400,.9),T['roul']-.30,.32)
# ================= рулетка
B=T['roul']; ST_=EV['stop']; TF=EV['flash']; put(s('ivan/spin'),B,.46,a=1.0,d=ST_-B+.25,fo=.4); march(B,ST_,132,.20); beat(B,ST_,132,.32,'L...L.L.L...L.LL',.35,.5); put(s('ivan/impact'),ST_,.72,d=.6,fo=.5); [put(buzz(.05),x,.28,fo=.02) for x in(ST_+.06,ST_+.13,ST_+.20,ST_+.27)]; put(riser(.5),ST_-.02,.30); put(s('my/boom'),TF-.55,.75); put(sub(1.2,120,32),TF,.8); put(DG,TF+.02,.9)
stamp(7.02+.02,.45); stamp(7.26,.70); hn(7.26,(0,4,8),.20,.8,1.4); [timp(x,.36) for x in(7.72,8.04,8.36,8.68)]; put(slide(300,470,.4),7.98,.05); smile_(7.86,.17,.155); put(clink(3100,.3),8.40,.14); put(sting(1.3,(73.4,77.8,110,155.6)),8.90,.17,fi=.05); put(DG,8.95,.8); HT(9.05,.9,.34); put(whoosh(.42,200,3200),9.80,.36)
# ================= Рим, муха, зеркала
B=T['rome']; put(sub(1.0),B,.6); put(DG,B+.02,.7); hn(B+.03,(0,4,8,12),.17,.9,1.2); put(roarx:=bandn(1.0,250,1600)*np.sin(np.linspace(0,np.pi,int(1.0*SR)))[:,None],B,.10); timp(B+.02,.5); put(s('mu/gulls'),B+.05,.16,d=.8,fo=.3); darb(B+.1,T['mos']-.02,112,.26,'D..KT.D.D.TKT..K')
B=T['fly']; put(onefly(T['fly2']-B+.05,200,2),B-.12,.34,fi=.1,fo=.05); [put(tick(700,.04),B+.15+.25*i,.12) for i in range(4)]; put(sq(520,.12),B+.55,.06)
B=T['fly2']; put(whoosh(.2,500,5000,.7),B-.14,.26); put(onefly(EV['strike']-B,150,5,.35),B,.62,fi=.02,fo=.01); put(tone(EV['strike']-B,72),B,.12,fo=.02); put(riser(EV['strike']-B),B,.28); X=EV['strike']; put(whoosh(.18,700,8000,.92),X-.17,.46); put(woodknock(1,300),X,.9); put(tick(2400,.05),X,.6); put(splat(),X+.01,.30,d=.16,fo=.1); put(sub(.6,110,34),X,.8); put(clink(2300,.4),X+.03,.20); [put(tick(3400-120*i,.03),X+.06+.40*(i/16)**.8,.24*(1-.03*i),pan=rg.uniform(-.6,.6)) for i in range(17)]; put(powerdown(.5),X+.05,.22); put(shatter(.5),X+.02,.16)
B=T['mir']; put(glass(DM[11]*2,1.6),B+.02,.14); [estep(B+.12+.36*i,.34,(-.3,.3)[i%2]) for i in range(4)]; [put(glass(DM[n]*2,1.2),B+.35+.28*i,.08,pan=(-.4,.4)[i%2]) for i,n in enumerate((8,9,8,5))]
B=T['mir2']; put(whoosh(.24,500,5200,.6),B-.14,.28); put(DG,B+.03,.6); put(sting(.9,(92,98,138,196)),B+.04,.09); [put(glass(DM[n]*2,1.0),B+.10+.12*i,.10,pan=(-.5,.5)[i%2]) for i,n in enumerate((11,12,15,14))]; put(tick(1100,.05),B+.55,.24)
# ================= мозаика: обнял, угостил, казнили
B=T['mos']; tl=lambda t0,n,g,d=.3: [put(clink(2600+1800*rg.random(),.07),t0+d*rg.random(),g*(.4+.6*rg.random()),pan=rg.uniform(-.5,.5),lp=6500) for _ in range(n)]
put(whoosh(.2,900,6000,.7),B-.12,.24); tl(B-.05,16,.13,.35); smile_(B+.10,.16,.150,9); put(boing(300,.24),B+.52,.12); put(splat(),B+.55,.14,d=.14,fo=.1); [put(pop(620+90*i),B+.62+.17*i,.22,pan=(-.3,.3)[i%2]) for i in range(4)]
X=B+PO.ss(0)+0; X=PO.ph('Угостил')-.12; put(whoosh(.2,900,6000,.7),X-.12,.22); tl(X-.04,14,.12,.3); smile_(X+.05,.14,.145,9,1.122); put(clink(1900,.4),X+.40,.16); [put(crunch(.13,500,4800),X+.92+.22*i,.40) for i in range(3)]; put(ding(X+1.0,.07,2093) or tick(1500,.03),X+1.0,.1)
X=PO.ph('А утром')-.14; put(whoosh(.2,900,6000,.7),X-.12,.22); put(s('mao/chirp'),X+.05,.22,d=.9,fo=.3); smile_(X+.08,.11,.17,5,.944,2,.45,1); XD=PO.ph('А утром',1)-.62; put(whoosh(.2,250,2600,.92),XD-.18,.30); slam(XD,.70); [put(clink(1500+2600*rg.random(),.10),XD+.02+.85*rg.random()**.8,.22*(.4+.6*rg.random()),pan=rg.uniform(-.6,.6)) for _ in range(70)]; put(crumbs(.9,60),XD+.02,.55); put(bell(110,1.6,1.8),XD+.02,.24)
# ================= правило
B=T['rulebig']; put(DG,B+.02,.6); smile_(B+.10,.10,.15,6,.5,2,.3); X=PO.ph('Если он'); put(whoosh(.2,300,3000,.9),X-.18,.2); stamp(X,.35); stamp(PO.ph('Если он',1)-.44,.5); put(riser(.42),EV['run']-.44,.28); stamp(EV['run'],1.15); hn(EV['run']+.01,(0,1,4,8),.20,.6,1.4); HT(EV['run']+.1,.7,.44,1.2); put(whoosh(.36,300,3000),T['night']-.24,.24)
# ================= чёрная комната
B=T['night']; put(DG,B,.6); put(bell(98,2.4,1.2),B+.04,.26); put(s('my/dog'),B+.5,.06,d=.8,fo=.3,lp=1500,pan=-.5); [estep(B+.12+.34*i,.32,(-.15,.15)[i%2]) for i in range(5)]; put(s('my/creak'),B+.85,.36,d=1.0,rate=.75,fo=.2); put(clang(.3),B+.4,.06)
for n,(a,b,ff_) in dict(walls=((-.4),.8,84),ceil=((0),.9,76),flr=((.4),1.05,66)).items(): B=EV and {'walls':25.11,'ceil':26.07,'flr':27.01}[n]; put(whoosh(.24,250,2600,.92),B-.24,.30); bang(B,b*.85,ff_,a*.4); put(bell(ff_*1.2,1.4,2.2),B,.24); put(breath(.3,400,1700),B+.45,.14); put(sting(.8,(73.4,77.8,110)),B+.04,.07)
ovo(25.0,(73.4,77.8,110),4.6,.11); ovo(29.4,(69.3,73.4,103.8),5.4,.12)
B=T['row']; [(put(tick(1000,.04),B+.12+.28*i,.22,pan=.4-.2*i),put(flame(.35),B+.10+.28*i,.14,fo=.2)) for i in range(5)]; [put(pluck(DM[n],.9,.12),B+.12+.28*i,.12,fo=.3) for i,n in enumerate((8,7,5,4,2))]
B=T['yours']; put(whoosh(.24,300,3600,.6),B-.14,.26); HT(B+.05,.9,.46,1.05); put(riser(.8),B+.06,.24)
X=EV['name']; slam(X,.95); put(sting(1.2,(65.4,69.3,98,138.6)),X,.24); hn(X,(0,3,4,8),.18,.7,1.3); put(s('tm/stone'),X+.15,.22,d=.5,fo=.3); put(tick(1100,.05),X+.35,.35)
B=T['shad']; put(whisp(1.5,4),B+.05,.15); put(whisp(1.5,9),B+.15,.12,pan=.5); [put(step(600,.12),B+.18+.34*i,.40,pan=(-.4,.4)[i%2]) for i in range(5)]; put(sting(1.5,(73.4,77.8,103.8,155.6)),B+.1,.11,fi=.5); put(bandn(1.4,60,300)*np.linspace(0,1,int(1.4*SR))[:,None],B+.05,.30)
X=EV['beh']; put(DG,X,.95); put(breath(.6,250,1800),X+.10,.40); put(sub(.8,80,30),X,.7); put(clink(3700,.35),X+.42,.12,pan=.4); HT(X+.35,.9,.42,1.05)
B=T['food']; put(clink(1500,.5),B+.10,.22); put(woodknock(1,240),B+.10,.4); [put(splat(),B+.45+.22*i,.12,d=.12,fo=.08) for i in range(3)]; put(sq(400,.15),B+.8,.05); put(gulp(200),B+1.0,.24)
B=T['dead']; put(whoosh(.9,120,1500,.5),B-.1,.22); put(choir(1.5,(73.4,110,146.8,174.6)),B+.05,.22); put(bell(73.4,2.2,1.3),B+.3,.34); [put(pluck(DM[n],1.0,.1),B+.05+.36*i,.11,fo=.4) for i,n in enumerate((4,3,2,0))]
# ================= выбор первый
for h in CH: [(put(pop(560+160*i),x,.40),put(tick(1700,.04),x,.24),put(woodknock(1,520),x,.22)) for i,x in enumerate((h['a'],h['b']))]
B=T['ch1']; put(DG,B+.04,.6); pulse(37.80,41.36,152,.26,73.4,.6); HT(38.3,1.0,.40,1.1); HT(39.3,1.0,.46,1.25); HT(40.3,.95,.52,1.4)
for i,x in enumerate((39.14,39.89,40.64)): clock(x,.62+.08*i,i==2); put(DG,x,.60+.12*i); put(whoosh(.16,900,7000,.7),x-.12,.26); [clock(x+.25*k,.24) for k in(1,2)]
put(riser(.72),40.66,.34); put(clink(3700,.35),39.89+.32,.16,pan=.4)
B=T['eat']; ding(B+.05,.17,1568); put(whoosh(.3,300,2600,.3),B+.05,.20); put(crunch(.16,300,3800),B+.18,.60); put(splat(),B+.20,.24,d=.14,fo=.1); put(gulp(240),B+.60,.46); put(tone(.5,1700),B+.3,.008)
B=T['talks']; put(DG,B+.04,.7); put(bell(82,2.0,1.4),B+.05,.26); hn(B+.05,(0,3,8),.10,1.0,.7); put(sting(1.1,(73.4,77.8,110)),B+.05,.08); [put(tick(800,.06),B+.10+.4*i,.18) for i in range(3)]
B=T['death']; HT(B+.05,1.1,.40,.95); put(gulp(200),B+.55,.40); put(teethx:=breath(.3,500,2400),B+.9,.18); [put(pluck(DM[n],1.0,.1),B+.08+.3*i,.12,fo=.4) for i,n in enumerate((3,2,1,0))]
# ================= живы? домой
B=T['over']; bang(B+.06,.8,70); put(s('my/creak'),B+.10,.32,d=.7,rate=.8,fo=.2); put(whoosh(.8,200,3000,.7),B+.05,.24); put(choir(1.1,(146.8,185,220,293.7)),B+.12,.17,fi=.2)
B=T['alive']; put(s('ky/crowd'),B,.40,d=.9,fo=.4); ff(B+.05,[11,13,15,18],.13,.10); hn(B+.05,(8,12,15),.13,.5,1.2); [put(clink(2800+300*i,.2),B+.1+.09*i,.10) for i in range(5)]; put(pop(500),B+.03,.3)
B=T['lit']; put(whoosh(.24,250,2400,.6),B-.14,.26); [(put(step(700,.12),B+.08+.27*i,.44,pan=-.3),put(step(620,.12),B+.12+.27*i,.40,pan=.3)) for i in range(7)]; [put(s('my/creak'),B+.10+.54*i,.16,d=.32,rate=1.5,fo=.1) for i in range(3)]; put(s('my/dog'),B+1.1,.08,d=.7,fo=.3,lp=1600,pan=.5); [put(pluck(DM[n],.6,.1),B+.10+.27*i,.13,fo=.3) for i,n in enumerate((4,5,4,7,6,5,4))]
B=T['inlit']; HT(B+.02,.9,.44,1.05); put(sting(.7,(92,98,138,196)),B+.30,.12,fi=.05); put(whisp(.6,7),B+.25,.12,pan=.5); [put(step(420,.12),B+.08+.27*i,.26,lp=700) for i in range(3)]; put(CR(.2),B+.28,.14)
B=T['home']; bootr=[sandal(B+.02+.11*i,.42,(-.2,.2)[i%2]) for i in range(3)]; X=EV['door']; put(whoosh(.3,250,2800,.9),X-.28,.38); shut(X,1.15); put(DG,X,.8); put(crumbs(.4,14),X+.03,.2); put(breath(.2,700,3400),B+.15,.28)
X=EV['bolt']; put(drag(.30,2800),X-.30,.44); put(clang(.5),X,.42); put(woodknock(1,260),X,1.0); put(sub(.5,110,40),X,.7); put(tick(1500,.05),X,.5)
B=T['exh']; put(breath(.85,350,2000),B+.18,.52); smile_(B+.10,.09,.16,5); put(s('pet/heart'),B,.24,d=.9,rate=.85,fo=.3)
for a,g in((.06,.95),(.22,1.0),(.38,1.2)): bang(EV['knock']+a,g,78); put(clang(.2),EV['knock']+a,.10)
B=EV['knock']; put(sting(1.0,(65.4,69.3,98,138.6)),B+.42,.26); put(breath(.24,900,4600),B+.45,.42); HT(B+.62,.9,.50,1.3)
# ================= выбор второй
B=T['ch2']; put(DG,B+.02,.5); pulse(53.70,56.0,160,.28,73.4,.5); HT(53.75,1.1,.50,1.3); HT(54.85,1.1,.56,1.5); put(breath(.3,500,2400),B+.7,.18)
B=T['ch2b']; put(whoosh(.18,600,5000,.7),B-.12,.24); [(clock(x,.66+.1*i,i==2),put(DG,x,.55+.15*i)) for i,x in enumerate((54.98,55.34,55.70))]; put(riser(1.0),55.02,.36); put(drag(.14,2600),55.76,.40); put(clang(.3),55.90,.24); put(woodknock(1,280),55.90,.7)
B=T['sold']; ding(B+.04,.13,1396); put(s('my/creak'),B,.52,d=.6,rate=.9,fo=.2); wind(B,58.2,.24); slam(B+.24,.62); hn(B+.24,(0,3,4),.17,.9,1.1); put(clang(.4),B+.5,.10); put(flame(2.2),B+.1,.10,fi=.2,fo=.6)
B=T['hands']; put(DG,B+.02,.5); put(sting(1.0,(73.4,77.8,103.8,155.6)),B+.05,.13,fi=.4); HT(B+.05,.95,.44,1.1); put(riser(.95),B+.08,.24)
B=T['slab2']; X=PO.ph('твоя плита')+.04; put(CR(.35),X-.10,.40); put(whoosh(.4,300,3600,.5),X-.10,.40); slam(EV['slab2'],1.0); put(sting(1.1,(65.4,69.3,98,138.6)),EV['slab2'],.28); put(s('tm/stone'),EV['slab2']+.15,.20,d=.5,fo=.3)
# ================= подарок
B=T['silver']; [put(glass(DM[n]*2,1.6),B+.02+.065*i,.15,pan=(-.4,.4)[i%2]) for i,n in enumerate((8,11,13,15,18))]; put(choir(1.1,(146.8,185,220,293.7)),B+.02,.17); [ding(B+.12+.17*i,.11,2349*(1,1.122,1.26,1.5,1.68)[i]) for i in range(5)]; hn(B+.03,(8,12,15),.13,.7,1.2); put(pop(400),B+.2,.2)
B=T['gift']; darb(B,T['kind'],126,.30,'D.TKD.T.D.TKT.TK'); smile_(B+.04,.17,.115,9); smile_(B+1.12,.13,.115,5,1.122); put(pop(640),B+.12,.35); put(boing(420,.22),B+.14,.12); X=PO.ph('И посуда')-.10+.16; [(put(clink(1700+230*i,.45),X+.075*i,.34,pan=(-.4,-.4,.4,.5,.5,-.6,0,-.4)[i]),put(woodknock(1,420),X+.075*i,.16)) for i in range(8)]; put(s('ky/crowd'),B+.1,.14,d=1.4,fo=.5)
B=T['gshad']; X=PO.ph('И даже')+.60; put(DG,B+.02,.35); put(CR(.3),X-.30,.20); put(whoosh(.45,250,3400,.55),X-.14,.48); put(CR(.4),X,.34); put(clink(3700,.5),X+.30,.24,pan=.3); ding(X+.30,.12,1760); smile_(X+.22,.14,.12,8,1); put(pop(500),X+.18,.24)
B=T['kind']; smile_(B+.05,.15,.14,7,1.0,2,.7); put(breath(.4,500,2200),B+.1,.20); put(rewind(.16),T['dgrin']-.14,.22)
B=T['dgrin']; slam(B+.04,1.05); put(sting(1.0,(65.4,69.3,98,138.6)),B+.03,.32); smile_(B+.05,.12,.10,6,.5,2,.2,1); hn(B+.04,(0,1,4,8),.20,.6,1.5); put(whoosh(.2,900,7000,.8),B-.12,.3)
B=T['run2']; X=EV['run2']; put(tone(1.0,1500),B,.03,fi=.05,fo=.3); put(DG,X,1.1); put(s('ivan/impact'),X,.5,d=.7,fo=.5); put(riser(.75),B+.12,.30); HT(X+.05,.85,.60,1.5); put(whoosh(.8,120,2200,.8),B+.05,.30); put(breath(.2,900,4400),X+.02,.36)
# ================= неделя
B=T['stay']; put(DG,B,.7); put(sub(1.0,70,28),B,.6); put(tone(1.1,82),B,.09,fi=.1,fo=.3); put(tick(1000,.05),B+.45,.26); hn(B+.40,(0,4),.10,.8,.7); [put(timpx:=DG,x,.4) for x in(67.35,67.68)]
B=T['band']; [put(CR(.16),B+.03+.155*i,.36*(1+.03*i),pan=(-.3,.3)[i%2]) for i in range(5)]; put(clink(2600,.3),B+.42,.12)
B=T['week']; N_=(T['used']-B)/7; march(B,T['used'],150,.26); [(put(pluck(DM[n],.5,.15),B+N_*i,.26,fo=.2),put(DUM,B+N_*i,.55),put(tick(1500+90*i,.04),B+N_*i,.34),put(whoosh(.10,1500,8000,.6),B+N_*i-.05,.22,pan=(-.4,.4)[i%2]),sandal(B+N_*i+.03,.34)) for i,n in enumerate((4,5,7,8,9,11,12))]
B=T['used']; put(DG,B,.5); [sandal(B+.08+.27*i,.34,-.3) for i in range(3)]; put(clang(.2),B+.12,.07,pan=.3); put(breath(.5,250,1500),B+.46,.46,pan=.2); put(slide(260,170,.45),B+.46,.07,pan=.2)
# ================= звёзды, пятый час
B=T['stars']; put(whoosh(.3,900,7000,.6),B-.14,.24); [put(glass(DM[(8,9,11,12,13,14,15,16,17,18,17,16,18)[i]]*2,1.4),B+.05+.055*i,.13,pan=(-.5,.5)[i%2]) for i in range(13)]; [put(tick(2200+60*i,.03),B+.10+.066*i,.14) for i in range(11)]; put(choir(1.9,(110,130.8,164.8,220)),B+.15,.13); X=PO.ph('Звёзды',1)-1.02; put(whoosh(.5,300,5000,.8),X-.44,.34); slam(X+.08,.85); hn(X+.08,(0,1,4,8),.17,.8,1.3); put(bell(110,1.9,1.5),X+.10,.34)
X0=T['fifth']; pulse(X0,T['his']-.05,138,.30,73.4,.75); beat(T['asks'],T['his']-.05,138,.34,'L..LH.L.L..LHMHL',.25,.7)
B=X0; bell_=[(put(bell(147,1.2,2.4),B+.16+.0*i,.36)) for i in(0,)]; put(grind(.35),B,.34,fo=.1); put(DG,B+.12,.8); put(tick(1100,.06),B+.42,.45); ding(B+.36,.10,1174)
B=T['asks']; [estep(B+.06+.20*i,.40,(-.2,.2)[i%2]) for i in range(3)]; [put(drip(760+160*i,.2),B+.35+.35*i,.14,pan=.3) for i in range(3)]; put(breath(.22,600,3000),B+.9,.24); [clock(B+.25*i,.17) for i in range(6)]
B=T['sixth']; put(DG,B+.02,.45); X=PO.ph('«Шестой»',1)-.42; put(clink(3700,.6),X+.14,.34,pan=.3); ding(X+.14,.17,2349); smile_(X+.06,.12,.12,5,.75,2,.3,1); put(sting(.8,(73.4,77.8,116.5)),X-.02,.10)
B=T['relief']; put(breath(.7,300,1900),B+.16,.50); smile_(B+.15,.10,.14,6); put(splat(),B+.62,.10,d=.12,fo=.08)
# ================= входишь ты
B=T['enter']; bang(B+.10,1.15,62,-.2); bang(B+.13,.9,70,.2); put(s('my/creak'),B+.1,.30,d=.6,rate=.7,fo=.2); put(choir(1.3,(73.4,110,146.8,220)),B+.12,.26); hn(B+.12,(0,4,8),.18,1.0,1.2); [estep(B+.45+.32*i,.50) for i in range(3)]
B=T['with']; put(whoosh(.24,500,5200,.6),B-.14,.26); [estep(B+.10+.30*i,.52,(-.15,.15)[i%2]) for i in range(4)]; HT(B+.05,1.15,.46,1.2); [put(glass(DM[n],1.2),B+.10+.30*i,.10,pan=(-.4,.4)[i%2]) for i,n in enumerate((11,10,9,8))]
B=T['nameon']; put(riser(1.15),B+.04,.40); put(whoosh(1.0,150,3000,.85),B+.12,.32); HT(B+.02,1.1,.52,1.35); roll(B+.3,EV['his']-.05,.24,24); put(s('tm/stone'),B+.3,.18,d=.7,fo=.3)
X=EV['his']; slam(X,1.35); put(sting(1.3,(65.4,69.3,98,138.6)),X,.34); hn(X,(0,1,4,8,12),.24,.9,1.6); put(bell(73.4,2.4,1.1),X+.02,.46); shing(X+.05,.20)
B=T['looks']; put(tone(1.4,1900),B,.022,fi=.2,fo=.5); HT(B+.20,1.4,.62,.85); put(breath(.4,300,1700),B+.70,.24); put(sting(1.2,(92,98,138,196)),B+.45,.08,fi=.6)
B=T['smile']; put(DG,B+.02,.45); smile_(PO.ph('А ты')+.05,.19,.225,8,.75,2,.5); HT(B+.05,1.2,.34,.8); put(riser(.95),EV['smile']-.25,.26)
# ================= финал без слов
B=T['last']; slam(B+.02,.85); put(choir(.95,(73.4,77.8,110,155.6,220)),B+.02,.40,fi=.02,fo=.12); put(CR(.45),B+.06,.34); put(whoosh(.5,300,2600,.4),B+.04,.28); shing(B+.44,.62)
[(put(tick(700-70*i,.06),B+.67+.085*i,.50),put(woodknock(1,170-18*i),B+.67+.085*i,.50),put(sub(.3,90-8*i,34),B+.67+.085*i,.42)) for i in range(5)]
X=B+1.13; puff(X,.75); put(powerdown(.38),X,.24); smile_(B+.10,.12,.115,9,.75,2,.35,1)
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
