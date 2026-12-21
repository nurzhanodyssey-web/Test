// 3D-рулетка по референсу HORRORLORE: ряд матовых стеклянных колб в тёмной лаборатории с красным заревом сверху,
// общая полка с табличками имён (красная рамка), лампа-полоска и конус света, белое пятно на полу, туман, силуэты.
// buildRoulette({cast, winner, env, spin, count}) -> {s, cam, st, u(lt)}
//   st.v — скорость (для смаза), st.phase: 'spin' | 'flash' | 'reveal', st.rt — время с начала раскрытия,
//   st.blink — красное мигание перед остановкой, st.flashK — сила белой вспышки 0..1.
import * as THREE from 'three';
import { toonChar, clothTex } from './toon.js';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const hash = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const M = (color, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color, roughness: .5, metalness: 0 }, o));
function ctex(w, h, draw, rep) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; draw(cv.getContext('2d'), w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; }
let SOFT = null; const soft = () => SOFT || (SOFT = ctex(128, 128, (c) => { const g = c.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 128, 128); }));

/* ---------- персонажи для колб (общие для всех серий) ---------- */
export const CAST = {
  stalin: { name: 'СТАЛИН', make: () => toonChar({ skin: '#e8c4a0', shirtTex: clothTex('#8a8874'), collar: '#8a8874', pants: '#6a6858', shoes: '#0e0e10', hair: 'short', hairCol: '#6a6660',
    face: { eyeR: 28, lid: .5, brow: .12, browCol: '#3a3836', browThick: 1.4, mustache: '#3a332c', mouthW: 11, stubble: true, wrinkles: true } }) },
  napoleon: { name: 'НАПОЛЕОН', make: () => toonChar({ skin: '#f0d0b0', shirtTex: clothTex('#1f2e6a'), collar: '#e8e0cc', pants: '#efeae0', shoes: '#0e0e10', hat: 'bicorne', hair: 'short', hairCol: '#3a2618', belt: '#e8e0cc',
    face: { eyeR: 29, lid: .38, brow: .22, browCol: '#3a2618', mouthW: 11, smile: -.15 } }) },
  caligula: { name: 'КАЛИГУЛА', make: () => toonChar({ skin: '#f0cca8', shirtTex: clothTex('#eee6d6'), collar: '#eee6d6', robe: '#eee6d6', trim: '#6a1a4a', sleeves: 'short', hat: 'laurel', hair: 'curly', hairCol: '#6a4a2a', shoes: '#6a4a2a',
    face: { eyeR: 31, lid: .45, brow: .28, browCol: '#4a3020', mouthW: 15, smile: .45 } }) },
  nero: { name: 'НЕРОН', make: () => toonChar({ skin: '#f2cfa8', bulk: 1.25, shirtTex: clothTex('#e8dcc4'), collar: '#e8dcc4', robe: '#e8dcc4', trim: '#c9a032', sleeves: 'short', hat: 'laurel', hair: 'curly', hairCol: '#b8642a', shoes: '#6a4a2a',
    face: { eyeR: 28, lid: .4, brow: .1, browCol: '#9a4a1a', mouthW: 13, smile: .2, stubble: true } }) },
  dracula: { name: 'ДРАКУЛА', make: () => toonChar({ skin: '#ecd2bc', shirt: '#7a0e12', robe: '#7a0e12', trim: '#c9a032', buttons: '#c9a032', collar: '#c9a032', hat: 'fur', hatCol: '#7a0e12', furCol: '#2a1a14', hair: 'short', hairCol: '#0c0a08',
    face: { eyeR: 29, lid: .48, brow: .42, browCol: '#0c0a08', browThick: 1.3, mustache: '#14100c', mouthW: 11, smile: -.2 } }) },
  ivan: { name: 'ИВАН ГРОЗНЫЙ', make: () => toonChar({ skin: '#e4bf98', shirt: '#8a1a14', robe: '#8a1a14', trim: '#f0e8d8', buttons: '#c9a032', collar: '#f0e8d8', hat: 'kolpak', hatCol: '#c9a032', furCol: '#4a3424', hair: 'short', hairCol: '#2a1a12',
    beard: { col: '#3a2418', type: 'pointed' }, face: { eyeR: 30, lid: .5, brow: .38, browCol: '#2a1a10', browThick: 1.25, iris: '#140a04', mustache: '#3a2418', mouthW: 11, smile: -.2, wrinkles: true } }) },
  polpot: { name: 'ПОЛ ПОТ', make: () => toonChar({ skin: '#d8a47a', shirtTex: clothTex('#1c1c20'), collar: '#1c1c20', pants: '#1c1c20', shoes: '#0e0e10', hair: 'short', hairCol: '#3a3632', krama: '#b8161c',
    face: { eyeR: 27, lid: .42, brow: -.05, browCol: '#2a2420', mouthW: 15, smile: .45, wrinkles: true } }) },
  mao: { name: 'МАО', make: () => toonChar({ skin: '#f0c89a', shirtTex: clothTex('#7a7c80'), collar: '#7a7c80', pants: '#6a6c70', shoes: '#141210', hair: 'short', hairCol: '#141010',
    face: { eyeR: 26, lid: .45, brow: .1, browCol: '#141010', mouthW: 12, smile: .4 } }) },
  peter: { name: 'ПЁТР', make: () => toonChar({ skin: '#f0c8a0', shirtTex: clothTex('#1f4a32'), collar: '#b02020', pants: '#1f3a28', shoes: '#4a2a18', hair: 'curly', hairCol: '#3a2214', scale: 1.12,
    face: { eyeR: 30, lid: .2, brow: .2, browCol: '#3a2214', mouthW: 14, smile: .7 } }) },
  robes: { name: 'РОБЕСПЬЕР', make: () => toonChar({ skin: '#f0d8c4', shirtTex: clothTex('#4a7ab8'), collar: '#f4f0e8', pants: '#f0ece4', shoes: '#141210', hair: 'curly', hairCol: '#e8e8ec',
    face: { eyeR: 26, lid: .45, brow: .3, browCol: '#8a8a90', mouthW: 11, smile: .3 } }) },
  kylian: { name: 'КИЛИАН', make: () => toonChar({ skin: '#7a4e34', shirtTex: clothTex('#1a2850'), collar: '#1a2850', robe: '#141c34', trim: '#d8b040', buttons: '#d8b040', pants: '#f0f0f0', shoes: '#0e0e10', hair: 'short', hairCol: '#140c08',
    face: { eyeR: 30, lid: .32, brow: .18, browCol: '#140c08', mouthW: 14, smile: .45, iris: '#2a1608' } }) },
  sil: { name: '???', make: () => toonChar({ silhouette: true, hat: 'fur', hair: 'short' }) },
  sil2: { name: '???', make: () => toonChar({ silhouette: true, hat: 'fur', hair: 'short' }) },
};

/* ---------- персонажи-картинки из ChatGPT (toon/cast/*.png, фон вырезан) ---------- */
const CARDS = {};
export function preloadCast(base = './cast/', keys = ['ivan', 'stalin', 'napoleon', 'caligula', 'nero', 'dracula', 'kylian', 'mao', 'peter', 'robes', 'sil', 'sil2']) {
  return Promise.all(keys.map(k => new Promise(res => { const im = new Image(); im.onload = () => { const t = new THREE.Texture(im); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.needsUpdate = true; CARDS[k] = { t, ar: im.width / im.height }; res(); }; im.onerror = () => res(); im.src = base + k + '.png'; })));
}
function cardChar(key, h = 1.78) {
  const { t, ar } = CARDS[key]; const g = new THREE.Group(), body = new THREE.Group(); g.add(body);
  const mat = new THREE.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .45, color: '#f2eaea', side: THREE.DoubleSide });
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(h * ar, h), mat); pl.position.y = h / 2; body.add(pl);
  const sh = new THREE.Mesh(new THREE.CircleGeometry(.42, 32), new THREE.MeshBasicMaterial({ map: soft(), color: '#000', transparent: true, opacity: .5, depthWrite: false })); sh.rotation.x = -Math.PI / 2; sh.position.set(0, .01, .05); sh.scale.y = .5; g.add(sh);
  const api = { root: g, body, mat, card: true, pose: { yaw: 0, pitch: 0, sway: 1 }, setFace() {},
    live(tt, talk, seed = 0) { body.scale.set(1, 1 + Math.sin(tt * 2.2 + seed) * .008, 1); body.rotation.y = Math.sin(tt * .7 + seed) * .06 * api.pose.sway; } };
  return api;
}
const makeChar = (cast, key) => CARDS[key] ? cardChar(key) : cast[key].make();

/* ---------- матовое стекло: вертикальные разводы, светлее книзу ---------- */
let FROST = null;
const frostTex = () => FROST || (FROST = ctex(512, 512, (c, w, h) => {
  c.clearRect(0, 0, w, h);
  const b = c.createLinearGradient(0, 0, 0, h); b.addColorStop(0, 'rgba(150,165,185,.10)'); b.addColorStop(.7, 'rgba(165,180,200,.13)'); b.addColorStop(1, 'rgba(225,235,250,.5)'); c.fillStyle = b; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 220; i++) { const x = hash(i) * w, a = .02 + hash(i + 1) * .08, ww = 1 + hash(i + 2) * 8; const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, `rgba(215,228,245,${a})`); g.addColorStop(.5, `rgba(190,205,225,${a * .4})`); g.addColorStop(1, `rgba(235,242,255,${a * 1.8})`); c.fillStyle = g; c.fillRect(x, 0, ww, h); }
}, [2, 1]));

/* ---------- одна колба ---------- */
function capsule(name, ch, i, isSil) {
  const g = new THREE.Group();
  const metal = M('#24242a', { metalness: .85, roughness: .32 });
  g.add(new THREE.Mesh(new THREE.CylinderGeometry(.66, .72, .16, 48), metal).translateY(.08));
  const rim = new THREE.Mesh(new THREE.TorusGeometry(.6, .02, 8, 64), new THREE.MeshBasicMaterial({ color: '#dfe8ff' })); rim.rotation.x = Math.PI / 2; rim.position.y = .17; g.add(rim);
  const pool = new THREE.Mesh(new THREE.CircleGeometry(1.05, 48), new THREE.MeshBasicMaterial({ map: soft(), color: '#c8d6ee', transparent: true, opacity: .5, blending: THREE.AdditiveBlending, depthWrite: false })); pool.rotation.x = -Math.PI / 2; pool.position.set(0, .006, .45); g.add(pool);
  // задняя стенка стекла темнее, передняя — разводы
  const frontM = new THREE.MeshStandardMaterial({ color: '#c4d0de', map: frostTex(), transparent: true, opacity: .5, roughness: .15, metalness: .1, envMapIntensity: .8, depthWrite: false });
  const backM = new THREE.MeshStandardMaterial({ color: '#7a8698', map: frostTex(), transparent: true, roughness: .3, depthWrite: false, side: THREE.BackSide });
  const geo = new THREE.CylinderGeometry(.6, .6, 2.3, 48, 1, true);
  const tube = new THREE.Group(); g.add(tube); // стеклянная труба со стойками: при выходе победителя уезжает вверх
  const tb = new THREE.Mesh(geo, backM); tb.position.y = 1.32; tb.renderOrder = 1; tube.add(tb);
  const tf = new THREE.Mesh(geo, frontM); tf.position.y = 1.32; tf.renderOrder = 4; tube.add(tf);
  const hl = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .25, blending: THREE.AdditiveBlending, depthWrite: false });
  for (const [a, w, o] of [[-.38, .06, .32], [-.26, .02, .5], [.5, .035, .2]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, 2.2), hl.clone()); p.material.opacity = o; p.position.set(Math.sin(a) * .61, 1.32, Math.cos(a) * .61); p.rotation.y = a; p.renderOrder = 5; tube.add(p); }
  for (const a of [-1.2, 1.2, Math.PI]) { const bar = new THREE.Mesh(new THREE.BoxGeometry(.025, 2.3, .025), M('#4a4e58', { metalness: .9, roughness: .3 })); bar.position.set(Math.sin(a) * .605, 1.32, Math.cos(a) * .605); tube.add(bar); }
  // крышка, лампа-полоска, конус, пыль
  g.add(new THREE.Mesh(new THREE.CylinderGeometry(.68, .64, .22, 48), metal).translateY(2.58));
  const lampBar = new THREE.Mesh(new THREE.BoxGeometry(.46, .03, .1), new THREE.MeshBasicMaterial({ color: '#ffffff' })); lampBar.position.set(0, 2.455, .2); g.add(lampBar);
  const cone = new THREE.Mesh(new THREE.ConeGeometry(.55, 2.2, 32, 1, true), new THREE.MeshBasicMaterial({ color: '#e8eeff', transparent: true, opacity: .022, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); cone.position.set(0, 1.35, .12); cone.renderOrder = 2; g.add(cone);
  const dust = []; for (let k = 0; k < 30; k++) { const d = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft(), color: '#ffffff', transparent: true, opacity: .85, depthWrite: false, blending: THREE.AdditiveBlending })); d.scale.setScalar(.014 + hash(i * 40 + k) * .016); d.userData = { x: (hash(k + i * 7) - .5) * .95, z: (hash(k * 3 + i) - .5) * .95, o: hash(k * 5 + i) * 9, v: .05 + hash(k + 3) * .1 }; g.add(d); dust.push(d); }
  // номер камеры на стекле
  const lab = ctex(256, 48, (c, w, h) => { c.font = '600 28px Osw'; c.fillStyle = 'rgba(235,240,250,.9)'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.letterSpacing = '3px'; c.fillText('КАМЕРА ' + (101 + i), w / 2, h / 2); });
  const labM = new THREE.Mesh(new THREE.PlaneGeometry(.4, .075), new THREE.MeshBasicMaterial({ map: lab, transparent: true, depthWrite: false })); labM.position.set(0, 2.2, .615); labM.renderOrder = 6; tube.add(labM);
  // персонаж (меньше и ниже, как в референсе; силуэт — в глубине)
  ch.root.position.set(0, .17, isSil ? -.15 : 0); ch.root.scale.setScalar(ch.card ? 1 : .92); g.add(ch.root);
  // табличка на общей полке
  const tex = ctex(512, 120, (c, w, h) => { c.fillStyle = '#0a0a0d'; c.fillRect(0, 0, w, h); c.shadowColor = '#ff2020'; c.shadowBlur = 14; c.strokeStyle = '#e02424'; c.lineWidth = 5; c.strokeRect(8, 8, w - 16, h - 16); c.shadowBlur = 0; c.font = `800 ${name.length > 9 ? 46 : 56}px Mont`; c.fillStyle = '#e4e4e8'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.letterSpacing = '3px'; c.fillText(name, w / 2, h / 2 + 3); });
  const pl = new THREE.Mesh(new THREE.PlaneGeometry(1.2, .28), new THREE.MeshBasicMaterial({ map: tex })); pl.position.set(0, 3.2, .07); g.add(pl);
  return { g, ch, dust, tube, cone };
}

/* ---------- сцена ---------- */
export function buildRoulette({ cast, winner, pool, env, RW = 576, RH = 1024, spin = 3.8, count = 26 }) {
  const s = new THREE.Scene(); s.background = new THREE.Color('#040304'); s.fog = new THREE.Fog('#0e0406', 9, 24);
  if (env) { s.environment = env; s.environmentIntensity = .4; }
  const SP = 1.45, N = count, L = N * SP + 40, CX = N * SP / 2;
  pool = pool || Object.keys(cast).filter(k => k !== winner && !k.startsWith('sil'));
  if (!CARDS[winner]) console.error(`РУЛЕТКА: нет картинки toon/cast/${winner}.png — победитель должен быть нарисованным (ChatGPT-лист), не toon-фигурой`);
  // по кругу через всех персонажей пула, каждая 4-я — силуэт; после победителя ещё AFTER колб, чтобы он стоял в середине ряда
  const AFTER = 4, seq = []; let pi = 0;
  for (let i = 0; i < N - 1 + AFTER; i++) { if (i === N - 1) { seq.push(winner); continue; } seq.push(i % 4 === 2 ? (i % 8 === 2 ? 'sil' : 'sil2') : pool[pi++ % pool.length]); }
  // пол: тёмный глянец, жёлто-чёрная полоса
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(L, 20), M('#09090b', { metalness: .55, roughness: .32 })); floor.rotation.x = -Math.PI / 2; floor.position.x = CX; s.add(floor);
  const hz = ctex(256, 64, (c, w, h) => { c.fillStyle = '#0e0e0e'; c.fillRect(0, 0, w, h); c.fillStyle = '#b08a1a'; for (let x = -64; x < w + 64; x += 44) { c.beginPath(); c.moveTo(x, h); c.lineTo(x + 20, h); c.lineTo(x + 56, 0); c.lineTo(x + 36, 0); c.fill(); } }, [L / 1.2, 1]);
  const strip = new THREE.Mesh(new THREE.PlaneGeometry(L, .24), M('#ffffff', { map: hz, roughness: .7 })); strip.rotation.x = -Math.PI / 2; strip.position.set(CX, .004, 1.6); s.add(strip);
  // задняя стена с вертикальной фактурой
  const wallT = ctex(256, 512, (c, w, h) => { c.fillStyle = '#141218'; c.fillRect(0, 0, w, h); for (let k = 0; k < 140; k++) { const l = hash(k) > .5; c.fillStyle = l ? `rgba(70,60,66,${.12 + hash(k + 1) * .2})` : `rgba(0,0,0,${.2 + hash(k + 1) * .3})`; c.fillRect(hash(k + 2) * w, 0, 1 + hash(k + 3) * 4, h); } c.fillStyle = 'rgba(0,0,0,.7)'; c.fillRect(0, 0, 8, h); }, [L / 1.45, 1]);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(L, 7), M('#ffffff', { map: wallT, roughness: .75, metalness: .2 })); wall.position.set(CX, 3.2, -1.3); s.add(wall);
  // общая полка для табличек
  const shelf = new THREE.Mesh(new THREE.BoxGeometry(L, .46, .24), M('#0b0b0f', { metalness: .6, roughness: .4 })); shelf.position.set(CX, 3.2, -.07); s.add(shelf);
  const sl = new THREE.Mesh(new THREE.BoxGeometry(L, .018, .02), new THREE.MeshBasicMaterial({ color: '#ff2a2a' })); sl.position.set(CX, 2.965, .06); s.add(sl);
  // красное зарево сверху
  const redGlow = []; for (let k = -3; k < N + 3; k += 2) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft(), color: '#ff1010', transparent: true, opacity: .3, depthWrite: false, blending: THREE.AdditiveBlending })); sp.scale.set(5.5, 2.6, 1); sp.position.set(k * SP, 4.6, -1.1); s.add(sp); redGlow.push(sp); }
  const redTop = new THREE.PointLight('#ff1818', 12, 10, 1.3); s.add(redTop);
  s.add(new THREE.HemisphereLight('#3a2a34', '#000000', .5));
  const keys = [0, 1, 2, 3].map(() => { const Lt = new THREE.SpotLight('#fff2e4', 3.2, 6, .5, .7, 1.2); s.add(Lt, Lt.target); return Lt; });
  const fill = new THREE.PointLight('#c8d4ff', 1.6, 8, 1.5); s.add(fill);
  // низкий туман
  const fogS = []; for (let k = 0; k < N * 3; k++) { const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft(), color: '#b4c0d4', transparent: true, opacity: .12, depthWrite: false })); f.scale.set(2.4, .5, 1); f.position.set(-2 + k * SP / 2.6, .18 + hash(k) * .22, .7 + hash(k + 2) * .7); f.userData.o = hash(k + 9) * 6; s.add(f); fogS.push(f); }
  const caps = seq.map((key, i) => { const c = capsule(cast[key].name, makeChar(cast, key), i, key.startsWith('sil')); c.g.position.x = i * SP; s.add(c.g); return c; });
  const cam = new THREE.PerspectiveCamera(36, RW / RH, .05, 100);
  const st = { v: 0, phase: 'spin', rt: 0, blink: 0, flashK: 0 };
  const FL = .3, FD = .36; // вспышка через FL после остановки, длится FD
  const P = lt => { const u = clamp(lt / spin); let p = (N - 1) * (1 - Math.pow(1 - u, 2.4)); if (lt > spin) p = N - 1 + .05 * Math.sin((lt - spin) * 20) * Math.exp(-(lt - spin) * 7); return p; };
  const W = caps[N - 1].ch;
  return { s, cam, st, caps, u(lt) {
    const p = P(lt); st.v = Math.abs(P(lt + .02) - P(lt - .02)) / .04;
    st.phase = lt < spin + FL ? 'spin' : lt < spin + FL + FD ? 'flash' : 'reveal'; st.rt = lt - spin - FL - FD;
    st.flashK = st.phase === 'flash' ? 1 - Math.pow((lt - spin - FL) / FD, 3) : st.phase === 'reveal' ? 0 : 0;
    const x = p * SP;
    if (st.phase !== 'reveal') { cam.fov = 36; cam.position.set(x, 1.7, 7.3); cam.lookAt(x, 1.85, 0); }
    else { const k = eio(st.rt / 1.1), w = eio((st.rt - .45) / 1.3); cam.fov = 36; cam.position.set(x, lerp(1.3, 1.22, k) + w * .05, lerp(5.0, 4.4, k) + w * 1.15); cam.lookAt(x, lerp(1.25, 1.15, k), w * 1.4); }
    cam.updateProjectionMatrix();
    const ci = Math.round(p); keys.forEach((Lt, j) => { const cx = (ci - 1 + j) * SP; Lt.position.set(cx, 2.3, 1.3); Lt.target.position.set(cx, 1.0, 0); });
    redTop.position.set(x, 4.2, .6); fill.position.set(x + .9, 1.8, 3.2);
    // перед остановкой — красное мигание
    st.blink = lt > spin - .2 && lt < spin + FL ? (Math.floor(lt * 16) % 2) : 0;
    keys.forEach(Lt => { Lt.intensity = st.blink ? 1 : 3.2; Lt.color.set(st.blink ? '#ff3030' : '#fff2e4'); }); redTop.intensity = st.blink ? 30 : 12;
    caps.forEach((c, i) => { if (c.ch.card) c.ch.mat.color.set(st.blink ? '#ff8080' : '#f2eaea'); c.ch.live(lt + i * .7, 0, i); c.dust.forEach(d => { const u = d.userData; d.position.set(u.x * .9, .3 + ((lt * u.v + u.o) % 2.1), u.z * .9); }); });
    // победитель: колба уезжает вверх, он выходит из неё к зрителю
    const WC = caps[N - 1];
    if (st.phase === 'reveal') { const r = st.rt, up = eio((r - .12) / .55), walk = clamp((r - .45) / 1.3), wz = eio(walk) * 1.5, step = walk > 0 && walk < 1 ? Math.abs(Math.sin(r * 9)) : 0;
      WC.tube.position.y = up * 2.6; WC.cone.material.opacity = .022 * (1 - up);
      W.root.position.z = wz; W.root.position.y = .17 * (1 - eio(walk)) + step * .05;
      if (W.card) { const pop = 1 + .07 * Math.exp(-r * 6) * Math.sin(r * 22); W.body.scale.set(2 - pop, pop + Math.sin(lt * 2.2) * .008, 1); W.body.rotation.z = walk > 0 && walk < 1 ? Math.sin(r * 9) * .05 : 0; W.pose.sway = .4; }
      else { const a = W.arms[1], k = clamp((r - 1.2) / .3); W.legs[0].rotation.x = step ? Math.sin(r * 9) * .45 : 0; W.legs[1].rotation.x = -W.legs[0].rotation.x;
        a.sh.rotation.set(0, 0, lerp(.08, 2.6, k)); a.el.rotation.set(0, 0, lerp(0, .5, k) + Math.sin(r * 10) * .45 * k); W.pose.yaw = 0; W.pose.sway = .3; W.setFace({ smile: .35, lidAdd: .05 }); } }
    fogS.forEach(f => { f.position.x += Math.sin(lt * .8 + f.userData.o) * .002; });
    redGlow.forEach((g, k) => g.material.opacity = .26 + .07 * Math.sin(lt * 3 + k));
  } };
}
