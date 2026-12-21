// Серия 13: Робеспьер, Париж 1794. Правило: НЕ ВЫХОДИ БЕЗ КОКАРДЫ.
// Планы по таблице фраз TL (voice_fast.mp3: паузы сжаты до 0,22 с + atempo 1.12; тайминги — по word-timestamps Scribe).
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, horse, candle, barrel, lantern,
  cardFig, street, house, parisStreet, flag, cockade, phrygian, mobCap, bonnet, reverb, bridge, water, notreDame, moon, skyline, tumbrel, listPaper, listTex, breadCard, loaf, basket, quill, bars, scaffold, liberty } from './kit_rb.js';
import { musket } from './kit_pt.js';
import { toonChar, clothTex, stripeTex, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

const TX = ["Один из этих правителей сбежал из клетки! Посмотрим, к кому ты попадёшь сегодня!", "Максимилиан Робеспьер.", "Париж. Тысяча семьсот девяносто четвёртый год.", "Хлеб — по карточкам. Очередь — с ночи.",
  "Слово «месье» опасно. Говори «гражданин».", "На каждой двери висит список. Кто здесь живёт.", "Городом правит один человек.", "Его называют Неподкупный.", "Зелёные очки. Напудренный парик.", "Он не кричит. Он составляет списки.",
  "Новый закон: подозрительным может быть любой.", "Суд даёт только два ответа. Свободен. Или смерть.", "За семь недель лета — 1376 человек.", "Каждое утро по улицам едут телеги.", "И есть одно правило.",
  "Не выходи без кокарды.", "Сине-бело-красный бант. На шляпе. Всегда.", "Забыла первый раз — восемь дней тюрьмы.", "Второй раз — ты подозрительная.", "Твоя соседка, мадам Дюваль, выбежала за хлебом.", "Второй раз. Без кокарды.",
  "Кто-то посмотрел ей вслед. И записал.", "Вечером в её дверь постучали.", "Утром на двери список стал короче.", "Ночь. Ты идёшь через мост.", "Ветер срывает шляпу.", "Кокарда падает в Сену.", "До дома — три улицы.",
  "Сзади — шаги. Ты не оборачиваешься.", "Под фонарём кто-то стоит. Блеснули зелёные очки.", "Дома ты запираешь дверь. Пронесло.", "Ты смотришь в окно.", "Внизу стоит пустая телега.", "Возница поднимает фонарь… и смотрит прямо на твоё окно."];
const TT = [[0.12, 4.75], [4.87, 7.14], [7.18, 10.13], [10.22, 13.15], [13.24, 16.61], [16.67, 19.33], [19.43, 21.07], [21.36, 23.19], [23.3, 25.56], [25.61, 27.99], [28.09, 30.82], [30.95, 34.57], [34.63, 37.93], [38.17, 40.02], [40.28, 41.73], [41.95, 43.71], [43.83, 46.8], [47.07, 49.41], [49.68, 51.67], [51.71, 54.65], [54.7, 56.6], [56.62, 59.05], [59.15, 60.91], [60.97, 63.02], [63.15, 64.75], [65.07, 66.46], [66.52, 68.08], [68.17, 69.73], [69.85, 72.08], [72.34, 75.33], [75.67, 77.85], [77.95, 79.12], [79.24, 81.11], [81.16, 85.22]];
export const TL = TT.map((t, i) => [t[0], t[1], TX[i]]);
export const END = 85.9;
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

/* ---------- персонажи ---------- */
const you = (o = {}) => { const p = toonChar({ skin: '#f4d2b4', shirtTex: clothTex('#6a2a2a'), collar: '#f0e8d8', robe: '#5a2424', apron: '#e8e0d0', pants: '#4a2020', shoes: '#2a1a12', hair: 'bun', hairCol: '#5a3420',
  face: { eyeR: 33, lid: .15, brow: -.05, browCol: '#4a2a18', mouthW: 11, smile: .1, freckles: true, blush: 'rgba(230,110,90,.45)' } }); if (o.hat !== false) { const b = bonnet(p, o.cock !== false); p.hat = b.hat; p.ck = b.ck; } return p; };
const duval = () => { const p = toonChar({ skin: '#f0c8a8', shirtTex: clothTex('#5a5a6a'), collar: '#e8e4d8', robe: '#3e3e4c', apron: '#ddd6c6', pants: '#3a3a44', shoes: '#2a1a12', hair: 'bun', hairCol: '#c8c4bc',
  face: { eyeR: 28, lid: .3, brow: .05, browCol: '#a8a49c', mouthW: 11, smile: .05, wrinkles: true } }); mobCap(p); return p; };
const guard = (i = 0) => { const p = toonChar({ skin: ['#f0c8a0', '#e4b890'][i % 2], shirt: '#24357a', robe: '#24357a', trim: '#c41a24', buttons: '#d8b040', collar: '#c41a24', pants: '#efece4', shoes: '#141210', hat: 'bicorne', hatCol: '#141214', hair: 'short', hairCol: '#2a1a12',
  face: { eyeR: 26, lid: .5, brow: .35, browCol: '#2a1a12', mustache: i % 2 ? '#2a1a12' : null, mouthW: 11, smile: -.2 } }); const m = musket(); m.position.set(.05, -.05, .04); m.rotation.z = -.35; p.arms[1].hand.add(m); p.musket = m; return p; };
const FC = ['#8a6a4a', '#6a5a4a', '#4a5a6a', '#7a4a3a', '#5a6a4a', '#8a7a5a'];
const folk = (i = 0, o = {}) => { const fem = i % 3 === 1; const p = toonChar({ skin: ['#f0c8a0', '#e8b890', '#f4d0aa'][i % 3], shirtTex: clothTex(fem ? ['#7a5a6a', '#5a6a7a', '#8a6a4a'][i % 3] : '#e8e0d0'), collar: '#e8e0d0', robe: fem ? FC[i % 6] : (i % 2 ? FC[i % 6] : null), apron: fem ? '#e0d8c8' : null,
  pantsTex: fem ? null : (i % 2 ? stripeTex('#f2f0ea', '#b01a1c', 16) : null), pants: '#4a443c', shoes: '#2a1a12', hair: fem ? 'bun' : 'short', hairCol: ['#6a4a2a', '#3a2a1a', '#8a6a4a', '#2a1a12'][i % 4], hat: !fem && i % 4 === 2 ? 'bicorne' : null, hatCol: '#2a2420',
  face: { eyeR: 28 + hash(i) * 5, lid: .2 + hash(i + 1) * .25, brow: -.1 + hash(i + 2) * .2, browCol: '#3a2a1a', mustache: !fem && i % 5 === 3 ? '#3a2a1a' : null, mouthW: 11, wrinkles: i % 4 === 3 } });
  if (o.cap !== false) { if (fem) mobCap(p); else if (i % 4 !== 2) phrygian(p); } return p; };
const judge = (i = 0) => toonChar({ skin: ['#f0c8a8', '#e8bc98', '#f4d0b0'][i % 3], shirt: '#141418', robe: '#141418', trim: '#c41a24', collar: '#f4f0e8', hat: 'bicorne', hatCol: '#0c0c0e', hair: 'short', hairCol: '#d8d8dc',
  face: { eyeR: 25, lid: .55, brow: .3, browCol: '#8a8a90', mouthW: 10, smile: -.3, wrinkles: true } });
const coach = () => toonChar({ skin: '#e0b48c', bulk: 1.15, shirtTex: clothTex('#3a3026'), collar: '#2a241c', robe: '#2a241c', pants: '#2a2620', shoes: '#141210', hat: 'kolpak', hatCol: '#1a1612', furCol: '#2a221a', hair: 'short', hairCol: '#2a1a12',
  face: { eyeR: 24, lid: .55, brow: .4, browCol: '#1a120c', mustache: '#2a1a12', mouthW: 12, smile: -.1, stubble: true, wrinkles: true } });
const walkLegs = (p, t, sp = 7, a = .4) => { const w = Math.sin(t * sp) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; };

/* ---------- свет ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .45) * .6; if (o.bg) s.background = new THREE.Color(o.bg);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .02, 500); return { s, cam }; }
const GREY = s => { sky(s, '#3a4258', '#8a8c96', '#c0b0a0'); s.fog = new THREE.Fog('#a8a4a0', 30, 110); return dayLights(s, { pos: [8, 16, 12], si: 1.4, hi: .95, sun: '#ece4d8', sky: '#a8b0c4', ground: '#5a5048' }); };
const DAWN = s => { sky(s, '#2a3048', '#8a6a6a', '#d89a7a'); s.fog = new THREE.Fog('#b89a8a', 18, 80); return dayLights(s, { pos: [-14, 6, -20], si: 1.3, hi: .8, sun: '#ffb890', sky: '#8a90b0', ground: '#4a4040' }); };
const EVE = s => { sky(s, '#0e1220', '#3a2a3a', '#7a4a3a'); s.fog = new THREE.Fog('#2a2228', 12, 60); return dayLights(s, { pos: [-10, 5, -14], si: .6, hi: .5, sun: '#ff9a6a', sky: '#4a4a6a', ground: '#1a1414' }); };
function NIGHT(s, o = {}) { sky(s, '#020308', '#0a1020', '#141c30'); s.fog = new THREE.Fog(o.fogc || '#0c1222', o.near ?? 14, o.far ?? 70); s.add(new THREE.HemisphereLight('#4a5a8a', '#06060a', o.hemi ?? .55));
  const m = new THREE.DirectionalLight('#9ab0e0', o.moon ?? .55); m.position.set(-10, 18, -12); m.castShadow = true; m.shadow.mapSize.set(1024, 1024); const c = m.shadow.camera; c.left = c.bottom = -20; c.right = c.top = 20; s.add(m); return m; }
function INDOOR(s, k = 1, col = '#ffae55') { s.background = new THREE.Color('#0a0706'); s.add(new THREE.HemisphereLight('#5a4a3a', '#100a08', .45 * k)); const l = new THREE.PointLight(col, 14 * k, 12, 1.4); l.position.set(.8, 2.2, 1.5); l.castShadow = true; s.add(l); return l; }
function room(s, o = {}) { const wm = M('#ffffff', { map: plankTex(4, 2, o.col || [92, 66, 48]), roughness: .9 }); const bk = mesh(new THREE.PlaneGeometry(12, 5), M(o.wall || '#6a5a4a', { roughness: .95 }), 0, 2.5, -2, false); s.add(bk);
  const fl = mesh(new THREE.PlaneGeometry(12, 12), wm, 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl); return { bk, fl }; }
// стена с дверью и списком (крупные планы)
function doorWall(s, o = {}) { const g = new THREE.Group(); const wl = mesh(new THREE.PlaneGeometry(8, 6), M(o.wall || '#d4c8b0', { roughness: .95 }), 0, 3, 0, false); g.add(wl);
  const dr = mesh(new THREE.BoxGeometry(1.3, 2.5, .08), M('#ffffff', { map: plankTex(1, 1, [70, 44, 28]), roughness: .8 }), 0, 1.25, .04); g.add(dr); const fr = mesh(new THREE.BoxGeometry(1.5, 2.65, .06), M('#c8bca4'), 0, 1.3, .01); g.add(fr);
  g.add(mesh(new THREE.SphereGeometry(.04, 10, 8), M('#b89a50', { metalness: .8, roughness: .3 }), .45, 1.2, .1)); const lp = listPaper(o.list || {}, .62); lp.position.set(1.15, 1.6, .02); g.add(lp);
  const kn = mesh(new THREE.TorusGeometry(.07, .015, 8, 16), M('#8a7a50', { metalness: .8, roughness: .35 }), 0, 1.55, .1); g.add(kn); s.add(g); return { g, lp, dr }; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });

// 0. Рулетка
S(0, st(2), () => buildRoulette({ cast: CAST, winner: 'robes', pool: ['napoleon', 'stalin', 'ivan', 'mao', 'caligula', 'nero', 'dracula', 'peter', 'kylian'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Париж, 1794: пролёт над улицей с флагами к Нотр-Даму
S(st(2), st(3), () => { const { s, cam } = base(); GREY(s); const F = parisStreet(s, { len: 70, flags: true, shops: ['BOULANGERIE', 'VINS', 'CAFÉ'] }).filter(x => x.userData.wave); const nd = notreDame('#5a5c68'); nd.position.set(0, 0, -78); s.add(nd); skyline(s, -64, 30, '#6a6a74');
  return { s, cam, u(lt) { F.forEach((f, i) => f.userData.wave(lt + i)); ck(cam, lt, [[0, [1.5, 9, 30], [0, 7, -40], 46], [2.95, [.8, 6.5, 16], [0, 7, -50], 46]], 0); } }; }, 'paris');

// 2. Хлеб — по карточкам. Очередь — с ночи: очередь у булочной на рассвете, потом карточка в руке
S(st(3), st(4), () => { const { s, cam } = base(); DAWN(s); parisStreet(s, { len: 50, shops: ['BOULANGERIE'], seed: 3 }); const Q = [0, 1, 2, 3, 4, 5, 6].map(i => { const p = folk(i); p.root.position.set(-2.9 + (hash(i) - .5) * .15, 0, 4 - i * .85); p.root.rotation.y = 0; s.add(p.root); return p; });
  const bc = breadCard(.3); s.add(bc); const lp = lantern(true); lp.position.set(-2.4, 2.2, 5); s.add(lp);
  return { s, cam, u(lt) { Q.forEach((p, i) => { p.live(lt, 0, i); p.pose.pitch = .1; }); const q = Q[1]; q.arms[1].sh.rotation.set(-1.1, 0, -.2); q.arms[1].el.rotation.set(-.6, 0, 0); const hp = new THREE.Vector3(); q.arms[1].hand.getWorldPosition(hp); bc.position.set(hp.x - .02, hp.y + .1, hp.z + .12); bc.rotation.set(-.2, .2, 0);
    if (lt < 1.55) ck(cam, lt, [[0, [-.6, 1.7, 7.5], [-2.9, 1.5, 1], 44], [1.55, [-.9, 1.6, 6.5], [-2.9, 1.5, 2], 42]], 0);
    else ck(cam, lt, [[1.55, [hp.x + .25, hp.y + .35, hp.z + .8], [hp.x - .02, hp.y + .1, hp.z + .12], 38], [2.93, [hp.x + .18, hp.y + .25, hp.z + .62], [hp.x - .02, hp.y + .1, hp.z + .12], 34]], 0); } }; }, 'bread');

// 3. Слово «месье» опасно. Говори «гражданин»: двое на улице, один в красном колпаке
S(st(4), st(5), () => { const { s, cam } = base(); GREY(s); parisStreet(s, { len: 40, seed: 5 }); const a = folk(0), b = folk(2, { cap: false }); a.root.position.set(-.5, 0, 0); a.root.rotation.y = .9; b.root.position.set(.55, 0, 0); b.root.rotation.y = -.9; s.add(a.root); s.add(b.root);
  return { s, cam, u(lt) { a.live(lt, lt > 1.9 ? .8 : 0, 1); b.live(lt, lt < 1.6 ? .7 : 0, 2); b.setFace({ browUp: lt > 1.6 ? 1 : 0 }); a.setFace({ brow: lt < 1.9 ? .5 : .2 }); if (lt > 1.6) { a.arms[1].sh.rotation.set(-1.4, 0, -.2); a.arms[1].el.rotation.set(-.3, 0, 0); }
    ck(cam, lt, [[0, [.5, 1.6, 3.6], [0, 1.45, 0], 42], [3.3, [.3, 1.55, 3.0], [0, 1.5, 0], 40]], 0); } }; }, 'citizen');

// 4. На каждой двери висит список: наезд на лист у двери
S(st(5), st(6), () => { const { s, cam } = base(); GREY(s); const D = doorWall(s, { wall: '#a89c84' });
  return { s, cam, u(lt) { ck(cam, lt, [[0, [-.4, 1.6, 4.2], [.3, 1.4, 0], 42], [1.3, [.6, 1.6, 2.0], [1.0, 1.55, 0], 40], [2.66, [1.1, 1.62, 1.0], [1.15, 1.6, 0], 36]], 0); } }; }, 'list');

// 5. Городом правит один человек: толпа расступается, по центру улицы идёт он
S(st(6), st(7), () => { const { s, cam } = base(); GREY(s); const F = parisStreet(s, { len: 60, flags: true, seed: 7 }).filter(x => x.userData.wave); const P = cardFig(1.85); s.add(P);
  const C = []; for (let i = 0; i < 10; i++) { const p = folk(i); const sd = i % 2 ? 1 : -1; p.root.position.set(sd * (1.9 + hash(i) * .5), 0, 6 - Math.floor(i / 2) * 2.2); p.root.rotation.y = -sd * Math.PI / 2; s.add(p.root); C.push(p); }
  return { s, cam, u(lt) { F.forEach((f, i) => f.userData.wave(lt + i)); P.position.set(0, 0, lerp(-6, -3.5, lt / 1.64)); P.userData.walk(lt); C.forEach((p, i) => { p.live(lt, 0, i); p.pose.pitch = .3; p.look = [0, -.5]; });
    ck(cam, lt, [[0, [0, .9, 10], [0, 1.4, -2], 40], [1.64, [0, .85, 8.6], [0, 1.4, -2.5], 38]], 0); } }; }, 'oneman');

// 6. Его называют Неподкупный: средний план, красный контровой
S(st(7), st(8), () => { const { s, cam } = base({ env: .5 }); GREY(s); parisStreet(s, { len: 40, flags: true, seed: 9 }); const P = cardFig(1.85); s.add(P); const rl = new THREE.SpotLight('#ff3020', 60, 12, .6, .5); rl.position.set(-1.5, 3, -3); rl.target = P; s.add(rl);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [.4, 1.1, 4.4], [0, 1.15, 0], 40], [1.83, [.25, 1.2, 3.3], [0, 1.25, 0], 38]], 0); } }; }, 'incorr');

// 7. Зелёные очки. Напудренный парик: лицо крупно, блик на стёклах
S(st(8), st(9), () => { const { s, cam } = base({ env: .5 }); GREY(s); parisStreet(s, { len: 40, seed: 9 }); const P = cardFig(1.85); s.add(P); const e = P.userData.eyes; const gl = glow('#60ff80', .35, 0); gl.position.set(e.x + .03, e.y, .03); s.add(gl);
  return { s, cam, u(lt) { gl.material.opacity = lt > .25 && lt < 1.1 ? Math.sin((lt - .25) / .85 * Math.PI) * .9 : 0; gl.position.x = e.x - .05 + lt * .1;
    if (lt < 1.15) ck(cam, lt, [[0, [e.x + .02, e.y - .02, .75], [e.x, e.y, 0], 34], [1.15, [e.x + .02, e.y - .01, .6], [e.x, e.y, 0], 30]], 0);
    else ck(cam, lt, [[1.15, [e.x - .2, e.y + .12, .75], [e.x + .02, e.y + .1, 0], 34], [2.26, [e.x + .15, e.y + .14, .7], [e.x, e.y + .12, 0], 32]], 0); } }; }, 'glasses');

// 8. Он не кричит. Он составляет списки: стол, свеча, длинный список, перо пишет
S(st(9), st(10), () => { const { s, cam } = base({ env: .4 }); INDOOR(s, .9); room(s, { wall: '#3a3430' }); const P = cardFig(1.85); P.position.set(0, 0, -1.1); s.add(P);
  const tb = mesh(new THREE.BoxGeometry(2.2, .08, 1.1), M('#ffffff', { map: plankTex(2, 1, [86, 56, 36]) }), 0, .8, 0); s.add(tb); for (const x of [-1, 1]) s.add(mesh(new THREE.BoxGeometry(.08, .8, .9), M('#3a2618'), x, .4, 0));
  const lp = mesh(new THREE.PlaneGeometry(.5, 1.4), M('#ffffff', { map: listTex({ names: ['Citoyen MOREAU', 'Citoyen ROUX', 'Citoyenne FAURE', 'Citoyen BLANC', 'Citoyen DUPONT', 'Citoyenne GIRARD', 'Citoyen LEROY'] }), roughness: .9 }), 0, .845, .1, false); lp.rotation.x = -Math.PI / 2; s.add(lp);
  const q = quill(.35); s.add(q); const cd = candle(.25); cd.position.set(-.7, .84, -.2); s.add(cd); const ink = mesh(new THREE.CylinderGeometry(.05, .06, .08, 14), M('#141418', { roughness: .2 }), .6, .88, -.2); s.add(ink);
  return { s, cam, u(lt) { const w = lt * 1.3; q.position.set(-.12 + (w % 1) * .28, .86 + Math.abs(Math.sin(lt * 14)) * .01, .25 - Math.floor(w) * .06); q.rotation.set(-.5, .3, -.5);
    ck(cam, lt, lt < 1.2 ? [[0, [.6, 1.55, 1.6], [0, 1.3, -.5], 40], [1.2, [.45, 1.5, 1.4], [0, 1.35, -.6], 38]] : [[1.2, [.3, 1.2, .8], [0, .84, .15], 38], [2.38, [.15, 1.1, .6], [0, .84, .15], 34]], 0); } }; }, 'lists');

// 9. Новый закон: подозрительным может быть любой: камера скользит по лицам
S(st(10), st(11), () => { const { s, cam } = base(); GREY(s); parisStreet(s, { len: 40, seed: 11 }); const C = []; for (let i = 0; i < 7; i++) { const p = folk(i + 3); p.root.position.set(-2.4 + i * .8, 0, (hash(i) - .5) * .5); s.add(p.root); C.push(p); }
  return { s, cam, u(lt) { C.forEach((p, i) => { p.live(lt, 0, i + 3); p.look = [Math.sin(lt + i) * .3, 0]; p.setFace({ browUp: .4 }); }); const x = lerp(-2.4, 2.4, lt / 2.73);
    ck(cam, lt, [[0, [x - .4, 1.6, 3.2], [x, 1.4, 0], 40], [2.73, [x + .3, 1.6, 3.0], [x, 1.4, 0], 40]], 0); } }; }, 'anyone');

// 10. Суд даёт только два ответа: судьи за красным столом, подсудимый спиной
S(st(11), st(12), () => { const { s, cam } = base({ env: .4 }); INDOOR(s, 1.1); room(s, { wall: '#4a3a34' }); const fl = flag(2.2, 1.4); fl.position.set(-2.2, 3.6, -1.9); fl.rotation.z = 0; s.add(fl);
  const tb = mesh(new THREE.BoxGeometry(3.6, .9, .9), M('#8a1a1c', { roughness: .9 }), 0, .45, -.8); s.add(tb); const J = [0, 1, 2].map(i => { const p = judge(i); p.root.position.set(-1.1 + i * 1.1, 0, -1.4); p.sit(.65); s.add(p.root); return p; });
  const d = folk(1, { cap: false }); d.root.position.set(.1, 0, 1.6); d.root.rotation.y = Math.PI; s.add(d.root); const g2 = guard(0); g2.root.position.set(1.2, 0, 1.4); g2.root.rotation.y = Math.PI; s.add(g2.root);
  return { s, cam, u(lt) { J.forEach((p, i) => { p.live(lt, i === 1 && lt > 1.6 ? .7 : 0, i + 7); p.look = [0, -.1]; }); d.live(lt, 0, 3); g2.live(lt, 0, 4); fl.userData.wave(lt * .4);
    ck(cam, lt, [[0, [.5, 1.6, 4.6], [0, 1.2, -1], 42], [3.6, [.2, 1.5, 3.6], [0, 1.3, -1.2], 40]], 0); shake(cam, lt, 2.45, .025, .2); } }; }, 'court');

// 11. За семь недель лета — 1376 человек: пустая площадь на рассвете, эшафот вдали, статуя Свободы
S(st(12), st(13), () => { const { s, cam } = base(); DAWN(s); s.fog = new THREE.Fog('#a8887a', 10, 70); street(s, 160, 160, { wet: true }); const sf = scaffold(); sf.position.set(0, 0, -34); s.add(sf); const lb = liberty(); lb.position.set(9, 0, -20); s.add(lb);
  for (let i = 0; i < 6; i++) { const f = flag(1.6, 1); f.position.set(-14 + i * 5.6, 6.5, -42); f.rotation.z = 0; s.add(f); s.add(mesh(new THREE.CylinderGeometry(.06, .06, 7), M('#2a2420'), -14 + i * 5.6, 3.5, -42)); }
  skyline(s, -60, 26, '#4a3e48'); const B = []; for (let i = 0; i < 8; i++) { const b = mesh(new THREE.SphereGeometry(.12, 8, 6), new THREE.MeshBasicMaterial({ color: '#0a0808' }), 0, 0, 0, false); b.scale.set(2.2, .5, 1); s.add(b); B.push(b); }
  return { s, cam, u(lt) { B.forEach((b, i) => b.position.set(-10 + ((lt * 3 + i * 3.1) % 22), 14 + Math.sin(lt * 2 + i) * 1.2 + hash(i) * 4, -30 + hash(i + 2) * 8));
    ck(cam, lt, [[0, [-3, 1.4, 14], [0, 3, -34], 40], [3.3, [-1.5, 1.2, 9], [0, 3, -34], 38]], 0); } }; }, 'count');

// 12. Каждое утро по улицам едут телеги: тумбрель с конём, туман
S(st(13), st(14), () => { const { s, cam } = base(); DAWN(s); s.fog = new THREE.Fog('#a08a80', 8, 50); parisStreet(s, { len: 60, seed: 13, wet: true }); const T = tumbrel(); s.add(T); const h = horse('#3a2a22', { opr: false }); s.add(h);
  const R = [0, 1, 2].map(i => { const p = folk(i * 2 + 1, { cap: false }); p.sit(1.3); s.add(p.root); return p; }); const fg = fog(s, '#c8b0a0', 16, 30, 1, .25);
  return { s, cam, u(lt) { const z = -4 + lt * 1.6; T.position.set(0, 0, z); T.userData.roll(lt); h.position.set(0, 0, z + 3.6); R.forEach((p, i) => { p.root.position.set(-.35 + i * .35, 0, z - .6 + i * .5); p.root.rotation.y = Math.PI; p.live(lt, 0, i); p.pose.pitch = .45; });
    ck(cam, lt, [[0, [3.2, .7, z + 7], [0, 1.2, z], 44], [1.85, [2.6, .6, z + 5.5], [0, 1.3, z], 42]], 0); } }; }, 'carts');

// 13. И есть одно правило: он снизу, красный свет
S(st(14), st(15), () => { const { s, cam } = base({ env: .3 }); s.background = new THREE.Color('#140404'); s.add(new THREE.HemisphereLight('#8a2a2a', '#0a0202', .8)); const P = cardFig(1.85); s.add(P); const rl = new THREE.SpotLight('#ff2a1a', 80, 10, .7, .5); rl.position.set(0, -1, 3); rl.target = P; s.add(rl);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [0, .3, 3.2], [0, 1.5, 0], 50], [1.45, [0, .35, 2.6], [0, 1.6, 0], 54]], 0); } }; }, 'rule');

// 14. Не выходи без кокарды: кокарда крутится в темноте
S(st(15), st(16), () => { const { s, cam } = base({ env: .8, bg: '#0a0404' }); s.add(new THREE.HemisphereLight('#ffffff', '#200808', .8)); const kl = new THREE.DirectionalLight('#fff0e0', 1.6); kl.position.set(2, 3, 4); s.add(kl); const C = cockade(.32); s.add(C);
  return { s, cam, u(lt) { const f = eo(clamp(lt / .7)); C.rotation.y = (1 - f) * 9 + Math.sin(lt * 1.5) * .15; C.position.y = lerp(-.4, 0, f); ck(cam, lt, [[0, [0, .05, 2.2], [0, 0, 0], 40], [1.76, [0, .05, 1.8], [0, 0, 0], 38]], 0); shake(cam, lt, .7, .02, .2); } }; }, 'rule2');

// 15. Сине-бело-красный бант. На шляпе. Всегда.: ты поправляешь кокарду
S(st(16), st(17), () => { const { s, cam } = base(); GREY(s); parisStreet(s, { len: 40, seed: 15 }); const y = you(); s.add(y.root);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.look = [.3, .2]; y.setFace({ browUp: .3, smile: .2 }); const k = lt > .9 && lt < 2.2 ? 1 : 0; y.arms[1].sh.rotation.set(lerp(0, -2.6, k), 0, lerp(0, -.5, k)); y.arms[1].el.rotation.set(lerp(0, -1.2, k), 0, 0);
    if (lt < 2.0) ck(cam, lt, [[0, [.6, 1.9, 2.0], [.05, 1.75, 0], 38], [2.0, [.4, 1.88, 1.6], [.05, 1.78, 0], 34]], 0); else ck(cam, lt, [[2.0, [-.2, 1.6, 2.4], [0, 1.45, 0], 40], [2.97, [-.15, 1.6, 2.0], [0, 1.5, 0], 38]], 0); } }; }, 'hat');

// 16. Забыла первый раз — восемь дней тюрьмы: решётка захлопывается
S(st(17), st(18), () => { const { s, cam } = base({ env: .3 }); s.background = new THREE.Color('#060506'); s.add(new THREE.HemisphereLight('#5a5a6a', '#08080a', .4)); const wl = mesh(new THREE.PlaneGeometry(10, 6), M('#ffffff', { map: plankTex(4, 2, [70, 66, 60]), roughness: 1 }), 0, 3, -2.5, false); s.add(wl);
  const fl = mesh(new THREE.PlaneGeometry(10, 10), M('#3a3632', { roughness: 1 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl); const win = mesh(new THREE.PlaneGeometry(.6, .5), E('#9ab0d0', 1.2), 0, 2.4, -2.48, false); s.add(win); const wb = bars(.6, .5, 5); wb.position.set(0, 2.15, -2.45); s.add(wb);
  const sl = new THREE.SpotLight('#b0c4e8', 30, 10, .3, .6); sl.position.set(0, 2.4, -2.3); sl.target.position.set(0, 0, 0); s.add(sl); s.add(sl.target); const y = you(); y.root.position.set(0, 0, -1); y.sit(.45); s.add(y.root); const B = bars(2.2, 2.6, 11); s.add(B);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.pose.pitch = .4; y.setFace({ browUp: -.4, lidAdd: .2, smile: -.3 }); const k = eo(clamp((lt - .3) / .35)); B.position.set(lerp(2.4, 0, k), 0, .8);
    ck(cam, lt, [[0, [.3, 1.4, 3.4], [0, 1.0, -1], 40], [2.34, [.2, 1.35, 2.8], [0, 1.0, -1], 38]], 0); shake(cam, lt, .65, .05, .3); } }; }, 'jail');

// 17. Второй раз — ты подозрительная: твоё имя в списке обводят красным
S(st(18), st(19), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, .9); const tb = mesh(new THREE.BoxGeometry(3, .1, 2), M('#ffffff', { map: plankTex(2, 1, [80, 52, 34]) }), 0, -.05, 0); s.add(tb);
  const N = ['Citoyen MOREAU', 'Citoyenne LEBRUN', 'Citoyen GIRARD', 'Citoyenne DUVAL', 'Citoyen ROUX', 'Citoyenne FAURE', 'Citoyenne (toi)']; const a = listPaper({ names: N }, .9), b = listPaper({ names: N, mark: 6 }, .9); for (const p of [a, b]) { p.rotation.x = -Math.PI / 2; p.position.y = .002; s.add(p); }
  const q = quill(.3); s.add(q);
  return { s, cam, u(lt) { const k = lt > 1.0; a.visible = !k; b.visible = k; const w = clamp((lt - .5) / .6); q.position.set(-.2 + Math.cos(w * 6.3) * .25, .02, .33 + Math.sin(w * 6.3) * .05); q.rotation.set(-.6, .2, -.4);
    ck(cam, lt, [[0, [.2, .9, .9], [0, 0, .15], 38], [1.99, [.05, .6, .6], [0, 0, .28], 34]], 0); } }; }, 'suspect');

// 18. Твоя соседка, мадам Дюваль, выбежала за хлебом: из двери с корзинкой
S(st(19), st(20), () => { const { s, cam } = base(); GREY(s); parisStreet(s, { len: 50, seed: 17, shops: ['BOULANGERIE'] }); const d = duval(); s.add(d.root); const bk = basket(); d.arms[0].hand.add(bk); bk.position.set(0, -.25, .05);
  return { s, cam, u(lt) { const z = -2 + lt * 1.5; d.root.position.set(.5, 0, z); walkLegs(d, lt, 10, .45); d.live(lt, 0, 5); d.setFace({ browUp: .5, mouth: .2 }); d.look = [0, 0]; d.arms[0].sh.rotation.set(-.2, 0, .3);
    ck(cam, lt, lt < 1.6 ? [[0, [2.4, 1.7, z + 4], [.5, 1.3, z], 42], [1.6, [2.0, 1.6, z + 3.4], [.5, 1.3, z], 40]] : [[1.6, [.6, 1.6, z + 1.6], [.5, 1.5, z], 38], [2.94, [.55, 1.62, z + 1.3], [.5, 1.55, z], 34]], 0); } }; }, 'duval');

// 19. Второй раз. Без кокарды: облёт головы — на чепце пусто
S(st(20), st(21), () => { const { s, cam } = base(); GREY(s); parisStreet(s, { len: 50, seed: 17 }); const d = duval(); s.add(d.root);
  return { s, cam, u(lt) { d.live(lt, 0, 5); d.look = [-.4, 0]; const a = lerp(.9, -.5, lt / 1.9); ck(cam, lt, [[0, [Math.sin(a) * 1.9, 2.1, Math.cos(a) * 1.9], [0, 1.75, 0], 38], [1.9, [Math.sin(a) * 1.6, 2.05, Math.cos(a) * 1.6], [0, 1.78, 0], 36]], 0); } }; }, 'nocock');

// 20. Кто-то посмотрел ей вслед. И записал.: глаза в щели ставен, потом перо
S(st(21), st(22), () => { const { s, cam } = base({ env: .4 }); GREY(s); const wl = mesh(new THREE.PlaneGeometry(6, 4), M('#2a2420', { roughness: .95 }), 0, 2, -.9, false); s.add(wl); const sh = new THREE.Group(); for (let i = 0; i < 12; i++) { const sl = mesh(new THREE.BoxGeometry(1.1, .045, .03), M('#3e5a4c'), 0, 1.3 + i * .12, .1); sl.rotation.x = .25; sh.add(sl); } s.add(sh);
  const sp = new THREE.Group(); for (const x of [-1, 1]) sp.add(mesh(new THREE.BoxGeometry(.08, 1.2, .06), M('#2e4a3c'), x * .55, 1.9, .1)); s.add(sp); const w = toonChar({ skin: '#e8c0a0', shirt: '#2a2a2a', hair: 'short', hairCol: '#1a1410', face: { eyeR: 26, lid: .5, brow: .45, browCol: '#1a1410', mouthW: 10 } }); w.root.position.set(0, .3, -.35); s.add(w.root); const wl2 = new THREE.PointLight('#ffd8a0', 1.0, 3); wl2.position.set(.3, 1.9, -.05); s.add(wl2);
  const tb = mesh(new THREE.BoxGeometry(2, .06, 1.2), M('#ffffff', { map: plankTex(2, 1, [80, 52, 34]) }), 0, -10, 0); s.add(tb); const pp = mesh(new THREE.PlaneGeometry(.6, .4), M('#ffffff', { map: ctex(256, 170, (c, W_, H_) => { c.fillStyle = '#e8dcc0'; c.fillRect(0, 0, W_, H_); c.fillStyle = '#2a1a10'; c.font = 'italic 700 34px "Playfair Display", Georgia, serif'; c.fillText('Duval —', 20, 70); c.font = 'italic 600 26px "Playfair Display", Georgia, serif'; c.fillText('sans cocarde.', 30, 120); }), roughness: .9 }), 0, -9.96, 0, false); pp.rotation.x = -Math.PI / 2; s.add(pp); const q = quill(.3); s.add(q);
  return { s, cam, u(lt) { w.live(lt, 0, 9); w.look = [-.6, .1]; w.setFace({ lidAdd: .2 }); if (lt < 1.2) ck(cam, lt, [[0, [.15, 1.88, 1.4], [0, 1.85, 0], 32], [1.2, [.1, 1.87, 1.15], [0, 1.85, 0], 28]], 0);
    else { const k = clamp((lt - 1.4) / .9); q.position.set(-.2 + k * .35, -9.95, .02 + Math.sin(lt * 20) * .01); q.rotation.set(-.6, .3, -.5); ck(cam, lt, [[1.2, [.3, -9.2, .5], [0, -10, 0], 38], [2.43, [.15, -9.35, .35], [0, -10, 0], 34]], 0); } } }; }, 'wrote');

// 21. Вечером в её дверь постучали: двое гвардейцев с фонарём, стук
S(st(22), st(23), () => { const { s, cam } = base({ env: .3 }); EVE(s); const D = doorWall(s, { wall: '#9a8c78' }); const G = [guard(0), guard(1)]; G.forEach((p, i) => { p.root.position.set(-.35 + i * .9, 0, 1.2 + i * .4); p.root.rotation.y = Math.PI; s.add(p.root); });
  const ln = lantern(true); G[1].arms[0].hand.add(ln); ln.position.set(0, -.3, .05); ln.userData.L.intensity = 9;
  return { s, cam, u(lt) { G.forEach((p, i) => p.live(lt, 0, i + 3)); const kn = [.5, .85, 1.2]; const hit = kn.some(t => lt > t && lt < t + .12); G[0].arms[0].sh.rotation.set(-1.6, 0, .2); G[0].arms[0].el.rotation.set(hit ? -.2 : -.9, 0, 0); G[1].arms[0].sh.rotation.set(-.6, 0, .3);
    ck(cam, lt, [[0, [1.6, 1.5, 4.2], [0, 1.4, .3], 42], [1.76, [1.2, 1.5, 3.5], [0, 1.45, .3], 40]], 0); kn.forEach(t => shake(cam, lt, t, .03, .15)); } }; }, 'knock');

// 22. Утром на двери список стал короче
S(st(23), st(24), () => { const { s, cam } = base(); GREY(s); const D = doorWall(s, { wall: '#a89c84', list: { gone: 3, stamp: true } });
  return { s, cam, u(lt) { ck(cam, lt, [[0, [.2, 1.6, 2.6], [.8, 1.45, 0], 40], [2.05, [1.15, 1.6, 1.0], [1.15, 1.58, 0], 34]], 0); } }; }, 'shorter');

// 23. Ночь. Ты идёшь через мост: мост, луна, Нотр-Дам
S(st(24), st(25), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, { far: 120, near: 30 }); water(s); const B = bridge(40, 6, 4.5); s.add(B); const nd = notreDame('#1c2234'); nd.position.set(-8, 0, -70); s.add(nd); moon(s, [14, 40, -100], 7); skyline(s, -58, 30, '#10141e');
  const L = []; for (const x of [-12, 0, 12]) { const r = reverb({ li: 6, range: 9 }); r.position.set(x, 6.2, -2.6); r.rotation.y = 0; s.add(r); s.add(mesh(new THREE.CylinderGeometry(.05, .06, 1.6, 8), M('#141416'), x, 5.3, -2.6)); const rf = glow('#ffb04a', 1.4, .4); rf.position.set(x, -1.5, 0); rf.scale.set(1, 5, 1); s.add(rf); }
  const y = you(); y.root.position.set(0, 4.5, 0); y.root.rotation.y = Math.PI / 2; s.add(y.root);
  return { s, cam, u(lt) { const x = -3 + lt * 1.1; y.root.position.x = x; walkLegs(y, lt, 7, .35); y.live(lt, 0, 2); ck(cam, lt, [[0, [9, 7, 30], [0, 5, -4], 40], [1.6, [6, 6.5, 24], [x, 5, 0], 38]], 0); } }; }, 'bridge');

// 24. Ветер срывает шляпу
S(st(25), st(26), () => { const { s, cam } = base({ env: .3 }); NIGHT(s, { far: 120, near: 30 }); water(s); const B = bridge(40, 6, 4.5); s.add(B); const nd = notreDame('#1c2234'); nd.position.set(-8, 0, -70); s.add(nd); moon(s, [14, 40, -100], 7);
  const r = reverb({ li: 8, range: 9 }); r.position.set(1.5, 6.2, -2.6); s.add(r); const y = you(); y.root.position.set(0, 4.5, 0); y.root.rotation.y = .4; s.add(y.root); const hat = y.hat; const t0 = .35; let detached = false;
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.setFace({ browUp: lt > t0 + .2 ? 1 : 0, mouth: lt > t0 + .2 ? .4 : 0 }); y.look = [lt > t0 + .2 ? -.7 : 0, .4];
    if (lt > t0 && !detached) { detached = true; const wp = new THREE.Vector3(); hat.getWorldPosition(wp); y.head.remove(hat); s.add(hat); hat.position.copy(wp); }
    if (detached) { const k = lt - t0; hat.position.set(.08 - k * 1.8, 6.62 + Math.sin(k * 3) * .4 + k * .3, .1 + k * .6); hat.rotation.set(k * 3, k * 2, k * 5); }
    if (lt > t0 + .2) { y.arms[1].sh.rotation.set(-2.6, 0, -.3); y.arms[1].el.rotation.set(-.3, 0, 0); }
    ck(cam, lt, [[0, [.8, 6.1, 2.4], [0, 6.0, 0], 40], [1.39, [.4, 6.2, 2.9], [-.8, 6.2, 0], 44]], 0); } }; }, 'wind');

// 25. Кокарда падает в Сену: шляпа летит вниз на воду, круги
S(st(26), st(27), () => { const { s, cam } = base({ env: .3 }); NIGHT(s, { far: 90, near: 10 }); const wt = water(s); const B = bridge(40, 6, 4.5); B.position.set(0, 0, -4); s.add(B); const r = reverb({ li: 10, range: 12 }); r.position.set(0, 6.2, -1.6); s.add(r);
  const yy = you(); const hat = yy.hat; yy.head.remove(hat); s.add(hat); hat.scale.setScalar(1); const R = [0, 1, 2].map(() => { const m = mesh(new THREE.TorusGeometry(1, .015, 6, 48), new THREE.MeshBasicMaterial({ color: '#ffd8a0', transparent: true, opacity: 0 }), 0, .02, 0, false); m.rotation.x = Math.PI / 2; s.add(m); return m; });
  const gl = glow('#ffb04a', 3, .35); gl.position.set(0, .05, -1); s.add(gl);
  return { s, cam, u(lt) { const tf = 1.0, k = clamp(lt / tf); hat.position.set(Math.sin(lt * 4) * .3, lerp(4.6, .03, k * k), lerp(-1.2, .2, k)); hat.rotation.set(lt < tf ? lt * 4 : .1, lt * 2, lt < tf ? lt * 3 : 0); if (lt > tf) hat.position.y = .03 - Math.min(.06, (lt - tf) * .02);
    R.forEach((m, i) => { const d = lt - tf - i * .22; m.material.opacity = d > 0 ? Math.max(0, .8 - d * .6) : 0; m.scale.setScalar(.1 + Math.max(0, d) * 1.2); m.position.set(hat.position.x, .02, hat.position.z); });
    ck(cam, lt, [[0, [.3, 5.6, -.9], [0, 2, -.6], 46], [1.56, [.2, 5.2, -.5], [0, 0, .2], 42]], 0); shake(cam, lt, tf, .02, .2); } }; }, 'seine');

// 26. До дома — три улицы: тёмная улица, фонари, ты уходишь
S(st(27), st(28), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, { near: 6, far: 45 }); parisStreet(s, { len: 70, night: true, litK: .25, seed: 21, wet: true, posters: 2 }); for (const z of [-4, -16, -28]) { const r = reverb({ li: 8, range: 10 }); r.position.set(-3.9, 4.2, z); r.rotation.y = Math.PI / 2; s.add(r); }
  const y = you({ hat: false }); s.add(y.root);
  return { s, cam, u(lt) { const z = 2 - lt * 1.2; y.root.position.set(.3, 0, z); y.root.rotation.y = Math.PI; walkLegs(y, lt, 8, .4); y.live(lt, 0, 2); ck(cam, lt, [[0, [1, 1.7, z + 4.5], [0, 1.5, z - 8], 44], [1.56, [.8, 1.6, z + 4.2], [0, 1.5, z - 8], 44]], 0); } }; }, 'three');

// 27. Сзади — шаги. Ты не оборачиваешься: ты идёшь на камеру, за спиной в тумане фигура
S(st(28), st(29), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, { near: 4, far: 30 }); parisStreet(s, { len: 70, night: true, litK: .2, seed: 23, wet: true, posters: 2 }); const r = reverb({ li: 9, range: 10 }); r.position.set(3.9, 4.2, -2); r.rotation.y = -Math.PI / 2; s.add(r);
  const y = you({ hat: false }); s.add(y.root); const sh = toonChar({ silhouette: true, hat: 'bicorne', hair: 'short' }); s.add(sh.root); const fg = fog(s, '#2a3448', 14, 20, 1, .3);
  return { s, cam, u(lt) { const z = lt * 1.0; y.root.position.set(0, 0, z); walkLegs(y, lt, 8, .4); y.live(lt, 0, 2); y.look = [lt > 1.3 && lt < 1.8 ? -.9 : 0, 0]; y.setFace({ browUp: 1, lidAdd: -.2, mouth: .1 });
    sh.root.position.set(-.7, 0, z - 7 + lt * .3); sh.root.rotation.y = 0; walkLegs(sh, lt, 8, .35);
    cam.position.set(.25, 1.6, z + 2.3 - lt * .1); cam.lookAt(-.2, 1.35, z - 3); cam.fov = 44; cam.updateProjectionMatrix(); } }; }, 'steps');

// 28. Под фонарём кто-то стоит. Блеснули зелёные очки.
S(st(29), st(30), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, { near: 6, far: 40 }); parisStreet(s, { len: 60, night: true, litK: .2, seed: 25, wet: true, posters: 2 }); const r = reverb({ li: 12, range: 8, shadow: true }); r.position.set(-3.9, 4.0, -8); r.rotation.y = Math.PI / 2; s.add(r);
  const P = cardFig(1.85); P.position.set(-2.4, 0, -8.6); P.rotation.y = .25; s.add(P); P.userData.mat.color.set('#c8c0b8'); const e = P.userData.eyes.clone(); P.localToWorld(e); const gl = glow('#60ff80', .55, 0); gl.position.copy(e).add(new THREE.Vector3(0, 0, .05)); s.add(gl);
  return { s, cam, u(lt) { gl.material.opacity = lt > 1.75 && lt < 2.6 ? Math.sin((lt - 1.75) / .85 * Math.PI) : 0;
    ck(cam, lt, lt < 1.6 ? [[0, [.5, 1.6, 4], [-2.3, 1.6, -8], 40], [1.6, [.2, 1.6, 2.2], [-2.3, 1.6, -8], 38]] : [[1.6, [e.x + .3, e.y, e.z + 1.6], [e.x, e.y, e.z], 30], [2.99, [e.x + .22, e.y, e.z + 1.2], [e.x, e.y, e.z], 26]], 0); } }; }, 'glint');

// 29. Дома ты запираешь дверь. Пронесло.: спиной к двери, засов
S(st(30), st(31), () => { const { s, cam } = base({ env: .35 }); INDOOR(s, .8); room(s, { wall: '#4a3e34' }); const dr = mesh(new THREE.BoxGeometry(1.3, 2.4, .08), M('#ffffff', { map: plankTex(1, 1, [70, 44, 28]) }), 0, 1.2, -1.95); s.add(dr);
  const bolt = mesh(new THREE.BoxGeometry(.5, .06, .06), M('#5a5a60', { metalness: .8, roughness: .3 }), 0, 1.3, -1.88); s.add(bolt); const y = you({ hat: false }); y.root.position.set(.1, 0, -1.6); s.add(y.root); const cd = candle(.3); cd.position.set(1.4, .9, -1.2); s.add(cd); s.add(mesh(new THREE.BoxGeometry(.6, .9, .4), M('#3a2618'), 1.4, .45, -1.2));
  return { s, cam, u(lt) { const k = eo(clamp((lt - .3) / .3)); bolt.position.x = lerp(.55, .2, k); y.live(lt, 0, 2); const r = clamp((lt - 1.2) / .5); y.setFace({ browUp: lerp(1, -.2, r), lidAdd: lerp(-.2, .35, r), mouth: lerp(0, .25, r), smile: lerp(-.2, .2, r) }); y.pose.pitch = lerp(0, -.25, r);
    y.arms[1].sh.rotation.set(lt < 1 ? .5 : 0, 0, -.2); ck(cam, lt, [[0, [-.4, 1.55, .9], [.1, 1.45, -1.6], 40], [2.18, [-.25, 1.6, .5], [.1, 1.55, -1.6], 36]], 0); shake(cam, lt, .6, .02, .15); } }; }, 'home');

// 30. Ты смотришь в окно: изнутри, лицо в лунном свете
S(st(31), st(32), () => { const { s, cam } = base({ env: .25 }); s.background = new THREE.Color('#05060a'); s.add(new THREE.HemisphereLight('#3a4a6a', '#050508', .35)); const wl = mesh(new THREE.PlaneGeometry(6, 4), M('#3a3430', { roughness: 1 }), 0, 2, 0, false); s.add(wl);
  const win = mesh(new THREE.PlaneGeometry(1.0, 1.5), new THREE.MeshBasicMaterial({ color: '#2a3a5a' }), 0, 1.8, .01, false); s.add(win); wl.material.side = THREE.DoubleSide; for (const [w_, h_, x, y_] of [[1.1, .06, 0, 1.8], [.06, 1.6, 0, 1.8], [1.1, .08, 0, 2.55], [1.1, .08, 0, 1.05]]) s.add(mesh(new THREE.BoxGeometry(w_, h_, .06), M('#2a2018'), x, y_, .04));
  const ml = new THREE.SpotLight('#a8c0ff', 20, 8, .6, .6); ml.position.set(.2, 2.1, -.3); ml.target.position.set(0, 1.5, 1.2); s.add(ml); s.add(ml.target); const y = you({ hat: false }); y.root.position.set(.05, 0, .55); y.root.rotation.y = Math.PI; s.add(y.root);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.pose.pitch = .25; y.look = [0, -.6]; ck(cam, lt, [[0, [.35, 1.55, .12], [0, 1.62, .55], 50], [1.17, [.3, 1.55, .14], [0, 1.64, .55], 46]], 0); } }; }, 'window');

// 31. Внизу стоит пустая телега: взгляд сверху из окна
S(st(32), st(33), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, { near: 8, far: 40, hemi: .4 }); parisStreet(s, { len: 50, night: true, litK: .15, seed: 27, wet: true, posters: 2 }); const r = reverb({ li: 14, range: 10, shadow: true }); r.position.set(3.9, 4.0, 0); r.rotation.y = -Math.PI / 2; s.add(r);
  const T = tumbrel(); T.position.set(.6, 0, 1); s.add(T); const h = horse('#2a2220', { opr: false }); h.position.set(.6, 0, 4.6); s.add(h); const c = coach(); c.root.position.set(1.7, 0, 3.4); s.add(c.root); const ln = lantern(true); c.arms[1].hand.add(ln); ln.position.set(0, -.3, .05);
  return { s, cam, u(lt) { c.live(lt, 0, 6); c.pose.pitch = .3; ck(cam, lt, [[0, [-3.2, 8.5, -1.5], [.8, 0, 2], 42], [1.87, [-2.9, 8.0, -1.0], [.9, .3, 2.4], 38]], 0); } }; }, 'cart');

// 32. Возница поднимает фонарь… и смотрит прямо на твоё окно
S(st(33), END, () => { const { s, cam } = base({ env: .2 }); NIGHT(s, { near: 6, far: 30, hemi: .3, moon: .3 }); parisStreet(s, { len: 40, night: true, litK: .15, seed: 27, wet: true, posters: 2 }); const T = tumbrel(); T.position.set(-.6, 0, -1.5); s.add(T);
  const c = coach(); s.add(c.root); const ln = lantern(true); c.arms[1].hand.add(ln); ln.position.set(0, -.3, .05); ln.userData.L.intensity = 1.6; ln.userData.gl.material.opacity = .35; ln.position.set(.05, -.3, .25); const fl = new THREE.PointLight('#ffb060', 1.8, 4); fl.position.set(.3, 1.3, 1.0); s.add(fl); const t1 = 1.5;
  return { s, cam, u(lt) { const k = eo(clamp(lt / 1.2)); c.arms[1].sh.rotation.set(lerp(0, -1.2, k), 0, lerp(0, -1.5, k)); c.arms[1].el.rotation.set(lerp(0, -.3, k), 0, 0); const u_ = eo(clamp((lt - t1) / .5)); c.pose.pitch = lerp(.35, -.95, u_); c.look = [0, lerp(-.4, .3, u_)]; c.live(lt, 0, 6);
    c.setFace({ lidAdd: lerp(.2, -.35, u_), browUp: lerp(-.3, -.5, u_), smile: lerp(0, .25, u_) });
    if (lt < t1) ck(cam, lt, [[0, [-.4, 2.6, 3.4], [0, 1.4, 0], 40], [t1, [-.3, 2.4, 2.6], [0, 1.6, 0], 38]], 0);
    else ck(cam, lt, [[t1, [-.1, 3.0, 2.3], [0, 1.8, 0], 38], [END - st(33), [-.05, 2.6, 1.35], [0, 1.9, 0], 34]], 0); shake(cam, lt, t1 + .4, .025, .25); } }; }, 'end');
