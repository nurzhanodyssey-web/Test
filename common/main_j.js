const cv=document.getElementById('cv'),ctx=cv.getContext('2d');
const OFF=document.createElement('canvas');OFF.width=W;OFF.height=H;const OFFc=OFF.getContext('2d');
const BUFA=document.createElement('canvas');BUFA.width=W;BUFA.height=H;const bA=BUFA.getContext('2d');
const BUFB=document.createElement('canvas');BUFB.width=W;BUFB.height=H;const bB=BUFB.getContext('2d');
window.ready=(async()=>{await Promise.all([document.fonts.load('900 60px Mont'),document.fonts.load('800 60px Mont'),document.fonts.load('60px Russo'),document.fonts.load('600 60px Osw'),document.fonts.load('60px Marck'),document.fonts.load('900 60px Play'),document.fonts.load('700 60px Play')]);return true})();
const SC=[
 [0,7.3,(c,l,t)=>jRoulette(c,l,t)],[7.3,9.4,(c,l,t)=>jLondon(c,l,t)],[9.4,12.0,(c,l,t)=>jWhite(c,l,t)],
 [12.0,13.4,(c,l,t)=>jBoyFace(c,l,t,'intro')],[13.4,15.5,(c,l,t)=>jCorner(c,l,t)],[15.5,20.2,(c,l,t)=>jFogHead(c,l,t)],[20.2,21.9,(c,l,t)=>jHeadline(c,l,t)],
 [21.9,25.2,(c,l,t)=>jFive(c,l,t)],[25.2,28.2,(c,l,t)=>jStackNote(c,l,t)],[28.2,30.4,(c,l,t)=>jNoBlank(c,l,t)],[30.4,33.0,(c,l,t)=>jNote1(c,l,t)],
 [33.0,36.1,(c,l,t)=>jBoyFace(c,l,t,'laugh')],[36.1,41.0,(c,l,t)=>jNote2(c,l,t)],[41.0,43.1,(c,l,t)=>jBoyFace(c,l,t,'scared')],
 [43.1,45.9,(c,l,t)=>jLampsOut(c,l,t)],[45.9,49.3,(c,l,t)=>jChase(c,l,t)],[49.3,53.8,(c,l,t)=>jHome(c,l,t)],[53.8,57.0,(c,l,t)=>jLetter(c,l,t)],
 [57.0,58.0,(c,l,t)=>jMine(c,l,t)],[58.0,60.9,(c,l,t)=>jSign(c,l,t)],[60.9,63.8,(c,l,t)=>jKnock(c,l,t)],[63.8,66.7,(c,l,t)=>jFinale(c,l,t)]];
const SEG=[
 [0.03,1.99,"Один из них сбежал из истории."],[2.44,5.07,"Посмотрим, кто придёт за тобой этой ночью."],[5.80,6.95,"Джек-потрошитель."],
 [7.33,7.95,"Лондон."],[8.26,8.93,"Уайтчепел."],[9.50,11.59,"1888 год."],[12.18,13.02,"Тебе двенадцать."],[13.62,15.07,"Ты продаёшь газеты на углу."],
 [15.69,19.99,"Туман глотает улицы, а в каждом заголовке одно и то же имя."],[20.45,21.58,"Джек-потрошитель."],
 [22.17,22.82,"Пять убитых."],[23.20,24.36,"Ни одного свидетеля."],[25.39,27.96,"Утром под стопкой газет ты находишь записку."],[28.43,29.95,"Без марки. Без имени."],
 [30.67,32.40,"«Спасибо, что читаешь обо мне»."],[33.03,35.61,"Ты смеёшься. Наверное, чья-то шутка."],[36.34,37.18,"На следующий день"],[37.43,37.92,"вторая:"],
 [38.69,40.54,"«Ты слишком любопытный мальчик»."],[41.27,42.35,"Ты больше не смеёшься."],[43.23,45.55,"Той ночью фонари гаснут один за другим."],
 [46.02,46.73,"Позади шаги."],[47.27,48.07,"Ты ускоряешься."],[48.34,49.05,"Шаги тоже."],[49.51,50.63,"Ты влетаешь домой."],[51.00,51.66,"Мама спит."],
 [52.07,52.59,"На столе"],[52.91,53.29,"письмо."],[54.03,54.99,"«Дорогой босс…»"],[55.70,56.64,"Ты узнаёшь почерк."],[57.01,57.53,"Он твой."],
 [58.09,58.99,"Внизу подпись:"],[59.45,60.30,"«Твой Джек»."],[61.19,62.40,"В дверь тихо стучат."],[62.81,63.31,"Три раза."],[64.08,64.49,"«Открой."],[64.98,66.09,"Я принёс тебе газету»."]];
const RED=/потрошител|убит|он твой|твой джек|три раза|открой/i;
const CAPS=[];
(function(){for(const[s,e,text]of SEG){const toks=text.split(' ').filter(w=>w!=='—');
  const wt=toks.map(w=>{if(/^\d/.test(w))return 6;const v=(w.match(/[аеёиоуыэюя]/gi)||[]).length;return Math.max(1,v)+(/[,:?—]$/.test(w)?.9:0)});
  const tot=wt.reduce((a,b)=>a+b,0);let acc=0;const ws=toks.map((w,i)=>{const a=s+(e-s)*acc/tot;acc+=wt[i];return{w,a,b:s+(e-s)*acc/tot}});
  let cur=[];const flush=()=>{if(!cur.length)return;CAPS.push({t:cur.map(x=>x.w).join(' '),a:cur[0].a,b:cur[cur.length-1].b});cur=[]};
  for(const w of ws){const len=cur.reduce((a,x)=>a+x.w.length+1,0)+w.w.length;if(cur.length&&(len>17||cur.length>=3))flush();cur.push(w);if(/[.,?:…]$/.test(w.w))flush()}flush()}
  for(let i=0;i<CAPS.length;i++){const n=CAPS[i+1];CAPS[i].end=n&&n.a-CAPS[i].b<.4?n.a:CAPS[i].b+.12}})();
function drawCaption(c,t){const cp=CAPS.find(x=>t>=x.a&&t<x.end);if(!cp)return;const k=t-cp.a,pop=1+Math.max(0,.14-k)*1.6,u=cp.t.toUpperCase();
  let fs=62;c.font=`900 ${fs}px Mont`;const mw=c.measureText(u).width;if(mw>640)fs=Math.floor(fs*640/mw);const red=RED.test(cp.t);
  c.save();c.translate(360,1040);c.scale(pop,pop);c.font=`900 ${fs}px Mont`;c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.miterLimit=2;
  c.shadowColor='rgba(0,0,0,.8)';c.shadowBlur=18;c.strokeStyle='#000';c.lineWidth=14;c.strokeText(u,0,0);c.shadowBlur=0;c.fillStyle=red?'#ff2a2a':'#fff';if(red){c.shadowColor='#f00';c.shadowBlur=22}c.fillText(u,0,0);c.restore()}
const NOISE=document.createElement('canvas');NOISE.width=NOISE.height=256;(function(){const n=NOISE.getContext('2d'),d=n.createImageData(256,256);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}n.putImageData(d,0,0)})();
function post(c,t,vig){c.save();c.globalCompositeOperation='overlay';c.globalAlpha=.10;const ox=Math.floor(hash(Math.floor(t*24))*256),oy=Math.floor(hash(Math.floor(t*24)+7)*256);for(let x=-ox;x<W;x+=256)for(let y=-oy;y<H;y+=256)c.drawImage(NOISE,x,y);c.restore();
  c.fillStyle=rg(c,360,640,380,1000,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,'+(vig||.55)+')']]);c.fillRect(0,0,W,H)}
window.draw=function(t){const c=ctx;let i=SC.findIndex(s=>t>=s[0]&&t<s[1]);if(i<0)i=SC.length-1;const s=SC[i];
  const run=(cc,sc,tt)=>{cc.save();cc.fillStyle='#000';cc.fillRect(0,0,W,H);try{sc[2](cc,tt-sc[0],tt)}catch(e){console.log('scene err',SC.indexOf(sc),e.message,(e.stack||'').split('\n')[1])}cc.restore()};
  const lt=t-s[0];
  if(i>0&&lt<.14){run(bA,SC[i-1],t);run(bB,s,t);c.drawImage(BUFA,0,0);c.globalAlpha=sm(lt/.14);c.drawImage(BUFB,0,0);c.globalAlpha=1}else run(c,s,t);
  post(c,t,i===0?.5:.6);drawCaption(c,t)};
