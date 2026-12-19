// Камбоджа, 1975: рисовые чеки с водой, сахарные пальмы, хижины на сваях, гамак, керосиновый фонарь,
// листовка, обрывок газеты, очки, пустой город (шопхаусы), брошенные машины, громкоговоритель.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog } from './kit_r.js';
import { plasterTex } from './kit_c.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, plasterTex };

const TX = {};
function cached(key, make, rep) { if (!TX[key]) TX[key] = make(); const t = TX[key].clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); return t; }

/* ---------- текстуры ---------- */
export const mudTex2 = (rx, ry) => cached('mud2', () => ctex(512, 512, (c, w, h) => { c.fillStyle = '#6a5236'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 1800; i++) { const v = hash(i); c.fillStyle = `rgba(${v > .5 ? 120 : 50},${v > .5 ? 96 : 38},${v > .5 ? 64 : 24},${.15 + hash(i + 1) * .3})`; c.beginPath(); c.ellipse(hash(i + 2) * w, hash(i + 3) * h, 2 + hash(i + 4) * 9, 1 + hash(i + 5) * 4, hash(i + 6) * 3, 0, 7); c.fill(); } }), [rx, ry]);
export const waterTex = (rx, ry) => cached('water', () => ctex(512, 512, (c, w, h) => { c.fillStyle = '#7a8a6a'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 900; i++) { c.fillStyle = `rgba(${hash(i) > .5 ? 200 : 60},${hash(i) > .5 ? 210 : 80},${hash(i) > .5 ? 190 : 50},${.05 + hash(i + 1) * .08})`; c.fillRect(hash(i + 2) * w, hash(i + 3) * h, 10 + hash(i + 4) * 40, 1 + hash(i + 5) * 2); } }), [rx, ry]);
export const weaveTex = (rx, ry, tone = [176, 140, 92]) => cached('weave' + tone, () => ctex(256, 256, (c, w, h) => { const n = 16, s = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = .78 + hash(i * 31 + j) * .3, hz = (i + j) % 2; c.fillStyle = `rgb(${tone[0] * v | 0},${tone[1] * v | 0},${tone[2] * v | 0})`; c.fillRect(i * s, j * s, s, s);
    c.fillStyle = 'rgba(0,0,0,.25)'; if (hz) c.fillRect(i * s, j * s + s - 2, s, 2); else c.fillRect(i * s + s - 2, j * s, 2, s); } }), [rx, ry]);
export const thatchTex = (rx, ry) => cached('thatch', () => ctex(256, 256, (c, w, h) => { c.fillStyle = '#7a6438'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 1400; i++) { const v = hash(i); c.strokeStyle = `rgba(${v > .5 ? 196 : 90},${v > .5 ? 170 : 70},${v > .5 ? 110 : 40},${.35 + hash(i + 1) * .4})`; c.lineWidth = 1 + hash(i + 2) * 2; const x = hash(i + 3) * w, y = hash(i + 4) * h; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (hash(i + 5) - .5) * 8, y + 18 + hash(i + 6) * 30); c.stroke(); } }), [rx, ry]);

/* ---------- природа ---------- */
// рисовый чек: вода + ростки рядами. Возвращает группу и функцию покачивания.
export function paddy(w = 30, d = 30, o = {}) {
  const g = new THREE.Group();
  const wt = mesh(new THREE.PlaneGeometry(w, d), M('#ffffff', { map: waterTex(w / 8, d / 8), roughness: .08, metalness: .55, envMapIntensity: 1.2 }), 0, .02, 0, false); wt.rotation.x = -Math.PI / 2; g.add(wt);
  const mud = mesh(new THREE.PlaneGeometry(w, d), M('#ffffff', { map: mudTex2(w / 6, d / 6), roughness: 1 }), 0, -.05, 0, false); mud.rotation.x = -Math.PI / 2; g.add(mud);
  // кустик риса: 5 тонких изогнутых листьев
  const blades = []; for (let b = 0; b < 5; b++) { const bg = new THREE.PlaneGeometry(.035, .5, 1, 4); const pos = bg.attributes.position; for (let v = 0; v < pos.count; v++) { const y = pos.getY(v) + .25; pos.setY(v, y); pos.setZ(v, y * y * .55); pos.setX(v, pos.getX(v) * (1 - y * 1.6)); } bg.rotateY(b / 5 * Math.PI * 2 + .3); bg.rotateZ((b % 2 ? 1 : -1) * .12); blades.push(bg); }
  const geo = mergeGeometries(blades); geo.computeVertexNormals();
  const n = Math.min(o.n || 2600, Math.floor(w * d / ((o.step || .55) ** 2)));
  const inst = new THREE.InstancedMesh(geo, M(o.col || '#6aa83a', { roughness: .65, side: THREE.DoubleSide }), n); inst.castShadow = true; inst.receiveShadow = true;
  const d0 = new THREE.Object3D(), base = []; let k = 0; const st = o.step || .55;
  for (let x = -w / 2 + .3; x < w / 2 && k < n; x += st) for (let z = -d / 2 + .3; z < d / 2 && k < n; z += st) {
    if (o.skip && o.skip(x, z)) continue; const px = x + (hash(k) - .5) * .12, pz = z + (hash(k + 7) - .5) * .12, s = .7 + hash(k + 3) * .6;
    base.push([px, pz, s, hash(k + 9) * 6]); d0.position.set(px, 0, pz); d0.scale.set(s, s * (.8 + hash(k + 4) * .4), s); d0.rotation.set((hash(k + 5) - .5) * .15, hash(k + 6) * 6, (hash(k + 8) - .5) * .3); d0.updateMatrix(); inst.setMatrixAt(k, d0.matrix);
    inst.setColorAt(k, new THREE.Color(o.col || '#6aa83a').multiplyScalar(.75 + hash(k + 2) * .45)); k++; }
  inst.count = k; g.add(inst);
  g.userData.sway = (t, amp = .12) => { for (let i = 0; i < k; i++) { const b = base[i]; d0.position.set(b[0], 0, b[1]); d0.scale.set(b[2], b[2], b[2]); d0.rotation.set(Math.sin(t * 1.6 + b[0] * .5 + b[3]) * amp, b[3], Math.sin(t * 1.3 + b[1] * .5) * amp * .6); d0.updateMatrix(); inst.setMatrixAt(i, d0.matrix); } inst.instanceMatrix.needsUpdate = true; };
  return g;
}
// земляной вал между чеками
export function dike(len = 30, w = .9) { const m = mesh(new THREE.BoxGeometry(w, .35, len), M('#ffffff', { map: mudTex2(1, len / 3), roughness: 1 }), 0, .1, 0); return m; }
// сахарная пальма: тонкий ствол, круглая крона из веерных листьев
export function palm(h = 9, i = 0) {
  const g = new THREE.Group(); const tm = M('#5a4636', { roughness: .95 }); let x = 0, z = 0; const segs = 6, lean = (hash(i) - .5) * .25;
  for (let k = 0; k < segs; k++) { const y0 = k * h / segs; const seg = mesh(new THREE.CylinderGeometry(.16 - k * .012, .19 - k * .012, h / segs + .05, 10), tm, x, y0 + h / segs / 2, z); seg.rotation.z = -lean; g.add(seg); x += Math.sin(lean) * h / segs; }
  const lm = M('#3a6a2a', { roughness: .7, side: THREE.DoubleSide }), lm2 = M('#5a8a34', { roughness: .7, side: THREE.DoubleSide });
  const crown = new THREE.Group(); crown.position.set(x, h, z); g.add(crown);
  for (let k = 0; k < 26; k++) { const a = k / 26 * Math.PI * 2 + hash(k + i) * .3, up = (hash(k * 3 + i) - .35) * 1.6;
    const lf = new THREE.Group(); lf.rotation.set(0, a, 0); const stem = mesh(new THREE.CylinderGeometry(.025, .035, 1.4, 5), tm, 0, 0, .7); stem.rotation.x = Math.PI / 2; lf.add(stem);
    const fan = mesh(new THREE.CircleGeometry(1.15, 16, -1.1, 2.2), k % 3 ? lm : lm2, 0, 0, 2.1); fan.rotation.x = -Math.PI / 2 + .2; lf.add(fan);
    lf.rotation.x = -up * .5; crown.add(lf); }
  g.userData.crown = crown; return g;
}
export function bush(r = .8, i = 0) { const g = new THREE.Group(); for (let k = 0; k < 6; k++) { const b = mesh(new THREE.SphereGeometry(r * (.5 + hash(k + i) * .5), 12, 8), M(['#3a5a26', '#4a6a2e', '#2e4a20'][k % 3], { roughness: .9 }), (hash(k * 2 + i) - .5) * r * 1.6, r * .5, (hash(k * 3 + i) - .5) * r * 1.6); g.add(b); } return g; }

/* ---------- деревня ---------- */
// хижина на сваях: плетёные стены, соломенная двускатная крыша, лестница, тёмный дверной проём
export function hut(o = {}) {
  const w = o.w || 3.6, d = o.d || 3, ph = o.ph || 1.6, wh = 1.7, g = new THREE.Group();
  const wood = M('#4a3626', { roughness: .9 });
  for (const x of [-w / 2 + .1, 0, w / 2 - .1]) for (const z of [-d / 2 + .1, d / 2 - .1]) g.add(mesh(new THREE.CylinderGeometry(.07, .08, ph + wh, 7), wood, x, (ph + wh) / 2, z));
  g.add(mesh(new THREE.BoxGeometry(w + .3, .1, d + .3), M('#ffffff', { map: plankTex(2, 2, [92, 70, 48]), roughness: .9 }), 0, ph, 0));
  const wm = M('#ffffff', { map: weaveTex(2, 1, o.tone || [176, 140, 92]), roughness: .95 });
  const back = mesh(new THREE.BoxGeometry(w, wh, .05), wm, 0, ph + wh / 2, -d / 2); g.add(back);
  for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(.05, wh, d), wm, s * w / 2, ph + wh / 2, 0));
  // фасад с дверным проёмом
  const dw = .8; for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry((w - dw) / 2, wh, .05), wm, s * (dw / 2 + (w - dw) / 4), ph + wh / 2, d / 2));
  g.add(mesh(new THREE.BoxGeometry(dw, .35, .05), wm, 0, ph + wh - .17, d / 2));
  const dark = mesh(new THREE.PlaneGeometry(dw, wh - .35), M('#0a0604', { roughness: 1 }), 0, ph + (wh - .35) / 2, d / 2 - .3, false); g.add(dark);
  // крыша: два ската
  const tm = M('#ffffff', { map: thatchTex(3, 2), roughness: 1, side: THREE.DoubleSide }), rl = Math.hypot(d / 2 + .5, 1.3);
  for (const s of [-1, 1]) { const r = mesh(new THREE.PlaneGeometry(w + .9, rl), tm, 0, ph + wh + .62, s * (d / 4 + .12)); r.rotation.x = -s * (Math.PI / 2 - Math.atan2(1.3, d / 2 + .5)); g.add(r); }
  const gab = new THREE.Shape([new THREE.Vector2(-d / 2, 0), new THREE.Vector2(d / 2, 0), new THREE.Vector2(0, 1.25)]);
  for (const s of [-1, 1]) { const gm = mesh(new THREE.ShapeGeometry(gab), wm, s * w / 2, ph + wh, 0); gm.rotation.y = Math.PI / 2; g.add(gm); }
  // лестница
  const lad = new THREE.Group(); for (const s of [-1, 1]) lad.add(mesh(new THREE.BoxGeometry(.06, 1.9, .06), wood, s * .25, .95, 0)); for (let k = 0; k < 5; k++) lad.add(mesh(new THREE.BoxGeometry(.5, .04, .05), wood, 0, .25 + k * .35, 0));
  lad.position.set(0, 0, d / 2 + .55); lad.rotation.x = -.42; g.add(lad);
  g.userData = { ph, wh, d, w, door: new THREE.Vector3(0, ph + .8, d / 2) };
  return g;
}
// гамак между двумя столбами; userData.swing(t, k)
export function hammock(col = '#7a5a8a', len = 2.4) {
  const g = new THREE.Group(); const wood = M('#4a3626', { roughness: .9 });
  for (const s of [-1, 1]) g.add(mesh(new THREE.CylinderGeometry(.07, .08, 1.9, 7), wood, s * len / 2, .95, 0));
  const pivot = new THREE.Group(); pivot.position.set(0, 1.55, 0); g.add(pivot);
  const curve = new THREE.QuadraticBezierCurve3(new THREE.Vector3(-len / 2, 0, 0), new THREE.Vector3(0, -1.1, 0), new THREE.Vector3(len / 2, 0, 0));
  const cl = mesh(new THREE.TubeGeometry(curve, 24, .2, 8), M(col, { roughness: .95 }), 0, 0, 0); cl.scale.z = .9; pivot.add(cl);
  g.userData.swing = (t, k = 1) => { pivot.rotation.x = Math.sin(t * 1.4) * .18 * k; }; return g;
}
// керосиновый «штормовой» фонарь
export function lantern(on = true) {
  const g = new THREE.Group(); const mm = M('#3a3a36', { metalness: .6, roughness: .45 });
  g.add(mesh(new THREE.CylinderGeometry(.09, .1, .08, 14), mm, 0, .04, 0));
  g.add(mesh(new THREE.CylinderGeometry(.075, .075, .17, 14), new THREE.MeshStandardMaterial({ color: '#ffe4b0', emissive: '#ffb050', emissiveIntensity: 1.6, transparent: true, opacity: .8 }), 0, .17, 0));
  g.add(mesh(new THREE.ConeGeometry(.09, .07, 14), mm, 0, .29, 0)); const hd = mesh(new THREE.TorusGeometry(.08, .008, 6, 20, Math.PI), mm, 0, .32, 0); g.add(hd);
  const gl = glow('#ffb050', 1.4, .9); gl.position.set(0, .17, 0); g.add(gl);
  const L = new THREE.PointLight('#ffae55', 6, 9, 1.4); L.position.set(0, .2, 0); L.castShadow = true; L.shadow.mapSize.set(512, 512); g.add(L);
  g.userData = { L, gl, set(k) { L.intensity = 6 * k; gl.material.opacity = .9 * k; } }; if (!on) g.userData.set(0); return g;
}
// громкоговоритель на столбе
export function speakerPole(h = 6) {
  const g = new THREE.Group(); const wood = M('#3a2a1e', { roughness: .9 }), mt = M('#5a5a52', { metalness: .5, roughness: .5 });
  g.add(mesh(new THREE.CylinderGeometry(.1, .13, h, 8), wood, 0, h / 2, 0));
  for (const a of [0, 2.2]) { const s = new THREE.Group(); s.position.set(0, h - .3, 0); s.rotation.y = a; const horn = mesh(new THREE.CylinderGeometry(.32, .06, .7, 18, 1, true), M('#6a6a60', { metalness: .5, roughness: .4, side: THREE.DoubleSide }), 0, 0, .45); horn.rotation.x = Math.PI / 2 + .25; s.add(horn); s.add(mesh(new THREE.CylinderGeometry(.08, .08, .2, 10), mt, 0, 0, .1)); g.add(s); }
  g.add(mesh(new THREE.CylinderGeometry(.008, .008, 40, 4), M('#111'), 0, h - .5, -20)).rotation.x = Math.PI / 2;
  return g;
}

/* ---------- предметы ---------- */
// листовка: красная шапка, строки «текста», колосья риса. flip — вверх ногами
export function leaflet(flip = false) {
  const t = ctex(256, 360, (c, w, h) => { c.fillStyle = '#e6dcc4'; c.fillRect(0, 0, w, h); c.fillStyle = '#a8141a'; c.fillRect(14, 14, w - 28, 70);
    c.fillStyle = '#f0d040'; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(70 + i * 58, 74); c.lineTo(100 + i * 58, 24); c.lineTo(110 + i * 58, 74); c.fill(); }
    c.fillStyle = '#2a2420'; for (let i = 0; i < 11; i++) { let x = 20; while (x < w - 30) { const ww = 8 + hash(i * 17 + x) * 26; c.fillRect(x, 108 + i * 20, ww, 8); x += ww + 6; } }
    c.fillStyle = '#a8141a'; c.fillRect(14, h - 40, w - 28, 18); });
  const m = mesh(new THREE.PlaneGeometry(.42, .59), new THREE.MeshStandardMaterial({ map: t, color: '#a49c8c', roughness: .95, side: THREE.DoubleSide }), 0, 0, 0, false); if (flip) m.rotation.z = Math.PI; return m;
}
// обрывок газеты с одним читаемым словом
export function scrap(word = 'LIBERTÉ', wet = .3) {
  const t = ctex(512, 360, (c, w, h) => { c.fillStyle = '#d8d0bc'; c.beginPath(); c.moveTo(10, 30); for (let x = 10; x <= w - 10; x += 22) c.lineTo(x, 18 + hash(x) * 24); for (let y = 30; y <= h - 20; y += 22) c.lineTo(w - 10 - hash(y) * 24, y); for (let x = w - 10; x >= 10; x -= 22) c.lineTo(x, h - 14 - hash(x + 3) * 26); c.closePath(); c.fill(); c.save(); c.clip();
    c.fillStyle = '#4a4440'; for (let i = 0; i < 14; i++) { let x = 30; while (x < w - 40) { const ww = 10 + hash(i * 13 + x) * 30; if (!(i > 4 && i < 9)) c.fillRect(x, 40 + i * 22, ww, 7); x += ww + 7; } }
    c.fillStyle = '#141210'; c.font = '900 96px Georgia, serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(word, w / 2, h / 2 + 4);
    c.fillStyle = `rgba(90,70,40,${wet})`; for (let i = 0; i < 40; i++) { c.beginPath(); c.ellipse(hash(i) * w, hash(i + 1) * h, 10 + hash(i + 2) * 50, 6 + hash(i + 3) * 30, hash(i + 4) * 3, 0, 7); c.fill(); } c.restore(); });
  return mesh(new THREE.PlaneGeometry(.5, .35), new THREE.MeshStandardMaterial({ map: t, color: '#b0a898', roughness: .95, transparent: true, alphaTest: .1, side: THREE.DoubleSide }), 0, 0, 0, false);
}
// очки в тонкой оправе; dirt 0..1 — земля на стёклах
export function glasses(dirt = 0) {
  const g = new THREE.Group(); const fm = M('#1a1612', { metalness: .6, roughness: .35 });
  const lt = ctex(128, 128, (c, w, h) => { c.clearRect(0, 0, w, h); for (let i = 0; i < 60 * dirt; i++) { c.fillStyle = `rgba(${70 + hash(i) * 40},${50 + hash(i) * 30},30,${.5 + hash(i + 1) * .45})`; c.beginPath(); c.ellipse(hash(i + 2) * w, hash(i + 3) * h, 3 + hash(i + 4) * 14, 2 + hash(i + 5) * 9, hash(i + 6) * 3, 0, 7); c.fill(); } });
  for (const s of [-1, 1]) { const rim = mesh(new THREE.TorusGeometry(.07, .007, 8, 32), fm, s * .085, 0, 0); g.add(rim);
    const lens = mesh(new THREE.CircleGeometry(.068, 32), new THREE.MeshPhysicalMaterial({ color: '#dfe8ec', map: lt, transparent: true, opacity: .55, roughness: .05, metalness: .1, envMapIntensity: 2, side: THREE.DoubleSide }), s * .085, 0, 0, false); g.add(lens);
    const arm = mesh(new THREE.BoxGeometry(.006, .006, .26), fm, s * .158, .01, -.13); arm.rotation.y = s * .06; g.add(arm); }
  const br = mesh(new THREE.TorusGeometry(.024, .006, 6, 12, Math.PI), fm, 0, .02, 0); g.add(br); return g;
}
// мешочек-узел с вещами
export function bundle(col = '#8a5a3a', r = .22) { const b = mesh(new THREE.SphereGeometry(r, 14, 10), M(col, { roughness: .95 })); b.scale.y = .8; const k = mesh(new THREE.SphereGeometry(r * .35, 10, 8), M(col, { roughness: .95 }), 0, r * .8, 0); const g = new THREE.Group(); g.add(b, k); return g; }
// банкнота (летает по ветру)
export const noteTex = () => cached('note', () => ctex(128, 64, (c, w, h) => { c.fillStyle = '#7aa06a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#3a5a32'; c.lineWidth = 3; c.strokeRect(4, 4, w - 8, h - 8); c.fillStyle = '#3a5a32'; c.beginPath(); c.arc(w * .7, h / 2, 16, 0, 7); c.fill(); c.font = 'bold 22px serif'; c.fillText('500', 12, 40); }));
export function notes(n = 40, area = [8, 4, 20]) { const g = new THREE.Group(); const m = new THREE.MeshStandardMaterial({ map: noteTex(), roughness: .8, side: THREE.DoubleSide }); const geo = new THREE.PlaneGeometry(.32, .16); const arr = [];
  for (let i = 0; i < n; i++) { const p = mesh(geo, m, 0, 0, 0, false); g.add(p); arr.push([hash(i) * area[0] - area[0] / 2, hash(i + 1) * area[1], -hash(i + 2) * area[2], hash(i + 3) * 6]); }
  g.userData.u = t => { g.children.forEach((p, i) => { const a = arr[i]; const ground = i % 3 === 0; p.position.set(a[0] + (ground ? 0 : t * 1.4 + Math.sin(t * 2 + a[3]) * .5), ground ? .02 : Math.max(.05, a[1] * .8 + Math.sin(t * 1.7 + a[3]) * .3), a[2] + (ground ? 0 : Math.sin(t + a[3]) * .4)); p.rotation.set(ground ? -Math.PI / 2 : t * 3 + a[3], ground ? a[3] : t * 2.2 + a[3], ground ? 0 : t * 1.5); }); }; return g; }

/* ---------- город (Пномпень) ---------- */
export function shophouse(o = {}) {
  const w = o.w || 5, fl = o.fl || 3, d = 8, h = fl * 3.1, g = new THREE.Group();
  const col = o.col || [[214, 196, 150], [196, 170, 120], [180, 196, 180], [220, 180, 140]][(o.i || 0) % 4];
  g.add(mesh(new THREE.BoxGeometry(w, h, d), M('#ffffff', { map: plasterTex(w / 4, h / 4, col), roughness: .95 }), 0, h / 2, -d / 2));
  g.add(mesh(new THREE.PlaneGeometry(w * .86, 2.4), M('#0c0a08', { roughness: 1 }), 0, 1.25, .02, false));
  const sh = M(['#3a5a6a', '#5a3a2a', '#4a5a3a'][(o.i || 0) % 3], { roughness: .8 });
  for (let f = 1; f < fl; f++) { const y = f * 3.1;
    g.add(mesh(new THREE.BoxGeometry(w, .14, .9), M('#a89c88', { roughness: .9 }), 0, y, .45));
    for (const x of [-w * .25, w * .25]) { const op = hash(f * 7 + x + (o.i || 0)) > .5; g.add(mesh(new THREE.BoxGeometry(1.1, 1.8, .06), op ? M('#0c0a08') : sh, x, y + 1.25, .03)); }
    const rail = mesh(new THREE.BoxGeometry(w, .5, .04), M('#2a2622', { metalness: .4, roughness: .6 }), 0, y + .35, .88); g.add(rail); }
  g.add(mesh(new THREE.BoxGeometry(w + .3, .3, d + .3), M('#8a7e6a', { roughness: .9 }), 0, h + .15, -d / 2));
  return g;
}
export function oldCar(col = '#8a2a22') { const g = new THREE.Group(); const bm = M(col, { metalness: .4, roughness: .45 });
  g.add(mesh(new THREE.BoxGeometry(1.7, .6, 4.2), bm, 0, .6, 0)); g.add(mesh(new THREE.BoxGeometry(1.5, .55, 2), bm, 0, 1.15, -.2));
  g.add(mesh(new THREE.BoxGeometry(1.52, .45, 1.9), M('#1a2228', { metalness: .3, roughness: .15 }), 0, 1.15, -.2));
  for (const x of [-.8, .8]) for (const z of [-1.3, 1.3]) { const wh = mesh(new THREE.CylinderGeometry(.33, .33, .22, 16), M('#141414', { roughness: .8 }), x, .33, z); wh.rotation.z = Math.PI / 2; g.add(wh); }
  return g; }
