// Isla Portillos: Nicaragua entró a Costa Rica y la excusa fue Google Maps (reel 25/12/2026). Ocho decorados (x = 0/500/.../3500), se elige por la x de la cámara.
//  GANCHO (0): humedal con el río, soldaditos de juguete que marchan, GUARDABARRANCO (Nicaragua) con casco, PERESOZO (Costa Rica), celular gigante con el mapa y el pin
//  SIN EJÉRCITO (500): tanque de juguete en un pedestal que recibe una X gigante + calendario 1948
//  MAPA (1000): Nicaragua y Costa Rica en relieve (Natural Earth), lago, río San Juan que se dibuja, draga y carpas en la desembocadura
//  CELULAR (1500): celular gigante: isla pintada de Nicaragua, línea mal puesta, sello ERROR, línea corregida y regla de 2,7 km
//  LA HAYA (2000): palacio + dos podios (¡INVASIÓN! vs. ¡ES NUESTRA!)   FALLO (2500): la isla con 3 canales, martillo gigante, bandera, sello
//  PAGO (3000): fajos de billetes que se apilan + árboles que brotan   CIERRE (3500)
// Reusables nuevos: perezoso() (CR), guarda() (guardabarranco, NI), soldier(), dredge(), tank(), phone(), gavel(), jungle().
import { GEO } from './_caribe.js';
export function build(T, scene, cam, p, K) {
  const P = Object.assign({}, p);
  cam.fov = 50; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), land = (u) => u <= 0 ? 0 : Math.abs(Math.sin(u * 13)) * Math.exp(-u * 6), hop = (t, f = 7) => Math.abs(Math.sin(t * f)), eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par, sh) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par, sh), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.55, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const word = (w, h, s, bg, fg, fs, bd) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(14, 14, w - 28, h - 28); } x.fillStyle = fg; x.textAlign = 'center'; const L = [].concat(s); L.forEach((l, i) => { x.font = `400 ${fs}px ${FF}`; x.fillText(l, w / 2, h / 2 + fs * .37 + (i - (L.length - 1) / 2) * fs * 1.16, w - 50); }); });
  const star = (x, cx, cy, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.fill(); };
  const stampT = (l1, l2, c = '#e23b3b') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.08); x.fillStyle = 'rgba(255,250,240,.92)'; x.fillRect(-300, -130, 600, 260); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-290, -120, 580, 240); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 ${l2 ? 120 : 130}px ${FF}`; x.fillText(l1, 0, l2 ? 24 : 50, 540); if (l2) { x.font = `400 62px ${FF}`; x.fillText(l2, 0, 98, 520); } });
  const SK = [skT('#3f9a8a', '#9fe0c8', '#fff1d0'), skT('#2f6fb0', '#9cc8f0', '#f4fbff'), skT('#0e1d3a', '#1f3f6e', '#2f5f8a'), skT('#ff8a5a', '#ffc49a', '#fff1e0'), skT('#3d5272', '#8ea4c2', '#e2e8f2'), skT('#2a8a7a', '#8fe0c0', '#f0fff4'), skT('#f0b23a', '#ffe08a', '#fff8e0'), skT('#e06a5a', '#ffb08a', '#ffe8c0')];
  scene.add(new T.HemisphereLight(0xfffaf0, 0x7a9a6a, 1.45)); const sun = new T.DirectionalLight(0xfff0d4, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -24; c.right = c.top = 24; c.far = 160; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe0303f), yel = toon(0xffc81e), steel = toon(0xb9c6d4), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), glass = toon(0x8fe3f7), gold = toon(0xffcc33), olive = toon(0x5f7a3a), olive2 = toon(0x3f5226), army = toon(0x6b8a3a), brick = toon(0xb5573a), brick2 = toon(0x8a3e2a), roof = toon(0x3f6f6a), blk = toon(0x22222a), leaf = toon(0x3f9a4a), leaf2 = toon(0x2f7a3a), mud = toon(0x7a5a3a), orange = toon(0xff7a2a), money = toon(0x7fbf6a);
  const FL = {
    CR: ctex(270, 180, (x) => { [['#002b7f', 0, 30], ['#ffffff', 30, 30], ['#ce1126', 60, 60], ['#ffffff', 120, 30], ['#002b7f', 150, 30]].forEach(([c, y, h]) => { x.fillStyle = c; x.fillRect(0, y, 270, h); }); x.fillStyle = '#ffffff'; x.beginPath(); x.ellipse(70, 90, 20, 22, 0, 0, 7); x.fill(); }),
    NI: ctex(270, 180, (x) => { ['#0067c6', '#ffffff', '#0067c6'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 60, 270, 60); }); x.fillStyle = '#2bb3d9'; x.beginPath(); x.moveTo(135, 70); x.lineTo(155, 108); x.lineTo(115, 108); x.closePath(); x.fill(); x.strokeStyle = '#c9a227'; x.lineWidth = 4; x.beginPath(); x.arc(135, 92, 26, 0, 7); x.stroke(); }) };
  const flags = [], flagOn = (par, k, x, y, z, s = 1) => { const g = grp(x, y, z, par); cyl(.06, .06, 3, white, 0, 1.5, 0, g, 8); const f = new T.PlaneGeometry(1.8, 1.2, 10, 1); f.translate(.95, 0, 0); g.userData.f = mesh(f, basic({ map: FL[k], side: T.DoubleSide }), 0, 2.4, 0, g); sph(.12, gold, 0, 3.05, 0, g, 10); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .14 * x * Math.sin(x * 3.4 - t * 8)); } a.needsUpdate = true; };
  const qT = ctex(256, 256, (x) => { x.textAlign = 'center'; x.font = `400 250px ${FF}`; x.lineWidth = 26; x.lineJoin = 'round'; x.strokeStyle = '#15202e'; x.strokeText('?', 128, 228); x.fillStyle = '#ffc81e'; x.fillText('?', 128, 228); });
  const rnd = (k) => { const x = Math.sin(k * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  const ground = (par, c) => { const gr = mesh(new T.PlaneGeometry(300, 300), lam(c), 0, 0, -20, par, false); gr.rotation.x = -Math.PI / 2; gr.receiveShadow = true; return gr; };
  const waterTex = () => { const t = ctex(64, 256, (x) => { const g = x.createLinearGradient(0, 0, 64, 0); g.addColorStop(0, '#1f8fd1'); g.addColorStop(.5, '#4fd6e8'); g.addColorStop(1, '#1f8fd1'); x.fillStyle = g; x.fillRect(0, 0, 64, 256); x.strokeStyle = 'rgba(255,255,255,.75)'; x.lineWidth = 5; for (let i = 0; i < 6; i++) { x.beginPath(); const y = i * 43 + 10, xo = (i * 23) % 40; x.moveTo(8 + xo * .3, y); x.quadraticCurveTo(32, y + 14, 56 - xo * .3, y + 4); x.stroke(); } }); t.wrapS = t.wrapT = T.RepeatWrapping; return t; };
  const waters = [], ribbon = (par, pts, w, y = .05, rep = 6) => { const cv = new T.CatmullRomCurve3(pts.map(([x, z]) => new T.Vector3(x, y, z))), N = 80, pos = [], uv = [], idx = []; for (let i = 0; i <= N; i++) { const u = i / N, p0 = cv.getPointAt(u), tg = cv.getTangentAt(u), nx = -tg.z, nz = tg.x, l = Math.hypot(nx, nz) || 1; pos.push(p0.x + nx / l * w / 2, y, p0.z + nz / l * w / 2, p0.x - nx / l * w / 2, y, p0.z - nz / l * w / 2); uv.push(0, u * rep, 1, u * rep); if (i < N) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); const tx = waterTex(); const m = mesh(g, basic({ map: tx, side: T.DoubleSide }), 0, 0, 0, par, false); m.userData = { tx, cv }; waters.push(m); return m; };
  const flowW = (t) => waters.forEach((m) => { m.userData.tx.offset.y = -t * .9; });
  const calT = (y, sub, c = '#ce1126') => ctex(512, 560, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 512, 560); x.fillStyle = c; x.fillRect(0, 0, 512, 150); x.fillStyle = '#fff'; x.textAlign = 'center'; x.font = `400 90px ${FF}`; x.fillText(sub, 256, 115, 470); x.fillStyle = '#15202e'; x.font = `400 260px ${FF}`; x.fillText(y, 256, 430, 480); x.strokeStyle = '#15202e'; x.lineWidth = 16; x.strokeRect(8, 8, 496, 544); for (const q of [140, 372]) { x.fillStyle = '#8a8f99'; x.fillRect(q - 10, -4, 20, 40); } });
  const sign = (par, tf, w = 1.7, h = 1.0) => { const g = grp(0, 0, 0, par); cyl(.05, .05, 2.2, wood2, 0, 1.1, 0, g, 8); const b = grp(0, 2.25, 0, g); box(w + .1, h + .1, .06, wood, 0, 0, 0, b); plane(w, h, tf, 0, 0, .035, b); g.userData.b = b; return g; };
  // selva barata: troncos + copas (InstancedMesh) en una franja detrás
  const jungle = (par, n, z0, z1, x0 = -14, x1 = 14, seed = 1) => { const tr = new T.InstancedMesh(new T.CylinderGeometry(.12, .18, 1, 6), lam(0x6d4326), n), c1 = new T.InstancedMesh(new T.IcosahedronGeometry(1, 0), noOL(new T.MeshLambertMaterial({ color: 0x3f9a4a, flatShading: true })), n), c2 = new T.InstancedMesh(new T.IcosahedronGeometry(1, 0), noOL(new T.MeshLambertMaterial({ color: 0x2f7a3a, flatShading: true })), n), m = new T.Matrix4(), q = new T.Quaternion(); for (let i = 0; i < n; i++) { const x = mix(x0, x1, rnd(i * 3 + seed)), z = mix(z0, z1, rnd(i * 7 + seed + 1)), h = 1.6 + rnd(i + seed * 5) * 2.2, r = .7 + rnd(i * 11 + seed) * .6; m.compose(new T.Vector3(x, h / 2, z), q, new T.Vector3(1, h, 1)); tr.setMatrixAt(i, m); m.compose(new T.Vector3(x, h + r * .4, z), q, new T.Vector3(r, r * .8, r)); (i % 2 ? c1 : c2).setMatrixAt(i, m); m.compose(new T.Vector3(x, -50, z), q, new T.Vector3(.01, .01, .01)); (i % 2 ? c2 : c1).setMatrixAt(i, m); } [tr, c1, c2].forEach((o) => par.add(o)); };
  const reeds = (par, n, x0, x1, z0, z1, seed = 2) => { for (let i = 0; i < n; i++) { const r = mesh(new T.ConeGeometry(.06, .7 + rnd(i + seed) * .5, 4), leaf, mix(x0, x1, rnd(i * 5 + seed)), .35, mix(z0, z1, rnd(i * 9 + seed)), par, false); r.rotation.z = (rnd(i * 13) - .5) * .4; } };
  // ---- PEREZOSO (Costa Rica); mira a +z
  function perezoso(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const fur = toon(0x9b7b5a), fur2 = toon(0x7a5a3e), face = toon(0xf3dcb8), u = {};
    const bd = mesh(new T.CapsuleGeometry(.45, .55, 8, 18), fur, 0, .95, 0, g); bd.scale.set(1, 1, .85); const be = sph(.32, toon(0xc9a882), 0, .9, .25, g, 14); be.scale.set(1, 1.25, .45);
    for (const q of [-1, 1]) { cyl(.11, .1, .4, fur2, q * .22, .2, .05, g, 10); }
    const h = grp(0, 1.78, .05, g); sph(.42, fur, 0, 0, 0, h, 20); const fc = sph(.33, face, 0, -.03, .17, h, 18); fc.scale.set(1.05, .85, .75);
    u.eyes = []; for (const q of [-1, 1]) { const pa = sph(.11, toon(0x4a3020), q * .14, .03, .37, h, 12); pa.scale.set(1.5, .75, .5); pa.rotation.z = q * -.35; const e = grp(q * .13, .04, .41, h); sph(.05, ink, 0, 0, 0, e, 10); sph(.017, white, .015, .02, .045, e, 6); u.eyes.push(e); }
    sph(.06, ink, 0, -.07, .44, h, 10).scale.set(1.3, .8, 1); const sm = mesh(new T.TorusGeometry(.08, .014, 6, 14, Math.PI), ink, 0, -.13, .42, h); sm.rotation.z = Math.PI;
    u.ar = [-1, 1].map((q) => { const a = grp(q * .45, 1.3, .05, g); mesh(new T.CapsuleGeometry(.11, .55, 4, 10), fur, 0, -.38, 0, a); for (let k = -1; k <= 1; k++) { const c = mesh(new T.ConeGeometry(.03, .18, 5), cream, k * .05, -.82, .04, a); c.rotation.x = Math.PI; } return a; });
    Object.assign(u, { h, bd }); g.userData = u; return g; }
  const zAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.25, 2.6, o.up || 0) + .3 * (o.cheer || 0) * Math.sin(t * 9 + i * 3)); a.rotation.x = -(o.hold || 0) * .9 + .05 * Math.sin(t * 1.3 + i); }); u.h.rotation.z = .12 * Math.sin(t * 1.6) + (o.tilt || 0); u.h.rotation.y = (o.look || 0) + .08 * Math.sin(t * .9); const e = 1 + .8 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); g.position.y = (o.jump ? .16 * hop(t, 6) : 0) + (o.base || 0); };
  // ---- GUARDABARRANCO (Nicaragua): pájaro turquesa con antifaz y cola de raquetas; mira a +z
  function guarda(par, s = 1, hat = 'army') { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const gr = toon(0x2fa38a), tq = toon(0x3fd0d0), ru = toon(0xd9772f), u = {};
    const bd = sph(.45, gr, 0, 1.0, 0, g, 20); bd.scale.set(.9, 1.05, 1.1); const be = sph(.34, ru, 0, .85, .2, g, 16); be.scale.set(.9, 1.1, .6);
    for (const q of [-1, 1]) { cyl(.035, .035, .5, ink, q * .15, .3, 0, g, 6); box(.18, .04, .22, ink, q * .15, .05, .06, g); }
    u.w = [-1, 1].map((q) => { const w = grp(q * .38, 1.15, -.05, g); const m = sph(.3, gr, q * .05, -.2, 0, w, 12); m.scale.set(.3, .9, .8); return w; });
    const tl = grp(0, .85, -.4, g); const tb = cyl(.035, .035, 1.2, tq, 0, -.5, -.25, tl, 6); tb.rotation.x = -.45; for (const q of [-1, 1]) { const r = sph(.13, tq, q * .07, -1.05, -.5, tl, 10); r.scale.set(.5, 1.2, .3); const r2 = sph(.06, ink, q * .07, -1.18, -.55, tl, 6); r2.scale.set(.8, .9, .5); } u.tl = tl;
    const h = grp(0, 1.55, .12, g); sph(.32, gr, 0, 0, 0, h, 18); const cr = sph(.26, tq, 0, .12, -.02, h, 14); cr.scale.set(1, .6, 1); const mk = box(.62, .12, .3, ink, 0, .02, .16, h);
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .16, .04, .28, h); sph(.075, white, 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .045, e, 8); sph(.015, white, .015, .02, .085, e, 6); u.eyes.push(e); }
    const bk = mesh(new T.ConeGeometry(.08, .38, 8), ink, 0, -.06, .45, h); bk.rotation.x = Math.PI / 2;
    if (hat === 'army') { const c = mesh(new T.SphereGeometry(.36, 16, 8, 0, 6.2832, 0, 1.45), olive, 0, .1, -.02, h); box(.8, .04, .8, olive2, 0, .07, -.02, h).scale.set(.95, 1, .95); u.hat = c; }
    if (hat === 'hard') { mesh(new T.SphereGeometry(.35, 16, 8, 0, 6.2832, 0, 1.5), yel, 0, .1, 0, h); cyl(.42, .42, .04, yel, 0, .1, .05, h, 18); }
    Object.assign(u, { h, bd }); g.userData = u; return g; }
  const gAnim = (g, t, o = {}) => { const u = g.userData; const f = o.flap || 0; u.w.forEach((w, i) => { const q = i ? 1 : -1; w.rotation.z = q * (.1 + f * (.6 + .6 * Math.sin(t * 22))) + q * (o.point && i ? 1.3 : 0); }); u.h.rotation.x = .08 * Math.sin(t * 5) + (o.nod || 0); u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.7); u.tl.rotation.x = .25 * Math.sin(t * 3); const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); g.position.y = (o.jump ? .2 * hop(t, 7) : 0) + (o.base || 0); };
  // ---- soldadito de juguete (verde, sin cara); mira a +z
  function soldier(par) { const g = grp(0, 0, 0, par); const u = {}; mesh(new T.CapsuleGeometry(.2, .42, 4, 10), army, 0, .78, 0, g); sph(.16, army, 0, 1.3, 0, g, 12); const hm = mesh(new T.SphereGeometry(.2, 12, 6, 0, 6.2832, 0, 1.5), olive, 0, 1.33, 0, g); box(.26, .3, .14, olive2, 0, .85, -.2, g);
    u.l = [-1, 1].map((q) => { const l = grp(q * .1, .45, 0, g); cyl(.07, .07, .45, olive2, 0, -.22, 0, l, 6); return l; }); const ri = box(.05, .05, .7, blk, .22, .9, .1, g); ri.rotation.x = -.9; g.userData = u; return g; }
  const sAnim = (g, t, w = 1, ph = 0) => { g.userData.l.forEach((l, i) => l.rotation.x = w * .6 * Math.sin(t * 9 + ph + i * Math.PI)); g.children[0].position.y = .78 + w * .04 * Math.abs(Math.sin(t * 9 + ph)); };
  // ---- celular gigante con pantalla de mapa (sin marcas)
  const mapT = () => ctex(512, 900, (x) => { x.fillStyle = '#cfe9b8'; x.fillRect(0, 0, 512, 900); x.fillStyle = '#a8d98a'; x.fillRect(0, 470, 512, 430); x.fillStyle = '#7cc4f0'; x.beginPath(); x.moveTo(380, 0); x.lineTo(512, 0); x.lineTo(512, 900); x.lineTo(470, 900); x.bezierCurveTo(430, 620, 400, 380, 380, 0); x.fill(); x.strokeStyle = '#4fa8e8'; x.lineWidth = 30; x.lineCap = 'round'; x.beginPath(); x.moveTo(0, 430); x.bezierCurveTo(140, 400, 250, 470, 400, 400); x.stroke(); x.lineWidth = 16; x.beginPath(); x.moveTo(300, 440); x.bezierCurveTo(350, 520, 400, 560, 440, 560); x.stroke(); x.fillStyle = 'rgba(255,255,255,.6)'; for (let i = 0; i < 6; i++) x.fillRect(30 + i * 60, 820, 40, 10); x.fillStyle = '#15202e'; x.font = `400 40px ${FF}`; x.textAlign = 'left'; x.fillText('NICARAGUA', 30, 200); x.fillText('COSTA RICA', 30, 700); x.fillStyle = '#ffffff'; x.fillRect(0, 0, 512, 60); x.fillStyle = '#9aa'; x.fillRect(30, 18, 300, 24); });
  function phone(par, w = 2.4, h = 4.4) { const g = grp(0, 0, 0, par); const fr = box(w, h, .22, blk, 0, h / 2, 0, g); const sc = plane(w * .9, h * .9, mapT(), 0, h / 2, .12, g); cyl(.06, .06, .02, steel2, 0, h * .965, .12, g, 10).rotation.x = Math.PI / 2; g.userData = { w, h, sc }; return g; }
  const pin = (par, c = 0xffc81e) => { const g = grp(0, 0, 0, par); const m = toon(c); sph(.3, m, 0, .62, 0, g, 16); const cn = mesh(new T.ConeGeometry(.24, .5, 16), m, 0, .3, 0, g); cn.rotation.x = Math.PI; sph(.12, white, 0, .64, .22, g, 10); return g; };
  function tank(par) { const g = grp(0, 0, 0, par); box(2.2, .6, 1.3, olive, 0, .65, 0, g); for (const q of [-1, 1]) { box(2.4, .45, .32, blk, 0, .32, q * .72, g); for (let i = 0; i < 4; i++) { const w = cyl(.18, .18, .34, steel2, -.8 + i * .53, .3, q * .72, g, 12); w.rotation.x = Math.PI / 2; } } const tu = grp(-.1, 1.1, 0, g); cyl(.5, .55, .4, olive2, 0, 0, 0, tu, 16); const br = cyl(.08, .08, 1.5, olive2, .95, .05, 0, tu, 8); br.rotation.z = Math.PI / 2; sph(.12, yel, -.1, .25, 0, tu, 8); return g; }
  function dredge(par) { const g = grp(0, 0, 0, par); box(2.6, .5, 1.3, orange, 0, .25, 0, g); box(2.7, .1, 1.4, ink, 0, .52, 0, g); box(.9, .8, .9, white, -.7, .95, 0, g); box(1.0, .1, 1.0, red, -.7, 1.4, 0, g); for (const q of [-1, 1]) box(.5, .25, .02, glass, -.7, 1.05, q * .46, g); const ar = grp(.5, .6, 0, g); const a = box(1.8, .14, .14, yel, .8, 0, 0, ar); ar.rotation.z = -.5; cyl(.12, .12, .4, steel2, 1.7, -.15, 0, ar, 10); const pp = cyl(.08, .08, 1.6, steel2, -1.2, .7, .45, g, 8); pp.rotation.z = 1.1; g.userData = { ar }; return g; }
  const mudP = [], mudPuff = (par, n = 10) => { const g = grp(0, 0, 0, par); for (let i = 0; i < n; i++) { const s = sph(.12 + (i % 3) * .04, mud, 0, 0, 0, g, 6); s.userData.k = i; } mudP.push(g); return g; };
  const mudAnim = (g, t, x0, y0, z0, dx) => g.children.forEach((s) => { const k = s.userData.k, u = ((t * .9 + k / 10) % 1); s.position.set(x0 + dx * u, y0 + 1.2 * Math.sin(Math.PI * u) - .3 * u, z0 + (k % 3 - 1) * .1); s.visible = u < .95; });
  function gavel(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const hd = cyl(.45, .45, 1.4, wood, 0, 0, 0, g, 20); hd.rotation.z = Math.PI / 2; for (const q of [-1, 1]) { const b = cyl(.47, .47, .12, gold, q * .5, 0, 0, g, 20); b.rotation.z = Math.PI / 2; } cyl(.1, .1, 2.6, wood2, 0, 1.4, 0, g, 10); return g; }
  const bills = ctex(256, 128, (x) => { x.fillStyle = '#8fd07a'; x.fillRect(0, 0, 256, 128); x.strokeStyle = '#2f7a3a'; x.lineWidth = 8; x.strokeRect(8, 8, 240, 112); x.fillStyle = '#2f7a3a'; x.beginPath(); x.arc(128, 64, 34, 0, 7); x.fill(); x.fillStyle = '#e8ffd8'; x.textAlign = 'center'; x.font = `400 60px ${FF}`; x.fillText('$', 128, 86); x.fillStyle = '#ffffff'; x.fillRect(110, 0, 36, 128); });
  const bundle = (par) => { const g = grp(0, 0, 0, par); const m = [money, money, basic({ map: bills }), money, basic({ map: bills }), money]; mesh(new T.BoxGeometry(1.0, .3, .5), m, 0, .15, 0, g); return g; };

  // ================= A. GANCHO (x=0)
  const A = grp(0, 0, 0, scene); let solA = [], gA, zA, phA, pinA, flA; {
    ground(A, 0x8acb6a); ribbon(A, [[-14, -3.8], [-6, -3.0], [0, -3.4], [6, -2.6], [14, -3.2]], 2.4, .04, 10); jungle(A, 46, -6, -15, -16, 16, 3); reeds(A, 26, -4, 4, -2.2, -1.6, 5);
    phA = phone(A, 1.9, 3.5); phA.position.set(.95, 0, -1.1); phA.rotation.y = -.18; pinA = pin(phA); pinA.position.set(.42, 1.75, .2); pinA.scale.setScalar(.7);
    for (let i = 0; i < 4; i++) { const s = soldier(A); s.scale.setScalar(.85); solA.push(s); }
    gA = guarda(A, .82, 'army'); gA.position.set(-.15, 0, 1.8); gA.rotation.y = .35;
    zA = perezoso(A, .85); zA.position.set(1.75, 0, 1.3); zA.rotation.y = -.45;
    flA = flagOn(A, 'NI', -1.3, 0, -.5, .85); flagOn(A, 'CR', 2.15, 0, -1.9, .8);
    anchor('phA', phA, 0, 3.6, 0); anchor('zA', zA, 0, 2.4, 0); anchor('gA', gA, 0, 2.3, 0); }

  // ================= B. SIN EJÉRCITO (500)
  const B = grp(500, 0, 0, scene); let tkB, xB, calB, zB; {
    ground(B, 0xa8d98a); jungle(B, 40, -6, -15, -16, 16, 7); flagOn(B, 'CR', -.2, 0, -2.6, 1.15);
    box(2.9, .6, 1.8, cream, 0, .3, 0, B); box(3.0, .1, 1.9, gold, 0, .62, 0, B); tkB = tank(B); tkB.position.y = .66; tkB.rotation.y = -.35;
    xB = grp(0, 1.6, 1.1, B); for (const q of [-1, 1]) { const b = box(3.4, .36, .12, basic({ color: 0xe0303f }), 0, 0, 0, xB, false); b.rotation.z = q * .72; }
    calB = plane(1.15, 1.26, calT('1948', 'DESDE'), 0, 0, 0, B);
    zB = perezoso(B, .78); zB.position.set(-1.55, 0, 1.4); zB.rotation.y = .3;
    anchor('tkB', tkB, 0, 2.0, 0); }

  // ================= C. MAPA (1000)
  const C = grp(1000, 0, 0, scene), MX = (lo) => (lo + 83.7) * 3 + 5.5, MZ = (la) => -(la - 10.93) * 3 - 1.4; let cG = {}, crLab, rivC, drC, tentC = [], pinC, dotC; {
    const s = mesh(new T.PlaneGeometry(600, 600), lam(0x1d4a8a, { emissive: 0x0f2f6a, emissiveIntensity: .5 }), 0, -.9, 0, C, false); s.rotation.x = -Math.PI / 2;
    const cs = { NI: [0x6fb6f0, 0x3f86c0, .5], CR: [0xff7a6a, 0xc04a40, .5], HN: [0xc9c2e0, 0x8f88b0, .3], PA: [0xc9c2e0, 0x8f88b0, .3] };
    for (const [n, rs] of Object.entries(GEO)) { if (!cs[n]) continue; const g = grp(0, 0, 0, C); cG[n] = g; const [a, b, h] = cs[n]; for (const r of rs) { const sh = new T.Shape(); r.forEach(([lo, la], i) => sh[i ? 'lineTo' : 'moveTo'](MX(lo), -MZ(la))); const ge = new T.ExtrudeGeometry(sh, { depth: h, bevelEnabled: false }); ge.rotateX(-Math.PI / 2); mesh(ge, [lam(a), lam(b)], 0, -.6, 0, g, false); } }
    const lk = mesh(new T.CircleGeometry(1, 40), basic({ color: 0x4fa8e8 }), MX(-85.35), -.08, MZ(11.55), cG.NI, false); lk.rotation.x = -Math.PI / 2; lk.rotation.z = .6; lk.scale.set(1.9, 1.0, 1);
    plane(7, 1.8, word(720, 180, 'NICARAGUA', null, '#15202e', 150), MX(-85.2), .2, MZ(12.7), C, { transparent: true }).rotation.x = -Math.PI / 2;
    crLab = plane(7, 1.8, word(720, 180, 'COSTA RICA', null, '#ffffff', 150), MX(-84.3), .2, MZ(9.75), C, { transparent: true }); crLab.rotation.x = -Math.PI / 2;
    plane(4, 1.2, word(560, 160, 'MAR CARIBE', null, '#9fd8ff', 110), MX(-82.9), -.85, MZ(11.6), C, { transparent: true }).rotation.x = -Math.PI / 2;
    const pts = [[-84.68, 11.08], [-84.45, 10.95], [-84.2, 10.79], [-84.0, 10.72], [-83.9, 10.76], [-83.78, 10.85], [-83.68, 10.93]].map(([lo, la]) => new T.Vector3(MX(lo), .0, MZ(la)));
    rivC = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 60, .1, 8, false), basic({ color: 0x9ff0ff }), 0, 0, 0, C, false); rivC.geometry.setDrawRange(0, 0);
    drC = dredge(C); drC.scale.setScalar(.3); drC.position.set(MX(-83.84), .02, MZ(10.8)); drC.rotation.y = .6; mudPuff(drC, 10);
    for (let i = 0; i < 3; i++) { const tn = mesh(new T.ConeGeometry(.16, .22, 4), olive, MX(-83.69) + (i - 1) * .22, .1, MZ(10.89) + (i % 2) * .15, C); tn.rotation.y = Math.PI / 4; tentC.push(tn); }
    dotC = mesh(new T.CircleGeometry(.5, 30), basic({ color: 0xffc81e, transparent: true, opacity: .5 }), MX(-83.69), .03, MZ(10.9), C, false); dotC.rotation.x = -Math.PI / 2;
    pinC = pin(C); pinC.scale.setScalar(.55);
    anchor('mouth', C, MX(-83.69), .5, MZ(10.9)); anchor('dr', C, MX(-83.84), .6, MZ(10.8)); anchor('sj', C, MX(-84.2), .2, MZ(10.79)); }

  // ================= D. CELULAR (1500)
  const D = grp(1500, 0, 0, scene); let phD, patD, wrD, okD, rulD, stD, gD, zD, pinD; {
    ground(D, 0xffd9b0); for (let i = 0; i < 18; i++) { const s = sph(.5 + rnd(i) * .3, toon(0xffb07a), -12 + i * 1.4, .5, -7 - rnd(i + 2) * 2, D, 8); s.scale.y = .8; }
    phD = phone(D, 3.0, 5.6); phD.position.set(0, 0, -.3); const sx = (cx) => (cx / 512 - .5) * 2.7, sy = (cy) => 2.8 + (.5 - cy / 900) * 5.04;
    patD = mesh(new T.CircleGeometry(.3, 30), basic({ color: 0x3f86e0, transparent: true, opacity: .85 }), sx(415), sy(480), .14, phD, false); patD.scale.set(.75, 1.15, 1);
    const dash = ctex(256, 16, (x) => { for (let i = 0; i < 8; i++) { x.fillStyle = '#e0303f'; x.fillRect(i * 32, 0, 20, 16); } });
    wrD = plane(1.7, .09, dash, .5, sy(610), .15, phD, { transparent: true }); okD = plane(1.7, .09, ctex(16, 16, (x) => { x.fillStyle = '#4dff6a'; x.fillRect(0, 0, 16, 16); }), .5, sy(420), .15, phD);
    rulD = grp(1.2, sy(610), .2, phD); box(.16, 1, .06, yel, 0, .5, 0, rulD); for (let i = 0; i < 6; i++) box(.1, .02, .07, ink, -.05, .1 + i * .17, 0, rulD);
    pinD = pin(phD); pinD.position.set(sx(415), sy(470), .3); pinD.scale.setScalar(.55);
    stD = plane(3.0, 1.4, stampT('ERROR', 'DEL MAPA, SEGÚN GOOGLE', '#e0303f'), 0, 0, 0, D, { transparent: true });
    gD = guarda(D, .72, 'hard'); gD.position.set(-1.55, 0, 1.5); gD.rotation.y = .5; zD = perezoso(D, .72); zD.position.set(1.6, 0, 1.5); zD.rotation.y = -.5;
    anchor('phD', phD, 0, 5.8, 0); anchor('isl', phD, sx(415), sy(470), .3); anchor('rul', phD, 1.25, sy(515), .2); anchor('gD', gD, 0, 2.2, 0); }

  // ================= E. LA HAYA (2000)
  const E = grp(2000, 0, 0, scene); let zE, gE, sgL, sgR; {
    ground(E, 0x8fb87a); for (let i = 0; i < 20; i++) { const s = sph(.5 + rnd(i) * .3, toon(0x4f9a52), -14 + i * 1.5, .6, -8 - rnd(i + 3) * 2, E, 10); s.scale.y = .9; }
    const pal = grp(0, 0, -11, E); box(12, 4.2, 3, brick, 0, 2.1, 0, pal); box(12.4, .4, 3.3, cream, 0, 4.3, 0, pal); for (let i = 0; i < 7; i++) { mesh(new T.ConeGeometry(.9, 1.2, 4), roof, -5.1 + i * 1.7, 5.1, 0, pal).rotation.y = Math.PI / 4; for (const y of [1.2, 3.0]) box(.7, 1.0, .1, glass, -5.1 + i * 1.7, y, 1.52, pal); } const tw = grp(4.6, 0, .3, pal); box(1.8, 8, 1.8, brick2, 0, 4, 0, tw); mesh(new T.ConeGeometry(1.4, 2.2, 4), roof, 0, 9.1, 0, tw).rotation.y = Math.PI / 4;
    const pod = (x, k, c) => { const g = grp(x, 0, 0, E); box(1.4, 1.3, 1.0, toon(c), 0, .65, 0, g); box(1.55, .1, 1.15, gold, 0, 1.33, 0, g); plane(.9, .6, FL[k], 0, .7, .51, g); const m = cyl(.025, .025, .7, steel2, .45, 1.7, .35, g, 6); m.rotation.x = .5; sph(.08, blk, .45, 2.0, .5, g, 8); return g; };
    pod(-1.6, 'CR', 0xf4f0ff); pod(1.6, 'NI', 0xf4f0ff);
    zE = perezoso(E, .72); zE.position.set(-1.6, 1.38, -.1); gE = guarda(E, .7, 'army'); gE.position.set(1.6, 1.38, -.1);
    sgL = plane(1.9, 1.0, word(560, 300, ['¡ES UNA', 'INVASIÓN!'], '#fff4dc', '#ce1126', 110, '#002b7f'), -1.6, 4.0, .2, E); sgR = plane(1.9, 1.0, word(560, 300, ['¡ESA TIERRA', 'ES NUESTRA!'], '#fff4dc', '#0067c6', 100, '#2fa38a'), 1.6, 4.0, .2, E);
    anchor('zE', zE, 0, 2.3, 0); anchor('gE', gE, 0, 2.3, 0); }

  // ================= F. FALLO (2500)
  const F = grp(2500, 0, 0, scene); let gvF, flF, canF = [], xF = [], stF, tenF = []; {
    const wa = mesh(new T.PlaneGeometry(60, 60), basic({ color: 0x3f98d8 }), 0, -.02, 0, F, false); wa.rotation.x = -Math.PI / 2; ribbon(F, [[-12, 3.6], [0, 3.2], [12, 3.8]], 1.2, .0, 8);
    const isl = sph(3, toon(0x6fc45a), 0, -.5, 0, F, 32); isl.scale.set(1.25, .28, .9); reeds(F, 30, -3, 3, -2, 2, 9); jungle(F, 30, -9, -16, -14, 14, 11);
    const cmat = toon(0x6a4a2a); for (let i = 0; i < 3; i++) { const c = box(2.4, .06, .26, cmat, .9, .33 - Math.abs(i - 1) * .02, -.9 + i * .9, F, false); c.rotation.y = .25 - i * .1; canF.push(c); const xx = grp(.9, 1.2, -.9 + i * .9, F); for (const q of [-1, 1]) { const b = box(.9, .14, .06, basic({ color: 0xe0303f }), 0, 0, 0, xx, false); b.rotation.z = q * .78; } xF.push(xx); }
    for (let i = 0; i < 3; i++) { const tn = mesh(new T.ConeGeometry(.3, .45, 4), olive, -1.8 + i * .55, .5, -.6 + (i % 2) * .4, F); tn.rotation.y = Math.PI / 4; tenF.push(tn); }
    gvF = gavel(F, 1.0); flF = flagOn(F, 'CR', -1.1, .25, .5, .9);
    stF = plane(3.4, 1.6, stampT('SOBERANÍA', 'VIOLADA', '#e0303f'), 0, 0, 0, F, { transparent: true });
    anchor('islF', F, 0, .6, 0); anchor('canF', F, 1.0, .5, 0); }

  // ================= G. PAGO (3000)
  const G = grp(3000, 0, 0, scene); let bunG = [], trG = [], zG, gG, calG; {
    ground(G, 0xc9e08a); jungle(G, 30, -8, -16, -16, 16, 13);
    for (let l = 0; l < 7; l++) for (let i = 0; i < 4; i++) { const b = bundle(G); b.userData = { l, i }; bunG.push(b); }
    for (let i = 0; i < 7; i++) { const t = grp(-3 + i * 1.0, 0, -2.2 - (i % 2) * .8, G); cyl(.1, .14, 1.2, wood2, 0, .6, 0, t, 8); const c = mesh(new T.IcosahedronGeometry(.6, 0), leaf, 0, 1.4, 0, t); sph(.4, leaf2, .2, 1.9, 0, t, 8); trG.push(t); }
    zG = perezoso(G, .75); zG.position.set(1.6, 0, 1.3); zG.rotation.y = -.4; gG = guarda(G, .7, 'army'); gG.position.set(-1.35, 0, 1.4); gG.rotation.y = .4;
    calG = plane(1.1, 1.2, calT('2018', 'PAGO'), 1.5, 3.4, -.6, G);
    anchor('cash', G, -.1, 2.6, 0); anchor('trG', G, 0, 1.8, -2.4); }

  // ================= H. CIERRE (3500)
  const H = grp(3500, 0, 0, scene); let zH, gH, qH; {
    ground(H, 0x8acb6a); ribbon(H, [[-14, -3.0], [-6, -2.4], [0, -2.8], [6, -2.2], [14, -2.8]], 2.4, .04, 10); jungle(H, 46, -5, -15, -16, 16, 17); reeds(H, 20, -4, 4, -1.6, -1.2, 19);
    flagOn(H, 'NI', -2.2, 0, -.8, .85); flagOn(H, 'CR', 2.0, 0, -.8, .85);
    gH = guarda(H, .85, 'none'); gH.position.set(-1.3, 0, 1.0); gH.rotation.y = .4; zH = perezoso(H, .88); zH.position.set(1.4, 0, 1.0); zH.rotation.y = -.4;
    qH = plane(2.2, 2.2, qT, 0, 4.0, -.5, H, { transparent: true });
    anchor('zH', zH, 0, 2.4, 0); anchor('gH', gH, 0, 2.3, 0); }

  // ---------------- animación
  const cams = P.cam, gs = [A, B, C, D, E, F, G, H];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .05 * Math.sin(t * .9), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); };
  const fall = (o, t0, t, x, y, z, s0, s1, h = 6) => { const u = t - t0; o.visible = u > 0; if (!o.visible) return; const su = cl(u / .22); o.position.set(x, mix(y + h, y, su * su) + .15 * land(u - .22), z); o.scale.setScalar(Math.max(.01, mix(s0, s1, su))); o.lookAt(cam.position); };
  const popS = (o, t0, t, s = 1) => { const u = t - t0; o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, 11, 5))); };
  return { outline: .0026, anchors: an, seek(t) {
    const x0 = camAt(t), id = Math.min(7, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); flags.forEach((f) => wave(f, t)); flowW(t);
    scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 9, 24, 16); sun.target.position.set(sx, 0, 0);
    if (A.visible) {
      solA.forEach((s, i) => { const u = ease(pr(t, 0, P.mil + .6)), tx = -1.8 + (i % 2) * .5, tz = .1 + Math.floor(i / 2) * .7; s.position.set(mix(tx - .7, tx, u), 0, tz); s.rotation.y = mix(1.2, .4, u); sAnim(s, t, u < 1 ? 1 : .25, i * 1.3); });
      gAnim(gA, t, { flap: t < P.mil ? .4 : 0, nod: t > P.exc ? .12 * Math.sin(t * 10) : 0, look: t > P.goo ? .6 : 0, jump: t > P.goo ? 1 : 0 });
      zAnim(zA, t, { wow: t > P.cr0 ? 1 : 0, up: t > P.cr0 ? .55 : .1, cheer: t > P.cr0 && t < P.exc ? 1 : 0, look: t > P.goo ? -.6 : 0 });
      flA.scale.setScalar(.85 * Math.max(.01, damp(t - P.mil + .1, 10, 5) || .01)); flA.visible = t > P.mil - .1;
      const gu = t - P.goo; pinA.position.y = 1.75 + .25 * Math.abs(Math.sin(t * 4)) + (gu > 0 ? .5 * land(gu) : 0); pinA.rotation.y = t * 2; phA.rotation.z = gu > 0 && gu < .5 ? .05 * Math.sin(gu * 50) : 0;
    }
    if (B.visible) {
      popS(xB, P.eje, t); xB.rotation.z = .04 * Math.sin(t * 3); tkB.rotation.y = -.35 + .1 * Math.sin(t * .8); tkB.position.y = .66 + (t > P.eje ? .15 * land(t - P.eje) : 0);
      fall(calB, P.n48 - .05, t, 1.55, 2.9, .5, 1.3, 1.0, 5);
      zAnim(zB, t, { up: t > P.ojo + .3 ? .45 : .1, tilt: t > P.eje ? .25 : 0, wow: t > P.n48 ? 1 : 0 });
    }
    if (C.visible) {
      crLab.visible = t < P.sj - .1; const ru = ease(pr(t, P.sj - .3, P.apa)); rivC.geometry.setDrawRange(0, Math.floor(ru * 60) * 8 * 6);
      const rise = (n, a) => { const g = cG[n]; const u = t - a; g.position.y = u < 0 ? -.3 : .5 * land(u) + mix(-.3, 0, cl(u / .3)); }; rise('NI', P.n10 + .2); rise('CR', P.n10 + .6); rise('HN', P.n10 + .9); rise('PA', P.n10 + .9);
      popS(drC, P.dra, t, .3); drC.userData.ar.rotation.z = -.5 + .25 * Math.sin(t * 3); mudAnim(drC.children[drC.children.length - 1], t, -1.2, 1.2, .45, -2.0);
      tentC.forEach((o, i) => popS(o, P.apa + .2 + i * .15, t)); dotC.visible = t > P.apa; dotC.material.opacity = .35 + .3 * Math.abs(Math.sin(t * 4)); dotC.scale.setScalar(1 + .2 * Math.sin(t * 4));
      const pu = t - P.isl + .3; pinC.visible = pu > 0; pinC.position.set(MX(-83.69), mix(4, .1, cl(pu / .25) ** 2) + .2 * land(pu - .25), MZ(10.9));
    }
    if (D.visible) {
      patD.visible = t > P.gmap; patD.material.color.setHex(t < P.adm + .5 ? 0x3f86e0 : 0xffffff); patD.material.opacity = t < P.adm + .5 ? .85 : .0;
      wrD.visible = t > P.gmap + .2 && !(t > P.adm + .5 && Math.sin(t * 30) > 0 && t < P.adm + 1.2) && t < P.k27 + 2.5; okD.visible = t > P.adm + .7; okD.scale.x = Math.max(.01, eout(pr(t, P.adm + .7, P.adm + 1.2)));
      const rk = ease(pr(t, P.k27 - .1, P.k27 + .4)); rulD.visible = rk > 0; rulD.scale.y = Math.max(.01, rk * 1.1 * (sy0 => 1)(0)); rulD.children[0].scale.y = 1;
      pinD.position.y = 2.8 + (2.8 - 2.8) + (.5 - 470 / 900) * 5.04 + .12 * Math.abs(Math.sin(t * 4)); pinD.visible = t > P.gmap - .2;
      fall(stD, P.adm - .05, t, 0, 4.2, 1.2, 1.2, .62, 5); if (t > P.k27 - .2) stD.visible = false;
      gAnim(gD, t, { point: t > P.gmap ? 1 : 0, nod: t > P.nic3 && t < P.adm ? .15 * Math.sin(t * 9) : 0, wow: t > P.adm ? 1 : 0, look: .4 });
      zAnim(zD, t, { wow: t > P.adm ? 1 : 0, up: t > P.k27 ? .5 : .15, cheer: t > P.k27 ? 1 : 0, look: -.4 });
    }
    if (E.visible) {
      popS(sgL, P.inv - .1, t); sgL.position.y = 3.55 + .08 * Math.sin(t * 3); popS(sgR, P.nues - .1, t); sgR.position.y = 3.55 + .08 * Math.sin(t * 3 + 1);
      zAnim(zE, t, { base: 1.38, up: t > P.inv - .1 && t < P.nic4 ? .8 : .2, cheer: t > P.inv && t < P.nic4 ? 1 : 0, wow: t > P.nues ? 1 : 0, look: t > P.nic4 ? .5 : 0 });
      gAnim(gE, t, { base: 1.38, flap: t > P.nues - .1 && t < P.nues + 1 ? .8 : 0, jump: t > P.nues ? 1 : 0, look: t < P.nic4 ? -.5 : 0, nod: t > P.nic4 ? .1 * Math.sin(t * 11) : 0 });
    }
    if (F.visible) {
      const fu = t - P.fall + .25; gvF.visible = fu > 0 && fu < 1.6; { const sw = fu < .25 ? mix(-1.4, 0, eout(fu / .25)) : fu < .9 ? 0 : mix(0, -1.4, ease((fu - .9) / .5)); gvF.position.set(.2, 1.0 + mix(3, 0, cl(fu / .25)) + (fu > .9 ? 3 * ease((fu - .9) / .6) : 0), .4); gvF.rotation.z = sw; }
      F.position.y = fu > .25 && fu < .7 ? -.12 * land(fu - .25) : 0;
      flF.visible = t > P.cri - .1; flF.position.y = t > P.cri - .1 ? mix(5, .25, cl((t - P.cri + .1) / .25) ** 2) : 5;
      canF.forEach((c, i) => { const on = t > P.can + i * .15; c.material = on ? (c.userData.m2 ??= toon(0xff3a3a, { emissive: 0xff2020, emissiveIntensity: .5 })) : (c.userData.m1 ??= c.material); popS(xF[i], P.can + .2 + i * .15, t, 1); xF[i].lookAt(cam.position); });
      tenF.forEach((o, i) => { o.visible = true; o.position.y = .5 + (t > P.sob ? .08 * Math.sin(t * 20 + i) : 0); });
      fall(stF, P.sob - .05, t, 0, 3.2, 1.6, 1.4, .75, 5);
    }
    if (G.visible) {
      bunG.forEach((b) => { const { l, i } = b.userData, u = t - P.pago - (l * 4 + i) * (P.dol - P.pago + .4) / 28; b.visible = u > 0; const f = cl(u / .25); b.position.set(-.1 + (i % 2 - .5) * 1.05, mix(5, l * .31, f * f) + .06 * land(u - .25), (Math.floor(i / 2) - .5) * .55); b.rotation.y = (l % 2) * .08; });
      trG.forEach((tr, i) => tr.scale.setScalar(Math.max(.01, damp(t - P.prim - i * .25, 10, 5))));
      calG.visible = t > P.loco + .3; calG.scale.setScalar(Math.max(.01, damp(t - P.loco - .3, 10, 5))); calG.position.y = 3.4 + .05 * Math.sin(t * 3);
      zAnim(zG, t, { up: t > P.dol ? .9 : .2, cheer: t > P.dol ? 1 : 0, wow: t > P.pago ? 1 : 0, look: -.4 }); gAnim(gG, t, { nod: .35, look: .4, wow: t > P.dol ? 1 : 0 });
    }
    if (H.visible) {
      gAnim(gH, t, { look: .4, jump: t > P.leo ? 1 : 0, flap: t > P.seg ? .6 : 0 }); zAnim(zH, t, { cheer: t > P.seg ? 1 : 0, up: t > P.seg ? .7 : .2, wow: t > P.rerr && t < P.rerr + 2 ? 1 : 0 });
      const qu = t - P.rerr - .1; qH.visible = qu > 0 && t < P.seg - .2; qH.scale.setScalar(Math.max(.01, damp(qu, 10, 4))); qH.position.y = 4.0 + .25 * Math.sin(t * 3); qH.lookAt(cam.position);
    }
  } };
}
