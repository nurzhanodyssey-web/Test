/* ================= part 2 ================= */
function jBoy(o){return Object.assign({skin:'#e6b896',hair:'#6a4a2a',hairStyle:'curly',hat:'cap',hatC:'#4f4438',noBadge:1,body:'#5a4430',shirt:'#d9d1bc',freckles:1,iris:'#4a6a8a',mouth:'flat'},o)}
function jBoyFace(c,lt,t,mode){
  const o=OFFc;o.save();o.clearRect(0,0,W,H);jStreet(o,t,{dolly:1,dark:.5,lamps:()=>.9});o.restore();
  c.save();c.filter='blur(14px)';c.drawImage(OFF,0,0);c.restore();c.fillStyle='rgba(8,5,4,.38)';c.fillRect(0,0,W,H);
  let look=[0,.1],mouth='flat',ma=.5,brow=-.4,blink=0,sweat=0,shk=0,eyeR=15,red=0;
  if(mode==='intro'){look=[Math.sin(lt*1.6)*.7,.2];brow=-.5;mouth='worry';blink=((lt+.5)%2.1)<.13?1:0}
  else if(mode==='laugh'){if(lt<1.3){mouth='open';ma=.55+.3*Math.sin(t*17);blink=.88;shk=Math.sin(t*34)*3;brow=.3}
    else if(lt<2.0){mouth='smile';look=[Math.sin(lt*7)*.8,.3];brow=-.2;shk=Math.sin(t*10)*1.2}else{mouth='flat';look=[Math.sin(lt*5)*.9,.4];brow=-.7;sweat=2}}
  else if(mode==='scared'){look=[Math.sin(lt*9)*.35,.1];mouth='worry';brow=-1;sweat=7;shk=Math.sin(t*44)*2.6;eyeR=19;red=sm(lt/1.5)*.28}
  c.save();cam(c,{z:1+lt*.035,cy:560});
  person(c,jBoy({x:360+shk,y:560,s:3.4,look,mouth,mouthAmt:ma,brow,blink,sweat,st:t*.6,eyeR,armL:[.2,.1],armR:[.2,.1]}));c.restore();
  if(red){c.fillStyle='rgba(150,0,0,'+red+')';c.fillRect(0,0,W,H)}
  c.fillStyle=lg(c,0,0,0,H,[[0,'rgba(0,0,0,.3)'],[.5,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.45)']]);c.fillRect(0,0,W,H)}
function jCorner(c,lt,t){c.save();cam(c,{z:1+lt*.025,cy:740,x:-lt*6});const pt=jStreet(c,t,{dolly:0,lamps:(i,tt)=>.9+.1*Math.sin(tt*9+i),dark:.4});
  const Z=1.55,sc=520/Z,s=1.3*sc/376,fp=pt(-.3,.9,Z);
  // crate + papers
  const cp=pt(.45,.9,Z+.25);c.fillStyle='#3a2616';c.fillRect(cp[0]-70,cp[1]-80,140,80);for(let i=0;i<5;i++){c.fillStyle=i%2?'#d9cfae':'#cbbf9a';c.fillRect(cp[0]-62+i,cp[1]-100-i*9,124,12)}
  const shout=Math.abs(Math.sin(t*6)),r=person(c,jBoy({x:fp[0],y:fp[1]-318*s,s,legs:1,look:[.3,-.1],mouth:'open',mouthAmt:.35+.5*shout,brow:.2,armL:[.15,.2],armR:[.9,2.7],legC:'#2c2620'}));
  const hx=fp[0]+r.hR[0]*s,hy=fp[1]-318*s+r.hR[1]*s;c.save();c.translate(hx,hy-30);c.rotate(-.12);c.fillStyle='#e4dbbd';c.fillRect(-34,-60,68,74);c.fillStyle='#222';c.fillRect(-26,-52,52,9);c.fillStyle='rgba(0,0,0,.5)';for(let i=0;i<4;i++)c.fillRect(-26,-34+i*9,i%2?36:52,4);c.restore();
  c.restore()}
function jPaper(c,x,y,w,h,rot,lines,o={}){c.save();c.translate(x,y);c.rotate(rot);if(o.k)c.scale(o.k,o.k);
  c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-w/2+9,-h/2+12,w,h);c.fillStyle=lg(c,0,-h/2,0,h/2,[[0,'#e6ddc0'],[1,'#cfc4a2']]);c.fillRect(-w/2,-h/2,w,h);
  c.fillStyle='rgba(120,100,60,.14)';for(let i=0;i<6;i++){c.beginPath();c.ellipse(-w/2+hash(i+(o.seed||0))*w,-h/2+hash(i+9)*h,18+hash(i)*30,12+hash(i+2)*20,0,0,7);c.fill()}
  txt(c,'ЛОНДОНСКИЕ ВЕСТИ',0,-h/2+34,`700 ${Math.round(w*.075)}px Play`,'#1b1612',{ls:2});c.fillStyle='#1b1612';c.fillRect(-w/2+20,-h/2+58,w-40,3);c.fillRect(-w/2+20,-h/2+64,w-40,1);
  const fs=o.fs||Math.round(w*.15);lines.forEach((L,i)=>txt(c,L,0,-h/2+110+fs*.62+i*fs*1.0,`900 ${fs}px Play`,o.red&&i===lines.length-1?'#9a0f14':'#17110d'));
  c.fillStyle='rgba(40,35,25,.55)';const y0=-h/2+120+lines.length*fs*1.0+16;for(let r=0;y0+r*14<h/2-24;r++){for(let q=0;q<3;q++){const cw=(w-60)/3-8;c.fillRect(-w/2+20+q*(cw+14),y0+r*14,cw*(.6+hash(r*3+q+(o.seed||0))*.4),5)}}
  c.restore()}
function jFogHead(c,lt,t){const fg=1+lt*.8;c.save();cam(c,{z:1+lt*.03,cy:700});jStreet(c,t,{dolly:lt*.9,lamps:(i,tt)=>.85+.1*Math.sin(tt*8+i),fog:fg,dark:.45});c.restore();
  c.fillStyle='rgba(170,185,195,'+Math.min(.45,lt*.14)+')';c.fillRect(0,0,W,H);
  const P=[[2.0,['УБИЙСТВО','В УАЙТЧЕПЕЛЕ'],-.08,200,520],[2.4,['ЕЩЁ ОДНА','ЖЕРТВА'],.07,520,760],[2.8,['ПОЛИЦИЯ','БЕССИЛЬНА'],-.05,230,980],[3.2,['ЛОНДОН','В УЖАСЕ'],.09,500,360],[3.6,['КТО ОН?'],-.1,330,640],[4.0,['ПОТРОШИТЕЛЬ'],.04,380,880]];
  let sh=0;for(const p of P){const k=lt-p[0];if(k>=0&&k<.25)sh=Math.max(sh,(1-k/.25)*9)}
  c.save();c.translate(noise1(t*40,5)*sh,noise1(t*40,6)*sh);
  P.forEach((p,i)=>{const k=lt-p[0];if(k<0)return;const e=eo(k/.14),sc=lerp(2.4,1,e),w=380,h=470;jPaper(c,p[3],p[4],w,h,p[2],p[1],{k:sc,fs:p[1].length>1?38:46,seed:i,red:i===5});if(k<.12){c.fillStyle='rgba(255,255,255,'+.4*(1-k/.12)+')';c.fillRect(0,0,W,H)}});c.restore()}
function jHeadline(c,lt,t){c.fillStyle='#0b0907';c.fillRect(0,0,W,H);glow(c,360,640,600,'#ffcc80',.25);c.save();cam(c,{z:1+lt*.06,cy:640});
  jPaper(c,360,640,600,820,-.03,['ДЖЕК-','ПОТРОШИТЕЛЬ'],{fs:74,red:1,seed:4});
  const a=eo((lt-.15)/.25);c.save();c.globalAlpha=a;c.translate(360,860);c.rotate(-.08);c.scale(1+(1-a)*.5,1+(1-a)*.5);c.strokeStyle='#b8161c';c.lineWidth=8;c.strokeRect(-210,-44,420,88);txt(c,'ПОЙМАН?  НЕТ.',0,0,'40px Russo','#b8161c');c.restore();c.restore();
  const g=lt>.1&&lt<.35?Math.sin(t*70)*5:0;c.fillStyle='rgba(120,0,0,'+.14*(.5+.5*Math.sin(t*8))+')';c.fillRect(g,0,W,H)}
function jFive(c,lt,t){
  if(lt<1.3){bricks(c,0,0,W,H,'#2a1b16','rgba(0,0,0,.5)',70,30);glow(c,120,300,420,'#ffb860',.5);glow(c,600,1000,380,'#400808',.5);
    const X=[170,260,350,440],hits=[.15,.35,.55,.75];let sh=0;[...hits,.95].forEach(h=>{const k=lt-h;if(k>=0&&k<.2)sh=Math.max(sh,(1-k/.2)*8)});c.save();c.translate(noise1(t*40,7)*sh,noise1(t*40,8)*sh);
    c.strokeStyle='#e8e2d0';c.lineCap='round';c.lineWidth=11;X.forEach((x,i)=>{const p=clamp((lt-hits[i])/.14);if(p<=0)return;c.globalAlpha=1;c.beginPath();c.moveTo(x+hash(i)*6,380);c.lineTo(x+hash(i+3)*8-4,380+p*260);c.stroke()});
    const p5=clamp((lt-.95)/.2);if(p5>0){c.beginPath();c.moveTo(120,640);c.lineTo(120+p5*390,380);c.stroke()}
    c.restore();const red=clamp((lt-.95)/.3);if(red>0){c.fillStyle='rgba(160,0,0,'+.25*red+')';c.fillRect(0,0,W,H)}}
  else{const k=lt-1.3;c.fillStyle=lg(c,0,0,0,H,[[0,'#0a0f18'],[1,'#07090d']]);c.fillRect(0,0,W,H);
    for(let r=0;r<2;r++)for(let q=0;q<3;q++){const x=70+q*205,y=260+r*330,idx=r*3+q,off=1.0+hash(idx+3)*1.4,on=k<off;c.fillStyle='#16110e';c.fillRect(x-14,y-14,188,288);c.fillStyle=on?lg(c,0,y,0,y+260,[[0,'#f6c878'],[1,'#c4833a']]):'#05070a';c.fillRect(x,y,160,260);if(on)glow(c,x+80,y+130,230,'#ffb860',.55);c.fillStyle='#1b1410';c.fillRect(x+77,y,6,260);c.fillRect(x,y+120,160,6);
      // curtain shutting
      const cl=on?0:clamp((k-off)/.35);if(cl<1&&!on){} ;if(!on){c.fillStyle='rgba(60,20,20,'+(1-clamp((k-off)/.5))+')';c.fillRect(x,y,160,260)}}
    fogBand(c,t,900,80,.3,3,'#a9b6c0');fogBand(c,t,500,100,.2,7,'#a9b6c0')}
}
function jStackNote(c,lt,t){c.save();cam(c,{z:1+lt*.04,cy:800});
  c.fillStyle=lg(c,0,0,0,H,[[0,'#586a7a'],[.5,'#8a98a4'],[1,'#222a32']]);c.fillRect(-60,-60,W+120,H+120);fogBand(c,t,300,120,.3,3,'#d0dae2');
  c.fillStyle='#1f2429';c.fillRect(-60,900,W+120,500);c.strokeStyle='rgba(255,255,255,.06)';c.lineWidth=2;for(let y=920;y<1300;y+=40){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke()}
  c.fillStyle='#4a3220';c.fillRect(160,820,400,110);c.fillStyle='#37241a';c.fillRect(160,820,400,10);
  const lift=eio((lt-1.2)/.9);
  // note under stack
  const na=eo((lt-1.5)/.5);c.save();c.translate(360,818);c.rotate(.04);c.fillStyle='#ece2c6';c.fillRect(-66,-8,132,18);c.fillStyle='rgba(255,255,255,.4)';c.fillRect(-66,-8,132,4);glow(c,0,0,140,'#ffe9b0',.5*na);c.restore();
  for(let i=0;i<7;i++){c.save();c.translate(360+lift*20,810-i*14-lift*150);c.rotate(-.02+lift*.05*(i%2?1:-1));c.fillStyle=i%2?'#d9cfae':'#cdc3a2';c.fillRect(-150,-8,300,16);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(-150,6,300,3);c.restore()}
  if(lift>0){c.save();c.translate(440+lift*20,640-lift*100);c.fillStyle='#5a4430';c.strokeStyle='#5a4430';c.lineWidth=60;c.lineCap='round';c.beginPath();c.moveTo(620,1000);c.lineTo(440,700);c.stroke();c.fillStyle='#e6b896';c.beginPath();c.ellipse(430,690,52,36,.5,0,7);c.fill();c.restore()}
  c.restore();c.fillStyle='rgba(30,40,55,.25)';c.fillRect(0,0,W,H)}
function jSheet(c,x,y,w,h,rot){c.save();c.translate(x,y);c.rotate(rot||0);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-w/2+10,-h/2+16,w,h);
  c.fillStyle=lg(c,0,-h/2,0,h/2,[[0,'#efe5c8'],[1,'#d6caa5']]);c.beginPath();for(let i=0;i<=20;i++)c.lineTo(-w/2+i*w/20,-h/2+hash(i)*5);for(let i=0;i<=24;i++)c.lineTo(w/2-hash(i+30)*4,-h/2+i*h/24);for(let i=20;i>=0;i--)c.lineTo(-w/2+i*w/20,h/2-hash(i+60)*5);for(let i=24;i>=0;i--)c.lineTo(-w/2+hash(i+90)*4,-h/2+i*h/24);c.fill();
  c.fillStyle='rgba(110,90,50,.13)';for(let i=0;i<7;i++){c.beginPath();c.ellipse(-w/2+hash(i+5)*w,-h/2+hash(i+8)*h,20+hash(i)*40,14+hash(i+2)*24,0,0,7);c.fill()}c.fillStyle='rgba(0,0,0,.08)';c.fillRect(-w/2,-h/6,w,2);c.fillRect(-w/2,h/6,w,2);c.restore()}
function jInk(c,lines,x,y,size,lh,col,prog,font){c.save();c.font=`${size}px ${font||'Marck'}`;c.textAlign='left';c.textBaseline='alphabetic';c.fillStyle=col;const total=lines.join('').length;let n=Math.floor(total*clamp(prog));let yy=y;for(const L of lines){const k=Math.min(L.length,Math.max(0,n));if(k>0)c.fillText(L.slice(0,k),x,yy);n-=L.length;yy+=lh}c.restore()}
function jTable(c,t,lamp){c.fillStyle=lg(c,0,0,0,H,[[0,'#1a110c'],[1,'#0a0605']]);c.fillRect(-60,-60,W+120,H+120);for(let i=0;i<30;i++){c.strokeStyle='rgba(0,0,0,'+(.1+hash(i)*.15)+')';c.lineWidth=2+hash(i+1)*3;c.beginPath();c.moveTo(-20,i*44+hash(i+2)*20);c.bezierCurveTo(200,i*44+10,500,i*44-10,760,i*44+hash(i+3)*20);c.stroke()}
  const fl=.85+.15*Math.sin(t*13)+.05*Math.sin(t*31);glow(c,360,560,720,'#ffb860',.5*fl*(lamp==null?1:lamp))}
function jNoBlank(c,lt,t){jTable(c,t);c.save();cam(c,{z:1+lt*.03,cy:640});
  c.save();c.translate(360,650);c.rotate(-.05);c.fillStyle='rgba(0,0,0,.5)';c.fillRect(-250,-160,520,340);c.fillStyle='#e2d6b4';c.fillRect(-260,-170,520,340);c.strokeStyle='rgba(110,90,50,.5)';c.lineWidth=3;c.beginPath();c.moveTo(-260,-170);c.lineTo(0,10);c.lineTo(260,-170);c.stroke();
  // stamp box + address lines
  c.strokeStyle='rgba(80,60,30,.55)';c.setLineDash([8,6]);c.lineWidth=3;c.strokeRect(150,-150,90,100);c.setLineDash([]);c.fillStyle='rgba(80,60,30,.35)';for(let i=0;i<3;i++)c.fillRect(-170,40+i*34,260,4);
  const a1=eo((lt-.2)/.3),a2=eo((lt-1.2)/.3);c.globalAlpha=a1;c.strokeStyle='#b8161c';c.lineWidth=7;c.beginPath();c.ellipse(195,-100,70,76,0,0,7);c.stroke();txt(c,'БЕЗ МАРКИ',195,-6,'28px Russo','#b8161c');c.globalAlpha=a2;c.beginPath();c.ellipse(-40,90,170,64,0,0,7);c.stroke();txt(c,'БЕЗ ИМЕНИ',-40,160,'28px Russo','#b8161c');c.restore();c.restore()}
function jNoteScene(c,lt,t,cfg){jTable(c,t);c.save();cam(c,{z:1+lt*.025,cy:640});jSheet(c,360,640,520,700,cfg.rot||-.03);
  jInk(c,cfg.lines,110,cfg.y||470,cfg.size||56,cfg.lh||76,cfg.col||'#1c1b30',clamp((lt-cfg.start)/cfg.dur),'Marck');c.restore()}
function jNote1(c,lt,t){jNoteScene(c,lt,t,{lines:['Спасибо, что','читаешь','обо мне.'],start:.25,dur:1.7,size:66,lh:96,y:520})}
function jNote2(c,lt,t){
  if(lt<1.7){c.fillStyle='#050506';c.fillRect(0,0,W,H);const a=eo(lt/.3);c.save();c.globalAlpha=a;txt(c,'НА СЛЕДУЮЩИЙ',360,560,'900 62px Mont','#fff',{ls:4,stroke:'#000',sw:6});txt(c,'ДЕНЬ',360,640,'900 80px Mont','#ff2a2a',{shadow:'#f00',blur:30});c.restore();return}
  const k=lt-1.7;jTable(c,t,.9);c.save();cam(c,{z:1+k*.03,cy:640});const sl=1-eio(k/.5);jSheet(c,360+sl*700,640,520,700,.03);if(sl<.01)jInk(c,['Ты слишком','любопытный','мальчик.'],110,520,66,96,'#7a0d12',clamp((k-.9)/1.8),'Marck');c.restore();
  const rp=clamp((k-.9)/1.8);if(rp>0){c.fillStyle='rgba(120,0,0,'+.18*rp+')';c.fillRect(0,0,W,H)}}
function jLampsOut(c,lt,t){c.save();cam(c,{z:1+lt*.02,cy:700});const lamps=(i,tt)=>{const tout=2.4-i*.2;if(lt<tout-.4)return .95;if(lt<tout)return hash(Math.floor(tt*24)+i)>.5?.9:.1;return 0};
  const pt=jStreet(c,t,{dolly:lt*.3,lamps,dark:.5,winOff:(idx,r)=>hash(idx*5+r)<lt/2.6,fog:1.6});
  const Z=7+lt*.3,sc=520/(Z-lt*.3),s=1.35*sc/376,fp=pt(0,.9,Z);silh(c,{x:fp[0],y:fp[1]-318*s,s,legs:1,hat:'cap',eyes:'rgba(0,0,0,0)',silc:'#030405'});c.restore();
  c.fillStyle='rgba(6,10,20,'+.45*sm(lt/2.8)+')';c.fillRect(0,0,W,H)}
function jChase(c,lt,t){c.save();const sh=2.4+lt*1.2;cam(c,{z:1,cy:700,x:noise1(t*22,1)*sh,y:noise1(t*22,2)*sh});
  const pt=jStreet(c,t,{dolly:0,lamps:(i,tt)=>i<3?(hash(Math.floor(tt*20)+i)>.7?.3:0):0,dark:.75,fog:1.8,glow:'#6a7e90'});
  const bz=lerp(9,3.2,eio(lt/3.3)),rz=lerp(18,6.8,Math.pow(lt/3.3,1.4)),bob=Math.abs(Math.sin(t*9))*.05;
  const rs=1.95*520/rz/462,rp=pt(0,.9,rz);ripperFig(c,rp[0],rp[1],rs,t,{});
  fogBand(c,t,rp[1]-200,80,.35,5,'#a9b6c0');
  const bs=1.35*(520/bz)/376,bp=pt(0,.9-bob,bz);person(c,jBoy({x:bp[0]+Math.sin(t*9)*3,y:bp[1]-318*bs,s:bs,legs:1,look:[0,.5],mouth:'open',mouthAmt:.5,brow:-1,sweat:5,st:t,armL:[.7,.5+Math.sin(t*9)*.4],armR:[.7,.5-Math.sin(t*9)*.4],legC:'#241f1a',rot:Math.sin(t*9)*.04}));
  c.restore();const beat=(lt%.42)/.42;c.fillStyle='rgba(140,0,0,'+(.18*Math.max(0,1-beat*3)+.06*lt/3.3)+')';c.fillRect(0,0,W,H);c.fillStyle=rg(c,360,640,200,820,[[0,'rgba(0,0,0,0)'],[1,'rgba(0,0,0,.65)']]);c.fillRect(0,0,W,H)}
