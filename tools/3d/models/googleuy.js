// Google y el agua de Uruguay (reel 24/12/2026). Seis decorados (x = 0/500/1000/1500/2000/2500), se elige por la x de la cámara.
//  CAMPO (0): suelo seco agrietado, centro de datos con ventiladores y LEDs, tanque de agua y caño con agua que entra, TERO (Uruguay) con balde vacío, multitud de 55.000 (puntitos)
//  ADENTRO (500): pasillo de racks con LEDs, pantalla con botón play, ondas de calor y termómetro
//  CANILLA (1000): canilla gigante, vaso, cristales de sal, tero que prueba y pone cara; Montevideo de fondo y embalse seco
//  PLAN (1500): torre "RED PÚBLICA", caño al centro de datos, tres piscinas olímpicas que aparecen y se vacían por el caño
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
  // cielos: campo seco (celeste→arena), adentro (verde oscuro), canilla (celeste suave), plan (atardecer celeste), cambio (celeste limpio), 16 veces (lavanda)
  const SK = [skT('#3a8fd9', '#9fd0f2', '#ffe6bf'), skT('#06231f', '#0b3a33', '#13544a'), skT('#5fb0ea', '#bfe3f7', '#fff6e3'), skT('#2c6fc0', '#ff9f6b', '#ffe0b0'), skT('#4aa8f0', '#bfe6ff', '#f5fbff'), skT('#6d5fc7', '#b5a8ef', '#fbefff')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0x9a8a70, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe0303f), gold = toon(0xffc81e), cel = toon(0x4aa3e8), cel2 = toon(0x2a6fb8), water = toon(0x2f9be8), steel = toon(0xc6d1dc), steel2 = toon(0x7c8899), concrete = toon(0xe3e6ea), concrete2 = toon(0xb6bcc4), dark = toon(0x1c2a33), green = toon(0x2e9e5b), terra = toon(0xc98a5a), terra2 = toon(0x9c6440), wood2 = toon(0x6d4326), brick = toon(0xb85c3c);
  const ledG = basic({ color: 0x3dffb0 }), ledB = basic({ color: 0x5ac8ff }), ledO = basic({ color: 0x163a30 });
  const FL = { UY: ctex(270, 180, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#0038a8'; for (let i = 0; i < 4; i++) x.fillRect(0, 20 + i * 40, 270, 20); x.fillStyle = '#fff'; x.fillRect(0, 0, 100, 100); x.fillStyle = '#fcd116'; x.beginPath(); x.arc(50, 50, 22, 0, 7); x.fill(); x.strokeStyle = '#fcd116'; x.lineWidth = 5; for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; x.beginPath(); x.moveTo(50 + Math.cos(a) * 26, 50 + Math.sin(a) * 26); x.lineTo(50 + Math.cos(a) * 40, 50 + Math.sin(a) * 40); x.stroke(); } }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffc81e'; x.fillText('?', 128, 228); });
  // suelo seco agrietado
  const crackT = ctex(512, 512, (x) => { x.fillStyle = '#d29a62'; x.fillRect(0, 0, 512, 512); x.strokeStyle = '#8a5530'; x.lineWidth = 5; let s = 7; const r = () => (s = (s * 9301 + 49297) % 233280) / 233280; for (let i = 0; i < 46; i++) { let px = r() * 512, py = r() * 512; x.beginPath(); x.moveTo(px, py); for (let k = 0; k < 5; k++) { px += (r() - .5) * 120; py += (r() - .5) * 120; x.lineTo(px, py); } x.stroke(); } });
  crackT.wrapS = crackT.wrapT = T.RepeatWrapping; crackT.repeat.set(14, 14);
  const dryGround = (par) => { const g = mesh(new T.PlaneGeometry(260, 260), lam(0xffffff, { map: crackT }), 0, 0, -20, par, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; for (let i = 0; i < 8; i++) { const h = mesh(new T.SphereGeometry(6 + (i % 3) * 2, 12, 8), lam([0xb98a5a, 0xa97a4c, 0xc49a68][i % 3]), -40 + i * 11, -2, -40 - (i % 2) * 8, par, false); h.scale.y = .45; } };
  const grass = (par) => { const g = mesh(new T.PlaneGeometry(260, 260), lam(0x8fc46a), 0, 0, -20, par, false); g.rotation.x = -Math.PI / 2; g.receiveShadow = true; };
  // ---- TERO (Uruguay): gris arriba, pecho negro, panza blanca, ojos rojos, copete, patas rosadas, espolón rojo en el ala
  function tero(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const gray = toon(0x9aa0a0), gray2 = toon(0x6f7676), pink = toon(0xe98a8a);
    for (const q of [-1, 1]) { cyl(.04, .035, .9, pink, q * .16, .45, 0, g, 8); const f = box(.22, .04, .3, pink, q * .16, .02, .08, g); }
    const bd = sph(.5, gray, 0, 1.25, 0, g, 22); bd.scale.set(.85, 1, 1.15); const bel = sph(.42, white, 0, 1.12, .18, g, 18); bel.scale.set(.8, .85, .8);
    const bib = sph(.36, ink, 0, 1.5, .26, g, 16); bib.scale.set(.85, .7, .55);
    u.w = [-1, 1].map((q) => { const w = grp(q * .4, 1.42, -.05, g); const m = sph(.36, gray2, 0, -.18, -.05, w, 14); m.scale.set(.32, .9, 1.1); const sp = mesh(new T.ConeGeometry(.05, .16, 6), red, 0, .02, .2, w); sp.rotation.x = .6; return w; });
    const tail = box(.4, .08, .4, ink, 0, 1.05, -.6, g); tail.rotation.x = -.4;
    const h = grp(0, 1.98, .08, g); const hd = sph(.34, gray, 0, 0, 0, h, 20); const fr = sph(.3, ink, 0, .1, .1, h, 14); fr.scale.set(.85, .6, .7); const wh = sph(.22, white, 0, -.12, .2, h, 12); wh.scale.set(.9, .5, .5);
    const bk = mesh(new T.ConeGeometry(.07, .4, 10), red, 0, -.04, .48, h); bk.rotation.x = Math.PI / 2; const tip = mesh(new T.ConeGeometry(.045, .14, 8), ink, 0, -.04, .7, h); tip.rotation.x = Math.PI / 2;
    u.crest = []; for (let i = 0; i < 3; i++) { const c = mesh(new T.ConeGeometry(.03, .42, 6), ink, (i - 1) * .05, .2, -.32, h); c.rotation.x = -1.1 - i * .05; u.crest.push(c); }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .06, .25, h); sph(.11, white, 0, 0, 0, e, 12); const ir = mesh(new T.TorusGeometry(.065, .022, 6, 14), red, 0, 0, .07, e); sph(.05, ink, 0, 0, .085, e, 10); sph(.018, white, .02, .03, .13, e, 6); u.eyes.push(e); }
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const tAnim = (g, t, o = {}) => { const u = g.userData; u.w.forEach((w, i) => { const q = i ? 1 : -1; w.rotation.z = q * ((o.flap || 0) * (.6 + .5 * Math.sin(t * 22 + i)) + (o.up || 0) * 1.2); }); u.h.rotation.z = .08 * Math.sin(t * 3.4) + (o.tilt || 0); u.h.rotation.y = o.look || 0; u.h.rotation.x = o.nod ? .25 * Math.sin(t * 12) : (o.down || 0); const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.crest.forEach((c, i) => { c.rotation.x = -1.1 - i * .05 + .12 * Math.sin(t * 6 + i) - (o.wow || 0) * .5; }); g.position.y = (o.jump ? .25 * hop(t, 8) : 0) + (o.base || 0); };
  // balde
  const bucket = (par, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); mesh(new T.CylinderGeometry(.34, .26, .55, 18, 1, true), toon(0x4aa3e8, { side: T.DoubleSide }), 0, .28, 0, g); cyl(.26, .26, .03, cel2, 0, .02, 0, g, 18); const hd = mesh(new T.TorusGeometry(.33, .02, 6, 16, Math.PI), steel2, 0, .56, 0, g); return g; };
  // ---- centro de datos: nave con LEDs en ventanas, ventiladores en el techo, cartel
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

  // ================= A. CAMPO (x=0): suelo seco, centro de datos, tanque + caño con agua que entra, tero con balde vacío, multitud
  const A = grp(0, 0, 0, scene), NC = 260; let tA, dcA, fA, crowdB, crowdH, qA, buckA; {
    dryGround(A); dcA = dcBuild(A); dcA.position.set(1.2, 0, -5.5);
    const tw = tower(A, 'AGUA', .9); tw.position.set(-7.8, 0, -6.2);
    fA = pipe(A, [[-7.8, 3.4, -6.2], [-6.6, 2.0, -5.0], [-4.6, .5, -3.6], [-3.2, .5, -3.2], [-3.2, 1.4, -3.0]], .3);
    flagOn(A, 'UY', -5.2, 0, -1.6, 1.0);
    tA = tero(A, 1.0); tA.position.set(-.9, 0, 2.0); tA.rotation.y = .25; buckA = bucket(A, 1.0); buckA.position.set(.1, 0, 2.6);
    const sm = new T.CylinderGeometry(.09, .12, .5, 6); crowdB = new T.InstancedMesh(sm, toon(0xffffff), NC); crowdH = new T.InstancedMesh(new T.SphereGeometry(.1, 8, 6), toon(0xf1c9a5), NC);
    const cols = [0xe0303f, 0x4aa3e8, 0xffc81e, 0x2e9e5b, 0xffffff, 0x9b6ad6, 0xff8a3d]; for (let i = 0; i < NC; i++) crowdB.setColorAt(i, new T.Color(cols[i % cols.length]));
    [crowdB, crowdH].forEach((m) => { m.castShadow = true; A.add(m); });
    qA = plane(1.6, 1.6, qT, 0, 0, 0, A, { transparent: true });
    anchor('tA', tA, 0, 2.6, 0); anchor('dcA', dcA, 0, 4.2, 2.5); anchor('pipeA', A, -5.4, 1.4, -4.2); }
  const crowdPos = []; for (let i = 0; i < NC; i++) { const r = Math.floor(i / 26), c = i % 26; crowdPos.push([-6.5 + c * .5 + (r % 2) * .25, 0, -.1 - r * .26]); }

  // ================= B. ADENTRO (500): pasillo de racks con LEDs, pantalla con play, calor
  const B = grp(500, 0, 0, scene); let rackL = [], heat = [], playB, thB; {
    const fl = mesh(new T.PlaneGeometry(60, 60), lam(0x223a38), 0, 0, 0, B, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const tileT = ctex(256, 256, (x) => { x.fillStyle = '#2a4744'; x.fillRect(0, 0, 256, 256); x.strokeStyle = '#3c625d'; x.lineWidth = 6; x.strokeRect(0, 0, 256, 256); }); tileT.wrapS = tileT.wrapT = T.RepeatWrapping; tileT.repeat.set(30, 30); fl.material.map = tileT; fl.material.color.set(0xffffff);
    for (const q of [-1, 1]) for (let i = 0; i < 9; i++) { const r = grp(q * 1.9, 0, 2 - i * 1.5, B); box(1.1, 3.0, 1.3, dark, 0, 1.5, 0, r); for (let k = 0; k < 10; k++) { const l = box(.06, .06, .04, k % 3 ? ledG : ledB, -q * .56, .4 + k * .25, -.4 + (k % 4) * .25, r, false); l.userData.k = leds.length; leds.push(l); } box(.04, 2.6, 1.1, toon(0x2b3c48), -q * .56, 1.5, 0, r, false); rackL.push(r); }
    const scr = ctex(512, 300, (x) => { x.fillStyle = '#10302c'; x.fillRect(0, 0, 512, 300); x.strokeStyle = '#3dffb0'; x.lineWidth = 14; x.strokeRect(7, 7, 498, 286); x.fillStyle = '#3dffb0'; x.beginPath(); x.arc(256, 140, 80, 0, 7); x.fill(); x.fillStyle = '#10302c'; x.beginPath(); x.moveTo(228, 100); x.lineTo(296, 140); x.lineTo(228, 180); x.closePath(); x.fill(); x.fillStyle = '#5ac8ff'; x.fillRect(40, 250, 300, 14); x.fillStyle = '#2a5a54'; x.fillRect(340, 250, 132, 14); });
    playB = plane(2.6, 1.5, scr, 0, 4.2, -6, B, { transparent: true });
    for (let i = 0; i < 22; i++) { const h = mesh(new T.TorusGeometry(.6, .1, 6, 16, Math.PI), basic({ color: i % 2 ? 0xff5a3a : 0xffa23a, transparent: true, opacity: .9 }), 0, 0, 0, B, false); h.userData.k = i; heat.push(h); }
    thB = grp(.95, .2, -4.0, B); thB.scale.setScalar(.8); cyl(.12, .12, 2.4, white, 0, 2.0, 0, thB, 12); sph(.25, red, 0, .7, 0, thB, 14); const mer = cyl(.07, .07, 1, red, 0, 1.3, .02, thB, 8); thB.userData.m = mer; thB.visible = false;
    anchor('playB', B, 0, 5.1, -6); }

  // ================= C. CANILLA (1000): canilla gigante, vaso, sal, tero que prueba; Montevideo y embalse seco al fondo
  const C = grp(1000, 0, 0, scene); let tC, fC, glassW, streamC, salt = [], shaker; {
    grass(C); for (let i = 0; i < 12; i++) { const h = 2 + (i * 37 % 7) * .9; box(1.4, h, 1.4, toon([0xf2e6d0, 0xd9c9b0, 0xbfd3e6, 0xe8b7a0][i % 4]), -16 + i * 2.6, h / 2, -16 - (i % 3) * 1.5, C, false); }
    const res = mesh(new T.CircleGeometry(6, 28), lam(0xffffff, { map: crackT }), 9, .03, -9, C, false); res.rotation.x = -Math.PI / 2; const rw = mesh(new T.CircleGeometry(1.4, 20), lam(0x3f7fb8), 9.5, .05, -9.3, C, false); rw.rotation.x = -Math.PI / 2;
    const boat = grp(7.5, .1, -8, C); box(1.2, .3, .5, red, 0, .15, 0, boat); boat.rotation.z = .25;
    const tb = box(7, .4, 3.2, toon(0xf3e0c0), .4, 1.2, 0, C); for (const [x, z] of [[-2.8, -1.3], [3.6, -1.3], [-2.8, 1.3], [3.6, 1.3]]) box(.25, 1.2, .25, wood2, x, .6, z, C);
    fC = faucet(C, .8); fC.position.set(.4, 1.4, -1.1);
    const gl = grp(.4, 1.4, -.14, C); mesh(new T.CylinderGeometry(.42, .34, 1.1, 20, 1, true), toon(0xd8f2ff, { side: T.DoubleSide, transparent: true, opacity: .5 }), 0, .55, 0, gl); glassW = cyl(.38, .32, 1, toon(0x8fd0f0), 0, .5, 0, gl, 20); glassW.scale.y = .01;
    streamC = cyl(.09, .09, 1, basic({ color: 0x9fe3ff, transparent: true, opacity: .85 }), .4, 2.9, -.14, C, 10); streamC.scale.y = 2.6;
    shaker = grp(2.6, 1.4, .4, C); cyl(.3, .3, .9, white, 0, .45, 0, shaker, 16); const lid = mesh(new T.SphereGeometry(.3, 16, 8, 0, 6.3, 0, 1.6), steel, 0, .9, 0, shaker); plane(.5, .3, word(200, 120, 'SAL', null, '#15202e', 90), 0, .45, .31, shaker, { transparent: true });
    for (let i = 0; i < 14; i++) { const s = box(.08, .08, .08, white, 0, 0, 0, C, false); s.userData.k = i; salt.push(s); }
    tC = tero(C, 1.0); tC.position.set(-1.25, 1.4, .35); tC.rotation.y = .7;
    anchor('glass', gl, 0, 1.5, 0); anchor('tC', tC, 0, 2.6, 0); anchor('res', C, 9, .5, -9); }

  // ================= D. PLAN (1500): torre RED PÚBLICA → caño → centro de datos; tres piscinas que aparecen y se vacían
  const D = grp(1500, 0, 0, scene); let fD, pools = [], dcD; {
    grass(D); const tw = tower(D, 'RED PÚBLICA', .9); tw.position.set(-3.6, 0, -8);
    dcD = dcBuild(D, { w: 5.4, fans: 2 }); dcD.position.set(3.4, 0, -8.5);
    fD = pipe(D, [[-3.6, 3.2, -8], [-2.6, .9, -5.6], [-.5, .45, -4.6], [1.4, .45, -5.4], [1.6, 1.4, -6.0]], .34); fD.sp = .45;
    for (let i = 0; i < 3; i++) { const pl = pool(D); pl.position.set(-2.7 + i * 2.7, 0, -1.6); pl.scale.setScalar(.46); pl.userData.k = i; pools.push(pl); }
    anchor('poolM', D, 0, 1.0, -1.6); anchor('towerD', tw, 0, 6.2, 0); anchor('dcD', dcD, 0, 4.0, 2.5); }

  // ================= E. CAMBIO (2000): teros con carteles; válvula que se cierra con X; ventiladores con viento; circuito cerrado
  const E = grp(2000, 0, 0, scene); let terosE = [], dcE, fE, loopE, valveE, xE, windE = []; {
    grass(E); dcE = dcBuild(E, { w: 8, fans: 4 }); dcE.position.set(1.0, 0, -6);
    fE = pipe(E, [[-8, 1.0, -3.0], [-5, .45, -2.6], [-3.2, .45, -3.0], [-3.0, 1.4, -3.4]], .3);
    valveE = grp(-5.2, .9, -2.6, E); cyl(.42, .42, .12, red, 0, 0, 0, valveE, 20).rotation.x = Math.PI / 2; for (let k = 0; k < 4; k++) { const sp = box(.8, .08, .08, red, 0, 0, 0, valveE); sp.rotation.z = k * Math.PI / 4; }
    xE = grp(-5.2, 1.6, -2.0, E); for (const q of [-1, 1]) { const b = box(1.6, .25, .15, red, 0, 0, 0, xE); b.rotation.z = q * .78; }
    const lc = new T.CatmullRomCurve3([[3.5, 1.0, -2.8], [6.5, 1.0, -2.8], [6.5, 1.0, -9.5], [3.5, 1.0, -9.5]].map((q) => new T.Vector3(...q)), true);
    mesh(new T.TubeGeometry(lc, 60, .18, 10, true), toon(0x3dc7a0), 0, 0, 0, E); loopE = { cv: lc, bl: [], sp: .3 }; for (let i = 0; i < 14; i++) { const b = sph(.15, basic({ color: 0xd8fff0 }), 0, 0, 0, E, 8); b.userData.k = i; loopE.bl.push(b); }
    for (let i = 0; i < 12; i++) { const w = mesh(new T.TorusGeometry(.6 + (i % 3) * .25, .04, 4, 20, Math.PI * .8), basic({ color: 0xffffff, transparent: true, opacity: .9 }), 0, 0, 0, E, false); w.userData.k = i; windE.push(w); }
    const sT = ctex(520, 330, (x) => { x.fillStyle = '#fff6e0'; x.fillRect(0, 0, 520, 330); x.strokeStyle = '#15202e'; x.lineWidth = 14; x.strokeRect(7, 7, 506, 316); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 92px ${FF}`; x.fillText('NO ES SEQUÍA,', 260, 140, 480); x.fillStyle = '#e0303f'; x.font = `400 110px ${FF}`; x.fillText('ES SAQUEO', 260, 268, 480); });
    for (let i = 0; i < 3; i++) { const t2 = tero(E, i === 1 ? 1.0 : .85); t2.position.set(-1.0 + i * 1.9, 0, 2.2 - (i === 1 ? 0 : .6)); t2.rotation.y = .15 * (1 - i); const sg = grp(0, 2.0, .55, t2); cyl(.04, .04, 1.4, wood2, 0, .5, 0, sg, 6); plane(1.5, .95, sT, 0, 1.45, .03, sg); t2.userData.sg = sg; terosE.push(t2); }
    anchor('valve', valveE, 0, .8, 0); anchor('loop', E, 6.5, 1.6, -4.5); anchor('tE', terosE[1], 0, 3.9, 0); anchor('fanE', dcE, 0, 4.6, 0); }

  // ================= F. 16 VECES (2500): tanque de Google vs. 16 tanques de la planta de celulosa
  const F = grp(2500, 0, 0, scene); let tG, tUp = [], smk, dcF; {
    grass(F); dcF = dcBuild(F, { w: 3.6, fans: 2, name: 'GOOGLE' }); dcF.position.set(-2.6, 0, -6.5);
    tG = tank(F, .55); tG.position.set(-2.0, 0, -1.0);
    const fac = grp(3.0, 0, -8.5, F); box(6, 3.2, 4, toon(0xd9cbb5), 0, 1.6, 0, fac); box(6.2, .25, 4.2, toon(0x8a7a66), 0, 3.3, 0, fac); for (let i = 0; i < 3; i++) box(1.4, .9, .05, dark, -2 + i * 2, 2.0, 2.02, fac, false); cyl(.5, .7, 6, brick, 2.0, 3, -1, fac, 14); smk = puff(fac, 10); smk.position.set(2.0, 6.2, -1);
    plane(3.6, .8, word(900, 200, 'CELULOSA', '#ffffff', '#15202e', 140), -.6, 2.7, 2.06, fac);
    for (let i = 0; i < 16; i++) { const tk = tank(F, .55); tk.userData.k = i; tk.position.set(.4 + (i % 4) * 1.1, 0, -3.6 + Math.floor(i / 4) * 1.1); tUp.push(tk); }
    anchor('tG', tG, 0, 2.6, 0); anchor('t16', F, 2.05, 2.0, -1.9); anchor('fac', fac, 0, 4.0, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    leds.forEach((l) => { const k = l.userData.k; l.material = Math.sin(t * (5 + k % 7) + k * 1.7) > -.3 ? (k % 4 ? ledG : ledB) : ledO; });
    fans.forEach((f, i) => { f.rotation.y = t * (9 + i % 3); });
    if (A.visible) {
      const pu = t - P.ppl, end = t > P.q;
      tAnim(tA, t, { wow: pu > 0 && !end ? 1 : 0, look: end ? .3 : (pu > 0 ? -.5 : .2), tilt: end ? .25 : 0, down: pu > 0 || end ? 0 : .3, flap: pu > 0 && pu < .8 ? 1 : 0 });
      flowAnim(fA, t, 1);
      for (let i = 0; i < NC; i++) { const [x, y, z] = crowdPos[i], u = t - P.ppl - (i % 26) * .012 - Math.floor(i / 26) * .03, s = end ? 0 : Math.max(.001, damp(u, 12, 5)); const yy = .25 * s + (u > 0 ? .06 * hop(t + i, 9) : 0); setI(crowdB, i, x, yy, z, s); setI(crowdH, i, x, yy + .36 * s, z, s); }
      crowdB.instanceMatrix.needsUpdate = crowdH.instanceMatrix.needsUpdate = true; crowdB.visible = crowdH.visible = pu > 0 && !end;
      qA.visible = end; qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4))); qA.position.set(.35, 2.9 + .15 * Math.sin(t * 3), 2.3); qA.lookAt(cam.position);
    }
    if (B.visible) {
      heat.forEach((h) => { const k = h.userData.k, u = ((t * .5 + k / 22) % 1), q = k % 2 ? -1 : 1; h.visible = t > P.hot; h.position.set(q * 1.9, 3.1 + u * 2.5, 2 - (k % 11) * 1.2); h.rotation.y = q * Math.PI / 2; h.material.opacity = .9 * (1 - u); });
      playB.scale.setScalar(Math.max(.01, damp(t - P.play, 10, 4))); playB.lookAt(cam.position);
      thB.visible = t > P.hot; const hu = pr(t, P.hot, P.hot + 1.6); thB.userData.m.scale.y = mix(.2, 2.0, hu); thB.userData.m.position.y = .8 + mix(.2, 2.0, hu) / 2;
    }
    if (C.visible) {
      const ou = t - P.tap; fC.userData.hd.rotation.y = mix(0, 1.6, cl(ou / .4));
      const on = ou > .3 && ou < 3.8; streamC.visible = on;
      glassW.scale.y = Math.max(.01, mix(.01, .9, pr(t, P.tap + .3, P.tap + 2.0))); glassW.position.y = glassW.scale.y / 2;
      shaker.rotation.z = mix(0, 2.3, ease(pr(t, P.salt - .3, P.salt))) * (t < P.salt + 1.4 ? 1 : mix(1, 0, ease(pr(t, P.salt + 1.4, P.salt + 1.8)))); shaker.visible = t > P.salt - .7; shaker.position.set(mix(2.6, 1.3, ease(pr(t, P.salt - .5, P.salt))), mix(1.4, 3.6, ease(pr(t, P.salt - .5, P.salt))), .2);
      salt.forEach((s) => { const k = s.userData.k, u = ((t - P.salt) * 1.3 + k / 14) % 1; s.visible = t > P.salt && t < P.salt + 1.5; s.position.set(mix(.9, .45, u) + Math.sin(k) * .08, mix(3.9, 2.3, u), .2 + Math.cos(k) * .08); s.rotation.set(t * 4 + k, k, 0); });
      tAnim(tC, t, { wow: t > P.yuck ? 1 : 0, tilt: t > P.yuck ? -.3 : 0, nod: t > P.yuck && t < P.yuck + .8, flap: t > P.yuck && t < P.yuck + .7 ? 1 : 0, look: t > P.yuck ? .6 : 0 });
    }
    if (D.visible) {
      flowAnim(fD, t, 1);
      pools.forEach((pl) => { const k = pl.userData.k, u = t - P.pools - k * .22, drain = pr(t, P.drain + k * .25, P.drain + .9 + k * .25); pl.visible = u > 0; pl.scale.setScalar(.46 * Math.max(.01, damp(u, 11, 5))); pl.userData.w.scale.set(Math.max(.01, 1 - drain), Math.max(.01, 1 - drain), 1); });
    }
    if (E.visible) {
      terosE.forEach((te, i) => { te.visible = t < P.change + .1; tAnim(te, t + i * .4, { jump: t < P.change ? 1 : 0, flap: t < P.change ? .4 : 0, wow: t > P.change ? .5 : 0 }); te.userData.sg.rotation.z = .12 * Math.sin(t * 6 + i); });
      const cu = t - P.close; valveE.rotation.z = mix(0, Math.PI * 1.5, ease(cl(cu / .6))); flowAnim(fE, t, cu > .5 ? 0 : 1);
      xE.visible = cu > .5; xE.scale.setScalar(Math.max(.01, damp(cu - .5, 11, 5))); xE.lookAt(cam.position);
      const au = t - P.air; windE.forEach((w) => { const k = w.userData.k, u = ((t * .7 + k / 12) % 1); w.visible = au > 0; w.position.set(-2.4 + (k % 4) * 2.4, 3.8 + u * 3.2, -6.4 + (k % 3) * .3); w.rotation.set(0, 0, -.6 + (k % 2) * 1.2 + u); w.material.opacity = .9 * (1 - u) * cl(au / .3); });
      loopE.bl.forEach((b) => { const k = b.userData.k, u = ((t * loopE.sp + k / 14) % 1); b.position.copy(loopE.cv.getPoint(u)); b.visible = t > P.loop; });
    }
    if (F.visible) {
      smokeAnim(smk, t); tG.userData.w.scale.y = .9 + .05 * Math.sin(t * 3);
      tUp.forEach((tk) => { const k = tk.userData.k, u = t - P.t16 - k * .09; tk.visible = u > 0; tk.position.y = u > 0 ? mix(4, 0, cl(u / .25) ** 2) + .3 * land(u - .25) : 0; });
    }
  } };
}
