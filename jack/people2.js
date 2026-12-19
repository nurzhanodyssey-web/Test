import * as THREE from 'three';
import {M,E,mesh,ctex,hash} from './kit.js';
const V3=(x,y,z)=>new THREE.Vector3(x,y,z);
function tubeM(pts,r,mat,seg=24,rad=8){const cu=new THREE.CatmullRomCurve3(pts.map(p=>V3(...p)));const g=new THREE.TubeGeometry(cu,seg,r,rad,false);
  // taper ends
  const pos=g.attributes.position;const n=(seg+1);for(let i=0;i<=seg;i++){const tp=Math.sin(Math.PI*i/seg)**.5;const c=cu.getPointAt(i/seg);for(let j=0;j<=rad;j++){const k=i*(rad+1)+j;const v=V3(pos.getX(k),pos.getY(k),pos.getZ(k)).sub(c).multiplyScalar(.35+.65*tp).add(c);pos.setXYZ(k,v.x,v.y,v.z)}}g.computeVertexNormals();const m=new THREE.Mesh(g,mat);m.castShadow=false;return m}
function skinMat(c){return new THREE.MeshPhysicalMaterial({color:c,roughness:.5,sheen:.8,sheenColor:new THREE.Color(0xff9a80),sheenRoughness:.5,clearcoat:.12,clearcoatRoughness:.6})}
function skinTex(base,blush){return ctex(1024,512,(c,w,h)=>{c.fillStyle=base;c.fillRect(0,0,w,h);
  // subtle pores/mottling
  for(let i=0;i<1400;i++){c.fillStyle=`rgba(${hash(i)>.5?120:255},${hash(i)>.5?60:200},${hash(i)>.5?50:180},${.025+hash(i+1)*.03})`;c.beginPath();c.arc(hash(i+2)*w,hash(i+3)*h,2+hash(i+4)*7,0,7);c.fill()}
  const fx=w*.25,fy=h*.5;// face centre
  for(const s of[-1,1]){const g=c.createRadialGradient(fx+s*70,fy+28,0,fx+s*70,fy+28,70);g.addColorStop(0,`rgba(235,110,100,${blush})`);g.addColorStop(1,'rgba(235,110,100,0)');c.fillStyle=g;c.fillRect(fx+s*70-80,fy-50,160,160)}
  const g2=c.createRadialGradient(fx,fy+20,0,fx,fy+20,40);g2.addColorStop(0,'rgba(220,120,100,.18)');g2.addColorStop(1,'rgba(220,120,100,0)');c.fillStyle=g2;c.fillRect(fx-50,fy-20,100,80);
  // under-eye soft shade
  for(const s of[-1,1]){const g=c.createRadialGradient(fx+s*48,fy-2,0,fx+s*48,fy-2,34);g.addColorStop(0,'rgba(120,70,60,.16)');g.addColorStop(1,'rgba(120,70,60,0)');c.fillStyle=g;c.fillRect(fx+s*48-40,fy-40,80,80)}})}
export function surfZ(x,y){const ny=y/.275;let z=Math.sqrt(Math.max(0,.0625-x*x-(y/1.1)**2));if(Math.abs(ny)<.35)z*=.95;if(ny>.25)z*=.97;return z}
function headGeo(o){const g=new THREE.SphereGeometry(.25,96,72);const p=g.attributes.position;const v=new THREE.Vector3();
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);let {x,y,z}=v;const ny=y/.25,nz=z/.25,nx=x/.25;
    y*=1.1;
    if(nz<0)z*=.9;                                   // flatter back
    if(ny<-.15){const k=Math.min(1,(-ny-.15)/.85);x*=1-.32*k*(o.jaw??1);z=z*(1-.08*k)+(nz>0?.02*k:0)} // tapered jaw + chin forward
    if(nz>.35&&Math.abs(ny)<.35){z*=.95}            // flatter mid-face
    if(Math.abs(ny+.05)<.2&&Math.abs(nx)>.55&&nz>0)x*=1.03; // cheekbones
    if(ny>.25&&nz>.3)z*=.97;                         // forehead
    if(nz>.5){const d=Math.exp(-((x/.03)**2)-(((y/1.1)+.01)/.07)**2);z+=.03*d;const t=Math.exp(-((x/.035)**2)-(((y/1.1)+.045)/.03)**2);z+=.012*t}
    p.setXYZ(i,x,y,z)}
  g.computeVertexNormals();return g}
export function person2(o={}){
  const g=new THREE.Group();const skinC=o.skin??0xe7bf9c;
  const sTex=skinTex(o.skinHex||'#e7bf9c',o.blush??.22);const skin=skinMat(0xffffff);skin.map=sTex;
  const hTex=ctex(512,512,(c,w,h)=>{c.fillStyle='#777';c.fillRect(0,0,w,h);for(let i=0;i<1600;i++){const x=hash(i)*w,v=hash(i+1);c.strokeStyle=`rgba(${v>.5?255:0},${v>.5?255:0},${v>.5?255:0},${.08+hash(i+2)*.12})`;c.lineWidth=1+hash(i+3)*2;c.beginPath();c.moveTo(x,0);c.bezierCurveTo(x+10,h*.3,x-10,h*.7,x+hash(i+4)*20-10,h);c.stroke()}});const hairM=new THREE.MeshPhysicalMaterial({color:o.hair??0x141418,map:hTex,roughness:.62,sheen:.5,sheenColor:new THREE.Color(0x3a3a50),sheenRoughness:.5});
  const cloth=c=>new THREE.MeshStandardMaterial({color:c,roughness:.82});
  const top=cloth(o.top??0x3a4a3e),pants=cloth(o.pants??0x1c1e24);
  // ---- body (lathe torso) ----
  const torsoPts=[[0,.82],[.2,.82],[.22,.95],[.21,1.1],[.235,1.26],[.27,1.38],[.25,1.45],[.12,1.5],[0,1.51]];
  const torso=new THREE.Mesh(new THREE.LatheGeometry(torsoPts.map(q=>new THREE.Vector2(q[0],q[1])),48),top);torso.scale.set(1,1,.68);torso.castShadow=true;torso.receiveShadow=true;g.add(torso);
  if(o.skirt){const sk=new THREE.Mesh(new THREE.LatheGeometry([[0,.42],[.3,.42],[.26,.7],[.215,.92],[0,.92]].map(q=>new THREE.Vector2(q[0],q[1])),48),cloth(o.skirt));sk.scale.set(1,1,.75);sk.castShadow=true;g.add(sk)}
  const collar=mesh(new THREE.CylinderGeometry(.085,.1,.07,24,1,true),cloth(o.collar??o.top??0x3a4a3e),0,1.53,0);collar.material.side=THREE.DoubleSide;g.add(collar);
  if(o.suit){for(let i=0;i<5;i++)g.add(mesh(new THREE.SphereGeometry(.012,10,8),M(0x2a2a2a,{roughness:.3}),0,1.42-i*.11,.165,false));for(const s of[-1,1]){g.add(mesh(new THREE.BoxGeometry(.11,.08,.012),cloth(o.top),s*.11,1.32,.162,false));g.add(mesh(new THREE.BoxGeometry(.12,.012,.016),cloth(0x2a362c),s*.11,1.36,.164,false))}}
  if(o.badge){const b=new THREE.Group();b.add(mesh(new THREE.BoxGeometry(.045,.03,.01),E(0xd42020,.6),0,0,0,false));b.add(mesh(new THREE.CircleGeometry(.009,12),M(0xe8c060,{metalness:.9,roughness:.25}),0,0,.006,false));b.position.set(-.11,1.4,.165);g.add(b)}
  if(o.blouse){g.add(mesh(new THREE.ConeGeometry(.06,.1,3),cloth(0xf4f2ee),0,1.46,.15,false))}
  // legs + shoes
  for(const s of[-1,1]){const l=mesh(new THREE.CylinderGeometry(.075,.06,.82,20),o.skirt?skin:pants,s*.1,.43,0);g.add(l);const sh=mesh(new THREE.SphereGeometry(.075,16,12),M(0x101012,{roughness:.35}),s*.1,.04,.05);sh.scale.set(1,.6,1.7);g.add(sh)}
  // arms
  const arms=[];for(const s of[-1,1]){const a=new THREE.Group();a.position.set(s*.25,1.42,0);
    const up=mesh(new THREE.CapsuleGeometry(.058,.26,8,16),top,0,-.17,0);a.add(up);const fore=new THREE.Group();fore.position.set(0,-.34,0);fore.add(mesh(new THREE.CapsuleGeometry(.05,.24,8,16),top,0,-.14,0));
    const hand=new THREE.Group();hand.position.set(0,-.33,0);const palm=mesh(new THREE.SphereGeometry(.052,20,14),skin,0,0,0);palm.scale.set(.75,1.1,.45);hand.add(palm);const th=mesh(new THREE.CapsuleGeometry(.016,.04,4,8),skin,s*-.03,.0,.02);th.rotation.z=s*.6;hand.add(th);const fg=mesh(new THREE.SphereGeometry(.045,16,12),skin,0,-.06,0);fg.scale.set(.75,.9,.45);hand.add(fg);fore.add(hand);
    a.add(fore);a.rotation.z=s*.06;g.add(a);arms.push({a,fore})}
  // neck
  g.add(mesh(new THREE.CylinderGeometry(.055,.065,.16,24),skin,0,1.58,0));
  // ---- head ----
  const head=new THREE.Group();head.position.set(0,1.78,.01);head.scale.setScalar(o.headScale??.86);g.add(head);
  const skull=new THREE.Mesh(headGeo(o),skin);skull.castShadow=true;skull.receiveShadow=true;head.add(skull);
  for(const s of[-1,1]){const ear=mesh(new THREE.SphereGeometry(.045,20,14),skin,s*.228,.0,-.02);ear.scale.set(.4,1.05,.7);ear.rotation.y=s*.3;head.add(ear)}
  // eyes: almond, monolid, lash line
  const eyes=[];const irisC=o.iris??0x1e140e;
  for(const s of[-1,1]){const eg=new THREE.Group();eg.position.set(s*.072,.035,surfZ(s*.072,.035)-.022);eg.rotation.z=s*-.08;eg.rotation.y=s*.12;
    const ball=mesh(new THREE.SphereGeometry(.038,32,24),M(0xeae6df,{roughness:.25}),0,0,0,false);eg.add(ball);
    const ir=mesh(new THREE.SphereGeometry(.023,32,24),new THREE.MeshPhysicalMaterial({color:irisC,roughness:.15,clearcoat:1}),0,0,.026,false);ir.scale.set(1,1,.45);eg.add(ir);
    const pu=mesh(new THREE.SphereGeometry(.011,16,12),M(0x020202,{roughness:.1}),0,0,.033,false);pu.scale.set(1,1,.35);eg.add(pu);
    const hl=mesh(new THREE.SphereGeometry(.004,8,6),E(0xffffff,1.0),-.007,.009,.037,false);eg.add(hl);
    const lidU=mesh(new THREE.SphereGeometry(.041,32,16,0,Math.PI*2,0,Math.PI*.5),skin,0,0,0,false);lidU.rotation.x=-.55+(o.lidU??0);eg.add(lidU);
    const lidL=mesh(new THREE.SphereGeometry(.0405,32,16,0,Math.PI*2,Math.PI*.5,Math.PI*.5),skin,0,0,0,false);lidL.rotation.x=.75;eg.add(lidL);
    const lash=tubeM([[-s*.036,-.004,.012],[-s*.02,.014,.03],[0,.018,.036],[s*.02,.013,.031],[s*.04,.002,.012]],.0035,M(0x0a0a0a,{roughness:.6}),20,6);eg.add(lash);
    eg.scale.set(1.08,.78,1);head.add(eg);eyes.push({eg,lidU,lash,ir,pu,hl})}
  // brows (straighter for men, thin arch for women)
  const browM=M(o.hair??0x0c0c10,{roughness:.8});const brows=[];
  for(const s of[-1,1]){const P=(x,y)=>[x,y,surfZ(x,y)+.001];const b=o.female?tubeM([P(s*.03,.088),P(s*.075,.1),P(s*.12,.088)],.0055,browM):tubeM([P(s*.028,.086),P(s*.075,.094),P(s*.125,.085)],.009,browM);head.add(b);brows.push(b)}
  // nose: low bridge, soft tip, alae
    const tip=mesh(new THREE.SphereGeometry(.022,24,16),skin,0,-.05,surfZ(0,-.05)+.022,false);tip.scale.set(1.1,.85,.8);head.add(tip);
  for(const s of[-1,1]){const al=mesh(new THREE.SphereGeometry(.015,16,12),skin,s*.024,-.057,surfZ(s*.024,-.057)+.008,false);al.scale.set(1,.8,.8);head.add(al);head.add(mesh(new THREE.SphereGeometry(.0055,8,6),M(0x3a1810),s*.012,-.068,surfZ(s*.012,-.068)+.024,false))}
  // lips
  const lipM=new THREE.MeshPhysicalMaterial({color:o.lip??0xb86a62,roughness:.35,clearcoat:.4});const mouth=new THREE.Group();mouth.position.set(0,-.112,surfZ(0,-.112)-.004);head.add(mouth);
  const sm=o.smile??0;const up=tubeM([[-.038,sm*.012,0],[-.016,.006,.012],[0,.003,.014],[.016,.006,.012],[.038,sm*.012,0]],.0075,lipM);mouth.add(up);
  const lowG=new THREE.Group();mouth.add(lowG);const lo=tubeM([[-.034,-.002+sm*.01,0],[-.014,-.012-sm*.004,.011],[0,-.014-sm*.005,.013],[.014,-.012-sm*.004,.011],[.034,-.002+sm*.01,0]],.0095,lipM);lowG.add(lo);
  const inner=mesh(new THREE.SphereGeometry(.03,16,12),M(0x2a0a0a,{roughness:.9}),0,-.006,.002,false);inner.scale.set(1.1,.02,.35);mouth.add(inner);
  const teeth=mesh(new THREE.BoxGeometry(.04,.008,.01),M(0xf2efe6,{roughness:.3}),0,-.002,.004,false);teeth.visible=false;mouth.add(teeth);
  // ---- hair ----
  const hs=o.hairStyle??'short';
  const cap=(sx,sy,sz,thetaLen,rx=-.25,py=.035)=>{const c=mesh(new THREE.SphereGeometry(.262,64,32,0,Math.PI*2,0,Math.PI*thetaLen),hairM,0,py,-.012,false);c.scale.set(sx,sy,sz);c.rotation.x=rx;head.add(c);return c};
  if(hs==='short'){cap(1.0,1.1,1.03,.44);for(let i=0;i<14;i++){const x=-.14+i*.021;const y0=.16+Math.abs(x)*.1;head.add(tubeM([[x-.02,.26,.06],[x,.22,.16],[x+.03,y0,surfZ(x+.03,y0)+.012]],.014,hairM,16,8))}
    for(const s of[-1,1]){const sd=mesh(new THREE.SphereGeometry(.255,32,16,s>0?0:Math.PI,Math.PI,Math.PI*.3,Math.PI*.28),hairM,0,.03,-.03,false);sd.scale.set(1.03,1.05,.95);sd.rotation.y=Math.PI/2*s;head.add(sd)}}
  if(hs==='bob'){cap(1.03,1.13,1.05,.5,-.15);for(let i=0;i<16;i++){const x=-.15+i*.02;head.add(tubeM([[x,.26,.08],[x+.004,.19,.19],[x+.006,.12,surfZ(x,.12)+.012]],.013,hairM,16,8))}
    for(const s of[-1,1])for(let i=0;i<7;i++){const z=.12-i*.055;head.add(tubeM([[s*.24,.2,z],[s*.27,.0,z-.01],[s*.25,-.15,z-.02]],.03,hairM,16,8))}
    for(let i=0;i<7;i++){const x=-.18+i*.06;head.add(tubeM([[x,.18,-.22],[x*1.1,-.02,-.26],[x,-.14,-.22]],.035,hairM,16,8))}}
  if(hs==='bun'){cap(1.02,1.1,1.04,.52,-.18);const bun=mesh(new THREE.SphereGeometry(.08,24,16),hairM,0,.08,-.27,false);head.add(bun);for(let i=0;i<6;i++){const x=-.12+i*.048;head.add(tubeM([[0,.26,.05],[x*.8,.2,.18],[x,.14,.2]],.018,hairM,16,8))}}
  if(o.grey){hairM.color.set(0x8a8a90);browM.color.set(0x6a6a70)}
  if(o.cap){const c=mesh(new THREE.CylinderGeometry(.27,.255,.1,40),cloth(o.cap),0,.22,-.01);head.add(c);const tp=mesh(new THREE.CylinderGeometry(.3,.27,.03,40),cloth(o.cap),0,.28,-.01);head.add(tp);const v=mesh(new THREE.CylinderGeometry(.27,.27,.015,40,1,false,-Math.PI*.42,Math.PI*.84),M(0x111111,{roughness:.3}),0,.18,.05);head.add(v);head.add(mesh(new THREE.SphereGeometry(.025,12,8),E(0xff2020,.8),0,.23,.26,false))}
  head.traverse(m=>{if(m.isMesh&&m!==skull)m.castShadow=false});
  const ud={head,eyes,brows,mouth,lowG,inner,teeth,arms,
    look(x,y){eyes.forEach(e=>{e.ir.position.set(x*.012,y*.008,.026);e.pu.position.set(x*.013,y*.009,.033);e.hl.position.set(x*.013-.007,y*.009+.009,.037)})},
    blink(v){eyes.forEach(e=>{e.lidU.rotation.x=-.55+(o.lidU??0)+v*1.05;e.lash.rotation.x=v*.55;e.lash.position.y=-v*.02})},
    talk(v){lowG.position.y=-v*.02;inner.scale.set(1.1,.02+v*.55,.35);teeth.visible=v>.25},
    brow(inner,outer=0){brows.forEach((b,i)=>{const s=i?1:-1;b.rotation.z=s*-inner*.18;b.position.y=inner*.006+outer*.004})}};
  g.userData=ud;ud.look(0,0);return g}
