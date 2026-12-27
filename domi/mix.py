# mix.py — сведение серии 22: голос + английская флейта, медь императора, тема шляпы, море, пушки, ставни, нож, крышки гробов -> mix.wav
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
# ================= фон
dr=s('my/drone'); L=len(dr); t=7.0
while t<END-1.0: put(dr,t,.10,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
sea(6.8,9.7,.30); sea(9.6,13.5,.20); wind(8.4,9.7,.10); wind(26.0,34.2,.09); wind(38.9,44.6,.14); wind(50.4,55.5,.13); wind(58.0,66.4,.15); wind(79.1,86.0,.12); wind(100.3,101.0,.22); wind(103.4,104.7,.22)
[put(flame(2.4)*.5,t_,.05,fi=.5,fo=.8,bus=bed,lp=900) for t_ in(20.4,22.9,44.8,55.7,76.1,98.6,101.6)]
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); march(0,3.42,126,.20); beat(.0,3.42,126,.30,'L...L.L.L...L.LL',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9)
emp(4.22,.17,.15); march(4.22,6.80,112,.20); put(whoosh(.34,900,7000,.5),4.52,.18); roll(4.86,5.24,.20,24); put(whoosh(.3,300,3000,.8),5.00,.30); put(s('ivan/impact'),5.26,.62,d=.8,fo=.5); put(DG,5.26,1.1); put(sub(.9),5.26,.8); hn(5.26,(0,4,8),.22,.8,1.4); [timp(x,.40) for x in(5.70,6.02,6.34)]; put(sting(1.0,(73.4,77.8,110,155.6)),6.00,.12,fi=.1); put(clang(.4),6.10,.07); put(whoosh(.42,200,3200),6.58,.34)
# ================= остров
B=T['isle']; put(sub(1.0),B,.7); put(DG,B+.02,.8); put(s('mu/gulls'),B+.1,.30,d=1.5,fo=.4); hn(B+.03,(0,4,8,12),.16,1.2,1.1); crash(B+.15,.28); timp(B+.02,.5)
B=T['sold']; W('sold',.24); gren(B+.06,T['guns']-.02,3.86,.50); march(B,T['guns'],116,.22); brit(B+.02,.09,.095); put(whoosh(.2,900,6000,.8),8.96,.22); put(clang(.22),9.08,.10); put(woodknock(1,260),9.08,.40)
B=T['guns']; put(tick(1400,.04),B+.06,.3); [cannon(x,g,p) for x,g,p in((9.70,.70,-.3),(9.94,.95,0),(10.18,.70,.3))]; put(s('mao/flock'),10.10,.16,d=.7,fo=.3); [put(bandn(.5,2000,8000)*np.exp(-tt(.5)*6)[:,None],x+.05,.12) for x in(9.94,)]
B=T['aim']; W('aim',.26); [(put(tick(1900,.04),B+.10+.07*i,.34,pan=-.4+.2*i),put(woodknock(1,360),B+.10+.07*i,.24,pan=-.4+.2*i)) for i in range(5)]; roll(B+.05,11.6,.14,26)
B=T['one']; put(DG,B+.02,.9); put(sub(.7),B+.02,.6); hatm(B+.15,.12,.155); put(sq(640,.11),12.55,.09); put(boing(300,.22),12.56,.07); put(gulp(230),B+1.35,.14)
# ================= рисованная вставка: Эльба
B=T['elba']; pap(B-.04,.28,.3); snore(B+.10,.18); [put(pop(420+80*i),B+.12+.12*i,.20,pan=-.2) for i in range(5)]; put(slide(300,620,.3),B+.10,.08); put(drag(.5,1500),B+.72,.20); [put(bubble(.4,i),B+.80+.34*i,.18) for i in range(3)]; [put(woodknock(1,200),B+.86+.35*i,.16) for i in range(3)]; ff(B+.15,[8,None,11,None,12,13,12,11,10,11,8],.07,.15)
B0=B+1.86; put(whoosh(.24,500,4500,.8),B0-.16,.26); march(B0,B0+1.62,138,.26); gren(B0+.05,B0+1.5,6.0,.34); ff(B0+.02,[8,9,11,12,13,12,13,15,16,15,16,18],.09,.125); [put(tick(1300+70*i,.03),B0+.10+1.28*((i/19)**.85),.20) for i in range(20)]; ding(B0+1.38,.18,2349); put(DG,B0+1.40,.6)
X=B0+1.70; put(whoosh(.2,300,4000,.85),X-.18,.34); put(s('ivan/impact'),X+.03,.34,d=.5,fo=.3); put(DG,X+.03,.9); hn(X+.03,(4,8,12,16),.18,.55,1.3); put(s('ky/crowd'),X,.22,d=.7,fo=.2); [put(woodknock(1,240),X+.10+.11*i,.20,pan=.4) for i in range(5)]; put(clang(.4),X+.50,.13,pan=.4)
# ================= ты и твоя работа
B=T['you']; put(DG,B+.02,.7); march(B,B+1.35,116,.16); brit(B+.05,.075,.11,11); X=18.28; put(whoosh(.18,900,6000,.8),X-.14,.24); put(woodknock(1,230),X,.42); put(clang(.2),X,.08); put(step(1500,.1),X,.4)
B=T['job']; W('job',.22); [put(tick(1500,.03),B+.24+.05*i,.22) for i in range(8)]; put(slide(500,900,.24),B+.22,.07); [(put(woodknock(1,420),20.02+.09*i,.30),put(tick(2200,.03),20.02+.09*i,.26)) for i in range(3)]; hatm(B+.1,.10,.15,6)
B=T['eyes']; pat(20.62,.7,250); put(sq(520,.16),20.70,.12); put(sq(430,.20),21.16,.10); [put(breath(.34,500,2400),B+.30+.5*i,.16) for i in range(2)]; put(boing(340,.24),20.64,.12); put(tick(1100,.05),21.16,.2)
B=T['slam']; [put(step(1100,.1),B+.08+.18*i,.34) for i in range(2)]; put(whoosh(.24,300,3400,.9),22.24-.22,.40); shut(22.24,1.0); put(DG,22.24,.8); put(sting(.7,(73.4,77.8,110,155.6)),22.25,.14); put(CR(.2),22.26,.10)
B=T['rulebig']; put(DG,B,.6); timp(B+.10,.5,55); put(s('pet/heart'),B+.2,.32,d=1.0,fo=.2); roll(23.60,24.08,.16,26)
def stamp(x,g=1): put(whoosh(.24,250,2600,.92),x-.24,.30*g); put(s('ivan/impact'),x,.62*g,d=.7,fo=.5,lp=1500); put(DG,x,1.0*g); put(sub(1.0,110,30),x,.8*g); put(splat(),x+.01,.36*g,d=.2,fo=.12); put(woodknock(1,120),x,.5*g)
stamp(24.10,.85); stamp(24.62,1.10); hn(24.63,(0,3,4,8),.20,.9,1.3); put(whoosh(.4,300,3000),25.36,.22)
# ================= дом с закрытыми ставнями, слежка
B=T['closed']; [put(s('mu/gulls'),B+.1,.10,a=.6,d=1.1,fo=.4)]; [put(woodknock(1,150),B+.30+.22*i,.26,lp=1800) for i in range(4)]; put(s('my/creak'),B+.7,.12,d=.5,rate=.9,fo=.2)
B=T['prowl']; W('prowl',.18); [(put(pluck(DM[(4,6,5,7,6,8)[i]],.35,.1),B+.04+.16*i,.18,fo=.12),put(step(900,.08),B+.06+.16*i,.24,pan=(-.2,.2)[i%2])) for i in range(6)]
B=T['bush']; [put(CR(.24),B+.02+.13*i,.26,pan=rg.uniform(-.4,.4)) for i in range(3)]; put(pop(500),B+.10,.30); put(pop(640),B+.16,.26); [put(tick(1500,.03),B+.36+.05*i,.16) for i in range(4)]; put(sq(560,.1),28.44,.07)
# ================= садовник
B=T['gard']; [(put(s('q/shovel'),x,.44,d=.5,fo=.2),put(crumbs(.4,14),x+.14,.24)) for x in(29.30,30.05)]; put(s('mao/chirp'),B+.1,.12,d=1.2,fo=.3,pan=.4); hatm(B+.05,.09,.21)
B=T['ask']; W('ask',.18); put(step(1400,.1),B+.06,.36); put(s('mao/chirp'),B+.4,.10,a=.5,d=.6,fo=.2,pan=-.4)
B=T['nod']; [put(tick(1000,.05),B+.10+.42*i,.18) for i in range(5)]; put(sq(420,.12),32.86,.06); put(DG,32.88,.5); [put(pluck(DM[n],.9,.10),32.88+.20*i,.13,fo=.4) for i,n in enumerate((4,3,2,0))]; put(CR(.16),B+.4,.10)
# ================= три дня: одна и та же фраза
def click(x,g=.3): put(tick(1700,.05),x,g); put(woodknock(1,420),x,g*.7); put(tick(2600,.03),x+.05,g*.6)
B=T['mon']; put(whoosh(.18,600,5000,.7),B-.10,.20); click(B+.06); hatm(B+.18,.15,.18); put(tick(900,.05),35.10,.24)
B=T['wr1']; W('wr1',.20); quil(36.12,.62,.42,3); pat(36.72,.3,200); put(tick(1200,.04),36.74,.3)
B=T['tue']; put(whoosh(.18,600,5000,.7),B-.10,.20); click(B+.06); hatm(B+.18,.15,.16); put(rainfx(1.6,.9),B-.05,.22,fi=.06,fo=.15); put(thunder(1.4),B+.1,.20,lp=700)
B=T['wr2']; W('wr2',.18); quil(38.44,.40,.44,5); pat(38.82,.32,200); put(tick(1200,.04),38.84,.3)
B=T['wed']; put(whoosh(.18,600,5000,.7),B-.10,.20); click(B+.06); hatm(B+.18,.15,.19,5); put(s('rob/wind'),B,.20,d=1.4,fi=.2,fo=.3); put(s('mao/flock'),39.56,.22,d=.5,fi=.05,fo=.2,rate=1.3); put(tick(900,.05),39.84,.3)
B=T['bird']; put(tick(1500,.04),B+.05,.3); put(s('mao/chirp'),B+.10,.40,d=1.4,fo=.2); [put(tick(2200,.03),41.12+.08*i,.24) for i in range(3)]; put(DG,41.12,.5); put(sting(.8,(92,98,138,196)),41.14,.12); put(splat(),41.86,.34,d=.14,fo=.1); put(pop(300),41.86,.30); put(boing(240,.2),41.88,.08)
# ================= дырка
B=T['near']; [(put(step(1000,.1),B+.10+.30*i,.40,pan=(-.2,.2)[i%2]),put(crunch(.16,400,4200),B+.10+.30*i,.16)) for i in range(4)]; put(s('mao/flock'),B+.45,.26,d=.5,fo=.2,rate=1.3); put(s('pet/heart'),B+.1,.30,d=1.2,fo=.1); put(riser(1.0),B+.35,.14)
B=T['hole']; put(whoosh(.26,400,4200,.9),44.16-.24,.36); put(DG,44.16,.9); put(sub(.7),44.16,.6); put(tick(700,.06),44.16,.4); put(choir(.8,(146.8,155.6,220)),44.16,.10)
B=T['knife']; carve(B+.02,1.0,.34); put(crack:=woodknock(1,300),45.86,.6); put(CR(.2),45.87,.22); put(crumbs(.6,18),45.88,.22); put(glass(DM[15]*2,1.6),45.90,.12); put(tone(.9,1500),45.92,.010,fi=.1,fo=.3); put(drag(.4,1400),46.32,.18); put(breath(.4,400,2000),46.62,.20); [put(pluck(DM[n],.8,.1),B+.10+.30*i,.10,fo=.3) for i,n in enumerate((4,5,4,3,2,1,0))]
B=T['peep']; put(crunch(.16,400,4200),B+.08,.24); put(breath(.4,500,2600),47.72,.26); put(s('pet/heart'),B+.05,.46,d=1.3,fo=.05); put(riser(1.2),B+.10,.18); put(s('rob/wind'),B,.14,d=1.3,fi=.2,fo=.2)
B=T['eye']; put(tone(1.0,72),B+.02,.10,fi=.1,fo=.1); put(s('rob/wind'),B,.16,d=1.0,fi=.1,fo=.2,lp=900); put(splat(),49.40,.36,d=.12,fo=.08); X=49.42; put(s('ivan/impact'),X,.66,d=.9,fo=.6); put(DG,X,1.1); put(sub(1.2,120,28),X,1.0); put(sting(1.1,(65.4,69.3,98,138.6)),X,.30); put(breath(.3,800,4200),X+.10,.34); put(tick(1500,.04),50.02,.2); put(splat(),50.02,.16,d=.08,fo=.06)
# ================= ночь
cr=lambda a,b,g=.05: [put(tone(.05,4300+120*(i%3)),x,g*(.6+.4*rg.random()),fo=.03,pan=.4*(-1)**i) for i,x in enumerate(np.arange(a,b,.11)) if i%5<3]
B=T['night']; put(DG,B,.6); put(bell(147,1.8,1.8),B+.05,.18); cr(B+.1,54.6,.022)
B=T['still']; click(B+.06,.26); hatm(B+.20,.10,.30,5); put(s('pet/heart'),B+.2,.28,d=1.3,fo=.1); put(bandn(.5,4000,9000)*np.sin(tt(.5)/.5*np.pi)[:,None],B+.5,.04,pan=.3)
B=T['hour']; [(put(bell(220,1.5,1.9),x,.32),put(tick(800,.06),x,.4),put(DG,x,.35)) for x in(52.88,53.49,54.12)]; [put(tick(1300,.03),B+.06+.095*i,.15) for i in range(18)]; [put(step(700,.09),53.46+.24*i,.16,pan=.5) for i in range(3)]; put(riser(.75),53.78,.24)
B=T['kick']; X=54.72; put(whoosh(.2,300,3600,.9),X-.16,.40); shut(X,.90); put(s('ivan/impact'),X,.46,d=.7,fo=.5,lp=1600); put(DG,X,1.0); [put(woodknock(1,200+80*rg.random()),X+.05+.08*i,.30*.8**i,pan=rg.uniform(-.5,.5)) for i in range(5)]; put(crumbs(.6,24),X+.02,.36); [put(step(1500,.1),X+.42+.17*i,.42) for i in range(2)]
B=T['pill']; put(whoosh(1.0,150,1800,.6),B+.02,.26); [put(tick(1100,.05),B+.14+.30*i,.20) for i in range(4)]; put(s('pet/heart'),B+.05,.36,d=1.1,fo=.1); put(sting(1.1,(92,98,138,196)),B+.35,.14,fi=.25); put(DG,B+.88,.7); put(boing(230,.26),B+.90,.12)
B=T['pill2']; X=57.22; put(whoosh(.22,500,4500,.8),X-.16,.34); put(pop(260),X,.5); put(CR(.3),X,.28); put(s('ivan/impact'),X,.36,d=.6,fo=.4); put(sting(.8,(73.4,77.8,110,155.6)),X,.20); hn(X,(0,3,4),.14,.5,1.3); put(bandn(.3,200,2400)*np.exp(-tt(.3)*14)[:,None],57.72,.60); put(sub(.4,90,40),57.72,.5); put(breath(.24,800,4000),X+.06,.26)
# ================= тревога
B=T['flag']; put(DG,B,.8); [put(s('my/creak'),B+.05+.385*i,.15,d=.24,rate=1.9,fo=.08) for i in range(3)]; [put(clang(.14),B+.10+.385*i,.07) for i in range(3)]; X=58.96; put(whoosh(.24,250,2600,.8),X-.14,.34); put(bandn(.5,150,1600)*(np.abs(np.sin(2*np.pi*7*tt(.5))))[:,None],X,.30); alarm(B+.15,10,.20,5.4); roll(B+.1,59.9,.12,24)
cannon(59.94,1.15); put(s('ivan/impact'),59.94,.4,d=.5,fo=.3); B=T['dogs']; dogs_(60.30,.62,-.3); dogs_(60.48,.46,.3,1.15); put(growl(.4,74),60.34,.20); bootrun(60.34,60.8,8,.26); B=T['lant']; cannon(60.84,.36,.4); bootrun(B,T['point'],7.2,.42); alarm(B,3,.16,5.4); dogs_(61.00,.24,.5)
beat(59.94,64.3,150,.42,'L.LSL.LHL.LSL.HH',.25,.25)
B=T['point']; bootrun(B,B+.40,7,.44); put(drag(.2,1900),B+.36,.30); put(breath(.3,600,3200),B+.42,.24); put(whoosh(.2,500,3400,.7),61.44,.20); put(whoosh(.22,400,3600,.8),62.30,.32); put(woodknock(1,170),62.42,.30); alarm(B+.1,8,.10,5.0); hn(62.42,(0,1,4),.12,.4,1.2)
B=T['runn']; bootrun(B,64.1,7.4,.56); [put(breath(.16,700,3400),B+.05+.27*i,.24) for i in range(3)]; put(whoosh(.7,300,3000),B+.05,.24); put(clang(.16),B+.3,.06)
B=T['cliff']; bootrun(B,64.24,7.2,.46); put(drag(.30,2300),64.24,.50); put(crumbs(.7,26),64.36,.16); put(breath(.22,800,4200),64.10,.30); put(sting(.8,(92,98,138,196)),64.26,.07,lp=900); sea(63.8,65.0,.20,900,.50); sea(64.9,66.6,.42,3600,.50)
B=T['waves']; crash(65.04,.75,1.5); put(s('rob/splash'),65.10,.40,d=1.2,fo=.4); put(sub(1.0,80,28),65.08,.8); put(s('mu/gulls'),65.4,.12,d=.9,fo=.4); hn(65.10,(0,3,8),.12,.9,.8)
# ================= утро: он на месте
B=T['morn']; put(DG,B,.9); shut(B+.06,.55); [put(step(1500,.1),B+.10+.13*i,.40) for i in range(3)]; put(drag(.2,2000),B+.44,.20); put(s('mao/chirp'),B+.2,.12,d=1.4,fo=.3,pan=.4); quil(B+.55,.72,.22,4); X=67.32; put(sq(560,.10),X,.05); hatm(X,.13,.17); put(tick(1000,.05),X+.35,.2); quil(68.16,.36,.22,6)
B=T['left']; quil(B+.05,1.75,.36,7); X=69.53; put(DG,X,.8); put(sub(.7),X,.6); put(sting(1.0,(73.4,77.8,116.5,155.6)),X,.18); put(s('pet/heart'),X+.1,.34,d=.9,fo=.1); put(glass(DM[12]*2,1.2),X+.02,.10)
B=T['right']; put(rewind(.24),B-.05,.16); quil(B+.10,1.15,.24,9); hc(B+.05,[4,8,11,8,6,8],.09,.21); put(tick(700,.05),71.4,.2)
B=T['court']; pap(B-.04,.28,.3); [(put(woodknock(1,150),x,.95),put(woodknock(1,240),x+.01,.5),put(sub(.3,100,45),x,.4)) for x in(B+.34,B+.60)]; [put(tuba(CM[4]*(1+.02*i),.10),B+.82+.115*i,.14,pan=(-.3,.3,0)[i%3]) for i in range(5)]; put(whoosh(.2,500,4000,.8),B+.62,.28); rattle(B+.85,B+1.40,.12,240,9); X=B+1.46; put(whoosh(.2,250,2600,.92),X-.2,.32); put(s('ivan/impact'),X,.55,d=.6,fo=.4,lp=1700); put(DG,X,1.0); put(splat(),X,.40,d=.2,fo=.1); hn(X,(0,3,4,8),.18,.6,1.3)
B=T['wr3']; put(s('pet/heart'),B+.05,.30,d=1.6,fo=.1); quil(74.62,.94,.34,2); put(gulp(230),B+.18,.18); X=75.42+.36; put(drip(820,.4),X,.30); pat(75.62,.3,190); [put(pluck(DM[n],1.0,.1),B+.10+.42*i,.10,fo=.4) for i,n in enumerate((4,3,2,1))]
# ================= смерть
B=T['dies']; put(DG,B,.5); [(put(tick(700,.05),B+.10+.483*i,.36*(1-.15*i)),put(woodknock(1,500),B+.10+.483*i,.12)) for i in range(3)]; X=77.42; put(breath(.3,900,4600),X-.12,.36); put(sub(.9,70,28),X,.7); put(bell(110,2.2,1.4),X+.04,.28); put(steam(.7),X+.05,.03,lp=6000); kbox(B+.10,.06,.30,5,.94)
B=T['cof4']; [lid(x,k_,g) for x,k_,g in((78.24,'tin',.55),(78.46,'wood',.66),(78.68,'lead',.80),(78.90,'wood',1.05))]; put(DG,78.90,.9); put(whoosh(.2,300,3000,.85),78.02,.26); put(crumbs(.4,12),78.92,.16)
B=T['slab']; put(s('mu/gulls'),B+.2,.07,a=.8,d=1.2,fo=.5); put(CR(1.4),B+.1,.07); [put(glass(DM[n]*2,1.5),B+.05+.36*i,.09) for i,n in enumerate((8,7,5,4,2))]; X=80.10; timp(X,.42,55); put(choir(1.2,(110,130.8,164.8)),X-.1,.11); put(step(700,.1),B+.5,.2,pan=.4)
B=T['nine']; [put(tick(900+60*i,.03),81.46+1.24*(i/18),.26,pan=(-.2,.2)[i%2]) for i in range(19)]; [put(whoosh(.24,300,4200,.55),x-.13,.30) for x in(81.86,82.34)]; put(whoosh(1.2,150,2400,.7),B+.1,.18); ding(82.72,.14,1568); timp(82.72,.42)
# ================= 1840: могилу открывают
B=T['open']; put(DG,B,.6); put(s('tm/stone'),83.06,.62,d=1.0,fo=.3); put(grind(.8),83.04,.46,fi=.05,fo=.2); [put(s('my/creak'),82.96+.05*i,.18,d=.7,rate=.8+.2*i,fo=.2,pan=(-.4,.4)[i]) for i in range(2)]; put(sub(1.0,70,28),83.16,.7); put(choir(1.1,(110,116.5,164.8)),83.2,.12); [put(breath(.3,300,1500),82.98+.05*i,.16,pan=(-.4,.4)[i]) for i in range(2)]
B=T['called']; put(crunch(.2,350,4200),B+.06,.26); put(s('my/creak'),B+.10,.08,d=.3,rate=1.8,fo=.1); put(sq(520,.12),84.86,.07); timp(84.86,.42,55); put(gulp(210),85.10,.18); put(s('pet/heart'),84.8,.28,d=.7,fo=.1)
B=T['every']; W('every',.20); [(put(s('my/paper'),B+.12+.105*j+.03*max(0,j-7)**1.5,.20*(1+.04*j),a=1.5,d=.20,fo=.08,rate=1.2),put(whoosh(.16,1200,7000,.45),B+.10+.105*j+.03*max(0,j-7)**1.5,.13,pan=(-.3,.3)[j%2])) for j in range(11)]; put(DG,B+.05,.6); hatm(B+.10,.10,.17); put(tick(900,.05),86.96,.2)
B=T['rain']; put(rainfx(90.2-B,1),B-.04,.42,fi=.05,fo=.5); put(bandn(90.2-B,300,1800)*.6,B,.10,fi=.1,fo=.5); [put(bell(98,2.6,1.1),x,.34) for x in(87.42,88.02)]; X=88.20; put(thunder(2.4),X,.85); put(sub(1.0,70,26),X+.02,.7); put(DG,X,.5)
B=T['lidup']; X=88.98; put(s('my/creak'),X-.05,.52,d=.85,rate=.62,fo=.2); put(clang(.3),X-.04,.14); put(woodknock(1,110),X,.60); put(steam(.6),X+.05,.05,lp=5000); put(crumbs(.6,16),X+.1,.24); put(whoosh(.8,150,2200,.6),X,.30); [put(breath(.30,600,3000),89.50+.05*i,.24,pan=(-.3,0,.3)[i]) for i in range(3)]; put(riser(1.1),89.05,.20)
# ================= как живой; чернила
B=T['alive']; X=90.43; put(DG,X-.2,.8); put(sub(1.0,80,30),X-.2,.7); put(choir(1.3,(146.8,174.6,220)),B+.02,.15); emp(B+.10,.075,.26,.7); put(tone(1.2,1900),B+.1,.008,fi=.2,fo=.3); [put(drip(700+200*i,.3),B+.35+.4*i,.09,pan=.4) for i in range(3)]
B=T['ink']; put(s('pet/heart'),B+.05,.46,d=2.0,rate=.95,fo=.1); put(riser(1.15),B+.10,.22); put(whoosh(.9,150,1800,.8),B+.35,.20); X=92.68; put(s('ivan/impact'),X,.66,d=.9,fo=.6); put(DG,X,1.1); put(sub(1.2,120,28),X,1.0); put(sting(1.1,(65.4,69.3,98,138.6)),X,.28); quil(X+.30,.45,.16,7)
B=T['remem']; put(breath(.3,700,3800),B+.02,.24); [(put(whoosh(.22,500,5000,.4),B+a-.08,.32,pan=p),put(tick(1500,.05),B+a,.26),put(DG,B+a,.45)) for a,p in((.20,-.4),(.66,.4),(1.06,-.4),(1.46,.4))]; put(s('q/shovel'),B+.22,.36,d=.4,fo=.2); put(s('q/shovel'),B+.68,.26,d=.3,fo=.2,rate=1.2); dogs_(B+1.46,.16); hatm(B+.05,.11,.22); put(riser(1.6),B+.3,.18)
B=T['hand']; put(s('pet/heart'),B+.02,.44,d=1.5,rate=1.1,fo=.05); hatm(B+.05,.10,.20,7); put(riser(1.3),B+.20,.22); put(whoosh(1.2,120,1600,.8),B+.2,.18)
B=T['so']; X=97.27; put(s('ivan/impact'),X,.70,d=.9,fo=.6); put(DG,X,1.15); put(sub(1.2,120,28),X,1.0); emp(X+.02,.20,.13,1.4); put(sting(1.1,(73.4,77.8,110,155.6)),X,.16); X=97.72; put(sq(500,.10),X,.06); timp(X+.18,.46,55)
# ================= дома
B=T['home']; put(rainfx(1.0,.9),B-.02,.24,fi=.05,fo=.5,lp=3200); put(whoosh(.24,250,2600,.9),98.98-.22,.34); shut(98.98,1.05); put(DG,98.98,.8); [put(breath(.24,600,3200),B+.02+.30*i,.30) for i in range(3)]; [put(drip(800+200*i,.2),B+.55+.12*i,.12) for i in range(3)]
B=T['lock']; put(drag(.22,2600),99.70,.34); put(clang(.4),99.92,.32); put(woodknock(1,300),99.92,.75); put(sub(.35,95,45),99.92,.5); put(breath(.26,500,2600),B+.02,.22); [put(tick(1300,.04),B+.08+.32*i,.16) for i in range(3)]
B=T['close']; put(thunder(1.2),B+.10,.34); put(CR(.6),B+.05,.12); put(s('my/creak'),100.60,.44,d=.42,rate=1.1,fo=.1); put(whoosh(.3,300,3200,.9),100.78,.30); shut(101.06,1.1); put(DG,101.06,.8); put(tick(1500,.05),101.30,.24)
B=T['hole2']; put(tone(1.7,82),B,.08,fi=.3,fo=.1); put(s('pet/heart'),B+.05,.50,d=1.4,rate=.95,fo=.05); [put(tick(1000,.04),B+.10+.40*i,.18,pan=.4) for i in range(3)]; put(sting(.7,(73.4,77.8,116.5,155.6)),102.14,.10,fi=.2); put(riser(.7),102.14,.28); put(whoosh(.34,300,4200,.92),102.50,.40); X=102.83; put(DG,X,1.1); put(s('ivan/impact'),X,.58,d=.8,fo=.6); put(sub(1.2,120,26),X,1.0); put(choir(.8,(146.8,155.6,207.7)),X+.02,.16)
# ================= финал без слов: он стоит у твоего окна
B=T['out']; put(bandn(1.2,120,700)*.7,B,.12,fi=.1,fo=.3); [(put(crunch(.2,350,4200),B+.12+.36*i,.36,pan=.2),put(step(700,.1),B+.12+.36*i,.34,pan=.2)) for i in range(2)]; put(breath(.5,250,1500),B+.62,.34,pan=.2); hatm(B+.10,.12,.15,7); cr(B,104.6,.018)
B=T['last']; put(tone(.62,72),B,.12,fi=.05,fo=.05); X=104.84; put(whoosh(.2,150,1400,.7),X-.12,.22); put(powerdown(.4),X,.20); put(breath(.34,250,1500),X+.06,.42); X=105.28; put(splat(),X-.02,.34,d=.12,fo=.08); put(s('ivan/impact'),X,.80,d=.9,fo=.4); put(DG,X,1.2); put(sub(1.1,120,26),X,1.1); put(sting(.9,(65.4,69.3,98,138.6)),X,.34); hn(X,(0,1,4,8),.16,.8,1.4)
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
