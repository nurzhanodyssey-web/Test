// Серия 9: Сталин, Москва 1937. Планы привязаны к таблице фраз TL (voice_fast.mp3, atempo 1.06, silencedetect).
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, snowTex,
  wallpaperTex, plasterTex, newsTex, building, kremlinStar, emka, door, stove, primus, pan, ktable, laundry, bulb, suitcase, bed, clock, bell } from './kit_s.js';
import { toonChar, clothTex, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

/* ---------- тайминги фраз ---------- */
export const TL = [[0.0, 4.67, "Один из этих правителей сбежал из клетки! Посмотрим, к кому ты попадёшь сегодня!"], [5.18, 6.14, "Сталин."],
  [6.72, 9.67, "Москва. Тысяча девятьсот тридцать седьмой год."], [10.26, 13.28, "Ты живёшь в коммуналке. Семь семей, одна кухня."],
  [13.69, 16.44, "На входной двери список: кому сколько звонков."], [16.82, 18.33, "Тебе — один длинный."],
  [19.11, 21.29, "По ночам по городу ездят чёрные машины."], [21.63, 23.13, "Люди зовут их «воронками»."],
  [23.76, 25.77, "У многих под кроватью собранный чемодан."], [26.08, 26.86, "На всякий случай."],
  [27.46, 28.69, "И есть одно правило."], [29.15, 31.46, "Не порти газету с его портретом."],
  [31.93, 34.61, "Ни пятна. Ни дырки. Ни сгиба."], [35.56, 37.72, "Соседка Вера завернула в «Правду» селёдку."],
  [38.19, 39.46, "На кухне все промолчали."], [40.08, 42.31, "А ночью у подъезда остановилась машина."],
  [42.93, 44.79, "Утром на её двери висела печать."], [45.64, 47.93, "Вечером ты топишь печку старыми газетами."],
  [48.25, 50.27, "И на последнем листе видишь его лицо."], [50.79, 51.85, "Половина уже в огне."],
  [52.40, 53.28, "Ты оборачиваешься."], [53.74, 55.96, "В дверях стоит сосед. Он всё видел."],
  [56.51, 57.43, "Он молча уходит."], [58.23, 59.01, "Три часа ночи."],
  [59.56, 61.09, "Под окном останавливается машина."], [61.47, 62.35, "Хлопают дверцы."],
  [62.67, 65.55, "Шаги на лестнице. Третий этаж. Четвёртый."], [66.18, 67.85, "Шаги стихают у твоей двери."],
  [68.52, 70.94, "Звонок. Один длинный."]];
export const END = 72.6;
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
const hand = (cam, t, k = 1) => { cam.position.x += Math.sin(t * 1.3) * .006 * k; cam.position.y += Math.sin(t * 1.7 + 1) * .005 * k; cam.rotation.z += Math.sin(t * .9) * .004 * k; };

/* ---------- персонажи ---------- */
const you = () => toonChar({ skin: '#eec39a', shirtTex: clothTex('#6a7a8a'), collar: '#e8e4da', pants: '#3a3a42', shoes: '#2a1a10', hair: 'short', hairCol: '#3a2414', belt: '#2a1a10',
  face: { eyeR: 33, lid: .18, brow: -.1, browCol: '#3a2414', smile: 0, mouthW: 13, freckles: true } });
const vera = () => toonChar({ skin: '#f2cfac', shirtTex: clothTex('#5a6a8a'), collar: '#e8e0d0', robe: '#4a5a7a', shoes: '#2a1a10', hat: 'veil', hatCol: '#b8443a', hair: 'bun', hairCol: '#6a3a1a',
  face: { eyeR: 33, lid: .22, brow: -.05, browCol: '#5a3018', mouthW: 12, smile: .2, freckles: true } });
const auntie = (i = 0) => toonChar({ skin: ['#eebd98', '#e6b48e'][i % 2], bulk: 1.2, shirtTex: clothTex(['#7a5a4a', '#5a6a4a'][i % 2]), collar: '#d8d0c0', robe: ['#6a4a3a', '#4a5a3a'][i % 2], shoes: '#2a1a10',
  hat: 'veil', hatCol: ['#d8d0b8', '#5a4a6a'][i % 2], hair: 'bun', hairCol: '#5a4a3a', face: { eyeR: 28, lid: .4, brow: .25, browCol: '#4a3a2a', mouthW: 12, smile: -.25, wrinkles: true } });
const sosed = () => toonChar({ skin: '#e2b08a', bulk: 1.15, shirtTex: clothTex('#5a5a4a'), collar: '#d8d4c8', pants: '#2a2a30', shoes: '#1a1210', hair: 'bald', hairCol: '#4a3a2a', belt: '#1a1210',
  face: { eyeR: 26, lid: .5, brow: .35, browCol: '#2a1a10', browThick: 1.3, iris: '#1a1008', mouthW: 12, smile: -.2, mustache: '#2a1a10', wrinkles: true } });
const nkvd = (i = 0) => toonChar({ skin: ['#e0b08a', '#d8a47e'][i % 2], shirtTex: clothTex('#1e1f24'), collar: '#1e1f24', robe: '#1a1b20', shoes: '#0a0a0c', hat: 'mao', hatCol: '#2a3a7a', belt: '#3a2414',
  face: { eyeR: 26, lid: .6, brow: .5, browCol: '#1a120c', browThick: 1.3, iris: '#0a0604', mouthW: 11, smile: -.3, stubble: true } });
const walk = (p, lt, sp = 7, ph = 0, a = .45) => { const w = Math.sin(lt * sp + ph) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; };

/* ---------- свет ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .35) * .6; if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]); if (o.bg) s.background = new THREE.Color(o.bg);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .03, 400); return { s, cam }; }
const NIGHT = (s, k = 1) => { sky(s, '#05070e', '#141a2c', '#2a2c3a'); return dayLights(s, { pos: [-10, 20, 12], si: .9 * k, hi: .55 * k, sun: '#8aa0d8', sky: '#4a5a8a', ground: '#1a1a22' }); };
const INDOOR = (s, k = 1, col = '#d8c8a8') => { const h = new THREE.HemisphereLight(col, '#2a2018', .55 * k); s.add(h); return h; };
const MORNING = s => { sky(s, '#8aa0c0', '#c8d0d8', '#e0e0e0'); return dayLights(s, { pos: [8, 10, 10], si: 1.2, hi: .7, sun: '#d8e4f4', sky: '#c0cce0', ground: '#4a4a50' }); };

/* ---------- окружение ---------- */
function snow(s, n = 900, A = [30, 14, 30], c = [0, 0, 0], size = .09) {
  const g = new THREE.BufferGeometry(), p = new Float32Array(n * 3); for (let i = 0; i < n; i++) { p[i * 3] = (hash(i) - .5) * A[0]; p[i * 3 + 1] = hash(i + 1) * A[1]; p[i * 3 + 2] = (hash(i + 2) - .5) * A[2]; }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3)); const P = new THREE.Points(g, new THREE.PointsMaterial({ map: softTex(), size, transparent: true, opacity: .85, depthWrite: false, color: '#dde6f4' }));
  P.position.set(...c); s.add(P); const b = p.slice();
  P.userData.u = t => { for (let i = 0; i < n; i++) { p[i * 3 + 1] = ((b[i * 3 + 1] - t * (.9 + hash(i + 5) * .6)) % A[1] + A[1]) % A[1]; p[i * 3] = b[i * 3] + Math.sin(t * .8 + i) * .3; } g.attributes.position.needsUpdate = true; }; return P; }
function lamp(s, x, z, h = 4.5) { s.add(mesh(new THREE.CylinderGeometry(.06, .08, h, 8), M('#1a1a1c', { metalness: .5 }), x, h / 2, z)); s.add(mesh(new THREE.SphereGeometry(.16, 12, 8), E('#ffd090', 3), x, h, z, false)); const g = glow('#ffc070', 2.4, .55); g.position.set(x, h, z); s.add(g);
  const L = new THREE.PointLight('#ffc27a', 9, 14, 1.6); L.position.set(x, h - .2, z); s.add(L); return L; }
// улица: снег, дома по обе стороны (фасады к дороге вдоль оси z), фонари, звезда
function street(s, o = {}) {
  const gnd = mesh(new THREE.PlaneGeometry(200, 200), M('#ffffff', { map: snowTex(30, 30), roughness: .85 }), 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  const rd = mesh(new THREE.PlaneGeometry(7, 200), M('#30343e', { roughness: .55, metalness: .1 }), 0, .01, 0, false); rd.rotation.x = -Math.PI / 2; s.add(rd);
  const blds = [];
  for (let i = -4; i <= 3; i++) for (const sd of [-1, 1]) { const b = building({ w: 14, fl: 5 + (i + 9) % 2, i: i + (sd > 0 ? 5 : 0), litK: o.litK ?? .7, door: i === 0 && sd < 0 && o.door }); b.position.set(sd * 8, 0, i * 15); b.rotation.y = -sd * Math.PI / 2; s.add(b); blds.push(b); }
  if (o.lamps !== false) for (const z of o.lamps || [6, -12]) lamp(s, -4.6, z);
  if (o.star !== false) { const k = kremlinStar(); k.position.set(o.starX ?? 6, 30, -70); k.scale.setScalar(2.6); s.add(k); }
  s.fog = new THREE.Fog('#141a28', 18, 85); return blds;
}
// комната: пол, три стены, потолок (передней стены нет — там камера)
function room(s, o = {}) { const w = o.w || 4, d = o.d || 5, h = o.h || 3, g = new THREE.Group(); s.add(g);
  const fl = mesh(new THREE.PlaneGeometry(w, d), M('#ffffff', { map: plankTex(w / 1.2, d / 1.2, o.floor || [96, 70, 48]), roughness: .75 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const wm = M('#ffffff', { map: wallpaperTex(w / 1.2, h / 1.2, o.wp || '#8a7a5a'), roughness: .9 }), wm2 = M('#ffffff', { map: wallpaperTex(d / 1.2, h / 1.2, o.wp || '#8a7a5a'), roughness: .9 });
  const bk = mesh(new THREE.PlaneGeometry(w, h), wm, 0, h / 2, -d / 2, false); g.add(bk);
  for (const sd of [-1, 1]) { const sw = mesh(new THREE.PlaneGeometry(d, h), wm2, sd * w / 2, h / 2, 0, false); sw.rotation.y = -sd * Math.PI / 2; g.add(sw); }
  if (o.front) { const fw = mesh(new THREE.PlaneGeometry(w, h), wm, 0, h / 2, d / 2, false); fw.rotation.y = Math.PI; g.add(fw); }
  const ce = mesh(new THREE.PlaneGeometry(w, d), M('#d8d0c0', { roughness: 1 }), 0, h, 0, false); ce.rotation.x = Math.PI / 2; g.add(ce);
  const sk = M('#3a2a1e'); g.add(mesh(new THREE.BoxGeometry(w, .14, .03), sk, 0, .07, -d / 2 + .015)); for (const sd of [-1, 1]) g.add(mesh(new THREE.BoxGeometry(.03, .14, d), sk, sd * (w / 2 - .015), .07, 0));
  return g; }
// окно с ночью за стеклом
function windowN(o = {}) { const g = new THREE.Group(), fm = M('#d8d0c0', { roughness: .6 });
  const nt = ctex(128, 192, (c, w, h) => { const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, o.day ? '#a8b8d0' : '#0a1020'); gr.addColorStop(1, o.day ? '#d8dce4' : '#1e2840'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    if (!o.day) for (let i = 0; i < 14; i++) { c.fillStyle = hash(i) > .6 ? '#ffc070' : '#20283a'; c.fillRect(hash(i + 1) * w, h * .55 + hash(i + 2) * h * .4, 8, 10); } });
  g.add(mesh(new THREE.PlaneGeometry(1.1, 1.5), new THREE.MeshBasicMaterial({ map: nt }), 0, 0, -.02, false));
  for (const x of [-.57, 0, .57]) g.add(mesh(new THREE.BoxGeometry(.06, 1.6, .08), fm, x, 0, 0)); for (const y of [-.77, .2, .77]) g.add(mesh(new THREE.BoxGeometry(1.2, .06, .08), fm, 0, y, 0));
  g.add(mesh(new THREE.BoxGeometry(1.3, .06, .25), fm, 0, -.8, .1)); return g; }
const table = (col = '#6a4a30') => { const g = new THREE.Group(), m = M(col, { roughness: .6 }); g.add(mesh(new THREE.BoxGeometry(1.1, .05, .75), M('#ffffff', { map: plankTex(1, 1, [110, 80, 52]), roughness: .6 }), 0, .76, 0)); for (const [x, z] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) g.add(mesh(new THREE.BoxGeometry(.05, .76, .05), m, x * .5, .38, z * .32)); return g; };
const oilcloth = () => mesh(new THREE.BoxGeometry(1.12, .005, .77), M('#ffffff', { map: ctex(128, 128, (c, w, h) => { c.fillStyle = '#d8d0b8'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(160,40,40,.5)'; for (let y = 0; y < h; y += 16) for (let x = (y / 16 % 2) * 8; x < w; x += 16) c.fillRect(x, y, 8, 8); }, [3, 2]), roughness: .4 }), 0, .79, 0, false);
function herring() { const g = new THREE.Group(), m = M('#9aa8b4', { metalness: .55, roughness: .3 }); const b = mesh(new THREE.SphereGeometry(.1, 16, 10), m); b.scale.set(1.9, .35, .55); g.add(b);
  const tl = mesh(new THREE.ConeGeometry(.06, .12, 3), m, -.23, 0, 0); tl.rotation.z = Math.PI / 2; tl.scale.z = .3; g.add(tl); g.add(mesh(new THREE.SphereGeometry(.012, 8, 6), M('#111'), .15, .015, .035)); return g; }
// газета, лежащая плашмя, с отгибаемой правой половиной
function flatNews(s = 1) { const g = new THREE.Group(), tex = newsTex(); g.rotation.x = -Math.PI / 2; const w = .512 * s, h = .7 * s;
  const tl = tex.clone(); tl.repeat.set(.5, 1); tl.offset.set(0, 0); tl.needsUpdate = true; const tr = tex.clone(); tr.repeat.set(.5, 1); tr.offset.set(.5, 0); tr.needsUpdate = true; tex.userData.clones.push(tl, tr);
  const mt = (t) => new THREE.MeshStandardMaterial({ map: t, roughness: .95, side: THREE.DoubleSide, transparent: true, alphaTest: .05 });
  g.add(mesh(new THREE.PlaneGeometry(w / 2, h), mt(tl), -w / 4, 0, 0, false)); const piv = new THREE.Group(); g.add(piv); piv.add(mesh(new THREE.PlaneGeometry(w / 2, h), mt(tr), w / 4, 0, .002, false));
  g.userData = { tex, piv }; return g; }
// газета вертикально (в руках/на стене)
function news(s = 1) { const tex = newsTex(); const m = new THREE.Mesh(new THREE.PlaneGeometry(.512 * s, .7 * s), new THREE.MeshStandardMaterial({ map: tex, roughness: .95, side: THREE.DoubleSide, transparent: true, alphaTest: .05 })); m.userData.tex = tex; return m; }
function embers(n = 60, spread = .5) { const g = new THREE.Group(); for (let i = 0; i < n; i++) { const e = glow(hash(i) > .5 ? '#ffa040' : '#ff6020', .05 + hash(i + 1) * .06, .9); g.add(e); }
  g.userData.u = t => g.children.forEach((e, i) => { const ph = (t * (.4 + hash(i + 2) * .5) + hash(i + 3)) % 1; e.position.set((hash(i + 4) - .5) * spread + Math.sin(t * 3 + i) * .05, ph * 1.4, (hash(i + 5) - .5) * .2); e.material.opacity = .9 * (1 - ph); }); return g; }

// квартира: коридор с дверями (вдоль -z), бельё, лампочка
function corridor(s, o = {}) { const R = room(s, { w: 2.4, d: 14, h: 3, wp: '#7a6a4a', floor: [90, 64, 44] });
  for (let i = 0; i < 5; i++) for (const sd of [-1, 1]) { if (o.skip && o.skip(i, sd)) continue; const d = door({ seal: o.seal && i === 1 && sd < 0 }); d.position.set(sd * 1.19, 0, 4.5 - i * 2.6); d.rotation.y = -sd * Math.PI / 2; s.add(d); }
  const ln = laundry(6, 2.2); ln.position.set(0, 2.55, -1.5); ln.rotation.y = .05; s.add(ln); const ln2 = laundry(5, 2.2); ln2.position.set(0, 2.6, -5); s.add(ln2);
  // вешалка с пальто, корыто на стене, велосипедное колесо
  for (let i = 0; i < 3; i++) { const c = mesh(new THREE.CylinderGeometry(.12, .2, .9, 10), M(['#3a3028', '#2a2a30', '#5a4a38'][i]), 1.05, 1.5, 6 - i * .3); s.add(c); }
  const tub = mesh(new THREE.CylinderGeometry(.35, .3, .2, 20, 1, true), M('#8a8a8a', { metalness: .7, roughness: .4, side: THREE.DoubleSide }), -1.1, 1.8, -3.8); tub.rotation.z = Math.PI / 2; s.add(tub);
  const wh = mesh(new THREE.TorusGeometry(.33, .02, 8, 30), M('#1a1a1a'), 1.12, 2.2, -2.6); wh.rotation.y = Math.PI / 2; s.add(wh);
  const bs = []; for (const z of o.bulbs || [3, -3]) { const b = bulb(true); b.position.set(0, 2.45, z); s.add(b); bs.push(b); } return bs; }
// кухня: три стола у стены, семь примусов, кастрюли, бельё
function kitchen(s) { room(s, { w: 6, d: 5, h: 3, wp: '#6a7a6a', floor: [80, 70, 60] });
  const pr = [];
  [[-1.9, 2], [0, 3], [1.9, 2]].forEach(([x, n], k) => { const t = ktable(['#5a4030', '#4a5a3a', '#6a4a3a'][k]); t.position.set(x, 0, -2.1); s.add(t);
    for (let i = 0; i < n; i++) { const p = primus(); p.position.set(x - .3 * (n - 1) / 2 + i * .3, .83, -2.1); s.add(p); pr.push(p); const pn = pan(['#5a6a7a', '#8a3a2a', '#6a6a5a'][(i + k) % 3]); pn.position.set(p.position.x, 1.05, -2.1); pn.scale.setScalar(.9); s.add(pn); } });
  const sink = mesh(new THREE.BoxGeometry(.8, .25, .5), M('#c8ccd0', { metalness: .5, roughness: .3 }), 2.6, .9, 0); sink.rotation.y = -Math.PI / 2; s.add(sink);
  const ln = laundry(6, 5); ln.position.set(0, 2.6, -.6); s.add(ln);
  // полки с банками
  const sh = mesh(new THREE.BoxGeometry(5, .04, .25), M('#5a4030'), 0, 1.9, -2.38); s.add(sh); for (let i = 0; i < 14; i++) s.add(mesh(new THREE.CylinderGeometry(.06, .06, .16, 10), M(['#c8b888', '#8a9a7a', '#a86a4a', '#d8d8d0'][i % 4], { roughness: .4 }), -2.3 + i * .35, 2.0, -2.38));
  const b = bulb(true); b.position.set(0, 2.5, -.6); s.add(b); return { b, pr }; }

/* ---------- планы ---------- */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });

// 0. Рулетка
S(0, st(2), () => buildRoulette({ cast: CAST, winner: 'stalin', pool: ['napoleon', 'ivan', 'caligula', 'nero', 'dracula'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Москва, ночь, снег, кремлёвская звезда → улица
S(st(2), st(3), () => { const { s, cam } = base({ env: .3 }); NIGHT(s); street(s, { starX: 2 }); const sn = snow(s, 1500, [30, 16, 40], [0, 0, 0]);
  return { s, cam, u(lt) { sn.userData.u(lt); ck(cam, lt, [[0, [1, 14, 16], [2, 33, -70], 42], [3.4, [0, 3.2, 18], [1, 5, -20], 50]]); } }; }, 'moscow');

// 2. Коммуналка: коридор, ты идёшь навстречу
S(st(3), 11.7, () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .8); corridor(s); const y = you(); s.add(y.root);
  return { s, cam, u(lt) { y.root.position.set(.1, 0, -4 + lt * 1.3); walk(y, lt, 7); y.live(lt, 0, 1); y.pose.pitch = .05; ck(cam, lt, [[0, [-.3, 1.6, 3.6], [0, 1.45, -4], 50], [1.6, [-.2, 1.55, 2.6], [0, 1.5, -2], 46]], 0); } }; }, 'flat');

// 3. Кухня: семь примусов, соседки
S(11.7, st(4), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .7); const K = kitchen(s); const w1 = auntie(0), w2 = auntie(1), v = vera(); [[w1, -1.9, -1.45, Math.PI + .5], [w2, 1.9, -1.45, Math.PI - .5], [v, .35, -.5, .15]].forEach(([p, x, z, r]) => { p.root.position.set(x, 0, z); p.root.rotation.y = r; s.add(p.root); });
  const steam = []; for (let i = 0; i < 4; i++) { const g = glow('#e8e8f0', .6, .2); s.add(g); steam.push(g); }
  return { s, cam, u(lt) { [w1, w2, v].forEach((p, i) => { p.live(lt, 0, i + 3); p.arms[0].sh.rotation.x = -.9 + Math.sin(lt * 3 + i) * .2; p.arms[0].el.rotation.x = -.6; });
    steam.forEach((g, i) => { const ph = (lt * .5 + i / 4) % 1; g.position.set(-1.9 + i * 1.25, 1.2 + ph * 1.2, -2.1); g.material.opacity = .25 * (1 - ph); });
    ck(cam, lt, [[0, [-1.6, 1.8, 2.3], [-.4, 1.1, -1.8], 58], [1.6, [1.4, 1.75, 2.3], [.4, 1.1, -1.8], 58]], 0); } }; }, 'kitchen');

// 4. Входная дверь со списком
S(st(4), st(5), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .9); room(s, { w: 3, d: 3, h: 3, wp: '#7a6a4a' }); const d = door({ list: true }); d.position.set(0, 0, -1.48); s.add(d); const b = bulb(true); b.position.set(.4, 2.5, -.2); b.userData.set(.45); s.add(b);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [.5, 1.5, 1.3], [0, 1.25, -1.48], 46], [2.7, [-.1, 1.56, -.55], [-.15, 1.53, -1.48], 38]], 0); } }; }, 'list');

// 5. «Тебе — один длинный»: строка списка и красная кнопка
S(st(5), st(6), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .9); room(s, { w: 3, d: 3, h: 3, wp: '#7a6a4a' }); const d = door({ list: true }); d.position.set(0, 0, -1.48); s.add(d); const b = bulb(true); b.position.set(.2, 2.3, -.3); b.userData.set(.4); s.add(b);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [-.15, 1.4, -.92], [-.15, 1.385, -1.48], 36], [.8, [-.1, 1.4, -.92], [-.1, 1.385, -1.48], 36], [1.5, [.45, 1.36, -.95], [.62, 1.33, -1.48], 34]], 0); } }; }, 'you1');

// 6. Ночная улица, чёрная машина едет с фарами
S(st(6), st(7), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); street(s, { star: false, litK: .6 }); const sn = snow(s, 1200, [24, 10, 40], [0, 0, 0]); const c = emka(); s.add(c);
  return { s, cam, u(lt) { sn.userData.u(lt); c.position.set(1.4, 0, -30 + lt * 9); ck(cam, lt, [[0, [-2.4, .5, 6], [1.4, .8, -20], 40], [2.5, [-2.2, .45, 5.4], [1.4, .9, -8], 44]], 0); } }; }, 'car');

// 7. «Воронок» проезжает — окна одно за другим гаснут
S(st(7), st(8), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); const B = street(s, { star: false, litK: .35, lamps: [-30] }); const sn = snow(s, 900, [24, 14, 30], [0, 0, 0]); const c = emka(); c.rotation.y = Math.PI; s.add(c);
  const wins = []; B.forEach(b => { let cur = null; b.children.forEach(ch => { if (ch.isMesh && ch.material.emissiveIntensity === 1.1) { cur = { m: ch, g: [] }; wins.push(cur); } else if (cur && (ch.isSprite || ch.isPointLight)) cur.g.push(ch); }); });
  return { s, cam, u(lt) { sn.userData.u(lt); c.position.set(-1.4, 0, 8 - lt * 9);
    wins.forEach((w, i) => { const off = lt > .3 + hash(i * 1.7) * 1.2; w.m.material.emissiveIntensity = off ? 0 : 1.1; w.g.forEach(x => { if (x.isSprite) x.material.opacity = off ? 0 : .3; else x.intensity = off ? 0 : 2; }); });
    ck(cam, lt, [[0, [-2, 1, 10], [8, 7, -6], 50], [1.6, [-2.4, 1.2, 9], [8, 8, -10], 50]], 0); } }; }, 'voronok');

// 8. Под кроватью — собранный чемодан
function yourRoom(s, o = {}) { room(s, { w: 4, d: 4.4, h: 3, wp: '#6a5a4a' }); const bd = bed(); bd.position.set(-1.3, 0, -1); s.add(bd); const sc = suitcase(); sc.position.set(-1.25, 0, -.8); sc.rotation.y = .1; s.add(sc);
  const wn = windowN(o); wn.position.set(.3, 1.6, -2.18); s.add(wn); const st0 = stove(); st0.position.set(1.4, 0, -1.7); s.add(st0); const tb = table(); tb.position.set(.6, 0, .4); s.add(tb);
  const moon = new THREE.SpotLight('#8aa8e8', o.moon ?? 14, 12, .6, .6, 1.2); moon.position.set(.3, 2.4, -3); moon.target.position.set(-.8, 0, 0); s.add(moon); s.add(moon.target);
  return { bd, sc, wn, st0, tb, moon }; }
S(st(8), st(9), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .35, '#8a9ac0'); const R = yourRoom(s); R.st0.userData.L.intensity = 0; R.st0.userData.fire.material.emissiveIntensity = 0; R.st0.userData.gl.material.opacity = 0;
  const L = new THREE.PointLight('#ffd8a0', 2.5, 4, 1.5); L.position.set(-.7, .3, .1); s.add(L);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [-.2, .38, .9], [-1.25, .12, -.8], 44], [2.0, [-.65, .3, .2], [-1.25, .1, -.8], 40]], 0); } }; }, 'suitcase');

// 9. «На всякий случай»: ты не спишь, по потолку ползёт свет фар
S(st(9), st(10), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .35, '#8a9ac0'); const R = yourRoom(s); R.st0.userData.L.intensity = 1; const y = you(); y.root.rotation.x = -Math.PI / 2; y.root.position.set(-1.3, .72, -.1); s.add(y.root);
  const bl = mesh(new THREE.BoxGeometry(.85, .3, 1.4), M('#6a5a7a', { roughness: 1 }), -1.3, .82, -.75); s.add(bl);
  const sw = new THREE.SpotLight('#fff0d0', 40, 10, .25, .6, 1); s.add(sw); s.add(sw.target);
  return { s, cam, u(lt) { y.live(lt, 0, 2); y.look = [.1, -.4]; y.setFace({ browUp: .5 }); sw.position.set(.3, 1.6, -2.6); sw.target.position.set(lerp(1.8, -2, lt / 1.4), 3, lerp(-1.2, 1.2, lt / 1.4));
    ck(cam, lt, [[0, [-1.3, 1.95, -.7], [-1.3, .9, -1.65], 44], [1.4, [-1.3, 1.75, -.85], [-1.3, .9, -1.68], 40]], 0); } }; }, 'awake');

// 10. «И есть одно правило»: газета на столе под лампой
S(st(10), st(11), () => { const { s, cam } = base({ env: .25 }); INDOOR(s, .4); const R = yourRoom(s); const b = bulb(true); b.position.set(.6, 2.0, .4); s.add(b); const N = flatNews(1); N.position.set(.6, .8, .4); N.userData.tex.userData.draw(); s.add(N);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [1.6, 1.7, 2.2], [.6, .8, .4], 44], [1.6, [1.0, 1.6, 1.2], [.6, .8, .4], 40]], 0); } }; }, 'rule');

// 11. Портрет крупно
S(st(11), st(12), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .5); room(s, { w: 3, d: 3, h: 3 }); const tb = table(); s.add(tb); const N = flatNews(1); N.position.set(0, .8, 0); s.add(N); const b = bulb(true); b.position.set(0, 1.9, 0); s.add(b);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [0, 1.45, .3], [0, .8, -.04], 34], [2.3, [0, 1.15, .12], [0, .8, -.06], 32]], 0); hand(cam, lt); } }; }, 'rule2');

// 12. Ни пятна. Ни дырки. Ни сгиба. — три быстрых кадра
S(st(12), st(13), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .5); room(s, { w: 3, d: 3, h: 3 }); const tb = table(); s.add(tb); const N = flatNews(1); N.position.set(0, .8, 0); s.add(N); const b = bulb(true); b.position.set(0, 1.9, 0); s.add(b);
  let last = -1; return { s, cam, u(lt) { const p = lt < 1.04 ? 0 : lt < 2.02 ? 1 : 2; const lp = lt - [0, 1.04, 2.02][p];
    if (p !== last || p === 0) { N.userData.tex.userData.draw(0, p === 0 ? clamp(lp / .5) : 0, 0, p === 1 ? 1 : 0, p === 2 ? 1 : 0); last = p; }
    N.userData.piv.rotation.y = p === 2 ? -lerp(0, .5, eo(lp / .4)) : 0;
    const K = [[[.25, 1.2, .2], [.06, .8, -.06], 30], [[-.2, 1.1, .25], [.05, .8, -.08], 30], [[0, 1.0, .55], [0, .8, -.05], 36]][p];
    ck(cam, lp, [[0, K[0], K[1], K[2]], [1, [K[0][0] * .8, K[0][1] - .06, K[0][2] * .8], K[1], K[2] - 2]], 0); hand(cam, lt, 2); } }; }, 'nope');

// 13. Вера заворачивает селёдку в «Правду»
S(st(13), st(14), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .7); kitchen(s); const t = table(); t.position.set(0, 0, .2); s.add(t); s.add(oilcloth()).position.set(0, 0, .2);
  const N = flatNews(.9); N.position.set(0, .8, .2); s.add(N); const f = herring(); f.position.set(-.1, .83, .2); f.rotation.y = .4; s.add(f); const v = vera(); v.root.position.set(0, 0, -.45); s.add(v.root);
  return { s, cam, u(lt) { N.userData.tex.userData.draw(0, clamp(lt / 1.2) * .9); v.live(lt, 0, 4); v.look = [0, -.5]; v.pose.pitch = .35; v.setFace({ smile: .25 });
    v.armsFront(-1.0, -.7); N.userData.piv.rotation.y = -Math.PI * .96 * eio(clamp((lt - 1.0) / .9)); f.visible = lt < 1.6;
    ck(cam, lt, [[0, [1.1, 1.75, 1.9], [0, 1.1, -.2], 50], [2.1, [.6, 1.6, 1.5], [0, 1.0, -.1], 46]], 0); } }; }, 'vera');

// 14. Кухня молчит: взгляды соседей
S(st(14), st(15), () => { const { s, cam } = base({ env: .3 }); INDOOR(s, .7); kitchen(s); const A = [auntie(0), sosed(), auntie(1)]; A.forEach((p, i) => { p.root.position.set(-1.2 + i * 1.2, 0, -1.0 - (i % 2) * .3); p.root.rotation.y = .5 - i * .35; s.add(p.root); });
  return { s, cam, u(lt) { A.forEach((p, i) => { p.pose.yaw = 0; p.live(lt, 0, i + 6); p.look = [-.35 + i * .2, 0]; p.setFace({ smile: -.3 }); });
    ck(cam, lt, [[0, [-1.6, 1.6, .8], [-1.0, 1.5, -1], 42], [1.3, [.8, 1.6, .8], [1.0, 1.5, -1.2], 42]], 0); } }; }, 'silent');

// 15. Ночью у подъезда останавливается машина
S(st(15), st(16), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); street(s, { star: false, door: true, litK: .8, lamps: [-30] }); const sn = snow(s, 1000, [20, 12, 24], [-4, 0, 0]); const c = emka(); s.add(c);
  return { s, cam, u(lt) { sn.userData.u(lt); const k = eo(clamp(lt / 1.6)); c.position.set(-2.4, 0, lerp(-16, 2.2, k)); c.rotation.y = 0; c.rotation.x = lt > 1.55 && lt < 1.8 ? Math.sin((lt - 1.55) * 25) * .01 : 0;
    ck(cam, lt, [[0, [3, 2.2, 9], [-4, 1.5, 0], 46], [2.2, [2.5, 1.8, 7.5], [-4.5, 1.6, 1], 42]], 0); } }; }, 'stop');

// 16. Утро: на её двери печать
S(st(16), st(17), () => { const { s, cam } = base({ env: .5 }); INDOOR(s, 1.0, '#c8d0e0'); corridor(s, { seal: true, bulbs: [] }); const L = new THREE.DirectionalLight('#d8e4f4', 1.2); L.position.set(2, 3, 6); s.add(L);
  return { s, cam, u(lt) { ck(cam, lt, [[0, [.7, 1.35, 1.8], [-1.15, 1.15, 1.75], 46], [1.9, [-.25, 1.18, 1.62], [-1.15, 1.1, 1.6], 38]], 0); } }; }, 'seal');

// 17. Вечер: ты топишь печку газетами
S(st(17), st(18), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .3); const R = yourRoom(s, { moon: 4 }); const y = you(); y.root.position.set(1.6, 0, -.6); y.root.rotation.y = Math.PI + .25; s.add(y.root);
  const P = news(.5); s.add(P); const pile = []; for (let i = 0; i < 6; i++) { const n = mesh(new THREE.BoxGeometry(.36, .015, .48), M('#d8ccb0'), .9, .01 + i * .016, -.9); n.rotation.y = hash(i) * .5; s.add(n); }
  const em = embers(30, .3); em.position.set(1.4, .6, -1.25); s.add(em);
  return { s, cam, u(lt) { R.st0.userData.flick(lt, .25); em.userData.u(lt); y.live(lt, 0, 5); y.pose.pitch = .45; y.look = [0, -.6]; y.armsFront(-1.0 + Math.sin(lt * 2) * .15, -.3);
    const k = (lt * .7) % 1; P.position.set(1.5 - k * .1, 1.0 - k * .35, -.9 - k * .4); P.rotation.set(-.6 - k * .5, 0, .1);
    ck(cam, lt, [[0, [.5, 1.1, .3], [1.4, .62, -1.3], 50], [2.3, [.75, .95, -.05], [1.4, .6, -1.3], 46]], 0); } }; }, 'stove');

// 18. Последний лист — его лицо
S(st(18), st(19), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .3); const R = yourRoom(s, { moon: 3 }); const P = news(.7); P.position.set(1.4, 1.15, -.95); P.rotation.set(-.25, 0, .04); s.add(P); const fill = new THREE.PointLight('#ffa060', 1, 3, 1.5); fill.position.set(1.4, .9, -.45); s.add(fill);
  return { s, cam, u(lt) { R.st0.userData.flick(lt, .15); fill.intensity = .7 + Math.sin(lt * 19) * .2;
    ck(cam, lt, [[0, [1.4, 1.6, -.15], [1.4, 1.15, -.95], 48], [2.0, [1.4, 1.4, -.5], [1.4, 1.17, -.95], 42]], 0); hand(cam, lt); } }; }, 'face');

// 19. Половина уже в огне
S(st(19), st(20), () => { const { s, cam } = base({ env: .2, bg: '#050302' }); INDOOR(s, .25); const P = news(.7); P.position.set(0, 1.2, 0); s.add(P); const em = embers(70, .5); em.position.set(.2, .9, .02); s.add(em);
  const L = new THREE.PointLight('#ff7a2a', 5, 3, 1.4); L.position.set(.35, 1.1, .5); s.add(L); const L2 = new THREE.PointLight('#ffd8b0', 1.2, 3, 1.4); L2.position.set(-.4, 1.4, .8); s.add(L2);
  return { s, cam, u(lt) { P.userData.tex.userData.draw(lerp(.25, .52, lt / 1.6), 0, lt); em.userData.u(lt); L.intensity = 5 + Math.sin(lt * 23) * 1.2;
    ck(cam, lt, [[0, [-.05, 1.22, .75], [0, 1.22, 0], 40], [1.6, [-.02, 1.24, .55], [0, 1.24, 0], 38]], 0); hand(cam, lt, 1.5); } }; }, 'burn');

// 20. Ты оборачиваешься
S(st(20), st(21), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .3); const R = yourRoom(s, { moon: 3 }); const y = you(); y.root.position.set(1.2, 0, -.5); s.add(y.root);
  const fill = new THREE.PointLight('#ffd0a0', 2, 3, 1.5); fill.position.set(.9, 1.7, .6); s.add(fill);
  return { s, cam, u(lt) { R.st0.userData.flick(lt); const k = eo(clamp(lt / .5)); y.root.rotation.y = lerp(Math.PI * .95, .15, k); y.pose.yaw = 0; y.live(lt, 0, 7); y.look = [0, 0]; y.setFace({ browUp: k, lidAdd: -.15 * k, mouth: .3 * k });
    ck(cam, lt, [[0, [.9, 1.6, 1.1], [1.2, 1.4, -.5], 46], [.8, [.95, 1.58, .8], [1.2, 1.45, -.5], 42]], 0); shake(cam, lt, .3, .02); } }; }, 'turn');

// 21. В дверях стоит сосед. Он всё видел.
function doorway(s) { const wm = M('#ffffff', { map: wallpaperTex(1.2, 2.5, '#6a5a4a'), roughness: .9 });
  for (const sd of [-1, 1]) { const p = mesh(new THREE.PlaneGeometry(1.45, 3), wm, sd * 1.275, 1.5, 2.2, false); p.rotation.y = Math.PI; s.add(p); }
  const top = mesh(new THREE.PlaneGeometry(1.1, .8), wm, 0, 2.6, 2.2, false); top.rotation.y = Math.PI; s.add(top);
  const jm = M('#3a2a1e'); for (const sd of [-1, 1]) s.add(mesh(new THREE.BoxGeometry(.08, 2.2, .14), jm, sd * .55, 1.1, 2.2)); s.add(mesh(new THREE.BoxGeometry(1.18, .08, .14), jm, 0, 2.2, 2.2));
  for (const sd of [-1, 1]) { const sw = mesh(new THREE.PlaneGeometry(6, 3), M('#ffffff', { map: wallpaperTex(4, 2, '#7a6a4a') }), sd * 1.2, 1.5, 5.2, false); sw.rotation.y = -sd * Math.PI / 2; s.add(sw); }
  // проём в передней стене: светлый коридор за ним
  const cor = new THREE.Group(); cor.position.set(0, 0, 2.2); s.add(cor);
  const fl = mesh(new THREE.PlaneGeometry(2.4, 6), M('#ffffff', { map: plankTex(2, 5, [90, 64, 44]) }), 0, .001, 3, false); fl.rotation.x = -Math.PI / 2; cor.add(fl);
  const bw = mesh(new THREE.PlaneGeometry(2.4, 3), M('#ffffff', { map: wallpaperTex(2, 2, '#7a6a4a') }), 0, 1.5, 1.6, false); bw.rotation.y = Math.PI; cor.add(bw);
  const b = bulb(true); b.position.set(0, 2.4, 1.0); cor.add(b); b.userData.L.intensity = 7; return { cor, b }; }
S(st(21), st(22), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .25); const R = yourRoom(s, { moon: 3 }); const D = doorway(s);
  // дыра в передней стене: просто ставим её поверх рамой и чёрными косяками
  const n = sosed(); n.root.position.set(0, 0, 2.5); n.root.rotation.y = Math.PI; s.add(n.root); const fill = new THREE.PointLight('#ff9a50', 2.2, 4, 1.5); fill.position.set(.6, 1.2, 1.2); s.add(fill);
  return { s, cam, u(lt) { R.st0.userData.flick(lt); n.pose.yaw = 0; n.live(lt, 0, 8); n.look = [0, 0]; n.setFace({ smile: -.35, lidAdd: .1 });
    ck(cam, lt, [[0, [.8, 1.3, -.8], [0, 1.4, 2.5], 44], [1.5, [.35, 1.45, .4], [0, 1.5, 2.5], 40], [2.2, [.12, 1.55, 1.15], [0, 1.6, 2.5], 38]], 0); } }; }, 'sosed');

// 22. Он молча уходит
S(st(22), st(23), () => { const { s, cam } = base({ env: .2 }); INDOOR(s, .25); const R = yourRoom(s, { moon: 3 }); const D = doorway(s); const n = sosed(); s.add(n.root);
  return { s, cam, u(lt) { R.st0.userData.flick(lt); const k = clamp(lt / .35); n.root.rotation.y = lerp(Math.PI, .05, eo(k)); n.root.position.set(0, 0, 2.5 + Math.max(0, lt - .3) * 1.2); if (lt > .3) walk(n, lt, 6); n.live(lt, 0, 8);
    D.b.rotation.z = Math.sin(lt * 2) * .05; ck(cam, lt, [[0, [.3, 1.4, .4], [0, 1.4, 3], 42], [.9, [.2, 1.4, .1], [0, 1.4, 3.5], 42]], 0); } }; }, 'leave');

// 23. Три часа ночи
S(st(23), st(24), () => { const { s, cam } = base({ env: .2, bg: '#050508' }); INDOOR(s, .3, '#8a9ac0'); const R = yourRoom(s); const c = clock(); c.position.set(.6, .95, .3); c.rotation.y = .3; s.add(c);
  const L = new THREE.SpotLight('#9ab0e8', 10, 4, .5, .6, 1); L.position.set(.4, 1.8, -1.2); L.target = c; s.add(L);
  return { s, cam, u(lt) { c.userData.set(3, 0); c.rotation.z = (Math.floor(lt * 2) % 2 ? 1 : -1) * .015; ck(cam, lt, [[0, [.85, 1.05, .9], [.6, .97, .3], 36], [.8, [.78, 1.0, .72], [.6, .97, .3], 34]], 0); } }; }, 'clock');

// 24. Под окном останавливается машина (вид сверху из окна)
S(st(24), st(25), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); street(s, { star: false, litK: .85, lamps: [-12] }); const sn = snow(s, 1200, [16, 14, 20], [-3, 0, 0]); const c = emka(); s.add(c);
    return { s, cam, u(lt) { sn.userData.u(lt); const k = eo(clamp(lt / 1.4)); c.position.set(-2.4, 0, lerp(-14, 0, k));
    ck(cam, lt, [[0, [-7.5, 12.5, 2], [-2.4, 0, -3], 46], [1.5, [-7.4, 12.3, 1.8], [-2.4, 0, 0], 42]], 0); } }; }, 'window');

// 25. Хлопают дверцы: двое в фуражках
S(st(25), st(26), () => { const { s, cam } = base({ env: .25 }); NIGHT(s, .8); street(s, { star: false, door: true, litK: .85, lamps: [-2] }); const sn = snow(s, 1000, [12, 8, 16], [-3, 0, 0]); const c = emka(); c.position.set(-2.4, 0, 0); s.add(c);
  const A = [nkvd(0), nkvd(1)]; A.forEach(p => s.add(p.root));
  return { s, cam, u(lt) { sn.userData.u(lt); const d = c.userData.doors; const op = lt < .45 ? eo(lt / .3) : 1 - eo((lt - .45) / .12); d[0].rotation.y = -op * 1.1; d[1].rotation.y = op * 1.1;
    A.forEach((p, i) => { const sd = i ? 1 : -1; p.root.position.set(-2.4 + sd * (1.05 + clamp(lt / .4) * .3) - Math.max(0, lt - .4) * 1.1, 0, .2 + sd * .2); p.root.rotation.y = lt < .4 ? sd * Math.PI / 2 : -Math.PI / 2 + .5; if (lt > .4) walk(p, lt, 7, i); p.live(lt, 0, 9 + i); p.look = [.3, 0]; });
    ck(cam, lt, [[0, [-6.2, .55, 3.6], [-2.6, 1.3, 0], 46], [.9, [-5.8, .5, 3.2], [-2.9, 1.4, 0], 46]], 0); shake(cam, lt, .55, .07, .3); } }; }, 'doors');

// 26. Шаги на лестнице. Третий этаж. Четвёртый. Лестница-«змейка»: марш A (x=-.75) вверх к +z, площадка-полуэтаж, марш B (x=+.75) обратно к этажу.
function stairs(s) { const FH = 3.2, sm2 = M('#ffffff', { map: plasterTex(1, 1, [120, 118, 108]), roughness: .9 }), rail = M('#1a1614', { metalness: .5, roughness: .5 });
  for (let f = -1; f <= 2; f++) { const y = f * FH;
    s.add(mesh(new THREE.BoxGeometry(3, .2, 1.6), sm2, 0, y - .1, -.8)); // этажная площадка
    if (f === 2) continue;
    s.add(mesh(new THREE.BoxGeometry(3, .2, 1.6), sm2, 0, y + 1.5, 5.6)); // полуэтаж
    for (let i = 0; i < 8; i++) { s.add(mesh(new THREE.BoxGeometry(1.4, .2, .6), sm2, -.75, y + .2 * i + .1, .3 + i * .6)); s.add(mesh(new THREE.BoxGeometry(1.4, .2, .6), sm2, .75, y + 1.6 + .2 * i + .1, 4.5 - i * .6)); }
    for (const [x, y0, sg] of [[-.05, y + 1, 1], [.05, y + 2.6, -1]]) { const r = mesh(new THREE.BoxGeometry(.05, .05, 5.1), rail, x, y0, 2.4); r.rotation.x = -sg * Math.atan2(1.6, 4.8); s.add(r); }
    const np = ctex(96, 96, (c, w, h) => { c.fillStyle = '#2a4a7a'; c.fillRect(0, 0, w, h); c.fillStyle = '#fff'; c.font = 'bold 66px Georgia'; c.textAlign = 'center'; c.fillText(f + 3, w / 2, 72); });
    const pl = mesh(new THREE.PlaneGeometry(.42, .42), new THREE.MeshStandardMaterial({ map: np, roughness: .6, emissive: '#ffffff', emissiveMap: np, emissiveIntensity: .25 }), -1.44, y + 1.55, .5, false); pl.rotation.y = Math.PI / 2; s.add(pl);
    const b = bulb(true); b.position.set(0, y + 2.7, -.6); b.userData.set(.6); s.add(b); }
  const wall = mesh(new THREE.PlaneGeometry(3, 16), M('#ffffff', { map: plasterTex(2, 8, [86, 104, 96]), roughness: .95 }), 0, 2, -1.6, false); s.add(wall);
  for (const sd of [-1, 1]) { const lw = mesh(new THREE.PlaneGeometry(8, 16), M('#ffffff', { map: plasterTex(5, 8, [86, 104, 96]), roughness: .95 }), sd * 1.45, 2, 2.4, false); lw.rotation.y = -sd * Math.PI / 2; s.add(lw); } }
// позиция на лестнице по q (сколько этажей пройдено от этажа «3»)
function onStairs(p, q, dx = 0) { const f = Math.floor(q), r = q - f, y0 = f * 3.2; if (r < .5) { const k = r / .5; p.root.position.set(-.75 + dx, y0 + k * 1.6, .0 + k * 4.8); p.root.rotation.y = 0; } else { const k = (r - .5) / .5; p.root.position.set(.75 + dx, y0 + 1.6 + k * 1.6, 4.8 - k * 4.8); p.root.rotation.y = Math.PI; } }
S(st(26), st(27), () => { const { s, cam } = base({ env: .2, bg: '#08090c' }); INDOOR(s, .4, '#8a9ab0'); stairs(s); const A = [nkvd(0), nkvd(1)]; A.forEach(p => s.add(p.root));
  return { s, cam, u(lt) { A.forEach((p, i) => { onStairs(p, (lt - 1.34) * .6 - i * .08, i ? .18 : -.18); walk(p, lt, 8, i * 1.5, .5); p.live(lt, 0, 11 + i); p.pose.pitch = .15; });
    ck(cam, lt, [[0, [1.2, 2.5, -1.2], [-.2, -1.4, 4], 52], [1.3, [1.2, 2.3, -1.1], [-.4, -.6, 4], 50], [1.45, [1.2, 5.7, -1.2], [-.2, 1.8, 4], 52], [2.9, [1.2, 5.5, -1.1], [-.3, 2.6, 4], 50]], 0); } }; }, 'stairs');

// 27. Шаги стихают у твоей двери: полоска света под дверью, тени ног
S(st(27), st(28), () => { const { s, cam } = base({ env: .1, bg: '#030304' }); INDOOR(s, .18, '#8a9ac0'); room(s, { w: 3, d: 3, h: 3, wp: '#5a4a3a' }); const d = door(); d.position.set(0, .08, -1.4); s.add(d);
  const cv = document.createElement('canvas'); cv.width = 256; cv.height = 64; const cx = cv.getContext('2d'); const tx = new THREE.CanvasTexture(cv);
  const strip = mesh(new THREE.PlaneGeometry(1.0, .08), new THREE.MeshBasicMaterial({ map: tx }), 0, .04, -1.46, false); s.add(strip);
  const spill = mesh(new THREE.PlaneGeometry(1.4, .9), new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity: .3, blending: THREE.AdditiveBlending, depthWrite: false }), 0, .003, -.95, false); spill.rotation.x = -Math.PI / 2; s.add(spill);
  return { s, cam, u(lt) { const fx = lerp(-160, 128, eo(clamp(lt / 1.2))); cx.fillStyle = '#000'; cx.fillRect(0, 0, 256, 64); const g = cx.createLinearGradient(0, 0, 256, 0); g.addColorStop(0, 'rgba(255,200,120,.3)'); g.addColorStop(.5, '#ffd8a0'); g.addColorStop(1, 'rgba(255,200,120,.3)'); cx.fillStyle = g; cx.fillRect(0, 0, 256, 64);
    cx.fillStyle = '#000'; const step = lt < 1.2 ? Math.sin(lt * 14) * 6 : 0; cx.fillRect(fx - 40 + step, 0, 30, 64); cx.fillRect(fx + 10 - step, 0, 30, 64); tx.needsUpdate = true;
    ck(cam, lt, [[0, [.1, .1, -.3], [0, .05, -1.5], 50], [1.7, [.03, .08, -.7], [0, .05, -1.5], 46]], 0); } }; }, 'feet');

// 28a. Звонок! — звонок над дверью дрожит
S(st(28), 69.7, () => { const { s, cam } = base({ env: .2, bg: '#030304' }); INDOOR(s, .3, '#8a9ac0'); room(s, { w: 3, d: 3, h: 3, wp: '#5a4a3a' }); const d = door(); d.position.set(0, 0, -1.48); s.add(d);
  const B = bell(); B.position.set(.75, 2.3, -1.46); B.scale.setScalar(1.6); s.add(B); const L = new THREE.PointLight('#c8d4ff', 2, 3, 1.5); L.position.set(.4, 2.2, -.6); s.add(L);
  return { s, cam, u(lt) { B.userData.ham.rotation.z = Math.sin(lt * 120) * .35; B.userData.dome.position.x = Math.sin(lt * 140) * .002;
    ck(cam, lt, [[0, [.1, 1.8, .2], [.5, 2.0, -1.46], 46], [1.2, [.4, 2.1, -.5], [.7, 2.25, -1.46], 38]], 0); cam.position.x += Math.sin(lt * 70) * .006; cam.position.y += Math.cos(lt * 63) * .006; } }; }, 'ring');

// 28b. Один длинный. Ты смотришь на дверь — обрыв
S(69.7, END, () => { const { s, cam } = base({ env: .1, bg: '#030304' }); INDOOR(s, .15, '#8a9ac0'); room(s, { w: 3, d: 3, h: 3, wp: '#5a4a3a' }); const d = door(); d.position.set(0, .06, -1.4); s.add(d); const y = you(); y.root.position.set(0, 0, .8); y.root.rotation.y = Math.PI; s.add(y.root);
  const strip = mesh(new THREE.PlaneGeometry(1.0, .05), new THREE.MeshBasicMaterial({ color: '#ffd8a0' }), 0, .03, -1.46, false); s.add(strip);
  const up = new THREE.SpotLight('#ffcf90', 8, 4, .7, .8, 1.2); up.position.set(0, .05, -1.2); up.target.position.set(0, 1.6, .8); s.add(up); s.add(up.target);
  return { s, cam, u(lt) { y.pose.yaw = 0; y.live(lt, 0, 12); y.look = [0, 0]; y.setFace({ browUp: 1, lidAdd: -.2, mouth: .25 }); y.arms[0].sh.rotation.x = -.2; y.arms[1].sh.rotation.x = -.2;
    ck(cam, lt, [[0, [.0, 1.45, -.9], [0, 1.6, .8], 42], [2.9, [0, 1.56, -.3], [0, 1.62, .8], 34]], 0); cam.position.x += Math.sin(lt * 70) * .003; } }; }, 'final');
