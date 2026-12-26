// Argentina–Brasil, la asunción de Lula (reel 26/12/2026): Lula invitó a la vicepresidenta argentina a su asunción del 5/1/2027 y dejó afuera a Milei.
// Decorados (x = 0/500/.../2500, se elige por la x de la mira): FIESTA (0) palacio de gala con alfombra roja, soga VIP, carpincho anfitrión (BR) con lista, hornera VICE con moño que atrapa la INVITACIÓN dorada, hornero PRESIDENTE con banda que queda afuera
//  COMERCIO (500): puente entre dos países con camiones que van y vienen + pila de 24 monedas gigantes · LADRÓN (1000): megáfono con globo ¡LADRÓN! + embajada de Brasil de la que sale el carpincho embajador con valija, puerta que se cierra
//  NOTA (1500): podio con trofeo GANÓ y confeti + hornero que escribe en una libreta gigante TOMÓ NOTA · LÍNEA ROJA (2000): mesa redonda del Mercosur con 4 banderas, láser rojo en el piso y papel ACUERDO CON EE.UU. que lo cruza, sirena
//  LISTA (2500): pergamino LISTA DE INVITADOS con tildes que aparecen y una X roja al final.
// Personajes: hornero() de beagle2.js (+ banda presidencial / moño), capy() carpincho nuevo con moño y banda verde-amarela. Reusables nuevos: capy(), invite() tarjeta dorada, rope() soga VIP, coins instanciadas, laser(), scroll().
export function build(T, scene, cam, p, K) {
  const N = 1e9, P = Object.assign({ cam: [[0, 0, 3, 24, 0, 0, 0]] }, p);
  for (const k of ['land', 'out', 'xx', 'walk', 'coins', 'day', 'mega', 'amb', 'door', 'win', 'note', 'deal', 'line', 'chk', 'nox', 'cross', 'nohelp', 'qq']) if (P[k] === undefined) P[k] = N;
  if (!P.chkT) P.chkT = [N, N, N, N];
  cam.fov = 52; cam.near = .1; cam.far = 900; cam.updateProjectionMatrix(); scene.add(cam);
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, eout = (x) => 1 - (1 - cl(x)) ** 3;
  const damp = (u, f = 13, d = 5) => u < 0 ? 0 : 1 - Math.exp(-u * d) * Math.cos(u * f), hop = (t, f = 7) => Math.abs(Math.sin(t * f));
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; }, basic = (o) => noOL(new T.MeshBasicMaterial(o)), lam = (c, o) => noOL(new T.MeshLambertMaterial({ color: c, ...o }));
  const rnd = (seed) => { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; };
  const ctex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; return t; };
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par), cyl = (r0, r1, h, m, x, y, z, par, n = 18) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par), sph = (r, m, x, y, z, par, n = 18) => mesh(new T.SphereGeometry(r, n, Math.max(6, n - 4)), m, x, y, z, par);
  const cone = (r, h, m, x, y, z, par, n = 7) => mesh(new T.ConeGeometry(r, h, n), m, x, y, z, par);
  const plane = (w, h, t, x, y, z, par, o = {}) => mesh(new T.PlaneGeometry(w, h), basic({ map: t, side: T.DoubleSide, ...o }), x, y, z, par, false), grp = (x, y, z, par) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const an = {}, anchor = (n, par, x, y, z) => { const o = new T.Object3D(); o.position.set(x, y, z); par.add(o); an[n] = o; return o; };
  const skT = (a, b, c) => ctex(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.5, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const FF = '"Anton","Inter Display Black","Inter Display",sans-serif';
  const SK = [skT('#06281f', '#13684c', '#f3c96a'), skT('#2f9be0', '#9fdcff', '#fff0c4'), skT('#2a1424', '#8e2a44', '#ffad80'), skT('#073d30', '#2f9c72', '#fff0b0'), skT('#111d4a', '#2f4aa8', '#ff8f8f'), skT('#21153f', '#5f43a6', '#ffd49a')];
  const hemi = new T.HemisphereLight(0xfff4e0, 0x5a6a5a, 1.45); scene.add(hemi); const sun = new T.DirectionalLight(0xffe6c0, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -22; c.right = c.top = 22; c.far = 140; } scene.add(sun, sun.target);
  const ink = toon(0x15202e), white = toon(0xffffff), cream = toon(0xfff4dc), red = toon(0xe23b4a), red2 = toon(0x9e1f2c), em = toon(0x0f8a5f), em2 = toon(0x0a5c40), gold = toon(0xf2c14e), gold2 = toon(0xc8902a), sky = toon(0x74c0f0), coral = toon(0xff6f61), steel = toon(0xc4cdea), steel2 = toon(0x7c8899), wood = toon(0xa9683a), wood2 = toon(0x6d4326), blu = toon(0x1e47b0), yel = toon(0xffd21f), fur = toon(0x9a6a40), fur2 = toon(0x6e4728), marble = toon(0xf4efe6), marble2 = toon(0xd9d2c4), plum = toon(0x3a2560);
  const star = (x, cx, c_y, r, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .4 : r; x[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, c_y + Math.sin(a) * q); } x.fill(); };
  const FL = {
    AR: ctex(240, 160, (x) => { ['#74c0f0', '#fff', '#74c0f0'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 53.4, 240, 54); }); x.fillStyle = '#f9bd2e'; x.beginPath(); x.arc(120, 80, 16, 0, 7); x.fill(); }),
    BR: ctex(240, 160, (x) => { x.fillStyle = '#119c49'; x.fillRect(0, 0, 240, 160); x.fillStyle = '#ffd21f'; x.beginPath(); x.moveTo(120, 14); x.lineTo(226, 80); x.lineTo(120, 146); x.lineTo(14, 80); x.fill(); x.fillStyle = '#1e3f9c'; x.beginPath(); x.arc(120, 80, 38, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 6; x.beginPath(); x.arc(120, 120, 52, -2.4, -.75); x.stroke(); }),
    UY: ctex(240, 160, (x) => { for (let i = 0; i < 9; i++) { x.fillStyle = i % 2 ? '#2e5fc2' : '#fff'; x.fillRect(0, i * 17.8, 240, 18); } x.fillStyle = '#fff'; x.fillRect(0, 0, 90, 90); x.fillStyle = '#f9bd2e'; x.beginPath(); x.arc(45, 45, 24, 0, 7); x.fill(); }),
    PY: ctex(240, 160, (x) => { ['#d8232f', '#fff', '#1b3f9c'].forEach((c, i) => { x.fillStyle = c; x.fillRect(0, i * 53.4, 240, 54); }); x.strokeStyle = '#1b6a2a'; x.lineWidth = 5; x.beginPath(); x.arc(120, 80, 18, 0, 7); x.stroke(); }) };
  const flag = (k, w, h, x, y, z, par) => { const g = new T.PlaneGeometry(w, h, 10, 1), m = mesh(g, basic({ map: FL[k], side: T.DoubleSide }), x + w / 2, y, z, par, false); m.userData.w = w; return m; };
  const wave = (m, t) => { const a = m.geometry.attributes.position, w = m.userData.w; for (let i = 0; i < a.count; i++) { const u = a.getX(i) / w + .5; a.setZ(i, Math.sin(u * 6 - t * 7) * .10 * w * u); } a.needsUpdate = true; };
  const pole = (k, h, x, y, z, par, s = 1) => { const g = grp(x, y, z, par); cyl(.07 * s, .09 * s, h, steel, 0, h / 2, 0, g, 10); sph(.15 * s, gold, 0, h, 0, g, 10); g.userData.f = flag(k, 2.4 * s, 1.6 * s, .06, h - .95 * s, 0, g); return g; };
  const word = (s, col, size = 130, w = 1024, h = 256, bg = null, bd = null) => ctex(w, h, (x) => { if (bg) { x.fillStyle = bg; x.fillRect(0, 0, w, h); } if (bd) { x.strokeStyle = bd; x.lineWidth = 18; x.strokeRect(9, 9, w - 18, h - 18); } x.font = size + 'px ' + FF; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = col; const ls = s.split('\n'); ls.forEach((l, i) => x.fillText(l, w / 2, h / 2 + (i - (ls.length - 1) / 2) * size * 1.12, w - 40)); });
  const qmark = (par, s, c) => { const g = grp(0, 0, 0, par), m = toon(c); g.scale.setScalar(s); const pts = []; for (let i = 0; i <= 22; i++) { const a = Math.PI * (1.05 - i / 22 * 1.45); pts.push(new T.Vector3(Math.cos(a) * .9, 1.4 + Math.sin(a) * .9, 0)); } pts.push(new T.Vector3(.12, .42, 0), new T.Vector3(0, -.1, 0)); mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 60, .30, 14), m, 0, 0, 0, g); sph(.30, m, pts[0].x, pts[0].y, 0, g); sph(.38, m, 0, -1.0, 0, g); return g; };
  const floor = (par, c, w = 120, d = 120) => { const f = mesh(new T.PlaneGeometry(w, d), toon(c), 0, 0, -20, par); f.rotation.x = -Math.PI / 2; return f; };
  // ---------- personajes
  function hornero(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { legs: [], wings: [] };
    const body = sph(.6, toon(0xb0642e), 0, 1.15, 0, b, 22); body.scale.set(1, 1.12, .95);
    const belly = sph(.46, toon(0xf3dcc0), 0, 1.0, .25, b, 18); belly.scale.set(.95, 1, .65);
    const h = grp(0, 2.02, .05, b); sph(.44, toon(0xa35a28), 0, 0, 0, h, 20); const cp = sph(.38, toon(0x8a4a20), 0, .14, -.06, h, 16); cp.scale.set(1, .6, 1); u.h = h;
    const bk = mesh(new T.ConeGeometry(.09, .5, 10), toon(0x5a4632), 0, -.06, .6, h); bk.rotation.x = Math.PI / 2;
    u.eyes = []; u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .19, .1, .35, h); sph(.12, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .08, e, 10); sph(.02, basic({ color: 0xffffff }), .025, .03, .13, e, 6); u.eyes.push(e); u.brows.push(box(.2, .045, .045, ink, q * .19, .26, .4, h)); }
    for (const q of [-1, 1]) { const w = grp(q * .58, 1.4, 0, b); const wm = sph(.42, toon(0x8a4a20), 0, -.35, 0, w, 14); wm.scale.set(.35, 1, .7); u.wings.push(w); }
    for (const q of [-1, 1]) { const l = grp(q * .22, .5, 0, g); cyl(.05, .05, .5, toon(0x9a7a5a), 0, -.25, 0, l, 6); for (const a of [-.5, 0, .5]) { const toe = box(.06, .05, .28, toon(0x9a7a5a), Math.sin(a) * .1, -.5, .1, l); toe.rotation.y = a; } u.legs.push(l); }
    const tl = box(.36, .08, .7, toon(0xc0703a), 0, .75, -.6, b); tl.rotation.x = .45;
    u.b = b; g.userData = u; return g;
  }
  const hAnim = (g, t, o = {}) => { const u = g.userData, w = o.walk || 0, q = t * 11;
    u.legs.forEach((l, i) => { l.rotation.x = w * .7 * Math.sin(q + i * Math.PI); });
    u.b.position.y = w * .08 * Math.abs(Math.sin(q)) + (o.jump ? .3 * Math.abs(Math.sin(t * 7)) : 0); u.b.rotation.z = .05 * Math.sin(t * 2.2) + w * .06 * Math.sin(q);
    u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? .9 + .7 * Math.sin(t * 20 + i) : o.up ? 2.3 + .3 * Math.sin(t * 12 + i) : o.cross ? 1.0 : o.hold ? .9 : .18 + .06 * Math.sin(t * 3)); a.rotation.x = o.cross ? -1.3 : o.hold ? -1.0 : 0; });
    const e = 1 + .35 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); u.brows.forEach((b, i) => { b.position.y = .26 + .08 * (o.wow || 0); b.rotation.z = (i ? 1 : -1) * (o.angry ? -.45 : .12); });
    u.h.rotation.y = (o.look || 0) + .1 * Math.sin(t * 1.7); u.h.rotation.x = o.nod ? .2 * Math.sin(t * 9) : (o.down || 0); };
  // banda presidencial celeste y blanca (cruzada) + bastón
  const banda = (ch) => { const g = grp(0, 1.2, .38, ch.userData.b); g.rotation.z = -.75; box(.26, 1.5, .06, sky, 0, 0, 0, g); box(.09, 1.5, .065, white, 0, 0, .002, g); sph(.12, gold, 0, -.2, .05, g, 10); return g; };
  const bow = (ch) => { const g = grp(.15, .42, -.05, ch.userData.h); for (const q of [-1, 1]) { const c = cone(.16, .32, coral, q * .16, 0, 0, g, 10); c.rotation.z = q * Math.PI / 2; } sph(.08, coral, 0, 0, 0, g, 8); return g; };
  function capy(par, s = 1) { // carpincho anfitrión con moño y banda verde-amarela
    const g = grp(0, 0, 0, par); g.scale.setScalar(s); const u = {};
    const bd = mesh(new T.CapsuleGeometry(.5, .5, 8, 18), fur, 0, .85, 0, g); bd.scale.set(1.05, 1, .95); const be = sph(.38, toon(0xc79a6a), 0, .75, .22, g, 16); be.scale.set(1, 1.1, .55);
    const sa = grp(0, .95, .45, g); sa.rotation.z = .7; box(.24, 1.3, .06, em, 0, 0, 0, sa); box(.08, 1.3, .065, yel, 0, 0, .002, sa);
    for (const q of [-1, 1]) cyl(.15, .17, .38, fur2, q * .24, .17, 0, g, 12);
    const h = grp(0, 1.68, .05, g); const hd = mesh(new T.CapsuleGeometry(.36, .36, 8, 18), fur, 0, 0, .1, h); hd.rotation.x = Math.PI / 2 - .15; hd.scale.set(1.08, 1, .95);
    const sn = sph(.3, fur2, 0, -.06, .52, h, 16); sn.scale.set(1.05, .75, .7); for (const q of [-1, 1]) { sph(.045, ink, q * .1, -.02, .73, h, 8); const ea = sph(.11, fur2, q * .3, .34, -.12, h, 10); ea.scale.set(1, .8, .5); }
    u.eyes = []; for (const q of [-1, 1]) { const e = grp(q * .25, .16, .3, h); sph(.08, white, 0, 0, 0, e, 10); sph(.045, ink, 0, 0, .05, e, 8); u.eyes.push(e); }
    const bt = grp(0, 1.32, .5, g); for (const q of [-1, 1]) { const c = cone(.12, .24, yel, q * .12, 0, 0, bt, 8); c.rotation.z = q * Math.PI / 2; } sph(.06, em, 0, 0, .02, bt, 8);
    u.ar = [-1, 1].map((q) => { const a = grp(q * .52, 1.2, 0, g); mesh(new T.CapsuleGeometry(.13, .4, 4, 10), fur2, 0, -.27, 0, a); return a; });
    u.hand = grp(0, -.55, .1, u.ar[1]); Object.assign(u, { h, bd }); g.userData = u; return g;
  }
  const cAnim = (g, t, o = {}) => { const u = g.userData; u.ar.forEach((a, i) => { const q = i ? 1 : -1; a.rotation.z = q * (mix(.15, 2.6, o.up || 0) + (o.wave && i ? .5 * Math.sin(t * 12) : 0) + .35 * (o.cheer || 0) * Math.sin(t * 14 + i * 3)); a.rotation.x = o.hold && i ? -1.1 : 0; }); u.h.rotation.z = .1 * Math.sin(t * 4) + (o.tilt || 0); u.h.rotation.y = o.look || 0; const e = 1 + .7 * (o.wow || 0); u.eyes.forEach((x) => x.scale.setScalar(e)); g.position.y = (o.jump || 0) * .35 * hop(t, 8); };
  // tarjeta de invitación dorada
  const invT = ctex(512, 340, (x) => { x.fillStyle = '#f7d57a'; x.fillRect(0, 0, 512, 340); x.strokeStyle = '#a8741c'; x.lineWidth = 14; x.strokeRect(14, 14, 484, 312); x.lineWidth = 4; x.strokeRect(32, 32, 448, 276); x.fillStyle = '#5a3a0a'; x.font = '64px ' + FF; x.textAlign = 'center'; x.fillText('INVITACIÓN', 256, 140); x.font = '40px ' + FF; x.fillText('ASUNCIÓN · 5 ENE 2027', 256, 210); x.fillStyle = '#0f8a5f'; x.beginPath(); x.arc(256, 268, 22, 0, 7); x.fill(); });
  const invite = (par, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(3.0, 2.0, .06, gold, 0, 0, -.04, g); plane(2.9, 1.92, invT, 0, 0, .002, g); const r = grp(0, 0, -.1, g); return g; };
  const rope = (par, x0, x1, y, z) => { const pts = []; for (let i = 0; i <= 20; i++) { const u = i / 20; pts.push(new T.Vector3(mix(x0, x1, u), y - .45 * Math.sin(Math.PI * u), z)); } const m = mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 40, .09, 10), red2, 0, 0, 0, par); for (const x of [x0, x1]) { cyl(.1, .14, y, gold, x, y / 2, z, par, 12); sph(.16, gold, x, y + .05, z, par, 12); cyl(.4, .45, .1, gold2, x, .05, z, par, 16); } return m; };
  // confeti instanciado
  function confetti(par, n, seed) { const geo = new T.PlaneGeometry(.16, .26), m = new T.InstancedMesh(geo, basic({ side: T.DoubleSide, vertexColors: false }), n); const r = rnd(seed), cs = [0xf2c14e, 0x0f8a5f, 0xffffff, 0x74c0f0, 0xff6f61]; const d = []; for (let i = 0; i < n; i++) { d.push([r() * 20 - 10, r() * 10, r() * 10 - 5, r() * 6, r() * 3 + 1]); m.setColorAt(i, new T.Color(cs[i % 5])); } m.userData.d = d; m.frustumCulled = false; par.add(m); return m; }
  const D0 = new T.Object3D();
  const confA = (m, t, k, x0 = 0, y0 = 0, z0 = 0) => { m.visible = k > 0; if (!m.visible) return; m.userData.d.forEach((q, i) => { const y = 11 - ((q[1] + t * q[4]) % 12); D0.position.set(x0 + q[0] + .5 * Math.sin(t * 2 + i), y0 + y, z0 + q[2]); D0.rotation.set(t * q[4] + i, t * 2 + q[3], i); D0.scale.setScalar(k); D0.updateMatrix(); m.setMatrixAt(i, D0.matrix); }); m.instanceMatrix.needsUpdate = true; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const fallIn = (o, u, y, h = 7) => { o.visible = u > 0; if (u > 0) o.position.y = y + h * (1 - eout(u / .32)) ** 1.5; };

  // ================= A. FIESTA: palacio, alfombra, soga VIP
  const A = grp(0, 0, 0, scene); floor(A, 0xd9d2c4);
  { const mar = mesh(new T.PlaneGeometry(14, 30), marble, 0, .01, -6, A); mar.rotation.x = -Math.PI / 2; const cp = mesh(new T.PlaneGeometry(3.2, 26), red, 0, .02, -4, A); cp.rotation.x = -Math.PI / 2; const cpb = mesh(new T.PlaneGeometry(3.6, 26), gold, 0, .015, -4, A); cpb.rotation.x = -Math.PI / 2; }
  // palacio: losa, columnas "en arco", vidrio y puerta iluminada
  { const pal = grp(0, 0, -9, A); box(30, .5, 7, marble, 0, 8.2, 0, pal); box(30, .4, 7, marble2, 0, .2, 0, pal); box(26, 7.6, .3, toon(0x1b4a5a), 0, 4.2, -2.6, pal);
    for (let i = -6; i <= 6; i++) { if (Math.abs(i) < 1) continue; const c = grp(i * 2.2, 0, 2.6, pal); const pts = []; for (let k = 0; k <= 12; k++) { const u = k / 12; pts.push(new T.Vector3(.55 * Math.sin(Math.PI * u) * (i % 2 ? 1 : -1) * .0 + .5 * Math.sin(Math.PI * u), u * 8, 0)); } mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 24, .22, 10), marble, 0, 0, 0, c); }
    const dr = box(3.4, 5, .2, basic({ color: 0xffe08a }), 0, 2.9, -2.4, pal); plane(6, 1.1, word('ASUNCIÓN · 5 ENE 2027', '#f2c14e', 120, 1200, 220, '#0a5c40', '#f2c14e'), 0, 6.6, -2.2, pal);
    for (const q of [-1, 1]) for (const k of [0, 1]) { const pl = pole('BR', 7, q * (5 + k * 6), 0, 3.2, pal, 1.2); A.userData['f' + q + k] = pl.userData.f; } }
  const ropeA = rope(A, -4.6, -.7, 1.3, 3.6);
  const CA = capy(A, 1.15); CA.position.set(1.9, 0, -1.2); CA.rotation.y = -.3; const listA = plane(.9, 1.2, word('LISTA', '#15202e', 120, 400, 520, '#fff4dc', '#0f8a5f'), 0, -.1, .25, CA.userData.hand); anchor('ca', CA, 0, 2.4, 0);
  const VI = hornero(A, 1.05); VI.position.set(1.4, 0, 3.6); VI.rotation.y = -.2; bow(VI); anchor('vi', VI, 0, 2.6, 0);
  const PR = hornero(A, 1.12); PR.position.set(-2.4, 0, 4.9); PR.rotation.y = .35; banda(PR); anchor('pr', PR, 0, 2.7, 0);
  const CARD = invite(A, .9); anchor('card', CARD, 0, 1.0, 0);
  const XA = grp(-2.4, 3.9, 5.0, A); { for (const q of [-1, 1]) { const b = box(1.5, .32, .2, red, 0, 0, 0, XA); b.rotation.z = q * .785; } } XA.visible = false;
  const NOA = plane(3.2, .9, word('SIN INVITACIÓN', '#ffffff', 120, 1100, 300, '#e23b4a', '#ffffff'), -2.4, 1.0, 6.4, A); NOA.visible = false;
  const confAm = confetti(A, 140, 7); const qA = qmark(A, .7, 0xf2c14e); qA.visible = false;
  const cal5 = grp(3.4, 0, 2.6, A); { box(2.2, 2.6, .2, white, 0, 1.6, 0, cal5); box(2.2, .6, .24, em, 0, 2.6, 0, cal5); plane(2.0, .5, word('ENERO 2027', '#ffffff', 110, 900, 230), 0, 2.6, .14, cal5, { transparent: true }); plane(2.0, 1.7, word('5', '#15202e', 230, 600, 500), 0, 1.3, .12, cal5, { transparent: true }); cyl(.06, .06, .6, steel2, 0, .3, 0, cal5); } anchor('cal', cal5, 0, 3.2, 0);

  // ================= B. COMERCIO: puente y monedas
  const B = grp(500, 0, 0, scene); floor(B, 0x2f7fc4);
  { const rv = mesh(new T.PlaneGeometry(6, 80), toon(0x3fa0e0), 0, .02, -20, B); rv.rotation.x = -Math.PI / 2;
    for (const q of [-1, 1]) { const l = box(30, 1, 40, toon(q < 0 ? 0x8cc76a : 0x6cbf5a), q * 18, -.3, -8, B); } box(9, .4, 2.6, steel, 0, .9, 0, B); for (const q of [-1, 1]) { box(.2, 1, 2.6, steel2, q * 4.5, .6, 0, B); box(9, .12, .12, red2, 0, 1.6, q * 1.3, B); for (let i = -4; i <= 4; i++) cyl(.05, .05, .7, steel2, i, 1.25, q * 1.3, B, 6); }
    const fa = pole('AR', 5, -4.6, 0, -4, B, 1.1), fb = pole('BR', 5, 3.4, 0, -4, B, 1.1); B.userData.fa = fa.userData.f; B.userData.fb = fb.userData.f;
    plane(3.4, .9, word('ARGENTINA', '#15202e', 120, 900, 240, '#74c0f0'), -2.0, .9, 3.4, B); plane(3.4, .9, word('BRASIL', '#15202e', 120, 900, 240, '#ffd21f'), 2.0, .9, 3.4, B); }
  const trucks = []; for (let i = 0; i < 6; i++) { const g = grp(0, 1.1, i % 2 ? .6 : -.6, B); box(1.2, .8, .7, [coral, em, gold, sky, white, red][i], -.2, .5, 0, g); box(.5, .6, .66, steel2, .55, .4, 0, g); for (const q of [-1, 1]) for (const z of [-1, 1]) { const w = cyl(.18, .18, .1, ink, q * .4, .1, z * .36, g, 10); w.rotation.x = Math.PI / 2; } trucks.push(g); }
  const COINS = new T.InstancedMesh(new T.CylinderGeometry(1.1, 1.1, .32, 28), gold, 24); COINS.castShadow = true; COINS.frustumCulled = false; B.add(COINS); const coinTop = plane(2.0, 2.0, word('US$', '#a8741c', 150, 512, 512), 0, 0, 0, B, { transparent: true }); coinTop.rotation.x = -Math.PI / 2; anchor('coins', B, 0, 9.0, -3);
  const dayB = grp(2.9, 0, -1, B); { box(2.0, 2.4, .2, white, 0, 1.6, 0, dayB); box(2.0, .55, .24, coral, 0, 2.6, 0, dayB); plane(1.8, .5, word('1 DÍA', '#ffffff', 110, 700, 200), 0, 2.6, .14, dayB, { transparent: true }); plane(1.8, 1.4, word('US$ 80 M', '#15202e', 150, 700, 500), 0, 1.4, .12, dayB, { transparent: true }); } dayB.visible = false;

  // ================= C. LADRÓN: megáfono y embajada
  const Cc = grp(1000, 0, 0, scene); floor(Cc, 0xe8c8a8);
  const MEG = grp(-3.5, 0, 0, Cc); { cyl(.08, .1, 2.4, steel2, 0, 1.2, 0, MEG, 8); const m = grp(0, 2.6, 0, MEG); const c = cone(.9, 1.8, coral, 0, 0, 0, m, 20); c.rotation.z = -Math.PI / 2; c.position.x = .4; cyl(.2, .2, .7, ink, -.6, 0, 0, m, 12).rotation.z = Math.PI / 2; MEG.userData.m = m; }
  const PRc = hornero(Cc, 1.0); PRc.position.set(-5.2, 0, .6); PRc.rotation.y = .9; banda(PRc);
  const BUB = grp(-.2, 4.4, .4, Cc); { const t = ctex(800, 420, (x) => { x.fillStyle = '#fff'; x.beginPath(); x.ellipse(400, 190, 380, 170, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(140, 300); x.lineTo(60, 410); x.lineTo(260, 330); x.fill(); x.strokeStyle = '#e23b4a'; x.lineWidth = 14; x.beginPath(); x.ellipse(400, 190, 372, 162, 0, 0, 7); x.stroke(); x.fillStyle = '#e23b4a'; x.font = '170px ' + FF; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('¡LADRÓN!', 400, 196); }); plane(4.4, 2.3, t, 0, 0, 0, BUB, { transparent: true }); } BUB.visible = false; anchor('bub', BUB, 0, 0, 0);
  const EMB = grp(4.0, 0, -2.5, Cc); { box(6, 4.2, 3.5, cream, 0, 2.1, 0, EMB); box(6.6, .5, 4, marble2, 0, 4.45, 0, EMB); for (let i = -2; i <= 2; i++) cyl(.2, .2, 3.6, white, i * 1.2, 1.9, 1.95, EMB, 12); plane(4.6, .7, word('EMBAJADA DE BRASIL', '#0a5c40', 110, 1200, 180, '#fff4dc'), 0, 3.9, 1.8, EMB); const dr = grp(-.55, 0, 1.76, EMB); box(1.1, 2.4, .1, wood2, .55, 1.2, 0, dr); EMB.userData.dr = dr; const fp = pole('BR', 6.5, 2.4, 4.7, 0, EMB, 1); EMB.userData.fp = fp; box(1.2, 2.5, .05, basic({ color: 0xffd98a }), 0, 1.25, 1.72, EMB); } anchor('emb', EMB, 0, 5.2, 0);
  const AMB = capy(Cc, .95); AMB.position.set(4.0, 0, -.5); const SUIT = grp(0, -.25, .1, AMB.userData.hand); { box(.7, .5, .25, wood, 0, -.2, 0, SUIT); box(.3, .08, .08, ink, 0, .1, 0, SUIT); } anchor('amb', AMB, 0, 2.2, 0);

  // ================= D. GANÓ / TOMÓ NOTA
  const Dd = grp(1500, 0, 0, scene); floor(Dd, 0x9fd8b8);
  const POD = grp(-2.2, 0, -.5, Dd); { box(2.2, 2.0, 2, gold, 0, 1.0, 0, POD); box(2.0, 1.2, 2, steel, -2.1, .6, 0, POD); box(2.0, .8, 2, toon(0xc97a45), 2.1, .4, 0, POD); plane(1.2, 1.2, word('1', '#5a3a0a', 220, 400, 400), 0, 1.0, 1.01, POD, { transparent: true }); }
  const CD = capy(Dd, 1.0); CD.position.set(-2.2, 2.0, -.5); const TRO = grp(0, -.1, .25, CD.userData.hand); { cyl(.35, .18, .6, gold, 0, .5, 0, TRO, 16); cyl(.1, .1, .3, gold2, 0, .1, 0, TRO, 8); cyl(.28, .3, .1, gold2, 0, -.05, 0, TRO, 12); for (const q of [-1, 1]) { const h = mesh(new T.TorusGeometry(.18, .04, 6, 12, Math.PI), gold, q * .38, .55, 0, TRO); h.rotation.z = q * -Math.PI / 2; } }
  const WIN = plane(3.4, 1.0, word('GANÓ', '#ffffff', 160, 900, 260, '#0f8a5f', '#f2c14e'), -2.2, 4.5, -.4, Dd); WIN.visible = false; anchor('win', CD, 0, 3.0, 0);
  const NOTE = grp(3.2, 0, .2, Dd); { box(2.8, 3.6, .15, white, 0, 2.4, 0, NOTE); box(2.8, .3, .2, coral, 0, 4.25, 0, NOTE); for (let i = 0; i < 7; i++) sph(.06, steel2, -1.2 + i * .4, 4.3, .12, NOTE, 6); for (let i = 0; i < 7; i++) box(2.4, .02, .01, toon(0xa9c8ef), 0, 3.6 - i * .42, .08, NOTE); NOTE.userData.txt = plane(2.5, 1.5, word('TOMÓ\nNOTA', '#1e47b0', 140, 600, 420), 0, 2.4, .1, NOTE, { transparent: true }); cyl(.07, .07, .3, wood, -1.5, .15, 0, NOTE, 6); } anchor('note', NOTE, 0, 4.6, 0);
  const HD = hornero(Dd, 1.0); HD.position.set(1.4, 0, 1.6); HD.rotation.y = .6; banda(HD); const PEN = grp(0, -.6, .2, HD.userData.wings[1]); { cyl(.06, .06, .9, blu, 0, 0, 0, PEN, 8); cone(.06, .18, ink, 0, -.54, 0, PEN, 8).rotation.x = Math.PI; }
  const confDm = confetti(Dd, 110, 11);

  // ================= E. MERCOSUR: mesa, línea roja, acuerdo
  const Ee = grp(2000, 0, 0, scene); floor(Ee, 0x2a3466);
  const TAB = grp(-2.0, 0, -1.5, Ee); { cyl(2.6, 2.6, .25, wood, 0, 1.4, 0, TAB, 36); cyl(.3, .5, 1.3, wood2, 0, .65, 0, TAB, 12); plane(3.0, .7, word('MERCOSUR', '#ffffff', 120, 900, 210, '#1e47b0'), 0, 1.7, 2.7, TAB);
    ['AR', 'BR', 'UY', 'PY'].forEach((k, i) => { const a = i / 4 * Math.PI * 2 + .6, ch = grp(Math.cos(a) * 3.2, 0, Math.sin(a) * 3.2, TAB); box(.9, .12, .9, red2, 0, .9, 0, ch); box(.9, 1.1, .12, red2, 0, 1.45, .45, ch); ch.lookAt(TAB.position.x + 2000 - 2000, 0, 0); const f = flag(k, .8, .55, Math.cos(a) * 1.8 - .4, 2.2, Math.sin(a) * 1.8, TAB); cyl(.03, .03, .8, steel, Math.cos(a) * 1.8, 1.9, Math.sin(a) * 1.8, TAB, 6); }); }
  const LAS = box(14, .06, .22, basic({ color: 0xff2a3a }), 1.5, .05, 2.2, Ee); LAS.rotation.y = -.25; const LASg = box(14, .02, 1.0, basic({ color: 0xff2a3a, transparent: true, opacity: .3 }), 1.5, .04, 2.2, Ee); LASg.rotation.y = -.25; anchor('line', Ee, 1.5, .4, 2.2);
  const DEAL = grp(0, 0, 0, Ee); { box(2.4, .06, 1.7, white, 0, .05, 0, DEAL); const t = ctex(600, 420, (x) => { x.fillStyle = '#fff'; x.fillRect(0, 0, 600, 420); for (let i = 0; i < 7; i++) { x.fillStyle = i % 2 ? '#fff' : '#d8343f'; x.fillRect(0, 300 + i * 17, 600, 17); } x.fillStyle = '#1e47b0'; x.fillRect(0, 300, 160, 120); x.fillStyle = '#15202e'; x.font = '84px ' + FF; x.textAlign = 'center'; x.fillText('ACUERDO', 300, 120); x.font = '66px ' + FF; x.fillText('AR + EE.UU.', 300, 220); }); const pl = plane(2.3, 1.6, t, 0, .09, 0, DEAL); pl.rotation.x = -Math.PI / 2; } anchor('deal', DEAL, 0, .6, 0);
  const HE = hornero(Ee, 1.0); banda(HE); const CE = capy(Ee, 1.0); CE.position.set(3.4, 0, -1.4); CE.rotation.y = -.5; anchor('ce', CE, 0, 2.4, 0);
  const SIR = grp(5.2, 0, .4, Ee); { cyl(.1, .1, 3, steel2, 0, 1.5, 0, SIR, 8); SIR.userData.l = sph(.45, basic({ color: 0xff3344 }), 0, 3.2, 0, SIR, 14); SIR.userData.c = cone(.6, 1.6, basic({ color: 0xff6070, transparent: true, opacity: .35 }), 0, 3.2, 0, SIR, 16); }

  // ================= F. LISTA DE INVITADOS
  const Ff = grp(2500, 0, 0, scene); floor(Ff, 0x6b4bb0);
  const NAMES = ['CRISTINA', 'MACRI', 'KICILLOF', 'VILLARRUEL', 'MILEI'];
  const LIST = grp(0, 0, -1.5, Ff); { const t = ctex(700, 1000, (x) => { x.fillStyle = '#fff4dc'; x.fillRect(0, 0, 700, 1000); x.fillStyle = '#0a5c40'; x.fillRect(0, 0, 700, 170); x.fillStyle = '#f2c14e'; x.font = '78px ' + FF; x.textAlign = 'center'; x.fillText('INVITADOS', 350, 112); x.textAlign = 'left'; x.fillStyle = '#15202e'; x.font = '84px ' + FF; NAMES.forEach((n, i) => { x.fillText(n, 70, 300 + i * 160); x.strokeStyle = '#c8b89a'; x.lineWidth = 3; x.beginPath(); x.moveTo(60, 330 + i * 160); x.lineTo(640, 330 + i * 160); x.stroke(); }); x.fillStyle = '#a8741c'; x.font = '40px ' + FF; x.fillText('(Y OTROS)', 450, 985); });
    plane(5.6, 8, t, 0, 4.6, 0, LIST); for (const y of [.5, 8.7]) { const r = cyl(.35, .35, 6.2, gold2, 0, y, .05, LIST, 18); r.rotation.z = Math.PI / 2; } }
  const CHK = NAMES.map((n, i) => { const g = grp(2.0, 8.6 - (300 + i * 160) / 1000 * 8 + .25, .2, LIST); if (i < 4) { const a = box(.5, .16, .12, em, -.18, -.1, 0, g); a.rotation.z = -.8; const b = box(.95, .16, .12, em, .2, .12, 0, g); b.rotation.z = .9; } else { for (const q of [-1, 1]) { const b = box(1.0, .2, .14, red, 0, 0, 0, g); b.rotation.z = q * .785; } } g.visible = false; return g; });
  anchor('lx', CHK[4], 0, 0, 0); anchor('lv', CHK[3], 0, 0, 0); anchor('list', LIST, 0, 8.9, 0);
  const CF = capy(Ff, 1.0); CF.position.set(-2.7, 0, 2.2); CF.rotation.y = .5; const PF = grp(0, -.1, .2, CF.userData.hand); cyl(.1, .1, 1.6, gold, 0, .3, 0, PF, 8);
  const HF = hornero(Ff, 1.0); HF.position.set(2.7, 0, 2.2); HF.rotation.y = -.5; banda(HF);

  const cams = P.cam, gs = [A, B, Cc, Dd, Ee, Ff];
  function camAt(t) { let a = cams[0], b = a; for (let i = 0; i < cams.length; i++) if (cams[i][0] <= t) { a = cams[i]; b = cams[i + 1] || a; } const u = b === a || b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1), q(2) + .05 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); }
  return { outline: .0026, anchors: an, seek(t) {
    const tx = camAt(t), k = Math.max(0, Math.min(5, Math.round(tx / 500))); gs.forEach((g, i) => g.visible = i === k); scene.background = SK[k]; sun.position.set(k * 500 + 12, 26, 18); sun.target.position.set(k * 500, 0, 0);
    if (k === 0) { for (const key of Object.keys(A.userData)) wave(A.userData[key], t);
      const l = t - P.land; // la tarjeta cae girando hacia la VICE
      if (l < 0) { const u = ease(cl(t / Math.max(.01, P.land))); CARD.position.set(mix(.3, 2.3, u), mix(3.7, 2.0, u), mix(7.2, 4.1, u)); CARD.rotation.set(-.05, .25 * Math.sin(t * 3) * (1 - u) - .15 * u, .08 * Math.sin(t * 4) * (1 - u)); CARD.scale.setScalar(mix(.9, .6, u)); }
      else { const w = t - P.walk; const z = w > 0 ? 4.3 - 2.6 * ease(cl(w / 2.2)) : 4.3; CARD.position.set(2.3, 2.0 + .05 * Math.sin(t * 3), z + .5); CARD.rotation.set(-.05, -.15, .04 * Math.sin(t * 2)); CARD.scale.setScalar(.6); }
      const w = t - P.walk; VI.position.z = w > 0 ? 3.6 - 2.6 * ease(cl(w / 2.2)) : 3.6; hAnim(VI, t, { hold: l > 0 ? 1 : 0, wow: l > 0 && l < 1.2 ? 1 : 0, walk: w > 0 && w < 2.2 ? 1 : 0, jump: l > 0 && l < .8 });
      const o = t - P.out, cr = t - P.cross; hAnim(PR, t, { wow: o > 0 && cr < 0 ? 1 : 0, angry: cr > 0, cross: cr > 0, look: cr > 0 ? -.6 : .25, up: o > 0 && o < 1.4 ? 1 : 0 });
      pop(XA, t - P.xx, 1); XA.rotation.z = .1 * Math.sin(t * 3); NOA.visible = t > P.xx + .25 && t < P.cross; if (NOA.visible) NOA.lookAt(cam.position);
      cAnim(CA, t, { hold: 1, look: o > 0 ? .6 : -.2, wave: l > 0 && o < 0, tilt: cr > 0 ? .2 : 0 }); ropeA.position.y = .04 * Math.sin(t * 2);
      confA(confAm, t, l > 0 ? Math.min(1, l * 2) : 0, 0, 0, 2); const q = t - P.qq; qA.visible = q > 0; if (q > 0) { qA.position.set(-.3, mix(-3, 3.7, damp(q, 9, 4)), 3.0); qA.rotation.y = .4 * Math.sin(t * 1.8); }
      cal5.visible = t > P.qq - .4; if (cal5.visible) cal5.position.y = 6 * (1 - eout((t - P.qq + .4) / .3)) ** 1.4; }
    if (k === 1) { wave(B.userData.fa, t); wave(B.userData.fb, t); trucks.forEach((g, i) => { const d = i % 2 ? -1 : 1, x = ((((t * 2.2 + i * 3.1) % 18) + 18) % 18) - 9; g.position.x = d * x; g.rotation.y = d > 0 ? 0 : Math.PI; g.position.y = 1.1 + .03 * hop(t * 2 + i, 6); });
      const c = t - P.coins, n = c > 0 ? Math.min(24, Math.floor(c * 14)) : 0; for (let i = 0; i < 24; i++) { const y = i < n ? .16 + i * .34 + .4 * Math.max(0, 1 - (c * 14 - i)) : -50; D0.position.set(0, y, -3); D0.rotation.set(0, i * .4, .03 * Math.sin(i)); D0.scale.setScalar(1); D0.updateMatrix(); COINS.setMatrixAt(i, D0.matrix); } COINS.instanceMatrix.needsUpdate = true; coinTop.position.set(0, n > 0 ? .16 + (n - 1) * .34 + .17 + .01 : -50, -3);
      const d = t - P.day; dayB.visible = d > 0; if (d > 0) { dayB.position.y = 6 * (1 - eout(d / .3)) ** 1.4; dayB.rotation.z = .1 * Math.exp(-d * 4) * Math.sin(d * 16); } }
    if (k === 2) { const m = t - P.mega; MEG.userData.m.rotation.z = .08 * Math.sin(t * 2) + (m > 0 && m < 1 ? .15 * Math.sin(m * 30) * Math.exp(-m * 3) : 0); hAnim(PRc, t, { angry: m > 0, flap: m > 0 && m < .8, look: -.3 });
      pop(BUB, m, 1, 14, 4); BUB.rotation.z = m > 0 ? .06 * Math.sin(t * 9) : 0; if (BUB.visible) BUB.lookAt(cam.position);
      const a = t - P.amb; EMB.userData.dr.rotation.y = a > 0 ? (a < 1.4 ? -1.6 * ease(cl(a / .4)) : -1.6 * (1 - ease(cl((a - 1.4) / .3)))) : 0; AMB.position.z = a > .2 ? mix(-.5, 4.2, ease(cl((a - .2) / 1.6))) : -.5; AMB.position.x = 4.0 + (a > .2 ? -1.5 * ease(cl((a - .2) / 1.6)) : 0); AMB.rotation.y = a > .2 ? -.4 : 0; AMB.visible = a > 0;
      cAnim(AMB, t, { hold: 1, tilt: .15 * Math.sin(t * 6), look: -.3 }); AMB.position.y = a > .2 && a < 1.8 ? .1 * hop(t, 7) : 0; const fl = EMB.userData.fp; fl.userData.f.position.y = 6.5 - .95 - (a > .6 ? 3.6 * ease(cl((a - .6) / 1.4)) : 0); wave(fl.userData.f, t); }
    if (k === 3) { const w = t - P.win; cAnim(CD, t, { up: w > 0 ? 1 : .2, cheer: w > 0 ? 1 : 0, wow: w > 0 && w < 1 ? 1 : 0, jump: w > 0 ? 1 : 0 }); CD.position.y = 2.0 + (w > 0 ? .35 * hop(t, 8) : 0); pop(WIN, w, 1); if (WIN.visible) WIN.lookAt(cam.position);
      confA(confDm, t, w > 0 ? Math.min(1, w * 2) : 0, -2, 0, 0); const n = t - P.note; NOTE.userData.txt.visible = n > .3; NOTE.userData.txt.scale.set(Math.max(.01, cl((n - .3) / .5)), 1, 1); NOTE.userData.txt.position.x = -1.25 * (1 - cl((n - .3) / .5));
      hAnim(HD, t, { look: .7, down: .2, nod: n > 0 }); PEN.rotation.z = n > 0 ? .3 * Math.sin(t * 14) : 0; }
    if (k === 4) { const d = t - P.deal, li = t - P.line; const u = cl(d / 2.0); DEAL.position.set(mix(-1.5, 3.6, ease(u)), .02, mix(-.2, 4.4, ease(u))); DEAL.rotation.y = -.25; HE.position.set(DEAL.position.x - 1.5, 0, DEAL.position.z - .9); HE.rotation.y = .9; hAnim(HE, t, { walk: d > 0 && u < 1 ? 1 : 0, hold: 1, look: -.2 });
      const on = li > 0; LAS.material.color.setHex(on && Math.sin(t * 22) > 0 ? 0xffffff : 0xff2a3a); LASg.material.opacity = on ? .55 + .3 * Math.sin(t * 22) : .25; SIR.userData.c.rotation.z = on ? t * 9 : 0; SIR.userData.c.visible = on; SIR.userData.l.material.color.setHex(on && Math.sin(t * 16) > 0 ? 0xff2233 : 0x992233);
      cAnim(CE, t, { up: on ? 1 : 0, wow: on ? 1 : 0, look: -.4 }); }
    if (k === 5) { CHK.forEach((g, i) => pop(g, t - P.chkT[i], 1)); pop(CHK[4], t - P.nox, 1.2); CHK[4].rotation.z = .1 * Math.sin(t * 4); cAnim(CF, t, { hold: 1, look: .4, tilt: .1 * Math.sin(t * 2) }); hAnim(HF, t, { wow: t > P.nox ? 1 : 0, look: -.4, angry: t > P.nox + .8 }); LIST.rotation.y = .06 * Math.sin(t * .8); }
  } };
}
