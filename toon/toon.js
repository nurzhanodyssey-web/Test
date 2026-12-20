// Мультяшные 3D-персонажи в стиле референса: объёмное тело, нарисованное лицо (canvas-текстура),
// моргание, речь (открытие рта), позы рук. Всё процедурно, без внешних моделей.
import * as THREE from 'three';
export {THREE};

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const hash = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// Плавность «как у живых»: значение догоняет ключи затухающей пружиной (перелёт и оседание), детерминированно для любого t.
// keys: [[t0, v0], [t1, v1], ...] — с момента ti цель = vi. hz — частота (чем больше, тем резче), z — затухание (<1 — с перелётом).
export function spr(keys, t, hz = 2.2, z = .55, delay = 0) {
  if (!keys.length) return 0; let x = keys[0][1], v = 0, tgt = x, k = 0; const dt = 1 / 240, w = 2 * Math.PI * hz, end = t - delay;
  for (let tt = 0; tt < end; tt += dt) { while (k < keys.length && keys[k][0] <= tt) tgt = keys[k++][1]; const a = w * w * (tgt - x) - 2 * z * w * v; v += a * dt; x += v * dt; }
  return x;
}
export const ease5 = x => { x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10); };

function canvasTex(w, h, draw, rep) {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const c = cv.getContext('2d'); draw(c, w, h);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); }
  t.userData = { cv, c }; return t;
}
const std = (o) => new THREE.MeshStandardMaterial(Object.assign({ roughness: .75, metalness: 0 }, o));

// ---------- одежда ----------
export function stripeTex(a = '#f2f0ea', b = '#24304e', n = 14) {
  return canvasTex(256, 256, (c, w, h) => {
    c.fillStyle = a; c.fillRect(0, 0, w, h);
    c.fillStyle = b; const s = h / n;
    for (let i = 0; i < n; i += 2) c.fillRect(0, i * s, w, s * .8);
    // ткань: лёгкий шум
    for (let i = 0; i < 1500; i++) { c.fillStyle = `rgba(0,0,0,${hash(i) * .06})`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2, 2); }
  });
}
export function clothTex(col, dark = .08) {
  return canvasTex(256, 256, (c, w, h) => {
    c.fillStyle = col; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 2500; i++) { c.fillStyle = `rgba(0,0,0,${hash(i) * dark})`; c.fillRect(hash(i + 1) * w, hash(i + 2) * h, 2, 3); }
    for (let i = 0; i < 800; i++) { c.fillStyle = `rgba(255,255,255,${hash(i + 9) * .05})`; c.fillRect(hash(i + 4) * w, hash(i + 5) * h, 2, 2); }
  });
}

// ---------- лицо ----------
// Текстура на сфере головы: перед головы (+z) — это u=0.25 в SphereGeometry.
// Рисуем на холсте 1024x512, центр лица x=256.
function drawFace(c, W, H, f, st) {
  c.fillStyle = f.skin; c.fillRect(0, 0, W, H);
  // румянец/веснушки/щетина
  const cx = 256, ey = H * .47;
  const blush = (x, y) => { const g = c.createRadialGradient(x, y, 0, x, y, 34); g.addColorStop(0, f.blush); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(x - 40, y - 40, 80, 80); };
  blush(cx - 70, ey + 52); blush(cx + 70, ey + 52);
  if (f.freckles) for (let i = 0; i < 22; i++) { const s = i % 2 ? 1 : -1; c.fillStyle = `rgba(150,70,40,${.3 + hash(i) * .25})`; c.beginPath(); c.arc(cx + s * (40 + hash(i + 3) * 60), ey + 30 + hash(i + 7) * 50, 1.6 + hash(i + 2) * 1.6, 0, 7); c.fill(); }
  if (f.stubble) for (let i = 0; i < 260; i++) { c.fillStyle = `rgba(60,40,30,${.12 + hash(i) * .15})`; const a = hash(i + 5) * Math.PI, r = 70 + hash(i + 6) * 40; c.fillRect(cx + Math.cos(a) * r * .9, ey + 70 + Math.sin(a) * r * .55, 2, 2); }
  if (f.wrinkles) { c.strokeStyle = 'rgba(80,40,30,.35)'; c.lineWidth = 3; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(cx - 50, H * .26 + i * 11); c.quadraticCurveTo(cx, H * .25 + i * 11 - 4, cx + 50, H * .26 + i * 11); c.stroke(); } }

  // глаза
  const ex = 50, er = (f.eyeR || 30) * (f.eyeK ?? .78);
  // тени под глазами и носогубные складки (взрослое лицо, как в референсе)
  for (const s of [-1, 1]) { const g = c.createRadialGradient(cx + s * 50, ey + 30, 0, cx + s * 50, ey + 30, 34); g.addColorStop(0, 'rgba(110,50,40,.22)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(cx + s * 50 - 40, ey - 10, 80, 80);
    c.strokeStyle = 'rgba(110,50,35,.28)'; c.lineWidth = 3; c.beginPath(); c.moveTo(cx + s * 24, ey + 52); c.quadraticCurveTo(cx + s * 40, ey + 72, cx + s * 36, ey + 92); c.stroke(); }
  const look = st.look || [0, 0];
  for (const s of [-1, 1]) {
    const x = cx + s * ex, y = ey;
    c.save();
    c.beginPath(); c.ellipse(x, y, er * .82, er, 0, 0, 7); c.closePath();
    c.fillStyle = '#fbf8ef'; c.fill();
    c.clip();
    // зрачок
    const px = x + look[0] * er * .35, py = y + look[1] * er * .3 + er * .1;
    c.fillStyle = f.iris || '#2a1a10'; c.beginPath(); c.ellipse(px, py, er * .42, er * .5, 0, 0, 7); c.fill();
    c.fillStyle = '#000'; c.beginPath(); c.ellipse(px, py, er * .24, er * .3, 0, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(px - er * .14, py - er * .18, er * .11, 0, 7); c.fill();
    // верхнее веко (полуприкрытые глаза = подозрительный взгляд); blink 0..1 закрывает полностью
    const lid = clamp((f.lid ?? .35) + (st.lidAdd || 0) + (st.blink || 0) * (1 - (f.lid ?? .35)));
    const ly = y - er + lid * er * 2.05;
    c.fillStyle = f.lidCol || f.skin;
    c.beginPath(); c.moveTo(x - er * 1.2, y - er * 1.3); c.lineTo(x + er * 1.2, y - er * 1.3); c.lineTo(x + er * 1.2, ly); c.quadraticCurveTo(x, ly + er * .18, x - er * 1.2, ly); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(40,20,10,.9)'; c.lineWidth = 4; c.beginPath(); c.moveTo(x - er * 1.0, ly); c.quadraticCurveTo(x, ly + er * .18, x + er * 1.0, ly); c.stroke();
    // нижнее веко (лёгкая тень)
    c.strokeStyle = 'rgba(120,60,40,.35)'; c.lineWidth = 3; c.beginPath(); c.ellipse(x, y + 2, er * .8, er, 0, .25, Math.PI - .25); c.stroke();
    c.restore();
    c.strokeStyle = 'rgba(40,20,10,.8)'; c.lineWidth = 3.5; c.beginPath(); c.ellipse(x, y, er * .82, er, 0, 0, 7); c.stroke();
    // брови
    const ba = (st.brow ?? f.brow ?? .15) * s; // наклон: + = злые (внутрь вниз)
    const by = y - er - 16 - (st.browUp || 0) * 14;
    c.save(); c.translate(x, by); c.rotate(-ba);
    c.fillStyle = f.browCol || '#3a2416';
    c.beginPath(); c.ellipse(0, 0, er * 1.05, 8 * (f.browThick || 1), 0, 0, 7); c.fill();
    c.restore();
  }
  // нос — маленький мазок тени
  c.fillStyle = 'rgba(150,70,50,.35)'; c.beginPath(); c.ellipse(cx, ey + 46, 9, 6, 0, 0, 7); c.fill();
  // рот
  const mo = clamp(st.mouth || 0), my = ey + 84, mw = f.mouthW || 18;
  if (mo < .05) {
    c.strokeStyle = '#5a2418'; c.lineWidth = 4; c.lineCap = 'round';
    const curve = st.smile ?? f.smile ?? -.1;
    c.beginPath(); c.moveTo(cx - mw, my); c.quadraticCurveTo(cx, my + curve * 26, cx + mw, my); c.stroke();
  } else {
    const ow = mw * (.55 + mo * .55), oh = 4 + mo * 24; c.fillStyle = '#4a1410'; c.beginPath(); c.ellipse(cx, my + mo * 6, ow, oh, 0, 0, 7); c.fill();
    c.fillStyle = '#c4544a'; c.beginPath(); c.ellipse(cx, my + 3 + mo * 18, ow * .7, 2 + mo * 7, 0, 0, 7); c.fill(); if (mo > .5) { c.fillStyle = '#f4f0e8'; c.fillRect(cx - ow * .6, my + mo * 6 - oh + 2, ow * 1.2, 5); }
    c.strokeStyle = 'rgba(60,20,10,.8)'; c.lineWidth = 2.5; c.beginPath(); c.ellipse(cx, my + mo * 6, ow, oh, 0, 0, 7); c.stroke();
  }
  if (f.mustache) { c.fillStyle = f.mustache; c.beginPath(); c.ellipse(cx - 24, my - 16, 30, 13, .25, 0, 7); c.ellipse(cx + 24, my - 16, 30, 13, -.25, 0, 7); c.fill(); }
}

// ---------- персонаж ----------
// opts: skin, shirt (texture|color), pants, shoes, hair ('curly'|'short'|'bald'|'none'), hairCol, face{...}, suspenders, scale
export function toonChar(o = {}) {
  const f = Object.assign({ skin: '#f1c9a0', blush: 'rgba(230,110,90,.35)' }, o.face || {}, { skin: o.skin || '#f1c9a0' });
  const g = new THREE.Group();
  const skinM = std({ color: f.skin, roughness: .88, envMapIntensity: .5 });
  const shirtM = o.shirtTex ? std({ map: o.shirtTex }) : std(o.armor ? { color: o.shirt || '#9a9aa2', metalness: .75, roughness: .35 } : { color: o.shirt || '#888' });
  const pantsM = o.pantsTex ? std({ map: o.pantsTex }) : std({ color: o.pants || '#2b3446' });
  const shoeM = std({ color: o.shoes || '#1d1612', roughness: .45 });
  const mk = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = true; m.receiveShadow = true; return m; };

  // туловище: тело вращения (плечи скруглённые, к поясу чуть уже)
  const prof = [[0, 0], [.2, 0], [.235, .06], [.235, .3], [.25, .46], [.24, .53], [.18, .6], [.08, .62], [0, .62]].map(p => new THREE.Vector2(p[0], p[1]));
  const torsoGeo = new THREE.LatheGeometry(prof, 40);
  const torso = mk(torsoGeo, shirtM, 0, .62, 0); torso.scale.set(1.12, 1, .78);
  g.add(torso);
  // воротник
  const collar = mk(new THREE.TorusGeometry(.085, .025, 10, 24), std({ color: o.collar || '#f2f0ea' }), 0, 1.23, 0); collar.rotation.x = Math.PI / 2; g.add(collar);
  if (o.suspenders) {
    const sm = std({ color: o.suspenders, roughness: .5 });
    for (const s of [-1, 1]) {
      const strap = mk(new THREE.BoxGeometry(.04, .62, .012), sm, s * .11, .93, .2); strap.rotation.x = -.06; g.add(strap);
      const back = mk(new THREE.BoxGeometry(.04, .62, .012), sm, s * .11, .93, -.19); g.add(back);
      const btn = mk(new THREE.CylinderGeometry(.018, .018, .01, 12), std({ color: '#b8a070', metalness: .6, roughness: .3 }), s * .11, .66, .205); btn.rotation.x = Math.PI / 2; g.add(btn);
    }
  }
  const bulk = o.bulk || 1;
  torso.scale.x *= bulk; torso.scale.z *= Math.sqrt(bulk);
  // длинный кафтан / ряса до пола
  if (o.robe) {
    const rm = o.robeTex ? std({ map: o.robeTex }) : std({ color: o.robe, roughness: .85 });
    const rp = [[0, .02], [.31, .02], [.3, .08], [.27, .35], [.245, .62], [.2, .7], [0, .7]].map(p => new THREE.Vector2(p[0], p[1]));
    const robe = mk(new THREE.LatheGeometry(rp, 40), rm, 0, 0, 0); robe.scale.set(1.12 * bulk, 1, .82); g.add(robe);
    if (o.trim) { const tr = mk(new THREE.TorusGeometry(.305, .022, 8, 40), std({ color: o.trim, roughness: .9 }), 0, .04, 0); tr.rotation.x = Math.PI / 2; tr.scale.set(1.12 * bulk, .82, 1); g.add(tr);
      const st = mk(new THREE.BoxGeometry(.05, 1.18, .02), std({ color: o.trim, roughness: .9 }), 0, .63, .215); st.rotation.x = .05; g.add(st); }
    if (o.buttons) for (let i = 0; i < 6; i++) g.add(mk(new THREE.SphereGeometry(.016, 10, 8), std({ color: o.buttons, metalness: .8, roughness: .25 }), 0, .78 + i * .075, .205 - i * .002));
  }
  if (o.apron) { const ap = mk(new THREE.BoxGeometry(.38, .75, .02), std({ color: o.apron, roughness: .55 }), 0, .62, .19); ap.rotation.x = -.04; g.add(ap); }
  if (o.belt) { const b = mk(new THREE.TorusGeometry(.245, .022, 8, 40), std({ color: o.belt, roughness: .7 }), 0, .7, 0); b.rotation.x = Math.PI / 2; b.scale.set(1.12 * bulk, .8, 1); g.add(b);
    const knot = mk(new THREE.BoxGeometry(.04, .14, .02), std({ color: o.belt }), .12 * bulk, .62, .19); knot.rotation.z = .2; g.add(knot); }
  // шея и голова
  g.add(mk(new THREE.CylinderGeometry(.06, .07, .12, 16), skinM, 0, 1.27, 0));
  const head = new THREE.Group(); head.position.set(0, 1.5, 0); g.add(head);
  const faceTex = canvasTex(1024, 512, (c, w, h) => drawFace(c, w, h, f, {}));
  const headM = std({ map: faceTex, roughness: .9, envMapIntensity: .5 });
  const skull = mk(new THREE.SphereGeometry(.22, 48, 32), headM); skull.scale.set(.96, 1.24, 1.0); head.add(skull);
  const nose = mk(new THREE.SphereGeometry(.042, 16, 12), skinM, 0, -.05, .215); nose.scale.set(.85, 1.15, .9); head.add(nose);
  // уши
  for (const s of [-1, 1]) { const e = mk(new THREE.SphereGeometry(.055, 16, 12), skinM, s * .215, -.01, -.01); e.scale.set(.5, 1, .8); head.add(e); }
  // волосы
  const hairCol = o.hairCol || '#8a8580';
  if (o.hair === 'curly') {
    const hm = std({ color: hairCol, roughness: .95 });
    const geo = new THREE.SphereGeometry(.038, 10, 8);
    const inst = new THREE.InstancedMesh(geo, hm, 420); inst.castShadow = true;
    const d = new THREE.Object3D(); let n = 0;
    for (let i = 0; i < 2000 && n < 420; i++) {
      const th = hash(i * 3.1) * Math.PI * 2, ph = Math.acos(1 - hash(i * 7.7) * 1.7);
      const v = new THREE.Vector3(Math.sin(ph) * Math.sin(th), Math.cos(ph), Math.sin(ph) * Math.cos(th));
      if (v.z > .35 && v.y < .78) continue;       // не закрывать лицо
      if (v.y < -.25) continue;
      if (Math.abs(v.x) > .8 && v.y < .25 && v.z > -.3) continue; // открыть уши/виски
      d.position.set(v.x * .226 * .96, v.y * .226 * 1.24 + .005, v.z * .226 * 1.0);
      const s = .8 + hash(i) * .6; d.scale.set(s, s, s); d.updateMatrix(); inst.setMatrixAt(n, d.matrix); inst.setColorAt(n++, new THREE.Color(hairCol).multiplyScalar(.75 + hash(i + 11) * .4));
    }
    inst.count = n; head.add(inst);
  } else if (o.hair === 'short') {
    const cap = mk(new THREE.SphereGeometry(.232, 40, 24, 0, Math.PI * 2, 0, Math.PI * .45), std({ color: hairCol, roughness: .9 }), 0, .02, -.01);
    cap.scale.set(.98, 1.24, 1.02); cap.rotation.x = -.35; head.add(cap);
  }
  // борода
  const beardMs = [];
  if (o.beard) {
    const bm = std({ color: o.beard.col || '#4a2e1c', roughness: .95 });
    const b = mk(new THREE.SphereGeometry(.17, 24, 16), bm, 0, -.29, .1); b.scale.set(1.18, 1.0, .85); head.add(b); beardMs.push(b);
    if (o.beard.type === 'pointed') { const cn = mk(new THREE.ConeGeometry(.11, .3, 20), bm, 0, -.52, .13); cn.rotation.x = Math.PI + .25; head.add(cn); beardMs.push(cn); }
    if (o.beard.type === 'big') { const b2 = mk(new THREE.SphereGeometry(.16, 20, 14), bm, 0, -.4, .1); b2.scale.set(1.15, 1, .8); head.add(b2); beardMs.push(b2); }
  }
  if (o.hair === 'bun') {
    const hm = std({ color: hairCol, roughness: .85 });
    const cap = mk(new THREE.SphereGeometry(.232, 40, 24, 0, Math.PI * 2, 0, Math.PI * .5), hm, 0, .03, -.01); cap.scale.set(.98, 1.24, 1.02); cap.rotation.x = -.3; head.add(cap);
    const bun = mk(new THREE.SphereGeometry(.09, 20, 14), hm, 0, .12, -.24); head.add(bun);
  }
  // шапки
  if (o.hat === 'fur') {
    const hm = std({ color: o.hatCol || '#121214', roughness: .9 });
    const cp = [[0, 0], [.215, 0], [.22, .12], [.2, .24], [.15, .31], [.07, .34], [0, .345]].map(p => new THREE.Vector2(p[0], p[1]));
    head.add(mk(new THREE.LatheGeometry(cp, 28), hm, 0, .155, -.01));
    const ring = mk(new THREE.TorusGeometry(.235, .075, 12, 32), std({ color: o.furCol || '#2a2420', roughness: 1 }), 0, .19, -.01); ring.rotation.x = Math.PI / 2; ring.scale.z = 1.3; head.add(ring);
  } else if (o.hat === 'skufia') {
    head.add(mk(new THREE.SphereGeometry(.235, 32, 16, 0, Math.PI * 2, 0, Math.PI * .42), std({ color: o.hatCol || '#0d0d10', roughness: .8 }), 0, .06, -.015));
  } else if (o.hat === 'bicorne') {
    const bm = std({ color: o.hatCol || '#111114', roughness: .7 });
    const hb = mk(new THREE.CylinderGeometry(.34, .34, .05, 40, 1, false, 0, Math.PI), bm, 0, .2, 0); hb.rotation.set(Math.PI / 2, 0, Math.PI / 2); hb.scale.set(1, 1, .9); head.add(hb);
    head.add(mk(new THREE.SphereGeometry(.21, 24, 12, 0, Math.PI * 2, 0, Math.PI * .5), bm, 0, .14, 0));
    const ck = mk(new THREE.CircleGeometry(.05, 20), std({ color: '#c8202a' }), .0, .3, .03); head.add(ck);
    const ck2 = mk(new THREE.CircleGeometry(.03, 20), std({ color: '#f4f0e8' }), .0, .3, .032); head.add(ck2);
  } else if (o.hat === 'laurel') {
    for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; if (Math.abs(Math.sin(a)) > .97 && Math.cos(a) > 0) continue;
      const lf = mk(new THREE.SphereGeometry(.035, 8, 6), std({ color: '#c9a032', metalness: .7, roughness: .3 }), Math.sin(a) * .235, .1 + Math.cos(a * 2) * .01, Math.cos(a) * .225); lf.scale.set(.6, .4, 1.3); lf.rotation.y = a; head.add(lf); }
  } else if (o.hat === 'kolpak') {
    const k = mk(new THREE.SphereGeometry(.23, 28, 16, 0, Math.PI * 2, 0, Math.PI * .5), std({ color: o.hatCol || '#6a4a2a', roughness: .95 }), 0, .13, -.01); k.scale.y = 1.25; head.add(k);
    const ring = mk(new THREE.TorusGeometry(.232, .045, 10, 32), std({ color: o.furCol || '#5a3e28', roughness: 1 }), 0, .13, -.01); ring.rotation.x = Math.PI / 2; head.add(ring);
  }
  if (o.hat === 'helmet') { // римский шлем с красным гребнем
    const mm = std({ color: o.hatCol || '#b8a060', metalness: .85, roughness: .3 });
    const dome = mk(new THREE.SphereGeometry(.245, 32, 16, 0, Math.PI * 2, 0, Math.PI * .52), mm, 0, .11, -.01); dome.scale.set(1, 1.2, 1.02); head.add(dome);
    for (const sd of [-1, 1]) { const ch = mk(new THREE.BoxGeometry(.03, .2, .16), mm, sd * .22, -.08, .06); ch.rotation.z = sd * .12; head.add(ch); }
    const brim = mk(new THREE.TorusGeometry(.245, .02, 8, 32), mm, 0, .115, -.01); brim.rotation.x = Math.PI / 2; head.add(brim);
    const crest = mk(new THREE.CylinderGeometry(.2, .2, .07, 24, 1, false, -Math.PI / 2, Math.PI), std({ color: o.crest || '#c4161c', roughness: 1 }), 0, .42, -.02); crest.rotation.z = Math.PI / 2; crest.rotation.y = Math.PI / 2; head.add(crest);
  } else if (o.hat === 'veil') { // покрывало (палла)
    const vm = std({ color: o.hatCol || '#7a5a6a', roughness: .95, side: THREE.DoubleSide });
    const v = mk(new THREE.SphereGeometry(.25, 32, 20, 0, Math.PI * 2, 0, Math.PI * .62), vm, 0, .04, -.02); v.scale.set(1.02, 1.3, 1.06); v.rotation.x = -.45; head.add(v);
  }
  if (o.hat === 'mao') { // мягкая кепка с козырьком
    const hm = std({ color: o.hatCol || '#16161a', roughness: .95 });
    const cp = mk(new THREE.SphereGeometry(.245, 32, 16, 0, Math.PI * 2, 0, Math.PI * .5), hm, 0, .1, -.01); cp.scale.set(1.04, .9, 1.06); head.add(cp);
    const vz = mk(new THREE.CylinderGeometry(.16, .16, .02, 24, 1, false, -Math.PI / 2, Math.PI), hm, 0, .1, .2); vz.scale.set(1, 1, .7); vz.rotation.x = .18; head.add(vz);
  }
  if (o.krama) { // клетчатый шарф-крама на шее
    const kt = canvasTex(128, 128, (c, w, h) => { c.fillStyle = '#b8ae9c'; c.fillRect(0, 0, w, h); c.fillStyle = o.krama; for (let i = 0; i < 8; i += 2) { c.globalAlpha = .75; c.fillRect(i * 16, 0, 9, h); c.fillRect(0, i * 16, w, 9); } }, [6, 1]);
    const kr = mk(new THREE.TorusGeometry(.115, .038, 12, 28), std({ map: kt, roughness: .95 }), 0, 1.24, .01); kr.rotation.x = Math.PI / 2 + .15; kr.scale.set(1.15, 1, 1); g.add(kr);
    const tail = mk(new THREE.BoxGeometry(.09, .3, .03), std({ map: kt, roughness: .95 }), .06, 1.06, .19); tail.rotation.z = .2; g.add(tail);
  }
  if (o.cape) { const cp = mk(new THREE.CylinderGeometry(.3, .4, 1.05, 24, 1, true, Math.PI * .6, Math.PI * .8), std({ color: o.cape, roughness: .9, side: THREE.DoubleSide }), 0, .7, -.02); cp.scale.z = .75; g.add(cp); }
  // руки: плечо -> локоть -> кисть (группы для поз)
  const arms = [];
  for (const s of [-1, 1]) {
    const sh = new THREE.Group(); sh.position.set(s * .27 * bulk, 1.12, 0); g.add(sh);
    sh.add(mk(new THREE.SphereGeometry(.068, 16, 12), shirtM));
    const up = mk(new THREE.CapsuleGeometry(.062, .2, 6, 16), shirtM, 0, -.14, 0); sh.add(up);
    const el = new THREE.Group(); el.position.set(0, -.28, 0); sh.add(el);
    const fore = mk(new THREE.CapsuleGeometry(.055, .18, 6, 16), o.sleeves === 'short' ? skinM : shirtM, 0, -.12, 0); el.add(fore);
    const hand = new THREE.Group(); hand.position.set(0, -.27, 0); el.add(hand);
    const palm = mk(new THREE.SphereGeometry(.058, 16, 12), skinM); palm.scale.set(.85, 1.05, .6); hand.add(palm);
    const thumb = mk(new THREE.CapsuleGeometry(.018, .035, 4, 8), skinM, s * -.045, .01, .025); thumb.rotation.z = s * .7; hand.add(thumb);
    sh.rotation.z = s * .08;
    arms.push({ sh, el, hand });
  }
  // ноги
  const legs = [];
  for (const s of [-1, 1]) {
    const hip = new THREE.Group(); hip.position.set(s * .11, .64, 0); g.add(hip);
    hip.add(mk(new THREE.CapsuleGeometry(.085, .45, 6, 16), pantsM, 0, -.3, 0));
    const shoe = mk(new THREE.SphereGeometry(.09, 16, 12), shoeM, 0, -.6, o.robe ? .12 : .04); shoe.scale.set(.9, .55, 1.5); hip.add(shoe);
    legs.push(hip);
  }
  // таз (связывает ноги и корпус)
  const pelvis = mk(new THREE.SphereGeometry(.21, 24, 16), pantsM, 0, .64, 0); pelvis.scale.set(1.15, .45, .8); g.add(pelvis);
  if (o.scale) g.scale.setScalar(o.scale);
  // чёрный контур (inverted hull), как у cel-shading в референсе
  if (o.outline !== false && !o.silhouette) {
    const om = new THREE.MeshBasicMaterial({ color: '#050505', side: THREE.BackSide });
    const list = []; g.traverse(m => { if (m.isMesh && !m.isInstancedMesh && m.geometry.type !== 'CircleGeometry') list.push(m); });
    const w = o.outlineW || .014;
    for (const m of list) {
      m.geometry.computeBoundingSphere(); const r = m.geometry.boundingSphere.radius || .1;
      const ol = new THREE.Mesh(m.geometry, om); ol.scale.setScalar(1 + w / Math.max(r * Math.min(m.scale.x, m.scale.y, m.scale.z), .03)); ol.position.copy(m.geometry.boundingSphere.center).multiplyScalar(-(ol.scale.x - 1)); ol.raycast = () => {}; m.add(ol);
    }
  }
  // силуэт: всё чёрное, светятся только глаза
  if (o.silhouette) { const blk = std({ color: '#030304', roughness: .6 }); g.traverse(m => { if (m.isMesh) m.material = blk; });
    for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.03, 10, 8), new THREE.MeshStandardMaterial({ color: '#ff2020', emissive: '#ff2020', emissiveIntensity: 4 })); e.position.set(s * .06, .02, .2); e.scale.set(1.4, .6, .5); head.add(e); } }

  const st = { blink: 0, mouth: 0, look: [0, 0] };
  let lastKey = '';
  const api = {
    root: g, head, arms, legs, face: f, torso, look: null, beard: beardMs,
    // обновить лицо: {blink, mouth, look:[x,y], brow, browUp, smile, lidAdd}
    setFace(s) {
      Object.assign(st, s);
      const key = JSON.stringify(st);
      if (key === lastKey) return; lastKey = key;
      const { c } = faceTex.userData; drawFace(c, 1024, 512, f, st); faceTex.needsUpdate = true;
    },
    // стандартная «жизнь»: моргание, дыхание, лёгкие покачивания головы. talk 0..1 — громкость речи
    live(t, talk = 0, seed = 0) {
      // моргание: интервалы 0.6–2.4 с, форма 4 кадра (полу-, закрыт, закрыт, полу-)
      let blink = 0; { let tb = .3 + hash(seed * 3.3) * 1.2, i = 0; while (tb <= t && i < 400) { const d = t - tb; if (d < .14) { const k = d / .14; blink = k < .25 ? .55 : k < .75 ? 1 : .55; break; } tb += .6 + hash(seed * 7.1 + i++) * 1.8; } }
      // глаза двигаются первыми: быстрые саккады к новой точке
      const sc = Math.floor((t + seed * .7) / 1.3), sk = clamp(((t + seed * .7) % 1.3) / .07);
      const lx0 = (hash(sc + seed * 11) - .5) * .7, lx1 = (hash(sc + 1 + seed * 11) - .5) * .7, ly0 = (hash(sc * 3 + seed) - .5) * .3, ly1 = (hash(sc * 3 + 3 + seed) - .5) * .3;
      const L = api.look || [lx0 + (lx1 - lx0) * sk, ly0 + (ly1 - ly0) * sk];
      const mouth = talk > 0 ? clamp(talk * (.45 + .55 * Math.abs(Math.sin(t * 13 + seed)))) : 0;
      api.setFace({ blink, mouth: Math.round(mouth * 8) / 8, look: [Math.round(L[0] * 20) / 20, Math.round(L[1] * 20) / 20] });
      torso.scale.y = 1 + Math.sin(t * 2.2 + seed) * .014;
      head.rotation.z = Math.sin(t * .9 + seed) * .04 + (talk ? Math.sin(t * 5.3) * .03 : 0);
      head.rotation.y = Math.sin(t * .6 + seed * 2) * .08 * api.pose.sway + api.pose.yaw + L[0] * .08;
      head.rotation.x = (talk ? Math.sin(t * 4.1 + seed) * .04 : 0) + api.pose.pitch;
    },
    pose: { yaw: 0, pitch: 0, sway: 1 },
    sit(h = .5) { for (const l of legs) { l.rotation.x = -Math.PI / 2; } g.position.y = h - .64 + .085; },
    // верхом: ноги вниз-вперёд и в стороны
    ride() { legs.forEach((l, i) => { const s = i ? 1 : -1; l.rotation.set(-.55, 0, s * .45); }); },
    // руки вперёд (держит поводья / молот)
    armsFront(a = -1.1, e = -.6) { for (const A of arms) { A.sh.rotation.x = a; A.el.rotation.x = e; } },
  };
  return api;
}
