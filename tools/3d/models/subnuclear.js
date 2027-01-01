// Submarinos de Sudamérica, PARTE 2: el submarino nuclear de Brasil (Álvaro Alberto) (reel 01/01/2027). Siete decorados (x = 0..3000, se elige por la x de la mira):
//  GANCHO (0): abismo azul con rayos de luz: submarino nuclear grande con ventana en corte y reactor azul Cherenkov, átomo que gira, tucán con casco arriba de la vela; bomba tachada que aparece en "sin bomba"
//  CANCHA (500): cancha de fútbol de 105 m (1 u = 10 m) y el submarino de 100 m que baja y se apoya al lado; pesa de 6.000 t que cae
//  BATERÍAS (1000): mar en corte: submarino común que sube con snorkel y batería que se carga; el nuclear se queda abajo con almanaque que pasa meses
//  REACTOR (1500): taller: tres anillos de casco que arma una grúa con bandera de Francia; en el medio, reactor con bandera de Brasil y candado
//  URANIO (2000): mesa de laboratorio con tres tubos que se llenan (0,7 % natural, 19 % submarino, 90 % bomba) y bomba tachada arriba del tercero
//  2038 (2500): playa al atardecer: tortuga que lleva el submarino en la espalda, chanchito vacío con monedas que se caen y almanaque que corre 2027→2038
//  MAR (3000): mar abierto de Brasil con barcos de carga, escudo BR y águila de EE.UU. con binoculares en una boya
// Reusables nuevos: nsub() (submarino nuclear con ventana y reactor), bombX() (bomba tachada), turtle(), piggy(), battery(), eagle() (de redchina.js).
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, -1, 15, 0, -1, 0]] }, p);
  for (const k of ['nuc', 'prim', 'sinb', 'cien', 'canch', 'seis', 'com', 'bat', 'este', 'mes', 'rea', 'mar3', 'fra', 'barc', 'nonu', 'ura', 'd19', 'bom', 'n90', 'loco', 'plat', 'pru', 'atr', 'h2038', 'mar6', 'med', 'pres', 'eeuu', 'segu']) if (P[k] === undefined) P[k] = N;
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
  // paleta "Cherenkov": azul abismo, azul Cherenkov eléctrico, verde Brasil, amarillo, grafito, blanco
  const SK = [skT('#03101f', '#06345a', '#0c6fa0'), skT('#5cc8ff', '#a8e4ff', '#e9f9ff'), skT('#8fdcff', '#c6efff', '#f0fbff'), skT('#1a2230', '#2c3a4e', '#4c6178'), skT('#0b1220', '#14243a', '#22405e'), skT('#ffb86b', '#ffd9a8', '#fff2dc'), skT('#3aa8e8', '#8fd3f7', '#e2f5ff')];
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


  const glow = (c, o = {}) => basic({ color: c, ...o });
  const CH = 0x3ad6ff; const cher = glow(CH), cherT = glow(CH, { transparent: true, opacity: .28, depthWrite: false });
  FL.US = ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#b22234'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + 1); } x.fillStyle = '#3c3b6e'; x.fillRect(0, 0, 114, 81); });
  function eagle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22);
    const b = sph(.8, bd, 0, 1.3, 0, g, 16); b.scale.set(.9, 1.15, .8); const hd = grp(.15, 2.35, 0, g); sph(.48, white, 0, 0, 0, hd, 16); const bk = mesh(new T.ConeGeometry(.16, .5, 10), yel, .5, -.06, 0, hd); bk.rotation.z = -Math.PI / 2;
    const bin = grp(.45, .14, 0, hd); for (const q of [-1, 1]) { const c = cyl(.12, .14, .42, ink, .12, 0, q * .16, bin, 12); c.rotation.z = Math.PI / 2; sph(.09, glow(0x9fe8ff), .34, 0, q * .16, bin, 8); }
    const ws = []; for (const q of [-1, 1]) { const w = grp(0, 1.7, q * .6, g); box(.5, .12, 1.6, bd, 0, 0, q * .75, w); box(.5, .12, .4, white, 0, 0, q * 1.55, w); ws.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, yel, 0, .25, q * .25, g, 6); g.userData = { hd, ws }; return g; }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.hd.rotation.z = .08 * Math.sin(t * 2.2) + (o.up || 0); u.hd.rotation.y = (o.look || 0) + .12 * Math.sin(t * 1.4); u.ws.forEach((w, i) => { w.rotation.x = (i ? 1 : -1) * ((o.flap || 0) * .6 * Math.sin(t * 18) + .1); }); };
  // submarino nuclear: sub() largo + ventana en corte con reactor que brilla y átomo
  function nsub(par, s = 1, o = {}) {
    const g = sub(par, s, { band: grn, band2: yel, flag: 'BR', len: 6.4, r: .8, hull: toon(0x2a333d), ...o }); const u = g.userData;
    const win = grp(-.6, 0, .0, g); const fr = mesh(new T.TorusGeometry(.62, .09, 10, 32), yel, 0, 0, .74, win); const gl = mesh(new T.CircleGeometry(.6, 32), glow(0x06223a), 0, 0, .72, win, false);
    const core = sph(.3, cher, 0, 0, .55, win, 18); const halo = sph(.5, cherT, 0, 0, .6, win, 16); u.core = core; u.halo = halo; u.atom = [];
    for (let i = 0; i < 3; i++) { const r = mesh(new T.TorusGeometry(.42, .03, 6, 36), glow(0xc8f6ff), 0, 0, .8, win, false); r.rotation.set(i * 1.05, i * .6, 0); u.atom.push(r); }
    return g; }
  const nAnim = (g, t, on = 1) => { const u = g.userData; u.core.scale.setScalar(.7 + .3 * on + .1 * Math.sin(t * 9)); u.halo.scale.setScalar((1 + .35 * Math.abs(Math.sin(t * 4))) * (.5 + .5 * on)); u.atom.forEach((r, i) => { r.visible = on > .05; r.rotation.z = t * (1.6 + i * .5); r.scale.setScalar(Math.max(.01, on)); }); spin(g, t); };
  // bomba tachada
  function bombX(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); sph(.7, toon(0x20242c), 0, 0, 0, g, 20); cyl(.22, .22, .25, toon(0x555c66), .35, .62, 0, g, 12).rotation.z = -.5; const fu = cyl(.04, .04, .5, toon(0xc9a06a), .55, .9, 0, g, 6); fu.rotation.z = -.7; const sp = sph(.11, glow(0xffd21f), .75, 1.1, 0, g, 8); g.userData.sp = sp;
    const rg = mesh(new T.TorusGeometry(1.05, .12, 10, 40), red, 0, 0, .3, g); const sl = box(2.1, .22, .14, red, 0, 0, .35, g); sl.rotation.z = -.78; return g; }
  // batería
  function battery(par) { const g = grp(0, 0, 0, par); box(1.0, 1.7, .5, toon(0x22272f), 0, 0, 0, g); box(.4, .2, .3, steel, 0, .95, 0, g); const cells = []; for (let i = 0; i < 4; i++) { const c = box(.75, .3, .52, glow(0x3cff8a), 0, -.6 + i * .4, 0, g); cells.push(c); } g.userData.cells = cells; return g; }
  // tortuga
  function turtle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const sh = sph(1.2, toon(0x2f7a3a), 0, .8, 0, g, 22); sh.scale.set(1.3, .65, 1.05); const rim = cyl(1.55, 1.55, .12, toon(0x7fbf5a), 0, .55, 0, g, 28); rim.scale.set(1, 1, .82);
    for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; const p = sph(.32, toon(0x3f9a4a), Math.cos(a) * .8, 1.2, Math.sin(a) * .6, g, 10); p.scale.y = .35; }
    const hd = grp(1.75, .75, 0, g); sph(.42, toon(0x8fcf6a), 0, 0, 0, hd, 16); for (const q of [-1, 1]) { sph(.1, white, .25, .14, q * .22, hd, 8); sph(.05, ink, .33, .15, q * .23, hd, 8); } const legs = []; for (const [x, z] of [[.9, .85], [.9, -.85], [-.9, .85], [-.9, -.85]]) { const l = grp(x, .35, z, g); cyl(.22, .26, .5, toon(0x8fcf6a), 0, -.1, 0, l, 10); legs.push(l); }
    g.userData = { hd, legs }; return g; }
  // chanchito alcancía
  function piggy(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const pk = toon(0xff9fb8); const b = sph(1, pk, 0, 1.2, 0, g, 20); b.scale.set(1.25, 1, 1); const sn = cyl(.35, .35, .3, toon(0xff7fa0), 1.3, 1.2, 0, g, 16); sn.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { sph(.1, ink, 1.0, 1.55, q * .35, g, 8); const e = mesh(new T.ConeGeometry(.25, .4, 8), pk, .6, 2.15, q * .45, g); } for (const [x, z] of [[.6, .5], [.6, -.5], [-.6, .5], [-.6, -.5]]) cyl(.18, .18, .5, pk, x, .25, z, g, 8); box(.7, .06, .12, ink, 0, 2.2, 0, g); return g; }
  const calT = (s, top = '#009c3b') => ctex(400, 420, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 400, 420); x.fillStyle = top; x.fillRect(0, 0, 400, 110); x.fillStyle = '#fff'; x.font = `400 70px ${FF}`; x.textAlign = 'center'; x.fillText('AÑO', 200, 82); x.fillStyle = '#151a26'; x.font = `400 190px ${FF}`; x.fillText(s, 200, 330, 380); });
  const calMT = (s) => ctex(400, 420, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 400, 420); x.fillStyle = '#3ad6ff'; x.fillRect(0, 0, 400, 110); x.fillStyle = '#0b1220'; x.font = `400 70px ${FF}`; x.textAlign = 'center'; x.fillText('MES', 200, 82); x.font = `400 220px ${FF}`; x.fillText(s, 200, 340); });
  const rays = (par, n, x0, w) => { const out = []; for (let i = 0; i < n; i++) { const r = plane(.9 + (i % 3) * .5, 14, ctex(4, 128, (x) => { const g = x.createLinearGradient(0, 0, 0, 128); g.addColorStop(0, 'rgba(160,235,255,.55)'); g.addColorStop(1, 'rgba(160,235,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 4, 128); }), x0 + i * w / n, 0, -3 - (i % 3), par, { transparent: true, depthWrite: false }); r.rotation.z = .25; out.push(r); } return out; };

  // ================= A. GANCHO (x=0): abismo azul, submarino nuclear con reactor, tucán con casco, bomba tachada
  const A = grp(0, 0, 0, scene); let nA, tucA, bombA, raysA, bubA = [], medA; {
    const fl = box(60, .5, 40, toon(0x0d3350), 0, -6.5, -8, A); for (let i = 0; i < 16; i++) { const r = sph(.4 + (i % 3) * .25, toon(0x1d4a66), -9 + i * 1.2, -6.2, -3 + (i % 5) * 1.6, A, 10); r.scale.y = .5; }
    for (let i = 0; i < 10; i++) { const k = grp(-8 + i * 1.8, -6.2, -4 + (i % 3) * 1.5, A); for (let j = 0; j < 4; j++) { const s = mesh(new T.CapsuleGeometry(.1, .55, 4, 8), toon(i % 2 ? 0x1f8a6a : 0x2fb08a), 0, .3 + j * .6, 0, k); s.rotation.z = .25 * Math.sin(j + i); } (A.userData.kelp = A.userData.kelp || []).push(k); }
    raysA = rays(A, 7, -7, 14); raysA.forEach((r) => r.position.y = 4);
    for (let i = 0; i < 30; i++) bubA.push(sph(.05 + (i % 3) * .04, glow(0xd8f6ff, { transparent: true, opacity: .6 }), (i * 1.37 % 12) - 6, 0, -1 - (i % 6) * .8, A, 6));
    nA = nsub(A, 1); nA.position.set(0, 0, 0); nA.rotation.y = -.5;
    tucA = toucan(nA, .45); tucA.position.set(.8, 2.1, 0); tucA.rotation.y = .9; { const hm = sph(.42, yel, 0, 1.78, .02, tucA.userData.b, 14); hm.scale.set(1, .6, 1); box(.5, .1, .35, yel, 0, 1.6, .3, tucA.userData.b); }
    bombA = bombX(A, .8); bombA.position.set(1.7, 1.2, 2.4);
    anchor('nA', nA, -.6, 1.0, 0); anchor('bA', bombA, 0, 0, 0); anchor('tA', tucA, 0, 2.2, 0); }

  // ================= B. CANCHA (x=500): cancha de 105 m y submarino de 100 m (1 u = 10 m)
  const B = grp(500, 0, 0, scene); let nB, wB, tapeB; {
    const gr = mesh(new T.PlaneGeometry(120, 120), toon(0x4fa85a), 0, -.02, -20, B); gr.rotation.x = -Math.PI / 2;
    const fT = ctex(1050, 680, (x, w, h) => { for (let i = 0; i < 10; i++) { x.fillStyle = i % 2 ? '#3f9e4e' : '#4cb35b'; x.fillRect(i * 105, 0, 105, h); } x.strokeStyle = '#fff'; x.lineWidth = 8; x.strokeRect(8, 8, w - 16, h - 16); x.beginPath(); x.moveTo(w / 2, 8); x.lineTo(w / 2, h - 8); x.stroke(); x.beginPath(); x.arc(w / 2, h / 2, 92, 0, 7); x.stroke(); x.strokeRect(8, h / 2 - 200, 165, 400); x.strokeRect(w - 173, h / 2 - 200, 165, 400); });
    const f = plane(10.5, 6.8, fT, 0, .01, 0, B); f.rotation.x = -Math.PI / 2; f.receiveShadow = true;
    for (const q of [-1, 1]) { const gl = grp(q * 5.25, 0, 0, B); for (const z of [-.37, .37]) cyl(.04, .04, .25, white, 0, .12, z, gl, 6); const cb = cyl(.04, .04, .74, white, 0, .25, 0, gl, 6); cb.rotation.x = Math.PI / 2; }
    nB = nsub(B, 10 / 8.1); nB.position.set(0, .95, 5.6);
    tapeB = grp(0, .1, 4.2, B); { const tp = box(10, .06, .35, yel, 0, 0, 0, tapeB); for (let i = 0; i <= 10; i++) box(.05, .07, .36, ink, -5 + i, .02, 0, tapeB); tapeB.userData.tp = tp; }
    wB = grp(3.2, 0, 1.2, B); { const wg = mesh(new T.CylinderGeometry(1.0, 1.5, 1.6, 6), toon(0x2b3038), 0, .8, 0, wB); box(.8, .3, .3, toon(0x2b3038), 0, 1.75, 0, wB); plane(2.2, .8, word(520, 190, '6.000 t', null, '#ffd21f', 150), 0, .8, 1.32, wB, { transparent: true }); }
    anchor('nB', nB, 0, 1.4, 0); anchor('fB', B, 0, 0, 0); anchor('wB', wB, 0, 2.2, 0); }

  // ================= C. BATERÍAS (x=1000): mar en corte: común sube a cargar, nuclear se queda abajo meses
  const C = grp(1000, 0, 0, scene); let cmC, batC, nC, calC = [], calTx = [], bubC = []; {
    const Wd = 9, Dp = 8, Z = 4;
    mesh(new T.BoxGeometry(Wd, Dp, Z), lam(0x1f86c8, { transparent: true, opacity: .5, depthWrite: false }), 0, -Dp / 2, 0, C, false);
    mesh(new T.PlaneGeometry(Wd, Dp), basic({ map: skT('#3fb3e8', '#1a6aa8', '#06223f') }), 0, -Dp / 2, -Z / 2 + .02, C, false);
    const top = mesh(new T.PlaneGeometry(Wd, Z, 30, 10), lam(0x5cc6f2, { transparent: true, opacity: .85 }), 0, 0, 0, C, false); top.rotation.x = -Math.PI / 2; C.userData.top = top;
    box(Wd, .4, Z, sand, 0, -Dp - .2, 0, C); for (const q of [-1, 1]) box(.16, Dp + .4, .16, ink, q * Wd / 2, -Dp / 2 + .1, Z / 2, C);
    cmC = sub(C, .62, { band: grn, band2: yel, flag: 'BR', len: 3.2, r: .55 }); cmC.position.set(-2.2, -5, .6); { const sn = cyl(.05, .05, 1.6, steel, .25, 1.6, 0, cmC, 6); cmC.userData.sn = sn; }
    batC = battery(C); batC.position.set(-.3, -1.3, 1.4); batC.scale.setScalar(.7);
    nC = nsub(C, .56); nC.position.set(1.9, -5.6, .6); nC.rotation.y = -.35;
    const cg = grp(1.9, -2.6, 1.2, C); for (let i = 0; i < 6; i++) { const tx = calMT(String(i + 1)); calTx.push(tx); const pg = plane(1.5, 1.6, tx, 0, 0, i * -.01, cg, { transparent: false }); calC.push(pg); } C.userData.cg = cg;
    anchor('cmC', cmC, 0, 1.0, 0); anchor('bC', batC, 0, 1.1, 0); anchor('nC', nC, 0, 1.2, 0); anchor('calC', cg, 0, 1.1, 0); }

  // ================= D. REACTOR (x=1500): taller, 3 anillos de casco con grúa francesa, reactor brasileño con candado
  const D = grp(1500, 0, 0, scene); let ringsD = [], reacD, lockD, craneD, coreD; {
    const fl = mesh(new T.PlaneGeometry(70, 70), toon(0x59606c), 0, 0, -10, D); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 8; i++) box(.15, .02, 30, toon(0xffcc00), -10 + i * 3, .02, -5, D);
    box(60, 20, .5, toon(0x3a4452), 0, 10, -14, D);
    for (let i = 0; i < 3; i++) { const rg = grp([-2.6, 2.6, 4.6][i], 1.5, 0, D); const c = mesh(new T.CylinderGeometry(1.3, 1.3, 1.6, 28), toon(0x6a7e96), 0, 0, 0, rg); c.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const rr = mesh(new T.TorusGeometry(1.3, .08, 8, 30), steel, q * .8, 0, 0, rg); rr.rotation.y = Math.PI / 2; } ringsD.push(rg); }
    reacD = grp(0, 0, 0, D); { box(2.4, .4, 2.4, toon(0x3b4552), 0, .2, 0, reacD); const v = cyl(.8, .8, 2.2, toon(0xdfe6ee), 0, 1.5, 0, reacD, 24); cyl(.85, .85, .2, yel, 0, 2.6, 0, reacD, 24); coreD = sph(.5, cher, 0, 1.5, .62, reacD, 16); coreD.scale.set(1, 1.3, .3); sph(.9, cherT, 0, 1.5, .4, reacD, 16); flagOn(reacD, 'BR', 1.1, .4, .6, .55); }
    lockD = grp(0, 1.5, 1.05, reacD); { const lb = box(.9, .75, .3, gold, 0, 0, 0, lockD); const sh = mesh(new T.TorusGeometry(.3, .08, 8, 20, Math.PI), steel, 0, .38, 0, lockD); sph(.08, ink, 0, 0, .16, lockD, 8); }
    craneD = grp(0, 0, -3, D); { for (const q of [-1, 1]) box(.5, 8, .5, toon(0x0055a4), q * 6, 4, 0, craneD); box(13, .6, .6, toon(0x0055a4), 0, 8, 0, craneD); const tr = grp(4.6, 7.6, 1.5, craneD); box(1, .6, 1, white, 0, 0, 0, tr); const cb = cyl(.04, .04, 4.6, ink, 0, -2.3, 0, tr, 6); craneD.userData.tr = tr; craneD.userData.cb = cb; flagOn(craneD, 'FR', -6, 8.2, 0, .9); }
    flagOn(D, 'BR', -5.2, 0, 2, 1);
    anchor('rD', reacD, 0, 3.0, 0); anchor('lD', lockD, 0, .6, 0); anchor('cD', ringsD[2], 0, 1.6, 0); anchor('r0D', ringsD[0], 0, 1.6, 0); }

  // ================= E. URANIO (x=2000): tres tubos que se llenan: 0,7 · 19 · 90
  const E = grp(2000, 0, 0, scene); let tubesE = [], bombE, nE; {
    const fl = mesh(new T.PlaneGeometry(60, 60), toon(0x1b2638), 0, 0, -10, E); fl.rotation.x = -Math.PI / 2; box(60, 20, .4, toon(0x22324a), 0, 10, -8, E);
    for (let i = 0; i < 6; i++) { const g = plane(1.6, 1.6, ctex(128, 128, (x) => { x.strokeStyle = 'rgba(58,214,255,.35)'; x.lineWidth = 6; x.strokeRect(6, 6, 116, 116); }), -6 + i * 2.4, 6, -7.7, E, { transparent: true }); }
    box(8, .3, 3, toon(0xdfe6ee), 0, 1.4, 0, E); for (const [x, z] of [[-3.7, -1.3], [3.7, -1.3], [-3.7, 1.3], [3.7, 1.3]]) box(.2, 1.4, .2, steel2, x, .7, z, E);
    const H = [5.6 * .007, 5.6 * .19, 5.6 * .9], cols = [0x8fd3a0, CH, 0xff3b4a];
    for (let i = 0; i < 3; i++) { const g = grp(-2.4 + i * 2.4, 1.55, 0, E); const gl = cyl(.55, .55, 5.8, lam(0xdff6ff, { transparent: true, opacity: .22, depthWrite: false }), 0, 2.9, 0, g, 24); cyl(.6, .6, .15, steel, 0, .07, 0, g, 24); const lq = cyl(.48, .48, 1, glow(cols[i]), 0, .5, 0, g, 24); g.userData = { lq, H: Math.max(.08, H[i]) }; for (let k = 1; k < 6; k++) box(.3, .03, .03, white, .55, k, .3, g); tubesE.push(g); }
    bombE = bombX(E, .6); bombE.position.set(2.4, 8.2, .3);
    nE = nsub(tubesE[1], .2); nE.position.set(0, 4.0, .9);
    tubesE.forEach((g, i) => anchor('t' + i + 'E', g, 0, 6.2, 0)); anchor('bE', bombE, 0, 0, 0); }

  // ================= F. 2038 (x=2500): tortuga con el submarino en la espalda, chanchito vacío, almanaque
  const F = grp(2500, 0, 0, scene); let turF, pigF, coinsF = [], calF, calTxF = [], testF; {
    const sd = mesh(new T.PlaneGeometry(80, 80), toon(0xf0d79a), 0, 0, -10, F); sd.rotation.x = -Math.PI / 2; const sea = mesh(new T.PlaneGeometry(80, 30), toon(0x2f8fd0), 0, .02, -26, F); sea.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 5; i++) { const p = grp(-9 + i * 4.5, 0, -8 - (i % 2) * 3, F); cyl(.15, .25, 4, wood, 0, 2, 0, p, 8); for (let j = 0; j < 5; j++) { const l = box(2.2, .06, .5, grn, 1, 4, 0, grp(0, 0, 0, p)); l.parent.rotation.y = j * 1.25; l.rotation.z = -.35; } }
    turF = turtle(F, 1); turF.position.set(-1, 0, 1);
    const ms = nsub(turF, .33); ms.position.set(0, 1.75, 0); turF.userData.ms = ms;
    pigF = piggy(F, .8); pigF.position.set(1.9, 0, -1.2); pigF.rotation.y = -.6;
    for (let i = 0; i < 8; i++) { const c = cyl(.25, .25, .07, gold, 2.4, 0, -1.2, F, 14); c.rotation.x = Math.PI / 2; coinsF.push(c); }
    calF = grp(-2.3, 3.6, -1.5, F); box(2.1, 2.3, .15, white, 0, 0, -.1, calF); for (let i = 0; i < 12; i++) { const tx = calT(String(2027 + i)); calTxF.push(plane(2.0, 2.1, tx, 0, 0, .01 + (11 - i) * .004, calF)); }
    testF = grp(3.4, 0, 1.6, F); { const w = box(.25, 1.6, .25, steel, 0, .8, 0, testF); const hd = box(.8, .3, .3, steel, 0, 1.6, 0, testF); testF.rotation.z = .4; }
    anchor('tF', turF, 0, 3.0, 0); anchor('pF', pigF, 0, 2.6, 0); anchor('cF', calF, 0, 1.3, 0); }

  // ================= G. MAR (x=3000): barcos de carga, escudo BR, águila en una boya
  const G = grp(3000, 0, 0, scene); let shipsG = [], shG, eaG, buoyG, bubbleG; {
    const sea = mesh(new T.PlaneGeometry(120, 120, 50, 50), toon(0x1f7fc0), 0, 0, -30, G); sea.rotation.x = -Math.PI / 2; G.userData.sea = sea;
    for (let i = 0; i < 4; i++) { const s = grp(0, 0, -6 - i * 3.5, G); box(3, .8, 1, toon(0x2b3a55), 0, .3, 0, s); const bw = mesh(new T.ConeGeometry(.5, 1, 4), toon(0x2b3a55), 1.95, .3, 0, s); bw.rotation.z = -Math.PI / 2; for (let k = 0; k < 4; k++) box(.6, .5, .8, toon([0xd8343f, 0xffd21f, 0x009c3b, 0xff8a1f][(i + k) % 4]), -1 + k * .6, .95, 0, s); box(.5, .8, .8, white, -1.3, 1.1, 0, s); s.userData.x0 = -12 + i * 7; shipsG.push(s); }
    shG = grp(-.7, 2.0, 1.6, G); { const s = mesh(new T.CylinderGeometry(1.3, 1.3, .25, 6), grn, 0, 0, 0, shG); s.rotation.x = Math.PI / 2; s.scale.set(1, 1, 1.25); const d = mesh(new T.CylinderGeometry(.8, .8, .28, 4), yel, 0, 0, .02, shG); d.rotation.x = Math.PI / 2; d.scale.set(1.2, 1, .8); const c = cyl(.42, .42, .3, toon(0x002776), 0, 0, .05, shG, 20); c.rotation.x = Math.PI / 2; }
    buoyG = grp(2.2, 0, 1.2, G); { cyl(.9, 1.1, 1.0, red, 0, .3, 0, buoyG, 18); cyl(.95, .95, .2, white, 0, .6, 0, buoyG, 18); eaG = eagle(buoyG, .62); eaG.position.set(0, .8, 0); eaG.rotation.y = Math.PI * .85; flagOn(buoyG, 'US', -.7, .8, -.2, .4); }
    bubbleG = plane(2.6, 1.3, word(520, 260, '¿HMM…?', '#ffffff', '#151a26', 130, '#151a26'), 2.0, 3.3, 1.4, G, { transparent: true });
    anchor('sG', shG, 0, 1.4, 0); anchor('eG', buoyG, 0, 2.6, 0); anchor('shipG', shipsG[0], 0, 1.4, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  const waveTop = (m, t, amp = .12) => { const a = m.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i); a.setZ(i, amp * Math.sin(x * .9 + t * 2) + amp * .6 * Math.sin(y * 1.3 - t * 1.6)); } a.needsUpdate = true; };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 26, 16); sun.target.position.set(sx, 0, 0); hemi.intensity = [1.0, 1.5, 1.45, 1.2, 1.1, 1.4, 1.5][id];
    if (A.visible) { A.userData.kelp.forEach((k, i) => { k.rotation.z = .12 * Math.sin(t * 1.5 + i); }); raysA.forEach((r, i) => { r.material.opacity = .5 + .3 * Math.sin(t * 1.2 + i); });
      bubA.forEach((b, i) => { b.position.y = ((t * .5 + i * .37) % 9) - 5; });
      nA.position.x = mix(-.5, .9, cl(t / 8)) ; nA.position.y = .1 * Math.sin(t * 1.1); nA.rotation.y = -.5 + .12 * Math.sin(t * .5); nA.rotation.z = .04 * Math.sin(t * .8);
      nAnim(nA, t, t < P.nuc ? .45 : 1); tAnim(tucA, t, { flap: (t > P.prim && t < P.prim + 1.2) || t > P.segu, jump: t > P.segu ? 1 : 0, look: -.3 });
      popS(bombA, t, P.sinb, .8); bombA.rotation.z = .15 * Math.sin(t * 2); bombA.position.y = 1.2 + .1 * Math.sin(t * 1.6); if (t > P.segu - 8) bombA.visible = false; }
    if (B.visible) { const v = t - P.cien; nB.position.y = .95 + Math.max(0, 6 * (1 - ease(cl(v / 1.1)))); nB.rotation.z = .0; nAnim(nB, t, 1);
      tapeB.scale.x = Math.max(.01, ease(cl((t - P.cien - .2) / 1.2))); tapeB.position.x = -5 + 5 * tapeB.scale.x;
      const w = t - P.seis; wB.visible = w > 0; wB.position.y = Math.max(0, 7 * (1 - cl(w / .35)) ** 2) + .15 * land(w - .35); }
    if (C.visible) { waveTop(C.userData.top, t);
      const bv = t - P.com; cmC.position.y = mix(-5, -.55, ease(cl(bv / 1.2))) + .05 * Math.sin(t * 2); spin(cmC, t);
      batC.visible = t > P.bat - .2; batC.scale.setScalar(.7 * Math.max(.01, damp(t - P.bat + .2, 11, 5))); batC.userData.cells.forEach((c, i) => { c.visible = ((t - P.bat) * 2.5) % 5 > i; });
      nC.position.y = -5.6 + .12 * Math.sin(t * 1.2); nAnim(nC, t, 1);
      const cv = t - P.este; C.userData.cg.visible = cv > 0; C.userData.cg.scale.setScalar(Math.max(.01, damp(cv, 11, 5)));
      calC.forEach((pg, i) => { const k = cv - .3 - i * .28; pg.visible = k < .25; pg.position.z = -i * .01; pg.position.y = k > 0 ? 2.5 * ease(cl(k / .25)) : 0; pg.rotation.x = k > 0 ? -1.2 * cl(k / .25) : 0; }); calC[5].visible = true; calC[5].position.y = 0; calC[5].rotation.x = 0; }
    if (D.visible) { const tr = craneD.userData.tr; const fv = t - P.fra;
      tr.position.x = fv < 0 ? 4.6 : mix(4.6, 2.6, ease(cl(fv / .8)));
      const r2 = ringsD[2]; r2.position.x = tr.position.x; r2.position.y = fv < 0 ? 5.0 + .1 * Math.sin(t * 2) : mix(5.0, 1.5, ease(cl((fv - .8) / .6)));
      craneD.userData.cb.scale.y = (7.6 - r2.position.y - 1.3) / 4.6; craneD.userData.cb.position.y = -(7.6 - r2.position.y - 1.3) / 2;
      ringsD[0].position.x = -2.6 + .0; ringsD[1].position.x = t > P.barc ? mix(4.6, 2.6 - 1.7, 0) : 4.6; ringsD[1].visible = false;
      coreD.scale.set(1 + .12 * Math.sin(t * 9), 1.3, .3); popS(lockD, t, P.nonu, 1); lockD.rotation.z = t > P.nonu ? .12 * land(t - P.nonu) * 3 : 0; }
    if (E.visible) { tubesE.forEach((g, i) => { const k = [P.ura + .3, P.d19, P.n90 - .5][i]; const u = ease(cl((t - k) / 1.1)); const h = Math.max(.02, g.userData.H * u); g.userData.lq.scale.y = h; g.userData.lq.position.y = h / 2 + .15; });
      nE.visible = t > P.d19; nE.position.y = .3 + Math.max(.02, tubesE[1].userData.H * ease(cl((t - P.d19) / 1.1))) + .15; nAnim(nE, t, 1); nE.rotation.y = t * .8;
      popS(bombE, t, P.bom, .6); bombE.rotation.z = .15 * Math.sin(t * 2); }
    if (F.visible) { turF.position.x = -1 + .25 * (t - P.loco); turF.userData.legs.forEach((l, i) => { l.rotation.z = .35 * Math.sin(t * 5 + i * 1.6); }); turF.userData.hd.rotation.y = .2 * Math.sin(t * 1.5); nAnim(turF.userData.ms, t, 1);
      const pv = t - P.plat; pigF.rotation.z = pv > 0 ? -.9 * ease(cl(pv / .4)) : 0; pigF.position.y = pv > 0 ? .3 * ease(cl(pv / .4)) : 0;
      coinsF.forEach((c, i) => { const k = pv - .3 - i * .08; c.visible = k > 0; c.position.set(2.4 + 1.2 + i * .12 - 1.2 * (1 - cl(k / .4)), Math.max(.05, 1.6 - 4 * k * k) , -1.0 + (i % 3) * .3); });
      testF.visible = t > P.pru; testF.rotation.z = .4 + .4 * Math.sin(t * 6);
      const hv = t - P.atr; calTxF.forEach((pg, i) => { const k = hv - i * .22; pg.visible = i === 11 || k < .2; pg.position.y = k > 0 && i < 11 ? 2.5 * ease(cl(k / .2)) : 0; pg.rotation.x = k > 0 && i < 11 ? -1.2 * cl(k / .2) : 0; }); }
    if (G.visible) { waveTop(G.userData.sea, t * .6, .08); shipsG.forEach((s, i) => { s.position.x = s.userData.x0 + t * 1.2 % 30; s.position.y = .05 * Math.sin(t * 2 + i); });
      popS(shG, t, P.mar6 - .3, 1); shG.rotation.y = .3 * Math.sin(t * .9); buoyG.position.y = .1 * Math.sin(t * 1.7); buoyG.rotation.z = .05 * Math.sin(t * 1.3);
      eAnim(eaG, t, { look: t > P.pres ? .5 : 0, flap: t > P.eeuu ? 1 : 0 }); popS(bubbleG, t, P.pres, 1); }
  } };
}
