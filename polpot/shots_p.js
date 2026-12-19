// Серия 7: Пол Пот (Камбоджа, 1975). Время планов — в секундах voice_fast.mp3.
// Движение: камера едет по ключам с плавным разгоном/торможением (ease5) и никогда не стоит; жесты — пружины spr().
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, glow, fog,
  paddy, dike, palm, bush, hut, hammock, lantern, speakerPole, leaflet, scrap, glasses, bundle, notes, shophouse, oldCar, mudTex2 } from './kit_p.js';
import { toonChar, clothTex, spr, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

/* ---------- камера ---------- */
// keys: [[t, [x,y,z], [lx,ly,lz], fov?], ...]; между ключами — ease5; drift — постоянный медленный наезд
const V = (a) => new THREE.Vector3(...a);
function ck(cam, t, keys, drift = .025) {
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const A = keys[i], B = keys[Math.min(i + 1, keys.length - 1)]; const k = B === A ? 0 : ease5((t - A[0]) / (B[0] - A[0]));
  const p = V(A[1]).lerp(V(B[1]), k), l = V(A[2]).lerp(V(B[2]), k);
  const dir = l.clone().sub(p).normalize(); p.addScaledVector(dir, drift * t);
  cam.position.copy(p); cam.lookAt(l); if (A[3] || B[3]) { cam.fov = lerp(A[3] || cam.fov, B[3] || A[3], k); cam.updateProjectionMatrix(); }
}
const shake = (cam, t, t0, amp = .04, dur = .25) => { const d = t - t0; if (d > 0 && d < dur) { const k = (1 - d / dur) * amp; cam.position.x += Math.sin(d * 90) * k; cam.position.y += Math.cos(d * 77) * k; } };

/* ---------- персонажи ---------- */
const BLACK = '#1c1c20';
const you = () => toonChar({ skin: '#c48c5e', shirtTex: clothTex('#2e3444'), collar: '#2e3444', pants: '#2a2a30', shoes: '#2a1a10', hair: 'short', hairCol: '#0e0c0a', krama: '#2a4a8a',
  face: { eyeR: 32, lid: .2, brow: -.15, browCol: '#0e0c0a', smile: 0, mouthW: 13, iris: '#1a0e06' } });
const sok = () => toonChar({ skin: '#b8845a', shirtTex: clothTex('#5a5a56'), collar: '#5a5a56', pants: '#2a2a30', shoes: '#2a1a10', hair: 'short', hairCol: '#c8c4bc', sleeves: 'short', krama: '#6a2a2a',
  face: { eyeR: 29, lid: .3, brow: -.25, browCol: '#a8a49c', smile: .15, mouthW: 13, wrinkles: true, stubble: true, iris: '#1a0e06' } });
const boy = () => toonChar({ skin: '#b07a4e', shirtTex: clothTex(BLACK), collar: BLACK, pants: BLACK, shoes: '#141210', hat: 'mao', krama: '#b8161c', scale: .72,
  face: { eyeR: 34, eyeK: .9, lid: .38, brow: .3, browCol: '#0e0c0a', smile: -.15, mouthW: 11, iris: '#0e0804' } });
const soldier = (i = 0) => toonChar({ skin: ['#b07a4e', '#a8724a', '#bc8458'][i % 3], shirtTex: clothTex(BLACK), collar: BLACK, pants: BLACK, shoes: '#141210', hat: 'mao', krama: '#b8161c',
  face: { eyeR: 27, lid: .5, brow: .4, browCol: '#0e0c0a', browThick: 1.2, smile: -.3, mouthW: 11, iris: '#0e0804', stubble: i % 2 === 1 } });
const villager = (i = 0) => { const fem = i % 3 === 1; const cols = ['#3a3a44', '#4a3a3a', '#2e2e34', '#5a4a3a', '#3a4448'];
  return toonChar({ skin: ['#c48c5e', '#b07a4e', '#cc966a', '#a8724a'][i % 4], shirtTex: clothTex(cols[i % 5]), collar: cols[i % 5], robe: fem ? '#2a2628' : null, pants: '#24242a', shoes: '#2a1a10', sleeves: 'short',
    hair: fem ? 'bun' : 'short', hairCol: '#0e0c0a', krama: ['#2a4a8a', '#6a2a2a', '#2a6a4a'][i % 3],
    face: { eyeR: 28 + hash(i) * 5, lid: .25 + hash(i + 1) * .2, brow: -.2 + hash(i + 2) * .15, browCol: '#0e0c0a', mouthW: 12, iris: '#1a0e06' } }); };
const walk = (p, lt, sp = 7, ph = 0, a = .45) => { const w = Math.sin(lt * sp + ph) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; p.root.position.y = Math.abs(Math.cos(lt * sp + ph)) * .04; };
// наклон «сажает рис»: корпус вперёд, руки вниз, ритмичное движение
const plant = (p, lt, ph = 0) => { const k = Math.sin(lt * 3 + ph); p.root.rotation.x = .55 + k * .05; p.arms.forEach((a, i) => { a.sh.rotation.x = -.9 + k * .25 * (i ? 1 : -1); a.el.rotation.x = -.3; }); p.pose.pitch = -.35; };

/* ---------- окружение ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .4) * .6; if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .03, 400); return { s, cam }; }
const MORNING = s => { sky(s, '#7aa0c4', '#e8c8a0', '#f4b878'); return dayLights(s, { pos: [-12, 9, -10], si: 1.8, hi: .7, sun: '#ffd8a0', sky: '#c8d4e8', ground: '#6a5a3a' }); };
const NOON = s => { sky(s, '#5a8ac0', '#c8d8e0', '#e8dcc0'); return dayLights(s, { pos: [8, 16, 6], si: 2.0, hi: .8, sun: '#fff0d8', sky: '#d4e0f0', ground: '#6a5a3a' }); };
const DUSK = s => { sky(s, '#2a2448', '#a85a4a', '#f08a4a'); return dayLights(s, { pos: [-14, 3.5, -8], sun: '#ff8a4a', si: 1.6, sky: '#6a5a8a', ground: '#2a1a10', hi: .55 }); };
const NIGHT = s => { s.background = new THREE.Color('#04060c'); sky(s, '#020308', '#0a1020', '#141a2a'); const m = new THREE.DirectionalLight('#7a94d0', .5); m.position.set(-8, 12, 4); m.castShadow = true; m.shadow.mapSize.set(1024, 1024); s.add(m); s.add(new THREE.HemisphereLight('#2a3654', '#06050a', .35)); return m; };
// поле: чеки, валы, пальмы по горизонту
function fields(s, o = {}) {
  const p = paddy(o.w || 40, o.d || 40, { step: o.step || .6, n: o.n || 3000, skip: o.skip }); p.position.set(o.x || 0, 0, o.z || -10); s.add(p);
  const gnd = mesh(new THREE.PlaneGeometry(400, 400), M('#5a6a3a', { roughness: 1 }), 0, -.08, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  for (const x of [-8, 7]) { const d = dike(60); d.position.set(x + (o.x || 0), 0, -20); s.add(d); }
  { const d = dike(50); d.rotation.y = Math.PI / 2; d.position.set(0, 0, (o.z || -10) - 16); s.add(d); }
  const palms = []; for (let i = 0; i < (o.palms ?? 14); i++) { const pl = palm(7 + hash(i) * 5, i); const a = (hash(i + 3) - .5) * 1.8; pl.position.set(Math.sin(a) * 40 + (hash(i + 5) - .5) * 14, 0, -32 - hash(i + 7) * 30); s.add(pl); palms.push(pl); }
  for (let i = 0; i < 10; i++) { const b = bush(1.4, i); b.position.set((hash(i + 11) - .5) * 70, 0, -38 - hash(i + 2) * 20); s.add(b); }
  return { p, palms };
}
function village(s, n = 5, o = {}) { const hs = []; for (let i = 0; i < n; i++) { const h = hut({ tone: [[176, 140, 92], [160, 126, 84], [186, 150, 100]][i % 3] }); h.position.set(-9 + i * 4.6, 0, (o.z || -4) - (i % 2) * 1.4); h.rotation.y = (hash(i) - .5) * .2; s.add(h); hs.push(h); }
  const gnd = mesh(new THREE.PlaneGeometry(200, 200), M('#ffffff', { map: mudTex2(40, 40), roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  for (let i = 0; i < 8; i++) { const pl = palm(6 + hash(i) * 4, i + 3); pl.position.set(-14 + i * 4.2 + hash(i) * 2, 0, (o.z || -4) - 6 - hash(i + 1) * 6); s.add(pl); } return hs; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });
// 0. Рулетка
S(0, 6.25, () => buildRoulette({ cast: CAST, winner: 'polpot', pool: ['stalin', 'napoleon', 'ivan', 'caligula', 'dracula', 'nero'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Камбоджа с высоты: рисовые чеки, пальмы, утренний туман
S(6.25, 9.21, () => { const { s, cam } = base({ fog: ['#e8c8a4', 25, 120], env: .5 }); MORNING(s); const F = fields(s, { w: 60, d: 60, step: .9, n: 4000, palms: 22 });
  for (let i = 0; i < 6; i++) { const pl = palm(8 + hash(i) * 3, i + 40); pl.position.set(-6 + i * 3 + hash(i) * 2, 0, -6 - hash(i + 2) * 10); s.add(pl); }
  fog(s, '#f4dcc0', 30, 60, 1.2, .14);
  return { s, cam, u(lt) { F.p.userData.sway(lt, .06); ck(cam, lt, [[0, [-4, 16, 22], [0, 2, -18], 46], [2.96, [2, 7, 10], [0, 3, -22], 42]], 0); } }; }, 'cambodia');

// 2. Город: солдаты в чёрном выгоняют людей. «Уходите из города. На три дня»
function city(s, o = {}) { const gnd = mesh(new THREE.PlaneGeometry(14, 120), M('#4a4642', { roughness: .85 }), 0, 0, -40, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  for (const sd of [-1, 1]) { s.add(mesh(new THREE.BoxGeometry(3, .18, 120), M('#8a8274', { roughness: .9 }), sd * 8.5, .09, -40)); for (let k = 0; k < 10; k++) { const b = shophouse({ w: 4.6 + hash(k + sd) * 1.4, fl: 3 + (hash(k * 3 + sd) > .6 ? 1 : 0), i: k + (sd > 0 ? 2 : 0) }); b.position.set(sd * 12.2, 0, 4 - k * 5.6); b.rotation.y = -sd * Math.PI / 2; s.add(b); } }
  for (let k = 0; k < 6; k++) { const pl = palm(7 + hash(k) * 2, k + 20); pl.position.set((k % 2 ? 1 : -1) * 6.8, 0, 2 - k * 9); s.add(pl); }
  if (o.cars !== false) for (let k = 0; k < 3; k++) { const c = oldCar(['#8a2a22', '#2a4a6a', '#c8b48a'][k]); c.position.set((k % 2 ? 1 : -1) * 4.8, 0, -6 - k * 11); c.rotation.y = (hash(k) - .5) * .5; s.add(c); }
}
S(9.21, 13.36, () => { const { s, cam } = base({ fog: ['#d8c4a8', 20, 90], env: .45 }); NOON(s); city(s);
  const crowd = []; for (let i = 0; i < 12; i++) { const p = villager(i); p.root.position.set((hash(i * 3) - .5) * 9, 0, -2 - hash(i * 5) * 26); p.root.rotation.y = Math.PI; s.add(p.root);
    const b = bundle(['#8a5a3a', '#6a6a8a', '#a87a4a'][i % 3]); b.position.set(0, 1.65, -.1); if (i % 2) { p.root.add(b); p.arms[1].sh.rotation.set(-2.6, 0, -.3); p.arms[1].el.rotation.x = -.6; } crowd.push(p); }
  const sd = soldier(0); sd.root.position.set(1.4, 0, 3.2); sd.root.rotation.y = -.5; s.add(sd.root);
  const sd2 = soldier(1); sd2.root.position.set(-2.6, 0, -1); sd2.root.rotation.y = .4; s.add(sd2.root);
  return { s, cam, u(lt) { crowd.forEach((p, i) => { p.live(lt, 0, i); p.root.position.z = -2 - hash(i * 5) * 26 - lt * .9; walk(p, lt, 6.5, i, .4); p.pose.pitch = .2; });
    sd.live(lt, lt > .5 && lt < 3.6 ? .55 : 0, 4); sd2.live(lt, 0, 6);
    const ar = spr([[0, -.2], [.8, -2.2], [1.5, -1.6], [2.2, -2.3], [3.4, -.3]], lt, 2.4, .5), az = spr([[0, .1], [.8, .9], [2.2, 1.2], [3.4, .1]], lt, 2, .6, .05);
    sd.arms[0].sh.rotation.set(ar, 0, -az); sd.arms[0].el.rotation.x = spr([[0, -.2], [.8, -.6], [3.4, -.2]], lt, 3, .5, .08);
    sd.pose.yaw = spr([[0, .3], [1, -.25], [2.6, .2]], lt, 1.5, .7, .1);
    ck(cam, lt, [[0, [3.8, 1.5, 7], [-.6, 1.7, -6]], [4.15, [2.2, 1.7, 5.4], [-1.2, 1.6, -8]]]); } }; }, 'exodus');

// 3. Ты оглядываешься на свой дом
S(13.36, 15.92, () => { const { s, cam } = base({ fog: ['#d8c4a8', 15, 80], env: .45 }); NOON(s); city(s, { cars: false });
  const y = you(); y.root.position.set(0, 0, 0); y.root.rotation.y = Math.PI; s.add(y.root); const b = bundle('#6a6a8a'); b.position.set(0, 1.65, -.1); y.root.add(b); y.arms[1].sh.rotation.set(-2.6, 0, -.3); y.arms[1].el.rotation.x = -.6;
  const door = mesh(new THREE.BoxGeometry(1, 2.2, .06), M('#5a3a2a', { roughness: .8 }), -11.4, 1.1, -3); door.rotation.y = .9; s.add(door);
  return { s, cam, u(lt) { y.live(lt, 0, 3); y.root.position.z = -lt * .7; walk(y, lt, 5.5, 0, .3); y.arms[1].sh.rotation.set(-2.6, 0, -.3);
    y.pose.yaw = spr([[0, 0], [.6, 1.25]], lt, 1.4, .75); y.look = [spr([[0, 0], [.4, .9]], lt, 5, .9), 0]; y.setFace({ brow: -.35, smile: -.25 });
    ck(cam, lt, [[0, [-1.3, 1.75, -3.2], [-.2, 1.6, 0]], [2.56, [-1.6, 1.8, -4.4], [-.1, 1.6, -1.6]]]); } }; }, 'home');

// 4. Пустой город: деньги летят по ветру, школа заколочена → ГОД НОЛЬ
S(15.92, 20.51, () => { const { s, cam } = base({ fog: ['#c8b49a', 12, 70], env: .35 }); DUSK(s); city(s, { cars: false });
  const N = notes(60, [10, 3, 26]); N.position.set(-2, 0, 4); s.add(N);
  const sch = mesh(new THREE.PlaneGeometry(3.6, .7), new THREE.MeshStandardMaterial({ map: ctex(512, 100, (c, w, h) => { c.fillStyle = '#e8e0c8'; c.fillRect(0, 0, w, h); c.fillStyle = '#2a3a6a'; c.font = 'bold 64px Georgia'; c.textAlign = 'center'; c.fillText('ÉCOLE', w / 2, 72); }), roughness: .9 }), -9.6, 3.6, -14.5, false); sch.rotation.y = Math.PI / 2; s.add(sch);
  for (let k = 0; k < 3; k++) { const bd = mesh(new THREE.BoxGeometry(.08, .22, 3.2), M('#6a4a2e'), -9.55, 1 + k * .6, -14.5); bd.rotation.x = (k - 1) * .25; s.add(bd); }
  return { s, cam, u(lt) { N.userData.u(lt); ck(cam, lt, [[0, [2.5, 1.2, 6], [-3, 1.6, -6]], [2.6, [0, 1.5, 0], [-6, 2.2, -14]], [4.59, [-1.5, 2.5, -4], [-9, 2.8, -15]]]); } }; }, 'zero');

// 5. Рисовое поле: ты сажаешь рис среди других
S(20.51, 23.55, () => { const { s, cam } = base({ fog: ['#e8b888', 18, 90], env: .45 }); MORNING(s); const F = fields(s, { skip: (x, z) => Math.abs(z - 10) < 1.2 && Math.abs(x) < 6 });
  const ppl = []; for (let i = 0; i < 7; i++) { const p = i === 3 ? you() : villager(i); p.root.position.set(-6 + i * 2 + hash(i) * .5, -.45, -1.2 - hash(i + 2) * 3); s.add(p.root); ppl.push(p); }
  const sd = soldier(2); sd.root.position.set(7.4, .25, -6); sd.root.rotation.y = -.8; s.add(sd.root);
  return { s, cam, u(lt) { F.p.userData.sway(lt, .08); ppl.forEach((p, i) => { p.live(lt, 0, i); plant(p, lt, i * 1.3); }); sd.live(lt, 0, 9);
    ck(cam, lt, [[0, [-5, 1.3, 5], [-2, .6, -2]], [3.04, [1.5, 1.5, 4.4], [1, .6, -2]]]); } }; }, 'rice');

// 6. Ангка: громкоговоритель на столбе над полем, тёмные тучи
S(23.55, 27.02, () => { const { s, cam } = base({ fog: ['#4a3a3a', 18, 80], env: .25 }); sky(s, '#141018', '#4a2a2a', '#8a4a3a'); dayLights(s, { pos: [-10, 6, -12], sun: '#ff7a4a', si: 1.2, sky: '#4a3a5a', ground: '#1a1008', hi: .5 });
  const F = fields(s, { palms: 10 }); const sp = speakerPole(7); sp.position.set(0, 0, -3); s.add(sp);
  const ppl = []; for (let i = 0; i < 5; i++) { const p = villager(i + 3); p.root.position.set(-4 + i * 2, -.45, -6 - hash(i) * 2); s.add(p.root); ppl.push(p); }
  return { s, cam, u(lt) { F.p.userData.sway(lt, .12); ppl.forEach((p, i) => { p.live(lt, 0, i); plant(p, lt, i); p.pose.pitch = -.1; });
    ck(cam, lt, [[0, [2, 1.2, 6], [0, 2.4, -3], 44], [3.47, [1, 3.6, 2.4], [0, 6.7, -3], 36]]); } }; }, 'angka');

// 7. «Но Ангка видит всё»: дети-солдаты на валу смотрят прямо в камеру
S(27.02, 28.88, () => { const { s, cam } = base({ fog: ['#3a2020', 10, 60], env: .25 }); DUSK(s); const F = fields(s, { palms: 10 });
  const kids = [boy(), boy(), boy()]; kids.forEach((k, i) => { k.root.position.set(-1.1 + i * 1.1, .25, -7 + (i === 1 ? .4 : 0)); s.add(k.root); });
  const R = new THREE.PointLight('#ff2a1a', 2, 12, 1.5); R.position.set(0, 2.5, -4); s.add(R);
  return { s, cam, u(lt) { F.p.userData.sway(lt, .1); kids.forEach((k, i) => { k.live(lt, 0, i * 5 + 1); k.look = [0, 0]; k.setFace({ lidAdd: .1 }); k.pose.yaw = spr([[0, (i - 1) * .5], [.3 + i * .15, 0]], lt, 2.2, .6); });
    ck(cam, lt, [[0, [0, 1, 0], [0, 1.15, -7], 34], [1.86, [0, 1.05, -2.4], [0, 1.15, -7], 30]], 0); } }; }, 'sees');

// 8. Правило: ты крупно, закат
S(28.88, 34.31, () => { const { s, cam } = base({ fog: ['#c87a5a', 15, 70], env: .4 }); DUSK(s); const F = fields(s, {}); const y = you(); y.root.position.set(0, -.45, 0); s.add(y.root);
  return { s, cam, u(lt) { F.p.userData.sway(lt, .1); y.live(lt, 0, 2); y.setFace({ brow: -.3, smile: -.2, lidAdd: lt > 2.2 ? .1 : 0 }); if (lt > 1.6) y.look = [0, .05]; else y.look = null;
    ck(cam, lt, [[0, [1.8, 1.1, 3.2], [0, 1.0, -.5]], [5.43, [.35, 1.0, 1.15], [0, 1.02, 0]]], 0); } }; }, 'rule');

// 9. Ночью под пальмой ты закапываешь очки
S(34.31, 38.8, () => { const { s, cam } = base({ fog: ['#060a14', 6, 40], env: .15 }); const moon = NIGHT(s);
  const gnd = mesh(new THREE.PlaneGeometry(60, 60), M('#ffffff', { map: mudTex2(12, 12), roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const pl = palm(9, 7); pl.position.set(-.6, 0, -1.2); s.add(pl); for (let i = 0; i < 4; i++) { const p2 = palm(8 + hash(i) * 3, i + 30); p2.position.set(-8 + i * 5, 0, -10 - hash(i) * 6); s.add(p2); }
  const hole = mesh(new THREE.CircleGeometry(.28, 20), M('#140c06', { roughness: 1 }), .2, .01, .3, false); hole.rotation.x = -Math.PI / 2; s.add(hole);
  const gl = glasses(); gl.position.set(.2, .2, .32); gl.rotation.set(-1.2, .3, 0); s.add(gl);
  const y = you(); y.root.position.set(.2, -.55, -.4); s.add(y.root); y.sit(.0); y.legs.forEach(l => l.rotation.x = -1.4);
  const ML = new THREE.SpotLight('#9ab4ff', 5, 18, .5, .7, 1.2); ML.position.set(-3, 8, 4); ML.target.position.set(.2, 0, .2); ML.castShadow = true; s.add(ML, ML.target);
  return { s, cam, u(lt) { y.live(lt, 0, 5); y.pose.pitch = .5; y.look = [0, .6]; y.setFace({ brow: -.35, smile: -.3 });
    const dig = Math.sin(lt * 5); y.arms.forEach((a, i) => { a.sh.rotation.x = -1.3 + dig * .2 * (i ? 1 : -1); a.el.rotation.x = -.4; });
    gl.position.y = lerp(.2, -.05, clamp((lt - 2.6) / 1.2)); gl.rotation.x = -1.2 - clamp((lt - 2.6) / 1.2) * .3;
    ck(cam, lt, [[0, [1.6, .9, 2.0], [.1, .5, 0]], [4.49, [.8, .55, 1.15], [.2, .15, .3]]], 0); } }; }, 'bury');

// 10. Мир размыт: ты смотришь на поле (POV)
S(38.8, 40.46, () => { const { s, cam } = base({ fog: ['#e8b888', 14, 80], env: .45 }); NOON(s); const F = fields(s, {});
  const ppl = []; for (let i = 0; i < 6; i++) { const p = villager(i + 7); p.root.position.set(-4 + i * 1.7, -.45, -4 - hash(i) * 4); s.add(p.root); ppl.push(p); }
  return { s, cam, u(lt) { F.p.userData.sway(lt, .1); ppl.forEach((p, i) => { p.live(lt, 0, i); plant(p, lt, i); }); ck(cam, lt, [[0, [0, 1.5, 3], [.5, 1, -6]], [1.66, [-.4, 1.5, 2.4], [-.6, 1, -6]]]); } }; }, 'blur');

// 11. Учитель Сок рядом с тобой
function rowScene(s, o = {}) { const F = fields(s, { skip: (x, z) => Math.abs(x) < 2.5 && Math.abs(z + 10) < 2.5 }); const sk = sok(); sk.root.position.set(.7, -.45, -.2); s.add(sk.root); const y = you(); y.root.position.set(-.8, -.45, .1); s.add(y.root); return { F, sk, y }; }
S(40.46, 42.94, () => { const { s, cam } = base({ fog: ['#e8b888', 14, 80], env: .45 }); NOON(s); const R = rowScene(s);
  return { s, cam, u(lt) { R.F.p.userData.sway(lt, .1); R.sk.live(lt, 0, 3); R.y.live(lt, 0, 2); plant(R.y, lt, 0); const k = Math.min(1, lt / 1); plant(R.sk, lt, 1.5); R.sk.root.rotation.x = .55 * (1 - k) + .1 * k; R.sk.pose.pitch = -.1; R.sk.pose.yaw = -.35; R.sk.setFace({ smile: .25 });
    ck(cam, lt, [[0, [2.6, 1.2, 2.8], [.4, 1, -.2]], [2.48, [1.8, 1.25, 1.8], [.6, 1.1, -.2]]]); } }; }, 'sok');

// 12. Мальчик-солдат держит листовку вверх ногами
S(42.94, 45.7, () => { const { s, cam } = base({ fog: ['#e8b888', 10, 60], env: .45 }); NOON(s); fields(s, { palms: 8 });
  const b = boy(); b.root.position.set(0, .25, 0); s.add(b.root); const lf = leaflet(true); b.arms.forEach(a => { a.sh.rotation.x = -1.25; a.el.rotation.x = -.5; }); lf.position.set(0, 1.0, .5); b.root.add(lf);
  return { s, cam, u(lt) { b.live(lt, 0, 7); b.pose.pitch = .3; b.look = [0, .5]; b.setFace({ brow: .1 }); lf.rotation.x = -.35 + Math.sin(lt * 1.3) * .03;
    ck(cam, lt, [[0, [.9, 1.0, 1.7], [0, .95, .2]], [2.76, [.35, .95, 1.25], [0, .9, .3]]], 0); } }; }, 'leaflet');

// 13. Сок тихо переворачивает листовку; мальчик переводит взгляд на него
S(45.7, 47.8, () => { const { s, cam } = base({ fog: ['#e8b888', 10, 60], env: .45 }); NOON(s); fields(s, { palms: 8 });
  const b = boy(); b.root.position.set(.35, .25, 0); b.root.rotation.y = -.5; s.add(b.root); const lf = leaflet(true); b.arms.forEach(a => { a.sh.rotation.x = -1.25; a.el.rotation.x = -.5; }); lf.position.set(0, 1.0, .5); b.root.add(lf);
  const sk = sok(); sk.root.position.set(-.75, .05, .5); sk.root.rotation.y = .9; s.add(sk.root);
  return { s, cam, u(lt) { b.live(lt, 0, 7); sk.live(lt, 0, 3); sk.setFace({ smile: .1 });
    const r = spr([[0, 0], [.45, Math.PI]], lt, 1.6, .85); lf.rotation.set(-.35, 0, Math.PI + r);
    const reach = spr([[0, -.4], [.25, -1.35], [1.2, -.5]], lt, 2.4, .6); sk.arms[1].sh.rotation.set(reach, 0, .25); sk.arms[1].el.rotation.x = -.35;
    b.look = [spr([[0, 0], [1.05, -1]], lt, 6, .9), spr([[0, .5], [1.05, 0]], lt, 6, .9)]; b.pose.yaw = spr([[0, 0], [1.25, -.45]], lt, 1.6, .7); b.setFace({ brow: .45, lidAdd: .12 });
    ck(cam, lt, [[0, [1.6, 1.2, 1.8], [-.1, 1.0, .2]], [2.1, [1.2, 1.15, 1.25], [0, 1.05, .2]]], 0); } }; }, 'flip');

// 14. Вечером за Соком приходят двое
S(47.8, 51.42, () => { const { s, cam } = base({ fog: ['#0a0c16', 8, 45], env: .15 }); NIGHT(s); const hs = village(s, 4);
  const sk = sok(); sk.root.position.set(.2, 0, 1.6); sk.root.rotation.y = Math.PI * .9; s.add(sk.root); const hm = hammock('#6a5a7a'); hm.position.set(-.5, 0, 1.2); s.add(hm);
  const ss = [soldier(0), soldier(1)]; ss.forEach((q, i) => { q.root.position.set(-.4 + i * 1.2, 0, 4.2); q.root.rotation.y = Math.PI; s.add(q.root); });
  const ln = lantern(); ln.position.set(-.1, .95, -.25); ss[0].root.add(ln); ss[0].arms[1].sh.rotation.set(-.6, 0, .2);
  return { s, cam, u(lt) { hm.userData.swing(lt, .3); sk.live(lt, 0, 3); sk.pose.pitch = .25; sk.setFace({ smile: -.15, brow: -.35 }); ss.forEach((q, i) => q.live(lt, i === 0 && lt > 1.3 && lt < 3.3 ? .3 : 0, i + 2));
    ln.userData.L.intensity = 5.5 + Math.sin(lt * 11) * .4;
    if (lt > 2.6) { const k = lt - 2.6; sk.root.position.z = 1.6 + k * 1.3; walk(sk, k, 5, 0, .3); sk.root.rotation.y = Math.PI * .9 - Math.min(1, k * 2) * Math.PI * .9; }
    ck(cam, lt, [[0, [-3.6, 1.6, 5.8], [.1, 1.3, 2.4]], [3.62, [-2.7, 1.45, 6.6], [.2, 1.3, 3.4]]]); } }; }, 'taken');

// 15. Утром его гамак пуст
S(51.42, 53.22, () => { const { s, cam } = base({ fog: ['#c8c0b0', 10, 50], env: .4 }); MORNING(s); village(s, 4); const hm = hammock('#6a5a7a'); hm.position.set(-.5, 0, 1.2); s.add(hm);
  return { s, cam, u(lt) { hm.userData.swing(lt + 2, .5); ck(cam, lt, [[0, [3.6, 1.8, 6.4], [-.5, 1.2, 1.2]], [1.8, [3.0, 1.7, 5.6], [-.5, 1.1, 1.2]]]); } }; }, 'empty');

// 16. Через неделю: руки в воде достают обрывок газеты
S(53.22, 56.23, () => { const { s, cam } = base({ fog: ['#e8b888', 8, 50], env: .55 }); NOON(s); fields(s, {});
  const y = you(); y.root.position.set(0, -.45, -.55); s.add(y.root); plant(y, 0, 0);
  const sc = scrap('LIBERTÉ', .35); s.add(sc);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.root.rotation.x = .6; const up = spr([[0, 0], [.9, 1]], lt, 1.4, .8); y.arms.forEach((a, i) => { a.sh.rotation.x = -.9 - up * .5; a.el.rotation.x = -.3 - up * .6; });
    sc.position.set(0, .03 + up * .38, .25 - up * .05); sc.rotation.set(-Math.PI / 2 + up * 1.1, 0, .2 - up * .2);
    ck(cam, lt, [[0, [1.3, 1.2, 2.2], [0, .3, .1]], [3.01, [.9, 1.0, 1.6], [0, .4, .2]]], 0); } }; }, 'find');

// 17. Одно слово (размыто, пока ты не вчитываешься) → крупно губы шевелятся
S(56.23, 58.46, () => { const { s, cam } = base({ env: .55, fov: 32 }); s.background = new THREE.Color('#6a5a3a'); NOON(s);
  const sc = scrap('LIBERTÉ', .35); sc.position.set(0, 1, 0); s.add(sc); const wt = mesh(new THREE.PlaneGeometry(6, 6), M('#7a8a6a', { roughness: .1, metalness: .5 }), 0, .2, -1, false); wt.rotation.x = -1.1; s.add(wt);
  return { s, cam, u(lt) { sc.rotation.set(Math.sin(lt * 1.2) * .05, Math.sin(lt * .9) * .08, Math.sin(lt * .7) * .03); ck(cam, lt, [[0, [0, 1.02, .95], [0, 1, 0]], [2.23, [0, 1.0, .62], [0, 1, 0]]], 0); } }; }, 'word');
S(58.46, 60.16, () => { const { s, cam } = base({ fog: ['#e8b888', 8, 50], env: .45, fov: 30 }); NOON(s); fields(s, {}); const y = you(); y.root.position.set(0, -.45, 0); s.add(y.root);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.look = [0, .55]; y.pose.pitch = .2; y.setFace({ brow: -.2, mouth: lt % .32 < .16 ? .18 : .05 });
    ck(cam, lt, [[0, [.2, 1.05, 1.55], [0, 1.02, 0]], [1.7, [.08, 1.03, 1.2], [0, 1.0, 0]]], 0); } }; }, 'lips');

// 18. Напротив сидит тот мальчик. Он смотрит на твои губы
S(60.16, 63.5, () => { const { s, cam } = base({ fog: ['#c87a5a', 10, 60], env: .4 }); DUSK(s); fields(s, { palms: 8 });
  const b = boy(); b.root.position.set(0, .25, 0); s.add(b.root); b.sit(.6); const bowl = mesh(new THREE.SphereGeometry(.12, 16, 10, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M('#8a6a4a', { roughness: .6, side: THREE.DoubleSide }), 0, .95, .35); s.add(bowl);
  b.arms.forEach(a => { a.sh.rotation.x = -.9; a.el.rotation.x = -.9; });
  const R = new THREE.PointLight('#ff2a1a', 1.2, 6, 1.5); R.position.set(.8, 1.6, 1.2); s.add(R);
  return { s, cam, u(lt) { b.live(lt, 0, 7); b.look = [spr([[0, -.4], [.9, 0]], lt, 6, .9), spr([[0, .5], [.9, .2], [2.2, .35]], lt, 5, .9)]; b.setFace({ brow: spr([[0, 0], [1, .5]], lt, 2, .7), lidAdd: lt > 2 ? .15 : 0, smile: -.2 });
    b.pose.pitch = spr([[0, .35], [.9, 0]], lt, 1.6, .7); ck(cam, lt, [[0, [0, 1.1, 2.4], [0, 1.0, 0], 34], [3.34, [0, 1.1, 1.0], [0, 1.08, 0], 30]], 0); } }; }, 'watch');

// 19. Ночь: фонарь идёт от хижины к хижине и останавливается у твоей
S(63.5, 66.31, () => { const { s, cam } = base({ fog: ['#05070e', 8, 40], env: .1 }); NIGHT(s); const hs = village(s, 5, { z: -4 });
  const b = boy(); s.add(b.root); const ln = lantern(); ln.position.set(.1, .82, .25); b.root.add(ln); b.arms[1].sh.rotation.set(-.5, 0, .1);
  return { s, cam, u(lt) { b.live(lt, 0, 7); const x = spr([[0, -9], [.6, -4.4], [1.5, .2], [2.2, 4.6]], lt, .9, .95); b.root.position.set(x, 0, -.8); b.root.rotation.y = Math.PI / 2; walk(b, lt, 7, 0, .35);
    ln.userData.L.intensity = 5 + Math.sin(lt * 12) * .5; ck(cam, lt, [[0, [-4, 2.4, 9], [-3, 1.6, -3]], [2.81, [3.5, 2.0, 7.5], [4.2, 1.5, -2.5]]]); } }; }, 'lantern');

// 20. Изнутри: свет сквозь плетёную стену останавливается у двери, ты лежишь с открытыми глазами
S(66.31, 67.96, () => { const { s, cam } = base({ env: .05, fov: 34 }); s.background = new THREE.Color('#020204'); s.add(new THREE.HemisphereLight('#1a2236', '#020204', .4));
  const fl = mesh(new THREE.PlaneGeometry(6, 6), M('#ffffff', { map: plankTex(3, 3, [70, 52, 36]), roughness: .9 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  const y = you(); y.root.rotation.x = -Math.PI / 2; y.root.position.set(0, .2, 1.4); s.add(y.root); cam.up.set(0, 0, -1);
  const L = new THREE.SpotLight('#ffae55', 0, 8, .5, .8, 1.2); L.position.set(2.5, 1.2, 0); L.target.position.set(0, .3, .2); s.add(L, L.target);
  return { s, cam, u(lt) { y.live(lt, 0, 1); y.look = [spr([[0, 0], [.4, .8]], lt, 5, .9), -.2]; y.setFace({ lidAdd: -.15, browUp: .7, brow: -.3, smile: -.3 });
    L.intensity = clamp(lt / .6) * (16 + Math.sin(lt * 12) * 1.5); L.position.z = lerp(-2, 0, clamp(lt / .9));
    ck(cam, lt, [[0, [.15, 1.45, -.35], [0, .2, -.12]], [1.65, [.08, 1.1, -.25], [0, .2, -.12]]], 0); } }; }, 'inside');

// 21. Мальчик в дверях протягивает руку: в ней твои очки, с землёй на стёклах
S(67.96, 74, () => { const { s, cam } = base({ env: .08, fov: 36 }); s.background = new THREE.Color('#020204'); s.add(new THREE.HemisphereLight('#1a2236', '#020204', .35));
  const b = boy(); b.root.position.set(0, 0, 0); s.add(b.root); const ln = lantern(); ln.position.set(-.32, .55, .15); b.root.add(ln); ln.userData.gl.scale.setScalar(.5); b.arms[0].sh.rotation.set(-.15, 0, -.25);
  const fr = mesh(new THREE.PlaneGeometry(4, 3), M('#ffffff', { map: plankTex(2, 1, [80, 60, 40]), roughness: .9 }), 0, 1.2, -1.2, false); s.add(fr);
  const gl = glasses(1); gl.scale.setScalar(1.5); s.add(gl); const hp = new THREE.Vector3(), face = new THREE.Vector3(0, 1.05, 0);
  const key = new THREE.PointLight('#ffb870', 2.5, 3, 1.5); s.add(key);
  return { s, cam, u(lt) { b.live(lt, 0, 7); b.look = [0, 0]; b.setFace({ brow: .2, smile: lt > 3.2 ? .12 : -.1 }); ln.userData.L.intensity = 3.2 + Math.sin(lt * 11) * .3;
    const reach = spr([[0, -.2], [.15, -1.45]], lt, 1.5, .8); b.arms[1].sh.rotation.set(reach, 0, .15); b.arms[1].el.rotation.x = spr([[0, -.3], [.15, -.15]], lt, 1.5, .8);
    b.root.updateMatrixWorld(true); b.arms[1].hand.getWorldPosition(hp); gl.position.copy(hp).add(new THREE.Vector3(0, .02, .07)); gl.rotation.set(.15 + Math.sin(lt * 1.3) * .04, Math.sin(lt * .8) * .1, .05);
    key.position.set(hp.x + .2, hp.y + .3, hp.z + .4);
    const k = ease5((lt - 1.2) / 2.2); const tgt = face.clone().lerp(hp.clone().add(new THREE.Vector3(0, .12, 0)), k);
    const pos = new THREE.Vector3(.25, 1.05, 2.2).lerp(new THREE.Vector3(hp.x + .06, hp.y + .16, hp.z + .95), k); pos.z -= lt * .02;
    cam.position.copy(pos); cam.lookAt(tgt); cam.fov = lerp(36, 30, k); cam.updateProjectionMatrix(); } }; }, 'glasses');
