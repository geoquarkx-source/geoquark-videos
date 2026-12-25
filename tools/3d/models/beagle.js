// Beagle 1978, PARTE 1 (reel 25/12/2026): la Navidad en que Argentina y Chile casi van a la guerra. Seis decorados (x = 0/500/1000/1500/2000/2500), se elige por la x de la cámara.
//  GANCHO (0): dos buques proa con proa en una noche de nieve, arbolitos con luces, hornero (AR) y pudú (CL) con gorro de Papá Noel, reloj · MAPA (500): Tierra del Fuego, canal Beagle, Picton/Lennox/Nueva, flechas del plan
//  ARBITRAJE (1000): 5 jueces, corona, islas que pasan a Chile, sellos ACEPTADO/NULO · ORDEN (1500): escritorio, lapicera que firma, calendario 15 DIC · TORMENTA (2000): mar con olas reales, lluvia, rayo, 21→22 · FLOTA (2500): 4 buques que dan la vuelta, paloma con sobre
// Reusables nuevos: warship() buque de guerra de juguete (+rock), xmas() arbolito con luces, santa() gorro, cap() gorra militar, clock() reloj de agujas, isle() islita, dove() paloma con sobre, flakes() nieve/lluvia instanciada, arrow() flecha plana que crece.
import { GEO } from './_sudamerica.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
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
  // ===================== BEAGLE 1978 (reel 25/12/2026)
  const SK = [skT('#081230', '#1b3266', '#4a6aa6'), skT('#0a1a3a', '#173a6e', '#2c5a92'), skT('#f3e4c8', '#f8eedc', '#fffaf0'), skT('#3a2418', '#6b4128', '#a56b3c'), skT('#05070f', '#141b2e', '#2a3448'), skT('#0d1a3a', '#3a3f72', '#d88a6a')];
  const hemi = new T.HemisphereLight(0xdfe8ff, 0x3a4a6a, 1.35); scene.add(hemi); const sun = new T.DirectionalLight(0xfff0d8, 2.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -22; c.right = c.top = 22; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xd8343f), red2 = toon(0x9e1f2c), fir = toon(0x1f7a4d), fir2 = toon(0x145a38), gold = toon(0xf2c14e), gold2 = toon(0xc9952a), snowM = toon(0xf4f8fb), grey = toon(0x8f9aab), grey2 = toon(0x5d6878), grey3 = toon(0x3c4656), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), sky = toon(0x74acdf), pfur = toon(0xa0522d), pfur2 = toon(0x6b3518), robe = toon(0x23283a), skin = toon(0xf0c8a0), paperM = toon(0xfffaf0), navy = toon(0x1c2f5e), olive = toon(0x4f5d2f);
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
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.1); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-295, -125, 590, 250); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 140px ${FF}`; x.fillText(l1, 0, l2 ? 30 : 52, 560); if (l2) { x.font = `400 64px ${FF}`; x.fillText(l2, 0, 100, 540); } });
  function hornero(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0xb0642e), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const belly = sph(.46, toon(0xf3dcc0), 0, 1.0, .25, b, 18); belly.scale.set(.95, 1, .65);
    const sc = cyl(.42, .5, .2, sky, 0, 1.68, .02, b, 20); sc.rotation.x = .12; const sc2 = cyl(.44, .44, .07, white, 0, 1.68, .02, b, 20); sc2.rotation.x = .12; const knot = mesh(new T.ConeGeometry(.16, .4, 8), sky, .1, 1.45, .45, b); knot.rotation.x = Math.PI;
    const h = grp(0, 2.02, .05, b); sph(.44, toon(0xa35a28), 0, 0, 0, h, 20); const cap = sph(.38, toon(0x8a4a20), 0, .14, -.06, h, 16); cap.scale.set(1, .6, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.09, .5, 10), toon(0x5a4632), 0, -.06, .6, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); const br = box(.2, .045, .045, ink, q * .19, .26, .4, h); (u.brows = u.brows || []).push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x8a4a20), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); for (const a of [-.5, 0, .5]) { const toe = box(.06, .05, .28, toon(0x9a7a5a), Math.sin(a) * .1, -.5, .1, l); toe.rotation.y = a; } u.legs.push(l); }
    const tl = box(.36, .08, .7, toon(0xc0703a), 0, .75, -.6, b); tl.rotation.x = .45;
    u.b = b; g.userData = u; return g;
  }
  const hAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); });
    u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .3 * Math.abs(Math.sin(t * 7)) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2) + w * .06 * Math.sin(q);
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : o.cross ? 1.0 : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.cross ? -1.3 : 0; });
    const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .26 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.45 : .12); });
    u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.7); u.h.rotation.x = o.nod ? .2 * Math.sin(t * 9) : 0; };
  const eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  // gorro de Papá Noel sobre la cabeza (grupo u.h)
  const santa = (ch, y = .3, s = 1) => { const g = grp(0, y, -.02, ch.userData.h); g.scale.setScalar(s); cyl(.44, .44, .14, snowM, 0, 0, 0, g, 18); const c = mesh(new T.ConeGeometry(.4, .85, 16), red, 0, .45, 0, g); const tip = grp(0, .8, 0, g); sph(.12, snowM, .22, -.12, 0, tip, 10); tip.rotation.z = -.6; c.rotation.z = -.15; return g; };
  const cap = (ch, y = .28) => { const g = grp(0, y, 0, ch.userData.h); cyl(.4, .42, .2, olive, 0, .05, 0, g, 18); cyl(.44, .44, .06, olive, 0, .17, 0, g, 18); const v = cyl(.3, .3, .03, ink, 0, -.03, .3, g, 14); v.scale.z = .6; sph(.06, gold, 0, .1, .42, g, 8); return g; };
  // arbolito de Navidad con luces que titilan
  const bulbs = [], xmas = (par, x, y, z, s = 1) => { const g = grp(x, y, z, par); g.scale.setScalar(s); cyl(.08, .1, .3, wood2, 0, .15, 0, g, 8); [[.62, .7, .55], [.5, .6, .95], [.36, .5, 1.3]].forEach(([r, h, yy], i) => mesh(new T.ConeGeometry(r, h, 10), i % 2 ? fir2 : fir, 0, yy, 0, g)); mesh(new T.OctahedronGeometry(.13), basic({ color: 0xffd84a }), 0, 1.62, 0, g, false);
    const cs = [0xff4040, 0xffd84a, 0x4fd3ff, 0x7dff7a]; for (let i = 0; i < 12; i++) { const a = i * 2.2, yy = .45 + (i % 4) * .28, r = .5 - (i % 4) * .1; const b = mesh(new T.SphereGeometry(.05, 8, 6), basic({ color: cs[i % 4] }), Math.cos(a) * r, yy, Math.sin(a) * r, g, false); b.userData.k = i; b.userData.c = new T.Color(cs[i % 4]); bulbs.push(b); } return g; };
  // buque de guerra de juguete: proa a +x, ~5 de largo
  function warship(par, flag, col = 0x8f9aab, s = 1, tree = false) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const hm = toon(col);
    const sh = new T.Shape(); sh.moveTo(-2.4, -.55); sh.lineTo(1.2, -.6); sh.quadraticCurveTo(2.2, -.4, 2.6, 0); sh.quadraticCurveTo(2.2, .4, 1.2, .6); sh.lineTo(-2.4, .55); sh.closePath();
    const hg = new T.ExtrudeGeometry(sh, { depth: .7, bevelEnabled: false }); hg.rotateX(-Math.PI / 2); hg.translate(0, -.3, 0); mesh(hg, [grey3, hm], 0, 0, 0, b);
    const bt = new T.ExtrudeGeometry(sh, { depth: .25, bevelEnabled: false }); bt.rotateX(-Math.PI / 2); bt.translate(0, -.55, 0); mesh(bt, red2, 0, 0, 0, b).scale.set(.98, 1, .94);
    box(4.4, .06, .95, toon(0x6f6a62), -.2, .41, 0, b); box(1.4, .6, .8, hm, -.4, .7, 0, b); box(.9, .45, .7, hm, -.3, 1.2, 0, b); box(.95, .14, .74, toon(0x1a2a40), -.25, 1.3, 0, b); cyl(.04, .04, 1.2, ink, -.5, 1.95, 0, b, 6); const rad = box(.06, .06, .6, ink, -.5, 2.45, 0, b);
    box(.4, .5, .4, grey2, -1.3, .8, 0, b); box(.42, .08, .42, ink, -1.3, 1.08, 0, b);
    const tur = grp(1.2, .5, 0, b); cyl(.3, .34, .25, hm, 0, 0, 0, tur, 14); const gn = cyl(.05, .05, .9, ink, .45, .05, 0, tur, 8); gn.rotation.z = Math.PI / 2;
    flagOn(b, flag, -2.3, .4, 0, .42); if (tree) xmas(b, -1.9, .42, .3, .55);
    for (let i = 0; i < 4; i++) sph(.07, basic({ color: 0xfff3b0 }), -1.2 + i * .5, .75, .43, b, 6);
    g.userData = { b, rad, tur }; return g;
  }
  const rock = (s, t, k = 1, ph = 0) => { const b = s.userData.b; b.position.y = .1 * k * Math.sin(t * 2.2 + ph); b.rotation.x = .05 * k * Math.sin(t * 1.7 + ph); b.rotation.z = .04 * k * Math.sin(t * 2.5 + ph); s.userData.rad.rotation.y = t * 3; };
  const SEA = (par, c = 0x1d3f6e, fc = 0x9fc7e0) => { const s = mesh(new T.PlaneGeometry(400, 300), lam(c), 0, 0, -40, par, false); s.rotation.x = -Math.PI / 2; s.receiveShadow = true; const fo = []; for (let i = 0; i < 60; i++) { const f = box(1.2, .02, .08, basic({ color: fc }), -40 + (i * 7.3) % 80, .03, -30 + (i * 3.7) % 44, par); f.castShadow = false; f.userData.k = i; fo.push(f); } return fo; };
  const foam = (fo, t) => fo.forEach((f) => { const k = f.userData.k; f.scale.x = .6 + .5 * Math.sin(t * 2 + k); f.position.x = -40 + ((k * 7.3 + t * .6) % 80); });
  // nieve / lluvia instanciada
  const fall = [], flakes = (par, n, w, h, d, cz, col, rain = false) => { const geo = rain ? new T.BoxGeometry(.02, .5, .02) : new T.IcosahedronGeometry(.06, 0); const im = new T.InstancedMesh(geo, basic({ color: col, transparent: true, opacity: rain ? .55 : .95 }), n); par.add(im); const r = rnd(n + 7), q = []; for (let i = 0; i < n; i++) q.push([r() * w - w / 2, r() * h, cz + r() * d - d / 2, .5 + r()]); fall.push({ im, q, h, rain, par }); return im; };
  const fm = new T.Matrix4(), fq = new T.Quaternion(), fv = new T.Vector3(), fs = new T.Vector3(1, 1, 1), fe = new T.Euler(.35, 0, .25);
  const fallAnim = (o, t) => { if (!o.par.visible) return; o.q.forEach(([x, y, z, v], i) => { const sp = o.rain ? 14 : 1.1; let yy = (y - t * sp * v) % o.h; if (yy < 0) yy += o.h; fq.setFromEuler(o.rain ? fe : new T.Euler(0, 0, 0)); fm.compose(fv.set(x + (o.rain ? -yy * .3 : .3 * Math.sin(t + i)), yy, z), fq, fs); o.im.setMatrixAt(i, fm); }); o.im.instanceMatrix.needsUpdate = true; };
  const mtnAt = (par, z = -46) => { for (let i = 0; i < 10; i++) { const h = 6 + (i * 37 % 6), w = h * 1.1, x = -45 + i * 10; mesh(new T.ConeGeometry(w, h, 7), lam(0x34405a), x, h / 2 - .5, z - (i % 3) * 6, par, false); mesh(new T.ConeGeometry(w * .38, h * .38, 7), lam(0xe8eef8), x, h - .5 - h * .19, z - (i % 3) * 6, par, false); } };
  // reloj de agujas
  const clockT = ctex(512, 512, (x) => { x.fillStyle = '#fffaf0'; x.beginPath(); x.arc(256, 256, 250, 0, 7); x.fill(); x.lineWidth = 22; x.strokeStyle = '#d8343f'; x.beginPath(); x.arc(256, 256, 236, 0, 7); x.stroke(); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; for (let i = 1; i <= 12; i++) { const a = i * Math.PI / 6; x.fillText(String(i), 256 + Math.sin(a) * 180, 256 - Math.cos(a) * 180 + 22); } });
  const clock = (par, r = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(r); cyl(1.05, 1.05, .2, red2, 0, 0, -.12, g, 32).rotation.x = Math.PI / 2; plane(2, 2, clockT, 0, 0, 0, g, { transparent: true }); const hh = grp(0, 0, .03, g), mm = grp(0, 0, .05, g); box(.08, .5, .02, ink, 0, .22, 0, hh); box(.05, .78, .02, red, 0, .36, 0, mm); sph(.07, ink, 0, 0, .06, g, 8); for (const q of [-1, 1]) { sph(.25, gold, q * .62, 1.0, -.1, g, 12); } g.userData = { hh, mm }; return g; };
  const setClock = (c, hr) => { c.userData.hh.rotation.z = -hr / 12 * Math.PI * 2; c.userData.mm.rotation.z = -hr * Math.PI * 2; };
  // isla de juguete dorada con banderita
  const isle = (par, s = 1, k = 'CL') => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const m = mesh(new T.SphereGeometry(1, 18, 10, 0, 6.2832, 0, 1.2), gold, 0, -.55, 0, g); m.scale.set(1.2, .7, .9); sph(.35, fir, .3, .1, -.2, g, 8); sph(.28, fir2, -.3, .05, .2, g, 8); flagOn(g, k, -.1, .05, 0, .3); return g; };
  // paloma con sobre
  function dove(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = sph(.5, white, 0, 0, 0, g, 18); bd.scale.set(1.4, .85, .9); const h = sph(.3, white, .62, .3, 0, g, 14); const bk = mesh(new T.ConeGeometry(.08, .25, 8), toon(0xff9a2a), .95, .27, 0, g); bk.rotation.z = -Math.PI / 2; for (const q of [-1, 1]) { sph(.06, ink, .78, .38, q * .17, g, 8); }
    const tl = sph(.35, white, -.75, .05, 0, g, 10); tl.scale.set(1, .25, .8); const ws = [-1, 1].map((q) => { const w = grp(-.05, .2, q * .35, g); const m = sph(.7, white, 0, 0, q * .6, w, 14); m.scale.set(.8, .12, 1); return w; });
    const env = grp(.7, -.55, 0, g); box(.9, .6, .05, paperM, 0, 0, 0, env); const fl = mesh(new T.ConeGeometry(.5, .32, 3), toon(0xf2e6c8), 0, .14, .03, env); fl.rotation.z = Math.PI; fl.scale.z = .1; box(.92, .1, .07, toon(0xffd84a), 0, -.05, 0, env); sph(.1, red, 0, .02, .05, env, 10); env.rotation.y = Math.PI / 2;
    g.userData = { ws }; return g; }
  const flap = (d, t) => d.userData.ws.forEach((w, i) => { w.rotation.x = (i ? 1 : -1) * .7 * Math.sin(t * 14); });
  const arrowM = (c) => basic({ color: c, transparent: true, opacity: .95, side: T.DoubleSide });
  const arrow = (par, x0, z0, x1, z1, c, wd = .5) => { const len = Math.hypot(x1 - x0, z1 - z0), sh = new T.Shape(); sh.moveTo(0, -wd / 2); sh.lineTo(len - wd * 1.6, -wd / 2); sh.lineTo(len - wd * 1.6, -wd * 1.2); sh.lineTo(len, 0); sh.lineTo(len - wd * 1.6, wd * 1.2); sh.lineTo(len - wd * 1.6, wd / 2); sh.lineTo(0, wd / 2); sh.closePath(); const ge = new T.ShapeGeometry(sh); ge.rotateX(-Math.PI / 2); const g = grp(x0, .9, z0, par); mesh(ge, arrowM(c), 0, 0, 0, g, false); g.rotation.y = -Math.atan2(z1 - z0, x1 - x0); g.scale.set(.001, 1, 1); return g; };

  // ================= A. GANCHO (x=0): noche de tormenta en el canal, dos buques proa con proa con arbolitos, hornero (AR) y pudú (CL) con gorro de Papá Noel, reloj en el cielo, nieve
  const A = grp(0, 0, 0, scene); let foA, sAR, sCL, hA, pA, clkA; {
    foA = SEA(A); mtnAt(A, -40);
    sAR = warship(A, 'AR', 0x8a95a6, 1, true); sAR.position.set(-2.35, 0, .2); sAR.rotation.y = -.55;
    sCL = warship(A, 'CL', 0x9aa3b0, 1, true); sCL.position.set(2.35, 0, .2); sCL.rotation.y = Math.PI + .55;
    hA = hornero(sAR.userData.b, .72); hA.position.set(1.3, .45, 0); hA.rotation.y = 1.0; santa(hA, .32, .95);
    pA = pudu(sCL.userData.b, .72); pA.position.set(1.3, .45, 0); pA.rotation.y = 2.14; santa(pA, .3, .95);
    clkA = clock(A, .92); clkA.position.set(0, 3.12, -3.5);
    flakes(A, 260, 22, 12, 16, 0, 0xffffff);
    anchor('clkA', clkA, 0, 0, 0); anchor('hA', hA, 0, 3.2, 0); anchor('pA', pA, 0, 3.2, 0); }

  // ================= B. MAPA (500): Tierra del Fuego y el canal Beagle en relieve; Picton, Lennox y Nueva que se levantan; flechas del plan
  const B = grp(500, 0, 0, scene), MX = (lo) => (lo + 68) * 2.2, MZ = (la) => -(la + 53) * 2.2; let isB = [], arB = [], beB; {
    const s = mesh(new T.PlaneGeometry(400, 400), lam(0x173a6e, { emissive: 0x0b2350, emissiveIntensity: .4 }), 0, -.9, 0, B, false); s.rotation.x = -Math.PI / 2;
    const cs = { Chile: [0xf07a6e, 0xa83a3a, .5], Argentina: [0x8ccff5, 0x4a90c0, .5] };
    for (const n of ['Chile', 'Argentina']) for (const r of GEO[n]) { if (!r.some(([lo, la]) => la < -49 && lo > -76)) continue; const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](MX(lo), -MZ(la))); const ge = new T.ExtrudeGeometry(sh, { depth: cs[n][2], bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(cs[n][0]), lam(cs[n][1])], 0, -.7, 0, B, false); }
    // canal Beagle: cinta cian
    const pts = [[-70.2, -54.95], [-69.3, -54.88], [-68.6, -54.86], [-68.0, -54.88], [-67.4, -54.92], [-66.9, -54.95]]; for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]]; const x0 = MX(a[0]), z0 = MZ(a[1]), x1 = MX(b[0]), z1 = MZ(b[1]); const m = box(Math.hypot(x1 - x0, z1 - z0) + .05, .05, .16, basic({ color: 0x5fe6ff }), (x0 + x1) / 2, -.15, (z0 + z1) / 2, B, false); m.rotation.y = -Math.atan2(z1 - z0, x1 - x0); }
    for (const [lo, la, k] of [[-66.95, -55.05, 0], [-66.85, -55.3, 1], [-66.5, -55.2, 2]]) { const i = isle(B, .42); i.position.set(MX(lo), -.2, MZ(la)); i.userData.k = k; isB.push(i); }
    for (const [lo, la, n] of [[-66.95, -55.05, 'pic'], [-66.85, -55.3, 'len'], [-66.5, -55.2, 'nue'], [-68.3, -54.8, 'ush'], [-70.9, -53.15, 'pa'], [-72.5, -51.7, 'pn'], [-68.6, -54.88, 'bea']]) anchor(n, B, MX(lo), .3, MZ(la));
    arB.push(arrow(B, MX(-64.6), MZ(-54.4), MX(-66.75), MZ(-55.05), 0xffd84a, .35));
    arB.push(arrow(B, MX(-67.8), MZ(-52.2), MX(-70.6), MZ(-53.0), 0xff3a3a, .7));
    arB.push(arrow(B, MX(-69.6), MZ(-50.6), MX(-72.2), MZ(-51.6), 0xff3a3a, .7)); }

  // ================= C. ARBITRAJE 1977 (1000): tribunal de 5 jueces bajo una corona; las islas pasan al lado de Chile; sellos ACEPTADO y NULO
  const C = grp(1000, 0, 0, scene); let jdC = [], crC, isC = [], pC, hC, stAc, stNu, docC, errC = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0xe8d6b4), 0, 0, -20, C, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; const wall = mesh(new T.PlaneGeometry(60, 30), lam(0x7a2a2a), 0, 15, -9, C, false);
    for (let i = 0; i < 7; i++) { cyl(.35, .4, 9, cream, -9 + i * 3, 4.5, -8.5, C, 12); }
    const bench = grp(0, 0, -4, C); box(9, 1.6, 1.4, wood, 0, .8, 0, bench); box(9.4, .14, 1.7, wood2, 0, 1.65, 0, bench);
    for (let i = 0; i < 5; i++) { const j = grp(-3.4 + i * 1.7, 1.7, -4.6, C); const bd = mesh(new T.CapsuleGeometry(.36, .6, 6, 14), robe, 0, .5, 0, j); sph(.32, skin, 0, 1.3, 0, j, 14); const wig = sph(.36, snowM, 0, 1.4, -.06, j, 12); wig.scale.set(1.05, .8, 1); for (const q of [-1, 1]) sph(.08, ink, q * .12, 1.33, .28, j, 6); j.userData.k = i; jdC.push(j); }
    crC = grp(0, 4.4, -4.6, C); cyl(.9, .8, .7, gold, 0, 0, 0, crC, 16); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; const sp = mesh(new T.ConeGeometry(.18, .55, 6), gold, Math.cos(a) * .82, .55, Math.sin(a) * .82, crC); sph(.1, i % 2 ? red : toon(0x2f6fd8), Math.cos(a) * .86, .1, Math.sin(a) * .86, crC, 8); } cyl(.92, .92, .18, red2, 0, -.3, 0, crC, 16); sph(.16, gold, 0, .95, 0, crC, 8);
    const tb = grp(0, 0, .6, C); box(7, .2, 2.6, wood, 0, 1.2, 0, tb); for (const q of [-1, 1]) box(.2, 1.2, 2.2, wood2, q * 3.2, .6, 0, tb);
    docC = plane(3.2, 2.0, word(800, 500, ['LAUDO ARBITRAL', '1977'], '#fffaf0', '#15202e', 120, '#c9952a'), 0, 1.32, .6, C); docC.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 3; i++) { const s = isle(C, .32); s.userData.k = i; isC.push(s); }
    pC = pudu(C, .95); pC.position.set(4.6, 0, 1.0); pC.rotation.y = -.7; flagOn(C, 'CL', 5.8, 0, -.4, .9);
    hC = hornero(C, .9); hC.position.set(-4.6, 0, 1.0); hC.rotation.y = .7; cap(hC); flagOn(C, 'AR', -5.9, 0, -.4, .9);
    stAc = plane(3.6, 1.7, stampT('ACEPTADO', 'CHILE', '#2e9e5b'), 0, 0, 0, C, { transparent: true }); stNu = plane(4.2, 2.0, stampT('NULO', 'JUNTA MILITAR ARGENTINA, 1978', '#d8343f'), 0, 0, 0, C, { transparent: true });
    const xT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 230px ${FF}`; x.lineWidth = 24; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 215); x.fillStyle = '#d8343f'; x.fillText('?', 128, 215); });
    for (let i = 0; i < 4; i++) { const e = plane(1, 1, xT, -1.8 + i * 1.2, 2.6, .9, C, { transparent: true }); e.userData.k = i; errC.push(e); }
    anchor('crC', crC, 0, 1.0, 0); anchor('pC', pC, 0, 2.5, 0); anchor('hC', hC, 0, 2.9, 0); anchor('docC', C, 0, 1.4, .6); }

  // ================= D. LA ORDEN (1500): escritorio, documento ORDEN, lapicera que firma, calendario 15 DIC, gorra militar
  const D = grp(1500, 0, 0, scene); let penD, sigD, calD, docD; {
    const top = box(14, .4, 9, wood, 0, -.2, 0, D); const lamp = grp(-4.4, 0, -2.6, D); cyl(.5, .6, .15, toon(0x2e6b4f), 0, .08, 0, lamp, 16); cyl(.05, .05, 1.8, steel2, 0, .9, 0, lamp, 6); const sh = mesh(new T.ConeGeometry(.8, .8, 16, 1, true), toon(0x2e6b4f), .5, 1.8, 0, lamp); sh.rotation.z = .6;
    docD = grp(0, .02, .2, D); const pg = plane(4.4, 5.6, ctex(700, 900, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 700, 900); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('ORDEN DE', 350, 120); x.fillText('OPERACIONES', 350, 195); x.font = `400 40px ${FF}`; x.fillStyle = '#d8343f'; x.fillText('SECRETO · DICIEMBRE 1978', 350, 260); x.fillStyle = '#9aa3b0'; for (let i = 0; i < 10; i++) x.fillRect(80, 310 + i * 42, 540 - (i % 3) * 60, 14); x.fillStyle = '#15202e'; x.fillRect(360, 820, 260, 4); }), 0, .02, 0, docD); pg.rotation.x = -Math.PI / 2;
    sigD = new T.Mesh(new T.PlaneGeometry(1, .06), basic({ color: 0x1c2f5e })); sigD.rotation.x = -Math.PI / 2; sigD.position.set(.45, .05, 2.3); docD.add(sigD);
    penD = grp(0, 0, 0, D); const pb = cyl(.09, .09, 2.2, toon(0x1a1a22), 0, 1.1, 0, penD, 10); cyl(.1, .1, .3, gold, 0, 1.9, 0, penD, 10); mesh(new T.ConeGeometry(.09, .3, 10), gold, 0, -.12, 0, penD).rotation.x = Math.PI; penD.rotation.z = -.5;
    calD = grp(2.4, 0, -1.5, D); box(2.2, 2.0, .3, white, 0, 1.0, 0, calD); box(2.2, .5, .32, red, 0, 1.85, 0, calD); plane(2.0, 1.4, word(400, 300, ['15', 'DIC 1978'], '#ffffff', '#15202e', 120), 0, .85, .17, calD); calD.rotation.y = -.35; calD.rotation.x = -.15;
    const kp = grp(-2.0, .2, -2.3, D); cyl(.9, .95, .45, olive, 0, .2, 0, kp, 20); const vz = cyl(.7, .7, .05, ink, 0, 0, .6, kp, 16); vz.scale.z = .5; sph(.14, gold, 0, .25, .9, kp, 8);
    anchor('calD', calD, 0, 2.3, 0); anchor('docD', D, 0, .2, -2.4); }

  // ================= E. TORMENTA (2000): mar picado, buques que se sacuden, lluvia, un rayo; calendario 21 → 22
  const E = grp(2000, 0, 0, scene); let wvE, shE = [], calE, pgE, boltE; {
    const ge = new T.PlaneGeometry(90, 70, 70, 50); ge.rotateX(-Math.PI / 2); wvE = mesh(ge, toon(0x1e3a5e, { flatShading: true }), 0, 0, -20, E, false); wvE.userData.base = ge.attributes.position.array.slice(); noOL(wvE.material);
    mtnAt(E, -50);
    for (let i = 0; i < 3; i++) { const s = warship(E, 'AR', 0x7f8a99, .9); s.position.set(-3 + i * 3.2, 0, -2 - i * 2.4); s.rotation.y = .5; s.userData.k = i; shE.push(s); }
    flakes(E, 420, 26, 16, 24, -4, 0xbfd8ff, true);
    calE = grp(1.6, 0, 3.0, E); box(2.4, 2.2, .3, white, 0, 1.1, 0, calE); box(2.4, .5, .32, red, 0, 2.0, 0, calE); plane(2.2, 1.5, word(400, 300, ['22', 'DIC'], '#ffffff', '#15202e', 140), 0, .95, .17, calE);
    pgE = grp(0, 1.72, .2, calE); const pgm = plane(2.2, 1.5, word(400, 300, ['21', 'DIC'], '#ffffff', '#d8343f', 140), 0, -.75, 0, pgE); const xx = plane(1.6, 1.2, ctex(256, 200, (x) => { x.strokeStyle = '#d8343f'; x.lineWidth = 22; x.beginPath(); x.moveTo(30, 30); x.lineTo(226, 170); x.moveTo(226, 30); x.lineTo(30, 170); x.stroke(); }), 0, -.75, .01, pgE, { transparent: true }); pgE.userData.x = xx;
    const bs = new T.Shape(); [[0, 0], [.8, -2.5], [.2, -2.5], [1.0, -5.5], [-.4, -2.0], [.3, -2.0], [-.5, 0]].forEach(([x, y], i) => bs[i ? 'lineTo' : 'moveTo'](x, y)); boltE = mesh(new T.ShapeGeometry(bs), basic({ color: 0xfff7b0, side: T.DoubleSide }), -4, 14, -14, E, false); boltE.scale.setScalar(1.6);
    anchor('calE', calE, 0, 2.6, 0); anchor('shE', shE[1], 0, 2.4, 0); }

  // ================= F. LA FLOTA (2500): cuatro buques argentinos hacia las islas; dan la vuelta; llega una paloma con un sobre
  const F = grp(2500, 0, 0, scene); let foF, shF = [], isF = [], dvF, clkF; {
    foF = SEA(F, 0x24406e, 0xb8d4f0); mtnAt(F, -60);
    for (let i = 0; i < 3; i++) { const s = isle(F, 1.3 - i * .15); s.position.set(-6 + i * 4.5, -.1, -26 - i * 3); isF.push(s); }
    for (let i = 0; i < 4; i++) { const s = warship(F, 'AR', 0x8a95a6, 1); s.userData.k = i; shF.push(s); s.userData.wk = []; for (let j = 0; j < 6; j++) { const w = box(.5, .02, .3, basic({ color: 0xe8f4ff, transparent: true, opacity: .8 }), 0, .04, 0, F); w.castShadow = false; s.userData.wk.push(w); } }
    dvF = dove(F, 1.0); clkF = clock(F, 2.2); clkF.position.set(5, 7.5, -24);
    flakes(F, 160, 22, 12, 18, -2, 0xffffff);
    anchor('dvF', dvF, 0, 1.2, 0); anchor('shF', shF[0], 0, 2.0, 0); anchor('clkF', clkF, 0, 0, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const SUNC = [[0x9fb8ff, 1.6], [0xffffff, 2.0], [0xfff0d8, 2.4], [0xffd8a8, 2.2], [0x8fa8d8, 1.3], [0xffc8a8, 1.9]];
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0); sun.color.setHex(SUNC[id][0]); sun.intensity = SUNC[id][1]; hemi.intensity = id === 4 ? .9 : 1.35;
    bulbs.forEach((b) => { const on = Math.sin(t * 6 + b.userData.k * 1.7) > 0; b.material.color.copy(b.userData.c).multiplyScalar(on ? 1 : .35); });
    fall.forEach((o) => fallAnim(o, t));
    if (A.visible) {
      foam(foA, t); rock(sAR, t, 1.2, 0); rock(sCL, t, 1.2, 1.7);
      const g = t - P.arg, c = t - P.chi;
      hAnim(hA, t, { angry: g > 0, wow: g > 0 ? 1 : 0, up: g > 0 && g < .7, jump: g > 0 && g < .7 }); pAnim(pA, t, { wow: c > 0 ? 1 : 0, up: c > 0 && c < .7 ? 1 : 0, jump: c > 0 && c < .7 ? 1 : 0 });
      setClock(clkA, 21.2 + 2.6 * pr(t, 0, P.gue + .6)); clkA.scale.setScalar(.92 * (1 + .12 * land(t - P.gue)));
    }
    if (B.visible) {
      isB.forEach((s) => { const k = s.userData.k, u = t - [P.pic, P.len, P.nue][k]; s.position.y = u < 0 ? -1.4 : mix(-1.4, -.2, eout(u / .35)) + .5 * land(u - .35); s.scale.setScalar(.42 * (1 + .25 * Math.max(0, Math.sin(t * 3 + k)) * (t > P.nue + .6 ? 1 : 0))); });
      arB.forEach((a, i) => { const u = t - [P.ar1, P.ar2, P.ar3][i]; a.scale.set(Math.max(.001, eout(u / .6)), 1, 1); a.visible = u > 0; });
    }
    if (C.visible) {
      jdC.forEach((j) => { const k = j.userData.k; j.position.y = 1.7 + .12 * land(t - P.arb - k * .1); j.rotation.y = .15 * Math.sin(t * 1.5 + k); });
      crC.rotation.y = t * .8; crC.position.y = 4.4 + .15 * Math.sin(t * 2);
      isC.forEach((s) => { const k = s.userData.k, u = ease(pr(t, P.dio + k * .12, P.dio + .9 + k * .12)); s.position.set(mix(-.8 + k * .8, 3.6, u), 1.42 + 1.2 * Math.sin(Math.PI * u), mix(.6, .9 + k * .35, u)); });
      const ac = t - P.ace; pAnim(pC, t, { cheer: ac > 0 ? 1 : 0, up: ac > 0 ? .8 : 0, jump: ac > 0 && ac < 1.2 ? 1 : 0 });
      const ju = t - P.jun; hAnim(hC, t, { angry: ju > 0, wow: ju > 0 ? .6 : 0, walk: ju > 0 && ju < .8 ? 1 : 0, look: ju > 0 ? .4 : 0 }); hC.position.x = -4.6 + 1.6 * ease(pr(t, P.jun, P.jun + .8));
      stAc.visible = ac > 0 && t < P.jun; { const su = cl(ac / .22); stAc.position.set(2.7, mix(7, 2.9, su * su) + .15 * land(ac - .22), 1.6); stAc.scale.setScalar(Math.max(.01, mix(1.6, 1, su))); stAc.lookAt(cam.position); }
      const nu = t - P.nul; stNu.visible = nu > 0; { const su = cl(nu / .2); stNu.position.set(-.3, mix(8, 1.9, su * su) + .15 * land(nu - .2), 1.0); stNu.scale.setScalar(Math.max(.01, mix(1.8, 1, su))); stNu.lookAt(cam.position); }
      errC.forEach((e) => { const k = e.userData.k, u = t - P.err - k * .12; e.visible = u > 0; e.scale.setScalar(Math.max(.01, damp(u, 11, 5)) * .9); e.position.y = 3.0 + .15 * Math.sin(t * 4 + k); e.lookAt(cam.position); });
    }
    if (D.visible) {
      const u = pr(t, P.vid, P.ord + .3); sigD.scale.x = Math.max(.001, u * 1.4); sigD.position.x = .45 + u * .7; penD.position.set(.45 + u * 1.4 + .1 * Math.sin(t * 30) * (u > 0 && u < 1 ? 1 : 0), .1 + (u > 0 && u < 1 ? .06 * Math.abs(Math.sin(t * 25)) : .5), 2.45);
      calD.position.y = .25 * land(t - P.d15);
    }
    if (E.visible) {
      const a = wvE.geometry.attributes.position, bs = wvE.userData.base, H = (x, z) => .9 * Math.sin(x * .35 + t * 2.2) + .6 * Math.sin(z * .5 - t * 1.7) + .3 * Math.sin((x + z) * .8 + t * 3);
      for (let i = 0; i < a.count; i++) { const x = bs[i * 3], z = bs[i * 3 + 2] - 20; a.setY(i, H(x, z) - .4); } a.needsUpdate = true; wvE.geometry.computeVertexNormals();
      shE.forEach((s) => { const k = s.userData.k, x = s.position.x, z = s.position.z; const h = H(x, z) - .4, hx = H(x + .8, z) - H(x - .8, z), hz = H(x, z + .8) - H(x, z - .8); s.userData.b.position.y = h + .2; s.userData.b.rotation.z = hx * .25; s.userData.b.rotation.x = -hz * .25; s.userData.rad.rotation.y = t * 3; });
      const fu = t - P.flip; pgE.rotation.x = fu > 0 ? -Math.PI * ease(cl(fu / .5)) : 0; pgE.userData.x.visible = t > P.xd; pgE.visible = fu < .5;
      calE.position.y = .15 * Math.sin(t * 2.5); calE.rotation.z = .08 * Math.sin(t * 2);
      const bu = t - P.bolt; boltE.visible = bu > 0 && bu < .25; hemi.intensity = bu > 0 && bu < .25 ? 3.2 : .9;
    }
    if (F.visible) {
      foam(foF, t);
      shF.forEach((s) => { const k = s.userData.k, u = t - P.turn - k * .25, tu = ease(cl(u / 1.6)), sp = 1.6;
        let x, z, ry; const zA = 2 - k * 4.0 - (t - P.fs) * sp, x0 = -1.8 + k * .5;
        if (u <= 0) { x = x0; z = zA; ry = Math.PI / 2; } else { const zt = 2 - k * 4.0 - (P.turn + k * .25 - P.fs) * sp, ang = Math.PI * tu; x = x0 + 2.2 * (1 - Math.cos(ang)); z = zt - 2.2 * Math.sin(ang) + Math.min(1.5, Math.max(0, u - 1.6)) * sp; ry = Math.PI / 2 - ang; }
        s.position.set(x, 0, z); s.rotation.y = ry; rock(s, t, .6, k);
        s.userData.wk.forEach((w, j) => { const d = (j + 1) * .7, ax = x - Math.cos(ry) * (2.6 + d), az = z + Math.sin(ry) * (2.6 + d); w.position.set(ax, .04, az); w.rotation.y = ry; w.scale.set(1 + j * .3, 1, 1 + j * .4); w.material.opacity = .7 - j * .1; }); });
      setClock(clkF, 18.0 + 3.5 * pr(t, P.fs, P.turn + 1.5));
      const du = pr(t, P.dov, P.dov + 2.0), dv = eout(du); dvF.visible = t > P.dov; dvF.position.set(mix(14, .8, dv), mix(9, 3.4, dv) + .25 * Math.sin(t * 7), mix(-30, -3, dv) + P.dz); dvF.rotation.y = mix(-2.2, -Math.PI / 2 - .4, dv); flap(dvF, t);
    }
  } };
}
