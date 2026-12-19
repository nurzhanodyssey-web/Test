import {THREE,clamp,lerp,sm,eo,eio,hash,noise1,M,E,mesh,ctex,softTex,fogField} from './kit.js';
import {person2} from './people2.js';
export const W=720,H=1280,RW=576,RH=1024;
function base(o={}){const s=new THREE.Scene();s.background=new THREE.Color(o.bg??0x05070b);s.fog=new THREE.FogExp2(o.fogC??0x0b1018,o.fog??0.03);
  s.add(new THREE.HemisphereLight(o.sky??0x50607a,o.gnd??0x0a0808,o.hemi??.6));
  if(o.moon!==false){const d=new THREE.DirectionalLight(o.moonC??0x8aa4d8,o.moonI??1.4);d.position.set(-8,20,8);d.castShadow=!!o.shadow;if(o.shadow){d.shadow.mapSize.set(1024,1024);const c=d.shadow.camera;c.left=-14;c.right=14;c.top=14;c.bottom=-14;c.far=70}s.add(d)}
  const cam=new THREE.PerspectiveCamera(o.fov??40,W/H,.03,400);return{s,cam}}
const look=(cam,p,t)=>{cam.position.set(...p);cam.lookAt(...t)};
/* textures */
const T={};
const concrete=(rx,ry)=>{if(!T.c)T.c=ctex(512,512,(c,w,h)=>{c.fillStyle='#6e6c66';c.fillRect(0,0,w,h);for(let i=0;i<500;i++){c.fillStyle=`rgba(${hash(i)>.5?255:0},${hash(i)>.5?255:0},${hash(i)>.5?255:0},${hash(i+1)*.05})`;c.fillRect(hash(i+2)*w,hash(i+3)*h,10+hash(i+4)*60,6+hash(i+5)*30)}c.strokeStyle='rgba(0,0,0,.35)';c.lineWidth=3;for(let k=0;k<=4;k++){c.beginPath();c.moveTo(0,k*128);c.lineTo(w,k*128);c.stroke();c.beginPath();c.moveTo(k*128,0);c.lineTo(k*128,h);c.stroke()}for(let i=0;i<30;i++){const g=c.createLinearGradient(0,0,0,80);g.addColorStop(0,'rgba(40,30,20,.25)');g.addColorStop(1,'rgba(40,30,20,0)');c.fillStyle=g;c.fillRect(hash(i+9)*w,hash(i+11)*h,6,80)}});const t=T.c.clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);return t};
const wallT=()=>T.w||(T.w=ctex(512,512,(c,w,h)=>{c.fillStyle='#c8c4b0';c.fillRect(0,0,w,h);c.fillStyle='#6a8a78';c.fillRect(0,h*.6,w,h*.4);c.fillStyle='#4a6a58';c.fillRect(0,h*.6,w,6);for(let i=0;i<400;i++){c.fillStyle=`rgba(60,50,30,${hash(i)*.06})`;c.beginPath();c.arc(hash(i+1)*w,hash(i+2)*h,4+hash(i+3)*24,0,7);c.fill()}}));
const woodT=(rx,ry)=>{if(!T.wd)T.wd=ctex(512,512,(c,w,h)=>{for(let i=0;i<8;i++){c.fillStyle=`rgb(${110+hash(i)*30|0},${72+hash(i+1)*20|0},${44+hash(i+2)*14|0})`;c.fillRect(0,i*64,w,64);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(0,i*64,w,3);for(let k=0;k<20;k++){c.strokeStyle=`rgba(60,30,10,${hash(i*20+k)*.25})`;c.beginPath();c.moveTo(0,i*64+hash(k+i)*60);c.bezierCurveTo(w*.3,i*64+hash(k+3)*60,w*.6,i*64+hash(k+5)*60,w,i*64+hash(k+7)*60);c.stroke()}}});const t=T.wd.clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);return t};
/* props */
function frame(glow=1){const g=new THREE.Group();g.add(mesh(new THREE.BoxGeometry(.72,.92,.06),M(0xc9a24a,{metalness:.85,roughness:.28}),0,0,0));const inner=mesh(new THREE.PlaneGeometry(.58,.78),new THREE.MeshStandardMaterial({color:0x3a2a1a,emissive:0xffd890,emissiveIntensity:.35*glow,roughness:.5}),0,0,.035,false);g.add(inner);g.userData={inner};return g}
function apt(o={}){const B=base(Object.assign({bg:0x0a0806,fog:.02,hemi:.35,moon:false,fov:42},o));const s=B.s;
  const wm=M(0xffffff,{map:wallT(),roughness:.95});s.add(mesh(new THREE.BoxGeometry(7,3.2,.2),wm,0,1.6,-2.5));s.add(mesh(new THREE.BoxGeometry(.2,3.2,7),wm,-3,1.6,0));s.add(mesh(new THREE.BoxGeometry(.2,3.2,7),wm,3,1.6,0));
  const fl=mesh(new THREE.PlaneGeometry(7,7),M(0xffffff,{map:woodT(3,3),roughness:.6}),0,0,0,false);fl.rotation.x=-Math.PI/2;s.add(fl);s.add(mesh(new THREE.BoxGeometry(7,.1,7),M(0xb8b4a0),0,3.25,0,false));
  // window + curtains
  s.add(mesh(new THREE.PlaneGeometry(1.2,1.3),new THREE.MeshStandardMaterial({color:0x0a1420,emissive:o.winC??0x1a2a44,emissiveIntensity:o.winI??.6}),1.6,1.8,-2.39,false));
  for(const x of[.85,2.35])s.add(mesh(new THREE.BoxGeometry(.4,1.7,.06),M(o.curtain??0x6a2a2a,{roughness:.95}),x+(o.closed?(x<1.6?.35:-.35):0),1.85,-2.34));
  const frames=[];for(const x of[-.5,.5]){const f=frame();f.position.set(x-1.1,2.3,-2.36);s.add(f);frames.push(f)}
  const sp=new THREE.SpotLight(0xffe2b0,o.frameLight??10,6,.5,.6,1.3);sp.position.set(-1.1,3.1,-1);sp.target.position.set(-1.1,2.3,-2.4);s.add(sp);s.add(sp.target);
  s.add(mesh(new THREE.BoxGeometry(1.4,.32,.8),M(0x4a3020,{roughness:.6}),0,.16,0));// low table
  s.add(mesh(new THREE.BoxGeometry(.4,.28,.14),M(0x5a4a3a),2.3,2.6,-2.36));s.add(mesh(new THREE.CircleGeometry(.08,20),M(0x111111),2.3,2.6,-2.28,false));// wall speaker
  const bulb=mesh(new THREE.SphereGeometry(.07,16,12),E(0xffe0a0,o.bulb??2),0,3.0,0,false);s.add(bulb);s.add(mesh(new THREE.CylinderGeometry(.005,.005,.25,6),M(0x111111),0,3.13,0,false));
  const bl=new THREE.PointLight(0xffd8a0,o.bulb==null?9:o.bulb*4.5,10,1.4);bl.position.set(0,2.9,0);bl.castShadow=true;bl.shadow.mapSize.set(512,512);s.add(bl);
  return Object.assign(B,{frames,bulb,bl,sp})}
function panelBlock(w,h,d,seed,litP=.35){const g=new THREE.Group();g.add(mesh(new THREE.BoxGeometry(w,h,d),M(0xffffff,{map:concrete(w/4,h/4),roughness:.95}),0,h/2,0));
  const rows=Math.floor(h/2.6),cols=Math.floor(w/2.2);const wins=[];for(let r=0;r<rows;r++)for(let k=0;k<cols;k++){const lit=hash(seed*31+r*7+k)<litP;const m=new THREE.MeshStandardMaterial({color:0x10141a,emissive:lit?0xffc070:0x000000,emissiveIntensity:lit?1.2:0,roughness:.3,metalness:.2});const p=mesh(new THREE.PlaneGeometry(1.1,1.4),m,-w/2+1.1+k*(w-2.2)/Math.max(1,cols-1),1.8+r*2.6,d/2+.02,false);g.add(p);wins.push({p,m,r,k,lit})}
  g.userData={wins};return g}
function city(o={}){const B=base(Object.assign({bg:0x060a14,fogC:0x0e1626,fog:.012,sky:0x40506a,hemi:.6,moonI:1.6,fov:40},o));const s=B.s;
  const gr=mesh(new THREE.PlaneGeometry(400,400),M(0x1c1d20,{roughness:.9}),0,0,0,false);gr.rotation.x=-Math.PI/2;s.add(gr);
  const blocks=[];for(let i=0;i<16;i++){const b=panelBlock(10+hash(i)*8,14+hash(i+3)*26,8,i,o.litP??.3);b.position.set(-60+(i%8)*16,0,-30-Math.floor(i/8)*30-hash(i+5)*6);s.add(b);blocks.push(b)}
  const py=mesh(new THREE.ConeGeometry(16,90,4),M(0x5a5e66,{metalness:.5,roughness:.45}),30,45,-120);py.rotation.y=Math.PI/4;s.add(py);s.add(mesh(new THREE.ConeGeometry(4,10,4),E(0xffd890,1.5),30,92,-120,false));
  const star=mesh(new THREE.OctahedronGeometry(2),E(0xff2020,3),-30,60,-140,false);s.add(star);
  const fo=fogField(s,20,[120,80],{op:.08,y:2,h:8,z0:0,size:30});return Object.assign(B,{blocks,fo})}
function car(){const g=new THREE.Group();const paint=new THREE.MeshPhysicalMaterial({color:0x07080a,metalness:.7,roughness:.25,clearcoat:1});
  g.add(mesh(new THREE.BoxGeometry(1.9,.65,4.4),paint,0,.6,0));const cab=mesh(new THREE.BoxGeometry(1.7,.6,2.3),paint,0,1.2,-.2);g.add(cab);g.add(mesh(new THREE.BoxGeometry(1.72,.45,2.1),M(0x0a1018,{roughness:.05,metalness:.9}),0,1.22,-.2,false));
  for(const x of[-.85,.85])for(const z of[-1.4,1.4]){const w=mesh(new THREE.CylinderGeometry(.36,.36,.25,20),M(0x0a0a0a),x,.36,z);w.rotation.z=Math.PI/2;g.add(w)}
  for(const x of[-.65,.65]){g.add(mesh(new THREE.CircleGeometry(.13,16),E(0xfff4d0,4),x,.66,2.21,false));const sp=new THREE.SpotLight(0xfff0d0,40,25,.4,.5,1.2);sp.position.set(x,.66,2.25);sp.target.position.set(x,0,12);g.add(sp);g.add(sp.target)}
  for(const x of[-.75,.75])g.add(mesh(new THREE.BoxGeometry(.2,.1,.02),E(0xff1010,1.5),x,.7,-2.21,false));return g}
const officer=()=>person2({hairStyle:'short',top:0x1c2620,collar:0x1c2620,suit:1,cap:0x24302a,smile:-.4,skinHex:'#d8ae8c'});
const SHOTS=[];const S=(t0,t1,b,ov)=>SHOTS.push({t0,t1,build:b,ov});
S(0,7.0,null,'roulette');
// 1 skyline
S(7.0,10.2,()=>{const B=city();return Object.assign(B,{u(lt){B.fo.update(lt);const k=eio(lt/3.2);look(B.cam,[-14+k*10,8+k*8,70-k*14],[0,20,-70])}})},'korea');
// 2 apartment, light goes out -> candle
S(10.2,14.8,()=>{const B=apt({bulb:2,hemi:.7});const fam=[];const P=[[-.5,-.4,.3],[.5,-.5,-.3],[0,.7,3.14]];P.forEach((p,i)=>{const h=person2(i===1?{hairStyle:'bob',female:1,top:0x6a3a3a,skinHex:'#e8c0a0',blush:.25}:i===2?{hairStyle:'short',top:0x4a4a52,skinHex:'#dcb08e'}:{hairStyle:'short',top:0x3c4a3c,suit:1,badge:1,skinHex:'#e2b897'});h.position.set(p[0],-.55,p[1]);h.rotation.y=p[2];h.scale.setScalar(.95);B.s.add(h);fam.push(h)});
  const cdl=new THREE.Group();cdl.add(mesh(new THREE.CylinderGeometry(.03,.03,.16,12),M(0xeee8d8),0,.08,0));const fl=mesh(new THREE.SphereGeometry(.02,10,8),E(0xffb050,6),0,.19,0,false);fl.scale.set(1,2,1);cdl.add(fl);const cl=new THREE.PointLight(0xffa040,0,5,1.5);cl.position.set(0,.3,0);cdl.add(cl);cdl.position.set(0,.32,0);B.s.add(cdl);
  return Object.assign(B,{u(lt){const off=lt>2.3;const fk=lt>1.9&&lt<2.3?(hash(Math.floor(lt*30))>.5?1:.1):1;B.bl.intensity=off?0:9*fk;B.bulb.material.emissiveIntensity=off?0:2*fk;cl.intensity=off?7+1.2*Math.sin(lt*13):0;fl.visible=off;B.sp.intensity=off?3:10;
    fam.forEach((f,i)=>{f.userData.look(Math.sin(lt+i)*.4,off?.3:-.2);f.userData.blink(((lt+i*.7)%3)<.12?1:.1)});look(B.cam,[.3,1.6,3.6-lt*.15],[0,.9,0])}})});
// 3 portraits wiping
S(14.8,20.3,()=>{const B=apt({frameLight:5,hemi:.6});const arm=new THREE.Group();const sl=mesh(new THREE.CapsuleGeometry(.05,.5,6,12),M(0x6a3a3a),0,0,0);sl.rotation.z=Math.PI/2.3;arm.add(sl);const cloth=mesh(new THREE.BoxGeometry(.16,.1,.04),M(0xf2f0ea,{roughness:1}),-.3,.1,.03);arm.add(cloth);B.s.add(arm);
  return Object.assign(B,{u(lt){const x=-1.6+Math.sin(lt*3)*.25,y=2.35+Math.sin(lt*6)*.12;arm.position.set(x+.35,y-.1,-2.2);B.frames.forEach((f,i)=>f.userData.inner.material.emissiveIntensity=.35+.1*Math.sin(lt*2+i));const k=eio(lt/5.5);look(B.cam,[-.8+Math.sin(lt*.3)*.2,2.0,1.6-k*.5],[-1.1,2.2,-2.4])}})},'portraits');
// 4 fire, portraits rescued
S(20.3,25.0,()=>{const B=apt({bulb:0,frameLight:4,hemi:.15});const fires=[];for(let i=0;i<9;i++){const f=mesh(new THREE.ConeGeometry(.15+hash(i)*.2,.6+hash(i+1)*.8,10),new THREE.MeshBasicMaterial({color:i%2?0xff6a10:0xffb030,transparent:true,opacity:.85}),-2.6+i*.65,.3,-2.1+hash(i+2)*.4,false);B.s.add(f);fires.push(f)}
  const fl1=new THREE.PointLight(0xff6a20,25,10,1.3);fl1.position.set(0,1,-1.5);B.s.add(fl1);const fl2=new THREE.PointLight(0xff3010,15,8,1.3);fl2.position.set(-2,.6,-1);B.s.add(fl2);
  const hero=person2({hairStyle:'short',top:0x3c4a3c,suit:1,skinHex:'#e2b897'});hero.scale.setScalar(.95);B.s.add(hero);const fA=B.frames[0],fB=B.frames[1];
  const smoke=fogField(B.s,14,[6,4],{op:.18,color:0x2a2420,y:1.8,h:1.2,z0:0,size:3});
  return Object.assign(B,{u(lt){smoke.update(lt);fires.forEach((f,i)=>{f.scale.y=.8+.4*Math.abs(Math.sin(lt*9+i*2));f.material.opacity=.7+.3*Math.sin(lt*13+i)});fl1.intensity=22+8*Math.sin(lt*17);fl2.intensity=12+6*Math.sin(lt*11+1);
    const k=eio((lt-.6)/2.8);hero.position.set(lerp(-1.1,.6,k),0,lerp(-1.4,1.0,k));hero.rotation.y=Math.PI*(1-k)*.9;hero.userData.look(0,.2);hero.userData.brow(.8);
    fA.position.set(hero.position.x-.25,1.35,hero.position.z+.3);fB.position.set(hero.position.x+.25,1.35,hero.position.z+.3);fA.rotation.y=fB.rotation.y=hero.rotation.y;if(lt<.6){fA.position.set(-1.6,2.3,-2.36);fB.position.set(-.6,2.3,-2.36);fA.rotation.y=fB.rotation.y=0}
    look(B.cam,[.4+Math.sin(lt*20)*.02,1.7,3.6-lt*.2],[-.3,1.4,-1])}})},'fire');
// 5 rule: forbidden TV
S(25.0,30.4,()=>{const B=base({bg:0x050405,fog:.02,hemi:.15,moon:false,fov:34});const tv=new THREE.Group();tv.add(mesh(new THREE.BoxGeometry(1.4,1.1,.9),M(0x3a2a1a,{roughness:.5}),0,0,0));const scrT=ctex(256,192,()=>{});const scr=mesh(new THREE.PlaneGeometry(1.05,.8),new THREE.MeshBasicMaterial({map:scrT}),0,.03,.46,false);tv.add(scr);tv.position.set(0,1,0);B.s.add(tv);
  const pl=new THREE.PointLight(0x80a0ff,6,6,1.5);pl.position.set(0,1,1.2);B.s.add(pl);
  return Object.assign(B,{u(lt){const c=scrT.userData.c;const d=c.createImageData(256,192);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*200;d.data[i]=v*.8;d.data[i+1]=v*.85;d.data[i+2]=v;d.data[i+3]=255}c.putImageData(d,0,0);if(lt>2.5){c.strokeStyle='#ff1a1a';c.lineWidth=16;c.beginPath();c.arc(128,96,70,0,7);c.moveTo(78,46);c.lineTo(178,146);c.stroke()}scrT.needsUpdate=true;pl.intensity=5+3*Math.random();look(B.cam,[0,1.1,3.4-lt*.25],[0,1,0])}})},'rule');
// 6 Pak building, one window
S(30.4,33.1,()=>{const B=city({litP:.25,fog:.02});const blk=panelBlock(16,22,8,99,.2);blk.position.set(0,0,-4);B.s.add(blk);const w=blk.userData.wins.find(x=>x.r===3&&x.k===3);
  return Object.assign(B,{blk,u(lt){B.fo.update(lt);w.m.emissive.set(0xffc070);w.m.emissiveIntensity=1.6+.4*Math.sin(lt*6);look(B.cam,[2,3,22-lt*1.2],[0,9.6,-4])}})},'pak');
// 7 blue light in their window
S(33.1,36.8,()=>{const B=city({litP:.15,fog:.02});const blk=panelBlock(16,22,8,99,.1);blk.position.set(0,0,-4);B.s.add(blk);const w=blk.userData.wins.find(x=>x.r===3&&x.k===3);const pl=new THREE.PointLight(0x5080ff,8,6,1.5);pl.position.set(w.p.position.x,w.p.position.y,0);B.s.add(pl);
  return Object.assign(B,{u(lt){B.fo.update(lt);const f=.6+.6*Math.abs(Math.sin(lt*7))*(hash(Math.floor(lt*8))>.3?1:.3);w.m.emissive.set(0x6090ff);w.m.emissiveIntensity=lt>.8?1.4*f:0;pl.intensity=lt>.8?8*f:0;const k=eio(lt/3.6);look(B.cam,[w.p.position.x+1,w.p.position.y-1.5,16-k*6],[w.p.position.x,w.p.position.y,-4])}})});
// 8 black car at dawn
S(36.8,39.6,()=>{const B=city({bg:0x4a5468,fogC:0x6a7484,fog:.02,sky:0x8a94a8,hemi:1.0,moonC:0xc0c8d8,litP:.05});const blk=panelBlock(16,22,8,99,.05);blk.position.set(0,0,-4);B.s.add(blk);const c=car();c.position.set(2,0,4);c.rotation.y=-Math.PI/2+.3;B.s.add(c);B.s.add(mesh(new THREE.BoxGeometry(2.4,2.6,.3),M(0x1a1612),0,1.3,.1));
  return Object.assign(B,{u(lt){B.fo.update(lt);look(B.cam,[-3+lt*.6,1.2,12-lt*.6],[2,.8,4])}})},'car');
// 9 family taken
S(39.6,44.9,()=>{const B=city({bg:0x4a5468,fogC:0x6a7484,fog:.02,sky:0x8a94a8,hemi:1.0,moonC:0xc0c8d8,litP:.05,shadow:true});const blk=panelBlock(16,22,8,99,.05);blk.position.set(0,0,-4);B.s.add(blk);const c=car();c.position.set(3.5,0,5);c.rotation.y=-Math.PI/2;B.s.add(c);
  const fam=[{hairStyle:'bun',female:1,grey:1,top:0x5a5a7a,s:.92},{hairStyle:'short',top:0x3c4a3c,suit:1,s:1},{hairStyle:'bob',female:1,top:0x6a3a3a,s:.97},{hairStyle:'short',top:0x4a5a8a,s:.7},{hairStyle:'bob',female:1,top:0xc07a3a,s:.62}].map((o,i)=>{const p=person2(Object.assign({skinHex:'#e2b897'},o));p.scale.setScalar(o.s);B.s.add(p);return p});
  const offs=[officer(),officer()];offs.forEach(o=>B.s.add(o));
  return Object.assign(B,{u(lt){B.fo.update(lt);fam.forEach((p,i)=>{const z=lerp(.4,5,clamp((lt-i*.3)/4.5));p.position.set(-1.2+i*.62+z*.35,0,z-i*.15);p.rotation.y=Math.PI/2+.5;p.userData.look(.6,.4);p.userData.brow(.9);p.position.y=Math.abs(Math.sin(lt*5+i))*.02});
    offs[0].position.set(-2.2+lt*.8,0,1.2+lt*.7);offs[0].rotation.y=Math.PI/2+.5;offs[1].position.set(2.6,0,3.2);offs[1].rotation.y=-Math.PI/2.2;look(B.cam,[-6,7,14],[0,1,2.5])}})},'taken');
// 10 empty apartment, photo on floor
S(44.9,49.7,()=>{const B=apt({bulb:1.2,frameLight:5});const ph=ctex(256,200,(c,w,h)=>{c.fillStyle='#e8e2d0';c.fillRect(0,0,w,h);c.fillStyle='#8a8070';c.fillRect(14,14,w-28,h-28);for(let i=0;i<5;i++){c.fillStyle='#3a3028';c.beginPath();c.arc(50+i*40,90,14-((i>2)?4:0),0,7);c.fill();c.fillRect(38+i*40,104,24,60)}c.strokeStyle='#1a1410';c.lineWidth=6;for(let i=0;i<5;i++){c.beginPath();c.moveTo(36+i*40,76);c.lineTo(64+i*40,104);c.stroke()}});
  const photo=mesh(new THREE.BoxGeometry(.4,.02,.32),M(0xffffff,{map:ph,roughness:.6}),.2,.02,1.0,false);photo.rotation.y=.3;B.s.add(photo);for(let i=0;i<3;i++)B.s.add(mesh(new THREE.BoxGeometry(.6,.45,.5),M(0x8a6a44,{roughness:.95}),-1.8+i*.7,.23,.8+hash(i)*.6));
  return Object.assign(B,{u(lt){const k=eio(lt/4.8);look(B.cam,[.6,1.6-k*.9,2.4-k*.9],[.2,0,1.0])}})});
// 11 neighbour at the door with USB
const USB=()=>{const g=new THREE.Group();g.add(mesh(new THREE.BoxGeometry(.05,.015,.12),M(0x1a1a1e,{roughness:.3}),0,0,0,false));g.add(mesh(new THREE.BoxGeometry(.035,.01,.035),M(0xc0c4c8,{metalness:1,roughness:.2}),0,0,.075,false));g.add(mesh(new THREE.BoxGeometry(.008,.004,.008),E(0x40a0ff,4),.012,.01,-.03,false));return g};
S(49.7,54.2,()=>{const B=base({bg:0x050403,fog:.02,hemi:.25,moon:false,fov:36});const wm=M(0xffffff,{map:wallT(),roughness:.95});B.s.add(mesh(new THREE.BoxGeometry(1.6,3,.2),wm,-1.3,1.5,-.1));B.s.add(mesh(new THREE.BoxGeometry(1.6,3,.2),wm,1.3,1.5,-.1));B.s.add(mesh(new THREE.BoxGeometry(1,.9,.2),wm,0,2.55,-.1));B.s.add(mesh(new THREE.BoxGeometry(4,3,.2),M(0x2a2620),0,1.5,-2.2));const cl=new THREE.PointLight(0xffd090,8,6,1.4);cl.position.set(0,2.0,-1.6);B.s.add(cl);const fr=new THREE.PointLight(0xffe0c0,3,4,1.5);fr.position.set(.4,1.8,1.2);B.s.add(fr);
  const n=person2({hairStyle:'short',top:0x2a3450,skinHex:'#dcb08e',smile:.15});n.position.set(0,0,-.45);B.s.add(n);const gl=new THREE.Group();n.userData.head.add(gl);for(const s of[-1,1]){const r=new THREE.Mesh(new THREE.TorusGeometry(.04,.004,8,24),M(0x111111,{metalness:.6}));r.position.set(s*.072,.035,.235);gl.add(r)}
  const u=USB();B.s.add(u);const pl=new THREE.PointLight(0x4080ff,1,1.5,1.5);B.s.add(pl);
  return Object.assign(B,{u(lt){n.userData.look(Math.sin(lt*2)*.6,0);n.userData.blink(((lt+.3)%2.2)<.12?1:.1);n.userData.arms[1].a.rotation.x=-1.1;n.userData.arms[1].a.rotation.z=.2;const hp=new THREE.Vector3(0,0,0);u.position.set(.14,1.2,-.25);u.rotation.x=-.4;pl.position.set(.14,1.25,0);const k=eio(lt/4.4);look(B.cam,[.1,1.62,2.4-k*.9],[0,1.5,-.6])}})},'usb');
// 12 USB close-up in palm
S(54.2,57.5,()=>{const B=base({bg:0x040303,fog:.02,hemi:.2,moon:false,fov:30});const palm=mesh(new THREE.SphereGeometry(.12,24,16),M(0xb08a6a,{roughness:.6}),0,0,0);palm.scale.set(1,.35,1.3);B.s.add(palm);const u=USB();u.position.set(0,.05,0);u.rotation.y=.4;u.scale.setScalar(1.4);B.s.add(u);
  const sp=new THREE.SpotLight(0xffe0c0,2.5,4,.5,.6,1.3);sp.position.set(.4,1.2,.6);sp.target.position.set(0,0,0);B.s.add(sp);B.s.add(sp.target);const pl=new THREE.PointLight(0x4080ff,.08,.6,2);pl.position.set(0,.12,0);B.s.add(pl);
  return Object.assign(B,{u(lt){pl.intensity=.05+.06*Math.abs(Math.sin(lt*4));look(B.cam,[.15,.45-lt*.03,.45-lt*.03],[0,.04,0])}})},'whisper');
// 13 watching laptop under blanket
S(57.5,63.1,()=>{const B=apt({bulb:0,frameLight:1.5,hemi:.08,closed:true,winI:.05});const lap=new THREE.Group();lap.add(mesh(new THREE.BoxGeometry(.5,.03,.35),M(0x2a2a30,{metalness:.6}),0,0,0));const scrT=ctex(256,160,()=>{});const sc=mesh(new THREE.PlaneGeometry(.48,.3),new THREE.MeshBasicMaterial({map:scrT}),0,.17,-.17,false);sc.rotation.x=-.2;lap.add(sc);lap.position.set(0,.34,.1);B.s.add(lap);
  const viewer=person2({hairStyle:'short',top:0x3c4a3c,skinHex:'#e2b897'});viewer.position.set(0,-.55,.9);viewer.rotation.y=Math.PI;viewer.scale.setScalar(.95);B.s.add(viewer);
  const blanket=mesh(new THREE.SphereGeometry(.55,24,16,0,Math.PI*2,0,Math.PI*.6),M(0x5a4a6a,{roughness:1}),0,.55,.95);blanket.scale.set(1.1,1.3,1);B.s.add(blanket);
  const pl=new THREE.PointLight(0x5a8aff,.3,3,2);pl.position.set(0,.6,.3);B.s.add(pl);
  return Object.assign(B,{u(lt){const c=scrT.userData.c;const ph=Math.floor(lt*1.5);c.fillStyle=['#e8a0b0','#a0c8e8','#f0d090','#c0a0e0'][ph%4];c.fillRect(0,0,256,160);c.fillStyle='rgba(0,0,0,.4)';c.beginPath();c.arc(90+Math.sin(lt)*10,90,30,0,7);c.fill();c.beginPath();c.arc(170,92,28,0,7);c.fill();scrT.needsUpdate=true;pl.intensity=.3+.1*Math.sin(lt*5);
    viewer.userData.look(0,.3);viewer.userData.talk(lt>3.1&&lt<3.7?.5:0);look(B.cam,[.5,1.1,-.9],[0,.75,.7])}})},'laugh');
// 14 hide USB under floorboard
function floor(){const B=base({bg:0x040302,fog:.02,hemi:.15,moon:true,moonC:0x6a80b0,moonI:.6,fov:34});const pls=[];for(let i=-4;i<=4;i++){const p=mesh(new THREE.BoxGeometry(.3,.05,3),M(0xffffff,{map:woodT(.3,2),roughness:.6}),i*.31,0,0);B.s.add(p);pls.push(p)}
  const hole=mesh(new THREE.BoxGeometry(.28,.2,.8),M(0x050403),0,-.12,0);B.s.add(hole);const tp=new THREE.PointLight(0xffd8a0,3,3,1.5);tp.position.set(.4,.9,.6);B.s.add(tp);const plank=pls[4];return Object.assign(B,{plank,tp})}
S(63.1,65.9,()=>{const B=floor();const u=USB();u.scale.setScalar(1.5);B.s.add(u);const hand=mesh(new THREE.SphereGeometry(.07,16,12),M(0xe2b897),0,0,0);hand.scale.set(1,.5,1.4);B.s.add(hand);
  return Object.assign(B,{u(lt){const k=clamp(lt/.8);B.plank.position.set(0,.05+.25*(1-clamp((lt-2.1)/.5)),0);B.plank.rotation.z=.6*(1-clamp((lt-2.1)/.5));const d=eo(clamp((lt-.5)/1.2));u.position.set(0,lerp(.4,-.05,d),.1);hand.position.set(0,lerp(.44,.0,d)+.04,.18);hand.visible=lt<2.0;u.visible=lt<2.3;look(B.cam,[.5,1.1,1.0],[0,0,0])}})},'hide');
// 15 3 a.m. headlights sweep the ceiling
S(65.9,69.3,()=>{const B=apt({bulb:0,frameLight:.5,hemi:.05,winI:.02});const sp=new THREE.SpotLight(0xfff0d0,40,12,.25,.4,1.2);B.s.add(sp);B.s.add(sp.target);
  return Object.assign(B,{u(lt){const x=lerp(-3,3,clamp((lt-.6)/2.4));sp.position.set(1.6,1.8,-2.3);sp.target.position.set(x,3.25,1);sp.intensity=lt>.6&&lt<3.1?40:0;look(B.cam,[0,1.0,2.6],[0,3.0,-.5])}})},'three');
// 16 stairwell boots
S(69.3,70.8,()=>{const B=base({bg:0x030304,fog:.04,hemi:.08,moon:false,fov:40});for(let i=0;i<10;i++)B.s.add(mesh(new THREE.BoxGeometry(2,.18,.32),M(0x4a4844,{roughness:.9}),0,i*.18,-i*.32));B.s.add(mesh(new THREE.BoxGeometry(.1,3,5),M(0xffffff,{map:wallT()}),-1.05,1.5,-1.5));
  const offs=[officer(),officer()];offs.forEach((o,i)=>{o.position.set(-.4+i*.7,0,0);o.rotation.y=Math.PI;B.s.add(o)});const fl=new THREE.SpotLight(0xfff4e0,30,10,.25,.5,1.3);B.s.add(fl);B.s.add(fl.target);const amb=new THREE.PointLight(0x8090b0,4,8,1.4);amb.position.set(.8,2.5,1.5);B.s.add(amb);
  return Object.assign(B,{u(lt){offs.forEach((o,i)=>{const st=Math.floor(lt*3+i*.5);o.position.y=Math.min(9,st)*.18;o.position.z=-Math.min(9,st)*.32+1.6})
    ;fl.position.set(.2,1.6+offs[0].position.y,offs[0].position.z-.3);fl.target.position.set(Math.sin(lt*4)*.8,offs[0].position.y+1.5,offs[0].position.z-4);look(B.cam,[.5,.35,3.2],[0,.8,0])}})},'stairs');
// 17 peephole: they pass, knock at neighbour's
S(70.8,74.0,()=>{const B=base({bg:0x040404,fog:.03,hemi:.15,moon:false,fov:70});const wm=M(0xffffff,{map:wallT(),roughness:.95});B.s.add(mesh(new THREE.BoxGeometry(10,3,.2),wm,0,1.5,-2.2));const d2=mesh(new THREE.BoxGeometry(1,2.1,.1),M(0x3a2414),2.2,1.05,-2.1);B.s.add(d2);
  const lt0=new THREE.PointLight(0xffe0b0,5,8,1.4);lt0.position.set(0,2.6,-1);B.s.add(lt0);const offs=[officer(),officer()];offs.forEach(o=>B.s.add(o));
  return Object.assign(B,{u(lt){offs.forEach((o,i)=>{const x=lerp(-3.5,1.6+i*.5,clamp((lt-i*.2)/1.8));o.position.set(x,0,-1.0);o.rotation.y=lt<1.9?Math.PI/2:Math.PI*.9});const kn=[2.3,2.6,2.9].some(k=>lt>k&&lt<k+.08);d2.position.x=2.2+(kn?.02:0);offs[0].userData.arms[1].a.rotation.x=lt>2.2?-1.4+(kn?.2:0):0;look(B.cam,[0,1.6,1.2],[0,1.4,-2])}})},'peephole');
// 18 neighbour's flat empty, morning
S(74.0,76.3,()=>{const B=apt({bulb:0,frameLight:3,hemi:.9,winI:2.5,winC:0xc8d0e0,sky:0xc8d0e0});return Object.assign(B,{u(lt){look(B.cam,[.5,1.6,3.2-lt*.4],[0,1.2,-2])}})});
// 19 lifting the floorboard
S(76.3,78.3,()=>{const B=floor();return Object.assign(B,{u(lt){const k=eo(clamp(lt/1.4));B.plank.position.set(0,.05+.25*k,0);B.plank.rotation.z=.6*k;look(B.cam,[.45,1.0,.9-lt*.1],[0,0,0])}})});
// 20 the hiding place is empty
S(78.3,80.5,()=>{const B=floor();B.plank.position.set(0,.3,0);B.plank.rotation.z=.6;const red=new THREE.PointLight(0xff1010,0,3,1.5);red.position.set(0,.6,.4);B.s.add(red);return Object.assign(B,{u(lt){red.intensity=lt>.6?4:0;look(B.cam,[.1,.75-lt*.15,.35-lt*.08],[0,-.12,0])}})},'empty');
export {SHOTS};
