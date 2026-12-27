// Malvinas 2026, PARTE 1 (reel 27/12/2026): el saludo de Navidad del primer ministro británico. Siete decorados (x = 0/500/.../3000).
//  GANCHO (0): islas en relieve (contorno real), Puerto Argentino con casitas y arbolito, pingüino con gorro, TELEVISOR con el mensaje, hornero (AR) en bote, bandera UK que cae
//  MAPA (500): Patagonia + Malvinas, banderas y línea punteada · REFERÉNDUM (1000): urna 2013, pila de 1.513 papeletas SÍ vs. 3 NO, fila de pingüinos
//  ONU (1500): mesa redonda con sillas AR/UK, documento ONU 1965 NEGOCIAR, globo · PUERTO (2000): casitas, muelle nuevo que se arma, grúa, plataforma de petróleo
//  EE.UU. (2500): hornero y águila juntos, islas en pedestal con "?" · CIERRE (3000): balanza ISLEÑOS vs. PAÍSES
// Reusables nuevos: penguin()/pAnim, tv()/tvAnim (televisor retro con pantalla), house() casita de techo de color, isles() Malvinas en relieve con escala propia, urn(). Copiados: hornero, santa, xmas (beagle2.js), eagle2 (cubaeeuu.js).
import { GEOR } from './_rehenes.js';
import { MALV } from './_malchi.js';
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
  // ===================== paleta "faro y pingüino": azul petróleo, crema, amarillo pico, rojo buzón, celeste, lavanda
  const SK = [skT('#123a58', '#3f7aa0', '#f2c9a8'), skT('#0e2a44', '#1d4a6e', '#3d7aa2'), skT('#c9b6ee', '#e8dcf8', '#fff6ea'), skT('#1b3550', '#3c6a8e', '#9fc4dc'), skT('#5aa0d0', '#a8d6ee', '#fff1dc'), skT('#2a1f4a', '#4b3f7a', '#e59a7a'), skT('#14324e', '#2f5d86', '#f0b98e')];
  const hemi = new T.HemisphereLight(0xeaf2ff, 0x40506a, 1.4); scene.add(hemi); const sun = new T.DirectionalLight(0xfff0d8, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -22; c.right = c.top = 22; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff1dc), red = toon(0xd6302b), red2 = toon(0x9e1f24), fir = toon(0x1f7a4d), fir2 = toon(0x145a38), gold = toon(0xffc845), gold2 = toon(0xd99a1e), snowM = toon(0xf4f8fb), grey = toon(0x8f9aab), grey2 = toon(0x5d6878), steel = toon(0xb9c6d4), wood = toon(0xa9683a), wood2 = toon(0x6d4326), sky = toon(0x74acdf), navy = toon(0x1c2f5e), teal = toon(0x0e5a6e), lav = toon(0xb9a7e0), orng = toon(0xffc845), orng2 = toon(0xd99a1e), blk = toon(0x22252e), tundra = toon(0x8fa86a), oli = toon(0x1c2f5e), oli2 = toon(0x14204a);
  const glow = (c, o = {}) => basic({ color: c, ...o });
  const FL = {
    AR: ctex(270, 180, (x) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(135, 90, 15, 0, 7); x.fill(); }),
    UK: ctex(270, 180, (x) => { x.fillStyle = '#22315a'; x.fillRect(0, 0, 270, 180); const d = (w, c) => { x.strokeStyle = c; x.lineWidth = w; x.beginPath(); x.moveTo(0, 0); x.lineTo(270, 180); x.moveTo(270, 0); x.lineTo(0, 180); x.stroke(); }; d(36, '#fff'); d(12, '#c8342c'); x.fillStyle = '#fff'; x.fillRect(110, 0, 50, 180); x.fillRect(0, 65, 270, 50); x.fillStyle = '#c8342c'; x.fillRect(120, 0, 30, 180); x.fillRect(0, 75, 270, 30); }),
    US: ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#c8342c'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#22315a'; x.fillRect(0, 0, 118, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 6; j++) { x.beginPath(); x.arc(12 + j * 19, 12 + i * 18, 4, 0, 7); x.fill(); } }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const SEA = (par, c = 0x1d4f6e, fc = 0xbfe6f0) => { const s = mesh(new T.PlaneGeometry(400, 300), lam(c), 0, 0, -40, par, false); s.rotation.x = -Math.PI / 2; s.receiveShadow = true; const fo = []; for (let i = 0; i < 60; i++) { const f = box(1.2, .02, .08, basic({ color: fc }), -40 + (i * 7.3) % 80, .03, -30 + (i * 3.7) % 44, par); f.castShadow = false; f.userData.k = i; fo.push(f); } return fo; };
  const foam = (fo, t) => fo.forEach((f) => { const k = f.userData.k; f.scale.x = .5 + .6 * Math.abs(Math.sin(t * 1.2 + k)); });
  const eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  const setR = (im, i, x, y, z, s, rx = 0, ry = 0, rz = 0) => { const m = new T.Matrix4(); m.compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(s, s, s)); im.setMatrixAt(i, m); };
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
  const santa = (ch, y = .3, s = 1) => { const g = grp(0, y, -.02, ch.userData.h); g.scale.setScalar(s); cyl(.44, .44, .14, snowM, 0, 0, 0, g, 18); const c = mesh(new T.ConeGeometry(.4, .85, 16), red, 0, .45, 0, g); const tip = grp(0, .8, 0, g); sph(.12, snowM, .22, -.12, 0, tip, 10); tip.rotation.z = -.6; c.rotation.z = -.15; return g; };
  const bulbs = [], xmas = (par, x, y, z, s = 1) => { const g = grp(x, y, z, par); g.scale.setScalar(s); cyl(.08, .1, .3, wood2, 0, .15, 0, g, 8); [[.62, .7, .55], [.5, .6, .95], [.36, .5, 1.3]].forEach(([r, h, yy], i) => mesh(new T.ConeGeometry(r, h, 10), i % 2 ? fir2 : fir, 0, yy, 0, g)); mesh(new T.OctahedronGeometry(.13), basic({ color: 0xffd84a }), 0, 1.62, 0, g, false);
    const cs = [0xff4040, 0xffd84a, 0x4fd3ff, 0x7dff7a]; for (let i = 0; i < 12; i++) { const a = i * 2.2, yy = .45 + (i % 4) * .28, r = .5 - (i % 4) * .1; const b = mesh(new T.SphereGeometry(.05, 8, 6), basic({ color: cs[i % 4] }), Math.cos(a) * r, yy, Math.sin(a) * r, g, false); b.userData.k = i; b.userData.c = new T.Color(cs[i % 4]); bulbs.push(b); } return g; };
  function eagle2(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}, feath = toon(0x5a3a26), beak = toon(0xffb21f);
    const bd = sph(.55, feath, 0, .95, 0, g, 20); bd.scale.set(1, 1.2, .9); const be = sph(.4, toon(0x7a5338), 0, .85, .2, g, 14); be.scale.set(1, 1.2, .6);
    for (const q of [-1, 1]) cyl(.07, .07, .4, beak, q * .22, .2, .05, g, 8);
    const h = grp(0, 1.75, .05, g); sph(.42, white, 0, 0, 0, h, 20).scale.set(1, .95, .95); const bk = mesh(new T.ConeGeometry(.15, .42, 12), beak, 0, -.08, .45, h); bk.rotation.x = Math.PI / 2 + .35;
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .17, .08, .34, h); sph(.08, toon(0xfff2c0), 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); const br = box(.2, .05, .05, ink, q * .17, .2, .36, h); br.rotation.z = -q * .35; }
    const cap = grp(0, .26, 0, h); mesh(new T.SphereGeometry(.43, 20, 10, 0, 6.2832, 0, 1.4), oli, 0, 0, 0, cap); const vz = cyl(.32, .32, .05, oli2, 0, .03, .32, cap, 18); vz.scale.set(1, 1, .7); box(.16, .16, .03, gold, 0, .22, .38, cap);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .55, 1.3, 0, g); const w = sph(.5, feath, 0, -.35, 0, a, 14); w.scale.set(.32, 1, .7); return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.25, 2.5, o.up || 0) + .3 * (o.cheer || 0) * Math.sin(t * 13 + i * 3)); a.rotation.x = -(o.hold || 0) * 1.0; }); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.6); u.h.rotation.z = .06 * Math.sin(t * 2.4); g.position.y = (o.jump || 0) * .3 * hop(t, 8); };
  // ---- PINGÜINO de juguete (isleño): mira a +z; u.h cabeza, u.fl aletas
  function penguin(par, s = 1, scarf = 0xd6302b) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const b = grp(0, 0, 0, g); u.b = b;
    const bd = sph(.62, blk, 0, .9, 0, b, 22); bd.scale.set(.9, 1.2, .82); const bl = sph(.5, white, 0, .82, .2, b, 20); bl.scale.set(.85, 1.1, .7);
    const sc = mesh(new T.TorusGeometry(.36, .1, 10, 22), toon(scarf), 0, 1.5, 0, b); sc.rotation.x = Math.PI / 2; const tail = box(.16, .42, .06, toon(scarf), .22, 1.25, .36, b); tail.rotation.z = .25;
    const h = grp(0, 1.82, 0, b); u.h = h; sph(.4, blk, 0, 0, 0, h, 20); for (const q of [-1, 1]) { const p = sph(.16, white, q * .17, .08, .26, h, 12); p.scale.set(1, .8, .5); }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .16, .1, .33, h); sph(.08, white, 0, 0, 0, e, 10); sph(.048, ink, 0, 0, .05, e, 8); u.eyes.push(e); }
    const bk = mesh(new T.ConeGeometry(.09, .34, 10), toon(0xff9f1c), 0, -.06, .44, h); bk.rotation.x = Math.PI / 2;
    u.fl = [-1, 1].map((q) => { const a = grp(q * .5, 1.35, 0, b); const w = sph(.42, blk, 0, -.38, 0, a, 12); w.scale.set(.22, 1, .55); return a; });
    for (const q of [-1, 1]) { const f = sph(.18, toon(0xff9f1c), q * .2, .05, .18, g, 10); f.scale.set(1, .3, 1.5); }
    g.userData = u; return g;
  }
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.b.rotation.z = .08 * Math.sin(t * (o.walk ? 9 : 2.2)); u.fl.forEach((a, i) => { const q = i ? -1 : 1; a.rotation.z = q * (o.up ? 2.2 + .3 * Math.sin(t * 14 + i) : o.flap ? .6 + .5 * Math.sin(t * 18 + i) : .15 + .05 * Math.sin(t * 3)); }); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.4); u.h.rotation.x = -(o.lookUp || 0) * .4; u.b.position.y = (o.jump || 0) * .3 * Math.abs(Math.sin(t * 8)); const e = 1 + .5 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  // ---- televisor retro flotante con el MENSAJE DE NAVIDAD (pantalla con torre con reloj), REC y ondas de voz
  const TVT = ctex(900, 600, (x) => { const g = x.createLinearGradient(0, 0, 0, 600); g.addColorStop(0, '#1c2f5e'); g.addColorStop(1, '#3a5a9a'); x.fillStyle = g; x.fillRect(0, 0, 900, 600);
    x.fillStyle = '#fff'; for (let i = 0; i < 40; i++) { x.beginPath(); x.arc((i * 137) % 900, (i * 71) % 330, 3 + i % 3, 0, 7); x.fill(); }
    x.fillStyle = '#0d1a36'; x.fillRect(560, 140, 120, 330); x.beginPath(); x.moveTo(550, 140); x.lineTo(620, 40); x.lineTo(690, 140); x.fill(); x.fillStyle = '#ffc845'; x.beginPath(); x.arc(620, 210, 42, 0, 7); x.fill(); x.strokeStyle = '#0d1a36'; x.lineWidth = 8; x.beginPath(); x.moveTo(620, 210); x.lineTo(620, 180); x.moveTo(620, 210); x.lineTo(644, 222); x.stroke();
    x.fillStyle = '#0d1a36'; x.fillRect(380, 330, 160, 140); x.fillRect(700, 300, 180, 170); x.fillRect(0, 470, 900, 130);
    x.textAlign = 'left'; x.fillStyle = '#ffc845'; x.font = `400 96px ${FF}`; x.fillText('MENSAJE', 40, 120); x.fillText('DE NAVIDAD', 40, 225); x.fillStyle = '#fff'; x.font = `400 58px ${FF}`; x.fillText('DESDE LONDRES', 40, 300);
    x.fillStyle = '#d6302b'; x.beginPath(); x.arc(60, 535, 16, 0, 7); x.fill(); x.fillStyle = '#fff'; x.font = `400 40px ${FF}`; x.fillText('REC  ·  24/12', 90, 550); });
  function tv(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bodyM = toon(0xf4e2c4); const b = box(3.6, 2.6, 1.3, bodyM, 0, 0, 0, g); const bk = box(2.8, 2.0, .9, toon(0xd9c39e), 0, 0, -.95, g);
    box(3.7, .14, 1.36, toon(0xd6302b), 0, 1.3, 0, g); box(3.7, .14, 1.36, toon(0xd6302b), 0, -1.3, 0, g);
    const scr = plane(2.7, 1.8, TVT, -.3, .05, .66, g); u.scr = scr; for (const [w, h, x, y] of [[2.9, .1, -.3, .99], [2.9, .1, -.3, -.89], [.1, 1.98, -1.7, .05], [.1, 1.98, 1.1, .05]]) box(w, h, .06, toon(0x6d4326), x, y, .67, g);
    for (let i = 0; i < 2; i++) { const k = cyl(.16, .16, .14, toon(0x6d4326), 1.45, .5 - i * .55, .66, g, 14); k.rotation.x = Math.PI / 2; } u.rec = sph(.09, glow(0xff3030), 1.45, -.75, .7, g, 10);
    for (const q of [-1, 1]) { const a = cyl(.03, .03, 1.6, steel, q * .45, 2.0, -.2, g, 6); a.rotation.z = -q * .45; sph(.08, gold, q * .8, 2.7, -.2, g, 8); }
    u.bars = []; for (let i = 0; i < 9; i++) { const br = box(.12, .3, .04, glow(0xffc845), -1.35 + i * .17 + 1.25, -.62, .69, g); br.castShadow = false; u.bars.push(br); }
    for (const q of [-1, 1]) { const l = cyl(.06, .06, .6, wood2, q * 1.3, -1.6, 0, g, 6); l.rotation.z = q * .3; }
    g.userData = u; return g; }
  const tvAnim = (g, t, talk = 1) => { const u = g.userData; u.rec.visible = (t * 1.6) % 1 < .6; u.bars.forEach((b, i) => { b.scale.y = .3 + talk * (.7 + .7 * Math.sin(t * 13 + i * 1.7) * Math.sin(t * 5.3 + i)); }); g.rotation.z = .03 * Math.sin(t * 1.3); };
  // ---- casita de Puerto Argentino (techo de color)
  const house = (par, x, z, roof, s = 1, ry = 0) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); g.rotation.y = ry; box(1.4, 1.0, 1.1, cream, 0, .5, 0, g); const r = mesh(new T.CylinderGeometry(.0, .95, .6, 4, 1), toon(roof), 0, 1.3, 0, g); r.rotation.y = Math.PI / 4; r.scale.set(1.05, 1, .82); box(.3, .5, .05, wood2, 0, .25, .56, g); for (const q of [-1, 1]) box(.26, .26, .05, glow(0xffe28a), q * .42, .62, .56, g); cyl(.08, .08, .4, red2, .4, 1.5, -.1, g, 6); return g; };
  // ---- islas en relieve con el contorno real (Natural Earth 1:10m)
  const isles = (par, MX, MZ, h, top = 0x9db878, side = 0x6f8a52) => { const g = grp(0, 0, 0, par); const shp = (r) => { const s = new T.Shape(); r.forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MX(a), -MZ(b))); return s; }; for (const r of MALV) if (r.length > 3) { const ge = new T.ExtrudeGeometry(shp(r), { depth: h, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); const m = mesh(ge, [lam(top), lam(side)], 0, -.02, 0, g); m.receiveShadow = true; } return g; };
  // ---- papeleta (textura) y signo de pregunta
  const ballotT = (s = 'SÍ', c = '#1f9e6e') => ctex(256, 340, (x) => { x.fillStyle = '#fffdf6'; x.fillRect(0, 0, 256, 340); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 34px ${FF}`; x.fillText('REFERÉNDUM 2013', 128, 52); x.fillStyle = '#d0d4dc'; for (let i = 0; i < 4; i++) x.fillRect(30, 76 + i * 22, 196, 8); x.lineWidth = 10; x.strokeStyle = '#15202e'; x.strokeRect(40, 180, 110, 110); x.strokeStyle = c; x.lineWidth = 18; x.beginPath(); x.moveTo(56, 236); x.lineTo(90, 272); x.lineTo(150, 168); x.stroke(); x.fillStyle = c; x.font = `400 80px ${FF}`; x.fillText(s, 200, 266); });
  const BALL = ballotT(), BALLN = ballotT('NO', '#d6302b');
  const QT = ctex(256, 256, (x) => { x.fillStyle = '#ffc845'; x.strokeStyle = '#15202e'; x.lineWidth = 16; x.font = `400 240px ${FF}`; x.textAlign = 'center'; x.strokeText('?', 128, 215); x.fillText('?', 128, 215); });
  function urn(par, s = 1, lab = ['2013', 'REFERÉNDUM']) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.6, 2.6, 2.0, toon(0xd6302b), 0, 1.3, 0, g); box(2.8, .26, 2.2, red2, 0, 2.7, 0, g); box(1.5, .08, .22, ink, 0, 2.85, 0, g); box(2.8, .2, 2.2, red2, 0, .1, 0, g);
    plane(2.3, 2.0, word(560, 480, lab, '#fffdf6', '#15202e', 150, '#15202e'), 0, 1.4, 1.011, g); return g; }

  // ================= A. GANCHO (0): islas en relieve, Puerto Argentino con casitas y arbolito, pingüino con gorro, TELEVISOR con el mensaje, hornero en bote
  const A = grp(0, 0, 0, scene); let foA, tvA, pgA, hA, boatA, ukA, isA; {
    foA = SEA(A, 0x1d5a78, 0xcfeef5);
    const MX = (lo) => (lo + 59.4) * 2.3, MZ = (la) => -(la + 51.75) * 3.7 - 6.5; isA = isles(A, MX, MZ, .45);
    [[-57.95, -51.69, 0xd6302b], [-57.88, -51.7, 0x1f9e6e], [-58.02, -51.68, 0x2c5fa8], [-57.8, -51.71, 0xffc845], [-58.1, -51.7, 0xd6302b]].forEach(([lo, la, c], i) => house(A, MX(lo), MZ(la), c, .55, i * .3).position.y = .45);
    xmas(A, MX(-57.7), .45, MZ(-51.72) + .4, 1.0);
    ukA = flagOn(A, 'UK', MX(-59.0), .45, MZ(-51.6), 1.5);
    tvA = tv(A, .78); tvA.position.set(0, 2.9, .6);
    pgA = penguin(A, .9); pgA.position.set(.95, 0, 3.6); pgA.rotation.y = -.45; santa(pgA, .3, .9);
    boatA = grp(-1.05, 0, 3.4, A); { const hl = box(1.6, .35, .8, toon(0x74acdf), 0, .12, 0, boatA); box(1.7, .1, .86, white, 0, .32, 0, boatA); flagOn(boatA, 'AR', -.65, .3, 0, .32); }
    hA = hornero(boatA, .62); hA.position.set(.2, .35, 0); hA.rotation.y = .5;
    anchor('tvA', tvA, 0, 1.7, 0); anchor('pgA', pgA, 0, 2.6, 0); anchor('hA', hA, 0, 3.0, 0); anchor('ukA', ukA, 0, 3.2, 0); anchor('stA', A, MX(-57.9), 1.4, MZ(-51.7)); }

  // ================= B. MAPA (500): Patagonia argentina + Malvinas; banderas y línea de 1833
  const B = grp(500, 0, 0, scene), MXb = (lo) => (lo + 66.5) * .6, MZb = (la) => -(la + 49.5) * .75; let foB, ukB, arB, dashB = []; {
    foB = SEA(B, 0x163f5e, 0x8fc4dc);
    const shp = (r) => { const s = new T.Shape(); r.forEach(([a, b], i) => s[i ? 'lineTo' : 'moveTo'](MXb(a), -MZb(b))); return s; };
    const slab = (r, h, mt, ms) => { const g = new T.ExtrudeGeometry(shp(r), { depth: h, bevelEnabled: false }); g.rotateX(-Math.PI / 2); return mesh(g, [mt, ms], 0, -.02, 0, B); };
    for (const r of GEOR.Chile) if (r.length > 4) slab(r, .4, lam(0xb7bcc6), lam(0x8a909c));
    for (const r of GEOR.Argentina) if (r.length > 4) slab(r, .55, lam(0x9fd0f2), lam(0x3f86b8));
    isles(B, MXb, MZb, .5, 0xf2e6c8, 0xb8a67e);
    ukB = flagOn(B, 'UK', MXb(-59.0), .5, MZb(-51.7), .55); arB = flagOn(B, 'AR', MXb(-68.6), .55, MZb(-50.6), .55);
    for (let i = 0; i < 9; i++) { const x0 = MXb(-68.3), z0 = MZb(-51.4), x1 = MXb(-60.4), z1 = MZb(-51.6), u = (i + .5) / 9; const d = box(.32, .06, .12, glow(0xffc845), mix(x0, x1, u), .6, mix(z0, z1, u), B, false); d.rotation.y = -Math.atan2(z1 - z0, x1 - x0); dashB.push(d); }
    anchor('isB', B, MXb(-59.2), 1.0, MZb(-51.7)); anchor('arB', B, MXb(-68.6), 2.2, MZb(-50.6)); }

  // ================= C. REFERÉNDUM 2013 (1000): urna, pila de 1.513 papeletas SÍ, 3 papeletas NO, fila de pingüinos
  const C = grp(1000, 0, 0, scene); let urC, siC, noC = [], pgC = [], NS = 1513; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0xd9cdf2), 0, 0, -20, C, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const rug = mesh(new T.CircleGeometry(5.5, 40), lam(0xb9a7e0), 0, .01, 0, C, false); rug.rotation.x = -Math.PI / 2;
    urC = urn(C, .8); urC.position.set(0, 0, -.6);
    siC = new T.InstancedMesh(new T.BoxGeometry(.9, .0028, .66), toon(0xfffdf6), NS); siC.castShadow = true; C.add(siC); siC.frustumCulled = false;
    for (let i = 0; i < NS; i++) setR(siC, i, -2.4, .01, .4, .001);
    const topS = plane(.9, .66, BALL, -2.4, .02, .4, C); topS.rotation.x = -Math.PI / 2; siC.userData.top = topS;
    for (let i = 0; i < 3; i++) { const b = plane(1.3, .95, BALLN, 2.4, .02 + i * .03, .4, C); b.rotation.x = -Math.PI / 2; b.rotation.z = i * .2; noC.push(b); }
    for (let i = 0; i < 4; i++) { const p = penguin(C, .62, [0xd6302b, 0x1f9e6e, 0x2c5fa8, 0xffc845][i]); p.position.set(-1.2 + i * .0, 0, 2.2 + i * 1.1); p.userData.k = i; pgC.push(p); }
    anchor('siC', C, -2.4, 4.4, .4); anchor('noC', C, 2.4, .5, .4); anchor('urC', urC, 0, 2.9, 0); }

  // ================= D. ONU (1500): mesa redonda, dos sillas (AR y UK), hornero sentado, silla británica vacía, documento ONU 1965, globo
  const D = grp(1500, 0, 0, scene); let docD, hD, chairUK, globeD; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0x2b4466), 0, 0, -20, D, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const wl = mesh(new T.PlaneGeometry(80, 30), lam(0x3c5a80), 0, 15, -9, D, false);
    cyl(2.2, 2.2, .16, wood, 0, 1.2, 0, D, 40); cyl(.25, .4, 1.2, wood2, 0, .6, 0, D, 12);
    const chair = (x, k) => { const g = grp(x, 0, .6, D); box(1.0, .14, 1.0, toon(k === 'AR' ? 0x74acdf : 0x22315a), 0, .7, 0, g); box(1.0, 1.2, .12, toon(k === 'AR' ? 0x74acdf : 0x22315a), 0, 1.35, -.45, g); for (const a of [-1, 1]) for (const b of [-1, 1]) cyl(.05, .05, .7, wood2, a * .4, .35, b * .4, g, 6); g.rotation.y = x < 0 ? .5 : -.5; return g; };
    chair(-2.3, 'AR'); chairUK = chair(2.3, 'UK');
    flagOn(D, 'AR', -1.0, 1.28, .9, .28); flagOn(D, 'UK', 1.0, 1.28, .9, .28);
    hD = hornero(D, .8); hD.position.set(-2.3, .76, .6); hD.rotation.y = .5;
    docD = plane(2.4, 3.1, ctex(480, 620, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 480, 620); x.strokeStyle = '#2c5fa8'; x.lineWidth = 14; x.strokeRect(14, 14, 452, 592); x.fillStyle = '#2c5fa8'; x.beginPath(); x.arc(240, 105, 55, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 5; for (const r of [20, 38]) { x.beginPath(); x.arc(240, 105, r, 0, 7); x.stroke(); } x.beginPath(); x.moveTo(185, 105); x.lineTo(295, 105); x.moveTo(240, 50); x.lineTo(240, 160); x.stroke(); x.fillStyle = '#15202e'; x.textAlign = 'center'; x.font = `400 66px ${FF}`; x.fillText('ONU · 1965', 240, 230); x.font = `400 40px ${FF}`; x.fillText('RESOLUCIÓN 2065', 240, 290); x.fillStyle = '#c9ced8'; for (let i = 0; i < 5; i++) x.fillRect(60, 320 + i * 26, 360, 10); x.fillStyle = '#d6302b'; x.font = `400 92px ${FF}`; x.fillText('NEGOCIAR', 240, 540); }), 0, 3.4, .2, D);
    globeD = grp(3.6, 0, -2.6, D); cyl(.5, .7, .2, gold2, 0, .1, 0, globeD, 16); cyl(.06, .06, 1.6, gold2, 0, .9, 0, globeD, 8); const gs = sph(1.0, toon(0x3c8fd8), 0, 2.4, 0, globeD, 28); globeD.userData.s = gs; for (let i = 0; i < 4; i++) { const r = mesh(new T.TorusGeometry(1.01, .02, 6, 40), white, 0, 2.4, 0, globeD); r.rotation.y = i * Math.PI / 4; }
    anchor('hD', hD, 0, 3.0, 0); anchor('chUK', chairUK, 0, 2.2, 0); anchor('docD', docD, 0, -1.6, 0); }

  // ================= E. PUERTO (2000): Puerto Argentino, muelle nuevo que se arma con grúa, plataforma de petróleo a lo lejos
  const E = grp(2000, 0, 0, scene); let foE, pierE = [], craneE, platE, flameE, shipE; {
    foE = SEA(E, 0x1d5a78, 0xcfeef5);
    const land = mesh(new T.BoxGeometry(40, .6, 10), tundra, 0, .3, -9, E); const hills = [[-8, -14, 5], [3, -16, 6], [12, -15, 4]]; hills.forEach(([x, z, r]) => { const h = mesh(new T.SphereGeometry(r, 18, 8, 0, 6.3, 0, 1.4), toon(0x7f9a5c), x, .1, z, E); h.scale.y = .45; });
    const roofs = [0xd6302b, 0x1f9e6e, 0x2c5fa8, 0xffc845, 0xd6302b, 0x8a5ad6, 0x1f9e6e, 0x2c5fa8];
    for (let i = 0; i < 8; i++) { const h = house(E, -7 + i * 2.0, -6.2 - (i % 2) * 1.6, roofs[i], .9, (i % 3 - 1) * .15); h.position.y = .6; }
    { const ch = grp(5.5, .6, -8.3, E); box(1.4, 2.2, 1.4, cream, 0, 1.1, 0, ch); const r = mesh(new T.ConeGeometry(1.1, 1.6, 4), toon(0x2c5fa8), 0, 3.0, 0, ch); r.rotation.y = Math.PI / 4; }
    for (let i = 0; i < 9; i++) { const sg = grp(-1.2, 0, -4.2 + i * 1.0, E); box(1.8, .22, 1.0, toon(0xc9a06a), 0, .55, 0, sg); for (const q of [-1, 1]) cyl(.1, .1, 1.1, wood2, q * .8, .05, 0, sg, 6); sg.userData.k = i; pierE.push(sg); }
    craneE = grp(1.8, 0, -2.6, E); { box(1.6, .5, 1.6, toon(0xffc845), 0, .25, 0, craneE); box(.4, 4.5, .4, toon(0xffc845), 0, 2.7, 0, craneE); const arm = grp(0, 4.9, 0, craneE); box(5.2, .3, .3, toon(0xffc845), -1.6, 0, 0, arm); box(.04, 1.8, .04, ink, -3.8, -.9, 0, arm); box(.5, .3, .5, grey2, -3.8, -1.9, 0, arm); craneE.userData.arm = arm; }
    platE = grp(12, 0, -1, E); { for (const a of [-1, 1]) for (const b of [-1, 1]) cyl(.25, .3, 4, grey, a * 1.4, 2, b * 1.4, platE, 8); box(4, .5, 4, toon(0xffc845), 0, 4.2, 0, platE); box(2.2, 1.6, 2.2, toon(0xd6302b), -.6, 5.2, -.4, platE); box(.4, 5, .4, grey2, 1.2, 6.9, 1.2, platE); const fl = mesh(new T.ConeGeometry(.6, 1.8, 10), glow(0xffa53a, { transparent: true, opacity: .9 }), 1.2, 10.2, 1.2, platE, false); flameE = fl; platE.scale.setScalar(1.3); }
    anchor('pierE', E, -1.2, 1.6, .2); anchor('platE', platE, 0, 9.0, 0); anchor('townE', E, -2, 2.6, -6.5); }

  // ================= F. EE.UU. (2500): hornero y águila juntos, islas en miniatura sobre un pedestal con "?"
  const F = grp(2500, 0, 0, scene); let hF, eF, qF, isF; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0x3b2f66), 0, 0, -20, F, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    const st = mesh(new T.CircleGeometry(4.2, 40), lam(0x5a4a92), 0, .01, 0, F, false); st.rotation.x = -Math.PI / 2;
    flagOn(F, 'AR', -3.6, 0, -2.4, .9); flagOn(F, 'US', 2.4, 0, -2.4, .9);
    hF = hornero(F, .95); hF.position.set(-1.0, 0, 1.6); hF.rotation.y = .35; eF = eagle2(F, 1.0); eF.position.set(.9, 0, 1.6); eF.rotation.y = -.35;
    isF = grp(0, 0, -1.6, F); cyl(1.4, 1.6, 1.6, toon(0xf4e2c4), 0, .8, 0, isF, 24); const MX = (lo) => (lo + 59.4) * .45, MZ = (la) => -(la + 51.75) * .72; isles(isF, MX, MZ, .18).position.y = 1.62; flagOn(isF, 'UK', 0, 1.7, 0, .35);
    qF = plane(1.8, 1.8, QT, 0, 4.6, -1.6, F, { transparent: true });
    anchor('hF', hF, 0, 3.0, 0); anchor('eF', eF, 0, 2.7, 0); anchor('isF', isF, 0, 2.4, 0); }

  // ================= G. CIERRE (3000): balanza ISLEÑOS (pingüino) vs. PAÍSES (banderas AR y UK), hornero
  const G = grp(3000, 0, 0, scene); let armG, panL, panR, pgG, hG, balG; {
    const fl = mesh(new T.PlaneGeometry(120, 120), lam(0x1d5a78), 0, 0, -20, G, false); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true;
    balG = grp(0, 0, 0, G); cyl(.6, .9, .3, gold2, 0, .15, 0, balG, 16); cyl(.12, .12, 3.4, gold, 0, 1.8, 0, balG, 10); sph(.26, gold, 0, 3.55, 0, balG, 12);
    armG = grp(0, 3.45, 0, balG); box(3.6, .14, .14, gold, 0, 0, 0, armG);
    const mkPan = (x) => { const p = grp(x, 0, 0, armG); for (const a of [0, 2.1, 4.2]) { const c = cyl(.02, .02, 1.6, ink, Math.cos(a) * .35, -.8, Math.sin(a) * .35, p, 4); c.rotation.z = Math.cos(a) * .2; c.rotation.x = -Math.sin(a) * .2; } cyl(.9, .75, .12, gold2, 0, -1.6, 0, p, 20); return p; };
    panL = mkPan(-1.75); panR = mkPan(1.75);
    pgG = penguin(panL, .62); pgG.position.set(0, -1.55, 0); flagOn(panR, 'AR', -.35, -1.55, 0, .38); flagOn(panR, 'UK', .35, -1.55, 0, .38);
    hG = hornero(G, .65); hG.position.set(-2.1, 0, 2.2); hG.rotation.y = .5;
    anchor('panL', panL, 0, -.6, 0); anchor('panR', panR, 0, -.6, 0); anchor('balG', balG, 0, 3.8, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    bulbs.forEach((b) => { const k = b.userData.k; b.material.color.copy(b.userData.c).multiplyScalar(Math.sin(t * 6 + k * 1.3) > 0 ? 1 : .35); });
    if (A.visible) {
      foam(foA, t); tvAnim(tvA, t, 1); const tvu = eout((t - P.brit + .7) / .7); tvA.position.set(-2.6 * tvu, 2.9 + .12 * Math.sin(t * 1.6) + 4.5 * tvu, .6); tvA.visible = tvu < .99;
      pAnim(pgA, t, { look: .5, lookUp: .6, wow: t > P.brit ? 1 : .3, flap: t > P.brit && t < P.brit + 1 ? 1 : 0 });
      const fu = t - P.brit; ukA.visible = fu > -.05; ukA.position.y = .45 + Math.max(0, 7 * (1 - cl(fu / .3)) ** 2) + .25 * land(fu - .3);
      hAnim(hA, t, { angry: t > P.brit + .2, wow: t > P.brit ? .8 : 0, look: -.4 }); boatA.position.y = .04 * Math.sin(t * 2.2); boatA.rotation.z = .05 * Math.sin(t * 1.7);
    }
    if (B.visible) {
      foam(foB, t); dashB.forEach((d, i) => { d.visible = t > P.S1 + .4 + i * .08; d.material.color.setHex(Math.sin(t * 6 - i) > 0 ? 0xffc845 : 0xfff1dc); });
      const ru = t - P.y1833; ukB.scale.setScalar(.55 * (1 + .25 * land(ru)));
    }
    if (C.visible) {
      const n = Math.round(NS * eout(pr(t, P.v1513, P.v1513 + 1.6))); for (let i = 0; i < NS; i++) setR(siC, i, -2.4 + .03 * Math.sin(i * 1.7), .01 + i * .0028, .4 + .03 * Math.cos(i * 2.3), i < n ? 1 : .001, 0, .06 * Math.sin(i * .37), 0); siC.instanceMatrix.needsUpdate = true; siC.userData.top.position.y = .02 + n * .0028;
      noC.forEach((b, i) => { const u = t - P.tres - i * .22; b.visible = u > 0; b.position.y = .03 + i * .03 + Math.max(0, 2.5 * (1 - cl(u / .35))); });
      pgC.forEach((p) => { const k = p.userData.k, w = (t - P.S2) * .6 - k * .45; p.position.z = Math.max(.9, 2.6 + k * 1.1 - Math.max(0, w)); p.position.x = .95 + .1 * k; pAnim(p, t + k, { walk: 1, look: .3, wow: t > P.tres ? 1 : 0 }); });
    }
    if (D.visible) {
      const du = t - P.onu; docD.visible = du > -.1; docD.position.y = mix(9, 3.6, eout(du / .5)) + .08 * Math.sin(t * 2); docD.rotation.z = .06 * Math.sin(t * 1.4); docD.lookAt(cam.position);
      hAnim(hD, t, { up: t > P.neg && t < P.neg + 1.2, look: .4, nod: t > P.S3 && t < P.neg }); globeD.userData.s.rotation.y = t * .8; chairUK.rotation.z = .02 * Math.sin(t * 3);
    }
    if (E.visible) {
      foam(foE, t); pierE.forEach((s) => { const k = s.userData.k, u = t - P.puerto - k * .12; s.visible = u > 0; s.position.y = Math.max(0, 2.2 * (1 - cl(u / .25))) + .1 * land(u - .25); });
      craneE.userData.arm.rotation.y = .5 * Math.sin(t * .7); flameE.scale.set(1 + .15 * Math.sin(t * 17), 1 + .3 * Math.sin(t * 13), 1);
      const pu = t - P.petro; platE.visible = pu > -.3; platE.position.y = mix(-9, 0, eout((pu + .3) / .6));
    }
    if (F.visible) {
      hAnim(hF, t, { up: t > P.alianza, jump: t > P.rec ? 1 : 0, look: .3 }); eAnim(eF, t, { up: t > P.alianza ? .6 : .2, hold: t > P.alianza ? 1 : 0, look: -.3 });
      const qu = t - P.rec; qF.visible = qu > 0; qF.scale.setScalar(Math.max(.01, damp(qu, 10, 4))); qF.position.y = 4.6 + .12 * Math.sin(t * 3); qF.lookAt(cam.position);
    }
    if (G.visible) {
      const tl = .18 * Math.sin((t - P.S6) * 2.6); armG.rotation.z = tl; panL.rotation.z = -tl; panR.rotation.z = -tl;
      pAnim(pgG, t, { up: t > P.segu, wow: .6, look: .3 }); hAnim(hG, t, { up: t > P.segu, jump: t > P.segu ? 1 : 0, look: .4 });
    }
  } };
}
