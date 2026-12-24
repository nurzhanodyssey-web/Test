# mix.py — сведение серии 16: голос + китайские барабаны, цинь, колокола + ~170 звуков -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',my='../ceau/sfx/',ner='../nero/sfx/',q='sfx/')
OFF={'my/key':.05,'q/shovel':.24}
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
# ================= фон
dr=s('my/drone'); L=len(dr); t=6.4
while t<END-1.0: put(dr,t,.20,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(st(np.sin(2*np.pi*41*tt(END))*(.6+.4*np.sin(2*np.pi*.11*tt(END)))),0,.05,fi=1,bus=bed)
def crick(d): t=tt(d); return st(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*((t*1.7)%1<.55)*.5+np.sin(2*np.pi*3650*t+1)*(np.sin(2*np.pi*24*t)>.2)*((t*1.25+.3)%1<.4)*.4)
def cic(d): t=tt(d); return bandn(d,3800,7600)*(.55+.45*np.sin(2*np.pi*44*t))[:,None]*(.7+.3*np.sin(2*np.pi*.7*t))[:,None]
for a,b,g in((34.42,38.2,.028),(50.92,58.9,.026)): put(crick(b-a),a,g,fi=.3,fo=.4,lp=6500,bus=bed)
for a,b,g in((6.65,11.5,.030),(43.62,49.1,.055)): put(cic(b-a),a,g,fi=.15,fo=.2,bus=bed)
for a,b,g in((11.5,17.0,.24),(57.7,59.8,.24),(75.0,77.1,.10)): put(s('rob/wind'),a,g,d=b-a,fi=.4,fo=.5,bus=bed)
put(bandn(15.3,60,420),59.75,.05,fi=.6,fo=.5,bus=bed)
# ================= рулетка
put(s('ivan/spin'),0,.46,d=3.7,fo=.5); beat(.0,3.42,124,.24,'L..HM..HL.LHM.HH',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(DG,4.30,.9); put(s('q/gong'),5.16,.55,d=2.2,fo=1.2); put(sub(.8),5.18,.7); put(DG,5.18,1.0); put(clang(.6),5.62,.10); put(whoosh(.5,200,2000),6.38,.36)
# ================= завязка
put(s('ivan/hooves'),6.60,.42,d=1.9,fi=.05,fo=.35); put(cartfx(2.0),6.60,.40,fi=.06,fo=.3); H('road',.55); put(DG,6.62,.8); [put(DG,x,.45) for x in(7.44,8.28)]; put(bell(392),6.66,.10)
put(s('rob/splash'),8.40,.42,d=.5,rate=.75,fo=.25,lp=2200); put(crunch(.22,150,1400),8.40,.35); put(flies(2.4),8.34,.16,fi=.08,fo=.5); put(sting(1.0,(98,104,147,208)),8.42,.13); H('ask',.4); put(DG,9.36,.5); put(whoosh(.35,200,1400),9.75,.14); put(riser(.62),10.02,.20)
put(clang(1.0),10.70,.42); put(clang(.7),10.74,.25,rate=1.18,pan=.3); put(s('ivan/impact'),10.70,.60,d=.7,fo=.4); put(DG,10.70,1.0); [put(whoosh(.20,600,4500,.8),10.52,.40,pan=p) for p in(-.6,.6)]
W('china',.38,d=.8,lo=120,hi=1400); put(s('q/gong'),11.52,.42,fo=1.5,lp=2600); beat(11.55,16.95,84,.36,'L.....L...H.M...',.0); qin(11.95,[5,None,7,8,None,7,5,3],.15,.30); put(s('rob/wind'),11.5,.22,d=2.6,fo=.6)
W('pal',.36); put(whoosh(2.2,90,800,.5),14.5,.20); [put(tick(1500+60*i,.04),14.62+i*.105,.05,pan=(-.4,.4)[i%2]) for i in range(20)]; put(DG,16.55,.5)
# карта «в пейнте»
put(s('my/paper'),16.98,.34,a=1.5,d=.5,fo=.2); put(s('my/marker'),17.04,.30,d=1.0,fo=.2); [put(pop(420+26*i),17.05+.80*(i/18)**.8,.11,pan=.6*math.sin(i*2)) for i in range(18)]
for i,(a,b) in enumerate(zip((.22,.52,.80,1.06),(.52,.80,1.06,1.32))): put(boing(300+50*i,b-a),17.02+a,.16); put(pop(260),17.02+b,.26)
put(bell(1046,.8,6),17.85,.09); put(bandn(.62,3800,9500),18.62,.10,fi=.05,fo=.18); [put(pop(900+60*i),18.44+.05*i,.07,pan=(-.5,.5)[i%2]) for i in range(8)]
# ================= страх
H('throne',.7); put(DG,19.16,.9); put(s('st/fire'),19.14,.18,d=2.2,fi=.2,fo=.2,lp=2600); put(sting(1.7,(73.4,77.8,110,155.6)),19.2,.12,fi=.2); [put(DG,x,.4) for x in(20.0,20.8)]; put(s('my/creak'),20.12,.10,rate=.8,d=.8,fo=.3); put(riser(.9),20.36,.16)
put(sub(1.4,70,28),21.29,.85); [put(bandn(.20,300,2600)*np.exp(-tt(.20)*16)[:,None],21.22+.12+.085*i,.30,pan=-.5+.25*i) for i in range(5)]; put(sting(1.2),21.35,.17); put(s('pet/heart'),21.3,.45,d=1.0,fo=.2)
put(s('st/fire'),22.22,.24,d=1.6,fi=.05,fo=.2); put(s('rob/splash'),22.42,.30,d=1.1,rate=.62,fo=.4,lp=1800); put(bell(1318,1.2,4),22.44,.05); [put(drip(300+70*(i%4),.3),22.55+.13*i,.13,pan=(-.4,.4)[i%2]) for i in range(8)]; put(whoosh(.4,200,1800),22.02,.22)
put(s('my/paper'),23.74,.26,a=1.5,d=.4,fo=.15); put(boing(260,.2),23.80,.12)
for i,a in enumerate((.30,.58,.86)): put(gulp(250-25*i),23.78+a,.60); put(st(np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(620-120*i,330-70*i,int(.12*SR)))/SR))*.3),23.78+a+.05,.10)
put(st(np.sin(2*np.pi*np.cumsum(430*np.exp(-tt(.5)*2.2)*(1+.10*np.sin(2*np.pi*9*tt(.5))))/SR)*np.minimum(1,(.5-tt(.5))*8)),24.76,.12); [put(bell(1568+180*i,.35,12),24.72+.10*i,.045,pan=(-.5,.5)[i%2]) for i in range(5)]
# ================= правило
put(whoosh(.36,150,1500,.85),25.30,.42); put(s('q/gong'),25.60,.54,fo=1.8); put(sub(1.0,90,30),25.62,.7); put(DG,25.62,.7); put(s('ivan/impact'),25.62,.22,d=.6,fo=.3)
put(bandn(.16,200,2600)*np.exp(-tt(.16)*26)[:,None],26.86,.45); put(breath(.4,500,2600),26.80,.14); put(s('pet/heart'),26.8,.50,d=2.3,fo=.3); [(put(DG,x,1.0),put(sub(.7),x,.6),put(s('ivan/impact'),x,g,d=.5,fo=.3)) for x,g in((26.92,.35),(27.70,.30),(27.93,.55))]
# театр теней
W('leak',.24); put(cur_:=bandn(.4,900,5000)*np.sin(np.linspace(0,np.pi,int(.4*SR)))[:,None],28.98,.18); put(whisp(1.35),29.12,.30,pan=-.25); put(pop(520),29.68,.24); qin(29.05,[3,None,4,None,2],.13,.34); put(s('my/creak'),29.95,.10,rate=1.5,d=.5,fo=.2)
H('deny',.45); beat(30.90,32.45,132,.34,'H.HHH.HHH.HHH.HH',.5,.5); [put(whoosh(.14,500,3000,.5),30.98+.25*i,.12,pan=(-.4,.4)[i%2]) for i in range(5)]; put(sting(1.1,(98,104,147,208)),31.28,.15); put(riser(.75),31.72,.24)
put(s('q/gong'),32.48,.30,d=1.6,fo=1.0,rate=.85); put(s('ivan/impact'),32.50,.50,d=.6,fo=.5); put(DG,32.50,1.0); put(sub(1.1),32.50,.7); put(whoosh(.85,300,6000,.6),32.72,.50); put(clang(1.2),32.86,.10,hp=2500)
for i,x in enumerate((33.02,33.16,33.30,33.44,33.72)): put(DG,x,.75+.05*i); put(drum(760,420,.10,45,.8),x+.02,.40,pan=(-.4,-.2,.2,.4,0)[i]); put(s('my/fall'),x+.10,.14,d=.4,fo=.2)
put(sub(1.0,60,28),33.74,.5)
# ================= ужин
W('supper',.22); put(s('cal/steps'),34.46,.34,d=2.9,fo=.3,lp=3200); put(s('st/fire'),34.42,.17,d=3.2,fi=.2,fo=.5,lp=3000); qin(34.6,[5,None,6,None,4,None,3,None,2],.14,.32); [put(bell(2093,.4,14),x,.022) for x in(34.9,35.5,36.1,36.7)]; H('tocar',.3); put(s('pet/heart'),36.5,.30,d=2.6,fo=.3)
CUR=lambda x,g,d=.5: put(bandn(d,700,5200)*(np.sin(np.linspace(0,np.pi,int(d*SR)))**1.3)[:,None],x,g)
CUR(37.78,.34,.6); put(sting(1.5,(92,98,138,196)),37.92,.17,fi=.05); put(sub(1.0,64,30),38.02,.55); put(breath(.7,250,1500),38.1,.16)
put(bell(1174,.7,9),39.24,.13); put(tick(2300,.06),39.24,.22); put(whoosh(.55,200,2000,.6),39.28,.26); CUR(39.76,.36,.42); put(DG,40.02,.5)
H('oldh',.5); put(DG,40.16,.6); put(s('my/creak'),40.4,.20,d=1.1,rate=.7,fo=.4); [put(tick(900,.05),x,.13) for x in(40.7,40.86,41.1)]; put(sting(1.4,(82,87,123,174)),40.2,.10)
put(whoosh(.4,300,3500,.75),41.48,.30); put(s('ivan/impact'),41.76,.45,d=.7,fo=.4); put(sub(.8),41.76,.5); put(bell(1568,1.0,6),42.32,.13); put(tick(3000,.05),42.38,.10); put(sting(1.2),42.68,.19); put(DG,42.68,.7); put(riser(.8),42.82,.13)
# ================= жара
put(tone(.9,2950)*np.linspace(.2,1,int(.9*SR))[:,None],43.62,.022,fo=.2); put(s('ivan/hooves'),43.62,.18,d=1.0,fo=.3,lp=1800); put(cartfx(1.0,.7),43.62,.22,fo=.25,lp=1800); put(sub(1.0,60,30),43.62,.4)
put(flies(4.7,4),44.5,.15,fi=.2,fo=.4); [put(bandn(.16,900,4600)*np.sin(np.linspace(0,np.pi,int(.16*SR)))[:,None],44.62+.2*i,.24) for i in range(3)]; put(bandn(.12,200,2200)*np.exp(-tt(.12)*30)[:,None],45.22,.30); put(boing(180,.25),45.22,.07); qin(44.5,[2,None,1,None,0],.13,.30)
W('fcart',.32); put(cartfx(1.45,1.5),45.88,.55,fi=.06,fo=.08); put(s('cal/steps'),45.9,.34,d=1.3,rate=1.35,fo=.15,lp=3500); put(drum(210,90,.4,11,.7),47.18,.75); put(s('my/creak'),47.18,.36,d=.6,rate=1.2,fo=.25); put(s('rob/splash'),47.22,.28,d=.4,rate=.8,fo=.2,lp=2400); [put(crunch(.12,200,1600),47.24+.09*i,.16) for i in range(3)]
put(s('pet/heart'),47.9,.55,d=1.3,fo=.1); put(riser(1.15),47.92,.34); put(tone(1.15,1900)*np.linspace(.1,1,int(1.15*SR))[:,None],47.92,.018)
CUR(48.98,.30,.4); put(sub(1.6,64,26),49.10,.85); put(s('q/gong'),49.84,.24,d=1.2,fo=.8,rate=.7,lp=1500); put(DG,49.84,.9); put(sting(1.2,(82,87,123,174)),49.90,.13); put(s('my/creak'),49.80,.26,d=.5,rate=.75,fo=.2); [put(gulp(330),49.2+.27*i,.10,pan=.4) for i in range(2)]; put(tick(1900,.05),50.44,.18,pan=.4); put(flies(1.6,7),49.2,.08,fi=.1,fo=.3)
# ================= «чем пахнет?»
put(s('st/fire'),50.95,.07,d=4.8,fi=.3,fo=.3,lp=2000)
for i,x in enumerate(np.arange(51.02,52.36,.323)): put(step(700,.16),x,.46+.09*i,pan=(-.12,.12)[i%2]); put(LOW,x,.10+.05*i)
put(s('my/creak'),51.3,.10,d=.9,rate=1.6,fo=.3); H('whatsm',.7); put(DG,52.46,.7); put(sting(1.0),52.5,.12); put(breath(.55,300,1500),52.50,.20,pan=.35); put(s('pet/heart'),52.6,.34,d=3.0,fo=.3)
put(s('rob/splash'),53.72,.34,d=.35,rate=1.1,fo=.2,lp=2600); put(boing(220,.24),53.66,.13); [put(drip(1100+150*i,.2),53.95+.33*i,.06) for i in range(3)]; H('smart',.35); put(bandn(.34,400,3600)*np.sin(np.linspace(0,np.pi,int(.34*SR)))[:,None],55.60,.34); put(sub(.6),55.74,.4)
qin(56.0,[5,7,8,10],.15,.16); put(bell(784,1.4,4),56.06,.10); put(tick(2100,.06),56.42,.18); put(bell(1174,.6,10),56.44,.09); put(DG,56.0,.5)
# ================= гробница
put(s('my/boom'),57.80-.55,.42); put(s('q/gong'),57.80,.30,rate=.72,fo=1.6,lp=2200); H('tomb',.6); [put(DG,x,.6) for x in(58.5,59.1)]; put(s('cal/steps'),57.9,.24,d=1.8,fo=.3,lp=2600); put(s('st/fire'),57.8,.2,d=1.9,fi=.1,fo=.3,lp=3200)
put(s('rob/splash'),59.80,.24,d=1.2,rate=.5,fo=.5,lp=1500); [put(bell(f,1.8,2.6),59.76+.17*i,.055,pan=(-.5,.5)[i%2]) for i,f in enumerate((1318,1568,1760,2093,1760,2349,2637,2093))]; put(whoosh(1.2,100,1200,.5),59.7,.24); put(tone(1.5,220),59.74,.05,fo=.5)
beat(61.24,64.6,76,.46,'L...L...L...L.L.',0); put(sting(2.0,(55,82.4,110,164.8)),61.22,.16,fi=.1); put(whoosh(1.4,70,700,.5),61.2,.26)
qin(62.95,[3,None,2,None,4,None,1],.17,.26); put(s('my/creak'),63.5,.08,d=.8,rate=1.6,fo=.3); [put(step(600,.14),x,.24) for x in(63.95,64.28)]; put(sting(.9,(92,98,138,196)),64.46,.12); put(sub(.6,60,30),64.44,.45)
put(tick(1200,.07),65.31,.30); put(bell(587,1.6,3.5),65.32,.16); put(drum(180,110,.3,16,.5),65.31,.35); put(s('st/fire'),64.9,.08,d=1.1,fo=.3,lp=2000)
# ворота, погоня, удар
put(breath(.35),66.08,.10); put(s('ivan/impact'),66.80,.65,d=.8,fo=.5,rate=.8,lp=2600); put(sub(1.0,70,30),66.80,.7); put(s('q/gate'),66.80,.62,a=.15,d=3.4,fi=.05,fo=.8); put(s('q/gate'),69.3,.5,a=.3,d=1.86,fi=.4,fo=.04); put(grind(4.36),66.80,.34,fi=.1,fo=.04); put(sting(1.0),67.42,.16); put(crumbs(1.0,40),66.86,.30)
CH='L.HLM.LHL.LHM.LH'; beat(67.86,70.40,144,.62,CH,.40,.35); beat(70.40,71.10,144,.80,'LHLHLHLH',.4); runsteps(67.88,70.95,4.7,.44); put(pant(3.1,5.4),67.88,.20,fi=.05,fo=.2); [W(n,.40) or H(n,.35) for n in('run1','run2','run3','run4')]
for i,x in enumerate((68.84,68.93,69.01,69.10,69.18,69.27,69.35)): bow(x,.42,(-.7,.7)[i%2],i)
for i,x in enumerate((69.68,69.82,69.96,70.10)): bow(x,.40,.7,i+9)
put(riser(.75),70.38,.46); put(whoosh(.5,300,2500,.5),70.62,.34); put(s('my/drone'),67.9,.12,d=3.1,rate=1.5,fo=.1)
put(s('my/boom'),71.16-.55,.95); put(sub(1.8,110,26),71.16,1.0); put(s('ivan/impact'),71.16,.9,fo=.6,rate=.8); put(DG,71.16,1.0); put(crumbs(1.4,60),71.2,.40)
[put(drum(150,80,.26,16,.35),71.12+.80+.175+.349*i,.50) for i in range(2)]; put(breath(.5,300,2200),72.0,.18)
put(s('pet/heart'),72.42,.50,d=2.5,rate=.95,fo=.4); [put(buzz(.04),x,.05,fo=.02) for x in(72.62,72.70,73.05)]; put(breath(.6,400,2400),72.55,.20); put(breath(.6,400,2400),73.75,.17); H('last',.45); put(sting(1.3,(82,87,123,174)),73.6,.13); [put(buzz(.04),x,.05,fo=.02) for x in(74.15,74.24,74.33)]; put(bandn(.3,300,2500)*np.exp(-tt(.3)*12)[:,None],74.42,.20); put(sub(1.0,60,24),74.50,.6)
# ================= 1974
put(whoosh(.30,500,6000,.85),74.80,.24); put(s('mao/chirp'),75.06,.26,d=2.0,fo=.4,lp=7000); put(s('mao/chirp'),77.0,.09,d=1.9,fo=.4,lp=5000,pan=.4); put(cic(3.9),75.06,.03,fi=.1,fo=.4); qin(75.12,[5,7,8,7,10,8,7],.14,.26); put(s('my/creak'),75.5,.14,d=1.3,rate=1.35,fo=.3)
SH=(lambda x,g: (put(s('q/shovel'),x-.04,g,d=.5,fo=.2) if HAVE('shovel') else None, put(crunch(.28),x,g*.8), put(drum(170,95,.18,24,.4),x,g*.45)))
[SH(x,.50) for x in(75.04+.28,75.04+1.15)]; [SH(77.08+x,.62) for x in(.10,.48,.86,1.24)]; [put(crumbs(.6,18),77.08+x+.08,.30) for x in(.10,.48,.86,1.24)]
put(drum(900,520,.16,26,.6),78.70,.62); put(bell(330,.5,9),78.70,.16); put(sub(.7),78.70,.5); put(s('my/creak'),78.75,.08,d=.3,rate=2)
[put(bandn(.26,700,4200)*np.sin(np.linspace(0,np.pi,int(.26*SR)))[:,None],78.96+x,.24,pan=p) for x,p in((.16,.2),(.45,-.3),(.72,-.2),(1.00,.3),(1.25,.2),(1.48,-.3))]; put(crumbs(1.7,60),79.15,.18); put(sting(1.9,(73.4,77.8,110,155.6)),79.95,.07,fi=.5); put(s('pet/heart'),80.4,.26,d=2.4,rate=.9,fo=.3)
put(tone(1.6,2500),81.2,.008,fi=.5,fo=.3); put(sub(1.6,60,26),81.86,.85); put(DG,81.86,.85); put(s('q/gong'),81.86,.30,rate=.62,d=2.4,fo=1.4,lp=1100)
put(crumbs(.7,34),82.62,.55); put(grind(.42),82.60,.34,fi=.2,fo=.05); put(s('ivan/impact'),82.98,.60,d=.8,fo=.5); put(sting(1.55,(92,98,138,196)),82.98,.30); put(sub(1.2),82.98,.8); put(bandn(1.0,400,3000)*(np.linspace(0,1,int(1.0*SR))**1.6)[:,None],83.45,.34,fo=.02); put(s('pet/heart'),83.3,.6,d=1.24,rate=1.25,fo=.02); put(riser(1.1),83.44,.40,fo=.01); put(s('my/boom'),84.54-.55,.6,d=.9,fo=.3)
EXTRA=dict(flies=((8.32,.34,1.15,2.15),(44.5,.30,2.6,1.0),(49.2,.16,1.3,2.2)),cart=((6.6,.42,1.8,1.0),(45.88,.50,1.5,2.1)),bow=((68.80,.60,1.6),(69.64,.55,.8)),curtain=((37.76,.45,.5,.24),(39.76,.45,.45,.24)))
for n,L_ in EXTRA.items():
    if HAVE(n): [put(s('q/'+n),x[0],x[1],a=(x[3] if len(x)>3 else 0),d=x[2],fi=.03,fo=.2) for x in L_]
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
