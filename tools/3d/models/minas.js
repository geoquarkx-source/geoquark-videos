// Minas en la frontera de Chile (PARTE 1 de "Fronteras minadas", reel 24/12/2026). Seis decorados (x = 0/500/1000/1500/2000/2500), se elige por la x de la cámara.
//  ARICA (0): desierto, cerco con carteles PELIGRO MINAS, pudú con detector, minas que saltan a una pila, sello TODAVÍA QUEDAN
//  CAMIONETA (500): huella, hito con Perú, camioneta que vuela (humo de dibujito) · MAPA del cono sur en relieve (1000) con minas que caen en las fronteras y Ecuador–Perú al final
//  194 CAMPOS (1500): franja de parcelas cercadas que aparecen de norte a sur · DESMINADO (2000): contenedor, sello OTTAWA, antitanque gigante con X · PESO (2500): medidor, pudú vs. camioneta
// Reusables nuevos: atMine() mina antitanque, apMine() antipersonal, pickup() camioneta, puff() humo, gauge() medidor de aguja, warnSign() cartel triangular, detector(). De penco.js: pudu()/pAnim().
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
  const SK = [skT('#1f5fd1', '#7fb7f0', '#ffe2b0'), skT('#ff9a5a', '#ffc98a', '#ffeccc'), skT('#0d1b3d', '#1e3a6e', '#3b5f9a'), skT('#2f86e0', '#9fd0f5', '#fff3d6'), skT('#f6e7c8', '#fbf1dc', '#fffaf0'), skT('#e9a15a', '#f6cf8f', '#fff0d0')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0xb89a6a, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe0303f), yel = toon(0xffc81e), yel2 = toon(0xe09a0c), olive = toon(0x5d6b3a), olive2 = toon(0x3f4a26), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), sand = toon(0xe6c08a), sand2 = toon(0xcf9f62), cobalt = toon(0x1f5fd1), green = toon(0x2e9e5b), gold = toon(0xffcc33), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518);
  const FL = {
    CL: ctex(270, 180, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); star(x, 45, 45, 26, '#ffffff'); }),
    PE: ctex(270, 180, (x) => { x.fillStyle = '#d91023'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); }),
    BO: ctex(270, 180, (x) => { ['#d52b1e', '#f9e300', '#007934'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); }),
    AR: ctex(270, 180, (x) => { ['#74acdf', '#ffffff', '#74acdf'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 18, 0, 7); x.fill(); }),
    EC: ctex(270, 180, (x) => { x.fillStyle = '#ffdd00'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#034ea2'; x.fillRect(0, 90, 270, 45); x.fillStyle = '#ed1c24'; x.fillRect(0, 135, 270, 45); }) };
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

  // ================= A. ARICA (x=0): pudú con detector, minas en la arena, cerco con carteles, pila de minas sacadas, sello TODAVÍA QUEDAN
  const A = grp(0, 0, 0, scene); let pA, detA, minesA = [], pileA, stA, remA = []; {
    desert(A, 1); tapeLine(A, -7, -2.6, 7, -2.6, 22); for (let i = 0; i < 5; i++) warnSign(A, -5 + i * 2.6, -2.75, .9);
    flagOn(A, 'CL', 3.4, 0, -4.2, 1.0);
    pA = pudu(A, 1.0); pA.position.set(-.5, 0, 1.4); pA.rotation.y = .35; helmet(pA); detA = detector(pA.userData.ar[1]); detA.position.set(0, -.5, .05);
    pileA = grp(2.1, 0, .2, A); for (let i = 0; i < 12; i++) { const m = apMine(pileA, 1.2); m.position.set(Math.cos(i * 2.1) * (.15 + (i % 3) * .22), (i % 4) * .14, Math.sin(i * 2.1) * (.15 + (i % 3) * .22)); m.rotation.set(i * .4, i, i * .3); m.userData.k = i; }
    for (let i = 0; i < 10; i++) { const m = apMine(A, 1.3); m.userData.k = i; m.userData.p = [-2.6 + (i % 5) * 1.25 + (i > 4 ? .5 : 0), i > 4 ? 3.1 : 2.2]; minesA.push(m); }
    for (let i = 0; i < 4; i++) { const m = atMine(A, .8); m.position.set([-1.9, 1.1, -.9, 2.4][i], -.12, [-.4, -1.4, -2.0, -1.0][i]); m.userData.k = i; remA.push(m); m.userData.glow = sph(.9, lam(0xff3030, { transparent: true, opacity: .0 }), 0, .1, 0, m, 14); m.userData.glow.scale.y = .35; }
    stA = plane(4.2, 1.95, stampT('TODAVÍA', 'QUEDAN MINAS'), 0, 0, 0, A, { transparent: true });
    anchor('pA', pA, 0, 2.6, 0); anchor('pile', pileA, 0, 1.2, 0); }

  // ================= B. CAMIONETA (500): huella en el desierto, hito con Perú, camioneta que vuela
  const B = grp(500, 0, 0, scene); let trB, puffB, hito, dashB = []; {
    desert(B, 2); const road = mesh(new T.PlaneGeometry(60, 2.2), lam(0xcfa36c), 0, .02, 0, B, false); road.rotation.x = -Math.PI / 2; for (let i = 0; i < 20; i++) box(.9, .02, .12, lam(0xb8895a), -24 + i * 2.6, .04, (i % 2 ? .5 : -.5), B, false);
    hito = grp(6.5, 0, -3.2, B); box(1.1, .5, 1.1, cream, 0, .25, 0, hito); const ob = mesh(new T.CylinderGeometry(.25, .55, 2.6, 4), white, 0, 1.8, 0, hito); ob.rotation.y = Math.PI / 4; plane(.7, .35, word(300, 150, 'HITO', null, '#15202e', 100), 0, 1.4, .41, hito, { transparent: true });
    flagOn(B, 'CL', 4.9, 0, -3.8, .9); flagOn(B, 'PE', 7.7, 0, -3.8, .9);
    const lim = mesh(new T.PlaneGeometry(.18, 30), basic({ color: 0xffffff, transparent: true, opacity: .8 }), 6.5, .05, -3.2, B, false); lim.rotation.x = -Math.PI / 2; lim.rotation.z = .15;
    for (let i = 0; i < 4; i++) warnSign(B, -6 + i * 3.2, -1.8, .85); for (let i = 0; i < 3; i++) warnSign(B, -4.5 + i * 3.4, 1.9, .85, Math.PI);
    trB = pickup(B); trB.position.set(-5.5, 0, 0); puffB = puff(B, 18); puffB.position.set(0, 0, 0);
    for (let i = 0; i < 16; i++) { const d = box(.32, .04, .12, yel, 0, .08, 0, B, false); d.userData.k = i; dashB.push(d); }
    anchor('trB', trB, 0, 2.0, 0); anchor('hito', hito, 0, 3.4, 0); }

  // ================= C. MAPA (1000): cono sur en relieve, Chile rojo; Perú/Bolivia/Argentina se levantan; minas en las fronteras; Ecuador al final
  const C = grp(1000, 0, 0, scene), X = (lo) => (lo + 68) * 1.1, Z = (la) => -(la + 36) * 1.1; let cG = {}, minesC = [], ecM = [], qC; {
    const s = mesh(new T.PlaneGeometry(600, 600), lam(0x1a3f7a, { emissive: 0x0b2350, emissiveIntensity: .5 }), 0, -.9, 0, C, false); s.rotation.x = -Math.PI / 2;
    const cs = { Chile: [0xf0564e, 0xa82a3a, .8], Peru: [0xf7d9a8, 0xc49a62, .45], Bolivia: [0xffd23a, 0xc99a1a, .45], Argentina: [0x8ccff5, 0x4a90c0, .45], Ecuador: [0xffe066, 0xc9a320, .45] };
    for (const [n, rs] of Object.entries(GEO)) { const g = grp(0, 0, 0, C); cG[n] = g; const [a, b, h] = cs[n] || [0xe9dcc4, 0xb8a888, .3]; for (const r of rs) { const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](X(lo), -Z(la))); const ge = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(a), lam(b)], 0, -.6, 0, g, false); } }
    const pts = [[-70.37, -18.35], [-69.95, -17.9], [-69.5, -17.5], [-69.1, -18.7], [-68.95, -19.6], [-68.6, -20.6], [-68.2, -21.5], [-67.9, -22.4], [-67.3, -23.3], [-67.7, -24.5], [-68.5, -26.5], [-69.6, -29.5], [-70.2, -33.0], [-70.9, -38], [-71.8, -44], [-72.3, -49.0], [-71.0, -51.9], [-69.5, -52.25], [-68.6, -53.5], [-68.6, -54.9], [-67.6, -55.0], [-66.9, -55.2]];
    pts.forEach(([lo, la], i) => { const m = atMine(C, .55); m.userData.p = [X(lo), Z(la)]; m.userData.k = i; minesC.push(m); });
    [[-78.2, -3.4], [-78.4, -3.9], [-78.5, -4.4], [-78.6, -4.9], [-78.9, -5.0], [-79.2, -4.6], [-79.8, -4.3], [-80.2, -3.9]].forEach(([lo, la], i) => { const m = atMine(C, .5); m.userData.p = [X(lo), Z(la)]; m.userData.k = i; ecM.push(m); });
    qC = plane(4, 4, qT, X(-78.5), 5, Z(-1.5), C, { transparent: true });
    anchor('chN', C, X(-70), .6, Z(-19)); anchor('ec', C, X(-78.5), .8, Z(-1.5)); anchor('pe', C, X(-74.5), .6, Z(-11)); anchor('bo', C, X(-65), .6, Z(-17)); anchor('ar', C, X(-65), .6, Z(-36)); }

  // ================= D. 194 CAMPOS (1500): franja de parcelas cercadas con banderita roja, de norte (ARICA) a sur (BEAGLE)
  const D = grp(1500, 0, 0, scene), NF = 194, COLS = 4, SP = 1.7; let instB, instF, instP, instM; {
    desert(D, 3, false);
    const base = new T.BoxGeometry(1.3, .08, 1.3), ring = new T.RingGeometry(.62, .7, 4, 1, Math.PI / 4); ring.rotateX(-Math.PI / 2);
    instB = new T.InstancedMesh(base, toon(0xd9a56a), NF); instF = new T.InstancedMesh(ring, basic({ color: 0xffc81e, side: T.DoubleSide }), NF); instP = new T.InstancedMesh(new T.CylinderGeometry(.03, .03, .9, 5), steel2, NF); instM = new T.InstancedMesh(new T.BoxGeometry(.36, .24, .02), basic({ color: 0xe0303f, side: T.DoubleSide }), NF);
    [instB, instF, instP, instM].forEach((m) => { m.castShadow = true; D.add(m); });
    const lb = (s, z) => { const g = grp(0, 0, z, D); cyl(.08, .08, 2.6, wood2, 0, 1.3, 0, g, 8); plane(2.6, 1.0, word(620, 240, s, '#15202e', '#ffc81e', 150), 0, 2.6, .06, g); return g; };
    lb('ARICA', 1.6); lb('BEAGLE', -(Math.ceil(NF / COLS) - 1) * SP - 1.6);
    anchor('dN', D, 0, 1, 0); }
  const dm = new T.Matrix4(), dq = new T.Quaternion(), dv = new T.Vector3(), ds = new T.Vector3();
  const setI = (im, i, x, y, z, s, ry = 0) => { dq.setFromEuler(new T.Euler(0, ry, 0)); dm.compose(dv.set(x, y, z), dq, ds.set(s, s, s)); im.setMatrixAt(i, dm); };

  // ================= E. DESMINADO (2000): pudú con casco y detector, minas chicas al contenedor, sello OTTAWA, antitanque gigante con X
  const E = grp(2000, 0, 0, scene); let pE, minesE = [], cont, stE, bigE, xE; {
    desert(E, 4); tapeLine(E, -6, -3.4, 6, -3.4, 20); for (let i = 0; i < 4; i++) warnSign(E, -4.5 + i * 3, -3.5, .85);
    pE = pudu(E, 1.0); pE.position.set(-1.6, 0, 1.2); pE.rotation.y = .5; helmet(pE); const dE = detector(pE.userData.ar[1]); dE.position.set(0, -.5, .05);
    cont = grp(2.3, 0, -.4, E); box(2.0, 1.1, 1.4, green, 0, .55, 0, cont); box(2.1, .1, 1.5, toon(0x1f6e3e), 0, 1.12, 0, cont); plane(1.7, .55, word(560, 180, 'DESACTIVADAS', '#1f6e3e', '#ffffff', 100), 0, .6, .71, cont);
    for (let i = 0; i < 12; i++) { const m = apMine(E, 1.3); m.userData.k = i; m.userData.p = [-2.6 + (i % 4) * 1.0 + (i > 7 ? .5 : 0), 2.2 + Math.floor(i / 4) * .7]; minesE.push(m); }
    stE = plane(4.2, 2.0, stampT('OTTAWA', 'ANTIPERSONALES: CERO', '#2e9e5b'), 0, 0, 0, E, { transparent: true });
    bigE = atMine(E, 3.0); xE = grp(0, 0, 0, E); for (const q of [-1, 1]) { const b = box(4.4, .5, .3, red, 0, 0, 0, xE); b.rotation.z = q * .78; }
    anchor('pE', pE, 0, 2.6, 0); anchor('cont', cont, 0, 1.8, 0); anchor('bigE', E, 0, 2.2, 1.0); }

  // ================= F. PESO (2500): antitanque enterrada, medidor de aguja; el pudú pasa (nada), la camioneta pasa (¡clic!)
  const F = grp(2500, 0, 0, scene); let mF, gaugeN, lampF, pF, trF, puffF, ringF; {
    desert(F, 5); const road = mesh(new T.PlaneGeometry(60, 2.4), lam(0xcfa36c), 0, .02, 0, F, false); road.rotation.x = -Math.PI / 2;
    mF = atMine(F, 1.15); mF.position.set(-.8, -.08, 0); ringF = sph(1.1, lam(0xff3030, { transparent: true, opacity: 0 }), -.8, .1, 0, F, 16); ringF.scale.y = .3;
    const gg = grp(1.3, 0, -1.5, F); gg.scale.setScalar(.8); cyl(.12, .12, 3.2, steel2, 0, 1.6, 0, gg, 8); const face = ctex(512, 512, (x) => { x.fillStyle = '#fffaf0'; x.beginPath(); x.arc(256, 256, 250, 0, 7); x.fill(); x.lineWidth = 46; [['#2e9e5b', -3.4, -1.75], ['#ffc81e', -1.75, -1.25], ['#e0303f', -1.25, .25]].forEach(([c, a, b]) => { x.strokeStyle = c; x.beginPath(); x.arc(256, 256, 200, a, b); x.stroke(); }); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('KG', 256, 380); x.font = `400 46px ${FF}`; x.fillText('0', 90, 330); x.fillText('160', 176, 120); x.fillText('300', 440, 300); x.lineWidth = 12; x.strokeStyle = '#15202e'; x.beginPath(); x.arc(256, 256, 244, 0, 7); x.stroke(); });
    cyl(1.45, 1.45, .2, ink, 0, 3.4, 0, gg, 32).rotation.x = Math.PI / 2; plane(2.7, 2.7, face, 0, 3.4, .12, gg, { transparent: true }); gaugeN = grp(0, 3.4, .2, gg); box(.08, 1.05, .05, red, 0, .45, 0, gaugeN); sph(.12, ink, 0, 0, 0, gaugeN, 10);
    lampF = sph(.28, lam(0x551111, { emissive: 0xff2020, emissiveIntensity: 0 }), 1.75, 4.6, 0, gg, 14);
    for (let i = 0; i < 3; i++) warnSign(F, -5 + i * 5, -1.9, .85);
    pF = pudu(F, .95); pF.rotation.y = Math.PI / 2; trF = pickup(F); puffF = puff(F, 14, 0xe6dccb);
    anchor('mF', mF, 0, .5, 0); anchor('gauge', gg, 0, 5.0, 0); anchor('pF', pF, 0, 2.4, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      const que = t - P.que, fin = t > P.q;
      pAnim(pA, t, { sweep: 1, wow: que > 0 ? 1 : 0, look: que > 0 ? -.6 : 0, tilt: que > 0 ? .15 : 0 }); pA.rotation.y = .35 + .25 * Math.sin(t * 2);
      minesA.forEach((m) => { const k = m.userData.k, a = P.pull + k * .11, u = t - a, [x, z] = m.userData.p, f = ease(cl(u / .45)); m.position.set(mix(x, 2.1, f), (u < 0 ? -.05 + .04 * Math.sin(t * 6 + k) : 2.2 * Math.sin(Math.PI * cl(u / .45)) + mix(0, .5, f)), mix(z, .2, f)); m.rotation.set(u > 0 ? u * 9 : 0, k, 0); m.visible = u < .45; });
      pileA.children.forEach((m) => { const k = m.userData.k; m.visible = k < 2 || t > P.pull + (k - 2) * .11 + .45; });
      remA.forEach((m) => { const k = m.userData.k, u = t - P.que - k * .08; m.position.y = u > 0 ? mix(-.12, .05, cl(u / .2)) : -.12; m.userData.glow.material.opacity = u > 0 ? .35 + .3 * Math.sin(t * 10 + k) : 0; });
      stA.visible = que > 0; const su = cl(que / .22); stA.position.set(.3, mix(7, 2.5, su * su) + .2 * land(que - .22), 2.6); stA.scale.setScalar(Math.max(.01, mix(1.0, .62, su))); stA.lookAt(cam.position);
    }
    if (B.visible) {
      const u = t - P.vol, xt = mix(-5.5, 0, cl((t - (P.vol - 1.7)) / 1.7));
      if (u < 0) { trB.position.set(xt, .03 * hop(t, 14), 0); trB.rotation.set(0, 0, 0); }
      else { const f = cl(u / .9); trB.position.set(mix(0, 1.6, f), 3.2 * Math.sin(Math.PI * f) * (1 - .0 * f) + (f >= 1 ? .55 : 0) + .25 * land(u - .9), 0); trB.rotation.set(mix(0, Math.PI / 2, ease(f)), 0, mix(0, .5, f)); }
      puffAnim(puffB, u, 1.6);
      const md = ease(pr(t, P.met - .2, P.met + .9)); dashB.forEach((d) => { const k = d.userData.k, f = (k + .5) / 16; d.visible = u > 0 && f < md; d.position.set(mix(1.6, 6.5, f), .08, mix(0, -3.2, f)); d.rotation.y = .58; });
    }
    if (C.visible) {
      const rise = (n, a) => { const g = cG[n]; if (!g) return; const u = t - a; g.position.y = a > 1e8 ? 0 : (u < 0 ? -.25 : .7 * land(u) + mix(-.25, .25, cl(u / .3))); };
      rise('Peru', P.pe); rise('Bolivia', P.bo); rise('Argentina', P.ar); if (cG.Chile) cG.Chile.position.y = .05 * Math.sin(t * 2);
      if (cG.Ecuador) { const u = t - P.ec; cG.Ecuador.position.y = u > 0 ? .9 * land(u) + .3 : -.25; }
      minesC.forEach((m) => { const k = m.userData.k, a = P.mc + k * P.mcd, u = t - a, [x, z] = m.userData.p; m.visible = u > 0; m.position.set(x, .45 + mix(6, 0, cl(u / .25) ** 2) + .4 * land(u - .25), z); m.rotation.y = k; });
      ecM.forEach((m) => { const k = m.userData.k, u = t - P.ec - .3 - k * .1, [x, z] = m.userData.p; m.visible = u > 0; m.position.set(x, .3 + mix(6, 0, cl(u / .25) ** 2), z); });
      qC.visible = t > P.ec + .9; qC.scale.setScalar(Math.max(.01, damp(t - P.ec - .9, 10, 4))); qC.position.y = 5 + .3 * Math.sin(t * 3); qC.lookAt(cam.position);
    }
    if (D.visible) {
      for (let i = 0; i < NF; i++) { const r = Math.floor(i / COLS), c = i % COLS, x = (c - (COLS - 1) / 2) * SP, z = -r * SP, u = t - (P.f0 + (P.f1 - P.f0) * i / NF), s = Math.max(.001, damp(u, 12, 5));
        setI(instB, i, x, .04, z, s); setI(instF, i, x, .1, z, s); setI(instP, i, x + .45, .45 * s, z - .45, s); setI(instM, i, x + .64, .78 * s, z - .45, s, .15 * Math.sin(t * 6 + i)); }
      [instB, instF, instP, instM].forEach((m) => { m.instanceMatrix.needsUpdate = true; });
    }
    if (E.visible) {
      pAnim(pE, t, { sweep: t < P.ott ? 1 : 0, cheer: t > P.ott && t < P.ant ? 1 : 0, up: t > P.ott && t < P.ant ? .7 : 0, wow: t > P.ant ? 1 : 0, look: t > P.ant ? .5 : 0, tilt: t > P.ant ? -.2 : 0 });
      minesE.forEach((m) => { const k = m.userData.k, a = P.sac + k * .16, u = t - a, [x, z] = m.userData.p, f = ease(cl(u / .5)); m.visible = u < .5; m.position.set(mix(x, 2.3, f), u < 0 ? .02 : 2.6 * Math.sin(Math.PI * f) + mix(0, 1.2, f), mix(z, -.4, f)); m.rotation.x = u > 0 ? u * 10 : 0; });
      cont.scale.y = 1 + .08 * land(t - P.sac - 1.9); const ou = t - P.ott; stE.visible = ou > 0 && t < P.ant; const su = cl(ou / .22); stE.position.set(.3, mix(8, 2.7, su * su) + .15 * land(ou - .22), .3); stE.scale.setScalar(Math.max(.01, mix(1.5, 1, su))); stE.lookAt(cam.position);
      const au = t - P.ant; bigE.visible = au > 0; bigE.position.set(.6, mix(12, 0, cl(au / .3) ** 2) + .5 * land(au - .3), 1.0); bigE.rotation.y = .3 + au * .2;
      const xu = t - P.noe; xE.visible = xu > 0; xE.position.set(.6, 2.6, 2.4); xE.scale.setScalar(Math.max(.01, damp(xu, 11, 5))); xE.rotation.y = 0; xE.lookAt(cam.position);
    }
    if (F.visible) {
      const pu = pr(t, P.pers - .3, P.pers + 2.2), xp = mix(-5.5, 5.5, pu); const dx = Math.abs(xp + .8); pF.position.set(xp, 0, .1); pAnim(pF, t, { base: dx < .9 ? .3 : 0, jump: pu > 0 && pu < 1 ? 1 : 0, wow: dx < .9 ? 1 : 0, look: dx < 1.3 ? .8 : 0 }); pF.visible = t < P.cami - .3;
      const tu = pr(t, P.cami - 1.3, P.cami + .2), xt = mix(-11, -.8, ease(tu)); trF.visible = t > P.cami - 1.4; trF.position.set(xt, 0, 0);
      const onP = dx < .9 && pF.visible ? .14 : 0, onT = t > P.cami - .05 ? 1 : 0; const kg = onT ? 1.25 + .05 * Math.sin(t * 30) : onP; gaugeN.rotation.z = mix(1.95, -.55, cl(kg * .8)) * 1 - 0;
      gaugeN.rotation.z = 1.75 - kg * 2.2; lampF.material.emissiveIntensity = onT ? (Math.sin(t * 16) > 0 ? 2.5 : .3) : 0; ringF.material.opacity = onT ? .3 + .3 * Math.sin(t * 16) : 0;
      puffF.position.x = -.8; puffAnim(puffF, t - P.cami - .15, 1.0); mF.position.y = -.08 - (onT ? .06 : 0);
    }
  } };
}
