// Серия 5: Иван Грозный. Время планов — в секундах готовой озвучки (voice_fast.mp3), SPEED=1.
import {THREE,clamp,lerp,sm,eo,eio,hash,M,E,mesh,ctex,envFor,sky,dayLights,logTex,plankTex,mudTex,snowTex,glow,fog,izba,fence,gate,church,belfry,stall,barrel,broom,dogHead,candle,horse} from './kit_r.js';
import {toonChar,clothTex} from './toon.js';
import {buildRoulette,CAST} from './roulette3d.js';
export const W=720,H=1280,RW=576,RH=1024;
let REN=null;export const setRenderer=r=>{REN=r};

/* ---------- персонажи ---------- */
export const you=()=>toonChar({skin:'#f3cba4',shirtTex:clothTex('#cfc2a4'),collar:'#cfc2a4',pants:'#4a4c58',shoes:'#3a2616',hair:'short',hairCol:'#d4a85a',belt:'#a8241c',
 face:{eyeR:33,lid:.18,brow:-.12,browCol:'#a07838',smile:0,mouthW:13,freckles:true}});
export const foma=()=>toonChar({skin:'#ecb48a',bulk:1.28,shirtTex:clothTex('#b8a888'),collar:'#b8a888',pants:'#3a3630',shoes:'#2a1a10',hair:'short',hairCol:'#a2481c',sleeves:'short',apron:'#4e321e',
 beard:{col:'#a2481c',type:'big'},face:{eyeR:29,lid:.3,brow:.05,browCol:'#8a3a14',browThick:1.3,mustache:'#a2481c',stubble:false,mouthW:12}});
export const ivan=()=>toonChar({skin:'#e4bf98',bulk:.92,shirt:'#141218',robe:'#141218',collar:'#141218',hat:'skufia',hair:'short',hairCol:'#2a1a12',beard:{col:'#3a2418',type:'pointed'},
 face:{eyeR:30,lid:.5,brow:.38,browCol:'#2a1a10',browThick:1.25,iris:'#140a04',wrinkles:true,mustache:'#3a2418',mouthW:11,smile:-.2}});
export const opr=(i=0)=>toonChar({skin:['#e8c09a','#dcb08a','#e2b896'][i%3],shirt:'#121214',robe:'#121214',trim:'#2e2e34',buttons:'#8a8a90',collar:'#121214',hat:'fur',hatCol:'#16121a',furCol:'#4a423c',
 beard:{col:['#1e1612','#2a1c12','#141010'][i%3],type:i%2?'pointed':'full'},face:{eyeR:27,lid:.52,brow:.42,browCol:'#120c08',browThick:1.3,iris:'#0a0604',mustache:'#1e1612',mouthW:11,smile:-.3}});
const CROWD=[['#8a6a4a','#c8b898',0],['#5a6a7a','#d8c8a8',1],['#7a4a3a','#e0d0b0',2],['#6a6a5a','#cdb896',3],['#4a5a4a','#e4d4b4',4],['#8a7a5a','#d0c0a0',5]];
export const peasant=(i=0)=>{const [kaf,sh]=CROWD[i%6];const beard=i%3!==1;return toonChar({skin:['#f0c8a0','#e8b890','#f4d0aa'][i%3],shirtTex:clothTex(sh),collar:sh,robe:i%2?kaf:null,pants:'#4a443c',shoes:'#3a2a1a',hair:'short',hairCol:['#6a4a2a','#b88a4a','#3a2a1a','#8a8a80'][i%4],
 hat:i%2?'kolpak':null,hatCol:['#6a4a2a','#4a3a2a','#7a3020'][i%3],belt:i%2?null:'#7a2a1a',beard:beard?{col:['#6a4a2a','#3a2a1a','#8a8a80'][i%3],type:i%4===0?'big':'full'}:null,
 face:{eyeR:28+hash(i)*5,lid:.2+hash(i+1)*.2,brow:-.15+hash(i+2)*.2,browCol:'#4a3020',mustache:beard?['#6a4a2a','#3a2a1a','#8a8a80'][i%3]:null,mouthW:11,freckles:i%4===2}})};

/* ---------- базовые сцены ---------- */
function base(o={}){const s=new THREE.Scene();s.environment=envFor(REN);s.environmentIntensity=(o.env??.4)*.6;if(o.fog)s.fog=new THREE.Fog(o.fog[0],o.fog[1],o.fog[2]);
 const cam=new THREE.PerspectiveCamera(o.fov||42,RW/RH,.05,200);return{s,cam}}
// улица вдоль оси z; избы по обе стороны, фасадами к дороге
function street(s,o={}){const len=o.len||70;
 const mud=mesh(new THREE.PlaneGeometry(14,len),M('#ffffff',{map:mudTex(3,len/5),roughness:o.snow?.9:.55,metalness:0}),0,0,-len/2+10,false);mud.rotation.x=-Math.PI/2;if(o.snow)mud.material=M('#ffffff',{map:snowTex(3,len/5),roughness:.95});s.add(mud);
 const side=mesh(new THREE.PlaneGeometry(60,len),M(o.snow?'#dfe6ee':'#4c5a34',{roughness:1}),0,-.02,-len/2+10,false);side.rotation.x=-Math.PI/2;s.add(side);
 if(!o.snow){// лужи
  for(let i=0;i<9;i++){const p=mesh(new THREE.CircleGeometry(.6+hash(i)*1.1,24),M('#20242c',{roughness:.05,metalness:.6}),(hash(i+1)-.5)*4,.01,8-hash(i+2)*50,false);p.rotation.x=-Math.PI/2;p.scale.y=.6;s.add(p)}
  // деревянный тротуар
  const walk=mesh(new THREE.BoxGeometry(1.4,.08,len),M('#ffffff',{map:plankTex(1,len/1.2,[96,72,50]),roughness:.8}),-3.6,.04,-len/2+10);s.add(walk)}
 const houses=[];for(let k=0;k<(o.n||6);k++)for(const sd of[-1,1]){const z=6-k*8.5+(sd>0?3.5:0);const hz=izba({w:4+hash(k*3+sd)*.8,d:4.6,tone:.85+hash(k+sd*7)*.3,lit:o.lit?(hash(k*5+sd)>.4?1.6:0):0,shutterCol:['#3d5a6e','#6e3d3d','#4e6a3e'][k%3]});
  hz.position.set(sd*7.2,0,z);hz.rotation.y=-sd*Math.PI/2;s.add(hz);houses.push(hz);
  const fz=fence(3.2,{h:2});fz.position.set(sd*5.4,0,z+2.6);fz.rotation.y=-sd*Math.PI/2;s.add(fz)}
 const ch=church();ch.position.set(1.5,0,-len+14);ch.scale.setScalar(1.3);s.add(ch);
 return{houses,church:ch}}

/* ---------- планы ---------- */
export const SHOTS=[];const S=(t0,t1,build,ov)=>SHOTS.push({t0,t1,build,ov});
S(0,6.5,()=>buildRoulette({cast:CAST,seq:['stalin','napoleon','dracula','caligula','sil','stalin','napoleon','dracula','caligula','sil','stalin','napoleon','dracula','ivan'],env:envFor(REN),RW,RH,spin:4.2}),'roulette');

// 1. Москва, общий план с подъёмом, колокол
S(6.5,9.3,()=>{const{s,cam}=base({fog:['#c9cfd6',28,90]});sky(s,'#8fa4bc','#d6dde4','#e8e4da');dayLights(s,{pos:[10,14,8],si:2.4});street(s,{n:6});
 const bf=belfry();bf.position.set(-9,0,-30);s.add(bf);fog(s,'#e8ecf0',20,60,1.5,.15);const ppl=[peasant(0),peasant(1),peasant(2)];ppl.forEach((p,i)=>{p.root.position.set(-1.5+i*1.4,0,-4-i*3);p.root.rotation.y=i%2?Math.PI:0;s.add(p.root)});
 return{s,cam,u(lt){const k=eio(lt/2.8);cam.position.set(2.6-k*1.2,1.6+k*4.2,10-k*2);cam.lookAt(0,2.2+k*1.5,-26);bf.userData.bell.rotation.z=Math.sin(lt*3)*.35;ppl.forEach((p,i)=>{p.live(lt,0,i);p.root.position.z+=(i%2?.012:-.012);const w=Math.sin(lt*7+i)*.4;p.legs[0].rotation.x=w;p.legs[1].rotation.x=-w})}}},'moscow');

// 2. Грязь, бочки, люди идут; низкая камера
S(9.3,12.9,()=>{const{s,cam}=base({fog:['#c9cfd6',22,80]});sky(s,'#8fa4bc','#d6dde4','#e8e4da');dayLights(s,{pos:[-8,12,6]});street(s,{n:5});
 for(let i=0;i<4;i++){const b=barrel();b.position.set(-4.4+hash(i)*.4,0,2-i*1.1);s.add(b)}const bf=belfry();bf.position.set(4,0,-26);s.add(bf);
 const ppl=[peasant(3),peasant(4),peasant(5)];ppl.forEach((p,i)=>{p.root.position.set(-1+i*1.3,0,-1-i*2.5);p.root.rotation.y=Math.PI*.95;s.add(p.root)});
 return{s,cam,u(lt){cam.position.set(1.8-lt*.25,.55+lt*.05,6-lt*.9);cam.lookAt(-.4,1.4,-8);bf.userData.bell.rotation.z=Math.sin(lt*3+1)*.35;ppl.forEach((p,i)=>{p.live(lt,0,i+3);p.root.position.z-=.015;const w=Math.sin(lt*7+i*2)*.45;p.legs[0].rotation.x=w;p.legs[1].rotation.x=-w;p.arms[0].sh.rotation.x=-w*.5;p.arms[1].sh.rotation.x=w*.5})}}},'mud');

// 3. Ты — торговец у лавки
S(12.9,15.95,()=>{const{s,cam}=base({fog:['#c9cfd6',22,80]});sky(s,'#8fa4bc','#d6dde4','#e8e4da');dayLights(s,{pos:[6,12,10]});street(s,{n:4});
 const st=stall();st.position.set(-1.6,0,1);st.rotation.y=.35;s.add(st);const y=you();y.root.position.set(-1.85,0,.35);y.root.rotation.y=.35;s.add(y.root);y.arms[1].sh.rotation.set(-.9,0,.3);y.arms[1].el.rotation.x=-.8;
 return{s,cam,u(lt){y.live(lt,0,1);y.setFace({smile:.25});cam.position.set(.6+lt*.15,1.55,4.2-lt*.35);cam.lookAt(-1.6,1.3,.4);y.arms[1].hand.rotation.z=Math.sin(lt*6)*.3}}},'shop');

// 3b. Вечер: запираешь ворота
S(15.95,17.9,()=>{const{s,cam}=base({fog:['#3a3046',10,50],env:.2});sky(s,'#1c2240','#6a4a5a','#c07850');dayLights(s,{pos:[-12,4,-8],sun:'#ff9a60',si:1.6,sky:'#6a6a9a',ground:'#2a1a14',hi:.6});street(s,{n:4,lit:true});
 const gt=gate();gt.position.set(0,0,0);s.add(gt);const fz=fence(6,{h:2.4});fz.position.set(1.6,0,0);s.add(fz);const fz2=fence(6,{h:2.4});fz2.position.set(-7.6,0,0);s.add(fz2);
 const y=you();y.root.position.set(.3,0,-.9);y.root.rotation.y=Math.PI;s.add(y.root);y.armsFront(-1.3,-.3);
 return{s,cam,u(lt){const k=eo(lt/1.4);gt.userData.leaves[0].rotation.y=lerp(-1.3,0,k);gt.userData.leaves[1].rotation.y=lerp(1.3,.0,clamp(k*1.2));y.live(lt,0,2);y.root.position.z=-.9+k*.3;
  cam.position.set(-1.6+lt*.3,1.7,-4.8+lt*.2);cam.lookAt(0,1.4,0)}}},'dusk');

// 4. Царь в палате
S(17.9,23.3,()=>{const{s,cam}=base({env:.12,fov:38});s.background=new THREE.Color('#0a0605');
 const fl=mesh(new THREE.PlaneGeometry(12,12),M('#ffffff',{map:plankTex(6,6,[70,44,28]),roughness:.6}),0,0,0,false);fl.rotation.x=-Math.PI/2;s.add(fl);
 const wm=M('#ffffff',{map:ctex(512,512,(c,w,h)=>{c.fillStyle='#4a1e14';c.fillRect(0,0,w,h);for(let y=0;y<h;y+=64)for(let x=0;x<w;x+=64){c.strokeStyle='rgba(200,150,60,.35)';c.lineWidth=3;c.beginPath();c.moveTo(x+32,y+6);c.bezierCurveTo(x+60,y+20,x+60,y+44,x+32,y+58);c.bezierCurveTo(x+4,y+44,x+4,y+20,x+32,y+6);c.stroke();c.fillStyle='rgba(200,150,60,.3)';c.beginPath();c.arc(x+32,y+32,5,0,7);c.fill()}},[4,2]),roughness:.85});
 const back=mesh(new THREE.PlaneGeometry(12,6),wm,0,3,-3,false);s.add(back);const side=mesh(new THREE.PlaneGeometry(12,6),wm,-3.5,3,0,false);side.rotation.y=Math.PI/2;s.add(side);
 // свод
 const arch=mesh(new THREE.CylinderGeometry(4,4,12,24,1,true,0,Math.PI),M('#3a1810',{side:THREE.DoubleSide}),0,5,0,false);arch.rotation.z=Math.PI/2;s.add(arch);
 // иконы
 for(let i=0;i<3;i++){const ic=mesh(new THREE.BoxGeometry(.6,.8,.05),M('#d8a630',{metalness:.8,roughness:.3}),-1+i*1,2.6,-2.95);s.add(ic);s.add(mesh(new THREE.PlaneGeometry(.45,.6),M('#3a2a1e',{roughness:.6}),-1+i*1,2.6,-2.92,false));const lamp=glow('#ff5030',.5,.8);lamp.position.set(-1+i*1,2.0,-2.8);s.add(lamp)}
 // стол и карта (раскалывается надвое)
 const tm=M('#2a1a10',{roughness:.5});s.add(mesh(new THREE.BoxGeometry(2,.08,1.1),tm,.6,.95,.7));for(const[x,z]of[[-.3,.25],[1.5,.25],[-.3,1.15],[1.5,1.15]])s.add(mesh(new THREE.BoxGeometry(.08,.95,.08),tm,x,.47,z));
 const mapT=ctex(512,320,(c,w,h)=>{c.fillStyle='#d8c49a';c.fillRect(0,0,w,h);c.strokeStyle='#6a4a2a';c.lineWidth=3;c.beginPath();c.moveTo(40,200);for(let i=0;i<20;i++)c.lineTo(40+i*22,180+Math.sin(i*1.3)*60+hash(i)*30);c.stroke();for(let i=0;i<12;i++){c.fillStyle='#8a2a1a';c.beginPath();c.arc(60+hash(i)*390,60+hash(i+3)*200,5,0,7);c.fill()}c.strokeStyle='#8a2a1a';c.lineWidth=5;c.setLineDash([12,8]);c.beginPath();c.moveTo(w/2,0);c.lineTo(w/2+20,h);c.stroke()});
 const halves=[];for(const sd of[-1,1]){const t=mapT.clone();t.needsUpdate=true;t.repeat.set(.5,1);t.offset.set(sd<0?0:.5,0);const p=mesh(new THREE.PlaneGeometry(.6,.7),M('#ffffff',{map:t,roughness:.9}),.6+sd*.3,1.0,.72,false);p.rotation.x=-Math.PI/2;s.add(p);halves.push(p)}
 const cnd=[];for(const[x,z]of[[-.2,.4],[1.4,.4],[1.3,1.0]]){const c=candle(.3);c.position.set(x,.99,z);s.add(c);cnd.push(c)}
 const L1=new THREE.PointLight('#ffa050',2.2,7,1.5);L1.position.set(1.6,1.6,1.4);L1.castShadow=true;s.add(L1);const L2=new THREE.PointLight('#ff6030',3,8,1.5);L2.position.set(-2,2.5,-1.5);s.add(L2);s.add(new THREE.HemisphereLight('#6a4030','#100604',.35));
 const iv=ivan();iv.root.position.set(.55,0,0);s.add(iv.root);iv.arms[0].sh.rotation.set(-.7,0,-.2);iv.arms[0].el.rotation.x=-.9;
 return{s,cam,u(lt,rt){iv.live(lt,0,4);iv.pose.sway=.3;const split=eo((rt-20.2)/.8);halves[0].position.x=.3-split*.25;halves[1].position.x=.9+split*.25;halves[0].rotation.z=split*.15;halves[1].rotation.z=-split*.15;
  cnd.forEach((c,i)=>{c.userData.flame.scale.y=1.8+Math.sin(lt*17+i*3)*.25});L1.intensity=2.2+Math.sin(lt*13)*.25;
  const k=eio(lt/5.4);cam.position.set(1.9-k*.9,1.75-k*.05,3.6-k*1.5);cam.lookAt(.55,1.45,0)}}},'tsar');

// 5. Опричники скачут по улице, люди кланяются
function riders(s,n,o={}){const R=[];for(let i=0;i<n;i++){const h=horse();const r=opr(i);r.ride();r.root.position.set(0,1.18,-.05);r.armsFront(-1.0,-.5);h.add(r.root);h.position.set((i%2?1:-1)*(i?1.1:0),0,-i*2.6);s.add(h);R.push({h,r})}return R}
S(23.3,26.3,()=>{const{s,cam}=base({fog:['#9aa2ac',10,55],env:.3});sky(s,'#5a6474','#9aa2ac','#b0aca4');dayLights(s,{pos:[6,10,-6],si:1.6,hi:.8});street(s,{n:5});
 const R=riders(s,3);const by=[peasant(1),peasant(2),peasant(0)];by.forEach((p,i)=>{p.root.position.set(i<2?-3.4:3.2,0,4-i*5);p.root.rotation.y=i<2?Math.PI/2:-Math.PI/2;p.pose.pitch=.5;p.pose.sway=0;p.torso;s.add(p.root)});
 return{s,cam,u(lt){R.forEach((x,i)=>{x.h.position.z=-14+lt*3.2-i*2.6+(i?.0:0);x.h.userData.walk(lt+i*.3,1.4);x.r.live(lt,0,i)});by.forEach((p,i)=>p.live(lt,0,i));
  cam.position.set(1.2+Math.sin(lt*9)*.02,.9,7);cam.lookAt(0,1.6,-6)}}},'riders');

// 6. Крупно: собачья голова и метла у седла
S(26.3,31.3,()=>{const{s,cam}=base({fog:['#9aa2ac',8,40],env:.35,fov:36});sky(s,'#5a6474','#9aa2ac','#b0aca4');dayLights(s,{pos:[6,10,8],si:1.8});street(s,{n:3});
 const R=riders(s,1);const h=R[0].h;h.position.set(0,0,0);const fl=new THREE.PointLight('#fff0e0',3,8);s.add(fl);
 return{s,cam,u(lt,rt){h.userData.walk(lt,.7);R[0].r.live(lt,0,1);h.position.z=lt*.6;const z=h.position.z;
  if(rt<29.2){const k=eio(lt/2.9);cam.position.set(2.7,1.9,z+2.2-k*.7);cam.lookAt(.42,1.55,z+.4);fl.position.set(2,2.2,z+1.5)}else{const k=eio((rt-29.2)/2.1);cam.position.set(-2.6,2.1,z-2.4+k*.5);cam.lookAt(-.38,1.6,z-.6);fl.position.set(-2,2.2,z-1.5)}}}},'dog');

// 7. Новгород, зима, зарево
S(31.3,35.2,()=>{const{s,cam}=base({fog:['#2a0c10',8,45],env:.15});sky(s,'#05040a','#3a0a10','#a02a14');street(s,{n:4,snow:true,lit:true});
 s.add(new THREE.HemisphereLight('#6a5a8a','#401010',.7));const fire=new THREE.PointLight('#ff5a20',30,30,1.2);fire.position.set(0,5,-22);s.add(fire);const moon=new THREE.DirectionalLight('#8a9ac8',.8);moon.position.set(-6,10,8);moon.castShadow=true;s.add(moon);
 const G=[];for(let i=0;i<14;i++){const g=glow(i%3?'#ff5a1a':'#ffb040',4+hash(i)*6,.5);g.position.set((hash(i+1)-.5)*20,2+hash(i+2)*5,-18-hash(i+3)*14);s.add(g);G.push(g)}
 const emb=[];for(let i=0;i<60;i++){const e=glow('#ff8a30',.15,1);e.userData={x:(hash(i)-.5)*14,z:-6-hash(i+1)*20,v:.6+hash(i+2),o:hash(i+3)*10};s.add(e);emb.push(e)}
 const snow=[];for(let i=0;i<120;i++){const e=glow('#e8eef8',.07,.9);e.userData={x:(hash(i+7)-.5)*10,z:2-hash(i+8)*14,o:hash(i+9)*10};s.add(e);snow.push(e)}
 const R=riders(s,3);R.forEach((x,i)=>{x.h.position.set(-1.5+i*1.5,0,-9-i*.8);x.h.rotation.y=Math.PI});
 return{s,cam,u(lt){emb.forEach(e=>{const d=e.userData;e.position.set(d.x+Math.sin(lt+d.o)*.4,(lt*d.v+d.o)%8,d.z)});snow.forEach(e=>{const d=e.userData;e.position.set(d.x+Math.sin(lt*.7+d.o)*.3,5-((lt*.8+d.o)%5),d.z)});
  G.forEach((g,i)=>g.material.opacity=.4+Math.sin(lt*5+i)*.12);fire.intensity=30+Math.sin(lt*9)*5;R.forEach((x,i)=>{x.h.userData.walk(lt+i,.5);x.h.position.z=-9-i*.8-lt*.4;x.r.live(lt,0,i)});
  cam.position.set(.8-lt*.2,1.4+lt*.15,4-lt*.3);cam.lookAt(0,2.5,-20)}}},'novgorod');

// 8. Списки убитых при свече
S(35.2,40.2,()=>{const{s,cam}=base({env:.08,fov:40});s.background=new THREE.Color('#060403');
 s.add(mesh(new THREE.BoxGeometry(2.4,.1,1.4),M('#ffffff',{map:plankTex(3,2,[70,46,28]),roughness:.6}),0,.85,0));
 const names=['Иван','Пётр','Фёдор','Григорий','Михаил','Андрей','Семён','Василий','Никита','Алексей','Тимофей','Яков','Матвей','Степан','Олег','Даниил','Кузьма','Лука'];
 const scT=ctex(512,1024,(c,w,h)=>{c.fillStyle='#e2d2a8';c.fillRect(0,0,w,h);for(let i=0;i<300;i++){c.fillStyle=`rgba(120,90,40,${hash(i)*.08})`;c.beginPath();c.arc(hash(i+1)*w,hash(i+2)*h,4+hash(i+3)*30,0,7);c.fill()}c.font='38px Marck';c.fillStyle='#3a1e0e';for(let i=0;i<22;i++){c.fillText((i%5===0?'✝ ':'')+names[i%names.length]+(i%3?'':' с женою и чады'),40,70+i*42)}c.fillStyle='#8a1a10';c.font='46px Marck';c.fillText('Помяни, Господи',90,40)});
 const sc=mesh(new THREE.PlaneGeometry(.75,1.5),M('#ffffff',{map:scT,roughness:.9}),0,.905,.05,false);sc.rotation.x=-Math.PI/2;s.add(sc);
 const roll=mesh(new THREE.CylinderGeometry(.06,.06,.8,16),M('#d2c098',{roughness:.9}),0,.96,-.72);roll.rotation.z=Math.PI/2;s.add(roll);
 const c1=candle(.35);c1.position.set(.55,.9,-.35);s.add(c1);const L=new THREE.PointLight('#ffa050',1.4,5,1.6);L.position.set(.7,1.5,-.3);L.castShadow=true;s.add(L);s.add(new THREE.HemisphereLight('#4a3020','#080402',.25));
 const quill=mesh(new THREE.ConeGeometry(.03,.6,8),M('#efe8dc',{roughness:.7}),-.2,1.05,.2);quill.rotation.set(.4,0,-.9);s.add(quill);
 const monk=toonChar({skin:'#e6c09a',shirt:'#1a1418',robe:'#1a1418',collar:'#1a1418',hat:'skufia',beard:{col:'#6a6a62',type:'big'},face:{lid:.7,brow:-.05,mustache:'#6a6a62',eyeR:27,wrinkles:true}});monk.root.position.set(0,0,-1.25);monk.armsFront(-1.25,-.4);monk.pose.pitch=.45;s.add(monk.root);
 return{s,cam,u(lt){c1.userData.flame.scale.y=1.8+Math.sin(lt*19)*.3;L.intensity=1.4+Math.sin(lt*11)*.15;monk.live(lt,0,7);quill.position.x=-.2+Math.sin(lt*5)*.05;
  const k=eio(lt/5);cam.position.set(.25-k*.2,1.55-k*.2,1.1-k*.35);cam.lookAt(0,.9,.1-k*.2)}}},'list');

// 9. Правило: люди опускают головы, всадники проезжают
S(40.2,45.5,()=>{const{s,cam}=base({fog:['#9aa2ac',10,50],env:.3});sky(s,'#5a6474','#9aa2ac','#b0aca4');dayLights(s,{pos:[-6,10,8],si:1.6,hi:.8});street(s,{n:4});
 const P=[0,1,2,3,4].map(i=>{const p=peasant(i);p.root.position.set(-2.6+(i%2)*.3,0,3.2-i*1.2);p.root.rotation.y=Math.PI/2;s.add(p.root);return p});const R=riders(s,2);R.forEach((x,i)=>{x.h.position.x=1.1+i*.3});
 return{s,cam,u(lt,rt){const bow=eo((rt-42.6)/.6);P.forEach((p,i)=>{p.live(lt,0,i);p.pose.sway=1-bow;p.pose.pitch=bow*.55;p.root.rotation.x=0});
  R.forEach((x,i)=>{x.h.position.z=-12+lt*2.4-i*2.6;x.h.userData.walk(lt+i,1);x.r.live(lt,0,i)});cam.position.set(-3.6-lt*.1,1.35,5.6-lt*.25);cam.lookAt(0,1.4,-3)}}},'rule');

// 10. Глаза опричника
S(45.5,48.0,()=>{const{s,cam}=base({env:.25,fov:30,fog:['#4a5058',6,30]});sky(s,'#30343c','#4a5058','#5a5650');dayLights(s,{pos:[3,6,8],si:1.3,hi:.5});
 const o=opr(0);o.root.position.set(0,0,0);s.add(o.root);o.setFace({lidAdd:.08});
 return{s,cam,u(lt){o.live(lt,0,2);o.pose.sway=.2;const k=eio(lt/2.5);cam.position.set(.05,1.52,1.6-k*.45);cam.lookAt(0,1.5,0)}}},'eyes');

// 11. Кузнец Фома поднимает голову
S(48.0,52.7,()=>{const{s,cam}=base({fog:['#9aa2ac',10,50],env:.35});sky(s,'#6a7484','#a8b0b8','#b8b4ac');dayLights(s,{pos:[6,10,6],si:1.8});street(s,{n:4});
 const f=foma();f.root.position.set(-2.8,0,1.2);f.root.rotation.y=.9;s.add(f.root);
 const anv=mesh(new THREE.BoxGeometry(.5,.25,.25),M('#2a2a2e',{metalness:.8,roughness:.35}),-2.15,.82,1.6);s.add(anv);s.add(mesh(new THREE.CylinderGeometry(.18,.22,.7,12),M('#4a3020'),-2.15,.35,1.6));
 const coal=mesh(new THREE.BoxGeometry(.25,.04,.12),E('#ff6020',3),-2.15,.97,1.6,false);s.add(coal);const cl=new THREE.PointLight('#ff6a20',2,3);cl.position.set(-2.1,1.2,1.7);s.add(cl);
 const hm=new THREE.Group();const hh=mesh(new THREE.CylinderGeometry(.02,.02,.4,8),M('#6a4a2a'),0,-.2,0);const hd=mesh(new THREE.BoxGeometry(.14,.07,.07),M('#333',{metalness:.8,roughness:.3}),0,-.4,0);hm.add(hh,hd);f.arms[1].hand.add(hm);hm.rotation.x=Math.PI/2;
 const R=riders(s,2);R.forEach((x,i)=>{x.h.position.x=.8+i*.4});
 return{s,cam,u(lt,rt){f.live(lt,0,3);const look=rt>51.7;const k=eo((rt-51.7)/.4);f.pose.sway=look?0:1;f.pose.pitch=look?lerp(.45,-.15,k):.45;f.pose.yaw=look?k*.5:0;
  const beat=look?0:Math.max(0,Math.sin(lt*6));f.arms[1].sh.rotation.set(-1.4-beat*.8,0,.2);f.arms[1].el.rotation.x=-.5;f.arms[0].sh.rotation.set(-.8,0,-.1);f.arms[0].el.rotation.x=-.8;
  if(look)f.setFace({lidAdd:-.25,brow:-.15});R.forEach((x,i)=>{x.h.position.z=-10+(rt-48)*2.2-i*2.6;x.h.userData.walk(lt+i,1);x.r.live(lt,0,i)});
  cam.position.set(-.6+lt*.1,1.5,4.4-lt*.3);cam.lookAt(-2.3,1.3,1.1)}}},'foma');

// 12. Всадник останавливается и смотрит в ответ
S(52.7,56.4,()=>{const{s,cam}=base({fog:['#6a6060',8,40],env:.25,fov:34});sky(s,'#3a3a44','#7a7070','#8a8078');dayLights(s,{pos:[-6,8,6],si:1.4,hi:.6});street(s,{n:3});
 const R=riders(s,1);const h=R[0].h,r=R[0].r;h.position.set(.5,0,0);h.rotation.y=Math.PI/2;
 return{s,cam,u(lt,rt){const stop=eo(lt/1.2);h.position.x=.5+(1-stop)*1.5-1.5;h.userData.walk(lt*(1-stop*.95),1);r.live(lt,0,5);r.pose.sway=0;
  const turn=eio((rt-54.0)/1.6);r.pose.yaw=lerp(0,-1.5,turn);r.setFace({lidAdd:turn*.05,look:[-turn*.3,0]});
  const k=eio(lt/3.7);cam.position.set(-1.2+k*.4,2.6,3.2-k*1.2);cam.lookAt(-1,2.55,0)}}},'stare');

// 13. Утро: ворота распахнуты, метла у порога
S(56.4,61.8,()=>{const{s,cam}=base({fog:['#d8dde2',9,40],env:.45});sky(s,'#b8c4d0','#dde2e6','#e8e6e0');dayLights(s,{pos:[-8,6,10],si:1.2,hi:1.1});street(s,{n:3});
 const hz=izba({w:4,d:4,tone:.9,noShutters:false});hz.position.set(0,0,-5);s.add(hz);const gt=gate();gt.position.set(0,0,0);s.add(gt);gt.userData.leaves[0].rotation.y=-1.25;gt.userData.leaves[1].rotation.y=1.1;
 const fz=fence(6,{h:2.4});fz.position.set(1.6,0,0);s.add(fz);const fz2=fence(6,{h:2.4});fz2.position.set(-7.6,0,0);s.add(fz2);
 const step=mesh(new THREE.BoxGeometry(1.4,.25,.7),M('#ffffff',{map:plankTex(1,1)}),0,.12,-2.65);s.add(step);const dr=mesh(new THREE.BoxGeometry(.9,1.8,.05),M('#0a0806'),0,1.1,-2.83,false);s.add(dr);
 const b=broom();b.position.set(.2,.32,-2.3);b.rotation.set(Math.PI/2-.08,0,.5);b.scale.setScalar(1.3);s.add(b);fog(s,'#eef0f2',14,20,.8,.12);
 return{s,cam,u(lt){const k=eio(lt/5.4);gt.userData.leaves[0].rotation.y=-1.25+Math.sin(lt*1.3)*.03;cam.position.set(.4,1.6-k*.75,6-k*6.6);cam.lookAt(.2,.35+(1-k)*.8,-2.35)}}},'broom');

// 14. Площадь, помост, толпа
function crowd(s,n,o={}){const P=[];for(let i=0;i<n;i++){const p=peasant(i);const row=Math.floor(i/5),col=i%5;p.root.position.set(-2.2+col*1.1+(row%2)*.5+(hash(i)-.5)*.3,0,row*1.1+(hash(i+3)-.5)*.3);p.root.rotation.y=(o.face?0:Math.PI)+(hash(i+5)-.5)*.5;s.add(p.root);P.push(p)}return P}
S(61.8,64.9,()=>{const{s,cam}=base({fog:['#6a6c72',10,50],env:.25});sky(s,'#2a2c34','#5a5c64','#7a7a7c');dayLights(s,{pos:[-6,10,-4],si:1.1,hi:.7,sun:'#d8dce8'});street(s,{n:3});
 const pm=M('#ffffff',{map:plankTex(3,1,[70,52,36])});const pl=mesh(new THREE.BoxGeometry(5,1.4,3),pm,0,.7,-7);s.add(pl);for(const x of[-1.5,1.5]){s.add(mesh(new THREE.BoxGeometry(.25,3.2,.25),pm,x,3,-7))}s.add(mesh(new THREE.BoxGeometry(3.4,.25,.25),pm,0,4.5,-7));
 const O=[opr(0),opr(1)];O.forEach((o,i)=>{o.root.position.set(-1.6+i*3.2,1.4,-6.3);s.add(o.root)});const P=crowd(s,10);P.forEach(p=>p.root.position.z+=-1);
 const bf=belfry();bf.position.set(7,0,-16);s.add(bf);
 return{s,cam,u(lt){P.forEach((p,i)=>p.live(lt,0,i));O.forEach((o,i)=>o.live(lt,0,i+4));bf.userData.bell.rotation.z=Math.sin(lt*2.4)*.3;const k=eio(lt/3.1);cam.position.set(-1+k*2,2.6+k*1.2,7-k*1.5);cam.lookAt(0,1.8,-6)}}},'square');
S(64.9,68.8,()=>{const{s,cam}=base({fog:['#6a6c72',10,50],env:.3,fov:36});sky(s,'#2a2c34','#5a5c64','#7a7a7c');dayLights(s,{pos:[-4,10,8],si:1.2,hi:.8,sun:'#d8dce8'});street(s,{n:3});
 const P=crowd(s,10,{face:true});P.forEach((p,i)=>{p.setFace({brow:-.25,lidAdd:-.1})});
 return{s,cam,u(lt){P.forEach((p,i)=>{p.live(lt,0,i)});cam.position.set(-2.2+lt*.9,1.55,3.9);cam.lookAt(-2.0+lt*.9,1.45,1.1)}}},'faces');

// 15. Ты в толпе, смотришь в землю
S(68.8,71.3,()=>{const{s,cam}=base({fog:['#6a6c72',8,40],env:.3,fov:34});sky(s,'#2a2c34','#5a5c64','#7a7a7c');dayLights(s,{pos:[-4,10,8],si:1.1,hi:.8,sun:'#d8dce8'});street(s,{n:2});
 const y=you();y.root.position.set(0,0,0);s.add(y.root);y.pose.pitch=.22;y.pose.sway=.1;y.setFace({look:[0,1],lidAdd:.3,brow:-.3});const P=[peasant(2),peasant(5),peasant(1)];P.forEach((p,i)=>{p.root.position.set(-.9+i*.9,0,-1.2-(i%2)*.4);s.add(p.root)});
 return{s,cam,u(lt){y.live(lt,0,8);P.forEach((p,i)=>p.live(lt,0,i));const k=eio(lt/2.5);cam.position.set(.4-k*.2,1.3,2.2-k*.4);cam.lookAt(0,1.45,0)}}},'ground');

// 16. Ночь: всадник у твоего забора
function nightBase(o={}){const{s,cam}=base({fog:['#0a1020',6,40],env:.12,fov:o.fov||40});sky(s,'#02030a','#0a1228','#1a2238');const moon=new THREE.DirectionalLight('#9ab0e0',2.4);moon.position.set(-8,12,6);moon.castShadow=true;moon.shadow.mapSize.set(2048,2048);const sc=moon.shadow.camera;sc.left=sc.bottom=-14;sc.right=sc.top=14;s.add(moon);s.add(new THREE.HemisphereLight('#3a4a7a','#0a0a10',.5));
 const mn=glow('#dfe8ff',6,.9);mn.position.set(-20,26,-40);s.add(mn);return{s,cam}}
S(71.3,74.3,()=>{const{s,cam}=nightBase();street(s,{n:3,lit:true});const fz=fence(12,{h:2.2});fz.position.set(-6,0,-1);s.add(fz);
 const R=riders(s,1);const h=R[0].h;h.rotation.y=Math.PI/2;h.position.set(-6,0,.6);
 return{s,cam,u(lt){h.position.x=-3.2+lt*.8;h.userData.walk(lt,.6);R[0].r.live(lt,0,3);R[0].r.pose.yaw=.5;cam.position.set(2.2-lt*.2,.8,5.5);cam.lookAt(-2+lt*.7,1.7,.5)}}},'night');

// 17. В избе: ты у ставни, щель света на лице
S(74.3,76.8,()=>{const{s,cam}=base({env:.05,fov:34});s.background=new THREE.Color('#020204');
 const wm=M('#ffffff',{map:logTex(2,2,.7),roughness:.9});s.add(mesh(new THREE.BoxGeometry(4,3,.2),wm,0,1.5,-.6));
 const shL=mesh(new THREE.BoxGeometry(.4,.8,.06),M('#2a2420'),-.23,1.5,-.45);const shR=mesh(new THREE.BoxGeometry(.4,.8,.06),M('#2a2420'),.23,1.5,-.45);s.add(shL,shR);
 const slit=mesh(new THREE.PlaneGeometry(.05,.8),new THREE.MeshBasicMaterial({color:'#9ab4ff'}),0,1.5,-.47,false);s.add(slit);
 const L=new THREE.SpotLight('#9ab4ff',8,5,.06,.4,1);L.position.set(0,1.5,-.8);L.target.position.set(0,1.5,1);s.add(L,L.target);s.add(new THREE.AmbientLight('#101626',.6));
 const y=you();y.root.position.set(0,-.05,.75);y.root.rotation.y=Math.PI;s.add(y.root);
 return{s,cam,u(lt){y.live(lt,0,9);y.pose.sway=0;const k=eio(lt/2.5);y.root.position.z=.75-k*.2;y.setFace({lidAdd:-.2,brow:-.35,look:[0,0]});cam.position.set(.75-k*.25,1.58,-.25);cam.lookAt(0,1.5,.6)}}},'shutter');

// 18. Сквозь щель: чёрный всадник уже смотрит
S(76.8,79.1,()=>{const{s,cam}=nightBase({fov:30});street(s,{n:2,lit:false});const R=riders(s,1);const h=R[0].h,r=R[0].r;h.position.set(0,0,-6);h.rotation.y=-.4;r.pose.yaw=.4;r.pose.sway=0;
 r.setFace({lidAdd:-.05,look:[0,0]});const eyeL=new THREE.SpotLight('#b8c8ff',3,12,.12,.6,1);eyeL.position.set(0,2.8,-2);eyeL.target.position.set(0,2.75,-6);s.add(eyeL,eyeL.target);
 return{s,cam,u(lt){h.userData.walk(0,0);r.live(lt,0,6);r.pose.sway=0;r.pose.yaw=.4;const k=eio(lt/2.3);cam.fov=24-k*16;cam.updateProjectionMatrix();cam.position.set(0,2.2,3);cam.lookAt(-.05,2.78,-6)}}},'slit');

// 19. Стук в ворота
S(79.1,83.7,()=>{const{s,cam}=nightBase({fov:38});const yard=mesh(new THREE.PlaneGeometry(20,20),M('#2a2a2e',{roughness:1}),0,0,0,false);yard.rotation.x=-Math.PI/2;s.add(yard);
 const gt=gate();gt.position.set(0,0,0);gt.rotation.y=Math.PI;s.add(gt);const fz=fence(6,{h:2.4});fz.position.set(1.6,0,0);s.add(fz);const fz2=fence(6,{h:2.4});fz2.position.set(-7.6,0,0);s.add(fz2);
 const lamp=new THREE.PointLight('#ffb060',.6,6);lamp.position.set(-1,1.6,2.5);s.add(lamp);
 return{s,cam,u(lt,rt){let sh=0;for(const kt of[79.3,79.75,80.15]){const d=rt-kt;if(d>0&&d<.25)sh=Math.max(sh,1-d/.25)}gt.userData.leaves.forEach((l,i)=>{l.rotation.y=(i?1:-1)*sh*.04});gt.position.z=-sh*.04;
  const k=eio(lt/4.4);cam.position.set(1.4-k*1.1+(hash(Math.floor(lt*40))-.5)*sh*.1,1.1+(hash(Math.floor(lt*40)+3)-.5)*sh*.1,6-k*2.8);cam.lookAt(0,1.5,0)}}},'knock');
