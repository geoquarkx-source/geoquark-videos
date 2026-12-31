// Perú compró 24 F-16 Block 70 y la "piconería" de Chile (reel 31/12/2026, parte 2 de los cazas). Siete decorados (x = 0..3000, se elige por la x de la mira):
//  GANCHO (0): pista en el desierto junto al Pacífico, F-16 Block 70 peruano que aterriza con moño + 12 más; pudú chileno con binoculares que se pone colorado (¡HMPF!)
//  DINERO (500): contrato que se firma + montaña de fajos de dólares; CHILE (1000): 46 F-16, 36 con bandera holandesa (usados); PERÚ (1500): Mirage y MiG-29 a la chatarra, entra el Block 70
//  ABRIL (2000): botón POSTERGAR, águila de EE.UU. con megáfono, sillas de ministros que se caen; INUNDACIÓN (2500): pueblo con agua que sube y lluvia; TALLER CHILE (3000): F-16 con brazos robot (M6.6) + F-5 y calendario 2030
// Reusables nuevos: f16b70(), mirage(), mig(), f5(), pudu(), eagle(), stack() (fajo de billetes), house().
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, 3, 12, 0, 1, 0]] }, p);
  for (const k of ['p24', 'chi0', 'pic', 'ocho', 'tres', 'celos', 'n46', 'usad', 'blk', 'nuev', 'reem', 'mir', 'mig', 'fren', 'eeuu', 'herr', 'ren', 'inun', 'exm', 'f5', 'h2030']) if (P[k] === undefined) P[k] = N;
  cam.fov = 52; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6);
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 30); x.fill(); } if (bd) { x.strokeStyle = bd; x.lineWidth = 14; x.beginPath(); x.roundRect(10, 10, w - 20, h - 20, 26); x.stroke(); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const hemi = new T.HemisphereLight(0xf4fbff, 0x7a8a9a, 1.5); scene.add(hemi); const sun = new T.DirectionalLight(0xfff2dc, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 160; } scene.add(sun, sun.target);
  // paleta "cielo de exhibición": celeste cielo, azul y amarillo sueco, rojo y azul marino EE.UU., gris metal, crema, menta
  const ink = toon(0x151a26), white = toon(0xffffff), cream = toon(0xfff4dc), gray = toon(0x9aa6b4), gray2 = toon(0x6c7886), dark = toon(0x2a2f38), navy = toon(0x1f2f5e), red = toon(0xd9312b), yel = toon(0xffcc00), sbl = toon(0x0a5ca8), glass = toon(0x3a4a66, { emissive: 0x18304a }), gold = toon(0xf2b134), asph = toon(0x4a525c), grass = toon(0x8fcf6a), wood = toon(0xb07a46), mint = toon(0x5fd3b0), cel = toon(0x74c4f0), steel = toon(0xcfd6e0), org = toon(0xff8a1f);
  // ---- BANDERAS
  const FT = {
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    SE: ctex(320, 200, (x) => { x.fillStyle = '#006aa7'; x.fillRect(0, 0, 320, 200); x.fillStyle = '#fecc00'; x.fillRect(100, 0, 40, 200); x.fillRect(0, 80, 320, 40); }),
    BR: ctex(300, 210, (x) => { x.fillStyle = '#009c3b'; x.fillRect(0, 0, 300, 210); x.fillStyle = '#ffdf00'; x.beginPath(); x.moveTo(150, 18); x.lineTo(282, 105); x.lineTo(150, 192); x.lineTo(18, 105); x.fill(); x.fillStyle = '#002776'; x.beginPath(); x.arc(150, 105, 52, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 8; x.beginPath(); x.arc(150, 150, 75, -2.3, -.84); x.stroke(); }),
    CO: ctex(300, 200, (x, w, h) => { x.fillStyle = '#fcd116'; x.fillRect(0, 0, w, 100); x.fillStyle = '#003893'; x.fillRect(0, 100, w, 50); x.fillStyle = '#ce1126'; x.fillRect(0, 150, w, 50); }),
    AR: ctex(300, 200, (x) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, 300, 200); x.fillStyle = '#fff'; x.fillRect(0, 67, 300, 66); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(150, 100, 20, 0, 7); x.fill(); }),
    PE: ctex(300, 200, (x) => { x.fillStyle = '#d91023'; x.fillRect(0, 0, 300, 200); x.fillStyle = '#fff'; x.fillRect(100, 0, 100, 200); }),
    CL: ctex(300, 200, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 300, 100); x.fillStyle = '#d52b1e'; x.fillRect(0, 100, 300, 100); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 100, 100); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? 12 : 30; x[i ? 'lineTo' : 'moveTo'](50 + Math.cos(a) * q, 50 + Math.sin(a) * q); } x.fill(); }),
    NL: ctex(300, 200, (x) => { x.fillStyle = '#ae1c28'; x.fillRect(0, 0, 300, 67); x.fillStyle = '#fff'; x.fillRect(0, 67, 300, 66); x.fillStyle = '#21468b'; x.fillRect(0, 133, 300, 67); }),
    DK: ctex(300, 200, (x) => { x.fillStyle = '#c8102e'; x.fillRect(0, 0, 300, 200); x.fillStyle = '#fff'; x.fillRect(90, 0, 30, 200); x.fillRect(0, 85, 300, 30); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.15, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FT[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  // ---- piezas planas extruidas (alas, colas) a partir de un polígono en (x, z) o (x, y)
  const flatXZ = (pts, th, m, par, y = 0) => { const sh = new T.Shape(pts.map(([a, b]) => new T.Vector2(a, b))); const g = new T.ExtrudeGeometry(sh, { depth: th, bevelEnabled: false }); g.rotateX(-Math.PI / 2); g.translate(0, -th / 2, 0); return mesh(g, m, 0, y, 0, par); };
  const flatXY = (pts, th, m, par) => { const sh = new T.Shape(pts.map(([a, b]) => new T.Vector2(a, b))); const g = new T.ExtrudeGeometry(sh, { depth: th, bevelEnabled: false }); g.translate(0, 0, -th / 2); return mesh(g, m, 0, 0, 0, par); };
  const roundel = (c1, c2) => ctex(128, 128, (x) => { x.fillStyle = c1; x.beginPath(); x.arc(64, 64, 60, 0, 7); x.fill(); x.fillStyle = c2; x.beginPath(); x.arc(64, 64, 34, 0, 7); x.fill(); });
  const RD = { SE: roundel('#0a5ca8', '#ffcc00'), US: roundel('#1f2f5e', '#ffffff'), AR: roundel('#74acdf', '#ffffff'), PE: roundel('#d91023', '#ffffff'), BR: roundel('#009c3b', '#ffdf00'), CL: roundel('#0039a6', '#d52b1e'), CO: roundel('#fcd116', '#003893') };
  function gripen(par, s = 1, o = {}) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const body = o.body || gray, P_ = [grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g)];
    const f = mesh(new T.CapsuleGeometry(.3, 3.0, 8, 16), body, 0, 0, 0, P_[0]); f.rotation.z = Math.PI / 2; const nz = mesh(new T.ConeGeometry(.3, 1.1, 16), body, 2.05, 0, 0, P_[0]); nz.rotation.z = -Math.PI / 2; sph(.08, dark, 2.6, 0, 0, P_[0], 8);
    flatXZ([[.9, 0], [-1.25, 2.0], [-1.6, 2.0], [-1.6, -2.0], [-1.25, -2.0]], .08, body, P_[1], -.05);
    for (const q of [-1, 1]) box(.06, .04, .9, yel, -1.58, -.05, q * 1.5, P_[1]);
    flatXZ([[.35, 0], [-.25, .85], [-.45, .85], [-.45, -.85], [-.25, -.85]], .05, body, P_[2], .12).position.x = 1.15;
    const vt = flatXY([[-.5, .15], [-1.55, 1.35], [-1.95, 1.35], [-1.95, .15]], .07, body, P_[3]); const tt = flatXY([[-1.45, 1.1], [-1.55, 1.35], [-1.95, 1.35], [-1.95, 1.1]], .09, o.tail || yel, P_[3]);
    for (const q of [-1, 1]) { const ik = box(.9, .32, .2, body, .5, -.02, q * .34, P_[4]); ik.rotation.y = q * .08; box(.06, .3, .22, dark, .96, -.02, q * .35, P_[4]); }
    const ex = cyl(.24, .28, .4, dark, -1.85, 0, 0, P_[4], 14); ex.rotation.z = Math.PI / 2;
    const cp = sph(.24, glass, 1.15, .24, 0, P_[5], 16); cp.scale.set(2.0, .85, .85);
    const rk = o.k || 'SE'; for (const q of [-1, 1]) { const r = plane(.42, .42, RD[rk], -.6, .0, q * 1.05, P_[1], { transparent: true }); r.rotation.x = -Math.PI / 2; r.position.y = .0; }
    const fl = mesh(new T.ConeGeometry(.2, .9, 12), basic({ color: 0xffb03a, transparent: true, opacity: .9 }), -2.45, 0, 0, g, false); fl.rotation.z = Math.PI / 2; fl.visible = false;
    g.userData = { parts: P_, fl }; return g; }
  function f16(par, s = 1, o = {}) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const body = o.body || toon(0xaab4be), P_ = [grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g)];
    const f = mesh(new T.CapsuleGeometry(.27, 3.3, 8, 16), body, 0, 0, 0, P_[0]); f.rotation.z = Math.PI / 2; const nz = mesh(new T.ConeGeometry(.27, 1.0, 16), body, 2.1, .02, 0, P_[0]); nz.rotation.z = -Math.PI / 2;
    flatXZ([[.45, 0], [-.85, 1.95], [-1.3, 1.95], [-1.25, 0], [-1.3, -1.95], [-.85, -1.95]], .07, body, P_[1], -.02);
    for (const q of [-1, 1]) { const m = cyl(.05, .05, 1.0, white, -1.0, -.02, q * 2.0, P_[1], 8); m.rotation.z = Math.PI / 2; mesh(new T.ConeGeometry(.05, .2, 8), red, -.4, -.02, q * 2.0, P_[1]).rotation.z = -Math.PI / 2; }
    flatXZ([[-1.45, 0], [-1.95, 1.0], [-2.25, 1.0], [-2.25, -1.0], [-1.95, -1.0]], .05, body, P_[2], -.05);
    flatXY([[-.95, .2], [-1.75, 1.45], [-2.1, 1.45], [-2.15, .2]], .07, body, P_[3]); flatXY([[-1.6, 1.2], [-1.75, 1.45], [-2.1, 1.45], [-2.12, 1.2]], .09, o.tail || red, P_[3]);
    if (o.dk) { const d = plane(.55, .37, FT.DK, -1.75, .75, .05, P_[3], {}); const d2 = plane(.55, .37, FT.DK, -1.75, .75, -.05, P_[3], {}); }
    const ik = box(1.1, .36, .48, body, .75, -.33, 0, P_[4]); box(.06, .3, .4, dark, 1.31, -.33, 0, P_[4]); const ex = cyl(.22, .26, .4, dark, -1.95, 0, 0, P_[4], 14); ex.rotation.z = Math.PI / 2;
    const cp = sph(.25, glass, 1.35, .26, 0, P_[5], 16); cp.scale.set(2.2, .95, .85);
    const rk = o.k || 'US'; for (const q of [-1, 1]) { const r = plane(.4, .4, RD[rk], -.75, 0, q * 1.2, P_[1], { transparent: true }); r.rotation.x = -Math.PI / 2; }
    if (o.patch) for (let i = 0; i < 3; i++) box(.3, .02, .25, toon([0x7f8a72, 0xb0a48a, 0x8796a8][i]), -.3 - i * .35, .03, (i - 1) * .9, P_[1]);
    const fl = mesh(new T.ConeGeometry(.19, .9, 12), basic({ color: 0xffb03a, transparent: true, opacity: .9 }), -2.55, 0, 0, g, false); fl.rotation.z = Math.PI / 2; fl.visible = false;
    g.userData = { parts: P_, fl }; return g; }
  const trail = (par, c = 0xffffff) => { const m = mesh(new T.CylinderGeometry(.12, .02, 1, 8), basic({ color: c, transparent: true, opacity: .75 }), 0, 0, 0, par, false); m.rotation.z = Math.PI / 2; return m; };
  const tarmac = (par, c = 0x4a525c, w = 200, d = 160) => { const m = mesh(new T.PlaneGeometry(w, d), toon(c), 0, 0, -10, par); m.rotation.x = -Math.PI / 2; return m; };
  const coins = (par, n, x, z, c = gold) => { const g = grp(x, 0, z, par); const cs = []; for (let i = 0; i < n; i++) cs.push(cyl(.5, .5, .16, c, 0, .08 + i * .17, 0, g, 20)); g.userData.cs = cs; return g; };
  const sign = (par, txt, bg, fg, w = 3, h = 1, x = 0, y = 0, z = 0, fs = 110) => { const g = grp(x, y, z, par); for (const q of [-1, 1]) cyl(.05, .05, h + 1.2, dark, q * w * .4, (h + 1.2) / 2, -.05, g, 6); plane(w, h, word(Math.round(w * 200), Math.round(h * 200), txt, bg, fg, fs, '#151a26'), 0, h / 2 + 1.0, 0, g); return g; };
  const qT = (s, c) => ctex(640, 300, (x) => { x.fillStyle = c; x.beginPath(); x.roundRect(10, 10, 620, 280, 60); x.fill(); x.lineWidth = 16; x.strokeStyle = '#151a26'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 150px ${FF}`; x.fillText(s, 320, 205, 580); });
  const cloud = (par, x, y, z, s = 1) => { const g = grp(x, y, z, par); for (let i = 0; i < 5; i++) { const b = sph(1 + (i % 2) * .4, white, (i - 2) * 1.1, (i % 2) * .4, 0, g, 12); } g.scale.setScalar(s); return g; };
  // F-16 Block 70: tanques conformados sobre el lomo + nariz AESA oscura
  function f16b70(par, s = 1) { const j = f16(par, s, { k: 'PE', tail: red, body: toon(0xb9c3cf) }); for (const q of [-1, 1]) { const c = mesh(new T.CapsuleGeometry(.13, 1.5, 6, 10), toon(0xa3aebb), -.2, .2, q * .22, j.userData.parts[0]); c.rotation.z = Math.PI / 2; } const nz = mesh(new T.ConeGeometry(.2, .5, 14), dark, 2.45, .02, 0, j.userData.parts[0]); nz.rotation.z = -Math.PI / 2; return j; }
  // Mirage (delta sin canards, camuflaje) y MiG-29 (doble deriva)
  function mirage(par, s = 1) { const g = gripen(par, s, { k: 'PE', body: toon(0xa08a62), tail: red }); g.userData.parts[2].visible = false; g.userData.parts[2].scale.setScalar(.001); return g; }
  function mig(par, s = 1) { const j = f16(par, s, { k: 'PE', tail: red, body: toon(0x8c9aa8) }); const v = j.userData.parts[3]; v.position.z = .45; const v2 = v.clone(); v2.position.z = -.45; j.userData.parts[3].parent.add(v2); return j; }
  function f5(par, s = 1) { const j = f16(par, s, { k: 'CL', tail: sbl, body: toon(0xc9ced6) }); j.scale.set(s * 1.1, s * .9, s * .7); return j; }
  // PUDÚ de juguete (Chile) con binoculares; o.ud = {head, cheeks, bino}
  function pudu(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const br = toon(0x8a5a34), br2 = toon(0x6a4226);
    const b = mesh(new T.CapsuleGeometry(.5, .8, 8, 14), br, 0, 1.0, 0, g); b.rotation.z = Math.PI / 2; for (const [x, z] of [[.45, .25], [.45, -.25], [-.45, .25], [-.45, -.25]]) cyl(.09, .08, .7, br2, x, .35, z, g, 8);
    const hd = grp(.75, 1.55, 0, g); sph(.42, br, 0, 0, 0, hd, 16); const sn = sph(.2, toon(0xc79a6e), .35, -.1, 0, hd, 12); sn.scale.set(1.2, .9, 1); sph(.08, ink, .55, -.05, 0, hd, 8);
    for (const q of [-1, 1]) { const e = mesh(new T.ConeGeometry(.14, .4, 8), br, -.05, .35, q * .32, hd); e.rotation.x = q * .7; sph(.07, ink, .25, .1, q * .2, hd, 8); mesh(new T.ConeGeometry(.04, .25, 6), toon(0xe8d8b8), -.05, .45, q * .12, hd); }
    const ch = []; for (const q of [-1, 1]) { const c = sph(.1, toon(0xff6a7a), .25, -.12, q * .3, hd, 8); c.scale.set(.5, .6, .9); ch.push(c); }
    const bi = grp(.45, .12, 0, hd); for (const q of [-1, 1]) { const c = cyl(.1, .12, .3, ink, 0, 0, q * .13, bi, 12); c.rotation.z = Math.PI / 2; } box(.06, .06, .2, dark, 0, 0, 0, bi);
    sph(.12, br2, -.75, 1.15, 0, g, 8); g.userData = { hd, ch, bi }; return g; }
  // ÁGUILA (EE.UU.) de juguete con megáfono
  function eagle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22);
    const b = sph(.8, bd, 0, 1.3, 0, g, 16); b.scale.set(.9, 1.15, .8); const hd = grp(.15, 2.35, 0, g); sph(.48, white, 0, 0, 0, hd, 16); const bk = mesh(new T.ConeGeometry(.16, .5, 10), yel, .5, -.06, 0, hd); bk.rotation.z = -Math.PI / 2; for (const q of [-1, 1]) sph(.07, ink, .3, .12, q * .24, hd, 8);
    const ws = []; for (const q of [-1, 1]) { const w = grp(0, 1.7, q * .6, g); const wm = box(.5, .12, 1.6, bd, 0, 0, q * .75, w); box(.5, .12, .4, white, 0, 0, q * 1.55, w); ws.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, yel, 0, .25, q * .25, g, 6);
    const mg = grp(.5, 2.2, .35, g); const m = cyl(.08, .35, .7, red, .3, 0, 0, mg, 14); m.rotation.z = -Math.PI / 2; g.userData = { hd, ws, mg }; return g; }
  const bill = toon(0x5fae5a), band = toon(0xf4ead0);
  const stack = (par, x, y, z) => { const g = grp(x, y, z, par); box(1.3, .5, .65, bill, 0, .25, 0, g); box(.25, .52, .67, band, 0, .25, 0, g); return g; };
  const house = (par, x, z, c, s = 1) => { const g = grp(x, 0, z, par); box(2, 1.6, 1.8, toon(c), 0, .8, 0, g); const r = mesh(new T.ConeGeometry(1.6, 1.0, 4), toon(0xc0553a), 0, 2.1, 0, g); r.rotation.y = Math.PI / 4; box(.5, .8, .05, dark, 0, .4, .92, g); box(.4, .4, .05, toon(0x9fd8f0), .6, 1.0, .92, g); g.scale.setScalar(s); return g; };
  const SK = [skT('#ff9b6a', '#ffd7a8', '#fff2dc'), skT('#2e9fa8', '#9fe0d8', '#f0fff8'), skT('#1f4fa0', '#88b4e8', '#e6f0ff'), skT('#e8794a', '#ffc79a', '#fff0e0'), skT('#3b2f5e', '#8a7fb0', '#e6e0f4'), skT('#5a6878', '#8c99a8', '#c8d0d8'), skT('#22508f', '#7fb0e0', '#e8f2ff')];

  // ================= A. GANCHO (x=0): pista en el desierto junto al Pacífico; F-16 nuevo de Perú aterriza con moño; pudú chileno espía con binoculares
  const A = grp(0, 0, 0, scene); let jA, bowA, jetsA = [], puA, bubA, flA; {
    const sand = mesh(new T.PlaneGeometry(200, 160), toon(0xe9c88e), 0, 0, -10, A); sand.rotation.x = -Math.PI / 2;
    const sea = mesh(new T.PlaneGeometry(200, 60), lam(0x2fa8c0), 0, .02, 40, A, false); sea.rotation.x = -Math.PI / 2;
    const rw = mesh(new T.PlaneGeometry(60, 6), toon(0x4a525c), 0, .03, 0, A); rw.rotation.x = -Math.PI / 2; for (let i = 0; i < 12; i++) box(2, .02, .25, basic({ color: 0xffffff }), -27 + i * 5, .05, 0, A);
    for (const [x, z, s] of [[-14, -14, 3], [10, -18, 4], [22, -12, 2.6]]) { const d = sph(s, toon(0xd9a86a), x, -s * .55, z, A, 16); d.scale.set(1.6, 1, 1); }
    jA = f16b70(A, 1.5); bowA = grp(0, .9, 0, jA); for (const q of [-1, 1]) { const l = sph(.45, red, 0, 0, q * .42, bowA, 10); l.scale.set(.45, .75, 1); } sph(.2, red, 0, 0, 0, bowA, 8); box(.25, .04, 1.4, red, 0, -.25, 0, bowA); box(1.6, .04, .25, red, 0, -.25, 0, bowA);
    for (let i = 0; i < 12; i++) { const j = f16b70(A, .6); j.position.set(-13 + (i % 6) * 3.4, .45, -6 - Math.floor(i / 6) * 3); j.rotation.y = Math.PI / 2; jetsA.push(j); }
    puA = pudu(A, 1.15); puA.position.set(3.0, .1, 4.2); puA.rotation.y = 2.4; flA = flagOn(A, 'CL', 4.9, 0, 2.4, 1.1); flagOn(A, 'PE', -8, 0, -3.5, 1.3);
    bubA = plane(2.8, 1.5, qT('¡HMPF!', '#0039a6'), 0, 0, 0, A, { transparent: true });
    anchor('jA', jA, 0, .6, 0); anchor('puA', puA, .9, 1.9, 0); anchor('rowA', A, -5, 1.5, -7); }

  // ================= B. DINERO (x=500): contrato firmado + fajos de dólares que caen y forman una montaña
  const B = grp(500, 0, 0, scene); let docB, penB, stB = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x2a7f86), 0, 0, -10, B); fl.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 70; i++) { const r = Math.sqrt(i / 70) * 4.2, a = i * 2.4; const h = Math.max(0, 3.4 - r * .8); const s = stack(B, -1.8 + Math.cos(a) * r, h * (i % 3) / 3, -2 + Math.sin(a) * r * .8); s.rotation.y = a; s.userData.y0 = s.position.y; stB.push(s); }
    docB = grp(2.6, 0, 3.2, B); { box(2.6, .05, 3.2, white, 0, 1.6, 0, docB); plane(2.4, 3.0, ctex(480, 600, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 480, 600); x.fillStyle = '#151a26'; x.textAlign = 'center'; x.font = `400 60px ${FF}`; x.fillText('CONTRATO', 240, 90); x.font = `400 130px ${FF}`; x.fillStyle = '#d91023'; x.fillText('24', 240, 250); x.font = `400 54px ${FF}`; x.fillStyle = '#151a26'; x.fillText('F-16 BLOCK 70', 240, 320); x.fillText('8 / 12 / 2026', 240, 395); x.fillStyle = '#c8ccd4'; for (let i = 0; i < 2; i++) x.fillRect(70, 460 + i * 40, 340, 10); }), 0, 1.64, 0, docB).rotation.x = -Math.PI / 2; box(2.8, 1.6, .2, wood, 0, .8, -1.4, docB); box(.2, 1.6, 2.8, wood, -1.3, .8, 0, docB); }
    docB.rotation.y = -.3; penB = grp(0, 0, 0, docB); { cyl(.08, .08, 1.4, navy, 0, .7, 0, penB, 10); mesh(new T.ConeGeometry(.08, .25, 10), gold, 0, -.1, 0, penB).rotation.x = Math.PI; }
    flagOn(B, 'PE', 5, 0, -2, 1.2); flagOn(B, 'US', -6.5, 0, -3, 1.1); anchor('docB', docB, 0, 2.2, 0); anchor('pileB', B, -1.8, 4.2, -2); }

  // ================= C. CHILE (x=1000): base con 46 F-16: 36 con bandera holandesa en la cola (usados) + 10 Block 50; pudú
  const C = grp(1000, 0, 0, scene); let jetsC = [], nlC = [], puC; {
    tarmac(C, 0x56606a); const gr = mesh(new T.PlaneGeometry(200, 60), toon(0x9cc46a), 0, -.01, -48, C); gr.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 46; i++) { const c = i % 8, r = Math.floor(i / 8); const used = i < 36; const j = f16(C, .5, { k: 'CL', tail: used ? org : sbl, body: toon(used ? 0x9aa6b2 : 0xbcc6d2) }); j.position.set(-9.1 + c * 2.6, .4, 4 - r * 2.8); j.rotation.y = Math.PI / 2; jetsC.push(j);
      if (used) { const g = grp(-1.8, .9, 0, j); plane(.6, .4, FT.NL, 0, 0, .06, g); plane(.6, .4, FT.NL, 0, 0, -.06, g); nlC.push(g); } }
    puC = pudu(C, 1.3); puC.position.set(6.5, 0, 7.5); puC.rotation.y = -2.2; flagOn(C, 'CL', -11.5, 0, 5, 1.6); flagOn(C, 'NL', 11.5, 0, -4, 1.4);
    anchor('usedC', jetsC[23], 0, 1, 0); anchor('newC', jetsC[42], 0, 1, 0); anchor('puC', puC, .9, 2.1, 0); }

  // ================= D. PERÚ (x=1500): Mirage y MiG-29 viejos que se van a la chatarra; entra el Block 70 nuevo con brillo
  const D = grp(1500, 0, 0, scene); let jD, oldD = [], shD, scrapD; {
    tarmac(D, 0x7a6a58); const hg = box(30, 8, 6, toon(0xc8b090), 0, 4, -16, D); plane(10, 2, word(1000, 200, 'FUERZA AÉREA DEL PERÚ', '#d91023', '#ffffff', 120), 0, 6.5, -12.9, D, { transparent: true });
    jD = f16b70(D, 1.25); jD.rotation.y = -.5; oldD.push(mirage(D, .9), mig(D, .9)); oldD[0].position.set(-3.2, .6, -2); oldD[1].position.set(3.2, .6, -2); oldD[0].rotation.y = .4; oldD[1].rotation.y = Math.PI - .4;
    scrapD = sign(D, 'CHATARRA', '#5a4a3a', '#ffcc00', 3.4, 1.1, 0, 0, -8, 120); shD = mesh(new T.PlaneGeometry(.8, 8), basic({ color: 0xffffff, transparent: true, opacity: .5 }), 0, 0, 0, jD, false); shD.rotation.x = -Math.PI / 2; shD.position.y = .5;
    flagOn(D, 'PE', -12, 0, -3, 1.3); anchor('jD', jD, 0, 1.2, 0); anchor('mirD', oldD[0], 0, 1, 0); anchor('migD', oldD[1], 0, 1, 0); }

  // ================= E. ABRIL (x=2000): contrato + botón POSTERGAR; aterriza el águila de EE.UU. con megáfono; dos sillas de ministros que se caen
  const E = grp(2000, 0, 0, scene); let btE, egE, chE = [], docE; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x5a4f86), 0, 0, -10, E); fl.rotation.x = -Math.PI / 2; box(40, 12, .4, toon(0x7a6fa6), 0, 6, -10, E);
    const tb = box(7, .3, 3.4, wood, 0, 1.6, 0, E); for (const [x, z] of [[-3.2, 1.4], [3.2, 1.4], [-3.2, -1.4], [3.2, -1.4]]) box(.25, 1.6, .25, toon(0x7a4f2a), x, .8, z, E);
    docE = plane(2.2, 2.6, ctex(440, 520, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 440, 520); x.fillStyle = '#151a26'; x.textAlign = 'center'; x.font = `400 60px ${FF}`; x.fillText('CONTRATO', 220, 90); x.font = `400 110px ${FF}`; x.fillStyle = '#d91023'; x.fillText('F-16', 220, 230); x.fillStyle = '#c8ccd4'; for (let i = 0; i < 4; i++) x.fillRect(60, 290 + i * 45, 320, 12); }), -1.2, 1.77, 0, E); docE.rotation.x = -Math.PI / 2;
    btE = grp(2, 1.75, .3, E); cyl(.7, .8, .3, dark, 0, 0, 0, btE, 20); const cap = cyl(.55, .55, .35, red, 0, .3, 0, btE, 20); btE.userData.cap = cap; const lb = plane(1.8, .5, word(720, 200, 'POSTERGAR', '#ffffff', '#151a26', 120, '#151a26'), 0, .02, 1.05, btE); lb.rotation.x = -Math.PI / 2;
    egE = eagle(E, 1.1); egE.position.set(-1.2, 1.75, 0); egE.rotation.y = .5;
    for (const [x, t_] of [[-2.2, 'CANCILLERÍA'], [2.4, 'DEFENSA']]) { const c = grp(x, 0, -2.6, E); box(1.2, .2, 1.2, toon(0x2a2f38), 0, 1, 0, c); box(1.2, 1.4, .2, toon(0x2a2f38), 0, 1.7, -.5, c); cyl(.06, .06, 1, gray2, 0, .5, 0, c, 6); cyl(.5, .5, .08, gray2, 0, .05, 0, c, 10); plane(1.2, .4, word(600, 200, t_, '#ffcc00', '#151a26', 90), 0, 2.6, -.38, c, { transparent: true }); chE.push(c); }
    flagOn(E, 'PE', -5, 0, -3, 1.3); flagOn(E, 'US', 5, 0, -3, 1.3); anchor('btE', btE, 0, .8, 0); anchor('egE', egE, .3, 3, 0); anchor('ch0E', chE[0], 0, 3, 0); anchor('ch1E', chE[1], 0, 3, 0); }

  // ================= F. INUNDACIÓN (x=2500): pueblo del norte del Perú con agua que sube y lluvia; un F-16 pasa arriba
  const F = grp(2500, 0, 0, scene); let wF, rainF = [], jF, boatF; {
    const gd = mesh(new T.PlaneGeometry(120, 120), toon(0xb89a70), 0, 0, -10, F); gd.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 14; i++) house(F, -10 + (i % 7) * 3.3, -2 - Math.floor(i / 7) * 4 + (i % 2), [0xf0c060, 0xe88060, 0x9fd0a0, 0xf4ead0, 0x80b8e0][i % 5], .95);
    for (let i = 0; i < 4; i++) { const p = grp(-12 + i * 8, 0, 4, F); cyl(.12, .16, 4, toon(0x7a5a3a), 0, 2, 0, p, 6); for (let k = 0; k < 5; k++) { const l = box(1.6, .06, .4, toon(0x3f9a4a), .7, 4, 0, p); l.rotation.y = k * 1.26; l.rotation.z = -.4; l.position.set(Math.cos(k * 1.26) * .7, 3.9, -Math.sin(k * 1.26) * .7); } }
    wF = mesh(new T.PlaneGeometry(80, 60), basic({ color: 0x8a6a48, transparent: true, opacity: .85 }), 0, 0, -6, F, false); wF.rotation.x = -Math.PI / 2;
    const rm = basic({ color: 0xdfefff, transparent: true, opacity: .55 }); for (let i = 0; i < 160; i++) { const r = mesh(new T.CylinderGeometry(.02, .02, 1.2, 4), rm, ((i * 37) % 40) - 20, (i * 13) % 14, ((i * 53) % 26) - 14, F, false); r.rotation.z = .2; rainF.push(r); }
    jF = f16b70(F, .9); boatF = grp(2, 0, 3, F); { box(2, .4, 1, toon(0xff8a1f), 0, .2, 0, boatF); box(.1, .8, .1, dark, 0, .7, 0, boatF); }
    anchor('jF', jF, 0, .6, 0); anchor('townF', F, -1, 3.2, -3); }

  // ================= G. CHILE TALLER (x=3000): F-16 en el taller con brazos robot (M6.6) + F-5 viejo con calendario 2030
  const G = grp(3000, 0, 0, scene); let gG, armsG = [], f5G, calG; {
    const fl = mesh(new T.PlaneGeometry(60, 60), toon(0xd8dde4), 0, 0, -10, G); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 3; i++) box(40, .02, .2, basic({ color: 0xffcc00 }), 0, .01, 3.5 - i * 7, G);
    box(60, 14, .4, toon(0x9fb4cc), 0, 7, -14, G); plane(9, 1.8, word(1000, 200, 'FUERZA AÉREA DE CHILE', '#0039a6', '#ffffff', 110), 0, 10, -13.7, G, { transparent: true });
    gG = f16(G, 1.15, { k: 'CL', tail: sbl, body: toon(0xbcc6d2) }); gG.position.set(-1.5, 1.6, 0); gG.rotation.y = -.35; cyl(.3, .4, 1.2, dark, -1.5, .6, 0, G, 10); box(3, .2, 1.2, gray2, -1.5, 1.15, 0, G);
    for (const [x, z, q] of [[-4.0, 1.5, 1], [1.0, -1.6, -1], [-3.6, -2.5, 1]]) { const a = grp(x, 0, z, G); cyl(.6, .7, .5, org, 0, .25, 0, a, 16); const s1 = grp(0, .5, 0, a); box(.35, 2.4, .35, org, 0, 1.2, 0, s1); const s2 = grp(0, 2.4, 0, s1); box(.3, 2.0, .3, org, 0, 1.0, 0, s2); sph(.25, dark, 0, 2.0, 0, s2, 10); const sp = sph(.12, basic({ color: 0xfff6a0 }), 0, 2.2, 0, s2, 8); a.userData = { s1, s2, sp, q }; armsG.push(a); }
    sign(G, 'M6.6', '#ffcc00', '#151a26', 2.2, 1, -4.2, 0, -3, 130);
    f5G = f5(G, .85); f5G.position.set(5, .5, 2.5); f5G.rotation.y = Math.PI / 2 + .6;
    calG = grp(2.4, 0, 1.2, G); { box(2.2, 2.4, .2, white, 0, 2.6, 0, calG); box(2.2, .6, .22, red, 0, 3.55, 0, calG); plane(2, 1.6, word(400, 320, '2030', null, '#151a26', 170), 0, 2.3, .12, calG, { transparent: true }); for (const q of [-1, 1]) cyl(.05, .05, 1.4, dark, q * .8, .7, 0, calG, 6); }
    flagOn(G, 'CL', 6, 0, -5, 1.3); anchor('gG', gG, 0, 1.4, 0); anchor('f5G', f5G, 0, 1.0, 0); anchor('calG', calG, 0, 4.1, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 26, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) { // el F-16 ya está bajando en el cuadro 0 y toca pista a los ~0,9 s
      const u = cl((t + .9) / 1.8), x = mix(-16, 4, ease(u) * .6 + u * .4); jA.position.set(x - (t > 2 ? 0 : 0), .7 + 4.5 * (1 - ease(u)) ** 2 + .12 * land(t - .9), 1.2); jA.rotation.set(0, 0, .18 * (1 - u)); if (t > .9) jA.position.x = mix(-4.8, -.6, ease(cl((t - .9) / 2.5))) + (t > 6 ? 0 : 0);
      jA.userData.fl.visible = true; jA.userData.fl.scale.set(1, .8 + .4 * Math.abs(Math.sin(t * 30)), 1); bowA.rotation.x = .15 * Math.sin(t * 4); bowA.scale.setScalar(1 + .06 * Math.sin(t * 5));
      jetsA.forEach((j, i) => { const v = t - P.p24 - i * .07; j.visible = v > 0; j.position.y = .45 + Math.max(0, 5 * (1 - cl(v / .35))) + .1 * land(v - .35); });
      const hd = puA.userData.hd; hd.rotation.y = t < P.chi0 ? -.5 + .3 * Math.sin(t * 2) : mix(-.5, .35, ease(cl((t - P.chi0) / .4))); hd.rotation.z = t > P.pic ? .12 * Math.sin((t - P.pic) * 10) * Math.exp(-(t - P.pic) * 1.5) : 0;
      puA.userData.ch.forEach((c) => { c.scale.setScalar(t > P.pic ? 1 + 1.3 * ease(cl((t - P.pic) / .4)) : 1); }); puA.position.y = .1 + .25 * land(t - P.pic);
      popS(bubA, t, P.pic, .95); if (t > P.pic + 3) bubA.visible = false; bubA.position.set(2.0, 4.0 + .12 * Math.sin(t * 3), 4.0); bubA.lookAt(cam.position); }
    if (B.visible) { stB.forEach((s, i) => { const v = t - P.tres - i * .035; s.visible = v > 0; s.position.y = s.userData.y0 + Math.max(0, 10 * (1 - cl(v / .4)) ** 2) + .1 * land(v - .4); s.rotation.x = .3 * (1 - cl(v / .4)); });
      const fu = t - P.ocho; penB.position.set(mix(-.6, .7, cl(fu / .8)) + .1 * Math.sin(fu * 18) * (fu > 0 && fu < .8 ? 1 : 0), 1.7 + (fu < 0 || fu > .9 ? .5 : 0), .7 + .3 * Math.sin(cl(fu / .8) * 9)); penB.rotation.z = -.4; docB.scale.setScalar(1 + .06 * land(fu - .8)); }
    if (C.visible) { jetsC.forEach((j, i) => { const v = t - P.n46 - (i % 8) * .03 - Math.floor(i / 8) * .12; j.visible = v > 0 || t < P.n46 - 3; j.position.y = .4 + (v > 0 ? Math.max(0, 4 * (1 - cl(v / .35))) + .08 * land(v - .35) : 0); });
      nlC.forEach((g, i) => { const v = t - P.usad - i * .02; g.scale.setScalar(v > 0 ? Math.max(.01, damp(v, 12, 5)) * 1.6 : .01); });
      const hd = puC.userData.hd; hd.rotation.y = .35 * Math.sin(t * 1.5); puC.position.y = .2 * land(t - P.celos); puC.userData.ch.forEach((c) => c.scale.setScalar(1 + .8 * Math.max(0, Math.sin(t * 2)))); }
    if (D.visible) { const u = t - P.blk; jD.position.set(mix(-12, 0, ease(cl((u + 1.2) / 1.6))), .7 + .1 * land(u + .4), 2.5); shD.position.x = -2 + ((t * 5) % 6); shD.visible = t > P.nuev;
      jD.scale.setScalar(1.25 * (1 + (t > P.nuev ? .08 * land(t - P.nuev) : 0)));
      oldD.forEach((o, i) => { const v = t - (i ? P.mig : P.mir); const k = ease(cl(v / .9)); o.position.set((i ? 3.2 : -3.2) + k * (i ? 6 : -6), .6 - k * .3, -2 - k * 6); o.rotation.z = (i ? -1 : 1) * .5 * k; o.scale.setScalar(.9 * (1 - .4 * k)); });
      scrapD.scale.setScalar(Math.max(.01, damp(t - P.reem, 11, 5))); }
    if (E.visible) { const pu = t - P.fren; btE.userData.cap.position.y = .3 - (pu > 0 && pu < .5 ? .2 : 0); btE.scale.setScalar(1 + .1 * land(pu));
      const eu = t - P.eeuu; egE.visible = eu > -.6; egE.position.y = 1.75 + Math.max(0, 8 * (1 - cl((eu + .6) / .7)) ** 2); egE.userData.ws.forEach((w, i) => { w.rotation.x = (i ? 1 : -1) * (eu < .2 ? .8 * Math.sin(t * 20) : .15 * Math.sin(t * 3)); });
      const hu = t - P.herr; egE.userData.mg.scale.setScalar(hu > 0 ? 1 + .25 * Math.abs(Math.sin(hu * 14)) * Math.exp(-hu) : 1); egE.userData.hd.rotation.z = hu > 0 ? .15 * Math.sin(hu * 12) * Math.exp(-hu * 2) : 0;
      chE.forEach((c, i) => { const v = t - P.ren - i * .35; const k = ease(cl(v / .7)); c.position.x = (i ? 2.4 : -2.2) + (i ? 1 : -1) * 3 * k; c.rotation.z = (i ? -1 : 1) * 1.45 * k; c.position.y = .1 * land(v - .7); }); }
    if (F.visible) { wF.position.y = mix(.05, 1.15, ease(cl((t - P.inun) / 3))); rainF.forEach((r, i) => { r.position.y = 14 - ((t * 18 + i * 3.1) % 14); });
      const u = ((t - P.exm) * .22); jF.position.set(mix(-18, 18, cl(u + .3)), 7.5, -1); jF.rotation.set(-.2, 0, 0); jF.userData.fl.visible = true; boatF.position.y = wF.position.y; boatF.rotation.z = .1 * Math.sin(t * 2); boatF.position.x = 2 + Math.sin(t * .5); }
    if (G.visible) { armsG.forEach((a, i) => { const u = a.userData; a.rotation.y = .6 * Math.sin(t * 1.2 + i) * u.q; u.s1.rotation.z = .5 + .2 * Math.sin(t * 2.2 + i); u.s2.rotation.z = -1.2 + .3 * Math.sin(t * 3 + i * 2); u.sp.visible = (t * 7 + i) % 1 < .5; u.sp.scale.setScalar(.6 + .8 * Math.abs(Math.sin(t * 23 + i))); });
      gG.rotation.y = -.35 + .2 * Math.sin(t * .5); const v = t - P.f5; f5G.position.set(mix(12, 2.4, ease(cl((v + .8) / 1)) ), .5 + .08 * land(v + .1), 3.2); popS(calG, t, P.h2030, 1); calG.rotation.y = .1 * Math.sin(t * 2); }
  } };
}
