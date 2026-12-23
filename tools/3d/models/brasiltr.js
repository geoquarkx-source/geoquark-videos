// Brasil y las tierras raras (PARTE 1 de "Tierras raras de Latinoamérica"): cinco decorados (x = 0/500/1000/1500/2000). Esquemas, no a escala.
//  MINA a cielo abierto con pila brillante, capibara minera, camión de EE.UU. con águila, barrera, licencia sellada, impuesto, cartel de venta (0)
//  IMANES (500) · TORRES de reservas China/Brasil (1000) · ADUANA con cinta y sello 37,5 % (1500) · BALANZA de posturas (2000)
// Reusables: capi() capibara con casco de minero, eagle() águila con gorra, truck() camión de juguete, nug() pepita brillante, magnet().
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
  const SK = [skT('#2a9fd6', '#8fd8e8', '#fff1b8'), skT('#f3e9d2', '#faf3e3', '#fffaf0'), skT('#ff8a5c', '#ffc58f', '#fff0cf'), skT('#3aa8e0', '#a8e2f0', '#effbff'), skT('#ff9fb8', '#ffd0c2', '#fff2dc')];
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

  // ================= A. MINA A CIELO ABIERTO (x=0): hoyo con terrazas, pila brillante, capibara, camino con camión y barrera
  const A = grp(0, 0, 0, scene); let pileA, cA, trk, eA, barA, docA, stampA, coins = [], sold, fUS, fBR, sign, qA, rays = []; {
    const R = [7.5, 6.3, 5.1, 3.9, 2.7], dz = .65;
    const gr = mesh(new T.RingGeometry(R[0], 120, 64), lam(0x8fc24a, { side: T.DoubleSide }), 0, 0, 0, A); gr.rotation.x = -Math.PI / 2;
    for (let i = 0; i < R.length; i++) { const y = -i * dz, m = [earth, earth2, earth, earth2, earth3][i];
      const w = mesh(new T.CylinderGeometry(R[i], R[i], dz, 56, 1, true), lam([0xb4683a, 0x9a5530, 0xb4683a, 0x8c4a2a, 0x7a3f24][i], { side: T.BackSide }), 0, y - dz / 2, 0, A, false); w.receiveShadow = true;
      if (i < R.length - 1) { const st = mesh(new T.RingGeometry(R[i + 1], R[i], 56), lam([0xe0a066, 0xd49058, 0xe0a066, 0xc98450][i], { side: T.DoubleSide }), 0, y - dz, 0, A, false); st.rotation.x = -Math.PI / 2; st.receiveShadow = true; } }
    const bot = mesh(new T.CircleGeometry(R[4], 48), lam(0x8a4a2c), 0, -R.length * dz, 0, A, false); bot.rotation.x = -Math.PI / 2; bot.receiveShadow = true;
    // pila de tierras raras en el centro
    pileA = grp(0, -R.length * dz, 0, A); { const m = mesh(new T.ConeGeometry(2.3, 3.0, 9), toon(0x7b4a8a), 0, 1.5, 0, pileA); m.rotation.y = .3; const r = rnd(5); for (let i = 0; i < 60; i++) { const a = r() * 6.28, hh = r() * 2.8, rr = (2.3 * (1 - hh / 3.0)) + .05; nug(pileA, Math.cos(a) * rr, hh + .1, Math.sin(a) * rr, .9 + r() * .9, i); } for (let i = 0; i < 6; i++) { const b = mesh(new T.PlaneGeometry(.25, 3.5), basic({ color: NC[i % 4], transparent: true, opacity: .35, side: T.DoubleSide, depthWrite: false }), 0, 3.6, 0, pileA, false); b.rotation.y = i * .52; rays.push(b); } }
    cA = capi(pileA, .95); cA.position.set(0, 2.95, 0); fBR = flagOn(pileA, 'BR', -.75, 2.55, -.35, .8); fUS = flagOn(pileA, 'US', .75, 2.55, -.35, .8);
    // camino y camión (llega por +x desde la derecha, sobre la terraza superior)
    const road = box(16, .06, 2.0, lam(0x6d6d75), 15, .03, 2.0, A); road.receiveShadow = true; for (let i = 0; i < 7; i++) box(.9, .07, .12, basic({ color: 0xffffff }), 9 + i * 2.2, .05, 2.0, A).castShadow = false;
    trk = truck(A, blu); trk.rotation.y = Math.PI; eA = eagle(trk.userData.cab, .5); eA.position.set(0, .55, 0); eA.rotation.y = Math.PI / 2; const fT = flagOn(trk, 'US', -.5, 1.2, 0, .55); fT.rotation.y = Math.PI;
    // barrera
    barA = grp(8.3, 0, 2.0, A); { box(.5, 1.2, .5, bry, 0, .6, -1.35, barA); const arm = grp(0, 1.05, -1.35, barA); for (let i = 0; i < 7; i++) box(.24, .2, .5, i % 2 ? white : red, 0, 0, .3 + i * .48, arm); barA.userData.arm = arm; const sg = grp(0, 0, 1.6, barA); cyl(.06, .06, 2.6, ink, 0, 1.3, 0, sg, 8); plane(2.4, .9, word(640, 240, 'FECHADO', '#e0303f', '#ffffff', 170, '#ffffff'), 0, 2.4, 0, sg); sg.rotation.y = Math.PI / 2; barA.userData.sg = sg; }
    // licencia + sello + monedas de impuesto
    docA = grp(6.0, 2.4, 4.2, A); plane(2.6, 3.2, ctex(520, 640, (x, w, h) => { x.fillStyle = '#fff8e8'; x.fillRect(0, 0, w, h); x.strokeStyle = '#0f9a4a'; x.lineWidth = 16; x.strokeRect(10, 10, w - 20, h - 20); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('LICENCIA DE', w / 2, 100); x.fillText('EXPORTACIÓN', w / 2, 170); x.fillStyle = 'rgba(21,32,46,.35)'; for (let i = 0; i < 7; i++) x.fillRect(60, 230 + i * 44, w - 120 - (i % 3) * 60, 16); x.fillStyle = '#15202e'; x.font = `400 44px ${FF}`; x.fillText('DESTINO: EE.UU.', w / 2, 590); }), 0, 0, 0, docA);
    stampA = plane(2.5, 1.0, ctex(640, 256, (x) => { x.translate(320, 128); x.rotate(-.12); x.strokeStyle = '#e0303f'; x.lineWidth = 22; x.strokeRect(-290, -100, 580, 200); x.fillStyle = '#e0303f'; x.textAlign = 'center'; x.font = `400 160px ${FF}`; x.fillText('NEGADA', 0, 58, 540); }), 0, -.1, .03, docA, { transparent: true });
    for (let i = 0; i < 9; i++) { const c = cyl(.32, .32, .12, gold, 0, 0, 0, A, 20); c.userData.k = i; coins.push(c); }
    // cartel "SERRA VERDE" + VENDIDA
    sign = grp(0, 0, -9.0, A); { for (const q of [-1, 1]) cyl(.08, .08, 2.6, wood2, q * 1.6, 1.3, 0, sign, 8); plane(3.8, 1.3, word(760, 260, ['MINA', 'SERRA VERDE'], '#0f9a4a', '#ffd21f', 96, '#ffd21f'), 0, 2.1, .05, sign); sold = plane(3.2, 1.0, word(640, 200, 'VENDIDA', '#c8202f', '#ffffff', 150), 0, 1.0, .12, sign); sign.rotation.y = 0; }
    qA = plane(1.6, 1.6, qT, 0, 0, 0, A, { transparent: true });
    // camioncitos y árboles alrededor
    const r = rnd(11); for (let i = 0; i < 16; i++) { const a = r() * 6.28, d = 10 + r() * 14; if ((Math.abs(Math.sin(a)) < .3 && Math.cos(a) > 0) || Math.sin(a) > -.2) continue; const tg = grp(Math.cos(a) * d, 0, Math.sin(a) * d - 4, A); cyl(.12, .16, .8, wood2, 0, .4, 0, tg, 8); sph(.75 + r() * .4, toon([0x2fa05a, 0x4cbf5a, 0x1f8a4a][i % 3]), 0, 1.25, 0, tg, 10); }
    anchor('pile', pileA, 0, 3.0, 0); anchor('capi', cA, 0, 2.3, 0); anchor('trk', trk, .8, 2.2, 0); anchor('bar', barA, 0, 2.9, 1.6); anchor('doc', docA, 0, 1.7, 0); anchor('sign', sign, 0, 2.9, 0); anchor('fus', fUS, 0, 3.2, 0); }

  // ================= B. IMANES (x=500): pepita → imán; auto, celular y misil vuelan y se pegan
  const B = grp(500, 0, 0, scene); let mag, it = {}, pB, cB, sparks = []; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xf1e4c8), 0, 0, -20, B); fl.rotation.x = -Math.PI / 2; plane(60, 30, ctex(512, 256, (x, w, h) => { x.fillStyle = '#faf1de'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(15,154,74,.12)'; for (let i = 0; i < 16; i++) for (let j = 0; j < 8; j++) { x.beginPath(); x.moveTo(i * 34 + (j % 2) * 17, j * 34 + 4); x.lineTo(i * 34 + 14 + (j % 2) * 17, j * 34 + 18); x.lineTo(i * 34 + (j % 2) * 17, j * 34 + 32); x.lineTo(i * 34 - 14 + (j % 2) * 17, j * 34 + 18); x.fill(); } }), 0, 10, -10, B);
    const tb = grp(0, 0, 0, B); box(13, .5, 6, wood, 0, .25, 0, tb); box(13.2, .12, 6.2, brg, 0, .52, 0, tb);
    pB = grp(0, .58, 1.4, B); for (let i = 0; i < 14; i++) nug(pB, Math.cos(i * 2.4) * (.2 + i * .04), .1 + (i % 4) * .12, Math.sin(i * 2.4) * (.2 + i * .03), 1.4, i);
    mag = grp(0, .55, -.6, B); { const s = new T.Shape(); s.absarc(0, 0, 1.3, 0, Math.PI, false); s.lineTo(-.6, 0); s.absarc(0, 0, .6, Math.PI, 0, true); s.closePath(); const g = new T.ExtrudeGeometry(s, { depth: .8, bevelEnabled: false, curveSegments: 24 }); g.translate(0, 0, -.4); mesh(g, red, 0, 2.0, 0, mag); for (const q of [-1, 1]) box(.7, 1.2, .82, steel, q * .95, 1.4, 0, mag); }
    it.car = grp(0, 0, 0, B); { const c = it.car; box(2.2, .55, 1.15, toon(0x22b8a8), 0, .5, 0, c); box(1.2, .48, 1.05, glass, -.1, .98, 0, c); box(1.25, .08, 1.1, toon(0x22b8a8), -.1, 1.24, 0, c); for (const [x, z] of [[-.75, .58], [.75, .58], [-.75, -.58], [.75, -.58]]) { const w = cyl(.28, .28, .2, ink, x, .28, z, c, 16); w.rotation.x = Math.PI / 2; } plane(.7, .7, word(200, 200, '⚡', null, '#ffd21f', 150), 0, .52, .59, c, { transparent: true }); c.scale.setScalar(.75); }
    it.ph = grp(0, 0, 0, B); { const c = it.ph; box(.9, 1.7, .14, ink, 0, .85, 0, c); box(.78, 1.5, .02, glow(0x4fe3d0), 0, .85, .08, c); }
    it.mi = grp(0, 0, 0, B); { const c = it.mi; cyl(.26, .26, 2.0, white, 0, 1.0, 0, c, 14); mesh(new T.ConeGeometry(.26, .55, 14), red, 0, 2.27, 0, c); for (let i = 0; i < 4; i++) { const f = box(.04, .45, .45, red, Math.cos(i * Math.PI / 2) * .3, .3, Math.sin(i * Math.PI / 2) * .3, c); f.rotation.y = i * Math.PI / 2; } c.scale.setScalar(.8); }
    cB = capi(B, .8); cB.position.set(-3.2, .55, 1.6); cB.rotation.y = .5;
    for (let i = 0; i < 14; i++) { const s = mesh(new T.OctahedronGeometry(.09, 0), basic({ color: NC[i % 4] }), 0, 0, 0, B, false); s.userData.k = i; sparks.push(s); }
    anchor('mag', mag, 0, 3.5, 0); anchor('car', B, -2.1, 3.0, -.2); anchor('ph', B, 0, 4.4, -.2); anchor('mi', B, 2.1, 3.0, -.2); anchor('pB', pB, 0, .7, 0); }
  function glow(c) { return basic({ color: c }); }

  // ================= C. TORRES de reservas (x=1000): cada losa = 2 millones de t. China 22 losas, Brasil 10,5 (con plantas encima: sin explotar)
  const C = grp(1000, 0, 0, scene); const slC = [], slB = []; let cC, vines = [], fCN, fBR2; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xf4c08a), 0, 0, -20, C); fl.rotation.x = -Math.PI / 2; for (const [x, z, s] of [[-16, -22, 10], [14, -26, 13], [2, -34, 11]]) { const m = sph(1, lam(0xe89a6a), x, -1, z, C, 20); m.scale.set(s, s * .55, s * .5); }
    const hS = .34; for (let i = 0; i < 22; i++) { const o = box(2.2, hS - .04, 2.2, i % 2 ? toon(0xe8423a) : toon(0xd02f2a), -1.9, hS / 2 + i * hS, 0, C); o.userData.k = i; slC.push(o); }
    for (let i = 0; i < 11; i++) { const hh = i === 10 ? hS / 2 : hS; const o = box(2.2, hh - .04, 2.2, i % 2 ? brg : brg2, 1.9, hh / 2 + i * hS, 0, C); o.userData.k = i; slB.push(o); }
    for (let i = 0; i < 14; i++) { const v = sph(.42, toon([0x2fa05a, 0x5fc84a, 0x1f8a4a][i % 3]), 1.9 + Math.cos(i * 2.2) * 1.2, 0, Math.sin(i * 2.2) * 1.2 + .3, C, 10); v.scale.set(1, .8, 1); v.userData.k = i; vines.push(v); }
    fCN = flagOn(C, 'CN', -1.9, 0, 0, .7); fBR2 = flagOn(C, 'BR', 1.9, 0, 0, .7);
    cC = capi(C, .75); cC.position.set(3.4, 0, 1.4); cC.rotation.y = -.5;
    for (let i = 0; i < 6; i++) { const pd = sph(.4, toon(0xffffff), 0, 0, 0, C, 10); pd.visible = false; }
    anchor('tCN', C, -1.9, 8.4, 0); anchor('tBR', C, 1.9, 4.6, 0); anchor('cC', cC, 0, 1.8, 0); }

  // ================= D. ADUANA (x=1500): cinta con 5 cajas de Brasil hacia la cabina de EE.UU.; 1 de cada 5 recibe el sello 37,5 %
  const Dd = grp(1500, 0, 0, scene); const crates = []; let booth, eD, hammer, tagT, fD1, fD2; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xdfe9ef), 0, 0, -20, Dd); fl.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 30; i++) box(.06, .01, 40, basic({ color: 0xc9d6df }), -30 + i * 2, .005, -5, Dd).castShadow = false;
    const belt = grp(0, 0, 0, Dd); box(14, .5, 1.6, ink, 0, .6, 0, belt); for (let i = 0; i < 15; i++) { const w = cyl(.22, .22, 1.62, steel2, -6.5 + i * .93, .6, 0, belt, 10); w.rotation.x = Math.PI / 2; } for (const x of [-6, -2, 2, 6]) box(.2, .6, 1.4, steel2, x, .3, 0, belt);
    tagT = word(512, 256, '37,5 %', '#e0303f', '#ffffff', 170, '#ffffff');
    for (let i = 0; i < 10; i++) { const g = grp(0, 0, 0, Dd); box(1.0, .8, 1.0, i % 2 ? toon(0xc58a4a) : toon(0xb37a3c), 0, .4, 0, g); box(1.02, .12, 1.02, brg, 0, .55, 0, g); plane(.8, .55, FL.BR, 0, .45, .51, g); const tg = plane(.95, .48, tagT, 0, 1.25, .3, g, { transparent: true }); tg.rotation.x = -.2; g.userData.tag = tg; g.userData.k = i; crates.push(g); }
    booth = grp(5.2, 0, -1.9, Dd); box(2.2, 2.6, 1.6, white, 0, 1.3, 0, booth); box(2.4, .3, 1.8, blu, 0, 2.75, 0, booth); box(1.6, .9, .05, glass, 0, 1.8, .81, booth); plane(2.2, .55, word(640, 160, 'ADUANA EE.UU.', '#23336f', '#ffffff', 110), 0, 3.25, .5, booth);
    eD = eagle(booth, .75); eD.position.set(0, 1.2, 1.0);
    hammer = grp(3.4, 3.6, 0, Dd); { cyl(.06, .06, 1.6, wood2, 0, .8, 0, hammer, 8); const hd = box(.9, .5, .9, red, 0, 0, 0, hammer); plane(.85, .85, word(256, 256, '%', null, '#ffffff', 220), 0, -.26, 0, hammer).rotation.x = Math.PI / 2; }
    fD1 = flagOn(Dd, 'BR', -7.6, 0, -1.2, .8); fD2 = flagOn(Dd, 'US', 7.4, 0, -1.2, .8);
    anchor('booth', booth, 0, 4.0, 0); anchor('hit', Dd, 3.4, 1.9, 0); anchor('brS', Dd, -6.5, 2.0, 0); }

  // ================= E. BALANZA de posturas (x=2000)
  const E = grp(2000, 0, 0, scene); let beam, eE, cE, bubE = [], panL, panR; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xffd8c8), 0, 0, -20, E); fl.rotation.x = -Math.PI / 2; plane(60, 30, ctex(512, 256, (x, w, h) => { x.fillStyle = '#ffe6da'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(224,48,63,.10)'; for (let i = 0; i < 12; i++) x.fillRect(i * 46, 0, 20, h); }), 0, 10, -10, E);
    cyl(.9, 1.2, .4, wood2, 0, .2, 0, E, 24); cyl(.15, .2, 4.0, gold, 0, 2.2, 0, E, 14); sph(.3, gold, 0, 4.3, 0, E, 14);
    beam = grp(0, 4.15, 0, E); box(7.2, .18, .3, gold, 0, 0, 0, beam);
    const pan = (x) => { const g = grp(x, 0, 0, beam); for (const q of [-1, 1]) { const c = cyl(.02, .02, 1.6, ink, q * .7, -.8, 0, g, 4); c.rotation.z = q * .4; } const pp = grp(0, -1.6, 0, g); cyl(1.1, .8, .2, gold, 0, 0, 0, pp, 24); return pp; };
    panL = pan(-3.4); panR = pan(3.4);
    eE = eagle(panL, .7); eE.position.set(0, .1, 0); cE = capi(panR, .65); cE.position.set(0, .1, 0);
    const bub = (x, s, c) => { const g = grp(x * .72, 6.7, .6, E); g.userData.s = .8; const b = sph(1, white, 0, 0, 0, g, 22); b.scale.set(2.3, 1.05, .35); const tl = mesh(new T.ConeGeometry(.3, .8, 4), white, x < 0 ? .6 : -.6, -1.05, 0, g); tl.rotation.z = x < 0 ? -.5 : .5; plane(4.1, 1.7, word(820, 340, s, null, c, 118), 0, 0, .4, g, { transparent: true }); return g; };
    bubE = [bub(-3.4, ['¡PERJUDICA A', 'NUESTROS PRODUCTORES!'], '#23336f'), bub(3.4, ['¡SOBERANÍA!'], '#0b6e36')];
    flagOn(E, 'US', -6.4, 0, -1.5, .9); flagOn(E, 'BR', 6.0, 0, -1.5, .9);
    anchor('eE', E, -3.4, 4.6, 0); anchor('cE', E, 3.4, 4.6, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, Dd, E];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(4, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      // pila que late y rayos
      pileA.children.forEach((o) => { if (o.isMesh && o.geometry.type === 'IcosahedronGeometry') o.rotation.y += 0; }); rays.forEach((b, i) => { b.rotation.y = i * .52 + t * .6; b.material.opacity = .22 + .18 * Math.sin(t * 5 + i); });
      // camión llega y frena ante la barrera
      const tr = ease(pr(t, 0, P.brake)); trk.position.set(mix(22, 10.4, tr) - .35 * land(t - P.brake), .0, 2.0); trk.rotation.z = -.05 * land(t - P.brake);
      trk.userData.cab.rotation.z = 0; eAnim(eA, t, { wow: t > P.brake ? 1 : 0, flap: t > P.brake && t < P.brake + 1.2 ? 1 : 0 });
      const ba = barA.userData.arm, bd = t - P.gate; ba.rotation.x = bd > 0 ? -mix(Math.PI / 2, 0, cl(bd / .25) ** 2) + .15 * land(bd - .25) : -Math.PI / 2;
      // capibara: saluda; se sorprende con la venta
      cAnim(cA, t, { wave: t < P.gate ? 1 : 0, up: t > P.gate && t < P.gate + 1 ? .8 : 0, wow: t > P.sold ? 1 : 0, cheer: t > P.gate && t < P.gate + 1 ? 1 : 0, look: t > P.sold ? .9 : 0 }); cA.rotation.y = mix(.6, -.2, ease(pr(t, P.sold, P.sold + .5)));
      // bandera de EE.UU. que sube en el mástil (venta)
      fUS.visible = t > P.sold - .1; fUS.position.y = mix(-.5, 2.55, ease(pr(t, P.sold, P.sold + .7)));
      // licencia + sello NEGADA (cae) + monedas que caen (impuesto)
      const du = t - P.doc; docA.visible = du > 0 && t < P.tax + 2.4; docA.scale.setScalar(Math.max(.01, damp(du, 9, 4))); docA.lookAt(cam.position);
      const su = t - P.stamp; stampA.visible = su > 0; stampA.scale.setScalar(Math.max(.01, mix(2.2, 1, cl(su / .2) ** 2) + .15 * land(su - .2)));
      coins.forEach((c) => { const k = c.userData.k, u = t - P.tax - k * .12; c.visible = u > 0 && t < P.sold - .2; const d = cl(u / .3) ** 2; c.position.set(9.6, mix(7, .06 + k * .12, d) + .2 * land(u - .3), 4.2); c.rotation.y = t * 2; });
      // cartel SERRA VERDE + VENDIDA
      const sg = t - P.sign; sign.visible = sg > 0; sign.scale.setScalar(Math.max(.01, 1.7 * damp(sg, 10, 4))); const so = t - P.sold; sold.visible = so > 0; sold.scale.setScalar(Math.max(.01, mix(2, 1, cl(so / .2) ** 2))); sold.rotation.z = -.12;
      qA.visible = t > P.q; qA.position.set(0, 3.2 + 1.9 + .3 * Math.sin(t * 3), 0); qA.lookAt(cam.position); qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4)));
    }
    if (B.visible) {
      const mu = t - P.mag; mag.visible = mu > 0; mag.scale.setScalar(Math.max(.01, damp(mu, 10, 4))); mag.rotation.y = .25 * Math.sin(t * 1.5); pB.scale.setScalar(Math.max(.01, 1 - ease(pr(t, P.mag - .1, P.mag + .3)))); pB.rotation.y = t;
      const fly = (o, a, from, to, rz) => { const u = t - a, k = cl(u / .45); o.visible = u > 0; const e = k * k; o.position.set(mix(from[0], to[0], e), mix(from[1], to[1], e) + 1.5 * Math.sin(k * Math.PI) * (1 - k), mix(from[2], to[2], e)); o.rotation.set(0, (1 - k) * 6, rz + .12 * land(u - .45)); };
      fly(it.car, P.car, [-9, 1, 3], [-2.1, 1.75, -.2], -.5); fly(it.ph, P.ph, [0, 9, 4], [0, 3.45, -.2], 0); fly(it.mi, P.mi, [9, 1, 3], [2.0, 1.4, -.2], .45);
      sparks.forEach((s) => { const k = s.userData.k, tt = [P.car, P.ph, P.mi][k % 3], u = t - tt - .45; s.visible = u > 0 && u < .6; const a = k * .9; s.position.set([-2.1, 0, 2.1][k % 3] + Math.cos(a) * u * 4, [2.2, 3.8, 2.0][k % 3] + Math.sin(a) * u * 4, .4); });
      cAnim(cB, t, { wow: t > P.mi ? 1 : 0, cheer: t > P.mi ? 1 : 0, look: .3 });
    }
    if (C.visible) {
      const gC = ease(pr(t, P.tcn, P.tcn + 1.4)), gB = ease(pr(t, P.tbr, P.tbr + 1.0));
      slC.forEach((o) => { const k = o.userData.k; o.visible = k < gC * 22 + .01; o.scale.y = 1; }); slB.forEach((o) => { const k = o.userData.k; o.visible = k < gB * 11 + .01; });
      const hC = .34 * Math.ceil(gC * 22 - .01), hB = .34 * Math.min(10.5, Math.ceil(gB * 11 - .01)); fCN.position.y = Math.max(0, hC); fBR2.position.y = Math.max(0, hB - (gB > .99 ? .17 : 0)); fCN.visible = gC > 0; fBR2.visible = gB > 0;
      vines.forEach((v) => { const k = v.userData.k, u = t - P.vine - k * .06; v.visible = u > 0; v.position.y = (k % 4) * .85 + .3; v.scale.setScalar(Math.max(.01, damp(u, 10, 4))); });
      cAnim(cC, t, { pick: 1, dig: t > P.vine ? 1 : 0, wow: t > P.tbr && t < P.vine ? 1 : 0 });
    }
    if (Dd.visible) {
      crates.forEach((g) => { const k = g.userData.k, x = ((t * 1.25 + k * 2.2) % 22) - 11; g.position.set(x, .85, 0); g.visible = Math.abs(x) < 7.2; const tagged = k % 5 === 0; g.userData.tag.visible = tagged && x > 3.4; g.scale.setScalar(tagged && x > 3.4 && x < 3.9 ? 1 - .15 * Math.sin((x - 3.4) / .5 * Math.PI) : 1); });
      // martillo: golpea cuando una caja marcada pasa por x=3.4
      let hitU = 9; crates.forEach((g) => { if (g.userData.k % 5 === 0) { const x = g.position.x; if (x > 3.4 && x < 4.6) hitU = Math.min(hitU, (x - 3.4) / 1.25); } }); const hk = t > P.tar ? (hitU < 1 ? Math.exp(-hitU * 6) : 0) : 0; hammer.position.y = mix(3.6, 2.35, hk); hammer.visible = t > P.tar - .3;
      eAnim(eD, t, { up: t > P.tar && hitU < .4 ? .7 : 0, wow: t > P.tar ? .5 : 0 });
    }
    if (E.visible) { const tl = mix(0, .22, ease(pr(t, P.pUS, P.pUS + .5))) - mix(0, .44, ease(pr(t, P.pBR, P.pBR + .5))); beam.rotation.z = tl + .04 * Math.sin(t * 2.4); panL.rotation.z = -beam.rotation.z; panR.rotation.z = -beam.rotation.z; panL.parent.rotation.z = 0;
      bubE.forEach((b, i) => { const u = t - [P.pUS, P.pBR][i]; b.visible = u > 0; b.scale.setScalar(Math.max(.01, .8 * damp(u, 10, 4))); b.lookAt(cam.position); });
      eAnim(eE, t, { flap: t > P.pUS && t < P.pBR ? 1 : 0, up: t > P.pUS && t < P.pBR ? .4 : 0 }); cAnim(cE, t, { cheer: t > P.pBR ? 1 : 0, up: t > P.pBR ? .6 : 0 });
    }
  } };
}
