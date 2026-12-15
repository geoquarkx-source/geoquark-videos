// Tokamak de juguete ("rosquilla rodeada de imanes") en un laboratorio + dos escenas más:
//  (x=0)     la máquina cortada: cámara D, 14 imanes toroidales, bobina central, imanes horizontales, plasma y líneas de campo, foco y personas
//  (x=1000)  un kilo de combustible vs. un tren de 40 vagones de carbón que avanza en serpentina
//  (x=-1000) interior de la cámara: la cámara de video vuela pegada al plasma
// params (segundos): vessel, coils:[a,b], sol, pf, plasma, field, train:[a,b], bulb:[a,b] (parpadea y no prende), lit (prende la máquina al cierre)
//   cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]  (px <= -900 = vuelo interior automático)
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ vessel: 0, coils: [0, 2], sol: 0, pf: 2, plasma: 2, field: 3, train: [0, 4], bulb: [1e9, 1e9], lit: 1e9, cam: null }, p);
  const toon = (c, o) => K.toon(T, c, o), cl = (u) => Math.min(1, Math.max(0, u)), ease = K.ease;
  const noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; };
  const M = (g, m, sh = true) => { const o = new T.Mesh(g, m); o.castShadow = sh; o.receiveShadow = true; return o; };
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  function canv(w, h, f) { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; return t; }
  const grad = (a, b, c) => canv(4, 256, (x) => { const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, a); g.addColorStop(.6, b); g.addColorStop(1, c); x.fillStyle = g; x.fillRect(0, 0, 4, 256); });
  const SKY_LAB = grad('#2a2358', '#4b3a86', '#6b4c9a'), SKY_DAY = grad('#57c7d8', '#bfeee6', '#ffe9c9'), SKY_IN = new T.Color(0x14051c);
  cam.fov = 52; cam.far = 400; cam.updateProjectionMatrix();
  const hemi = new T.HemisphereLight(0xdfe4ff, 0x6a5a88, 1.25); scene.add(hemi);
  const sun = new T.DirectionalLight(0xfff2e2, 2.5); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  const sc = sun.shadow.camera; sc.left = sc.bottom = -18; sc.right = sc.top = 18; sc.far = 80; sun.shadow.bias = -0.0008; scene.add(sun); scene.add(sun.target);

  // ---------------------------------------------------------------- textura del plasma (hilos que corren)
  const plasTex = canv(1024, 128, (x, w, h) => { const r = rnd(5); x.fillStyle = '#000'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 260; i++) { const y = r() * h, x0 = r() * w, L = 60 + r() * 360; const g = x.createLinearGradient(x0, 0, x0 + L, 0); const a = 0.10 + r() * 0.5;
      const c = r() < .6 ? '255,120,190' : (r() < .6 ? '255,220,240' : '150,120,255');
      g.addColorStop(0, `rgba(${c},0)`); g.addColorStop(.5, `rgba(${c},${a})`); g.addColorStop(1, `rgba(${c},0)`); x.fillStyle = g; const th = 1 + r() * 4; x.fillRect(x0, y, L, th); x.save(); x.translate(-w, 0); x.fillRect(x0, y, L, th); x.restore(); } });
  const add = (o) => noOL(new T.MeshBasicMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, ...o }));
  function plasmaRing(R, r, ky, reps) {     // capas aditivas: núcleo, hilos y halo
    const g = new T.Group(); const tx = plasTex.clone(); tx.needsUpdate = true; tx.repeat.set(reps, 1); const tx2 = plasTex.clone(); tx2.needsUpdate = true; tx2.repeat.set(Math.round(reps * 1.7), 2);
    const body = new T.Mesh(new T.TorusGeometry(R, r * 0.80, 24, 160), noOL(new T.MeshBasicMaterial({ color: 0xff3f94, transparent: true, opacity: 1 })));
    const l1 = new T.Mesh(new T.TorusGeometry(R, r * 0.83, 24, 160), add({ map: tx, opacity: 0.9 }));
    const l2 = new T.Mesh(new T.TorusGeometry(R, r * 0.95, 24, 160), add({ map: tx2, opacity: 0.55 }));
    const halo = new T.Mesh(new T.TorusGeometry(R, r * 1.08, 24, 160), add({ color: 0x8a2bd0, opacity: 0.28 }));
    // TorusGeometry: u = alrededor de la rosquilla
    for (const m of [body, l1, l2, halo]) { m.castShadow = false; g.add(m); }
    g.rotation.x = Math.PI / 2; g.scale.z = ky; g.userData = { tx, tx2, body, l1, l2, halo }; return g;
  }
  function flow(g, t, k) { const u = g.userData; u.tx.offset.set(-t * 0.55, t * 0.12); u.tx2.offset.set(-t * 0.9, -t * 0.2);
    const pu = 1 + 0.06 * Math.sin(t * 7) + 0.04 * Math.sin(t * 13.3); u.body.material.opacity = k; u.body.material.transparent = k < 0.99; u.l1.material.opacity = 0.9 * k * pu; u.l2.material.opacity = 0.55 * k * pu; u.halo.material.opacity = 0.28 * k * pu; }

  // ---------------------------------------------------------------- LABORATORIO
  const lab = new T.Group(); scene.add(lab);
  const FY = -3.4;
  const floorTex = canv(512, 512, (x) => { x.fillStyle = '#7d6fb0'; x.fillRect(0, 0, 512, 512); x.fillStyle = '#8678ba'; x.fillRect(0, 0, 256, 256); x.fillRect(256, 256, 256, 256); x.strokeStyle = '#6a5c9c'; x.lineWidth = 4; x.strokeRect(0, 0, 256, 256); x.strokeRect(256, 256, 256, 256); }); floorTex.repeat.set(18, 18);
  const floor = M(new T.PlaneGeometry(80, 80), noOL(new T.MeshToonMaterial({ map: floorTex, gradientMap: toon(0xffffff).gradientMap })), false); floor.rotation.x = -Math.PI / 2; floor.position.y = FY; lab.add(floor);
  const wallM = toon(0x5a4a92), wallD = toon(0x473a78), winM = noOL(new T.MeshBasicMaterial({ color: 0x8fe9f5 }));
  const wall = M(new T.BoxGeometry(80, 26, 1), wallM, false); wall.position.set(0, FY + 13, -15); lab.add(wall);
  for (let i = -8; i <= 8; i++) { const c = M(new T.BoxGeometry(0.7, 26, 0.7), wallD, false); c.position.set(i * 4.6, FY + 13, -14.2); lab.add(c); }
  for (let i = -5; i <= 5; i++) { const w = M(new T.BoxGeometry(3.0, 1.1, 0.2), winM, false); w.position.set(i * 4.6 + 2.3, FY + 9.6, -14.4); lab.add(w); }
  { const beam = M(new T.BoxGeometry(60, 1.0, 1.2), toon(0xf2a13a)); beam.position.set(0, 9.4, -9); lab.add(beam); const hook = M(new T.BoxGeometry(2, 1.2, 1.8), toon(0x2c2a44)); hook.position.set(-6, 8.6, -9); lab.add(hook);
    const cab = M(new T.CylinderGeometry(0.06, 0.06, 4, 6), toon(0x2c2a44)); cab.position.set(-6, 6.2, -9); lab.add(cab); }
  // tableros de control
  function console_(x, z, ry) { const g = new T.Group(); const b = M(new T.BoxGeometry(2.4, 1.1, 0.9), toon(0xe9e4f4)); b.position.y = 0.55; g.add(b);
    const s = M(new T.BoxGeometry(2.2, 1.1, 0.12), toon(0x1b1830)); s.position.set(0, 1.75, -0.2); g.add(s);
    const scr = M(new T.PlaneGeometry(2.0, 0.9), noOL(new T.MeshBasicMaterial({ map: canv(256, 116, (c) => { c.fillStyle = '#13203a'; c.fillRect(0, 0, 256, 116); c.strokeStyle = '#59e6f2'; c.lineWidth = 5; c.beginPath(); for (let i = 0; i < 256; i += 6) c.lineTo(i, 60 + 24 * Math.sin(i / 14) * Math.exp(-i / 400)); c.stroke(); c.fillStyle = '#ff4fa0'; for (let i = 0; i < 8; i++) c.fillRect(12 + i * 30, 104 - (i * 37 % 30), 16, 60); }) })), false); scr.position.set(0, 1.75, -0.13); g.add(scr);
    g.position.set(x, FY, z); g.rotation.y = ry; lab.add(g); }
  console_(-7.6, 5.2, 0.9); console_(-8.6, 1.8, 1.25); console_(8.8, -1.5, -1.2);
  function person(x, z, ry, coat, helm, s = 1) { const g = new T.Group(); const c = toon(coat), sk = toon(0xe0a87c), dk = toon(0x2c2a44);
    for (const q of [-0.14, 0.14]) { const l = M(new T.CylinderGeometry(0.11, 0.1, 0.75, 8), dk); l.position.set(q, 0.38, 0); g.add(l); }
    const b = M(new T.CapsuleGeometry(0.29, 0.55, 4, 12), c); b.position.y = 1.05; g.add(b);
    const h = M(new T.SphereGeometry(0.22, 16, 12), sk); h.position.y = 1.72; g.add(h);
    const hm = M(new T.SphereGeometry(0.25, 16, 8, 0, 6.283, 0, 1.5), toon(helm)); hm.position.y = 1.76; g.add(hm);
    const arms = []; for (const q of [-1, 1]) { const a = new T.Group(); const m = M(new T.CapsuleGeometry(0.085, 0.5, 4, 8), c); m.position.y = -0.28; a.add(m); a.position.set(q * 0.34, 1.35, 0); a.rotation.z = q * 0.25; g.add(a); arms.push(a); }
    g.position.set(x, FY, z); g.rotation.y = ry; g.scale.setScalar(s); g.userData.arms = arms; lab.add(g); return g; }
  const ppl = [person(1.9, 6.7, 2.2, 0xffffff, 0xffd23f), person(-3.3, 4.5, 2.6, 0xffffff, 0x59d6e6), person(-2.5, 5.0, -2.5, 0xff8a3d, 0xffd23f)]; const pY = [FY, FY + 0.5, FY + 0.5];

  // ---------------------------------------------------------------- MÁQUINA (corte abierto hacia +z)
  const mach = new T.Group(); lab.add(mach);
  const GAP = 1.75, A0 = Math.PI / 2 + GAP / 2, ARC = Math.PI * 2 - GAP;   // ángulo medido en el plano xz: (cos a, sin a), hueco centrado en +z
  const R = 3, KY = 1.4;
  const base = M(new T.CylinderGeometry(5.7, 6.0, 0.5, 48), toon(0x9a8fc8)); base.position.y = FY + 0.25; mach.add(base);
  const baseRim = M(new T.TorusGeometry(5.75, 0.09, 8, 64), toon(0xffc93f)); baseRim.rotation.x = Math.PI / 2; baseRim.position.y = FY + 0.52; mach.add(baseRim);
  // TorusGeometry con arco va de 0 a ARC en el plano xy; rotado x=+90° → (cos, 0, sin)
  function arcTorus(rad, tube, arc, rs = 18, ts = 96) { const g = new T.TorusGeometry(rad, tube, rs, ts, arc); g.rotateX(Math.PI / 2); g.rotateY(-A0); return g; }
  const tileTex = canv(256, 256, (x) => { x.fillStyle = '#c9c6dc'; x.fillRect(0, 0, 256, 256); x.strokeStyle = '#8d87ad'; x.lineWidth = 6; x.strokeRect(0, 0, 256, 256); x.fillStyle = '#b7b2d0'; x.fillRect(20, 20, 216, 216); }); tileTex.repeat.set(48, 14);
  const vessel = new T.Group(); mach.add(vessel);
  { const out = M(arcTorus(R, 1.12, ARC, 28), toon(0xb9c4dd, { side: T.FrontSide })); out.scale.y = KY; vessel.add(out);
    const inn = M(arcTorus(R, 1.02, ARC, 28), noOL(new T.MeshToonMaterial({ map: tileTex, gradientMap: toon(0xffffff).gradientMap, side: T.BackSide })), false); inn.scale.y = KY; vessel.add(inn);
    // labios del corte (anillos)
    for (const a of [A0, A0 + ARC]) { const l = M(new T.RingGeometry(1.0, 1.15, 40), toon(0xff8a3d, { side: T.DoubleSide }), false); const g = new T.Group(); l.scale.y = KY; g.add(l); g.position.set(R * Math.cos(a), 0, R * Math.sin(a)); g.rotation.y = -a; vessel.add(g); } }
  // imanes toroidales en D
  const dS = new T.Shape(); dS.absellipse(0, 0, 1.78, 2.32, 0, Math.PI * 2); const hole = new T.Path(); hole.absellipse(0, 0, 1.34, 1.84, 0, Math.PI * 2); dS.holes.push(hole);
  const dG = new T.ExtrudeGeometry(dS, { depth: 0.34, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 2, curveSegments: 36 }); dG.translate(0, 0, -0.17);
  const bS = new T.Shape(); bS.absellipse(0, 0, 1.63, 2.15, 0, Math.PI * 2); const bh = new T.Path(); bh.absellipse(0, 0, 1.49, 2.0, 0, Math.PI * 2); bS.holes.push(bh);
  const bG = new T.ExtrudeGeometry(bS, { depth: 0.46, bevelEnabled: false, curveSegments: 36 }); bG.translate(0, 0, -0.23);
  const copper = toon(0xf08a3c), steelB = toon(0x3f6fd1), NCO = 13, coils = [];
  for (let i = 0; i < NCO; i++) { const a = A0 + 0.10 + (ARC - 0.20) * i / (NCO - 1); const g = new T.Group();
    g.add(M(dG, steelB)); g.add(M(bG, copper, false)); g.position.set(R * Math.cos(a), 0, R * Math.sin(a)); g.rotation.y = -a; mach.add(g); coils.push({ g, a, home: g.position.clone() }); }
  // patas
  for (let i = 0; i < 12; i++) { const a = A0 + 0.15 + (ARC - .3) * i / 11; const l = M(new T.CylinderGeometry(0.16, 0.2, 1.1, 10), toon(0xffc93f)); l.position.set(3.1 * Math.cos(a), FY + 0.95, 3.1 * Math.sin(a)); mach.add(l); }
  { const l = M(new T.CylinderGeometry(0.9, 1.1, 0.7, 24), toon(0xe9e4f4)); l.position.y = FY + 0.75; mach.add(l); }
  // bobina central
  const sol = new T.Group(); mach.add(sol);
  { const c = M(new T.CylinderGeometry(0.74, 0.74, 5.2, 32), copper); sol.add(c); for (let i = 0; i < 9; i++) { const r = M(new T.TorusGeometry(0.76, 0.09, 8, 36), toon(0xc9622a)); r.rotation.x = Math.PI / 2; r.position.y = -2.3 + i * 0.575; sol.add(r); }
    const cap = M(new T.CylinderGeometry(0.95, 0.95, 0.3, 32), toon(0xe9e4f4)); cap.position.y = 2.75; sol.add(cap); }
  // imanes horizontales
  const pf = new T.Group(); mach.add(pf);
  for (const [r, y] of [[5.05, 1.25], [5.05, -1.25], [3.6, 2.65], [3.6, -2.65]]) { const m = M(arcTorus(r, 0.2, ARC - 0.16, 12), toon(0x35c9c4)); m.rotation.y = -0.08; m.position.y = y; pf.add(m); }
  // plasma completo y líneas de campo
  const plas = plasmaRing(R, 0.78, KY, 3); mach.add(plas);
  const plLight = new T.PointLight(0xff5aa8, 0, 14, 1.2); plLight.position.set(0, 0.4, 3.4); mach.add(plLight);
  class Hel extends T.Curve { constructor(ph, q, rr) { super(); this.ph = ph; this.q = q; this.rr = rr; } getPoint(u, o = new T.Vector3()) { const a = u * Math.PI * 2, b = this.ph + a * this.q; const d = R + this.rr * Math.cos(b); return o.set(d * Math.cos(a), this.rr * KY * Math.sin(b), d * Math.sin(a)); } }
  const field = new T.Group(); mach.add(field); const fl = []; const flM = noOL(new T.MeshBasicMaterial({ color: 0x6ff0ff, transparent: true, opacity: 0.9 }));
  for (let i = 0; i < 6; i++) { const c = new Hel(i / 6 * Math.PI * 2, 3, 0.9); const g = new T.TubeGeometry(c, 420, 0.022, 6, true); const m = new T.Mesh(g, flM); field.add(m); fl.push({ c, g }); }
  const dotM = noOL(new T.MeshBasicMaterial({ color: 0xfff4c2 })); const dots = []; for (let i = 0; i < 72; i++) { const d = new T.Mesh(new T.SphereGeometry(0.055, 8, 6), dotM); field.add(d); dots.push(d); }
  // caños de frío
  for (const s of [-1, 1]) { const c = new T.CatmullRomCurve3([new T.Vector3(s * 5.2, FY + 0.8, -2.5), new T.Vector3(s * 7, FY + 1.2, -4), new T.Vector3(s * 8.5, FY + 3.5, -7), new T.Vector3(s * 9, FY + 4, -14)]); const m = M(new T.TubeGeometry(c, 40, 0.28, 10), toon(0x59d6e6)); lab.add(m); }

  // ---------------------------------------------------------------- FOCO conectado a la máquina
  const bulb = new T.Group(); bulb.position.set(3.7, FY, 6.2); lab.add(bulb);
  const glassM = noOL(new T.MeshToonMaterial({ color: 0xbfc6dd, transparent: true, opacity: 0.55, gradientMap: toon(0).gradientMap })), filM = noOL(new T.MeshBasicMaterial({ color: 0x55506e }));
  const glowM = add({ color: 0xffd86b, opacity: 0 });
  { const ped = M(new T.CylinderGeometry(0.9, 1.05, 1.0, 28), toon(0xe9e4f4)); ped.position.y = 0.5; bulb.add(ped);
    const st = M(new T.CylinderGeometry(0.42, 0.36, 0.7, 20), toon(0x9aa0b8)); st.position.y = 1.35; bulb.add(st);
    for (let i = 0; i < 3; i++) { const r = M(new T.TorusGeometry(0.42, 0.05, 6, 24), toon(0x6d7290)); r.rotation.x = Math.PI / 2; r.position.y = 1.15 + i * 0.2; bulb.add(r); }
    const gl = M(new T.SphereGeometry(1.0, 28, 20), glassM, false); gl.position.y = 2.75; bulb.add(gl); const nk = M(new T.CylinderGeometry(0.62, 0.42, 0.6, 20, 1, true), glassM, false); nk.position.y = 1.85; bulb.add(nk);
    const fc = new T.CatmullRomCurve3([[-.25, 1.7], [-.4, 2.5], [-.25, 2.95], [-.1, 2.6], [0.05, 2.95], [.2, 2.6], [.35, 2.95], [.4, 2.5], [.25, 1.7]].map(q => new T.Vector3(q[0], q[1], 0))); bulb.add(new T.Mesh(new T.TubeGeometry(fc, 60, 0.045, 8), filM));
    const g1 = new T.Mesh(new T.SphereGeometry(1.35, 24, 16), glowM); g1.position.y = 2.75; bulb.add(g1); const g2 = new T.Mesh(new T.SphereGeometry(1.9, 24, 16), glowM); g2.position.y = 2.75; bulb.add(g2);
    const cb = new T.CatmullRomCurve3([new T.Vector3(3.0, FY + 0.15, 5.9), new T.Vector3(1.9, FY + 0.12, 7.0), new T.Vector3(0.6, FY + 0.12, 6.7), new T.Vector3(0.3, FY + 0.3, 5.5)]); lab.add(M(new T.TubeGeometry(cb, 40, 0.1, 8), toon(0x1f1b33))); }
  const aBulb = new T.Object3D(); aBulb.position.set(0, 3.9, 0); bulb.add(aBulb);

  // ---------------------------------------------------------------- TREN (x = 1000)
  const DX = 1000; const yard = new T.Group(); yard.position.x = DX; scene.add(yard);
  const gnd = M(new T.PlaneGeometry(160, 160), toon(0xf0c98d), false); gnd.rotation.x = -Math.PI / 2; yard.add(gnd);
  // recorrido en serpentina: filas a lo largo de x unidas por semicírculos (la locomotora termina adelante)
  const HX = 4.6, RR = 1.5, ROWS = 5; const L1 = 2 * HX, L2 = Math.PI * RR, Z0 = -10;
  const LEN = ROWS * L1 + (ROWS - 1) * L2;
  function path(s) { // s desde el fondo hacia adelante
    s += 0; if (s < 0) return [-HX + s, Z0, 0]; let row = 0;
    while (true) { const dir = row % 2 ? -1 : 1, z = Z0 + row * 2 * RR;
      if (s <= L1 || row === ROWS - 1) return [dir * (-HX + s), z, dir > 0 ? 0 : Math.PI]; s -= L1;
      if (s <= L2) { const a = s / RR; return [dir * (HX + Math.sin(a) * RR), z + RR - Math.cos(a) * RR, dir > 0 ? -a : Math.PI + a]; } s -= L2; row++; } }
  { const tieM = toon(0x8a5a3a), railM = toon(0x6d7290); const N = 170; const tg = new T.InstancedMesh(new T.BoxGeometry(0.16, 0.06, 0.85), tieM, N); const o = new T.Object3D();
    for (let i = 0; i < N; i++) { const q = path(-6 + (LEN + 12) * i / N); o.position.set(q[0], 0.03, q[1]); o.rotation.y = q[2]; o.updateMatrix(); tg.setMatrixAt(i, o.matrix); } tg.receiveShadow = true; yard.add(tg);
    for (const s of [-0.25, 0.25]) { const pts = []; for (let i = 0; i <= 400; i++) { const q = path(-6 + (LEN + 12) * i / 400); pts.push(new T.Vector3(q[0] + Math.sin(q[2]) * s, 0.1, q[1] + Math.cos(q[2]) * s)); } yard.add(M(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 600, 0.035, 5), railM, false)); } }
  const coalM = toon(0x2b2735), coalD = toon(0x3d3848), wc = [0xe8467f, 0x35b9c4, 0xf2a13a]; const wag = []; const r3 = rnd(9); const PIT = 1.2;
  const rock = new T.IcosahedronGeometry(0.17, 0), box = new T.BoxGeometry(1.02, 0.36, 0.62), wh = new T.CylinderGeometry(0.1, 0.1, 0.06, 10);
  for (let i = 0; i < 40; i++) { const g = new T.Group(); const b = M(box, toon(wc[i % 3])); b.position.y = 0.4; g.add(b);
    const pile = M(new T.SphereGeometry(0.45, 10, 6, 0, 6.283, 0, 1.57), coalM); pile.scale.set(1.02, 0.6, 0.6); pile.position.y = 0.56; g.add(pile);
    for (let k = 0; k < 5; k++) { const q = M(rock, k % 2 ? coalD : coalM); q.position.set((r3() - .5) * .7, 0.68 + r3() * .1, (r3() - .5) * .3); q.rotation.set(r3() * 3, r3() * 3, 0); g.add(q); }
    for (const x of [-0.32, 0.32]) for (const z of [-0.26, 0.26]) { const w = M(wh, coalD); w.rotation.x = Math.PI / 2; w.position.set(x, 0.17, z); g.add(w); }
    yard.add(g); wag.push(g); }
  const loco = new T.Group(); yard.add(loco);
  { const bd = M(new T.BoxGeometry(1.5, 0.55, 0.66), toon(0xffd23f)); bd.position.y = 0.5; loco.add(bd); const cb = M(new T.BoxGeometry(0.55, 0.5, 0.64), toon(0xffd23f)); cb.position.set(0.35, 0.95, 0); loco.add(cb);
    const gl = M(new T.BoxGeometry(0.57, 0.2, 0.56), toon(0x244a6e)); gl.position.set(0.36, 1.0, 0); loco.add(gl); const st = M(new T.BoxGeometry(1.52, 0.12, 0.68), toon(0x2c2a44)); st.position.y = 0.42; loco.add(st);
    const ch = M(new T.CylinderGeometry(0.09, 0.09, 0.25, 10), toon(0x2c2a44)); ch.position.set(-0.4, 0.88, 0); loco.add(ch); for (const x of [-.5, 0, .5]) for (const z of [-.28, .28]) { const w = M(wh, coalD); w.rotation.x = Math.PI / 2; w.position.set(x, 0.17, z); w.scale.setScalar(1.3); loco.add(w); } }
  const puffM = noOL(new T.MeshBasicMaterial({ color: 0x8d8798, transparent: true, opacity: 0.6, depthWrite: false })); const puffs = []; for (let i = 0; i < 14; i++) { const q = new T.Mesh(new T.SphereGeometry(0.22, 10, 8), puffM.clone()); noOL(q.material); yard.add(q); puffs.push(q); }
  // pedestal con el kilo (pesa brillante)
  const kg = new T.Group(); kg.position.set(0, 0, 8); yard.add(kg);
  { const pd = M(new T.CylinderGeometry(0.55, 0.7, 0.7, 28), toon(0xfdf6ff)); pd.position.y = 0.35; kg.add(pd); const rg = M(new T.TorusGeometry(0.57, 0.04, 8, 36), toon(0xff3f94)); rg.rotation.x = Math.PI / 2; rg.position.y = 0.68; kg.add(rg); }
  const caps = new T.Group(); caps.position.y = 1.18; kg.add(caps);
  { const gs = M(new T.CapsuleGeometry(0.24, 0.3, 8, 20), noOL(new T.MeshToonMaterial({ color: 0xff5aa8, transparent: true, opacity: 0.85, gradientMap: toon(0).gradientMap }))); caps.add(gs);
    for (const y of [-0.34, 0.34]) { const c = M(new T.CylinderGeometry(0.2, 0.2, 0.12, 20), toon(0x2c2a44)); c.position.y = y; caps.add(c); }
    for (let i = 0; i < 2; i++) { const h = new T.Mesh(new T.SphereGeometry(0.5 + i * 0.16, 20, 14), add({ color: 0xff5aa8, opacity: 0.13 })); caps.add(h); } }
  const orbs = []; for (let i = 0; i < 10; i++) { const o = new T.Mesh(new T.SphereGeometry(0.035, 8, 6), noOL(new T.MeshBasicMaterial({ color: i % 2 ? 0xfff0b0 : 0xffffff }))); caps.add(o); orbs.push(o); }
  for (let i = 0; i < 22; i++) { const a = i * 2.4; const tr = K.tree(T, (i % 2 ? 1 : -1) * (9 + r3() * 9), -18 + i * 1.2, 1 + r3() * .5, 60 + i); yard.add(tr); }
  for (let i = 0; i < 9; i++) { const m = M(new T.SphereGeometry(6 + r3() * 4, 20, 10, 0, 6.283, 0, 1.57), toon(i % 2 ? 0xe3a86b : 0xd9956a), false); m.scale.y = 0.7; m.position.set(-34 + i * 8.5, 0, -30 - r3() * 6); yard.add(m); }
  const aKg = new T.Object3D(); aKg.position.set(0, 1.75, 8); yard.add(aKg); const aLoco = new T.Object3D(); loco.add(aLoco); aLoco.position.y = 1.3;

  // ---------------------------------------------------------------- INTERIOR (x = -1000)
  const IX = -1000, RI = 12, ri = 4.2; const inn = new T.Group(); inn.position.x = IX; scene.add(inn);
  const wallTex = canv(512, 512, (x) => { const r = rnd(3); x.fillStyle = '#3a1d55'; x.fillRect(0, 0, 512, 512); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const v = r() * 26; x.fillStyle = `rgb(${96 + v},${52 + v * .6},${128 + v})`; x.fillRect(i * 128 + 6, j * 128 + 6, 116, 116); x.fillStyle = 'rgba(255,150,210,.28)'; x.fillRect(i * 128 + 6, j * 128 + 6, 116, 8); x.fillRect(i * 128 + 6, j * 128 + 6, 8, 116); x.fillStyle = 'rgba(20,5,35,.8)'; x.beginPath(); x.arc(i * 128 + 64, j * 128 + 64, 9, 0, 7); x.fill(); } }); wallTex.repeat.set(16, 6);
  { const g = new T.TorusGeometry(RI, ri, 48, 220); g.rotateX(Math.PI / 2); inn.add(new T.Mesh(g, noOL(new T.MeshBasicMaterial({ map: wallTex, side: T.BackSide })))); 
    for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; const h = new T.Mesh(new T.TorusGeometry(ri - 0.12, 0.13, 8, 60), noOL(new T.MeshBasicMaterial({ color: i % 2 ? 0xff8a3d : 0x59d6e6 }))); h.position.set(RI * Math.cos(a), 0, RI * Math.sin(a)); h.rotation.y = -a; inn.add(h); } }
  const plI = plasmaRing(RI, 1.55, 1.15, 5); inn.add(plI);
  const spM = add({ color: 0xffe2f2, opacity: 0.9 }); const sp = []; { const r = rnd(21); for (let i = 0; i < 90; i++) { const m = new T.Mesh(new T.SphereGeometry(0.035 + r() * 0.04, 6, 5), spM); m.scale.z = 9; inn.add(m); sp.push({ m, a: r() * 6.283, b: r() * 6.283, d: 1.8 + r() * 1.2, v: 0.5 + r() * 0.5 }); } }

  const aIron = { iman: new T.Object3D(), bobina: new T.Object3D(), camara: new T.Object3D(), plasma: new T.Object3D(), campo: new T.Object3D(), pared: new T.Object3D() };
  for (const k in aIron) mach.add(aIron[k]);
  { const a = A0 + 0.10; aIron.iman.position.set((R + 1.5) * Math.cos(a), 1.2, (R + 1.5) * Math.sin(a)); const b = A0 + ARC; aIron.camara.position.set((R + .9) * Math.cos(b), -0.6, (R + .9) * Math.sin(b));
    aIron.bobina.position.set(0, 2.9, 0.5); aIron.plasma.position.set(-0.4, 0.2, R + 0.75); aIron.campo.position.set(0.9, 1.15, R); aIron.pared.position.set(R * Math.cos(A0) + .3, 1.35, R * Math.sin(A0)); }
  const cams = P.cam || [[0, 5, 6, 14, 0, 0, 0]];
  function camAt(t) {
    let a = cams[0], b = cams[cams.length - 1]; if (t < a[0]) b = a; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    if (t >= cams[cams.length - 1][0]) a = b;
    const u = (b.length > 7 && b[7] === 'cut') ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), L = (i) => a[i] + (b[i] - a[i]) * u;
    if (a[1] < -900) { // vuelo interior
      const an = 0.2 + t * 0.34, la = an + 0.8; const rr = RI + 1.9 - 0.4 * Math.sin(t * .8), y = 2.35 + 0.3 * Math.sin(t * 0.9);
      cam.up.set(0.12 * Math.sin(t * .9), 1, 0); cam.position.set(IX + rr * Math.cos(an), y, rr * Math.sin(an)); cam.lookAt(IX + (RI + .6) * Math.cos(la), -0.2, (RI + .6) * Math.sin(la)); return -1; }
    cam.up.set(0, 1, 0); cam.position.set(L(1), L(2), L(3)); cam.lookAt(L(4), L(5), L(6)); return cam.position.x > 500 ? 1 : 0;
  }
  const drop = (o, t, t0, h = 4, d = 0.55) => { const u = cl((t - t0) / d), e = 1 - Math.pow(1 - u, 3); o.visible = u > 0; return [(1 - e) * h, e + (u < 1 ? Math.sin(u * Math.PI) * 0.08 : 0)]; };
  return {
    outline: 0.0035, anchors: { ...aIron, foco: aBulb, kilo: aKg, loco: aLoco },
    seek(t) {
      const z = camAt(t); lab.visible = z === 0; yard.visible = z === 1; inn.visible = z === -1;
      scene.background = z === 0 ? SKY_LAB : z === 1 ? SKY_DAY : SKY_IN;
      if (z === 0) { sun.position.set(7, 16, 13); sun.target.position.set(0, 0, 0); sun.intensity = 2.3; } else { sun.position.set(DX - 9, 20, 14); sun.target.position.set(DX, 0, -2); sun.intensity = 2.6; }
      // interior
      if (z === -1) { flow(plI, t * 1.6, 1); for (const s of sp) { const a = s.a + t * s.v * 0.9, b = s.b + t * 2.2, d = RI + s.d * Math.cos(b); s.m.position.set(d * Math.cos(a), s.d * 1.1 * Math.sin(b), d * Math.sin(a)); s.m.rotation.y = -a; } }
      // máquina
      let q = drop(sol, t, P.sol, 5); sol.position.y = q[0]; sol.scale.set(q[1], q[1], q[1]);
      q = drop(vessel, t, P.vessel, 0, 0.8); vessel.scale.setScalar(Math.max(.001, q[1])); vessel.rotation.y = (1 - cl((t - P.vessel) / 0.8)) * -2.2;
      coils.forEach(({ g, a, home }, i) => { const j = Math.abs(i - (NCO - 1) / 2) * 2 + (i > 6 ? .5 : 0); const r = drop(g, t, P.coils[0] + (P.coils[1] - P.coils[0]) * (NCO - 1 - j) / NCO, 1, 0.5); const d = R + r[0] * 5; g.position.set(d * Math.cos(a), r[0] * 2, d * Math.sin(a)); g.scale.setScalar(Math.max(.001, r[1])); });
      q = drop(pf, t, P.pf, 5, 0.6); pf.position.y = q[0];
      const pk = ease((t - P.plasma) / 1.0); plas.visible = pk > 0.01; flow(plas, t, pk); plLight.intensity = 11 * pk * (1 + .08 * Math.sin(t * 9));
      const fk = ease((t - P.field) / 0.8) * (t > P.lit ? .5 : 1); field.visible = fk > 0.01; flM.opacity = 0.95 * fk;
      dots.forEach((d, i) => { const c = fl[i % 6].c; c.getPoint((i / 72 * 1.0 + t * 0.11) % 1, d.position); d.scale.setScalar(Math.max(.001, fk)); });
      // foco: chispazo y nada
      let on = 0; const bt = t - P.bulb[0]; if (bt > 0.5 && t < P.bulb[1]) { on = 0.5 * Math.exp(-((bt - 1.0) ** 2) / .006) + 0.35 * Math.exp(-((bt - 1.35) ** 2) / .004) + 0.2 * Math.exp(-((bt - 1.7) ** 2) / .003); }
      filM.color.setRGB(.33 + on, .31 + on * .8, .43 + on * .2); glowM.opacity = 0.32 * on;
      ppl.forEach((g, i) => { g.userData.arms.forEach((a, k) => { a.rotation.x = -0.5 - 0.5 * Math.sin(t * 2.2 + i * 2 + k); }); g.position.y = pY[i] + 0.03 * Math.abs(Math.sin(t * 3 + i)); });
      ppl[0].userData.arms[0].rotation.x = -2.2 + .15 * Math.sin(t * 3);
      // tren
      caps.rotation.y = t * 1.4; caps.position.y = 1.2 + 0.05 * Math.sin(t * 2.4); orbs.forEach((o, i) => { const a = t * (1.4 + i * .13) + i * 2.1, r = .48 + .1 * Math.sin(i * 3); o.position.set(r * Math.cos(a), .42 * Math.sin(a * .8 + i), r * Math.sin(a)); });
      const tu = cl((t - P.train[0]) / (P.train[1] - P.train[0])); const head = LEN * (1 - Math.pow(1 - tu, 1.7)) + Math.max(0, t - P.train[1]) * 0.3 - 1;
      const put = (g, s) => { const a = path(s + .3), b = path(s - .3); g.position.set((a[0] + b[0]) / 2, 0.08, (a[1] + b[1]) / 2); g.rotation.y = -Math.atan2(a[1] - b[1], a[0] - b[0]); g.visible = s > -12; };
      put(loco, head); wag.forEach((g, i) => put(g, head - 1.45 - i * PIT));
      puffs.forEach((m, i) => { const ph = (t * .8 + i / 14) % 1; const a = path(head - .4 - ph * 1.8); m.position.set(a[0], 1.2 + ph * 1.6, a[1]); m.scale.setScalar(.5 + ph * 1.6); m.material.opacity = .55 * (1 - ph); });
    } };
}
