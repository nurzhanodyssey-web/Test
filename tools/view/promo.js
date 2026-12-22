// The pictures of the game page: await make('icon') saves build/view/icon.png and so on.
let data;
const DIRT = [[122, 74, 38], [104, 62, 34], [146, 92, 48], [92, 118, 46], [110, 136, 58], [84, 66, 48]];
const show = c => { const o = document.getElementById('out'); o.innerHTML = ''; o.append(c); return c; };

// sun rays from a point, for backgrounds
function rays(g, w, h, x, y, n, a, b, alpha) {
	g.save(); g.translate(x, y); g.fillStyle = a; g.globalAlpha = alpha; const R = Math.hypot(w, h);
	for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2 + .08; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, R, t, t + Math.PI / n); g.closePath(); g.fill(); }
	g.restore(); const k = g.createRadialGradient(x, y, 0, x, y, R * .62); k.addColorStop(0, b); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h);
}
function vignette(g, w, h, a = .45, c = '6,14,44') { const k = g.createRadialGradient(w / 2, h * .48, Math.min(w, h) * .42, w / 2, h / 2, Math.hypot(w, h) * .56); k.addColorStop(0, `rgba(${c},0)`); k.addColorStop(1, `rgba(${c},${a})`); g.fillStyle = k; g.fillRect(0, 0, w, h); }

// half dirty, half clean: the border is a leaning plane through (x, y)
function halves(pose, x, y, lean, opts = {}) {
	const n = new V3(Math.cos(lean * rad), Math.sin(lean * rad), 0), p = new V3(x, y, 0);
	const clean = { id: 'clean' + x + lean, planes: [new THREE.Plane().setFromNormalAndCoplanarPoint(n, p)] }, dirty = { id: 'dirty' + x + lean, planes: [new THREE.Plane().setFromNormalAndCoplanarPoint(n.clone().negate(), p)] };
	const a = giant(data, pose, 'dirty', dirty, { dirt: DIRT, ...opts }), b = giant(data, pose, 'clean', clean, opts);
	scene.add(a, b); scene.updateMatrixWorld(true);
	return { a, b, x: yy => x - (yy - y) * Math.tan(lean * rad) };
}
// points on the front of the robot along the border
function seam(h, y0, y1, step, wobble = .5) {
	const ray = new THREE.Raycaster(), list = [];
	for (let y = y0; y <= y1; y += step) { const x = h.x(y) + Math.sin(y * 1.9) * wobble; ray.set(new V3(x, y, 200), new V3(0, 0, -1)); const hit = ray.intersectObject(h.b, true)[0]; if (hit) list.push(hit.point); }
	return list;
}

let W2 = 1920, H2 = 1080;
const board = p => p.f[0] > -31.6 && p.f[0] < -16 && p.f[2] > 75 && p.f[2] < 90 && p.f[1] > 1.6 && !/Grass/.test(p.m); // the info screen: only its posts would be left
const tall = p => p.f[1] + p.z[1] / 2 > 9 || Math.max(...p.z) > 60 && p.f[1] > 4 || board(p); // houses and other high things
function floor() { const o = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshStandardMaterial({ color: col('#9a93a0'), roughness: .9 })); o.rotation.x = -Math.PI / 2; o.position.y = -.05; o.receiveShadow = true; return o; } // under everything, for cameras that look over the edge of the map
function sky(g, w, h, colours) { const s = g.createLinearGradient(0, 0, 0, h * .92); colours.forEach((c, i) => s.addColorStop(i / (colours.length - 1), c)); g.fillStyle = s; g.fillRect(0, 0, w, h); }
function car(at, turn, c) { // like the cars the Hunter throws in the game
	const g = new THREE.Group(), add = (z, p, k, m = 'Metal') => { const o = new THREE.Mesh(roundBox(...z, .3), material(m, k, 'clean')); o.position.set(...p); o.castShadow = true; g.add(o); };
	add([6, 2, 12], [0, 0, 0], c); add([5.2, 1.9, 6], [0, 1.8, .8], c.map(v => v * .75)); add([5.4, 1.1, 5], [0, 1.9, .8], [26, 32, 46], 'Glass'); for (const x of [-1, 1]) for (const z of [-3.7, 3.7]) { const o = new THREE.Mesh(roundCylinder(1, 2.4, .2), material('Plastic', [26, 26, 32], 'clean')); o.position.set(x * 2.9, -.9, z); o.castShadow = true; g.add(o); } for (const x of [-1.9, 1.9]) add([1.2, .5, .2], [x, .1, -6], [255, 240, 190], 'Neon');
	g.position.set(...at); g.rotation.set(...turn); scene.add(g);
}
function fire(x, y, z, s) { for (let i = 0; i < 26; i++) { const t = rnd(), p = new V3(x + rnd(-s, s) * .4 * (1 - t * .5), y + t * s * 1.15, z + rnd(-s, s) * .3); scene.add(sprite(dot, p, s * (1 - t * .55) * rnd(.4, .85), t < .3 ? '#ffe27a' : t < .65 ? '#ff8a2c' : '#e8421c', .5, true)); } for (let i = 0; i < 9; i++) scene.add(sprite(dot, new V3(x + rnd(-s, s) * .5, y + s * rnd(.8, 1.9), z + 1), s * rnd(.6, 1.1), '#3a2c34', .35)); }
// lines that rush towards a point
function speed(g, w, h, x, y) { g.save(); g.translate(x, y); for (let i = 0; i < 110; i++) { const a = rnd(6.28), r = Math.hypot(w, h) * rnd(.36, .62), l = w * rnd(.05, .2), t = w * rnd(.0004, .0016); g.globalAlpha = rnd(.12, .5); g.fillStyle = '#fff'; g.save(); g.rotate(a); g.beginPath(); g.moveTo(r, 0); g.lineTo(r + l, -t); g.lineTo(r + l, t); g.fill(); g.restore(); } g.restore(); }

const pictures = {
	icon() {
		const w = 1024, h = 1024; reset();
		scene.environment = reflections('#2f8dff', '#f4fbff', '#3a4c7c', [[-60, 70, 70, 60, 5], [90, 10, 50, 40, 2.4], [0, 120, 0, 80, 3]]);
		scene.add(lights({ sun: [-.45, .8, .85], power: 2, fill: .62, area: 42, target: [0, 105, 0], rims: [[[.9, .35, -.7], '#6fe3ff', 3], [[-.9, .3, -.6], '#ff9a5c', 1.8]] }));
		const g = halves('Stand', 1.4, 108, 8, { skip: p => p.kind === 'socket', bare: true, eye: [205, 38, 24] });
		const clip = { id: 'mud', planes: [new THREE.Plane(new V3(-Math.cos(8 * rad), -Math.sin(8 * rad), 0), 1.4 * Math.cos(8 * rad) + 108 * Math.sin(8 * rad))] };
		scene.add(mud(g.a, [-15, 0, 96, 119], 26, [.45, 1.35], DIRT, clip, (x, y) => x > -7.5 && x < -1 && y > 106.5 && y < 110));
		const line = seam(g, 95, 122, .4, .35);
		scene.add(foam(line, .5, 9, 1.1), foam(line.filter((p, i) => i % 3 === 0), .95, 5, 1.2));
		// the cleaner on a lift
		const lift = platform(9, 7); lift.scale.setScalar(1.25); lift.position.set(-11.6, 94.4, 17); lift.rotation.y = .16; scene.add(lift);
		const man = person(data, { at: [-12, 94.4, 17], scale: 1.9, yaw: -114, face: 'grin', shirt: [30, 120, 255], pants: [40, 52, 100], tank: [255, 110, 40], tool: 'Washer', toolScale: 1.15, pose: { body: [0, 0, 5], head: [8, -62, 0], armR: [94, 30, 0], armL: [84, -24, 0], legL: [22, 0, -6], legR: [-16, 0, 6], kneeL: [-14, 0, 0] } });
		scene.add(man); scene.updateMatrixWorld(true);
		const hit = line.reduce((p, q) => Math.abs(q.y - 106) < Math.abs(p.y - 106) ? q : p);
		scene.add(jet(man.userData.tip(), hit.clone().add(new V3(-.4, 0, .5)), .62, .8, 1.25), foam([hit], 1.1, 26, 1.7));
		for (const [x, y, z, k] of [[8.4, 113.2, 9, 5.5], [5.6, 103.4, 11, 3.2], [12.5, 106, 6, 3], [6.2, 117.5, 8, 2.6]]) scene.add(sprite(star, new V3(x, y, z), k, '#ffffff', 1, true));
		aim([-9.4, 101.5, 60], [-1.9, 106.1, 0], 31, -4);
		for (let i = 0, n = 0; i < 90 && n < 17; i++) { // bubbles, but not over the faces
			const p = new V3(rnd(-26, 18), rnd(88, 126), rnd(8, 26)), [x, y] = screen(p); if (x < .04 || x > .96 || y < .04 || y > .95 || (x < .5 && y > .36 && y < .86) || (x > .28 && x < .92 && y > .2 && y < .95)) continue;
			n++; scene.add(sprite(bubbleMap, p, rnd(.9, 3), '#ffffff', .95));
		}
		const front = shoot(w, h, { glow: .8, exposure: .95 });
		return canvas(w, h, k => {
			const s = k.createLinearGradient(0, 0, 0, h); s.addColorStop(0, '#0a55e8'); s.addColorStop(.5, '#1fa8ff'); s.addColorStop(1, '#a6f1ff'); k.fillStyle = s; k.fillRect(0, 0, w, h);
			rays(k, w, h, w * .56, h * .42, 18, '#ffffff', 'rgba(255,255,255,.9)', .17);
			k.drawImage(front, 0, 0); vignette(k, w, h, .4);
		});
	},

	// the whole team washes the giant
	clean() {
		const w = W2, h = H2; reset();
		scene.environment = reflections('#3f97ff', '#f6f8ff', '#8a7f74', [[-90, 90, 90, 80, 4], [120, 30, 60, 50, 2]]);
		const sunny = () => lights({ sun: [-.55, .75, .8], power: 2.3, fill: .8, area: 95, target: [0, 32, 40], rims: [[[.9, .4, -.7], '#8fe6ff', 2], [[-.8, .3, -.8], '#ffb070', 1]] });
		aim([-9, 4.4, 123], [5, 42.5, 0], 51, -2);
		// far away: soft
		scene.fog = new THREE.FogExp2(col('#cfe6ff'), .0028); scene.add(sunny(), city(data, p => p.f[2] < 60 && tall(p)));
		const back = shoot(w, h, { glow: .5 });
		reset(); scene.environment = reflections('#3f97ff', '#f6f8ff', '#8a7f74', [[-90, 90, 90, 80, 4], [120, 30, 60, 50, 2]]); scene.add(sunny(), city(data, p => p.f[2] < 150 && !tall(p)));
		const lean = 5, g = halves('Kneel', 1, 50, lean, { skip: p => p.kind === 'socket', bare: true, eye: [205, 38, 24] });
		const clip = { id: 'mud', planes: [new THREE.Plane(new V3(-Math.cos(lean * rad), -Math.sin(lean * rad), 0), Math.cos(lean * rad) + 50 * Math.sin(lean * rad))] };
		scene.add(mud(g.a, [-44, 0, 3, 92], 58, [1.3, 3.6], DIRT, clip, (x, y) => x > -6 && y > 74 && y < 80));
		const line = seam(g, 3, 96, 1, .8); scene.add(foam(line, 1.3, 9, 1.1), foam(line.filter((p, i) => i % 3 === 0), 2.4, 5, 1.2));
		const near = y => line.reduce((p, q) => Math.abs(q.y - y) < Math.abs(p.y - y) ? q : p);
		// people: two in front, one on a lift, one on the shoulder
		const crew = [
			{ at: [-22, 0, 97], scale: 1.45, yaw: -34, face: 'grin', shirt: [30, 120, 255], pants: [40, 52, 100], tank: [255, 110, 40], tool: 'Washer', toolScale: 1.2, pose: { head: [4, 88, 0], body: [-6, 0, 0], armR: [118, 6, 0], armL: [102, -34, 0], legL: [26, 0, -8], legR: [-20, 0, 8], kneeL: [-20, 0, 0] }, to: 34, w: .75 },
			{ at: [9.4, 0, 97], scale: 1.45, yaw: 178, face: 'grin', shirt: [255, 84, 120], pants: [88, 60, 150], hat: null, hair: [120, 62, 32], bun: true, tool: 'Sponge', hand: -1, toolScale: 1.7, pose: { head: [4, 10, 4], armL: [158, 0, -26], armR: [20, 0, 34], legL: [6, 0, -8], legR: [-6, 0, 8] } },
			{ at: [47, 41, 40], scale: 1.8, yaw: 66, face: 'grin', shirt: [70, 200, 110], pants: [52, 70, 60], hat: [255, 120, 40], tool: 'Hose', toolScale: 1.5, pose: { head: [0, 60, 0], armR: [96, 0, 0], armL: [84, -30, 0], legL: [14, 0, -6], legR: [-12, 0, 6] }, to: 58, w: .9, lift: true },
		];
		for (const c of crew) {
			const m = person(data, c); scene.add(m); scene.updateMatrixWorld(true);
			if (c.lift) { const l = platform(10, 8); l.scale.setScalar(1.35); l.position.set(...c.at); scene.add(l); const pole = new THREE.Mesh(roundBox(1.6, c.at[1], 1.6, .2), material('Metal', [255, 190, 30], 'clean')); pole.position.set(c.at[0] + 7.4, c.at[1] / 2, c.at[2]); pole.castShadow = true; scene.add(pole); }
			if (c.to) { const p = near(c.to); scene.add(jet(m.userData.tip(), p, c.w, 3, 1.3), foam([p], 2, 24, 1.8)); }
		}
		for (const [x, y, z, k] of [[14, 66, 22, 15], [24, 40, 26, 9], [12, 84, 22, 8], [31, 58, 30, 8]]) scene.add(sprite(star, new V3(x, y, z), k, '#ffffff', 1, true));
		for (let i = 0, n = 0; i < 160 && n < 24; i++) { const p = new V3(rnd(-50, 50), rnd(4, 90), rnd(40, 108)), [x, y] = screen(p); if (x < .03 || x > .97 || y < .05 || y > .95 || (x > .3 && x < .7)) continue; n++; scene.add(sprite(bubbleMap, p, rnd(1.2, 3.6), '#ffffff', .95)); }
		const front = shoot(w, h, { glow: .75, exposure: .97 });
		return canvas(w, h, k => {
			sky(k, w, h, ['#1a74ec', '#58b6ff', '#cfeeff', '#fff3dc']); rays(k, w, h, w * .56, h * .3, 20, '#ffffff', 'rgba(255,255,255,.75)', .12);
			k.filter = `blur(${w * .0016}px)`; k.drawImage(back, 0, 0); k.filter = 'none'; k.drawImage(front, 0, 0); vignette(k, w, h, .35);
			lettering(k, 'CLEAN THE', w * .036, h * .16, h * .125, { align: 'left', tilt: -3 });
			lettering(k, 'ROBOT!', w * .034, h * .335, h * .2, { align: 'left', tilt: -3, fill: ['#fffbe0', '#ffe14a', '#ff9a1f'], ink: '#5a1a08' });
		});
	},

	// the chase: run or be scrap
	run() {
		const w = W2, h = H2; reset(); const Z = 300;
		const light = () => { scene.environment = reflections('#3a2a6a', '#ffb27a', '#3a2c3c', [[-60, 40, -90, 70, 4], [90, 30, 40, 40, 1.4]]); scene.fog = new THREE.FogExp2(col('#ff9a6a'), .0042); scene.add(lights({ sun: [-.7, .55, -.5], power: 2.4, color: '#ffc890', sky: '#b49cff', ground: '#6a4a44', fill: .95, area: 70, target: [0, 10, Z + 50], rims: [[[.6, .5, -.9], '#ffd9b0', 1.5], [[0, .3, 1], '#ff4a3c', 2.2]] })); };
		light(); aim([-7, 3.2, Z], [2.5, 19, Z + 62], 58, 5);
		scene.add(city(data, p => p.f[2] > Z - 20)); const street = shoot(w, h, { glow: .7 }); reset(); light();
		scene.add(city(data, p => p.f[2] > Z - 20 && p.f[1] < 3 && !tall(p)));
		const beast = hunter(data, 'Roar', .62); beast.position.set(4, 0, Z + 74); beast.rotation.y = Math.PI; scene.add(beast);
		const crew = [
			{ at: [-9.5, .6, Z + 15.5], yaw: 14, face: 'scared', shirt: [30, 120, 255], pants: [40, 52, 100], tool: 'Mop', pose: { body: [-14, 0, -4], head: [10, -8, 6], armR: [118, 0, -34], armL: [-60, 0, -14], legL: [62, 0, 0], kneeL: [-70, 0, 0], legR: [-42, 0, 0], kneeR: [-46, 0, 0] } },
			{ at: [1.2, 1.2, Z + 19], yaw: -8, face: 'scared', shirt: [255, 84, 120], pants: [88, 60, 150], hat: null, hair: [120, 62, 32], bun: true, pose: { body: [-16, 0, 5], head: [12, 10, -6], armR: [160, 0, 28], armL: [165, 0, -28], legL: [-46, 0, 0], kneeL: [-60, 0, 0], legR: [66, 0, 0], kneeR: [-64, 0, 0] } },
			{ at: [9.6, .4, Z + 25], yaw: -22, face: 'scared', shirt: [70, 200, 110], pants: [52, 70, 60], hat: [255, 120, 40], tool: 'Sponge', toolScale: 1.3, pose: { body: [-16, 0, 0], head: [8, 16, 0], armR: [-50, 0, 14], armL: [80, 0, -14], legL: [58, 0, 0], kneeL: [-66, 0, 0], legR: [-40, 0, 0], kneeR: [-50, 0, 0] } },
		];
		for (const c of crew) scene.add(person(data, { scale: 1.15, ...c }));
		car([-17, 17, Z + 42], [.5, .6, .9], [240, 176, 40]); car([21, 24, Z + 56], [-.7, 1.2, -.5], [70, 150, 230]); car([-23, 2.6, Z + 60], [.1, .5, 2.7], [200, 60, 60]);
		for (const [x, y, z, s] of [[-17, 17, Z + 43, 9], [21, 24, Z + 57, 9], [-23, 5, Z + 61, 13]]) fire(x, y, z, s);
		scene.updateMatrixWorld(true); beast.traverse(o => { if (o.isMesh && o.material.userData.glow && o.scale.x < 9) { const p = new THREE.Box3().setFromObject(o), c = p.getCenter(new V3()); if (c.y > 44) scene.add(sprite(dot, c.add(new V3(0, 0, -4)), 11, '#ff3020', .55, true)); } });
		const front = shoot(w, h, { glow: 1.1, exposure: 1.02 });
		return canvas(w, h, k => {
			sky(k, w, h, ['#251a5a', '#7a3f8c', '#ff7d5a', '#ffd08a']); k.filter = `blur(${w * .0015}px)`; k.drawImage(street, 0, 0); k.filter = 'none';
			const r = k.createRadialGradient(w * .55, h * .3, 0, w * .55, h * .3, w * .4); r.addColorStop(0, 'rgba(255,90,50,.55)'); r.addColorStop(1, 'rgba(255,60,40,0)'); k.fillStyle = r; k.fillRect(0, 0, w, h);
			k.drawImage(front, 0, 0); speed(k, w, h, w * .55, h * .34); vignette(k, w, h, .55, '30,4,20');
			lettering(k, 'RUN!', w * .035, h * .3 + h * .022, h * .3, { align: 'left', tilt: -7, fill: ['#fff6c8', '#ffd23c', '#ff5a1f'], ink: '#4a0612' });
		});
	},

	// four friends in front of the clean giant
	friends() {
		const w = W2, h = H2; reset();
		const light = () => { scene.environment = reflections('#3f97ff', '#f6f8ff', '#8a7f74', [[-90, 90, 90, 80, 4], [120, 30, 60, 50, 2]]); scene.fog = new THREE.FogExp2(col('#cfe6ff'), .0026); scene.add(lights({ sun: [-.5, .7, .9], power: 2.3, fill: .85, area: 80, target: [0, 32, 50], rims: [[[.9, .4, -.7], '#8fe6ff', 2], [[-.8, .3, -.8], '#ffd070', 1.4]] })); };
		light(); aim([1, 3.6, 154], [1, 47, 0], 57, 0); scene.add(city(data, p => p.f[2] < 60 && tall(p))); const back = shoot(w, h, { glow: .5 }); reset(); light();
		scene.add(city(data, p => p.f[2] < 108 && !tall(p)), floor(), giant(data, 'Stand', 'clean', null, { skip: p => p.kind === 'socket' }));
		const base = { armR: [20, 0, 14], armL: [20, 0, -14], legL: [6, 0, -7], legR: [-6, 0, 7] };
		const crew = [
			{ at: [-15.6, 0, 124], yaw: 170, face: 'smile', shirt: [70, 200, 110], pants: [52, 70, 60], hat: [255, 120, 40], tool: 'Hose', toolScale: 1.3, pose: { ...base, head: [2, -6, 5], armR: [128, 0, 24], armL: [14, 0, -30] } },
			{ at: [-5.2, 0, 127], yaw: 176, face: 'grin', shirt: [30, 120, 255], pants: [40, 52, 100], tank: [255, 110, 40], tool: 'Washer', toolScale: 1.2, pose: { ...base, head: [4, -4, -4], armR: [150, 0, 20], armL: [30, 0, -34] } },
			{ at: [6.6, 0, 127], yaw: 184, face: 'grin', shirt: [255, 84, 120], pants: [88, 60, 150], hat: null, hair: [120, 62, 32], bun: true, tool: 'Sponge', toolScale: 1.7, pose: { ...base, head: [4, 6, 5], armR: [158, 0, 20], armL: [160, 0, -22] } },
			{ at: [17, 0, 124], yaw: 190, face: 'smile', shirt: [255, 196, 50], pants: [60, 60, 74], hat: [235, 60, 60], skin: [172, 116, 80], tool: 'Mop', toolScale: 1.25, pose: { ...base, head: [2, 8, -4], armR: [152, 0, 26], armL: [30, 0, -34] } },
		];
		for (const c of crew) scene.add(person(data, { scale: 1.3, ...c }));
		for (const [x, y, z, k] of [[-13, 92, 22, 12], [17, 70, 26, 14], [-20, 58, 24, 9], [10, 104, 20, 9]]) scene.add(sprite(star, new V3(x, y, z), k, '#ffffff', 1, true));
		const paper = [[255, 90, 120], [255, 206, 60], [80, 220, 140], [90, 190, 255], [190, 120, 255]];
		for (let i = 0; i < 150; i++) { const o = new THREE.Mesh(new THREE.PlaneGeometry(.9, .55), new THREE.MeshBasicMaterial({ color: col(pick(paper)), side: THREE.DoubleSide, toneMapped: false })); o.position.set(rnd(-46, 46), rnd(3, 78), rnd(60, 128)); o.rotation.set(rnd(6), rnd(6), rnd(6)); scene.add(o); }
		const front = shoot(w, h, { glow: .75, exposure: .97 });
		return canvas(w, h, k => {
			sky(k, w, h, ['#1a74ec', '#58b6ff', '#cfeeff', '#fff3dc']); rays(k, w, h, w * .5, h * .3, 22, '#ffffff', 'rgba(255,255,255,.8)', .14);
			k.filter = `blur(${w * .0016}px)`; k.drawImage(back, 0, 0); k.filter = 'none'; k.drawImage(front, 0, 0); vignette(k, w, h, .35);
			lettering(k, 'PLAY WITH', w * .028, h * .17, h * .13, { align: 'left', tilt: -3 });
			lettering(k, 'FRIENDS!', w * .026, h * .335, h * .175, { align: 'left', tilt: -3, fill: ['#fffbe0', '#ffe14a', '#ff9a1f'], ink: '#5a1a08' });
			lettering(k, '1-4', w * .885, h * .2, h * .19, { fill: ['#ffffff', '#b8ffcf', '#2fd673'], ink: '#0b4a2a' }); lettering(k, 'PLAYERS', w * .885, h * .29, h * .075, { fill: ['#ffffff', '#b8ffcf', '#2fd673'], ink: '#0b4a2a' });
		});
	},

	// the giant against the Hunter
	fight() {
		const w = W2, h = H2; reset();
		const light = () => { scene.environment = reflections('#2a3f8c', '#ffd2a8', '#4a3f4c', [[-90, 60, 40, 70, 4], [60, 60, -90, 50, 2]]); scene.fog = new THREE.FogExp2(col('#ffc79a'), .0019); scene.add(lights({ sun: [-.8, .6, -.1], power: 2.5, color: '#ffe0b8', sky: '#a8c4ff', ground: '#7a6660', fill: .85, area: 95, target: [0, 40, 50], rims: [[[.9, .5, -.5], '#58d8ff', 2.6], [[.9, .5, .9], '#ff4a3c', 2.6]] })); };
		light(); aim([-124, 5, 47], [0, 53, 50], 57, -2); scene.add(city(data, p => p.f[0] > 20 && tall(p))); const back = shoot(w, h, { glow: .6 }); reset(); light();
		scene.add(city(data, p => !tall(p) && p.f[2] < 210 && p.f[0] > -100 && !(p.f[0] < -26 && p.f[1] + p.z[1] / 2 > 2.4))); scene.add(floor());
		scene.add(giant(data, 'Slash', 'clean', null, { skip: p => p.kind === 'socket' }));
		const beast = hunter(data, 'Stomp', .8); beast.position.set(0, 0, 92); beast.rotation.y = Math.PI; beast.scale.setScalar(1.18); scene.add(beast);
		const hit = new V3(-4, 52, 72); for (const [k, c, a] of [[40, '#8feaff', .5], [41, '#ffffff', .9], [30, '#ffb050', .5]]) scene.add(sprite(k === 41 ? star : dot, hit, k, c, a, true));
		const sparks = new THREE.InstancedMesh(ballGeo, material('Neon', [255, 214, 110], 'raw'), 220), m = new THREE.Matrix4(), q = new THREE.Quaternion(); for (let i = 0; i < 220; i++) { const v = new V3(rnd(-1, .4), rnd(-.8, 1), rnd(-1, 1)).normalize(), d = Math.pow(rnd(), .6) * 46; q.setFromUnitVectors(new V3(0, 1, 0), v); m.compose(hit.clone().addScaledVector(v, d), q, new V3(.3, rnd(1, 4.6), .3)); sparks.setMatrixAt(i, m); } sparks.frustumCulled = false; scene.add(sparks);
		const crew = [
			{ at: [-97, 0, 64], yaw: -112, face: 'grin', shirt: [30, 120, 255], pants: [40, 52, 100], tank: [255, 110, 40], tool: 'Laser', toolScale: 1.4, pose: { head: [6, 96, 0], body: [-6, 0, 0], armR: [112, 0, 0], armL: [98, -34, 0], legL: [24, 0, -8], legR: [-20, 0, 8], kneeL: [-18, 0, 0] } },
			{ at: [-97, 0, 28], yaw: 74, face: 'smile', shirt: [255, 84, 120], pants: [88, 60, 150], hat: null, hair: [120, 62, 32], bun: true, pose: { head: [4, 14, 0], armR: [172, 0, 18], armL: [172, 0, -18], legL: [8, 0, -10], legR: [-8, 0, 10] } },
		];
		for (const c of crew) { const p = person(data, { scale: 1.5, ...c }); scene.add(p); scene.updateMatrixWorld(true); if (c.tool === 'Laser') { const a = p.userData.tip(), b = new V3(-10, 30, 88), mid = a.clone().lerp(b, .5), beam = new THREE.Mesh(new THREE.CylinderGeometry(.35, .35, a.distanceTo(b), 12), material('Neon', [255, 70, 150], 'raw')); beam.position.copy(mid); beam.quaternion.setFromUnitVectors(new V3(0, 1, 0), b.clone().sub(a).normalize()); scene.add(beam, sprite(star, b, 22, '#ff9ad0', 1, true)); } }
		for (const [x, y, z, s] of [[8, 6, 104, 20], [-6, 40, 100, 12], [6, 64, 96, 10]]) fire(x, y, z, s);
		const front = shoot(w, h, { glow: 1, exposure: 1 });
		return canvas(w, h, k => {
			sky(k, w, h, ['#1c3a9c', '#4f7fe0', '#ffb988', '#ffe3b4']); rays(k, w, h, w * .57, h * .42, 22, '#ffffff', 'rgba(255,240,210,.8)', .13); k.filter = `blur(${w * .0016}px)`; k.drawImage(back, 0, 0); k.filter = 'none'; k.drawImage(front, 0, 0); vignette(k, w, h, .5, '20,8,40');
			lettering(k, 'FINAL FIGHT', w * .5, h * .95, h * .17, { tilt: -2, fill: ['#fffbe0', '#ffe14a', '#ff7a1f'], ink: '#4a0a1c' });
		});
	},
};

// ---------------------------------------------------------------- pictures of the store items (they may be cropped to a circle)
const GOLD = [255, 190, 40], STEEL = [176, 190, 212], CYAN = [60, 225, 255];
const solid = (geo, m, pos = [0, 0, 0], rot = [0, 0, 0]) => { const o = new THREE.Mesh(geo, m); o.position.set(...pos); o.rotation.set(...rot.map(v => v * rad)); o.castShadow = o.receiveShadow = true; return o; };
const group = (list, pos = [0, 0, 0], rot = [0, 0, 0], k = 1) => { const g = new THREE.Group(); g.add(...list); g.position.set(...pos); g.rotation.set(...rot.map(v => v * rad)); g.scale.setScalar(k); return g; };
const extrude = (shape, depth, b) => new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelSize: b, bevelThickness: b, bevelSegments: 4, curveSegments: 32 }).translate(0, 0, -depth / 2);
const metal = c => material('Metal', c, 'clean'), plastic = c => material('SmoothPlastic', c, 'clean'), light = c => material('Neon', c, 'raw');
function gear(R, colour, pos, rot) {
	const teeth = 9, step = Math.PI * 2 / teeth, r0 = R * .76, s = new THREE.Shape();
	for (let i = 0; i < teeth; i++) for (const [t, r] of [[0, r0], [.24, r0], [.34, R], [.66, R], [.76, r0]]) { const a = (i + t) * step; s[i || t ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); }
	const h = new THREE.Path(); h.absarc(0, 0, R * .3, 0, Math.PI * 2, true); s.holes.push(h);
	return group([solid(extrude(s, R * .34, R * .05), metal(colour)), solid(new THREE.TorusGeometry(R * .5, R * .07, 12, 48), metal(colour.map(v => v * .8)), [0, 0, R * .2]), solid(new THREE.TorusGeometry(R * .32, R * .06, 12, 40), light(CYAN), [0, 0, R * .19])], pos, rot);
}
function starShape(R, r, n = 5) { const s = new THREE.Shape(); for (let i = 0; i < n * 2; i++) { const a = Math.PI / 2 + i * Math.PI / n, q = i % 2 ? r : R; s[i ? 'lineTo' : 'moveTo'](Math.cos(a) * q, Math.sin(a) * q); } s.closePath(); return s; }
const coin = (R, pos, rot) => group([solid(roundCylinder(R * .3, R * 2, R * .06).clone().rotateY(Math.PI / 2), metal(GOLD)), solid(new THREE.TorusGeometry(R * .84, R * .09, 14, 60), metal([255, 214, 90]), [0, 0, R * .14]), solid(extrude(starShape(R * .56, R * .26), R * .08, R * .03), metal([255, 226, 120]), [0, 0, R * .16])], pos, rot);
function drone(pos, rot, k = 1) {
	const ring = s => group([solid(new THREE.TorusGeometry(1.02, .13, 12, 44), plastic([40, 48, 66]), [0, 0, 0], [90, 0, 0]), solid(new THREE.CylinderGeometry(.9, .9, .04, 40), new THREE.MeshBasicMaterial({ color: col(CYAN), transparent: true, opacity: .45, toneMapped: false })), solid(ballGeo, metal(STEEL), [0, .06, 0])], [s * 2.35, .55, 0]);
	const eye = solid(ballGeo, light(CYAN), [0, .04, 1.42]); eye.scale.set(.86, .86, .3); const visor = solid(ballGeo, plastic([24, 30, 44]), [0, .04, .84]); visor.scale.set(1.94, 1.5, 1.24); const body = solid(ballGeo, plastic([240, 246, 255])); body.scale.setScalar(2.5);
	return group([body, visor, eye, solid(roundBox(4.4, .24, .5, .1), metal([80, 92, 120]), [0, .55, -.1]), ring(-1), ring(1), solid(roundBox(1.5, .62, 1.1, .16), plastic([255, 220, 70]), [0, -1.5, .1]), solid(roundBox(1.5, .26, 1.1, .1), plastic([90, 200, 110]), [0, -1.94, .1]), solid(roundBox(.3, .5, .3, .08), metal([80, 92, 120]), [0, -1.16, .1])], pos, rot, k);
}
const tool = (id, pos, rot, k) => group(data.tools[id].parts.filter(p => !p.t).map(p => place(mesh(p, material(p.m, p.c, 'clean'), .1), p.f)), pos, rot, k);
function crown() {
	const n = 7, seg = n * 12, geo = new THREE.CylinderGeometry(2.1, 1.85, 1, seg, 1, true), p = geo.attributes.position;
	for (let i = 0; i < p.count; i++) if (p.getY(i) > 0) { const u = (Math.atan2(p.getX(i), p.getZ(i)) / 6.2832 * n + 100.5) % 1, k = 1 - Math.abs(u - .5) * 2, r = 2.02 + k * .42; const l = Math.hypot(p.getX(i), p.getZ(i)); p.setXYZ(i, p.getX(i) / l * r, .3 + k * 2.1, p.getZ(i) / l * r); }
	geo.computeVertexNormals();
	const gold = metal(GOLD).clone(); gold.side = THREE.DoubleSide;
	const list = [solid(geo, gold, [0, -.6, 0]), solid(new THREE.TorusGeometry(1.92, .24, 16, 70), metal([255, 214, 90]), [0, -1.1, 0], [90, 0, 0]), solid(new THREE.TorusGeometry(2.02, .13, 16, 70), metal([255, 214, 90]), [0, -.46, 0], [90, 0, 0])];
	for (let i = 0; i < n; i++) {
		const a = i / n * 6.2832, b = (i + .5) / n * 6.2832;
		const top = solid(ballGeo, light(i % 2 ? [255, 80, 150] : CYAN), [Math.sin(a) * 2.46, 1.98, Math.cos(a) * 2.46]); top.scale.setScalar(.62);
		const gem = solid(ballGeo, plastic(i % 2 ? [90, 60, 255] : [255, 50, 90]), [Math.sin(a) * 2.08, .1, Math.cos(a) * 2.08]); gem.scale.set(.6, .74, .6);
		const dot2 = solid(ballGeo, plastic([240, 250, 255]), [Math.sin(b) * 2.12, -.78, Math.cos(b) * 2.12]); dot2.scale.setScalar(.34);
		list.push(top, gem, dot2);
	}
	return list;
}
function crate(w, h) { const wood = plastic([176, 116, 62]), dark = plastic([120, 74, 38]), l = []; for (let i = 0; i < 4; i++) for (const s of [-1, 1]) { l.push(solid(roundBox(w, h / 4 - .06, .24, .07), wood, [0, -h / 2 + (i + .5) * h / 4, s * w / 2])); l.push(solid(roundBox(.24, h / 4 - .06, w, .07), wood, [s * w / 2, -h / 2 + (i + .5) * h / 4, 0])); } for (const x of [-1, 1]) for (const z of [-1, 1]) l.push(solid(roundBox(.5, h + .2, .5, .1), metal([90, 104, 134]), [x * w / 2, 0, z * w / 2])); l.push(solid(roundBox(w, .2, w, .05), dark, [0, -h / 2, 0])); return l; }
function wrench() { const s = new THREE.Shape(); s.moveTo(-.42, -2.6); s.absarc(0, -2.6, .42, Math.PI, 0, false); s.lineTo(.42, 1); s.absarc(0, 1.9, 1.05, -1.1, 1.05, false); s.lineTo(.42, 2.05); s.lineTo(.42, 1.5); s.lineTo(-.42, 1.5); s.lineTo(-.42, 2.05); s.absarc(0, 1.9, 1.05, Math.PI - 1.05, Math.PI + 1.1, false); s.closePath(); return solid(extrude(s, .5, .1), metal(STEEL)); }
const store = {
	VIP: { back: ['#6a1bd8', '#c45cff'], text: ['VIP'], ink: '#3a0a52', fill: ['#fffbe0', '#ffe14a', '#ff9a1f'], make: () => group(crown(), [0, .75, 0], [17, 0, 0], 1.12) },
	DoubleCoins: { back: ['#d4600a', '#ffd23c'], text: ['x2'], ink: '#5a2408', make: () => group([coin(2.1, [-1.15, .5, -.4], [0, -24, 6]), coin(2.1, [1.25, .9, .7], [0, 22, -8])]) },
	DoubleGears: { back: ['#1d3a8c', '#6fb4ff'], text: ['x2'], ink: '#0c1b44', fill: ['#ffffff', '#9fe9ff', '#2fb4ff'], make: () => group([gear(2.25, STEEL, [-1.3, .4, -.5], [0, -20, 8]), gear(2.05, GOLD, [1.5, 1, .8], [0, 20, 0])]) },
	DroneSquad: { back: ['#0a7a86', '#6ff2e2'], text: ['+2'], ink: '#063a44', fill: ['#ffffff', '#b8fff2', '#23d6c0'], make: () => group([drone([-1.2, 1.85, -.8], [10, 20, 9], .64), drone([.85, .1, .8], [10, -14, -8], .74)]) },
	AutoClean: { back: ['#0f8a3c', '#8df59a'], text: ['AUTO'], ink: '#0b4a2a', fill: ['#ffffff', '#c8ffcf', '#38d66a'], make: () => { const g = group([tool('Sponge', [0, .55, 0], [22, 32, 8], 2.1)]); for (const a of [0, 180]) { const arc = solid(new THREE.TorusGeometry(2.75, .24, 14, 50, 2.35), light([255, 255, 255]), [0, .55, 0], [0, 0, a + 22]); arc.castShadow = false; const e = (a + 22) * rad + 2.35, tip = solid(new THREE.ConeGeometry(.62, 1.1, 28), light([255, 255, 255]), [Math.cos(e) * 2.75, .55 + Math.sin(e) * 2.75, 0], [0, 0, e / rad]); tip.castShadow = false; g.add(arc, tip); } return g; } },
	Gears25: { back: ['#3c4a6a', '#a8bede'], text: ['25'], make: () => group([gear(2, STEEL, [-.95, .2, 0], [0, -18, 0]), gear(1.35, GOLD, [1.6, 1.5, .7], [0, 16, 10])]) },
	Gears100: { back: ['#1a5fc0', '#7fd0ff'], text: ['100'], make: () => group([...crate(3.6, 2), gear(1.35, STEEL, [-1, 1.5, .5], [-14, -20, 0]), gear(1.35, GOLD, [1, 1.8, .2], [-10, 18, 10]), gear(1.2, STEEL, [.1, 2.5, -.9], [0, 6, 0])], [0, -.35, 0], [18, 26, 0], .98) },
	Gears300: { back: ['#a81e7a', '#ff9ae0'], text: ['300'], fill: ['#fffbe0', '#ffe14a', '#ff9a1f'], ink: '#4a0a3a', make: () => { const l = crate(4, 2); for (const [x, y, z, r, c, a] of [[-1.2, 1.5, .9, 1.25, 0, -24], [1.3, 1.5, .9, 1.25, 1, 20], [0, 2.2, .5, 1.4, 1, 0], [-1.3, 2.6, -.8, 1.3, 1, -14], [1.2, 2.8, -.8, 1.3, 0, 12], [0, 3.6, -.9, 1.25, 0, 4], [2.6, -.7, 2.1, .9, 1, 30], [-2.4, -.7, 2.3, .95, 0, -24]]) l.push(gear(r, c ? GOLD : STEEL, [x, y, z], [-8, a, a])); return group(l, [0, -.75, 0], [16, 24, 0], .88); } },
	CoinBoost: { back: ['#c81e3c', '#ff9a5c'], text: ['x2 TEAM'], size: .19, ink: '#5a0a1c', make: () => { const l = []; for (const [x, z, n] of [[-1.7, .3, 3], [1.7, .3, 3], [0, -.7, 6], [0, 1.4, 2]]) for (let i = 0; i < n; i++) l.push(coin(1.15, [x + rnd(-.1, .1), -1.5 + i * .38, z], [-90, 0, rnd(360)])); l.push(coin(1.35, [0, 2, .6], [0, -18, 6])); return group(l, [0, .15, 0], [16, 0, 0], 1.12); } },
	CleanZone: { back: ['#0a6ad8', '#8ff0ff'], text: ['CLEAN!'], size: .21, make: () => { const b = solid(ballGeo, plastic([40, 150, 255]), [0, .5, 0]); b.scale.setScalar(4); const pts = []; for (let i = 0; i < 46; i++) { const a = rnd(6.283), q = rnd(1.4, 3.1); pts.push(new V3(Math.cos(a) * q, -1.5 + rnd(-.3, .5) - q * .06, Math.sin(a) * q)); } return group([b, solid(new THREE.TorusGeometry(2.02, .2, 14, 60), metal(GOLD), [0, .5, 0], [70, 0, 20]), solid(roundCylinder(.7, 1.3, .12), metal(STEEL), [.75, 2.45, 0], [0, 0, 68]), solid(new THREE.TorusGeometry(.8, .12, 10, 24, 1.9), plastic([240, 226, 200]), [1.72, 2.5, 0], [0, 0, 84]), sprite(star, new V3(2.25, 3.2, .4), 2.6, '#ffe27a', 1, true), foam(pts, .85, 6, .7)], [-.2, -.1, 0], [8, -14, 0], .98); } },
	RepairGiant: { back: ['#138a5a', '#9dffb4'], text: ['REPAIR'], size: .2, ink: '#0b4a2a', fill: ['#ffffff', '#c8ffcf', '#38d66a'], make: () => { const w = wrench(); w.position.set(-.9, .4, -.4); w.rotation.set(0, -14 * rad, 34 * rad); const plus = m => [solid(roundBox(2.5, .86, .7, .16), m), solid(roundBox(.86, 2.5, .7, .16), m)]; return group([w, group(plus(plastic([64, 230, 120])), [1.5, 1.35, .8], [0, 14, 0])], [0, .2, 0], [6, 8, 0], 1.05); } },
};
for (const [key, d] of Object.entries(store)) pictures[key] = () => {
	const w = 1024, h = 1024; reset(); scene.environment = reflections('#dfeeff', '#ffffff', '#6a7896', [[-60, 70, 60, 70, 5], [80, 20, 60, 40, 2.4], [0, 120, 20, 60, 2]]);
	scene.add(lights({ sun: [-.45, .9, .9], power: 1.9, fill: .7, area: 9, target: [0, 0, 0], rims: [[[.9, .4, -.7], d.back[1], 2.4], [[-.9, .2, -.7], '#ffffff', 1.4]] }), d.make());
	aim([0, 1.7, 17], [0, .1, 0], 25); const front = shoot(w, h, { glow: .5, exposure: .98 });
	return canvas(512, 512, k => { k.scale(.5, .5); k.imageSmoothingQuality = 'high'; const s = k.createRadialGradient(w / 2, h * .42, 0, w / 2, h / 2, w * .75); s.addColorStop(0, d.back[1]); s.addColorStop(1, d.back[0]); k.fillStyle = s; k.fillRect(0, 0, w, h); rays(k, w, h, w / 2, h * .44, 16, '#ffffff', 'rgba(255,255,255,.55)', .13); k.shadowColor = 'rgba(0,10,40,.45)'; k.shadowBlur = 34; k.shadowOffsetY = 16; k.drawImage(front, 0, 0); k.shadowColor = 'transparent'; vignette(k, w, h, .3); lettering(k, d.text[0], w / 2, h * .885, h * (d.size || .27), { fill: d.fill, ink: d.ink }); });
};

async function make(name, type, small) { [W2, H2] = small ? [960, 540] : [1920, 1080];
	if (!data) data = await (await fetch('/promo.json')).json();
	await Promise.all(['60px "Luckiest Guy"', '700 60px Fredoka', '900 60px Montserrat', '60px Michroma'].map(f => document.fonts.load(f, 'CLEAN').catch(() => 0)));
	const t = performance.now(), c = show(pictures[name]()); return await save(c, name + (type === 'jpg' ? '.jpg' : '.png'), type === 'jpg' ? 'image/jpeg' : 'image/png') + ` in ${((performance.now() - t) / 1000).toFixed(1)} s`;
}
