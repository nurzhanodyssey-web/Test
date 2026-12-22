# mix.py — сведение: голос + ~80 звуков по склейкам + фон; -> mix.wav
import subprocess,os,math,numpy as np
from meta import M,END
SR=44100; N=int((END+.05)*SR); D=os.path.dirname(os.path.abspath(__file__)); T0={a:b for a,b,c in M}; T1={a:c for a,b,c in M}
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).reshape(-1,2).copy()
C={}
P=dict(ivan='../ivan/sfx/',cal='../caligula/sfx/',st='../stalin37/sfx/',mao='../mao/sfx/',pet='../peter/sfx/',rob='../robes/sfx/',ky='../kylian/sfx/',my='sfx/')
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
if os.path.exists(D+'/sfx/drone.mp3'):
    dr=s('my/drone'); L=len(dr); t=6.4
    while t<END: put(dr,t,.26,fi=1.6,fo=1.6,bus=bed); t+=L/SR-1.6
t=tt(END); put(st(np.sin(2*np.pi*43*t)*(.6+.4*np.sin(2*np.pi*.11*t))),0,.07,fi=1,bus=bed)
W=lambda n,g=.30,**k: put(whoosh(**k),T0[n]-.24,g)
H=lambda n,g=.5,dt=0,**k: put(sub(**k),T0[n]+dt,g)
# ---- рулетка
put(s('ivan/spin'),0,.55,d=3.7,fo=.5); put(s('ivan/impact'),3.42,.75,fo=.6); [put(buzz(.05),x,.30,fo=.02) for x in(3.52,3.60,3.68,3.76)]; put(riser(.6),3.58,.35); put(s('my/boom'),4.17-.55,.75); put(sub(1.2,120,32),4.17,.8); put(s('ivan/impact'),4.98,.6); put(sub(.8),4.98,.6); put(whoosh(.5,200,2000),6.35,.35)
# ---- квартира
put(s('my/typing'),6.55,.40,d=.95,fo=.15); put(s('my/key'),8.22,.65); H('milit',.55); put(sting(1.4),8.9,.10); W('city'); put(s('rob/wind'),10.8,.38,fo=.6,fi=.1); put(s('my/paper'),11.72,.55,a=2.0,d=.8); put(tick(),12.3,.10); put(tick(),12.8,.10)
W('thermo',.22); put(tone(1.15,900)*np.linspace(1,.4,int(1.15*SR))[:,None],13.66,.03,rate=.8); put(s('rob/wind'),13.62,.35,d=1.5,rate=1.15,fo=.4); W('bed',.2); put(bandn(.8,500,2500),15.2,.05,fi=.35,fo=.4); put(bandn(.7,500,2500),15.9,.05,fi=.3,fo=.35)
put(buzz(1.9),16.38,.07,fi=.05,lp=2500); [put(buzz(.05),x,.35,fo=.02) for x in(17.40,17.54)]; put(tick(5200,.05),17.46,.2); W('queue'); put(s('my/snow'),18.28,.45,d=1.0,fo=.3); H('clock',.35); [put(tick(1500,.07),x,.55) for x in(19.30,19.72)]; put(s('st/bell'),19.74,.16,rate=.55,d=1.1,fo=.6)
put(s('my/tv'),20.24,.75,fo=.5); put(bandn(1.7,1500,7000),20.32,.075,fi=.25,fo=.1); put(tone(3.0,7800),20.3,.012,fi=.3,fo=.3); put(bandn(1.4,900,5000),21.95,.05,fo=.2); H('tvhim',.4); put(s('ky/crowd'),23.34,.34,a=.3,d=1.25,fo=.3); W('him',.3); put(sub(.7),23.40,.4); W('scept',.3); put(s('pet/coins'),24.62,.26,a=.75,rate=.7,fo=.6); put(tone(.9,1560),24.9,.035,fo=.7)
put(s('st/car'),25.45,.55,d=1.35,a=1.5,fi=.1,fo=.4); put(st(np.sin(2*np.pi*58*tt(1.9))+.5*np.sin(2*np.pi*87*tt(1.9))),25.55,.09,fi=.3,fo=.3); put(s('my/dog'),26.0,.55,fo=.2); put(s('my/wire'),27.47,.75,d=2.3,fo=.4); H('phone',.35); put(sting(1.2),28.9,.12)
# ---- правило
put(sub(1.4,70,30),29.78,.85); put(riser(1.1),29.85,.20); H('finger',.75); put(s('my/key'),31.01,.6); put(s('my/boom'),31.72-.5,.45); put(s('pet/heart'),30.0,.5,d=2.7,fo=.3)
W('store'); put(buzz(1.8),32.85,.045,lp=1800); put(s('cal/steps'),32.95,.42,d=1.7,fo=.3,lp=3800); W('carry'); put(s('my/snow'),34.72,.65,d=1.95,a=.3,fo=.2); W('abc',.2); put(s('my/typing'),36.68,.60,d=1.75,rate=1.12,fo=.1); W('magn',.24,lo=600,hi=5000); put(s('my/paper'),38.5,.25,a=1.2,d=1.2)
W('jump',.24); put(s('my/key'),40.74,.95); put(sub(.6),40.74,.55); put(s('my/marker'),40.92,.60,d=.7,fo=.1)
# ---- Ион
W('cut',.32,d=.7,lo=150,hi=1200); put(s('my/typing'),41.95,.34,d=1.4,fi=.7,lp=1700,fo=.05); put(s('my/typing'),43.24,.50,d=.75,a=1.0,fo=.05); put(sting(.8),43.98,.10)
for x,g,lp in((44.70,1.0,None),(45.27,.75,900),(46.00,1.0,None)): put(s('my/key'),x,g,lp=lp); put(sub(.7,80,36),x,.6*g)
put(s('pet/heart'),45.0,.35,d=1.6,fo=.4); put(s('my/paper'),46.83,.65,a=2.05,d=.9); W('leaf',.2); put(s('my/key'),48.23,.35); put(s('my/key'),48.55,.35)
W('stair'); put(s('my/fall'),49.26,.80,a=.25,d=2.25,fo=.4); put(s('st/car'),51.35,.62,a=1.55,d=1.75,fi=.15,fo=.25); H('car',.45); put(s('st/doors'),52.62,.6,a=.68,fo=.3); H('empty',.6); put(s('my/creak'),53.0,.5,d=1.45,fo=.3); put(s('rob/wind'),53.0,.25,d=1.5,fo=.4); W('dust',.18); put(bandn(.8,900,5000),54.95,.05,fi=.2,fo=.3); put(sting(1.3),56.05,.13); [put(tick(1700,.06),x,.22) for x in(56.15,56.65,57.10)]
# ---- площадь
H('square',.4); put(s('ky/crowd'),57.33,.50,a=.2,d=2.72,fi=.15,fo=.10); W('balc',.24); put(tone(.35,2300),59.0,.04,fo=.2); put(st(np.zeros(10)),60,0); put(tone(1.1,3100),60.05,.018); put(s('my/boo'),61.06,.80,a=.25,d=1.6,fi=.02,fo=.35); put(sub(.8),61.10,.6); put(s('ivan/impact'),61.62,.5,d=.6,fo=.3); W('roof',.3); put(s('cal/steps'),61.98,.5,rate=1.7,d=1.0); put(s('my/heli'),61.98,.66,a=1.1,fi=.3,d=2.3,fo=.5)
W('sciss',.22); put(s('my/sciss'),63.90,.55,a=.5,d=1.05,fo=.1); put(s('pet/snip'),63.95,.8,d=1.0,fo=.1); put(s('rob/wind'),64.88,.45,d=1.1,rate=1.2,fo=.4); put(s('mao/flock'),64.9,.14,a=.6,d=1.0,fo=.4)
# ---- архив
put(sub(1.3,75,30),65.85,.8); put(s('my/creak'),65.86,.9,d=2.4,fo=.5); put(s('cal/steps'),66.7,.22,d=1.5,lp=2500,fo=.3); W('give',.2); put(s('my/paper'),68.22,1.6,a=.5,d=1.3,fo=.1); put(whoosh(.7,250,1600,.5),68.25,.22); put(s('my/paper'),69.56,.75,a=2.05,d=.95,fo=.2); put(sting(1.5),70.3,.12); W('text',.18); put(s('my/typing'),71.24,.30,d=1.35,fo=.1,lp=2600); put(riser(1.05),72.72,.32); put(s('my/key'),73.86,1.0); put(sub(1.1,110,30),73.86,.95); put(sting(1.6,(98,104,147,208)),73.88,.26); put(s('my/marker'),74.13,.55,d=.6,fo=.1)
put(s('my/boom'),74.9-.45,.55); put(s('pet/heart'),75.0,.65,d=5.4,fo=.5); H('old',.4); put(sting(1.2),76.5,.10); H('tea',.4); put(s('my/tea'),78.0,.95,a=.35,d=3.6,fo=.3); put(riser(1.75),80.15,.42); put(s('my/key'),80.95,.5); put(sting(1.3,(98,104,147,208)),80.6,.20,fi=.5); put(s('my/boom'),82.08-.5,.6,d=.72,fo=.06)
v=load(D+'/voice_fast.mp3'); V=np.zeros((N,2),np.float32); V[:min(N,len(v))]=v[:N]
env=np.abs(V).max(1); k=int(.03*SR); env=np.convolve(env,np.ones(k)/k,'same'); q=np.minimum(1,env/.08); al=math.exp(-1/(.16*SR)); 
b=np.maximum.reduceat(q,np.arange(0,N,441)); e=np.zeros(len(b)); c=0
for i,x in enumerate(b): c=max(x,c*math.exp(-441/SR/.22)); e[i]=c
duck=np.interp(np.arange(N),np.arange(len(b))*441,e)[:,None]
mix=V*1.0+fx*(1-.56*duck)*.82+bed*(1-.30*duck)
e_=int(END*SR); mix[e_-int(.05*SR):]*=0
import wave
x=np.tanh(mix*1.05)*.93; w=wave.open(D+'/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('mix.wav',len(x)/SR,'пик',np.abs(x).max())
