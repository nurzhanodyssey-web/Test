# python3 sound.py <voice.mp3> <folder with assets/sfx> <out.wav>: narration + effects + our own music
import sys,glob,os,subprocess,wave,numpy as np
v,sf,out=sys.argv[1:];R=44100;N=int(45.4*R);rng=np.random.default_rng(3)
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
F={os.path.basename(f)[:-5]:f for f in glob.glob(sf+'/**/*.flac',recursive=True)}
fx=np.zeros(N);mu=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
for t,n,g in [(.35,'pop-large-in',.5),(1.62,'whoosh-medium-medium',.4),(2.13,'impact-heavy-hard',.75),(2.45,'mechanical-latch-heavy',.5),(2.98,'click-snap-soft',.9),(3.0,'impact-medium-firm',.6),(4.1,'cinematic-slam-big',.5),(7.08,'swipe-slow-soft',.4),(7.6,'time-clock',.4),(9.8,'shimmer-medium-soft',.5),(11.6,'pop-medium-in',.4),(11.9,'data-decrease-long',.35),(13.2,'notification-success-soft',.5),(14.12,'swish-medium',.4),(16.23,'transform-grow',.4),(16.27,'pop-large-bubble',.6),(17.3,'whoosh-fast-medium',.5),(18.7,'swipe-fast-firm',.45),(19.52,'pop-medium-in',.5),(20.95,'whoosh-fast-soft',.4),(21.6,'shimmer-short-sparkle',.5),(23.0,'props-page-turn',.6),(23.4,'props-page-turn',.6),(23.8,'props-page-turn',.6),(24.2,'props-page-turn',.6),(24.9,'impact-deep-soft',.6),(26.05,'writing-marker-draw',.6),(27.3,'props-shop-bell',.4),(29.3,'whoosh-slow-soft',.4),(29.83,'digital-power-up',.35),(31.15,'impact-heavy-soft',.7),(32.5,'time-clock-fast',.45),(33.88,'reverse-whoosh-medium-soft',.5),(34.1,'data-countup-medium',.25),(36.95,'pop-large-in',.5),(37.75,'celebration-popper',.5),(38.72,'boom-drop-soft',.8),(40.1,'reverse-whoosh-medium-soft',.4),(40.2,'shimmer-long-soft',.35),(42.3,'whoosh-slow-medium',.4),(43.3,'cinematic-drum-big',.7)]:
    x=dec(F[n]);x=x/max(1e-6,abs(x).max())
    if n.startswith('time-clock'):x=x[:int((2.0 if n=='time-clock' else 1.3)*R)];x[-2000:]*=np.linspace(1,0,2000)
    add(fx,x,t,g*.55)
f=lambda m:440*2**((m-69)/12)
def pl(m,d=.5,b=3):# soft pluck
    t=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(6+4*k))/k for k in range(1,b+1))*np.minimum(1,t*400)
def pad(ms,d):
    t=np.arange(int(d*R))/R;e=np.minimum(1,np.minimum(t/.5,(d-t)/.5));return sum(np.sin(2*np.pi*f(m)*(1+q)*t+q*900) for m in ms for q in(-.002,.002))*e/len(ms)/2
def kick():
    t=np.arange(int(.25*R))/R;return np.sin(2*np.pi*(50*t+9*(1-np.exp(-t*28))))*np.exp(-t*14)
def hat():
    x=np.diff(rng.standard_normal(1800),prepend=0);return x*np.exp(-np.arange(1800)/300)
b=60/132/2
t=0;i=0
while t<7.0: # tense
    add(mu,pl([45,45,57,45,48,45,57,51][i%8],.4),t,.5);i%2 or add(mu,kick(),t,.7);add(mu,hat(),t,.05);t+=b;i+=1
add(mu,pad([57,60,64],3),7.0,.22)
t=9.86;i=0;ch=[[60,64,67],[57,60,64],[65,69,72],[67,71,74]]
while t<38.6: # playful, denser from 'you remember everything'
    c=ch[i//8%4];hot=t>29.3
    add(mu,pl(c[[0,2,1,2,0,1,2,1][i%8]]+(12 if i%8 in(3,6) else 0),.45),t,.33)
    if i%4==0:add(mu,pl(c[0]-24,.5),t,.6)
    if i%4==0 or(hot and i%2==0):add(mu,kick(),t,.5)
    if i%2:add(mu,hat(),t,.07 if hot else .04)
    if i%8==0:add(mu,pad(c,8*b+.4),t,.13)
    t+=b;i+=1
mu[int(38.6*R):]=0;mu[int(38.4*R):int(38.6*R)]*=np.linspace(1,0,int(38.6*R)-int(38.4*R))
add(mu,pad([33,45,52,60],6.6),38.8,.55)
for k in range(5):add(mu,kick(),39.0+k*1.1,.6);add(mu,kick(),39.22+k*1.1,.4)
for k,m in enumerate([76,72,69,64,63]):add(mu,pl(m,1.2,2),40.1+k*.75,.22)
vo=np.zeros(N);add(vo,dec(v),0)
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');duck=1-.5*np.minimum(1,e/.03)
m=vo*2.3+fx*1.35*(.6+.4*duck)+mu*.5*duck
m[-int(.4*R):]*=np.linspace(1,0,int(.4*R));m=np.tanh(m*.95)
w=wave.open(out,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((m*32000).astype('<i2').tobytes());w.close()
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);s=e>.01
print('voice %.1f  fx %.1f  music %.1f dB while speaking'%(db(vo[s]*2.3),db((fx*1.35*(.6+.4*duck))[s]),db((mu*.5*duck)[s])))
