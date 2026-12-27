# python3 sound.py <voice.wav> <timing.js> <folder with sfx> <out.wav>: times below are in the original narration
import sys,glob,os,re,json,subprocess,wave,numpy as np
v,tj,sf,out=sys.argv[1:];R=44100;s=open(tj).read();MP=json.loads(re.search(r'MAP=(\[.*?\]\])',s)[1]);SP=float(re.search(r'SP=([\d.]+)',s)[1]);END=float(re.search(r'END=([\d.]+)',s)[1]);N=int(END*R);rng=np.random.default_rng(5)
def tm(o):
    for a,b,n in MP:
        if o<=b:return n+max(0,o-a)/SP
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
F={os.path.basename(f)[:-5]:f for f in glob.glob(sf+'/**/*.flac',recursive=True)};fx=np.zeros(N);mu=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
# (shot start, delay inside the shot, sound, level)
for o,d,n,g in [(0,.9,'swish-soft',.6),(1.62,0,'notification-failure-wobble',.45),(1.62,.7,'notification-failure-wobble',.35),(2.75,.05,'foley-fabric-slide',.5),(2.75,.42,'click-snap-soft',1),(2.75,.44,'impact-medium-firm',.5),(4.12,0,'impact-heavy-soft',.5),(4.12,.1,'foley-paper-slide',.6),(5.42,0,'pop-medium-in',.5),(5.42,.17,'pop-medium-in',.5),(5.42,.34,'pop-medium-in',.5),(5.42,.51,'pop-medium-in',.5),(5.42,.68,'pop-medium-in',.5),(7.0,0,'time-clock',.7),(8.35,.02,'foley-wood-touch',.8),(8.35,.38,'foley-wood-touch',.8),(8.35,.75,'pop-small-in',.5),(9.86,0,'shimmer-medium-soft',.5),(11.5,.1,'foley-fabric-slide',.6),(12.68,.28,'foley-wood-slide',.6),(14.15,.5,'pop-small-out',.4),(16.15,0,'swish-medium',.4),(16.15,.35,'writing-pencil-write',.4),(17.4,0,'whoosh-fast-medium',.45),(19.05,0,'swipe-fast-soft',.5),(20.95,.3,'pop-small-bubble',.5),(22.85,.4,'whoosh-slow-soft',.4),(24.55,.02,'props-page-turn',.9),(27.3,0,'props-shop-bell',.6),(29.35,.62,'pop-small-in',.4),(29.35,.75,'pop-small-in',.4),(29.35,.88,'pop-small-in',.4),(29.35,1.0,'pop-small-in',.4),(31.05,.0,'impact-light-firm',.8),(31.05,.42,'foley-glass-touch',1),(31.05,.43,'impact-medium-firm',.6),(32.55,.15,'writing-marker-write',.7),(35.35,0,'digital-blip-subtle',.4),(35.35,.6,'digital-blip-subtle',.3),(36.95,.03,'writing-pencil-write',.6),(36.95,.4,'writing-pencil-write',.6),(36.95,.74,'writing-pencil-write',.5),(38.75,0,'boom-drop-soft',.8),(38.75,.55,'shimmer-long-soft',.45),(40.55,0,'foley-paper-slide',.5),(42.35,.3,'whoosh-slow-medium',.45),(42.35,1.2,'cinematic-drum-big',.7)]:
    x=dec(F[n]);x=x/max(1e-6,abs(x).max())
    if n=='time-clock':x=x[:int(1.1*R)].copy();x[-2000:]*=np.linspace(1,0,2000)
    if len(x)>1.8*R and 'shimmer' not in n and 'drum' not in n and 'boom' not in n:x=x[:int(1.2*R)].copy();x[-9000:]*=np.linspace(1,0,9000)
    add(fx,x,(tm(o) if o else 0)+d,g*.55)
def air(t0,t1,k,g):
    n=int((t1-t0)*R);x=rng.standard_normal(n);y=np.convolve(x,np.ones(k)/k,'same');y/=y.std();e=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/3000);add(fx,y*e,t0,g)
air(tm(33.95),tm(35.35),3,.05);air(tm(27.3),tm(29.35),30,.022);air(tm(31.05),tm(32.55),30,.022)
f=lambda m:440*2**((m-69)/12)
def pl(m,d=.7,b=4):
    t=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(3.5+3*k))/k**1.3 for k in range(1,b+1))*np.minimum(1,t*300)
def pad(ms,d,a=.6):
    t=np.arange(int(d*R))/R;e=np.clip(np.minimum(t/a,(d-t)/a),0,1);return sum((np.sin(2*np.pi*f(m)*(1+q)*t+q*900)+.25*np.sin(4*np.pi*f(m)*(1-q)*t))*e for m in ms for q in(-.0025,.0025))*e/len(ms)/2
def kick():
    t=np.arange(int(.3*R))/R;return np.sin(2*np.pi*(46*t+8*(1-np.exp(-t*26))))*np.exp(-t*12)
A,B,Cc,D=tm(7.0),tm(9.86),tm(29.35),tm(38.75);q=60/108/2
t=0;i=0
while t<A-.05:
    add(mu,pl([45,52,57,52,44,52,56,52][i%8],.5),t,.42);i%4==0 and add(mu,kick(),t,.7);t+=q;i+=1
add(mu,pad([45,52,57],A+.3),0,.22);add(mu,pad([53,57,64],B-A+.5,.4),A,.3)
ch=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,67]];t=B;i=0
while t<D-.02:
    c=ch[i//8%4];hot=t>Cc
    if i%8 in(0,2,3,5,6):add(mu,pl(c[[0,0,2,1,0,3,2,0][i%8]]+12,.8,3),t,.24)
    if i%4==0:add(mu,pl(c[0]-24,.8),t,.55)
    if i%8==4 or i%8==0:add(mu,kick(),t,.45 if hot else .28)
    if i%8==0:add(mu,pad(c[:3],8*q+.6),t,.26 if hot else .2)
    t+=q;i+=1
k=int(D*R);mu[k:]=0;mu[k-4000:k]*=np.linspace(1,0,4000);add(mu,pad([33,45,52,60],END-D,.8),D,.75)
for j in range(5):add(mu,kick(),D+.2+j*.85,.7);add(mu,kick(),D+.42+j*.85,.45)
for j,m in enumerate([76,75,71,68,64]):add(mu,pl(m,1.4,2),D+.6+j*.7,.22)
vo=np.zeros(N);add(vo,dec(v),0);e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');du=1-.45*np.minimum(1,e/.03)
V,X,M=vo*2.3,fx*1.25*(.6+.4*du),mu*.5*du;m=V+X+M;m[-int(.45*R):]*=np.linspace(1,0,int(.45*R));m=np.tanh(m*.95)
w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((m*32000).astype('<i2').tobytes());w.close()
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);z=e>.01;print('voice %.1f fx %.1f music %.1f dB while speaking'%(db(V[z]),db(X[z]),db(M[z])))
