import * as THREE from 'three';
import {M,E,mesh,ctex,hash} from './kit.js';
function skinM(c){return new THREE.MeshPhysicalMaterial({color:c,roughness:.55,sheen:.6,sheenColor:new THREE.Color(0xffc8b0),sheenRoughness:.6,clearcoat:.08})}
function stripeTex(a,b,n){return ctex(256,256,(c,w,h)=>{c.fillStyle=a;c.fillRect(0,0,w,h);c.fillStyle=b;for(let i=0;i<n;i++)c.fillRect(0,i*h/n,w,h/n/2)})}
function tube(pts,r,mat){const curve=new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)));const m=new THREE.Mesh(new THREE.TubeGeometry(curve,20,r,8,false),mat);m.castShadow=true;return m}
/* stylised-realistic character with a real face */
export function person(o={}){
  const g=new THREE.Group();const skinC=o.skin??0xe8b48e;const skin=skinM(skinC);const hairC=o.hair??0x1a1412;const hairM=M(hairC,{roughness:.75});
  const shirtM=o.stripes?M(0xffffff,{map:stripeTex(o.shirtA||'#f2f2f2',o.shirtB||'#2a3a6a',14),roughness:.85}):M(o.shirt??0x6a7a8a,{roughness:.85});
  const pantsM=M(o.pants??0x22242a,{roughness:.8});
  // legs
  if(o.legs!==false)for(const s of[-1,1]){g.add(mesh(new THREE.CapsuleGeometry(.11,.62,6,14),pantsM,s*.13,.44,0));g.add(mesh(new THREE.BoxGeometry(.17,.09,.3),M(0x141414,{roughness:.4}),s*.13,.05,.05))}
  // torso
  const torso=mesh(new THREE.CapsuleGeometry(.27,.42,10,24),shirtM,0,1.1,0);torso.scale.set(1.05,1,.72);g.add(torso);
  if(o.jacket){const j=mesh(new THREE.CapsuleGeometry(.285,.43,10,24),M(o.jacket,{roughness:.7}),0,1.1,-.005);j.scale.set(1.08,1.01,.74);g.add(j);const col=mesh(new THREE.CylinderGeometry(.11,.14,.09,20),M(o.jacket,{roughness:.7}),0,1.48,0);g.add(col);for(let i=0;i<4;i++)g.add(mesh(new THREE.SphereGeometry(.018,8,6),M(0xd8c07a,{metalness:.8,roughness:.3}),0,1.32-i*.11,.205,false))}
  if(o.suspenders)for(const s of[-1,1]){const t=mesh(new THREE.BoxGeometry(.05,.62,.02),M(0x5a3418),s*.12,1.12,.2,false);g.add(t)}
  if(o.badge){g.add(mesh(new THREE.CylinderGeometry(.03,.03,.01,16),E(0xff3030,1.2),-.13,1.33,.21,false).rotateX(Math.PI/2))}
  // arms
  const arms=[];for(const s of[-1,1]){const a=new THREE.Group();a.position.set(s*.33,1.38,0);const up=mesh(new THREE.CapsuleGeometry(.075,.32,6,12),o.jacket?M(o.jacket,{roughness:.7}):shirtM,0,-.2,0);a.add(up);
    const fore=new THREE.Group();fore.position.set(0,-.4,0);fore.add(mesh(new THREE.CapsuleGeometry(.068,.28,6,12),o.jacket?M(o.jacket,{roughness:.7}):shirtM,0,-.17,0));const hand=mesh(new THREE.SphereGeometry(.07,16,12),skin,0,-.36,0);hand.scale.set(.9,1.1,.7);fore.add(hand);a.add(fore);a.rotation.z=s*.08;g.add(a);arms.push({a,fore})}
  // neck + head
  g.add(mesh(new THREE.CylinderGeometry(.075,.085,.14,16),skin,0,1.55,0));
  const head=new THREE.Group();head.position.set(0,1.82,0);g.add(head);const hs=o.headScale??1;head.scale.setScalar(hs);
  const skull=mesh(new THREE.SphereGeometry(.26,48,36),skin,0,0,0);skull.scale.set(.93,1.05,.95);head.add(skull);
  const jaw=mesh(new THREE.SphereGeometry(.2,32,24),skin,0,-.1,.035);jaw.scale.set(1.0,.8,.95);head.add(jaw);
  for(const s of[-1,1]){const ear=mesh(new THREE.SphereGeometry(.055,16,12),skin,s*.235,-.005,-.01);ear.scale.set(.45,1,.75);head.add(ear)}
  // eyes
  const eyes=[];const irisC=o.iris??0x3a2a1a;
  for(const s of[-1,1]){const eg=new THREE.Group();eg.position.set(s*.085,.03,.205);
    const sc=mesh(new THREE.SphereGeometry(.052,32,24),M(0xe9e4da,{roughness:.35}),0,0,0,false);eg.add(sc);
    const ir=mesh(new THREE.SphereGeometry(.027,24,16),M(irisC,{roughness:.3}),0,0,.04,false);ir.scale.set(1,1,.5);eg.add(ir);
    const pu=mesh(new THREE.SphereGeometry(.0135,16,12),M(0x050505,{roughness:.2}),0,0,.047,false);pu.scale.set(1,1,.4);eg.add(pu);
    const hl=mesh(new THREE.SphereGeometry(.0045,8,6),E(0xffffff,1.2),-.008,.01,.052,false);eg.add(hl);
    const lid=mesh(new THREE.SphereGeometry(.056,32,16,0,Math.PI*2,0,Math.PI*.5),skin,0,0,0,false);lid.rotation.x=-.9+(o.lid??0);eg.add(lid);
    head.add(eg);eyes.push({eg,lid,ir,pu,hl})}
  // brows
  const browM=M(hairC,{roughness:.8});const brows=[];for(const s of[-1,1]){const b=tube([[s*.03,.1,.225],[s*.085,.115+(o.browArch??.01),.23],[s*.14,.095,.205]],.011,browM);head.add(b);brows.push(b)}
  // nose
  const nose=mesh(new THREE.SphereGeometry(.038,20,14),skin,0,-.04,.245);nose.scale.set(.85,1,1.05);head.add(nose);for(const s of[-1,1])head.add(mesh(new THREE.SphereGeometry(.018,10,8),skin,s*.028,-.062,.235));
  // mouth
  const mouthG=new THREE.Group();mouthG.position.set(0,-.125,.225);head.add(mouthG);const lipM=M(o.lip??0x9a4a44,{roughness:.4});
  const mouth=new THREE.Mesh(new THREE.TorusGeometry(.045,.009,8,24,Math.PI),lipM);mouth.rotation.z=Math.PI;mouth.scale.set(1,o.smile??.35,1);mouthG.add(mouth);
  const mopen=mesh(new THREE.SphereGeometry(.035,16,12),M(0x2a0808),0,-.01,-.005,false);mopen.scale.set(1.1,0.01,.4);mouthG.add(mopen);
  // cheeks blush
  const blush=new THREE.MeshBasicMaterial({color:0xff6a6a,transparent:true,opacity:.18,depthWrite:false});for(const s of[-1,1]){const b=new THREE.Mesh(new THREE.CircleGeometry(.04,20),blush);b.position.set(s*.135,-.055,.2);b.rotation.y=s*.6;head.add(b)}
  if(o.stubble){const st=mesh(new THREE.SphereGeometry(.205,32,24,0,Math.PI*2,Math.PI*.55,Math.PI*.4),new THREE.MeshStandardMaterial({color:0x2a2420,transparent:true,opacity:.35,roughness:1}),0,-.1,.04,false);head.add(st)}
  // hair
  const hs2=o.hairStyle??'short';
  if(hs2==='short'||hs2==='side'||hs2==='kim'){const cap=mesh(new THREE.SphereGeometry(.272,40,24,0,Math.PI*2,0,Math.PI*.5),hairM,0,.01,-.01);cap.scale.set(.97,hs2==='kim'?1.25:1.05,1.0);cap.rotation.x=-.25;cap.position.set(0,.045,-.02);head.add(cap);
    if(hs2==='side'||hs2==='kim'){const fr=mesh(new THREE.SphereGeometry(.12,24,16),hairM,-.07,.2,.13);fr.scale.set(1.5,.55,.8);head.add(fr)}
    if(hs2==='kim')for(const s of[-1,1]){const sd=mesh(new THREE.BoxGeometry(.02,.12,.18),skinM(0xd8a888),s*.245,.0,-.02);head.add(sd)}}
  if(hs2==='curly'){for(let i=0;i<46;i++){const th=hash(i)*Math.PI*2,ph=hash(i+50)*Math.PI*.45;const r=.27;const x=Math.sin(ph)*Math.cos(th)*r,y=Math.cos(ph)*r*1.02,z=Math.sin(ph)*Math.sin(th)*r;if(z>.17&&y<.12)continue;head.add(mesh(new THREE.SphereGeometry(.05,10,8),hairM,x*.98,y+.02,z-.01))}}
  if(hs2==='bun'){const cap=mesh(new THREE.SphereGeometry(.272,40,24,0,Math.PI*2,0,Math.PI*.55),hairM,0,.01,-.01);cap.scale.set(.98,1.05,1.0);cap.rotation.x=-.22;cap.position.set(0,.04,-.02);head.add(cap);head.add(mesh(new THREE.SphereGeometry(.09,16,12),hairM,0,.12,-.26))}
  if(o.cap){const c=mesh(new THREE.CylinderGeometry(.27,.25,.14,32),M(o.cap,{roughness:.7}),0,.24,-.01);head.add(c);const v=mesh(new THREE.CylinderGeometry(.3,.3,.02,32,1,false,-Math.PI*.55,Math.PI*1.1),M(0x111111,{roughness:.4}),0,.18,.06);head.add(v);head.add(mesh(new THREE.SphereGeometry(.03,10,8),E(0xff2020,1),0,.25,.26,false))}
  if(o.glasses){const gm=M(0x111111,{metalness:.6,roughness:.3});for(const s of[-1,1]){const r=new THREE.Mesh(new THREE.TorusGeometry(.055,.006,8,24),gm);r.position.set(s*.085,.03,.255);head.add(r)}}
  head.traverse(m=>{if(m.isMesh)m.castShadow=false});
  g.userData={head,eyes,brows,mouth,mopen,arms,
    look(x,y){eyes.forEach(e=>{e.ir.position.set(x*.014,y*.011,.04);e.pu.position.set(x*.015,y*.012,.047);e.hl.position.set(x*.015-.008,y*.012+.01,.052)})},
    blink(v){eyes.forEach(e=>e.lid.rotation.x=-.9+(o.lid??0)+v*1.25)},
    talk(v){mopen.scale.set(1.1,Math.max(.01,v),.4);mouth.position.y=-v*.02},
    brow(v){brows.forEach((b,i)=>{b.rotation.z=(i?1:-1)*v*.25;b.position.y=Math.abs(v)*.006})}};
  return g}
