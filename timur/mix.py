# mix.py — сведение серии 18: голос + дойра, дутар, карнай, шаг-шорох, лебёдка, камера, репродуктор -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',mu='../murad/sfx/',my='../ceau/sfx/',ner='../nero/sfx/',q='../qin/sfx/',m='sfx/')
OFF={'my/key':.05,'q/shovel':.24,'mu/cup':.15,'m/stone':.68,'mu/tiles':.19}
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
# ================= Самарканд: дутар, дойра, карнай, хромой шаг
def dutar(f,d=1.1): x=pluck(f,d,.18); y=pluck(f*1.5,d,.18); z=pluck(f*1.003,d,.22); return x*.55+y*.22+z*.40
DS=[146.83*2**(k/12) for k in(-12,-7,-5,-2,0,2,3,5,7,9,10,12,14,15,17,19)]
def du(t0,notes,g=.2,dt=.2,bus=None,strum=True):
    for i,n in enumerate(notes):
        if n is None: continue
        x=dutar(DS[n]); b=fx if bus is None else bus; put(x,t0+i*dt,g*(1+.12*rg.normal()),pan=(-.2,.2)[i%2],bus=b,fo=.3); strum and put(x,t0+i*dt+.055,g*.35,pan=.1,bus=b,fo=.2)
def karnay(d,f=73.4):   # длинная труба
    t=tt(d); v=1+.006*np.sin(2*np.pi*5*t); ph=2*np.pi*np.cumsum(f*v*(1-.06*np.exp(-t*9)))/SR; x=sum(np.sin(ph*k)*w for k,w in((1,.7),(2,1),(3,.95),(4,.8),(5,.6),(6,.45),(7,.32),(8,.22),(9,.15))); return st(np.tanh(x*.55)*np.minimum(1,t*14)*np.minimum(1,(d-t)*7))
def drag(d=.55,lp=1700): t=tt(d); u=t/d; e=np.sin(np.minimum(1,u*1.02)*np.pi)**.8*(.62+.38*np.abs(np.sin(2*np.pi*15*t+3*u))); return (bandn(d,180,lp)*.8+bandn(d,1500,5200)*.22)*e[:,None]
def limpstep(t0,g=1,dr=.40,d=.55,cane=True,lp=700,pan=0):   # «шаг… и шорох»
    put(step(lp,.20),t0,g*1.05,pan=pan); put(DG,t0,g*.42,pan=pan,lp=900); put(drum(150,70,.16,26,.4),t0,g*.6,pan=pan); cane and put(woodknock(1,240),t0+.03,g*.34,pan=pan+.1); put(drag(d),t0+dr,g*.62,pan=pan-.1)
def camera(t0,d,g=.2,pan=0,bus=None):   # стрёкот кинокамеры
    if HAVE('cam'): t=t0; [put(s('m/cam'),t0+i*1.6,g*1.5,d=min(1.68,d-i*1.6),fi=.06,fo=.08,pan=pan,bus=fx if bus is None else bus) for i in range(int(d//1.6)+1) if d-i*1.6>.1]
    t=t0
    while t<t0+d: put(tick(1500+300*(rg.random()),.018),t,g*(.7+.3*math.sin(t*12)),pan=pan,bus=fx if bus is None else bus); t+=1/22
C['m/cam']=(lambda x:(lambda y:np.tanh(y/(np.sqrt((y**2).mean())*5)))(x[int(.7*SR):int(2.38*SR)]))(load(D+'/sfx/cam.mp3')) if HAVE('cam') else None
def ratchet(t0,d,r=11,g=.3): [put(clang(.10),t0+i/r,g*.5,lp=4200,pan=-.35) or put(woodknock(1,300),t0+i/r,g*.55,pan=-.35) for i in range(int(d*r))]
def flick(t0,n=1,g=.2): [put(buzz(.045),t0+.07*i,g,fo=.02) for i in range(n)]
def bones(t0,g=.3,n=4,f=900): [put(st(np.sin(2*np.pi*(f+260*rg.random())*tt(.07))*np.exp(-tt(.07)*70))+bandn(.07,900,5000)*np.exp(-tt(.07)*90)[:,None]*.6,t0+.07*i*rg.uniform(.7,1.3),g*(1-.12*i),pan=rg.uniform(-.3,.3)) for i in range(n)]
def radio(d): t=tt(d); return st(np.tanh(3*np.sin(2*np.pi*100*t)+1.2*np.sin(2*np.pi*200*t))*.25)+bandn(d,900,3200)*(.35+.25*np.sin(2*np.pi*3.1*t))[:,None]
def dove(d=.5,f=520): t=tt(d); return st(np.sin(2*np.pi*np.cumsum(f*(1+.10*np.sin(np.minimum(1,t/d)*np.pi)+.02*np.sign(np.sin(2*np.pi*24*t))))/SR)*np.sin(np.minimum(1,t/d)*np.pi)**.7)
# ================= фон
dr=s('my/drone'); L=len(dr); t=6.6
while t<END-1.0: put(dr,t,.18,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(st(np.sin(2*np.pi*41*tt(END))*(.6+.4*np.sin(2*np.pi*.11*tt(END)))),0,.05,fi=1,bus=bed)
def crick(d): t=tt(d); return st(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*((t*1.7)%1<.55)*.5+np.sin(2*np.pi*3650*t+1)*(np.sin(2*np.pi*24*t)>.2)*((t*1.25+.3)%1<.4)*.4)
for a,b,g in((11.3,15.7,.016),(31.0,43.4,.018),(50.3,62.6,.032),(85.2,87.2,.020)): put(crick(b-a),a,g,fi=.2,fo=.3,lp=6500,bus=bed)
for a,b,g in((7.46,11.2,.16),(20.52,23.3,.26),(44.92,50.2,.12),(50.24,62.66,.22),(62.66,64.6,.10),(65.72,66.8,.14),(85.16,87.3,.14)): put(s('rob/wind'),a,g,d=b-a,fi=.3,fo=.4,bus=bed)
for a,b,g in((23.3,26.96,.18),(76.2,82.8,.06)): put(s('st/fire'),a,g,d=min(b-a,3.9),fi=.2,fo=.4,lp=2600,bus=bed)
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); darb(.0,3.42,120,.42,'D.TKD.T.D.TKTKTK',.5); beat(.0,3.42,120,.16,'L.......L...L...',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.20,.9); put(karnay(1.2,73.4),4.22,.14,lp=2600)
put(clang(.8),4.62,.16); put(whoosh(.34,900,7000,.5),4.52,.26); put(sub(.8),5.38,.7); put(DG,5.38,1.0); put(clang(.7),5.38,.20,lp=3500); put(sub(.9),6.46,.75); put(DG,6.46,1.0); put(s('q/gong'),6.46,.42,d=1.6,fo=1.0); put(drag(.40),6.80,.42); put(whoosh(.42,200,2000),7.02,.30)
# ================= завязка: плита сдвигается
put(s('q/gong'),7.48,.14,d=1.6,fo=1.2,rate=.7,lp=1500); put(breath(.8,120,600),7.6,.14); [(put(s('ivan/impact'),x,g*.7,d=.6,fo=.4,lp=1600),put(DG,x,g),put(sub(.6,80,34),x,g*.8),put(crumbs(.6,16),x+.03,.30)) for x,g in((8.48,.70),(8.96,.95))]; put(riser(.5),9.0,.20)
put(s('m/stone'),9.42,.85,d=1.75,fo=.3) if HAVE('stone') else put(grind(.9),9.5,.5); put(grind(.75),9.56,.30); put(crumbs(.8,30),9.66,.34); put(sub(.7,70,32),10.30,.5); put(whoosh(.3,300,2600,.7),10.20,.16); put(breath(.32,700,3400),10.78,.18); put(sting(.6,(82,87,123,174)),10.62,.12)
# ================= Самарканд 1941
W('samar',.34,d=.7,lo=150,hi=1800); du(11.28,[4,None,7,8,None,10,8,7,None,8,11,None],.25,.19); darb(11.28,13.5,96,.26,'D..KT..KD.D.T..K'); [put(gull(.4,f),x,g,pan=p) for x,f,g,p in((11.7,1900,.05,-.5),(12.9,2100,.04,.5))]; put(s('mao/flock'),11.35,.16,d=1.4,fo=.5); [put(bell(1500+90*i,.4,10),12.1+.55*i,.04,pan=.4) for i in range(3)]
W('oper',.30); camera(13.66,2.05,.24,.1); put(pop(500),14.92,.18); put(boing(300,.2),14.90,.08); du(13.75,[4,7,8,11],.13,.24); put(tick(1200,.06),14.75,.12)
W('sci',.20); [put(step(1300,.11),x,.26,pan=(-.2,.2)[i%2]) for i,x in enumerate(np.arange(15.84,18.3,.17))]; put(s('my/creak'),16.1,.07,d=.8,rate=1.7,fo=.3); [put(clink(1900,.2),x,.05,pan=.3) for x in(16.3,16.95,17.6)]; put(sting(1.4,(110,116.5,155.6,233)),16.9,.09,fi=.2); put(DG,17.32,.5)
# рисунок: башни из голов
put(s('my/paper'),18.36,.30,a=1.5,d=.4,fo=.2); put(s('my/marker'),18.44,.18,d=.6,fo=.2)
for i in range(9): x=18.38+.10+.115*i+.17; put(woodknock(1,190+24*i),x,.42,pan=.2); put(pop(260+34*i),x,.24,pan=.2); i%2 and put(splat(),x+.02,.12)
for i in range(17): x=18.38+1.05+.030*i+.17; put(woodknock(1,330+18*i),x,.22,pan=.25*(-1)**i)
put(whoosh(.7,200,2200,.7),19.42,.34); [put(scratch(.09,60+i),18.5+.37*i,.22,pan=-.3) for i in range(3)]; put(DG,20.12,.7)
W('field',.36); put(karnay(1.5,65.4),20.62,.17,lp=2400); put(karnay(1.2,98),20.75,.09,lp=2400,pan=.3); put(DG,20.60,.9); [put(tick(1600+30*i,.03),21.27+i*.036,.05,pan=(-.4,.4)[i%2]) for i in range(28)]; put(DG,22.30,1.0); put(sub(.9),22.30,.7); [put(gull(.35,760),x,.10,pan=p,lp=2400) for x,p in((21.0,-.5),(21.35,.4),(22.6,.5))]; put(growl(.5,90),22.65,.05)
H('limp',.4); limpstep(23.30+.36,1.0,.12,.48); limpstep(23.30+.36+1.02,.0) if 0 else None; put(sting(1.0,(73.4,77.8,110,155.6)),23.4,.12)
put(whoosh(.45,150,1800,.6),24.44,.34); put(DG,24.62,.8); put(CR(.3),25.12,.16); put(CR(.2),25.55,.12); put(s('my/marker'),25.70,.34,d=.45,fo=.1); put(DG,25.74,.9); put(sub(.7),25.74,.6); put(sting(1.1,(92,98,138,196)),25.74,.20); put(s('pet/heart'),25.9,.26,d=.9,fo=.2)
# ================= правило
put(s('pet/heart'),27.0,.42,d=1.7,fo=.2); [put(scratch(.24,70+i),27.35+.42*i,.18) for i in range(3)]; put(crumbs(.8,18),27.4,.12); put(DG,28.64,.8); put(sub(.7),28.64,.5); put(whoosh(.30,250,2600,.9),29.60,.44); put(s('ivan/impact'),29.87,.78,d=.9,fo=.6); put(DG,29.87,1.0); put(sub(1.2,110,30),29.87,.95); put(woodknock(1,120),29.87,.6); put(crumbs(.9,40),29.89,.40); put(s('q/gong'),29.87,.30,d=1.2,fo=.9,rate=.8,lp=1800)
# ================= чайхана
W('chai',.22); du(31.02,[8,None,7,5,None,7,4,None,5,3],.20,.19); darb(31.02,32.9,92,.20,'D...T..KD.D.T...'); put(bubble(1.4,3),31.1,.07); [put(dove(.4,f),x,.05,pan=-.5) for x,f in((31.3,560),(31.75,540),(32.5,570))]; put(clink(2500,.3),31.7,.10); put(gulp(250),32.02,.20)
put(CR(.35),33.12,.26); put(s('my/paper'),33.20,.44,a=1.4,d=.7,fo=.3); put(s('my/creak'),33.20,.14,d=.5,rate=1.5,fo=.2); put(woodknock(1,140),33.76,.34); put(crumbs(.4,10),33.8,.14); put(CR(.42),34.15,.40); put(whoosh(.4,600,5000,.5),34.14,.14); du(33.0,[4,None,6,None,5,None,3],.16,.28); put(whisp(1.0,6),33.9,.05)
put(sub(.8,70,30),35.02,.5); put(sting(1.2,(82,87,123,174)),35.05,.13); put(whisp(1.1,11),35.1,.06,pan=-.3); [put(pop(330),x,.10) for x in(35.2,35.6)]
# рисунок: война из гроба
put(s('my/paper'),36.28,.26,a=1.5,d=.3,fo=.1); put(woodknock(1,90),36.32,.4); put(s('ivan/impact'),36.50,.62,d=.6,fo=.4); put(DG,36.50,1.0); put(s('my/creak'),36.46,.24,d=.35,rate=1.7,fo=.1); put(karnay(.9,98),36.58,.17,lp=3000); put(growl(1.0,58),36.6,.16); [put(clang(.35),x,.10,pan=p) for x,p in((36.75,-.5),(36.95,.5),(37.2,-.3))]; put(s('ivan/hooves'),36.72,.30,d=.85,fo=.2,rate=1.2); beat(36.55,37.55,150,.42,'L..LL.L.L..LL.LL')
[put(woodknock(1,200),x,.10) for x in(37.96,38.42)]; put(CR(.2),37.9,.12); put(CR(.2),38.36,.10); du(37.7,[5,None,3,None,4],.15,.21); put(gulp(230),38.55,.10); put(bubble(.8,9),37.7,.05)
put(sting(1.9,(65.4,69.3,98,138.6)),38.82,.17,fi=.5); put(s('pet/heart'),39.0,.34,d=1.5,fo=.2); put(clink(2100,.7),39.86,.10); put(DG,39.98,.75); put(sub(.9,64,28),39.98,.6); put(flies(.8),39.0,.012)
def laugh(t0,n,f,g):   # мультяшный смех
    for i in range(n): m=tt(.10); q=f*(1.1-.04*i)*(1+.25*np.sin(m/.10*np.pi)); ph=2*np.pi*np.cumsum(q)/SR; put(st(np.tanh(2.2*np.sin(ph)+.8*np.sin(2*ph))*np.sin(m/.10*np.pi)),t0+.14*i,g*(1-.05*i),lp=2600)
laugh(40.70,3,230,.07); laugh(41.66,2,210,.04); put(boing(260,.2),40.72,.08); du(40.7,[8,7,8,10],.15,.13)
put(tick(900,.08),41.76,.4); camera(41.78,1.7,.34,0); put(tick(1500,.05),43.36,.3); put(gulp(240),42.95,.08); put(clink(2300,.4),42.75,.07)
# ================= вскрытие
W('lift',.24,lo=100,hi=1200); ratchet(43.52,1.36,9,.40); put(s('my/creak'),43.6,.26,d=1.2,rate=.6,fo=.3); put(s('m/stone'),43.55,.42,d=1.0,fo=.4,rate=.9) if HAVE('stone') else None; put(crumbs(1.0,30),43.7,.26); [put(breath(.25,250,1100),x,.22,pan=-.4) for x in(43.75,44.35)]; put(whoosh(1.0,60,500,.6),43.9,.30); put(whisp(.8,31),44.2,.06)
flick(45.02,3,.16); flick(45.36,2,.14); put(tick(500,.1),45.53,.3); put(shatter(.4),45.53,.34); put(buzz(.18),45.35,.10,fo=.05); put(sub(1.0,60,26),45.55,.9); put(DG,45.55,.8); [put(pop(620+60*i),45.68+.07*i,.13,pan=-.5+.25*i) for i in range(5)]; put(breath(.3,600,3000),45.70,.18); [put(pop(900),x,.07) for x in(45.70,45.76)]; put(tick(1700,.05),46.0,.5); flick(46.02,2,.07)
put(sting(1.2,(73.4,77.8,110,155.6)),46.5,.18); put(DG,47.06,.7); put(sub(.8),47.06,.6); bones(47.66,.34,3,620); put(CR(.15),47.70,.08); [put(tick(2600,.02),47.74+.045*i,.12,pan=.3) for i in range(5)]
put(s('my/marker'),47.98,.40,d=.42,fo=.1); put(DG,48.04,.9); put(sub(.6),48.04,.5); put(drag(.3),48.38,.14); bones(48.2,.16,2,500)
put(sting(1.2,(92,98,138,196)),48.86,.24); put(DG,49.0,1.0); put(s('ivan/impact'),49.0,.42,d=.6,fo=.4); [put(breath(.28,500,2800),x,.20,pan=p) for x,p in((48.92,-.4),(49.02,.4))]; camera(49.2,.95,.18,.3); bones(49.5,.12,3,700)
# ================= сторож
put(s('q/gong'),50.26,.22,d=1.8,fo=1.2,rate=.7,lp=1500); put(breath(.9,120,700),50.45,.26); put(breath(.7,120,600),51.25,.18); [put(pop(1200),x,.04,pan=-.3) for x in(50.9,51.5)]; limpstep(51.86,.30,.34,.4,False,360,.4); put(breath(.25,700,3000),51.98,.18)
limpstep(52.79,.95,.71,.55,True,500,.35); put(s('pet/heart'),53.1,.44,d=1.15,rate=1.1,fo=.1); flick(52.82,4,.05); put(sting(1.0,(82,87,123,174)),53.4,.14); put(gulp(300),54.05,.16)
limpstep(54.62,1.15,.68,.58,True,520,0); put(sub(.6,70,30),54.62,.6); limpstep(56.08,1.10,.0,.10,True,520,0); put(s('pet/heart'),54.9,.40,d=1.2,rate=1.15,fo=.1); put(karnay(1.2,49),54.5,.06,lp=600)
put(whoosh(.8,60,700,.5),56.18,.30); limpstep(56.20+.28,1.0,.10,.40,True,500); limpstep(56.20+1.14,1.1,.05,.24,True,500); put(sting(1.4,(65.4,69.3,98,138.6)),56.4,.22,fi=.1); put(riser(.8),56.85,.34); put(bell(1760,.5,9),57.14,.08); put(DG,57.14,.8)
# ================= погоня
darb(57.68,61.95,154,.62,'D.TKD.TKDKTKD.TK',.30); beat(57.68,61.95,154,.44,'L...L..LL...L.H.',.0); [put(dutar(DS[n],.5),57.70+.195*i,.17,pan=(-.3,.3)[i%2]) for i,n in enumerate((4,4,7,4,8,4,7,6,4,4,7,4,10,8,7,6,4,8,11,8,7))]; put(karnay(.7,146.8),58.98,.08,lp=3200); put(karnay(.9,155.6),60.32,.09,lp=3200)
runsteps(57.70,58.96,5.2,.42,lp=1400); put(pant(4.1,5.4),57.7,.20,fi=.05,fo=.2); runsteps(60.32,62.6,5.4,.40,lp=1400); runsteps(58.98,60.28,5.2,.12,lp=900)
[limpstep(58.0+.52*i,.30,.10,.26,True,420,.3) for i in range(2)]; [(limpstep(58.96+.15+.66*i,.95,.08,.36,True,480),put(DG,58.96+.15+.66*i,.5)) for i in range(2)]
[W(n,.42) for n in('run1','run2','run3')]
for i,x in enumerate((60.32,60.80,61.28)): put(tick(700,.1),x,.5); put(buzz(.24),x,.10+.03*i,fo=.08); put(sting(.5,(92*1.06**i,98*1.06**i,138*1.06**i,196*1.06**i)),x,.18+.06*i); put(DG,x,.8+.1*i); put(woodknock(1,230),x+.05,.4,pan=.2)
put(growl(.5,70),61.55,.10); put(whoosh(.34,200,3400,.8),61.96,.46); put(whoosh(.22,600,6000,.6),62.36,.52); put(CR(.2),62.40,.24); put(sting(.6,(98,104,147,208)),62.0,.24)
# ================= дверь
put(s('my/creak'),62.68,.22,d=.28,rate=1.8,fo=.05); put(whoosh(.26,150,1600,.9),62.74,.36); put(s('ivan/impact'),63.00,.62,d=.6,fo=.4); put(woodknock(1,85),63.00,1.1); put(DG,63.00,1.0); put(sub(.8),63.00,.7); put(crumbs(.6,22),63.03,.32); put(grind(.2),63.28,.24); put(woodknock(1,120),63.44,1.0); put(clang(.6),63.45,.24,lp=3600); put(pant(1.0,4.6),63.55,.24,fi=.05,fo=.3); limpstep(64.02,.55,.10,.24,True,420); put(s('pet/heart'),63.9,.46,d=.65,rate=1.25,fo=.1)
# ================= утро
W('dawn',.26,d=.8,lo=200,hi=2600); [put(bell(f,1.8,2.4),x,.10) for x,f in((64.68,587),(64.72,880),(65.0,1174))]; du(64.7,[4,8,11,None,10],.15,.17); [put(gull(.3,2300),x,.05,pan=p) for x,p in((64.9,-.5),(65.3,.4))]; put(s('mao/chirp'),64.8,.16,d=.9,fo=.4)
put(s('my/creak'),65.72,.26,d=.4,rate=1.2,fo=.1); put(woodknock(1,130),66.04,.24); put(DG,66.12,.6); put(sting(.8,(82,87,123,174)),66.14,.18); put(drag(.3),66.4,.16)
W('speaker',.30); put(s('mao/flock'),66.84,.34,d=1.2,fo=.5); put(radio(1.35),67.02,.20,fi=.02,fo=.1); put(tone(.35,1050),67.02,.05); put(tick(900,.08),67.0,.5); [put(sub(.2,140,90),67.02+.155*i,.24) for i in range(6)]
put(s('q/gong'),68.36,.42,d=1.6,fo=1.0,rate=.6,lp=1500); put(DG,68.42,1.0); put(sub(1.4,90,26),68.42,1.0); put(sting(1.6,(73.4,77.8,110,146.8)),68.44,.24); put(radio(1.6),68.30,.07,fo=.4,lp=2200); t_=tt(1.55); put(st(np.sin(2*np.pi*np.cumsum(330+150*np.sin(np.pi*t_/1.5)**2)/SR)*.5+np.sin(4*np.pi*np.cumsum(330+150*np.sin(np.pi*t_/1.5)**2)/SR)*.25),68.46,.09,fi=.3,fo=.4,lp=1800)
# ================= плёнка
put(tick(700,.09),70.06,.4); [put(drip(f,.35),x,.16,pan=p) for x,f,p in((70.2,900,-.3),(70.65,1050,.3),(71.1,860,0),(71.4,980,.2))]; put(bandn(.5,400,2600)*np.sin(np.linspace(0,np.pi,int(.5*SR)))[:,None],70.1,.16); put(buzz(1.5),70.08,.018); put(breath(.3,600,3000),70.95,.18); put(sub(.6,70,30),70.98,.5)
put(tick(900,.08),71.60,.5); camera(71.62,4.5,.20,0); put(DG,71.62,.6); du(71.8,[3,None,4,None,3,None,1],.10,.24); put(sting(2.6,(65.4,69.3,98,138.6)),73.6,.18,fi=.6); put(bell(1568,1.4,4),73.45,.10); put(whoosh(.8,200,2600,.6),74.15,.14); put(gulp(260),75.78,.40); put(gulp(240),76.0,.28); [put(drip(1200,.3),74.86+.12*i,.10) for i in range(3)]; put(DG,74.84,.9); put(sub(.9,64,28),74.84,.7); put(clink(2300,.6),76.0,.24); put(tick(600,.09),76.10,.4)
# ================= лицо
du(76.3,[0,None,3,None,4,None,3,None,1],.15,.24); [(put(splat(),76.20+.12+.26*i,.20,pan=.2),put(CR(.12),76.18+.12+.26*i,.12)) for i in range(7)]; put(s('my/creak'),77.0,.05,d=.9,rate=.8,fo=.3)
for x,g in((78.46,.85),(79.38,.95),(80.30,1.1)): put(DG,x+.10,g*.8); put(sub(.5),x+.10,g*.5); put(whoosh(.25,200,2600,.8),x-.18,.26)
put(splat(),78.62,.44); put(splat(),78.80,.30); put(CR(.3),78.6,.24); put(scratch(.5,81),79.48,.40); put(bandn(.5,200,1500)*np.sin(np.linspace(0,np.pi,int(.5*SR)))[:,None],79.46,.24); put(crunch(.12,600,3000),80.44,.26); put(crunch(.12,700,3200),80.62,.26); put(woodknock(1,320),80.92,.34); put(sting(.7,(92,98,138,196)),80.92,.22)
put(tone(1.3,2700)*np.linspace(.2,1,int(1.3*SR))[:,None],81.45,.012,fo=.1); put(s('pet/heart'),81.45,.55,d=1.35,rate=1.25,fo=.1); put(breath(.4,700,3400),81.50,.20); put(whoosh(1.2,80,1400,.85),81.45,.34); put(riser(.7),82.18,.24)
put(s('my/creak'),82.9,.24,d=.9,rate=.7,fo=.2); put(grind(.7),82.92,.16); put(whoosh(.2,300,4000,.9),83.66,.4)
for i,x in enumerate((83.88,84.20,84.48)): put(s('ivan/impact'),x,.55+.08*i,d=.30,fo=.15); put(DG,x,1.0); put(sting(.4,(92,98,138,196)),x,.26); put(tick(900,.05),x,.4); put(sub(.4),x,.7)
put(sting(1.4,(65.4,69.3,98,138.6)),84.55,.20,fo=.4); put(s('q/gong'),84.6,.22,rate=.6,d=1.4,fo=1.0,lp=1100)
# ================= финал без слов
put(s('pet/heart'),85.3,.40,d=1.9,rate=1.0,fo=.1); limpstep(85.50,.80,.34,.44,True,480,.35); put(breath(.3,600,3000),85.56,.14); limpstep(86.10,1.0,.0,.12,True,500,.2); put(CR(.25),86.42,.18); put(splat(),86.63,.24); put(DG,86.63,1.0); put(sub(.9,72,26),86.63,.9); put(sting(1.0,(92,98,138,196)),86.66,.30,fo=.2); put(whisp(.5,41),86.8,.10,pan=.4); put(bell(1760,.5,9),87.08,.12); put(riser(.75),86.72,.40,fo=.01); put(s('ivan/impact'),87.48,.85,d=.5,fo=.3); put(sub(.6,120,30),87.48,1.0); put(DG,87.48,1.0,d=.55,fo=.3); put(drag(.38),87.62,.30,fo=.05)
v=load(D+'/voice_fast.mp3'); V=np.zeros((N,2),np.float32); V[:min(N,len(v))]=v[:N]
env=np.abs(V).max(1); k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same'); q=np.minimum(1,env/.045); al=math.exp(-1/(.16*SR)); 
b=np.maximum.reduceat(q,np.arange(0,N,441)); e=np.zeros(len(b)); c=0
for i,x in enumerate(b): c=max(x,c*math.exp(-441/SR/.32)); e[i]=c
e=np.roll(e,-7); e[-7:]=0   # приглушение начинается за 70 мс до слова
duck=np.interp(np.arange(N),np.arange(len(b))*441,e)[:,None]
def sband(x):   # речевая полоса 300–4000 Гц (под голосом глушится сильнее остального)
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR); g=1/(1+(300/np.maximum(f,1))**6)/(1+(f/4000)**6); return np.fft.irfft(X*g[:,None],len(x),axis=0).astype(np.float32)
fs=sband(fx)
import json; G=np.zeros(len(b))   # автоподстройка: где слово тонет в эффектах — речевая полоса эффектов ещё тише (до −9 дБ)
_v=sband(V); _n=fs*(1-.82*duck)*.80+sband(bed)*(1-.30*duck); _r=lambda z,i,j: math.sqrt(float((z[i:j]**2).mean())+1e-12)
for w,a0,b0 in json.load(open(D+'/words.json')): i,j=int(a0*SR),int(b0*SR); q=6-20*math.log10(_r(_v,i,j)/_r(_n,i,j)) if j>i+400 else 0; i1,j1=max(0,i//441-4),j//441+3; G[i1:j1]=np.maximum(G[i1:j1],min(9,max(0,q)))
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
