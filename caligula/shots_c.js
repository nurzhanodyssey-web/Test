// Серия 6: Калигула. Время планов — в секундах готовой озвучки (voice_fast.mp3), SPEED=1.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, glow, fog, horse,
  plasterTex, marbleTex, stoneTex, tileTex, column, temple, insula, amphora, pot, bread, oven, table, lamp, chariot, couch, grapes, brazier, boards } from './kit_c.js';
import { toonChar, clothTex } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

/* ---------- персонажи ---------- */
const you = () => toonChar({ skin: '#eec39a', shirtTex: clothTex('#c8b48a'), collar: '#c8b48a', pants: '#a89466', shoes: '#5a3a1e', sleeves: 'short', hair: 'curly', hairCol: '#3a2414', belt: '#6a3a1e',
  face: { eyeR: 33, lid: .2, brow: -.12, browCol: '#3a2414', smile: 0, mouthW: 13, freckles: true } });
const mother = () => toonChar({ skin: '#ecc0a0', shirt: '#6a4a5a', robe: '#6a4a5a', collar: '#6a4a5a', hat: 'veil', hatCol: '#4e3444', shoes: '#4a2a1a',
  face: { eyeR: 30, lid: .32, brow: -.18, browCol: '#3a2418', smile: -.05, mouthW: 12, blush: 'rgba(220,100,90,.3)' } });
const sister = () => toonChar({ skin: '#f4cca8', shirt: '#c8704a', robe: '#c8704a', collar: '#e8d0a8', hair: 'bun', hairCol: '#4a2a14', shoes: '#5a3a1e', scale: .62,
  face: { eyeR: 36, eyeK: .95, lid: .12, brow: -.2, browCol: '#4a2a14', smile: .3, mouthW: 12, freckles: true } });
const lucius = () => toonChar({ skin: '#e2b08a', bulk: 1.2, shirtTex: clothTex('#a89878'), collar: '#a89878', pants: '#8a7a5a', shoes: '#4a2a14', sleeves: 'short', apron: '#7a5238', hair: 'short', hairCol: '#8a8478',
  face: { eyeR: 29, lid: .32, brow: 0, browCol: '#6a645a', mouthW: 14, wrinkles: true, stubble: true } });
const boy = () => toonChar({ skin: '#e8b890', shirtTex: clothTex('#8a6a4a'), collar: '#8a6a4a', pants: '#6a4a2a', shoes: '#4a2a14', sleeves: 'short', hair: 'curly', hairCol: '#1a120c', scale: .74,
  face: { eyeR: 34, eyeK: .9, lid: .1, brow: -.25, browCol: '#1a120c', smile: .5, mouthW: 12 } });
const praetor = (i = 0) => toonChar({ skin: ['#e0b08a', '#d8a47e', '#e6ba94'][i % 3], armor: true, shirt: '#a8a8b0', collar: '#7a0e12', pants: '#7a0e12', shoes: '#4a2a14', cape: '#7a0e12', hat: 'helmet', hatCol: '#b8a060', belt: '#3a2414',
  face: { eyeR: 27, lid: .55, brow: .45, browCol: '#1a120c', browThick: 1.3, iris: '#0a0604', mouthW: 11, smile: -.3, stubble: true } });
const caligula = () => toonChar({ skin: '#f0cca8', shirtTex: clothTex('#dcd2c0'), collar: '#eee6d6', robe: '#dcd2c0', trim: '#6a1a4a', sleeves: 'short', hat: 'laurel', hair: 'curly', hairCol: '#5a3a22', shoes: '#6a4a2a',
  face: { eyeR: 31, lid: .45, brow: .28, browCol: '#4a3020', mouthW: 15, smile: .45 } });
const senator = (i = 0) => toonChar({ skin: ['#ecc4a0', '#e2b48e', '#f0caa8', '#dcae88'][i % 4], bulk: [1, 1.2, 1.1, .95][i % 4], shirtTex: clothTex('#bdb3a0'), collar: '#ece4d2', robe: '#bdb3a0', trim: '#6a1a4a', sleeves: 'short',
  hair: 'short', hairCol: ['#c8c4bc', '#8a8478', '#5a4a3a', '#e0dcd4'][i % 4], shoes: '#4a1a1a',
  face: { eyeR: 28 + hash(i) * 4, lid: .38, brow: -.1 + hash(i + 1) * .2, browCol: '#6a645a', mouthW: 12, wrinkles: i % 2 === 0, smile: -.15 } });
const citizen = (i = 0) => { const cols = ['#a85a3a', '#6a7a5a', '#c8a870', '#5a5a7a', '#8a4a5a', '#b89a6a']; const fem = i % 3 === 1;
  return toonChar({ skin: ['#f0c8a0', '#e0b088', '#c89068', '#f4d0aa'][i % 4], shirtTex: clothTex(cols[i % 6]), collar: cols[i % 6], robe: fem ? cols[i % 6] : null, pants: '#8a7454', shoes: '#4a2a14', sleeves: 'short', belt: fem ? null : '#4a2a14',
    hat: fem ? 'veil' : null, hatCol: ['#7a5a6a', '#5a6a7a', '#8a6a4a'][i % 3], hair: fem ? 'bun' : 'short', hairCol: ['#3a2414', '#1a120c', '#6a4a2a'][i % 3], beard: !fem && i % 2 ? { col: '#2a1a10', type: 'full' } : null,
    face: { eyeR: 28 + hash(i) * 5, lid: .25 + hash(i + 1) * .2, brow: -.15 + hash(i + 2) * .2, browCol: '#3a2414', mouthW: 12, freckles: i % 4 === 2 } }); };
const walk = (p, lt, sp = 7, ph = 0, a = .45) => { const w = Math.sin(lt * sp + ph) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; };
const laugh = (p, lt, k = 1) => { p.live(lt, 0, 0); p.setFace({ mouth: Math.round(clamp(.55 + .45 * Math.abs(Math.sin(lt * 14))) * 8) / 8 * k, smile: .6, lidAdd: .12, browUp: .6 }); p.head.rotation.x = -.15 * k + Math.sin(lt * 14) * .06 * k; };

/* ---------- базовые сцены ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .4) * .6; if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]);
  const cam = new THREE.PerspectiveCamera(o.fov || 42, RW / RH, .05, 300); return { s, cam }; }
const DAY = s => { sky(s, '#6a9ac8', '#c8d8e4', '#f0e2c8'); return dayLights(s, { pos: [10, 16, 8], si: 1.9, hi: .8, sun: '#fff0d4', sky: '#d4e0f0', ground: '#8a6a4a' }); };
const DUSK = s => { sky(s, '#1c2244', '#7a4a5a', '#e08a50'); return dayLights(s, { pos: [-14, 4, -6], sun: '#ff9a5a', si: 1.6, sky: '#6a6a9a', ground: '#2a1a14', hi: .6 }); };
const NIGHT = s => { s.background = new THREE.Color('#05070e'); const m = new THREE.DirectionalLight('#7a90c8', .55); m.position.set(-6, 12, 4); s.add(m); s.add(new THREE.HemisphereLight('#2a3450', '#080604', .35)); return m; };
// римская улица вдоль оси z; инсулы по обе стороны фасадами к дороге
function street(s, o = {}) { const len = o.len || 70;
  const pv = mesh(new THREE.PlaneGeometry(9, len), M('#ffffff', { map: stoneTex(3, len / 3), roughness: o.wet ? .25 : .7, metalness: o.wet ? .3 : 0 }), 0, 0, -len / 2 + 10, false); pv.rotation.x = -Math.PI / 2; s.add(pv);
  for (const sd of [-1, 1]) { const sw = mesh(new THREE.BoxGeometry(2.2, .2, len), M('#ffffff', { map: marbleTex(1, len / 2, '#b8aa96'), roughness: .9 }), sd * 5.6, .1, -len / 2 + 10); s.add(sw); }
  const ins = []; for (let k = 0; k < (o.n || 6); k++) for (const sd of [-1, 1]) { const w = 7 + hash(k * 3 + sd) * 2; const b = insula({ w, d: 7, fl: 3 + (hash(k + sd * 5) > .5 ? 1 : 0), i: k * 2 + (sd > 0 ? 1 : 0), lit: o.lit, laundry: (k + sd) % 3 === 0 });
    b.position.set(sd * 6.8, 0, 8 - k * 9.5 + (sd > 0 ? 3 : 0)); b.rotation.y = -sd * Math.PI / 2; s.add(b); ins.push(b); }
  if (o.temple !== false) { const t = temple(); t.position.set(0, 0, -len + 8); t.scale.setScalar(.9); s.add(t); }
  return ins; }
function crowd(s, n, o = {}) { const ppl = []; for (let i = 0; i < n; i++) { const p = citizen(i + (o.seed || 0)); p.root.position.set((hash(i * 3 + 1) - .5) * (o.w || 6), 0, (o.z || 0) - hash(i * 5 + 2) * (o.d || 14)); p.root.rotation.y = hash(i + 9) > .5 ? 0 : Math.PI; s.add(p.root); ppl.push(p); } return ppl; }
function room(s, o = {}) { // комната с оштукатуренными стенами, деревянный пол
  const fl = mesh(new THREE.PlaneGeometry(10, 10), M('#ffffff', { map: plankTex(5, 5, [80, 56, 36]), roughness: .7 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  const wm = M('#ffffff', { map: plasterTex(2, 1, o.col || [170, 110, 72]), roughness: .95 });
  const bk = mesh(new THREE.PlaneGeometry(10, 4), wm, 0, 2, -2.5, false); s.add(bk);
  const sd = mesh(new THREE.PlaneGeometry(10, 4), wm, -3, 2, 0, false); sd.rotation.y = Math.PI / 2; s.add(sd);
  const sd2 = mesh(new THREE.PlaneGeometry(10, 4), wm, 3.2, 2, 0, false); sd2.rotation.y = -Math.PI / 2; s.add(sd2);
  return { bk }; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });
// 0. Рулетка
S(0, 6.1, () => buildRoulette({ cast: CAST, winner: 'caligula', pool: ['ivan', 'stalin', 'napoleon', 'dracula', 'nero'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Рим сверху: храм, крыши, подъём камеры
S(6.1, 8.09, () => { const { s, cam } = base({ fog: ['#e8dcc8', 40, 140] }); DAY(s);
  const gnd = mesh(new THREE.PlaneGeometry(300, 300), M('#ffffff', { map: stoneTex(60, 60), roughness: .8 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const t = temple(); t.position.set(0, 0, -10); s.add(t);
  for (let i = 0; i < 40; i++) { const a = hash(i) * Math.PI * 2, r = 18 + hash(i + 1) * 45; const b = insula({ w: 7 + hash(i + 2) * 4, d: 7, fl: 3 + Math.floor(hash(i + 3) * 2), i }); b.position.set(Math.cos(a) * r, 0, -10 + Math.sin(a) * r); b.rotation.y = hash(i + 4) * 6; s.add(b); }
  fog(s, '#f4ead8', 14, 90, 3, .1);
  return { s, cam, u(lt) { const k = eio(lt / 2); cam.position.set(-10 + k * 6, 4 + k * 10, 26 - k * 6); cam.lookAt(0, 5, -10); } }; }, 'rome');

// 2. Улица бедного квартала: люди, амфоры, бельё
S(8.09, 11.99, () => { const { s, cam } = base({ fog: ['#e4d6c0', 25, 80] }); DAY(s); street(s, { n: 6 });
  for (let i = 0; i < 7; i++) { const a = amphora(['#b8683e', '#a85a34', '#c87a4a'][i % 3]); a.position.set(-4.4 + (i % 2) * .4, .2, 4 - i * 1.3); a.scale.setScalar(1.1); s.add(a); }
  const ppl = crowd(s, 8, { w: 6, d: 22, z: 2 });
  return { s, cam, u(lt) { cam.position.set(1.6 - lt * .2, 1.5 + lt * .08, 8 - lt * 1.1); cam.lookAt(-.5, 2.2, -12);
    ppl.forEach((p, i) => { p.live(lt, i % 3 === 0 ? .5 : 0, i); p.root.position.z += (p.root.rotation.y ? .016 : -.016); walk(p, lt, 7, i); }); } }; }, 'street');

// 3. Пекарня: ты месишь тесто у печи
S(11.99, 15.92, () => { const { s, cam } = base({ env: .25, fov: 40 }); s.background = new THREE.Color('#120806'); room(s, { col: [150, 92, 60] });
  const ov = oven(); ov.position.set(-1.2, 0, -1.4); s.add(ov); const tb = table(1.8, .9, .9, '#6a4a2e'); tb.position.set(.6, 0, .2); s.add(tb);
  const dough = mesh(new THREE.SphereGeometry(.22, 20, 14), M('#efe0c0', { roughness: .9 }), .6, .98, .3); dough.scale.y = .45; s.add(dough);
  const br = bread(8); br.position.set(1.2, .95, .05); br.scale.setScalar(.7); s.add(br);
  const y = you(); y.root.position.set(.6, 0, -.55); s.add(y.root); y.armsFront(-1.0, -.7);
  s.add(new THREE.HemisphereLight('#ffb070', '#200a04', .5)); const L = new THREE.PointLight('#ffd0a0', 1.6, 8, 1.5); L.position.set(2, 2.4, 2); s.add(L);
  return { s, cam, u(lt) { y.live(lt, 0, 1); y.setFace({ lidAdd: .15 }); const k = Math.sin(lt * 6); y.arms.forEach((a, i) => { a.sh.rotation.x = -1.05 + k * .18; a.el.rotation.x = -.7 - k * .15; }); dough.scale.set(1 + k * .08, .45 - k * .05, 1 + k * .08);
    ov.userData.light.intensity = 5 + Math.sin(lt * 17) * .8 + Math.sin(lt * 7) * .6; cam.position.set(2.2 - lt * .25, 1.7, 2.6 - lt * .2); cam.lookAt(.3, 1.2, -.4); } }; }, 'bakery');

// 4. Лоток с хлебом у Форума
S(15.92, 17.74, () => { const { s, cam } = base({ fog: ['#e4d6c0', 25, 90] }); DAY(s); street(s, { n: 3, temple: false });
  const t = temple(); t.position.set(-2, 0, -26); s.add(t);
  const st = table(2, .9, .9, '#7a5638'); st.position.set(-2.2, 0, 1.2); s.add(st); const br = bread(8); br.position.set(-2.2, .95, 1.2); br.scale.setScalar(.8); s.add(br);
  const aw = mesh(new THREE.BoxGeometry(2.6, .05, 1.6), M('#b83a2a', { roughness: .9 }), -2.2, 2.4, 1.2); aw.rotation.x = .15; s.add(aw);
  for (const x of [-1, 1]) s.add(mesh(new THREE.CylinderGeometry(.04, .04, 2.4, 8), M('#5a3a1e'), -2.2 + x * 1.2, 1.2, 1.9));
  const y = you(); y.root.position.set(-2.2, 0, .35); s.add(y.root); y.arms[1].sh.rotation.set(-1.1, 0, .2); y.arms[1].el.rotation.x = -.5;
  const ppl = crowd(s, 5, { w: 4, d: 10, z: -2, seed: 3 });
  return { s, cam, u(lt) { y.live(lt, .6, 1); y.setFace({ smile: .3 }); ppl.forEach((p, i) => { p.live(lt, 0, i); p.root.position.z += (p.root.rotation.y ? .02 : -.02); walk(p, lt, 7, i); });
    cam.position.set(1.5 + lt * .3, 1.6, 5 - lt * .4); cam.lookAt(-2, 1.5, .5); } }; }, 'forum');

// 5. Калигула на ступенях дворца, преторианцы по бокам
S(17.74, 19.32, () => { const { s, cam } = base({ fog: ['#c8bca8', 40, 120], env: .3 }); DAY(s);
  const t = temple({ n: 6 }); t.position.set(0, 0, -1.5); s.add(t);
  const cg = caligula(); cg.root.position.set(0, 2, -.3); s.add(cg.root); cg.root.scale.setScalar(1.1);
  const gs = [praetor(0), praetor(1)]; gs.forEach((g, i) => { g.root.position.set(i ? 1.6 : -1.6, 2, -.2); s.add(g.root); g.arms[1].sh.rotation.x = -.3; });
  return { s, cam, u(lt) { cg.live(lt, 0, 2); cg.setFace({ smile: .5 }); gs.forEach((g, i) => g.live(lt, 0, i + 5)); const k = eio(lt / 1.6);
    cam.position.set(.3, lerp(2.6, 3.2, k), lerp(5.5, 3.4, k)); cam.lookAt(0, 3.6, -.3); } }; }, 'emperor');

// 6. Конь в мраморном стойле, ясли из слоновой кости
S(19.32, 23.55, () => { const { s, cam } = base({ env: .5, fov: 40 }); s.background = new THREE.Color('#1a120a');
  const mm = M('#b8b0a4', { map: marbleTex(3, 2), roughness: .35, metalness: .05 });
  const fl = mesh(new THREE.PlaneGeometry(14, 14), M('#a8a094', { map: marbleTex(4, 4, '#d8d0c4'), roughness: .25, metalness: .1 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  s.add(mesh(new THREE.BoxGeometry(8, 4, .4), mm, 0, 2, -2.4)); for (const x of [-2.2, 2.2]) s.add(mesh(new THREE.BoxGeometry(.3, 2.2, 3), mm, x, 1.1, -1));
  for (const x of [-3.2, 3.2]) { const c = column(4.2, .3); c.position.set(x, 0, -2); s.add(c); }
  const mg = mesh(new THREE.BoxGeometry(1.4, .5, .6), M('#f4ecd8', { roughness: .3 }), .55, .9, .55); mg.rotation.y = 1.04 + Math.PI / 2; s.add(mg); // ясли из слоновой кости
  { const gr = mesh(new THREE.BoxGeometry(1.5, .08, .7), M('#c9a032', { metalness: .9, roughness: .25 }), .55, 1.18, .55); gr.rotation.y = 1.04 + Math.PI / 2; s.add(gr); }
  const h = horse('#a89c8c', { opr: false }); h.position.set(-1.3, 0, -.4); h.rotation.y = 1.04; s.add(h);
  const bl = mesh(new THREE.BoxGeometry(1, .04, 1.5), M('#5a1048', { roughness: .8 }), -1.3, 1.82, -.4); bl.rotation.y = 1.04; s.add(bl); // пурпурная попона
  for (let i = 0; i < 3; i++) { const g = glow('#ffc060', 2, .55); g.position.set(-2 + i * 2, 3.4, -2.1); s.add(g); }
  const L = new THREE.SpotLight('#ffd8a0', 9, 14, .6, .6, 1.4); L.position.set(1.5, 5.5, 3); L.target.position.set(0, 1, -1); L.castShadow = true; s.add(L, L.target); s.add(new THREE.HemisphereLight('#ffe0b0', '#3a2a14', .35));
  return { s, cam, u(lt) { if (h.userData.head) h.userData.head.rotation.x = Math.sin(lt * 1.5) * .15; const k = eio(lt / 4.2); cam.position.set(lerp(-3.4, -1.2, k), lerp(1.5, 2.0, k), lerp(3.6, 4.6, k)); cam.lookAt(-.4, 1.3, -.2); } }; }, 'horse');

// 7. Сенаторы бегут за колесницей
S(23.55, 26.74, () => { const { s, cam } = base({ fog: ['#e4d6c0', 18, 70] }); DAY(s); street(s, { n: 6 });
  const ch = chariot(); ch.position.set(0, 0, -2); ch.rotation.y = Math.PI; s.add(ch); const hs = [horse('#1a1412', { opr: false }), horse('#cfc4b4', { opr: false })]; hs.forEach((h, i) => { h.position.set(i ? .7 : -.7, 0, -5); h.rotation.y = Math.PI; s.add(h); });
  const cg = caligula(); cg.root.position.set(0, .6, -1.8); cg.root.rotation.y = Math.PI * .85; s.add(cg.root);
  const sn = [0, 1, 2, 3].map(i => { const p = senator(i); p.root.position.set((i % 2 ? .8 : -.8), 0, 1.6 + i * 1.3); p.root.rotation.y = Math.PI; s.add(p.root); return p; });
  const grp = [ch, ...hs, cg.root, ...sn.map(p => p.root)]; const z0 = grp.map(o => o.position.z);
  return { s, cam, u(lt) { const dz = -lt * 3.2; grp.forEach((o, i) => o.position.z = z0[i] + dz); hs.forEach((h, i) => h.userData.walk && h.userData.walk(lt * 2.2 + i)); ch.userData.wheels.forEach(w => w.rotation.x = -lt * 6);
    cg.live(lt, 0, 3); cg.setFace({ smile: .6 }); sn.forEach((p, i) => { p.live(lt, .3, i); walk(p, lt, 11, i, .7); p.root.position.y = Math.abs(Math.sin(lt * 11 + i)) * .06; p.setFace({ browUp: .6 }); });
    cam.position.set(3.4, 1.6 + Math.sin(lt * 11) * .03, 10.5 + dz); cam.lookAt(-.3, 1.2, dz + 1); } }; }, 'chariot');

// пир: общая сцена
function feast(s) { s.background = new THREE.Color('#0e0604'); room(s, { col: [120, 30, 26] });
  for (const x of [-2.4, 2.4]) { const c = column(4, .25); c.position.set(x, 0, -2.2); s.add(c); }
  const tb = table(2.4, 1, .55, '#3a2210'); tb.position.set(0, 0, .2); s.add(tb);
  for (let i = 0; i < 4; i++) { const gr = grapes(); gr.position.set(-.8 + i * .5, .7, .2 + (i % 2) * .2); s.add(gr); }
  const gob = []; for (let i = 0; i < 3; i++) { const g = mesh(new THREE.CylinderGeometry(.06, .03, .18, 12), M('#c9a032', { metalness: .9, roughness: .2 }), -.6 + i * .6, .67, -.05); s.add(g); gob.push(g); }
  const cc = couch('#8a1a2a'); cc.position.set(0, 0, -1.4); s.add(cc);
  const br = [brazier(), brazier()]; br[0].position.set(-2.2, 0, .8); br[1].position.set(2.2, 0, .8); br.forEach(b => s.add(b));
  s.add(new THREE.HemisphereLight('#ff9a60', '#100404', .3));
  const cg = caligula(); cg.root.position.set(0, 0, -.55); s.add(cg.root);
  const cs = [senator(1), senator(2)]; cs.forEach((p, i) => { p.root.position.set(i ? 1.6 : -1.6, 0, .9); p.root.rotation.y = i ? -2.3 : 2.3; s.add(p.root); p.sit(.5); });
  const cc2 = [couch('#5a3a4a'), couch('#5a3a4a')]; cc2.forEach((c, i) => { c.position.set(i ? 1.75 : -1.75, 0, 1.0); c.rotation.y = i ? -2.3 + Math.PI / 2 : 2.3 - Math.PI / 2; c.scale.set(.6, .9, 1); s.add(c); });
  return { cg, cs, br }; }
// 8. Пир: Калигула расхохотался
S(26.74, 29.23, () => { const { s, cam } = base({ env: .2, fov: 40 }); const F = feast(s);
  return { s, cam, u(lt) { F.br.forEach((b, i) => b.userData.L.intensity = 2 + Math.sin(lt * 15 + i * 3) * .4); F.cs.forEach((p, i) => { p.live(lt, 0, i); p.pose.yaw = i ? .5 : -.5; });
    if (lt > .9) laugh(F.cg, lt, clamp((lt - .9) / .2)); else F.cg.live(lt, 0, 2); F.cg.arms[1].sh.rotation.x = -.8; F.cg.arms[1].el.rotation.x = -.8;
    cam.position.set(.4 + lt * .1, 1.6, 3.6 - lt * .35); cam.lookAt(0, 1.4, -.5); } }; }, 'feast');
// 9. Консулы спрашивают
S(29.23, 31.97, () => { const { s, cam } = base({ env: .2, fov: 38 }); const F = feast(s);
  return { s, cam, u(lt) { F.br.forEach((b, i) => b.userData.L.intensity = 2 + Math.sin(lt * 15 + i * 3) * .4); F.cg.live(lt, 0, 2); F.cg.setFace({ smile: .45 });
    F.cs.forEach((p, i) => { p.live(lt, i === 0 && lt < 1.6 ? .7 : 0, i); p.pose.yaw = i ? .4 : -.4; p.setFace({ browUp: .5, smile: -.1 }); });
    cam.position.set(-2.4 + lt * .2, 1.4, 2.6); cam.lookAt(-.8, 1.0, .4); } }; }, 'feast');
// 10. Крупно Калигула: «одного моего кивка…»
S(31.97, 35.9, () => { const { s, cam } = base({ env: .15, fov: 34 }); const F = feast(s); const R = new THREE.PointLight('#ff2020', 1.6, 5, 1.5); R.position.set(.8, 1.8, .5); s.add(R);
  return { s, cam, u(lt) { F.br.forEach((b, i) => b.userData.L.intensity = 2.2 + Math.sin(lt * 15 + i * 3) * .5); F.cs.forEach((p, i) => p.live(lt, 0, i));
    F.cg.live(lt, lt > .2 && lt < 3.6 ? .45 : 0, 2); F.cg.setFace({ smile: .5, lidAdd: .15 }); if (lt > 2.3 && lt < 2.7) F.cg.head.rotation.x += Math.sin((lt - 2.3) / .4 * Math.PI) * .25;
    const k = eio(lt / 3.9); cam.position.set(.15, 1.55, lerp(1.9, 1.25, k)); cam.lookAt(0, 1.5, -.55); } }; }, 'nod');

// 11. Траур по Друзилле: тёмный храм, чёрные ткани, Калигула склонил голову
S(35.9, 38.9, () => { const { s, cam } = base({ env: .12, fov: 40 }); s.background = new THREE.Color('#06050a');
  const fl = mesh(new THREE.PlaneGeometry(20, 20), M('#ffffff', { map: marbleTex(4, 4, '#8a8478'), roughness: .3, metalness: .1 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  for (let i = 0; i < 6; i++) { const c = column(6, .35); c.position.set(-5 + i * 2, 0, -3); s.add(c); const dr = mesh(new THREE.PlaneGeometry(1.2, 3.2), M('#0a0a0e', { roughness: 1, side: THREE.DoubleSide }), -5 + i * 2, 4, -2.55, false); s.add(dr); }
  const br = [brazier(), brazier()]; br[0].position.set(-1.8, 0, -.8); br[1].position.set(1.8, 0, -.8); br.forEach(b => s.add(b));
  const cg = caligula(); cg.root.position.set(0, 0, -.6); s.add(cg.root); cg.pose.pitch = .35; cg.pose.sway = .2;
  const gs = [praetor(0), praetor(2)]; gs.forEach((g, i) => { g.root.position.set(i ? 3 : -3, 0, -1.6); s.add(g.root); });
  s.add(new THREE.HemisphereLight('#4a4a6a', '#000', .3));
  return { s, cam, u(lt) { br.forEach((b, i) => b.userData.L.intensity = 2.6 + Math.sin(lt * 14 + i * 2) * .6); cg.live(lt, 0, 1); cg.setFace({ smile: -.4, lidAdd: .25, brow: -.3 }); gs.forEach((g, i) => g.live(lt, 0, i + 3));
    const k = eio(lt / 3); cam.position.set(lerp(-1.4, 1, k), 1.6, lerp(5, 3.6, k)); cam.lookAt(0, 1.6, -.6); } }; }, 'drusilla');

// 12. Траурный Рим: пустая улица в сумерках, чёрные ткани, патруль
S(38.9, 42.45, () => { const { s, cam } = base({ fog: ['#2a2234', 12, 55], env: .25 }); DUSK(s); const ins = street(s, { n: 6, lit: true });
  for (let i = 0; i < 6; i++) { const dr = mesh(new THREE.PlaneGeometry(1.4, 3), M('#0a0a0e', { roughness: 1, side: THREE.DoubleSide }), (i % 2 ? 1 : -1) * 4.45, 5, 4 - i * 6, false); dr.rotation.y = (i % 2 ? -1 : 1) * Math.PI / 2; s.add(dr); }
  const gs = [praetor(0), praetor(1), praetor(2)]; gs.forEach((g, i) => { g.root.position.set(-1 + i, 0, -10 - i * .6); s.add(g.root); });
  const ppl = crowd(s, 3, { w: 8, d: 6, z: 2, seed: 7 }); ppl.forEach(p => { p.pose.pitch = .4; });
  return { s, cam, u(lt) { gs.forEach((g, i) => { g.live(lt, 0, i); g.root.position.z = -10 - i * .6 + lt * 1.4; walk(g, lt, 6, i * 1.3, .4); }); ppl.forEach((p, i) => p.live(lt, 0, i));
    cam.position.set(-1.8 + lt * .2, 1.2, 7 - lt * .5); cam.lookAt(0, 1.8, -10); } }; }, 'mourn');

// 13. Пустые бани (пар над водой)
S(42.45, 44.69, () => { const { s, cam } = base({ env: .25, fov: 40, fog: ['#22262c', 8, 30] }); s.background = new THREE.Color('#14161a');
  const fl = mesh(new THREE.PlaneGeometry(20, 20), M('#8a8478', { map: marbleTex(5, 5, '#c8c0b2'), roughness: .4 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  const wat = mesh(new THREE.PlaneGeometry(6, 4), M('#2a5a6a', { roughness: .05, metalness: .5, transparent: true, opacity: .9 }), 0, .02, -1, false); wat.rotation.x = -Math.PI / 2; s.add(wat);
  for (let i = 0; i < 5; i++) { const c = column(5, .3); c.position.set(-4 + i * 2, 0, -3.5); s.add(c); }
  fog(s, '#8a949e', 10, 8, .3, .12); const L = new THREE.DirectionalLight('#c8d4e8', .8); L.position.set(-3, 8, 4); s.add(L); s.add(new THREE.HemisphereLight('#6a7a8a', '#101214', .3));
  // перевёрнутый стул, брошенное полотенце
  const tw = mesh(new THREE.BoxGeometry(.8, .03, .4), M('#e8e0cc'), 2.4, .02, .4); tw.rotation.y = .4; s.add(tw);
  return { s, cam, u(lt) { const k = eio(lt / 2.2); cam.position.set(lerp(-3, -1, k), 1.6, 4.5); cam.lookAt(.5, .8, -2); } }; }, 'ban');

// 14. Шлем преторианца поворачивается («и смеяться»)
S(44.69, 45.67, () => { const { s, cam } = base({ fog: ['#2a2234', 6, 30], env: .25, fov: 32 }); DUSK(s); street(s, { n: 3, lit: true, temple: false });
  const g = praetor(1); g.root.position.set(0, 0, 0); s.add(g.root);
  return { s, cam, u(lt) { g.live(lt, 0, 1); g.pose.yaw = lerp(-1.2, 0, eo(lt / .5)); g.pose.sway = 0; cam.position.set(.1, 1.55, 1.7 - lt * .2); cam.lookAt(0, 1.5, 0); } }; }, 'ban');

// 15. Правило: ты на улице, мимо проходят преторианцы
S(45.67, 49.41, () => { const { s, cam } = base({ fog: ['#2a2234', 10, 50], env: .25 }); DUSK(s); street(s, { n: 5, lit: true });
  const y = you(); y.root.position.set(-3.6, .2, .5); y.root.rotation.y = .9; s.add(y.root); y.pose.pitch = .3;
  const gs = [praetor(0), praetor(2)]; gs.forEach((g, i) => { g.root.position.set(-.3 + i * .9, 0, -9); s.add(g.root); });
  return { s, cam, u(lt) { y.live(lt, 0, 1); y.setFace({ smile: -.3, lidAdd: .1, look: [.3, .4] }); gs.forEach((g, i) => { g.live(lt, 0, i); g.root.position.z = -9 + lt * 1.8; walk(g, lt, 6, i, .4); });
    cam.position.set(-1.4 + lt * .1, 1.5, 3.4 - lt * .3); cam.lookAt(-3.3, 1.4, .2); } }; }, 'rule');

// гончарная лавка
function pottery(s) { const { bk } = room(s, { col: [176, 120, 76] });
  for (let r = 0; r < 3; r++) { const sh = mesh(new THREE.BoxGeometry(4, .06, .5), M('#6a4a2e'), 0, .9 + r * .7, -2.2); s.add(sh); for (let i = 0; i < 8; i++) { const p = pot(.3 + hash(i + r * 9) * .2, ['#b86a3e', '#a85a34', '#c8885a', '#9a4a2a'][(i + r) % 4], i + r * 9); p.position.set(-1.7 + i * .48, .93 + r * .7, -2.2); s.add(p); } }
  const wh = mesh(new THREE.CylinderGeometry(.35, .35, .08, 24), M('#5a3a22'), .4, .6, -.2); s.add(wh); s.add(mesh(new THREE.CylinderGeometry(.06, .06, .6, 8), M('#3a2414'), .4, .3, -.2));
  const clay = pot(.3, '#a86a4a', 4); clay.position.set(.4, .64, -.2); s.add(clay);
  const door = mesh(new THREE.PlaneGeometry(1.6, 2.4), M('#fff4d8', { emissive: '#fff0c8', emissiveIntensity: .8 }), -2.98, 1.2, .8, false); door.rotation.y = Math.PI / 2; s.add(door);
  const sun = new THREE.SpotLight('#ffe8c0', 14, 10, .6, .6, 1.2); sun.position.set(-3.5, 2.4, .8); sun.target.position.set(.5, .5, -.4); sun.castShadow = true; s.add(sun, sun.target);
  s.add(new THREE.HemisphereLight('#ffd8b0', '#2a1a10', .55)); const lu = lucius(); lu.root.position.set(.4, 0, -.85); s.add(lu.root); lu.sit(.45); lu.armsFront(-.9, -.8);
  return { lu, wh, clay }; }
// 16. Гончар Луций за кругом
S(49.41, 52.24, () => { const { s, cam } = base({ env: .3, fov: 40 }); s.background = new THREE.Color('#120a06'); const P = pottery(s);
  return { s, cam, u(lt) { P.lu.live(lt, 0, 1); P.wh.rotation.y = lt * 8; P.clay.rotation.y = lt * 8; P.clay.scale.y = 1 + Math.sin(lt * 2) * .05; cam.position.set(2.2 - lt * .3, 1.4, 2.4 - lt * .2); cam.lookAt(.3, .9, -.5); } }; }, 'pottery');
// 17. Вбегает мальчишка с новостью
S(52.24, 54.89, () => { const { s, cam } = base({ env: .3, fov: 40 }); s.background = new THREE.Color('#120a06'); const P = pottery(s);
  const b = boy(); b.root.position.set(-2.6, 0, .8); b.root.rotation.y = Math.PI / 2; s.add(b.root);
  return { s, cam, u(lt) { const k = eo(lt / .9); b.root.position.x = lerp(-2.6, -.8, k); b.live(lt, lt > .9 ? .7 : 0, 3); walk(b, lt, 12, 0, .7 * (1 - k)); b.arms[1].sh.rotation.z = lt > .9 ? 2.2 + Math.sin(lt * 9) * .3 : 0; b.root.rotation.y = lerp(Math.PI / 2, .9, k);
    P.lu.live(lt, 0, 1); P.lu.pose.yaw = lerp(0, -.9, eo((lt - .6) / .6)); P.wh.rotation.y = lt * 8 * (1 - k); cam.position.set(.6, 1.3, 3.2); cam.lookAt(-.6, 1, -.2); } }; }, 'pottery');
// 18. Луций улыбается — крупно
S(54.89, 57.14, () => { const { s, cam } = base({ env: .3, fov: 32 }); s.background = new THREE.Color('#120a06'); const P = pottery(s);
  return { s, cam, u(lt) { P.lu.live(lt, 0, 1); P.lu.pose.yaw = -.25; P.lu.setFace({ smile: lerp(0, .7, eo(lt / .4)), lidAdd: .1, browUp: .3 }); cam.position.set(-.1, 1.4, .85 - lt * .08); cam.lookAt(.35, 1.38, -.8); } }; }, 'smile');
// 19. Преторианец за дверью поворачивает голову
S(57.14, 58.88, () => { const { s, cam } = base({ fog: ['#e4d6c0', 20, 60] }); DAY(s); street(s, { n: 3, temple: false });
  const g = praetor(0); g.root.position.set(-1, 0, 0); g.root.rotation.y = Math.PI / 2; s.add(g.root);
  return { s, cam, u(lt) { g.live(lt, 0, 2); g.root.position.x = -1 + lt * .6; walk(g, lt, 5, 0, .35 * clamp(1 - lt)); g.pose.sway = 0; g.pose.yaw = lerp(0, 1.25, eio((lt - .5) / .8));
    cam.position.set(1.4, 1.5, 2.6 - lt * .3); cam.lookAt(0, 1.6, 0); } }; }, 'guard');
// 20. Вечер: лавка заколочена, разбитые горшки
S(58.88, 63.53, () => { const { s, cam } = base({ fog: ['#2a2234', 10, 45], env: .2 }); DUSK(s); const ins = street(s, { n: 4, lit: true });
  const b = ins[1]; const bd = boards(1.9, 2.3); bd.position.set(6.8 - .25, 0, b.position.z + b.userData.shops[0]); bd.rotation.y = -Math.PI / 2; s.add(bd);
  for (let i = 0; i < 7; i++) { const sh = mesh(new THREE.TetrahedronGeometry(.12 + hash(i) * .1), M('#a85a34', { roughness: .7 }), 4.3 + hash(i + 1) * .8, .25, b.position.z + b.userData.shops[0] + (hash(i + 2) - .5) * 1.6); sh.rotation.set(hash(i) * 3, hash(i + 4) * 3, 0); s.add(sh); }
  const pz = b.position.z + b.userData.shops[0];
  return { s, cam, u(lt) { const k = eio(lt / 4.6); cam.position.set(lerp(1.5, 3.2, k), 1.5, pz + lerp(5, 2.6, k)); cam.lookAt(6.3, 1.2, pz); } }; }, 'boarded');

// ночная комната: ужин при одной лампе
function nightRoom(s) { s.background = new THREE.Color('#030202'); room(s, { col: [120, 80, 56] });
  const tb = table(1.6, .9, .55, '#4a2e1a'); tb.position.set(0, 0, 0); s.add(tb); const br = bread(3); br.position.set(-.3, .6, .1); br.scale.setScalar(.6); s.add(br);
  for (let i = 0; i < 3; i++) { const b = mesh(new THREE.CylinderGeometry(.12, .08, .08, 14), M('#a86a3e'), -.5 + i * .5, .6, -.2); s.add(b); }
  const lp = lamp(); lp.position.set(.15, .58, .05); s.add(lp); s.add(new THREE.HemisphereLight('#3a2a40', '#000', .12));
  const door = mesh(new THREE.BoxGeometry(1.2, 2.2, .1), M('#ffffff', { map: plankTex(1, 1, [80, 56, 36]), roughness: .9 }), 1.6, 1.1, -2.44); s.add(door);
  const y = you(), m = mother(), si = sister(); y.root.position.set(0, 0, .85); y.root.rotation.y = Math.PI; m.root.position.set(-.75, 0, -.55); m.root.rotation.y = .5; si.root.position.set(.7, 0, -.5); si.root.rotation.y = -.5;
  [y, m, si].forEach(p => s.add(p.root)); y.sit(.42); m.sit(.42); si.sit(.42);
  return { y, m, si, lp, door }; }
// 21. Тайный ужин
S(63.53, 67.56, () => { const { s, cam } = base({ env: .05, fov: 40 }); const R = nightRoom(s);
  return { s, cam, u(lt) { R.lp.userData.L.intensity = 3.5 + Math.sin(lt * 13) * .4 + Math.sin(lt * 5) * .3; R.y.live(lt, 0, 1); R.m.live(lt, lt > 1.5 && lt < 3 ? .4 : 0, 2); R.si.live(lt, 0, 3);
    R.m.setFace({ look: [.4, .2] }); const k = eio(lt / 4); cam.position.set(lerp(2.4, 1.7, k), 1.45, lerp(2.2, 1.6, k)); cam.lookAt(-.1, .85, -.1); } }; }, 'dinner');
// 22. Сестрёнка корчит рожицу
S(67.56, 69.23, () => { const { s, cam } = base({ env: .05, fov: 32 }); const R = nightRoom(s);
  return { s, cam, u(lt) { R.lp.userData.L.intensity = 3.5 + Math.sin(lt * 13) * .4; R.si.live(lt, 0, 3); const k = eo((lt - .3) / .3);
    R.si.setFace({ mouth: .5 * k, smile: .6, lidAdd: -.1 * k, look: [Math.sin(lt * 9) * .8 * k, -.3 * k], browUp: k }); R.si.head.rotation.z = Math.sin(lt * 7) * .2 * k; R.si.arms.forEach((a, i) => { a.sh.rotation.set(-1.5 * k, 0, (i ? 1 : -1) * .5 * k); a.el.rotation.x = -1.3 * k; });
    cam.position.set(.2, .9, .55); cam.lookAt(.7, .8, -.5); } }; }, 'dinner');
// 23. Ты смеёшься
S(69.23, 72.32, () => { const { s, cam } = base({ env: .05, fov: 34 }); const R = nightRoom(s);
  return { s, cam, u(lt, rt) { R.lp.userData.L.intensity = 3.5 + Math.sin(lt * 13) * .4; R.m.live(lt, 0, 2); R.si.live(lt, 0, 3);
    if (rt < 70.61) { R.y.live(lt, 0, 1); R.y.setFace({ mouth: 0, smile: .25, lidAdd: .1 }); R.y.head.rotation.x = Math.sin(lt * 20) * .02; } else laugh(R.y, lt);
    if (rt > 71.3) R.m.setFace({ browUp: 1, lidAdd: -.2, smile: -.5 });
    const sh = rt > 70.61 ? Math.sin(lt * 40) * .015 : 0; cam.position.set(-.3 + sh, 1.35, -.35); cam.lookAt(0, 1.28, .85); } }; }, 'laugh');
// 24. Лампа гаснет
S(72.32, 73.55, () => { const { s, cam } = base({ env: .05, fov: 34 }); const R = nightRoom(s);
  return { s, cam, u(lt) { const k = clamp(1 - lt / .25); R.lp.userData.set(k); [R.y, R.m, R.si].forEach((p, i) => { p.live(lt, 0, i); p.setFace({ browUp: 1, smile: -.4 }); }); cam.position.set(.6, .9, .9); cam.lookAt(.15, .62, .05); } }; }, 'dark');
// 25. Улица ночью: шаги замирают у двери
S(73.55, 76.78, () => { const { s, cam } = base({ fog: ['#0a0e1a', 6, 34], env: .08 }); NIGHT(s); street(s, { n: 4, wet: true, temple: false });
  const tor = glow('#ff8a3a', 1.4, .9); s.add(tor); const TL = new THREE.PointLight('#ff8a3a', 4, 8, 1.5); s.add(TL);
  const g = praetor(2); g.root.position.set(-1, 0, -8); s.add(g.root);
  const door = mesh(new THREE.BoxGeometry(1.2, 2.2, .1), M('#ffffff', { map: plankTex(1, 1, [80, 56, 36]), roughness: .9 }), -4.45, 1.3, 0); door.rotation.y = Math.PI / 2; s.add(door);
  return { s, cam, u(lt) { const k = eo(lt / 2); g.root.position.z = lerp(-8, -.2, k); g.root.position.x = lerp(-1, -3.3, k); g.live(lt, 0, 2); walk(g, lt, 6, 0, .4 * (1 - k)); g.root.rotation.y = lerp(0, -Math.PI / 2, eo((lt - 1.8) / .6)); g.pose.sway = 0;
    tor.position.set(g.root.position.x + .35, 1.5, g.root.position.z + .2); TL.position.copy(tor.position); TL.intensity = 4 + Math.sin(lt * 15) * .6;
    cam.position.set(-.6, .35, 3.2); cam.lookAt(-3, 1.2, -1); } }; }, 'steps');
// 26. Стук рукоятью: дверь изнутри трясётся
S(76.78, 78.51, () => { const { s, cam } = base({ env: .03, fov: 40 }); s.background = new THREE.Color('#020203'); room(s, { col: [80, 56, 40] });
  const door = mesh(new THREE.BoxGeometry(1.2, 2.2, .1), M('#ffffff', { map: plankTex(1, 1, [70, 50, 32]), roughness: .9 }), 0, 1.1, -2.44); s.add(door);
  const crack = mesh(new THREE.PlaneGeometry(1.2, .03), E('#ff9a4a', 2.5), 0, .02, -2.38, false); s.add(crack); const CL = new THREE.PointLight('#ff8a3a', 1.5, 3, 1.5); CL.position.set(0, .1, -2.2); s.add(CL);
  s.add(new THREE.HemisphereLight('#2a3048', '#000', .15));
  return { s, cam, u(lt, rt) { let sh = 0; for (const kt of [76.95, 77.52]) { const d = rt - kt; if (d > 0 && d < .25) sh += Math.sin(d * 80) * (1 - d / .25); } door.position.z = -2.44 + sh * .03; cam.position.set(sh * .04, 1.3 + sh * .03, 1.2); cam.lookAt(0, 1.1, -2.4); } }; }, 'knock');
// 27. Щель двери: глаз преторианца в свете факела → обрыв
S(78.51, 80.4, () => { const { s, cam } = base({ env: .05, fov: 30 }); s.background = new THREE.Color('#000');
  const g = praetor(2); g.root.position.set(0, 0, -.6); s.add(g.root); const L = new THREE.PointLight('#ff8a3a', 4, 4, 1.5); L.position.set(.4, 1.4, .2); s.add(L);
  for (const x of [-.55, .55]) { const pl = mesh(new THREE.BoxGeometry(1, 2.6, .05), M('#ffffff', { map: plankTex(1, 1, [40, 28, 18]), roughness: 1 }), x * 1.1, 1.3, .6); s.add(pl); }
  return { s, cam, u(lt) { g.live(lt, lt > .1 && lt < 1.2 ? .4 : 0, 2); g.pose.sway = 0; g.setFace({ look: [0, 0], lidAdd: .1 }); L.intensity = 4 + Math.sin(lt * 15) * .7; cam.position.set(.05, 1.5, 1.6 - lt * .25); cam.lookAt(0, 1.5, -.6); } }; }, 'final');
