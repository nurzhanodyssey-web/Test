# грубая раскладка слов по паузам (динамика): сегменты речи <-> слова, рвём по знакам препинания
import re,subprocess,sys
T="""Мурад… Четвёртый. Глоток кофе. И тебя казнят. Стамбул. Тысяча шестьсот тридцать третий год. Город только что горел. Двадцать тысяч домов. Султан назначил виноватых. Кофейни. Там курят. И болтают о нём. Не пей… кофе. Говорят, по ночам он ходит сам. Переодетый. Говорят, булаву в шестьдесят кило он крутит одной рукой. А у тебя в подвале тайная кофейня. Три стука. Пять своих. Пять чашек. И вдруг приходит шестой. Огромный. Молчит. Кофе не пьёт. Наутро чашек четыре. Потом три. Потом две. Остались ты и Ахмед. Ахмед кивает на новенького. Это он! Ночь. Он идёт за тобой. По крышам! Тупик! Он хватает тебя. И зажимает рот. Внизу проходит стража. Он не молчит. Он немой. Он служил во дворце. И знает султана в лицо. Он берёт уголь. И рисует. Чалма. Брови. Шрам. Это… Ахмед. Ты запираешь подвал. Три стука. Ахмед улыбается. И протягивает тебе… кофе."""
W=[]
for x in T.replace('— ','').split(): W.append(x)
o=subprocess.run(['ffmpeg','-hide_banner','-i','voice_raw.mp3','-af','silencedetect=noise=-32dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; E=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
seg=[]; a=0.04
for s,e in zip(S,E): seg.append((a,s)); a=e
seg=[x for x in seg if x[1]-x[0]>.12]; v=[max(.6,len(re.findall('[аеёиоуыэюяАЕЁИОУЫЭЮЯ]',w))+.12*len(re.sub('[^а-яА-Я]','',w))) for w in W]
n,m=len(W),len(seg); rate=sum(b-a for a,b in seg)/sum(v); INF=1e9
D=[[INF]*(m+1) for _ in range(n+1)]; B={}; D[0][0]=0
for j in range(1,m+1):
    d=seg[j-1][1]-seg[j-1][0]
    for i in range(j,n+1):
        for k in range(max(0,i-9),i):
            if D[k][j-1]>=INF: continue
            q=sum(v[k:i])*rate; c=(d-q)**2/(.15+q)*4; last=W[i-1][-1]; gap=(seg[j][0]-seg[j-1][1]) if j<m else 1
            c+=0 if last in '.!?…»' else (.05 if last in ',:' else .9*gap+.5)
            c+=sum(.9 if W[z][-1] in '.!?…' else .12 if W[z][-1]==',' else 0 for z in range(k,i-1))
            if D[k][j-1]+c<D[i][j]: D[i][j]=D[k][j-1]+c; B[i,j]=k
i=n; R=[]
for j in range(m,0,-1): k=B[i,j]; R.append((seg[j-1],W[k:i])); i=k
for (a,b),w in R[::-1]: print(f'{a:6.2f} {b:6.2f}',' '.join(w))
