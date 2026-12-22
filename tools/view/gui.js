// Draws the output of tools/test/gui.luau on a 2D canvas.
const FONT = { GothamBlack: ['Montserrat', 900], GothamBold: ['Montserrat', 700], GothamMedium: ['Montserrat', 600], Gotham: ['Montserrat', 500], FredokaOne: ['Fredoka', 700], LuckiestGuy: ['Luckiest Guy', 400], Michroma: ['Michroma', 400], Sarpanch: ['Sarpanch', 800], BuilderSansExtraBold: ['Nunito Sans', 900], BuilderSansBold: ['Nunito Sans', 800], BuilderSans: ['Nunito Sans', 500], Arcade: ['Press Start 2P', 400], Code: ['Roboto Mono', 600], Bangers: ['Bangers', 400], Oswald: ['Oswald', 600] };
const images = {};
function texture(name) {
	if (!name.startsWith('rbxasset://')) return null;
	const file = '/tex?file=' + encodeURIComponent(name.replace('rbxasset://textures/', ''));
	if (!images[file]) { const i = new Image(); i.src = file; images[file] = i; }
	return images[file];
}
function path(g, d) { const r = Math.min(d.r || 0, d.w / 2, d.h / 2); g.beginPath(); if (r > .5) g.roundRect(d.x, d.y, d.w, d.h, r); else g.rect(d.x, d.y, d.w, d.h); }
const rgba = (h, a) => `rgba(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4, 6), 16)},${a})`;
function gradient(g, d, alpha, base) {
	const t = (d.grad.rot || 0) * Math.PI / 180, cx = d.x + d.w / 2, cy = d.y + d.h / 2;
	const L = Math.abs(Math.cos(t)) * d.w / 2 + Math.abs(Math.sin(t)) * d.h / 2;
	const lg = g.createLinearGradient(cx - Math.cos(t) * L, cy - Math.sin(t) * L, cx + Math.cos(t) * L, cy + Math.sin(t) * L);
	const at = (k, list, mix) => { for (let i = 1; i < list.length; i++) if (k <= list[i][0]) { const [a, va] = list[i - 1], [b, vb] = list[i]; return mix(va, vb, b > a ? (k - a) / (b - a) : 0); } return list[list.length - 1][1]; };
	const mixHex = (a, b, k) => [0, 2, 4].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
	const mul = (a, b) => [0, 2, 4].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * parseInt(b.slice(i, i + 2), 16) / 255).toString(16).padStart(2, '0')).join('');
	for (let i = 0; i <= 12; i++) { const k = i / 12; lg.addColorStop(k, rgba(mul(base, at(k, d.grad.colors, mixHex)), alpha * at(k, d.grad.alpha, (a, b, m) => a * (1 - m) + b * m))); }
	return lg;
}
// a sign of the map: painted on a part (kind "surface") or turned to the camera
function sign(t) {
	const c = document.createElement('canvas');
	c.width = Math.min(2048, Math.max(2, Math.round(t.w))); c.height = Math.min(2048, Math.max(2, Math.round(t.h)));
	const g = c.getContext('2d'); g.scale(c.width / t.w, c.height / t.h); drawGui(g, t.draw);
	const tex = new THREE.CanvasTexture(c); tex.encoding = THREE.sRGBEncoding; tex.anisotropy = 8;
	if (t.kind === 'surface') {
		const s = t.size, f = t.cf, w = (t.face === 'Left' || t.face === 'Right') ? s[2] : s[0], h = (t.face === 'Top' || t.face === 'Bottom') ? s[2] : s[1];
		const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: true, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }));
		const F = { Front: [0, Math.PI, 0, 0, 0, -1], Back: [0, 0, 0, 0, 0, 1], Right: [0, Math.PI / 2, 0, 1, 0, 0], Left: [0, -Math.PI / 2, 0, -1, 0, 0], Top: [-Math.PI / 2, 0, 0, 0, 1, 0], Bottom: [Math.PI / 2, 0, 0, 0, -1, 0] }[t.face];
		const local = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(F[0], F[1], F[2]));
		local.setPosition(F[3] * (s[0] / 2 + .03), F[4] * (s[1] / 2 + .03), F[5] * (s[2] / 2 + .03));
		mesh.applyMatrix4(new THREE.Matrix4().set(f[3], f[4], f[5], f[0], f[6], f[7], f[8], f[1], f[9], f[10], f[11], f[2], 0, 0, 0, 1).multiply(local)); return mesh;
	}
	const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, toneMapped: false }));
	s.scale.set(t.sw, t.sh, 1); s.position.set(...t.pos); return s;
}
function wrapLines(g, text, w) {
	const out = [];
	for (const p of text.split('\n')) { let line = ''; for (const word of p.split(' ')) { const t = line ? line + ' ' + word : word; if (line && g.measureText(t).width > w) { out.push(line); line = word; } else line = t; } out.push(line); }
	return out;
}
function drawGui(g, list) {
	for (const d of list) {
		if (d.w <= 0 || d.h <= 0) continue;
		g.save();
		if (d.clip) { g.beginPath(); g.rect(d.clip[0], d.clip[1], Math.max(0, d.clip[2] - d.clip[0]), Math.max(0, d.clip[3] - d.clip[1])); g.clip(); }
		if (d.rot) { g.translate(d.x + d.w / 2, d.y + d.h / 2); g.rotate(d.rot * Math.PI / 180); g.translate(-d.x - d.w / 2, -d.y - d.h / 2); }
		if (d.bg) { path(g, d); g.fillStyle = d.grad ? gradient(g, d, d.a, d.bg) : rgba(d.bg, d.a); g.fill(); }
		if (d.stroke && d.stroke.a > 0) { const t = d.stroke.t; const o = { ...d, x: d.x - t / 2, y: d.y - t / 2, w: d.w + t, h: d.h + t, r: (d.r || 0) + (d.r ? t / 2 : 0) }; path(g, o); g.strokeStyle = rgba(d.stroke.color, d.stroke.a); g.lineWidth = t; g.stroke(); }
		for (const p of d.polys || []) {
			g.beginPath(); for (let i = 0; i < p.p.length; i += 2) i ? g.lineTo(p.p[i], p.p[i + 1]) : g.moveTo(p.p[0], p.p[1]); g.closePath();
			g.fillStyle = rgba(p.c, p.a); g.fill(); g.strokeStyle = rgba(p.c, p.a); g.lineWidth = .6; g.stroke();
		}
		if (d.image) {
			const i = texture(d.image);
			if (i && i.complete && i.naturalWidth) {
				const c = document.createElement('canvas'); c.width = i.naturalWidth; c.height = i.naturalHeight; const q = c.getContext('2d'); q.drawImage(i, 0, 0);
				q.globalCompositeOperation = 'multiply'; q.fillStyle = '#' + d.tint; q.fillRect(0, 0, c.width, c.height); q.globalCompositeOperation = 'destination-in'; q.drawImage(i, 0, 0);
				g.globalAlpha = d.ia; g.drawImage(c, d.x, d.y, d.w, d.h); g.globalAlpha = 1;
			} else if (d.image.startsWith('rbxthumb')) { path(g, d); g.fillStyle = `rgba(240,196,154,${d.ia})`; g.fill(); g.fillStyle = `rgba(60,40,30,${d.ia})`; g.fillRect(d.x + d.w * .3, d.y + d.h * .4, d.w * .1, d.h * .12); g.fillRect(d.x + d.w * .6, d.y + d.h * .4, d.w * .1, d.h * .12); }
		}
		if (d.text && d.ta > 0) {
			const f = FONT[d.font] || ['Montserrat', 600]; const p = d.pad || [0, 0, 0, 0];
			const x = d.x + p[0], y = d.y + p[2], w = d.w - p[0] - p[1], h = d.h - p[2] - p[3];
			let size = d.size; const set = s => { g.font = `${f[1]} ${s}px "${f[0]}", "Segoe UI Emoji", sans-serif`; };
			let lines;
			if (d.scaled) { let lo = 1, hi = Math.min(d.max || 100, h); for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2; set(m); const ls = wrapLines(g, d.text, w); const ok = ls.length * m * 1.12 <= h + .5 && Math.max(...ls.map(l => g.measureText(l).width)) <= w + .5; if (ok) lo = m; else hi = m; } size = lo; }
			set(size); lines = d.wrap ? wrapLines(g, d.text, w) : d.text.split('\n');
			const lh = size * 1.12, total = lines.length * lh; const y0 = d.ay === 'Top' ? y : d.ay === 'Bottom' ? y + h - total : y + (h - total) / 2;
			g.textBaseline = 'middle'; g.textAlign = d.ax === 'Left' ? 'left' : d.ax === 'Right' ? 'right' : 'center'; const tx = d.ax === 'Left' ? x : d.ax === 'Right' ? x + w : x + w / 2;
			lines.forEach((l, i) => { const ty = y0 + (i + .5) * lh; if (d.textStroke && d.textStroke.a > 0) { g.strokeStyle = rgba(d.textStroke.color, d.textStroke.a); g.lineWidth = d.textStroke.t * 2; g.lineJoin = 'round'; g.strokeText(l, tx, ty); } g.fillStyle = d.grad && !d.bg ? gradient(g, d, d.ta, d.color) : rgba(d.color, d.ta); g.fillText(l, tx, ty); });
		}
		g.restore();
	}
}
