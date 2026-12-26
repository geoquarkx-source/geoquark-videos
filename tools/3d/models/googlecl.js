// Google y el agua de Santiago (reel 26/12/2026), PARTE 1 de "La sed de la IA". Siete decorados (x = 0/500/.../3000), se elige por la x de la mira de la cámara.
//  GANCHO (0): corte del suelo con ACUÍFERO azul, centro de datos arriba con una pajita gigante que chupa agua, Santiago + cordillera atrás, pudú (CL) con vaso vacío
//  PISCINAS (500): 6 piscinas olímpicas (lo que serían 169 l/s en un día) que aparecen y se vacían por un caño hacia el centro de datos; suelo que se agrieta, sol
//  TRIBUNAL (1000): estrado con 3 jueces de juguete, martillo, maqueta con sello FRENADO; nube + termómetro sobre un bloque de acuífero con "?"
//  AIRE (1500): válvula de agua que se cierra con X y 63 enfriadores por aire (InstancedMesh) que aparecen en ola, con ventiladores y viento
//  DIÉSEL (2000): pila de tambores de diésel (~700 t), regla con marca de umbral 80 t que sube a 1.000 t, pudús con carteles ¿EL MISMO?, sello SIN EVALUACIÓN
//  QUILICURA (2500): humedal con juncos y aves, centro de datos, dos pozos: uno con caudalímetro que gira y otro con "?"; sello DENUNCIA 17/12; pudú con lupa
//  RED (3000): torre AGUA DE LA RED con caño al centro de datos, lupa gigante ESTADO que revisa los pozos, balanza PROGRESO vs. RIESGO
// Reusables nuevos: aquifer() corte de suelo con napa, chillers() enfriadores instanciados, drums() pila de tambores instanciada, well() pozo con caudalímetro, lens() lupa, judge(), scale2().
//  CAMBIO (2000): teros con carteles NO ES SEQUÍA ES SAQUEO; válvula que se cierra con X, ventiladores con viento, circuito cerrado
//  16 VECES (2500): un tanque de Google contra 16 tanques que suben junto a una planta de celulosa con chimenea
// Reusables nuevos: tero()/tAnim() (Uruguay), dcBuild() centro de datos, pool() piscina olímpica, tank() tanque, faucet() canilla, flowAlong() agua por un caño.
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
    CL: ctex(270, 180, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); star(x, 45, 45, 26, '#ffffff'); }),
    AR: ctex(270, 180, (x) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 15, 0, 7); x.fill(); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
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

  // ================= A. GANCHO (x=0)
  const A = grp(0, 0, 0, scene); let aqA, dcA, fA, pA, glA, heatA = []; {
    { const g = mesh(new T.PlaneGeometry(260, 130), lam(0x8fc46a), 0, 0, -1.6 - 65, A, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; const f2 = mesh(new T.PlaneGeometry(260, 60), lam(0x3a2a22), 0, -4.4, 28, A, false); f2.rotation.x = -Math.PI / 2; }
    andes(A, -22); city(A, -12, 14);
    aqA = aquifer(A, 14, 4.4, 3.2); aqA.position.set(0, 0, 0);
    dcA = dcBuild(A, { w: 4.8, fans: 3, name: 'GOOGLE' }); dcA.position.set(.6, 0, -.6); dcA.scale.setScalar(.72);
    fA = pipe(A, [[2.6, -3.3, 1.7], [2.6, -.5, 1.75], [2.6, 1.0, 1.75], [2.4, 1.9, 1.1], [2.0, 2.1, .3]], .26, toon(0xd9824a)); fA.sp = .55;
    pA = pudu(A, .95); pA.position.set(-1.9, 0, 1.1); pA.rotation.y = .35; glA = grp(.3, 1.05, .45, pA.userData.ar[1]); glA.position.set(0, -.5, .2); mesh(new T.CylinderGeometry(.16, .13, .4, 14, 1, true), toon(0xd8f2ff, { side: T.DoubleSide, transparent: true, opacity: .6 }), 0, 0, 0, glA);
    flagOn(A, 'CL', -3.4, 0, -1.2, .8);
    for (let i = 0; i < 14; i++) { const h = mesh(new T.TorusGeometry(.4, .07, 6, 14, Math.PI), basic({ color: i % 2 ? 0xff5a3a : 0xffa23a, transparent: true, opacity: .9 }), 0, 0, 0, A, false); h.userData.k = i; heatA.push(h); }
    anchor('pA', pA, 0, 2.2, 0); anchor('aqA', A, -.8, -2.9, 1.6); anchor('dcA', dcA, 0, 3.6, 0); anchor('pipeA', A, 2.6, -1.5, 1.75); anchor('cityA', A, -2, 3.5, -12); }

  // ================= B. PISCINAS (500): 6 piscinas que se vacían hacia el centro de datos
  const B = grp(500, 0, 0, scene); let poolsB = [], fB, dcB, sunB; {
    dryGround(B); andes(B, -26);
    dcB = dcBuild(B, { w: 5, fans: 3, name: 'GOOGLE' }); dcB.position.set(0, 0, -8.5);
    for (let i = 0; i < 6; i++) { const pl = pool(B); pl.position.set(-2.4 + (i % 2) * 4.8 - 0, 0, -1.0 + Math.floor(i / 2) * 2.0 - 2.0); pl.scale.setScalar(.42); pl.userData.k = i; poolsB.push(pl); }
    for (const pl of poolsB) { pl.position.x = (pl.userData.k % 2 ? 1.3 : -1.3); }
    fB = pipe(B, [[0, .3, 1.6], [0, .3, -2.5], [0, .3, -5.5], [0, 1.3, -6.0]], .26, toon(0xd9824a)); fB.sp = .6;
    sunB = sph(2.2, basic({ color: 0xffd24a }), 7, 11, -24, B, 20);
    anchor('poolB', B, 0, 1.0, -1.0); anchor('dcB', dcB, 0, 4.0, 0); }

  // ================= C. TRIBUNAL (1000)
  const C = grp(1000, 0, 0, scene); let judges = [], gvC, mqC, stC, cloudC, thC, qC, aqC; {
    const fl = mesh(new T.PlaneGeometry(80, 80), lam(0x4a3f6a), 0, 0, 0, C, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    box(30, 14, .4, toon(0x3a3560), 0, 7, -7, C); for (let i = 0; i < 5; i++) cyl(.35, .35, 10, toon(0xcfc6de), -6 + i * 3, 5, -6.5, C, 14);
    box(6.4, 1.6, 1.4, wood, 0, .8, -3.2, C); box(6.8, .14, 1.6, wood2, 0, 1.65, -3.2, C);
    for (let i = 0; i < 3; i++) { const j = judge(C, .95); j.position.set(-2 + i * 2, 1.0, -4.0); judges.push(j); }
    gvC = gavel(C, .4); gvC.position.set(1.2, 1.8, -2.7);
    mqC = dcBuild(C, { w: 3.2, fans: 2, name: 'GOOGLE' }); mqC.position.set(-.3, 1.72, -2.75); mqC.scale.setScalar(.26);
    stC = plane(2.0, .95, stampT('FRENADO', '2024'), -.3, 2.75, -2.2, C, { transparent: true });
    aqC = aquifer(C, 3.2, 2.0, 1.6); aqC.position.set(-7.0, 2.0, -1.2);
    cloudC = grp(-7.0, 5.0, -1.2, C); for (let i = 0; i < 5; i++) sph(.55 + (i % 2) * .2, toon(0x9aa3b8), -1 + i * .5, (i % 2) * .25, 0, cloudC, 12);
    thC = grp(-5.0, 2.3, -.8, C); cyl(.12, .12, 2.2, white, 0, 1.1, 0, thC, 12); sph(.26, red, 0, 0, 0, thC, 14); const mer = cyl(.07, .07, 1, red, 0, .6, .03, thC, 8); thC.userData.m = mer;
    qC = plane(1.4, 1.4, qT, -7.0, 3.3, .2, C, { transparent: true });
    anchor('jC', judges[1], 0, 2.6, 0); anchor('stC', C, -.3, 2.75, -2.2); anchor('aqC', C, -7.0, .9, .4); }

  // ================= D. AIRE (1500): válvula que se cierra + 63 enfriadores
  const D = grp(1500, 0, 0, scene); let dcD, fD, vD, xD, chB, chF, windD = []; const NCH = 63; {
    grass(D); andes(D, -26); const pad = box(9.5, .1, 6.5, concrete2, 0, .05, 1.0, D);
    dcD = dcBuild(D, { w: 6, fans: 0, name: 'GOOGLE' }); dcD.position.set(0, 0, -4.6);
    fD = pipe(D, [[-8, .5, -2.0], [-5, .5, -2.0], [-3.2, .5, -2.2], [-2.8, 1.2, -2.3]], .28, toon(0xd9824a)); fD.sp = .6;
    vD = grp(-4.6, .95, -2.0, D); cyl(.42, .42, .12, red, 0, 0, 0, vD, 20).rotation.x = Math.PI / 2; for (let k = 0; k < 4; k++) { const sp = box(.8, .08, .08, red, 0, 0, 0, vD); sp.rotation.z = k * Math.PI / 4; }
    xD = grp(-4.6, 1.8, -1.6, D); for (const q of [-1, 1]) { const b = box(1.6, .25, .15, red, 0, 0, 0, xD); b.rotation.z = q * .78; }
    chB = new T.InstancedMesh(new T.BoxGeometry(.9, .7, .6), toon(0xe8eef4), NCH); chF = new T.InstancedMesh(new T.CylinderGeometry(.24, .24, .06, 4), dark, NCH); [chB, chF].forEach((m) => { m.castShadow = true; D.add(m); });
    for (let i = 0; i < 14; i++) { const w = mesh(new T.TorusGeometry(.5 + (i % 3) * .2, .04, 4, 20, Math.PI * .8), basic({ color: 0xffffff, transparent: true, opacity: .9 }), 0, 0, 0, D, false); w.userData.k = i; windD.push(w); }
    anchor('vD', vD, 0, .9, 0); anchor('chD', D, 0, 1.2, 1.2); anchor('dcD', dcD, 0, 3.6, 0); }
  const chPos = []; for (let i = 0; i < NCH; i++) { const r = Math.floor(i / 9), c = i % 9; chPos.push([-4.0 + c * 1.0, .1, -1.6 + r * .8]); }

  // ================= E. DIÉSEL (2000): tambores, regla de umbral, pudús con carteles, sello
  const E = grp(2000, 0, 0, scene); let drB, drC, mark, mkLbl, pE = [], stE, dcE; const ND = 70; {
    grass(E); andes(E, -26); dcE = dcBuild(E, { w: 5, fans: 2, name: 'GOOGLE' }); dcE.position.set(1.5, 0, -7.5);
    drB = new T.InstancedMesh(new T.CylinderGeometry(.28, .28, .62, 14), diesel, ND); drC = new T.InstancedMesh(new T.TorusGeometry(.28, .03, 4, 14), toon(0x8a5a1a), ND * 2); [drB, drC].forEach((m) => { m.castShadow = true; E.add(m); });
    const pole = grp(-2.6, 0, -1.0, E); box(.3, 5.4, .3, white, 0, 2.7, 0, pole); for (let i = 0; i <= 10; i++) box(.55, .05, .32, ink, .12, i * .5, 0, pole);
    plane(1.4, .55, word(420, 160, '1.000 T', null, '#d8343f', 120), -1.0, 5.0, .2, pole, { transparent: true }); plane(1.2, .5, word(380, 160, '80 T', null, '#15202e', 120), -1.0, .4, .2, pole, { transparent: true });
    mark = grp(0, .4, 0, pole); box(1.4, .14, .5, red, .4, 0, 0, mark); mesh(new T.ConeGeometry(.22, .4, 4), red, 1.25, 0, 0, mark).rotation.z = -Math.PI / 2;
    const sT = ctex(520, 330, (x) => { x.fillStyle = '#fff6e0'; x.fillRect(0, 0, 520, 330); x.strokeStyle = '#15202e'; x.lineWidth = 14; x.strokeRect(7, 7, 506, 316); x.fillStyle = '#d8343f'; x.textAlign = 'center'; x.font = `400 120px ${FF}`; x.fillText('¿EL MISMO?', 260, 210, 480); });
    for (let i = 0; i < 2; i++) { const p2 = pudu(E, .85); p2.position.set(2.2 + i * 1.6, 0, 1.6 - i * .5); p2.rotation.y = -.3 - i * .2; const sg = grp(0, 1.9, .5, p2); cyl(.04, .04, 1.4, wood2, 0, .5, 0, sg, 6); plane(1.4, .9, sT, 0, 1.4, .03, sg); p2.userData.sg = sg; pE.push(p2); }
    stE = plane(3.6, 1.7, stampT('SIN', 'EVALUACIÓN AMBIENTAL'), 0, 3.6, 2.2, E, { transparent: true });
    anchor('drE', E, .3, 2.0, -1.0); anchor('mark', mark, 1.4, 0, 0); anchor('pE', pE[0], 0, 3.0, 0); }
  const drPos = []; { let i = 0; for (let lvl = 0; lvl < 6 && i < ND; lvl++) { const n = 5 - Math.floor(lvl / 2); for (let a = 0; a < n && i < ND; a++) for (let b = 0; b < n && i < ND; b++) { drPos.push([-.9 + a * .6 + (lvl % 2) * .3 + .5 + (5 - n) * .3, .31 + lvl * .62, -2.2 + b * .6 + (5 - n) * .3]); i++; } } while (drPos.length < ND) drPos.push(drPos[drPos.length - 1]); }

  // ================= F. QUILICURA (2500): humedal, centro de datos, dos pozos, pudú con lupa
  const F = grp(2500, 0, 0, scene); let w1, w2, qF, stF, pF, lF, birds = [], dcF, fF; {
    grass(F); andes(F, -28); const pond = mesh(new T.CircleGeometry(5, 32), lam(0x3aa6d8), -4.5, .03, -3.5, F, false); pond.rotation.x = -Math.PI / 2; pond.scale.set(1.3, 1, 1);
    for (let i = 0; i < 40; i++) { const a = i * .41, r = 4.6 + (i % 3) * .5; const rd = cyl(.04, .05, 1 + (i % 4) * .3, reed, -4.5 + Math.cos(a) * r * 1.3, .5, -3.5 + Math.sin(a) * r, F, 5); rd.rotation.z = .1 * Math.sin(i); }
    for (let i = 0; i < 3; i++) { const b = grp(-5.5 + i * 1.6, .1, -3 + (i % 2), F); const bd = sph(.35, white, 0, .25, 0, b, 12); bd.scale.set(1.3, .7, .8); const nk = cyl(.07, .07, .6, ink, .35, .6, 0, b, 6); nk.rotation.z = -.3; sph(.13, ink, .45, .92, 0, b, 8); mesh(new T.ConeGeometry(.05, .18, 6), red, .6, .92, 0, b).rotation.z = -Math.PI / 2; birds.push(b); }
    dcF = dcBuild(F, { w: 5, fans: 2, name: 'GOOGLE' }); dcF.position.set(2.2, 0, -7.5);
    w1 = well(F, true); w1.position.set(.4, 0, -1.4); w2 = well(F, false); w2.position.set(2.8, 0, -.6);
    fF = pipe(F, [[1.3, 1.6, -1.4], [2.0, 1.0, -3.5], [2.0, 1.0, -5.0], [2.0, 1.5, -5.4]], .14, toon(0xd9824a)); fF.sp = .7;
    qF = plane(1.3, 1.3, qT, 3.7, 2.4, -.5, F, { transparent: true });
    stF = plane(3.4, 1.6, stampT('DENUNCIA', '17/12/2026'), -.2, 3.0, 1.6, F, { transparent: true });
    pF = pudu(F, .9); pF.position.set(-1.3, 0, 1.6); pF.rotation.y = .5; lF = lens(pF.userData.ar[1], .35); lF.position.set(0, -.75, .3);
    flagOn(F, 'CL', -2.6, 0, -.4, .7);
    anchor('w1', w1, .9, 2.2, 0); anchor('w2', w2, 0, 2.4, 0); anchor('pondF', F, -4.5, .6, -3.5); anchor('pF', pF, 0, 2.2, 0); anchor('dcF', dcF, 0, 3.8, 0); }

  // ================= G. RED (3000): torre de la red, lupa del Estado, balanza
  const G = grp(3000, 0, 0, scene); let twG, fG, lG, scG, pG, qG, dcG, wG; {
    grass(G); andes(G, -28); dcG = dcBuild(G, { w: 5, fans: 2, name: 'GOOGLE' }); dcG.position.set(1.8, 0, -6.5);
    twG = tower(G, 'RED', .85); twG.position.set(-3.6, 0, -6.0);
    fG = pipe(G, [[-3.6, 3.0, -6.0], [-2.4, .6, -4.4], [-.6, .45, -4.0], [-.4, 1.2, -4.6]], .26, cel); fG.sp = .45;
    wG = well(G, false); wG.position.set(2.4, 0, -2.6);
    lG = lens(G, 1.0); lG.position.set(1.0, 3.2, -1.6);
    scG = scale2(G, .75); scG.position.set(0, 0, 1.2);
    { const [l, r] = scG.userData.pans; const sv = grp(0, .1, 0, l); for (let k = 0; k < 3; k++) { box(.9, .32, .6, dark, 0, .2 + k * .34, 0, sv); for (let q = 0; q < 3; q++) box(.08, .06, .04, ledG, -.25 + q * .25, .2 + k * .34, .31, sv); } const dr = grp(0, .5, 0, r); sph(.55, water, 0, 0, 0, dr, 18); mesh(new T.ConeGeometry(.45, .8, 18), water, 0, .5, 0, dr); }
    pG = pudu(G, .9); pG.position.set(-2.8, 0, 2.0); pG.rotation.y = .5;
    qG = plane(1.3, 1.3, qT, -2.8, 3.0, 2.2, G, { transparent: true });
    anchor('twG', twG, 0, 6.0, 0); anchor('lG', lG, 0, 1.4, 0); anchor('panL', scG.userData.pans[0], 0, .3, 0); anchor('panR', scG.userData.pans[1], 0, .3, 0); anchor('pG', pG, 0, 2.2, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    leds.forEach((l) => { const k = l.userData.k; l.material = Math.sin(t * (5 + k % 7) + k * 1.7) > -.3 ? (k % 4 ? ledG : ledB) : ledO; });
    fans.forEach((f, i) => { f.rotation.y = t * (9 + i % 3); });
    if (A.visible) {
      flowAnim(fA, t, 1); const dr = pr(t, .2, P.S1); aqA.userData.lv.scale.y = mix(1, .35, dr); aqA.userData.lv.position.y = -aqA.userData.h * .66 - aqA.userData.h * .27 * (1 - aqA.userData.lv.scale.y) / 2;
      pAnim(pA, t, { up: .35, hold: .6, wow: t > P.hot ? 1 : .3, look: t > P.hot ? .5 : .1, tilt: t > P.hot ? .2 : 0 });
      heatA.forEach((h) => { const k = h.userData.k, u = ((t * .6 + k / 14) % 1); h.visible = t > P.hot; h.position.set(-1.2 + (k % 5) * .7 + .6, 2.8 + u * 2.2, -.2); h.material.opacity = .9 * (1 - u); });
    }
    if (B.visible) {
      flowAnim(fB, t, 1);
      poolsB.forEach((pl) => { const k = pl.userData.k, u = t - P.pools - k * .16, drn = pr(t, P.drain + k * .2, P.drain + .8 + k * .2); pl.visible = u > 0; pl.scale.setScalar(.42 * Math.max(.01, damp(u, 11, 5))); pl.userData.w.scale.set(Math.max(.01, 1 - drn), Math.max(.01, 1 - drn), 1); });
      sunB.scale.setScalar(1 + .06 * Math.sin(t * 4));
    }
    if (C.visible) {
      const gu = t - P.slam; gvC.rotation.z = gu < 0 ? .9 + .05 * Math.sin(t * 3) : (gu < .15 ? mix(.9, -.3, gu / .15) : mix(-.3, .4, cl((gu - .15) / .5)));
      judges.forEach((j, i) => { j.userData.h.rotation.z = .06 * Math.sin(t * 2.4 + i); j.userData.h.rotation.x = gu > 0 && gu < .4 ? .2 : 0; });
      stC.visible = gu > .05; stC.scale.setScalar(Math.max(.01, mix(2.2, 1, eout((gu - .05) / .2)))); stC.material.opacity = cl((gu - .05) / .1);
      const cu = t - P.clim; cloudC.position.x = -7 + .4 * Math.sin(t * 1.2); thC.userData.m.scale.y = mix(.3, 1.8, pr(t, P.clim, P.clim + 1.4)); thC.userData.m.position.y = .2 + thC.userData.m.scale.y / 2;
      qC.visible = t > P.qm; qC.scale.setScalar(Math.max(.01, damp(t - P.qm, 10, 4))); qC.position.y = 3.3 + .12 * Math.sin(t * 3); qC.lookAt(cam.position);
    }
    if (D.visible) {
      const cu = t - P.close; vD.rotation.z = mix(0, Math.PI * 1.5, ease(cl(cu / .6))); flowAnim(fD, t, cu > .5 ? 0 : 1); xD.visible = cu > .5; xD.scale.setScalar(Math.max(.01, damp(cu - .5, 11, 5))); xD.lookAt(cam.position);
      for (let i = 0; i < NCH; i++) { const [x, y, z] = chPos[i], u = t - P.ch63 - (i % 9) * .03 - Math.floor(i / 9) * .06, s = Math.max(.001, damp(u, 12, 5)); setR(chB, i, x, y + .35 * s + (u > 0 && u < .3 ? (1 - u / .3) * 1.5 : 0), z, s); setR(chF, i, x, y + .73 * s + (u > 0 && u < .3 ? (1 - u / .3) * 1.5 : 0), z, s, 0, t * 14 + i, 0); }
      chB.instanceMatrix.needsUpdate = chF.instanceMatrix.needsUpdate = true;
      windD.forEach((w) => { const k = w.userData.k, u = ((t * .8 + k / 14) % 1); w.visible = t > P.ch63 + .6; w.position.set(-3.5 + (k % 7) * 1.2, 1.2 + u * 2.6, -1.0 + (k % 3) * .9); w.rotation.set(-Math.PI / 2 + .3, 0, k + u); w.material.opacity = .85 * (1 - u); });
    }
    if (E.visible) {
      const n = Math.round(ND * pr(t, P.drum, P.drum + 1.6)); for (let i = 0; i < ND; i++) { const [x, y, z] = drPos[i], on = i < n, s = on ? 1 : .001; setR(drB, i, x, y, z, s); setR(drC, i * 2, x, y + .18, z, s, Math.PI / 2); setR(drC, i * 2 + 1, x, y - .18, z, s, Math.PI / 2); }
      drB.instanceMatrix.needsUpdate = drC.instanceMatrix.needsUpdate = true;
      mark.position.y = mix(.4, 5.0, ease(pr(t, P.rule, P.rule + 1.0)));
      pE.forEach((p2, i) => { pAnim(p2, t + i * .4, { jump: t > P.vec ? 1 : 0, up: .3, cheer: 0, wow: .4 }); p2.userData.sg.rotation.z = .12 * Math.sin(t * 6 + i); p2.position.y = t > P.vec ? .3 * hop(t + i * .3, 8) : 0; });
      const su = t - P.sinE; stE.visible = su > 0; stE.scale.setScalar(Math.max(.01, mix(2.2, 1, eout(su / .2)))); stE.material.opacity = cl(su / .1); stE.lookAt(cam.position);
    }
    if (F.visible) {
      flowAnim(fF, t, 1); if (w1.userData.nd) w1.userData.nd.rotation.z = -t * 3.2;
      birds.forEach((b, i) => { b.position.y = .1 + .04 * Math.sin(t * 2 + i); b.rotation.y = .3 * Math.sin(t * .8 + i); });
      qF.visible = t > P.qw; qF.scale.setScalar(Math.max(.01, damp(t - P.qw, 10, 4))); qF.position.y = 2.6 + .12 * Math.sin(t * 3); qF.lookAt(cam.position);
      const su = t - P.den; stF.visible = su > 0 && t < P.goo; stF.scale.setScalar(Math.max(.01, mix(2.2, 1, eout(su / .2)))); stF.material.opacity = cl(su / .1); stF.lookAt(cam.position);
      pAnim(pF, t, { up: .9, hold: .3, wow: t > P.inf ? 1 : .2, look: -.4 });
    }
    if (G.visible) {
      flowAnim(fG, t, 1);
      const lu = pr(t, P.est, P.est + 1.6); lG.position.set(mix(-1.0, 2.4, ease(lu)), mix(4.5, 2.8, ease(lu)) + .1 * Math.sin(t * 2), mix(-3.0, -2.0, lu)); lG.rotation.set(-.4, -.3 + .2 * Math.sin(t * 1.5), .2); lG.visible = t > P.est - .2; lG.scale.setScalar(Math.max(.01, damp(t - P.est + .2, 10, 5)));
      scG.visible = t > P.prog - .15; scG.scale.setScalar(.75 * Math.max(.01, damp(t - P.prog + .15, 10, 5))); const tl = t > P.prog ? .22 * Math.sin((t - P.prog) * 3.2) : 0; scG.userData.beam.rotation.z = tl; scG.userData.pans.forEach((pn, i) => { pn.rotation.z = -tl; });
      pAnim(pG, t, { up: t > P.prog ? .2 : .6, wow: .5, tilt: .2 * Math.sin(t * 2), look: .3 });
      qG.visible = t > P.prog; qG.scale.setScalar(Math.max(.01, damp(t - P.prog, 10, 4))); qG.position.y = 3.0 + .12 * Math.sin(t * 3); qG.lookAt(cam.position);
    }
  } };
}
