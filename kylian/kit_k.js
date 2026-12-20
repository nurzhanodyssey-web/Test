// Футболия: стадион, плакаты с диктатором, знаки «36», камера скорости, автобус, скамейка запасных, наклейки-деньги, мяч.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow } from './kit_r.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow };

export let CARD = null;
export const cardReady = new Promise(res => { const im = new Image(); im.onload = () => { CARD = im; res(); }; im.onerror = () => res(); im.src = './cast/kylian.png'; });

/* ---------- плакат: диктатор со скрещёнными руками ---------- */
export function posterTex(o = {}) { return ctex(512, 720, (c, w, h) => {
  const g = c.createRadialGradient(w / 2, h * .4, 40, w / 2, h * .4, 420); g.addColorStop(0, o.c1 || '#2a3a8a'); g.addColorStop(1, o.c2 || '#0a0f2a'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  c.save(); c.globalAlpha = .18; c.fillStyle = '#fff'; for (let i = 0; i < 18; i++) { c.beginPath(); c.moveTo(w / 2, h * .42); const a = i / 18 * Math.PI * 2; c.lineTo(w / 2 + Math.cos(a) * 900, h * .42 + Math.sin(a) * 900); c.lineTo(w / 2 + Math.cos(a + .12) * 900, h * .42 + Math.sin(a + .12) * 900); c.fill(); } c.restore();
  if (CARD) { const hh = h * .74, ww = hh * CARD.width / CARD.height; c.drawImage(CARD, (w - ww) / 2, 40, ww, hh); }
  c.fillStyle = '#c4161c'; c.fillRect(0, h - 150, w, 150); c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = '900 64px Mont, Arial'; c.fillText(o.t1 || 'ВЕЛИКИЙ', w / 2, h - 88); c.font = '900 50px Mont, Arial'; c.fillText(o.t2 || 'КИЛИАН', w / 2, h - 30);
  c.strokeStyle = '#d8b040'; c.lineWidth = 14; c.strokeRect(7, 7, w - 14, h - 14); }); }
export function poster(s = 1, o = {}) { const m = new THREE.Mesh(new THREE.PlaneGeometry(1.6 * s, 2.25 * s), new THREE.MeshStandardMaterial({ map: posterTex(o), roughness: .7, emissive: '#ffffff', emissiveMap: null, emissiveIntensity: 0 })); m.receiveShadow = true; return m; }

/* ---------- сам диктатор: картинка-фигура (как в рулетке) ---------- */
export function cardFig(h = 1.85) { const g = new THREE.Group(); if (!CARD) return g; const t = new THREE.Texture(CARD); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(h * CARD.width / CARD.height, h), new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .45, side: THREE.DoubleSide, color: '#f4eeee' })); pl.position.y = h / 2; g.add(pl);
  const sh = new THREE.Mesh(new THREE.CircleGeometry(.4, 32), new THREE.MeshBasicMaterial({ map: softTex(), color: '#000', transparent: true, opacity: .45, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.y = .01; sh.scale.y = .5; g.add(sh); g.userData.pl = pl; return g; }

/* ---------- мяч ---------- */
export const ballTex = () => ctex(256, 128, (c, w, h) => { c.fillStyle = '#f4f4f0'; c.fillRect(0, 0, w, h); c.fillStyle = '#111';
  for (let i = 0; i < 12; i++) { const x = (i % 6) * w / 6 + (i < 6 ? 0 : w / 12), y = i < 6 ? h * .3 : h * .72; c.beginPath(); for (let k = 0; k < 5; k++) { const a = k / 5 * Math.PI * 2 - Math.PI / 2; c.lineTo(x + Math.cos(a) * 13, y + Math.sin(a) * 15); } c.fill(); } });
export function ball(r = .11) { return mesh(new THREE.SphereGeometry(r, 24, 16), new THREE.MeshStandardMaterial({ map: ballTex(), roughness: .45 })); }

/* ---------- стадион снаружи ---------- */
export function stadium(o = {}) { const g = new THREE.Group(), R = o.r || 26;
  const wt = ctex(512, 128, (c, w, h) => { c.fillStyle = '#1a2850'; c.fillRect(0, 0, w, h); c.fillStyle = '#e8e8f0'; for (let x = 0; x < w; x += 32) c.fillRect(x, 20, 18, h - 40); c.fillStyle = '#c4161c'; c.fillRect(0, h - 14, w, 14); }, [14, 1]);
  const wall = mesh(new THREE.CylinderGeometry(R, R * 1.03, 12, 64, 1, true), new THREE.MeshStandardMaterial({ map: wt, roughness: .6, side: THREE.DoubleSide }), 0, 6, 0); g.add(wall);
  const tiers = mesh(new THREE.CylinderGeometry(R * .98, R * .55, 10, 64, 1, true), M('#5a6a8a', { side: THREE.DoubleSide, roughness: .8 }), 0, 6.5, 0); g.add(tiers);
  const crowdT = ctex(256, 64, (c, w, h) => { for (let i = 0; i < 900; i++) { c.fillStyle = ['#c4161c', '#1a2850', '#f0f0f0', '#d8b040'][i % 4]; c.fillRect(hash(i) * w, hash(i + 1) * h, 3, 3); } }, [20, 3]);
  const crowd = mesh(new THREE.CylinderGeometry(R * .97, R * .57, 9.6, 64, 1, true), new THREE.MeshStandardMaterial({ map: crowdT, side: THREE.BackSide, roughness: 1 }), 0, 6.6, 0); g.add(crowd);
  const roof = mesh(new THREE.TorusGeometry(R * .9, 1.2, 8, 64), M('#e8e8ee', { roughness: .4, metalness: .3 }), 0, 12.5, 0); roof.rotation.x = Math.PI / 2; g.add(roof);
  const pt = ctex(256, 256, (c, w, h) => { for (let i = 0; i < 10; i++) { c.fillStyle = i % 2 ? '#3a8a3a' : '#43993f'; c.fillRect(0, i * h / 10, w, h / 10); } c.strokeStyle = 'rgba(255,255,255,.85)'; c.lineWidth = 3; c.strokeRect(20, 20, w - 40, h - 40); c.beginPath(); c.moveTo(20, h / 2); c.lineTo(w - 20, h / 2); c.stroke(); c.beginPath(); c.arc(w / 2, h / 2, 30, 0, 7); c.stroke(); });
  const pitch = mesh(new THREE.PlaneGeometry(R * 1.1, R * .8), new THREE.MeshStandardMaterial({ map: pt, roughness: .9 }), 0, 1.4, 0, false); pitch.rotation.x = -Math.PI / 2; pitch.rotation.z = Math.PI / 2; g.add(pitch);
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + Math.PI / 4, x = Math.cos(a) * R * 1.05, z = Math.sin(a) * R * 1.05; g.add(mesh(new THREE.CylinderGeometry(.35, .5, 22, 8), M('#c8ccd4', { metalness: .6, roughness: .4 }), x, 11, z));
    const pan = mesh(new THREE.BoxGeometry(4, 2.4, .4), E('#ffffff', o.night ? 3 : .6), x, 22.5, z, false); pan.lookAt(0, 6, 0); g.add(pan); if (o.night) { const gl = glow('#fff4d8', 14, .7); gl.position.set(x, 22.5, z); g.add(gl); } }
  // гигантский плакат на фасаде
  if (o.poster !== false) { const p = poster(5); p.position.set(0, 7, R * 1.04 + .05); g.add(p); }
  return g; }

/* ---------- город ---------- */
export function flag(col = '#1a2850') { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.04, .05, 4, 8), M('#ddd', { metalness: .6 }), 0, 2, 0));
  const ft = ctex(128, 80, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = '900 54px Mont, Arial'; c.textAlign = 'center'; c.fillText('10', w / 2, 60); c.fillStyle = '#c4161c'; c.fillRect(0, h - 10, w, 10); });
  const f = mesh(new THREE.PlaneGeometry(1.2, .75, 12, 1), new THREE.MeshStandardMaterial({ map: ft, side: THREE.DoubleSide, roughness: .9 }), .62, 3.55, 0, false); g.add(f); const p = f.geometry.attributes.position, b = p.array.slice();
  g.userData.u = t => { for (let i = 0; i < p.count; i++) { const x = b[i * 3] + .6; p.array[i * 3 + 2] = Math.sin(x * 4 - t * 6) * .08 * x; } p.needsUpdate = true; }; return g; }
export function speedSign(n = 36) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.04, .04, 2.6, 8), M('#aaa', { metalness: .6 }), 0, 1.3, 0));
  const t = ctex(256, 256, (c, w, h) => { c.fillStyle = '#d01818'; c.beginPath(); c.arc(128, 128, 124, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(128, 128, 96, 0, 7); c.fill(); c.fillStyle = '#111'; c.font = '900 110px Mont, Arial'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(n, 128, 136); });
  const d = mesh(new THREE.CircleGeometry(.45, 40), new THREE.MeshStandardMaterial({ map: t, roughness: .5 }), 0, 2.6, .05, false); g.add(d); g.add(mesh(new THREE.CylinderGeometry(.45, .45, .04, 40), M('#888'), 0, 2.6, 0).rotateX(Math.PI / 2)); return g; }
// камера скорости с табло; set(text, flash 0..1, red)
export function speedCam() { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.07, .09, 4.2, 10), M('#c8c8c8', { metalness: .6, roughness: .4 }), 0, 2.1, 0));
  g.add(mesh(new THREE.BoxGeometry(.5, .4, .7), M('#e8e8e8', { roughness: .4 }), 0, 4.0, .2)); const lens = mesh(new THREE.CircleGeometry(.12, 20), M('#111', { metalness: .9, roughness: .1 }), 0, 4.0, .56, false); g.add(lens);
  const fl = glow('#ffffff', 2.5, 0); fl.position.set(0, 4.0, .7); g.add(fl);
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 128; const cx = cv.getContext('2d'); const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace;
  const disp = mesh(new THREE.PlaneGeometry(.9, .45), new THREE.MeshBasicMaterial({ map: tx }), 0, 3.25, .12, false); g.add(disp); g.add(mesh(new THREE.BoxGeometry(1.0, .55, .1), M('#222'), 0, 3.25, .05));
  let last = ''; g.userData.set = (text, flash = 0, red = false) => { fl.material.opacity = flash; const k = text + red; if (k !== last) { last = k; cx.fillStyle = '#050505'; cx.fillRect(0, 0, 256, 128); cx.fillStyle = red ? '#ff2a2a' : '#ffb020'; cx.shadowColor = cx.fillStyle; cx.shadowBlur = 16; cx.font = '900 88px Mont, Arial'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(text, 128, 70); tx.needsUpdate = true; } };
  g.userData.set('--'); return g; }
export function bus(col = '#e8a020') { const g = new THREE.Group(), bm = M(col, { roughness: .4, metalness: .2 });
  g.add(mesh(new THREE.BoxGeometry(2.4, 2.4, 9), bm, 0, 1.6, 0)); g.add(mesh(new THREE.BoxGeometry(2.42, .8, 8.6), M('#1a2230', { metalness: .4, roughness: .1 }), 0, 2.15, 0));
  g.add(mesh(new THREE.BoxGeometry(2.2, 1.0, .05), M('#1a2230', { metalness: .4, roughness: .1 }), 0, 2.1, 4.51)); g.add(mesh(new THREE.BoxGeometry(2.43, .25, 9.02), M('#c4161c'), 0, 1.05, 0));
  for (const x of [-1.15, 1.15]) for (const z of [-3, 3]) { const w = mesh(new THREE.CylinderGeometry(.5, .5, .35, 20), M('#151515', { roughness: .8 }), x, .5, z); w.rotation.z = Math.PI / 2; g.add(w); g.userData.wh = (g.userData.wh || []).concat(w); }
  for (const x of [-.8, .8]) g.add(mesh(new THREE.SphereGeometry(.15, 12, 8), E('#fff4d0', 1.5), x, 1.0, 4.52, false));
  const tt = ctex(256, 48, (c, w, h) => { c.fillStyle = '#111'; c.fillRect(0, 0, w, h); c.fillStyle = '#ffb020'; c.font = 'bold 34px Mont, Arial'; c.textAlign = 'center'; c.fillText('10 СТАДИОН', w / 2, 36); });
  g.add(mesh(new THREE.PlaneGeometry(1.6, .3), new THREE.MeshBasicMaterial({ map: tt }), 0, 2.75, 4.53, false)); return g; }
export function bench(sign = true) { const g = new THREE.Group(), wm = M('#ffffff', { map: plankTex(1, 1, [150, 100, 60]), roughness: .7 }), im = M('#2a2a30', { metalness: .6, roughness: .4 });
  g.add(mesh(new THREE.BoxGeometry(2.2, .06, .45), wm, 0, .45, 0)); g.add(mesh(new THREE.BoxGeometry(2.2, .4, .05), wm, 0, .75, -.22)); for (const x of [-.95, .95]) { g.add(mesh(new THREE.BoxGeometry(.06, .45, .45), im, x, .22, 0)); g.add(mesh(new THREE.BoxGeometry(.06, .55, .05), im, x, .7, -.24)); }
  if (sign) { const st = ctex(256, 64, (c, w, h) => { c.fillStyle = '#1a2850'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = '900 36px Mont, Arial'; c.textAlign = 'center'; c.fillText('ЗАПАСНЫЕ', w / 2, 46); });
    const sp = mesh(new THREE.PlaneGeometry(1.2, .3), new THREE.MeshStandardMaterial({ map: st }), 0, 1.2, -.24, false); g.add(sp); g.add(mesh(new THREE.BoxGeometry(.04, .3, .04), im, 0, 1.0, -.25)); } return g; }
// наклейка с футболистом (деньги Футболии)
export const stickerTex = (i = 0) => ctex(128, 176, (c, w, h) => { const cols = ['#c4161c', '#1a2850', '#2a8a3a', '#d8b040', '#6a2a8a'];
  c.fillStyle = '#f4f0e4'; c.fillRect(0, 0, w, h); c.fillStyle = cols[i % 5]; c.fillRect(6, 6, w - 12, h - 12); c.fillStyle = '#9ac0e8'; c.fillRect(14, 14, w - 28, h - 60);
  const sk = ['#7a4e34', '#f0c8a0', '#c89068', '#e0b088'][i % 4]; c.fillStyle = cols[(i + 2) % 5]; c.beginPath(); c.ellipse(w / 2, h - 52, 38, 30, 0, Math.PI, 0); c.fill(); c.fillStyle = sk; c.beginPath(); c.arc(w / 2, 62, 24, 0, 7); c.fill();
  c.fillStyle = '#fff'; c.font = '900 26px Mont, Arial'; c.textAlign = 'center'; c.fillText(String([10, 7, 9, 11, 4][i % 5]), w / 2, h - 16); });
export function sticker(i = 0, s = 1) { return mesh(new THREE.PlaneGeometry(.064 * s, .088 * s), new THREE.MeshStandardMaterial({ map: stickerTex(i), roughness: .3, metalness: .1, side: THREE.DoubleSide }), 0, 0, 0, false); }
export function priceBoard() { return mesh(new THREE.PlaneGeometry(1.4, 1.0), new THREE.MeshStandardMaterial({ roughness: .9, map: ctex(420, 300, (c, w, h) => { c.fillStyle = '#1a1a1a'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8a6a3a'; c.lineWidth = 12; c.strokeRect(0, 0, w, h);
  c.fillStyle = '#f4f0e0'; c.font = 'bold 30px Marck, Georgia'; c.textAlign = 'left'; [['Хлеб', '3 наклейки'], ['Молоко', '2 наклейки'], ['Колбаса', '5 наклеек'], ['Квартира', '1 золотая']].forEach(([a, b], i) => { c.fillText(a, 26, 64 + i * 62); c.textAlign = 'right'; c.fillStyle = i === 3 ? '#ffd040' : '#f4f0e0'; c.fillText(b, w - 24, 64 + i * 62); c.textAlign = 'left'; c.fillStyle = '#f4f0e0'; }); }) }), 0, 0, 0, false); }
export function notice() { return mesh(new THREE.PlaneGeometry(.5, .65), new THREE.MeshStandardMaterial({ roughness: 1, color: '#bdbdbd', map: ctex(200, 260, (c, w, h) => { c.fillStyle = '#f4f0e4'; c.fillRect(0, 0, w, h); c.fillStyle = '#1a2850'; c.fillRect(0, 0, w, 40); c.fillStyle = '#fff'; c.font = 'bold 20px Mont, Arial'; c.textAlign = 'center'; c.fillText('ФУТБОЛИЯ', w / 2, 27);
  c.fillStyle = '#111'; c.font = 'bold 22px Mont, Arial'; c.fillText('ПЁТР', w / 2, 80); c.font = '18px Mont, Arial'; c.fillText('ОТПРАВЛЕН', w / 2, 120); c.fillText('В ЗАПАС', w / 2, 146); c.fillStyle = '#c4161c'; c.font = 'bold 26px Mont, Arial'; c.fillText('НАВСЕГДА', w / 2, 190);
  c.strokeStyle = 'rgba(196,22,28,.8)'; c.lineWidth = 4; c.beginPath(); c.arc(150, 225, 24, 0, 7); c.stroke(); c.fillStyle = 'rgba(196,22,28,.8)'; c.font = 'bold 16px Mont, Arial'; c.fillText('10', 150, 231); }) }), 0, 0, 0, false); }
