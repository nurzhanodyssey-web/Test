import {THREE,clamp,lerp,sm,eo,eio,hash,noise1,M,E,mesh,ctex,brickTex,cobbleTex,softTex,gasLamp,building,street,fogField,ripper,woman,bobby,clockTower,clockTex} from './kit.js';
export const W=720,H=1280,RW=576,RH=1024;
function base(o={}){const s=new THREE.Scene();s.background=new THREE.Color(o.bg??0x05070b);s.fog=new THREE.FogExp2(o.fogC??0x0b1018,o.fog??0.05);
  s.add(new THREE.HemisphereLight(o.sky??0x3a4a66,o.gnd??0x080606,o.hemi??.55));
  if(o.moon!==false){const d=new THREE.DirectionalLight(o.moonC??0x8aa4d8,o.moonI??1.3);d.position.set(-8,20,6);d.castShadow=!!o.shadow;if(o.shadow){d.shadow.mapSize.set(1024,1024);const c=d.shadow.camera;c.left=-14;c.right=14;c.top=14;c.bottom=-14;c.far=70}s.add(d);s.userData.moon=d}
  const cam=new THREE.PerspectiveCamera(o.fov??42,W/H,.05,300);return{s,cam}}
const look=(cam,p,t)=>{cam.position.set(...p);cam.lookAt(...t)};
/* ---------------- ROULETTE ---------------- */
function monsterFig(type,o={}){const g=new THREE.Group();const dark=M(0x0b0b0f,{roughness:.5});const eye=E(o.eye||0xff2020,6);
  if(type==='ripper'){const r=ripper({eyeI:8});return r}
  if(type==='ghoul'){g.add(mesh(new THREE.CapsuleGeometry(.42,1.2,8,20),dark,0,1.25,0));const h=mesh(new THREE.SphereGeometry(.36,28,20),dark,0,2.35,0);h.scale.set(1,1.15,1);g.add(h);
    for(const s of[-1,1]){g.add(mesh(new THREE.SphereGeometry(.06,16,12),eye,s*.13,2.42,.3,false));const a=mesh(new THREE.CapsuleGeometry(.08,1.1,6,12),dark,s*.55,1.4,.1);a.rotation.z=s*.25;g.add(a)}
    if(o.horns)for(const s of[-1,1]){const c=mesh(new THREE.ConeGeometry(.07,.45,12),M(0x3a3028),s*.2,2.75,0);c.rotation.z=-s*.4;g.add(c)}}
  else if(type==='tall'){g.add(mesh(new THREE.CylinderGeometry(.18,.3,2.3,20),M(0x111116),0,1.15,0));const h=mesh(new THREE.SphereGeometry(.24,24,18),M(o.face||0xe8e8ea,{roughness:.3}),0,2.55,0);h.scale.set(.9,1.3,.9);g.add(h);
    for(let i=0;i<4;i++){const a=mesh(new THREE.CapsuleGeometry(.04,1.3,4,8),dark,(i<2?-1:1)*.3,1.9,-.05);a.rotation.z=(i<2?1:-1)*(.6+i%2*.5);g.add(a)}}
  else{g.add(mesh(new THREE.ConeGeometry(.75,2.6,32),dark,0,1.3,0));g.add(mesh(new THREE.SphereGeometry(.34,24,16),dark,0,2.45,0));for(const s of[-1,1])g.add(mesh(new THREE.SphereGeometry(.05,12,8),eye,s*.11,2.42,.28,false))}
  return g}
const RN=['ВЕНДИГО','СЛЕНДЕРМЕН','БАНШИ','ГОБЛИН','ДЖИНН','ЖНЕЦ','ВУРДАЛАК','БОЛОТНИК','ДРАКУЛА','ДЖЕК-ПОТРОШИТЕЛЬ','ЛОРЕЛЕЯ','ЧУПАКАБРА'];
const RT=[['ghoul',{eye:0xff2020,horns:1}],['tall',{face:0xeeeeee}],['hood',{eye:0xffffff}],['ghoul',{eye:0xffaa22}],['tall',{face:0x9a9a9a}],['hood',{eye:0xff2020}],['ghoul',{eye:0xffffff}],['hood',{eye:0x55ff55}],['ghoul',{eye:0xff2020,horns:1}],['ripper',{}],['tall',{face:0xd0c8c0}],['hood',{eye:0xffaa22}]];
const TS=4.5,RN_N=12,RR=5.6;
function spinA(lt){const u=clamp(lt/TS),final=-9/RN_N*Math.PI*2,start=final-3*Math.PI*2;let a=lerp(start,final,1-Math.pow(1-u,3));if(lt>TS)a+=.03*Math.sin((lt-TS)*18)*Math.exp(-(lt-TS)*5);return a}
function buildRoulette(){const {s,cam}=base({bg:0x070102,fogC:0x160204,fog:.026,sky:0x401416,gnd:0x050505,hemi:.9,moon:false,fov:36});
  const floor=mesh(new THREE.CircleGeometry(40,64),M(0x0e0b0c,{roughness:.18,metalness:.8}),0,0,0,false);floor.rotation.x=-Math.PI/2;s.add(floor);
  const hz=mesh(new THREE.RingGeometry(7.6,8.0,96),M(0xc8921a,{emissive:0x6a4a08,emissiveIntensity:.8}),0,.01,0,false);hz.rotation.x=-Math.PI/2;s.add(hz);
  s.add(mesh(new THREE.CylinderGeometry(24,24,18,64,1,true),M(0x1c0507,{side:THREE.BackSide,roughness:.9}),0,7,0,false));
  for(let i=0;i<40;i++){const a=i/40*Math.PI*2;s.add(mesh(new THREE.BoxGeometry(.14,10,.14),E(0xff1a1a,1.8),Math.sin(a)*23.8,5,Math.cos(a)*23.8,false))}
  const rl=mesh(new THREE.TorusGeometry(8.5,.06,8,128),E(0xff2020,2.6),0,6.4,0,false);rl.rotation.x=Math.PI/2;s.add(rl);
  const car=new THREE.Group();s.add(car);const caps=[];const glassM=new THREE.MeshPhysicalMaterial({color:0xcfe6ff,roughness:.04,transparent:true,opacity:.22,side:THREE.DoubleSide,clearcoat:1});
  for(let i=0;i<RN_N;i++){const g=new THREE.Group(),a=i/RN_N*Math.PI*2;g.position.set(Math.sin(a)*RR,0,Math.cos(a)*RR);g.rotation.y=a;
    g.add(mesh(new THREE.CylinderGeometry(1.08,1.18,.32,48),M(0x2a2d33,{metalness:.9,roughness:.25}),0,.16,0));const ring=mesh(new THREE.TorusGeometry(1.02,.04,10,64),E(0x9fd0ff,1.8),0,.33,0,false);ring.rotation.x=Math.PI/2;g.add(ring);
    g.add(mesh(new THREE.CylinderGeometry(.95,.95,3.7,48,1,true),glassM,0,2.17,0,false));g.add(mesh(new THREE.CylinderGeometry(1.08,1.08,.28,48),M(0x15171c,{metalness:.9,roughness:.3}),0,4.15,0));
    const lamp=mesh(new THREE.CircleGeometry(.45,32),E(0xfff1d8,2.4),0,4.0,0,false);lamp.rotation.x=Math.PI/2;g.add(lamp);
    const m=monsterFig(RT[i][0],RT[i][1]);m.position.y=.32;m.scale.setScalar(1.05);g.add(m);car.add(g);caps.push({g,m,lamp})}
  const spots=[];for(const x of[-1,0,1]){const sp=new THREE.SpotLight(0xfff0dc,x===0?130:60,10,.42,.55,1.3);sp.position.set(x*2.9,4.3,RR+(x?-.8:.3));sp.target.position.set(x*2.9,1,RR+(x?-.8:.3));sp.castShadow=x===0;sp.shadow.mapSize.set(512,512);s.add(sp);s.add(sp.target);spots.push(sp)}
  const fill=new THREE.PointLight(0xffe0d0,22,16,1.4);fill.position.set(0,2.5,RR+5);s.add(fill);
  const red=new THREE.SpotLight(0xff1515,90,40,.6,.7,1.1);red.position.set(0,14,RR+2);red.target.position.set(0,0,RR);s.add(red);s.add(red.target);
  return{s,cam,car,caps,spots,red,u(lt){const t=lt;car.rotation.y=spinA(lt);const reveal=lt>TS+.45,rt=lt-TS-.45;const push=reveal?eo(rt/.7):0;
    look(cam,[Math.sin(t*.7)*.2,2.5-push*.1,RR+15.5-push*7.5],[0,2.2+push*.3,RR]);
    let L=1;if(lt>TS&&lt<TS+.45)L=hash(Math.floor(t*30))>.5?1:.05;spots.forEach(x=>x.visible=L>.5);red.intensity=(80+40*Math.sin(t*6))*(L>.5?1:.15);fill.intensity=L>.5?22:2;caps.forEach((c,i)=>{c.lamp.material.emissiveIntensity=L>.5?2.4:.1;c.m.rotation.y=Math.sin(t*.8+i)*.18})},
   vel(lt){return Math.abs(spinA(lt+.03)-spinA(lt-.03))/.06},L(lt){return lt>TS&&lt<TS+.45?(hash(Math.floor(lt*30))>.5?1:.05):1}}}
/* ---------------- STREET helpers ---------------- */
function nightStreet(o={}){const B=base(Object.assign({fog:.035,shadow:true,moonI:2.0,hemi:.7},o));const st=street({dark:o.dark??.5,lights:o.lights??3,wet:o.wet??true,width:o.width??7,len:o.len??80});B.s.add(st);B.st=st;B.fogF=fogField(B.s,o.fogN??26,[o.width??7,60],{op:(o.fogOp??.12)*.6,y:.4,h:2.6});return B}
const SHOTS=[];const S=(t0,t1,build,ov)=>SHOTS.push({t0,t1,build,ov});
// 0 roulette
S(0,7.4,buildRoulette,'roulette');
// 1 london
S(7.4,11.2,()=>{const B=base({bg:0x0e1a2e,fogC:0x1a2a44,fog:.01,sky:0x6a7aa0,hemi:1.0,moonI:2.4,fov:40});const ct=clockTower();ct.position.set(0,0,-34);B.s.add(ct);ct.userData.face.material.emissiveIntensity=.9;const tsp=new THREE.SpotLight(0xffd8a0,400,80,.35,.6,1.2);tsp.position.set(8,6,-14);tsp.target.position.set(0,22,-34);B.s.add(tsp);B.s.add(tsp.target);
  const river=mesh(new THREE.PlaneGeometry(200,60),M(0x0c1622,{roughness:.08,metalness:.9}),0,.0,-8,false);river.rotation.x=-Math.PI/2;B.s.add(river);
  for(let i=0;i<26;i++){const w=4+hash(i)*5,h=6+hash(i+3)*12;const b=building(w,h,4,{face:1,seed:i,dark:.6,tint:'grey'});b.rotation.y=-Math.PI/2;b.position.set(-60+i*5,0,-40-hash(i+7)*10);B.s.add(b)}
  const moon=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex(),color:0xdde8ff}));moon.scale.set(10,10,1);moon.position.set(22,40,-80);B.s.add(moon);const mc=mesh(new THREE.SphereGeometry(2,24,16),E(0xeef3ff,1.5),22,40,-81,false);B.s.add(mc);
  const lamps=[];for(let i=0;i<7;i++){const l=gasLamp(1,i<2);l.position.set(-9+i*3,0,2);B.s.add(l)}
  const fo=fogField(B.s,30,[60,40],{op:.16,y:.5,h:4,z0:0,size:14});
  return Object.assign(B,{u(lt){fo.update(lt);const k=eio(lt/3.8);look(B.cam,[2-k*2,3+k*6,14-k*4],[0,14+k*6,-34]);const h=ct.userData;h.mh.rotation.z=-lt*.2;h.hh.rotation.z=-1}})},'london');
// 2 whitechapel street
S(11.2,15.2,()=>{const B=nightStreet({lights:3});return Object.assign(B,{u(lt){B.fogF.update(lt);const k=lt/4;look(B.cam,[0,1.3+k*.4,6-k*7],[0,1.6,-30])}})},'white');
// 3 gas lamp closeup
S(15.2,17.9,()=>{const B=nightStreet({lights:3});return Object.assign(B,{u(lt){B.fogF.update(lt);const a=-.6+lt*.25;look(B.cam,[-4+Math.sin(a)*2.2,3.4+lt*.1,2+Math.cos(a)*2.2],[-4,3.8,2])}})});
// 4 fog + hand
S(17.9,21.7,()=>{const B=nightStreet({lights:2,fog:.06,fogN:40,fogOp:.2});const arm=new THREE.Group();const sl=mesh(new THREE.CapsuleGeometry(.07,.9,6,12),M(0x2a2420),0,0,-.45,false);sl.rotation.x=Math.PI/2;arm.add(sl);const hand=mesh(new THREE.SphereGeometry(.075,16,12),M(0xd8b898),0,0,-.98,false);hand.scale.set(1,.7,1.3);arm.add(hand);for(let i=0;i<4;i++){const f=mesh(new THREE.CapsuleGeometry(.013,.07,4,6),M(0xd8b898),-.03+i*.02,0,-1.08,false);f.rotation.x=Math.PI/2;arm.add(f)}
  B.s.add(arm);return Object.assign(B,{u(lt){B.fogF.update(lt);B.s.fog.density=.05+lt*.035;look(B.cam,[0,1.6,3-lt*.25],[0,1.5,-10]);arm.position.copy(B.cam.position).add(new THREE.Vector3(.18,-.22,-.1));arm.rotation.set(-.05,0,0);arm.position.z-=lt*.05}})});
// 5 rule: clock to midnight
S(21.7,26.9,()=>{const B=base({bg:0x0a1220,fogC:0x16243a,fog:.01,hemi:.6,fov:30});const ct=clockTower();B.s.add(ct);const fo=fogField(B.s,14,[30,20],{op:.12,y:18,h:10,z0:12,size:10});
  return Object.assign(B,{ct,u(lt){fo.update(lt);const k=lt/5.2;look(B.cam,[Math.sin(lt*.3)*1.5,23.5,14-k*4],[0,24.5,0]);const mins=58+k*1.98;ct.userData.mh.rotation.z=-mins/60*Math.PI*2;ct.userData.hh.rotation.z=-(11+mins/60)/12*Math.PI*2}})},'rule');
// 6 he walks in fog
S(26.9,29.7,()=>{const B=nightStreet({lights:3,fog:.07,fogN:36,fogOp:.16});const r=ripper();r.rotation.y=0;B.s.add(r);return Object.assign(B,{r,u(lt){B.fogF.update(lt);const z=-15+lt*1.1;r.position.set(0,0,z);r.position.y=Math.abs(Math.sin(lt*3.2))*.03;r.userData.arms[0].rotation.x=Math.sin(lt*3.2)*.2;r.userData.arms[1].rotation.x=-Math.sin(lt*3.2)*.2;look(B.cam,[.3,1.2,5-lt*.4],[0,2.0,z])}})});
// 7 alley wide, walking away
S(29.7,31.6,()=>{const B=nightStreet({lights:1,width:3.4,fog:.05,dark:.7});const r=ripper();r.rotation.y=Math.PI;B.s.add(r);return Object.assign(B,{u(lt){B.fogF.update(lt);r.position.set(0,0,-3-lt*1.2);r.userData.arms[0].rotation.x=Math.sin(lt*3.2)*.2;look(B.cam,[0,2.4-lt*.2,4],[0,1.6,-12])}})});
// 8 passes close in front of camera
S(31.6,33.4,()=>{const B=nightStreet({lights:2,width:5,fog:.045});const r=ripper();r.rotation.y=Math.PI/2;B.s.add(r);return Object.assign(B,{u(lt){B.fogF.update(lt);r.position.set(-3+lt*2.6,0,-1.2);r.userData.arms[0].rotation.x=Math.sin(lt*3.4)*.25;look(B.cam,[0,1.7,2.6],[0,2.0,-1.2])}})});
// 9 hem gliding silently, low camera
S(33.4,34.9,()=>{const B=nightStreet({lights:2,width:5,fog:.04});const r=ripper();r.rotation.y=Math.PI/2;B.s.add(r);return Object.assign(B,{u(lt){B.fogF.update(lt);r.position.set(-2+lt*1.6,0,-.6);look(B.cam,[0,.25,1.6],[0,.4,-.6])}})});
// 10 woman with lantern, shadow behind
S(34.9,37.5,()=>{const B=nightStreet({lights:0,width:3.6,fog:.07,dark:.8});const w=woman();w.rotation.y=0;B.s.add(w);const r=ripper();B.s.add(r);
  return Object.assign(B,{u(lt){B.fogF.update(lt);w.position.set(0,0,-3+lt*.6);w.userData.lan.position.y=.95+Math.sin(lt*6)*.03;r.position.set(.2,0,-10+lt*2.4);look(B.cam,[.4,1.5,1.5],[0,1.6,-6])}})});
// 11 lantern falls and dies
S(37.5,39.7,()=>{const B=nightStreet({lights:0,width:3.6,fog:.06,dark:.85});const lan=new THREE.Group();lan.add(mesh(new THREE.BoxGeometry(.18,.24,.18),new THREE.MeshStandardMaterial({color:0xffcf80,emissive:0xffa040,emissiveIntensity:2.5}),0,0,0,false));const pl=new THREE.PointLight(0xffa850,2.5,7,1.6);lan.add(pl);B.s.add(lan);lan.children[0].material.emissiveIntensity=1.2;
  return Object.assign(B,{u(lt){B.fogF.update(lt);const k=clamp(lt/.55);lan.position.set(.1+k*.3,lerp(1.0,.12,eo(k)*1)+(k>=1?0:0),-1-k*.2);lan.rotation.z=k*1.4+(lt>.55?Math.min(1.57,(lt-.55)*3):0);const I=lt<1.3?1:lt<1.9?(hash(Math.floor(lt*24))>.5?.7:.05):0;pl.intensity=2.5*I;lan.children[0].material.emissiveIntensity=1.2*I;look(B.cam,[.6,.35,.4],[.3,.2,-1.3])}})});
// 12 morning police
S(39.7,42.0,()=>{const B=base({bg:0x6a7682,fogC:0x7a8590,fog:.022,sky:0xc8d0da,gnd:0x3a3430,hemi:1.3,moonC:0xdde4ee,moonI:1.4,shadow:true});const st=street({dark:.95,lights:0,wet:true});B.s.add(st);st.userData.lamps.forEach(l=>l.userData.set(0));
  const sheet=mesh(new THREE.BoxGeometry(1.1,.08,2.0),M(0xe8e6e0,{roughness:.9}),0,.06,-3);B.s.add(sheet);const ps=[];for(let i=0;i<3;i++){const b=bobby();b.position.set(Math.sin(i*2.2)*1.9,0,-3+Math.cos(i*2.2)*1.9);b.lookAt(0,0,-3);B.s.add(b)}
  for(let i=0;i<6;i++){const w=i%2?woman():ripper({bag:false,eye:0x111111,eyeI:0,coat:0x2a2622});w.position.set(-2.8+i*1.1,0,-6.5-hash(i)*1);w.lookAt(0,0,-3);if(w.userData.pl)w.userData.pl.intensity=0;B.s.add(w)}
  const fo=fogField(B.s,12,[10,30],{op:.08,color:0xb0b8c0});return Object.assign(B,{u(lt){fo.update(lt);const a=lt*.12;look(B.cam,[Math.sin(a)*5.5,4.2,-3+Math.cos(a)*5.5],[0,.6,-3])}})});
// 13 surgical tools
S(42.0,46.3,()=>{const B=base({bg:0x080605,fog:.02,hemi:.25,moon:false,fov:34});const cloth=mesh(new THREE.PlaneGeometry(4,3),M(0x3a1a14,{roughness:.95}),0,0,0,false);cloth.rotation.x=-Math.PI/2;B.s.add(cloth);
  const steel=M(0xd8dde2,{metalness:1,roughness:.18});const wood=M(0x2a160c,{roughness:.5});
  for(let i=0;i<4;i++){const g=new THREE.Group();g.add(mesh(new THREE.BoxGeometry(.05,.03,.5),wood,0,.02,.25));const bl=mesh(new THREE.BoxGeometry(.035,.012,.32-i*.04),steel,0,.025,-.15);g.add(bl);g.position.set(-.6+i*.4,0,0);g.rotation.y=(hash(i)-.5)*.3;B.s.add(g)}
  const fc=mesh(new THREE.TorusGeometry(.25,.012,8,30,Math.PI*1.3),steel,1.1,.02,.2);fc.rotation.x=-Math.PI/2;B.s.add(fc);
  const sp=new THREE.SpotLight(0xfff0d8,40,8,.5,.6,1.2);sp.position.set(.5,3,1);sp.target.position.set(0,0,0);sp.castShadow=true;B.s.add(sp);B.s.add(sp.target);const pl=new THREE.PointLight(0xff3020,4,4,1.5);pl.position.set(-1,.5,-1);B.s.add(pl);
  return Object.assign(B,{u(lt){const k=lt/4.3;look(B.cam,[-.6+k*1.0,1.9-k*.3,1.5-k*.2],[0+k*.3,0,0])}})},'surgeon');
// 14 doctor silhouette
S(46.3,48.0,()=>{const B=base({bg:0x040404,fog:.03,hemi:.1,moon:false,fov:38});const door=mesh(new THREE.PlaneGeometry(2.2,3.6),E(0xffd8a0,.55),0,1.8,-2,false);B.s.add(door);B.s.add(mesh(new THREE.PlaneGeometry(12,8),M(0x0a0806),0,3,-2.05,false));
  const r=ripper({eye:0x000000,eyeI:0});r.position.set(0,0,-1.2);B.s.add(r);const rim=new THREE.PointLight(0xffd8a0,6,6,1.5);rim.position.set(0,2,-2.2);B.s.add(rim);
  return Object.assign(B,{u(lt){look(B.cam,[0,1.7,4.5-lt*.6],[0,1.7,-1])}})},'doctor');
// 15 butcher
S(48.0,49.1,()=>{const B=base({bg:0x0a0203,fog:.03,hemi:.15,moon:false,fov:38});const r=ripper({eye:0xff2020,eyeI:5,bag:false});r.position.set(0,0,-1.2);B.s.add(r);
  const apron=mesh(new THREE.BoxGeometry(.55,.9,.04),M(0x8a8478,{roughness:.9}),0,1.15,-.66);const cl=new THREE.Group();cl.add(mesh(new THREE.BoxGeometry(.06,.22,.55),M(0xd0d4da,{metalness:1,roughness:.2}),0,0,0));cl.add(mesh(new THREE.CylinderGeometry(.03,.03,.3,8),M(0x2a160c),0,-.1,.35));cl.position.set(.62,1.0,-1.1);B.s.add(cl);
  const red=new THREE.SpotLight(0xff2020,80,10,.6,.5,1.2);red.position.set(-2,4,2);red.target.position.set(0,1.5,-1);B.s.add(red);B.s.add(red.target);
  return Object.assign(B,{u(lt){look(B.cam,[.3,1.8,3.4-lt*.5],[0,1.7,-1])}})},'butcher');
// 16 nobody knows: face in shadow
S(49.1,50.3,()=>{const B=base({bg:0x020203,fog:.02,hemi:.05,moon:false,fov:30});const r=ripper({eyeI:1.1});B.s.add(r);const pl=new THREE.PointLight(0x6080ff,1.2,4,1.5);pl.position.set(.6,2.0,1);B.s.add(pl);
  return Object.assign(B,{u(lt){look(B.cam,[0,2.45,1.6-lt*.3],[0,2.45,0])}})},'unknown');
// 17 map with five pins
const MAPT=()=>ctex(1024,1024,(c,w,h)=>{c.fillStyle='#d8c9a0';c.fillRect(0,0,w,h);c.strokeStyle='rgba(60,40,20,.55)';for(let i=0;i<40;i++){c.lineWidth=4+hash(i)*10;c.beginPath();c.moveTo(hash(i)*w,hash(i+1)*h);c.lineTo(hash(i+2)*w,hash(i+3)*h);c.stroke()}c.fillStyle='#3a2a18';c.font='bold 64px serif';c.textAlign='center';c.fillText('WHITECHAPEL',512,90);c.font='italic 36px serif';c.fillText('1888',512,140);for(let i=0;i<200;i++){c.fillStyle=`rgba(80,60,30,${hash(i)*.15})`;c.fillRect(hash(i+5)*w,hash(i+7)*h,40,30)}});
S(50.3,53.0,()=>{const B=base({bg:0x070504,fog:.02,hemi:.3,moon:false,fov:36});const board=mesh(new THREE.PlaneGeometry(4,4),M(0xffffff,{map:MAPT(),roughness:.85}),0,2,0,false);B.s.add(board);
  const pins=[];const P=[[-1.1,.8],[.6,1.2],[-.3,-.2],[1.0,-.6],[-.9,-1.1]];P.forEach((p,i)=>{const g=new THREE.Group();g.add(mesh(new THREE.CylinderGeometry(.012,.012,.25,8),M(0xcccccc,{metalness:1}),0,0,.12,false).rotateX(Math.PI/2));g.add(mesh(new THREE.SphereGeometry(.09,16,12),E(0xff1a1a,2.2),0,0,.26,false));g.position.set(p[0],2+p[1],0);B.s.add(g);pins.push(g)});
  const sp=new THREE.SpotLight(0xffe0b0,14,10,.6,.6,1.2);sp.position.set(1,3,4);sp.target.position.set(0,2,0);B.s.add(sp);B.s.add(sp.target);
  return Object.assign(B,{u(lt){look(B.cam,[Math.sin(lt*.2)*.4,2,5.2-lt*.5],[0,2,0]);pins.forEach((g,i)=>{const k=clamp((lt-.5-i*.33)/.18);g.visible=k>0;g.position.z=(1-k)*2.5;g.scale.setScalar(1+(1-k)*.5)})}})},'five');
// 18 desk letter
function paperTex(lines,prog,sig,sp){const t=ctex(1024,1400,()=>{});t.userData.draw=(p,sp2)=>{const c=t.userData.c;c.fillStyle='#e9dfc2';c.fillRect(0,0,1024,1400);for(let i=0;i<30;i++){c.fillStyle=`rgba(120,95,50,${hash(i)*.12})`;c.beginPath();c.ellipse(hash(i+1)*1024,hash(i+2)*1400,40+hash(i)*90,30+hash(i+3)*60,0,0,7);c.fill()}
  c.font='92px Marck';c.textBaseline='alphabetic';const all=lines.join('');let n=Math.floor(all.length*clamp(p));let y=260;let last=[120,260];c.fillStyle='#1d1a2c';for(const L of lines){const k=Math.min(L.length,Math.max(0,n));if(k>0){c.fillText(L.slice(0,k),110,y);last=[110+c.measureText(L.slice(0,k)).width,y]}n-=L.length;y+=130}
  if(sig&&sp2>0){c.font='110px Marck';c.fillStyle='#8a0c12';const k=Math.floor(sig.length*clamp(sp2));c.fillText(sig.slice(0,k),220,1180);last=[220+c.measureText(sig.slice(0,k)).width,1180]}t.needsUpdate=true;return last};return t}
function desk(o={}){const B=base({bg:0x050302,fog:.03,hemi:.18,moon:false,fov:34});const top=mesh(new THREE.BoxGeometry(8,.2,5),M(0x3a2412,{roughness:.45}),0,-.1,0);B.s.add(top);
  const candle=new THREE.Group();candle.add(mesh(new THREE.CylinderGeometry(.09,.1,.6,16),M(0xe8dcc0),0,.3,0));const fl=mesh(new THREE.SphereGeometry(.05,12,8),E(0xffc060,6),0,.66,0,false);fl.scale.set(1,2,1);candle.add(fl);const ov=new THREE.SpotLight(0xffe2b8,18,8,.7,.7,1.2);ov.position.set(.5,3.2,1.2);ov.target.position.set(0,0,0);B.s.add(ov);B.s.add(ov.target);B.ov=ov;const cl=new THREE.PointLight(0xffa850,5,8,1.5);cl.position.set(0,.8,0);cl.castShadow=true;cl.shadow.mapSize.set(512,512);candle.add(cl);candle.position.set(-1.5,0,-.8);B.s.add(candle);
  B.flick=(t)=>{const f=.85+.15*Math.sin(t*13)+.07*Math.sin(t*31);cl.intensity=5*f;fl.scale.set(1,2*f,1)};return B}
S(53.0,57.8,()=>{const B=desk();const tex=paperTex(['Dear Boss,','I keep on hearing','the police have','caught me...'],0,'Jack the Ripper');const paper=mesh(new THREE.PlaneGeometry(1.46,2.0),M(0xffffff,{map:tex,roughness:.9}),0,.01,0,false);paper.rotation.x=-Math.PI/2;B.s.add(paper);
  const quill=new THREE.Group();quill.add(mesh(new THREE.CylinderGeometry(.008,.015,.5,8),M(0x1a1a1a),0,.25,0));const feather=mesh(new THREE.PlaneGeometry(.12,.45),M(0xf0ece0,{side:THREE.DoubleSide}),.05,.45,0,false);feather.rotation.z=-.2;quill.add(feather);quill.rotation.z=-.5;B.s.add(quill);
  B.s.add(mesh(new THREE.CylinderGeometry(.12,.14,.18,16),M(0x101018,{roughness:.2,metalness:.4}),1.1,.09,-.7));
  return Object.assign(B,{u(lt){B.flick(lt);const last=tex.userData.draw((lt-.1)/2.7,(lt-3.1)/1.1);const x=(last[0]/1024-.5)*1.46,z=(last[1]/1400-.5)*2.0;quill.position.set(x+.02,0,z-.02);look(B.cam,[.15+lt*.04,2.5-lt*.12,1.25-lt*.08],[0,0,lt>3?.35:-.1])}})},'letter');
// 19 parcel
function parcel(){const g=new THREE.Group();const cb=M(0x8a6a44,{roughness:.9});g.add(mesh(new THREE.BoxGeometry(1,.5,.8),cb,0,.25,0));const lid=new THREE.Group();lid.add(mesh(new THREE.BoxGeometry(1.04,.08,.84),cb,0,0,.42));lid.position.set(0,.52,-.42);g.add(lid);
  const s1=mesh(new THREE.BoxGeometry(1.06,.02,.04),M(0x3a2a1a),0,.57,0,false);g.add(s1);g.userData={lid,s1};return g}
S(57.8,61.1,()=>{const B=desk();const p=parcel();B.s.add(p);const red=new THREE.PointLight(0xff1a1a,0,3,1.5);red.position.set(0,.4,0);B.s.add(red);
  return Object.assign(B,{u(lt){B.flick(lt);const k=clamp((lt-2.2)/1.1);p.userData.lid.rotation.x=-eo(k)*.6;p.userData.s1.visible=k<=0;red.intensity=k*2.5;look(B.cam,[1.4-lt*.15,1.6-lt*.1,2.0-lt*.2],[0,.3,0])}})},'parcel');
// 20 "From hell"
S(61.1,62.9,()=>{const B=desk();const tex=paperTex(['From hell.','Mr Lusk,','Sor I send you','half the Kidne...'],0,null);const paper=mesh(new THREE.PlaneGeometry(1.46,2.0),M(0xffffff,{map:tex,roughness:.9}),0,.01,0,false);paper.rotation.x=-Math.PI/2;paper.rotation.z=.08;B.s.add(paper);const red=new THREE.PointLight(0xff2020,5,4,1.5);red.position.set(.8,.6,.6);B.s.add(red);
  return Object.assign(B,{u(lt){B.flick(lt);tex.userData.draw(.15+lt*.55,0);look(B.cam,[-.1,1.9-lt*.1,.9],[-.1,0,-.1])}})},'hell');
// 21 jar in box
S(62.9,65.0,()=>{const B=desk();const p=parcel();p.userData.lid.rotation.x=-1.9;p.userData.s1.visible=false;B.s.add(p);B.ov.intensity=5;const jar=mesh(new THREE.CylinderGeometry(.18,.18,.38,24),new THREE.MeshStandardMaterial({color:0x8a9a8a,transparent:true,opacity:.25,roughness:.3}),0,.3,0,false);B.s.add(jar);B.s.add(mesh(new THREE.SphereGeometry(.1,16,12),M(0x3a0808,{roughness:.4}),0,.26,0,false));
  const red=new THREE.PointLight(0xff1010,3,4,1.3);red.position.set(0,.6,.2);B.s.add(red);return Object.assign(B,{u(lt){B.flick(lt);red.intensity=3+1.5*Math.sin(lt*9);look(B.cam,[.3,1.1-lt*.15,1.3-lt*.2],[0,.25,0])}})},'kidney');
// 22 newspapers fly
const NEWS=['УБИЙЦА НА СВОБОДЕ','ПОТРОШИТЕЛЬ','УЖАС В УАЙТЧЕПЕЛЕ','ПЯТАЯ ЖЕРТВА','ПОЛИЦИЯ БЕССИЛЬНА'];
S(65.0,66.8,()=>{const B=base({bg:0x0c0a08,fog:.03,hemi:.6,moon:true,moonC:0xffe0b0,fov:40});const ps=[];NEWS.forEach((n,i)=>{const t=ctex(512,680,(c,w,h)=>{c.fillStyle='#e0d6b8';c.fillRect(0,0,w,h);c.fillStyle='#1b1612';c.font='bold 40px serif';c.textAlign='center';c.fillText('THE LONDON STAR',256,60);c.fillRect(30,78,452,4);c.font='900 54px Mont';const words=n.split(' ');words.forEach((wd,k)=>c.fillText(wd,256,160+k*62));for(let r=0;r<26;r++)for(let q=0;q<3;q++){c.fillStyle='rgba(40,35,25,.55)';c.fillRect(30+q*152,190+words.length*62+r*16,130*(.6+hash(r+q+i)*.4),6)}});
    const m=mesh(new THREE.PlaneGeometry(2.2,2.9),M(0xffffff,{map:t,side:THREE.DoubleSide,roughness:.9}),0,0,0,false);B.s.add(m);ps.push(m)});
  return Object.assign(B,{u(lt){look(B.cam,[0,1.6,4],[0,1.6,0]);ps.forEach((m,i)=>{const k=clamp((lt-i*.3)/1.1);m.visible=lt>i*.3;m.position.set((hash(i)-.5)*1.6,1.6+(hash(i+1)-.5)*1.2,-5+k*7.5);m.rotation.set((1-k)*2+hash(i)*.3,(hash(i+2)-.5)*.6+(1-k)*3,(hash(i+3)-.5)*.5)})}})},'news');
// 23 door bolt
S(66.8,68.3,()=>{const B=base({bg:0x050302,fog:.03,hemi:.2,moon:false,fov:36});const door=mesh(new THREE.BoxGeometry(2.2,4,.15),M(0x3a2414,{roughness:.6}),0,2,0);B.s.add(door);for(const y of[1,2.9])B.s.add(mesh(new THREE.BoxGeometry(1.8,1.4,.04),M(0x2a180c),0,y,.09,false));
  const bolt=mesh(new THREE.CylinderGeometry(.06,.06,.7,12),M(0x8a8a90,{metalness:1,roughness:.3}),.3,2.1,.2);bolt.rotation.z=Math.PI/2;B.s.add(bolt);B.s.add(mesh(new THREE.BoxGeometry(.2,.25,.1),M(0x55555a,{metalness:1}),1.0,2.1,.15));
  const cl=new THREE.PointLight(0xffa850,14,8,1.5);cl.position.set(-.5,2.4,2.0);B.s.add(cl);return Object.assign(B,{bolt,u(lt){const k=eio((lt-.3)/.35);bolt.position.x=.3+k*.55;const sh=lt>.65&&lt<.9?(1-(lt-.65)/.25)*.03:0;look(B.cam,[.7+Math.sin(lt*60)*sh,2.3,2.4-lt*.25],[.7,2.1,0])}})});
// 24 sunset, windows go dark
S(68.3,70.6,()=>{const B=nightStreet({bg:0xc86a3a,fogC:0xb86a4a,fog:.03,sky:0xffa070,gnd:0x2a1a14,hemi:1.0,moonC:0xffa060,moonI:1.6,lights:0,dark:.0});B.st.userData.lamps.forEach(l=>l.userData.set(0));
  const wins=[];B.st.traverse(o=>{if(o.material&&o.material.emissiveMap)wins.push(o)});return Object.assign(B,{u(lt){B.fogF.update(lt);wins.forEach((w,i)=>{const off=hash(i*3)*2.2;w.material.emissiveIntensity=lt>off?0:1.6});look(B.cam,[0,2.5,6-lt*.8],[0,2.2,-30])}})});
// 25 POV walk home
S(70.6,73.5,()=>{const B=nightStreet({lights:3,fog:.05});return Object.assign(B,{u(lt){B.fogF.update(lt);const z=8-lt*1.4;look(B.cam,[Math.sin(lt*4)*.04,1.65+Math.abs(Math.sin(lt*4))*.04,z],[0,1.6,z-10])}})});
// 26 clock strikes 12
S(73.5,75.8,()=>{const B=base({bg:0x0a1220,fogC:0x16243a,fog:.01,hemi:.6,fov:28});const ct=clockTower();B.s.add(ct);return Object.assign(B,{u(lt){const k=clamp(lt/.8);const mins=59+k;ct.userData.mh.rotation.z=-mins/60*Math.PI*2;ct.userData.hh.rotation.z=-(11+mins/60)/12*Math.PI*2;const sh=lt>.8&&lt<1.3?(1.3-lt)*.4:0;look(B.cam,[Math.sin(lt*70)*sh,24.5,12-lt*.8],[0,24.5,0]);ct.userData.face.material.emissiveIntensity=lt>.8?.25+Math.max(0,1-(lt-.8)*2)*.8:.25}})},'midnight');
// 27 rule broken
S(75.8,77.3,()=>{const B=nightStreet({lights:2,fog:.05});return Object.assign(B,{u(lt){B.fogF.update(lt);look(B.cam,[0,1.65,3.5],[0,1.7,-10])}})},'broken');
// 28 lamp above dies
S(77.3,79.3,()=>{const B=nightStreet({lights:3,fog:.04});const lp=B.st.userData.lamps[0];return Object.assign(B,{u(lt){B.fogF.update(lt);const I=lt<.5?1:lt<1.3?(hash(Math.floor(lt*22))>.45?1:.05):0;lp.userData.set(I);look(B.cam,[-2.3,1.6,3.2],[-4,3.9,2])}})});
// 29 steps behind: look back
S(79.3,81.4,()=>{const B=nightStreet({lights:1,fog:.06,dark:.8});B.st.userData.lamps[0].userData.set(0);const r=ripper();r.rotation.y=Math.PI;B.s.add(r);
  return Object.assign(B,{u(lt){B.fogF.update(lt);const turn=eio((lt-.3)/.7);const yaw=turn*Math.PI;const p=new THREE.Vector3(0,1.65,0);B.cam.position.copy(p);B.cam.lookAt(Math.sin(yaw)*10,1.6,-Math.cos(yaw)*10);r.position.set(.4,0,9-lt*.8)}})});
// 30 run
S(81.4,83.6,()=>{const B=nightStreet({lights:1,fog:.06,dark:.8});return Object.assign(B,{u(lt){B.fogF.update(lt);const z=-lt*4.2;const b=Math.sin(lt*14);look(B.cam,[b*.06,1.6+Math.abs(b)*.08,z],[b*.2,1.5,z-10]);B.cam.rotation.z+=b*.03}})});
// 31 corner -> dead end
function deadEnd(){const B=base({bg:0x05070b,fog:.025,hemi:.6,moonI:2.2,shadow:true,fov:44});const bl=new THREE.PointLight(0x7a90c0,6,12,1.4);bl.position.set(0,5,-3);B.s.add(bl);const tex=brickTex(4,3);const wm=M(0xffffff,{map:tex,roughness:.92});
  B.s.add(mesh(new THREE.BoxGeometry(3.6,7,.4),wm,0,3.5,-7));B.s.add(mesh(new THREE.BoxGeometry(.4,7,10),wm,-1.8,3.5,-2));B.s.add(mesh(new THREE.BoxGeometry(.4,7,10),wm,1.8,3.5,-2));
  const g=mesh(new THREE.PlaneGeometry(4,12),M(0xffffff,{map:cobbleTex(3,8),roughness:.3,metalness:.4}),0,0,-2,false);g.rotation.x=-Math.PI/2;B.s.add(g);const lp=gasLamp(0,false);lp.position.set(1.3,0,-5);B.s.add(lp);B.fogF=fogField(B.s,10,[3.4,10],{op:.07,y:.3,h:2,z0:2});return B}
S(83.6,87.7,()=>{const B=deadEnd();return Object.assign(B,{u(lt){B.fogF.update(lt);const turn=1-eio(lt/.7);const z=2.5-eio(lt/3.2)*6.5;B.cam.position.set(Math.sin(lt*10)*.03*(lt<3?1:0),1.6,z);B.cam.lookAt(-turn*8,1.6,z-8+turn*6)}})},'deadend');
// 32 silence
S(87.7,90.2,()=>{const B=deadEnd();return Object.assign(B,{u(lt){B.fogF.update(lt);look(B.cam,[0,1.6,-3.6-lt*.15],[0,1.8,-7])}})});
// 33 whisper, face
S(90.2,95.4,()=>{const B=deadEnd();const r=ripper({eyeI:1.4});B.s.add(r);const rim=new THREE.PointLight(0x9ab0ff,5,5,1.5);B.s.add(rim);
  return Object.assign(B,{r,u(lt){B.fogF.update(lt);const turn=eio((lt-.4)/2.6);const yaw=turn*Math.PI*.5;const cp=new THREE.Vector3(0,1.6,-4.2);B.cam.position.copy(cp);B.cam.lookAt(cp.x+Math.sin(yaw)*5,1.65,cp.z-Math.cos(yaw)*5);
    r.position.set(1.45,-.8,-4.1);r.lookAt(0,-.8,-4.2);rim.position.set(.8,2,-3.6);const flare=lt>2.1?1+Math.min(1.5,(lt-2.1)*2):1;r.userData.eyes.forEach(e=>e.material.emissiveIntensity=1.4*flare)}})},'face');
export {SHOTS,TS};
