// Cohete gigante de dos partes reutilizables + torre con brazos (reusable para cualquier tema de cohetes, capturas o comparaciones de altura).
//  TORRE (x=0): costa con torre de celosía, carro y dos brazos que abren/cierran; despegue con humo, captura del propulsor ('b') o de la nave ('s').
//  CIUDAD (x=500): edificio de 40 pisos que crece piso por piso al lado del cohete completo (las partes caen y se apilan).
//  REENTRADA (x=1000): la nave entra panza abajo con plasma, curva de la Tierra y estrellas.
//  MAR (x=1500): el propulsor cae al mar con salpicadura.
//  PISTA (x=2000): avión de juguete que se parte y la mitad de atrás salta a un contenedor.
// 1 unidad = 10 m. params (s): show: [[t0,t1,'launch'|'b'|'s', tEvento], ...] qué pasa en la torre; grow: [a,b]; stackB, stackS: caída de cada parte;
//   splash: t; plane: [llega, parte, adentro]; dusk: t; skip: [[a,b],...] sin 3D; cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ show: [], grow: [1, 3], stackB: 1, stackS: 2, splash: 5, plane: [1, 2, 3], dusk: 1e9, skip: [], cam: [[0, 9, 8, 18, 0, 6, 0]] }, p);
  cam.fov = 52; cam.near = 0.1; cam.far = 900; cam.updateProjectionMatrix();
  const cl = (u) => Math.min(1, Math.max(0, u)), ease = K.ease, pr = (t, a, b) => cl((t - a) / (b - a)), mix = (a, b, u) => a + (b - a) * u, eout = (u) => 1 - Math.pow(1 - cl(u), 3);
  const back = (u) => { u = cl(u) - 1; return u * u * (2.7 * u + 1.7) + 1; };
  const toon = (c, o) => K.toon(T, c, o), noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; };
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  function ctex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; if (rep) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...rep); } return t; }
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par);
  const cyl = (r0, r1, h, m, x, y, z, par, n = 14) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par);
  const grp = (x = 0, y = 0, z = 0, par = scene) => { const g = new T.Group(); g.position.set(x, y, z); par.add(g); return g; };
  const bar = (a, b, r, m, par) => { const A = new T.Vector3(...a), B = new T.Vector3(...b), d = B.clone().sub(A); const o = mesh(new T.CylinderGeometry(r, r, d.length(), 6), m, 0, 0, 0, par); o.position.copy(A).addScaledVector(d, 0.5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };

  // ---------------- cielos y luces
  const skyT = (stops) => ctex(4, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); stops.forEach(([o, c]) => g.addColorStop(o, c)); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  const DAY = skyT([[0, '#2f86d6'], [0.45, '#86c4f2'], [0.72, '#dff0f4'], [1, '#fff3d6']]), DUSK = skyT([[0, '#27306b'], [0.4, '#8a5a9c'], [0.66, '#ff8a5c'], [0.82, '#ffd08a'], [1, '#ffe2ad']]), SPACE = new T.Color(0x070a1c), GREY = skyT([[0, '#4d7fa6'], [0.5, '#a9cbd8'], [1, '#e9efe6']]);
  const hemi = new T.HemisphereLight(0xe6f3ff, 0xb9a98a, 1.35); scene.add(hemi);
  const sun = new T.DirectionalLight(0xfff0d2, 2.3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); { const s = sun.shadow.camera; s.left = s.bottom = -16; s.right = s.top = 16; s.far = 90; sun.shadow.bias = -0.0009; } scene.add(sun); scene.add(sun.target);
  const fireL = new T.PointLight(0xffa050, 0, 30, 1.3); scene.add(fireL);

  // ---------------- materiales
  const steelT = ctex(512, 1024, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, 0); [['#aeb7c2', 0], ['#e9eef2', .18], ['#b4bdc8', .36], ['#dfe5ea', .55], ['#a7b1bd', .75], ['#e3e8ec', .9], ['#aeb7c2', 1]].forEach(([c, o]) => g.addColorStop(o, c)); x.fillStyle = g; x.fillRect(0, 0, w, h); const r = rnd(9);
    for (let i = 0; i < 26; i++) { x.fillStyle = `rgba(${r() > .5 ? '255,255,255' : '90,105,125'},${0.05 + r() * .1})`; x.fillRect(0, i * h / 26, w, h / 26); x.fillStyle = 'rgba(60,72,90,.5)'; x.fillRect(0, i * h / 26, w, 2); } for (let i = 0; i < 60; i++) { x.fillStyle = `rgba(80,90,110,${r() * .13})`; x.fillRect(r() * w, r() * h, 3 + r() * 9, 40 + r() * 160); } });
  const steel = toon(0xffffff, { map: steelT }), steelP = toon(0xc9d1da), dark = toon(0x2a2e38), mid = toon(0x6d7786), white = toon(0xfbfaf4), red = toon(0xff4d2e), lime = toon(0xb6ee3c), conc = toon(0xcfc9ba);
  const tileT = ctex(256, 256, (x, w, h) => { x.fillStyle = '#20232c'; x.fillRect(0, 0, w, h); x.strokeStyle = '#3b404d'; x.lineWidth = 2; const a = 16; for (let j = -1; j < 12; j++) for (let i = -1; i < 12; i++) { const cx = i * a * 1.732 + (j % 2) * a * .866, cy = j * a * 1.5; x.beginPath(); for (let k = 0; k < 6; k++) x.lineTo(cx + a * Math.cos(k * 1.0472 + .5236), cy + a * Math.sin(k * 1.0472 + .5236)); x.closePath(); x.stroke(); } }, [3, 6]);
  const tile = toon(0xffffff, { map: tileT, side: T.DoubleSide });
  const add = (c, o = 1, ex = {}) => noOL(new T.MeshBasicMaterial({ color: c, transparent: true, opacity: o, blending: T.AdditiveBlending, depthWrite: false, side: T.DoubleSide, ...ex }));
  const glowT = ctex(128, 128, (x) => { const g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.35, 'rgba(255,255,255,.45)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); });
  const sprite = (c, s, o, par) => { const q = new T.Sprite(new T.SpriteMaterial({ map: glowT, color: c, transparent: true, opacity: o, blending: T.AdditiveBlending, depthWrite: false, fog: false })); q.scale.setScalar(s); par.add(q); return q; };

  // ---------------- llama: cuerpo opaco + capas aditivas
  function flame(par, R, L) {
    const g = grp(0, 0, 0, par), prof = (r, l, n = 14) => { const a = []; for (let i = 0; i <= n; i++) { const u = i / n; a.push(new T.Vector2(r * (0.55 + 0.75 * Math.sin(Math.min(1, u * 1.9) * 1.57) * (1 - u * 0.15)) * Math.pow(1 - u, 0.55) + 0.001, -u * l)); } return new T.LatheGeometry(a, 20); };
    const o = mesh(prof(R, L), noOL(new T.MeshBasicMaterial({ color: 0xff6a1a, side: T.FrontSide })), 0, 0, 0, g, false), m = mesh(prof(R * .72, L * .78), noOL(new T.MeshBasicMaterial({ color: 0xffc23a, side: T.FrontSide })), 0, -.01, .0, g, false), i = mesh(prof(R * .42, L * .5), noOL(new T.MeshBasicMaterial({ color: 0xfffbe6, side: T.DoubleSide })), 0, -.02, 0, g, false);
    o.renderOrder = 1; const h = sprite(0xff7a20, R * 7, .5, g); h.position.y = -L * .25; g.visible = false;
    return { g, set(t, k) { g.visible = k > 0.02; const f = 1 + .12 * Math.sin(t * 47) + .07 * Math.sin(t * 83); o.scale.set(k ** .4, k * f, k ** .4); m.scale.set(k ** .4, k * (2 - f), k ** .4); i.scale.set(k ** .4, k * f, k ** .4); h.scale.setScalar(R * 7 * (0.6 + .4 * k) * f); } };
  }
  // ---------------- propulsor (7,23) y nave (5,2). Base en y=0
  function booster(par) {
    const g = grp(0, 0, 0, par); cyl(.45, .45, 6.75, steel, 0, 3.55, 0, g, 40); cyl(.455, .47, .75, steelP, 0, .42, 0, g, 40); cyl(.456, .456, .06, dark, 0, 2.6, 0, g, 40);
    for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; bar([.43 * Math.cos(a), 6.9, .43 * Math.sin(a)], [.43 * Math.cos(a + .26), 7.2, .43 * Math.sin(a + .26)], .022, dark, g); } cyl(.45, .45, .06, steelP, 0, 7.2, 0, g, 40); cyl(.38, .38, .3, dark, 0, 7.02, 0, g, 24);
    for (const [n, r] of [[3, .1], [10, .25], [16, .39]]) for (let i = 0; i < n; i++) { const a = i / n * 6.283; cyl(.028, .05, .16, mid, r * Math.cos(a), 0, r * Math.sin(a), g, 8); }
    for (let i = 0; i < 4; i++) { const a = i * 1.571 + .78; const c = box(.09, 2.1, .2, steelP, .46 * Math.cos(a), 1.2, .46 * Math.sin(a), g); c.rotation.y = -a; }
    const fins = []; for (const a of [.5, 2.6, 4.71]) { const f = grp(.45 * Math.cos(a), 5.95, .45 * Math.sin(a), g); f.rotation.y = -a; const q = grp(.42, 0, 0, f); for (const z of [-.33, 0, .33]) box(.72, .16, .035, dark, 0, 0, z, q); for (let i = 0; i < 5; i++) box(.035, .16, .68, dark, -.34 + i * .17, 0, 0, q); fins.push(q); }
    for (const z of [-1, 1]) cyl(.055, .055, .26, red, 0, 6.5, z * .53, g, 10).rotation.x = 1.571;
    return { g, f: flame(g, .34, 3.2), fins };
  }
  function ship(par) {
    const g = grp(0, 0, 0, par); cyl(.45, .45, 3.75, steel, 0, 1.88, 0, g, 40); const pts = []; for (let i = 0; i <= 18; i++) { const u = i / 18; pts.push(new T.Vector2(.45 * Math.pow(Math.max(0, 1 - Math.pow(u, 1.9)), .62) + .001, u * 1.45)); } mesh(new T.LatheGeometry(pts, 40), steelP, 0, 3.75, 0, g);
    const sk = mesh(new T.CylinderGeometry(.457, .457, 3.75, 30, 1, true, 0, Math.PI), tile, 0, 1.88, 0, g); const sn = mesh(new T.LatheGeometry(pts.map(v => new T.Vector2(v.x * 1.015 + .004, v.y)), 30, 0, Math.PI), tile, 0, 3.75, 0, g); // losetas hacia +x
    const flap = (y, z, w, h, s) => { const sh = new T.Shape(); sh.moveTo(0, 0); sh.lineTo(w, h * .12); sh.lineTo(w, h * .72); sh.lineTo(0, h); sh.closePath(); const m = mesh(new T.ExtrudeGeometry(sh, { depth: .07, bevelEnabled: false }), tile, .02, y, z, g); m.rotation.y = s > 0 ? -Math.PI / 2 : Math.PI / 2; if (s < 0) m.position.x += .05; return m; };
    const F = [flap(.12, .42, .62, 1.25, 1), flap(.12, -.42, .62, 1.25, -1), flap(3.85, .36, .42, .8, 1), flap(3.85, -.36, .42, .8, -1)];
    for (let i = 0; i < 6; i++) { const a = i * 1.047, r = i % 2 ? .13 : .28; cyl(.04, .09, .18, mid, r * Math.cos(a), -.02, r * Math.sin(a), g, 10); } for (let i = 0; i < 3; i++) box(.02, .12, .12, dark, -.45, 3.2 + i * .22, 0, g);
    for (const z of [-1, 1]) cyl(.05, .05, .24, red, -.12, 3.6, z * .5, g, 10).rotation.x = 1.571;
    return { g, f: flame(g, .25, 2.5), F };
  }
  // ---------------- humo de bolitas
  function smoke(par, n, color, seed) { const r = rnd(seed), g = grp(0, 0, 0, par), L = [], mt = noOL(toon(color, { transparent: true, opacity: .95 })), ge = new T.SphereGeometry(1, 14, 10); for (let i = 0; i < n; i++) L.push([mesh(ge, mt, 0, 0, 0, g, false), r() * 6.283, .5 + r() * .9, r(), .5 + r() * .8]); g.visible = false;
    return { g, set(t, t0, dur, R, S, H = 1) { const k = (t - t0) / dur; g.visible = k > 0 && k < 1; mt.opacity = .93 * (1 - ease((k - .6) / .4)); for (const [m, a, d, dl, s] of L) { const q = cl((k * 1.35 - dl * .35)); const e = eout(q); m.position.set(Math.cos(a) * d * R * e, .15 + S * s * (.5 + e) + H * e * dl, Math.sin(a) * d * R * e); m.scale.setScalar(Math.max(.001, S * s * (0.25 + 1.1 * e))); } } }; }
  const person = (x, z, c, par, s = 1) => { const g = grp(x, 0, z, par); cyl(.035 * s, .05 * s, .11 * s, toon(c), 0, .055 * s, 0, g, 8); mesh(new T.SphereGeometry(.036 * s, 10, 8), toon(0xd9a07a), 0, .145 * s, 0, g); return g; };

  // ================ TORRE
  const A = grp(0, 0, 0); {
    const gr = mesh(new T.CircleGeometry(120, 40), toon(0xd9c48c), 0, 0, 0, A); gr.rotation.x = -Math.PI / 2; gr.castShadow = false;
    const sea = mesh(new T.PlaneGeometry(400, 160), toon(0x2fa3c9), 0, .02, -112, A, false); sea.rotation.x = -Math.PI / 2; const foam = mesh(new T.PlaneGeometry(400, 1.2), noOL(new T.MeshBasicMaterial({ color: 0xffffff })), 0, .03, -32, A, false); foam.rotation.x = -Math.PI / 2;
    const pad = box(9, .16, 8, conc, -.6, .08, 0, A); for (const x of [-4, 2.9]) box(.14, .02, 7.6, toon(0xffc93c), x, .17, 0, A);
    const r = rnd(4); for (let i = 0; i < 46; i++) { const a = r() * 6.28, d = 9 + r() * 30; const x = Math.cos(a) * d, z = Math.sin(a) * d; if (z < -29 || (Math.abs(x) < 7 && z > 0)) continue; const b = mesh(new T.IcosahedronGeometry(.18 + r() * .35, 1), toon([0x86b84a, 0x9cc45c, 0x6fa544][i % 3]), x, .12, z, A); b.scale.y = .7; }
    // tanques
    for (let i = 0; i < 5; i++) { const x = -9.5 + (i % 3) * 1.5, z = -6 - Math.floor(i / 3) * 1.8; cyl(.6, .6, 2.6, white, x, 1.3, z, A, 24); const d = mesh(new T.SphereGeometry(.6, 20, 10, 0, 6.29, 0, 1.571), white, x, 2.6, z, A); d.scale.y = .5; cyl(.61, .61, .16, i % 2 ? lime : red, x, 2.1, z, A, 24); }
    box(3.6, 3.2, 3, toon(0xdfe6ea), 10, 1.6, -13, A); box(3.6, .3, 3, red, 10, 3.3, -13, A); for (let i = 0; i < 3; i++) box(.7, 1.6, .05, mid, 9 + i, .8, -11.47, A);
    // mesa de despegue
    for (const [x, z] of [[-.8, -.8], [.8, -.8], [-.8, .8], [.8, .8]]) cyl(.12, .15, 1.15, mid, x, .72, z, A, 10); const ring = mesh(new T.TorusGeometry(.78, .17, 10, 30), mid, 0, 1.28, 0, A); ring.rotation.x = 1.571;
    person(3.6, 3.4, 0xff4d2e, A); person(3.9, 3.5, 0x2f86d6, A); person(4.3, 3.2, 0xffc93c, A);
  }
  // torre de celosía
  const TH = 14.2, tw = grp(-2.35, 0, 0, A), q = .62; { const m1 = toon(0x3d4554), m2 = toon(0x566072); for (const [x, z] of [[-q, -q], [q, -q], [q, q], [-q, q]]) box(.15, TH, .15, m1, x, TH / 2, z, tw); const n = 11, dh = TH / n; for (let i = 0; i < n; i++) { const y = i * dh, C = [[-q, -q], [q, -q], [q, q], [-q, q]]; for (let k = 0; k < 4; k++) { const a = C[k], b = C[(k + 1) % 4]; bar([a[0], y + dh, a[1]], [b[0], y + dh, b[1]], .05, m2, tw); if (i % 2 === k % 2) bar([a[0], y, a[1]], [b[0], y + dh, b[1]], .04, m2, tw); else bar([b[0], y, b[1]], [a[0], y + dh, a[1]], .04, m2, tw); } }
    box(1.5, .25, 1.5, m1, 0, TH + .1, 0, tw); cyl(.04, .06, 1.6, red, 0, TH + 1, 0, tw, 8); const bl = mesh(new T.SphereGeometry(.1, 10, 8), noOL(new T.MeshBasicMaterial({ color: 0xff4030 })), 0, TH + 1.85, 0, tw, false); tw.userData.bl = bl; }
  // carro + brazos
  const car = grp(0, 9.4, 0, tw); box(1.62, .9, 1.62, red, 0, 0, 0, car); box(1.7, .16, 1.7, dark, 0, .5, 0, car); box(1.7, .16, 1.7, dark, 0, -.5, 0, car); const arms = [];
  for (const s of [-1, 1]) { const a = grp(.8, 0, s * .68, car); const y1 = .3, y0 = -.3, L = 3.9; const m = toon(0xff5a33), m2 = toon(0xffb03a); box(L, .14, .16, m, L / 2, y1, 0, a); box(L, .12, .14, m, L / 2, y0, 0, a); for (let i = 0; i < 8; i++) { const x = i * L / 8; bar([x, i % 2 ? y0 : y1, 0], [x + L / 8, i % 2 ? y1 : y0, 0], .045, m2, a); } box(L * .7, .07, .1, dark, L * .6, y1 + .1, -s * .1, a); box(.14, .78, .2, m, L, 0, 0, a); cyl(.17, .17, .95, dark, 0, 0, 0, a, 14); arms.push([a, s]); }
  const setArms = (k) => arms.forEach(([a, s]) => { a.rotation.y = -s * mix(.0, .62, k); });
  const bA = booster(A), sA = ship(A), smL = smoke(A, 46, 0xfaf6ea, 5), smC = smoke(A, 26, 0xf6ead2, 8);

  // ================ CIUDAD
  const B = grp(500, 0, 0); const fl = [], NF = 40; {
    const gr = mesh(new T.CircleGeometry(90, 40), toon(0xa9cf74), 0, 0, 0, B); gr.rotation.x = -Math.PI / 2; gr.castShadow = false; box(60, .04, 3, toon(0x5c6470), 0, .02, 4.6, B); for (let i = -9; i < 10; i++) box(.8, .02, .1, white, i * 1.7, .05, 4.6, B); box(11, .1, 5, conc, .2, .05, 0, B);
    const wt = ctex(256, 64, (x, w, h) => { x.fillStyle = '#ffe9c9'; x.fillRect(0, 0, w, h); for (let i = 0; i < 6; i++) { x.fillStyle = i % 3 === 1 ? '#ffd35a' : '#3f7fb5'; x.fillRect(12 + i * 41, 14, 27, 38); x.fillStyle = 'rgba(255,255,255,.35)'; x.fillRect(12 + i * 41, 14, 9, 38); } x.fillStyle = '#e2603c'; x.fillRect(0, 0, w, 7); }); const wm = toon(0xffffff, { map: wt }); const g3 = new T.BoxGeometry(2.7, .3, 2.2);
    for (let i = 0; i < NF; i++) fl.push(mesh(g3, wm, 2.35, .25 + i * .3, 0, B));
    const r = rnd(12); for (let i = 0; i < 16; i++) { const t = K.tree(T, -13 + i * 1.75 + r() * .4, -5 - r() * 5, .5 + r() * .3, i + 2); B.add(t); } for (let i = 0; i < 12; i++) { const h = 1.6 + r() * 4.2; const b = box(1.7, h, 1.7, toon([0xf3c9a5, 0xb9d3e6, 0xf6e3b2, 0xd7bfe0][i % 4]), -16 + i * 2.9, h / 2, -15 - r() * 5, B); }
    for (let i = 0; i < 9; i++) person(-1.6 + i * .55 + r() * .2, 2.9 + r() * .5, [0xff4d2e, 0x2f86d6, 0xffc93c, 0x7a5bd0][i % 4], B, 1);
  }
  const roof = grp(2.35, 0, 0, B); box(2.9, .16, 2.4, red, 0, .08, 0, roof); box(.7, .4, .7, conc, -.5, .35, 0, roof);
  const taxi = grp(0, 0, 4.9, B); box(.46, .12, .2, toon(0xffc93c), 0, .11, 0, taxi); box(.25, .1, .18, toon(0xffc93c), -.02, .21, 0, taxi); for (const x of [-.14, .14]) for (const z of [-.1, .1]) cyl(.05, .05, .04, dark, x, .05, z, taxi, 10).rotation.x = 1.571;
  const st = grp(-1.45, .1, 0, B), bB = booster(st), sB = ship(st); const topB = grp(500 - 1.45, 12.55, 0), botB = grp(500 - 1.45, .1, 0);

  // ================ REENTRADA
  const C = grp(1000, 0, 0); const sC = ship(C); const pvt = grp(0, 0, 0, C); pvt.add(sC.g); sC.g.position.y = -2.5; const fx = []; {
    const et = ctex(1024, 512, (x, w, h) => { x.fillStyle = '#1f6fc2'; x.fillRect(0, 0, w, h); const r = rnd(21); for (let i = 0; i < 26; i++) { x.fillStyle = ['#4f9c58', '#79ad5e', '#c9b26f'][i % 3]; const cx = r() * w, cy = r() * h; x.beginPath(); for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283, q = 26 + r() * 40; x.lineTo(cx + q * 1.5 * Math.cos(a), cy + q * Math.sin(a)); } x.fill(); } for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(255,255,255,${.25 + r() * .5})`; x.beginPath(); x.ellipse(r() * w, r() * h, 8 + r() * 40, 2 + r() * 7, r() * .6 - .3, 0, 7); x.fill(); } }, [13, 5]);
    const e = mesh(new T.SphereGeometry(200, 80, 50), noOL(toon(0xffffff, { map: et })), 0, -213, -40, C, false); C.userData.e = e; for (const [R, o, c] of [[202, .22, 0x6fc4ff], [205, .13, 0x6fc4ff], [209, .07, 0x4f8fff]]) mesh(new T.SphereGeometry(R, 70, 40), add(c, o, { side: T.BackSide }), 0, -213, -40, C, false);
    const r = rnd(3), S = []; for (let i = 0; i < 700; i++) { const a = r() * 6.283, u = r(); S.push(1000 + 420 * Math.cos(a) * Math.sqrt(1 - u * u), 420 * u, 420 * Math.sin(a) * Math.sqrt(1 - u * u)); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(S, 3)); const m = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: 2.4, sizeAttenuation: false, fog: false })); m.frustumCulled = false; scene.add(m); C.userData.st = m;
    for (let i = 0; i < 170; i++) fx.push([sprite([0xff5a1e, 0xff8a30, 0xffd070, 0xff3a6a][i % 4], 1, .5, C), r(), r(), r() - .5, .6 + r() * .8]);
  }
  // ================ MAR
  const D = grp(1500, 0, 0); const seaG = new T.PlaneGeometry(110, 110, 64, 64); seaG.rotateX(-Math.PI / 2); const sea = mesh(seaG, toon(0xffffff, { vertexColors: true }), 0, 0, 0, D, false); const s0 = seaG.attributes.position.array.slice(); seaG.setAttribute('color', new T.Float32BufferAttribute(new Float32Array(s0.length), 3)); const c0 = new T.Color(0x1c6f9c), c1 = new T.Color(0x46b4d0), cT = new T.Color(); const bD = booster(D); const drops = []; { const r = rnd(17), g = new T.IcosahedronGeometry(1, 1), m = noOL(toon(0xf4fbff)), m2 = noOL(toon(0x9fdcee)); for (let i = 0; i < 90; i++) drops.push([mesh(g, i % 3 ? m : m2, 0, -9, 0, D, false), r() * 6.283, r(), r(), .12 + r() * .3]); }
  const rings = [0, 1, 2].map(() => { const o = mesh(new T.RingGeometry(.86, 1, 48), noOL(new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, side: T.DoubleSide, depthWrite: false })), 0, .35, 0, D, false); o.rotation.x = -1.571; return o; });
  // ================ PISTA
  const E = grp(2000, 0, 0); const front = grp(0, 0, 0, E), rear = grp(0, 0, 0, E); let lid, bin; {
    const gr = mesh(new T.CircleGeometry(90, 40), toon(0x93c766), 0, 0, 0, E); gr.rotation.x = -Math.PI / 2; gr.castShadow = false; box(80, .05, 5.4, toon(0x596270), 0, .025, 0, E); for (let i = -9; i < 10; i++) box(1.7, .02, .2, white, i * 3.1, .06, 0, E); for (const z of [-2.5, 2.5]) box(80, .02, .12, white, 0, .06, z, E);
    const r = rnd(31); for (let i = 0; i < 15; i++) E.add(K.tree(T, -18 + i * 2.6, -8 - r() * 4, 1 + r() * .4, i + 40)); const ct = grp(7.4, 0, -6.5, E); cyl(.55, .75, 4.6, white, 0, 2.3, 0, ct); cyl(1.25, .9, 1, toon(0x3f7fb5), 0, 5, 0, ct); cyl(1.35, 1.35, .25, red, 0, 5.6, 0, ct);
    const wh = white, bl = toon(0x2f86d6), yl = toon(0xffb52e); const len = (g, x0, x1, R0, R1) => { const o = mesh(new T.CylinderGeometry(R1, R0, x1 - x0, 30), wh, (x0 + x1) / 2, 0, 0, g); o.rotation.z = -1.571; return o; };
    // mitad delantera (x>0) y trasera (x<0). fuselaje R=.62 centrado en y=1.25
    const f = grp(0, 1.25, 0, front), k = grp(0, 1.25, 0, rear); len(f, 0, 2.1, .62, .62); const n = mesh(new T.SphereGeometry(.62, 30, 20), wh, 2.1, 0, 0, f); n.scale.x = 1.5; len(k, -1.5, 0, .62, .62); const tl = len(k, -3.2, -1.5, .16, .62); tl.position.y = .12; tl.rotation.z = -1.571 - .12;
    for (const g of [f, k]) { const c = mesh(new T.CircleGeometry(.6, 30), noOL(toon(0xffc93c)), g === f ? -.005 : .005, 0, 0, g, false); c.rotation.y = g === f ? -1.571 : 1.571; const c2 = mesh(new T.CircleGeometry(.42, 24), noOL(toon(0x8a4a24)), g === f ? -.012 : .012, 0, 0, g, false); c2.rotation.y = c.rotation.y; }
    for (const s of [-1, 1]) { for (let i = 0; i < 5; i++) { cyl(.1, .1, .03, dark, .35 + i * .4, .16, s * .605, f, 14).rotation.x = 1.571; if (i < 4) cyl(.1, .1, .03, dark, -.3 - i * .4, .16, s * .605, k, 14).rotation.x = 1.571; } const ws = box(.46, .2, .5, dark, 2.6, .28, s * .25, f); ws.rotation.y = -s * .45; const sh = new T.Shape(); sh.moveTo(1.2, 0); sh.lineTo(.05, 0); sh.lineTo(-.15, 2.5); sh.lineTo(.3, 2.5); sh.closePath(); const w = mesh(new T.ExtrudeGeometry(sh, { depth: .11, bevelEnabled: false }), bl, 0, -.15, s * .42, f); w.rotation.x = s * 1.571; const en = cyl(.23, .2, .75, yl, .75, -.42, s * 1.35, f, 20); en.rotation.z = -1.571; const tp = box(.65, .07, 1.2, bl, -2.95, .28, s * .6, k); tp.rotation.y = s * .3; box(2.05, .09, .02, red, 1.05, -.12, s * .618, f); box(1.5, .09, .02, red, -.75, -.12, s * .618, k); cyl(.16, .16, .12, dark, .35, -1.06, s * .5, f, 16).rotation.x = 1.571; box(.06, .5, .06, mid, .35, -.75, s * .5, f); }
    cyl(.15, .15, .12, dark, 2.0, -1.06, 0, f, 16).rotation.x = 1.571; box(.06, .5, .06, mid, 2, -.75, 0, f); const v = new T.Shape(); v.moveTo(0, 0); v.lineTo(1.1, 0); v.lineTo(.25, 1.35); v.lineTo(-.2, 1.35); v.closePath(); mesh(new T.ExtrudeGeometry(v, { depth: .1, bevelEnabled: false }), red, -3.2, .3, -.05, k);
    bin = grp(-4.6, 0, 1.2, E); const gm = toon(0x3fa75a); for (const z of [-1, 1]) box(3.2, 1.7, .12, gm, 0, .95, z, bin); for (const x of [-1.6, 1.6]) box(.12, 1.7, 2.1, gm, x, .95, 0, bin); box(3.2, .12, 2, gm, 0, .15, 0, bin); box(3.5, .14, .2, lime, 0, 1.82, 1.02, bin); box(3.5, .14, .2, lime, 0, 1.82, -1.02, bin); for (const x of [-1.6, 1.6]) box(.2, .14, 2.2, lime, x, 1.82, 0, bin); for (let i = 0; i < 5; i++) box(.1, 1.5, .08, toon(0x35904d), -1.2 + i * .6, .95, 1.09, bin); for (const x of [-1.2, 1.2]) for (const z of [-.8, .8]) cyl(.13, .13, .12, dark, x, .1, z, bin, 12).rotation.x = 1.571;
  }
  const smE = smoke(E, 16, 0xf2e6cf, 12);
  // ---------------- anclas
  const an = { bTop: grp(0, 7.2, 0, bA.g), bBase: grp(0, 0, 0, bA.g), sTop: grp(0, 5, 0, sA.g), sBase: grp(0, 0, 0, sA.g), armTip: grp(3.6, 0, 0, arms[1][0]), topB, botB, panza: grp(.5, 2.6, 0, sC.g), edif: grp(502.35, 12.2, 1.1), juntaB: grp(500 - 1.45 + .45, 7.35, 0), corte: grp(2000, 1.25, 0), bin: grp(0, 2, 1, bin), bMar: grp(0, 4, 0, bD.g) };
  const V = new T.Vector3(), V2 = new T.Vector3();
  function camera(t) { const Kp = P.cam; let i = 0; while (i < Kp.length - 2 && t >= Kp[i + 1][0]) i++; const a = Kp[i], b = Kp[i + 1] || a; if (b[7] === 'cut' && t < b[0]) { const pa = Kp[Math.max(0, i - 1)]; void pa; V.set(a[1], a[2], a[3]); V2.set(a[4], a[5], a[6]); } else { const u0 = b[0] > a[0] ? cl((t - a[0]) / (b[0] - a[0])) : 1, u = mix(u0, ease(u0), .75); V.set(mix(a[1], b[1], u), mix(a[2], b[2], u), mix(a[3], b[3], u)); V2.set(mix(a[4], b[4], u), mix(a[5], b[5], u), mix(a[6], b[6], u)); } cam.position.copy(V); cam.lookAt(V2); }
  function blend(t) { // temblor en despegue/captura
    let s = 0; for (const [a, b, kind, te] of P.show) { if (t < a || t >= b) continue; if (kind === 'launch') s = .05 * pr(t, te - .4, te + .2) * (1 - pr(t, te + 2, te + 3)); else { const e = t - te; s = e > 0 ? .07 * Math.exp(-e * 5) : .015; } } cam.position.x += s * Math.sin(t * 71); cam.position.y += s * Math.sin(t * 57 + 1); }
  const REST = { b: 3.0, s: 5.55 }; const YARM = 9.5;
  return { anchors: an, outline: 0.0032, seek(t) {
    for (const [a, b] of P.skip) if (t > a && t < b) { A.visible = B.visible = C.visible = D.visible = E.visible = C.userData.st.visible = false; return; }
    camera(t); const X = cam.position.x, z = X > 1750 ? 'E' : X > 1250 ? 'D' : X > 750 ? 'C' : X > 250 ? 'B' : 'A'; A.visible = z === 'A'; B.visible = z === 'B'; C.visible = C.userData.st.visible = z === 'C'; D.visible = z === 'D'; E.visible = z === 'E';
    const du = t >= P.dusk; scene.background = z === 'C' ? SPACE : z === 'D' ? GREY : (z === 'A' && du) ? DUSK : DAY; scene.fog = z === 'C' ? null : (scene.userData.f = scene.userData.f || new T.Fog(0xffffff, 60, 260)); if (scene.fog) scene.fog.color.setHex(du && z === 'A' ? 0xffc08a : z === 'D' ? 0xcfe0e0 : 0xe6f2f2);
    const ox = { A: 0, B: 500, C: 1000, D: 1500, E: 2000 }[z]; sun.target.position.set(ox, 5, 0); sun.position.set(ox + (z === 'C' ? 10 : 13), z === 'C' ? 24 : du && z === 'A' ? 13 : 24, 17); sun.color.setHex(du && z === 'A' ? 0xffb37a : 0xfff0d2); hemi.intensity = z === 'C' ? .75 : du && z === 'A' ? 1.0 : 1.35; fireL.intensity = 0;
    if (z === 'A') {
      tw.userData.bl.visible = Math.sin(t * 6) > 0; bA.g.visible = sA.g.visible = smL.g.visible = smC.g.visible = false; bA.f.g.visible = sA.f.g.visible = false;
      for (const [a, b, kind, te] of P.show) { if (t < a || t >= b) continue; sA.g.rotation.set(0, 0, 0); bA.g.rotation.set(0, 0, 0);
        if (kind === 'launch') { const u = Math.max(0, t - te), y = 1.35 + 1.75 * u * u + .25 * u; bA.g.visible = sA.g.visible = true; bA.g.position.set(0, y, 0); sA.g.position.set(0, y + 7.25, 0); setArms(1); car.position.y = 11.6; bA.f.set(t, 1.25 * pr(t, te - .35, te + .05)); smL.g.position.z = -1.2; smL.set(t, te - .35, 5.5, 8.5, .8, .5); fireL.position.set(1.5, y - 1.5, 2); fireL.intensity = 26 * pr(t, te - .35, te); }
        else if (kind === 'wait') { setArms(.8 + .2 * Math.sin(t * 2.2)); car.position.y = YARM; const u = t - a; bA.g.visible = true; bA.g.position.set(2.0 + .25 * Math.sin(t * .9), 7.6 - 2.6 * eout(u / 3.4) + .12 * Math.sin(t * 2.1), 0); bA.g.rotation.z = -.1 + .03 * Math.sin(t * 1.3); bA.f.set(t, .95); bA.fins.forEach((f, i) => { f.rotation.x = .25 * Math.sin(t * 4 + i); }); fireL.position.set(3.4, 4, 2); fireL.intensity = 12; }
        else { const R = kind === 'b' ? bA : sA, u = Math.max(0, te - t), e = Math.max(0, t - te); R.g.visible = true; const set = -.12 * ease(pr(t, te, te + .25)) + .05 * Math.exp(-e * 5) * Math.sin(e * 22) * (e > 0); R.g.position.set(1.7 * ease(pr(u, .5, 2.2)), REST[kind] + .28 * u + .62 * Math.pow(u, 2) + set, 0); R.g.rotation.z = -.16 * ease(pr(u, .4, 1.8)) + .012 * Math.sin(e * 9) * Math.exp(-e * 2) * (e > 0); if (kind === 's') R.g.rotation.y = Math.PI; setArms(1 - ease(pr(t, te - .75, te))); car.position.y = YARM + set; const fk = (1 - pr(t, te + .1, te + .4)) * (.85 + .1 * Math.sin(t * 9)); R.f.set(t, fk); smC.set(t, te - 1.4, 4.2, 3.6, .62, .4); fireL.position.set(R.g.position.x + 1.2, R.g.position.y - 1, 1.8); fireL.intensity = 16 * fk; if (R.fins) R.fins.forEach((f, i) => { f.rotation.x = .25 * Math.sin(t * 5 + i) * (u > 0); }); } }
    }
    if (z === 'B') { const n = NF * ease(pr(t, P.grow[0], P.grow[1])); fl.forEach((f, i) => { const k = cl((n - i) / 1.5); f.visible = k > 0; f.scale.set(.6 + .4 * back(k), Math.max(.02, k), .6 + .4 * back(k)); }); roof.position.y = .1 + Math.max(0, Math.min(NF, n)) * .3; roof.visible = n > .2;
      const kb = pr(t, P.stackB - .45, P.stackB), ks = pr(t, P.stackS - .45, P.stackS), sq = (e) => e > 0 ? 1 - .06 * Math.exp(-e * 7) * Math.cos(e * 26) : 1; bB.g.visible = kb > 0; sB.g.visible = ks > 0; bB.g.position.y = 14 * (1 - kb * kb); bB.g.scale.y = sq(t - P.stackB); sB.g.position.y = 7.25 + 11 * (1 - ks * ks); sB.g.scale.y = sq(t - P.stackS); st.rotation.y = -.5 + t * .12; taxi.position.x = -9 + ((t * 3.2) % 20); }
    if (z === 'C') { C.userData.e.rotation.set(.9 + t * .012, 0, Math.PI / 2); pvt.rotation.set(0, -.25, 0); const j = .03 * Math.sin(t * 61); pvt.position.set(j, .02 * Math.sin(t * 47), 0); sC.g.parent.rotation.set(0, 0, -1.15 + .04 * Math.sin(t * 2)); sC.F.forEach((f, i) => { f.rotation.z = .12 * Math.sin(t * 7 + i); });
      // panza (+x local de la nave) apunta hacia abajo-derecha; el plasma nace ahí y se va hacia atrás-arriba
      const a = pvt.rotation.z, ux = [-Math.sin(a), Math.cos(a)], bx = [Math.cos(a), Math.sin(a)]; fx.forEach(([s, r1, r2, r3, sp], i) => { const q = (r1 + t * 1.7 * sp) % 1, al = -2.6 + r2 * 5.3; const side = r3 * 2.0, off = .62 - q * q * 5.2; s.position.set(ux[0] * al + bx[0] * off * (1 - Math.abs(r3) * .6) - ux[0] * 0, ux[1] * al + bx[1] * off * (1 - Math.abs(r3) * .6), side * (.55 + q * .8)); s.scale.setScalar((.75 + 1.6 * q) * (.8 + r3 * .4)); s.material.opacity = .62 * Math.pow(1 - q, 1.4); }); fireL.position.set(1000 + bx[0] * 2, bx[1] * 2, 2); fireL.intensity = 60 + 15 * Math.sin(t * 40); }
    if (z === 'D') { const w = seaG.attributes.position.array; for (let i = 0; i < w.length; i += 3) { const x = s0[i], q = s0[i + 2]; w[i + 1] = .16 * Math.sin(x * .9 + t * 1.8) + .16 * Math.sin(q * 1.1 - t * 1.5) + .1 * Math.sin((x + q) * 1.7 + t * 2.4); } const cc = seaG.attributes.color.array; for (let i = 0; i < w.length; i += 3) { cT.copy(c0).lerp(c1, cl(.5 + w[i + 1] * 1.4)); cc[i] = cT.r; cc[i + 1] = cT.g; cc[i + 2] = cT.b; } seaG.attributes.color.needsUpdate = true; seaG.attributes.position.needsUpdate = true; seaG.computeVertexNormals();
      const ts = P.splash, u = Math.max(0, ts - t), e = Math.max(0, t - ts); bD.g.position.set(0, (u > 0 ? .45 * u + .5 * u * u : -2.4 * eout(e / 1.3) - .5 * e), 0); bD.g.rotation.z = -.06 * Math.sin(u * 4) - .5 * ease(e / 1.6); const sp = u > 1.15 ? 1 : (u > 0 && Math.sin(t * 34) > .1 ? .45 : 0); bD.f.set(t, sp); drops.forEach(([m, a, r1, r2, s]) => { const v = 5 + r1 * 8, h = v * e * (1 - .0 * r2) - 7.5 * e * e; m.visible = e > 0 && h > -.5; const R = .5 + (1 + 3.4 * r2) * e * 1.2; m.position.set(Math.cos(a) * R, h, Math.sin(a) * R); m.scale.setScalar(s * (1 - .25 * e) * 1.5); }); rings.forEach((r, i) => { const k = e - i * .22; r.visible = k > 0; r.scale.setScalar(.6 + 5 * k); r.material.opacity = Math.max(0, .85 - k * .55); }); }
    if (z === 'E') { const [t0, t1, t2] = P.plane; const u = eout(pr(t, t0, t0 + 1.1)); const x = mix(13, 0, u) * 1, y = 2.2 * Math.pow(1 - pr(t, t0, t0 + .6), 2); const sp = ease(pr(t, t1, t1 + .35)); front.position.set(x + .45 * sp, y, 0); front.rotation.z = .07 * (1 - pr(t, t0 + .3, t0 + .8)) + .05 * Math.sin((t - t1) * 14) * Math.exp(-Math.max(0, t - t1) * 4) * (t > t1); const j = pr(t, t1 + .3, t2); const jy = 3.2 * Math.sin(Math.PI * Math.min(1, j)) ; const e = Math.max(0, t - t2); rear.position.set(x - .3 * sp - 3.75 * ease(j), y + jy + .75 * j - .15 * Math.exp(-e * 5) * Math.sin(e * 20) * (e > 0), 1.2 * ease(j)); rear.rotation.z = front.rotation.z * (1 - sp) - 1.05 * ease(j); bin.scale.y = 1 - (e > 0 ? .12 * Math.exp(-e * 6) * Math.cos(e * 24) : 0); smE.g.position.set(-4.6, 1.2, 1.2); smE.set(t, t2 - .05, 1.5, 2.2, .35, 1); }
    blend(t);
  } };
}
