// La antena china de Neuquén (Estación de Espacio Lejano CLTC–CONAE, Bajada del Agrio / Quintuco): siete decorados (x = 0/500/.../3000). Esquemas, no a escala, salvo el mapa (Natural Earth 1:10m).
//  ANTENA de 35 m en la estepa de noche + edificio de 12 pisos (0) · MAPA de Argentina con pin en Neuquén (500) · CANCHAS: 280 canchas = 200 ha (1000)
//  LUNA con la cara oculta, sonda que baja y robot (1500) · TORTA de 10 porciones + garita vacía (2000) · ACUERDO que cae delante de la antena (2500) · BALANZA civil / espionaje (3000)
// Reusables: dish(par, s) antena de espacio profundo armable (u.az, u.el, u.parts), piche(par, s) armadillo con auriculares (mira a +z), lander(), booth(), doc().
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
  const SK = [skT('#1b1440', '#4a2f7a', '#ff9e6e'), skT('#20174a', '#3b2a6e', '#6a4f9a'), skT('#1b1440', '#3a2c6c', '#e98a74'), skT('#05040f', '#0d0b24', '#1a1640'), skT('#2a1f55', '#5a3f8f', '#f2b38a'), skT('#1b1440', '#4a2f7a', '#ff9e6e'), skT('#241a4a', '#4b3484', '#ffb58a')];
  scene.add(new T.HemisphereLight(0xf3ecff, 0x8a7a6a, 1.35)); const sun = new T.DirectionalLight(0xffe6cf, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);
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

  // ================= A. ANTENA en la estepa (x=0)
  const A = grp(0, 0, 0, scene); let dA, pA, bldA, rulA, rulT, conA = []; {
    ground(A); stars(A, 420, 120, 0); const moon = sph(2.2, glow(0xfff4d6), -30, 34, -90, A, 20);
    dA = dish(A, 1); dA.position.set(0, 0, -2);
    for (const [x, z, w] of [[-8, -6, 4], [7.5, -7, 3.2], [-6, 3, 2.6]]) { const b = box(w, 1.6, 2.2, cre, x, .8, z, A); box(w + .1, .15, 2.3, redM, x, 1.65, z, A); for (let i = 0; i < 3; i++) box(.5, .4, .05, glow(0xffd27a), x - w / 2 + .7 + i * (w - 1.2) / 2, .95, z + 1.12, A); }
    for (let i = 0; i < 18; i++) { const x = -13 + i * 1.6; cyl(.05, .05, 1.2, grey2, x, .6, 6, A, 6); } box(28, .05, .04, grey2, 0, 1.0, 6, A); box(28, .05, .04, grey2, 0, .6, 6, A);
    for (let i = 0; i < 6; i++) { const lp = grp(-10 + i * 4, 0, 5.4, A); cyl(.05, .05, 2, grey2, 0, 1, 0, lp, 6); sph(.16, glow(0xffd27a), 0, 2.05, 0, lp, 8); }
    pA = piche(A, 1.15); { const rk = sph(1.3, rock, 2.1, -.3, 7.0, A, 10); rk.scale.set(1.2, 1.1, 1); const rk2 = sph(.7, rock2, 1.0, -.1, 7.4, A, 8); } pA.position.set(2.1, 1.05, 7.0); pA.rotation.y = .3;
    bldA = grp(7.4, 0, -2.5, A); { const tex = ctex(256, 512, (x) => { x.fillStyle = '#efe3cf'; x.fillRect(0, 0, 256, 512); for (let j = 0; j < 12; j++) for (let i = 0; i < 4; i++) { x.fillStyle = (i * 3 + j) % 5 ? '#ffd27a' : '#3b2f5c'; x.fillRect(22 + i * 58, 12 + j * 41.5, 38, 26); } }); const b = mesh(new T.BoxGeometry(3.4, 12.5, 3), [toon(0xefe3cf), toon(0xefe3cf), toon(0xd96a4a), toon(0xefe3cf), toon(0xffffff, { map: tex }), toon(0xffffff, { map: tex })], 0, 6.25, 0, bldA); }
    rulA = grp(-6.2, 0, 1.0, A); { const tex = ctex(64, 1024, (x) => { x.fillStyle = '#ffd84a'; x.fillRect(0, 0, 64, 1024); x.fillStyle = '#1b1530'; for (let i = 0; i <= 35; i++) { const y = 1024 - i * 1024 / 35; x.fillRect(0, y - 2, i % 5 ? 22 : 44, 4); } }); rulT = mesh(new T.BoxGeometry(.5, 12.5, .12), toon(0xffffff, { map: tex }), 0, 6.25, 0, rulA); }
    anchor('dish', dA, 0, 11.5, 0); anchor('pA', pA, 0, 2.4, 0); anchor('bld', bldA, 0, 13.2, 0); anchor('rul', rulA, 0, 13.2, 0); }

  // ================= B. MAPA de Argentina con pin en Neuquén (x=500): X = (lon+65)*.5, Z = -(lat+38)*.5
  const B = grp(500, 0, 0, scene); let pinB, ringB, dB; {
    const sea = mesh(new T.PlaneGeometry(300, 300), lam(0x2b2a6a), 0, -.3, 0, B); sea.rotation.x = -Math.PI / 2;
    const MX = (lo) => (lo + 65) * .5, MZ = (la) => -(la + 38) * .5;
    const slab = (r, h, mt, ms) => { const s = new T.Shape(); const st = Math.max(1, Math.floor(r.length / 260)); r.filter((_, i) => i % st === 0).forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); const g = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, -.3, 0, B); };
    for (const [n, c, c2, h] of [['Argentina', 0x8cc7ef, 0x3f86b8, .7], ['Chile', 0xb7a8d6, 0x6c5a98, .4], ['Uruguay', 0xb7a8d6, 0x6c5a98, .4], ['Paraguay', 0xb7a8d6, 0x6c5a98, .4], ['Bolivia', 0xb7a8d6, 0x6c5a98, .4], ['Brazil', 0xb7a8d6, 0x6c5a98, .4]]) for (const r of GEO[n] || []) if (r.length > 30) slab(r, h, lam(c), lam(c2));
    const tx = MX(-70.15), tz = MZ(-38.19); pinB = grp(tx, .4, tz, B); { cyl(.06, .02, 1.6, ink, 0, .8, 0, pinB, 8); sph(.42, redM, 0, 1.8, 0, pinB, 16); sph(.16, white, 0, 1.85, .34, pinB, 10); }
    ringB = mesh(new T.TorusGeometry(1, .08, 6, 40), glow(0xff5a4a, { transparent: true }), tx, .45, tz, B, false); ringB.rotation.x = Math.PI / 2;
    dB = dish(B, .1); dB.position.set(tx + 1.5, .42, tz + .6);
    plane(5, 1.4, word(700, 200, 'ARGENTINA', null, '#ffffff', 150), MX(-63.5), .6, MZ(-30), B, { transparent: true }).rotation.x = -Math.PI / 2;
    anchor('pin', pinB, 0, 2.6, 0); anchor('nqn', B, tx, .5, tz); }

  // ================= C. CANCHAS: 280 canchas de fútbol = 200 ha (x=1000): grilla 20 × 14
  const C = grp(1000, 0, 0, scene); let fieldsC = [], fenceC, dC; {
    ground(C, 0xc9b27a, 30); const ft = ctex(210, 136, (x) => { x.fillStyle = '#3fae5a'; x.fillRect(0, 0, 210, 136); x.fillStyle = '#48bd63'; for (let i = 0; i < 7; i++) if (i % 2) x.fillRect(i * 30, 0, 30, 136); x.strokeStyle = '#fff'; x.lineWidth = 4; x.strokeRect(6, 6, 198, 124); x.beginPath(); x.moveTo(105, 6); x.lineTo(105, 130); x.stroke(); x.beginPath(); x.arc(105, 68, 18, 0, 7); x.stroke(); x.strokeRect(6, 40, 26, 56); x.strokeRect(178, 40, 26, 56); });
    const fm = basic({ map: ft }); const NX = 20, NZ = 14, w = 1.05, h = .68, gap = .06; for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const f = mesh(new T.PlaneGeometry(w, h), fm, (i - (NX - 1) / 2) * (w + gap), .04, (j - (NZ - 1) / 2) * (h + gap), C, false); f.rotation.x = -Math.PI / 2; const cx = i - (NX - 1) / 2, cz = j - (NZ - 1) / 2; f.userData.d = Math.hypot(cx * 1.05, cz * .74); f.receiveShadow = true; fieldsC.push(f); }
    const W2 = NX * (w + gap) / 2 + .2, H2 = NZ * (h + gap) / 2 + .2; fenceC = grp(0, 0, 0, C); for (const [x, z, a, b] of [[0, -H2, W2 * 2, .08], [0, H2, W2 * 2, .08], [-W2, 0, .08, H2 * 2], [W2, 0, .08, H2 * 2]]) box(a, .35, b, redM, x, .2, z, fenceC);
    dC = dish(C, .32); dC.position.set(0, .05, 0);
    anchor('canC', C, 0, .5, -H2); anchor('dC', dC, 0, 4, 0); }

  // ================= D. LUNA: cara oculta, sonda que baja, robot y la Tierra a lo lejos (x=1500)
  const D = grp(1500, 0, 0, scene); let moonD, landD, flameD, roverD, beamD, earthD; {
    stars(D, 600, 90, -20);
    const mt = ctex(1024, 512, (x) => { x.fillStyle = '#a9a3b8'; x.fillRect(0, 0, 1024, 512); for (let i = 0; i < 260; i++) { const cx = (i * 397) % 1024, cy = (i * 211) % 512, r = 4 + (i * 13) % 34; x.fillStyle = `rgba(${i % 2 ? '70,64,90' : '220,214,232'},.35)`; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.strokeStyle = 'rgba(240,236,250,.4)'; x.lineWidth = 2; x.stroke(); } });
    moonD = mesh(new T.SphereGeometry(9, 64, 48), toon(0xffffff, { map: mt }), 0, -8.5, -2, D);
    landD = grp(0, .5, 0, D); { const bd = box(1.2, .9, 1.2, gold, 0, 1.0, 0, landD); box(1.25, .1, 1.25, white, 0, 1.5, 0, landD); for (const q of [-1, 1]) { const pnl = box(1.8, .05, .9, toon(0x2c4a9a), q * 1.6, 1.3, 0, landD); } for (const [x, z] of [[-.7, -.7], [.7, -.7], [-.7, .7], [.7, .7]]) { const l = cyl(.05, .05, 1.1, grey, x * .85, .45, z * .85, landD, 6); l.rotation.z = x * -.35; l.rotation.x = z * .35; cyl(.18, .18, .05, grey, x * 1.1, 0, z * 1.1, landD, 10); } cyl(.12, .12, .8, grey2, .3, 1.9, .3, landD, 8); const dsh = mesh(new T.SphereGeometry(.35, 12, 8, 0, 6.28, 0, 1.2), white, .3, 2.35, .3, landD); dsh.rotation.x = .6; flameD = mesh(new T.ConeGeometry(.35, 1.4, 12), glow(0xffb347, { transparent: true, opacity: .9 }), 0, -.2, 0, landD, false); flameD.rotation.x = Math.PI; }
    roverD = grp(0, .5, 0, D); { box(.7, .3, .9, white, 0, .45, 0, roverD); box(.72, .05, 1.0, toon(0x2c4a9a), 0, .65, 0, roverD); for (const [x, z] of [[-.4, -.3], [.4, -.3], [-.4, .3], [.4, .3], [-.4, 0], [.4, 0]]) cyl(.13, .13, .1, tire, x, .15, z, roverD, 10).rotation.z = Math.PI / 2; cyl(.03, .03, .4, grey2, .2, .85, .3, roverD, 6); sph(.08, white, .2, 1.07, .3, roverD, 8); }
    earthD = grp(9, 10, -40, D); { const et = ctex(512, 256, (x) => { x.fillStyle = '#2f6fd0'; x.fillRect(0, 0, 512, 256); x.fillStyle = '#4fbf6a'; for (let i = 0; i < 40; i++) { x.beginPath(); x.ellipse((i * 131) % 512, 40 + (i * 71) % 180, 20 + (i * 7) % 40, 10 + (i * 5) % 25, i, 0, 7); x.fill(); } x.fillStyle = 'rgba(255,255,255,.7)'; for (let i = 0; i < 30; i++) { x.beginPath(); x.ellipse((i * 97) % 512, (i * 53) % 256, 30, 6, 0, 0, 7); x.fill(); } }); mesh(new T.SphereGeometry(3, 40, 30), toon(0xffffff, { map: et }), 0, 0, 0, earthD); }
    beamD = grp(0, 0, 0, D); for (let i = 0; i < 26; i++) { const b = sph(.13, glow(GRN), 0, 0, 0, beamD, 6); b.userData.k = i; }
    anchor('land', landD, 0, 3.2, 0); anchor('earth', earthD, 0, 3.6, 0); }

  // ================= E. TORTA de 10 porciones (x=2000) + garita vacía (x=2012)
  const E = grp(2000, 0, 0, scene); let slices = [], argSl, pE, boothE, camE, qE; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0x5a3f8f), 0, 0, -20, E); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 40; i++) { const d = box(.6, .02, .6, glow(0x6a4f9f), -18 + (i * 7) % 36, .01, 8 - (i * 11) % 30, E); d.castShadow = false; }
    const plate = cyl(4.6, 4.3, .25, white, 0, .12, 0, E, 48);
    for (let i = 0; i < 10; i++) { const g = grp(0, .25, 0, E); const a0 = i * Math.PI / 5; const sl = mesh(new T.CylinderGeometry(4, 4, 1.1, 16, 1, false, a0 + .02, Math.PI / 5 - .04), i === 0 ? arg : redM, 0, .55, 0, g); const top = mesh(new T.CylinderGeometry(4, 4, .12, 16, 1, false, a0 + .02, Math.PI / 5 - .04), i === 0 ? white : gold, 0, 1.15, 0, g); g.userData = { a: a0 + Math.PI / 10, k: i }; slices.push(g); if (!i) argSl = g; }
    pE = piche(E, 1.0); pE.position.set(-1.1, 0, 4.9); pE.rotation.y = .2;
    flagOn(E, 4.6, 0, -2.6, FLCN, 1.1); flagOn(E, -5.2, 0, -1.4, FLA, 1.1);
    boothE = grp(12, 0, 0, E); { box(2.6, .2, 2.6, grey2, 0, .1, 0, boothE); for (const [x, z] of [[-1.2, -1.2], [1.2, -1.2], [-1.2, 1.2], [1.2, 1.2]]) box(.18, 3, .18, white, x, 1.6, z, boothE); box(2.6, 1.3, .12, white, 0, .85, -1.2, boothE); box(.12, 1.3, 2.6, white, -1.2, .85, 0, boothE); box(.12, 1.3, 2.6, white, 1.2, .85, 0, boothE); box(3.0, .25, 3.0, redM, 0, 3.2, 0, boothE); box(1.4, .08, .8, toon(0xa9683a), 0, 1.1, -.6, boothE); const ch = grp(.2, 0, .2, boothE); box(.7, .08, .7, toon(0x3b2f5c), 0, .7, 0, ch); box(.7, .8, .08, toon(0x3b2f5c), 0, 1.1, -.33, ch); for (const [x, z] of [[-.3, -.3], [.3, -.3], [-.3, .3], [.3, .3]]) cyl(.03, .03, .7, grey2, x, .35, z, ch, 6); boothE.userData.ch = ch;
      plane(2.4, .6, word(600, 150, 'CONTROL', '#1b1530', '#ffd84a', 110), 0, 2.6, 1.32, boothE);
      camE = grp(1.4, 2.9, 1.3, boothE); box(.5, .3, .3, white, 0, 0, 0, camE); cyl(.1, .1, .2, ink, 0, 0, .2, camE, 10).rotation.x = Math.PI / 2;
      qE = plane(1.6, 1.6, ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 240px ${FF}`; x.lineWidth = 24; x.lineJoin = 'round'; x.strokeStyle = '#1b1530'; x.strokeText('?', 128, 225); x.fillStyle = '#ffd84a'; x.fillText('?', 128, 225); }), 0, 4.6, 0, boothE, { transparent: true }); }
    anchor('argSl', argSl, 2.5, 2.2, 1.2); anchor('torta', E, 0, 2.2, 0); anchor('booth', boothE, 0, 4.4, 0); }

  // ================= F. ACUERDO que cae delante de la antena (x=2500)
  const F = grp(2500, 0, 0, scene); let docF, stampF, penF, dF, pF; {
    ground(F); stars(F, 300, 120, 0); dF = dish(F, .9); dF.position.set(0, 0, -16);
    docF = grp(0, 0, 2, F); { const tx = ctex(600, 820, (x) => { x.fillStyle = '#fff8ea'; x.fillRect(0, 0, 600, 820); x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 600, 26); x.fillStyle = '#74b9ea'; x.fillRect(0, 26, 600, 12); x.fillStyle = '#1b1530'; x.textAlign = 'center'; x.font = `400 64px ${FF}`; x.fillText('ACUERDO', 300, 120); x.fillText('ESPACIAL', 300, 190); x.font = `400 40px ${FF}`; x.fillText('ARGENTINA · EE.UU.', 300, 250); x.fillStyle = 'rgba(27,21,48,.25)'; for (let i = 0; i < 12; i++) x.fillRect(70, 300 + i * 30, 460 - (i % 3) * 60, 12); x.strokeStyle = '#1b1530'; x.lineWidth = 4; x.beginPath(); x.moveTo(80, 720); x.lineTo(270, 720); x.moveTo(330, 720); x.lineTo(520, 720); x.stroke(); x.font = `400 30px ${FF}`; x.fillText('15/12/2026', 300, 790); });
      const pg = box(3.6, .06, 4.9, toon(0xffffff, { map: tx }), 0, 0, 0, docF); pg.material = [cre, cre, toon(0xffffff, { map: tx }), cre, cre, cre]; }
    stampF = grp(.9, 3, 3.4, F); { cyl(.45, .45, .3, toon(0x2c4a9a), 0, 0, 0, stampF, 20); cyl(.12, .12, .8, toon(0xa9683a), 0, .5, 0, stampF, 10); sph(.25, toon(0xa9683a), 0, .95, 0, stampF, 12); }
    const ink2 = mesh(new T.CircleGeometry(.42, 24), glow(0x2c4a9a, { transparent: true, opacity: .85 }), .9, .05, 3.4, F, false); ink2.rotation.x = -Math.PI / 2; stampF.userData.ink = ink2;
    penF = grp(-.8, .5, 3.6, F); { const b = cyl(.07, .07, 1.6, gold, 0, 0, 0, penF, 10); b.rotation.z = 1.1; }
    flagOn(F, -3.2, 0, 1.4, FLA, 1.0); flagOn(F, 3.4, 0, 1.4, FLU, 1.0);
    pF = piche(F, .9); pF.position.set(1.3, 0, -1.3); pF.rotation.y = -.2;
    anchor('doc', docF, 0, .6, 0); anchor('dF', dF, 0, 10, 0); }

  // ================= G. BALANZA ciencia / espionaje (x=3000)
  const G = grp(3000, 0, 0, scene); let beamG, panL, panR, pG; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0x3b2a6e), 0, 0, -20, G); fl.rotation.x = -Math.PI / 2; for (let i = 0; i < 30; i++) { const s = sph(.25, glow(0x8f78d8), -15 + (i * 7) % 30, .02, 6 - (i * 13) % 30, G, 6); s.scale.y = .2; }
    cyl(.9, 1.3, .5, gold, 0, .25, 0, G, 24); cyl(.18, .22, 6, gold, 0, 3.2, 0, G, 14); sph(.4, gold, 0, 6.3, 0, G, 14);
    beamG = grp(0, 6.2, 0, G); box(7, .25, .35, gold, 0, 0, 0, beamG);
    const pan = (x, label, col, fl) => { const g = grp(x, 0, 0, beamG); for (const q of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const c = cyl(.02, .02, 3.1, ink, q[0] * .6, -1.5, q[1] * .6, g, 4); c.rotation.z = q[0] * -.2; c.rotation.x = q[1] * .2; } const pl = cyl(1.6, 1.1, .3, gold, 0, -3.0, 0, g, 28); plane(2.8, .8, word(700, 200, label, col, '#ffffff', 120), 0, -3.9, 1.2, g); g.userData.f = flagOn(g, -1.2, -2.85, -.5, fl, .55); return g; };
    panL = pan(-3.2, 'CIENCIA', '#2f9e66', FLCN); panR = pan(3.2, 'ESPIONAJE', '#e63b2e', FLU);
    { const mn = sph(.75, toon(0xd8d4e6), 0, -2.0, 0, panL, 20); for (let i = 0; i < 5; i++) sph(.16, toon(0xa9a3b8), Math.cos(i * 1.3) * .5, -2.0 + Math.sin(i * 1.3) * .5, .6, panL, 8); const mini = dish(panL, .1); mini.position.set(.9, -2.85, .2); panL.userData.mini = mini; }
    { const ear = grp(0, -2.1, 0, panR); const e1 = mesh(new T.TorusGeometry(.55, .22, 10, 24, Math.PI * 1.5), pink, 0, 0, 0, ear); e1.rotation.z = Math.PI * .75; sph(.25, pink, .05, -.05, 0, ear, 10); const q = plane(1.2, 1.2, ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 240px ${FF}`; x.lineWidth = 24; x.lineJoin = 'round'; x.strokeStyle = '#1b1530'; x.strokeText('?', 128, 225); x.fillStyle = '#ffd84a'; x.fillText('?', 128, 225); }), .9, -1.2, .4, panR, { transparent: true }); panR.userData.q = q; }
    pG = piche(G, 1.0); pG.position.set(0, 0, 3.0);
    anchor('panL', panL, 0, -1.0, 0); anchor('panR', panR, 0, -1.0, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500 + (id === 4 && x0 > 2006 ? 12 : 0); sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    if (A.visible) { dAnim(dA, t, { red: t > P.us, az: .5 * Math.sin(t * .35) + (t < 1.2 ? (1.2 - t) * .6 : 0) }); pAnim(pA, t, { up: .3, listen: 1, wow: t > P.us ? 1 : .2, look: 0 });
      const b = t - P.m35; bldA.visible = b > 0 && t < P.us + .2; bldA.scale.set(1, Math.max(.01, eout(b / .7)) + .04 * land(b - .7), 1); rulA.visible = b > -.1; rulA.scale.set(1, Math.max(.01, eout((b + .1) / .6)), 1); }
    if (B.visible) { const v = t - P.pin; pinB.visible = v > 0; pinB.position.y = .4 + (v > 0 ? mix(6, 0, cl(v / .3) ** 2) + .3 * land(v - .3) : 6); ringB.scale.setScalar(.5 + ((t * 1.2) % 1) * 3); ringB.material.opacity = 1 - ((t * 1.2) % 1); ringB.visible = v > .3; dAnim(dB, t, {}); }
    if (C.visible) { const g0 = P.can0, g1 = P.can1; fieldsC.forEach((f) => { const a = g0 + (g1 - g0) * f.userData.d / 12.5, v = t - a; f.visible = v > 0; f.position.y = .04 + (v > 0 ? mix(1.6, 0, cl(v / .18) ** 2) : 0); f.scale.setScalar(v > 0 ? Math.max(.01, damp(v, 14, 6)) : .01); }); const fv = t - P.fence; fenceC.visible = fv > 0; fenceC.scale.set(1, Math.max(.01, eout(fv / .3)), 1); dAnim(dC, t, {}); }
    if (D.visible) { const u = ease(pr(t, P.l0, P.l1)); landD.position.y = mix(9, .5, u); landD.rotation.y = .5 * (1 - u); flameD.visible = u < .995; flameD.scale.set(1, .7 + .3 * Math.sin(t * 40), 1); const rv = pr(t, P.l1 + .3, P.l1 + 2.2); roverD.visible = t > P.l1 + .2; roverD.position.set(mix(.4, 3.0, rv), .5 + .02 * hop(t, 10), mix(.5, 2.4, rv)); roverD.rotation.y = .9;
      const sv = pr(t, P.l1 - .2, P.l1 + .8); beamD.children.forEach((b) => { const k = b.userData.k / 25, p0 = new T.Vector3(0, 2.6, 0), p1 = earthD.position; const q = ((k + t * .5) % 1); b.position.lerpVectors(p0, p1, q); b.visible = q < sv; }); earthD.rotation.y = t * .3; }
    if (E.visible) { slices.forEach((g) => { const k = g.userData.k, v = t - (P.tor0 + k * .07); g.visible = v > 0; g.position.y = .25 + (v > 0 ? mix(4, 0, cl(v / .2) ** 2) + .15 * land(v - .2) : 4); }); const o = ease(pr(t, P.arg, P.arg + .5)); argSl.position.x = Math.cos(argSl.userData.a) * 1.6 * o; argSl.position.z = -Math.sin(argSl.userData.a) * 1.6 * o; argSl.position.y += .8 * o;
      pAnim(pE, t, { wow: t > P.arg ? 1 : .3, up: .5, look: -.4 }); const ch = boothE.userData.ch; ch.rotation.y = t > P.sup ? .4 * Math.sin((t - P.sup) * 3) : 0; camE.rotation.y = .8 * Math.sin(t * 1.4); pop(qE, t - P.sup - .3, 1); qE.position.y = 4.6 + .15 * hop(t, 4); }
    if (F.visible) { const dv = t - P.doc; docF.visible = dv > 0; docF.position.y = dv > 0 ? mix(7, .03, cl(dv / .35) ** 2) + .25 * land(dv - .35) : 7; docF.rotation.x = dv > 0 ? (1 - cl(dv / .35)) * -.6 : 0; const sv = t - P.stamp; stampF.position.y = sv < 0 ? 3 : sv < .2 ? mix(3, .2, (sv / .2) ** 2) : mix(.2, 9, eout((sv - .3) / .5)); stampF.visible = sv < .85; stampF.userData.ink.visible = sv > .2; penF.visible = dv > .2; penF.position.x = -.8 + .5 * Math.sin(t * 6) * (t < P.stamp ? 1 : 0); penF.position.y = .2 + .1 * hop(t, 8);
      dAnim(dF, t, { red: t > P.sigue, az: .4 * Math.sin(t * .5) }); pAnim(pF, t, { wow: t > P.sigue ? 1 : .3, up: t > P.sigue ? .9 : .2, look: t > P.sigue ? 0 : .5 }); }
    if (G.visible) { const v = t - P.bal; const ang = v > 0 ? .22 * Math.exp(-v * .5) * Math.sin(v * 3.2) : .0; beamG.rotation.z = ang; for (const p of [panL, panR]) p.rotation.z = -ang; pAnim(pG, t, { look: 3 * ang, wow: .6, up: .5 }); dAnim(panL.userData.mini, t, { sig: 1 }); panR.userData.q.position.y = -1.2 + .12 * hop(t, 5); }
  } };
}
