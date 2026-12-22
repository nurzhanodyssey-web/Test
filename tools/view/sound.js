// The music and the noises of the film. Everything is made here from waves and noise: no recordings and
// nothing from the Roblox library, so the video can be shown anywhere.
//   const sound = await soundtrack()      an AudioBuffer, 48 kHz, stereo, as long as the film
//   await seeSound(sound, 'sound')        loudness and spectrum as a picture, build/view/sound.jpg
const FILM = 28, RATE = 48000;

async function soundtrack(only) { // only: 'music' or 'noise' to look at one of them
	const A = new OfflineAudioContext(2, FILM * RATE, RATE);
	let dice = 11; const some = (a = 0, b = 1) => { dice = dice * 16807 % 2147483647; return a + (b - a) * dice / 2147483647; };
	const hz = n => { const m = /^([A-G])([#b]?)(\d)$/.exec(n); return 440 * 2 ** (({ C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 }[m[1]] + (m[2] === '#' ? 1 : m[2] ? -1 : 0) - 9) / 12 + +m[3] - 4); };

	// ------------------------------------------------------------ the desk: music and noises, one hall, a limiter
	const gain = (v, to) => { const g = A.createGain(); g.gain.value = v; if (to) g.connect(to); return g; };
	const drive = (k, to) => { const w = A.createWaveShaper(), c = new Float32Array(2049); for (let i = 0; i < 2049; i++) c[i] = Math.tanh((i / 1024 - 1) * k) / Math.tanh(k); w.curve = c; w.oversample = '2x'; if (to) w.connect(to); return w; };
	const tune = (type, f, db, q, to) => { const b = A.createBiquadFilter(); b.type = type; b.frequency.value = f; b.gain.value = db; b.Q.value = q; b.connect(to); return b; }; // less rumble, more air
	const master = gain(1, tune('highpass', 44, 0, .7, tune('lowshelf', 120, -5.5, 1, tune('peaking', 2600, 2, .7, tune('highshelf', 5200, 4, 1, A.destination))))), duck = gain(1, only === 'noise' ? null : master), music = gain(1, duck), noise = gain(1, only === 'music' ? null : master);
	const hall = A.createConvolver(), room = A.createBuffer(2, 2.6 * RATE, RATE);
	for (let c = 0; c < 2; c++) { const d = room.getChannelData(c); let low = 0; for (let i = 0; i < d.length; i++) { const t = i / RATE, k = .5 * Math.exp(-t * 1.6) + .06; low += (some(-1, 1) - low) * k; d[i] = low * Math.exp(-t * 2.5) * Math.min(1, t / .012) * (1 + 1.2 * Math.exp(-t * 14)); } }
	hall.buffer = room; hall.connect(gain(.62, master)); const wet = gain(1, hall);
	const white = A.createBuffer(1, 2 * RATE, RATE); { const d = white.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = some(-1, 1); }

	// ------------------------------------------------------------ voices
	const out = (n, o) => { if (o.pan) { const p = A.createStereoPanner(); p.pan.value = o.pan; n = n.connect(p); } n.connect(o.to || noise); if (o.wet) n.connect(gain(o.wet, wet)); };
	const env = (t, o) => { // louder during `a`, stays for `hold`, dies away during `d`
		const g = gain(0), v = o.vol, a = o.a || .003, h = o.hold || 0, p = g.gain; if (o.rise) { p.setValueAtTime(v * .015, t); p.exponentialRampToValueAtTime(v, t + a); } else { p.setValueAtTime(0, t); p.linearRampToValueAtTime(v, t + a); }
		p.setValueAtTime(v, t + a + h); p.setTargetAtTime(0, t + a + h, o.d / 5); return [g, t + a + h + o.d * 1.35];
	};
	const shake = (n, t, end, f, deep) => { const g = gain(1 - deep / 2), l = A.createOscillator(); l.frequency.value = f; l.connect(gain(deep / 2)).connect(g.gain); l.start(t); l.stop(end); return n.connect(g); }; // tremble: growl, motor, sizzle
	// a voice is built one second before it is heard: thousands of waiting ones would make everything slow
	const plan = [], later = make => (t, ...x) => plan.push([t, () => make(t, ...x)]);
	const hiss = later((t, o) => {
		const s = A.createBufferSource(), f = A.createBiquadFilter(), [g, end] = env(t, o); s.buffer = white; s.loop = true; f.type = o.type || 'bandpass'; f.Q.value = o.q || .8; f.frequency.setValueAtTime(o.f, t); if (o.f1) f.frequency.exponentialRampToValueAtTime(o.f1, t + (o.sweep || end - t)); if (o.f2) f.frequency.exponentialRampToValueAtTime(o.f2, end);
		let n = s.connect(f); if (o.shake) n = shake(n, t, end, ...o.shake); if (o.drive) n = n.connect(drive(o.drive)); out(n.connect(g), o); s.start(t, some(0, 1.9)); s.stop(end);
	});
	const tone = later((t, o) => {
		const s = A.createOscillator(), [g, end] = env(t, o); s.type = o.type || 'sine'; s.frequency.setValueAtTime(o.f, t); if (o.f1) s.frequency.exponentialRampToValueAtTime(o.f1, t + (o.sweep || end - t)); if (o.f2) s.frequency.exponentialRampToValueAtTime(o.f2, end);
		let n = s; if (o.lp) { const f = A.createBiquadFilter(); f.type = o.kind || 'lowpass'; f.Q.value = o.q || .7; f.frequency.setValueAtTime(o.lp, t); if (o.lp1) f.frequency.exponentialRampToValueAtTime(o.lp1, end); n = n.connect(f); }
		if (o.shake) n = shake(n, t, end, ...o.shake); if (o.drive) n = n.connect(drive(o.drive)); out(n.connect(g), o); s.start(t); s.stop(end);
	});
	const stack = later((t, notes, o) => { // a chord of saws behind one filter: strings, brass, pads, bass
		const f = A.createBiquadFilter(), [g, end] = env(t, o); f.type = 'lowpass'; f.Q.value = o.q || .8; f.frequency.setValueAtTime(o.lp[0], t); f.frequency.exponentialRampToValueAtTime(o.lp[1], t + o.lpa); f.frequency.exponentialRampToValueAtTime(o.lp[2], end);
		const spread = o.spread || [-9, 7], one = gain(1 / Math.sqrt(notes.length * spread.length), f);
		for (const n of notes) for (const d of spread) { const s = A.createOscillator(); s.type = o.type || 'sawtooth'; s.frequency.value = hz(n); s.detune.setValueAtTime(d + (o.scoop || 0), t); if (o.scoop) s.detune.linearRampToValueAtTime(d, t + .07); s.connect(one); s.start(t); s.stop(end); }
		let n = f; if (o.drive) n = n.connect(drive(o.drive)); out(n.connect(g), o);
	});

	// ------------------------------------------------------------ the band
	const kick = (t, v = 1) => { tone(t, { f: 190, f1: 52, sweep: .09, vol: .72 * v, d: .22, to: music }); hiss(t, { type: 'highpass', f: 2500, vol: .16 * v, d: .015, to: music }); };
	const taiko = (t, v = 1, f = 120) => { tone(t, { f: f * 1.15, f1: f * .46, sweep: .16, vol: .46 * v, d: .38, to: music, wet: .28, pan: some(-.25, .25) }); hiss(t, { type: 'lowpass', f: 1100, f1: 240, vol: .3 * v, d: .1, to: music, wet: .2 }); };
	const snare = (t, v = 1) => { hiss(t, { f: 2300, q: .5, vol: .42 * v, d: .17, to: music, wet: .16 }); tone(t, { type: 'triangle', f: 240, f1: 175, vol: .3 * v, d: .1, to: music }); };
	const clap = (t, v = 1) => { for (const k of [0, .011, .023]) hiss(t + k, { f: 1500, q: 1.1, vol: .4 * v, d: k > .02 ? .16 : .02, to: music, wet: .14, pan: k * 12 - .15 }); };
	const hat = (t, v = 1, d = .04) => hiss(t, { type: 'highpass', f: 8200, vol: .13 * v, d, to: music, pan: .22 });
	const crash = (t, v = 1) => { hiss(t, { type: 'highpass', f: 5600, f1: 3600, vol: .3 * v, d: 1.9, to: music, wet: .25 }); for (const f of [3170, 4231, 5393, 6661]) tone(t, { type: 'square', f, vol: .012 * v, d: 1.1, to: music, pan: some(-.6, .6) }); };
	const strings = (t, notes, v = 1) => stack(t, notes, { vol: .17 * v, a: .007, d: .14, lp: [1000, 3400, 900], lpa: .02, spread: [-10, 0, 9], wet: .2, to: music, pan: some(-.18, .18) });
	const brass = (t, notes, len, v = 1) => stack(t, notes, { vol: .3 * v, a: .03, hold: len * .66, d: .25 + len * .3, lp: [380, 2900, 1000], lpa: .1, spread: [-9, -3, 4, 11], scoop: -40, drive: 1.6, wet: .3, to: music });
	const pad = (t, notes, len, v = 1, open = 1700) => stack(t, notes, { vol: .16 * v, a: Math.min(.35, len * .3), hold: len * .6, d: .7, lp: [500, open, 600], lpa: len * .7, spread: [-13, -4, 5, 14], wet: .45, to: music });
	const bass = (t, n, len, v = 1) => { stack(t, [n], { vol: .22 * v, a: .004, hold: len * .35, d: len * .6, lp: [1900, 1100, 300], lpa: .03, spread: [-4, 5], q: 2, drive: 1.5, to: music }); tone(t, { f: hz(n) / (hz(n) > 90 ? 2 : 1), vol: .13 * v, hold: len * .4, d: len * .5, to: music }); };
	const braam = (t, notes, len, v = 1) => { stack(t, notes, { vol: .5 * v, a: .02, hold: len * .35, d: len * .8, lp: [260, 1900, 200], lpa: .16, spread: [-14, -5, 6, 15], scoop: -60, drive: 3, q: 1.4, wet: .35, to: music }); tone(t, { f: hz(notes[0]), vol: .26 * v, hold: len * .4, d: len * .7, to: music }); };
	const bell = later((t, n, v = 1, d = 1.3, to = music) => { const f = typeof n === 'number' ? n : hz(n), s = A.createOscillator(), m = A.createOscillator(), k = gain(f * 1.7), [g, end] = env(t, { vol: .13 * v, a: .002, d }); s.frequency.value = f; m.frequency.value = f * 3.007; k.gain.setValueAtTime(f * 1.7, t); k.gain.setTargetAtTime(0, t, d / 9); m.connect(k).connect(s.frequency); out(s.connect(g), { to, wet: .4, pan: some(-.35, .35) }); for (const o of [s, m]) { o.start(t); o.stop(end); } });
	const pluck = (t, n, v = 1) => { const f = hz(n); tone(t, { type: 'triangle', f, vol: .26 * v, d: .3, to: music, wet: .16 }); tone(t, { f: f * 4, vol: .07 * v, d: .07, to: music }); tone(t, { type: 'square', f, vol: .045 * v, d: .12, lp: 3200, lp1: 700, to: music }); };
	const chop = (t, notes, v = 1) => stack(t, notes, { vol: .13 * v, a: .004, d: .12, lp: [2600, 3000, 700], lpa: .01, spread: [-7, 8], wet: .12, to: music, pan: -.2 });
	const riser = (t, end, v = 1) => { hiss(t, { f: 350, f1: 6500, sweep: end - t, q: 1.1, vol: .3 * v, a: end - t, rise: true, d: .04, to: music, wet: .15 }); stackRise(t, end, v); };
	const stackRise = (t, end, v) => tone(t, { type: 'sawtooth', f: hz('D3'), f1: hz('D5'), sweep: end - t, lp: 700, lp1: 3800, vol: .09 * v, a: end - t, rise: true, d: .04, to: music, wet: .2 });
	const silence = (t, end) => { duck.gain.setTargetAtTime(0, t, .012); duck.gain.setTargetAtTime(1, end, .002); }; // everybody holds the breath before a hit
	const under = (t, deep, back = .22) => { duck.gain.setTargetAtTime(1 - deep, t, .01); duck.gain.setTargetAtTime(1, t + .1, back); }; // the music steps back behind a big noise

	// ------------------------------------------------------------ the noises
	const boom = (t, v = 1) => { tone(t, { f: 125, f1: 36, sweep: .4, vol: .75 * v, d: .8, drive: 1.6 }); hiss(t, { type: 'lowpass', f: 1500, f1: 90, vol: .55 * v, d: .8, wet: .35 }); };
	const explosion = (t, v = 1, pan = 0) => {
		tone(t, { f: 105, f1: 36, sweep: .5, vol: .65 * v, d: .7, drive: 2 }); hiss(t, { type: 'lowpass', f: 5200, f1: 110, sweep: .9, vol: 1.05 * v, d: 1.2, drive: 2.4, wet: .32, pan }); hiss(t, { f: 900, f1: 300, vol: .5 * v, d: .35, drive: 3, pan });
		for (let i = 0; i < 16; i++) hiss(t + .08 + some(0, 1) ** 2 * 1.1, { f: some(900, 4800), q: 3, vol: some(.06, .22) * v, d: some(.02, .07), pan: some(-.7, .7), wet: .2 });
	};
	const step = (t, v = 1) => { tone(t, { f: 84, f1: 31, sweep: .2, vol: .85 * v, d: .45, drive: 1.6 }); hiss(t, { type: 'lowpass', f: 900, f1: 160, vol: .42 * v, d: .22, wet: .25 }); [213, 371, 529, 817, 1193].forEach((f, i) => tone(t + .008, { type: 'triangle', f, vol: .085 * v, d: .34 - i * .05, wet: .3 })); };
	const roar = later((t, len, up = 1) => { // a machine that is angry: two low saws that growl through a throat of three filters
		const [g, end] = env(t, { vol: .62, a: .07, hold: len * .5, d: len * .6 }), mouth = drive(5), sum = gain(1);
		for (const [f, k] of [[58, 1], [87.4, .8], [116.6, .5]]) { const s = A.createOscillator(); s.type = 'sawtooth'; s.frequency.setValueAtTime(f * .8 * up, t); s.frequency.exponentialRampToValueAtTime(f * 1.5 * up, t + len * .28); s.frequency.exponentialRampToValueAtTime(f * .7 * up, end); s.connect(gain(k * .5, mouth)); s.start(t); s.stop(end); }
		const h = A.createBufferSource(); h.buffer = white; h.loop = true; h.connect(gain(.35, mouth)); h.start(t); h.stop(end);
		const growl = shake(mouth, t, end, 29 * up, .75); for (const [f, f1, q, k] of [[380, 260, 3, 1], [980, 620, 4, .8], [2500, 1700, 5, .5]]) { const b = A.createBiquadFilter(); b.type = 'bandpass'; b.Q.value = q; b.frequency.setValueAtTime(f * .7, t); b.frequency.exponentialRampToValueAtTime(f * 1.25, t + len * .3); b.frequency.exponentialRampToValueAtTime(f1, end); growl.connect(b).connect(gain(k * 1.5, sum)); }
		out(sum.connect(g), { wet: .4 });
	});
	const clang = t => { [411, 987, 1523, 2237, 3119, 4311, 5791, 7349].forEach((f, i) => { tone(t, { f, vol: .15 - i * .012, d: 2.1 - i * .2, wet: .45, pan: i % 2 ? .3 : -.3 }); tone(t, { f: f * 1.006, vol: .08 - i * .007, d: 1.6 - i * .15 }); }); hiss(t, { type: 'highpass', f: 3000, vol: .7, d: .07, wet: .4 }); hiss(t, { f: 1800, q: .6, vol: .5, d: .14, drive: 3 }); boom(t, 1); };
	const swish = (t, v = 1, len = .4) => hiss(t, { f: 380, f1: 3600, f2: 900, sweep: len * .5, q: 1.5, vol: .42 * v, a: len * .45, d: len * .55, wet: .15 });
	const servo = (t, len, f = 70, v = 1) => { tone(t, { type: 'sawtooth', f, f1: f * 2.1, sweep: len * .7, kind: 'bandpass', lp: 700, lp1: 1500, q: 1.6, shake: [41, .7], vol: .34 * v, a: .05, hold: len * .6, d: .2, wet: .25 }); tone(t, { f: f * 9, f1: f * 15, sweep: len, vol: .05 * v, a: .08, hold: len * .6, d: .2, wet: .3 }); hiss(t + len, { f: 1400, q: 2, vol: .3 * v, d: .1, wet: .3 }); };
	const spray = (t, end, strong) => { const hold = end - t - .12; hiss(t, { type: 'highpass', f: strong ? 1500 : 1000, vol: strong ? .12 : .085, a: .07, hold, d: .12, shake: [11, .25], pan: .1 }); hiss(t, { f: strong ? 3600 : 2100, q: .9, vol: strong ? .14 : .13, a: .07, hold, d: .12, shake: [17, .35], pan: -.15, wet: .08 }); hiss(t, { f: 430, q: 2, vol: .12, a: .07, hold, d: .12, shake: [8, .8] }); };
	const pop = (t, up, v = 1) => { tone(t, { f: 330 * up, f1: 980 * up, sweep: .06, vol: .2 * v, d: .09, pan: some(-.4, .4), wet: .1 }); hiss(t, { f: 1900 * up, q: 1.4, vol: .16 * v, d: .05, pan: some(-.4, .4) }); };
	const sparkle = (t, notes, gap = .05, v = 1) => notes.forEach((n, i) => bell(t + i * gap, n, .62 * v, .9, noise));

	// ------------------------------------------------------------ 0.0 the sleeping giant: wind, a far melody, something creaks
	hiss(0, { type: 'lowpass', f: 420, f1: 900, sweep: 3, vol: .16, a: .5, hold: 1.9, d: .5, shake: [.9, .5] }); hiss(0, { f: 1500, q: 2.5, vol: .05, a: .6, hold: 1.8, d: .5, shake: [.6, .9], pan: -.4 });
	pad(0, ['D2', 'A2', 'D3', 'F3', 'A3'], 2.9, .75, 1300); tone(0, { f: hz('D2'), vol: .06, a: .5, hold: 1.8, d: .6, to: music });
	[['A5', .3], ['F5', .7], ['E5', 1.1], ['D5', 1.5], ['A4', 1.9]].forEach(([n, t]) => { bell(t, n, 1.25, 1.6); bell(t + .3, n, .4, 1.2); });
	servo(.9, .8, 34, .5); boom(.12, .3); riser(1.5, 2.93, 1.15); for (const [t, v] of [[2.2, .35], [2.4, .45], [2.6, .6], [2.7, .7], [2.8, .85]]) taiko(t, v); silence(2.93, 2.997);

	// ------------------------------------------------------------ 3.0 the chase: D minor, a beat is 0.4 s
	const CHASE = [[3, ['D', 'D', 'A', 'D', 'F', 'D', 'A', 'E'], [3, 3, 3, 3, 3, 3, 3, 3], ['D2', 'D3', 'A3', 'D4', 'F4']], [4.4, ['B', 'B', 'F', 'B', 'D', 'B', 'F', 'C'], [2, 2, 3, 2, 3, 2, 3, 3], ['Bb1', 'Bb2', 'F3', 'D4', 'F4']], [6, ['G', 'G', 'D', 'G', 'B', 'G', 'D', 'A'], [2, 2, 3, 2, 2, 2, 3, 2], ['G1', 'G2', 'D3', 'Bb3', 'D4', 'G4']], [7.2, ['A', 'A', 'E', 'A', 'C#', 'A', 'E', 'G'], [2, 2, 3, 2, 3, 2, 3, 3], ['A1', 'A2', 'E3', 'C#4', 'E4', 'A4']], [8.4]];
	CHASE.forEach(([from, run, oct, chord], i) => {
		if (!run) return; const to = CHASE[i + 1][0], flat = n => n === 'B' ? 'Bb' : n;
		for (let k = 0, t = from; t < to - .01; k++, t = from + k * .1) { const n = flat(run[k % 8]), o = oct[k % 8], v = [1, .55, .75, .55, .9, .55, .75, .65][k % 8]; strings(t, [n + o, n + (o + 1)], v); if (k % 2 === 0) bass(t, chord[0], .17, k % 4 ? .7 : 1); }
		brass(from, chord.slice(1), Math.min(1.1, to - from - .15), 1 + i * .08); if (i) crash(from, .6);
	});
	braam(3, ['D1', 'D2', 'A2'], 1.5, 1.05); crash(3, 1); boom(3, .8);
	for (let k = 0; k < 54; k++) { const t = 3 + k * .1; if (k % 8 === 0) kick(t); if (k % 8 === 4) snare(t, .9); if (k % 2) hat(t, .8); taiko(t, [.75, .2, .35, .2, .55, .2, .35, .45][k % 8] * (k > 47 ? 1.3 : 1), k % 8 ? 128 : 100); }
	for (let k = 0; k < 8; k++) snare(8 + k * .05, .35 + k * .09); swish(8.05, .8, .5);
	for (const [t, len, up] of [[3, 1.25, 1], [5, 1.05, 1.18], [6.7, .7, .92]]) { roar(t, len, up); tone(t, { f: 62 * up, f1: 38, vol: .35, a: .06, hold: len * .4, d: len * .5 }); }
	for (let t = 3.05, k = 0; t < 8.35; t += .176, k++) { hiss(t, { type: 'lowpass', f: 1900, f1: 500, vol: .17, d: .05, pan: k % 2 ? .12 : -.12 }); tone(t, { f: 190, f1: 95, vol: .12, d: .05 }); } // the hero runs
	swish(3.75, .7, .7); swish(5.4, .7, .7); swish(6.6, .7, .7); swish(7.45, .7, .7); // cars fly

	// ------------------------------------------------------------ 8.4 washing: D major, light and quick
	const WASH = [[8.4, 9.6, ['D2', 'D3'], ['D4', 'F#4', 'A4'], ['F#5', 'A5', 'D6', 'A5', 'B5', 'A5']], [9.6, 10.6, ['C#2', 'C#3'], ['C#4', 'E4', 'A4'], ['E5', 'A5', 'C#6', 'B5', 'A5']], [10.6, 11.8, ['B1', 'B2'], ['D4', 'F#4', 'B4'], ['F#5', 'B5', 'D6', 'F#6', 'E6', 'D6']], [11.8, 13, ['G1', 'G2'], ['D4', 'G4', 'B4'], ['B5', 'D6', 'G6', 'F#6', 'E6', 'D6']], [13, 14.2, ['E2', 'E3'], ['E4', 'G4', 'B4'], ['G5', 'B5', 'E6', 'G6', 'F#6', 'E6']], [14.2, 15.4, ['A1', 'A2'], ['E4', 'A4', 'C#5'], ['A5', 'C#6', 'E6', 'A6', 'C#6', 'E6']]];
	for (const [from, to, low, chord, tune] of WASH) {
		pad(from, chord, to - from, .55, 2400);
		for (let k = 0, t = from; t < to - .01; k++, t = from + k * .2) { bass(t, low[k % 2], .16, k % 2 ? .75 : 1); if (k % 2) { chop(t, chord); hat(t, 1.1, .07); } hat(t, .6); hat(t + .1, .45); pluck(t, tune[k % 6], 1); if (from >= 10.6) pluck(t + .1, chord[k % 3].replace('4', '5'), .4); if (from >= 13) bell(t + .1, tune[(k + 2) % 6].replace('6', '7').replace('5', '6'), .35, .5); }
	}
	for (const [from, n] of [[8.4, 11], [10.6, 12], [13, 12]]) { crash(from, .55); for (let k = 0; k < n; k++) { const t = from + k * .2; if (k % 4 === 0) kick(t, .95); if (k % 4 === 2) clap(t); if (k % 8 === 5) kick(t, .5); } }
	spray(8.45, 10.58, false); spray(10.62, 12.98, true); swish(10.42, .6, .36); swish(12.82, .6, .36);
	sparkle(13.02, ['D5', 'F#5', 'A5', 'D6', 'F#6', 'A6'], .04, .9); // a better tool
	for (let t = 13.1; t < 15.3; t += .028) tone(t, { f: hz(['D7', 'E7', 'F#6', 'A6', 'B6', 'D6'][Math.floor(some(0, 6))]) * some(.995, 1.005), vol: some(.012, .04), d: .1, pan: some(-.8, .8), wet: .25 });
	tone(13.05, { type: 'sawtooth', f: hz('A4'), f1: hz('D5'), sweep: 2.2, kind: 'bandpass', lp: 1500, lp1: 3200, q: 2, shake: [23, .8], vol: .1, a: .1, hold: 2, d: .15, wet: .2 }); hiss(13.05, { f: 5200, q: 1.5, vol: .07, a: .1, hold: 2, d: .15, shake: [19, .6] });

	// ------------------------------------------------------------ 15.4 the heart: quiet, a pulse, a flash; 17.6 the eyes
	pad(15.4, ['B2', 'F#3', 'A3', 'D4', 'E4'], 1, 1.25, 1500); pad(16.35, ['G2', 'D3', 'B3', 'D4', 'F#4', 'A4'], 1.2, 1.5, 2600);
	for (const [t, v] of [[15.42, .8], [15.64, .5], [16, .9], [16.6, .7], [16.82, .45], [17.18, .8], [17.4, .5]]) tone(t, { f: 72, f1: 42, sweep: .1, vol: .85 * v, d: .26, to: music });
	servo(15.42, .72, 62, .8); boom(16.35, .7); swish(16.1, .8, .5); sparkle(16.37, ['D5', 'G5', 'B5', 'D6', 'F#6', 'A6', 'D7'], .045, 1.2); riser(16.5, 17.55, .8);
	pad(17.6, ['A1', 'E2', 'A2', 'E3'], .5, 1.1, 700); tone(17.6, { type: 'sawtooth', f: hz('D1'), f1: hz('D2'), sweep: .42, lp: 200, lp1: 2400, vol: .22, a: .38, rise: true, d: .06, wet: .3 });
	pad(18, ['D2', 'A2', 'D3', 'A3', 'D4', 'E4', 'A4'], .75, 1.7, 3000); boom(18, .75); tone(18, { type: 'sawtooth', f: 180, f1: 2100, sweep: .14, lp: 5000, vol: .16, a: .01, hold: .08, d: .25, wet: .4 }); sparkle(18.02, ['A5', 'D6', 'A6', 'D7'], .035, 1.1); riser(18.1, 18.63, .8); silence(18.63, 18.697);

	// ------------------------------------------------------------ 18.7 it stands up: the theme, big drums
	const STAND = [[18.7, 19.5, ['D', 'D', 'A', 'D', 'F', 'D', 'A', 'E'], [3, 3, 3, 3, 3, 3, 3, 3], ['D2', 'D3', 'A3', 'D4']], [19.5, 20.3, ['Bb', 'Bb', 'F', 'Bb', 'D', 'Bb', 'F', 'D'], [2, 2, 3, 2, 3, 2, 3, 3], ['Bb1', 'Bb2', 'F3', 'D4']], [20.3, 21.3, ['F', 'F', 'C', 'F', 'A', 'F', 'C', 'A'], [2, 2, 3, 2, 2, 2, 3, 2], ['F1', 'F2', 'C3', 'A3', 'C4']], [21.3, 21.7, ['C', 'E', 'G', 'C'], [3, 3, 3, 4], ['C2', 'C3', 'G3', 'C4']], [22.1, 22.9, ['Bb', 'Bb', 'F', 'Bb', 'D', 'Bb', 'F', 'D'], [2, 2, 3, 2, 3, 2, 3, 3], ['Bb1', 'Bb2', 'F3', 'D4']], [22.9, 24.1, ['C', 'C', 'G', 'C', 'E', 'C', 'G', 'E'], [3, 3, 3, 3, 3, 3, 3, 3], ['C2', 'C3', 'G3', 'E4']], [24.1, 25.3, ['A', 'A', 'E', 'A', 'C#', 'A', 'E', 'G'], [2, 2, 3, 2, 3, 2, 3, 3], ['A1', 'A2', 'E3', 'C#4', 'E4']]];
	for (const [from, to, run, oct, chord] of STAND) { for (let k = 0, t = from; t < to - .01; k++, t = from + k * .1) { const i = k % run.length; strings(t, [run[i] + oct[i], run[i] + (oct[i] + 1)], k % 4 ? .6 : .95); if (k % 2 === 0) bass(t, chord[0], .17, k % 4 ? .7 : 1); } brass(from, chord.slice(1), to - from - .1, .72); }
	for (const [t, n, len] of [[18.7, 'D', .32], [19.1, 'A', .32], [19.5, 'D+', .52], [20.1, 'C+', .16], [20.3, 'F+', .7], [21.1, 'E+', .16], [21.3, 'G+', .34], [21.92, 'F+', .5], [22.5, 'D+', .34], [22.9, 'G+', .5], [23.5, 'E+', .26], [23.8, 'G+', .26], [24.1, 'A+', .85]]) { const o = n.endsWith('+') ? 5 : 4, k = n[0]; brass(t, [k + (o - 1), k + o], len, 1.05); if (o === 5) pluck(t, k + 6, .35); }
	for (const [from, to] of [[18.7, 21.7], [22.1, 25.3]]) for (let k = 0, t = from; t < to - .01; k++, t = from + k * .1) { if (k % 4 === 0) kick(t, k % 8 ? .8 : 1); if (k % 8 === 4) snare(t, 1); if (k % 2) hat(t, .8); taiko(t, [1, .25, .4, .25, .75, .25, .5, .55][k % 8] * .8, k % 8 ? 124 : 96); }
	crash(18.7, 1); boom(18.7, .8); crash(20.3, .8); crash(22.9, .8); crash(24.1, .7); servo(19.05, .6, 48, 1); servo(19.7, .5, 54, 1); boom(20.3, 1); under(20.3, .3); tone(20.32, { type: 'triangle', f: 2100, f1: 3900, vol: .07, a: .02, d: .8, wet: .5 });
	// the sword: a breath, then steel
	swish(21.34, 1.2, .62); silence(21.7, 21.915); clang(21.92); braam(21.92, ['Bb1', 'F2', 'Bb2'], .9, 1); crash(21.92, 1);
	// beams against each other
	tone(22.7, { type: 'sawtooth', f: 90, f1: 760, sweep: .3, lp: 900, lp1: 5000, vol: .16, a: .22, rise: true, d: .1, wet: .3 }); tone(22.98, { type: 'sawtooth', f: 74, f1: 61, lp: 3200, lp1: 900, shake: [58, .8], drive: 3, vol: .34, a: .02, hold: .75, d: .25, wet: .3 }); tone(22.98, { type: 'square', f: 148, f1: 122, lp: 2600, lp1: 800, shake: [37, .7], vol: .12, a: .02, hold: .75, d: .25, pan: .3 }); hiss(22.98, { type: 'highpass', f: 4200, vol: .13, a: .02, hold: .75, d: .25, shake: [44, .8] }); under(23.1, .35);
	// the hero burns the joint
	tone(24.12, { type: 'sawtooth', f: 1180, f1: 1240, kind: 'bandpass', lp: 2300, lp1: 3000, q: 2, shake: [52, .7], vol: .11, a: .02, hold: 1, d: .12, wet: .15 }); hiss(24.12, { f: 5200, q: 1.2, vol: .07, a: .02, hold: 1, d: .12, shake: [31, .9] }); boom(24.65, .95); explosion(24.65, .45); under(24.65, .3);
	for (let k = 0; k < 8; k++) { snare(24.9 + k * .05, .3 + k * .1); taiko(24.9 + k * .05, .3 + k * .07, 140 - k * 4); } silence(25.32, 25.397);

	// ------------------------------------------------------------ 25.4 the name: D major, everybody
	brass(25.4, ['D2', 'A2', 'D3', 'F#3', 'A3', 'D4', 'F#4', 'A4', 'D5'], 1.35, 1.7); pad(25.4, ['D3', 'A3', 'D4', 'F#4', 'A4', 'D5'], 1.9, 1.7, 3200); braam(25.4, ['D1', 'D2', 'A2'], 1.5, .7); crash(25.4, 1.1); boom(25.4, 1); kick(25.4, 1.1); taiko(25.4, 1.1, 92);
	for (const [t, v] of [[25.8, .5], [26, .6], [26.2, .95]]) taiko(t, v, 104); crash(26.2, .5);
	sparkle(25.5, ['D6', 'F#6', 'A6', 'D7'], .05, 1.3); sparkle(25.9, ['F#6', 'A6', 'D7', 'F#7'], .05, 1.1); sparkle(26.4, ['A6', 'D7', 'F#7', 'A7'], .05, 1);
	[['D5', 25.6], ['A5', 25.8], ['D6', 26], ['F#6', 26.2]].forEach(([n, t]) => { pluck(t, n, .9); bell(t, n, 1, 1.6); });

	// ------------------------------------------------------------ what the film itself wrote down
	let lastPop = -1, chain = 0;
	lines.forEach((l, i) => {
		const t = (i + 1) / 30; if (t >= FILM || !l.includes('"sound"')) return; const heard = JSON.parse(l).sound || []; let pops = 0;
		for (const [name, speed] of heard) {
			if (name === 'Step') step(t, 1); else if (name === 'Explosion' && Math.abs(t - 21.93) > .1) { explosion(t, t > 20 ? .8 : 1, some(-.3, .3)); under(t, .4); }
			else if (name === 'Pop' && pops++ < 2) { chain = t - lastPop < .5 ? Math.min(chain + 1, 18) : 0; lastPop = t; pop(t + pops * .012, speed * (1 + chain * .035), .8); }
		}
	});

	// ------------------------------------------------------------ the end fades like the picture
	const fader = master.gain; fader.setValueAtTime(0, 0); fader.linearRampToValueAtTime(1.4, .25); for (const [t, v] of [[2.97, .95], [8.38, 1.25], [15.38, 1.35], [18.68, 1]]) fader.setTargetAtTime(v, t, .01); fader.setValueAtTime(1, 27.2); fader.linearRampToValueAtTime(0, 27.98);
	plan.sort((a, b) => a[0] - b[0]); let next = 0; const build = until => { while (next < plan.length && plan[next][0] < until) plan[next++][1](); };
	for (let t = .5; t < FILM; t += .5) A.suspend(t).then(() => { build(t + 1); state.sound = t; A.resume(); });
	build(1); return master && level(await A.startRendering());
}

// loudness as YouTube and TikTok measure it (ITU-R BS.1770), in LUFS
function loudness(b, from = 0, to = b.length / RATE) {
	const sum = []; for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let a = 0, e = 0, p = 0, q = 0, block = 0, n = 0, k = 0; for (let i = Math.floor(from * RATE); i < Math.min(d.length, to * RATE); i++) { const w = d[i] + 1.69065929318241 * a - .73248077421585 * e, x = 1.53512485958697 * w - 2.69169618940638 * a + 1.19839281085285 * e; e = a; a = w; const y = x + 1.99004745483398 * p - .99007225036621 * q, z = y - 2 * p + q; q = p; p = y; block += z * z; if (++n === 4800) { sum[k] = (sum[k] || 0) + block / 4800; k++; n = 0; block = 0; } } }
	const all = []; for (let i = 0; i + 4 <= sum.length; i++) all.push((sum[i] + sum[i + 1] + sum[i + 2] + sum[i + 3]) / 4); const db = l => -.691 + 10 * Math.log10(l.reduce((a, x) => a + x, 0) / Math.max(1, l.length) + 1e-12), on = all.filter(x => db([x]) > -70), gate = db(on) - 10; return db(on.filter(x => db([x]) > gate));
}
// brings the whole film to -14 LUFS; a limiter looks 6 ms ahead so that no peak goes over -1 dB
function level(b, goal = -14) {
	const L = b.getChannelData(0), R = b.getChannelData(1), N = L.length, look = 288, back = Math.exp(-1 / (.14 * RATE)), top = .891; let k = 10 ** ((goal - loudness(b)) / 20); b.raw = k;
	for (let round = 0; round < 3; round++) {
		const l = Float32Array.from(L, x => x * k), r = Float32Array.from(R, x => x * k), need = new Float32Array(N + look); for (let i = 0; i < N; i++) need[i] = Math.min(1, top / Math.max(top, Math.abs(l[i]), Math.abs(r[i]))); need.fill(1, N);
		const line = [], low = new Float32Array(N); for (let i = 0, h = 0; i < N + look; i++) { while (line.length > h && need[line[line.length - 1]] >= need[i]) line.pop(); line.push(i); if (line[h] < i - look) h++; if (i >= look) low[i - look] = need[line[h]]; }
		let g = 1, sum = look * 1, q = new Float32Array(look).fill(1), cut = 0; for (let i = 0; i < N; i++) { g = Math.min(low[i], 1 - (1 - g) * back); sum += g - q[i % look]; q[i % look] = g; const m = Math.min(sum / look, need[i]); l[i] *= m; r[i] *= m; cut = Math.max(cut, 1 - m); }
		const probe = { length: N, getChannelData: c => c ? r : l }, now = loudness(probe); b.cut = +(20 * Math.log10(1 - cut)).toFixed(1); b.lufs = +now.toFixed(1); if (Math.abs(now - goal) < .15 || round === 2) { L.set(l); R.set(r); return b; } k *= 10 ** ((goal - now) / 20);
	}
}

// a picture of the sound: loudness above, spectrum below (30 Hz ... 16 kHz, 40 dB of grey)
function spectrum(re) { const n = re.length, im = new Float32Array(n); for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b; if (i < j) [re[i], re[j]] = [re[j], re[i]]; } for (let s = 2; s <= n; s <<= 1) { const a = -2 * Math.PI / s; for (let i = 0; i < n; i += s) for (let k = 0; k < s / 2; k++) { const c = Math.cos(a * k), d = Math.sin(a * k), p = i + k, q = p + s / 2, x = re[q] * c - im[q] * d, y = re[q] * d + im[q] * c; re[q] = re[p] - x; im[q] = im[p] - y; re[p] += x; im[p] += y; } } return re.map((x, i) => Math.hypot(x, im[i])); }
async function seeSound(b, name) {
	const W = 1680, L = b.getChannelData(0), S = b.getChannelData(1), N = 4096, hop = L.length / W, loud = [];
	const c = canvas(W, 620, g => {
		g.fillStyle = '#0b0e14'; g.fillRect(0, 0, W, 620); const img = g.createImageData(W, 400);
		for (let x = 0; x < W; x++) {
			const at = Math.min(L.length - N, Math.floor(x * hop)), re = new Float32Array(N); let sum = 0, top = 0; for (let i = 0; i < N; i++) { const v = (L[at + i] + S[at + i]) / 2; re[i] = v * (.5 - .5 * Math.cos(2 * Math.PI * i / N)); sum += v * v; top = Math.max(top, Math.abs(v)); }
			const m = spectrum(re), rms = Math.sqrt(sum / N); loud.push(rms); g.fillStyle = '#35507a'; g.fillRect(x, 200 - top * 190, 1, top * 190); g.fillStyle = '#7fd6ff'; g.fillRect(x, 200 - rms * 190, 1, rms * 190);
			for (let y = 0; y < 400; y++) { const f = 30 * (16000 / 30) ** (1 - y / 400), v = Math.max(0, Math.min(1, (20 * Math.log10(m[Math.round(f * N / RATE)] / 60 + 1e-6) + 52) / 52)); img.data.set([255 * v ** 1.5, 255 * v * v, 90 * v + 40 * (v > .1), 255], (y * W + x) * 4); }
		}
		g.putImageData(img, 0, 215); g.fillStyle = '#fff'; g.font = '12px monospace'; for (const t of CUTS) { g.fillRect(t / FILM * W, 0, 1, 620); g.fillText(t, t / FILM * W + 3, 12); }
	});
	await post64(c, name + '.jpg', .9);
	const edge = [30, 90, 250, 1000, 4000, 16000], rows = []; for (let i = 0; i < CUTS.length - 1; i++) { // every scene: loudness, then how much of it is rumble, bass, low middle, middle, air (dB)
		const sum = [0, 0, 0, 0, 0]; for (let at = CUTS[i] * RATE; at + N < CUTS[i + 1] * RATE; at += N) { const re = new Float32Array(N); for (let k = 0; k < N; k++) re[k] = (L[Math.floor(at) + k] + S[Math.floor(at) + k]) / 2 * (.5 - .5 * Math.cos(2 * Math.PI * k / N)); spectrum(re).slice(0, N / 2).forEach((v, k) => { const f = k * RATE / N; for (let e = 0; e < 5; e++) if (f >= edge[e] && f < edge[e + 1]) sum[e] += v * v; }); }
		const all = sum.reduce((a, x) => a + x, 0); rows.push(`${CUTS[i]}: ${loudness(b, CUTS[i], CUTS[i + 1]).toFixed(1)} | ${sum.map(x => (10 * Math.log10(x / all)).toFixed(0)).join(' ')}`);
	}
	return { lufs: b.lufs, cut: b.cut, rows };
}
