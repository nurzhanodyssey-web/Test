// Серия 10 (шуточная): Диктатор Килиан, Футболия. Планы по таблице фраз TL (voice_fast.mp3, atempo 1.06, silencedetect).
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow,
  poster, cardFig, ball, stadium, flag, speedSign, speedCam, bus, bench, sticker, priceBoard, notice } from './kit_k.js';
import { building, bed, clock, door, wallpaperTex } from './kit_s.js';
import { toonChar, clothTex, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

export const TL = [[0.0, 4.61, "Один из этих правителей сбежал из клетки! Посмотрим, к кому ты попадёшь сегодня!"], [5.14, 6.85, "Диктатор Килиан."],
  [7.38, 10.63, "Футболия. Две тысячи двадцать шестой год."], [11.0, 13.0, "Здесь всё решает футбол."],
  [13.44, 15.71, "Вместо денег — наклейки с футболистами."], [15.96, 18.0, "Вместо гимна — гул стадиона."],
  [18.55, 21.96, "На каждой стене его портрет. Руки скрещены на груди."], [22.36, 23.46, "Так здесь и здороваются."],
  [24.05, 25.41, "И есть одно правило."], [25.93, 28.73, "Никогда не бегай быстрее диктатора."],
  [29.25, 32.69, "Говорят, он разгоняется до тридцати шести километров в час."], [33.25, 36.71, "Поэтому вся страна ходит медленно. Очень медленно."],
  [37.08, 37.92, "Даже автобусы."], [38.63, 40.55, "Твой сосед Петя опаздывал на работу."],
  [40.84, 41.44, "И побежал."], [42.12, 45.44, "Камера на столбе мигнула: тридцать семь километров в час."],
  [46.09, 48.77, "Утром Петю отправили в запас. Навсегда."], [49.48, 52.40, "Теперь он сидит на скамейке у стадиона. Каждый день."],
  [53.16, 54.43, "Сегодня ты проспал."], [54.84, 56.38, "До начала смены — три минуты."],
  [56.98, 59.09, "Ты оглядываешься. Улица пустая."], [59.39, 60.20, "И ты бежишь."],
  [60.40, 62.12, "Быстрее. Ещё быстрее."], [62.52, 63.97, "Сзади слышен топот бутс."],
  [64.22, 66.11, "Кто-то догоняет тебя. Легко."], [66.68, 67.98, "На плечо ложится рука."],
  [68.47, 70.82, "Он стоит рядом. Руки скрещены."], [71.26, 72.29, "И он улыбается."]];
export const END = 74.8;
const st = i => TL[i][0];

/* ---------- камера ---------- */
const V = (a) => new THREE.Vector3(...a);
function ck(cam, t, keys, drift = .025) {
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const A = keys[i], B = keys[Math.min(i + 1, keys.length - 1)]; const k = B === A ? 0 : ease5((t - A[0]) / (B[0] - A[0]));
  const p = V(A[1]).lerp(V(B[1]), k), l = V(A[2]).lerp(V(B[2]), k);
  const dir = l.clone().sub(p).normalize(); p.addScaledVector(dir, drift * t);
  cam.position.copy(p); cam.lookAt(l); if (A[3] || B[3]) { cam.fov = lerp(A[3] || cam.fov, B[3] || A[3], k); cam.updateProjectionMatrix(); }
}
const shake = (cam, t, t0, amp = .04, dur = .25) => { const d = t - t0; if (d > 0 && d < dur) { const k = (1 - d / dur) * amp; cam.position.x += Math.sin(d * 90) * k; cam.position.y += Math.cos(d * 77) * k; } };
const hand = (cam, t, k = 1) => { cam.position.x += Math.sin(t * 1.3) * .006 * k; cam.position.y += Math.sin(t * 1.7 + 1) * .005 * k; };
const run = (cam, t, k = 1) => { cam.position.y += Math.abs(Math.sin(t * 9)) * .05 * k; cam.position.x += Math.sin(t * 4.5) * .025 * k; };

/* ---------- персонажи ---------- */
const you = () => toonChar({ skin: '#eec39a', shirtTex: clothTex('#c4302a'), collar: '#f0f0f0', pants: '#1e1e24', shoes: '#f0f0f0', hair: 'short', hairCol: '#3a2414',
  face: { eyeR: 33, lid: .18, brow: -.1, browCol: '#3a2414', smile: 0, mouthW: 13, freckles: true } });
const petya = () => toonChar({ skin: '#f2cca4', bulk: 1.3, shirtTex: clothTex('#e0c040'), collar: '#f0f0f0', pants: '#3a4a6a', shoes: '#3a2414', hair: 'curly', hairCol: '#b8642a',
  face: { eyeR: 32, lid: .2, brow: -.2, browCol: '#9a4a1a', mouthW: 13, smile: .1, freckles: true } });
const folk = (i = 0) => { const cols = ['#1a2850', '#c4161c', '#2a8a3a', '#d8b040', '#6a2a8a', '#e8e8e8']; const fem = i % 3 === 1;
  return toonChar({ skin: ['#f0c8a0', '#7a4e34', '#c89068', '#f4d0aa', '#a86a48'][i % 5], bulk: 1 + hash(i) * .25, shirtTex: clothTex(cols[i % 6]), collar: '#f0f0f0', robe: fem ? cols[(i + 2) % 6] : null, pants: '#2a2a3a', shoes: '#f0f0f0',
    hat: i % 4 === 3 ? 'mao' : null, hatCol: cols[(i + 1) % 6], hair: fem ? 'bun' : i % 2 ? 'curly' : 'short', hairCol: ['#3a2414', '#1a120c', '#b8642a', '#d8d4cc'][i % 4],
    face: { eyeR: 29 + hash(i) * 5, lid: .25 + hash(i + 1) * .15, brow: -.1 + hash(i + 2) * .2, browCol: '#3a2414', mouthW: 13, smile: .2, freckles: i % 4 === 2, wrinkles: i % 5 === 3 } }); };
const walk = (p, lt, sp = 7, ph = 0, a = .45) => { const w = Math.sin(lt * sp + ph) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; };
const runPose = (p, lt, sp = 15, ph = 0) => { const w = Math.sin(lt * sp + ph); p.legs[0].rotation.x = w * .95; p.legs[1].rotation.x = -w * .95; p.arms[0].sh.rotation.set(w * 1.1, 0, .15); p.arms[1].sh.rotation.set(-w * 1.1, 0, -.15); p.arms[0].el.rotation.x = -1.3; p.arms[1].el.rotation.x = -1.3; p.root.rotation.x = .18; };
// руки скрещены на груди
const cross = (p, k = 1) => p.arms.forEach((a, i) => { const sd = i ? 1 : -1; a.sh.rotation.set((-.55 - i * .15) * k, 0, sd * (.08 + .1 * k)); a.el.rotation.set(-.25 * k, 0, -sd * 1.65 * k); });

/* ---------- свет и окружение ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .45) * .6; if (o.bg) s.background = new THREE.Color(o.bg);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .03, 500); return { s, cam }; }
const DAY = s => { sky(s, '#3a7ad0', '#a8ccf0', '#f0ecd8'); return dayLights(s, { pos: [12, 18, 10], si: 2.0, hi: .85, sun: '#fff2d8', sky: '#d4e4f8', ground: '#8a7a5a' }); };
const DAWN = s => { sky(s, '#2a3a6a', '#d89a8a', '#f4c890'); return dayLights(s, { pos: [-14, 5, 10], si: 1.6, hi: .7, sun: '#ffc890', sky: '#a8b0d0', ground: '#5a4a4a' }); };
const INDOOR = (s, k = 1) => { const h = new THREE.HemisphereLight('#fff4e0', '#4a3a2a', .9 * k); s.add(h); return h; };
const COLS = [[236, 196, 140], [214, 128, 112], [150, 186, 214], [232, 222, 196], [170, 206, 160], [240, 170, 120]];
// улица вдоль оси z: дома с плакатами, тротуары, флаги, знаки «36»
function street(s, o = {}) {
  const gnd = mesh(new THREE.PlaneGeometry(300, 300), M('#7aa85a', { roughness: 1 }), 0, -.01, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const rd = mesh(new THREE.PlaneGeometry(7, 300), M('#4a4c52', { roughness: .8 }), 0, .005, 0, false); rd.rotation.x = -Math.PI / 2; s.add(rd);
  const lt = ctex(16, 128, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(6, 0, 4, 64); }, [1, 60]); const ln = mesh(new THREE.PlaneGeometry(.18, 300), new THREE.MeshStandardMaterial({ map: lt, transparent: true, alphaTest: .5 }), 0, .01, 0, false); ln.rotation.x = -Math.PI / 2; s.add(ln);
  for (const sd of [-1, 1]) { const sw = mesh(new THREE.BoxGeometry(3, .15, 300), M('#c8c0b0', { roughness: .9 }), sd * 5, .07, 0); s.add(sw); }
  const flags = [];
  for (let i = -5; i <= 4; i++) for (const sd of [-1, 1]) { const b = building({ w: 12, fl: 4 + (i + 9 + (sd > 0)) % 3, i: i + 5, lit: false, col: COLS[(i + 10 + (sd > 0 ? 3 : 0)) % 6] }); b.position.set(sd * 6.6, 0, i * 12.5); b.rotation.y = -sd * Math.PI / 2; s.add(b);
    if (o.posters !== false) { const p = poster(1.25); p.position.set(sd * 6.28, 3.3 + (i % 2) * 3.2, i * 12.5 + 3); p.rotation.y = -sd * Math.PI / 2; s.add(p); } }
  for (let i = -6; i <= 6; i++) { const f = flag(i % 2 ? '#1a2850' : '#c4161c'); f.position.set((i % 2 ? -3.6 : 3.6), .15, i * 9 + 4); f.rotation.y = i % 2 ? 0 : Math.PI; s.add(f); flags.push(f); }
  if (o.signs !== false) for (const z of o.signs || [-6, -40]) { const sg = speedSign(36); sg.position.set(3.7, .15, z); sg.rotation.y = .3; s.add(sg); }
  return { flags, u(t) { flags.forEach(f => f.userData.u(t)); } }; }
function room(s, o = {}) { const w = o.w || 4, d = o.d || 4, h = o.h || 3, g = new THREE.Group(); s.add(g);
  const fl = mesh(new THREE.PlaneGeometry(w, d), M('#ffffff', { map: plankTex(w / 1.2, d / 1.2, [150, 110, 70]), roughness: .7 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wm = M('#ffffff', { map: wallpaperTex(w / 1.2, h / 1.2, o.wp || '#5a7aa8'), roughness: .9 }); const bk = mesh(new THREE.PlaneGeometry(w, h), wm, 0, h / 2, -d / 2, false); g.add(bk);
  for (const sd of [-1, 1]) { const sw = mesh(new THREE.PlaneGeometry(d, h), wm, sd * w / 2, h / 2, 0, false); sw.rotation.y = -sd * Math.PI / 2; g.add(sw); }
  const ce = mesh(new THREE.PlaneGeometry(w, d), M('#f0ece4'), 0, h, 0, false); ce.rotation.x = Math.PI / 2; g.add(ce); return g; }
function lines(s, n = 40) { // «линии скорости» в 3D: белые штрихи мимо камеры
  const g = new THREE.Group(); for (let i = 0; i < n; i++) { const m = mesh(new THREE.BoxGeometry(.015, .015, 1.5 + hash(i) * 2), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .6 }), 0, 0, 0, false); g.add(m); } s.add(g);
  g.userData.u = (t, c, sp = 30) => g.children.forEach((m, i) => { const a = hash(i + 3) * Math.PI * 2, r = 1.2 + hash(i + 4) * 2.5, z = ((hash(i + 5) * 30 - t * sp) % 30 + 30) % 30; m.position.set(c.x + Math.cos(a) * r, c.y + Math.sin(a) * r * .8, c.z - z + 5); }); return g; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });

// 0. Рулетка
S(0, st(2), () => buildRoulette({ cast: CAST, winner: 'kylian', pool: ['napoleon', 'stalin', 'ivan', 'caligula', 'nero', 'dracula'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Футболия: облёт стадиона и города
S(st(2), st(3), () => { const { s, cam } = base(); DAY(s); const St = street(s, { signs: false }); const sd = stadium(); sd.position.set(0, 0, -95); s.add(sd);
  return { s, cam, u(lt) { St.u(lt); ck(cam, lt, [[0, [2, 30, 30], [0, 6, -90], 44], [3.6, [1, 9, 14], [0, 8, -90], 46]]); } }; }, 'futbolia');

// 2. Здесь всё решает футбол: прохожие пасуют мяч на улице
S(st(3), st(4), () => { const { s, cam } = base(); DAY(s); const St = street(s); const P = [folk(0), folk(1), folk(2), folk(4)]; P.forEach((p, i) => { p.root.position.set([-1.6, 1.4, -.4, 2.2][i], 0, [-2, -1, -4.5, -5][i]); s.add(p.root); });
  const B = ball(); s.add(B);
  return { s, cam, u(lt) { St.u(lt); const seq = [0, 1, 2, 3, 0], k = lt / .55, i = Math.min(3, Math.floor(k)), f = k - i, a = P[seq[i]].root.position, b = P[seq[i + 1]].root.position;
    B.position.set(lerp(a.x, b.x, f), .11 + Math.sin(f * Math.PI) * .7, lerp(a.z, b.z, f) + .3); B.rotation.x += .2;
    P.forEach((p, j) => { p.root.rotation.y = Math.atan2(B.position.x - p.root.position.x, B.position.z - p.root.position.z); p.pose.yaw = 0; p.live(lt, 0, j); p.setFace({ smile: .5 }); const kick = seq[i] === j && f < .2; p.legs[1].rotation.x = kick ? -1.0 : 0; });
    ck(cam, lt, [[0, [3.2, 1.6, 4.5], [0, .9, -3], 46], [2.0, [-2.2, 1.5, 4.2], [0, .9, -3], 48]], 0); } }; }, 'football');

// 3. Вместо денег — наклейки: прилавок, ты отсчитываешь наклейки за хлеб
S(st(4), st(5), () => { const { s, cam } = base({ env: .5 }); INDOOR(s); room(s, { w: 4, d: 4, wp: '#a87a4a' }); const ct = mesh(new THREE.BoxGeometry(3, 1, .7), M('#ffffff', { map: plankTex(2, 1, [140, 96, 60]) }), 0, .5, -.6); s.add(ct);
  const pb = priceBoard(); pb.position.set(0, 2.0, -1.98); s.add(pb); const L = new THREE.PointLight('#fff0d8', 4, 6, 1.4); L.position.set(.5, 2.4, .8); s.add(L);
  const sel = folk(3); sel.root.position.set(.1, 0, -1.4); s.add(sel.root); const br = mesh(new THREE.CapsuleGeometry(.09, .3, 6, 12), M('#c88a3a', { roughness: .6 }), -.5, 1.1, -.5); br.rotation.z = Math.PI / 2; s.add(br);
  const ss = []; for (let i = 0; i < 6; i++) { const k = sticker(i, 2.2); k.rotation.x = -Math.PI / 2; s.add(k); ss.push(k); }
  return { s, cam, u(lt) { sel.live(lt, 0, 3); sel.look = [0, -.4]; sel.setFace({ smile: .4 });
    ss.forEach((k, i) => { const d = clamp((lt - i * .3) / .25); k.position.set(.15 + i * .02 + (1 - d) * .1, 1.005 + i * .002 + (1 - eo(d)) * .15, -.35 + (1 - d) * .4); k.rotation.z = (hash(i) - .5) * .5; k.visible = lt > i * .3; });
    ck(cam, lt, [[0, [.45, 1.6, .5], [.2, 1.0, -.4], 44], [2.2, [.3, 1.35, 0], [.22, 1.0, -.38], 40]], 0); } }; }, 'stickers');

// 4. Вместо гимна — гул стадиона: стадион, толпа с поднятыми руками
S(st(5), st(6), () => { const { s, cam } = base(); DAY(s); const sd = stadium({ poster: false }); s.add(sd);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [0, 14, 8], [12, 8, -14], 56], [2.0, [3, 12, 6], [14, 7, -8], 58]], 0); sd.rotation.y = lt * .02; shake(cam, lt, .1, .03, 1.5); } }; }, 'anthem');

// 5. На каждой стене его портрет
S(st(6), st(7), () => { const { s, cam } = base(); DAY(s); const St = street(s, { signs: false }); const P = poster(3.2); P.position.set(-6.25, 4.6, 0); P.rotation.y = Math.PI / 2; s.add(P);
  return { s, cam, u(lt) { St.u(lt); ck(cam, lt, [[0, [2.5, 1.6, 10], [-6.25, 5.2, 0], 46], [1.6, [0, 3.6, 3], [-6.25, 5.2, 0], 40], [3.4, [-3.0, 5.4, .6], [-6.25, 5.8, 0], 40]], 0); } }; }, 'portrait');

// 6. Так здесь и здороваются: двое встречаются и скрещивают руки
S(st(7), st(8), () => { const { s, cam } = base(); DAY(s); const St = street(s); const A = folk(1), B = folk(4); A.root.position.set(-.6, .15, 0); A.root.rotation.y = Math.PI / 2; B.root.position.set(.6, .15, 0); B.root.rotation.y = -Math.PI / 2; s.add(A.root); s.add(B.root);
    return { s, cam, u(lt) { St.u(lt); [A, B].forEach((p, i) => { const k = eo(clamp((lt - .45) / .3)); cross(p, k); p.pose.pitch = Math.sin(clamp((lt - .7) / .3) * Math.PI) * .3; p.live(lt, 0, i + 2); p.setFace({ smile: .4 }); p.look = [i ? -.3 : .3, 0]; });
    A.root.position.set(-4.4, .15, .45); A.root.rotation.y = Math.PI; B.root.position.set(-4.4, .15, -.45); B.root.rotation.y = 0;
    ck(cam, lt, [[0, [-1.6, 1.6, 1.0], [-4.4, 1.2, 0], 54], [1.1, [-1.8, 1.55, .6], [-4.4, 1.25, 0], 52]], 0); } }; }, 'greet');

// 7. И есть одно правило: знак «36»
S(st(8), st(9), () => { const { s, cam } = base(); DAY(s); const St = street(s, { signs: [0] });
  return { s, cam, u(lt) { St.u(lt); ck(cam, lt, [[0, [1.5, 1.5, 4.5], [3.7, 2.6, 0], 46], [1.4, [2.8, 2.2, 2.0], [3.7, 2.75, 0], 40]], 0); } }; }, 'rule');

// 8. Правило крупно: плакат, красный свет
S(st(9), st(10), () => { const { s, cam } = base(); DAY(s); const St = street(s, { signs: false }); const P = poster(3.2, { t1: 'НЕ БЕГАЙ', t2: 'БЫСТРЕЕ МЕНЯ' }); P.position.set(-6.25, 4.6, 0); P.rotation.y = Math.PI / 2; s.add(P);
  return { s, cam, u(lt) { St.u(lt); ck(cam, lt, [[0, [-1.4, 4.4, 1.4], [-6.25, 5.6, 0], 50], [2.8, [-2.6, 4.9, .6], [-6.25, 5.9, 0], 46]], 0); hand(cam, lt); } }; }, 'rule2');

// 9. 36 км/ч: диктатор проносится по полю
S(st(10), st(11), () => { const { s, cam } = base(); DAY(s); const sd = stadium({ poster: false }); s.add(sd); const K = cardFig(1.9); s.add(K); const Ln = lines(s, 30);
  return { s, cam, u(lt) { const x = lerp(-14, 14, (lt % 1.7) / 1.7); K.position.set(x, 1.4, 2); K.rotation.z = -.12; K.position.y = 1.4 + Math.abs(Math.sin(lt * 14)) * .15;
    cam.position.set(x * .35, 2.2, 7); cam.lookAt(K.position.x, 2.4, 2); cam.fov = 40; cam.updateProjectionMatrix(); } }; }, 'fast');

// 10. Вся страна ходит медленно
S(st(11), st(12), () => { const { s, cam } = base(); DAY(s); const St = street(s); const P = []; for (let i = 0; i < 7; i++) { const p = folk(i + 3); p.root.position.set(i % 2 ? 4.3 : -4.3, .15, -2 - i * 2.4); p.root.rotation.y = i % 2 ? Math.PI : 0; s.add(p.root); P.push(p); }
  return { s, cam, u(lt) { St.u(lt); P.forEach((p, i) => { p.root.position.z = -2 - i * 2.4 + (i % 2 ? -1 : 1) * lt * .15; walk(p, lt, 1.6, i, .22); p.live(lt, 0, i + 5); p.setFace({ lidAdd: .25 }); });
    ck(cam, lt, [[0, [-2.4, 1.4, 3], [-4.3, 1.2, -6], 46], [3.4, [-2.2, 1.6, 1.8], [-4.3, 1.2, -8], 44]], 0); } }; }, 'slow');

// 11. Даже автобусы
S(st(12), st(13), () => { const { s, cam } = base(); DAY(s); const St = street(s); const Bs = bus(); s.add(Bs); const pg = folk(5); pg.root.position.set(4.3, .15, -2); s.add(pg.root);
  return { s, cam, u(lt) { St.u(lt); Bs.position.set(1.7, 0, -4 + lt * .3); Bs.userData.wh.forEach(w => w.rotation.x = lt * .6); walk(pg, lt, 1.6, 0, .2); pg.root.position.z = -2 + lt * .32; pg.live(lt, 0, 8);
    ck(cam, lt, [[0, [-1.8, 1.4, 6], [1.5, 1.6, -2], 46], [.9, [-1.6, 1.4, 5.6], [1.5, 1.6, -1.6], 46]], 0); } }; }, 'bus');

// 12. Сосед Петя опаздывал: смотрит на часы
S(st(13), st(14), () => { const { s, cam } = base(); DAY(s); const St = street(s); const p = petya(); p.root.position.set(-4.3, .15, 0); s.add(p.root);
  return { s, cam, u(lt) { St.u(lt); p.pose.pitch = .3; p.pose.yaw = 0; p.live(lt, 0, 2); p.look = [.1, -.5]; p.setFace({ browUp: .8, smile: -.2 }); p.arms[1].sh.rotation.set(-1.3, .5, -.2); p.arms[1].el.rotation.x = -1.2;
    if (lt > 1.2) { p.pose.pitch = 0; p.look = [.6, 0]; p.setFace({ browUp: 1, mouth: .3 }); }
    ck(cam, lt, [[0, [-2.8, 1.5, 2.2], [-4.3, 1.5, 0], 44], [1.9, [-3.2, 1.6, 1.5], [-4.3, 1.55, 0], 40]], 0); } }; }, 'petya');

// 13. И побежал
S(st(14), st(15), () => { const { s, cam } = base(); DAY(s); const St = street(s); const p = petya(); s.add(p.root);
  return { s, cam, u(lt) { St.u(lt); p.root.position.set(-4.3, .15, -lt * 7); runPose(p, lt, 18); p.live(lt, 0, 2); p.setFace({ browUp: 1, mouth: .5 });
    ck(cam, lt, [[0, [-3.0, 1.1, 2.5], [-4.3, 1.0, -2], 50], [.8, [-3.2, 1.0, 1.0], [-4.3, 1.0, -4.5], 54]], 0); } }; }, 'run1');

// 14. Камера мигнула: 37
S(st(15), st(16), () => { const { s, cam } = base(); DAY(s); const St = street(s); const C = speedCam(); C.position.set(-3.4, .15, -2); C.rotation.y = .5; s.add(C); const p = petya(); s.add(p.root);
  return { s, cam, u(lt) { St.u(lt); const z = 8 - lt * 10.3; p.root.position.set(-4.3, .15, z); p.root.rotation.y = Math.PI; runPose(p, lt, 18); p.root.rotation.x = .18; p.live(lt, 0, 2); p.setFace({ browUp: 1, mouth: .5 });
    const passed = lt > .55; C.userData.set(passed ? '37' : String(Math.min(37, Math.floor(20 + lt * 30))), passed && lt < .75 ? 1 - (lt - .55) / .2 : 0, passed);
    ck(cam, lt, [[0, [-1.0, 3.0, 1.2], [-3.4, 3.4, -2], 44], [1.0, [-1.6, 3.2, .4], [-3.4, 3.4, -2], 38], [3.3, [-2.2, 3.3, -.4], [-3.4, 3.35, -2], 32]], 0); shake(cam, lt, .55, .05, .3); } }; }, 'cam37');

// 15. Утром Петю отправили в запас: записка на двери
S(st(16), st(17), () => { const { s, cam } = base({ env: .5 }); INDOOR(s); room(s, { w: 3, d: 3, wp: '#7a8a6a' }); const d = door(); d.position.set(0, 0, -1.48); s.add(d); const n = notice(); n.position.set(-.05, 1.35, -1.39); n.rotation.z = .04; s.add(n);
  const sh = mesh(new THREE.PlaneGeometry(.6, .4), new THREE.MeshStandardMaterial({ color: '#e8d040', roughness: .9, side: THREE.DoubleSide }), .2, .02, -1.1, false); sh.rotation.x = -Math.PI / 2; s.add(sh);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [.6, 1.5, .8], [0, 1.3, -1.4], 46], [2.7, [.1, 1.38, -.55], [-.05, 1.35, -1.4], 40]], 0); } }; }, 'zapas');

// 16. Сидит на скамейке у стадиона. Каждый день.
S(st(17), st(18), () => { const { s, cam } = base(); DAY(s); const sd = stadium(); sd.position.set(0, 0, -40); s.add(sd); const gnd = mesh(new THREE.PlaneGeometry(200, 200), M('#7aa85a'), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const B = bench(); B.position.set(0, 0, -5); s.add(B); const p = petya(); p.sit(.47); p.root.position.x = .1; p.root.position.z = -5.05; s.add(p.root);
  const vest = mesh(new THREE.CylinderGeometry(.3, .33, .45, 16, 1, true), M('#e8e030', { roughness: .8, side: THREE.DoubleSide }), 0, 1.0, 0); p.root.add(vest);
  const pig = []; for (let i = 0; i < 3; i++) { const g = new THREE.Group(); g.add(mesh(new THREE.SphereGeometry(.09, 12, 8), M('#8a8a96')).translateY(.1)); g.add(mesh(new THREE.SphereGeometry(.05, 10, 8), M('#6a6a7a'), .08, .17, 0)); g.position.set(-.8 + i * .7, 0, -4.2 + hash(i) * .5); s.add(g); pig.push(g); }
  return { s, cam, u(lt) { p.pose.pitch = .25; p.live(lt, 0, 2); p.setFace({ smile: -.4, lidAdd: .3 }); p.look = [0, -.3]; p.arms[0].sh.rotation.x = -.5; p.arms[1].sh.rotation.x = -.5;
    pig.forEach((g, i) => { g.position.x += Math.sin(lt * 3 + i) * .002; g.rotation.y = Math.sin(lt * 2 + i) * .8; g.children[1].position.y = .17 - Math.abs(Math.sin(lt * 6 + i)) * .06; });
    ck(cam, lt, [[0, [2.6, 1.3, -1.0], [0, .9, -5], 46], [2.9, [1.2, 1.2, -2.4], [0, 1.0, -5], 42]], 0); } }; }, 'bench');

// 17. Сегодня ты проспал: будильник
S(st(18), st(19), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, .9); room(s, { w: 4, d: 4 }); const bd = bed(); bd.position.set(-.6, 0, -1); s.add(bd); const c = clock(); c.position.set(.35, .62, -1.6); c.scale.setScalar(1.4); s.add(c);
  const nt = mesh(new THREE.BoxGeometry(.5, .45, .5), M('#8a5a3a'), .35, .225, -1.6); s.add(nt); const y = you(); y.root.rotation.x = -Math.PI / 2; y.root.position.set(-.6, .72, -.1); s.add(y.root);
  const bl = mesh(new THREE.BoxGeometry(.85, .3, 1.4), M('#c4302a', { roughness: 1 }), -.6, .82, -.75); s.add(bl); const sun = new THREE.SpotLight('#fff0c8', 25, 10, .5, .5, 1); sun.position.set(2, 3, 1); sun.target.position.set(-.5, .5, -1.4); s.add(sun); s.add(sun.target);
  return { s, cam, u(lt) { c.userData.set(8, 57); c.rotation.z = Math.sin(lt * 60) * .06; c.position.x = .35 + Math.sin(lt * 50) * .006; y.live(lt, 0, 3); y.setFace({ browUp: lt > .5 ? 1 : 0, blink: lt < .5 ? 1 : 0, mouth: lt > .5 ? .5 : 0 });
    ck(cam, lt, [[0, [.6, .9, -.9], [.35, .7, -1.6], 40], [.6, [.5, .95, -1.0], [.35, .72, -1.6], 38], [.7, [-.1, 1.6, -.6], [-.6, .9, -1.65], 46], [1.3, [-.2, 1.5, -.75], [-.6, .9, -1.65], 44]], 0); shake(cam, lt, .65, .05, .3); } }; }, 'alarm');

// 18. До начала смены — три минуты: ты натягиваешь кроссовок, таймер
S(st(19), st(20), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, .9); room(s, { w: 4, d: 4 }); const d = door(); d.position.set(0, 0, -1.98); s.add(d); const y = you(); y.root.position.set(.3, 0, -.9); s.add(y.root);
  return { s, cam, u(lt) { y.pose.pitch = .5; y.live(lt, 0, 4); y.look = [0, -.6]; y.armsFront(-.9, -.8); y.legs[1].rotation.x = -.9 + Math.sin(lt * 20) * .1; y.root.rotation.y = Math.sin(lt * 9) * .05;
    ck(cam, lt, [[0, [1.4, 1.3, .6], [.3, .7, -.9], 48], [1.5, [1.1, 1.0, .3], [.3, .6, -.9], 46]], 0); } }; }, 'timer');

// 19. Ты оглядываешься. Улица пустая.
S(st(20), st(21), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.position.set(-4.3, .15, 0); y.root.rotation.y = Math.PI; s.add(y.root);
  return { s, cam, u(lt) { St.u(lt); y.pose.yaw = lt < .9 ? lerp(0, 1.0, eo(lt / .4)) : lerp(1.0, -1.0, eo((lt - .9) / .4)); y.live(lt, 0, 6); y.setFace({ browUp: .4 });
    ck(cam, lt, lt < 1.2 ? [[0, [-3.2, 1.7, 2.2], [-4.3, 1.5, -1], 48], [1.2, [-3.4, 1.7, 2.0], [-4.3, 1.5, -1], 46]] : [[1.2, [-1.0, 7, 6], [-2, 0, -14], 50], [2.2, [-1.2, 6.5, 5], [-2, 0, -14], 48]], 0); } }; }, 'look');

// 20. И ты бежишь
S(st(21), st(22), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.rotation.y = Math.PI; s.add(y.root);
  return { s, cam, u(lt) { St.u(lt); const z = -lt * 5; y.root.position.set(-4.3, .15, z); runPose(y, lt, 15); y.root.rotation.x = -.18; y.root.rotation.y = Math.PI; y.live(lt, 0, 6); y.setFace({ browUp: .6, mouth: .4 });
    ck(cam, lt, [[0, [-4.0, .6, z - 3], [-4.3, 1.2, z], 50], [.8, [-3.8, .7, z - 3.2], [-4.3, 1.2, z], 52]], 0); } }; }, 'run2');

// 21. Быстрее. Ещё быстрее. Камера скорости считает: 32…35…36
S(st(22), st(23), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.rotation.y = Math.PI; s.add(y.root); const C = speedCam(); C.position.set(-2.8, .15, -16); C.rotation.y = Math.PI; s.add(C); const Ln = lines(s, 40);
  return { s, cam, u(lt) { St.u(lt); const z = -lt * 8; y.root.position.set(-4.3, .15, z); runPose(y, lt, 20); y.root.rotation.x = .22; y.live(lt, 0, 6); y.setFace({ browUp: 1, mouth: .6 });
    C.userData.set(String(Math.min(36, 28 + Math.floor(lt * 5))), 0, lt > 1.4); Ln.userData.u(lt, cam.position, 40);
    ck(cam, lt, [[0, [-4.3, 1.4, z - 4.5], [-4.3, 1.2, z], 54], [1.7, [-4.0, 1.3, z - 3.6], [-4.3, 1.2, z], 60]], 0); run(cam, lt); } }; }, 'faster');

// 22. Сзади топот бутс: фигура далеко сзади, быстро растёт
S(st(23), st(24), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const K = cardFig(1.9); s.add(K);
  return { s, cam, u(lt) { St.u(lt); const z = lerp(-60, -8, eio(clamp(lt / 1.45))); K.position.set(-4.0, .15 + Math.abs(Math.sin(lt * 16)) * .12, z); K.lookAt(cam.position.x, K.position.y, cam.position.z);
    ck(cam, lt, [[0, [-4.6, .35, -1], [-4.0, 1.0, -40], 40], [1.45, [-4.6, .32, -1.2], [-4.0, 1.0, -8], 44]], 0); run(cam, lt, .5); } }; }, 'boots');

// 23. Догоняет. Легко. — бежит рядом, руки скрещены
S(st(24), st(25), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.rotation.y = Math.PI; s.add(y.root); const K = cardFig(1.9); s.add(K); const Ln = lines(s, 30);
  return { s, cam, u(lt) { St.u(lt); const z = -lt * 8; y.root.position.set(-4.6, .15, z); runPose(y, lt, 20); y.root.rotation.x = .22; y.live(lt, 0, 6); y.setFace({ browUp: 1, mouth: .7 });
    K.position.set(-3.6, .15 + Math.abs(Math.sin(lt * 6)) * .04, z + lerp(3, -.3, eo(clamp(lt / .9)))); K.rotation.y = Math.PI / 2; Ln.userData.u(lt, cam.position, 40);
    ck(cam, lt, [[0, [-.6, 1.3, z + .5], [-4.1, 1.2, z], 50], [1.9, [-.8, 1.35, z + .2], [-4.1, 1.2, z], 48]], 0); run(cam, lt, .6); } }; }, 'overtake');

// 24. На плечо ложится рука
S(st(25), st(26), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.position.set(-4.3, .15, -20); y.root.rotation.y = 0; s.add(y.root); const k = CAST.kylian.make(); k.root.position.set(-4.0, .15, -20.6); s.add(k.root);
  return { s, cam, u(lt) { St.u(lt); y.pose.yaw = 0; y.live(lt, 0, 6); y.setFace({ browUp: 1, lidAdd: -.15, mouth: .3 }); y.look = [.4, 0]; const a = eo(clamp((lt - .1) / .5)); k.arms[0].sh.rotation.set(-1.45 * a, 0, -.25 * a); k.arms[0].el.rotation.x = -.25 * a; k.live(lt, 0, 9);
    ck(cam, lt, [[0, [-3.6, 1.5, -18.8], [-4.15, 1.35, -20.2], 46], [1.3, [-3.8, 1.5, -19.2], [-4.15, 1.4, -20.2], 42]], 0); shake(cam, lt, .58, .03); } }; }, 'hand');

// 25. Он стоит рядом. Руки скрещены.
S(st(26), st(27), () => { const { s, cam } = base(); DAWN(s); const St = street(s); const y = you(); y.root.position.set(-4.7, .15, -20); s.add(y.root); const K = cardFig(1.9); K.position.set(-3.85, .15, -20); s.add(K);
  return { s, cam, u(lt) { St.u(lt); y.pose.yaw = .9; y.live(lt, 0, 6); y.setFace({ browUp: 1, lidAdd: -.15, mouth: .2 }); y.look = [.7, 0];
    ck(cam, lt, [[0, [-3.0, 1.2, -15.6], [-4.3, 1.1, -20], 44], [2.3, [-3.6, 1.35, -16.8], [-4.2, 1.2, -20], 40]], 0); } }; }, 'stand');

// 26. И он улыбается: наезд на лицо
S(st(27), END, () => { const { s, cam } = base(); DAWN(s); const St = street(s); const K = cardFig(1.9); K.position.set(-3.85, .15, -20); s.add(K);
  return { s, cam, u(lt) { St.u(lt); ck(cam, lt, [[0, [-3.85, 1.65, -17.6], [-3.85, 1.6, -20], 40], [1.0, [-3.85, 1.74, -18.9], [-3.85, 1.72, -20], 34], [3.5, [-3.85, 1.76, -19.1], [-3.85, 1.74, -20], 32]], 0); hand(cam, lt, 2); } }; }, 'smile');
