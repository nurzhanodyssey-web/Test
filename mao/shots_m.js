// Серия 11: Председатель Мао, Китай 1958 — «Война с воробьями». Правило: НЕ ДАЙ ВОРОБЬЮ СЕСТЬ.
// Планы по таблице фраз TL (voice_fast.mp3: паузы сжаты до 0,22 с + atempo 1.07; тайминги — по word-timestamps Scribe).
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog,
  dirtTex, poster, banner, cardFig, house, well, tree, gong, mallet, drum, pot, stick, sparrow, flock, armband, shovel, grainSack, embassy, loudspeaker, lamp } from './kit_m.js';
import { paddy, dike } from './kit_p.js';
import { toonChar, clothTex, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

export const TL = [[0.07, 4.64, "Один из этих правителей сбежал из клетки! Посмотрим, к кому ты попадёшь сегодня!"], [5.02, 7.09, "Председатель Мао."],
  [7.15, 10.19, "Китай. Тысяча девятьсот пятьдесят восьмой год."], [10.23, 12.04, "Председатель объявил войну."], [12.11, 12.95, "Воробьям."],
  [13.02, 16.39, "Говорят, воробей съедает четыре килограмма зерна в год."], [16.72, 18.68, "Значит, он ворует у народа."],
  [18.76, 21.16, "С рассвета вся деревня выходит на улицу."], [21.36, 23.53, "Кастрюли. Гонги. Барабаны."], [23.68, 25.7, "Стучат все. Даже дети."],
  [25.76, 27.38, "И есть одно правило."], [27.59, 29.75, "Не дай воробью сесть."], [29.83, 32.0, "Воробей не может долго лететь без отдыха."],
  [32.24, 34.63, "Через несколько часов они падают с неба."], [34.93, 37.62, "В Пекине воробьи спрятались в польском посольстве."],
  [37.84, 41.0, "Толпа два дня била в барабаны вокруг его стен."], [41.03, 43.77, "Потом воробьёв выносили оттуда лопатами."],
  [43.89, 46.21, "Старый Ли из твоей деревни устал."], [46.53, 48.76, "Он опустил руки. Всего на минуту."], [48.82, 50.73, "На его крышу сел воробей."],
  [50.79, 52.39, "Это видела вся деревня."], [52.47, 55.37, "Вечером за Ли пришли люди с красными повязками."], [55.44, 57.85, "Его гонг до сих пор лежит у колодца."],
  [57.95, 59.44, "Ночью ты стучишь один."], [59.79, 60.98, "Рук ты уже не чувствуешь."], [61.22, 63.63, "И тут тебе в ладонь падает воробей."],
  [63.77, 65.2, "Живой. Тёплый."], [65.24, 66.82, "Ты прячешь его под рубашку."], [66.87, 69.42, "И стучишь дальше. Как будто ничего не было."],
  [69.53, 70.45, "Сзади шаги."], [70.51, 72.2, "Красная повязка встаёт рядом."], [72.3, 73.31, "Он слушает."], [73.41, 75.04, "И тут у тебя под рубашкой…"], [75.12, 77.34, "кто-то чирикает."]];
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
const you = () => toonChar({ skin: '#f2cc9e', shirtTex: clothTex('#34547e'), collar: '#34547e', pants: '#26304a', shoes: '#1a1410', hair: 'short', hairCol: '#141010',
  face: { eyeR: 31, lid: .22, brow: -.05, browCol: '#141010', mouthW: 12, smile: 0 } });
const li = () => toonChar({ skin: '#e6bc8e', bulk: .95, shirtTex: clothTex('#5a6a7a'), collar: '#5a6a7a', pants: '#3a3a44', shoes: '#1a1410', hair: 'short', hairCol: '#dedad2', beard: { col: '#ecE8e0', type: 'pointed' },
  face: { eyeR: 27, lid: .45, brow: -.15, browCol: '#d8d4cc', mouthW: 11, smile: .1, wrinkles: true } });
const guard = (i = 0) => { const p = toonChar({ skin: ['#eec49a', '#e0b488'][i % 2], shirtTex: clothTex('#4e5a3c'), collar: '#4e5a3c', pants: '#3a4430', shoes: '#141210', hat: 'mao', hatCol: '#4e5a3c', hair: 'short', hairCol: '#141010',
  face: { eyeR: 26, lid: .5, brow: .35, browCol: '#141010', mouthW: 11, smile: -.2 } }); armband(p); return p; };
const FC = ['#34547e', '#4a4e58', '#2a3040', '#5a6a7a', '#3e4a66', '#6a5a4a'];
const folk = (i = 0, kid = false) => { const fem = i % 3 === 1; return toonChar({ skin: ['#f2cc9e', '#e8bc8c', '#f4d2a8', '#dcb080'][i % 4], scale: kid ? .66 : 1, bulk: 1 + hash(i) * .2, shirtTex: clothTex(FC[i % 6]), collar: FC[i % 6],
  pants: '#26283a', shoes: '#1a1410', hat: !kid && i % 4 === 3 ? 'mao' : null, hatCol: FC[(i + 2) % 6], hair: fem ? 'bun' : 'short', hairCol: '#141010',
  face: { eyeR: (kid ? 34 : 28) + hash(i) * 4, lid: .25 + hash(i + 1) * .15, brow: -.1 + hash(i + 2) * .2, browCol: '#141010', mouthW: 12, smile: .1, freckles: kid } }); };
// инструмент в руках: pot | gong | stick
function equip(p, kind) { const L = p.arms[0].hand, R = p.arms[1].hand;
  if (kind === 'gong') { const g = gong(.24); g.position.set(0, -.05, .22); g.rotation.x = Math.PI / 2; L.add(g); const m = mallet(); m.rotation.x = Math.PI; m.position.y = .03; R.add(m); }
  else if (kind === 'drum') { const m = stick(); m.rotation.x = Math.PI / 2 + .3; m.position.set(0, -.04, .12); L.add(m); const m2 = stick(); m2.rotation.x = Math.PI / 2 + .3; m2.position.set(0, -.04, .12); R.add(m2); }
  else { const k = pot(.15); k.position.set(0, -.08, .1); k.rotation.x = Math.PI / 2; L.add(k); const s = stick(); s.rotation.x = Math.PI / 2 + .3; s.position.set(0, -.04, .14); R.add(s); } }
// стучит: левая рука держит, правая бьёт
const bang = (p, lt, sp = 11, ph = 0, k = 1, kind = 'pot') => { const w = Math.max(0, Math.sin(lt * sp + ph));
  if (kind === 'drum') { p.arms.forEach((a, i) => { const ww = Math.max(0, Math.sin(lt * sp + ph + i * Math.PI)); a.sh.rotation.set(-.7 - ww * .7 * k, 0, (i ? -1 : 1) * .15); a.el.rotation.set(-.9 + ww * .3, 0, 0); }); return; }
  p.arms[0].sh.rotation.set(-1.15, 0, .45); p.arms[0].el.rotation.set(-.5, 0, -.3); p.arms[1].sh.rotation.set(-1.0 - w * .75 * k, 0, -.2); p.arms[1].el.rotation.set(-.9 + w * .5 * k, 0, .3); };

/* ---------- свет ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .45) * .6; if (o.bg) s.background = new THREE.Color(o.bg);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .02, 500); return { s, cam }; }
const DAWN = s => { sky(s, '#3a4a7a', '#e8a48a', '#f8d4a0'); return dayLights(s, { pos: [-14, 6, 10], si: 1.7, hi: .75, sun: '#ffc890', sky: '#b0b8d8', ground: '#6a5040' }); };
const DAY = s => { sky(s, '#5a8ad0', '#b8d0e8', '#f0e8d0'); return dayLights(s, { pos: [12, 18, 10], si: 2.0, hi: .85, sun: '#fff2d8', sky: '#d4e4f8', ground: '#8a7a5a' }); };
const DUSK = s => { sky(s, '#2a1a3a', '#c84a2a', '#f0a050'); return dayLights(s, { pos: [-16, 4, -6], si: 1.5, hi: .55, sun: '#ff9a50', sky: '#8a6a8a', ground: '#4a3028' }); };
const NIGHT = (s, k = 1) => { sky(s, '#04060e', '#0e1630', '#1a2240'); s.fog = new THREE.Fog('#0a1024', 14, 60); const m = new THREE.DirectionalLight('#8aa4e0', .8 * k); m.position.set(-8, 14, -6); m.castShadow = true; m.shadow.mapSize.set(1024, 1024); s.add(m);
  s.add(new THREE.HemisphereLight('#3a4a7a', '#14100c', .5 * k)); const mo = glow('#dfe8ff', 5, .9); mo.position.set(-20, 26, -40); mo.material.fog = false; s.add(mo); return m; };

/* ---------- деревня ---------- */
const HOUSES = [[-7, -6, .6, 0], [0, -9, 0, 1], [7, -6, -.6, 2], [-9.5, 2, Math.PI / 2, 3], [9.5, 2, -Math.PI / 2, 4], [-6.5, 9.5, Math.PI - .6, 5], [6.5, 9.5, Math.PI + .6, 6]];
const HCOL = [[176, 146, 108], [190, 160, 120], [168, 136, 100], [184, 152, 112], [172, 142, 104], [194, 166, 128], [180, 150, 110]];
export const LI_HOUSE = 0;
function village(s, o = {}) { const gnd = mesh(new THREE.PlaneGeometry(60, 60), M('#ffffff', { map: dirtTex(12, 12), roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  if (o.fields !== false) { const pd = paddy(200, 200); pd.position.y = -.08; s.add(pd); }
  const hs = HOUSES.map(([x, z, r, i]) => { const h = house({ col: HCOL[i], lit: o.lit && i !== LI_HOUSE }); h.position.set(x, 0, z); h.rotation.y = r; s.add(h); return h; });
  const W_ = well(); W_.position.set(1.8, 0, -1.5); s.add(W_);
  for (const [x, z, i] of [[-12, -12, 0], [12, -11, 1], [-13, 8, 2], [13, 9, 3], [-3, -14, 4], [4, 15, 5]]) { const t = tree(5 + hash(i) * 2, i); t.position.set(x, 0, z); s.add(t); }
  const ls = loudspeaker(6); ls.position.set(4.5, 0, -4.2); s.add(ls);
  let bn = null; if (o.banner !== false) { for (const x of [-3.6, 3.6]) s.add(mesh(new THREE.CylinderGeometry(.06, .07, 3.8, 8), M('#5a3e28'), x, 1.9, -4.6)); bn = banner('ВОРОБЕЙ — ВРАГ НАРОДА', 7); bn.position.set(0, 3.3, -4.6); s.add(bn); }
  return { hs, well: W_, ls, u(t) { if (bn) bn.userData.u(t); } }; }
// толпа стучащих вокруг точки
function crowd(s, n, c = [0, 0], R = 3, o = {}) { const P = []; for (let i = 0; i < n; i++) { const kid = o.kids && i % 4 === 2, p = folk(i + (o.seed || 0), kid); const kind = ['pot', 'gong', 'pot', 'drum'][i % 4];
  if (kind !== 'drum') equip(p, kind); else { equip(p, 'drum'); const d = drum(.3, .38); d.position.set(0, .55, .45); p.root.add(d); }
  const a = hash(i + 11) * Math.PI * 2, r = R * (.45 + hash(i + 12) * .55); p.root.position.set(c[0] + Math.cos(a) * r, 0, c[1] + Math.sin(a) * r); p.root.rotation.y = Math.atan2(c[0] - p.root.position.x, c[1] - p.root.position.z) + (hash(i) - .5) * 1.2; s.add(p.root); P.push({ p, kind, i }); }
  return { P, u(lt, k = 1, look = null) { P.forEach(({ p, kind, i }) => { if (look) p.pose.pitch = look; p.live(lt, 0, i); bang(p, lt, 10 + hash(i) * 4, i, k, kind); p.setFace({ mouth: .3 + .3 * Math.abs(Math.sin(lt * 5 + i)), browUp: .4 }); }); } }; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });

// 0. Рулетка
S(0, st(2), () => buildRoulette({ cast: CAST, winner: 'mao', pool: ['napoleon', 'stalin', 'ivan', 'kylian', 'caligula', 'nero', 'dracula'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Китай, 1958: рассвет над деревней и рисовыми полями
S(st(2), st(3), () => { const { s, cam } = base(); DAWN(s); const V_ = village(s); const F = flock(24, [0, 9, -2], 9); s.add(F); const fg = fog(s, '#f4d8c0', 24, 60, 1.5, .25);
  return { s, cam, u(lt) { V_.u(lt); F.userData.u(lt); ck(cam, lt, [[0, [18, 16, 26], [0, 2, -2], 44], [3.1, [9, 7, 14], [0, 2.5, -2], 46]]); } }; }, 'china');

// 2. Председатель объявил войну: громкоговоритель, плакат
S(st(3), st(4), () => { const { s, cam } = base(); DAWN(s); const V_ = village(s, { banner: false }); const P = poster(1.6, { t1: 'ВОЙНА', t2: 'ВОРОБЬЯМ!' }); P.position.set(3.9, 2.2, -4.1); P.rotation.y = -.25; s.add(P);
  return { s, cam, u(lt) { V_.u(lt); V_.ls.children.slice(1).forEach((h, i) => h.scale.setScalar(1 + Math.max(0, Math.sin(lt * 30 + i)) * .04)); ck(cam, lt, [[0, [2.4, 1.7, 1.2], [4.5, 5.2, -4.2], 46], [1.8, [3.0, 1.9, -.4], [4.2, 3.3, -4.1], 42]], 0); shake(cam, lt, .1, .03, .5); } }; }, 'war');

// 3. Воробьям: воробей на ветке крутит головой
S(st(4), st(5), () => { const { s, cam } = base(); DAY(s); const t = tree(5, 3); s.add(t); const br = mesh(new THREE.CylinderGeometry(.025, .035, 1.6, 8), M('#4a3626'), .4, 3.2, .9); br.rotation.z = Math.PI / 2 - .2; s.add(br);
  const b = sparrow(1); b.position.set(.45, 3.27, .9); b.rotation.y = .6; b.userData.fold(); s.add(b);
  return { s, cam, u(lt) { b.userData.head.rotation.y = lt < .35 ? 0 : lt < .6 ? .7 : -.4; b.userData.head.rotation.z = lt > .6 ? .3 : 0; b.userData.body.position.y = Math.abs(Math.sin(lt * 7)) * .006;
    ck(cam, lt, [[0, [.75, 3.36, 1.45], [.45, 3.3, .9], 34], [.9, [.7, 3.34, 1.36], [.45, 3.3, .9], 30]], 0); } }; }, 'sparrow');

// 4. 4 кг зерна: воробей клюёт мешок
S(st(5), st(6), () => { const { s, cam } = base({ env: .5 }); DAY(s); const gnd = mesh(new THREE.PlaneGeometry(20, 20), M('#ffffff', { map: dirtTex(4, 4) }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const h = house({}); h.position.set(0, 0, -3.2); s.add(h); const sk = grainSack(); s.add(sk);
  const gr = []; for (let i = 0; i < 40; i++) { const g = mesh(new THREE.SphereGeometry(.012, 5, 4), M('#e0c060'), (hash(i) - .5) * .7, .012, .35 + hash(i + 1) * .3, false); s.add(g); gr.push(g); }
  const b = sparrow(1.3); b.position.set(.05, .8, 0); b.userData.fold(); s.add(b);
  return { s, cam, u(lt) { const pk = Math.max(0, Math.sin(lt * 9)); b.userData.body.rotation.x = pk * .5; b.userData.head.rotation.x = pk * .3; b.rotation.y = Math.sin(lt * 1.2) * .5;
    ck(cam, lt, [[0, [1.1, 1.3, 1.9], [0, .6, 0], 40], [3.7, [.6, 1.1, 1.35], [0, .7, 0], 36]], 0); } }; }, 'grain');

// 5. Значит, он ворует у народа: плакат «БЕЙ ВОРОБЬЯ!»
S(st(6), st(7), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const P = poster(1.6); const h = V_.hs[1]; P.position.set(-1.6, 1.55, -6.95); s.add(P);
  return { s, cam, u(lt) { V_.u(lt); ck(cam, lt, [[0, [-1.2, 1.7, -2.6], [-1.6, 1.6, -7], 46], [2.0, [-1.5, 1.85, -4.8], [-1.6, 1.85, -7], 40]], 0); hand(cam, lt); } }; }, 'thief');

// 6. С рассвета вся деревня выходит на улицу
S(st(7), st(8), () => { const { s, cam } = base(); DAWN(s); const V_ = village(s); const P = []; for (let i = 0; i < 9; i++) { const p = folk(i, i % 4 === 2); equip(p, i % 2 ? 'gong' : 'pot'); const hh = HOUSES[i % 7]; p.root.position.set(hh[0] * .8, 0, hh[1] * .8); s.add(p.root); P.push(p); }
  return { s, cam, u(lt) { V_.u(lt); P.forEach((p, i) => { const hh = HOUSES[i % 7], k = clamp(lt / 2.6); p.root.position.set(lerp(hh[0] * .78, hh[0] * .35, k) + (hash(i) - .5), 0, lerp(hh[1] * .78, hh[1] * .35, k)); p.root.rotation.y = Math.atan2(-hh[0], -hh[1]);
    const w = Math.sin(lt * 7 + i) * .4; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.set(-1.0, 0, .3); p.arms[0].el.rotation.x = -.5; p.live(lt, 0, i); });
    ck(cam, lt, [[0, [0, 6, 9], [0, .8, -2], 48], [2.6, [0, 3.2, 6.5], [0, 1, -2], 50]], 0); } }; }, 'dawn');

// 7. Кастрюли. Гонги. Барабаны. — три крупных плана подряд
S(st(8), st(9), () => { const { s, cam } = base(); DAY(s); const V_ = village(s);
  const a = folk(0); equip(a, 'pot'); a.root.position.set(-2, 0, 0); s.add(a.root); const b = folk(4); equip(b, 'gong'); b.root.position.set(0, 0, 1.5); s.add(b.root); const c = folk(5); equip(c, 'drum'); const d = drum(.3, .38); d.position.set(0, .55, .45); c.root.add(d); c.root.position.set(2.2, 0, 0); s.add(c.root);
  return { s, cam, u(lt) { V_.u(lt); [a, b, c].forEach((p, i) => { p.live(lt, 0, i); bang(p, lt, 13, i, 1, i === 2 ? 'drum' : 'pot'); p.setFace({ mouth: .5, browUp: .5 }); });
    const k = lt < .9 ? 0 : lt < 1.42 ? 1 : 2, l0 = [0, .9, 1.42][k], P = [a, b, c][k].root.position;
    ck(cam, lt - l0, [[0, [P.x + .5, 1.55, P.z + 1.2], [P.x, 1.25, P.z + .3], 40], [1, [P.x + .35, 1.5, P.z + .95], [P.x, 1.25, P.z + .3], 36]], 0); shake(cam, lt - l0, .02, .04, .2); } }; }, 'noise');

// 8. Стучат все. Даже дети.
S(st(9), st(10), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const C = crowd(s, 16, [0, 0], 5, { kids: true });
  const kid = folk(7, true); equip(kid, 'pot'); kid.root.position.set(.6, 0, 3.2); kid.root.rotation.y = Math.PI * .1; s.add(kid.root); const hat = pot(.13); hat.position.set(0, 1.86, 0); hat.rotation.x = Math.PI; kid.root.add(hat);
  return { s, cam, u(lt) { V_.u(lt); C.u(lt); kid.live(lt, 0, 3); bang(kid, lt, 14, 0); kid.setFace({ mouth: .6, smile: .6, browUp: .6 });
    ck(cam, lt, lt < 1.12 ? [[0, [-3, 4.5, 9], [0, 1, 0], 46], [1.12, [-1.5, 3.6, 8], [0, 1, 0], 46]] : [[1.12, [1.0, .75, 4.5], [.6, .85, 3.2], 46], [2.1, [1.05, .7, 4.2], [.6, .85, 3.2], 42]], 0); } }; }, 'all');

// 9. И есть одно правило: стая над крышами, снизу
S(st(10), st(11), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const F = flock(40, [0, 7, -3], 7); s.add(F);
  return { s, cam, u(lt) { V_.u(lt); F.userData.u(lt); ck(cam, lt, [[0, [0, .5, 4], [0, 7, -3], 56], [1.8, [.4, .6, 3.2], [0, 7.5, -3], 60]], 0); } }; }, 'rule');

// 10. Не дай воробью сесть: воробей пытается сесть на крышу, люди машут
S(st(11), st(12), () => { const { s, cam } = base(); DAY(s); const V_ = village(s, { banner: false }); const C = crowd(s, 10, [0, -5.5], 2.4, { seed: 20 }); const b = sparrow(1.4); s.add(b);
  return { s, cam, u(lt) { V_.u(lt); C.u(lt, 1.2, -.4); const k = clamp(lt / 1.2), up = lt > 1.2 ? eo(clamp((lt - 1.2) / .6)) : 0;
    b.position.set(lerp(-3, 0, k), lerp(5.5, 3.95, eo(k)) + up * 2.5, lerp(-5, -9, k)); b.rotation.y = Math.PI / 2; b.userData.flap(lt, 30); shake(cam, lt, 1.2, .03, .3);
    ck(cam, lt, [[0, [2.6, 2.6, -2.4], [-.5, 4, -8], 44], [2.2, [2.0, 2.8, -3.2], [0, 4.6, -8.5], 42]], 0); } }; }, 'rule2');

// 11. Воробей не может долго лететь без отдыха: крупно в полёте, крылья всё медленнее
S(st(12), st(13), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const b = sparrow(1.4); s.add(b);
  return { s, cam, u(lt) { V_.u(lt); const z = 6 - lt * 2.2; b.position.set(0, 4.2 - lt * .25 + Math.sin(lt * 6) * .05, z); b.rotation.set(.1 + lt * .05, Math.PI, 0); b.userData.flap(lt, 34 - lt * 9, 1 - lt * .15);
    ck(cam, lt, [[0, [.7, 4.35, z - .8], [0, 4.2, z], 40], [2.2, [.6, 4.1, z - .7], [0, 3.8, z], 40]], 0); cam.position.z = z - .8 + lt * .0; cam.lookAt(b.position); } }; }, 'fly');

// 12. Через несколько часов они падают с неба
S(st(13), st(14), () => { const { s, cam } = base(); DUSK(s); const V_ = village(s); const B = []; for (let i = 0; i < 22; i++) { const b = sparrow(1.3); s.add(b); B.push(b); }
  return { s, cam, u(lt) { V_.u(lt); B.forEach((b, i) => { const t0 = .2 + hash(i) * 2.0, x = (hash(i + 1) - .5) * 3, z = .5 + hash(i + 2) * 2.5, f = clamp((lt - t0) / .55);
    b.position.set(x, lerp(8, .06, f * f), z); b.rotation.set(f < 1 ? lt * 3 : 0, hash(i + 3) * 6, f < 1 ? lt * 2 : Math.PI / 2); if (f < 1) b.userData.flap(lt, 8, .4); else b.userData.fold(); b.visible = lt > t0 - .3; });
    ck(cam, lt, [[0, [1.6, 1.2, 5.6], [0, 1.2, 1.5], 46], [2.4, [1.3, .8, 5.0], [0, .5, 1.5], 44]], 0); } }; }, 'fall');

// 13. Пекин: польское посольство, стая влетает за стену
S(st(14), st(15), () => { const { s, cam } = base(); DAY(s); const gnd = mesh(new THREE.PlaneGeometry(200, 200), M('#8a8478', { roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const E_ = embassy(); s.add(E_); const F = flock(36, [0, 8, 10], 5); s.add(F);
  return { s, cam, u(lt) { E_.userData.u(lt); F.userData.u(lt); F.position.set(0, 0, -lt * 4.5); ck(cam, lt, [[0, [6, 3, 26], [0, 6, 0], 46], [2.7, [3, 4, 20], [0, 7, 0], 44]], 0); } }; }, 'peking');

// 14. Толпа два дня била в барабаны вокруг его стен
S(st(15), st(16), () => { const { s, cam } = base(); DUSK(s); const gnd = mesh(new THREE.PlaneGeometry(200, 200), M('#7a7468', { roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const E_ = embassy(); s.add(E_); const C = crowd(s, 18, [0, 10], 4.5, { seed: 40 }); C.P.forEach(({ p }) => { p.root.rotation.y = Math.PI + (hash(p.root.position.x) - .5) * .6; });
  return { s, cam, u(lt) { E_.userData.u(lt); C.u(lt, 1.1); ck(cam, lt, [[0, [5, 2.2, 17], [0, 2.5, 7], 50], [3.1, [-3, 2.6, 16], [0, 2.8, 7], 50]], 0); shake(cam, lt % .45, .01, .02, .15); } }; }, 'twodays');

// 15. Выносили лопатами
S(st(16), st(17), () => { const { s, cam } = base(); DAY(s); const gnd = mesh(new THREE.PlaneGeometry(40, 40), M('#8a8478', { roughness: 1 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd); const E_ = embassy(); E_.position.z = -12; s.add(E_);
  const sv = shovel(); s.add(sv); const on = []; for (let i = 0; i < 5; i++) { const b = sparrow(.9); b.userData.fold(); b.rotation.z = Math.PI / 2; s.add(b); on.push(b); }
  const pile = []; for (let i = 0; i < 18; i++) { const b = sparrow(.9); b.userData.fold(); b.position.set(1 + (hash(i) - .5) * .9, .05 + hash(i + 1) * .08, (hash(i + 2) - .5) * .6); b.rotation.set(0, hash(i) * 6, Math.PI / 2); s.add(b); pile.push(b); }
  return { s, cam, u(lt) { E_.userData.u(lt); const k = eo(clamp(lt / 1.6)); sv.position.set(lerp(-.6, .2, k), lerp(.35, .9, k), 0); sv.rotation.z = lerp(1.1, .9, k);
    on.forEach(b => b.visible = false); sv.position.set(1.15, .55 + Math.sin(lt * 2) * .02, -.1); sv.rotation.set(0, .4, .25);
    ck(cam, lt, [[0, [-.4, 1.2, 2.4], [1, .3, 0], 42], [2.7, [.1, .9, 1.7], [1, .3, 0], 38]], 0); } }; }, 'shovel');

// 16. Старый Ли устал
S(st(17), st(18), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const L_ = li(); equip(L_, 'gong'); L_.root.position.set(-4.2, 0, -2.6); L_.root.rotation.y = .5; s.add(L_.root);
  return { s, cam, u(lt) { V_.u(lt); L_.pose.pitch = .15; L_.live(lt, 0, 4); bang(L_, lt, 5, 0, .5); L_.setFace({ lidAdd: .25, mouth: .25, browUp: -.2 });
    ck(cam, lt, [[0, [-1.8, 1.6, -1.4], [-4.2, 1.45, -2.6], 44], [2.3, [-2.6, 1.6, -1.9], [-4.2, 1.5, -2.6], 40]], 0); } }; }, 'li');

// 17. Опустил руки. Всего на минуту.
S(st(18), st(19), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const L_ = li(); equip(L_, 'gong'); L_.root.position.set(-4.2, 0, -2.6); L_.root.rotation.y = .5; s.add(L_.root);
  return { s, cam, u(lt) { V_.u(lt); const k = eo(clamp((lt - .2) / .8)); L_.arms[0].sh.rotation.set(lerp(-1.15, -.15, k), 0, lerp(.45, .1, k)); L_.arms[0].el.rotation.set(lerp(-.5, -.1, k), 0, 0); L_.arms[1].sh.rotation.set(lerp(-1.0, -.1, k), 0, -.1); L_.arms[1].el.rotation.set(lerp(-.9, -.1, k), 0, 0);
    L_.pose.pitch = lerp(.15, .35, k); L_.live(lt, 0, 4); L_.setFace({ blink: lt > 1.0 ? 1 : 0, smile: .2 }); ck(cam, lt, [[0, [-2.0, 1.5, -.9], [-4.2, 1.2, -2.6], 44], [2.2, [-2.5, 1.45, -1.4], [-4.2, 1.2, -2.6], 42]], 0); } }; }, 'rest');

// 18. На его крышу сел воробей
S(st(19), st(20), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const h = V_.hs[LI_HOUSE]; const b = sparrow(1.5); s.add(b);
  const tgt = new THREE.Vector3(h.position.x, h.userData.roof + .12, h.position.z);
  return { s, cam, u(lt) { V_.u(lt); const k = clamp(lt / .9); b.position.set(tgt.x - (1 - eo(k)) * 2, tgt.y + (1 - eo(k)) * 1.2, tgt.z + (1 - eo(k)) * 1); b.rotation.y = 1.6;
    if (k < 1) b.userData.flap(lt, 30); else { b.userData.fold(); b.userData.head.rotation.y = lt > 1.4 ? .6 : 0; }
    ck(cam, lt, [[0, [tgt.x + 1.6, tgt.y - .2, tgt.z + 2.2], [tgt.x, tgt.y, tgt.z], 40], [1.9, [tgt.x + 1.1, tgt.y - .1, tgt.z + 1.5], [tgt.x, tgt.y + .05, tgt.z], 34]], 0); shake(cam, lt, .9, .02, .2); } }; }, 'roof');

// 19. Это видела вся деревня: все замерли и смотрят
S(st(20), st(21), () => { const { s, cam } = base(); DAY(s); const V_ = village(s); const C = crowd(s, 14, [1, 1], 3.6, { seed: 60 }); const h = V_.hs[LI_HOUSE];
  return { s, cam, u(lt) { V_.u(lt); C.P.forEach(({ p, i }) => { p.root.rotation.y = Math.atan2(h.position.x - p.root.position.x, h.position.z - p.root.position.z); p.pose.pitch = -.35; p.live(lt, 0, i); bang(p, 0, 0, 0, 0, 'pot'); p.setFace({ browUp: 1, lidAdd: -.15, mouth: .2 }); });
    ck(cam, lt, [[0, [-3.5, 1.7, -1.5], [2, 1.6, 3], 46], [1.6, [-3.0, 1.75, -1.0], [3, 1.6, 2], 44]], 0); } }; }, 'saw');

// 20. Вечером за Ли пришли люди с красными повязками
S(st(21), st(22), () => { const { s, cam } = base(); DUSK(s); const V_ = village(s, { lit: true }); const h = V_.hs[LI_HOUSE]; const G = [guard(0), guard(1)]; const lm = lamp(); G[0].arms[0].hand.add(lm); lm.position.y = -.35;
  const dp = new THREE.Vector3(0, 0, 2.9).applyEuler(h.rotation).add(h.position);
  G.forEach((g, i) => { g.root.position.set(dp.x + (i ? .7 : -.3), 0, dp.z + (i ? .2 : .1)); g.root.rotation.y = h.rotation.y + Math.PI; s.add(g.root); });
  return { s, cam, u(lt) { V_.u(lt); G.forEach((g, i) => { g.live(lt, 0, i + 7); g.arms[0].sh.rotation.set(-.6, 0, .1); }); const kn = lt > 1.4 && lt < 2.2; G[1].arms[1].sh.rotation.set(kn ? -1.6 - Math.max(0, Math.sin(lt * 18)) * .3 : -.1, 0, 0); G[1].arms[1].el.rotation.x = kn ? -.6 : 0;
    ck(cam, lt, [[0, [dp.x + 3.4, 1.3, dp.z + 3.6], [dp.x, 1.3, dp.z - .6], 44], [2.9, [dp.x + 2.0, 1.4, dp.z + 2.3], [dp.x + .2, 1.4, dp.z - .6], 40]], 0); } }; }, 'armbands');

// 21. Его гонг до сих пор лежит у колодца
S(st(22), st(23), () => { const { s, cam } = base(); DUSK(s); const V_ = village(s); const w = V_.well.position; const g = gong(.3); g.position.set(w.x - .9, .03, w.z + .5); g.rotation.set(-Math.PI / 2 + .05, 0, .3); s.add(g); const m = mallet(); m.position.set(w.x - .5, .05, w.z + .9); m.rotation.set(0, .4, Math.PI / 2); s.add(m);
  const lf = []; for (let i = 0; i < 6; i++) { const l = mesh(new THREE.PlaneGeometry(.08, .05), M('#a08040', { side: THREE.DoubleSide }), 0, 0, 0, false); s.add(l); lf.push(l); }
  return { s, cam, u(lt) { V_.u(lt); lf.forEach((l, i) => { l.position.set(w.x - 1.8 + ((lt * .6 + hash(i) * 3) % 3), .02 + Math.abs(Math.sin(lt * 2 + i)) * .05, w.z + .2 + hash(i + 1) * .9); l.rotation.set(lt * 2 + i, i, 0); });
    ck(cam, lt, [[0, [w.x - .1, .7, w.z + 2.3], [w.x - .9, .1, w.z + .5], 44], [2.4, [w.x - .4, .5, w.z + 1.5], [w.x - .9, .08, w.z + .5], 40]], 0); } }; }, 'gong');

// 22. Ночью ты стучишь один
S(st(23), st(24), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); equip(y, 'pot'); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 1.6); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); bang(y, lt, 6, 0, .7); y.setFace({ lidAdd: .2, mouth: .1 });
    ck(cam, lt, [[0, [0, 6, 9], [0, 1, 1.5], 44], [1.8, [.5, 4.2, 6.5], [0, 1, 1.5], 44]], 0); } }; }, 'night');

// 23. Рук ты уже не чувствуешь
S(st(24), st(25), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); equip(y, 'pot'); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 1.6); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); bang(y, lt, 4, 0, .45); y.arms.forEach(a => { a.sh.rotation.z += Math.sin(lt * 40) * .02; }); y.setFace({ lidAdd: .3, browUp: -.2 });
    ck(cam, lt, [[0, [-.7, 1.45, 2.6], [0, 1.2, 1.5], 42], [1.4, [-.6, 1.4, 2.4], [0, 1.2, 1.5], 38]], 0); } }; }, 'numb');

// крупная ладонь для «воробей в ладони»
function bigPalm() { const g = new THREE.Group(), sk = M('#f2cc9e', { roughness: .85 }); const p = mesh(new THREE.SphereGeometry(.5, 24, 16), sk, 0, 0, 0); p.scale.set(1, .32, 1.15); g.add(p);
  for (let i = 0; i < 4; i++) { const f = mesh(new THREE.CapsuleGeometry(.1, .45, 6, 12), sk, -.33 + i * .22, .12, .75); f.rotation.x = Math.PI / 2 - .5; g.add(f); } const th = mesh(new THREE.CapsuleGeometry(.11, .35, 6, 12), sk, -.6, .12, .1); th.rotation.set(Math.PI / 2 - .3, 0, .8); g.add(th);
  const sl = mesh(new THREE.CylinderGeometry(.46, .5, 1.2, 20), M('#ffffff', { map: clothTex('#34547e') }), 0, -.05, -1.1); sl.rotation.x = Math.PI / 2; g.add(sl); return g; }
// 24. И тут тебе в ладонь падает воробей
S(st(25), st(26), () => { const { s, cam } = base({ env: .3 }); NIGHT(s); const gnd = mesh(new THREE.PlaneGeometry(60, 60), M('#ffffff', { map: dirtTex(10, 10) }), 0, -1.4, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd); const P = bigPalm(); s.add(P);
  const lm = new THREE.PointLight('#ffae55', 3, 6, 1.4); lm.position.set(1.2, 1.2, 1.2); s.add(lm); const b = sparrow(3.2); s.add(b);
  return { s, cam, u(lt) { const t0 = 1.0, f = clamp((lt - t0 + .5) / .5); b.position.set(0, lerp(4, .32, f * f), .1); b.rotation.set(0, .5, f >= 1 ? Math.PI / 2 - .2 : lt * 4); if (f < 1) b.userData.flap(lt, 6, .3); else b.userData.fold();
    ck(cam, lt, [[0, [0, 3.2, 2.6], [0, .4, 0], 44], [2.4, [0, 2.8, 2.2], [0, .3, 0], 42]], 0); shake(cam, lt, t0, .06, .3); } }; }, 'palm');

// 25. Живой. Тёплый.
S(st(26), st(27), () => { const { s, cam } = base({ env: .3 }); NIGHT(s); const P = bigPalm(); s.add(P); const lm = new THREE.PointLight('#ffae55', 3, 6, 1.4); lm.position.set(1.2, 1.2, 1.2); s.add(lm);
  const b = sparrow(3.2); b.position.set(0, .32, .1); b.rotation.set(0, .5, Math.PI / 2 - .2); b.userData.fold(); s.add(b);
  return { s, cam, u(lt) { const br = 1 + Math.sin(lt * 9) * .04; b.userData.body.scale.set(br, br, 1); if (lt > .2) { b.rotation.z = lerp(Math.PI / 2 - .2, 0, eo(clamp((lt - .2) / .5))); b.position.y = lerp(.32, .36, clamp((lt - .2) / .5)); }
    b.userData.head.rotation.y = lt > 1.0 ? -.5 : 0; ck(cam, lt, [[0, [.6, 1.9, 2.2], [0, .45, .1], 40], [1.5, [.5, 1.7, 1.9], [0, .5, .1], 36]], 0); } }; }, 'alive');

// 26. Ты прячешь его под рубашку
S(st(27), st(28), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 1.6); s.add(lm);
  const b = sparrow(.9); b.userData.fold(); y.arms[0].hand.add(b); b.position.set(0, -.08, .05);
  return { s, cam, u(lt) { V_.u(lt); const k = eo(clamp(lt / 1.0)); y.arms[0].sh.rotation.set(lerp(-1.2, -.7, k), 0, lerp(.2, .6, k)); y.arms[0].el.rotation.set(lerp(-.4, -1.9, k), 0, lerp(0, -.6, k)); b.visible = lt < 1.0;
    y.pose.yaw = Math.sin(lt * 3) * .3; y.live(lt, 0, 2); y.look = [Math.sin(lt * 3) * .8, 0]; y.setFace({ browUp: .8, lidAdd: -.15 });
    ck(cam, lt, [[0, [.6, 1.4, 3.0], [0, 1.15, 1.5], 40], [1.6, [.4, 1.35, 2.6], [0, 1.15, 1.5], 38]], 0); } }; }, 'hide');

// 27. И стучишь дальше. Как будто ничего не было.
S(st(28), st(29), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); equip(y, 'pot'); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 1.6); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); bang(y, lt, 10, 0, 1); y.setFace({ smile: lt > 1.1 ? .35 : 0, browUp: .5, lidAdd: -.1 }); y.look = [lt > 1.1 ? .5 : 0, 0];
    ck(cam, lt, [[0, [-1.6, 1.5, 3.4], [0, 1.3, 1.5], 40], [2.6, [1.4, 1.5, 3.3], [0, 1.35, 1.5], 38]], 0); } }; }, 'keep');

// 28. Сзади шаги: из темноты идёт фигура с фонарём
S(st(29), st(30), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); const V_ = village(s, { banner: false }); const y = you(); equip(y, 'pot'); y.root.position.set(0, 0, 1.5); s.add(y.root); const G = guard(0); const lm = lamp(); G.arms[0].hand.add(lm); lm.position.y = -.35; s.add(G.root);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); bang(y, lt, 10, 0, .8); const z = lerp(-7, -4.2, lt / 1.0); G.root.position.set(-.6, 0, z); const w = Math.sin(lt * 7) * .4; G.legs[0].rotation.x = w; G.legs[1].rotation.x = -w; G.arms[0].sh.rotation.set(-.6, 0, .1); G.live(lt, 0, 7);
    ck(cam, lt, [[0, [.5, 1.2, 3.2], [-.3, 1.2, -4], 40], [1.0, [.45, 1.15, 3.0], [-.4, 1.2, -4], 38]], 0); } }; }, 'steps');

// 29. Красная повязка встаёт рядом
S(st(30), st(31), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); equip(y, 'pot'); y.root.position.set(0, 0, 1.5); s.add(y.root); const G = guard(0); G.root.position.set(.62, 0, 1.4); G.root.rotation.y = -.25; s.add(G.root); const lm = lamp(); lm.position.set(.7, 0, 1.0); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); bang(y, lt, 10, 0, .7); y.look = [.5, 0]; y.setFace({ browUp: 1, lidAdd: -.2 }); G.live(lt, 0, 7); G.arms.forEach(a => { a.sh.rotation.set(-.1, 0, 0); });
    ck(cam, lt, [[0, [.2, 1.45, 4.0], [.3, 1.2, 1.45], 42], [1.8, [.3, 1.4, 3.4], [.3, 1.2, 1.45], 40]], 0); } }; }, 'stand');

// 30. Он слушает: лицо крупно, голова наклонена
S(st(31), st(32), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const G = guard(0); G.root.position.set(.62, 0, 1.4); G.root.rotation.y = -.6; s.add(G.root); const lm = lamp(); lm.position.set(.9, 0, 2.0); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); G.pose.yaw = .25; G.pose.pitch = .02; G.live(lt, 0, 7); G.head.rotation.z = .25; G.look = [-.6, .1]; G.setFace({ lidAdd: .25, browUp: -.4 });
    ck(cam, lt, [[0, [.1, 1.38, 2.4], [.62, 1.52, 1.4], 36], [1.1, [.15, 1.4, 2.25], [.62, 1.52, 1.4], 32]], 0); } }; }, 'listen');

// 31. И тут у тебя под рубашкой…: твоё лицо, медленный наезд
S(st(32), st(33), () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 2.1); s.add(lm);
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); y.arms.forEach(a => a.sh.rotation.set(-.2, 0, 0)); y.look = [0, -.7]; y.pose.pitch = .2; y.setFace({ browUp: 1, lidAdd: -.25, mouth: .15 });
    ck(cam, lt, [[0, [0, 1.6, 2.6], [0, 1.4, 1.5], 36], [1.7, [0, 1.58, 2.3], [0, 1.45, 1.5], 30]], 0); } }; }, 'shirt');

// 32. …кто-то чирикает: грудь крупно, из-под рубашки высовывается клюв
S(st(33), END, () => { const { s, cam } = base({ env: .25 }); NIGHT(s); const V_ = village(s, { banner: false }); const y = you(); y.root.position.set(0, 0, 1.5); s.add(y.root); const lm = lamp(); lm.position.set(.7, 0, 2.1); s.add(lm);
  const b = sparrow(.75); b.position.set(0, 1.02, 1.66); s.add(b); b.userData.fold();
  return { s, cam, u(lt) { V_.u(lt); y.live(lt, 0, 2); y.arms.forEach(a => a.sh.rotation.set(-.2, 0, 0)); y.setFace({ browUp: 1, lidAdd: -.25 }); const k = eo(clamp((lt - .75) / .3)); b.position.z = 1.6 + k * .1; b.visible = lt > .7; b.userData.head.rotation.x = -.3 + Math.max(0, Math.sin((lt - .8) * 18)) * .25 * (lt < 1.8 ? 1 : 0);
    ck(cam, lt, [[0, [0, 1.1, 2.6], [0, 1.02, 1.5], 30], [1.0, [0, 1.06, 2.3], [0, 1.02, 1.5], 26], [3.8, [0, 1.05, 2.15], [0, 1.02, 1.5], 24]], 0); shake(cam, lt, .78, .02, .25); } }; }, 'chirp');
