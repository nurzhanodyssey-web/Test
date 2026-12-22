// A small photo studio for the models of the game (build/view/promo.json, made by promo.luau):
// rounded edges, soft light, reflections, glow, water, foam and people. promo.js uses it for the pictures.
const V3 = THREE.Vector3;
const col = c => (Array.isArray(c) ? new THREE.Color(c[0] / 255, c[1] / 255, c[2] / 255) : new THREE.Color(c)).convertSRGBToLinear();
const rad = Math.PI / 180;
let seed = 7;
const rnd = (a = 1, b) => { seed = (seed * 16807) % 2147483647; const t = seed / 2147483647; return b === undefined ? t * a : a + t * (b - a); };
const pick = l => l[Math.floor(rnd(l.length)) % l.length];

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.localClippingEnabled = true;
renderer.setClearColor(0, 0);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(40, 1, .5, 3000);

// ---------------------------------------------------------------- textures
function canvas(w, h, paint) { const c = document.createElement('canvas'); c.width = w; c.height = h; paint(c.getContext('2d'), w, h); return c; }
function texture(c, repeat) { const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; }
// tileable cloud noise 0..1
function noise(size, cells, octaves) {
	const out = new Float32Array(size * size); let amp = 1, sum = 0;
	for (let o = 0; o < octaves; o++) {
		const n = cells << o, g = Array.from({ length: n * n }, () => rnd());
		for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
			const fx = x / size * n, fy = y / size * n, x0 = fx | 0, y0 = fy | 0, s = t => t * t * (3 - 2 * t), tx = s(fx - x0), ty = s(fy - y0), x1 = (x0 + 1) % n, y1 = (y0 + 1) % n;
			out[y * size + x] += amp * ((g[y0 * n + x0] * (1 - tx) + g[y0 * n + x1] * tx) * (1 - ty) + (g[y1 * n + x0] * (1 - tx) + g[y1 * n + x1] * tx) * ty);
		}
		sum += amp; amp *= .55;
	}
	return out.map(v => v / sum);
}
const grime = texture(canvas(512, 512, (g, w, h) => { // grey dust, brown rust, green moss, streaks
	const a = noise(512, 4, 6), b = noise(512, 7, 5), d = g.createImageData(w, h), mix = (p, q, t) => p + (q - p) * Math.max(0, Math.min(1, t));
	for (let i = 0; i < w * h; i++) {
		const dust = .62 + a[i] * .5, rust = (a[i] - .5) * 7, moss = (b[i] - .6) * 8;
		let r = 225 * dust, gr = 212 * dust, bl = 190 * dust;
		r = mix(r, 150, rust); gr = mix(gr, 84, rust); bl = mix(bl, 44, rust);
		r = mix(r, 96, moss); gr = mix(gr, 118, moss); bl = mix(bl, 48, moss);
		const f = .88 + rnd(.24); d.data.set([r * f, gr * f, bl * f, 255], i * 4);
	}
	g.putImageData(d, 0, 0);
	for (let i = 0; i < 70; i++) { const x = rnd(w), y = rnd(h), l = rnd(30, 190), k = g.createLinearGradient(0, y, 0, y + l); k.addColorStop(0, `rgba(58,34,18,${rnd(.15, .5)})`); k.addColorStop(1, 'rgba(58,34,18,0)'); g.fillStyle = k; g.fillRect(x, y, rnd(1, 7), l); }
}), true);
const wall = texture(canvas(256, 256, (g, w, h) => { g.fillStyle = '#fff'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const v = 190 + rnd(65) | 0; g.fillStyle = `rgba(${v},${v},${v},.5)`; const s = 1 + rnd(5); g.fillRect(rnd(w), rnd(h), s, s); } }), true);
const dot = texture(canvas(128, 128, g => { const k = g.createRadialGradient(64, 64, 0, 64, 64, 64); k.addColorStop(0, '#fff'); k.addColorStop(.35, 'rgba(255,255,255,.55)'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, 128, 128); }));
const star = texture(canvas(256, 256, g => {
	g.translate(128, 128); g.globalCompositeOperation = 'lighter';
	const k = g.createRadialGradient(0, 0, 0, 0, 0, 46); k.addColorStop(0, '#fff'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(-60, -60, 120, 120);
	for (const [l, t] of [[126, 9], [78, 7]]) { g.save(); if (l < 100) g.rotate(Math.PI / 4); for (let i = 0; i < 4; i++) { g.rotate(Math.PI / 2); g.beginPath(); g.moveTo(0, -t); g.quadraticCurveTo(l * .16, -t * .25, l, 0); g.quadraticCurveTo(l * .16, t * .25, 0, t); g.fillStyle = '#fff'; g.fill(); } g.restore(); }
}));
const bubbleMap = texture(canvas(256, 256, g => {
	g.translate(128, 128);
	let k = g.createRadialGradient(0, 0, 60, 0, 0, 122); k.addColorStop(0, 'rgba(200,240,255,.05)'); k.addColorStop(.72, 'rgba(170,225,255,.2)'); k.addColorStop(.9, 'rgba(235,190,255,.6)'); k.addColorStop(.965, 'rgba(255,255,255,.95)'); k.addColorStop(1, 'rgba(255,255,255,0)');
	g.fillStyle = k; g.beginPath(); g.arc(0, 0, 124, 0, 7); g.fill();
	g.fillStyle = 'rgba(255,255,255,.95)'; g.save(); g.rotate(-.7); g.beginPath(); g.ellipse(0, -82, 34, 14, 0, 0, 7); g.fill(); g.restore();
	g.fillStyle = 'rgba(255,255,255,.6)'; g.beginPath(); g.arc(58, 62, 11, 0, 7); g.fill();
	g.lineWidth = 7; g.strokeStyle = 'rgba(120,255,235,.35)'; g.beginPath(); g.arc(0, 0, 104, .5, 2.2); g.stroke(); g.strokeStyle = 'rgba(255,150,230,.35)'; g.beginPath(); g.arc(0, 0, 104, 3.4, 5.2); g.stroke();
}));

// ---------------------------------------------------------------- shapes with soft edges
const cache = new Map();
const keep = (key, make) => { if (!cache.has(key)) cache.set(key, make()); return cache.get(key); };
const TILE = 1 / 22; // studs -> texture
function roundBox(w, h, d, r) {
	r = Math.min(r, w * .3, h * .3, d * .3);
	return keep(`b${w}|${h}|${d}|${r}`, () => {
		const n = 7, g = new THREE.BoxGeometry(1, 1, 1, n, n, n), p = g.attributes.position, nor = g.attributes.normal, uv = g.attributes.uv, half = [w / 2, h / 2, d / 2];
		const at = (v, H) => { const i = Math.round((v + .5) * n); return i <= 3 ? -H + r * i / 3 : H - r * (n - i) / 3; };
		for (let i = 0; i < p.count; i++) {
			const flat = [Math.abs(nor.getX(i)), Math.abs(nor.getY(i)), Math.abs(nor.getZ(i))];
			const v = [at(p.getX(i), half[0]), at(p.getY(i), half[1]), at(p.getZ(i), half[2])];
			const c = v.map((x, k) => Math.max(-half[k] + r, Math.min(half[k] - r, x))), e = v.map((x, k) => x - c[k]), l = Math.hypot(...e) || 1;
			p.setXYZ(i, c[0] + e[0] / l * r, c[1] + e[1] / l * r, c[2] + e[2] / l * r); nor.setXYZ(i, e[0] / l, e[1] / l, e[2] / l);
			uv.setXY(i, (flat[0] > .5 ? v[2] : v[0]) * TILE, (flat[1] > .5 ? v[2] : v[1]) * TILE);
		}
		return g;
	});
}
function roundCylinder(len, dia, r) { // axis X, like in Roblox
	r = Math.min(r, len * .3, dia * .2);
	return keep(`c${len}|${dia}|${r}`, () => {
		const R = dia / 2, L = len / 2, pts = [new THREE.Vector2(.0001, -L)];
		for (let i = 0; i <= 5; i++) { const a = -Math.PI / 2 + i / 5 * Math.PI / 2; pts.push(new THREE.Vector2(R - r + Math.cos(a) * r, -L + r + Math.sin(a) * r)); }
		pts.push(pts[6].clone(), new THREE.Vector2(R, L - r)); // the same rings twice: here the texture of the lid ends and that of the side begins
		for (let i = 0; i <= 5; i++) { const a = i / 5 * Math.PI / 2; pts.push(new THREE.Vector2(R - r + Math.cos(a) * r, L - r + Math.sin(a) * r)); }
		pts.push(new THREE.Vector2(.0001, L));
		const g = new THREE.LatheGeometry(pts, 48), uv = g.attributes.uv, p = g.attributes.position, n = pts.length;
		for (let i = 0; i < uv.count; i++) { const side = i % n === 7 || i % n === 8; uv.setXY(i, (side ? uv.getX(i) * Math.PI * dia : p.getX(i)) * TILE, (side ? p.getY(i) : p.getZ(i)) * TILE); }
		return g.rotateZ(-Math.PI / 2);
	});
}
const ballGeo = new THREE.SphereGeometry(.5, 40, 28);
const wedgeGeo = (() => { const a = .5, v = [[-a, -a, -a], [a, -a, -a], [a, -a, a], [-a, -a, a], [-a, a, a], [a, a, a]], f = [[0, 1, 2], [0, 2, 3], [3, 2, 5], [3, 5, 4], [0, 4, 5], [0, 5, 1], [0, 3, 4], [1, 5, 2]], g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(f.flat().flatMap(i => v[i]), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(f.flat().flatMap(i => [v[i][0], v[i][1]]), 2)); g.computeVertexNormals(); return g; })();

// ---------------------------------------------------------------- materials
// look: clean = polished paint, dirty = grime, raw = as in the game
function material(name, c, look, t = 0, clip) {
	return keep(['m', name, c, look, t, clip ? clip.id : ''].join('|'), () => {
		const o = { clippingPlanes: clip ? clip.planes : [], clipShadows: !!clip, transparent: t > 0, opacity: 1 - t, side: THREE.DoubleSide };
		if (name === 'Neon') { const m = new THREE.MeshBasicMaterial({ ...o, color: col(c).multiplyScalar(1.15), toneMapped: false }); m.userData.glow = true; return m; }
		if (look === 'dirty') return new THREE.MeshStandardMaterial({ ...o, color: col(c).multiplyScalar(1.25), map: grime, bumpMap: grime, bumpScale: .25, roughness: .96, metalness: .05, envMapIntensity: .35 });
		const l = { Metal: [.25, .3], DiamondPlate: [.5, .4], CorrodedMetal: [.2, .85], Foil: [.8, .3], Glass: [.1, .05], SmoothPlastic: [0, .35], Plastic: [0, .5], Fabric: [0, .9] }[name] || [0, .9];
		const gold = name === 'Metal' && c[0] > 200 && c[2] < 110;
		if (look === 'clean') return new THREE.MeshPhysicalMaterial({ ...o, color: col(c), metalness: gold ? .75 : l[0], roughness: gold ? .22 : l[1] * .8, clearcoat: name === 'Fabric' ? 0 : 1, clearcoatRoughness: .08, envMapIntensity: 1.15 });
		return new THREE.MeshStandardMaterial({ ...o, color: col(c), metalness: l[0], roughness: l[1], map: l[1] > .8 ? wall : null });
	});
}
const matrix = c => new THREE.Matrix4().set(c[3], c[4], c[5], c[0], c[6], c[7], c[8], c[1], c[9], c[10], c[11], c[2], 0, 0, 0, 1);
function mesh(p, m, bevel = .22) {
	const [w, h, d] = p.z; let o;
	if (p.s === 1) { o = new THREE.Mesh(ballGeo, m); o.scale.set(w, h, d); }
	else if (p.s === 2) o = new THREE.Mesh(roundCylinder(w, Math.min(h, d), bevel), m);
	else if (p.s === 3) { o = new THREE.Mesh(wedgeGeo, m); o.scale.set(w, h, d); }
	else o = new THREE.Mesh(roundBox(w, h, d, bevel), m);
	o.castShadow = o.receiveShadow = !m.transparent && m.type !== 'MeshBasicMaterial';
	return o;
}
function place(o, f) { const g = new THREE.Group(); g.matrixAutoUpdate = false; g.matrix.copy(matrix(f)); g.add(o); return g; }

// ---------------------------------------------------------------- the robots
// side 'clean' | 'dirty'; clip = { id, planes } shows only a part of the space
function giant(data, pose, side, clip, opts = {}) {
	const g = new THREE.Group(), at = data.giantPoses[pose];
	data.giant.forEach((p, i) => {
		if ((p.kind === 'fixed') !== (side === 'clean') && (p.kind === 'fixed' || p.kind === 'socket')) return;
		if (opts.skip && opts.skip(p, i)) return;
		const l = side === 'dirty' && p.kind === 'eye' && opts.eye ? { m: 'Neon', c: opts.eye } : p[side]; g.add(place(mesh(p, material(l.m, l.c, side, 0, clip), Math.min(.45, Math.min(...p.z) * .16)), at[i]));
	});
	if (side === 'dirty' && !opts.bare) for (const list of [data.dirt, data.moss]) for (const d of list) {
		const c = list === data.moss ? d.c : opts.dirt ? pick(opts.dirt) : d.c;
		const o = place(mesh(d, material('Grass', c, 'raw', 0, clip), .1), d.f); o.matrix.premultiply(matrix(at[d.p])); g.add(o);
	}
	return g;
}
function hunter(data, pose, tint = 1) {
	const g = new THREE.Group();
	data.hunter.forEach((p, i) => { const c = p.m === 'Neon' ? p.c : p.c.map(v => Math.min(255, v * tint)); g.add(place(mesh(p, material(p.m, c, 'clean'), Math.min(.4, Math.min(...p.z) * .16)), data.hunterPoses[pose][i])); });
	return g;
}
function city(data, keepPart) { // instanced: thousands of parts
	const groups = new Map(), g = new THREE.Group(), box = new THREE.BoxGeometry(1, 1, 1), cyl = new THREE.CylinderGeometry(.5, .5, 1, 24).rotateZ(Math.PI / 2), geo = [box, ballGeo, cyl, wedgeGeo];
	for (const p of data.city) { if (keepPart && !keepPart(p)) continue; const k = [p.s, p.m === 'Neon' ? 'n' : p.m === 'Glass' ? 'g' : 'r', Math.round(p.t * 5) / 5].join('|'); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(p); }
	for (const [k, list] of groups) {
		const [s, kind, t] = k.split('|'), o = { transparent: +t > 0, opacity: 1 - t, depthWrite: +t === 0 };
		const m = kind === 'n' ? new THREE.MeshBasicMaterial({ ...o, toneMapped: false }) : new THREE.MeshStandardMaterial({ ...o, roughness: kind === 'g' ? .15 : .9, metalness: kind === 'g' ? .3 : 0, map: kind === 'r' ? wall : null });
		if (kind === 'n') m.userData.glow = true;
		const o2 = new THREE.InstancedMesh(geo[s], m, list.length);
		list.forEach((p, i) => { o2.setMatrixAt(i, matrix(p.f).scale(new V3(...p.z))); o2.setColorAt(i, col(p.c)); });
		o2.castShadow = o2.receiveShadow = !o.transparent && kind !== 'n'; o2.frustumCulled = false; g.add(o2);
	}
	return g;
}

// ---------------------------------------------------------------- people (stand on y 0, look along -Z)
const face = mood => texture(canvas(256, 256, g => {
	g.fillStyle = '#1b1d26'; g.lineCap = 'round'; g.strokeStyle = '#1b1d26';
	for (const x of [90, 166]) { g.beginPath(); g.ellipse(x, 102, 17, mood === 'scared' ? 30 : 26, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(x + 5, 92, 7, 0, 7); g.fill(); g.fillStyle = '#1b1d26'; }
	if (mood === 'scared') { g.beginPath(); g.ellipse(128, 176, 24, 28, 0, 0, 7); g.fill(); g.fillStyle = '#c8424e'; g.beginPath(); g.ellipse(128, 190, 14, 10, 0, 0, 7); g.fill(); g.lineWidth = 9; g.beginPath(); g.moveTo(72, 62); g.lineTo(104, 52); g.moveTo(184, 62); g.lineTo(152, 52); g.stroke(); }
	else if (mood === 'grin') { g.beginPath(); g.moveTo(74, 146); g.quadraticCurveTo(128, 246, 182, 146); g.closePath(); g.fill(); g.fillStyle = '#fff'; g.fillRect(86, 148, 84, 17); g.fillStyle = '#e2606c'; g.beginPath(); g.ellipse(128, 190, 24, 10, 0, 0, 7); g.fill(); }
	else { g.lineWidth = 11; g.beginPath(); g.arc(128, 128, 46, .35, Math.PI - .35); g.stroke(); }
}));
const faces = {};
function person(data, o) {
	const g = new THREE.Group(), smooth = (c, m = 'SmoothPlastic') => material(m, c, 'clean');
	const box = (z, pos, c, parent = body, b = .16, rot) => { const k = new THREE.Mesh(roundBox(...z, b), typeof c === 'object' && c.isMaterial ? c : smooth(c)); k.position.set(...pos); if (rot) k.rotation.set(...rot.map(v => v * rad)); k.castShadow = k.receiveShadow = true; parent.add(k); return k; };
	const joint = (parent, pos, rot = [0, 0, 0]) => { const j = new THREE.Group(); j.position.set(...pos); j.rotation.set(rot[0] * rad, rot[1] * rad, rot[2] * rad, 'YXZ'); parent.add(j); return j; };
	const p = o.pose || {}, skin = o.skin || [246, 200, 158], shirt = o.shirt || [47, 127, 224], pants = o.pants || [43, 51, 80], glove = o.glove || [255, 196, 40];
	const body = joint(g, [0, 3 + (p.lift || 0), 0], p.body);
	box([2, 2, 1], [0, 0, 0], shirt);
	box([1.5, 1.1, .14], [0, -.42, -.5], pants, body, .05); for (const s of [-1, 1]) { box([.26, 1.2, .14], [s * .55, .5, -.5], pants, body, .05); box([.2, .2, .12], [s * .55, .06, -.58], [255, 206, 70], body, .05); } // dungarees
	const head = joint(body, [0, 1, 0], p.head);
	const h = new THREE.Mesh(roundCylinder(1.24, 1.26, .26), smooth(skin)); h.rotation.z = Math.PI / 2; h.position.y = .62; h.castShadow = h.receiveShadow = true; head.add(h);
	const mood = o.face || 'smile'; faces[mood] = faces[mood] || face(mood);
	const f = new THREE.Mesh(new THREE.CylinderGeometry(.645, .645, 1.24, 24, 1, true, Math.PI - .95, 1.9), new THREE.MeshBasicMaterial({ map: faces[mood], transparent: true, toneMapped: false })); f.position.y = .62; head.add(f); // the face wraps around the head
	const hat = o.hat || [255, 206, 40];
	if (o.hair) { box([1.42, .5, 1.42], [0, 1.2, .02], o.hair, head, .2); box([1.42, 1, .5], [0, .8, .52], o.hair, head, .2); for (const s of [-1, 1]) box([.24, .7, .9], [s * .66, .9, .22], o.hair, head, .1); if (o.bun) { const b = new THREE.Mesh(ballGeo, smooth(o.hair)); b.scale.setScalar(.95); b.position.set(0, 1.7, .4); b.castShadow = true; head.add(b); } }
	if (o.hat !== null) { // helmet with a brim and a lamp
		const dome = new THREE.Mesh(new THREE.SphereGeometry(.78, 32, 16, 0, 7, 0, Math.PI / 2), smooth(hat)); dome.position.y = 1.06; dome.scale.y = .95; dome.castShadow = true; head.add(dome);
		const brim = new THREE.Mesh(roundCylinder(.14, 1.86, .06), smooth(hat)); brim.rotation.z = Math.PI / 2; brim.position.set(0, 1.08, -.08); brim.castShadow = true; head.add(brim); box([.24, .74, 1.62], [0, 1.4, 0], hat, head, .1);
	}
	const arms = {}, J = g.userData.joints = { body, head };
	for (const s of [-1, 1]) {
		const a = joint(body, [s * 1.5, .75, 0], s < 0 ? p.armL : p.armR); arms[s] = a;
		box([.98, 1.2, .98], [0, -.35, 0], shirt, a); box([.94, .7, .94], [0, -1.05, 0], skin, a, .1); box([1.04, .56, 1.04], [0, -1.5, 0], glove, a, .18);
		const l = joint(body, [s * .5, -1, 0], s < 0 ? p.legL : p.legR); const k = joint(l, [0, -1, 0], s < 0 ? p.kneeL : p.kneeR);
		const S = s < 0 ? 'L' : 'R'; J['arm' + S] = a; J['leg' + S] = l; J['knee' + S] = k;
		box([.98, 1.2, .98], [0, -.5, 0], pants, l); box([.94, .6, .94], [0, -.35, 0], pants, k, .12); box([1.02, .56, 1.2], [0, -.74, -.1], o.boots || [230, 74, 60], k, .16);
	}
	if (o.tank) { for (const s of [-1, 1]) { const t = new THREE.Mesh(roundCylinder(1.9, .84, .3), smooth(o.tank)); t.rotation.z = Math.PI / 2; t.position.set(s * .46, .1, .95); t.castShadow = true; body.add(t); } box([1.5, .3, .5], [0, .2, .8], [60, 66, 84], body, .08); }
	g.updateMatrixWorld(true);
	if (o.tool) {
		const t = data.tools[o.tool], hold = joint(arms[o.hand || 1], [0, -1.6, 0], [-90, 0, 0]); const k = o.toolScale || 1; hold.scale.setScalar(k);
		for (const part of t.parts) if (!part.t) hold.add(place(mesh(part, material(part.m === 'Glass' ? 'SmoothPlastic' : part.m, part.c, 'clean', part.t), .08), part.f));
		g.userData.tip = () => { g.updateWorldMatrix(true, true); return hold.localToWorld(new V3(0, 0, t.tip)); };
	}
	if (o.at) g.position.set(...o.at); g.rotation.y = (o.yaw || 0) * rad; if (o.scale) g.scale.setScalar(o.scale);
	return g;
}

// moves a person that is already there
function pose(g, p) {
	const J = g.userData.joints; J.body.position.y = 3 + (p.lift || 0);
	for (const k in J) { const r = p[k] || [0, 0, 0]; J[k].rotation.set(r[0] * rad, r[1] * rad, r[2] * rad, 'YXZ'); }
}

// ---------------------------------------------------------------- water, foam, light
function sprite(map, pos, size, color = 0xffffff, alpha = 1, add = false, spin = 0) {
	const m = new THREE.SpriteMaterial({ map, color: col(color), opacity: alpha, transparent: true, depthWrite: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, toneMapped: false, rotation: spin });
	const s = new THREE.Sprite(m); s.position.copy(pos); s.scale.setScalar(size); if (add) m.userData.glow = true; return s;
}
const foamMat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .35, clearcoat: .6, envMapIntensity: .9, emissive: col('#9fc6e6'), emissiveIntensity: .22 });
const waterMat = new THREE.MeshPhysicalMaterial({ color: col('#bfeaff'), roughness: .05, clearcoat: 1, transparent: true, opacity: .85, envMapIntensity: 1.6, emissive: col('#58c8ff'), emissiveIntensity: .35 });
function foam(points, size, count, spread = 1) { // heaps of small balls around the points
	const o = new THREE.InstancedMesh(ballGeo, foamMat, points.length * count), m = new THREE.Matrix4(); let i = 0;
	for (const p of points) for (let k = 0; k < count; k++) { const s = size * rnd(.35, 1.15), q = size * spread; m.makeScale(s, s, s).setPosition(p.x + rnd(-q, q), p.y + rnd(-q, q), p.z + rnd(-q, q)); o.setMatrixAt(i++, m); }
	o.castShadow = o.receiveShadow = true; o.frustumCulled = false; return o;
}
// a lump of mud or moss on a surface: overlapping flat uneven balls, with drips running down
const lumps = Array.from({ length: 5 }, () => { const g = new THREE.IcosahedronGeometry(.5, 4), p = g.attributes.position, a = [rnd(6), rnd(6), rnd(6)], v = new V3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const k = 1 + .13 * Math.sin(v.x * 9 + a[0]) * Math.cos(v.y * 8 + a[1]) + .1 * Math.sin(v.z * 13 + a[2] + v.x * 5); p.setXYZ(i, v.x * k, v.y * k, v.z * k); } g.computeVertexNormals(); return g; });
const mudMats = new Map();
function splat(at, normal, r, c, clip, drip = .5) {
	const key = c + (clip ? clip.id : ''); if (!mudMats.has(key)) mudMats.set(key, new THREE.MeshStandardMaterial({ color: col(c), roughness: .78, map: wall, bumpMap: grime, bumpScale: .12, envMapIntensity: .5, clippingPlanes: clip ? clip.planes : [], clipShadows: !!clip }));
	const g = new THREE.Group(); g.position.copy(at); g.quaternion.setFromUnitVectors(new V3(0, 0, 1), normal);
	const blob = (x, y, w, h, t) => { const m = new THREE.Mesh(pick(lumps), mudMats.get(key)); m.position.set(x, y, 0); m.scale.set(w, h, t); m.rotation.z = rnd(6.28); m.castShadow = m.receiveShadow = true; g.add(m); return m; };
	blob(0, 0, r * 2, r * 1.7, r * .5); const n = 4 + rnd(4) | 0;
	for (let i = 0; i < n; i++) { const a = i / n * 6.28 + rnd(.7), s = r * rnd(.55, 1.15), q = r * rnd(.6, 1); blob(Math.cos(a) * q, Math.sin(a) * q, s, s * rnd(.8, 1.1), r * rnd(.22, .42)); }
	if (Math.abs(normal.y) < .5) for (let i = 0; i < 4; i++) if (rnd() < drip) { const x = rnd(-r, r) * .8, l = r * rnd(.8, 2.2), m = blob(x, -r * .5 - l / 2, r * rnd(.16, .3), l, r * .24); m.rotation.z = 0; const e = blob(x, -r * .5 - l, r * .34, r * .42, r * .3); e.rotation.z = 0; }
	return g;
}
// throws mud at the front of a robot inside the given window
function mud(target, box, count, size, colours, clip, avoid) {
	const ray = new THREE.Raycaster(), g = new THREE.Group(); let made = 0;
	for (let i = 0; i < count * 6 && made < count; i++) {
		const x = rnd(box[0], box[1]), y = rnd(box[2], box[3]); if (avoid && avoid(x, y)) continue;
		ray.set(new V3(x, y, 200), new V3(0, 0, -1)); const hit = ray.intersectObject(target, true)[0]; if (!hit) continue;
		const n = hit.face.normal.clone().transformDirection(hit.object.matrixWorld); if (n.z < .25) continue;
		g.add(splat(hit.point, n, rnd(size[0], size[1]), pick(colours), clip)); made++;
	}
	return g;
}
// the platform of a lift: rails, yellow and black stripes, a lamp. The top is at y 0.
function platform(w, d) {
	const g = new THREE.Group(), yellow = material('Metal', [255, 190, 30], 'clean'), dark = material('Metal', [48, 54, 68], 'clean');
	const box = (z, p, m, rx = 0) => { const o = new THREE.Mesh(roundBox(...z, .1), m); o.position.set(...p); o.rotation.x = rx; o.castShadow = o.receiveShadow = true; g.add(o); };
	box([w, .7, d], [0, -.35, 0], dark); for (const s of [-1, 1]) { box([w + .3, .5, .3], [0, -.2, s * d / 2], yellow); box([.3, .5, d], [s * w / 2, -.2, 0], yellow); }
	for (const x of [-1, 1]) for (const z of [-1, 1]) box([.35, 3.2, .35], [x * (w / 2 - .2), 1.5, z * (d / 2 - .2)], yellow);
	for (const y of [1.6, 3]) { for (const x of [-1, 1]) box([.26, .26, d], [x * (w / 2 - .2), y, 0], yellow); for (const z of [-1, 1]) box([w, .26, .26], [0, y, z * (d / 2 - .2)], yellow); }
	return g;
}
// a jet from a to b; drop = how much it bends down; width in studs
function jet(a, b, width = .5, drop = 0, splash = 1) {
	const g = new THREE.Group(), mid = a.clone().lerp(b, .5); mid.y += drop;
	const curve = new THREE.QuadraticBezierCurve3(a, mid, b), len = a.distanceTo(b), dir = b.clone().sub(a).normalize();
	const tube = (r0, r1, m) => { const n = 60, geo = new THREE.TubeGeometry(curve, n, 1, 14, false), p = geo.attributes.position; for (let i = 0; i <= n; i++) { const c = curve.getPointAt(i / n), r = (r0 + (r1 - r0) * i / n) * (1 + .18 * Math.sin(i * 1.7) + rnd(-.08, .08)); for (let k = 0; k <= 14; k++) { const j = i * 15 + k; p.setXYZ(j, c.x + (p.getX(j) - c.x) * r, c.y + (p.getY(j) - c.y) * r, c.z + (p.getZ(j) - c.z) * r); } } geo.computeVertexNormals(); return new THREE.Mesh(geo, m); };
	g.add(tube(width * .3, width * .95, waterMat));
	g.add(tube(width * .55, width * 1.9, new THREE.MeshBasicMaterial({ color: col('#8fdcff'), transparent: true, opacity: .3, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })));
	const n = Math.round(260 * splash), drops = new THREE.InstancedMesh(ballGeo, waterMat, n), m = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new V3(0, 1, 0);
	for (let i = 0; i < n; i++) {
		const flying = i < n * .3, s = width * rnd(.12, .5); let p, v;
		if (flying) { const t = rnd(.15, 1); p = curve.getPointAt(t); const w = width * (1 + t * 2.4); p.add(new V3(rnd(-w, w), rnd(-w, w), rnd(-w, w))); v = dir; }
		else { v = new V3(rnd(-1, 1), rnd(-.75, 1.1), rnd(-1, 1)).addScaledVector(dir, -.7).normalize(); p = b.clone().addScaledVector(v, width * splash * Math.pow(rnd(), .7) * 13); }
		q.setFromUnitVectors(up, v); m.compose(p, q, new V3(s, s * rnd(1, 2.6), s)); drops.setMatrixAt(i, m);
	}
	drops.frustumCulled = false; g.add(drops);
	for (let i = 0; i < 16 * splash; i++) g.add(sprite(dot, b.clone().addScaledVector(dir, -width * rnd(1, 6)).add(new V3(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)).multiplyScalar(width * splash * 5)), width * rnd(6, 14), '#e8f8ff', .3));
	return g;
}
function lights({ sun = [-.5, .8, .6], power = 2.4, color = '#fff3dc', sky = '#bfe4ff', ground = '#8a7a6a', fill = .9, rims = [], area = 60, target = [0, 0, 0] }) {
	const g = new THREE.Group(), d = new THREE.DirectionalLight(col(color), power), t = new V3(...target);
	d.position.copy(t).add(new V3(...sun).normalize().multiplyScalar(400)); d.target.position.copy(t); d.castShadow = true; d.shadow.mapSize.set(4096, 4096);
	Object.assign(d.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: 50, far: 900 }); d.shadow.bias = -.0005; d.shadow.normalBias = area / 500; d.shadow.radius = 3;
	g.add(d, d.target, new THREE.HemisphereLight(col(sky), col(ground), fill));
	for (const [dir, c, p] of rims) { const r = new THREE.DirectionalLight(col(c), p); r.position.copy(t).add(new V3(...dir).normalize().multiplyScalar(300)); r.target = d.target; g.add(r); }
	return g;
}
// reflections: a sky gradient with a few soft boxes
function reflections(top, middle, bottom, boxes = [[-60, 60, 60, 60, 4], [80, 20, 40, 40, 2]]) {
	const s = new THREE.Scene(), c = canvas(8, 256, (g, w, h) => { const k = g.createLinearGradient(0, 0, 0, h); k.addColorStop(0, top); k.addColorStop(.5, middle); k.addColorStop(.56, bottom); k.addColorStop(1, bottom); g.fillStyle = k; g.fillRect(0, 0, w, h); });
	s.add(new THREE.Mesh(new THREE.SphereGeometry(200, 24, 16), new THREE.MeshBasicMaterial({ map: texture(c), side: THREE.BackSide })));
	for (const [x, y, z, size, p] of boxes) { const b = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ color: new THREE.Color(p, p, p), side: THREE.DoubleSide })); b.position.set(x, y, z); b.lookAt(0, 0, 0); s.add(b); }
	const gen = new THREE.PMREMGenerator(renderer), e = gen.fromScene(s, .02).texture; gen.dispose(); return e;
}

// ---------------------------------------------------------------- taking the picture
const blacks = [0, 1, 2].map(() => new THREE.MeshBasicMaterial({ color: 0 })); // plain, instanced, instanced with colours (they cannot share one)
const black = o => blacks[o.isInstancedMesh ? (o.instanceColor ? 2 : 1) : 0];
const blackClip = new Map();
const copy = (w, h) => canvas(w, h, g => g.drawImage(renderer.domElement, 0, 0, w, h));
function shoot(w, h, { glow = .8, exposure = 1 } = {}) { // one layer: picture + light of the neon parts
	renderer.setPixelRatio(1); renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); renderer.toneMappingExposure = exposure;
	renderer.render(scene, camera); const c = copy(w, h); if (!glow) return c;
	const swapped = [];
	scene.traverse(o => { if (!o.material) return; if (o.isSprite ? !o.material.userData.glow : false) { o.visible = false; swapped.push([o, null]); return; } if (o.material.userData.glow || !o.isMesh) return; swapped.push([o, o.material]); const planes = o.material.clippingPlanes; if (o.material.transparent) { o.visible = false; return; } if (planes && planes.length) { if (!blackClip.has(planes)) blackClip.set(planes, new THREE.MeshBasicMaterial({ color: 0, clippingPlanes: planes, side: THREE.DoubleSide })); o.material = blackClip.get(planes); } else o.material = black(o); });
	const env = scene.environment; scene.environment = null; renderer.render(scene, camera); scene.environment = env;
	const light = copy(w, h); for (const [o, m] of swapped) { o.visible = true; if (m) o.material = m; }
	const g = c.getContext('2d'); g.globalCompositeOperation = 'lighter';
	for (const [r, a] of [[.004, .5], [.014, .55], [.045, .6]]) { g.filter = `blur(${Math.max(1, r * w)}px)`; g.globalAlpha = a * glow; g.drawImage(light, 0, 0); }
	g.filter = 'none'; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; return c;
}
// where a point lands on the picture: 0..1 from the left and from the top
function screen(p) { const v = p.clone().project(camera); return [(v.x + 1) / 2, (1 - v.y) / 2]; }
function reset() { while (scene.children.length) scene.remove(scene.children[0]); scene.fog = null; scene.environment = null; seed = 7; }
function aim(from, to, fov, roll = 0) { camera.position.set(...from); camera.fov = fov; camera.up.set(Math.sin(roll * rad), Math.cos(roll * rad), 0); camera.lookAt(...to); camera.updateMatrixWorld(true); }
async function save(c, name, type = 'image/png', q = .93) { const b = await new Promise(r => c.toBlob(r, type, q)); return `${name} ${(b.size / 1024).toFixed(0)} KB: ` + await (await fetch('/save?name=' + name, { method: 'POST', body: b })).text(); }

// ---------------------------------------------------------------- lettering
// big cartoon letters: gradient, dark outline, white edge, shadow, shine on the upper half
function lettering(g, text, x, y, size, { font = '"Luckiest Guy"', fill = ['#ffffff', '#8fe4ff', '#27a9ff'], ink = '#0c1b44', edge = '#ffffff', align = 'center', tilt = 0, space = 0, out = 1 } = {}) {
	g.save(); g.translate(x, y); g.rotate(tilt * rad); g.font = `${size}px ${font}`; g.textAlign = align; g.textBaseline = 'alphabetic'; g.lineJoin = 'round'; g.miterLimit = 2; if ('letterSpacing' in g) g.letterSpacing = space + 'px';
	g.shadowColor = 'rgba(4,10,30,.55)'; g.shadowBlur = size * .1; g.shadowOffsetY = size * .08;
	if (edge) { g.strokeStyle = edge; g.lineWidth = size * .3 * out; g.strokeText(text, 0, 0); g.shadowColor = 'transparent'; }
	g.strokeStyle = ink; g.lineWidth = size * .2 * out; g.strokeText(text, 0, 0); g.shadowColor = 'transparent'; g.save(); g.translate(0, size * .05); g.strokeText(text, 0, 0); g.restore();
	const k = g.createLinearGradient(0, -size * .74, 0, 0); fill.forEach((c, i) => k.addColorStop(i / (fill.length - 1), c)); g.fillStyle = k; g.fillText(text, 0, 0);
	g.globalCompositeOperation = 'source-atop'; g.restore();
}
