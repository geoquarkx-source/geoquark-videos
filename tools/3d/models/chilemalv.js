// Chile y la guerra de Malvinas (1982): seis decorados (x = 0/500/.../2500). Esquemas, no a escala, salvo el mapa (Natural Earth 1:10m).
//  RADAR en una loma nevada de Magallanes con CÓNDOR con binoculares y avión que pasa (0) · MAPA Patagonia + Malvinas: radar en Punta Arenas, 4 bases, despegues (500)
//  ISLA San Félix con pista: avión que aterriza y lo PINTAN con los colores de Chile (1000) · BEAGLE 1978: tres islas y dos flotas frente a frente (1500)
//  PACTO SECRETO: carpeta con candado, sello y cajas de aviones (2000) · CARTA desde Londres (torre con reloj) que vuela y se despliega (2500)
// Reusables: radar(par, s) torre de radar con antena giratoria (u.rot), condor(par, s) cóndor con binoculares (mira a +z), jet(par, s) avión de juguete con u.liv('uk'|'cl'), ship(par, flag, col).
import { GEOR } from './_rehenes.js';
import { MALV } from './_malchi.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, eout = (x) => 1 - (1 - cl(x)) ** 3, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.6, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  // paleta "niebla austral y lacre": azul acero, niebla, nieve, rojo lacre, mostaza, verde musgo
  const SK = [skT('#4a6a8c', '#9fb7cc', '#f1d9c4'), skT('#203a5a', '#35587e', '#5e86a8'), skT('#3f86b8', '#9fd0e8', '#fff1d6'), skT('#3a4a66', '#7a8aa4', '#e9b49a'), skT('#2a2230', '#4a3a48', '#7a5a5a'), skT('#5a6f8f', '#a9b9cf', '#f3dcc8')];
  scene.add(new T.HemisphereLight(0xf2f6ff, 0x7a7068, 1.4)); const sun = new T.DirectionalLight(0xffeedd, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);
  const RED = 0xc8342c, white = toon(0xffffff), cre = toon(0xfff3e2), redM = toon(RED), ink = toon(0x1c2230), grey = toon(0xb9c2cf), grey2 = toon(0x5d6778), snow = toon(0xf4f8ff), rock = toon(0x8a8f99), rock2 = toon(0x5f6672), moss = toon(0x6f8f4e), moss2 = toon(0x4f6e3a), mus = toon(0xe8b23a), blu = toon(0x2c5fa8), navy = toon(0x22315a), wood = toon(0xa9683a), pinkS = toon(0xe7a59a), blk = toon(0x23232b), olive = toon(0x7a8a6a);
  const glow = (c, o = {}) => basic({ color: c, ...o });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1) => { const g = grp(x, y, z, par); cyl(.05, .05, 2.6, white, 0, 1.3, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, 2.1, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLC = ctex(270, 180, (x) => { x.fillStyle = '#d8392f'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#fff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#2c5fa8'; x.fillRect(0, 0, 90, 90); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 12 : 30, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(45 + r * Math.cos(a), 45 + r * Math.sin(a)); } x.fill(); });
  const FLA = ctex(270, 180, (x) => { x.fillStyle = '#74b9ea'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f2b134'; x.beginPath(); x.arc(135, 90, 20, 0, 7); x.fill(); });
  const FLUK = ctex(270, 180, (x) => { x.fillStyle = '#22315a'; x.fillRect(0, 0, 270, 180); x.lineCap = 'butt'; const d = (w, c) => { x.strokeStyle = c; x.lineWidth = w; x.beginPath(); x.moveTo(0, 0); x.lineTo(270, 180); x.moveTo(270, 0); x.lineTo(0, 180); x.stroke(); }; d(36, '#fff'); d(12, '#c8342c'); x.fillStyle = '#fff'; x.fillRect(110, 0, 50, 180); x.fillRect(0, 65, 270, 50); x.fillStyle = '#c8342c'; x.fillRect(120, 0, 30, 180); x.fillRect(0, 75, 270, 30); });
  const stars = (par, n, R, y0 = 10) => { const g = new T.BufferGeometry(), a = []; for (let i = 0; i < n; i++) { const th = (i * 2.399) % 6.283, ph = .12 + ((i * .618) % 1) * 1.2; a.push(R * Math.cos(th) * Math.cos(ph), y0 + R * Math.sin(ph), R * Math.sin(th) * Math.cos(ph)); } g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); const s = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: .55, sizeAttenuation: true })); par.add(s); return s; };
  const sea = (par, c = 0x3d7fae, c2 = 0x9fd3ea) => { const s = mesh(new T.PlaneGeometry(400, 400), lam(c), 0, -.02, -40, par); s.rotation.x = -Math.PI / 2; const ws = []; for (let i = 0; i < 90; i++) { const q = box(1.2, .03, .08, glow(c2), -30 + (i * 7) % 60, 0, 14 - (i * 13) % 60, par); q.castShadow = false; q.userData.k = i; ws.push(q); } return ws; };
  const waves = (ws, t) => ws.forEach((q) => { const k = q.userData.k; q.position.x += 0; q.scale.x = .6 + .5 * Math.abs(Math.sin(t * 1.3 + k)); q.position.y = .02 + .03 * Math.sin(t * 2 + k); });
  const peaks = (par, z = -40, n = 9, w = 110) => { for (let i = 0; i < n; i++) { const x = -w / 2 + i * w / (n - 1), h = 10 + (i * 7) % 9; const m = mesh(new T.ConeGeometry(7 + (i % 3) * 2, h, 6), i % 2 ? rock : rock2, x, h / 2 - .5, z - (i % 2) * 8, par); m.rotation.y = i; const c = mesh(new T.ConeGeometry((7 + (i % 3) * 2) * .42, h * .42, 6), snow, x, h - .5 - h * .21, z - (i % 2) * 8, par); c.rotation.y = i; } };

  // ---- torre de RADAR: base, mástil, cúpula y antena de barras que gira (u.rot)
  function radar(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    box(3.2, .4, 3.2, grey2, 0, .2, 0, g); box(2.4, 1.8, 2.4, white, 0, 1.3, 0, g); box(2.45, .3, 2.45, redM, 0, 2.3, 0, g); for (let i = 0; i < 2; i++) box(.5, .45, .05, glow(0xffe28a), -.5 + i, 1.4, 1.22, g);
    cyl(.25, .35, 2.4, grey, 0, 3.6, 0, g, 12); const rot = grp(0, 4.9, 0, g); u.rot = rot; cyl(.45, .45, .35, grey2, 0, 0, 0, rot, 16);
    const arm = grp(0, .5, 0, rot); for (let i = 0; i < 7; i++) { const b = box(4.4 - Math.abs(i - 3) * .5, .12, .12, i % 2 ? white : redM, 0, i * .16 - .48, -.05 * Math.abs(i - 3), arm); } box(.16, 1.1, .16, grey2, 0, 0, -.25, arm); arm.rotation.x = -.25;
    u.beam = mesh(new T.ConeGeometry(2.2, 14, 24, 1, true, 0, .9), glow(0xffe28a, { transparent: true, opacity: .22, side: T.DoubleSide, depthWrite: false }), 0, 0, 7.4, rot, false); u.beam.rotation.x = Math.PI / 2;
    u.lamp = sph(.16, glow(0xff4a3a), 0, 1.2, 0, rot, 8); u.beam.visible = s > .5;
    g.userData = u; return g;
  }
  const rAnim = (g, t, o = {}) => { const u = g.userData; u.rot.rotation.y = (o.sp === undefined ? 1.6 : o.sp) * t + (o.off || 0); u.lamp.visible = (t * 2) % 1 < .5; u.beam.material.color.setHex(o.red ? 0xff5a4a : 0xffe28a); u.beam.material.opacity = (o.beam === undefined ? .22 : o.beam); };
  // ---- CÓNDOR de juguete con binoculares (mira a +z)
  function condor(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const bd = grp(0, 0, 0, g); u.bd = bd;
    const b = sph(.62, blk, 0, .85, 0, bd, 22); b.scale.set(.95, 1.1, .9); const be = sph(.42, toon(0x3a3a46), 0, .72, .3, bd, 16); be.scale.set(.9, 1.1, .5);
    const col = mesh(new T.TorusGeometry(.3, .14, 10, 22), white, 0, 1.42, 0, bd); col.rotation.x = Math.PI / 2; col.scale.set(1, 1, 1.4);
    const h = grp(0, 1.72, .05, bd); u.h = h; sph(.28, pinkS, 0, 0, 0, h, 16); const cr = box(.08, .16, .3, toon(0xb8564a), 0, .28, .02, h);
    const bk = mesh(new T.ConeGeometry(.1, .32, 10), toon(0xe9d9b0), 0, -.04, .34, h); bk.rotation.x = Math.PI / 2; const tip = sph(.06, toon(0xe9d9b0), 0, -.12, .48, h, 8);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .14, .08, .2, h); sph(.075, white, 0, 0, 0, e, 10); sph(.042, ink, 0, 0, .04, e, 8); u.eyes.push(e); }
    const bino = grp(0, .06, .42, h); u.bino = bino; for (const q of [-1, 1]) { const c = cyl(.08, .1, .28, ink, q * .1, 0, 0, bino, 12); c.rotation.x = Math.PI / 2; cyl(.07, .07, .02, glow(0x9fd3ea), q * .1, 0, .15, bino, 12).rotation.x = Math.PI / 2; }
    u.wings = [-1, 1].map((q) => { const w = grp(q * .55, 1.15, 0, bd); const f = sph(.5, blk, q * .06, -.4, -.05, w, 14); f.scale.set(.22, 1.0, .7); const tipw = sph(.3, white, q * .08, -.78, -.15, w, 10); tipw.scale.set(.2, .7, .9); return w; });
    const tl = box(.5, .12, .6, blk, 0, .4, -.6, bd); tl.rotation.x = .5;
    for (const q of [-1, 1]) { cyl(.05, .05, .3, toon(0x9a8a7a), q * .22, .15, .05, g, 6); const ft = sph(.12, toon(0x9a8a7a), q * .22, .02, .14, g, 8); ft.scale.set(1, .35, 1.4); }
    g.userData = u; return g;
  }
  const cAnim = (g, t, o = {}) => { const u = g.userData; u.bd.position.y = .02 * Math.sin(t * 3) + (o.jump ? .25 * hop(t, 8) * o.jump : 0); u.wings.forEach((w, i) => { const q = i ? 1 : -1; w.rotation.z = q * ((o.open || 0) * 1.3 + (o.flap || 0) * .6 * Math.abs(Math.sin(t * 14))); }); u.h.rotation.y = (o.look || 0) + .12 * Math.sin(t * 1.5); u.h.rotation.x = -(o.up || 0) * .5; u.bino.visible = o.bino !== false; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  // ---- avión de juguete (mira a +z): fuselaje, alas en flecha, deriva, escarapelas; liv('uk'|'cl')
  const RND = ctex(128, 128, (x) => { x.fillStyle = '#22315a'; x.beginPath(); x.arc(64, 64, 62, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(64, 64, 42, 0, 7); x.fill(); x.fillStyle = '#c8342c'; x.beginPath(); x.arc(64, 64, 22, 0, 7); x.fill(); });
  const STAR = ctex(128, 128, (x) => { x.fillStyle = '#2c5fa8'; x.beginPath(); x.arc(64, 64, 62, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 18 : 46, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(64 + r * Math.cos(a), 64 + r * Math.sin(a)); } x.fill(); });
  function jet(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const bodyM = toon(0x8f9aa8), body2 = toon(0x6b7686); u.mats = [bodyM, body2];
    const f = cyl(.36, .3, 4.2, bodyM, 0, 0, 0, g, 16); f.rotation.x = Math.PI / 2; const n = mesh(new T.ConeGeometry(.36, 1.1, 16), bodyM, 0, 0, 2.65, g); n.rotation.x = Math.PI / 2;
    const cp = sph(.3, glow(0x9fd3ea), 0, .28, 1.3, g, 12); cp.scale.set(.8, .7, 1.6);
    const wing = new T.Shape([new T.Vector2(0, .9), new T.Vector2(2.6, -.8), new T.Vector2(2.6, -1.3), new T.Vector2(0, -1.0)]); for (const q of [-1, 1]) { const wg = new T.ExtrudeGeometry(wing, { depth: .1, bevelEnabled: false }); wg.rotateX(Math.PI / 2); const w = mesh(wg, body2, 0, .05, 0, g); w.scale.x = q; }
    const fin = new T.Shape([new T.Vector2(0, 0), new T.Vector2(1.0, 0), new T.Vector2(.2, 1.3), new T.Vector2(-.3, 1.3)]); const fg = new T.ExtrudeGeometry(fin, { depth: .08, bevelEnabled: false }); fg.rotateY(Math.PI / 2); const fn = mesh(fg, body2, -.04, .2, -1.2, g); fn.rotation.y = Math.PI; fn.position.z = -1.0;
    for (const q of [-1, 1]) { const tp = box(1.3, .06, .5, body2, q * .7, .05, -1.85, g); }
    const fl = mesh(new T.ConeGeometry(.24, .9, 12), glow(0xffb347, { transparent: true, opacity: .85 }), 0, 0, -2.5, g, false); fl.rotation.x = -Math.PI / 2; u.fl = fl;
    u.rd = []; for (const q of [-1, 1]) { const r = plane(.9, .9, RND, q * 1.6, .12, -.5, g, { transparent: true }); r.rotation.x = -Math.PI / 2; u.rd.push(r); } const rf = plane(.7, .7, RND, .06, .85, -1.5, g, { transparent: true }); rf.rotation.y = Math.PI / 2; u.rd.push(rf);
    u.liv = (k) => { const cl_ = k === 'cl'; bodyM.color.setHex(cl_ ? 0xf3f3f6 : 0x8f9aa8); body2.color.setHex(cl_ ? 0xc8342c : 0x6b7686); u.rd.forEach((r) => { r.material.map = cl_ ? STAR : RND; r.material.needsUpdate = true; }); };
    g.userData = u; return g;
  }
  // ---- buque de guerra de juguete (mira a +z)
  function ship(par, flag, col, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const hm = toon(col);
    const hull = new T.Shape([new T.Vector2(-.8, -2.6), new T.Vector2(.8, -2.6), new T.Vector2(.85, 1.6), new T.Vector2(0, 3.0), new T.Vector2(-.85, 1.6)]); const hg = new T.ExtrudeGeometry(hull, { depth: .8, bevelEnabled: false }); hg.rotateX(Math.PI / 2); mesh(hg, hm, 0, .55, 0, g);
    box(1.3, .08, 4.6, toon(0x7a7068), 0, .56, -.1, g); box(1.0, .7, 1.4, grey, 0, .95, -.6, g); box(.7, .6, .7, grey, 0, 1.6, -.8, g); cyl(.05, .05, 1.4, ink, 0, 2.5, -.8, g, 6); box(.6, .05, .05, ink, 0, 2.8, -.8, g);
    const tur = grp(0, .8, 1.2, g); cyl(.35, .4, .3, grey, 0, 0, 0, tur, 14); const gn = cyl(.06, .06, 1.1, ink, 0, .1, .55, tur, 8); gn.rotation.x = Math.PI / 2; g.userData.tur = tur;
    const fl = flagOn(g, 0, 1.0, -2.2, flag, .55); return g;
  }

  // ================= A. RADAR en una loma de Magallanes (x=0)
  const A = grp(0, 0, 0, scene); let rA, cA, jA, wsA; {
    wsA = sea(A, 0x3d6f96, 0x9fc7e0); peaks(A, -45, 10, 140);
    const hill = mesh(new T.SphereGeometry(9, 28, 14, 0, 6.2832, 0, 1.1), moss, 0, -6.2, -1, A); const hc = mesh(new T.SphereGeometry(9.05, 28, 8, 0, 6.2832, 0, .42), snow, 0, -6.2, -1, A);
    for (let i = 0; i < 14; i++) { const a = i * .45, r = 5 + (i % 3); const tf = mesh(new T.ConeGeometry(.35, 1.1, 6), moss2, Math.cos(a) * r, -.1 + 1.2 * (1 - (r - 5) / 3), -1 + Math.sin(a) * r * .6 + 1.5, A); }
    rA = radar(A, 1); rA.position.set(-.8, 2.4, -2.2);
    flagOn(A, 2.4, 2.25, -2.6, FLC, 1.1);
    cA = condor(A, 1.0); { const rk = sph(1.0, rock, 1.7, 1.55, 2.2, A, 9); rk.scale.set(1.3, .8, 1); } cA.position.set(1.7, 2.25, 2.2); cA.rotation.y = -.25;
    jA = jet(A, .9);
    anchor('radar', rA, 0, 6.6, 0); anchor('cA', cA, 0, 2.5, 0); anchor('jA', jA, 0, 1, 0); }

  // ================= B. MAPA: Patagonia + Malvinas (x=500): X = (lon+67)*.6, Z = -(la+49.5)*.75
  const B = grp(500, 0, 0, scene), MX = (lo) => (lo + 66.5) * .6, MZ = (la) => -(la + 49.5) * .75; let rB, beamB, basesB = [], jetsB = [], malvB, wsB; {
    wsB = sea(B, 0x2a4f78, 0x6e9cc4);
    const shp = (r) => { const s = new T.Shape(); r.forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); return s; };
    const slab = (r, h, mt, ms) => { const g = new T.ExtrudeGeometry(shp(r), { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, -.02, 0, B); };
    for (const r of GEOR.Chile) if (r.length > 4) slab(r, .55, lam(0xe36a5e), lam(0x9e2f2a));
    for (const r of GEOR.Argentina) if (r.length > 4) slab(r, .45, lam(0x8cc7ef), lam(0x3f86b8));
    malvB = grp(0, 0, 0, B); for (const r of MALV) { const g = new T.ExtrudeGeometry(shp(r), { depth: .45, bevelEnabled: false }); g.rotateX(-Math.PI / 2); mesh(g, [lam(0xf2e6c8), lam(0xb8a67e)], 0, -.02, 0, malvB); }
    const pa = [-70.92, -53.15]; rB = radar(B, .16); rB.position.set(MX(pa[0]), .55, MZ(pa[1]));
    beamB = mesh(new T.CircleGeometry(9.5, 40, 0, .55), glow(0xffe28a, { transparent: true, opacity: .3, side: T.DoubleSide, depthWrite: false }), MX(pa[0]), .62, MZ(pa[1]), B, false); beamB.rotation.x = -Math.PI / 2;
    const ring = mesh(new T.RingGeometry(9.4, 9.6, 64), glow(0xffe28a, { transparent: true, opacity: .45, side: T.DoubleSide }), MX(pa[0]), .6, MZ(pa[1]), B, false); ring.rotation.x = -Math.PI / 2;
    for (const [lo, la, n] of [[-67.47, -45.79, 'b0'], [-69.31, -51.61, 'b1'], [-67.75, -53.78, 'b2'], [-68.3, -54.8, 'b3']]) { const g = grp(MX(lo), .45, MZ(la), B); cyl(.03, .03, .7, ink, 0, .35, 0, g, 6); sph(.16, toon(0x74b9ea), 0, .75, 0, g, 12); const rr = mesh(new T.RingGeometry(.25, .35, 24), glow(0xff5a4a, { transparent: true, side: T.DoubleSide }), 0, .06, 0, g, false); rr.rotation.x = -Math.PI / 2; g.userData.rr = rr; basesB.push(g); anchor(n, g, 0, 1.0, 0); const j = jet(B, .13); j.userData.o = [MX(lo), MZ(la)]; jetsB.push(j); }
    flagOn(B, MX(-72.6), .55, MZ(-48.5), FLC, .45); flagOn(B, MX(-66.2), .45, MZ(-41.9), FLA, .45);
    anchor('pa', rB, 0, 1.4, 0); anchor('malv', malvB, MX(-59.3), .6, MZ(-51.7)); }

  // ================= C. ISLA SAN FÉLIX con pista (x=1000)
  const C = grp(1000, 0, 0, scene); let jC, cC, wsC, splat = []; {
    wsC = sea(C, 0x2f86b8, 0xbfe6f5);
    const isl = mesh(new T.CylinderGeometry(6.5, 8, 1.6, 9), rock, 0, .3, 0, C); const top = mesh(new T.CylinderGeometry(6.4, 6.5, .2, 9), toon(0xc9b27a), 0, 1.15, 0, C); for (let i = 0; i < 6; i++) { const r = sph(1.2 + (i % 3) * .5, rock2, Math.cos(i) * 6, .8, Math.sin(i) * 5 - 1, C, 7); r.scale.y = .7; }
    const rw = box(2.0, .06, 11, toon(0x4a4f5a), 0, 1.28, 0, C); for (let i = 0; i < 9; i++) box(.15, .02, .7, white, 0, 1.32, -4.5 + i * 1.1, C);
    const hg = grp(-3.6, 1.25, -3.6, C); hg.scale.setScalar(.7); box(2.2, 1.4, 2.6, toon(0xd9cbb0), 0, .7, 0, hg); const rf = cyl(1.3, 1.3, 2.62, toon(0x8a5a3a), 0, 1.4, 0, hg, 14, ); rf.rotation.x = Math.PI / 2; rf.scale.set(1, 1, 1);
    flagOn(C, 3.0, 1.25, -2.5, FLC, .9);
    jC = jet(C, .85);
    cC = condor(C, .75); cC.position.set(2.8, 1.25, .6); cC.rotation.y = -.9;
    for (let i = 0; i < 26; i++) { const s = sph(.13, glow([0xd8392f, 0xffffff, 0x2c5fa8][i % 3]), 0, 0, 0, C, 6); s.userData.k = i; splat.push(s); }
    anchor('isla', C, -4.5, 2.6, 2.5); anchor('jC', jC, 0, .9, 0); }

  // ================= D. BEAGLE 1978: canal, tres islas y dos flotas (x=1500)
  const D = grp(1500, 0, 0, scene); let flA = [], flC = [], wsD; {
    wsD = sea(D, 0x35607e, 0x8fb8d0); peaks(D, -38, 8, 120);
    const isl = (x, z, r, n) => { const g = grp(x, 0, z, D); const m = mesh(new T.CylinderGeometry(r * .8, r, 1.2, 8), moss, 0, .2, 0, g); const s = mesh(new T.ConeGeometry(r * .6, 1.6, 7), moss2, 0, 1.4, 0, g); const sn = mesh(new T.ConeGeometry(r * .25, .65, 7), snow, 0, 1.92, 0, g); anchor(n, g, 0, 2.6, 0); return g; };
    isl(-1.6, -2.2, 1.5, 'picton'); isl(1.4, -3.6, 1.3, 'nueva'); isl(.8, .2, 1.7, 'lennox');
    for (let i = 0; i < 3; i++) { const s = ship(D, FLC, 0x8a93a3, .75); s.position.set(-9, 0, -3 + i * 3); s.rotation.y = Math.PI / 2; flC.push(s); const a = ship(D, FLA, 0x7f8a99, .75); a.position.set(9, 0, -3 + i * 3 + 1); a.rotation.y = -Math.PI / 2; flA.push(a); }
    anchor('flC', flC[1], 0, 2, 0); anchor('flA', flA[1], 0, 2, 0); }

  // ================= E. PACTO SECRETO: carpeta con candado, sello y cajas (x=2000)
  const E = grp(2000, 0, 0, scene); let fold, cover, lockE, stE, boxesE = [], cE; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0x3a2c30), 0, 0, -20, E); fl.rotation.x = -Math.PI / 2;
    const tb = box(12, .5, 8, wood, 0, .25, 0, E); for (let i = 0; i < 6; i++) box(12, .02, .06, toon(0x8a5530), 0, .51, -3.5 + i * 1.4, E);
    const lampL = grp(-4.5, .5, -2.8, E); cyl(.5, .6, .2, ink, 0, .1, 0, lampL, 14); cyl(.06, .06, 2.4, ink, 0, 1.3, 0, lampL, 6); const sh = mesh(new T.ConeGeometry(.9, .9, 18, 1, true), toon(0x2f6f4e, { side: T.DoubleSide }), .4, 2.4, .3, lampL); sh.rotation.z = -.6; const pl = new T.PointLight(0xffe2a0, 8, 12); pl.position.set(.6, 2.1, .4); lampL.add(pl);
    fold = grp(0, .52, .3, E); { const ftx = ctex(512, 640, (x) => { x.fillStyle = '#d9b77a'; x.fillRect(0, 0, 512, 640); x.fillStyle = '#c8342c'; x.save(); x.translate(256, 330); x.rotate(-.2); x.strokeStyle = '#c8342c'; x.lineWidth = 16; x.strokeRect(-200, -70, 400, 140); x.textAlign = 'center'; x.font = `400 100px ${FF}`; x.fillText('SECRETO', 0, 36); x.restore(); x.fillStyle = 'rgba(60,40,20,.5)'; x.font = `400 40px ${FF}`; x.textAlign = 'left'; x.fillText('1982', 40, 70); });
      box(4.0, .12, 5.0, toon(0xc9a66a), 0, .06, 0, fold); const pg = box(3.7, .1, 4.7, cre, 0, .14, 0, fold);
      const ptx = ctex(512, 640, (x) => { x.fillStyle = '#fff3e2'; x.fillRect(0, 0, 512, 640); x.fillStyle = 'rgba(28,34,48,.3)'; for (let i = 0; i < 14; i++) x.fillRect(50, 60 + i * 38, 400 - (i % 4) * 50, 14); x.fillStyle = '#1c2230'; for (let i = 0; i < 6; i++) x.fillRect(50 + (i * 70) % 300, 160 + i * 76, 140, 22); }); pg.material = [cre, cre, toon(0xffffff, { map: ptx }), cre, cre, cre];
      cover = grp(-2.0, .25, 0, fold); const cv = box(4.0, .08, 5.0, toon(0xd9b77a), 2.0, 0, 0, cover); cv.material = [toon(0xd9b77a), toon(0xd9b77a), toon(0xffffff, { map: ftx }), toon(0xd9b77a), toon(0xd9b77a), toon(0xd9b77a)];
      lockE = grp(2.0, .7, 2.55, fold); box(.8, .7, .3, mus, 0, 0, 0, lockE); const sh2 = mesh(new T.TorusGeometry(.28, .07, 8, 16, Math.PI), grey, 0, .35, 0, lockE); lockE.userData.sh = sh2; sph(.08, ink, 0, 0, .16, lockE, 8); }
    stE = grp(3.6, 3, 2.0, E); { cyl(.5, .5, .3, redM, 0, 0, 0, stE, 20); cyl(.12, .12, .8, wood, 0, .5, 0, stE, 10); sph(.25, wood, 0, .95, 0, stE, 12); }
    const inkE = mesh(new T.CircleGeometry(.48, 24), glow(0xc8342c, { transparent: true, opacity: .9 }), 3.6, .55, 2.0, E, false); inkE.rotation.x = -Math.PI / 2; stE.userData.ink = inkE;
    for (let i = 0; i < 3; i++) { const b = grp(-4.2 + i * .2, .5, 1.6 - i * .2, E); const bx = box(1.8, .9, 1.2, toon(0xb98a52), 0, .45, 0, b); plane(1.2, .5, word(300, 120, 'HUNTER', null, '#1c2230', 80), 0, .5, .61, b, { transparent: true }); b.userData.k = i; boxesE.push(b); }
    flagOn(E, -5.4, .5, -3.4, FLUK, .9); flagOn(E, 5.2, .5, -3.4, FLC, .9);
    cE = condor(E, .7); cE.position.set(4.6, .5, -1.2); cE.rotation.y = -.5;
    anchor('fold', fold, 0, 1.2, 0); anchor('boxes', boxesE[1], 0, 1.4, 0); }

  // ================= F. CARTA desde Londres (x=2500)
  const F = grp(2500, 0, 0, scene); let letF, envF, towF, hearts = []; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0x8a93a3), 0, 0, -20, F); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 40; i++) box(1.4, .03, .7, toon(i % 2 ? 0x9aa3b3 : 0x7f8899), -14 + (i % 10) * 3, .01, -8 + Math.floor(i / 10) * 2, F);
    towF = grp(-4.5, 0, -6, F); { box(2.2, 11, 2.2, toon(0xd9c08a), 0, 5.5, 0, towF); for (let j = 0; j < 8; j++) box(2.25, .12, 2.25, toon(0xb89a62), 0, 1 + j * 1.2, 0, towF); const ck = ctex(256, 256, (x) => { x.fillStyle = '#fff3e2'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = '#1c2230'; x.lineWidth = 10; x.stroke(); x.fillStyle = '#1c2230'; for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; x.fillRect(128 + 95 * Math.cos(a) - 6, 128 + 95 * Math.sin(a) - 6, 12, 12); } }); towF.userData.ck = plane(1.8, 1.8, ck, 0, 12.2, 1.16, towF, { transparent: true }); box(2.4, 2.4, 2.3, toon(0xd9c08a), 0, 12.2, 0, towF); const sp = mesh(new T.ConeGeometry(1.6, 3.5, 4), toon(0x4f6e5a), 0, 15.1, 0, towF); sp.rotation.y = Math.PI / 4; const hh = grp(0, 12.2, 1.2, towF); box(.1, .7, .05, ink, 0, .3, 0, hh); towF.userData.hh = hh; }
    flagOn(F, -1.6, 0, -6.5, FLUK, 1.2);
    envF = grp(0, 0, 0, F); { box(3.2, .08, 2.1, cre, 0, 0, 0, envF); const flp = mesh(new T.ConeGeometry(1.85, 1.0, 4, 1), cre, 0, .05, -.45, envF); flp.rotation.set(-Math.PI / 2, Math.PI / 4, 0); flp.scale.set(1.25, .1, .7); const seal = cyl(.32, .32, .08, redM, 0, .1, .1, envF, 18); }
    letF = grp(0, 0, 0, F); { const ltx = ctex(512, 700, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 512, 700); x.fillStyle = '#1c2230'; x.font = `400 44px ${FF}`; x.fillText('Londres, 1998', 40, 80); x.strokeStyle = 'rgba(28,34,48,.55)'; x.lineWidth = 5; for (let i = 0; i < 11; i++) { x.beginPath(); let y = 150 + i * 44; x.moveTo(40, y); for (let k = 0; k < 20; k++) x.lineTo(40 + k * 21, y + 6 * Math.sin(k * 1.7 + i)); x.stroke(); } x.fillStyle = '#c8342c'; x.font = `400 40px ${FF}`; x.fillText('«salvó vidas británicas»', 40, 660); });
      const pg = box(3.4, .05, 4.6, cre, 0, 0, 0, letF); pg.material = [cre, cre, toon(0xffffff, { map: ltx }), cre, cre, cre]; }
    for (let i = 0; i < 10; i++) { const h = grp(0, 0, 0, F); const hs = new T.Shape(); hs.moveTo(0, -.35); hs.bezierCurveTo(-.6, .1, -.3, .55, 0, .25); hs.bezierCurveTo(.3, .55, .6, .1, 0, -.35); mesh(new T.ExtrudeGeometry(hs, { depth: .12, bevelEnabled: false }), toon(0xd8392f), 0, 0, 0, h); h.userData.k = i; hearts.push(h); }
    anchor('letter', letF, 0, .3, 0); anchor('tow', towF, 0, 14, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    if (A.visible) { waves(wsA, t); rAnim(rA, t, { red: t > P.ing && t < P.endA }); const end = t > P.endA; cAnim(cA, t, { bino: !end, look: end ? 0 : .5 * Math.sin(t * .8), wow: t > P.ing ? .8 : .2, open: end ? .6 + .3 * Math.sin(t * 5) : 0, jump: end ? 1 : 0 });
      const v = t - P.ing; jA.visible = v > -.6 && v < 3; const u = (v + .6) / 3.2; jA.position.set(mix(-26, 26, u), 9 + 1.2 * Math.sin(u * 3), -8 + 6 * Math.sin(u * 2)); jA.rotation.set(0, Math.PI / 2, -.35); jA.userData.fl.scale.set(1, .7 + .3 * Math.sin(t * 50), 1); }
    if (B.visible) { waves(wsB, t); const th = t * 1.7; beamB.rotation.z = th; rAnim(rB, t, {}); const bv = t - P.bases; basesB.forEach((g, i) => { const v = bv - i * .18; g.visible = v > 0; g.scale.setScalar(Math.max(.01, damp(v, 14, 6))); g.userData.rr.scale.setScalar(1 + ((t * 1.5 + i * .3) % 1) * 1.8); g.userData.rr.material.opacity = (t > P.desp ? 1 : .35) * (1 - ((t * 1.5 + i * .3) % 1)); });
      jetsB.forEach((j, i) => { const v = t - P.desp - i * .22, u = eout(v / 1.6); j.visible = v > 0; const [ox, oz] = j.userData.o, tx = MX(-59.0), tz = MZ(-51.7); j.position.set(mix(ox, tx, u * .55), .6 + 1.4 * eout(v / .5), mix(oz, tz, u * .55)); j.lookAt(B.position.x + tx, 1.6, tz); j.userData.fl.scale.set(1, .7 + .3 * Math.sin(t * 50 + i), 1); }); }
    if (C.visible) { waves(wsC, t); const v = t - P.landC, u = ease(cl(v / 2.2)); jC.position.set(0, mix(5, 1.62, ease(cl(v / 1.4))), mix(-22, 1.2, u)); jC.rotation.set(-.15 * (1 - cl(v / 1.4)), 0, 0); jC.userData.fl.visible = u < .9; jC.userData.fl.scale.set(1, .7 + .3 * Math.sin(t * 50), 1); jC.userData.liv(t > P.paint + .15 ? 'cl' : 'uk');
      const pv = t - P.paint; splat.forEach((s) => { const k = s.userData.k, a = k * 2.4; s.visible = pv > 0 && pv < 1.1; const r = 3.5 * eout(pv / .6); s.position.set(jC.position.x + Math.cos(a) * r, jC.position.y + .5 + 2.2 * Math.sin(Math.min(1, pv) * Math.PI) * ((k % 4) / 4 + .4), jC.position.z + Math.sin(a) * r * .8); });
      cAnim(cC, t, { wow: pv > 0 ? 1 : .2, open: pv > 0 ? .8 : 0, flap: pv > 0 && pv < 1.2 ? 1 : 0, look: .3, bino: pv < 0 }); }
    if (D.visible) { waves(wsD, t); const v = ease(pr(t, P.beagle - .6, P.beagle + 1.6)); flC.forEach((s, i) => { s.position.x = mix(-13, -4.4, v) + .1 * Math.sin(t * 2 + i); s.position.y = .05 * Math.sin(t * 2.4 + i); s.rotation.z = .03 * Math.sin(t * 1.8 + i); s.userData.tur.rotation.y = t > P.guerra ? .25 * Math.sin(t * 3) : 0; }); flA.forEach((s, i) => { s.position.x = mix(13, 4.6, v) + .1 * Math.sin(t * 2.2 + i); s.position.y = .05 * Math.sin(t * 2.1 + i); s.rotation.z = .03 * Math.sin(t * 1.7 + i); s.userData.tur.rotation.y = t > P.guerra ? .25 * Math.sin(t * 3 + 1) : 0; }); }
    if (E.visible) { const fv = t - P.fold; fold.position.y = fv > 0 ? mix(6, .52, cl(fv / .35) ** 2) + .2 * land(fv - .35) : 6; fold.visible = fv > 0; cover.rotation.z = -Math.PI * .9 * ease(pr(t, P.open, P.open + .6)); lockE.visible = t < P.open; lockE.userData.sh.position.y = .35 + .25 * ease(pr(t, P.open - .3, P.open)); const sv = t - P.stamp; stE.position.y = sv < 0 ? 3 : sv < .2 ? mix(3, .7, (sv / .2) ** 2) : mix(.7, 9, eout((sv - .3) / .5)); stE.visible = sv < .85; stE.userData.ink.visible = sv > .2;
      boxesE.forEach((b) => { const v = t - P.boxes - b.userData.k * .15; b.visible = v > 0; b.position.y = .5 + (v > 0 ? mix(5, 0, cl(v / .3) ** 2) + .12 * land(v - .3) : 5); }); cAnim(cE, t, { wow: t > P.stamp ? 1 : .4, look: -.4, bino: false, up: .2 }); }
    if (F.visible) { const v = t - P.let0, u = ease(cl(v / 1.2)); envF.visible = v < 1.25; envF.position.set(mix(-4.5, 0, u), mix(13, 2.4, u) + .3 * Math.sin(t * 6) * (1 - u), mix(-5, 1.5, u)); envF.rotation.set(.9 * (1 - u) + .3, 2 * (1 - u), .3 * Math.sin(t * 4) * (1 - u));
      const lv = t - P.let0 - 1.2; letF.visible = lv > 0; letF.position.set(0, 2.4 + .1 * Math.sin(t * 1.5), 1.5); letF.rotation.set(mix(1.57, .95, eout(lv / .5)), 0, 0); letF.scale.set(1, 1, Math.max(.01, eout(lv / .4)));
      towF.userData.hh.rotation.z = -t * 2; const hv = t - P.vidas; hearts.forEach((h) => { const k = h.userData.k, q = ((hv * .5 + k / 10) % 1); h.visible = hv > 0; h.position.set(-2.5 + (k * 1.7) % 5, 2.0 + q * 5, 1.2 + (k % 3) * .3); h.scale.setScalar(.6 + .5 * Math.sin(q * Math.PI)); h.rotation.y = t * 2 + k; }); }
  } };
}
