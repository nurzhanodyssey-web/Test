// Москва 1705, «Налог на бороду»: проездная башня с шатром, кирпичные стены, дорога, телега, мешок муки,
// огромные ножницы, щипцы, мешочек с зубами, медный бородовой знак «ДЕНГИ ВЗЯТЫ», пиршественный стол, мушкет, платок.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, izba, fence, church, belfry, barrel, horse, candle } from './kit_r.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, izba, fence, church, belfry, barrel, horse, candle };

export let CARD = null;
export const cardReady = new Promise(res => { const im = new Image(); im.onload = () => { CARD = im; res(); }; im.onerror = () => res(); im.src = './cast/peter.png'; });

/* ---------- текстуры ---------- */
export const brickTex = (rx = 1, ry = 1) => ctex(256, 256, (c, w, h) => { c.fillStyle = '#d8cfc0'; c.fillRect(0, 0, w, h);
  for (let y = 0, r = 0; y < h; y += 16, r++) for (let x = (r % 2) * -16; x < w; x += 32) { const k = (hash(x * 3 + y) - .5) * 30; c.fillStyle = `rgb(${170 + k | 0},${58 + k * .4 | 0},${42 + k * .3 | 0})`; c.fillRect(x + 1, y + 1, 30, 14); }
  for (let i = 0; i < 300; i++) { c.fillStyle = 'rgba(40,10,0,.12)'; c.fillRect(hash(i) * w, hash(i + 1) * h, 3, 2); } }, [rx, ry]);
export const dirtTex = (rx = 1, ry = 1) => ctex(256, 256, (c, w, h) => { c.fillStyle = '#8a7558'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 2200; i++) { const k = (hash(i) - .5) * 40; c.fillStyle = `rgba(${138 + k | 0},${117 + k | 0},${88 + k | 0},.6)`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 1 + hash(i + 3) * 4, 1 + hash(i + 4) * 3); }
  for (let i = 0; i < 40; i++) { c.fillStyle = 'rgba(60,46,30,.25)'; c.beginPath(); c.ellipse(hash(i + 7) * w, hash(i + 8) * h, 6 + hash(i) * 14, 3 + hash(i) * 6, hash(i) * 3, 0, 7); c.fill(); } }, [rx, ry]);
export function ground(s, size = 80, rep = 16) { const g = mesh(new THREE.PlaneGeometry(size, size), M('#ffffff', { map: dirtTex(rep, rep), roughness: 1 }), 0, 0, 0, false); g.rotation.x = -Math.PI / 2; s.add(g); return g; }

/* ---------- Пётр-картинка в 3D ---------- */
export function cardFig(h = 2.4) { const g = new THREE.Group(); if (!CARD) return g; const t = new THREE.Texture(CARD); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(h * CARD.width / CARD.height, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .45, side: THREE.DoubleSide, color: '#f2ecec' })); pl.position.y = h / 2; g.add(pl); g.userData = { pl, h };
  // шаг: подпрыгивание и покачивание
  g.userData.walk = (t, k = 1) => { pl.position.y = h / 2 + Math.abs(Math.sin(t * 6)) * .05 * k; pl.rotation.z = Math.sin(t * 6) * .025 * k; }; return g; }

/* ---------- проездная башня и стена ---------- */
export function gateTower(o = {}) { const g = new THREE.Group(), bm = M('#ffffff', { map: brickTex(3, 4), roughness: .9 }), wm = M('#efe8da', { roughness: .8 });
  const W = 6, D = 5, H = 8, aw = 2.8, ah = 3.8;
  for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry((W - aw) / 2, H, D), bm, s * (aw / 2 + (W - aw) / 4), H / 2, 0));
  g.add(mesh(new THREE.BoxGeometry(aw, H - ah, D), bm, 0, ah + (H - ah) / 2, 0));
  const arch = mesh(new THREE.CylinderGeometry(aw / 2, aw / 2, D + .02, 24, 1, false, 0, Math.PI), bm, 0, ah, 0); arch.rotation.set(Math.PI / 2, 0, Math.PI / 2); arch.scale.set(1, 1, .5);
  g.add(mesh(new THREE.BoxGeometry(aw, .02, D - .2), M('#2a1a14'), 0, ah - .01, 0, false));
  // белокаменный пояс и киот над аркой
  g.add(mesh(new THREE.BoxGeometry(W + .1, .25, D + .1), wm, 0, H - .6, 0)); g.add(mesh(new THREE.BoxGeometry(W + .1, .2, D + .1), wm, 0, ah + .6, 0));
  const ikon = mesh(new THREE.PlaneGeometry(1, 1.3), M('#c9a040', { metalness: .6, roughness: .4 }), 0, ah + 1.6, D / 2 + .02, false); g.add(ikon);
  // верхний ярус, шатёр, позолоченный шпиль
  g.add(mesh(new THREE.BoxGeometry(4, 2.6, 3.4), bm, 0, H + 1.3, 0)); for (const x of [-1, 0, 1]) g.add(mesh(new THREE.PlaneGeometry(.5, 1.1), M('#141010'), x * 1.2, H + 1.3, 1.71, false));
  const tent = mesh(new THREE.ConeGeometry(2.6, 6, 4), M(o.roof || '#2e6b4c', { roughness: .5 }), 0, H + 2.6 + 3, 0); tent.rotation.y = Math.PI / 4; g.add(tent);
  g.add(mesh(new THREE.SphereGeometry(.25, 12, 8), M('#d8a630', { metalness: .85, roughness: .3 }), 0, H + 8.8, 0)); g.add(mesh(new THREE.ConeGeometry(.08, 1.3, 8), M('#d8a630', { metalness: .85, roughness: .3 }), 0, H + 9.6, 0));
  // зубцы на ярусе
  for (let i = 0; i < 7; i++) for (const z of [-D / 2, D / 2]) g.add(mesh(new THREE.BoxGeometry(.45, .7, .4), bm, -W / 2 + .4 + i * .87, H + .35, z));
  g.userData = { aw, ah, H, D }; return g; }
export function wall(len = 20, h = 5) { const g = new THREE.Group(), bm = M('#ffffff', { map: brickTex(len / 3, h / 3), roughness: .9 });
  g.add(mesh(new THREE.BoxGeometry(len, h, 2), bm, 0, h / 2, 0));
  for (let x = -len / 2 + .5; x < len / 2; x += 1.2) { const m = mesh(new THREE.BoxGeometry(.6, .9, .5), bm, x, h + .45, .7); g.add(m); const sw = mesh(new THREE.BoxGeometry(.2, .3, .5), M('#d8cfc0'), x, h + .82, .7); sw.visible = false; g.add(sw); }
  return g; }
// городская декорация: башня-ворота со стенами, за стеной купола, дорога к воротам
export function city(s, o = {}) { const G = gateTower(); s.add(G); for (const sx of [-1, 1]) { const w = wall(22, 5.2); w.position.set(sx * 14, 0, 0); s.add(w); }
  const ch = church(); ch.position.set(-6, 0, -14); ch.scale.setScalar(1.3); s.add(ch); const ch2 = church({ dome: '#2a3a6a' }); ch2.position.set(9, 0, -18); s.add(ch2); const bf = belfry(); bf.position.set(2, 0, -11); s.add(bf);
  if (o.izbas !== false) for (const [x, z, r, i] of [[-9, 9, .3, 0], [9, 10, -.3, 1], [-15, 14, .5, 2], [15, 15, -.5, 3]]) { const iz = izba({ tone: .9 + hash(i) * .2 }); iz.position.set(x, 0, z); iz.rotation.y = r + Math.PI; s.add(iz); }
  const road = mesh(new THREE.PlaneGeometry(3.6, 60), M('#6a5a44', { roughness: 1 }), 0, .01, 28, false); road.rotation.x = -Math.PI / 2; s.add(road);
  return { gate: G }; }

/* ---------- ножницы, щипцы, мешочек, зубы ---------- */
const steel = () => M('#b8bcc4', { metalness: .9, roughness: .25 });
export function scissors(L = .6) { const g = new THREE.Group(), sm_ = steel(), dk = M('#2a2a2e', { metalness: .7, roughness: .4 }); const halves = [];
  for (const s of [-1, 1]) { const p = new THREE.Group(); g.add(p);
    const bl = new THREE.Shape([new THREE.Vector2(0, 0), new THREE.Vector2(.07 * L, .1 * L), new THREE.Vector2(.02 * L, 1 * L), new THREE.Vector2(-.02 * L, .1 * L)]);
    const b = mesh(new THREE.ExtrudeGeometry(bl, { depth: .012 * L * 2, bevelEnabled: false }), sm_, 0, 0, s * .012 * L); b.scale.x = s; p.add(b);
    const rg = mesh(new THREE.TorusGeometry(.1 * L, .025 * L, 8, 20), dk, -s * .06 * L, -.2 * L, s * .012 * L); p.add(rg); const sh = mesh(new THREE.BoxGeometry(.04 * L, .14 * L, .02 * L), dk, -s * .03 * L, -.08 * L, s * .012 * L); sh.rotation.z = s * .4; p.add(sh); halves.push({ p, s }); }
  g.add(mesh(new THREE.CylinderGeometry(.025 * L, .025 * L, .07 * L, 12), dk, 0, 0, 0).rotateX(Math.PI / 2));
  g.userData.set = a => halves.forEach(({ p, s }) => p.rotation.z = s * a * .5); g.userData.set(.3); return g; }
export function pliers(L = .5) { const g = new THREE.Group(), dk = M('#5a5c62', { metalness: .85, roughness: .35 }); const halves = [];
  for (const s of [-1, 1]) { const p = new THREE.Group(); g.add(p);
    const jaw = mesh(new THREE.BoxGeometry(.05 * L, .22 * L, .03 * L), dk, s * .02 * L, .12 * L, 0); jaw.rotation.z = -s * .15; p.add(jaw);
    const tip = mesh(new THREE.BoxGeometry(.06 * L, .05 * L, .035 * L), dk, s * .005 * L, .23 * L, 0); p.add(tip);
    const hd = mesh(new THREE.CylinderGeometry(.022 * L, .016 * L, .75 * L, 8), dk, -s * .09 * L, -.36 * L, 0); hd.rotation.z = -s * .22; p.add(hd); halves.push({ p, s }); }
  g.add(mesh(new THREE.CylinderGeometry(.035 * L, .035 * L, .05 * L, 12), M('#8a8a90', { metalness: .9, roughness: .3 }), 0, 0, 0).rotateX(Math.PI / 2));
  g.userData.set = a => halves.forEach(({ p, s }) => p.rotation.z = s * a * .5); g.userData.set(.1); return g; }
export function tooth(s = 1) { const g = new THREE.Group(), m = M('#f4eee0', { roughness: .4 }); const cr = mesh(new THREE.SphereGeometry(.03, 10, 8), m, 0, .02, 0); cr.scale.set(1, .9, .9); g.add(cr);
  for (const x of [-1, 1]) { const r = mesh(new THREE.ConeGeometry(.012, .05, 6), m, x * .012, -.015, 0); r.rotation.x = Math.PI; g.add(r); } g.scale.setScalar(s); return g; }
export function pouch(s = 1) { const g = new THREE.Group(), lm = M('#6a3e22', { roughness: .8 }); const b = mesh(new THREE.SphereGeometry(.16, 18, 14), lm, 0, .14, 0); b.scale.set(1, .95, .9); g.add(b);
  const nk = mesh(new THREE.CylinderGeometry(.05, .09, .1, 14), lm, 0, .3, 0); g.add(nk); g.add(mesh(new THREE.TorusGeometry(.055, .012, 6, 16), M('#c9a040', { metalness: .5 }), 0, .3, 0).rotateX(Math.PI / 2));
  const tp = mesh(new THREE.ConeGeometry(.08, .08, 10, 1, true), lm, 0, .38, 0); tp.rotation.x = Math.PI; g.add(tp); g.scale.setScalar(s); return g; }

/* ---------- бородовой знак ---------- */
export const tokenTex = (side = 0) => ctex(256, 256, (c, w, h) => { const g = c.createRadialGradient(w * .4, h * .35, 20, w / 2, h / 2, 140); g.addColorStop(0, '#f0b070'); g.addColorStop(.6, '#c07438'); g.addColorStop(1, '#7a4220'); c.fillStyle = g; c.beginPath(); c.arc(w / 2, h / 2, 126, 0, 7); c.fill();
  c.strokeStyle = '#6a3618'; c.lineWidth = 6; c.beginPath(); c.arc(w / 2, h / 2, 116, 0, 7); c.stroke(); c.fillStyle = '#5a2c12'; c.textAlign = 'center'; c.textBaseline = 'middle';
  if (side === 0) { c.font = '900 44px Mont, Arial'; c.fillText('ДЕНГИ', w / 2, h / 2 - 26); c.fillText('ВЗЯТЫ', w / 2, h / 2 + 28); }
  else { // нос, усы, борода
    c.fillStyle = '#5a2c12'; c.beginPath(); c.moveTo(w / 2, 70); c.lineTo(w / 2 - 12, 120); c.lineTo(w / 2 + 12, 120); c.fill(); c.beginPath(); c.ellipse(w / 2 - 30, 132, 30, 10, .3, 0, 7); c.ellipse(w / 2 + 30, 132, 30, 10, -.3, 0, 7); c.fill();
    c.beginPath(); c.moveTo(w / 2 - 50, 140); c.quadraticCurveTo(w / 2, 250, w / 2 + 50, 140); c.fill(); c.font = '900 30px Mont, Arial'; c.fillText('1705', w / 2, 52); }
  for (let i = 0; i < 300; i++) { c.fillStyle = `rgba(${hash(i) > .5 ? '255,220,160' : '60,30,10'},.12)`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 3, 3); } });
export function token(r = .2) { const g = new THREE.Group(); const edge = M('#a8602c', { metalness: .8, roughness: .35 });
  const d = mesh(new THREE.CylinderGeometry(r, r, r * .08, 40), [edge, M('#ffffff', { map: tokenTex(0), metalness: .55, roughness: .4 }), M('#ffffff', { map: tokenTex(1), metalness: .55, roughness: .4 })], 0, 0, 0); d.rotation.x = Math.PI / 2; g.add(d);
  for (const k of [1, 2]) { d.material[k].map.center.set(.5, .5); d.material[k].map.rotation = Math.PI / 2; } g.add(mesh(new THREE.TorusGeometry(r * .12, r * .03, 6, 14), edge, 0, r * 1.08, 0)); return g; }

/* ---------- пир, мука, телега, мушкет, платок ---------- */
export function feastTable(len = 4) { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(len, .08, 1.2), M('#f2ead8', { roughness: .9 }), 0, .78, 0)); g.add(mesh(new THREE.BoxGeometry(len + .02, .35, 1.22), M('#e8dcc4', { roughness: 1 }), 0, .6, 0));
  for (const x of [-len / 2 + .2, len / 2 - .2]) for (const z of [-.45, .45]) g.add(mesh(new THREE.BoxGeometry(.1, .78, .1), M('#5a3e28'), x, .39, z));
  const gold = M('#d8a630', { metalness: .85, roughness: .3 });
  for (let i = 0; i < len / .5; i++) { const x = -len / 2 + .3 + i * .5, z = (i % 2 ? .3 : -.3); const cup = mesh(new THREE.CylinderGeometry(.05, .03, .14, 12), gold, x, .89, z); g.add(cup); g.add(mesh(new THREE.CylinderGeometry(.11, .11, .015, 20), M('#c8ccd4', { metalness: .7, roughness: .3 }), x + .15, .83, -z * .8)); }
  for (let i = 0; i < 3; i++) { const b = mesh(new THREE.SphereGeometry(.16, 14, 10), M('#b87a3a', { roughness: .8 }), -1 + i, .88, 0); b.scale.set(1.3, .55, 1); g.add(b); }
  const pig = mesh(new THREE.CapsuleGeometry(.14, .3, 6, 12), M('#a8582a', { roughness: .5 }), .5, .95, 0); pig.rotation.z = Math.PI / 2; g.add(pig);
  for (const x of [-1.5, .2, 1.5]) { const cd = candle(.22); cd.position.set(x, .82, .1); g.add(cd); } return g; }
export function flourSack(s = 1) { const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(.32, 16, 12), M('#e8e2d2', { roughness: 1 }), 0, .3, 0); b.scale.set(1, 1.2, .8); g.add(b);
  const tie = mesh(new THREE.CylinderGeometry(.07, .12, .16, 12), M('#e8e2d2', { roughness: 1 }), 0, .68, 0); g.add(tie); g.add(mesh(new THREE.TorusGeometry(.07, .015, 6, 12), M('#6a4a2a'), 0, .64, 0).rotateX(Math.PI / 2));
  g.add(mesh(new THREE.SphereGeometry(.2, 10, 8), M('#ffffff', { roughness: 1, transparent: true, opacity: .25 }), 0, .02, .2, false)); g.scale.setScalar(s); return g; }
export function cart() { const g = new THREE.Group(), wd = M('#ffffff', { map: plankTex(2, 1, [120, 88, 56]), roughness: .9 });
  g.add(mesh(new THREE.BoxGeometry(1.4, .1, 2.4), wd, 0, .75, 0)); for (const s of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(.06, .35, 2.4), wd, s * .7, .95, 0)); g.add(mesh(new THREE.BoxGeometry(1.4, .35, .06), wd, 0, .95, -1.2));
  const wheels = []; for (const s of [-1, 1]) for (const z of [-.8, .8]) { const w = new THREE.Group(); w.position.set(s * .8, .45, z); const t = mesh(new THREE.TorusGeometry(.42, .05, 8, 24), M('#4a3220'), 0, 0, 0); t.rotation.y = Math.PI / 2; w.add(t);
    for (let k = 0; k < 6; k++) { const sp = mesh(new THREE.BoxGeometry(.03, .8, .03), M('#5a3e28'), 0, 0, 0); sp.rotation.x = k / 6 * Math.PI; w.add(sp); } g.add(w); wheels.push(w); }
  for (const s of [-1, 1]) { const sh = mesh(new THREE.CylinderGeometry(.03, .03, 2.4, 6), M('#5a3e28'), s * .45, .8, 2.2); sh.rotation.x = Math.PI / 2 - .12; g.add(sh); }
  g.userData.roll = t => wheels.forEach(w => w.rotation.x = t * 3); return g; }
export function musket() { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(.06, .5, .1), M('#5a3a22', { roughness: .7 }), 0, -.15, 0)); g.add(mesh(new THREE.CylinderGeometry(.016, .016, 1.1, 8), M('#4a4a50', { metalness: .8, roughness: .35 }), 0, .6, .02));
  const bay = mesh(new THREE.ConeGeometry(.012, .4, 6), M('#c8ccd4', { metalness: .9, roughness: .2 }), 0, 1.35, .03); g.add(bay); return g; }
// платок «от зубной боли»: полоса под подбородком через макушку, узел-ушки сверху
export function toothScarf(p, col = '#d8ccb4') { const m = M('#ffffff', { map: ctex(128, 128, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(180,40,40,.6)'; for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) if ((i + j) % 2) { c.beginPath(); c.arc(i * 16 + 8, j * 16 + 8, 3, 0, 7); c.fill(); } }), roughness: .95, side: THREE.DoubleSide });
  const g = new THREE.Group(); const band = mesh(new THREE.TorusGeometry(.265, .06, 12, 32), m, 0, -.08, .02); band.scale.set(1.0, 1.2, 1); g.add(band);
  const chin = mesh(new THREE.SphereGeometry(.19, 20, 14), m, 0, -.34, .1); chin.scale.set(1.15, .75, .9); g.add(chin);
  for (const s of [-1, 1]) { const e = mesh(new THREE.ConeGeometry(.06, .2, 8), m, s * .08, .33, 0); e.rotation.z = -s * .7; g.add(e); } g.add(mesh(new THREE.SphereGeometry(.05, 10, 8), m, 0, .3, 0));
  p.head.add(g); return g; }
// падающий клок бороды
export function beardClump(col = '#4a2e1c', s = 1) { const g = new THREE.Group(), m = M(col, { roughness: .95 }); for (let i = 0; i < 5; i++) { const b = mesh(new THREE.SphereGeometry(.06, 10, 8), m, (hash(i) - .5) * .1, (hash(i + 1) - .5) * .1, (hash(i + 2) - .5) * .06); b.scale.set(1, 1.4, .7); g.add(b); } g.scale.setScalar(s); return g; }
// слеза
export function tear() { const t = mesh(new THREE.SphereGeometry(.018, 10, 8), new THREE.MeshStandardMaterial({ color: '#cfe8ff', emissive: '#5a8ab0', emissiveIntensity: .5, roughness: .05, transparent: true, opacity: .85 }), 0, 0, 0, false); t.scale.y = 1.4; return t; }
// монеты
export function coin(r = .05, col = '#c9a040') { const c = mesh(new THREE.CylinderGeometry(r, r, r * .15, 20), M(col, { metalness: .85, roughness: .3 }), 0, 0, 0); return c; }
// гвоздь в бревенчатой стене
export function logWall(w = 4, h = 3) { const g = new THREE.Group(); for (let y = .15; y < h; y += .3) { const l = mesh(new THREE.CylinderGeometry(.16, .16, w, 14), M('#ffffff', { map: plankTex(3, 1, [130, 94, 60]), roughness: .9 }), 0, y, 0); l.rotation.z = Math.PI / 2; g.add(l); } return g; }
