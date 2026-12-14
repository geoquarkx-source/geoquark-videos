// Canal de Panamá de juguete: escalera de 3 esclusas (mar -> lago), barco portacontenedores que sube y baja,
// agua que se va al mar, carga que se reduce (calado) y un valle (río Indio) que se inunda.
// params (segundos): desc: [[a,b], ...] bajadas de la esclusa 1 al mar con chorro; asc: [a,b] subida completa;
//   cargo: [a,b] se van contenedores; lakeDrop: [a,b,dy]; valley: [houses0, flood0, flood1];
//   cam: [[t, px,py,pz, tx,ty,tz], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ desc: [[0.5, 5]], asc: [12, 17], cargo: [30, 33], lakeDrop: [24, 29, 0.35], valley: [36, 38, 43], cam: null, sky: [0x3fb0d0, 0xfbe3ad] }, p);
  K.sky(T, scene, P.sky[0], P.sky[1]); K.lights(T, scene, { sun: [-9, 16, 10], intensity: 2.6, sky: 0xcfefff, ground: 0x7aa860 });
  cam.fov = 55; cam.updateProjectionMatrix();
  const toon = (c, o) => K.toon(T, c, o);
  const L = [0, 0.95, 1.9, 2.85];            // niveles: mar, esclusa 1, 2, lago
  const X = [-9, -5, -1, 3];                 // compuertas (x)
  const WALL = 3.25, HALF = 1.35;            // alto de muros, medio ancho del canal
  // --- vista en corte: el lado de la cámara (z>0) está cortado para ver los niveles del agua como escalones
  const land = toon(0x58a548), dark = toon(0x3f8a3c), conc = toon(0xd9d2c2), concD = toon(0xb9b2a2), earth = toon(0x9a6b45), earthD = toon(0x7d5434);
  const seaW = toon(0x1f86b8, { transparent: true, opacity: 0.93 });
  const sea = new T.Mesh(new T.BoxGeometry(60, 2, 40), seaW); sea.position.set(-39, -1, -17); sea.userData.noOutline = true; scene.add(sea);
  const base = new T.Mesh(new T.BoxGeometry(200, 1, 200), earthD); base.position.set(0, -2.5, -60); scene.add(base);
  // tierra bajo cada esclusa (corte marrón) + terreno con selva detrás
  const steps = [[-9, -5, L[1]], [-5, -1, L[2]], [-1, 3, L[3]]];
  steps.forEach(([x0, x1, top], i) => {
    const fl = L[i] - 0.9; const cx = (x0 + x1) / 2, w = x1 - x0;
    const e = new T.Mesh(new T.BoxGeometry(w, fl + 2, HALF * 2 + 0.6), earth); e.position.set(cx, (fl - 2) / 2, 0.3); scene.add(e);
    const back = new T.Mesh(new T.BoxGeometry(w, top + 0.35 + 2, 0.4), conc); back.position.set(cx, (top + 0.35 - 2) / 2, -HALF - 0.2); back.castShadow = back.receiveShadow = true; scene.add(back);
    const rim = new T.Mesh(new T.BoxGeometry(w, 0.25, 0.4), conc); rim.position.set(cx, fl + 0.02, HALF + 0.2); scene.add(rim);
    const g = new T.Mesh(new T.BoxGeometry(w, top + 0.35 + 2, 22), i % 2 ? land : dark); g.position.set(cx, (top + 0.35 - 2) / 2, -HALF - 0.4 - 11); g.receiveShadow = true; scene.add(g);
    for (let k = 0; k < 4; k++) { const tr = K.tree(T, x0 + 0.6 + k * 1.0, -HALF - 1.6 - (k % 2) * 1.3, 0.7 + (k % 3) * 0.12, 20 + i * 5 + k); tr.position.y = top + 0.35; scene.add(tr); }
  });
  // costa junto al mar
  const coast = new T.Mesh(new T.BoxGeometry(3, 2.6, 22), land); coast.position.set(-10.5, -0.7, -HALF - 11.4); scene.add(coast);
  // lago Gatún (corte: se ve la profundidad)
  const lakeBed = new T.Mesh(new T.BoxGeometry(34, 2.2, 26), earth); lakeBed.position.set(20, -0.6, -10); scene.add(lakeBed);
  const lake = new T.Mesh(new T.BoxGeometry(34, 1, 26), toon(0x2fb7c9, { transparent: true, opacity: 0.9 })); lake.userData.noOutline = true; scene.add(lake);
  const LAKE_BOT = 0.5;
  const hills = [];
  for (let i = 0; i < 9; i++) { const h = new T.Mesh(new T.SphereGeometry(4 + (i % 3) * 1.5, 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), i % 2 ? land : dark); h.scale.y = 0.6; h.position.set(6 + i * 4, L[3] - 0.2, -22 - (i % 3) * 3); scene.add(h); hills.push(h); }
  for (let i = 0; i < 8; i++) { const tr = K.tree(T, 7 + i * 3.3, -18 - (i % 2) * 2, 1.0, 70 + i); tr.position.y = L[3] + 0.6; scene.add(tr); }
  // cámaras con agua
  const chW = [];
  for (let i = 0; i < 3; i++) {
    const w = new T.Mesh(new T.BoxGeometry(3.96, 1, HALF * 2 - 0.02), toon(0x37c0d2, { transparent: true, opacity: 0.85 })); w.userData.noOutline = true; scene.add(w);
    chW.push({ m: w, x: (X[i] + X[i + 1]) / 2, bottom: L[i] - 0.9 });
  }
  // compuertas (dos hojas que giran)
  const gates = [];
  for (let i = 0; i < 4; i++) {
    const g = { leaves: [] }; const gb = (i < 3 ? L[i] : L[2]) - 0.9, gt = (i < 3 ? L[i + 1] : L[3]) + 0.35, gh = gt - gb;
    for (const s of [-1, 1]) {
      const piv = new T.Group(); piv.position.set(X[i], 0, s * HALF); scene.add(piv);
      const leaf = new T.Mesh(new T.BoxGeometry(0.16, gh, HALF), toon(0x3d4a5c)); leaf.position.set(0, gb + gh / 2, -s * HALF / 2); leaf.castShadow = true; piv.add(leaf);
      const stripe = new T.Mesh(new T.BoxGeometry(0.18, 0.14, HALF), toon(0xf2c230)); stripe.position.set(0, gt - 0.25, -s * HALF / 2); piv.add(stripe);
      g.leaves.push({ piv, s });
    }
    gates.push(g);
  }
  // locomotoras "mulas" sobre los muros (detalle)
  const mulas = [];
  for (const s of [-1, 1]) { const m = new T.Group(); const b = new T.Mesh(new T.BoxGeometry(0.7, 0.35, 0.3), toon(0xe0e0e0)); b.position.y = 0.17; m.add(b); const c = new T.Mesh(new T.BoxGeometry(0.3, 0.2, 0.28), toon(0x2a7fd6)); c.position.set(0.15, 0.42, 0); m.add(c); m.position.set(0, 0, s * (HALF + 0.2)); m.visible = s < 0; scene.add(m); mulas.push(m); }
  // --- barco portacontenedores
  const ship = new T.Group(); scene.add(ship);
  const hullM = toon(0xc8402f), blackM = toon(0x26262e), whiteM = toon(0xf4f4f0);
  const hull = new T.Mesh(new T.BoxGeometry(3.0, 0.55, 0.95), hullM); hull.position.y = 0.05; hull.castShadow = true; ship.add(hull);
  const hullB = new T.Mesh(new T.BoxGeometry(3.0, 0.25, 0.95), blackM); hullB.position.y = -0.33; ship.add(hullB);
  const bow = new T.Mesh(new T.CylinderGeometry(0.475, 0.475, 0.8, 3, 1), hullM); bow.rotation.z = Math.PI / 2; bow.rotation.y = 0; bow.scale.set(1, 1, 1);
  const bowG = new T.Mesh(new T.ConeGeometry(0.48, 0.7, 4), hullM); bowG.rotation.z = -Math.PI / 2; bowG.rotation.x = Math.PI / 4; bowG.scale.set(1, 1, 0.7); bowG.position.set(1.84, -0.03, 0); ship.add(bowG);
  // marcas de calado
  const marks = new T.Group(); ship.add(marks);
  for (let i = 0; i < 4; i++) { const mk = new T.Mesh(new T.BoxGeometry(0.06, 0.035, 0.97), whiteM); mk.position.set(1.2, -0.38 + i * 0.12, 0); marks.add(mk); }
  const house = new T.Mesh(new T.BoxGeometry(0.45, 0.75, 0.8), whiteM); house.position.set(-1.2, 0.68, 0); house.castShadow = true; ship.add(house);
  const bridge = new T.Mesh(new T.BoxGeometry(0.5, 0.12, 0.95), toon(0x2a3550)); bridge.position.set(-1.2, 1.0, 0); ship.add(bridge);
  const stack = new T.Mesh(new T.CylinderGeometry(0.09, 0.11, 0.35, 10), toon(0xf2c230)); stack.position.set(-1.35, 1.2, 0); ship.add(stack);
  const COLS = [0xe8742c, 0x2a9d8f, 0xf2c230, 0x3a6fd8, 0xe9e4d8, 0xd94848];
  const boxes = [];
  for (let ix = 0; ix < 5; ix++) for (let iz = 0; iz < 2; iz++) for (let iy = 0; iy < 3; iy++) {
    const b = new T.Mesh(new T.BoxGeometry(0.42, 0.24, 0.4), toon(COLS[(ix * 7 + iz * 3 + iy * 5) % COLS.length])); b.position.set(-0.7 + ix * 0.46, 0.45 + iy * 0.25, -0.21 + iz * 0.42); b.castShadow = true; ship.add(b);
    boxes.push({ b, home: b.position.clone(), order: (2 - iy) * 10 + ix * 2 + iz, rnd: (ix * 13 + iz * 7 + iy * 3) % 5 });
  }
  boxes.sort((a, b) => a.order - b.order);
  // --- chorro de agua (partículas)
  const dropM = new T.MeshBasicMaterial({ color: 0xbff2ff, transparent: true, opacity: 0.9 });
  const drops = []; for (let i = 0; i < 140; i++) { const d = new T.Mesh(new T.SphereGeometry(0.07 + (i % 3) * 0.03, 6, 5), dropM); d.userData.noOutline = true; d.visible = false; scene.add(d); drops.push(d); }
  const foam = new T.Mesh(new T.CircleGeometry(1.6, 24), new T.MeshBasicMaterial({ color: 0xe6fbff, transparent: true, opacity: 0.0 })); foam.rotation.x = -Math.PI / 2; foam.position.set(-11, 0.03, 0); foam.userData.noOutline = true; scene.add(foam);
  // --- valle del río Indio (lejos, en x=+60)
  const VX = 60, VZ = -6;
  const valley = new T.Group(); valley.position.set(VX, 0, VZ); scene.add(valley);
  const vg = new T.Mesh(new T.PlaneGeometry(140, 140), land); vg.rotation.x = -Math.PI / 2; vg.receiveShadow = true; valley.add(vg);
  for (let i = 0; i < 10; i++) { const s = i % 2 ? 1 : -1; const h = new T.Mesh(new T.SphereGeometry(4.5 + (i % 3), 18, 10, 0, Math.PI * 2, 0, Math.PI / 2), i % 3 ? dark : land); h.scale.y = s > 0 ? 0.22 : 0.8; h.position.set(-10 + Math.floor(i / 2) * 5, 0, s > 0 ? 9.5 : -(7 + (i % 3) * 0.6)); valley.add(h); }
  const river = new T.Mesh(new T.PlaneGeometry(26, 0.9), toon(0x37a9d6)); river.rotation.x = -Math.PI / 2; river.position.y = 0.02; valley.add(river);
  const houses = [];
  for (let i = 0; i < 9; i++) {
    const hg = new T.Group(); const body = new T.Mesh(new T.BoxGeometry(0.8, 0.6, 0.7), toon([0xf3e6c8, 0xf6d7a7, 0xe9f0f4][i % 3])); body.position.y = 0.3; body.castShadow = true; hg.add(body);
    const roof = new T.Mesh(new T.ConeGeometry(0.66, 0.45, 4), toon([0xd2553a, 0xb8432f, 0x8a5a33][i % 3])); roof.position.y = 0.82; roof.rotation.y = Math.PI / 4; hg.add(roof);
    const fx = -7 + (i % 5) * 3.1 + (i > 4 ? 1.4 : 0), fz = (i > 4 ? 1.7 : -1.6) + (i % 2) * 0.4; hg.position.set(fx, 0, fz); hg.rotation.y = (i * 0.7) % 1.2; hg.scale.setScalar(1.6); valley.add(hg);
    houses.push({ hg, home: hg.position.clone(), i });
  }
  for (let i = 0; i < 12; i++) valley.add(K.tree(T, -9 + i * 1.7, (i % 2 ? 3.4 : -3.3), 0.7, 90 + i));
  const dam = new T.Mesh(new T.BoxGeometry(0.8, 4, 14), conc); dam.position.set(9, 2, 0); dam.castShadow = true; valley.add(dam);
  const vwater = new T.Mesh(new T.BoxGeometry(18.6, 1, 16), toon(0x2fb7c9, { transparent: true, opacity: 0.9 })); vwater.position.set(-0.6, 0, 0); vwater.userData.noOutline = true; valley.add(vwater);
  // --- anchors
  const aShip = new T.Object3D(); aShip.position.set(0.3, 1.3, 0); ship.add(aShip);
  const aLake = new T.Object3D(); aLake.position.set(10, L[3] + 0.3, 0); scene.add(aLake);
  const aSea = new T.Object3D(); aSea.position.set(-13, 0.2, 0); scene.add(aSea);
  const aBot = new T.Object3D(); aBot.position.set(3.4, 0.0, HALF + 0.6); scene.add(aBot);
  const aTop = new T.Object3D(); aTop.position.set(3.4, L[3], HALF + 0.6); scene.add(aTop);
  const aMark = new T.Object3D(); aMark.position.set(1.25, -0.15, 0.5); ship.add(aMark);
  const aDam = new T.Object3D(); aDam.position.set(9, 4.2, 0); valley.add(aDam);
  const aVal = new T.Object3D(); aVal.position.set(0, 1.5, 0); valley.add(aVal);

  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u));
  const lakeDy = (t) => -P.lakeDrop[2] * ease((t - P.lakeDrop[0]) / (P.lakeDrop[1] - P.lakeDrop[0]));
  // estado de las esclusas en t
  function lockState(t) {
    const lv = [L[1], L[2], L[3]]; const open = [0, 0, 0, 0]; let sx = 8, sy = L[3], gush = 0;
    // subida completa
    const [a, b] = P.asc;
    if (t >= a && t < b + 0.01) {
      const d = (b - a) / 3; const i = Math.min(2, Math.floor((t - a) / d)); const u = (t - a - i * d) / d;
      for (let k = 0; k < 3; k++) lv[k] = k < i ? L[k + 1] : k > i ? L[k] : L[k];
      const mv = cl(u / 0.3), rise = ease((u - 0.3) / 0.5), go = cl((u - 0.82) / 0.18);
      lv[i] = L[i] + (L[i + 1] - L[i]) * rise;
      open[i] = 1 - cl(u / 0.25) * 1; open[i] = u < 0.3 ? 1 - ease((u - 0.2) / 0.1) : 0; open[i + 1] = go > 0 ? ease(go * 1.5) : 0;
      const xFrom = i === 0 ? X[0] - 2.2 : (X[i - 1] + X[i]) / 2, xTo = (X[i] + X[i + 1]) / 2;
      sx = xFrom + (xTo - xFrom) * ease(mv) + go * 1.2; sy = lv[i];
      if (i === 0 && mv < 1) sy = L[0] + (L[1] - L[0]) * 0;
      return { lv, open, sx, sy, gush };
    }
    if (t >= b) { lv[0] = L[1]; lv[1] = L[2]; lv[2] = L[3]; sx = (X[2] + X[3]) / 2 + 3.5 + Math.min(4, (t - b) * 0.6); sy = L[3]; }
    // bajadas al mar (esclusa 1)
    for (const [da, db] of P.desc) {
      if (t >= da - 0.01 && t < db + 1.5) {
        const u = ease((t - da) / (db - da)); lv[0] = L[1] - (L[1] - L[0]) * u; sx = (X[0] + X[1]) / 2; sy = lv[0];
        lv[1] = L[2]; lv[2] = L[3];
        gush = t < db ? Math.sin(Math.PI * cl((t - da) / (db - da))) : 0; open[0] = t > db ? ease((t - db) / 0.6) : 0;
        if (t > db + 0.6) sx -= (t - db - 0.6) * 1.5;
      }
    }
    return { lv, open, sx, sy, gush };
  }
  const cams = P.cam || [[0, -16, 3, 8, -6, 1, 0]];
  function camAt(t) {
    let a = cams[0], b = cams[cams.length - 1];
    if (t < a[0]) b = a; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const cut = b.length > 7 && b[7] === 'cut';
    const u = cut ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), Lr = (i) => a[i] + (b[i] - a[i]) * u;
    cam.position.set(Lr(1), Lr(2), Lr(3)); cam.lookAt(Lr(4), Lr(5), Lr(6));
  }
  return {
    anchors: { barco: aShip, lago: aLake, mar: aSea, base: aBot, tope: aTop, calado: aMark, presa: aDam, valle: aVal },
    seek(t) {
      const s = lockState(t);
      const ld = lakeDy(t);
      { const top = L[3] + ld; lake.scale.y = top - LAKE_BOT; lake.position.set(20, LAKE_BOT + (top - LAKE_BOT) / 2, -10); }
      for (let i = 0; i < 3; i++) { const top = Math.min(s.lv[i], L[i + 1]) + (i === 2 ? ld : 0); const h = Math.max(0.05, top - chW[i].bottom); chW[i].m.scale.y = h; chW[i].m.position.set(chW[i].x, chW[i].bottom + h / 2, 0); }
      gates.forEach((g, i) => g.leaves.forEach(({ piv, s: sd }) => { piv.rotation.y = sd * s.open[i] * 1.35; }));
      // carga (calado)
      const cu = cl((t - P.cargo[0]) / (P.cargo[1] - P.cargo[0])); const nGone = Math.floor(cu * 16);
      boxes.forEach((bx, k) => { const g = k < 16 ? cl(cu * 16 - k) : 0; bx.b.position.set(bx.home.x, bx.home.y + ease(g) * 5, bx.home.z + (bx.rnd - 2) * ease(g) * 0.6); bx.b.visible = g < 0.98; bx.b.rotation.y = g * 0.8; });
      const lift = 0.16 * ease(cu);
      let sy = s.sy, sx = s.sx;
      if (t >= P.cargo[0] - 1.5 && t < P.cargo[1] + 3) { sx = (X[2] + X[3]) / 2; sy = L[3] + ld; }
      ship.position.set(sx, sy - 0.05 + lift + 0.025 * Math.sin(t * 2.2), 0); ship.rotation.x = 0.015 * Math.sin(t * 1.7);
      mulas.forEach((m, i) => { m.position.x = sx; const st = sx < X[1] ? 0 : sx < X[2] ? 1 : 2; m.position.y = L[st + 1] + 0.35; });
      // chorro al mar
      const gsh = s.gush; foam.material.opacity = 0.7 * gsh; foam.scale.setScalar(0.6 + gsh);
      drops.forEach((d, i) => { const ph = (t * 1.3 + i * 0.6180339) % 1; d.visible = gsh > 0.05 && (i / drops.length) < gsh * 1.1;
        const zz = ((i * 37) % 21 / 10 - 1) * 0.9; const x0 = X[0] - 0.2, y0 = 0.15;
        d.position.set(x0 - ph * 3.2, y0 + 0.9 * ph - 1.3 * ph * ph, zz); });
      // valle del río Indio
      const [d0, f0, f1, h0, f2] = P.valley.length > 3 ? P.valley : [P.valley[0], P.valley[1], P.valley[2], P.valley[0], P.valley[2]];
      houses.forEach(({ hg, home, i }) => { const u = ease((t - h0 - i * 0.12) / 1.1); hg.position.set(home.x + u * 2, home.y + u * 7 + Math.sin(u * 3.14) * 0.6, home.z + u * (i % 2 ? 6 : -6)); hg.scale.setScalar(Math.max(0.001, 1.6 * (1 - 0.7 * u))); hg.visible = u < 0.995; hg.rotation.z = u * 0.6; });
      const fu = 0.07 * ease((t - f0) / (f1 - f0)) + 0.93 * ease((t - h0 - 0.8) / Math.max(0.1, f2 - h0 - 0.8)); const wh = 0.02 + 3.0 * fu; vwater.scale.y = wh; vwater.position.y = wh / 2 - 0.02; vwater.visible = fu > 0.001;
      dam.scale.y = Math.max(0.001, ease((t - d0) / 1.0)); dam.position.y = 2 * dam.scale.y;
      camAt(t);
    } };
}
