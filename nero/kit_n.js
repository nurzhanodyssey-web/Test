// Неаполь, 64 г.: греческий театр (полукруглые ряды-кавея, сцена с колоннадой), лира, ворота, солнечные часы, массовка.
import { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog,
  plasterTex, marbleTex, stoneTex, tileTex, column, temple, insula, amphora, brazier } from './kit_c.js';
export { THREE, clamp, lerp, sm, eo, eio, hash, M, E, mesh, ctex, envFor, sky, dayLights, plankTex, softTex, glow, fog,
  plasterTex, marbleTex, stoneTex, tileTex, column, temple, insula, amphora, brazier };

// размеры театра: центр орхестры в (0,0,0), сцена на -Z? нет — сцена в +Z... принято: зрители смотрят на -Z, сцена на z = -STAGE_Z
export const T = { R0: 6, ROWS: 16, RH: .42, RD: .85, STAGE_Z: -3.2, STAGE_H: 1.2 };
export const rowR = i => T.R0 + i * T.RD;          // радиус ряда i
export const rowY = i => (i + 1) * T.RH;            // высота сиденья ряда i
// место в ряду: угол a (0 = по оси, ±1.3 рад к краям)
export const seat = (i, a) => [Math.sin(a) * (rowR(i) + T.RD * .45), rowY(i), Math.cos(a) * (rowR(i) + T.RD * .45)];

const CM = () => M('#ffffff', { map: marbleTex(1, 2, '#b0a490'), roughness: .75 });
/* ---------- кавея: ступенчатые полукольца из туфа/мрамора ---------- */
export function cavea(o = {}) {
  const g = new THREE.Group(), A = o.arc || Math.PI * .86;
  const m1 = M('#ffffff', { map: marbleTex(6, 1, '#b4a690'), roughness: .75 }), m2 = M('#ffffff', { map: marbleTex(6, 1, '#a09078'), roughness: .85 });
  for (let i = 0; i < T.ROWS; i++) {
    const r0 = rowR(i), r1 = r0 + T.RD, y = rowY(i), mm = i % 2 ? m1 : m2;
    const top = mesh(new THREE.RingGeometry(r0, r1, 64, 1, -Math.PI / 2 - A / 2, A), mm, 0, y, 0); top.rotation.x = -Math.PI / 2; g.add(top);
    const rise = mesh(new THREE.CylinderGeometry(r0, r0, T.RH, 64, 1, true, -A / 2, A), M('#8a7c68', { roughness: .9, side: THREE.DoubleSide }), 0, y - T.RH / 2, 0); g.add(rise);
    const lip = mesh(new THREE.TorusGeometry(r0 + .02, .035, 4, 64, A), M('#c4b6a0', { roughness: .8 }), 0, y - .02, 0, false); lip.rotation.x = Math.PI / 2; lip.rotation.z = Math.PI / 2 - A / 2; g.add(lip);
  }
  { const back = mesh(new THREE.CylinderGeometry(rowR(T.ROWS), rowR(T.ROWS), rowY(T.ROWS - 1), 64, 1, true, -A / 2, A), M('#8a7c68', { roughness: .9, side: THREE.DoubleSide }), 0, rowY(T.ROWS - 1) / 2, 0); g.add(back); }
  // лестницы-проходы (радиальные)
  for (const a of [-.9, -.3, .3, .9]) { const L = (T.ROWS) * T.RD; const st = mesh(new THREE.BoxGeometry(.7, .05, L), M('#a89a84', { roughness: .9 }), Math.sin(a) * (T.R0 + L / 2), 0, Math.cos(a) * (T.R0 + L / 2), false); st.rotation.y = a; st.rotation.x = -Math.atan2(T.ROWS * T.RH, L); st.position.y = T.ROWS * T.RH / 2 + .06; g.add(st); }
  // верхняя галерея с колоннами
  const top = rowR(T.ROWS), yT = rowY(T.ROWS - 1);
  for (let k = 0; k <= 18; k++) { const a = -A / 2 + A * k / 18; const c = column(3.2, .22, CM()); c.position.set(Math.sin(a) * (top + .3), yT, Math.cos(a) * (top + .3)); g.add(c); }
  const wall = mesh(new THREE.CylinderGeometry(top + 1, top + 1, 4.2, 64, 1, true, -A / 2, A), M('#ffffff', { map: plasterTex(8, 1, [190, 150, 110]), roughness: .95, side: THREE.DoubleSide }), 0, yT + 2.1, 0, false); g.add(wall);
  // орхестра (полукруглая площадка, мраморный пол)
  const orc = mesh(new THREE.CircleGeometry(T.R0, 48), M('#ffffff', { map: marbleTex(3, 3, '#9c907e'), roughness: .7 }), 0, .01, 0, false); orc.rotation.x = -Math.PI / 2; g.add(orc);
  return g;
}

/* ---------- сцена: помост + скене (стена с двумя ярусами колонн, три двери) ---------- */
export function stage(o = {}) {
  const g = new THREE.Group(), w = o.w || 18, z = T.STAGE_Z, h = T.STAGE_H;
  const wood = M('#ffffff', { map: plankTex(6, 2, [120, 84, 52]), roughness: .7 });
  g.add(mesh(new THREE.BoxGeometry(w, h, 4), wood, 0, h / 2, z - 2));
  g.add(mesh(new THREE.BoxGeometry(w, h, .25), M('#ffffff', { map: marbleTex(6, 1, '#a89c88'), roughness: .7 }), 0, h / 2, z - .02));
  // ступени со сцены в орхестру (по ним спускается император)
  for (let i = 0; i < 4; i++) g.add(mesh(new THREE.BoxGeometry(2.2, h * (4 - i) / 4, .42), M('#ffffff', { map: marbleTex(1, 1, '#ada08c'), roughness: .7 }), 0, h * (4 - i) / 8, z + .2 + i * .42));
  // скене
  const fz = z - 4, fm = M('#ffffff', { map: plasterTex(4, 2, [168, 60, 48]), roughness: .9 });
  g.add(mesh(new THREE.BoxGeometry(w, 10, .8), fm, 0, h + 5, fz - .4));
  for (const dx of [-5, 0, 5]) { const d = mesh(new THREE.BoxGeometry(dx ? 1.6 : 2.2, dx ? 2.8 : 3.4, .1), M('#1a0e08'), dx, h + (dx ? 1.4 : 1.7), fz + .02, false); g.add(d);
    const fr = mesh(new THREE.BoxGeometry((dx ? 1.6 : 2.2) + .4, .3, .3), M('#ffffff', { map: marbleTex(1, 1, '#a89c88'), roughness: .75 }), dx, h + (dx ? 2.95 : 3.55), fz + .1); g.add(fr); }
  for (let k = 0; k < 8; k++) { const x = -w / 2 + 1.2 + k * (w - 2.4) / 7; for (const [y0, ch] of [[h, 4.2], [h + 4.6, 3.6]]) { const c = column(ch, .26, CM()); c.position.set(x, y0, fz + .5); g.add(c); }
    g.add(mesh(new THREE.BoxGeometry(w, .4, 1.2), M('#ffffff', { map: marbleTex(6, 1, '#a89c88'), roughness: .75 }), 0, h + 4.4, fz + .3)); }
  // красные полотнища
  for (const x of [-7.6, 7.6]) { const b = mesh(new THREE.PlaneGeometry(1.4, 5), M('#7a0e12', { roughness: .9, side: THREE.DoubleSide }), x, h + 6.6, fz + 1.05, false); g.add(b); }
  return g;
}

/* ---------- лира (кифара) ---------- */
export function lyre() {
  const g = new THREE.Group(), gm = M('#c9a032', { metalness: .75, roughness: .3 }), wm = M('#7a4a22', { roughness: .5 });
  const box = mesh(new THREE.BoxGeometry(.3, .16, .06), wm, 0, 0, 0); g.add(box);
  for (const s of [-1, 1]) { const arm = new THREE.Mesh(new THREE.TorusGeometry(.2, .022, 8, 20, Math.PI * .55), gm); arm.position.set(s * .02, .08, 0); arm.rotation.z = s > 0 ? -.2 : Math.PI * .45 + .2; arm.castShadow = true; g.add(arm); }
  { const cb = mesh(new THREE.CylinderGeometry(.015, .015, .44, 8), gm, 0, .34, 0); cb.rotation.z = Math.PI / 2; g.add(cb); }
  const sm = new THREE.MeshBasicMaterial({ color: '#f4ecd0' }); for (let i = 0; i < 7; i++) g.add(mesh(new THREE.CylinderGeometry(.003, .003, .3, 4), sm, -.09 + i * .03, .2, .035, false));
  return g;
}

/* ---------- ворота театра (две створки на петлях) ---------- */
export function gates(w = 4, h = 4.6) {
  const g = new THREE.Group(), pm = M('#ffffff', { map: plankTex(1, 3, [92, 62, 38]), roughness: .8 }), im = M('#2a2420', { metalness: .7, roughness: .45 });
  const arch = mesh(new THREE.BoxGeometry(w + 2.4, h + 1.6, 1.4), M('#ffffff', { map: marbleTex(2, 2, '#cfc3ae'), roughness: .7 }), 0, (h + 1.6) / 2, -.75); g.add(arch);
  const hole = mesh(new THREE.BoxGeometry(w, h, .1), M('#050302'), 0, h / 2, .0, false); g.add(hole);
  const leaves = [];
  for (const s of [-1, 1]) { const p = new THREE.Group(); p.position.set(s * w / 2, 0, .12); g.add(p);
    const lf = mesh(new THREE.BoxGeometry(w / 2, h, .16), pm, -s * w / 4, h / 2, 0); p.add(lf);
    for (const y of [.7, h / 2, h - .7]) p.add(mesh(new THREE.BoxGeometry(w / 2 - .1, .14, .2), im, -s * w / 4, y, .02));
    for (let k = 0; k < 6; k++) p.add(mesh(new THREE.SphereGeometry(.05, 8, 6), im, -s * (.3 + k * .3), h / 2, .12, false));
    leaves.push(p); }
  const bar = mesh(new THREE.BoxGeometry(w + .6, .26, .22), M('#4a2e1a', { roughness: .7 }), 0, h / 2 + .3, .42); bar.visible = false; g.add(bar);
  g.userData = { leaves, bar, set(k) { leaves[0].rotation.y = -(1 - k) * 1.35; leaves[1].rotation.y = (1 - k) * 1.35; } };
  g.userData.set(0); return g;
}

/* ---------- солнечные часы (полусфера-скафис со стрелкой-гномоном) ---------- */
export function sundial() {
  const g = new THREE.Group(), m = M('#ffffff', { map: marbleTex(1, 1, '#e4dacb'), roughness: .5 });
  g.add(mesh(new THREE.BoxGeometry(1.2, 1, .9), m, 0, .5, 0));
  const bowl = mesh(new THREE.SphereGeometry(.5, 32, 16, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), M('#d8ccb8', { roughness: .6, side: THREE.DoubleSide }), 0, 1.0, 0); g.add(bowl);
  for (let i = 0; i <= 12; i++) { const a = -Math.PI / 2 + Math.PI * i / 12; const ln = mesh(new THREE.BoxGeometry(.008, .01, .32), M('#3a2a1a'), Math.sin(a) * .25, .82, Math.cos(a) * .08 + .05, false); ln.rotation.y = a; g.add(ln); }
  const gn = mesh(new THREE.CylinderGeometry(.012, .012, .42, 6), M('#2a2420', { metalness: .8 }), 0, 1.05, -.2); gn.rotation.x = .9; g.add(gn);
  // тень гномона — тонкая тёмная полоса, её крутят
  const shd = mesh(new THREE.PlaneGeometry(.025, .4), new THREE.MeshBasicMaterial({ color: '#1a120a', transparent: true, opacity: .75 }), 0, .62, 0, false); const piv = new THREE.Group(); piv.position.set(0, .62, 0); shd.position.set(0, 0, .0); shd.rotation.x = -Math.PI / 2; shd.position.z = .2; piv.add(shd); g.add(piv);
  g.userData.set = h => { piv.rotation.y = lerp(1.2, -1.2, h); };
  return g;
}

/* ---------- дальняя массовка: инстансы «зритель» (туника + голова), для дальних рядов ---------- */
export function audience(slots, o = {}) {
  const n = slots.length, g = new THREE.Group();
  const bodyG = new THREE.CapsuleGeometry(.2, .32, 4, 10), headG = new THREE.SphereGeometry(.15, 12, 10);
  const bm = new THREE.MeshStandardMaterial({ roughness: .9 }), hm = new THREE.MeshStandardMaterial({ roughness: .8 });
  const B = new THREE.InstancedMesh(bodyG, bm, n), Hd = new THREE.InstancedMesh(headG, hm, n), Hr = new THREE.InstancedMesh(new THREE.SphereGeometry(.155, 10, 8, 0, Math.PI * 2, 0, Math.PI * .55), new THREE.MeshStandardMaterial({ roughness: .95 }), n);
  const cols = ['#e8dcc4', '#a85a3a', '#6a7a5a', '#c8a870', '#5a5a7a', '#8a4a5a', '#d8ceb8', '#b89a6a', '#7a1e22'], skins = ['#f0c8a0', '#e0b088', '#c89068', '#f4d0aa'], hairs = ['#3a2414', '#1a120c', '#6a4a2a', '#8a8478', '#c8c4bc'];
  const d = new THREE.Object3D(), c = new THREE.Color();
  slots.forEach((p, i) => { const fy = p[3] || 0;
    d.position.set(p[0], p[1] + .3, p[2]); d.rotation.set(0, fy, 0); d.scale.set(1, 1, .8); d.updateMatrix(); B.setMatrixAt(i, d.matrix); B.setColorAt(i, c.set(cols[(hash(i * 3.1) * cols.length) | 0]));
    d.position.set(p[0], p[1] + .72, p[2]); d.scale.set(1, 1.08, 1); d.updateMatrix(); Hd.setMatrixAt(i, d.matrix); Hd.setColorAt(i, c.set(skins[(hash(i * 1.7) * 4) | 0]));
    d.position.set(p[0], p[1] + .75, p[2]); d.rotation.set(-.25, fy, 0); d.updateMatrix(); Hr.setMatrixAt(i, d.matrix); Hr.setColorAt(i, c.set(hairs[(hash(i * 5.3) * 5) | 0])); });
  for (const m of [B, Hd, Hr]) { m.castShadow = true; m.receiveShadow = true; g.add(m); }
  g.userData = { B, Hd, Hr, slots,
    // все головы поворачиваются к точке (x,z) с задержкой по расстоянию; k 0..1
    turn(k, tx, tz) { slots.forEach((p, i) => { const fy = p[3] || 0, ty = Math.atan2(tx - p[0], tz - p[2]); const kk = clamp(k * 1.6 - hash(i * 9.1) * .6); const yy = fy + (((ty - fy + Math.PI * 3) % (Math.PI * 2)) - Math.PI) * kk;
      d.position.set(p[0], p[1] + .72, p[2]); d.rotation.set(0, yy, 0); d.scale.set(1, 1.08, 1); d.updateMatrix(); Hd.setMatrixAt(i, d.matrix);
      d.position.set(p[0], p[1] + .75, p[2]); d.rotation.set(-.25, yy + Math.PI, 0); d.scale.set(1, 1, 1); d.updateMatrix(); Hr.setMatrixAt(i, d.matrix); }); Hd.instanceMatrix.needsUpdate = Hr.instanceMatrix.needsUpdate = true; },
    sway(t, amp = .02) { slots.forEach((p, i) => { const fy = p[3] || 0; d.position.set(p[0] + Math.sin(t * 1.3 + i) * amp, p[1] + .3, p[2]); d.rotation.set(0, fy, Math.sin(t * 1.1 + i * 2) * amp * 2); d.scale.set(1, 1, .8); d.updateMatrix(); B.setMatrixAt(i, d.matrix); }); B.instanceMatrix.needsUpdate = true; } };
  return g;
}
// все места театра (кроме исключённых), лицом к сцене
export function allSeats(skip = () => false, rows = [0, T.ROWS], step = .62) {
  const out = []; for (let i = rows[0]; i < rows[1]; i++) { const r = rowR(i) + T.RD * .45, A = Math.PI * .8, n = Math.floor(A * r / step);
    for (let k = 0; k < n; k++) { const a = -A / 2 + A * (k + .5) / n + (hash(i * 31 + k) - .5) * .02; if (hash(i * 7 + k * 13) < .06) continue; const p = seat(i, a); if (skip(i, a, p)) continue; out.push([p[0], p[1], p[2], a + Math.PI]); } }
  return out;
}

/* ---------- пыль, сыплющаяся с потолка/колонн при землетрясении ---------- */
export function dust(n = 260, box = [16, 8, 16], col = '#d8c8a8') {
  const pos = new Float32Array(n * 3); for (let i = 0; i < n; i++) { pos[i * 3] = (hash(i) - .5) * box[0]; pos[i * 3 + 1] = hash(i + 1) * box[1]; pos[i * 3 + 2] = (hash(i + 2) - .5) * box[2]; }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const pts = new THREE.Points(geo, new THREE.PointsMaterial({ color: col, size: .06, map: softTex(), transparent: true, opacity: .85, depthWrite: false }));
  pts.userData.u = (t, k = 1) => { const a = geo.attributes.position; for (let i = 0; i < n; i++) { const y0 = hash(i + 1) * box[1]; a.array[i * 3 + 1] = box[1] - ((box[1] - y0 + t * (1.2 + hash(i + 4) * 2.2)) % box[1]); } a.needsUpdate = true; pts.material.opacity = .85 * k; };
  return pts;
}
