// Chile y Argentina, "rehenes mutuos" en la Patagonia: seis decorados (x = 0/500/.../2500). Esquemas, no a escala, salvo el mapa (Natural Earth 1:10m).
//  MAPA de la Patagonia con dos camiones (0) · RUTA QUE SE CORTA en el fiordo + reloj de 20 h (500) · BARCAZA en el estrecho (1000)
//  BLOQUEO 2021 con fila de camiones e isla con candado (1500) · RUTA NUEVA por fiordos (2000) · TÚNEL en corte bajo el estrecho (2500)
// Reusables: truck(par, cab, scarf) camión de juguete con pingüino chofer, peng() pingüino con bufanda y gorro, gate() barrera de frontera, barge() barcaza, clock3d().
import { GEOR } from './_rehenes.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, eout = (x) => 1 - (1 - cl(x)) ** 3, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const SK = [skT('#1d2b4f', '#3a6f9a', '#9fd8d6'), skT('#ffb37a', '#ffd9b0', '#fff1dd'), skT('#7fc6e6', '#bfe6f0', '#f1fbff'), skT('#5b4a7a', '#a77fa0', '#ffc59a'), skT('#8fd0e8', '#cdeef2', '#fff6e6'), skT('#1d2b4f', '#2f5f86', '#6fb4c8')];
  scene.add(new T.HemisphereLight(0xfff8f0, 0xb7a58f, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const CL = 0xe8504a, AR = 0x74b9ea, navy = toon(0x1d2b4f), cre = toon(0xfff4e2), white = toon(0xffffff), org = toon(0xff7a2f), org2 = toon(0xc9561a), yel = toon(0xffd23f), turq = toon(0x3cc6c2), lila = toon(0x7a4b9c), clM = toon(CL), clM2 = toon(0xa8302c), arM = toon(AR), arM2 = toon(0x3f86b8), ink = toon(0x1b1d2e), grey = toon(0x8a93a3), grey2 = toon(0x4b5263), tire = toon(0x2a2a33), ice = toon(0xe8f8ff), ice2 = toon(0x9fd8ea), steppe = toon(0xd8c38f), moss = toon(0x7fb38a), rock = toon(0x8c7a6b), rock2 = toon(0x6a5a4f), wood = toon(0xa9683a), skin = toon(0xffb347);
  const glow = (c) => basic({ color: c });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1) => { const g = grp(x, y, z, par); cyl(.05, .05, 2.6, white, 0, 1.3, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, 2.1, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const sign = (par, x, z, txt, bg, fg, w = 2.2, h = .8, pole = 1.6, fs = 120) => { const g = grp(x, 0, z, par); cyl(.05, .05, pole, grey2, 0, pole / 2, 0, g, 8); box(w + .1, h + .1, .08, ink, 0, pole + h / 2 - .1, -.02, g); plane(w, h, word(Math.round(w * 200), Math.round(h * 200), txt, bg, fg, fs), 0, pole + h / 2 - .1, .03, g); return g; };

  // ---- pingüino con bufanda y gorro de lana (mira a +z)
  function peng(par, scarf, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = sph(.5, navy, 0, .62, 0, g, 22); bd.scale.set(.9, 1.15, .85); const be = sph(.4, white, 0, .58, .14, g, 18); be.scale.set(.85, 1.1, .6);
    const h = grp(0, 1.25, 0, g); sph(.36, navy, 0, 0, 0, h, 20); const fc = sph(.27, white, 0, -.02, .14, h, 16); fc.scale.set(1, .9, .7);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .12, .06, .3, h); sph(.065, white, 0, 0, 0, e, 10); sph(.038, ink, 0, 0, .04, e, 8); u.eyes.push(e); }
    const bk = mesh(new T.ConeGeometry(.08, .26, 10), skin, 0, -.07, .38, h); bk.rotation.x = Math.PI / 2;
    const hat = grp(0, .2, 0, h); mesh(new T.SphereGeometry(.36, 18, 10, 0, 6.2832, 0, 1.45), scarf, 0, 0, 0, hat); const rib = mesh(new T.TorusGeometry(.33, .07, 8, 20), white, 0, .02, 0, hat); rib.rotation.x = Math.PI / 2; sph(.11, white, 0, .38, 0, hat, 10); u.hat = hat;
    const sc = mesh(new T.TorusGeometry(.33, .09, 8, 20), scarf, 0, 1.0, 0, g); sc.rotation.x = Math.PI / 2; const tl = box(.14, .4, .06, scarf, .18, .78, .33, g); tl.rotation.z = .2;
    u.ar = [-1, 1].map((q) => { const a = grp(q * .44, .9, 0, g); const f = sph(.12, navy, 0, -.3, 0, a, 10); f.scale.set(.5, 2.4, 1); return a; });
    for (const q of [-1, 1]) { const ft = sph(.13, skin, q * .17, .04, .14, g, 10); ft.scale.set(1, .4, 1.5); }
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (.15 + (o.up || 0) * 2.2 + (o.flap || 0) * .7 * Math.abs(Math.sin(t * 16 + i))); }); u.h.rotation.z = .12 * Math.sin(t * 4) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.hat.position.y = .2 + .18 * (o.wow || 0) * hop(t, 9); };
  // ---- camión de juguete con pingüino chofer (mira a +z)
  function truck(par, cab, scarf, s = 1, load = null) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const body = grp(0, 0, 0, g); u.body = body;
    box(1.25, .25, 3.3, grey2, 0, .42, -.25, body); box(1.2, .35, 1.05, cab, 0, .7, .95, body); for (const q of [-1, 1]) box(.12, .95, 1.05, cab, q * .54, 1.0, .95, body); box(1.2, .95, .12, cab, 0, 1.0, .46, body); box(1.22, .4, .5, cab, 0, .74, 1.6, body);
    for (const q of [-1, 1]) box(.1, .6, .08, cab, q * .55, 1.22, 1.45, body); box(1.24, .12, 1.1, white, 0, 1.52, .95, body);
    for (const q of [-1, 1]) { sph(.1, yel, q * .42, .78, 1.87, body, 8); }
    box(1.3, 1.25, 2.15, load || cre, 0, 1.18, -.85, body); box(1.32, .14, 2.17, cab, 0, 1.82, -.85, body); box(1.32, .14, 2.17, cab, 0, .58, -.85, body);
    u.wh = []; for (const z of [1.1, -.55, -1.45]) for (const q of [-1, 1]) { const w = cyl(.3, .3, .2, tire, q * .62, .3, z, g, 16); w.rotation.z = Math.PI / 2; cyl(.13, .13, .22, grey, q * .62, .3, z, g, 10).rotation.z = Math.PI / 2; u.wh.push(w); }
    const pg = peng(body, scarf, .62); pg.position.set(0, .5, 1.0); u.pg = pg;
    g.userData = u; return g;
  }
  const tAnim = (g, t, moving, o = {}) => { const u = g.userData; u.body.position.y = moving ? .03 * hop(t, 14) : .012 * Math.sin(t * 30); u.body.rotation.x = o.brake ? -.12 * o.brake : 0; pAnim(u.pg, t, o); };
  const gate = (par, x, z, ry = 0, s = 1) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); g.rotation.y = ry; box(.35, .6, .35, yel, -1, .3, 0, g); const arm = grp(-1, .55, 0, g); for (let i = 0; i < 5; i++) box(.42, .14, .12, i % 2 ? white : toon(0xe8504a), .25 + i * .42, 0, 0, arm); g.userData.arm = arm; cyl(.05, .05, .5, grey2, 1.1, .25, 0, g, 6); return g; };
  const FLC = ctex(270, 180, (x) => { x.fillStyle = '#e8504a'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#fff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#2c5fa8'; x.fillRect(0, 0, 90, 90); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 12 : 30, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(45 + r * Math.cos(a), 45 + r * Math.sin(a)); } x.fill(); });
  const FLA = ctex(270, 180, (x) => { x.fillStyle = '#74b9ea'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f2b134'; x.beginPath(); x.arc(135, 90, 20, 0, 7); x.fill(); });

  // ================= A. MAPA de la Patagonia (x=0): X = (lon+69)*.55, Z = -(lat+48.5)*.8
  const A = grp(0, 0, 0, scene), MX = (lo) => (lo + 69) * .55, MZ = (la) => -(la + 48.5) * .8, V = (lo, la, y = .62) => new T.Vector3(MX(lo), y, MZ(la)); let trC, trA, routeC, routeA, cvC, cvA, gatesA = [], bargeA, pins = []; {
    const se = mesh(new T.PlaneGeometry(300, 300), lam(0x2a6f96), 0, -.3, 0, A); se.rotation.x = -Math.PI / 2; for (let i = 0; i < 70; i++) { const q = box(1.1, .02, .07, basic({ color: 0x8fd3e6 }), -16 + (i * 7 % 33), -.27, -12 + (i * 5 % 25), A); q.castShadow = false; q.userData.k = i; }
    A.userData.ws = A.children.filter((o) => o.userData.k !== undefined);
    const shp = (r) => { const s = new T.Shape(); r.forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); return s; };
    const slab = (r, h, mt, ms) => { const g = new T.ExtrudeGeometry(shp(r), { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, -.3, 0, A); };
    const ln = (r, y, w, c) => mesh(new T.TubeGeometry(new T.CatmullRomCurve3(r.map(([a, b]) => new T.Vector3(MX(a), y, MZ(b))), true, 'catmullrom', 0), r.length * 3, w, 4, true), basic({ color: c }), 0, 0, 0, A, false);
    for (const r of GEOR.Chile) { slab(r, .62, lam(0xf0675f), lam(0xa8302c)); ln(r, .33, .025, 0xffffff); }
    for (const r of GEOR.Argentina) { slab(r, .5, lam(0x8cc7ef), lam(0x3f86b8)); ln(r, .21, .025, 0xffffff); }
    const pC = [[-72.07, -45.57], [-71.55, -45.85], [-71.0, -46.6], [-70.75, -48.2], [-71.0, -50.0], [-71.8, -51.2], [-72.3, -51.55], [-72.5, -51.75], [-71.9, -52.3], [-71.3, -52.85], [-70.92, -53.15]];
    const pA = [[-69.22, -51.62], [-69.5, -52.05], [-69.57, -52.25], [-69.55, -52.45], [-69.55, -52.62], [-69.3, -52.85], [-68.9, -53.1], [-68.6, -53.3], [-68.2, -53.55], [-67.72, -53.79]];
    cvC = new T.CatmullRomCurve3(pC.map(([a, b]) => V(a, b, Math.max(.36, .36))), false, 'centripetal'); cvA = new T.CatmullRomCurve3(pA.map(([a, b]) => V(a, b, .36)), false, 'centripetal');
    for (const q of [cvC, cvA]) q.points.forEach((v) => { v.y = .36; });
    routeC = mesh(new T.TubeGeometry(cvC, 160, .09, 6, false), glow(0xffd23f), 0, 0, 0, A, false); routeA = mesh(new T.TubeGeometry(cvA, 160, .09, 6, false), glow(0xff7a2f), 0, 0, 0, A, false);
    trC = truck(A, clM, clM, .33); trA = truck(A, arM, arM, .33);
    for (const [lo, la, n] of [[-71.62, -45.88, 'c0'], [-72.35, -51.62, 'c1'], [-69.52, -52.12, 'a0'], [-68.62, -53.3, 'a1']]) { const gg = gate(A, MX(lo) + .3, MZ(la), Math.PI / 2, .38); gg.position.y = .3; gg.userData.n = n; gatesA.push(gg); }
    bargeA = grp(0, 0, 0, A); box(1.1, .14, .7, org, 0, .25, 0, bargeA); box(1.12, .05, .72, white, 0, .33, 0, bargeA);
    for (const [lo, la, c, n] of [[-72.07, -45.57, clM, 'coy'], [-70.92, -53.15, clM, 'pa'], [-69.22, -51.62, arM, 'rg'], [-67.72, -53.79, arM, 'rgr']]) { const g = grp(MX(lo), .4, MZ(la), A); cyl(.03, .03, .55, ink, 0, .27, 0, g, 6); sph(.13, white, 0, .6, 0, g, 12); sph(.08, c, 0, .6, .06, g, 10); pins.push(g); anchor(n, g, 0, .8, 0); }
    anchor('trC', trC, 0, 2.6, 0); anchor('trA', trA, 0, 2.6, 0); anchor('tdf', A, MX(-68.6), .4, MZ(-53.9)); anchor('estr', A, MX(-69.6), .4, MZ(-52.55)); anchor('chi', A, MX(-73.2), .5, MZ(-47.5)); anchor('arg', A, MX(-68.0), .5, MZ(-47.5)); }

  // ================= B. RUTA QUE SE CORTA (x=500)
  const B = grp(500, 0, 0, scene); let trB, exB, detB, clk, hM, hH, crackB; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0x8bbf95), 0, 0, -20, B); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 30; i++) { const s = sph(.6 + (i % 4) * .3, white, -14 + (i * 7) % 28, -.2, 8 - (i * 11) % 14, B, 10); s.scale.y = .25; }
    const rd = mesh(new T.PlaneGeometry(2.6, 14), lam(0x4b5263), 0, .02, 4, B); rd.rotation.x = -Math.PI / 2; for (let i = 0; i < 7; i++) { const d = box(.15, .02, .8, yel, 0, .04, 10 - i * 1.9, B); d.castShadow = false; }
    const wt = mesh(new T.PlaneGeometry(200, 7), lam(0x2f8fb0), 0, -.05, -6.4, B); wt.rotation.x = -Math.PI / 2; for (let i = 0; i < 26; i++) { const q = box(1, .02, .06, basic({ color: 0xbfeaf5 }), -12 + (i * 5) % 24, .0, -4 - (i * 3) % 6, B); q.castShadow = false; }
    const bank = box(200, .5, .6, rock, 0, -.1, -2.9, B);
    for (let i = 0; i < 14; i++) { const x = -13 + i * 2.1, h = 2.5 + (i * 37 % 5) * .6; const c = box(2.2, h, 2.4, i % 2 ? ice : ice2, x, h / 2 - .2, -11 - (i % 3) * .5, B); c.rotation.y = (i % 3 - 1) * .1; const tp = mesh(new T.ConeGeometry(1.2, 1.2, 4), white, x, h - .2 + .5, -11 - (i % 3) * .5, B); tp.rotation.y = .7; }
    for (let i = 0; i < 6; i++) { const m = mesh(new T.ConeGeometry(4 + i % 3, 9 + (i % 2) * 3, 5), rock2, -18 + i * 7.5, 4, -22 - (i % 2) * 3, B); mesh(new T.ConeGeometry(1.6 + (i % 3) * .4, 3.5, 5), white, -18 + i * 7.5, 7.6 + (i % 2) * 1.4, -22 - (i % 2) * 3, B); }
    crackB = grp(0, 0, -9.6, B); for (let i = 0; i < 6; i++) { const s = box(1.0, .9, .9, ice, -2 + i * .8, 0, 0, crackB); s.userData.k = i; }
    const fin = sign(B, -1.45, -2.2, ['FIN DEL', 'CAMINO'], '#ffd23f', '#1b1d2e', 1.5, 1.0, 1.4, 90); gate(B, 0, -2.4, 0, 1);
    trB = truck(B, clM, clM, .8); exB = plane(.9, .9, ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#1b1d2e'; x.strokeText('!', 128, 230); x.fillStyle = '#ffd23f'; x.fillText('!', 128, 230); }), 0, 2.6, 0, trB, { transparent: true });
    detB = grp(1.9, 0, -1.4, B); { cyl(.07, .07, 2.4, grey2, 0, 1.2, 0, detB, 8); const ar = new T.Shape(); ar.moveTo(-1.2, -.35); ar.lineTo(.6, -.35); ar.lineTo(.6, -.65); ar.lineTo(1.3, 0); ar.lineTo(.6, .65); ar.lineTo(.6, .35); ar.lineTo(-1.2, .35); ar.closePath(); const ag = new T.ExtrudeGeometry(ar, { depth: .12, bevelEnabled: false }); mesh(ag, toon(AR), .3, 2.3, -.06, detB); plane(2.0, .55, word(500, 140, 'ARGENTINA', null, '#1b1d2e', 110), .2, 2.3, .08, detB, { transparent: true }); }
    clk = grp(3.3, 0, -4.5, B); { cyl(.12, .12, 3, grey2, 0, 1.5, 0, clk, 8); const face = cyl(1.6, 1.6, .25, white, 0, 4.4, 0, clk, 40); face.rotation.x = Math.PI / 2; const rim = mesh(new T.TorusGeometry(1.6, .14, 10, 40), org, 0, 4.4, .05, clk); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; box(.08, .28, .05, ink, Math.sin(a) * 1.3, 4.4 + Math.cos(a) * 1.3, .15, clk).rotation.z = -a; }
      hM = grp(0, 4.4, .2, clk); box(.08, 1.25, .05, ink, 0, .55, 0, hM); hH = grp(0, 4.4, .22, clk); box(.12, .8, .05, org2, 0, .35, 0, hH); sph(.12, ink, 0, 4.4, .26, clk, 10); }
    anchor('trB', trB, 0, 3, 0); anchor('clk', clk, 0, 6.3, 0); anchor('fin', fin, 0, 3, 0); anchor('glaB', B, 0, 4, -11); }

  // ================= C. BARCAZA en el estrecho (x=1000)
  const C = grp(1000, 0, 0, scene); let brC, trCc, carC, wkC = [], gullC; {
    const wt = mesh(new T.PlaneGeometry(200, 200), lam(0x2f8fb0), 0, -.05, 0, C); wt.rotation.x = -Math.PI / 2; for (let i = 0; i < 60; i++) { const q = box(.9, .02, .06, basic({ color: 0xd6f3fa }), -14 + (i * 7) % 28, 0, -10 + (i * 5) % 16, C); q.castShadow = false; q.userData.k = i; wkC.push(q); }
    const shore = (x0, x1, txt) => { const g = grp((x0 + x1) / 2, 0, 0, C); box(x1 - x0, .7, 30, steppe, 0, .1, -8, g); box(x1 - x0, .1, 30, moss, 0, .5, -8, g); const r = mesh(new T.PlaneGeometry(x1 - x0, 1.4), lam(0x4b5263), 0, .56, 0, g); r.rotation.x = -Math.PI / 2; return g; };
    const L = shore(-14, -3.2), R = shore(3.2, 14); const rampL = box(1.2, .1, 1.4, grey, -3.3, .3, 0, C), rampR = box(1.2, .1, 1.4, grey, 3.3, .3, 0, C);
    sign(C, -3.9, 1.3, 'CHILE', '#e8504a', '#ffffff', 1.4, .6, 1.2, 110); sign(C, 3.9, 1.3, 'CHILE', '#e8504a', '#ffffff', 1.4, .6, 1.2, 110); sign(C, 3.9, -2.0, ['TIERRA', 'DEL FUEGO'], '#fff4e2', '#1d2b4f', 2.0, 1.1, 1.8, 80);
    flagOn(C, -6.2, .55, -2.2, FLC, .8); flagOn(C, 5.6, .55, -2.6, FLC, .8);
    for (let i = 0; i < 5; i++) { const q = (i * 37) % 5; const s = sph(.5 + q * .1, moss, -9 + i * 1.3, .6, -3 - q * .6, C, 10); s.scale.y = .5; const s2 = sph(.5 + q * .1, moss, 8 + i * 1.3, .6, -3.5 - q * .5, C, 10); s2.scale.y = .5; }
    brC = grp(-2.4, 0, 0, C); box(3.6, .4, 1.8, org, 0, .1, 0, brC); box(3.6, .08, 1.8, toon(0xffe1c7), 0, .34, 0, brC); for (const q of [-1, 1]) box(3.6, .25, .08, white, 0, .5, q * .88, brC); box(.6, 1.1, .5, white, -.4, .9, -.75, brC); box(.65, .12, .55, org2, -.4, 1.5, -.75, brC); cyl(.06, .06, .8, ink, -.4, 1.9, -.75, brC, 6);
    trCc = truck(brC, arM, arM, .48); trCc.position.set(.55, .38, .2); trCc.rotation.y = Math.PI / 2; carC = grp(-.9, .38, .35, brC); box(.9, .35, .5, yel, 0, .25, 0, carC); box(.5, .28, .46, toon(0xbfe9f7), -.05, .5, 0, carC); for (const [x, z] of [[.3, .25], [-.3, .25], [.3, -.25], [-.3, -.25]]) cyl(.12, .12, .08, tire, x, .1, z, carC, 10).rotation.x = Math.PI / 2;
    gullC = grp(0, 3, -1, C); { const b = sph(.18, white, 0, 0, 0, gullC, 10); b.scale.set(1.6, .8, .8); for (const q of [-1, 1]) { const w = box(.9, .04, .25, white, 0, 0, 0, gullC); w.position.x = 0; w.position.z = q * .4; w.userData.q = q; } }
    anchor('brC', brC, 0, 2.2, 0); anchor('tdfC', C, 6.8, 3.6, -2.8); anchor('trCc', trCc, 0, 2.4, 0); }

  // ================= D. BLOQUEO de 2021 (x=1500) + isla con candado (x=1508)
  const D = grp(1500, 0, 0, scene); let qD = [], barrD, lockD, chainD, pD; {
    const fl = mesh(new T.PlaneGeometry(200, 200), lam(0xd6c08c), 0, 0, -20, D); fl.rotation.x = -Math.PI / 2; const rd = mesh(new T.PlaneGeometry(3.4, 120), lam(0x4b5263), 0, .02, -40, D); rd.rotation.x = -Math.PI / 2; for (let i = 0; i < 40; i++) { const d = box(.14, .02, .9, white, 0, .04, 6 - i * 3, D); d.castShadow = false; }
    for (let i = 0; i < 22; i++) { const s = sph(.4 + (i % 3) * .2, moss, (i % 2 ? 1 : -1) * (3 + (i * 7) % 6), .1, -(i * 9) % 60, D, 8); s.scale.y = .5; }
    const wt = mesh(new T.PlaneGeometry(14, 12), lam(0x2f8fb0), 8.5, .03, -4.5, D); wt.rotation.x = -Math.PI / 2;
    barrD = grp(0, 0, 1.6, D); { for (let i = 0; i < 9; i++) { const tr = mesh(new T.TorusGeometry(.32, .14, 8, 16), tire, -1.4 + (i % 3) * .55, .15 + Math.floor(i / 3) * .25, 0, barrD); tr.rotation.x = Math.PI / 2; tr.position.x += (Math.floor(i / 3) % 2) * .25; } gate(barrD, .6, .2, 0, 1); const sg = sign(barrD, 1.6, .3, ['RUTA', 'CORTADA'], '#ff7a2f', '#ffffff', 1.4, .9, 1.4, 80); }
    for (let i = 0; i < 26; i++) { const lane = i % 2, z = -1.2 - Math.floor(i / 2) * 4.2; const c = [clM, arM, yel, turq, org, lila][i % 6]; const tq = truck(D, c, i % 2 ? arM : clM, .62, i % 3 ? cre : white); tq.position.set(lane ? .85 : -.85, 0, z); tq.userData.k = i; qD.push(tq); }
    const isl = grp(9, 0, -4.5, D); { const ig = sph(1, moss, 0, -.3, 0, isl, 24); ig.scale.set(3.6, .9, 2.6); const s2 = sph(1, steppe, 0, -.25, 0, isl, 24); s2.scale.set(3.8, .7, 2.8); for (let i = 0; i < 4; i++) { const m = mesh(new T.ConeGeometry(.6, 1.2, 5), rock2, -1.5 + i * 1.0, .7, -1 - (i % 2) * .5, isl); mesh(new T.ConeGeometry(.25, .4, 5), white, -1.5 + i * 1.0, 1.15, -1 - (i % 2) * .5, isl); }
      pD = peng(isl, arM, .9); pD.position.set(.6, .45, .7); chainD = grp(0, .7, 0, isl); for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; const l = mesh(new T.TorusGeometry(.16, .05, 6, 10), grey, Math.cos(a) * 3.2, 0, Math.sin(a) * 2.3, chainD); l.rotation.y = -a + (i % 2) * Math.PI / 2; }
      lockD = grp(-1.6, 1.3, 1.5, isl); box(1.0, .8, .35, yel, 0, 0, 0, lockD); const sh = mesh(new T.TorusGeometry(.32, .09, 8, 16, Math.PI), grey, 0, .4, 0, lockD); cyl(.08, .08, .2, ink, 0, -.05, .18, lockD, 8).rotation.x = Math.PI / 2; }
    plane(3.0, 1.0, word(600, 200, 'TIERRA DEL FUEGO', null, '#1d2b4f', 100), 9, 2.6, -2.2, D, { transparent: true });
    anchor('barr', barrD, 0, 2.6, 0); anchor('isl', isl, 0, 2.6, 0); anchor('q', D, 0, 2, -14); }

  // ================= E. RUTA NUEVA por fiordos (x=2000): tiras de tierra y canales
  const E = grp(2000, 0, 0, scene); let segs = [], fers = [], trE, kmE; {
    const wt = mesh(new T.PlaneGeometry(200, 200), lam(0x2f8fb0), 0, -.05, -20, E); wt.rotation.x = -Math.PI / 2; for (let i = 0; i < 50; i++) { const q = box(1, .02, .06, basic({ color: 0xbfeaf5 }), -12 + (i * 5) % 24, 0, 4 - (i * 3) % 30, E); q.castShadow = false; }
    for (let k = 0; k < 6; k++) { const z = 3 - k * 3.4, sx = k % 2 ? .8 : -.8; const ld = box(9, .7, 2.2, moss, sx, .1, z, E);  for (let j = 0; j < 3; j++) { const mx = (k % 2 ? 1 : -1) * (2.6 + j * 1.3); mesh(new T.ConeGeometry(.7 + j * .15, 1.8 + j * .4, 5), rock2, mx, 1.2, z - .3, E); mesh(new T.ConeGeometry(.32, .6, 5), white, mx, 1.95 + j * .2, z - .3, E); }
      const sg = box(1.6, .06, 2.0, grey2, 0, .5, z, E); sg.userData.k = k; segs.push(sg); for (let d = 0; d < 2; d++) box(.12, .02, .5, yel, 0, .54, z - .5 + d, sg.parent);
      if (k < 5) { const f = grp(0, 0, z - 1.7, E); box(1.4, .2, .8, org, 0, .05, 0, f); box(1.42, .05, .82, white, 0, .17, 0, f); f.userData.k = k; fers.push(f); } }
    for (let i = 0; i < 6; i++) { const c = box(1.8, 2.2 + i % 3, 1.6, i % 2 ? ice : ice2, -9 + (i % 3) * 1.5, 1, -6 - i * 2.4, E); }
    trE = truck(E, clM, clM, .45); kmE = sign(E, -2.3, 1.2, ['CHILE', 'POR CHILE'], '#e8504a', '#ffffff', 1.7, 1.0, 1.6, 80);
    anchor('trE', trE, 0, 2, 0); anchor('kmE', kmE, 0, 3.0, 0); anchor('rutaE', E, 0, 1, -6); }

  // ================= F. TÚNEL en corte bajo el estrecho (x=2500)
  const F = grp(2500, 0, 0, scene); let tun, tbm, cutter, trF, brF, lightsF = []; {
    const wtr = mesh(new T.BoxGeometry(10, 2.2, 1.6), lam(0x3aa6c8, { transparent: true, opacity: .75 }), 0, 1.1, -.8, F); const surf = mesh(new T.PlaneGeometry(10, 1.6), lam(0x8fd8ea), 0, 2.21, -.8, F); surf.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 4; i++) box(10, .8, 1.6, [toon(0x9c7b5c), toon(0x7a5e45), toon(0xb08d68), toon(0x6a5040)][i], 0, -.4 - i * .8, -.8, F);
    box(80, 14, 1.6, rock2, 0, -10.2, -.8, F); for (const q of [-1, 1]) { box(30, 6.4, 1.6, steppe, q * 20, -1.0, -.8, F); box(30, .15, 1.62, moss, q * 20, 2.2, -.8, F); }
    for (let i = 0; i < 8; i++) sph(.12, toon(0xfff4e2), -4.5 + i * 1.3, -.5 - (i % 3) * .7 - (i % 2) * 1.6, .02, F, 6);
    tun = grp(-5, -1.65, 0, F); { const tb = mesh(new T.CylinderGeometry(.62, .62, 10, 24, 1, true, Math.PI / 2, Math.PI), toon(0x8a93a3, { side: T.DoubleSide }), 5, 0, 0, tun); tb.rotation.z = Math.PI / 2; const tin = mesh(new T.CylinderGeometry(.56, .56, 10.05, 24, 1, true, Math.PI / 2, Math.PI), toon(0x3b3f4d, { side: T.DoubleSide }), 5, 0, 0, tun); tin.rotation.z = Math.PI / 2; box(10, 1.2, .06, toon(0x9aa3b3), 5, 0, -.55, tun); box(10, .08, .1, yel, 5, .45, -.5, tun); const fl = box(10, .06, 1.0, grey2, 5, -.45, 0, tun); fl.castShadow = false; for (let i = 0; i < 12; i++) box(.4, .02, .06, yel, .5 + i * .8, -.41, 0, tun); for (let i = 0; i < 9; i++) { const l = sph(.07, glow(0xffd23f), .6 + i * 1.1, .42, .3, tun, 8); lightsF.push(l); } }
    tbm = grp(-5, -1.65, 0, F); { const b = cyl(.66, .66, 1.4, yel, 0, 0, 0, tbm, 24); b.rotation.z = Math.PI / 2; cutter = grp(.75, 0, 0, tbm); const d = cyl(.7, .7, .12, org, 0, 0, 0, cutter, 24); d.rotation.z = Math.PI / 2; for (let i = 0; i < 6; i++) { const r = box(.08, 1.3, .1, ink, .08, 0, 0, cutter); r.rotation.x = i * Math.PI / 6; } }
    const ramp = (q) => { const g = box(2.2, .25, 1.4, grey2, q * 5.6, -.6, 0, F); g.rotation.z = q * -.5; }; ramp(-1); ramp(1);
    trF = truck(F, arM, arM, .36); trF.rotation.y = Math.PI / 2;
    brF = grp(-3, 2.25, -.8, F); box(1.6, .2, .9, org, 0, 0, 0, brF); box(1.62, .05, .92, white, 0, .12, 0, brF);
    plane(2.6, .8, word(650, 200, 'CONTINENTE', null, '#1d2b4f', 110), -7, 3.0, .05, F, { transparent: true }); plane(3.0, .8, word(750, 200, 'TIERRA DEL FUEGO', null, '#1d2b4f', 100), 7, 3.0, .05, F, { transparent: true });
    anchor('tun', F, 0, -1.65, 1.5); anchor('trF', trF, 0, 1.4, 0); anchor('tbm', tbm, 0, .9, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const along = (tr, cv, u, wh = true) => { const uu = Math.min(.999, Math.max(.0005, u)); const p0 = cv.getPointAt(uu), p1 = cv.getPointAt(Math.min(1, uu + .004)); tr.position.copy(p0); tr.lookAt(p1.x, p0.y, p1.z); };
  const draw = (tube, u) => { tube.geometry.setDrawRange(0, Math.floor(160 * cl(u)) * 36); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0, y0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500 + (id === 3 && x0 > 1503 ? 6 : 0); sun.position.set(sx + 9, 26, 16); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    if (A.visible) { const end = t > P.end - .2; const uC = end ? 1 : ease(pr(t, P.c0, P.c1)), uA = end ? 1 : ease(pr(t, P.a0, P.a1)); along(trC, cvC, uC); along(trA, cvA, uA); draw(routeC, uC); draw(routeA, uA); trA.visible = end || t > P.a0 - .5; routeA.visible = trA.visible;
      trC.position.y += .02 * hop(t, 12); trA.position.y += .02 * hop(t, 12); tAnim(trC, t, uC > 0 && uC < 1, end ? { up: .8, flap: 1, wow: 1 } : { wow: t < .8 ? 1 : .3, flap: t < .8 ? 1 : 0 }); tAnim(trA, t, uA > 0 && uA < 1, end ? { up: .8, flap: 1, wow: 1 } : { wow: .3 });
      for (const g of gatesA) { const n = g.userData.n, thr = { c0: .07, c1: .72, a0: .2, a1: .7 }[n], uu = n[0] === 'c' ? uC : uA, open = pr(uu, thr - .06, thr); g.userData.arm.rotation.z = open * 1.3 * (uu < thr + .12 || end ? 1 : 1); g.visible = n[0] === 'c' || trA.visible; }
      const fu = uA; bargeA.visible = !end && fu > .3 && fu < .5; if (bargeA.visible) { bargeA.position.copy(trA.position); bargeA.position.y = .05; bargeA.rotation.y = trA.rotation.y; trA.position.y = .3; }
      A.userData.ws.forEach((q) => { q.position.x = -16 + ((q.userData.k * 7 + t * .4) % 33); });
      pins.forEach((g, i) => { g.position.y = .4 + .05 * Math.sin(t * 3 + i); g.visible = i !== 0 || uC > .15; }); }
    if (B.visible) { const u = pr(t, P.b0, P.b1), br = t > P.b1 - .15 && t < P.b1 + .6 ? Math.exp(-(t - P.b1) * 5) * Math.max(0, Math.sin((t - P.b1 + .15) * 12)) : 0; trB.position.set(0, 0, mix(9, -1.0, eout(u))); trB.rotation.y = Math.PI; tAnim(trB, t, u < 1, { brake: br * 1.5, wow: t > P.b1 ? 1 : 0, up: t > P.det ? .5 : 0, look: t > P.det ? -.6 : 0 }); trB.rotation.y = Math.PI; pop(exB, t - P.b1 + .05, 1); exB.visible = exB.visible && t < P.det; exB.position.y = 2.6 + .1 * hop(t, 8);
      crackB.children.forEach((s) => { const v = t - P.gl - s.userData.k * .07; s.position.y = v > 0 ? 4 - Math.min(4.4, 9 * v * v) : 4; s.rotation.x = v > 0 ? v * 3 : 0; s.visible = v > 0 && v < .9; });
      pop(detB, t - P.det, 1); detB.rotation.y = .2 * Math.sin(t * 2); const cu = t - (P.det + .25); clk.visible = cu > 0; clk.position.y = cu > 0 ? mix(-6, 0, eout(cu / .4)) + .2 * land(cu - .4) : -6; const hs = ease(pr(t, P.h0, P.h1)) * 20; hM.rotation.z = -hs * Math.PI * 2; hH.rotation.z = -hs * Math.PI / 6; }
    if (C.visible) { const u = ease(pr(t, P.f0, P.f1)); brC.position.set(mix(-2.4, 2.4, u), .05 * Math.sin(t * 2.2), 0); brC.rotation.z = .03 * Math.sin(t * 1.7); brC.rotation.x = .025 * Math.sin(t * 2.3); tAnim(trCc, t, false, { wow: t > P.est ? .8 : .2, look: .5 }); carC.position.y = .38 + .02 * Math.sin(t * 9);
      wkC.forEach((q) => { const k = q.userData.k; q.position.x = -14 + ((k * 7 + t * .7) % 28); }); gullC.position.set(mix(-6, 6, (t * .12) % 1), 3 + .3 * Math.sin(t * 2), -1.5); gullC.children.forEach((w) => { if (w.userData.q) w.rotation.x = w.userData.q * .5 * Math.sin(t * 9); }); }
    if (D.visible) { const bk = t - P.bk; barrD.position.y = bk > 0 ? mix(5, 0, cl(bk / .25) ** 2) + .25 * land(bk - .25) : 5; barrD.visible = bk > 0;
      qD.forEach((g) => { const k = g.userData.k, a = P.q0 + (P.q1 - P.q0) * (k / 26), v = t - a; g.visible = t < P.q0 ? k < 4 : v > 0 || k < 4; g.position.y = k < 4 ? 0 : (v > 0 ? mix(3, 0, cl(v / .2) ** 2) + .15 * land(v - .2) : 0); tAnim(g, t + k, false, { wow: t > P.bk ? .6 : 0 }); });
      const lv = t - P.isl; lockD.visible = lv > 0; lockD.scale.setScalar(Math.max(.01, damp(lv, 11, 5)) * 1.2); chainD.visible = lv > -.25; chainD.scale.set(1, cl((lv + .25) / .25), 1); chainD.rotation.y = t * .2; pAnim(pD, t, { tilt: .3 * Math.sin(t * 2), wow: lv > 0 ? 1 : .3, up: lv > 0 ? .4 : 0 }); }
    if (E.visible) { const g0 = P.r0, g1 = P.r1; segs.forEach((s) => { const k = s.userData.k, a = g0 + (g1 - g0) * k / 6, v = t - a; s.visible = v > 0; s.position.y = .5 + (v > 0 ? mix(3, 0, cl(v / .2) ** 2) + .1 * land(v - .2) : 0); }); fers.forEach((f) => { const k = f.userData.k, a = g0 + (g1 - g0) * (k + .5) / 6, v = t - a; pop(f, v, 1); f.position.y = .05 * Math.sin(t * 2 + k); });
      const ut = pr(t, P.rt - 1.6, P.end); trE.position.set(0, .5 + .03 * hop(t, 12), mix(4.5, -14, ut)); trE.rotation.y = Math.PI; tAnim(trE, t, true, { wow: .5 }); trE.rotation.y = Math.PI; }
    if (F.visible) { const u = ease(pr(t, P.tb0, P.tb1)); tbm.position.x = mix(-5, 5, u); tbm.visible = t < P.tb1 + .5; cutter.rotation.x = t * 9; tun.scale.x = Math.max(.001, u); tun.visible = u > .001; lightsF.forEach((l, i) => { l.visible = (i + .5) / 9 < u; });
      const v = pr(t, P.ar, P.ar1); trF.visible = t > P.ar - .2; trF.position.set(mix(-7.5, 7.5, v), v < .15 ? mix(2.2, -2.05, v / .15) : v > .85 ? mix(-2.05, 2.2, (v - .85) / .15) : -2.05, .1); trF.rotation.y = Math.PI / 2; trF.rotation.z = v < .15 ? -.45 : v > .85 ? .45 : 0; tAnim(trF, t, true, { wow: .6, flap: .5 }); trF.rotation.y = Math.PI / 2;
      brF.position.set(mix(-3, 3, (t * .08) % 1), 2.25 + .04 * Math.sin(t * 2), -.8); }
  } };
}
