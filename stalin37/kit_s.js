// Москва, 1937: коммуналка (коридор, кухня, примусы, печка-голландка), дома, «воронок», газета «Правда» с портретом, лестница, дверной звонок.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, snowTex } from './kit_r.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, snowTex };

const TX = {};
function cached(key, make, rep) { if (!TX[key]) TX[key] = make(); const t = TX[key].clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); return t; }

/* ---------- портрет (вырезанная карточка из рулетки) ---------- */
export let PORTRAIT = null;
export const portraitReady = new Promise(res => { const im = new Image(); im.onload = () => { PORTRAIT = im; res(); }; im.onerror = () => res(); im.src = './cast/stalin.png'; });

/* ---------- текстуры ---------- */
export const wallpaperTex = (rx, ry, base = '#8a7a5a') => cached('wp' + base, () => ctex(256, 256, (c, w, h) => {
  c.fillStyle = base; c.fillRect(0, 0, w, h);
  for (let x = 0; x < w; x += 32) { c.fillStyle = 'rgba(255,240,200,.07)'; c.fillRect(x, 0, 12, h); }
  for (let y = 16; y < h; y += 64) for (let x = 16; x < w; x += 64) { const ox = (y / 64 % 2) * 32; c.fillStyle = 'rgba(120,40,30,.22)'; c.beginPath(); c.arc(x + ox, y, 7, 0, 7); c.fill(); c.strokeStyle = 'rgba(60,80,40,.25)'; c.lineWidth = 2; c.beginPath(); c.moveTo(x + ox, y + 7); c.quadraticCurveTo(x + ox + 8, y + 18, x + ox, y + 28); c.stroke(); }
  for (let i = 0; i < 40; i++) { c.fillStyle = `rgba(40,30,10,${.03 + hash(i) * .06})`; c.beginPath(); c.ellipse(hash(i + 1) * w, hash(i + 2) * h, 10 + hash(i + 3) * 40, 20 + hash(i + 4) * 60, 0, 0, 7); c.fill(); }
}), [rx, ry]);
export const plasterTex = (rx, ry, col = [168, 160, 140]) => cached('pl' + col, () => ctex(512, 512, (c, w, h) => {
  c.fillStyle = `rgb(${col})`; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 400; i++) { const v = hash(i) > .5 ? 1.1 : .88; c.fillStyle = `rgba(${col[0] * v | 0},${col[1] * v | 0},${col[2] * v | 0},.25)`; c.beginPath(); c.ellipse(hash(i + 1) * w, hash(i + 2) * h, 10 + hash(i + 3) * 50, 6 + hash(i + 4) * 30, 0, 0, 7); c.fill(); }
  const g = c.createLinearGradient(0, h * .8, 0, h); g.addColorStop(0, 'rgba(30,24,14,0)'); g.addColorStop(1, 'rgba(30,24,14,.4)'); c.fillStyle = g; c.fillRect(0, 0, w, h);
}), [rx, ry]);
export const tileTex = (rx, ry) => cached('kafel', () => ctex(256, 256, (c, w, h) => { // изразцы голландки
  c.fillStyle = '#d8d2c4'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const g = c.createRadialGradient(x + 32, y + 32, 4, x + 32, y + 32, 40); g.addColorStop(0, '#f2eee4'); g.addColorStop(1, '#c4bcaa'); c.fillStyle = g; c.fillRect(x + 2, y + 2, 60, 60); c.strokeStyle = 'rgba(40,60,110,.35)'; c.lineWidth = 2; c.strokeRect(x + 14, y + 14, 36, 36); }
}), [rx, ry]);

/* ---------- газета «Правда» с портретом; burn 0..1 — сгорела правая часть ---------- */
export function newsTex(o = {}) {
  const W = 512, H = 700, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  t.userData.clones = [];
  t.userData.draw = (burn = 0, stain = 0, tm = 0, hole = 0, fold = 0) => {
    c.clearRect(0, 0, W, H); c.fillStyle = o.paper || '#e6dcc4'; c.fillRect(0, 0, W, H);
    c.fillStyle = '#1a1612'; c.font = 'bold 92px Georgia'; c.textAlign = 'center'; c.fillText('ПРАВДА', W / 2, 98);
    c.fillRect(24, 116, W - 48, 4); c.font = '15px Georgia'; c.fillText('ОРГАН ЦЕНТРАЛЬНОГО КОМИТЕТА И МК ВКП(б)', W / 2, 142); c.fillRect(24, 152, W - 48, 2);
    // колонки текста
    c.fillStyle = 'rgba(30,26,20,.55)'; for (let col = 0; col < 3; col++) for (let y = 470; y < H - 20; y += 11) { const x0 = 24 + col * 158; c.fillRect(x0, y, 144 - hash(col * 99 + y) * (y % 77 < 11 ? 60 : 6), 5); }
    c.font = 'bold 30px Georgia'; c.fillStyle = '#1a1612'; c.fillText('СЛАВА ВЕЛИКОМУ', W / 2, 452);
    // портрет в рамке
    c.fillStyle = '#cfc4aa'; c.fillRect(110, 168, 292, 252);
    if (PORTRAIT) { c.save(); c.beginPath(); c.rect(114, 172, 284, 244); c.clip(); c.filter = 'grayscale(1) contrast(1.15) sepia(.25)'; const s = 284 / (PORTRAIT.width * .62), ih = PORTRAIT.height * s; c.drawImage(PORTRAIT, 114 - PORTRAIT.width * .19 * s, 172 - ih * .015, PORTRAIT.width * s, ih); c.restore(); }
    c.strokeStyle = '#1a1612'; c.lineWidth = 3; c.strokeRect(110, 168, 292, 252);
    // жирное пятно (селёдка)
    if (stain > 0) { const g = c.createRadialGradient(300, 330, 10, 300, 330, 170); g.addColorStop(0, `rgba(120,90,40,${.55 * stain})`); g.addColorStop(1, 'rgba(120,90,40,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
    // дырка (прожжена/порвана) прямо в портрете
    if (hole > 0) { c.save(); c.globalCompositeOperation = 'destination-out'; c.beginPath(); for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI * 2, r = (26 + hash(i * 3.1) * 16) * hole; c.lineTo(300 + Math.cos(a) * r, 250 + Math.sin(a) * r); } c.fill(); c.restore();
      c.save(); c.strokeStyle = 'rgba(70,50,30,.8)'; c.lineWidth = 3; c.beginPath(); for (let i = 0; i <= 24; i++) { const a = i / 24 * Math.PI * 2, r = (26 + hash(i * 3.1) * 16) * hole + 2; c.lineTo(300 + Math.cos(a) * r, 250 + Math.sin(a) * r); } c.stroke(); c.restore(); }
    // сгиб прямо через лицо
    if (fold > 0) { c.save(); const g2 = c.createLinearGradient(80, 150, 440, 420); g2.addColorStop(0, 'rgba(0,0,0,0)'); g2.addColorStop(.49, `rgba(0,0,0,${.25 * fold})`); g2.addColorStop(.5, `rgba(255,255,255,${.5 * fold})`); g2.addColorStop(.52, `rgba(0,0,0,${.35 * fold})`); g2.addColorStop(1, `rgba(0,0,0,${.1 * fold})`); c.fillStyle = g2; c.fillRect(0, 0, W, H); c.restore(); }
    // сгоревший край: волнистая граница, обугленная кайма и огонь
    if (burn > 0) {
      const edge = y => W * (1 - burn) + Math.sin(y * .03 + tm * 6) * 18 + Math.sin(y * .11 + tm * 11) * 8;
      c.save(); c.globalCompositeOperation = 'destination-out'; c.beginPath(); c.moveTo(W, 0); for (let y = 0; y <= H; y += 10) c.lineTo(edge(y), y); c.lineTo(W, H); c.closePath(); c.fill(); c.restore();
      c.save(); c.globalCompositeOperation = 'source-atop'; c.lineWidth = 34; c.strokeStyle = 'rgba(30,14,6,.9)'; c.beginPath(); for (let y = 0; y <= H; y += 10) c.lineTo(edge(y) - 6, y); c.stroke();
      c.lineWidth = 10; c.strokeStyle = '#ff8a20'; c.shadowColor = '#ff6a00'; c.shadowBlur = 20; c.beginPath(); for (let y = 0; y <= H; y += 10) c.lineTo(edge(y) - 2, y); c.stroke(); c.restore();
    }
    t.needsUpdate = true; t.userData.clones.forEach(k => k.needsUpdate = true);
  };
  t.userData.draw(0, 0, 0); return t;
}
export function newspaper(o = {}) { const tex = newsTex(o); const m = new THREE.Mesh(new THREE.PlaneGeometry(.512 * (o.s || 1), .7 * (o.s || 1)), new THREE.MeshStandardMaterial({ map: tex, roughness: .95, side: THREE.DoubleSide, transparent: true, alphaTest: .05 })); m.castShadow = true; m.userData.tex = tex; return m; }

/* ---------- дом (кирпично-оштукатуренный, 5 этажей) ---------- */
export function building(o = {}) {
  const w = o.w || 14, fl = o.fl || 5, fh = 3.2, h = fl * fh, d = o.d || 10, g = new THREE.Group();
  const col = o.col || [[176, 160, 130], [150, 130, 112], [186, 170, 140]][(o.i || 0) % 3];
  g.add(mesh(new THREE.BoxGeometry(w, h, d), M('#ffffff', { map: plasterTex(w / 4, h / 4, col), roughness: .95 }), 0, h / 2, -d / 2));
  const n = Math.floor(w / 2.4);
  for (let f = 0; f < fl; f++) for (let i = 0; i < n; i++) { const x = -w / 2 + w / n * (i + .5), lit = o.lit !== false && hash(f * 17 + i * 3 + (o.i || 0) * 7) > (o.litK ?? .72);
    g.add(mesh(new THREE.BoxGeometry(1.1, 1.6, .1), lit ? E('#ffbe6a', 1.1) : M('#10141c', { roughness: .3, metalness: .2 }), x, f * fh + 1.7, .02, false));
    g.add(mesh(new THREE.BoxGeometry(1.3, .12, .2), M('#8a8270'), x, f * fh + .85, .08)); if (lit) { const L = glow('#ffb060', 2, .3); L.position.set(x, f * fh + 1.7, .3); g.add(L); } }
  g.add(mesh(new THREE.BoxGeometry(w + .4, .4, d + .4), M('#6a6458'), 0, h + .2, -d / 2));
  if (o.door) { g.add(mesh(new THREE.BoxGeometry(1.6, 2.4, .12), M('#3a2a1e', { roughness: .8 }), 0, 1.2, .05)); g.add(mesh(new THREE.BoxGeometry(2.2, .14, .7), M('#6a6458'), 0, 2.6, .35)); const L = new THREE.PointLight('#ffc880', 2.5, 6, 1.6); L.position.set(0, 2.8, .8); g.add(L); g.add(mesh(new THREE.SphereGeometry(.08, 10, 8), E('#ffd890', 3), 0, 2.75, .4, false)); }
  return g;
}
// красная звезда на башне (силуэт вдали)
export function kremlinStar() { const g = new THREE.Group(); const sh = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2 + Math.PI / 2, r = i % 2 ? .45 : 1.1; i ? sh.lineTo(Math.cos(a) * r, Math.sin(a) * r) : sh.moveTo(Math.cos(a) * r, Math.sin(a) * r); } sh.closePath();
  const sm = E('#ff2020', 2.2); sm.fog = false; const st = mesh(new THREE.ExtrudeGeometry(sh, { depth: .25, bevelEnabled: false }), sm, 0, 0, 0, false); g.add(st); const gl = glow('#ff2a2a', 6, .55); gl.material.fog = false; gl.position.z = .3; g.add(gl);
  const tw = mesh(new THREE.ConeGeometry(2.2, 9, 4), M('#2a1210', { roughness: .9 }), 0, -6, 0, false); tw.rotation.y = Math.PI / 4; g.add(tw); g.add(mesh(new THREE.BoxGeometry(4, 14, 4), M('#2a1210'), 0, -17, 0, false)); return g; }

/* ---------- «воронок»: чёрная машина с фарами ---------- */
export function emka(o = {}) {
  const g = new THREE.Group(), bm = M('#08080a', { metalness: .6, roughness: .28 });
  g.add(mesh(new THREE.BoxGeometry(1.7, .55, 4.4), bm, 0, .62, 0));
  const cab = mesh(new THREE.BoxGeometry(1.55, .62, 2.1), bm, 0, 1.2, -.35); g.add(cab);
  g.add(mesh(new THREE.BoxGeometry(1.57, .42, 1.95), M('#0e1218', { metalness: .4, roughness: .1 }), 0, 1.24, -.35));
  for (const s of [-1, 1]) { const fen = mesh(new THREE.CylinderGeometry(.42, .42, .3, 18, 1, false, 0, Math.PI), bm, s * .78, .52, 1.4); fen.rotation.z = Math.PI / 2; fen.rotation.y = Math.PI / 2; g.add(fen); const fen2 = fen.clone(); fen2.position.z = -1.45; g.add(fen2); }
  g.add(mesh(new THREE.BoxGeometry(1.0, .5, .08), M('#2a2a2c', { metalness: .8, roughness: .3 }), 0, .78, 2.21));
  for (const x of [-.8, .8]) for (const z of [-1.45, 1.4]) { const wh = mesh(new THREE.CylinderGeometry(.34, .34, .22, 18), M('#121212', { roughness: .8 }), x, .34, z); wh.rotation.z = Math.PI / 2; g.add(wh); }
  const lights = [];
  for (const x of [-.55, .55]) { const hl = mesh(new THREE.SphereGeometry(.13, 14, 10), E('#fff4d0', o.on === false ? 0 : 4), x, .95, 2.2, false); g.add(hl); const gl = glow('#fff0c8', 1.6, o.on === false ? 0 : .8); gl.position.set(x, .95, 2.35); g.add(gl); lights.push([hl, gl]); }
  const spot = new THREE.SpotLight('#fff0d0', o.on === false ? 0 : 60, 40, .5, .5, 1.4); spot.position.set(0, 1, 2.3); spot.target.position.set(0, 0, 14); spot.castShadow = true; g.add(spot); g.add(spot.target);
  g.userData = { lights, spot, set(k) { lights.forEach(([h, gl]) => { h.material.emissiveIntensity = 4 * k; gl.material.opacity = .8 * k; }); spot.intensity = 60 * k; }, doors: [] };
  for (const s of [-1, 1]) { const piv = new THREE.Group(); piv.position.set(s * .79, .9, .4); const dr = mesh(new THREE.BoxGeometry(.05, .85, 1.0), bm, 0, 0, -.5); piv.add(dr); g.add(piv); g.userData.doors.push(piv); }
  return g;
}

/* ---------- дверь квартиры: список звонков, кнопки, печать ---------- */
export function door(o = {}) {
  const g = new THREE.Group(), pm = M('#ffffff', { map: plankTex(1, 2, [86, 58, 40]), roughness: .8 });
  g.add(mesh(new THREE.BoxGeometry(1.05, 2.15, .08), pm, 0, 1.075, 0));
  for (const [y, hh] of [[.55, .7], [1.55, .8]]) g.add(mesh(new THREE.BoxGeometry(.8, hh, .03), M('#ffffff', { map: plankTex(1, 1, [72, 48, 32]), roughness: .8 }), 0, y, .05));
  g.add(mesh(new THREE.BoxGeometry(1.25, .1, .12), M('#4a3424'), 0, 2.2, 0)); for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(.1, 2.25, .12), M('#4a3424'), s * .58, 1.12, 0));
  g.add(mesh(new THREE.SphereGeometry(.04, 10, 8), M('#b89a50', { metalness: .8, roughness: .3 }), .38, 1.0, .08));
  if (o.list) { // список жильцов: кому сколько звонков
    const lt = ctex(256, 360, (c, w, h) => { c.fillStyle = '#e8e0c8'; c.fillRect(0, 0, w, h); c.fillStyle = '#1a1612'; c.font = 'bold 22px Georgia'; c.textAlign = 'center'; c.fillText('ЖИЛЬЦЫ', w / 2, 32); c.textAlign = 'left'; c.font = '19px Georgia';
      const rows = [['Ивановы', '2 кор.'], ['Шмидт', '3 кор.'], ['Петровы', '1 кор.'], ['Вера С.', '4 кор.'], ['Коган', '2 дл.'], ['Сидоров', '5 кор.'], ['ТЕБЕ', '1 ДЛ.']];
      rows.forEach(([a, b], i) => { const y = 72 + i * 40; if (i === 6) { c.fillStyle = 'rgba(200,20,20,.18)'; c.fillRect(8, y - 24, w - 16, 34); c.fillStyle = '#8a0a0a'; c.font = 'bold 20px Georgia'; } c.fillText(a, 18, y); c.fillText(b, 170, y); c.fillStyle = '#1a1612'; c.font = '19px Georgia'; c.fillRect(14, y + 10, w - 28, 1); }); });
    const lp = mesh(new THREE.PlaneGeometry(.32, .45), new THREE.MeshStandardMaterial({ map: lt, roughness: 1 }), -.15, 1.55, .075, false); lp.rotation.z = .03; g.add(lp);
    for (let i = 0; i < 7; i++) { const b = mesh(new THREE.CylinderGeometry(.022, .022, .02, 12), M(i === 6 ? '#8a1a1a' : '#e8e0d0', { roughness: .4 }), .62, 1.75 - i * .07, .08); b.rotation.x = Math.PI / 2; g.add(b); g.add(mesh(new THREE.BoxGeometry(.07, .055, .015), M('#3a2a1a'), .62, 1.75 - i * .07, .065)); }
  }
  if (o.seal) { const st = ctex(256, 64, (c, w, h) => { c.fillStyle = '#efe8d8'; c.fillRect(0, 0, w, h); c.fillStyle = '#1a1612'; c.font = 'bold 18px Georgia'; c.fillText('ОПЕЧАТАНО', 70, 38); c.strokeStyle = 'rgba(140,20,140,.8)'; c.lineWidth = 3; c.beginPath(); c.arc(40, 32, 22, 0, 7); c.stroke(); c.fillStyle = 'rgba(140,20,140,.6)'; c.font = 'bold 10px Georgia'; c.fillText('НКВД', 26, 36); });
    const sp = mesh(new THREE.PlaneGeometry(.7, .17), new THREE.MeshStandardMaterial({ map: st, roughness: 1 }), .3, 1.1, .09, false); sp.rotation.z = -.35; g.add(sp);
    const wax = mesh(new THREE.CylinderGeometry(.05, .05, .02, 16), M('#8a1010', { roughness: .4 }), .55, 1.0, .1); wax.rotation.x = Math.PI / 2; g.add(wax); }
  return g;
}

/* ---------- печка-голландка с топкой ---------- */
export function stove() {
  const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(1.1, 2.6, .8), M('#ffffff', { map: tileTex(2, 5), roughness: .35 }), 0, 1.3, 0));
  g.add(mesh(new THREE.BoxGeometry(1.2, .12, .9), M('#8a8070'), 0, 2.62, 0));
  g.add(mesh(new THREE.BoxGeometry(.44, .36, .04), M('#0a0604'), 0, .62, .41, false));
  const fire = mesh(new THREE.PlaneGeometry(.4, .3), E('#ff7a20', 2.6), 0, .6, .405, false); g.add(fire);
  const dr = new THREE.Group(); dr.position.set(-.24, .62, .43); dr.add(mesh(new THREE.BoxGeometry(.46, .38, .03), M('#2a2622', { metalness: .7, roughness: .4 }), .23, 0, 0)); dr.rotation.y = -1.9; g.add(dr);
  const gl = glow('#ff8a30', 1.6, .8); gl.position.set(0, .62, .6); g.add(gl);
  const L = new THREE.PointLight('#ff8a3a', 6, 6, 1.5); L.position.set(0, .7, 1.0); g.add(L);
  g.userData = { fire, gl, L, flick(t, a = 1) { const k = .8 + .2 * Math.sin(t * 17) * Math.sin(t * 7.3); L.intensity = 6 * k * a; gl.material.opacity = .8 * k; fire.material.emissiveIntensity = 2.6 * k; } };
  return g;
}

/* ---------- кухня: столы, примусы, кастрюли, бельё ---------- */
export function primus() { const g = new THREE.Group(), bm = M('#b8963a', { metalness: .8, roughness: .3 }); g.add(mesh(new THREE.CylinderGeometry(.09, .1, .12, 16), bm, 0, .06, 0)); for (let i = 0; i < 3; i++) { const l = mesh(new THREE.CylinderGeometry(.008, .008, .16, 6), bm, Math.sin(i * 2.1) * .08, .2, Math.cos(i * 2.1) * .08); g.add(l); } const fl = glow('#5a8aff', .25, .8); fl.position.y = .22; g.add(fl); return g; }
export function pan(col = '#5a6a7a') { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.12, .11, .14, 18), M(col, { metalness: .4, roughness: .4 }), 0, .07, 0)); return g; }
export function ktable(col = '#5a4030') { const g = new THREE.Group(), m = M(col, { roughness: .7 }); g.add(mesh(new THREE.BoxGeometry(1, .06, .6), M('#c8c0b0', { roughness: .6 }), 0, .8, 0)); for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) g.add(mesh(new THREE.BoxGeometry(.06, .8, .06), m, x * .44, .4, z * .26)); g.add(mesh(new THREE.BoxGeometry(.9, .55, .5), m, 0, .45, 0)); return g; }
export function laundry(n = 5, w = 3) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.006, .006, w, 4), M('#ddd'), 0, 0, 0)).children; const ln = g.children[0]; ln.rotation.z = Math.PI / 2;
  for (let i = 0; i < n; i++) { const cl = mesh(new THREE.PlaneGeometry(.35 + hash(i) * .2, .5 + hash(i + 1) * .3), M(['#e8e2d4', '#8a9aaa', '#c8b088', '#e0d8d0', '#9a6a5a'][i % 5], { side: THREE.DoubleSide, roughness: 1 }), -w / 2 + .3 + i * (w - .6) / (n - 1), -.3, 0, false); g.add(cl); } return g; }
export function bulb(on = true) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.006, .006, .8, 4), M('#222'), 0, .4, 0)); const b = mesh(new THREE.SphereGeometry(.05, 12, 10), E('#ffd890', on ? 3 : 0), 0, 0, 0, false); g.add(b); const gl = glow('#ffcf80', .8, on ? .7 : 0); g.add(gl);
  const L = new THREE.PointLight('#ffcf8a', on ? 4 : 0, 8, 1.5); g.add(L); g.userData = { L, b, gl, set(k) { L.intensity = 4 * k; b.material.emissiveIntensity = 3 * k; gl.material.opacity = .7 * k; } }; return g; }

/* ---------- чемодан, кровать, будильник, звонок ---------- */
export function suitcase() { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(.6, .18, .4), M('#5a3a22', { roughness: .6 }), 0, .09, 0)); for (const x of [-.2, .2]) g.add(mesh(new THREE.BoxGeometry(.04, .19, .41), M('#2a1a10'), x, .09, 0)); g.add(mesh(new THREE.TorusGeometry(.05, .012, 6, 12, Math.PI), M('#2a1a10'), 0, .18, .2)); return g; }
export function bed() { const g = new THREE.Group(), im = M('#2a2a2e', { metalness: .6, roughness: .4 }); g.add(mesh(new THREE.BoxGeometry(.9, .2, 1.9), M('#d8d0c0', { roughness: .9 }), 0, .55, 0)); g.add(mesh(new THREE.BoxGeometry(.88, .12, 1.88), M('#6a5a7a', { roughness: 1 }), 0, .7, .05));
  for (const z of [-.95, .95]) { g.add(mesh(new THREE.BoxGeometry(.92, .04, .04), im, 0, z < 0 ? 1.1 : .85, z)); for (const x of [-.45, .45]) g.add(mesh(new THREE.CylinderGeometry(.02, .02, z < 0 ? 1.1 : .85, 8), im, x, (z < 0 ? 1.1 : .85) / 2, z)); } return g; }
export function clock() { const g = new THREE.Group(); const face = ctex(128, 128, (c, w, h) => { c.fillStyle = '#f0ead8'; c.beginPath(); c.arc(64, 64, 62, 0, 7); c.fill(); c.fillStyle = '#1a1612'; c.font = 'bold 16px Georgia'; c.textAlign = 'center'; c.textBaseline = 'middle'; for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI * 2 - Math.PI / 2; c.fillText(i, 64 + Math.cos(a) * 48, 64 + Math.sin(a) * 48); } });
  g.add(mesh(new THREE.CylinderGeometry(.16, .16, .08, 24), M('#a8743a', { metalness: .7, roughness: .3 }), 0, 0, 0)).children; g.children[0].rotation.x = Math.PI / 2;
  const f = mesh(new THREE.CircleGeometry(.145, 24), new THREE.MeshStandardMaterial({ map: face, roughness: .5 }), 0, 0, .042, false); g.add(f);
  const hm = M('#111'); const hh = new THREE.Group(), mh = new THREE.Group(); hh.position.z = mh.position.z = .046; hh.add(mesh(new THREE.BoxGeometry(.012, .08, .004), hm, 0, .04, 0, false)); mh.add(mesh(new THREE.BoxGeometry(.008, .12, .004), hm, 0, .06, 0, false)); g.add(hh); g.add(mh);
  for (const s of [-1, 1]) g.add(mesh(new THREE.SphereGeometry(.06, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), M('#a8743a', { metalness: .7, roughness: .3 }), s * .1, .17, 0));
  g.userData.set = (h, m) => { hh.rotation.z = -(h + m / 60) / 12 * Math.PI * 2; mh.rotation.z = -m / 60 * Math.PI * 2; }; return g; }
export function bell() { const g = new THREE.Group(), bm = M('#c8b070', { metalness: .85, roughness: .25 }); g.add(mesh(new THREE.BoxGeometry(.14, .2, .04), M('#3a2a1a'), 0, 0, 0)); const dome = mesh(new THREE.SphereGeometry(.09, 20, 12, 0, Math.PI * 2, 0, Math.PI / 2), bm, 0, .02, .07); dome.rotation.x = Math.PI / 2; g.add(dome);
  const ham = new THREE.Group(); ham.position.set(0, -.12, .06); ham.add(mesh(new THREE.CylinderGeometry(.006, .006, .12, 6), bm, 0, .06, 0)); ham.add(mesh(new THREE.SphereGeometry(.018, 8, 6), bm, 0, .12, 0)); g.add(ham); g.userData = { ham, dome }; return g; }

/* ---------- лестница подъезда: пролёты, перила, номера этажей ---------- */
export function stairwell(floors = 5) {
  const g = new THREE.Group(), fh = 3.2, sm2 = M('#ffffff', { map: plasterTex(1, 1, [120, 118, 108]), roughness: .9 }), rail = M('#1a1614', { metalness: .5, roughness: .5 });
  for (let f = 0; f < floors; f++) { const y = f * fh;
    g.add(mesh(new THREE.BoxGeometry(5, .2, 1.6), sm2, 0, y, -1.4)); // площадка
    for (let k = 0; k < 2; k++) { const fl = new THREE.Group(); fl.position.set(k ? 1.25 : -1.25, y + (k ? fh / 2 : 0), 0); fl.rotation.y = k ? Math.PI : 0;
      for (let i = 0; i < 10; i++) fl.add(mesh(new THREE.BoxGeometry(1.2, .16, .3), sm2, 0, .16 * (i + 1), -.6 + i * .27 + (k ? 0 : 0)));
      g.add(fl); const r = mesh(new THREE.BoxGeometry(.05, .05, 3), rail, (k ? 1.25 : -1.25) + (k ? -.62 : .62), y + (k ? fh / 2 : 0) + 1.7, .6); r.rotation.x = (k ? 1 : -1) * Math.atan2(1.6, 2.7); g.add(r); }
    g.add(mesh(new THREE.BoxGeometry(5, .2, 1.6), sm2, 0, y + fh / 2, 2.6));
    const np = ctex(96, 96, (c, w, h) => { c.fillStyle = '#2a4a7a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 64px Georgia'; c.textAlign = 'center'; c.fillText(f + 1, w / 2, 70); });
    g.add(mesh(new THREE.PlaneGeometry(.3, .3), new THREE.MeshStandardMaterial({ map: np }), 1.8, y + 2.0, -2.19, false));
  }
  g.add(mesh(new THREE.BoxGeometry(5.4, floors * fh, .2), M('#ffffff', { map: plasterTex(2, floors, [96, 110, 100]), roughness: .95 }), 0, floors * fh / 2, -2.3));
  return g;
}
