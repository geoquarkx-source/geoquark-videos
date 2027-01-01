// "EE.UU. prohíbe venderle a China sus mejores chips de IA" (reel 01/01/2027). Seis decorados (x = 0/500/.../2500). Juguetes, personajes inventados (águila = EE.UU., panda = China).
//  GANCHO laboratorio con piso de placa de circuito: chip gigante de IA en un pedestal, panda con changuito que viene a buscarlo, BARRERA roja que baja de golpe, águila; ley con renglón de firma vacío y lapicera que no firma (0)
//  MOTOR chip que alimenta con cables de luz a un robot (IA) + muelle con 4 cajas CHINA/CUBA/RUSIA/IRÁN y sellos ✕ (500)
//  CONGRESO hemiciclo de 331 bancas que se prenden en verde, 0 en rojo / escritorio con la ley, sello VETO que sube y se va (1000)
//  UBICACIÓN chip con pin de mapa gigante y ondas / cinta de aeropuerto con valija que pasa por el escáner y suena la alarma (1500)
//  CHINA panda con megáfono ¡NADIE GANA! / 10 imanes de tierras raras, 7 se ponen rojos (2000)
//  CIERRE cinchada águila vs. panda con el chip en el medio (2500)
// Reusables nuevos: chip(), panda(), barrier(), pin(), magnet(), suitcase(), robot(), crate().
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
  function eagle(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bd = toon(0x5a3a22), b = grp(0, 0, 0, g);
    const body = sph(.8, bd, 0, 1.25, 0, b, 18); body.scale.set(1, 1.15, .85);
    const h = grp(0, 2.35, .05, b); sph(.5, white, 0, 0, 0, h, 18); const bk = mesh(new T.ConeGeometry(.15, .5, 10), yel, 0, -.08, .55, h); bk.rotation.x = Math.PI / 2;
    for (const q of [-1, 1]) { const e = grp(q * .2, .1, .4, h); sph(.11, white, 0, 0, 0, e, 10); sph(.06, ink, 0, 0, .07, e, 8); box(.22, .05, .05, ink, q * .2, .26, .44, h).rotation.z = q * -.25; }
    const wL = grp(-.75, 1.7, 0, b), wR = grp(.75, 1.7, 0, b); for (const [w, q] of [[wL, -1], [wR, 1]]) { const m = sph(.5, bd, q * .15, -.45, 0, w, 14); m.scale.set(.4, 1.2, .7); sph(.2, white, q * .22, -1.0, 0, w, 10); }
    for (const q of [-1, 1]) cyl(.06, .06, .5, yel, q * .3, .25, 0, g, 6);
    g.userData = { b, h, wL, wR }; return g; }
  const sign = (par, txt, bg, fg, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.06, .06, 2.2, wood2, 0, 1.1, 0, g, 8); box(2.6, 1.3, .1, toon(parseInt(bg.slice(1), 16)), 0, 2.6, 0, g); plane(2.5, 1.2, word(500, 240, txt, bg, fg, 80), 0, 2.6, .06, g, {}); return g; };
  const booms = [], boom = (par) => { const g = grp(0, 0, 0, par); const a = sph(1, glow(0xffb03a, { transparent: true, opacity: .9 }), 0, 0, 0, g, 14); const b = sph(.6, glow(0xfff2b0, { transparent: true, opacity: .95 }), 0, 0, 0, g, 12); const r = mesh(new T.TorusGeometry(1, .08, 6, 30), glow(0xffe08a, { transparent: true, opacity: .8 }), 0, .1, 0, g, false); r.rotation.x = Math.PI / 2; g.userData = { a, b, r }; g.visible = false; booms.push(g); return g; };
  const boomAnim = (g, v, s = 1) => { const u = g.userData; g.visible = v > 0 && v < .9; if (!g.visible) return; const k = eout(v / .5); u.a.scale.setScalar(s * (.3 + 1.6 * k)); u.a.material.opacity = .9 * (1 - v / .9); u.b.scale.setScalar(s * (.2 + 1.0 * k)); u.b.material.opacity = .95 * Math.max(0, 1 - v / .6); u.r.scale.setScalar(s * (.5 + 3 * k)); u.r.material.opacity = .8 * (1 - v / .9); };
  const flags = [], flagOn = (par, x, y, z, tex, s = 1, h = 2.6) => { const g = grp(x, y, z, par); cyl(.05, .05, h, white, 0, h / 2, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, h - .5, 0, g); g.userData.h = h; g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const FLU = ctex(270, 180, (x) => { for (let i = 0; i < 13; i++) { x.fillStyle = i % 2 ? '#fff' : '#d23a3a'; x.fillRect(0, i * 180 / 13, 270, 180 / 13 + 1); } x.fillStyle = '#2c4a9a'; x.fillRect(0, 0, 115, 97); x.fillStyle = '#fff'; for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { x.beginPath(); x.arc(14 + i * 22, 14 + j * 23, 4.5, 0, 7); x.fill(); } });
  const FLC = ctex(270, 180, (x) => { x.fillStyle = '#de2910'; x.fillRect(0, 0, 270, 180); const st5 = (cx, cy, r) => { x.beginPath(); for (let k = 0; k < 10; k++) { const rr = k % 2 ? r * .4 : r, b = -Math.PI / 2 + k * Math.PI / 5; x.lineTo(cx + rr * Math.cos(b), cy + rr * Math.sin(b)); } x.fill(); }; x.fillStyle = '#ffde00'; st5(45, 45, 27); st5(90, 18, 9); st5(108, 36, 9); st5(108, 63, 9); st5(90, 81, 9); });
  const G = { cyan: 0x3ff2ff, pcb: 0x1f6a4a, pcb2: 0x134a34, gold: 0xe8b53a, red: 0xe0283a, blu: 0x2a4aa8 };
  const pcbT = (c1, c2) => ctex(512, 512, (x) => { x.fillStyle = c1; x.fillRect(0, 0, 512, 512); x.strokeStyle = c2; x.lineWidth = 6; x.lineCap = 'round'; for (let i = 0; i < 26; i++) { let px = (i * 97) % 512, py = (i * 53) % 512; x.beginPath(); x.moveTo(px, py); for (let k = 0; k < 4; k++) { if ((i + k) % 2) px += 60 + (k * 31) % 80; else py += 60 + (k * 41) % 80; x.lineTo(px, py); } x.stroke(); x.fillStyle = c2; x.beginPath(); x.arc(px, py, 9, 0, 7); x.fill(); } });
  // ---- chip de IA de juguete: cuerpo negro, tapa dorada con "IA" y núcleo que brilla, patitas doradas en los 4 lados
  function chip(par, s = 1, label = 'IA') { const g = grp(0, 0, 0, par); g.scale.setScalar(s);
    const top = ctex(512, 512, (x) => { x.fillStyle = '#20232c'; x.fillRect(0, 0, 512, 512); x.strokeStyle = '#e8b53a'; x.lineWidth = 14; x.strokeRect(60, 60, 392, 392); x.fillStyle = '#e8b53a'; for (let i = 0; i < 6; i++) { x.fillRect(90 + i * 60, 90, 30, 30); x.fillRect(90 + i * 60, 392, 30, 30); } x.fillStyle = '#3ff2ff'; x.font = `400 200px ${FF}`; x.textAlign = 'center'; x.fillText(label, 256, 330); });
    const bd = box(3, .5, 3, [dark, dark, toon(0xffffff, { map: top }), dark, dark, dark], 0, .45, 0, g);
    const gm = toon(G.gold); for (let i = 0; i < 8; i++) { const o = -1.3 + i * .37; for (const [x, z, ry] of [[o, 1.62, 0], [o, -1.62, 0], [1.62, o, 1], [-1.62, o, 1]]) { const p = box(.16, .12, .5, gm, x, .25, z, g); p.rotation.y = ry * Math.PI / 2; } }
    const core = mesh(new T.PlaneGeometry(2.4, 2.4), glow(G.cyan, { transparent: true, opacity: .0, side: T.DoubleSide }), 0, .72, 0, g, false); core.rotation.x = -Math.PI / 2;
    g.userData = { core, bd }; return g; }
  // ---- panda (China) de frente (+z)
  function panda(par, s = 1) { const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const W0 = toon(0xf6f4f0), BK = toon(0x1b1a22);
    const body = sph(.8, W0, 0, 1.1, 0, b, 22); body.scale.set(1, 1.1, .9); const belly = sph(.5, toon(0xffffff), 0, 1.0, .45, b, 16); belly.scale.set(1, 1.1, .4);
    const h = grp(0, 2.25, .05, b); sph(.62, W0, 0, 0, 0, h, 22); for (const q of [-1, 1]) { sph(.2, BK, q * .45, .5, -.05, h, 12); const p = sph(.17, BK, q * .22, .05, .5, h, 12); p.scale.set(1, 1.3, .5); p.rotation.z = q * -.5; sph(.06, white, q * .2, .08, .6, h, 8); }
    sph(.09, BK, 0, -.15, .6, h, 10); const mo = box(.18, .03, .03, BK, 0, -.3, .58, h);
    const wL = grp(-.75, 1.55, 0, b), wR = grp(.75, 1.55, 0, b); for (const [w, q] of [[wL, -1], [wR, 1]]) { const a = mesh(new T.CapsuleGeometry(.22, .6, 6, 10), BK, q * .1, -.35, 0, w); }
    for (const q of [-1, 1]) { const l = mesh(new T.CapsuleGeometry(.26, .3, 6, 10), BK, q * .4, .3, .05, g); }
    g.userData = { b, h, wL, wR, mo }; return g; }
  const pAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3) + (o.jump ? .3 * hop(t, 6) : 0); u.h.rotation.y = (o.look || 0) + (o.shake ? .4 * Math.sin(t * 14) : 0); u.h.rotation.z = o.tilt || 0; u.wL.rotation.z = -(o.raiseL ? 2.4 : .2) ; u.wR.rotation.z = (o.raiseR ? 2.4 : o.push ? 1.3 : .2) + (o.flap ? .5 * hop(t, 8) : 0); u.wL.rotation.x = o.push ? -1.3 : 0; u.wR.rotation.x = o.push ? -1.3 : 0; u.mo.scale.y = o.talk ? 1 + 4 * hop(t, 12) : 1; };
  // ---- barrera tipo estacionamiento (brazo rojo y blanco) que baja; gira en z alrededor del poste
  function barrier(par, len = 6, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(.8, 1.6, .8, toon(0xffcc1a), 0, .8, 0, g); const arm = grp(0, 1.45, 0, g); const st = ctex(512, 32, (x) => { for (let i = 0; i < 8; i++) { x.fillStyle = i % 2 ? '#ffffff' : '#e0283a'; x.fillRect(i * 64, 0, 64, 32); } }); box(len, .28, .2, [toon(0xe0283a), toon(0xe0283a), toon(0xffffff, { map: st }), toon(0xffffff, { map: st }), toon(0xffffff, { map: st }), toon(0xffffff, { map: st })], len / 2 + .2, 0, 0, arm); const lamp = sph(.2, glow(0xff3a3a), 0, 1.75, 0, g, 10);
    const sg = plane(1.5, 1.5, ctex(256, 256, (x) => { x.fillStyle = '#e0283a'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.fillStyle = '#fff'; x.fillRect(40, 108, 176, 40); }), len * .6, .0, .16, arm, { transparent: true });
    g.userData = { arm, lamp }; return g; }
  // ---- pin de mapa gigante (gota invertida) con anillos de onda
  function pin(par, s = 1, col = 0xe0283a) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const m = toon(col); const hd = sph(.7, m, 0, 1.6, 0, g, 20); const c = mesh(new T.ConeGeometry(.6, 1.2, 20), m, 0, .72, 0, g); c.rotation.x = Math.PI; sph(.3, white, 0, 1.6, .5, g, 14);
    const rings = []; for (let i = 0; i < 3; i++) { const r = mesh(new T.RingGeometry(.9, 1.05, 40), glow(col, { transparent: true, opacity: .6, side: T.DoubleSide }), 0, .05, 0, g, false); r.rotation.x = -Math.PI / 2; rings.push(r); } g.userData = { rings }; return g; }
  // ---- imán de herradura (tierras raras) rojo o gris
  function magnet(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const mt = toon(0x8a8f9a); const u = mesh(new T.TorusGeometry(.6, .22, 12, 24, Math.PI), mt, 0, 1.3, 0, g); for (const q of [-1, 1]) { cyl(.22, .22, .7, mt, q * .6, .95, 0, g, 12); cyl(.23, .23, .28, toon(0xeeeeee), q * .6, .5, 0, g, 12); } g.userData = { mt }; return g; }
  // ---- valija con manija y ruedas
  function suitcase(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); box(2.0, 1.4, .8, toon(0x7a4ad8), 0, .9, 0, g); box(2.04, .1, .84, toon(0x5a34a8), 0, .9, 0, g); const hd = mesh(new T.TorusGeometry(.3, .07, 8, 16, Math.PI), dark, 0, 1.6, 0, g); for (const q of [-1, 1]) sph(.12, dark, q * .8, .15, 0, g, 8);
    const x = mesh(new T.PlaneGeometry(1.7, 1.1), glow(0x3ff2ff, { transparent: true, opacity: 0 }), 0, .9, .42, g, false); g.userData = { x }; return g; }
  // ---- robot (la IA) cabeza grande con ojos que se prenden
  function robot(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const bm = toon(0xdfe6ee); box(1.6, 1.8, 1.1, bm, 0, 1.2, 0, g); const h = grp(0, 2.7, 0, g); box(2.2, 1.6, 1.6, bm, 0, 0, 0, h); box(1.8, 1.0, .05, dark, 0, 0, .81, h);
    const eyes = []; for (const q of [-1, 1]) eyes.push(mesh(new T.CircleGeometry(.22, 20), glow(0x3ff2ff), q * .45, .05, .84, h, false)); cyl(.05, .05, .6, grey2, 0, 1.1, 0, h, 6); const bulb = sph(.16, glow(0xff3a3a), 0, 1.45, 0, h, 10);
    for (const q of [-1, 1]) { const a = mesh(new T.CapsuleGeometry(.18, .9, 4, 8), bm, q * 1.05, 1.3, 0, g); a.rotation.z = q * .2; }
    g.userData = { h, eyes, bulb }; return g; }
  // ---- caja de carga con el nombre del país y un sello ✕ que cae
  function crate(par, name, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const tx = word(300, 300, [name], '#c98a4a', '#2a1a0e', name.length > 5 ? 74 : 96, '#7a4a22'); box(2, 2, 2, [toon(0xc98a4a), toon(0xc98a4a), toon(0xb07a3a), toon(0xc98a4a), toon(0xffffff, { map: tx }), toon(0xc98a4a)], 0, 1, 0, g);
    const st = plane(.85, .85, ctex(256, 256, (x) => { x.fillStyle = 'rgba(255,255,255,.9)'; x.beginPath(); x.arc(128, 128, 118, 0, 7); x.fill(); x.strokeStyle = '#e0283a'; x.lineWidth = 16; x.beginPath(); x.arc(128, 128, 110, 0, 7); x.stroke(); x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(70, 70); x.lineTo(186, 186); x.moveTo(186, 70); x.lineTo(70, 186); x.stroke(); }), .62, 1.55, 1.02, g, { transparent: true }); g.userData = { st }; return g; }
  const bubble = (par, txt, w = 3, h = 1.3, fg = '#e0283a') => plane(w, h, ctex(Math.round(w * 200), Math.round(h * 200), (x) => { const W2 = w * 200, H2 = h * 200; x.fillStyle = '#ffffff'; x.strokeStyle = '#1a1626'; x.lineWidth = 14; x.beginPath(); x.roundRect(10, 10, W2 - 20, H2 - 60, 40); x.fill(); x.stroke(); x.beginPath(); x.moveTo(W2 * .3, H2 - 56); x.lineTo(W2 * .22, H2 - 8); x.lineTo(W2 * .44, H2 - 56); x.fill(); x.fillStyle = fg; x.textAlign = 'center'; x.font = `400 ${Math.round(H2 * .42)}px ${FF}`; x.fillText(txt, W2 / 2, H2 * .55, W2 - 60); }), 0, 0, 0, par, { transparent: true });
  const doc = (par, title, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); plane(2.2, 2.9, ctex(440, 580, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 440, 580); x.fillStyle = '#2a4aa8'; x.font = `400 92px ${FF}`; x.textAlign = 'center'; x.fillText(title, 220, 110); x.fillStyle = '#c9c0ae'; for (let i = 0; i < 7; i++) x.fillRect(50, 160 + i * 42, 340 - (i % 3) * 50, 14); x.fillStyle = '#1a1626'; x.fillRect(60, 500, 320, 6); x.font = `400 34px ${FF}`; x.fillText('FIRMA', 220, 545); }), 0, 0, 0, g); box(2.3, 3.0, .06, toon(0xdcd2bf), 0, 0, -.05, g); return g; };
  const penM = (par, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); cyl(.12, .12, 2.0, toon(0x1a1626), 0, 1.1, 0, g, 12); cyl(.13, .13, .3, gold, 0, 1.9, 0, g, 12); const tp = mesh(new T.ConeGeometry(.12, .3, 12), gold, 0, -.05, 0, g); tp.rotation.x = Math.PI; return g; };

  const SK = [skT('#0c1a2a', '#14344a', '#2a6a6a'), skT('#0a1020', '#162848', '#1f4a6a'), skT('#cfe6ff', '#e8f2ff', '#fff6e8'), skT('#101a30', '#20305a', '#3a4a8a'), skT('#3a0a12', '#7a1a22', '#e06a3a'), skT('#0d2a22', '#1f5a44', '#3fa07a')];
  scene.add(new T.HemisphereLight(0xeef6ff, 0x5a6a6a, 1.35)); const sun = new T.DirectionalLight(0xfff0dc, 2.2); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);
  const pcbFloor = (par, c1, c2) => { const t = pcbT(c1, c2); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(12, 12); const f = mesh(new T.PlaneGeometry(300, 300), lam(0xffffff, { map: t }), 0, 0, -40, par); f.rotation.x = -Math.PI / 2; return f; };

  // ================= A. GANCHO (x=0)
  const A = grp(0, 0, 0, scene); let chA, pdA, cartA, barA, eA, docA, penA, nsA; {
    pcbFloor(A, '#1f6a4a', '#e8b53a'); const ped = cyl(2.0, 2.3, 1.0, toon(0x2a3040), 0, .5, 1.2, A, 30); cyl(2.05, 2.05, .08, glow(G.cyan), 0, 1.02, 1.2, A, 30);
    chA = chip(A, .75); chA.position.set(0, 1.05, 1.2); chA.rotation.y = .5;
    pdA = panda(A, .95); pdA.position.set(2.4, 0, -.6); pdA.rotation.y = -.9;
    cartA = grp(0, 0, 0, A); { const bk = ctex(64, 64, (x) => { x.strokeStyle = '#aab3c0'; x.lineWidth = 5; for (let i = 0; i < 64; i += 12) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 64); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(64, i); x.stroke(); } }); const bs = box(1.8, 1.0, 1.2, lam(0xffffff, { map: bk, transparent: true, side: T.DoubleSide }), 0, 1.0, 0, cartA); for (const [x, z] of [[-.7, -.5], [.7, -.5], [-.7, .5], [.7, .5]]) sph(.14, dark, x, .15, z, cartA, 8); box(.08, .9, 1.2, grey2, .95, 1.4, 0, cartA); }
    barA = barrier(A, 5.0, 1.0); barA.position.set(1.5, 0, .4); barA.rotation.y = Math.PI / 2 + .25;
    eA = eagle(A, .95); eA.position.set(-2.3, 0, -.4); eA.rotation.y = .6; flagOn(A, -4.6, 0, -1.2, FLU, 1.1, 3.6); flagOn(A, 4.6, 0, -1.6, FLC, 1.1, 3.6);
    docA = doc(A, 'LEY', .9); docA.position.set(-.4, 4.25, -1.2); docA.rotation.y = .25; penA = penM(A, .9);
    nsA = plane(2.2, .9, word(440, 180, 'SIN FIRMA', '#e0283a', '#ffffff', 96, '#ffffff'), -.4, 3.35, -.7, A); nsA.rotation.y = .1;
    anchor('chA', chA, 0, 1.2, 0); anchor('pdA', pdA, 0, 3.2, 0); anchor('eA', eA, 0, 3.1, 0); anchor('docA', docA, 0, 1.6, 0); }

  // ================= B. MOTOR (x=500) + muelle con cajas (x+9.5)
  const B = grp(500, 0, 0, scene); let chB, robB, wiresB = [], cratesB = []; {
    pcbFloor(B, '#13294a', '#3ff2ff'); chB = chip(B, .7); chB.position.set(-1.7, .0, .8); chB.rotation.y = .3;
    robB = robot(B, .85); robB.position.set(1.7, 0, -.2); robB.rotation.y = -.3;
    for (let i = 0; i < 3; i++) { const cv = new T.CatmullRomCurve3([new T.Vector3(-1.0, .6, .6 + (i - 1) * .5), new T.Vector3(0, .2 + i * .2, .4 + (i - 1) * .4), new T.Vector3(1.2, 1.0 + i * .3, -.1)]); const w = mesh(new T.TubeGeometry(cv, 30, .08, 8), glow(G.cyan, { transparent: true, opacity: .25 }), 0, 0, 0, B, false); wiresB.push(w); }
    for (let i = 0; i < 6; i++) { const gr = grp(0, 0, 0, B); const gm = mesh(new T.TorusGeometry(.5, .16, 6, 12), gold, 0, 0, 0, gr); gr.position.set(-1.4 + (i % 3) * 1.4, 5.6 + Math.floor(i / 3) * 1.1, -2.2); gr.userData.k = i; wiresB.push(gr); }
    const D0 = grp(9.5, 0, 0, B); box(14, .4, 4, toon(0x6a5a4a), 0, .2, 0, D0); for (const [n, i] of [['CHINA', 0], ['CUBA', 1], ['RUSIA', 2], ['IRÁN', 3]]) { const c = crate(D0, n, 1.0); c.position.set(-1.1 + (i % 2) * 2.2, .4 + Math.floor(i / 2) * 2.05, .2); c.rotation.y = (i - 1.5) * .06; c.userData.y0 = c.position.y; cratesB.push(c); }
    anchor('chB', chB, 0, 1.0, 0); anchor('robB', robB, 0, 4.0, 0); anchor('dock', D0, 0, 3.5, 0); }

  // ================= C. CONGRESO (x=1000): hemiciclo 331 bancas / escritorio (x+9.5)
  const C = grp(1000, 0, 0, scene); let seats, nSeat = 331, docC, vetC, glowC, bubC; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0xd9c9a8), 0, 0, -40, C); fl.rotation.x = -Math.PI / 2;
    const dm = grp(0, 0, -7, C); box(12, 4, 3, white, 0, 2, 0, dm); mesh(new T.SphereGeometry(2.8, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), white, 0, 4, 0, dm); cyl(1.1, 1.1, 1.0, white, 0, 6.9, 0, dm, 20); sph(.4, white, 0, 7.6, 0, dm, 12); for (let i = 0; i < 8; i++) cyl(.22, .24, 3.6, cre, -4.2 + i * 1.2, 1.9, 1.6, dm, 12);
    const sg = new T.BoxGeometry(.28, .22, .28); seats = new T.InstancedMesh(sg, basic({ color: 0xffffff }), nSeat); noOL(seats); const m4 = new T.Matrix4(); let k = 0; const rows = [40, 46, 52, 58, 64, 71]; rows.forEach((n, r) => { const R = 3.2 + r * .62; for (let i = 0; i < n && k < nSeat; i++, k++) { const a = Math.PI * (.08 + .84 * i / (n - 1)); m4.makeTranslation(-Math.cos(a) * R, .15 + r * .22, -Math.sin(a) * R * .75 + 1.8); seats.setMatrixAt(k, m4); seats.setColorAt(k, new T.Color(0x5a6070)); } }); seats.count = k; C.add(seats);
    box(1.6, 1.1, .8, wood, 0, .55, 2.1, C);
    const D0 = grp(9.5, 0, 0, C); box(6, .25, 3, wood, 0, 1.6, 0, D0); for (const [x, z] of [[-2.7, -1.2], [2.7, -1.2], [-2.7, 1.2], [2.7, 1.2]]) box(.2, 1.5, .2, wood2, x, .75, z, D0);
    docC = doc(D0, 'LEY', .7); docC.position.set(-.6, 1.76, .1); docC.rotation.x = -Math.PI / 2 + .35;
    vetC = grp(1.6, 1.75, .2, D0); { cyl(.6, .6, .3, toon(0xe0283a), 0, 0, 0, vetC, 20); cyl(.15, .15, .9, wood2, 0, .6, 0, vetC, 10); sph(.3, wood2, 0, 1.15, 0, vetC, 12); const lb = plane(1.6, .5, word(320, 100, 'VETO', '#e0283a', '#ffffff', 80), 0, .0, .62, vetC); }
    glowC = mesh(new T.RingGeometry(1.5, 1.8, 40), glow(0x9bff6a, { transparent: true, opacity: 0, side: T.DoubleSide }), -.6, 1.8, .1, D0, false); glowC.rotation.x = -Math.PI / 2;
    bubC = bubble(D0, '¡MUCHOS PROBLEMAS!', 3.6, 1.2); bubC.position.set(-.4, 3.9, .2);
    flagOn(D0, 3.6, 0, -1.6, FLU, 1.0, 3.2);
    anchor('dm', dm, 0, 7, 0); anchor('docC', docC, 0, 0, 0); anchor('vetC', vetC, 0, 1.4, 0); }

  // ================= D. UBICACIÓN (x=1500): chip con pin / escáner de aeropuerto (x+10)
  const D = grp(1500, 0, 0, scene); let chD, pinD, scD, valD, alD, mapD; {
    pcbFloor(D, '#1a2444', '#7aa2ff');
    mapD = plane(12, 6, ctex(1024, 512, (x) => { x.fillStyle = '#20305a'; x.fillRect(0, 0, 1024, 512); x.fillStyle = '#3a5a9a'; const bl = [[120, 120, 160, 110], [250, 300, 90, 140], [470, 110, 110, 90], [520, 250, 110, 160], [640, 100, 260, 160], [820, 330, 100, 70]]; bl.forEach(([a, b, c, d]) => { x.beginPath(); x.ellipse(a + c / 2, b + d / 2, c / 2, d / 2, .3, 0, 7); x.fill(); }); x.strokeStyle = 'rgba(255,255,255,.12)'; x.lineWidth = 2; for (let i = 0; i < 1024; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 512); x.stroke(); } for (let i = 0; i < 512; i += 64) { x.beginPath(); x.moveTo(0, i); x.lineTo(1024, i); x.stroke(); } }), 0, 4.2, -4.0, D);
    chD = chip(D, .9); chD.position.set(0, 0, .4); chD.rotation.y = .4; pinD = pin(D, 1.1); pinD.position.set(0, 1.0, .4);
    const S0 = grp(10, 0, 0, D); const belt = box(14, .5, 2.2, toon(0x2a2a34), 0, .9, 0, S0); box(14, .06, 2.0, toon(0x44444e), 0, 1.17, 0, S0);
    scD = grp(0, 0, 0, S0); box(.6, 3.6, 2.8, toon(0xdfe6ee), -1.6, 1.8, 0, scD); box(.6, 3.6, 2.8, toon(0xdfe6ee), 1.6, 1.8, 0, scD); box(3.8, .7, 2.8, toon(0xdfe6ee), 0, 3.5, 0, scD); plane(2.6, .5, word(520, 100, 'RAYOS X', '#dfe6ee', '#2a4aa8', 80), 0, 3.5, 1.42, scD);
    const curt = mesh(new T.PlaneGeometry(2.6, 2.2), lam(0x2a2a40, { transparent: true, opacity: .55, side: T.DoubleSide }), 0, 2.2, 0, scD, false); curt.rotation.y = Math.PI / 2;
    alD = sph(.35, glow(0xff3a3a), 0, 4.1, 0, scD, 14);
    valD = suitcase(S0, .9); valD.position.set(-6, 1.2, 0);
    anchor('pinD', pinD, 0, 2.6, 0); anchor('valD', valD, 0, 2.0, 0); anchor('scD', scD, 0, 4.4, 0); }

  // ================= E. CHINA (x=2000): panda con megáfono / imanes (x+9.5)
  const E = grp(2000, 0, 0, scene); let pdE, megE, bubE, magsE = [], lblE; {
    const fl = mesh(new T.PlaneGeometry(300, 300), lam(0xb8342a), 0, 0, -40, E); fl.rotation.x = -Math.PI / 2; box(8, .4, 4, toon(0xe8b53a), 0, .2, 0, E);
    flagOn(E, -3.2, .4, -1.2, FLC, 1.2, 3.6); flagOn(E, 3.0, .4, -1.2, FLC, 1.2, 3.6);
    pdE = panda(E, 1.1); pdE.position.set(0, .4, .6);
    megE = grp(0, 0, 0, pdE.userData.wR); { const mg = mesh(new T.ConeGeometry(.5, 1.2, 18, 1, true), toon(0xffcc1a, { side: T.DoubleSide }), 0, 0, 0, megE); mg.rotation.z = Math.PI / 2; megE.position.set(.2, -.9, .4); megE.rotation.set(0, -Math.PI / 2, -1.4); }
    bubE = bubble(E, '¡NADIE GANA!', 3.4, 1.3); bubE.position.set(-.3, 4.3, .6);
    const M0 = grp(9.5, 0, 0, E); box(13, .4, 4, toon(0x2a2a34), 0, .2, 0, M0); for (let i = 0; i < 10; i++) { const m = magnet(M0, .85); m.position.set(-2.4 + (i % 5) * 1.2, .4, i < 5 ? -1.6 : 1.5); m.userData.y0 = .4; magsE.push(m); }
    lblE = plane(3.0, 1.4, word(600, 280, '70 %', '#e0283a', '#ffde00', 220, '#ffde00'), 0, 3.3, -2.6, M0);
    anchor('pdE', pdE, 0, 3.3, 0); anchor('mags', M0, 0, 2.4, 0); }

  // ================= F. CIERRE (x=2500): cinchada águila vs. panda con el chip en el medio
  const F = grp(2500, 0, 0, scene); let eF, pF, chF, ropeF; {
    pcbFloor(F, '#134a34', '#9bff6a'); cyl(2.2, 2.4, .6, toon(0x2a3040), 0, .3, 0, F, 30);
    chF = chip(F, .8); chF.position.set(0, .6, 0);
    eF = eagle(F, 1.05); eF.position.set(-3.3, 0, .8); eF.rotation.y = 1.0; pF = panda(F, 1.0); pF.position.set(3.3, 0, .8); pF.rotation.y = -1.0;
    ropeF = cyl(.09, .09, 6.0, toon(0xd9b27a), 0, 1.9, .8, F, 8); ropeF.rotation.z = Math.PI / 2;
    flagOn(F, -4.8, 0, -1.8, FLU, 1.1, 3.6); flagOn(F, 4.2, 0, -1.8, FLC, 1.1, 3.6);
    anchor('eF', eF, 0, 3.2, 0); anchor('pF', pF, 0, 3.4, 0); anchor('chF', chF, 0, 1.2, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const eAnim = (g, t, o = {}) => { const u = g.userData; u.b.position.y = .03 * Math.sin(t * 3.3) + (o.jump ? .3 * hop(t, 6) : 0); u.h.rotation.y = (o.look || 0) + .08 * Math.sin(t * 1.7); u.wR.rotation.z = o.hand ? 1.1 + .15 * Math.sin(t * 10) : o.pull ? 1.4 : .25; u.wL.rotation.z = -.25 - (o.wave ? .9 + .3 * Math.sin(t * 9) : o.pull ? 1.2 : 0); };
  const chipGlow = (c, t, k = 1) => { c.userData.core.material.opacity = k * (.25 + .2 * Math.sin(t * 6)); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(5, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    sun.intensity = id === 0 || id === 1 || id === 3 ? 1.6 : 2.3;
    if (A.visible) { chipGlow(chA, t); chA.position.y = 1.1 + .08 * Math.sin(t * 2); chA.rotation.y = .5 + .25 * Math.sin(t * .7);
      const bu = t - .2; barA.userData.arm.rotation.z = Math.PI / 2 * (1 - cl(bu / .35)) + (bu > .35 ? -.12 * land(bu - .35) : 0); barA.userData.lamp.visible = (t * 3) % 1 < .5;
      const pv = cl((t + .6) / .9); pdA.position.x = mix(4.4, 2.5, eout(pv)) + (t > .3 ? .35 * land(t - .3) : 0); pAnim(pdA, t, { push: t < .4, raiseL: t > .4 && t < P.chi + .6, shake: t > .4 && t < 2.0, look: .9, tilt: t > P.chi ? .15 : 0 }); cartA.position.set(pdA.position.x - 1.2, 0, -.2); cartA.rotation.y = -.2;
      eAnim(eA, t, { wave: t > P.proh - .2 && t < P.chi + .6, look: -.4 });
      const fv = t - P.trump; docA.position.y = 4.25 + .08 * Math.sin(t * 2); pop(docA, t - P.chip + .4, .9); penA.visible = docA.visible; penA.position.set(0 + (fv > 0 ? .25 * Math.sin(fv * 14) * Math.exp(-fv * 2) : 0), 3.05 + (fv > 0 ? .5 * eout(fv / .4) : .15 * Math.sin(t * 4)), -.7); penA.rotation.z = fv > 0 ? .8 * eout(fv / .4) : .3;
      pop(nsA, t - P.firm, 1, 14, 6); nsA.lookAt(cam.position.x, nsA.position.y, cam.position.z); }
    if (B.visible) { chipGlow(chB, t, 1.4); const mv = t - P.motor; wiresB.forEach((w, i) => { if (w.userData.k !== undefined) { w.visible = false; } else w.material.opacity = mv > 0 ? .5 + .4 * Math.sin(t * 12 - i) : .15; });
      robB.userData.eyes.forEach((e) => { e.scale.setScalar(mv > 0 ? 1 + .15 * Math.sin(t * 8) : .3); }); robB.userData.h.rotation.y = mv > 0 ? .2 * Math.sin(t * 2.5) : 0; robB.userData.h.position.y = 2.7 + (mv > 0 ? .1 * land(mv) : 0); robB.userData.bulb.visible = mv > 0 && (t * 3) % 1 < .6;
      const TS = [P.lista + .45, P.cuba, P.rus, P.iran]; cratesB.forEach((c, i) => { pop(c.userData.st, t - TS[i], 1, 15, 6); c.position.y = c.userData.y0 + (t > TS[i] ? .2 * land(t - TS[i]) : 0); }); }
    if (C.visible) { const col = new T.Color(); const nOn = Math.floor(331 * eout(cl((t - P.n331 + .2) / 1.5))); for (let k = 0; k < seats.count; k++) { seats.setColorAt(k, col.setHex(k < nOn ? 0x6aff5a : 0x5a6070)); } seats.instanceColor.needsUpdate = true;
      const vv = t - P.veto, pv = t - P.tru2; vetC.position.y = 1.75 + (pv > 0 ? 1.2 * eout(pv / .6) + .12 * Math.sin(t * 5) : 0) + (vv > 0 ? 7 * eout(vv / .7) : 0); vetC.rotation.z = vv > 0 ? 1.2 * eout(vv / .7) : .1 * Math.sin(t * 3);
      glowC.material.opacity = vv > .3 ? .85 * (.6 + .4 * Math.sin(t * 7)) : 0; glowC.scale.setScalar(1 + .1 * Math.sin(t * 5)); pop(bubC, t - P.prob + .35, 1); bubC.lookAt(cam.position); }
    if (D.visible) { chipGlow(chD, t); const dv = t - P.probar; pinD.visible = dv > -.1; pinD.position.y = 1.0 + (dv > 0 ? 2.2 * (1 - Math.exp(-dv * 5)) - .3 * land(dv) : 0) + .1 * Math.sin(t * 3); pinD.rotation.y = t * 1.5; pinD.scale.setScalar(Math.max(.01, 1.1 * damp(dv + .1)));
      pinD.userData.rings.forEach((r, i) => { const v = ((t * .8 + i / 3) % 1); r.scale.setScalar(1 + v * 3); r.material.opacity = dv > 0 ? .7 * (1 - v) : 0; r.position.y = -(pinD.position.y - 1.0) / 1.1 + .05; });
      const cv = t - P.contra + 1.4; valD.position.x = mix(-6.5, 5.5, cl(cv / 3.6)); valD.position.y = 1.2; const inSc = Math.abs(valD.position.x) < 1.7; valD.userData.x.material.opacity = inSc ? .7 : 0; alD.visible = (t > P.contra - .2) && (t * 4) % 1 < .55; alD.scale.setScalar(t > P.contra - .2 ? 1.3 : .8); }
    if (E.visible) { const nv = t - P.nadie; pAnim(pdE, t, { raiseR: 1, talk: t > P.chn && t < P.extr - .3, jump: t > P.cmed && t < P.cmed + .9, look: .15 }); pop(bubE, nv + .2, 1); bubE.lookAt(cam.position);
      const n7 = Math.round(10 * .7); magsE.forEach((m, i) => { const a = P.n70 - .3 + i * .09; const on = i < n7 && t > a; m.userData.mt.color.setHex(on ? 0xe0283a : 0x8a8f9a); m.position.y = .4 + (t > a && i < n7 ? .25 * land(t - a) : 0); m.rotation.y = .2 * Math.sin(t * 2 + i); });
      lblE.visible = false; }
    if (F.visible) { const k = .35 * Math.sin(t * 1.6); eF.position.x = -3.3 + k; pF.position.x = 3.3 + k; chF.position.x = k; ropeF.position.x = k; chipGlow(chF, t); chF.rotation.y = t * .6;
      eAnim(eF, t, { pull: 1, look: .3, jump: t > P.guer && t < P.guer + .8 }); pAnim(pF, t, { raiseL: 0, push: 1, look: -.3, jump: t > P.prot && t < P.prot + .8 }); }
  } };
}
