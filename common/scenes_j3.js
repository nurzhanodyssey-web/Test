/* ================= part 3 ================= */
function jHome(c,lt,t){const slam=lt<.5,sh=slam?(1-lt/.5)*14:0;c.save();c.translate(noise1(t*40,9)*sh,noise1(t*40,10)*sh);
  const k=eio((lt-1.9)/2.3);cam(c,{z:1+k*.8,cx:560,cy:900,x:-k*30});
  room(c,{vx:360,vy:520,bw:430,bh:480,wall:'#33221a',ceil:['#120b08','#241810'],floor:['#3c2818','#140c07'],side:['#2a1b13','#120a07'],planks:9});
  // moon window
  c.fillStyle=lg(c,0,330,0,520,[[0,'#9db8de'],[1,'#506a96']]);c.fillRect(290,320,140,200);c.strokeStyle='#1a100a';c.lineWidth=8;c.strokeRect(290,320,140,200);c.beginPath();c.moveTo(360,320);c.lineTo(360,520);c.moveTo(290,420);c.lineTo(430,420);c.stroke();
  c.save();c.globalCompositeOperation='lighter';c.fillStyle=lg(c,360,420,200,1000,[[0,'rgba(140,170,220,.28)'],[1,'rgba(140,170,220,0)']]);poly(c,[[290,520],[430,520],[330,1100],[90,1100]],c.fillStyle);c.restore();
  // bed
  c.fillStyle='#24160d';c.fillRect(-10,790,330,36);c.fillRect(-10,790,26,230);c.fillStyle='#d8cfc0';rr(c,30,820,120,50,18);c.fill();
  person(c,{x:92,y:842,s:.78,skin:'#e0b898',hair:'#4a3020',hairStyle:'side',blink:1,mouth:'flat',body:'#6a5a4a',brow:0,rot:-.2,armL:[.2,.2],armR:[.2,.2]});
  const br=Math.sin(t*1.6)*5;c.fillStyle=lg(c,0,860,0,1010,[[0,'#6a2a2a'],[1,'#2a1010']]);c.beginPath();c.moveTo(60,905);c.bezierCurveTo(120,860+br,220,880+br,330,900);c.lineTo(330,1010);c.lineTo(-10,1010);c.lineTo(-10,930);c.fill();c.strokeStyle='rgba(0,0,0,.3)';c.lineWidth=3;for(let i=0;i<4;i++){c.beginPath();c.moveTo(0,940+i*18);c.quadraticCurveTo(160,920+i*18+br,330,940+i*18);c.stroke()}
  // table + candle + letter
  c.fillStyle='#2a1a10';c.fillRect(420,960,290,20);c.fillRect(440,980,16,170);c.fillRect(670,980,16,170);
  c.save();c.translate(600,950);c.rotate(-.03);c.fillStyle='#efe5c8';c.fillRect(-70,-8,140,16);c.fillStyle='rgba(0,0,0,.35)';for(let i=0;i<3;i++)c.fillRect(-56,-5+i*0,i%2?60:100,2);c.restore();
  const fl=.85+.15*Math.sin(t*14)+.06*Math.sin(t*33);c.fillStyle='#e8dcc0';c.fillRect(496,918,16,42);c.fillStyle='#ffd070';c.beginPath();c.ellipse(504,908,6,14*fl,0,0,7);c.fill();glow(c,504,908,150,'#ffb860',.9*fl);glow(c,600,940,110,'#ffd890',.25);
  // darkness overlay around candle
  c.fillStyle=rg(c,504,910,40,820,[[0,'rgba(0,0,0,0)'],[.4,'rgba(0,0,0,.35)'],[1,'rgba(0,0,0,.82)']]);c.fillRect(-100,-100,W+200,H+200);
  // door slam
  if(lt<.5){c.fillStyle='#0a0604';c.fillRect(640,360,100,680);c.fillStyle='rgba(255,255,255,'+.7*(1-lt/.5)+')';c.fillRect(-60,-60,W+120,H+120)}
  c.restore()}
function jLetter(c,lt,t){jTable(c,t);const zoom=1+eio((lt-1.8)/.6)*.7;c.save();cam(c,{z:zoom,cx:200,cy:470});
  jSheet(c,360,640,520,700,-.03);jInk(c,['Дорогой','босс…'],110,520,70,96,'#1c1b30',clamp((lt-.2)/1.0),'Marck');
  if(lt>1.9){const pa=eo((lt-1.9)/.3),pu=.6+.4*Math.sin(t*10);c.save();c.globalAlpha=pa;c.strokeStyle='#d01820';c.lineWidth=7;c.beginPath();c.ellipse(138,495,58*pu*.2+48,58*pu*.2+48,0,0,7);c.stroke();c.restore()}c.restore();
  if(lt>2.2){const k=eo((lt-2.2)/.35);c.save();c.globalAlpha=k;c.translate(540+(1-k)*400,1010);c.rotate(.06);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-150+8,-190+10,300,380);c.fillStyle='#e4e8ee';c.fillRect(-150,-190,300,380);c.strokeStyle='rgba(60,90,160,.4)';c.lineWidth=2;for(let i=0;i<9;i++){c.beginPath();c.moveTo(-150,-150+i*38);c.lineTo(150,-150+i*38);c.stroke()}
    jInk(c,['Дорогая','мама,'],-120,-90,52,68,'#1c1b30',1,'Marck');c.strokeStyle='#d01820';c.lineWidth=6;c.beginPath();c.arc(-92,-120,40,0,7);c.stroke();c.restore()}
}
function jMine(c,lt,t){c.fillStyle='#040203';c.fillRect(0,0,W,H);const sh=Math.max(0,1-lt*3)*12;c.save();c.translate(noise1(t*40,11)*sh,noise1(t*40,12)*sh);
  c.save();c.globalAlpha=.3;jSheet(c,360,640,520,700,-.03);jInk(c,['Дорогой','босс…'],110,520,70,96,'#1c1b30',1,'Marck');c.restore();
  const a=eo(lt/.18),g=Math.sin(t*70)*8*Math.max(0,1-lt*2.5);c.font='160px Russo';c.textAlign='center';c.textBaseline='middle';c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;c.fillStyle='#ff0000';c.fillText('ТВОЙ',360-g-6,560);c.fillStyle='#00ffff';c.fillText('ТВОЙ',360+g+6,560);c.fillStyle='#ffffff';c.fillText('ТВОЙ',360,560);c.restore();
  c.save();c.globalAlpha=a;txt(c,'ПОЧЕРК',360,700,'900 80px Mont','#ff2a2a',{shadow:'#f00',blur:30,stroke:'#000',sw:8});c.restore();c.restore();
  c.fillStyle='rgba(255,255,255,'+.8*Math.max(0,1-lt*7)+')';c.fillRect(0,0,W,H)}
function jSign(c,lt,t){jTable(c,t);const pan=eio(lt/1.3)*-150;c.save();cam(c,{z:1.1,cy:640,y:pan});jSheet(c,360,640,520,700,-.03);
  jInk(c,['Дорогой босс…'],110,470,56,70,'#1c1b30',1,'Marck');c.fillStyle='rgba(28,27,48,.55)';for(let i=0;i<5;i++){c.fillRect(110,520+i*44,i%2?300:400,6)}
  const p=clamp((lt-1.4)/.9);jInk(c,['Твой Джек'],150,900,92,100,'#a00d14',p,'Marck');
  if(p>0){c.strokeStyle='#a00d14';c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(140,925);c.quadraticCurveTo(300,945+Math.sin(t*3)*0,520,920);c.stroke();
    if(p>=.9)for(let i=0;i<6;i++){const dl=clamp((lt-2.3-i*.08)/.6);c.fillStyle='#a00d14';c.fillRect(170+i*56,935,6,10+dl*60*(.5+hash(i)))}}
  c.restore();const rp=clamp((lt-1.4)/.9);c.fillStyle='rgba(120,0,0,'+.22*rp+')';c.fillRect(0,0,W,H)}
function jKnock(c,lt,t){c.fillStyle='#050304';c.fillRect(0,0,W,H);
  const kn=[1.1,1.6,2.1];let sh=0;kn.forEach(k=>{const d=lt-k;if(d>=0&&d<.35)sh=Math.max(sh,(1-d/.35)*10)});
  c.save();c.translate(Math.sin(t*60)*sh,0);
  c.fillStyle=lg(c,160,0,560,0,[[0,'#2a1a10'],[.5,'#3c2616'],[1,'#22140c']]);c.fillRect(160,180,400,860);c.strokeStyle='#120a05';c.lineWidth=6;c.strokeRect(160,180,400,860);
  for(const [x,y,w,h] of[[200,230,140,300],[380,230,140,300],[200,580,140,360],[380,580,140,360]]){c.fillStyle='rgba(0,0,0,.22)';c.fillRect(x,y,w,h);c.strokeStyle='#150b06';c.lineWidth=4;c.strokeRect(x,y,w,h)}
  c.fillStyle='#caa24a';c.beginPath();c.arc(520,620,12,0,7);c.fill();c.fillStyle='#3a3a3e';rr(c,300,200,120,34,6);c.fill();
  // light under door + feet
  const fl=.8+.2*Math.sin(t*15);c.fillStyle='rgba(255,200,120,'+.9*fl+')';c.fillRect(160,1026,400,14);glow(c,360,1034,260,'#ffb860',.5*fl);
  if(lt>.4){const a=eo((lt-.4)/.3);c.fillStyle='rgba(0,0,0,'+a+')';rr(c,260,1024,70,18,6);c.fill();rr(c,390,1024,70,18,6);c.fill()}
  c.restore();
  // dust on knock
  kn.forEach(k=>{const d=lt-k;if(d>=0&&d<1){for(let i=0;i<14;i++){c.fillStyle='rgba(200,180,150,'+.5*(1-d)+')';c.beginPath();c.arc(180+hash(i)*360+Math.sin(d*4+i)*6,190+d*(120+hash(i+3)*160),2+hash(i+5)*2,0,7);c.fill()}if(d<.1){c.fillStyle='rgba(255,40,40,'+.22*(1-d/.1)+')';c.fillRect(0,0,W,H)}}});
  glow(c,60,900,520,'#ff9a40',.35*fl);c.fillStyle=rg(c,360,600,180,780,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.78)']]);c.fillRect(0,0,W,H);
  const red=clamp((lt-.2)/2.6);c.fillStyle='rgba(130,0,0,'+.2*red+')';c.fillRect(0,0,W,H)}
function jFinale(c,lt,t){c.fillStyle='#030203';c.fillRect(0,0,W,H);
  const open=eio((lt-.15)/1.1),dark=lt>2.45?sm((lt-2.45)/.12):0;
  // beyond the door: foggy red light + the man
  c.save();c.beginPath();c.rect(160,180,400,860);c.clip();c.fillStyle=lg(c,0,180,0,1040,[[0,'#2a0c10'],[1,'#120608']]);c.fillRect(160,180,400,860);glow(c,360,700,520,'#ff2a2a',.35);fogBand(c,t,900,100,.3,4,'#b0a8a8');
  const ap=eo((lt-.45)/1.6),fs=lerp(1.45,2.35,ap),flick=hash(Math.floor(t*20))>.9;ripperFig(c,360,1330,fs,t,{paper:1,eyes:'#ffffff'});
  c.restore();
  // door leaf swinging
  const dw=400*(1-open*.93);c.fillStyle=lg(c,160,0,160+dw,0,[[0,'#3c2616'],[1,'#22140c']]);c.fillRect(160,180,dw,860);c.strokeStyle='#120a05';c.lineWidth=5;c.strokeRect(160,180,dw,860);c.strokeStyle='#150b06';c.lineWidth=3;c.strokeRect(160+dw*.12,230,dw*.76,300);c.strokeRect(160+dw*.12,580,dw*.76,360);
  c.fillStyle='#1a0e08';c.fillRect(150,170,420,14);c.fillRect(150,1040,420,10);c.fillRect(150,170,12,880);c.fillRect(558,170,12,880);
  glow(c,360,1100,500,'#ff2a2a',.15*open);
  // blackout
  if(dark>0){c.fillStyle='rgba(0,0,0,'+dark+')';c.fillRect(0,0,W,H);const ea=lt<2.75?1:Math.max(0,1-(lt-2.75)/.1);c.globalAlpha=ea;glow(c,330,520,80,'#ffffff',.95);glow(c,390,520,80,'#ffffff',.95);c.fillStyle='#fff';c.beginPath();c.ellipse(333,520,12,6,0,0,7);c.fill();c.beginPath();c.ellipse(387,520,12,6,0,0,7);c.fill();c.globalAlpha=1}
  c.fillStyle=rg(c,360,640,200,860,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.7)']]);c.fillRect(0,0,W,H)}
