// Silala: el río que Bolivia decía que no era un río (reel 25/12/2026). Siete decorados (x = 0/500/.../3000), se elige por la x de la cámara.
//  GANCHO (0): altiplano con volcanes, el Silala que corre (agua animada), LLAMA (Bolivia) con cartel ¿RÍO? NO, PUDÚ (Chile) con balde, hito con banderas, sello A LA HAYA
//  MAPA (500): Bolivia y Chile en relieve, gota en el Silala, columna de 4.400 m, el río que baja hasta Antofagasta
//  TREN (1000): locomotora de vapor de juguete que se ARMA pieza por pieza + canal de piedra + tanque de agua + cartel ANTOFAGASTA
//  PERMISO (1500): documento PERMISO DE AGUAS con sello ANULADO 1997; llama con megáfono y sirena junto al canal que cruza a Chile
//  LA HAYA (2000): palacio de juguete + BALANZA (pudú RÍO COMPARTIDO vs. llama AGUA ARTIFICIAL $), gotas y monedas
//  GIRO (2500): la llama da vuelta el cartel (SÍ, ES UN RÍO), calendario 2022, sello CHILE NO PAGA, juez que se encoge de hombros + planta rodadora · CIERRE (3000)
// Reusables nuevos: ribbon() (agua que corre por una curva), canal() de piedra, loco() (locomotora por piezas), scale() (balanza), judge(), tumble().
import { GEOB } from './_bolivia.js';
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
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.08); x.fillStyle = 'rgba(255,250,240,.92)'; x.fillRect(-300, -130, 600, 260); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-290, -120, 580, 240); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 ${l2 ? 120 : 130}px ${FF}`; x.fillText(l1, 0, l2 ? 24 : 50, 540); if (l2) { x.font = `400 62px ${FF}`; x.fillText(l2, 0, 98, 520); } });
  // cielos: altiplano lila, mapa (noche índigo), tren (sepia dorado), permiso (turquesa), La Haya (gris azul), giro (rosa flamenco), cierre (atardecer lila)
  const SK = [skT('#5b4a9e', '#b9a4e0', '#ffe1c2'), skT('#120f2e', '#2a2360', '#3d3a7a'), skT('#d98a3a', '#f2c27a', '#fff0d0'), skT('#1f8f94', '#8fdad6', '#e9fbf6'), skT('#3d5272', '#8ea4c2', '#e2e8f2'), skT('#e0587a', '#f7a8b8', '#fff0ee'), skT('#7a4fb0', '#e39ab8', '#ffd9a8')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0xb89a6a, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe0303f), yel = toon(0xffc81e), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), gold = toon(0xffcc33), stone = toon(0x9b8f86), stone2 = toon(0x786c66), ochre = toon(0xc98a4a), lil = toon(0x7d5fc4), tur = toon(0x2bc4c4), navy = toon(0x23306e), mag = toon(0xd9327a), aguM = toon(0xe0303f), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518), blk = toon(0x22222a), brass = toon(0xd9a43a), brick = toon(0xb5573a), brick2 = toon(0x8a3e2a), roof = toon(0x3f6f6a);
  const FL = {
    CL: ctex(270, 180, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); star(x, 45, 45, 26, '#ffffff'); }),
    BO: ctex(270, 180, (x) => { ['#d52b1e', '#f9e300', '#007934'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffc81e'; x.fillText('?', 128, 228); });
  const rnd = (k) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const ground = (par, c) => { const gr = mesh(new T.PlaneGeometry(300, 300), lam(c), 0, 0, -20, par, false); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; return gr; };
  // volcán nevado (facetado, cumbre blanca)
  const peak = (par, x, z, r, h, seed) => { const g = new T.ConeGeometry(r, h, 11, 6).toNonIndexed(), a = g.attributes.position, off = {}; let s = seed; const R = () => (s = (s * 16807 + 11) % 2147483647) / 2147483647; for (let i = 0; i < a.count; i++) { const k = [a.getX(i), a.getY(i), a.getZ(i)].map((v) => v.toFixed(2)).join(); off[k] ??= [(R() - .5) * r * .26, (R() - .5) * h * .10, (R() - .5) * r * .26]; const o = off[k], top = a.getY(i) > h * .49 ? 0 : 1; a.setXYZ(i, a.getX(i) + o[0] * top, a.getY(i) + o[1] * top, a.getZ(i) + o[2] * top); } const c = new Float32Array(a.count * 3), C = new T.Color(); for (let i = 0; i < a.count; i += 3) { const yy = (a.getY(i) + a.getY(i + 1) + a.getY(i + 2)) / 3 / h + .5; C.set(yy > .62 ? 0xffffff : yy > .46 ? (R() > .5 ? 0xf3f0ff : 0x9a7fb8) : (R() > .5 ? 0xb88a6a : 0xa07a8a)); for (let k = 0; k < 3; k++) c.set([C.r, C.g, C.b], (i + k) * 3); } g.setAttribute('color', new T.BufferAttribute(c, 3)); g.computeVertexNormals(); return mesh(g, noOL(new T.MeshLambertMaterial({ vertexColors: true, flatShading: true })), x, h / 2 - .4, z, par, false); };
  const altiplano = (par, seed = 1, n = 6) => { ground(par, 0xcfa77a); for (let i = 0; i < n; i++) peak(par, -22 + i * 9 + (i % 2) * 2, -24 - (i % 3) * 5, 7 + (i % 3) * 1.5, 9 + ((i + seed) % 3) * 2.5, 7 + i * 13 + seed); for (let i = 0; i < 40; i++) { const s = sph(.12 + (i % 4) * .06, toon([0xa8b45a, 0x8a9a48, 0xc9b06a][i % 3]), -12 + (i * 3.7) % 24, .04, -9 + (i * 5.3) % 13, par, 6); s.scale.y = .55; } };
  // agua que corre: cinta por una curva con textura que se desplaza
  const waterTex = () => { const t = ctex(64, 256, (x) => { const g = x.createLinearGradient(0, 0, 64, 0); g.addColorStop(0, '#1f8fd1'); g.addColorStop(.5, '#4fd6e8'); g.addColorStop(1, '#1f8fd1'); x.fillStyle = g; x.fillRect(0, 0, 64, 256); x.strokeStyle = 'rgba(255,255,255,.75)'; x.lineWidth = 5; for (let i = 0; i < 6; i++) { x.beginPath(); const y = i * 43 + 10, xo = (i * 23) % 40; x.moveTo(8 + xo * .3, y); x.quadraticCurveTo(32, y + 14, 56 - xo * .3, y + 4); x.stroke(); } }); t.wrapS = t.wrapT = T.RepeatWrapping; return t; };
  const waters = [], ribbon = (par, pts, w, y = .05, rep = 6) => { const cv = new T.CatmullRomCurve3(pts.map(([x, z]) => new T.Vector3(x, y, z))), N = 80, pos = [], uv = [], idx = []; for (let i = 0; i <= N; i++) { const u = i / N, p0 = cv.getPointAt(u), tg = cv.getTangentAt(u), nx = -tg.z, nz = tg.x, l = Math.hypot(nx, nz) || 1; pos.push(p0.x + nx / l * w / 2, y, p0.z + nz / l * w / 2, p0.x - nx / l * w / 2, y, p0.z - nz / l * w / 2); uv.push(0, u * rep, 1, u * rep); if (i < N) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); const tx = waterTex(); tx.repeat.set(1, 1); const m = mesh(g, basic({ map: tx, side: T.DoubleSide }), 0, 0, 0, par, false); m.userData = { tx, cv }; waters.push(m); return m; };
  const flowW = (t) => waters.forEach((m) => { m.userData.tx.offset.y = -t * .9; });
  // canal de piedra recto de (x0,z0) a (x1,z1)
  const canal = (par, x0, z0, x1, z1, n = 6) => { const segs = [], L = Math.hypot(x1 - x0, z1 - z0), ry = Math.atan2(x1 - x0, z1 - z0); for (let i = 0; i < n; i++) { const f = (i + .5) / n, g = grp(mix(x0, x1, f), 0, mix(z0, z1, f), par); g.rotation.y = ry; const l = L / n * .98; box(1.0, .12, l, stone2, 0, .06, 0, g); for (const q of [-1, 1]) box(.18, .45, l, stone, q * .5, .22, 0, g); segs.push(g); } const w = ribbon(par, [[x0, z0], [x1, z1]], .82, .16, 3); return { segs, w }; };
  // ---- LLAMA (Bolivia) de bolivia.js, con gorro de lana; mira a +x
  function llama(par, s) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const w = toon(0xfff1dc), w2 = toon(0xf1d9b8), k = toon(0x2a1a20), pk = toon(0xff8fa0), u = { legs: [] };
    const body = grp(0, 1.28, 0, g); const bm = sph(.62, w, 0, 0, 0, body, 20); bm.scale.set(1.32, .92, .88); for (let i = 0; i < 16; i++) { const a = rnd(i) * 6.28, b = (rnd(i + 40) - .35) * 1.6; sph(.2 + rnd(i + 9) * .08, w, Math.cos(a) * .72 * Math.cos(b), Math.sin(b) * .46, Math.sin(a) * .5 * Math.cos(b), body, 9).receiveShadow = false; } const sad = mesh(new T.SphereGeometry(.66, 22, 10, 0, 6.2832, 0, 1.25), aguM, 0, .02, 0, body); sad.scale.set(.82, .98, 1.02);
    for (const [x, z] of [[.5, .26], [.5, -.26], [-.5, .26], [-.5, -.26]]) { const l = grp(x, 1.0, z, g); cyl(.15, .10, .9, w, 0, -.45, 0, l, 10); cyl(.105, .12, .14, k, .02, -.93, 0, l, 10); u.legs.push(l); }
    const nk = grp(.66, 1.5, 0, g), H = 1.25; const n1 = mesh(new T.CapsuleGeometry(.24, H, 6, 14), w, .08, H * .42, 0, nk); n1.rotation.z = -.10; const sc = mesh(new T.TorusGeometry(.27, .085, 10, 22), mag, .02, .30, 0, nk); sc.rotation.set(Math.PI / 2, -.1, 0);
    const h = grp(.18, H + .18, 0, nk); sph(.33, w, 0, 0, 0, h, 18).scale.set(1.08, .95, .9); const mz = sph(.21, w2, .34, -.08, 0, h, 14); mz.scale.set(1.25, .82, .92); sph(.06, k, .59, -.03, 0, h, 8).scale.set(.8, .7, 1.5); const sm = box(.2, .025, .2, k, .48, -.16, 0, h); sm.rotation.z = .12; u.jaw = sm;
    u.eyes = []; for (const q of [-1, 1]) { const ey = grp(.2, .09, q * .235, h); sph(.078, k, 0, 0, 0, ey, 12); sph(.028, basic({ color: 0xffffff }), .055, .035, q * .027, ey, 6); u.eyes.push(ey); const e = grp(-.10, .24, q * .20, h); const e1 = mesh(new T.ConeGeometry(.11, .5, 10), w, 0, .2, 0, e); e1.scale.z = .6; const e2 = mesh(new T.ConeGeometry(.06, .34, 8), pk, .055, .17, 0, e); e2.scale.z = .5; e.rotation.x = q * .22; }
    const c = grp(-.02, .30, 0, h); cyl(.36, .31, .17, toon(0xffffff), 0, .12, 0, c, 22); cyl(.31, .31, .10, navy, 0, 0, 0, c, 22); sph(.08, yel, 0, .26, 0, c, 8); c.rotation.z = -.10; u.cap = c;
    const tl = sph(.2, w, -.86, 1.5, 0, g, 10); tl.scale.set(.9, 1.1, .7); Object.assign(u, { nk, h, body, tl }); g.userData = u; return g; }
  const lAnim = (b, t, o = {}) => { const u = b.userData, w = o.walk || 0; u.nk.rotation.z = .05 * Math.sin(t * 2.2) + (o.lean || 0); u.h.rotation.y = .22 * Math.sin(t * 1.4 + 1) * (o.calm ? .3 : 1) + (o.look || 0); u.h.rotation.z = .05 * Math.sin(t * 3.1) + (o.nod || 0); u.jaw.position.z = .03 * Math.sin(t * 7); u.legs.forEach((l, i) => l.rotation.z = w * .5 * Math.sin(t * 11 + [0, 3.14, 3.14, 0][i])); u.tl.rotation.x = .4 * Math.sin(t * 9); const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); b.position.y = (o.jump ? .22 * hop(t, 7) : 0) + (o.base || 0); };
  // ---- PUDÚ (Chile) de penco.js; mira a +z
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
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.2, 2.7, o.up || 0) + .35 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * .9; }); u.h.rotation.z = .1 * Math.sin(t * 3.6) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.ears.forEach((x, i) => { x.rotation.z = (i ? 1 : -1) * -(.9 - .6 * (o.wow || 0)) + .08 * Math.sin(t * 5 + i); }); g.position.y = (o.jump ? .18 * hop(t, 7) : 0) + (o.base || 0); };
  const bucket = (par) => { const g = grp(0, 0, 0, par); cyl(.28, .22, .42, tur, 0, 0, 0, g, 16); const hd = mesh(new T.TorusGeometry(.26, .025, 6, 16, Math.PI), steel2, 0, .1, 0, g); const wt = cyl(.25, .25, .02, basic({ color: 0x4fd6e8 }), 0, .15, 0, g, 16); g.userData.w = wt; return g; };
  // cartel con palo (dos caras: delante y detrás)
  const sign = (par, tf, tb, w = 1.7, h = 1.0) => { const g = grp(0, 0, 0, par); cyl(.05, .05, 2.2, wood2, 0, 1.1, 0, g, 8); const b = grp(0, 2.25, 0, g); box(w + .1, h + .1, .06, wood, 0, 0, 0, b); plane(w, h, tf, 0, 0, .035, b); const back = plane(w, h, tb || tf, 0, 0, -.035, b); back.rotation.y = Math.PI; g.userData.b = b; return g; };
  const hito = (par, x, z, s = 1) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); box(1.0, .4, 1.0, cream, 0, .2, 0, g); const ob = mesh(new T.CylinderGeometry(.22, .5, 2.4, 4), white, 0, 1.6, 0, g); ob.rotation.y = Math.PI / 4; plane(.5, .3, word(200, 120, 'BO | CL', '#ffffff', '#15202e', 70), 0, 1.2, .3, g); return g; };
  const puffs = [], puff = (par, n = 14, col = 0xffffff) => { const g = grp(0, 0, 0, par); g.userData.s = []; for (let i = 0; i < n; i++) { const m = lam(i % 4 === 0 ? 0xe8e4f0 : col, { transparent: true, opacity: 1 }); const s = mesh(new T.IcosahedronGeometry(1, 1), m, 0, 0, 0, g, false); s.userData.k = i; g.userData.s.push(s); } g.visible = false; puffs.push(g); return g; };
  const puffAnim = (g, u, sz = 1) => { g.visible = u > 0 && u < 1.6; if (!g.visible) return; g.userData.s.forEach((s) => { const k = s.userData.k, a = k * 2.399, r = (.3 + (k % 5) * .2) * sz * eout(u / 1.2), y = (.4 + (k % 4) * .4) * sz * eout(u / 1.0) + u * 1.4 * sz; s.position.set(Math.cos(a) * r, y, Math.sin(a) * r * .8); s.scale.setScalar(Math.max(.01, (.3 + (k % 3) * .16) * sz * (.4 + eout(u / .5)))); s.material.opacity = 1 - cl((u - .6) / 1.0); }); };
  const calT = (y, sub, c = '#7d5fc4') => ctex(512, 560, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 512, 560); x.fillStyle = c; x.fillRect(0, 0, 512, 150); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 90px ${FF}`; x.fillText(sub, 256, 115, 470); x.fillStyle = '#15202e'; x.font = `400 260px ${FF}`; x.fillText(y, 256, 430, 480); x.strokeStyle = '#15202e'; x.lineWidth = 16; x.strokeRect(8, 8, 496, 544); for (const q of [140, 372]) { x.fillStyle = '#8a8f99'; x.fillRect(q - 10, -4, 20, 40); } });

  // ================= A. GANCHO (x=0)
  const A = grp(0, 0, 0, scene); let lA, pA, sgA, stA, bkA, wA; {
    altiplano(A, 1, 6);
    wA = ribbon(A, [[-9, -14], [-5, -8], [-2.5, -4], [.3, -1.2], [.1, 1.2], [1.4, 3.6], [4, 7], [7, 11]], 1.5, .05, 8);
    for (let i = 0; i < 8; i++) { const s = sph(.25 + (i % 3) * .1, stone, -1.6 + (i % 4) * 1.1 + (i > 3 ? .6 : 0), .05, -3.4 + (i > 3 ? 4.5 : 0) + (i % 2) * .5, A, 7); s.scale.y = .5; }
    hito(A, -1.6, -2.2, .8); flagOn(A, 'BO', -3.0, 0, -3.2, .9); flagOn(A, 'CL', 2.2, 0, -3.0, .9);
    lA = llama(A, .95); lA.position.set(-1.45, 0, .7); lA.rotation.y = -Math.PI / 2 + .5;
    sgA = sign(A, word(520, 300, ['¿RÍO?', '¡NO!'], '#fff4dc', '#d52b1e', 120, '#7d5fc4')); sgA.position.set(-.3, 0, -.9); sgA.rotation.y = .1;
    pA = pudu(A, 1.0); pA.position.set(1.7, 0, 1.0); pA.rotation.y = -.5; bkA = bucket(A); bkA.position.set(1.2, .22, 1.5);
    stA = plane(4.2, 1.95, stampT('¡A LA HAYA!', 'CHILE DEMANDA A BOLIVIA', '#7d5fc4'), 0, 0, 0, A, { transparent: true });
    anchor('lA', lA, 0, 2.9, 0); anchor('pA', pA, 0, 2.3, 0); anchor('rioA', A, .2, .3, .2); }

  // ================= B. MAPA (500): Bolivia y Chile en relieve; gota en el Silala; 4.400 m; río hasta Antofagasta
  const B = grp(500, 0, 0, scene), X = (lo) => (lo + 68) * 2.0, Z = (la) => -(la + 22) * 2.0; let bG = {}, dropB, colB, lineB, cityB; {
    const s = mesh(new T.PlaneGeometry(600, 600), lam(0x1d2a6a, { emissive: 0x101a4a, emissiveIntensity: .5 }), 0, -.9, 0, B, false); s.rotation.x = -Math.PI / 2;
    const cs = { Chile: [0xf0564e, 0xa82a3a, .5], Bolivia: [0xffd23a, 0xc99a1a, .5], Peru: [0xc9b8e8, 0x8f7fb0, .3], Argentina: [0xc9b8e8, 0x8f7fb0, .3], Brazil: [0xc9b8e8, 0x8f7fb0, .3], Paraguay: [0xc9b8e8, 0x8f7fb0, .3] };
    for (const [n, rs] of Object.entries(GEOB)) { if (!cs[n]) continue; const g = grp(0, 0, 0, B); bG[n] = g; const [a, b, h] = cs[n]; for (const r of rs) { const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](X(lo), -Z(la))); const ge = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(a), lam(b)], 0, -.6, 0, g, false); } }
    plane(6.4, 1.8, word(640, 180, 'BOLIVIA', null, '#15202e', 150), X(-66.0), .95, Z(-19.8), B, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(4.4, 1.5, word(560, 180, 'CHILE', null, '#ffffff', 150), X(-69.6), .95, Z(-24.6), B, { transparent: true }).rotation.x = -Math.PI / 2;
    dropB = grp(X(-68.0), 0, Z(-21.95), B); { const d = sph(.45, tur, 0, .45, 0, dropB, 18); const tip = mesh(new T.ConeGeometry(.32, .6, 18), tur, 0, .95, 0, dropB); sph(.12, white, -.14, .6, .3, dropB, 8); }
    colB = cyl(.12, .12, 1, lam(0xffffff, { emissive: 0x88ffff, emissiveIntensity: .6 }), X(-68.0), 0, Z(-21.95), B, 10);
    const pts = [[-68.0, -21.95], [-68.25, -22.0], [-68.9, -22.25], [-69.4, -22.5], [-69.9, -23.0], [-70.38, -23.62]].map(([lo, la]) => new T.Vector3(X(lo), .9, Z(la)));
    const tube = new T.TubeGeometry(new T.CatmullRomCurve3(pts), 60, .16, 8, false); lineB = mesh(tube, basic({ color: 0x4fd6e8 }), 0, 0, 0, B, false); lineB.geometry.setDrawRange(0, 0);
    cityB = grp(X(-70.38), 0, Z(-23.62), B); for (let i = 0; i < 6; i++) box(.3, .4 + (i % 3) * .3, .3, toon([0xffffff, 0xfff4dc, 0xffd23a][i % 3]), (i % 3) * .35 - .35, .3, Math.floor(i / 3) * .35, cityB);
    anchor('sil', B, X(-68.0), 1.8, Z(-21.95)); anchor('anto', B, X(-70.38), 1.0, Z(-23.62)); anchor('bol', B, X(-65.5), .6, Z(-19.0)); }

  // ================= C. TREN (1000): locomotora por piezas, canal de piedra desde el manantial, tanque, cartel ANTOFAGASTA
  const C = grp(1000, 0, 0, scene); let loco = [], locoG, canC, towC, towW, steamC, staC; {
    altiplano(C, 2, 6);
    for (let i = 0; i < 16; i++) box(.2, .1, 2.2, wood2, -10 + i * 1.3, .05, 0, C); for (const q of [-.65, .65]) box(26, .1, .1, steel2, 3, .14, q, C);
    locoG = grp(0, 0, 0, C); const L = (o) => { loco.push(o); return o; };
    { const fr = L(grp(0, 0, 0, locoG)); box(4.4, .3, 1.3, blk, 0, .75, 0, fr); box(.2, .3, 1.5, red, 2.25, .75, 0, fr); }
    { const wh = L(grp(0, 0, 0, locoG)); for (const x of [-1.3, -.1, 1.1]) for (const q of [-.72, .72]) { const w = cyl(.5, .5, .16, red, x, .55, q, wh, 22); w.rotation.x = Math.PI / 2; const hb = cyl(.16, .16, .2, gold, x, .55, q * 1.02, wh, 10); hb.rotation.x = Math.PI / 2; } box(2.6, .08, .08, steel, -.1, .55, .82, wh); box(2.6, .08, .08, steel, -.1, .55, -.82, wh); }
    { const bo = L(grp(0, 0, 0, locoG)); const b = cyl(.62, .62, 3.0, toon(0x1f7a6a), .55, 1.5, 0, bo, 24); b.rotation.z = Math.PI / 2; for (const x of [-.4, .55, 1.5]) { const r = cyl(.64, .64, .1, brass, x, 1.5, 0, bo, 24); r.rotation.z = Math.PI / 2; } const sm = cyl(.64, .64, .4, blk, 2.15, 1.5, 0, bo, 24); sm.rotation.z = Math.PI / 2; }
    { const ch = L(grp(0, 0, 0, locoG)); cyl(.2, .3, .9, blk, 1.8, 2.45, 0, ch, 14); cyl(.36, .2, .25, blk, 1.8, 3.0, 0, ch, 14); sph(.3, brass, .5, 2.15, 0, ch, 14); }
    { const cb = L(grp(0, 0, 0, locoG)); box(1.5, 1.7, 1.5, toon(0xb53a3a), -1.5, 1.75, 0, cb); box(1.8, .15, 1.8, blk, -1.5, 2.65, 0, cb); for (const q of [-1, 1]) box(.6, .5, .04, glass, -1.4, 2.0, q * .76, cb); }
    { const fr2 = L(grp(0, 0, 0, locoG)); const cc = mesh(new T.ConeGeometry(.6, .7, 4), red, 2.6, .55, 0, fr2); cc.rotation.set(0, Math.PI / 4, -Math.PI / 2); sph(.18, basic({ color: 0xfff6b0 }), 2.38, 1.9, 0, fr2, 10); plane(1.2, .35, word(400, 120, 'F.C.A.B.', '#1f7a6a', '#ffd23a', 80), .5, 1.5, .64, fr2); }
    locoG.position.set(0, 0, 0);
    // manantial y canal (en el fondo, del lado boliviano) hasta el tanque
    const spr = grp(-7, 0, -9, C); for (let i = 0; i < 5; i++) { const s = sph(.5 + (i % 2) * .2, stone, (i - 2) * .8, .1, (i % 2) * .6, spr, 8); s.scale.y = .5; } ribbon(spr, [[-1.4, .3], [1.4, .3]], .9, .12, 1); flagOn(C, 'BO', -9, 0, -10, .8);
    canC = canal(C, -6, -8.5, 3.2, -2.2, 8);
    towC = grp(3.6, 0, -1.6, C); for (const [x, z] of [[-.6, -.6], [.6, -.6], [-.6, .6], [.6, .6]]) cyl(.08, .08, 2.6, wood2, x, 1.3, z, towC, 8); const tk = cyl(1.0, 1.0, 1.3, wood, 0, 3.2, 0, towC, 20); cyl(1.08, 1.08, .1, blk, 0, 3.0, 0, towC, 20); cyl(1.08, 1.08, .1, blk, 0, 3.5, 0, towC, 20); mesh(new T.ConeGeometry(1.15, .6, 20), roof, 0, 4.15, 0, towC);
    towW = cyl(.95, .95, 1, basic({ color: 0x4fd6e8 }), 0, 2.6, 0, towC, 20); const sp = cyl(.08, .08, 1.4, steel2, -.9, 2.8, .4, towC, 8); sp.rotation.z = -1.0;
    steamC = puff(C, 14); staC = grp(.6, 0, -2.8, C); cyl(.07, .07, 3.9, steel2, -1.6, 1.95, 0, staC, 8); cyl(.07, .07, 3.9, steel2, 1.6, 1.95, 0, staC, 8); staC.visible = false; const sg = plane(4.0, .95, word(860, 200, 'ANTOFAGASTA', '#23306e', '#ffffff', 130, '#ffffff'), 0, 3.75, .05, staC);
    anchor('loco', locoG, .3, 3.2, 0); anchor('can', C, -2, 1.0, -5.5); anchor('tow', towC, 0, 4.6, 0); }

  // ================= D. PERMISO (1500): documento + sello ANULADO 1997; (x+4) llama con megáfono, canal que cruza a Chile, pudú con balde, sirena
  const D = grp(1500, 0, 0, scene); let docD, stD, lD, pD, sirD, sirL, megD; {
    altiplano(D, 3, 5);
    const desk = grp(0, 0, 0, D); box(3.6, .15, 1.8, wood, 0, 1.0, 0, desk); for (const [x, z] of [[-1.6, -.7], [1.6, -.7], [-1.6, .7], [1.6, .7]]) box(.12, 1.0, .12, wood2, x, .5, z, desk);
    docD = plane(2.2, 2.8, ctex(560, 720, (x) => { x.fillStyle = '#fff8e8'; x.fillRect(0, 0, 560, 720); x.strokeStyle = '#7d5fc4'; x.lineWidth = 14; x.strokeRect(14, 14, 532, 692); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 74px ${FF}`; x.fillText('PERMISO', 280, 120); x.fillText('DE AGUAS', 280, 200); x.font = `400 40px ${FF}`; x.fillText('RÍO SILALA', 280, 270); x.fillStyle = '#b8b0c8'; for (let i = 0; i < 9; i++) x.fillRect(70, 320 + i * 38, 420 - (i % 3) * 60, 14); x.fillStyle = '#2bc4c4'; x.beginPath(); x.arc(430, 620, 50, 0, 7); x.fill(); }), 0, 2.4, -.3, D); docD.rotation.x = -.25;
    stD = plane(3.0, 1.4, stampT('ANULADO', 'BOLIVIA · 1997', '#e0303f'), 0, 0, 0, D, { transparent: true });
    hito(D, 4, -2.4, .8); ribbon(D, [[1.2, -6], [3.0, -3.5], [4.0, -1.0], [4.6, 1.4], [6.0, 4]], 1.0, .06, 5);
    lD = llama(D, .9); lD.position.set(2.0, 0, .4); lD.rotation.y = -.25; megD = grp(0, 0, 0, lD.userData.h); const mg = mesh(new T.CylinderGeometry(.1, .38, .75, 16, 1, true), toon(0xff6a1a, { side: T.DoubleSide }), .62, -.05, 0, megD); mg.rotation.z = -Math.PI / 2;
    pD = pudu(D, .95); pD.position.set(6.0, 0, .9); pD.rotation.y = -.6; const bk = bucket(pD); bk.position.set(.35, .75, .5);
    sirD = grp(5.3, 0, -.6, D); cyl(.06, .06, 1.6, steel2, 0, .8, 0, sirD, 8); sirL = sph(.32, lam(0xff2020, { emissive: 0xff0000, emissiveIntensity: .2 }), 0, 1.8, 0, sirD, 14);
    flagOn(D, 'BO', 1.0, 0, -3.4, .8); flagOn(D, 'CL', 6.8, 0, -3.0, .8);
    anchor('doc', D, 0, 3.9, -.3); anchor('lD', lD, 0, 2.9, 0); anchor('pD', pD, 0, 2.3, 0); }

  // ================= E. LA HAYA (2000): palacio + balanza
  const E = grp(2000, 0, 0, scene); let beam, panL, panR, pE, lE, dropsE = [], coinsE = []; {
    ground(E, 0x8fb87a); for (let i = 0; i < 20; i++) { const s = sph(.5 + rnd(i) * .3, toon(0x4f9a52), -14 + i * 1.5, .6, -8 - rnd(i + 3) * 2, E, 10); s.scale.y = .9; }
    const pal = grp(0, 0, -11, E); box(12, 4.2, 3, brick, 0, 2.1, 0, pal); box(12.4, .4, 3.3, cream, 0, 4.3, 0, pal); for (let i = 0; i < 7; i++) { mesh(new T.ConeGeometry(.9, 1.2, 4), roof, -5.1 + i * 1.7, 5.1, 0, pal).rotation.y = Math.PI / 4; for (const y of [1.2, 3.0]) box(.7, 1.0, .1, glass, -5.1 + i * 1.7, y, 1.52, pal); } const tw = grp(4.6, 0, .3, pal); box(1.8, 8, 1.8, brick2, 0, 4, 0, tw); mesh(new T.ConeGeometry(1.4, 2.2, 4), roof, 0, 9.1, 0, tw).rotation.y = Math.PI / 4; cyl(.55, .55, .1, cream, 0, 6.6, .92, tw, 20).rotation.x = Math.PI / 2;
    const bs = grp(0, 0, 0, E); cyl(.6, .9, .4, gold, 0, .2, 0, bs, 20); cyl(.12, .14, 4.2, gold, 0, 2.3, 0, bs, 12); sph(.3, gold, 0, 4.5, 0, bs, 14);
    beam = grp(0, 4.3, 0, bs); box(5.0, .16, .16, gold, 0, 0, 0, beam);
    const pan = (x) => { const pv = grp(x, 0, 0, beam); for (const [a, b] of [[-.5, -.5], [.5, -.5], [0, .55]]) { const c = cyl(.02, .02, 2.2, steel2, a * .9, -1.1, b * .9, pv, 5); c.rotation.set(-b * .4, 0, a * .4); } const pl = grp(0, -2.2, 0, pv); cyl(1.2, 1.0, .14, gold, 0, 0, 0, pl, 24); return { pv, pl }; };
    panL = pan(-2.4); panR = pan(2.4);
    pE = pudu(panL.pl, 1.0); pE.position.y = .07; const s1 = sign(pE, word(520, 300, ['RÍO', 'COMPARTIDO'], '#fff4dc', '#0039a6', 100, '#2bc4c4')); s1.scale.setScalar(.75); s1.position.set(-.8, -.2, .2);
    lE = llama(panR.pl, .72); lE.position.set(0, .07, 0); lE.rotation.y = -Math.PI / 2 - .4; const s2 = sign(panR.pl, word(520, 300, ['AGUA', 'ARTIFICIAL $'], '#fff4dc', '#d52b1e', 100, '#ffc81e')); s2.scale.setScalar(.68); s2.position.set(.9, 0, .3);
    for (let i = 0; i < 8; i++) { const d = grp(0, 0, 0, E); sph(.18, tur, 0, 0, 0, d, 12); mesh(new T.ConeGeometry(.13, .26, 12), tur, 0, .2, 0, d); d.userData.k = i; dropsE.push(d); }
    for (let i = 0; i < 9; i++) { const c = cyl(.28, .28, .07, gold, 0, 0, 0, E, 18); c.rotation.x = Math.PI / 2; plane(.36, .36, word(120, 120, '$', null, '#8a5a0a', 100), 0, .04, 0, c).rotation.x = -Math.PI / 2; c.userData.k = i; coinsE.push(c); }
    flagOn(E, 'CL', -5.8, 0, -2.5, .9); flagOn(E, 'BO', 5.0, 0, -2.5, .9);
    anchor('pE', pE, 0, 2.2, 0); anchor('lE', lE, 0, 3.0, 0); anchor('pal', pal, 0, 6, 0); }

  // ================= F. GIRO (2500): llama da vuelta el cartel; estrado con juez; calendario 2022; sello CHILE NO PAGA; planta rodadora
  const F = grp(2500, 0, 0, scene); let lF, sgF, judF, papF, calF, stF, tumF; {
    ground(F, 0xe8c9a8); const wall = box(16, 7, .3, toon(0x9a6fb8), 0, 3.5, -4, F); for (let i = 0; i < 5; i++) box(.4, 7, .5, toon(0x7a52a0), -6 + i * 3, 3.5, -3.8, F);
    const bench = grp(1.8, 0, -1.8, F); box(4.6, 1.8, 1.2, wood, 0, .9, 0, bench); box(4.8, .15, 1.4, wood2, 0, 1.85, 0, bench);
    judF = grp(1.8, 1.2, -2.6, F); { const rb = mesh(new T.CapsuleGeometry(.5, .8, 8, 16), blk, 0, .9, 0, judF); const jab = box(.3, .35, .05, white, 0, 1.35, .47, judF); const hd = sph(.4, toon(0xf0c8a0), 0, 1.95, 0, judF, 18); hd.scale.set(1, 1.05, 1); for (const q of [-1, 1]) { sph(.07, ink, q * .14, 2.0, .36, judF, 8); } box(.2, .04, .05, ink, 0, 1.8, .39, judF); judF.userData.ar = [-1, 1].map((q) => { const a = grp(q * .5, 1.4, 0, judF); mesh(new T.CapsuleGeometry(.13, .6, 4, 10), blk, 0, -.35, 0, a); return a; }); }
    papF = plane(1.0, 1.3, ctex(300, 390, (x) => { x.fillStyle = '#fff8e8'; x.fillRect(0, 0, 300, 390); x.strokeStyle = '#15202e'; x.lineWidth = 10; x.strokeRect(5, 5, 290, 380); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('FALLO', 150, 80); x.font = `400 120px ${FF}`; x.fillText('…', 150, 250); }), 0, 0, 0, F);
    const gv = grp(.4, 1.95, -1.3, F); const gh = cyl(.16, .16, .55, wood2, 0, 0, 0, gv, 12); gh.rotation.z = Math.PI / 2; cyl(.04, .04, .7, wood2, 0, -.3, 0, gv, 8); F.userData.gv = gv;
    lF = llama(F, .9); lF.position.set(-2.6, 0, .8); lF.rotation.y = -Math.PI / 2 + .6;
    sgF = sign(F, word(520, 300, ['¿RÍO?', '¡NO!'], '#fff4dc', '#d52b1e', 120, '#7d5fc4'), word(520, 300, ['SÍ, ES', 'UN RÍO'], '#e9fbf6', '#1f8f94', 120, '#2bc4c4')); sgF.position.set(-1.1, 0, .1); sgF.rotation.y = .2;
    calF = grp(0, 0, 0, F); plane(2.0, 2.2, calT('2022', 'LA CORTE'), 0, 0, 0, calF);
    stF = plane(3.4, 1.6, stampT('CHILE', 'NO PAGA', '#1f8f94'), 0, 0, 0, F, { transparent: true });
    tumF = grp(0, 0, 0, F); for (let i = 0; i < 9; i++) { const tr = mesh(new T.TorusGeometry(.55, .035, 5, 18), toon(0xa07a3a), 0, 0, 0, tumF, false); tr.rotation.set(i * .7, i * 1.3, i * .4); }
    anchor('lF', lF, 0, 2.9, 0); anchor('jud', judF, 0, 2.6, 0); }

  // ================= G. CIERRE (3000): río entre los dos, llama y pudú, ? gigante
  const G = grp(3000, 0, 0, scene); let lG, pG, qG; {
    altiplano(G, 4, 6); ribbon(G, [[-6, -14], [-2, -7], [0, -2], [.2, 2], [1.5, 6], [4, 11]], 1.4, .05, 8);
    hito(G, -1.6, -3.0, .8); flagOn(G, 'BO', -3.4, 0, -3.6, .9); flagOn(G, 'CL', 2.6, 0, -3.4, .9);
    lG = llama(G, .95); lG.position.set(-1.5, 0, .7); lG.rotation.y = -Math.PI / 2 + .45;
    pG = pudu(G, 1.0); pG.position.set(1.9, 0, .9); pG.rotation.y = -.45;
    qG = plane(2.4, 2.4, qT, .1, 4.2, -.5, G, { transparent: true });
    anchor('lG', lG, 0, 2.9, 0); anchor('pG', pG, 0, 2.3, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const fall = (o, t0, t, x, y, z, s0, s1, h = 6) => { const u = t - t0; o.visible = u > 0; if (!o.visible) return; const su = cl(u / .22); o.position.set(x, mix(y + h, y, su * su) + .15 * land(u - .22), z); o.scale.setScalar(Math.max(.01, mix(s0, s1, su))); o.lookAt(cam.position); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t)); flowW(t);
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      const no = t - P.norio, ha = t - P.haya;
      lAnim(lA, t, { look: no > 0 ? .5 : .1, nod: no > 0 ? .12 * Math.sin(t * 14) * (no < 1 ? 1 : 0) : 0, wow: ha > 0 ? 1 : 0, jump: no > 0 && no < 1.0 ? 1 : 0 });
      sgA.userData.b.rotation.z = .08 * Math.sin(t * 6) + (no > 0 && no < .8 ? .2 * Math.sin(no * 30) * (1 - no) : 0); sgA.userData.b.scale.setScalar(1 + .15 * land(no));
      pAnim(pA, t, { hold: .6, wow: t > P.chi0 ? 1 : 0, look: t > P.chi0 ? -.5 : 0, jump: t > P.chi0 && t < P.haya ? 1 : 0 });
      bkA.userData.w.position.y = .15 + .02 * Math.sin(t * 6);
      fall(stA, P.haya - .05, t, 0, 2.35, 4.2, .7, .38, 5);
    }
    if (B.visible) {
      const rise = (n, a, h) => { const g = bG[n]; if (!g) return; const u = t - a; g.position.y = u < 0 ? -.2 : h * land(u) + mix(-.2, .3, cl(u / .3)); };
      rise('Bolivia', P.nace - .1, .8); rise('Chile', P.baja - .2, .6);
      const du = t - P.sil; dropB.visible = du > 0; dropB.position.y = du > 0 ? mix(6, .2, cl(du / .25) ** 2) + .4 * land(du - .25) + .08 * Math.sin(t * 4) : 0; dropB.rotation.y = t * 1.5;
      const mu = t - P.m44; colB.visible = mu > 0; const hgt = 4.4 * ease(cl(mu / .7)); colB.scale.y = Math.max(.01, hgt); colB.position.y = hgt / 2 - .2; if (mu > 0) dropB.position.y = hgt + .1 + .08 * Math.sin(t * 4);
      const lu = ease(pr(t, P.baja - .1, P.ata + .3)); lineB.geometry.setDrawRange(0, Math.floor(lu * 60) * 8 * 6); cityB.scale.setScalar(Math.max(.01, damp(t - P.ata, 10, 5)));
    }
    if (C.visible) {
      const tu = t - P.tren; loco.forEach((o, i) => { const u = tu + .25 - i * .17, f = cl(u / .3); o.visible = u > 0; o.position.y = mix(4, 0, f * f) + .25 * land(u - .3); });
      locoG.position.x = mix(0, 1.6, ease(pr(t, P.agua2 + .2, P.anto + .8)));
      canC.segs.forEach((s, i) => { const u = t - P.cana - i * .1; s.visible = u > 0; s.scale.setScalar(Math.max(.01, damp(u, 12, 5))); }); canC.w.visible = t > P.cana + .9;
      const wu = ease(pr(t, P.cana + .9, P.agua2 + .3)); towW.scale.y = Math.max(.01, wu * 1.2); towW.position.y = 2.6 + wu * .6;
      puffAnim(steamC, ((t - P.agua2) % 1.4 + 1.4) % 1.4, 1.0); steamC.position.set(locoG.position.x + 1.8, 3.1, 0); steamC.visible = steamC.visible && t > P.agua2;
      const su = t - P.anto; staC.visible = false; staC.position.y = su > 0 ? mix(5, 0, cl(su / .25) ** 2) + .2 * land(su - .25) : 0;
    }
    if (D.visible) {
      fall(stD, P.anu - .05, t, 0, 2.5, .6, 1.4, .62, 5); docD.position.y = 2.4 + .12 * land(t - P.anu + .05);
      lAnim(lD, t, { look: -.4, nod: t > P.evo ? .15 * Math.sin(t * 12) : 0, jump: t > P.rob && t < P.rob + 1.2 ? 1 : 0, lean: t > P.evo ? .1 : 0 }); megD.visible = t > P.n16; megD.scale.setScalar(Math.max(.01, damp(t - P.n16, 10, 5)));
      pAnim(pD, t, { hold: .6, wow: t > P.rob ? 1 : 0, look: t > P.rob ? .5 : 0 });
      const on = t > P.rob - .3; sirL.material.emissiveIntensity = on ? (Math.sin(t * 18) > 0 ? 1.4 : .1) : .1; sirD.scale.setScalar(Math.max(.01, damp(t - P.n16 - .3, 10, 5)));
    }
    if (E.visible) {
      const tilt = t < P.comp ? 0 : t < P.bol ? -.14 : t < P.pag ? .14 : 0; const prevT = t < P.bol ? 0 : t < P.pag ? -.14 : .14, tu = t < P.comp ? 9 : t < P.bol ? t - P.comp : t < P.pag ? t - P.bol : t - P.pag;
      const ang = mix(prevT, tilt, ease(cl(tu / .5))) + .03 * Math.sin(t * 2) ; beam.rotation.z = -ang; panL.pv.rotation.z = ang; panR.pv.rotation.z = ang;
      pAnim(pE, t, { cheer: t > P.comp && t < P.bol ? 1 : 0, up: t > P.comp && t < P.bol ? .5 : 0 }); lAnim(lE, t, { jump: t > P.cans && t < P.pag + 1 ? 1 : 0, look: .3 });
      dropsE.forEach((d) => { const k = d.userData.k, u = t - P.art - k * .08; d.visible = u > 0 && u < 2; const f = cl(u / .5); d.position.set(2.4 + (k % 4 - 1.5) * .35, mix(7, 2.6 + (k >> 2) * .35, f * f) + .1 * land(u - .5), .6); });
      coinsE.forEach((c) => { const k = c.userData.k, u = t - P.pag - k * .07; c.visible = u > 0; const f = cl(u / .4); c.position.set(mix(2.4, -1 + (k % 5) * .5, f), 2.8 + 3 * Math.sin(Math.PI * f) * (1 - f) + mix(0, .3 + (k > 4 ? .3 : 0), f), 1.5); c.rotation.y = u * 8; });
    }
    if (F.visible) {
      lAnim(lF, t, { look: .3, nod: t > P.ace && t < P.ace + .6 ? .2 : 0, jump: t > P.rio5 && t < P.rio5 + .8 ? 1 : 0 });
      const fu = ease(pr(t, P.ace, P.ace + .45)); sgF.userData.b.rotation.y = Math.PI * fu; sgF.userData.b.position.y = 2.25 + .5 * Math.sin(Math.PI * fu);
      const cu = t - P.n22; calF.visible = cu > 0 && t < P.nopag; calF.position.set(-.4, mix(8, 3.4, cl(cu / .25) ** 2) + .15 * land(cu - .25), .6); calF.rotation.z = .06 * Math.sin(t * 2);
      fall(stF, P.nopag - .05, t, .2, 3.2, 1.6, 1.4, .7, 5);
      const ju = t - P.juez, sh = t > P.nada ? Math.min(1, (t - P.nada) / .25) : 0; judF.userData.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * mix(.15, 2.0, sh); a.rotation.x = -mix(0, .6, sh); }); judF.position.y = 1.2 + .1 * land(ju); judF.children[2].rotation.z = .12 * Math.sin(t * 3);
      const gv = F.userData.gv; gv.rotation.z = ju > 0 && ju < .6 ? -1.2 * Math.abs(Math.sin(ju * 10)) : 0;
      papF.visible = t > P.juez + .2; papF.position.set(1.8 + .9, 2.9 + .1 * Math.sin(t * 3), -1.6); papF.scale.setScalar(Math.max(.01, damp(t - P.juez - .2, 10, 5)));
      const tw = t - P.nada - .1; tumF.visible = tw > 0; tumF.position.set(mix(-6, 7, cl(tw / 2.2)), .55 + .3 * Math.abs(Math.sin(tw * 5)), 1.6); tumF.rotation.z = -tw * 6;
    }
    if (G.visible) {
      lAnim(lG, t, { look: .4, jump: t > P.leo ? 1 : 0 }); pAnim(pG, t, { cheer: t > P.seg ? 1 : 0, up: t > P.seg ? .6 : 0, wow: t > P.rcan && t < P.rcan + 2 ? 1 : 0 });
      const qu = t - P.rcan - .1; qG.visible = qu > 0 && t < P.seg - .2; qG.scale.setScalar(Math.max(.01, damp(qu, 10, 4))); qG.position.y = 4.2 + .25 * Math.sin(t * 3); qG.lookAt(cam.position);
    }
  } };
}
