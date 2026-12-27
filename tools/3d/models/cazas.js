// Sudamérica elige bando en el cielo (reel 27/12/2026): Gripen (Suecia) vs. F-16 (EE.UU.). Siete decorados (x = 0..3000, se elige por la x de la mira):
//  GANCHO (0): Sudamérica en relieve partida en dos colores (Brasil y Colombia azul-amarillo sueco, Argentina y Perú rojo-azul de EE.UU.) y dos cazas de juguete (Gripen y F-16) que pasan con estela y se cruzan. Cierre: carteles ¿GRIPEN? / ¿F-16?
//  BRASIL (500): pista con 36 Gripen en fila; caen 16 nuevos desde el cielo (52); contrato con pluma que firma
//  COLOMBIA (1000): ring de boxeo, Gripen y F-16 en pedestales; el Gripen sube con trofeo y el F-16 se cae; placa 17
//  ARGENTINA (1500): hangar con 24 lugares: 12 F-16 usados (con parches y bandera danesa en la cola) que aterrizan + 12 lugares vacíos punteados
//  PERÚ (2000): 24 F-16 nuevos con moño de regalo y brillo
//  BALANZA (2500): 1 Gripen nuevo pesa más que 10 F-16 usados (pilas de monedas 131 vs 125)
//  FÁBRICA (3000): línea de montaje en Brasil: el Gripen se arma pieza por pieza con brazos robot; banderas de Brasil y Suecia
// Reusables nuevos: gripen(), f16() (con parts para armar), flagTex(), coins().
import { GEO } from './_sudamerica.js';
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, 3, 12, 0, 1, 0]] }, p);
  for (const k of ['cross', 'firm', 'd16', 'n52', 'col', 'gano', 'arg', 'usa', 'llega', 'peru', 'nue', 'div', 'uno', 'diez', 'arman', 'unica', 'q1', 'q2']) if (P[k] === undefined) P[k] = N;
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
    DK: ctex(300, 200, (x) => { x.fillStyle = '#c8102e'; x.fillRect(0, 0, 300, 200); x.fillStyle = '#fff'; x.fillRect(90, 0, 30, 200); x.fillRect(0, 85, 300, 30); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.15, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FT[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  // ---- piezas planas extruidas (alas, colas) a partir de un polígono en (x, z) o (x, y)
  const flatXZ = (pts, th, m, par, y = 0) => { const sh = new T.Shape(pts.map(([a, b]) => new T.Vector2(a, b))); const g = new T.ExtrudeGeometry(sh, { depth: th, bevelEnabled: false }); g.rotateX(-Math.PI / 2); g.translate(0, -th / 2, 0); return mesh(g, m, 0, y, 0, par); };
  const flatXY = (pts, th, m, par) => { const sh = new T.Shape(pts.map(([a, b]) => new T.Vector2(a, b))); const g = new T.ExtrudeGeometry(sh, { depth: th, bevelEnabled: false }); g.translate(0, 0, -th / 2); return mesh(g, m, 0, 0, 0, par); };
  const roundel = (c1, c2) => ctex(128, 128, (x) => { x.fillStyle = c1; x.beginPath(); x.arc(64, 64, 60, 0, 7); x.fill(); x.fillStyle = c2; x.beginPath(); x.arc(64, 64, 34, 0, 7); x.fill(); });
  const RD = { SE: roundel('#0a5ca8', '#ffcc00'), US: roundel('#1f2f5e', '#ffffff'), AR: roundel('#74acdf', '#ffffff'), PE: roundel('#d91023', '#ffffff'), BR: roundel('#009c3b', '#ffdf00'), CO: roundel('#fcd116', '#003893') };
  // ---- GRIPEN de juguete (ala delta + canards), mira a +x. o.k = clave de escarapela; o.tail = material de la punta de la cola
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
  // ---- F-16 de juguete (ala trapezoidal, toma de aire abajo, cabina burbuja), mira a +x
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
  const SK = [skT('#3d8fd6', '#9fd4f5', '#e9f7ff'), skT('#4aa0e0', '#a8dcf8', '#fff3d6'), skT('#2f5fa8', '#7fb0e8', '#dde8ff'), skT('#5a86b8', '#b4cde4', '#eef2f6'), skT('#3d8fd6', '#ffd0a0', '#fff0d8'), skT('#253c6e', '#5a7fbf', '#c8d6f0'), skT('#4a6a8a', '#9cb4cc', '#e6eef4')];

  // ================= A. GANCHO (x=0): Sudamérica partida en dos colores + Gripen y F-16 que se cruzan
  const lon0 = -60, lat0 = -20, SC = .34, X = (lo) => (lo - lon0) * SC, Z = (la) => -(la - lat0) * SC;
  const slabG = (par, rings, h, mat) => { for (const r of rings) { if (r.length < 6) continue; const sh = new T.Shape(r.map(([a, b]) => new T.Vector2(X(a), -Z(b)))); const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); const m = mesh(g, mat, 0, 0, 0, par); m.castShadow = false; } };
  const A = grp(0, 0, 0, scene); let mapA = {}, gA, fA, tgA, tfA, q1A, q2A; {
    const sea = mesh(new T.PlaneGeometry(200, 200), lam(0x3a8fd0), 0, -.05, 0, A, false); sea.rotation.x = -Math.PI / 2;
    const SE_ = toon(0x2a7fd6), US_ = toon(0xe0483e), NEU = toon(0xf4ead0);
    for (const k of ['Brazil', 'Colombia']) { const g = grp(0, 0, 0, A); slabG(g, GEO[k], .6, SE_); mapA[k] = g; }
    for (const k of ['Argentina', 'Peru']) { const g = grp(0, 0, 0, A); slabG(g, GEO[k], .6, US_); mapA[k] = g; }
    for (const k of ['Ecuador', 'Venezuela', 'Bolivia', 'Chile', 'Paraguay', 'Uruguay', 'Guyana', 'Suriname', 'Panama']) if (GEO[k]) slabG(A, GEO[k], .35, NEU);
    gA = gripen(A, 1.15); fA = f16(A, 1.15); tgA = trail(A, 0xfff4b0); tfA = trail(A, 0xffffff);
    q1A = plane(3.2, 1.5, qT('¿GRIPEN?', '#0a5ca8'), 0, 0, 0, A, { transparent: true }); q2A = plane(3.2, 1.5, qT('¿F-16?', '#d9312b'), 0, 0, 0, A, { transparent: true });
    for (const [x, z] of [[-9, -6], [8, -9], [-6, 9]]) cloud(A, x, 6, z, .8);
    anchor('gA', gA, 0, .6, 0); anchor('fA', fA, 0, .6, 0); anchor('brA', A, X(-50), .7, Z(-9)); anchor('coA', A, X(-73.5), .7, Z(4)); anchor('arA', A, X(-65), .7, Z(-36)); anchor('peA', A, X(-75), .7, Z(-10)); }

  // ================= B. BRASIL (x=500): pista con 36 Gripen + 16 que bajan del cielo; contrato con pluma
  const B = grp(500, 0, 0, scene); let jetsB = [], docB, penB; {
    tarmac(B, 0x56606a); const gr = mesh(new T.PlaneGeometry(200, 60), toon(0x8fcf6a), 0, -.01, -45, B); gr.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 9; i++) { const l = box(.9, .02, .15, basic({ color: 0xfff2a0 }), -16 + i * 4, .01, 2.6, B); }
    for (let i = 0; i < 52; i++) { const c = i % 13, r = Math.floor(i / 13); const j = gripen(B, .55, { k: 'BR', tail: i >= 36 ? toon(0x009c3b) : yel }); j.position.set(-14.5 + c * 2.4, .45, -11 + r * 3.0); j.rotation.y = Math.PI / 2 + .02; jetsB.push(j); }
    flagOn(B, 'BR', -17, 0, 1, 1.3); flagOn(B, 'SE', 16, 0, -1, 1.1);
    docB = grp(6.5, 0, 4.2, B); { box(2.4, .05, 3.0, white, 0, 1.6, 0, docB); plane(2.2, 2.8, ctex(440, 560, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 440, 560); x.fillStyle = '#151a26'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('CONTRATO', 220, 90); x.font = `400 120px ${FF}`; x.fillStyle = '#0a5ca8'; x.fillText('+16', 220, 240); x.font = `400 48px ${FF}`; x.fillStyle = '#151a26'; x.fillText('GRIPEN', 220, 310); x.fillText('18 / 12 / 2026', 220, 380); x.fillStyle = '#c8ccd4'; for (let i = 0; i < 2; i++) x.fillRect(60, 430 + i * 40, 320, 10); }), 0, 1.64, 0, docB).rotation.x = -Math.PI / 2; box(2.6, 1.6, .2, wood, 0, .8, -1.2, docB); box(.2, 1.6, 2.6, wood, -1.2, .8, 0, docB); }
    docB.rotation.y = -.25; penB = grp(0, 0, 0, docB); { const pc = cyl(.08, .08, 1.4, navy, 0, .7, 0, penB, 10); mesh(new T.ConeGeometry(.08, .25, 10), gold, 0, -.1, 0, penB).rotation.x = Math.PI; }
    anchor('docB', docB, 0, 2.2, 0); anchor('newB', B, 0, 1.4, -11); anchor('flB', B, -17, 3.8, 1); }

  // ================= C. COLOMBIA (x=1000): ring de boxeo; Gripen y F-16 en pedestales; el Gripen gana
  const C = grp(1000, 0, 0, scene); let gC, fC, pdC = [], trC, plC; {
    tarmac(C, 0x3a4a7a); const ring = box(12, .8, 9, toon(0x2f6fd0), 0, .4, -1, C); box(12.2, .1, 9.2, white, 0, .82, -1, C);
    for (const [x, z] of [[-6, 3.5], [6, 3.5], [-6, -5.5], [6, -5.5]]) { cyl(.15, .15, 3, gold, x, 2.3, z, C, 8); }
    for (let h = 0; h < 3; h++) for (const [a, b, c, d] of [[-6, 3.5, 6, 3.5], [-6, -5.5, 6, -5.5], [-6, 3.5, -6, -5.5], [6, 3.5, 6, -5.5]]) { const len = Math.hypot(c - a, d - b); const r = cyl(.05, .05, len, [red, white, sbl][h], (a + c) / 2, 1.5 + h * .6, (b + d) / 2, C, 6); r.rotation.z = Math.PI / 2; r.rotation.y = -Math.atan2(d - b, c - a); }
    for (const [x, m] of [[-2.8, sbl], [2.8, red]]) { const p = grp(x, .85, -1, C); cyl(1.4, 1.6, .6, m, 0, .3, 0, p, 24); pdC.push(p); }
    gC = gripen(pdC[0], .9, { k: 'CO' }); gC.position.set(0, 1.6, 0); gC.rotation.y = -.5; fC = f16(pdC[1], .9); fC.position.set(0, 1.6, 0); fC.rotation.y = Math.PI + .5;
    trC = grp(0, 0, 0, pdC[0]); { cyl(.35, .2, .6, gold, 0, 0, 0, trC, 16); cyl(.12, .12, .4, gold, 0, -.45, 0, trC, 10); cyl(.35, .35, .1, gold, 0, -.7, 0, trC, 16); }
    plC = plane(2.6, 1.3, word(520, 260, '17', '#fcd116', '#151a26', 210, '#151a26'), -2.8, 4.5, -1, C, { transparent: true });
    flagOn(C, 'CO', -8.5, 0, -3, 1.3); anchor('gC', gC, 0, 1.0, 0); anchor('fC', fC, 0, 1.0, 0); }

  // ================= D. ARGENTINA (x=1500): hangar con 24 lugares: 12 F-16 usados que llegan + 12 vacíos
  const D = grp(1500, 0, 0, scene); let jetsD = [], slotsD = []; {
    tarmac(D, 0x5c646e); const hg = grp(0, 0, -20, D); { const r = mesh(new T.CylinderGeometry(6, 6, 26, 28, 1, false, 0, Math.PI), toon(0x7f8fa3), 0, 0, 0, hg); r.rotation.z = Math.PI / 2; r.rotation.y = 0; box(26, .3, .3, gray2, 0, 6, 0, hg); plane(8, 1.6, word(1000, 200, 'FUERZA AÉREA', '#74acdf', '#ffffff', 140), 0, 6.8, 1.0, hg, { transparent: true }); }
    for (let i = 0; i < 24; i++) { const c = i % 6, r = Math.floor(i / 6); const x = -9 + c * 3.6, z = 3 - r * 3.4;
      if (i < 12) { const j = f16(D, .58, { k: 'AR', tail: toon(0x74acdf), dk: true, patch: true }); j.position.set(x, .45, z); j.rotation.y = Math.PI / 2; jetsD.push(j); }
      else { const s = grp(x, .02, z, D); for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2; box(.5, .02, .1, basic({ color: 0xffffff }), Math.cos(a) * 1.2, 0, Math.sin(a) * 1.2, s).rotation.y = -a + Math.PI / 2; } slotsD.push(s); } }
    flagOn(D, 'AR', -13, 0, 1, 1.3); flagOn(D, 'DK', 13, 0, -1, 1.0);
    anchor('j0D', jetsD[0], 0, 1, 0); anchor('slD', slotsD[3], 0, .8, 0); anchor('dkD', jetsD[5], -1.2, 1.2, 0); }

  // ================= E. PERÚ (x=2000): 24 F-16 nuevos con moño de regalo y brillo
  const E = grp(2000, 0, 0, scene); let jetsE = [], bowsE = [], shE; {
    tarmac(E, 0x6a727c); for (let i = 0; i < 24; i++) { const c = i % 6, r = Math.floor(i / 6); const j = f16(E, .58, { k: 'PE', tail: red, body: toon(0xc4ccd6) }); j.position.set(-9 + c * 3.6, .45, 3 - r * 3.4); j.rotation.y = Math.PI / 2; jetsE.push(j);
      const b = grp(0, .7, 0, j); for (const q of [-1, 1]) { const l = sph(.35, red, 0, 0, q * .3, b, 10); l.scale.set(.5, .8, 1); } sph(.16, red, 0, 0, 0, b, 8); bowsE.push(b); }
    flagOn(E, 'PE', -13, 0, 1, 1.3); flagOn(E, 'US', 13, 0, -1, 1.0);
    shE = mesh(new T.PlaneGeometry(1.2, 30), basic({ color: 0xffffff, transparent: true, opacity: .35 }), 0, .6, -4, E, false); shE.rotation.x = -Math.PI / 2;
    anchor('j0E', jetsE[2], 0, 1.2, 0); }

  // ================= F. BALANZA (x=2500): 1 Gripen nuevo vs 10 F-16 usados; monedas 131 vs 125
  const F = grp(2500, 0, 0, scene); let beamF, panF = [], cnF = []; {
    tarmac(F, 0x2d3f6e, 80, 80); const post = cyl(.4, .6, 5, gold, 0, 2.5, -2, F, 16); cyl(1.6, 1.9, .5, gold, 0, .25, -2, F, 20);
    beamF = grp(0, 5.2, -2, F); box(8.4, .35, .5, gold, 0, 0, 0, beamF); sph(.5, gold, 0, 0, 0, beamF, 14);
    for (const q of [-1, 1]) { const h = grp(q * 3.8, 0, 0, beamF); for (let k = 0; k < 3; k++) { const a = k * 2.09; const r = cyl(.03, .03, 2.2, dark, Math.cos(a) * .9, -1.1, Math.sin(a) * .9, h, 5); r.rotation.z = Math.cos(a) * .4; r.rotation.x = -Math.sin(a) * .4; } const pan = grp(0, -2.2, 0, h); cyl(1.7, 1.5, .25, steel, 0, 0, 0, pan, 24); panF.push(pan); }
    const g1 = gripen(panF[0], .6, { body: toon(0xbcc6d2) }); g1.position.set(0, .55, 0); g1.rotation.y = -.4;
    for (let i = 0; i < 10; i++) { const j = f16(panF[1], .24, { k: 'AR', tail: toon(0x74acdf), patch: true }); j.position.set(-.9 + (i % 4) * .6, .3 + Math.floor(i / 4) * .38, -.5 + (i % 2) * .8); j.rotation.y = .3; }
    cnF.push(coins(F, 13, -3.8, 1.0), coins(F, 12, 3.8, 1.0, toon(0xd8d8d8)));
    anchor('gF', panF[0], 0, 1.6, 0); anchor('fF', panF[1], 0, 1.8, 0); anchor('c1F', cnF[0], 0, 2.6, 0); anchor('c2F', cnF[1], 0, 2.4, 0); }

  // ================= G. FÁBRICA (x=3000): línea de montaje; el Gripen se arma pieza por pieza con brazos robot
  const G = grp(3000, 0, 0, scene); let gG, armsG = [], lineG = []; {
    const fl = mesh(new T.PlaneGeometry(60, 60), toon(0xd8dde4), 0, 0, -10, G); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 3; i++) box(40, .02, .2, basic({ color: 0xffcc00 }), 0, .01, 3.5 - i * 7, G);
    const wl = box(60, 14, .4, toon(0xa9b4c2), 0, 7, -14, G); for (let i = 0; i < 6; i++) box(4, 2.2, .1, toon(0xe8f4ff), -15 + i * 6, 9, -13.7, G);
    gG = gripen(G, 1.25, { k: 'BR', tail: toon(0x009c3b) }); gG.position.set(0, 1.6, 0); gG.rotation.y = -.35; cyl(.3, .4, 1.2, dark, 0, .6, 0, G, 10); box(3, .2, 1.2, gray2, 0, 1.15, 0, G);
    for (const [x, z, q] of [[-3.5, 1.5, 1], [3.5, -1.2, -1], [-3, -2.5, 1]]) { const a = grp(x, 0, z, G); cyl(.6, .7, .5, org, 0, .25, 0, a, 16); const s1 = grp(0, .5, 0, a); box(.35, 2.4, .35, org, 0, 1.2, 0, s1); const s2 = grp(0, 2.4, 0, s1); box(.3, 2.0, .3, org, 0, 1.0, 0, s2); sph(.25, dark, 0, 2.0, 0, s2, 10); const sp = sph(.12, basic({ color: 0xfff6a0 }), 0, 2.2, 0, s2, 8); a.userData = { s1, s2, sp, q }; armsG.push(a); }
    for (let i = 0; i < 2; i++) { const j = gripen(G, .8, { k: 'BR', tail: toon(0x009c3b) }); j.position.set(-9 - i * 6, .9, -5); j.rotation.y = -.2; lineG.push(j); }
    flagOn(G, 'BR', 6.5, 0, -3, 1.3); flagOn(G, 'SE', 9, 0, -4, 1.1);
    anchor('gG', gG, 0, 1.4, 0); anchor('wingG', gG, -.6, 0, 1.8); anchor('canG', gG, 1.2, .3, .9); anchor('tailG', gG, -1.6, 1.4, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  const reveal = (j, t, ts) => j.userData.parts.forEach((p, i) => { const u = t - ts[i]; p.visible = u > 0; const k = cl(u / .45); p.position.y = (1 - ease(k)) * 3.5 + .15 * land(u - .45); p.scale.setScalar(Math.max(.01, .4 + .6 * ease(k))); });
  const fly = (j, tr, t, p0, p1, u, bank = 0) => { const p = new T.Vector3().lerpVectors(p0, p1, u); j.position.copy(p); const d = new T.Vector3().subVectors(p1, p0); j.rotation.set(bank, -Math.atan2(d.z, d.x), 0); j.userData.fl.visible = true; j.userData.fl.scale.set(1, .8 + .4 * Math.abs(Math.sin(t * 30)), 1); if (tr) { const len = Math.min(9, d.length() * u + .01); const back = d.clone().normalize().multiplyScalar(-len / 2 - 1.5 * j.scale.x); tr.position.copy(p).add(back); tr.scale.set(1.2, len, 1.2); tr.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.clone().normalize().negate()); } };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 26, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) { const lp = .5 + .5 * Math.sin(t * .8); const sp = Math.max(0, damp(t - P.cross + .5, 9, 4));
      for (const k of ['Brazil', 'Colombia']) mapA[k].position.y = .25 * land(t - .2) + (t > P.cross ? .3 * Math.max(0, Math.sin((t - P.cross) * 3)) * Math.exp(-(t - P.cross)) : 0);
      for (const k of ['Argentina', 'Peru']) mapA[k].position.y = .25 * land(t - .5) + (t > P.cross + .4 ? .3 * Math.max(0, Math.sin((t - P.cross - .4) * 3)) * Math.exp(-(t - P.cross - .4)) : 0);
      const u = ((t * .11) % 1); const ga0 = new T.Vector3(-12, 4.2, 4), ga1 = new T.Vector3(12, 4.6, -4), fa0 = new T.Vector3(12, 3.6, 4.5), fa1 = new T.Vector3(-12, 4.0, -3.5);
      const uu = t < 6 ? mix(.36, .62, t / 6) : u; fly(gA, tgA, t, ga0, ga1, uu, -.35 + .1 * Math.sin(t * 2)); fly(fA, tfA, t, fa0, fa1, uu, .35 + .1 * Math.sin(t * 2 + 1));
      for (const [s, k, x] of [[q1A, P.q1, -2.4], [q2A, P.q2, 2.4]]) { popS(s, t, k, .9); s.position.set(x, 6.4 + .15 * Math.sin(t * 3 + k), 1.5); s.lookAt(cam.position); } }
    if (B.visible) { jetsB.forEach((j, i) => { if (i < 36) { j.position.y = .45; return; } const k = i - 36, u = t - P.d16 - k * .09; j.visible = u > 0; j.position.y = .45 + Math.max(0, 9 * (1 - cl(u / .45)) ** 2) + .15 * land(u - .45); });
      const fu = t - P.firm; penB.position.set(mix(-.6, .7, cl(fu / .8)) + .1 * Math.sin(fu * 18) * (fu > 0 && fu < .8 ? 1 : 0), 1.7 + (fu < 0 || fu > .9 ? .5 : 0), .7 + .3 * Math.sin(cl(fu / .8) * 9)); penB.rotation.z = -.4; docB.scale.setScalar(1 + .06 * land(fu - .8)); }
    if (C.visible) { const gu = t - P.gano; pdC[0].position.y = .85 + (gu > 0 ? 1.4 * ease(cl(gu / .6)) : 0); gC.rotation.y = -.5 + (gu > 0 ? .6 * Math.sin(gu * 2) : .08 * Math.sin(t * 2)); gC.position.y = 1.6 + .15 * Math.sin(t * 3);
      fC.rotation.z = gu > 0 ? -1.2 * ease(cl((gu - .2) / .5)) : 0; fC.position.y = gu > 0 ? mix(1.6, .9, ease(cl((gu - .2) / .5))) + .1 * land(gu - .7) : 1.6 + .15 * Math.sin(t * 3 + 1);
      trC.visible = gu > .3; trC.position.set(0, 3.0 + .1 * Math.sin(t * 4), 0); trC.scale.setScalar(Math.max(.01, damp(gu - .3, 11, 5))); popS(plC, t, P.col + 1.6, 1); plC.position.y = 5.0 + .1 * Math.sin(t * 2.5); }
    if (D.visible) { jetsD.forEach((j, i) => { const u = t - P.arg - i * .16; const c = i % 6, r = Math.floor(i / 6); const tx = -9 + c * 3.6, tz = 3 - r * 3.4; j.visible = u > 0; const k = cl(u / .7); j.position.set(tx - 16 * (1 - ease(k)), .45 + 7 * (1 - ease(k)) ** 2 + .12 * land(u - .7) + .2 * land(t - P.llega - i * .05), tz); j.rotation.z = -.25 * (1 - k); j.userData.fl.visible = k < 1; });
      slotsD.forEach((s, i) => { s.scale.setScalar(1 + .1 * Math.sin(t * 5 + i)); }); }
    if (E.visible) { jetsE.forEach((j, i) => { const u = t - P.peru - i * .04; j.visible = u > 0; j.position.y = .45 + Math.max(0, 5 * (1 - cl(u / .35))) + .1 * land(u - .35); });
      bowsE.forEach((b, i) => { const u = t - P.nue - i * .03; b.visible = u > -.0 && t > P.nue; b.scale.setScalar(Math.max(.01, damp(u, 12, 5)) * (1 + .1 * Math.sin(t * 6 + i))); b.rotation.x = .2 * Math.sin(t * 3 + i); });
      shE.position.x = -14 + ((t - P.nue) * 14) % 30; shE.visible = t > P.nue; }
    if (F.visible) { const tilt = -.32 * ease(cl((t - P.uno) / .9)) + (t > P.uno ? .05 * Math.exp(-(t - P.uno - .9) * 2) * Math.sin((t - P.uno) * 9) : 0) - (t > P.diez ? .04 * Math.sin((t - P.diez) * 6) * Math.exp(-(t - P.diez)) : 0); beamF.rotation.z = -tilt; panF.forEach((p) => { p.rotation.z = tilt; });
      cnF.forEach((g, gi) => g.userData.cs.forEach((c, i) => { const u = t - (gi ? P.diez : P.uno) - i * .06; c.visible = u > 0; c.position.y = .08 + i * .17 + Math.max(0, 5 * (1 - cl(u / .3))); })); }
    if (G.visible) { const t0 = P.arman - .9; reveal(gG, t, [t0 - .6, t0, t0 + .4, t0 + .8, t0 + 1.1, t0 + 1.5]);
      armsG.forEach((a, i) => { const u = a.userData; a.rotation.y = .6 * Math.sin(t * 1.2 + i) * u.q; u.s1.rotation.z = .5 + .2 * Math.sin(t * 2.2 + i); u.s2.rotation.z = -1.2 + .3 * Math.sin(t * 3 + i * 2); u.sp.visible = (t * 7 + i) % 1 < .5; u.sp.scale.setScalar(.6 + .8 * Math.abs(Math.sin(t * 23 + i))); });
      lineG.forEach((j, i) => { j.position.x = -9 - i * 6 + ((t * .6) % 3); }); gG.rotation.y = -.35 + .25 * Math.sin(t * .5); }
  } };
}
