import * as THREE from 'three';
export {THREE};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
export const sm=x=>{x=clamp(x);return x*x*(3-2*x)},eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)},eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export const hash=i=>{let x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const noise1=(t,s=0)=>{const i=Math.floor(t),f=t-i;return lerp(hash(i+s*17.3),hash(i+1+s*17.3),sm(f))*2-1};
export const M=(color,o={})=>new THREE.MeshStandardMaterial(Object.assign({color,roughness:.7,metalness:0},o));
export const E=(color,i=2)=>new THREE.MeshStandardMaterial({color,emissive:color,emissiveIntensity:i});
export function mesh(geo,mat,x=0,y=0,z=0,cast=true){const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=cast;m.receiveShadow=true;return m}
export function ctex(w,h,draw,rep){const cv=document.createElement('canvas');cv.width=w;cv.height=h;const c=cv.getContext('2d');draw(c,w,h);const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep[0],rep[1])}t.anisotropy=4;t.userData={cv,c};return t}
/* ---------- textures ---------- */
const TX={};
export function brickTex(rx,ry,tint){const key='b'+(tint||'');if(!TX[key])TX[key]=ctex(512,512,(c,w,h)=>{c.fillStyle='#1a120f';c.fillRect(0,0,w,h);for(let r=0;r<16;r++)for(let k=-1;k<9;k++){const x=k*64+(r%2?32:0),y=r*32,v=hash(r*31+k*7);const base=tint==='grey'?[70,66,64]:[92,48,38];c.fillStyle=`rgb(${base[0]*(.6+v*.5)|0},${base[1]*(.6+v*.5)|0},${base[2]*(.6+v*.5)|0})`;c.fillRect(x+3,y+3,58,26);c.fillStyle='rgba(0,0,0,.15)';c.fillRect(x+3,y+22,58,7)}for(let i=0;i<60;i++){c.fillStyle=`rgba(0,0,0,${.05+hash(i)*.12})`;c.beginPath();c.arc(hash(i+3)*w,hash(i+5)*h,10+hash(i+7)*50,0,7);c.fill()}});const t=TX[key].clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);return t}
export function cobbleTex(rx,ry){if(!TX.cob)TX.cob=ctex(512,512,(c,w,h)=>{c.fillStyle='#0c0c0e';c.fillRect(0,0,w,h);for(let r=0;r<16;r++)for(let k=0;k<16;k++){const x=k*32+(r%2?16:0)+hash(r*9+k)*4,y=r*32+hash(r+k*3)*4,v=hash(r*17+k*5);c.fillStyle=`rgb(${40+v*35|0},${40+v*33|0},${44+v*30|0})`;c.beginPath();c.ellipse(x+15,y+15,13,12,0,0,7);c.fill();c.fillStyle='rgba(255,255,255,.06)';c.beginPath();c.ellipse(x+12,y+11,6,4,0,0,7);c.fill()}});const t=TX.cob.clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);return t}
export function softTex(){if(!TX.soft)TX.soft=ctex(128,128,(c,w,h)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)});return TX.soft}
export function winTex(lit,seed){const k='w'+(lit?1:0)+'_'+(seed%4);if(!TX[k])TX[k]=ctex(128,192,(c,w,h)=>{c.fillStyle='#120c08';c.fillRect(0,0,w,h);const g=c.createLinearGradient(0,0,0,h);if(lit){g.addColorStop(0,'#ffd590');g.addColorStop(1,'#c8782a')}else{g.addColorStop(0,'#10151c');g.addColorStop(1,'#06080a')}c.fillStyle=g;c.fillRect(10,10,w-20,h-20);if(lit&&seed%4===1){c.fillStyle='rgba(30,10,5,.7)';c.beginPath();c.arc(64,90,22,0,7);c.fill();c.fillRect(38,108,52,80)}if(lit&&seed%4===2){c.fillStyle='rgba(120,30,20,.55)';c.fillRect(10,10,40,h-20);c.fillRect(w-50,10,40,h-20)}c.fillStyle='#120c08';c.fillRect(w/2-4,10,8,h-20);c.fillRect(10,h/2-4,w-20,8)});return TX[k]}
/* ---------- props ---------- */
export function gasLamp(on=1,light=false){const g=new THREE.Group();const dark=M(0x0c0d0f,{metalness:.6,roughness:.4});
  g.add(mesh(new THREE.CylinderGeometry(.07,.11,3.6,12),dark,0,1.8,0));g.add(mesh(new THREE.CylinderGeometry(.18,.22,.3,12),dark,0,.15,0));
  const glassM=new THREE.MeshStandardMaterial({color:0xffd88a,emissive:0xffb050,emissiveIntensity:on?1.7:0,transparent:true,opacity:.9});
  const glass=mesh(new THREE.CylinderGeometry(.2,.13,.5,4),glassM,0,3.85,0,false);g.add(glass);g.add(mesh(new THREE.ConeGeometry(.28,.25,4),dark,0,4.22,0));g.add(mesh(new THREE.CylinderGeometry(.1,.1,.06,8),dark,0,3.58,0));
  let pl=null;if(light){pl=new THREE.PointLight(0xffb45a,on?14:0,16,1.6);pl.position.set(0,3.85,0);g.add(pl)}
  g.userData={glassM,pl,set(v){glassM.emissiveIntensity=1.7*v;if(pl)pl.intensity=14*v}};return g}
export function building(w,h,d,o={}){const g=new THREE.Group();const tex=brickTex(w/2.2,h/2.2,o.tint);
  const box=mesh(new THREE.BoxGeometry(w,h,d),M(0xffffff,{map:tex,roughness:.92}),0,h/2,0);g.add(box);
  g.add(mesh(new THREE.BoxGeometry(w+.3,.35,d+.3),M(0x1a1614),0,h+.15,0));
  const face=o.face||1;// windows on +x face (face=1) or -x (face=-1)
  const rows=Math.floor((h-1.5)/2.3),cols=Math.max(1,Math.floor(d/2.4));
  for(let r=0;r<rows;r++)for(let k=0;k<cols;k++){const seed=Math.floor(hash((o.seed||0)*13+r*7+k)*1000);const lit=hash(seed)>(o.dark==null?.55:o.dark);
    const wm=lit?new THREE.MeshStandardMaterial({map:winTex(1,seed),emissive:0xffffff,emissiveMap:winTex(1,seed),emissiveIntensity:1.6}):M(0xffffff,{map:winTex(0,seed),roughness:.3,metalness:.3});
    const pl=mesh(new THREE.PlaneGeometry(.95,1.45),wm,face*(w/2+.02),1.9+r*2.3,-d/2+1.2+k*(d-1.2)/Math.max(1,cols-1||1)+(cols===1?d/2-1.2:0),false);pl.rotation.y=face*Math.PI/2;g.add(pl)}
  if(o.door){const dm=mesh(new THREE.PlaneGeometry(1.1,2.1),M(0x24140a),face*(w/2+.02),1.05,o.door,false);dm.rotation.y=face*Math.PI/2;g.add(dm)}
  return g}
export function street(o={}){const g=new THREE.Group();const L=o.len||80,SW=o.width||7;
  const ground=mesh(new THREE.PlaneGeometry(SW,L),M(0xffffff,{map:cobbleTex(SW/1.6,L/1.6),roughness:o.wet?.25:.8,metalness:o.wet?.4:.1}),0,0,-L/2+6,false);ground.rotation.x=-Math.PI/2;g.add(ground);
  for(const s of[-1,1]){const sw=mesh(new THREE.BoxGeometry(1.4,.2,L),M(0x2a2a2e,{roughness:.8}),s*(SW/2+.7),.1,-L/2+6);g.add(sw);
    let z=6;let i=0;while(z>-L+6){const w=3.5+hash(i*3+(s>0?50:0))*3,h=7+hash(i*5+(s>0?70:0))*5,d=6;const b=building(d,h,w,{face:-s,seed:i*2+(s>0?1:0),dark:o.dark,tint:hash(i+s)>.7?'grey':null,door:hash(i+9)>.5?0:null});b.position.set(s*(SW/2+1.4+d/2),0,z-w/2);g.add(b);z-=w+.05;i++}}
  const lamps=[];for(let i=0;i<Math.floor(L/9);i++){const s=i%2?1:-1,lz=2-i*9;const lp=gasLamp(1,i<(o.lights==null?3:o.lights));lp.position.set(s*(SW/2+.5),0,lz);g.add(lp);lamps.push(lp)}
  for(let i=0;i<8;i++){const s=hash(i+2)>.5?1:-1,z=-hash(i+4)*L*.7;if(hash(i+6)>.5){g.add(mesh(new THREE.CylinderGeometry(.35,.35,.9,14),M(0x3a2414),s*(SW/2-.4),.45,z))}else g.add(mesh(new THREE.BoxGeometry(.8,.7,.8),M(0x4a3020),s*(SW/2-.4),.35,z))}
  g.userData={lamps};return g}
export function fogField(scene,n,area,o={}){const mat=new THREE.SpriteMaterial({map:softTex(),color:o.color||0x5a6676,transparent:true,opacity:o.op||.1,depthWrite:false});const arr=[];for(let i=0;i<n;i++){const s=new THREE.Sprite(mat);const sc=o.size||(6+hash(i)*8);s.scale.set(sc,sc*.55,1);s.position.set((hash(i+1)-.5)*area[0],(o.y||1)+hash(i+2)*(o.h||2.5),-hash(i+3)*area[1]+(o.z0||4));scene.add(s);arr.push({s,b:s.position.clone(),sp:.2+hash(i+4)*.4})}return{mat,update(t){arr.forEach((f,i)=>{f.s.position.x=f.b.x+Math.sin(t*f.sp+i)*1.5+t*.25*((i%2)*2-1)})}}}
/* ---------- characters ---------- */
function lathe(pts,mat,seg=32){return mesh(new THREE.LatheGeometry(pts.map(p=>new THREE.Vector2(p[0],p[1])),seg),mat)}
export function ripper(o={}){const g=new THREE.Group();const coatM=M(o.coat||0x0d0d10,{roughness:.55});const skin=M(o.skin||0xd8c6b0,{roughness:.5});
  g.add(lathe([[0,0.02],[.6,0.02],[.56,.35],[.46,.9],[.38,1.5],[.34,1.9],[.2,2.06],[0,2.08]],coatM,40));
  const sh=mesh(new THREE.SphereGeometry(.38,24,16),coatM,0,1.92,0);sh.scale.set(1.25,.55,.85);g.add(sh);
  const col=mesh(new THREE.CylinderGeometry(.17,.24,.28,20,1,true),M(0x08080a,{side:THREE.DoubleSide}),0,2.12,0);g.add(col);
  const head=mesh(new THREE.SphereGeometry(.24,32,24),skin,0,2.42,.02);head.scale.set(.9,1.12,.95);g.add(head);
  const nose=mesh(new THREE.ConeGeometry(.045,.12,10),skin,0,2.42,.25);nose.rotation.x=Math.PI/2;g.add(nose);
  const brim=mesh(new THREE.CylinderGeometry(.43,.43,.03,40),coatM,0,2.63,0);g.add(brim);g.add(mesh(new THREE.CylinderGeometry(.24,.26,.62,40),coatM,0,2.95,0));g.add(mesh(new THREE.CylinderGeometry(.262,.265,.08,40),M(0x2a0808),0,2.7,0));
  const shade=mesh(new THREE.SphereGeometry(.245,24,16,0,Math.PI*2,0,Math.PI*.45),M(0x040405),0,2.44,.01,false);shade.scale.set(.92,1.1,.97);g.add(shade);
  const eyes=[];for(const s of[-1,1]){const e=mesh(new THREE.SphereGeometry(.035,16,12),E(o.eye||0xf0f4ff,o.eyeI||7),s*.085,2.45,.2,false);g.add(e);eyes.push(e)}
  const arms=[];for(const s of[-1,1]){const a=new THREE.Group();a.position.set(s*.42,1.95,0);const up=mesh(new THREE.CapsuleGeometry(.09,.75,6,12),coatM,0,-.42,0);a.add(up);const hand=mesh(new THREE.SphereGeometry(.085,16,12),M(0x141416),0,-.88,0);a.add(hand);a.rotation.z=s*.12;g.add(a);arms.push(a)}
  if(o.bag!==false){const bag=new THREE.Group();bag.add(mesh(new THREE.BoxGeometry(.46,.3,.2),M(0x2a140a,{roughness:.35}),0,0,0));const hd=mesh(new THREE.TorusGeometry(.1,.022,8,20,Math.PI),M(0x2a140a),0,.15,0);bag.add(hd);bag.position.set(0,-1.02,0);arms[1].add(bag)}
  g.userData={eyes,arms,head};return g}
export function woman(){const g=new THREE.Group();const dress=M(0x4a1418,{roughness:.8});
  g.add(lathe([[0,0.02],[.55,0.02],[.48,.5],[.32,1.05],[.2,1.35],[.22,1.55],[0,1.6]],dress,32));
  const sh=mesh(new THREE.ConeGeometry(.4,.45,24),M(0x2a2a30),0,1.5,0);g.add(sh);
  const head=mesh(new THREE.SphereGeometry(.17,24,16),M(0xe2c2a6),0,1.82,0);g.add(head);
  const bon=mesh(new THREE.SphereGeometry(.2,24,16,0,Math.PI*2,0,Math.PI*.55),M(0x1e1e24),0,1.86,-.03);g.add(bon);
  const arm=new THREE.Group();arm.position.set(.25,1.45,0);arm.add(mesh(new THREE.CapsuleGeometry(.06,.5,4,10),M(0x2a2a30),0,-.3,.05));arm.rotation.z=.25;arm.rotation.x=-.4;g.add(arm);
  const lan=new THREE.Group();lan.add(mesh(new THREE.BoxGeometry(.18,.24,.18),new THREE.MeshStandardMaterial({color:0xffcf80,emissive:0xffa040,emissiveIntensity:2.5,transparent:true,opacity:.9}),0,0,0,false));lan.add(mesh(new THREE.ConeGeometry(.14,.1,4),M(0x111),0,.17,0));
  const pl=new THREE.PointLight(0xffa850,6,7,1.6);lan.add(pl);lan.position.set(.38,.95,.22);g.add(lan);
  g.userData={lan,pl};return g}
export function bobby(){const g=new THREE.Group();const coat=M(0x161c2e,{roughness:.6});
  g.add(lathe([[0,0.02],[.42,0.02],[.38,.6],[.36,1.3],[.3,1.75],[0,1.8]],coat,28));
  for(let i=0;i<5;i++)g.add(mesh(new THREE.SphereGeometry(.025,8,6),M(0xc9a24a,{metalness:.8,roughness:.3}),0,.9+i*.17,.37,false));
  const head=mesh(new THREE.SphereGeometry(.17,24,16),M(0xe2c0a0),0,2.0,0);g.add(head);
  const hel=mesh(new THREE.SphereGeometry(.2,24,16),coat,0,2.17,0);hel.scale.set(1,1.5,1.1);g.add(hel);g.add(mesh(new THREE.CylinderGeometry(.25,.25,.03,24),coat,0,2.04,0));g.add(mesh(new THREE.SphereGeometry(.04,8,6),M(0xc9c9d0,{metalness:.9}),0,2.2,.21));
  const lan=mesh(new THREE.BoxGeometry(.16,.2,.16),E(0xffc070,2.4),.34,1.0,.15,false);g.add(lan);
  return g}
export function clockTex(){return ctex(512,512,(c,w,h)=>{const g=c.createRadialGradient(256,256,40,256,256,256);g.addColorStop(0,'#fff6dc');g.addColorStop(1,'#d8c38c');c.fillStyle=g;c.beginPath();c.arc(256,256,250,0,7);c.fill();c.strokeStyle='#2a1a08';c.lineWidth=14;c.stroke();const R=['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI'];c.fillStyle='#2a1a08';c.font='bold 46px serif';c.textAlign='center';c.textBaseline='middle';R.forEach((s,i)=>{const a=i/12*Math.PI*2;c.fillText(s,256+Math.sin(a)*195,256-Math.cos(a)*195)});for(let i=0;i<60;i++){const a=i/60*Math.PI*2;c.fillRect(256+Math.sin(a)*228-2,256-Math.cos(a)*228-2,4,4)}})}
export function clockTower(){const g=new THREE.Group();const st=M(0xffffff,{map:brickTex(3,10,'grey'),roughness:.9});
  g.add(mesh(new THREE.BoxGeometry(4,22,4),st,0,11,0));g.add(mesh(new THREE.BoxGeometry(5,5,5),M(0x3a3632,{roughness:.8}),0,24.5,0));
  const roof=mesh(new THREE.ConeGeometry(3.6,7,4),M(0x14161a,{metalness:.4,roughness:.5}),0,30.5,0);roof.rotation.y=Math.PI/4;g.add(roof);
  const face=mesh(new THREE.CircleGeometry(1.9,64),new THREE.MeshStandardMaterial({map:clockTex(),emissive:0xffffff,emissiveMap:clockTex(),emissiveIntensity:.4}),0,24.5,2.52,false);g.add(face);
  const hm=M(0x140c06),hh=new THREE.Group(),mh=new THREE.Group();hh.position.set(0,24.5,2.56);mh.position.set(0,24.5,2.58);hh.add(mesh(new THREE.BoxGeometry(.12,1.0,.04),hm,0,.45,0,false));mh.add(mesh(new THREE.BoxGeometry(.08,1.5,.04),hm,0,.7,0,false));g.add(hh);g.add(mh);
  g.userData={hh,mh,face};return g}
