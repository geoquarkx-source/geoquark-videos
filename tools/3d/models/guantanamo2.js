// Guantánamo PARTE 2 (reel 24/12/2026): EE.UU. manda cientos de marines a la base que le alquila a Cuba. Seis decorados (x = 0/500/1000/1500/2000/2500), se elige por la x de la cámara.
//  BAHÍA (0): base con cerca, hangares, torre y bandera; lancha de desembarco con marines que baja la rampa; TOCORORO (Cuba) con binoculares; cheque de ALQUILER que cae
//  RECAP (500): escritorio con cajón lleno de cheques, el águila tira otro, el tocororo cruza los brazos; sello NO SE COBRA
//  EJERCICIOS (1000): helicóptero con soga sobre una balsa (rescate) · lancha patrullera que encierra a una lancha rápida (intercepción) · camilla con cruz roja hacia un helicóptero (evacuación)
//  LLEGADA (1500): pista con avión de transporte que aterriza, filas de marines que brotan, buque anfibio y un dron naval; calendario 1 MES
//  POSTURAS (2000): Pentágono de 5 lados con el águila y sello RUTINA | loma cubana con tocororo, avión espía y dron que dan vueltas, cartel SIN PRESIÓN
//  GIRO (2500): Cuba y Florida en relieve (Natural Earth 1:10m), la base resaltada y ~3.000 puntitos-soldado; Capitolio con bolsa de plata, cadena y candado + calendario ENERO
// Reusables nuevos: tocororo() (+ tAnim) personaje de Cuba, eagle2() águila de EE.UU. con gorra militar, marine(), lcu() lancha de desembarco, heli(), pentagon(), capitol().
import { GEO } from './_cuba.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const rnd = (seed) => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.1); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-295, -125, 590, 250); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 140px ${FF}`; x.fillText(l1, 0, l2 ? 30 : 52, 560); if (l2) { x.font = `400 64px ${FF}`; x.fillText(l2, 0, 100, 540); } });
  scene.add(new T.HemisphereLight(0xfffaf0, 0xa89a72, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 150; } scene.add(sun, sun.target);
  // paleta "camuflaje y radar": oliva, arena, verde selva, gris naval, rojo alerta, cian radar, crema
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), oli = toon(0x5f6b34), oli2 = toon(0x434c24), sand = toon(0xd8bd85), sand2 = toon(0xc29e5e), jung = toon(0x3f8a4a), jung2 = toon(0x2d6b3a), navy = toon(0x7d8a98), navy2 = toon(0x5a6573), red = toon(0xe0303f), cyan = toon(0x39d0e0, { emissive: 0x39d0e0, emissiveIntensity: .35 }), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), gold = toon(0xf2b134), blu = toon(0x23336f), dark = toon(0x2a2f36), skin = toon(0xf0c6a0), paper = toon(0xfffaf0), grass = toon(0x7fae4e), rock = toon(0x8d8f88);
  const FL = {
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    CU: ctex(300, 150, (x, w, h) => { for (let i = 0; i < 5; i++) { x.fillStyle = i % 2 ? '#fff' : '#1c3f95'; x.fillRect(0, i * 30, w, 30); } x.fillStyle = '#d02a3c'; x.beginPath(); x.moveTo(0, 0); x.lineTo(130, 75); x.lineTo(0, 150); x.fill(); star(x, 43, 76, 28, '#fff'); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.0, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.45, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffd21f'; x.fillText('?', 128, 228); });
  const SEA = (par, w = 300, d = 200, c = 0x2a8fa6) => { const s = mesh(new T.PlaneGeometry(w, d), lam(c), 0, 0, -20, par, false); s.rotation.x = -Math.PI / 2; s.receiveShadow = true; const fo = []; for (let i = 0; i < 40; i++) { const f = box(1.4, .02, .1, basic({ color: 0xd8f6ff }), -34 + (i * 7.3) % 68, .03, -2 + (i * 3.7) % 24, par); f.castShadow = false; fo.push(f); } return fo; };
  const palm = (par, x, z, s = 1, k = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); for (let i = 0; i < 6; i++) { const seg = cyl(.13 - i * .01, .15 - i * .01, .55, wood, Math.sin(i * .35) * .25 * (k % 2 ? 1 : -1), .28 + i * .5, 0, g, 8); } const top = grp(Math.sin(6 * .35) * .25 * (k % 2 ? 1 : -1), 3.1, 0, g); for (let i = 0; i < 7; i++) { const l = sph(.9, [jung, jung2][i % 2], 0, 0, 0, top, 8); l.scale.set(1.2, .12, .35); l.position.set(Math.cos(i * .9) * .8, -.2, Math.sin(i * .9) * .8); l.rotation.y = -i * .9; l.rotation.z = -.35; } return g; };
  // ---- TOCORORO (ave nacional de Cuba: cabeza azul, pecho blanco, vientre rojo); mira a +z
  function tocororo(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0x2d5fb8), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const chest = sph(.46, white, 0, 1.25, .25, b, 18); chest.scale.set(.95, .7, .65); const bel = sph(.42, toon(0xd8232f), 0, .82, .22, b, 18); bel.scale.set(.95, .7, .7);
    const h = grp(0, 2.0, .05, b); sph(.44, toon(0x264f9e), 0, 0, 0, h, 20); const cap = sph(.36, toon(0x6b4aa8), 0, .16, -.06, h, 16); cap.scale.set(1, .55, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.1, .34, 10), toon(0xd8232f), 0, -.08, .5, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); u.brows.push(box(.2, .045, .045, ink, q * .19, .26, .4, h)); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x1f8a6a), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); for (let k = 0; k < 3; k++) box(.05, .06, .3, white, q * .1, -.2 - k * .2, .25, w); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); u.legs.push(l); }
    const tl = grp(0, .8, -.45, b); for (const q of [-1, 0, 1]) { const f = box(.18, .06, 1.1, toon(0x1f6f8a), q * .14, 0, -.5, tl); f.rotation.y = q * .15; } tl.rotation.x = .9;
    const bino = grp(0, 2.0, .62, b); for (const q of [-1, 1]) { const c = cyl(.09, .11, .3, dark, q * .14, 0, 0, bino, 12); c.rotation.x = Math.PI / 2; } bino.visible = false; u.bino = bino;
    u.b = b; g.userData = u; return g;
  }
  const tAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); }); u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .3 * hop(t, 7) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2);
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.bino ? 2.0 : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : o.cross ? 1.0 : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.cross ? -1.3 : o.bino ? -1.2 : 0; });
    u.bino.visible = !!o.bino; const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .26 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.45 : .12); });
    u.h.rotation.y = (o.look || 0) + (o.shake ? .5 * Math.sin(t * 12) : .1 * Math.sin(t * 1.7)); u.h.rotation.x = (o.lookUp || 0) * -.6; };
  // ---- ÁGUILA (EE.UU.) con gorra militar verde; mira a +z
  function eagle2(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}, feath = toon(0x5a3a26), beak = toon(0xffb21f);
    const bd = sph(.55, feath, 0, .95, 0, g, 20); bd.scale.set(1, 1.2, .9); const be = sph(.4, toon(0x7a5338), 0, .85, .2, g, 14); be.scale.set(1, 1.2, .6);
    for (const q of [-1, 1]) cyl(.07, .07, .4, beak, q * .22, .2, .05, g, 8);
    const h = grp(0, 1.75, .05, g); sph(.42, white, 0, 0, 0, h, 20).scale.set(1, .95, .95); const bk = mesh(new T.ConeGeometry(.15, .42, 12), beak, 0, -.08, .45, h); bk.rotation.x = Math.PI / 2 + .35;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .08, .34, h); sph(.08, toon(0xfff2c0), 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); const br = box(.2, .05, .05, ink, q * .17, .2, .36, h); br.rotation.z = -q * .35; }
    const cap = grp(0, .26, 0, h); mesh(new T.SphereGeometry(.43, 20, 10, 0, 6.2832, 0, 1.4), oli, 0, 0, 0, cap); const vz = cyl(.32, .32, .05, oli2, 0, .03, .32, cap, 18); vz.scale.set(1, 1, .7); box(.16, .16, .03, gold, 0, .22, .38, cap);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .55, 1.3, 0, g); const w = sph(.5, feath, 0, -.35, 0, a, 14); w.scale.set(.32, 1, .7); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.25, 2.5, o.up || 0) + .3 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * 1.0; }); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.6); u.h.rotation.z = .06 * Math.sin(t * 2.4); g.position.y = (o.jump || 0) * .3 * hop(t, 8); };
  // ---- MARINE de juguete (verde oliva, casco); mira a +z, ~1 de alto
  const marine = (par, x, y, z, s = 1) => { const g = grp(x, y, z, par); g.scale.setScalar(s); mesh(new T.CapsuleGeometry(.18, .34, 4, 10), oli, 0, .45, 0, g); sph(.15, skin, 0, .86, 0, g, 12); const hm = sph(.18, oli2, 0, .92, 0, g, 12); hm.scale.set(1, .6, 1); for (const q of [-1, 1]) cyl(.06, .05, .3, oli2, q * .09, .1, 0, g, 6); box(.26, .3, .14, sand2, 0, .5, -.2, g); return g; };
  // ---- LANCHA DE DESEMBARCO: casco gris chato con rampa adelante (+z local), ~6 de largo
  function lcu(par) { const g = grp(0, 0, 0, par); box(2.6, .7, 5.6, navy, 0, .15, 0, g); box(2.7, .12, 5.7, navy2, 0, .52, 0, g); for (const q of [-1, 1]) box(.22, .9, 5.6, navy, q * 1.3, .9, 0, g); box(1.3, 1.1, 1.0, navy2, .55, 1.2, -2.3, g); box(1.0, .35, .9, glass, .55, 1.6, -2.25, g); cyl(.04, .04, 1.2, white, .55, 2.3, -2.4, g, 6); flagOn(g, 'US', -.6, .9, -2.6, .45);
    const ramp = grp(0, .5, 2.8, g); box(2.6, 1.3, .16, navy2, 0, .65, 0, ramp); const mar = []; for (let i = 0; i < 8; i++) mar.push(marine(g, -.6 + (i % 2) * 1.2 - .0, .58, 1.6 - Math.floor(i / 2) * 1.0, .9)); g.userData = { ramp, mar }; return g; }
  // ---- HELICÓPTERO oliva; mira a +x
  function heli(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const b = mesh(new T.CapsuleGeometry(.75, 1.6, 6, 14), oli, 0, 0, 0, g); b.rotation.z = Math.PI / 2; const gl = sph(.6, glass, 1.05, .15, 0, g, 12); gl.scale.set(.8, .7, .9); const tb = cyl(.12, .25, 3.2, oli2, -2.3, .25, 0, g, 8); tb.rotation.z = Math.PI / 2 + .08; box(.15, .9, .6, oli2, -3.8, .6, 0, g);
    const rot = grp(0, .95, 0, g); cyl(.08, .08, .3, dark, 0, -.1, 0, rot, 8); for (let i = 0; i < 4; i++) { const bl = box(5.2, .05, .28, dark, 0, 0, 0, rot); bl.rotation.y = i * Math.PI / 4 * 2; bl.position.set(0, 0, 0); } const tr = grp(-3.8, .6, .35, g); for (let i = 0; i < 2; i++) box(.06, 1.2, .14, dark, 0, 0, 0, tr).rotation.x = i * Math.PI / 2;
    for (const q of [-1, 1]) box(2.4, .07, .07, dark, 0, -.95, q * .55, g); g.userData = { rot, tr }; return g; }
  const spinH = (h, t) => { h.userData.rot.rotation.y = t * 22; h.userData.tr.rotation.z = t * 30; };
  const SK = [skT('#79b8d8', '#bfe2ee', '#fff1d6'), skT('#e9dcc4', '#f4ecdc', '#fffaf2'), skT('#6fb0d6', '#b7dceb', '#f2f7f2'), skT('#86b6d4', '#c8e0ea', '#fbefd9'), skT('#8fb0c4', '#cfdfe6', '#f6f1e6'), skT('#0f2a3a', '#1d4a5c', '#2f6b78')];

  // ================= A. BAHÍA (x=0)
  const A = grp(0, 0, 0, scene); let lcA, tocA, chkA, qA; {
    SEA(A); const gr = box(80, 1, 30, sand, 0, 0, -19, A); const gr2 = box(80, 1.1, 24, grass, 0, .05, -26, A); gr.castShadow = gr2.castShadow = false;
    for (let i = 0; i < 9; i++) { const h = 5 + (i * 37 % 5), m = mesh(new T.ConeGeometry(h * 1.4, h, 7), [jung, jung2][i % 2], -36 + i * 9, h / 2, -40 - (i % 3) * 5, A, false); m.rotation.y = i; }
    for (let i = 0; i < 30; i++) { cyl(.05, .05, 1.4, steel(), -14 + i, 1.2, -5, A, 6); } for (const y of [1.2, 1.6, 1.85]) { const w = box(30, .03, .03, dark, 1, y, -5, A); w.castShadow = false; }
    for (const x of [-9, -5.5]) { const hg = mesh(new T.CylinderGeometry(1.6, 1.6, 4, 16, 1, false, 0, Math.PI), toon(0xc9ccc4), x, .5, -9, A); hg.rotation.z = Math.PI / 2; hg.rotation.y = Math.PI / 2; }
    for (const [x, z, c] of [[-1.5, -8, 0xf4efe2], [0.8, -9.5, 0xe9e2cf], [-3, -11, 0xf4efe2]]) { box(2.2, 1.2, 1.6, toon(c), x, 1.1, z, A); box(2.3, .12, 1.7, toon(0x8a4a3a), x, 1.75, z, A); for (const q of [-.6, 0, .6]) box(.3, .3, .05, glass, x + q, 1.2, z + .81, A); }
    const tw = grp(4, .5, -9, A); for (const q of [-1, 1]) for (const r of [-1, 1]) cyl(.06, .06, 3.2, dark, q * .45, 1.6, r * .45, tw, 6); box(1.4, .9, 1.4, white, 0, 3.6, 0, tw); box(1.5, .1, 1.5, red, 0, 4.1, 0, tw);
    flagOn(A, 'US', 2.2, .5, -6.5, 1.1);
    const sg = grp(-6, .5, -6.2, A); for (const q of [-1, 1]) cyl(.06, .06, 1.6, white, q * 2, .8, 0, sg, 6); plane(4.6, 1.0, word(920, 200, 'BASE NAVAL GUANTÁNAMO', '#23336f', '#ffffff', 96), 0, 1.6, .05, sg);
    for (const [x, z, s, k] of [[9, -4.5, 1.1, 0], [11.5, -6.5, 1.3, 1], [13, -3.5, .9, 0], [16, -7, 1.2, 1], [-15, -6, 1.1, 1], [-17, -4.2, .9, 0]]) palm(A, x, z, s, k);
    const rk = mesh(new T.DodecahedronGeometry(1.0, 0), rock, 3.4, .3, 3.2, A); rk.scale.set(1.3, .9, 1.1);
    tocA = tocororo(A, .85); tocA.position.set(3.4, 1.0, 3.2); tocA.rotation.y = .75; flagOn(A, 'CU', 10.2, .5, -4.6, .9);
    lcA = lcu(A); lcA.position.set(-1, .1, 7); lcA.rotation.y = Math.PI;
    chkA = plane(5.2, 2.4, ctex(780, 360, (x, w, h) => { x.fillStyle = '#f3ffe9'; x.fillRect(0, 0, w, h); x.strokeStyle = '#2e7d5b'; x.lineWidth = 12; x.strokeRect(10, 10, w - 20, h - 20); x.fillStyle = '#2e7d5b'; x.font = `400 64px ${FF}`; x.textAlign = 'left'; x.fillText('ALQUILER', 40, 90); x.textAlign = 'right'; x.font = `400 120px ${FF}`; x.fillStyle = '#15202e'; x.fillText('US$ 4.085', w - 40, 230); x.font = `400 54px ${FF}`; x.fillStyle = '#2e7d5b'; x.fillText('POR AÑO', w - 40, 310); for (let i = 0; i < 14; i++) { x.beginPath(); x.arc(14, 20 + i * 25, 6, 0, 7); x.fillStyle = '#fff'; x.fill(); } }), 0, 0, 0, A, { transparent: true });
    qA = plane(2.2, 2.2, qT, 0, 0, 0, A, { transparent: true });
    anchor('lc', lcA, 0, 2.2, 0); anchor('base', A, -3, 3.0, -9); anchor('toc', tocA, 0, 2.8, 0); }
  function steel() { return navy; }

  // ================= B. RECAP (x=500): escritorio con cajón lleno de cheques
  const B = grp(500, 0, 0, scene); let drB, flyB = [], eB, tB, stB, pileB = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0xe9dcc4), 0, 0, -10, B); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const wl = mesh(new T.PlaneGeometry(120, 40), lam(0xd8c7a6), 0, 20, -12, B, false);
    box(7, .3, 3.4, wood, 0, 2.6, -1, B); for (const q of [-1, 1]) box(1.6, 2.5, 3.2, wood2, q * 2.6, 1.25, -1, B);
    drB = grp(0, 1.9, -1, B); box(3.4, .9, 3.0, wood, 0, 0, .0, drB); box(3.0, .7, 2.6, toon(0x4a2c18), 0, .12, 0, drB); box(3.5, 1.0, .14, wood2, 0, 0, 1.55, drB); sph(.14, gold, 0, 0, 1.68, drB, 10);
    const chM = toon(0xe9ffe0); for (let i = 0; i < 26; i++) { const c = box(1.0, .03, .5, chM, -1.0 + (i % 3) * 1.0 + .1 * Math.sin(i), .3 + Math.floor(i / 3) * .035, -.8 + (i * .37 % 1.6), drB); c.rotation.y = i * .7; pileB.push(c); }
    for (let i = 0; i < 4; i++) { const c = box(1.1, .03, .55, chM, 0, 0, 0, B); flyB.push(c); }
    eB = eagle2(B, 1.0); eB.position.set(-2.5, 0, 2.6); eB.rotation.y = .7;
    tB = tocororo(B, .95); tB.position.set(2.5, 0, 2.6); tB.rotation.y = -.7;
    flagOn(B, 'US', -7, 0, -2.4, 1); flagOn(B, 'CU', 7, 0, -2.4, 1);
    stB = plane(4.2, 2.0, stampT('NO SE COBRA', 'DESDE 1959'), 0, 0, 0, B, { transparent: true });
    anchor('drawer', drB, 0, .8, 0); anchor('eB', eB, 0, 2.6, 0); anchor('tB', tB, 0, 2.8, 0); }

  // ================= C. EJERCICIOS (x=1000): rescate · intercepción · evacuación
  const C = grp(1000, 0, 0, scene); let hC, ropeC, soldC, raftC, patC, spdC, strC, hC2, medC = []; {
    SEA(C, 300, 200, 0x2f97ad); for (let i = 0; i < 5; i++) { const h = 4 + i % 3, m = mesh(new T.ConeGeometry(h * 1.6, h, 7), jung2, -30 + i * 15, h / 2 - .5, -45, C, false); }
    raftC = grp(-9, .1, 0, C); const rr = mesh(new T.TorusGeometry(.8, .28, 10, 20), toon(0xff7a1f), 0, 0, 0, raftC); rr.rotation.x = Math.PI / 2;
    soldC = marine(C, -9, .1, 0, .9); hC = heli(C, .9); hC.position.set(-9, 6.5, 0); ropeC = cyl(.03, .03, 1, toon(0xffd21f), -9, 3, 0, C, 6);
    patC = grp(0, .2, 0, C); { box(3.6, .7, 1.2, navy, 0, 0, 0, patC); const bw = mesh(new T.ConeGeometry(.6, 1.2, 4), navy, 2.3, 0, 0, patC); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; box(1.2, .8, .9, navy2, -.4, .7, 0, patC); box(.9, .3, .95, glass, -.3, .85, 0, patC); patC.userData.lt = sph(.16, basic({ color: 0x3aa0ff }), -.4, 1.25, 0, patC, 8); flagOn(patC, 'US', -1.6, .3, 0, .4); }
    spdC = grp(0, .15, 0, C); { box(1.8, .4, .7, white, 0, 0, 0, spdC); const bw = mesh(new T.ConeGeometry(.35, .7, 4), white, 1.2, 0, 0, spdC); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; box(.5, .5, .5, dark, -.5, .4, 0, spdC); for (let i = 0; i < 4; i++) box(.4, .3, .3, toon(0x8a5a33), .2 + (i % 2) * .4, .35, -.15 + Math.floor(i / 2) * .3, spdC); }
    const deck = box(7, 1.2, 4.6, navy, 10, .3, 0, C); box(7.1, .1, 4.7, toon(0x4f5a66), 10, .92, 0, C); { const pad = mesh(new T.CircleGeometry(1.4, 24), basic({ color: 0xffd21f }), 12, .98, 0, C, false); pad.rotation.x = -Math.PI / 2; }
    hC2 = heli(C, .7); hC2.position.set(12, 1.75, 0);
    strC = grp(8, 1.0, 0, C); box(1.8, .14, .6, white, 0, .5, 0, strC); plane(.5, .5, ctex(128, 128, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 128); x.fillStyle = '#e0303f'; x.fillRect(48, 14, 32, 100); x.fillRect(14, 48, 100, 32); }), 0, .58, 0, strC).rotation.x = -Math.PI / 2;
    const pat = marine(strC, 0, .58, 0, .7); pat.rotation.x = -Math.PI / 2; pat.position.set(-.1, .66, 0); pat.rotation.z = Math.PI / 2;
    for (const q of [-1, 1]) { const m = marine(strC, q * 1.1, 0, 0, .9); m.rotation.y = q > 0 ? Math.PI / 2 : Math.PI / 2; medC.push(m); }
    anchor('heli', hC, 0, 1.3, 0); anchor('pat', patC, 0, 1.6, 0); anchor('str', strC, 0, 1.4, 0); }

  // ================= D. LLEGADA (x=1500): pista, avión de transporte que aterriza, filas de marines, buque anfibio y dron naval; calendario 1 MES
  const Dd = grp(1500, 0, 0, scene); let plD, marD, shipD, droneD, calD; {
    const fl = box(120, 1, 20, sand, 0, -.5, -10, Dd); fl.castShadow = false; const sea = mesh(new T.PlaneGeometry(200, 60), lam(0x2a8fa6), 0, -.1, 30, Dd, false); sea.rotation.x = -Math.PI / 2;
    const rw = box(60, .05, 3.2, dark, 0, .02, -3, Dd); rw.castShadow = false; for (let i = 0; i < 20; i++) box(1.4, .02, .18, basic({ color: 0xffffff }), -28 + i * 3, .06, -3, Dd).castShadow = false;
    for (let i = 0; i < 8; i++) { const h = 4 + i % 3, m = mesh(new T.ConeGeometry(h * 1.5, h, 7), jung, -32 + i * 9, h / 2, -36, Dd, false); }
    plD = grp(0, 0, 0, Dd); { const fu = mesh(new T.CapsuleGeometry(.75, 5, 6, 14), toon(0x8d9a8a), 0, 0, 0, plD); fu.rotation.z = Math.PI / 2; const nose = sph(.72, toon(0x8d9a8a), 2.9, -.05, 0, plD, 14); nose.scale.set(.9, .85, 1); box(1.6, .16, 9, toon(0x7d8a7a), .2, .6, 0, plD); for (const z of [-3, -1.6, 1.6, 3]) { const e = cyl(.22, .22, .8, dark, .7, .3, z, plD, 10); e.rotation.z = Math.PI / 2; } box(.9, 1.6, .14, toon(0x7d8a7a), -2.9, 1.1, 0, plD); box(.9, .12, 3.2, toon(0x7d8a7a), -2.9, 1.8, 0, plD); for (const z of [-.5, .5]) cyl(.18, .18, .2, dark, 0, -.85, z, plD, 10).rotation.x = Math.PI / 2; }
    plD.scale.setScalar(1.2);
    const geo = new T.CapsuleGeometry(.14, .26, 3, 8), mm = new T.InstancedMesh(geo, oli, 200); const dm = new T.Object3D(); mm.castShadow = true; Dd.add(mm); marD = { mm, dm };
    shipD = grp(4, .1, 12, Dd); { box(12, 1.6, 3.4, navy, 0, .4, 0, shipD); box(12.2, .1, 3.5, toon(0x4f5a66), 0, 1.25, 0, shipD); box(2.4, 2.2, 2.2, navy2, 3.5, 2.4, .3, shipD); cyl(.05, .05, 2, white, 3.5, 4.3, .3, shipD, 6); box(.5, .3, .3, cyan, 3.5, 5.2, .3, shipD); flagOn(shipD, 'US', -5.8, 1.2, 0, .6); }
    droneD = grp(-6, .1, 9, Dd); { box(2.6, .4, .5, dark, 0, .1, 0, droneD); for (const q of [-1, 1]) box(1.8, .2, .2, dark, -.2, -.05, q * .6, droneD); cyl(.03, .03, 1.2, white, -.3, .9, 0, droneD, 6); droneD.userData.lt = sph(.12, cyan, -.3, 1.55, 0, droneD, 8); box(.6, .3, .4, toon(0x9aa3ab), .4, .45, 0, droneD); }
    calD = grp(-8, 0, -6, Dd); box(2.6, 3.0, .2, white, 0, 2.0, 0, calD); for (const q of [-1, 1]) cyl(.06, .06, 1.2, steel(), q * .9, .5, 0, calD, 6); plane(2.4, .7, word(500, 150, 'ENTRENAMIENTO', '#e0303f', '#ffffff', 90), 0, 3.1, .11, calD); plane(2.4, 2.0, word(500, 420, ['1', 'MES'], '#ffffff', '#15202e', 170), 0, 1.7, .11, calD);
    flagOn(Dd, 'US', 8, 0, -7, 1.2);
    anchor('plane', plD, 0, 1.4, 0); anchor('ship', shipD, 0, 3.0, 0); anchor('drone', droneD, 0, 1.4, 0); anchor('cal', calD, 0, 3.6, 0); anchor('rows', Dd, 3, 1.4, -6.5); }

  // ================= E. POSTURAS (x=2000): Pentágono con el águila y sello RUTINA | loma cubana con tocororo, avión espía y dron, cartel SIN PRESIÓN
  const E = grp(2000, 0, 0, scene); let eE, stE, tE, spyE, uavE, plE; {
    const fl = mesh(new T.PlaneGeometry(40, 120), lam(0xcfd6c4), -14, 0, -20, E); fl.rotation.x = -Math.PI / 2; const ws = mesh(new T.PlaneGeometry(10, 120), lam(0x2a8fa6), 1, .01, -20, E); ws.rotation.x = -Math.PI / 2; const fl2 = mesh(new T.PlaneGeometry(40, 120), lam(0x7fae4e), 26, 0, -20, E); fl2.rotation.x = -Math.PI / 2;
    const pg = grp(-8, 0, -2, E); { const o = cyl(4.2, 4.2, 1.6, toon(0xd9d2c0), 0, .8, 0, pg, 5); const t2 = cyl(4.25, 4.25, .12, toon(0x9a958a), 0, 1.66, 0, pg, 5); const i2 = cyl(1.8, 1.8, .1, grass, 0, 1.74, 0, pg, 5); for (const r of [3.1, 2.4]) { const ring = mesh(new T.TorusGeometry(r, .05, 4, 5), toon(0x8a857a), 0, 1.74, 0, pg); ring.rotation.x = Math.PI / 2; ring.rotation.z = Math.PI / 10; } plane(4.0, .8, word(800, 160, 'PENTÁGONO', '#23336f', '#ffffff', 110), 0, -9, -3.8, pg); }
    eE = eagle2(E, 1.1); eE.position.set(-8, 1.72, 0); eE.rotation.y = .3; flagOn(E, 'US', -12.5, 0, 1.5, 1.1);
    stE = plane(4.0, 1.9, stampT('RUTINA', 'DICE EL PENTÁGONO', '#2e7d5b'), 0, 0, 0, E, { transparent: true });
    const hill = mesh(new T.SphereGeometry(6, 20, 12, 0, 6.29, 0, Math.PI / 2), grass, 10, -1.6, -3, E); hill.scale.set(1.3, .5, 1); for (const [x, z, s, k] of [[6, -4, 1, 0], [14, -5, 1.2, 1], [15.5, -1.5, .9, 0]]) palm(E, x, z, s, k);
    tE = tocororo(E, 1.0); tE.position.set(9.5, 1.3, 0); tE.rotation.y = -.5; flagOn(E, 'CU', 12.2, .9, -.8, 1.1);
    spyE = grp(0, 0, 0, E); { const f = mesh(new T.CapsuleGeometry(.4, 3.4, 6, 12), toon(0xdfe4e8), 0, 0, 0, spyE); f.rotation.z = Math.PI / 2; box(1.0, .1, 5.4, toon(0xcfd5da), .1, 0, 0, spyE); box(.5, .9, .1, toon(0xcfd5da), -1.9, .5, 0, spyE); box(.5, .08, 2, toon(0xcfd5da), -1.9, .2, 0, spyE); for (const z of [-1.8, -1, 1, 1.8]) { const e = cyl(.14, .14, .6, dark, .3, -.25, z, spyE, 8); e.rotation.z = Math.PI / 2; } const ch = mesh(new T.CapsuleGeometry(.22, .8, 4, 8), dark, .9, -.2, 0, spyE); ch.rotation.z = Math.PI / 2; }
    uavE = grp(0, 0, 0, E); { const f = mesh(new T.CapsuleGeometry(.25, 1.8, 6, 12), toon(0xb8c0c8), 0, 0, 0, uavE); f.rotation.z = Math.PI / 2; sph(.32, toon(0xb8c0c8), .9, .1, 0, uavE, 12); box(.4, .06, 5.6, toon(0xb8c0c8), 0, .1, 0, uavE); for (const q of [-1, 1]) { const v = box(.4, .5, .06, toon(0xb8c0c8), -1.1, .25, q * .2, uavE); v.rotation.x = q * .5; } }
    plE = grp(0, 0, 0, tE); cyl(.04, .04, 1.7, wood, 0, .85, 0, plE, 8); box(1.7, 1.0, .08, white, 0, 1.9, 0, plE); plane(1.6, .9, word(480, 270, ['¿NEGOCIAR?', 'SIN PRESIÓN'], '#1c3f95', '#ffffff', 96), 0, 1.9, .05, plE); plE.position.set(.75, .3, .35); plE.scale.setScalar(.85);
    anchor('pent', E, -8, 4.0, -2); anchor('eE', eE, 0, 2.6, 0); anchor('tE', tE, 0, 2.8, 0); anchor('spy', spyE, 0, .6, 0); }

  // ================= F. GIRO (x=2500): Cuba y Florida en relieve, base resaltada, ~3.000 puntitos; Capitolio con bolsa, cadena, candado y calendario ENERO
  const F = grp(2500, 0, 0, scene); let dotsF, capF, bagF, lockF, chF = [], calF, baseF; const lon0 = -78.5, lat0 = 22.8, X = (lo) => (lo - lon0) * 2.2, Z = (la) => -(la - lat0) * 2.2; {
    const sea = mesh(new T.PlaneGeometry(300, 300), lam(0x1d6f8a), 0, 0, 0, F, false); sea.rotation.x = -Math.PI / 2;
    const slabG = (rings, h, mat, y0 = 0) => { for (const r of rings) { if (r.length < 6) continue; const sh = new T.Shape(r.map(([a, b]) => new T.Vector2(X(a), -Z(b)))); const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); const m = mesh(g, mat, 0, y0, 0, F); m.castShadow = false; } };
    slabG(GEO.Cuba, .5, toon(0x7fae4e)); slabG(GEO['United States of America'], .5, toon(0xd8bd85)); slabG(GEO['Haiti'], .4, toon(0xb9c48a)); slabG(GEO['Dominican Rep.'], .4, toon(0xb9c48a)); slabG(GEO['Jamaica'], .4, toon(0xb9c48a)); slabG(GEO['Bahamas'], .3, toon(0xe6d7a8));
    baseF = grp(0, 0, 0, F); slabG.call(null, GEO['USNB Guantanamo Bay'], .62, toon(0x3c7fd6, { emissive: 0x3c7fd6, emissiveIntensity: .4 }));
    plane(4.4, 1.0, word(880, 200, 'CUBA', null, '#ffffff', 170), X(-79.5), .7, Z(21.9), F, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(5.2, 1.0, word(1040, 200, 'EE.UU.', null, '#15202e', 170), X(-81.4), .7, Z(27.4), F, { transparent: true }).rotation.x = -Math.PI / 2;
    const bx = X(-75.13), bz = Z(19.92); const geo = new T.BoxGeometry(.016, .05, .016); dotsF = new T.InstancedMesh(geo, basic({ color: 0xffe27a }), 3000); const d = new T.Object3D(); const r = rnd(7); dotsF.userData.p = [];
    for (let i = 0; i < 3000; i++) { const a = r() * 6.283, q = Math.sqrt(r()); const px = bx + Math.cos(a) * q * .42 - .05, pz = bz + Math.sin(a) * q * .3; dotsF.userData.p.push([px, pz, Math.hypot(px - bx, pz - bz)]); d.position.set(px, -1, pz); d.updateMatrix(); dotsF.setMatrixAt(i, d.matrix); } F.add(dotsF); dotsF.userData.d = d;
    const pin = grp(bx, .6, bz, F); cyl(.02, .02, .8, white, 0, .4, 0, pin, 6); sph(.09, red, 0, .85, 0, pin, 10);
    capF = grp(26, 0, 0, F); { const fl = box(18, .3, 14, toon(0xcfd6c4), 0, .15, 0, capF); box(9, 2.0, 3, white, 0, 1.3, -1, capF); box(3.4, 2.6, 3.4, white, 0, 1.6, -1, capF); for (let i = 0; i < 8; i++) cyl(.14, .14, 1.8, cream, -1.4 + i * .4, 1.2, .8, capF, 8); box(3.6, .3, .6, white, 0, 2.2, .8, capF); cyl(1.3, 1.5, .9, white, 0, 3.3, -1, capF, 20); const dm = sph(1.3, white, 0, 3.7, -1, capF, 20); dm.scale.set(1, 1.1, 1); cyl(.12, .12, .9, white, 0, 5.3, -1, capF, 8); plane(4.8, .9, word(960, 180, 'CONGRESO DE EE.UU.', '#23336f', '#ffffff', 100), 0, 5.0, 1.2, capF); }
    bagF = grp(26, .3, 3.2, F); { const bg = sph(1.0, toon(0xc9a46a), 0, 1.0, 0, bagF, 18); bg.scale.set(1, 1.05, 1); cyl(.35, .5, .5, toon(0xb08a50), 0, 2.05, 0, bagF, 12); plane(1.1, 1.1, word(256, 256, 'US$', null, '#2e7d5b', 120), 0, 1.0, 1.0, bagF, { transparent: true }); plane(1.6, .5, word(400, 125, 'FONDOS GUERRA', '#e0303f', '#ffffff', 64), 0, .3, 1.02, bagF); }
    for (const q of [-1, 1]) { const g = grp(26, 1.6, 3.4, F); for (let i = 0; i < 9; i++) { const l = mesh(new T.TorusGeometry(.2, .06, 6, 12), navy2, 0, 0, 0, g); l.position.set(i * .26 - 1.04, 0, 0); l.rotation.x = i % 2 ? Math.PI / 2 : 0; l.scale.set(1.5, 1, 1); } g.rotation.z = q * .5; g.rotation.y = q * .15; chF.push(g); }
    lockF = grp(26, 0, 4.4, F); { box(1.2, 1.0, .5, gold, 0, 0, 0, lockF); const sh = mesh(new T.TorusGeometry(.4, .1, 8, 16, Math.PI), navy2, 0, .5, 0, lockF); plane(1.1, .45, word(400, 160, 'BLOQUEO', '#e0303f', '#ffffff', 100), 0, 0, .26, lockF); }
    calF = grp(31, .3, 1.5, F); box(2.4, 2.8, .2, white, 0, 1.6, 0, calF); plane(2.2, .7, word(500, 150, 'ENERO', '#e0303f', '#ffffff', 110), 0, 2.6, .11, calF); plane(2.2, 1.8, word(500, 420, '2027', '#ffffff', '#15202e', 220), 0, 1.3, .11, calF);
    anchor('baseF', F, bx, .7, bz); anchor('cuba', F, X(-79), .7, Z(21.8)); anchor('cap', capF, 0, 5.8, -1); anchor('bag', bagF, 0, 2.4, 0); anchor('cal', calF, 0, 3.2, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, Dd, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0); sun.intensity = id === 5 ? 1.6 : 2.4;
    if (A.visible) {
      const fin = t > P.q; const u = fin ? 1 : ease(pr(t, -.2, P.ramp)); lcA.position.z = mix(6.5, 1.2, u); lcA.position.y = .1 + .07 * Math.sin(t * 2.4); lcA.rotation.z = .02 * Math.sin(t * 1.9);
      const ru = fin ? 1 : ease(pr(t, P.ramp, P.ramp + .45)); lcA.userData.ramp.rotation.x = ru * 1.45;
      lcA.userData.mar.forEach((m, i) => { const w = fin ? 1 : pr(t, P.ramp + .35 + i * .12, P.ramp + 1.6 + i * .12); const z0 = 1.6 - Math.floor(i / 2) * 1.0; m.position.z = z0 + w * (5.0 + (i % 2) * .6); m.position.y = .58 + (w > 0 && w < 1 ? .15 * hop(t + i, 9) : 0) - (w > .55 ? .45 * pr(w, .55, .7) : 0); m.rotation.x = 0; });
      tAnim(tocA, t, { bino: t < P.ramp + 1.2 || fin, wow: t > P.ramp && t < P.ramp + 1.6 ? 1 : 0, lookUp: 0, look: -1.0, flap: t > P.ramp + .2 && t < P.ramp + 1.0 });
      const cu = t - P.chk; chkA.visible = cu > 0 && !fin; chkA.position.set(-2.5, mix(9, 5.4, cl(cu / .3) ** 2) + .15 * land(cu - .3) + .08 * Math.sin(t * 2), 0); chkA.rotation.set(0, 0, 0); chkA.lookAt(cam.position); chkA.rotateZ(.06 * Math.sin(t * 1.5));
      qA.visible = fin; qA.position.set(-1, 4.8 + .3 * Math.sin(t * 3), -1); qA.lookAt(cam.position); qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4)));
    }
    if (B.visible) { const tu = t - P.rc; flyB.forEach((c, i) => { const q = cl((tu - i * .35) / .8); c.visible = q > 0 && q < 1; c.position.set(mix(-3.0, 0, q), 3.0 + 2.2 * Math.sin(q * 3.14) + 0 * q, mix(1.2, -1, q)); c.rotation.set(q * 6, q * 2, q * 3); }); pileB.forEach((c, i) => { c.visible = i < 18 + Math.floor(8 * pr(tu, 0, 2)); });
      drB.position.z = -1 + 1.6 * ease(pr(t, P.rc - .6, P.rc - .1)); eAnim(eB, t, { up: tu > 0 && tu < 2 ? .5 + .4 * hop(t, 5) : .2, look: .3 }); tAnim(tB, t, { cross: t > P.rc + .4, shake: t > P.stamp, angry: t > P.stamp });
      const su = t - P.stamp; stB.visible = su > 0; stB.position.set(0, mix(8, 2.3, cl(su / .25) ** 2) + .15 * land(su - .25), 3.0); stB.scale.setScalar(Math.max(.01, mix(1.2, .75, cl(su / .25)))); stB.lookAt(cam.position); }
    if (C.visible) { spinH(hC, t); spinH(hC2, t * .3 + (t > P.evac + 1.2 ? t * .7 : 0)); hC.position.y = 6.5 + .15 * Math.sin(t * 2); const lu = ease(pr(t, P.heli + .3, P.heli + 2.6)); soldC.position.y = .1 + lu * 4.6; soldC.rotation.y = t * 1.5 * (lu > 0 ? 1 : 0); ropeC.scale.y = Math.max(.01, 6.2 - (.1 + lu * 4.6) - .9); ropeC.position.y = (6.5 - .9 + .1 + lu * 4.6 + .9) / 2 + .0; raftC.position.y = .1 + .05 * Math.sin(t * 2.4);
      const cu = t - P.chase, ang = cu * 1.1; const sp = cl(1 - (cu - 1.6) / 1.2); spdC.position.set(Math.cos(Math.min(ang, 2.2) * .6) * 3.5 - 1.5, .15 + .04 * Math.sin(t * 6), mix(-1.5, 0, cl(cu)) ); spdC.rotation.y = -.2; patC.position.set(mix(-7, spdC.position.x - 2.6, ease(pr(cu, -.6, 1.4))), .2 + .05 * Math.sin(t * 3), mix(3, 1.3, ease(pr(cu, -.6, 1.4)))); patC.rotation.y = mix(.4, .25, cl(cu)); patC.userData.lt.material.color.set(Math.sin(t * 18) > 0 ? 0x3aa0ff : 0xff3a3a);
      const eu = ease(pr(t, P.evac, P.evac + 1.6)); strC.position.x = mix(7.0, 10.6, eu); medC.forEach((m, i) => { m.position.y = .08 * hop(t + i, 9) * (eu > 0 && eu < 1 ? 1 : 0); }); hC2.position.y = 1.75 + (t > P.evac + 1.8 ? 3 * ease(pr(t, P.evac + 1.8, P.evac + 3.4)) : 0); }
    if (Dd.visible) { const pu = t - P.plane; const k = ease(cl(pu / 2.2)); plD.position.set(mix(-26, 1, k), mix(7, 1.05, ease(cl(pu / 1.9))) , -3); plD.rotation.z = mix(-.12, 0, cl(pu / 1.9)) + (pu > 1.9 && pu < 2.4 ? .02 * Math.sin(pu * 30) : 0);
      const { mm, dm } = marD; for (let i = 0; i < 200; i++) { const r = Math.floor(i / 20), c = i % 20, q = pr(t, P.rows + i * .012, P.rows + i * .012 + .3); dm.position.set(-4 + c * .55, q > 0 ? .3 + .25 * (1 - q) + .04 * hop(t * 1.3 + i, 8) : -2, -6 - r * .55 + 0); dm.scale.setScalar(Math.max(.001, damp(q, 10, 6))); dm.updateMatrix(); mm.setMatrixAt(i, dm.matrix); } mm.instanceMatrix.needsUpdate = true;
      shipD.position.y = .1 + .07 * Math.sin(t * 2); shipD.position.x = mix(14, 4, ease(pr(t, P.ship - 1, P.ship + 1.4))); droneD.position.x = mix(-14, -6, ease(pr(t, P.ship, P.ship + 1.8))); droneD.position.y = .1 + .06 * Math.sin(t * 3); droneD.userData.lt.material.emissiveIntensity = Math.sin(t * 10) > 0 ? 1 : .1;
      calD.visible = t > P.mes; calD.scale.setScalar(Math.max(.01, damp(t - P.mes, 11, 5))); }
    if (E.visible) { const ru = t - P.rut; eAnim(eE, t, { up: ru > -.2 && ru < .6 ? 1 : .2, hold: ru > 0 ? .3 : 0, look: t > P.cu ? .8 : 0 }); stE.visible = ru > 0; stE.position.set(-8, mix(9, 4.9, cl(ru / .25) ** 2) + .15 * land(ru - .25), -1.5); stE.scale.setScalar(Math.max(.01, mix(1.5, 1, cl(ru / .25)))); stE.lookAt(cam.position);
      const sa = (t - P.spy) * .55; spyE.visible = t > P.spy - .4; spyE.position.set(10 + 6.5 * Math.cos(sa), 7.2, -3 + 4.5 * Math.sin(sa)); spyE.rotation.set(0, -sa - Math.PI / 2, .25); uavE.visible = t > P.spy + .4; const ua = -(t - P.spy) * .7 + 2; uavE.position.set(10 + 4.5 * Math.cos(ua), 5.4, -3 + 3.2 * Math.sin(ua)); uavE.rotation.set(0, -ua + Math.PI / 2, -.2);
      const ng = t > P.neg; plE.visible = ng; plE.scale.setScalar(.85 * Math.max(.01, damp(t - P.neg, 11, 5))); plE.rotation.z = .08 * Math.sin(t * 5); tAnim(tE, t, { bino: t > P.cu - .3 && !ng, lookUp: t > P.spy && !ng ? 1 : 0, look: ng ? .3 : -.3, wow: t > P.spy && !ng ? 1 : 0, up: ng ? .5 : 0 }); }
    if (F.visible) { const { d } = dotsF.userData; const r0 = (t - P.sold) * .35; dotsF.userData.p.forEach(([x, z, r], i) => { const q = cl((r0 - r) / .08); d.position.set(x, q > 0 ? .64 + .05 * (1 - q) : -2, z); d.scale.setScalar(Math.max(.001, q)); d.updateMatrix(); dotsF.setMatrixAt(i, d.matrix); }); dotsF.instanceMatrix.needsUpdate = true;
      const cu = t - P.cap; chF.forEach((c, i) => { const q = cl((cu - i * .12) / .3); c.visible = q > 0; c.scale.setScalar(Math.max(.01, mix(2.2, 1, q))); }); lockF.visible = cu > .35; lockF.position.y = mix(7, 1.4, cl((cu - .35) / .25) ** 2) + .2 * land(cu - .6); lockF.rotation.z = .1 * land(cu - .6);
      calF.visible = t > P.jan; calF.scale.setScalar(Math.max(.01, damp(t - P.jan, 11, 5))); calF.position.y = .3 + .25 * hop(t, 6) * (t > P.jan ? 1 : 0); bagF.rotation.y = .1 * Math.sin(t * 1.4); }
  } };
}
