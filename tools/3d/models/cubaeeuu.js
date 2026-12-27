// EE.UU.–Cuba (reel 26/12/2026): EE.UU. le aplica un embargo a Cuba desde 1962 y en 2026 se volvió su principal proveedor. Siete decorados (x = 0..3000, se elige por la x de la mira):
//  ESTRECHO (0): Cuba y Florida en relieve (Natural Earth), cadena EMBARGO con boyas y candado que se abre, buque cisterna con el águila que cruza y descarga cajas en La Habana; cierre con ¿EMBARGO? / ¿NEGOCIO?
//  RÉCORD (500): barras de fajos de billetes ENE/AGO/SEP + moño RÉCORD · COMBUSTIBLE (1000): buque amarrado, manguera, barriles en cinta, almanaque 15.000 BARRILES CADA DÍA
//  MÉXICO (1500): barrera SANCIONES que sube del mar, carguero mexicano que se achica y da la vuelta, barra que cae · LICENCIA (2000): documento con sello SOLO SECTOR PRIVADO, carrito que pasa por el hueco de la cadena a la MIPYME del tocororo
//  POSTURAS (2500): águila en atril MAYOR PRIVATIZACIÓN | casas habaneras que se apagan, tocororo con CULPA: EL EMBARGO · GIRO (3000): tanques con bandera cubana DEL ESTADO, camión DISTRIBUCIÓN, búho con sombrero vaquero (Texas) y lupa
// Reusables nuevos: tanker() buque cisterna, freighter() carguero, chain() cadena de eslabones, padlock(), sign() cartel con postes, crate(); tocororo()/eagle2() de guantanamo2.js.
import { GEO } from './_cuba.js';
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cam: [[0, 0, 3, 24, 0, 0, 0]] }, p);
  for (const k of ['dock', 'open', 'prov', 'q', 'q1', 'q2', 'rec', 'fuel', 'dia', 'wall', 'mx', 'lic', 'gap', 'priv', 'dark', 'blame', 'exp', 'tanks', 'dist', 'stG']) if (P[k] === undefined) P[k] = N;
  if (!P.bars) P.bars = [N, N, N];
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
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.1); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-295, -125, 590, 250); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 140px ${FF}`; x.fillText(l1, 0, l2 ? 30 : 52, 560); if (l2) { x.font = `400 64px ${FF}`; x.fillText(l2, 0, 100, 540); } });
  scene.add(new T.HemisphereLight(0xfffaf0, 0xa89a72, 1.5)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 150; } scene.add(sun, sun.target);
  // ---- TOCORORO (ave nacional de Cuba: cabeza azul, pecho blanco, vientre rojo); mira a +z
  function tocororo(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0x2d5fb8), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const chest = sph(.46, white, 0, 1.25, .25, b, 18); chest.scale.set(.95, .7, .65); const bel = sph(.42, toon(0xd8232f), 0, .82, .22, b, 18); bel.scale.set(.95, .7, .7);
    const h = grp(0, 2.0, .05, b); sph(.44, toon(0x264f9e), 0, 0, 0, h, 20); const cap = sph(.36, toon(0x6b4aa8), 0, .16, -.06, h, 16); cap.scale.set(1, .55, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.1, .34, 10), toon(0xd8232f), 0, -.08, .5, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); u.brows.push(box(.2, .045, .045, ink, q * .19, .26, .4, h)); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x1f8a6a), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); for (let k = 0; k < 3; k++) box(.05, .06, .3, white, q * .1, -.2 - k * .2, .25, w); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); u.legs.push(l); }
    const tl = grp(0, .8, -.45, b); for (const q of [-1, 0, 1]) { const f = box(.18, .06, 1.1, toon(0x1f6f8a), q * .14, 0, -.5, tl); f.rotation.y = q * .15; } tl.rotation.x = .9;
    const bino = grp(0, 2.0, .62, b); for (const q of [-1, 1]) { const c = cyl(.09, .11, .3, dark, q * .14, 0, 0, bino, 12); c.rotation.x = Math.PI / 2; } bino.visible = false; u.bino = bino;
    u.b = b; g.userData = u; return g;
  }
  const tAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); }); u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .3 * hop(t, 7) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2);
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.bino ? 2.0 : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : o.cross ? 1.0 : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.cross ? -1.3 : o.bino ? -1.2 : 0; });
    u.bino.visible = !!o.bino; const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .26 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.45 : .12); });
    u.h.rotation.y = (o.look || 0) + (o.shake ? .5 * Math.sin(t * 12) : .1 * Math.sin(t * 1.7)); u.h.rotation.x = (o.lookUp || 0) * -.6; };
  // ---- ÁGUILA (EE.UU.) con gorra militar verde; mira a +z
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
  // paleta "atardecer habanero": coral, turquesa, mostaza, azul marino, naranja diésel, crema, verde billete
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), oli = toon(0x5f6b34), oli2 = toon(0x434c24), sand = toon(0xe8c98f), sand2 = toon(0xc29e5e), jung = toon(0x3f9a55), jung2 = toon(0x2d7a42), navy = toon(0x2a3f78), navy2 = toon(0x1b2a55), red = toon(0xe0303f), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), gold = toon(0xf2b134), dark = toon(0x2a2f36), skin = toon(0xf0c6a0), grass = toon(0x7fae4e), coral = toon(0xff7a66), mus = toon(0xf4c430), tq = toon(0x2fc6c0), org = toon(0xff8a1f), bill = toon(0x6fcf7f), bill2 = toon(0x3e9e57), steel = toon(0xcfd6e0), steel2 = toon(0x8a96a8), pink = toon(0xffb3a8);
  const FL = {
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    CU: ctex(300, 150, (x, w, h) => { for (let i = 0; i < 5; i++) { x.fillStyle = i % 2 ? '#fff' : '#1c3f95'; x.fillRect(0, i * 30, w, 30); } x.fillStyle = '#d02a3c'; x.beginPath(); x.moveTo(0, 0); x.lineTo(130, 75); x.lineTo(0, 150); x.fill(); star(x, 43, 76, 28, '#fff'); }),
    MX: ctex(300, 170, (x, w, h) => { ['#0b6b3a', '#fff', '#ce1126'].forEach((c, i) => { x.fillStyle = c; x.fillRect(i * 100, 0, 101, h); }); x.fillStyle = '#8a5a2b'; x.beginPath(); x.arc(150, 85, 22, 0, 7); x.fill(); x.fillStyle = '#2e7d32'; x.fillRect(128, 102, 44, 8); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.0, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.45, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffd21f'; x.fillText('?', 128, 228); });
  const SEA = (par, c = 0x2bb3b8) => { const s = mesh(new T.PlaneGeometry(400, 300), lam(c), 0, 0, -20, par, false); s.rotation.x = -Math.PI / 2; const fo = []; for (let i = 0; i < 36; i++) { const f = box(1.2, .02, .08, basic({ color: 0xe6fffb }), -30 + (i * 7.3) % 60, .03, -6 + (i * 3.7) % 22, par); f.castShadow = false; fo.push(f); } return fo; };
  const foam = (fo, t) => fo.forEach((f, i) => { f.position.x = -30 + ((i * 7.3 + t * .8) % 60); f.scale.x = .6 + .4 * Math.sin(t * 2 + i); });
  const palm = (par, x, z, s = 1, k = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); for (let i = 0; i < 6; i++) cyl(.13 - i * .01, .15 - i * .01, .55, wood, Math.sin(i * .35) * .25 * (k % 2 ? 1 : -1), .28 + i * .5, 0, g, 8); const top = grp(Math.sin(6 * .35) * .25 * (k % 2 ? 1 : -1), 3.1, 0, g); for (let i = 0; i < 7; i++) { const l = sph(.9, [jung, jung2][i % 2], 0, 0, 0, top, 8); l.scale.set(1.2, .12, .35); l.position.set(Math.cos(i * .9) * .8, -.2, Math.sin(i * .9) * .8); l.rotation.y = -i * .9; l.rotation.z = -.35; } return g; };
  // ---- BUQUE CISTERNA de EE.UU. (mira a +x), ~6 de largo: casco azul marino con fondo rojo, cubierta con caños, puente atrás, bandera
  function tanker(par, s = 1, fk = 'US', hullM = navy) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(5.2, .5, 1.5, red, 0, -.05, 0, g); box(5.2, .7, 1.6, hullM, 0, .55, 0, g); const bw = mesh(new T.CylinderGeometry(.8, .8, 1.2, 3, 1), hullM, 2.75, .35, 0, g); bw.rotation.z = Math.PI / 2; bw.rotation.x = Math.PI / 6; bw.scale.set(1, 1, .9); box(5.3, .08, 1.62, cream, 0, .92, 0, g);
    for (let i = 0; i < 4; i++) { const tk = cyl(.36, .36, .5, steel, -.8 + i * .95, 1.1, 0, g, 16); tk.rotation.x = Math.PI / 2; } const pp = cyl(.05, .05, 3.8, org, .6, 1.38, .35, g, 6); pp.rotation.z = Math.PI / 2; const pp2 = cyl(.05, .05, 3.8, org, .6, 1.38, -.35, g, 6); pp2.rotation.z = Math.PI / 2;
    box(1.0, 1.0, 1.3, white, -2.2, 1.45, 0, g); box(1.05, .25, 1.35, glass, -2.2, 1.7, 0, g); box(1.2, .08, 1.5, navy2, -2.2, 2.0, 0, g); cyl(.14, .18, .7, dark, -2.5, 2.35, 0, g, 10); flagOn(g, fk, -2.9, .9, 0, .45);
    plane(2.6, .45, word(640, 110, 'COMBUSTIBLE', null, '#ffffff', 92), .5, .6, .81, g, { transparent: true }); return g; }
  // ---- BARCO CARGUERO chico (MX), mira a +x
  function freighter(par, s = 1, fk = 'MX') { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(4, .8, 1.4, toon(0xf4efe2), 0, .3, 0, g); box(4.05, .2, 1.45, toon(0x0b6b3a), 0, -.05, 0, g); const bw = mesh(new T.ConeGeometry(.7, 1.1, 4), toon(0xf4efe2), 2.5, .3, 0, g); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; for (let i = 0; i < 3; i++) box(.7, .5, 1.1, [red, toon(0x0b6b3a), mus][i], -.3 + i * .8, .95, 0, g); box(.8, .9, 1.2, white, -1.5, 1.1, 0, g); flagOn(g, fk, -1.9, .8, 0, .5); return g; }
  // ---- CADENA de eslabones (a lo largo de x, centrada), n eslabones
  function chain(par, n, m = steel2, r = .32) { const g = grp(0, 0, 0, par); const L = []; for (let i = 0; i < n; i++) { const l = mesh(new T.TorusGeometry(r, r * .3, 6, 14), m, (i - (n - 1) / 2) * r * 1.35, 0, 0, g); l.scale.set(1.45, 1, 1); l.rotation.x = i % 2 ? Math.PI / 2 : 0; L.push(l); } g.userData.L = L; return g; }
  function padlock(par, s = 1, txt = ['EMBARGO', '1962']) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.2, 1.8, .8, gold, 0, 0, 0, g); const sh = mesh(new T.TorusGeometry(.7, .18, 10, 20, Math.PI), steel2, 0, .9, 0, g); plane(2.0, 1.4, word(500, 350, txt, '#e0303f', '#ffffff', 120), 0, 0, .41, g); sph(.12, dark, 0, -.55, .42, g, 8); return g; }
  function lens(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); mesh(new T.TorusGeometry(1, .14, 10, 32), toon(0x2a2f52), 0, 0, 0, g); mesh(new T.CircleGeometry(.95, 32), basic({ color: 0xbfe8ff, transparent: true, opacity: .35, side: T.DoubleSide }), 0, 0, 0, g, false); cyl(.13, .16, 1.6, wood2, 0, -1.85, 0, g, 10); return g; }
  const crate = (par, x, y, z, s = 1, m = wood) => { const c = grp(x, y, z, par); box(.8 * s, .8 * s, .8 * s, m, 0, 0, 0, c); for (const q of [-1, 1]) box(.84 * s, .1 * s, .84 * s, wood2, 0, q * .3 * s, 0, c); return c; };
  const sign = (par, txt, bg, fg, w = 3, h = 1, x = 0, y = 0, z = 0, fs = 110) => { const g = grp(x, y, z, par); for (const q of [-1, 1]) cyl(.05, .05, h + 1.2, wood2, q * w * .4, (h + 1.2) / 2, -.05, g, 6); box(w + .1, h + .1, .1, wood2, 0, h / 2 + 1.0, -.07, g); plane(w, h, word(Math.round(w * 200), Math.round(h * 200), txt, bg, fg, fs), 0, h / 2 + 1.0, 0, g); return g; };
  const SK = [skT('#ff8f6b', '#ffc49a', '#fff0d6'), skT('#2fb3c6', '#a6e8e6', '#fff6dc'), skT('#ff9a5c', '#ffd08a', '#fff3d6'), skT('#7d8fb8', '#c3cde0', '#f4ece0'), skT('#ffb07a', '#ffe0b0', '#fff8e6'), skT('#3a2a5c', '#9a5a8a', '#ffb08a'), skT('#1d3a5c', '#3f6f9a', '#ffcf9a')];
  const lon0 = -81.6, lat0 = 23.7, SC = 3.0, X = (lo) => (lo - lon0) * SC, Z = (la) => -(la - lat0) * SC;
  const slabG = (par, rings, h, mat, y0 = 0) => { for (const r of rings) { if (r.length < 6) continue; const sh = new T.Shape(r.map(([a, b]) => new T.Vector2(X(a), -Z(b)))); const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); const m = mesh(g, mat, 0, y0, 0, par); m.castShadow = false; } };

  // ================= A. ESTRECHO (x=0): Cuba y Florida en relieve, cadena EMBARGO cruzando el estrecho con candado, buque cisterna de EE.UU. que pasa y descarga en La Habana
  const A = grp(0, 0, 0, scene); let tkA, chA, lockA, crA = [], foA, qA, eA, tA, s1A, s2A; const hx = X(-82.36), hz = Z(23.13); {
    foA = SEA(A); slabG(A, GEO.Cuba, .5, toon(0x7fbf5a)); slabG(A, GEO['United States of America'], .5, toon(0xe8c98f)); slabG(A, GEO['Bahamas'], .3, toon(0xf1dfa8));
    for (let i = 0; i < 14; i++) { const x = hx - 1.6 + (i % 7) * .5, z = hz + .5 + Math.floor(i / 7) * .55, h = .3 + (i * 37 % 5) * .12; box(.38, h, .38, toon([0xffd6c9, 0xbfe9e4, 0xfff0b8, 0xffb3a8][i % 4]), x, .5 + h / 2, z, A); }
    for (const [x, z, s, k] of [[hx - 2.6, hz + .9, .32, 0], [hx + 2.4, hz + 1.2, .3, 1], [hx + 3.2, hz + .7, .26, 0], [hx - 3.4, hz + 1.5, .3, 1], [X(-80.6), Z(25.6), .3, 0], [X(-80.3), Z(26.0), .28, 1]]) palm(A, x, z, s, k);
    plane(4.6, 1.0, word(920, 200, 'CUBA', null, '#ffffff', 170), hx + 4.5, .56, hz + 2.6, A, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(5.2, 1.0, word(1040, 200, 'FLORIDA (EE.UU.)', null, '#15202e', 150), X(-80.7), .56, Z(25.4), A, { transparent: true }).rotation.x = -Math.PI / 2;
    chA = grp(hx + .8, .55, (hz + Z(24.55)) / 2 - .3, A); const cl1 = chain(chA, 14), cl2 = chain(chA, 14); cl1.position.x = -3.05; cl2.position.x = 3.05; chA.userData.cl = [cl1, cl2];
    for (const q of [-1, 1]) for (const k of [0, 1, 2]) { const b = grp(q * (1.3 + k * 2.4), -.2, 0, chA); cyl(.28, .36, .8, red, 0, 0, 0, b, 12); sph(.22, white, 0, .5, 0, b, 10); }
    lockA = padlock(A, .55); lockA.position.set(hx + 2.2, 1.5, (hz + Z(24.55)) / 2 - .3);
    tkA = tanker(A, .55); eA = eagle2(tkA, .7); eA.position.set(1.2, .95, 0); eA.rotation.y = Math.PI / 2 - .6;
    for (let i = 0; i < 6; i++) crA.push(crate(A, 0, 0, 0, .55, [wood, toon(0x6fcf7f), toon(0xffb3a8)][i % 3]));
    tA = tocororo(A, .5); tA.position.set(hx - .6, .5, hz + .25); tA.rotation.y = -2.6;
    qA = plane(2.2, 2.2, qT, 0, 0, 0, A, { transparent: true });
    s1A = sign(A, '¿EMBARGO?', '#e0303f', '#ffffff', 3.2, 1.1, hx - 1.5, .5, hz - .2, 120); s2A = sign(A, '¿NEGOCIO?', '#2e9e57', '#ffffff', 3.2, 1.1, hx + 2.2, .5, hz + .3, 120); s1A.rotation.y = .25; s2A.rotation.y = -.25;
    anchor('tk', tkA, 0, 2.2, 0); anchor('lock', lockA, 0, 1.4, 0); anchor('hav', A, hx, 1.2, hz); anchor('toc', tA, 0, 2.8, 0); }

  // ================= B. RÉCORD (x=500): barras de fajos de billetes ENE 65 · AGO 202 · SEP 220 (millones) + pila total y moño RÉCORD
  const B = grp(500, 0, 0, scene); let barsB = [], ribB, eB, labB = []; {
    const fl = mesh(new T.PlaneGeometry(140, 140), lam(0x6fd0c8), 0, 0, -10, B); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const st = box(9.5, .4, 4.6, toon(0xfff4dc), 0, .2, -1, B); const geo = new T.BoxGeometry(1.5, .2, .8);
    [65, 202, 220].forEach((v, i) => { const n = Math.round(v / 10), im = new T.InstancedMesh(geo, bill, n); im.frustumCulled = false; im.castShadow = true; B.add(im); const x = -3 + i * 3; barsB.push({ im, n, x }); for (let k = 0; k < n; k++) { const d = new T.Object3D(); d.position.set(x, -5, -1); d.updateMatrix(); im.setMatrixAt(k, d.matrix); }
      labB.push(plane(2.6, 1.0, word(520, 200, ['ENE', 'AGO', 'SEP'][i], '#15202e', '#ffffff', 130), x, .65, 1.35, B)); labB[i].rotation.x = -.5;
      const tg = plane(2.6, .95, word(520, 190, `US$ ${v} M`, null, '#15202e', 120), x, 0, -1, B, { transparent: true }); barsB[i].tg = tg; });
    const bandT = ctex(128, 64, (x) => { x.fillStyle = '#fff4dc'; x.fillRect(0, 0, 128, 64); x.fillStyle = '#2e9e57'; x.fillRect(54, 0, 20, 64); });
    ribB = grp(4.3, 0, 1.0, B); { sph(.9, gold, 0, 0, 0, ribB, 20).scale.set(1, 1, .3); for (const q of [-1, 1]) { const tl = box(.45, 1.3, .1, red, q * .35, -1.1, 0, ribB); tl.rotation.z = q * .3; } plane(1.5, .7, word(300, 140, 'RÉCORD', null, '#15202e', 110), 0, 0, .3, ribB, { transparent: true }); }
    eB = eagle2(B, 1.1); eB.position.set(-6.2, .4, 1.2); eB.rotation.y = .6; flagOn(B, 'US', -7.6, 0, -2.6, 1.1); flagOn(B, 'CU', 7.0, 0, -2.6, 1.1);
    anchor('b0', B, -3, 1.5, -1); anchor('b2', B, 3, 5.5, -1); anchor('rib', ribB, 0, 1, 0); }

  // ================= C. COMBUSTIBLE (x=1000): buque cisterna amarrado, manguera, barriles que ruedan por una cinta hasta 3 tanques, almanaque "1 DÍA"
  const C = grp(1000, 0, 0, scene); let tkC, barC, calC, hoseC, foC, numC; {
    foC = SEA(C, 0x2bb3b8); const dock = box(30, 1, 12, toon(0xd9cdb4), 0, .2, -8, C); dock.castShadow = false; box(30, .2, .4, toon(0xa89a7c), 0, .75, -2.1, C);
    tkC = tanker(C, 1.15); tkC.position.set(-3.5, .1, 1.0);
    hoseC = mesh(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(-2.8, 1.6, 1.0), new T.Vector3(-2.4, 2.6, -.5), new T.Vector3(-1.6, 1.3, -2.6)]), 20, .12, 8), org, 0, 0, 0, C);
    for (let i = 0; i < 3; i++) { const tk = grp(2.2 + i * 2.6, .7, -6.2, C); cyl(1.1, 1.1, 2.4, white, 0, 1.2, 0, tk, 22); cyl(1.15, 1.15, .1, steel2, 0, 2.45, 0, tk, 22); for (let k = 0; k < 3; k++) box(.08, 2.4, .08, steel2, Math.cos(k * 2.1) * 1.12, 1.2, Math.sin(k * 2.1) * 1.12, tk); }
    box(12, .15, 1.0, dark, 3, .85, -3.2, C); const geo = new T.CylinderGeometry(.28, .28, .7, 14); barC = new T.InstancedMesh(geo, org, 30); barC.frustumCulled = false; barC.castShadow = true; C.add(barC);
    calC = grp(7, .7, -2.6, C); box(2.6, 3.0, .2, white, 0, 2.0, 0, calC); for (const q of [-1, 1]) cyl(.06, .06, 1.2, steel2, q * .9, .5, 0, calC, 6); plane(2.4, .7, word(500, 150, 'CADA DÍA', '#e0303f', '#ffffff', 96), 0, 3.1, .11, calC); plane(2.4, 2.0, word(500, 420, ['15.000', 'BARRILES'], '#ffffff', '#15202e', 140), 0, 1.7, .11, calC);
    anchor('tkC', tkC, 0, 2.4, 0); anchor('tanks', C, 4.8, 3.6, -6.2); anchor('calC', calC, 0, 3.7, 0); }

  // ================= D. MÉXICO (x=1500): barrera roja de SANCIONES que sube del mar; el carguero mexicano se achica (−97 %) y da la vuelta; barra 100 → 3
  const D = grp(1500, 0, 0, scene); let mxD, barD, wallD, foD, tkD, labD; {
    foD = SEA(D, 0x3aa6c4); for (let i = 0; i < 5; i++) { const h = 3 + i % 3, m = mesh(new T.ConeGeometry(h * 1.6, h, 7), toon(0xc9a06a), -30 + i * 14, h / 2 - .5, -40, D, false); }
    wallD = grp(0, 0, -1.5, D); for (let i = 0; i < 11; i++) { const b = grp(-10 + i * 2, 0, 0, wallD); cyl(.35, .45, 1.2, red, 0, .4, 0, b, 12); box(1.7, .7, .1, i % 2 ? white : red, 1, 1.0, 0, b); }
    plane(5, 1.1, word(1000, 220, 'SANCIONES', '#e0303f', '#ffffff', 170), 0, 2.4, 0, wallD);
    mxD = freighter(D, 1.2); mxD.position.set(-4, .1, 3);
    tkD = tanker(D, .8); tkD.position.set(-12, .1, -5.5);
    barD = grp(2.6, 0, .9, D); { box(1.4, .2, 1.4, dark, 0, .1, 0, barD); barD.userData.col = box(.9, 1, .9, toon(0x0b6b3a), 0, 0, 0, barD); }
    labD = plane(2.8, 1.0, word(560, 200, 'VENTAS DE MÉXICO', null, '#15202e', 86), 2.6, .3, 2.4, D, { transparent: true }); labD.rotation.x = -.6;
    anchor('mx', mxD, 0, 2.0, 0); anchor('barD', barD, 0, 1.0, 0); anchor('wall', wallD, 0, 3.2, 0); }

  // ================= E. LICENCIA (x=2000): documento gigante LICENCIA con sello SOLO SECTOR PRIVADO; carrito con cajas que pasa por el hueco de la cadena hasta la tiendita MIPYME del tocororo
  const E = grp(2000, 0, 0, scene); let docE, stE, cartE, tE, chE; {
    const fl = mesh(new T.PlaneGeometry(140, 140), lam(0xf3d9a8), 0, 0, -10, E); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    docE = grp(-3.2, 0, -2, E); box(4.2, 5.4, .15, cream, 0, 3.1, 0, docE); plane(4.0, 5.2, ctex(400, 520, (x, w, h) => { x.fillStyle = '#fff8e6'; x.fillRect(0, 0, w, h); x.strokeStyle = '#2a3f78'; x.lineWidth = 10; x.strokeRect(12, 12, w - 24, h - 24); x.fillStyle = '#2a3f78'; x.textAlign = 'center'; x.font = `400 70px ${FF}`; x.fillText('LICENCIA', w / 2, 100); x.font = `400 30px ${FF}`; x.fillText('DEPTO. DE COMERCIO · EE.UU.', w / 2, 145); x.fillStyle = '#b8c0d0'; for (let i = 0; i < 7; i++) x.fillRect(50, 185 + i * 34, i % 3 === 2 ? 180 : 300, 12); }), 0, 3.1, .09, docE);
    stE = plane(3.6, 1.7, stampT('SOLO', 'SECTOR PRIVADO', '#2e9e57'), 0, 0, 0, E, { transparent: true });
    chE = grp(1.5, .45, 0, E); const c1 = chain(chE, 8), c2 = chain(chE, 8); c1.position.z = -4.2; c2.position.z = 4.2; c1.rotation.y = c2.rotation.y = Math.PI / 2; c2.visible = false; chE.userData.cl = [c1, c2];
    const shop = grp(5.4, 0, -1.6, E); box(3.4, 2.4, 2.4, toon(0xffb3a8), 0, 1.2, 0, shop); box(3.7, .25, 2.8, toon(0x2fc6c0), 0, 2.5, .1, shop); for (let i = 0; i < 6; i++) { const aw = box(.6, .08, 1.0, i % 2 ? white : toon(0x2fc6c0), -1.5 + i * .6, 2.3, 1.6, shop); aw.rotation.x = .4; } box(1.0, 1.5, .1, wood2, 0, .75, 1.21, shop); plane(3.0, .6, word(600, 120, 'MIPYME', '#15202e', '#fff4dc', 96), 0, 3.0, .2, shop);
    tE = tocororo(E, .85); tE.position.set(4.4, 0, .4); tE.rotation.y = -.6; flagOn(E, 'CU', 7.6, 0, -.6, .9);
    cartE = grp(0, 0, 1.2, E); box(1.6, .2, 1.0, toon(0x2a3f78), 0, .45, 0, cartE); for (const q of [-1, 1]) for (const r of [-1, 1]) { const w = cyl(.18, .18, .1, dark, q * .6, .18, r * .5, cartE, 12); w.rotation.x = Math.PI / 2; } crate(cartE, -.35, .95, 0, .7); crate(cartE, .35, .95, 0, .7, toon(0x6fcf7f)); flagOn(cartE, 'US', -.8, .5, -.4, .3);
    anchor('doc', docE, 0, 5.8, 0); anchor('cart', cartE, 0, 1.6, 0); anchor('shop', shop, 0, 3.4, 0); anchor('tE', tE, 0, 2.6, 0); }

  // ================= F. POSTURAS (x=2500): águila en un atril con cartel MAYOR PRIVATIZACIÓN | casas de La Habana que se apagan y el tocororo con cartel CULPA: EMBARGO
  const F = grp(2500, 0, 0, scene); let eF, sgF, tF, winF = [], sg2F; {
    const fl = mesh(new T.PlaneGeometry(40, 140), lam(0xbfe3ea), -12, 0, -10, F); fl.rotation.x = -Math.PI / 2; const fl2 = mesh(new T.PlaneGeometry(40, 140), lam(0xf0c9a0), 28, 0, -10, F); fl2.rotation.x = -Math.PI / 2; box(.3, .5, 60, white, 8, .25, -10, F);
    const pod = grp(-4, 0, 0, F); box(2.2, 1.4, 1.2, navy, 0, .7, 0, pod); box(2.4, .15, 1.4, gold, 0, 1.45, 0, pod); eF = eagle2(F, 1.15); eF.position.set(-4, 1.5, -.2); eF.rotation.y = .25; flagOn(F, 'US', -7.2, 0, -1.5, 1.1);
    sgF = sign(F, ['LA MAYOR', 'PRIVATIZACIÓN'], '#2a3f78', '#ffffff', 3.6, 1.6, -4, 2.2, -2.2, 110);
    for (let i = 0; i < 5; i++) { const x = 10 + i * 1.9, h = 2.2 + (i * 37 % 4) * .4; box(1.7, h, 1.6, toon([0xffd6c9, 0xbfe9e4, 0xfff0b8, 0xffb3a8, 0xd6c9ff][i]), x, h / 2, -2.2, F); box(1.8, .15, 1.7, toon(0xa9683a), x, h + .05, -2.2, F); for (let r = 0; r < 2; r++) for (const q of [-.45, .45]) { const w = box(.4, .45, .05, basic({ color: 0xffe27a }), x + q, h * .35 + r * h * .35, -1.38, F); winF.push(w); } }
    tF = tocororo(F, 1.0); tF.position.set(12.5, 0, .8); tF.rotation.y = -.4; flagOn(F, 'CU', 16, 0, -.4, 1.1);
    sg2F = sign(F, ['CULPA:', 'EL EMBARGO'], '#e0303f', '#ffffff', 3.0, 1.5, 14.6, 0, .6, 110);
    anchor('eF', eF, 0, 2.6, 0); anchor('tF', tF, 0, 2.8, 0); anchor('cityF', F, 13.5, 3.5, -2.2); }

  // ================= G. GIRO (x=3000): caño del buque a 3 tanques gigantes con bandera de Cuba y cartel ESTADO; camión cisterna DISTRIBUCIÓN; lupa de un búho con sombrero vaquero (Texas)
  const G = grp(3000, 0, 0, scene); let lnG, trG, owlG, tkG, foG, stG; {
    foG = SEA(G, 0x2a8fa6); const dock = box(40, 1, 14, toon(0xc9c2b4), 4, .2, -9, G); dock.castShadow = false;
    tkG = tanker(G, .9); tkG.position.set(-6, .1, 1.6);
    for (let i = 0; i < 3; i++) { const tk = grp(-1 + i * 3.2, .7, -6, G); cyl(1.4, 1.4, 3.2, white, 0, 1.6, 0, tk, 24); cyl(1.45, 1.45, .12, steel2, 0, 3.25, 0, tk, 24); const f = plane(1.8, 1.0, FL.CU, 0, 1.9, 1.42, tk); }
    plane(4.4, 1.0, word(1000, 220, 'DEL ESTADO', '#d02a3c', '#ffffff', 170), 2.2, 4.25, -4.5, G);
    const pip = cyl(.14, .14, 9, org, -2, 1.1, -3, G, 8); pip.rotation.z = Math.PI / 2;
    trG = grp(0, .7, -1.2, G); { box(1.3, 1.2, 1.3, red, 1.6, .85, 0, trG); box(.6, .5, 1.25, glass, 2.0, 1.1, 0, trG); const tc = cyl(.6, .6, 2.6, steel, -.4, 1.0, 0, trG, 18); tc.rotation.z = Math.PI / 2; for (const x of [-1.2, .2, 1.6]) for (const q of [-1, 1]) { const w = cyl(.3, .3, .2, dark, x, .3, q * .6, trG, 12); w.rotation.x = Math.PI / 2; } plane(2.6, .5, word(640, 120, 'DISTRIBUCIÓN', null, '#15202e', 96), -.4, 1.0, .62, trG, { transparent: true }); flagOn(trG, 'CU', -1.6, 1.5, 0, .35); }
    owlG = grp(5.5, .7, 1.8, G); { const b = sph(.8, toon(0x9a6a3e), 0, 1.0, 0, owlG, 18); b.scale.set(1, 1.15, .9); sph(.55, toon(0xe8cfa0), 0, .9, .4, owlG, 14).scale.set(1, 1.1, .5); for (const q of [-1, 1]) { sph(.28, white, q * .3, 1.55, .55, owlG, 12); sph(.13, ink, q * .3, 1.55, .78, owlG, 10); } const bk = mesh(new T.ConeGeometry(.1, .3, 8), mus, 0, 1.35, .75, owlG); bk.rotation.x = Math.PI / 2 + .4; const hat = grp(0, 2.15, 0, owlG); cyl(1.0, 1.0, .08, toon(0xb07a3a), 0, 0, 0, hat, 22); cyl(.45, .55, .55, toon(0xb07a3a), 0, .3, 0, hat, 16); cyl(.56, .56, .1, toon(0x6d4326), 0, .1, 0, hat, 16); }
    lnG = lens(G, 1.1); stG = plane(4.4, 2.0, stampT('¿PRIVADO?', 'EL GOBIERNO PARTICIPA', '#e0303f'), 0, 0, 0, G, { transparent: true });
    plane(3.0, .7, word(720, 160, 'UNIV. DE TEXAS', '#bf5700', '#ffffff', 96), 7.6, 3.6, 1.0, G).rotation.y = -.35;
    anchor('tanksG', G, 2.2, 4.2, -6); anchor('owl', owlG, 0, 2.6, 0); anchor('truck', trG, 0, 2.0, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const dropIn = (o, t, t0, y1, y0 = y1 + 7, d = .3) => { const u = t - t0; o.visible = u > 0; o.position.y = mix(y0, y1, cl(u / d) ** 2) + .15 * land(u - d); return u; };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) { foam(foA, t); const fin = t > P.q; const u = fin ? 1 : pr(t, P.open - .9, P.dock);
      // ruta: desde Florida (arriba) hacia La Habana, cruzando el hueco de la cadena
      const zc = chA.position.z, xs = hx + .8; tkA.position.set(xs + .3 * Math.sin(u * 3), .12 + .04 * Math.sin(t * 2.4), mix(Z(24.4), hz - .9, ease(u))); tkA.rotation.y = -Math.PI / 2 + .12 * Math.sin(u * 3); tkA.rotation.z = .03 * Math.sin(t * 1.9);
      const op = ease(pr(t, P.open - .2, P.open + .5)); chA.userData.cl[0].position.x = -3.05 - 1.4 * op; chA.userData.cl[1].position.x = 3.05 + 1.4 * op; chA.children.filter((c) => !c.userData.L).forEach((b) => { b.position.x = Math.sign(b.position.x) * (Math.abs(b.userData.x0 ??= Math.abs(b.position.x)) + 1.4 * op); b.position.y = -.2 + .08 * Math.sin(t * 2 + b.userData.x0); }); chA.userData.cl.forEach((c) => c.userData.L.forEach((l, i) => { l.position.y = .06 * Math.sin(t * 2 + i); }));
      lockA.position.y = 1.5 + .12 * Math.sin(t * 1.7) + .35 * land(t - P.open); lockA.rotation.z = .12 * Math.sin(t * 1.3) * (1 - op * .5);
      crA.forEach((c, i) => { const q = pr(t, P.dock + i * .22, P.dock + .5 + i * .22); c.visible = q > 0; c.position.set(xs - 1.0 + (i % 3) * .5 + mix(0, 0, q), .5 + .3 + Math.floor(i / 3) * .42 + 1.5 * Math.sin(q * Math.PI) * (q < 1 ? 1 : 0), hz - .2 + mix(-.8, 0, q) - (i % 2) * .3); c.rotation.y = q * 3; });
      eAnim(eA, t, { up: t > P.prov && t < P.prov + 1.4 ? 1 : .3, cheer: t > P.prov ? 1 : 0, look: -.4 });
      tAnim(tA, t, { wow: t > P.prov ? 1 : 0, up: t > P.dock + .5 ? .6 : 0, look: .6, jump: t > P.dock + .5 && t < P.dock + 1.6 });
      qA.visible = fin; qA.position.set(hx + .8, 3.0 + .2 * Math.sin(t * 3), hz - .6); qA.lookAt(cam.position); qA.scale.setScalar(.75 * Math.max(.01, damp(t - P.q, 10, 4)));
      for (const [s, k] of [[s1A, P.q1], [s2A, P.q2]]) { s.visible = t > k; s.scale.setScalar(.45 * Math.max(.01, damp(t - k, 11, 5))); s.rotation.z = .05 * Math.sin(t * 4 + k); } }
    if (B.visible) { barsB.forEach((b, i) => { const t0 = P.bars[i]; let top = .4; for (let k = 0; k < b.n; k++) { const q = cl((t - t0 - k * .045) / .25); const d = new T.Object3D(); d.position.set(b.x + .05 * Math.sin(k * 1.7), q > 0 ? .5 + k * .21 + 3 * (1 - q) ** 2 : -5, -1 + .04 * Math.cos(k)); d.rotation.y = .1 * Math.sin(k * 2.3); d.updateMatrix(); b.im.setMatrixAt(k, d.matrix); if (q > 0) top = .5 + k * .21; } b.im.instanceMatrix.needsUpdate = true; b.tg.visible = t > t0 + .2; b.tg.position.set(b.x, top + .9, -1); b.tg.lookAt(cam.position); });
      ribB.visible = t > P.rec; ribB.scale.setScalar(Math.max(.01, damp(t - P.rec, 11, 5))); ribB.position.y = 6.5 + .15 * Math.sin(t * 3); ribB.rotation.y = -.4 + .15 * Math.sin(t * 2); eAnim(eB, t, { up: t > P.rec ? 1 : .3, cheer: t > P.rec ? 1 : 0, look: .4, jump: t > P.rec && t < P.rec + 1.5 }); }
    if (C.visible) { foam(foC, t); tkC.position.y = .1 + .05 * Math.sin(t * 2); for (let i = 0; i < 30; i++) { const q = ((t - P.fuel) * .45 + i / 30) % 1, d = new T.Object3D(); const on = t > P.fuel; d.position.set(on ? -2.8 + q * 12 : -50, 1.25, -3.2); d.rotation.set(Math.PI / 2, 0, -q * 30); d.updateMatrix(); barC.setMatrixAt(i, d.matrix); } barC.instanceMatrix.needsUpdate = true;
      hoseC.scale.setScalar(1 + .03 * Math.sin(t * 9)); calC.visible = t > P.dia; calC.scale.setScalar(Math.max(.01, damp(t - P.dia, 11, 5))); }
    if (D.visible) { foam(foD, t); const wu = ease(pr(t, P.wall - .1, P.wall + .5)); wallD.position.y = mix(-3.5, 0, wu) + .1 * land(t - P.wall - .5);
      const mu = ease(pr(t, P.mx, P.mx + 1.3)); mxD.scale.setScalar(1.2 * mix(1, .22, mu)); mxD.position.set(-3 + 1.6 * pr(t, -1, P.wall) - mu * .6, .1 + .04 * Math.sin(t * 2.2), 3 - mu * .8); mxD.rotation.y = mu * Math.PI * .8;
      tkD.position.x = mix(-14, 14, pr(t, P.wall - 1.5, P.mx + 3.5)); tkD.position.y = .1 + .05 * Math.sin(t * 2);
      const h = mix(2.4, .1, ease(pr(t, P.mx, P.mx + 1.0))); barD.userData.col.scale.y = h; barD.userData.col.position.y = .2 + h / 2; }
    if (E.visible) { const su = dropIn(stE, t, P.lic, 3.1, 9); stE.position.set(-3.2, stE.position.y, -1.5); stE.scale.setScalar(Math.max(.01, mix(1.6, 1, cl(su / .3)))); stE.lookAt(cam.position);
      const op = ease(pr(t, P.gap - .2, P.gap + .4)); chE.userData.cl[0].position.z = -4.2 - 1.0 * op; chE.userData.cl[1].position.z = 4.2 + 1.0 * op; chE.userData.cl.forEach((c) => c.userData.L.forEach((l, i) => { l.position.y = .05 * Math.sin(t * 2 + i); }));
      const cu = ease(pr(t, P.gap, P.gap + 1.8)); cartE.position.x = mix(-1.5, 3.4, cu); cartE.position.y = .04 * hop(t, 9) * (cu > 0 && cu < 1 ? 1 : 0); tAnim(tE, t, { up: cu > .8 ? 1 : 0, wow: cu > .5 ? 1 : 0, look: -.6, jump: cu > .9 && t < P.gap + 3 }); }
    if (F.visible) { eAnim(eF, t, { up: t > P.priv && t < P.priv + 1.2 ? 1 : .35, cheer: t > P.priv ? .6 : 0, look: .3 }); sgF.visible = t > P.priv; sgF.scale.setScalar(Math.max(.01, damp(t - P.priv, 11, 5)));
      const off = t > P.dark; winF.forEach((w, i) => { w.material.color.set(off && (Math.sin(t * 14 + i * 2.1) > -.6 || t > P.dark + .6) ? 0x2a2f36 : 0xffe27a); }); sg2F.visible = t > P.blame; sg2F.scale.setScalar(Math.max(.01, damp(t - P.blame, 11, 5)));
      tAnim(tF, t, { angry: t > P.blame, shake: t > P.blame, wow: off && t < P.blame, look: off ? -.4 : .4, cross: t > P.blame + .6 }); }
    if (G.visible) { foam(foG, t); tkG.position.y = .1 + .05 * Math.sin(t * 2); const lu = ease(pr(t, P.exp - .2, P.tanks)); lnG.position.set(mix(2.4, 1.0, lu), mix(3.0, 2.8, lu) + .12 * Math.sin(t * 3), mix(-1.0, -3.2, lu)); lnG.lookAt(cam.position);
      trG.position.x = mix(-2, 9, ease(pr(t, P.dist, P.dist + 2.2))); stG.visible = t > P.stG; stG.position.set(4.2, mix(8, 2.3, cl((t - P.stG) / .25) ** 2) + .15 * land(t - P.stG - .25), -3.8); stG.scale.setScalar(Math.max(.01, mix(1.4, .9, cl((t - P.stG) / .25)))); stG.lookAt(cam.position);
      owlG.position.y = .7 + .2 * hop(t, 5) * (t > P.exp && t < P.exp + 1 ? 1 : 0); owlG.rotation.y = -.6 + .15 * Math.sin(t * 2); }
  } };
}
