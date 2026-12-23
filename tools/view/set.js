// The film set for the pictures of the game page: the giant under its dust, the monsters, the lifts and the
// streets of the game (build/view/promo.json and lobby.json) with worn metal, fog and dark corners. Uses studio.js.
const AMBER = '#ffb45c', BONE = '#d9d2c1';

// ---------------------------------------------------------------- worn surfaces
const paintNoise = (size, seedCells, octaves, colour) => texture(canvas(size, size, (g, w, h) => { const a = noise(size, seedCells, octaves), b = noise(size, seedCells * 2 + 1, octaves), d = g.createImageData(w, h); for (let i = 0; i < w * h; i++) d.data.set([...colour(a[i], b[i]), 255], i * 4); g.putImageData(d, 0, 0); }), true);
const clump = paintNoise(512, 9, 5, (a, b) => { const v = 168 + (a - .5) * 74 + (b - .5) * 44 + rnd(-6, 6); return [v, v * .985, v * .95]; }); // dust and mud
const worn = paintNoise(512, 5, 6, (a, b) => { const v = 236 - Math.max(0, a - .52) * 260 - Math.max(0, b - .6) * 260 + rnd(-5, 5); return [v, v * .99, v * .965]; }); // paint with stains
{ const g = worn.image.getContext('2d'); for (let i = 0; i < 130; i++) { const x = rnd(512), y = rnd(512), a = rnd(6.28), l = rnd(6, 60); g.strokeStyle = rnd() < .5 ? `rgba(70,60,50,${rnd(.08, .34)})` : `rgba(255,255,255,${rnd(.1, .4)})`; g.lineWidth = rnd(.5, 1.6); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } }
const soot = texture(canvas(512, 512, g => { g.filter = 'saturate(.5) contrast(.9) brightness(.96)'; g.drawImage(grime.image, 0, 0); }), true); // rust and moss without the bright colours
const slabby = paintNoise(512, 4, 7, (a, b) => { const v = 150 + (a - .5) * 150 + rnd(-12, 12), k = Math.max(0, b - .58) * 170; return [v - k * .5, v - k * .55, v - k * .8]; }); // concrete
{ const g = slabby.image.getContext('2d'); g.strokeStyle = 'rgba(14,14,14,.6)'; for (let i = 0; i < 7; i++) { let x = rnd(512), y = rnd(512); g.lineWidth = rnd(.7, 2); g.beginPath(); g.moveTo(x, y); for (let j = 0; j < 14; j++) { x += rnd(-26, 26); y += rnd(-8, 26); g.lineTo(x, y); } g.stroke(); } }
// lays a texture on from three sides: nothing stretches and no two plates look the same.
// bump = depth of the relief, top = share of dust on faces that look up
const soft = new Map(); // the relief comes from a softened copy of the texture
const heightOf = map => { if (!soft.has(map)) soft.set(map, texture(canvas(512, 512, g => { g.filter = 'blur(3px)'; for (const x of [-512, 0, 512]) for (const y of [-512, 0, 512]) g.drawImage(map.image, x, y); }), true)); return soft.get(map); };
function onThreeSides(m, map, scale, gain, bump, top = 0, topColour = '#6d6550') {
	m.extensions = { derivatives: true };
	m.onBeforeCompile = s => {
		Object.assign(s.uniforms, { triMap: { value: map }, triSoft: { value: heightOf(map) }, triScale: { value: scale }, triGain: { value: gain }, triBump: { value: bump }, triTop: { value: top }, triTopColour: { value: col(topColour) } });
		s.vertexShader = 'varying vec3 vTriP; varying vec3 vTriN;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
			vec4 triP = vec4(transformed, 1.); vec3 triN = objectNormal;
			#ifdef USE_INSTANCING
				mat3 triM = mat3(instanceMatrix); triN = triM * (triN / vec3(dot(triM[0], triM[0]), dot(triM[1], triM[1]), dot(triM[2], triM[2]))); triP = instanceMatrix * triP;
			#endif
			vTriP = (modelMatrix * triP).xyz; vTriN = mat3(modelMatrix) * triN;`);
		s.fragmentShader = 'uniform sampler2D triMap, triSoft; uniform float triScale, triGain, triBump, triTop; uniform vec3 triTopColour; varying vec3 vTriP; varying vec3 vTriN;\n' + s.fragmentShader
			.replace('#include <map_fragment>', `vec3 triB = pow(abs(normalize(vTriN)), vec3(6.)); triB /= triB.x + triB.y + triB.z;
				vec2 triU = vTriP.zy * triScale, triV = vTriP.xz * triScale + .37, triW = vTriP.xy * triScale + .71;
				vec3 triC = texture2D(triMap, triU).rgb * triB.x + texture2D(triMap, triV).rgb * triB.y + texture2D(triMap, triW).rgb * triB.z;
				float triH = dot(texture2D(triSoft, triU).rgb * triB.x + texture2D(triSoft, triV).rgb * triB.y + texture2D(triSoft, triW).rgb * triB.z, vec3(.333)); diffuseColor.rgb *= pow(triC, vec3(2.2)) * triGain;
				if (triTop > 0.) diffuseColor.rgb = mix(diffuseColor.rgb, triTopColour * (.5 + triH), triTop * smoothstep(.35, .95, normalize(vTriN).y + (triH - .5) * .7));`)
			.replace('#include <normal_fragment_maps>', `vec2 triD = vec2(dFdx(triH), dFdy(triH)) * triBump; vec3 triX = dFdx(-vViewPosition), triY = dFdy(-vViewPosition);
				vec3 triR = cross(triY, normal), triS = cross(normal, triX); float triDet = dot(triX, triR) * (float(gl_FrontFacing) * 2. - 1.); normal = normalize(abs(triDet) * normal - sign(triDet) * (triD.x * triR + triD.y * triS));`);
	};
	return m;
}
const LOOKS = { // metalness, roughness, relief, reflections of the clean parts of the giant
	plate: [.3, .42, .1, 1], metal: [.75, .4, .1, 1], dark: [.6, .42, .08, .9], gold: [.65, .34, .1, 1.1], gearT: [.8, .28, .08, 1.2],
};
const planesOf = clip => ({ clippingPlanes: clip ? clip.planes : [], clipShadows: !!clip });
const key = (...a) => a.map(v => (v && v.id) || v).join('|');
const lit = (c, k = 1.25, clip) => keep(key('lit', c, k, clip), () => { const m = new THREE.MeshBasicMaterial({ ...planesOf(clip), color: col(c).multiplyScalar(k), toneMapped: false, fog: false }); m.userData.glow = true; return m; });
const old = (c, clip, k = 1.5) => keep(key('old', c, clip, k), () => onThreeSides(new THREE.MeshStandardMaterial({ ...planesOf(clip), color: col(c), roughness: .97, metalness: .05, envMapIntensity: .35 }), soot, .042, k, 1.2, .55, '#7d745e'));
const fresh = (tone, c, clip) => keep(key('fresh', tone, c, clip), () => { const l = LOOKS[tone] || LOOKS.metal; return onThreeSides(new THREE.MeshStandardMaterial({ ...planesOf(clip), color: col(c), metalness: l[0], roughness: l[1], envMapIntensity: l[3] }), worn, .05, 1.22, l[2]); });
const irisMap = texture(canvas(512, 512, (g, w) => { // an amber lens with rings of glass
	const k = g.createRadialGradient(256, 256, 0, 256, 256, 256); [[0, '#fff6dc'], [.16, '#ffe3a0'], [.34, '#ffbf58'], [.62, '#ff9c2e'], [.86, '#d9701a'], [1, '#7c370c']].forEach(c => k.addColorStop(...c)); g.fillStyle = k; g.fillRect(0, 0, w, w);
	for (const [r, l, a] of [[92, 5, .28], [150, 3, .22], [196, 9, .3], [236, 5, .35]]) { g.strokeStyle = `rgba(90,34,4,${a})`; g.lineWidth = l; g.beginPath(); g.arc(256, 256, r, 0, 7); g.stroke(); }
	g.strokeStyle = 'rgba(255,240,205,.16)'; g.lineWidth = 2; for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2; g.beginPath(); g.moveTo(256 + Math.cos(a) * 156, 256 + Math.sin(a) * 156); g.lineTo(256 + Math.cos(a) * 190, 256 + Math.sin(a) * 190); g.stroke(); }
}));
const iris = (clip, k) => keep(key('iris', clip, k), () => { const m = new THREE.MeshBasicMaterial({ ...planesOf(clip), map: irisMap, color: new THREE.Color(k * 1.15, k * 1.1, k * 1.05), toneMapped: false, fog: false }); m.userData.glow = true; return m; });
const glassy = clip => keep(key('glassy', clip), () => new THREE.MeshStandardMaterial({ ...planesOf(clip), color: col('#1a120b'), roughness: .16, metalness: .2, envMapIntensity: 1.6 })); // a lens that sleeps
const dusty = (c, clip) => keep(key('dusty', c, clip), () => onThreeSides(new THREE.MeshStandardMaterial({ ...planesOf(clip), color: col(c), roughness: 1, metalness: 0, envMapIntensity: .25 }), clump, .12, 1.5, 1.1));
const stone = (c, k = 1.7, metal = 0, rough = .92) => keep(key('stone', c, k, metal, rough), () => onThreeSides(new THREE.MeshStandardMaterial({ color: col(c), roughness: rough, metalness: metal, envMapIntensity: .5 }), slabby, .035, k, .5));
const skinOf = (material, c) => keep(key('skin', material, c), () => { // the monsters
	if (material === 'Neon') return lit(c, 1.7);
	const [map, scale, gain, bump, rough, metal, env] = { CorrodedMetal: [grime, .09, 1.9, .5, .8, .35, .6], Metal: [slabby, .09, 1.8, .2, .5, .6, .8], Fabric: [clump, .16, 1.7, .5, .96, 0, .3], Leather: [clump, .12, 1.7, .4, .6, .05, .5], Wood: [slabby, .1, 1.8, .3, .8, 0, .4] }[material] || (c[0] > 200 ? [worn, .12, 1.12, .04, .3, 0, .8] : [slabby, .08, 1.8, .1, .5, .1, .7]);
	return onThreeSides(new THREE.MeshStandardMaterial({ color: col(c), roughness: rough, metalness: metal, envMapIntensity: env }), map, scale, gain, bump);
});

// ---------------------------------------------------------------- things of the game
const many = (geo, m, list) => { const o = new THREE.InstancedMesh(geo, m, list.length); list.forEach((p, i) => { o.setMatrixAt(i, p.at ? p.at : matrix(p.f).scale(new V3(...p.z))); o.setColorAt(i, col(p.c)); }); o.castShadow = o.receiveShadow = !m.transparent && m.type !== 'MeshBasicMaterial'; o.frustumCulled = false; return o; };
const grit = [0, 1, 2].map(() => { const g = new THREE.IcosahedronGeometry(.5, 1), p = g.attributes.position, m = new Map(); for (let i = 0; i < p.count; i++) { const id = [p.getX(i), p.getY(i), p.getZ(i)].map(v => v.toFixed(3)).join(); if (!m.has(id)) m.set(id, rnd(.7, 1.15)); const k = m.get(id); p.setXYZ(i, p.getX(i) * k, p.getY(i) * k, p.getZ(i) * k); } g.computeVertexNormals(); return g; });
const stud = new THREE.SphereGeometry(.5, 10, 8);
const softBox = roundBox(1, 1, 1, .07).clone(), sharpBox = roundBox(1, 1, 1, .018).clone(), rod = new THREE.CylinderGeometry(.5, .5, 1, 24).rotateZ(Math.PI / 2);
// a heap of parts of the map: rows { s, m, c, t, z, f }
function town(rows, { neon = 1, gain = 1.7, dim = 1, dry = 0 } = {}) { // dry = how much the colours of flowers and leaves fade
	if (dry) rows = rows.map(d => { if (d.m === 'Neon') return d; const [r, g, b] = d.c, y = r * .3 + g * .59 + b * .11, warm = r >= g && g >= b, k = warm ? dry * .3 : dry; return { ...d, c: [r + (y * 1.02 - r) * k, g + (y - g) * k, b + (y * .92 - b) * k] }; });
	const groups = new Map(), g = new THREE.Group(), geo = [new THREE.BoxGeometry(1, 1, 1), ballGeo, rod, wedgeGeo, wedgeGeo];
	for (const p of rows) { const k = [p.s, p.m === 'Neon' ? 'neon' : p.m === 'Glass' ? 'glass' : /Metal|Diamond/.test(p.m) ? 'metal' : 'rough', Math.round((p.t || 0) * 5) / 5].join('|'); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(p); }
	for (const [k, list] of groups) {
		const [s, kind, t] = k.split('|'), o = { transparent: +t > 0, opacity: 1 - t, depthWrite: +t === 0 }; let m;
		if (kind === 'neon') { m = new THREE.MeshBasicMaterial({ ...o, color: new THREE.Color(neon, neon, neon), toneMapped: false }); m.userData.glow = true; }
		else m = onThreeSides(new THREE.MeshStandardMaterial({ ...o, color: new THREE.Color(dim, dim, dim), roughness: kind === 'glass' ? .2 : kind === 'metal' ? .6 : .95, metalness: kind === 'metal' ? .4 : 0, envMapIntensity: kind === 'glass' ? 1 : .5 }), kind === 'metal' ? soot : slabby, kind === 'metal' ? .06 : .035, gain, kind === 'glass' ? 0 : .5);
		g.add(many(geo[s], m, list));
	}
	return g;
}
// rows of a scene that was saved by scene.luau
const rowsOf = d => d.parts.map(p => ({ s: Math.min(p[0], 3), m: d.materials[p[1]], c: [p[2], p[3], p[4]], t: p[5], z: [p[6], p[7], p[8]], f: p.slice(9) }));
// the map without the things that stand around a point [x, z] (the ground stays)
const clear = (rows, [x, z], r) => rows.filter(d => d.f[1] < .8 || Math.hypot(d.f[0] - x, d.f[2] - z) - Math.max(d.z[0], d.z[2]) * .4 > r);
const bevel = z => Math.min(.5, Math.min(...z) * .16);
// The giant. dust(at, zone): is this patch still there? (at = [x, y, z] of its place);
// tone(at, p): 'dirty' | 'clean' | 'both' (cut along the planes `cut`). eye: colour of a sleeping eye;
// paint(at): another colour for the dust
function titan(data, pose, { dust = () => false, tone = () => 'clean', cut, thick = 1.5, eye, power = 1.5, moss = true, paint, crust = 5, rivets = true, mud, shine = 1 } = {}) {
	const g = new THREE.Group(), at = data.giantPoses[pose], slabs = [], tiles = [];
	data.giant.forEach((p, i) => {
		const t = tone(at[i], p);
		for (const l of t === 'both' ? ['dirty', 'clean'] : [t]) {
			const clip = t === 'both' ? cut[l] : undefined, z = p.z;
			if (p.kind === 'fixed' && l !== 'clean' || p.kind === 'socket' && (l !== 'dirty' || eye)) continue;
			const glow = p.kind === 'accent' || p.kind === 'eye' || p.tone === 'core' || p.tone === 'cell';
			const m = l === 'dirty' ? (p.kind === 'eye' ? (eye ? lit(eye, 1.4, clip) : mud ? dusty(mud, clip) : glassy(clip)) : p.kind === 'socket' ? old([70, 58, 46], clip) : old(p.dirty.c, clip)) : glow ? lit(p.clean.c, power, clip) : fresh(p.tone, p.clean.c, clip);
			g.add(place(mesh({ s: p.s, z }, m, bevel(z)), at[i]));
			if (p.kind === 'eye' && (l === 'clean' || eye)) { const d = new THREE.Mesh(new THREE.CircleGeometry(z[1] * .47, 64), iris(clip, l === 'clean' ? shine : .5)); d.rotation.y = -Math.PI / 2; d.position.x = -z[0] / 2 - .04; const k = new THREE.Group(); k.add(d); g.add(place(k, at[i])); }
		}
	});
	for (const d of data.dirt) {
		const base = matrix(at[d.p]), here = new V3(...d.slabs[0].f.slice(0, 3)).applyMatrix4(base).toArray();
		if (dust(here, d.zone, d)) for (const s of d.slabs) { const z = [s.z[0] * thick, s.z[1], s.z[2]]; slabs.push({ c: paint ? paint(here, s.c) : s.c, at: base.clone().multiply(matrix(s.f)).multiply(new THREE.Matrix4().makeTranslation(s.z[0] * (thick - 1) / 2, 0, 0)).scale(new V3(...z)) }); }
		else tiles.push({ c: data.giant[d.p].clean.c, at: base.clone().multiply(matrix(d.tile.f)).scale(new V3(.22, d.tile.z[1] * .97, d.tile.z[2] * .97)) });
	}
	if (slabs.length) { // the dust and the crumbs that stick to it
		g.add(many(softBox, dusty('#ffffff'), slabs)); const bits = [[], [], []], q = new THREE.Quaternion(), e = new THREE.Euler();
		for (const s of slabs) for (let i = 0; i < crust; i++) { const k = rnd(.12, .5) * (rnd() < .12 ? 1.9 : 1), p = new V3(.5 + rnd(-.1, .06), rnd(-.54, .54), rnd(-.54, .54)).applyMatrix4(s.at), v = rnd(.72, 1.2); bits[i % 3].push({ c: s.c.map(c => Math.min(255, c * v)), at: new THREE.Matrix4().compose(p, q.setFromEuler(e.set(rnd(6), rnd(6), rnd(6))), new V3(k, k * rnd(.5, 1), k * rnd(.6, 1.2))) }); }
		bits.forEach((l, i) => l.length && g.add(many(grit[i], dusty('#ffffff'), l)));
	}
	if (tiles.length && rivets) { const l = []; for (const t of tiles) { const sy = t.at.getMaxScaleOnAxis(), v = new V3(), s = new V3(), q = new THREE.Quaternion(); t.at.decompose(v, q, s); for (const a of [-1, 1]) for (const b of [-1, 1]) l.push({ c: t.c.map(c => c * .62), at: new THREE.Matrix4().compose(new V3(.11, a * (s.y / 2 - .42), b * (s.z / 2 - .42)).applyQuaternion(q).add(v), q, new V3(.16, .3, .3)) }); } g.add(many(stud, fresh('metal', '#ffffff'), l)); }
	if (tiles.length) g.add(many(sharpBox, keep('tiles', () => onThreeSides(new THREE.MeshStandardMaterial({ color: 0xffffff, metalness: .5, roughness: .3, envMapIntensity: 1.25 }), worn, .05, 1.35, .1)), tiles));
	if (moss) { const green = data.moss.filter(d => dust(new V3(...d.f.slice(0, 3)).applyMatrix4(matrix(at[d.p])).toArray(), 0, d)).map(d => ({ c: d.c, at: matrix(at[d.p]).multiply(matrix(d.f)).scale(new V3(...d.z)) })); if (green.length) g.add(many(softBox, dusty('#ffffff'), green)); }
	return g;
}
function monster(data, id, pose, { skip, tint = 1, paint = c => c } = {}) {
	const d = data.monsters[id], g = new THREE.Group();
	d.parts.forEach((p, i) => { if (p.t > .95 || skip && skip(p, i)) return; const c = p.m === 'Neon' ? p.c : paint(p.c).map(v => Math.min(255, v * tint)); const m = p.t ? new THREE.MeshStandardMaterial({ color: col(c), transparent: true, opacity: 1 - p.t, roughness: .2, depthWrite: false }) : skinOf(p.m, c); g.add(place(mesh(p, m, Math.min(.4, Math.min(...p.z) * .16)), d.poses[pose][i])); });
	g.eyes = () => { g.updateWorldMatrix(true, true); return d.parts.map((p, i) => p.eye ? new V3(...d.poses[pose][i].slice(0, 3)).applyMatrix4(g.matrixWorld) : 0).filter(Boolean); };
	return g;
}
// two planes that cut the world along a leaning line through (x, y): the left side and the right side
function cutAt(x, y, lean) { const n = new V3(Math.cos(lean * rad), Math.sin(lean * rad), 0), p = new V3(x, y, 0), id = [x, y, lean].join(); return { left: { id: 'left' + id, planes: [new THREE.Plane().setFromNormalAndCoplanarPoint(n.clone().negate(), p)] }, right: { id: 'right' + id, planes: [new THREE.Plane().setFromNormalAndCoplanarPoint(n, p)] }, side: a => (a[0] - x) * n.x + (a[1] - y) * n.y }; }
// a worker in dark overalls with a broom; o as for person()
function worker(data, o) {
	const m = person(data, { hat: [255, 170, 62], shirt: [66, 76, 82], pants: [44, 51, 57], skin: [226, 178, 140], glove: [214, 206, 188], boots: [30, 32, 36], ...o });
	const cloth = new Map(); m.traverse(q => { if (!q.isMesh || !q.material.isMeshPhysicalMaterial) return; const id = q.material.uuid; if (!cloth.has(id)) { const n = onThreeSides(new THREE.MeshStandardMaterial({ color: q.material.color.clone(), roughness: .72, metalness: 0, envMapIntensity: .6 }), clump, .9, 1.75, .06); cloth.set(id, n); } q.material = cloth.get(id); });
	if (o.broom) { const hand = m.userData.joints[o.broom === 'L' ? 'armL' : 'armR'], b = broom(1); b.position.set(0, -1.6, 0); b.rotation.set(-90 * rad, 0, 0); if (o.hold) b.rotation.set(...o.hold.map(v => v * rad)); hand.add(b); m.userData.brush = () => { m.updateWorldMatrix(true, true); return b.localToWorld(new V3(0, 0, -4.6)); }; }
	return m;
}
// a wide broom: the handle runs along Z, the bristles look to -Z
function broom(k = 1) {
	const g = new THREE.Group(), wood = skinOf('Wood', [186, 126, 70]), b = new THREE.Group(); g.add(b); g.scale.setScalar(k);
	const stick = new THREE.Mesh(new THREE.CylinderGeometry(.17, .17, 6.2, 14), wood); stick.rotation.x = Math.PI / 2; stick.position.z = -.9; const head = new THREE.Mesh(roundBox(2.9, .62, .62, .12), wood); head.position.z = -4; const tie = new THREE.Mesh(roundBox(.7, .74, .74, .1), skinOf('Metal', [70, 76, 80])); tie.position.z = -3.9; b.add(stick, head, tie);
	const hair = [new THREE.CylinderGeometry(.05, .07, 1, 5), skinOf('Fabric', [232, 222, 198])], n = 26, m = 6, o = new THREE.InstancedMesh(...hair, n * m), q = new THREE.Matrix4(), e = new THREE.Euler(); for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const x = (i / (n - 1) - .5) * 2.7, y = (j / (m - 1) - .5) * .46; q.makeRotationFromEuler(e.set(Math.PI / 2 + y * .5 + rnd(-.08, .08), 0, -x * .16 + rnd(-.1, .1))).setPosition(x * 1.05, y * 1.15, -4.7 + rnd(-.06, .06)); o.setMatrixAt(i * m + j, q); }
	b.add(o); b.traverse(v => { v.castShadow = v.receiveShadow = true; }); return g;
}
// crumbs of dust that fly away from a point
function crumbs(at, n, reach, size, dir = [0, -.3, 1], colours = ['#6b5c44', '#57492f', '#7d6d50', '#4c5230']) { const groups = colours.map(c => []), v = new V3(...dir); for (let i = 0; i < n; i++) { const p = new V3(rnd(-1, 1), rnd(-1, 1), rnd(-1, 1)).normalize().add(v).multiplyScalar(reach * Math.pow(rnd(), 1.5)).add(at), s = size * rnd(.25, 1.2) * (rnd() < .1 ? 1.8 : 1); groups[i % colours.length].push({ c: [255, 255, 255], at: new THREE.Matrix4().compose(p, new THREE.Quaternion().setFromEuler(new THREE.Euler(rnd(6), rnd(6), rnd(6))), new V3(s, s * rnd(.6, 1), s * rnd(.6, 1))) }); } groups.forEach((l, i) => scene.add(many(lumps[i % lumps.length], dusty(colours[i]), l))); }
// the point of the scene that is seen at (x, y) of the picture (0..1), a little closer to the camera
function seen(x, y, w, h) { camera.aspect = w / h; camera.updateProjectionMatrix(); scene.updateMatrixWorld(true); const r = new THREE.Raycaster(); r.setFromCamera({ x: x * 2 - 1, y: 1 - y * 2 }, camera); const k = r.intersectObjects(scene.children, true).find(k => k.object.isMesh && !k.object.material.transparent); return k ? k.point.clone().addScaledVector(r.ray.direction, -1.5) : new V3(); }
const glints = list => { for (const [x, y, z, k, a = .95, c = '#fff1d6'] of list) scene.add(sprite(star, new V3(x, y, z), k, c, a, true)); };
// a lift of the game with its platform at height y (the feet of the riders)
function lift(data, zone, y, { tower = true, skip = () => false } = {}) { const l = data.lifts[zone - 1], g = new THREE.Group(); if (tower) g.add(town(l.still, { neon: 1.1 })); const p = town(l.rides.filter(d => !skip(d)), { neon: .9 }); p.position.y = y - 1.6; g.add(p); return g; }

// ---------------------------------------------------------------- light and air
const lamp = (c, power, at, reach, shadow) => { const l = new THREE.PointLight(col(c), power, reach, 1.6); l.position.set(...at); if (shadow) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.004; } scene.add(l); return l; };
function torch(c, power, from, to, angle, reach = 400, soft = .6) { const l = new THREE.SpotLight(col(c), power, reach, angle * rad, soft, 1); l.position.set(...from); l.target.position.set(...to); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -.0006; l.shadow.normalBias = .1; scene.add(l, l.target); return l; }
function sunlight(c, power, from, at, area) { const l = new THREE.DirectionalLight(col(c), power), t = new V3(...at); l.position.copy(t).add(new V3(...from).normalize().multiplyScalar(400)); l.target.position.copy(t); l.castShadow = true; l.shadow.mapSize.set(4096, 4096); Object.assign(l.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: 20, far: 900 }); l.shadow.bias = -.0005; l.shadow.normalBias = area / 450; scene.add(l, l.target); return l; }
const air = (top, middle, bottom, power, ground = '#1a1714', boxes) => { scene.environment = reflections(top, middle, bottom, boxes || [[-60, 70, 60, 50, 1.6], [90, 40, -40, 40, 1.1]]); scene.add(new THREE.HemisphereLight(col(top), col(ground), power)); };
const fogOf = (c, k) => { scene.fog = new THREE.FogExp2(col(c), k); };
const shaftMap = texture(canvas(64, 256, (g, w, h) => { const k = g.createLinearGradient(0, 0, 0, h); k.addColorStop(0, 'rgba(255,255,255,.9)'); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h); }));
function shaft(from, to, r, c, a = .16, r0 = .25) { // a visible cone of light
	const A = new V3(...from), B = new V3(...to), l = A.distanceTo(B);
	for (const s of [1, .72, .45]) { const o = new THREE.Mesh(new THREE.CylinderGeometry(r0, r * s, l, 40, 1, true), new THREE.MeshBasicMaterial({ map: shaftMap, color: col(c), transparent: true, opacity: a, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false })); o.position.copy(A).lerp(B, .5); o.quaternion.setFromUnitVectors(new V3(0, 1, 0), A.clone().sub(B).normalize()); scene.add(o); }
}
const spread = (n, area, f) => { for (let i = 0; i < n; i++) f(new V3(rnd(area[0], area[1]), rnd(area[2], area[3]), rnd(area[4], area[5]))); };
const mist = (n, area, size, c, a) => spread(n, area, p => scene.add(sprite(dot, p, size * rnd(.6, 1.4), c, a * rnd(.5, 1))));
const motes = (n, area, c = '#ffe6bf', s = .12) => spread(n, area, p => scene.add(sprite(dot, p, s * rnd(.5, 2), c, rnd(.25, .8), true)));

// dark corners: the depth of the picture tells where light cannot get in. Darkens the canvas c.
const quad = { scene: new THREE.Scene(), camera: new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), depth: new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }) };
quad.mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
	extensions: { derivatives: true }, transparent: true, depthTest: false, depthWrite: false, blending: THREE.NoBlending,
	uniforms: { tDepth: { value: null }, proj: { value: new THREE.Matrix4() }, back: { value: new THREE.Matrix4() }, texel: { value: new THREE.Vector2() }, radius: { value: 5 }, force: { value: 1 }, fogK: { value: 0 } },
	vertexShader: 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }',
	fragmentShader: `varying vec2 vUv; uniform sampler2D tDepth; uniform mat4 proj, back; uniform vec2 texel; uniform float radius, force, fogK;
		vec3 at(vec2 uv) { vec4 v = back * vec4(uv * 2. - 1., texture2D(tDepth, uv).r * 2. - 1., 1.); return v.xyz / v.w; }
		void main() {
			if (texture2D(tDepth, vUv).r > .999999) { gl_FragColor = vec4(0.); return; }
			vec3 p = at(vUv), l = p - at(vUv - vec2(texel.x, 0.)), r = at(vUv + vec2(texel.x, 0.)) - p, d = p - at(vUv - vec2(0., texel.y)), u = at(vUv + vec2(0., texel.y)) - p;
			vec3 n = normalize(cross(abs(l.z) < abs(r.z) ? l : r, abs(d.z) < abs(u.z) ? d : u));
			float a0 = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898, 78.233))) * 43758.5453) * 6.2832, sum = 0.;
			for (int i = 0; i < 28; i++) {
				float f = (float(i) + .5) / 28., a = a0 + float(i) * 2.39996, s = sqrt(f) * radius;
				vec2 o = vec2(cos(a) * proj[0][0], sin(a) * proj[1][1]) * s * .5 / -p.z; vec3 q = at(vUv + o) - p; float k = length(q);
				sum += max(0., dot(n, q) / (k + .0001) - .08) * smoothstep(radius * 1.6, 0., k);
			}
			float dark = clamp(sum / 28. * force * 2.6, 0., .92) * exp(-pow(fogK * -p.z, 2.)); gl_FragColor = vec4(0., 0., 0., dark);
		}`,
})); quad.mesh.frustumCulled = false; quad.scene.add(quad.mesh);
function corners(c, w, h, radius = 5, force = 1) {
	const rt = new THREE.WebGLRenderTarget(w, h, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); rt.depthTexture = new THREE.DepthTexture(w, h, THREE.UnsignedIntType); rt.depthTexture.format = THREE.DepthFormat;
	const hidden = []; scene.traverse(o => { if (o.visible && o.material && (o.isSprite || o.material.transparent || o.material.depthWrite === false)) { o.visible = false; hidden.push(o); } });
	const fog = scene.fog, env = scene.environment, sh = renderer.shadowMap.enabled; scene.fog = null; scene.environment = null; renderer.shadowMap.enabled = false; scene.overrideMaterial = quad.depth;
	renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, camera); scene.overrideMaterial = null; scene.fog = fog; scene.environment = env; renderer.shadowMap.enabled = sh; for (const o of hidden) o.visible = true;
	const u = quad.mesh.material.uniforms; u.tDepth.value = rt.depthTexture; u.proj.value.copy(camera.projectionMatrix); u.back.value.copy(camera.projectionMatrixInverse); u.texel.value.set(1 / w, 1 / h); u.radius.value = radius; u.force.value = force; u.fogK.value = fog ? fog.density : 0;
	renderer.setRenderTarget(null); renderer.setSize(w, h, false); renderer.render(quad.scene, quad.camera); const a = copy(w, h); rt.dispose(); rt.depthTexture.dispose();
	const g = c.getContext('2d'); g.globalCompositeOperation = 'source-atop'; g.filter = 'blur(1.6px)'; g.drawImage(a, 0, 0); g.filter = 'none'; g.globalCompositeOperation = 'source-over'; return c;
}
// one finished layer: picture, dark corners, light of the neon parts
function layer(w, h, { glow = .8, exposure = 1.3, radius = 5, force = 1 } = {}) {
	const c = shoot(w, h, { glow: 0, exposure }); if (force) corners(c, w, h, radius, force); if (!glow) return c;
	const full = shoot(w, h, { glow, exposure, only: true }), g = c.getContext('2d'); g.globalCompositeOperation = 'lighter'; g.drawImage(full, 0, 0); g.globalCompositeOperation = 'source-over'; return c;
}

// ---------------------------------------------------------------- finishing
function shade(g, w, h, a, c = '6,8,9', x = .5, y = .48) { const k = g.createRadialGradient(w * x, h * y, h * .3, w * x, h * y, Math.hypot(w, h) * .62); k.addColorStop(0, `rgba(${c},0)`); k.addColorStop(1, `rgba(${c},${a})`); g.fillStyle = k; g.fillRect(0, 0, w, h); }
function grain(g, w, h, n) { const d = g.getImageData(0, 0, w, h), p = d.data; for (let i = 0; i < p.length; i += 4) { const v = (Math.random() - .5) * n; p[i] += v; p[i + 1] += v; p[i + 2] += v; } g.putImageData(d, 0, 0); }
// slow clouds on the sky and a soft light at (x, y): both are parts of the picture's size
const cloudMap = (() => { const a = noise(256, 3, 6); return canvas(256, 256, g => { const d = g.createImageData(256, 256); for (let i = 0; i < 65536; i++) { const v = Math.max(0, Math.min(1, (a[i] - .36) * 2.6)); d.data.set([255, 255, 255, v * 255], i * 4); } g.putImageData(d, 0, 0); }); })();
function sky(g, w, h, colours, { x = .6, y = .3, r = .5, light = '150,172,164', a = .5, clouds = .12 } = {}) { wash(g, w, h, ...colours); g.save(); g.globalAlpha = clouds; g.imageSmoothingQuality = 'high'; g.drawImage(cloudMap, 0, 0, 256, 120, 0, 0, w, h * .75); g.globalAlpha = clouds * .8; g.drawImage(cloudMap, 40, 100, 200, 90, -w * .1, -h * .04, w * 1.2, h * .9); g.restore(); const k = g.createRadialGradient(w * x, h * y, 0, w * x, h * y, w * r); k.addColorStop(0, `rgba(${light},${a})`); k.addColorStop(.45, `rgba(${light},${a * .4})`); k.addColorStop(1, `rgba(${light},0)`); g.fillStyle = k; g.fillRect(0, 0, w, h); }
const wash = (g, w, h, ...c) => { const k = g.createLinearGradient(0, 0, 0, h); c.forEach((v, i) => k.addColorStop(c.length < 2 ? 0 : i / (c.length - 1), v)); g.fillStyle = k; g.fillRect(0, 0, w, h); };
// big quiet letters, worn like a stencil on concrete
function title(g, s, x, y, size, { c = BONE, align = 'left', space = 0, wear = .5, weight = 900, shadow = .75 } = {}) {
	const W = g.canvas.width, H = g.canvas.height, put = t => { t.font = `${weight} ${size}px Montserrat`; t.textAlign = align; t.textBaseline = 'alphabetic'; if ('letterSpacing' in t) t.letterSpacing = space + 'px'; t.fillText(s, x, y); };
	const t = canvas(W, H, k => { k.fillStyle = c; put(k); if (wear) { k.globalCompositeOperation = 'destination-out'; const a = noise(256, 6, 6); const m = canvas(256, 256, q => { const d = q.createImageData(256, 256); for (let i = 0; i < 65536; i++) d.data[i * 4 + 3] = Math.max(0, Math.min(1, (a[i] - .62) * 14)) * 255 * wear; q.putImageData(d, 0, 0); }); k.fillStyle = k.createPattern(m, 'repeat'); k.fillRect(0, 0, W, H); } });
	g.save(); g.shadowColor = `rgba(0,0,0,${shadow})`; g.shadowBlur = size * .28; g.shadowOffsetY = size * .03; g.drawImage(t, 0, 0); g.shadowBlur = size * .06; g.drawImage(t, 0, 0); g.restore();
}
