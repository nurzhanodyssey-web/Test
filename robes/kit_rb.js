// Париж 1794: дома с мансардами и ставнями (фасад — одна текстура), брусчатка, флаги-триколоры, кокарда, фригийский колпак,
// шляпка с кокардой, чепец, фонари-реверберы, мост через Сену, вода, Нотр-Дам вдали, луна, телега, списки на дверях, хлебные карточки.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, horse, candle, barrel } from './kit_r.js';
import { lantern } from './kit_p.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, horse, candle, barrel, lantern };

export let CARD = null;
export const cardReady = new Promise(res => { const im = new Image(); im.onload = () => { CARD = im; res(); }; im.onerror = () => res(); im.src = './cast/robes.png'; });
// Робеспьер-картинка в 3D: плоскость с вырезанной карточкой
export function cardFig(h = 1.85) { const g = new THREE.Group(); if (!CARD) return g; const t = new THREE.Texture(CARD); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true;
  const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .45, side: THREE.DoubleSide, color: '#f2ecec' });
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(h * CARD.width / CARD.height, h), mat); pl.position.y = h / 2; g.add(pl); g.userData = { pl, h, mat };
  // очки на карточке: x≈.47 ширины, y≈.09 сверху
  g.userData.eyes = new THREE.Vector3((.47 - .5) * h * CARD.width / CARD.height, h * (1 - .095), .01);
  g.userData.walk = (t, k = 1) => { pl.position.y = h / 2 + Math.abs(Math.sin(t * 6)) * .04 * k; pl.rotation.z = Math.sin(t * 6) * .02 * k; }; return g; }

const TX = {};
function cached(key, make, rep) { if (!TX[key]) TX[key] = make(); const t = TX[key].clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; if (rep) t.repeat.set(rep[0], rep[1]); return t; }

/* ---------- брусчатка ---------- */
export const cobbleTex = (rx, ry, wet = 0) => cached('cob' + wet, () => ctex(512, 512, (c, w, h) => { c.fillStyle = '#2a2826'; c.fillRect(0, 0, w, h);
  for (let y = 0, r = 0; y < h; y += 26, r++) for (let x = (r % 2) * -16; x < w; x += 32) { const v = 78 + hash(x * 3 + y * 7) * 46; c.fillStyle = `rgb(${v},${v * .97 | 0},${v * .93 | 0})`; c.beginPath(); c.roundRect(x + 2, y + 2, 28, 22, 8); c.fill();
    c.fillStyle = 'rgba(255,255,255,.08)'; c.beginPath(); c.roundRect(x + 5, y + 4, 16, 7, 4); c.fill(); }
  if (wet) for (let i = 0; i < 9; i++) { c.fillStyle = 'rgba(20,24,34,.55)'; c.beginPath(); c.ellipse(hash(i) * w, hash(i + 4) * h, 30 + hash(i + 2) * 50, 12 + hash(i + 3) * 20, 0, 0, 7); c.fill(); } }), [rx, ry]);
export function street(s, len = 60, wid = 8, o = {}) { const g = mesh(new THREE.PlaneGeometry(wid, len), M('#ffffff', { map: cobbleTex(wid / 2.5, len / 2.5, o.wet ? 1 : 0), roughness: o.wet ? .35 : .9, metalness: o.wet ? .2 : 0 }), 0, 0, o.z || 0, false); g.rotation.x = -Math.PI / 2; s.add(g); return g; }

/* ---------- фасад: штукатурка, окна со ставнями, руст первого этажа, дверь, афиши ---------- */
const PAL = [[214, 200, 176], [200, 186, 160], [222, 212, 190], [190, 176, 150], [206, 190, 170]];
const SHUT = ['#3e5a4c', '#5a4a3a', '#4a5a6a', '#6a3a30', '#3a4a3a'];
function facadeDraw(c, w, h, o, lit) { const ppm = w / o.w, fl = o.f, gH = 3.4 * ppm, fH = 2.8 * ppm, col = PAL[o.v % PAL.length];
  if (lit) { c.fillStyle = '#000'; c.fillRect(0, 0, w, h); }
  else { c.fillStyle = `rgb(${col})`; c.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { const k = hash(i + o.v * 17) > .5 ? 1.1 : .85; c.fillStyle = `rgba(${col[0] * k | 0},${col[1] * k | 0},${col[2] * k | 0},.22)`; c.beginPath(); c.ellipse(hash(i + 1) * w, hash(i + 2) * h, 10 + hash(i + 3) * 40, 6 + hash(i + 4) * 20, 0, 0, 7); c.fill(); }
    const gd = c.createLinearGradient(0, h * .6, 0, h); gd.addColorStop(0, 'rgba(30,24,18,0)'); gd.addColorStop(1, 'rgba(30,24,18,.4)'); c.fillStyle = gd; c.fillRect(0, 0, w, h);
    // руст первого этажа
    c.fillStyle = `rgb(${col.map(x => x * .86 | 0)})`; c.fillRect(0, h - gH, w, gH); c.strokeStyle = 'rgba(40,30,20,.45)'; c.lineWidth = 2; for (let y = h - gH; y < h; y += .45 * ppm) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
    // карнизы
    for (let k = 0; k <= fl; k++) { const y = h - gH - k * fH; c.fillStyle = 'rgba(255,255,255,.25)'; c.fillRect(0, y - 6, w, 5); c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, y - 1, w, 4); } }
  // окна
  const nW = Math.max(2, Math.floor(o.w / 1.7)), ww = .95 * ppm, wh = 1.75 * ppm;
  for (let k = 0; k < fl; k++) for (let i = 0; i < nW; i++) { const cx = (i + .5) * w / nW, y = h - gH - k * fH - .45 * ppm - wh; const on = hash(i * 13 + k * 7 + o.v * 3) < (o.litK ?? .35);
    if (lit) { if (on) { const gg = c.createRadialGradient(cx, y + wh * .6, 4, cx, y + wh * .5, wh * .7); gg.addColorStop(0, '#ffcf80'); gg.addColorStop(1, '#c86a20'); c.fillStyle = gg; c.fillRect(cx - ww / 2, y, ww, wh); c.fillStyle = '#000'; c.fillRect(cx - 2, y, 4, wh); c.fillRect(cx - ww / 2, y + wh * .45, ww, 4); } continue; }
    c.fillStyle = '#1a1c22'; c.fillRect(cx - ww / 2, y, ww, wh); c.fillStyle = 'rgba(120,140,170,.25)'; c.fillRect(cx - ww / 2 + 4, y + 4, ww / 2 - 6, wh * .4);
    c.strokeStyle = '#e8e2d6'; c.lineWidth = 5; c.strokeRect(cx - ww / 2, y, ww, wh); c.lineWidth = 3; c.beginPath(); c.moveTo(cx, y); c.lineTo(cx, y + wh); c.moveTo(cx - ww / 2, y + wh * .45); c.lineTo(cx + ww / 2, y + wh * .45); c.stroke();
    // ставни
    const sh = SHUT[(o.v + i) % SHUT.length]; const open = hash(i + k * 5 + o.v) > .3; c.fillStyle = sh;
    if (open) { c.fillRect(cx - ww / 2 - ww * .5, y, ww * .45, wh); c.fillRect(cx + ww / 2 + ww * .05, y, ww * .45, wh); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 2; for (let yy = y + 6; yy < y + wh; yy += 8) { c.beginPath(); c.moveTo(cx - ww, yy); c.lineTo(cx - ww / 2 - ww * .05, yy); c.moveTo(cx + ww / 2 + ww * .05, yy); c.lineTo(cx + ww, yy); c.stroke(); } }
    else { c.fillRect(cx - ww / 2, y, ww, wh); c.strokeStyle = 'rgba(0,0,0,.35)'; c.lineWidth = 2; for (let yy = y + 6; yy < y + wh; yy += 8) { c.beginPath(); c.moveTo(cx - ww / 2, yy); c.lineTo(cx + ww / 2, yy); c.stroke(); } }
    c.fillStyle = '#d8d0c0'; c.fillRect(cx - ww / 2 - 6, y + wh, ww + 12, 7);
    if (k === 0 && o.balcony !== false) { c.strokeStyle = '#141414'; c.lineWidth = 3; c.strokeRect(cx - ww / 2 - 8, y + wh * .62, ww + 16, wh * .38); for (let xx = cx - ww / 2 - 8; xx < cx + ww / 2 + 8; xx += 9) { c.beginPath(); c.moveTo(xx, y + wh * .62); c.lineTo(xx, y + wh); c.stroke(); } } }
  if (lit) return;
  // двери/лавка
  const dx = o.doorX ?? .5; const dw = 1.4 * ppm, dh = 2.6 * ppm, x0 = dx * w - dw / 2, y0 = h - dh;
  c.fillStyle = '#3a2618'; c.fillRect(x0, y0 + dw / 2, dw, dh - dw / 2); c.beginPath(); c.arc(dx * w, y0 + dw / 2, dw / 2, Math.PI, 0); c.fill();
  c.strokeStyle = '#1e140c'; c.lineWidth = 3; for (let xx = x0 + dw / 4; xx < x0 + dw; xx += dw / 4) { c.beginPath(); c.moveTo(xx, y0 + dw / 2); c.lineTo(xx, h); c.stroke(); }
  if (o.shop) { const sw = 2.4 * ppm, sx = (dx < .5 ? .75 : .25) * w - sw / 2; c.fillStyle = '#2a1a12'; c.fillRect(sx, h - 2.4 * ppm, sw, 2.4 * ppm); c.fillStyle = 'rgba(255,200,120,.35)'; c.fillRect(sx + 8, h - 2.2 * ppm, sw - 16, 1.2 * ppm);
    c.fillStyle = '#6a1a14'; c.fillRect(sx - 10, h - 3.0 * ppm, sw + 20, .5 * ppm); c.fillStyle = '#f0dca0'; c.font = `900 ${.32 * ppm | 0}px Mont, Arial`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(o.shop, sx + sw / 2, h - 2.75 * ppm); }
  // афиши и надписи
  const P = ['LIBERTÉ', 'ÉGALITÉ', 'LOI', 'DÉCRET', 'AVIS'];
  for (let i = 0; i < (o.posters ?? 3); i++) { const px = (.08 + hash(i + o.v * 5) * .8) * w, py = h - gH + (.4 + hash(i * 3 + o.v) * .9) * ppm, pw = (.5 + hash(i + 9) * .3) * ppm, ph = pw * 1.35; if (Math.abs(px - dx * w) < dw) continue;
    c.save(); c.translate(px, py); c.rotate((hash(i + 2) - .5) * .12); c.fillStyle = ['#e8e0c8', '#d8c8a0', '#e8d8d0'][i % 3]; c.fillRect(-pw / 2, 0, pw, ph); c.fillStyle = '#2a1a14'; c.font = `900 ${pw * .2 | 0}px Mont, Arial`; c.textAlign = 'center'; c.fillText(P[(i + o.v) % P.length], 0, ph * .25);
    c.fillStyle = 'rgba(40,30,20,.6)'; for (let l = 0; l < 6; l++) c.fillRect(-pw * .38, ph * (.38 + l * .09), pw * .76 * (.6 + hash(l + i) * .4), 2); c.fillStyle = '#b0201c'; c.fillRect(-pw / 2, ph - 4, pw, 4); c.restore(); } }
export function house(o = {}) { o = Object.assign({ w: 6, f: 4, v: 0, d: 7 }, o); const H = 3.4 + o.f * 2.8 + .3, g = new THREE.Group(); const tw = 256, th = Math.round(256 * H / o.w);
  const map = ctex(tw * 2, th * 2, (c, w, h) => facadeDraw(c, w, h, o, false)); const mats = [M('#ffffff', { map: plasterSide(o), roughness: .95 })];
  const fm = M('#ffffff', { map, roughness: .9 }); if (o.night) { fm.emissiveMap = ctex(tw, th, (c, w, h) => facadeDraw(c, w, h, o, true)); fm.emissive = new THREE.Color('#ffffff'); fm.emissiveIntensity = 1.4; }
  const b = mesh(new THREE.BoxGeometry(o.w, H, o.d), [mats[0], mats[0], mats[0], mats[0], fm, mats[0]], 0, H / 2, -o.d / 2); g.add(b);
  // мансарда: трапеция + слуховые окна + трубы
  const sh = new THREE.Shape([new THREE.Vector2(0, 0), new THREE.Vector2(o.d, 0), new THREE.Vector2(o.d - .9, 2.2), new THREE.Vector2(o.d - 2.2, 3.2), new THREE.Vector2(2.2, 3.2), new THREE.Vector2(.9, 2.2)]);
  const rf = mesh(new THREE.ExtrudeGeometry(sh, { depth: o.w, bevelEnabled: false }), M(o.roof || '#4a5060', { roughness: .55, metalness: .15 }), -o.w / 2, H, 0); rf.rotation.y = Math.PI / 2; g.add(rf);
  const nW = Math.max(1, Math.floor(o.w / 2.4)); for (let i = 0; i < nW; i++) { const x = -o.w / 2 + (i + .5) * o.w / nW; const dm = mesh(new THREE.BoxGeometry(.9, 1.2, .9), M('#d8d0c0', { roughness: .8 }), x, H + 1.0, -.65); g.add(dm);
    g.add(mesh(new THREE.PlaneGeometry(.55, .75), o.night && hash(i + o.v) > .5 ? E('#ffb050', 1.6) : M('#1a1c22'), x, H + .95, -.19, false)); const cap = mesh(new THREE.ConeGeometry(.75, .5, 4), M(o.roof || '#4a5060'), x, H + 1.85, -.65); cap.rotation.y = Math.PI / 4; g.add(cap); }
  for (const x of [-o.w / 2 + .5, o.w / 2 - .5]) { g.add(mesh(new THREE.BoxGeometry(.7, 1.6, .5), M('#a8705a', { roughness: .9 }), x, H + 3.2, -o.d / 2)); for (const k of [-.15, .15]) g.add(mesh(new THREE.CylinderGeometry(.07, .08, .35, 8), M('#b86a4a'), x + k, H + 4.15, -o.d / 2)); }
  g.userData = { H, door: new THREE.Vector3(((o.doorX ?? .5) - .5) * o.w, 0, 0) }; return g; }
const plasterSide = o => cached('side' + (o.v % PAL.length), () => ctex(64, 64, (c, w, h) => { c.fillStyle = `rgb(${PAL[o.v % PAL.length].map(x => x * .9 | 0)})`; c.fillRect(0, 0, w, h); }));
// улица: два ряда домов лицом друг к другу (ось z), брусчатка; flags — флаги из окон
export function parisStreet(s, o = {}) { const len = o.len || 60, wid = o.wid || 8; street(s, len + 20, wid, o); const R = [];
  for (const side of [-1, 1]) { let z = -len / 2 + (side > 0 ? 3 : 0); let i = 0; while (z < len / 2) { const w = 5 + hash(i * 7 + side * 3) * 3; const h = house({ w, f: 3 + (hash(i + side) > .5 ? 1 : 0), v: i * 2 + (side > 0 ? 1 : 0) + (o.seed || 0), night: o.night, shop: o.shops && i % 3 === 1 ? o.shops[i % o.shops.length] : null, litK: o.litK, posters: o.posters });
      h.position.set(side * wid / 2, 0, z + w / 2); h.rotation.y = -side * Math.PI / 2; s.add(h); R.push(h);
      if (o.flags && hash(i * 5 + side) > .45) { const f = flag(1.6, 1.0); f.position.set(side * (wid / 2 - .1), 7 + hash(i) * 3, z + w / 2); f.rotation.set(0, -side * Math.PI / 2, 0); s.add(f); R.push(f); }
      z += w; i++; } }
  return R; }

/* ---------- флаг-триколор ---------- */
const triTex = () => cached('tri', () => ctex(96, 64, (c, w, h) => { c.fillStyle = '#1e3a8a'; c.fillRect(0, 0, w / 3, h); c.fillStyle = '#f4f0e8'; c.fillRect(w / 3, 0, w / 3, h); c.fillStyle = '#c8202a'; c.fillRect(w * 2 / 3, 0, w / 3, h); }));
export function flag(w = 1.6, h = 1.0) { const g = new THREE.Group(); const geo = new THREE.PlaneGeometry(w, h, 12, 4); const p0 = geo.attributes.position.array.slice();
  const f = mesh(geo, M('#ffffff', { map: triTex(), roughness: .9, side: THREE.DoubleSide }), w / 2 + .05, -h / 2, 0); g.add(f);
  const pole = mesh(new THREE.CylinderGeometry(.025, .025, 2.4, 8), M('#4a3a2a'), .6, 0, 0); pole.rotation.z = Math.PI / 2 - .5; pole.position.set(.4, -.3, 0); g.add(pole);
  g.rotation.z = -.5; g.userData.wave = t => { const a = geo.attributes.position.array; for (let i = 0; i < a.length; i += 3) { const x = p0[i] + w / 2; a[i + 2] = Math.sin(x * 3 - t * 5 + p0[i + 1]) * .08 * x; } geo.attributes.position.needsUpdate = true; geo.computeVertexNormals(); };
  g.userData.wave(0); return g; }

/* ---------- кокарда: складчатая розетка красный—белый—синий + ленты ---------- */
const cockTex = () => cached('cock', () => ctex(256, 256, (c, w, h) => { const cx = w / 2; const ring = (r, col) => { c.fillStyle = col; c.beginPath(); c.arc(cx, cx, r, 0, 7); c.fill(); };
  ring(126, '#c41a24'); ring(88, '#f4f0e8'); ring(52, '#1e3a8a'); c.strokeStyle = 'rgba(0,0,0,.22)'; c.lineWidth = 2; for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2; c.beginPath(); c.moveTo(cx + Math.cos(a) * 54, cx + Math.sin(a) * 54); c.lineTo(cx + Math.cos(a) * 124, cx + Math.sin(a) * 124); c.stroke(); }
  ring(18, '#c9a040'); }));
export function cockade(r = .08, tails = true) { const g = new THREE.Group(); const d = mesh(new THREE.CylinderGeometry(r, r * .9, r * .25, 40), [M('#a8141c'), M('#ffffff', { map: cockTex(), roughness: .7 }), M('#a8141c')], 0, 0, 0); d.rotation.x = Math.PI / 2; g.add(d);
  if (tails) for (const s of [-1, 1]) { const t = new THREE.Group(); t.position.set(s * r * .3, -r * .6, -r * .05); for (let k = 0; k < 3; k++) { const b = mesh(new THREE.BoxGeometry(r * .32, r * 1.6, r * .04), M(['#1e3a8a', '#f4f0e8', '#c41a24'][k]), s * (k - 1) * r * .3, -r * .8, 0); t.add(b); } t.rotation.z = s * .35; g.add(t); }
  return g; }
// фригийский колпак на голову
export function phrygian(p, col = '#b01a1c') { const m = M(col, { roughness: .9 }); const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(.245, 24, 16, 0, Math.PI * 2, 0, Math.PI * .55), m, 0, .06, -.01); b.scale.set(1, 1.3, 1.05); g.add(b);
  const tip = mesh(new THREE.SphereGeometry(.13, 16, 12), m, 0, .38, .1); tip.scale.set(.9, .8, 1.4); g.add(tip); const tp2 = mesh(new THREE.SphereGeometry(.08, 12, 10), m, 0, .34, .24); g.add(tp2);
  const ck = cockade(.055, false); ck.position.set(.17, .14, .14); ck.rotation.y = .7; g.add(ck); p.head.add(g); return g; }
// чепец (белый, с оборкой)
export function mobCap(p, col = '#f4f0e6') { const m = M(col, { roughness: .8 }); const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(.255, 28, 16, 0, Math.PI * 2, 0, Math.PI * .55), m, 0, .07, -.03); b.scale.set(1.04, 1.15, 1.08); b.rotation.x = -.25; g.add(b);
  const fr = mesh(new THREE.TorusGeometry(.25, .035, 8, 40), m, 0, .04, .0); fr.rotation.x = Math.PI / 2 - .5; fr.scale.set(1.04, 1.06, 1); g.add(fr); p.head.add(g); return g; }
// шляпка с широкими полями, лентой и (опционально) кокардой; возвращает {hat, ck}
export function bonnet(p, withCock = true, col = '#3a2a20') { const m = M(col, { roughness: .85 }); const hat = new THREE.Group(); const brim = mesh(new THREE.CylinderGeometry(.42, .42, .02, 40), m, 0, 0, 0); hat.add(brim);
  const cr = mesh(new THREE.CylinderGeometry(.2, .23, .17, 28), m, 0, .09, 0); hat.add(cr); const rb = mesh(new THREE.CylinderGeometry(.235, .235, .05, 28), M('#1a1a1a', { roughness: .6 }), 0, .04, 0); hat.add(rb);
  let ck = null; if (withCock) { ck = cockade(.075, false); ck.position.set(.13, .07, .19); ck.rotation.y = .6; hat.add(ck); }
  hat.position.set(0, .2, -.01); hat.rotation.x = -.12; p.head.add(hat); return { hat, ck }; }

/* ---------- фонарь-ревербер на кронштейне ---------- */
export function reverb(o = {}) { const g = new THREE.Group(), im = M('#1a1a1c', { metalness: .6, roughness: .45 });
  const arm = mesh(new THREE.BoxGeometry(.05, .05, 1.0), im, 0, 0, .5); g.add(arm); const hang = mesh(new THREE.CylinderGeometry(.008, .008, .4, 4), im, 0, -.2, .95); g.add(hang);
  const box = mesh(new THREE.CylinderGeometry(.16, .12, .34, 6), new THREE.MeshStandardMaterial({ color: '#ffe6b0', emissive: '#ffb04a', emissiveIntensity: o.on === false ? 0 : 2.2, transparent: true, opacity: .9 }), 0, -.55, .95); g.add(box);
  g.add(mesh(new THREE.ConeGeometry(.22, .16, 6), im, 0, -.32, .95)); const gl = glow('#ffb04a', 2.2, o.on === false ? 0 : .95); gl.position.set(0, -.55, .95); g.add(gl);
  let L = null; if (o.light !== false) { L = new THREE.PointLight('#ffae55', o.li ?? 9, o.range ?? 11, 1.4); L.position.set(0, -.6, .95); L.castShadow = !!o.shadow; if (o.shadow) L.shadow.mapSize.set(512, 512); g.add(L); }
  g.userData = { L, gl, lamp: new THREE.Vector3(0, -.55, .95) }; return g; }

/* ---------- мост, вода, Нотр-Дам, луна ---------- */
const stoneBlk = () => cached('sblk', () => ctex(256, 256, (c, w, h) => { c.fillStyle = '#4a463e'; c.fillRect(0, 0, w, h); for (let y = 0, r = 0; y < h; y += 24, r++) for (let x = (r % 2) * -24; x < w; x += 48) { const v = 80 + hash(x + y * 3) * 30; c.fillStyle = `rgb(${v},${v * .96 | 0},${v * .9 | 0})`; c.fillRect(x + 1, y + 1, 46, 22); } }));
export function bridge(L = 40, Wd = 6, hgt = 4.5) { const g = new THREE.Group(); const sm_ = M('#ffffff', { map: stoneBlk(), roughness: .9 }); sm_.map.repeat.set(L / 4, 1);
  const sh = new THREE.Shape(); sh.moveTo(-L / 2, -1); sh.lineTo(L / 2, -1); sh.lineTo(L / 2, hgt); sh.lineTo(-L / 2, hgt); sh.lineTo(-L / 2, -1);
  const n = 4, span = L / n; for (let i = 0; i < n; i++) { const cx = -L / 2 + (i + .5) * span, r = span * .38; const hp = new THREE.Path(); hp.moveTo(cx - r, -1); hp.lineTo(cx - r, .6); hp.absarc(cx, .6, r, Math.PI, 0, true); hp.lineTo(cx + r, -1); hp.lineTo(cx - r, -1); sh.holes.push(hp); }
  const b = mesh(new THREE.ExtrudeGeometry(sh, { depth: Wd, bevelEnabled: false }), sm_, 0, 0, -Wd / 2); g.add(b);
  for (const z of [-Wd / 2 + .2, Wd / 2 - .2]) g.add(mesh(new THREE.BoxGeometry(L, .9, .4), sm_, 0, hgt + .45, z));
  const deck = mesh(new THREE.PlaneGeometry(L, Wd - .8), M('#ffffff', { map: cobbleTex(L / 2.5, 2, 1), roughness: .4, metalness: .15 }), 0, hgt + .01, 0, false); deck.rotation.x = -Math.PI / 2; g.add(deck);
  g.userData = { top: hgt }; return g; }
export function water(s, size = 200, y = 0) { const w = mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ color: '#0a1220', roughness: .12, metalness: .6 }), 0, y, 0, false); w.rotation.x = -Math.PI / 2; s.add(w); return w; }
export function notreDame(col = '#1a1e2c') { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: col, fog: true }); for (const x of [-4, 4]) { g.add(mesh(new THREE.BoxGeometry(5, 22, 5), m, x, 11, 0, false)); for (const k of [-1.8, 1.8]) g.add(mesh(new THREE.BoxGeometry(.5, 1.2, .5), m, x + k, 22.6, 0, false)); }
  g.add(mesh(new THREE.BoxGeometry(3, 14, 5), m, 0, 7, 0, false)); g.add(mesh(new THREE.BoxGeometry(12, 13, 30), m, 0, 6.5, -17, false)); const rf = mesh(new THREE.ConeGeometry(8.6, 6, 4), m, 0, 16, -17, false); rf.rotation.y = Math.PI / 4; rf.scale.z = 2.4; g.add(rf);
  const sp = mesh(new THREE.ConeGeometry(.8, 12, 8), m, 0, 25, -20, false); g.add(sp); const rose = mesh(new THREE.CircleGeometry(1.6, 24), new THREE.MeshBasicMaterial({ color: '#c88a40', fog: true }), 0, 11, 2.52, false); g.add(rose); return g; }
export function moon(s, pos = [-20, 40, -90], sz = 6) { const m = mesh(new THREE.CircleGeometry(sz / 2, 32), new THREE.MeshBasicMaterial({ color: '#f4efd8', fog: false }), ...pos, false); m.lookAt(0, 0, 0); s.add(m); const gl = glow('#c8d4ff', sz * 3, .5); gl.position.set(...pos); s.add(gl); return m; }
// дальние крыши (силуэты) — плоские прямоугольники с трубами
export function skyline(s, z = -60, n = 30, col = '#141824', y0 = 0) { const m = new THREE.MeshBasicMaterial({ color: col, fog: true }); for (let i = 0; i < n; i++) { const x = -70 + i * 140 / n, h = 10 + hash(i) * 8; s.add(mesh(new THREE.BoxGeometry(140 / n, h, 2), m, x, y0 + h / 2, z + hash(i + 3) * 6, false));
  const r = mesh(new THREE.ConeGeometry(140 / n * .72, 3, 4), m, x, y0 + h + 1.4, z + hash(i + 3) * 6, false); r.rotation.y = Math.PI / 4; r.scale.z = .3; s.add(r); s.add(mesh(new THREE.BoxGeometry(.6, 1.6, .6), m, x + 1.2, y0 + h + 2.3, z + hash(i + 3) * 6, false)); } }

/* ---------- телега (тумбрель), бумаги, хлеб ---------- */
export function tumbrel() { const g = new THREE.Group(), wd = M('#ffffff', { map: plankTex(2, 1, [96, 70, 48]), roughness: .9 });
  g.add(mesh(new THREE.BoxGeometry(1.5, .1, 2.6), wd, 0, .95, 0)); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) g.add(mesh(new THREE.BoxGeometry(.06, .08, 2.6), wd, s * .72, 1.25 + k * .25, 0));
  for (const s of [-1, 1]) for (let z = -1.2; z <= 1.21; z += .6) g.add(mesh(new THREE.BoxGeometry(.06, .75, .06), wd, s * .72, 1.35, z));
  g.add(mesh(new THREE.BoxGeometry(1.5, .06, .3), wd, 0, 1.3, -.9)); // скамья
  const wheels = []; for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(s * .9, .62, 0); const t = mesh(new THREE.TorusGeometry(.6, .06, 8, 28), M('#3a2a1c'), 0, 0, 0); t.rotation.y = Math.PI / 2; w.add(t);
    for (let k = 0; k < 8; k++) { const sp = mesh(new THREE.BoxGeometry(.04, 1.16, .04), M('#4a3624'), 0, 0, 0); sp.rotation.x = k / 8 * Math.PI; w.add(sp); } g.add(w); wheels.push(w); }
  for (const s of [-1, 1]) { const sh = mesh(new THREE.CylinderGeometry(.035, .035, 2.6, 6), M('#4a3624'), s * .45, 1.0, 2.4); sh.rotation.x = Math.PI / 2 - .1; g.add(sh); }
  g.userData.roll = t => wheels.forEach(w => w.rotation.x = t * 2.2); return g; }
const NAMES = ['Citoyen MOREAU', 'Citoyenne LEBRUN', 'Citoyen GIRARD', 'Citoyenne DUVAL', 'Citoyen ROUX', 'Citoyenne FAURE', 'Citoyen BLANC', 'Citoyenne (toi)'];
// список жильцов на двери. gone — индекс вырванной строки, mark — обведённая красным
export function listTex(o = {}) { return ctex(256, 384, (c, w, h) => { c.fillStyle = '#e8dcc0'; c.fillRect(0, 0, w, h); for (let i = 0; i < 200; i++) { c.fillStyle = 'rgba(120,90,50,.08)'; c.fillRect(hash(i) * w, hash(i + 1) * h, 6, 3); }
  c.fillStyle = '#2a1a10'; c.textAlign = 'center'; c.font = '900 22px Mont, Arial'; c.fillText('SECTION', w / 2, 34); c.font = '700 15px Mont, Arial'; c.fillText('LISTE DES HABITANTS', w / 2, 58); c.fillRect(30, 70, w - 60, 2);
  c.textAlign = 'left'; c.font = 'italic 600 17px "Playfair Display", Georgia, serif'; const N = o.names || NAMES.slice(0, 7);
  N.forEach((n, i) => { const y = 102 + i * 36; if (i === o.gone) { c.fillStyle = '#e8dcc0'; c.fillRect(20, y - 20, w - 40, 30); c.strokeStyle = 'rgba(80,50,20,.5)'; c.setLineDash([3, 3]); c.strokeRect(22, y - 18, w - 44, 26); c.setLineDash([]); return; }
    c.fillStyle = '#2a1a10'; c.fillText((i + 1) + '. ' + n, 28, y); if (i === o.mark) { c.strokeStyle = '#c41a1a'; c.lineWidth = 3; c.beginPath(); c.ellipse(w / 2, y - 6, w / 2 - 14, 17, 0, 0, 7); c.stroke(); } });
  if (o.stamp) { c.save(); c.translate(w * .7, h * .86); c.rotate(-.3); c.strokeStyle = '#a01a1a'; c.lineWidth = 3; c.beginPath(); c.arc(0, 0, 34, 0, 7); c.stroke(); c.fillStyle = '#a01a1a'; c.font = '900 12px Mont, Arial'; c.textAlign = 'center'; c.fillText('COMITÉ', 0, -4); c.fillText('1794', 0, 12); c.restore(); } }); }
export function listPaper(o = {}, s = .5) { const m = mesh(new THREE.PlaneGeometry(s * .667, s), M('#ffffff', { map: listTex(o), roughness: .9, side: THREE.DoubleSide }), 0, 0, 0, false); return m; }
// хлебная карточка
export const breadCardTex = () => cached('bcard', () => ctex(256, 160, (c, w, h) => { c.fillStyle = '#efe4c8'; c.fillRect(0, 0, w, h); c.strokeStyle = '#5a3a1a'; c.lineWidth = 4; c.strokeRect(6, 6, w - 12, h - 12);
  c.fillStyle = '#3a2210'; c.textAlign = 'center'; c.font = '900 24px Mont, Arial'; c.fillText('CARTE DE PAIN', w / 2, 44); c.font = '700 16px Mont, Arial'; c.fillText('Section des Piques', w / 2, 72); c.fillText('1 livre ½ par jour', w / 2, 100);
  c.fillStyle = '#c41a1a'; c.beginPath(); c.arc(w - 40, h - 36, 16, 0, 7); c.fill(); c.fillStyle = '#1e3a8a'; c.beginPath(); c.arc(w - 40, h - 36, 6, 0, 7); c.fill(); }));
export function breadCard(s = .4) { return mesh(new THREE.PlaneGeometry(s, s * .625), M('#ffffff', { map: breadCardTex(), roughness: .9, side: THREE.DoubleSide }), 0, 0, 0, false); }
export function loaf(s = 1) { const g = new THREE.Group(); const b = mesh(new THREE.SphereGeometry(.16, 16, 12), M('#b8743a', { roughness: .7 }), 0, .08, 0); b.scale.set(1.2, .65, 1); g.add(b);
  for (let i = 0; i < 3; i++) { const cu = mesh(new THREE.BoxGeometry(.18, .02, .025), M('#e8c890'), -.06 + i * .06, .17, 0); cu.rotation.y = .6; g.add(cu); } g.scale.setScalar(s); return g; }
export function basket() { const g = new THREE.Group(); const m = M('#a8803a', { roughness: .9 }); g.add(mesh(new THREE.CylinderGeometry(.22, .16, .2, 18, 1, true), m, 0, .1, 0)); g.add(mesh(new THREE.CylinderGeometry(.16, .16, .02, 18), m, 0, .01, 0));
  const hd = mesh(new THREE.TorusGeometry(.2, .015, 6, 20, Math.PI), m, 0, .2, 0); g.add(hd); return g; }
// перо
export function quill(L = .35) { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(.004, .002, L, 6), M('#e8e0cc'), 0, L / 2, 0)); const v = mesh(new THREE.SphereGeometry(.04, 10, 8), M('#f4f0e8', { roughness: .8 }), .012, L * .68, 0); v.scale.set(.35, 3.2, .12); v.rotation.z = -.12; g.add(v); return g; }
// решётка
export function bars(w = 1.4, h = 1.8, n = 7) { const g = new THREE.Group(), m = M('#2a2a2e', { metalness: .8, roughness: .4 }); for (let i = 0; i < n; i++) g.add(mesh(new THREE.CylinderGeometry(.025, .025, h, 8), m, -w / 2 + i * w / (n - 1), h / 2, 0));
  for (const y of [.15, h - .15]) g.add(mesh(new THREE.BoxGeometry(w + .1, .06, .06), m, 0, y, 0)); return g; }
// эшафот вдали (силуэт)
export function scaffold(col = '#100c0c') { const g = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color: col, fog: true }); g.add(mesh(new THREE.BoxGeometry(5, 2.2, 5), m, 0, 1.1, 0, false));
  for (const x of [-.45, .45]) g.add(mesh(new THREE.BoxGeometry(.18, 4.6, .18), m, x, 2.2 + 2.3, 0, false)); g.add(mesh(new THREE.BoxGeometry(1.2, .25, .25), m, 0, 6.8, 0, false));
  for (let i = 0; i < 6; i++) g.add(mesh(new THREE.BoxGeometry(1.4, .12, .4), m, 0, .2 + i * .36, 2.7 + i * .35, false)); return g; }
// статуя Свободы (силуэт на постаменте)
export function liberty(col = '#c8c0b0') { const g = new THREE.Group(), m = M(col, { roughness: .9 }); g.add(mesh(new THREE.BoxGeometry(2.4, 4, 2.4), m, 0, 2, 0)); const b = mesh(new THREE.CylinderGeometry(.5, .9, 3.6, 16), m, 0, 5.8, 0); g.add(b);
  g.add(mesh(new THREE.SphereGeometry(.45, 16, 12), m, 0, 8, 0)); const arm = mesh(new THREE.CylinderGeometry(.14, .14, 2.2, 8), m, .5, 8.4, 0); arm.rotation.z = -.3; g.add(arm); g.add(mesh(new THREE.ConeGeometry(.3, .5, 8), m, .85, 9.6, 0)); return g; }
