// Asteroide: (A) costa de Yucatán de juguete con palmeras y un dinosaurio cuello largo; una roca en llamas cae del cielo,
// destello, onda de choque, domo de polvo y cielo que se oscurece. (B, x = 200) espacio con estrellas: Didymos + Dimorphos
// en órbita, la nave DART que choca (destello, eyecta) y la órbita que se achica; después llega la sonda Hera y saca fotos.
// params (s): fall: [t0, tImpact]; dark: [a, b] (cielo oscuro); dawn: [a, b] (vuelve la luz); dart: [tArrive0, tHit];
//   hera: [t0, t1] (llegada), shots: [t, ...] (flashes de cámara); pass: [a, b] (roca que pasa de largo, cierre);
//   cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ fall: [0.2, 6.2], dark: [14, 16], dawn: [40, 43], dart: [28, 31], hera: [36, 38], shots: [38, 39], pass: [41, 46], cam: null }, p);
  const toon = (c, o) => K.toon(T, c, o);
  cam.fov = 60; cam.updateProjectionMatrix();
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u)), lerp = (a, b, u) => a + (b - a) * u;

  // ---------- cielo (domo propio para poder oscurecerlo)
  const skyC = document.createElement('canvas'); skyC.width = 4; skyC.height = 256;
  const skyX = skyC.getContext('2d');
  function paintSky(k) { // k = 0 atardecer violeta/naranja, 1 = cielo de ceniza
    const g = skyX.createLinearGradient(0, 0, 0, 256);
    const top = [lerp(0x2a, 0x1a, k), lerp(0x1a, 0x16, k), lerp(0x5a, 0x16, k)], bot = [lerp(0xff, 0x55, k), lerp(0x9a, 0x40, k), lerp(0x5a, 0x30, k)];
    g.addColorStop(0, `rgb(${top.map(Math.round)})`); g.addColorStop(1, `rgb(${bot.map(Math.round)})`); skyX.fillStyle = g; skyX.fillRect(0, 0, 4, 256);
  }
  paintSky(0); const skyT = new T.CanvasTexture(skyC); skyT.colorSpace = T.SRGBColorSpace;
  const dome = new T.Mesh(new T.SphereGeometry(150, 32, 16), new T.MeshBasicMaterial({ map: skyT, side: T.BackSide, fog: false }));
  dome.userData.noOutline = true; scene.add(dome);
  scene.background = new T.Color(0x05040c);
  const hemi = new T.HemisphereLight(0xffd2b0, 0x4a3a6a, 1.3); scene.add(hemi);
  const sun = new T.DirectionalLight(0xfff0dc, 2.4); sun.position.set(-12, 10, 10); sun.castShadow = true;
  sun.shadow.mapSize.set(1024, 1024); { const s = sun.shadow.camera; s.left = s.bottom = -20; s.right = s.top = 20; s.far = 80; } sun.shadow.bias = -0.0008; scene.add(sun);
  const fireL = new T.PointLight(0xff7a30, 0, 120, 1.2); scene.add(fireL);

  // ---------- A: costa de Yucatán
  const land = new T.Mesh(new T.BoxGeometry(70, 2, 50), toon(0x5aa84a)); land.position.set(0, -1, -22); land.receiveShadow = true; scene.add(land);
  const beach = new T.Mesh(new T.BoxGeometry(70, 1.9, 3), toon(0xf0d9a0)); beach.position.set(0, -1.02, 4.4); beach.receiveShadow = true; scene.add(beach);
  const seaA = new T.Mesh(new T.BoxGeometry(120, 1, 60), toon(0x2aa6c8, { transparent: true, opacity: 0.9 })); seaA.position.set(0, -0.75, 36); seaA.userData.noOutline = true; scene.add(seaA);
  const R = rnd(7);
  function palm(x, z, s, seed) {
    const g = new T.Group(); const r = rnd(seed);
    for (let i = 0; i < 6; i++) { const seg = new T.Mesh(new T.CylinderGeometry(0.13 * s, 0.17 * s, 0.5 * s, 7), toon(0x9a6a3c)); seg.position.set(i * 0.06 * s, 0.25 * s + i * 0.48 * s, 0); seg.rotation.z = -0.06 * i; seg.castShadow = true; g.add(seg); }
    const topY = 3.0 * s;
    for (let i = 0; i < 6; i++) { const lf = new T.Mesh(new T.ConeGeometry(0.28 * s, 1.9 * s, 4), toon([0x3f9a3a, 0x52b148][i % 2])); lf.position.set(0.36 * s, topY, 0); lf.rotation.set(0, i * Math.PI / 3 + r(), 0); lf.rotateZ(Math.PI / 2 + 0.45); lf.translateY(0.8 * s); lf.castShadow = true; g.add(lf); }
    g.position.set(x, 0, z); scene.add(g); return g;
  }
  const trees = [];
  for (let i = 0; i < 22; i++) { const x = -26 + i * 2.5 + (R() - 0.5), z = 1.5 - R() * 6; if (x > -7 && x < 1 && z > -5) continue; trees.push(palm(x, z, 0.8 + R() * 0.4, 20 + i)); }
  for (let i = 0; i < 30; i++) { const tr = K.tree(T, -32 + R() * 64, -8 - R() * 30, 1.2 + R() * 0.8, 60 + i); scene.add(tr); trees.push(tr); }
  // dinosaurio de juguete (cuello largo) mirando al cielo
  const dino = new T.Group(); scene.add(dino);
  { const m = toon(0x7bc96f), m2 = toon(0x5aa65a);
    const body = new T.Mesh(new T.SphereGeometry(1, 20, 14), m); body.scale.set(1.5, 0.95, 0.9); body.position.y = 1.7; body.castShadow = true; dino.add(body);
    for (const [x, z] of [[-0.8, -0.45], [-0.8, 0.45], [0.8, -0.45], [0.8, 0.45]]) { const l = new T.Mesh(new T.CylinderGeometry(0.26, 0.3, 1.2, 10), m2); l.position.set(x, 0.6, z); l.castShadow = true; dino.add(l); }
    const neck = new T.Group(); neck.position.set(1.1, 2.1, 0); dino.add(neck);
    for (let i = 0; i < 7; i++) { const s = new T.Mesh(new T.SphereGeometry(0.33 - i * 0.02, 12, 10), m); s.position.set(i * 0.22, i * 0.42, 0); s.castShadow = true; neck.add(s); }
    const head = new T.Mesh(new T.SphereGeometry(0.38, 14, 12), m); head.scale.set(1.35, 0.85, 0.9); head.position.set(1.65, 3.0, 0); neck.add(head);
    for (const z of [-0.2, 0.2]) { const e = new T.Mesh(new T.SphereGeometry(0.08, 8, 6), new T.MeshBasicMaterial({ color: 0x111111 })); e.position.set(1.85, 3.12, z); neck.add(e); }
    for (let i = 0; i < 6; i++) { const s = new T.Mesh(new T.SphereGeometry(0.3 - i * 0.045, 10, 8), m); s.position.set(-1.4 - i * 0.35, 1.6 - i * 0.18, 0); dino.add(s); }
    for (let i = 0; i < 5; i++) { const sp = new T.Mesh(new T.ConeGeometry(0.14, 0.3, 4), toon(0xffb347)); sp.position.set(0.6 - i * 0.4, 2.6, 0); dino.add(sp); }
    dino.userData.neck = neck; }
  dino.position.set(-3, 0, -2.5); dino.rotation.y = 0.6;
  // pirámide maya de juguete al fondo (guiño a Yucatán)
  { const g = new T.Group(); for (let i = 0; i < 5; i++) { const b = new T.Mesh(new T.BoxGeometry(5 - i * 0.9, 0.7, 5 - i * 0.9), toon(0xd9c69a)); b.position.y = 0.35 + i * 0.7; b.castShadow = b.receiveShadow = true; g.add(b); }
    const tmp = new T.Mesh(new T.BoxGeometry(1.1, 0.9, 1.1), toon(0xc7a878)); tmp.position.y = 3.95; g.add(tmp); g.position.set(9, 0, -10); g.rotation.y = 0.3; scene.add(g); }
  // asteroide: roca deformada + brillo + estela
  function rock(radius, detail, seed, color) {
    const geo = new T.IcosahedronGeometry(radius, detail); const pos = geo.attributes.position; const r = rnd(seed); const v = new T.Vector3();
    const cr = []; for (let i = 0; i < 9; i++) cr.push([new T.Vector3(r() - .5, r() - .5, r() - .5).normalize(), 0.25 + r() * 0.35]);
    for (let i = 0; i < pos.count; i++) { v.fromBufferAttribute(pos, i); const n = v.clone().normalize(); let d = 1 + 0.12 * Math.sin(n.x * 5 + seed) * Math.cos(n.y * 4) + 0.08 * Math.sin(n.z * 7 + n.x * 3);
      for (const [c, w] of cr) { const a = n.angleTo(c); if (a < w) d -= 0.12 * Math.cos(a / w * Math.PI / 2) ** 2; }
      v.copy(n.multiplyScalar(radius * d)); pos.setXYZ(i, v.x, v.y, v.z); }
    geo.computeVertexNormals(); const m = new T.Mesh(geo, toon(color, { flatShading: true })); m.castShadow = true; return m;
  }
  const ast = new T.Group(); scene.add(ast);
  const astRock = rock(2.2, 3, 3, 0x6b5a50); ast.add(astRock);
  const add = (c, o) => new T.MeshBasicMaterial({ color: c, transparent: true, opacity: o, blending: T.AdditiveBlending, depthWrite: false });
  const glow1 = new T.Mesh(new T.SphereGeometry(2.7, 24, 16), add(0xff6a1a, 0.45)); glow1.userData.noOutline = true; ast.add(glow1);
  const glow2 = new T.Mesh(new T.SphereGeometry(3.4, 24, 16), add(0xff3a10, 0.2)); glow2.userData.noOutline = true; ast.add(glow2);
  const trail = new T.Group(); ast.add(trail);
  for (let i = 0; i < 4; i++) { const c = new T.Mesh(new T.ConeGeometry(2.6 - i * 0.45, 22 - i * 3, 20, 1, true), add([0xff4a10, 0xff8a20, 0xffc040, 0xfff0a0][i], 0.42 - i * 0.06)); c.position.y = (22 - i * 3) / 2 - 0.4; c.userData.noOutline = true; trail.add(c); }
  const sparks = []; for (let i = 0; i < 40; i++) { const s = new T.Mesh(new T.SphereGeometry(0.18, 6, 4), add(0xffb040, 0.9)); s.userData.noOutline = true; scene.add(s); sparks.push(s); }
  const IMP = new T.Vector3(4, 0, -30), FROM = new T.Vector3(-62, 52, -55);
  // impacto: destello, onda, domo de polvo, cráter
  const flash = new T.Mesh(new T.SphereGeometry(1, 32, 16), add(0xfff2c0, 1)); flash.position.copy(IMP); flash.userData.noOutline = true; scene.add(flash);
  const fire = new T.Mesh(new T.SphereGeometry(1, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), add(0xff5a14, 0.8)); fire.position.copy(IMP); fire.userData.noOutline = true; scene.add(fire);
  const dust = new T.Group(); dust.position.copy(IMP); scene.add(dust);
  { const r = rnd(41); for (let i = 0; i < 26; i++) { const th = r() * Math.PI * 2, ph = r() * 1.2, rr = 0.55 + r() * 0.4;
      const m = new T.Mesh(new T.IcosahedronGeometry(0.28 + r() * 0.2, 1), toon([0x8a7262, 0x9a8070, 0x6e5a50, 0xb08a6a][i % 4]));
      m.position.set(Math.cos(th) * Math.cos(ph) * rr, 0.1 + Math.sin(ph) * rr * 0.9, Math.sin(th) * Math.cos(ph) * rr); dust.add(m); }
    const stem = new T.Mesh(new T.CylinderGeometry(0.22, 0.4, 1.4, 12), toon(0x7a6050)); stem.position.y = 0.6; dust.add(stem);
    for (let i = 0; i < 9; i++) { const th = i / 9 * Math.PI * 2; const m = new T.Mesh(new T.IcosahedronGeometry(0.3, 1), toon(0x8a6a58)); m.position.set(Math.cos(th) * 0.5, 1.4 + 0.1 * Math.sin(i * 3), Math.sin(th) * 0.5); dust.add(m); }
    const cap = new T.Mesh(new T.IcosahedronGeometry(0.55, 1), toon(0x9a7a66)); cap.position.y = 1.5; dust.add(cap); }
  const ring = new T.Mesh(new T.TorusGeometry(1, 0.06, 8, 80), add(0xfff0d0, 0.9)); ring.rotation.x = Math.PI / 2; ring.position.copy(IMP).add(new T.Vector3(0, 0.3, 0)); ring.userData.noOutline = true; scene.add(ring);
  const ring2 = ring.clone(); ring2.material = add(0xff8a30, 0.8); scene.add(ring2);
  // segunda roca que pasa de largo (cierre)
  const ast2 = new T.Group(); scene.add(ast2); ast2.add(rock(1.2, 2, 11, 0x7a6a60));
  { const c = new T.Mesh(new T.ConeGeometry(0.7, 9, 14, 1, true), add(0xa0e8ff, 0.3)); c.position.y = 4.4; c.userData.noOutline = true; ast2.add(c); }

  // ---------- B: espacio (x = 200)
  const BX = 200, B = new T.Vector3(BX, 0, 0);
  { const c = document.createElement('canvas'); c.width = 2048; c.height = 1024; const x = c.getContext('2d'); x.fillStyle = '#03030a'; x.fillRect(0, 0, 2048, 1024);
    const r = rnd(99);
    const neb = x.createRadialGradient(1400, 420, 10, 1400, 420, 520); neb.addColorStop(0, 'rgba(90,40,140,0.55)'); neb.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = neb; x.fillRect(0, 0, 2048, 1024);
    const neb2 = x.createRadialGradient(500, 700, 10, 500, 700, 420); neb2.addColorStop(0, 'rgba(20,90,120,0.45)'); neb2.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = neb2; x.fillRect(0, 0, 2048, 1024);
    for (let i = 0; i < 2600; i++) { const b = r(); x.fillStyle = `rgba(255,${230 + r() * 25},${210 + r() * 45},${0.3 + b * 0.7})`; const s = b > 0.97 ? 3 : b > 0.85 ? 2 : 1; x.fillRect(r() * 2048, r() * 1024, s, s); }
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace;
    const sp = new T.Mesh(new T.SphereGeometry(70, 48, 24), new T.MeshBasicMaterial({ map: t, side: T.BackSide })); sp.position.copy(B); sp.userData.noOutline = true; scene.add(sp); }
  const sunB = new T.DirectionalLight(0xfff4e8, 2.6); sunB.position.set(BX - 20, 10, 14); sunB.target.position.copy(B); scene.add(sunB); scene.add(sunB.target);
  const didy = rock(3, 3, 21, 0xa89a8c); didy.position.copy(B); scene.add(didy);
  const dimoG = new T.Group(); dimoG.position.copy(B); scene.add(dimoG);
  const dimo = rock(0.75, 2, 33, 0x9a8a7a); dimoG.add(dimo);
  const crater = new T.Mesh(new T.CircleGeometry(0.42, 20), new T.MeshBasicMaterial({ color: 0x2a2018, transparent: true, opacity: 0 })); crater.userData.noOutline = true; dimo.add(crater);
  const ORB0 = 7.0, ORB1 = 5.9;
  const orbOld = new T.Mesh(new T.TorusGeometry(ORB0, 0.035, 6, 160), new T.MeshBasicMaterial({ color: 0xff7a5a, transparent: true, opacity: 0.85 })); orbOld.rotation.x = Math.PI / 2; orbOld.position.copy(B); orbOld.userData.noOutline = true; scene.add(orbOld);
  const orbNew = new T.Mesh(new T.TorusGeometry(ORB1, 0.05, 6, 160), new T.MeshBasicMaterial({ color: 0x40f0d8, transparent: true, opacity: 0 })); orbNew.rotation.x = Math.PI / 2; orbNew.position.copy(B); orbNew.userData.noOutline = true; scene.add(orbNew);
  function probe(bodyCol, panelCol, panelLen) {
    const g = new T.Group();
    const b = new T.Mesh(new T.BoxGeometry(0.6, 0.6, 0.6), toon(bodyCol)); g.add(b);
    const foil = new T.Mesh(new T.BoxGeometry(0.62, 0.2, 0.62), toon(0xd4a030)); foil.position.y = -0.2; g.add(foil);
    for (const s of [-1, 1]) { const arm = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 0.4, 6), toon(0xcccccc)); arm.rotation.z = Math.PI / 2; arm.position.x = s * 0.5; g.add(arm);
      const pnl = new T.Mesh(new T.BoxGeometry(panelLen, 0.04, 0.5), toon(panelCol)); pnl.position.x = s * (0.7 + panelLen / 2); g.add(pnl);
      for (let k = 1; k < 4; k++) { const ln = new T.Mesh(new T.BoxGeometry(0.02, 0.05, 0.5), toon(0x9ab0d0)); ln.position.x = s * (0.7 + panelLen * k / 4); g.add(ln); } }
    const dish = new T.Mesh(new T.SphereGeometry(0.28, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2.4), toon(0xeeeeee, { side: T.DoubleSide })); dish.rotation.x = Math.PI; dish.position.z = 0; dish.position.y = 0.42; dish.rotation.set(-Math.PI / 2, 0, 0); dish.position.set(0, 0, -0.35); g.add(dish);
    scene.add(g); return g;
  }
  const dart = probe(0xd8d8d8, 0x2a4a9a, 1.8);
  const hera = probe(0xe0b040, 0x26407a, 1.3);
  const lens = new T.Mesh(new T.CylinderGeometry(0.12, 0.14, 0.25, 12), toon(0x222222)); lens.rotation.x = Math.PI / 2; lens.position.z = 0.38; hera.add(lens);
  const heraFlash = new T.Mesh(new T.SphereGeometry(0.4, 12, 8), add(0xffffff, 0)); heraFlash.position.z = 0.55; heraFlash.userData.noOutline = true; hera.add(heraFlash);
  const boomB = new T.Mesh(new T.SphereGeometry(1, 24, 12), add(0xffb060, 0)); boomB.userData.noOutline = true; scene.add(boomB);
  const ejecta = []; { const r = rnd(5); for (let i = 0; i < 60; i++) { const e = new T.Mesh(new T.IcosahedronGeometry(0.05 + r() * 0.08, 0), toon(0xb0a090)); e.userData.v = new T.Vector3(r() - 0.5, r() - 0.5, r() - 0.5).normalize().multiplyScalar(1 + r() * 2.5); e.visible = false; scene.add(e); ejecta.push(e); } }

  // ---------- anchors
  const aAst = new T.Object3D(); ast.add(aAst);
  const aImp = new T.Object3D(); aImp.position.copy(IMP).add(new T.Vector3(0, 2, 0)); scene.add(aImp);
  const aDino = new T.Object3D(); aDino.position.set(-1.5, 4.8, -2.5); scene.add(aDino);
  const aDimo = new T.Object3D(); dimo.add(aDimo);
  const aDidy = new T.Object3D(); aDidy.position.copy(B).add(new T.Vector3(0, 3.2, 0)); scene.add(aDidy);
  const aDart = new T.Object3D(); dart.add(aDart);
  const aHera = new T.Object3D(); hera.add(aHera);
  const aOrb = new T.Object3D(); scene.add(aOrb);

  const cams = P.cam || [[0, 0, 4, 14, 0, 8, -20]];
  function camAt(t) {
    let a = cams[0], b = cams[cams.length - 1];
    if (t < a[0]) b = a; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const cut = b.length > 7 && b[7] === 'cut';
    const u = cut ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), Lr = (i) => a[i] + (b[i] - a[i]) * u;
    cam.position.set(Lr(1), Lr(2), Lr(3)); cam.lookAt(Lr(4), Lr(5), Lr(6));
  }
  scene.traverse((o) => { if (o.isMesh && (o.userData.noOutline || (o.material && o.material.blending === T.AdditiveBlending))) { o.material.userData.outlineParameters = { visible: false }; if (o.material.blending === T.AdditiveBlending) o.material.side = T.DoubleSide; } });
  let lastDark = -1;
  return {
    anchors: { asteroide: aAst, impacto: aImp, dino: aDino, dimorphos: aDimo, didymos: aDidy, dart: aDart, hera: aHera, orbita: aOrb },
    seek(t) {
      // --- caída
      const [f0, f1] = P.fall; const u = cl((t - f0) / (f1 - f0)); const uu = u * u * (0.35 + 0.65 * u);
      const pos = FROM.clone().lerp(IMP, uu); const dir = IMP.clone().sub(FROM).normalize();
      ast.visible = t < f1; ast.position.copy(pos); ast.scale.setScalar(2.6 - 1.2 * u); ast.quaternion.setFromUnitVectors(new T.Vector3(0, -1, 0), dir);
      astRock.rotation.set(t * 0.7, t * 1.1, 0);
      const fl = 0.85 + 0.15 * Math.sin(t * 31) * Math.sin(t * 17);
      trail.scale.set(fl, 0.8 + 0.4 * u, fl); glow1.scale.setScalar(1 + 0.08 * Math.sin(t * 23));
      sparks.forEach((s, i) => { const ph = (t * 1.6 + i / sparks.length) % 1; s.visible = t < f1 && t > f0; s.position.copy(pos).addScaledVector(dir, -ph * 18).add(new T.Vector3(Math.sin(i * 7.1) * ph * 3, Math.cos(i * 3.3) * ph * 2, Math.sin(i * 5.7) * ph * 3)); s.scale.setScalar(1 - ph); });
      fireL.position.copy(pos); fireL.intensity = t < f1 ? 60 * u : 0;
      // --- impacto
      const e = t - f1;
      flash.visible = e > 0 && e < 1.6; if (flash.visible) { flash.scale.setScalar(2 + 22 * Math.pow(cl(e / 0.5), 0.5)); flash.material.opacity = 0.9 * (1 - cl(e / 1.0)); }
      fire.visible = e > 0; if (e > 0) { fire.scale.setScalar(3 + 13 * (1 - Math.exp(-e * 1.4))); fire.material.opacity = 0.85 * Math.exp(-e * 0.6); }
      dust.visible = e > 0.3; if (dust.visible) { const s = 2 + 17 * (1 - Math.exp(-(e - 0.3) * 0.45)); dust.scale.set(s, s * (0.6 + 0.4 * cl((e - 0.3) / 3)), s); }
      ring.visible = ring2.visible = e > 0 && e < 6; if (ring.visible) { ring.scale.setScalar(2 + e * 18); ring.material.opacity = 0.9 * (1 - e / 6); ring2.scale.setScalar(1 + e * 11); ring2.material.opacity = 0.8 * (1 - e / 6); }
      if (e > 0) fireL.position.copy(IMP).add(new T.Vector3(0, 6, 0)), fireL.intensity = 150 * Math.exp(-e * 0.5);
      // árboles y dino se sacuden con la onda (sin moverse de lugar)
      const shake = e > 0 ? Math.exp(-e * 0.8) : 0;
      trees.forEach((tr, i) => { tr.rotation.z = shake * 0.25 * Math.sin(t * 18 + i); });
      dino.userData.neck.rotation.z = 0.15 * Math.sin(t * 0.8) + (t < f1 ? 0.25 * cl(u * 1.5) : 0.25);
      // --- cielo oscuro y amanecer
      const dk = cl((t - P.dark[0]) / (P.dark[1] - P.dark[0])) * (1 - cl((t - P.dawn[0]) / (P.dawn[1] - P.dawn[0])));
      const dq = Math.round(dk * 40) / 40; if (dq !== lastDark) { paintSky(dq); skyT.needsUpdate = true; lastDark = dq; }
      sun.intensity = 2.4 * (1 - 0.85 * dk); hemi.intensity = 1.3 * (1 - 0.6 * dk);
      // --- B: Didymos y Dimorphos
      const [d0, dH] = P.dart; const hit = t >= dH;
      didy.rotation.y = t * 0.25;
      const rad = hit ? lerp(ORB0, ORB1, ease(cl((t - dH - 0.6) / 2.2))) : ORB0;
      const ang = 0.4 * t + 0.4;
      // ajusta la fase para que Dimorphos esté frente a la cámara al momento del choque
      const angH = Math.PI * 0.5 - 0.35, a = ang - (0.4 * dH + 0.4) + angH;
      dimo.position.set(Math.cos(a) * rad, 0.1 * Math.sin(a), Math.sin(a) * rad); dimo.rotation.y = -a + Math.PI / 2;
      crater.position.set(0, 0, 0.7); crater.material.opacity = hit ? 0.9 : 0;
      orbOld.material.opacity = hit ? 0.85 * (1 - 0.5 * cl((t - dH - 2) / 1)) : 0.85;
      orbNew.material.opacity = hit ? 0.95 * cl((t - dH - 0.6) / 1.2) : 0;
      aOrb.position.copy(B).add(new T.Vector3(-ORB1 * 0.72, 0, ORB1 * 0.72));
      const dimoW = dimo.getWorldPosition(new T.Vector3());
      // DART: viene desde la cámara hacia Dimorphos
      const dStart = dimoW.clone().add(new T.Vector3(-16, 5, 9));
      const ud = cl((t - d0) / (dH - d0)); dart.visible = t >= d0 - 0.5 && !hit;
      dart.position.copy(dStart.lerp(dimoW, ud)); dart.lookAt(dimoW); dart.rotateY(Math.PI);
      const eb = t - dH; boomB.visible = eb > 0 && eb < 1.2; if (boomB.visible) { boomB.position.copy(dimoW); boomB.scale.setScalar(0.4 + 2.0 * Math.sqrt(eb / 1.2)); boomB.material.opacity = 1 - eb / 1.2; }
      ejecta.forEach((o) => { o.visible = eb > 0 && eb < 7; if (o.visible) o.position.copy(dimoW).addScaledVector(o.userData.v, eb * 1.3).add(new T.Vector3(0, 0, 0.6)); });
      // Hera: llega y saca fotos
      const [h0, h1] = P.hera; const uh = ease(cl((t - h0) / (h1 - h0)));
      hera.visible = t >= h0 - 0.2;
      const rh = dimoW.clone().sub(B).setY(0).normalize(), th = new T.Vector3(-rh.z, 0, rh.x), UP = new T.Vector3(0, 1, 0);
      const fr = (o) => dimoW.clone().addScaledVector(rh, o[0]).addScaledVector(UP, o[1]).addScaledVector(th, o[2]);
      const hEnd = fr([2.6, 1.0, -0.3]); hera.scale.setScalar(0.5);
      hera.position.copy(fr([10, 4, 5]).lerp(hEnd, uh)); hera.lookAt(dimoW);
      let fk = 0; for (const s of P.shots) { const q = t - s; if (q > 0 && q < 0.35) fk = Math.max(fk, 1 - q / 0.35); }
      heraFlash.material.opacity = fk; heraFlash.scale.setScalar(1 + 3 * fk);
      // --- roca que pasa de largo (cierre)
      const [p0, p1] = P.pass; const up = cl((t - p0) / (p1 - p0)); ast2.visible = t > p0 && t < p1;
      ast2.position.set(lerp(-45, 45, up), lerp(30, 22, up), -40); ast2.scale.setScalar(2.2); ast2.rotation.z = Math.PI / 2 + 0.2;
      const after = t >= P.dawn[0]; if (after) { fire.visible = dust.visible = ring.visible = ring2.visible = flash.visible = false; }
      camAt(t);
      if (t < f1 + 0.3 && P.track) { const k = cl((t - f0) / (f1 - f0)); cam.lookAt(pos.clone().lerp(IMP, 0.3 + 0.7 * k * k * k * k)); }
      const F = P.follow; if (F && t >= F[0] && t < F[1]) { const k = ease(cl((t - F[0]) / (F[1] - F[0]))); const o0 = F[2], o1 = F[3];
        cam.position.copy(fr([lerp(o0[0], o1[0], k), lerp(o0[1], o1[1], k), lerp(o0[2], o1[2], k)])); cam.lookAt(dimoW.clone().add(new T.Vector3(0.6, 0.3, 0))); }
    } };
}
