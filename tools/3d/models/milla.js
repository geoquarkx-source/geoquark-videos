// Milla 200 (reel 27/12/2026): más de 300 pesqueros extranjeros esperan el calamar en el borde del mar argentino. Siete decorados (x = 0..3000, se elige por la x de la mira):
//  GANCHO (0): crepúsculo; línea de BOYAS "MILLA 200"; del otro lado un POTERO grande con lámparas que se encienden y una flota que se va prendiendo; del lado argentino un LOBO MARINO con gorra de Prefectura y binoculares sobre una boya; un CALAMAR salta. Cierre: carteles ¿CONTROLAR? / ¿ALTA MAR?
//  MAPA (500): Patagonia en relieve (Natural Earth), línea punteada de la milla 200 (aprox.), nube de lucecitas frente al paralelo 46, almanaque 8 ENE que cae, calamares que cruzan la línea
//  CONTEO (1000): noche, vista aérea: avión de patrulla con reflector + 276 poteros instanciados (221 blancos + 55 amarillos que aparecen)
//  ALTA MAR (1500): lancha de Prefectura con el lobo marino y talonario; PARED DE VIDRIO en la línea: la multa rebota; cartel ALTA MAR; poteros pescando
//  MULTAS (2000): potero que entra, sirena, lancha al lado, 6 multas que caen con sello, pila de billetes que crece
//  APAGÓN (2500): 18 poteros con baliza verde; 10 se apagan (baliza gris + "?")
//  TEMPORAL (3000): olas grandes, lluvia, rayo; poteros que cruzan las boyas, apagan las lámparas; cartel PROHIBIDO PESCAR; baliza encendida
// Reusables nuevos: potero() (con lámparas y poteras), buoys() línea de boyas, lobo() lobo marino con gorra, squid() calamar, patrol() lancha de Prefectura, pplane() avión de patrulla, glow() halo, beacon(), ticket() multa, billStack().
import { GEO } from './_sudamerica.js';
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cams: [[0, 0, 3, 12, 0, 1, 0]] }, p);
  for (const k of ['lit', 'cnt', 'jump', 'cal', 'swim', 'pref', 'n55', 'throw', 'ctrl', 'cross', 'mult', 'plata', 'dark', 'ent', 'luz', 'proh', 'q1', 'q2']) if (P[k] === undefined) P[k] = N;
  cam.fov = 54; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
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
  const hemi = new T.HemisphereLight(0xb8c8ff, 0x1a2440, 1.3); scene.add(hemi); const sun = new T.DirectionalLight(0xffd8b0, 1.8); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 150; } scene.add(sun, sun.target);
  // paleta "noche de poteros": azul medianoche, turquesa nocturno, blanco reflector, coral calamar, amarillo boya, celeste Argentina
  const ink = toon(0x121a2c), white = toon(0xffffff), cream = toon(0xfff4dc), gray = toon(0x8f9aa8), gray2 = toon(0x5d6876), dark = toon(0x2a2f36), navy = toon(0x1d2b52), red = toon(0xe0392f), coral = toon(0xff6f5e), coral2 = toon(0xd8473d), yel = toon(0xffc928), org = toon(0xff8a1f), cel = toon(0x74b9ec), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x9fe6f7), gold = toon(0xf2b134), seal = toon(0x6f6158), seal2 = toon(0x8c7b6e), blk = toon(0x22222a), green = toon(0x3fbf6a), bill = toon(0x8fd18a), hullB = toon(0x2a4a7a), rust = toon(0xb0503a);
  const FL = {
    AR: ctex(300, 190, (x, w, h) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; x.fillRect(0, h / 3, w, h / 3); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(w / 2, h / 2, 20, 0, 7); x.fill(); }),
    CN: ctex(300, 200, (x, w, h) => { x.fillStyle = '#de2910'; x.fillRect(0, 0, w, h); star(x, 50, 50, 30, '#ffde00'); [[100, 20], [120, 40], [120, 70], [100, 90]].forEach(([a, b]) => star(x, a, b, 10, '#ffde00')); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.1, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = (s, c) => ctex(720, 300, (x) => { x.fillStyle = c; x.beginPath(); x.roundRect(10, 10, 700, 280, 60); x.fill(); x.lineWidth = 16; x.strokeStyle = '#121a2c'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 140px ${FF}`; x.fillText(s, 360, 200, 660); });
  // ---- HALO (sprite aditivo) para las lámparas
  const glowT = ctex(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,240,1)'); g.addColorStop(.25, 'rgba(255,250,210,.55)'); g.addColorStop(1, 'rgba(255,240,200,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
  const glow = (par, x, y, z, s = 1.6, c = 0xffffff) => { const m = new T.SpriteMaterial({ map: glowT, color: c, transparent: true, depthWrite: false, blending: T.AdditiveBlending }); const sp = new T.Sprite(m); sp.position.set(x, y, z); sp.scale.setScalar(s); par.add(sp); return sp; };
  // ---- MAR con olas
  function SEA(par, c = 0x1f4f78, amp = .06, big = false) { const g = new T.PlaneGeometry(170, 130, big ? 90 : 44, big ? 70 : 34); g.rotateX(-Math.PI / 2); const m = mesh(g, lam(c, { flatShading: true }), 0, 0, -20, par, false); m.receiveShadow = true; const fo = []; for (let i = 0; i < 36; i++) { const f = box(1.1, .02, .07, basic({ color: 0xbfe8ff, transparent: true, opacity: .55 }), -30 + (i * 7.3) % 60, .05, -8 + (i * 3.7) % 24, par); f.castShadow = false; fo.push(f); } return { m, fo, amp, base: g.attributes.position.array.slice() }; }
  const seaT = (S, t) => { const a = S.m.geometry.attributes.position, b = S.base; for (let i = 0; i < a.count; i++) { const x = b[i * 3], z = b[i * 3 + 2]; a.setY(i, S.amp * (Math.sin(x * .55 + t * 1.6) + Math.cos(z * .7 - t * 1.3) + .5 * Math.sin((x + z) * 1.3 + t * 2.4))); } a.needsUpdate = true; S.m.geometry.computeVertexNormals(); S.fo.forEach((f, i) => { f.position.x = -30 + ((i * 7.3 + t * .8) % 60); f.scale.x = .6 + .4 * Math.sin(t * 2 + i); f.position.y = .05 + S.amp * 1.2; }); };
  const bob = (o, t, k = 0, y0 = 0, a = 1) => { o.position.y = y0 + .08 * a * Math.sin(t * 1.9 + k); o.rotation.z = .05 * a * Math.sin(t * 1.5 + k); o.rotation.x = .04 * a * Math.cos(t * 1.3 + k); };
  // ---- POTERO (pesquero de calamar) mira a +x, ~8 de largo: casco, puente adelante, dos cables con lámparas a lo largo, rodillos y poteras
  const lampOn = basic({ color: 0xfffbe6 }), lampOff = basic({ color: 0x55606e });
  function potero(par, s = 1, hc = rust, flag = null) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = { lamps: [], halos: [], lines: [] };
    box(7.6, .9, 1.9, hc, 0, .35, 0, g); box(7.7, .12, 1.98, white, 0, .86, 0, g); const bw = mesh(new T.CylinderGeometry(.95, .95, 1.2, 3, 1), hc, 4.1, .4, 0, g); bw.rotation.z = Math.PI / 2; bw.rotation.x = Math.PI / 6; bw.scale.set(1, 1, .98);
    box(1.6, 1.3, 1.6, white, 2.3, 1.55, 0, g); box(1.65, .32, 1.65, glass, 2.3, 1.95, 0, g); box(1.8, .1, 1.8, navy, 2.3, 2.25, 0, g); cyl(.05, .05, 1.6, white, 2.3, 3.0, 0, g, 6); box(.06, .06, .9, white, 2.3, 3.5, 0, g);
    box(1.0, .8, 1.4, white, -3.2, 1.25, 0, g); cyl(.18, .22, .8, red, -3.3, 2.0, 0, g, 10);
    for (const q of [-1, 1]) { const w = cyl(.02, .02, 5.6, dark, -.3, 2.4, q * .55, g, 4); w.rotation.z = Math.PI / 2; for (let i = 0; i < 9; i++) { const x = -3.0 + i * .68; cyl(.01, .01, .25, dark, x, 2.28, q * .55, g, 4); const l = sph(.13, lampOff, x, 2.13, q * .55, g, 8); l.castShadow = false; u.lamps.push(l); const h = glow(g, x, 2.13, q * .55, 1.5); h.visible = false; u.halos.push(h); } }
    for (let i = 0; i < 4; i++) cyl(.04, .04, 1.6, dark, -2.5 + i * 1.5, 1.6, 0, g, 6);
    for (const q of [-1, 1]) for (let i = 0; i < 6; i++) { const x = -2.6 + i * .9; cyl(.07, .07, .3, gray, x, .95, q * 1.02, g, 8).rotation.x = Math.PI / 2; const ln = mesh(new T.CylinderGeometry(.008, .008, 1, 4), basic({ color: 0xdde8f0 }), x, .3, q * 1.12, g, false); u.lines.push(ln); }
    plane(3.0, .4, word(800, 110, 'POTERO', null, '#ffffff', 90), -.8, .45, .96, g, { transparent: true });
    if (flag) { const f = plane(.8, .52, FL[flag], -3.8, 2.2, 0, g); f.rotation.y = Math.PI / 2; cyl(.03, .03, 1.2, white, -3.8, 1.8, -.42, g, 6); }
    g.userData = u; return g; }
  const potT = (g, t, on, k = 0, jig = true) => { const u = g.userData; u.lamps.forEach((l, i) => { const o = on > i / u.lamps.length; l.material = o ? lampOn : lampOff; u.halos[i].visible = o; u.halos[i].scale.setScalar(1.4 + .15 * Math.sin(t * 9 + i)); }); u.lines.forEach((l, i) => { const L = jig ? .9 + .35 * Math.sin(t * 2.4 + i * 1.3 + k) : .1; l.scale.y = L; l.position.y = .95 - L / 2; }); };
  // ---- BOYAS: línea de boyas amarillas con franja y soga, de a a b (en el plano y=0)
  function buoys(par, ax, az, bx, bz, n = 12) { const g = grp(0, 0, 0, par); const bs = []; for (let i = 0; i < n; i++) { const u = i / (n - 1); const b = grp(mix(ax, bx, u), 0, mix(az, bz, u), g); sph(.42, i % 2 ? yel : org, 0, .2, 0, b, 14); cyl(.43, .43, .12, ink, 0, .25, 0, b, 14); cyl(.05, .05, .9, dark, 0, .9, 0, b, 6); const tp = mesh(new T.ConeGeometry(.16, .3, 8), i % 2 ? org : yel, 0, 1.45, 0, b); bs.push(b); }
    const rope = []; for (let i = 0; i < n - 1; i++) { const r = cyl(.035, .035, 1, toon(0xf2e6c8), 0, 0, 0, g, 5); rope.push(r); } g.userData = { bs, rope }; return g; }
  const buoyT = (g, t) => { const { bs, rope } = g.userData; bs.forEach((b, i) => { b.position.y = .08 * Math.sin(t * 1.8 + i * .9); b.rotation.z = .12 * Math.sin(t * 1.4 + i); }); rope.forEach((r, i) => { const a = bs[i].position.clone().add(new T.Vector3(0, .25, 0)), c = bs[i + 1].position.clone().add(new T.Vector3(0, .25, 0)); const d = c.clone().sub(a); r.position.copy(a).addScaledVector(d, .5); r.position.y -= .06; r.scale.set(1, d.length(), 1); r.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); }); };
  // ---- LOBO MARINO de juguete con gorra de Prefectura (inventado); mira a +z
  function lobo(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const bd = grp(0, 0, 0, g); u.bd = bd;
    const b = mesh(new T.CapsuleGeometry(.48, .9, 8, 18), seal, 0, .75, 0, bd); b.rotation.x = -.35; const be = sph(.4, seal2, 0, .75, .22, bd, 16); be.scale.set(.9, 1.3, .55);
    const h = grp(0, 1.65, .25, bd); u.h = h; sph(.38, seal, 0, 0, 0, h, 18); const sn = sph(.22, seal2, 0, -.08, .3, h, 14); sn.scale.set(1.2, .8, .9); sph(.07, ink, 0, -.02, .5, h, 8);
    for (const q of [-1, 1]) { for (let k = 0; k < 3; k++) { const w = cyl(.008, .008, .35, white, q * .25, -.08 + k * .05, .38, h, 4); w.rotation.z = Math.PI / 2 + q * (k - 1) * .15; } }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .15, .1, .3, h); sph(.08, white, 0, 0, 0, e, 10); sph(.05, ink, 0, 0, .04, e, 8); u.eyes.push(e); }
    const cap = grp(0, .3, -.02, h); cyl(.34, .3, .2, navy, 0, .06, 0, cap, 18); cyl(.4, .4, .06, white, 0, .19, 0, cap, 18); const vz = cyl(.26, .26, .04, ink, 0, -.02, .25, cap, 14); vz.scale.set(1, 1, .6); box(.14, .1, .02, gold, 0, .09, .33, cap);
    u.binoc = grp(0, -.05, .45, h); for (const q of [-1, 1]) cyl(.07, .07, .26, blk, q * .1, 0, 0, u.binoc, 10).rotation.x = Math.PI / 2;
    u.fl = [-1, 1].map((q) => { const f = grp(q * .45, 1.05, .15, bd); const m = sph(.3, seal2, q * .12, -.15, 0, f, 10); m.scale.set(.35, 1, .6); return f; });
    const tail = sph(.3, seal2, 0, .15, -.6, bd, 10); tail.scale.set(1.4, .3, .8);
    g.userData = u; return g; }
  const lAnim = (g, t, o = {}) => { const u = g.userData; u.binoc.visible = !!o.binoc; u.fl.forEach((f, i) => { const q = i ? 1 : -1; f.rotation.z = q * (o.binoc ? 1.9 : (o.clap ? .6 + .5 * Math.abs(Math.sin(t * 12)) : .35 + .08 * Math.sin(t * 2 + i))); f.rotation.x = o.binoc ? -1.2 : (o.throwA ? -2.4 * (i ? 1 : 0) : 0); }); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.4); u.h.rotation.x = o.binoc ? -.1 : .05 * Math.sin(t * 2); u.bd.position.y = o.jump ? .25 * hop(t, 7) : 0; const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  // ---- CALAMAR de juguete (coral), mira a +y con la punta: manto, aletas, ojos, 8 brazos
  function squid(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = { arms: [] };
    const m = mesh(new T.ConeGeometry(.42, 1.5, 18), coral, 0, .95, 0, g); const tip = sph(.42, coral, 0, .2, 0, g, 16); tip.scale.set(1, .55, 1); for (const q of [-1, 1]) { const f = sph(.3, coral2, q * .3, 1.45, 0, g, 10); f.scale.set(.9, .5, .12); f.rotation.z = q * .5; }
    for (let i = 0; i < 8; i++) { sph(.035, coral2, Math.cos(i) * .3, .9 + (i % 3) * .2, Math.sin(i) * .3 + .1, g, 6); }
    for (const q of [-1, 1]) { sph(.13, white, q * .22, .18, .3, g, 10); sph(.07, ink, q * .22, .18, .4, g, 8); }
    for (let i = 0; i < 8; i++) { const a = grp(Math.cos(i * .785) * .22, .02, Math.sin(i * .785) * .22, g); const c = cyl(.05, .02, .8, coral2, 0, -.4, 0, a, 6); u.arms.push(a); }
    g.userData = u; return g; }
  const sqT = (g, t, k = 0) => { g.userData.arms.forEach((a, i) => { const ang = i * .785; a.rotation.set(Math.sin(ang) * (.35 + .25 * Math.sin(t * 6 + i + k)), 0, -Math.cos(ang) * (.35 + .25 * Math.sin(t * 6 + i + k))); }); };
  // ---- LANCHA DE PREFECTURA (casco azul, franja blanca, cabina, barra de luces) mira a +x
  function patrol(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    box(4.2, .7, 1.6, navy, 0, .3, 0, g); const bw = mesh(new T.ConeGeometry(.85, 1.3, 4), navy, 2.7, .3, 0, g); bw.rotation.z = -Math.PI / 2; bw.rotation.x = Math.PI / 4; bw.scale.set(1, 1, .7); for (const q of [-1, 1]) box(4.22, .14, .02, white, 0, .45, q * .81, g);
    box(1.5, 1.0, 1.3, white, -.3, 1.15, 0, g); box(1.55, .3, 1.35, glass, -.3, 1.4, 0, g); u.red = box(.35, .16, .3, basic({ color: 0xff2a2a }), -.3, 1.75, -.25, g); u.blue = box(.35, .16, .3, basic({ color: 0x2a6aff }), -.3, 1.75, .25, g);
    plane(2.6, .38, word(700, 100, 'PREFECTURA', null, '#ffffff', 84), .7, .3, .82, g, { transparent: true }); flagOn(g, 'AR', -1.7, .65, 0, .38);
    g.userData = u; return g; }
  // ---- AVIÓN DE PATRULLA (ala alta, 4 hélices) mira a +x, con cono de reflector
  function pplane(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = { props: [] };
    const f = mesh(new T.CapsuleGeometry(.45, 4.2, 8, 16), toon(0xdfe4ea), 0, 0, 0, g); f.rotation.z = Math.PI / 2; box(1.1, .1, 7.2, toon(0xc6ccd4), .2, .35, 0, g); box(.8, .9, .08, toon(0xc6ccd4), -2.4, .65, 0, g); box(.6, .07, 2.4, toon(0xc6ccd4), -2.5, .2, 0, g);
    for (const z of [-2.6, -1.3, 1.3, 2.6]) { cyl(.18, .2, .9, gray2, .7, .3, z, g, 10).rotation.z = Math.PI / 2; const pp = grp(1.2, .3, z, g); for (let i = 0; i < 3; i++) { const b = box(.04, .8, .1, dark, 0, 0, 0, pp); b.rotation.x = i * 2.09; } u.props.push(pp); }
    box(.6, .2, .5, glass, 2.1, .25, 0, g); box(.1, .06, 1.2, cel, 0, .3, .46, g);
    const cone = mesh(new T.ConeGeometry(2.6, 9, 24, 1, true), basic({ color: 0xfff6c8, transparent: true, opacity: .16, side: T.DoubleSide, depthWrite: false }), .5, -4.7, 0, g, false); u.cone = cone; sph(.18, lampOn, .5, -.45, 0, g, 8);
    g.userData = u; return g; }
  // ---- BALIZA (rastreo) sobre un mástil: esfera + anillo que late
  const bOn = basic({ color: 0x3dff8a }), bOff = basic({ color: 0x5a6270 });
  function beacon(par, x, y, z, s = 1) { const g = grp(x, y, z, par); g.scale.setScalar(s); cyl(.04, .04, 1.2, white, 0, .6, 0, g, 6); const b = sph(.22, bOn, 0, 1.3, 0, g, 12); const r = mesh(new T.TorusGeometry(.5, .04, 6, 28), basic({ color: 0x3dff8a, transparent: true }), 0, 1.3, 0, g, false); r.rotation.x = Math.PI / 2; const q = plane(.8, .8, word(200, 200, '?', '#5a6270', '#ffffff', 170), 0, 2.1, 0, g, { transparent: true }); q.visible = false; g.userData = { b, r, q }; return g; }
  const beaT = (g, t, on, k = 0) => { const u = g.userData; u.b.material = on ? bOn : bOff; const ph = ((t * .9 + k) % 1); u.r.visible = on; u.r.scale.setScalar(.4 + ph * 1.8); u.r.material.opacity = 1 - ph; u.q.visible = !on; u.q.position.y = 2.1 + .1 * Math.sin(t * 3 + k); u.q.lookAt(cam.position); };
  // ---- MULTA (papel blanco con franja roja)
  const tickT = ctex(300, 400, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 300, 400); x.fillStyle = '#e0392f'; x.fillRect(0, 0, 300, 90); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 74px ${FF}`; x.fillText('MULTA', 150, 72); x.fillStyle = '#9aa4b2'; for (let i = 0; i < 6; i++) x.fillRect(30, 130 + i * 40, 240 - (i % 2) * 70, 14); x.strokeStyle = '#1d2b52'; x.lineWidth = 10; x.beginPath(); x.arc(200, 330, 46, 0, 7); x.stroke(); x.fillStyle = '#1d2b52'; x.font = `400 34px ${FF}`; x.fillText('PNA', 200, 342); });
  const ticket = (par, s = 1) => { const t = plane(.9, 1.2, tickT, 0, 0, 0, par); t.scale.setScalar(s); return t; };
  const SK = [skT('#1b2450', '#7a4a7a', '#ff9a6a'), skT('#0f1d3a', '#24507a', '#5a8ab0'), skT('#050a1a', '#0c1a36', '#1a2c50'), skT('#1a2a55', '#3b5f95', '#9fb7d8'), skT('#141c3a', '#2f4a7a', '#7a9ac0'), skT('#070c1c', '#122040', '#26406a'), skT('#1a1f2a', '#3a4252', '#68768a')];

  // ================= A. GANCHO (x=0)
  const A = grp(0, 0, 0, scene); let seaA, byA, potA, fleetA = [], loA, sqA, q1A, q2A, pbA; {
    seaA = SEA(A, 0x2a3f6e, .07); byA = buoys(A, -14, 3.0, 14, -6.0, 15);
    potA = potero(A, .95, rust, 'CN'); potA.position.set(2.2, 0, -5.4); potA.rotation.y = .3;
    for (let i = 0; i < 16; i++) { const p = potero(A, .5, [rust, hullB, toon(0x3a6a5a)][i % 3]); p.position.set(-22 + i * 3.6 + (i % 2) * 1.2, 0, -13 - (i % 3) * 3.5 + i * .25); p.rotation.y = .2 + (i % 4) * .15; fleetA.push(p); }
    loA = lobo(A, .95); loA.position.set(-1.0, .35, 3.6); loA.rotation.y = .35; const pb = grp(-1.0, 0, 3.6, A); sph(.75, yel, 0, .15, 0, pb, 16).scale.set(1, .5, 1); cyl(.76, .76, .14, ink, 0, .2, 0, pb, 16); pbA = pb;
    sqA = squid(A, .7); sqA.visible = false;
    plane(3.6, .9, word(900, 220, 'MILLA 200', '#ffc928', '#121a2c', 150, '#121a2c'), -4.6, 2.3, 1.3, A).rotation.y = .3;
    q1A = plane(3.2, 1.35, qT('¿CONTROLAR?', '#3b8fd8'), 0, 0, 0, A, { transparent: true }); q2A = plane(3.2, 1.35, qT('¿ALTA MAR?', '#e0392f'), 0, 0, 0, A, { transparent: true });
    anchor('potA', potA, 0, 3.4, 0); anchor('loA', loA, 0, 2.6, 0); anchor('byA', A, -4.6, 3.0, 1.3); anchor('fleetA', A, 8, 2.0, -12); }

  // ================= B. MAPA (x=500): Patagonia + milla 200 aprox. + nube de lucecitas + almanaque + calamares
  const lon0 = -64.5, lat0 = -45.5, SCm = 1.35, X = (lo) => (lo - lon0) * SCm, Z = (la) => -(la - lat0) * SCm;
  const slabG = (par, rings, h, mat) => { for (const r of rings) { if (r.length < 6) continue; const sh = new T.Shape(r.map(([a, b]) => new T.Vector2(X(a), -Z(b)))); const g = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); const m = mesh(g, mat, 0, 0, 0, par); m.castShadow = false; } };
  const B = grp(500, 0, 0, scene); let seaB, lineB = [], cloudB, calB, sqB = []; {
    seaB = SEA(B, 0x1f5a8c, .025); slabG(B, GEO.Argentina, .5, toon(0xe8d6a8)); slabG(B, GEO.Chile, .45, toon(0xc9cfb8));
    const ring = GEO.Argentina[0], bins = {}; for (const [lo, la] of ring) { if (la > -40 || la < -51) continue; const k = Math.round(la * 4) / 4; if (bins[k] === undefined || lo > bins[k]) bins[k] = lo; }
    const pts = Object.keys(bins).map(Number).sort((a, b) => b - a).map((la) => [bins[la] + 370 / (111.32 * Math.cos(la * Math.PI / 180)), la]);
    const sm = pts.map((p, i) => { let s = 0, n = 0; for (let j = Math.max(0, i - 3); j <= Math.min(pts.length - 1, i + 3); j++) { s += pts[j][0]; n++; } return [s / n, p[1]]; });
    for (let i = 0; i < sm.length - 1; i += 1) { if (i % 2) continue; const a = sm[i], b = sm[i + 1]; const d = box(.18, .08, Math.hypot(X(b[0]) - X(a[0]), Z(b[1]) - Z(a[1])) * .9 + .01, basic({ color: 0xffc928 }), (X(a[0]) + X(b[0])) / 2, .12, (Z(a[1]) + Z(b[1])) / 2, B); d.rotation.y = Math.atan2(X(b[0]) - X(a[0]), Z(b[1]) - Z(a[1])); lineB.push(d); }
    const at46 = sm.reduce((p, c) => Math.abs(c[1] + 46) < Math.abs(p[1] + 46) ? c : p);
    cloudB = new T.InstancedMesh(new T.SphereGeometry(.07, 6, 4), basic({ color: 0xfff6d0 }), 160); cloudB.frustumCulled = false; B.add(cloudB);
    { const d = new T.Object3D(); for (let i = 0; i < 160; i++) { const a = i * 2.39996, r = Math.sqrt(i / 160) * 1.6; d.position.set(X(at46[0]) + .5 + Math.abs(Math.cos(a)) * r * .9, .14, Z(at46[1]) + Math.sin(a) * r * 1.6); d.updateMatrix(); cloudB.setMatrixAt(i, d.matrix); } }
    B.userData.halo = glow(B, X(at46[0]) + 1.1, .4, Z(at46[1]), 5, 0xfff0c0);
    plane(4.2, 1.0, word(1000, 240, 'ARGENTINA', null, '#121a2c', 190), X(-69.0), .52, Z(-46.8), B, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(4.6, .9, word(1100, 200, 'MILLA 200 (APROX.)', null, '#ffc928', 150), X(at46[0]) + 2.6, .2, Z(-48.6), B, { transparent: true }).rotation.x = -Math.PI / 2;
    plane(3.6, .8, word(900, 200, 'ALTA MAR', null, '#ffffff', 150), X(at46[0]) + 4.2, .2, Z(-44.6), B, { transparent: true }).rotation.x = -Math.PI / 2;
    calB = grp(X(-61.6), 0, Z(-42.4), B); { box(2.4, 2.6, .35, white, 0, 1.3, 0, calB); box(2.4, .7, .37, red, 0, 2.3, 0, calB); plane(2.2, .55, word(500, 130, 'ENERO', null, '#ffffff', 100), 0, 2.3, .2, calB, { transparent: true }); plane(2.2, 1.6, word(500, 360, '8', null, '#121a2c', 330), 0, 1.05, .19, calB, { transparent: true }); for (const q of [-1, 1]) cyl(.07, .07, .4, dark, q * .7, 2.7, 0, calB, 8); }
    for (let i = 0; i < 4; i++) { const s = squid(B, .55); s.rotation.z = -Math.PI / 2; sqB.push(s); }
    anchor('argB', B, X(-69.0), .6, Z(-46.8)); anchor('cloudB', B, X(at46[0]) + 1.1, .4, Z(at46[1])); anchor('calB', calB, 0, 3.0, 0); anchor('lineB', B, X(sm[2][0]), .2, Z(sm[2][1])); B.userData.lx = X(at46[0]); B.userData.lz = Z(at46[1]); }

  // ================= C. CONTEO (x=1000): avión de patrulla + 276 poteros (221 + 55)
  const C = grp(1000, 0, 0, scene); let seaC, hullC, lightC, plC, nC = 276; {
    seaC = SEA(C, 0x0c1c38, .03); hullC = new T.InstancedMesh(new T.BoxGeometry(1.2, .25, .4), toon(0x9a4a3a), nC); hullC.frustumCulled = false; C.add(hullC);
    lightC = new T.InstancedMesh(new T.SphereGeometry(.16, 8, 6), basic({ color: 0xffffff }), nC); lightC.frustumCulled = false; C.add(lightC);
    const d = new T.Object3D(); for (let i = 0; i < nC; i++) { const c = i % 23, r = Math.floor(i / 23); d.position.set(-18 + c * 1.6 + ((r * 7) % 5) * .2, .12, -16 + r * 1.5 + ((c * 3) % 4) * .15); d.rotation.y = .4 * Math.sin(i * 1.7); d.scale.setScalar(1); d.updateMatrix(); hullC.setMatrixAt(i, d.matrix); d.position.y = .5; d.updateMatrix(); lightC.setMatrixAt(i, d.matrix); lightC.setColorAt(i, new T.Color(i < 221 ? 0xfff8e0 : 0xffc928)); }
    C.userData.D = d; plC = pplane(C, 1.1); anchor('plC', plC, 0, 1, 0); anchor('gridC', C, 0, .5, -8); }

  // ================= D. ALTA MAR (x=1500): pared de vidrio en la línea, lancha con lobo marino, multa que rebota, poteros pescando
  const Dd = grp(1500, 0, 0, scene); let seaD, byD, wallD, ptD, loD, tkD, potD = []; {
    seaD = SEA(Dd, 0x26467a, .06); byD = buoys(Dd, -16, 0, 16, 0, 15);
    wallD = mesh(new T.PlaneGeometry(32, 6), basic({ color: 0x9fe6ff, transparent: true, opacity: .1, side: T.DoubleSide, depthWrite: false }), 0, 3, 0, Dd, false);
    ptD = patrol(Dd, .9); ptD.position.set(-1.0, 0, 3.0); ptD.rotation.y = -.15; loD = lobo(ptD, .7); loD.position.set(1.4, .65, 0); loD.rotation.y = -Math.PI / 2 + .9 + Math.PI;
    tkD = ticket(Dd, .7);
    for (let i = 0; i < 3; i++) { const p = potero(Dd, .7, [rust, hullB, rust][i]); p.position.set(-6 + i * 6.2, 0, -6.5 - (i % 2) * 2); p.rotation.y = .15 * (i - 1); potD.push(p); }
    const sg = grp(3.0, 0, -2.2, Dd); { cyl(.08, .08, 2.4, dark, 0, 1.2, 0, sg, 8); plane(3.2, 1.0, word(800, 250, 'ALTA MAR', '#e0392f', '#ffffff', 170, '#121a2c'), 0, 2.4, .06, sg); } Dd.userData.sg = sg;
    const sg2 = grp(-5.8, 0, 2.0, Dd); { cyl(.08, .08, 2.4, dark, 0, 1.2, 0, sg2, 8); plane(3.4, 1.0, word(850, 250, 'ZONA ARGENTINA', '#74acdf', '#121a2c', 130, '#121a2c'), 0, 2.4, .06, sg2); }
    anchor('wallD', Dd, 0, 3.5, 0); anchor('loD', loD, 0, 2.3, 0); anchor('sgD', sg, 0, 3.2, 0); anchor('potD', potD[1], 0, 2.6, 0); }

  // ================= E. MULTAS (x=2000): potero que entra, sirena, lancha al lado, 6 multas, pila de billetes
  const E = grp(2000, 0, 0, scene); let seaE, byE, potE, ptE, loE, tkE = [], stE, stH = []; {
    seaE = SEA(E, 0x26467a, .06); byE = buoys(E, -16, -5, 16, -5, 15);
    potE = potero(E, .8, hullB); ptE = patrol(E, .8); loE = lobo(ptE, .65); loE.position.set(1.4, .65, 0); loE.rotation.y = Math.PI / 2 - .6;
    for (let i = 0; i < 6; i++) tkE.push(ticket(E, .75));
    stE = grp(3.6, 0, 2.2, E); { cyl(1.3, 1.4, .3, wood, 0, .1, 0, stE, 16); for (let i = 0; i < 12; i++) { const b = box(1.2, .2, .6, bill, (i % 2) * .15 - .07, .35 + i * .21, (i % 3) * .08, stE); b.rotation.y = i * .3; stH.push(b); } }
    anchor('potE', potE, 0, 2.8, 0); anchor('stE', stE, 0, 3.2, 0); anchor('tkE', E, -1.0, 3.2, 1.5); }

  // ================= F. APAGÓN (x=2500): 18 poteros con baliza; 10 se apagan
  const F = grp(2500, 0, 0, scene); let seaF, potF = [], beF = []; {
    seaF = SEA(F, 0x0f2448, .04);
    for (let i = 0; i < 18; i++) { const c = i % 6, r = Math.floor(i / 6); const p = potero(F, .42, [rust, hullB, toon(0x3a6a5a)][i % 3]); p.position.set(-7.5 + c * 3.0 + (r % 2) * .8, 0, -5.5 + r * 2.8); p.rotation.y = .3 + .2 * Math.sin(i); potF.push(p); beF.push(beacon(p, .5, 1.9, 0, 1.6)); }
    anchor('gridF', F, 0, 2.5, -1); }

  // ================= G. TEMPORAL (x=3000): olas, lluvia, rayo, poteros que cruzan las boyas, luces apagadas, cartel PROHIBIDO PESCAR, baliza encendida
  const G = grp(3000, 0, 0, scene); let seaG, byG, potG = [], beG = [], rainG, boltG, phG; {
    seaG = SEA(G, 0x24405c, .22, true); byG = buoys(G, -16, -1, 16, -1, 15);
    for (let i = 0; i < 4; i++) { const p = potero(G, .6, [rust, hullB, rust, toon(0x3a6a5a)][i]); potG.push(p); beG.push(beacon(p, .5, 2.0, 0, 1.4)); }
    for (let i = 0; i < 4; i++) { const c = sph(3 + i % 2, toon(0x2e3646), -9 + i * 6, 9 + (i % 2), -10, G, 12); c.scale.set(1.7, .55, 1); }
    rainG = new T.InstancedMesh(new T.BoxGeometry(.03, .8, .03), basic({ color: 0xbfd8ff, transparent: true, opacity: .55 }), 500); rainG.frustumCulled = false; G.add(rainG);
    const bp = [[0, 14], [1.2, 10], [-.6, 7], [.8, 4], [-.2, 1.5]].map(([x, y]) => new T.Vector3(6 + x, y, -9)); boltG = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(bp, false, 'catmullrom', 0), 30, .12, 6), basic({ color: 0xfff6a0 }), 0, 0, 0, G, false);
    phG = grp(.6, 0, 4.2, G); { cyl(.08, .08, 2.6, dark, 0, 1.3, 0, phG, 8); plane(2.2, 2.2, ctex(400, 400, (x) => { x.fillStyle = '#fff'; x.beginPath(); x.arc(200, 200, 190, 0, 7); x.fill(); x.fillStyle = '#ff6f5e'; x.beginPath(); x.ellipse(200, 200, 95, 45, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(280, 200); x.lineTo(340, 150); x.lineTo(340, 250); x.fill(); x.strokeStyle = '#e0392f'; x.lineWidth = 40; x.beginPath(); x.arc(200, 200, 165, 0, 7); x.stroke(); x.beginPath(); x.moveTo(85, 85); x.lineTo(315, 315); x.stroke(); }), 0, 2.9, .06, phG, { transparent: true }); }
    anchor('potG', potG[1], 0, 2.4, 0); anchor('phG', phG, 0, 4.2, 0); anchor('beG', beG[2], 0, 1.4, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, Dd, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const popS = (o, t, k, s = 1) => { o.visible = t > k; o.scale.setScalar(s * Math.max(.01, damp(t - k, 11, 5))); };
  return { outline: .0024, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx - 12, 14, -10); sun.target.position.set(sx, 0, 0); hemi.intensity = [1.35, 1.6, .9, 1.3, 1.3, 1.0, .85][id]; sun.intensity = [1.6, 2.0, .6, 1.6, 1.6, .9, .8][id]; sun.color.set(id === 0 ? 0xffb890 : 0xc8d8ff);
    if (A.visible) { seaT(seaA, t); buoyT(byA, t); bob(potA, t, 0, 0, .7); potT(potA, t, t > P.lit ? pr(t, P.lit, P.lit + .6) : .45, 0);
      fleetA.forEach((p, i) => { bob(p, t, i, 0, .6); potT(p, t, t > P.cnt + i * .12 ? 1 : (i % 4 === 0 ? 1 : 0), i, false); });
      lAnim(loA, t, { binoc: t < P.q1 - .3, look: t < P.q1 - .3 ? -.3 : .2, wow: t > P.lit && t < P.lit + 1 ? 1 : 0, clap: t > P.q2 }); bob(loA, t, 2, .35, .6); pbA.position.y = .06 * Math.sin(t * 1.9 + 2);
      const ju = t - P.jump; sqA.visible = ju > 0 && ju < 1.4; if (sqA.visible) { const u = ju / 1.4; sqA.position.set(mix(-.5, 1.5, u), -1 + 7 * u * (1 - u) * 1.3, -.6); sqA.rotation.z = -1.2 + 2.4 * u; sqT(sqA, t); }
      for (const [s, k, x] of [[q1A, P.q1, -1.25], [q2A, P.q2, 1.55]]) { popS(s, t, k, .8); s.position.set(x, (x < 0 ? 3.6 : 4.3) + .15 * Math.sin(t * 3 + k), 1.2); s.lookAt(cam.position); } }
    if (B.visible) { seaT(seaB, t); const lu = pr(t, P.swim - 1.0, P.swim + .6); lineB.forEach((d, i) => { d.visible = i / lineB.length < .15 + lu; }); B.userData.halo.scale.setScalar(4.5 + .6 * Math.sin(t * 5));
      const cu = t - P.cal; calB.visible = cu > 0; calB.position.y = mix(9, 0, cl(cu / .35) ** 2) + .4 * land(cu - .35); calB.rotation.z = .05 * Math.sin(t * 3);
      sqB.forEach((s, i) => { const u = ((t - P.swim + i * .9) / 3.2); s.visible = u > 0 && u < 1; s.position.set(B.userData.lx - 3 + u * 6.5, .5 + .15 * Math.sin(t * 4 + i), B.userData.lz - 2.4 + i * 1.5); s.rotation.set(0, 0, -Math.PI / 2); sqT(s, t, i); }); }
    if (C.visible) { seaT(seaC, t); const d = C.userData.D; for (let i = 221; i < nC; i++) { const k = (i - 221) / 55, u = t - (P.n55 + k * .9); const s = u > 0 ? Math.max(.01, damp(u, 12, 5)) * (1.3 + .3 * Math.sin(t * 6 + i)) : .001; const c = i % 23, r = Math.floor(i / 23); d.position.set(-18 + c * 1.6 + ((r * 7) % 5) * .2, .5, -16 + r * 1.5 + ((c * 3) % 4) * .15); d.rotation.set(0, 0, 0); d.scale.setScalar(s); d.updateMatrix(); lightC.setMatrixAt(i, d.matrix); d.position.y = .12; d.scale.setScalar(u > 0 ? 1 : .001); d.updateMatrix(); hullC.setMatrixAt(i, d.matrix); } lightC.instanceMatrix.needsUpdate = true; hullC.instanceMatrix.needsUpdate = true;
      const pu = pr(t, P.pref - 1.5, P.pref + 5.5); plC.position.set(mix(-14, 10, pu), 7.5, mix(-2, -7, pu)); plC.rotation.y = -.2; plC.rotation.z = .05 * Math.sin(t * 1.4); plC.userData.props.forEach((pp) => { pp.rotation.x = t * 40; }); }
    if (Dd.visible) { seaT(seaD, t); buoyT(byD, t); potD.forEach((p, i) => { bob(p, t, i, 0, .6); potT(p, t, 1, i); }); bob(ptD, t, 3, 0, .7);
      const tu = t - P.throw; tkD.visible = tu > -.4; lAnim(loD, t, { throwA: tu > -.4 && tu < .2, look: -.2, wow: tu > .5 && tu < 2 ? 1 : 0 });
      if (tu < .45) { const u = cl((tu + .4) / .85); tkD.position.set(mix(-.2, 1.2, u), mix(2.2, 3.0, u) + Math.sin(u * Math.PI) * 1.2, mix(3.0, .15, u)); tkD.rotation.set(-u * 6, u * 3, 0); } else { const v = tu - .45; tkD.position.set(1.2 + v * .6, Math.max(.1, 3.0 + 1.5 * v - 6 * v * v), .15 + v * 1.8); tkD.rotation.set(-1.4 - v * 4, 0, v * 3); }
      const hit = Math.exp(-Math.max(0, tu - .45) * 3) * (tu > .45 ? 1 : 0); wallD.material.opacity = .08 + .35 * hit + (t > P.ctrl ? .1 + .05 * Math.sin(t * 6) : 0); popS(Dd.userData.sg, t, P.throw - 1.2); }
    if (E.visible) { seaT(seaE, t); buoyT(byE, t); const cu = ease(pr(t, P.cross - 1.4, P.cross + .6)); potE.position.set(mix(-2, -1.5, cu), 0, mix(-9, -1.2, cu)); potE.rotation.y = -1.25 + .2 * cu; bob(potE, t, 1, potE.position.y, .5); potT(potE, t, 1, 0, false);
      const pu = ease(pr(t, P.cross, P.cross + 1.2)); ptE.position.set(mix(8, 2.2, pu), 0, mix(3, 1.2, pu)); ptE.rotation.y = mix(-.3, -1.5, pu) + Math.PI; bob(ptE, t, 2, 0, .6); const sr = (t * 4) % 1 < .5; ptE.userData.red.visible = sr; ptE.userData.blue.visible = !sr; lAnim(loE, t, { clap: t > P.mult, look: .3 });
      tkE.forEach((k, i) => { const u = t - (P.mult + i * .35); k.visible = u > 0; const f = cl(u / .45); k.position.set(-1.6 + (i % 3) * .9, mix(6.5, .9 + i * .05, f ** 2) + .25 * land(u - .45), 1.8 + Math.floor(i / 3) * .6); k.rotation.set(-1.3 * f, 0, (1 - f) * 2 + (i - 2.5) * .15); });
      stH.forEach((b, i) => { const on = t > P.plata + i * .12; b.visible = on; b.scale.setScalar(on ? Math.max(.01, damp(t - P.plata - i * .12, 14, 6)) : .01); }); }
    if (F.visible) { seaT(seaF, t); const off = [0, 2, 3, 5, 7, 8, 10, 13, 15, 16]; potF.forEach((p, i) => { bob(p, t, i, 0, .5); const j = off.indexOf(i), on = !(j >= 0 && t > P.dark + j * .22); potT(p, t, 1, i, false); beaT(beF[i], t, on, i * .37); }); }
    if (G.visible) { seaT(seaG, t); buoyT(byG, t); potG.forEach((p, i) => { const u = ease(pr(t, P.ent + i * .35 - 1.0, P.ent + i * .35 + 1.0)); p.position.set(-6 + i * 4.0, 0, mix(-7.5, 2.5 - (i % 2) * 1.5, u)); p.rotation.y = -Math.PI / 2 + .25 * Math.sin(i); bob(p, t, i, .15 * Math.sin(t * 1.8 + i), 2.2); potT(p, t, t > P.luz + i * .15 ? 0 : 1, i, false); beaT(beG[i], t, true, i * .3); });
      const d = new T.Object3D(); for (let i = 0; i < 500; i++) { const x = ((i * 37.1) % 30) - 15, z = ((i * 13.7) % 13) - 9, y = 12 - ((t * 14 + i * 1.37) % 13); d.position.set(x, y, z); d.rotation.z = .25; d.updateMatrix(); rainG.setMatrixAt(i, d.matrix); } rainG.instanceMatrix.needsUpdate = true;
      const fl = [P.ent - 1.2, P.luz + .8].some((k) => t > k && t < k + .16); boltG.visible = fl; if (fl) hemi.intensity = 2.4; popS(phG, t, P.proh - .1); }
  } };
}
