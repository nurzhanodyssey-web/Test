// Серия 12: Пётр I, Москва 1705 — налог на бороду. Правило: НЕ ВХОДИ В ГОРОД С БОРОДОЙ БЕЗ ЗНАКА.
// Планы по таблице фраз TL (voice_fast.mp3: паузы сжаты до 0,22 с + atempo 1.07; тайминги — по word-timestamps Scribe).
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog, izba, fence, church, belfry, barrel, horse, candle,
  ground, cardFig, gateTower, wall, city, scissors, pliers, tooth, pouch, token, feastTable, flourSack, cart, musket, toothScarf, beardClump, tear, coin, logWall } from './kit_pt.js';
import { toonChar, clothTex, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

const TX = ["Один из этих правителей сбежал из клетки! Посмотрим, к кому ты попадёшь сегодня!", "Пётр Первый.", "Москва. Тысяча семьсот пятый год.", "Царь вернулся из Европы.", "И привёз оттуда ножницы.",
  "Прямо на пиру он сам отрезал бороды боярам.", "Бояре плакали. Борода — это честь.", "Теперь за бороду надо платить.", "Купец — сто рублей в год.", "Крестьянин — копейку. Каждый раз у городских ворот.",
  "Заплатил — получи медный знак.", "На нём написано: «Деньги взяты».", "И есть одно правило.", "Не входи в город с бородой без знака.", "Твой сосед, старый Фрол, знак потерял.", "У ворот его остановили солдаты.",
  "Ножницы щёлкнули прямо там. При всех.", "Домой Фрол шёл, закрыв лицо руками.", "А у царя есть ещё одно увлечение.", "Он любит рвать зубы. Сам. Своими руками.", "Вырванные зубы он хранит в мешочке.",
  "Говорят, их там уже больше семидесяти.", "Сегодня ты везёшь в город мешок муки.", "Знак остался дома. На гвозде.", "Ты прячешь бороду под платок.", "Будто у тебя болят зубы.", "Ворота. Солдаты. Ты не дышишь.",
  "И вдруг рядом останавливается высокий человек.", "Очень высокий.", "Он смотрит на твой платок.", "И улыбается.", "Он достаёт из кармана… щипцы."];
const TT = [[0.13, 4.54], [4.97, 6.32], [6.54, 8.71], [9.03, 10.61], [10.65, 12.54], [12.57, 15.5], [15.6, 18.37], [18.62, 20.76], [20.89, 22.76], [22.81, 26.14], [26.31, 28.24], [28.5, 30.94], [31.15, 32.64], [32.82, 35.69], [35.72, 38.43], [38.54, 40.39], [40.48, 43.31], [43.41, 45.82], [45.89, 48.19], [48.3, 51.79], [51.87, 54.05], [54.19, 56.55], [56.7, 59.11], [59.28, 61.47], [61.89, 63.46], [63.68, 65.15], [65.24, 67.9], [67.94, 70.94], [71.02, 72.04], [72.12, 73.6], [73.72, 74.79], [74.9, 77.43]];
export const TL = TT.map((t, i) => [t[0], t[1], TX[i]]);
export const END = 79.0;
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

/* ---------- персонажи ---------- */
const BEARD_Y = '#6a4428';
const you = (o = {}) => toonChar({ skin: '#f2c8a0', shirtTex: clothTex('#c8b48c'), collar: '#c8b48c', pants: '#4a443c', shoes: '#3a2a1a', hair: 'short', hairCol: BEARD_Y, belt: '#a8241c', hat: o.hat === false ? null : 'kolpak', hatCol: '#5a3e28',
  beard: { col: BEARD_Y, type: 'full' }, face: { eyeR: 32, lid: .2, brow: -.08, browCol: '#5a3a20', mustache: BEARD_Y, mouthW: 12, smile: 0, freckles: true } });
const frol = () => toonChar({ skin: '#e8b890', bulk: 1.05, shirtTex: clothTex('#5a6a7a'), collar: '#5a6a7a', robe: '#4a3a2c', pants: '#3a3630', shoes: '#2a1a10', hair: 'short', hairCol: '#c8c4bc', hat: 'kolpak', hatCol: '#4a3a2a',
  beard: { col: '#d8d4cc', type: 'big' }, face: { eyeR: 28, lid: .35, brow: -.1, browCol: '#c8c4bc', mustache: '#d8d4cc', mouthW: 11, wrinkles: true } });
const BOY = [['#8a1a1a', '#d8a630'], ['#1a3a6a', '#d8a630'], ['#4a1a5a', '#c9a040'], ['#2a4a2a', '#d8a630']];
const boyar = (i = 0) => toonChar({ skin: ['#f0c4a0', '#e8b890', '#f4cca8'][i % 3], bulk: 1.25, shirt: BOY[i % 4][0], robe: BOY[i % 4][0], trim: BOY[i % 4][1], buttons: '#d8a630', collar: BOY[i % 4][1], hat: 'fur', hatCol: '#3a2a20', furCol: '#5a4030', hair: 'short', hairCol: '#3a2a1a',
  beard: { col: ['#3a2418', '#6a4a2a', '#8a8a80', '#1e1612'][i % 4], type: 'big' }, face: { eyeR: 28 + hash(i) * 4, lid: .3, brow: .05, browCol: '#3a2418', mustache: ['#3a2418', '#6a4a2a', '#8a8a80', '#1e1612'][i % 4], mouthW: 12, smile: .1 } });
const soldier = (i = 0) => { const p = toonChar({ skin: ['#f0c8a0', '#e4b890'][i % 2], shirt: '#1f4a32', robe: '#1f4a32', trim: '#b02020', buttons: '#d8a630', collar: '#b02020', hat: 'bicorne', hatCol: '#141214', hair: 'short', hairCol: '#2a1a12',
  face: { eyeR: 26, lid: .5, brow: .35, browCol: '#2a1a12', mustache: '#2a1a12', mouthW: 11, smile: -.2 } }); const m = musket(); m.position.set(.05, -.05, .04); m.rotation.z = -.35; p.arms[1].hand.add(m); p.musket = m; return p; };
const CRC = ['#c8b898', '#d8c8a8', '#e0d0b0', '#cdb896', '#a8b8c8', '#c8a898'];
const folk = (i = 0) => toonChar({ skin: ['#f0c8a0', '#e8b890', '#f4d0aa'][i % 3], shirtTex: clothTex(CRC[i % 6]), collar: CRC[i % 6], robe: i % 2 ? ['#6a5a44', '#5a4a3a', '#7a4a3a'][i % 3] : null, pants: '#4a443c', shoes: '#3a2a1a', hair: i % 3 === 1 ? 'bun' : 'short',
  hairCol: ['#6a4a2a', '#b88a4a', '#3a2a1a', '#8a8a80'][i % 4], hat: i % 3 === 0 ? 'kolpak' : null, hatCol: '#4a3a2a', beard: i % 3 === 1 ? null : { col: ['#6a4a2a', '#3a2a1a', '#8a8a80'][i % 3], type: i % 4 === 0 ? 'big' : 'full' },
  face: { eyeR: 28 + hash(i) * 5, lid: .2 + hash(i + 1) * .2, brow: -.1 + hash(i + 2) * .2, browCol: '#4a3020', mustache: i % 3 === 1 ? null : ['#6a4a2a', '#3a2a1a', '#8a8a80'][i % 3], mouthW: 11 } });
const walkLegs = (p, t, sp = 7, a = .4) => { const w = Math.sin(t * sp) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; };
const handsFace = (p, k = 1) => { p.arms.forEach((a, i) => { a.sh.rotation.set(lerp(0, -2.2, k), 0, (i ? -1 : 1) * lerp(0, .55, k)); a.el.rotation.set(lerp(0, -1.7, k), 0, 0); }); };

/* ---------- свет ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .45) * .6; if (o.bg) s.background = new THREE.Color(o.bg);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .02, 500); return { s, cam }; }
const MORN = s => { sky(s, '#4a6aa0', '#d8b8a0', '#f4dcb8'); return dayLights(s, { pos: [-14, 8, 12], si: 1.8, hi: .8, sun: '#ffd8a8', sky: '#b8c8e0', ground: '#6a5a44' }); };
const DAY = s => { sky(s, '#5a8ad0', '#b8d0e8', '#f0e8d0'); return dayLights(s, { pos: [12, 18, 14], si: 2.0, hi: .85, sun: '#fff2d8', sky: '#d4e4f8', ground: '#8a7a5a' }); };
const GREY = s => { sky(s, '#4a5060', '#8a8c90', '#b0aca4'); return dayLights(s, { pos: [8, 16, 12], si: 1.4, hi: .9, sun: '#e8e4dc', sky: '#a8b0c0', ground: '#5a5048' }); };
function INDOOR(s, k = 1) { s.background = new THREE.Color('#0c0806'); s.add(new THREE.HemisphereLight('#6a4a30', '#140c08', .5 * k)); const l = new THREE.PointLight('#ffae55', 14 * k, 12, 1.4); l.position.set(.8, 2.2, 1.5); l.castShadow = true; s.add(l); return l; }

/* ---------- сцена ворот: башня, солдаты, очередь ---------- */
function gateScene(s, o = {}) { const C = city(s); ground(s); const fl = new THREE.DirectionalLight('#dfe4f0', .9); fl.position.set(-3, 5, -8); s.add(fl); const sol = [soldier(0), soldier(1)]; sol.forEach((p, i) => { p.root.position.set((i ? 1 : -1) * 1.9, 0, 3.0); p.root.rotation.y = (i ? -1 : 1) * .25; s.add(p.root); });
  return { C, sol, u(t) { sol.forEach((p, i) => { p.live(t, 0, i + 5); p.arms[1].sh.rotation.set(-.35, 0, -.1); p.arms[1].el.rotation.set(-.6, 0, 0); }); } }; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });

// 0. Рулетка
S(0, st(2), () => buildRoulette({ cast: CAST, winner: 'peter', pool: ['napoleon', 'stalin', 'ivan', 'mao', 'caligula', 'nero', 'dracula', 'kylian'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Москва, 1705: облёт башни-ворот
S(st(2), st(3), () => { const { s, cam } = base(); MORN(s); const G = gateScene(s); const fg = fog(s, '#f4e0c8', 20, 60, 1.5, .2);
  return { s, cam, u(lt) { G.u(lt); ck(cam, lt, [[0, [14, 9, 30], [0, 6, 0], 46], [2.4, [6, 4, 20], [0, 6.5, 0], 46]]); } }; }, 'moscow');

// 2. Царь вернулся из Европы: высокая фигура выходит из ворот, все кланяются
S(st(3), st(4), () => { const { s, cam } = base(); DAY(s); const G = gateScene(s); const P = cardFig(2.5); s.add(P); const F = [0, 1, 2, 3].map(i => { const p = folk(i); p.root.position.set((i % 2 ? 1 : -1) * (2.6 + (i > 1 ? 1.4 : 0)), 0, 7 + i); p.root.rotation.y = (i % 2 ? -1 : 1) * 1.2; s.add(p.root); return p; });
  return { s, cam, u(lt) { G.u(lt); P.position.set(0, 0, lerp(-1, 5, lt / 1.6)); P.userData.walk(lt); F.forEach((p, i) => { p.live(lt, 0, i); p.pose.pitch = clamp(lt * 1.2) * .5; p.torso.rotation.x = clamp(lt * 1.2) * .3; });
    ck(cam, lt, [[0, [1.2, 1.0, 13], [0, 1.8, 3], 44], [1.6, [1.0, .9, 11.5], [0, 1.6, 4], 44]], 0); } }; }, 'europe');

// 3. И привёз оттуда ножницы: ножницы на бархатной подушке, щёлк
S(st(4), st(5), () => { const { s, cam } = base({ env: .6 }); INDOOR(s, .9); const cu = mesh(new THREE.BoxGeometry(1.2, .18, .8), M('#8a1414', { roughness: .9 }), 0, .09, 0); cu.scale.y = 1; s.add(cu);
  const tb = mesh(new THREE.BoxGeometry(4, .1, 3), M('#ffffff', { map: plankTex(2, 2, [90, 60, 40]) }), 0, -.05, 0); s.add(tb); const sc = scissors(.9); sc.position.set(0, .22, 0); sc.rotation.set(-Math.PI / 2, 0, .5); s.add(sc); const gl = glow('#fff8e0', .6, 0); s.add(gl);
  return { s, cam, u(lt) { const k = lt < 1.1 ? .7 : lt < 1.25 ? lerp(.7, 1.1, (lt - 1.1) / .15) : lt < 1.4 ? lerp(1.1, 0, (lt - 1.25) / .15) : 0; sc.userData.set(k); gl.position.set(.2, .25, -.3); gl.material.opacity = lt > 1.35 && lt < 1.7 ? (1 - (lt - 1.35) / .35) : 0;
    ck(cam, lt, [[0, [.3, 1.9, 1.3], [0, .2, .1], 40], [1.9, [.2, 1.6, 1.0], [0, .2, .1], 38]], 0); shake(cam, lt, 1.38, .02, .2); } }; }, 'scissors');

// 4. Прямо на пиру он сам отрезал бороды боярам
S(st(5), st(6), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, 1.1); const tb = feastTable(5); s.add(tb); const B = [0, 1, 2].map(i => { const p = boyar(i); p.root.position.set(-1.4 + i * 1.4, 0, -.95); p.sit(.5); s.add(p.root); return p; });
  const bk = mesh(new THREE.PlaneGeometry(14, 6), M('#ffffff', { map: plankTex(6, 3, [110, 70, 44]) }), 0, 3, -2.5, false); s.add(bk); const P = cardFig(2.5); P.position.set(.6, 0, -1.7); s.add(P); const sc = scissors(.5); s.add(sc);
  const cl = beardClump('#6a4a2a', 1.1); s.add(cl); const tc = 1.5;
  return { s, cam, u(lt) { B.forEach((p, i) => { p.live(lt, 0, i + 2); p.setFace({ browUp: i === 1 ? 1 : .3, mouth: i === 1 ? .4 : 0 }); if (i === 1) p.beard.forEach(b => b.visible = lt < tc); });
    const hd = new THREE.Vector3(); B[1].head.getWorldPosition(hd); sc.position.set(hd.x + .25, hd.y - .32, hd.z + .25); sc.rotation.set(0, -.4, Math.PI / 2 + .1); sc.userData.set(lt < tc - .2 ? .9 : lt < tc ? lerp(.9, 0, (lt - tc + .2) / .2) : 0);
    const f = clamp((lt - tc) / .45); cl.visible = lt > tc; cl.position.set(hd.x, lerp(hd.y - .35, .86, f * f), hd.z + .25 + f * .2); cl.rotation.z = f * 2;
    ck(cam, lt, [[0, [-1.2, 1.7, 3.6], [0, 1.3, -1], 44], [2.9, [.2, 1.65, 2.9], [0, 1.3, -1], 42]], 0); shake(cam, lt, tc, .03, .25); } }; }, 'feast');

// 5. Бояре плакали. Борода — это честь.
S(st(6), st(7), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, 1.0); const p = boyar(1); p.beard.forEach(b => b.visible = false); s.add(p.root); const cl = beardClump('#6a4a2a', 1.3); p.arms[0].hand.add(cl); cl.position.set(.04, -.04, .06);
  const T = [0, 1, 2, 3].map(() => { const t = tear(); s.add(t); return t; });
  return { s, cam, u(lt) { p.live(lt, 0, 3); p.arms[0].sh.rotation.set(-1.25, 0, .2); p.arms[0].el.rotation.set(-1.0, 0, -.4); p.setFace({ browUp: -.6, lidAdd: .25, mouth: .35 + .15 * Math.sin(lt * 9), smile: -.6 }); p.pose.pitch = .25;
    const hd = new THREE.Vector3(); p.head.getWorldPosition(hd); T.forEach((t, i) => { const ph = ((lt + i * .37) % 1.1) / 1.1, sx = i % 2 ? 1 : -1; t.position.set(hd.x + sx * .085, hd.y - .02 - ph * .35, hd.z + .21 - ph * .02); t.visible = ph < .9; });
    ck(cam, lt, [[0, [.4, 1.5, 2.3], [0, 1.35, 0], 40], [2.7, [.25, 1.5, 1.9], [0, 1.4, 0], 38]], 0); } }; }, 'cry');

// 6. Теперь за бороду надо платить: монеты сыплются на стол
S(st(7), st(8), () => { const { s, cam } = base({ env: .6 }); INDOOR(s, 1.0); const tb = mesh(new THREE.BoxGeometry(4, .1, 3), M('#ffffff', { map: plankTex(2, 2, [100, 66, 42]) }), 0, -.05, 0); s.add(tb);
  const C = []; for (let i = 0; i < 26; i++) { const c = coin(.05, i % 4 ? '#d8b040' : '#c8ccd4'); s.add(c); C.push(c); } const bk = mesh(new THREE.BoxGeometry(.7, .06, .5), M('#5a2a1a'), -.5, .03, -.2); bk.rotation.y = .3; s.add(bk);
  return { s, cam, u(lt) { C.forEach((c, i) => { const t0 = hash(i) * 1.4, f = clamp((lt - t0) / .4); c.position.set((hash(i + 1) - .5) * .5, lerp(1.2, .01 + (i % 5) * .01, f * f), (hash(i + 2) - .5) * .4); c.rotation.set(f < 1 ? lt * 9 : 0, i, f < 1 ? lt * 6 : 0); c.visible = lt > t0 - .1; });
    ck(cam, lt, [[0, [.6, .9, 1.2], [0, .1, 0], 40], [2.1, [.4, .7, .9], [0, .1, 0], 36]], 0); } }; }, 'pay');

// 7. Купец — сто рублей в год
S(st(8), st(9), () => { const { s, cam } = base(); DAY(s); ground(s); const st_ = izba({ tone: 1.1 }); st_.position.set(0, 0, -4); s.add(st_); const m = boyar(0); m.root.position.set(0, 0, 0); s.add(m.root);
  const ch = barrel(); ch.position.set(.9, 0, .4); s.add(ch); const C = []; for (let i = 0; i < 18; i++) { const c = coin(.05); c.position.set(.9 + (hash(i) - .5) * .4, .92 + Math.floor(i / 6) * .012, .4 + (hash(i + 3) - .5) * .4); s.add(c); C.push(c); }
  return { s, cam, u(lt) { m.live(lt, 0, 4); m.setFace({ browUp: .7, mouth: .3, smile: -.3 }); m.arms[1].sh.rotation.set(-.9, 0, -.3); m.arms[1].el.rotation.set(-.6, 0, 0); m.look = [.6, -.3];
    ck(cam, lt, [[0, [-.8, 1.3, 3.6], [.3, 1.05, 0], 42], [1.9, [-.5, 1.3, 3.1], [.3, 1.1, 0], 40]], 0); } }; }, 'merchant');

// 8. Крестьянин — копейку. Каждый раз у городских ворот.
S(st(9), st(10), () => { const { s, cam } = base(); DAY(s); const G = gateScene(s); const Q = [0, 1, 2, 3, 4].map(i => { const p = folk(i * 2); p.root.position.set(-.2 + (hash(i) - .5) * .3, 0, 4.4 + i * 1.0); p.root.rotation.y = Math.PI; s.add(p.root); return p; });
  const c = coin(.04); s.add(c);
  return { s, cam, u(lt) { G.u(lt); Q.forEach((p, i) => { p.live(lt, 0, i); }); const p0 = Q[0], sol = G.sol[0]; p0.arms[1].sh.rotation.set(-1.3, 0, .2); const hp = new THREE.Vector3(); p0.arms[1].hand.getWorldPosition(hp);
    const f = clamp((lt - 1.2) / .4); c.position.set(lerp(hp.x, -1.6, f), lerp(hp.y, 1.0, f) + Math.sin(f * Math.PI) * .15, lerp(hp.z, 3.2, f)); c.rotation.x = lt * 8; sol.arms[0].sh.rotation.set(-1.2, 0, .3);
    ck(cam, lt, lt < 1.6 ? [[0, [3, 1.6, 9.5], [-.6, 1.2, 3.8], 42], [1.6, [2.4, 1.5, 8.0], [-.8, 1.2, 3.6], 40]] : [[1.6, [1.5, 4, 16], [0, 3, 0], 48], [3.4, [1.0, 3.5, 13], [0, 4, 0], 48]], 0); } }; }, 'peasant');

// 9. Заплатил — получи медный знак: знак крутится в воздухе
S(st(10), st(11), () => { const { s, cam } = base({ env: .7, bg: '#140c08' }); INDOOR(s, 1.0); const T = token(.3); s.add(T);
  return { s, cam, u(lt) { const f = eo(clamp(lt / .8)); T.position.set(0, lerp(-.6, 0, f), 0); T.rotation.y = lt * 7 * (1 - f * .6) + f * 0; T.rotation.x = Math.sin(lt * 2) * .15;
    ck(cam, lt, [[0, [0, .1, 1.6], [0, 0, 0], 40], [1.9, [0, .05, 1.25], [0, 0, 0], 38]], 0); } }; }, 'token');

// 10. На нём написано: «Деньги взяты»: знак крупно, наезд на надпись
S(st(11), st(12), () => { const { s, cam } = base({ env: .7, bg: '#140c08' }); INDOOR(s, 1.0); const T = token(.3); s.add(T);
  return { s, cam, u(lt) { T.rotation.y = lt < .9 ? Math.PI + lerp(-.6, 0, eo(lt / .9)) : Math.PI; T.rotation.y += Math.PI; T.rotation.x = .08;
    ck(cam, lt, [[0, [.15, .1, 1.3], [0, 0, 0], 40], [2.4, [.05, .03, .85], [0, 0, 0], 36]], 0); } }; }, 'taken');

// 11. И есть одно правило: башня снизу, солдаты
S(st(12), st(13), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s);
  return { s, cam, u(lt) { G.u(lt); ck(cam, lt, [[0, [0, .6, 9], [0, 7, 0], 50], [1.5, [.3, .5, 7.8], [0, 8, 0], 54]], 0); } }; }, 'rule');

// 12. Не входи в город с бородой без знака: солдат с мушкетом перегораживает проход
S(st(13), st(14), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const p = folk(0); p.root.position.set(0, 0, 5.2); p.root.rotation.y = Math.PI; s.add(p.root);
  return { s, cam, u(lt) { G.u(lt); p.live(lt, 0, 1); const k = eo(clamp(lt / .6)); G.sol.forEach((q, i) => { q.root.rotation.y = (i ? -1 : 1) * lerp(.25, 1.1, k); q.arms[1].sh.rotation.set(lerp(-.35, -1.5, k), 0, -.1); });
    ck(cam, lt, [[0, [0, 1.6, 9.5], [0, 1.6, 3], 44], [2.8, [0, 1.6, 8.5], [0, 1.7, 3], 42]], 0); shake(cam, lt, .55, .03, .25); } }; }, 'rule2');

// 13. Твой сосед, старый Фрол, знак потерял: шарит по карманам у избы
S(st(14), st(15), () => { const { s, cam } = base(); MORN(s); ground(s); const iz = izba({}); iz.position.set(0, 0, -3.5); s.add(iz); const f = frol(); s.add(f.root); const fn = fence(6); fn.position.set(2.6, 0, -1); fn.rotation.y = -Math.PI / 2; s.add(fn);
  return { s, cam, u(lt) { f.pose.yaw = Math.sin(lt * 2.5) * .5; f.pose.pitch = .35; f.live(lt, 0, 6); f.arms.forEach((a, i) => { const w = Math.sin(lt * 6 + i * 2); a.sh.rotation.set(-.3 - w * .15, 0, (i ? -1 : 1) * .35); a.el.rotation.set(-1.2 + w * .3, 0, 0); });
    f.setFace({ browUp: .8, lidAdd: -.1, mouth: .25 }); f.look = [Math.sin(lt * 2.5) * .8, -.6]; ck(cam, lt, [[0, [1.8, 1.5, 2.6], [0, 1.2, 0], 42], [2.6, [1.1, 1.45, 2.0], [0, 1.3, 0], 38]], 0); } }; }, 'frol');

// 14. У ворот его остановили солдаты: мушкеты крест-накрест
S(st(15), st(16), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const f = frol(); f.root.position.set(0, 0, 4.4); f.root.rotation.y = Math.PI; s.add(f.root);
  return { s, cam, u(lt) { G.u(lt); f.live(lt, 0, 6); const k = eo(clamp(lt / .5)); G.sol.forEach((q, i) => { q.root.position.set((i ? 1 : -1) * lerp(1.9, .75, k), 0, 3.4); q.root.rotation.y = (i ? -1 : 1) * lerp(.25, .9, k); q.arms[1].sh.rotation.set(-1.4, 0, (i ? -1 : 1) * -.2); });
    ck(cam, lt, [[0, [-1.4, 1.5, 7.4], [0, 1.5, 3.8], 42], [1.8, [-1.0, 1.55, 6.6], [0, 1.55, 3.8], 40]], 0); shake(cam, lt, .5, .03, .2); } }; }, 'stop');

// 15. Ножницы щёлкнули прямо там. При всех.
S(st(16), st(17), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const f = frol(); f.root.position.set(0, 0, 4.4); f.root.rotation.y = Math.PI; s.add(f.root); const sc = scissors(.6); s.add(sc); const cl = beardClump('#d8d4cc', 1.3); s.add(cl);
  const Cr = [0, 1, 2, 3, 4, 5].map(i => { const p = folk(i + 3); const a = -.9 + i * .36; p.root.position.set(Math.sin(a) * 3.2, 0, 4.4 + Math.cos(a) * 3.2 * -1 + 6.2); p.root.rotation.y = Math.atan2(-p.root.position.x, 4.4 - p.root.position.z); s.add(p.root); return p; }); const tc = .9;
  return { s, cam, u(lt) { G.u(lt); f.live(lt, 0, 6); f.beard.forEach(b => b.visible = lt < tc); f.setFace({ browUp: lt > tc ? 1 : .4, lidAdd: lt > tc ? -.2 : 0, mouth: lt > tc ? .5 : 0 }); const hd = new THREE.Vector3(); f.head.getWorldPosition(hd);
    sc.position.set(hd.x - .3, hd.y - .32, hd.z - .2); sc.rotation.set(0, Math.PI - .5, -Math.PI / 2); sc.userData.set(lt < tc - .15 ? .9 : lt < tc ? lerp(.9, 0, (lt - tc + .15) / .15) : 0); sc.visible = lt < tc + .6;
    const ff = clamp((lt - tc) / .5); cl.visible = lt > tc; cl.position.set(hd.x, lerp(hd.y - .4, .05, ff * ff), hd.z - .25); cl.rotation.z = ff * 2;
    Cr.forEach((p, i) => { p.live(lt, 0, i); p.setFace({ browUp: lt > tc ? 1 : .2, mouth: lt > tc ? .4 : 0 }); if (lt > tc) handsFace(p, i % 2 ? .25 : 0); });
    ck(cam, lt, lt < 1.6 ? [[0, [-.5, 1.5, 2.5], [0, 1.3, 4.4], 42], [1.6, [-.4, 1.45, 2.75], [0, 1.3, 4.4], 40]] : [[1.6, [3, 2.6, 9.5], [0, 1.2, 4.6], 44], [2.9, [2.4, 2.3, 8.6], [0, 1.2, 4.6], 44]], 0); shake(cam, lt, tc, .04, .25); } }; }, 'snip');

// 16. Домой Фрол шёл, закрыв лицо руками
S(st(17), st(18), () => { const { s, cam } = base(); GREY(s); ground(s); for (const [x, z, i] of [[-5, -2, 0], [5, -3, 1], [-5, 6, 2], [5, 7, 3]]) { const iz = izba({ tone: .9 + hash(i) * .2 }); iz.position.set(x, 0, z); iz.rotation.y = x < 0 ? Math.PI / 2 : -Math.PI / 2; s.add(iz); }
  const f = frol(); f.beard.forEach(b => b.visible = false); s.add(f.root); const W_ = [0, 1, 2].map(i => { const p = folk(i * 3 + 1); p.root.position.set(i % 2 ? 2.4 : -2.4, 0, 2 + i * 1.6); p.root.rotation.y = i % 2 ? -1.5 : 1.5; s.add(p.root); return p; });
  return { s, cam, u(lt) { const z = 6 - lt * .9; f.root.position.set(0, 0, z); f.root.rotation.y = Math.PI; walkLegs(f, lt, 5, .3); handsFace(f, 1); f.pose.pitch = .4; f.live(lt, 0, 6);
    W_.forEach((p, i) => { p.live(lt, 0, i); p.look = [i % 2 ? -.6 : .6, 0]; p.setFace({ browUp: .6 }); });
    ck(cam, lt, [[0, [1.2, 1.5, z - 3.2], [0, 1.3, z], 42], [2.4, [.8, 1.6, z - 2.8], [0, 1.3, z], 42]], 0); cam.position.z = z - 3.2 + lt * .2; cam.lookAt(0, 1.35, z); } }; }, 'home');

// 17. А у царя есть ещё одно увлечение: Пётр в полумраке, свеча
S(st(18), st(19), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .9); const bk = mesh(new THREE.PlaneGeometry(10, 6), M('#ffffff', { map: plankTex(5, 3, [80, 54, 36]) }), 0, 3, -1.5, false); s.add(bk); ground(s, 20, 4);
  const P = cardFig(2.5); s.add(P); const cd = candle(.3); cd.position.set(.9, .9, .5); s.add(cd); const tbl = mesh(new THREE.BoxGeometry(1.2, .9, .7), M('#ffffff', { map: plankTex(1, 1, [90, 60, 40]) }), .9, .45, .5); s.add(tbl);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [0, 1.6, 6.5], [0, 1.6, 0], 42], [2.3, [0, 1.9, 4.2], [0, 1.9, 0], 40]], 0); } }; }, 'hobby');

// 18. Он любит рвать зубы. Сам. Своими руками.: щипцы крупно, потом пациент в кресле
S(st(19), st(20), () => { const { s, cam } = base({ env: .45 }); INDOOR(s, 1.1); const bk = mesh(new THREE.PlaneGeometry(10, 6), M('#ffffff', { map: plankTex(5, 3, [80, 54, 36]) }), 0, 3, -1.6, false); s.add(bk); ground(s, 20, 4);
  const pl = pliers(.8); s.add(pl); const ch = mesh(new THREE.BoxGeometry(.8, 1.2, .1), M('#5a2a1a'), 0, 1.1, -.45); s.add(ch); const pt = boyar(2); pt.root.position.set(0, 0, -.1); pt.sit(.55); s.add(pt.root);
  const P = cardFig(2.5); P.position.set(.95, 0, .1); P.rotation.y = -.5; s.add(P);
  return { s, cam, u(lt) { pt.live(lt, 0, 3); pt.pose.pitch = -.3; pt.setFace({ mouth: 1, browUp: 1, lidAdd: -.2 }); pt.arms.forEach((a, i) => a.sh.rotation.set(-.7, 0, (i ? -1 : 1) * .5));
    const cl = Math.max(0, Math.sin(lt * 7)); pl.userData.set(.1 + cl * .5);
    if (lt < 1.2) { pl.position.set(0, 1.0, 1.2); pl.rotation.set(0, .3, .4 + lt * .2); ck(cam, lt, [[0, [.35, 1.05, 1.8], [0, 1.0, 1.2], 40], [1.2, [.25, 1.0, 1.65], [0, 1.0, 1.2], 36]], 0); }
    else { pl.position.set(.25, 1.35, .3); pl.rotation.set(-.3, -.6, .9); ck(cam, lt, [[1.2, [-1.2, 1.6, 3.2], [.2, 1.3, 0], 44], [3.5, [-.8, 1.5, 2.6], [.2, 1.3, 0], 42]], 0); } shake(cam, lt % 1.15, .05, .02, .15); } }; }, 'teeth');

// 19. Вырванные зубы он хранит в мешочке
S(st(20), st(21), () => { const { s, cam } = base({ env: .55 }); INDOOR(s, 1.0); const tb = mesh(new THREE.BoxGeometry(4, .1, 3), M('#ffffff', { map: plankTex(2, 2, [90, 60, 40]) }), 0, -.05, 0); s.add(tb);
  const p = pouch(1.2); p.rotation.z = .9; p.position.set(-.1, .14, 0); s.add(p); const T = []; for (let i = 0; i < 9; i++) { const t = tooth(1.2); t.position.set(.25 + hash(i) * .35, .03, (hash(i + 1) - .5) * .35); t.rotation.set(Math.PI / 2, 0, hash(i + 2) * 6); s.add(t); T.push(t); } const cd = candle(.25); cd.position.set(-.6, 0, -.5); s.add(cd);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [1.0, 1.1, 1.4], [.15, .1, 0], 40], [2.2, [.7, .85, 1.05], [.2, .08, 0], 38]], 0); } }; }, 'pouch');

// 20. Говорят, их там уже больше семидесяти: зубы рядами, камера скользит
S(st(21), st(22), () => { const { s, cam } = base({ env: .55 }); INDOOR(s, 1.0); const tb = mesh(new THREE.BoxGeometry(6, .1, 3), M('#ffffff', { map: plankTex(3, 2, [90, 60, 40]) }), 0, -.05, 0); s.add(tb);
  for (let i = 0; i < 72; i++) { const t = tooth(1); t.position.set(-1.6 + (i % 18) * .19, .035, -.3 + Math.floor(i / 18) * .2); t.rotation.set(0, hash(i) * 6, 0); s.add(t); }
  return { s, cam, u(lt) { ck(cam, lt, [[0, [-1.8, .5, .9], [-1.2, 0, 0], 40], [2.3, [1.4, .55, .9], [1.0, 0, 0], 40]], 0); } }; }, 'seventy');

// 21. Сегодня ты везёшь в город мешок муки: телега, конь, дорога к воротам
S(st(22), st(23), () => { const { s, cam } = base(); MORN(s); const C = city(s); ground(s, 120, 24); const ct = cart(); s.add(ct); const h = horse('#6a4a30', { opr: false }); s.add(h); const y = you(); y.sit(.85); s.add(y.root); const sk = flourSack(1.1); s.add(sk); const sk2 = flourSack(1); s.add(sk2);
  return { s, cam, u(lt) { const z = 34 - lt * 1.6; ct.position.set(0, 0, z); ct.rotation.y = Math.PI; ct.userData.roll(lt); h.position.set(0, 0, z - 2.6); h.rotation.y = Math.PI; y.root.position.set(.3, .0, z - .7); y.root.rotation.y = Math.PI; y.live(lt, 0, 2);
    sk.position.set(-.3, .8, z + .2); sk2.position.set(.2, .8, z + .7); ck(cam, lt, [[0, [4.6, 1.9, z - .5], [0, 1.2, z - 1.2], 44], [2.4, [4.0, 1.8, z - 1.2], [0, 1.3, z - 1.6], 44]], 0); } }; }, 'flour');

// 22. Знак остался дома. На гвозде.
S(st(23), st(24), () => { const { s, cam } = base({ env: .5 }); s.background = new THREE.Color('#0c0806'); s.add(new THREE.HemisphereLight('#8a7050', '#140c08', .7)); const sl = new THREE.SpotLight('#ffe0b0', 30, 10, .35, .6); sl.position.set(-2, 3, 3); sl.target.position.set(0, 1.5, 0); s.add(sl); s.add(sl.target);
  const lw = logWall(5, 3.2); lw.position.z = -.16; s.add(lw); const nl = mesh(new THREE.CylinderGeometry(.012, .012, .12, 6), M('#4a4a4a', { metalness: .8 }), 0, 1.72, .02); nl.rotation.x = Math.PI / 2; s.add(nl); const T = token(.12); s.add(T);
  return { s, cam, u(lt) { T.position.set(Math.sin(Math.sin(lt * 2.4) * .08) * .14, 1.72 - .14 * Math.cos(Math.sin(lt * 2.4) * .08) , .03); T.rotation.z = Math.sin(lt * 2.4) * .08; T.rotation.y = Math.PI;
    ck(cam, lt, [[0, [.8, 1.6, 1.8], [0, 1.6, 0], 40], [2.1, [.3, 1.62, 1.0], [0, 1.6, 0], 36]], 0); } }; }, 'nail');

// 23. Ты прячешь бороду под платок
S(st(24), st(25), () => { const { s, cam } = base(); MORN(s); ground(s); const iz = izba({}); iz.position.set(0, 0, -4); s.add(iz); const y = you({ hat: false }); s.add(y.root); const sf = toothScarf(y);
  return { s, cam, u(lt) { const k = eo(clamp((lt - .3) / .7)); sf.scale.setScalar(lerp(.01, 1, k)); sf.visible = lt > .3; y.arms.forEach((a, i) => { a.sh.rotation.set(lerp(-2.4, -.2, k), 0, (i ? -1 : 1) * lerp(.5, .1, k)); a.el.rotation.set(lerp(-1.4, 0, k), 0, 0); });
    y.live(lt, 0, 2); y.look = [.5, 0]; y.setFace({ browUp: .7, lidAdd: -.1 }); ck(cam, lt, [[0, [.4, 1.55, 2.2], [0, 1.45, 0], 40], [1.5, [.3, 1.5, 1.8], [0, 1.45, 0], 36]], 0); } }; }, 'scarf');

// 24. Будто у тебя болят зубы: держится за щёку, кривится
S(st(25), st(26), () => { const { s, cam } = base(); MORN(s); ground(s); const C = city(s); const y = you({ hat: false }); y.root.position.set(0, 0, 12); y.root.rotation.y = Math.PI * .85; s.add(y.root); toothScarf(y);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.arms[0].sh.rotation.set(-2.3, 0, .55); y.arms[0].el.rotation.set(-1.8, 0, 0); y.setFace({ smile: -.5, lidAdd: .2, browUp: -.3, mouth: .15 });
    ck(cam, lt, [[0, [-1.0, 1.55, 9.8], [0, 1.45, 12], 40], [1.4, [-.8, 1.5, 10.2], [0, 1.45, 12], 36]], 0); } }; }, 'ache');

// 25. Ворота. Солдаты. Ты не дышишь. — три удара
S(st(26), st(27), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const y = you({ hat: false }); y.root.position.set(.2, 0, 5.4); y.root.rotation.y = Math.PI; s.add(y.root); toothScarf(y);
  return { s, cam, u(lt) { G.u(lt); y.live(lt, 0, 2); y.setFace({ browUp: 1, lidAdd: -.2, mouth: 0 }); y.look = [.3, .1]; const k = lt < .75 ? 0 : lt < 1.6 ? 1 : 2, l0 = [0, .75, 1.6][k];
    if (k === 0) ck(cam, lt, [[0, [.6, 1.4, 11], [0, 4, 0], 46], [.75, [.5, 1.4, 9.5], [0, 4, 0], 46]], 0);
    else if (k === 1) { const q = G.sol[1].root.position; ck(cam, lt - l0, [[0, [q.x - 1.0, 1.6, q.z + 2.2], [q.x, 1.5, q.z], 40], [.85, [q.x - .9, 1.6, q.z + 2.0], [q.x, 1.5, q.z], 38]], 0); }
    else { y.root.rotation.y = 0; ck(cam, lt - l0, [[0, [.2, 1.5, 6.9], [.2, 1.45, 5.4], 38], [1.1, [.2, 1.5, 6.6], [.2, 1.45, 5.4], 34]], 0); } shake(cam, lt - l0, .02, .03, .2); } }; }, 'breath');

// 26. И вдруг рядом останавливается высокий человек: тень и сапоги, потом во весь рост
S(st(27), st(28), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const y = you({ hat: false }); y.root.position.set(0, 0, 5.4); s.add(y.root); toothScarf(y); const P = cardFig(2.5); s.add(P);
  return { s, cam, u(lt) { G.u(lt); y.live(lt, 0, 2); y.setFace({ browUp: 1, lidAdd: -.2 }); y.look = [.8, 0]; const k = eo(clamp(lt / 1.4)); P.position.set(lerp(3.5, .85, k), 0, 5.6); P.userData.walk(lt, 1 - k); y.pose.yaw = k * .4;
    ck(cam, lt, [[0, [-.6, .5, 8.4], [.4, 1.0, 5.5], 46], [2.9, [-.8, .55, 8.0], [.4, 1.2, 5.5], 46]], 0); shake(cam, lt, 1.4, .02, .2); } }; }, 'tall');

// 27. Очень высокий: панорама снизу вверх по фигуре
S(st(28), st(29), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const P = cardFig(2.5); P.position.set(.85, 0, 5.6); s.add(P);
  return { s, cam, u(lt) { G.u(lt); ck(cam, lt, [[0, [.6, .4, 7.3], [.85, .5, 5.6], 40], [1.0, [.6, .6, 7.3], [.85, 2.2, 5.6], 40]], 0); } }; }, 'verytall');

// 28. Он смотрит на твой платок: твоё лицо, сверху нависает его тень
S(st(29), st(30), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const y = you({ hat: false }); y.root.position.set(0, 0, 5.4); s.add(y.root); toothScarf(y); const P = cardFig(2.5); P.position.set(.85, 0, 5.6); P.rotation.y = -.3; s.add(P);
  return { s, cam, u(lt) { G.u(lt); y.pose.yaw = .3; y.live(lt, 0, 2); y.look = [.6, .6]; y.setFace({ browUp: 1, lidAdd: -.25 }); ck(cam, lt, [[0, [-.5, 1.7, 7.3], [.35, 1.6, 5.4], 40], [1.5, [-.4, 1.68, 7.0], [.35, 1.6, 5.4], 38]], 0); } }; }, 'look');

// 29. И улыбается: лицо Петра крупно
S(st(30), st(31), () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const P = cardFig(2.5); P.position.set(.85, 0, 5.6); s.add(P);
  return { s, cam, u(lt) { G.u(lt); const fy = 2.27; ck(cam, lt, [[0, [.85, fy, 6.6], [.87, fy, 5.6], 36], [1.1, [.85, fy, 6.45], [.87, fy, 5.6], 30]], 0); } }; }, 'smile');

// 30. Он достаёт из кармана… щипцы: щипцы поднимаются в кадр перед твоим лицом
S(st(31), END, () => { const { s, cam } = base(); GREY(s); const G = gateScene(s); const y = you({ hat: false }); y.root.position.set(0, 0, 5.4); s.add(y.root); toothScarf(y); const pl = pliers(.6); s.add(pl); const P = cardFig(2.5); P.position.set(.85, 0, 5.6); P.rotation.y = -.3; s.add(P);
  return { s, cam, u(lt) { G.u(lt); y.pose.yaw = .25; y.live(lt, 0, 2); y.look = [.5, -.3]; y.setFace({ browUp: 1, lidAdd: -.3 }); const t0 = 1.45, k = eo(clamp((lt - t0) / .5));
    pl.position.set(-.05, lerp(.9, 1.58, k), 6.2); pl.rotation.set(-.3, -.2, .2); pl.userData.set(lt > t0 + .5 ? .1 + Math.max(0, Math.sin((lt - t0 - .5) * 9)) * .5 : .1); pl.visible = lt > t0;
    ck(cam, lt, [[0, [-.4, 1.65, 7.6], [.3, 1.6, 5.4], 40], [t0, [-.35, 1.62, 7.4], [.3, 1.6, 5.4], 38], [3.0, [-.25, 1.6, 7.25], [.2, 1.55, 5.6], 34]], 0); shake(cam, lt, t0 + .45, .03, .25); } }; }, 'pliers');
