// "Brasil tiene un cañón de Paraguay hecho con campanas de iglesias" (reel 01/01/2027, 18:41). Siete decorados (x = 0..3000). Personajes inventados: tucán con banda verde = Brasil; pájaro campana (ave nacional de Paraguay) con banda roja = Paraguay.
// Reusables nuevos: cannon() con canRoll(), bell(), campana(), toucan() con banda, toyCar(), soldier(), phone() de mesa, palm(), sugar() (morro), ding() anillos de campanada.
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
  const bronze = toon(0xb8762e), bronze2 = toon(0x8a5420), verd = toon(0x4fa58f), stone = toon(0xcfc3ad), brick = toon(0xb0553a);
  const FLB = ctex(270, 180, (x) => { x.fillStyle = '#1f9a4a'; x.fillRect(0, 0, 270, 180); x.fillStyle = '#ffd21f'; x.beginPath(); x.moveTo(135, 18); x.lineTo(250, 90); x.lineTo(135, 162); x.lineTo(20, 90); x.fill(); x.fillStyle = '#2a3a9a'; x.beginPath(); x.arc(135, 90, 44, 0, 7); x.fill(); x.strokeStyle = '#fff'; x.lineWidth = 7; x.beginPath(); x.arc(135, 130, 62, -2.3, -.85); x.stroke(); });
  const FLP = ctex(270, 180, (x) => { x.fillStyle = '#d52b1e'; x.fillRect(0, 0, 270, 60); x.fillStyle = '#fff'; x.fillRect(0, 60, 270, 60); x.fillStyle = '#0038a8'; x.fillRect(0, 120, 270, 60); x.strokeStyle = '#2a7a3a'; x.lineWidth = 5; x.beginPath(); x.arc(135, 90, 20, 0, 7); x.stroke(); x.fillStyle = '#ffd21f'; x.beginPath(); x.arc(135, 90, 8, 0, 7); x.fill(); });
  const flags = [], flagOn = (par, x, y, z, tex, s = 1, h = 2.6) => { const g = grp(x, y, z, par); cyl(.05, .05, h, white, 0, h / 2, 0, g, 8); const f = new T.PlaneGeometry(1.5, 1.0, 10, 1); f.translate(.78, 0, 0); g.userData.f = mesh(f, basic({ map: tex, side: T.DoubleSide }), 0, h - .5, 0, g); g.scale.setScalar(s); flags.push(g); return g; };
  const wave = (g, t) => { const a = g.userData.f.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const x = a.getX(i); a.setZ(i, .16 * x * Math.sin(x * 3.6 - t * 10)); } a.needsUpdate = true; };
  const stampT = (l1, l2, c = '#e0283a') => ctex(640, 300, (x) => { x.translate(320, 150); x.rotate(-.08); x.fillStyle = 'rgba(255,250,240,.92)'; x.fillRect(-300, -130, 600, 260); x.strokeStyle = c; x.lineWidth = 20; x.strokeRect(-290, -120, 580, 240); x.fillStyle = c; x.textAlign = 'center'; x.font = `400 ${l2 ? 120 : 160}px ${FF}`; x.fillText(l1, 0, l2 ? 24 : 58, 540); if (l2) { x.font = `400 62px ${FF}`; x.fillText(l2, 0, 98, 520); } });
  const bubble = (par, txt, w = 3, h = 1.3, fg = '#d52b1e') => plane(w, h, ctex(Math.round(w * 200), Math.round(h * 200), (x) => { const W2 = w * 200, H2 = h * 200; x.fillStyle = '#ffffff'; x.strokeStyle = '#1a1626'; x.lineWidth = 14; x.beginPath(); x.roundRect(10, 10, W2 - 20, H2 - 60, 40); x.fill(); x.stroke(); x.beginPath(); x.moveTo(W2 * .3, H2 - 56); x.lineTo(W2 * .22, H2 - 8); x.lineTo(W2 * .44, H2 - 56); x.fill(); x.fillStyle = fg; x.textAlign = 'center'; x.font = `400 ${Math.round(H2 * .4)}px ${FF}`; x.fillText(txt, W2 / 2, H2 * .55, W2 - 60); }), 0, 0, 0, par, { transparent: true });
  // ---- cañón de bronce con cureña de madera y dos ruedas grandes (el caño apunta a +x)
  function cannon(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s);
    const pts = [[0, .0], [.42, .0], [.5, .12], [.5, .3], [.46, .34], [.46, 1.1], [.5, 1.16], [.5, 1.26], [.42, 1.32], [.38, 2.6], [.42, 2.68], [.42, 2.8], [.34, 2.86], [.36, 3.3], [.44, 3.36], [.44, 3.55], [.26, 3.55], [.26, 3.5]].map(([r, y]) => new T.Vector2(r, y));
    const brl = grp(0, 1.55, 0, g); const b = mesh(new T.LatheGeometry(pts, 28), bronze, 0, 0, 0, brl); b.rotation.z = -Math.PI / 2; b.position.x = -1.5;
    const ca = sph(.3, bronze, -1.62, 0, 0, brl, 14); sph(.14, bronze2, -1.95, 0, 0, brl, 10); const bore = cyl(.22, .22, .06, ink, 2.06, 0, 0, brl, 18); bore.rotation.z = Math.PI / 2;
    for (const q of [-1, 1]) { const tr = cyl(.12, .12, .3, bronze2, .0, 0, q * .5, brl, 10); tr.rotation.x = Math.PI / 2; }
    const cr = grp(0, 0, 0, g); for (const q of [-1, 1]) { const ch = box(3.0, .5, .16, wood, -.5, 1.05, q * .45, cr); ch.rotation.z = .22; } box(.5, .2, 1.0, wood2, -1.8, .55, 0, cr); box(.8, .22, 1.0, wood2, .2, 1.3, 0, cr);
    const wh = []; for (const q of [-1, 1]) { const w = grp(0, .85, q * .72, g); const rim = mesh(new T.TorusGeometry(.78, .09, 8, 28), wood2, 0, 0, 0, w); const hub = cyl(.16, .16, .22, ink, 0, 0, 0, w, 12); hub.rotation.x = Math.PI / 2; for (let i = 0; i < 8; i++) { const sp = box(.06, 1.5, .06, wood, 0, 0, 0, w); sp.rotation.z = i * Math.PI / 8; } wh.push(w); }
    const ax = cyl(.08, .08, 1.6, ink, 0, .85, 0, g, 8); ax.rotation.x = Math.PI / 2;
    const shine = plane(3.2, .7, ctex(256, 64, (x) => { const gr = x.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, 'rgba(255,240,180,0)'); gr.addColorStop(.5, 'rgba(255,240,180,.9)'); gr.addColorStop(1, 'rgba(255,240,180,0)'); x.fillStyle = gr; x.fillRect(0, 0, 256, 64); }), 0, 1.55, .5, g, { transparent: true, depthWrite: false, blending: T.AdditiveBlending }); shine.material.opacity = 0;
    g.userData = { brl, wh, shine }; return g; }
  const canRoll = (c, dx) => { c.userData.wh.forEach((w) => { w.rotation.z = -dx / .78; }); };
  // ---- campana de iglesia de bronce con badajo
  function bell(par, s = 1) { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const pts = [[.0, 1.2], [.22, 1.2], [.3, 1.1], [.34, .8], [.42, .4], [.6, .12], [.66, .0], [.6, -.02]].map(([r, y]) => new T.Vector2(r, y));
    mesh(new T.LatheGeometry(pts, 24), toon(0xe0a048, { side: T.DoubleSide }), 0, 0, 0, g); const cl_ = sph(.12, bronze2, 0, .05, 0, g, 10); const ear = mesh(new T.TorusGeometry(.12, .05, 6, 12), bronze2, 0, 1.28, 0, g); g.userData = { cl: cl_ }; return g; }
  // ---- tucán (Brasil) y pájaro campana (Paraguay, el ave nacional): blanco con barbas negras que cuelgan
  function toucan(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { wings: [] };
    const bd = sph(.5, toon(0x14161c), 0, 1.0, 0, b, 20); bd.scale.set(.95, 1.15, .9); const ch = sph(.36, toon(0xfff2c8), 0, 1.2, .25, b, 16); ch.scale.set(.9, .8, .6); sph(.2, toon(0xffd21f), 0, 1.0, .33, b, 12).scale.set(1, .6, .5);
    const h = grp(0, 1.65, .05, b); sph(.36, toon(0x14161c), 0, 0, 0, h, 18); const fc = sph(.24, white, 0, 0, .18, h, 14); fc.scale.set(1, .9, .7);
    const bk = mesh(new T.CapsuleGeometry(.17, .55, 6, 12), toon(0xff8a1f), 0, -.02, .62, h); bk.rotation.x = Math.PI / 2; bk.scale.set(1, 1, .85); const tip = sph(.12, ink, 0, -.03, .98, h, 10); tip.scale.set(.9, .8, .9); box(.36, .05, .5, toon(0xffd21f), 0, .1, .55, h);
    for (const q of [-1, 1]) { const e = grp(q * .17, .07, .3, h); sph(.11, toon(0x6fd3ff), 0, 0, 0, e, 12); sph(.06, ink, 0, 0, .07, e, 10); }
    for (const q of [-1, 1]) { const w = grp(q * .48, 1.25, -.02, b); const wm = sph(.4, toon(0x1d2028), 0, -.3, 0, w, 14); wm.scale.set(.32, 1, .65); u.wings.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, toon(0x6fa8dc), q * .2, .25, 0, g, 6);
    const sash = mesh(new T.CylinderGeometry(.52, .52, .16, 22, 1, true), basic({ color: 0x1f9a4a, side: T.DoubleSide }), 0, 1.02, 0, b, false); sash.rotation.z = .5;
    u.b = b; u.h = h; g.userData = u; return g; }
  function campana(par, s = 1) {
    const g = grp(0, 0, 0, par), b = grp(0, 0, 0, g); g.scale.setScalar(s); const u = { wings: [] }; const WH = toon(0xf8f6f0);
    const bd = sph(.55, WH, 0, 1.05, 0, b, 20); bd.scale.set(1, 1.1, .95);
    const h = grp(0, 1.75, .05, b); sph(.4, WH, 0, 0, 0, h, 18); const bk = mesh(new T.ConeGeometry(.12, .32, 10), ink, 0, -.05, .45, h); bk.rotation.x = Math.PI / 2;
    u.wat = []; for (let i = 0; i < 7; i++) { const a = (i - 3) * .12; const w = mesh(new T.CapsuleGeometry(.025, .3, 3, 6), toon(0x2a2f38), Math.sin(a) * .18, -.34, .34 + Math.cos(a) * .02, h); u.wat.push(w); }
    const ring = mesh(new T.TorusGeometry(.36, .05, 6, 18), toon(0x4a8ad8), 0, -.08, .02, h); ring.rotation.x = Math.PI / 2;
    u.brows = []; for (const q of [-1, 1]) { const e = grp(q * .18, .08, .32, h); sph(.11, white, 0, 0, 0, e, 12); sph(.065, ink, 0, 0, .07, e, 10); const br = box(.2, .05, .05, ink, q * .18, .24, .36, h); br.rotation.z = q * .25; u.brows.push(br); }
    for (const q of [-1, 1]) { const w = grp(q * .52, 1.3, 0, b); const wm = sph(.42, toon(0xe8e4da), 0, -.3, 0, w, 14); wm.scale.set(.32, 1, .65); u.wings.push(w); }
    for (const q of [-1, 1]) cyl(.05, .05, .5, toon(0x3a3f48), q * .2, .25, 0, g, 6);
    const sash = mesh(new T.CylinderGeometry(.57, .57, .16, 22, 1, true), basic({ color: 0xd52b1e, side: T.DoubleSide }), 0, 1.07, 0, b, false); sash.rotation.z = -.5;
    u.b = b; u.h = h; g.userData = u; return g; }
  const bAnim = (g, t, o = {}) => { const u = g.userData; u.wings.forEach((a, i) => { const s = i ? -1 : 1; a.rotation.z = s * (o.flap ? 1 + .7 * Math.sin(t * 20 + i) : o.up ? 2.3 : .15 + .05 * Math.sin(t * 3)); }); u.b.position.y = (o.jump ? .3 * hop(t, 7) : 0) + .02 * Math.sin(t * 3); u.h.rotation.z = (o.tilt || 0) + .1 * Math.sin(t * 2.6); u.h.rotation.y = (o.look || 0) + (o.shake ? .35 * Math.sin(t * 14) : 0);
    if (u.wat) u.wat.forEach((w, i) => { w.rotation.x = .25 * Math.sin(t * 6 + i); }); if (u.brows) u.brows.forEach((br, i) => { br.rotation.z = (i ? -1 : 1) * (o.angry ? -.35 : .25); }); };
  const palm = (par, x, z, s = 1) => { const g = grp(x, 0, z, par); g.scale.setScalar(s); for (let i = 0; i < 6; i++) { cyl(.18 - i * .015, .2 - i * .015, .8, toon(0x8a6a44), Math.sin(i * .5) * .15 * i, .4 + i * .78, 0, g, 8); } for (let i = 0; i < 7; i++) { const l = box(2.2, .06, .5, toon(0x2f9a5a), 0, 0, 0, grp(.6, 4.8, 0, g)); l.parent.rotation.y = i * .9; l.position.x = 1.0; l.rotation.z = -.35; } return g; };
  const sugar = (par, x, z, s = 1, c = 0x4a7a6a) => { const g = grp(x, 0, z, par); const m = sph(3, toon(c), 0, 0, 0, g, 18); m.scale.set(.75 * s, 2.0 * s, .75 * s); return g; };
  const toyCar = (par, c) => { const g = grp(0, 0, 0, par); const m = toon(c); box(1.2, .4, .65, m, 0, .35, 0, g); box(.7, .32, .6, m, -.05, .7, 0, g); box(.5, .22, .62, lam(0xbfe8ff), -.05, .72, 0, g); for (const [x, z] of [[-.38, -.33], [.38, -.33], [-.38, .33], [.38, .33]]) { const w = cyl(.14, .14, .1, ink, x, .15, z, g, 10); w.rotation.x = Math.PI / 2; } return g; };
  const soldier = (par, c = 0x2a5aa8) => { const g = grp(0, 0, 0, par); const b = grp(0, 0, 0, g); mesh(new T.CapsuleGeometry(.24, .5, 4, 10), toon(c), 0, .9, 0, b); sph(.22, toon(0xf2c49a), 0, 1.55, 0, b, 12); cyl(.2, .22, .32, toon(0x1a1626), 0, 1.78, 0, b, 12); box(.3, .05, .15, toon(0xffd21f), 0, 1.7, .22, b); const arms = []; for (const q of [-1, 1]) { const a = grp(q * .3, 1.15, 0, b); mesh(new T.CapsuleGeometry(.08, .45, 3, 8), toon(c), 0, -.25, 0, a); arms.push(a); } for (const q of [-1, 1]) cyl(.08, .08, .5, toon(0x1a1626), q * .12, .25, 0, g, 6); g.userData = { b, arms }; return g; };
  const phone = (par, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); const m = toon(0xe0342b); box(1.4, .5, 1.0, m, 0, .25, 0, g); const dial = cyl(.34, .34, .06, white, 0, .52, .1, g, 18); const hs = grp(0, .68, 0, g); const h = mesh(new T.CapsuleGeometry(.12, 1.0, 6, 12), m, 0, 0, 0, hs); h.rotation.z = Math.PI / 2; for (const q of [-1, 1]) cyl(.2, .18, .2, m, q * .55, -.1, 0, hs, 14); g.userData = { hs }; return g; };
  const doc = (par, title, lines, s = 1) => { const g = grp(0, 0, 0, par); g.scale.setScalar(s); plane(2.2, 2.9, ctex(440, 580, (x) => { x.fillStyle = '#fffaf0'; x.fillRect(0, 0, 440, 580); x.fillStyle = '#0038a8'; x.font = `400 78px ${FF}`; x.textAlign = 'center'; x.fillText(title, 220, 100, 400); x.fillStyle = '#d52b1e'; x.font = `400 60px ${FF}`; x.fillText(lines, 220, 170, 400); x.fillStyle = '#c9c0ae'; for (let i = 0; i < 7; i++) x.fillRect(50, 230 + i * 40, 340 - (i % 3) * 50, 14); }), 0, 0, 0, g); box(2.3, 3.0, .06, toon(0xdcd2bf), 0, 0, -.05, g); return g; };
  const tileT = (c1, c2) => { const t = ctex(256, 256, (x) => { x.fillStyle = c1; x.fillRect(0, 0, 256, 256); x.strokeStyle = c2; x.lineWidth = 6; for (let i = 0; i <= 256; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 256); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(256, i); x.stroke(); } }); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(40, 40); return t; };
  const floor = (par, c1, c2) => { const f = mesh(new T.PlaneGeometry(300, 300), lam(0xffffff, { map: tileT(c1, c2) }), 0, 0, -40, par); f.rotation.x = -Math.PI / 2; return f; };
  const rings = [], ding = (par, x, y, z, c = 0xffd27a) => { const r = mesh(new T.TorusGeometry(1, .06, 6, 32), glow(c, { transparent: true, opacity: 0 }), x, y, z, par, false); rings.push(r); return r; };
  const dingAnim = (r, v, s = 1) => { r.visible = v > 0 && v < .7; if (!r.visible) return; r.scale.setScalar(s * (.3 + 2.4 * eout(v / .7))); r.material.opacity = .9 * (1 - v / .7); r.lookAt(cam.position); };

  const SK = [skT('#ff9a5a', '#ffc98a', '#fff0d0'), skT('#2a5aa8', '#6aa0d8', '#e8f0ff'), skT('#5ab0e8', '#a8dcf6', '#fff6e0'), skT('#1c2a4a', '#3a4a7a', '#7a6a9a'), skT('#2a7a6a', '#6ab8a0', '#f0f6e0'), skT('#e8dcc8', '#f4ead8', '#fff8ea'), skT('#b8762e', '#f0b86a', '#fff0d0')];
  scene.add(new T.HemisphereLight(0xfff3e6, 0x8a7a6a, 1.35)); const sun = new T.DirectionalLight(0xffe6cf, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -.0008; { const c = sun.shadow.camera; c.left = c.bottom = -26; c.right = c.top = 26; c.far = 170; } scene.add(sun, sun.target);

  // ================= A. GANCHO (x=0): patio del museo en Río; campanas que caen y se funden en el cañón; tucán encima, pájaro campana reclamando
  const A = grp(0, 0, 0, scene); let canA, bellsA = [], tucA, pyA, bubA, ringsA = []; {
    floor(A, '#e8dcc4', '#c8b898'); sugar(A, -9, -24, 1.1); sugar(A, -3, -28, .8, 0x3a6a5a); palm(A, -5.2, -3, 1.0); palm(A, 5.4, -4, .9);
    box(14, 3.2, .6, toon(0xf4ead8), 0, 1.6, -6, A); for (let i = 0; i < 7; i++) { cyl(.25, .28, 3.0, white, -6 + i * 2, 1.5, -5.5, A, 12); }
    box(3.4, .5, 1.8, stone, 0, .25, .4, A);
    canA = cannon(A, 1.0); canA.position.set(0, .5, .4); canA.rotation.y = .5;
    for (let i = 0; i < 5; i++) { const b = bell(A, .8); b.userData.x0 = [-1.4, 1.3, -.6, .9, 0][i]; b.userData.z0 = [.2, .8, -.6, -.2, 1.0][i]; bellsA.push(b); ringsA.push(ding(A, 0, 2.2, .6)); }
    tucA = toucan(A, .9); tucA.position.set(-.7, 2.35, .0); tucA.rotation.y = .6;
    pyA = campana(A, 1.0); pyA.position.set(1.75, 0, 2.2); pyA.rotation.y = -.6;
    bubA = bubble(A, '¡ES NUESTRO!', 2.4, 1.0); bubA.position.set(.55, 3.35, 2.2);
    flagOn(A, -3.6, 0, -1.6, FLB, 1.1, 3.6); flagOn(A, 3.8, 0, -2.0, FLP, 1.1, 3.6);
    anchor('canA', canA, 0, 1.6, 0); anchor('pyA', pyA, 0, 2.6, 0); anchor('tucA', tucA, 0, 2.4, 0); }

  // ================= B. 12 TONELADAS (x=500): cañón + 12 autitos que aparecen / HUMAITÁ: soldaditos que se lo llevan (x+10)
  const B = grp(500, 0, 0, scene); let canB, carsB = [], canB2, solsB = [], ropeB; {
    floor(B, '#cfe0f0', '#a8c0dc'); canB = cannon(B, .85); canB.position.set(0, 0, -1.0); canB.rotation.y = .35;
    const cc = [0xd52b1e, 0x1f9a4a, 0xffd21f, 0x2a5aa8, 0xff8a1f, 0x7a4ad8]; for (let i = 0; i < 12; i++) { const c = toyCar(B, cc[i % 6]); c.position.set(-2.1 + (i % 4) * 1.4, 0, 1.2 + Math.floor(i / 4) * 1.0); c.rotation.y = .2; c.scale.setScalar(.85); carsB.push(c); }
    const H0 = grp(10, 0, 0, B); const wt = ctex(256, 128, (x) => { x.fillStyle = '#b0553a'; x.fillRect(0, 0, 256, 128); x.strokeStyle = '#7a3a26'; x.lineWidth = 4; for (let j = 0; j < 128; j += 24) { x.beginPath(); x.moveTo(0, j); x.lineTo(256, j); x.stroke(); for (let i = (j / 24) % 2 ? 0 : 20; i < 256; i += 40) { x.beginPath(); x.moveTo(i, j); x.lineTo(i, j + 24); x.stroke(); } } }); wt.wrapS = T.RepeatWrapping; wt.repeat.set(4, 1);
    box(16, 2.6, 1.2, toon(0xffffff, { map: wt }), 0, 1.3, -4.0, H0); for (let i = 0; i < 9; i++) box(.9, .6, 1.2, brick, -7.2 + i * 1.8, 2.9, -4.0, H0);
    plane(4.2, 1.0, word(840, 200, 'HUMAITÁ', '#f4ead8', '#7a3a26', 150, '#7a3a26'), 0, 1.5, -3.36, H0);
    const rv = mesh(new T.PlaneGeometry(60, 6), lam(0x4a8ab8), 0, .02, -7.5, H0, false); rv.rotation.x = -Math.PI / 2;
    canB2 = cannon(H0, .75); canB2.position.set(-1.0, 0, .3); canB2.rotation.y = Math.PI;
    for (let i = 0; i < 3; i++) { const s = soldier(H0, 0x2a5aa8); s.position.set(1.0 + i * .8, 0, .6 + (i % 2) * .3); s.rotation.y = -Math.PI / 2 + .3; solsB.push(s); }
    flagOn(H0, 3.4, 0, -.8, FLB, .9, 3.2);
    ropeB = cyl(.04, .04, 2.6, toon(0xd9b27a), 0, 1.0, .6, H0, 6); ropeB.rotation.z = Math.PI / 2;
    anchor('canB', canB, 0, 1.6, 0); anchor('carsB', B, 0, 1.2, 2.2); anchor('hum', H0, 0, 3.0, -4); }

  // ================= C. MUSEO EN RÍO (x=1000): fachada con columnas, cañón en pedestal, carta de Paraguay y sello NO
  const C = grp(1000, 0, 0, scene); let canC, letC, stC; {
    floor(C, '#e4dccb', '#c4b898'); sugar(C, -6, -26, 1.3); sugar(C, 2, -30, .9, 0x3a6a5a); palm(C, -5.5, -4.5, 1.1); palm(C, 5.5, -4.5, 1.1);
    const M = grp(0, 0, -5.5, C); box(11, .5, 3, stone, 0, .25, 1.2, M); box(11, 5.2, 2.4, toon(0xf4ead8), 0, 3.0, -.6, M); for (let i = 0; i < 6; i++) cyl(.32, .36, 4.2, white, -4.2 + i * 1.68, 2.6, 1.0, M, 14);
    const ped = new T.Shape(); ped.moveTo(-5.8, 0); ped.lineTo(5.8, 0); ped.lineTo(0, 1.6); ped.lineTo(-5.8, 0); const pe = mesh(new T.ExtrudeGeometry(ped, { depth: .6, bevelEnabled: false }), toon(0xf4ead8), 0, 4.9, .8, M);
    plane(4.6, .62, word(1100, 150, 'MUSEO HISTÓRICO NACIONAL', '#f4ead8', '#2a5aa8', 100), 0, 5.4, 1.45, M);
    box(2.8, 1.0, 1.6, toon(0x8a8478), 0, .5, .2, C); canC = cannon(C, .85); canC.position.set(0, 1.0, .2); canC.rotation.y = .6;
    for (const q of [-1, 1]) { cyl(.06, .06, 1.0, gold, q * 1.9, .5, 1.6, C, 8); } const rp = cyl(.05, .05, 3.8, toon(0xb81f33), 0, .9, 1.6, C, 8); rp.rotation.z = Math.PI / 2;
    letC = doc(C, 'PARAGUAY PIDE', '2013', .75); stC = plane(2.2, 1.05, stampT('NO'), 0, 0, 0, C, { transparent: true });
    anchor('canC', canC, 0, 1.6, 0); anchor('letC', letC, 0, 1.2, 0); anchor('musC', M, 0, 6.2, 1); }

  // ================= D. DISCURSO (x=1500): tucán en atril con micrófono / TELÉFONO (x+10): pájaro campana llama al embajador
  const D = grp(1500, 0, 0, scene); let tucD, bubD, phD, pyD, bubD2, plqD; {
    floor(D, '#2a3050', '#3a4470'); const cur = plane(16, 9, ctex(256, 128, (x) => { const gr = x.createLinearGradient(0, 0, 256, 0); for (let i = 0; i <= 8; i++) gr.addColorStop(i / 8, i % 2 ? '#1a6a3a' : '#2a8a4a'); x.fillStyle = gr; x.fillRect(0, 0, 256, 128); }), 0, 4.5, -4, D);
    const at_ = grp(0, 0, .6, D); box(1.6, 2.0, 1.0, wood, 0, 1.0, 0, at_); box(1.8, .15, 1.2, wood2, 0, 2.05, -.05, at_); plane(1.2, .6, FLB, 0, 1.3, .51, at_); const mic = cyl(.03, .03, .8, grey2, .2, 2.5, .35, at_, 6); mic.rotation.x = .5; sph(.1, ink, .2, 2.85, .55, at_, 10);
    tucD = toucan(D, 1.0); tucD.position.set(0, 1.0, -.3);
    bubD = bubble(D, '¡NO OLVIDEN!', 3.0, 1.1); bubD.position.set(-.8, 3.55, .2);
    const P0 = grp(10, 0, 0, D); box(5, 1.2, 2.4, wood, 0, .6, 0, P0); phD = phone(P0, .9); phD.position.set(.8, 1.2, .2);
    pyD = campana(P0, 1.0); pyD.position.set(-1.2, 1.2, -.1); pyD.rotation.y = .3;
    bubD2 = bubble(P0, '¡EMBAJADOR, VENGA!', 3.4, 1.1); bubD2.position.set(-.3, 3.35, .2);
    plqD = null; if (0) plane(2.6, .5, word(520, 100, 'CANCILLERÍA · ASUNCIÓN', '#0038a8', '#ffffff', 60), 0, .6, 1.22, P0);
    flagOn(P0, -2.9, 0, -1.2, FLP, 1.0, 3.4);
    anchor('tucD', tucD, 0, 2.6, 0); anchor('phD', phD, 0, 1.0, 0); anchor('pyD', pyD, 0, 2.6, 0); }

  // ================= E. PROMESA (x=2000): mesa en Montevideo, apretón de alas, el cañón con moño de regalo
  const E = grp(2000, 0, 0, scene); let tucE, pyE, canE, bowE, sgE; {
    floor(E, '#d8ecd8', '#b0d0b8'); box(4.4, .2, 2.0, toon(0xf4ead8), 0, 1.3, .8, E); for (const [x, z] of [[-2, .0], [2, .0], [-2, 1.6], [2, 1.6]]) cyl(.08, .08, 1.3, wood2, x, .65, z, E, 8);
    tucE = toucan(E, .95); tucE.position.set(-1.3, 1.4, .8); tucE.rotation.y = 1.2; pyE = campana(E, .95); pyE.position.set(1.3, 1.4, .8); pyE.rotation.y = -1.2;
    canE = cannon(E, .75); canE.position.set(0, 0, -2.2); canE.rotation.y = .25;
    bowE = grp(0, 2.8, -2.2, E); { const rb = toon(0xd52b1e); for (const q of [-1, 1]) { const l = mesh(new T.TorusGeometry(.35, .12, 8, 16), rb, q * .35, .1, 0, bowE); l.scale.set(1, .6, 1); } sph(.16, rb, 0, 0, 0, bowE, 10); box(.12, 1.4, .12, rb, 0, -.7, 0, bowE); }
    sgE = null; if (0) plane(3.0, .7, word(600, 140, 'MONTEVIDEO · 4/12', '#2a5aa8', '#ffffff', 90), 0, 1.0, 1.82, E);
    flagOn(E, -3.0, 0, -1.2, FLB, 1.0, 3.4); flagOn(E, 3.0, 0, -1.2, FLP, 1.0, 3.4);
    anchor('tucE', tucE, 0, 2.5, 0); anchor('pyE', pyE, 0, 2.5, 0); anchor('canE', canE, 0, 1.4, 0); }

  // ================= F. PATRIMONIO (x=2500): cañón en vitrina con cadenas y candado / pila de papeles y almanaque 2010→2027 (x+8.6)
  const F = grp(2500, 0, 0, scene); let canF, lockF, plqF, papersF = [], calF, webF; {
    floor(F, '#efe6d4', '#d4c8ae'); box(3.4, .8, 2.2, toon(0x5a4a3a), 0, .4, 0, F); canF = cannon(F, .8); canF.position.set(0, .8, 0); canF.rotation.y = .5;
    const gl = lam(0xbfeaff, { transparent: true, opacity: .22, side: T.DoubleSide }); mesh(new T.BoxGeometry(3.4, 2.6, 2.2), gl, 0, 2.1, 0, F, false);
    const ch = toon(0x8a8f9a); for (const q of [-1, 1]) { const c = cyl(.05, .05, 4.2, ch, 0, 2.1, 1.12, F, 6); c.rotation.z = q * .55; }
    lockF = grp(0, 2.1, 1.2, F); box(.8, .65, .25, gold, 0, 0, 0, lockF); mesh(new T.TorusGeometry(.26, .07, 8, 16, Math.PI), grey2, 0, .32, 0, lockF); sph(.07, ink, 0, 0, .14, lockF, 8);
    plqF = plane(2.8, .9, word(560, 180, ['PATRIMONIO', 'PROTEGIDO · 1998'], '#b8762e', '#fff4d8', 66, '#fff4d8'), 0, .4, 1.12, F);
    const Q = grp(8.6, 0, 0, F); for (let i = 0; i < 14; i++) { const p = box(1.6, .22, 1.1, toon(i % 2 ? 0xfffaf0 : 0xeee4cc), 0, .11 + i * .23, 0, Q); p.rotation.y = (i * 37 % 7 - 3) * .04; papersF.push(p); }
    webF = plane(1.2, 1.2, ctex(256, 256, (x) => { x.strokeStyle = 'rgba(255,255,255,.95)'; x.lineWidth = 3; for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI / 2; x.beginPath(); x.moveTo(0, 0); x.lineTo(256 * Math.cos(a), 256 * Math.sin(a)); x.stroke(); } for (let r = 40; r < 256; r += 45) { x.beginPath(); x.arc(0, 0, r, 0, Math.PI / 2); x.stroke(); } }), -.8, 3.6, .56, Q, { transparent: true });
    calF = grp(1.7, 0, .2, Q); { box(2.0, 2.4, .2, white, 0, 1.6, 0, calF); box(2.0, .5, .22, toon(0xd52b1e), 0, 2.75, 0, calF); const L = ['2010', '2014', '2018', '2022', '2027']; calF.userData.pages = L.map((l, i) => { const pg = grp(0, 2.5, .12 + (L.length - i) * .006, calF); plane(1.85, 1.85, word(400, 400, l, '#fff8ea', '#1a1626', 150), 0, -.95, 0, pg, {}); return pg; }); }
    anchor('lockF', lockF, 0, 0, 0); anchor('papF', Q, 0, 3.6, 0); anchor('calF', calF, 0, 3.0, 0); }

  // ================= G. CIERRE (x=3000): sube y baja con el cañón que rueda entre tucán y pájaro campana
  const G2 = grp(3000, 0, 0, scene); let bmG, canG, tucG, pyG; {
    floor(G2, '#f4dcb0', '#e0bc80'); const piv = mesh(new T.ConeGeometry(.8, 1.4, 4), toon(0x5a4a3a), 0, .7, 0, G2); piv.rotation.y = Math.PI / 4;
    bmG = grp(0, 1.45, 0, G2); box(6.0, .25, 1.4, wood, 0, 0, 0, bmG);
    canG = cannon(bmG, .55); canG.position.set(0, .12, 0);
    tucG = toucan(bmG, .9); tucG.position.set(-2.5, .12, 0); tucG.rotation.y = .9; pyG = campana(bmG, .9); pyG.position.set(2.5, .12, 0); pyG.rotation.y = -.9;
    flagOn(G2, -3.6, 0, -2.6, FLB, 1.1, 3.8); flagOn(G2, 2.6, 0, -2.6, FLP, 1.1, 3.8);
    anchor('canG', canG, 0, 1.6, 0); }

  // ---------------- animación
  const cams = P.cams, gs = [A, B, C, D, E, F, G2];
  const camAt = (t) => { let i = 0; while (i < cams.length - 2 && t >= cams[i + 1][0]) i++; const a = cams[i], b = cams[i + 1], u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1) + .04 * Math.sin(t * .9), q(2) + .04 * Math.sin(t * 1.3), q(3)); cam.lookAt(q(4), q(5), q(6)); return [q(4), q(5)]; };
  const pop = (o, u, s = 1, f = 12, d = 5) => { o.visible = u > 0; o.scale.setScalar(Math.max(.01, s * damp(u, f, d))); };
  const shineAt = (c, v) => { c.userData.shine.material.opacity = v > 0 && v < .6 ? .9 * Math.sin(v / .6 * Math.PI) : 0; c.userData.shine.position.x = -1.6 + 3.2 * cl(v / .6); };
  return { outline: .0026, anchors: an, seek(t) {
    const [x0] = camAt(t), id = Math.min(6, Math.max(0, Math.round(x0 / 500))); gs.forEach((g, i) => { g.visible = i === id; }); scene.background = SK[id]; const sx = id * 500; sun.position.set(sx + 10, 24, 18); sun.target.position.set(sx, 0, 0); flags.forEach((f) => wave(f, t));
    sun.intensity = id === 3 ? 1.5 : 2.3; rings.forEach((r) => { r.visible = false; });
    if (A.visible) { const TB = [.35, .95, 1.7, P.camp - .35, P.igl - .2]; bellsA.forEach((b, i) => { const v = t - TB[i], fall = 1.5; const k = cl((v + fall) / fall); const u_ = b.userData; const land_ = v > 0; b.visible = v < .35; b.position.set(mix(u_.x0, .3, k * k), mix(8.5, 2.1, k * k), mix(u_.z0, .5, k * k)); b.rotation.z = .4 * Math.sin(t * 6 + i); b.scale.setScalar(1.05 * (land_ ? Math.max(.01, 1 - v / .35) : 1)); dingAnim(ringsA[i], v, 1.2); });
      { const v1 = t - P.igl + .1, v2 = t - .3; shineAt(canA, v1 > 0 && v1 < .6 ? v1 : v2 > 0 && v2 < .6 ? v2 : -1); } canA.position.y = .5 + .05 * land(t - .25) + .05 * land(t - 1.0); canA.rotation.y = .5 + .08 * Math.sin(t * .8);
      bAnim(tucA, t, { look: -.3, flap: t > P.guard && t < P.guard + .9 }); tucA.position.y = 2.35 + .12 * hop(t, 3);
      bAnim(pyA, t, { angry: 1, shake: t > P.par && t < P.par + 1.0, jump: t > P.par, up: t > P.camp }); pop(bubA, t - P.par, 1); bubA.lookAt(cam.position); }
    if (B.visible) { carsB.forEach((c, i) => { const a = P.n12 - .25 + i * .09; c.visible = t > a; c.position.y = t > a ? 1.2 * Math.max(0, 1 - (t - a) / .25) ** 2 + .12 * land(t - a - .25) : 0; }); shineAt(canB, t - P.cris);
      const lv = t - P.trop + .3, dx = 1.8 * ease(cl(lv / 3.0)); canB2.position.x = -1.8 + dx; canRoll(canB2, -dx); solsB.forEach((s, i) => { s.position.x = .2 + i * .75 + dx; s.userData.b.rotation.z = -.2; s.userData.b.position.y = .06 * hop(t + i, 8); s.userData.arms.forEach((a) => { a.rotation.z = -1.2; }); }); ropeB.position.x = .1 + dx; }
    if (C.visible) { shineAt(canC, t - P.mus); const lv = t - P.pid; letC.visible = lv > -.1; letC.position.set(mix(4.0, 1.8, eout(cl(lv / .5))), 2.5 + .1 * Math.sin(t * 3) + (lv < .5 ? 1.0 * (1 - eout(cl(lv / .5))) : 0), 1.4); letC.rotation.set(0, -.2, mix(.8, -.05, eout(cl(lv / .5))));
      const sv = t - P.no; stC.visible = sv > -.2; stC.position.set(1.8, 2.5 + (sv < 0 ? 1.5 * (-sv / .2) : 0), 1.55); stC.scale.setScalar(sv < .1 ? 1.4 : 1 + .1 * land(sv - .1)); }
    if (D.visible) { bAnim(tucD, t, { look: .0, flap: t > P.inv - .2 && t < P.inv + 1.0, tilt: 0 }); tucD.userData.h.rotation.x = t > P.lula && t < P.par3 ? .15 * Math.sin(t * 10) : 0; pop(bubD, t - P.inv + .3, 1); bubD.lookAt(cam.position);
      const rv = t - P.par3 + .4; phD.userData.hs.position.y = .68 + (rv > 0 && rv < 1.2 ? .12 * Math.abs(Math.sin(t * 30)) : 0); phD.rotation.y = rv > 0 && rv < 1.2 ? .08 * Math.sin(t * 40) : 0;
      bAnim(pyD, t, { angry: 1, up: t > P.emb - .2, jump: t > P.emb - .2, look: .2 }); pop(bubD2, t - P.emb + .3, 1); bubD2.lookAt(cam.position); }
    if (E.visible) { const cv = t - P.comp + .3; tucE.position.x = -1.3 + .45 * eout(cl(cv / .4)); pyE.position.x = 1.3 - .45 * eout(cl(cv / .4)); bAnim(tucE, t, { flap: cv > .4 && cv < 1.2, jump: cv > .4 }); bAnim(pyE, t, { flap: cv > .4 && cv < 1.2, jump: cv > .4 });
      tucE.userData.wings[1].rotation.z = cv > .2 ? -1.35 + .2 * Math.sin(t * 14) : tucE.userData.wings[1].rotation.z; pyE.userData.wings[0].rotation.z = cv > .2 ? 1.35 + .2 * Math.sin(t * 14) : pyE.userData.wings[0].rotation.z;
      const dv = t - P.dev; pop(bowE, dv + .2, 1); bowE.rotation.y = t * 1.5; bowE.position.y = 2.8 + .1 * Math.sin(t * 4); canE.position.x = dv > 0 ? .5 * Math.sin(Math.min(dv, 1.2) / 1.2 * Math.PI) : 0; canRoll(canE, canE.position.x); }
    if (F.visible) { const lv = t - P.patr; lockF.position.y = 2.1 + (lv > 0 ? .15 * land(lv) : 1.2 * (-lv / .05)); lockF.visible = lv > -.05; lockF.rotation.z = lv > 0 ? .3 * Math.exp(-lv * 3) * Math.sin(lv * 20) : 0; pop(plqF, t - P.n1998 + .2, 1);
      const pv = t - P.tram + .2; papersF.forEach((p, i) => { p.visible = pv > i * .12; }); const nv = t - P.n2010; calF.userData.pages.forEach((pg, i) => { const a = P.n2010 + .2 + i * .35; pg.rotation.x = i < 4 && t > a ? -Math.PI * .95 * eout(cl((t - a) / .25)) : 0; pg.visible = !(i < 4 && pg.rotation.x < -Math.PI / 2); }); webF.visible = t > P.nunca - .1; webF.scale.setScalar(t > P.nunca - .1 ? eout(cl((t - P.nunca + .1) / .4)) + .01 : .01); }
    if (G2.visible) { const a = .12 * Math.sin(t * 1.8); bmG.rotation.z = a; canG.position.x = -1.4 * Math.sin(t * 1.8 - .8); canRoll(canG, canG.position.x); bAnim(tucG, t, { flap: a < -.08, jump: t > P.si && t < P.si + .8 }); bAnim(pyG, t, { flap: a > .08, jump: t > P.volv && t < P.volv + .8 }); }
  } };
}
