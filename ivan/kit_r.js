// Москва 1570: избы, частокол, ворота, церковь, грязь, снег, конь с собачьей головой и метлой.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export {THREE};
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
export const sm=x=>{x=clamp(x);return x*x*(3-2*x)},eo=x=>{x=clamp(x);return 1-Math.pow(1-x,3)},eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export const hash=i=>{let x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const M=(color,o={})=>new THREE.MeshStandardMaterial(Object.assign({color,roughness:.8,metalness:0},o));
export const E=(color,i=2)=>new THREE.MeshStandardMaterial({color,emissive:color,emissiveIntensity:i});
export function mesh(geo,mat,x=0,y=0,z=0,cast=true){const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.castShadow=cast;m.receiveShadow=true;return m}
const TX={};
export function ctex(w,h,draw,rep){const cv=document.createElement('canvas');cv.width=w;cv.height=h;const c=cv.getContext('2d');draw(c,w,h);const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rep[0],rep[1])}return t}
function cached(key,make,rep){if(!TX[key])TX[key]=make();const t=TX[key].clone();t.needsUpdate=true;t.wrapS=t.wrapT=THREE.RepeatWrapping;if(rep)t.repeat.set(rep[0],rep[1]);return t}

/* ---------- окружение и свет ---------- */
let ENV=null;
export function envFor(renderer){if(!ENV){const pm=new THREE.PMREMGenerator(renderer);ENV=pm.fromScene(new RoomEnvironment(),.04).texture}return ENV}
export function skyTex(top,mid,bot){return ctex(16,512,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,top);g.addColorStop(.55,mid);g.addColorStop(1,bot);c.fillStyle=g;c.fillRect(0,0,w,h)})}
export function sky(s,top,mid,bot){const m=new THREE.Mesh(new THREE.SphereGeometry(80,32,16),new THREE.MeshBasicMaterial({map:skyTex(top,mid,bot),side:THREE.BackSide,fog:false,depthWrite:false}));s.add(m);return m}
export function dayLights(s,o={}){const sun=new THREE.DirectionalLight(o.sun||'#fff1dc',(o.si??2.2)*.75);sun.position.set(...(o.pos||[8,12,6]));sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);const sc=sun.shadow.camera;sc.left=-14;sc.right=14;sc.top=14;sc.bottom=-14;sc.far=60;sun.shadow.bias=-.0006;sun.shadow.normalBias=.02;s.add(sun);s.add(sun.target);
 s.add(new THREE.HemisphereLight(o.sky||'#cfd8e6',o.ground||'#5a4632',(o.hi??1.0)*.6));return sun}

/* ---------- текстуры ---------- */
export const logTex=(rx,ry,tone=1)=>cached('log'+tone,()=>ctex(512,512,(c,w,h)=>{const n=8,lh=h/n;for(let i=0;i<n;i++){const y=i*lh,v=hash(i*7)*.25;const g=c.createLinearGradient(0,y,0,y+lh);const b=[120*tone,82*tone,50*tone].map(x=>x*(.85+v));g.addColorStop(0,`rgb(${b[0]*.55|0},${b[1]*.55|0},${b[2]*.55|0})`);g.addColorStop(.25,`rgb(${b[0]|0},${b[1]|0},${b[2]|0})`);g.addColorStop(.6,`rgb(${b[0]*.9|0},${b[1]*.9|0},${b[2]*.9|0})`);g.addColorStop(1,`rgb(${b[0]*.35|0},${b[1]*.35|0},${b[2]*.35|0})`);c.fillStyle=g;c.fillRect(0,y,w,lh);
 for(let k=0;k<40;k++){c.strokeStyle=`rgba(40,22,10,${.1+hash(i*40+k)*.2})`;c.lineWidth=1+hash(k+i)*2;const yy=y+lh*(.2+hash(i*13+k)*.6);c.beginPath();c.moveTo(hash(k*3+i)*w,yy);c.lineTo(hash(k*3+i)*w+40+hash(k)*120,yy+(hash(k+5)-.5)*3);c.stroke()}
 for(let k=0;k<3;k++){c.fillStyle='rgba(50,28,12,.5)';c.beginPath();c.ellipse(hash(i*5+k)*w,y+lh*.5,6,4,0,0,7);c.fill()}}}),[rx,ry]);
export const plankTex=(rx,ry,col=[96,70,48])=>cached('pl'+col,()=>ctex(256,256,(c,w,h)=>{const n=6,pw=w/n;for(let i=0;i<n;i++){const v=.8+hash(i*3)*.35;c.fillStyle=`rgb(${col[0]*v|0},${col[1]*v|0},${col[2]*v|0})`;c.fillRect(i*pw,0,pw,h);c.fillStyle='rgba(20,10,4,.6)';c.fillRect(i*pw,0,3,h);for(let k=0;k<14;k++){c.strokeStyle=`rgba(30,18,8,${.12+hash(i*20+k)*.15})`;c.beginPath();const x=i*pw+6+hash(i*9+k)*(pw-10);c.moveTo(x,0);c.lineTo(x+(hash(k)-.5)*6,h);c.stroke()}}}),[rx,ry]);
export const mudTex=(rx,ry)=>cached('mud',()=>ctex(512,512,(c,w,h)=>{c.fillStyle='#4a3726';c.fillRect(0,0,w,h);for(let i=0;i<900;i++){const v=hash(i);c.fillStyle=`rgba(${v>.5?90:30},${v>.5?70:22},${v>.5?50:14},${.15+hash(i+1)*.2})`;c.beginPath();c.ellipse(hash(i+2)*w,hash(i+3)*h,4+hash(i+4)*30,3+hash(i+5)*12,hash(i+6)*3,0,7);c.fill()}
 for(let i=0;i<30;i++){c.strokeStyle='rgba(25,16,8,.5)';c.lineWidth=3;c.beginPath();const y=hash(i+90)*h;c.moveTo(0,y);c.bezierCurveTo(w*.3,y+20,w*.6,y-20,w,y+(hash(i)-.5)*30);c.stroke()}}),[rx,ry]);
export const snowTex=(rx,ry)=>cached('snow',()=>ctex(512,512,(c,w,h)=>{c.fillStyle='#e6ecf4';c.fillRect(0,0,w,h);for(let i=0;i<700;i++){c.fillStyle=`rgba(${hash(i)>.5?255:170},${hash(i)>.5?255:185},${hash(i)>.5?255:210},${.2+hash(i+1)*.3})`;c.beginPath();c.ellipse(hash(i+2)*w,hash(i+3)*h,6+hash(i+4)*40,3+hash(i+5)*14,0,0,7);c.fill()}}),[rx,ry]);
export const softTex=()=>{if(!TX.soft)TX.soft=ctex(128,128,(c,w,h)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,w,h)});return TX.soft};
export function glow(col,size,op=1){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex(),color:col,transparent:true,opacity:op,depthWrite:false,blending:THREE.AdditiveBlending}));m.scale.set(size,size,1);return m}
export function fog(s,col,n=40,spread=30,y=1.2,op=.35){const g=new THREE.Group();for(let i=0;i<n;i++){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:softTex(),color:col,transparent:true,opacity:op*(.5+hash(i)*.5),depthWrite:false}));const k=5+hash(i+3)*8;sp.scale.set(k*1.6,k*.6,1);sp.position.set((hash(i+1)-.5)*spread,y+hash(i+2)*1.5,(hash(i+4)-.5)*spread);g.add(sp)}s.add(g);return g}

/* ---------- изба ---------- */
// w — по фасаду (x), d — вглубь (z). Фасад смотрит в +z.
export function izba(o={}){const w=o.w||4.2,d=o.d||4.6,h=o.h||2.9,g=new THREE.Group();const tone=o.tone||1;
 const wallM=M('#ffffff',{map:logTex(w/1.6,h/1.2,tone),roughness:.9});const wallS=M('#ffffff',{map:logTex(d/1.6,h/1.2,tone),roughness:.9});
 g.add(mesh(new THREE.BoxGeometry(w,h,.3),wallM,0,h/2,d/2));g.add(mesh(new THREE.BoxGeometry(w,h,.3),wallM,0,h/2,-d/2));
 g.add(mesh(new THREE.BoxGeometry(.3,h,d),wallS,-w/2,h/2,0));g.add(mesh(new THREE.BoxGeometry(.3,h,d),wallS,w/2,h/2,0));
 // торцы брёвен на углах
 const endM=M('#b48a5c',{roughness:.9});const endG=new THREE.CylinderGeometry(.17,.17,.5,12);
 for(let y=.18;y<h;y+=.36)for(const x of[-w/2,w/2])for(const z of[-d/2,d/2]){const e=mesh(endG,endM,x+Math.sign(x)*.1,y,z+Math.sign(z)*.1);e.rotation.x=Math.PI/2;g.add(e);const e2=mesh(endG,endM,x+Math.sign(x)*.1,y,z+Math.sign(z)*.1);e2.rotation.z=Math.PI/2;g.add(e2)}
 // крыша двускатная (конёк вдоль z, щипец на фасаде)
 const rh=o.rh||1.9,rl=Math.hypot(w/2+.45,rh);const roofM=M('#ffffff',{map:plankTex(3,d/1.2,o.roofCol||[80,62,46]),roughness:.85});
 for(const s of[-1,1]){const r=mesh(new THREE.BoxGeometry(rl,.12,d+1.0),roofM,s*(w/4+.1),h+rh/2,0);r.rotation.z=-s*Math.atan2(rh,w/2+.45);g.add(r)}
 // фронтон
 const gab=new THREE.Shape();gab.moveTo(-w/2,0);gab.lineTo(w/2,0);gab.lineTo(0,rh);gab.lineTo(-w/2,0);
 const gm=M('#ffffff',{map:plankTex(2,1,[110,80,52]),roughness:.9});for(const z of[d/2,-d/2]){const gg=mesh(new THREE.ShapeGeometry(gab),gm,0,h,z+(z>0?.16:-.16));if(z<0)gg.rotation.y=Math.PI;g.add(gg)}
 // резное полотенце на коньке
 const carveM=M('#e8e0cc',{roughness:.6});g.add(mesh(new THREE.BoxGeometry(.18,.9,.05),carveM,0,h+rh-.5,d/2+.55));
 // окна с наличниками и ставнями
 const winY=o.winY||1.55;const wins=o.wins||[-w*.25,w*.25];const lit=o.lit;
 for(const x of wins){const glass=mesh(new THREE.PlaneGeometry(.62,.72),lit?E('#ffb860',lit):M('#0c0a08',{roughness:.2,metalness:.3}),x,winY,d/2+.16,false);g.add(glass);
  const fr=o.frameCol||'#e9e2cf';const fm=M(fr,{roughness:.6});
  g.add(mesh(new THREE.BoxGeometry(.9,.1,.08),fm,x,winY+.45,d/2+.2));g.add(mesh(new THREE.BoxGeometry(.9,.1,.08),fm,x,winY-.42,d/2+.2));
  g.add(mesh(new THREE.BoxGeometry(.08,.92,.08),fm,x-.38,winY,d/2+.2));g.add(mesh(new THREE.BoxGeometry(.08,.92,.08),fm,x+.38,winY,d/2+.2));
  const kok=mesh(new THREE.ConeGeometry(.5,.32,4),fm,x,winY+.66,d/2+.18);kok.rotation.y=Math.PI/4;kok.scale.z=.15;g.add(kok);
  const shM=M(o.shutterCol||'#3d5a6e',{roughness:.7});
  if(!o.noShutters)for(const s of[-1,1]){const sh=mesh(new THREE.BoxGeometry(.36,.78,.05),shM,x+s*.6,winY,d/2+.2);g.add(sh)}}
 g.userData={w,d,h};return g}

/* ---------- частокол, ворота ---------- */
export function fence(len,o={}){const g=new THREE.Group();const m=M('#ffffff',{map:plankTex(1,1,[100,76,52]),roughness:.9});const pg=new THREE.CylinderGeometry(.09,.1,o.h||2,8),tg=new THREE.ConeGeometry(.1,.25,8);
 for(let x=0;x<len;x+=.2){const hh=(o.h||2)*(.95+hash(x*7)*.1);const p=mesh(pg,m,x,hh/2,0);p.scale.y=hh/(o.h||2);g.add(p);g.add(mesh(tg,m,x,hh+.12,0))}
 const rail=M('#5a3e28');g.add(mesh(new THREE.BoxGeometry(len,.1,.08),rail,len/2,.5,-.1));g.add(mesh(new THREE.BoxGeometry(len,.1,.08),rail,len/2,(o.h||2)-.4,-.1));return g}
export function gate(o={}){const g=new THREE.Group();const pm=M('#ffffff',{map:plankTex(1,1,[92,66,44]),roughness:.85});
 g.add(mesh(new THREE.BoxGeometry(.32,3,.32),pm,-1.4,1.5,0));g.add(mesh(new THREE.BoxGeometry(.32,3,.32),pm,1.4,1.5,0));
 const roof=new THREE.Group();for(const s of[-1,1]){const r=mesh(new THREE.BoxGeometry(1.9,.08,.9),pm,s*.82,3.25,0);r.rotation.z=-s*.42;roof.add(r)}g.add(roof);
 const leafM=M('#ffffff',{map:plankTex(1.2,1.4,[104,76,50]),roughness:.85});const leaves=[];
 for(const s of[-1,1]){const piv=new THREE.Group();piv.position.set(s*1.25,0,0);const lf=mesh(new THREE.BoxGeometry(1.24,2.5,.1),leafM,-s*.62,1.35,0);piv.add(lf);
  const sun=mesh(new THREE.TorusGeometry(.18,.03,8,20),M('#c9b48a'),-s*.62,2.15,.06);piv.add(sun);g.add(piv);leaves.push(piv)}
 g.userData.leaves=leaves;return g}

/* ---------- церковь и колокольня ---------- */
function onion(r,col){const pts=[];for(let i=0;i<=20;i++){const t=i/20;const y=t*r*2.6;const rr=t<.45?r*Math.sin(t/.45*Math.PI/2)*1.05:r*Math.pow(1-(t-.45)/.55,1.6)*1.05;pts.push(new THREE.Vector2(Math.max(.001,rr),y))}return mesh(new THREE.LatheGeometry(pts,28),M(col,{roughness:.3,metalness:col==='#d8a630'?.8:.1}))}
export function church(o={}){const g=new THREE.Group();const wm=M('#eeeae0',{roughness:.85});
 g.add(mesh(new THREE.BoxGeometry(5,5,5),wm,0,2.5,0));g.add(mesh(new THREE.CylinderGeometry(1.2,1.2,2.2,16),wm,0,6,0));
 const dc=o.dome||'#2e6b4c';const d=onion(1.25,'#d8a630');d.position.set(0,7.1,0);g.add(d);
 for(const[x,z]of[[-1.8,-1.8],[1.8,-1.8],[-1.8,1.8],[1.8,1.8]]){g.add(mesh(new THREE.CylinderGeometry(.55,.55,1.2,12),wm,x,5.6,z));const dd=onion(.6,dc);dd.position.set(x,6.2,z);g.add(dd)}
 const cm=M('#d8a630',{metalness:.8,roughness:.3});g.add(mesh(new THREE.BoxGeometry(.08,1,.08),cm,0,10.6,0));g.add(mesh(new THREE.BoxGeometry(.6,.08,.08),cm,0,10.8,0));
 for(const x of[-1.4,0,1.4]){g.add(mesh(new THREE.BoxGeometry(.5,1.1,.1),M('#1a1612'),x,3,2.52,false))}
 return g}
export function belfry(){const g=new THREE.Group();const wm=M('#eeeae0',{roughness:.85});g.add(mesh(new THREE.BoxGeometry(2.2,6,2.2),wm,0,3,0));
 for(let k=0;k<4;k++)g.add(mesh(new THREE.BoxGeometry(.35,2,.35),wm,(k%2?1:-1)*.9,7,(k<2?1:-1)*.9));g.add(mesh(new THREE.BoxGeometry(2.4,.3,2.4),wm,0,8.1,0));
 const tent=mesh(new THREE.ConeGeometry(1.4,3,8),M('#2e6b4c',{roughness:.5}),0,9.7,0);g.add(tent);
 const bellPiv=new THREE.Group();bellPiv.position.set(0,7.8,0);const bp=[];for(let i=0;i<=10;i++){const t=i/10;bp.push(new THREE.Vector2(.15+Math.pow(t,1.8)*.55,-t*1.1))}const bell=mesh(new THREE.LatheGeometry(bp,24),M('#a6782e',{metalness:.85,roughness:.3,side:THREE.DoubleSide}));bellPiv.add(bell);g.add(bellPiv);g.userData.bell=bellPiv;return g}

/* ---------- мелочи ---------- */
export function stall(){const g=new THREE.Group();const pm=M('#ffffff',{map:plankTex(1,1),roughness:.85});g.add(mesh(new THREE.BoxGeometry(2.2,.9,.9),pm,0,.45,0));
 for(const x of[-1,1])g.add(mesh(new THREE.BoxGeometry(.1,2.2,.1),pm,x,1.1,.4));const aw=mesh(new THREE.BoxGeometry(2.4,.06,1.3),M('#8a2a1e',{roughness:.9}),0,2.2,.15);aw.rotation.x=.25;g.add(aw);
 const goods=[['#c9a040',.12],['#7a3a1a',.14],['#d8d0b0',.11],['#5a7a30',.1]];for(let i=0;i<14;i++){const [col,r]=goods[i%4];const b=mesh(new THREE.SphereGeometry(r,12,8),M(col,{roughness:.6}),-.9+(i%7)*.3,.98,-.2+Math.floor(i/7)*.3);b.scale.y=.8;g.add(b)}
 // кувшины
 for(let i=0;i<3;i++){const j=mesh(new THREE.CylinderGeometry(.08,.12,.3,14),M('#9a5a32',{roughness:.5}),.6+i*.15,1.05,.25);g.add(j)}return g}
export function barrel(){const g=new THREE.Group();const b=mesh(new THREE.CylinderGeometry(.35,.3,.9,16),M('#ffffff',{map:plankTex(3,1,[110,74,40])}),0,.45,0);g.add(b);for(const y of[.15,.75])g.add(mesh(new THREE.TorusGeometry(.34,.02,6,24),M('#333',{metalness:.6,roughness:.4}),0,y,0).rotateX(Math.PI/2));return g}
export function broom(){const g=new THREE.Group();g.add(mesh(new THREE.CylinderGeometry(.025,.025,1.3,8),M('#6a4a2a'),0,.65,0));const bm=M('#b8964a',{roughness:1});const br=mesh(new THREE.ConeGeometry(.16,.55,14,1,true),bm,0,-.15,0);br.rotation.x=Math.PI;g.add(br);for(let i=0;i<20;i++){const tw=mesh(new THREE.CylinderGeometry(.006,.006,.55,4),bm,(hash(i)-.5)*.22,-.18,(hash(i+3)-.5)*.22);tw.rotation.z=(hash(i+5)-.5)*.4;g.add(tw)}g.add(mesh(new THREE.TorusGeometry(.06,.015,6,16),M('#4a3018'),0,.05,0).rotateX(Math.PI/2));return g}
// собачья голова (стилизованная, мультяшная, без крови)
export function dogHead(){const g=new THREE.Group();const fm=M('#2a2420',{roughness:1});const h=mesh(new THREE.SphereGeometry(.17,18,14),fm);h.scale.set(1,.95,1.05);g.add(h);const sn=mesh(new THREE.CylinderGeometry(.07,.1,.2,14),fm,0,-.03,.17);sn.rotation.x=Math.PI/2;g.add(sn);
 g.add(mesh(new THREE.SphereGeometry(.035,10,8),M('#050505',{roughness:.3}),0,0,.27));for(const s of[-1,1]){const e=mesh(new THREE.ConeGeometry(.06,.16,8),fm,s*.1,.15,-.02);e.rotation.z=-s*.3;g.add(e);g.add(mesh(new THREE.SphereGeometry(.022,8,6),M('#111',{roughness:.2}),s*.07,.05,.13))}return g}
export function candle(h=.25){const g=new THREE.Group();g.add(mesh(new THREE.CylinderGeometry(.03,.03,h,12),M('#efe2c0',{roughness:.6}),0,h/2,0));const fl=mesh(new THREE.SphereGeometry(.022,10,8),E('#ffb040',4),0,h+.035,0,false);fl.scale.y=1.8;g.add(fl);const gl=glow('#ff9a40',.5,.6);gl.position.y=h+.04;g.add(gl);g.userData.flame=fl;return g}

/* ---------- конь ---------- */
export function horse(col='#141214',o={}){const g=new THREE.Group();const hm=M(col,{roughness:.5});const mane=M('#050505',{roughness:.9});
 const body=mesh(new THREE.CapsuleGeometry(.42,1.1,8,20),hm,0,1.35,0);body.rotation.x=Math.PI/2;g.add(body);
 const neck=new THREE.Group();neck.position.set(0,1.6,.65);g.add(neck);const nk=mesh(new THREE.CapsuleGeometry(.2,.55,6,16),hm,0,.3,.12);nk.rotation.x=.55;neck.add(nk);
 const head=new THREE.Group();head.position.set(0,.62,.3);neck.add(head);const hd=mesh(new THREE.CapsuleGeometry(.15,.45,6,16),hm,0,0,.2);hd.rotation.x=1.25;head.add(hd);
 for(const s of[-1,1]){head.add(mesh(new THREE.SphereGeometry(.045,10,8),M('#000',{roughness:.15}),s*.13,.08,.12));const ear=mesh(new THREE.ConeGeometry(.05,.16,8),hm,s*.08,.24,-.02);head.add(ear)}
 {const muz=mesh(new THREE.SphereGeometry(.13,12,10),hm,0,-.12,.42);muz.scale.set(1,.8,1.1);head.add(muz)}
 for(let i=0;i<9;i++){const m=mesh(new THREE.BoxGeometry(.06,.22,.14),mane,0,.15+i*.09,-.08+i*.055);m.rotation.x=.55;neck.add(m)}
 const tail=mesh(new THREE.ConeGeometry(.1,.8,10),mane,0,1.15,-.95);tail.rotation.x=-.35;g.add(tail);
 // седло и попона
 g.add(mesh(new THREE.BoxGeometry(.9,.08,.7),M('#5a1010',{roughness:.8}),0,1.76,-.05));const saddle=mesh(new THREE.CapsuleGeometry(.2,.3,6,12),M('#2a1a10',{roughness:.6}),0,1.82,-.05);saddle.rotation.x=Math.PI/2;saddle.scale.set(1.4,1,.5);g.add(saddle);
 const legs=[];for(const[x,z]of[[-.22,.55],[.22,.55],[-.22,-.55],[.22,-.55]]){const piv=new THREE.Group();piv.position.set(x,1.15,z);const up=mesh(new THREE.CapsuleGeometry(.1,.45,6,12),hm,0,-.3,0);piv.add(up);const kn=new THREE.Group();kn.position.set(0,-.58,0);piv.add(kn);kn.add(mesh(new THREE.CapsuleGeometry(.07,.35,6,12),hm,0,-.22,0));kn.add(mesh(new THREE.CylinderGeometry(.085,.1,.1,12),M('#1a1410',{roughness:.4}),0,-.48,0));g.add(piv);legs.push({piv,kn})}
 if(o.opr!==false){const dog=dogHead();dog.position.set(.42,1.55,.5);dog.rotation.set(0,.4,0);dog.scale.setScalar(.85);g.add(dog);
 const br=broom();br.position.set(-.38,1.6,-.6);br.rotation.set(.9,0,.5);g.add(br);}
 g.userData={legs,neck,head,body};
 // шаг: t — время, sp — скорость шага
 g.userData.walk=(t,sp=1)=>{legs.forEach((L,i)=>{const ph=t*sp*5+(i===0||i===3?0:Math.PI);L.piv.rotation.x=Math.sin(ph)*.35;L.kn.rotation.x=Math.max(0,-Math.sin(ph+.6))*.7});body.position.y=1.35+Math.abs(Math.sin(t*sp*5))*.03;neck.rotation.x=Math.sin(t*sp*5)*.04};
 return g}
