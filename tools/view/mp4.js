// Puts the saved pictures (f0001.jpg ...) and the sound together: H.264 + AAC in an MP4 file.
//   await film('trailer.mp4', sound)      -> build/view/trailer.mp4 (watch `state.text`)
const bytes = (...l) => { const a = l.map(x => typeof x === 'string' ? [...x].map(c => c.charCodeAt(0)) : x), out = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { out.set(x, i); i += x.length; } return out; };
const u8 = (...v) => new Uint8Array(v), u16 = (...v) => bytes(...v.map(x => u8(x >> 8 & 255, x & 255))), u32 = (...v) => bytes(...v.map(x => u8(x >>> 24, x >>> 16 & 255, x >>> 8 & 255, x & 255)));
const box = (type, ...l) => { const b = bytes(...l); return bytes(u32(b.length + 8), type, b); }, full = (type, flags, ...l) => box(type, u32(flags), ...l);
const list = (rows, make) => { const out = new Uint8Array(rows.length * 4); rows.forEach((x, i) => out.set(u32(make ? make(x) : x), i * 4)); return out; };

// RGB -> the colours every player understands: BT.709, 16...235 (the browser would write "full range", and some players then show it too dark)
function yuv(p, w, h) {
	const out = new Uint8Array(w * h * 1.5), U = w * h, V = U + U / 4;
	for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) out[i] = 1081344 + 11966 * p[i * 4] + 40254 * p[i * 4 + 1] + 4064 * p[i * 4 + 2] >> 16;
	for (let y = 0, k = 0; y < h; y += 2) for (let x = 0; x < w; x += 2, k++) { const a = (y * w + x) * 4, b = a + w * 4, r = p[a] + p[a + 4] + p[b] + p[b + 4], g = p[a + 1] + p[a + 5] + p[b + 1] + p[b + 5], l = p[a + 2] + p[a + 6] + p[b + 2] + p[b + 6]; out[U + k] = 33685504 - 6596 * r - 22189 * g + 28784 * l >> 18; out[V + k] = 33685504 + 28784 * r - 26145 * g - 2639 * l >> 18; }
	return out;
}
async function filmPictures(from, to, w, h, rate) {
	const out = { samples: [], w, h }; let failed;
	const e = new VideoEncoder({ error: x => { failed = x; }, output: (c, m) => { const d = new Uint8Array(c.byteLength); c.copyTo(d); out.samples.push({ d, key: c.type === 'key', t: c.timestamp }); if (m && m.decoderConfig && m.decoderConfig.description) { out.avcC = new Uint8Array(m.decoderConfig.description.slice ? m.decoderConfig.description.slice(0) : m.decoderConfig.description); out.colour = m.decoderConfig.colorSpace; } } });
	e.configure({ codec: 'avc1.640028', width: w, height: h, bitrate: rate, framerate: 30, latencyMode: 'quality', bitrateMode: 'variable', avc: { format: 'avc' } });
	const cuts = new Set([...CUTS, 4.8, 6.4].map(t => Math.round(t * 30))), page = canvas(w, h, () => {}).getContext('2d', { willReadFrequently: true }), colorSpace = { primaries: 'bt709', transfer: 'bt709', matrix: 'bt709', fullRange: false };
	for (let n = from; n <= to; n++) {
		const b = await createImageBitmap(await (await fetch('/f' + String(n).padStart(4, '0') + '.jpg')).blob()), i = n - from; page.drawImage(b, 0, 0, w, h); b.close();
		const f = new VideoFrame(yuv(page.getImageData(0, 0, w, h).data, w, h), { format: 'I420', codedWidth: w, codedHeight: h, timestamp: Math.round(i * 1e6 / 30), duration: Math.round(1e6 / 30), colorSpace });
		e.encode(f, { keyFrame: i % 60 === 0 || cuts.has(n) }); f.close(); while (e.encodeQueueSize > 3 && !failed) await tick(); if (failed) throw failed; state.text = `picture ${n}`;
	}
	await e.flush(); e.close(); out.samples.forEach((s, i) => { if (Math.abs(s.t - i * 1e6 / 30) > 2) throw new Error('pictures out of order'); }); return out;
}
async function filmSound(b, seconds) {
	const out = { samples: [] }; let failed;
	const e = new AudioEncoder({ error: x => { failed = x; }, output: (c, m) => { const d = new Uint8Array(c.byteLength); c.copyTo(d); out.samples.push({ d }); if (m && m.decoderConfig && m.decoderConfig.description) out.config = new Uint8Array(m.decoderConfig.description.slice ? m.decoderConfig.description.slice(0) : m.decoderConfig.description); } });
	e.configure({ codec: 'mp4a.40.2', sampleRate: RATE, numberOfChannels: 2, bitrate: 192000 }); const L = b.getChannelData(0), R = b.getChannelData(1), N = Math.min(L.length, Math.round(seconds * RATE));
	for (let i = 0; i < N; i += 9600) { const n = Math.min(9600, N - i), d = new Float32Array(n * 2); d.set(L.subarray(i, i + n)); d.set(R.subarray(i, i + n), n); const a = new AudioData({ format: 'f32-planar', sampleRate: RATE, numberOfFrames: n, numberOfChannels: 2, timestamp: Math.round(i / RATE * 1e6), data: d }); e.encode(a); a.close(); if (failed) throw failed; }
	await e.flush(); e.close(); return out;
}
function mp4(v, a, late) { // `late`: how many samples of silence the sound encoder put in front
	const seconds = v.samples.length / 30, ms = Math.round(seconds * 1000), one = u32(0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000), chunks = [];
	for (let s = 0, q = 0; s < v.samples.length; s += 30) { chunks.push([v, v.samples.slice(s, s + 30)]); const end = s + 30 >= v.samples.length ? a.samples.length : Math.min(a.samples.length, Math.ceil((s + 30) / 30 * RATE / 1024)); if (end > q) chunks.push([a, a.samples.slice(q, end)]); q = end; }
	const head = bytes(box('ftyp', 'isom', u32(512), 'isomiso2avc1mp41')), size = chunks.reduce((n, c) => n + c[1].reduce((m, s) => m + s.d.length, 0), 0);
	const track = (id, x, kind, name, scale, length, media, entry, step, edit) => at => {
		const mine = chunks.map((c, i) => [c, at[i]]).filter(([c]) => c[0] === x), per = []; mine.forEach(([c], i) => { if (!per.length || per[per.length - 1][1] !== c[1].length) per.push([i + 1, c[1].length]); });
		const keys = x.samples.map((s, i) => s.key ? i + 1 : 0).filter(Boolean);
		return box('trak', full('tkhd', 3, u32(0, 0, id, 0, ms, 0, 0), u16(0, 0, id === 2 ? 0x100 : 0, 0), one, u32((x.w || 0) * 65536, (x.h || 0) * 65536)), box('edts', full('elst', 0, u32(1, ms, edit), u16(1, 0))),
			box('mdia', full('mdhd', 0, u32(0, 0, scale, length), u16(0x55c4, 0)), full('hdlr', 0, u32(0), kind, u32(0, 0, 0), name, u8(0)),
				box('minf', media, box('dinf', full('dref', 0, u32(1), full('url ', 1))), box('stbl', full('stsd', 0, u32(1), entry), full('stts', 0, u32(1, x.samples.length, step)), ...(keys.length ? [full('stss', 0, u32(keys.length), list(keys))] : []),
					full('stsc', 0, u32(per.length), ...per.map(([i, n]) => u32(i, n, 1))), full('stsz', 0, u32(0, x.samples.length), list(x.samples, s => s.d.length)), full('stco', 0, u32(mine.length), list(mine, m => m[1]))))));
	};
	const c = v.colour || {}, P = { bt709: 1, bt470bg: 5, smpte170m: 6 }, T = { bt709: 1, smpte170m: 6, 'iec61966-2-1': 13 }, M = { rgb: 0, bt709: 1, bt470bg: 5, smpte170m: 6 };
	const avc1 = box('avc1', u32(0), u16(0, 1), u32(0, 0, 0, 0), u16(v.w, v.h), u32(0x480000, 0x480000, 0), u16(1), new Uint8Array(32), u16(24, 0xffff), box('avcC', v.avcC), box('colr', 'nclx', u16(P[c.primaries] || 1, T[c.transfer] || 1, M[c.matrix] === undefined ? 1 : M[c.matrix]), u8(c.fullRange ? 128 : 0)), box('pasp', u32(1, 1)));
	const tag = (n, ...l) => { const b = bytes(...l); return bytes(u8(n, 0x80, 0x80, 0x80, b.length), b); }, mp4a = box('mp4a', u32(0), u16(0, 1), u32(0, 0), u16(2, 16, 0, 0), u32(RATE * 65536), full('esds', 0, tag(3, u16(0), u8(0), tag(4, u8(0x40, 0x15, 0, 0, 0), u32(192000, 192000), tag(5, a.config)), tag(6, u8(2)))));
	const tv = track(1, v, 'vide', 'Pictures', 30000, v.samples.length * 1000, full('vmhd', 1, u16(0, 0, 0, 0)), avc1, 1000, 0), ta = track(2, a, 'soun', 'Sound', RATE, a.samples.length * 1024, full('smhd', 0, u32(0)), mp4a, 1024, late);
	const moov = at => box('moov', full('mvhd', 0, u32(0, 0, 1000, ms, 0x10000), u16(0x100, 0), u32(0, 0), one, new Uint8Array(24), u32(3)), tv(at), ta(at));
	let p = head.length + moov(chunks.map(() => 0)).length + 8; const at = chunks.map(x => { const q = p; p += x[1].reduce((m, s) => m + s.d.length, 0); return q; });
	return new Blob([head, moov(at), u32(size + 8), 'mdat', ...chunks.flatMap(x => x[1].map(s => s.d))], { type: 'video/mp4' });
}
async function film(name, sound, { from = 1, to = 840, w = 1920, h = 1080, rate = 11e6, late = 0 } = {}) {
	const v = await filmPictures(from, to, w, h, rate), a = await filmSound(sound, (to - from + 1) / 30), b = mp4(v, a, late); state.text = 'saving'; await fetch('/save?name=' + name, { method: 'POST', body: b });
	state.text = `${name}: ${(b.size / 1048576).toFixed(1)} MB, ${v.samples.length} pictures, ${a.samples.length} sound packets`; return { video: v, audio: a, blob: b };
}
