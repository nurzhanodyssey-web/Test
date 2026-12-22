// Draws the film that tools/view/film.luau wrote down (film.json, film-frames.txt), picture by picture,
// with the photo studio of studio.js. In the browser console of http://localhost:8123/film.html:
//   await still([12, 130, 400], 'sheet')     a few pictures on one page, build/view/sheet.jpg
//   shootAll(1, 840)                         every picture as build/view/f0001.jpg ... (watch `state`)
//   await film('trailer.mp4')                sound + pictures -> build/view/trailer.mp4 (mp4.js)
const $ = s => document.querySelector(s);
let set, lines, data, drawGui, sign, now = 0, frame = {};
const state = { done: 0, text: '' };
const parts = new Map(), bursts = [], signs = [];
const giantTone = new Map(), hunterIds = new Set(), dirtIds = new Set();
const CUTS = [0, 3, 8.4, 10.6, 13, 15.4, 17.6, 18.7, 21.3, 22.9, 24.1, 25.4, 28];
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, t) => a + (b - a) * t;
const hash = (i, k) => { const x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); };

// ---------------------------------------------------------------- materials that studio.js does not have
// every copy of an instanced thing gets its own transparency
const fading = m => { m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aAlpha; varying float vAlpha;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvAlpha = aAlpha;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vAlpha;').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.a *= vAlpha;'); }; return m; };
// the texture keeps its size on big and small blocks
const evenly = m => { m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <uv_vertex>', '#ifdef USE_UV\n#ifdef USE_INSTANCING\nvec3 sz = vec3(length(instanceMatrix[0].xyz), length(instanceMatrix[1].xyz), length(instanceMatrix[2].xyz)); vec2 uk = abs(normal.x) > .5 ? sz.zy : (abs(normal.y) > .5 ? sz.xz : sz.xy);\nvUv = uv * uk / 30. + instanceMatrix[3].xz * .0371;\n#else\nvUv = uv;\n#endif\n#endif'); }; return m; };
const stone = texture(canvas(512, 512, (g, w, h) => { // concrete, asphalt: clouds, grains, stains, cracks
	const a = noise(512, 3, 7), b = noise(512, 11, 4), d = g.createImageData(w, h);
	for (let i = 0; i < w * h; i++) { const v = 255 * clamp(.74 + (a[i] - .5) * .75 + (b[i] - .5) * .3 + rnd(-.05, .05)); d.data.set([v, v * .985, v * .96, 255], i * 4); }
	g.putImageData(d, 0, 0); g.strokeStyle = 'rgba(40,34,30,.35)';
	for (let i = 0; i < 9; i++) { let x = rnd(w), y = rnd(h), t = rnd(6.28); g.lineWidth = rnd(.6, 1.6); g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 14; k++) { t += rnd(-.7, .7); x += Math.cos(t) * 11; y += Math.sin(t) * 11; g.lineTo(x, y); } g.stroke(); }
}), true);
const puff = texture(canvas(128, 128, g => { for (let i = 0; i < 46; i++) { const a = rnd(6.28), r = Math.sqrt(rnd()) * 36, s = rnd(12, 26), x = 64 + Math.cos(a) * r, y = 64 + Math.sin(a) * r, k = g.createRadialGradient(x, y, 0, x, y, s); k.addColorStop(0, `rgba(255,255,255,${rnd(.1, .24)})`); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, 128, 128); } }));
const flame = texture(canvas(128, 128, g => { g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 34; i++) { const a = rnd(6.28), r = Math.sqrt(rnd()) * 34, s = rnd(9, 24), x = 64 + Math.cos(a) * r, y = 64 + Math.sin(a) * r, k = g.createRadialGradient(x, y, 0, x, y, s); k.addColorStop(0, `rgba(255,255,255,${rnd(.14, .4)})`); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, 128, 128); } }));
const shock = texture(canvas(256, 256, g => { const k = g.createRadialGradient(128, 128, 60, 128, 128, 126); k.addColorStop(0, 'rgba(255,255,255,0)'); k.addColorStop(.7, 'rgba(255,255,255,.25)'); k.addColorStop(.9, 'rgba(255,255,255,.9)'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, 256, 256); }));
const PICTURES = { sparkles_main: star, smoke_main: puff, fire_main: flame, explosion01_core_main: flame, explosion01_shockwave_main: shock, whiteCircle: dot, glow: dot };

// ---------------------------------------------------------------- the set
const unit = roundBox(1, 1, 1, .055), tube = new THREE.CylinderGeometry(.5, .5, 1, 32).rotateZ(Math.PI / 2);
const lump = (() => { // a cushion of dirt: a soft block with an uneven surface
	const g = roundBox(1, 1, 1, .3).clone(), p = g.attributes.position;
	for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 1 + .09 * Math.sin(y * 11 + 1) * Math.cos(z * 9) + .06 * Math.sin(z * 17 + y * 6); p.setXYZ(i, x * k, y * k, z * k); }
	g.computeVertexNormals(); return g;
})();
const SHAPE = [unit, ballGeo, tube, wedgeGeo, wedgeGeo];
const LOOKS = { Neon: 'n', ForceField: 'f', Glass: 'g', Metal: 'm', DiamondPlate: 'm', SmoothPlastic: 's', Plastic: 's' };
const looks = {
	n: o => new THREE.MeshBasicMaterial({ ...o, toneMapped: false }),
	f: o => new THREE.MeshBasicMaterial({ ...o, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, fog: false }),
	g: o => new THREE.MeshStandardMaterial({ ...o, roughness: .12, metalness: .35, envMapIntensity: .8 }),
	m: o => new THREE.MeshStandardMaterial({ ...o, roughness: .5, metalness: .3, map: stone, envMapIntensity: .7 }),
	s: o => new THREE.MeshStandardMaterial({ ...o, roughness: .45, metalness: 0, envMapIntensity: .6 }),
	r: o => new THREE.MeshStandardMaterial({ ...o, roughness: .95, metalness: 0, map: stone, envMapIntensity: .35 }),
};
const lookOf = mat => LOOKS[set.materials[mat]] || 'r';
const place4 = (f, z) => new THREE.Matrix4().set(f[3] * z[0], f[4] * z[1], f[5] * z[2], f[0], f[6] * z[0], f[7] * z[1], f[8] * z[2], f[1], f[9] * z[0], f[10] * z[1], f[11] * z[2], f[2], 0, 0, 0, 1);

function buildCity() {
	const groups = new Map(), box = new THREE.BoxGeometry(1, 1, 1);
	for (const p of set.parts) { const k = [p[0], lookOf(p[1]), Math.round(p[5] * 20) / 20].join('|'); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(p); }
	for (const [k, list] of groups) {
		const [s, look, t] = k.split('|'), clear = +t > 0;
		const m = evenly(looks[look]({ transparent: clear, opacity: 1 - t, depthWrite: !clear })); if (look === 'n') { m.onBeforeCompile = () => {}; m.userData.glow = true; }
		const o = new THREE.InstancedMesh(+s === 0 ? box : SHAPE[s], m, list.length);
		// everything grows by a hair, each part differently: no two faces lie in exactly the same place
		list.forEach((p, i) => { const grow = hash(i, list.length) * .035; o.setMatrixAt(i, place4(p.slice(9), p.slice(6, 9).map(v => v + grow))); o.setColorAt(i, col(p.slice(2, 5)).multiplyScalar(look === 'n' ? 1.2 : 1.08)); });
		o.castShadow = o.receiveShadow = !clear && look !== 'n'; o.frustumCulled = false; scene.add(o);
	}
}
function buildSky() {
	const c = canvas(2048, 1024, (g, w, h) => {
		const k = g.createLinearGradient(0, 0, 0, h); [[0, '#3f7ec4'], [.26, '#79aede'], [.42, '#c3d8e6'], [.495, '#f0e0c6'], [.53, '#' + set.mood.haze], [1, '#' + set.mood.haze]].forEach(([a, b]) => k.addColorStop(a, b)); g.fillStyle = k; g.fillRect(0, 0, w, h);
		const n = noise(512, 5, 6), d = canvas(512, 512, q => { const i = q.createImageData(512, 512); for (let j = 0; j < n.length; j++) i.data.set([255, 250, 240, 255 * clamp((n[j] - .52) * 4.6)], j * 4); q.putImageData(i, 0, 0); });
		g.save(); g.beginPath(); g.rect(0, h * .1, w, h * .4); g.clip(); for (let x = 0; x < w; x += 683) g.drawImage(d, x, h * .08, 684, h * .44); g.restore();
		const f = g.createLinearGradient(0, h * .36, 0, h * .5); f.addColorStop(0, 'rgba(240,224,198,0)'); f.addColorStop(1, 'rgba(240,224,198,.95)'); g.fillStyle = f; g.fillRect(0, h * .36, w, h * .14);
	});
	const o = new THREE.Mesh(new THREE.SphereGeometry(1500, 48, 32), new THREE.MeshBasicMaterial({ map: texture(c), side: THREE.BackSide, fog: false, toneMapped: false, depthWrite: false })); o.renderOrder = -10; o.userData.sky = true; scene.add(o); return o;
}

// ---------------------------------------------------------------- what moves
class Pool { // many small things of one shape and one look
	constructor(shape, look, clear, geo) { this.geo = geo || SHAPE[shape]; this.look = look; this.clear = clear; this.list = []; this.max = 0; }
	grow(n) {
		if (this.o) { scene.remove(this.o); this.o.geometry.dispose(); }
		this.max = Math.max(32, Math.ceil(n * 1.4)); const g = this.geo.clone(); let m = this.m;
		if (!m) { m = this.m = looks[this.look]({ transparent: this.clear, depthWrite: !this.clear }); if (this.clear) fading(m); else if (this.look === 'r' || this.look === 'm') evenly(m); if (this.look === 'n' || this.look === 'f') m.userData.glow = true; }
		this.alpha = new THREE.InstancedBufferAttribute(new Float32Array(this.max), 1); g.setAttribute('aAlpha', this.alpha);
		const o = this.o = new THREE.InstancedMesh(g, m, this.max); o.setColorAt(0, new THREE.Color(1, 1, 1)); o.frustumCulled = false; o.castShadow = o.receiveShadow = !this.clear && this.look !== 'n'; scene.add(o);
	}
	flush() {
		const n = this.list.length; if (n > this.max) this.grow(n); if (!this.o) return;
		this.list.forEach((p, i) => { this.o.setMatrixAt(i, place4(p.f, p.z)); this.o.setColorAt(i, col(p.c).multiplyScalar(this.look === 'n' ? 1.25 : 1.08)); this.alpha.array[i] = this.look === 'f' ? (1 - p.a) * .3 : 1 - p.a; });
		this.o.count = n; this.o.visible = n > 0; this.o.instanceMatrix.needsUpdate = this.o.instanceColor.needsUpdate = this.alpha.needsUpdate = true; this.list = [];
	}
}
const pools = new Map(), dirtPool = new Pool(0, 'r', false, lump);
const robots = new THREE.Group();
function dress(p, id) { // the look of one part of a robot
	const name = set.materials[p.mat], tone = set.tones[giantTone.get(id)];
	let look = 'clean', shine = 1;
	if (name === 'Neon') look = 'neon';
	else if (tone) { const d = tone.dusty, c = tone.clean, v = [0, 1, 2].map(i => c[i] - d[i]), l = v[0] * v[0] + v[1] * v[1] + v[2] * v[2]; const k = l ? [0, 1, 2].reduce((s, i) => s + (p.c[i] - d[i]) * v[i], 0) / l : 1; if (k < .3) look = 'dirty'; if (giantTone.get(id) === 'cloth' && look === 'clean') look = 'cloth'; }
	if (p.look !== look) {
		p.look = look; const old = p.o.material;
		p.o.material = look === 'neon' ? new THREE.MeshBasicMaterial({ toneMapped: false }) : look === 'dirty' ? new THREE.MeshStandardMaterial({ map: grime, bumpMap: grime, bumpScale: .22, roughness: .95, metalness: .05, envMapIntensity: .35 }) : look === 'cloth' ? new THREE.MeshStandardMaterial({ roughness: .8, envMapIntensity: .5 }) : new THREE.MeshPhysicalMaterial({ metalness: p.c[0] > 200 && p.c[2] < 110 ? .7 : .25, roughness: .26, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: 1.1 });
		p.o.material.polygonOffset = true; p.o.material.polygonOffsetFactor = id % 5 * .4; p.o.material.polygonOffsetUnits = id % 5 * 6; // faces that lie in each other do not flicker
		if (look === 'neon') p.o.material.userData.glow = true; if (old) old.dispose();
		p.o.castShadow = p.o.receiveShadow = look !== 'neon';
	}
	p.o.material.color.copy(col(p.c)).multiplyScalar(look === 'neon' ? 1.15 : look === 'dirty' ? 1.3 : 1);
	const clear = p.a > .01; if (p.o.material.transparent !== clear) { p.o.material.transparent = clear; p.o.material.depthWrite = !clear; p.o.material.needsUpdate = true; } p.o.material.opacity = 1 - p.a; p.o.visible = p.a < .98;
}
function part(r) {
	const id = r[0], p = { s: r[1], mat: r[2], c: r.slice(3, 6), a: r[6], z: r.slice(7, 10), f: r.slice(10, 22) }; parts.set(id, p);
	if (giantTone.has(id) && giantTone.get(id) !== '' || hunterIds.has(id)) {
		const b = Math.min(.45, Math.min(...p.z) * .16);
		p.o = new THREE.Mesh(p.s === 1 ? ballGeo : p.s === 2 ? roundCylinder(p.z[0], Math.min(p.z[1], p.z[2]), b) : p.s === 3 ? wedgeGeo : roundBox(...p.z, b), null);
		p.scale = p.s === 1 || p.s === 3 ? p.z : [1, 1, 1]; p.o.matrixAutoUpdate = false; p.o.matrix.copy(place4(p.f, p.scale)); p.o.frustumCulled = false; robots.add(p.o); dress(p, id);
	}
}
function apply(f) {
	for (const r of f.add || []) part(r);
	for (const r of f.paint || []) { const p = parts.get(r[0]); p.a = r[1]; if (r.length > 2) { p.c = r.slice(2, 5); p.mat = r[5]; } if (p.o) dress(p, r[0]); }
	for (const r of f.size || []) parts.get(r[0]).z = r.slice(1);
	for (const r of f.move || []) { const p = parts.get(r[0]); p.f = r.slice(1); if (p.o) p.o.matrix.copy(place4(p.f, p.scale)); }
	for (const id of f.gone || []) { const p = parts.get(id); if (p.o) robots.remove(p.o); parts.delete(id); }
	for (const [i, on] of f.signs || []) signs[i].visible = !!on;
	for (const e of f.emit || []) bursts.push({ t: f.n / set.fps, kind: set.kinds[e[0]], name: e[0], count: e[1], f: e.slice(2), id: bursts.length + 1 });
	frame = f; now = f.n;
}
function seek(n) {
	if (n < now) { for (const p of parts.values()) if (p.o) robots.remove(p.o); parts.clear(); bursts.length = 0; signs.forEach((s, i) => { s.visible = i < set.fixedSigns; }); now = 0; path.length = 0; }
	while (now < n) { apply(JSON.parse(lines[now])); walk(); }
	for (const [id, p] of parts) {
		if (p.o || p.a > .98) continue; if (dirtIds.has(id) || giantTone.has(id)) { dirtPool.list.push(p); continue; }
		const look = lookOf(p.mat), clear = p.a > .01, k = p.s + look + clear; if (!pools.has(k)) pools.set(k, new Pool(p.s, look, clear)); pools.get(k).list.push(p);
	}
	dirtPool.flush(); for (const p of pools.values()) p.flush();
}

// ---------------------------------------------------------------- particles: flat pictures that look at the camera
class Quads {
	constructor(map, add) {
		const N = this.N = 2600, g = this.g = new THREE.BufferGeometry(); this.p = new Float32Array(N * 12); this.c = new Float32Array(N * 16); const uv = new Float32Array(N * 8), ix = new Uint32Array(N * 6);
		for (let i = 0; i < N; i++) { uv.set([0, 0, 1, 0, 1, 1, 0, 1], i * 8); ix.set([0, 1, 2, 0, 2, 3].map(k => k + i * 4), i * 6); }
		g.setAttribute('position', new THREE.BufferAttribute(this.p, 3)); g.setAttribute('color', new THREE.BufferAttribute(this.c, 4)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(new THREE.BufferAttribute(ix, 1));
		this.o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map, vertexColors: true, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, toneMapped: false, fog: !add, side: THREE.DoubleSide })); if (add) this.o.material.userData.glow = true; this.o.frustumCulled = false; this.o.renderOrder = add ? 6 : 5; scene.add(this.o); this.list = []; this.add = add;
	}
	push(x, y, z, size, c, a, turn = 0) { if (this.list.length < this.N && a > .004 && size > .01) this.list.push([x, y, z, size, c, a, turn]); }
	flush() {
		const R = new V3(), U = new V3(), F = new V3(); camera.matrixWorld.extractBasis(R, U, F); const e = camera.position;
		if (!this.add) this.list.sort((a, b) => (b[0] - e.x) * -F.x + (b[1] - e.y) * -F.y + (b[2] - e.z) * -F.z - ((a[0] - e.x) * -F.x + (a[1] - e.y) * -F.y + (a[2] - e.z) * -F.z));
		this.list.forEach(([x, y, z, s, c, a, t], i) => { const h = s / 2, C = Math.cos(t) * h, S = Math.sin(t) * h; [[-C + S, -S - C], [C + S, S - C], [C - S, S + C], [-C - S, -S + C]].forEach(([u, v], k) => { this.p.set([x + R.x * u + U.x * v, y + R.y * u + U.y * v, z + R.z * u + U.z * v], i * 12 + k * 3); this.c.set([c[0], c[1], c[2], a], i * 16 + k * 4); }); });
		this.g.setDrawRange(0, this.list.length * 6); this.g.attributes.position.needsUpdate = this.g.attributes.color.needsUpdate = true; this.o.visible = this.list.length > 0; this.list = [];
	}
}
const quads = new Map();
const layer = (map, add) => { const k = map.uuid + add; if (!quads.has(k)) quads.set(k, new Quads(map, add)); return quads.get(k); };
const along = (seq, k, i) => { for (let j = 1; j < seq.length; j++) if (k <= seq[j][0]) { const a = seq[j - 1], b = seq[j]; return mix(a[i], b[i], b[0] > a[0] ? (k - a[0]) / (b[0] - a[0]) : 0); } return seq[seq.length - 1][i]; };
const linear = v => Math.pow(v / 255, 2.2);
function particle(K, f, box, id, age, life) { // where a particle is now: thrown along the Y axis of its place
	const k = age / life, sp = mix(K.speed[0], K.speed[1], hash(id, 1)), a1 = (hash(id, 2) * 2 - 1) * K.spread * rad, a2 = (hash(id, 3) * 2 - 1) * K.spread * rad;
	const d = [Math.sin(a1), Math.cos(a1) * Math.cos(a2), Math.cos(a1) * Math.sin(a2)], q = [0, 1, 2].map(i => (hash(id, 10 + i) - .5) * box[i]);
	const world = v => [f[3] * v[0] + f[4] * v[1] + f[5] * v[2], f[6] * v[0] + f[7] * v[1] + f[8] * v[2], f[9] * v[0] + f[10] * v[1] + f[11] * v[2]];
	const v = world(d), o = world(q), drag = (K.drag || 0) * .69, run = drag > 0 ? (1 - Math.exp(-drag * age)) / drag : age;
	const add = K.light >= .6, c = [1, 2, 3].map(i => linear(along(K.color, k, i)) * (add ? 1.3 : 1.05));
	layer(PICTURES[K.texture] || dot, add).push(f[0] + o[0] + v[0] * sp * run + K.accel[0] * age * age / 2, f[1] + o[1] + v[1] * sp * run + K.accel[1] * age * age / 2, f[2] + o[2] + v[2] * sp * run + K.accel[2] * age * age / 2, along(K.size, k, 1) * (K.texture === 'whiteCircle' ? 1.35 : 1), c, 1 - along(K.alpha, k, 1), hash(id, 5) * 6.28 + mix(K.turn[0], K.turn[1], hash(id, 6)) * rad * age);
}
function particles(t) {
	for (const b of bursts) { const age = t - b.t; if (age > b.kind.life[1]) continue; for (let i = 0; i < b.count; i++) { const id = b.id * 97 + i, life = mix(b.kind.life[0], b.kind.life[1], hash(id, 4)); if (age < life) particle(b.kind, b.f, [0, 0, 0], id, age + .008, life); } }
	set.emitters.forEach((K, n) => { for (let i = Math.floor((t - K.life[1]) * K.rate); i <= t * K.rate; i++) { const id = n * 5000 + i + 900, life = mix(K.life[0], K.life[1], hash(id, 4)), age = t - i / K.rate; if (age >= 0 && age < life) particle(K, K.at, K.box, id, age, life); } });
}

// ---------------------------------------------------------------- the hero
const path = []; let man = null, manKey = '', run = 0, spot = null;
function walk() { // how far it ran: the legs follow the ground
	const f = frame.hero, last = path[path.length - 1], d = last ? Math.hypot(f[0] - last[0], f[2] - last[2]) : 0; const fast = d > .4 && d < 3; if (fast) run += d; path.push([f[0], f[1], f[2], fast ? run : 0]);
}
function hero(t) {
	const f = frame.hero, dist = path[path.length - 1][3], running = dist > 0, key = frame.tool + running;
	if (key !== manKey) { if (man) scene.remove(man); manKey = key; man = person(data, { face: running ? 'scared' : 'grin', shirt: [30, 120, 255], pants: [40, 52, 100], tank: [255, 110, 40], hat: [255, 206, 40], tool: data.tools[frame.tool] ? frame.tool : 'Hose', toolScale: 1.1 }); man.matrixAutoUpdate = false; scene.add(man); }
	const m = matrix(f), goal = frame.spray && new V3(...frame.spray); let p;
	if (running) { const a = dist / 8.4 * Math.PI * 2, s = Math.sin(a), c = Math.cos(a), knee = v => -18 - 74 * Math.max(0, v); p = { lift: Math.abs(c) * .35, body: [-15, s * 7, 0], head: [6, s * -5 + 16 * Math.sin(t * 2.2), 0], legR: [s * 58 + 8, 0, 0], legL: [-s * 58 + 8, 0, 0], kneeR: [knee(c), 0, 0], kneeL: [knee(-c), 0, 0], armL: [s * 62 + 14, 0, -6], armR: [58 - s * 20, 8, 0] }; }
	else {
		let up = 0, side = 0; if (goal) { const q = goal.clone().applyMatrix4(m.clone().invert()); side = Math.atan2(-q.x, -q.z) / rad; up = Math.atan2(q.y - 1, Math.hypot(q.x, q.z)) / rad; }
		const b = Math.sin(t * 2.4), k = goal ? Math.sin(t * 40) * .8 : 0; m.multiply(new THREE.Matrix4().makeRotationY(side * rad)); p = goal ? { body: [up * -.06 + 3, -7, 0], head: [up * .55, 6, 0], armR: [90 + up * .94 + k, 9, 0], armL: [80 + up * .94 + k, -34, 0], legL: [16, 0, -7], legR: [-14, 0, 8], kneeL: [-14, 0, 0], kneeR: [-8, 0, 0] } : { lift: 0, body: [0, 0, 0], head: [30 + b * 2, 0, 0], armR: [34 + b * 2, 0, 5], armL: [2 + b * 2, 0, -9], legL: [0, 0, -5], legR: [0, 0, 5] };
	}
	pose(man, p); man.matrix.copy(m).multiply(new THREE.Matrix4().makeTranslation(0, -3, 0)); man.updateMatrixWorld(true);
	if (!spot) { spot = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: dot, color: 0, transparent: true, opacity: .55, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 })); spot.renderOrder = 1; scene.add(spot); }
	spot.position.set(f[0], f[1] - 2.94, f[2]); spot.scale.set(6.4, 1, 6.4); // the soft shadow under its feet
	if (goal) stream(man.userData.tip(), goal, set.tools[frame.tool], t);
}
// what flies from the tool to the dirt
const jetMat = waterMat.clone(); jetMat.fog = false; let jets = [];
const softLine = (a, b, w0, w1, c, alpha) => { // a band of light that looks at the camera
	const d = b.clone().sub(a), s = d.clone().cross(camera.position.clone().sub(a)).normalize(), g = new THREE.BufferGeometry(), v = [], k = [], u = [];
	for (const [q, w] of [[a, w0], [b, w1]]) for (const e of [-1, 0, 1]) { v.push(q.x + s.x * w * e / 2, q.y + s.y * w * e / 2, q.z + s.z * w * e / 2); const l = e ? 0 : alpha; k.push(c.r * l, c.g * l, c.b * l); u.push(0, 0); }
	g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(k, 3)); g.setIndex([0, 1, 4, 0, 4, 3, 1, 2, 5, 1, 5, 4]);
	const o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, fog: false })); o.material.userData.glow = true; o.frustumCulled = false; o.renderOrder = 7; jets.push(o); scene.add(o);
};
function stream(a, b, kind, t) {
	const len = a.distanceTo(b), dir = b.clone().sub(a).normalize(), side = new V3(0, 1, 0).cross(dir).normalize(), up = dir.clone().cross(side);
	if (kind === 'laser') { const w = .9 + .25 * Math.sin(t * 70); softLine(a, b, 1.5 * w, 1.5 * w, col('#ff2a72'), .8); softLine(a, b, .5, .5, col('#ffd6e4'), 1); layer(star, true).push(b.x, b.y, b.z, 6 + Math.sin(t * 60), [1, .5, .7], 1, t * 3); layer(dot, true).push(b.x, b.y, b.z, 7, [1, .15, .4], .6); return; }
	if (kind === 'nano') { // two swarms wind around each other
		softLine(a, b, .7, 2.2, col('#8a46ff'), .55);
		for (let i = 0; i < 150; i++) { const u = (hash(i, 1) + t * 2.1) % 1, w = (i % 2 ? 0 : Math.PI) + u * 11 - t * 9, r = (.35 + 1.5 * Math.sin(u * Math.PI)) * (1 + (hash(i, 2) - .5) * .5), p = a.clone().addScaledVector(dir, u * len).addScaledVector(side, Math.cos(w) * r).addScaledVector(up, Math.sin(w) * r); layer(hash(i, 3) < .3 ? star : dot, true).push(p.x, p.y, p.z, .5 + hash(i, 4) * .8, i % 2 ? [.62, .3, 1] : [.35, .75, 1], .95); }
		layer(dot, true).push(b.x, b.y, b.z, 8, [.5, .25, 1], .55); return;
	}
	const strong = frame.tool === 'Washer', w = strong ? .34 : .42, speed = strong ? 90 : 60, drop = strong ? .25 : len * .035;
	const at = u => a.clone().addScaledVector(dir, u * len).addScaledVector(new V3(0, 1, 0), drop * 4 * u * (1 - u));
	const n = 40, m = 9, v = new Float32Array((n + 1) * (m + 1) * 3), ix = [];
	for (let i = 0; i <= n; i++) { const u = i / n, c = at(u), s = u * len, r = w * mix(.34, 1.15, u) * (1 + .22 * Math.sin((s - t * speed) * 1.9) + .14 * Math.sin((s - t * speed * 1.13) * 4.3)); for (let k = 0; k <= m; k++) { const q = k / m * 6.2832; v.set([c.x + (side.x * Math.cos(q) + up.x * Math.sin(q)) * r, c.y + (side.y * Math.cos(q) + up.y * Math.sin(q)) * r, c.z + (side.z * Math.cos(q) + up.z * Math.sin(q)) * r], (i * (m + 1) + k) * 3); if (i < n && k < m) { const j = i * (m + 1) + k; ix.push(j, j + 1, j + m + 1, j + 1, j + m + 2, j + m + 1); } } }
	const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); const o = new THREE.Mesh(g, jetMat); o.frustumCulled = false; o.renderOrder = 4; jets.push(o); scene.add(o);
	for (let i = 0; i < 90; i++) { const u = (hash(i, 1) + t * speed / len) % 1, c = at(u), r = w * (.5 + u * 2.6) * Math.sqrt(hash(i, 2)), q = hash(i, 3) * 6.28; layer(dot, false).push(c.x + (side.x * Math.cos(q) + up.x * Math.sin(q)) * r, c.y + (side.y * Math.cos(q) + up.y * Math.sin(q)) * r, c.z + (side.z * Math.cos(q) + up.z * Math.sin(q)) * r, .16 + hash(i, 4) * .3, [.8, .95, 1], .8); }
	for (let i = 0; i < 26; i++) { const k = (hash(i, 7) + t * 2.6) % 1, q = hash(i, 8) * 6.28, r = k * 3.4, c = b.clone().addScaledVector(dir, -.6 - k * 2).addScaledVector(side, Math.cos(q) * r).addScaledVector(up, Math.sin(q) * r); layer(puff, false).push(c.x, c.y, c.z, 1.6 + k * 3.6, [.86, .95, 1], .38 * (1 - k), q); }
}

// ---------------------------------------------------------------- light and glow
let sun, sky, post;
function buildLight() {
	scene.environment = reflections('#5a9be0', '#fbf3e2', '#6e6660', [[-70, 60, 60, 60, 3.6], [90, 30, 30, 40, 1.6], [0, 120, 20, 70, 2.2]]);
	const g = lights({ sun: [-.62, .7, .5], power: 2.5, color: '#fff0d4', sky: '#cfe2f7', ground: '#a08a74', fill: .85, area: 100, rims: [[[.8, .3, -.7], '#8fd0ff', 1.1]] }); scene.add(g);
	sun = g.children[0]; sun.shadow.mapSize.set(3072, 3072); sun.userData.dir = new V3(-.62, .7, .5).normalize();
	sun.userData.back = g.children[3]; const lamp = new THREE.DirectionalLight(col('#ffe9d0'), .55); lamp.target = sun.target; scene.add(lamp); sun.userData.lamp = lamp; // a little light from the camera
	scene.fog = new THREE.FogExp2(col('#' + set.mood.haze), .0018 * set.mood.density / .3);
}
const FOCUS = [ // [centre of the sharp shadows, half size] of every scene; h = follows the hero
	[[0, 34, 34], 78], ['h', 74], [[8, 14, 34], 40], [[0, 52, 16], 38], [[0, 79, 18], 34], [[0, 52, 14], 44], [[0, 78, 14], 34], [[0, 46, 12], 96], [[0, 48, 50], 100], [[0, 52, 50], 100], [[8, 24, 86], 72], [[0, 62, 10], 104],
];
function aimLight(t) {
	let i = 0; while (i < 11 && t >= CUTS[i + 1]) i++; const [c, a] = FOCUS[i], h = frame.hero, p = c === 'h' ? new V3(h[0], 12, h[2] + 26) : new V3(...c), s = sun.shadow.camera;
	const texel = a * 2 / 3072; p.set(Math.round(p.x / texel) * texel, Math.round(p.y / texel) * texel, Math.round(p.z / texel) * texel);
	sun.target.position.copy(p); sun.target.updateMatrixWorld(); sun.position.copy(p).addScaledVector(sun.userData.dir, 400); sun.userData.back.position.copy(p).add(new V3(.8, .3, -.7).multiplyScalar(300)); sun.userData.lamp.position.copy(p).add(camera.position.clone().sub(p).setY(40).normalize().multiplyScalar(200));
	if (s.right !== a) { s.left = s.bottom = -a; s.right = s.top = a; s.updateProjectionMatrix(); sun.shadow.normalBias = a / 420; }
	return i;
}
function buildPost(w, h) {
	const rt = k => new THREE.WebGLRenderTarget(Math.round(w / k), Math.round(h / k), { depthBuffer: k === 2 }), quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), s = new THREE.Scene(), c = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); s.add(quad); quad.frustumCulled = false;
	const vs = 'varying vec2 u; void main() { u = uv; gl_Position = vec4(position.xy, 0., 1.); }';
	const blur = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { t: { value: null }, d: { value: new THREE.Vector2() } }, vertexShader: vs, fragmentShader: 'uniform sampler2D t; uniform vec2 d; varying vec2 u; void main() { vec3 c = texture2D(t, u).rgb * .1964; c += (texture2D(t, u + d * 1.411).rgb + texture2D(t, u - d * 1.411).rgb) * .2969; c += (texture2D(t, u + d * 3.294).rgb + texture2D(t, u - d * 3.294).rgb) * .0945; c += (texture2D(t, u + d * 5.18).rgb + texture2D(t, u - d * 5.18).rgb) * .0104; gl_FragColor = vec4(c, 1.); }' });
	const add = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, transparent: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: { a: { value: null }, b: { value: null }, c: { value: null }, k: { value: 1 } }, vertexShader: vs, fragmentShader: 'uniform sampler2D a, b, c; uniform float k; varying vec2 u; void main() { vec3 g = texture2D(a, u).rgb * .45 + texture2D(b, u).rgb * .6 + texture2D(c, u).rgb * .75; gl_FragColor = vec4(pow(g, vec3(.4545)) * k * smoothstep(0., .12, max(g.r, max(g.g, g.b))) , 1.); }' });
	post = { a: rt(2), a2: rt(2), b: rt(4), b2: rt(4), c: rt(8), c2: rt(8), quad, s, cam: c, blur, add };
}
function pass(m, target) { post.quad.material = m; renderer.setRenderTarget(target); renderer.render(post.s, post.cam); }
function glow(k) { // the shining things alone, on black, small and soft, on top of the picture
	const swapped = [], env = scene.environment, fog = scene.fog; scene.environment = null; scene.fog = null;
	scene.traverse(o => { if (!o.isMesh || !o.visible || !o.material) return; if (o.material.userData.glow) return; swapped.push([o, o.material]); if (o.userData.sky || o.material.transparent) o.visible = false; else o.material = black(o); });
	const auto = renderer.shadowMap.autoUpdate; renderer.shadowMap.autoUpdate = false; renderer.setRenderTarget(post.a); renderer.clear(); renderer.render(scene, camera); renderer.shadowMap.autoUpdate = auto;
	for (const [o, m] of swapped) { o.visible = true; o.material = m; } scene.environment = env; scene.fog = fog;
	const soft = (from, half, to, w, h, r) => { post.blur.uniforms.t.value = from.texture; post.blur.uniforms.d.value.set(r / w, 0); pass(post.blur, half); post.blur.uniforms.t.value = half.texture; post.blur.uniforms.d.value.set(0, r / h); pass(post.blur, to); };
	soft(post.a, post.a2, post.a, post.a.width, post.a.height, 1); soft(post.a, post.b2, post.b, post.b.width, post.b.height, 1.6); soft(post.b, post.c2, post.c, post.c.width, post.c.height, 2.2);
	const u = post.add.uniforms; u.a.value = post.a.texture; u.b.value = post.b.texture; u.c.value = post.c.texture; u.k.value = k; renderer.autoClear = false; pass(post.add, null); renderer.autoClear = true;
}

// ---------------------------------------------------------------- pictures
let sheet, ctx2;
function size(w, h) { renderer.setPixelRatio(1); renderer.setSize(w, h, false); camera.aspect = w / h; if (post) for (const k in post) if (post[k].isWebGLRenderTarget) post[k].dispose(); buildPost(w, h); sheet = canvas(w, h, () => {}); ctx2 = sheet.getContext('2d'); }
function shot(n) { // picture n, 1 = the first
	const w = sheet.width, h = sheet.height, t = n / set.fps; seek(n);
	camera.matrixAutoUpdate = false; camera.matrix.copy(matrix(frame.cam)); camera.matrix.decompose(camera.position, camera.quaternion, camera.scale); camera.matrixWorldNeedsUpdate = true; camera.fov = frame.fov; camera.near = .5; camera.far = 2600; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true);
	for (const o of jets) { scene.remove(o); o.geometry.dispose(); if (o.material !== jetMat) o.material.dispose(); } jets = [];
	hero(t); particles(t); for (const q of quads.values()) q.flush(); sky.position.copy(camera.position); const i = aimLight(t);
	renderer.toneMappingExposure = 1.02; renderer.setRenderTarget(null); renderer.render(scene, camera); glow(.62);
	ctx2.setTransform(1, 0, 0, 1, 0, 0); ctx2.drawImage(renderer.domElement, 0, 0);
	const v = ctx2.createRadialGradient(w / 2, h * .48, h * .5, w / 2, h / 2, w * .62); v.addColorStop(0, 'rgba(8,10,30,0)'); v.addColorStop(1, 'rgba(8,10,30,.42)'); ctx2.fillStyle = v; ctx2.fillRect(0, 0, w, h);
	ctx2.scale(w / set.w, h / set.h); drawGui(ctx2, frame.ui || []); ctx2.setTransform(1, 0, 0, 1, 0, 0); return sheet;
}
const post64 = async (c, name, q = .95) => { const b = await new Promise(r => c.toBlob(r, 'image/jpeg', q)); await fetch('/save?name=' + name, { method: 'POST', body: b }); return b.size; };
async function still(list, name, cols = 3, w = 640) {
	const h = Math.round(w * sheet.height / sheet.width), page = canvas(w * Math.min(cols, list.length), h * Math.ceil(list.length / cols), () => {}), g = page.getContext('2d'), took = [];
	for (let i = 0; i < list.length; i++) { const t0 = performance.now(); const c = shot(list[i]); g.drawImage(c, i % cols * w, Math.floor(i / cols) * h, w, h); g.fillStyle = '#000a'; g.fillRect(i % cols * w, Math.floor(i / cols) * h, 64, 18); g.fillStyle = '#fff'; g.font = '12px monospace'; g.fillText(list[i], i % cols * w + 5, Math.floor(i / cols) * h + 13); g.getImageData(0, 0, 1, 1); took.push(Math.round(performance.now() - t0)); await tick(); }
	await post64(page, name + '.jpg', .92); return took;
}
const tick = () => new Promise(r => { const c = new MessageChannel(); c.port1.onmessage = r; c.port2.postMessage(0); }); // timers sleep in a hidden tab, this does not
async function shootAll(from, to) {
	state.stop = false; state.error = ''; const t0 = performance.now();
	try { for (let n = from; n <= to && !state.stop; n++) { await post64(shot(n), 'f' + String(n).padStart(4, '0') + '.jpg'); state.done = n; state.text = `${n} of ${to}, ${((performance.now() - t0) / 1000 / (n - from + 1)).toFixed(2)} s each`; await tick(); } state.text += ' finished'; } catch (e) { state.error = String(e.stack || e); }
}
async function open(w = 1280, h = 720) {
	const gui = new Function(await (await fetch('/gui.js')).text() + '\nreturn { drawGui, sign };')(); drawGui = gui.drawGui; sign = gui.sign;
	set = await (await fetch('/film.json')).json(); lines = (await (await fetch('/film-frames.txt')).text()).split('\n'); data = await (await fetch('/promo.json')).json();
	for (const k in set) if (Array.isArray(set[k]) === false && ['signs', 'emitters', 'lights'].includes(k)) set[k] = [];
	for (const [id, tone] of set.giant) giantTone.set(id, tone); for (const [id] of set.hunter) hunterIds.add(id); for (const [id] of set.dirt) dirtIds.add(id);
	await Promise.all(['900 20px Montserrat', '700 20px Montserrat', '400 20px Michroma', '700 20px Fredoka', '400 20px "Press Start 2P"', '900 20px "Nunito Sans"'].map(f => document.fonts.load(f).catch(() => 0)));
	buildCity(); sky = buildSky(); buildLight(); scene.add(robots); const moving = new Set(); for (const l of lines) for (const [i] of JSON.parse(l).signs || []) moving.add(i);
	set.signs.forEach((s, i) => { const o = sign(s); if (moving.has(i)) o.visible = false; signs[i] = o; scene.add(o); }); set.fixedSigns = set.signs.length - moving.size;
	size(w, h); $('#out').append(sheet); $('#info').textContent = `${lines.length} pictures`; return lines.length;
}
