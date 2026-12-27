// EE.UU. vs. Colombia (reel 27/12/2026): dos versiones de la misma lancha cerca de Malpelo (18/12/2026). Siete decorados (x = 0..3000, se elige por la x de la mira):
//  GANCHO (0): tres náufragos con chaleco sobre un casco dado vuelta; a la izquierda un DRON con el águila y láser rojo (ataque); a la derecha un buque mercante que tira un SALVAVIDAS (rescate). Cierre: carteles ¿ATAQUE? / ¿RESCATE?
//  MAPA (500): Colombia, Ecuador y Panamá en relieve (Natural Earth), isla Malpelo con piqueros, alfiler del rescate y ruta punteada a Tumaco
//  EE.UU. (1000): lancha de bajo perfil, dron con el águila, impacto (bola de fuego + columna de agua), casco partido y tres sobrevivientes
//  COLOMBIA (1500): tormenta (lluvia instanciada, rayos, olas que se mueven), panga pesquera que se da vuelta, cóndor con gorra de la Armada en una lancha patrullera
//  RESCATE (2000): buque mercante POLAR CHILE con salvavidas y soga; muelle de Tumaco con palafitos y palmeras
//  CONTEO (2500): 72 lanchas instanciadas que se ponen rojas una por una
//  POSTURAS (3000): águila en atril GUERRA A LOS CARTELES | balanza de la justicia con martillo y críticos con cartel ¿ES ILEGAL?
// Reusables nuevos: drone(), lowboat() lancha de bajo perfil, panga() lancha pesquera con motor fuera de borda, castaway() náufrago con chaleco, lifebuoy(), merchant() buque mercante, boom() explosión, rain(), balance().
import { GEO } from './_sudamerica.js';
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, 3, 12, 0, 1, 0]] }, p);
  for (const k of ['ataco', 'resc', 'malp', 'hit', 'sob', 'naufr', 'merc', 'enc', 'tum', 'setn', 'muer', 'gue', 'ileg', 'crit', 'q1', 'q2', 'S5']) if (P[k] === undefined) P[k] = N;
  cam.fov = 52; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const hemi = new T.HemisphereLight(0xf4fbff, 0x6a7a8a, 1.5); scene.add(hemi); const sun = new T.DirectionalLight(0xfff2dc, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 150; } scene.add(sun, sun.target);
  // paleta "Pacífico y bengala": azul pizarra, verde manglar, naranja salvavidas, amarillo Colombia, rojo bengala, espuma
  const ink = toon(0x141c2b), white = toon(0xffffff), cream = toon(0xfff4dc), gray = toon(0x8f9aa8), gray2 = toon(0x5d6876), dark = toon(0x2a2f36), navy = toon(0x22345e), red = toon(0xe23a2e), org = toon(0xff7a1a), yel = toon(0xffcf1f), blue = toon(0x2f6fd0), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), gold = toon(0xf2b134), skin = toon(0xc98d62), skin2 = toon(0x8a5a3c), mang = toon(0x2f8a5a), mang2 = toon(0x1f6a45), straw = toon(0xe8c770), steel = toon(0xcfd6e0), blk = toon(0x22222a), pinkS = toon(0xd98a80), tq = toon(0x24b3a8);
  const FL = {
    US: ctex(285, 150, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8202f'; x.fillRect(0, i * 150 / 13, 285, 150 / 13 + .5); } x.fillStyle = '#23336f'; x.fillRect(0, 0, 114, 81); x.fillStyle = '#fff'; for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) { x.beginPath(); x.arc(10 + c * 18.5 + (r % 2) * 9, 9 + r * 15.5, 3, 0, 7); x.fill(); } }),
    CO: ctex(300, 200, (x, w, h) => { x.fillStyle = '#fcd116'; x.fillRect(0, 0, w, 100); x.fillStyle = '#003893'; x.fillRect(0, 100, w, 50); x.fillStyle = '#ce1126'; x.fillRect(0, 150, w, 50); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.1, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = (s, c) => ctex(640, 300, (x) => { x.fillStyle = c; x.beginPath(); x.roundRect(10, 10, 620, 280, 60); x.fill(); x.lineWidth = 16; x.strokeStyle = '#141c2b'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 150px ${FF}`; x.fillText(s, 320, 205, 580); });
  // ---- MAR con olas (malla que se mueve) + espuma
  function SEA(par, c = 0x2a7fa8, amp = .06, big = false) { const g = new T.PlaneGeometry(160, 120, big ? 90 : 40, big ? 70 : 30); g.rotateX(-Math.PI / 2); const m = mesh(g, lam(c, { flatShading: true }), 0, 0, -20, par, false); m.receiveShadow = true; const fo = []; for (let i = 0; i < 40; i++) { const f = box(1.2, .02, .08, basic({ color: 0xe6fffb }), -30 + (i * 7.3) % 60, .05, -8 + (i * 3.7) % 24, par); f.castShadow = false; fo.push(f); } return { m, fo, amp, base: g.attributes.position.array.slice() }; }
  const seaT = (S, t) => { const a = S.m.geometry.attributes.position, b = S.base; for (let i = 0; i < a.count; i++) { const x = b[i * 3], z = b[i * 3 + 2]; a.setY(i, S.amp * (Math.sin(x * .55 + t * 1.6) + Math.cos(z * .7 - t * 1.3) + .5 * Math.sin((x + z) * 1.3 + t * 2.4))); } a.needsUpdate = true; S.m.geometry.computeVertexNormals(); S.fo.forEach((f, i) => { f.position.x = -30 + ((i * 7.3 + t * .8) % 60); f.scale.x = .6 + .4 * Math.sin(t * 2 + i); f.position.y = .05 + S.amp * 1.2; }); };
  const bob = (o, t, k = 0, y0 = 0, a = 1) => { o.position.y = y0 + .08 * a * Math.sin(t * 1.9 + k); o.rotation.z = .05 * a * Math.sin(t * 1.5 + k); o.rotation.x = .04 * a * Math.cos(t * 1.3 + k); };
  // ---- ÁGUILA (EE.UU.) con gorra militar verde; mira a +z
  const oli = toon(0x5f6b34), oli2 = toon(0x434c24), beakM = toon(0xffb21f), feath = toon(0x5a3a26);
  function eagle2(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = sph(.55, feath, 0, .95, 0, g, 20); bd.scale.set(1, 1.2, .9); const be = sph(.4, toon(0x7a5338), 0, .85, .2, g, 14); be.scale.set(1, 1.2, .6);
    for (const q of [-1, 1]) cyl(.07, .07, .4, beakM, q * .22, .2, .05, g, 8);
    const h = grp(0, 1.75, .05, g); sph(.42, white, 0, 0, 0, h, 20).scale.set(1, .95, .95); const bk = mesh(new T.ConeGeometry(.15, .42, 12), beakM, 0, -.08, .45, h); bk.rotation.x = Math.PI / 2 + .35;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .08, .34, h); sph(.08, toon(0xfff2c0), 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); const br = box(.2, .05, .05, ink, q * .17, .2, .36, h); br.rotation.z = -q * .35; }
    const cap = grp(0, .26, 0, h); mesh(new T.SphereGeometry(.43, 20, 10, 0, 6.2832, 0, 1.4), oli, 0, 0, 0, cap); const vz = cyl(.32, .32, .05, oli2, 0, .03, .32, cap, 18); vz.scale.set(1, 1, .7); box(.16, .16, .03, gold, 0, .22, .38, cap);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .55, 1.3, 0, g); const w = sph(.5, feath, 0, -.35, 0, a, 14); w.scale.set(.32, 1, .7); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.25, 2.5, o.up || 0) + .3 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.point || 0) * 1.3 * (i ? 1 : 0); }); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.6); u.h.rotation.z = .06 * Math.sin(t * 2.4); };
  // ---- CÓNDOR (Colombia) con gorra blanca de la Armada; mira a +z
  function condor(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const bd = grp(0, 0, 0, g); u.bd = bd;
    const b = sph(.62, blk, 0, .85, 0, bd, 22); b.scale.set(.95, 1.1, .9); const be = sph(.42, toon(0x3a3a46), 0, .72, .3, bd, 16); be.scale.set(.9, 1.1, .5);
    const col = mesh(new T.TorusGeometry(.3, .14, 10, 22), white, 0, 1.42, 0, bd); col.rotation.x = Math.PI / 2; col.scale.set(1, 1, 1.4);
    const h = grp(0, 1.72, .05, bd); u.h = h; sph(.28, pinkS, 0, 0, 0, h, 16);
    const bk = mesh(new T.ConeGeometry(.1, .32, 10), toon(0xe9d9b0), 0, -.04, .34, h); bk.rotation.x = Math.PI / 2; sph(.06, toon(0xe9d9b0), 0, -.12, .48, h, 8);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .14, .08, .2, h); sph(.075, white, 0, 0, 0, e, 10); sph(.042, ink, 0, 0, .04, e, 8); u.eyes.push(e); }
    const cap = grp(0, .2, -.02, h); cyl(.3, .27, .16, white, 0, .05, 0, cap, 18); cyl(.36, .36, .05, white, 0, .15, 0, cap, 18); const vz = cyl(.24, .24, .04, ink, 0, -.01, .2, cap, 14); vz.scale.set(1, 1, .6); box(.12, .1, .02, gold, 0, .07, .29, cap);
    u.wings = [-1, 1].map((q) => { const w = grp(q * .55, 1.15, 0, bd); const f = sph(.5, blk, q * .06, -.4, -.05, w, 14); f.scale.set(.22, 1.0, .7); const tw = sph(.3, white, q * .08, -.78, -.15, w, 10); tw.scale.set(.2, .7, .9); return w; });
    box(.5, .12, .6, blk, 0, .4, -.6, bd).rotation.x = .5;
    for (const q of [-1, 1]) { cyl(.05, .05, .3, toon(0x9a8a7a), q * .22, .15, .05, g, 6); }
    g.userData = u; return g;
  }
  const cAnim = (g, t, o = {}) => { const u = g.userData; u.bd.position.y = .02 * Math.sin(t * 3) + (o.jump ? .25 * hop(t, 8) : 0); u.wings.forEach((w, i) => { const q = i ? 1 : -1; w.rotation.z = q * ((o.open || 0) * 1.3 + (o.flap || 0) * .6 * Math.abs(Math.sin(t * 14))); }); u.h.rotation.y = (o.look || 0) + .12 * Math.sin(t * 1.5); const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  // ---- NÁUFRAGO de juguete con chaleco naranja (personaje inventado); mira a +z
  function castaway(par, shirt, s = 1, hat = true, vest = true) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = grp(0, 0, 0, g);
    mesh(new T.CapsuleGeometry(.36, .62, 6, 16), toon(shirt), 0, .78, 0, bd); if (vest) { cyl(.42, .4, .62, org, 0, .92, 0, bd, 18); for (const q of [-1, 1]) box(.06, .62, .02, toon(0xf4f4f4), q * .16, .92, .41, bd); box(.86, .06, .86, toon(0xf4f4f4), 0, 1.05, 0, bd); }
    const h = grp(0, 1.62, 0, bd); sph(.34, skin, 0, 0, 0, h, 16); for (const q of [-1, 1]) sph(.05, ink, q * .13, -.01, .31, h, 8); const mo = mesh(new T.TorusGeometry(.09, .03, 6, 10, Math.PI), wood2, 0, -.12, .3, h); mo.rotation.z = Math.PI;
    if (hat) { cyl(.6, .6, .04, straw, 0, .2, 0, h, 22); cyl(.3, .35, .25, straw, 0, .32, 0, h, 16); cyl(.355, .355, .06, red, 0, .24, 0, h, 16); }
    const ar = [-1, 1].map((q) => { const a = grp(q * .4, 1.15, 0, bd); mesh(new T.CapsuleGeometry(.1, .46, 4, 10), toon(shirt), 0, -.3, 0, a); sph(.12, skin, 0, -.62, 0, a, 10); return a; });
    g.userData = { bd, h, ar, mo }; return g; }
  const pAnim = (g, t, o = {}) => { const u = g.userData, k = o.k || 0; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (o.wave ? (i === (o.hand || 0) ? 2.6 + .45 * Math.sin(t * 12 + k) : .3) : o.up ? 2.7 + .2 * Math.sin(t * 9 + i) : .25 + .05 * Math.sin(t * 2 + k)); }); u.h.rotation.y = (o.look || 0) + .15 * Math.sin(t * 1.7 + k); u.bd.position.y = (o.jump ? .25 * hop(t + k, 7) : 0); u.mo.rotation.z = o.sad ? 0 : Math.PI; };
  // ---- DRON (tipo MQ-9, de juguete) mira a +x: fuselaje, alas largas, cola en V, hélice atrás, cámara y luz roja
  function drone(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const f = mesh(new T.CapsuleGeometry(.32, 2.6, 8, 16), gray, 0, 0, 0, g); f.rotation.z = Math.PI / 2; const nose = sph(.42, gray, 1.2, .1, 0, g, 16); nose.scale.set(1.2, .9, .9);
    box(.7, .07, 6.4, gray2, -.1, .05, 0, g); for (const q of [-1, 1]) { const v = box(.6, .05, 1.2, gray2, -1.55, .35, q * .4, g); v.rotation.x = q * .7; }
    u.prop = grp(-1.75, 0, 0, g); for (let i = 0; i < 3; i++) { const b = box(.05, .9, .12, dark, 0, 0, 0, u.prop); b.rotation.x = i * 2.09; b.position.set(0, 0, 0); } cyl(.12, .12, .2, dark, -1.65, 0, 0, g, 10).rotation.z = Math.PI / 2;
    const camb = sph(.22, dark, .8, -.35, 0, g, 12); sph(.1, basic({ color: 0x3ad6ff }), .9, -.42, 0, g, 8); u.led = sph(.09, basic({ color: 0xff2020 }), 0, -.35, 0, g, 8);
    plane(1.2, .45, ctex(240, 90, (x) => { x.fillStyle = '#23336f'; x.beginPath(); x.arc(45, 45, 38, 0, 7); x.fill(); star(x, 45, 45, 30, '#fff'); x.fillStyle = '#fff'; x.fillRect(90, 33, 130, 24); x.fillStyle = '#c8202f'; x.fillRect(90, 41, 130, 8); }), .2, .11, 1.8, g, { transparent: true }).rotation.x = -Math.PI / 2;
    g.userData = u; return g; }
  // ---- LANCHA DE BAJO PERFIL (gris oscura, casi a ras del agua) mira a +x
  function lowboat(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const parts = [grp(0, 0, 0, g), grp(0, 0, 0, g)];
    box(2.4, .4, 1.1, toon(0x3c4650), -1.2, .1, 0, parts[0]); box(2.0, .4, 1.1, toon(0x3c4650), 1.0, .1, 0, parts[1]); const bw = mesh(new T.ConeGeometry(.62, 1.4, 4), toon(0x3c4650), 2.6, .1, 0, parts[1]); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; bw.scale.set(1, 1, .65);
    box(1.0, .35, .7, toon(0x56606c), .3, .45, 0, parts[1]); box(.6, .14, .72, glass, .5, .5, 0, parts[1]); for (const q of [-1, 1]) { box(.35, .6, .3, dark, -2.55, .3, q * .3, parts[0]); }
    g.userData.parts = parts; return g; }
  // ---- PANGA pesquera (fibra blanca con franjas) mira a +x, motor fuera de borda, red verde, peces
  function panga(par, s = 1, c1 = blue, c2 = yel) { const g = grp(0, 0, 0, par); g.scale.setScalar(s);
    box(3.4, .55, 1.3, white, -.2, .28, 0, g); const bw = mesh(new T.ConeGeometry(.75, 1.3, 4), white, 2.1, .28, 0, g); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; bw.scale.set(1, 1, .65);
    for (const q of [-1, 1]) { box(3.42, .1, .02, c1, -.2, .42, q * .66, g); box(3.42, .08, .02, c2, -.2, .3, q * .66, g); } box(3.2, .06, 1.1, toon(0xd9c9a8), -.2, .5, 0, g);
    box(.4, .6, .45, toon(0x2a2a30), -2.0, .75, 0, g); cyl(.05, .05, .6, dark, -2.1, .2, 0, g, 6); const net = sph(.5, mang, .6, .62, 0, g, 12); net.scale.set(1.2, .35, .8);
    for (let i = 0; i < 3; i++) { const f = sph(.12, toon(0x9ad0e0), .4 + i * .25, .72, -.2 + i * .15, g, 8); f.scale.set(1.6, .7, .5); }
    return g; }
  function lifebuoy(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); for (let i = 0; i < 4; i++) mesh(new T.TorusGeometry(.55, .17, 10, 10, Math.PI / 2), i % 2 ? white : org, 0, 0, 0, g).rotation.z = i * Math.PI / 2; return g; }
  // ---- BUQUE MERCANTE (frigorífico) mira a +x, ~9 de largo
  function merchant(par, s = 1, name = 'POLAR CHILE') { const g = grp(0, 0, 0, par); g.scale.setScalar(s);
    box(8.4, .7, 1.9, red, 0, .1, 0, g); box(8.4, 1.1, 2.0, toon(0x1f3f6a), 0, .95, 0, g); const bw = mesh(new T.CylinderGeometry(1.0, 1.0, 1.8, 3, 1), toon(0x1f3f6a), 4.5, .7, 0, g); bw.rotation.z = Math.PI / 2; bw.rotation.x = Math.PI / 6; bw.scale.set(1, 1, .95); box(8.5, .1, 2.04, white, 0, 1.52, 0, g);
    for (let i = 0; i < 3; i++) { box(1.3, .5, 1.6, white, .3 + i * 1.5, 1.8, 0, g); const cr = cyl(.06, .06, 1.6, yel, -.4 + i * 1.5, 2.4, 0, g, 6); }
    box(1.6, 1.8, 1.8, white, -3.3, 2.4, 0, g); box(1.7, .35, 1.85, glass, -3.3, 3.0, 0, g); box(1.9, .1, 2.0, navy, -3.3, 3.35, 0, g); cyl(.22, .26, 1.0, red, -3.7, 3.8, 0, g, 12);
    plane(4.2, .55, word(1000, 130, name, null, '#ffffff', 110), .8, 1.05, 1.01, g, { transparent: true }); return g; }
  // ---- EXPLOSIÓN: bola de fuego + columna de agua + humo; boomT(g, u) con u = segundos desde el impacto
  function boom(par) { const g = grp(0, 0, 0, par); const u = { f: [], w: [], s: [] }; for (let i = 0; i < 9; i++) u.f.push(sph(.6, basic({ color: [0xffe14a, 0xff9a1f, 0xff5a1f][i % 3], transparent: true }), 0, 0, 0, g, 12)); for (let i = 0; i < 10; i++) u.w.push(sph(.4, basic({ color: 0xeefcff, transparent: true }), 0, 0, 0, g, 10)); for (let i = 0; i < 6; i++) u.s.push(sph(.7, basic({ color: 0x4a4f58, transparent: true }), 0, 0, 0, g, 10)); g.userData = u; g.visible = false; return g; }
  const boomT = (g, u) => { g.visible = u > 0 && u < 3.5; if (!g.visible) return; const q = g.userData;
    q.f.forEach((m, i) => { const a = i * 2.4, k = cl(u / .5); m.position.set(Math.cos(a) * 1.2 * k, .5 + 1.6 * k * (.5 + (i % 3) * .3), Math.sin(a) * .8 * k); m.scale.setScalar(Math.max(.01, (.6 + 1.5 * k) * (1 - cl((u - .3) / .8)))); m.material.opacity = 1 - cl((u - .4) / .7); });
    q.w.forEach((m, i) => { const a = i * .63, v = 4 + (i % 3) * 1.5, tt = u; m.position.set(Math.cos(a) * 1.6 * tt, Math.max(0, v * tt - 4.9 * tt * tt), Math.sin(a) * 1.1 * tt); m.scale.setScalar(Math.max(.01, .8 - tt * .2)); m.material.opacity = 1 - cl((u - 1) / .8); });
    q.s.forEach((m, i) => { const k = cl((u - .3) / 2.5); m.position.set(Math.cos(i) * .8 + k * 1.5, 1.5 + k * 4 + i * .3, Math.sin(i) * .5); m.scale.setScalar(Math.max(.01, .5 + k * 1.6)); m.material.opacity = .85 * (1 - k); }); };
  const palm = (par, x, z, s = 1, k = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); for (let i = 0; i < 6; i++) cyl(.13 - i * .01, .15 - i * .01, .55, wood, Math.sin(i * .35) * .25 * (k % 2 ? 1 : -1), .28 + i * .5, 0, g, 8); const top = grp(Math.sin(6 * .35) * .25 * (k % 2 ? 1 : -1), 3.1, 0, g); for (let i = 0; i < 7; i++) { const l = sph(.9, [mang, mang2][i % 2], 0, 0, 0, top, 8); l.scale.set(1.2, .12, .35); l.position.set(Math.cos(i * .9) * .8, -.2, Math.sin(i * .9) * .8); l.rotation.y = -i * .9; l.rotation.z = -.35; } return g; };
  const sign = (par, txt, bg, fg, w = 3, h = 1, x = 0, y = 0, z = 0, fs = 110) => { const g = grp(x, y, z, par); for (const q of [-1, 1]) cyl(.05, .05, h + 1.2, wood2, q * w * .4, (h + 1.2) / 2, -.05, g, 6); box(w + .1, h + .1, .1, wood2, 0, h / 2 + 1.0, -.07, g); plane(w, h, word(Math.round(w * 200), Math.round(h * 200), txt, bg, fg, fs), 0, h / 2 + 1.0, 0, g); return g; };
  const SK = [skT('#3a6f9a', '#9cc8e0', '#ffe2b8'), skT('#1f4f7a', '#6fb0d8', '#e8f6ff'), skT('#5a6a80', '#a8b8c8', '#e8eef4'), skT('#141a26', '#2d3a4e', '#56657a'), skT('#ff8a5c', '#ffc78a', '#fff0d0'), skT('#0f2640', '#24507a', '#5a8ab0'), skT('#2f6fa0', '#9fd0e8', '#fff4dc')];

  // ================= A. GANCHO (x=0): náufragos sobre casco volcado; dron a la izquierda, buque con salvavidas a la derecha
  const A = grp(0, 0, 0, scene); let seaA, hullA, cwA = [], drA, eA, lasA, bmA, shA, lbA, ropeA, q1A, q2A; {
    seaA = SEA(A, 0x2c7fae, .07);
    hullA = grp(0, 0, 0, A); { const hb = box(3.0, .5, 1.5, white, 0, .25, 0, hullA); const kb = box(3.0, .08, .2, blue, 0, .52, 0, hullA); const bw = mesh(new T.ConeGeometry(.82, 1.2, 4), white, 2.05, .25, 0, hullA); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; bw.scale.set(1, 1, .6); for (const q of [-1, 1]) box(3.02, .1, .02, yel, 0, .1, q * .76, hullA); }
    [[0x2f6fd0, -.9, 0], [0xe23a2e, 0, .15], [0x24b3a8, .9, 0]].forEach(([c, x, z], i) => { const p = castaway(hullA, c, .72, i !== 1); p.position.set(x, .5, z); p.rotation.y = (i - 1) * -.2; cwA.push(p); });
    drA = drone(A, .5); drA.position.set(-2.2, 4.0, -1.5); eA = eagle2(drA, .5); eA.position.set(0, .2, 0); eA.rotation.y = Math.PI / 2 - .9;
    lasA = mesh(new T.CylinderGeometry(.03, .03, 1, 6), basic({ color: 0xff2a2a, transparent: true, opacity: .85 }), 0, 0, 0, A, false); bmA = boom(A); bmA.position.set(-2.4, 0, -3.5); bmA.scale.setScalar(.7);
    shA = merchant(A, .55); shA.position.set(5.6, .05, -5.0); shA.rotation.y = -.55; lbA = lifebuoy(A, .5); ropeA = mesh(new T.CylinderGeometry(.025, .025, 1, 5), toon(0xf2e6c8), 0, 0, 0, A, false);
    q1A = plane(3.2, 1.5, qT('¿ATAQUE?', '#e23a2e'), 0, 0, 0, A, { transparent: true }); q2A = plane(3.2, 1.5, qT('¿RESCATE?', '#22a06b'), 0, 0, 0, A, { transparent: true });
    anchor('hullA', hullA, 0, 2.2, 0); anchor('drA', drA, 0, .6, 0); anchor('shA', shA, 0, 3.6, 0); }

  // ================= B. MAPA (x=500): Colombia/Ecuador/Panamá, Malpelo con piqueros, alfiler del rescate, ruta a Tumaco
  const lon0 = -79.5, lat0 = 3.0, SC = 1.9, X = (lo) => (lo - lon0) * SC, Z = (la) => -(la - lat0) * SC;
  const slabG = (par, rings, h, mat) => { for (const r of rings) { if (r.length < 6) continue; const sh = new T.Shape(r.map(([a, b]) => new T.Vector2(X(a), -Z(b)))); const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); const m = mesh(g, mat, 0, 0, 0, par); m.castShadow = false; } };
  const B = grp(500, 0, 0, scene); let seaB, pinB, routeB = [], birdsB = [], rockB; const mx = X(-81.6), mz = Z(4.0), px = X(-81.6), pz = Z(2.88), tx = X(-78.79), tz = Z(1.81); {
    seaB = SEA(B, 0x2b8bc0, .03); slabG(B, GEO.Colombia, .45, toon(0xf2d16a)); slabG(B, GEO.Ecuador, .4, toon(0xd8e0b0)); slabG(B, GEO.Panama, .4, toon(0xd8e0b0));
    for (let i = 0; i < 9; i++) { const h = .6 + (i % 3) * .3; const m = mesh(new T.ConeGeometry(.5 + (i % 2) * .2, h, 6), toon(0x7fae5a), X(-76.2) + (i % 3) * .7, .45 + h / 2, Z(3.0 + i * .55), B); }
    plane(5, 1.1, word(1000, 220, 'COLOMBIA', null, '#141c2b', 180), X(-75.6), .5, Z(4.6), B, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(5, 1.0, word(1000, 200, 'OCÉANO PACÍFICO', null, '#ffffff', 150), X(-81.0), .1, Z(.7), B, { transparent: true }).rotation.x = -Math.PI / 2;
    rockB = grp(mx, 0, mz, B); { const r = mesh(new T.DodecahedronGeometry(.8, 0), toon(0x8a7a6a), 0, .5, 0, rockB); r.scale.set(1.2, 1.1, .7); const r2 = mesh(new T.DodecahedronGeometry(.5, 0), toon(0x9a8a78), .7, .3, .2, rockB); }
    for (let i = 0; i < 6; i++) { const b = grp(Math.cos(i * 1.05) * .9, 1.2 + (i % 2) * .2, Math.sin(i * 1.05) * .5, rockB); const bd = sph(.12, white, 0, 0, 0, b, 10); bd.scale.set(1, .8, 1.5); box(.3, .03, .12, dark, 0, .02, -.05, b); const bk = mesh(new T.ConeGeometry(.04, .14, 6), yel, 0, .04, .16, b); bk.rotation.x = Math.PI / 2; birdsB.push(b); }
    pinB = grp(px, 0, pz, B); { const c = mesh(new T.ConeGeometry(.28, 1.1, 14), red, 0, .55, 0, pinB); c.rotation.x = Math.PI; sph(.38, red, 0, 1.25, 0, pinB, 16); sph(.15, white, 0, 1.28, .3, pinB, 10); }
    for (let i = 0; i < 18; i++) { const u = i / 17; const d = box(.34, .06, .14, white, mix(px, tx, u), .12, mix(pz, tz, u) - Math.sin(u * Math.PI) * .9, B); d.rotation.y = -Math.atan2(tz - pz, tx - px); routeB.push(d); }
    const tw = grp(tx, .45, tz, B); cyl(.25, .25, .3, white, 0, .15, 0, tw, 14); sph(.2, red, 0, .4, 0, tw, 10);
    anchor('malp', rockB, 0, 1.6, 0); anchor('pin', pinB, 0, 1.7, 0); anchor('tum', tw, 0, .6, 0); anchor('colB', B, X(-75.6), .5, Z(4.6)); }

  // ================= C. VERSIÓN EE.UU. (x=1000): lancha de bajo perfil, dron con águila, impacto, tres sobrevivientes
  const C = grp(1000, 0, 0, scene); let seaC, lbC, drC, eC, lasC, bmC, svC = []; {
    seaC = SEA(C, 0x2a6f98, .06); lbC = lowboat(C, 1.0); lbC.position.set(-.5, 0, 0);
    drC = drone(C, .7); drC.position.set(-3, 4.4, -2); eC = eagle2(drC, .55); eC.position.set(.1, .2, 0); eC.rotation.y = Math.PI / 2 - .7;
    lasC = mesh(new T.CylinderGeometry(.035, .035, 1, 6), basic({ color: 0xff2a2a, transparent: true, opacity: .85 }), 0, 0, 0, C, false); bmC = boom(C);
    [0x6a6a72, 0x8a5a3c, 0x3c6a9a].forEach((c, i) => { const p = castaway(C, c, .7, false); svC.push(p); });
    flagOn(C, 'US', -9, 0, -6, 1.2);
    anchor('lbC', lbC, 0, 1.2, 0); anchor('drC', drC, 0, .8, 0); anchor('svC', C, 1.0, 1.6, .6); }

  // ================= D. VERSIÓN COLOMBIA (x=1500): tormenta, panga que se da vuelta, cóndor de la Armada en una patrullera
  const D = grp(1500, 0, 0, scene); let seaD, pgD, fiD = [], fwD = [], cdD, ptD, rainD, boltD; {
    seaD = SEA(D, 0x24506e, .2, true); pgD = grp(0, 0, 0, D); const pg = panga(pgD, 1.0); pg.position.set(0, 0, 0);
    [[0x2f6fd0, -1.1], [0xe23a2e, 0], [0x24b3a8, 1.0]].forEach(([c, x], i) => { const p = castaway(pgD, c, .62, true); p.position.set(x, .5, (i - 1) * .15); p.rotation.y = .3 - i * .3; fiD.push(p); const w = castaway(D, c, .62, true); w.visible = false; fwD.push(w); });
    for (let i = 0; i < 4; i++) { const cl_ = sph(3 + i % 2, toon(0x3a4250), -8 + i * 5.5, 9 + (i % 2), -9, D, 12); cl_.scale.set(1.6, .6, 1); }
    ptD = grp(5.8, 0, -2.6, D); { box(4.2, .7, 1.5, toon(0x7d8a96), 0, .3, 0, ptD); const bw = mesh(new T.ConeGeometry(.82, 1.3, 4), toon(0x7d8a96), 2.7, .3, 0, ptD); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; bw.scale.set(1, 1, .65); box(1.4, 1.0, 1.2, toon(0x9aa6b2), -.6, 1.1, 0, ptD); box(1.45, .3, 1.25, glass, -.6, 1.35, 0, ptD); plane(2.6, .4, word(640, 100, 'ARMADA DE COLOMBIA', null, '#ffffff', 72), .6, .4, .76, ptD, { transparent: true }); flagOn(ptD, 'CO', -1.9, .65, 0, .5); }
    ptD.rotation.y = -.5; cdD = condor(ptD, .8); cdD.position.set(1.1, .65, 0); cdD.rotation.y = Math.PI / 2 + .3;
    const rg = new T.BoxGeometry(.03, .8, .03); rainD = new T.InstancedMesh(rg, basic({ color: 0xbfd8ff, transparent: true, opacity: .6 }), 500); rainD.frustumCulled = false; D.add(rainD);
    const bp = [[0, 14], [1.2, 10], [-.6, 7], [.8, 4], [-.2, 1]].map(([x, y]) => new T.Vector3(-6 + x, y, -6)); boltD = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(bp, false, 'catmullrom', 0), 30, .12, 6), basic({ color: 0xfff6a0 }), 0, 0, 0, D, false);
    anchor('pgD', pgD, 0, 2.0, 0); anchor('cdD', cdD, 0, 2.4, 0); anchor('fi0', fiD[0], 0, 2.3, 0); anchor('fi1', fiD[1], 0, 2.3, 0); anchor('fi2', fiD[2], 0, 2.3, 0); }

  // ================= E. RESCATE (x=2000): buque POLAR CHILE con salvavidas, náufragos en el agua; muelle de Tumaco con palafitos
  const E = grp(2000, 0, 0, scene); let seaE, shE, lbE, rpE, swE = []; {
    seaE = SEA(E, 0x2f8fb0, .06); shE = merchant(E, 1.0); shE.position.set(-4, .05, -3.2);
    lbE = lifebuoy(E, .7); rpE = mesh(new T.CylinderGeometry(.03, .03, 1, 5), toon(0xf2e6c8), 0, 0, 0, E, false);
    [0x2f6fd0, 0xe23a2e, 0x24b3a8].forEach((c, i) => { const p = castaway(E, c, .62, i !== 1); swE.push(p); });
    const pier = grp(3, 0, -1, E); { box(6, .2, 2.2, wood, 0, 1.0, 0, pier); for (let i = 0; i < 6; i++) for (const q of [-1, 1]) cyl(.1, .1, 1.6, wood2, -2.6 + i * 1.05, .3, q * .95, pier, 6); }
    for (let i = 0; i < 5; i++) { const h = grp(1 + i * 2.1, 0, -5.5 + (i % 2) * .6, E); for (const q of [-1, 1]) for (const r of [-1, 1]) cyl(.07, .07, 1.4, wood2, q * .7, .5, r * .6, h, 6); box(1.7, 1.3, 1.5, toon([0xffd23f, 0x4fc3a1, 0xff8a6a, 0x7fb3ff, 0xf6a6d0][i]), 0, 1.85, 0, h); const rf = mesh(new T.ConeGeometry(1.35, .8, 4), toon(0x9a4a2a), 0, 2.9, 0, h); rf.rotation.y = Math.PI / 4; }
    for (const [x, z, s, k] of [[.2, -7.5, .9, 0], [11.6, -6.6, 1.0, 1], [8.4, -8.6, .8, 0], [12.5, -3.0, .8, 1]]) palm(E, x, z, s, k);
    sign(E, ['TUMACO', 'NARIÑO'], '#ffcf1f', '#141c2b', 2.6, 1.3, 6.2, 1.1, -.3, 120); flagOn(E, 'CO', 4.0, 1.1, -1.6, .8);
    anchor('shE', shE, -1, 3.4, 0); anchor('tumE', E, 6.2, 3.8, -.3); anchor('swE', E, -1.2, 1.4, .8); }

  // ================= F. CONTEO (x=2500): 72 lanchas en el mar que se ponen rojas una por una
  const F = grp(2500, 0, 0, scene); let seaF, imF, n = 72; {
    seaF = SEA(F, 0x1f5f8a, .05); const g = new T.BoxGeometry(1.4, .3, .55); imF = new T.InstancedMesh(g, toon(0xffffff), n); imF.frustumCulled = false; imF.castShadow = true; F.add(imF);
    const g2 = new T.ConeGeometry(.29, .5, 4); g2.rotateZ(-Math.PI / 2); g2.rotateX(Math.PI / 4); const imB = new T.InstancedMesh(g2, toon(0xffffff), n); imB.frustumCulled = false; F.add(imB); F.userData.imB = imB;
    for (let i = 0; i < n; i++) { const d = new T.Object3D(); const c = i % 9, r = Math.floor(i / 9); d.position.set(-8 + c * 2 + (r % 2) * .5, .15, -9 + r * 1.6); d.rotation.y = .3 * Math.sin(i * 1.7); d.updateMatrix(); imF.setMatrixAt(i, d.matrix); d.translateX(.95); d.updateMatrix(); imB.setMatrixAt(i, d.matrix); imF.setColorAt(i, new T.Color(0xf4f4f4)); imB.setColorAt(i, new T.Color(0xf4f4f4)); }
    anchor('gridF', F, 0, 1, -3); }

  // ================= G. POSTURAS (x=3000): águila en atril GUERRA A LOS CARTELES | balanza de la justicia, martillo y críticos ¿ES ILEGAL?
  const G = grp(3000, 0, 0, scene); let eG, sgG, balG, crG = [], sg2G, gavG; {
    const fl = mesh(new T.PlaneGeometry(30, 140), lam(0xc8d8ec), -10, 0, -10, G); fl.rotation.x = -Math.PI / 2; const fl2 = mesh(new T.PlaneGeometry(30, 140), lam(0xf0e2c4), 20, 0, -10, G); fl2.rotation.x = -Math.PI / 2; box(.3, .5, 60, white, 5, .25, -10, G);
    const pod = grp(-3.5, 0, 0, G); box(2.2, 1.4, 1.2, navy, 0, .7, 0, pod); box(2.4, .15, 1.4, gold, 0, 1.45, 0, pod); eG = eagle2(G, 1.15); eG.position.set(-3.5, 1.5, -.2); eG.rotation.y = .25; flagOn(G, 'US', -6.6, 0, -1.6, 1.1);
    sgG = sign(G, ['GUERRA', 'A LOS CARTELES'], '#22345e', '#ffffff', 3.6, 1.6, -3.5, 2.2, -2.3, 110);
    balG = grp(3.2, 0, -1.4, G); { cyl(.15, .2, 3.4, gold, 0, 1.7, 0, balG, 10); cyl(.6, .8, .25, gold, 0, .12, 0, balG, 16); balG.userData.beam = grp(0, 3.3, 0, balG); box(3.2, .12, .12, gold, 0, 0, 0, balG.userData.beam); balG.userData.pans = [-1, 1].map((q) => { const p = grp(q * 1.5, 0, 0, balG.userData.beam); cyl(.02, .02, 1.0, steel, 0, -.5, 0, p, 4); const pn = mesh(new T.SphereGeometry(.55, 16, 8, 0, 6.2832, Math.PI / 2, Math.PI / 2), gold, 0, -1.0, 0, p); return p; }); sph(.18, gold, 0, 3.45, 0, balG, 10); }
    gavG = grp(1.2, 1.2, 0, G); { const hd = cyl(.22, .22, .8, wood, 0, 0, 0, gavG, 12); hd.rotation.z = Math.PI / 2; cyl(.06, .06, 1.1, wood2, 0, -.55, 0, gavG, 8); }
    [[0x3a3a48, 1.4, .9], [0x2a3a6a, 4.6, 1.0]].forEach(([c, x, z]) => { const p = castaway(G, c, .85, false, false); p.position.set(x, 0, z); p.rotation.y = -.25; crG.push(p); const tie = box(.12, .4, .04, red, 0, .95, .38, p.userData.bd); });
    sg2G = sign(G, '¿ES ILEGAL?', '#e23a2e', '#ffffff', 3.0, 1.1, 5.0, 0, -2.0, 130); sg2G.rotation.y = -.3;
    anchor('eG', eG, 0, 2.6, 0); anchor('balG', balG, 0, 3.8, 0); anchor('crG', G, 3.2, 2.2, 1); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const beam = (m, a, b) => { const d = new T.Vector3().subVectors(b, a); m.position.copy(a).addScaledVector(d, .5); m.scale.set(1, d.length(), 1); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.clone().normalize()); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0); hemi.intensity = id === 3 ? .9 : 1.5; sun.intensity = id === 3 ? 1.1 : 2.4;
    if (A.visible) { seaT(seaA, t); bob(hullA, t, 0, -.05); cwA.forEach((p, i) => pAnim(p, t, { k: i, wave: t > P.resc - .3 || i === 1, hand: i % 2, jump: t > P.resc && i !== 1, look: t < P.resc - .3 ? -.5 : .5 }));
      drA.position.set(-2.2 + .4 * Math.sin(t * .8), 4.0 + .2 * Math.sin(t * 1.6), -1.5 + .3 * Math.cos(t * .8)); drA.rotation.z = .08 * Math.sin(t * 1.6); drA.rotation.y = .4; drA.userData.prop.rotation.x = t * 40; drA.userData.led.visible = (t * 3) % 1 < .5;
      lasA.visible = t < P.ataco + .2 || t > P.q1 - .1; const dp = new T.Vector3(); drA.userData.led.getWorldPosition(dp); beam(lasA, dp.sub(new T.Vector3(0, 0, 0)), new T.Vector3(mix(-1.2, .6, .5 + .5 * Math.sin(t * 1.3)), .5, mix(-.2, .4, .5 + .5 * Math.cos(t * 1.1))));
      boomT(bmA, t - P.ataco);
      shA.position.y = .05 + .05 * Math.sin(t * 1.4); const tu = ease(pr(t, P.resc - .6, P.resc)); const h0 = new T.Vector3(4.2, 2.0, -4.2), h1 = new T.Vector3(1.9, .15, .7); const lp = h0.clone().lerp(h1, tu); lp.y += Math.sin(tu * Math.PI) * 2.0; lbA.visible = t > P.resc - .6; lbA.position.copy(lp); if (tu >= 1) lbA.position.y = .15 + .06 * Math.sin(t * 2); lbA.rotation.x = Math.PI / 2 - .2 + (1 - tu) * 3; ropeA.visible = lbA.visible; beam(ropeA, h0, lbA.position);
      for (const [s, k, x] of [[q1A, P.q1, -1.7], [q2A, P.q2, 1.7]]) { popS(s, t, k, .8); s.position.set(x, (x < 0 ? 3.4 : 4.1) + .15 * Math.sin(t * 3 + k), 1); s.lookAt(cam.position); } }
    if (B.visible) { seaT(seaB, t); birdsB.forEach((b, i) => { b.position.y = 1.2 + (i % 2) * .2 + (t > P.malp && i % 2 ? .4 * hop(t + i, 4) : 0); b.rotation.y = t * .5 + i; }); const pu = t - P.malp - .5; pinB.visible = pu > 0; pinB.position.y = mix(6, 0, cl(pu / .3) ** 2) + .2 * land(pu - .3);
      const ru = pr(t, P.tum, P.tum + 1.4); routeB.forEach((d, i) => { d.visible = i / routeB.length < ru; }); rockB.scale.setScalar(1 + .15 * land(t - P.malp)); }
    if (C.visible) { seaT(seaC, t); const hu = t - P.hit; drC.position.set(-3.5 + 2.0 * pr(t, P.hit - 3, P.hit + 2), 4.4 + .2 * Math.sin(t * 1.6), -2); drC.rotation.y = .3; drC.userData.prop.rotation.x = t * 40; drC.userData.led.visible = (t * 3) % 1 < .5;
      const ls = lbC.userData.parts; if (hu < 0) { lbC.position.x = -.5 + .3 * Math.sin(t * .5); bob(lbC, t, 1, 0, .6); ls.forEach((q) => { q.position.set(0, 0, 0); q.rotation.set(0, 0, 0); }); } else { const k = cl(hu / 1.2); ls[0].position.set(-1.0 * k, -.6 * k, .3 * k); ls[0].rotation.z = .5 * k; ls[1].position.set(1.0 * k, -.5 * k, -.2 * k); ls[1].rotation.z = -.45 * k; }
      lasC.visible = hu < .1; const dp = new T.Vector3(); drC.userData.led.getWorldPosition(dp); dp.x -= 1000; beam(lasC, dp, new T.Vector3(lbC.position.x + .6, .4, 0)); boomT(bmC, hu); bmC.position.set(lbC.position.x + .3, 0, 0);
      svC.forEach((p, i) => { const su = t - P.sob - i * .25; p.visible = su > 0; p.position.set(lbC.position.x + .2 + (i - 1) * 1.1, mix(-1.5, -.3, cl(su / .4)) + .08 * Math.sin(t * 2 + i), 1.2 + (i % 2) * .4); pAnim(p, t, { k: i, up: true, look: (i - 1) * .3 }); });
      eAnim(eC, t, { point: hu < 0 ? 1 : 0, cheer: hu > .3 ? 1 : 0, up: hu > .3 ? .6 : .2, look: .4 }); }
    if (D.visible) { seaT(seaD, t); const su = ease(pr(t, P.naufr, P.naufr + 1.3)); pgD.position.set(mix(-.5, .3, su), -.6 * su + .25 * Math.sin(t * 1.8), 0); pgD.rotation.z = .12 * Math.sin(t * 1.7) + su * 2.6; pgD.rotation.x = .15 * Math.sin(t * 1.3);
      fiD.forEach((p, i) => { p.visible = su < .9; pAnim(p, t, { k: i, up: su > 0 }); const w = fwD[i]; w.visible = su >= .9; w.position.set(-1.4 + i * 1.3, -.25 + .18 * Math.sin(t * 2 + i), 1.6 + (i % 2) * .5); w.rotation.set(0, (i - 1) * .3, 0); pAnim(w, t, { k: i, wave: true, hand: i % 2, sad: true }); });
      for (let i = 0; i < 500; i++) { const d = new T.Object3D(); const x = ((i * 37.1) % 30) - 15, z = ((i * 13.7) % 20) - 8, y = 12 - ((t * 14 + i * 1.37) % 13); d.position.set(x, y, z); d.rotation.z = .25; d.updateMatrix(); rainD.setMatrixAt(i, d.matrix); } rainD.instanceMatrix.needsUpdate = true;
      const fl = [P.naufr - 1.4, P.naufr + .2].some((k) => t > k && t < k + .18); boltD.visible = fl; if (fl) hemi.intensity = 2.6;
      ptD.position.y = .1 * Math.sin(t * 1.6); cAnim(cdD, t, { open: t > P.naufr - 2 ? .5 : 0, flap: t > P.naufr + 1.4 ? 1 : 0, look: -.4, wow: t > P.naufr ? 1 : 0 }); }
    if (E.visible) { seaT(seaE, t); const eu = ease(pr(t, P.merc - 1.5, P.merc + .6)); shE.position.set(mix(-9, -4, eu), .05 + .05 * Math.sin(t * 1.3), -3.2);
      const h0 = new T.Vector3(shE.position.x + 2.0, 2.6, -2.3), h1 = new T.Vector3(-1.2, .2, .9); const tu = ease(pr(t, P.enc - .5, P.enc + .1)); const lp = h0.clone().lerp(h1, tu); lp.y += Math.sin(tu * Math.PI) * 1.6; lbE.visible = t > P.enc - .5; lbE.position.copy(lp); lbE.rotation.x = Math.PI / 2 - .2; rpE.visible = lbE.visible; beam(rpE, h0, lp);
      swE.forEach((p, i) => { p.position.set(-1.8 + i * .8, -.6 + .08 * Math.sin(t * 2 + i), .6 + (i % 2) * .5); pAnim(p, t, { k: i, wave: true, hand: i % 2, jump: t > P.enc }); }); }
    if (F.visible) { seaT(seaF, t); const imB = F.userData.imB; for (let i = 0; i < n; i++) { const on = t > P.setn + i * .028; const c = new T.Color(on ? 0xe23a2e : 0xf4f4f4); imF.setColorAt(i, c); imB.setColorAt(i, c); } imF.instanceColor.needsUpdate = true; imB.instanceColor.needsUpdate = true; }
    if (G.visible) { eAnim(eG, t, { up: t > P.gue && t < P.gue + 1.4 ? 1 : .35, cheer: t > P.gue ? .6 : 0, look: .3 }); popS(sgG, t, P.gue - .2);
      const bu = Math.sin(t * 1.4) * .12 + (t > P.ileg ? .25 * Math.exp(-(t - P.ileg) * 2) * Math.sin((t - P.ileg) * 9) : 0); balG.userData.beam.rotation.z = bu; balG.userData.pans.forEach((p) => { p.rotation.z = -bu; });
      gavG.rotation.z = t > P.ileg - .3 && t < P.ileg + .4 ? -1.2 * Math.abs(Math.sin((t - P.ileg) * 9)) : -.2; crG.forEach((p, i) => pAnim(p, t, { k: i, up: t > P.ileg && i === 1, wave: t > P.crit && t < P.ileg, hand: 1, look: -.3 })); popS(sg2G, t, P.ileg); }
  } };
}
