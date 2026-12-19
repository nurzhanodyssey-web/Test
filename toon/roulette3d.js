// 3D-рулетка в стиле референса: ряд стеклянных колб в тёмной лаборатории, внутри toon-персонажи,
// лампы с лучами и пылью, таблички с именами, жёлто-чёрная разметка, красный неон.
// buildRoulette({cast, seq, env}) -> {s, cam, u(lt), st}; st.v — скорость (для смаза), st.reveal — раскрытие.
import * as THREE from 'three';
import { toonChar, clothTex } from './toon.js';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, t) => a + (b - a) * t;
const eo = x => 1 - Math.pow(1 - clamp(x), 3), eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const hash = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const M = (color, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color, roughness: .5, metalness: 0 }, o));
function ctex(w, h, draw, rep) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; draw(cv.getContext('2d'), w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; }
let SOFT = null; const soft = () => SOFT || (SOFT = ctex(128, 128, (c) => { const g = c.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 128, 128); }));

/* ---------- персонажи для колб (общие для всех серий) ---------- */
export const CAST = {
  stalin: { name: 'СТАЛИН', make: () => toonChar({ skin: '#e8c4a0', shirtTex: clothTex('#8a8874'), collar: '#8a8874', pants: '#6a6858', shoes: '#0e0e10', hair: 'short', hairCol: '#55524c',
    face: { eyeR: 28, lid: .45, brow: .12, browCol: '#2a2826', browThick: 1.4, mustache: '#2a2420', mouthW: 11, stubble: true } }) },
  napoleon: { name: 'НАПОЛЕОН', make: () => toonChar({ skin: '#f0d0b0', shirtTex: clothTex('#1f2e6a'), collar: '#e8e0cc', pants: '#efeae0', shoes: '#0e0e10', hat: 'bicorne', hair: 'short', hairCol: '#3a2618', belt: '#e8e0cc',
    face: { eyeR: 29, lid: .3, brow: .22, browCol: '#3a2618', mouthW: 11, smile: -.15 } }) },
  caligula: { name: 'КАЛИГУЛА', make: () => toonChar({ skin: '#f0cca8', shirtTex: clothTex('#eee6d6'), collar: '#eee6d6', robe: '#eee6d6', trim: '#6a1a4a', sleeves: 'short', hat: 'laurel', hair: 'curly', hairCol: '#6a4a2a', shoes: '#6a4a2a',
    face: { eyeR: 31, lid: .42, brow: .28, browCol: '#4a3020', mouthW: 15, smile: .45 } }) },
  dracula: { name: 'ДРАКУЛА', make: () => toonChar({ skin: '#ecd2bc', shirt: '#7a0e12', robe: '#7a0e12', trim: '#c9a032', buttons: '#c9a032', collar: '#c9a032', hat: 'fur', hatCol: '#7a0e12', furCol: '#2a1a14', hair: 'short', hairCol: '#0c0a08',
    face: { eyeR: 29, lid: .45, brow: .42, browCol: '#0c0a08', browThick: 1.3, mustache: '#14100c', mouthW: 11, smile: -.2 } }) },
  ivan: { name: 'ИВАН ГРОЗНЫЙ', make: () => toonChar({ skin: '#e4bf98', shirt: '#8a1a14', robe: '#8a1a14', trim: '#f0e8d8', buttons: '#c9a032', collar: '#f0e8d8', hat: 'kolpak', hatCol: '#c9a032', furCol: '#4a3424', hair: 'short', hairCol: '#2a1a12',
    beard: { col: '#3a2418', type: 'pointed' }, face: { eyeR: 30, lid: .48, brow: .38, browCol: '#2a1a10', browThick: 1.25, iris: '#140a04', mustache: '#3a2418', mouthW: 11, smile: -.2 } }) },
  sil: { name: '???', make: () => toonChar({ silhouette: true, hat: 'fur', hair: 'short' }) },
};

/* ---------- одна колба ---------- */
const GLASS = () => new THREE.MeshPhysicalMaterial({ color: '#d4e6f4', transparent: true, opacity: .07, roughness: .08, metalness: .1, envMapIntensity: .7, side: THREE.DoubleSide, depthWrite: false });
function capsule(name, ch, i) {
  const g = new THREE.Group();
  const metal = M('#2c2c34', { metalness: .85, roughness: .32 });
  g.add(new THREE.Mesh(new THREE.CylinderGeometry(.72, .78, .2, 48), metal).translateY(.1));
  const ring = new THREE.Mesh(new THREE.TorusGeometry(.66, .018, 8, 64), new THREE.MeshStandardMaterial({ color: '#ff2020', emissive: '#ff2020', emissiveIntensity: 1.6 })); ring.rotation.x = Math.PI / 2; ring.position.y = .205; g.add(ring);
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(.6, .6, .02, 48), M('#5a5a66', { metalness: .7, roughness: .25 })); plate.position.y = .21; g.add(plate);
  // стекло + швы + блики
  const tube = new THREE.Mesh(new THREE.CylinderGeometry(.62, .62, 2.3, 48, 1, true), GLASS()); tube.position.y = 1.36; tube.renderOrder = 2; g.add(tube);
  for (const a of [-.55, .55, Math.PI - .5, Math.PI + .5]) { const bar = new THREE.Mesh(new THREE.BoxGeometry(.03, 2.3, .03), metal); bar.position.set(Math.sin(a) * .62, 1.36, Math.cos(a) * .62); g.add(bar); }
  const hl = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .22, blending: THREE.AdditiveBlending, depthWrite: false });
  for (const [a, w, o] of [[-.32, .07, .3], [-.2, .025, .5], [.42, .04, .18]]) { const p = new THREE.Mesh(new THREE.PlaneGeometry(w, 2.15), hl.clone()); p.material.opacity = o; p.position.set(Math.sin(a) * .63, 1.36, Math.cos(a) * .63); p.rotation.y = a; p.renderOrder = 3; g.add(p); }
  // верхняя крышка, лампа, луч
  g.add(new THREE.Mesh(new THREE.CylinderGeometry(.74, .7, .26, 48), metal).translateY(2.64));
  const lamp = new THREE.Mesh(new THREE.CircleGeometry(.3, 32), new THREE.MeshBasicMaterial({ color: '#b8b8b8' })); lamp.rotation.x = Math.PI / 2; lamp.position.y = 2.505; g.add(lamp);
  const beam = new THREE.Mesh(new THREE.CylinderGeometry(.28, .6, 2.3, 32, 1, true), new THREE.MeshBasicMaterial({ color: '#dfe8ff', transparent: true, opacity: .025, blending: THREE.AdditiveBlending, depthWrite: false })); beam.position.y = 1.36; beam.renderOrder = 1; g.add(beam);
  const dust = []; for (let k = 0; k < 26; k++) { const d = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft(), color: '#ffffff', transparent: true, opacity: .8, depthWrite: false, blending: THREE.AdditiveBlending })); d.scale.setScalar(.018 + hash(i * 40 + k) * .02); d.userData = { x: (hash(k + i * 7) - .5) * .9, z: (hash(k * 3 + i) - .5) * .9, o: hash(k * 5 + i) * 9, v: .08 + hash(k + 3) * .12 }; g.add(d); dust.push(d); }
  // табличка с именем
  const tex = ctex(512, 112, (c, w, h) => { c.fillStyle = '#0c0c10'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(255,60,60,.7)'; c.lineWidth = 5; c.strokeRect(4, 4, w - 8, h - 8); c.font = `600 ${name.length > 9 ? 50 : 62}px Osw`; c.fillStyle = '#eeeeee'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.letterSpacing = '4px'; c.fillText(name, w / 2, h / 2 + 3); });
  const pl = new THREE.Mesh(new THREE.BoxGeometry(1.28, .28, .05), [M('#111'), M('#111'), M('#111'), M('#111'), new THREE.MeshBasicMaterial({ map: tex }), M('#111')]); pl.position.set(0, 3.08, .25); g.add(pl);
  // персонаж
  ch.root.position.set(0, .22, 0); ch.root.scale.setScalar(1.0); g.add(ch.root);
  return { g, ch, dust, tube };
}

/* ---------- сцена ---------- */
export function buildRoulette({ cast, seq, env, RW = 576, RH = 1024, spin = 4.2 }) {
  const s = new THREE.Scene(); s.background = new THREE.Color('#050406'); s.fog = new THREE.Fog('#0a0406', 7, 20);
  if (env) { s.environment = env; s.environmentIntensity = .5; }
  const SP = 1.75, N = seq.length;
  // пол: глянцевый, с жёлто-чёрной полосой
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 20), M('#0c0c10', { metalness: .6, roughness: .28 })); floor.rotation.x = -Math.PI / 2; floor.position.set(N * SP / 2, 0, 0); s.add(floor);
  const hz = ctex(256, 64, (c, w, h) => { c.fillStyle = '#111'; c.fillRect(0, 0, w, h); c.fillStyle = '#d8a818'; for (let x = -64; x < w + 64; x += 48) { c.beginPath(); c.moveTo(x, h); c.lineTo(x + 24, h); c.lineTo(x + 24 + 40, 0); c.lineTo(x + 40, 0); c.fill(); } }, [N * 3, 1]);
  const strip = new THREE.Mesh(new THREE.PlaneGeometry(N * SP + 20, .32), M('#ffffff', { map: hz, roughness: .6 })); strip.rotation.x = -Math.PI / 2; strip.position.set(N * SP / 2, .004, 1.25); s.add(strip);
  // задняя стена: панели, красные неоновые вертикали, верхняя линия
  const wallT = ctex(256, 512, (c, w, h) => { c.fillStyle = '#121216'; c.fillRect(0, 0, w, h); c.strokeStyle = '#1e1e24'; c.lineWidth = 6; for (let y = 0; y < h; y += 128) c.strokeRect(10, y + 10, w - 20, 108); for (let k = 0; k < 200; k++) { c.fillStyle = `rgba(0,0,0,${hash(k) * .2})`; c.fillRect(hash(k + 1) * w, hash(k + 2) * h, 3, 3); } }, [N, 1]);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(N * SP + 20, 6), M('#ffffff', { map: wallT, roughness: .7, metalness: .3 })); wall.position.set(N * SP / 2, 3, -1.5); s.add(wall);
  const neon = new THREE.MeshStandardMaterial({ color: '#ff1a1a', emissive: '#ff1a1a', emissiveIntensity: 1.8 });
  for (let k = -3; k < N + 3; k++) { const v = new THREE.Mesh(new THREE.BoxGeometry(.05, 2.4, .05), neon); v.position.set(k * SP + SP / 2, 1.7, -1.45); s.add(v); }
  const top = new THREE.Mesh(new THREE.BoxGeometry(N * SP + 20, .05, .05), neon); top.position.set(N * SP / 2, 3.55, -1.4); s.add(top);
  // потолок: красные полосы, уходящие на зрителя (как в референсе)
  for (let k = 0; k < N * 3; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.03, .03, 6 + hash(k) * 4), neon); b.position.set(-4 + k * SP / 2.2 + hash(k + 3) * .4, 4.1 + hash(k + 5) * .5, 1.5); b.rotation.x = .25; s.add(b); }
  s.add(new THREE.HemisphereLight('#4a2a34', '#000000', .7));
  const backRed = new THREE.PointLight('#ff2020', 3, 9, 1.4); s.add(backRed);
  const keys = [0, 1, 2].map(() => { const L = new THREE.SpotLight('#fff4e8', 6, 6, .42, .7, 1.2); s.add(L, L.target); return L; });
  const fill = new THREE.PointLight('#c8d4ff', 2.2, 8, 1.5); s.add(fill);
  // туман у пола
  const fogS = []; for (let k = 0; k < N * 3; k++) { const f = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft(), color: '#9aa2b4', transparent: true, opacity: .09, depthWrite: false })); f.scale.set(2.6, .7, 1); f.position.set(-2 + k * SP / 2.5, .25 + hash(k) * .2, .6 + hash(k + 2) * .8); f.userData.o = hash(k + 9) * 6; s.add(f); fogS.push(f); }
  // колбы
  const caps = seq.map((key, i) => { const c = capsule(cast[key].name, cast[key].make(), i); c.g.position.x = i * SP; s.add(c.g); return c; });
  const cam = new THREE.PerspectiveCamera(40, RW / RH, .05, 100);
  const st = { v: 0, reveal: false, rt: 0 };
  // позиция рулетки: сначала быстро, затем плавная остановка + отскок
  const P = lt => { const u = clamp(lt / spin); let p = (N - 1) * (1 - Math.pow(1 - u, 3.2)); if (lt > spin) p = (N - 1) + .05 * Math.sin((lt - spin) * 18) * Math.exp(-(lt - spin) * 6); return p; };
  return { s, cam, st, caps, u(lt) {
    const p = P(lt); st.v = Math.abs(P(lt + .02) - P(lt - .02)) / .04; st.reveal = lt > spin + .45; st.rt = lt - spin - .45;
    const x = p * SP;
    if (!st.reveal) { cam.fov = 33; cam.position.set(x, 1.7, 6.7); cam.lookAt(x, 1.78, 0); }
    else { const k = eio(st.rt / .7); cam.fov = lerp(33, 33, k); cam.position.set(x, lerp(1.7, 1.5, k), lerp(6.7, 4.9, k)); cam.lookAt(x, lerp(1.78, 1.66, k), 0); }
    cam.updateProjectionMatrix();
    const ci = Math.round(p); keys.forEach((L, j) => { const cx = (ci - 1 + j) * SP; L.position.set(cx, 2.4, 1.5); L.target.position.set(cx, 1.1, 0); });
    backRed.position.set(x, 2.6, -.8); fill.position.set(x + .8, 1.8, 3);
    // мигание ламп перед остановкой
    const fl = lt > spin && lt < spin + .45 ? (hash(Math.floor(lt * 30)) > .5 ? .15 : 1) : 1; keys.forEach(L => L.intensity = 6 * fl);
    caps.forEach((c, i) => { c.ch.live(lt + i * .7, 0, i); c.dust.forEach(d => { const u = d.userData; d.position.set(u.x * .9, .4 + ((lt * u.v + u.o) % 2.1), u.z * .9); }); });
    if (st.reveal) { const w = caps[N - 1].ch; w.setFace({ lidAdd: .05 }); w.pose.yaw = 0; }
    fogS.forEach(f => { f.position.x += Math.sin(lt + f.userData.o) * .002; });
  } };
}
