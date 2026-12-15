// Hidrovía Paraguay-Paraná de juguete: río marrón ancho con un CONVOY de 20 barcazas (4×5) con soja empujado por un remolcador,
// ruta en la orilla con una fila de camiones que aparecen uno por uno (comparación), silos y puerto, árboles.
// + (lejos, en x = DX) vista EN CORTE del río: el fondo de arena sube con el sedimento, una barcaza se encalla y una draga
//   con su brazo de succión baja el fondo de nuevo (el barro sube por el tubo y sale por la cañería a la orilla).
// params (segundos): bargeIn: [a,b] barcazas que aparecen; trucks: [a,b] camiones que aparecen; silt: [a,b] el fondo sube;
//   stuck: t (la barcaza se encalla); dredge: [a,b] la draga baja el fondo; free: t (la barcaza sigue); dusk: [a,b] atardecer;
//   cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ bargeIn: [0.2, 2.5], trucks: [1, 4], silt: [0, 3], stuck: 4, dredge: [6, 12], free: 13, dusk: [1e9, 1e9], cam: null }, p);
  // cielo que puede pasar a atardecer
  function skyTex(top, bot) {
    const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, top); g.addColorStop(1, bot); x.fillStyle = g; x.fillRect(0, 0, 4, 256);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
  }
  const SKY_DAY = skyTex('#5aa9e6', '#f4e7c8'), SKY_DUSK = skyTex('#3a2f6b', '#ff9e5e');
  scene.background = SKY_DAY;
  const hemi = new T.HemisphereLight(0xd6ecff, 0x8a7a4a, 1.3); scene.add(hemi);
  const sun = new T.DirectionalLight(0xfff1d6, 2.5); sun.position.set(-14, 22, 10); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048); const sc = sun.shadow.camera; sc.left = sc.bottom = -30; sc.right = sc.top = 30; sc.far = 90; sun.shadow.bias = -0.0008;
  scene.add(sun); scene.add(sun.target);
  cam.fov = 58; cam.far = 600; cam.updateProjectionMatrix();
  const toon = (c, o) => K.toon(T, c, o);
  const noOL = (m) => { m.userData.outlineParameters = { visible: false }; return m; };
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u));

  // ------------------------------------------------------------------ RÍO (a lo largo de x)
  const RW = 9;                      // medio ancho del río
  const waterTex = (() => {
    const c = document.createElement('canvas'); c.width = 256; c.height = 256; const x = c.getContext('2d');
    x.fillStyle = '#9a774c'; x.fillRect(0, 0, 256, 256); const r = rnd(7);
    for (let i = 0; i < 120; i++) { x.strokeStyle = r() < 0.5 ? 'rgba(255,235,200,0.13)' : 'rgba(90,60,30,0.12)'; x.lineWidth = 1 + r() * 1.5; const y = r() * 256, x0 = r() * 256; x.beginPath(); x.moveTo(x0, y); x.lineTo(x0 + 20 + r() * 50, y + (r() - .5) * 4); x.stroke(); }
    const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(90, 3); t.colorSpace = T.SRGBColorSpace; return t;
  })();
  const waterM = noOL(new T.MeshToonMaterial({ map: waterTex, gradientMap: toon(0xffffff).gradientMap }));
  const water = new T.Mesh(new T.PlaneGeometry(500, RW * 2 + 2), waterM); water.rotation.x = -Math.PI / 2; water.position.set(150, 0, 0); water.receiveShadow = true; scene.add(water);
  const grass = toon(0x6fb84f), grassD = toon(0x5ca543), sand = toon(0xe3cf9a), asphalt = toon(0x4b4b55);
  for (const s of [-1, 1]) {
    const beach = new T.Mesh(new T.BoxGeometry(500, 0.5, 1.6), sand); beach.position.set(150, 0.05, s * (RW + 0.6)); beach.receiveShadow = true; scene.add(beach);
    const bank = new T.Mesh(new T.BoxGeometry(500, 0.8, 40), s > 0 ? grass : grassD); bank.position.set(150, 0.0, s * (RW + 1.4 + 20)); bank.receiveShadow = true; scene.add(bank);
  }
  // ruta con camiones (orilla derecha, z > 0)
  const RZ = RW + 4.2;
  const road = new T.Mesh(new T.PlaneGeometry(500, 2.4), asphalt); road.rotation.x = -Math.PI / 2; road.position.set(150, 0.41, RZ); road.receiveShadow = true; scene.add(road);
  const lineM = new T.MeshBasicMaterial({ color: 0xf6d65a });
  for (let x = -40; x < 300; x += 2.2) { const l = new T.Mesh(new T.PlaneGeometry(1.1, 0.1), lineM); l.rotation.x = -Math.PI / 2; l.position.set(x, 0.42, RZ); scene.add(l); }
  // árboles en las dos orillas (detrás de la ruta y del otro lado)
  const r0 = rnd(11);
  for (let i = 0; i < 70; i++) { const x = -30 + i * 4.3 + r0() * 2; const tr = K.tree(T, x, RZ + 3 + r0() * 6, 0.9 + r0() * 0.6, 30 + i); tr.position.y = 0.4; scene.add(tr); }
  for (let i = 0; i < 70; i++) { const x = -30 + i * 4.3 + r0() * 2; const tr = K.tree(T, x, -(RW + 3 + r0() * 8), 1.0 + r0() * 0.7, 140 + i); tr.position.y = 0.4; scene.add(tr); }
  // campos de soja (franjas) en la orilla izquierda, más lejos
  for (let i = 0; i < 14; i++) { const f = new T.Mesh(new T.PlaneGeometry(14, 6), toon(i % 2 ? 0x9fcf4a : 0xc9d65a)); f.rotation.x = -Math.PI / 2; f.position.set(-20 + i * 16, 0.41, -(RW + 15)); scene.add(f); }
  // puerto con silos (orilla izquierda, adelante)
  const PX = 58;
  { const dock = new T.Mesh(new T.BoxGeometry(14, 0.9, 3.5), toon(0xcfc6b4)); dock.position.set(PX, 0.2, -(RW + 0.2)); dock.castShadow = dock.receiveShadow = true; scene.add(dock);
    for (let i = 0; i < 5; i++) { const s = new T.Mesh(new T.CylinderGeometry(1.2, 1.2, 6, 20), toon(0xdfe3e8)); s.position.set(PX - 5 + i * 2.6, 3.4, -(RW + 4.6)); s.castShadow = true; scene.add(s);
      const c = new T.Mesh(new T.ConeGeometry(1.25, 0.9, 20), toon(0xb8c0c8)); c.position.set(PX - 5 + i * 2.6, 6.85, -(RW + 4.6)); scene.add(c); }
    const tower = new T.Mesh(new T.BoxGeometry(1.4, 9, 1.4), toon(0xe0613f)); tower.position.set(PX + 7.5, 4.9, -(RW + 4)); tower.castShadow = true; scene.add(tower);
    const arm = new T.Mesh(new T.BoxGeometry(0.35, 0.35, 5), toon(0xe0613f)); arm.position.set(PX + 7.5, 8.6, -(RW + 1.6)); arm.rotation.x = -0.35; scene.add(arm); }

  // ------------------------------------------------------------------ CONVOY: 4 × 5 barcazas + remolcador de empuje
  const convoy = new T.Group(); scene.add(convoy);
  const BL = 4.0, BWd = 1.0, BH = 0.55, GAP = 0.06;
  const hullM = toon(0x2f4f6f), hullR = toon(0xb5432f), rimM = toon(0xe8e2d4), soyM = toon(0xe6c25a), soyD = toon(0xd3a843);
  const barges = [];
  for (let ix = 0; ix < 5; ix++) for (let iz = 0; iz < 4; iz++) {
    const g = new T.Group();
    const h = new T.Mesh(new T.BoxGeometry(BL, BH, BWd), (ix + iz) % 3 === 0 ? hullR : hullM); h.position.y = BH / 2 - 0.12; h.castShadow = h.receiveShadow = true; g.add(h);
    const rim = new T.Mesh(new T.BoxGeometry(BL, 0.06, BWd + 0.02), toon(0x1d2a38)); rim.position.y = BH - 0.12 + 0.02; g.add(rim);
    const bed = new T.Mesh(new T.BoxGeometry(BL - 0.25, 0.05, BWd - 0.18), (ix + iz) % 2 ? soyM : soyD); bed.position.y = BH - 0.12 + 0.03; g.add(bed);
    // carga de soja: montículo
    const pile = new T.Mesh(new T.CylinderGeometry(0.01, 0.45, 0.42, 4, 1), (ix + iz) % 2 ? soyM : soyD); pile.rotation.y = Math.PI / 4; pile.scale.set(BL * 0.62, 1, 1.4 * BWd); pile.position.y = BH - 0.12 + 0.2; pile.castShadow = true; g.add(pile);
    g.position.set(ix * (BL + GAP) + BL / 2, 0, (iz - 1.5) * (BWd + GAP)); convoy.add(g);
    barges.push({ g, order: ix * 4 + iz, home: g.position.clone() });
  }
  // remolcador de empuje (detrás, x < 0)
  const tug = new T.Group(); convoy.add(tug);
  { const wh = toon(0xf4f2ec), red = toon(0xc9372c), dark = toon(0x262a33), glass = toon(0x2f5c86);
    const hull = new T.Mesh(new T.BoxGeometry(3.0, 0.6, 3.0), red); hull.position.set(-1.6, 0.05, 0); hull.castShadow = true; tug.add(hull);
    const d1 = new T.Mesh(new T.BoxGeometry(2.4, 0.6, 2.4), wh); d1.position.set(-1.8, 0.65, 0); d1.castShadow = true; tug.add(d1);
    const d2 = new T.Mesh(new T.BoxGeometry(1.9, 0.55, 2.0), wh); d2.position.set(-1.9, 1.22, 0); d2.castShadow = true; tug.add(d2);
    const d3 = new T.Mesh(new T.BoxGeometry(1.5, 0.6, 2.3), wh); d3.position.set(-1.7, 1.8, 0); d3.castShadow = true; tug.add(d3);
    const win = new T.Mesh(new T.BoxGeometry(1.52, 0.22, 2.32), glass); win.position.set(-1.7, 1.86, 0); tug.add(win);
    const roof = new T.Mesh(new T.BoxGeometry(1.7, 0.08, 2.5), dark); roof.position.set(-1.7, 2.13, 0); tug.add(roof);
    for (const z of [-0.6, 0.6]) { const st = new T.Mesh(new T.CylinderGeometry(0.13, 0.15, 0.9, 10), toon(0xf2c230)); st.position.set(-2.5, 1.75, z); tug.add(st); }
    const push = new T.Mesh(new T.BoxGeometry(0.25, 0.7, 3.1), dark); push.position.set(-0.08, 0.15, 0); tug.add(push);
    const fl = new T.Mesh(new T.BoxGeometry(0.02, 0.35, 0.55), toon(0x4aa0e0)); fl.position.set(-3.2, 2.5, 0); tug.add(fl);
    const pole = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 0.9, 6), dark); pole.position.set(-3.2, 2.3, 0.3); tug.add(pole); }
  // estela (espuma blanca detrás)
  const foamM = noOL(new T.MeshBasicMaterial({ color: 0xfff6e6, transparent: true, opacity: 0.75, depthWrite: false }));
  const foams = [];
  for (let i = 0; i < 26; i++) { const f = new T.Mesh(new T.PlaneGeometry(0.9, 0.35), foamM.clone()); f.rotation.x = -Math.PI / 2; f.position.y = 0.03; noOL(f.material); scene.add(f); foams.push(f); }
  const CONVOY_V = 1.2;   // unidades/s
  const aBow = new T.Object3D(); aBow.position.set(5 * (BL + GAP), 0.6, 0); convoy.add(aBow);
  const aMid = new T.Object3D(); aMid.position.set(2.5 * (BL + GAP), 0.6, 0); convoy.add(aMid);
  const aTug = new T.Object3D(); aTug.position.set(-1.7, 2.4, 0); convoy.add(aTug);
  const aB1 = new T.Object3D(); aB1.position.set(BL / 2, 0.5, (2 - 1.5) * (BWd + GAP)); convoy.add(aB1);

  // ------------------------------------------------------------------ CAMIONES en la ruta
  const trucks = []; const NT = 44; const TCOL = [0xe85d3a, 0x2f7fd0, 0xf2c230, 0x3fae6a, 0xe8e4da, 0x8a5ad0];
  for (let i = 0; i < NT; i++) {
    const g = new T.Group();
    const cab = new T.Mesh(new T.BoxGeometry(0.55, 0.6, 0.62), toon(TCOL[i % TCOL.length])); cab.position.set(0.95, 0.38, 0); cab.castShadow = true; g.add(cab);
    const gl = new T.Mesh(new T.BoxGeometry(0.2, 0.22, 0.6), toon(0x2f5c86)); gl.position.set(1.15, 0.5, 0); g.add(gl);
    const tr = new T.Mesh(new T.BoxGeometry(1.6, 0.6, 0.66), toon(i % 3 ? 0xece6d8 : 0xd8cfb8)); tr.position.set(-0.15, 0.42, 0); tr.castShadow = true; g.add(tr);
    for (const x of [-0.7, 0.1, 0.95]) for (const z of [-0.3, 0.3]) { const w = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.08, 10), toon(0x1e1e24)); w.rotation.x = Math.PI / 2; w.position.set(x, 0.12, z); g.add(w); }
    g.position.set(0, 0.41, RZ - 0.55); scene.add(g); trucks.push(g);
  }
  const aTruck = new T.Object3D(); scene.add(aTruck);

  // ------------------------------------------------------------------ CORTE DEL RÍO (x = DX): fondo, sedimento, barcaza que se encalla y draga
  const DX = 1000, B0 = -3.2;           // B0 = fondo dragado (profundo)
  const cut = new T.Group(); cut.position.set(DX, 0, 0); scene.add(cut);
  const earth = toon(0x8a5a36), earthD = toon(0x6e4529), sandC = toon(0xf0cf86);
  const back = new T.Mesh(new T.BoxGeometry(80, 10, 20), earthD); back.position.set(0, -5 - 0.4, -14.6); cut.add(back);
  const farBank = new T.Mesh(new T.BoxGeometry(80, 1.2, 20), grass); farBank.position.set(0, 0.2, -14.5); cut.add(farBank);
  for (let i = 0; i < 16; i++) { const tr = K.tree(T, -36 + i * 4.8, -8.5 - (i % 3) * 1.5, 1.1, 300 + i); tr.position.y = 0.8; cut.add(tr); }
  const cutBed = new T.Mesh(new T.BoxGeometry(80, 3, 9), earth); cutBed.position.set(0, B0 - 1.6, 0); cut.add(cutBed);
  // columnas de sedimento
  const NC = 40, CW = 1.0; const cols = [];
  for (let i = 0; i < NC; i++) { const c = new T.Mesh(new T.BoxGeometry(CW, 1, 8.8), i % 2 ? sandC : toon(0xe2bb72)); c.position.set(-20 + i * CW + CW / 2, B0, 0); c.receiveShadow = true; cut.add(c); cols.push(c); }
  const cwater = new T.Mesh(new T.BoxGeometry(80, -B0, 8.9), noOL(toon(0x6fb6d8, { transparent: true, opacity: 0.26, depthWrite: false }))); cwater.position.set(0, B0 / 2, 0); cut.add(cwater);
  const csurf = new T.Mesh(new T.PlaneGeometry(80, 9), noOL(new T.MeshToonMaterial({ map: waterTex, gradientMap: toon(0xffffff).gradientMap, transparent: true, opacity: 0.55, depthWrite: false })));
  csurf.rotation.x = -Math.PI / 2; csurf.position.y = 0.005; cut.add(csurf);
  // barcaza suelta + remolcador chico (en corte)
  const cb = new T.Group(); cut.add(cb);
  { const h = new T.Mesh(new T.BoxGeometry(4.5, 1.5, 1.6), hullR); h.position.y = -0.4; h.castShadow = true; cb.add(h);
    const pile = new T.Mesh(new T.CylinderGeometry(0.01, 0.6, 0.6, 4, 1), soyM); pile.rotation.y = Math.PI / 4; pile.scale.set(3.0, 1, 1.7); pile.position.y = 0.6; cb.add(pile);
    const t = new T.Mesh(new T.BoxGeometry(1.6, 1.3, 1.6), toon(0xf4f2ec)); t.position.set(-3.1, 0.2, 0); cb.add(t);
    const tw = new T.Mesh(new T.BoxGeometry(1.0, 0.6, 1.4), toon(0xf4f2ec)); tw.position.set(-3.2, 1.1, 0); cb.add(tw);
    const tg = new T.Mesh(new T.BoxGeometry(1.02, 0.22, 1.42), toon(0x2f5c86)); tg.position.set(-3.2, 1.15, 0); cb.add(tg);
    const th = new T.Mesh(new T.BoxGeometry(1.8, 1.0, 1.7), toon(0xc9372c)); th.position.set(-3.1, -0.55, 0); cb.add(th); }
  const KEEL = -1.15;   // profundidad del casco (calado) en el corte
  // draga (hopper) con brazo de succión
  const dr = new T.Group(); cut.add(dr);
  const ARM = new T.Group(); dr.add(ARM);
  { const y = toon(0xf2b632), wh = toon(0xf4f2ec), dk = toon(0x2a2e38);
    const h = new T.Mesh(new T.BoxGeometry(6.5, 1.6, 2.2), toon(0x3d6f9e)); h.position.y = -0.3; h.castShadow = true; dr.add(h);
    const top = new T.Mesh(new T.BoxGeometry(6.5, 0.3, 2.3), y); top.position.y = 0.6; dr.add(top);
    const hop = new T.Mesh(new T.BoxGeometry(3.4, 0.2, 1.6), toon(0x6e4529)); hop.position.set(0.4, 0.78, 0); dr.add(hop);
    const br = new T.Mesh(new T.BoxGeometry(1.4, 1.5, 1.8), wh); br.position.set(-2.4, 1.5, 0); br.castShadow = true; dr.add(br);
    const bg = new T.Mesh(new T.BoxGeometry(1.42, 0.3, 1.82), toon(0x2f5c86)); bg.position.set(-2.4, 1.85, 0); dr.add(bg);
    const cr = new T.Mesh(new T.BoxGeometry(0.25, 2.2, 0.25), y); cr.position.set(2.6, 1.8, 0); dr.add(cr);
    const pipe = new T.Mesh(new T.CylinderGeometry(0.16, 0.16, 4.2, 10), dk); pipe.rotation.z = Math.PI / 2; pipe.position.set(1.2, 1.15, 0.0); dr.add(pipe);
    // brazo de succión: pivota en la popa del casco y baja al fondo
    ARM.position.set(-1.0, -0.6, 1.25);
    const a1 = new T.Mesh(new T.CylinderGeometry(0.18, 0.18, 4.6, 10), dk); a1.position.set(0, -2.3, 0); ARM.add(a1);
    const head = new T.Mesh(new T.BoxGeometry(0.9, 0.45, 0.9), y); head.position.set(0, -4.65, 0); ARM.add(head); }
  const aHead = new T.Object3D(); aHead.position.set(0, -4.7, 0); ARM.add(aHead);
  // partículas: barro que sube por el brazo y sale por la cañería; sedimento que llega con la corriente
  const mudM = noOL(new T.MeshBasicMaterial({ color: 0x6b4423 }));
  const mud = []; for (let i = 0; i < 60; i++) { const m = new T.Mesh(new T.SphereGeometry(0.09, 6, 5), mudM); m.visible = false; cut.add(m); mud.push(m); }
  const sedM = noOL(new T.MeshBasicMaterial({ color: 0xe0c487 }));
  const sed = []; for (let i = 0; i < 70; i++) { const m = new T.Mesh(new T.SphereGeometry(0.07, 6, 5), sedM); m.visible = false; cut.add(m); sed.push(m); }
  // chorro de la cañería hacia la orilla (arco)
  const jetM = noOL(new T.MeshBasicMaterial({ color: 0x8a5a36 }));
  const jet = []; for (let i = 0; i < 40; i++) { const m = new T.Mesh(new T.SphereGeometry(0.12, 6, 5), jetM); m.visible = false; cut.add(m); jet.push(m); }
  // anchors del corte
  const aBottom = new T.Object3D(); cut.add(aBottom);
  const aKeel = new T.Object3D(); aKeel.position.set(0.8, KEEL, 0.9); cb.add(aKeel);
  const aDr = new T.Object3D(); aDr.position.set(0, 2.4, 0); dr.add(aDr);
  const aSurf = new T.Object3D(); cut.add(aSurf);

  // perfil del fondo en el corte: altura (y) de la columna i en el tiempo t
  const SILT_MAX = 2.3;                               // cuánto sube el fondo (unidades)
  const bump = (i) => Math.exp(-(((i - 22) / 9) ** 2)); // montículo centrado
  function bedY(i, t, drX) {
    let s = SILT_MAX * bump(i) * ease((t - P.silt[0]) / (P.silt[1] - P.silt[0]));
    const du = (t - P.dredge[0]) / (P.dredge[1] - P.dredge[0]);
    if (du > 0) { const cx = -20 + i * CW + CW / 2; const passed = cl((cx - drX + 1.5) / 3); s *= 1 - passed; }
    return B0 + s;
  }
  const cams = P.cam || [[0, -14, 6, 8, 8, 0, 0]];
  function camAt(t) {
    let a = cams[0], b = cams[cams.length - 1];
    if (t < a[0]) b = a; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const cut_ = b.length > 7 && b[7] === 'cut';
    const u = cut_ ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), Lr = (i) => a[i] + (b[i] - a[i]) * u;
    cam.position.set(Lr(1), Lr(2), Lr(3)); cam.lookAt(Lr(4), Lr(5), Lr(6));
    return [Lr(4), Lr(5), Lr(6)];
  }
  return {
    outline: 0.004,
    anchors: { proa: aBow, convoy: aMid, remolcador: aTug, barcaza: aB1, camion: aTruck, fondo: aBottom, casco: aKeel, draga: aDr, cabezal: aHead, superficie: aSurf },
    seek(t) {
      // cielo / luz
      const dk = ease((t - P.dusk[0]) / (P.dusk[1] - P.dusk[0]));
      scene.background = dk > 0.5 ? SKY_DUSK : SKY_DAY;
      sun.color.setRGB(1, 0.95 - 0.25 * dk, 0.84 - 0.4 * dk); sun.intensity = 2.5 - 0.6 * dk; hemi.intensity = 1.3 - 0.35 * dk;
      // convoy
      const cx0 = CONVOY_V * t;
      convoy.position.set(cx0, 0.02 * Math.sin(t * 1.6), 0); convoy.rotation.x = 0.004 * Math.sin(t * 1.3);
      barges.forEach(({ g, order, home }) => { const u = (P.bargeIn[1] - P.bargeIn[0]); const k = cl((t - P.bargeIn[0] - order / 20 * u) / 0.35);
        g.visible = k > 0.01; g.position.set(home.x, home.y + (1 - ease(k)) * 3.5, home.z); g.scale.setScalar(Math.max(0.01, 0.6 + 0.4 * ease(k))); });
      waterTex.offset.x = -t * 0.04;
      foams.forEach((f, i) => { const ph = ((t * 0.9 + i / foams.length) % 1); const side = i % 2 ? 1 : -1;
        f.position.set(cx0 - 3.2 - ph * 9, 0.03, side * (0.8 + ph * 2.4)); f.rotation.z = side * 0.35; f.scale.set(1 + ph * 1.5, 1, 1); f.material.opacity = 0.75 * (1 - ph); });
      // camiones: aparecen uno por uno desde atrás hacia adelante y avanzan con el convoy
      const [ta, tb] = P.trucks;
      trucks.forEach((g, i) => { const k = cl((t - ta - (i / NT) * (tb - ta)) / 0.3);
        g.visible = k > 0.01; g.position.x = cx0 - 4 + i * 2.55; g.position.y = 0.41 + (1 - ease(k)) * 2.5; g.scale.setScalar(Math.max(0.01, ease(k))); });
      const lastK = Math.min(NT - 1, Math.max(0, Math.floor(cl((t - ta) / (tb - ta)) * NT)));
      aTruck.position.set(cx0 - 4 + lastK * 2.55 + 1, 1.3, RZ - 0.55);
      sun.position.set(cx0 - 14, 22, 10); sun.target.position.set(cx0 + 4, 0, 0);
      // ---- corte
      const du = cl((t - P.dredge[0]) / (P.dredge[1] - P.dredge[0]));
      const drX = 12 - 13 * du;                       // la draga avanza de derecha a izquierda (desde aguas abajo)
      const drOn = t >= P.dredge[0] - 2;
      dr.visible = drOn; dr.position.set(t < P.dredge[0] ? 12 + (P.dredge[0] - t) * 4 : drX, 0.15 + 0.03 * Math.sin(t * 2), -2.4);
      const armDown = ease((t - P.dredge[0] + 0.6) / 0.8) * (1 - ease((t - P.dredge[1]) / 0.8));
      let bedUnder = B0;
      for (let i = 0; i < NC; i++) { const y = bedY(i, t, drX); cols[i].scale.y = Math.max(0.01, y - (B0 - 0.6)); cols[i].position.y = (B0 - 0.6) + (y - (B0 - 0.6)) / 2;
        if (Math.abs(-20 + i * CW + CW / 2 - drX) < 0.6) bedUnder = y; }
      // ángulo del brazo para tocar el fondo bajo la draga
      const reach = Math.max(0.5, Math.min(4.6, (0.15 - 0.6) - bedUnder + 0.25));
      const ang = Math.acos(Math.min(1, reach / 4.65));
      ARM.rotation.z = (1 - armDown) * 1.35 + armDown * ang;
      // barcaza: llega, se encalla (sacudón), después sigue cuando el fondo baja
      const bx0 = -16, stopX = -20 + 17 * CW;   // se clava antes del montículo
      let bx;
      if (t < P.stuck) bx = bx0 + (stopX - bx0) * ease(cl((t - (P.stuck - 3.2)) / 3.2));
      else if (t < P.free) bx = stopX;
      else bx = stopX + (t - P.free) * 3.2;
      const jolt = t >= P.stuck && t < P.stuck + 0.8 ? Math.sin((t - P.stuck) * 30) * 0.12 * (1 - (t - P.stuck) / 0.8) : 0;
      cb.position.set(bx + jolt, 0.05 * Math.sin(t * 1.8) + (t >= P.stuck && t < P.free ? 0.06 : 0), 1.6);
      cb.rotation.z = t >= P.stuck && t < P.free ? -0.05 * ease((t - P.stuck) / 0.4) : 0;
      // sedimento que llega con la corriente y se asienta
      const sOn = t > P.silt[0] - 0.2 && t < P.silt[1] + 0.4;
      sed.forEach((m, i) => { const ph = (t * 0.7 + i * 0.6180339) % 1; m.visible = sOn;
        const x0 = -24 + (i * 7.3) % 12; m.position.set(x0 + ph * 22, -0.4 - ph * (1.4 + (i % 5) * 0.25), 2.8 - (i % 7) * 0.5); });
      // barro por el brazo (cuando está abajo) y chorro a la orilla
      const sucking = armDown > 0.9 && du > 0 && du < 1;
      const hw = new T.Vector3(); aHead.getWorldPosition(hw); const dw = new T.Vector3(); dr.getWorldPosition(dw);
      mud.forEach((m, i) => { const ph = (t * 1.6 + i / mud.length) % 1; m.visible = sucking;
        m.position.set(hw.x - DX + (dw.x - DX - 1.0 - (hw.x - DX)) * ph, hw.y + (-0.6 - hw.y) * ph, 1.25 - 2.4 + 0.15 * Math.sin(i)); m.position.z = -2.4 + 1.25; });
      jet.forEach((m, i) => { const ph = (t * 1.1 + i / jet.length) % 1; m.visible = sucking;
        m.position.set(dw.x - DX + 3.3 + ph * 0.6, 1.15 + 2.2 * ph - 2.0 * ph * ph, -2.4 - ph * 10.5); });
      aBottom.position.set(1.5, bedY(23, t, drX), 2.5);
      aSurf.position.set(-12, 0.0, 4.4);
      camAt(t);
    } };
}
