// EE.UU. bombardeó La Habana (28/12/2026) y Trump dice que hablan "todos los días" (reel 31/12/2026). Seis decorados (x = 0/500/.../2500). Esquemas, no a escala, salvo el mapa (Natural Earth).
//  GANCHO malecón de noche con el Morro, astillero en llamas, águila y tocororo unidos por un CABLE DE TELÉFONO (0) · ATAQUE 2 F-35 + 32 bombas sobre el astillero (500)
//  VERSIONES dron y misil de juguete con "?", tocororo que dice NO, PUENTE que se parte entre dos islas (1000) · 1961 playa con lancha de desembarco y almanaque que vuelve de 2026 a 1961 (1500)
//  TELÉFONO águila con teléfono rojo, globos ¡BLA!, reloj que gira / tocororo con el tubo lejos (2000) · MAPA América Latina: Argentina, Brasil, México y Cuba (2500)
// Reusables nuevos: f35(), phone() tubo de teléfono, cord() cable en curva, eagleP() águila de frente con teléfono, drone(), missile(), crane() grúa pórtico, bridge() que se parte.
import { GEOL } from './_latam.js';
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
  const white = toon(0xffffff), cre = toon(0xfff1de), ink = toon(0x16202e), dark = toon(0x222a36), grey = toon(0xb7bfca), grey2 = toon(0x5f6876), conc = toon(0xd6d0c4), stone = toon(0xc9b48e), stone2 = toon(0x9c8767), sand = toon(0xf0d79a), coral = toon(0xff6f59), teal = toon(0x1fb5a8), mus = toon(0xf2b632), redM = toon(0xe0342b), red = toon(0xd9312b), yel = toon(0xffcc00), palmG = toon(0x2f9a5a), trunk = toon(0x8a6240), glass = toon(0x9fe8ff);
  const glow = (c, o = {}) => basic({ color: c, ...o });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1) => { const g = grp(x, y, z, par); cyl(.05, .05, 2.6, white, 0, 1.3, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, 2.1, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLU = ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#d23a3a'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 115, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.arc(14 + i * 22, 14 + j * 23, 4.5, 0, 7); x.fill(); } });
  const FLC = ctex(270, 180, (x) => { for (let i = 0; i < 5; i++) { x.fillStyle = i % 2 ? '#fff' : '#1d4fa8'; x.fillRect(0, i * 36, 270, 36); } x.fillStyle = '#d8232f'; x.beginPath(); x.moveTo(0, 0); x.lineTo(156, 90); x.lineTo(0, 180); x.fill(); x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? 9 : 23, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(52 + rr * Math.cos(a), 90 + rr * Math.sin(a)); } x.fill(); });
  const stars = (par, n, R, y0 = 10) => { const g = new T.BufferGeometry(), a = []; for (let i = 0; i < n; i++) { const th = (i * 2.399) % 6.283, ph = .15 + ((i * .618) % 1) * 1.2; a.push(R * Math.cos(th) * Math.cos(ph), y0 + R * Math.sin(ph), R * Math.sin(th) * Math.cos(ph) - 20); } g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); const s = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: .5, sizeAttenuation: true })); par.add(s); return s; };
  const sea = (par, c = 0x176a78, y = 0) => { const s = mesh(new T.PlaneGeometry(500, 500, 60, 60), lam(c), 0, y, -60, par); s.rotation.x = -Math.PI / 2; s.userData.y0 = y; return s; };
  const seaWave = (s, t) => { const a = s.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i), y = a.getY(i); a.setZ(i, .12 * Math.sin(x * .6 + t * 1.6) + .1 * Math.cos(y * .7 - t * 1.3)); } a.needsUpdate = true; };
  const palm = (par, x, z, h = 3.2, s = 1) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); for (let i = 0; i < 6; i++) { const c = cyl(.13 - i * .01, .15 - i * .01, h / 6, trunk, Math.sin(i * .4) * .15, h / 12 + i * h / 6, 0, g, 8); } for (let i = 0; i < 7; i++) { const l = box(1.8, .05, .45, palmG, 0, 0, 0, g); l.position.set(Math.cos(i * .9) * .8, h + .05, Math.sin(i * .9) * .8); l.rotation.y = -i * .9; l.rotation.z = -.35; } g.userData.s = s; return g; };

  // ---- F-35 de juguete (mira a +x): fuselaje ancho facetado, alas en delta, DOS derivas inclinadas, toberas
  function f35(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const body = toon(0x8d96a3), body2 = toon(0x737c89);
    const f = box(3.6, .42, .9, body, 0, 0, 0, g); const nz = mesh(new T.ConeGeometry(.45, 1.5, 4), body, 2.5, 0, 0, g); nz.rotation.z = -Math.PI / 2; nz.rotation.x = Math.PI / 4; nz.scale.set(1, 1, .55);
    const wing = new T.Shape([new T.Vector2(.6, 0), new T.Vector2(-1.0, 2.1), new T.Vector2(-1.6, 2.1), new T.Vector2(-1.6, -2.1), new T.Vector2(-1.0, -2.1)]); const wg = new T.ExtrudeGeometry(wing, { depth: .08, bevelEnabled: false }); wg.rotateX(-Math.PI / 2); mesh(wg, body2, 0, -.05, 0, g);
    const tail = new T.Shape([new T.Vector2(-1.55, 0), new T.Vector2(-2.0, 1.0), new T.Vector2(-2.35, 1.0), new T.Vector2(-2.3, -1.0), new T.Vector2(-2.0, -1.0)]); const tg = new T.ExtrudeGeometry(tail, { depth: .06, bevelEnabled: false }); tg.rotateX(-Math.PI / 2); mesh(tg, body2, 0, -.02, 0, g);
    for (const q of [-1, 1]) { const fin = new T.Shape([new T.Vector2(-1.3, 0), new T.Vector2(-1.9, .95), new T.Vector2(-2.25, .95), new T.Vector2(-2.2, 0)]); const fg = new T.ExtrudeGeometry(fin, { depth: .06, bevelEnabled: false }); const m = mesh(fg, body, 0, .18, q * .38, g); m.rotation.x = q * .35; }
    for (const q of [-1, 1]) { const ik = box(1.1, .32, .3, body2, .9, -.02, q * .58, g); }
    const cp = sph(.26, toon(0xe0a53a), 1.35, .3, 0, g, 14); cp.scale.set(2.2, .8, .9);
    const ex = cyl(.28, .32, .35, dark, -1.95, 0, 0, g, 12); ex.rotation.z = Math.PI / 2;
    const fl = mesh(new T.ConeGeometry(.22, 1.0, 12), glow(0xffa03a, { transparent: true, opacity: .9 }), -2.6, 0, 0, g, false); fl.rotation.z = Math.PI / 2;
    g.userData = { fl }; return g; }
  // ---- tubo de teléfono rojo (eje x)
  function phone(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const m = toon(0xe0342b); const h = mesh(new T.CapsuleGeometry(.12, 1.0, 6, 12), m, 0, 0, 0, g); h.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const e = cyl(.22, .2, .28, m, q * .55, -.16, 0, g, 14); } return g; }
  // ---- cable en curva entre dos puntos (se rehace cada cuadro)
  const cordM = toon(0xe0342b); function cord(par) { const m = mesh(new T.BufferGeometry(), cordM, 0, 0, 0, par, false); m.userData.set = (a, b, sag, t) => { const pts = []; for (let i = 0; i <= 40; i++) { const u = i / 40; const p = new T.Vector3().lerpVectors(a, b, u); p.y -= sag * Math.sin(u * Math.PI) + .05 * Math.sin(u * 60 + t * 4) * Math.sin(u * Math.PI); p.z += .12 * Math.sin(u * 60) * Math.sin(u * Math.PI); pts.push(p); } m.geometry.dispose(); m.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(pts), 120, .045, 6, false); }; return m; }
  // ---- águila de EE.UU. de frente (+z) con teléfono en el ala derecha
  function eagleP(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22), b = grp(0, 0, 0, g);
    const body = sph(.8, bd, 0, 1.25, 0, b, 18); body.scale.set(1, 1.15, .85);
    const h = grp(0, 2.35, .05, b); sph(.5, white, 0, 0, 0, h, 18); const bk = mesh(new T.ConeGeometry(.15, .5, 10), yel, 0, -.08, .55, h); bk.rotation.x = Math.PI / 2;
    const eyes = []; for (const q of [-1, 1]) { const e = grp(q * .2, .1, .4, h); sph(.11, white, 0, 0, 0, e, 10); sph(.06, ink, 0, 0, .07, e, 8); eyes.push(e); box(.22, .05, .05, ink, q * .2, .26, .44, h).rotation.z = q * -.25; }
    const wL = grp(-.75, 1.7, 0, b), wR = grp(.75, 1.7, 0, b); for (const [w, q] of [[wL, -1], [wR, 1]]) { const m = sph(.5, bd, q * .15, -.45, 0, w, 14); m.scale.set(.4, 1.2, .7); sph(.2, white, q * .22, -1.0, 0, w, 10); }
    const ph = phone(wR, .8); ph.position.set(-.2, .55, .35); ph.rotation.set(0, 0, 1.2);
    for (const q of [-1, 1]) cyl(.06, .06, .5, yel, q * .3, .25, 0, g, 6);
    g.userData = { b, h, wL, wR, ph, eyes }; return g; }
  // ---- tocororo (ave nacional de Cuba), de frente (+z), con tubo de teléfono
  function tocororo(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0x2d5fb8), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const chest = sph(.46, white, 0, 1.25, .25, b, 18); chest.scale.set(.95, .7, .65); const bel = sph(.42, toon(0xd8232f), 0, .82, .22, b, 18); bel.scale.set(.95, .7, .7);
    const h = grp(0, 2.0, .05, b); sph(.44, toon(0x264f9e), 0, 0, 0, h, 20); const cap = sph(.36, toon(0x6b4aa8), 0, .16, -.06, h, 16); cap.scale.set(1, .55, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.1, .34, 10), toon(0xd8232f), 0, -.08, .5, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); u.eyes.push(e); const br = box(.2, .045, .045, ink, q * .19, .26, .4, h); br.rotation.z = q * .3; u.brows.push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x1f8a6a), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); for (let k = 0; k < 3; k++) box(.05, .06, .3, white, q * .1, -.2 - k * .2, .25, w); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); u.legs.push(l); }
    const tl = grp(0, .8, -.45, b); for (const q of [-1, 0, 1]) { const f = box(.18, .06, 1.1, toon(0x1f6f8a), q * .14, 0, -.5, tl); f.rotation.y = q * .15; } tl.rotation.x = .9;
    const ph = phone(u.wings[0], .7); ph.position.set(-.35, .1, .4); ph.rotation.set(0, 0, -.2); u.ph = ph;
    u.b = b; g.userData = u; return g;
  }
  // ---- dron de juguete y misil
  function drone(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(1.0, .3, 1.0, toon(0x4a5363), 0, 0, 0, g); sph(.22, glass, 0, .1, .45, g, 10); const rot = []; for (const [x, z] of [[-.8, -.8], [.8, -.8], [-.8, .8], [.8, .8]]) { const a = box(1.1, .08, .12, grey2, x / 2, 0, z / 2, g); a.rotation.y = Math.atan2(z, x) * -1; cyl(.08, .08, .2, dark, x, .12, z, g, 8); const r = box(.9, .02, .1, toon(0xf2b632), x, .24, z, g); rot.push(r); } g.userData.rot = rot; return g; }
  function missile(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.22, .22, 2.4, white, 0, 0, 0, g, 14); mesh(new T.ConeGeometry(.22, .6, 14), redM, 0, 1.5, 0, g); for (let i = 0; i < 4; i++) { const f = box(.05, .5, .4, redM, Math.cos(i * 1.57) * .28, -1.0, Math.sin(i * 1.57) * .28, g); f.rotation.y = -i * 1.57; } box(.46, .12, .46, redM, 0, .6, 0, g).scale.set(.98, 1, .98); return g; }
  // ---- grúa pórtico de astillero (amarilla)
  function crane(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const y = toon(0xf2b632); for (const q of [-1, 1]) { box(.35, 6, .35, y, q * 3, 3, -.8, g); box(.35, 6, .35, y, q * 3, 3, .8, g); box(.5, .4, 2.2, dark, q * 3, .2, 0, g); } box(7.2, .6, .6, y, 0, 6.2, 0, g); box(1.2, .9, 1.0, toon(0xe0342b), 1.2, 5.6, 0, g); cyl(.04, .04, 3, dark, 1.2, 3.8, 0, g, 6); box(.6, .3, .6, dark, 1.2, 2.2, 0, g); return g; }
  // ---- fuego y humo reutilizables
  const fires = [], fire = (par, x, y, z, s = 1) => { const g = grp(x, y, z, par); g.scale.setScalar(s); const c1 = mesh(new T.ConeGeometry(.5, 1.5, 8), glow(0xff7a1a, { transparent: true, opacity: .92 }), 0, .75, 0, g, false); const c2 = mesh(new T.ConeGeometry(.3, 1.0, 8), glow(0xffd34a, { transparent: true, opacity: .95 }), 0, .55, 0, g, false); const sm = []; for (let i = 0; i < 4; i++) sm.push(sph(.45, lam(0x4a4a55, { transparent: true, opacity: .6 }), 0, 1.5, 0, g, 8)); g.userData = { c1, c2, sm, k: fires.length }; fires.push(g); return g; };
  const fireAnim = (g, t, on = 1) => { const u = g.userData; g.visible = on > 0; const f = 1 + .25 * Math.sin(t * 23 + u.k) + .15 * Math.sin(t * 37 + u.k * 2); u.c1.scale.set(1, f * on, 1); u.c2.scale.set(1, (2 - f) * on, 1); u.sm.forEach((s, i) => { const v = ((t * .45 + i / 4 + u.k * .13) % 1); s.position.set(.3 * Math.sin(i + t), 1.4 + v * 4, -.3 * v); s.scale.setScalar(.6 + v * 1.8); s.material.opacity = .55 * (1 - v) * on; }); };
  const booms = [], boom = (par) => { const g = grp(0, 0, 0, par); const a = sph(1, glow(0xffb03a, { transparent: true, opacity: .9 }), 0, 0, 0, g, 14); const b = sph(.6, glow(0xfff2b0, { transparent: true, opacity: .95 }), 0, 0, 0, g, 12); const r = mesh(new T.TorusGeometry(1, .08, 6, 30), glow(0xffe08a, { transparent: true, opacity: .8 }), 0, .1, 0, g, false); r.rotation.x = Math.PI / 2; g.userData = { a, b, r }; g.visible = false; booms.push(g); return g; };
  const boomAnim = (g, v, s = 1) => { const u = g.userData; g.visible = v > 0 && v < .9; if (!g.visible) return; const k = eout(v / .5); u.a.scale.setScalar(s * (.3 + 1.6 * k)); u.a.material.opacity = .9 * (1 - v / .9); u.b.scale.setScalar(s * (.2 + 1.0 * k)); u.b.material.opacity = .95 * (1 - v / .6 > 0 ? 1 - v / .6 : 0); u.r.scale.setScalar(s * (.5 + 3 * k)); u.r.material.opacity = .8 * (1 - v / .9); };
  const houses = (par, n, z, x0, dx, y0 = 0, lit = true) => { const cols = [0xf7a8b8, 0x8fd3c8, 0xf6d37a, 0xa9c8f0, 0xf0a06a, 0xc9a8e8, 0xffffff]; const out = []; for (let i = 0; i < n; i++) { const w = 1.4 + (i % 3) * .5, h = 1.4 + ((i * 7) % 5) * .5; const tex = ctex(64, 64, (x) => { x.fillStyle = '#' + cols[i % cols.length].toString(16).padStart(6, '0'); x.fillRect(0, 0, 64, 64); for (let a = 0; a < 3; a++) for (let b = 0; b < 3; b++) { x.fillStyle = lit && ((a + b + i) % 3) ? '#ffe08a' : '#2a3550'; x.fillRect(6 + a * 20, 8 + b * 19, 12, 11); } }); const m = box(w, h, 1.4, [toon(cols[i % cols.length]), toon(cols[i % cols.length]), toon(0xb05a4a), toon(cols[i % cols.length]), toon(0xffffff, { map: tex }), toon(cols[i % cols.length])], x0 + i * dx, y0 + h / 2, z + ((i * 3) % 4) * .5, par); out.push(m); } return out; };
  const SK = [skT('#0c1830', '#24406a', '#ff8a5a'), skT('#070b16', '#121c34', '#3a2a40'), skT('#5fb6e8', '#a9dcf0', '#fff0d0'), skT('#2a4a8a', '#f07a5a', '#ffd08a'), skT('#f4d9b0', '#f8e8d0', '#fff6e8'), skT('#1a2a44', '#1f3a5a', '#2a5a7a')];
  scene.add(new T.HemisphereLight(0xf3ecff, 0x8a7a6a, 1.35)); const sun = new T.DirectionalLight(0xffe6cf, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);

  // ================= A. GANCHO (x=0): malecón de noche, el Morro con faro, astillero en llamas; águila y tocororo con el cable de teléfono
  const A = grp(0, 0, 0, scene); let seaA, eA, tA, cordA, beamA, jetsA = [], craneA; {
    seaA = sea(A, 0x16506a); stars(A, 300, 110, 5);
    const mal = box(30, 1.0, 2.2, stone, 0, .5, 4.2, A); box(30, .2, 2.4, stone2, 0, 1.05, 4.2, A);
    // el Morro: roca + castillo + faro con haz
    const mo = grp(-6.5, 0, -18, A); { const r = mesh(new T.CylinderGeometry(3.5, 5.5, 3, 8), stone2, 0, 1.2, 0, mo); box(6, 2, 4, stone, 0, 3.5, 0, mo); for (let i = 0; i < 5; i++) box(.6, .6, .6, stone, -2.6 + i * 1.3, 4.8, 1.8, mo); const tw = cyl(.55, .7, 4.5, cre, 1.5, 6.6, 0, mo, 14); cyl(.6, .6, .8, glass, 1.5, 9.2, 0, mo, 14); mesh(new T.ConeGeometry(.7, .6, 14), redM, 1.5, 9.9, 0, mo); beamA = mesh(new T.ConeGeometry(2.2, 18, 20, 1, true), glow(0xfff2b0, { transparent: true, opacity: .22, side: T.DoubleSide }), 1.5, 9.2, 0, mo, false); beamA.geometry.translate(0, -9, 0); beamA.rotation.z = Math.PI / 2; }
    houses(A, 14, -20, -2, 2.2, .2, true);
    // astillero con grúa y fuego a la derecha del fondo
    craneA = crane(A, .75); craneA.position.set(1.2, 0, -13); craneA.rotation.y = -.2; box(8, .6, 4, conc, 1.2, .3, -13, A);
    fire(A, -.6, .6, -12.2, 1.6); fire(A, 2.6, .6, -13.4, 1.3); fire(A, 1.0, .6, -11.4, 1.0);
    const gl = sph(4.5, glow(0xff7a3a, { transparent: true, opacity: .2 }), 1.2, 2.5, -14, A, 16);
    for (let i = 0; i < 2; i++) { const j = f35(A, .55); jetsA.push(j); }
    eA = eagleP(A, .78); eA.position.set(-1.55, 1.15, 4.6); eA.rotation.y = .35;
    tA = tocororo(A, .95); tA.position.set(1.55, 1.15, 4.6); tA.rotation.y = -.35;
    cordA = cord(A);
    anchor('eA', eA, 0, 3.3, 0); anchor('tA', tA, 0, 2.9, 0); anchor('portA', A, 1.2, 5, -13); }

  // ================= B. ATAQUE (x=500): astillero de noche, dique seco con barco, grúa, galpones; 2 F-35 y 32 bombas
  const B = grp(500, 0, 0, scene); let jetsB = [], bombsB = [], boomsB = [], craneB, firesB = [], seaB; {
    seaB = sea(B, 0x0f3346, -.2);
    const pad = box(26, .6, 14, conc, 0, .1, -2, B); const dock = box(10, .4, 4.4, toon(0x6a7280), -1, .42, 1.5, B);
    const hull = grp(-1, .8, 1.5, B); { box(8, 1.4, 2.6, toon(0x4a5a6e), 0, .7, 0, hull); mesh(new T.ConeGeometry(1.3, 1.8, 4), toon(0x4a5a6e), 4.6, .7, 0, hull).rotation.z = -Math.PI / 2; box(8, .35, 2.7, toon(0xb0352b), 0, .1, 0, hull); box(2.2, 1.3, 1.8, white, -2.2, 2.0, 0, hull); }
    craneB = crane(B, .85); craneB.position.set(-1, .4, 1.5);
    for (let i = 0; i < 3; i++) { const sh = grp(-8 + i * 7.5, .4, -6, B); box(5, 2.4, 3.4, toon([0xd9a441, 0x8fa8c0, 0xc97a5a][i]), 0, 1.2, 0, sh); const rf = box(5.3, .3, 3.8, grey2, 0, 2.55, 0, sh); }
    for (let i = 0; i < 10; i++) { const c = box(1.2, .8, .8, toon([0xe0342b, 0x1fb5a8, 0xf2b632, 0x2c4a9a][i % 4]), 5 + (i % 4) * 1.3, .8 + Math.floor(i / 4) * .8, 2.5, B); }
    const lamp = (x, z) => { cyl(.06, .06, 4, grey2, x, 2.4, z, B, 6); sph(.18, glow(0xffe08a), x, 4.4, z, B, 8); }; lamp(-9, 3); lamp(9, 3); lamp(0, -9);
    for (let i = 0; i < 2; i++) { const j = f35(B, 1.0); jetsB.push(j); }
    const bg = new T.CapsuleGeometry(.09, .35, 4, 8), bm = toon(0x3a4250);
    for (let i = 0; i < 32; i++) { const b = mesh(bg, bm, 0, 0, 0, B, false); b.userData = { k: i, tx: -9 + (i % 8) * 2.5 + ((i * 7) % 3) * .3, tz: -6 + Math.floor(i / 8) * 3.2 }; bombsB.push(b); boomsB.push(boom(B)); }
    for (const [x, z, s] of [[-7, -5, 1.2], [1, -6, 1.4], [7.5, -5, 1.0], [-3, 1.5, 1.1], [3, 2.2, .9], [-1, -2, 1.0]]) firesB.push(fire(B, x, .4, z, s));
    anchor('craneB', craneB, 0, 6, 0); anchor('dockB', B, -1, 2.5, 1.5); }

  // ================= C. VERSIONES (x=1000): mesa con dron y misil + "?", águila que señala, tocororo que dice NO; detrás un PUENTE que se parte entre dos islas
  const C = grp(1000, 0, 0, scene); let eC, tC, drC, msC, qC, noC, brL, brR; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0x2a9cc0), 0, -.1, -40, C); fl.rotation.x = -Math.PI / 2;
    const flr = box(12, .3, 6, toon(0xe8d6b0), 0, .15, 2, C);
    const tb = grp(0, 0, 2.2, C); box(3.2, .2, 1.6, toon(0xa06a3a), 0, 1.3, 0, tb); for (const [x, z] of [[-1.4, -.6], [1.4, -.6], [-1.4, .6], [1.4, .6]]) box(.15, 1.3, .15, toon(0x7a4a2a), x, .65, z, tb);
    drC = drone(tb, .55); drC.position.set(-.7, 1.6, 0); msC = missile(tb, .45); msC.position.set(.8, 1.95, 0); msC.rotation.z = .25;
    qC = plane(1.6, 1.6, ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 240px ${FF}`; x.lineWidth = 24; x.lineJoin = 'round'; x.strokeStyle = '#16202e'; x.strokeText('?', 128, 225); x.fillStyle = '#f2b632'; x.fillText('?', 128, 225); }), 0, 3.9, 2.2, C, { transparent: true });
    eC = eagleP(C, .8); eC.position.set(-2.6, .3, 2.6); eC.rotation.y = .5;
    tC = tocororo(C, .95); tC.position.set(2.6, .3, 2.6); tC.rotation.y = -.5;
    noC = plane(1.8, 1.1, word(360, 220, 'NO', '#ffffff', '#e0342b', 170, '#e0342b'), 2.0, 3.9, 2.8, C);
    // islas y puente
    const isl = (x, tex) => { const g = grp(x, 0, -5, C); mesh(new T.CylinderGeometry(2.2, 2.8, 1.2, 9), toon(0xf0d79a), 0, .3, 0, g); palm(g, x < 0 ? -1 : 1, -.6, 2.4, .8); flagOn(g, x < 0 ? .4 : -.4, .9, .6, tex, .9); return g; };
    isl(-5.4, FLU); isl(5.4, FLC);
    brL = grp(-3.3, 1.0, -5, C); brR = grp(3.3, 1.0, -5, C);
    for (const [g, q] of [[brL, 1], [brR, -1]]) { for (let i = 0; i < 8; i++) box(.36, .12, 1.4, toon(0xb07a45), q * (.2 + i * .41), 0, 0, g); for (const z of [-.7, .7]) box(3.4, .06, .06, toon(0x7a4a2a), q * 1.65, .5, z, g); }
    anchor('tableC', tb, 0, 2.3, 0); anchor('eC', eC, 0, 3.2, 0); anchor('tC', tC, 0, 2.9, 0); anchor('brC', C, 0, 1.6, -5); }

  // ================= D. 1961 (x=1500): playa al atardecer, lancha de desembarco encallada, almanaque que vuelve de 2026 a 1961
  const D = grp(1500, 0, 0, scene); let calD, pagesD = [], seaD, y61, y26; {
    seaD = sea(D, 0x2a7aa0, 0);
    const beach = mesh(new T.CylinderGeometry(14, 16, 1, 40, 1, false, 0, Math.PI), sand, 0, -.3, 3, D); beach.rotation.y = Math.PI / 2; beach.scale.set(1, 1, .7);
    const boat = grp(2.6, .1, -1.5, D); { box(3.6, 1.0, 1.8, toon(0x6b7a5a), 0, .5, 0, boat); box(.2, 1.3, 1.8, toon(0x5a6a4a), 1.9, .9, 0, boat).rotation.z = -.5; box(1.0, .6, 1.2, toon(0x5a6a4a), -1.2, 1.3, 0, boat); } boat.rotation.set(.12, -.5, .18);
    palm(D, -3.8, -.5, 3.6, 1); palm(D, -5.5, -2.5, 3.2, .9); palm(D, 5.5, -3, 3.4, .9);
    calD = grp(-1.2, 0, 2.4, D); { box(2.8, 3.0, .25, white, 0, 2.0, 0, calD); box(2.8, .6, .27, redM, 0, 3.3, 0, calD); for (const q of [-.8, .8]) cyl(.08, .08, .5, grey2, q, 3.65, 0, calD, 6); cyl(.07, .07, .6, grey2, 0, .3, 0, calD, 6);
      y61 = plane(2.5, 2.0, word(500, 400, '1961', null, '#e0342b', 250), 0, 1.75, .14, calD, { transparent: true }); y26 = plane(2.5, 2.0, word(500, 400, '2026', '#ffffff', '#16202e', 250), 0, 1.75, .15, calD, {});
      for (let i = 0; i < 6; i++) { const pg = grp(0, 3.0, .17 + (5 - i) * .005, calD); const pl = plane(2.5, 2.4, word(500, 480, String(2026 - i * 13), '#fff8ea', '#16202e', 230), 0, -1.2, 0, pg, {}); pagesD.push(pg); } }
    anchor('calD', calD, 0, 3.6, 0); anchor('boatD', boat, 0, 1.5, 0); }

  // ================= E. TELÉFONO (x=2000): águila en el escritorio con teléfono rojo y globos ¡BLA!; reloj que gira; tocororo con el tubo lejos
  const E = grp(2000, 0, 0, scene); let eE, tE, cordE, blasE = [], handH, handM, baseE; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0xe8d8c0), 0, 0, -40, E); fl.rotation.x = -Math.PI / 2; const wall = box(40, 20, .4, toon(0xf6ead6), 0, 10, -4, E);
    const split = box(.3, 20, .5, toon(0x16202e), 0, 10, -3.8, E);
    const desk = grp(-1.9, 0, 1, E); box(3.2, .2, 1.6, toon(0x8a5a35), 0, 1.5, 0, desk); box(3.0, 1.4, 1.4, toon(0x6a4428), 0, .75, -.05, desk); baseE = grp(.9, 1.6, .2, desk); box(.8, .3, .6, redM, 0, .15, 0, baseE); box(.5, .12, .5, toon(0xb0251e), 0, .35, .02, baseE);
    flagOn(E, -4.6, 0, -1.5, FLU, 1.0); flagOn(E, 4.0, 0, -1.5, FLC, 1.0);
    eE = eagleP(E, .85); eE.position.set(-2.0, 1.6, .5); eE.rotation.y = .3;
    const stool = grp(2.0, 0, 1.2, E); cyl(.6, .6, .2, toon(0x1fb5a8), 0, 1.0, 0, stool, 16); for (let i = 0; i < 3; i++) { const l = cyl(.05, .05, 1.0, grey2, Math.cos(i * 2.1) * .4, .5, Math.sin(i * 2.1) * .4, stool, 6); }
    tE = tocororo(E, .95); tE.position.set(2.0, 1.1, 1.2); tE.rotation.y = -.3;
    cordE = cord(E);
    const clk = grp(-1.8, 6.2, -3.7, E); { const f = cyl(1.2, 1.2, .2, white, 0, 0, 0, clk, 32); f.rotation.x = Math.PI / 2; const r = mesh(new T.TorusGeometry(1.2, .12, 8, 32), redM, 0, 0, 0, clk); for (let i = 0; i < 12; i++) box(.06, .2, .05, ink, Math.sin(i * .5236) * 1.0, Math.cos(i * .5236) * 1.0, .12, clk).rotation.z = -i * .5236; handH = grp(0, 0, .16, clk); box(.1, .6, .04, ink, 0, .3, 0, handH); handM = grp(0, 0, .2, clk); box(.07, .9, .04, redM, 0, .45, 0, handM); }
    for (let i = 0; i < 5; i++) { const b = plane(1.5, .9, word(300, 180, '¡BLA!', '#ffffff', '#e0342b', 110, '#16202e'), 0, 0, 0, E, {}); b.userData.k = i; blasE.push(b); }
    anchor('eE', eE, 0, 3.4, 0); anchor('tE', tE, 0, 3.0, 0); anchor('clkE', clk, 0, 1.5, 0); }

  // ================= F. MAPA (x=2500): América Latina desde arriba; Cuba, Argentina (apoyó), Brasil y México (condenaron) suben
  const F = grp(2500, 0, 0, scene); let ctryF = {}, pinsF = {}; {
    const seaF = mesh(new T.PlaneGeometry(400, 400), lam(0x1d4a6a), 0, -.3, 0, F); seaF.rotation.x = -Math.PI / 2;
    const SC = .27, MX = (lo) => (lo + 78) * SC, MZ = (la) => -(la - 0) * SC;
    const slab = (r, h, mt, ms, par) => { const s = new T.Shape(); const st = Math.max(1, Math.floor(r.length / 300)); r.filter((_, i) => i % st === 0).forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); const g = new T.ExtrudeGeometry(s, { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, 0, 0, par); };
    const HOT = { AR: 0, BR: 1, MX: 2, CU: 3 };
    for (const n of Object.keys(GEOL)) { if (n === 'FK') continue; const hot = n in HOT; const g = grp(0, -.3, 0, F); for (const r of GEOL[n]) if (r.length > 6) slab(r, .35, lam(0xcfc6b0), lam(0x8f866e), g); if (hot) { ctryF[n] = g; g.userData.mats = []; g.traverse((o) => { if (o.material) g.userData.mats.push(...[].concat(o.material)); }); } }
    const PIN = { AR: [-65, -36], BR: [-50, -10], MX: [-102, 23], CU: [-79, 21.8] };
    for (const [n, [lo, la]] of Object.entries(PIN)) { const g = grp(MX(lo), .2, MZ(la), F); const c = mesh(new T.ConeGeometry(.5, 1.4, 14), n === 'AR' ? toon(0x2fbf71) : n === 'CU' ? toon(0xf2b632) : redM, 0, 1.0, 0, g); c.rotation.x = Math.PI; sph(.55, n === 'AR' ? toon(0x2fbf71) : n === 'CU' ? toon(0xf2b632) : redM, 0, 1.9, 0, g, 14); pinsF[n] = g; anchor('p_' + n, F, MX(lo), 2.2, MZ(la)); }
    const bf = boom(F); bf.position.set(MX(-82.4), .4, MZ(23.1)); F.userData.bf = bf;
    anchor('mapF', F, MX(-78), 0, MZ(-12)); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const wpos = (o) => { const v = new T.Vector3(); o.updateWorldMatrix(true, false); o.getWorldPosition(v); return v; };
  const tAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3); u.h.rotation.y = (o.shake ? .5 * Math.sin(t * 16) * o.shake : 0) + (o.look || 0); u.h.rotation.x = o.down || 0; u.brows.forEach((b, i) => { b.rotation.z = (i ? -1 : 1) * (o.angry ? .45 : .15); }); u.wings[1].rotation.z = o.cross ? .9 : .15 * Math.sin(t * 2); u.wings[0].rotation.z = -(o.far ? 1.4 : .9); };
  const eAnimP = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3.3); u.h.rotation.y = (o.look || 0) + .08 * Math.sin(t * 1.7); u.h.rotation.z = .06 * Math.sin(t * 2.3); u.wR.rotation.z = o.talk ? 2.3 + .08 * Math.sin(t * 9) : 2.2; u.wL.rotation.z = o.point ? -1.8 : -.25 - (o.gest ? .5 * hop(t, 6) : 0); };
  const jetPath = (j, v, y, z, x0, x1, dur) => { const u = v / dur; j.visible = u > -.05 && u < 1.05; j.position.set(mix(x0, x1, u), y + .3 * Math.sin(u * 3), z); j.rotation.set(.25 * Math.sin(u * 6), x1 < x0 ? Math.PI : 0, 0); j.userData.fl.scale.set(1, 1 + .3 * Math.sin(v * 40), 1); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    sun.intensity = id === 1 ? .6 : id === 0 ? 1.2 : 2.3;
    if (A.visible) { seaWave(seaA, t); beamA.rotation.y = t * 1.2; fires.forEach((f) => { if (f.parent === A) fireAnim(f, t, 1); });
      jetsA.forEach((j, i) => jetPath(j, ((t + 0.6 - i * .35) % 7), 8.5 - i * .6, -8 - i * 1.5, 14, -14, 2.8));
      const e6 = t > P.e6; eAnimP(eA, t, { talk: 1, gest: 1, look: .2 }); tAnim(tA, t, { far: !e6 || true, angry: 1, look: -.2, cross: 1 });
      cordA.userData.set(wpos(eA.userData.ph), wpos(tA.userData.ph), .9, t); }
    if (B.visible) { seaWave(seaB, t);
      jetsB.forEach((j, i) => jetPath(j, t - P.jet - i * .25, 7.0 + i * .5, -1.5 - i * 2.2, 14, -14, 4.0));
      bombsB.forEach((b, i) => { const u = b.userData, rel = P.drop + i * .045, v = t - rel, tf = .55; const sx0 = mix(14, -14, (rel - P.jet) / 4.0); b.visible = v > 0 && v < tf; if (b.visible) { const k = v / tf; b.position.set(mix(sx0, u.tx, k), mix(7.0, .4, k * k), mix(-1.5, u.tz, k)); b.rotation.z = -Math.PI / 2 * (1 - k); } boomAnim(boomsB[i], v - tf, .9); boomsB[i].position.set(u.tx, .6, u.tz); });
      const cv = t - P.crane; craneB.rotation.z = cv > 0 ? -1.35 * eout(cv / .7) + .06 * land(cv - .7) : .01 * Math.sin(t * 3);
      firesB.forEach((f, i) => fireAnim(f, t, cl((t - P.drop - .6 - i * .2) * 3))); }
    if (C.visible) { drC.userData.rot.forEach((r, i) => { r.rotation.y = t * 30 + i; }); pop(drC, t - P.drone, .55); drC.position.y = 1.6 + .12 * Math.sin(t * 4); pop(msC, t - P.mis, .45);
      pop(qC, t - P.q, 1); qC.position.y = 3.9 + .12 * hop(t, 4); qC.visible = qC.visible && t < P.snap + .3;
      eAnimP(eC, t, { point: 1, look: .4 }); const nv = t - P.no; tAnim(tC, t, { shake: nv > 0 && nv < 1.2 ? 1 : 0, angry: nv > 0 ? 1 : 0, look: -.3 }); pop(noC, nv, 1); noC.visible = noC.visible && t < P.snap + .3;
      const sv = t - P.snap; const k = sv > 0 ? eout(sv / .8) : 0; brL.rotation.z = -1.2 * k; brR.rotation.z = 1.2 * k; brL.position.y = 1.0 - (sv > .3 ? 1.5 * eout((sv - .3) / .8) : 0); brR.position.y = brL.position.y; }
    if (D.visible) { seaWave(seaD, t); const fv = t - P.flip, n = pagesD.length; pagesD.forEach((pg, i) => { const a = P.flip + i * ((P.y61 - P.flip) / n); const v = t - a; pg.rotation.x = v > 0 ? -Math.PI / 2 * eout(v / .12) : 0; pg.visible = v < .12; }); y26.visible = t < P.flip; y61.visible = t > P.flip; pop(y61, t - P.y61, 1, 10, 4); y61.visible = t > P.y61; calD.rotation.z = .04 * Math.sin(t * 3) + (t > P.y61 ? .12 * land(t - P.y61) : 0); }
    if (E.visible) { eAnimP(eE, t, { talk: 1, gest: 1, look: .25 }); tAnim(tE, t, { far: 1, angry: t > P.com ? 1 : 0, look: -.25 });
      cordE.userData.set(wpos(eE.userData.ph), wpos(tE.userData.ph), .8, t);
      blasE.forEach((b) => { const k = b.userData.k, v = ((t - P.bla) * .9 + k * .2) % 1; b.visible = t > P.bla + k * .15; b.position.set(-1.6 + .9 * Math.sin(k * 2.1) + v * .6, 3.9 + v * 2.2, .8); b.scale.setScalar(.6 + .5 * eout(v * 4) - .3 * v); b.rotation.z = .15 * Math.sin(k * 3); });
      const sp = t > P.toda ? (t - P.toda) * 9 : 0; handM.rotation.z = -(t * .3 + sp * 1.0); handH.rotation.z = -(t * .05 + sp * .09); }
    if (F.visible) { const L = { CU: P.cu, AR: P.ar, BR: P.br, MX: P.mx }; for (const [n, a] of Object.entries(L)) { const v = t - a, g = ctryF[n]; g.position.y = -.3 + (v > 0 ? .9 * eout(v / .35) + .15 * land(v - .35) : 0); const c = n === 'AR' ? [0x2fbf71, 0x1f8a4f] : n === 'CU' ? [0xf2b632, 0xb07a1a] : [0xe0342b, 0x9a2420]; g.userData.mats.forEach((m, j) => m.color.setHex(v > 0 ? c[j % 2] : (j % 2 ? 0x8f866e : 0xcfc6b0))); pop(pinsF[n], v - .2, 1); pinsF[n].position.y = 1.0 + (v > 0 ? .2 * hop(t, 3) : 0); }
      const bv = ((t - P.cu) % 1.6); boomAnim(F.userData.bf, t > P.cu ? bv : -1, 1.2); }
  } };
}
