# mix.py — сведение финала «Рулетка судьбы»: голос + синтез (шарик, фишки, зал, злодеи) -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0=T={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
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
def pap(t0,g=.26,d=.32,a=1.5): put(crunch(d,1200,8000)+crumbs(max(d,.1),18)*.8,t0,g*1.2,fo=.1); put(whoosh(d,1200,7000,.45),t0,g*.45)

# ================= замены старых сэмплов синтезом
def imp(d=1.2): t=tt(d); return np.tanh((sub(d,130,38)*1.1+bandn(d,60,900)*(np.exp(-t*11))[:,None]*1.2+bandn(d,900,7000)*np.exp(-t*30)[:,None]*.6)).astype(np.float32)
def heart(t0,n=2,g=.5,r=.42): [(put(sub(.3,75,38),t0+i*r*2,g),put(sub(.28,66,36),t0+i*r*2+.20,g*.7)) for i in range(n)]
def creak(d=.8,f=95,seed=1): r=np.random.default_rng(seed); t=tt(d); f_=f*(1+.5*np.sin(np.linspace(0,2.6,len(t))+r.random())+.06*np.sin(t*37)); p=(np.cumsum(f_)/SR)%1; x=np.exp(-p*9)-.12; X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); X*=sum(np.exp(-((q-c)/w)**2) for c,w in((620,160),(1350,260),(2500,420)))+.02; x=np.fft.irfft(X,len(x)); return st(x/np.abs(x).max()*np.sin(t/d*np.pi)**.5)
def wind(a,b,g=.16): t=tt(b-a); put(bandn(b-a,150,900)*((.6+.4*np.sin(2*np.pi*.35*t+a))*np.minimum(1,t*2)*np.minimum(1,(b-a-t)*2))[:,None],a,g,bus=bed)
def drone(a,b,g=.10,f=(55,55.4,82.6)): t=tt(b-a); x=sum(np.sin(2*np.pi*q*t+i)+.4*np.sin(4*np.pi*q*t) for i,q in enumerate(f)); put(st(x*.3*(1+.2*np.sin(2*np.pi*.21*t))),a,g,fi=1.0,fo=1.2,bus=bed)
def fid(f,d=.22): t=tt(d); v=1+.010*np.sin(2*np.pi*6.4*t)*np.minimum(1,t*7); ph=2*np.pi*np.cumsum(f*v)/SR; x=sum(np.sin(ph*k)*w for k,w in((1,.8),(2,1),(3,.75),(4,.7),(5,.4),(6,.35),(7,.2),(8,.18),(9,.12))); return st(np.tanh(x*.45)*np.minimum(1,t*45)*np.minimum(1,(d-t)*30))+bandn(d,2500,7000)*(.05*np.minimum(1,t*60))[:,None]
RT=2.15; EI=.5/RT     # такт танца
TUNE=[8,None,11,12,13,12,11,8, 10,None,11,10,9,None,8,None, 8,None,11,12,13,14,15,13, 12,11,10,11,8,None,None,None]   # индексы DM
def fiddle(t0,n,g=.12,dt=EI,off=0,**k): [put(fid(DM[c]*2,dt*(1.9 if TUNE[(i+off+1)%32] is None else .95)),t0+i*dt,g*(1.15 if i%2==0 else .9),pan=.12,**k) for i in range(n) for c in[TUNE[(i+off)%32]] if c is not None]
def muzak(t0,t1,g=.12):   # та же мелодия как музыка в лифте: стеклянное пианино, бас, щётка; из маленького динамика
    i=0
    while t0+i*EI<t1:
        x=t0+i*EI; c=TUNE[i%32]
        if c is not None: put(glass(DM[c]*2,1.1)+glass(DM[c]*2.006,1.1)*.6,x,g,hp=380,lp=4200,fo=.3)
        if i%4==0: put(pluck((73.4,110,98,110)[(i//4)%4]*2,.8,.2),x,g*1.5,hp=160,lp=1800,fo=.3)
        if i%4==2: [put(glass(f,.5),x,g*.32,hp=380,lp=3600) for f in(349.2,440,523.3)]
        put(SHK,x,g*(.55 if i%2 else .9),lp=6000); i+=1
def feet(t0,t1,n=1,g=.3,rate=RT,lp=1300,off=0):   # шарканье и топот танцующих без музыки
    i=0; t=t0+off
    while t<t1-.05:
        for k in range(n): j=0 if n==1 else rg.normal(0,.035+.004*n); p=0 if n==1 else rg.uniform(-.6,.6); q=g*(.75+.5*rg.random())/max(1,n**.55); put(step(lp*rg.uniform(.7,1.3),.10),t+j,q,pan=p); put(woodknock(1,rg.uniform(170,260)),t+j,q*.30,pan=p); k%3==0 and put(crunch(.16,500,4200),t+j+.09,q*.45,pan=p)
        t+=1/rate; i+=1
def gasp(t0,g=.25): put(breath(.30,800,4200),t0,g)
def crowdfx(a,b,g=.1): put(crowd(b-a,int(a*7)%50),a,g,fi=.2,fo=.3,bus=bed,lp=3200)
def bmb(t0,g=.9): put(DG,t0,g); put(drum(190,95,.3,15,.5),t0,g*.6)
def doorslide(t0,d=.3,g=.4,close=False): put(whoosh(d,250,4500,.6),t0,g); put(grind(d),t0,g*.45,fi=.03,fo=.05); put(woodknock(1,95),t0+d-.02,g*1.1); put(clang(.3),t0+d-.02,g*.28)
def liftding(t0,g=.3): put(glass(1318.5,1.4),t0,g); put(glass(1046.5,1.6),t0+.16,g*.9)

# ================= джаз 1919: свой мотив, кларнет, труба, банджо, туба, стиральная доска
JB=.60*.5   # восьмая при 200 уд/мин
def clar(f,d): t=tt(d); v=1+.007*np.sin(2*np.pi*6*t)*np.minimum(1,t*8); ph=2*np.pi*np.cumsum(f*v*(1-.05*np.exp(-t*50)))/SR; return st(np.tanh(np.sin(ph)+.05*np.sin(2*ph)+.55*np.sin(3*ph)+.28*np.sin(5*ph)+.12*np.sin(7*ph))*np.minimum(1,t*90)*np.minimum(1,(d-t)*30)*.7)
def tpt(f,d): t=tt(d); ph=2*np.pi*np.cumsum(f*(1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*6))*(1-.04*np.exp(-t*60)))/SR; b=np.minimum(1,t*22); return st(np.tanh(sum(np.sin(ph*k)*np.exp(-(k-1)*(.75-.45*b)) for k in range(1,9))*.75)*np.minimum(1,t*70)*np.minimum(1,(d-t)*26)*.75)
MD=lambda n: 440*2**((n-69)/12)
CH=[(46,(58,62,65,67)),(43,(59,62,65,67)),(48,(58,60,64,67)),(41,(57,60,63,65))]   # Bb6 G7 C7 F7, по такту
ML=[70,None,74,77,None,79,77,74, 71,None,74,77,79,None,77,None, 76,None,79,82,None,79,76,74, 72,75,77,None,81,79,77,75,
    74,77,None,74,70,None,74,77, 79,None,77,74,71,74,77,79, 82,None,79,76,None,72,76,79, 77,None,81,None,77,75,72,None]
def band_(bars=16,wild=0):
    n=int((bars*8*JB+1)*SR); o=np.zeros((n,2),np.float32); a=JB*.60
    def P(x,t,g,pan=0): i=int(t*SR); m=min(len(x),n-i); m>0 and o.__setitem__(slice(i,i+m),o[i:i+m]+x[:m]*g*np.array([1-pan,1+pan],np.float32))
    for b in range(bars):
        r,c=CH[b%4]; B=b*8*JB
        for q in range(4):
            t=B+q*2*JB; P(tuba(MD(r-12*(r>44)+(7 if q==2 else 0)),.22),t,.42) if q%2==0 else None
            for z,m in enumerate(c): P(pluck(MD(m),.20,.02),t+.004*z,.13 if q%2 else .08,.35)
            P(bandn(.05,3000,11000)*np.exp(-tt(.05)*70)[:,None],t,.16,-.3); P(bandn(.04,3000,11000)*np.exp(-tt(.04)*90)[:,None],t+a*2,.10,-.3)
            if q%2: P(SN,t,.22,.1)
        for e in range(8):
            m=ML[(b*8+e)%64]
            if m is None: continue
            nx=ML[(b*8+e+1)%64]; d=JB*(1.75 if nx is None else .92); t=B+(e//2)*2*JB+(a*2 if e%2 else 0); P(tpt(MD(m),d),t,.26,.12)
            h=c[(e+b)%4]+12+(12 if e%3==0 else 0); P(clar(MD(h if e%2 else m+(12 if m<79 else 3)),d*.9),t+.012,.17,-.25)
            if wild and e%4==3: P(clar(MD(h+12),.12),t+JB*.5,.12,-.4)
    return o/np.abs(o).max()
JAZ=band_()
def warp(x,rate):   # rate — массив скорости на выходе
    p=np.cumsum(rate); p=p[p<len(x)-2]; i=p.astype(int); f=(p-i)[:,None]; return (x[i]*(1-f)+x[i+1]*f).astype(np.float32)
def gramo(a,b,g,off=0,slow=0,lo=420,hi=3600,bus=bed,fi=.02,fo=.05,crk=1):   # из раструба: узкая полоса, треск, лёгкое плавание
    d=b-a; t=tt(d); r=1+.006*np.sin(2*np.pi*1.3*t)+.003*np.sin(2*np.pi*5.1*t)
    if slow: u=np.clip((t-(d-slow))/slow,0,1); r=r*(1-.97*u**1.4)
    x=warp(JAZ[int(off*SR):],r); x=np.pad(x,((0,max(0,len(t)-len(x))),(0,0))); m=x.mean(1,keepdims=True); x=np.tanh((m*.85+x*.15)*2.2)*.6; put(x,a,g,bus=bus,lp=hi,hp=lo,fi=fi,fo=fo)
    if crk: c=(rg.random(len(t))>.9994)*rg.normal(0,1,len(t)); c=np.convolve(c,np.exp(-np.arange(60)/9),'same'); put(st(c*.5+rg.normal(0,.02,len(t))),a,g*.55,bus=bus,hp=900,lp=6500)
def crankfx(t0,t1,r,g=.2): 
    t=t0; i=0
    while t<t1: put(tick(1500+300*(i%2),.03),t,g,pan=.15); put(woodknock(1,330),t,g*.35,d=.07,fo=.04); i%4==0 and put(creak(.22,240,i),t,g*.5); t+=1/r/4; i+=1
def walk_(a,b,bpm,g,ns=(34,37,41,40,39,41,44,45)):   # нуар: контрабас шагает, щётки
    q=60/bpm; i=0; t=a
    while t<b-.03: put(pluck(MD(ns[i%len(ns)]),.5,.10),t,g,bus=bed,lp=1500,fo=.2); put(sub(.16,90,55),t,g*.45,bus=bed); put(bandn(.09,2500,9000)*np.exp(-tt(.09)*34)[:,None],t+(q*.5 if i%2 else 0),g*.32,bus=bed,pan=.3); i%2 and put(SN,t,g*.20,bus=bed,lp=5000); t+=q; i+=1
def chop(t0,g=1): put(woodknock(1,130),t0,g); put(crunch(.28,250,5200),t0,g*.75); put(sub(.35,120,45),t0,g*.7); put(crumbs(.5,14),t0+.05,g*.30)
def clocktick(t0,n,r=2,g=.12): [put(tick(1250 if i%2 else 1600,.05),t0+i/r,g,pan=.25) for i in range(n)]
def bong(t0,g=.3,f=147): put(bell(f,2.2,1.4),t0,g,lp=2600)
def cutw(n,g=.24): put(whoosh(.24,900,6500,.55),T[n]-.12,g)
def steel(t0,g=.25): put(clang(.7),t0,g,hp=1500); put(whoosh(.25,2500,11000,.3),t0,g*.8)

T1={a:c for a,b,c in M}
def live(a,b,g,off,**k): put(JAZ[int(off*SR):int((off+b-a)*SR)],a,g,fi=.01,fo=k.pop('fo',.05),**k)
def potb(t0,g=1,f=430): t=tt(.55); put(st(sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(9+5*i))*w for i,(r,w) in enumerate(((1,.9),(2.32,.7),(3.9,.5),(5.6,.35)))))*.45+bandn(.55,900,7000)*np.exp(-t*70)[:,None]*.7,t0,g); put(drum(210,120,.16,24,.4),t0,g*.7)
def pots_(a,b,r,g,acc=4):   # ритм кастрюли
    t=a; i=0
    while t<b-.03: potb(t,g*(1 if i%acc==0 else .62),430 if i%2==0 else 520); t+=1/r; i+=1
def tapb(t0,g=.8): put(step(1500,.10),t0,g); put(woodknock(1,190),t0,g*.6)
def hum(a,b,g,ns=(58,62,65,70,69,65)):   # твоё пение: «ля-ля» через форманту
    d=(b-a)/len(ns)
    for i,n in enumerate(ns): t=tt(d*.95); f=MD(n-12)*(1+.02*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(ph*k)*(math.exp(-((MD(n-12)*k-700)/260)**2)+.7*math.exp(-((MD(n-12)*k-1150)/300)**2)+.12/k) for k in range(1,16)); put(st(np.tanh(x)*np.minimum(1,t*30)*np.minimum(1,(d*.95-t)*20)),a+i*d,g)

def hissg(a,b,g=.2,f0=2600,bus=None):   # шипение газа
    d=b-a; q=tt(d); put(bandn(d,f0,11000)*((.8+.2*np.sin(2*np.pi*13*q)*np.sin(2*np.pi*3.1*q))*np.minimum(1,q*8)*np.minimum(1,(d-q)*20))[:,None],a,g,bus=bed if bus is None else bus)
def jing(t0,n=5,g=.2,r=.07): [put(clink(3600+700*(i*37%5),.25),t0+r*i,g*(.6+.4*rg.random()),pan=rg.uniform(-.3,.3)) for i in range(n)]
def slamd(t0,g=1): put(woodknock(1,88),t0,g); put(imp(.7),t0,g*.7); put(creak(.25,140,int(t0*7)%9),t0-.16,g*.25); lockclick(t0+.05,.18*g)
def pong(t0,ns,dt=.1,g=.14): [put(glass(MD(n),.9),t0+i*dt,g) for i,n in enumerate(ns)]
def wrong(t0,g=.3): put(horn([116.5,110],.32,1.3),t0,g,fo=.08); put(drum(120,60,.3,14,.4),t0,g)
CH=[0,3,7,8,12,8,7,3]
def chase(a,b,g=.22,bpm=172):   # погоня: контрабасовое остинато, хэт, удары
    q=60/bpm/2; i=0; x=a
    while x<b-.03: put(pluck(MD(38+CH[i%8]),.30,.12),x,g*(1.25 if i%4==0 else .85),fo=.05,bus=bed); put(SHK,x,g*.6,pan=.25,bus=bed); (i%4==0) and put(DG,x,g*1.5,bus=bed); (i%8==6) and put(SN,x,g*.55,bus=bed); x+=q; i+=1
WL=[(0,64),(1,67),(2,72),(3,71),(4,67),(5,64),(6,65),(7,69),(8,74),(9,72),(10,69),(11,65)]
def organ(a,b,g=.12,bus=None):   # ярмарочная шарманка, вальс
    q=.165; n=int((b-a)/q)
    for i in range(n):
        m=WL[i%12][1]; h=st(sum(np.sin(2*np.pi*MD(m)*k*tt(q*1.1)*(1+.002*math.sin(i)))*w for k,w in((1,1),(2,.6),(3,.35),(4,.3)))*np.minimum(1,tt(q*1.1)*80)); put(h*.5,a+i*q,g,fo=.05,bus=bed if bus is None else bus)
        put(tuba(MD(43 if i%6<3 else 41),.12) if i%3==0 else horn([MD(60),MD(64)],.08,.7),a+i*q,g*(.9 if i%3==0 else .45),bus=bed if bus is None else bus)
# ================= РУЛЕТКА: крутится всю первую фразу, стоп на тёмной колбе
def rollfx(a,b,g=.3,f=5.5,slow=1,bus=None):   # шарик катится по дереву
    d=b-a; t=tt(d); ph=2*np.pi*np.cumsum(f*(1-(1-slow)*t/d))/SR; e=(.62+.38*np.sin(ph))*np.minimum(1,t*25)*np.minimum(1,(d-t)*25); x=bandn(d,500,2600)*.8+bandn(d,2600,7000)*.35+st(np.sin(2*np.pi*(310+40*np.sin(ph))*t)*.10); put(x*e[:,None],a,g,pan=0,bus=fx if bus is None else bus)
def ballhit(x,g=1,p=0): put(clink(2500+500*rg.random(),.22),x,.34*g,pan=p); put(woodknock(1,420+90*rg.random()),x,.75*g,pan=p)
def drop(x,g=1,big=0):   # скачки по перегородкам и удар в ячейку
    for a,k in((-.22,.45),(-.14,.55),(-.07,.65)): ballhit(x+a,k*g,rg.uniform(-.3,.3))
    ballhit(x,1.2*g); put(imp(.8),x,.75*g+.3*big); big and put(DG,x,.8); [ballhit(x+a,k*g) for a,k in((.09,.35),(.15,.2))]
def chips(a,b,r,g=.2): [(put(clink(1900+700*rg.random(),.10),a+i/r+.02*rg.random(),g*(.5+.5*rg.random()),pan=rg.uniform(-.4,.4)),put(woodknock(1,700+200*rg.random()),a+i/r,g*.9,d=.08,fo=.05)) for i in range(int((b-a)*r))]
def cash(x,g=.3): ding(x,g,1568); jing(x+.05,5,g*.6,.05)
def tens(a,b,bpm,g,ns=(38,38,41,38,43,38,41,37)):   # пиццикато-остинато, растёт
    q=30/bpm; n=int((b-a)/q)
    for i in range(n): k=g*(.8+.5*i/n); put(pluck(MD(ns[i%8]+12),.45,.2),a+i*q,k,pan=(-.15,.15)[i%2],fo=.12); i%2==0 and put(pluck(MD(ns[i%8]),.5,.3),a+i*q,k*.9,fo=.15); i%4==2 and put(shaker(),a+i*q,k*.5)
sp=3.52; W_=17.0; pos=lambda t: W_*(1-(1-min(1,t/sp))**2.25); last_=-1
for k in range(int(sp*400)):
    t=k/400; c=int(pos(t)+.5)
    if c!=last_: last_=c; put(tick(1500+28*c,.05),t,.30); put(woodknock(1,240),t,.28,d=.1,fo=.06)
put(imp(.8),0,.8); put(bandn(3.4,200,1800)*((1-tt(3.4)/3.5)**1.2)[:,None],0,.24,fo=.05); beat(0,3.4,150,.42,'L.HSL.HSLHL.SHSS',.25); put(riser(2.0),1.50,.30); rollfx(0,3.4,.16,6,.35)
put(imp(1.4),3.52,1.1); put(DG,3.52,.9); put(powerdown(.7),3.56,.5); put(sting(1.4,(73.4,77.8,110,155.6)),3.60,.28); heart(3.95,1,.6,.3); [put(buzz(.05),x,.2,fo=.02) for x in(3.75,4.1,4.45)]
B=T['you']; put(imp(1.2),B+.10,1.1); put(sting(.9,(110,116.5,155.6,233)),B+.08,.4); [put(woodknock(1,150),B+.12+.18*i,.7) for i in range(3)]; gasp(B+.35,.3)
B=T['fall']; put(clang(.4),B,.35); put(whoosh(.9,250,3000,.75),B,.75); put(slide(900,240,.6),B+.02,.26)
# ================= МОНТЕ-КАРЛО
B=T['monte']; put(imp(),B+.06,.85); organ(B,T['nums'],.12); crowdfx(T['hall'],T['sum'],.24); put(choir(1.6,(146.8,185,220,293.7)),B,.12); cutw('year'); put(imp(.6),B+1.48,.6); [boot(T['year']+.12+.29*i,.28) for i in range(4)]; B=T['hall']; put(whoosh(.4,300,4000),B-.12,.3); chips(B+.2,B+2.0,5,.10); ding(B+.05,.12,2093)
B=T['nums']; rollfx(B,T['sum'],.26,4); [put(tick(1500+60*i,.03),B+.1*i,.15) for i in range(20)]; put(riser(1.6),T['sum']-1.6,.28)
B=T['sum']; put(imp(1.4),B+.10,1.1); put(DG,B+.1,.9); put(choir(1.6,(110,116.5,164.8)),B,.22); put(sting(1.4,(73.4,77.8,103.8,155.6)),B+.1,.30)
drone(T['sum'],T['ball1'],.12,(49,49.5,73.4)); B=T['rule1']; put(whoosh(.3,400,4000),B,.26); put(sq(620,.10),B+.22,.12); hc(B+.1,(4,8,11,8),.12,.24)
B=T['rule2']; put(whoosh(.26,600,6000,.9),B,.3); ballhit(B+.26,1); put(imp(.6),B+.27,.7); put(flame(1.3),B+.42,.7); put(whoosh(.4,200,2500,.4),B+.36,.4)
# ================= ЧЁРНОЕ ПОДРЯД
B=T['ball1']; rollfx(B,T['blk1']+.02,.42,5,.7); put(whoosh(.4,300,5000),B-.1,.3)
for n,x,g,bg in(('blk1',.16,1,0),('blk2',.14,1,0),('blk3',.36,1.1,1),('blk4',.32,1.2,1)): drop(T[n]+x,g,bg); timp(T[n]+x,.5)
tens(T['blk1']+.3,T['shout'],150,.20); B=T['ball2']; rollfx(B+.3,T['blk2']+.05,.36,6); put(whoosh(.24,600,5000),B+.1,.24)
B=T['ten']; crowdfx(B,T['shout']+.2,.34); [(ballhit(B+x,.8,(-.3,.3)[i%2]),put(tick(1400+110*i,.05),B+x,.4)) for i,x in enumerate((.10,.24,.38,.52,.66,.80,.94))]; put(imp(.8),B+1.10,.9); gasp(B+1.12,.35)
B=T['shout']; crowdfx(B,T['blk3'],.30); put(horn([110,116.5],.3,1.2),B+.05,.16); [put(woodknock(1,120),B+.3+.45*i,.6) for i in range(4)]
tens(T['shout'],T['blk3']+.3,162,.22); chips(T['allin']+.1,T['allin']+1.4,26,.24); put(riser(1.3),T['blk3']+.36-1.3,.4); rollfx(T['allin']+.9,T['blk3']+.2,.3,6,.5)
B=T['fift']; crowdfx(B,T['coin'],.32); heart(B,2,.6,.24); [put(drip(1000+90*i),B+.2+.3*i,.2) for i in range(2)]; put(sting(1.0,(98,103.8,146.8,196)),B,.24)
B=T['rings']; [put(clink(2900+350*(i*5%7),.35),B+.12+.047*i,.20,pan=rg.uniform(-.4,.4)) for i in range(22)]; [put(tick(2500,.02),B+.3+.03*i,.12) for i in range(18)]; tens(B,T['blk4']+.2,176,.24)
B=T['twen']; drop(B+.12,.8); put(gasp and breath(.4,900,4200),B+.2,.5); B=T['house']; put(woodknock(1,95),B+.42,1.1); put(imp(.5),B+.42,.5); put(creak(.3,150,3),B+.6,.22); rollfx(B,T['blk4']+.1,.28,7,.5); put(riser(1.2),T['blk4']+.32-1.2,.4)
B=T['rake']; put(drag(.62,2600),B,.7); chips(B+.02,B+.62,40,.22); wrong(B+.1,.22)
# ================= ОДНА МОНЕТА
B=T['coin']; put(powerdown(.8),B-.05,.4); drone(B,T['holm'],.14,(49,49.5,73.4)); coin(B+.25,.4); coin(B+.75,.3); hc(B+.3,(11,8,4),.12,.34)
B=T['whisp']; put(whisp(1.1,17),B+.1,.10,pan=-.6); put(breath(.6,500,2600),B+1.3,.3,pan=-.5); heart(B+.1,3,.55,.34); B=T['turn']; put(creak(1.0,80,4),B+.15,.26); put(riser(1.2),B,.34); heart(B+.1,2,.65,.28)
for i,(n,ch) in enumerate((('holm',(110,116.5,155.6,233)),('axm',(103.8,110,146.8,220)),('jr',(98,103.8,138.6,207.7)),('emp',(92.5,98,130.8,196)))): B=T[n]; put(imp(1.0),B+.10,1.0); put(buzz(.07),B+.08,.24,fo=.02); put(sting(.9,ch),B+.10,.34); put(DG,B+.1,.5)
steel(T['axm']+.45,.3); pat(T['jr']+.35,.4); [put(tick(2600+90*i,.03),T['emp']+.2+.06*i,.14) for i in range(9)]
B=T['all']; put(choir(2.3,(110,130.8,164.8)),B,.18); [put(creak(.25,120+20*i,i+2),B+.08+.09*i,.18,pan=(-.4,.4)[i%2]) for i in range(5)]; drone(B,T['put'],.15,(46.2,49,69.3)); heart(B+1.3,2,.55,.36)
B=T['croup']; put(whoosh(.9,200,1600,.5),B,.35); put(riser(T['noface']+.44-B),B,.40); B=T['noface']; put(imp(1.4),B+.44,1.2); put(DG,B+.44,1.0); put(sting(1.2,(110,116.5,155.6,233,311)),B+.44,.46)
B=T['recall']; clocktick(B,6,4,.26); heart(B+.2,2,.55,.3); B=T['put']; put(whoosh(.3,400,4000),B+.42,.3); coin(B+.72,.5); put(woodknock(1,100),B+.72,1.3); put(imp(.9),B+.72,.9); gasp(B+.85,.25)
# ================= ДВАДЦАТЬ ШЕСТОЙ
B=T['jump']; rollfx(B-.45,B+.1,.36,6,.6); [ballhit(B+x/2.6,.9,(-.3,.3)[x%2]) for x in range(4)]; tens(B,T['b26']+.1,150,.20); put(riser(T['b26']+.34-B),B,.36)
for n,x in(('red1',.10),('blkh',.10)): B=T[n]; ballhit(B+x,1.3); put(imp(.6),B+x,.6); ballhit(B+x+.30,.6); put(boing(420,.2),B+x+.30,.16)
wrong(T['red1']+.12,.16); B=T['red2']; ballhit(B+.10,1.2); put(sting(1.0,(98,103.8,146.8,196)),B+.1,.26); [put(tick(1900,.03),B+.25+.17*i,.35) for i in range(5)]; heart(B+.1,2,.7,.22)
B=T['b26']; drop(B+.34,1.3,1); put(choir(1.0,(146.8,185,220,293.7)),B+.34,.12); cash(B+.40,.22); B=T['b26b']; put(imp(1.0),B+.06,.9); crowdfx(B,T['stand'],.5); gasp(B+.05,.4); [timp(B+.1+.16*i,.4) for i in range(3)]
B=T['win']; pong(B,(74,78,81,86,90),.07,.18); [coin(B+.03*i,.16,rg.uniform(-.5,.5)) for i in range(32)]; put(horn([293.7,370,440],.5,.8),B,.14)
# ================= РАСПЛАТА
B=T['stand']; put(powerdown(.6),B-.02,.4); drone(B,T['man'],.15,(46.2,49,69.3)); [put(creak(.3,90+14*i,i),B+.10+.06*i,.22,pan=(-.4,.4)[i%2]) for i in range(6)]; put(imp(1.0),B+.60,.9); put(DG,B+.60,.7)
clp=lambda x,g: [put(bandn(.13,700,3800)*np.exp(-tt(.13)*42)[:,None],x+.008*i,g,pan=p) for i,p in enumerate((-.5,-.15,.2,.5))]
B=T['clap']; [(clp(B+.02+.40*i,.95),put(imp(.4),B+.02+.40*i,.30)) for i in range(3)]; [clp(T['hatoff']+.25+.40*i,.42) for i in range(3)]
B=T['hatoff']; put(whoosh(.9,200,2400,.6),B+.55,.36); put(sting(1.4,(73.4,77.8,110,155.6)),B+.1,.24,fi=.3); put(riser(1.0),T['man']-1.0,.36)
B=T['man']; put(choir(1.7,(130.8,164.8,196)),B,.15); box(B+.25,(4,7,9,11,9,7),.13,.26); put(breath(.8,300,1500),B+.3,.35); B=T['smile']; box(B+.1,(4,7,11,12),.12,.30); put(drip(1300),B+.95,.2); put(sting(1.2,(98,103.8,146.8,196)),B+.95,.20,fi=.5)
drone(T['hatdn'],END,.17,(46.2,49,69.3)); B=T['hatdn']; put(whoosh(.9,200,1800,.9),B+.05,.5); put(riser(.95),B,.34); put(woodknock(1,75),B+.92,1.2); put(imp(1.0),B+.92,.9)
B=T['shade']; put(powerdown(.6),B+.05,.5); put(imp(1.4),B+.54,1.2); put(DG,B+.54,.9); put(sting(1.1,(110,116.5,155.6,233)),B+.54,.38)
B=T['hands']; heart(B,3,.6,.29); put(sq(700,.10),B+.35,.12); put(tick(2000,.03),B+.74,.4); teeth(B,1.6,.05,13); B=T['now']; put(whoosh(.35,600,5000),B+.15,.4); rollfx(B+.4,T['last'],.36,5); [boot(B+.15+.36*i,.22,-.4) for i in range(5)]; put(choir(1.8,(110,130.8,155.6)),B,.14)
# ================= финал без слов
B=T['last']; rollfx(B,B+2.95,.62,5,.55); put(riser(1.5),B+.05,.26); X=B+1.55; put(imp(1.4),X,1.2); put(DG,X,1.0); put(buzz(.10),X,.4,fo=.02); put(buzz(.4),X+.18,.14); put(sting(1.6,(110,116.5,155.6,233,311)),X,.50); heart(X+.35,2,.75,.22)
X=B+2.75; put(powerdown(.6),X,.6); drop(B+3.02,1.4,1); put(whisp(.4,33),B+3.1,.12)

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
_v=sband(V); _n=fs*(1-.90*duck)*.54+sband(bed)*(1-.62*duck); _r=lambda z,i,j: math.sqrt(float((z[i:j]**2).mean())+1e-12)
for w,a0,b0 in json.load(open(D+'/words.json')): i,j=int(a0*SR),int(b0*SR); q=9-20*math.log10(_r(_v,i,j)/_r(_n,i,j)) if j>i+400 else 0; i1,j1=max(0,i//441-4),j//441+3; G[i1:j1]=np.maximum(G[i1:j1],min(22,max(0,q+2)))
G=np.convolve(np.pad(G,7,'edge'),np.hanning(9)/np.hanning(9).sum(),'same')[7:-7]; dk=10**(-np.interp(np.arange(N),np.arange(len(G))*441,G)/20)[:,None]
FX=((fx-fs)*(1-.74*duck)+fs*(1-.90*duck)*dk)*.54; bed=bed*(.35+.65*dk); bed=bed*.8
mix=V*1.0+FX+bed*(1-.62*duck)
e_=int(END*SR); mix[e_-int(.02*SR):]*=0
import wave
x=np.tanh(mix*1.05)*.93; w=wave.open(D+'/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('mix.wav',len(x)/SR,'пик',np.abs(x).max())
import sys
if 'check' in sys.argv:   # запас голоса над эффектами в речевой полосе по словам, дБ
    import json
    def band(x): X=np.fft.rfft(x.mean(1)); f=np.fft.rfftfreq(len(x),1/SR); X[(f<300)|(f>4000)]=0; return np.fft.irfft(X,len(x))
    vb=band(V); nb=band(FX+bed*(1-.62*duck)); L=[]
    for w,a,b in json.load(open(D+'/words.json')): i,j=int(a*SR),int(b*SR); r=lambda z: np.sqrt((z[i:j]**2).mean()+1e-12); j>i+400 and L.append((round(20*math.log10(r(vb)/r(nb)),1),w,round(a,2)))
    print('медиана',sorted(L)[len(L)//2][0]); print(sorted(L)[:22])
