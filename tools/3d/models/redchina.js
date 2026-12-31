// Red espacial china en Latinoamérica (informe del Pentágono 29/12/2026): seis decorados (x = 0/500/.../2500). Esquemas, no a escala, salvo el mapa (Natural Earth).
//  GANCHO antena de noche + satélites + águila (0) · 99 COHETES (500) · MAPA de Sudamérica con 5 países (1000) · NEUQUÉN 35 m vs. 12 pisos + 50 años (1500) · ESPACIO: satélite de EE.UU. seguido / Luna (2000) · CHILE: observatorio Ventarrones CANCELADO (2500)
// Reusables: dish(), piche(), eagle() con binoculares, sat(), rocket().
import { GEO } from './_sudamerica.js';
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
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.6, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  // cielo: estepa al anochecer (índigo → violeta → durazno), espacio, maqueta clara
  const RED = 0xe63b2e, GRN = 0x4dffa0, white = toon(0xffffff), cre = toon(0xfff1de), redM = toon(RED), red2 = toon(0xa82a22), gold = toon(0xf5c542), ink = toon(0x1b1530), grey = toon(0xb9bfd0), grey2 = toon(0x5d5f78), conc = toon(0xd9d3c7), steppe = toon(0xc9b27a), steppe2 = toon(0xa8925e), coir = toon(0xe0c46a), rock = toon(0x9a7d66), rock2 = toon(0x6e5848), sky1 = toon(0x7fc8f0), lila = toon(0x7a5bc4), arg = toon(0x74b9ea), usB = toon(0x2c4a9a), shell = toon(0xc98f5a), shell2 = toon(0x9c6a3e), pink = toon(0xf2a7a0), tire = toon(0x2a2433);
  const glow = (c, o = {}) => basic({ color: c, ...o });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1) => { const g = grp(x, y, z, par); cyl(.05, .05, 2.6, white, 0, 1.3, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, 2.1, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLA = ctex(270, 180, (x) => { x.fillStyle = '#74b9ea'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f2b134'; x.beginPath(); x.arc(135, 90, 20, 0, 7); x.fill(); });
  const FLU = ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#d23a3a'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 115, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.arc(14 + i * 22, 14 + j * 23, 4.5, 0, 7); x.fill(); } });
  const FLCN = ctex(270, 180, (x) => { x.fillStyle = '#e63b2e'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd84a'; const st = (cx, cy, r, a0 = 0) => { x.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * .4 : r, a = -Math.PI / 2 + a0 + i * Math.PI / 5; x.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } x.fill(); }; st(48, 50, 28); st(98, 22, 9, .5); st(116, 42, 9, .2); st(116, 70, 9, -.2); st(98, 88, 9, -.5); });
  const stars = (par, n, R, y0 = 10) => { const g = new T.BufferGeometry(), a = []; for (let i = 0; i < n; i++) { const th = (i * 2.399) % 6.283, ph = .12 + ((i * .618) % 1) * 1.2; a.push(R * Math.cos(th) * Math.cos(ph), y0 + R * Math.sin(ph), R * Math.sin(th) * Math.cos(ph)); } g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); const s = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: .55, sizeAttenuation: true })); par.add(s); return s; };
  const ground = (par, c = 0xc9b27a, n = 60) => { const fl = mesh(new T.PlaneGeometry(400, 400), lam(c), 0, 0, -40, par); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < n; i++) { const x = -28 + (i * 37) % 56, z = 10 - (i * 53) % 60; const b = sph(.35 + (i % 4) * .12, i % 3 ? coir : steppe2, x, .05, z, par, 7); b.scale.y = .55; } for (let i = 0; i < 7; i++) { const w = 18 + (i % 3) * 8; const m = box(w, 4 + (i % 3) * 2, 8, i % 2 ? rock : rock2, -60 + i * 20, 1.5, -70 - (i % 2) * 8, par); const tp = box(w + .4, .5, 8.4, steppe2, -60 + i * 20, 3.6 + (i % 3) * 2, -70 - (i % 2) * 8, par); } };

  // ---- ANTENA de espacio profundo (35 m): pedestal, base giratoria, horquilla, plato (lathe), costillas, cuadrípode y subreflector. Mira a +z cuando el = 0.
  function dish(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = { parts: [] };
    const ped = grp(0, 0, 0, g); cyl(2.0, 2.4, .5, conc, 0, .25, 0, ped, 28); cyl(1.6, 1.8, 3.4, conc, 0, 2.0, 0, ped, 28); for (let i = 0; i < 4; i++) { const d = box(.5, .9, .08, toon(0x8a8fa8), Math.sin(i * 1.57) * 1.62, 1.2, Math.cos(i * 1.57) * 1.62, ped); d.rotation.y = i * 1.57; } u.parts.push(ped);
    const az = grp(0, 3.7, 0, g); u.az = az; cyl(1.9, 1.9, .3, grey, 0, .15, 0, az, 28); box(3.0, 1.4, 2.4, white, 0, 1.0, -.3, az); box(3.02, .22, 2.42, redM, 0, 1.45, -.3, az); for (const q of [-1, 1]) { const arm = box(.4, 2.6, 1.2, white, q * 1.7, 2.6, 0, az); } u.parts.push(az);
    const el = grp(0, 3.8, 0, az); u.el = el; const ax = cyl(.28, .28, 3.8, grey2, 0, 0, 0, el, 14); ax.rotation.z = Math.PI / 2;
    const dg = grp(0, 0, .6, el); u.dishG = dg;
    const R = 5.0, F = 2.2, pts = []; for (let i = 0; i <= 24; i++) { const r = R * i / 24; pts.push(new T.Vector2(Math.max(.01, r), r * r / (4 * F))); }
    const pg = new T.LatheGeometry(pts, 64); pg.rotateX(Math.PI / 2); // eje del plato hacia +z
    const panTex = ctex(512, 512, (x) => { x.fillStyle = '#f6f6fb'; x.fillRect(0, 0, 512, 512); x.strokeStyle = 'rgba(80,90,130,.35)'; x.lineWidth = 3; for (let i = 0; i < 16; i++) { x.beginPath(); x.moveTo(0, i * 32); x.lineTo(512, i * 32); x.stroke(); } for (let i = 0; i < 32; i++) { x.beginPath(); x.moveTo(i * 16, 0); x.lineTo(i * 16, 512); x.stroke(); } });
    const dm = mesh(pg, toon(0xffffff, { side: T.DoubleSide, map: panTex }), 0, 0, 0, dg); u.parts.push(dm);
    const rim = mesh(new T.TorusGeometry(R, .09, 8, 64), redM, 0, 0, R * R / (4 * F), dg);
    const back = grp(0, 0, 0, dg); for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; const rb = box(.12, R * .95, .25, grey, Math.cos(a) * R * .48, Math.sin(a) * R * .48, .9, back); rb.rotation.z = a - Math.PI / 2; rb.rotation.x = .25 * 0; } cyl(1.3, 1.6, 1.2, grey2, 0, 0, -.1, back, 20).rotation.x = Math.PI / 2; u.parts.push(back);
    const quad = grp(0, 0, 0, dg); const tip = new T.Vector3(0, 0, F + .2); for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + i * Math.PI / 2, b = new T.Vector3(Math.cos(a) * R * .72, Math.sin(a) * R * .72, (R * .72) ** 2 / (4 * F)); const L = b.distanceTo(tip); const leg = cyl(.07, .1, L, white, 0, 0, 0, quad, 8); leg.position.copy(b).add(tip).multiplyScalar(.5); leg.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), tip.clone().sub(b).normalize()); }
    const sub = cyl(.7, .35, .35, white, 0, 0, F + .35, quad, 20); sub.rotation.x = Math.PI / 2; cyl(.2, .2, .5, redM, 0, 0, F + .1, quad, 10).rotation.x = Math.PI / 2; u.parts.push(quad);
    const beacon = sph(.14, glow(0xff4444), 0, 0, F + .62, quad, 8); u.beacon = beacon;
    // anillos de señal que salen por el eje
    u.rings = []; for (let i = 0; i < 5; i++) { const r = mesh(new T.TorusGeometry(1, .07, 6, 40), glow(GRN, { transparent: true, opacity: .8 }), 0, 0, F, dg, false); r.userData.k = i; u.rings.push(r); }
    g.userData = u; return g;
  }
  const dAnim = (g, t, o = {}) => { const u = g.userData; u.az.rotation.y = o.az !== undefined ? o.az : .5 * Math.sin(t * .35); u.el.rotation.x = -(o.el !== undefined ? o.el : .85 + .08 * Math.sin(t * .5)); u.beacon.visible = (t * 2) % 1 < .6;
    const sig = o.sig === undefined ? 1 : o.sig; u.rings.forEach((r) => { const v = ((t * .7 + r.userData.k / 5) % 1); r.visible = sig > 0; r.position.z = 2.4 + v * 16; r.scale.setScalar(1 + v * 3.5); r.material.opacity = (1 - v) * .85 * sig; r.material.color.setHex(o.red ? 0xff5a4a : GRN); }); };
  // ---- piche (armadillo patagónico) con auriculares (mira a +z)
  function piche(par, s = 1, phones = 0x4dffa0) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const body = grp(0, 0, 0, g); u.body = body;
    const sh = sph(.75, shell, 0, .55, 0, body, 24); sh.scale.set(.85, .75, 1.15); for (let i = 0; i < 6; i++) { const b = mesh(new T.TorusGeometry(.66, .05, 6, 24, Math.PI), shell2, 0, .55, -.55 + i * .22, body); b.scale.set(.95, .85, 1); }
    const pl = sph(.6, pink, 0, .42, 0, body, 18); pl.scale.set(.8, .5, 1.05);
    const h = grp(0, .7, .85, body); u.h = h; const hd = mesh(new T.ConeGeometry(.32, .75, 16), shell, 0, 0, .25, h); hd.rotation.x = Math.PI / 2; sph(.3, shell, 0, .02, -.05, h, 14); sph(.08, ink, 0, -.02, .64, h, 8);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .14, .12, h); sph(.09, white, 0, 0, 0, e, 10); sph(.05, ink, 0, 0, .05, e, 8); u.eyes.push(e); }
    u.ears = [-1, 1].map((q) => { const e = grp(q * .2, .26, -.12, h); const ear = mesh(new T.ConeGeometry(.12, .34, 8), pink, 0, .15, 0, e); return e; });
    const ph = grp(0, .05, -.1, h); u.ph = ph; const band = mesh(new T.TorusGeometry(.36, .055, 8, 24, Math.PI), ink, 0, .05, 0, ph); band.rotation.y = Math.PI / 2; for (const q of [-1, 1]) { const c = cyl(.15, .15, .14, toon(phones), q * .34, 0, 0, ph, 16); c.rotation.z = Math.PI / 2; const gl = cyl(.08, .08, .16, glow(0xffffff), q * .35, 0, 0, ph, 10); gl.rotation.z = Math.PI / 2; }
    const ant = grp(.34, .1, 0, ph); cyl(.02, .02, .45, ink, 0, .22, 0, ant, 6); u.ant = sph(.06, glow(0xff4444), 0, .47, 0, ant, 8);
    const tl = mesh(new T.ConeGeometry(.12, .8, 10), shell2, 0, .35, -.95, body); tl.rotation.x = -2.0;
    u.legs = []; for (const [x, z] of [[-.35, .45], [.35, .45], [-.35, -.45], [.35, -.45]]) { const l = cyl(.08, .1, .3, shell2, x, .12, z, g, 8); u.legs.push(l); }
    g.userData = u; return g;
  }
  const pAnim = (g, t, o = {}) => { const u = g.userData; const run = o.run || 0; u.body.position.y = run ? .08 * hop(t, 14) : .02 * Math.sin(t * 3); u.legs.forEach((l, i) => { l.rotation.x = run * .6 * Math.sin(t * 16 + i * 1.6); }); u.h.rotation.x = (o.up || 0) * -.5 + .05 * Math.sin(t * 2); u.h.rotation.y = (o.look || 0) + .15 * Math.sin(t * 1.3); const e = 1 + .6 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.ears.forEach((x, i) => { x.rotation.z = (i ? -1 : 1) * (.25 + .25 * Math.sin(t * 9 + i) * (o.listen || 0)); }); u.ant.visible = (t * 3) % 1 < .55; u.ph.visible = o.phones !== false; };
  const yel = toon(0xffcc00), red = toon(0xd9312b), sand = toon(0xe7b77a), sand2 = toon(0xc98f55), lilac = toon(0x9a8cc0);
  // águila de EE.UU. con binoculares (mira a +x)
  function eagle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22);
    const b = sph(.8, bd, 0, 1.3, 0, g, 16); b.scale.set(.9, 1.15, .8); const hd = grp(.15, 2.35, 0, g); sph(.48, white, 0, 0, 0, hd, 16); const bk = mesh(new T.ConeGeometry(.16, .5, 10), yel, .5, -.06, 0, hd); bk.rotation.z = -Math.PI / 2;
    const bin = grp(.45, .14, 0, hd); for (const q of [-1, 1]) { const c = cyl(.12, .14, .42, ink, .12, 0, q * .16, bin, 12); c.rotation.z = Math.PI / 2; sph(.09, glow(0x9fe8ff), .34, 0, q * .16, bin, 8); }
    const ws = []; for (const q of [-1, 1]) { const w = grp(0, 1.7, q * .6, g); box(.5, .12, 1.6, bd, 0, 0, q * .75, w); box(.5, .12, .4, white, 0, 0, q * 1.55, w); ws.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, yel, 0, .25, q * .25, g, 6); g.userData = { hd, ws }; return g; }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.hd.rotation.z = .08 * Math.sin(t * 2.2) + (o.up || 0); u.hd.rotation.y = (o.look || 0) + .12 * Math.sin(t * 1.4); u.ws.forEach((w, i) => { w.rotation.x = (i ? 1 : -1) * ((o.flap || 0) * .6 * Math.sin(t * 18) + .1); }); g.position.y = (g.userData.y0 ?? g.position.y); };
  // satélite chico (panel con textura opcional)
  function sat(par, s = 1, bodyC = 0xf2f4f5, tex = null) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(1, .8, 1.2, toon(bodyC), 0, 0, 0, g); box(1.02, .2, 1.22, gold, 0, .1, 0, g);
    for (const q of [-1, 1]) { box(2.6, .05, 1, toon(0x3558c8), q * 2, 0, 0, g); for (let i = 0; i < 3; i++) box(.04, .07, 1, toon(0xbfd0ff), q * (1.1 + i * .85), 0, 0, g); }
    const d = mesh(new T.SphereGeometry(.4, 14, 8, 0, 6.28, 0, 1.1), white, 0, -.55, 0, g); d.rotation.x = Math.PI; if (tex) plane(.9, .6, tex, 0, 0, .62, g); return g; }
  // cohete chico
  function rocket(par, s = 1, flagT = null) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.42, .42, 3.4, white, 0, 1.9, 0, g, 14); mesh(new T.ConeGeometry(.42, 1.1, 14), redM, 0, 4.15, 0, g); box(.86, .25, .86, redM, 0, 2.9, 0, g).scale.set(.98, 1, .98);
    for (let i = 0; i < 4; i++) { const f = box(.06, .9, .55, redM, Math.cos(i * 1.57) * .5, .55, Math.sin(i * 1.57) * .5, g); f.rotation.y = -i * 1.57; } if (flagT) { const p = plane(.5, .34, flagT, 0, 2.0, .43, g); }
    const fl = mesh(new T.ConeGeometry(.38, 1.6, 12), glow(0xffb347, { transparent: true, opacity: .95 }), 0, -.6, 0, g, false); fl.rotation.x = Math.PI; g.userData.fl = fl; return g; }
  const mountain = (par, x, z, r, h, m) => { const c = mesh(new T.ConeGeometry(r, h, 7), m, x, h / 2 - .1, z, par); c.rotation.y = x * .3; return c; };
  const FLCL = ctex(270, 180, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 270, 90); x.fillStyle = '#d52b1e'; x.fillRect(0, 90, 270, 90); x.fillStyle = '#0039a6'; x.fillRect(0, 0, 90, 90); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? 11 : 28, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(45 + rr * Math.cos(a), 45 + rr * Math.sin(a)); } x.fill(); });
  const QM = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 240px ${FF}`; x.lineWidth = 24; x.lineJoin = 'round'; x.strokeStyle = '#1b1530'; x.strokeText('?', 128, 225); x.fillStyle = '#ffd84a'; x.fillText('?', 128, 225); });
  const SK = [skT('#0b1030', '#2a1f5e', '#c2486a'), skT('#3a1c2a', '#a84a3a', '#ffb36a'), skT('#0d1a3a', '#173a6a', '#2f6a8a'), skT('#1b1440', '#4a2f7a', '#ff9e6e'), skT('#02030c', '#070a1e', '#121a3a'), skT('#2a3f8a', '#e07a4a', '#ffd9a0')];
  scene.add(new T.HemisphereLight(0xf3ecff, 0x8a7a6a, 1.35)); const sun = new T.DirectionalLight(0xffe6cf, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);

  // ================= A. GANCHO (x=0): antena china de noche, satélites que pasan y el águila que espía
  const A = grp(0, 0, 0, scene); let dA, eA, satsA = [], flA; {
    ground(A, 0xb59a6a, 50); stars(A, 420, 120, 0); sph(2.0, glow(0xfff4d6), 22, 30, -90, A, 20);
    dA = dish(A, .62); dA.position.set(-.6, 0, -1);
    flA = flagOn(A, -3.4, 0, 1.4, FLCN, 1.0);
    for (let i = 0; i < 7; i++) { const s = sat(A, .34, i % 2 ? 0xffe2a0 : 0xf2f4f5); s.userData.k = i; satsA.push(s); }
    { const rk = sph(1.0, rock, 2.1, -.4, 4.6, A, 10); rk.scale.set(1.3, 1.0, 1); } eA = eagle(A, .62); eA.position.set(2.1, .55, 4.6); eA.rotation.y = 2.4; eA.userData.y0 = .55;
    anchor('dishA', dA, 0, 9.5, 0); anchor('eA', eA, 0, 3.2, 0); anchor('flA', flA, .8, 2.6, 0); }

  // ================= B. 99 LANZAMIENTOS (x=500): campo de 11 × 9 cohetes que despegan en ola
  const B = grp(500, 0, 0, scene); let rocketsB = [], bigB; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0xc98a5a), 0, 0, -40, B); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 6; i++) mountain(B, -50 + i * 20, -60 - (i % 2) * 10, 10, 10 + (i % 3) * 5, i % 2 ? rock : rock2);
    const NX = 11, NZ = 9; for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const x = (i - (NX - 1) / 2) * 1.25, z = -(j) * 1.6 + 2; const pad = cyl(.45, .5, .15, conc, x, .07, z, B, 10); const r = rocket(B, .32); r.position.set(x, .15, z); r.userData = { ...r.userData, k: j * NX + i, d: Math.hypot(i - 5, j * .8) }; rocketsB.push(r); }
    bigB = rocket(B, 1.0, FLCN); bigB.position.set(0, 0, 5.6); cyl(1.1, 1.2, .3, conc, 0, .15, 5.6, B, 18);
    anchor('bigB', bigB, 0, 5.2, 0); }

  // ================= C. MAPA de Sudamérica (x=1000): X = (lon+60)*.34, Z = -(lat+20)*.34 ; 5 países que suben
  const C = grp(1000, 0, 0, scene); let ctryC = {}, dishesC = [], pinsC = []; {
    const sea = mesh(new T.PlaneGeometry(300, 300), lam(0x1d3a6a), 0, -.3, 0, C); sea.rotation.x = -Math.PI / 2;
    const MX = (lo) => (lo + 60) * .34, MZ = (la) => -(la + 20) * .34;
    const slab = (r, h, mt, ms, par) => { const s = new T.Shape(); const st = Math.max(1, Math.floor(r.length / 260)); r.filter((_, i) => i % st === 0).forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); const g = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, 0, 0, par); };
    const TG = { Argentina: [-70.15, -38.19], Chile: [-70.0, -24.5], Bolivia: [-65.0, -17.0], Brazil: [-50.0, -12.0], Venezuela: [-66.0, 7.0] };
    for (const n of ['Colombia', 'Peru', 'Brazil', 'Ecuador', 'Venezuela', 'Bolivia', 'Chile', 'Argentina', 'Paraguay', 'Uruguay', 'Guyana', 'Suriname', 'France']) { const hot = n in TG; const g = grp(0, -.3, 0, C); for (const r of GEO[n] || []) if (r.length > 20) slab(r, .35, lam(hot ? 0xb7a8d6 : 0x9d93b8), lam(hot ? 0x6c5a98 : 0x5f577a), g); if (hot) { ctryC[n] = g; g.userData.mats = []; g.traverse((o) => { if (o.material) g.userData.mats.push(...[].concat(o.material)); }); } }
    for (const [n, [lo, la]] of Object.entries(TG)) { const d = dish(C, .14); d.position.set(MX(lo), .1, MZ(la)); d.userData.n = n; dishesC.push(d); anchor('c_' + n, C, MX(lo), 1.8, MZ(la)); }
    anchor('mapC', C, MX(-60), 0, MZ(-15)); }

  // ================= D. NEUQUÉN (x=1500): antena de 35 m al lado de un edificio de 12 pisos, piche con auriculares
  const D = grp(1500, 0, 0, scene); let dD, bldD, pD, calD; {
    ground(D); stars(D, 300, 120, 0);
    dD = dish(D, 1); dD.position.set(-1.2, 0, -2);
    bldD = grp(6.6, 0, -2.5, D); { const tex = ctex(256, 512, (x) => { x.fillStyle = '#efe3cf'; x.fillRect(0, 0, 256, 512); for (let j = 0; j < 12; j++) for (let i = 0; i < 4; i++) { x.fillStyle = (i * 3 + j) % 5 ? '#ffd27a' : '#3b2f5c'; x.fillRect(22 + i * 58, 12 + j * 41.5, 38, 26); } }); mesh(new T.BoxGeometry(3.4, 12.5, 3), [toon(0xefe3cf), toon(0xefe3cf), toon(0xd96a4a), toon(0xefe3cf), toon(0xffffff, { map: tex }), toon(0xffffff, { map: tex })], 0, 6.25, 0, bldD); }
    pD = piche(D, 1.1); pD.position.set(1.6, 0, 6.0); pD.rotation.y = -.2;
    calD = grp(-2.4, 0, 4.4, D); { box(2.2, 2.4, .2, white, 0, 1.7, 0, calD); box(2.2, .5, .22, redM, 0, 2.75, 0, calD); for (const q of [-.6, .6]) cyl(.07, .07, .4, grey2, q, 3.05, 0, calD, 6); plane(2.0, 1.6, word(400, 320, ['50', 'AÑOS'], null, '#1b1530', 120), 0, 1.45, .12, calD, { transparent: true }); cyl(.06, .06, .5, grey2, 0, .3, 0, calD, 6); }
    flagOn(D, 3.4, 0, 2.2, FLA, 1.0); flagOn(D, -5.6, 0, 1.5, FLCN, 1.0);
    anchor('dishD', dD, 0, 13, 0); anchor('bldD', bldD, 0, 13, 0); anchor('calD', calD, 0, 3.4, 0); }

  // ================= E. ESPACIO (x=2000): Tierra, satélite militar de EE.UU. seguido por un haz rojo; Luna con sonda (ciencia)
  const E = grp(2000, 0, 0, scene); let earthE, satE, beamE = [], moonE, beamM = [], qE; {
    stars(E, 700, 90, -20);
    const et = ctex(1024, 512, (x) => { x.fillStyle = '#2f6fd0'; x.fillRect(0, 0, 1024, 512); x.fillStyle = '#4fbf6a'; for (let i = 0; i < 70; i++) { x.beginPath(); x.ellipse((i * 131) % 1024, 60 + (i * 71) % 400, 30 + (i * 7) % 60, 16 + (i * 5) % 40, i, 0, 7); x.fill(); } x.fillStyle = 'rgba(255,255,255,.75)'; for (let i = 0; i < 50; i++) { x.beginPath(); x.ellipse((i * 97) % 1024, (i * 53) % 512, 44, 8, 0, 0, 7); x.fill(); } });
    earthE = mesh(new T.SphereGeometry(8, 64, 48), toon(0xffffff, { map: et }), 0, -7.5, -1, E);
    const atm = mesh(new T.SphereGeometry(8.35, 48, 32), glow(0x7fc8ff, { transparent: true, opacity: .18, side: T.BackSide }), 0, -7.5, -1, E, false);
    const mini = dish(E, .1); mini.position.set(0, .45, -.6); E.userData.mini = mini;
    satE = sat(E, .85, 0x5d6478, FLU); anchor('satE', satE, 0, 1.2, 0);
    for (let i = 0; i < 22; i++) { const b = sph(.12, glow(0xff5a4a), 0, 0, 0, E, 6); b.userData.k = i; beamE.push(b); }
    moonE = grp(-6, 9, -12, E); { const mt = ctex(512, 256, (x) => { x.fillStyle = '#b9b3c8'; x.fillRect(0, 0, 512, 256); for (let i = 0; i < 120; i++) { x.fillStyle = `rgba(${i % 2 ? '80,74,100' : '230,224,240'},.35)`; x.beginPath(); x.arc((i * 397) % 512, (i * 211) % 256, 3 + (i * 13) % 20, 0, 7); x.fill(); } }); mesh(new T.SphereGeometry(2.6, 40, 30), toon(0xffffff, { map: mt }), 0, 0, 0, moonE); }
    for (let i = 0; i < 18; i++) { const b = sph(.12, glow(GRN), 0, 0, 0, E, 6); b.userData.k = i; beamM.push(b); }
    qE = plane(1.6, 1.6, QM, 2.3, 3.6, 1, E, { transparent: true });
    anchor('moonE', moonE, 0, 3, 0); anchor('earthE', E, 0, .6, 0); }

  // ================= F. CHILE (x=2500): observatorio en un cerro del desierto de Atacama, sello CANCELADO, águila
  const F = grp(2500, 0, 0, scene); let domeF, slitF, tubeF, stampF, inkF, eF, bubF; {
    const fl = mesh(new T.PlaneGeometry(300, 300), sand, 0, 0, -40, F); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 7; i++) mountain(F, -60 + i * 20, -60 - (i % 2) * 12, 12, 12 + (i % 3) * 6, i % 2 ? sand2 : rock);
    for (let i = 0; i < 40; i++) { const s = sph(.25 + (i % 3) * .1, i % 2 ? rock : sand2, -18 + (i * 37) % 36, .02, 8 - (i * 53) % 40, F, 6); s.scale.y = .5; }
    const hill = mesh(new T.CylinderGeometry(3.6, 7.5, 3.0, 9), sand2, 0, 1.5, -3, F); const top = cyl(3.7, 3.7, .2, conc, 0, 3.1, -3, F, 24);
    const ob = grp(0, 3.2, -3, F); cyl(1.7, 1.7, 1.6, white, 0, .8, 0, ob, 28); domeF = grp(0, 1.6, 0, ob); mesh(new T.SphereGeometry(1.75, 32, 16, 0, 6.28, 0, Math.PI / 2), white, 0, 0, 0, domeF);
    slitF = box(.7, 1.9, .2, ink, 0, .9, 1.6, domeF); slitF.rotation.x = -.5; tubeF = cyl(.28, .32, 2.2, grey2, 0, .9, .5, domeF, 12); tubeF.rotation.x = .9;
    
    flagOn(F, -3.2, 0, 2.4, FLCL, 1.0); flagOn(F, 2.6, 0, 2.6, FLCN, 1.0);
    stampF = grp(0, 12, 2.2, F); { box(4.4, 1.4, 1.6, toon(0xa9683a), 0, 1.3, 0, stampF); cyl(.35, .35, 1.6, toon(0xa9683a), 0, 2.6, 0, stampF, 12); sph(.8, toon(0x7a4a2a), 0, 3.6, 0, stampF, 14); box(4.6, .5, 1.8, redM, 0, .25, 0, stampF); }
    inkF = plane(5.6, 1.8, word(1000, 320, 'CANCELADO', null, '#e63b2e', 230, '#e63b2e'), 0, 3.6, 2.2, F, { transparent: true });
    eF = eagle(F, .7); eF.position.set(-2.4, 3.2, -1.0); eF.rotation.y = -.5; eF.userData.y0 = 3.2;
    bubF = plane(2.9, 1.45, word(680, 340, ['¡INJERENCIA!'], '#ffffff', '#e63b2e', 120, '#1b1530'), 1.9, 4.7, 2.4, F);
    anchor('domeF', ob, 0, 3.6, 0); anchor('eF', eF, 0, 3.0, 0); anchor('cnF', F, 3.0, 3.0, 2.6); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const tw = (t, a, b) => ease(pr(t, a, b));
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    if (A.visible) { dAnim(dA, t, { red: t > (P.spyA ?? 99) && t < (P.endA ?? 99) ? true : false, az: .6 * Math.sin(t * .5), el: .9 + .1 * Math.sin(t * .7) });
      satsA.forEach((s) => { const k = s.userData.k, q = t * .22 + k * .9; s.position.set(Math.cos(q) * 7.5, 11.5 + 1.4 * Math.sin(q * 1.7 + k), -4 + Math.sin(q) * 4.5); s.rotation.set(.4, q, .2); });
      eAnim(eA, t, { look: .25 * Math.sin(t * .9), up: -.2 }); eA.position.y = .45 + .06 * hop(t, 3); }
    if (B.visible) { rocketsB.forEach((r) => { const a = P.r0 + (P.r1 - P.r0) * r.userData.k / 98, v = t - a; r.position.y = .15 + (v > 0 ? 2.2 * v * v + v : 0); r.userData.fl.visible = v > -.35; r.userData.fl.scale.set(1, (v > 0 ? 1.3 : .5) + .3 * Math.sin(t * 40 + r.userData.k), 1); r.visible = r.position.y < 40; });
      const bv = t - P.big; bigB.position.y = bv > 0 ? 1.2 * bv * bv : 0; bigB.userData.fl.scale.set(1, 1 + .3 * Math.sin(t * 40), 1); bigB.userData.fl.visible = true; }
    if (C.visible) { const L = ['Argentina', 'Chile', 'Bolivia', 'Brazil', 'Venezuela']; L.forEach((n, i) => { const v = t - P['c' + i]; const g = ctryC[n]; g.position.y = -.3 + (v > 0 ? .9 * eout(v / .35) + .15 * land(v - .35) : 0); const hot = v > 0; g.userData.mats.forEach((m, j) => m.color.setHex(hot ? (j % 2 ? 0x9a2a22 : 0xe63b2e) : (j % 2 ? 0x6c5a98 : 0xb7a8d6))); });
      dishesC.forEach((d, i) => { const v = t - P['c' + i] - .15; pop(d, v, .14); d.position.y = .1 + (v > 0 ? .9 : 0); dAnim(d, t + i, {}); }); }
    if (D.visible) { dAnim(dD, t, { az: .4 * Math.sin(t * .4) }); pAnim(pD, t, { up: .4, listen: 1, wow: t > P.m35 ? 1 : .3, look: -.3 });
      const b = t - P.m35; bldD.visible = b > 0; bldD.scale.set(1, Math.max(.01, eout(b / .6)) + .04 * land(b - .6), 1); pop(calD, t - P.n50, 1); calD.rotation.z = .05 * Math.sin(t * 3); }
    if (E.visible) { const q = (t - P.e0) * .35 - .9; satE.position.set(Math.sin(q) * 7.5, 2.2 + Math.cos(q) * 4.5, 1.5); satE.rotation.set(.3, q + 1.2, .2); dAnim(E.userData.mini, t, { red: true, sig: 0 }); earthE.rotation.y = t * .08;
      const on = t > P.trk && t < P.paz; beamE.forEach((b) => { const k = b.userData.k / 21, p0 = new T.Vector3(0, .9, -.6), p1 = satE.position; b.position.lerpVectors(p0, p1, (k + t * .8) % 1); b.visible = on; });
      const mv = t - P.paz; moonE.position.set(mix(-12, -3.6, eout(mv / .6)), mix(12, 7.5, eout(mv / .6)), -6); moonE.visible = mv > 0; beamM.forEach((b) => { const k = b.userData.k / 17; b.position.lerpVectors(new T.Vector3(0, .9, -.6), moonE.position, (k + t * .8) % 1); b.visible = mv > .4; });
      pop(qE, t - P.paz - .6, 1); qE.position.y = 3.6 + .15 * hop(t, 4); }
    if (F.visible) { const sv = t - P.canc; stampF.position.y = sv < 0 ? 12 : sv < .25 ? mix(12, 2.9, (sv / .25) ** 2) : 2.9 + mix(0, 9, eout((sv - .5) / .6)); stampF.visible = sv < 1.1; inkF.visible = sv > .25; inkF.scale.setScalar(sv > .25 ? 1 + .12 * land(sv - .25) : 1);
      domeF.rotation.y = sv > .25 ? 0 : .3 * Math.sin(t * .5); tubeF.visible = sv < .3; slitF.material = sv > .3 ? white : ink;
      eAnim(eF, t, { look: .3 * Math.sin(t), up: -.1, flap: t > P.eeuu && t < P.eeuu + .6 ? 1 : 0 }); eF.position.y = 3.2 + (t > P.eeuu && t < P.eeuu + .6 ? .4 * Math.sin((t - P.eeuu) / .6 * Math.PI) : 0);
      pop(bubF, t - P.inj, 1); }
  } };
}
