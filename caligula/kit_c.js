// Рим, 38 г.: инсулы, храм с колоннами, брусчатка, лавки, амфоры, печь, гончарка, стойло, пир, масляная лампа.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, horse } from './kit_r.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, horse };

const TX = {};
function cached(key, make, rep) { if (!TX[key]) TX[key] = make(); const t = TX[key].clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); return t; }

/* ---------- текстуры ---------- */
// штукатурка с облупленными местами (видна кирпичная кладка)
export const plasterTex = (rx, ry, col = [196, 120, 70]) => cached('pl' + col, () => ctex(512, 512, (c, w, h) => {
  c.fillStyle = `rgb(${col})`; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 500; i++) { const v = hash(i) > .5 ? 1.12 : .86; c.fillStyle = `rgba(${col[0] * v | 0},${col[1] * v | 0},${col[2] * v | 0},.25)`; c.beginPath(); c.ellipse(hash(i + 1) * w, hash(i + 2) * h, 10 + hash(i + 3) * 50, 6 + hash(i + 4) * 30, 0, 0, 7); c.fill(); }
  for (let k = 0; k < 5; k++) { const x = hash(k * 9) * w, y = hash(k * 9 + 1) * h, rw = 40 + hash(k) * 70, rh = 26 + hash(k + 2) * 40; c.save(); c.beginPath(); c.ellipse(x, y, rw, rh, hash(k + 5), 0, 7); c.clip(); c.fillStyle = '#7a3e26'; c.fillRect(x - rw, y - rh, rw * 2, rh * 2); c.strokeStyle = '#d8b898'; c.lineWidth = 2; for (let yy = y - rh; yy < y + rh; yy += 9) { c.beginPath(); c.moveTo(x - rw, yy); c.lineTo(x + rw, yy); c.stroke(); for (let xx = x - rw + ((yy / 9) % 2) * 14; xx < x + rw; xx += 28) { c.beginPath(); c.moveTo(xx, yy); c.lineTo(xx, yy + 9); c.stroke(); } } c.restore(); }
  const g = c.createLinearGradient(0, h * .75, 0, h); g.addColorStop(0, 'rgba(40,24,14,0)'); g.addColorStop(1, 'rgba(40,24,14,.45)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
}), [rx, ry]);
export const marbleTex = (rx, ry, tone = '#ece6dc') => cached('mb' + tone, () => ctex(512, 512, (c, w, h) => {
  c.fillStyle = tone; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(140,130,120,${.08 + hash(i) * .18})`; c.lineWidth = .5 + hash(i + 1) * 2; c.beginPath(); let x = hash(i + 2) * w, y = 0; c.moveTo(x, y); while (y < h) { x += (hash(i * 31 + y) - .5) * 40; y += 20; c.lineTo(x, y); } c.stroke(); }
}), [rx, ry]);
export const stoneTex = (rx, ry) => cached('stone', () => ctex(512, 512, (c, w, h) => { // базальтовая мостовая из многоугольников
  c.fillStyle = '#2a2826'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h + 40; y += 44) for (let x = 0; x < w + 40; x += 52) { const ox = x + ((y / 44) % 2) * 26, v = 60 + hash(x * 7 + y) * 40; c.fillStyle = `rgb(${v},${v * .96 | 0},${v * .92 | 0})`; c.beginPath(); for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2 + hash(x + y + k) * .5, r = 22 + hash(x * 3 + y + k) * 6; c.lineTo(ox + Math.cos(a) * r, y + Math.sin(a) * r * .85); } c.closePath(); c.fill(); c.strokeStyle = 'rgba(255,255,255,.06)'; c.stroke(); }
}), [rx, ry]);
export const tileTex = (rx, ry) => cached('tile', () => ctex(256, 256, (c, w, h) => {
  c.fillStyle = '#8a3a22'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 32) for (let x = 0; x < w; x += 24) { const v = .8 + hash(x + y * 3) * .4; const g = c.createLinearGradient(x, 0, x + 24, 0); g.addColorStop(0, `rgb(${110 * v | 0},${46 * v | 0},${26 * v | 0})`); g.addColorStop(.5, `rgb(${190 * v | 0},${90 * v | 0},${52 * v | 0})`); g.addColorStop(1, `rgb(${100 * v | 0},${40 * v | 0},${22 * v | 0})`); c.fillStyle = g; c.fillRect(x, y, 24, 30); }
}), [rx, ry]);

/* ---------- колонна, храм ---------- */
export function column(h = 6, r = .38, mat) {
  const g = new THREE.Group(); mat = mat || M('#c8c0b4', { map: marbleTex(1, 2), roughness: .6 });
  g.add(mesh(new THREE.BoxGeometry(r * 2.6, .25, r * 2.6), mat, 0, .125, 0));
  g.add(mesh(new THREE.CylinderGeometry(r * 1.25, r * 1.3, .2, 24), mat, 0, .33, 0));
  const sh = mesh(new THREE.CylinderGeometry(r * .88, r, h - .9, 20), mat, 0, .43 + (h - .9) / 2, 0); g.add(sh);
  for (let i = 0; i < 20; i++) { const a = i / 20 * Math.PI * 2; const fl = mesh(new THREE.BoxGeometry(.03, h - 1, .03), M('#bdb6aa', { roughness: .8 }), Math.sin(a) * r * .94, .43 + (h - .9) / 2, Math.cos(a) * r * .94, false); g.add(fl); }
  g.add(mesh(new THREE.CylinderGeometry(r * 1.4, r * .9, .3, 24), mat, 0, h - .32, 0));
  g.add(mesh(new THREE.BoxGeometry(r * 3, .2, r * 3), mat, 0, h - .1, 0));
  return g;
}
export function temple(o = {}) {
  const g = new THREE.Group(), n = o.n || 6, sp = 2.1, w = (n - 1) * sp + 2.6, d = o.d || 12, ch = 7;
  const mat = M('#c8c0b4', { map: marbleTex(3, 2), roughness: .6 });
  g.add(mesh(new THREE.BoxGeometry(w + 1, 2, d + 1), mat, 0, 1, -d / 2 + 1)); // подиум
  for (let i = 0; i < 6; i++) g.add(mesh(new THREE.BoxGeometry(w - 2, .33, .5), mat, 0, i * .33 + .16, 1.8 - i * .45)); // лестница
  for (let i = 0; i < n; i++) { const c = column(ch, .42, mat); c.position.set(-w / 2 + 1.3 + i * sp, 2, 0); g.add(c); }
  g.add(mesh(new THREE.BoxGeometry(w - 1, 6.5, d - 3), M('#b8b0a4', { map: marbleTex(2, 2, '#ddd4c6'), roughness: .7 }), 0, 5.2, -d / 2 - .5)); // целла
  g.add(mesh(new THREE.BoxGeometry(w + .4, .9, d + .4), mat, 0, 2 + ch + .45, -d / 2 + 1)); // антаблемент
  const fr = new THREE.Shape(); fr.moveTo(-w / 2 - .2, 0); fr.lineTo(w / 2 + .2, 0); fr.lineTo(0, 2.4); fr.closePath();
  const ped = mesh(new THREE.ExtrudeGeometry(fr, { depth: d + .4, bevelEnabled: false }), mat, 0, 2 + ch + .9, -d - 1 + 1 + .2); g.add(ped);
  const roof = mesh(new THREE.ExtrudeGeometry(fr, { depth: d + .3, bevelEnabled: false }), M('#ffffff', { map: tileTex(6, 6), roughness: .8 }), 0, 2 + ch + 1.0, -d + .25); roof.scale.set(1.02, 1.02, 1); g.add(roof);
  return g;
}

/* ---------- инсула (многоэтажный дом) ---------- */
export function insula(o = {}) {
  const w = o.w || 8, d = o.d || 6, fl = o.fl || 3, fh = 3, h = fl * fh, g = new THREE.Group();
  const col = o.col || [[196, 120, 70], [214, 168, 110], [170, 86, 60], [222, 196, 150]][(o.i || 0) % 4];
  const wm = M('#ffffff', { map: plasterTex(w / 4, h / 4, col), roughness: .95 });
  g.add(mesh(new THREE.BoxGeometry(w, h, d), wm, 0, h / 2, -d / 2));
  // лавки (таберны) с арками внизу
  const n = Math.max(1, Math.floor(w / 2.6)), shops = [];
  for (let i = 0; i < n; i++) { const x = -w / 2 + w / n * (i + .5);
    const op = mesh(new THREE.BoxGeometry(1.9, 2.3, .4), M('#120c08', { roughness: 1 }), x, 1.15, .02, false); g.add(op);
    const ar = mesh(new THREE.TorusGeometry(.95, .12, 6, 16, Math.PI), M('#8a4a2e', { roughness: .9 }), x, 2.3, .06); g.add(ar);
    if (o.lit && hash(i + (o.i || 0) * 7) > .35) { const L = glow('#ffb060', 2.2, .55); L.position.set(x, 1.4, .3); g.add(L); op.material = M('#3a1e0c', { emissive: '#ff8a30', emissiveIntensity: .35 }); }
    shops.push(x);
  }
  // окна верхних этажей + деревянный балкон
  for (let f = 1; f < fl; f++) for (let i = 0; i < n * 2; i++) { const x = -w / 2 + w / (n * 2) * (i + .5); const lit = o.lit && hash(f * 13 + i + (o.i || 0)) > .6;
    g.add(mesh(new THREE.BoxGeometry(.6, .9, .1), lit ? E('#ffae50', 1.4) : M('#140c08'), x, f * fh + 1.4, .02, false)); if (lit) { const L = glow('#ffa040', 1.4, .35); L.position.set(x, f * fh + 1.4, .3); g.add(L); } }
  if (fl > 1) { const bm = M('#ffffff', { map: plankTex(w / 2, 1, [90, 60, 38]), roughness: .85 }); g.add(mesh(new THREE.BoxGeometry(w * .8, .12, .9), bm, 0, fh + .05, .45)); for (let i = 0; i <= 6; i++) g.add(mesh(new THREE.BoxGeometry(.06, .8, .06), bm, -w * .4 + i * w * .8 / 6, fh + .45, .85)); g.add(mesh(new THREE.BoxGeometry(w * .8, .06, .06), bm, 0, fh + .85, .85)); }
  // карниз и черепичная крыша
  g.add(mesh(new THREE.BoxGeometry(w + .4, .25, d + .4), M('#8a5a3a'), 0, h + .12, -d / 2));
  const rf = mesh(new THREE.BoxGeometry(w + .8, .15, d / 2 + .9), M('#ffffff', { map: tileTex(w / 2, 2), roughness: .8 }), 0, h + .8, -d / 4 + .2); rf.rotation.x = .38; g.add(rf);
  const rb = mesh(new THREE.BoxGeometry(w + .8, .15, d / 2 + .9), M('#ffffff', { map: tileTex(w / 2, 2), roughness: .8 }), 0, h + .8, -d * .75 - .2); rb.rotation.x = -.38; g.add(rb);
  // бельё на верёвке
  if (o.laundry) { for (let i = 0; i < 4; i++) { const cl = mesh(new THREE.PlaneGeometry(.5, .7), M(['#e8e0cc', '#b84a3a', '#5a6a8a', '#d8b86a'][i], { side: THREE.DoubleSide, roughness: 1 }), -1.5 + i * 1, fh * 2 + 1.0, .5, false); g.add(cl); } }
  g.userData.shops = shops; return g;
}

/* ---------- предметы ---------- */
export function amphora(col = '#b8683e') {
  const pts = [[0, 0], [.05, .02], [.13, .18], [.2, .45], [.19, .65], [.1, .8], [.06, .88], [.07, .98], [0, .98]].map(p => new THREE.Vector2(p[0], p[1]));
  const g = new THREE.Group(); g.add(mesh(new THREE.LatheGeometry(pts, 20), M(col, { roughness: .75 })));
  for (const s of [-1, 1]) { const hd = mesh(new THREE.TorusGeometry(.07, .015, 6, 12, Math.PI), M(col), s * .1, .86, 0); hd.rotation.z = s * Math.PI / 2; g.add(hd); }
  return g;
}
export function pot(h = .35, col = '#b86a3e', i = 0) {
  const r = .1 + hash(i) * .08; const pts = [[0, 0], [r * .7, 0], [r, h * .35], [r * 1.05, h * .6], [r * .6, h * .9], [r * .7, h], [0, h]].map(p => new THREE.Vector2(p[0], p[1]));
  return mesh(new THREE.LatheGeometry(pts, 18), M(col, { roughness: .7 }));
}
export function bread(n = 8) { const g = new THREE.Group(); for (let i = 0; i < n; i++) { const b = mesh(new THREE.SphereGeometry(.13, 16, 10), M('#c88a40', { roughness: .8 }), (i % 4 - 1.5) * .3, .05, Math.floor(i / 4) * .3 - .15); b.scale.y = .45; g.add(b); for (let k = 0; k < 4; k++) { const cut = mesh(new THREE.BoxGeometry(.01, .02, .2), M('#6a3a14'), (i % 4 - 1.5) * .3, .11, Math.floor(i / 4) * .3 - .15, false); cut.rotation.y = k * Math.PI / 4; g.add(cut); } } return g; }
export function oven() { // кирпичная печь с огнём
  const g = new THREE.Group(); const bm = M('#ffffff', { map: plasterTex(1, 1, [150, 70, 44]), roughness: .95 });
  g.add(mesh(new THREE.BoxGeometry(2.4, 1, 2), bm, 0, .5, 0));
  const dome = mesh(new THREE.SphereGeometry(1.05, 24, 14, 0, Math.PI * 2, 0, Math.PI / 2), bm, 0, 1, 0); dome.scale.y = .8; g.add(dome);
  const mouth = mesh(new THREE.CircleGeometry(.38, 20, 0, Math.PI), E('#ff6a1a', 2.4), 0, 1.02, 1.02, false); g.add(mouth);
  const fire = glow('#ff7a20', 2.4, .9); fire.position.set(0, 1.25, 1.2); g.add(fire);
  const L = new THREE.PointLight('#ff8a3a', 5, 7, 1.6); L.position.set(0, 1.4, 1.6); g.add(L); g.userData.light = L; g.userData.fire = fire; return g;
}
export function table(w = 2, d = 1, h = .75, col = '#4a2e1a') { const g = new THREE.Group(), m = M(col, { roughness: .6 }); g.add(mesh(new THREE.BoxGeometry(w, .07, d), m, 0, h, 0)); for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) g.add(mesh(new THREE.BoxGeometry(.07, h, .07), m, x * (w / 2 - .1), h / 2, z * (d / 2 - .1))); return g; }
export function lamp(on = true) { // римская масляная лампа
  const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(.09, 16, 10), M('#a8683a', { roughness: .6 })); b.scale.set(1, .45, 1.3); g.add(b);
  g.add(mesh(new THREE.ConeGeometry(.03, .1, 8), M('#a8683a'), 0, .02, .13)).rotation.x = Math.PI / 2;
  const fl = mesh(new THREE.SphereGeometry(.025, 10, 8), E('#ffd070', 4), 0, .07, .16, false); fl.scale.y = 2; g.add(fl);
  const gl = glow('#ffb050', .9, .9); gl.position.set(0, .08, .16); g.add(gl);
  const L = new THREE.PointLight('#ffa850', 3.5, 5, 1.6); L.position.set(0, .3, .16); g.add(L);
  g.userData = { fl, gl, L, set(k) { fl.visible = k > .05; gl.material.opacity = .9 * k; L.intensity = 3.5 * k; } }; if (!on) g.userData.set(0); return g;
}
export function chariot(col = '#c9a032') {
  const g = new THREE.Group(); const gm = M(col, { metalness: .8, roughness: .3 });
  const box = new THREE.Shape(); box.moveTo(-.6, 0); box.lineTo(.6, 0); box.lineTo(.5, .9); box.quadraticCurveTo(0, 1.1, -.5, .9); box.closePath();
  const front = mesh(new THREE.ExtrudeGeometry(box, { depth: .08, bevelEnabled: false }), gm, 0, .55, .45); g.add(front);
  g.add(mesh(new THREE.BoxGeometry(1.2, .06, .9), M('#3a2414'), 0, .58, 0));
  const wheels = []; for (const s of [-1, 1]) { const wh = new THREE.Group(); wh.position.set(s * .72, .55, -.05); wh.rotation.z = Math.PI / 2; const rim = mesh(new THREE.TorusGeometry(.55, .04, 8, 24), M('#3a2414')); rim.rotation.y = Math.PI / 2; wh.add(rim); for (let k = 0; k < 6; k++) { const sp = mesh(new THREE.BoxGeometry(.03, 1.05, .03), M('#5a3a1e')); sp.rotation.x = k / 6 * Math.PI; wh.add(sp); } g.add(wh); wheels.push(wh); }
  g.add(mesh(new THREE.BoxGeometry(.06, .06, 2.4), M('#3a2414'), 0, .7, 1.6));
  g.userData.wheels = wheels; return g;
}
export function couch(col = '#8a1a2a') { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(2.2, .45, .9), M('#5a3a1e', { roughness: .5 }), 0, .22, 0)); g.add(mesh(new THREE.BoxGeometry(2.1, .18, .85), M(col, { roughness: .9 }), 0, .54, 0)); g.add(mesh(new THREE.BoxGeometry(.2, .35, .85), M(col, { roughness: .9 }), -1, .75, 0)); return g; }
export function grapes() { const g = new THREE.Group(); for (let i = 0; i < 14; i++) g.add(mesh(new THREE.SphereGeometry(.035, 8, 6), M('#4a1a4a', { roughness: .3 }), (hash(i) - .5) * .12, -i * .012, (hash(i + 3) - .5) * .12)); return g; }
export function brazier() { const g = new THREE.Group(); const bm = M('#3a3026', { metalness: .7, roughness: .4 }); g.add(mesh(new THREE.CylinderGeometry(.35, .2, .3, 16), bm, 0, 1.1, 0)); for (let i = 0; i < 3; i++) { const l = mesh(new THREE.CylinderGeometry(.025, .025, 1.1, 6), bm, Math.sin(i * 2.1) * .2, .55, Math.cos(i * 2.1) * .2); g.add(l); } const f = glow('#ff7020', 1.6, .9); f.position.y = 1.35; g.add(f); const L = new THREE.PointLight('#ff7a30', 3, 7, 1.6); L.position.y = 1.6; g.add(L); g.userData.f = f; g.userData.L = L; return g; }
export function boards(w = 2, h = 2.3) { const g = new THREE.Group(); const pm = M('#ffffff', { map: plankTex(1, 1, [100, 76, 52]), roughness: .9 }); for (let i = 0; i < 4; i++) { const b = mesh(new THREE.BoxGeometry(w + .3, .22, .06), pm, 0, .4 + i * .5, 0); b.rotation.z = (hash(i) - .5) * .25; g.add(b); } return g; }
