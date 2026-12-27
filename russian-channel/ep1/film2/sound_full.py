# python3 sound_full.py <voice.wav> <timing.js> <folder with sfx> <out.wav> : voice + effects + music for the whole episode. Keys = part*1000 + seconds in that recording
# final step: alimiter=limit=0.7 at 176.4 kHz before AAC, so that peaks stay under -1 dB
import sys,glob,os,re,json,subprocess,wave,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from functools import lru_cache
v,tj,sf,out=sys.argv[1:];R=44100;s=open(tj).read();MP=json.loads(re.search(r'MAP=(\[.*?\]\])',s)[1]);SP=float(re.search(r'SP=([\d.]+)',s)[1]);END=float(re.search(r'END=([\d.]+)',s)[1]);N=int(END*R);rng=np.random.default_rng(5)
def tm(o):
    if o in(0,1000):return 0
    for a,b,n in MP:
        if o<=b:return n+max(0,o-a)/SP
    return END
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
F={os.path.basename(f)[:-5]:f for f in glob.glob(sf+'/**/*.flac',recursive=True)}
fx=np.zeros(N);mu=np.zeros(N);wet=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*R)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=x*g
@lru_cache(None)
def snd(n,cut=1.3):
    x=dec(F[n]);x=x/max(1e-6,abs(x).max())
    if len(x)>cut*R:x=x[:int(cut*R)].copy();k=min(9000,len(x)//2);x[-k:]*=np.linspace(1,0,k)
    return x
O=[0,1.77,2.85,4.15,5.75,7.35,8.6,9.92,11.1,12.15,13.82,15.49,16.56,18.05,20.1,22.2,23.74,26.54,28.46,30.1,31.22,32.66,34.2,35.77,37.58,39.5,40.67]
E=[(1000+O[i],d,n,g) for i,d,n,g in [(0,.9,'swish-soft',.6),(1,0,'notification-failure-wobble',.45),(1,.7,'notification-failure-wobble',.35),(2,.05,'foley-fabric-slide',.5),(2,.42,'click-snap-soft',1),(2,.44,'impact-medium-firm',.5),(3,0,'impact-heavy-soft',.5),(3,.1,'foley-paper-slide',.6)]+[(4,.17*k,'pop-medium-in',.45) for k in range(5)]+[(5,0,'time-clock',.7),(6,.02,'foley-wood-touch',.8),(6,.38,'foley-wood-touch',.8),(6,.75,'pop-small-in',.5),(7,0,'shimmer-medium-soft',.5),(8,.1,'foley-fabric-slide',.6),(9,.28,'foley-wood-slide',.6),(10,.5,'pop-small-out',.4),(11,0,'swish-medium',.4),(11,.35,'writing-pencil-write',.4),(12,0,'whoosh-fast-medium',.45),(13,0,'swipe-fast-soft',.5),(14,.3,'pop-small-bubble',.5),(15,.4,'whoosh-slow-soft',.4),(16,.02,'props-page-turn',.9),(17,0,'props-shop-bell',.6)]+[(18,.62+.13*k,'pop-small-in',.4) for k in range(4)]+[(19,0,'impact-light-firm',.8),(19,.42,'foley-glass-touch',1),(19,.43,'impact-medium-firm',.6),(20,.15,'writing-marker-write',.7),(22,0,'digital-blip-subtle',.4),(22,.6,'digital-blip-subtle',.3),(23,.03,'writing-pencil-write',.6),(23,.4,'writing-pencil-write',.6),(24,0,'boom-drop-soft',.8),(24,.55,'shimmer-long-soft',.45),(25,0,'foley-paper-slide',.5),(26,.3,'whoosh-slow-medium',.45),(26,1.2,'cinematic-drum-big',.7)]]
def steps(k,n,d=.34,g=.3,s='foley-wood-touch'):return [(k,.1+i*d,s,g*(1 if i%2 else .8)) for i in range(n)]
E+=[(1043.1,0,'reverse-whoosh-medium-soft',.6),(1043.1,.1,'mechanical-ratchet-light',.4),(1044.7,.05,'props-page-turn',.6),(1044.7,.4,'props-page-turn',.6),(1044.7,.75,'props-page-turn',.6),(1046.09,.3,'keyboard-typing-steady-short',.4),(1046.09,1.0,'notification-message-out-soft',.6)]+steps(1048.46,5,.4,.3)+[(1050.63,.2,'foley-plastic-slide',.5),(1050.63,.8,'money-register',.35),(1052.22,.45,'whoosh-fast-soft',.6),(1052.22,.75,'bass-sub-drop-short',.35),(1053.86,.3,'digital-blip-clear',.5),(1053.86,.6,'digital-blip-clear',.4),(1056.25,.4,'pop-medium-in',.4),(1058.49,0,'digital-blip-subtle',.4),(1058.49,.4,'digital-blip-subtle',.35),(1058.49,.8,'digital-blip-subtle',.3),(1060.36,.2,'foley-fabric-slide',.5),(1060.36,1.1,'whoosh-slow-soft',.5),
(1062.52,0,'shimmer-long-soft',.55),(1064.6,.1,'foley-fabric-slide',.5),(1064.6,.6,'foley-fabric-touch',.6),(1066.65,.2,'foley-fabric-slide',.6),(1068.59,.35,'whoosh-fast-soft',.35),(1068.59,.9,'foley-wood-touch',.4),(1069.93,0,'mechanical-switch-light',.5),(1073.71,.55,'mechanical-latch-light',.8),(1073.71,.75,'foley-wood-slide',.5),(1076.35,0,'shimmer-long-soft',.4),(1077.27,.0,'impact-deep-soft',.5),(1079.33,0,'boom-drop-soft',.6),(1081.93,.25,'digital-blip-subtle',.5),(1081.93,.8,'impact-deep-soft',.7),(1083.09,0,'mechanical-latch-light',.4),(1085.5,.1,'foley-paper-slide',.6),(1085.5,.75,'impact-medium-firm',.6),(1087.71,.3,'foley-fabric-touch',.6),(1087.71,.6,'foley-fabric-touch',.5),(1094.99,.3,'foley-fabric-slide',.7),(1100.69,.2,'impact-deep-soft',.7),(1100.69,.95,'impact-deep-soft',.7),(1100.69,1.7,'impact-deep-soft',.7),(1103.82,0,'props-doorbell',.35),(1106.83,0,'foley-wood-slide',.4),(1108.12,.3,'swish-soft',.4),(1108.12,1.4,'tone-ding-high',.45),(1110.7,.1,'swipe-medium-soft',.4),(1110.7,1.6,'shimmer-short-sparkle',.4),(1114.87,.2,'writing-chalk-write',.6),(1114.87,1.3,'writing-chalk-write',.5),(1117.6,.1,'writing-chalk-draw',.6)]+[(1119.63,.1+.15*k,'pop-small-bubble',.35) for k in range(4)]+[(1120.63,.2,'tabla_na',.3),(1120.63,.6,'tabla_na',.3),(1120.63,1,'tabla_na',.3),(1122.34,.3,'props-drip',.6),(1123.89,.2,'swish-medium',.5),(1125.75,0,'pop-medium-in',.5),(1126.8,.1,'celebration-popper',.25),(1128.9,.1,'writing-chalk-write',.6),(1130.68,.05,'pop-medium-in',.5),(1131.86,0,'swipe-slow-soft',.4),(1133.39,.3,'whoosh-medium-soft',.4),(1135.97,.05,'pop-large-in',.6),(1137.77,.2,'props-drip',.4),(1138.88,.9,'foley-plastic-touch',.8),(1141.35,0,'mechanical-latch-heavy',.4),(1143.62,.1,'impact-light-soft',.5),(1143.62,.7,'impact-light-soft',.5),(1143.62,1.3,'impact-light-soft',.5),(1146.52,.1,'foley-paper-slide',.8),(1148.53,.1,'foley-paper-touch',.7),(1151.2,.9,'pop-medium-in',.35),(1153.69,.7,'foley-glass-touch',.6),(1155.13,.4,'pop-small-in',.4),(1155.13,.8,'pop-small-in',.4),(1155.13,1.2,'pop-small-in',.4),(1157.6,.05,'foley-paper-slide',.5),(1157.6,.3,'mechanical-shutter-light',.5)]+steps(1160.19,5,.32,.3)+[(1162.22,.1,'celebration-applause-small',.4),(1162.22,.15,'celebration-confetti',.4),(1166.49,0,'whoosh-slow-soft',.4),(1168.89,.2,'mechanical-switch-light',.4)]+[(1171.45,.1+.22*k,'digital-blip-subtle',.4) for k in range(5)]+[(1172.84,.1+.13*k,'keyboard-letter-soft',.45) for k in range(14)]+[(1175.28,.2,'digital-decrypt',.35),(1176.44,0,'bass-sub-drop-short',.5),(1177.83,.2,'foley-fabric-touch',.4)]+steps(1179.36,3,.36,.25)+[(1180.76,.0,'cinematic-drum-big',.55),(1180.76,.3,'foley-glass-touch',.4)]
E+=steps(2000,5,.25,.3)+[(2002.9,.2,'mechanical-ratchet-light',.35),(2002.9,1.1,'mechanical-ratchet-light',.3),(2006.86,.0,'cinematic-metal-big',.25),(2006.86,.6,'mechanical-ratchet-light',.5),(2008.48,0,'reverse-whoosh-short-soft',.5),(2010.5,.2,'writing-pencil-write',.4),(2012.46,.0,'riser-1s-strong',.4),(2012.46,.8,'impact-heavy-hard',.5),(2014.4,.1,'foley-wood-slide',.4),(2015.69,.7,'mechanical-lock-heavy',1),(2015.69,.72,'cinematic-metal-big',.45),(2017.94,.45,'impact-heavy-hard',.8),(2017.94,.5,'foley-wood-touch',1),(2020.43,0,'shimmer-short-bright',.4),(2021.79,1.2,'mechanical-switch-heavy',1),(2021.79,1.22,'bass-sub-drop-short',.5),(2024.94,.3,'pop-medium-bubble',.4),(2027.02,.2,'whoosh-slow-soft',.5)]+[(2028.75,.143*k,'click-button-firm',.35) for k in range(8)]+[(2030.32,.1,'tone-ding-low',.4),(2030.32,.6,'digital-denied',.25),(2031.76,0,'whoosh-slow-soft',.4),(2032.92,.1,'mechanical-switch-light',.5),(2032.92,.9,'props-page-turn',.5)]+[(2035.2,.1+.45*k,'writing-pencil-write',.55) for k in range(5)]+[(2037.64,.05,'foley-card-slide',.6),(2037.64,.8,'foley-card-slide',.6),(2037.64,1.5,'foley-card-slide',.6)]+[(2040.09,.08*k,'foley-card-slide',.3) for k in range(11)]+[(2042.41,.4,'impact-light-firm',.6),(2043.9,.2,'props-page-turn',.8),(2045.22,.4,'appear-poof',.6),(2046.52,.3,'digital-decrypt',.3),(2048.38,0,'whoosh-slow-soft',.4),(2051.23,0,'impact-deep-soft',.5),(2053.15,.3,'mechanical-slider-light',.5),(2055.6,.2,'digital-decrypt',.3),(2059.2,.4,'shimmer-short-sparkle',.4),(2060.23,.3,'pop-small-out',.4)]+[(2061.42,.07*k,'writing-marker-tick',.35) for k in range(16)]+[(2063.06,.0,'impact-heavy-soft',.7),(2063.06,1.1,'impact-heavy-hard',.6),(2064.99,.8,'swipe-fast-firm',.6),(2067.15,.3,'whoosh-fast-medium',.5),(2067.15,.8,'impact-medium-firm',.8),(2069.05,.2,'move-spin',.35),(2071.2,.2,'bass-808-short',.4),(2072.9,.1,'impact-deep-firm',.5),(2072.9,.6,'impact-deep-firm',.5),(2077.84,.1,'swish-soft',.4),(2079.5,.1,'impact-deep-soft',.7),(2079.5,.7,'impact-deep-soft',.7),(2081.19,.2,'shimmer-medium-bright',.4),(2083.11,0,'cinematic-thunder-big',.4),(2084.69,0,'cinematic-slam-big',.6),(2085.94,0,'impact-heavy-hard',.45)]+[(2089.6,.1*k,'props-page-turn',.3) for k in range(0,22,2)]+[(2092.31,.1,'sting-playful-short',.35)]+[(2093.93,.1+.22*k,'pop-small-in',.45) for k in range(9)]+[(2096.58,.8,'foley-plastic-slide',.4),(2096.58,1.05,'props-splash',.9),(2098.69,.1,'whoosh-slow-soft',.5),(2100.99,0,'impact-light-soft',.5),(2104.3,.2,'writing-marker-draw',.5),(2108.6,.2,'ambi_swoosh',.3),(2112.81,.3,'foley-paper-touch',1),(2114.25,.2,'swish-soft',.4),(2120.5,.4,'foley-wood-slide',.6),(2121.65,.4,'foley-paper-touch',.4),(2123.75,.4,'appear-poof',.6),(2123.75,.9,'appear-poof',.4),(2126.5,.3,'digital-decrypt',.35),(2127.83,.3,'writing-marker-write',.7),(2127.83,.8,'writing-marker-write',.7),(2129.12,.5,'digital-decrypt',.3)]+steps(2131.72,3,.36,.28)+steps(2132.98,4,.36,.3,'foley-paper-touch')+[(2137.71,.6,'props-doorbell',.35),(2139.85,.3,'appear-poof',.7),(2141.2,.8,'money-notes',.5),(2144.13,.3,'appear-poof',.7),(2145.53,.4,'foley-paper-slide',.5),(2148.34,.3,'appear-poof',.7),(2149.75,0,'shimmer-short-soft',.4),(2151.46,.55,'tone-ding-high',.5),(2153.37,0,'impact-deep-soft',.6),(2155.31,.4,'mechanical-shutter-light',.4),(2155.31,.9,'digital-decrypt',.3),(2157.63,.3,'mechanical-switch-heavy',.4),(2161.7,.1,'mechanical-switch-light',.5),(2164.44,.1,'impact-deep-soft',.5),(2166.12,.4,'ambi_dark_woosh',.4)]+[(2168.35,.2+.45*k,'tone-step-%d'%(4-k),.35) for k in range(4)]+[(2170.36,.7,'foley-wood-touch',.8),(2171.88,0,'time-clock',.5),(2173.6,.2,'whoosh-slow-soft',.45),(2175.21,.4,'digital-decrypt',.35),(2177.16,.4,'foley-plastic-touch',.8),(2179,.2,'writing-pen-write',.6),(2179,1.2,'writing-pen-write',.6),(2181.23,0,'impact-deep-soft',.7),(2182.08,0,'impact-deep-soft',.8)]
E+=[(3000,.2,'foley-fabric-touch',.5),(3003.09,.9,'impact-medium-firm',.5),(3005.95,.3,'mechanical-ratchet-heavy',.5),(3007.78,.2,'foley-fabric-slide',.3),(3008.98,.1,'mechanical-switch-light',.5),(3010.55,.1,'pop-medium-in',.4),(3010.55,1.35,'pop-large-bubble',.6)]+[(3012.84,.2+.18*k,'digital-blip-subtle',.4) for k in range(6)]+[(3014.74,.2,'digital-blip-subtle',.4),(3016.29,.05,'foley-paper-slide',.7),(3016.29,.55,'foley-paper-slide',.6),(3016.29,1.2,'foley-paper-slide',.6),(3016.29,1.65,'foley-paper-slide',.6),(3018.83,.3,'appear-poof',.6),(3020.93,.1,'foley-wood-slide',.4),(3023.24,.3,'foley-glass-touch',.4)]+[(3025.16,.4*k,'data-tick',.35) for k in range(5)]+[(3029.02,0,'appear-poof',.35),(3030.84,.1,'digital-denied',.25),(3031.96,.1,'swish-soft',.3),(3040.3,.1,'props-splash',.35),(3043.06,.4,'foley-fabric-slide',.5),(3043.06,1.0,'foley-plastic-touch',.5)]+[(3046.24,.4*k,'data-tick',.35) for k in range(13)]+[(3049.13,.0,'impact-deep-soft',.5),(3050.83,0,'boom-drop-soft',.5),(3055.44,.2,'foley-fabric-slide',.4),(3060.04,0,'impact-deep-soft',.6),(3060.04,.8,'impact-deep-soft',.6),(3067.56,.4,'foley-fabric-slide',.4),(3069.74,.1,'foley-fabric-slide',.8),(3069.74,.8,'foley-fabric-slide',.6),(3071.8,.35,'foley-wood-touch',.4),(3071.8,.85,'mechanical-latch-heavy',.8),(3073.54,0,'riser-2s-soft',.35)]+[(3073.54,.3+.28*k,'appear-poof',.4) for k in range(7)]+[(3076.65,.2,'impact-deep-soft',.6),(3078.42,0,'props-page-turn',.5),(3081.52,.2,'digital-decrypt',.3),(3084.11,.2,'foley-wood-slide',.5),(3088.37,.1,'writing-scribble',.5),(3089.91,.1,'pop-small-bubble',.4)]+[(3092,.34*k,'tone-step-%d'%min(4,k+1),.35) for k in range(5)]+[(3094.21,.5,'mechanical-switch-heavy',.7),(3095.4,.45,'foley-glass-touch',1),(3095.4,.45,'impact-medium-firm',.6),(3099.1,.0,'riser-2s-soft',.35),(3101.94,.1,'sting-playful-short',.3),(3103.34,.0,'money-coins-pour',.4),(3104.86,.0,'whoosh-medium-soft',.35),(3108.18,.35,'foley-fabric-touch',.5),(3114.74,.1,'props-page-turn',.8),(3114.74,.6,'impact-light-firm',.7),(3117.57,.45,'mechanical-lock-heavy',.9),(3117.57,.45,'impact-heavy-hard',.9),(3119.33,.1,'shimmer-long-soft',.6),(3119.33,.3,'reverse-whoosh-medium-soft',.4),(3125.4,.3,'foley-fabric-touch',.4),(3127.38,.9,'pop-small-in',.5),(3130.18,.1,'swish-soft',.35)]+steps(3132.6,5,.2,.35)+[(3134.53,0,'faller-1s-soft',.2),(3142.96,.1,'foley-fabric-touch',.4),(3149.6,.4,'pop-small-bubble',.4),(3150.54,.2,'data-bar-grow',.4),(3150.54,.8,'data-bar-grow',.45),(3150.54,1.4,'transform-grow',.5),(3150.54,2.1,'pop-medium-in',.5),(3156.43,.5,'digital-blip-clear',.6),(3158.14,0,'pop-small-in',.5),(3158.14,1.2,'pop-small-in',.5)]+steps(3160.65,3,.34,.3)+[(3161.68,.05,'props-shop-bell',.6),(3164.17,.2,'props-shop-bell',.25),(3173.88,.85,'digital-blip-clear',.5),(3185.8,.1,'foley-fabric-slide',.6),(3187.48,0,'whoosh-slow-soft',.3),(3196.94,.1,'props-splash',.3),(3197.97,.1,'digital-blip-subtle',.4),(3203.2,4.0,'shimmer-long-soft',.4)]
miss={n for _,_,n,_ in E if n not in F}
if miss:sys.exit('no such sounds: '+str(miss))
for o,d,n,g in E:add(fx,snd(n,2.4 if re.search('shimmer|drum|boom|thunder|applause|riser|coins',n) else 1.3),tm(o)+d,g*.55)
def ring(o0,o1,every,n,g):
    t=tm(o0)
    while t<tm(o1)-.1:add(fx,snd(n,min(every,1.2)),t,g);t+=every
al=np.concatenate([np.sin(2*np.pi*(2093 if k%2 else 1760)*np.arange(2600)/R)*np.hanning(2600) for k in range(24)])
add(fx,al,tm(3134.53),.13)
ring(3166.73,3171.13,1.6,'phone-ring-classic',.32)
def air(o0,o1,lo,hi,g):
    t0,t1=tm(o0),tm(o1);n=int((t1-t0)*R);y=sosfilt(butter(2,[lo,hi],'band',fs=R,output='sos'),rng.standard_normal(n));y/=y.std();e=np.clip(np.minimum(np.arange(n),n-np.arange(n))/9000,0,1);add(fx,y*e*(1+.35*np.sin(np.arange(n)/R*1.1)),t0,g)
for a,b,lo,hi,g in [(1027.5,1028.46,300,900,.012),(1048.46,1050.63,120,700,.018),(1062.52,1071.7,250,3000,.004),(1068.59,1069.93,2500,7000,.02),(1160.19,1168.89,150,900,.014),(1177.83,1181.2,150,900,.014),(2000,2021.79,200,1200,.012),(2131.72,2134.38,200,900,.02),(2145.53,2148.34,200,700,.03),(3040.3,3043.06,150,800,.022),(3131.3,3132.6,700,6000,.05),(3144.81,3146.63,2500,7000,.02),(3160.65,3164.17,200,1200,.014),(3196.94,3197.97,150,800,.022),(3198.9,3210,150,800,.022)]:air(a,b,lo,hi,g)
# ---------- music
f=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*R))/R
@lru_cache(None)
def pno(m,d=2.6):
    t=T(d);return sum(np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*t+k)*np.exp(-t*(1.1+.55*k+m*.008))/k**1.55*(1 if k%7 else .3) for k in range(1,9))*np.minimum(1,t*220)*np.minimum(1,(d-t)*8)
@lru_cache(None)
def piz(m,d=.42):
    t=T(d);return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(9+5*k))/k**1.1 for k in range(1,7))*np.minimum(1,t*500)
@lru_cache(None)
def box(m,d=1.8):
    t=T(d);return (np.sin(2*np.pi*f(m)*t)*np.exp(-t*3)+.35*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*7)+.15*np.sin(2*np.pi*f(m)*5.4*t)*np.exp(-t*14))*np.minimum(1,t*500)
@lru_cache(None)
def bas(m,d=.6):
    t=T(d);return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)+.12*np.sin(6*np.pi*f(m)*t))*np.exp(-t*3.2)*np.minimum(1,t*150)*np.minimum(1,(d-t)*20)
def pad(ms,d,a=.7):
    t=T(d);e=np.clip(np.minimum(t/a,(d-t)/a),0,1);e=e*e*(3-2*e);return sum((np.sin(2*np.pi*f(m)*(1+q)*t+q*900+m)+.3*np.sin(4*np.pi*f(m)*(1-q)*t)+.12*np.sin(6*np.pi*f(m)*(1+q/2)*t))*(1+.12*np.sin(t*2.2+m)) for m in ms for q in(-.0028,0,.0031))*e/len(ms)/3
@lru_cache(None)
def kick():t=T(.3);return np.sin(2*np.pi*(46*t+8*(1-np.exp(-t*26))))*np.exp(-t*12)
@lru_cache(None)
def shk(k=0):
    x=np.random.default_rng(k).standard_normal(int(.07*R));return sosfilt(butter(2,6000,'high',fs=R,output='sos'),x)*np.exp(-T(.07)*70)
@lru_cache(None)
def snp():
    x=np.random.default_rng(9).standard_normal(int(.16*R));return sosfilt(butter(2,[900,5000],'band',fs=R,output='sos'),x)*np.exp(-T(.16)*32)
def p(x,t,g,w=.3):add(mu,x,t,g);add(wet,x,t,g*w)
C={'C':[48,60,64,67],'Am':[45,60,64,69],'F':[41,60,65,69],'G':[43,59,62,67],'Dm':[50,57,62,65],'Em':[52,59,64,67],'E':[40,59,64,68],'Bb':[46,58,62,65],'Fm':[41,60,65,68]}
TH=[(0,76,2),(2,79,1),(3,76,1),(4,72,3),(7,74,1),(8,77,1.5),(9.5,76,.5),(10,74,1),(11,72,1),(12,74,4),(16,76,1),(17,79,1),(18,84,1),(19,83,1),(20,81,2),(22,79,1),(23,76,1),(24,77,1),(25,76,1),(26,72,2),(28,74,2),(30,71,2)]
def sec(o0,o1,kind,ch,bpm,g=1):
    g*={'hold':1.6,'sad':1.2,'myst':1.25,'theme':.85,'big':.82}.get(kind,1)
    a,b=tm(o0),tm(o1);q=60/bpm;ch=[C[x] for x in ch.split()];t=a;i=0
    end=lambda d:min(d,b-t+.5)
    while t<b-.05:
        c=ch[(i//8)%len(ch)];h=i%8;bar=i//8
        if kind=='tense':
            p(piz([45,52,57,52,44,52,56,52][h]),t,.36*g);h%4==0 and add(mu,kick(),t,.6*g);h==0 and p(pad([33,45,52],end(4*q+.5)),t,.2*g)
        elif kind=='play':
            if h in(0,2,3,5,6):p(piz(c[[1,0,3,2,0,2,3,0][h]]+12),t,.27*g)
            if h in(0,4):p(bas(c[0]-(12 if h==4 and c[0]>47 else 0),.4),t,.42*g,.05)
            h%2 and add(mu,shk(i%5),t,.05*g);h==4 and add(mu,snp(),t,.12*g);h==0 and add(mu,kick(),t,.3*g)
            if bar%4==3 and h in(4,5,6):p(box(c[1+(h-4)]+24),t,.1*g)
        elif kind=='sneak':
            if h in(0,3,4,6):p(piz([45,48,50,51,52,51,50,48][h]-12+(bar%2)*0,.5),t,.6*g)
            h in(2,6) and add(mu,snp(),t,.1*g);h%2==0 and add(mu,shk(i%4),t,.045*g)
            if bar%2 and h in(1,5):p(piz([69,0,0,0,0,72][h]),t,.2*g)
        elif kind in('piano','theme','big'):
            if h%2==0 or kind=='big':p(pno(c[[0,1,2,3,1,2,3,2][h]]-(0 if h else 0)),t,(.2 if h else .3)*g,.5)
            if h==0:p(pad(c[1:],end(4*q+.8)),t,(.16 if kind!='big' else .3)*g,.5);p(bas(c[0],min(2,4*q)),t,(.18 if kind!='big' else .34)*g,.1)
            if kind=='big':h==0 and add(mu,kick(),t,.35*g);h==4 and add(mu,snp(),t,.13*g);h%2 and add(mu,shk(i%5),t,.04*g)
        elif kind=='sad':
            if h in(0,3,6):p(pno(c[{0:1,3:3,6:2}[h]]),t,.2*g,.7)
            if h==0:p(pad([c[0]]+c[1:3],end(4*q+1)),t,.2*g,.5)
        elif kind=='myst':
            if h==0:p(pad([c[0]-12,c[0],c[2]],end(4*q+1),1),t,.3*g,.5)
            if h in(0,3,5):p(box([81,76,80,83,81,88,84,80][(h+bar*3)%8]),t,.09*g,.9)
            if h%4==0:add(mu,kick(),t,.2*g)
        elif kind=='pulse':
            h%2==0 and p(bas(c[0]-12 if c[0]>45 else c[0],.3),t,.38*g,.1)
            p(piz(c[1+h%3]),t,.13*g*(1+.6*min(1,(t-a)/(b-a))));h%4==0 and add(mu,kick(),t,.55*g);h==0 and p(pad(c,end(4*q+.6)),t,.25*g,.5)
        elif kind=='box':
            if h in(0,2,3,4,6):p(box(c[[1,0,2,3,1,0,2,0][h]]+12),t,.15*g,.8)
            if h==0:p(pad(c[1:],end(4*q+.6)),t,.12*g,.5)
        elif kind=='hold':
            if h==0 and bar%2==0:p(pad(c,end(8*q+.6)),t,.28*g,.5)
        t+=q/1;i+=1
    if kind in('theme','big'):
        k=0
        while 1:
            done=0
            for x,m,l in TH:
                y=a+(x+k*32)*2*q
                if y>b-.3:done=1;break
                p(pno(m,min(2.6,l*2*q+.8)),y,(.3 if kind=='theme' else .34)*g,.6)
                if kind=='big':p(box(m+12),y,.05*g,.8)
            if done:break
            k+=1
SEC=[(1000,1007.35,'tense','Am',216,1),(1007.35,1011.1,'hold','F Dm',160,1.1),(1011.1,1028.46,'play','C Am F G',216,.9),(1028.46,1035.77,'play','Am F C G',216,1.05),(1035.77,1037.58,'hold','Am',160,1),(1037.58,1043.1,'myst','Am F',150,1.2),(1043.1,1046.09,'hold','Am',160,.8),(1046.09,1062.52,'sad','Am F C G',132,1),(1062.52,1073.71,'play','C F C G',190,.75),(1073.71,1079.33,'theme','C Am F G',150,.75),(1079.33,1087.71,'sad','Am Dm F E',120,1),(1087.71,1103.82,'theme','C Am F G',150,1),(1103.82,1131.86,'play','C Am F G',216,.95),(1131.86,1137.77,'sneak','Am',216,.8),(1137.77,1141.35,'hold','C',160,.4),(1141.35,1155.13,'sneak','Am',208,.8),(1155.13,1166.49,'play','C F G C',224,1.1),(1166.49,1182,'myst','Am F Dm E',160,1.1),(2000,2006.86,'play','C Am F G',216,.8),(2006.86,2017.94,'tense','Am',226,1.1),(2017.94,2021.79,'hold','C F',160,.8),(2021.79,2032.92,'myst','Am F Dm E',160,1.1),(2032.92,2045.22,'sad','Am F C G',150,1),(2045.22,2057.51,'myst','Am F Dm E',160,1.1),(2057.51,2063.06,'play','C G',208,.8),(2063.06,2076.43,'sneak','Am',208,.95),(2076.43,2092.31,'tense','Am',206,1.05),(2092.31,2098.69,'sneak','Am',220,1),(2098.69,2112.81,'sad','Am F C G',136,1.05),(2112.81,2123.75,'theme','F G C Am',150,.8),(2123.75,2131.72,'myst','Am F',160,1.1),(2131.72,2149.75,'box','Am F C G',190,1),(2149.75,2153.37,'play','C F',200,.75),(2153.37,2171.88,'sad','Am F Dm E',140,1.15),(2171.88,2183.5,'pulse','Am F Dm E',170,.8),(3000,3018.83,'sneak','Am',204,.75),(3018.83,3029.02,'hold','Am F',160,.9),(3029.02,3037.8,'sad','C Am F G',132,.9),(3037.8,3053.49,'theme','C Am F G',136,.85),(3053.49,3067.56,'sad','Am F Dm E',126,1.1),(3067.56,3084.11,'pulse','Am F Dm E',168,.85),(3084.11,3096.89,'pulse','F G Am E',176,.95),(3096.89,3108.18,'pulse','Dm E Am E',188,1),(3108.18,3117.57,'theme','C Am F G',132,.8),(3123.05,3134.53,'box','C Am F G',176,1.1),(3134.53,3142.96,'hold','C F',160,.6),(3142.96,3166.73,'play','C F Am G',200,.85),(3166.73,3173.88,'hold','F G',160,.9),(3173.88,3187.48,'big','C Am F G',152,.95),(3187.48,3196.94,'sad','F G C Am',136,.95),(3196.94,3210,'big','C Am F G',150,1.1)]
for a,b,k,c,bp,g in SEC:sec(a,b,k,c,bp,g)
k=int(tm(3117.57)*R)+int(.45*R);k1=int(tm(3123.05)*R)
def rev(x,sd,d=2.2):
    r=np.random.default_rng(sd);n=int(d*R);h=sosfilt(butter(1,[250,5200],'band',fs=R,output='sos'),r.standard_normal(n))*np.exp(-np.arange(n)/R*3.1);h/=np.sqrt((h**2).sum());return fftconvolve(x,h)[:N]
wL,wR=rev(wet,1),rev(wet,2);ML,MR=mu+wL*.9,mu+wR*.9
g=np.ones(N);q=int(.35*R);g[k:k+q]=np.linspace(1,0,q);g[k+q:k1]=0;ML*=g;MR*=g
fl,fr=rev(fx,3,.9),rev(fx,4,.9)
vo=np.zeros(N);add(vo,dec(v),0);e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');e=np.convolve(e,np.ones(8820)/8820,'same');du=1-.42*np.minimum(1,e/.02)
V=vo*1.5;G=.92*(.6+.4*du);A,B=[V+(fx+r*.16)*G+m*.4*du for r,m in((fl,ML),(fr,MR))]
z=int(1.2*R)
for m in(A,B):m[-z:]*=np.linspace(1,0,z)**1.5
m=np.stack([A,B],1);m=np.tanh(m*.95);w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((m*31500).astype('<i2').tobytes());w.close()
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);Z=e>.01;print('voice %.1f fx %.1f music %.1f dB while speaking'%(db(V[Z]),db((fx*G)[Z]),db((ML*.4*du)[Z])))
for a,b,k,*_ in SEC:
    i,j=int(tm(a)*R),int(tm(b)*R);print('%d %-6s %5.1f'%(a,k,db((ML*.4*du)[i:j])),end=' | ')
