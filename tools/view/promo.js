// The pictures of the game page and of the store: await make('icon') saves build/view/icon.png and so on.
let data, streets;
const show = c => { const o = document.getElementById('out'); o.innerHTML = ''; o.append(c); return c; };
let W2 = 1920, H2 = 1080;
function rays(g, w, h, x, y, n, a, b, alpha) { // sun rays from a point, for the store
	g.save(); g.translate(x, y); g.fillStyle = a; g.globalAlpha = alpha; const R = Math.hypot(w, h);
	for (let i = 0; i < n; i++) { const t = i / n * Math.PI * 2 + .08; g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, R, t, t + Math.PI / n); g.closePath(); g.fill(); }
	g.restore(); const k = g.createRadialGradient(x, y, 0, x, y, R * .62); k.addColorStop(0, b); k.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h);
}
function vignette(g, w, h, a = .45, c = '6,14,44') { const k = g.createRadialGradient(w / 2, h * .48, Math.min(w, h) * .42, w / 2, h / 2, Math.hypot(w, h) * .56); k.addColorStop(0, `rgba(${c},0)`); k.addColorStop(1, `rgba(${c},${a})`); g.fillStyle = k; g.fillRect(0, 0, w, h); }

const DIRT = [[104, 90, 70], [88, 75, 57], [118, 104, 83], [80, 84, 55], [106, 74, 52], [76, 68, 54], [92, 80, 62]];
// the head of the giant, one half still under the dust; x, y, lean = the line between the halves
function halfHead({ x = 1.5, y = 72, lean = 9, pose = 'Kneel', thick = 2, power = 1.2, shine = 1 } = {}) {
	const c = cutAt(x, y, lean), jag = new Map(), wob = a => { const k = Math.round(a[1] / 2.4) + ',' + Math.round(a[2] / 6); if (!jag.has(k)) jag.set(k, rnd(-1.6, 1.6)); return jag.get(k); };
	const wide = p => (p.s === 2 ? Math.max(p.z[1], p.z[2]) : Math.max(p.z[0], 1)) * .5 + .4; // half of the part along X
	const g = titan(data, pose, { cut: { dirty: c.left, clean: c.right }, thick, power, shine, mud: '#5d4f3b', paint: (a, k) => pick(DIRT).map((v, i) => v * .72 + k[i] * .28),
		tone: (a, p) => { const s = c.side(a); return Math.abs(s) < Math.min(wide(p), 14) && Math.abs(a[0]) < 6.4 ? 'both' : s < 0 ? 'dirty' : 'clean'; }, dust: a => c.side(a) + wob(a) < 0 });
	// the mud on the lens ends with a ragged edge
	const i = data.giant.findIndex(p => p.kind === 'eye'), m = matrix(data.giantPoses[pose][i]), l = [[], [], []], q = new THREE.Quaternion(), e = new THREE.Euler();
	for (let k = 0; k < 900; k++) { const a = rnd(6.283), r = 3.1 * Math.sqrt(rnd()), p = new V3(-.62, r * Math.cos(a), r * Math.sin(a)).applyMatrix4(m), s = c.side(p.toArray()); if (s > rnd(-.5, .55)) continue; const z = rnd(.12, .5) * (rnd() < .15 ? 1.6 : 1), v = pick(DIRT); l[k % 3].push({ c: v, at: new THREE.Matrix4().compose(p, q.setFromEuler(e.set(rnd(6), rnd(6), rnd(6))), new V3(z, z, z * .7)) }); }
	l.forEach((v, k) => g.add(many(grit[k], dusty('#ffffff'), v)));
	scene.add(g); scene.updateMatrixWorld(true); return { g, cut: c };
}
// the page is for everybody: the Janitor's mask without the black streaks and the stitches, the Mother in rust and not in red
const calm = p => p.bone === 'Head' && p.m === 'SmoothPlastic' && (p.s === 2 && p.z[1] < .19 || p.s === 0 && p.z[0] < .13);
const rust = ([r, g, b]) => r > 150 ? [r, g, b] : [r, Math.max(g, r * .68), Math.max(b, r * .44)];
const pictures = {
	fight() { // the clean giant is awake: the moment before the first blow
		const w = W2, h = H2, u = w / 1920, Z = 60; reset(); fogOf('#52605a', .0034); air('#a3b3ad', '#66726d', '#15110f', .5, '#1b1412', [[80, 60, 60, 70, 2.4], [-70, 50, 30, 40, .9]]);
		scene.add(town(clear(data.city, [4, Z + 30], 70), { neon: .8, dim: .8, dry: .7 }));
		const hero = titan(data, 'Laser', { power: 1.05 }); hero.position.set(-50, 0, Z - 40); hero.rotation.y = 50 * rad; scene.add(hero); hero.updateMatrixWorld(true);
		const foe = monster(data, 'Janitor', 'SwipeA', { skip: calm, tint: 1.15 }); foe.scale.setScalar(2.4); foe.position.set(57, 0, Z - 54); foe.rotation.y = -44 * rad; scene.add(foe);
		torch('#fbf4e6', 4.8, [30, 150, Z + 190], [-46, 60, Z - 34], 22, 600, .8); torch('#94c4d2', 4.8, [-150, 190, Z - 190], [-30, 50, Z - 34], 30, 700); torch([255, 158, 92], 4.2, [190, 100, Z - 130], [60, 70, Z - 54], 14, 600, 1); torch('#e6ebe4', 2.8, [-10, 80, Z + 90], [50, 70, Z - 50], 18, 400, 1); torch('#94c4d2', 3, [70, 190, Z - 220], [56, 60, Z - 54], 18, 700, 1);
		const lens = new V3(...data.giantPoses.Laser[data.giant.findIndex(p => p.kind === 'eye')].slice(0, 3)).applyMatrix4(hero.matrixWorld), out = lens.clone().add(new V3(3, 0, 3)); lamp(AMBER, 2.6, [lens.x + 6, lens.y, lens.z + 6], 44); scene.add(sprite(dot, out, 38, '#ff9a34', .36, true), sprite(star, out, 32, '#ffd9a0', .75, true));
		mist(18, [-110, 120, 2, 20, Z - 60, Z + 50], 80, '#8fa099', .08); motes(80, [-60, 80, 4, 90, Z - 20, Z + 70], '#ffd2a0', .4);
		const S = { head: [38, 0, 0], legL: [4, 0, -3], legR: [-4, 0, 3], armR: [16, 0, 8], armL: [6, 0, -8] }; scene.add(worker(data, { at: [4, .4, Z + 32], yaw: 6, pose: S, broom: 'R', hold: [-10, 0, 0] })); torch('#dfeaea', 2.4, [-16, 26, Z + 64], [4, 3, Z + 32], 14, 200, 1);
		aim([4, 6, Z + 64], [4, 51, Z - 40], 70); const front = layer(w, h, { exposure: 1.4, radius: 5, glow: .55 });
		return canvas(w, h, g => {
			sky(g, w, h, ['#1d2523', '#4a5651', '#6a7872', '#3a4340'], { x: .5, y: .5, r: .38, a: .55, clouds: .16 }); g.drawImage(front, 0, 0); shade(g, w, h, .72);
			title(g, 'FIGHT', w * .5, 616 * u, 118 * u, { space: 3 * u, align: 'center', wear: .3 }); title(g, 'BACK', w * .5, 722 * u, 118 * u, { space: 3 * u, align: 'center', c: AMBER, wear: .3 }); grain(g, w, h, 5);
		});
	},
	friends() { // the street of the lobby and the giant that sleeps at its end
		const w = W2, h = H2, u = w / 1920; reset(); fogOf('#5b6a64', .0050); air('#9fb0aa', '#5b6762', '#15130f', .5, '#1b1814', [[60, 60, 60, 60, 1.8], [-70, 50, 30, 40, .9]]);
		scene.add(town(clear(rowsOf(streets), [0, 62], 14), { neon: .85, dim: .9 }));
		torch('#cfe6e8', 6.5, [50, 190, -250], [0, 10, -30], 36, 700, .9); torch('#ffe9c8', 2.8, [-20, 24, 78], [0, 3, 40], 28, 160, .9); torch('#d8e6e2', 1.6, [0, 60, 30], [0, 70, -110], 24, 400, 1); lamp(AMBER, 2.4, [0, 58, -84], 60);
		const S = [{ head: [18, 0, 0], legL: [4, 0, -3], legR: [-4, 0, 3], armR: [14, 0, 8], armL: [6, 0, -8] }, { head: [18, 14, 0], legL: [-4, 0, -4], legR: [4, 0, 4], armR: [6, 0, 8], armL: [150, 0, -14] }];
		scene.add(worker(data, { at: [-6.6, 0, 41], yaw: -4, pose: S[0], broom: 'R', hold: [-10, 0, 0] }), worker(data, { at: [-1.6, 0, 39], yaw: 4, hat: [226, 220, 204], pose: S[1], broom: 'L' }), worker(data, { at: [3.6, 0, 40], yaw: 2, hat: [92, 132, 140], pose: S[0], broom: 'R', hold: [-8, 0, 0] }), worker(data, { at: [8.6, 0, 42], yaw: 8, hat: [196, 92, 62], pose: { ...S[0], armR: [30, 0, 10] } }));
		mist(16, [-30, 30, 0, 8, -90, 20], 40, '#9fb0a8', .09); motes(70, [-24, 24, 1, 26, 10, 56], '#ffd2a0', .14);
		aim([0, 5.6, 64], [0, 21.5, -20], 54); const front = layer(w, h, { exposure: 1.4, radius: 2.4, glow: .65 });
		return canvas(w, h, g => {
			sky(g, w, h, ['#27322f', '#5c6b65', '#73827b', '#2c3532'], { x: .5, y: .26, r: .4, a: .6, clouds: .14 }); g.drawImage(front, 0, 0); shade(g, w, h, .74);
			title(g, '1–4 PLAYERS', 88 * u, 190 * u, 112 * u, { space: 3 * u }); title(g, 'BRING YOUR CREW', 92 * u, 256 * u, 48 * u, { space: 3 * u, c: AMBER, wear: 0 }); grain(g, w, h, 5);
		});
	},
	three() { // who comes tonight: the three monsters, one for every level
		const w = W2, h = H2, u = w / 1920; reset(); fogOf('#55635e', .0056); air('#7f918c', '#4b5752', '#0d0c0b', .34, '#141210', [[0, 60, 90, 60, 1.2]]);
		scene.add(town(clear(data.city, [0, 40], 86).filter(d => d.f[2] < 100 || d.f[1] < .8), { neon: .5, dim: .7, dry: .7 }));
		const put = (id, pose, x, z, k, yaw, how) => { const m = monster(data, id, pose, how); m.scale.setScalar(k); m.position.set(x, 0, z); m.rotation.y = yaw * rad; scene.add(m); return m; };
		put('Mother', 'Stand', -43, -10, 1.1, 20, { paint: rust }); put('Lamplighter', 'Stand', 0, -14, 1.16, 0); put('Janitor', 'Stand', 43, -10, 1.14, -18, { skip: calm });
		torch('#a9cfd6', 6.5, [-40, 120, -190], [0, 10, 10], 40, 700, .9); lamp([255, 176, 104], 4, [-42, 10, -2], 21); lamp(AMBER, 3.4, [0, 46.5, -4], 70); torch('#e6ebe4', 1.5, [20, 60, 60], [43, 34, -10], 9, 200, 1); torch('#e6ebe4', 1.6, [-20, 60, 60], [-43, 36, -10], 8, 200, 1);
		shaft([0, 47, -11], [0, 0, 8], 26, '#ffb45c', .075, 1);
		const S = { head: [26, 0, 0], legL: [4, 0, -3], legR: [-4, 0, 3], armR: [14, 0, 8], armL: [6, 0, -8] }; scene.add(worker(data, { at: [-8, .4, 41], yaw: -6, pose: S, broom: 'R', hold: [-10, 0, 0] })); torch('#dfeaea', 2.2, [-30, 24, 74], [-8, 3, 41], 14, 200, 1);
		mist(16, [-80, 80, 0, 10, -40, 30], 50, '#8fa099', .09); motes(70, [-60, 60, 2, 60, 0, 50], '#ffd2a0', .25);
		aim([0, 5, 72], [0, 23.6, -10], 45); const front = layer(w, h, { exposure: 1.72, radius: 3, glow: .6 });
		return canvas(w, h, g => {
			sky(g, w, h, ['#1f2927', '#51605a', '#687771', '#2c3532'], { x: .5, y: .42, r: .46, a: .55, clouds: .14 }); g.drawImage(front, 0, 0); shade(g, w, h, .74);
			const at = v => screen(new V3(...v))[0] * w; for (const [name, level, c, x] of [['RUST MOTHER', 'NORMAL', BONE, -43], ['THE LAMPLIGHTER', 'HARD', AMBER, 2], ['THE JANITOR', 'NIGHTMARE', '#e8543e', 43]]) { title(g, name, at([x, 8, -10]), 814 * u, 47 * u, { align: 'center', space: 2 * u, wear: 0 }); title(g, level, at([x, 8, -10]), 864 * u, 34 * u, { align: 'center', space: 7 * u, c, wear: 0 }); }
			grain(g, w, h, 5);
		});
	},
	run() { // the street, the crew and what is behind them
		const w = W2, h = H2, u = w / 1920, Z = 300; reset(); fogOf('#56645f', .0064); air('#6f807b', '#44504c', '#0d0c0b', .36, '#141210', [[0, 60, 90, 60, 1.4], [-80, 40, -20, 40, .8]]);
		scene.add(town(clear(data.city, [0, Z + 8], 16).filter(d => !(d.s === 1 && d.m === 'Neon' && Math.abs(d.f[0]) < 5 && d.f[2] < Z + 80)), { neon: .8, dim: .75, dry: .6 })); // no lamp of the garland in front of her
		const mum = monster(data, 'Mother', 'Run2', { paint: rust }); mum.scale.setScalar(1.16); mum.position.set(1, 0, Z + 88); mum.rotation.y = Math.PI; scene.add(mum);
		torch('#b4d6dc', 7, [0, 86, Z + 250], [0, 10, Z + 40], 40, 700, .9); lamp([255, 176, 104], 5, [1, 9, Z + 80], 22); torch('#e6ebe4', 2.6, [0, 30, Z + 20], [1, 41, Z + 82], 7, 200, 1);
		torch('#ffe9c8', 3.2, [-14, 22, Z - 26], [0, 3, Z + 12], 34, 160, .9);
		const R1 = { lift: .3, body: [-12, 0, 2], head: [10, 0, 0], armL: [158, 0, -18], armR: [170, 0, 16], legL: [62, 0, 0], kneeL: [-46, 0, 0], legR: [-30, 0, 0], kneeR: [-66, 0, 0] }, R2 = { lift: .1, body: [-20, 8, 0], head: [14, 0, 0], armL: [74, 0, -8], armR: [-58, 0, 10], legL: [-38, 0, 0], kneeL: [-56, 0, 0], legR: [60, 0, 0], kneeR: [-44, 0, 0] };
		scene.add(worker(data, { at: [-6.2, 0, Z + 6.4], yaw: 8, face: 'scared', pose: R1, broom: 'L' }), worker(data, { at: [6.6, 0, Z + 9.5], yaw: -8, face: 'scared', hat: [226, 220, 204], skin: [150, 104, 76], pose: R2 }),
			worker(data, { at: [-3.6, 0, Z + 27], yaw: 6, face: 'scared', hat: [92, 132, 140], pose: R2 }), worker(data, { at: [2.4, 0, Z + 22], yaw: -4, face: 'scared', hat: [196, 92, 62], skin: [240, 200, 168], pose: { ...R1, armL: [80, 0, -10], armR: [-40, 0, 10] } }));
		mist(14, [-22, 22, 0, 8, Z + 30, Z + 110], 40, '#8fa09a', .1); motes(60, [-20, 20, 1, 24, Z - 2, Z + 40], '#ffd2a0', .12);
		aim([0, 4.2, Z - 9], [0, 12.6, Z + 40], 52); const front = layer(w, h, { exposure: 1.3, radius: 2.4, glow: .75 });
		return canvas(w, h, g => {
			sky(g, w, h, ['#1f2927', '#53625c', '#6a7a74', '#2c3532'], { x: .5, y: .34, r: .4, a: .6, clouds: .12 }); g.drawImage(front, 0, 0); shade(g, w, h, .8);
			title(g, 'RUN', 88 * u, 238 * u, 210 * u, { space: 4 * u }); title(g, "DON'T LOOK BACK", 94 * u, 312 * u, 52 * u, { space: 3 * u, c: AMBER, wear: 0 }); grain(g, w, h, 5);
		});
	},
	clean() { // the whole giant, half of it still under the dust
		const w = W2, h = H2, u = w / 1920; reset(); fogOf('#4d5853', .0036); air('#a3b3ad', '#717d78', '#1b1a17', .55, '#1b1814', [[80, 60, 60, 70, 2.4], [-70, 50, 30, 40, .9]]);
		scene.add(town(clear(data.city, [-26, 82], 42), { neon: .8, dim: .85, dry: .7 }));
		const c = cutAt(1, 50, 5), jag = new Map(), wob = a => { const k = Math.round(a[1] / 5) + ',' + Math.round(a[2] / 9); if (!jag.has(k)) jag.set(k, rnd(-4, 4)); return jag.get(k); }, wide = p => (p.s === 2 ? Math.max(p.z[1], p.z[2]) : p.z[0]) * .5 + .4;
		scene.add(titan(data, 'Kneel', { cut: { dirty: c.left, clean: c.right }, thick: 2, power: 1, mud: '#5d4f3b', crust: 4, paint: (a, k) => pick(DIRT).map((v, i) => v * .72 + k[i] * .28),
			tone: (a, p) => { const s = c.side(a); return Math.abs(s) < Math.min(wide(p), 14) && Math.abs(a[0]) < 6.4 ? 'both' : s < 0 ? 'dirty' : 'clean'; }, dust: a => c.side(a) + wob(a) < 0 }));
		torch('#fbf4e6', 4.4, [120, 170, 170], [10, 44, 0], 24, 600, .8); torch('#94c4d2', 4, [-160, 190, -110], [0, 50, 0], 30, 700); lamp(AMBER, 2, [2, 70, 34], 60); lamp(AMBER, 1.6, [0, 46, 26], 50);
		scene.add(lift(data, 5, 62));
		const sweep = { body: [-4, 0, 0], armR: [120, 0, 6], armL: [104, -30, 0], head: [16, 0, 0], legL: [14, 0, -5], legR: [-12, 0, 6] };
		const up = [worker(data, { at: [-44.6, 62, 2.5], yaw: -78, broom: 'R', pose: sweep }), worker(data, { at: [-44, 62, 11], yaw: -98, broom: 'R', hat: [226, 220, 204], pose: { ...sweep, armR: [138, 0, 0] } })]; scene.add(...up); lamp('#ffe2b0', 2.2, [-46, 71, 16], 26);
		for (const m of up) { const t = m.userData.brush(); crumbs(t, 70, 6, .5, [-.2, -1, .4]); mist(4, [t.x - 2, t.x + 2, t.y - 8, t.y, t.z - 1, t.z + 3], 8, '#a08f74', .14); }
		// two of the crew look up from the square
		scene.add(worker(data, { at: [-33.5, .4, 77], yaw: -24, broom: 'R', hold: [-10, 0, 0], pose: { armR: [20, 0, 10], armL: [6, 0, -8], head: [34, 0, 0], legL: [4, 0, -3], legR: [-4, 0, 3] } }), worker(data, { at: [-23.5, .4, 73], yaw: -4, hat: [226, 220, 204], broom: 'L', pose: { armL: [152, 0, -12], armR: [4, 0, 8], head: [36, 0, 0], legL: [-5, 0, -3], legR: [4, 0, 3] } }));
		torch('#dfeaea', 2.2, [-50, 26, 106], [-29, 3, 75], 15, 200, 1);
		mist(16, [-90, 90, 2, 12, -40, 50], 60, '#8fa099', .07); motes(70, [-60, 20, 4, 60, 30, 80], '#ffe0b0', .35); scene.add(sprite(dot, new V3(3, 71, 30), 30, '#ff9a34', .22, true));
		aim([-30, 6, 98], [-23, 33.4, 0], 65); glints([[.727, .213, 8], [.693, .232, 6], [.728, .575, 9], [.785, .345, 7]].map(([x, y, k]) => [...seen(x, y, w, h).toArray(), k])); const front = layer(w, h, { exposure: 1.32, radius: 4, glow: .55 });
		return canvas(w, h, g => {
			sky(g, w, h, ['#1d2523', '#4a5651', '#5b6762', '#3a4340'], { x: .64, y: .2, r: .42, a: .5, clouds: .16 }); g.drawImage(front, 0, 0); shade(g, w, h, .72);
			title(g, 'CLEAN', 88 * u, 214 * u, 172 * u, { space: 4 * u }); title(g, 'THE GIANT', 92 * u, 322 * u, 97 * u, { space: 3 * u, c: AMBER, wear: .3 }); grain(g, w, h, 5);
		});
	},
	icon() { // the face of the giant: the eye wakes up under the brush
		const w = W2 > 1000 ? 1024 : 512, h = w; reset(); fogOf('#2b3431', .0062); air('#7f918c', '#4b5651', '#12100d', .34, '#15120f', [[70, 50, 50, 60, 2.4], [-70, 40, 30, 30, .7]]);
		halfHead({ x: .3, power: .75, shine: .95 });
		torch('#f3f4f2', 3.1, [70, 92, 90], [8, 72, 16], 12, 400, .8); torch('#8fbecb', 3.4, [-70, 120, -30], [0, 78, 10], 24, 400); lamp(AMBER, 1.5, [2.6, 70, 28], 26); torch('#d6e6e6', 2, [-26, 74, 74], [-4, 64, 30], 12, 200, 1);
		const floor = 60.4, man = worker(data, { at: [-5, floor, 32.4], yaw: -12, broom: 'R', pose: { body: [-6, 0, 0], armR: [148, 0, 8], armL: [126, -34, 0], head: [26, 0, 0], legL: [16, 0, -5], legR: [-12, 0, 6] } });
		scene.add(lift(data, 8, floor, { tower: false, skip: d => d.f[0] > 0 || d.f[0] < -17 || d.m === 'Neon' }), man);
		const tip = man.userData.brush(); crumbs(tip.clone().add(new V3(-.6, -1, 0)), 95, 4.2, .27, [-.35, -1.15, .5]); motes(46, [tip.x - 7, tip.x + 7, tip.y - 6, tip.y + 6, tip.z - 1, tip.z + 8], '#ffd9a0', .13); mist(7, [tip.x - 3, tip.x + 1, tip.y - 4, tip.y, tip.z, tip.z + 3], 6, '#8d7f68', .1);
		aim([-5.2, 61.6, 54], [.1, 72.6, 20], 43.5); const front = layer(w, h, { exposure: 1.12, radius: 2.4, glow: .45 });
		return canvas(w, h, g => { wash(g, w, h, '#222d2a', '#53645e', '#26302d', '#0c0e0d'); g.drawImage(front, 0, 0); shade(g, w, h, .7); grain(g, w, h, 5); });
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
	if (!data) [data, streets] = await Promise.all(['/promo.json', '/lobby.json'].map(async f => (await fetch(f)).json()));
	await Promise.all(['60px "Luckiest Guy"', '700 60px Fredoka', '900 60px Montserrat', '60px Michroma'].map(f => document.fonts.load(f, 'CLEAN').catch(() => 0)));
	const t = performance.now(), c = show(pictures[name]()); return await save(c, name + (type === 'jpg' ? '.jpg' : '.png'), type === 'jpg' ? 'image/jpeg' : 'image/png') + ` in ${((performance.now() - t) / 1000).toFixed(1)} s`;
}
