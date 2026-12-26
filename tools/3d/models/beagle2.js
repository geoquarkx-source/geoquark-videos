// Beagle 1978, PARTE 2 (reel 26/12/2026): cómo se frenó la guerra. Siete decorados (x = 0/500/.../3000), se elige por la x de la mira de la cámara.
//  GANCHO (0): URNA gigante "82 %" con boletas SÍ que caen, hornero (AR) que vota, las 3 islas con bandera chilena atrás y pudú (CL) que festeja · RECAP (500): buques proa con proa
//  ENVIADO (1000): avión de juguete con el enviado (muñeco de sotana roja) que va y viene sobre la cordillera entre torre AR y torre CL + paloma · ACTA (1500): mesa, ACTA DE MONTEVIDEO, dos lapiceras, cañón tachado, calendario 1979→1984
//  CONSULTA (2000): dos pilas de boletas SÍ 82,6 / NO 17,4 que crecen + confeti · MAR (2500): mapa con semicírculo de 200 millas que se achica a 12 · SENADO (3000): hemiciclo 23–22–1 + balanza ISLAS vs. MAR
// Reusa (copiados de beagle.js): warship, hornero, pudu, isle, dove, clock, flagOn, stampT, flakes. Nuevos reusables: urn() urna con ranura, ballotT() boleta, toyPlane() avioncito, envoy() muñeco enviado, seats() hemiciclo instanciable, scale2() balanza de dos platos, yearFlip() calendario de años.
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
  // ===================== BEAGLE 1978 · PARTE 2 (reel 26/12/2026) — paleta "urna y menta"
  const SK2 = [skT('#0b3b44', '#1f7a78', '#bff0dc'), skT('#081230', '#1b3266', '#4a6aa6'), skT('#2a5f8a', '#7fb8d8', '#ffe6c4'), skT('#2b2a3a', '#5a4a5e', '#c99a7a'), skT('#0e3a40', '#2f8f84', '#e8fff4'), skT('#0a2240', '#1d4f7a', '#5aa0c8'), skT('#3a1f2c', '#7a3a4a', '#e8b8a0')];
  const mint = toon(0x5fe0b0), mint2 = toon(0x2fa880), orng = toon(0xff8a2a), orng2 = toon(0xc85a14), cblue = toon(0x74acdf), cred = toon(0xd8343f);
  const ballotT = (s = 'SÍ', c = '#1f9e6e') => ctex(256, 340, (x) => { x.fillStyle = '#fffdf6'; x.fillRect(0, 0, 256, 340); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 34px ${FF}`; x.fillText('CONSULTA 1984', 128, 52); x.fillStyle = '#d0d4dc'; for (let i = 0; i < 4; i++) x.fillRect(30, 76 + i * 22, 196, 8); x.lineWidth = 10; x.strokeStyle = '#15202e'; x.strokeRect(40, 180, 110, 110); x.strokeStyle = c; x.lineWidth = 18; x.beginPath(); x.moveTo(56, 236); x.lineTo(90, 272); x.lineTo(150, 168); x.stroke(); x.fillStyle = c; x.font = `400 80px ${FF}`; x.fillText(s, 200, 266); });
  const BALL = ballotT(), BALLN = ballotT('NO', '#d8343f');
  // urna con ranura y frente "82 %"
  function urn(par, s = 1, lab = ['82 %', 'VOTÓ SÍ']) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.6, 2.6, 2.0, orng, 0, 1.3, 0, g); box(2.8, .26, 2.2, orng2, 0, 2.7, 0, g); box(1.5, .08, .22, ink, 0, 2.85, 0, g); box(2.8, .2, 2.2, orng2, 0, .1, 0, g);
    plane(2.3, 2.0, word(560, 480, lab, '#fffdf6', '#15202e', 170, '#15202e'), 0, 1.4, 1.011, g); for (const q of [-1, 1]) { box(.12, .9, .12, orng2, q * 1.45, 1.3, 1.05, g); } return g; }
  // muñeco "enviado" (sotana roja, solideo rojo; sin rasgos de persona real)
  function envoy(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = mesh(new T.CylinderGeometry(.32, .5, 1.3, 16), red, 0, .65, 0, g); box(.08, 1.0, .02, ink, 0, .7, .45, g); sph(.32, skin, 0, 1.55, 0, g, 16); const cp = sph(.2, red, 0, 1.78, 0, g, 12); cp.scale.y = .4; for (const q of [-1, 1]) sph(.05, ink, q * .11, 1.6, .28, g, 6); const sm = box(.16, .03, .02, ink, 0, 1.46, .3, g);
    const ar = [-1, 1].map((q) => { const a = grp(q * .38, 1.15, 0, g); mesh(new T.CapsuleGeometry(.09, .42, 4, 10), red, 0, -.25, 0, a); sph(.09, skin, 0, -.52, 0, a, 8); return a; }); const bag = grp(.6, .45, .1, g); box(.45, .32, .14, wood2, 0, 0, 0, bag); g.userData = { ar }; return g; }
  // avioncito de juguete (proa a +x)
  function toyPlane(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const f = mesh(new T.CapsuleGeometry(.45, 2.6, 8, 18), white, 0, 0, 0, g); f.rotation.z = Math.PI / 2; box(1.0, .08, 3.6, cblue, -.1, -.05, 0, g); box(.5, .06, 1.4, cblue, -1.55, .1, 0, g); box(.5, .8, .06, gold, -1.6, .45, 0, g); const nose = sph(.3, gold, 1.7, 0, 0, g, 10); for (let i = 0; i < 5; i++) for (const q of [-1, 1]) sph(.09, glass, -.9 + i * .45, .15, q * .44, g, 8);
    const pr_ = grp(1.95, 0, 0, g); box(.04, 1.1, .14, ink, 0, 0, 0, pr_); g.userData = { pr: pr_ }; return g; }
  // pila de boletas (columna de papel con rayitas)
  const stackT = ctex(128, 512, (x) => { x.fillStyle = '#fffdf6'; x.fillRect(0, 0, 128, 512); x.fillStyle = '#c9cdd6'; for (let i = 0; i < 64; i++) x.fillRect(0, i * 8, 128, 2); });
  // calendario de años que se dan vuelta
  const yearFlip = (par, ys) => { const g = grp(0, 0, 0, par); box(3.2, 2.8, .3, white, 0, 1.4, 0, g); box(3.2, .6, .34, mint2, 0, 2.6, 0, g); for (const q of [-1, 1]) cyl(.08, .08, .5, steel2, q * .9, 2.9, 0, g, 8); const pgs = ys.map((y, i) => { const pg = grp(0, 2.3, .18 + (ys.length - i) * .004, g); plane(3.0, 2.1, word(420, 300, [String(y)], '#ffffff', i === ys.length - 1 ? '#1f9e6e' : '#15202e', 170), 0, -1.05, 0, pg); return pg; }); g.userData = { pgs }; return g; };
  const flipY = (c, t, t0, t1) => { const n = c.userData.pgs.length - 1; c.userData.pgs.forEach((pg, i) => { if (i === n) return; const a = t0 + (t1 - t0) * i / n, u = cl((t - a) / .3); pg.rotation.x = -Math.PI * ease(u); pg.visible = u < .5; }); };

  // ================= A. GANCHO (0): urna "82 %" con boletas que caen, hornero que vota, 3 islas chilenas atrás, pudú que festeja
  const A = grp(0, 0, 0, scene); let foA, urA, hA, pA, isA = [], blA = []; {
    foA = SEA(A, 0x0f5560, 0xbff0dc); mtnAt(A, -46);
    urA = urn(A, .8); urA.position.set(-.7, 0, 1.4); urA.rotation.y = .18;
    hA = hornero(A, .85); hA.position.set(1.5, 0, 2.0); hA.rotation.y = -.7; const sc = grp(0, 1.68, .02, hA.userData.b);
    for (let i = 0; i < 3; i++) { const s = isle(A, 1.45 - (i % 2) * .2); s.position.set(-2.8 + i * 3.0, -.1, -4.2 - (i % 2) * 1.4); isA.push(s); }
    pA = pudu(A, .7); pA.position.set(.2, .5, -5.6);
    for (let i = 0; i < 9; i++) { const b = plane(.6, .8, BALL, 0, 0, 0, A); b.userData.k = i; blA.push(b); }
    anchor('hA', hA, 0, 3.0, 0); anchor('urA', urA, 0, 2.9, 0); anchor('isA', isA[1], 0, 1.6, 0); anchor('pA', pA, 0, 2.2, 0); }

  // ================= B. RECAP (500): buques proa con proa en el canal y reloj (como la parte 1)
  const B = grp(500, 0, 0, scene); let foB, sARb, sCLb, clkB; {
    foB = SEA(B); mtnAt(B, -40);
    sARb = warship(B, 'AR', 0x8a95a6, 1); sARb.position.set(-2.35, 0, .2); sARb.rotation.y = -.55;
    sCLb = warship(B, 'CL', 0x9aa3b0, 1); sCLb.position.set(2.35, 0, .2); sCLb.rotation.y = Math.PI + .55;
    clkB = clock(B, .9); clkB.position.set(0, 3.1, -3.5); flakes(B, 200, 22, 12, 16, 0, 0xffffff);
    anchor('sARb', sARb, 0, 2.2, 0); anchor('sCLb', sCLb, 0, 2.2, 0); }

  // ================= C. ENVIADO (1000): cordillera en el medio, torre AR (izq.) y CL (der.), avioncito con el enviado que va y viene, paloma
  const C = grp(1000, 0, 0, scene); let plC, evC, dvC, trC = []; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0x8cc48a), 0, 0, -30, C, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    for (let i = 0; i < 7; i++) { const h = 3.4 + (i * 53 % 4) * .7, z = -3 - (i % 3) * 2.2, x = -3 + i * 1.0; mesh(new T.ConeGeometry(h * .7, h, 7), toon(0x7a6a8a), x, h / 2, z, C); mesh(new T.ConeGeometry(h * .27, h * .38, 7), snowM, x, h - h * .19, z, C); }
    for (const [q, k] of [[-1, 'AR'], [1, 'CL']]) { const tw = grp(q * 6.2, 0, -1.5, C); box(1.6, 3.2, 1.6, k === 'AR' ? cblue : cream, 0, 1.6, 0, tw); box(1.9, .3, 1.9, k === 'AR' ? white : cred, 0, 3.35, 0, tw); for (let j = 0; j < 3; j++) box(.3, .4, .05, glass, -.4 + j * .4, 2.4, .81, tw); flagOn(tw, k, 0, 3.5, 0, .7); trC.push(tw); }
    const pth = []; for (let i = 0; i <= 30; i++) { const u = i / 30; pth.push(new T.Vector3(mix(-5.6, 5.6, u), 4.6 + 3.2 * Math.sin(Math.PI * u), -1.2)); }
    for (let i = 0; i < 30; i += 2) { const d = sph(.07, basic({ color: 0xffffff }), 0, 0, 0, C, 6); d.position.copy(pth[i]); }
    plC = toyPlane(C, 1.0); evC = envoy(plC, .55); evC.position.set(-.2, .3, 0); evC.rotation.y = Math.PI / 2;
    dvC = dove(C, .7);
    anchor('plC', plC, 0, 1.2, 0); anchor('twA', trC[0], 0, 4.5, 0); anchor('twC', trC[1], 0, 4.5, 0); anchor('dvC', dvC, 0, .6, 0); }

  // ================= D. ACTA (1500): mesa, ACTA DE MONTEVIDEO, dos lapiceras, cañón tachado; calendario 1979→1984
  const D = grp(1500, 0, 0, scene); let docD2, penA, penC, sgA, sgC, canD, xD, yfD, hD, pD; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0x4a3a48), 0, 0, -20, D, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const tb = grp(0, 0, 0, D); box(7.5, .3, 4, wood, 0, 1.5, 0, tb); for (const q of [-1, 1]) for (const r of [-1, 1]) box(.25, 1.5, .25, wood2, q * 3.4, .75, r * 1.7, tb);
    docD2 = plane(3.0, 3.8, ctex(560, 720, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 560, 720); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 78px ${FF}`; x.fillText('ACTA DE', 280, 110); x.fillText('MONTEVIDEO', 280, 196); x.font = `400 44px ${FF}`; x.fillStyle = '#1f9e6e'; x.fillText('ENERO DE 1979', 280, 262); x.fillStyle = '#b0b6c2'; for (let i = 0; i < 7; i++) x.fillRect(60, 310 + i * 38, 440 - (i % 3) * 50, 12); x.fillStyle = '#15202e'; x.fillRect(50, 640, 190, 4); x.fillRect(320, 640, 190, 4); }), 0, 1.66, .1, D); docD2.rotation.x = -Math.PI / 2;
    const mkSig = (x0) => { const s = new T.Mesh(new T.PlaneGeometry(1, .05), basic({ color: 0x1c2f5e })); s.rotation.x = -Math.PI / 2; s.position.set(x0, 1.67, 1.75); D.add(s); return s; }; sgA = mkSig(-.7); sgC = mkSig(.7);
    const mkPen = (c) => { const g = grp(0, 0, 0, D); cyl(.08, .08, 1.8, toon(c), 0, .9, 0, g, 10); mesh(new T.ConeGeometry(.08, .25, 10), gold, 0, -.1, 0, g).rotation.x = Math.PI; g.rotation.z = -.45; return g; }; penA = mkPen(0x74acdf); penC = mkPen(0xd8343f);
    canD = grp(2.6, 1.65, -.9, D); { const br = cyl(.18, .22, 1.6, grey3, .2, .35, 0, canD, 12); br.rotation.z = Math.PI / 2 - .3; for (const q of [-1, 1]) { const w = cyl(.35, .35, .12, wood2, -.3, .3, q * .32, canD, 14); w.rotation.x = Math.PI / 2; } box(.7, .3, .5, olive, -.3, .3, 0, canD); }
    xD = plane(3.4, 1.6, stampT('SIN FUERZA', 'COMPROMISO DE LOS DOS', '#d8343f'), 0, 0, 0, D, { transparent: true });
    yfD = yearFlip(D, [1979, 1980, 1981, 1982, 1983, 1984]); yfD.position.set(0, 1.6, -6.5); { const st = box(.4, 1.6, .4, wood2, 0, .8, -6.5, D); }
    hD = hornero(D, .85); hD.position.set(-4.6, 0, 1.0); hD.rotation.y = .7; pD = pudu(D, .9); pD.position.set(4.6, 0, 1.0); pD.rotation.y = -.7;
    anchor('docD', D, 0, 1.8, .1); anchor('yfD', yfD, 0, 3.0, 0); anchor('canD', canD, 0, .9, 0); }

  // ================= E. CONSULTA (2000): pilas de boletas SÍ y NO que crecen, urna, hornero con boleta, confeti
  const E = grp(2000, 0, 0, scene); let stSi, stNo, lbSi, lbNo, urE, hE, cfE, blE = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0xd8f4e6), 0, 0, -20, E, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const wall = mesh(new T.PlaneGeometry(80, 40), lam(0x2f8f84), 0, 20, -14, E, false);
    const mkSt = (x, c) => { const g = grp(x, 0, -1.5, E); const m = mesh(new T.BoxGeometry(2.2, 1, 1.6), [lam(0xfffdf6, { map: stackT }), lam(0xfffdf6, { map: stackT }), lam(0xfffdf6), lam(0xfffdf6), lam(0xfffdf6, { map: stackT }), lam(0xfffdf6, { map: stackT })], 0, .5, 0, g); m.castShadow = true; box(2.4, .2, 1.8, toon(c), 0, .1, 0, g); g.userData.m = m; return g; };
    stSi = mkSt(-1.7, 0x1f9e6e); stNo = mkSt(1.9, 0xd8343f);
    lbSi = plane(2.6, 1.3, word(520, 260, ['SÍ 82,6 %'], '#1f9e6e', '#ffffff', 120), 0, 0, 0, E); lbNo = plane(2.6, 1.3, word(520, 260, ['NO 17,4 %'], '#d8343f', '#ffffff', 120), 0, 0, 0, E);
    urE = urn(E, .6, ['1984', '']); urE.position.set(4.4, 0, 1.2); urE.rotation.y = -.5;
    hE = hornero(E, .85); hE.position.set(-4.2, 0, 1.4); hE.rotation.y = .6;
    for (let i = 0; i < 6; i++) { const b = plane(.55, .73, BALL, 0, 0, 0, E); b.userData.k = i; blE.push(b); }
    const cs = [0x1f9e6e, 0xff8a2a, 0x74acdf, 0xffd84a, 0xffffff]; cfE = new T.InstancedMesh(new T.PlaneGeometry(.18, .1), basic({ color: 0xffffff, side: T.DoubleSide }), 160); E.add(cfE); { const r = rnd(11), c = new T.Color(); cfE.userData.q = []; for (let i = 0; i < 160; i++) { cfE.setColorAt(i, c.setHex(cs[i % 5])); cfE.userData.q.push([r() * 12 - 6, r() * 8, r() * 6 - 3, r() * 6, .6 + r()]); } }
    anchor('stSi', stSi, 0, 0, 0); anchor('stNo', stNo, 0, 0, 0); anchor('hE', hE, 0, 2.9, 0); }

  // ================= F. MAR (2500): Tierra del Fuego en relieve, las 3 islas, semicírculo de 200 millas (rojo) que se achica a 12; mar argentino (celeste)
  const F = grp(2500, 0, 0, scene), MX = (lo) => (lo + 67) * 2.2, MZ = (la) => -(la + 55) * 2.2; let isF = [], zCL, zAR, ringF; {
    const s = mesh(new T.PlaneGeometry(400, 400), lam(0x173a6e, { emissive: 0x0b2350, emissiveIntensity: .4 }), 0, -.9, 0, F, false); s.rotation.x = -Math.PI / 2;
    const cs = { Chile: [0xf07a6e, 0xa83a3a], Argentina: [0x8ccff5, 0x4a90c0] };
    for (const n of ['Chile', 'Argentina']) for (const r of GEO[n]) { if (!r.some(([lo, la]) => la < -49 && lo > -76)) continue; const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](MX(lo), -MZ(la))); const ge = new T.ExtrudeGeometry(sh, { depth: .5, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(cs[n][0]), lam(cs[n][1])], 0, -.7, 0, F, false); }
    const pts = [[-70.2, -54.95], [-69.3, -54.88], [-68.6, -54.86], [-68.0, -54.88], [-67.4, -54.92], [-66.9, -54.95]]; for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]]; const x0 = MX(a[0]), z0 = MZ(a[1]), x1 = MX(b[0]), z1 = MZ(b[1]); const m = box(Math.hypot(x1 - x0, z1 - z0) + .05, .05, .16, basic({ color: 0x5fe6ff }), (x0 + x1) / 2, -.15, (z0 + z1) / 2, F, false); m.rotation.y = -Math.atan2(z1 - z0, x1 - x0); }
    const cx = MX(-66.7), cz = MZ(-55.2);
    zAR = mesh(new T.PlaneGeometry(60, 60), basic({ color: 0x74acdf, transparent: true, opacity: .0 }), cx + 30, -.32, cz, F, false); zAR.rotation.x = -Math.PI / 2;
    const dg = new T.CircleGeometry(1, 64, -Math.PI / 2, Math.PI); dg.rotateX(-Math.PI / 2); zCL = mesh(dg, basic({ color: 0xff4a4a, transparent: true, opacity: .55, depthWrite: false }), cx + .3, -.25, cz, F, false);
    const rg = new T.RingGeometry(.96, 1.04, 64, 1, -Math.PI / 2, Math.PI); rg.rotateX(-Math.PI / 2); ringF = mesh(rg, basic({ color: 0xffffff, transparent: true, opacity: .9, side: T.DoubleSide }), cx + .3, -.22, cz, F, false);
    for (const [lo, la] of [[-66.95, -55.05], [-66.85, -55.3], [-66.5, -55.2]]) { const i = isle(F, .42); i.position.set(MX(lo), -.2, MZ(la)); isF.push(i); }
    anchor('isF', F, MX(-66.8), .6, MZ(-55.2)); anchor('z200', F, cx + 9, .2, cz - 1.5); anchor('z12', F, cx + 1.3, .2, cz + .6); anchor('mAR', F, cx + 6, .2, cz + 5); }

  // ================= G. SENADO (3000): hemiciclo de 46 bancas (23 SÍ, 22 NO, 1 abst.), balanza ISLAS vs. MAR, hornero y pudú
  const G = grp(3000, 0, 0, scene); let seatG, balG, armG, panL, panR, hG, pG, ordG = []; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0x6b3a46), 0, 0, -20, G, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const carpet = mesh(new T.CircleGeometry(6.6, 48, 0, Math.PI), lam(0x8a2a3a), 0, .02, -1.5, G, false); carpet.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 9; i++) cyl(.35, .4, 9, cream, -12 + i * 3, 4.5, -11, G, 12);
    seatG = new T.InstancedMesh(new T.SphereGeometry(.32, 12, 8), toon(0xffffff), 46); seatG.castShadow = true; G.add(seatG);
    const deskI = new T.InstancedMesh(new T.BoxGeometry(.6, .5, .4), wood, 46); deskI.castShadow = true; G.add(deskI);
    { const m = new T.Matrix4(), q = new T.Quaternion(), v = new T.Vector3(), sc = new T.Vector3(1, 1, 1); let k = 0; const rows = [[3.6, 13], [4.6, 15], [5.6, 18]];
      for (const [r, n] of rows) for (let j = 0; j < n; j++) { const a = Math.PI * (j + .5) / n, x = -Math.cos(a) * r, z = -1.5 - Math.sin(a) * r, y = (r - 3.6) * .6; ordG.push([a, k]); q.setFromEuler(new T.Euler(0, Math.PI / 2 - a + Math.PI, 0)); m.compose(v.set(x, y + .25, z), q, sc); deskI.setMatrixAt(k, m); m.compose(v.set(x * 1.06, y + .85, z * 1 - .1), q, sc); seatG.setMatrixAt(k, m); k++; } }
    // orden de colores por ángulo: los 23 SÍ a la izquierda, 1 abst. y los 22 NO a la derecha
    ordG.sort((a, b) => a[0] - b[0]); seatG.userData.col = new Array(46); ordG.forEach(([a, k], i) => { seatG.userData.col[k] = i < 23 ? 2 : i === 23 ? 0 : 1; }); seatG.userData.rank = {}; ordG.forEach(([a, k], i) => { seatG.userData.rank[k] = i < 23 ? 22 - i : i === 23 ? 99 : i - 24; });
    balG = grp(0, 0, 2.2, G); cyl(.5, .8, .3, gold2, 0, .15, 0, balG, 16); cyl(.12, .12, 3.2, gold, 0, 1.7, 0, balG, 10); sph(.25, gold, 0, 3.35, 0, balG, 12);
    armG = grp(0, 3.3, 0, balG); box(4.6, .14, .14, gold, 0, 0, 0, armG);
    const mkPan = (x) => { const p = grp(x, 0, 0, armG); for (const a of [0, 2.1, 4.2]) { const c = cyl(.02, .02, 1.6, ink, Math.cos(a) * .35, -.8, Math.sin(a) * .35, p, 4); c.rotation.z = Math.cos(a) * .2; c.rotation.x = -Math.sin(a) * .2; } const d = cyl(.85, .7, .12, gold2, 0, -1.6, 0, p, 20); return p; };
    panL = mkPan(-2.2); panR = mkPan(2.2);
    { const s = isle(panL, .55); s.position.set(-.25, -1.25, 0); const s2 = isle(panL, .42); s2.position.set(.3, -1.3, .25); const s3 = isle(panL, .38); s3.position.set(.15, -1.32, -.3); }
    { const w = cyl(.75, .75, .3, toon(0x3a8fd8), 0, -1.4, 0, panR, 20); for (let i = 0; i < 3; i++) { const c = mesh(new T.TorusGeometry(.25, .07, 6, 12, Math.PI), white, -.4 + i * .4, -1.25, .2, panR); } flagOn(panR, 'AR', .45, -1.5, -.2, .3); }
    hG = hornero(G, .9); hG.position.set(-3.6, 0, 3.4); hG.rotation.y = .5; pG = pudu(G, .9); pG.position.set(3.6, 0, 3.4); pG.rotation.y = -.5;
    anchor('balG', balG, 0, 3.6, 0); anchor('panL', panL, 0, -1.0, 0); anchor('panR', panR, 0, -1.0, 0); anchor('seatL', G, -3.8, 2.4, -4.0); anchor('seatR', G, 3.8, 2.4, -4.0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const SUNC = [[0xfff0d8, 2.2], [0x9fb8ff, 1.6], [0xfff4e0, 2.3], [0xffd8a8, 2.2], [0xffffff, 2.2], [0xffffff, 2.0], [0xffe0c8, 2.2]];
  const fallTo = (u, y0, y1) => u <= 0 ? y0 : mix(y0, y1, cl(u) * cl(u)) + (u > 1 ? .15 * land(u - 1) : 0);
  const cm = new T.Matrix4(), cq = new T.Quaternion(), cv = new T.Vector3(), cs1 = new T.Vector3(1, 1, 1), cc = new T.Color();
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK2[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0); sun.color.setHex(SUNC[id][0]); sun.intensity = SUNC[id][1]; hemi.intensity = 1.35;
    fall.forEach((o) => fallAnim(o, t));
    if (A.visible) {
      foam(foA, t); const v = t - P.VOT;
      hAnim(hA, t, { wow: t > P.ARGW ? 1 : .3, up: v > 0 && v < .5, nod: t > P.ARGW && t < P.VOT, look: -.4 });
      urA.position.y = .12 * land(v - .1); urA.rotation.y = .18 + .04 * Math.sin(t * 1.4);
      blA.forEach((b) => { const k = b.userData.k, u = (t + 1.2 - k * .42) % 3.8 / 1.1; b.visible = u < 1; b.position.set(-.7 + .25 * Math.sin(k * 2.1), mix(6.0, 2.3, u * u), 1.4 + .1 * Math.cos(k)); b.rotation.set(0, .4 * Math.sin(k + t), .5 * Math.sin(t * 3 + k) * (1 - u)); });
      isA.forEach((s, i) => { s.position.y = -.1 + .12 * Math.sin(t * 1.5 + i) + .3 * land(t - P.TRES - i * .12); });
      const c = t - P.CHI; pAnim(pA, t, { wow: c > 0 ? 1 : 0, up: c > 0 ? 1 : 0, cheer: c > 0 ? 1 : 0, jump: c > 0 ? 1 : 0 });
    }
    if (B.visible) { foam(foB, t); rock(sARb, t, 1.2, 0); rock(sCLb, t, 1.2, 1.7); setClock(clkB, 21 + 2.5 * pr(t, P.PAR, P.GUE + .5)); clkB.scale.setScalar(.9 * (1 + .14 * land(t - P.HOR))); }
    if (C.visible) {
      const u0 = t - P.ENV, per = 2.4, ph = u0 <= 0 ? 0 : (u0 / per), leg = Math.floor(ph), fr = ease(ph - leg), dir = leg % 2 ? -1 : 1, uu = dir > 0 ? fr : 1 - fr;
      const px = mix(-5.6, 5.6, uu), py = 4.6 + 3.2 * Math.sin(Math.PI * uu); plC.position.set(u0 <= 0 ? -5.6 : px, u0 <= 0 ? 4.6 + .1 * Math.sin(t * 3) : py, -1.2); plC.rotation.set(0, dir > 0 ? 0 : Math.PI, (dir > 0 ? 1 : -1) * Math.cos(Math.PI * uu) * .45);
      plC.userData.pr.rotation.x = t * 30; evC.userData.ar[1].rotation.z = 2.4 + .4 * Math.sin(t * 10); evC.userData.ar[0].rotation.z = -.2;
      trC.forEach((w, i) => { w.position.y = .2 * land(t - P.ENV - (i ? per : 0) - per * .95); });
      const d = ease(pr(t, P.FRE, P.PAPA + 1.2)); dvC.visible = t > P.FRE - .1; dvC.position.set(mix(9, 1.5, d), mix(10, 7.6, d) + .25 * Math.sin(t * 7), mix(-8, -.5, d)); dvC.rotation.y = mix(-2.6, -Math.PI / 2 - .6, d); flap(dvC, t);
    }
    if (D.visible) {
      const sa = pr(t, P.FIR - .2, P.FIR + .5), sc_ = pr(t, P.FIR + .2, P.FIR + .9);
      sgA.scale.x = Math.max(.001, sa * .9); sgA.position.x = -.7 - .45 + sa * .45; sgC.scale.x = Math.max(.001, sc_ * .9); sgC.position.x = .7 - .45 + sc_ * .45;
      const wig = (u) => u > 0 && u < 1 ? 1 : 0; const oA = 1 - ease(pr(t, P.FIR - .7, P.FIR - .2)) + ease(pr(t, P.FIR + .55, P.FIR + 1.0)), oC = 1 - ease(pr(t, P.FIR - .3, P.FIR + .2)) + ease(pr(t, P.FIR + .95, P.FIR + 1.4)); penA.position.set(-1.15 + sa * .9 + .06 * Math.sin(t * 30) * wig(sa) - 2.4 * oA, 1.72 + (wig(sa) ? .05 * Math.abs(Math.sin(t * 25)) : .3) + 1.2 * oA, 1.75 + oA); penC.position.set(.25 + sc_ * .9 + .06 * Math.sin(t * 31) * wig(sc_) + 3.0 * oC, 1.72 + (wig(sc_) ? .05 * Math.abs(Math.sin(t * 24)) : .3) + 1.2 * oC, 1.75 + oC);
      const f = t - P.FUE; xD.visible = f > 0; { const su = cl(f / .2); xD.position.set(.2, mix(7, 2.9, su * su) + .15 * land(f - .2), -.4); xD.scale.setScalar(Math.max(.01, mix(1.5, .85, su))); xD.lookAt(cam.position); }
      canD.position.y = 1.65 + .3 * land(f - .2); canD.rotation.y = -.5; flipY(yfD, t, P.PAZ, P.SEIS + .9); yfD.position.y = 1.6 + .25 * land(t - P.SEIS - 1.2);
      hAnim(hD, t, { wow: f > 0 ? .5 : 0, nod: t > P.FIR && t < P.FIR + 1 }); pAnim(pD, t, { wow: f > 0 ? .5 : 0, tilt: t > P.PAZ ? .25 : 0 });
    }
    if (E.visible) {
      const g = ease(pr(t, P.O82 - .3, P.O82 + 1.1)), hs = .05 + 4.8 * g, hn = .05 + 1.01 * g;
      stSi.userData.m.scale.y = hs; stSi.userData.m.position.y = hs / 2 + .2; stNo.userData.m.scale.y = hn; stNo.userData.m.position.y = hn / 2 + .2;
      lbSi.position.set(-1.7, Math.max(.9, hs * .5), -.6); lbNo.position.set(1.9, hn + .9, -.6); lbSi.visible = lbNo.visible = g > .05; lbSi.scale.setScalar(Math.max(.01, Math.min(1, g * 1.5))); lbNo.scale.copy(lbSi.scale);
      an.stSi.position.y = hs + 1.9; an.stNo.position.y = hn + 1.9;
      blE.forEach((b) => { const k = b.userData.k, u = (t - P.CONS + 3 - k * .5) % 3 / 1.0; b.visible = u < 1 && t > P.M84; b.position.set(4.4 + .2 * Math.sin(k), mix(5, 1.75, u * u), 1.2); b.rotation.set(0, -.5, .4 * Math.sin(t * 3 + k)); });
      const s = t - P.SI; hAnim(hE, t, { up: s > 0, jump: s > 0, wow: s > 0 ? 1 : .3, look: .3 });
      cfE.visible = s > 0; if (s > 0) { cfE.userData.q.forEach(([x, y, z, r, v], i) => { const yy = 9 - ((s * 2.2 * v + y) % 9); cq.setFromEuler(new T.Euler(s * 4 + r, s * 3 + r, 0)); cm.compose(cv.set(x + .4 * Math.sin(s * 2 + r), yy, z), cq, cs1); cfE.setMatrixAt(i, cm); }); cfE.instanceMatrix.needsUpdate = true; }
    }
    if (F.visible) {
      isF.forEach((s, i) => { s.scale.setScalar(.42 * (1 + .25 * Math.max(0, Math.sin(t * 3 + i)))); });
      const R200 = 9, R12 = .55, gr = ease(pr(t, P.DOS - .2, P.DOS + .6)), sh = ease(pr(t, P.DOC - .5, P.DOC + .3)), r = Math.max(.01, mix(.01, R200, gr) * (1 - sh) + R12 * sh);
      zCL.scale.set(r, 1, r * .75); ringF.scale.copy(zCL.scale); zCL.visible = ringF.visible = t > P.DOS - .2; zAR.material.opacity = .4 * sh;
      an.z200.position.x = zCL.position.x + r * .72; an.z12.position.x = zCL.position.x + r + .3;
    }
    if (G.visible) {
      const u23 = t - P.V23, u22 = t - P.V22, col = seatG.userData.col, rank = seatG.userData.rank;
      for (let k = 0; k < 46; k++) { const c = col[k], rk = rank[k]; let h = 0xffffff; if (c === 2 && u23 > rk * .025) h = 0x2fd08a; if (c === 1 && u22 > rk * .025) h = 0xff4a4a; if (c === 0 && u22 > .6) h = 0x9aa3b0; seatG.setColorAt(k, cc.setHex(h)); } seatG.instanceColor.needsUpdate = true;
      const tilt = t < P.SOLO ? .25 * Math.sin(t * 2.2) : t < P.V22 + .6 ? .18 * Math.sin(t * 5) * Math.exp(-(t - P.SOLO) * .8) : -.06 + .03 * Math.sin(t * 2.5);
      armG.rotation.z = tilt; panL.rotation.z = -tilt; panR.rotation.z = -tilt;
      const e = t - P.GAN; hAnim(hG, t, { wow: e > 0 ? 1 : .3, look: -.5, cross: e > 0 }); pAnim(pG, t, { wow: e > 0 ? 1 : .3, look: .5, tilt: e > 0 ? .3 : 0 });
    }
  } };
}
