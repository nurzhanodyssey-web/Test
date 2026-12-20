// Китай 1958, «Война с воробьями»: глинобитные дома с черепицей, колодец, гонги, барабаны, кастрюли,
// воробьи (машут крыльями), посольство, плакат, громкоговоритель, повязка, лопата, мешок с зерном.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog } from './kit_r.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog };

export let CARD = null;
export const cardReady = new Promise(res => { const im = new Image(); im.onload = () => { CARD = im; res(); }; im.onerror = () => res(); im.src = './cast/mao.png'; });

/* ---------- текстуры ---------- */
export const mudTex = (rx = 1, ry = 1, col = [176, 146, 108]) => ctex(256, 256, (c, w, h) => {
  c.fillStyle = `rgb(${col})`; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 1400; i++) { const k = (hash(i) - .5) * 34; c.fillStyle = `rgba(${col.map(v => v + k | 0)},.5)`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2 + hash(i + 3) * 7, 2 + hash(i + 4) * 4); }
  c.strokeStyle = 'rgba(70,50,30,.28)'; c.lineWidth = 2; for (let y = 0; y < h; y += 32) { c.beginPath(); c.moveTo(0, y + hash(y) * 4); c.lineTo(w, y + hash(y + 1) * 4); c.stroke(); for (let x = (y / 32 % 2) * 32; x < w; x += 64) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 32); c.stroke(); } }
  c.fillStyle = 'rgba(255,250,235,.06)'; c.fillRect(0, 0, w, h * .2); }, [rx, ry]);
export const tileTex = (rx = 1, ry = 1) => ctex(256, 256, (c, w, h) => {
  c.fillStyle = '#3a3e44'; c.fillRect(0, 0, w, h);
  for (let x = 0; x < w; x += 32) { const g = c.createLinearGradient(x, 0, x + 32, 0); g.addColorStop(0, '#2a2d32'); g.addColorStop(.5, '#5a5f68'); g.addColorStop(1, '#2a2d32'); c.fillStyle = g; c.fillRect(x + 2, 0, 28, h);
    for (let y = 0; y < h; y += 24) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(x + 2, y, 28, 3); } }
  for (let i = 0; i < 200; i++) { c.fillStyle = `rgba(${hash(i) > .5 ? '120,140,90' : '20,20,20'},.15)`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 6, 4); } }, [rx, ry]);
export const dirtTex = (rx = 1, ry = 1) => ctex(256, 256, (c, w, h) => { c.fillStyle = '#a8875e'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 2200; i++) { const k = (hash(i) - .5) * 40; c.fillStyle = `rgba(${168 + k | 0},${135 + k | 0},${94 + k | 0},.6)`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 1 + hash(i + 3) * 4, 1 + hash(i + 4) * 3); }
  for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(90,70,40,.25)'; c.beginPath(); c.ellipse(hash(i + 7) * w, hash(i + 8) * h, 6 + hash(i) * 14, 3 + hash(i) * 6, hash(i) * 3, 0, 7); c.fill(); } }, [rx, ry]);

/* ---------- плакат председателя ---------- */
export function posterTex(o = {}) { return ctex(512, 720, (c, w, h) => {
  const g = c.createRadialGradient(w / 2, h * .4, 40, w / 2, h * .4, 440); g.addColorStop(0, '#ffd23a'); g.addColorStop(.5, '#f08a1a'); g.addColorStop(1, '#c41a12'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.save(); c.globalAlpha = .22; c.fillStyle = '#fff6c0'; for (let i = 0; i < 20; i++) { c.beginPath(); c.moveTo(w / 2, h * .36); const a = i / 20 * Math.PI * 2; c.lineTo(w / 2 + Math.cos(a) * 900, h * .36 + Math.sin(a) * 900); c.lineTo(w / 2 + Math.cos(a + .11) * 900, h * .36 + Math.sin(a + .11) * 900); c.fill(); } c.restore();
  if (CARD) { const hh = h * .78, ww = hh * CARD.width / CARD.height; c.drawImage(CARD, (w - ww) / 2, 30, ww, hh); }
  c.fillStyle = '#b8100c'; c.fillRect(0, h - 140, w, 140); c.fillStyle = '#ffe27a'; c.textAlign = 'center'; c.font = '900 56px Mont, Arial'; c.fillText(o.t1 || 'БЕЙ', w / 2, h - 82); c.font = '900 50px Mont, Arial'; c.fillText(o.t2 || 'ВОРОБЬЯ!', w / 2, h - 28);
  c.strokeStyle = '#ffd23a'; c.lineWidth = 12; c.strokeRect(6, 6, w - 12, h - 12); }); }
export function poster(s = 1, o = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.6 * s, 2.25 * s), new THREE.MeshStandardMaterial({ map: posterTex(o), roughness: .75 })); m.receiveShadow = true; return m; }
// красный транспарант с надписью
export function banner(text = 'ВОРОБЕЙ — ВРАГ НАРОДА', len = 6) { const t = ctex(1024, 128, (c, w, h) => { c.fillStyle = '#c4141a'; c.fillRect(0, 0, w, h); c.fillStyle = '#ffe27a'; c.font = '900 72px Mont, Arial'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(text, w / 2, h / 2 + 4); });
  const m = mesh(new THREE.PlaneGeometry(len, len / 8, 16, 1), new THREE.MeshStandardMaterial({ map: t, side: THREE.DoubleSide, roughness: .9 }), 0, 0, 0, false); const p = m.geometry.attributes.position, b = p.array.slice();
  m.userData.u = tt => { for (let i = 0; i < p.count; i++) p.array[i * 3 + 2] = b[i * 3 + 2] + Math.sin(b[i * 3] * 1.3 - tt * 3) * .06; p.needsUpdate = true; }; return m; }

/* ---------- председатель-картинка в 3D ---------- */
export function cardFig(h = 1.8) { const g = new THREE.Group(); if (!CARD) return g; const t = new THREE.Texture(CARD); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(h * CARD.width / CARD.height, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .45, side: THREE.DoubleSide, color: '#f4eeee' })); pl.position.y = h / 2; g.add(pl); g.userData.pl = pl; return g; }

/* ---------- дом ---------- */
export function house(o = {}) { const w = o.w || 5, d = o.d || 4, h = o.h || 2.6, g = new THREE.Group(), col = o.col || [176, 146, 108];
  const wm = M('#ffffff', { map: mudTex(w / 2, h / 2, col), roughness: 1 });
  g.add(mesh(new THREE.BoxGeometry(w, h, d), wm, 0, h / 2, 0));
  g.add(mesh(new THREE.BoxGeometry(w + .1, .3, d + .1), M('#6a6058', { roughness: 1 }), 0, .15, 0));
  // крыша: два ската с черепицей, загнутые концы
  const tm = M('#ffffff', { map: tileTex(w / 1.4, 2), roughness: .7, side: THREE.DoubleSide }), rl = Math.hypot(d / 2 + .6, 1.2);
  for (const s of [-1, 1]) { const r = mesh(new THREE.PlaneGeometry(w + 1.0, rl), tm, 0, h + .58, s * (d / 4 + .15)); r.rotation.x = -s * (Math.PI / 2 - Math.atan2(1.2, d / 2 + .6)); g.add(r); }
  const ridge = mesh(new THREE.BoxGeometry(w + 1.2, .18, .26), M('#2e3136', { roughness: .8 }), 0, h + 1.2, 0); g.add(ridge);
  for (const s of [-1, 1]) { const tip = mesh(new THREE.ConeGeometry(.13, .5, 8), M('#2e3136'), s * (w / 2 + .7), h + 1.36, 0); tip.rotation.z = -s * .8; g.add(tip); }
  const gab = new THREE.Shape([new THREE.Vector2(-d / 2, 0), new THREE.Vector2(d / 2, 0), new THREE.Vector2(0, 1.15)]);
  for (const s of [-1, 1]) { const gm = mesh(new THREE.ShapeGeometry(gab), wm, s * (w / 2 + .001), h, 0); gm.rotation.y = s * Math.PI / 2; g.add(gm); }
  // дверь с красными полосками-куплетами
  const dr = mesh(new THREE.PlaneGeometry(1.0, 1.9), M('#ffffff', { map: plankTex(1, 2, [96, 60, 38]), roughness: .8 }), 0, .95, d / 2 + .01, false); g.add(dr);
  for (const s of [-1, 1]) g.add(mesh(new THREE.PlaneGeometry(.18, 1.5), M('#c41a14', { roughness: .9 }), s * .65, 1.05, d / 2 + .012, false));
  g.add(mesh(new THREE.PlaneGeometry(1.2, .2), M('#c41a14'), 0, 2.05, d / 2 + .012, false));
  // окна с решёткой
  const lat = ctex(128, 128, (c, ww, hh) => { c.fillStyle = '#f0e2c0'; c.fillRect(0, 0, ww, hh); c.strokeStyle = '#4a2e1c'; c.lineWidth = 7; for (let i = 0; i <= 4; i++) { c.beginPath(); c.moveTo(i * 32, 0); c.lineTo(i * 32, hh); c.stroke(); c.beginPath(); c.moveTo(0, i * 32); c.lineTo(ww, i * 32); c.stroke(); } c.strokeRect(0, 0, ww, hh); });
  for (const s of [-1, 1]) g.add(mesh(new THREE.PlaneGeometry(.8, .8), new THREE.MeshStandardMaterial({ map: lat, roughness: .9, emissive: '#ffb050', emissiveIntensity: o.lit ? .8 : 0, emissiveMap: o.lit ? lat : null }), s * w * .3, 1.5, d / 2 + .011, false));
  g.userData = { h, w, d, roof: h + 1.2 }; return g; }

export function well() { const g = new THREE.Group(), st = M('#ffffff', { map: mudTex(3, 1, [130, 126, 118]), roughness: 1 });
  g.add(mesh(new THREE.CylinderGeometry(.7, .75, .75, 20, 1, true), st, 0, .37, 0)); g.add(mesh(new THREE.TorusGeometry(.7, .08, 8, 24), M('#8a867c'), 0, .75, 0).rotateX(Math.PI / 2));
  g.add(mesh(new THREE.CircleGeometry(.68, 20), M('#0a0c10', { roughness: .1, metalness: .6 }), 0, .45, 0, false).rotateX(-Math.PI / 2));
  const wd = M('#5a3e28', { roughness: .9 }); for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(.1, 1.6, .1), wd, s * .75, .8, 0)); g.add(mesh(new THREE.CylinderGeometry(.06, .06, 1.6, 8), wd, 0, 1.45, 0).rotateZ(Math.PI / 2));
  const bk = mesh(new THREE.CylinderGeometry(.13, .1, .22, 12), M('#6a5a48', { metalness: .3 }), 0, 1.05, 0); g.add(bk); g.add(mesh(new THREE.CylinderGeometry(.005, .005, .35, 4), M('#ccc'), 0, 1.3, 0)); return g; }

export function tree(h = 5, i = 0) { const g = new THREE.Group(), bm = M('#4a3626', { roughness: 1 });
  g.add(mesh(new THREE.CylinderGeometry(.14, .22, h * .6, 8), bm, 0, h * .3, 0));
  for (let k = 0; k < 3; k++) { const br = mesh(new THREE.CylinderGeometry(.04, .08, h * .35, 6), bm, 0, 0, 0); const a = k / 3 * Math.PI * 2 + hash(i); br.position.set(Math.cos(a) * .35, h * .62, Math.sin(a) * .35); br.rotation.set(Math.sin(a) * .7, 0, -Math.cos(a) * .7); g.add(br); }
  for (let k = 0; k < 7; k++) { const a = hash(i * 9 + k) * 7, r = .5 + hash(k + i) * 1.0; const c = mesh(new THREE.IcosahedronGeometry(.75 + hash(k * 3 + i) * .45, 1), M(['#4a7a3a', '#5a8a42', '#3e6a32'][k % 3], { roughness: 1, flatShading: true }), Math.cos(a) * r, h * .72 + hash(k + 2 + i) * h * .25, Math.sin(a) * r); g.add(c); } return g; }

/* ---------- шумелки ---------- */
export function gong(r = .3) { const g = new THREE.Group(); const br = M('#c8a040', { metalness: .85, roughness: .3 });
  const d = mesh(new THREE.CylinderGeometry(r, r, .03, 32), br, 0, 0, 0); d.rotation.x = Math.PI / 2; g.add(d); const b = mesh(new THREE.SphereGeometry(r * .25, 16, 8), br, 0, 0, .02); b.scale.z = .4; g.add(b);
  g.add(mesh(new THREE.TorusGeometry(r, .02, 6, 32), M('#8a6a2a', { metalness: .8, roughness: .4 }), 0, 0, 0)); g.add(mesh(new THREE.TorusGeometry(.06, .01, 6, 12), M('#8a5a30'), 0, r + .05, 0)); return g; }
export function mallet(col = '#c41a14') { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.015, .015, .4, 6), M('#7a5030'), 0, .2, 0)); g.add(mesh(new THREE.SphereGeometry(.05, 12, 8), M(col, { roughness: .9 }), 0, .42, 0)); return g; }
export function drum(r = .32, h = .4) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(r, r, h, 24), M('#b81812', { roughness: .5 }), 0, 0, 0));
  for (const s of [-1, 1]) { g.add(mesh(new THREE.CircleGeometry(r * .97, 24), M('#e8d8b0', { roughness: .8 }), 0, s * (h / 2 + .002), 0, false).rotateX(-s * Math.PI / 2)); g.add(mesh(new THREE.TorusGeometry(r, .02, 6, 24), M('#2a1a10'), 0, s * h / 2, 0).rotateX(Math.PI / 2)); }
  for (let k = 0; k < 16; k++) { const a = k / 16 * Math.PI * 2; g.add(mesh(new THREE.SphereGeometry(.012, 6, 4), M('#d8b040', { metalness: .8 }), Math.cos(a) * r, h / 2 - .03, Math.sin(a) * r)); } return g; }
export function pot(r = .16) { const g = new THREE.Group(); const m = M('#9aa0a8', { metalness: .8, roughness: .35 }); g.add(mesh(new THREE.CylinderGeometry(r, r * .85, r * .8, 20, 1, true), M('#9aa0a8', { metalness: .8, roughness: .35, side: THREE.DoubleSide }), 0, 0, 0));
  g.add(mesh(new THREE.CircleGeometry(r * .85, 20), m, 0, -r * .4, 0, false).rotateX(Math.PI / 2)); g.add(mesh(new THREE.CylinderGeometry(.015, .015, r * 1.3, 6), M('#3a2a1a'), r * 1.4, r * .3, 0).rotateZ(Math.PI / 2)); return g; }
export function stick() { return mesh(new THREE.CylinderGeometry(.012, .016, .38, 6), M('#8a6038'), 0, 0, 0); }

/* ---------- воробей ---------- */
const sparrowMats = () => ({ body: M('#8a6040', { roughness: .9 }), belly: M('#d8c8a8', { roughness: .9 }), cap: M('#6a4a34', { roughness: .9 }), wing: M('#5a3a24', { roughness: .9, side: THREE.DoubleSide }), beak: M('#2a2420'), eye: M('#050505', { roughness: .2 }), cheek: M('#f0ece4') });
let SM = null;
export function sparrow(s = 1) { SM = SM || sparrowMats(); const g = new THREE.Group(), b = new THREE.Group(); g.add(b);
  const body = mesh(new THREE.SphereGeometry(.07, 14, 10), SM.body, 0, 0, 0, false); body.scale.set(.85, .8, 1.25); b.add(body);
  const bel = mesh(new THREE.SphereGeometry(.062, 12, 8), SM.belly, 0, -.018, .02, false); bel.scale.set(.8, .7, 1.1); b.add(bel);
  const hd = new THREE.Group(); hd.position.set(0, .05, .08); b.add(hd); hd.add(mesh(new THREE.SphereGeometry(.045, 12, 10), SM.cap, 0, 0, 0, false)); hd.add(mesh(new THREE.SphereGeometry(.035, 10, 8), SM.cheek, 0, -.012, .014, false));
  const bk = mesh(new THREE.ConeGeometry(.013, .035, 6), SM.beak, 0, -.005, .055, false); bk.rotation.x = Math.PI / 2; hd.add(bk);
  for (const x of [-1, 1]) hd.add(mesh(new THREE.SphereGeometry(.009, 6, 6), SM.eye, x * .03, .008, .03, false));
  const tail = mesh(new THREE.BoxGeometry(.05, .008, .08), SM.wing, 0, .01, -.11, false); tail.rotation.x = -.3; b.add(tail);
  const wings = []; for (const x of [-1, 1]) { const p = new THREE.Group(); p.position.set(x * .045, .02, 0); b.add(p); const w = mesh(new THREE.PlaneGeometry(.13, .09), SM.wing, x * .065, 0, -.01, false); w.rotation.x = -Math.PI / 2; p.add(w); wings.push({ p, x }); }
  g.scale.setScalar(s);
  // flap(t, sp, amp): машет; fold(): сложить крылья (сидит/лежит); look(y)
  g.userData = { head: hd, body: b, flap(t, sp = 30, amp = 1) { wings.forEach(({ p, x }) => p.rotation.z = x * Math.sin(t * sp) * .9 * amp); }, fold() { wings.forEach(({ p, x }) => { p.rotation.z = -x * 1.25; }); } };
  return g; }
// стая: n воробьёв носятся по кругу над центром; u(t, tired 0..1)
export function flock(n = 30, c = [0, 6, 0], R = 6) { const g = new THREE.Group(), B = []; for (let i = 0; i < n; i++) { const s = sparrow(1.2); g.add(s); B.push(s); }
  g.userData.u = (t, tired = 0) => B.forEach((s, i) => { const sp = (.5 + hash(i) * .5) * (1 - tired * .5), a = hash(i + 1) * 7 + t * sp * (i % 2 ? 1 : -1), r = R * (.4 + hash(i + 2) * .6), y = c[1] + Math.sin(t * 1.3 + i) * 1.2 + (hash(i + 3) - .5) * 3 - tired * 2;
    s.position.set(c[0] + Math.cos(a) * r, y, c[2] + Math.sin(a) * r); s.rotation.set(0, -a + (i % 2 ? 0 : Math.PI), 0); s.userData.flap(t + i, 32 - tired * 14, 1 - tired * .3); }); return g; }

/* ---------- прочее ---------- */
export function armband(p) { // красная повязка на левое плечо toon-персонажа
  const b = mesh(new THREE.CylinderGeometry(.072, .072, .07, 16, 1, true), M('#d01010', { roughness: .8, side: THREE.DoubleSide }), 0, -.13, 0); p.arms[1].sh.add(b); return b; }
export function shovel() { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.02, .02, 1.2, 6), M('#7a5030'), 0, .6, 0));
  const bl = mesh(new THREE.BoxGeometry(.28, .32, .02), M('#6a6e74', { metalness: .7, roughness: .4 }), 0, -.15, 0); g.add(bl); return g; }
export function grainSack() { const g = new THREE.Group(); const s = mesh(new THREE.SphereGeometry(.35, 16, 12), M('#c8b080', { roughness: 1 }), 0, .32, 0); s.scale.set(1, 1.15, .9); g.add(s);
  const top = mesh(new THREE.CylinderGeometry(.33, .33, .04, 16), M('#e0c060', { roughness: 1 }), 0, .7, 0); g.add(top);
  const t = ctex(128, 64, (c, w, h) => { c.fillStyle = '#c8b080'; c.fillRect(0, 0, w, h); c.fillStyle = '#b8100c'; c.font = '900 40px Mont, Arial'; c.textAlign = 'center'; c.fillText('4 КГ', w / 2, 46); });
  g.add(mesh(new THREE.PlaneGeometry(.4, .2), new THREE.MeshStandardMaterial({ map: t }), 0, .35, .33, false)); return g; }
// посольство: классическое здание с колоннами, флаг сверху белый, снизу красный, стена с воротами
export function embassy() { const g = new THREE.Group(), pl = M('#ffffff', { map: mudTex(4, 2, [226, 216, 196]), roughness: .9 });
  g.add(mesh(new THREE.BoxGeometry(16, 9, 8), pl, 0, 4.5, -4)); g.add(mesh(new THREE.BoxGeometry(16.6, .6, 8.6), M('#d8ccb4'), 0, 9.2, -4));
  for (let i = 0; i < 6; i++) g.add(mesh(new THREE.CylinderGeometry(.32, .36, 6.6, 16), M('#efe8da', { roughness: .6 }), -4 + i * 1.6, 3.6, .4));
  const ped = new THREE.Shape([new THREE.Vector2(-5.2, 0), new THREE.Vector2(5.2, 0), new THREE.Vector2(0, 2)]); g.add(mesh(new THREE.ExtrudeGeometry(ped, { depth: .6, bevelEnabled: false }), M('#e8e0cc'), 0, 6.9, .1));
  g.add(mesh(new THREE.BoxGeometry(10.6, .5, 1.2), M('#e8e0cc'), 0, 6.9, .4));
  for (let x = -7; x <= 7; x += 2.2) for (const y of [2.2, 6.2]) if (Math.abs(x) > 5) g.add(mesh(new THREE.PlaneGeometry(1.1, 1.8), M('#1a2230', { roughness: .1, metalness: .5 }), x, y, .01, false));
  const fp = mesh(new THREE.CylinderGeometry(.05, .05, 4, 6), M('#ccc', { metalness: .6 }), 0, 11, -1); g.add(fp);
  const ft = ctex(128, 80, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h / 2); c.fillStyle = '#d4143a'; c.fillRect(0, h / 2, w, h / 2); });
  const f = mesh(new THREE.PlaneGeometry(2.2, 1.35, 12, 1), new THREE.MeshStandardMaterial({ map: ft, side: THREE.DoubleSide, roughness: .9 }), 1.1, 12.3, -1, false); g.add(f); const p = f.geometry.attributes.position, b = p.array.slice();
  const wl = M('#ffffff', { map: mudTex(10, 1, [150, 70, 60]), roughness: 1 }); for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(13, 2.6, .5), wl, s * 8.5, 1.3, 7));
  const gt = mesh(new THREE.BoxGeometry(4, 2.4, .2), M('#2a2420', { metalness: .5, roughness: .5 }), 0, 1.2, 7); g.add(gt);
  g.userData.u = t => { for (let i = 0; i < p.count; i++) { const x = b[i * 3] + 1.1; p.array[i * 3 + 2] = Math.sin(x * 3 - t * 5) * .08 * x; } p.needsUpdate = true; }; return g; }
// громкоговоритель на столбе
export function loudspeaker(h = 6) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.1, .13, h, 8), M('#3a2a1e', { roughness: .9 }), 0, h / 2, 0));
  for (const a of [0, 2.4]) { const s = new THREE.Group(); s.position.set(0, h - .3, 0); s.rotation.y = a; const hn = mesh(new THREE.CylinderGeometry(.32, .06, .7, 18, 1, true), M('#6a6a60', { metalness: .5, roughness: .4, side: THREE.DoubleSide }), 0, 0, .35); hn.rotation.x = Math.PI / 2; s.add(hn); g.add(s); } return g; }
// фонарь «летучая мышь»
export function lamp(on = true) { const g = new THREE.Group(); const mm = M('#3a3a36', { metalness: .6, roughness: .45 });
  g.add(mesh(new THREE.CylinderGeometry(.09, .1, .08, 14), mm, 0, .04, 0)); g.add(mesh(new THREE.CylinderGeometry(.075, .075, .17, 14), new THREE.MeshStandardMaterial({ color: '#ffe4b0', emissive: '#ffb050', emissiveIntensity: 1.6, transparent: true, opacity: .8 }), 0, .17, 0));
  g.add(mesh(new THREE.ConeGeometry(.09, .07, 14), mm, 0, .29, 0)); const gl = glow('#ffb050', 1.4, .9); gl.position.set(0, .17, 0); g.add(gl);
  const L = new THREE.PointLight('#ffae55', 5, 9, 1.4); L.position.set(0, .3, 0); g.add(L); g.userData = { L, gl }; return g; }
