// Penco, Chile: tierras raras (PARTE 2 de "Tierras raras de Latinoamérica", reel 24/12/2026). Seis decorados (x = 0/500/1000/1500/2000/2500), se elige por la x de la cámara.
//  PENCO (0): plaza, pudú con cartel NO, urna, casas, bahía; cerro de arcilla con excavadora; sello APROBADO; cinta de 3 km · RECAP de la parte 1 (500)
//  EXPEDIENTES + 100 votos (1000) · APROBACIÓN con sellos y sillas de ministros (1500) · BALANZA Aclara vs. alcalde + TRIBUNAL AMBIENTAL (2000) · PUERTO Chile → EE.UU. (2500)
// Reusables nuevos: pudu() pudú de pie (+ pAnim), placard() cartel con palo, house() casita, ptree(), stampT() textura de sello. De brasiltr.js: capi(), eagle(), truck(), nug().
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
  const SK = [skT('#4a8fd8', '#a9d6f5', '#fff0de'), skT('#2a9fd6', '#8fd8e8', '#fff1b8'), skT('#f3e6d3', '#f8efe2', '#fffaf2'), skT('#c9d9ee', '#e4ecf5', '#f7faff'), skT('#c7a6ff', '#f2c9d6', '#fff0e2'), skT('#3a7fd0', '#9fd2f2', '#e9f8ff')];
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

  // ---- personajes (miran a +z)
  function capi(par, s = 1) { // capibara minera con casco y linterna
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = mesh(new T.CapsuleGeometry(.5, .5, 8, 18), fur, 0, .85, 0, g); bd.scale.set(1.05, 1, .95); const be = sph(.38, toon(0xc79a6a), 0, .75, .22, g, 16); be.scale.set(1, 1.1, .55);
    const vest = cyl(.56, .56, .42, org, 0, .95, 0, g, 20); vest.scale.set(1, 1, .95); for (const y of [.86, 1.04]) { const b = cyl(.565, .565, .05, toon(0xe8f3ff), 0, y, 0, g, 20); b.scale.set(1, 1, .95); }
    for (const q of [-1, 1]) cyl(.15, .17, .38, fur2, q * .24, .17, 0, g, 12);
    const h = grp(0, 1.68, .05, g); const hd = mesh(new T.CapsuleGeometry(.36, .36, 8, 18), fur, 0, 0, .1, h); hd.rotation.x = Math.PI / 2 - .15; hd.scale.set(1.08, 1, .95);
    const sn = sph(.3, fur2, 0, -.06, .52, h, 16); sn.scale.set(1.05, .75, .7); for (const q of [-1, 1]) { sph(.045, ink, q * .1, -.02, .73, h, 8); const ea = sph(.11, fur2, q * .3, .34, -.12, h, 10); ea.scale.set(1, .8, .5); }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .25, .16, .3, h); sph(.08, white, 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); }
    const hat = grp(0, .32, -.02, h); mesh(new T.SphereGeometry(.42, 20, 10, 0, 6.2832, 0, 1.55), bry, 0, 0, 0, hat); cyl(.5, .5, .05, bry, 0, .02, .05, hat, 20); box(.06, .1, .5, bry2, 0, .4, 0, hat); const lamp = cyl(.1, .12, .1, white, 0, .16, .4, hat, 12); lamp.rotation.x = Math.PI / 2 - .4; u.lampG = sph(.08, basic({ color: 0xfff6b0 }), 0, .18, .46, hat, 10); u.hat = hat;
    u.ar = [-1, 1].map((q) => { const a = grp(q * .52, 1.2, 0, g); mesh(new T.CapsuleGeometry(.13, .4, 4, 10), fur2, 0, -.27, 0, a); return a; });
    // pico en la mano derecha
    u.pick = grp(0, -.5, .05, u.ar[1]); cyl(.04, .04, 1.0, wood, 0, .3, 0, u.pick, 8); const ph = box(.7, .09, .09, steel2, 0, .8, 0, u.pick); ph.rotation.z = .15;
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const cAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.15, 2.6, o.up || 0) + (o.wave && i ? .5 * Math.sin(t * 12) : 0) + .35 * (o.cheer || 0) * Math.sin(t * 14 + i * 3)); a.rotation.x = o.dig && i ? -1.2 + .9 * Math.sin(t * 10) : 0; }); u.pick.visible = !!o.pick; u.h.rotation.z = .1 * Math.sin(t * 4) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.hat.position.y = .32 + .22 * (o.wow || 0) * hop(t, 9); u.lampG.material.color.setHex(Math.sin(t * 6) > 0 ? 0xfff6b0 : 0xffffff); };
  function eagle(par, s = 1) { // águila con gorra azul (aduana)
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = sph(.55, feath, 0, .95, 0, g, 20); bd.scale.set(1, 1.2, .9); const be = sph(.4, toon(0x7a5338), 0, .85, .2, g, 14); be.scale.set(1, 1.2, .6);
    for (const q of [-1, 1]) { cyl(.07, .07, .4, beak, q * .22, .2, .05, g, 8); for (let k = -1; k <= 1; k++) { const c = cyl(.03, .03, .18, beak, q * .22 + k * .07, .03, .12, g, 6); c.rotation.x = Math.PI / 2; } }
    const h = grp(0, 1.75, .05, g); sph(.42, white, 0, 0, 0, h, 20).scale.set(1, .95, .95); const bk = mesh(new T.ConeGeometry(.15, .42, 12), beak, 0, -.08, .45, h); bk.rotation.x = Math.PI / 2 + .35;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .08, .34, h); sph(.08, toon(0xfff2c0), 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); const br = box(.2, .05, .05, ink, q * .17, .2, .36, h); br.rotation.z = -q * .35; }
    const cap = grp(0, .26, 0, h); mesh(new T.SphereGeometry(.43, 20, 10, 0, 6.2832, 0, 1.4), blu, 0, 0, 0, cap); const vz = cyl(.32, .32, .05, ink, 0, .03, .32, cap, 18); vz.scale.set(1, 1, .7); box(.18, .14, .03, gold, 0, .22, .38, cap); u.hat = cap;
    u.ar = [-1, 1].map((q) => { const a = grp(q * .55, 1.3, 0, g); const w = sph(.5, feath, 0, -.35, 0, a, 14); w.scale.set(.32, 1, .7); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.2, 2.2, o.up || 0) + .4 * (o.flap || 0) * Math.sin(t * 16 + i)); }); u.h.rotation.z = .08 * Math.sin(t * 3.5) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.hat.position.y = .26 + .2 * (o.wow || 0) * hop(t, 9); };
  function truck(par, m = blu) { // camión volcador de juguete, mira a +x
    const g = grp(0, 0, 0, par); box(3.0, .35, 1.3, ink, 0, .45, 0, g); const cab = grp(1.05, .62, 0, g); box(.9, 1.0, 1.25, m, 0, .5, 0, cab); box(.06, .45, 1.0, glass, .46, .72, 0, cab); box(.95, .1, 1.3, white, 0, 1.03, 0, cab);
    const bed = grp(-.5, .65, 0, g); box(1.9, .12, 1.3, m, 0, .06, 0, bed); for (const q of [-1, 1]) box(1.9, .6, .1, m, 0, .36, q * .62, bed); box(.1, .6, 1.3, m, -.92, .36, 0, bed); box(.1, .75, 1.3, m, .92, .43, 0, bed);
    for (let i = 0; i < 9; i++) nug(bed, -.6 + (i % 3) * .45, .45 + Math.floor(i / 3) * .12, (i % 2 ? -.25 : .25) * (i % 3 === 1 ? 0 : 1), 1.2, i);
    for (const [x, z] of [[-1.0, .66], [.0, .66], [1.05, .66], [-1.0, -.66], [.0, -.66], [1.05, -.66]]) { const w = cyl(.33, .33, .26, ink, x, .33, z, g, 18); w.rotation.x = Math.PI / 2; const hb = cyl(.14, .14, .28, steel, x, .33, z, g, 10); hb.rotation.x = Math.PI / 2; }
    sph(.12, basic({ color: 0xfff6b0 }), 1.52, .6, .4, g, 8); sph(.12, basic({ color: 0xfff6b0 }), 1.52, .6, -.4, g, 8); g.userData.bed = bed; g.userData.cab = cab; return g;
  }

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

  // ================= A. PENCO (x=0): plaza con kiosco, pudú con cartel NO, urna, casas, bahía atrás; cerro de arcilla (la mina) a la derecha con excavadora; sello APROBADO; cinta de 3 km
  const A = grp(0, 0, 0, scene); let pA, plA, urn, bals = [], hill, exc, stA, tape, tapeD = [], qA, fCLA; {
    const gr = mesh(new T.PlaneGeometry(240, 240), lam(0x8cc56a), 0, 0, 0, A); gr.rotation.x = -Math.PI / 2;
    const sea = mesh(new T.PlaneGeometry(240, 80), lam(0x2c6fb5), 0, .02, -58, A); sea.rotation.x = -Math.PI / 2; for (let i = 0; i < 14; i++) box(1.6, .03, .12, basic({ color: 0xbfe6ff }), -30 + i * 4.6, .05, -21 - (i % 3) * 4, A).castShadow = false;
    for (let i = 0; i < 4; i++) { const b = grp(-14 + i * 5, .05, -24 - i * 2.5, A); box(1.6, .4, .6, [redV, white, bry, navy][i], 0, .2, 0, b); box(.06, 1.2, .06, white, 0, .9, 0, b); }
    const pl = box(8, .06, 7, lam(0xeadfca), 0, .03, 0, A); pl.receiveShadow = true;
    const ks = grp(-2.6, 0, -1.6, A); cyl(1.2, 1.2, .25, cream, 0, .12, 0, ks, 8); for (let i = 0; i < 6; i++) cyl(.05, .05, 1.6, white, Math.cos(i * 1.05) * 1, 1.05, Math.sin(i * 1.05) * 1, ks, 6); const rf = mesh(new T.ConeGeometry(1.45, .8, 8), redV, 0, 2.2, 0, ks);
    const hc = [0xffd6a5, 0xa0c4ff, 0xffadad, 0xcaffbf, 0xfdffb6, 0xbdb2ff, 0xffc6ff, 0x9bf6ff];
    for (let i = 0; i < 9; i++) house(A, -10 + i * 1.6 + (i % 2) * .4, -5.0 - (i % 3) * 1.9, hc[i % 8], .9 + (i % 3) * .1, (i % 4) * .2 - .3);
    for (let i = 0; i < 6; i++) house(A, -8.5 + (i % 2) * 1.6, -1 + i * 1.3, hc[(i + 3) % 8], .85, 1.4);
    for (let i = 0; i < 6; i++) ptree(A, -12 + i * 2.2, -11 - (i % 2), .9 + (i % 3) * .15, i); for (let i = 0; i < 8; i++) ptree(A, 12.5 + (i % 2) * 1.5, -3 - i * 1.6, .9, i);
    fCLA = flagOn(A, 'CL', 2.4, 0, -2.4, 1.0);
    pA = pudu(A, 1.0); pA.position.set(-.2, 0, 1.6); pA.rotation.y = .25; plA = placard(pA, 'NO', '#e23b3b', '#ffffff'); plA.position.set(.62, .25, .3); plA.scale.setScalar(.72);
    urn = grp(1.8, 0, 2.0, A); box(1.2, .7, 1.0, wood, 0, .35, 0, urn); const gl = box(1.1, 1.0, .9, noOL(new T.MeshLambertMaterial({ color: 0xcfefff, transparent: true, opacity: .35 })), 0, 1.2, 0, urn); gl.castShadow = false; box(1.15, .08, .95, navy, 0, 1.72, 0, urn); box(.5, .09, .08, ink, 0, 1.77, 0, urn);
    for (let i = 0; i < 14; i++) { const b = plane(.36, .48, BT[i % 7 === 3 ? 0 : 1], 0, 0, 0, A); b.userData.k = i; bals.push(b); }
    // cerro de arcilla = la mina (terrazas color salmón/ocre) con excavadora
    hill = grp(6, 0, -10.5, A); { const R = [5.2, 4.3, 3.4, 2.5, 1.6]; R.forEach((r, i) => { const c = cyl(r, r + .4, .9, [clay, clay2, clay3, clay, clay2][i], 0, .45 + i * .9, 0, hill, 28); }); for (let i = 0; i < 16; i++) nug(hill, Math.cos(i * 2.4) * (1.2 + (i % 3) * .9), 2.0 + (i % 4) * .6, Math.sin(i * 2.4) * (1.2 + (i % 3) * .9), .9, i);
      exc = grp(-2.3, 2.7, 2.2, hill); box(1.4, .5, 1.0, ink, 0, .25, 0, exc); const cb = box(1.0, .9, .9, bry, .1, .95, 0, exc); box(.05, .45, .7, glass, .62, 1.1, 0, exc); const arm = grp(.6, 1.1, 0, exc); box(1.5, .2, .2, bry2, .7, .3, 0, arm).rotation.z = .5; const bk = box(.5, .45, .55, steel2, 1.4, .55, 0, arm); exc.userData.arm = arm; exc.rotation.y = -.6; }
    stA = plane(6.2, 2.9, stampT('APROBADO', 'COMITÉ DE MINISTROS · 30/11'), 0, 0, 0, A, { transparent: true });
    tape = grp(0, 0, 0, A); for (let i = 0; i < 18; i++) { const d = box(.42, .08, .16, i % 2 ? white : bry, 0, .12, 0, tape); d.userData.k = i; tapeD.push(d); }
    qA = plane(2.0, 2.0, qT, 0, 0, 0, A, { transparent: true });
    anchor('pA', pA, 0, 2.6, 0); anchor('urn', urn, 0, 2.2, 0); anchor('hill', hill, 0, 5.6, 0); anchor('tape', A, 2.3, .4, -2.7); anchor('plaza', A, 0, .4, 0); anchor('exc', hill, -2.3, 4.4, 2.2); }

  // ================= B. RECAP (x=500): pila de tierras raras con la capibara + camión de EE.UU. con águila (parte 1) → sube la bandera de Chile
  const B = grp(500, 0, 0, scene); let cB, tB, eB, fCLB, pB; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xc98a55), 0, 0, -20, B); fl.rotation.x = -Math.PI / 2;
    const pile = grp(-1.6, 0, 0, B); mesh(new T.ConeGeometry(2.0, 2.4, 9), toon(0x7b4a8a), 0, 1.2, 0, pile); for (let i = 0; i < 36; i++) { const hh = (i * .07) % 2.2, rr = 2.0 * (1 - hh / 2.4) + .05; nug(pile, Math.cos(i * 2.4) * rr, hh + .1, Math.sin(i * 2.4) * rr, 1, i); }
    cB = capi(pile, .8); cB.position.set(0, 2.35, 0); flagOn(pile, 'BR', -.9, 1.6, -.4, .7);
    tB = truck(B, blu); tB.position.set(3.2, 0, 1.4); tB.rotation.y = Math.PI; eB = eagle(tB.userData.cab, .5); eB.position.set(0, .55, 0); eB.rotation.y = Math.PI / 2; flagOn(tB, 'US', -.5, 1.2, 0, .55).rotation.y = Math.PI;
    fCLB = flagOn(B, 'CL', 6.5, 0, -1, 1.5); pB = pudu(B, .9); pB.position.set(6.0, 0, 1.6); pB.rotation.y = -.4;
    anchor('cB', cB, 0, 2.2, 0); anchor('tB', tB, 0, 2.2, 0); anchor('pB', pB, 0, 2.4, 0); }

  // ================= C. CARPETAS + CONSULTA (x=1000): 5 expedientes que se caen uno por uno con X roja; grilla de 100 votos (99 NO)
  const C = grp(1000, 0, 0, scene); const fold = [], vInst = []; let urnC, pC, gridC; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xf3e6d3), 0, 0, -20, C); fl.rotation.x = -Math.PI / 2; plane(70, 30, ctex(512, 256, (x, w, h) => { x.fillStyle = '#f7ecdc'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(31,59,115,.12)'; x.lineWidth = 3; for (let i = 0; i < 20; i++) { x.beginPath(); x.moveTo(0, i * 14); x.lineTo(w, i * 14); x.stroke(); } }), 0, 12, -10, C);
    const desk = box(12, .4, 4.5, wood, 0, 1.6, 0, C); for (const [x, z] of [[-5.6, 1.9], [5.6, 1.9], [-5.6, -1.9], [5.6, -1.9]]) box(.3, 1.6, .3, wood2, x, .8, z, C);
    const YRS = ['2016', '2016', '2016', '2018', '2023'];
    YRS.forEach((y, i) => { const g = grp(-2.4 + i * 1.2, 1.8, 0, C); const b = box(1.05, 1.5, .3, toon([0xd9a441, 0xe8916b, 0xa98bff, 0x4fa36b, 0x7fb3ff][i]), 0, 1.0, 0, g); plane(.92, .7, word(300, 230, ['TRÁMITE', y], '#fffaf0', '#15202e', 90), 0, .95, .16, g); const x = plane(1.2, 1.2, word(256, 256, '✕', null, '#e23b3b', 260), 0, .8, .28, g, { transparent: true }); g.userData = { x, k: i }; fold.push(g); });
    gridC = grp(0, 0, -.5, C); for (let i = 0; i < 100; i++) { const b = plane(.4, .53, BT[i === 57 ? 0 : 1], -2.1 + (i % 10) * .466, 2.4 + Math.floor(i / 10) * .6, 0, gridC); b.userData.k = i; vInst.push(b); }
    pC = pudu(C, .9); pC.position.set(4.6, 1.8, 1.2); pC.rotation.y = -.5; { const q = placard(pC, 'NO', '#e23b3b', '#ffffff'); q.position.set(.62, .25, .3); q.scale.setScalar(.72); }
    anchor('f0', C, -2.4, 3.6, 0); anchor('f4', C, 2.4, 3.6, 0); anchor('grid', gridC, 0, 8.4, 0); anchor('pC', pC, 0, 2.4, 0); }

  // ================= D. APROBACIÓN (x=1500): escritorio con expediente MÓDULO PENCO; sello JUNIO (comisión) y sello 30 NOV (Comité de Ministros) con 4 sillas y mazo
  const Dd = grp(1500, 0, 0, scene); let docD, st1, st2, gav, pD, chairs = []; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xd8e4f0), 0, 0, -20, Dd); fl.rotation.x = -Math.PI / 2; plane(70, 30, ctex(512, 256, (x, w, h) => { x.fillStyle = '#e4ecf5'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(31,59,115,.10)'; for (let i = 0; i < 10; i++) x.fillRect(i * 56, 0, 26, h); }), 0, 12, -10, Dd);
    box(9, .35, 4, wood2, 0, 1.5, 0, Dd); box(8.6, 1.5, .2, wood, 0, .75, 1.85, Dd); box(9.2, .06, 4.2, navy, 0, 1.7, 0, Dd);
    docD = grp(0, 1.75, .3, Dd); box(3.2, .06, 4.0, paper, 0, 0, 0, docD); const tp = plane(3.0, 3.8, ctex(480, 600, (x, w, h) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, w, h); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 58px ${FF}`; x.fillText('MÓDULO PENCO', w / 2, 90); x.font = `400 36px ${FF}`; x.fillText('TIERRAS RARAS · BIOBÍO', w / 2, 140); x.fillStyle = 'rgba(21,32,46,.3)'; for (let i = 0; i < 9; i++) x.fillRect(50, 190 + i * 40, w - 100 - (i % 3) * 50, 14); }), 0, .04, 0, docD); tp.rotation.x = -Math.PI / 2;
    st1 = plane(2.8, 1.3, stampT('APROBADO', 'COMISIÓN AMBIENTAL · JUNIO', '#2e7d5b'), 0, .07, -.9, docD, { transparent: true }); st1.rotation.x = -Math.PI / 2;
    st2 = plane(2.8, 1.3, stampT('CONFIRMADO', 'COMITÉ DE MINISTROS · 30 NOV'), 0, .09, .95, docD, { transparent: true }); st2.rotation.x = -Math.PI / 2; st2.rotation.z = .08;
    for (let i = 0; i < 4; i++) { const g = grp(-3 + i * 2, 0, -3.2, Dd); box(1.1, .2, 1.0, navy, 0, 1.0, 0, g); box(1.1, 1.6, .2, navy, 0, 1.9, -.45, g); for (const q of [-1, 1]) box(.1, 1.0, .1, ink, q * .45, .5, .35, g), box(.1, 1.0, .1, ink, q * .45, .5, -.4, g); plane(.9, .35, word(300, 110, 'MINISTRO', '#fffaf0', '#1f3b73', 70), 0, 2.4, -.33, g); g.userData.k = i; chairs.push(g); }
    gav = grp(3.6, 2.6, .8, Dd); cyl(.06, .06, 1.4, wood2, .5, 0, 0, gav, 8).rotation.z = Math.PI / 2; const gh = cyl(.3, .3, .8, wood, 0, 0, 0, gav, 14);
    pD = pudu(Dd, .9); pD.position.set(-5.4, 0, 1.6); pD.rotation.y = .6;
    anchor('docD', docD, 0, .2, 0); anchor('st1', docD, 0, .3, -.9); anchor('st2', docD, 0, .3, .95); anchor('pD', pD, 0, 2.4, 0); }

  // ================= E. BALANZA (x=2000): Aclara (casco, gota reciclada, explosivo tachado) vs. Penco (casitas + pudú); al final sube el TRIBUNAL AMBIENTAL
  const E = grp(2000, 0, 0, scene); let beam, panL, panR, bubE = [], trib, pE, ex1; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xf6dccb), 0, 0, -20, E); fl.rotation.x = -Math.PI / 2; plane(70, 30, ctex(512, 256, (x, w, h) => { x.fillStyle = '#fbe6d8'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(169,139,255,.14)'; for (let i = 0; i < 12; i++) x.fillRect(i * 46, 0, 20, h); }), 0, 12, -12, E);
    cyl(.9, 1.2, .4, wood2, 0, .2, 0, E, 24); cyl(.15, .2, 4.0, gold, 0, 2.2, 0, E, 14); sph(.3, gold, 0, 4.3, 0, E, 14);
    beam = grp(0, 4.15, 0, E); box(7.4, .18, .3, gold, 0, 0, 0, beam);
    const pan = (x) => { const g = grp(x, 0, 0, beam); for (const q of [-1, 1]) { const c = cyl(.02, .02, 1.6, ink, q * .7, -.8, 0, g, 4); c.rotation.z = q * .4; } const pp = grp(0, -1.6, 0, g); cyl(1.2, .85, .2, gold, 0, 0, 0, pp, 24); return pp; };
    panL = pan(-3.5); panR = pan(3.5);
    { const h = grp(-.4, .1, 0, panL); mesh(new T.SphereGeometry(.45, 18, 10, 0, 6.2832, 0, 1.55), bry, 0, 0, 0, h); cyl(.58, .58, .05, bry, 0, .02, .08, h, 18); const dr = sph(.32, toon(0x4fb6ff, { emissive: 0x2a7fd0, emissiveIntensity: .3 }), .5, .45, 0, panL, 16); dr.scale.set(.9, 1.2, .9); const tip = mesh(new T.ConeGeometry(.22, .4, 14), toon(0x4fb6ff), .5, .82, 0, panL); ex1 = grp(.1, .1, .6, panL); cyl(.13, .13, .55, redV, 0, .3, 0, ex1, 10); const xx = box(.8, .08, .08, ink, 0, .35, .15, ex1); xx.rotation.z = .8; const xx2 = box(.8, .08, .08, ink, 0, .35, .15, ex1); xx2.rotation.z = -.8; }
    { house(panR, -.5, 0, 0xa0c4ff, .45); house(panR, .2, -.3, 0xffadad, .45); pE = pudu(panR, .55); pE.position.set(.4, .1, .45); }
    const bub = (x, s, c) => { const g = grp(x * .78, 7.0, .6, E); const b = sph(1, white, 0, 0, 0, g, 22); b.scale.set(2.3, 1.05, .35); const tl = mesh(new T.ConeGeometry(.3, .8, 4), white, x < 0 ? .6 : -.6, -1.05, 0, g); tl.rotation.z = x < 0 ? -.5 : .5; plane(4.1, 1.7, word(820, 340, s, null, c, 110), 0, 0, .4, g, { transparent: true }); return g; };
    bubE = [bub(-3.5, ['EMPLEO Y', 'AGUA RECICLADA'], '#1f3b73'), bub(3.5, ['¡NO ES', 'COMPATIBLE!'], '#e23b3b')];
    trib = grp(0, 0, -5.5, E); { box(7, .5, 3, white, 0, .25, 0, trib); for (let i = 0; i < 6; i++) cyl(.22, .22, 3, white, -2.6 + i * 1.04, 2, .9, trib, 12); box(7.2, .5, 3.2, white, 0, 3.75, 0, trib); const ped = mesh(new T.ConeGeometry(4.2, 1.2, 3), white, 0, 4.6, 0, trib); ped.rotation.y = Math.PI / 2; ped.scale.set(1, 1, .35); plane(6.4, .9, word(1000, 140, 'TRIBUNAL AMBIENTAL', '#1f3b73', '#ffffff', 100), 0, 3.75, 1.62, trib); }
    anchor('eL', E, -3.5, 3.2, 0); anchor('eR', E, 3.5, 3.2, 0); anchor('trib', trib, 0, 5.6, 0); }

  // ================= F. PUERTO (x=2500): barco con bolsas de concentrado sale de Chile y cruza hacia el muelle de EE.UU. con el águila
  const F = grp(2500, 0, 0, scene); let ship, eF, sacks = []; {
    const sea = mesh(new T.PlaneGeometry(300, 200), lam(0x2c6fb5), 0, 0, -20, F); sea.rotation.x = -Math.PI / 2; for (let i = 0; i < 40; i++) box(1.4, .02, .1, basic({ color: 0xbfe6ff }), -30 + (i * 7.3) % 60, .03, -14 + (i * 3.1) % 22, F).castShadow = false;
    const dockCL = grp(-14, 0, 0, F); box(8, 1.2, 6, toon(0x8d8d96), 0, .6, 0, dockCL); flagOn(dockCL, 'CL', -1, 1.2, -1.5, 1.2); house(dockCL, 1.5, -1.8, 0xffd6a5, .8); ptree(dockCL, -2.5, 1.5, .8);
    const dockUS = grp(14, 0, 0, F); box(8, 1.2, 6, toon(0x8d8d96), 0, .6, 0, dockUS); flagOn(dockUS, 'US', 1.5, 1.2, -1.6, 1.2); box(2.4, 2.2, 2.2, white, -1.5, 2.3, -1.4, dockUS); plane(2.3, .6, word(640, 170, 'PLANTA EE.UU.', '#23336f', '#ffffff', 100), -1.5, 3.0, -.28, dockUS); eF = eagle(dockUS, .9); eF.position.set(-2.4, 1.2, 1.4); eF.rotation.y = -1.0;
    ship = grp(0, 0, 0, F); { const hl = new T.Shape(); hl.moveTo(-3, .6); hl.lineTo(3.2, .6); hl.lineTo(2.6, -.5); hl.lineTo(-2.6, -.5); hl.closePath(); const hg = new T.ExtrudeGeometry(hl, { depth: 1.8, bevelEnabled: false }); hg.translate(0, 0, -.9); mesh(hg, redV, 0, .4, 0, ship); box(6, .1, 1.8, white, 0, 1.02, 0, ship); box(1.2, 1.1, 1.4, white, -2.2, 1.6, 0, ship); box(1.25, .15, 1.45, navy, -2.2, 2.2, 0, ship); cyl(.18, .2, .7, ink, -2.4, 2.6, 0, ship, 10);
      for (let i = 0; i < 6; i++) { const s = grp(-.6 + (i % 3) * 1.15, 1.45, i < 3 ? -.45 : .45, ship); const b = mesh(new T.CapsuleGeometry(.38, .3, 6, 12), toon(0xf3eadb), 0, 0, 0, s); b.rotation.z = Math.PI / 2; b.scale.set(1, 1, .9); plane(.6, .35, word(240, 140, 'TR', '#a98bff', '#ffffff', 100), 0, .05, .36, s); sacks.push(s); } flagOn(ship, 'CL', 2.5, .9, 0, .55); }
    anchor('ship', ship, 0, 2.8, 0); anchor('eF', eF, 0, 2.6, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, Dd, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      const ok = t - P.ok, fin = t > P.q;
      plA.rotation.z = .12 * Math.sin(t * 7); pAnim(pA, t, { up: t < P.ok ? .55 + .25 * Math.sin(t * 6) : (fin ? .6 : .1), wow: ok > 0 && !fin ? 1 : 0, jump: t < P.ok - .3 ? 1 : 0, look: ok > 0 && ok < 4 && !fin ? .9 : 0, tilt: ok > 0 && !fin ? -.15 : 0 }); pA.rotation.y = ok > 0 && ok < 4 && !fin ? .9 : .25;
      bals.forEach((b) => { const k = b.userData.k, per = 1.1, u = ((t + k * per / 14 * 3) % per) / per; b.visible = t < P.ok + .2; b.position.set(1.8 + .3 * Math.sin(k * 2.1), mix(4.6, 1.85, u * u), 2.0 + .2 * Math.cos(k)); b.lookAt(cam.position); b.rotateZ(.3 * Math.sin(t * 5 + k)); });
      stA.visible = ok > 0 && (t < P.chi || t > P.q); const su = cl(ok / .25); stA.position.set(6, mix(15, 7.6, su * su) + .25 * land(ok - .25), -8.5); stA.scale.setScalar(Math.max(.01, mix(1.5, 1, su))); stA.lookAt(cam.position);
      const ea = exc.userData.arm; ea.rotation.z = -.2 + .35 * Math.sin(t * 3); hill.position.y = -.25 * land(ok - .25);
      const tp = ease(pr(t, P.km, P.km + 1.4)); tapeD.forEach((d) => { const k = d.userData.k, f = (k + .5) / 18; d.visible = f < tp; d.position.set(mix(.6, 4.0, f), .12, mix(.6, -6.0, f)); d.rotation.y = 1.06; });
      qA.visible = fin; qA.position.set(1.8, 4.6 + .3 * Math.sin(t * 3), 2.0); qA.lookAt(cam.position); qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4)));
    }
    if (B.visible) { cAnim(cB, t, { wave: 1 }); eAnim(eB, t, { flap: 1 }); tB.position.x = 3.2 + .1 * Math.sin(t * 5); const cu = t - P.chi; fCLB.visible = cu > 0; fCLB.position.y = mix(-3, 0, ease(pr(t, P.chi, P.chi + .6))); pB.visible = cu > 0; pB.position.x = mix(10, 6.0, ease(pr(t, P.chi, P.chi + .5))); pAnim(pB, t, { up: .6, jump: 1, wow: 1 }); }
    if (C.visible) {
      fold.forEach((g) => { const k = g.userData.k, a = P.f0 + k * P.fd, u = t - a; g.visible = t > P.f0 - .95 + k * .08; g.scale.setScalar(Math.max(.01, damp(t - (P.f0 - .95 + k * .08), 11, 5))); g.userData.x.visible = u > 0; g.userData.x.scale.setScalar(Math.max(.01, mix(2, 1, cl(u / .18) ** 2))); g.rotation.x = -mix(0, 1.45, ease(pr(t, a + .25, a + .6))); g.visible = g.visible && t < P.vote; });
      vInst.forEach((b) => { const k = b.userData.k, u = t - P.vote - (k % 10) * .03 - Math.floor(k / 10) * .07; b.visible = u > 0; b.scale.setScalar(Math.max(.01, damp(u, 12, 5))); });
      gridC.visible = t > P.vote - .1; pAnim(pC, t, { up: t > P.no ? .9 : .2, cheer: t > P.no ? 1 : 0, jump: t > P.no ? 1 : 0, wow: t > P.f0 && t < P.vote ? .6 : 0 });
    }
    if (Dd.visible) {
      const u1 = t - P.s1, u2 = t - P.s2; st1.visible = u1 > 0; st1.position.y = .07 + mix(3, 0, cl(u1 / .2) ** 2); st2.visible = u2 > 0; st2.position.y = .09 + mix(3, 0, cl(u2 / .2) ** 2); docD.position.y = 1.75 - .06 * land(u1 - .2) - .08 * land(u2 - .2);
      chairs.forEach((g) => { const k = g.userData.k, u = t - P.com - k * .1; g.visible = u > 0; g.scale.setScalar(Math.max(.01, damp(u, 11, 5))); });
      const gu = t - P.s2 + .2; gav.rotation.z = gu > 0 && gu < .5 ? -1.2 * Math.sin(gu / .5 * Math.PI) : 0; gav.visible = t > P.com;
      pAnim(pD, t, { wow: t > P.s1 ? 1 : 0, up: t > P.s2 ? .8 : 0, look: -.4, tilt: t > P.s2 ? .2 : 0 });
    }
    if (E.visible) { const tl = mix(0, .2, ease(pr(t, P.pA, P.pA + .5))) - mix(0, .4, ease(pr(t, P.pM, P.pM + .5))); beam.rotation.z = tl + .04 * Math.sin(t * 2.4); panL.rotation.z = -beam.rotation.z; panR.rotation.z = -beam.rotation.z;
      bubE.forEach((b, i) => { const u = t - [P.pA, P.pM][i]; b.visible = u > 0; b.scale.setScalar(Math.max(.01, .8 * damp(u, 10, 4))); b.lookAt(cam.position); });
      ex1.rotation.y = t * 1.5; pAnim(pE, t, { up: t > P.pM ? .8 : .2, cheer: t > P.pM ? 1 : 0 });
      const tu = t - P.trib; trib.visible = tu > 0; trib.position.y = mix(-6, 0, ease(cl(tu / .6))); }
    if (F.visible) { const u = ease(pr(t, P.sail, P.sail + 3.6)); ship.position.set(mix(-8.5, 8.5, u), .1 * Math.sin(t * 3), 1.0); ship.rotation.z = .03 * Math.sin(t * 2.2); ship.rotation.x = .02 * Math.sin(t * 2.7);
      eAnim(eF, t, { up: t > P.usa ? .9 : .3, flap: t > P.usa ? 1 : 0, wow: t > P.usa ? 1 : 0 }); }
  } };
}
