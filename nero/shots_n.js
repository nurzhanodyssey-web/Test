// Серия 8: Нерон (Неаполь, 64 г.). Время планов — по таблице TL (начало/конец каждой фразы в voice_fast.mp3).
// Пока озвучки нет, TL — оценка; после озвучки заменить числа на реальные (silencedetect), планы подстроятся сами.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, glow, fog,
  marbleTex, plasterTex, stoneTex, column, insula, amphora, brazier,
  T, rowR, rowY, seat, cavea, stage, lyre, gates, sundial, audience, allSeats, dust } from './kit_n.js';
import { toonChar, clothTex, spr, ease5 } from './toon.js';
import { buildRoulette, CAST } from './roulette3d.js';
export const W = 720, H = 1280, RW = 576, RH = 1024;
let REN = null; export const setRenderer = r => { REN = r };

/* ---------- тайминги фраз ---------- */
export const TL = [[0.13, 2.53, "Один из этих правителей сбежал из клетки!"], [2.72, 4.72, "Посмотрим, к кому ты попадёшь сегодня!"], [5.49, 6.38, "Нерон."],
  [6.89, 7.51, "Неаполь."], [7.7, 9.4, "Шестьдесят четвёртый год."], [9.81, 12.08, "Император считает себя великим певцом."],
  [12.23, 14.26, "И сегодня он поёт в театре."], [14.57, 16.42, "Вдруг начинается землетрясение."], [16.6, 17.62, "Стены дрожат."],
  [17.81, 19.62, "А он продолжает петь."], [19.92, 20.91, "Ворота закрыты."], [21.06, 22.3, "У выходов солдаты."],
  [22.49, 24.11, "И есть одно правило."], [24.44, 28.38, "Пока поёт император, из театра не выходит никто."], [28.83, 31.58, "Говорят, женщины рожали прямо на скамьях."],
  [31.77, 34.38, "Кто-то притворялся мёртвым, чтобы его вынесли."], [34.64, 37.4, "Будущий император Веспасиан просто задремал."], [37.58, 39.43, "И потерял милость Нерона."],
  [39.85, 41.96, "Рядом с тобой сидит старик-торговец."], [42.19, 43.13, "Третий час."], [43.4, 45.28, "Он бледнеет и встаёт."],
  [45.58, 46.94, "Делает шаг к выходу."], [47.25, 49.02, "Солдат кладёт руку ему на плечо."], [49.21, 50.15, "Его уводят."],
  [50.42, 52.26, "Песня не прерывается."], [52.68, 53.66, "Пятый час."], [53.96, 55.02, "Ты не чувствуешь ног."],
  [55.4, 56.98, "Глаза закрываются сами."], [57.21, 58.08, "Ты моргаешь."], [58.26, 59.09, "Один раз."],
  [59.32, 60.64, "Слишком долго."], [61.06, 61.89, "Тишина."], [62.19, 63.47, "Песня закончилась."],
  [63.77, 65.47, "Весь театр смотрит на тебя."], [65.8, 67.92, "Император спускается со сцены."], [68.21, 70.34, "И садится рядом с тобой."]];
export const END = TL[TL.length - 1][1] + 1.3;
const st = i => TL[i][0];

/* ---------- камера ---------- */
const V = (a) => new THREE.Vector3(...a);
function ck(cam, t, keys, drift = .025) {
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const A = keys[i], B = keys[Math.min(i + 1, keys.length - 1)]; const k = B === A ? 0 : ease5((t - A[0]) / (B[0] - A[0]));
  const p = V(A[1]).lerp(V(B[1]), k), l = V(A[2]).lerp(V(B[2]), k);
  const dir = l.clone().sub(p).normalize(); p.addScaledVector(dir, drift * t);
  if (window.DBG) { if (!cam.parent && window.DBGS) {} window.DBGP = p.toArray(); cam.position.copy(p); cam.lookAt(l); cam.fov = window.DBGF || cam.fov; cam.updateProjectionMatrix(); return; }
  cam.position.copy(p); cam.lookAt(l); if (A[3] || B[3]) { cam.fov = lerp(A[3] || cam.fov, B[3] || A[3], k); cam.updateProjectionMatrix(); }
}
const shake = (cam, t, t0, amp = .04, dur = .25) => { const d = t - t0; if (d > 0 && d < dur) { const k = (1 - d / dur) * amp; cam.position.x += Math.sin(d * 90) * k; cam.position.y += Math.cos(d * 77) * k; } };
const quake = (cam, t, k) => { cam.position.x += (Math.sin(t * 47) + Math.sin(t * 31.3)) * .025 * k; cam.position.y += Math.sin(t * 39.7) * .03 * k; cam.rotation.z += Math.sin(t * 23) * .012 * k; };

/* ---------- персонажи ---------- */
const you = () => toonChar({ skin: '#eec39a', shirtTex: clothTex('#8a6a4a'), collar: '#8a6a4a', pants: '#6a5038', shoes: '#5a3a1e', sleeves: 'short', hair: 'curly', hairCol: '#2a1a10', belt: '#4a2a14',
  face: { eyeR: 33, lid: .2, brow: -.12, browCol: '#2a1a10', smile: 0, mouthW: 13, freckles: true } });
const merchant = () => toonChar({ skin: '#e6b892', bulk: 1.1, shirtTex: clothTex('#6a5a7a'), collar: '#6a5a7a', robe: '#6a5a7a', shoes: '#4a2a14', sleeves: 'short', hair: 'short', hairCol: '#d8d4cc',
  beard: { col: '#cfcac0', type: 'pointed' }, face: { eyeR: 28, lid: .36, brow: -.2, browCol: '#c8c4bc', mouthW: 12, wrinkles: true, smile: .15 } });
const nero = () => { const n = CAST.nero.make(); const L = lyre(); L.position.set(.08, .82, .3); L.rotation.set(-.15, 0, .3); L.scale.setScalar(1.15); n.root.add(L); n.lyre = L; return n; };
const praetor = (i = 0) => toonChar({ skin: ['#e0b08a', '#d8a47e', '#e6ba94'][i % 3], armor: true, shirt: '#a8a8b0', collar: '#7a0e12', pants: '#7a0e12', shoes: '#4a2a14', cape: '#7a0e12', hat: 'helmet', hatCol: '#b8a060', belt: '#3a2414',
  face: { eyeR: 27, lid: .55, brow: .45, browCol: '#1a120c', browThick: 1.3, iris: '#0a0604', mouthW: 11, smile: -.3, stubble: true } });
const vespasian = () => toonChar({ skin: '#dcac86', bulk: 1.3, shirtTex: clothTex('#ece4d2'), collar: '#ece4d2', robe: '#ece4d2', trim: '#7a1a3a', sleeves: 'short', hair: 'short', hairCol: '#6a645a', shoes: '#4a1a1a',
  face: { eyeR: 27, lid: .45, brow: -.1, browCol: '#4a443a', mouthW: 14, wrinkles: true, smile: .1 } });
const citizen = (i = 0) => { const cols = ['#a85a3a', '#6a7a5a', '#c8a870', '#5a5a7a', '#8a4a5a', '#b89a6a']; const fem = i % 3 === 1;
  return toonChar({ skin: ['#f0c8a0', '#e0b088', '#c89068', '#f4d0aa'][i % 4], shirtTex: clothTex(cols[i % 6]), collar: cols[i % 6], robe: fem ? cols[i % 6] : null, pants: '#8a7454', shoes: '#4a2a14', sleeves: 'short', belt: fem ? null : '#4a2a14',
    hat: fem ? 'veil' : null, hatCol: ['#7a5a6a', '#5a6a7a', '#8a6a4a'][i % 3], hair: fem ? 'bun' : 'short', hairCol: ['#3a2414', '#1a120c', '#6a4a2a'][i % 3], beard: !fem && i % 2 ? { col: '#2a1a10', type: 'full' } : null,
    face: { eyeR: 28 + hash(i) * 5, lid: .25 + hash(i + 1) * .2, brow: -.15 + hash(i + 2) * .2, browCol: '#3a2414', mouthW: 12, freckles: i % 4 === 2 } }); };
const walk = (p, lt, sp = 7, ph = 0, a = .45) => { const w = Math.sin(lt * sp + ph) * a; p.legs[0].rotation.x = w; p.legs[1].rotation.x = -w; p.arms[0].sh.rotation.x = -w * .6; p.arms[1].sh.rotation.x = w * .6; };
// посадить персонажа на ряд i под углом a, лицом к сцене
const sitAt = (p, i, a, dz = 0) => { const q = seat(i, a); p.sit(.45); p.root.position.set(q[0], q[1] + p.root.position.y - .02, q[2]); p.root.rotation.y = a + Math.PI; return p; };
// поёт: рот открыт, голова кверху, глаза прикрыты, рука перебирает струны
const sing = (n, lt, k = 1) => { n.live(lt, .9 * k, 2); n.look = [0, -.1]; n.setFace({ lidAdd: .25 * k, browUp: .5 * k, smile: .3 }); n.pose.pitch = -.12 * k + Math.sin(lt * 1.7) * .05 * k; n.pose.yaw = Math.sin(lt * .8) * .2;
  n.arms[0].sh.rotation.set(-.7, 0, .25); n.arms[0].el.rotation.x = -1.1 + Math.sin(lt * 9) * .12 * k; n.arms[1].sh.rotation.set(-.9 + Math.sin(lt * 1.3) * .3 * k, 0, -.5 - Math.sin(lt * 1.3) * .3 * k); n.arms[1].el.rotation.x = -.6;
  n.root.rotation.z = Math.sin(lt * 1.1) * .04 * k; };

/* ---------- свет ---------- */
function base(o = {}) { const s = new THREE.Scene(); s.environment = envFor(REN); s.environmentIntensity = (o.env ?? .4) * .6; if (o.fog) s.fog = new THREE.Fog(o.fog[0], o.fog[1], o.fog[2]);
  const cam = new THREE.PerspectiveCamera(o.fov || 40, RW / RH, .05, 400); return { s, cam }; }
const DAY = s => { sky(s, '#5a8ac0', '#c8d8e4', '#f0e2c8'); return dayLights(s, { pos: [10, 16, 12], si: 1.9, hi: .8, sun: '#fff0d4', sky: '#d4e0f0', ground: '#8a6a4a' }); };
const LATE = s => { sky(s, '#4a6a9a', '#e0b890', '#f0a868'); return dayLights(s, { pos: [-14, 8, 10], si: 1.7, hi: .65, sun: '#ffc080', sky: '#b8b8d0', ground: '#6a4a3a' }); };
const DUSK = s => { sky(s, '#1c2244', '#7a4a5a', '#e08a50'); return dayLights(s, { pos: [-16, 4, 8], sun: '#ff8a4a', si: 1.5, sky: '#6a6a9a', ground: '#2a1a14', hi: .55 }); };

/* ---------- театр целиком ---------- */
// hero: места, где вместо инстансов сидят toon-персонажи (их не заполняем)
const YOU = { i: 5, a: .55 }, MER = { i: 5, a: .62 }, VES = { i: 0, a: -.32 };
function theatre(s, o = {}) {
  const gnd = mesh(new THREE.PlaneGeometry(300, 300), M('#ffffff', { map: stoneTex(40, 40), roughness: .9 }), 0, -.01, 0, false); gnd.rotation.x = -Math.PI / 2; s.add(gnd);
  s.add(cavea()); s.add(stage());
  // залив и гора на горизонте (видны над скене с верхних рядов)
  const sea = mesh(new THREE.PlaneGeometry(400, 200), M('#2a5a7a', { roughness: .2, metalness: .3 }), 0, -.5, -120, false); sea.rotation.x = -Math.PI / 2; s.add(sea);
  const vol = mesh(new THREE.ConeGeometry(40, 22, 40, 1, true), M('#5a5a5a', { roughness: 1 }), -30, 8, -150, false); s.add(vol);
  for (let k = 0; k < 6; k++) { const b = insula({ w: 8, d: 7, fl: 3, i: k }); b.position.set(-34 + k * 13, 0, -26 - hash(k) * 6); s.add(b); }
  const skip = o.skip || ((i, a) => (i >= 4 && i <= 7 && Math.abs(a - YOU.a - .08) < .33) || (o.gap && i >= 1 && i <= 3 && Math.abs(a - YOU.a - .03) < .13) || (i <= 1 && Math.abs(a + .32) < .12));
  const A = audience(allSeats(skip, o.rows || [0, T.ROWS])); s.add(A);
  return A;
}
// живые зрители вокруг тебя (с лицами), в рядах 3–7
function nearCrowd(s, o = {}) { const ppl = []; const spots = [[5, -.2], [5, .36], [6, -.12], [6, -.02], [6, .09], [6, .2], [7, -.06], [7, .06], [7, .17]].map(([i, d]) => [i, YOU.a + d]);
  spots.forEach(([i, a], k) => { if (o.skipK && o.skipK.includes(k)) return; const p = citizen(k + 3); sitAt(p, i, a); s.add(p.root); p.k = k; ppl.push(p); }); return ppl; }

/* ======================= ПЛАНЫ ======================= */
export const SHOTS = []; const S = (t0, t1, build, ov) => SHOTS.push({ t0, t1, build, ov });
// 0. Рулетка
S(0, st(3), () => buildRoulette({ cast: CAST, winner: 'nero', pool: ['stalin', 'napoleon', 'ivan', 'caligula', 'dracula'], env: envFor(REN), RW, RH, spin: 3.8 }), 'roulette');

// 1. Неаполь: театр сверху, залив, вулкан. «Неаполь. Шестьдесят четвёртый год»
S(st(3), st(5), () => { const { s, cam } = base({ fog: ['#d8c8b0', 40, 200], env: .5 }); DAY(s); const A = theatre(s, { skip: () => false });
  return { s, cam, u(lt) { A.userData.sway(lt, .015); ck(cam, lt, [[0, [-16, 38, -34], [0, 2, 6], 44], [st(5) - st(3), [-10, 25, -22], [0, 3, 8], 40]], 0); } }; }, 'naples');

// 2. Нерон крупно: поёт, глаза прикрыты. «Император считает себя великим певцом»
S(st(5), st(6), () => { const { s, cam } = base({ env: .5 }); DAY(s); theatre(s); const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); s.add(n.root);
  return { s, cam, u(lt) { sing(n, lt); ck(cam, lt, [[0, [1.6, T.STAGE_H + 1.0, T.STAGE_Z + 2.2], [0, T.STAGE_H + 1.4, T.STAGE_Z - 1.2], 34], [2.8, [-.9, T.STAGE_H + 1.3, T.STAGE_Z + 1.5], [0, T.STAGE_H + 1.55, T.STAGE_Z - 1.2], 30]]); } }; }, 'singer');

// 3. Театр с задних рядов: полно людей, Нерон маленький на сцене. «И сегодня он поёт в театре»
S(st(6), st(7), () => { const { s, cam } = base({ fog: ['#e0d0b8', 30, 140], env: .5 }); DAY(s); const A = theatre(s, { skip: () => false }); const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); n.root.scale.setScalar(1.2); s.add(n.root);
  return { s, cam, u(lt) { sing(n, lt); A.userData.sway(lt, .02); ck(cam, lt, [[0, [-3, rowY(15) + 2.2, rowR(15) - 1], [0, 1.5, -3], 40], [2, [-1.5, rowY(12) + 1.8, rowR(12) - .5], [0, 2, -3], 34]]); } }; }, 'theatre');

// 4. Землетрясение: камера трясётся, пыль сыплется, зрители смотрят вверх. «Вдруг начинается землетрясение. Стены дрожат»
S(st(7), st(9), () => { const { s, cam } = base({ fog: ['#c8b8a0', 20, 100], env: .45 }); LATE(s); const A = theatre(s, { gap: true }); const ppl = nearCrowd(s); const y = you(); sitAt(y, YOU.i, YOU.a); s.add(y.root);
  const m = merchant(); sitAt(m, MER.i, MER.a); s.add(m.root); const D = dust(500, [30, 14, 30]); D.position.set(0, 0, 8); s.add(D);
  const D2 = dust(300, [18, 10, 6], '#b8a888'); D2.position.set(0, 2, T.STAGE_Z - 4); s.add(D2);
  return { s, cam, u(lt) { const k = clamp(lt / .4) * (1 - clamp((lt - 3.2) / .4) * .5); D.userData.u(lt, k); D2.userData.u(lt * 1.3, k);
    ppl.forEach((p, i) => { p.live(lt, 0, i + 2); p.look = [Math.sin(i) * .4, .5]; p.pose.pitch = -.3 * k; p.setFace({ browUp: .6, lidAdd: -.1 }); p.arms[0].sh.rotation.x = -.4 * k * (i % 2); });
    y.live(lt, 0, 1); y.look = [.3, .5]; y.pose.pitch = -.35 * k; y.setFace({ browUp: .7 }); m.live(lt, 0, 3); m.look = [-.3, .4]; m.pose.pitch = -.3 * k; m.setFace({ browUp: .6 });
    A.userData.sway(lt * 4, .05 * k);
    { const c1 = seat(3, YOU.a + .04), c2 = seat(2, YOU.a + .02), Yq = seat(YOU.i, YOU.a + .03); ck(cam, lt, [[0, EH(2.6, YOU.a + .04, .1), EH(5, YOU.a + .03, .1), 54], [3.4, EH(2.0, YOU.a + .02, -.2), EH(5, YOU.a + .03, 1.2), 60]], 0); } quake(cam, lt, k); } }; }, 'quake');

// 5. А он продолжает петь (пыль сыплется на него)
S(st(9), st(10), () => { const { s, cam } = base({ env: .45 }); LATE(s); theatre(s); const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); s.add(n.root);
  const D = dust(250, [6, 6, 3]); D.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); s.add(D);
  return { s, cam, u(lt) { sing(n, lt, 1.2); D.userData.u(lt, .7); ck(cam, lt, [[0, [-1.2, T.STAGE_H + .9, T.STAGE_Z + 1.4], [0, T.STAGE_H + 1.55, T.STAGE_Z - 1.2], 30], [1.7, [.5, T.STAGE_H + 1.2, T.STAGE_Z + 1.0], [0, T.STAGE_H + 1.6, T.STAGE_Z - 1.2], 26]]); quake(cam, lt, .35); } }; }, 'singer2');

// 6. Ворота закрываются, у выхода преторианцы. «Ворота закрыты. У выходов солдаты»
S(st(10), st(12), () => { const { s, cam } = base({ fog: ['#2a2020', 8, 40], env: .3 }); LATE(s);
  const fl = mesh(new THREE.PlaneGeometry(30, 30), M('#ffffff', { map: stoneTex(8, 8), roughness: .8 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  const wl = mesh(new THREE.BoxGeometry(20, 8, 1), M('#ffffff', { map: marbleTex(4, 2, '#c8bca8'), roughness: .8 }), 0, 4, -1.4); s.add(wl);
  const G = gates(); G.position.set(0, 0, -.6); s.add(G);
  const out = glow('#ffd8a0', 6, .5); out.position.set(0, 2.3, -4); s.add(out);
  const pr = [praetor(0), praetor(1)]; pr[0].root.position.set(-1.5, 0, .9); pr[1].root.position.set(1.5, 0, .9); pr.forEach(p => s.add(p.root));
  const sp = pr.map(() => { const sp = mesh(new THREE.CylinderGeometry(.02, .02, 2.4, 6), M('#5a3a1e'), 0, 0, 0); const tip = mesh(new THREE.ConeGeometry(.05, .22, 8), M('#b8b8c0', { metalness: .8, roughness: .3 }), 0, 1.3, 0); sp.add(tip); return sp; });
  pr.forEach((p, i) => { sp[i].position.set((i ? -1 : 1) * .32, 1.2, .18); p.root.add(sp[i]); });
  return { s, cam, u(lt) { const k = eio(clamp(lt / 1.1)); G.userData.set(k); G.userData.bar.visible = lt > 1.15; out.material.opacity = .5 * (1 - k);
    pr.forEach((p, i) => { p.live(lt, 0, i * 3 + 1); p.look = [0, 0]; p.pose.yaw = 0; p.root.position.x = (i ? 1 : -1) * lerp(1.5, .9, eio(clamp((lt - 1.3) / .6))); p.arms[i ? 0 : 1].sh.rotation.x = -.5; });
    ck(cam, lt, [[0, [0, 1.6, 7], [0, 2.2, -1], 40], [1.2, [0, 1.4, 5.5], [0, 2.0, -1], 40], [st(12) - st(10), [.6, 1.5, 3.4], [0, 1.9, .9], 36]]); shake(cam, lt, 1.1, .08, .3); } }; }, 'gates');

// 7. Правило: преторианец крупно снизу, взгляд в камеру. «И есть одно правило. Пока поёт император…»
S(st(12), st(14), () => { const { s, cam } = base({ fog: ['#1a0c0c', 6, 40], env: .3 }); DUSK(s); theatre(s); const p = praetor(2); p.root.position.set(0, T.STAGE_H, T.STAGE_Z + .4); p.root.rotation.y = 0; s.add(p.root);
  const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 3); s.add(n.root);
  return { s, cam, u(lt) { p.live(lt, 0, 4); p.look = [0, 0]; p.pose.yaw = spr([[0, .5], [.6, 0]], lt, 2, .7); sing(n, lt);
    ck(cam, lt, [[0, [.7, T.STAGE_H + .7, T.STAGE_Z + 2.6], [0, T.STAGE_H + 1.7, T.STAGE_Z + .4], 40], [st(14) - st(12), [.2, T.STAGE_H + 1.1, T.STAGE_Z + 1.9], [0, T.STAGE_H + 1.75, T.STAGE_Z + .4], 32]]); } }; }, 'rule');

// 8. Женщины на скамьях: две держат покрывало ширмой, потом оно опускается — у третьей свёрток с младенцем. «Говорят, женщины рожали прямо на скамьях»
S(st(14), st(15), () => { const { s, cam } = base({ env: .45 }); LATE(s); theatre(s, { skip: (i, a) => i >= 6 && i <= 11 && Math.abs(a + .4) < .3 });
  const W1 = citizen(1), W2 = citizen(4), W3 = citizen(7); sitAt(W1, 9, -.4); [W1, W2, W3].forEach(p => s.add(p.root));
  const q2 = seat(9, -.47), q3 = seat(9, -.33); W2.root.position.set(q2[0], q2[1], q2[2]); W3.root.position.set(q3[0], q3[1], q3[2]); W2.root.rotation.y = -.47 + Math.PI + .7; W3.root.rotation.y = -.33 + Math.PI - .7;
  const c0 = seat(9, -.4), cf = seat(8.3, -.4);
  const veil = mesh(new THREE.PlaneGeometry(1.25, .95), M('#7a5a6a', { roughness: 1, side: THREE.DoubleSide }), cf[0], c0[1] + 1.05, cf[2]); veil.rotation.y = -.4; s.add(veil);
  const baby = new THREE.Group(); const bb = mesh(new THREE.SphereGeometry(.13, 16, 10), M('#e8dcc4', { roughness: 1 })); bb.scale.set(1.6, .8, 1); baby.add(bb); baby.add(mesh(new THREE.SphereGeometry(.075, 12, 8), M('#f0b8a0'), .15, .04, .03)); baby.position.set(0, .9, .26); W1.root.add(baby);
  W1.arms.forEach(a => { a.sh.rotation.x = -1.0; a.el.rotation.x = -.9; });
  return { s, cam, u(lt) { [W1, W2, W3].forEach((p, i) => { p.live(lt, 0, i + 5); });
    const v = eio(clamp((lt - 1.5) / .5)); veil.position.y = c0[1] + 1.05 - v * .75; veil.rotation.x = v * .5;
    W2.look = [.5, -.2]; W3.look = [-.5, -.2]; [W2, W3].forEach((p, i) => p.arms.forEach(a => { a.sh.rotation.x = -1.2 + v * .7; a.el.rotation.x = -.3; }));
    W1.look = v > .5 ? [.2, -.5] : [0, 0]; W1.pose.pitch = v * .25; W1.setFace({ smile: v * .55, browUp: .5 - v * .3, lidAdd: v * .15 });
    const a1 = seat(6.4, -.38), a2 = seat(6.9, -.41);
    ck(cam, lt, [[0, [a1[0], c0[1] + 1.5, a1[2]], [c0[0], c0[1] + .95, c0[2]], 52], [st(15) - st(14), [a2[0], c0[1] + 1.45, a2[2]], [c0[0], c0[1] + .9, c0[2]], 46]]); } }; }, 'births');

// 9. «Мёртвого» несут к воротам, он приоткрывает глаз. «Кто-то притворялся мёртвым, чтобы его вынесли»
S(st(15), st(16), () => { const { s, cam } = base({ fog: ['#2a2020', 10, 50], env: .35 }); LATE(s);
  const fl = mesh(new THREE.PlaneGeometry(30, 30), M('#ffffff', { map: stoneTex(8, 8), roughness: .8 }), 0, 0, 0, false); fl.rotation.x = -Math.PI / 2; s.add(fl);
  const wl = mesh(new THREE.BoxGeometry(20, 8, 1), M('#ffffff', { map: marbleTex(4, 2, '#c8bca8'), roughness: .8 }), 0, 4, -6.4); s.add(wl); const G = gates(); G.position.set(0, 0, -5.6); G.userData.set(.25); s.add(G);
  const pr = praetor(1); pr.root.position.set(1.4, 0, -4.2); s.add(pr.root);
  const c1 = citizen(0), c2 = citizen(3), dead = citizen(5); [c1, c2, dead].forEach(p => s.add(p.root));
  const board = mesh(new THREE.BoxGeometry(.6, .06, 2.1), M('#ffffff', { map: plankTex(1, 2, [110, 80, 52]) })); s.add(board);
  return { s, cam, u(lt) { const z = 2 - lt * .7; c1.root.position.set(0, 0, z - 1); c2.root.position.set(0, 0, z + 1); c1.root.rotation.y = c2.root.rotation.y = Math.PI;
    [c1, c2].forEach((p, i) => { p.live(lt, 0, i + 2); walk(p, lt, 6, i * 3, .35); p.arms.forEach(a => { a.sh.rotation.x = -2.6; a.el.rotation.x = -.3; }); });
    board.position.set(0, 2.0, z); dead.root.position.set(0, 2.06, z - .9); dead.root.rotation.set(Math.PI / 2, Math.PI, 0); dead.live(lt, 0, 9);
    const peek = lt > 1.4 && lt < 2.4; dead.setFace({ blink: peek ? .35 : 1, smile: 0 }); dead.look = [.4, 0];
    pr.live(lt, 0, 7); pr.look = [-.3, 0]; pr.pose.yaw = -.4;
    ck(cam, lt, [[0, [1.6, 2.9, z + 1.0], [0, 2.1, z - .9], 40], [st(16) - st(15), [1.0, 2.6, z - .1], [0, 2.15, z - .9], 32]], 0); } }; }, 'dead');

// 10. Веспасиан задремал в первом ряду: голова клонится. «Будущий император Веспасиан просто задремал»
S(st(16), st(17), () => { const { s, cam } = base({ env: .45 }); LATE(s); theatre(s); const v = vespasian(); sitAt(v, VES.i, VES.a); s.add(v.root);
  const nb = [citizen(2), citizen(6)]; sitAt(nb[0], 0, VES.a - .1); sitAt(nb[1], 0, VES.a + .1); nb.forEach(p => s.add(p.root));
  const q = seat(VES.i, VES.a);
  return { s, cam, u(lt) { v.live(lt, 0, 3); const nod = clamp((lt - .6) / 1.2); v.setFace({ blink: lt > .6 ? 1 : 0, smile: .1, mouth: lt > 1.8 ? .2 + .15 * Math.sin(lt * 3) : 0 });
    v.pose.pitch = .45 * eio(nod) + Math.max(0, Math.sin(lt * 1.6)) * .06 * nod; v.pose.sway = 0; v.head.rotation.z = .12 * nod;
    nb.forEach((p, i) => { p.live(lt, 0, i + 8); p.look = [i ? -.6 : .6, 0]; p.pose.yaw = (i ? -.4 : .4) * clamp((lt - 1.6) / .5); p.setFace({ browUp: .6 }); });
    ck(cam, lt, [[0, [q[0] + .6, q[1] + 1.4, q[2] - 2.4], [q[0], q[1] + 1.15, q[2]], 38], [st(17) - st(16), [q[0] + .4, q[1] + 1.3, q[2] - 2.0], [q[0], q[1] + 1.05, q[2]], 38]]); } }; }, 'ves');

// 11. Нерон перестаёт улыбаться и смотрит на него. «И потерял милость Нерона»
S(st(17), st(18), () => { const { s, cam } = base({ fog: ['#2a1414', 10, 60], env: .35 }); DUSK(s); theatre(s); const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); s.add(n.root);
  return { s, cam, u(lt) { sing(n, lt, .7); n.look = [-.55, .25]; n.pose.yaw = spr([[0, 0], [.3, -.35]], lt, 2.5, .7); n.setFace({ lidAdd: .3, brow: .55, smile: -.35, browUp: 0 });
    ck(cam, lt, [[0, [.6, T.STAGE_H + 1.4, T.STAGE_Z + .8], [0, T.STAGE_H + 1.6, T.STAGE_Z - 1.2], 30], [st(18) - st(17), [.3, T.STAGE_H + 1.55, T.STAGE_Z + .2], [0, T.STAGE_H + 1.62, T.STAGE_Z - 1.2], 24]]); } }; }, 'glare');

// --- ты и старик-торговец ---
function seatScene(o = {}) { const { s, cam } = base({ env: .45, fog: o.fog }); (o.light || LATE)(s); const A = theatre(s, { gap: o.gap }); const ppl = nearCrowd(s, o);
  const y = you(); sitAt(y, YOU.i, YOU.a); s.add(y.root); const m = merchant(); sitAt(m, MER.i, MER.a); s.add(m.root);
  const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); n.root.scale.setScalar(1.15); s.add(n.root);
  return { s, cam, A, ppl, y, m, n }; }
const Y = seat(YOU.i, YOU.a), MS = seat(MER.i, MER.a);
// точка камеры: место ряда i под углом a, поднятое на dy
const P = (i, a, dy = 1.1) => { const q = seat(i, a); return [q[0], q[1] + dy, q[2]]; };
const HM = (YOU.a + MER.a) / 2;
// точка на высоте головы сидящего (h — смещение вверх)
const EH = (i, a, h = 0) => { const q = seat(i, a); return [q[0], rowY(YOU.i) + 1.33 + h, q[2]]; };

// 12. «Рядом с тобой сидит старик-торговец»
S(st(18), st(19), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ gap: true });
  return { s, cam, u(lt) { sing(n, lt); A.userData.sway(lt); ppl.forEach((p, i) => p.live(lt, 0, i)); y.live(lt, 0, 1); m.live(lt, 0, 4); m.look = lt > 1.1 ? [-.6, 0] : [0, 0]; m.pose.yaw = spr([[0, 0], [1.2, -.4]], lt, 1.6, .7); m.setFace({ smile: .3 });
    ck(cam, lt, [[0, EH(2.2, HM - .05, .2), EH(5, HM, -.25), 56], [st(19) - st(18), EH(2.7, HM, .1), EH(5, HM, -.15), 50]]); } }; }, 'merchant');

// 13. Солнечные часы: тень ползёт. «Третий час»
// таймлапс: солнце идёт по небу, тени колонн ползут по сцене, Нерон всё поёт
const dialShot = (h0, h1, light) => () => { const { s, cam } = base({ env: .4 }); const sun = light(s); const A = theatre(s); const n = nero(); n.root.position.set(0, T.STAGE_H, T.STAGE_Z - 1.2); n.root.scale.setScalar(1.2); s.add(n.root);
  const sc = sun.shadow.camera; sc.left = -22; sc.right = 22; sc.top = 22; sc.bottom = -22; sc.far = 90; sc.updateProjectionMatrix();
  return { s, cam, u(lt) { const h = lerp(h0, h1, clamp(lt / 1.4)), az = lerp(1.1, -1.3, h); sun.position.set(Math.sin(az) * 26, lerp(20, 6, Math.abs(h - .3) * 1.4), Math.cos(az) * 12 - 6); sing(n, lt * 3); A.userData.sway(lt * 3, .03);
    ck(cam, lt, [[0, [-9, 9, 9], [0, 2.2, -4], 40], [1.4, [-7.5, 8, 7.5], [0, 2.4, -4], 36]]); } }; };
S(st(19), st(20), dialShot(.2, .3, LATE), 'hour3');

// 14. Старик бледнеет, держится за грудь и встаёт. «Он бледнеет и встаёт»
S(st(20), st(21), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ gap: true });
  return { s, cam, u(lt) { sing(n, lt); ppl.forEach((p, i) => p.live(lt, 0, i)); y.live(lt, 0, 1); y.look = [-.6, .1]; y.pose.yaw = -.35; y.setFace({ browUp: .5 });
    m.live(lt, 0, 4); m.setFace({ lidAdd: .15, brow: -.4, smile: -.4, browUp: .3 }); m.look = [0, -.3]; m.arms[1].sh.rotation.set(-1.3, 0, -.6); m.arms[1].el.rotation.x = -1.2;
    const up = eio(clamp((lt - .5) / .7)); m.legs.forEach(l => l.rotation.x = -Math.PI / 2 * (1 - up)); m.root.position.y = MS[1] + lerp(.45 - .64 + .085, 0, up) - .02; m.root.rotation.x = Math.sin(up * Math.PI) * .2;
    ck(cam, lt, [[0, EH(3.2, MER.a + .02, 0), EH(5, MER.a, -.1), 48], [st(21) - st(20), EH(2.6, MER.a + .03, .35), EH(5, MER.a, .4), 52]]); } }; }, 'pale');

// 15. Шаг к выходу: вид из-за твоего плеча, старик идёт по проходу к арке. «Делает шаг к выходу»
S(st(21), st(22), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ skipK: [2, 3, 6] });
  return { s, cam, u(lt) { sing(n, lt); ppl.forEach((p, i) => { p.live(lt, 0, i); p.look = [.6, 0]; }); y.live(lt, 0, 1); y.look = [.7, 0]; y.pose.yaw = .5; m.live(lt, 0, 4); m.legs.forEach(l => l.rotation.x = 0);
    const a = MER.a + lt * .09; const q = seat(5, a); m.root.position.set(q[0], q[1] - .02, q[2]); m.root.rotation.set(0, a + Math.PI / 2 + Math.PI, 0); walk(m, lt, 5, 0, .3); m.root.rotation.y = a - Math.PI / 2 + Math.PI;
    ck(cam, lt, [[0, EH(6.6, YOU.a - .06, .45), EH(5, MER.a + .12, 0), 58], [st(22) - st(21), EH(6.5, YOU.a - .04, .42), EH(5, MER.a + .2, .1), 54]]); } }; }, 'step');

// 16. Рука солдата на плече — крупно. «Солдат кладёт руку ему на плечо»
S(st(22), st(23), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ gap: true }); const p = praetor(0); s.add(p.root);
  const a = MER.a + .2, q = seat(5, a); m.root.position.set(q[0], q[1] - .02, q[2]); m.root.rotation.y = a - Math.PI / 2 + Math.PI; m.legs.forEach(l => l.rotation.x = 0);
  const pa = a + .07, pq = seat(5, pa); p.root.position.set(pq[0], pq[1], pq[2]); p.root.rotation.y = pa + Math.PI / 2 + Math.PI;
  return { s, cam, u(lt) { sing(n, lt); m.live(lt, 0, 4); m.setFace({ browUp: .8, lidAdd: -.1, smile: -.4 }); m.look = [0, 0]; m.pose.yaw = spr([[0, 0], [.6, .8]], lt, 3, .6);
    p.live(lt, 0, 2); p.look = [0, -.2]; const r = spr([[0, -.3], [.35, -1.45]], lt, 3, .75); p.arms[0].sh.rotation.set(r, 0, .25); p.arms[0].el.rotation.x = -.2;
    const mid = EH(5, a + .035, .1);
    ck(cam, lt, [[0, EH(2.6, a + .03, .4), mid, 50], [st(23) - st(22), EH(3.1, a + .035, .3), [mid[0], mid[1] - .05, mid[2]], 44]]); shake(cam, lt, .45, .05, .25); } }; }, 'hand');

// 17. Его уводят в тёмную арку; песня не прерывается (Нерон на фоне). «Его уводят. Песня не прерывается»
S(st(23), st(25), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, skipK: [2, 3, 6] }); const p = praetor(0); s.add(p.root);
  const aa = 1.05, ax = Math.sin(aa) * (rowR(5) + .3), az = Math.cos(aa) * (rowR(5) + .3); 
  return { s, cam, u(lt) { sing(n, lt); ppl.forEach((pp, i) => { pp.live(lt, 0, i); pp.look = [0, 0]; }); y.live(lt, 0, 1); y.look = [.6, 0];
    const a = MER.a + .2 + lt * .12; const q = seat(5, a), pq = seat(5, a + .06); m.root.position.set(q[0], q[1] - .02, q[2]); m.root.rotation.y = a - Math.PI / 2 + Math.PI; p.root.position.set(pq[0], pq[1], pq[2]); p.root.rotation.y = a - Math.PI / 2 + Math.PI;
    m.live(lt, 0, 4); walk(m, lt, 5, 0, .3); m.pose.pitch = .25; p.live(lt, 0, 2); walk(p, lt, 5, 1, .3); p.arms[0].sh.rotation.set(-1.4, 0, .3);
    const T2 = st(25) - st(23);
    ck(cam, lt, [[0, EH(2.2, MER.a + .22, .35), EH(5, MER.a + .27, .1), 50], [T2 * .5, EH(2.2, MER.a + .26, .35), [ax, rowY(4) + 1.4, az], 48], [T2, EH(2.4, MER.a + .18, .3), [0, T.STAGE_H + 1.5, T.STAGE_Z - 1.2], 30]]); } }; }, 'away');

// 18. Солнечные часы: «Пятый час»
S(st(25), st(26), dialShot(.5, .62, DUSK), 'hour5');

// 19. Ты на скамье: ноги затекли, ёрзаешь. «Ты не чувствуешь ног»
S(st(26), st(27), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, gap: true }); m.root.visible = false;
  return { s, cam, u(lt) { sing(n, lt); ppl.forEach((p, i) => p.live(lt, 0, i)); y.live(lt, 0, 1); y.setFace({ brow: -.4, smile: -.3, lidAdd: .15 }); y.look = [0, -.4]; y.pose.pitch = .2;
    y.arms.forEach((a, i) => { a.sh.rotation.x = -.5; a.el.rotation.x = -.4 + Math.sin(lt * 6 + i) * .1; }); y.legs[0].rotation.x = -Math.PI / 2 + Math.max(0, Math.sin(lt * 4)) * .12;
    ck(cam, lt, [[0, EH(3.0, YOU.a + .01, .05), EH(5, YOU.a, -.3), 50], [st(27) - st(26), EH(3.5, YOU.a + .015, .02), EH(5, YOU.a, -.1), 42]]); } }; }, 'legs');

// 20. Глаза закрываются: твой взгляд на сцену (веки — оверлей). «Глаза закрываются сами»
S(st(27), st(28), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK }); y.root.visible = false; m.root.visible = false;
  return { s, cam, u(lt) { sing(n, lt); A.userData.sway(lt); ppl.forEach((p, i) => p.live(lt, 0, i));
    ck(cam, lt, [[0, EH(5, YOU.a, 0), [0, T.STAGE_H + 1.4, T.STAGE_Z - 1.2], 34], [st(28) - st(27), EH(4.95, YOU.a, -.05), [.2, T.STAGE_H + 1.0, T.STAGE_Z - 1.2], 30]]); cam.rotation.z += Math.sin(lt * 1.3) * .03; } }; }, 'eyes');

// 21. Темнота (моргнул). «Ты моргаешь. Один раз. Слишком долго» — кадр почти чёрный, щель век
S(st(28), st(31), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK }); y.root.visible = false; m.root.visible = false;
  return { s, cam, u(lt) { sing(n, lt); ck(cam, lt, [[0, EH(5, YOU.a, 0), [.2, T.STAGE_H + 1.0, T.STAGE_Z - 1.2], 30], [4, EH(4.9, YOU.a, 0), [.2, T.STAGE_H + 1.0, T.STAGE_Z - 1.2], 30]], 0); } }; }, 'dark');

// 22. Тишина: глаза открываются — Нерон стоит молча, лира опущена, смотрит прямо на тебя. «Тишина. Песня закончилась»
S(st(31), st(33), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, fog: ['#1a0c10', 20, 70] }); y.root.visible = false; m.root.visible = false;
  return { s, cam, u(lt) { n.live(lt, 0, 2); n.look = [.25, .15]; n.pose.yaw = .2; n.setFace({ lidAdd: .25, brow: .5, smile: -.1, browUp: 0 }); n.arms.forEach(a => { a.sh.rotation.set(-.15, 0, 0); a.el.rotation.x = -.15; }); n.lyre.position.set(.32, .5, .12); n.lyre.rotation.set(0, 0, -.2);
    ppl.forEach((p, i) => { p.live(lt, 0, i); p.look = [0, 0]; });
    const T2 = st(33) - st(31);
    ck(cam, lt, [[0, EH(5, YOU.a, 0), [0, T.STAGE_H + 1.4, T.STAGE_Z - 1.2], 30], [T2, EH(4.8, YOU.a - .01, 0), [0, T.STAGE_H + 1.62, T.STAGE_Z - 1.2], 12]], 0); } }; }, 'silence');

// 23. Весь театр смотрит на тебя: обратная точка из-за плеча Нерона. «Весь театр смотрит на тебя»
S(st(33), st(34), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, fog: ['#1a0c10', 25, 80] }); m.root.visible = false;
  return { s, cam, u(lt) { const k = clamp(lt / 1.2); A.userData.turn(.2 + k * .8, Y[0], Y[2]); n.live(lt, 0, 2); n.look = [0, 0]; n.arms.forEach(a => { a.sh.rotation.set(-.15, 0, 0); }); n.lyre.position.set(.32, .5, .12);
    ppl.forEach((p, i) => { p.live(lt, 0, i); const q = p.root.position; const dy = Math.atan2(Y[0] - q.x, Y[2] - q.z) - p.root.rotation.y; const d = ((dy + Math.PI * 3) % (Math.PI * 2)) - Math.PI; p.pose.yaw = clamp(d, -1.2, 1.2) * clamp(k * 2 - i * .08); p.look = [clamp(d, -.8, .8), 0]; p.setFace({ smile: -.2, browUp: 0, lidAdd: .1 }); });
    y.live(lt, 0, 1); y.look = [0, 0]; y.setFace({ browUp: .9, lidAdd: -.15, smile: -.3 });
    ck(cam, lt, [[0, [.9, T.STAGE_H + 2.0, T.STAGE_Z - 2.2], EH(5, HM, -.1), 26], [st(34) - st(33), [.7, T.STAGE_H + 1.9, T.STAGE_Z - 1.6], EH(5, YOU.a, -.05), 12]], 0); } }; }, 'stare');

// 24. Император спускается со сцены по ступеням и идёт к твоему ряду. «Император спускается со сцены»
S(st(34), st(35), () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, fog: ['#1a0c10', 25, 80] }); m.root.visible = false; y.root.visible = false; A.userData.turn(1, Y[0], Y[2]);
  return { s, cam, u(lt) { const T2 = st(35) - st(34), k = clamp(lt / T2); const z = lerp(T.STAGE_Z - 1.2, T.STAGE_Z + 3.4, k), yy = T.STAGE_H * (1 - clamp((z - T.STAGE_Z) / 1.7)); n.root.position.set(lerp(0, .6, k), Math.max(0, yy), z); n.root.rotation.y = .1;
    n.live(lt, 0, 2); n.look = [0, 0]; walk(n, lt, 4.2, 0, .35); n.root.position.y += Math.abs(Math.sin(lt * 4.2)) * .03; n.setFace({ smile: .15, lidAdd: .25, brow: .4 }); n.lyre.visible = false;
    ppl.forEach((p, i) => { p.live(lt, 0, i); p.pose.yaw = 0; p.look = [0, 0]; });
    ck(cam, lt, [[0, EH(5, YOU.a, 0), [0, T.STAGE_H + 1.4, T.STAGE_Z - 1.2], 22], [T2, EH(4.9, YOU.a - .005, 0), [.6, 1.3, T.STAGE_Z + 3.4], 30]], 0); } }; }, 'descend');

// 25. Он садится рядом, на место старика, и поворачивается к тебе. «И садится рядом с тобой»
S(st(35), END, () => { const { s, cam, A, ppl, y, m, n } = seatScene({ light: DUSK, fog: ['#1a0c10', 20, 70] }); m.root.visible = false; y.root.visible = false; A.userData.turn(1, Y[0], Y[2]); n.lyre.visible = false; n.root.scale.setScalar(1);
  return { s, cam, u(lt) { const sitK = eio(clamp((lt - .2) / .7)); n.root.position.set(MS[0], MS[1] - .02 + lerp(0, .45 - .64 + .085, sitK), MS[2]); n.legs.forEach(l => l.rotation.x = -Math.PI / 2 * sitK); n.root.rotation.y = MER.a + Math.PI;
    n.pose.sway = 0; n.pose.yaw = spr([[0, 0], [1.1, 1.0]], lt, 1.4, .8); n.look = lt > .9 ? [.8, 0] : [.3, 0]; n.live(lt, 0, 2); n.setFace({ smile: lt > 1.6 ? .55 : .1, lidAdd: .25, brow: .45 });
    ppl.forEach((p, i) => p.live(lt, 0, i));
    ck(cam, lt, [[0, EH(5.7, YOU.a - .03, .1), EH(3.6, MER.a - .02, -.1), 62], [1.6, EH(5.7, YOU.a - .035, .1), EH(5, MER.a, 0), 52], [END - st(35), EH(5.6, YOU.a - .03, .08), EH(5, MER.a, .02), 42]], 0); } }; }, 'final');
