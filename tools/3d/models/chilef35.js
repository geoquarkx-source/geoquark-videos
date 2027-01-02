// Chile se prepara para un caza de 5.ª generación (F-35) — reel 01/01/2027 21:41, PARTE 3 de "Cazas de Sudamérica". Ocho decorados (x = 0..3500):
//  GANCHO (0): F-35 chileno sobre la cordillera, radar y pantalla que no lo ven, pudú, medalla 1.º; PUNTA ARENAS (500): 12 F-5 + torta de 50 años + pingüinos; PODIO (1000): Perú y Argentina con F-16, fantasma verde 5.ª gen.
//  EMBAJADA (1500): águila, pudú, maqueta F-35 con moño y tablero OPCIONES; PRECIO (2000): F-35 en plataforma + torre de fajos; CARRERA (2500): F-35 pasa a 3 Gripen; SIN CONTRATO (3000): contrato en blanco, tarjetas, semáforo; CIERRE (3500): F-35 y F-5, pudú con SÍ/NO
// Reusables nuevos: f35(), ghost() (alambre verde), pengu().
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, 3, 12, 0, 1, 0]] }, p);
  for (const k of ['invis', 'radar', 'prim', 'f5', 'lleg', 'n1976', 'peru', 'arg', 'fach', 'quinta', 'desc', 'f35', 'todas', 'n92', 'chile4', 'cont', 'opc', 'crit', 'si']) if (P[k] === undefined) P[k] = N;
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
  const hemi = new T.HemisphereLight(0xeaf2ff, 0x5a6a8a, 1.55); scene.add(hemi); const sun = new T.DirectionalLight(0xffe6cc, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 160; } scene.add(sun, sun.target);
  // paleta "radar en la Patagonia": azul noche, verde radar, cian hielo, rojo y azul Chile, blanco nieve, ámbar
  const ink = toon(0x151a26), white = toon(0xffffff), cream = toon(0xfff4dc), gray = toon(0x9aa6b4), gray2 = toon(0x6c7886), dark = toon(0x2a2f38), navy = toon(0x1f2f5e), red = toon(0xd52b1e), yel = toon(0xffc21a), sbl = toon(0x0039a6), glass = toon(0x3a4a66, { emissive: 0x18304a }), gold = toon(0xf2b134), wood = toon(0xb07a46), cel = toon(0x74c4f0), org = toon(0xff8a1f), snow = toon(0xeef4fb), rgreen = toon(0x2fe08a), stealth = toon(0x5d6672), stealth2 = toon(0x474f5a);
  const gbas = (o = 1) => basic({ color: 0x3cff9a, transparent: true, opacity: o });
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
  // ---- F-35 de juguete: fuselaje ancho y chato, nariz facetada, alas trapezoidales, dos derivas inclinadas, una tobera
  function f35(par, s = 1, o = {}) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const body = o.body || stealth, b2 = o.b2 || stealth2, P_ = [grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g), grp(0, 0, 0, g)];
    const f = box(3.4, .5, .95, body, -.1, 0, 0, P_[0]); const top = box(2.6, .22, .6, b2, -.3, .32, 0, P_[0]);
    const nz = mesh(new T.ConeGeometry(.55, 1.5, 4), body, 2.3, 0, 0, P_[0]); nz.rotation.z = -Math.PI / 2; nz.rotation.x = Math.PI / 4; nz.scale.set(1, 1, .55);
    flatXZ([[1.0, .45], [-.6, 2.35], [-1.3, 2.35], [-1.5, .45], [-1.5, -.45], [-1.3, -2.35], [-.6, -2.35], [1.0, -.45]], .08, body, P_[1], -.05);
    flatXZ([[-1.2, .4], [-1.75, 1.35], [-2.25, 1.35], [-2.2, .4], [-2.2, -.4], [-2.25, -1.35], [-1.75, -1.35], [-1.2, -.4]], .06, body, P_[2], -.02);
    for (const q of [-1, 1]) { const v = grp(-1.5, .25, q * .42, P_[3]); flatXY([[.35, 0], [-.3, 1.05], [-.75, 1.05], [-.6, 0]], .06, body, v); v.rotation.x = -q * .45; if (o.tail) { const tt = flatXY([[-.15, .75], [-.3, 1.05], [-.75, 1.05], [-.68, .75]], .08, o.tail, v); } }
    for (const q of [-1, 1]) { const ik = box(1.0, .42, .34, b2, .75, -.02, q * .6, P_[0]); ik.rotation.y = q * .12; }
    const ex = cyl(.3, .36, .55, dark, -2.0, 0, 0, P_[4], 16); ex.rotation.z = Math.PI / 2; const ex2 = cyl(.22, .3, .12, toon(0x8a6a4a), -2.3, 0, 0, P_[4], 16); ex2.rotation.z = Math.PI / 2;
    const cp = sph(.3, toon(0xd8a030, { emissive: 0x4a3008 }), 1.25, .33, 0, P_[4], 16); cp.scale.set(2.0, .8, .9);
    const rk = o.k || 'CL'; for (const q of [-1, 1]) { const r = plane(.5, .5, RD[rk], -.8, .0, q * 1.35, P_[1], { transparent: true }); r.rotation.x = -Math.PI / 2; r.position.y = .0; }
    const fl = mesh(new T.ConeGeometry(.26, 1.2, 12), basic({ color: 0xffb03a, transparent: true, opacity: .9 }), -2.9, 0, 0, g, false); fl.rotation.z = Math.PI / 2; fl.visible = false;
    g.userData = { parts: P_, fl }; return g; }
  // fantasma verde de alambre (5.ª generación "por llegar")
  function ghost(par, s = 1) { const j = f35(par, s); j.traverse((m) => { if (m.isMesh) { m.material = new T.MeshBasicMaterial({ color: 0x3cff9a, wireframe: true, transparent: true, opacity: .85 }); m.userData.outlineParameters = { visible: false }; m.castShadow = false; } }); return j; }
  const pengu = (par, x, z, s = 1) => { const g = grp(x, 0, z, par); const b = sph(.5, ink, 0, .7, 0, g, 14); b.scale.set(.85, 1.25, .8); const bl = sph(.38, white, .18, .65, 0, g, 12); bl.scale.set(.6, 1.2, .75); sph(.3, ink, 0, 1.45, 0, g, 12); mesh(new T.ConeGeometry(.08, .3, 8), org, .32, 1.42, 0, g).rotation.z = -Math.PI / 2; for (const q of [-1, 1]) { sph(.05, white, .22, 1.52, q * .12, g, 6); box(.25, .06, .15, org, .15, .03, q * .15, g); } g.scale.setScalar(s); return g; };
  const SK = [skT('#101b3d', '#3a3f7a', '#e88a6a'), skT('#3b5a86', '#a6c6e0', '#f4f8fc'), skT('#16204a', '#2a5a8a', '#7fc0d8'), skT('#2a2f4a', '#58608a', '#c8c0d8'), skT('#0f2a2a', '#1f5a52', '#8fd8c0'), skT('#1f6fc0', '#78c0f0', '#e8f6ff'), skT('#3a2f48', '#8a6a78', '#f0c8b0'), skT('#1a2450', '#6a5a9a', '#f0a070')];

  // ================= A. GANCHO (x=0): F-35 chileno volando sobre la cordillera nevada al atardecer; radar en tierra y pantalla verde que NO lo ve; pudú con binoculares
  const A = grp(0, 0, 0, scene); let jA, scrA, swA, qA, puA, bubA, medA, dishA, mtsA = [], blinkA; {
    const gd = mesh(new T.PlaneGeometry(300, 200), snow, 0, 0, -20, A); gd.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 16; i++) { const h = 7 + (i * 37 % 9), m = grp(-60 + i * 8, 0, -34 - (i % 3) * 6, A); mesh(new T.ConeGeometry(h * .7, h, 6), toon(0x6a7a9a), 0, h / 2, 0, m); mesh(new T.ConeGeometry(h * .32, h * .45, 6), white, 0, h * .78, 0, m); mtsA.push(m); }
    jA = f35(A, 1.15); jA.position.set(2.0, 3.2, 0);
    dishA = grp(6.5, 0, -3, A); { box(1.2, 2.2, 1.2, gray2, 0, 1.1, 0, dishA); const h = grp(0, 2.5, 0, dishA); const d = mesh(new T.SphereGeometry(1.4, 20, 10, 0, Math.PI * 2, 0, 1.1), white, 0, 0, 0, h); d.rotation.x = -Math.PI / 2 + .5; cyl(.06, .06, 1.4, dark, 0, .2, .7, h, 6).rotation.x = 1.1; dishA.userData.h = h; }
    scrA = grp(-5.6, 0, -2.2, A); { box(.3, 2.2, .3, dark, 0, 1.1, 0, scrA); box(5.0, 5.0, .4, ink, 0, 4.6, -.1, scrA); mesh(new T.CircleGeometry(2.2, 48), basic({ color: 0x06281a }), 0, 4.6, .12, scrA, false);
      for (const r of [.7, 1.4, 2.1]) mesh(new T.RingGeometry(r - .04, r, 48), gbas(.8), 0, 4.6, .14, scrA, false); box(4.4, .04, .02, gbas(.6), 0, 4.6, .14, scrA); box(.04, 4.4, .02, gbas(.6), 0, 4.6, .14, scrA);
      swA = grp(0, 4.6, .16, scrA); const sw = mesh(new T.PlaneGeometry(2.2, .12), gbas(1), 1.1, 0, 0, swA, false); const fan = mesh(new T.CircleGeometry(2.2, 24, 0, .6), gbas(.35), 0, 0, -.01, swA, false); fan.rotation.z = -.6;
      qA = plane(1.8, 1.8, word(360, 360, '?', null, '#3cff9a', 330), 0, 4.6, .2, scrA, { transparent: true }); }
    puA = pudu(A, 1.1); puA.position.set(-2.6, 0, 2.2); puA.rotation.y = -2.0;
    bubA = plane(3.4, 1.5, qT('¿DÓNDE ESTÁ?', '#0039a6'), 0, 0, 0, A, { transparent: true });
    medA = grp(0, 0, 0, A); { cyl(.8, .8, .16, gold, 0, 0, 0, medA, 28).rotation.x = Math.PI / 2; plane(1.2, 1.0, word(240, 200, '1.º', null, '#151a26', 160), 0, 0, .1, medA, { transparent: true }); box(.35, 1.0, .05, red, -.25, .9, 0, medA).rotation.z = .3; box(.35, 1.0, .05, sbl, .25, .9, 0, medA).rotation.z = -.3; }
    flagOn(A, 'CL', -9, 0, -4, 1.4);
    anchor('jA', jA, 0, .8, 0); anchor('scrA', scrA, 0, 7.2, 0); anchor('puA', puA, .9, 2.0, 0); }

  // ================= B. PUNTA ARENAS (x=500): base nevada con hangar; caen 12 F-5 viejos; torta de 50 años con velitas; pingüinos
  const B = grp(500, 0, 0, scene); let jetsB = [], cakeB, flB = [], pgB = [], calB; {
    const gd = mesh(new T.PlaneGeometry(200, 160), snow, 0, 0, -10, B); gd.rotation.x = -Math.PI / 2; const sea = mesh(new T.PlaneGeometry(200, 40), lam(0x2a6a9a), 0, .02, -42, B, false); sea.rotation.x = -Math.PI / 2;
    const rw = mesh(new T.PlaneGeometry(40, 9), toon(0x56606a), 0, .03, -2.5, B); rw.rotation.x = -Math.PI / 2;
    const hg = grp(0, 0, -13, B); { box(22, 5, 8, toon(0x8a98a8), 0, 2.5, 0, hg); const r = cyl(4, 4, 22, toon(0x76889a), 0, 5, 0, hg, 24); r.rotation.z = Math.PI / 2; r.scale.set(1, 1, 1); box(8, 4.2, .1, toon(0x2a2f38), 0, 2.1, 4.02, hg); plane(10, 1.6, word(1000, 160, 'PUNTA ARENAS', '#0039a6', '#ffffff', 110), 0, 6.2, 4.2, hg, { transparent: true }); }
    for (let i = 0; i < 12; i++) { const j = f5(B, .62); j.position.set(-8.5 + (i % 6) * 3.4, .45, -.5 - Math.floor(i / 6) * 3.6); j.rotation.y = Math.PI / 2; jetsB.push(j); }
    cakeB = grp(0, 0, 4.2, B); { cyl(1.6, 1.6, .9, toon(0xf4d8b0), 0, .45, 0, cakeB, 28); cyl(1.65, 1.65, .12, toon(0xff6a8a), 0, .92, 0, cakeB, 28); cyl(1.1, 1.1, .7, toon(0xfff4dc), 0, 1.3, 0, cakeB, 28); cyl(1.15, 1.15, .1, toon(0x3c8cff), 0, 1.66, 0, cakeB, 28);
      const tx = plane(1.5, .9, word(300, 180, '50', null, '#d52b1e', 170), 0, 1.3, 1.12, cakeB, { transparent: true });
      for (let i = 0; i < 5; i++) { const a = i * 1.256; const c = cyl(.06, .06, .5, [red, sbl, yel, white, red][i], Math.cos(a) * .7, 1.95, Math.sin(a) * .7, cakeB, 8); const fl = sph(.1, basic({ color: 0xffc040 }), Math.cos(a) * .7, 2.28, Math.sin(a) * .7, cakeB, 8); fl.scale.set(.7, 1.4, .7); flB.push(fl); } }
    for (let i = 0; i < 3; i++) pgB.push(pengu(B, 4.5 + i * 1.1, 5.5 - i * .6, .8));
    calB = sign(B, '1976', '#ffffff', '#151a26', 2.4, 1.1, -4.2, 0, 4.8, 150);
    flagOn(B, 'CL', -10.5, 0, 2, 1.4); anchor('cakeB', cakeB, 0, 2.6, 0); anchor('rowB', B, 0, 1.6, -.5); anchor('hgB', hg, 0, 6, 6); }

  // ================= C. PODIO (x=1000): Perú y Argentina con F-16 en los escalones; en el medio, el lugar de Chile con un fantasma verde "5.ª generación"
  const C = grp(1000, 0, 0, scene); let jPe, jAr, ghC, q5C, puC, rayC = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x2a3a6a), 0, 0, -10, C); fl.rotation.x = -Math.PI / 2; box(60, 20, .4, toon(0x34508a), 0, 10, -14, C);
    for (let i = 0; i < 9; i++) { const r = mesh(new T.PlaneGeometry(.6, 30), basic({ color: 0xffffff, transparent: true, opacity: .08 }), (i - 4) * 4, 15, -13, C, false); r.rotation.z = (i - 4) * .12; rayC.push(r); }
    const ped = (x, h, c, lab) => { const g = grp(x, 0, 0, C); box(3.0, h, 3, toon(c), 0, h / 2, 0, g); plane(2.2, .8, word(440, 160, lab, null, '#ffffff', 120), 0, h / 2, 1.52, g, { transparent: true }); return g; };
    ped(-3.1, 1.2, 0xd91023, 'PERÚ'); ped(3.1, 1.0, 0x74acdf, 'ARGENTINA'); ped(0, 1.9, 0x0039a6, 'CHILE');
    jPe = f16b70(C, .75); jPe.position.set(-3.1, 1.75, 0); jPe.rotation.y = .5; jAr = f16(C, .75, { k: 'AR', tail: toon(0x74acdf), dk: true, patch: true }); jAr.position.set(3.1, 1.55, 0); jAr.rotation.y = Math.PI - .5;
    ghC = ghost(C, .85); ghC.position.set(0, 2.9, 0); q5C = plane(2.6, 1.3, word(520, 260, '5.ª GEN.', '#151a26', '#3cff9a', 150, '#3cff9a'), 0, 5.0, .4, C, { transparent: true });
    puC = pudu(C, .9); puC.position.set(1.8, 1.9, 1.0); puC.rotation.y = -1.2; { const cap = grp(0, .42, 0, puC.userData.hd); cyl(.36, .4, .22, sbl, 0, 0, 0, cap, 14); box(.4, .04, .6, ink, .3, -.1, 0, cap); }
    flagOn(C, 'PE', -8, 0, -3, 1.3); flagOn(C, 'AR', 8, 0, -3, 1.3); flagOn(C, 'CL', 0, 0, -4, 1.6);
    anchor('pe', jPe, 0, 1, 0); anchor('ar', jAr, 0, 1, 0); anchor('gh', ghC, 0, 1.4, 0); }

  // ================= D. EMBAJADA (x=1500): mesa con águila de EE.UU. y pudú; catálogo "OPCIONES" con tarjetas; maqueta de F-35 con moño
  const D = grp(1500, 0, 0, scene); let egD, puD, cardsD = [], mdD, bowD; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x7a5a46), 0, 0, -10, D); fl.rotation.x = -Math.PI / 2; box(40, 14, .4, toon(0xe8dcc4), 0, 7, -6, D);
    box(6.4, .25, 3.0, wood, 0, 1.55, 0, D); for (const [x, z] of [[-2.9, 1.2], [2.9, 1.2], [-2.9, -1.2], [2.9, -1.2]]) box(.22, 1.5, .22, toon(0x7a4f2a), x, .75, z, D);
    egD = eagle(D, 1.0); egD.position.set(-2.2, 1.65, -.3); egD.rotation.y = .4; egD.userData.mg.visible = false;
    puD = pudu(D, 1.0); puD.position.set(2.4, 1.65, -.2); puD.rotation.y = Math.PI + .2;
    mdD = f35(D, .45); mdD.position.set(0, 2.1, .3); cyl(.12, .2, .45, dark, 0, 1.85, .3, D, 8); bowD = grp(0, .5, 0, mdD); for (const q of [-1, 1]) { const l = sph(.5, red, 0, 0, q * .45, bowD, 10); l.scale.set(.45, .75, 1); } sph(.22, red, 0, 0, 0, bowD, 8);
    const bd = grp(0, 0, -4, D); box(9, 5.2, .25, ink, 0, 4.4, 0, bd); plane(5, .9, word(1000, 180, 'OPCIONES', null, '#ffc21a', 140), 0, 6.4, .14, bd, { transparent: true });
    for (const [i, s, c] of [[0, 'F-16 BLOCK 70', '#ffffff'], [1, 'F-35', '#3cff9a'], [2, 'OTROS…', '#ffffff']]) { const cd = plane(2.6, 3.0, word(520, 600, s.split(' ').length > 2 ? ['F-16', 'BLOCK 70'] : s, c, '#151a26', 120, '#151a26'), (i - 1) * 2.85, 3.9, .16, bd, { transparent: true }); cardsD.push(cd); }
    flagOn(D, 'US', -7.5, 0, -3, 1.4); flagOn(D, 'CL', 7.5, 0, -3, 1.4); anchor('egD', egD, .3, 3, 0); anchor('mdD', mdD, 0, 1.2, 0); anchor('bdD', bd, 0, 7.2, 0); }

  // ================= E. PRECIO (x=2000): F-35 en plataforma giratoria; torre de fajos de dólares que sube a su lado
  const E = grp(2000, 0, 0, scene); let jE, turnE, stE = [], tagE; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x1f4a44), 0, 0, -10, E); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 6; i++) { const r = mesh(new T.RingGeometry(3 + i * 2.2, 3.15 + i * 2.2, 64), basic({ color: 0x3cff9a, transparent: true, opacity: .25 }), 0, .02, 0, E, false); r.rotation.x = -Math.PI / 2; }
    turnE = cyl(3.2, 3.4, .4, toon(0x2a2f38), -1.5, .2, 0, E, 36); jE = f35(E, 1.1); jE.position.set(-1.5, 1.2, 0);
    for (let i = 0; i < 46; i++) { const s = stack(E, 2.6 + (i % 4) * 1.35, Math.floor(i / 4) * .52, -.5 + (i % 2) * .0); s.userData.y0 = s.position.y; stE.push(s); }
    tagE = grp(-1.5, 3.6, 1.2, E); plane(3.2, 1.2, word(640, 240, 'US$ 92 M', '#ffc21a', '#151a26', 150, '#151a26'), 0, 0, 0, tagE, { transparent: true });
    anchor('jE', jE, 0, 1, 0); anchor('stE', E, 4.6, 6.5, -.5); }

  // ================= F. CARRERA (x=2500): en el cielo, Gripen de Brasil adelante; el F-35 chileno los pasa; nubes que vuelan hacia atrás
  const F = grp(2500, 0, 0, scene); let grF = [], jF, clF = [], finF; {
    for (let i = 0; i < 14; i++) clF.push(cloud(F, -30 + i * 5, -3 + (i * 7 % 9), -10 - (i % 4) * 4, 1 + (i % 3) * .5));
    for (let i = 0; i < 3; i++) { const g = gripen(F, .9, { k: 'BR', tail: toon(0x009c3b) }); g.position.set(1.0 + i * .3, 2.4 + (i - 1) * 1.7, -1.2 - i * 1.2); g.userData.fl.visible = true; grF.push(g); }
    jF = f35(F, .95); jF.position.set(-5, 2.6, 1.2); jF.userData.fl.visible = true;
    finF = grp(6.5, 0, -1, F); { for (const q of [-1, 1]) cyl(.12, .12, 7, white, 0, 3.5, q * 4, finF, 8); plane(8, 1.2, ctex(512, 80, (x) => { for (let i = 0; i < 32; i++) for (let j = 0; j < 5; j++) { x.fillStyle = (i + j) % 2 ? '#151a26' : '#ffffff'; x.fillRect(i * 16, j * 16, 16, 16); } }), 0, 6.6, 0, finF).rotation.y = Math.PI / 2; }
    anchor('jF', jF, 0, 1, 0); anchor('grF', grF[1], 0, 1, 0); }

  // ================= G. SIN CONTRATO (x=3000): escritorio con contrato en blanco y "?"; tarjetas de opciones; semáforo "¿AHORA?"
  const G = grp(3000, 0, 0, scene); let docG, stampG, cardsG = [], semG, lightsG = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), toon(0x5a5070), 0, 0, -10, G); fl.rotation.x = -Math.PI / 2; box(40, 14, .4, toon(0x8a7fb0), 0, 7, -7, G);
    box(6, .25, 3.2, wood, 0, 1.55, 0, G); for (const [x, z] of [[-2.7, 1.3], [2.7, 1.3], [-2.7, -1.3], [2.7, -1.3]]) box(.22, 1.5, .22, toon(0x7a4f2a), x, .75, z, G);
    docG = plane(2.4, 3.0, ctex(480, 600, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 480, 600); x.fillStyle = '#151a26'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('CONTRATO', 240, 90); x.font = `400 60px ${FF}`; x.fillText('F-35 × ___', 240, 200); x.fillStyle = '#c8ccd4'; for (let i = 0; i < 4; i++) x.fillRect(60, 260 + i * 45, 360, 12); x.strokeStyle = '#151a26'; x.lineWidth = 4; x.beginPath(); x.moveTo(80, 540); x.lineTo(400, 540); x.stroke(); }), -1.2, 1.7, .2, G); docG.rotation.x = -Math.PI / 2;
    stampG = plane(2.6, 1.0, word(520, 200, 'SIN FIRMA', null, '#d52b1e', 130, '#d52b1e'), -1.2, 1.75, .2, G, { transparent: true }); stampG.rotation.x = -Math.PI / 2; stampG.rotation.z = .25;
    for (const [i, s, c] of [[0, 'F-35', '#3cff9a'], [1, 'F-16', '#ffffff'], [2, '¿OTRO?', '#ffc21a']]) { const cd = plane(1.6, 2.1, word(320, 420, s, c, '#151a26', 100, '#151a26'), 1.6, 2.6, .3, G, { transparent: true }); cardsG.push(cd); }
    semG = grp(4.6, 0, -1.2, G); { cyl(.1, .1, 4.2, dark, 0, 2.1, 0, semG, 8); box(1.0, 2.6, .7, ink, 0, 5.2, 0, semG); for (let i = 0; i < 3; i++) lightsG.push(sph(.32, basic({ color: [0x3a1010, 0x3a3010, 0x103a1a][i] }), 0, 6.1 - i * .85, .34, semG, 14)); sign(semG, '¿AHORA?', '#ffffff', '#151a26', 2.2, .8, -1.9, 0, .6, 130); }
    anchor('docG', docG, 0, 0, 1.2); anchor('semG', semG, 0, 6.8, 0); anchor('cardsG', G, 1.6, 3.9, .3); }

  // ================= H. CIERRE (x=3500): pista nevada al atardecer; F-35 y F-5 lado a lado; pudú con paletas SÍ / NO
  const H_ = grp(3500, 0, 0, scene); let j35H, j5H, puH, padH = []; {
    const gd = mesh(new T.PlaneGeometry(200, 160), snow, 0, 0, -10, H_); gd.rotation.x = -Math.PI / 2; const rw = mesh(new T.PlaneGeometry(40, 7), toon(0x56606a), 0, .03, 0, H_); rw.rotation.x = -Math.PI / 2; for (let i = 0; i < 8; i++) box(2, .02, .22, basic({ color: 0xffffff }), -14 + i * 4, .05, 0, H_);
    for (let i = 0; i < 10; i++) { const h = 8 + (i * 37 % 7), m = grp(-40 + i * 9, 0, -30, H_); mesh(new T.ConeGeometry(h * .7, h, 6), toon(0x6a6a9a), 0, h / 2, 0, m); mesh(new T.ConeGeometry(h * .32, h * .45, 6), white, 0, h * .78, 0, m); }
    j35H = f35(H_, .95); j35H.position.set(-3.6, .75, -.6); j35H.rotation.y = .35; j5H = f5(H_, .85); j5H.position.set(3.6, .6, -.6); j5H.rotation.y = Math.PI - .35;
    puH = pudu(H_, 1.2); puH.position.set(0, 0, 2.2); puH.rotation.y = -Math.PI / 2;
    for (const [q, s, c] of [[-1, 'SÍ', '#2fb86a'], [1, 'NO', '#d52b1e']]) { const p = grp(q * 1.2, 1.5, 2.6, H_); cyl(.05, .05, 1.6, wood, 0, .3, 0, p, 6); plane(1.1, 1.1, word(220, 220, s, c, '#ffffff', 130, '#151a26'), 0, 1.3, .05, p, { transparent: true }); padH.push(p); }
    flagOn(H_, 'CL', -8, 0, -4, 1.5); anchor('puH', puH, 0, 2.5, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G, H_];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(7, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 26, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) { jA.position.set(2.0 + .3 * Math.sin(t * .8), 3.2 + .25 * Math.sin(t * 1.7), 0); jA.rotation.set(.22 + .1 * Math.sin(t * .9), -.75 + .08 * Math.sin(t * .6), .06 * Math.sin(t * 1.3)); jA.userData.fl.visible = true; jA.userData.fl.scale.set(1, .8 + .4 * Math.abs(Math.sin(t * 30)), 1);
      mtsA.forEach((m, i) => { m.position.x = ((-60 + i * 8 - t * 9) % 128 + 128) % 128 - 64; });
      const bv = t - P.invis; jA.visible = !(bv > 0 && bv < 1.0 && Math.floor(bv * 9) % 2 === 1);
      dishA.userData.h.rotation.y = t * 2.2; swA.rotation.z = -t * 3.2; popS(qA, t, P.radar, 1);
      const hd = puA.userData.hd; hd.rotation.z = t > P.radar ? .15 * Math.sin((t - P.radar) * 6) : 0; hd.rotation.y = .2 * Math.sin(t * 1.5);
      popS(bubA, t, P.radar + .15, .7); bubA.position.set(-2.0, 3.3 + .1 * Math.sin(t * 3), 3.0); bubA.lookAt(cam.position); if (t > P.prim - .1) bubA.visible = false;
      popS(medA, t, P.prim, 1); medA.position.set(jA.position.x + .3, jA.position.y + 2.0, 1.3); medA.rotation.y = .3 * Math.sin(t * 2); }
    if (B.visible) { jetsB.forEach((j, i) => { const v = t - P.f5 - i * .06; j.visible = v > 0; j.position.y = .45 + Math.max(0, 5 * (1 - cl(v / .35))) + .08 * land(v - .35); });
      popS(cakeB, t, P.n1976, 1.35); flB.forEach((f, i) => f.scale.set(.7, 1.2 + .4 * Math.sin(t * 17 + i), .7)); popS(calB, t, P.lleg, 1);
      pgB.forEach((p, i) => { p.rotation.z = .12 * Math.sin(t * 6 + i); p.position.x = -3.8 + i * 1.1 + ((t * .5) % 3); }); }
    if (C.visible) { popS(jPe, t, P.peru, .62); popS(jAr, t, P.arg, .62); jPe.rotation.y = .5 + .15 * Math.sin(t); jAr.rotation.y = Math.PI - .5 - .15 * Math.sin(t);
      popS(ghC, t, P.fach, .85); ghC.rotation.y = t * .8; ghC.position.y = 2.9 + .15 * Math.sin(t * 2); popS(q5C, t, P.quinta, 1); q5C.lookAt(cam.position);
      rayC.forEach((r, i) => { r.material.opacity = .06 + .06 * Math.sin(t * 2 + i); }); puC.position.y = 1.9 + .25 * land(t - P.quinta); }
    if (D.visible) { popS(mdD, t, P.f35 - .1, .45); mdD.rotation.y = t * .9; bowD.scale.setScalar(1 + .06 * Math.sin(t * 5));
      cardsD.forEach((c, i) => { const v = t - P.todas + .6 - i * .15; c.visible = v > 0; c.scale.setScalar(Math.max(.01, damp(v, 11, 5)) * (i === 1 && t > P.f35 ? 1 + .08 * Math.sin(t * 6) : 1)); });
      egD.userData.ws.forEach((w, i) => { w.rotation.x = (i ? 1 : -1) * (t > P.desc && t < P.desc + .8 ? .7 * Math.sin(t * 16) : .12 * Math.sin(t * 3)); }); egD.userData.hd.rotation.z = .1 * Math.sin(t * 2.5);
      puD.userData.hd.rotation.y = .3 * Math.sin(t * 1.3); puD.userData.ch.forEach((c) => c.scale.setScalar(t > P.f35 ? 1.8 : 1)); }
    if (E.visible) { turnE.rotation.y = t * .7; jE.rotation.y = t * .7; jE.position.y = 1.2 + .06 * Math.sin(t * 2);
      stE.forEach((s, i) => { const v = t - P.n92 + .2 - i * .03; s.visible = v > 0; s.position.y = s.userData.y0 + Math.max(0, 6 * (1 - cl(v / .3)) ** 2) + .06 * land(v - .3); });
      popS(tagE, t, P.n92 + .8, 1); tagE.lookAt(cam.position); }
    if (F.visible) { clF.forEach((c, i) => { c.position.x = ((-30 + i * 5 - t * 14) % 70 + 70) % 70 - 35; });
      const u = ease(cl((t - P.chile4 + .8) / 1.8)); jF.position.set(mix(-5.5, 4.5, u), 2.6 + .2 * Math.sin(t * 2), 1.2); jF.rotation.z = .08 * Math.sin(t * 3); jF.userData.fl.scale.set(1, .8 + .5 * Math.abs(Math.sin(t * 30)), 1);
      grF.forEach((g, i) => { g.position.y = 2.4 + (i - 1) * 1.7 + .15 * Math.sin(t * 2 + i); g.rotation.z = .06 * Math.sin(t * 2.5 + i); }); }
    if (G.visible) { const sv = t - P.cont; stampG.visible = sv > 0; stampG.scale.setScalar(sv > 0 ? 1 + 1.5 * Math.max(0, 1 - sv / .18) : 1);
      cardsG.forEach((c, i) => { const v = t - P.opc - i * .12; const k = ease(cl(v / .45)); c.visible = v > 0; c.position.set(1.6 + (i - 1) * 1.55 * k, 2.6 + .12 * Math.sin(t * 2 + i), .3 - Math.abs(i - 1) * .2 * k); c.rotation.z = -(i - 1) * .22 * k; c.scale.setScalar(Math.max(.01, damp(v, 11, 5))); });
      const w = t - P.crit; popS(semG, t, P.crit - .2, 1); lightsG.forEach((l, i) => { const on = w < .6 ? i === 2 : w < 1.2 ? i === 1 : i === 0; l.material.color.setHex(on ? [0xff3a2a, 0xffc21a, 0x3cff7a][i] : [0x3a1010, 0x3a3010, 0x103a1a][i]); }); }
    if (H_.visible) { const v = t - P.si; padH.forEach((p, i) => { const up = v > 0 ? (Math.floor(v / .5) % 2 === i ? 1 : 0) : 0; p.position.y = 1.5 + .7 * up; p.rotation.z = (i ? -.1 : .1) * up; }); puH.userData.hd.rotation.y = .4 * Math.sin(t * 2); j35H.rotation.y = .35 + .05 * Math.sin(t); }
  } };
}
