# mix.py — сведение серии 15: голос + барабаны + ~150 звуков (старые sfx других серий и синтез) -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',my='../ceau/sfx/')
OFF={'my/key':.05}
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
# ================= фон
dr=s('my/drone'); L=len(dr); t=6.4
while t<END: put(dr,t,.22,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
put(st(np.sin(2*np.pi*41*tt(END))*(.6+.4*np.sin(2*np.pi*.11*tt(END)))),0,.06,fi=1,bus=bed)
def crick(d):   # сверчки тропической ночи
    t=tt(d); return st(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t)>0)*((t*1.7)%1<.55)*.5+np.sin(2*np.pi*3650*t+1)*(np.sin(2*np.pi*24*t)>.2)*((t*1.25+.3)%1<.4)*.4)
for a,b,g in((6.65,10.45,.030),(13.85,19.6,.026),(32.15,43.4,.032),(52.0,56.6,.022)): put(crick(b-a),a,g,fi=.3,fo=.4,lp=6500,bus=bed)
# ================= рулетка
put(s('ivan/spin'),0,.55,d=3.7,fo=.5); beat(.0,3.42,118,.34,'L..HM..HL.LHM.SH',.35,.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.28,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(LOW,4.22,.8); put(s('ivan/impact'),5.24,.6); put(sub(.8),5.24,.7); put(LOW,5.24,.9); put(whoosh(.5,200,2000),6.40,.36)
# ================= завязка
put(whoosh(1.3,120,900,.7),6.70,.20); put(growl(.8,70),7.75,.10,fo=.3); put(s('my/dog'),8.42,.30,d=.36,fo=.12); H('boots',.55); put(s('cal/steps'),8.85,.62,d=1.6,rate=1.0,fo=.25,lp=4200); [put(LOW,x,.55) for x in(8.80,9.45,10.10)]
beat(10.45,13.85,92,.30,'L...M.H.L..HM...',.3); put(s('st/car'),10.6,.16,a=1.6,d=1.2,fi=.3,fo=.4); put(riser(1.2),10.55,.14); W('palace',.26); put(s('ivan/impact'),12.40,.30,d=.4,rate=1.4,lp=2500); put(whoosh(.55,300,2400),11.78,.30); put(sub(.7),12.42,.45); put(sting(1.2,(98,104,147,208)),12.98,.20); H('baron',.8); put(LOW,12.98,.9)
W('cars',.34); put(s('st/car'),13.85,.62,d=2.45,a=.6,fi=.35,fo=.25); put(whoosh(.9,90,900,.62),15.62,.38); beat(13.85,18.45,92,.26,'L...M.H.L..HM...',.25); H('macs',.45); put(s('my/key'),17.32,.32); put(tone(.5,2900),17.55,.035,fo=.4); put(tone(.5,3480),17.62,.025,fo=.4); put(sting(1.0),17.5,.09)
H('barbo',.35); put(s('pet/snip'),18.93,.35,d=.4,rate=.8,fo=.2); W('cane',.36); runsteps(19.62,20.9,3.5,.55); put(bandn(1.28,1500,8000)*(.5+.5*np.sin(2*np.pi*7*tt(1.28)))[:,None],19.62,.12,fi=.08,fo=.15); put(whistle(.5),20.05,.10,lp=3000); put(breath(.35),19.8,.12); put(breath(.35),20.35,.12)
put(s('st/fire'),20.90,.75,d=4.6,fi=.08,fo=.35); put(whoosh(.8,60,700,.35),20.82,.75); put(bandn(4.5,40,170),20.9,.20,fi=.2,fo=.5); H('fire',.6); put(riser(.9),22.55,.18); [put(tick(3300,.04),x,.2) for x in(22.98,23.03)]; put(sub(.9,70,30),22.98,.55); H('dogfire',.4); [put(LOW,x,.34) for x in(23.9,24.6,25.2)]; runsteps(23.6,25.4,5.8,.12,lp=1600)
put(whoosh(.45,200,1800,.85),25.44,.40); put(s('ivan/impact'),25.87,.85,d=.9,fo=.4); put(s('my/boom'),25.87-.55,.5); put(LOW,25.87,1.0); put(s('my/paper'),26.0,.30,a=2.05,d=.35)
[put(whoosh(.30,400,4200,.5),26.34+i*.22,.17,pan=(-.4,.4)[i%2]) for i in range(8)]; beat(26.32,28.25,112,.42,'L..LM.HSL.LHM.SS',.4,.3); put(s('my/paper'),26.32,.35,a=1.5,d=1.2,fo=.3); put(s('ivan/impact'),27.78,.28,d=.4,rate=1.3,lp=2200)
# ================= правило
put(sub(1.4,70,30),28.32,.85); put(s('pet/heart'),28.5,.55,d=3.4,fo=.3); put(riser(1.2),28.7,.22); [(put(LOW,x,1.0),put(sub(.7),x,.6),put(s('ivan/impact'),x,g,d=.5,fo=.3)) for x,g in((29.94,.35),(30.60,.45),(31.00,.55))]; put(growl(.9,58),31.2,.16)
put(s('my/creak'),32.10,.80,d=.9,rate=1.25,fo=.3); H('came',.5); put(s('st/fire'),32.2,.16,d=3.2,fi=.4,fo=.5,lp=2400); put(s('my/dog'),33.10,.22,d=.34,rate=1.25,fo=.1); W('night',.30,d=.9,lo=100,hi=900); put(s('rob/wind'),33.9,.26,d=1.6,fo=.5,fi=.2)
put(s('rob/splash'),35.66,.55,d=.9,rate=.85,fo=.3); [put(drip(700+90*i),36.12+i*.09,.07) for i in range(4)]; [put(bandn(.26,700,5200)*np.sin(np.linspace(0,np.pi,int(.26*SR)))[:,None],36.52+i*.30,.22,pan=(-.3,.3)[i%2]) for i in range(4)]; beat(35.45,38.6,104,.26,'H..SH.S.H..SM.S.',.3)
e_=tt(.80); put(bandn(.80,250,3600)*(np.abs(np.sin(2*np.pi*5.2*e_))**1.5*np.sin(e_/.80*np.pi))[:,None],37.77,.55); put(s('rob/splash'),37.80,.28,rate=1.5,d=.7,fo=.2); [put(drip(420+60*i,.25),37.75+x,.42,pan=p) for i,(x,p) in enumerate(((.16,-.5),(.24,.5),(.33,.4),(.40,-.5)))]
# ================= облава
W('huts',.28); put(s('cal/steps'),38.7,.52,d=2.6,fo=.3,lp=3600); [put(s('my/key'),x,.20,lp=2500) for x in(39.55,40.55)]; put(s('pet/heart'),38.8,.30,d=4.6,fo=.2); [put(LOW,x,.30) for x in(38.62,39.94,40.6,41.25)]
put(riser(2.1),41.28,.26); put(s('ivan/knocks'),42.82,.95,d=.60,fo=.05); put(s('my/creak'),41.5,.16,d=1.2,fo=.3); put(breath(.6),41.7,.10)
put(s('ivan/impact'),43.44,1.0,fo=.6); put(s('my/boom'),43.44-.55,.6); put(bandn(.35,300,4500)*np.exp(-tt(.35)*14)[:,None],43.47,.55); put(whoosh(.5),43.4,.3)
CH='L.SLM.SHL.LSM.HS'; beat(43.72,48.98,138,.62,CH,.42,.45); beat(48.98,49.62,138,.75,'LSLSLSLS',.4)
runsteps(43.75,49.4,3.6,.42); runsteps(43.75,49.3,8.6,.13,lp=2600); put(pant(6.0,5.2),43.8,.20,fi=.3,fo=.4); put(whistle(.55),44.72,.16,lp=5000); put(whistle(.7),46.70,.20); put(whistle(.4),48.05,.13,lp=3500); [put(whoosh(.34,250,3200),x,.30,pan=p) for x,p in((45.05,-.5),(45.75,-.5),(46.45,-.5))]
for n in('chase1','chase2','chase3','chase4'): W(n,.40); H(n,.35)
put(s('mao/bang'),46.7,.10,d=1.2,lp=1800); put(bandn(.55,900,4800)*np.exp(-tt(.55)*6)[:,None],48.98+.18,.34); put(riser(.9),49.30,.40); put(breath(.4),49.62,.16)
put(s('my/key'),50.20,.8); put(s('my/boom'),50.24-.55,.75); put(sub(1.2,110,30),50.24,.9); put(buzz(3.6),50.3,.028,lp=1800,fi=.05,fo=.5); put(s('pet/heart'),50.35,.70,d=5.0,fo=.6); put(sting(1.4),51.52,.12); put(tone(1.6,3300),51.55,.012); put(whoosh(.5,200,1800),53.0,.20); put(tick(1900,.08),53.42,.20); put(s('my/dog'),53.72,.14,d=.3,rate=1.4,fo=.1,lp=2600)
put(s('cal/steps'),54.06,.30,d=1.3,fo=.3,lp=3000); put(breath(.9,300,1700),54.75,.22)
# ================= дождь
put(sub(1.4,60,28),55.38,.65); put(tone(1.25,1180)*np.linspace(.2,1,int(1.25*SR))[:,None],55.42,.030); put(riser(1.2),55.46,.18); echo(drip(760,.5),56.36,.95,3,.13,.4); put(LOW,56.36,.55)
put(rainfx(6.4),56.80,.40,fi=.7,fo=.12); put(rainfx(15.4),62.9,.17,fi=.05,fo=1.2,lp=750); put(sting(1.5,(98,104,147,208)),57.05,.18); put(riser(1.3),57.1,.24); [put(LOW,x,g) for x,g in((57.5,.4),(57.9,.55),(58.25,.75))]
W('turn',.40); put(thunder(),58.94,.95); put(whistle(.6),59.02,.24); put(s('ivan/impact'),58.95,.5,d=.6,fo=.3)
beat(59.35,62.86,146,.66,CH,.45,.3); runsteps(59.4,62.3,3.8,.42,wet=.35); runsteps(59.4,62.3,8.8,.12,lp=2600); put(pant(3.0,5.6),59.4,.20,fi=.1,fo=.3); W('run2',.42); put(s('mao/bang'),59.6,.08,d=1.4,lp=1800)
put(whoosh(.62,250,2600,.45),60.86,.50); put(s('ivan/impact'),61.45,.45,d=.4,lp=1500,fo=.2); put(s('rob/splash'),61.44,.45,d=.7,rate=1.2,fo=.3); W('home',.35)
put(s('ivan/impact'),62.88,1.0,fo=.6); put(s('st/doors'),62.80,.5,a=.68,d=.6,fo=.2); put(sub(.8),62.88,.7)
# ================= развязка
put(bandn(.62,300,1900),63.42,.14,fi=.1,fo=.1); put(s('my/creak'),63.2,.28,d=.8,rate=1.5,fo=.2); put(s('ivan/impact'),64.08,.75,d=.6,rate=1.2,fo=.3); put(s('my/key'),64.08,.5,lp=2500); put(thunder(2.2),63.0,.22,lp=500); put(breath(.9,300,2000),64.55,.30); put(s('pet/heart'),64.2,.30,d=2.2,fo=.8)
put(whoosh(.5,200,1500),65.52,.18); put(sting(1.4),66.44,.14); put(tone(2.0,2650),66.2,.010,fi=.4,fo=.5); H('prints',.45); put(s('my/creak'),67.1,.30,d=1.5,rate=.8,fo=.5); put(whoosh(1.6,80,600,.5),67.0,.14)
[put(step(1500,.09),68.8+i*.21,.26*(1+.05*i),pan=(-.3,.3)[i%2]) for i in range(6)]; put(sub(1.0,60,30),70.16,.75); put(sting(1.3,(92,98,138,196)),70.2,.18); [put(step(420,.18),70.35+i*.36,.62,pan=(-.25,.25)[i%2]) for i in range(3)]; put(s('my/creak'),70.75,.50,d=1.1,rate=.9,fo=.3)
H('man',.6); put(s('pet/heart'),71.6,.42,d=3.9,rate=.92,fo=.3); put(s('my/creak'),72.5,.12,d=.9,rate=.7,fo=.3); H('hand',.35)
for x,g in((73.97,.7),(74.58,.25),(75.18,1.0)): echo(drip(520,.5),x,g,4,.16,.45); put(LOW,x,.30*g*(g>.5))
put(s('my/creak'),75.55,.75,d=1.25,rate=.82,fo=.3); put(riser(1.35),75.45,.42); put(sting(1.9,(92,98,138,196)),76.55,.24,fi=.3); put(thunder(1.2),76.74,.95,fo=.1); put(growl(1.15,56),76.72,.42,fo=.05); put(s('my/boom'),77.48-.55,.7,d=.95,fo=.35); put(LOW,77.48,.9)
v=load(D+'/voice_fast.mp3'); V=np.zeros((N,2),np.float32); V[:min(N,len(v))]=v[:N]
env=np.abs(V).max(1); k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same'); q=np.minimum(1,env/.08); al=math.exp(-1/(.16*SR)); 
b=np.maximum.reduceat(q,np.arange(0,N,441)); e=np.zeros(len(b)); c=0
for i,x in enumerate(b): c=max(x,c*math.exp(-441/SR/.22)); e[i]=c
duck=np.interp(np.arange(N),np.arange(len(b))*441,e)[:,None]
mix=V*1.0+fx*(1-.56*duck)*.82+bed*(1-.30*duck)
e_=int(END*SR); mix[e_-int(.02*SR):]*=0
import wave
x=np.tanh(mix*1.05)*.93; w=wave.open(D+'/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('mix.wav',len(x)/SR,'пик',np.abs(x).max())
import sys
if 'check' in sys.argv:   # запас голоса над эффектами в речевой полосе по словам, дБ
    import json
    def band(x): X=np.fft.rfft(x.mean(1)); f=np.fft.rfftfreq(len(x),1/SR); X[(f<300)|(f>4000)]=0; return np.fft.irfft(X,len(x))
    vb=band(V); nb=band(fx*(1-.56*duck)*.82+bed*(1-.30*duck)); L=[]
    for w,a,b in json.load(open(D+'/words.json')): i,j=int(a*SR),int(b*SR); r=lambda z: np.sqrt((z[i:j]**2).mean()+1e-12); L.append((round(20*math.log10(r(vb)/r(nb)),1),w,round(a,2)))
    print('медиана',sorted(L)[len(L)//2][0]); print(sorted(L)[:22])
