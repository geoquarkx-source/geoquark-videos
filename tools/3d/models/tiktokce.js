// La sed de la IA, PARTE 2 (reel 27/12/2026): el centro de datos de la dueña de TikTok en Caucaia/Pecém (Ceará, Brasil). Siete decorados (x = 0/500/.../3000).
//  GANCHO (0): dunas, centro de datos TIKTOK con banderas BR/CN, carpincho vaqueiro con balde vacío, pared de 21 calendarios (16 SEQUÍA), molinos
//  PECÉM (500): mar, puerto con grúas y barco, 5 centros de datos que suben, molinos, jangada, pin
//  PERMISO (1000): 1 tanque 20.000 L contra 7 tanques que saltan + documento PERMISO con sello 144.000
//  COMUNIDAD (1500): casitas con cisternas de placa que se vacían, camión cisterna que llega, mandacarus
//  POSTURAS (2000): tanque gigante MÁXIMO con anillo punteado vs. pozo con 3 cajas de agua azules
//  CHIPS (2500): aduana con águila (EE.UU.) y candado LICENCIA, cajón de chips, bancos con pila de monedas y señal de PAUSA
//  CIERRE (3000): balanza PROGRESO vs. RIESGO, carpincho con ?
// Reusables nuevos: capy() vaqueiro, turbine() molino eólico, mandacaru(), dune(), jangada(), cistern(), house(), truck() cisterna, caixa(), chip(), bank(), padlock(), calT2().
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f)), eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par, sh) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par, sh), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.08); x.fillStyle = 'rgba(255,250,240,.92)'; x.fillRect(-300, -130, 600, 260); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-290, -120, 580, 240); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 130px ${FF}`; x.fillText(l1, 0, l2 ? 28 : 50, 540); if (l2) { x.font = `400 60px ${FF}`; x.fillText(l2, 0, 98, 520); } });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const SK = [skT('#4f6fb8', '#a9c4e8', '#f6e2c8'), skT('#d9883a', '#f5c27a', '#fff0d0'), skT('#2a2f52', '#4b4f86', '#8f86c2'), skT('#58b8e8', '#bfe8fb', '#f4fcff'), skT('#5a3b6e', '#b0708a', '#f4b98a'), skT('#3f8fb0', '#a8dccf', '#effbe9'), skT('#26336b', '#6a6fb8', '#e8b6c8')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0x8a7a70, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xd8343f), gold = toon(0xffc81e), cel = toon(0x4aa3e8), cel2 = toon(0x2a6fb8), water = toon(0x2f9be8), steel = toon(0xc6d1dc), steel2 = toon(0x7c8899), concrete = toon(0xe3e6ea), concrete2 = toon(0xb6bcc4), dark = toon(0x1c2a33), green = toon(0x2e9e5b), terra = toon(0xc98a5a), terra2 = toon(0x9c6440), wood = toon(0xa9683a), wood2 = toon(0x6d4326), copper = toon(0xd9824a), violet = toon(0x6a4fa0), robe = toon(0x23283a), skin = toon(0xf0c8a0), snowM = toon(0xf4f8fb), rock = toon(0x8a7f8f), rock2 = toon(0x6b6275), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518), diesel = toon(0xe8b21e), reed = toon(0x6f8f3a);
  const ledG = basic({ color: 0x3dffb0 }), ledB = basic({ color: 0x5ac8ff }), ledO = basic({ color: 0x163a30 });
  const FL = {
    BR: ctex(270, 180, (x) => { x.fillStyle = '#119b48'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd91f'; x.beginPath(); x.moveTo(135, 18); x.lineTo(250, 90); x.lineTo(135, 162); x.lineTo(20, 90); x.fill(); x.fillStyle = '#1b3f9c'; x.beginPath(); x.arc(135, 90, 40, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.arc(125, 135, 55, -2.1, -.75); x.stroke(); }),
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    CN: ctex(270, 180, (x) => { x.fillStyle = '#de2910'; x.fillRect(0, 0, 270, 180); star(x, 45, 45, 27, '#ffde00'); [[90, 18], [108, 36], [108, 63], [90, 81]].forEach(([a, b]) => star(x, a, b, 9, '#ffde00')); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  // paleta "cajú y jade"
  const caju = toon(0xe8483a), cajuY = toon(0xffc22e), jade = toon(0x1fb58f), cob = toon(0x1f3fa8), sand = toon(0xf2cf8a), sand2 = toon(0xd9a95e), fur = toon(0x9a6a40), fur2 = toon(0x6e4728), oli = toon(0x23336f), oli2 = toon(0x16224d), cactus = toon(0x4f9a5a), cactus2 = toon(0x2f7040), blueT = toon(0x2b7de0), clay = toon(0xd27a4a), roofM = toon(0xc0502f);
  const cone = (r, h, m, x, y, z, par, n = 7) => mesh(new T.ConeGeometry(r, h, n), m, x, y, z, par);
  // ---- carpincho (Brasil) con sombrero de cuero de vaqueiro y pañuelo jade
  function capy(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = mesh(new T.CapsuleGeometry(.5, .5, 8, 18), fur, 0, .85, 0, g); bd.scale.set(1.05, 1, .95); const be = sph(.38, toon(0xc79a6a), 0, .75, .22, g, 16); be.scale.set(1, 1.1, .55);
    const sc = mesh(new T.TorusGeometry(.42, .09, 8, 18), jade, 0, 1.32, .05, g); sc.rotation.x = Math.PI / 2; const kn = cone(.16, .3, jade, 0, 1.15, .48, g, 8); kn.rotation.x = Math.PI;
    for (const q of [-1, 1]) cyl(.15, .17, .38, fur2, q * .24, .17, 0, g, 12);
    const h = grp(0, 1.68, .05, g); const hd = mesh(new T.CapsuleGeometry(.36, .36, 8, 18), fur, 0, 0, .1, h); hd.rotation.x = Math.PI / 2 - .15; hd.scale.set(1.08, 1, .95);
    const sn = sph(.3, fur2, 0, -.06, .52, h, 16); sn.scale.set(1.05, .75, .7); for (const q of [-1, 1]) { sph(.045, ink, q * .1, -.02, .73, h, 8); const ea = sph(.11, fur2, q * .3, .34, -.12, h, 10); ea.scale.set(1, .8, .5); }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .25, .16, .3, h); sph(.08, white, 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); }
    const hat = grp(0, .4, -.02, h); const br = cyl(.62, .62, .06, toon(0x8a5a2a), 0, 0, 0, hat, 22); const cr = mesh(new T.SphereGeometry(.34, 18, 10, 0, 6.2832, 0, 1.6), toon(0xa86a32), 0, .02, 0, hat); for (const q of [-1, 1]) { const f = box(.5, .2, .04, toon(0x8a5a2a), q * .42, .12, 0, hat); f.rotation.z = q * .5; } cyl(.35, .35, .07, cajuY, 0, .07, 0, hat, 20);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .52, 1.2, 0, g); mesh(new T.CapsuleGeometry(.13, .4, 4, 10), fur2, 0, -.27, 0, a); return a; });
    u.hand = grp(0, -.6, .1, u.ar[1]); Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const cAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.15, 2.6, o.up || 0) + .35 * (o.cheer || 0) * Math.sin(t * 14 + i * 3)); a.rotation.x = o.hold && i ? -1.1 : 0; }); u.h.rotation.z = .1 * Math.sin(t * 4) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); g.position.y = (o.jump || 0) * .35 * hop(t, 8); };
  function bucket(par) { const g = grp(0, 0, 0, par); mesh(new T.CylinderGeometry(.24, .18, .36, 14, 1, true), toon(0x2b7de0, { side: T.DoubleSide }), 0, 0, 0, g); cyl(.18, .18, .02, toon(0x1a4f9a), 0, -.17, 0, g, 14); const hl = mesh(new T.TorusGeometry(.24, .02, 4, 16, Math.PI), steel2, 0, .18, 0, g); return g; }
  // ---- águila (EE.UU.) con gorra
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
  // ---- molino eólico (Ceará = viento)
  const rotors = [];
  function turbine(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.12, .28, 9, white, 0, 4.5, 0, g, 14); box(.5, .45, 1.2, white, 0, 9.1, .1, g); const r = grp(0, 9.1, .75, g); sph(.22, white, 0, 0, 0, r, 12); for (let k = 0; k < 3; k++) { const b = grp(0, 0, 0, r); b.rotation.z = k * 2.094; const bl = box(.3, 4.2, .06, white, 0, 2.2, 0, b); bl.scale.x = .8; box(.31, .5, .07, caju, 0, 4.0, 0, b, false); } r.userData.sp = .9 + Math.random() * .3; rotors.push(r); return g; }
  // ---- mandacaru (cacto)
  function mandacaru(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.32, .36, 3.2, cactus, 0, 1.6, 0, g, 10); sph(.32, cactus, 0, 3.2, 0, g, 10); for (const [q, y, h] of [[-1, 1.2, 1.4], [1, 1.7, 1.1]]) { const a = grp(q * .32, y, 0, g); const hz = cyl(.2, .2, .6, cactus2, q * .28, 0, 0, a, 8); hz.rotation.z = Math.PI / 2; cyl(.22, .22, h, cactus, q * .58, h / 2, 0, a, 8); sph(.22, cactus, q * .58, h, 0, a, 8); } for (let i = 0; i < 3; i++) sph(.1, toon(0xff6fae), .1 * i - .1, 3.48, .05, g, 8); return g; }
  // ---- duna
  const dune = (par, x, z, r, h, m = sand) => { const d = mesh(new T.SphereGeometry(r, 20, 10, 0, 6.2832, 0, Math.PI / 2), m, x, 0, z, par, false); d.scale.y = h / r; d.receiveShadow = true; return d; };
  // ---- jangada (balsa con vela triangular)
  function jangada(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); for (let i = 0; i < 5; i++) { const l = cyl(.14, .14, 3.4, wood, 0, .1, -.56 + i * .28, g, 8); l.rotation.z = Math.PI / 2; } cyl(.05, .05, 3.6, wood2, .2, 1.9, 0, g, 6); const sg = new T.BufferGeometry(); sg.setAttribute('position', new T.Float32BufferAttribute([.25, .4, 0, .25, 3.6, 0, -1.8, .5, 0], 3)); sg.computeVertexNormals(); mesh(sg, toon(0xfff4dc, { side: T.DoubleSide }), 0, 0, 0, g); return g; }
  // ---- cisterna de placa (Nordeste) con tapa
  function cistern(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(1.1, 1.15, 1.3, toon(0xf2f0ea), 0, .65, 0, g, 24); const lid = mesh(new T.ConeGeometry(1.15, .45, 24), toon(0xdedad0), 0, 1.52, 0, g); box(.5, .12, .5, steel2, 0, 1.78, 0, g); const lv = cyl(1.02, 1.02, .05, basic({ color: 0x3aa0ff }), 0, .1, 1.08, g, 4); lv.visible = false; const gauge = box(.18, 1.1, .04, toon(0x1a2a3a), .65, .65, 1.02, g, false); const fill = box(.14, .2, .05, basic({ color: 0x3aa0ff }), .65, .2, 1.04, g, false); g.userData.fill = fill; return g; }
  // ---- casita con techo a dos aguas
  function house(par, s = 1, c = 0xf4e3b8) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.2, 1.6, 1.8, toon(c), 0, .8, 0, g); const rf = mesh(new T.CylinderGeometry(1.4, 1.4, 2.4, 3, 1), roofM, 0, 1.95, 0, g); rf.rotation.z = Math.PI / 2; rf.rotation.y = Math.PI / 2; rf.scale.set(1, .55, 1); rf.rotation.set(0, 0, Math.PI / 2); rf.scale.set(.5, 1.05, .85); box(.5, .9, .05, wood2, -.4, .45, .92, g); box(.45, .4, .05, toon(0x7fc4ff), .5, 1.0, .92, g); return g; }
  // ---- camión cisterna
  function truck(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(1.3, 1.3, 1.5, caju, 1.9, .95, 0, g); box(.06, .55, 1.3, toon(0x9fdcff), 2.56, 1.2, 0, g); box(3.6, .25, 1.4, dark, -.3, .35, 0, g); const tk = cyl(.75, .75, 3.0, steel, -.5, 1.2, 0, g, 22); tk.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const b = cyl(.78, .78, .1, blueT, -.5 + q * 1.3, 1.2, 0, g, 22); b.rotation.z = Math.PI / 2; } plane(2.0, .55, word(600, 170, 'AGUA', null, '#1f3fa8', 130), -.5, 1.25, .77, g, { transparent: true }); g.userData.wh = []; for (const [x, z] of [[1.9, .72], [1.9, -.72], [-1.2, .72], [-1.2, -.72], [-.3, .72], [-.3, -.72]]) { const w = cyl(.38, .38, .25, ink, x, .38, z, g, 16); w.rotation.x = Math.PI / 2; g.userData.wh.push(w); } return g; }
  // ---- caja de agua azul (tanque de casa de 1.000 L)
  function caixa(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.55, .45, .8, blueT, 0, .4, 0, g, 22); cyl(.6, .6, .12, toon(0x1a5fc0), 0, .85, 0, g, 22); return g; }
  // ---- chip de juguete
  const chipT = ctex(256, 256, (x) => { x.fillStyle = '#20262e'; x.fillRect(0, 0, 256, 256); x.strokeStyle = '#ffc22e'; x.lineWidth = 6; x.strokeRect(40, 40, 176, 176); x.fillStyle = '#3a4452'; x.fillRect(70, 70, 116, 116); x.fillStyle = '#ffc22e'; x.font = `400 60px ${FF}`; x.textAlign = 'center'; x.fillText('IA', 128, 150); });
  function chip(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const b = box(1.4, .22, 1.4, dark, 0, .11, 0, g); const top = mesh(new T.PlaneGeometry(1.3, 1.3), basic({ map: chipT }), 0, .23, 0, g, false); top.rotation.x = -Math.PI / 2; for (let i = 0; i < 6; i++) for (const q of [-1, 1]) { box(.08, .06, .25, gold, -.55 + i * .22, .05, q * .8, g, false); box(.25, .06, .08, gold, q * .8, .05, -.55 + i * .22, g, false); } return g; }
  function padlock(par, s = 1, txt = ['LICENCIA']) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.2, 1.8, .8, gold, 0, 0, 0, g); const sh = mesh(new T.TorusGeometry(.7, .18, 10, 20, Math.PI), steel2, 0, .9, 0, g); plane(2.0, 1.4, word(500, 350, txt, '#e0303f', '#ffffff', 110), 0, 0, .41, g); sph(.12, dark, 0, -.55, .42, g, 8); g.userData.sh = sh; return g; }
  // ---- banco de juguete (frontón con columnas)
  function bank(par, s = 1, lab = 'BANCO') { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(3, .3, 2, concrete2, 0, .15, 0, g); box(2.8, 2.2, 1.6, concrete, 0, 1.4, -.1, g); for (let i = 0; i < 4; i++) cyl(.14, .14, 2.2, white, -1.05 + i * .7, 1.4, .8, g, 10); const pd = mesh(new T.CylinderGeometry(1.7, 1.7, 3.1, 3, 1), concrete2, 0, 2.85, .1, g); pd.rotation.set(0, 0, Math.PI / 2); pd.scale.set(.35, 1, .55); plane(1.8, .4, word(600, 140, lab, '#ffffff', '#15202e', 100), 0, 2.75, .97, g); return g; }
  // ---- calendario de un año (hoja con número)
  const calT = (y, bad) => ctex(200, 220, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 200, 220); x.fillStyle = bad ? '#e8483a' : '#1fb58f'; x.fillRect(0, 0, 200, 60); x.fillStyle = '#fff'; x.font = `400 44px ${FF}`; x.textAlign = 'center'; x.fillText(bad ? 'SEQUÍA' : 'OK', 100, 46); x.fillStyle = '#15202e'; x.font = `400 96px ${FF}`; x.fillText(String(y), 100, 170); x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(0, 200, 200, 20); });
  // ---- señal de pausa
  const pauseT = ctex(256, 256, (x) => { x.fillStyle = '#e8483a'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 14; x.stroke(); x.fillStyle = '#fff'; x.fillRect(80, 70, 34, 116); x.fillRect(142, 70, 34, 116); });
  const leds = [], fans = [];
  function dcBuild(par, o = {}) {
    const g = grp(0, 0, 0, par); const Wd = o.w || 9, Hd = 3.2, Dd = 5;
    box(Wd, Hd, Dd, concrete, 0, Hd / 2, 0, g); box(Wd + .2, .2, Dd + .2, concrete2, 0, Hd + .1, 0, g); box(Wd + .3, .25, Dd + .3, concrete2, 0, .12, 0, g);
    const nw = Math.floor(Wd / 1.1); for (let i = 0; i < nw; i++) { const x = -Wd / 2 + .75 + i * (Wd - 1.5) / (nw - 1); box(.7, 1.5, .05, dark, x, 1.5, Dd / 2 + .02, g, false); for (let k = 0; k < 5; k++) { const l = box(.1, .06, .04, ledG, x - .2 + (k % 3) * .2, 1.0 + k * .23, Dd / 2 + .05, g, false); l.userData.k = leds.length; leds.push(l); } }
    box(1.4, 2.1, .06, cel2, Wd / 2 - 1.2, 1.05, Dd / 2 + .03, g, false);
    plane(3.2, .7, word(900, 200, o.name || 'GOOGLE', '#ffffff', '#15202e', 140), -Wd / 2 + 2.3, Hd - .55, Dd / 2 + .05, g);
    const nf = o.fans === undefined ? 4 : o.fans; for (let i = 0; i < nf; i++) { const fg = grp(-Wd / 2 + 1.4 + i * (Wd - 2.8) / Math.max(1, nf - 1), Hd + .2, -.4, g); cyl(.75, .75, .5, steel2, 0, .25, 0, fg, 20); const bl = grp(0, .52, 0, fg); for (let k = 0; k < 4; k++) { const b = box(.6, .03, .18, dark, 0, 0, 0, bl, false); b.rotation.y = k * Math.PI / 2; b.position.set(Math.cos(k * Math.PI / 2) * .3, 0, -Math.sin(k * Math.PI / 2) * .3); b.rotation.x = .4; } cyl(.12, .12, .1, ink, 0, .54, 0, fg, 10); fans.push(bl); }
    return g;
  }
  // ---- caño con agua que viaja (bolitas que recorren una curva)
  const flows = [];
  function pipe(par, pts, r = .28, mat = cel) { const cv = new T.CatmullRomCurve3(pts.map((q) => new T.Vector3(...q))); mesh(new T.TubeGeometry(cv, 60, r, 12), mat, 0, 0, 0, par); const bl = []; for (let i = 0; i < 18; i++) { const b = sph(r * .75, basic({ color: 0x9fe3ff }), 0, 0, 0, par, 8); b.userData.k = i; bl.push(b); } const f = { cv, bl, on: 1, sp: .25 }; flows.push(f); return f; }
  const flowAnim = (f, t, on) => { f.bl.forEach((b) => { const k = b.userData.k, u = ((t * f.sp + k / f.bl.length) % 1 + 1) % 1; b.position.copy(f.cv.getPoint(u)); b.visible = on > 0; b.scale.setScalar(Math.max(.01, on)); }); };
  // tanque de agua elevado
  function tower(par, label = 'AGUA', s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); for (const [x, z] of [[-.8, -.8], [.8, -.8], [-.8, .8], [.8, .8]]) cyl(.08, .08, 3.4, steel2, x, 1.7, z, g, 8); const tk = cyl(1.3, 1.3, 1.8, cel, 0, 4.2, 0, g, 24); mesh(new T.ConeGeometry(1.4, .7, 24), cel2, 0, 5.45, 0, g); plane(2.2, .7, word(600, 190, label, '#ffffff', '#1d5fa8', 120), 0, 4.2, 1.32, g); return g; }
  // tanque cilíndrico con nivel de agua
  function tank(par, s = 1, c = 0x2f9be8) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); mesh(new T.CylinderGeometry(.9, .9, 2.2, 22, 1, true), toon(0xe8eef4, { side: T.DoubleSide, transparent: true, opacity: .55 }), 0, 1.1, 0, g); const w = cyl(.86, .86, 2.0, toon(c), 0, 1.0, 0, g, 22); cyl(.95, .95, .12, steel2, 0, 2.2, 0, g, 22); cyl(.95, .95, .12, steel2, 0, .06, 0, g, 22); g.userData.w = w; return g; }
  // piscina olímpica de juguete (50 × 25 m → 5 × 2,5)
  const laneT = ctex(512, 256, (x) => { x.fillStyle = '#2f9be8'; x.fillRect(0, 0, 512, 256); x.fillStyle = 'rgba(255,255,255,.18)'; for (let i = 0; i < 30; i++) x.fillRect((i * 97) % 512, (i * 53) % 256, 40, 6); for (let i = 1; i < 8; i++) { for (let k = 0; k < 20; k++) { x.fillStyle = k % 2 ? '#ffd23a' : '#e0303f'; x.fillRect(k * 26, i * 32 - 3, 26, 6); } } });
  function pool(par) { const g = grp(0, 0, 0, par); box(5.4, .5, 2.9, white, 0, .25, 0, g); const w = mesh(new T.PlaneGeometry(5, 2.5), basic({ map: laneT }), 0, .52, 0, g, false); w.rotation.x = -Math.PI / 2; for (let i = 0; i < 4; i++) box(.18, .7, .18, steel, -2.6 + i * .2 * 0, .6, 0, g, false).visible = false; for (const q of [-1, 1]) { const ld = grp(2.55 * q, .5, 1.0, g); cyl(.03, .03, .8, steel, -.12, .3, 0, ld, 6); cyl(.03, .03, .8, steel, .12, .3, 0, ld, 6); } g.userData.w = w; return g; }
  // canilla gigante
  function faucet(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(.5, 4.0, .5, steel, 0, 2.0, -.6, g); const arm = mesh(new T.TorusGeometry(.9, .18, 10, 20, Math.PI), steel, 0, 4.0, .3, g); arm.rotation.y = Math.PI / 2; cyl(.2, .2, .5, steel, 0, 3.75, 1.2, g, 14); const hd = grp(0, 4.3, -.6, g); cyl(.12, .12, .5, steel2, 0, .2, 0, hd, 10); box(.9, .14, .18, red, 0, .48, 0, hd); g.userData.hd = hd; anchor('canilla', g, 0, 3.4, 1.2); return g; }
  // humo
  const puff = (par, n = 10) => { const g = grp(0, 0, 0, par); g.userData.s = []; for (let i = 0; i < n; i++) { const s = mesh(new T.IcosahedronGeometry(1, 1), lam(0xeeeae2, { transparent: true, opacity: .9 }), 0, 0, 0, g, false); s.userData.k = i; g.userData.s.push(s); } return g; };
  const smokeAnim = (g, t) => g.userData.s.forEach((s) => { const k = s.userData.k, u = ((t * .35 + k / 10) % 1); s.position.set(Math.sin(k * 2.1) * .4 * u + u * 1.2, u * 4.5, Math.cos(k) * .3); s.scale.setScalar(.35 + u * .9); s.material.opacity = .9 * (1 - u); });
  // gente chiquita (multitud)
  const dm = new T.Matrix4(), dq = new T.Quaternion(), dv = new T.Vector3(), ds = new T.Vector3();
  const setI = (im, i, x, y, z, s, ry = 0) => { dq.setFromEuler(new T.Euler(0, ry, 0)); dm.compose(dv.set(x, y, z), dq, ds.set(s, s, s)); im.setMatrixAt(i, dm); };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffc81e'; x.fillText('?', 128, 228); });
  // suelo seco agrietado
  const crackT = ctex(512, 512, (x) => { x.fillStyle = '#d29a62'; x.fillRect(0, 0, 512, 512); x.strokeStyle = '#8a5530'; x.lineWidth = 5; let s = 7; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280; for (let i = 0; i < 46; i++) { let px = r() * 512, py = r() * 512; x.beginPath(); x.moveTo(px, py); for (let k = 0; k < 5; k++) { px += (r() - .5) * 120; py += (r() - .5) * 120; x.lineTo(px, py); } x.stroke(); } });
  crackT.wrapS = crackT.wrapT = T.RepeatWrapping; crackT.repeat.set(14, 14);
  const dryGround = (par) => { const g = mesh(new T.PlaneGeometry(260, 260), lam(0xffffff, { map: crackT }), 0, 0, -20, par, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; for (let i = 0; i < 8; i++) { const h = mesh(new T.SphereGeometry(6 + (i % 3) * 2, 12, 8), lam([0xb98a5a, 0xa97a4c, 0xc49a68][i % 3]), -40 + i * 11, -2, -40 - (i % 2) * 8, par, false); h.scale.y = .45; } };
  const grass = (par) => { const g = mesh(new T.PlaneGeometry(260, 260), lam(0x8fc46a), 0, 0, -20, par, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; };
  // ---- corte de suelo con napa (acuífero): caja de tierra con capas y una banda azul cuyo nivel baja
  const layT = ctex(512, 512, (x) => { const L = [['#8a5a3a', 0, 90], ['#a8744a', 90, 210], ['#7a6a5a', 210, 260], ['#2f8fd8', 260, 400], ['#5a4a42', 400, 512]]; L.forEach(([c, a, b]) => { x.fillStyle = c; x.fillRect(0, a, 512, b - a); }); x.fillStyle = 'rgba(255,255,255,.25)'; for (let i = 0; i < 160; i++) { const y = 262 + (i * 37) % 136, xx = (i * 97) % 512; x.beginPath(); x.arc(xx, y, 4 + i % 4, 0, 7); x.fill(); } x.fillStyle = 'rgba(0,0,0,.18)'; for (let i = 0; i < 90; i++) { const y = (i * 53) % 250, xx = (i * 71) % 512; x.beginPath(); x.arc(xx, y, 3 + i % 5, 0, 7); x.fill(); } });
  function aquifer(par, w = 7, h = 4, d = 3) { const g = grp(0, 0, 0, par); const m = [toon(0x8a5a3a), toon(0x8a5a3a), toon(0x6f9e4a), toon(0x5a4a42), lam(0xffffff, { map: layT }), toon(0x8a5a3a)]; const b = mesh(new T.BoxGeometry(w, h, d), m, 0, -h / 2, 0, g); const lv = box(w - .02, h * .27, .06, basic({ color: 0x3aa0ff }), 0, -h * .66, d / 2 + .03, g); lv.material = basic({ color: 0x3aa0ff, transparent: true, opacity: .55 }); g.userData.lv = lv; g.userData.h = h; return g; }
  // ---- personitas de juguete (jueces)
  function judge(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); mesh(new T.CapsuleGeometry(.42, .7, 6, 14), robe, 0, .9, 0, g); const h = grp(0, 1.85, 0, g); sph(.36, skin, 0, 0, 0, h, 18); for (const q of [-1, 1]) { sph(.06, ink, q * .13, .04, .32, h, 8); } box(.5, .06, .06, ink, 0, -.14, .33, h); const w = sph(.38, toon(0xf4f4f4), 0, .14, -.05, h, 14); w.scale.set(1.05, .8, 1); g.userData.h = h; return g; }
  function gavel(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const hd = cyl(.45, .45, 1.4, wood, 0, 0, 0, g, 20); hd.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const b = cyl(.47, .47, .12, gold, q * .5, 0, 0, g, 20); b.rotation.z = Math.PI / 2; } cyl(.1, .1, 2.6, wood2, 0, 1.4, 0, g, 10); return g; }
  // ---- lupa
  function lens(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const r = mesh(new T.TorusGeometry(1, .14, 10, 32), toon(0x2a2f52), 0, 0, 0, g); mesh(new T.CircleGeometry(.95, 32), basic({ color: 0xbfe8ff, transparent: true, opacity: .35, side: T.DoubleSide }), 0, 0, 0, g, false); const hd = cyl(.13, .16, 1.6, wood2, 0, -1.85, 0, g, 10); return g; }
  // ---- balanza de dos platos
  function scale2(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.8, 1, .3, gold, 0, .15, 0, g, 20); cyl(.12, .12, 3.2, gold, 0, 1.75, 0, g, 10); const beam = grp(0, 3.3, 0, g); box(4.4, .16, .16, gold, 0, 0, 0, beam); const pans = [-1, 1].map((q) => { const p = grp(q * 2.1, 0, 0, beam); cyl(.02, .02, 1.2, ink, 0, -.6, 0, p, 4); const pl = grp(0, -1.25, 0, p); cyl(.85, .6, .16, gold, 0, 0, 0, pl, 20); return pl; }); g.userData = { beam, pans }; return g; }
  // ---- pozo con bomba y caudalímetro
  const dialT = ctex(256, 256, (x) => { x.fillStyle = '#fff'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = '#15202e'; x.lineWidth = 14; x.stroke(); x.lineWidth = 6; for (let i = 0; i < 9; i++) { const a = Math.PI * (.75 + i * .1875); x.beginPath(); x.moveTo(128 + Math.cos(a) * 92, 128 + Math.sin(a) * 92); x.lineTo(128 + Math.cos(a) * 110, 128 + Math.sin(a) * 110); x.stroke(); } x.fillStyle = '#2f8fd8'; x.font = `400 44px ${FF}`; x.textAlign = 'center'; x.fillText('L/S', 128, 200); });
  function well(par, meter = true) { const g = grp(0, 0, 0, par); cyl(.55, .65, .5, concrete2, 0, .25, 0, g, 18); cyl(.18, .18, 1.6, steel2, 0, 1.1, 0, g, 12); box(.9, .7, .7, cel2, 0, 1.6, 0, g); const out = cyl(.13, .13, 1.4, steel2, .9, 1.6, 0, g, 10); out.rotation.z = Math.PI / 2; let nd = null; if (meter) { const m = grp(.9, 2.15, 0, g); cyl(.4, .4, .18, steel, 0, 0, 0, m, 20).rotation.x = Math.PI / 2; plane(.7, .7, dialT, 0, 0, .1, m, { transparent: true }); nd = grp(0, 0, .14, m); box(.05, .3, .03, red, 0, .13, 0, nd, false); } g.userData.nd = nd; return g; }
  // ---- cordillera y Santiago de fondo
  function andes(par, z = -16) { for (let i = 0; i < 9; i++) { const h = 6 + (i * 37 % 5) * 1.6, r = 4 + (i % 3); const m = mesh(new T.ConeGeometry(r, h, 7), i % 2 ? rock : rock2, -20 + i * 5, h / 2 - .5, z - (i % 2) * 3, par, false); const sn = mesh(new T.ConeGeometry(r * .38, h * .38, 7), snowM, -20 + i * 5, h - .5 - h * .19 + .02, z - (i % 2) * 3, par, false); } }
  function city(par, z = -9, n = 12) { for (let i = 0; i < n; i++) { const h = 1.2 + (i * 53 % 7) * .6; box(1.0, h, 1.0, toon([0xe8e2f0, 0xcfc6de, 0xb9c8e0, 0xf0d6c8][i % 4]), -9 + i * 1.6, h / 2, z - (i % 3) * 1.2); } const tw = grp(4.5, 0, z - .6, par); box(1.1, 7.5, 1.1, toon(0x9fb3d6), 0, 3.75, 0, tw); mesh(new T.ConeGeometry(.6, 1, 4), toon(0x9fb3d6), 0, 8, 0, tw); }
  const dm2 = new T.Matrix4(), dq2 = new T.Quaternion(), dv2 = new T.Vector3(), ds2 = new T.Vector3(), eu = new T.Euler();
  const setR = (im, i, x, y, z, s, rx = 0, ry = 0, rz = 0) => { dq2.setFromEuler(eu.set(rx, ry, rz)); dm2.compose(dv2.set(x, y, z), dq2, ds2.set(s, s, s)); im.setMatrixAt(i, dm2); };
  const calT2 = (bad) => ctex(200, 220, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 200, 220); x.fillStyle = bad ? '#e8483a' : '#1fb58f'; x.fillRect(0, 0, 200, 64); x.fillStyle = '#fff'; x.font = `400 46px ${FF}`; x.textAlign = 'center'; x.fillText(bad ? 'SEQUÍA' : 'NORMAL', 100, 48); const cx = 100, cy = 150, r = 34; x.beginPath(); x.moveTo(cx, cy - r * 1.9); x.quadraticCurveTo(cx + r * 1.1, cy - r * .2, cx + r, cy + r * .2); x.arc(cx, cy + r * .2, r, 0, Math.PI); x.quadraticCurveTo(cx - r * 1.1, cy - r * .2, cx, cy - r * 1.9); x.fillStyle = bad ? '#d9a95e' : '#2f9be8'; x.fill(); if (bad) { x.strokeStyle = '#e8483a'; x.lineWidth = 12; x.beginPath(); x.moveTo(50, 100); x.lineTo(150, 200); x.stroke(); } });
  const CAL_OK = calT2(false), CAL_BAD = calT2(true);
  const SKY = [skT('#2a8fd8', '#8fd3f0', '#ffe6b0'), skT('#1f6fc0', '#7fc8ee', '#fff0c8'), skT('#4fb0e0', '#bfe8fb', '#fff8e0'), skT('#e0803a', '#f8c070', '#fff0d0'), skT('#3a9ad8', '#a8dcf0', '#f8f4e0'), skT('#1b2a6b', '#3a4fa8', '#9fa8e0'), skT('#7a3fa0', '#e07a8a', '#ffd08a')];
  const sandG = (par, c = 0xf2cf8a) => { const g = mesh(new T.PlaneGeometry(260, 260), lam(c), 0, 0, -20, par, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; return g; };
  const sea = (par, z = -30) => { const s = mesh(new T.PlaneGeometry(260, 80), lam(0x2fb6d8), 0, .02, z - 40, par, false); s.rotation.x = -Math.PI / 2; return s; };

  // ================= A. GANCHO (x=0): dunas, centro de datos gigante TIKTOK con banderas, carpincho con balde vacío, pared de 21 calendarios
  const A = grp(0, 0, 0, scene); let dcA, cA, cals = [], fA, heatA = []; {
    sandG(A, 0xe9c07a); const dg = mesh(new T.PlaneGeometry(30, 30), lam(0xffffff, { map: crackT }), 0, .01, 2, A, false); dg.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 6; i++) dune(A, -22 + i * 9, -24 - (i % 2) * 5, 7 + (i % 3) * 2, 3 + (i % 2) * 1.5, i % 2 ? sand : sand2);
    for (let i = 0; i < 4; i++) { const tb = turbine(A, .9); tb.position.set(-16 + i * 9, 0, -30); }
    dcA = dcBuild(A, { w: 10, fans: 4, name: 'TIKTOK' }); dcA.position.set(1.2, 0, -5.5); dcA.scale.setScalar(.95);
    flagOn(A, 'BR', -3.9, 0, -2.4, .85); flagOn(A, 'CN', -2.3, 0, -2.9, .85);
    fA = pipe(A, [[-3.5, -.3, 1.2], [-3.0, .25, -.5], [-2.2, .25, -2.5], [-2.0, 1.2, -3.0]], .24, toon(0xd9824a)); fA.sp = .55;
    cA = capy(A, 1.0); cA.position.set(-.2, 0, 2.0); cA.rotation.y = .25; const bk = bucket(cA.userData.hand); bk.position.set(0, -.15, .1);
    mandacaru(A, .8).position.set(-6.5, 0, -1.0); mandacaru(A, .6).position.set(-5.4, 0, 2.0);
    const wall = grp(4.9, 0, -.4, A); wall.rotation.y = -.5; box(4.5, 3.4, .15, wood2, 0, 1.9, -.12, wall);
    for (let i = 0; i < 21; i++) { const r = Math.floor(i / 7), c = i % 7; const p = plane(.56, .62, CAL_OK, -1.86 + c * .62, 3.15 - r * .8, 0, wall); p.userData.k = i; cals.push(p); }
    for (let i = 0; i < 12; i++) { const h = mesh(new T.TorusGeometry(.45, .07, 6, 14, Math.PI), basic({ color: i % 2 ? 0xff5a3a : 0xffa23a, transparent: true, opacity: .9 }), 0, 0, 0, A, false); h.userData.k = i; heatA.push(h); }
    anchor('dcA', dcA, 0, 3.6, 0); anchor('cA', cA, 0, 2.4, 0); anchor('wallA', wall, 0, 3.7, 0); anchor('cnA', A, -2.3, 3.2, -2.9); }
  const BADS = [0, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20];

  // ================= B. PECÉM (500): mar, puerto con grúas y barco, 5 centros de datos que suben, molinos, jangada
  const B = grp(500, 0, 0, scene); let dcsB = [], jgB, pinB; {
    sandG(B); sea(B, -6);
    for (let i = 0; i < 6; i++) dune(B, -26 + i * 10, -2 + (i % 2) * 2, 5 + (i % 3), 2 + (i % 2), i % 2 ? sand : sand2).position.z = 14 + (i % 2) * 3;
    const pier = box(14, .5, 2.2, concrete2, 6, .25, -12, B); for (let i = 0; i < 3; i++) { const cr = grp(2 + i * 4, .5, -12.5, B); for (const q of [-1, 1]) box(.25, 5, .25, caju, q * .7, 2.5, 0, cr); box(1.8, .3, .3, caju, 0, 5, 0, cr); box(.3, .3, 5, caju, 0, 5.2, -1.2, cr); }
    const ship = grp(7, 0, -16, B); box(10, 1.4, 2.6, cob, 0, .5, 0, ship); for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) box(1.6, .8, 2.2, [caju, cajuY, jade, white, cob][(i + j) % 5], -3.2 + i * 1.7, 1.6 + j * .8, 0, ship);
    for (let i = 0; i < 5; i++) { const d = dcBuild(B, { w: 5, fans: 2, name: i === 2 ? 'TIKTOK' : 'DATA' }); d.position.set(-9 + i * 3.6, 0, -2 + (i % 2) * 1.6); d.scale.setScalar(.62); d.userData.k = i; dcsB.push(d); }
    for (let i = 0; i < 6; i++) { const tb = turbine(B, .9); tb.position.set(-24 + i * 9, 0, -30); }
    jgB = jangada(B, .8); jgB.position.set(-6, .1, -14);
    pinB = grp(-1.8, 4.2, -.4, B); const pn = sph(.6, caju, 0, .7, 0, pinB, 18); mesh(new T.ConeGeometry(.45, 1.0, 16), caju, 0, 0, 0, pinB).rotation.x = Math.PI; sph(.25, white, 0, .75, .5, pinB, 10);
    flagOn(B, 'BR', -12, 0, 1.5, .8);
    anchor('pinB', pinB, 0, 1.5, 0); anchor('portB', B, 6, 6, -12); anchor('dcsB', B, -1.8, 2.6, -1.2); }

  // ================= C. PERMISO (1000): un tanque "20.000" contra 7 tanques "144.000" que saltan + documento con sello
  const C = grp(1000, 0, 0, scene); let t1C, tsC = [], docC, stC; {
    sandG(C, 0xf0d6a0); for (let i = 0; i < 5; i++) dune(C, -20 + i * 10, -22, 7, 3, i % 2 ? sand : sand2);
    t1C = tank(C, 1.0, 0x2f9be8); t1C.position.set(-4.0, 0, 0); plane(1.9, .7, word(560, 200, '20.000 L', '#ffffff', '#15202e', 130), -4.0, 2.75, .2, C);
    for (let i = 0; i < 7; i++) { const tk = tank(C, 1.0, 0x1fb58f); tk.position.set(-1.2 + (i % 4) * 2.0 + (i >= 4 ? 1.0 : 0), 0, -1.0 - (i >= 4 ? 2.2 : 0)); tk.userData.k = i; tsC.push(tk); }
    box(.12, 4.5, .12, white, -2.6, 2.25, 0, C);
    docC = grp(0, 0, 0, C); box(3.2, 4.2, .08, cream, 0, 0, 0, docC); plane(3.0, .7, word(700, 160, 'PERMISO DE AGUA', null, '#1f3fa8', 110), 0, 1.6, .05, docC, { transparent: true }); for (let k = 0; k < 5; k++) box(2.4, .08, .02, toon(0xb8b0a0), 0, .8 - k * .4, .05, docC, false);
    stC = plane(2.6, 1.25, stampT('144.000', 'LITROS POR DÍA', '#1fb58f'), 0, -1.0, .1, docC, { transparent: true });
    anchor('t1C', t1C, 0, 2.6, 0); anchor('tsC', C, 2.8, 2.8, -2); anchor('docC', docC, 0, 2.2, 0); }

  // ================= D. COMUNIDAD (1500): casitas con cisternas, camión cisterna que llega, mandacarus, carpincho con balde
  const D = grp(1500, 0, 0, scene); let cisD = [], trD, cD; {
    sandG(D, 0xe2b576); const dg = mesh(new T.PlaneGeometry(40, 40), lam(0xffffff, { map: crackT }), 0, .01, 0, D, false); dg.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 4; i++) { const h = house(D, .95, [0xf4e3b8, 0xbfe3d0, 0xf6c9b6, 0xf0e0a0][i]); h.position.set(-6 + i * 4, 0, -4.5 + (i % 2) * .8); const cs = cistern(D, .7); cs.position.set(-4.3 + i * 4, 0, -3.0 + (i % 2) * .8); cs.userData.k = i; cisD.push(cs); }
    for (let i = 0; i < 5; i++) mandacaru(D, .55 + (i % 2) * .2).position.set(-9 + i * 4.5, 0, -8 - (i % 2) * 2);
    for (let i = 0; i < 5; i++) dune(D, -24 + i * 12, -24, 8, 3.5, i % 2 ? sand : sand2);
    const road = mesh(new T.PlaneGeometry(40, 2.2), lam(0xc49a68), 0, .02, -.6, D, false); road.rotation.x = -Math.PI / 2;
    trD = truck(D, .9); trD.position.set(14, 0, -.6);
    cD = capy(D, .95); cD.position.set(-1.8, 0, 2.8); cD.rotation.y = -.25; const bk = bucket(cD.userData.hand); bk.position.set(0, -.15, .1);
    anchor('cisD', cisD[1], 0, 2.0, 0); anchor('trD', trD, 0, 2.4, 0); anchor('cD', cD, 0, 2.4, 0); anchor('vilD', D, -2, 3.2, -4.5); }

  // ================= E. POSTURAS (2000): tanque gigante MÁXIMO con línea punteada vs. pozo con 3 cajas de agua azules
  const E = grp(2000, 0, 0, scene); let bigE, dashE, wE, cxE = [], fE; {
    sandG(E, 0xf2d49a); for (let i = 0; i < 5; i++) dune(E, -22 + i * 11, -24, 7, 3, i % 2 ? sand : sand2);
    bigE = tank(E, 1.8, 0x2f9be8); bigE.position.set(-3.6, 0, -1.0); bigE.userData.w.scale.y = .25; bigE.userData.w.position.y = .25;
    dashE = grp(-3.6, 3.95, -1.0, E); for (let k = 0; k < 14; k++) { const a = k / 14 * Math.PI * 2; const d = box(.3, .08, .08, caju, Math.cos(a) * 1.75, 0, Math.sin(a) * 1.75, dashE, false); d.rotation.y = -a + Math.PI / 2; }
    plane(2.6, .8, word(700, 210, 'MÁXIMO', '#e8483a', '#ffffff', 140), -3.6, 4.7, .6, E);
    wE = well(E, true); wE.position.set(2.2, 0, -.4);
    const st = grp(4.0, 0, -.6, E); for (const [x, z] of [[-.9, -.5], [.9, -.5], [-.9, .5], [.9, .5]]) cyl(.06, .06, 1.6, steel2, x, .8, z, st, 6); box(2.6, .12, 1.4, wood, 0, 1.6, 0, st);
    for (let i = 0; i < 3; i++) { const c = caixa(st, .9); c.position.set(-.85 + i * .85, 1.66, 0); c.userData.k = i; cxE.push(c); }
    fE = pipe(E, [[3.1, 1.6, -.4], [3.4, 2.2, -.4], [3.9, 2.6, -.4]], .1, steel2); fE.sp = .8;
    anchor('bigE', bigE, 0, 5.5, 0); anchor('cxE', st, 0, 3.0, 0); anchor('wE', wE, 0, 2.4, 0); }

  // ================= F. CHIPS (2500): aduana con águila y candado LICENCIA, cajón de chips, bancos con pila de monedas y PAUSA
  const F = grp(2500, 0, 0, scene); let eF, lkF, chF = [], coinF, pzF, banksF = []; const NC = 48; {
    { const g = mesh(new T.PlaneGeometry(260, 260), lam(0x6f7fb8), 0, 0, -20, F, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; }
    const lane = mesh(new T.PlaneGeometry(4, 40), lam(0x4a5590), -3.0, .02, 0, F, false); lane.rotation.x = -Math.PI / 2;
    const booth = grp(-5.4, 0, -1.2, F); box(1.6, 2.4, 1.6, white, 0, 1.2, 0, booth); box(1.8, .2, 1.8, caju, 0, 2.5, 0, booth); flagOn(booth, 'US', .4, 2.6, 0, .6);
    const bar = grp(-4.6, 1.0, -1.2, F); for (let i = 0; i < 6; i++) box(.6, .22, .22, i % 2 ? white : caju, .3 + i * .6, 0, 0, bar);
    eF = eagle2(F, 1.0); eF.position.set(-5.4, 0, .4); eF.rotation.y = .5;
    lkF = padlock(F, .85, ['LICENCIA']); lkF.position.set(-3.0, 2.2, -1.0);
    const crate = grp(-3.0, 0, 2.2, F); box(2.6, .2, 2, wood, 0, .1, 0, crate); for (let i = 0; i < 4; i++) { const c = chip(crate, .75); c.position.set(-.6 + (i % 2) * 1.2, .2 + Math.floor(i / 2) * .3, -.3 + (i % 2) * .3); chF.push(c); }
    for (let i = 0; i < 3; i++) { const b = bank(F, .9, 'BANCO'); b.position.set(2.2 + i * 2.9, 0, -5.0); banksF.push(b); }
    coinF = new T.InstancedMesh(new T.CylinderGeometry(.45, .45, .16, 22), gold, NC); coinF.castShadow = true; coinF.frustumCulled = false; F.add(coinF);
    pzF = plane(2.4, 2.4, pauseT, 4.9, 4.4, 0, F, { transparent: true });
    plane(3.0, .8, word(800, 210, 'US$ 1.200 M', '#15202e', '#ffc22e', 140), 4.9, .55, 1.6, F);
    anchor('eF', eF, 0, 2.6, 0); anchor('lkF', lkF, 0, 1.2, 0); anchor('chF', crate, 0, 1.2, 0); anchor('coinF', F, 4.9, 3.4, 0); anchor('bkF', F, 5.1, 3.4, -5); }
  const coinPos = []; for (let i = 0; i < NC; i++) { const st = i % 4, lv = Math.floor(i / 4); coinPos.push([3.6 + st * .9, .08 + lv * .17, 0]); }

  // ================= G. CIERRE (3000): balanza PROGRESO (servidores) vs. RIESGO (gota), carpincho con ?, cisterna y centro de datos
  const G = grp(3000, 0, 0, scene); let scG, cG, qG, dcG; {
    sandG(G, 0xf2cf8a); for (let i = 0; i < 6; i++) dune(G, -24 + i * 10, -22, 7, 3, i % 2 ? sand : sand2); for (let i = 0; i < 3; i++) { const tb = turbine(G, .9); tb.position.set(-12 + i * 12, 0, -26); }
    dcG = dcBuild(G, { w: 6, fans: 2, name: 'TIKTOK' }); dcG.position.set(3.2, 0, -6.5); cistern(G, .8).position.set(-4.2, 0, -5.0); house(G, .9).position.set(-6.8, 0, -6.2);
    scG = scale2(G, .75); scG.position.set(0, 0, 1.0);
    { const [l, r] = scG.userData.pans; const sv = grp(0, .1, 0, l); for (let k = 0; k < 3; k++) { box(.9, .32, .6, dark, 0, .2 + k * .34, 0, sv); for (let q = 0; q < 3; q++) box(.08, .06, .04, ledG, -.25 + q * .25, .2 + k * .34, .31, sv); } const dr = grp(0, .5, 0, r); sph(.55, water, 0, 0, 0, dr, 18); mesh(new T.ConeGeometry(.45, .8, 18), water, 0, .5, 0, dr); }
    cG = capy(G, .9); cG.position.set(-2.1, 0, 2.6); cG.rotation.y = .45;
    qG = plane(1.3, 1.3, qT, -2.8, 3.2, 2.4, G, { transparent: true });
    anchor('panL', scG.userData.pans[0], 0, .3, 0); anchor('panR', scG.userData.pans[1], 0, .3, 0); anchor('cG', cG, 0, 2.4, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SKY[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    leds.forEach((l) => { const k = l.userData.k; l.material = Math.sin(t * (5 + k % 7) + k * 1.7) > -.3 ? (k % 4 ? ledG : ledB) : ledO; });
    fans.forEach((f, i) => { f.rotation.y = t * (9 + i % 3); }); rotors.forEach((r) => { r.rotation.z = t * r.userData.sp * 2.2; });
    if (A.visible) {
      flowAnim(fA, t, 1); cAnim(cA, t, { up: .3, hold: 1, wow: t > P.emer ? 1 : .3, look: t > P.emer ? .6 : 0, tilt: .15 * Math.sin(t * 3) });
      const nb = Math.round(BADS.length * pr(t, P.emer, P.d21)); cals.forEach((c) => { const k = c.userData.k, j = BADS.indexOf(k), bad = j >= 0 && j < nb; c.material.map = bad ? CAL_BAD : CAL_OK; const fl = j >= 0 && j === nb - 1 ? 1 + .25 * Math.sin(t * 30) : 1; c.scale.setScalar(fl); });
      heatA.forEach((h) => { const k = h.userData.k, u = ((t * .6 + k / 12) % 1); h.visible = t > P.bra; h.position.set(-3 + (k % 6) * 1.2 + 1.2, 3.6 + u * 2.2, -4.5); h.material.opacity = .9 * (1 - u); });
    }
    if (B.visible) {
      dcsB.forEach((d) => { const k = d.userData.k, u = t - P.cau - k * .14; d.scale.set(.62, .62 * Math.max(.01, damp(u, 11, 5)), .62); d.visible = u > 0; });
      jgB.position.x = -6 + (t - P.S1) * .5; jgB.rotation.z = .05 * Math.sin(t * 2.4); jgB.position.y = .1 + .08 * Math.sin(t * 3);
      const pu = t - P.cau + .2; pinB.visible = pu > 0; pinB.position.y = 4.2 + Math.max(0, 4 * (1 - cl(pu / .3))) + .15 * land(pu - .3) + .12 * Math.sin(t * 3);
    }
    if (C.visible) {
      t1C.visible = t > P.v20 - .3; t1C.scale.setScalar(Math.max(.01, damp(t - P.v20 + .3, 11, 5)));
      tsC.forEach((tk) => { const k = tk.userData.k, u = t - P.c144 - k * .16; tk.visible = u > 0; tk.scale.setScalar(Math.max(.01, damp(u, 12, 5))); tk.position.y = u > 0 && u < .3 ? (1 - u / .3) * 2 : 0; });
      const du = t - P.perm; docC.visible = du > -.1; docC.position.set(3.4, mix(9, 3.0, eout(du / .45)) + .1 * Math.sin(t * 2), 2.2); docC.scale.setScalar(.8); docC.rotation.set(0, -.35, .12 * Math.sin(t * 1.4)); stC.visible = t > P.c144; stC.scale.setScalar(Math.max(.01, mix(2.2, 1, eout((t - P.c144) / .2)))); stC.material.opacity = cl((t - P.c144) / .1);
    }
    if (D.visible) {
      cisD.forEach((cs) => { const k = cs.userData.k, lv = .1 + .5 * (.5 + .5 * Math.sin(k * 2.1)) * (1 - pr(t, P.cis, P.cis + 1.2) * .7); cs.userData.fill.scale.y = Math.max(.05, lv * 5); cs.userData.fill.position.y = .1 + lv * .5; const u = t - P.cis - k * .12; cs.scale.setScalar(.7 * (1 + .25 * land(u))); });
      const tu = t - P.trk; trD.position.x = mix(14, 3.0, eout(tu / 1.4)); trD.userData.wh.forEach((w) => { w.rotation.y = -t * 6; }); trD.position.y = .03 * Math.sin(t * 20) * (tu > 0 && tu < 1.4 ? 1 : 0);
      cAnim(cD, t, { up: t > P.trk + .8 ? .9 : .3, hold: 1, wow: t > P.trk ? 1 : .2, look: t > P.trk ? -.6 : .2, jump: t > P.trk + .8 ? 1 : 0 });
    }
    if (E.visible) {
      const mu = t - P.max; dashE.rotation.y = t * .6; dashE.visible = mu > -.4; dashE.scale.setScalar(Math.max(.01, damp(mu + .4, 10, 5)));
      bigE.userData.w.scale.y = mix(.25, .3, .5 + .5 * Math.sin(t * 2)); bigE.userData.w.position.y = bigE.userData.w.scale.y;
      flowAnim(fE, t, t > P.pozo ? 1 : 0); if (wE.userData.nd) wE.userData.nd.rotation.z = -t * 3;
      cxE.forEach((c) => { const k = c.userData.k, u = t - P.tres - k * .2; c.visible = u > 0; c.scale.setScalar(.9 * Math.max(.01, damp(u, 12, 5))); });
    }
    if (F.visible) {
      eAnim(eF, t, { up: t > P.lic && t < P.lic + 1.2 ? 1 : .3, look: -.3, hold: t > P.chips ? .4 : 0 });
      const lu = t - P.lic; lkF.visible = lu > 0; lkF.position.y = mix(8, 2.2, cl(lu / .3) ** 2) + .2 * land(lu - .3); lkF.rotation.y = .1 * Math.sin(t * 2);
      chF.forEach((c, i) => { const u = t - P.chips - i * .1; c.position.y = .2 + Math.floor(i / 2) * .3 + (u > 0 ? .25 * land(u) : 0); c.rotation.y = u > 0 ? .3 * Math.sin(t * 5 + i) : 0; });
      const nc = Math.round(NC * pr(t, P.eeuu, P.ban)); for (let i = 0; i < NC; i++) { const [x, y, z] = coinPos[i]; setR(coinF, i, x, y, z, i < nc ? 1 : .001, 0, i * .7, 0); } coinF.instanceMatrix.needsUpdate = true;
      const pu = t - P.pau; pzF.visible = pu > 0; pzF.scale.setScalar(Math.max(.01, mix(2.2, 1, eout(pu / .22)))); pzF.material.opacity = cl(pu / .1); pzF.position.y = 3.9 + .1 * Math.sin(t * 3); pzF.lookAt(cam.position);
      banksF.forEach((b, i) => { b.rotation.y = pu > 0 ? .04 * Math.sin(t * 18 + i) * Math.exp(-pu * 2) : 0; });
    }
    if (G.visible) {
      scG.visible = t > P.prog - .15; scG.scale.setScalar(.75 * Math.max(.01, damp(t - P.prog + .15, 10, 5))); const tl = t > P.prog ? .22 * Math.sin((t - P.prog) * 3.2) : 0; scG.userData.beam.rotation.z = tl; scG.userData.pans.forEach((pn) => { pn.rotation.z = -tl; });
      cAnim(cG, t, { up: t > P.segu ? 1 : .5, cheer: t > P.segu ? 1 : 0, wow: .5, tilt: .2 * Math.sin(t * 2), look: .3, jump: t > P.segu ? 1 : 0 });
      qG.visible = t > P.prog && t < P.segu; qG.scale.setScalar(Math.max(.01, damp(t - P.prog, 10, 4))); qG.position.x = -2.1; qG.position.z = 2.8; qG.position.y = 3.3 + .12 * Math.sin(t * 3); qG.lookAt(cam.position);
    }
  } };
}
