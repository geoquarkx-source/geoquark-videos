// "Un año sin Maduro", PARTE 1 (reel 01/01/2027). Seis decorados (x = 0/500/.../2500). Esquemas de juguete, personajes inventados (aves), nada a escala.
//  GANCHO Caracas al amanecer con el Ávila: helicóptero de EE.UU. que se lleva una JAULA con un muñeco con banda; abajo, un turpial con banda en la silla presidencial (0)
//  3 DE ENERO Caracas de noche: cerros con ranchos, 3 helicópteros, explosiones y reflectores (500)
//  NUEVA YORK celda con rejas y skyline + globo ¡INOCENTE! / tribunal con martillo y almanaque que llega a JUN 2027 (1000)
//  JURA turpial con banda que jura sobre un libro / EMBAJADA de EE.UU. con puerta que se abre, bandera que sube y águila que le da la mano (1500)
//  CONSTITUCIÓN libro gigante, reloj de arena 90 + 90, almanaque JULIO con X, urna con candado y telarañas y "?" (2000)
//  POSTURAS gobierno (turpial con banda) y oposición (turpial con gorra blanca) con carteles y una urna en el medio que salta (2500)
// Reusables nuevos: helo() helicóptero de juguete, cage() jaula colgante con muñeco, turpial() (ave nacional de Venezuela, opción banda/gorra), chair() silla presidencial, urn() urna con candado, hourglass(), book().
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), mix = (a, b, u) => a + (b - a) * u, eout = (x) => 1 - (1 - cl(x)) ** 3, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.6, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const white = toon(0xffffff), cre = toon(0xfff1de), ink = toon(0x1a1626), dark = toon(0x2a2836), grey = toon(0xb7bfca), grey2 = toon(0x5f6876), conc = toon(0xd9cfc2), yel = toon(0xffcc1a), red = toon(0xd8283a), blu = toon(0x1f3f9a), org = toon(0xff8a1a), grn = toon(0x2f9a5a), grn2 = toon(0x24784a), wood = toon(0x9a6238), wood2 = toon(0x6e4226), gold = toon(0xe8b53a), plum = toon(0x5a2c5e), kraft = toon(0xd9b27a);
  const glow = (c, o = {}) => basic({ color: c, ...o });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1, h = 2.6) => { const g = grp(x, y, z, par); cyl(.05, .05, h, white, 0, h / 2, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, h - .5, 0, g); g.userData.h = h; g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLU = ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#d23a3a'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 115, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.arc(14 + i * 22, 14 + j * 23, 4.5, 0, 7); x.fill(); } });
  const FLV = ctex(270, 180, (x) => { x.fillStyle = '#ffcc1a'; x.fillRect(0, 0, 270, 60); x.fillStyle = '#1f3f9a'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#d8283a'; x.fillRect(0, 120, 270, 60); x.fillStyle = '#fff'; for (let i = 0; i < 8; i++) { const a = Math.PI * (1.15 + i * .1); const cx = 135 + 62 * Math.cos(a), cy = 118 + 62 * Math.sin(a); x.beginPath(); for (let k = 0; k < 10; k++) { const rr = k % 2 ? 2.6 : 6.4, b = -Math.PI / 2 + k * Math.PI / 5; x.lineTo(cx + rr * Math.cos(b), cy + rr * Math.sin(b)); } x.fill(); } });
  const sashT = ctex(64, 192, (x) => { x.fillStyle = '#ffcc1a'; x.fillRect(0, 0, 22, 192); x.fillStyle = '#1f3f9a'; x.fillRect(21, 0, 22, 192); x.fillStyle = '#d8283a'; x.fillRect(42, 0, 22, 192); });
  const stars = (par, n, R, y0 = 10) => { const g = new T.BufferGeometry(), a = []; for (let i = 0; i < n; i++) { const th = (i * 2.399) % 6.283, ph = .15 + ((i * .618) % 1) * 1.2; a.push(R * Math.cos(th) * Math.cos(ph), y0 + R * Math.sin(ph), R * Math.sin(th) * Math.cos(ph) - 20); } g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); const s = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: .5, sizeAttenuation: true })); par.add(s); return s; };
  const floor = (par, c, r = 300) => { const f = mesh(new T.PlaneGeometry(r, r), lam(c), 0, 0, -40, par); f.rotation.x = -Math.PI / 2; return f; };
  // cerro con ranchos de colores (Caracas)
  const ranchos = (par, n, cx, cz, R, H, lit) => { const cols = [0xf7a8b8, 0x8fd3c8, 0xf6d37a, 0xa9c8f0, 0xf0a06a, 0xc9a8e8, 0xffffff, 0xff8a6a]; const out = []; for (let i = 0; i < n; i++) { const a = (i * 2.399) % 3.0 - 1.5, rr = R * (.2 + ((i * .37) % 1) * .75); const x = cx + Math.sin(a) * rr * 1.6, z = cz + Math.cos(a) * rr * .5 + 2, y = H * (1 - rr / R) * .9; const c = cols[i % cols.length]; const tex = ctex(32, 32, (q) => { q.fillStyle = '#' + c.toString(16).padStart(6, '0'); q.fillRect(0, 0, 32, 32); q.fillStyle = lit && (i % 3) ? '#ffe08a' : '#3a3050'; q.fillRect(8, 9, 8, 8); q.fillRect(19, 9, 6, 8); }); const m = box(1, .8, .9, [toon(c), toon(c), toon(0xb05a4a), toon(c), toon(0xffffff, { map: tex }), toon(c)], x, y + .4, z, par); out.push(m); } return out; };
  const hill = (par, x, z, r, h, c) => { const m = mesh(new T.ConeGeometry(r, h, 9, 1), toon(c), x, h / 2 - .2, z, par); m.scale.set(1.6, 1, .6); return m; };

  // ---- helicóptero de juguete (mira a +x): cabina gris, cola, rotor grande, rotor de cola, patines
  function helo(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const b = toon(0x59636e), b2 = toon(0x434b55);
    const body = sph(1, b, 0, 0, 0, g, 20); body.scale.set(1.6, .95, .95); const win = sph(.62, toon(0x9fe8ff), .95, .15, 0, g, 16); win.scale.set(1, .8, .9);
    const tail = cyl(.14, .32, 3.2, b2, -2.6, .25, 0, g, 10); tail.rotation.z = Math.PI / 2 - .08; const fin = box(.5, .9, .08, b, -4.1, .65, 0, g); fin.rotation.z = -.3;
    const tr = grp(-4.15, .7, .12, g); for (let i = 0; i < 2; i++) { const bl = box(.08, .9, .04, dark, 0, 0, 0, tr); bl.rotation.z = i * Math.PI / 2; }
    cyl(.1, .1, .35, dark, 0, 1.05, 0, g, 8); const rot = grp(0, 1.25, 0, g); for (let i = 0; i < 4; i++) { const bl = box(5.2, .05, .26, dark, 0, 0, 0, rot); bl.rotation.y = i * Math.PI / 4 * 2; }
    const disc = mesh(new T.CircleGeometry(2.7, 32), glow(0xffffff, { transparent: true, opacity: .12, side: T.DoubleSide }), 0, 1.26, 0, g, false); disc.rotation.x = -Math.PI / 2;
    for (const q of [-1, 1]) { box(2.6, .08, .1, dark, .1, -1.15, q * .6, g); for (const xx of [-.6, .7]) { const l = box(.07, .45, .07, dark, xx, -.9, q * .55, g); l.rotation.x = q * .25; } }
    const st = plane(.8, .5, FLU, -1.3, .3, .5, g); st.rotation.y = 0;
    const lamp = sph(.12, glow(0xff3a3a), -.9, -.9, 0, g, 8);
    g.userData = { rot, tr, lamp }; return g; }
  // ---- jaula colgante con un muñeco con banda presidencial (personaje genérico, sin rasgos)
  function cage(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const m = toon(0x3a3f4a);
    cyl(.95, .95, .12, m, 0, 0, 0, g, 24); cyl(.95, .95, .12, m, 0, 2.2, 0, g, 24); mesh(new T.ConeGeometry(.95, .5, 24), m, 0, 2.5, 0, g); cyl(.08, .08, .25, m, 0, 2.85, 0, g, 6);
    for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; cyl(.035, .035, 2.2, m, Math.cos(a) * .92, 1.1, Math.sin(a) * .92, g, 6); }
    const f = grp(0, .06, 0, g); const bd = mesh(new T.CapsuleGeometry(.38, .6, 6, 14), toon(0x4a4f6a), 0, .75, 0, f); sph(.32, toon(0xd9a57a), 0, 1.6, 0, f, 16); const hair = sph(.33, ink, 0, 1.7, -.04, f, 14); hair.scale.set(1, .6, 1);
    for (const q of [-1, 1]) sph(.05, ink, q * .11, 1.62, .28, f, 8);
    const sa = mesh(new T.CylinderGeometry(.42, .42, .22, 20, 1, true), basic({ map: sashT, side: T.DoubleSide }), 0, .85, 0, f, false); sa.rotation.z = .6;
    for (const q of [-1, 1]) { const ar = mesh(new T.CapsuleGeometry(.1, .45, 4, 8), toon(0x4a4f6a), q * .47, .95, 0, f); ar.rotation.z = q * .25; }
    g.userData = { f }; return g; }
  // ---- turpial (ave nacional de Venezuela), de frente (+z). banda = banda tricolor; cap = gorra blanca (oposición)
  function turpial(par, s = 1, o = {}) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const OR = toon(0xff8f1f), BK = toon(0x16131c);
    const body = sph(.6, OR, 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const bib = sph(.35, BK, 0, 1.55, .32, b, 16); bib.scale.set(1, .8, .5);
    const h = grp(0, 2.0, .05, b); sph(.44, BK, 0, 0, 0, h, 20); const nape = sph(.3, OR, 0, -.15, -.22, h, 14); u.h = h;
    const bk = mesh(new T.ConeGeometry(.1, .42, 10), toon(0x9aa3b5), 0, -.06, .52, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.15, toon(0x3a7aff), 0, 0, -.02, e, 12); sph(.11, white, 0, 0, .02, e, 12); sph(.06, ink, 0, 0, .1, e, 10); u.eyes.push(e); const br = box(.2, .045, .045, white, q * .19, .26, .4, h); br.rotation.z = q * .3; u.brows.push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, BK, 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); box(.06, .3, .34, white, q * .12, -.35, .1, w); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x5a6070), 0, -.25, 0, l, 6); u.legs.push(l); }
    const tl = grp(0, .8, -.45, b); for (const q of [-1, 0, 1]) { const f = box(.18, .06, 1.0, BK, q * .14, 0, -.5, tl); f.rotation.y = q * .15; } tl.rotation.x = .9;
    if (o.banda) { const sa = mesh(new T.CylinderGeometry(.66, .66, .26, 24, 1, true), basic({ map: sashT, side: T.DoubleSide }), 0, 1.15, 0, b, false); sa.rotation.z = .55; sa.scale.set(1, 1, .92); }
    if (o.cap) { const c = sph(.46, white, 0, .12, 0, h, 18); c.scale.set(1, .5, 1); const v = box(.5, .05, .4, white, 0, .1, .4, h); }
    u.b = b; g.userData = u; return g;
  }
  // ---- águila de EE.UU. de frente (+z)
  function eagle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22), b = grp(0, 0, 0, g);
    const body = sph(.8, bd, 0, 1.25, 0, b, 18); body.scale.set(1, 1.15, .85);
    const h = grp(0, 2.35, .05, b); sph(.5, white, 0, 0, 0, h, 18); const bk = mesh(new T.ConeGeometry(.15, .5, 10), yel, 0, -.08, .55, h); bk.rotation.x = Math.PI / 2;
    for (const q of [-1, 1]) { const e = grp(q * .2, .1, .4, h); sph(.11, white, 0, 0, 0, e, 10); sph(.06, ink, 0, 0, .07, e, 8); box(.22, .05, .05, ink, q * .2, .26, .44, h).rotation.z = q * -.25; }
    const wL = grp(-.75, 1.7, 0, b), wR = grp(.75, 1.7, 0, b); for (const [w, q] of [[wL, -1], [wR, 1]]) { const m = sph(.5, bd, q * .15, -.45, 0, w, 14); m.scale.set(.4, 1.2, .7); sph(.2, white, q * .22, -1.0, 0, w, 10); }
    for (const q of [-1, 1]) cyl(.06, .06, .5, yel, q * .3, .25, 0, g, 6);
    g.userData = { b, h, wL, wR }; return g; }
  // ---- silla presidencial roja con respaldo alto y borde dorado
  function chair(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const rm = toon(0xb81f33); box(1.8, .35, 1.5, rm, 0, .9, 0, g); box(1.9, .12, 1.6, gold, 0, .72, 0, g); box(1.8, 2.6, .3, rm, 0, 2.3, -.65, g); box(1.95, .2, .36, gold, 0, 3.65, -.65, g); sph(.22, gold, 0, 3.85, -.65, g, 12);
    for (const [x, z] of [[-.75, -.6], [.75, -.6], [-.75, .6], [.75, .6]]) cyl(.08, .06, .75, gold, x, .37, z, g, 8); for (const q of [-1, 1]) box(.2, .5, 1.3, rm, q * .9, 1.35, 0, g); return g; }
  // ---- urna con la palabra ELECCIONES, candado y telarañas
  function urn(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bx = box(2.0, 1.8, 1.6, [toon(0xeaf4ff), toon(0xeaf4ff), toon(0xeaf4ff), toon(0xeaf4ff), toon(0xffffff, { map: word(400, 360, ['URNA', 'ELECCIONES'], '#eaf4ff', '#1f3f9a', 90) }), toon(0xeaf4ff)], 0, .9, 0, g); box(.9, .06, .12, ink, 0, 1.82, 0, g);
    const lk = grp(0, 1.0, .85, g); box(.55, .45, .2, gold, 0, 0, 0, lk); const sh = mesh(new T.TorusGeometry(.18, .05, 8, 16, Math.PI), grey2, 0, .22, 0, lk); sph(.05, ink, 0, 0, .11, lk, 8);
    const web = plane(1.1, 1.1, ctex(256, 256, (x) => { x.strokeStyle = 'rgba(255,255,255,.9)'; x.lineWidth = 3; for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI / 2; x.beginPath(); x.moveTo(0, 0); x.lineTo(256 * Math.cos(a), 256 * Math.sin(a)); x.stroke(); } for (let r = 40; r < 256; r += 45) { x.beginPath(); x.arc(0, 0, r, 0, Math.PI / 2); x.stroke(); } }), -.5, 1.35, .81, g, { transparent: true });
    g.userData = { lk, web }; return g; }
  // ---- reloj de arena
  function hourglass(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(1.6, .2, 1.6, wood, 0, .1, 0, g); box(1.6, .2, 1.6, wood, 0, 3.1, 0, g); for (const [x, z] of [[-.65, -.65], [.65, -.65], [-.65, .65], [.65, .65]]) cyl(.07, .07, 2.9, wood2, x, 1.6, z, g, 8);
    const gl = lam(0xbfeaff, { transparent: true, opacity: .35 }); mesh(new T.ConeGeometry(.6, 1.35, 20, 1, true), gl, 0, .9, 0, g, false).rotation.x = Math.PI; mesh(new T.ConeGeometry(.6, 1.35, 20, 1, true), gl, 0, 2.3, 0, g, false);
    const top = mesh(new T.ConeGeometry(.5, 1.0, 20), toon(0xf2c46a), 0, 2.2, 0, g); top.rotation.x = Math.PI; const bot = mesh(new T.ConeGeometry(.55, 1.0, 20), toon(0xf2c46a), 0, .72, 0, g); const str = cyl(.03, .03, 1.2, toon(0xf2c46a), 0, 1.3, 0, g, 6);
    g.userData = { top, bot, str }; return g; }
  // ---- libro gigante abierto
  function book(par, s = 1, title = 'CONSTITUCIÓN') { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const pg = ctex(512, 640, (x) => { x.fillStyle = '#fff8ea'; x.fillRect(0, 0, 512, 640); x.fillStyle = '#1f3f9a'; x.font = `400 64px ${FF}`; x.textAlign = 'center'; x.fillText('ART. 234', 256, 110); x.fillStyle = '#b9ae98'; for (let i = 0; i < 11; i++) x.fillRect(50, 170 + i * 40, 412 - (i % 3) * 60, 14); x.fillStyle = '#d8283a'; x.font = `400 110px ${FF}`; x.fillText('90 DÍAS', 256, 600); });
    const cv = ctex(512, 640, (x) => { x.fillStyle = '#1f3f9a'; x.fillRect(0, 0, 512, 640); x.fillStyle = '#ffcc1a'; x.font = `400 70px ${FF}`; x.textAlign = 'center'; x.fillText(title, 256, 330); });
    const L = grp(0, 0, 0, g), R = grp(0, 0, 0, g); box(2.4, 3.0, .12, toon(0x1f3f9a), -1.2, 0, -.06, L); plane(2.3, 2.9, cv, -1.2, 0, .01, L); box(2.4, 3.0, .12, toon(0x1f3f9a), 1.2, 0, -.06, R); plane(2.3, 2.9, pg, 1.2, 0, .01, R); L.rotation.y = .25; R.rotation.y = -.25;
    g.userData = { L, R }; return g; }
  // ---- almanaque de pie con hojas que pasan (texturas apiladas: la de adelante es la primera)
  function calendar(par, labels, s = 1, head = '#d8283a') { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.6, 3.0, .25, white, 0, 2.0, 0, g); box(2.6, .6, .27, toon(parseInt(head.slice(1), 16)), 0, 3.3, 0, g); for (const q of [-.8, .8]) cyl(.08, .08, .5, grey2, q, 3.65, 0, g, 6); cyl(.07, .07, .6, grey2, 0, .3, 0, g, 6);
    const pages = labels.map((l, i) => { const pg = grp(0, 3.0, .14 + (labels.length - i) * .006, g); plane(2.4, 2.4, word(480, 480, l, '#fff8ea', '#1a1626', l.length > 1 ? 130 : 160), 0, -1.2, 0, pg, {}); return pg; });
    g.userData = { pages }; return g; }
  // ---- cartel de mano con texto (palo + tabla)
  const sign = (par, txt, bg, fg, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.06, .06, 2.2, wood2, 0, 1.1, 0, g, 8); box(2.6, 1.3, .1, toon(parseInt(bg.slice(1), 16)), 0, 2.6, 0, g); plane(2.5, 1.2, word(500, 240, txt, bg, fg, 80), 0, 2.6, .06, g, {}); return g; };
  const booms = [], boom = (par) => { const g = grp(0, 0, 0, par); const a = sph(1, glow(0xffb03a, { transparent: true, opacity: .9 }), 0, 0, 0, g, 14); const b = sph(.6, glow(0xfff2b0, { transparent: true, opacity: .95 }), 0, 0, 0, g, 12); const r = mesh(new T.TorusGeometry(1, .08, 6, 30), glow(0xffe08a, { transparent: true, opacity: .8 }), 0, .1, 0, g, false); r.rotation.x = Math.PI / 2; g.userData = { a, b, r }; g.visible = false; booms.push(g); return g; };
  const boomAnim = (g, v, s = 1) => { const u = g.userData; g.visible = v > 0 && v < .9; if (!g.visible) return; const k = eout(v / .5); u.a.scale.setScalar(s * (.3 + 1.6 * k)); u.a.material.opacity = .9 * (1 - v / .9); u.b.scale.setScalar(s * (.2 + 1.0 * k)); u.b.material.opacity = .95 * Math.max(0, 1 - v / .6); u.r.scale.setScalar(s * (.5 + 3 * k)); u.r.material.opacity = .8 * (1 - v / .9); };

  const SK = [skT('#3a1e58', '#c2506a', '#ffb45a'), skT('#070b16', '#121c34', '#2e2440'), skT('#1c2a4a', '#3a5a8a', '#f0b27a'), skT('#7ac8f0', '#bfe6f6', '#fff2d8'), skT('#f4e2c0', '#f8ecd6', '#fff8ea'), skT('#4a2c6a', '#e0785a', '#ffd08a')];
  scene.add(new T.HemisphereLight(0xf3ecff, 0x8a7a6a, 1.35)); const sun = new T.DirectionalLight(0xffe6cf, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);

  // ================= A. GANCHO / CIERRE (x=0): Caracas al amanecer, el Ávila; helicóptero con jaula; turpial en la silla
  const A = grp(0, 0, 0, scene); let heA, cgA, cabA, tA, chA, glA; {
    floor(A, 0xd9b48a); const plaza = box(14, .3, 6, conc, 0, .15, 2, A); for (let i = 0; i < 7; i++) box(1.9, .02, 5.8, toon(i % 2 ? 0xe9dccb : 0xcdbfad), -6 + i * 2, .31, 2, A);
    hill(A, -4, -30, 16, 14, 0x3f8a5a); hill(A, 12, -34, 14, 11, 0x357a4e); hill(A, -16, -26, 10, 8, 0x4a9a62);
    ranchos(A, 26, -9, -14, 7, 4, false); ranchos(A, 20, 9, -16, 6, 3.5, false);
    flagOn(A, -4.6, .3, 1.0, FLV, 1.1, 3.4);
    chA = chair(A, .9); chA.position.set(2.0, .3, 2.2); chA.rotation.y = -.3;
    tA = turpial(chA, 1.05, { banda: 1 }); tA.position.set(0, 1.05, .1);
    glA = mesh(new T.RingGeometry(1.3, 1.6, 32), glow(0xffcc1a, { transparent: true, opacity: .0, side: T.DoubleSide }), 2.0, 2.9, 1.9, A, false);
    heA = helo(A, .78); cgA = cage(A, .78); cabA = mesh(new T.CylinderGeometry(.03, .03, 1, 6), dark, 0, 0, 0, A, false);
    anchor('heA', heA, 0, 1.4, 0); anchor('cgA', cgA, 0, 1.2, 0); anchor('tA', tA, 0, 2.8, 0); }

  // ================= B. 3 DE ENERO (x=500): Caracas de noche, cerros con ranchos iluminados, 3 helicópteros, explosiones, reflectores
  const B = grp(500, 0, 0, scene); let helB = [], boomsB = [], beamsB = []; {
    floor(B, 0x1c2230); stars(B, 300, 110, 5);
    hill(B, -6, -16, 10, 8, 0x1f3a34); hill(B, 7, -18, 11, 9, 0x1a322e); hill(B, 0, -24, 14, 12, 0x17302c);
    ranchos(B, 30, -6, -12, 7, 5, true); ranchos(B, 30, 7, -14, 7, 5.5, true);
    for (let i = 0; i < 3; i++) { const h = helo(B, 1.0); helB.push(h); }
    for (let i = 0; i < 6; i++) { const b = boom(B); b.position.set(-8 + i * 3.2, 2 + (i % 2) * 1.5, -11 - (i % 3)); boomsB.push(b); }
    for (let i = 0; i < 3; i++) { const bm = mesh(new T.ConeGeometry(1.6, 16, 16, 1, true), glow(0xfff2b0, { transparent: true, opacity: .16, side: T.DoubleSide }), -6 + i * 6, 0, -8, B, false); bm.geometry.translate(0, 8, 0); beamsB.push(bm); }
    anchor('ccsB', B, 0, 4, -12); }

  // ================= C. NUEVA YORK (x=1000): celda con rejas y skyline / tribunal (x+8) con martillo y almanaque
  const C = grp(1000, 0, 0, scene); let cgC, bubC, gavC, calC; {
    floor(C, 0x6a6f80); const wall = box(40, 14, .4, toon(0xcfd3dc), 0, 7, -3, C);
    // ventana con skyline
    const win = grp(0, 4.6, -2.75, C); box(4.2, 2.8, .1, toon(0x2a3a5a), 0, 0, 0, win); plane(4.0, 2.6, ctex(400, 260, (x) => { const g = x.createLinearGradient(0, 0, 0, 260); g.addColorStop(0, '#3a5a9a'); g.addColorStop(1, '#f0b27a'); x.fillStyle = g; x.fillRect(0, 0, 400, 260); for (let i = 0; i < 16; i++) { const w = 18 + (i * 7) % 20, h = 60 + (i * 53) % 150; x.fillStyle = i % 2 ? '#22304a' : '#2c3c5c'; x.fillRect(i * 25, 260 - h, w, h); x.fillStyle = '#ffe08a'; for (let k = 0; k < h / 18; k++) if ((i + k) % 3) x.fillRect(i * 25 + 4, 260 - h + 8 + k * 18, 4, 6); } x.fillStyle = '#22304a'; x.fillRect(300, 40, 14, 220); x.beginPath(); x.moveTo(296, 40); x.lineTo(307, 5); x.lineTo(318, 40); x.fill(); }), 0, 0, .07, win); for (const q of [-1, 0, 1]) box(.08, 2.7, .12, toon(0xeaeaea), q * 1.4, 0, .1, win);
    const bench = box(3, .5, 1, wood, 0, .45, -1.9, C);
    cgC = cage(C, 1.0); cgC.position.set(0, 0, -.4); cgC.userData.f.position.set(0, .06, 0);
    for (let i = 0; i < 11; i++) cyl(.06, .06, 5, toon(0x3a3f4a), -3 + i * .6, 2.5, 1.6, C, 8); box(6.6, .2, .2, toon(0x3a3f4a), 0, 5, 1.6, C); box(6.6, .2, .2, toon(0x3a3f4a), 0, .1, 1.6, C);
    bubC = plane(2.3, 1.0, word(560, 240, '¡INOCENTE!', '#ffffff', '#1f3f9a', 120, '#1a1626'), 1.0, 3.4, 2.0, C);
    // tribunal
    const T0 = grp(8, 0, 0, C); box(5, 2.2, 1.6, wood, 0, 1.1, -1.2, T0); box(5.2, .2, 1.8, wood2, 0, 2.25, -1.2, T0); plane(1.6, 1.6, ctex(256, 256, (x) => { x.fillStyle = '#e8b53a'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.fillStyle = '#6e4226'; x.font = `400 60px ${FF}`; x.textAlign = 'center'; x.fillText('TRIBUNAL', 128, 118); x.fillText('NUEVA YORK', 128, 178); }), 0, 1.2, -.38, T0, { transparent: true });
    gavC = grp(-1.2, 2.4, -.8, T0); { const hd = cyl(.22, .22, .7, wood2, 0, 0, 0, gavC, 14); hd.rotation.z = Math.PI / 2; const hn = cyl(.06, .06, 1.2, wood, .0, -.0, .6, gavC, 8); hn.rotation.x = Math.PI / 2; } cyl(.35, .35, .12, wood2, -1.2, 2.36, -.8, T0, 16);
    calC = calendar(T0, ['ENE 2026', 'ABR 2026', 'JUL 2026', 'OCT 2026', 'ENE 2027', 'JUN 2027'], .75); calC.position.set(1.4, 2.35, -1.0);
    anchor('cgC', cgC, 0, 2.6, 0); anchor('calC', calC, 0, 3.6, 0); anchor('gavC', gavC, 0, 0, 0); }

  // ================= D. JURA (x=1500) y EMBAJADA (x+9)
  const D = grp(1500, 0, 0, scene); let tD, bkD, eD, tD2, doorD, flD, conf = []; {
    floor(D, 0xbfd8a8); const stage = box(8, .4, 5, toon(0xb81f33), 0, .2, 0, D);
    flagOn(D, -3, .4, -1.5, FLV, 1.2, 3.6); flagOn(D, 2.6, .4, -1.5, FLV, 1.2, 3.6);
    const pod = grp(.9, .4, .6, D); box(1.0, 1.5, .8, wood, 0, .75, 0, pod); box(1.2, .12, 1.0, wood2, 0, 1.55, 0, pod); bkD = box(.8, .14, .6, toon(0x1f3f9a), 0, 1.68, 0, pod);
    tD = turpial(D, 1.1, { banda: 1 }); tD.position.set(-.4, .4, .9); tD.rotation.y = .3;
    // embajada: edificio blanco con columnas, escalones, puerta doble, mástil con bandera que sube
    const E0 = grp(9, 0, -1, D); box(9, 4.5, 3, white, 0, 2.25, -1.5, E0); mesh(new T.ConeGeometry(5.6, 1.4, 4), cre, 0, 5.2, -1.2, E0).scale.set(1.15, 1, .4); for (let i = 0; i < 6; i++) cyl(.25, .28, 3.6, cre, -3.5 + i * 1.4, 2.2, .3, E0, 14); box(9.4, .35, 1.6, conc, 0, .2, .6, E0); box(9.4, .35, 1.2, conc, 0, .5, .3, E0);
    plane(4.4, .7, word(700, 110, 'EMBAJADA DE EE.UU.', '#ffffff', '#1f3f9a', 80), 0, 4.4, .6, E0);
    const dL = grp(-.75, .7, .05, E0), dR = grp(.75, .7, .05, E0); box(.74, 2.6, .12, toon(0x6e4226), .37, 1.3, 0, dL); box(.74, 2.6, .12, toon(0x6e4226), -.37, 1.3, 0, dR); box(1.6, 2.7, .05, toon(0xffe08a), 0, 2.05, -.05, E0); doorD = [dL, dR];
    flD = flagOn(E0, 4.2, 0, 1.2, FLU, 1.2, 5.0);
    eD = eagle(E0, .85); eD.position.set(-1.4, .7, 1.4); eD.rotation.y = .4; tD2 = turpial(E0, .95, { banda: 1 }); tD2.position.set(1.3, .7, 1.4); tD2.rotation.y = -.4;
    for (let i = 0; i < 40; i++) { const c = box(.14, .02, .22, toon([0xffcc1a, 0x1f3f9a, 0xd8283a, 0xffffff][i % 4]), 0, 0, 0, E0); c.userData.k = i; conf.push(c); }
    anchor('tD', tD, 0, 2.9, 0); anchor('embD', E0, 0, 5, 0); anchor('eD', eD, 0, 3.0, 0); }

  // ================= E. CONSTITUCIÓN (x=2000): libro, reloj de arena, almanaque JULIO con X, urna con candado
  const E = grp(2000, 0, 0, scene); let bkE, hgE, calE, xE, urE, qE = []; {
    floor(E, 0xe8d8b8); box(30, .3, 6, toon(0xd9c39a), 4, .15, 0, E);
    bkE = book(E, 1.0); bkE.position.set(0, 2.2, -.3); bkE.rotation.x = -.15;
    hgE = hourglass(E, .8); hgE.position.set(-2.9, .3, .9);
    calE = calendar(E, ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL'], 1.0, '#1f3f9a'); calE.position.set(4, .3, .2);
    xE = plane(2.4, 2.4, ctex(256, 256, (x) => { x.strokeStyle = '#d8283a'; x.lineWidth = 30; x.lineCap = 'round'; x.beginPath(); x.moveTo(40, 40); x.lineTo(216, 216); x.moveTo(216, 40); x.lineTo(40, 216); x.stroke(); }), 4, 2.1, .5, E, { transparent: true });
    urE = urn(E, 1.0); urE.position.set(7.2, .3, .6); urE.rotation.y = -.25;
    for (let i = 0; i < 3; i++) { const q = plane(.9, .9, ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 240px ${FF}`; x.lineWidth = 24; x.lineJoin = 'round'; x.strokeStyle = '#1a1626'; x.strokeText('?', 128, 225); x.fillStyle = '#ff8f1f'; x.fillText('?', 128, 225); }), 0, 0, 0, E, { transparent: true }); q.userData.k = i; qE.push(q); }
    anchor('bkE', bkE, 0, 1.6, 0); anchor('hgE', hgE, 0, 3.4, 0); anchor('calE', calE, 0, 3.8, 0); anchor('urE', urE, 0, 2.2, 0); }

  // ================= F. POSTURAS (x=2500): gobierno vs. oposición con carteles, urna en el medio
  const F = grp(2500, 0, 0, scene); let tF1, tF2, sF1, sF2, urF; {
    floor(F, 0xf0c48a); const st = box(12, .35, 5, toon(0x5a2c5e), 0, .17, 0, F);
    tF1 = turpial(F, 1.1, { banda: 1 }); tF1.position.set(-2.4, .35, .8); tF1.rotation.y = .35; sF1 = sign(F, ['HABRÁ', 'ELECCIONES'], '#1f3f9a', '#ffcc1a', .95); sF1.position.set(-3.5, .35, -.3);
    tF2 = turpial(F, 1.1, { cap: 1 }); tF2.position.set(2.4, .35, .8); tF2.rotation.y = -.35; sF2 = sign(F, ['¡VOTAR', 'EN 2027!'], '#ffffff', '#d8283a', .95); sF2.position.set(3.5, .35, -.3);
    urF = urn(F, .8); urF.position.set(0, .35, .6); urF.userData.lk.visible = false; urF.userData.web.visible = false;
    flagOn(F, -.6, .35, -1.8, FLV, 1.3, 4.0);
    anchor('tF1', tF1, 0, 3.0, 0); anchor('tF2', tF2, 0, 3.0, 0); anchor('urF', urF, 0, 2.0, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const tAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3) + (o.jump ? .35 * hop(t, 6) : 0); u.h.rotation.y = (o.shake ? .5 * Math.sin(t * 16) * o.shake : 0) + (o.look || 0); u.h.rotation.x = o.up ? -.45 : o.down || 0; u.brows.forEach((b, i) => { b.rotation.z = (i ? -1 : 1) * (o.angry ? .45 : .15); }); u.wings[0].rotation.z = -(o.raise ? 2.6 : .15 + (o.flap ? .6 * hop(t, 8) : 0)); u.wings[1].rotation.z = o.hand ? .9 : .15 + (o.flap ? .6 * hop(t, 8) : 0) + .1 * Math.sin(t * 2); };
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3.3); u.h.rotation.y = (o.look || 0) + .08 * Math.sin(t * 1.7); u.wR.rotation.z = o.hand ? 1.1 + .15 * Math.sin(t * 10) : .25; u.wL.rotation.z = -.25 - (o.wave ? .9 + .3 * Math.sin(t * 9) : 0); };
  const heloAnim = (h, t) => { h.userData.rot.rotation.y = t * 24; h.userData.tr.rotation.z = t * 30; h.userData.lamp.visible = (t * 3) % 1 < .5; };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    sun.intensity = id === 1 ? .5 : id === 0 ? 1.7 : 2.3;
    if (A.visible) { const end = t > P.eleg - 2; const v = end ? 9 : Math.max(0, t); // el helicóptero se va y no vuelve en el cierre
      heloAnim(heA, t); const hx = -1.0 - v * .8, hy = 4.7 + v * .45 + .1 * Math.sin(t * 2.5); heA.position.set(hx, hy, -.6 - v * .6); heA.rotation.set(.05 * Math.sin(t * 2), Math.PI + .3, -.12); heA.visible = !end;
      const sw = .12 * Math.sin(t * 2.2); cgA.position.set(hx + sw * 2.4, hy - 3.2, -.6 - v * .6); cgA.rotation.z = sw; cgA.visible = !end; cgA.userData.f.rotation.y = .3 * Math.sin(t * 3);
      cabA.visible = !end; cabA.position.set(hx + sw * 1.2, hy - 1.6, -.6 - v * .6); cabA.scale.set(1, 1.55, 1); cabA.rotation.z = sw / 2;
      const gv = t - P.gob; tAnim(tA, t, { up: !end && t < P.gob, look: end ? .2 : t < P.gob ? -.5 : .15, hand: gv > 0 && !end, jump: gv > 0 && gv < 1.2 }); glA.material.opacity = gv > 0 ? .8 * (1 - cl((gv - 1.4) / 1)) + (end ? .5 : 0) : 0; glA.scale.setScalar(1 + .12 * Math.sin(t * 5)); glA.lookAt(cam.position); }
    if (B.visible) { helB.forEach((h, i) => { heloAnim(h, t + i); const u = (t - P.bomb + 1.6 - i * .5) / 4.2; h.position.set(mix(14, -14, u), 5.8 + i * 1.0 + .2 * Math.sin(t * 3 + i), -4 - i * 2.5); h.rotation.set(0, Math.PI, -.12); h.visible = u > -.05 && u < 1.05; });
      boomsB.forEach((b, i) => boomAnim(b, t - P.bomb - i * .32, 1.5)); beamsB.forEach((b, i) => { b.rotation.z = .45 * Math.sin(t * .9 + i * 2); }); }
    if (C.visible) { cgC.userData.f.rotation.y = .2 * Math.sin(t * 1.5); cgC.visible = true; pop(bubC, t - P.inoc, 1); bubC.position.y = 3.4 + .1 * hop(t, 3);
      const gv = t - P.jui; gavC.rotation.x = gv > 0 ? -.9 * Math.abs(Math.sin(gv * 7)) * Math.exp(-gv * 1.5) : 0;
      const pg = calC.userData.pages, n = pg.length - 1; pg.forEach((q, i) => { const a = P.jui + .2 + i * ((P.jun - P.jui - .1) / n); const v = t - a; q.rotation.x = i < n && v > 0 ? -Math.PI / 2 * eout(v / .12) : 0; q.visible = i === n || v < .12; }); calC.rotation.z = t > P.jun ? .1 * land(t - P.jun) : 0; }
    if (D.visible) { const jv = t - P.juro; tAnim(tD, t, { raise: 1, look: .2 }); bkD.position.y = 1.68 + .03 * Math.sin(t * 4);
      const ov = t - P.emb; doorD[0].rotation.y = -1.6 * eout(ov / .8); doorD[1].rotation.y = 1.6 * eout(ov / .8);
      const fv = t - P.marz - .4; flD.userData.f.position.y = mix(.8, flD.userData.h - .5, eout(fv / 1.6));
      const rv = t - P.reco; eAnim(eD, t, { hand: rv > 0, look: .3 }); tAnim(tD2, t, { hand: rv > 0, look: -.3, jump: rv > 0 && rv < 1 });
      conf.forEach((c) => { const k = c.userData.k, v = (t - P.reco) * .6 + (k % 7) * .09; c.visible = t > P.reco; c.position.set(-3 + (k * 1.37) % 6, 5.5 - (v % 1) * 5.2, .5 + (k % 5) * .4); c.rotation.set(t * 5 + k, t * 3 + k, 0); }); }
    if (E.visible) { const cv = t - P.cons; pop(bkE, cv + .5, 1); bkE.userData.L.rotation.y = .25 + .9 * (1 - eout(cv / .6)); bkE.userData.R.rotation.y = -.25 - .9 * (1 - eout(cv / .6));
      const hv = t - P.n90; pop(hgE, hv + .3, .8); const sand = cl(hv / 1.2), sand2 = cl((t - P.pror) / 1.2), flip = t > P.pror - .1 && t < P.pror + .3; const s1 = t < P.pror ? sand : sand2; hgE.userData.top.scale.set(1 - s1 * .8, 1 - s1 * .8, 1 - s1 * .8); hgE.userData.bot.scale.set(.2 + s1 * .8, .2 + s1 * .8, .2 + s1 * .8); hgE.userData.str.visible = s1 > .02 && s1 < .98; hgE.rotation.z = flip ? Math.PI * eout((t - P.pror + .1) / .4) : 0;
      const pg = calE.userData.pages, n = pg.length - 1; pg.forEach((q, i) => { const a = P.venc - .3 + i * ((P.jul - P.venc + .2) / n); const v = t - a; q.rotation.x = i < n && v > 0 ? -Math.PI / 2 * eout(v / .1) : 0; q.visible = i === n || v < .1; }); pop(xE, t - P.jul - .15, 1, 14, 6);
      const uv = t - P.fech; urE.userData.lk.rotation.z = uv > 0 ? .3 * Math.sin(uv * 14) * Math.exp(-uv * 3) : 0; urE.position.y = .3 + (uv > 0 ? .25 * land(uv) : 0);
      qE.forEach((q) => { const k = q.userData.k; q.visible = uv > k * .2; q.position.set(6.4 + k * .8, 3.1 + .25 * hop(t + k, 3) + k * .3, 1.2); q.scale.setScalar(q.visible ? damp(uv - k * .2) : .01); q.lookAt(cam.position); }); }
    if (F.visible) { const pv = t - P.prom, ov = t - P.opo; tAnim(tF1, t, { flap: pv > 0 && pv < 1.5, look: .25 }); tAnim(tF2, t, { flap: ov > 0, jump: t > P.vot && t < P.vot + 1.2, look: -.25, angry: 0 });
      pop(sF1, pv + .3, .95); pop(sF2, ov + .2, .95); sF1.rotation.z = .08 * Math.sin(t * 4); sF2.rotation.z = .1 * Math.sin(t * 5 + 1);
      urF.position.y = .35 + .35 * hop(t, 3.2); urF.position.x = .8 * Math.sin(t * 1.6); urF.rotation.y = .4 * Math.sin(t * 1.6); }
  } };
}
