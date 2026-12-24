// Danstar PARTE 2 (reel 24/12/2026): el barco que frenó una cumbre de energía Argentina–Chile. Cinco decorados (x = 0/500/1000/1500/2000), se elige por la x de la cámara.
//  CUMBRE en un muelle (0): mesa con llama de gas, hornero (AR) vs. pudú (CL), Danstar, sello SUSPENDIDA · RECAP (500): boya-control ¿PERMISO? · VACA MUERTA (1000): caballito, caño por la cordillera, puerto chileno
//  POSTURAS (1500): torre de permisos vs. estrecho LIBRE · DIQUE SECO (2000): cadena + candado EMBARGO, mazo, calendario ENERO 2027
// Reusables nuevos: hornero() (+ hAnim) personaje de Argentina, makeShip() Danstar compacto, chain(). De penco.js: pudu(), placard(), house(), stampT().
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
  // cielos: mina (verde-amarelo), imanes (crema), torres (atardecer), aduana (celeste), balanza (rosado)
  scene.add(new T.HemisphereLight(0xfffaf0, 0xb8a27a, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -22; c.right = c.top = 22; c.far = 140; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), brg = toon(0x0f9a4a), brg2 = toon(0x0b6e36), bry = toon(0xffd21f), bry2 = toon(0xe6a20c), blu = toon(0x1e47b0), red = toon(0xe0303f), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), org = toon(0xff7a1f), pink = toon(0xff5fa8), earth = toon(0xc97a45), earth2 = toon(0xa65a32), earth3 = toon(0x86452a), fur = toon(0x9a6a40), fur2 = toon(0x6e4728), feath = toon(0x5a3a26), beak = toon(0xffb21f), gold = toon(0xf2b134);
  const NC = [0xff5fa8, 0x9b6bff, 0x4fe3d0, 0xffd21f];
  const nugM = NC.map((c) => toon(c, { emissive: c, emissiveIntensity: .45 }));
  const nug = (par, x, y, z, s = 1, k = 0) => { const o = mesh(new T.IcosahedronGeometry(.22 * s, 0), nugM[k % 4], x, y, z, par); o.rotation.set(k * 1.3, k * .7, k * 2.1); return o; };
  const FL = {
    BR: ctex(270, 180, (x) => { x.fillStyle = '#119b48'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd91f'; x.beginPath(); x.moveTo(135, 18); x.lineTo(250, 90); x.lineTo(135, 162); x.lineTo(20, 90); x.fill(); x.fillStyle = '#1b3f9c'; x.beginPath(); x.arc(135, 90, 40, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.arc(125, 135, 55, -2.1, -.75); x.stroke(); }),
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    CN: ctex(270, 180, (x) => { x.fillStyle = '#de2910'; x.fillRect(0, 0, 270, 180); star(x, 45, 45, 27, '#ffde00'); [[90, 18], [108, 36], [108, 63], [90, 81]].forEach(([a, b]) => star(x, a, b, 9, '#ffde00')); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffd21f'; x.fillText('?', 128, 228); });

  FL.CL = ctex(270, 180, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); star(x, 45, 45, 26, '#ffffff'); });
  const clay = toon(0xe8916b), clay2 = toon(0xd9a441), clay3 = toon(0xc46f52), navy = toon(0x1f3b73), lav = toon(0xa98bff), fores = toon(0x2e7d5b), fores2 = toon(0x4fa36b), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518), redV = toon(0xe23b3b), paper = toon(0xfffaf0);
  // ---- PUDÚ (ciervo más chico del mundo, del sur de Chile): de pie, estilo juguete, mira a +z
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
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.2, 2.7, o.up || 0) + .35 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * .9; }); u.h.rotation.z = .1 * Math.sin(t * 3.6) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.ears.forEach((x, i) => { x.rotation.z = (i ? 1 : -1) * -(.9 - .6 * (o.wow || 0)) + .08 * Math.sin(t * 5 + i); }); g.position.y = (o.jump || 0) * .35 * hop(t, 8); };
  const placard = (par, s, bg, fg) => { const g = grp(0, 0, 0, par); cyl(.04, .04, 1.7, wood, 0, .85, 0, g, 8); box(1.5, 1.0, .08, toon(0xffffff), 0, 1.9, 0, g); plane(1.4, .9, word(420, 270, s, bg, fg, 200), 0, 1.9, .05, g); return g; };
  const ballotT = (k) => word(256, 340, k ? 'NO' : 'SÍ', '#fffaf0', k ? '#e23b3b' : '#2e7d5b', 150, k ? '#e23b3b' : '#2e7d5b');
  const BT = [ballotT(0), ballotT(1)];
  const house = (par, x, z, c, s = 1, ry = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); g.rotation.y = ry; box(1.4, 1.1, 1.2, toon(c), 0, .55, 0, g); const r = mesh(new T.ConeGeometry(1.1, .7, 4), toon(0x9a3b2a), 0, 1.45, 0, g); r.rotation.y = Math.PI / 4; r.scale.set(1.05, 1, .9); box(.3, .5, .05, wood2, 0, .25, .61, g); for (const q of [-1, 1]) box(.3, .3, .05, glass, q * .42, .7, .61, g); return g; };
  const ptree = (par, x, z, s = 1, k = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); cyl(.12, .16, .9, wood2, 0, .45, 0, g, 8); sph(.75, [fores, fores2][k % 2], 0, 1.35, 0, g, 10); sph(.5, [fores2, fores][k % 2], .35, 1.8, .1, g, 10); return g; };
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.1); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-295, -125, 590, 250); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 140px ${FF}`; x.fillText(l1, 0, l2 ? 30 : 52, 560); if (l2) { x.font = `400 64px ${FF}`; x.fillText(l2, 0, 100, 540); } });

  // ===== nuevo para danstar2
  const SK = [skT('#3d6f9e', '#9cc3dc', '#ffe0c2'), skT('#2f5f8a', '#8fb8d6', '#f4e7d6'), skT('#5b8fd0', '#b5d6f0', '#ffe9c4'), skT('#3d6f9e', '#9cc3dc', '#ffe0c2'), skT('#f0dcc4', '#f6ebde', '#fffaf2'), skT('#6f8fa6', '#c3d5dc', '#eef4f4')];
  FL.AR = ctex(270, 180, (x) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.strokeStyle = '#f6b40e'; x.lineWidth = 4; for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; x.beginPath(); x.moveTo(135, 90); x.lineTo(135 + 26 * Math.cos(a), 90 + 26 * Math.sin(a)); x.stroke(); } x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 13, 0, 7); x.fill(); });
  const sky = toon(0x74acdf), flame = basic({ color: 0xff8a1f }), flame2 = basic({ color: 0xffd34a }), rust = toon(0xa8542e), hullB = toon(0x1f4e6b), hullR = toon(0xb8382c), dark = toon(0x232a33), yel = toon(0xf2b632), oil = toon(0x1b1b22), snow = toon(0xf4f8fb), rock = toon(0x7d8796), sand = toon(0xd9a05b);
  const SEA = (par, w = 300, d = 200, c = 0x24608f) => { const s = mesh(new T.PlaneGeometry(w, d), lam(c), 0, 0, -20, par, false); s.rotation.x = -Math.PI / 2; s.receiveShadow = true; const fo = []; for (let i = 0; i < 46; i++) { const f = box(1.4, .02, .1, basic({ color: 0xcfeaff }), -34 + (i * 7.3) % 68, .03, -18 + (i * 3.7) % 30, par); f.castShadow = false; fo.push(f); } return fo; };
  // ---- HORNERO (Argentina): pájaro de juguete marrón con pañuelo celeste y blanco; mira a +z
  function hornero(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0xb0642e), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const belly = sph(.46, toon(0xf3dcc0), 0, 1.0, .25, b, 18); belly.scale.set(.95, 1, .65);
    const sc = cyl(.42, .5, .2, sky, 0, 1.68, .02, b, 20); sc.rotation.x = .12; const sc2 = cyl(.44, .44, .07, white, 0, 1.68, .02, b, 20); sc2.rotation.x = .12; const knot = mesh(new T.ConeGeometry(.16, .4, 8), sky, .1, 1.45, .45, b); knot.rotation.x = Math.PI;
    const h = grp(0, 2.02, .05, b); sph(.44, toon(0xa35a28), 0, 0, 0, h, 20); const cap = sph(.38, toon(0x8a4a20), 0, .14, -.06, h, 16); cap.scale.set(1, .6, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.09, .5, 10), toon(0x5a4632), 0, -.06, .6, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); const br = box(.2, .045, .045, ink, q * .19, .26, .4, h); (u.brows = u.brows || []).push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x8a4a20), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); for (const a of [-.5, 0, .5]) { const toe = box(.06, .05, .28, toon(0x9a7a5a), Math.sin(a) * .1, -.5, .1, l); toe.rotation.y = a; } u.legs.push(l); }
    const tl = box(.36, .08, .7, toon(0xc0703a), 0, .75, -.6, b); tl.rotation.x = .45;
    u.b = b; g.userData = u; return g;
  }
  const hAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); });
    u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .3 * Math.abs(Math.sin(t * 7)) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2) + w * .06 * Math.sin(q);
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : o.cross ? 1.0 : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.cross ? -1.3 : 0; });
    const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .26 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.45 : .12); });
    u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.7); u.h.rotation.x = o.nod ? .2 * Math.sin(t * 9) : 0; };
  // ---- DANSTAR: carguero costero de 72 m (1976), casco azul con óxido, puente blanco a popa, chimenea naranja, 2 grúas amarillas. Proa a +x, ~7.2 de largo
  const rustT = ctex(1024, 128, (x, w, h) => { x.fillStyle = '#1f4e6b'; x.fillRect(0, 0, w, h); const r = rnd(5); for (let i = 0; i < 80; i++) { const px = r() * w, l = 20 + r() * 80, g = x.createLinearGradient(0, 0, 0, l); g.addColorStop(0, 'rgba(176,92,42,.7)'); g.addColorStop(1, 'rgba(176,92,42,0)'); x.fillStyle = g; x.fillRect(px, 0, 2 + r() * 7, l); } x.fillStyle = '#fff'; x.font = `400 60px ${FF}`; x.textAlign = 'center'; x.fillText('DANSTAR', w * .72, 82); });
  function makeShip(par) {
    const s = grp(0, 0, 0, par); const L = 7.2, Bm = 1.4;
    const sh = new T.Shape(); sh.moveTo(-L / 2, -Bm / 2); sh.lineTo(L / 2 - 1.6, -Bm / 2); sh.quadraticCurveTo(L / 2 - .2, -Bm / 2 + .1, L / 2, 0); sh.quadraticCurveTo(L / 2 - .2, Bm / 2 - .1, L / 2 - 1.6, Bm / 2); sh.lineTo(-L / 2, Bm / 2); sh.closePath();
    const hg = new T.ExtrudeGeometry(sh, { depth: 1.0, bevelEnabled: false }); hg.rotateX(-Math.PI / 2); hg.translate(0, -.45, 0);
    const hm = new T.MeshToonMaterial({ map: rustT, gradientMap: white.gradientMap }); const hull = mesh(hg, [toon(0x7d5a48), hm], 0, 0, 0, s);
    const bot = new T.ExtrudeGeometry(sh, { depth: .3, bevelEnabled: false }); bot.rotateX(-Math.PI / 2); bot.translate(0, -.75, 0); mesh(bot, hullR, 0, 0, 0, s).scale.set(.98, 1, .92);
    box(4.2, .14, 1.0, toon(0x9a4a35), .4, .62, 0, s); for (const z of [-.64, .64]) box(5.2, .1, .04, white, 0, .7, z, s);
    const sx = -L / 2 + .9; box(1.3, .5, 1.25, white, sx, .8, 0, s); box(1.1, .42, 1.1, white, sx, 1.25, 0, s); box(.9, .36, 1.36, white, sx + .05, 1.64, 0, s); box(.92, .14, 1.3, toon(0x17384c), sx + .06, 1.66, 0, s); box(1.0, .06, 1.44, dark, sx + .04, 1.85, 0, s);
    box(.34, .6, .42, org, sx - .38, 1.6, 0, s); box(.36, .1, .44, dark, sx - .38, 1.92, 0, s); cyl(.02, .03, .8, white, sx + .1, 2.25, 0, s, 6); const radar = box(.04, .05, .5, dark, sx + .1, 2.6, 0, s);
    const jibs = []; for (const [x, d] of [[-1.3, 1], [2.1, -1]]) { cyl(.11, .14, .9, yel, x, 1.05, .45, s, 10); const j = grp(x, 1.55, .45, s); box(1.8, .09, .1, yel, .9 * d, 0, 0, j); j.rotation.z = .3 * d; jibs.push(j); }
    cyl(.02, .02, .7, white, -L / 2 + .1, 1.0, 0, s, 6); flagOn(s, 'CL', -L / 2 + .1, .3, 0, .3).rotation.y = Math.PI;
    s.userData = { radar, jibs }; return s;
  }
  const bob = (s, t, k = 1) => { s.position.y = .08 * k * Math.sin(t * 2.4); s.rotation.z = .025 * k * Math.sin(t * 1.9); s.rotation.x = .02 * k * Math.sin(t * 2.7); s.userData.radar.rotation.y = t * 3; };
  const chain = (par, n, r) => { const g = grp(0, 0, 0, par); for (let i = 0; i < n; i++) { const l = mesh(new T.TorusGeometry(r, r * .28, 6, 14), steel2, 0, 0, i * r * 1.5, g); l.rotation.y = i % 2 ? Math.PI / 2 : 0; l.scale.set(1, 1.5, 1); } return g; };

  // ================= A. CUMBRE (x=0): muelle en el mar austral, mesa redonda con llama de gas, hornero (AR) vs. pudú (CL), cartel CUMBRE DE ENERGÍA 18/12; el Danstar flota adelante; sello SUSPENDIDA
  const A = grp(0, 0, 0, scene); let shA, hA, pA, tableA, flA, stA, qA, chA = []; {
    SEA(A); mountainsAt(A);
    const pier = grp(0, 0, -1, A); box(12, .3, 6, wood, 0, .9, 0, pier); for (let i = 0; i < 12; i++) box(.06, .02, 6, wood2, -5.5 + i, 1.06, 0, pier); for (const [x, z] of [[-5.6, 2.7], [5.6, 2.7], [-5.6, -2.7], [5.6, -2.7], [0, 2.7], [0, -2.7]]) cyl(.18, .18, 1.6, wood2, x, .3, z, pier, 8);
    tableA = grp(0, 1.05, -1, A); cyl(1.6, 1.6, .14, cream, 0, .95, 0, tableA, 28); cyl(.18, .3, .95, wood2, 0, .47, 0, tableA, 10); const dr = cyl(.32, .32, .7, toon(0x2a5a8a), -.5, 1.37, 0, tableA, 16); for (const y of [1.15, 1.6]) cyl(.33, .33, .05, steel, -.5, y, 0, tableA, 16);
    plane(.55, .3, word(256, 140, 'OIL', '#2a5a8a', '#ffd21f', 100), -.5, 1.4, .33, tableA); const burner = cyl(.2, .26, .18, steel2, .55, 1.1, 0, tableA, 14); flA = grp(.55, 1.2, 0, tableA); mesh(new T.ConeGeometry(.22, .7, 12), flame, 0, .35, 0, flA, false); mesh(new T.ConeGeometry(.12, .42, 10), flame2, 0, .24, .03, flA, false);
    for (const [q, k] of [[-1, 'AR'], [1, 'CL']]) { const c = grp(q * 2.3, 1.05, -1, A); box(1.0, .14, 1.0, toon(0x2e3b52), 0, .7, 0, c); box(1.0, 1.2, .14, toon(0x2e3b52), 0, 1.35, -.45 * 0 - .45, c); for (const a of [-1, 1]) for (const b2 of [-1, 1]) box(.08, .7, .08, ink, a * .42, .35, b2 * .42, c); c.rotation.y = -q * Math.PI / 2; chA.push(c); flagOn(A, k, q * 3.4, 1.05, -2.6, .9); }
    hA = hornero(A, .95); hA.position.set(-2.2, 1.05 + .78, -1); hA.rotation.y = Math.PI / 2;
    pA = pudu(A, 1.0); pA.position.set(2.2, 1.05 + 1.0, -.9); pA.rotation.y = -Math.PI / 4;
    const ban = grp(0, 1.05, -3.6, A); for (const q of [-1, 1]) cyl(.07, .07, 3.6, white, q * 3, 1.8, 0, ban, 8); box(6.2, 1.3, .1, white, 0, 3.0, 0, ban); plane(6.0, 1.2, word(1200, 240, 'CUMBRE DE ENERGÍA · 18/12', '#1f3b73', '#ffffff', 130), 0, 3.0, .06, ban);
    shA = makeShip(A); shA.position.set(.6, .35, 5.6); shA.rotation.y = .05;
    stA = plane(5.0, 2.35, stampT('SUSPENDIDA', 'CUMBRE DE ENERGÍA · 18/12'), 0, 0, 0, A, { transparent: true });
    qA = plane(2.0, 2.0, qT, 0, 0, 0, A, { transparent: true });
    anchor('ship', shA, .5, 1.9, 0); anchor('table', tableA, 0, 1.4, 0); anchor('hA', hA, 0, 2.7, 0); anchor('pA', pA, 0, 2.5, 0); anchor('ban', ban, 0, 3.8, 0); }
  function mountainsAt(par) { for (let i = 0; i < 9; i++) { const h = 7 + (i * 37 % 6), w = h * 1.1; const m = mesh(new T.ConeGeometry(w, h, 7), rock, -40 + i * 10, h / 2 - .5, -48 - (i % 3) * 6, par, false); const cap = mesh(new T.ConeGeometry(w * .38, h * .38, 7), snow, -40 + i * 10, h - .5 - h * .19, -48 - (i % 3) * 6, par, false); m.castShadow = cap.castShadow = false; } }

  // ================= B. RECAP (x=500): el Danstar navega hacia las islas; boya-control argentina con cartel ¿PERMISO? que baja una barrera
  const B = grp(500, 0, 0, scene); let shB, barB, signB, hB; {
    SEA(B); mountainsAt(B);
    for (const [x, z, s] of [[12, -9, 1], [16, -6, .7], [9, -12, .6]]) { const isl = mesh(new T.CylinderGeometry(3 * s, 3.8 * s, .9, 9), toon(0x6fa35a), x, .2, z, B); isl.scale.set(1.4, 1, 1); }
    plane(4.2, 1.0, word(840, 200, 'MALVINAS', '#ffffff', '#1f3b73', 120), 13, 2.6, -8, B);
    plane(4.6, 1.0, word(920, 200, 'PUNTA ARENAS', '#ffffff', '#b8382c', 120), -13, 2.6, -6, B); { const pt = box(6, 1, 4, toon(0x8d8d96), -13, .5, -9, B); house(B, -14, -9.5, 0xffd6a5, .7); house(B, -12.2, -9.8, 0xa0c4ff, .7); }
    const buoy = grp(4.2, 0, 1.2, B); cyl(.8, 1.0, .9, toon(0xff7a1f), 0, .3, 0, buoy, 16); cyl(.25, .3, 2.6, white, 0, 1.9, 0, buoy, 10); flagOn(buoy, 'AR', 0, 2.2, 0, .8); hB = hornero(buoy, .55); hB.position.set(.45, .75, .3); hB.rotation.y = -.7;
    barB = grp(0, 1.6, 0, buoy); const bar = box(5.0, .22, .22, red, -2.5, 0, 0, barB); for (let i = 0; i < 5; i++) box(.5, .24, .24, white, -.5 - i * 1.0, 0, 0, barB);
    signB = grp(0, 4.6, 0, buoy); box(3.0, 1.1, .1, white, 0, 0, 0, signB); plane(2.9, 1.0, word(640, 220, '¿PERMISO?', '#74acdf', '#ffffff', 150), 0, 0, .06, signB);
    shB = makeShip(B); shB.position.set(-8, .35, 1.2);
    anchor('shB', shB, 0, 2.2, 0); anchor('buoy', buoy, 0, 3.4, 0); anchor('isl', B, 13, 2.0, -8); anchor('pa', B, -13, 2.0, -7); }

  // ================= C. VACA MUERTA (x=1000): caballito bombeador y tanque en la meseta neuquina, caño que cruza la cordillera nevada hasta un puerto chileno con buque tanque; bolitas de luz por el caño
  const C = grp(1000, 0, 0, scene); let jack, beads = [], tanker, curve, flC; {
    const fl = mesh(new T.PlaneGeometry(140, 140), lam(0xd9a05b), -40, 0, -20, C); fl.rotation.x = -Math.PI / 2; const sea = mesh(new T.PlaneGeometry(80, 140), lam(0x24608f), 46, .02, -20, C); sea.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 7; i++) { const h = 6 + (i % 3) * 1.6, w = 4.5 + (i % 2); const m = mesh(new T.ConeGeometry(w, h, 7), rock, 2 + (i % 2) * 2.2, h / 2, -8 + i * 2.4, C, false); const cap = mesh(new T.ConeGeometry(w * .4, h * .4, 7), snow, 2 + (i % 2) * 2.2, h - h * .2, -8 + i * 2.4, C, false); m.rotation.y = cap.rotation.y = i; }
    for (let i = 0; i < 10; i++) { const b = sph(.35 + (i % 3) * .12, toon(0x9aa65a), -18 + (i * 3.1) % 14, .2, -6 + (i * 2.3) % 12, C, 8); b.scale.y = .6; }
    jack = grp(-12, 0, 1, C); { box(2.6, .3, 1.0, ink, 0, .15, 0, jack); const post = box(.25, 2.2, .25, toon(0x2e3b52), 0, 1.3, 0, jack); const beam = grp(0, 2.4, 0, jack); box(3.0, .28, .3, org, .2, 0, 0, beam); const head = box(.5, .9, .4, org, 1.75, -.3, 0, beam); cyl(.03, .03, 1.8, ink, 1.85, -1.3, 0, beam, 6); const cw = cyl(.6, .6, .3, toon(0x2e3b52), -1.0, -1.3, 0, jack, 16); cw.position.set(-1.0, 1.0, 0); cw.rotation.x = Math.PI / 2; jack.userData.beam = beam; }
    for (const x of [-15, -9]) { const tk = cyl(1.0, 1.0, 1.8, white, x, .9, -3, C, 18); cyl(1.02, 1.02, .2, toon(0x74acdf), x, 1.4, -3, C, 18); }
    flC = flagOn(C, 'AR', -16.5, 0, 1.5, 1.1); flagOn(C, 'CL', 15.5, 1.0, -2.5, 1.1);
    plane(4.6, 1.1, word(920, 220, 'VACA MUERTA', '#ffffff', '#1f3b73', 140), -12, 4.8, -1.5, C);
    const pts = [[-11, .4, 0], [-6, .4, 0], [-2, 3, 0], [1.5, 6.4, 0], [5, 3, 0], [9, .8, 0], [12.5, .8, 0], [12.5, 1.4, -1.5]].map((p) => new T.Vector3(...p)); curve = new T.CatmullRomCurve3(pts);
    mesh(new T.TubeGeometry(curve, 120, .28, 10, false), toon(0x9aa7b5), 0, 0, 0, C); for (let i = 0; i < 14; i++) { const p = curve.getPoint(i / 13); cyl(.05, .05, p.y + .1, ink, p.x, p.y / 2, p.z, C, 6); }
    for (let i = 0; i < 16; i++) { const b = sph(.22, i % 2 ? flame : flame2, 0, 0, 0, C, 10); b.castShadow = false; b.userData.k = i; beads.push(b); }
    const dock = grp(14.5, 0, -1, C); box(5, 1.0, 5, toon(0x8d8d96), 0, .5, 0, dock); for (let i = 0; i < 3; i++) cyl(.9, .9, 1.4, white, -1.4 + i * 1.4, 1.7, -1.4, dock, 16);
    tanker = grp(19.5, .3, 1.5, C); { const hl = box(7, 1.0, 1.8, toon(0x1f3b73), 0, 0, 0, tanker); box(6.8, .1, 1.7, hullR, 0, .5, 0, tanker); box(1.0, 1.0, 1.4, white, -2.8, 1.0, 0, tanker); for (let i = 0; i < 4; i++) cyl(.4, .4, .3, white, -1.4 + i * 1.1, .7, 0, tanker, 12); }
    anchor('jack', jack, 0, 3.6, 0); anchor('pipe', C, 1.5, 7.2, 0); anchor('port', C, 15, 3.4, -1); }

  // ================= D. POSTURAS (x=1500): torre de 1.500 permisos que crece junto al hornero (AR) | estrecho con el barco que pasa y el pudú con cartel LIBRE (CL)
  const Dd = grp(1500, 0, 0, scene); let slabs = [], hD, pD, shD, plD; {
    const fl = mesh(new T.PlaneGeometry(60, 140), lam(0xe8d9c0), -24, 0, -20, Dd); fl.rotation.x = -Math.PI / 2; const ws = mesh(new T.PlaneGeometry(14, 140), lam(0x24608f), 5.5, .02, -20, Dd); ws.rotation.x = -Math.PI / 2; const fl2 = mesh(new T.PlaneGeometry(60, 140), lam(0x8cb26a), 42.5, 0, -20, Dd); fl2.rotation.x = -Math.PI / 2;
    for (const x of [-1.6, 12.6]) for (let i = 0; i < 6; i++) { const r = mesh(new T.DodecahedronGeometry(1.2 + (i % 3) * .4, 0), rock, x + (i % 2) * .6, .4, -10 + i * 4, Dd); r.scale.y = .8; }
    const pT = word(300, 200, ['PERMISO', 'DEC. 256/2010'], '#fffaf0', '#1f3b73', 64, '#74acdf');
    for (let i = 0; i < 30; i++) { const g = grp(-5, .1 + i * .19, 0, Dd); const sl = box(2.2, .16, 1.6, i % 2 ? paper : cream, 0, 0, 0, g); g.rotation.y = .3 * Math.sin(i * 1.7); g.userData.k = i; slabs.push(g); }
    const top = plane(2.0, 1.3, pT, -5, 6.2, .85, Dd); top.userData.top = 1; slabs.push(top); top.userData.k = 30;
    hD = hornero(Dd, .9); hD.position.set(-8, 0, 1.4); hD.rotation.y = .5; flagOn(Dd, 'AR', -9.6, 0, -1, 1.1);
    shD = makeShip(Dd); shD.scale.setScalar(.7); shD.position.set(5.5, .3, 0); shD.rotation.y = -Math.PI / 2;
    pD = pudu(Dd, .9); pD.position.set(9.0, .1, 3.6); pD.rotation.y = -.5; plD = placard(pD, 'LIBRE', '#d52b1e', '#ffffff'); plD.position.set(.62, .25, .3); plD.scale.setScalar(.72); flagOn(Dd, 'CL', 14.4, 1.0, -.8, 1.1);
    plane(5.6, 1.0, word(1100, 200, 'ESTRECHO DE MAGALLANES', '#ffffff', '#1f3b73', 110), 5.5, 4.6, -6, Dd);
    anchor('tower', Dd, -5, 6.6, 0); anchor('hD', hD, 0, 2.6, 0); anchor('pD', pD, 0, 2.6, 0); anchor('shD', shD, 0, 2.6, 0); }

  // ================= E. DIQUE SECO (x=2000): barco sobre bloques, grúa, chispas de soldadura; cadena gigante + candado EMBARGO que cae; mazo; calendario ENERO que salta
  const E = grp(2000, 0, 0, scene); let shE, lockE, chainE = [], gavE, calE, sparks = []; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xb8c0c8), 0, 0, -20, E); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 12; i++) box(.2, .02, 40, basic({ color: 0xf2b632 }), -11 + i * 2, .02, -10, E).castShadow = false;
    for (let i = 0; i < 5; i++) box(.7, 1.1, 1.0, wood, -2.6 + i * 1.3, .55, 0, E);
    shE = makeShip(E); shE.position.set(0, 1.85, 0);
    const cr = grp(0, 0, -3.2, E); for (const q of [-1, 1]) box(.4, 7, .4, yel, q * 5, 3.5, 0, cr); box(10.6, .5, .6, yel, 0, 7.1, 0, cr); cyl(.03, .03, 2.5, ink, 1.2, 5.6, 0, cr, 6);
    for (let i = 0; i < 18; i++) { const s = sph(.06, flame2, 0, 0, 0, E, 6); s.castShadow = false; s.userData.k = i; sparks.push(s); }
    for (const q of [-1, 1]) { const c = chain(E, 16, .32); c.position.set(q * 1.5, 3.3, -3.6); c.rotation.x = 0; c.rotation.z = q * .15; chainE.push(c); }
    lockE = grp(0, 0, 2.0, E); { const bd = box(2.2, 1.8, .7, gold, 0, 0, 0, lockE); const sh = mesh(new T.TorusGeometry(.75, .18, 10, 20, Math.PI), steel2, 0, .9, 0, lockE); plane(2.0, .7, word(600, 210, 'EMBARGO', '#b8382c', '#ffffff', 140), 0, .1, .37, lockE); cyl(.14, .14, .1, ink, 0, -.45, .36, lockE, 12).rotation.x = Math.PI / 2; }
    gavE = grp(-4.2, 2.0, 2.4, E); cyl(.07, .07, 1.6, wood2, .6, 0, 0, gavE, 8).rotation.z = Math.PI / 2; cyl(.32, .32, .9, wood, 0, 0, 0, gavE, 14); box(1.6, .3, 1.2, wood2, -4.2, .15, 2.4, E);
    calE = grp(4.6, 0, 2.0, E); { box(2.2, 2.6, .2, white, 0, 1.3, 0, calE); plane(2.0, .6, word(500, 150, 'ENERO', '#b8382c', '#ffffff', 110), 0, 2.25, .11, calE); plane(2.0, 1.7, word(500, 420, '2027', '#ffffff', '#15202e', 220), 0, 1.0, .11, calE); for (const q of [-1, 1]) cyl(.06, .06, .4, steel2, q * .6, 2.6, 0, calE, 8); }
    anchor('shE', shE, 0, 1.0, 0); anchor('lock', lockE, 0, 1.2, 0); anchor('cal', calE, 0, 3.0, 0); anchor('gav', gavE, 0, .6, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, Dd, E];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(4, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      const ok = t - P.ok, gone = t > P.leave && t < P.q, fin = t > P.q; bob(shA, t);
      flA.scale.set(1 + .12 * Math.sin(t * 17), 1 + .2 * Math.sin(t * 13) - (ok > 0 && !fin ? .6 : 0), 1); flA.visible = !(ok > .3 && !fin);
      const hu = ease(pr(t, P.leave, P.leave + 1.4)); hA.position.set(mix(-2.2, -5.5, hu), 1.05 + .78 * (1 - pr(t, P.leave, P.leave + .25)) , mix(-1, 1.5, hu)); hA.rotation.y = hu > 0 && !fin ? mix(Math.PI / 4, -Math.PI * .75, pr(t, P.leave, P.leave + .3)) : Math.PI / 4;
      if (fin) { hA.position.set(-2.2, 1.83, -1); hA.rotation.y = Math.PI / 4; }
      hAnim(hA, t, { walk: hu > 0 && hu < 1 && !fin ? 1 : 0, angry: ok > 0 && !fin, wow: ok > 0 && ok < .8, cross: t > P.leave + 1.4 && !fin, look: t < P.ok ? .2 * Math.sin(t * 2) : 0, nod: t < P.ok - .5 });
      pAnim(pA, t, { wow: ok > 0 && !fin ? 1 : 0, up: ok > 0 && !fin ? .9 : .15, look: ok > 0 && !fin ? .6 : 0, tilt: ok > 0 && !fin ? .2 : 0 });
      stA.visible = ok > 0 && !fin; const su = cl(ok / .25); stA.position.set(0, mix(9, 3.2, su * su) + .2 * land(ok - .25), -1); stA.scale.setScalar(Math.max(.01, mix(1.6, 1, su))); stA.lookAt(cam.position);
      tableA.position.y = 1.05 - .12 * land(ok - .25); chA[0].rotation.z = gone ? -.2 * land(t - P.leave) : 0;
      qA.visible = fin; qA.position.set(0, 4.4 + .3 * Math.sin(t * 3), -1); qA.lookAt(cam.position); qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4)));
    }
    if (B.visible) { const u = ease(pr(t, P.rc, P.rc + 2.4)); shB.position.x = mix(-8, 0.2, u); bob(shB, t); const bu = ease(pr(t, P.bar, P.bar + .5)); barB.rotation.z = mix(1.4, 0, bu); signB.scale.setScalar(Math.max(.01, damp(t - P.bar - .1, 11, 5))); hAnim(hB, t, { up: t > P.bar ? .8 : 0, wow: t > P.bar ? 1 : 0, angry: t > P.bar }); }
    if (C.visible) { jack.userData.beam.rotation.z = .3 * Math.sin(t * 3); const fu = t - P.flow; beads.forEach((b) => { const k = b.userData.k, u = ((fu * .22 + k / 16) % 1 + 1) % 1; b.visible = fu > 0 && fu * .22 > k / 16 * 0; const p = curve.getPoint(u); b.position.set(p.x, p.y + .05, p.z); }); tanker.position.y = .3 + .06 * Math.sin(t * 2.3); }
    if (Dd.visible) { slabs.forEach((g) => { const k = g.userData.k, u = t - P.perm - k * .035; g.visible = u > 0; if (g.userData.top) { g.position.y = 6.2 + .2 * Math.sin(t * 3); g.lookAt(cam.position); } else g.position.y = .1 + k * .19 + mix(4, 0, cl(u / .2) ** 2); });
      hAnim(hD, t, { up: t > P.perm && t < P.cl ? .8 : 0, angry: t > P.cl, cross: t > P.cl, wow: t > P.perm && t < P.cl ? 1 : 0, look: t > P.cl ? -.8 : 0 });
      const su = ease(pr(t, P.cl - .2, P.cl + 3.2)); shD.position.z = mix(3, -10, su); shD.position.y = .3 + .06 * Math.sin(t * 2.4); plD.rotation.z = .12 * Math.sin(t * 7); pAnim(pD, t, { up: t > P.cl ? .7 : .2, jump: t > P.cl ? 1 : 0, wow: t > P.cl ? 1 : 0 }); }
    if (E.visible) { const lu = t - P.lock; lockE.visible = lu > 0; lockE.position.y = mix(9, 1.4, cl(lu / .3) ** 2) + .25 * land(lu - .3); lockE.rotation.z = .1 * land(lu - .3);
      chainE.forEach((c, i) => { const u = t - P.lock + .4 + i * .1; c.visible = u > 0; c.scale.setScalar(Math.max(.01, damp(u, 9, 5))); });
      const gu = t - P.gav; gavE.rotation.z = gu > 0 && gu < .5 ? -1.2 * Math.sin(gu / .5 * Math.PI) : 0;
      calE.visible = t > P.jan; calE.position.y = .35 * hop(t, 6) * (t > P.jan ? 1 : 0); calE.scale.setScalar(Math.max(.01, damp(t - P.jan, 11, 5)));
      sparks.forEach((s) => { const k = s.userData.k, u = ((t * 1.7 + k / 18) % 1); s.position.set(1.2 + Math.cos(k * 2.1) * u * 1.4, 2.2 + 1.6 * u - 3 * u * u, .75 + Math.sin(k * 1.3) * u * .8); s.visible = t < P.lock; }); }
  } };
}
