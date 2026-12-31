// Submarinos de Sudamérica, PARTE 1: Argentina sin submarinos desde 2017 y Brasil que se ofrece a fabricarlos (reel 31/12/2026). Seis decorados (x = 0..2500, se elige por la x de la mira):
//  GANCHO (0): DIORAMA del mar en corte (vidrio): arriba boya con hornero (AR) y binoculares; abajo, silueta punteada vacía con "0" (Argentina) y submarino de Brasil con tucán que pasa; en "fabricarle" el submarino brasileño "fabrica" uno nuevo con moño y bandera AR que sube y llena la silueta
//  SAN JUAN (500): mar al atardecer, boya-memorial con placa y 44 farolitos que se encienden de a uno
//  PRESUPUESTO (1000): escritorio con PRESUPUESTO 2027 y sello AUTORIZADO, pilas de billetes que crecen, 3 submarinitos que caen y dos maquetas en pedestal (Scorpène FR / 209NG DE)
//  ITAGUAÍ (1500): astillero con pórtico, 4 submarinos brasileños que aparecen numerados + 3 siluetas celestes con bandera AR que se llenan
//  NUCLEAR (2000): submarino grande en corte con reactor que brilla y átomo que gira, medalla 1.º y almanaque 2038, tucán que festeja
//  BALANZA (2500): balanza DEFENSA (escudo + submarino) vs. DEUDA (billetera + monedas), hornero que mira
// Reusables nuevos: sub() (submarino de juguete con hélice, timón en cruz, vela y franja de color), ghost() silueta punteada, toucan(), lantern(), coinStack().
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, -1, 15, 0, -1, 0]] }, p);
  for (const k of ['cero', 'bra0', 'fab', 'nuev0', 'hun', 'ara', 'n44', 'pres', 'aut', 'dos3', 'tres2', 'fra', 'ale', 'bra3', 'fra3', 'cuat', 'prop', 'arg3', 'nuc', 'prim', 'h2038', 'def', 'crit', 'sal', 'deu', 'segu']) if (P[k] === undefined) P[k] = N;
  cam.fov = 52; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 30); x.fill(); } if (bd) { x.strokeStyle = bd; x.lineWidth = 14; x.beginPath(); x.roundRect(10, 10, w - 20, h - 20, 26); x.stroke(); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 40); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  // paleta "astillero tropical": azul océano profundo, verde Brasil, amarillo, celeste Argentina, coral, crema
  const SK = [skT('#7fd0ff', '#bfe9ff', '#fff6dc'), skT('#2a1f4a', '#7a4a7a', '#f2a66a'), skT('#ffe9c2', '#fff4dc', '#fffaf0'), skT('#69c3ff', '#b8e6ff', '#eaf8ff'), skT('#06121f', '#0d2a44', '#1d4f6e'), skT('#ffd9a0', '#ffeccc', '#fff8ea')];
  const hemi = new T.HemisphereLight(0xf2fbff, 0x5a6a7a, 1.45); scene.add(hemi); const sun = new T.DirectionalLight(0xfff2dc, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -20; c.right = c.top = 20; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x151a26), white = toon(0xffffff), cream = toon(0xfff4dc), hull = toon(0x2e3640), hull2 = toon(0x1c2229), grn = toon(0x009c3b), yel = toon(0xffd21f), skyb = toon(0x74acdf), coral = toon(0xff6b5a), sand = toon(0xf0d79a), sand2 = toon(0xd9b878), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), org = toon(0xff8a1f), red = toon(0xd8343f), gold = toon(0xf2c14e), paper = toon(0xfffaf0), bill = toon(0x8fc98a), bill2 = toon(0x5fa35a), navy = toon(0x1c2f5e);
  const FL = {
    AR: ctex(270, 180, (x) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 15, 0, 7); x.fill(); }),
    BR: ctex(300, 210, (x) => { x.fillStyle = '#009c3b'; x.fillRect(0, 0, 300, 210); x.fillStyle = '#ffdf00'; x.beginPath(); x.moveTo(150, 18); x.lineTo(282, 105); x.lineTo(150, 192); x.lineTo(18, 105); x.fill(); x.fillStyle = '#002776'; x.beginPath(); x.arc(150, 105, 48, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 7; x.beginPath(); x.arc(150, 150, 70, -2.4, -.7); x.stroke(); }),
    FR: ctex(270, 180, (x) => { x.fillStyle = '#0055a4'; x.fillRect(0, 0, 90, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); x.fillStyle = '#ef4135'; x.fillRect(180, 0, 90, 180); }),
    DE: ctex(270, 180, (x) => { x.fillStyle = '#000'; x.fillRect(0, 0, 270, 60); x.fillStyle = '#dd0000'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#ffce00'; x.fillRect(0, 120, 270, 60); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  // ---- submarino de juguete: casco a lo largo de x (proa hacia +x), vela con bandera, timón en cruz, hélice que gira, franja de color
  function sub(par, s = 1, o = {}) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const L = o.len || 4, R = o.r || .55, hm = o.hull || hull, u = {};
    const h = mesh(new T.CapsuleGeometry(R, L, 8, 24), hm, 0, 0, 0, g); h.rotation.z = Math.PI / 2; h.scale.set(1, 1, .92);
    if (o.band) { const b = cyl(R * 1.02, R * 1.02, L * .5, o.band, -L * .05, 0, 0, g, 24); b.rotation.z = Math.PI / 2; b.scale.set(1, 1, .93); if (o.band2) { const b2 = cyl(R * 1.025, R * 1.025, L * .12, o.band2, -L * .05, 0, 0, g, 24); b2.rotation.z = Math.PI / 2; b2.scale.set(1, 1, .935); } }
    const sail = box(L * .26, R * 1.3, R * .55, hm, L * .12, R * 1.25, 0, g); const top = mesh(new T.CapsuleGeometry(R * .27, L * .2, 4, 12), hm, L * .12, R * 1.9, 0, g); top.rotation.z = Math.PI / 2;
    for (const q of [-1, 1]) box(L * .16, .05, R * .9, hm, L * .12, R * 1.45, q * R * .55, g);
    cyl(.035, .035, R * 1.2, steel, L * .06, R * 2.4, 0, g, 6); cyl(.03, .03, R * .9, steel, L * .17, R * 2.25, 0, g, 6);
    const tail = grp(-L / 2 - R * .6, 0, 0, g); for (const r of [0, Math.PI / 2]) { const f = box(R * .9, R * 1.9, .07, hm, 0, 0, 0, tail); f.rotation.x = r; }
    const pr = grp(-L / 2 - R * 1.1, 0, 0, g); const hb = cyl(.09, .14, .25, gold, 0, 0, 0, pr, 10); hb.rotation.z = Math.PI / 2; for (let i = 0; i < 5; i++) { const bl = box(.04, R * .75, .16, gold, 0, R * .35, 0, grp(0, 0, 0, pr)); bl.parent.rotation.x = i * Math.PI * 2 / 5; bl.rotation.y = .5; }
    for (const q of [-1, 1]) for (let i = 0; i < 3; i++) box(.18, .05, .05, toon(0x46525e), L * .1 - .35 + i * .35, R * .2, q * R * .93, g);
    if (o.flag) { const fg = flagOn(g, o.flag, L * .12, R * 2.1, 0, .32); u.flag = fg; }
    if (o.num) plane(.7, .55, word(200, 160, o.num, null, '#ffffff', 120), L * .32, R * .55, R * .9, g, { transparent: true });
    u.pr = pr; u.L = L; g.userData = u; return g;
  }
  const spin = (g, t, k = 1) => { if (g.userData.pr) g.userData.pr.rotation.x = t * 9 * k; };
  // silueta punteada (contorno de un submarino que "falta"): línea punteada sobre un plano
  const ghostT = (lab, col = '#ffffff', bg = null) => ctex(1024, 360, (x, w, h) => { if (bg) { x.fillStyle = bg; x.beginPath(); x.roundRect(60, 150, 880, 150, 75); x.fill(); x.fillRect(470, 70, 230, 110); } x.strokeStyle = col; x.lineWidth = 16; x.setLineDash([40, 26]); x.beginPath(); x.roundRect(60, 150, 880, 150, 75); x.moveTo(470, 152); x.lineTo(470, 70); x.lineTo(700, 70); x.lineTo(700, 152); x.moveTo(60, 225); x.lineTo(14, 160); x.moveTo(60, 225); x.lineTo(14, 290); x.stroke(); if (lab) { x.setLineDash([]); x.fillStyle = col; x.textAlign = 'center'; x.font = `400 120px ${FF}`; x.fillText(lab, 500, 272); } });
  // tucán (Brasil)
  function toucan(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { wings: [] };
    const bd = sph(.5, toon(0x14161c), 0, 1.0, 0, b, 20); bd.scale.set(.95, 1.15, .9); const ch = sph(.36, toon(0xfff2c8), 0, 1.2, .25, b, 16); ch.scale.set(.9, .8, .6); sph(.2, toon(0xffd21f), 0, 1.0, .33, b, 12).scale.set(1, .6, .5);
    const h = grp(0, 1.65, .05, b); sph(.36, toon(0x14161c), 0, 0, 0, h, 18); const fc = sph(.24, white, 0, 0, .18, h, 14); fc.scale.set(1, .9, .7);
    const bk = mesh(new T.CapsuleGeometry(.17, .55, 6, 12), toon(0xff8a1f), 0, -.02, .62, h); bk.rotation.x = Math.PI / 2; bk.scale.set(1, 1, .85); const tip = sph(.12, ink, 0, -.03, .98, h, 10); tip.scale.set(.9, .8, .9); box(.36, .05, .5, toon(0xffd21f), 0, .1, .55, h);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .07, .3, h); sph(.11, toon(0x6fd3ff), 0, 0, 0, e, 12); sph(.06, ink, 0, 0, .07, e, 10); sph(.02, basic({ color: 0xffffff }), .02, .03, .12, e, 6); u.eyes.push(e); }
    for (const q of [-1, 1]) { const w = grp(q * .48, 1.25, -.02, b); const wm = sph(.4, toon(0x1d2028), 0, -.3, 0, w, 14); wm.scale.set(.32, 1, .65); u.wings.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, toon(0x6fa8dc), q * .2, .25, 0, g, 6);
    const tl = box(.32, .08, .7, toon(0x14161c), 0, .6, -.55, b); tl.rotation.x = .6; u.b = b; u.h = h; g.userData = u; return g;
  }
  const tAnim = (g, t, o = {}) => { const u = g.userData; u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? 1 + .7 * Math.sin(t * 20 + i) : .15 + .05 * Math.sin(t * 3)); }); u.b.position.y = (o.jump || 0) * .3 * hop(t, 7); u.h.rotation.z = .1 * Math.sin(t * 2.6); u.h.rotation.y = o.look || 0; };
  // hornero (Argentina), copiado de beagle2.js
  function hornero(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0xb0642e), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const belly = sph(.46, toon(0xf3dcc0), 0, 1.0, .25, b, 18); belly.scale.set(.95, 1, .65);
    const sc = cyl(.42, .5, .2, skyb, 0, 1.68, .02, b, 20); sc.rotation.x = .12; const sc2 = cyl(.44, .44, .07, white, 0, 1.68, .02, b, 20); sc2.rotation.x = .12;
    const h = grp(0, 2.02, .05, b); sph(.44, toon(0xa35a28), 0, 0, 0, h, 20); const cap = sph(.38, toon(0x8a4a20), 0, .14, -.06, h, 16); cap.scale.set(1, .6, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.09, .5, 10), toon(0x5a4632), 0, -.06, .6, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x8a4a20), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); u.legs.push(l); }
    const tl = box(.36, .08, .7, toon(0xc0703a), 0, .75, -.6, b); tl.rotation.x = .45; u.b = b; g.userData = u; return g;
  }
  const hAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = o.jump ? .3 * Math.abs(Math.sin(t * 7)) : 0; u.b.rotation.z = .05 * Math.sin(t * 2.2); u.h.rotation.y = o.look || 0; u.h.rotation.x = o.down || 0;
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : .18 + .06 * Math.sin(t * 3)); }); const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  const binoc = (par) => { const g = grp(0, 0, 0, par); for (const q of [-1, 1]) { const c = cyl(.11, .13, .36, ink, q * .13, 0, 0, g, 12); c.rotation.x = Math.PI / 2; } return g; };
  const stampT = (l1, c = '#e23b3b') => ctex(640, 240, (x) => { x.translate(320, 120); x.rotate(-.08); x.strokeStyle = c; x.lineWidth = 18; x.strokeRect(-295, -100, 590, 200); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 120px ${FF}`; x.fillText(l1, 0, 44, 560); });
  const billsT = ctex(256, 128, (x) => { x.fillStyle = '#9fd79a'; x.fillRect(0, 0, 256, 128); x.strokeStyle = '#3f7a3c'; x.lineWidth = 8; x.strokeRect(10, 10, 236, 108); x.fillStyle = '#3f7a3c'; x.font = `400 76px ${FF}`; x.textAlign = 'center'; x.fillText('US$', 128, 92); });
  const stack = (par, x, z, n) => { const g = grp(x, 0, z, par); const m = [toon(0x9fd79a), basic({ map: billsT })]; const out = []; for (let i = 0; i < n; i++) { const b = mesh(new T.BoxGeometry(1.1, .1, .55), [m[0], m[0], m[1], m[0], m[0], m[0]], (Math.random() - .5) * .06, .05 + i * .1, 0, g); b.rotation.y = (Math.random() - .5) * .15; b.userData.y0 = b.position.y; out.push(b); } return out; };

  // ================= A. GANCHO (x=0): DIORAMA del mar en corte
  const A = grp(0, 0, 0, scene); let horA, subBR, newA, ghostA, gTexA, tucA, buoyA; {
    const W = 16, Dp = 7.4, Z = 5;
    const water = mesh(new T.BoxGeometry(W, Dp, Z), lam(0x1f86c8, { transparent: true, opacity: .55, depthWrite: false }), 0, -Dp / 2, 0, A, false);
    const deep = mesh(new T.PlaneGeometry(W, Dp), basic({ map: skT('#3fb3e8', '#1a6aa8', '#0b2f5a') }), 0, -Dp / 2, -Z / 2 + .02, A, false);
    const fl = box(W, .5, Z, sand, 0, -Dp - .25, 0, A); for (let i = 0; i < 14; i++) { const r = sph(.3 + (i % 3) * .15, toon(0xb9a27a), -7 + i * 1.1, -Dp + .05, -1.5 + (i % 4) * .8, A, 10); r.scale.y = .6; }
    for (let i = 0; i < 9; i++) { const k = grp(-7.2 + i * 1.8, -Dp, -1.8 + (i % 2) * .6, A); for (let j = 0; j < 4; j++) { const s = mesh(new T.CapsuleGeometry(.09, .5, 4, 8), toon(i % 2 ? 0x2fa86a : 0x4bc07a), 0, .3 + j * .55, 0, k); s.rotation.z = .25 * Math.sin(j + i); } k.userData.sw = true; (A.userData.kelp = A.userData.kelp || []).push(k); }
    const top = mesh(new T.PlaneGeometry(W, Z, 40, 12), lam(0x5cc6f2, { transparent: true, opacity: .9 }), 0, 0, 0, A, false); top.rotation.x = -Math.PI / 2; A.userData.top = top;
    for (const q of [-1, 1]) box(.18, Dp + .4, .18, ink, q * W / 2, -Dp / 2 + .1, Z / 2, A);
    box(W + .2, .18, .18, ink, 0, -Dp - .05, Z / 2, A);
    // boya con hornero
    buoyA = grp(1.8, -3.05, 2.2, A);
    horA = hornero(buoyA, .72); horA.rotation.y = -.55; { const h = horA.userData.h; const mk = box(.62, .3, .16, lam(0x9fe8ff, { transparent: true, opacity: .75 }), 0, .1, .4, h); box(.68, .36, .1, ink, 0, .1, .33, h); const sn = cyl(.05, .05, 1.1, org, .36, .55, .1, h, 8); sph(.07, org, .36, 1.1, .1, h, 8); cyl(.47, .47, .06, ink, 0, .1, 0, h, 20); }
    for (let i = 0; i < 6; i++) { const b = sph(.07 + (i % 3) * .03, basic({ color: 0xe8fbff, transparent: true, opacity: .8 }), 1.9, -1.0, 1.4, A, 8); (A.userData.bub = A.userData.bub || []).push(b); }
    // silueta vacía "0"
    gTexA = ghostT('0', '#ffffff'); ghostA = plane(4.6, 1.64, gTexA, -.8, -3.6, .8, A, { transparent: true, depthWrite: false });
    // submarino de Brasil con tucán
    subBR = sub(A, .85, { band: grn, band2: yel, flag: 'BR' }); subBR.position.set(0, -5.6, .4);
    tucA = toucan(subBR, .42); tucA.position.set(-1.1, .55, .1); tucA.rotation.y = .6;
    // el nuevo (fabricado por Brasil) con moño y bandera argentina
    newA = sub(A, .8, { band: skyb, band2: white, flag: 'AR' }); newA.position.set(-.3, -6, .9);
    { const bw = grp(.2, .5, .55, newA); for (const q of [-1, 1]) { const l = sph(.32, red, q * .32, 0, 0, bw, 12); l.scale.set(1.2, .7, .45); } sph(.14, red, 0, 0, .05, bw, 10); newA.userData.bow = bw; }
    anchor('hA', horA, 0, 2.6, 0); anchor('ghA', A, -.8, -3.6, .8); anchor('brA', subBR, 0, 1.2, 0); anchor('nwA', newA, 0, 1.2, 0); }

  // ================= B. SAN JUAN (x=500): mar al atardecer, boya-memorial con placa y 44 farolitos
  const B = grp(500, 0, 0, scene); let lampsB = [], plaqB; {
    const sea = mesh(new T.PlaneGeometry(90, 90, 50, 50), toon(0x2d4f86), 0, 0, -10, B); sea.rotation.x = -Math.PI / 2; B.userData.sea = sea;
    const bu = grp(0, 0, 0, B); cyl(1.1, 1.4, 1.2, toon(0xf2f2f2), 0, .3, 0, bu, 24); cyl(1.15, 1.15, .3, skyb, 0, .65, 0, bu, 24); cyl(.12, .12, 2.6, steel, 0, 2.0, 0, bu, 8);
    plaqB = plane(3.6, 1.7, word(900, 420, ['ARA SAN JUAN', '15 · 11 · 2017'], '#1c2f5e', '#fff4dc', 150, '#f2c14e'), 0, 3.6, .1, bu, { transparent: true });
    const sl = sph(.22, basic({ color: 0xfff0a0 }), 0, 3.35 + 1.15, 0, bu, 10); B.userData.top = sl;
    for (let i = 0; i < 44; i++) { const r = 2.6 + (i % 2) * .9, a = i / 44 * Math.PI * 2; const l = grp(Math.cos(a) * r * 1.25, .05, Math.sin(a) * r, B); cyl(.18, .22, .14, toon(0x3a2a1a), 0, 0, 0, l, 10); const f = sph(.13, basic({ color: 0xffd27a }), 0, .2, 0, l, 10); l.userData.f = f; lampsB.push(l); }
    anchor('plB', bu, 0, 4.6, 0); }

  // ================= C. PRESUPUESTO (x=1000): escritorio con documento, sello, billetes, 3 submarinitos, 2 maquetas en pedestal
  const C = grp(1000, 0, 0, scene); let docC, stmpC, stC = [], miniC = [], frC, deC; {
    const fl = mesh(new T.PlaneGeometry(60, 60), toon(0xe9dcc4), 0, 0, -10, C); fl.rotation.x = -Math.PI / 2; box(60, 16, .4, toon(0xb9cde0), 0, 8, -9, C);
    box(7.5, .3, 4, wood, 0, 1.6, 1, C); for (const [x, z] of [[-3.4, -.6], [3.4, -.6], [-3.4, 2.6], [3.4, 2.6]]) box(.25, 1.6, .25, wood2, x, .8, z, C);
    docC = grp(-1.2, 1.78, 1.4, C); { box(2.6, .05, 3.2, paper, 0, 0, 0, docC); const tp = plane(2.4, 3.0, word(480, 600, ['PRESUPUESTO', '2027'], null, '#1c2f5e', 92), 0, .04, 0, docC, { transparent: true }); tp.rotation.x = -Math.PI / 2; docC.rotation.y = .15; }
    stmpC = plane(2.2, .8, stampT('AUTORIZADO', '#d8343f'), -1.2, 1.84, 2.0, C, { transparent: true }); stmpC.rotation.x = -Math.PI / 2; stmpC.rotation.z = .2;
    for (let k = 0; k < 4; k++) stC.push(...stack(C, 1.3 + (k % 2) * 1.25, .1 + Math.floor(k / 2) * .9, 7).map((b) => { b.position.y += 1.75; b.userData.y0 = b.position.y; b.userData.k = k; return b; }));
    for (let i = 0; i < 3; i++) { const m = sub(C, .32, { band: skyb, band2: white }); m.position.set(-2.4 + i * 1.6, 2.1, 2.6); m.rotation.y = -.2; miniC.push(m); }
    for (const [q, k] of [[-1, 'FR'], [1, 'DE']]) { const pg = grp(q * 3.2, 0, -3.5, C); cyl(1.1, 1.3, 2.6, white, 0, 1.3, 0, pg, 24); const m = sub(pg, .7, { band: k === 'FR' ? navy : toon(0x333333), band2: k === 'FR' ? red : yel, flag: k, len: k === 'FR' ? 4.2 : 3.6 }); m.position.set(0, 3.4, 0); m.rotation.y = q * .3; plane(2.6, .7, word(520, 140, k === 'FR' ? 'SCORPÈNE' : '209NG', '#151a26', '#fff4dc', 96), 0, 1.9, 1.32, pg, { transparent: true }); if (k === 'FR') frC = pg; else deC = pg; }
    anchor('docC', docC, 0, .5, 0); anchor('frC', frC, 0, 5, 0); anchor('deC', deC, 0, 5, 0); anchor('miC', miniC[1], 0, 1, 0); }

  // ================= D. ITAGUAÍ (x=1500): astillero, 4 submarinos BR numerados + 3 siluetas celestes AR
  const D = grp(1500, 0, 0, scene); let subsD = [], ghD = [], craneD; {
    const fl = mesh(new T.PlaneGeometry(70, 70), toon(0xc9ced6), 0, 0, -10, D); fl.rotation.x = -Math.PI / 2;
    const ch = mesh(new T.PlaneGeometry(9, 60), lam(0x2a8fd0), 0, .05, -12, D, false); ch.rotation.x = -Math.PI / 2;
    for (const q of [-1, 1]) box(.4, .5, 60, toon(0xffcc00), q * 4.7, .25, -12, D);
    for (let i = 0; i < 4; i++) { const s = sub(D, .9, { band: grn, band2: yel, flag: 'BR', num: String(i + 1) }); s.position.set(i % 2 ? 1.5 : -1.5, .55, 2.0 - i * 3.0); s.rotation.y = -Math.PI / 2 + (i % 2 ? .2 : -.2) * 0; subsD.push(s); }
    for (let i = 0; i < 3; i++) { const s = sub(D, .9, { band: skyb, band2: white, flag: 'AR', hull: toon(0x9fc7e6) }); s.position.set(i % 2 ? 1.5 : -1.5, .55, -10.0 - i * 3.0); s.rotation.y = -Math.PI / 2; ghD.push(s); }
    craneD = grp(0, 0, -4, D); { for (const q of [-1, 1]) box(.5, 9, .5, org, q * 5.5, 4.5, 0, craneD); box(12, .7, .7, org, 0, 9, 0, craneD); const tr = grp(0, 8.6, .6, craneD); box(1, .6, 1, yel, 0, 0, 0, tr); cyl(.04, .04, 4, ink, 0, -2, 0, tr, 6); craneD.userData.tr = tr; }
    flagOn(D, 'BR', -6.5, 0, 1, 1.2); flagOn(D, 'FR', 6.5, 0, 1, 1.2);
    subsD.forEach((s, i) => anchor('s' + i + 'D', s, 0, 1.4, 0)); anchor('ghD', ghD[0], 0, 1.4, 0); }

  // ================= E. NUCLEAR (x=2000): submarino grande en corte con reactor que brilla, átomo, medalla 1.º y almanaque 2038, tucán
  const E = grp(2000, 0, 0, scene); let nukE, coreE, atomE = [], medE, calE, tucE, rayE; {
    const fl = mesh(new T.PlaneGeometry(80, 80), toon(0x0f2a40), 0, -3, -10, E); fl.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 40; i++) { const b = sph(.06 + (i % 3) * .04, basic({ color: 0xbfefff, transparent: true, opacity: .6 }), (i * 1.37 % 14) - 7, (i * .77 % 10) - 2, -2 - (i % 5), E, 6); b.userData.b = true; (E.userData.bub = E.userData.bub || []).push(b); }
    nukE = sub(E, 1.25, { band: grn, band2: yel, flag: 'BR', len: 6.4, r: .8, hull: toon(0x2a333d) }); nukE.position.set(0, 1.4, 0); nukE.rotation.y = -.45;
    coreE = sph(.55, basic({ color: 0x6dffcf }), -.4, 0, 0, nukE, 20); const halo = sph(.85, basic({ color: 0x6dffcf, transparent: true, opacity: .3 }), -.4, 0, 0, nukE, 16); coreE.userData.halo = halo;
    for (let i = 0; i < 3; i++) { const r = mesh(new T.TorusGeometry(1.0, .05, 8, 40), basic({ color: 0xc8fff0 }), -.4, 0, 1.0, nukE, false); r.rotation.set(i * 1.05, i * .6, 0); atomE.push(r); }
    medE = grp(2.1, 3.7, 2.2, E); { cyl(.9, .9, .18, gold, 0, 0, 0, medE, 28).rotation.x = Math.PI / 2; plane(1.4, 1.0, word(300, 220, '1.º', null, '#7a4a00', 170), 0, 0, .11, medE, { transparent: true }); for (const q of [-1, 1]) { const rb = box(.35, 1.2, .05, q < 0 ? grn : yel, q * .25, .95, -.05, medE); rb.rotation.z = q * .3; } }
    calE = grp(-2.2, 3.7, 2.2, E); { box(2.0, 2.2, .2, white, 0, 0, 0, calE); box(2.0, .55, .22, grn, 0, .85, 0, calE); plane(1.9, 1.4, word(400, 300, '2038', null, '#151a26', 160), 0, -.25, .12, calE, { transparent: true }); }
    tucE = toucan(E, .8); tucE.position.set(2.2, 0, 3.0); tucE.rotation.y = -.5; box(1.4, .5, 1.4, toon(0x3b4a5a), 2.2, -.25, 3.0, E);
    anchor('coreE', coreE, 0, 0, 0); anchor('nukE', nukE, 0, 1.6, 0); anchor('medE', medE, 0, 1.3, 0); anchor('calE', calE, 0, 1.4, 0); }

  // ================= F. BALANZA (x=2500): DEFENSA vs. DEUDA
  const F = grp(2500, 0, 0, scene); let beamF, panL, panR, coinsF = [], horF, walF; {
    const fl = mesh(new T.PlaneGeometry(60, 60), toon(0xf3e2c0), 0, 0, -10, F); fl.rotation.x = -Math.PI / 2; box(60, 16, .4, toon(0xffc98a), 0, 8, -8, F);
    cyl(.9, 1.2, .4, gold2(), 0, .2, 0, F, 24); cyl(.15, .2, 5, gold, 0, 2.7, 0, F, 12);
    beamF = grp(0, 5.2, 0, F); box(5, .22, .22, gold, 0, 0, 0, beamF); sph(.3, gold, 0, 0, 0, beamF, 14);
    const pan = (x, lab, col) => { const pv = grp(x, 0, 0, beamF); cyl(.02, .02, 2, ink, 0, -1, 0, pv, 4); const pg = grp(0, -2, 0, pv); cyl(1.1, .9, .2, gold, 0, 0, 0, pg, 24); plane(2.0, .6, word(520, 150, lab, col, '#ffffff', 100), 0, -.8, 1.25, pg, { transparent: true }); return pg; };
    panL = pan(-2.3, 'DEFENSA', '#1c2f5e'); panR = pan(2.3, 'DEUDA', '#d8343f');
    { const sh = grp(-.5, .9, 0, panL); const s = mesh(new T.CylinderGeometry(.75, .75, .15, 6), skyb, 0, 0, 0, sh); s.rotation.x = Math.PI / 2; s.scale.set(1, 1, 1.25); box(.25, .9, .2, white, 0, 0, .09, sh); box(.7, .25, .2, white, 0, .1, .09, sh); const ms = sub(panL, .3, { band: skyb, band2: white, flag: 'AR' }); ms.position.set(.6, .35, .3); }
    walF = grp(0, .35, 0, panR); box(1.3, .5, .9, toon(0x6b4128), 0, 0, 0, walF); box(1.32, .2, .5, toon(0x8a5a33), 0, .2, -.25, walF);
    for (let i = 0; i < 14; i++) { const c = cyl(.28, .28, .09, gold, (i % 3 - 1) * .5, .3 + Math.floor(i / 3) * .1, (i % 2) * .3 - .15, panR, 16); c.userData.y0 = c.position.y; coinsF.push(c); }
    horF = hornero(F, .9); horF.position.set(-.2, 0, 3.4); horF.rotation.y = 0;
    anchor('lF', panL, 0, 1.3, 0); anchor('rF', panR, 0, 1.3, 0); }
  function gold2() { return toon(0xc9952a); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  const waveTop = (m, t, amp = .12) => { const a = m.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i); a.setZ(i, amp * Math.sin(x * .9 + t * 2) + amp * .6 * Math.sin(y * 1.3 - t * 1.6)); } a.needsUpdate = true; };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 26, 16); sun.target.position.set(sx, 0, 0); hemi.intensity = id === 4 ? 1.1 : 1.45;
    if (A.visible) { waveTop(A.userData.top, t); A.userData.kelp.forEach((k, i) => { k.rotation.z = .12 * Math.sin(t * 1.5 + i); });
      buoyA.position.y = -3.05 + .12 * Math.sin(t * 1.7); buoyA.rotation.z = .06 * Math.sin(t * 1.3); A.userData.bub.forEach((b, i) => { const q = (t * .7 + i / 6) % 1; b.position.set(1.9 + .1 * Math.sin(t * 3 + i), -1.4 + q * .8, 2.3); });
      hAnim(horA, t, { look: -.2 + .15 * Math.sin(t * .8), down: .35, wow: t > P.fab ? ease(cl((t - P.fab) / .4)) : 0, jump: t > P.segu ? 1 : 0, flap: t > P.nuev0 && t < P.nuev0 + 1.2 });
      // submarino BR: ya cruzando en el cuadro 0
      subBR.position.x = mix(-1.6, 1.6, cl((t + .3) / 5.5)) + (t > 7 ? 0 : 0); subBR.position.y = -5.6 + .1 * Math.sin(t * 1.4); spin(subBR, t); tAnim(tucA, t, { flap: t > P.bra0 && t < P.bra0 + 1, jump: t > P.segu ? 1 : 0 });
      // el nuevo sale desde el BR (como si lo fabricara) y sube a llenar la silueta
      const v = t - P.fab; const k = ease(cl(v / 1.4)); newA.visible = v > 0 || t > P.segu - 10;
      if (t > P.segu - 10) { newA.position.set(-.8, -3.6, .9); newA.scale.setScalar(.68); } else { newA.position.set(mix(subBR.position.x, -.8, k), mix(-5.4, -3.6, k), .9); newA.scale.setScalar(.68 * Math.max(.05, damp(v, 10, 4))); }
      spin(newA, t); newA.userData.bow.rotation.z = .2 * Math.sin(t * 5);
      ghostA.material.opacity = t > P.segu - 10 ? 0 : (v > 1.2 ? .35 : .5 + .5 * Math.abs(Math.sin(t * 3))); }
    if (B.visible) { waveTop(B.userData.sea, t * .6, .08); lampsB.forEach((l, i) => { const v = t - P.n44 - i * .045; l.visible = v > -.0; l.position.y = .05 + .05 * Math.sin(t * 2 + i); l.userData.f.scale.setScalar(v > 0 ? 1 + .25 * Math.sin(t * 8 + i * 1.7) : .01); }); }
    if (C.visible) { popS(stmpC, t, P.aut, 1); stmpC.position.y = 1.84 + (t > P.aut ? .0 : 1);
      stC.forEach((b, i) => { const v = t - P.dos3 - (i % 7) * .06 - b.userData.k * .12; b.visible = v > 0; b.position.y = b.userData.y0 + Math.max(0, 5 * (1 - cl(v / .35)) ** 2); });
      miniC.forEach((m, i) => { const v = t - P.tres2 - i * .2; m.visible = v > 0; m.position.y = 2.1 + Math.max(0, 5 * (1 - cl(v / .4)) ** 2) + .1 * land(v - .4); spin(m, t); });
      for (const [g, k] of [[frC, P.fra], [deC, P.ale]]) { const v = t - k; g.scale.setScalar(v > 0 ? 1 + .12 * land(v) * 3 : .85); g.rotation.y = v > 0 ? .3 * Math.sin(t * .8) : 0; g.position.y = v > 0 ? .25 * land(v) : -.2; } }
    if (D.visible) { craneD.userData.tr.position.x = 3.5 * Math.sin(t * .7);
      subsD.forEach((s, i) => { const v = i ? t - P.cuat - (i - 1) * .3 : t - P.bra3; s.visible = v > 0 || t < P.cuat - 6; s.scale.setScalar(.9 * (v > 0 ? Math.max(.01, damp(v, 11, 5)) : 1)); s.position.y = .55 + .06 * Math.sin(t * 1.5 + i); spin(s, t); });
      ghD.forEach((s, i) => { const v = t - P.arg3 - i * .3; const pv = t - P.prop; s.visible = pv > 0; s.scale.setScalar(.9 * Math.max(.01, damp(pv - i * .15, 11, 5))); s.position.y = .55 + .06 * Math.sin(t * 1.5 + i);
        spin(s, t, .5); }); }
    if (E.visible) { E.userData.bub.forEach((b, i) => { b.position.y = ((t * .6 + i * .37) % 10) - 2; });
      nukE.rotation.y = -.45 + .18 * Math.sin(t * .4); nukE.position.y = 1.4 + .15 * Math.sin(t * 1.1); spin(nukE, t);
      const nv = t - P.nuc; coreE.scale.setScalar(nv > 0 ? 1 + .15 * Math.sin(t * 9) : .6); coreE.userData.halo.scale.setScalar(nv > 0 ? 1.2 + .3 * Math.abs(Math.sin(t * 4)) : .5); atomE.forEach((r, i) => { r.visible = nv > 0; r.rotation.z = t * (1.5 + i * .4); r.scale.setScalar(Math.max(.01, damp(nv - i * .1, 10, 5))); });
      popS(medE, t, P.prim, 1); medE.rotation.y = .3 * Math.sin(t * 2); popS(calE, t, P.h2038, 1); calE.rotation.z = .05 * Math.sin(t * 2);
      tAnim(tucE, t, { flap: t > P.prim, jump: t > P.prim ? 1 : 0, look: .3 }); }
    if (F.visible) { const a = t < P.def ? .0 : t < P.crit ? -.22 * ease(cl((t - P.def) / .5)) : mix(-.22, .26, ease(cl((t - P.crit) / .8))); beamF.rotation.z = a + .02 * Math.sin(t * 2);
      for (const pg of [panL, panR]) pg.parent.rotation.z = -beamF.rotation.z;
      coinsF.forEach((c, i) => { const v = t - P.deu - i * .05; c.visible = v > 0 || i < 4; c.position.y = c.userData.y0 + (v > 0 ? Math.max(0, 4 * (1 - cl(v / .3)) ** 2) : 0); });
      hAnim(horF, t, { look: t < P.crit ? -.5 : .5, wow: t > P.sal ? .8 : 0 }); }
  } };
}
