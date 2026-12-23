// Puerto de Chancay (China en Sudamérica, PARTE 2): cuatro decorados. Esquemas, no a escala (salvo el globo, Natural Earth 1:110m).
//  PUERTO (x=0): muelle con 3 grúas pórtico, portacontenedores, patio, pueblo en la loma del desierto, pelícano capitán, lupa de EE.UU.,
//    "torta" de 10 contenedores (60 % rojos), lluvia de billetes, y DOS ESCÁNERES de aduana con bandera de EE.UU. y camión con rayos X.
//  RECAP (500): antena de Neuquén con el piche (de neuquen.js) · TRIBUNAL (1000): mesa con maqueta del puerto, mazo, lupa peruana que se va y vuelve, banderas EE.UU./China
//  GLOBO (1500): ruta Chancay–Shanghái directa (verde) vs. la vieja con trasbordo (roja), barco que cruza el Pacífico.
// Reusables: pelican(par, s) pelícano con gorra de capitán (mira a +z), crane(par) grúa pórtico (u.tr trolley, u.sp spreader), ship(par, L), scanner(par).
import { LAND, PERU, CHINA, USA } from './_world110.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.6, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const glow = (c, o = {}) => basic({ color: c, ...o });
  scene.add(new T.HemisphereLight(0xf4fbff, 0xc9a978, 1.45)); const sun = new T.DirectionalLight(0xfff0dc, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -30; c.right = c.top = 30; c.far = 180; } scene.add(sun, sun.target);
  const RED = 0xe8433a, white = toon(0xffffff), cre = toon(0xfff1de), redM = toon(RED), red2 = toon(0xa82a22), gold = toon(0xf5c542), ink = toon(0x15223d), navy = toon(0x1d3b6e), grey = toon(0xb9c2d0), grey2 = toon(0x56607a), conc = toon(0xd9d3c7), sand = toon(0xe9c98f), sand2 = toon(0xd2a96a), turq = toon(0x1fb3b5), must = toon(0xf6b731), wood = toon(0xa9683a), wood2 = toon(0x6d4326), orange = toon(0xff8a2a), grn = toon(0x3aa860);
  const flags = [], flagOn = (par, x, y, z, tex, s = 1) => { const g = grp(x, y, z, par); cyl(.05, .05, 2.6, white, 0, 1.3, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, 2.1, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLU = ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#d23a3a'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 115, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.arc(14 + i * 22, 14 + j * 23, 4.5, 0, 7); x.fill(); } });
  const FLCN = ctex(270, 180, (x) => { x.fillStyle = '#e63b2e'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd84a'; const st = (cx, cy, r, a0 = 0) => { x.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? r * .4 : r, a = -Math.PI / 2 + a0 + i * Math.PI / 5; x.lineTo(cx + rr * Math.cos(a), cy + rr * Math.sin(a)); } x.fill(); }; st(48, 50, 28); st(98, 22, 9, .5); st(116, 42, 9, .2); st(116, 70, 9, -.2); st(98, 88, 9, -.5); });
  const FLPE = ctex(270, 180, (x) => { x.fillStyle = '#d91023'; x.fillRect(0, 0, 90, 180); x.fillRect(180, 0, 90, 180); x.fillStyle = '#fff'; x.fillRect(90, 0, 90, 180); });
  const FLAR = ctex(270, 180, (x) => { x.fillStyle = '#74b9ea'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#f2b134'; x.beginPath(); x.arc(135, 90, 20, 0, 7); x.fill(); });
  const stars = (par, n, R, y0 = 10) => { const g = new T.BufferGeometry(), a = []; for (let i = 0; i < n; i++) { const th = (i * 2.399) % 6.283, ph = .12 + ((i * .618) % 1) * 1.2; a.push(R * Math.cos(th) * Math.cos(ph), y0 + R * Math.sin(ph), R * Math.sin(th) * Math.cos(ph)); } g.setAttribute('position', new T.Float32BufferAttribute(a, 3)); const s = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: .55, sizeAttenuation: true })); par.add(s); return s; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15223d'; x.strokeText('?', 128, 228); x.fillStyle = '#f6b731'; x.fillText('?', 128, 228); });
  const exT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15223d'; x.strokeText('!', 128, 228); x.fillStyle = '#e8433a'; x.fillText('!', 128, 228); });
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };

  // ---- contenedor de juguete (2 × 0,9 × 0,9) con canaletas; cMat(color) cachea materiales
  const CM = {}, cMat = (c) => CM[c] || (CM[c] = toon(0xffffff, { map: ctex(128, 64, (x) => { x.fillStyle = '#' + c.toString(16).padStart(6, '0'); x.fillRect(0, 0, 128, 64); x.fillStyle = 'rgba(0,0,0,.18)'; for (let i = 4; i < 128; i += 9) x.fillRect(i, 3, 3, 58); x.fillStyle = 'rgba(255,255,255,.25)'; x.fillRect(0, 0, 128, 3); }) }));
  const CC = [0xe8433a, 0x1fb3b5, 0xf6b731, 0x1d3b6e, 0xff8a2a, 0x3aa860, 0xf2efe6];
  const cont = (par, x, y, z, c, s = 1) => { const b = box(2 * s, .9 * s, .9 * s, cMat(c), x, y, z, par); return b; };
  // ---- grúa pórtico (STS). Patas en el muelle (z −1,4…+0,6), pluma hacia +z sobre el barco. u.tr trolley (z), u.sp spreader (y), u.box contenedor colgado
  function crane(par, x, z, cn = false) {
    const g = grp(x, 0, z, par), u = {}; const m = white, r = redM;
    for (const [a, b] of [[-1.3, -1.6], [1.3, -1.6], [-1.3, 1.0], [1.3, 1.0]]) { box(.3, 7.2, .3, m, a, 3.6, b, g); box(.5, .3, .5, ink, a, .15, b, g); }
    for (const y of [2.6, 7.2]) { box(2.9, .35, .35, r, 0, y, -1.6, g); box(2.9, .35, .35, r, 0, y, 1.0, g); box(.35, .35, 2.9, m, -1.3, y, -.3, g); box(.35, .35, 2.9, m, 1.3, y, -.3, g); }
    for (const q of [-1, 1]) { const d = box(.14, .14, 3.6, m, q * 1.3, 5.0, -.3, g); d.rotation.x = .95; }
    // pluma
    box(1.0, .5, 15, m, 0, 7.7, 4.2, g); box(1.02, .12, 15, r, 0, 8.0, 4.2, g); const bk = box(1.0, .5, 4, m, 0, 7.7, -4.2, g);
    box(1.5, 1.4, 2.0, must, 0, 9.0, -4.6, g); // contrapeso / sala de máquinas
    const ap = box(.3, 3.2, .3, m, 0, 9.6, -.3, g); for (const zz of [-4.6, 10.5]) { const L = Math.hypot(11.2 - 7.9, zz + .3); const st = cyl(.05, .05, L, ink, 0, (11.2 + 7.9) / 2, (zz - .3) / 2, g, 6); st.rotation.x = Math.atan2(zz + .3, 11.2 - 7.9) * -1 + 0; st.rotation.x = -Math.atan2(zz + .3, 11.2 - 7.9); }
    const cab = box(.9, .7, .9, cre, .3, 7.1, 1.5, g); box(.7, .35, .05, toon(0x7fdcf5), .3, 7.15, 1.96, g);
    u.tr = grp(0, 7.35, 3, g); box(1.2, .35, .9, must, 0, 0, 0, u.tr);
    u.sp = grp(0, -3, 0, u.tr); u.cab = []; for (const q of [-1, 1]) { const c = cyl(.03, .03, 1, ink, q * .3, 0, 0, u.tr, 5); u.cab.push(c); }
    box(2.1, .16, .95, must, 0, 0, 0, u.sp); u.box = cont(u.sp, 0, -.55, 0, CC[(x * 7 + 21) % 7 | 0]);
    if (cn) u.flag = flagOn(g, -.4, 9.8, -4.6, FLCN, 1.1);
    g.userData = u; return g;
  }
  const crAnim = (g, t, ph, on = 1) => { const u = g.userData, c = ((t * .23 + ph) % 1); // ciclo: baja al barco, sube, va al muelle, baja, sube, vuelve
    const zz = c < .5 ? mix(5.2, -.6, ease(pr(c, .18, .42))) : mix(-.6, 5.2, ease(pr(c, .68, .92))); const dn = Math.max(Math.sin(Math.PI * pr(c, 0, .16)), Math.sin(Math.PI * pr(c, .5, .66)));
    u.tr.position.z = on ? zz : 3; const L = 2.2 + 3.2 * dn * on; u.sp.position.y = -L; u.cab.forEach((k) => { k.scale.y = L; k.position.y = -L / 2; }); u.box.visible = c > .08 && c < .58; };
  // ---- portacontenedores (eje x), proa a +x
  function ship(par, L = 19) {
    const g = grp(0, 0, 0, par), u = {}; const s = new T.Shape(); s.moveTo(-L / 2, -1.7); s.lineTo(L / 2 - 2.2, -1.7); s.quadraticCurveTo(L / 2 + .6, 0, L / 2 - 2.2, 1.7); s.lineTo(-L / 2, 1.7); s.closePath();
    const hg = new T.ExtrudeGeometry(s, { depth: 2.2, bevelEnabled: false }); hg.rotateX(-Math.PI / 2); hg.translate(0, -1.2, 0);
    mesh(hg, navy, 0, 0, 0, g); const bg = hg.clone(); const lo = mesh(bg, red2, 0, -.55, 0, g); lo.scale.set(1.002, .45, 1.01);
    box(L - 2.6, .1, 3.3, grey2, -1.1, 1.05, 0, g); const wt = box(L - 2.5, .14, 3.45, white, -1.1, .82, 0, g);
    const br = grp(-L / 2 + 1.4, 1.0, 0, g); box(1.5, 3.2, 3.0, cre, 0, 1.6, 0, br); box(1.55, .45, 3.2, toon(0x2a3b55), .05, 2.9, 0, br); box(.8, .2, 4.2, cre, .2, 3.25, 0, br); const fu = box(.8, 1.2, .9, redM, -.6, 3.8, 0, br); box(.82, .25, .92, ink, -.6, 4.35, 0, br);
    u.cs = []; for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) for (let k = 0; k < 2 + ((i + j) % 2); k++) { const c = cont(g, -L / 2 + 3.6 + i * 2.25, 1.55 + k * .92, -1.0 + j * 1.0, CC[(i * 3 + j * 5 + k) % 7], 1); c.scale.z = 1.05; u.cs.push(c); }
    g.userData = u; return g;
  }
  // ---- pelícano peruano con gorra de capitán (mira a +z)
  function pelican(par, s = 1) {
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {}; const fw = toon(0xf4f1ea), fg = toon(0x8a8f9c), fd = toon(0x4a4f5e), bk = toon(0xffb22e), pouch = toon(0xff7a3a), legM = toon(0x3a3f4e);
    const bd = grp(0, 1.25, 0, g); u.bd = bd; sph(.62, fg, 0, 0, -.05, bd, 22).scale.set(.9, 1.05, 1.15); const chest = sph(.5, fw, 0, .1, .22, bd, 18); chest.scale.set(.85, 1, .8);
    u.w = [-1, 1].map((q) => { const w = grp(q * .5, .2, -.05, bd); const m = sph(.45, fd, 0, -.15, 0, w, 14); m.scale.set(.32, .9, 1.1); return w; }); const tl = mesh(new T.ConeGeometry(.25, .6, 8), fd, 0, -.3, -.75, bd); tl.rotation.x = -2.0;
    const nk = grp(0, .55, .25, bd); u.nk = nk; const n1 = mesh(new T.CapsuleGeometry(.17, .7, 6, 12), fw, 0, .4, 0, nk); n1.rotation.x = .15;
    const h = grp(0, .95, .12, nk); u.h = h; sph(.3, fw, 0, 0, 0, h, 18).scale.set(.95, .95, 1.1);
    const bkG = grp(0, -.05, .25, h); u.bk = bkG; const up = mesh(new T.ConeGeometry(.09, 1.25, 10), bk, 0, 0, .62, bkG); up.rotation.x = Math.PI / 2; up.scale.x = 1.4; const pu = sph(.28, pouch, 0, -.17, .55, bkG, 14); pu.scale.set(.7, .55, 1.5); u.pu = pu; sph(.07, toon(0xd84a2a), 0, -.02, 1.24, bkG, 8);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .19, .08, .16, h); sph(.09, white, 0, 0, 0, e, 10); sph(.05, ink, 0, 0, .06, e, 8); u.eyes.push(e); }
    const cap = grp(0, .24, -.02, h); cyl(.3, .32, .22, white, 0, .06, 0, cap, 20); cyl(.31, .31, .08, navy, 0, -.04, 0, cap, 20); const vz = mesh(new T.CylinderGeometry(.26, .26, .04, 20, 1, false, -Math.PI / 2, Math.PI), ink, 0, -.07, .12, cap); vz.scale.z = 1.3; sph(.06, gold, 0, .02, .31, cap, 8); cap.rotation.x = -.12;
    u.legs = []; for (const q of [-1, 1]) { const l = cyl(.06, .06, .7, legM, q * .22, .45, 0, g, 8); u.legs.push(l); const f = box(.32, .06, .38, bk, q * .22, .06, .1, g); }
    g.userData = u; return g;
  }
  const peAnim = (g, t, o = {}) => { const u = g.userData; u.bd.position.y = 1.25 + .03 * Math.sin(t * 3) + (o.hop ? .25 * hop(t, 9) : 0); u.nk.rotation.x = .08 * Math.sin(t * 2.2) + (o.nod || 0) * .25 * Math.sin(t * 12); u.h.rotation.y = .25 * Math.sin(t * 1.4) + (o.look || 0); u.bk.rotation.x = (o.talk ? -.12 * hop(t, 8) : 0); u.pu.scale.y = .55 + (o.talk ? .2 * hop(t, 8) : 0); u.w.forEach((w, i) => { w.rotation.z = (i ? -1 : 1) * ((o.flap || 0) * (.6 + .5 * Math.sin(t * 16))); }); const e = 1 + .5 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); };
  // ---- lupa gigante (supervisión): aro + vidrio + mango con franjas
  function lupa(par, tex) { const g = grp(0, 0, 0, par); const r = mesh(new T.TorusGeometry(2, .28, 12, 48), ink, 0, 0, 0, g); const gl = mesh(new T.CircleGeometry(2, 48), basic({ color: 0xbff4ff, transparent: true, opacity: .35, side: T.DoubleSide }), 0, 0, 0, g, false); const hd = grp(0, -2.1, 0, g); const hm = mesh(new T.CylinderGeometry(.32, .38, 3.2, 16), toon(0xffffff, { map: tex }), 0, -1.6, 0, hd); g.userData.gl = gl; return g; }
  const strT = (cols) => ctex(64, 256, (x) => { cols.forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 256 / cols.length, 64, 256 / cols.length + 1); }); });
  // ---- escáner de aduana (pórtico) con bandera de EE.UU.
  function scanner(par, x, z) { const g = grp(x, 0, z, par); const m = toon(0xfff1de); box(.6, 4.2, .9, m, -2.2, 2.1, 0, g); box(.6, 4.2, .9, m, 2.2, 2.1, 0, g); box(5.0, .8, .95, m, 0, 4.4, 0, g); box(5.02, .22, .97, toon(0x2c4a9a), 0, 4.0, 0, g); const tri = []; for (const q of [-1, 1]) { const w = box(.08, 3.4, .5, glow(0xffe04a), q * 1.88, 2.0, 0, g); w.castShadow = false; tri.push(w); } const ra = box(.15, .15, .15, glow(0xff3a3a), 0, 4.95, 0, g); const f = plane(1.8, 1.2, FLU, 0, 5.6, 0, g); g.userData = { tri, ra, f }; return g; }
  function truck(par) { const g = grp(0, 0, 0, par), u = {}; box(1.3, 1.1, 1.1, redM, 1.6, .8, 0, g); box(.5, .5, 1.12, toon(0x7fdcf5), 2.0, 1.05, 0, g); box(3.4, .2, 1.0, ink, -.3, .32, 0, g); for (const xx of [-1.4, -.4, 1.7]) for (const q of [-1, 1]) { const w = cyl(.28, .28, .2, ink, xx, .28, q * .5, g, 14); w.rotation.x = Math.PI / 2; }
    u.c = cont(g, -.5, .9, 0, 0x1fb3b5, 1.15); u.x = grp(-.5, .9, 0, g); const xm = basic({ color: 0x8ff0ff, transparent: true, opacity: .55 }); box(2.32, 1.05, 1.06, xm, 0, 0, 0, u.x).castShadow = false; for (let i = 0; i < 5; i++) { const b = box(.32, .3 + (i % 2) * .2, .3, glow(0x1d3b6e), -.8 + i * .4, -.2, (i % 3 - 1) * .2, u.x); b.castShadow = false; } sph(.18, glow(0xffe04a), .5, .15, 0, u.x, 10); u.x.visible = false; g.userData = u; return g; }

  // ================= A. PUERTO (x=0). Muelle en z∈[−9,0] (y=.4), mar en z>0. Barco atracado en z=3.4
  const A = grp(0, 0, 0, scene); let shp, cr = [], pel, lupU, pie = [], bills = [], scans = [], trk, wsA = [], hillT, qA; {
    const sea = mesh(new T.PlaneGeometry(600, 600), lam(0x2b8fc4), 0, -.45, 100, A); sea.rotation.x = -Math.PI / 2;
    for (let i = 0; i < 80; i++) { const b = box(1.4 + (i % 3) * .6, .02, .07, basic({ color: 0xd8f6ff }), -40 + (i * 13.7 % 80), -.42, 1 + (i * 7.1 % 40), A); b.castShadow = false; b.userData.k = i; wsA.push(b); }
    box(120, 1.0, 12, conc, 10, -.1, -6, A); box(120, .12, .5, must, 10, .45, -.3, A); for (let i = 0; i < 30; i++) cyl(.12, .16, .3, ink, -30 + i * 2.5, .55, -.6, A, 8);
    const dz = mesh(new T.PlaneGeometry(600, 300), lam(0xe2bf86), 0, .38, -160, A); dz.rotation.x = -Math.PI / 2;
    // patio de contenedores
    for (let i = 0; i < 9; i++) for (let j = 0; j < 3; j++) { const n = 1 + ((i * 5 + j * 3) % 3); for (let k = 0; k < n; k++) cont(A, -14 + i * 2.3, .85 + k * .92, -4.2 - j * 1.1, CC[(i + j * 2 + k) % 7]); }
    // loma con el pueblo de Chancay y cerros del desierto
    hillT = grp(0, 0, -30, A); { const h = sph(1, lam(0xe0b47a), 0, -2, 0, hillT, 32); h.scale.set(26, 7, 10); const HC = [0xfff1de, 0xf6b731, 0x7fd0d0, 0xff9e7a, 0xffffff, 0xc5e08a]; for (let i = 0; i < 40; i++) { const a = (i * 2.4) % 6.28, r = 4 + (i * 3.1 % 17), x = -18 + (i * 7.3 % 36), z = 4 - (i * 1.7 % 6); const y = 4.6 * Math.sqrt(Math.max(0, 1 - (x / 26) ** 2 - (z / 10) ** 2)) - 1.4; const c = toon(HC[i % 6]); box(1.2, .9, 1.0, c, x, y + .2, z, hillT); box(1.3, .12, 1.1, toon(0xc5502c), x, y + .7, z, hillT); } }
    for (const [x, z, r, h] of [[-60, -70, 30, 14], [-10, -85, 40, 20], [50, -75, 34, 16], [90, -60, 28, 12]]) { const s = sph(1, lam(0xc99a62), x, -3, z, A, 24); s.scale.set(r, h, 12); s.castShadow = false; }
    shp = ship(A, 19); shp.position.set(-1, 0, 3.4);
    cr = [crane(A, -6, 0, true), crane(A, 0, 0), crane(A, 6, 0)];
    flagOn(A, 12, .4, -1.5, FLPE, 1.3); flagOn(A, -12, .4, -1.5, FLCN, 1.3);
    pel = pelican(A, 1.0); { cyl(.42, .5, 2.6, wood2, 11.5, .2, 7.2, A, 14); cyl(.56, .56, .16, wood, 11.5, 1.5, 7.2, A, 14); const rp = mesh(new T.TorusGeometry(.5, .08, 8, 20), must, 11.5, .6, 7.2, A); rp.rotation.x = Math.PI / 2; } pel.position.set(11.5, 1.55, 7.2); pel.rotation.y = .35;
    lupU = lupa(A, strT(['#d23a3a', '#fff', '#d23a3a', '#fff', '#2c4a9a', '#2c4a9a'])); lupU.visible = false;
    // TORTA de 10 contenedores (x=40): 6 se pintan de rojo con estrella
    const PIE = grp(40, .4, -3, A); for (let i = 0; i < 10; i++) { const c = cont(PIE, (i % 5 - 2) * 2.15, .45 + Math.floor(i / 5) * .95, 0, 0xf2efe6, 1); c.userData.i = i; pie.push(c); } anchor('pie', PIE, 0, 2.6, 0); anchor('pie6', PIE, -2.3, 2.6, 0); anchor('pie4', PIE, 3.4, 1.6, 0);
    const starT = ctex(128, 64, (x) => { x.fillStyle = '#e8433a'; x.fillRect(0, 0, 128, 64); x.fillStyle = 'rgba(0,0,0,.18)'; for (let i = 4; i < 128; i += 9) x.fillRect(i, 3, 3, 58); x.fillStyle = '#ffd84a'; x.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 9 : 22, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(64 + r * Math.cos(a), 32 + r * Math.sin(a)); } x.fill(); });
    pie.forEach((c) => { c.userData.m0 = c.material; c.userData.m1 = toon(0xffffff, { map: starT }); });
    const bT = ctex(128, 64, (x) => { x.fillStyle = '#6fc07a'; x.fillRect(0, 0, 128, 64); x.strokeStyle = '#2e7a3e'; x.lineWidth = 6; x.strokeRect(5, 5, 118, 54); x.fillStyle = '#2e7a3e'; x.font = `400 44px ${FF}`; x.textAlign = 'center'; x.fillText('$', 64, 48); });
    for (let i = 0; i < 46; i++) { const b = plane(1.2, .6, bT, 40 + (i * 3.7 % 14) - 7, 0, -3 + (i * 2.3 % 6) - 3, A); b.userData.k = i; bills.push(b); }
    // ESCÁNERES (x=80) y camión
    scans = [scanner(A, 76, -3), scanner(A, 84, -3)]; trk = truck(A); anchor('scan', scans[0], 0, 6.4, 0); anchor('scan2', scans[1], 0, 6.4, 0);
    qA = plane(3, 3, qT, 0, 0, 0, A, { transparent: true }); qA.visible = false;
    anchor('pel', pel, 0, 3.4, 0); anchor('crane', cr[0], 0, 10.5, -2); anchor('ship', shp, 3, 4.2, 0); anchor('town', hillT, 0, 6, 0); anchor('lupa', lupU, 0, 2.4, 0); anchor('money', A, 40, 5, -3);
  }
  // ================= B. RECAP: antena de Neuquén con el piche (x=500), de noche
  const B = grp(500, 0, 0, scene); let dB, pB; { const steppe = lam(0xc9b27a); const fl = mesh(new T.PlaneGeometry(400, 400), steppe, 0, 0, -40, B); fl.rotation.x = -Math.PI / 2; stars(B, 400, 120, 0);
    for (let i = 0; i < 40; i++) { const b = sph(.35 + (i % 4) * .12, toon(i % 3 ? 0xe0c46a : 0xa8925e), -20 + (i * 37) % 40, .05, 8 - (i * 53) % 40, B, 7); b.scale.y = .55; }
    dB = grp(0, 0, -2, B); { const ped = cyl(1.8, 2.2, 3.8, conc, 0, 1.9, 0, dB, 24); const az = grp(0, 3.8, 0, dB); box(3, 1.4, 2.4, white, 0, .9, -.3, az); for (const q of [-1, 1]) box(.4, 2.6, 1.2, white, q * 1.7, 2.5, 0, az); const el = grp(0, 3.8, 0, az); el.rotation.x = -.85; const R = 5, F = 2.2, pts = []; for (let i = 0; i <= 24; i++) { const r = R * i / 24; pts.push(new T.Vector2(Math.max(.01, r), r * r / (4 * F))); } const pg = new T.LatheGeometry(pts, 64); pg.rotateX(Math.PI / 2); mesh(pg, toon(0xffffff, { side: T.DoubleSide }), 0, 0, .6, el); mesh(new T.TorusGeometry(R, .09, 8, 64), redM, 0, 0, .6 + R * R / (4 * F), el); const sub = cyl(.6, .3, .35, white, 0, 0, .6 + F + .35, el, 18); sub.rotation.x = Math.PI / 2;
      dB.userData.rings = []; for (let i = 0; i < 5; i++) { const r = mesh(new T.TorusGeometry(1, .07, 6, 40), glow(0x4dffa0, { transparent: true, opacity: .8 }), 0, 0, F, el, false); r.userData.k = i; dB.userData.rings.push(r); } dB.userData.az = az; }
    const shell = toon(0xc98f5a), shell2 = toon(0x9c6a3e), pink = toon(0xf2a7a0); pB = grp(2.4, 1.05, 6.5, B); { const rk = sph(1.3, toon(0x9a7d66), 0, -1.35, 0, pB, 10); rk.scale.set(1.2, 1.1, 1); const sh = sph(.75, shell, 0, .55, 0, pB, 24); sh.scale.set(.85, .75, 1.15); for (let i = 0; i < 6; i++) { const b = mesh(new T.TorusGeometry(.66, .05, 6, 24, Math.PI), shell2, 0, .55, -.55 + i * .22, pB); b.scale.set(.95, .85, 1); } const h = grp(0, .7, .85, pB); const hd = mesh(new T.ConeGeometry(.32, .75, 16), shell, 0, 0, .25, h); hd.rotation.x = Math.PI / 2; sph(.3, shell, 0, .02, -.05, h, 14); for (const q of [-1, 1]) { const e = grp(q * .17, .14, .12, h); sph(.09, white, 0, 0, 0, e, 10); sph(.05, ink, 0, 0, .05, e, 8); const c = cyl(.15, .15, .14, toon(0x4dffa0), q * .34, .05, -.1, h, 16); c.rotation.z = Math.PI / 2; } const band = mesh(new T.TorusGeometry(.36, .055, 8, 24, Math.PI), ink, 0, .1, -.1, h); band.rotation.y = Math.PI / 2; pB.userData.h = h; } pB.rotation.y = .3;
    flagOn(B, -5, 0, 2, FLAR, 1.2); anchor('dish', dB, 0, 11, 0); anchor('pB', pB, 0, 1.8, 0);
  }
  // ================= C. TRIBUNAL (x=1000): mesa de madera, maqueta del puerto, mazo, lupa peruana, banderas
  const C = grp(1000, 0, 0, scene); let gav, lupP, fUS, fCN, qC, exC, pelC; { box(70, 1, 50, wood, 0, -.5, 0, C); for (let i = -14; i < 14; i++) box(.05, .02, 50, wood2, i * 2.4, .01, 0, C);
    const mini = grp(0, 0, 0, C); box(9, .5, 4, conc, 0, .25, -.5, mini); const w = box(9, .2, 3, lam(0x2b8fc4), 0, .1, 3, mini); for (let i = 0; i < 6; i++) cont(mini, -3.5 + i * 1.4, .95, -1.5 + (i % 2) * 1.0, CC[i], .6); const s2 = ship(mini, 8); s2.scale.setScalar(.45); s2.position.set(0, .2, 2.6); const c2 = crane(mini, 1.5, 0); c2.scale.setScalar(.5); const c3 = crane(mini, -1.5, 0); c3.scale.setScalar(.5);
    const pl = grp(0, 0, 0, C); { const tx = ctex(512, 160, (x) => { x.fillStyle = '#fff1de'; x.fillRect(0, 0, 512, 160); x.fillStyle = '#15223d'; x.font = `400 92px ${FF}`; x.textAlign = 'center'; x.fillText('CHANCAY', 256, 118); }); const b = box(4.4, 1.3, .3, toon(0xffffff, { map: tx }), 0, .65, 2.8, pl); b.position.set(0, .65, 5.2); }
    gav = grp(3.4, 0, 5.0, C); { const hd = grp(0, 2.0, 0, gav); const hb = cyl(.55, .55, 1.6, wood2, 0, 0, 0, hd, 18); hb.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const r = cyl(.58, .58, .14, gold, q * .5, 0, 0, hd, 18); r.rotation.z = Math.PI / 2; } const hn = cyl(.14, .14, 2.6, wood, 0, 1.3, 0, hd, 10); gav.userData.hd = hd; cyl(1.1, 1.2, .3, wood2, 0, .15, 0, gav, 22); }
    lupP = lupa(C, strT(['#d91023', '#fff', '#d91023', '#fff', '#d91023', '#fff']));
    fUS = flagOn(C, -5.2, 0, -1.0, FLU, 1.6); fCN = flagOn(C, 3.6, 0, -1.2, FLCN, 1.6);
    qC = plane(2.6, 2.6, qT, 0, 0, 0, C, { transparent: true }); exC = plane(2.6, 2.6, exT, 0, 0, 0, C, { transparent: true });
    pelC = pelican(C, 1.0); pelC.position.set(-3.6, 0, 5.6); pelC.rotation.y = .5;
    anchor('gav', gav, 0, 3.4, 0); anchor('lupP', lupP, 0, 2.6, 0); anchor('fUS', fUS, .8, 4.6, 0); anchor('fCN', fCN, .8, 4.6, 0); anchor('mini', C, 0, 2.5, 0);
  }
  // ================= D. GLOBO (x=1500): Pacífico con ruta Chancay–Shanghái
  const D = grp(1500, 0, 0, scene), RG = 7; let globe, rN, rO, shipD, pCh, pSh, gl0; {
    stars(D, 600, 150, -40);
    const tex = ctex(2048, 1024, (x, w, h) => { x.fillStyle = '#1f6fae'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(255,255,255,.12)'; x.lineWidth = 2; for (let i = 0; i <= 36; i++) { x.beginPath(); x.moveTo(i * w / 36, 0); x.lineTo(i * w / 36, h); x.stroke(); } for (let j = 0; j <= 18; j++) { x.beginPath(); x.moveTo(0, j * h / 18); x.lineTo(w, j * h / 18); x.stroke(); }
      const X = (lo) => (lo + 180) / 360 * w, Y = (la) => (90 - la) / 180 * h; const poly = (rs, f, s) => rs.forEach((r) => { x.beginPath(); r.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](X(a), Y(b))); x.closePath(); x.fillStyle = f; x.fill(); if (s) { x.strokeStyle = s; x.lineWidth = 3; x.stroke(); } });
      poly(LAND, '#f2d39a', '#c9a35a'); poly(USA, '#9fc2e8', '#5b7fb0'); poly(CHINA, '#e8433a', '#a82a22'); poly(PERU, '#ff8a2a', '#b85a10'); });
    globe = grp(0, 0, 0, D); gl0 = mesh(new T.SphereGeometry(RG, 96, 64), toon(0xffffff, { map: tex }), 0, 0, 0, globe); const at = mesh(new T.SphereGeometry(RG * 1.04, 48, 32), basic({ color: 0x8fdcff, transparent: true, opacity: .14, side: T.BackSide }), 0, 0, 0, D, false);
    const V = (lo, la, r = RG) => { const u = (lo + 180) / 360, v = (90 - la) / 180; return new T.Vector3(-r * Math.cos(2 * Math.PI * u) * Math.sin(Math.PI * v), r * Math.cos(Math.PI * v), r * Math.sin(2 * Math.PI * u) * Math.sin(Math.PI * v)); };
    const arc = (pts, hgt, col, rad) => { const a = []; for (let k = 0; k < pts.length - 1; k++) { const p0 = V(...pts[k]).normalize(), p1 = V(...pts[k + 1]).normalize(); const n = 60; for (let i = 0; i <= n; i++) { const f = i / n; const q = new T.Vector3().copy(p0).lerp(p1, f).normalize().multiplyScalar(RG * (1.01 + hgt * Math.sin(Math.PI * f))); a.push(q); } } const cv = new T.CatmullRomCurve3(a); const m = mesh(new T.TubeGeometry(cv, 400, rad, 8), glow(col), 0, 0, 0, globe, false); m.userData.cv = cv; m.userData.n = m.geometry.index.count; return m; };
    // ruta directa (por el Pacífico: puntos intermedios para que no cruce Sudamérica) y ruta vieja con trasbordo en Manzanillo (México)
    rN = arc([[-77.3, -11.6], [-120, -5], [-170, 10], [160, 25], [121.6, 31.2]], .05, 0x4dffa0, .07);
    rO = arc([[-77.3, -11.6], [-104.3, 19.1], [-150, 32], [160, 35], [121.6, 31.2]], .07, 0xff4a4a, .055);
    const pin = (lo, la, c) => { const g = grp(0, 0, 0, globe); g.position.copy(V(lo, la, RG)); g.lookAt(0, 0, 0); const h = grp(0, 0, 0, g); h.rotation.x = -Math.PI / 2; sph(.32, toon(c), 0, .9, 0, h, 16); const k = mesh(new T.ConeGeometry(.2, .6, 12), toon(c), 0, .45, 0, h); k.rotation.x = Math.PI; return g; };
    pCh = pin(-77.3, -11.6, 0xff8a2a); pSh = pin(121.6, 31.2, 0xe8433a);
    shipD = grp(0, 0, 0, globe); { const s = ship(shipD, 19); s.scale.setScalar(.06); s.rotation.y = Math.PI / 2; }
    anchor('pCh', pCh, 0, 0, -1.5); anchor('pSh', pSh, 0, 0, -1.5); anchor('shipD', shipD, 0, 0, 0);
  }
  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const hemi = scene.children.find((o) => o.isHemisphereLight);
  const SKA = skT('#4fb4e8', '#bfe6f2', '#fff0d2'), SKB = skT('#1b1440', '#4a2f7a', '#ff9e6e'), SKC = skT('#3a2a4a', '#7a4a3a', '#e2a066'), SKD = skT('#050a1c', '#0b1638', '#1a2f5c');
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(3, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t));
    scene.background = [SKA, SKB, SKC, SKD][id]; hemi.intensity = id === 1 ? 1.0 : 1.45; sun.intensity = id === 1 ? 1.4 : 2.4; const sx = id * 500 + (id === 0 ? Math.round(x0 / 40) * 40 : 0); sun.position.set(sx + 10, 26, 18); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      wsA.forEach((b) => { const k = b.userData.k; b.position.x = -40 + ((k * 13.7 + t * 1.2) % 80); });
      shp.position.y = .06 * Math.sin(t * 1.3); shp.rotation.x = .01 * Math.sin(t * 1.1);
      cr.forEach((c, i) => crAnim(c, t, i * .31));
      peAnim(pel, t, { talk: t < P.uson ? 1 : 0, wow: t > P.uson && t < P.uson + 1.5 ? 1 : (t > P.scan ? 1 : 0), look: t > P.uson && t < P.uson + 2 ? -.6 : 0, flap: t > P.uson && t < P.uson + .8 ? 1 : 0, hop: t > P.q });
      // lupa de EE.UU. baja sobre el puerto
      const lu = t - P.uson; lupU.visible = lu > 0 && t < P.uson + 4; { const d = cl(lu / .45) ** 2; lupU.position.set(mix(-8, 5, ease(cl(lu / .6))), mix(16, 8.0, d) + .25 * Math.sin(t * 3) + .5 * land(lu - .45), 2.0); lupU.rotation.set(-.2, .7, .5 + .1 * Math.sin(t * 2)); lupU.scale.setScalar(1.3); }
      pie.forEach((c) => { const i = c.userData.i, red = (i % 5) < 3 && t > P.p60 + (i % 5) * .15 + Math.floor(i / 5) * .07; c.material = red ? c.userData.m1 : c.userData.m0; const u = t - (P.p60 + i * .12); c.position.y = .45 + Math.floor(i / 5) * .95 + ((i % 5) < 3 ? .5 * land(t - (P.p60 + (i % 5) * .15 + Math.floor(i / 5) * .07)) : 0) + (t < P.pie ? -30 : 1.2 * Math.exp(-(t - P.pie - i * .05) * 6) * (t > P.pie + i * .05 ? 1 : 30)); });
      bills.forEach((b) => { const k = b.userData.k, u = t - P.money - k * .03; b.visible = u > 0 && u < 4; b.position.y = Math.max(.42, 12 - u * 6 - (k % 5)); b.rotation.set(-Math.PI / 2 + (b.position.y > .45 ? Math.sin(t * 5 + k) * .8 : 0), k, b.position.y > .45 ? t * 3 + k : k); });
      scans.forEach((s, i) => { const u = t - P.scan - i * .25; const k = Math.max(.01, damp(u, 10, 4)); s.scale.set(1, k, 1); s.userData.ra.visible = (t * 3) % 1 < .5; const fu = t - P.usf - i * .2; s.userData.f.visible = fu > 0; s.userData.f.scale.setScalar(Math.max(.01, 1.3 * damp(fu, 10, 4))); s.userData.f.lookAt(cam.position); });
      { const u = ease(pr(t, P.trk, P.trk + 4.2)); trk.position.set(mix(70, 90, u), .4, -3); const inS = Math.abs(trk.position.x - .5 - 76) < 1.6 || Math.abs(trk.position.x - .5 - 84) < 1.6; trk.userData.x.visible = inS; trk.userData.c.visible = !inS; scans.forEach((s) => s.userData.tri.forEach((w) => { w.visible = inS; })); }
      qA.visible = t > P.q; qA.position.set(11.5, 5.4 + .3 * Math.sin(t * 3), 7.2); qA.lookAt(cam.position); qA.scale.setScalar(Math.max(.01, damp(t - P.q, 10, 4)));
    }
    if (B.visible) { dB.userData.az.rotation.y = .4 * Math.sin(t * .4); dB.userData.rings.forEach((r) => { const v = ((t * .7 + r.userData.k / 5) % 1); r.position.z = 2.4 + v * 16; r.scale.setScalar(1 + v * 3.5); r.material.opacity = (1 - v) * .85; }); pB.userData.h.rotation.y = .3 * Math.sin(t * 1.5); pB.position.y = 1.05 + .03 * Math.sin(t * 3); }
    if (C.visible) {
      const sw = (a) => { const u = t - a; return u > 0 && u < .7 ? (u < .18 ? -1.1 * (u / .18) : -1.1 + 1.1 * Math.min(1, (u - .18) / .5)) : 0; }; gav.userData.hd.rotation.x = 0; gav.rotation.z = 0; gav.userData.hd.rotation.z = (sw(P.gav1) + sw(P.gav2)) * -1;
      gav.userData.hd.position.y = 2.0; gav.scale.setScalar(1 + .12 * (land(t - P.gav1 - .18) + land(t - P.gav2 - .18)));
      // lupa peruana: sobre la maqueta; con el fallo de enero sale volando; con el de julio vuelve
      const off = ease(pr(t, P.gav1 + .2, P.gav1 + 1.0)) * (1 - ease(pr(t, P.gav2 + .1, P.gav2 + .8))); lupP.position.set(mix(-.5, -14, off), mix(5.2, 12, off) + .2 * Math.sin(t * 2.4), mix(1.2, -6, off)); lupP.rotation.set(-.9, .1, .3 + off * 2); lupP.scale.setScalar(1.25);
      const fu = t - P.wash, fc = t - P.chn; fUS.visible = fu > 0; fUS.position.y = mix(10, 0, cl(fu / .3) ** 2) + .4 * land(fu - .3); fCN.visible = fc > 0; fCN.position.y = mix(10, 0, cl(fc / .3) ** 2) + .4 * land(fc - .3);
      exC.visible = fc > 0 && t < P.gav2 - .3; exC.position.set(4.6, 6.2 + .2 * Math.sin(t * 4), -1.8); exC.lookAt(cam.position); exC.scale.setScalar(Math.max(.01, damp(fc - .2, 10, 4)));
      qC.visible = t > P.apel; qC.position.set(0, 7.6 + .2 * Math.sin(t * 3), .5); qC.lookAt(cam.position); qC.scale.setScalar(Math.max(.01, damp(t - P.apel, 10, 4)));
      peAnim(pelC, t, { look: t > P.wash && t < P.chn ? -.7 : (t > P.chn && t < P.gav2 ? .7 : 0), wow: t > P.gav1 && t < P.gav1 + 1 ? 1 : 0, nod: t > P.apel ? 1 : 0 });
    }
    if (D.visible) {
      globe.rotation.y = mix(P.gr0 || 0, P.gr1 || 0, ease(pr(t, P.glo, P.glo + 3.5)));
      const o = ease(pr(t, P.old, P.old + 1.0)), fo = 1 - ease(pr(t, P.nw - .2, P.nw + .4)); rO.geometry.setDrawRange(0, Math.floor(rO.userData.n * o)); rO.material.transparent = true; rO.material.opacity = .25 + .75 * fo;
      const n = ease(pr(t, P.nw, P.nw + 1.6)); rN.geometry.setDrawRange(0, Math.floor(rN.userData.n * n)); rN.visible = n > 0;
      const sp = ease(pr(t, P.nw, P.nw + 2.4)); const cv = rN.userData.cv; const q = cv.getPointAt(Math.min(.999, sp)), q2 = cv.getPointAt(Math.min(1, sp + .002)); shipD.position.copy(q); shipD.lookAt(q2.clone().add(q2.clone().sub(q).multiplyScalar(0))); shipD.up.copy(q).normalize(); shipD.lookAt(q2); shipD.visible = t > P.nw;
      pCh.scale.setScalar(1 + .12 * Math.sin(t * 6)); pSh.scale.setScalar(t > P.sh ? Math.max(.01, damp(t - P.sh, 10, 4)) : .01);
    }
  } };
}
