// Concept pictures for the next look of the game: await make('lobby') saves build/view/c-lobby.jpg and so on.
let data; const W = 1600, H = 900;
const show = c => { const o = document.getElementById('out'); o.innerHTML = ''; o.append(c); return c; };
const M = (c, r = .85, m = 0, map = null, extra = {}) => keep(['cm', c, r, m, map ? map.uuid : '', JSON.stringify(extra)].join('|'), () => new THREE.MeshStandardMaterial({ color: col(c), roughness: r, metalness: m, map, bumpMap: map, bumpScale: map ? .18 : 0, side: THREE.DoubleSide, ...extra }));
const glowM = (c, k = 1.2) => keep('gl' + c + k, () => { const m = new THREE.MeshBasicMaterial({ color: col(c).multiplyScalar(k), toneMapped: false, fog: false }); m.userData.glow = true; return m; });
const add = (p, geo, m, pos = [0, 0, 0], rot = [0, 0, 0], scale) => { const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.rotation.set(rot[0] * rad, rot[1] * rad, rot[2] * rad); if (scale) o.scale.set(...scale); o.castShadow = o.receiveShadow = m.type !== 'MeshBasicMaterial'; p.add(o); return o; };
const box = (p, z, pos, m, rot, b = .15) => add(p, roundBox(...z, b), m, pos, rot);
const ball = (p, r, pos, m, s = [1, 1, 1]) => add(p, ballGeo, m, pos, [0, 0, 0], s.map(v => v * r * 2));
function limb(p, a, b, r0, r1, m, joint = true) { // a tapered bone from a to b
	const A = new V3(...a), B = new V3(...b), l = A.distanceTo(B), o = add(p, new THREE.CylinderGeometry(r1, r0, l, 16), m, A.clone().lerp(B, .5).toArray());
	o.quaternion.setFromUnitVectors(new V3(0, 1, 0), B.clone().sub(A).normalize()); if (joint) ball(p, r1 * 1.12, b, m); return o;
}
const cable = (p, pts, r, m) => add(p, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(v => new V3(...v))), 28, r, 7), m);
const point = (c, k, pos, d, shadow) => { const l = new THREE.PointLight(col(c), k, d, 1.6); l.position.set(...pos); if (shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.004; } scene.add(l); return l; };
function spot(c, k, from, to, angle, dist = 300) { const l = new THREE.SpotLight(col(c), k, dist, angle * rad, .6, 1.1); l.position.set(...from); l.target.position.set(...to); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -.0006; scene.add(l, l.target); return l; }
const beamMap = texture(canvas(64, 256, (g, w, h) => { const k = g.createLinearGradient(0, 0, 0, h); k.addColorStop(0, 'rgba(255,255,255,.9)'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h); }));
function beam(from, to, r, c, a = .16) { // a visible cone of light
	const A = new V3(...from), B = new V3(...to), l = A.distanceTo(B);
	for (const s of [1, .72, .45]) { const o = new THREE.Mesh(new THREE.CylinderGeometry(.25, r * s, l, 40, 1, true), new THREE.MeshBasicMaterial({ map: beamMap, color: col(c), transparent: true, opacity: a, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false })); o.position.copy(A).lerp(B, .5); o.quaternion.setFromUnitVectors(new V3(0, 1, 0), A.clone().sub(B).normalize()); scene.add(o); }
}
const mist = (n, area, size, c, a) => { for (let i = 0; i < n; i++) scene.add(sprite(dot, new V3(rnd(area[0], area[1]), rnd(area[2], area[3]), rnd(area[4], area[5])), size * rnd(.6, 1.4), c, a * rnd(.5, 1))); };
const motes = (n, area, c = '#ffe6bf', s = .12) => { for (let i = 0; i < n; i++) scene.add(sprite(dot, new V3(rnd(area[0], area[1]), rnd(area[2], area[3]), rnd(area[4], area[5])), s * rnd(.5, 2), c, rnd(.25, .8), true)); };

// ------------------------------------------------------------ the abandoned city
const concrete = texture(canvas(512, 512, (g, w, h) => { const a = noise(512, 5, 6), d = g.createImageData(w, h); for (let i = 0; i < w * h; i++) { const v = 150 + a[i] * 110 + rnd(-9, 9), k = Math.max(0, a[i] - .62) * 260; d.data.set([v - k * .3, v - k * .35, v - k * .55, 255], i * 4); } g.putImageData(d, 0, 0); g.strokeStyle = 'rgba(20,20,20,.55)'; for (let i = 0; i < 9; i++) { let x = rnd(w), y = rnd(h); g.lineWidth = rnd(.7, 2); g.beginPath(); g.moveTo(x, y); for (let j = 0; j < 14; j++) { x += rnd(-26, 26); y += rnd(-8, 26); g.lineTo(x, y); } g.stroke(); } }), true);
const facades = [0, 1, 2].map(k => texture(canvas(512, 1024, (g, w, h) => {
	g.drawImage(concrete.image, 0, 0); g.drawImage(concrete.image, 0, 512); g.fillStyle = ['rgba(70,78,84,.6)', 'rgba(96,82,70,.6)', 'rgba(60,66,66,.65)'][k]; g.fillRect(0, 0, w, h);
	const nx = [6, 5, 8][k], ny = [13, 12, 16][k], a = w / nx, b = h / ny;
	for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
		const X = x * a + a * .18, Y = y * b + b * .2, ww = a * .64, hh = b * .58, t = rnd(); g.fillStyle = '#0a0d10'; g.fillRect(X, Y, ww, hh);
		if (t < .3) { g.fillStyle = 'rgba(130,160,170,.22)'; g.beginPath(); g.moveTo(X, Y); g.lineTo(X + ww * rnd(.3, 1), Y); g.lineTo(X + ww * rnd(.2, .6), Y + hh * rnd(.4, 1)); g.lineTo(X, Y + hh * rnd(.3, .9)); g.fill(); }
		else if (t < .42) { g.fillStyle = '#5a4430'; for (let i = 0; i < 3; i++) { g.save(); g.translate(X + ww / 2, Y + hh * (.2 + i * .3)); g.rotate(rnd(-.12, .12)); g.fillRect(-ww * .56, -hh * .1, ww * 1.12, hh * .2); g.restore(); } }
		g.fillStyle = 'rgba(190,190,180,.25)'; g.fillRect(X - 3, Y + hh, ww + 6, 4);
		if (rnd() < .5) { const l = rnd(20, 90), q = g.createLinearGradient(0, Y + hh, 0, Y + hh + l); q.addColorStop(0, 'rgba(30,18,10,.55)'); q.addColorStop(1, 'rgba(30,18,10,0)'); g.fillStyle = q; g.fillRect(X + rnd(ww), Y + hh, rnd(3, 12), l); }
	}
}), true));
function house(x, z, w, h, d, k, lean = 0) {
	const g = new THREE.Group(), t = facades[k].clone(); t.needsUpdate = true; t.repeat.set(Math.max(1, Math.round(d / 34)), Math.max(1, Math.round(h / 60)));
	add(g, new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ map: t, roughness: .95 }), [0, h / 2, 0]);
	for (let i = 0; i < 7; i++) box(g, [w * rnd(.1, .35), rnd(2, 9), d * rnd(.08, .3)], [rnd(-w, w) * .35, h + 1, rnd(-d, d) * .38], M('#4b4f50', .95, 0, concrete), [rnd(-8, 8), 0, rnd(-9, 9)]);
	for (let i = 0; i < 5; i++) { const s = x < 0 ? 1 : -1, y = rnd(h * .15, h * .8), zz = rnd(-d, d) * .42; box(g, [3, .5, 7], [s * (w / 2 + 1.4), y, zz], M('#3b3f40', .95, 0, concrete), [0, 0, rnd(-7, 4) * s]); for (let j = 0; j < 7; j++) if (rnd() > .25) box(g, [.14, 2.4, .14], [s * (w / 2 + 2.8), y + 1.3, zz - 3 + j], M('#2c221c', .9, .3), [rnd(-10, 10), 0, 0], .03); }
	for (let i = 0; i < 4; i++) { const s = x < 0 ? 1 : -1, y = h * rnd(.3, .9), zz = rnd(-d, d) * .45, l = rnd(8, 24); cable(g, [[s * (w / 2 + .2), y, zz], [s * (w / 2 + 1), y - l * .5, zz + rnd(-1, 1)], [s * (w / 2 + .6), y - l, zz + rnd(-2, 2)]], .22, M('#26351f', 1)); }
	g.position.set(x, 0, z); g.rotation.z = lean * rad; scene.add(g);
}
function rubble(x, z, s, n) { for (let i = 0; i < n; i++) box(scene, [rnd(.4, 2.6) * s, rnd(.3, 1.4) * s, rnd(.4, 2.2) * s], [x + rnd(-3, 3) * s, rnd(0, 1.2) * s, z + rnd(-3, 3) * s], M(pick(['#54575a', '#484846', '#5e564c']), .96, 0, concrete), [rnd(-40, 40), rnd(360), rnd(-40, 40)], .08); }
const grass = (x, z, s, n) => { for (let i = 0; i < n; i++) add(scene, keep('blade', () => new THREE.ConeGeometry(.09, 1.4, 4)), M(pick(['#3a4a28', '#4a5530', '#2f3c24']), 1), [x + rnd(-1, 1) * s, .4, z + rnd(-1, 1) * s], [rnd(-28, 28), 0, rnd(-28, 28)], [1, rnd(.6, 1.6), 1]); };
function wreck(x, z, yaw, c) { const g = new THREE.Group(), b = M(c, .85, .2, grime), k = M('#14171a', .5); box(g, [5.6, 1.7, 12], [0, 1.7, 0], b, [0, 0, 2], .5); box(g, [4.9, 1.7, 6], [0, 3.2, .6], b, [0, 0, 2], .6); box(g, [5, 1.1, 5.2], [0, 3.3, .6], k, [0, 0, 2]); for (const X of [-1, 1]) for (const Z of [-1, 1]) if (X + Z) add(g, roundCylinder(.9, 2.1, .2), k, [X * 2.7, 1, Z * 3.7]); g.position.set(x, -.2, z); g.rotation.y = yaw * rad; scene.add(g); }
function streetLamp(x, z, side, on, c = '#ffb765') { const m = M('#23282b', .6, .5); limb(scene, [x, 0, z], [x, 17, z], .38, .24, m); limb(scene, [x, 17, z], [x + side * 5, 18, z], .22, .18, m); box(scene, [2.4, .5, 1.1], [x + side * 5.6, 17.8, z], m); if (on) { box(scene, [1.8, .12, .8], [x + side * 5.6, 17.45, z], glowM(c, 1.6)); beam([x + side * 5.6, 17.3, z], [x + side * 5.6, 0, z], 8, c, .13); spot(c, 2.6, [x + side * 5.6, 17.2, z], [x + side * 5.6, 0, z], 38, 60); } }
const guy = o => person(data, { hat: null, hair: [40, 36, 36], shirt: [38, 42, 50], pants: [27, 30, 37], skin: [226, 222, 214], glove: [226, 222, 214], boots: [60, 62, 68], ...o });
function street(len = 260, half = 30, seedZ = 0) {
	const sky = add(scene, new THREE.PlaneGeometry(1400, 700), new THREE.MeshBasicMaterial({ color: 0, side: THREE.DoubleSide }), [0, 200, -330]); sky.castShadow = false; // takes the colour of the fog
	const road = concrete.clone(); road.needsUpdate = true; road.repeat.set(5, 34); add(scene, new THREE.PlaneGeometry(half * 2 + 60, len * 2), M('#4a5054', .62, .1, road), [0, 0, -len * .5], [-90, 0, 0]);
	for (const s of [-1, 1]) { const w = concrete.clone(); w.needsUpdate = true; w.repeat.set(1, 30); box(scene, [9, .8, len * 1.6], [s * (half - 4.5), .3, -len * .4], M('#6b6d6a', .95, 0, w), [0, 0, 0], .1); let z = 40 + seedZ; for (let i = 0; i < 7; i++) { const d = rnd(30, 44), h = rnd(62, 130); house(s * (half + 16), z - d / 2, 32, h, d, i % 3 + (s > 0) & 1 ? (i + 1) % 3 : i % 3, rnd(-1.6, 1.6)); z -= d + rnd(1, 6); } }
}
function finish(front, bg, { grade = '10,16,20', dark = .7, grain = 9, ui } = {}) {
	return canvas(W, H, g => {
		bg(g); g.drawImage(front, 0, 0); vignette(g, W, H, dark, grade);
		const d = g.getImageData(0, 0, W, H), p = d.data; for (let i = 0; i < p.length; i += 4) { const n = (Math.random() - .5) * grain; p[i] += n; p[i + 1] += n; p[i + 2] += n; } g.putImageData(d, 0, 0); if (ui) ui(g);
	});
}
function vignette(g, w, h, a, c) { const k = g.createRadialGradient(w / 2, h * .48, h * .38, w / 2, h / 2, Math.hypot(w, h) * .56); k.addColorStop(0, `rgba(${c},0)`); k.addColorStop(1, `rgba(${c},${a})`); g.fillStyle = k; g.fillRect(0, 0, w, h); }
const flat = (...c) => g => { const k = g.createLinearGradient(0, 0, 0, H); c.forEach((v, i) => k.addColorStop(c.length < 2 ? 0 : i / (c.length - 1), v)); g.fillStyle = k; g.fillRect(0, 0, W, H); };

// ------------------------------------------------------------ interface
function text(g, s, x, y, size, c = '#f1eee6', { w = 700, align = 'left', space = 0, font = 'Montserrat', a = 1 } = {}) { g.save(); g.globalAlpha = a; g.font = `${w} ${size}px ${font}`; g.textAlign = align; g.textBaseline = 'middle'; if ('letterSpacing' in g) g.letterSpacing = space + 'px'; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 8; g.fillStyle = c; g.fillText(s, x, y); g.restore(); }
function pill(g, x, y, w, h, r = 12, fill = 'rgba(12,14,15,.62)', line = 'rgba(240,235,220,.16)') { g.save(); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); g.fillStyle = fill; g.fill(); if (line) { g.strokeStyle = line; g.lineWidth = 1.5; g.stroke(); } g.restore(); }
function round(g, x, y, r, label, sub, c = '#f1eee6', fill = 'rgba(12,14,15,.55)') { g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = fill; g.fill(); g.strokeStyle = c; g.globalAlpha = .75; g.lineWidth = 2.5; g.stroke(); g.restore(); text(g, label, x, y + (sub ? -7 : 0), r * .34, c, { w: 900, align: 'center', space: 1 }); if (sub) text(g, sub, x, y + r * .34, r * .22, c, { w: 700, align: 'center', a: .65 }); }

const AMBER = '#ffb45c', BONE = '#d9d2c1';
// ------------------------------------------------------------ TITAN: our robot, about 46 high, looks along +Z
function titan(o = {}) {
	const g = new THREE.Group(), old = o.dirty, eye = glowM(o.eye || AMBER, o.sleep ? .03 : 1.7);
	const plate = old ? M('#8d8678', .97, .05, grime) : M('#c9c4b6', .42, .35), dark = old ? M('#5a5348', .97, .1, grime) : M('#24292d', .45, .6), bone = old ? M('#6e685c', .95, .1, grime) : M('#4a5157', .4, .75), warn = old ? M('#7d6438', .95, 0, grime) : M('#c98a2b', .45, .3);
	// spine, ribs with the core behind them
	limb(g, [0, 20, -1], [0, 36, -2], 1.7, 1.5, dark); for (let i = 0; i < 6; i++) add(g, roundCylinder(1.2, 4.4 - i * .1, .2), bone, [0, 21 + i * 2.2, -1.2], [0, 0, 90]);
	ball(g, 2.5, [0, 31, 1.4], glowM(o.eye || AMBER, o.sleep ? .03 : 1.1));
	for (const s of [-1, 1]) for (let i = 0; i < 5; i++) { const y = 26.4 + i * 2.1, r = 4.2 + i * .75; cable(g, [[s * .8, y + 1.2, -2.6], [s * r, y + 1, -.6], [s * r * .92, y, 3], [s * 1.5, y - .9, 5]], .58 - i * .02, bone); }
	// the broken chest armour
	for (const s of [-1, 1]) { box(g, [6.2, 5.2, 5], [s * 5, 36.4, 1.2], plate, [-12, s * 14, s * -9], .5); box(g, [4.8, 3, .8], [s * 4.4, 36.3, 4.3], dark, [-14, s * 14, s * -9], .2); box(g, [4.6, 1, .5], [s * 5.4, 33.8, 4.2], warn, [-10, s * 14, s * -12], .1); }
	// pelvis and legs
	box(g, [7.4, 3.4, 4.6], [0, 19.4, -.6], dark, [0, 0, 0], .6); box(g, [3.4, 4.4, 1.4], [0, 18.4, 2.2], plate, [-8, 0, 0], .4);
	for (const s of [-1, 1]) {
		const hip = [s * 3.8, 19, -.4], knee = [s * 5, 10.4, 2], foot = [s * 5.2, 1.6, -.6]; ball(g, 1.9, hip, bone); limb(g, hip, knee, 1.5, 1.2, dark); limb(g, knee, foot, 1.3, .9, dark);
		box(g, [3.8, 6.4, 3.4], [s * 4.6, 15, 1], plate, [-14, 0, s * 6], .5); box(g, [2.8, 2.6, 1.4], [s * 5.1, 10.4, 3.7], warn, [-6, 0, 0], .4); box(g, [3.6, 6, 3], [s * 5.2, 5.6, .9], plate, [15, 0, 0], .5); limb(g, [s * 6.6, 9, .4], [s * 6.4, 3, -1.6], .3, .3, bone);
		box(g, [4, 1.7, 6], [s * 5.4, .85, .9], dark, [0, s * 7, 0], .5); for (const t of [-1, 0, 1]) box(g, [1.1, 1.2, 2.6], [s * 5.7 + t * 1.3, .6, 4.6], bone, [0, s * 7 + t * 9, 0], .25);
	}
	// arms: long, one hand has claws, the other is a cutter
	for (const s of [-1, 1]) {
		const sh = [s * 9.6, 36.6, -.4], el = o.guard ? [s * 13.4, 28, 4] : [s * 12.8, 26, -1.6], ha = o.guard ? [s * 9, 30.5, 13] : [s * 13.6, 14.6, 3.4]; ball(g, 2.5, sh, bone); limb(g, sh, el, 1.4, 1.2, dark); limb(g, el, ha, 1.3, 1, dark);
		box(g, [6.2, 4.4, 6.4], [s * 10.6, 38.6, -.4], plate, [0, 0, s * -20], .8); box(g, [5, 1.4, 5], [s * 11.6, 36, -.4], warn, [0, 0, s * -24], .3); for (let i = 0; i < 3; i++) add(g, new THREE.ConeGeometry(.6, 3.4, 6), bone, [s * (9.2 + i * 1.4), 42 - i * .7, -1.6], [-18, 0, s * -(10 + i * 8)]);
		const mid = new V3(...el).lerp(new V3(...ha), .5), c = new THREE.Group(); c.position.copy(mid); c.quaternion.setFromUnitVectors(new V3(0, -1, 0), new V3(...ha).sub(new V3(...el)).normalize()); g.add(c); box(c, [4.4, 8.4, 4.2], [0, 0, 0], plate, [0, 0, 0], .8); box(c, [4.8, 1, 4.6], [0, -3, 0], warn, [0, 0, 0], .2);
		const h = new THREE.Group(); h.position.set(...ha); h.quaternion.copy(c.quaternion); g.add(h); box(h, [3.4, 3, 2.6], [0, -1.2, 0], dark, [0, 0, 0], .5);
		for (let i = 0; i < 4; i++) { const x = -1.3 + i * .87; limb(h, [x, -2.4, .3], [x * 1.35, -5, 1.4], .45, .38, bone); limb(h, [x * 1.35, -5, 1.4], [x * 1.1, -7.6, .6], .38, .08, bone, false); } limb(h, [-s * 1.6, -1, .6], [-s * 2.9, -3.6, 1.8], .5, .3, bone);
	}
	// head: a skull of steel, one lens, a jaw with teeth
	const n = new THREE.Group(); n.position.set(0, 39.6, 3.4); n.rotation.x = (o.sleep ? 24 : 6) * rad; g.add(n); limb(g, [0, 36, -1.6], [0, 40, 2], 1.6, 1.4, dark);
	ball(n, 3.1, [0, 2.6, -.4], plate, [1, 1.02, 1.12]); box(n, [5.6, 1.5, 3], [0, 3.4, 1.9], plate, [16, 0, 0], .5); // brow
	for (const s of [-1, 1]) { box(n, [1.5, 3.4, 2.4], [s * 2.3, .6, 1.9], plate, [-6, s * 16, s * 10], .4); box(n, [.7, 4, 1], [s * 2.6, -1.4, 1.2], bone, [-14, 0, s * 6], .2); limb(n, [s * 3, 3, -.6], [s * 4.4, 7.6, -2.8], .42, .1, bone, false); }
	add(n, roundCylinder(1.4, 3.1, .2), dark, [0, 1.75, 2.3], [0, 90, 0]); add(n, roundCylinder(.5, 1.9, .1), eye, [0, 1.75, 3], [0, 90, 0]); add(n, new THREE.TorusGeometry(1.35, .2, 10, 36), warn, [0, 1.75, 3.05]);
	box(n, [3.4, .9, 1.6], [0, -.6, 2.3], dark, [0, 0, 0], .2); box(n, [4, 1.5, 3], [0, -3.3, 1.7], plate, [12, 0, 0], .4);
	for (let i = 0; i < 6; i++) { const x = -1.5 + i * .6; add(n, new THREE.ConeGeometry(.24, 1, 5), bone, [x, -1.35, 2.9], [180, 0, 0]); add(n, new THREE.ConeGeometry(.24, 1, 5), bone, [x + .1, -2.2, 3], [8, 0, 0]); }
	for (const s of [-1, 1]) cable(g, [[s * 1.6, 41, 0], [s * 3.4, 39, -2.4], [s * 2.6, 35, -3.4]], .3, dark);
	for (const s of [-1, 1]) for (let i = 0; i < 2; i++) limb(g, [s * (3 + i * 2), 38, -4], [s * (3.6 + i * 2.4), 46 - i * 2, -6.4], .8, .7, dark);
	if (old) for (let i = 0; i < 26; i++) { const s = rnd() < .5 ? -1 : 1, x = s * rnd(1, 12), y = rnd(24, 40); cable(g, [[x, y, 4], [x + rnd(-1, 1), y - 2.5, 4.8], [x + rnd(-1, 1), y - rnd(4, 9), 4.2]], rnd(.1, .22), M(pick(['#3a4a28', '#4d5a30', '#2f3c24']), 1)); }
	return g;
}

// ------------------------------------------------------------ the monsters, about 44 high, look along +Z
const claws = (g, at, dir, k, m, n = 4) => { for (let i = 0; i < n; i++) { const a = (i / (n - 1) - .5) * 1.1, p = [at[0] + a * 2.6 * k, at[1] + dir[1] * 3.4 * k, at[2] + dir[2] * 3.4 * k + .4], q = [at[0] + a * 4 * k, at[1] + dir[1] * 8 * k, at[2] + dir[2] * 8 * k]; limb(g, at, p, .42 * k, .32 * k, m); limb(g, p, q, .32 * k, .03, m, false); } };
function rags(g, cx, y, r, len, n, m, zz = 0) { for (let i = 0; i < n; i++) { const a = i / n * 6.283 + rnd(.2), x = cx + Math.cos(a) * r, z = zz + Math.sin(a) * r * .8, l = len * rnd(.55, 1.1), s = new THREE.Shape(); const w = r * rnd(.32, .5); s.moveTo(-w, 0); s.lineTo(w, 0); s.lineTo(w * 1.15, -l * .7); s.lineTo(w * rnd(.2, .8), -l * .82); s.lineTo(w * rnd(-.2, .3), -l); s.lineTo(-w * .5, -l * .78); s.lineTo(-w * 1.1, -l * .9); const o = add(g, new THREE.ShapeGeometry(s), m, [x, y, z]); o.rotation.set(0, Math.PI / 2 - a, 0); o.rotateX(-.2 - rnd(.12)); } }
function janitor(o = {}) { // a huge worker with a smooth white mask; he scrubs people away
	const g = new THREE.Group(), coat = M('#2b302c', .75, .1, grime), apron = M('#4a4436', .55, .05, grime), skin = M('#6a645a', .9, 0, concrete), rub = M('#15181a', .4), mask = M('#e6e0d2', .35), hole = M('#020202', 1);
	for (const s of [-1, 1]) { limb(g, [s * 3, 17, 0], [s * 4, 8.4, 1.6], 2.3, 1.8, coat); limb(g, [s * 4, 8.4, 1.6], [s * 4.2, 1.5, -.6], 2, 1.7, rub); box(g, [3.8, 2, 6.4], [s * 4.4, 1, 1], rub, [0, s * 9, 0], .8); }
	ball(g, 5.6, [0, 19, 0], coat, [1, 1.1, .85]); ball(g, 7.2, [0, 28.6, -1.6], coat, [1.08, 1, .85]); ball(g, 5.4, [0, 33.6, -4], coat, [1.4, .8, .9]);
	const ap = add(g, new THREE.CylinderGeometry(5.9, 8, 23, 28, 1, true, -.85, 1.7), apron, [0, 20.4, -.2]); box(g, [11, .7, .5], [0, 24.6, 5.7], rub, [0, 0, 0], .1); for (const s of [-1, 1]) cable(g, [[s * 3.6, 31.6, 4.6], [s * 3.6, 35.6, 1], [s * 2.4, 36, -4]], .4, rub);
	box(g, [4.6, 3.6, .5], [0, 19.4, 7.4], rub, [6, 0, 0], .2); for (const [x, h] of [[-1.4, 3], [-.3, 4], [.9, 3.4]]) limb(g, [x, 20, 7.7], [x + .2, 20 + h, 7.6], .22, .3, M('#7a7468', .5, .5, grime)); // pocket with tools
	const n = new THREE.Group(); n.position.set(0, 33.2, 4.4); n.rotation.set(8 * rad, 0, (o.tilt === undefined ? 11 : o.tilt) * rad); g.add(n); ball(n, 3.5, [0, .4, -.6], rub, [1, 1.1, 1]); ball(n, 3.2, [0, .2, .5], mask, [.94, 1.24, .82]);
	for (const s of [-1, 1]) { ball(n, .78, [s * 1.25, .9, 2.72], hole, [1, 1.35, .5]); ball(n, .15, [s * 1.25, .8, 3.2], glowM('#fff1cf', 2)); for (let i = 0; i < 2; i++) cable(n, [[s * (1 + i * .5), -.2, 2.95], [s * (1.05 + i * .5), -1.5, 2.8], [s * (.9 + i * .5), -2.6 - i * .5, 2.3]], .07, hole); }
	const grin = new THREE.CatmullRomCurve3([[-1.7, -1.3, 2.4], [-.9, -2, 2.62], [0, -2.2, 2.68], [.9, -2, 2.62], [1.7, -1.3, 2.4]].map(v => new V3(...v))); add(n, new THREE.TubeGeometry(grin, 24, .2, 8), hole); for (let i = 1; i < 10; i++) { const p = grin.getPoint(i / 10); box(n, [.09, .8, .14], [p.x, p.y, p.z + .06], hole, [0, 0, 0], .02); }
	add(n, new THREE.CylinderGeometry(3.4, 3.7, 1.5, 30), coat, [0, 3.4, -.3], [-7, 0, 0]); add(n, new THREE.CylinderGeometry(3.2, 3.2, .25, 30, 1, false, -1.4, 2.8), rub, [0, 2.8, 1.3], [8, 0, 0]);
	const L = [[-9, 32.6, -2.6], [-13, 21, .4], [-12.6, 8.6, 4.6]], R = o.reach ? [[9, 32.6, -2.6], [14, 29, 8], [10, 32, 20]] : [[9, 32.6, -2.6], [14.4, 23.4, 1], [13, 15.6, 8]];
	for (const A of [L, R]) { ball(g, 3.1, A[0], coat); limb(g, A[0], A[1], 2.5, 1.7, coat); limb(g, A[1], A[2], 1.8, 1.4, rub); ball(g, 1.9, A[2], rub); }
	claws(g, L[2], [0, -1, .15], .95, rub); if (o.reach) claws(g, R[2], [0, -.35, .9], 1.1, rub); else { limb(g, [12, 40, 5.6], [14.4, 3.4, 11], .5, .5, M('#5b4a35', .9, 0, concrete)); box(g, [7, 1.4, 2.4], [14.5, 3.4, 11.2], rub, [0, 8, 0], .3); for (let i = 0; i < 46; i++) { const x = 14.5 + rnd(-3.4, 3.4), z = 11.2 + rnd(-1, 1); cable(g, [[x, 3, z], [x + rnd(-1, 1), 1.2, z + rnd(.4, 2)], [x + rnd(-3, 3), .15, z + rnd(1, 5)]], rnd(.12, .26), M(pick(['#1c1f22', '#302a28', '#5b1f1a']), .6)); } claws(g, R[2], [0, -.35, .5], .5, rub); }
	return g;
}
function lamplighter() { // very thin; a street lantern with an eye inside instead of a head
	const g = new THREE.Group(), k = M('#17191c', .8, .1, grime), iron = M('#2a2623', .55, .6), cloth = M('#1d2022', .95, 0, grime);
	for (const s of [-1, 1]) { limb(g, [s * 1.6, 21, 0], [s * 3, 11, 2.4], .95, .6, k); limb(g, [s * 3, 11, 2.4], [s * 2.6, .8, -.6], .6, .4, k); claws(g, [s * 2.6, 1.2, -.4], [0, -.05, .7], .55, k, 3); }
	limb(g, [0, 20, 0], [0, 33, -1.6], 1.7, 2.3, k); for (let i = 0; i < 6; i++) add(g, new THREE.TorusGeometry(2.1 + i * .16, .18, 6, 24, 3.6), iron, [0, 23 + i * 1.7, -.6], [90, 0, -15]); box(g, [10, 1.4, 2.4], [0, 33.4, -1.6], k, [0, 0, 0], .6); rags(g, 0, 33.6, 3.6, 23, 15, cloth, -1.4);
	limb(g, [0, 33, -1.6], [0, 38, 1.4], .8, .55, k); const h = new THREE.Group(); h.position.set(0, 41, 2.6); h.rotation.set(9 * rad, 0, -9 * rad); g.add(h);
	add(h, new THREE.CylinderGeometry(2.7, 1.7, 5.4, 6, 1, true), M('#ffcf8a', .2, 0, null, { transparent: true, opacity: .22 })); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 + Math.PI / 6 * 0; limb(h, [Math.sin(a) * 1.7, -2.7, Math.cos(a) * 1.7], [Math.sin(a) * 2.7, 2.7, Math.cos(a) * 2.7], .17, .17, iron); } add(h, new THREE.ConeGeometry(3.7, 2.6, 6), iron, [0, 4, 0]); add(h, new THREE.CylinderGeometry(2, 1.3, .9, 6), iron, [0, -3, 0]); limb(h, [0, 5, 0], [0, 6.8, 0], .25, .1, iron);
	ball(h, 1.35, [0, 0, .4], glowM('#ffc46b', 1.7)); ball(h, .52, [0, 0, 1.6], M('#050302', 1), [.55, 1.7, .5]);
	for (const [a, b, c, d] of [[[-5, 33.2, -1.6], [-10.4, 25, 1], [-9.4, 9, 6], [0, -1, .3]], [[5, 33.2, -1.6], [11.6, 30, 3], [10.4, 40, 9], [0, 1, .25]]]) { limb(g, a, b, .85, .58, k); limb(g, b, c, .58, .4, k); claws(g, c, d, 1.05, k, 5); }
	return g;
}
function mother() { // a porcelain face on a spider made of rebar and pipes
	const g = new THREE.Group(), rust = M('#5e3622', .85, .3, grime), dark = M('#1b1614', .6, .4), por = M('#eee8dc', .22), hole = M('#030202', 1);
	ball(g, 5.4, [0, 21, -7], rust, [1, .85, 1.5]); for (let i = 0; i < 7; i++) add(g, new THREE.TorusGeometry(4.8 - Math.abs(i - 3) * .45, .4, 8, 28), dark, [0, 21, -13 + i * 2], [0, 0, 0]);
	limb(g, [0, 22, -2], [0, 31, 2], 2, 1.3, dark); for (let i = 0; i < 5; i++) add(g, new THREE.TorusGeometry(2.4 - i * .2, .3, 8, 20), rust, [0, 24 + i * 1.5, -.8 + i * .65], [70, 0, 0]);
	for (const s of [-1, 1]) for (let i = 0; i < 4; i++) { const z = 1 - i * 4, a = [s * 3.4, 21, z], kn = [s * (13 + (i % 2) * 2.4), 32 - i * 1.6, z + (i - 1.2) * -4.4], f = [s * (18 + (i % 2) * 4), 0, z + (i - 1.2) * -7.5]; limb(g, a, kn, .95, .7, rust); limb(g, kn, f, .75, .06, dark, false); ball(g, 1.1, kn, dark); }
	const h = new THREE.Group(); h.position.set(0, 34.4, 4.2); h.rotation.set(4 * rad, 0, -15 * rad); g.add(h); ball(h, 3.9, [0, .4, -.8], dark, [1, 1.08, 1]); ball(h, 3.7, [0, 0, .2], por, [.92, 1.2, .82]);
	for (const s of [-1, 1]) { ball(h, .95, [s * 1.35, .7, 2.72], hole, [1, 1.05, .4]); ball(h, .22, [s * 1.35, .6, 3.2], glowM('#ff3b26', 2)); ball(h, .7, [s * 1.9, -1.1, 2.36], M('#a8473d', .5), [1, .8, .22]); } ball(h, .8, [0, -2.3, 2.42], hole, [.8, 1.35, .5]); for (let i = 0; i < 5; i++) add(h, new THREE.ConeGeometry(.1, .6, 5), por, [-.42 + i * .21, -1.6, 2.9], [180, 0, 0]);
	cable(h, [[.6, 4.2, 1.6], [1, 2.6, 2.85], [.5, 1.6, 3.1], [1.6, -.4, 2.95], [2.2, -2, 2.2]], .06, hole); cable(h, [[1, 2.6, 2.85], [2.2, 2.4, 2.3], [2.9, 1.4, 1.6]], .05, hole);
	for (let i = 0; i < 60; i++) { const a = rnd(-1.9, 1.9), l = rnd(9, 20), x = Math.sin(a) * 3.5, z = -1 - Math.cos(a) * 2; cable(h, [[x * .5, 4.4, z * .3], [x * 1.12, 2, z], [x * 1.3 + rnd(-1, 1), -l * .5, z - rnd(1)], [x * 1.5 + rnd(-2, 2), -l, z - rnd(2)]], rnd(.1, .24), dark); }
	for (const s of [-1, 1]) { limb(g, [s * 1.6, 30, 1.6], [s * 6, 26, 6], .55, .4, dark); limb(g, [s * 6, 26, 6], [s * 3.4, 28.6, 12], .4, .3, dark); claws(g, [s * 3.4, 28.6, 12], [0, .3, .8], .5, por, 5); }
	return g;
}
const night = (sky = '#5d7480', p = .5) => { scene.environment = reflections(sky, '#39464c', '#0c0f10', [[-60, 70, 60, 50, 1.6], [90, 40, -40, 40, 1.1]]); scene.add(new THREE.HemisphereLight(col(sky), col('#1a1714'), p)); };

// ------------------------------------------------------------ the pictures
const portrait = (make, rim, name, line, z = 74, y = 23) => () => { // a monster on the dark street
	reset(); const f = '#1b2428'; scene.fog = new THREE.FogExp2(col(f), .0085); night('#54707e', .42); street(230, 32);
	const m = make(); scene.add(m); wreck(-23, 20, 24, '#5a4a40'); rubble(24, 15, 1.4, 22); rubble(-22, -8, 1.2, 14); grass(18, 24, 5, 40); grass(-15, 28, 5, 40);
	spot('#ffe2b8', 2.1, [-26, 36, 62], [0, 22, 0], 30, 190); spot(rim, 5, [30, 58, -44], [0, 24, 0], 34, 190); spot('#7fb4cc', 2.4, [-40, 46, -30], [0, 26, 0], 34, 170);
	mist(16, [-40, 40, 0, 26, -70, -14], 46, '#5f7a84', .16); mist(9, [-34, 34, 0, 3, -6, 26], 22, '#7d8f94', .1); scene.add(guy({ at: [-2.5, 0, 33], yaw: 0, pose: { head: [16, 0, 0], armL: [-14, 0, -8], armR: [-8, 0, 8] } }));
	aim([-5, 7, z], [1, y, 0], 44, 0); const front = shoot(W, H, { glow: .9, exposure: 1.55 });
	return finish(front, flat('#223037', '#2c3a40', '#141a1c'), { ui: g => { text(g, name, 70, H - 104, 58, BONE, { w: 900, space: 4 }); text(g, line, 73, H - 54, 22, BONE, { w: 700, a: .7, space: 1 }); } });
};
const pictures = {
	janitor: portrait(janitor, '#ffb070', 'THE JANITOR', 'He scrubs away everything that moves'),
	lamplighter: portrait(lamplighter, '#7fd0ff', 'THE LAMPLIGHTER', 'Where his light falls, you are seen'),
	mother: portrait(mother, '#ff6a4a', 'RUST MOTHER', 'She collects broken things', 78, 20),
	titan() {
		reset(); scene.fog = new THREE.FogExp2(col('#2b2f2c'), .0075); night('#7d8c88', .55); street(230, 38);
		const a = titan({ dirty: true, sleep: true }), b = titan({}); a.position.set(-20, 0, 0); a.rotation.y = 14 * rad; b.position.set(20, 0, 0); b.rotation.y = -14 * rad; scene.add(a, b);
		spot('#ffe6c4', 2.3, [-30, 60, 70], [0, 24, 0], 34, 200); spot(AMBER, 3.4, [46, 60, -40], [12, 26, 0], 34, 190); spot('#9cc4cc', 2.4, [-48, 56, -34], [-12, 26, 0], 34, 190); point(AMBER, 2, [15, 41, 11], 26); mist(16, [-50, 50, 0, 30, -80, -14], 46, '#7d8880', .15); rubble(0, 14, 1.2, 18); grass(-20, 18, 7, 70); grass(3, 20, 6, 40); motes(70, [-30, 30, 2, 44, 6, 40]);
		scene.add(guy({ at: [0, 0, 31], pose: { head: [18, 0, 0] } }));
		aim([0, 8, 90], [0, 24.4, 0], 41); const front = shoot(W, H, { glow: .8, exposure: 1.75 });
		return finish(front, flat('#3a413e', '#3b413c', '#171917'), { ui: g => { text(g, 'BEFORE', W * .27, H - 60, 30, BONE, { w: 900, align: 'center', space: 6, a: .8 }); text(g, 'AFTER', W * .73, H - 60, 30, AMBER, { w: 900, align: 'center', space: 6 }); } });
	},
	lobby() {
		reset(); scene.fog = new THREE.FogExp2(col('#59625f'), .0092); night('#a9b4ae', .75); street(260, 40, 20);
		const paint = M('#8f8a7c', .95, 0, concrete), edge = M('#a9783a', .85, .1, grime), slab = M('#55595a', .9, .05, concrete);
		const pad = (x, z, s, lit) => { box(scene, [s + 1.4, .5, s + 1.4], [x, .1, z], M('#3d4142', .95, 0, concrete), [0, 0, 0], .1); box(scene, [s, .5, s], [x, .24, z], slab, [0, 0, 0], .08); for (const X of [-1, 1]) for (const Z of [-1, 1]) { box(scene, [2.6, .1, .34], [x + X * (s / 2 - 1.5), .54, z + Z * (s / 2 - .4)], lit ? glowM(AMBER, .9) : edge, [0, 0, 0], .03); box(scene, [.34, .1, 2.6], [x + X * (s / 2 - .4), .54, z + Z * (s / 2 - 1.5)], lit ? glowM(AMBER, .9) : edge, [0, 0, 0], .03); } if (lit) point(AMBER, .7, [x, 3, z], 16); };
		for (const [z, l] of [[-4, 1], [-23, 0], [-42, 0]]) for (const s of [-1, 1]) pad(s * 14, z, 12, l && s > 0);
		const back = titan({ dirty: true, sleep: true }); back.position.set(0, -1, -92); back.scale.setScalar(1.55); scene.add(back); mist(12, [-30, 30, 0, 40, -80, -70], 44, '#7a8480', .16);
		streetLamp(24.5, -12, -1, true); streetLamp(-24.5, -34, 1, false); streetLamp(24.5, -56, -1, true); wreck(-29, 2, 70, '#6a5a4a'); wreck(26, -66, -30, '#4d5a5c'); rubble(-26, -18, 1, 16); rubble(28, 6, 1, 14); for (const [x, z] of [[-22, 6], [-7, 14], [21, 8], [-22, -30], [22, -36], [4, -30], [-4, -12]]) grass(x, z, 2.4, 34);
		scene.add(guy({ at: [0, 0, 15], pose: { armL: [-8, 0, -5], armR: [6, 0, 5] } }), guy({ at: [14, .5, -4], yaw: 40, hat: null, hair: [80, 50, 30], shirt: [120, 60, 40], pants: [40, 44, 54] }));
		const sun = new THREE.DirectionalLight(col('#e8dcc4'), .9); sun.position.set(-60, 90, 30); Object.assign(sun.shadow.camera, { left: -70, right: 70, top: 90, bottom: -90, far: 300 }); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.normalBias = .2; scene.add(sun); motes(60, [-20, 20, 1, 16, -30, 20]);
		aim([0, 10.5, 33], [0, 8.4, -20], 56); const front = shoot(W, H, { glow: .7, exposure: 1.1 });
		const tag = screen(new V3(14, 9, -4)), t2 = screen(new V3(-14, 5, -4));
		return finish(front, flat('#7f8a86', '#76807b', '#4a504d'), { dark: .5, ui: g => {
			pill(g, 40, 34, 250, 58, 14); text(g, '4', 70, 64, 28, AMBER, { w: 900, align: 'center' }); text(g, 'SoulDante0', 100, 56, 19, BONE); g.fillStyle = 'rgba(255,255,255,.16)'; g.fillRect(100, 74, 168, 4); g.fillStyle = AMBER; g.fillRect(100, 74, 118, 4);
			pill(g, W - 172, 34, 132, 46, 14); text(g, '⚙', W - 146, 57, 24, AMBER, { align: 'center' }); text(g, '12', W - 60, 57, 24, BONE, { w: 900, align: 'right' });
			const q = g.createLinearGradient(0, 0, 330, 0); q.addColorStop(0, 'rgba(6,8,8,.62)'); q.addColorStop(1, 'rgba(6,8,8,0)'); g.fillStyle = q; g.fillRect(0, 128, 330, 270);
			['Workshop', 'Store', 'Gifts', 'Settings'].forEach((s, i) => { const y = 164 + i * 62; text(g, s.toUpperCase(), 62, y, 24, i ? BONE : AMBER, { w: 700, space: 3 }); g.fillStyle = i ? 'rgba(240,235,220,.18)' : AMBER; g.fillRect(40, y - 14, 3, 28); if (i === 0) text(g, '2', 268, y, 17, AMBER, { w: 900 }); });
			text(g, '1 / 4', tag[0] * W, tag[1] * H - 24, 34, AMBER, { w: 900, align: 'center' }); text(g, 'NORMAL · 12 s', tag[0] * W, tag[1] * H + 10, 17, BONE, { align: 'center', space: 2 }); text(g, 'STEP IN', t2[0] * W, t2[1] * H, 18, BONE, { align: 'center', space: 3, a: .7 });
		} });
	},
	clean() { // thick dust in square plates, one plate after another
		reset(); scene.fog = new THREE.FogExp2(col('#3a423f'), .006); night('#a7b6b4', .7); const T = 5.2, X0 = -26, Y0 = -5.2, nx = 10, ny = 6;
		const steel = M('#c4c0b2', .26, .45), seam2 = M('#22272a', .5, .5); box(scene, [T * nx + 60, T * ny + 60, 2], [0, 12, -1.6], seam2, [0, 0, 0], .1);
		const done = (i, j) => (j === 1 && i >= 2 && i <= 4) || (j === 2 && i >= 1 && i <= 5) || (j === 3 && i >= 2 && i <= 3) || (j === 0 && i >= 3 && i <= 4); const cur = [5, 1];
		for (let i = -1; i <= nx; i++) for (let j = -1; j <= ny; j++) { const p = [X0 + (i + .5) * T, Y0 + (j + .5) * T, -.35]; box(scene, [T - .16, T - .16, .7], p, (i * 7 + j * 3) % 11 === 0 ? M('#b57b28', .32, .35) : steel, [0, 0, 0], .14); for (const a of [-1, 1]) for (const b of [-1, 1]) add(scene, roundCylinder(.2, .34, .06), seam2, [p[0] + a * (T / 2 - .5), p[1] + b * (T / 2 - .5), .06], [0, 90, 0]); }
		const n1 = noise(256, 6, 6), at = (x, y) => n1[((Math.floor(y * 9) % 256 + 256) % 256) * 256 + ((Math.floor(x * 9) % 256 + 256) % 256)], cx = X0 + (cur[0] + .5) * T, cy = Y0 + (cur[1] + .5) * T;
		const swept = (x, y) => { const u = (x - cx) / T + .5, v = (y - cy) / T + .5; if (u < .04 || u > .96 || v < .04 || v > .96) return false; const q = at(x * 2.3, y * 2.3) * .16; return (v > .62 - q && u < .97 - q) || (v > .34 && u < .62 + q) || (v > .18 && u < .3 + q); };
		const gx = 520, gy = 300, wd = T * (nx + 2), hg = T * (ny + 2), geo = new THREE.PlaneGeometry(wd, hg, gx, gy), p = geo.attributes.position, c = new Float32Array(p.count * 3), mx = X0 + T * nx / 2, my = Y0 + T * ny / 2; const uv = geo.attributes.uv;
		for (let k = 0; k < p.count; k++) { const x = p.getX(k) + mx, y = p.getY(k) + my, i = Math.floor((x - X0) / T), j = Math.floor((y - Y0) / T), off = done(i, j) || (i === cur[0] && j === cur[1] && swept(x, y)), h = .75 + at(x, y) * .75 + at(x * 4, y * 4) * .22; p.setXYZ(k, x, y, off ? -.6 : h); const s = .72 + at(x * 1.7 + 9, y * 1.7) * .6, moss = Math.max(0, at(x * .6 + 40, y * .6) - .55) * 3; c.set([(.40 - moss * .2) * s, (.34 - moss * .05) * s, (.25 - moss * .14) * s], k * 3); uv.setXY(k, x / 14, y / 14); }
		geo.setAttribute('color', new THREE.BufferAttribute(c, 3)); geo.computeVertexNormals(); const dust = add(scene, geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, map: wall, bumpMap: grime, bumpScale: .1, side: THREE.DoubleSide }));
		const lift = platform(15, 7); lift.position.set(cx - 1.5, cy - 5.4, 5.6); for (const o of [...lift.children]) if (o.position.y > .2 && o.position.z > 2) lift.remove(o); lift.traverse(o => { if (o.material) o.material = o.material.color.r > .5 ? M('#a9772c', .7, .3, grime) : M('#2c3134', .7, .4, grime); }); scene.add(lift);
		const man = guy({ at: [cx - 2.4, cy - 5.4, 4.6], yaw: -14, pose: { head: [14, -6, 0], armR: [132, -16, 0], armL: [-6, 0, -8], legL: [8, 0, 0], legR: [-8, 0, 0] } }); scene.add(man);
		const br = new THREE.Group(); br.position.set(cx + .4, cy + .15, 1.1); br.rotation.set(0, 0, -20 * rad); scene.add(br); box(br, [2.9, .55, 1.1], [0, 0, .7], M('#a5783f', .6), [0, 0, 0], .15); for (let i = 0; i < 15; i++) for (let j = 0; j < 5; j++) limb(br, [-1.3 + i * .185, -.2 + j * .1, .35], [-1.34 + i * .19, -.24 + j * .11, -.65], .05, .06, M(pick(['#e4dcc4', '#d8ceb0']), .9), false); limb(scene, [cx + .4, cy + .2, 1.9], [cx - .5, cy - 1.9, 3.4], .2, .2, M('#a5783f', .6));
		for (let i = 0; i < 90; i++) { const a = rnd(6.28), r = rnd(.4, 4); ball(scene, rnd(.05, .22), [cx + 1 + Math.cos(a) * r, cy + Math.sin(a) * r - .8, rnd(.8, 3.6)], M(pick(['#6b5c44', '#5a4d39', '#7a6a50']), 1)); } mist(10, [cx - 2, cx + 3, cy - 3, cy + 1, 1, 3], 4.4, '#b7a688', .26);
		for (const [x, y, k] of [[cx - 9, cy + 6.4, 3], [cx - 14, cy + 1.4, 2.2], [cx - 5.4, cy + 4, 2.6], [cx - 10, cy - 4, 1.7]]) scene.add(sprite(star, new V3(x, y, 1), k, '#fff3d8', .95, true));
		const d = new THREE.DirectionalLight(col('#ffe9c8'), 1.7); d.position.set(-42, 46, 34); Object.assign(d.shadow.camera, { left: -45, right: 45, top: 45, bottom: -45, far: 180 }); d.castShadow = true; d.shadow.mapSize.set(4096, 4096); d.shadow.bias = -.0006; d.shadow.normalBias = .04; scene.add(d); motes(60, [-16, 14, -4, 20, 3, 14]);
		aim([cx + 4.6, cy + 2.6, 24], [cx - 2.6, cy + 1.2, 0], 50); const front = shoot(W, H, { glow: .5, exposure: 1.02 }), here = screen(new V3(cx + 3.4, cy + 2.4, 1));
		return finish(front, flat('#3a423f'), { dark: .55, grain: 7, ui: g => {
			text(g, 'LEFT ARM', W / 2, 42, 18, BONE, { align: 'center', space: 5, a: .8 }); text(g, '38%', W / 2, 84, 52, BONE, { w: 900, align: 'center' }); g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(W / 2 - 150, 118, 300, 4); g.fillStyle = AMBER; g.fillRect(W / 2 - 150, 118, 114, 4);
			const k = here[0] * W, y = here[1] * H; g.save(); g.lineWidth = 8; g.strokeStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.arc(k, y, 34, 0, 7); g.stroke(); g.strokeStyle = AMBER; g.lineCap = 'round'; g.beginPath(); g.arc(k, y, 34, -1.57, 2.5); g.stroke(); g.restore(); text(g, '64%', k, y, 19, BONE, { w: 900, align: 'center' });
			pill(g, 44, H - 300, 58, 220, 16); g.fillStyle = 'rgba(190,160,112,.95)'; g.fillRect(54, H - 90 - 142, 38, 142); text(g, 'DUST', 73, H - 56, 16, BONE, { align: 'center', space: 2, a: .8 }); text(g, '71/100', 73, H - 322, 17, BONE, { align: 'center', w: 900 }); pill(g, 44, 34, 158, 48, 14); text(g, '$ 1,240', 123, 59, 24, BONE, { w: 900, align: 'center' });
			round(g, W - 150, H - 150, 78, 'SWEEP', 'hold and move', AMBER); 
		} });
	},
	cockpit() { // inside the head of our giant
		reset(); scene.fog = new THREE.FogExp2(col('#1e272b'), .0075); night('#587280', .45); street(240, 34, 10);
		const m = janitor({ reach: true, tilt: 13 }); m.position.set(3, 0, -14); scene.add(m); spot('#fff0d2', 3.4, [-9, 34, 34], [2, 27, -12], 26, 170); spot('#ff9a5c', 4.5, [36, 56, -60], [2, 26, -12], 32, 170); spot('#7fc0dc', 3, [-40, 50, -50], [0, 28, -12], 32, 170); mist(12, [-40, 40, 0, 30, -90, -34], 46, '#64808a', .16); rubble(-20, -10, 2, 26); for (let i = 0; i < 46; i++) scene.add(sprite(star, new V3(rnd(-3, 15), rnd(24, 38), rnd(4, 14)), rnd(.4, 1.6), pick(['#ffcf8a', '#ff9340']), rnd(.4, 1), true));
		const eye = [0, 34, 32], plate = M('#c9c4b6', .42, .35), dark = M('#24292d', .45, .6), warn = M('#c98a2b', .45, .3), bone = M('#4a5157', .4, .75);
		for (const s of [-1, 1]) { const f = [s * 9.4 + (s > 0 ? -1 : 0), s < 0 ? 31 : 28.6, s < 0 ? 12 : 17]; limb(scene, [s * 15, 24, 27], f, 1.7, 1.4, dark); const c = new THREE.Group(); c.position.copy(new V3(...f).lerp(new V3(s * 15, 24, 27), .42)); c.quaternion.setFromUnitVectors(new V3(0, 1, 0), new V3(...f).sub(new V3(s * 15, 24, 27)).normalize()); scene.add(c); box(c, [4.2, 7, 4.2], [0, 0, 0], plate, [0, 0, 0], .8); box(c, [4.6, 1, 4.6], [0, 2.6, 0], warn, [0, 0, 0], .2); box(scene, [4.4, 4, 3.4], f, dark, [0, s * 12, 0], .7); for (let i = 0; i < 4; i++) box(scene, [.95, 1.7, 2.2], [f[0] - 1.6 + i * 1.06, f[1] + .7, f[2] - 1.9], bone, [8, 0, 0], .35); }
		const room = new THREE.Group(); room.position.set(...eye); scene.add(room); const wallM = M('#1a1d1f', .7, .4, grime), trim = M('#7b5a28', .6, .4, grime);
		for (const s of [-1, 1]) { box(room, [.5, 5, .6], [s * 3.15, .2, -3.4], wallM, [0, 0, s * 16], .1); box(room, [2.6, 6, 3], [s * 4.9, 0, -2.6], wallM, [0, s * 18, s * 8], .2); box(room, [.16, 3.2, .16], [s * 2.8, .3, -3.2], trim, [0, 0, s * 16], .04); }
		box(room, [9, .8, 1], [0, 2.35, -3.4], wallM, [14, 0, 0], .15); box(room, [9, 1.6, 2.4], [0, -2.35, -2.9], wallM, [-22, 0, 0], .2); box(room, [3, .9, .14], [0, -1.62, -3.15], M('#090b0c', .2, .2), [-34, 0, 0], .05); for (const s of [-1, 1]) cable(room, [[s * 2.4, 2.4, -2.6], [s * 1.6, 1.8, -3], [s * .5, 2.3, -3.1]], .05, wallM);
		for (const s of [-1, 1]) { limb(room, [s * 1.15, -2.2, -2.4], [s * .98, -1.15, -2.5], .08, .07, trim); ball(room, .16, [s * .98, -1.08, -2.5], warn); limb(room, [s * 1.9, -2, -.9], [s * 1.06, -1.16, -2.34], .3, .26, M('#1a1c20', .9), false); box(room, [.42, .4, .46], [s * 1, -1.06, -2.42], M('#eaeaea', .6), [0, s * 14, 0], .12); }
		point('#ffd9a4', 1.5, [0, 32.4, 31.2], 7); for (const s of [-1, 1]) point('#ffdcae', 1.5, [s * 6, 38, 24], 26); aim([0, 34, 32], [.4, 32, 0], 66); const front = shoot(W, H, { glow: .8, exposure: 1.6 });
		return finish(front, flat('#26343a', '#2d3a3f', '#151b1d'), { dark: .5, ui: g => {
			g.strokeStyle = 'rgba(220,240,240,.3)'; g.lineWidth = 1.6; for (const [a, l] of [[2.6, 190], [2.1, 110], [3.3, 130], [1.4, 90], [4, 80]]) { g.beginPath(); let x = W * .8, y = H * .2; g.moveTo(x, y); for (let i = 0; i < 5; i++) { x += Math.cos(a + rnd(-.4, .4)) * l / 5; y += Math.sin(a + rnd(-.4, .4)) * l / 5; g.lineTo(x, y); } g.stroke(); }
			text(g, 'THE JANITOR', W / 2, 40, 20, BONE, { w: 900, align: 'center', space: 5 }); g.fillStyle = 'rgba(0,0,0,.5)'; g.fillRect(W / 2 - 230, 62, 460, 8); g.fillStyle = '#c8412e'; g.fillRect(W / 2 - 230, 62, 296, 8); text(g, 'TITAN 82%', W / 2, H - 62, 22, AMBER, { w: 900, align: 'center', space: 3 });
			round(g, W - 140, H - 150, 76, 'PUNCH', null, AMBER); round(g, W - 292, H - 104, 52, 'BLOCK'); round(g, W - 262, H - 232, 52, 'LASER', '6 s'); g.save(); g.globalAlpha = .5; round(g, 150, H - 150, 84, ''); g.restore(); g.beginPath(); g.arc(166, H - 166, 34, 0, 7); g.fillStyle = 'rgba(240,235,220,.4)'; g.fill();
		} });
	},
	loading() { // the face under dust; the progress wipes it clean
		reset(); night('#6f7a78', .16); const t = .46, X = -9 + 18 * t, pl = s => [new THREE.Plane(new V3(s, 0, 0), -s * X)]; renderer.localClippingEnabled = true;
		const a = titan({ dirty: true, sleep: false }), b = titan({}); a.traverse(o => { if (o.material) { o.material = o.material.clone(); o.material.clippingPlanes = pl(1); if (o.material.type === 'MeshBasicMaterial') { o.material.color = col('#0a0705'); o.material.userData = {}; } } }); b.traverse(o => { if (o.material) { const u = o.material.userData; o.material = o.material.clone(); o.material.userData = u; o.material.clippingPlanes = pl(-1); } }); scene.add(a, b);
		spot('#ffe2b8', 2.4, [-24, 58, 34], [0, 41, 4], 26, 120); spot('#8fb4bc', 2.6, [30, 58, -14], [0, 42, 2], 30, 120); point(AMBER, 1.6, [0, 41, 12], 16); const foamP = []; for (let y = 33; y < 48; y += .3) foamP.push(new V3(X + Math.sin(y * 2) * .15, y, 7.2 + Math.cos(y) * .3)); motes(120, [-15, 15, 32, 50, 4, 20], '#ffe0b0', .09); mist(5, [X, X + 7, 34, 48, 7, 10], 5, '#a89878', .1);
		aim([0, 40, 27], [0, 39.2, 2], 36); const front = shoot(W, H, { glow: .8, exposure: 1.15 });
		return finish(front, flat('#0b0d0e', '#121516', '#060707'), { dark: .92, grade: '3,4,4', ui: g => { const x0 = W * .3, w = W * .4, q = g.createLinearGradient(0, H * .62, 0, H); q.addColorStop(0, 'rgba(4,5,5,0)'); q.addColorStop(.45, 'rgba(4,5,5,.9)'); q.addColorStop(1, 'rgba(4,5,5,1)'); g.fillStyle = q; g.fillRect(0, H * .62, W, H * .38); g.fillStyle = 'rgba(240,235,220,.16)'; g.fillRect(x0, H - 92, w, 3); g.fillStyle = AMBER; g.fillRect(x0, H - 92, w * t, 3); text(g, 'CLEAN THE GIANT', W / 2, H - 142, 34, BONE, { w: 900, align: 'center', space: 12 }); text(g, 'NORMAL', x0, H - 62, 16, BONE, { space: 3, a: .6 }); text(g, '46%', x0 + w, H - 62, 16, AMBER, { align: 'right', w: 900 }); } });
	},
	loading2() { // he stands under the last lamp
		reset(); scene.fog = new THREE.FogExp2(col('#10171a'), .012); night('#3d525c', .22); street(230, 30); const m = janitor(); m.scale.setScalar(.62); m.position.set(0, 0, -34); scene.add(m); streetLamp(15, -26, -1, true, '#ffc27a'); beam([0, 62, -46], [0, 0, -40], 26, '#b8d4dc', .1); spot('#cfe4ea', 5, [0, 60, -64], [0, 14, -34], 30, 120); mist(16, [-26, 26, 0, 20, -70, -44], 34, '#6b858e', .2); mist(8, [-20, 20, 0, 2, -20, 10], 18, '#56686e', .12);
		scene.add(guy({ at: [0, 0, 6], })); aim([0, 4.6, 27], [0, 9.5, -30], 44); const front = shoot(W, H, { glow: .8, exposure: 1.2 });
		return finish(front, flat('#141d21', '#1d282d', '#0a0d0e'), { dark: .9, grade: '3,5,6', ui: g => { text(g, 'DON\'T STOP RUNNING', 80, H - 118, 34, BONE, { w: 900, space: 6 }); g.fillStyle = 'rgba(240,235,220,.16)'; g.fillRect(82, H - 76, 460, 3); g.fillStyle = AMBER; g.fillRect(82, H - 76, 230, 3); } });
	}
};
async function make(name) {
	if (!data) data = await (await fetch('/promo.json')).json();
	await Promise.all(['900 60px Montserrat', '700 60px Montserrat'].map(f => document.fonts.load(f, 'CLEAN').catch(() => 0)));
	const t = performance.now(), c = show(pictures[name]()); return await save(c, 'c-' + name + '.jpg', 'image/jpeg', .9) + ` in ${((performance.now() - t) / 1000).toFixed(1)} s`;
}
