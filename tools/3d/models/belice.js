// Reel 23/12/2026 "Guatemala dice que medio Belice es suyo... por una carretera que nunca se hizo". Tres decorados por tiempo con P.shots [[t,"M"|"H"|"R"],...]:
//  M (x=0): Guatemala y Belice en relieve (Natural Earth), sur de Belice (desde el Sibún) que se levanta en un tira y afloja; línea de 1859. H (500): Corte de La Haya, almanaque FEB 2027, certificado 1991, cartel ½ BELICE.
//  R (1000): camino del artículo 7 que se arma y se corta en la selva, pergamino de 1859, cuenta de 1934. Personajes nuevos: QUETZAL (Guatemala) y TUCÁN (Belice), bird(par, "Q"|"T"). Esquemas, no a escala.
import { GEOL } from './_latam.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ fov: 50, sk: 0 }, p), SHOT = P.shot || 'mapa';
  cam.fov = P.fov; cam.near = .1; cam.far = 2000; cam.updateProjectionMatrix(); scene.add(cam);
  const cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, ease = K.ease, eout = (x) => 1 - (1 - cl(x)) ** 3;
  const damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const rnd = (seed) => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const cone = (r, h, m, x, y, z, par, n = 12) => mesh(new T.ConeGeometry(r, h, n), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Bitter","Anton",serif';
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  // ---------- paleta "papel de atlas"
  const INK = 0x1d3557, red = toon(0xd62839), red2 = toon(0xa81f2c), cream = toon(0xfff4dc), paper = toon(0xf3e6c8), white = toon(0xffffff), ink = toon(INK), mus = toon(0xe9b44c), oli = toon(0x6a994e), oli2 = toon(0x4a7a3a), lila = toon(0x9d79bc), sky = toon(0x6cc3e8), steel = toon(0xb9c4cf), dk = toon(0x22252b), wood = toon(0xa9683a), wood2 = toon(0x6d4326), conc = toon(0xe8e4da), conc2 = toon(0xc9c3b4), org = toon(0xf28c28), pink = toon(0xf4a6b8), sand = toon(0xe8cf98);
  const SKY = { dia: skT('#5fb4e6', '#bfe6f5', '#fff3d6'), atlas: skT('#e9dcc0', '#f3e9d2', '#fbf4e4'), selva: skT('#3aa5c9', '#a8e0d8', '#f4f7cf'), noche: skT('#0c1430', '#243b6b', '#6b6fa3'), alba: skT('#3b4f8f', '#f29e8e', '#ffe0a8'), tarde: skT('#ff9d6b', '#ffc98a', '#fff0c0'), corte: skT('#7aa7d9', '#cfe3f5', '#fbf4e4') };
  const hemi = new T.HemisphereLight(0xf6fdff, 0xc9b68a, 1.5); scene.add(hemi); const sun = new T.DirectionalLight(0xfff0d4, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 160; } scene.add(sun, sun.target);
  // ---------- banderas (canvas)
  const FL = {
    EC: ctex(270, 180, (x) => { x.fillStyle = '#ffd100'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#034ea2'; x.fillRect(0, 90, 270, 45); x.fillStyle = '#ed1c24'; x.fillRect(0, 135, 270, 45); x.fillStyle = '#6b4a2a'; x.beginPath(); x.ellipse(135, 92, 24, 32, 0, 0, 7); x.fill(); x.fillStyle = '#7fc8f8'; x.beginPath(); x.ellipse(135, 96, 15, 20, 0, 0, 7); x.fill(); x.fillStyle = '#3a8a3a'; x.fillRect(122, 104, 26, 10); x.fillStyle = '#4a3a2a'; x.beginPath(); x.moveTo(100, 58); x.lineTo(135, 66); x.lineTo(170, 58); x.lineTo(135, 76); x.fill(); }),
    PE: ctex(270, 180, (x) => { x.fillStyle = '#d91023'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); }),
    AR: ctex(270, 180, (x) => { x.fillStyle = '#75aadb'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 17, 0, 7); x.fill(); }),
    UY: ctex(270, 180, (x) => { for (let i = 0; i < 9; i++) { x.fillStyle = i % 2 ? '#1f5fc4' : '#fff'; x.fillRect(0, i * 20, 270, 20); } x.fillStyle = '#fff'; x.fillRect(0, 0, 100, 100); x.fillStyle = '#f7b41b'; x.beginPath(); x.arc(50, 50, 24, 0, 7); x.fill(); }),
    CR: ctex(270, 180, (x) => { const s = [['#002b7f', 30], ['#fff', 30], ['#ce1126', 60], ['#fff', 30], ['#002b7f', 30]]; let y = 0; for (const [c, h] of s) { x.fillStyle = c; x.fillRect(0, y, 270, h); y += h; } }),
    NI: ctex(270, 180, (x) => { x.fillStyle = '#0067c6'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#c8a400'; x.beginPath(); x.moveTo(135, 72); x.lineTo(150, 106); x.lineTo(120, 106); x.fill(); }),
    BR: ctex(270, 180, (x) => { x.fillStyle = '#119b48'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd91f'; x.beginPath(); x.moveTo(135, 18); x.lineTo(250, 90); x.lineTo(135, 162); x.lineTo(20, 90); x.fill(); x.fillStyle = '#1b3f9c'; x.beginPath(); x.arc(135, 90, 40, 0, 7); x.fill(); }),
    FR: ctex(270, 180, (x) => { x.fillStyle = '#0055a4'; x.fillRect(0, 0, 90, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); x.fillStyle = '#ef4135'; x.fillRect(180, 0, 90, 180); }),
    CL: ctex(270, 180, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? 9 : 22; x.lineTo(45 + Math.cos(a) * q, 45 + Math.sin(a) * q); } x.fill(); }),
    GT: ctex(270, 180, (x) => { x.fillStyle = '#4997d0'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); }),
    BZ: ctex(270, 180, (x) => { x.fillStyle = '#ce1126'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#003f87'; x.fillRect(0, 14, 270, 152); x.fillStyle = '#fff'; x.beginPath(); x.arc(135, 90, 52, 0, 7); x.fill(); x.fillStyle = '#2e8b3e'; x.beginPath(); x.arc(135, 90, 40, 0, 7); x.fill(); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, mus, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const label = (s, fg = '#1d3557', bg = '#fff4dc', w = 640) => ctex(w, 180, (x) => { x.fillStyle = bg; x.beginPath(); x.roundRect(6, 6, w - 12, 168, 40); x.fill(); x.lineWidth = 10; x.strokeStyle = fg; x.stroke(); x.fillStyle = fg; x.textAlign = 'center'; x.font = `800 108px ${FF}`; x.fillText(s, w / 2, 128, w - 60); });
  const sign = (par, s, x, y, z, w = 3.2, fg, bg) => { const g = grp(x, y, z, par); plane(w, w * 180 / 640, label(s, fg, bg), 0, 0, 0, g); return g; };
  // ---------- árboles y cosas
  const R = rnd(11);
  const palm = (par, x, z, s = 1) => { const g = grp(x, 0, z, par); const tr = cyl(.09, .14, 2.6, wood, 0, 1.3, 0, g, 8); tr.rotation.z = .12; for (let i = 0; i < 7; i++) { const l = mesh(new T.ConeGeometry(.22, 1.7, 4), oli, .16, 2.6, 0, g); l.rotation.set(0, i * .9, 1.45); l.position.x += Math.cos(i * .9) * .55; l.position.z -= Math.sin(i * .9) * .55; } g.scale.setScalar(s); return g; };
  const bush = (par, x, z, s = 1, m = oli) => { const g = grp(x, 0, z, par); for (let i = 0; i < 4; i++) sph(.6 - i * .08, i % 2 ? m : oli2, Math.cos(i * 2.1) * .4, .45 + i * .12, Math.sin(i * 2.1) * .4, g, 12); g.scale.setScalar(s); return g; };
  const jtree = (par, x, z, s = 1) => { const g = grp(x, 0, z, par); cyl(.13, .2, 2.2, wood2, 0, 1.1, 0, g, 8); for (let i = 0; i < 5; i++) sph(.75 - i * .06, i % 2 ? oli : oli2, Math.cos(i * 1.7) * .55, 2.3 + (i % 3) * .3, Math.sin(i * 1.7) * .55, g, 12); g.scale.setScalar(s); return g; };
  const cloud = (par, x, y, z, s) => { const g = grp(x, y, z, par), m = basic({ color: 0xffffff }); [[0, 0, 1], [1.1, -.1, .75], [-1.1, -.15, .8], [.3, .5, .7]].forEach((q) => sph(q[2], m, q[0], q[1], 0, g, 14).castShadow = false); g.scale.set(s * 1.3, s * .8, s * .5); g.userData.x = x; return g; };
  const water = (par, w, d, c, x = 0, z = 0, y = 0) => { const g = new T.PlaneGeometry(w, d, 60, 40); g.rotateX(-Math.PI / 2); const m = mesh(g, lam(c, { flatShading: true }), x, y, z, par, false); m.receiveShadow = true; m.userData.wav = true; return m; };
  const waveWater = (m, t, a = .08) => { const q = m.geometry.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i); q.setY(i, a * Math.sin(x * .9 + t * 1.8) + a * .7 * Math.cos(z * 1.1 - t * 1.3)); } q.needsUpdate = true; m.geometry.computeVertexNormals(); };
  const person = (par, c, s = 1, hat = ink) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); mesh(new T.CapsuleGeometry(.34, .6, 6, 14), toon(c), 0, .76, 0, g); const h = grp(0, 1.55, 0, g); sph(.32, toon(0xd9a07a), 0, 0, 0, h, 16); if (hat) { mesh(new T.SphereGeometry(.35, 16, 8, 0, 6.2832, 0, 1.5), hat, 0, .07, 0, h); } for (const q of [-1, 1]) sph(.05, dk, q * .12, -.02, .3, h, 8); const ar = [-1, 1].map((q) => { const a = grp(q * .34, 1.05, 0, g); mesh(new T.CapsuleGeometry(.09, .42, 4, 10), toon(c), 0, -.28, 0, a); return a; }); g.userData = { h, ar }; return g; };
  const soldier = (par, c = 0x5f7a3a, s = 1) => { const g = person(par, c, s, toon(0x3f5a2a)); const gun = box(.08, .08, .7, dk, .38, 1.0, .2, g); gun.rotation.x = -.6; return g; };
  const march = (g, t, k = 1) => { g.userData.ar.forEach((a, i) => { a.rotation.x = k * .7 * Math.sin(t * 9 + i * Math.PI); }); g.position.y = k * .08 * hop(t, 9); };
  // ---------- HITO: mojón de cemento con ojos (mira a +z)
  function hito(par, s = 1, c1 = 0xd62839, c2 = 0xffffff) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], arms: [] };
    box(.9, 1.6, .9, conc, 0, 1.25, 0, b); const top = mesh(new T.CylinderGeometry(.0, .66, .45, 4), conc2, 0, 2.28, 0, b); top.rotation.y = Math.PI / 4;
    u.band = [box(.92, .22, .92, toon(c1), 0, 1.86, 0, b), box(.92, .22, .92, toon(c2), 0, 1.64, 0, b)];
    const pl = plane(.62, .28, label('HITO', '#1d3557', '#fff4dc', 400), 0, .9, .456, b); u.pl = pl;
    u.eyes = []; u.lids = []; for (const q of [-1, 1]) { const e = grp(q * .2, 1.32, .46, b); sph(.15, white, 0, 0, 0, e, 14).scale.z = .6; sph(.075, dk, 0, -.01, .07, e, 10); sph(.025, basic({ color: 0xffffff }), .03, .03, .12, e, 6); u.eyes.push(e); const ld = sph(.158, conc2, 0, 0, 0, e, 14); ld.scale.z = .62; u.lids.push(ld); const br = box(.22, .05, .05, dk, q * .2, 1.55, .47, b); br.rotation.z = -q * .15; u.arms.length; (u.brows = u.brows || []).push(br); }
    const mo = mesh(new T.TorusGeometry(.11, .03, 6, 12, Math.PI), dk, 0, 1.1, .46, b); mo.rotation.z = Math.PI; u.mo = mo;
    for (const q of [-1, 1]) { const l = grp(q * .25, .45, 0, g); cyl(.09, .09, .45, dk, 0, -.22, 0, l, 8); const f = box(.26, .12, .38, red2, 0, -.44, .07, l); u.legs.push(l); const a = grp(q * .5, 1.45, 0, b); mesh(new T.CapsuleGeometry(.075, .45, 4, 8), conc2, 0, -.28, 0, a); sph(.1, white, 0, -.58, 0, a, 8); a.rotation.z = q * .25; u.arms.push(a); }
    u.b = b; g.userData = u; return g;
  }
  const hAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11; u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); }); u.b.position.y = w * .07 * Math.abs(Math.sin(q)) + (o.jump || 0); u.b.rotation.z = .05 * Math.sin(t * 2) + w * .05 * Math.sin(q); u.arms.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.up ? 2.6 + .3 * Math.sin(t * 12 + i) : .25 + w * .2 * Math.sin(q + i)); a.rotation.x = o.point && i ? -1.4 : w * .6 * Math.sin(q + i * Math.PI + Math.PI); }); const bl = (t % 3.1) < .1 ? 1 : 0; u.lids.forEach((l) => { l.visible = bl > 0; }); const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = 1.55 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.35 : .15); }); u.mo.scale.y = o.sad ? -1 : 1; u.mo.position.y = o.sad ? 1.06 : 1.1; };
  // hito que sigue una ruta: kf [[t, x, z, ry?]] -> posición, salto al llegar
  const hPath = (g, t, kf, base = 0) => { if (!kf || !kf.length) return 0; let i = 0; while (i < kf.length - 2 && t >= kf[i + 1][0]) i++; const a = kf[i], b = kf[Math.min(i + 1, kf.length - 1)]; const u = b === a ? 1 : cl((t - a[0]) / Math.max(.01, b[0] - a[0])), e = ease(u), mv = u > 0 && u < 1 && (a[1] !== b[1] || a[2] !== b[2]); const x = mix(a[1], b[1], e), z = mix(a[2], b[2], e); const jump = mv && b[4] ? Math.sin(u * Math.PI) * b[4] : 0; g.position.set(x, base + jump, z); const ry = b[3] !== undefined && b[3] !== null ? b[3] : mv ? Math.atan2(b[1] - a[1], b[2] - a[2]) : (a[3] ?? 0); g.rotation.y = mv ? Math.atan2(b[1] - a[1], b[2] - a[2]) : (b[3] ?? a[3] ?? 0); return mv ? 1 : 0; };
  // ---------- AVES PERSONAJE: QUETZAL (Guatemala) y TUCÁN (Belice), miran a +z
  function bird(par, kind, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [], kind };
    const Q = kind === 'Q';
    const cBody = Q ? toon(0x19a85a) : toon(0x1b1b22), cBelly = Q ? toon(0xe02b3a) : toon(0xffd23f), cHead = Q ? toon(0x22c46a) : toon(0x1b1b22);
    const body = sph(.62, cBody, 0, 1.15, 0, b, 22); body.scale.set(1, 1.15, .95);
    const belly = sph(.5, cBelly, 0, Q ? .98 : 1.3, .22, b, 18); belly.scale.set(.95, Q ? .9 : .75, .7);
    const h = grp(0, 2.05, .05, b); sph(.46, cHead, 0, 0, 0, h, 20); u.h = h;
    if (Q) { for (let i = 0; i < 5; i++) { const c = cone(.09, .45, toon(0x2fd97a), (i - 2) * .09, .45, -.05 - Math.abs(i - 2) * .04, h, 6); c.rotation.x = -.5; c.rotation.z = (i - 2) * -.18; } cone(.1, .3, toon(0xffd23f), 0, -.05, .5, h, 8).rotation.x = Math.PI / 2; }
    else { const bk = grp(0, -.02, .32, h); const seg = [[0x7ac943, .0], [0xff8a1f, .32], [0xe02b3a, .62]]; seg.forEach(([c, z], i) => { const m = mesh(new T.CapsuleGeometry(.2 - i * .035, .32, 6, 12), toon(c), 0, -i * .05, .25 + z, bk); m.rotation.x = Math.PI / 2 + .25; m.scale.set(1, 1, 1.25); }); const tip = sph(.14, toon(0xe02b3a), 0, -.2, 1.15, bk, 10); tip.scale.set(.9, .8, 1.1); u.bk = bk; }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .2, .1, .36, h); if (!Q) sph(.15, toon(0x9be564), 0, 0, -.02, e, 12); sph(.12, white, 0, 0, .02, e, 12); sph(.065, dk, 0, -.005, .1, e, 10); sph(.022, basic({ color: 0xffffff }), .025, .03, .15, e, 6); u.eyes.push(e); const br = box(.2, .045, .045, dk, q * .2, .27, .4, h); (u.brows = u.brows || []).push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .6, 1.4, 0, b); const wm = sph(.42, Q ? toon(0x13874a) : toon(0x2a2a33), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0xf0a030), 0, -.25, 0, l, 6); for (const a of [-.5, 0, .5]) { const toe = box(.06, .05, .28, toon(0xf0a030), Math.sin(a) * .1, -.5, .1, l); toe.rotation.y = a; } u.legs.push(l); }
    if (Q) { u.tail = []; for (const q of [-1, 1]) { const tg = grp(q * .08, .7, -.45, b); for (let i = 0; i < 6; i++) { const f = box(.16 - i * .012, .03, .5, toon(i % 2 ? 0x19a85a : 0x2fd97a), 0, -.05 - i * .06 * i * .3, -.25 - i * .45, tg); f.rotation.x = -.12 * i; } u.tail.push(tg); } }
    else { const tl = box(.4, .1, .7, toon(0x1b1b22), 0, .7, -.6, b); tl.rotation.x = .5; const rt = box(.36, .08, .2, toon(0xe02b3a), 0, .62, -.42, b); rt.rotation.x = .5; }
    u.b = b; g.userData = u; return g;
  }
  const bAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); });
    u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .35 * Math.abs(Math.sin(t * 7)) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2) + w * .06 * Math.sin(q); u.b.rotation.x = o.pull ? -.32 + .06 * Math.sin(t * 9) : 0;
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.pull ? 1.2 : o.up ? 2.4 + .3 * Math.sin(t * 12 + i) : o.shake ? 1.1 + (i ? .25 * Math.sin(t * 16) : 0) : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.pull ? -1.1 : o.shake && i ? -1.2 : 0; });
    const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .27 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.4 : .12); });
    u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.7); u.h.rotation.x = o.sad ? .3 : 0;
    if (u.tail) u.tail.forEach((tg, i) => { tg.rotation.y = .12 * Math.sin(t * 4 + i); tg.rotation.x = .08 * Math.sin(t * 3 + i); }); };
  const rope = (par, m = mus) => { const r = cyl(.06, .06, 1, m, 0, 0, 0, par, 8); r.castShadow = false; return r; };
  const setRope = (r, a, b) => { const d = new T.Vector3().subVectors(b, a); r.position.copy(a).addScaledVector(d, .5); r.scale.set(1, d.length(), 1); r.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); };
  const nmT = (s, col = '#1d3557') => ctex(1024, 200, (x) => { x.font = `900 150px ${FF}`; x.textAlign = 'center'; x.lineJoin = 'round'; x.lineWidth = 22; x.strokeStyle = 'rgba(255,250,235,.95)'; x.strokeText(s, 512, 150, 1000); x.fillStyle = col; x.fillText(s, 512, 150, 1000); });
  const gs = {};
  // ================= M = MAPA (x=0): Guatemala y Belice en relieve (Natural Earth 1:50m), 1 u = 0,25°. Belice partido en el río Sibún (≈17,35° S)
  const M = grp(0, 0, 0, scene); gs.M = M; const BX = (lo) => (lo + 89) * 4, BZ = (la) => -(la - 16.5) * 4; const SPLIT = 17.35;
  let bzN, bzS, gtM, qM, tM, ropeQ, ropeT, stake, border, flagClaim, posts = [], nmBZ, sea;
  { sea = water(M, 300, 220, 0x5ec8e0, 0, 0, -.05);
    const sl = (r, m1, m2, par, d = .6) => { const s = new T.Shape(); r.forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](BX(a), -BZ(b))); const geo = new T.ExtrudeGeometry(s, { depth: d, bevelEnabled: false }); geo.rotateX(-Math.PI / 2); return mesh(geo, [m1, m2], 0, 0, 0, par); };
    for (const [k, c] of [['MX', 0xf1e3b8], ['HN', 0xd9e8b0], ['SV', 0xe6d3ef]]) { const g = grp(0, 0, 0, M); for (const r of GEOL[k]) sl(r, toon(c), toon(new T.Color(c).multiplyScalar(.75).getHex()), g, .4); }
    gtM = grp(0, 0, 0, M); for (const r of GEOL.GT) sl(r, toon(0x8fd16f), toon(0x5e9a48), gtM, .5);
    const bzTop = toon(0xe8484f), bzTopS = toon(0xf3a23a); bzN = grp(0, 0, 0, M); bzS = grp(0, 0, 0, M);
    for (const r of GEOL.BZ) { const n = r.map(([a, b]) => [a, Math.max(b, SPLIT)]), s = r.map(([a, b]) => [a, Math.min(b, SPLIT)]); sl(n, bzTop, toon(0xa0222a), bzN, .7); sl(s, bzTopS, toon(0xb8651a), bzS, .7); }
    bzS.userData.top = bzTopS;
    const nm = (s, lo, la, sz, col) => { const pl = plane(sz * 5, sz * 5 * 200 / 1024, nmT(s, col), BX(lo), 1.0, BZ(la), M, { transparent: true, depthWrite: false }); pl.rotation.x = -Math.PI / 2; return pl; };
    nm('GUATEMALA', -89.05, 15.6, .75, '#1f5a2a'); nmBZ = nm('BELICE', -88.6, 17.75, 1.05, '#a0222a'); nm('MÉXICO', -90.8, 18.3, 1.3); nm('HONDURAS', -87.4, 15.0, 1.0); nm('MAR CARIBE', -87.2, 16.9, .95, '#126b85');
    // línea de 1859 (de Garbutt's Falls al norte y al sur hasta el Sarstún): esquema
    const pts = [[-89.14, 17.82], [-89.15, 17.0], [-89.18, 16.3], [-89.22, 15.9], [-88.92, 15.89]].map(([a, b]) => new T.Vector3(BX(a), .85, BZ(b)));
    border = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 80, .11, 8), basic({ color: 0xffe14d }), 0, 0, 0, M, false); border.visible = false;
    for (let i = 0; i < 6; i++) { const p = pts[0].clone().lerp(pts[3], i / 5); const g = grp(p.x, .7, p.z, M); cyl(.07, .07, 1.0, wood2, 0, .5, 0, g, 6); box(.36, .26, .05, cream, 0, 1.0, 0, g); posts.push(g); }
    stake = grp(BX(-88.62), .7, BZ(16.55), bzS); cyl(.12, .12, 1.4, wood2, 0, .7, 0, stake, 8); sph(.18, mus, 0, 1.4, 0, stake, 10);
    flagClaim = flagOn(bzS, 'GT', BX(-88.75), .7, BZ(16.35), .55);
    qM = bird(M, 'Q', .85); tM = bird(M, 'T', .85); ropeQ = rope(M); ropeT = rope(M, toon(0xffe9a8));
    anchor('mBZ', M, BX(-88.6), 1, BZ(17.9)); anchor('mGT', M, BX(-90.4), 1, BZ(15.4)); anchor('sur', M, BX(-88.6), 1.4, BZ(16.6)); anchor('linea', M, BX(-89.15), 1, BZ(16.9)); }
  // ================= H = LA HAYA (x=500): palacio de la Corte, mazo, balanza con banderas, almanaque, certificado de 1991, cartel ½ BELICE
  const H = grp(500, 0, 0, scene); gs.H = H; let gav, bal, cal, cert, half, qH, tH, stampC;
  { const fl = mesh(new T.PlaneGeometry(400, 300), lam(0xbfdc8f), 0, 0, -40, H); fl.rotation.x = -Math.PI / 2; const plaza = mesh(new T.PlaneGeometry(26, 14), lam(0xe9dcbc), 0, .01, -4, H, false); plaza.rotation.x = -Math.PI / 2;
    const pal = grp(0, 0, -14, H); box(22, 1, 8, cream, 0, .5, 0, pal); box(20, 6, 6, toon(0xc97b54), 0, 4, -.5, pal); for (let i = 0; i < 8; i++) cyl(.4, .45, 5.6, white, -8.4 + i * 2.4, 3.8, 2.8, pal, 14); const rf = new T.Shape(); rf.moveTo(-11, 0); rf.lineTo(11, 0); rf.lineTo(0, 3); rf.closePath(); mesh(new T.ExtrudeGeometry(rf, { depth: 7, bevelEnabled: false }), cream, 0, 6.6, -3.5, pal); const tw = grp(8.5, 0, -1, pal); box(3, 13, 3, toon(0xc97b54), 0, 6.5, 0, tw); cone(2.3, 3.5, toon(0x4a7a6a), 0, 14.7, 0, tw, 4).rotation.y = Math.PI / 4; sign(pal, 'CORTE INTERNACIONAL DE JUSTICIA', 0, 7.6, 3.6, 12);
    for (let i = 0; i < 10; i++) jtree(H, -13 + (i % 5) * 1.2 + (i > 4 ? 26 - 4.8 : 0), -8 + (i % 2) * 2, 1.2);
    gav = grp(5.2, 0, 1.2, H); { cyl(1.1, 1.2, .45, wood2, 0, .22, 0, gav, 20); const hm = grp(0, 2.2, 0, gav); const hd = cyl(.42, .42, 1.6, wood, 0, 0, 0, hm, 16); hd.rotation.z = Math.PI / 2; for (const q of [-1, 1]) cyl(.45, .45, .14, mus, q * .68, 0, 0, hm, 16).rotation.z = Math.PI / 2; cyl(.11, .11, 2.4, wood, 0, 1.2, 0, hm, 8); gav.userData.hm = hm; }
    bal = grp(-4.8, 0, .6, H); { cyl(.12, .16, 3.4, mus, 0, 1.7, 0, bal, 10); cyl(.7, .8, .2, mus, 0, .1, 0, bal, 16); const beam = grp(0, 3.4, 0, bal); box(4.2, .12, .12, mus, 0, 0, 0, beam); const pans = [-1, 1].map((q) => { const p = grp(q * 2, 0, 0, beam); cyl(.01, .01, 1.2, dk, 0, -.6, 0, p, 4); cyl(.7, .5, .12, mus, 0, -1.25, 0, p, 16); flagOn(p, q < 0 ? 'GT' : 'BZ', 0, -1.2, 0, .32); return p; }); bal.userData = { beam, pans }; }
    cal = grp(0, 0, 0, H); { const pg = plane(3.4, 4, ctex(340, 400, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 340, 400); x.fillStyle = '#e02b3a'; x.fillRect(0, 0, 340, 110); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `800 64px ${FF}`; x.fillText('FEBRERO', 170, 82); x.fillStyle = '#1d3557'; x.font = `900 150px ${FF}`; x.fillText('2027', 170, 270); x.font = `600 34px ${FF}`; x.fillText('AUDIENCIAS', 170, 345); for (let i = 0; i < 2; i++) { x.fillStyle = '#888'; x.beginPath(); x.arc(90 + i * 160, 18, 10, 0, 7); x.fill(); } }), 0, 0, 0, cal); }
    cert = grp(0, 0, 0, H); { plane(3.6, 2.5, ctex(560, 390, (x) => { x.fillStyle = '#fff6dc'; x.fillRect(0, 0, 560, 390); x.strokeStyle = '#b8862b'; x.lineWidth = 14; x.strokeRect(12, 12, 536, 366); x.fillStyle = '#1d3557'; x.textAlign = 'center'; x.font = `800 50px ${FF}`; x.fillText('GUATEMALA RECONOCE', 280, 92); x.font = `900 80px ${FF}`; x.fillText('BELICE', 280, 180); x.font = `700 46px ${FF}`; x.fillText('COMO ESTADO · 1991', 280, 250); }), 0, 0, 0, cert); stampC = plane(1.3, 1.3, ctex(200, 200, (x) => { x.strokeStyle = '#2a9d8f'; x.lineWidth = 12; x.beginPath(); x.arc(100, 100, 84, 0, 7); x.stroke(); x.fillStyle = '#2a9d8f'; x.textAlign = 'center'; x.font = `900 40px ${FF}`; x.fillText('✔ OK', 100, 116); }), 1.2, -.75, .02, cert, { transparent: true }); }
    half = grp(0, 0, 0, H); { plane(2.6, 1.6, ctex(400, 246, (x) => { x.fillStyle = '#4fa3e0'; x.beginPath(); x.roundRect(4, 4, 392, 238, 30); x.fill(); x.lineWidth = 10; x.strokeStyle = '#1d3557'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `900 110px ${FF}`; x.fillText('½', 200, 120); x.font = `900 70px ${FF}`; x.fillText('BELICE', 200, 210); }), 0, 0, 0, half); cyl(.05, .05, 1.8, wood2, 0, -1.5, 0, half, 6); }
    qH = bird(H, 'Q', .9); tH = bird(H, 'T', .9);
    anchor('corte', pal, 0, 7.6, 4); anchor('cal', cal, 0, 2.1, 0); anchor('qH', qH, 0, 2.8, 0); anchor('tH', tH, 0, 2.8, 0); anchor('cert', cert, 0, 1.3, 0); }
  // ================= R = CAMINO (x=1000): selva, cartel GUATEMALA al oeste, el mar Caribe al este; camino del artículo 7 que se arma y se corta; pergamino de 1859; la cuenta de 1934
  const Rg = grp(1000, 0, 0, scene); gs.R = Rg; const tiles = []; let scroll, scrollP, rodB, bill, coins = [], cone1, barrier, qR, tR, sgn;
  { const gd = mesh(new T.PlaneGeometry(400, 300), lam(0x5d9b48), 0, 0, -40, Rg); gd.rotation.x = -Math.PI / 2; const beach = mesh(new T.PlaneGeometry(10, 60), lam(0xf1dca0), 17, .02, 0, Rg, false); beach.rotation.x = -Math.PI / 2; Rg.userData.sea = water(Rg, 120, 140, 0x3fc1d9, 80, 0, .05);
    for (let i = 0; i < 9; i++) { const m = sph(1, lam([0x4f8a3e, 0x6aa84f, 0x3f7a35][i % 3]), -60 + i * 12, -2, -30 - (i % 3) * 8, Rg, 22); m.scale.set(12, 8 + (i % 4) * 3, 8); m.castShadow = false; }
    const r = rnd(9); for (let i = 0; i < 70; i++) { const x = -26 + r() * 42, z = -(2.8 + r() * 12); if (x > 14) continue; (i % 3 ? jtree : palm)(Rg, x, z, .8 + r() * .7); } for (let i = 0; i < 16; i++) bush(Rg, -24 + i * 2.6, 2.4 + (i % 3) * .5, .45 + (i % 2) * .15);
    for (let i = 0; i < 4; i++) palm(Rg, 15.5 + (i % 2), -12 + i * 3.5, 1.1);
    const rt = ctex(256, 512, (x) => { x.fillStyle = '#5b5f66'; x.fillRect(0, 0, 256, 512); x.fillStyle = '#ffd23f'; x.fillRect(116, 40, 24, 180); x.fillRect(116, 300, 24, 180); x.fillStyle = '#f4f1e8'; x.fillRect(8, 0, 12, 512); x.fillRect(236, 0, 12, 512); });
    for (let i = 0; i < 26; i++) { const tl = mesh(new T.BoxGeometry(1.2, .14, 2.6), [lam(0x44474d), lam(0x44474d), basic({ map: rt }), lam(0x44474d), lam(0x44474d), lam(0x44474d)], -14 + i * 1.2, .07, 0, Rg); tl.userData.x = tl.position.x; tiles.push(tl); }
    sgn = grp(-15.5, 0, 2.2, Rg); cyl(.08, .08, 3, wood2, -1.2, 1.5, 0, sgn, 6); cyl(.08, .08, 3, wood2, 1.2, 1.5, 0, sgn, 6); plane(3.2, 1.1, ctex(512, 176, (x) => { x.fillStyle = '#1f7a3a'; x.beginPath(); x.roundRect(4, 4, 504, 168, 24); x.fill(); x.lineWidth = 8; x.strokeStyle = '#fff'; x.stroke(); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `800 64px ${FF}`; x.fillText('GUATEMALA', 256, 80); x.font = `600 44px ${FF}`; x.fillText('→ CARIBE', 256, 140); }), 0, 2.6, .05, sgn);
    cone1 = grp(0, 0, 0, Rg); cone(.35, .9, org, 0, .45, 0, cone1, 14); cyl(.36, .3, .12, white, 0, .45, 0, cone1, 14); box(.8, .06, .8, org, 0, .03, 0, cone1);
    barrier = grp(0, 0, 0, Rg); for (const q of [-1, 1]) box(.14, 1.1, .14, white, 0, .55, q * 1.1, barrier); box(.16, .3, 2.6, ctex ? basic({ map: ctex(256, 32, (x) => { for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#fff' : '#e02b3a'; x.fillRect(i * 32, 0, 32, 32); } }) }) : red, 0, 1.0, 0, barrier);
    // pergamino 1859: plano que se despliega con dos rodillos
    scroll = grp(0, 6, 0, Rg); scrollP = plane(4.4, 3, ctex(560, 400, (x) => { x.fillStyle = '#f3dfb0'; x.fillRect(0, 0, 560, 400); x.fillStyle = 'rgba(160,110,50,.25)'; for (let i = 0; i < 30; i++) { x.beginPath(); x.arc((i * 97) % 560, (i * 53) % 400, 6 + i % 9, 0, 7); x.fill(); } x.fillStyle = '#5a3818'; x.textAlign = 'center'; x.font = `800 58px ${FF}`; x.fillText('TRATADO · 1859', 280, 80); x.font = `600 30px ${FF}`; x.fillText('Guatemala y Gran Bretaña', 280, 125); x.fillStyle = '#b3261e'; x.font = `800 48px ${FF}`; x.fillText('ARTÍCULO 7:', 280, 205); x.fillStyle = '#5a3818'; x.font = `600 36px ${FF}`; x.fillText('un camino desde Guatemala', 280, 258); x.fillText('hasta la costa del Atlántico,', 280, 302); x.fillText('cerca de Belice', 280, 346); }), 0, 0, 0, scroll);
    const rodA = cyl(.13, .13, 4.8, wood2, 0, 1.5, 0, scroll, 10); rodA.rotation.z = Math.PI / 2; rodB = cyl(.13, .13, 4.8, wood2, 0, -1.5, 0, scroll, 10); rodB.rotation.z = Math.PI / 2;
    bill = grp(0, 0, 0, Rg); plane(2.6, 4.4, ctex(300, 508, (x) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, 300, 508); for (let i = 0; i < 15; i++) { x.fillStyle = '#ffffff'; x.beginPath(); x.moveTo(i * 20, 508); x.lineTo(i * 20 + 10, 494); x.lineTo(i * 20 + 20, 508); x.fill(); } x.fillStyle = '#1d3557'; x.textAlign = 'center'; x.font = `900 52px ${FF}`; x.fillText('CUENTA', 150, 70); x.font = `600 26px ${FF}`; x.fillText('Guatemala · 1934', 150, 110); x.fillText('½ camino de 1859', 150, 160); x.strokeStyle = '#1d3557'; x.setLineDash([8, 8]); x.lineWidth = 3; x.beginPath(); x.moveTo(20, 190); x.lineTo(280, 190); x.stroke(); x.fillStyle = '#b3261e'; x.font = `900 68px ${FF}`; x.fillText('£50.000', 150, 270); x.fillStyle = '#1d3557'; x.font = `700 30px ${FF}`; x.fillText('+ intereses', 150, 330); x.fillText('desde 1859', 150, 368); x.font = `800 34px ${FF}`; x.fillText('A PAGAR: ???', 150, 450); }), 0, 0, 0, bill);
    for (let i = 0; i < 18; i++) { const c = cyl(.28, .28, .08, toon(0xf2c230), 0, 0, 0, Rg, 16); c.userData.k = i; c.visible = false; coins.push(c); }
    qR = bird(Rg, 'Q', .9); tR = bird(Rg, 'T', .9);
    anchor('cartel', sgn, 0, 3.4, 0); anchor('qR', qR, 0, 2.8, 0); anchor('tR', tR, 0, 2.8, 0); anchor('bill', bill, 0, 2.3, 0); anchor('fin', Rg, -2.6, .3, 0); anchor('mar', Rg, 18, .5, 0); }
  const clouds = []; for (const par of [H, Rg]) for (let i = 0; i < 4; i++) clouds.push(cloud(par, -20 + i * 14, 14 + i % 2 * 3, -50, 3 + i % 2));
  SKY.trop = skT('#2aa7de', '#9fe0f0', '#fff6d0');
  const cams = P.cam || [[0, 0, 10, 20, 0, 0, 0]], SH = P.shots || [[0, 'M']], OFF = { M: 0, H: 500, R: 1000 };
  const shotAt = (t) => { let s = SH[0][1]; for (const q of SH) if (t >= q[0]) s = q[1]; return s; };
  const camAt = (t, ox) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[Math.min(i + 1, cams.length - 1)], u = b[7] === 'cut' || a === b ? (t >= b[0] ? 1 : 0) : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (j) => a[j] + (b[j] - a[j]) * u; cam.position.set(ox + q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(ox + q(4), q(5), q(6)); };
  const kf = (t, k, d) => { if (!k || !k.length) return d; let i = 0; while (i < k.length - 2 && t >= k[i + 1][0]) i++; const a = k[i], b = k[Math.min(i + 1, k.length - 1)], u = b === a ? 1 : ease(cl((t - a[0]) / Math.max(.01, b[0] - a[0]))); return a.slice(1).map((v, j) => mix(v, b[j + 1], u)); };
  const V = (x, y, z) => new T.Vector3(x, y, z);
  const blue = new T.Color(0x8fd16f), orange = new T.Color(0xf3a23a);
  return { outline: .0024, anchors: an, seek(t) {
    const sh = shotAt(t), ox = OFF[sh]; Object.entries(gs).forEach(([k, g]) => { g.visible = k === sh; }); camAt(t, ox);
    scene.background = sh === 'M' ? SKY.atlas : SKY.trop;
    sun.position.set(ox + 12, 28, 18); sun.target.position.set(ox, 0, 0); const sc = sh === 'M' ? 34 : 26; sun.shadow.camera.left = sun.shadow.camera.bottom = -sc; sun.shadow.camera.right = sun.shadow.camera.top = sc; sun.shadow.camera.updateProjectionMatrix();
    flags.forEach((f) => wave(f, t)); clouds.forEach((c, i) => { c.position.x = c.userData.x + t * (.3 + .08 * i); });
    if (sh === 'M') { waveWater(sea, t, .03);
      // tira y afloja: sur de Belice que se levanta y se mueve; claim = se pinta de azul; firme = baja y se enciende la línea de 1859
      const tug = (t > (P.tug0 ?? -1) && t < (P.tug1 ?? 99)) || (t > (P.tug2 ?? 99) && t < (P.tug3 ?? 99)) || t > (P.tug4 ?? 99);
      const cl_ = pr(t, P.claim ?? 99, (P.claim ?? 99) + .6) * (1 - pr(t, P.firm ?? 99, (P.firm ?? 99) + .5));
      const lift = tug ? .9 + .15 * Math.sin(t * 5) : cl_ > 0 ? 1.1 * cl_ : 0; const sway = tug ? .45 * Math.sin(t * 2.6) : -.4 * cl_;
      bzS.position.set(sway, lift, 0); bzS.rotation.z = tug ? .04 * Math.sin(t * 5.2) : 0;
      bzS.userData.top.color.copy(orange).lerp(blue, cl_);
      flagClaim.visible = cl_ > .05; flagClaim.scale.setScalar(Math.max(.01, .55 * damp(t - (P.claim ?? 99) - .2, 11, 5)));
      const fu = t - (P.firm ?? 99); border.visible = fu > 0; border.material.color.setHex(Math.sin(t * 8) > 0 ? 0xffe14d : 0xfff3a6); posts.forEach((p, i) => pop(p, fu - .3 - i * .12, 1));
      // aves y sogas
      const qp = kf(t, P.qM, [BX(-89.75), .5, BZ(16.6)]), tp = kf(t, P.tM, [BX(-87.85), .7, BZ(16.6)]);
      qM.position.set(qp[0] + (tug ? .2 * Math.sin(t * 2.6) : 0), qp[1], qp[2]); tM.position.set(tp[0] + (tug ? .2 * Math.sin(t * 2.6) : 0), tp[1], tp[2]);
      qM.rotation.y = Math.PI / 2 + (tug ? Math.PI : 0) - .3; tM.rotation.y = -Math.PI / 2 + (tug ? Math.PI : 0) + .3;
      if (!tug) { qM.rotation.y = .5; tM.rotation.y = -.5; }
      const sp = V(stake.position.x + bzS.position.x, stake.position.y + bzS.position.y + 1.2, stake.position.z);
      ropeQ.visible = ropeT.visible = tug; if (tug) { setRope(ropeQ, V(qM.position.x + .35, 1.15 * .85 + qp[1] + .2, qM.position.z), sp); setRope(ropeT, V(tM.position.x - .35, 1.15 * .85 + tp[1] + .2, tM.position.z), sp); }
      bAnim(qM, t, { pull: tug, angry: tug, wow: t > (P.qwow ?? 99) && t < (P.qwow ?? 99) + 1.5 ? 1 : 0, jump: t > (P.endJump ?? 99) });
      bAnim(tM, t, { pull: tug, angry: tug, up: !tug && fu > 0 && fu < 2.5, wow: t > (P.twow ?? 99) && t < (P.twow ?? 99) + 1.5 ? 1 : 0, jump: t > (P.endJump ?? 99) }); }
    if (sh === 'H') { const g = P.mazo ?? 99, u = t - g, hm = gav.userData.hm; hm.rotation.z = u < 0 ? .5 : u < .18 ? mix(.5, -.35, u / .18) : -.35 + .35 * pr(u, .5, 1.2);
      const bm = bal.userData.beam; bm.rotation.z = .18 * Math.sin(t * 1.6); bal.userData.pans.forEach((p) => { p.rotation.z = -bm.rotation.z; });
      const cu = t - (P.cal ?? 99); cal.visible = cu > 0 && t < (P.calOut ?? 99); cal.position.set(0, mix(12, 3.3, eout(cu / .45)) + .1 * Math.sin(t * 2), 2.5); cal.rotation.set(-.1, .12 * Math.sin(t * 1.3), .06 * Math.sin(cu * 7) * Math.exp(-cu * 2.5));
      const ce = t - (P.cert ?? 99); cert.visible = ce > 0 && t < (P.certOut ?? 99); cert.position.set(0, mix(12, 3.8, eout(ce / .45)) + .1 * Math.sin(t * 2), 1.4); cert.rotation.set(-.05, .1 * Math.sin(t * 1.4), .05 * Math.sin(ce * 7) * Math.exp(-ce * 2.5)); const sk = t - (P.stamp ?? 99); stampC.visible = sk > 0; stampC.scale.setScalar(Math.max(.01, sk < .15 ? 2.2 - 1.2 * sk / .15 : 1));
      const qp = kf(t, P.qH, [-1.6, 0, 3.2]), tp = kf(t, P.tH, [1.6, 0, 3.2]); qH.position.set(...qp); tH.position.set(...tp); qH.rotation.y = .5; tH.rotation.y = -.5;
      const shake = t > (P.shake ?? 99) && t < (P.half ?? 99); if (shake) { qH.rotation.y = 1.2; tH.rotation.y = -1.2; }
      const hu = t - (P.half ?? 99); half.visible = hu > 0; half.position.set(qp[0] - .05, 4.1 + .1 * Math.sin(t * 5) - 2.5 * (1 - eout(hu / .3)), qp[2] + .3); half.rotation.z = .1 * Math.sin(t * 3);
      bAnim(qH, t, { shake, up: hu > 0, wow: t > (P.qwowH ?? 99) && t < (P.qwowH ?? 99) + 1 ? 1 : 0, jump: t > (P.jumpH ?? 99) && t < (P.jumpH ?? 99) + 1.5, look: hu > 0 ? .4 : 0 });
      bAnim(tH, t, { shake, wow: hu > .1 ? 1 : 0, angry: hu > .1, flap: hu > .1 && hu < 1.5, look: hu > 0 ? -.6 : 0 }); }
    if (sh === 'R') { waveWater(Rg.userData.sea, t, .06);
      const r0 = P.road ?? 99, gp = P.gap ?? 99; let last = -14;
      tiles.forEach((tl, i) => { const u = t - r0 - i * .085; let y = .07, rz = 0, vis = u > 0, s = Math.max(.01, damp(u, 12, 5)); const g = t - gp - (i - 10) * .07; if (i >= 10 && g > 0) { y = .07 - 6 * g * g; rz = g * 2 * (i % 2 ? 1 : -1); vis = g < .8; } tl.visible = vis; tl.position.y = y + (u > 0 && u < .3 ? (.3 - u) * 3 : 0); tl.rotation.z = rz; tl.scale.set(1, 1, s); if (vis && (i < 10 || t < gp)) last = tl.userData.x; });
      cone1.visible = barrier.visible = t > gp + .5; cone1.position.set(-1.6, 0, .8); barrier.position.set(-1.9, 0, 0); pop(barrier, t - gp - .5, 1); pop(cone1, t - gp - .7, 1);
      const su = t - (P.scroll ?? 99); scroll.visible = su > 0 && t < (P.scrollOut ?? 99); const un = eout(pr(su, .15, .8)); scroll.position.set(kf(t, P.scrollX, [0])[0], mix(14, 5.2, eout(su / .4)) + .12 * Math.sin(t * 2), -.5); scrollP.scale.y = Math.max(.01, un); rodB.position.y = mix(1.5, -1.5, un); scroll.rotation.set(-.05, .1 * Math.sin(t * 1.2), 0);
      const bu = t - (P.bill ?? 99); bill.visible = bu > 0; const bx = kf(t, P.billX, [-.5])[0]; bill.position.set(bx, mix(13, 2.9, eout(bu / .5)) + .1 * Math.sin(t * 2.3), .8); bill.rotation.set(-.08, .15 * Math.sin(t * 1.5), .07 * Math.sin(bu * 6) * Math.exp(-bu * 2));
      const cu = t - (P.coins ?? 99); coins.forEach((c) => { const k = c.userData.k, v = cu - k * .07; c.visible = v > 0; const yy = Math.max(.04 + Math.floor(k / 6) * 0, 7 - 20 * v * v); c.position.set(bx - 1.6 + (k % 6) * .62, v > 0 ? Math.max(.04 + (k > 11 ? .16 : 0), yy) : 9, 1.8 + Math.floor(k / 6) * .55 - (k > 11 ? .55 : 0)); c.rotation.x = yy > .1 ? v * 9 : 0; });
      const qp = kf(t, P.qR, [-12, 0, .3]), tp = kf(t, P.tR, [15, 0, 2]); const qmv = qR.position.distanceTo(V(qp[0], qp[1], qp[2])) > .002; const prevx = qR.position.x; qR.position.set(qp[0], qp[1] + .14, qp[2]); tR.position.set(tp[0], tp[1], tp[2]);
      qR.rotation.y = qmv && qp[0] > prevx ? Math.PI / 2 : (P.qRy ?? .5); tR.rotation.y = -.6;
      const ang = t > gp + .3; bAnim(qR, t, { walk: qmv ? 1 : 0, angry: ang && t < (P.bill ?? 99) + .2, wow: t > (P.bill ?? 99) + .2 && t < (P.bill ?? 99) + 1.6 ? 1 : 0, flap: t > (P.coins ?? 99) && t < (P.coins ?? 99) + 1.2, up: t > (P.upR ?? 99), look: ang ? .3 : 0 });
      bAnim(tR, t, { wow: t > (P.bill ?? 99) + .2 ? 1 : 0, sad: ang && t < (P.bill ?? 99), look: -.3, up: t > (P.upR ?? 99) }); }
  } };
}
