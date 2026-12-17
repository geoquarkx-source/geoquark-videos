// Carguero costero chico (tipo Danstar, 72 m) en cuatro decorados (reusable para cualquier tema de barcos, fronteras o puertos):
//  MAR (x=0): mar low-poly con olas, montañas nevadas, sol bajo; 'dusk' lo pasa a atardecer y aparecen islas adelante.
//  CANCHA (x=500): cancha de fútbol flotante de 105×68 m a escala; el barco cae encima y después caen los contenedores.
//  BARRERA (x=1000): control en el mar: dos torres con bandera (Chile / Argentina), barrera que baja o sube y semáforo.
//  DIQUE (x=1500): barco fuera del agua sobre bloques, grúa pórtico, soldadura con chispas y nieve.
// 1 unidad = 10 m.  params (segundos): land: cae en la cancha; cargo: [a,b] contenedores; arm: [[t, 0..1], ...] barrera (0 baja, 1 alta);
//   dusk: t; skip: [[a,b], ...] tramos sin 3D (rápidos); cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ land: 1, cargo: [2, 4], arm: [[0, 0]], dusk: 1e9, skip: [], cam: [[0, 9, 3, 9, 0, 0.6, 0]] }, p);
  cam.fov = 52; cam.far = 900; cam.updateProjectionMatrix();
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u));
  const toon = (c, o) => K.toon(T, c, o);
  const noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; };
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  function ctex(w, h, draw) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; }
  const mesh = (g, m, x = 0, y = 0, z = 0, par = null, sh = true) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); if (sh) o.castShadow = o.receiveShadow = true; if (par) par.add(o); return o; };
  const box = (a, b, c, m, x, y, z, par) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z, par);
  const cyl = (r0, r1, h, m, x, y, z, par, n = 12) => mesh(new T.CylinderGeometry(r0, r1, h, n), m, x, y, z, par);

  // ---------------- cielo y luces
  const skyT = (stops) => ctex(4, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); stops.forEach(([o, c]) => g.addColorStop(o, c)); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  const SKY = skyT([[0, '#1d5873'], [0.35, '#5fa3b5'], [0.55, '#cfe3df'], [0.62, '#ffe3b8'], [1, '#ffd9a0']]);
  const DUSK = skyT([[0, '#132a44'], [0.35, '#3f5f7d'], [0.52, '#f08a4b'], [0.62, '#ffc766'], [1, '#ffd98c']]);
  const COLD = skyT([[0, '#6f93a6'], [0.5, '#c3d5dc'], [1, '#eef4f4']]);
  scene.background = SKY; scene.fog = new T.Fog(0xd5e2dc, 60, 260);
  const hemi = new T.HemisphereLight(0xdcefff, 0x5b6b72, 1.25); scene.add(hemi);
  const sun = new T.DirectionalLight(0xffe2b8, 2.6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  { const s = sun.shadow.camera; s.left = s.bottom = -14; s.right = s.top = 14; s.far = 80; sun.shadow.bias = -0.0008; } scene.add(sun); scene.add(sun.target);

  // ---------------- banderas (tela que ondea)
  const texCL = ctex(384, 256, (x, w, h) => { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); x.fillStyle = '#d52b1e'; x.fillRect(0, h / 2, w, h / 2); x.fillStyle = '#0039a6'; x.fillRect(0, 0, h / 2, h / 2);
    x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const r = i % 2 ? 15 : 38, a = -Math.PI / 2 + i * Math.PI / 5; x.lineTo(h / 4 + r * Math.cos(a), h / 4 + r * Math.sin(a)); } x.fill(); });
  const texAR = ctex(384, 256, (x, w, h) => { x.fillStyle = '#74acdf'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; x.fillRect(0, h / 3, w, h / 3); x.strokeStyle = '#f6b40e'; x.lineWidth = 4;
    for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; x.beginPath(); x.moveTo(w / 2, h / 2); x.lineTo(w / 2 + 36 * Math.cos(a), h / 2 + 36 * Math.sin(a)); x.stroke(); } x.fillStyle = '#f6b40e'; x.beginPath(); x.arc(w / 2, h / 2, 18, 0, 7); x.fill(); });
  const flags = [];
  function flag(tex, w, h, par, x, y, z, ry = 0) { const g = new T.PlaneGeometry(w, h, 16, 4); g.translate(w / 2, 0, 0); const m = new T.Mesh(g, noOL(new T.MeshLambertMaterial({ map: tex, side: T.DoubleSide, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 0.35 })));
    m.position.set(x, y, z); m.rotation.y = ry; par.add(m); flags.push({ m, base: g.attributes.position.array.slice(), w }); return m; }

  // ---------------- barco
  const hullTex = ctex(1024, 128, (x, w, h) => { x.fillStyle = '#1f4e6b'; x.fillRect(0, 0, w, h); const r = rnd(5);
    for (let i = 0; i < 70; i++) { const px = r() * w, l = 20 + r() * 80; const g = x.createLinearGradient(0, 0, 0, l); g.addColorStop(0, 'rgba(176,92,42,0.65)'); g.addColorStop(1, 'rgba(176,92,42,0)'); x.fillStyle = g; x.fillRect(px, 0, 2 + r() * 7, l); }
    x.strokeStyle = 'rgba(0,0,0,0.16)'; x.lineWidth = 2; for (let i = 0; i < 16; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, h); x.stroke(); } x.beginPath(); x.moveTo(0, 62); x.lineTo(w, 62); x.stroke(); });
  hullTex.wrapS = hullTex.wrapT = T.RepeatWrapping;
  const nameTex = ctex(512, 96, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#fff'; x.font = '900 74px Inter Display Black, Arial Black, sans-serif'; x.textAlign = 'center'; x.fillText('DANSTAR', w / 2, 74); });
  const CC = [0xff7a1a, 0xf4f1e8, 0x2f9fb3, 0xd8402f, 0xf2c230, 0x4b8f5a];
  const L = 7.2, B = 1.3;
  function outline(l, b, sharp) { const s = new T.Shape(); const n = 14; s.moveTo(-l / 2, -b / 2 * 0.86); s.lineTo(-l / 2 + 0.25, -b / 2); const x0 = l / 2 - sharp;
    s.lineTo(x0, -b / 2); for (let i = 1; i <= n; i++) { const u = i / n; s.lineTo(x0 + sharp * u, -b / 2 * Math.pow(1 - u, 0.62)); } for (let i = n - 1; i >= 0; i--) { const u = i / n; s.lineTo(x0 + sharp * u, b / 2 * Math.pow(1 - u, 0.62)); }
    s.lineTo(-l / 2 + 0.25, b / 2); s.lineTo(-l / 2, b / 2 * 0.86); s.closePath(); return s; }
  function slab(shape, h, y0, mat, taper, rake, par) { const g = new T.ExtrudeGeometry(shape, { depth: h, bevelEnabled: false, steps: 3 }); g.rotateX(-Math.PI / 2); const a = g.attributes.position;
    for (let i = 0; i < a.count; i++) { const u = 1 - a.getY(i) / h; a.setZ(i, a.getZ(i) * (1 - taper * u)); const x = a.getX(i); if (x > 1.5) a.setX(i, x - rake * u * (x - 1.5) / 2); } g.computeVertexNormals(); return mesh(g, mat, 0, y0, 0, par); }
  function makeShip() {
    const s = new T.Group(); const white = toon(0xf5f3ec), dark = toon(0x232a33), yel = toon(0xf2b632), deckM = toon(0x7d5a48), red = toon(0xb8382c), glass = toon(0x17384c), org = toon(0xff7a1a);
    const hm = new T.MeshToonMaterial({ map: hullTex, gradientMap: white.gradientMap });
    hullTex.repeat.set(0.16, 1.4);
    slab(outline(L * 0.97, B * 0.9, 1.5), 0.42, -0.42, red, 0.28, 0.12, s);
    slab(outline(L, B, 1.7), 0.5, 0, [deckM, hm], 0.08, 0.18, s);
    slab(outline(L * 0.995, B * 0.99, 1.69), 0.04, -0.01, white, 0, 0, s);
    // castillo de proa
    { const f = outline(L, B, 1.7); const g = slab(f, 0.26, 0.5, [deckM, hm], 0, 0, s); g.scale.set(0.2, 1, 0.97); g.position.x = L / 2 * 0.8; g.scale.x = 0.2; }
    // barandas y borda
    for (const z of [-B / 2 + 0.03, B / 2 - 0.03]) { box(4.6, 0.12, 0.04, white, -0.2, 0.55, z, s); }
    // brazolas de bodega
    box(3.7, 0.16, 0.98, toon(0x9a4a35), 0.35, 0.58, 0, s);
    // superestructura a popa
    const sx = -L / 2 + 0.95;
    box(1.35, 0.42, 1.2, white, sx, 0.72, 0, s); box(1.15, 0.36, 1.08, white, sx - 0.02, 1.1, 0, s); box(0.95, 0.34, 1.0, white, sx + 0.02, 1.45, 0, s);
    box(0.78, 0.32, 1.32, white, sx + 0.08, 1.78, 0, s); box(0.8, 0.14, 1.28, glass, sx + 0.085, 1.82, 0, s); box(0.92, 0.05, 1.42, dark, sx + 0.06, 1.96, 0, s);
    for (let k = 0; k < 3; k++) for (let i = 0; i < 4; i++) for (const z of [-1, 1]) cyl(0.045, 0.045, 0.02, glass, sx - 0.42 + i * 0.27, 0.78 + k * 0.36, z * [0.605, 0.545, 0.505][k], s, 10).rotation.x = Math.PI / 2;
    for (let i = 0; i < 4; i++) box(0.02, 0.13, 0.14, glass, sx + [0.68, 0.56, 0.5][i % 3] , 0.8 + (i % 3) * 0.36, -0.36 + i * 0.24, s);
    const fun = box(0.34, 0.6, 0.42, org, sx - 0.42, 1.62, 0, s); box(0.36, 0.12, 0.44, white, sx - 0.42, 1.72, 0, s); box(0.36, 0.1, 0.44, dark, sx - 0.42, 1.93, 0, s);
    cyl(0.02, 0.03, 0.8, white, sx + 0.1, 2.36, 0, s); const radar = box(0.04, 0.05, 0.5, dark, sx + 0.1, 2.5, 0, s); cyl(0.05, 0.05, 0.06, red, sx + 0.1, 2.78, 0, s);
    for (const z of [-0.6, 0.6]) { const lb = mesh(new T.CapsuleGeometry(0.1, 0.36, 4, 10), org, sx - 0.1, 1.28, z, s); lb.rotation.z = Math.PI / 2; }
    // dos grúas de cubierta
    const jibs = [];
    for (const [x, d] of [[-1.62, 1], [2.35, -1]]) { cyl(0.11, 0.14, 0.95, yel, x, 1.0, 0.42, s); box(0.3, 0.24, 0.3, yel, x, 1.55, 0.42, s); box(0.12, 0.12, 0.31, glass, x + 0.11 * d, 1.57, 0.42, s);
      const j = new T.Group(); j.position.set(x, 1.6, 0.42); s.add(j); const b = box(1.9, 0.09, 0.1, yel, 0.95 * d, 0.0, 0, j); j.rotation.z = 0.32 * d; jibs.push({ j, d }); const c = cyl(0.012, 0.012, 0.6, dark, 1.85 * d, -0.3, 0, j, 6); box(0.08, 0.1, 0.08, red, 1.85 * d, -0.62, 0, j); }
    // palo de proa, ancla, nombre
    cyl(0.02, 0.03, 0.7, white, 3.1, 1.05, 0, s);
    for (const z of [-1, 1]) { const n = new T.Mesh(new T.PlaneGeometry(1.15, 0.22), noOL(new T.MeshBasicMaterial({ map: nameTex, transparent: true }))); n.position.set(1.65, 0.3, z * (B / 2 + 0.012)); if (z < 0) n.rotation.y = Math.PI; s.add(n); }
    // contenedores
    const cont = []; const r = rnd(21);
    for (let k = 0; k < 2; k++) for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { if (k === 1 && (i === 0 || i === 4)) continue; const g = new T.Group(); const m = toon(CC[Math.floor(r() * 6)]); box(0.61, 0.25, 0.235, m, 0, 0, 0, g);
      for (let q = 0; q < 5; q++) box(0.02, 0.22, 0.24, toon(0x2a3038, { transparent: true, opacity: 0.35 }), -0.24 + q * 0.12, 0, 0, g); g.position.set(-0.95 + i * 0.65, 0.79 + k * 0.255, -0.36 + j * 0.24); s.add(g); cont.push({ g, y: g.position.y, o: (k * 20 + i * 4 + j) / 34 }); }
    cyl(0.015, 0.015, 0.7, white, -L / 2 + 0.08, 0.85, 0, s); flag(texCL, 0.6, 0.4, s, -L / 2 + 0.08, 1.0, 0, Math.PI * 0.9);
    const aC = new T.Object3D(); aC.position.set(0.3, 1.3, 0.3); s.add(aC); const aP = new T.Object3D(); aP.position.set(L / 2, 0.5, 0); s.add(aP); const aA = new T.Object3D(); aA.position.set(-L / 2, 0.2, B / 2); s.add(aA); const aG = new T.Object3D(); aG.position.set(-0.4, 2.1, 0.42); s.add(aG); const aT = new T.Object3D(); aT.position.set(sx, 2.0, 0); s.add(aT);
    return { g: s, radar, jibs, cont, a: { carga: aC, proa: aP, popa: aA, grua: aG, puente: aT } };
  }

  // ---------------- mar low-poly
  function wave(x, z, t) { return 0.16 * Math.sin(x * 0.55 + t * 1.5) + 0.11 * Math.sin(z * 0.8 - t * 1.1 + x * 0.25) + 0.06 * Math.sin((x + z) * 1.7 + t * 2.3); }
  function sea(size, seg, amp) { const g = new T.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2); const r = rnd(9), a = g.attributes.position; const st = size / seg;
    for (let i = 0; i < a.count; i++) { a.setX(i, a.getX(i) + (r() - .5) * st * 0.55); a.setZ(i, a.getZ(i) + (r() - .5) * st * 0.55); } const col = new Float32Array(a.count * 3); g.setAttribute('color', new T.BufferAttribute(col, 3));
    const m = new T.Mesh(g, noOL(new T.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.42, metalness: 0.15 }))); m.receiveShadow = true;
    const c0 = new T.Color(0x0d4a5e), c1 = new T.Color(0x2c8c9c), c2 = new T.Color(0xeaf7f4), c = new T.Color();
    return { m, upd(t, off) { for (let i = 0; i < a.count; i++) { const x = a.getX(i), z = a.getZ(i), y = wave(x + off, z, t) * amp; a.setY(i, y); const u = cl(y / amp / 0.33 * 0.5 + 0.5); c.copy(c0).lerp(c1, u); if (u > 0.9) c.lerp(c2, (u - 0.9) * 5); col[i * 3] = c.r; col[i * 3 + 1] = c.g; col[i * 3 + 2] = c.b; } a.needsUpdate = true; g.attributes.color.needsUpdate = true; } }; }
  function mountains(par, n, rad, seed, a0, a1, hmax = 16) { const r = rnd(seed); for (let i = 0; i < n; i++) { const h = hmax * (0.45 + r() * 0.55), w = h * (1.0 + r() * 0.7); const g = new T.ConeGeometry(w, h, 11, 7); const a = g.attributes.position; const col = new Float32Array(a.count * 3); const c = new T.Color();
      const rr = {}; for (let k = 0; k < a.count; k++) { const key = a.getX(k).toFixed(2) + a.getY(k).toFixed(2) + a.getZ(k).toFixed(2); if (!(key in rr)) rr[key] = [(r() - .5), (r() - .5), (r() - .5)]; const d = rr[key]; a.setXYZ(k, a.getX(k) + d[0] * w * 0.2, a.getY(k) + d[1] * h * 0.1, a.getZ(k) + d[2] * w * 0.2); const u = a.getY(k) / h + 0.5 + d[0] * 0.12; c.set(u > 0.64 ? 0xf7fbfb : u > 0.5 ? 0x6f8792 : 0x3f5862); col.set([c.r, c.g, c.b], k * 3); }
      g.setAttribute('color', new T.BufferAttribute(col, 3)); const m = new T.Mesh(g, noOL(new T.MeshStandardMaterial({ vertexColors: true, flatShading: true, roughness: 0.95 }))); const an = a0 + (a1 - a0) * (i + r() * 0.6) / n; m.position.set(Math.cos(an) * rad * (0.85 + r() * 0.3), h * 0.42 - 1, Math.sin(an) * rad * (0.85 + r() * 0.3)); par.add(m); } }

  // ================= A. MAR
  const A = new T.Group(); scene.add(A); const seaA = sea(150, 130, 1.0); A.add(seaA.m); const mtA = new T.Group(); A.add(mtA); mountains(mtA, 22, 85, 31, 0, Math.PI * 2, 24);
  const shA = makeShip(); A.add(shA.g);
  const far = new T.Mesh(new T.CircleGeometry(400, 40), noOL(new T.MeshBasicMaterial({ color: 0x1f6a7c }))); far.rotation.x = -Math.PI / 2; far.position.y = -0.6; A.add(far);
  // espuma de proa y estela
  const puff = noOL(new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85 })); const spray = []; const pg = new T.IcosahedronGeometry(0.05, 0);
  for (let i = 0; i < 170; i++) { const m = new T.Mesh(pg, puff); A.add(m); spray.push(m); }
  const wk = []; for (let i = 0; i < 70; i++) { const m = new T.Mesh(new T.CircleGeometry(0.22, 7), noOL(new T.MeshBasicMaterial({ color: 0xf2fbf9, transparent: true, opacity: 0.7, depthWrite: false }))); m.rotation.x = -Math.PI / 2; A.add(m); wk.push(m); }
  // islas en el horizonte (cierre)
  const isl = new T.Group(); A.add(isl); { const r = rnd(77); for (let i = 0; i < 9; i++) { const g = new T.IcosahedronGeometry(6 + r() * 6, 2); const m = new T.Mesh(g, noOL(new T.MeshStandardMaterial({ color: [0x6d7a45, 0x7f8550, 0x5d6b45][i % 3], flatShading: true, roughness: 1 }))); m.scale.set(1.7, 0.42 + r() * 0.2, 1); m.position.set(50 + r() * 10, -0.8, -34 + i * 8.5); isl.add(m); } }
  const sunD = new T.Mesh(new T.CircleGeometry(9, 40), noOL(new T.MeshBasicMaterial({ color: 0xfff0c0, fog: false }))); sunD.position.set(230, 30, -34); sunD.lookAt(0, 3, 0); A.add(sunD);

  // ================= B. CANCHA
  const Bg = new T.Group(); Bg.position.x = 500; scene.add(Bg); const seaB = sea(70, 60, 0.8); seaB.m.position.y = -1.0; Bg.add(seaB.m);
  { const gT = ctex(1050, 680, (x, w, h) => { for (let i = 0; i < 12; i++) { x.fillStyle = i % 2 ? '#4fae54' : '#5fbf62'; x.fillRect(i * w / 12, 0, w / 12 + 1, h); } x.strokeStyle = '#fff'; x.lineWidth = 7; x.strokeRect(8, 8, w - 16, h - 16); x.beginPath(); x.moveTo(w / 2, 8); x.lineTo(w / 2, h - 8); x.stroke(); x.beginPath(); x.arc(w / 2, h / 2, 91, 0, 7); x.stroke(); for (const s of [0, 1]) { x.strokeRect(s ? w - 173 : 8, h / 2 - 201, 165, 403); x.strokeRect(s ? w - 63 : 8, h / 2 - 91, 55, 183); } });
    const pl = mesh(new T.BoxGeometry(11.5, 0.5, 7.8), toon(0xdfe8e4), 0, -0.3, 0, Bg); const tp = new T.Mesh(new T.PlaneGeometry(10.5, 6.8), noOL(new T.MeshLambertMaterial({ map: gT }))); tp.rotation.x = -Math.PI / 2; tp.position.y = -0.04; tp.receiveShadow = true; Bg.add(tp);
    const gr = new T.Mesh(new T.PlaneGeometry(11.4, 7.7), noOL(new T.MeshLambertMaterial({ color: 0x3f9447 }))); gr.rotation.x = -Math.PI / 2; gr.position.y = -0.045; gr.receiveShadow = true; Bg.add(gr);
    const wm = toon(0xffffff); for (const s of [-1, 1]) { for (const z of [-0.37, 0.37]) cyl(0.03, 0.03, 0.26, wm, s * 5.22, 0.1, z, Bg, 8); const b = cyl(0.03, 0.03, 0.76, wm, s * 5.22, 0.23, 0, Bg, 8); b.rotation.x = Math.PI / 2; } }
  const players = []; { const r = rnd(4); for (let i = 0; i < 22; i++) { const g = new T.Group(); const m = toon(i % 2 ? 0xff7a1a : 0xf5f3ec); mesh(new T.CapsuleGeometry(0.06, 0.12, 3, 8), m, 0, 0.12, 0, g); mesh(new T.SphereGeometry(0.06, 10, 8), toon(0xc98a5e), 0, 0.3, 0, g); const x = -4.6 + (i % 11) * 0.92, z = (i % 2 ? 1 : -1) * (1.3 + r() * 1.7); g.position.set(x, 0, z); Bg.add(g); players.push({ g, x, z, ph: r() * 6 }); } }
  const shB = makeShip(); Bg.add(shB.g); const dust = []; for (let i = 0; i < 40; i++) { const m = new T.Mesh(new T.IcosahedronGeometry(0.16, 0), noOL(new T.MeshBasicMaterial({ color: 0xe9f4e4, transparent: true, opacity: 0.8 }))); Bg.add(m); dust.push(m); }
  const aL = new T.Object3D(); aL.position.set(-5.25, 0, 3.4); Bg.add(aL); const aR = new T.Object3D(); aR.position.set(5.25, 0, 3.4); Bg.add(aR);

  // ================= C. BARRERA
  const C = new T.Group(); C.position.x = 1000; scene.add(C); const seaC = sea(120, 110, 0.75); C.add(seaC.m); const farC = far.clone(); C.add(farC); mountains(C, 14, 78, 55, Math.PI * 0.95, Math.PI * 2.05, 18);
  const shC = makeShip(); shC.g.position.set(0, 0, -2.6); shC.g.rotation.y = -Math.PI / 2 ; C.add(shC.g);
  const armG = new T.Group(); const lamps = {};
  { const conc = toon(0xc9d3d3), steel = toon(0x3c4a55), wh = toon(0xf5f3ec);
    for (const s of [-1, 1]) { cyl(0.75, 0.9, 1.0, conc, s * 2.9, 0.1, 3.2, C, 18); cyl(0.9, 0.9, 0.22, toon(0xff7a1a), s * 2.9, 0.05, 3.2, C, 18); box(0.5, 1.5, 0.5, wh, s * 2.9, 1.3, 3.2, C); box(0.62, 0.3, 0.62, toon(0x17384c), s * 2.9, 1.85, 3.2, C); box(0.75, 0.08, 0.75, steel, s * 2.9, 2.06, 3.2, C); cyl(0.035, 0.045, 2.6, steel, s * 2.9, 3.3, 3.2, C); }
    flag(texCL, 2.1, 1.4, C, -2.86, 3.85, 3.2, 0.12); flag(texAR, 2.1, 1.4, C, 2.86, 3.85, 3.2, Math.PI - 0.12);
    armG.position.set(2.35, 1.35, 3.5); C.add(armG); for (let i = 0; i < 9; i++) box(0.52, 0.2, 0.14, toon(i % 2 ? 0xf5f3ec : 0xe0362b), -0.26 - i * 0.52, 0, 0, armG); box(0.5, 0.4, 0.3, steel, 0.3, 0, 0, armG);
    const sg = new T.Group(); sg.position.set(-2.3, 1.55, 0.0); armG.add(sg); const o = new T.CylinderGeometry(0.52, 0.52, 0.08, 8); const oc = mesh(o, toon(0xe0362b), 0, -0.0, 0.14, sg); oc.rotation.x = Math.PI / 2; oc.rotation.y = Math.PI / 8; sg.position.y = 0;
    const st = ctex(256, 256, (x) => { x.fillStyle = '#fff'; x.font = '900 76px Inter Display Black, Arial Black, sans-serif'; x.textAlign = 'center'; x.fillText('ALTO', 128, 156); }); const sp = new T.Mesh(new T.PlaneGeometry(0.95, 0.95), noOL(new T.MeshBasicMaterial({ map: st, transparent: true }))); sp.position.z = 0.2; sg.add(sp);
    for (const [n, x, col] of [['r', 2.9, 0xff3a2a], ['g', -2.9, 0x3cff8a]]) { const m = mesh(new T.SphereGeometry(0.2, 16, 12), noOL(new T.MeshBasicMaterial({ color: col })), x, 2.3, 3.2, C, false);
      const hT = ctex(128, 128, (q) => { const g = q.createRadialGradient(64, 64, 0, 64, 64, 64); const c = '#' + col.toString(16).padStart(6, '0'); g.addColorStop(0, c + 'ff'); g.addColorStop(0.3, c + '70'); g.addColorStop(1, c + '00'); q.fillStyle = g; q.fillRect(0, 0, 128, 128); });
      const h = new T.Sprite(new T.SpriteMaterial({ map: hT, transparent: true, depthWrite: false, blending: T.AdditiveBlending })); h.position.set(x, 2.3, 3.5); C.add(h); lamps[n] = { m, h }; }
    const bm = toon(0xff7a1a); for (const s of [-1, 1]) for (let i = 0; i < 6; i++) { const b = new T.Group(); cyl(0.16, 0.24, 0.5, i % 2 ? wh : bm, 0, 0.1, 0, b); mesh(new T.SphereGeometry(0.1, 10, 8), bm, 0, 0.42, 0, b); b.position.set(s * (4.6 + i * 1.5), 0, 3.2 - i * 0.3); b.userData.buoy = 1; C.add(b); } }
  const aARG = new T.Object3D(); aARG.position.set(2.0, 3.2, 3.2); C.add(aARG); const aCHL = new T.Object3D(); aCHL.position.set(-2.0, 3.2, 3.2); C.add(aCHL); const aArm = new T.Object3D(); aArm.position.set(0, 1.4, 3.5); C.add(aArm);

  // ================= D. DIQUE SECO
  const D = new T.Group(); D.position.x = 1500; scene.add(D); mountains(D, 12, 62, 91, Math.PI * 0.95, Math.PI * 2.05, 20);
  const shD = makeShip(); shD.g.position.y = 0.95; D.add(shD.g); let gantry, trolley; const sparks = [], snow = [];
  { const conc = toon(0xaab6b8), concD = toon(0x8b999d), yel = toon(0xf2b632), org = toon(0xff7a1a), snowM = toon(0xf2f7f7);
    const fl = new T.Mesh(new T.PlaneGeometry(160, 160), noOL(new T.MeshLambertMaterial({ color: 0xe6eeee }))); fl.rotation.x = -Math.PI / 2; fl.position.y = 1.2; fl.position.z = -83; fl.receiveShadow = true; D.add(fl);
    const pit = new T.Mesh(new T.PlaneGeometry(60, 30), noOL(new T.MeshLambertMaterial({ color: 0x9aa8ab }))); pit.rotation.x = -Math.PI / 2; pit.position.set(0, 0, 8); pit.receiveShadow = true; D.add(pit);
    box(40, 1.2, 0.6, concD, 0, 0.6, -2.9, D); for (let i = 0; i < 3; i++) box(40, 0.3 * (3 - i), 0.35, conc, 0, 0.15 * (3 - i), -2.45 + i * 0.3, D);
    for (let i = 0; i < 9; i++) { box(0.35, 0.5, 0.7, toon(i % 2 ? 0x8a5a36 : 0x6e4529), -3 + i * 0.75, 0.25, 0, D); for (const z of [-1.15, 1.15]) { const q = cyl(0.04, 0.04, 1.25, org, -3 + i * 0.75, 0.6, z * 0.86, D, 8); q.rotation.x = z * 0.38; } }
    gantry = new T.Group(); D.add(gantry); for (const z of [-3.6, 3.4]) for (const x of [-0.9, 0.9]) { const q = box(0.22, 5.2, 0.22, yel, x * 0.8, z < 0 ? 3.8 : 2.6, z, gantry); } for (const x of [-0.72, 0.72]) box(0.24, 0.4, 8.4, yel, x, 6.0, 0, gantry); box(1.7, 0.3, 0.3, yel, 0, 1.3, -3.6, gantry); box(1.7, 0.3, 0.3, yel, 0, 0.3, 3.4, gantry);
    trolley = new T.Group(); gantry.add(trolley); box(1.2, 0.4, 0.7, toon(0x3c4a55), 0, 6.3, 0, trolley); cyl(0.02, 0.02, 2.6, toon(0x232a33), 0, 4.9, 0, trolley, 6); box(0.9, 0.5, 0.6, org, 0, 3.5, 0, trolley);
    // galpón y obreros
    box(7, 3.4, 4, toon(0x4c7f92), -9.5, 2.8, -7, D); box(7.2, 0.25, 4.3, snowM, -9.5, 4.6, -7, D); box(5, 2.6, 4, toon(0xb84a35), 9.5, 2.4, -7, D); box(5.2, 0.25, 4.3, snowM, 9.5, 3.8, -7, D);
    for (let i = 0; i < 4; i++) { const g = new T.Group(); mesh(new T.CapsuleGeometry(0.07, 0.14, 3, 8), org, 0, 0.16, 0, g); mesh(new T.SphereGeometry(0.07, 10, 8), toon(0xf2c230), 0, 0.36, 0, g); g.position.set(-2.6 + i * 1.7, 0, 1.75 + (i % 2) * 0.5); D.add(g); } }
  const spM = noOL(new T.MeshBasicMaterial({ color: 0xffd36b })); for (let i = 0; i < 80; i++) { const m = new T.Mesh(new T.SphereGeometry(0.028, 6, 5), spM); D.add(m); sparks.push(m); }
  const spH = new T.Sprite(new T.SpriteMaterial({ map: ctex(128, 128, (q) => { const g = q.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,250,230,1)'); g.addColorStop(0.25, 'rgba(255,200,110,0.6)'); g.addColorStop(1, 'rgba(255,160,60,0)'); q.fillStyle = g; q.fillRect(0, 0, 128, 128); }), transparent: true, depthWrite: false, blending: T.AdditiveBlending })); D.add(spH);
  const snM = noOL(new T.MeshBasicMaterial({ color: 0xffffff })); for (let i = 0; i < 160; i++) { const m = new T.Mesh(new T.SphereGeometry(0.035, 5, 4), snM); D.add(m); snow.push(m); }
  const aW = new T.Object3D(); aW.position.set(1.6, 0.85, 0.72); D.add(aW);

  // ---------------- animación
  const cams = P.cam;
  function camAt(t) { let a = cams[0], b = cams[cams.length - 1]; if (t < a[0]) b = a; else if (t >= b[0]) a = b; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const u = b[7] === 'cut' ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), q = (i) => a[i] + (b[i] - a[i]) * u; cam.position.set(q(1), q(2), q(3)); cam.lookAt(q(4), q(5), q(6)); return q(4); }
  function armAt(t) { const A_ = P.arm; let v = A_[0][1]; for (let i = 0; i < A_.length; i++) { if (t >= A_[i][0]) { const prev = i ? A_[i - 1][1] : A_[i][1]; const u = (t - A_[i][0]) / 0.7; const e = u >= 1 ? 1 + 0.06 * Math.exp(-(u - 1) * 5) * Math.sin((u - 1) * 16) : ease(u); v = prev + (A_[i][1] - prev) * e; } } return v; }
  const anim = (s, t) => { s.radar.rotation.y = t * 2.2; s.jibs.forEach(({ j, d }, i) => { j.rotation.y = 0.12 * Math.sin(t * 0.8 + i); }); };
  const bob = (s, x, z, t, off, a, rot0 = 0, along = false) => { const y = wave(x + off, z, t) * a; s.g.position.y = y * 0.6 + 0.05; const sl = (wave(x + off + 2.2, z, t) - wave(x + off - 2.2, z, t)) / 4.4 * a; s.g.rotation.set(0.05 * Math.sin(t * 1.3), rot0, sl * 0.9 + 0.015 * Math.sin(t)); };
  const g0 = -7;
  return {
    outline: 0.0032,
    anchors: { proa: shA.a.proa, popa: shA.a.popa, puente: shA.a.puente, bProa: shB.a.proa, bPopa: shB.a.popa, bCarga: shB.a.carga, bGrua: shB.a.grua, canchaL: aL, canchaR: aR, arg: aARG, chl: aCHL, barrera: aArm, soldadura: aW, dGrua: shD.a.grua },
    seek(t) {
      const x = camAt(t); const off = P.skip.some(([a, b]) => t >= a && t < b);
      A.visible = !off && x < 250; Bg.visible = !off && x >= 250 && x < 750; C.visible = !off && x >= 750 && x < 1250; D.visible = !off && x >= 1250; const dk = t >= P.dusk;
      scene.background = D.visible ? COLD : dk ? DUSK : SKY; scene.fog.color.set(D.visible ? 0xdbe6ea : dk ? 0xf2b070 : 0xd5e2dc); scene.fog.near = D.visible ? 25 : 60; scene.fog.far = D.visible ? 130 : 260;
      const cx = D.visible ? 1500 : C.visible ? 1000 : Bg.visible ? 500 : 0; sun.target.position.set(cx, 0, 0); sun.position.set(cx + (dk ? 24 : D.visible ? 9 : Bg.visible ? 10 : C.visible ? -12 : -9), dk ? 9 : D.visible || Bg.visible ? 16 : 9, dk ? -6 : D.visible || Bg.visible ? 12 : C.visible ? -9 : -13); sun.color.set(dk ? 0xffb06a : D.visible ? 0xf4f7ff : 0xffe9c8); sun.intensity = D.visible ? 1.9 : A.visible && !dk ? 2.1 : 2.9; hemi.intensity = D.visible ? 1.5 : dk ? 1.2 : Bg.visible ? 1.3 : 2.2; isl.visible = dk; mtA.visible = !dk; sunD.visible = dk;
      flags.forEach(({ m, base, w }, k) => { const a = m.geometry.attributes.position; for (let i = 0; i < a.count; i++) { const u = base[i * 3] / w; a.setZ(i, Math.sin(u * 7 - t * 7 + k) * 0.11 * u * w * 0.6); a.setY(i, base[i * 3 + 1] - u * u * 0.06 * w); } a.needsUpdate = true; m.geometry.computeVertexNormals(); });
      if (A.visible) { const o = t * 2.6; seaA.upd(t, o); bob(shA, 0, 0, t, o, 1); anim(shA, t);
        spray.forEach((m, i) => { const ph = (t * 1.3 + i * 0.618) % 1, s = i % 2 ? 1 : -1; m.position.set(3.3 - ph * 2.6, shA.g.position.y + 0.05 + 1.5 * ph - 2.2 * ph * ph + 0.25 * Math.sin(i * 7), s * (0.1 + ph * (0.9 + 0.5 * Math.sin(i * 3)))); m.scale.setScalar(0.5 + 1.1 * Math.sin(ph * Math.PI)); });
        wk.forEach((m, i) => { const ph = (t * 0.35 + i / 70) % 1, s = [1, -1, 0][i % 3]; const wx = (s ? 2.2 : -3.5) - ph * 13, wz = s * (0.65 + ph * 3.2); m.position.set(wx, wave(wx + o, wz, t) + 0.07, wz); m.scale.setScalar(0.6 + ph * 2.2); m.material.opacity = 0.7 * (1 - ph); }); }
      if (Bg.visible) { seaB.upd(t, 0); anim(shB, t); const u = (t - P.land) / 0.55; let y = u < 0 ? 9 : u < 1 ? 9 * (1 - u * u) : 0; if (u >= 1) y = 0.35 * Math.abs(Math.sin((u - 1) * 5)) * Math.exp(-(u - 1) * 2.4); shB.g.position.y = 0.4 + y; shB.g.rotation.z = u < 1 ? 0.12 * cl(1 - u) : 0.03 * Math.exp(-(u - 1) * 2) * Math.sin((u - 1) * 9); shB.g.visible = u > -0.6;
        const n = t - P.land - 0.55; dust.forEach((m, i) => { m.visible = n > 0 && n < 1.1; const a = i / 40 * 6.283, r = 1 + eout(n / 1.1) * 2.6; m.position.set(Math.cos(a) * r * 1.6, 0.15 + 0.5 * Math.sin(cl(n / 1.1) * 3.1), Math.sin(a) * r); m.scale.setScalar(Math.max(0.01, 1.6 * (1 - n / 1.1))); });
        players.forEach(({ g, x: px, z, ph }) => { const j = n > 0 ? 0.5 * Math.abs(Math.sin(n * 6 + ph)) * Math.exp(-n * 1.4) : 0; g.position.set(px + 0.25 * Math.sin(t * 2 + ph), j, z + 0.2 * Math.cos(t * 1.7 + ph) + Math.sign(z) * 0.5 * cl(n * 2)); });
        shB.cont.forEach(({ g, y, o }) => { const k = (t - P.cargo[0] - o * (P.cargo[1] - P.cargo[0])) / 0.4; g.visible = k > 0; g.position.y = y + (k < 1 ? 4 * (1 - k * k) : 0.06 * Math.abs(Math.sin((k - 1) * 6)) * Math.exp(-(k - 1) * 3)); }); }
      if (C.visible) { seaC.upd(t, 0); anim(shC, t); const y = wave(0, -2.6, t) * 0.75; shC.g.position.y = 0.05 + y * 0.6; shC.g.rotation.set(0, -Math.PI / 2, 0); shC.g.rotation.order = 'YXZ'; shC.g.rotation.x = 0.04 * Math.sin(t * 1.4); shC.g.rotation.z = 0.035 * Math.sin(t * 1.1);
        const v = armAt(t); armG.rotation.z = -v * 1.2; const red = v < 0.5; const pu = 0.65 + 0.35 * Math.sin(t * 9); lamps.r.h.scale.setScalar(red ? 2.6 * pu : 0.01); lamps.g.h.scale.setScalar(red ? 0.01 : 2.6 * pu); lamps.r.m.material.color.set(red ? 0xff3a2a : 0x5a2320); lamps.g.m.material.color.set(red ? 0x1d4a33 : 0x3cff8a);
        C.children.forEach((b, i) => { if (b.userData.buoy) { b.position.y = wave(b.position.x, b.position.z, t) * 0.75; b.rotation.z = 0.15 * Math.sin(t * 1.6 + i); } }); }
      if (D.visible) { anim(shD, t); shD.cont.forEach(({ g }) => { g.visible = false; }); gantry.position.x = 3.9 + 0.5 * Math.sin(t * 0.8); trolley.position.z = 0.9 * Math.sin(t * 0.9);
        const on = Math.sin(t * 3.1) + Math.sin(t * 7.7) > -0.9; spH.visible = on; spH.position.set(1.6, 0.85, 0.85); spH.scale.setScalar(1.0 + 0.6 * Math.abs(Math.sin(t * 31)));
        sparks.forEach((m, i) => { const ph = (t * 1.7 + i * 0.618) % 1; m.visible = on; const a = i * 2.4; m.position.set(1.6 + Math.cos(a) * ph * 0.9, 0.85 + Math.abs(Math.sin(a * 1.3)) * ph * 1.1 - 1.9 * ph * ph, 0.8 + (0.4 + 0.5 * Math.abs(Math.sin(a))) * ph); m.scale.setScalar(1.3 - ph); });
        snow.forEach((m, i) => { const ph = (t * 0.16 + i * 0.618) % 1; m.position.set(-9 + (i * 3.77) % 18 + Math.sin(t + i) * 0.4, 9 - ph * 9, -4 + (i * 1.93) % 11); }); }
    } };
  function eout(x) { x = cl(x); return 1 - (1 - x) ** 3; }
}
