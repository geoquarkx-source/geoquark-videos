// Fronteras minadas PARTE 2: Ecuador–Perú (reel 25/12/2026). Siete decorados (x = 0/500/.../3000), se elige por la x de la cámara.
//  GANCHO (0): selva, hito, CÓNDOR (Ecuador) y GALLITO DE LAS ROCAS (Perú) con el papel PAZ 1998, minas que brillan, sello SIGUE MINADA · MAPA (500): Sudamérica, recap Chile, Ecuador y Perú se levantan, minas en la frontera
//  CÓNDOR (1000): cordillera con selva, río Cenepa, niebla, campamentos EC/PE, cóndor que vuela, minas que caen de los dos lados · ECUADOR (1500): pila DESTRUIDAS, 1.700 que quedan, calendario 2025 + sello 0
//  PLAZOS (2000): calendario 2009 → 5 sellos PRÓRROGA → 2027; gallito + 28 zonas + 2029 · HELICÓPTERO (2500): niebla que se cierra, bandera a media asta y lazo de luto · CIERRE (3000): los dos juntos con detectores
// Reusables nuevos: condor(), gallito() (+ bAnim, hat), jungle() instanciada, hills(), treesOn(), fog(), calendar()/calT(). De minas.js: atMine/apMine/warnSign/detector/tapeLine/flagOn.
import { GEO } from './_sudamerica.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par, sh) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par, sh), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.08); x.fillStyle = 'rgba(255,250,240,.92)'; x.fillRect(-300, -130, 600, 260); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-290, -120, 580, 240); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 130px ${FF}`; x.fillText(l1, 0, l2 ? 28 : 50, 540); if (l2) { x.font = `400 60px ${FF}`; x.fillText(l2, 0, 98, 520); } });
  // cielos: Arica (cobalto→arena), camioneta (atardecer), mapa (noche azul), franja (celeste), desminado (crema), peso (rosado-ocre)
  const SK = [skT('#1d6b5e', '#8fd3b8', '#ffe0b8'), skT('#06231f', '#0f3d36', '#1f5a4e'), skT('#5f8f7e', '#b9d6c8', '#eef3e6'), skT('#f2c94c', '#fbe7a6', '#fff8e6'), skT('#7d6fb0', '#c7bde6', '#f5efff'), skT('#3a4650', '#7e8a92', '#c2c8cc'), skT('#ff8a3d', '#ffc98a', '#fff1d6')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0xb89a6a, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe0303f), yel = toon(0xffc81e), yel2 = toon(0xe09a0c), olive = toon(0x5d6b3a), olive2 = toon(0x3f4a26), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), sand = toon(0xe6c08a), sand2 = toon(0xcf9f62), cobalt = toon(0x1f5fd1), green = toon(0x2e9e5b), gold = toon(0xffcc33), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518);
  const FL = {
    CL: ctex(270, 180, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); star(x, 45, 45, 26, '#ffffff'); }),
    PE: ctex(270, 180, (x) => { x.fillStyle = '#d91023'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); }),
    BO: ctex(270, 180, (x) => { ['#d52b1e', '#f9e300', '#007934'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); }),
    AR: ctex(270, 180, (x) => { ['#74acdf', '#ffffff', '#74acdf'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 18, 0, 7); x.fill(); }),
    EC: ctex(270, 180, (x) => { x.fillStyle = '#ffdd00'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#034ea2'; x.fillRect(0, 90, 270, 45); x.fillStyle = '#ed1c24'; x.fillRect(0, 135, 270, 45); x.fillStyle = '#f4f0e0'; x.beginPath(); x.ellipse(135, 92, 30, 38, 0, 0, 7); x.fill(); x.strokeStyle = '#7a4a1a'; x.lineWidth = 6; x.stroke(); x.fillStyle = '#2e7d4a'; x.fillRect(112, 98, 46, 22); x.fillStyle = '#1c1c24'; x.beginPath(); x.moveTo(105, 70); x.lineTo(135, 82); x.lineTo(165, 70); x.lineTo(135, 92); x.closePath(); x.fill(); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffc81e'; x.fillText('?', 128, 228); });
  // cartel triangular de peligro (texto MINAS + mina dibujada)
  const warnT = ctex(400, 360, (x) => { x.fillStyle = '#e0303f'; x.beginPath(); x.moveTo(200, 8); x.lineTo(392, 352); x.lineTo(8, 352); x.closePath(); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(200, 52); x.lineTo(352, 326); x.lineTo(48, 326); x.closePath(); x.fill(); x.fillStyle = '#15202e'; x.beginPath(); x.ellipse(200, 210, 62, 26, 0, 0, 7); x.fill(); x.fillRect(184, 168, 32, 30); x.textAlign = 'center'; x.font = `400 70px ${FF}`; x.fillText('MINAS', 200, 300); });
  const warnSign = (par, x, z, s = 1, ry = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); g.rotation.y = ry; cyl(.05, .05, 1.5, wood2, 0, .75, 0, g, 6); plane(1.2, 1.08, warnT, 0, 1.75, .04, g, { transparent: true }); return g; };
  // ---- minas
  function atMine(par, s = 1) { // antitanque: disco verde oliva con placa de presión y manija
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.62, .66, .26, olive, 0, .13, 0, g, 28); cyl(.64, .64, .04, olive2, 0, .2, 0, g, 28); cyl(.28, .3, .1, olive2, 0, .3, 0, g, 20); cyl(.12, .12, .06, ink, 0, .37, 0, g, 12);
    const hd = mesh(new T.TorusGeometry(.18, .035, 6, 12, Math.PI), steel2, .7, .14, 0, g); hd.rotation.y = Math.PI / 2; plane(.5, .14, word(300, 84, 'TNT', '#ffc81e', '#15202e', 70), 0, .14, .66, g); return g;
  }
  function apMine(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.2, .22, .14, olive, 0, .07, 0, g, 16); cyl(.08, .08, .05, ink, 0, .16, 0, g, 10); return g; }
  function pickup(par, m = toon(0x2a7de1)) { // camioneta de juguete, mira a +x
    const g = grp(0, 0, 0, par); const b = grp(0, 0, 0, g); box(3.1, .45, 1.4, m, 0, .65, 0, b); const cab = grp(.45, .88, 0, b); box(1.3, .75, 1.35, m, 0, .38, 0, cab); box(.06, .5, 1.1, glass, .66, .45, 0, cab); for (const q of [-1, 1]) box(.8, .4, .04, glass, -.05, .48, q * .68, cab); box(1.35, .08, 1.4, white, 0, .78, 0, cab);
    for (const q of [-1, 1]) box(1.3, .35, .08, m, -.9, 1.05, q * .66, b); box(.08, .35, 1.4, m, -1.52, 1.05, 0, b); box(.5, .3, .3, toon(0x8a6a4a), -1.0, 1.0, .2, b);
    for (const [x, z] of [[-1.0, .72], [1.05, .72], [-1.0, -.72], [1.05, -.72]]) { const w = cyl(.36, .36, .28, ink, x, .36, z, g, 18); w.rotation.x = Math.PI / 2; const hb = cyl(.15, .15, .3, steel, x, .36, z, g, 10); hb.rotation.x = Math.PI / 2; }
    sph(.11, basic({ color: 0xfff6b0 }), 1.56, .72, .45, b, 8); sph(.11, basic({ color: 0xfff6b0 }), 1.56, .72, -.45, b, 8); g.userData.b = b; return g;
  }
  // humo de dibujito: esferas que crecen y se desvanecen
  const puffs = [], puff = (par, n = 16, col = 0xd9d2c5) => { const g = grp(0, 0, 0, par); g.userData.s = []; for (let i = 0; i < n; i++) { const m = lam(i % 4 === 0 ? 0xff8a2a : i % 3 === 0 ? 0x8a8478 : col, { transparent: true, opacity: 1 }); const s = mesh(new T.IcosahedronGeometry(1, 1), m, 0, 0, 0, g, false); s.userData.k = i; g.userData.s.push(s); } g.visible = false; puffs.push(g); return g; };
  const puffAnim = (g, u, sz = 1) => { g.visible = u > 0 && u < 1.6; if (!g.visible) return; g.userData.s.forEach((s) => { const k = s.userData.k, a = k * 2.399, r = (.6 + (k % 5) * .35) * sz * eout(u / 1.2), y = (.4 + (k % 4) * .5) * sz * eout(u / 1.0) + u * .8 * sz; s.position.set(Math.cos(a) * r, y, Math.sin(a) * r * .8); s.scale.setScalar(Math.max(.01, (.35 + (k % 3) * .2) * sz * (.4 + eout(u / .5)))); s.material.opacity = 1 - cl((u - .6) / 1.0); }); };
  const eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  // detector de metales
  const detector = (par) => { const g = grp(0, 0, 0, par); cyl(.03, .03, 1.3, steel2, 0, -.55, .2, g, 6).rotation.x = .5; const d = cyl(.22, .22, .05, yel, 0, -1.15, .5, g, 18); cyl(.08, .08, .1, ink, 0, -.6, .02, g, 8); g.userData.d = d; return g; };
  // ---- PUDÚ (de penco.js)
  function pudu(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = mesh(new T.CapsuleGeometry(.42, .5, 8, 18), pfur, 0, .85, 0, g); bd.scale.set(1, 1, .9); const be = sph(.3, toon(0xd9a27a), 0, .8, .22, g, 16); be.scale.set(1, 1.2, .5);
    for (const q of [-1, 1]) cyl(.08, .06, .5, pfur2, q * .2, .22, 0, g, 10), sph(.08, ink, q * .2, .0, .02, g, 8);
    const h = grp(0, 1.6, .05, g); const hd = sph(.4, pfur, 0, 0, 0, h, 20); hd.scale.set(1, .95, 1); const sn = sph(.24, toon(0x8a4a26), 0, -.12, .34, h, 16); sn.scale.set(1, .8, 1.05); sph(.08, ink, 0, -.06, .58, h, 10);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .2, .08, .3, h); sph(.1, white, 0, 0, 0, e, 12); sph(.06, ink, 0, 0, .06, e, 10); sph(.02, white, .02, .03, .11, e, 6); u.eyes.push(e); }
    u.ears = [-1, 1].map((q) => { const e = grp(q * .36, .22, -.05, h); const m = sph(.22, pfur, 0, .12, 0, e, 12); m.scale.set(.55, 1, .3); const i = sph(.15, toon(0xf0b49a), 0, .12, .04, e, 10); i.scale.set(.45, .85, .2); e.rotation.z = q * -.9; return e; });
    for (const q of [-1, 1]) { const a = mesh(new T.ConeGeometry(.05, .3, 8), toon(0x3b2412), q * .14, .45, -.05, h); a.rotation.z = q * -.2; }
    u.ar = [-1, 1].map((q) => { const a = grp(q * .45, 1.18, .05, g); mesh(new T.CapsuleGeometry(.09, .36, 4, 10), pfur2, 0, -.24, 0, a); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.2, 2.7, o.up || 0) + .35 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * .9 + (i && o.sweep ? .35 * Math.sin(t * 4) : 0); }); u.h.rotation.z = .1 * Math.sin(t * 3.6) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.ears.forEach((x, i) => { x.rotation.z = (i ? 1 : -1) * -(.9 - .6 * (o.wow || 0)) + .08 * Math.sin(t * 5 + i); }); g.position.y = (o.jump ? .18 * hop(t, 7) : 0) + (o.base || 0); };
  const helmet = (pd) => { const h = pd.userData.h; const hm = grp(0, .28, 0, h); mesh(new T.SphereGeometry(.44, 20, 10, 0, 6.2832, 0, 1.5), olive, 0, 0, 0, hm); cyl(.52, .52, .05, olive2, 0, .02, 0, hm, 20); const v = box(.62, .16, .05, basic({ color: 0x9fe8ff, transparent: true, opacity: .7 }), 0, -.08, .42, hm); return hm; };
  const mtn = (par, x, z, r, hgt, c) => { const m = mesh(new T.ConeGeometry(r, hgt, 7), lam(c), x, hgt / 2 - .1, z, par, false); m.rotation.y = x; return m; };
  const desert = (par, seed = 1, mt = true) => { const gr = mesh(new T.PlaneGeometry(260, 260), lam(0xe6c08a), 0, 0, -20, par, false); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; if (mt) for (let i = 0; i < 10; i++) mtn(par, -40 + i * 9 + (i * seed % 3) * 2, -34 - (i % 3) * 6, 7 + (i % 3) * 2.5, 7 + (i % 4) * 2.4, [0xc98a5a, 0xb9785a, 0xd7a06c][i % 3]); for (let i = 0; i < 26; i++) { const s = sph(.25 + (i % 3) * .12, sand2, -14 + (i * 3.7) % 28, .05, -2 - (i * 5.3) % 16, par, 7); s.scale.y = .45; } };
  const tapeLine = (par, x0, z0, x1, z1, n = 14) => { for (let i = 0; i < n; i++) { const f = (i + .5) / n; const d = box(.06, .06, Math.hypot(x1 - x0, z1 - z0) / n * .9, i % 2 ? ink : yel, mix(x0, x1, f), .9, mix(z0, z1, f), par, false); d.lookAt(par.localToWorld(new T.Vector3(x1, .9, z1))); } for (let i = 0; i <= 4; i++) cyl(.05, .05, 1.0, wood2, mix(x0, x1, i / 4), .5, mix(z0, z1, i / 4), par, 6); };

  // ---- personajes: CÓNDOR (Ecuador) y GALLITO DE LAS ROCAS (Perú)
  const blk = toon(0x1c1c24), blk2 = toon(0x2c2c36), ivory = toon(0xeadfc4), skin = toon(0xc98f86), comb = toon(0x8a2a2a), ora = toon(0xff5a14), ora2 = toon(0xd9400a), jg = toon(0x1f7a4a), jg2 = toon(0x145c36), mud = toon(0x7a5a3a);
  function eyes(h, y, z, sx, r = .1) { const L = []; for (const q of [-1, 1]) { const e = grp(q * sx, y, z, h); sph(r, white, 0, 0, 0, e, 12); sph(r * .6, ink, 0, 0, r * .6, e, 10); sph(r * .2, white, r * .2, r * .3, r * 1.1, e, 6); L.push(e); } return L; }
  function condor(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = mesh(new T.CapsuleGeometry(.44, .62, 8, 18), blk, 0, .95, 0, g); bd.scale.set(1, 1, .88);
    const rf = mesh(new T.TorusGeometry(.3, .13, 10, 20), white, 0, 1.5, 0, g); rf.rotation.x = Math.PI / 2;
    for (const q of [-1, 1]) { cyl(.06, .05, .5, steel2, q * .2, .22, 0, g, 8); const f = box(.26, .06, .3, steel2, q * .2, .02, .08, g); }
    const h = grp(0, 1.78, .04, g); sph(.3, skin, 0, 0, 0, h, 18); const cb = sph(.14, comb, 0, .26, .1, h, 10); cb.scale.set(.5, 1, 1.4);
    const bk = mesh(new T.ConeGeometry(.1, .34, 10), ivory, 0, -.06, .38, h); bk.rotation.x = Math.PI / 2 + .35; sph(.06, ink, 0, -.15, .52, h, 8);
    u.eyes = eyes(h, .08, .22, .15, .09);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .44, 1.32, 0, g); const w = mesh(new T.CapsuleGeometry(.16, .9, 6, 12), blk2, 0, -.5, 0, a); w.scale.set(1, 1, .4); const p = box(.08, .5, .2, white, q * .08, -.55, .02, a); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  function gallito(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = sph(.5, ora, 0, .82, 0, g, 22); bd.scale.set(1, 1.05, .95);
    for (const q of [-1, 1]) { cyl(.05, .05, .4, toon(0xe0a020), q * .18, .2, 0, g, 8); box(.22, .05, .26, toon(0xe0a020), q * .18, .02, .08, g); }
    const tl = box(.5, .2, .6, blk, 0, .7, -.55, g); tl.rotation.x = -.5;
    const h = grp(0, 1.5, .05, g); sph(.32, ora, 0, 0, 0, h, 18); const cr = sph(.36, ora2, 0, .26, .12, h, 16); cr.scale.set(.32, 1, 1.15);
    const bk = mesh(new T.ConeGeometry(.08, .22, 8), toon(0xf2c230), 0, -.06, .36, h); bk.rotation.x = Math.PI / 2;
    u.eyes = eyes(h, .06, .24, .15, .09);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .48, 1.05, 0, g); const w = mesh(new T.CapsuleGeometry(.15, .62, 6, 12), blk, 0, -.36, 0, a); w.scale.set(1, 1, .45); box(.06, .3, .16, toon(0x9aa0a8), q * .08, -.4, .02, a); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const bAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.15, 2.5, o.up || 0) + (o.flap ? .9 * Math.sin(t * 16) : 0) + .35 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * .9 + (i && o.sweep ? .35 * Math.sin(t * 4) : 0); }); u.h.rotation.z = .1 * Math.sin(t * 3.2) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); g.position.y = (o.jump ? .2 * hop(t, 7) : 0) + (o.base || 0); };
  const hat = (b, y = .22) => { const hm = grp(0, y, 0, b.userData.h); mesh(new T.SphereGeometry(.4, 20, 10, 0, 6.2832, 0, 1.5), jg2, 0, 0, 0, hm); cyl(.48, .48, .05, toon(0x0e3f25), 0, .02, 0, hm, 20); box(.5, .12, .05, basic({ color: 0x9fe8ff, transparent: true, opacity: .7 }), 0, -.08, .4, hm); return hm; };
  // ---- selva: árboles instanciados (tronco + 2 copas)
  const jungle = (par, pts) => { const n = pts.length, tr = new T.InstancedMesh(new T.CylinderGeometry(.08, .12, 1, 6), toon(0x5a3a22), n), c1 = new T.InstancedMesh(new T.IcosahedronGeometry(.6, 1), lam(0x2e9e5b), n), c2 = new T.InstancedMesh(new T.IcosahedronGeometry(.45, 1), lam(0x1f7a4a), n); const m = new T.Matrix4(), q = new T.Quaternion(), v = new T.Vector3(), sc = new T.Vector3();
    pts.forEach(([x, y, z, s], i) => { m.compose(v.set(x, y + .5 * s, z), q, sc.set(s, s, s)); tr.setMatrixAt(i, m); m.compose(v.set(x, y + 1.2 * s, z), q, sc.set(s, s * .85, s)); c1.setMatrixAt(i, m); m.compose(v.set(x + .2 * s, y + 1.65 * s, z + .1 * s), q, sc.set(s, s, s)); c2.setMatrixAt(i, m); });
    [tr, c1, c2].forEach((o) => { o.castShadow = true; par.add(o); }); return [tr, c1, c2]; };
  const rnd = (k) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const ground = (par, c = 0x3f8f4f) => { const gr = mesh(new T.PlaneGeometry(300, 300), lam(c), 0, 0, -20, par, false); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; return gr; };
  const hills = (par, list) => list.map(([x, z, r, hh, c]) => { const m = mesh(new T.ConeGeometry(r, hh, 9), lam(c), x, hh / 2 - .1, z, par, false); m.rotation.y = x * .7; return m; });
  const treesOn = (list, n, seed) => { const P_ = []; for (let i = 0; i < n; i++) { const [x, z, r, hh] = list[i % list.length], a = rnd(seed + i) * 6.28, d = (.15 + .75 * rnd(seed + i * 3.3)) * r; P_.push([x + Math.cos(a) * d, hh * (1 - d / r) - .2, z + Math.sin(a) * d, .7 + .6 * rnd(i + seed * 2)]); } return P_; };
  const fogs = [], fog = (par, x, y, z, s, op = .55) => { const f = mesh(new T.IcosahedronGeometry(1, 2), lam(0xffffff, { transparent: true, opacity: op, depthWrite: false }), x, y, z, par, false); f.scale.set(s * 2.2, s * .5, s); f.userData = { x, op, k: fogs.length }; fogs.push(f); return f; };
  const glowM = (m) => { m.userData.glow = sph(.36, lam(0xff3030, { transparent: true, opacity: 0, depthWrite: false }), 0, .1, 0, m, 12); m.userData.glow.scale.y = .35; return m; };
  const scrollT = word(700, 360, ['PAZ', '1998'], '#fff4dc', '#15202e', 130, '#c9a320');
  const calT = (y, sub, c = '#e0303f') => ctex(512, 560, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 512, 560); x.fillStyle = c; x.fillRect(0, 0, 512, 150); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 90px ${FF}`; x.fillText(sub, 256, 115, 470); x.fillStyle = '#15202e'; x.font = `400 260px ${FF}`; x.fillText(y, 256, 430, 480); x.strokeStyle = '#15202e'; x.lineWidth = 16; x.strokeRect(8, 8, 496, 544); for (const q of [140, 372]) { x.fillStyle = '#8a8f99'; x.fillRect(q - 10, -4, 20, 40); } });
  const calendar = (par, x, y, z, s, texs) => { const g = grp(x, y, z, par); g.scale.setScalar(s); const p = plane(2.4, 2.62, texs[0], 0, 0, 0, g); g.userData = { p, texs }; return g; };
  const setCal = (g, i) => { g.userData.p.material.map = g.userData.texs[i]; };
  const flagPole = (par, k, x, z, s = 1) => { const g = flagOn(par, k, x, 0, z, s); return g; };

  // ================= A. GANCHO (x=0): selva, hito Ecuador–Perú, cóndor y gallito con el papel de la PAZ 1998, minas que brillan bajo tierra, sello SIGUE MINADA
  const A = grp(0, 0, 0, scene); let cA, gA, scA, stA, minA = [], hitoA; {
    ground(A, 0x4f9a52); const HA = [[-9, -14, 6, 9, 0x2f7d4a], [-2, -18, 7, 11, 0x24694a], [6, -15, 6, 8.5, 0x2f7d4a], [13, -19, 7, 10, 0x24694a]]; hills(A, HA); jungle(A, treesOn(HA, 70, 3).concat(Array.from({ length: 22 }, (_, i) => [-11 + i * 1.05 + rnd(i) * .5, 0, -5.5 - rnd(i + 9) * 3, .9 + .5 * rnd(i + 4)])));
    for (let i = 0; i < 5; i++) fog(A, -10 + i * 5.5, 3 + (i % 2) * 2, -12 - (i % 3) * 2, 2.2);
    hitoA = grp(0, 0, -2.4, A); box(1.0, .4, 1.0, cream, 0, .2, 0, hitoA); const ob = mesh(new T.CylinderGeometry(.22, .5, 2.6, 4), white, 0, 1.7, 0, hitoA); ob.rotation.y = Math.PI / 4;
    flagOn(A, 'EC', -1.6, 0, -2.8, 1.0); flagOn(A, 'PE', 1.6, 0, -2.8, 1.0);
    cA = condor(A, 1.0); cA.position.set(-1.15, 0, .9); cA.rotation.y = .35; gA = gallito(A, 1.05); gA.position.set(1.15, 0, .9); gA.rotation.y = -.35;
    scA = plane(1.5, .78, scrollT, 0, 1.25, 1.45, A); scA.rotation.x = -.15;
    for (let i = 0; i < 9; i++) { const m = glowM(apMine(A, 1.6)); m.position.set(-3.2 + (i % 5) * 1.6 + (i > 4 ? .8 : 0), -.06, i > 4 ? 3.3 : 2.4 - (i % 2) * .4); m.userData.k = i; minA.push(m); }
    for (let i = 0; i < 4; i++) warnSign(A, [-3.6, 3.6, -2.6, 2.7][i], [1.0, 1.0, -1.2, -1.2][i], .8, [.5, -.5, .3, -.3][i]);
    stA = plane(4.2, 1.95, stampT('¡SIGUE', 'MINADA!'), 0, 0, 0, A, { transparent: true });
    anchor('cA', cA, 0, 2.5, 0); anchor('gA', gA, 0, 2.4, 0); }

  // ================= B. MAPA (500): Sudamérica en relieve; recap Chile con minas; Ecuador y Perú se levantan; minas en su frontera; 1995
  const B = grp(500, 0, 0, scene), X = (lo) => (lo + 68) * 1.1, Z = (la) => -(la + 36) * 1.1; let bG = {}, chM = [], ecM = []; {
    const s = mesh(new T.PlaneGeometry(600, 600), lam(0x0f4a40, { emissive: 0x07302a, emissiveIntensity: .5 }), 0, -.9, 0, B, false); s.rotation.x = -Math.PI / 2;
    const cs = { Chile: [0xf0564e, 0xa82a3a, .45], Peru: [0xff7a3a, 0xc4501a, .45], Ecuador: [0xffd23a, 0xc99a1a, .45], Colombia: [0xb8e0c0, 0x7aa886, .3], Brazil: [0x9ad3a8, 0x5e9a70, .3], Bolivia: [0xc8e6cf, 0x8ab096, .3], Argentina: [0xc8e6cf, 0x8ab096, .3] };
    for (const [n, rs] of Object.entries(GEO)) { const g = grp(0, 0, 0, B); bG[n] = g; const [a, b, h] = cs[n] || [0xa9d4b4, 0x6e9a7a, .3]; for (const r of rs) { const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](X(lo), -Z(la))); const ge = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(a), lam(b)], 0, -.6, 0, g, false); } }
    [[-70.2, -18.4], [-69.4, -18.6], [-68.4, -21.4], [-67.6, -23.0], [-68.6, -27], [-70.2, -33], [-71.5, -42], [-72.2, -49], [-69.3, -52.3], [-68.6, -54.9]].forEach(([lo, la], i) => { const m = atMine(B, .55); m.userData.p = [X(lo), Z(la)]; m.userData.k = i; chM.push(m); });
    [[-75.2, -.2], [-76.6, -1.0], [-77.6, -2.4], [-78.2, -3.2], [-78.4, -3.9], [-78.6, -4.6], [-79.0, -5.0], [-79.6, -4.5], [-80.2, -3.9]].forEach(([lo, la], i) => { const m = atMine(B, .55); m.userData.p = [X(lo), Z(la)]; m.userData.k = i; ecM.push(m); });
    anchor('ec', B, X(-78.8), .8, Z(-1.2)); anchor('pe', B, X(-75.5), .8, Z(-9.5)); anchor('cen', B, X(-78.4), .8, Z(-4.2)); anchor('chi', B, X(-70), .8, Z(-25)); }

  // ================= C. CORDILLERA DEL CÓNDOR (1000): montes verdes, río Cenepa, niebla, campamentos EC/PE, cóndor que sobrevuela, minas que caen de los dos lados
  const C = grp(1000, 0, 0, scene); let cC, minC = [], campE, campP; {
    ground(C, 0x3e8a4c); const HC = [[-5, -6, 5.5, 7, 0x2f7d4a], [1, -9, 6.5, 9.5, 0x24694a], [7, -6, 5, 6.5, 0x2f7d4a], [-11, -12, 7, 9, 0x2a7448], [13, -13, 7, 9, 0x2a7448]]; hills(C, HC);
    jungle(C, treesOn(HC, 120, 11).concat(Array.from({ length: 24 }, (_, i) => [-12 + i * 1.0 + (Math.abs(-12 + i) < 5 ? 99 : 0), 0, -1.5 - rnd(i + 30) * 2.5, .8 + .5 * rnd(i)])));
    const rv = mesh(new T.PlaneGeometry(2.2, 60, 1, 30), lam(0x5fc6e8, { emissive: 0x1a6080, emissiveIntensity: .25 }), 0, .04, 0, C, false); rv.rotation.x = -Math.PI / 2; rv.rotation.z = .5; { const a = rv.geometry.attributes.position; for (let i = 0; i < a.count; i++) a.setX(i, a.getX(i) + 1.6 * Math.sin(a.getY(i) * .25)); }
    plane(2.6, .8, word(620, 190, 'RÍO CENEPA', '#0f4a40', '#ffffff', 120), 1.3, 1.0, -1.6, C);
    for (let i = 0; i < 7; i++) fog(C, -12 + i * 4, 4 + (i % 3) * 1.5, -6 - (i % 2) * 5, 2.4);
    const camp = (k, x, z, c) => { const g = grp(x, 0, z, C); const te = mesh(new T.ConeGeometry(1.0, 1.1, 4), toon(c), 0, .55, 0, g); te.rotation.y = Math.PI / 4; flagOn(g, k, .9, 0, 0, .7); return g; };
    campE = camp('EC', -2.6, .6, 0x6b7a3a); campP = camp('PE', 2.6, .6, 0x7a5a3a);
    cC = condor(C, 1.5);
    for (let i = 0; i < 14; i++) { const m = apMine(C, 1.4); glowM(m); const side = i % 2 ? 1 : -1; m.userData.s = side; m.userData.k = i; m.userData.p = [-side * (.2 + (i >> 1) * .3), 1.4 + ((i * 7) % 5) * .45]; minC.push(m); }
    anchor('campE', campE, 0, 2.0, 0); anchor('campP', campP, 0, 2.0, 0); anchor('cC', cC, 0, 1.2, 0); }

  // ================= D. ECUADOR (1500): cóndor con casco y detector, minas que vuelan a la pila DESTRUIDAS, campo de 1.700 que quedan, calendario 2025 y sello 0
  const D = grp(1500, 0, 0, scene), NP = 160; let cD, pileD, flyD = [], remD = [], calD, stD; {
    ground(D, 0x6aa85a); jungle(D, Array.from({ length: 40 }, (_, i) => [-14 + (i % 20) * 1.5 + rnd(i) * .6, 0, -6 - (i > 19 ? 3 : 0) - rnd(i + 5) * 2, 1 + .5 * rnd(i + 2)])); hills(D, [[-8, -16, 7, 9, 0x2f7d4a], [4, -18, 8, 11, 0x24694a]]);
    tapeLine(D, -6, -3.6, 6, -3.6, 20);
    cD = condor(D, 1.0); cD.position.set(-1.8, 0, 1.0); cD.rotation.y = .45; hat(cD, .2); const dd = detector(cD.userData.ar[1]); dd.position.set(0, -.6, .05);
    const cont = grp(2.0, 0, -.8, D); box(2.4, 1.2, 1.6, yel, 0, .6, 0, cont); box(2.5, .1, 1.7, yel2, 0, 1.22, 0, cont); plane(2.1, .55, word(620, 160, 'DESTRUIDAS', '#e09a0c', '#15202e', 110), 0, .65, .81, cont);
    pileD = new T.InstancedMesh(new T.CylinderGeometry(.2, .22, .14, 12), olive, NP); pileD.castShadow = true; D.add(pileD); pileD.position.set(2.0, 1.25, -.8);
    for (let i = 0; i < 10; i++) { const m = apMine(D, 1.3); m.userData.k = i; m.userData.p = [-3.0 + (i % 5) * .9, 2.3 + Math.floor(i / 5) * .8]; flyD.push(m); }
    for (let i = 0; i < 24; i++) { const m = glowM(apMine(D, 1.1)); m.position.set(-4.4 + (i % 8) * 1.25 + (Math.floor(i / 8) % 2) * .6, -.05, -2.0 - Math.floor(i / 8) * .7); m.userData.k = i; remD.push(m); }
    calD = calendar(D, 2.5, 0, 1.6, .9, [calT('2025', 'AÑO')]); stD = plane(3.2, 1.5, stampT('0', 'SACADAS EN 2025'), 0, 0, 0, D, { transparent: true });
    anchor('cD', cD, 0, 2.6, 0); anchor('cont', cont, 0, 2.2, 0); anchor('remD', D, 0, .6, -2.6); }

  // ================= E. PLAZOS (2000): a la izq. Ecuador (calendario 2009 → 5 sellos PRÓRROGA → 2027); a la der. (x+14) Perú: gallito, 28 parcelas, calendario 2029
  const E = grp(2000, 0, 0, scene), NZ = 28; let cE, calE, stE = [], gE, calP, zI = []; {
    ground(E, 0x7fae6a); jungle(E, Array.from({ length: 50 }, (_, i) => [-10 + (i % 25) * 1.4 + rnd(i) * .5, 0, -6 - (i > 24 ? 2.5 : 0) - rnd(i + 7) * 2, 1 + .5 * rnd(i + 3)]));
    cE = condor(E, .95); cE.position.set(-2.0, 0, 1.0); cE.rotation.y = .4;
    calE = calendar(E, .8, 2.1, -.2, 1.25, [calT('2009', 'PLAZO'), calT('2027', 'NUEVO PLAZO', '#2e9e5b')]); cyl(.06, .06, 2.0, wood2, .8, 1.0, -.25, E, 6);
    for (let i = 0; i < 5; i++) { const s = plane(2.6, 1.2, stampT('PRÓRROGA', `N.º ${i + 1}`, ['#e0303f', '#e09a0c', '#7d4fd1', '#1f5fd1', '#e23b3b'][i]), 0, 0, 0, E, { transparent: true }); stE.push(s); }
    gE = gallito(E, 1.0); gE.position.set(12.4, 0, 1.4); gE.rotation.y = -.35; hat(gE, .24); const dg = detector(gE.userData.ar[0]); dg.position.set(0, -.5, .05);
    const base = new T.BoxGeometry(1.1, .08, 1.1), ring = new T.RingGeometry(.52, .6, 4, 1, Math.PI / 4); ring.rotateX(-Math.PI / 2);
    const iB = new T.InstancedMesh(base, toon(0x9c7a4a), NZ), iF = new T.InstancedMesh(ring, basic({ color: 0xffc81e, side: T.DoubleSide }), NZ), iP = new T.InstancedMesh(new T.CylinderGeometry(.03, .03, .9, 5), steel2, NZ), iM = new T.InstancedMesh(new T.BoxGeometry(.36, .24, .02), basic({ color: 0xe0303f, side: T.DoubleSide }), NZ);
    [iB, iF, iP, iM].forEach((m) => { m.castShadow = true; E.add(m); }); zI = [iB, iF, iP, iM];
    calP = calendar(E, 15.9, 2.0, .6, 1.0, [calT('2029', 'PLAZO PERÚ')]); flagOn(E, 'PE', 10.4, 0, -2.4, .9);
    anchor('calE', calE, 0, 1.9, 0); anchor('gE', gE, 0, 2.4, 0); anchor('zon', E, 14.6, .8, -1.4); }
  const zm = new T.Matrix4(), zq = new T.Quaternion(), zv = new T.Vector3(), zs = new T.Vector3();
  const setZ = (im, i, x, y, z, s, ry = 0) => { zq.setFromEuler(new T.Euler(0, ry, 0)); zm.compose(zv.set(x, y, z), zq, zs.set(s, s, s)); im.setMatrixAt(i, zm); };

  // ================= F. HELICÓPTERO (2500): montes en la niebla, campo minado arriba, helicóptero que llega; la niebla se cierra; bandera a media asta y lazo de luto
  const F = grp(2500, 0, 0, scene); let hF, poleF, ribF, fogF = []; {
    ground(F, 0x3a7a48); const HF = [[-6, -8, 6, 8, 0x2a6a44], [2, -12, 7, 11, 0x235c3e], [9, -8, 6, 8, 0x2a6a44], [-1, -3, 4, 4.4, 0x347a4a]]; hills(F, HF); jungle(F, treesOn(HF, 120, 21));
    const top = grp(-1, 4.3, -3, F); for (let i = 0; i < 3; i++) warnSign(top, -1.2 + i * 1.2, .2 - (i % 2) * .4, .6);
    const dark = toon(0x2b2f36), oli = toon(0x4f5d2f), oli2 = toon(0x3a4522);
    hF = (() => { const g = grp(0, 0, 0, F); const b = mesh(new T.CapsuleGeometry(.75, 1.6, 6, 14), oli, 0, 0, 0, g); b.rotation.z = Math.PI / 2; const gl = sph(.6, glass, 1.05, .15, 0, g, 12); gl.scale.set(.8, .7, .9); const tb = cyl(.12, .25, 3.2, oli2, -2.3, .25, 0, g, 8); tb.rotation.z = Math.PI / 2 + .08; box(.15, .9, .6, oli2, -3.8, .6, 0, g);
      const rot = grp(0, .95, 0, g); cyl(.08, .08, .3, dark, 0, -.1, 0, rot, 8); for (let i = 0; i < 2; i++) box(5.2, .05, .28, dark, 0, 0, 0, rot).rotation.y = i * Math.PI / 2; const tr = grp(-3.8, .6, .35, g); for (let i = 0; i < 2; i++) box(.06, 1.2, .14, dark, 0, 0, 0, tr).rotation.x = i * Math.PI / 2;
      for (const q of [-1, 1]) box(2.4, .07, .07, dark, 0, -.95, q * .55, g); plane(1.2, .4, word(360, 120, 'PERÚ', '#4f5d2f', '#ffffff', 90), -.2, .1, .78, g); g.userData = { rot, tr }; return g; })();
    for (let i = 0; i < 12; i++) fogF.push(fog(F, -14 + i * 2.6, 1.5 + (i % 4) * 1.4, -1 - (i % 3) * 3.5, 2.0 + (i % 2), .0));
    poleF = flagOn(F, 'PE', .8, 0, 2.6, 1.0); poleF.visible = false;
    ribF = plane(1.6, 1.9, ctex(400, 480, (x) => { x.fillStyle = '#15202e'; x.lineWidth = 64; x.strokeStyle = '#15202e'; x.lineCap = 'round'; x.beginPath(); x.moveTo(200, 200); x.bezierCurveTo(60, 40, 20, 260, 200, 200); x.moveTo(200, 200); x.bezierCurveTo(340, 40, 380, 260, 200, 200); x.stroke(); x.beginPath(); x.moveTo(190, 210); x.lineTo(110, 460); x.moveTo(210, 210); x.lineTo(290, 460); x.stroke(); }), -.9, 2.2, 2.4, F, { transparent: true }); ribF.visible = false;
    anchor('hF', hF, 0, 1.4, 0); anchor('top', top, 0, 1.4, 0); }

  // ================= G. CIERRE (3000): cóndor y gallito juntos con detectores, minas que saltan al balde común, banderas, signo de pregunta
  const G = grp(3000, 0, 0, scene); let cG2, gG, minG = [], qG; {
    ground(G, 0x5f9f58); jungle(G, Array.from({ length: 36 }, (_, i) => [-11 + (i % 18) * 1.3 + rnd(i) * .5, 0, -5 - (i > 17 ? 2.5 : 0) - rnd(i + 3) * 2, 1 + .5 * rnd(i + 8)])); hills(G, [[-7, -15, 7, 9, 0x2f7d4a], [5, -17, 8, 11, 0x24694a]]);
    flagOn(G, 'EC', -2.6, 0, -2.6, .95); flagOn(G, 'PE', 2.6, 0, -2.6, .95);
    cG2 = condor(G, 1.0); cG2.position.set(-1.2, 0, .8); cG2.rotation.y = .3; hat(cG2, .2); detector(cG2.userData.ar[1]).position.set(0, -.6, .05);
    gG = gallito(G, 1.05); gG.position.set(1.2, 0, .8); gG.rotation.y = -.3; hat(gG, .24); detector(gG.userData.ar[0]).position.set(0, -.5, .05);
    for (let i = 0; i < 8; i++) { const m = glowM(apMine(G, 1.4)); m.position.set(-3 + (i % 4) * 2 + (i > 3 ? 1 : 0), -.05, i > 3 ? 3.0 : 2.2); m.userData.k = i; minG.push(m); }
    qG = plane(2.6, 2.6, qT, 0, 4.2, -.5, G, { transparent: true });
    anchor('cG', cG2, 0, 2.5, 0); anchor('gG', gG, 0, 2.4, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const pulseM = (m, t, on) => { m.userData.glow.material.opacity = on ? .3 + .25 * Math.sin(t * 9 + m.userData.k) : 0; };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    fogs.forEach((f) => { const k = f.userData.k; f.position.x = f.userData.x + .6 * Math.sin(t * .4 + k); });
    if (A.visible) {
      const pz = t - P.paz, mi = t - P.min;
      bAnim(cA, t, { hold: pz > 0 ? .7 : .3, wow: mi > 0 ? 1 : 0, look: mi > 0 ? -.4 : 0 }); bAnim(gA, t, { hold: pz > 0 ? .7 : .3, wow: mi > 0 ? 1 : 0, look: mi > 0 ? .4 : 0, jump: mi > 0 ? 0 : 1 });
      cA.position.x = -1.15 + .25 * ease(cl(pz / .4)); gA.position.x = 1.15 - .25 * ease(cl(pz / .4));
      scA.position.y = 1.25 + .06 * Math.sin(t * 3) + .3 * land(pz);
      minA.forEach((m) => { const k = m.userData.k, u = mi - k * .05; m.position.y = u > 0 ? mix(-.06, .06, cl(u / .2)) + .2 * land(u) : -.06; m.userData.glow.material.opacity = .22 + .2 * Math.sin(t * 7 + k) + (u > 0 ? .25 : 0); });
      stA.visible = mi > .45; const su = cl((mi - .45) / .22); stA.position.set(0, mix(6, 2.05, su * su) + .2 * land(mi - .67), 4.4); stA.scale.setScalar(Math.max(.01, mix(.7, .36, su))); stA.lookAt(cam.position);
    }
    if (B.visible) {
      const rise = (n, a, h) => { const g = bG[n]; if (!g) return; const u = t - a; g.position.y = u < 0 ? -.2 : h * land(u) + mix(-.2, .35, cl(u / .3)); };
      rise('Ecuador', P.otra, .9); rise('Peru', P.otra + .25, .9); if (bG.Chile) bG.Chile.position.y = .05 + .05 * Math.sin(t * 3);
      chM.forEach((m) => { const k = m.userData.k, u = t - P.chi0 - k * .05, [x, z] = m.userData.p; m.visible = u > 0; m.position.set(x, .2 + mix(5, 0, cl(u / .25) ** 2) + .3 * land(u - .25), z); m.rotation.y = k; });
      ecM.forEach((m) => { const k = m.userData.k, u = t - P.cen - k * .09, [x, z] = m.userData.p; m.visible = u > 0; m.position.set(x, .6 + mix(6, 0, cl(u / .25) ** 2) + .4 * land(u - .25), z); m.rotation.y = k; });
    }
    if (C.visible) {
      const cu = pr(t, P.con - .6, P.sel + .4); cC.position.set(mix(-7, 7, cu), 6.2 + .4 * Math.sin(t * 2), -1.5); cC.rotation.set(.25, -.3, .2 * Math.sin(t * 3)); bAnim(cC, t, { up: 1.0, flap: 1 }); cC.visible = cu > 0 && cu < 1;
      minC.forEach((m) => { const k = m.userData.k, s = m.userData.s, a = P.sem + (k >> 1) * .14 + (k % 2) * .07, u = t - a, [x, z] = m.userData.p, f = cl(u / .55), x0 = s * 2.6; m.visible = u > 0; m.position.set(mix(x0, x, f), mix(1.2, 0, f) + 3.2 * Math.sin(Math.PI * f) + .15 * land(u - .55), mix(.2, z, f)); m.rotation.set(f < 1 ? u * 9 : 0, k, 0); pulseM(m, t, f >= 1); });
      campE.scale.setScalar(1 + .06 * land(t - P.dos)); campP.scale.setScalar(1 + .06 * land(t - P.dos - .15));
    }
    if (D.visible) {
      bAnim(cD, t, { sweep: t < P.que ? 1 : 0, wow: t > P.ni ? 1 : 0, look: t > P.que ? .5 : 0, tilt: t > P.ni ? -.25 : 0, up: t > P.ni ? .45 : 0 });
      const nOn = Math.floor(NP * ease(pr(t, P.des - .1, P.des + 2.0))); for (let i = 0; i < NP; i++) { const r = Math.floor(Math.cbrt(i) * 1.2), a = i * 2.399, rr = Math.max(0, .95 - r * .2) * Math.sqrt((i % 17) / 17 + .1); setZ(pileD, i, Math.cos(a) * rr, i < nOn ? r * .11 : -9, Math.sin(a) * rr * .7, 1, i); } pileD.instanceMatrix.needsUpdate = true;
      flyD.forEach((m) => { const k = m.userData.k, a = P.des + k * .17, u = t - a, [x, z] = m.userData.p, f = ease(cl(u / .5)); m.visible = u < .5; m.position.set(mix(x, 2.0, f), u < 0 ? .02 : 2.6 * Math.sin(Math.PI * f) + mix(0, 1.3, f), mix(z, -.8, f)); m.rotation.x = u > 0 ? u * 10 : 0; });
      remD.forEach((m) => { const u = t - P.que - m.userData.k * .03; m.visible = u > 0; m.position.y = u > 0 ? -.05 + .25 * land(u) : -.05; pulseM(m, t, u > 0); });
      const cu = t - P.n25; calD.visible = cu > 0; calD.position.set(2.5, mix(9, 1.8, cl(cu / .3) ** 2) + .2 * land(cu - .3), 1.6); calD.rotation.z = .08 * Math.sin(t * 2);
      const nu = t - P.ni; stD.visible = nu > 0; const su = cl(nu / .2); stD.position.set(1.6, mix(7, 2.5, su * su) + .12 * land(nu - .2), 2.4); stD.scale.setScalar(Math.max(.01, mix(1.5, 1, su))); stD.lookAt(cam.position);
    }
    if (E.visible) {
      const xu = t - P.n09; bAnim(cE, t, { wow: t > P.qui ? 1 : 0, cheer: 0, up: t > P.qui ? .35 : 0, look: .3, tilt: t > P.qui ? .2 : 0, jump: xu > 0 && t < P.qui ? 1 : 0 });
      setCal(calE, t > P.qui + .95 ? 1 : 0); calE.scale.setScalar(1.25 * (1 + .1 * land(t - P.qui - .95)));
      stE.forEach((s, i) => { const u = t - P.qui - i * .14; s.visible = u > 0 && t < P.qui + .95; const f = cl(u / .18); s.position.set(.8 + (i % 2 ? .25 : -.25), mix(8, .8 + i * .55, f * f) + .1 * land(u - .18), .9 + i * .02); s.rotation.set(0, 0, (i % 2 ? .12 : -.1)); s.scale.setScalar(.75); });
      bAnim(gE, t, { sweep: 1, wow: t > P.pla ? 1 : 0, look: t > P.zon ? -.5 : 0 });
      for (let i = 0; i < NZ; i++) { const c = i % 7, r = Math.floor(i / 7), x = 13.2 + c * 1.35 - 3.6, z = -.6 - r * 1.35, u = t - (P.zon + i * .035), s = Math.max(.001, damp(u, 12, 5)); setZ(zI[0], i, x, .04, z, s); setZ(zI[1], i, x, .1, z, s); setZ(zI[2], i, x + .4, .45 * s, z - .4, s); setZ(zI[3], i, x + .59, .78 * s, z - .4, s, .15 * Math.sin(t * 6 + i)); } zI.forEach((m) => { m.instanceMatrix.needsUpdate = true; });
      const pu = t - P.pla; calP.visible = pu > 0; calP.position.set(15.9, mix(9, 2.2, cl(pu / .3) ** 2) + .2 * land(pu - .3), .6);
    }
    if (F.visible) {
      const hu = pr(t, P.f0, P.est + .6); hF.position.set(mix(8, -3.5, hu), mix(3.6, 5.6, hu) + .2 * Math.sin(t * 2.2), mix(2.0, -1.5, hu)); hF.rotation.set(.0, Math.PI, .08 * Math.sin(t * 1.7) - .1); hF.userData.rot.rotation.y = t * 40; hF.userData.tr.rotation.z = t * 60;
      const fd = ease(pr(t, P.nov, P.est + .6)); fogF.forEach((f, i) => { f.material.opacity = mix(.22, .72, fd) * (i % 3 === 2 ? .8 : 1); }); hF.visible = t < P.est + .7;
      const mu = t - P.mur; poleF.visible = mu > 0; ribF.visible = mu > .3; if (poleF.visible) { poleF.userData.f.position.y = mix(2.4, 1.5, ease(cl(mu / 1.0))); } ribF.scale.setScalar(Math.max(.01, damp(mu - .3, 10, 5)));
      ribF.lookAt(cam.position); if (mu > 0) fogF.forEach((f) => { f.material.opacity = mix(.72, .4, cl(mu / .8)); });
    }
    if (G.visible) {
      bAnim(cG2, t, { sweep: 1, wow: t > P.tre && t < P.tre + 2.2 ? 1 : 0 }); bAnim(gG, t, { sweep: 1, wow: t > P.tre && t < P.tre + 2.2 ? 1 : 0, jump: t > P.leo ? 1 : 0 });
      minG.forEach((m) => { pulseM(m, t, true); m.position.y = -.05 + .03 * Math.sin(t * 5 + m.userData.k); });
      const qu = t - P.tre - .2; qG.visible = qu > 0 && t < P.seg - .2; qG.scale.setScalar(Math.max(.01, damp(qu, 10, 4))); qG.position.y = 4.2 + .25 * Math.sin(t * 3); qG.lookAt(cam.position);
    }
  } };
}
