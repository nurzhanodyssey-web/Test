/* ================= JACK THE RIPPER EPISODE: part 1 ================= */
function ripperFig(c,x,fy,s,t,o={}){c.save();c.translate(x,fy);c.scale(s,s);const sw=Math.sin(t*1.4)*2;
  const col=o.col||'#050406';
  c.fillStyle=col;
  // long coat / cape
  c.beginPath();c.moveTo(-44,-300);c.quadraticCurveTo(0,-312,44,-300);c.lineTo(78,-130);c.quadraticCurveTo(100,-40,112+sw,0);c.lineTo(-112+sw,0);c.quadraticCurveTo(-100,-40,-78,-130);c.closePath();c.fill();
  // arms
  c.strokeStyle=col;c.lineCap='round';c.lineWidth=26;c.beginPath();c.moveTo(-50,-290);c.lineTo(-74,-160);c.lineTo(-70,-90);c.stroke();c.beginPath();c.moveTo(50,-290);c.lineTo(o.armUp?110:76,o.armUp?-200:-160);c.lineTo(o.armUp?150:72,o.armUp?-250:-90);c.stroke();
  c.fillStyle=o.hand||'#c9c2b0';c.beginPath();c.arc(-70,-84,11,0,7);c.fill();if(!o.paper){c.beginPath();c.arc(72,-84,11,0,7);c.fill()}
  if(o.paper){c.save();c.translate(o.armUp?150:74,o.armUp?-262:-92);c.rotate(-.08);c.fillStyle='#e8e0c8';c.fillRect(-54,-86,108,98);c.fillStyle='#222';c.fillRect(-44,-76,88,12);c.fillStyle='rgba(0,0,0,.5)';for(let i=0;i<4;i++)c.fillRect(-44,-54+i*13,i%2?60:88,5);c.restore()}
  // head + hat
  c.fillStyle=col;c.beginPath();c.ellipse(0,-334,30,38,0,0,7);c.fill();
  c.beginPath();c.ellipse(0,-366,66,13,0,0,7);c.fill();c.fillRect(-36,-462,72,100);c.fillStyle='#17171b';c.fillRect(-36,-390,72,10);
  // face rim light + eyes
  c.fillStyle='rgba(210,215,225,.10)';c.beginPath();c.ellipse(2,-330,22,30,0,0,7);c.fill();
  const ec=o.eyes||'#f4f4ff';glow(c,-11,-334,30,ec,.9);glow(c,11,-334,30,ec,.9);c.fillStyle=ec;c.beginPath();c.ellipse(-11,-334,5.5,3,0,0,7);c.fill();c.beginPath();c.ellipse(11,-334,5.5,3,0,0,7);c.fill();
  c.restore()}
function cap2(c,x,fy,s,o){/* cape silhouette for capsule figures */c.save();c.translate(x,fy);c.scale(s*.78,s*.78);c.fillStyle='#07060a';c.beginPath();c.moveTo(-40,-300);c.lineTo(40,-300);c.quadraticCurveTo(120,-140,130,0);c.lineTo(-130,0);c.quadraticCurveTo(-120,-140,-40,-300);c.fill();c.beginPath();c.ellipse(0,-334,32,40,0,0,7);c.fill();glow(c,-12,-336,30,o.e,.9);glow(c,12,-336,30,o.e,.9);c.fillStyle=o.e;c.beginPath();c.ellipse(-12,-336,6,3,0,0,7);c.fill();c.beginPath();c.ellipse(12,-336,6,3,0,0,7);c.fill();c.restore()}
const JR=[
 {n:'ДРАКУЛА',draw:(c,x,fy,s)=>cap2(c,x,fy,s,{e:'#ff2a2a'})},
 {n:'НЕРОН',t:'nero'},
 {n:'КАЛИГУЛА',t:'sil',e:'#ffffff'},
 {n:'ИВАН ГРОЗНЫЙ',t:'ivan'},
 {n:'РАСПУТИН',draw:(c,x,fy,s)=>{const sc=s*.78;person(c,{x,y:fy-318*sc,s:sc,legs:1,body:'#15151a',hair:'#1a1612',hairStyle:'back',beard:'#1a1612',must:'#1a1612',skin:'#c9a68a',brow:1,mouth:'flat',look:[0,0],iris:'#8ac0e0',browW:10})}},
 {n:'КАЛИГУЛА II',t:'sil',e:'#ff9a2a',h:'cap'},
 {n:'ВЛАД ЦЕПЕШ',t:'sil',e:'#ff2a2a',h:'cap'},
 {n:'НАПОЛЕОН',t:'napoleon'},
 {n:'БАТОРИ',draw:(c,x,fy,s)=>cap2(c,x,fy,s,{e:'#ffffff'})},
 {n:'ДЖЕК-ПОТРОШИТЕЛЬ',draw:(c,x,fy,s,t)=>ripperFig(c,x,fy,s*.62,t,{paper:1})},
 {n:'ТОРКВЕМАДА',t:'sil',e:'#ff2a2a'},
 {n:'ГЕНРИХ VIII',t:'sil',e:'#ffffff',h:'cap'}];
JR[2].n='КАЛИГУЛА';JR[5].n='ЧИНГИЗХАН';
function jPos(lt){const T=5.2,u=clamp(lt/T),base=9-26*Math.pow(1-u,2);let p=base;if(lt>T)p+=.1*Math.sin((lt-T)*20)*Math.exp(-(lt-T)*6);return p}
function jRoulette(c,lt,t){const N=12,reveal=lt>5.55,rt=lt-5.55,p=jPos(lt),v=Math.abs(jPos(lt+.04)-jPos(lt-.04))/.08;
  // bg
  c.fillStyle=lg(c,0,0,0,H,[[0,'#2a050a'],[.45,'#13050a'],[1,'#050204']]);c.fillRect(0,0,W,H);
  c.save();c.globalCompositeOperation='lighter';const pulse=.6+.4*Math.sin(t*6);
  for(let i=0;i<9;i++){const a=(i-4)*.17+Math.sin(t*.9+i)*.05;c.fillStyle=lg(c,360,0,360+Math.sin(a)*900,900,[[0,'rgba(255,40,40,'+.2*pulse+')'],[1,'rgba(255,40,40,0)']]);poly(c,[[342,0],[378,0],[360+Math.sin(a)*1100+80,1000],[360+Math.sin(a)*1100-80,1000]],c.fillStyle)}c.restore();
  for(let i=0;i<7;i++){const x=60+i*100+Math.sin(t*.7+i)*8;silh(c,{x,y:700,s:.5,hat:i%2?'top':null,eyes:'#a01010',silc:'#09040a'})}
  c.fillStyle='rgba(10,3,6,.55)';c.fillRect(0,0,W,H);
  c.fillStyle=lg(c,0,930,0,H,[[0,'#1a0f12'],[1,'#050304']]);c.fillRect(0,930,W,H-930);
  for(let i=-1;i<22;i++)poly(c,[[i*40,942],[i*40+20,942],[i*40+6,962],[i*40-14,962]],'#c8921a');c.fillStyle='rgba(0,0,0,.55)';c.fillRect(0,942,W,20);
  // header
  const ha=reveal?Math.max(0,1-rt*6):1;c.save();c.globalAlpha=ha;const fl=hash(Math.floor(t*14))>.93?.4:1;c.globalAlpha=ha*fl;txt(c,'ДЕНЬ ИЗ ИСТОРИИ',360,86,'40px Russo','#ff3b3b',{shadow:'#f00',blur:26,ls:3});c.restore();
  // capsules
  const list=[];for(let i=0;i<N;i++){let d=((i-p)%N+N)%N;if(d>N/2)d-=N;list.push({i,d})}list.sort((a,b)=>Math.abs(b.d)-Math.abs(a.d));
  const cur=Math.round(p),ci=((cur%N)+N)%N;
  for(const e of list){const ad=Math.abs(e.d);if(ad>2.6)continue;let s=1.18-.3*Math.min(ad,2);let x=360+Math.sign(e.d)*(ad<1?ad*250:250+(ad-1)*190);let dark=clamp(ad*.28,0,.8);let ga=1;
    if(reveal){if(e.i===9){s=lerp(s,1.12,eo(rt/.5));dark=0}else ga=1-eo(rt/.35)}
    if(ga<.02)continue;c.save();c.globalAlpha=ga;
    if(v>2.2&&!reveal){const k=Math.min(1,(v-2)/4)*26;c.globalAlpha=ga*.32;capsule(c,x-k,930,s,JR[e.i],t,dark);capsule(c,x+k,930,s,JR[e.i],t,dark);c.globalAlpha=ga*.9}
    capsule(c,x,930,s,JR[e.i],t,dark);c.restore()}
  // crawling current name
  if(!reveal){const k=(p%1+1)%1;const nm=JR[ci].n;const sl=eo(1-Math.abs(((p+.5)%1)-.5)*2*1.4);const yy=170+(1-sl)*-30;c.save();c.globalAlpha=clamp(sl*1.2);txt(c,nm,360,yy+10,'800 34px Mont','#fff',{shadow:'#ff2a2a',blur:20,ls:3});c.restore()}
  // pointer
  const wob=reveal?Math.sin(rt*40)*3*Math.exp(-rt*5):0;
  c.save();c.globalCompositeOperation='lighter';c.fillStyle='rgba(255,200,40,.28)';c.fillRect(353+wob,220,14,740);c.restore();c.fillStyle='#f2c53d';c.fillRect(357.5+wob,220,5,740);c.fillStyle='#fff3b0';c.beginPath();c.arc(360+wob,946,11,0,7);c.fill();glow(c,360+wob,946,50,'#ffc83a',.8);
  // beat flashes on index change
  if(!reveal&&lt<5.2){const ph=((p+.5)%1+1)%1;c.fillStyle='rgba(255,255,255,'+(.10*Math.max(0,1-ph*3.5)*Math.min(1,v/2))+')';c.fillRect(0,0,W,H)}
  // blackout flicker before reveal
  if(lt>5.1&&lt<5.55){const f=hash(Math.floor(t*30))>.5?.78:.2;c.fillStyle='rgba(0,0,0,'+f+')';c.fillRect(0,0,W,H);if(hash(Math.floor(t*30)+4)>.6){c.fillStyle='rgba(255,40,40,.25)';c.fillRect(0,0,W,H)}}
  if(reveal){const a=eo(rt/.3);
    c.save();c.globalAlpha=.5*a;c.translate(360,640);c.rotate(rt*.12);for(let i=0;i<22;i++){c.rotate(Math.PI*2/22);c.fillStyle=lg(c,0,0,0,-900,[[0,'rgba(255,50,50,.9)'],[1,'rgba(255,50,50,0)']]);poly(c,[[-14,0],[14,0],[40,-900],[-40,-900]],c.fillStyle)}c.restore();
    // redraw jack capsule above rays
    capsule(c,360,930,1.12,JR[9],t,0);
    const ps=1+Math.max(0,.3-rt)*2,gl=rt<.45?Math.sin(t*80)*6:0;
    c.save();c.translate(360+gl,84);c.scale(ps,ps);c.globalAlpha=a;txt(c,'ДЖЕК',0,0,'88px Russo','#fff',{stroke:'#000',sw:14,shadow:'#f00',blur:30});c.restore();
    c.save();c.translate(360-gl,168);c.scale(ps,ps);c.globalAlpha=a;txt(c,'ПОТРОШИТЕЛЬ',0,0,'80px Russo','#ff2222',{stroke:'#000',sw:14,shadow:'#f00',blur:30});c.restore();
    c.save();c.globalAlpha=a;txt(c,'ОН ОСТАВЛЯЕТ ПИСЬМА',360,226,'600 26px Osw','rgba(255,255,255,.88)',{ls:10,shadow:'#000',blur:8});c.restore();
    c.fillStyle='rgba(255,255,255,'+.9*Math.max(0,1-rt/.3)+')';c.fillRect(0,0,W,H)}
}
/* ================= street engine ================= */
function fogBand(c,t,y,h,a,seed,col){for(let i=0;i<6;i++){const x=((hash(seed+i)*1100+t*(8+hash(i+seed)*16))%1300)-300;c.fillStyle=rg(c,x,y+(hash(i+3+seed)-.5)*h,0,320,[[0,rgba(col,a)],[1,rgba(col,0)]]);c.fillRect(x-320,y-h,640,h*2)}}
function jStreet(c,t,o){const vx=o.vx||360,vy=o.vy||560,f=o.f||520,dol=o.dolly||0,zn=dol+.5,Zf=o.Zf||34;const pt=(X,Y,Z)=>P(vx,vy,f,X,Y,Z-dol);
  const lampI=o.lamps||(()=>1),dark=o.dark==null?.5:o.dark;
  c.fillStyle=lg(c,0,0,0,H,[[0,'#070b12'],[.45,'#16232f'],[1,'#07090d']]);c.fillRect(-80,-80,W+160,H+160);
  glow(c,vx,vy-20,420,o.glow||'#8fa4b4',.32*(o.fogA==null?1:o.fogA));
  for(const sd of[-1,1]){const X=sd*1.6;
    poly(c,[pt(X,-3.4,Zf),pt(X,.9,Zf),pt(X,.9,zn),pt(X,-3.4,zn)],lg(c,vx,0,vx+sd*400,0,[[0,'#1d1716'],[1,'#35261f']]));
    c.strokeStyle='rgba(0,0,0,.28)';c.lineWidth=1.5;for(let y=-3.2;y<.9;y+=.35){const a=pt(X,y,Zf),b=pt(X,y,zn);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}
    for(let z=Math.ceil(zn/1.8)*1.8;z<Zf;z+=1.8){const idx=Math.round(z/1.8)*2+(sd>0?1:0);
      for(let r=0;r<3;r++){const y0=[-2.7,-1.6,-.6][r],y1=y0+.75,lit=hash(idx*3+r+(o.seed||0))>dark&&!(o.winOff&&o.winOff(idx,r));
        const q=[pt(X,y0,z+.25),pt(X,y0,z+1.25),pt(X,y1,z+1.25),pt(X,y1,z+.25)];
        poly(c,q,lit?lg(c,0,q[0][1],0,q[2][1],[[0,'#f6c878'],[1,'#c4833a']]):'#07090d','#120d0b',2);
        if(lit){const m=[(q[0][0]+q[1][0])/2,(q[0][1]+q[2][1])/2];glow(c,m[0],m[1],150/(z-dol),'#ffb860',.5)}}}}
  // floor
  poly(c,[pt(-1.6,.9,Zf),pt(1.6,.9,Zf),pt(1.6,.9,zn),pt(-1.6,.9,zn)],lg(c,0,vy,0,H,[[0,'#2c2d31'],[1,'#0d0d10']]));
  c.strokeStyle='rgba(120,130,150,.13)';c.lineWidth=1.5;c.beginPath();for(let z=Math.ceil(zn/.5)*.5;z<Zf;z+=.5){const a=pt(-1.6,.9,z),b=pt(1.6,.9,z);c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1])}for(let X=-1.6;X<=1.6;X+=.4){const a=pt(X,.9,Zf),b=pt(X,.9,zn);c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1])}c.stroke();
  // lamps far->near
  const lamps=[];for(let i=0;i<10;i++)lamps.push({i,z:3+i*3.2,sd:i%2?1:-1});
  for(let k=lamps.length-1;k>=0;k--){const L=lamps[k];if(L.z<zn)continue;const I=lampI(L.i,t);const a=pt(L.sd*1.42,.9,L.z),b=pt(L.sd*1.42,-1.75,L.z),sc=f/(L.z-dol);
    c.strokeStyle='#07080b';c.lineWidth=Math.max(1.5,.07*sc);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke();
    c.fillStyle='#0b0c10';rr(c,b[0]-.13*sc,b[1]-.3*sc,.26*sc,.32*sc,2);c.fill();
    if(I>.02){c.fillStyle='rgba(255,230,160,'+clamp(I)+')';rr(c,b[0]-.09*sc,b[1]-.26*sc,.18*sc,.24*sc,2);c.fill();glow(c,b[0],b[1]-.12*sc,.95*sc+60,'#ffc870',.75*I);glowE(c,a[0],a[1]+2,1.0*sc,.16*sc,'#ffc870',.4*I)}}
  fogBand(c,t,vy+60,70,.20*(o.fog==null?1:o.fog),1,'#a9b6c0');fogBand(c,t*.7,vy+260,90,.14*(o.fog==null?1:o.fog),9,'#a9b6c0');
  return pt}
function jLondon(c,lt,t){c.save();cam(c,{z:1+lt*.03,cy:760});
  c.fillStyle=lg(c,0,-100,0,900,[[0,'#060b14'],[.55,'#16273a'],[1,'#3c5668']]);c.fillRect(-80,-80,W+160,1100);
  for(let i=0;i<60;i++){c.fillStyle='rgba(255,255,255,'+(.2+.4*hash(i))+')';c.fillRect(hash(i)*W,hash(i+5)*380,1.6,1.6)}
  glow(c,520,300,300,'#8fb0d0',.22);c.fillStyle='#dfe8f4';c.beginPath();c.arc(540,300,32,0,7);c.fill();
  // far skyline
  c.fillStyle='#0a1018';for(let i=0;i<14;i++){const x=i*58-20,h=90+hash(i)*120;c.fillRect(x,860-h,50,h+40);if(hash(i+3)>.5){c.fillStyle='#e9b869';c.fillRect(x+10,860-h+16,8,12);c.fillStyle='#0a1018'}}
  // Big Ben
  const bx=400;c.fillStyle='#070b12';c.fillRect(bx-46,420,92,460);c.fillRect(bx-58,380,116,60);c.fillRect(bx-40,300,80,90);poly(c,[[bx-40,300],[bx+40,300],[bx+8,170],[bx-8,170]],'#070b12');c.fillRect(bx-2,120,4,52);
  c.fillStyle='#f0d890';c.beginPath();c.arc(bx,350,32,0,7);c.fill();c.strokeStyle='#201a10';c.lineWidth=3;c.beginPath();c.moveTo(bx,350);c.lineTo(bx,330);c.moveTo(bx,350);c.lineTo(bx+14,356);c.stroke();glow(c,bx,350,170,'#ffd890',.7);
  c.fillStyle='#070b12';c.fillRect(bx+46,640,300,240);for(let i=0;i<8;i++){c.fillRect(bx+60+i*34,600,20,50)}
  // thames
  c.fillStyle=lg(c,0,880,0,1280,[[0,'#10202c'],[1,'#04080c']]);c.fillRect(-80,880,W+160,500);
  for(let i=0;i<24;i++){const y=900+i*16,w=40+hash(i)*140,x=bx+Math.sin(t*1.6+i)*14+(hash(i+2)-.5)*40;c.fillStyle='rgba(255,208,120,'+(.26-i*.01)+')';c.fillRect(x-w/2,y,w,3)}
  for(const lx of[90,250,620]){c.fillStyle='#05070a';c.fillRect(lx-3,820,6,170);glow(c,lx,812,130,'#ffc870',.7+.1*Math.sin(t*9+lx));c.fillStyle='#fff0c0';c.beginPath();c.arc(lx,810,8,0,7);c.fill()}
  fogBand(c,t,880,80,.3,2,'#a9b6c0');fogBand(c,t*.8,1000,90,.25,6,'#a9b6c0');
  c.restore();
  const a=eo(lt/.4);c.save();c.globalAlpha=a;txt(c,'ЛОНДОН',360,230,'900 74px Mont','#fff',{stroke:'#000',sw:12,shadow:'#000',blur:20,ls:8});c.restore()}
function jWhite(c,lt,t){c.save();cam(c,{z:1+lt*.02,cy:700});jStreet(c,t,{dolly:lt*.55,lamps:(i,tt)=>.9+.1*Math.sin(tt*10+i*3),dark:.4});c.restore();
  const a=eo(lt/.35);c.save();c.globalAlpha=a;txt(c,'УАЙТЧЕПЕЛ',360,200,'900 64px Mont','#fff',{stroke:'#000',sw:12,shadow:'#000',blur:20,ls:6});c.restore();
  const b=eo((lt-.12)/.3),gl=lt>.12&&lt<.45?Math.sin(t*90)*6:0;c.save();c.translate(360+gl,330);c.scale(1+(1-b)*.5,1+(1-b)*.5);c.globalAlpha=b;txt(c,'1888',0,0,'150px Russo','#ff2a2a',{stroke:'#200',sw:10,shadow:'#f00',blur:40});c.restore()}
