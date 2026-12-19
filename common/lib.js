const W=720,H=1280;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const lerp=(a,b,t)=>a+(b-a)*t;
const sm=x=>{x=clamp(x);return x*x*(3-2*x)};
const eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)};
const ei=x=>{x=clamp(x);return x*x*x};
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const hash=i=>{let x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const noise1=(t,s=0)=>{const i=Math.floor(t),f=t-i;return lerp(hash(i+s*17.3),hash(i+1+s*17.3),sm(f))*2-1};
function hex(h){h=h.replace('#','');if(h.length===3)h=h.split('').map(x=>x+x).join('');return[parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)]}
function shade(h,a){const[r,g,b]=hex(h);const f=v=>Math.round(clamp(a<0?v*(1+a):v+(255-v)*a,0,255));return`rgb(${f(r)},${f(g)},${f(b)})`}
function rgba(h,a){const[r,g,b]=hex(h);return`rgba(${r},${g},${b},${a})`}
function mix(h1,h2,t){const a=hex(h1),b=hex(h2);return`rgb(${Math.round(lerp(a[0],b[0],t))},${Math.round(lerp(a[1],b[1],t))},${Math.round(lerp(a[2],b[2],t))})`}
function lg(c,x0,y0,x1,y1,stops){const g=c.createLinearGradient(x0,y0,x1,y1);stops.forEach(s=>g.addColorStop(s[0],s[1]));return g}
function rg(c,x,y,r0,r1,stops,x1,y1){const g=c.createRadialGradient(x,y,r0,x1===undefined?x:x1,y1===undefined?y:y1,r1);stops.forEach(s=>g.addColorStop(s[0],s[1]));return g}
function rr(c,x,y,w,h,r){r=Math.min(r,w/2,h/2);c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
function poly(c,pts,fill,stroke,lw){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=lw||1;c.stroke()}}
function glow(c,x,y,r,col,a=1){c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;c.fillStyle=rg(c,x,y,0,r,[[0,col],[1,'rgba(0,0,0,0)']]);c.fillRect(x-r,y-r,r*2,r*2);c.restore()}
function glowE(c,x,y,rx,ry,col,a=1){c.save();c.translate(x,y);c.scale(1,ry/rx);glow(c,0,0,rx,col,a);c.restore()}
function txt(c,s,x,y,font,fill,o={}){c.save();c.font=font;c.textAlign=o.align||'center';c.textBaseline=o.base||'middle';if(o.ls)c.letterSpacing=o.ls+'px';if(o.shadow){c.shadowColor=o.shadow;c.shadowBlur=o.blur||20}if(o.stroke){c.lineJoin='round';c.strokeStyle=o.stroke;c.lineWidth=o.sw||8;c.strokeText(s,x,y)}c.fillStyle=fill;c.fillText(s,x,y);c.restore()}
function cam(c,o){const{z=1,x=0,y=0,r=0,cx=W/2,cy=H/2}=o;c.translate(cx+x,cy+y);c.rotate(r);c.scale(z,z);c.translate(-cx,-cy)}
function shake(c,t,a){c.translate(noise1(t*18,1)*a,noise1(t*18,2)*a)}

/* ---------- person (origin = head centre) ---------- */
function person(c,o){
  const s=o.s||1,x=o.x,y=o.y,sil=!!o.sil;
  const skin=o.skin||'#e8b98f',skinD=shade(skin,-.25),body=o.body||'#46546e',F=(col)=>sil?(o.silc||'#06070b'):col;
  c.save();c.translate(x,y);c.scale(s,s);if(o.rot)c.rotate(o.rot);
  if(o.legs){c.fillStyle=F(o.legC||'#26262d');rr(c,-42,180,38,130,10);c.fill();rr(c,4,180,38,130,10);c.fill();c.fillStyle=F('#111');rr(c,-52,300,52,18,8);c.fill();rr(c,0,300,52,18,8);c.fill()}
  // arms behind
  const arm=(side,a1,a2,front)=>{const sx=side*70,sy=92,L1=66,L2=60;const ex=sx+side*L1*Math.sin(a1),ey=sy+L1*Math.cos(a1);const hx=ex+side*L2*Math.sin(a2),hy=ey+L2*Math.cos(a2);
    c.lineCap='round';c.lineJoin='round';c.strokeStyle=F(shade(body,-.12));c.lineWidth=36;c.beginPath();c.moveTo(sx,sy);c.lineTo(ex,ey);c.lineTo(hx,hy);c.stroke();
    c.fillStyle=F(skin);c.beginPath();c.arc(hx+side*4*Math.sin(a2),hy+4*Math.cos(a2),17,0,7);c.fill();return[hx,hy]};
  const aL=o.armL||[.12,.05],aR=o.armR||[.12,.05];
  let hL,hR;if(!o.armsFront){hL=arm(-1,aL[0],aL[1]);hR=arm(1,aR[0],aR[1])}
  // torso
  const bh=o.bodyH||132;
  c.fillStyle=F(lg(c,-80,0,80,0,[[0,shade(body,.12)],[.5,body],[1,shade(body,-.28)]]));
  c.beginPath();c.moveTo(-84,92);c.quadraticCurveTo(-82,64,-40,62);c.lineTo(40,62);c.quadraticCurveTo(82,64,84,92);c.lineTo(72,62+bh+30);c.lineTo(-72,62+bh+30);c.closePath();c.fill();
  if(!sil){
    if(o.shirt){c.fillStyle=o.shirt;poly(c,[[-26,62],[26,62],[0,130]]);if(o.tie){c.fillStyle=o.tie;poly(c,[[-7,70],[7,70],[10,150],[0,160],[-10,150]])}}
    if(o.tunic){ // stalin style closed collar + buttons
      c.fillStyle=shade(body,-.2);rr(c,-22,58,44,20,6);c.fill();c.fillStyle='#d8c27a';for(let i=0;i<4;i++){c.beginPath();c.arc(0,92+i*30,4,0,7);c.fill()}
      c.fillStyle=shade(body,-.25);rr(c,-60,104,36,32,4);c.fill();rr(c,24,104,36,32,4);c.fill();
      c.fillStyle='#c9a24a';c.beginPath();c.arc(-42,100,4,0,7);c.fill();c.beginPath();c.arc(42,100,4,0,7);c.fill()}
    if(o.scarf){c.fillStyle=o.scarf;poly(c,[[-30,60],[30,60],[36,84],[0,100],[-36,84]])}
  }
  if(o.armsFront){hL=arm(-1,aL[0],aL[1]);hR=arm(1,aR[0],aR[1])}
  // neck
  c.fillStyle=F(skinD);rr(c,-17,44,34,30,8);c.fill();
  // ears
  c.fillStyle=F(skinD);c.beginPath();c.ellipse(-52,6,10,16,0,0,7);c.fill();c.beginPath();c.ellipse(52,6,10,16,0,0,7);c.fill();
  // head
  c.fillStyle=F(rg(c,-16,-20,6,86,[[0,shade(skin,.18)],[.6,skin],[1,skinD]]));
  c.beginPath();c.ellipse(0,0,53,59,0,0,7);c.fill();
  // hair / hats
  const hc=o.hair||'#3a2a20',hs=o.hairStyle||'short';
  if(!sil||true){c.fillStyle=F(hc);
    if(hs==='short'){c.beginPath();c.ellipse(0,-20,56,46,0,Math.PI,0);c.lineTo(46,-12);c.quadraticCurveTo(30,-30,0,-26);c.quadraticCurveTo(-30,-30,-46,-12);c.closePath();c.fill()}
    else if(hs==='back'){c.beginPath();c.ellipse(0,-22,56,44,0,Math.PI,0);c.lineTo(50,-6);c.quadraticCurveTo(38,-34,0,-36);c.quadraticCurveTo(-38,-34,-50,-6);c.closePath();c.fill();c.fillStyle=F(shade(hc,.2));c.beginPath();c.ellipse(-14,-44,22,8,-.3,0,7);c.fill()}
    else if(hs==='curly'){for(let i=0;i<9;i++){const a=Math.PI+i/8*Math.PI;c.beginPath();c.arc(Math.cos(a)*48,Math.sin(a)*50-6,15,0,7);c.fill()}c.beginPath();c.ellipse(0,-30,44,22,0,0,7);c.fill()}
    else if(hs==='bald'){c.beginPath();c.ellipse(-50,-4,8,22,0,0,7);c.fill();c.beginPath();c.ellipse(50,-4,8,22,0,0,7);c.fill()}
    else if(hs==='side'){c.beginPath();c.ellipse(0,-20,56,46,0,Math.PI,0);c.lineTo(52,-8);c.quadraticCurveTo(10,-34,-30,-18);c.quadraticCurveTo(-48,-14,-54,-6);c.closePath();c.fill()}
  }
  if(o.hat==='cap'){c.fillStyle=F(o.hatC||'#3b3f33');c.beginPath();c.ellipse(0,-34,58,30,0,Math.PI,0);c.fill();c.fillRect(-58,-36,116,14);c.fillStyle=F(shade(o.hatC||'#3b3f33',-.4));c.beginPath();c.ellipse(0,-22,62,12,0,0,Math.PI);c.fill();if(!sil&&!o.noBadge){c.fillStyle='#c33';c.beginPath();c.arc(0,-40,6,0,7);c.fill()}}
  if(o.hat==='bicorne'){c.fillStyle=F('#15151a');c.beginPath();c.moveTo(-86,-26);c.quadraticCurveTo(0,-110,86,-26);c.quadraticCurveTo(0,-52,-86,-26);c.fill();c.fillStyle=F('#15151a');c.beginPath();c.ellipse(0,-44,58,26,0,Math.PI,0);c.fill();if(!sil){c.fillStyle='#d9b24a';c.fillRect(-58,-36,116,5);c.fillStyle='#c33';c.beginPath();c.arc(0,-34,7,0,7);c.fill()}}
  if(o.hat==='top'){c.fillStyle=F('#0b0b0e');c.beginPath();c.ellipse(0,-40,70,15,0,0,7);c.fill();rr(c,-38,-150,76,114,6);c.fill();if(!sil){c.fillStyle='#2a2a30';c.fillRect(-38,-64,76,12)}}
  if(o.hat==='kolpak'){c.fillStyle=F('#8b1a1a');rr(c,-44,-102,88,70,14);c.fill();c.fillStyle=F('#3a1d10');rr(c,-58,-46,116,22,10);c.fill()}
  if(o.hat==='laurel'){c.strokeStyle=F('#6f8a2e');c.lineWidth=7;c.beginPath();c.ellipse(0,-14,56,50,0,Math.PI*1.05,Math.PI*1.95);c.stroke()}
  if(o.hat==='ushanka'){c.fillStyle=F('#4a4038');c.beginPath();c.ellipse(0,-30,62,34,0,Math.PI,0);c.fill();c.fillRect(-64,-30,16,56);c.fillRect(48,-30,16,56)}
  // face
  if(sil){const ec=o.eyes||'#ff3030';glow(c,-20,-4,26,ec,.9);glow(c,20,-4,26,ec,.9);c.fillStyle=ec;c.beginPath();c.ellipse(-20,-4,8,4,0,0,7);c.fill();c.beginPath();c.ellipse(20,-4,8,4,0,0,7);c.fill();c.restore();return{hL,hR}}
  const lx=(o.look&&o.look[0])||0,ly=(o.look&&o.look[1])||0,bl=o.blink||0,er=o.eyeR||15;
  // cheeks
  c.fillStyle='rgba(230,90,80,.28)';c.beginPath();c.ellipse(-34,22,12,8,0,0,7);c.fill();c.beginPath();c.ellipse(34,22,12,8,0,0,7);c.fill();
  if(o.freckles){c.fillStyle='rgba(150,70,40,.45)';for(let i=0;i<10;i++){c.beginPath();c.arc(-40+hash(i)*20+(i%2)*60,14+hash(i+9)*16,1.8,0,7);c.fill()}}
  // eyes
  for(const sd of[-1,1]){const ex=sd*21,ey=-5;
    c.fillStyle='#fffdf6';c.beginPath();c.ellipse(ex,ey,er,er*(o.eyeH||1.05),0,0,7);c.fill();c.strokeStyle='rgba(60,30,20,.5)';c.lineWidth=2;c.stroke();
    c.fillStyle=o.iris||'#3b5f7a';c.beginPath();c.arc(ex+lx*7,ey+ly*6,er*.52,0,7);c.fill();c.fillStyle='#0b0b0f';c.beginPath();c.arc(ex+lx*7,ey+ly*6,er*.27,0,7);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(ex+lx*7-3,ey+ly*6-4,2.6,0,7);c.fill();
    if(bl>0){c.save();c.beginPath();c.ellipse(ex,ey,er+1,er*(o.eyeH||1.05)+1,0,0,7);c.clip();c.fillStyle=skin;c.fillRect(ex-er-2,ey-er*1.4,er*2+4,er*1.4+(er*2.3)*bl);c.restore();c.strokeStyle=skinD;c.lineWidth=3;c.beginPath();c.moveTo(ex-er,ey-er*1.1+bl*er*2.3);c.quadraticCurveTo(ex,ey-er*1.1+bl*er*2.3+6,ex+er,ey-er*1.1+bl*er*2.3);c.stroke()}
  }
  // brows
  const br=o.brow||0,bc=o.browC||shade(hc==='#3a2a20'?'#3a2a20':hc,-.1),bw=o.browW||7;c.strokeStyle=bc;c.lineWidth=bw;c.lineCap='round';
  for(const sd of[-1,1]){const by=-31-(o.browUp||0);c.beginPath();c.moveTo(sd*42,by-br*6);c.quadraticCurveTo(sd*26,by-8-br*2,sd*8,by+br*10);c.stroke()}
  // nose
  c.fillStyle=skinD;c.beginPath();c.ellipse(0,14,8,6,0,0,7);c.fill();
  // mustache
  if(o.must){const mc=o.must;c.fillStyle=mc;c.beginPath();c.moveTo(0,24);c.bezierCurveTo(-20,14,-52,22,-58,40);c.bezierCurveTo(-36,38,-16,44,0,36);c.bezierCurveTo(16,44,36,38,58,40);c.bezierCurveTo(52,22,20,14,0,24);c.fill();c.strokeStyle='rgba(255,255,255,.12)';c.lineWidth=1.5;for(let i=0;i<6;i++){c.beginPath();c.moveTo(-45+i*5,30);c.lineTo(-52+i*5,38);c.stroke();c.beginPath();c.moveTo(45-i*5,30);c.lineTo(52-i*5,38);c.stroke()}}
  if(o.beard){c.fillStyle=o.beard;c.beginPath();c.moveTo(-52,12);c.quadraticCurveTo(-56,110,0,128);c.quadraticCurveTo(56,110,52,12);c.quadraticCurveTo(30,40,0,36);c.quadraticCurveTo(-30,40,-52,12);c.fill()}
  // mouth
  const m=o.mouth||'flat',ma=o.mouthAmt==null?.5:o.mouthAmt,my=o.must?44:38;c.strokeStyle='#5a1d1d';c.lineWidth=4;c.lineCap='round';
  if(m==='flat'){c.beginPath();c.moveTo(-14,my);c.lineTo(14,my);c.stroke()}
  else if(m==='smile'){c.beginPath();c.moveTo(-18,my-3);c.quadraticCurveTo(0,my+14,18,my-3);c.stroke()}
  else if(m==='worry'){c.beginPath();c.moveTo(-16,my+6);c.quadraticCurveTo(0,my-6,16,my+6);c.stroke()}
  else if(m==='open'||m==='o'){c.fillStyle='#4a0f14';c.beginPath();c.ellipse(0,my+2,m==='o'?9:15,4+ma*13,0,0,7);c.fill();c.fillStyle='#d85a64';c.beginPath();c.ellipse(0,my+2+ma*8,7,ma*5+.1,0,0,7);c.fill()}
  // sweat
  if(o.sweat){for(let i=0;i<o.sweat;i++){const ph=((o.st||0)*.9+i*.37)%1;const sx=(i%2?1:-1)*(38+hash(i)*8),sy=-34+ph*80;c.fillStyle='rgba(170,220,255,.85)';c.beginPath();c.moveTo(sx,sy-9);c.quadraticCurveTo(sx+8,sy+4,sx,sy+8);c.quadraticCurveTo(sx-8,sy+4,sx,sy-9);c.fill()}}
  // pipe
  if(o.pipe){c.strokeStyle='#2a1a10';c.lineWidth=8;c.beginPath();c.moveTo(14,44);c.lineTo(46,54);c.stroke();c.fillStyle='#3a2416';rr(c,44,38,24,32,8);c.fill();if(o.ember)glow(c,56,40,30,'#ff7a2a',.8)}
  c.restore();return{hL,hR};
}
function silh(c,o){return person(c,Object.assign({},o,{sil:true}))}

/* ---------- perspective room (back wall rect + 4 planes) ---------- */
function room(c,o){const{vx,vy,bw,bh}=o,l=vx-bw/2,r=vx+bw/2,tp=vy-bh/2,bt=vy+bh/2;
  c.fillStyle=o.wall;c.fillRect(l,tp,bw,bh);
  poly(c,[[-60,-60],[W+60,-60],[r,tp],[l,tp]],lg(c,0,-60,0,tp,[[0,o.ceil[0]],[1,o.ceil[1]]]));
  poly(c,[[-60,H+60],[W+60,H+60],[r,bt],[l,bt]],lg(c,0,bt,0,H,[[0,o.floor[0]],[1,o.floor[1]]]));
  poly(c,[[-60,-60],[l,tp],[l,bt],[-60,H+60]],lg(c,-60,0,l,0,[[0,o.side[1]],[1,o.side[0]]]));
  poly(c,[[W+60,-60],[r,tp],[r,bt],[W+60,H+60]],lg(c,W+60,0,r,0,[[0,o.side[1]],[1,o.side[0]]]));
  c.strokeStyle=o.line||'rgba(0,0,0,.25)';c.lineWidth=2;
  c.beginPath();c.moveTo(l,tp);c.lineTo(-60,-60);c.moveTo(r,tp);c.lineTo(W+60,-60);c.moveTo(l,bt);c.lineTo(-60,H+60);c.moveTo(r,bt);c.lineTo(W+60,H+60);c.stroke();
  if(o.planks){c.strokeStyle=o.plankC||'rgba(0,0,0,.28)';c.lineWidth=2;c.beginPath();const n=o.planks;for(let i=-n;i<=n;i++){const xb=vx+i*bw/(n*1.0)*0.5*2/2;const xx=vx+(xb-vx)*(H-vy)/(bt-vy);c.moveTo(xb,bt);c.lineTo(xx,H+10)}c.stroke();
    c.beginPath();for(let k=1;k<9;k++){const y=bt+(H-bt)*Math.pow(k/8,1.8);c.moveTo(0,y);c.lineTo(W,y)}c.stroke()}
}
/* ---------- tiny 3D projection for corridors/halls ---------- */
function P(vx,vy,f,X,Y,Z){return[vx+X*f/Z,vy+Y*f/Z]}
function tower(c,x,by,w,h,col,o={}){ // kremlin style tower; (x,by)=centre bottom
  c.fillStyle=col;c.fillRect(x-w/2,by-h,w,h);
  const th=w*.9;c.fillRect(x-w*.62,by-h-th*.35,w*1.24,th*.35);
  // tiers
  c.fillRect(x-w*.42,by-h-th*.35-th*.6,w*.84,th*.6);
  poly(c,[[x-w*.5,by-h-th*.95],[x+w*.5,by-h-th*.95],[x+w*.12,by-h-th*.95-w*1.5],[x-w*.12,by-h-th*.95-w*1.5]],col);
  c.fillRect(x-1.5,by-h-th*.95-w*1.5-w*.6,3,w*.6);
  const sy=by-h-th*.95-w*1.5-w*.6;
  c.fillStyle=o.star||'#e22';c.beginPath();for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,r=i%2?w*.1:w*.24;c.lineTo(x+Math.cos(a)*r,sy+Math.sin(a)*r)}c.closePath();c.fill();
  if(o.starGlow)glow(c,x,sy,w*1.4,'#ff2a2a',o.starGlow);
  if(o.clock){c.fillStyle='#e8e0c0';c.beginPath();c.arc(x,by-h+w*.55,w*.3,0,7);c.fill();c.fillStyle='#222';c.fillRect(x-1,by-h+w*.55-w*.22,2,w*.24)}
  return sy;
}
function crenel(c,x0,x1,y,hh,col){c.fillStyle=col;c.fillRect(x0,y,x1-x0,hh);const n=Math.floor((x1-x0)/26);for(let i=0;i<n;i++){const xx=x0+i*26+3;c.beginPath();c.moveTo(xx,y);c.lineTo(xx,y-16);c.lineTo(xx+8,y-24);c.lineTo(xx+16,y-16);c.lineTo(xx+16,y);c.fill()}}
function dome(c,x,y,r,col){c.fillStyle=col;c.beginPath();c.moveTo(x-r,y);c.bezierCurveTo(x-r*1.5,y-r*1.1,x-r*.2,y-r*1.6,x,y-r*2.3);c.bezierCurveTo(x+r*.2,y-r*1.6,x+r*1.5,y-r*1.1,x+r,y);c.fill();c.fillRect(x-r*.6,y,r*1.2,r*.3)}
